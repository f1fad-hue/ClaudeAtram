"""What two held-out funds would do if admitted (2026-10-22), on the engine's own basis,
and what a disputed fee on an admitted fund would do (2026-10-23).

Run: python3 model/heldout_sens.py (several minutes from v139: A and B are searched over every 5%-grid mix of
twelve funds, 84,672,315 of them, for each held-out fund).
Its results are recorded in engine.py as useq_w_* and gbi_w_*, and in Global
Allocation's fee note; re-run it when any of those fees, or the universe, change.

Imports the engine, builds the held-out fund with build_fund() and the factor model,
re-binds the search's globals to the eleven funds plus that one, and re-runs the rule
for A (the 10-year view), B (the 1/3/5/10-year view) and D (B's view, Nasdaq Equity Income the
largest of two to five funds; v96, re-set v99). The 50%-pinned C left with its retirement in
v101; the C of v125, the income portfolio, holds only its five named funds (the four income payers and
the money market), so no held-out fund can enter it until it is admitted. The
trust fee of Global Bond Income is read from the engine (gbi_trust_listed; 0.90 typed here
until v113, when ATRAM's own page was found at 1.00). For the disputed fee it rebuilds the admitted fund in place and
re-runs the same three."""
import json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E

def spec_useq(trust):
    return {"id": "X_USEQ", "name": "ATRAM US Equity Opportunity Feeder Fund", "short": "US Equity Opportunity",
            "ccy": "PHP (unhedged)", "region": "US", "target": "Franklin U.S. Opportunities", "target_verified": False,
            "fee_feeder": trust, "fee_target": 0.85, "fee_note": "", "gross_usd": E.MACRO["ltcma_us_eq"] + E.MACRO["ndx_growth_premium"],
            "gross_note": "", "vol_beta": 1.15, "fx_exposed": True, "macro_tilt": {"rates": -0.30, "energy": -0.10},
            "dd_k_adj": 0.10, "cash_like": False, "dd_k_why": "", "trend_market": "ATRQIAP"}

def spec_gbi(target):
    return {"id": "X_GBI", "name": "ATRAM Global Bond Income Feeder Fund", "short": "Global Bond Income",
            "ccy": "PHP (unhedged)", "region": "GLOBAL_ALLOC", "target": "PIMCO GIS Diversified Income", "target_verified": False,
            "fee_feeder": E.MACRO["gbi_trust_listed"], "fee_target": target, "fee_note": "", "gross_usd": E.MACRO["ltcma_us_ig"],
            "gross_note": "", "vol_beta": 5.0 / E.SP_VOL_LT, "fx_exposed": True, "macro_tilt": {"rates": -0.30, "energy": 0.0},
            "dd_k_adj": 0.0, "cash_like": False, "dd_k_why": "", "equity_share": 0.0, "trend_market": None}

LOAD = {"X_USEQ": {"G": 17.5, "GW": 11.0, "RG": 4.5}, "X_GBI": {"G": 1.5, "CY": 1.0, "RG": 4.0}}

def run(spec):
    E.FACTOR_LOADINGS[spec["id"]] = LOAD[spec["id"]]
    fb = E.build_fund(spec)
    specs = E.FUNDS + E.ADD_FUNDS + [spec]
    fc = E.factor_corr(specs)
    n = len(specs)
    C = [[E.CORR_U[i][j] if i < n - 1 and j < n - 1 else (1.0 if i == j else round(fc[i][j], 2)) for j in range(n)] for i in range(n)]
    assert E._chol_pd(C)
    E._UF, E._US, E._UC = E.F + E.F_ADD + [fb], specs, C
    E._UN = n; E._VOL = [f["vol"] for f in E._UF]; E._ADJ = [f["dd_k_adj"] for f in specs]
    E._CASH = [f["cash_like"] for f in specs]
    # v139: A and B over every 5%-grid mix of the funds (no cap, floor or fund limit), by the engine's vectorised search
    pk = E.univ_scan({"a": ("net_10y", E.DD_CAP), "b": ("net_macro", E.DD_CAP)})[0]
    pk["d"] = E._Pick()                      # D: Nasdaq Equity Income the largest of two to five funds
    for seq, (idx, u) in enumerate(E.d_mixes()):
        pk["d"].add(E._measure(idx, u, ["net_macro"])[0] + (seq, idx, u))
    out = {}
    for k in "abd":
        w, band, win = pk[k].result()
        out[k] = {"w": [round(x * 100) for x in w], "cagr": win[0], "dd": win[1], "new_w": round(w[-1] * 100)}
    return fb, out

def run_refee(fid, trust):
    """Re-run A and B with an admitted fund rebuilt at a different trust fee."""
    return run_override(fid, fee_feeder=trust)

def run_override(fid, **over):
    """Re-run A, B and D with an admitted fund rebuilt with any fee overridden (v93: also
    the target-fund charge, for a disputed share class; D from v96; C left in v101)."""
    ix = E.UNIV_IDS.index(fid)
    spec = dict(E.UNIV[1][ix], **over)
    fb = E.build_fund(spec)
    E._UF = E.UNIV[0][:ix] + [fb] + E.UNIV[0][ix + 1:]
    E._US, E._UC, E._UN = E.UNIV[1], E.UNIV[2], len(E.UNIV[1])
    E._VOL = [f["vol"] for f in E._UF]; E._ADJ = [f["dd_k_adj"] for f in E._US]
    E._CASH = [f["cash_like"] for f in E._US]
    # v139: A and B over every 5%-grid mix of the funds (no cap, floor or fund limit), by the engine's vectorised search
    pk = E.univ_scan({"a": ("net_10y", E.DD_CAP), "b": ("net_macro", E.DD_CAP)})[0]
    pk["d"] = E._Pick()                      # D: Nasdaq Equity Income the largest of two to five funds
    for seq, (idx, u) in enumerate(E.d_mixes()):
        pk["d"].add(E._measure(idx, u, ["net_macro"])[0] + (seq, idx, u))
    out = {}
    for k in "abd":
        w, band, win = pk[k].result()
        out[k] = {"w": [round(x * 100) for x in w], "cagr": win[0], "dd": win[1], "fund_w": round(w[ix] * 100)}
    E._UF = E.UNIV[0]
    return fb, out

if __name__ == "__main__":
    shorts = [f["short"] for f in E.FUNDS + E.ADD_FUNDS]
    res = {}
    got = {}    # v124: every figure the engine records from this run, to be held equal to it below
    for lab, sp in (("useq_listed", spec_useq(E.MACRO["useq_trust_listed"])), ("useq_peer", spec_useq(E.MACRO["useq_trust_peer"])),
                    ("gbi_inst", spec_gbi(0.69)), ("gbi_retail", spec_gbi(1.59))):
        t = time.time(); fb, out = run(sp); res[lab] = out
        for k in "abd":
            got[{"useq_listed": f"useq_w_{k}_listed", "useq_peer": f"useq_w_{k}_peer",
                 "gbi_inst": f"gbi_w_{k}_low", "gbi_retail": f"gbi_w_{k}_high"}[lab]] = out[k]["new_w"]
        print(f"{lab:12} fund net base {fb['net_base']} 10y {fb['net_10y']} macro {fb['net_macro']} vol {fb['vol']} dd {fb['dd_macro']}  ({time.time()-t:.0f}s)")
        for k, v in out.items():
            mix = ", ".join(f"{x}% {s}" for x, s in zip(v["w"], shorts + [fb["short"]]) if x)
            print(f"   {k.upper()}: {v['new_w']}% of it  | {mix}  {v['cagr']}% / {v['dd']}%")
    # Asia Equity Opportunity's trust fee (v98): 1.18% carried from its KIIDS, 1.50% on ATRAM's fund
    # page (one source). Global Allocation's 1.50% case, run here from 2026-10-22, is now the fee
    # the engine carries, so it left this script.
    t = time.time(); fb, out = run_refee("ATRASEQ", E.MACRO["aseq_trust_page"])
    print(f"aseq_150     fund net base {fb['net_base']} 10y {fb['net_10y']} macro {fb['net_macro']}  ({time.time()-t:.0f}s)")
    for k, v in out.items():
        mix = ", ".join(f"{x}% {s}" for x, s in zip(v["w"], shorts) if x)
        print(f"   {k.upper()}: {v['fund_w']}% of it  | {mix}  {v['cagr']}% / {v['dd']}%")
    # Global Infra Equity's target charge (v93): 0.80% on ATRAM's fact sheet matches no HSBC class
    # found; the IC class's 1.00% (estimated) and the BC GBP class's 1.10% are the alternatives.
    for i_, chg in enumerate(E.MACRO["ginf_target_alt"]):
        t = time.time(); fb, out = run_override("M_GINF", fee_target=chg)
        got[("ginf_net_alt", i_)] = fb["net_macro"]
        for k in "abd":
            got[(f"ginf_w_{k}_alt", i_)] = out[k]["fund_w"]; got[(f"ginf_cagr_{k}_alt", i_)] = out[k]["cagr"]
        print(f"ginf_{round(chg * 100)}     fund net base {fb['net_base']} 10y {fb['net_10y']} macro {fb['net_macro']}  ({time.time()-t:.0f}s)")
        for k, v in out.items():
            mix = ", ".join(f"{x}% {s}" for x, s in zip(v["w"], shorts) if x)
            print(f"   {k.upper()}: {v['fund_w']}% of it  | {mix}  {v['cagr']}% / {v['dd']}%")
    # Asian Multi-Asset Income: 1.50% carried, 1.20% on the October 2025 KIID (2026-10-28).
    t = time.time(); fb, out = run_refee("ATRAMIP", E.MACRO["amip_trust_alt"])
    for k in "abd": got[f"amip_w_{k}_alt"] = out[k]["fund_w"]
    print(f"amip_alt     fund net base {fb['net_base']} 10y {fb['net_10y']} macro {fb['net_macro']}  ({time.time()-t:.0f}s)")
    for k, v in out.items():
        mix = ", ".join(f"{x}% {s}" for x, s in zip(v["w"], shorts) if x)
        print(f"   {k.upper()}: {v['fund_w']}% of it  | {mix}  {v['cagr']}% / {v['dd']}%")
    # v124: THE ENGINE'S RECORD OF THIS RUN MUST BE THIS RUN. From v119 to v123 the page printed what-if weights from an
    # older run (US Equity Opportunity's B at the peer fee, D at the listed fee, Global Bond Income's D at the high fee,
    # Global Infra Equity's B and D figures), because nothing compared the two. Re-record, re-date (heldout_run_date)
    # and re-run until this passes.
    rec = lambda key: E.MACRO[key[0]][key[1]] if isinstance(key, tuple) else E.MACRO[key]
    bad = [(k, rec(k), v) for k, v in got.items() if abs(rec(k) - v) > 1e-9]
    print(f"\nrecorded figures that differ from this run: {bad if bad else 'none'} ({len(got)} compared)")
    sys.exit(1 if bad else 0)
