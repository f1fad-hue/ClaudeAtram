"""Fault injection for the audit (rebuilt 2026-11-03, v88; gauge mutants v90).

Each mutant plants one error in a copy of the published payload (data.json and the page's
embedded copy); the audit must fail on it. A mutant the audit passes is a blind spot.
  python3 monitoring/harness/mutate.py [-j 4] [m_name ...]     names run those alone, while a check is being written (v156);
                                                               the review's count is the full run's
"""
import copy, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
D0 = json.load(open(os.path.join(ROOT, "model", "data.json")))

def _fund(d, i): return (d["funds"] + d["portfolio_b"]["funds"])[i]
def _drv(d, n): return next(x for x in d["drivers"] if x["name"].startswith(n))
def m_fee(d): f = _fund(d, 1); f["fee_total"] = round(f["fee_total"] - 0.1, 2)                 # a fee total off its parts
def m_net(d): _fund(d, 3)["net_macro"] = round(_fund(d, 3)["net_macro"] + 0.05, 2)             # a net off base + tilt
def m_tilt(d): _fund(d, 2)["tilt_trend"] = round(_fund(d, 2)["tilt_trend"] + 0.2, 2)          # a tilt part off the total
def m_fdd(d): _fund(d, 1)["dd_macro"] = round(_fund(d, 1)["dd_macro"] - 0.5, 1)               # a fund drawdown off its model
def m_wsum(d): w = d["portfolio_b"]["weights"]; w[0] += 5                                      # weights no longer 100
def m_grid(d): w = d["portfolio_a"]["weights"]; w[0] -= 2; w[1] += 2                           # off the 5% grid
def m_cap(d):                                                                                  # B moved 5% into its largest fund (a fund over 35% until v139)
    w = d["portfolio_b"]["weights"]; i = max(range(1, len(w)), key=lambda k: w[k]); j = next(k for k in range(1, len(w)) if w[k] and k != i)
    w[i] += 5; w[j] -= 5
def m_cash(d):                                                                                 # A's cash moved 5% (cash under 5% until v139)
    w = d["portfolio_a"]["weights"]; i = max(range(1, len(w)), key=lambda k: w[k]); s = -5 if w[0] >= 5 else 5; w[0] += s; w[i] -= s
def m_cagr(d): d["portfolio_b"]["macro"]["cagr"] = round(d["portfolio_b"]["macro"]["cagr"] + 0.01, 2)   # a headline CAGR 0.01 off
def m_vol(d): d["portfolio_c"]["macro"]["vol"] = round(d["portfolio_c"]["macro"]["vol"] + 0.02, 2)   # D until v142
def m_dd(d): d["portfolio_a"]["ten"]["maxdd"] = round(d["portfolio_a"]["ten"]["maxdd"] + 0.1, 1)
def m_swap(d):                                                                                 # A swapped for another mix in the budget
    w = d["portfolio_a"]["weights"]; i = next(k for k in range(1, len(w)) if w[k] >= 10); j = next(k for k in range(1, len(w)) if not w[k])
    w[i] -= 5; w[j] += 5
def m_feas(d): d["portfolio_b"]["n_feasible"] += 1
def m_cnonpay(d):                                                                              # C holding a fund that pays nothing, Global Technology (v125)
    c = d["portfolio_c"]; w = c["weights"]; i = w.index(min(x for x in w if x)); w[i] -= 5; w[c["ids"].index("ATRGTEC")] += 5
def m_cpick(d):                                                                                # C moved off the rule's pick to another count's best, its headline matched (v125)
    c = d["portfolio_c"]
    r = next(r for r in c["by_count"] if r["n_feasible"] and r["n"] != c["n_funds"])
    c["weights"] = list(r["weights"]); c["n_funds"] = r["n"]; c["macro"]["cagr"], c["macro"]["maxdd"] = r["cagr"], r["maxdd"]
def m_ccount(d): r = d["portfolio_c"]["by_count"][-1]; r["shallowest"] = round(r["shallowest"] + 0.1, 1)   # a count's shallowest mix off its re-run (v125)
def m_cpay(d): d["portfolio_c"]["payout"]["ATRGLDV"]["freq"] = None                            # an income fund's payout record lost (v125)
def m_inc(d): d["portfolio_b"]["income"]["per_1m"] += 100                                     # a portfolio's yearly payout 100 pesos off its funds (v126; D until v142)
def m_incnet(d): i = d["portfolio_a"]["income"]; i["net_pct"] = round(i["net_pct"] + 0.01, 2)   # the net-of-fee yield off its trust fees (v126)
def m_incnopay(d): d["fund_payout"]["ATRGTEC"]["ttm"] = 1.0                                  # a fund on no income list given a yield (v126)
def m_prior(d): i = d["portfolio_c"]["income"]; i["prior_pct"] = round(i["prior_pct"] + 0.01, 2)   # a portfolio's payout a year earlier off its funds (v129)
def m_priorfund(d): d["fund_payout"]["ATRAMIP"]["prior"] = 5.5                                # a fund's prior-year rate changed under the portfolios (v129)
def m_fwd(d): i = d["portfolio_a"]["income"]; i["fwd_per_1m"] += 100                            # a portfolio's next-12-month payout off its funds (v130; D until v142)
def m_fwdfund(d): d["fund_payout"]["ATRQIAP"]["fwd"] = 12.9                                   # a fund's forward rate changed under the portfolios (v130)
def m_fundvs(d): d["fund_payout"]["ATRGLDV"]["fwd_change_pp"] = 0.2                         # a fund's own next-vs-last change off its rates (v146)
def m_fundvsp(d): d["fund_payout"]["ATRQIAP"]["fwd_per_1m"] = 123000                          # a fund's next-12-month pesos off its rate (v146)
def m_cagecap(d): d["portfolio_c"]["equity_cap"] = 78                                          # C's stock cap off the owner's age (v131)
def m_cstock(d):                                                                              # C moved past its stock cap, its headline matched (v131)
    c = d["portfolio_c"]; w = c["weights"]; i_mm = c["ids"].index("ATRPHMM"); i_q = c["ids"].index("ATRQIAP")
    w[i_mm] -= 5; w[i_q] += 5; c["stock_pct"] = round(c["stock_pct"] + 5, 2)
def m_orphan(d): d["macro"]["fed_50bp_odds_dec_99nov"] = 4.3                             # a new input nothing reads, its value quoted elsewhere (v116)
def m_day20(d):                                                                                # a day-keyed close off the latest (v118); v158: a
    # key made on the payload's own latest day, so it cannot go stale when old day keys retire
    y = __import__("datetime").date.fromisoformat(d["macro"]["equity_date"])
    d["macro"][f"spx_{y.day}{y:%b}".lower()] = round(d["macro"]["spx_close"] + 10, 2)
def m_cold(d): d["macro"]["gbi_w_c_low"] = 0                                                   # the old C's held-out inputs back (v111)
def m_cap_k(d): d["dd_model"]["b_k"] = round(d["dd_model"]["b_k"] + 0.01, 5)
def m_gauge(d): d["gauge"] = round(d["gauge"] + 0.01, 2)
def m_dscore(d): _drv(d, "Volatility")["score"] = round(_drv(d, "Volatility")["score"] + 0.05, 2)
def m_path(d): _drv(d, "Geopolitics")["path"]["3Y"] = 3.5                                     # a path past neutral (3 on 1-5, v119)
def m_region(d): d["regions"]["ASIA"]["blend"] = round(d["regions"]["ASIA"]["blend"] + 0.02, 2)
def m_band(d): d["dd_gauge"]["value"] = 3.6                                                    # the gauge outside its band
def m_ddread(d): r = d["dd_gauge"]["parts"]["3Y"]; r["reading"] = round(r["reading"] + 0.05, 2)  # a view reading off its parts
def m_ddvol(d):                                                                                # volatility back in the reading (v90)
    g = d["dd_gauge"]; g["value"] = round(sum(g["w"][h] * (g["parts"][h]["macro"] + g["parts"][h]["trend"] + 3.0) / 3
                                              for h in g["views"]), 2)
def m_guard(d):                                                                                # a red guard shown clear
    # By state, not by name (v93): this mutant set the VIX guard clear, and went a no-op the day
    # the VIX closed under its long run. With no guard red, it shows a clear one red.
    gs = d["dd_gauge"]["guards"]; g = next((g for g in gs if not g["ok"]), gs[0]); g["ok"] = not g["ok"]
def m_vixg(d): g = next(g for g in d["dd_gauge"]["guards"] if g["name"] == "vix"); g["ok"] = not g["ok"]   # the VIX guard flipped
def m_dayref(d):                                                                               # a day-keyed move beside another day
    # v144-v152: retargeted at each roll or trim as its sentence went (3 Nov, 23 Nov, 3 Dec, 4 Dec, 10 Dec); v154: it reads
    # its target from the payload - the first "On <day> the <index> had" in a region note, its day moved back one (the
    # audit's day-key check reads only sentences that name the series)
    for k in ("ASIA", "US", "PHILIPPINES", "EUROPE"):
        r = d["regions"][k]
        m = re.search(r"\bOn (\d{1,2}) (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec),? the "
                      r"(?:KOSPI|Nikkei|PSEi|S&P|Nasdaq|Dow) had\b", r["why"])
        if m:
            r["why"] = r["why"][:m.start(1)] + str(int(m.group(1)) - 1) + r["why"][m.end(1):]
            return
def m_y1(d): r = d["dd_gauge"]["drivers"][1]; r["y1"] = round(r["y1"] + 0.5, 2)               # a year-1 score that no longer splits the 3-year path (v103)
def m_tspan(d): t = d["dd_gauge"]["trend_spans"]["12M"]; k = next(iter(t)); t[k] = round(t[k] + 0.1, 2)   # a market's months 7-12 trend off year 1's (v103; v112)
def m_t6(d): t = d["dd_gauge"]["trend_6m"]; k = next(iter(t)); t[k]["z"] = round(t[k]["z"] + 0.1, 2)   # a half-year momentum z off its two quarters (v112)
def m_m6(d): r = d["dd_gauge"]["drivers"][1]; r["m6"] = round(r["m6"] + 0.25, 2)              # a six-month reading whose months 7-12 no longer split year 1 (v112)
def m_m6path(d):                                                                               # a six-month reading past the reading now, away from neutral, its halves kept whole (v112)
    r = next(x for x in d["dd_gauge"]["drivers"] if x["now"] < 3.0 and x["y23"] > x["y1"]); r["m6"] = round(r["now"] - 0.11, 2)
    r["m712"] = round(2 * r["y1"] - r["m6"], 3)
def m_anchor(d): d["dd_gauge"]["w"]["10Y"] = 0.0                                              # the 10-year anchor given a weight (v112)
def m_m6date(d): d["dd_gauge"]["m6_date"] = "2026-11-15"                                   # six-month research older than the data (v112)
def m_yoy1(d): d["macro"]["brent_yoy_1dp"] = round(d["macro"]["brent_yoy_1dp"] - 0.1, 1)      # the y/y a rounding of a rounding (v94)
def m_daydup(d):                                                                               # a day-keyed copy off the latest (v94)
    # By state (v95): it moved nasdaq_5nov, and went blind the day New York rolled to 6 Nov. It now
    # moves whichever day-keyed copy sits on its series' latest day.
    M = d["macro"]; mon = "jan feb mar apr may jun jul aug sep oct nov dec".split()
    lat = {"spx": "equity_date", "nasdaq": "equity_date", "dow": "equity_date", "kospi": "kospi_latest_date",
           "nikkei": "nikkei_latest_date", "psei": "psei_date"}
    def on_latest(k):
        g = re.match(r"^(spx|nasdaq|dow|kospi|nikkei|psei)_(\d{1,2})([a-z]{3})_chg_pct$", k)
        return bool(g) and M[lat[g.group(1)]][5:] == f"{mon.index(g.group(3)) + 1:02d}-{int(g.group(2)):02d}"
    ks = [k for k in M if on_latest(k)]
    if ks: M[ks[0]] = round(M[ks[0]] + 0.02, 2)
    else:
        # v98: no day-keyed copy sat on any series' latest day (every copy was a session behind), and
        # the mutant crashed the run instead of testing anything. With none to move, it plants one
        # that disagrees with the latest move - the same defect, made rather than found.
        e = M["equity_date"]; M[f"spx_{int(e[8:])}{mon[int(e[5:7]) - 1]}_chg_pct"] = round(M["spx_chg_pct"] + 0.02, 2)
def m_tcheck(d): _fund(d, 1)["target_check"]["date"] = "2026-10-20"                            # a target-fund check from an old review
def m_stale(d): d["macro"]["equity_date"] = "2026-10-20"                                       # a close a week behind
def m_lt(d): d["lookthrough"]["ATRQIAP"]["as_of"] = "2026-08-31"                               # holdings past 60 days
def m_imf(d): d["macro"]["imf_weo_vintage"] = "2026-07-08"                                     # last edition back after the next
def m_umich2(d): d["macro"]["us_umich_latest_final"] = True; d["macro"]["us_umich_latest_date"] = "2026-10-23"   # a final past its next edition (v104)
def m_umich(d): d["macro"]["us_umich_latest_final"] = False; d["macro"]["us_umich_latest_date"] = "2026-10-09"
def m_chain(d): d["macro"]["spx_chg_pts"] = round(d["macro"]["spx_chg_pts"] - 0.05, 2)         # a move 0.05 off its prior
def m_vix(d): d["macro"]["vix_latest"] = d["macro"]["vix_history"][-2][1]                      # the VIX a session behind
def m_bfront(d): d["macro"]["brent_contract"] = "2027-03"                                    # the next contract a day early: ICE's year-end rule (v157)
def m_brent(d): d["macro"]["brent_yoy"] = round(d["macro"]["brent_yoy"] + 0.5, 2)
def m_base(d): d["macro"]["brent_yr_ago_date"] = "2025-10-15"                                  # a year-ago base far off the anniversary
def m_peso(d): d["macro"]["usdphp_chg"] = round(d["macro"]["usdphp_chg"] - 0.01, 3)
def m_note(d):                                                                                 # a number in a note no input carries
    # Planted by position, not by wording (v94): it replaced "HELD at" in the Growth note, and went a
    # no-op the day Growth was RAISED. Every note has a first sentence.
    # v98: the planted "13.37" became a real input (a target fund's 1-year return) and the mutant
    # went quiet - the audit cannot flag a number an input carries. The number is now chosen by
    # state: the first of a run of candidates that appears nowhere in the payload.
    def nums(o):
        if isinstance(o, bool): return
        if isinstance(o, (int, float)): yield round(float(o), 2)
        elif isinstance(o, dict):
            for v in o.values(): yield from nums(v)
        elif isinstance(o, (list, tuple)):
            for v in o: yield from nums(v)
        elif isinstance(o, str):
            for t in re.findall(r"\d+(?:\.\d+)?", o): yield round(float(t), 2)
    have = set(nums(d))
    c = next(v for v in (round(913.37 + 101.01 * i, 2) for i in range(200)) if v not in have)
    x = _drv(d, "Growth"); x["note"] = x["note"].replace(". ", f". It moved {c} points. ", 1)
def m_summ(d): x = _drv(d, "Inflation"); x["summary"] = x["summary"].rstrip(".") + ", 4.44% above target."
def m_brhigh(d):
    x = _drv(d, "Inflation"); x["note"] = re.sub(r"(Brent settled at \$[\d.]+ on [^,]+,)", lambda m: m.group(1) + f" below the ${d['macro']['brent']:.2f} of the 23rd,", x["note"], count=1)
def m_src(d): d["sources"].append(dict(d["sources"][0]))                                       # a source listed twice
def m_http(d): d["sources"][1]["url"] = d["sources"][1]["url"].replace("https://", "http://", 1)
def m_nan(d): _drv(d, "Valuation")["note"] += " NaN"
def m_retired(d): d["portfolio_a"]["is_review_pick"] = True                                    # the retired review flag back
def m_opt(d): d["optimized"] = d["portfolio_b"]                                                # the retired optimiser key back
def m_cat(d): d["catalysts"].append({"date": "2026-10-01", "what": "Old event", "why": "past"})
def m_valpart(d): q = d["dd_gauge"]["parts"]["6M"]; q["valuation"] = round(q["valuation"] + 0.1, 2)   # a valuation part off its path (v106)
def m_band30(d): d["dd_gauge"]["bands"][-1]["cap"] = 31.0                                # a band past the owner's 30% (v105)
def m_valtilt(d):                                                                              # a valuation tilt off its blend, total and net moved with it (v107)
    f = _fund(d, 1); f["tilt_valuation"] = round(f["tilt_valuation"] + 0.05, 2)
    f["tilt_total"] = round(f["tilt_total"] + 0.05, 2); f["net_macro"] = round(f["net_macro"] + 0.05, 2)
def m_valblend(d): d["val_channel"]["blend_5"] = round(d["val_channel"]["blend_5"] + 0.1, 3)  # the valuation blend off its path (v107)
def m_volback(d): _fund(d, 2)["tilt_vol"] = 0.0                                               # the retired volatility tilt back on a fund (v107)
def m_regy1(d):                                                                                # a region's year 1 moved, years 2-3 not re-implied (v108; on 1-5 v120)
    r = d["regions"]["ASIA"]; r["1Y"] = round(r["1Y"] + 0.22, 2)
def m_reg10(d): d["regions"]["US"]["blend_10"] = 6.15                                          # a region published on the retired 1-10 scale (v120)
def m_abycell(d):                                                                              # a year-by-year cell off, its B-and-D reading moved to match (v108)
    r = d["analyses_by_year"]["rows"][4]; r["v"][0] = round(r["v"][0] + 0.2, 2)
    r["bd"] = round(sum(w * x for w, x in zip(d["analyses_by_year"]["w_bd"], r["v"])), 2)
def m_oldhold(d):                                                                              # the v105 hold band back (v109)
    b = d["dd_gauge"]["bands"]; h = next(x for x in b if x["cap"] == 25.0); h["lo"], h["hi"] = 2.5, 3.5
    next(x for x in b if x["cap"] == 24.0)["hi"] = 2.5; next(x for x in b if x["cap"] == 26.0)["lo"] = 3.5
def m_reach(d): r = d["dd_gauge"]["reach"][0]; r["value"] = round(r["value"] + 0.04, 2)     # a reach case off its inputs (v109)
def m_y1date(d): d["dd_gauge"]["y1_date"] = "2026-11-15"                                   # year-1 research older than the data (v110)
def m_trailflag(d): d["trend"]["sleeves"]["ATRGHCP"]["trail_stale"] = None                    # a stale trailing return unflagged (v110)
def m_ccvol(d): d["cc_vol_factor"] = round(d["cc_vol_factor"] + 0.02, 4)                      # the covered-call factor off its inputs (v107)
def m_step(d):                                                                                 # a budget step printing a CAGR its search did not rank on
    e = next(iter(d["dd_gauge"]["alt"].values()))["b"]; e["cagr"] = round(e["cagr"] - 0.01, 2)
def m_old10(d): x = _drv(d, "Monetary"); x["score_10"] = 2.0                                  # a driver published on the retired 1-10 scale (v119)
def m_verb(d):                                                                                 # a note announcing a move not made (v95)
    x = _drv(d, "Growth"); w = x["note"].split(" ", 1)
    x["note"] = {"HELD": "RAISED", "RAISED": "HELD", "CUT": "HELD"}[w[0]] + " " + w[1]
def m_brace(d): x = _drv(d, "Monetary"); x["note"] = x["note"].replace(". ", ". The {_dday('x')} high. ", 1)   # an f lost (v95)
def m_rycpi(d): d["real_yield"]["cpi"] = d["macro"]["ph_cpi_sep"]; d["real_yield"]["month"] = "September"   # the stale month (v95)
# v142: Portfolio D retired (owner, 2026-12-03); its four mutants (m_dshift, m_dextra, m_dlead, m_dcount) went with it.
# These plant it back, in the payload and in a what-if, where the engine and the audit must both refuse it.
def m_orphlist(d): d["macro"]["kospi_disputed_1jan"] = [1.0, 2.0]                            # an input nothing reads (v144; a list, which the baseline check skips)
def m_dback(d): d["portfolio_d"] = json.loads(json.dumps(d["portfolio_b"]))                     # D planted back as a copy of B (v142)
def m_dwhatif(d): v = next(iter(d["universe"]["what_if"].values())); v["d"] = json.loads(json.dumps(v["b"]))   # D back in a what-if (v142)
def m_gap(d): d["macro"]["gtec_gap_1y_pp"] = round(d["macro"]["gtec_gap_1y_pp"] + 0.5, 2)      # a 1-year gap off its inputs (v98)
def m_over(d): d["vol_channel"]["overtaken"] = not d["vol_channel"]["overtaken"]              # the overtaken flag flipped (v98)
def m_catclock(d): c = d["catalysts"][0]; c["clock"] = "as_of" if c["clock"] == "us" else "us"   # a catalyst on the wrong market's clock (v122)
def m_front(d): f = d["universe"]["frontier"][3]; f["cagr"] = round(f["cagr"] + 0.01, 2)       # a frontier point off its weights (v122)
def m_volts(d): v = d["vol_ts"][1]; v["forward"] = round(v["forward"] + 0.3, 2)               # a term-structure forward off its implied vols (v122)
def m_corrpsd(d):                                                                              # a correlation matrix no data could produce (v122)
    c = d["portfolio_b"]["corr"]; c[1][3] = c[3][1] = -0.95
def m_holds(d):                                                                                # "none holds it" said of a fund A holds (v98)
    # v139: A's largest holding, read from the payload - Global Technology, typed here until v138, left A and B when
    # their limits went, and the planted sentence became true.
    w, ids = d["portfolio_a"]["weights"], d["portfolio_a"]["ids"]; fid = ids[max(range(len(w)), key=lambda k: w[k])]
    f = next(f for f in d["funds"] + d["portfolio_b"]["funds"] if f["id"] == fid); f["target_check"]["text"] += " And none of A, B or C holds it."
def m_relclk(d):                                                                               # a monthly series left two releases behind (v140)
    for k in [k for k in d["macro"] if k.startswith("ea_hicp_") and not k.startswith("ea_hicp_sep")]:
        d["macro"].pop(k)
def m_rolekey(d):                                                                              # a latest move typed beside "4 Dec" in the source (v147)
    # v149: the earnings note names the KOSPI now ("Seoul fell" was a sentence the day-key check could not read)
    # v152: the 4 Dec sentence went with the earnings note's trim, and the date-keyed notes are outside this check by design;
    # the stress test's "AI capex digestion" row (5 Nov, a typed day) is the target now
    d["__engine_sub__"] = ("the KOSPI {abs(MACRO['kospi_5nov_chg_pct']):.2f}% ", "the KOSPI {abs(MACRO['kospi_latest_chg_pct']):.2f}% ")
def m_commentread(d):                                                                          # an input named only in a comment (v150)
    d["macro"]["zz_comment_only"] = 1.5
    d["__engine_sub__"] = ('_u10 = dict(MACRO["ust_10y_history"])\n', '_u10 = dict(MACRO["ust_10y_history"])\n# zz_comment_only\n')
def m_thisrev(d): d["funds"][1]["target_check"]["text"] += " A fee change was found at this review."   # an undated finding (v150)
def m_fedverb(d): d["macro"]["fed_last_move_bp"] = 0                                         # the decision's move off the notes (v151)
def m_srcdisp(d):                                                                              # an old record named only in a source title (v152)
    # v154: the titles no longer carry retired keys, so the mutant plants the title too, in the copied engine's Sources list
    d["macro"]["nikkei_disputed_12nov"] = [60758.34]
    d["__engine_sub__"] = ('retreat from session highs - 60,758.34, 12 Nov 2026"',
                           'retreat from session highs - 60,758.34, 12 Nov 2026 (nikkei_disputed_12nov)"')
def m_pwreg(d): d["macro"]["hormuz_transits_date"] = "2026-12-06"                          # the PortWatch count's day off the register's row (v155)
def m_useqrd(d): d["macro"]["useq_w_b_listed"] = 5                                          # a held-out weight off the README's sentence (v155)
def m_gldvgap(d): d["macro"]["gldv_test_feeder_1y"] = 25.5                                     # Global Dividend's feeder ahead of its target after fees (v156)
def m_ltwhy(d):                                                                                # a hidden list's reason off its date (v156)
    v = d["lookthrough"]["M_GINF"]; v["note"] = v["note"].replace("past the 60-day limit", "one source")
def m_lttwo(d):                                                                                # a second holdings list typed in a target check (v156)
    f = next(f for f in d["funds"] + d["portfolio_b"]["funds"] if f["id"] == "M_GINF")
    f["target_check"]["text"] += " Its newest top 10 is a year old."
def m_bsphike(d):                                                                              # a count of BSP's hikes left behind by a roll (v156)
    f = d["funds"][0]; f["gross_note"] = f["gross_note"].replace("fifth straight hike", "fourth straight hike")
def m_pronoun(d):                                                                              # a dated move given to a pronoun (v155)
    r = d["regions"]["US"]; r["why"] = re.sub(r"\bOn (\d{1,2} \w{3}) the S&P had", r"On \1 it had", r["why"], count=1)
def m_srcgone(d): d["sources"][0]["what"] += " (kospi_disputed_9dec)"                        # a Sources title naming a retired record (v154)
def m_grind(d):
    r = next(r for r in d["portfolio_b"]["scenarios"] if r["name"].startswith("Grind")); r["cagr"] = round(r["cagr"] + 0.01, 2)

MUTS = [(n, f) for n, f in sorted(globals().items()) if n.startswith("m_") and callable(f)]
# v105: a second "def m_band" silently replaced the first - Python keeps the last - and the run
# reported 62 mutants where 63 were written. Every mutant name must be defined once.
_defs = re.findall(r"^def (m_\w+)\(", open(__file__).read(), re.M)
assert len(_defs) == len(set(_defs)) == len(MUTS), sorted({n for n in _defs if _defs.count(n) > 1})

# v157: A CHECK THE CLEAN PAGE ALREADY FAILS PROVES NOTHING. With the T-bill clock failing by its own rule over the year-end,
# every mutant would have read as caught by that line. The clean page's failures are read once and never counted.
def _label(l): return re.sub(r"\d[\d.,]*", "#", l.strip().split("   ")[0])
_CLEAN = set()
def _clean_fails():
    res = subprocess.run([sys.executable, os.path.join(HERE, "audit.py")], capture_output=True, text=True, cwd=ROOT)
    return {_label(l) for l in res.stdout.splitlines() if l.strip().startswith("[FAIL]")}

def run(name, fn):
    tmp = tempfile.mkdtemp(prefix="mut_")
    try:
        for sub in ("model", "monitoring"): os.makedirs(os.path.join(tmp, sub))
        for f_ in ("model/engine.py", "monitoring/CLAIMS.md", "README.md", "dashboard.html"):
            shutil.copy(os.path.join(ROOT, f_), os.path.join(tmp, f_))
        d = copy.deepcopy(D0); fn(d)
        # v147: a mutant may also plant one edit in the copied engine source, for the audit's source-level checks
        sub = d.pop("__engine_sub__", None)
        if sub:
            ep = os.path.join(tmp, "model/engine.py"); src = open(ep).read()
            if sub[0] not in src: return name, "NO-OP", "engine edit target not found"
            open(ep, "w").write(src.replace(sub[0], sub[1], 1))
        if d == D0 and not sub: return name, "NO-OP", ""
        raw = json.dumps(d, indent=1)
        open(os.path.join(tmp, "model/data.json"), "w").write(raw + "\n")
        h = open(os.path.join(tmp, "dashboard.html")).read()
        h = re.sub(r'(<script id="D" type="application/json">)\n.*?\n(</script>)', lambda m: m.group(1) + "\n" + raw + "\n" + m.group(2), h, flags=re.S)
        open(os.path.join(tmp, "dashboard.html"), "w").write(h)
        res = subprocess.run([sys.executable, os.path.join(HERE, "audit.py")], capture_output=True, text=True,
                             env={**os.environ, "ATRAM_ROOT": tmp, "BASELINE_REF": os.environ.get("BASELINE_REF", "HEAD")}, cwd=ROOT)
        fails = [l.strip() for l in res.stdout.splitlines() if l.strip().startswith("[FAIL]") and "embedded payload" not in l
                 and _label(l) not in _CLEAN]
        if not fails and res.returncode != 0 and "Traceback" in res.stderr:
            return name, "CRASH", res.stderr.strip().splitlines()[-1][:100]
        return name, "CAUGHT" if fails else "MISSED", (fails[0][:110] if fails else "")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    j = int(sys.argv[sys.argv.index("-j") + 1]) if "-j" in sys.argv else 4
    only = [a for a in sys.argv[1:] if a.startswith("m_")]
    muts = [m for m in MUTS if not only or m[0] in only]
    if set(only) - {m[0] for m in muts}: sys.exit(f"no such mutant: {sorted(set(only) - {m[0] for m in muts})}")
    _CLEAN |= _clean_fails()
    print(f"{len(muts)} mutants" + (f" of {len(MUTS)}" if only else "")
          + (f"; the clean page already fails {len(_CLEAN)}, not counted: {sorted(_CLEAN)}" if _CLEAN else ""), flush=True)
    out = []
    with ThreadPoolExecutor(j) as ex:
        for name, st, why in ex.map(lambda nf: run(*nf), muts):      # printed as each finishes, in order
            out.append((name, st, why)); print(f"{name:<12} {st:<7} {why}", flush=True)
    bad = [o for o in out if o[1] in ("MISSED", "NO-OP")]
    print(f"\n{len(out) - len(bad)}/{len(out)} caught" + (f"; not caught: {[b[0] for b in bad]}" if bad else ""))
    sys.exit(1 if bad else 0)
