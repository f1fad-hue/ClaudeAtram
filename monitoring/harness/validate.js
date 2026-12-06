// Page validator (rebuilt 2026-11-03, v88): loads the dashboard in Chromium at phone
// widths, opens every tab, and checks what a reader sees against the embedded payload.
//   NODE_PATH=/opt/node22/lib/node_modules node monitoring/harness/validate.js <abs path to html> [--live]
// --live: the published copy, where the host adds the viewport meta; locally it is only
// required with --live. Exit code 1 on any failure.
const { chromium } = require("playwright");
const file = process.argv[2], live = process.argv.includes("--live");
(async () => {
  const b = await chromium.launch();
  const rows = [], fail = [];
  const ck = (label, ok, detail) => { rows.push(`${ok ? "PASS" : "FAIL"}  ${label}` + (detail ? `\n      ${detail}` : "")); if (!ok) fail.push(label); };
  for (const width of [412, 360]) {
    const p = await b.newPage({ viewport: { width, height: 900 } });
    const errs = [];
    p.on("pageerror", e => errs.push(String(e)));
    p.on("console", m => { if (m.type() === "error") errs.push(m.text()); });
    await p.goto("file://" + file);
    await p.waitForTimeout(700);
    const tabs = await p.$$eval("button.tab", xs => xs.map(x => x.dataset.p));
    for (const t of tabs) { await p.click(`#t-${t}`); await p.waitForTimeout(150); }
    const info = await p.evaluate(() => {
      const D = JSON.parse(document.getElementById("D").textContent);
      const nav = document.querySelector("nav"), cs = nav ? getComputedStyle(nav) : null;
      const ids = [...document.querySelectorAll("[id]")].map(e => e.id);
      const dup = ids.filter((x, i) => ids.indexOf(x) !== i);
      const emptyNum = [...document.querySelectorAll(".num")].filter(e => !e.textContent.trim()).map(e => e.id || e.className);
      const text = document.body.innerText + " " + [...document.querySelectorAll(".panel")].map(x => x.textContent).join(" ");
      const ext = [...document.querySelectorAll("[src],[href]")].map(e => e.getAttribute("src") || e.getAttribute("href"))
        .filter(u => /^(https?:)?\/\//.test(u));
      const vs = [...document.querySelectorAll("#vswt tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim()));
      return {
        D, nav: cs && cs.position === "fixed" && cs.bottom === "0px", viewport: !!document.querySelector('meta[name="viewport"]'),
        panels: document.querySelectorAll(".panel").length, dup, emptyNum,
        bad: (text.match(/\bNaN\b|\bundefined\b|Invalid Date|null%|- \+|\+-\d/g) || []).slice(0, 5),
        dashes: [...document.querySelectorAll(".num, .lede")].filter(e => e.textContent.trim() === "—").map(e => e.id).slice(0, 8),
        http: ext.filter(u => !u.startsWith("https://")),
        hscroll: document.documentElement.scrollWidth > window.innerWidth + 1,
        // v114: the tabs fill the bar edge to edge in equal widths (a stale six-column grid left a gap)
        tabfit: (() => { const bar = document.querySelector(".navin"), ts = [...document.querySelectorAll("button.tab")];
          if (!bar || !ts.length) return false; const r = bar.getBoundingClientRect(), w = ts.map(t => t.getBoundingClientRect());
          return Math.abs(w[0].left - r.left) < 1.5 && Math.abs(w[w.length - 1].right - r.right) < 1.5
            && w.every(x => Math.abs(x.width - r.width / ts.length) < 1.5); })(),
        donuts: ["donutA", "donutB", "donutC"].map(i => !!document.querySelector(`#${i} svg`)),
        dgone: !document.getElementById("donutD") && !document.getElementById("dsec") && !document.getElementById("rdcard"),
        vs, shorts: D.portfolio_b.shorts,
        gaugenow: (document.getElementById("gaugenow") || {}).textContent,
        lede: (document.getElementById("pblede") || {}).textContent || "",
        clede: (document.getElementById("clede") || {}).textContent || "",
        ccount: [...document.querySelectorAll("#ccount tbody tr")].map(r => r.textContent.trim()),
        cpay: [...document.querySelectorAll("#cpay tbody tr")].map(r => r.textContent.trim()),
        inc: [...document.querySelectorAll("#inctab tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim())),
        ptabInc: [...document.querySelectorAll("#ptab tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim()))
                   .filter(r => /^Payout (yield, trailing|a year on)/.test(r[0])),
        ptabFw: [...document.querySelectorAll("#ptab tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim()))
                   .filter(r => /^(Payout yield, next|Payout, next vs)/.test(r[0])),
        payvs: [...document.querySelectorAll("#payvs tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim())),
        pr: [...document.querySelectorAll("#prtab tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim())),
        fpay: [...document.querySelectorAll("#fpay tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim())),
        fpayd: [...document.querySelectorAll("#rail .fpayd")].map(e => e.textContent.trim()),
        roles: [...document.querySelectorAll("#rail .slide .role")].map(e => e.textContent.trim()),
        gthead: ((document.getElementById("gthead") || {}).textContent || "").trim(),
        fpaynote: ((document.getElementById("fpaynote") || {}).textContent || "").replace(/\s+/g, " "),
        ddh: [...document.querySelectorAll("#ddtab thead th")].map(c => c.textContent.trim()),
        ddnote: (document.querySelector("#ddbarnote") || {}).textContent || "",
        ddw: [...document.querySelectorAll("#ddtab tbody tr")].map(r => [...r.cells].map(c => c.textContent.trim()))
               .find(r => r[0].startsWith("Weight")) || [],
        // v119: every surface that shows a macro driver, for the retired 1-10 scale; v120: and every regional one
        drvtxt: ["#drivers", "#dptab", "#dpnote", "#ddy1", "#ddy1note", "#ddy1why", "#ddval", "#ddvalnote", "#ddguards",
                 "#rtab", "#rwhy", "#abytab"]
          .map(q => (document.querySelector(q) || {}).textContent || "").join(" ")
          + " " + (((document.getElementById("dvgeo") || {}).parentElement || {}).textContent || ""),
        drvh: [...document.querySelectorAll("h3")].map(h => h.textContent).filter(t => /Macro drivers|Market valuation/.test(t)),
        // v122: every section on every tab, after each tab has been opened: its text, and any element in it left empty
        // v128 (owner, 23 Nov: "make the page/tabs concise"): the words each paragraph shows before its folded part
        shown: [...document.querySelectorAll(".panel p, .panel li, .panel div.note")]
          .filter(e => !e.closest("table, details:not([open]), .src, .cat") && !e.querySelector("p"))
          .map(e => { const c = e.cloneNode(true); c.querySelectorAll("details:not([open])").forEach(d => d.remove());
                      return [(c.textContent.match(/\S+/g) || []).length, (e.id ? "#" + e.id : e.tagName) + " " + c.textContent.trim().slice(0, 50)]; }),
        folds: document.querySelectorAll(".panel details.more").length,
        secs: [...document.querySelectorAll(".panel section")].map(s => ({
          tab: s.closest(".panel").id, eb: ((s.querySelector(".eyebrow") || {}).textContent || "").trim().slice(0, 40),
          n: s.textContent.trim().length,
          empty: [...s.querySelectorAll("[id]")].filter(x => !x.textContent.trim() && !x.querySelector("svg,canvas")).map(x => x.id) })),
      };
    });
    const D = info.D;
    ck(`[${width}px] no JavaScript errors after opening every tab`, errs.length === 0, errs.slice(0, 3).join(" | "));
    ck(`[${width}px] no horizontal scroll`, !info.hscroll);
    ck(`[${width}px] the tabs fill the bottom bar in equal widths, edge to edge`, info.tabfit);
    if (width !== 412) { await p.close(); continue; }
    // v107 (owner, 16 Nov): the Volatility tab retired - five tabs, its drawdown model on the Portfolios tab
    ck("five tabs, five panels, no Volatility tab, the tab bar fixed to the bottom",
      tabs.length === 5 && info.panels === 5 && info.nav && !tabs.includes("vol"), `${tabs}`);
    ck("viewport meta present" + (live ? "" : " (required only on the live copy)"), info.viewport || !live);
    ck("no NaN, undefined, Invalid Date or malformed sign in any panel", info.bad.length === 0, `${info.bad}`);
    ck("no placeholder dash left in a figure or lede", info.dashes.length === 0, `${info.dashes}`);
    ck("no empty figure", info.emptyNum.length === 0, `${info.emptyNum.slice(0, 6)}`);
    ck("no duplicate element ids", info.dup.length === 0, `${info.dup.slice(0, 5)}`);
    ck("every external reference is https", info.http.length === 0, `${info.http.slice(0, 3)}`);
    // v125 (owner, 23 Nov): C is the dividend-income portfolio - two to five of the income funds and the money market
    // v142 (owner, 3 Dec: "Then remove portfolio D and do house cleanup"): three donuts, D's section and card gone
    ck("three donuts drawn, A, B and C, and nothing of D left on the page", info.donuts.length === 3 && info.donuts.every(Boolean)
      && info.dgone && !("portfolio_d" in D), `${info.donuts} ${info.dgone}`);
    const W = { A: D.portfolio_a.weights, B: D.portfolio_b.weights, C: D.portfolio_c.weights };
    const shown = info.vs.map(r => [r[0], r.slice(1).map(c => c === "–" ? 0 : parseInt(c))]);
    const want = info.shorts.map((s, i) => [s, [W.A[i], W.B[i], W.C[i]]]).filter(x => x[1].some(Boolean));
    ck("the A-B-C weights table is the payload's, row for row", JSON.stringify(shown) === JSON.stringify(want),
      `${JSON.stringify(shown)} vs ${JSON.stringify(want)}`);
    ck("the Report's gauge is the payload's", info.gaugenow === D.gauge.toFixed(2), `${info.gaugenow} vs ${D.gauge}`);
    const pc = x => x.toFixed(2) + "%";
    const cmix = D.portfolio_c.weights.map((w, j) => [w, j]).filter(x => x[0]).map(([w, j]) => `${w}% ${D.portfolio_b.shorts[j]}`);
    const cbc = D.portfolio_c.by_count, cpy = D.portfolio_c.payout, cf = D.portfolio_c.funds;
    const cpRows = info.cpay.filter((_, i) => i % 2 === 0), cpSub = info.cpay.filter((_, i) => i % 2 === 1);
    ck("Portfolio C's section states its mix, 1/3/5/10-year CAGR and drawdown, a row per fund count with C's marked, and what each of its funds pays",
      cmix.length === D.portfolio_c.n_funds && cmix.every(x => info.clede.includes(x)) && info.clede.includes(pc(D.portfolio_c.macro.cagr))
      && info.clede.includes("\u2212" + Math.abs(D.portfolio_c.macro.maxdd).toFixed(1) + "%")
      && info.ccount.length === 2 * cbc.length && info.ccount.filter(t => t.includes("\u2190 C")).length === 1
      && info.ccount.findIndex(t => t.includes("\u2190 C")) === 2 * cbc.findIndex(b => b.n === D.portfolio_c.n_funds)
      && info.cpay.length === 2 * cf.length
      && cf.every(id => { const k = cpRows.findIndex(t => t.startsWith(D.portfolio_b.shorts[D.portfolio_b.ids.indexOf(id)]));
           const w = D.portfolio_c.weights[D.portfolio_b.ids.indexOf(id)];
           return k >= 0 && cpRows[k].includes(cpy[id].freq ? cpy[id].freq.replace(/^./, c => c.toUpperCase()) : "No payout")
             && cpRows[k].endsWith(w ? w + "%" : "\u2013") && cpSub[k].includes(cpy[id].sources); }),
      info.clede.slice(0, 200));
    // v131 (owner, 23 Nov): C's stock cap by the owner's age, stated in its lede
    const PCv = D.portfolio_c;
    ck("Portfolio C's lede states the age rule, the cap at the owner's age, the next step and C's stock share",
      info.clede.includes(`at most ${PCv.age_rule} less your age in stocks`) && info.clede.includes(`${PCv.equity_cap}% at ${PCv.age}`)
      && info.clede.includes(`${PCv.equity_cap - 1}% from`) && info.clede.includes(PCv.stock_pct.toFixed(1).replace(/\.0$/, "") + "% in stocks")
      && PCv.stock_pct <= PCv.equity_cap, info.clede.slice(0, 240));
    // v128 (owner, 23 Nov): concise - no paragraph shows more than 90 words before its "More"
    const longest = info.shown.reduce((a, x) => x[0] > a[0] ? x : a, [0, ""]);
    ck("every paragraph on every tab shows 90 words or fewer, the rest folded under More",
      longest[0] <= 90 && info.folds > 20, `longest ${longest[0]} words: ${longest[1]}; ${info.folds} folds`);
    // v126 (owner, 23 Nov): each portfolio's income over the trailing 12 months, in the headline table and its own card
    const INCp = ["portfolio_a", "portfolio_b", "portfolio_c"].map(k => D[k].income);
    const pz = v => "\u20b1" + v.toLocaleString("en-US");
    const tot = info.inc.find(r => r[0].startsWith("A year, at the targets")), net = info.inc.find(r => r[0].startsWith("A year, net"));
    const payF = D.portfolio_b.ids.filter(id => D.fund_payout[id].freq && INCp.some(x => x.funds.some(r => r.id === id)));
    ck("the income card and the headline table show each portfolio's trailing-12-month payout, fund by fund, at both rates",
      !!tot && !!net && INCp.every((x, k) => tot[k + 1].includes(pz(x.per_1m)) && tot[k + 1].includes(x.ttm_pct.toFixed(2) + "%")
                                   && net[k + 1].includes(pz(x.per_1m_net)) && net[k + 1].includes(x.net_pct.toFixed(2) + "%"))
      && payF.every(id => { const r = info.inc.find(c => c[0].startsWith(D.portfolio_b.shorts[D.portfolio_b.ids.indexOf(id)]));
           return r && INCp.every((x, k) => { const f = x.funds.find(q => q.id === id); return r[k + 1] === (f ? pz(f.per_1m) : "\u2013"); }); })
      && info.ptabInc.length === 2 && INCp.every((x, k) => info.ptabInc[0][k + 1] === x.ttm_pct.toFixed(2) + "%" && info.ptabInc[1][k + 1] === pz(x.per_1m)),
      JSON.stringify(tot) + " " + JSON.stringify(info.ptabInc));
    // v129 (owner, 23 Nov): the payout over the last 12 months against the year before (v127's 1-year return retired)
    const f2 = v => v == null ? "\u2013" : v.toFixed(2) + "%";
    const sg = v => v == null ? "\u2013" : (v > 0 ? "+" : v < 0 ? "\u2212" : "") + Math.abs(v).toFixed(2) + "pp";
    const prY = info.inc.find(r => r[0].startsWith("A year, at " + D.payout_prior_label));
    const payH = D.portfolio_b.ids.filter(id => D.fund_payout[id].freq && INCp.some(x => x.funds.some(r => r.id === id)));
    const y1v = v => v == null ? "\u2013" : "~" + v.toFixed(1) + "%";
    ck("each portfolio's payout a year earlier, and each paying fund's 2025, last 12 months and next 12 months, are the payload's",
      !!prY && INCp.every((x, k) => prY[k + 1].includes(pz(x.prior_per_1m)) && prY[k + 1].includes(f2(x.prior_pct)))
      && info.pr.length === payH.length && !info.inc.some(r => /^1-year return/.test(r[0]))
      && payH.every((id, i) => { const f = D.fund_payout[id];
           return info.pr[i][0].startsWith(D.portfolio_b.shorts[D.portfolio_b.ids.indexOf(id)])
             && info.pr[i][1] === y1v(f.prior) && info.pr[i][2] === y1v(f.ttm) && info.pr[i][3] === y1v(f.fwd); }),
      JSON.stringify(prY) + " " + JSON.stringify(info.pr[0]));
    // v130 (owner, 23 Nov: "dividend payout 12 ttm vs dividend payout 1yr forecast"; "Make it vs"): the versus table
    ck("the payout versus table sets each portfolio's last 12 months against its next 12, with the change, as the payload has them",
      info.payvs.length === 3 && info.ptabFw.length === 2
      && INCp.every((x, k) => { const r = info.payvs[k];
           return r[0] === ["A", "B", "C"][k] && r[1].startsWith(f2(x.ttm_pct)) && r[1].includes(pz(x.per_1m)) && r[2] === "vs"
             && r[3].startsWith(f2(x.fwd_pct)) && r[3].includes(pz(x.fwd_per_1m)) && r[4].startsWith(sg(x.fwd_change_pp))
             && info.ptabFw[0][k + 1] === f2(x.fwd_pct) && info.ptabFw[1][k + 1] === sg(x.fwd_change_pp); }),
      JSON.stringify(info.payvs[0]) + " " + JSON.stringify(info.ptabFw));
    // v146 (owner, 6 Dec: "Update the funds with 12months ttm vs 12months forward"; "Funds tab"): each paying fund's
    // last 12 months against its next 12, in pesos and the change; the non-payers in one row; each slide's line
    const FALLv = D.funds.concat(D.portfolio_b.funds), FPv = D.fund_payout, payv = FALLv.filter(f => FPv[f.id].freq);
    const y1f = v => v == null ? "\u2013" : "~" + v.toFixed(1) + "%";
    const sg1 = v => (v > 0 ? "+" : v < 0 ? "\u2212" : "") + Math.abs(v).toFixed(1) + "pp";
    const slideW = f => { const p = FPv[f.id]; return p.freq ? p.freq[0].toUpperCase() + p.freq.slice(1) + " \u00b7 " + y1f(p.ttm)
                                                               + " \u2192 " + y1f(p.fwd) : "None"; };
    const lastR = info.fpay[info.fpay.length - 1] || [""];
    const fpd = new Date(D.payout_ttm_date + "T00:00:00").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
    ck("the Funds tab sets each paying fund's last 12 months against its next 12, in pesos with the change, as the payload has them; each slide agrees",
      info.fpay.length === payv.length + 1 && payv.length > 0
      && payv.every((f, i) => { const r = info.fpay[i], p = FPv[f.id];
           return r[0] === f.short + p.freq && r[1] === y1f(p.ttm) + pz(p.per_1m) && r[2] === "vs"
             && (p.fwd == null ? r[3] === "\u2013" && r[4] === "\u2013"
                 : r[3] === y1f(p.fwd) + pz(p.fwd_per_1m)
                   && r[4] === sg1(p.fwd_change_pp) + (p.fwd_per_1m >= p.per_1m ? "+" : "\u2212") + pz(Math.abs(p.fwd_per_1m - p.per_1m))); })
      && lastR[0].startsWith("Pay nothing out: ") && FALLv.filter(f => !FPv[f.id].freq).every(f => lastR[0].includes(f.short))
      && info.fpayd.length === FALLv.length && FALLv.every((f, i) => info.fpayd[i] === slideW(f))
      && info.fpaynote.includes(fpd) && payv.filter(f => FPv[f.id].fwd == null).every(f => info.fpaynote.includes(f.short)),
      JSON.stringify(info.fpay[0]) + " " + JSON.stringify(info.fpayd.slice(0, 3)) + " " + info.fpaynote.slice(0, 80));
    // v147: a slide's role line is a claim. A superlative in one must be borne out by the payload: Global Technology's
    // typed "at the deepest drawdown" stood after Global Consumer Trends, deeper, joined the sheet. Any other superlative
    // fails until a test for it is written here.
    const mmv = D.macro;
    const roleBad = FALLv.map((f, i) => [f, info.roles[i] || ""]).filter(([f, r]) =>
      (r.match(/\b(deepest|most volatile|cheapest|highest|lowest|largest|smallest|least|most|best|worst)\b/gi) || []).some(w => {
        const k = w.toLowerCase();
        if (k === "deepest") return !(/deepest drawdown/.test(r) && FALLv.every(g => g.dd_macro >= f.dd_macro));
        if (k === "most volatile") return !FALLv.every(g => g.vol <= f.vol);
        if (k === "cheapest") return !(/cheapest earnings/.test(r) && f.id === "ATRASEQ"
          && [mmv.spx_fwd_pe, mmv.ndx_fwd_pe, mmv.sxxp_fwd_pe].every(x => mmv.asia_fwd_pe < x));
        return true; })).map(([f, r]) => `${f.short}: ${r}`);
    const gtv = FALLv.find(f => f.id === "ATRGTEC");
    const gtBad = (/deepest drawdown/.test(info.gthead) && !FALLv.every(g => g.dd_macro >= gtv.dd_macro))
      || (/most rate-sensitive/.test(info.gthead) && !FALLv.every(g => g.tilt_rates >= gtv.tilt_rates));
    ck("each fund slide's role line, and the Report's Global Technology heading, claim a superlative only where the payload bears it out",
      info.roles.length === FALLv.length && roleBad.length === 0 && !gtBad && /Global Technology/.test(info.gthead),
      roleBad.join(" | ") || `${info.roles.length} roles; ${info.gthead}`);
    // v112 (owner, 17 Nov): the gauge reads months 1-6 and 7-12, years 2-3 and 4-5 at 10/10/40/40, the 10-year anchor beside them
    const G = D.dd_gauge;
    ck("the Budget tab's gauge table shows months 1-6, 7-12, years 2-3, 4-5 at their weights and the 10-year anchor unweighted",
      info.ddh.length === 6 && info.ddw.slice(1).join() === G.views.map(h => (G.w[h] * 100).toFixed(0) + "%").concat(["anchor"]).join()
      && G.views.join() === "6M,12M,3Y,5Y", `${info.ddh} | ${info.ddw}`);
    // v117: the band sentence read the width of the LOWEST band (1.00-2.20, so "each 1.20 below 2.80") as the step down.
    const sw = G.step_w.toFixed(2), nt = info.ddnote.replace(/\s+/g, " ");
    ck("the Budget tab's band sentence states the payload's step width both ways",
      nt.includes(`each ${sw} below`) && nt.includes(`each ${sw} above`), nt.slice(0, 220));
    // v119 (owner, 21 Nov: "Macroeconomics drivers update it 1-5 guauge. No more 1-10."): no driver surface prints
    // the retired 1-10 scale, its 5.5 neutral or a "research scale" label, and the tables are headed 1-5.
    // v120 ("Regional driver update them to 1-5 gauge"): nor does the regional ranking or the year-by-year table.
    const old10 = info.drvtxt.match(/\b1[–-]10\b|\/ 10\b|research scale|5\.5 neutral/g) || [];
    ck("no macro driver or regional surface shows the retired 1-10 scale; the driver and valuation tables are headed 1-5, 3 neutral",
      old10.length === 0 && info.drvh.length === 2 && info.drvh.every(t => t.includes("1–5 (3 neutral)")),
      `${old10.slice(0, 3)} | ${info.drvh}`);
    // v122: the review covers every tab, so the check does too - each section renders, none is a stub, and no element in
    // it is left empty (the postponed list only while the payload has nothing postponed)
    const tabsSeen = new Set(info.secs.map(x => x.tab));
    const stubs = info.secs.filter(x => x.n < 150 || x.empty.some(id => !(id === "postponed" && !(D.postponed || []).length)));
    ck(`every section on all ${tabsSeen.size} tabs renders (${info.secs.length} sections), none a stub and nothing in it left empty`,
      tabsSeen.size === 5 && info.secs.length >= 29 && stubs.length === 0,
      stubs.map(x => `${x.tab}/${x.eb || "?"}: ${x.n} chars, empty ${x.empty}`).slice(0, 3).join(" | "));
    ck("the Portfolios lede states A's 10-year, B's and C's 1/3/5/10-year CAGR",
      [pc(D.portfolio_a.ten.cagr), pc(D.portfolio_b.macro.cagr), pc(D.portfolio_c.macro.cagr)].every(x => info.lede.includes(x)),
      info.lede.slice(0, 160));
    // v144 (owner, 4 Dec: "Update the ATRAM review ... that covers everything in the pages and tabs"): every element id
    // the page renders is named in the review command's section map, so a new section or field cannot go unreviewed.
    const fs = require("fs"), path = require("path");
    const cmd = fs.readFileSync(path.join(__dirname, "..", "REVIEW_COMMAND.md"), "utf8");
    const mapTxt = (cmd.split("## Every section, and the step that covers it")[1] || "").split("## Report template")[0];
    const named = new Set([...mapTxt.matchAll(/`([A-Za-z][\w-]*)`/g)].map(m => m[1]));
    const pageIds = await p.evaluate(() => [...document.querySelectorAll("body [id]")].map(e => e.id)
      .filter(x => x !== "D" && x !== "app" && !/^(t|p)-/.test(x)));
    const unmapped = pageIds.filter(x => !named.has(x)), stale = [...named].filter(x => /^[a-z][A-Za-z0-9]*$/.test(x)
      && !pageIds.includes(x) && !["struct", "validate"].includes(x) && !/\.(js|py)$/.test(x));
    ck(`every element id on the page is in the review command's section map (${pageIds.length} ids), and the map names none the page lacks`,
      unmapped.length === 0 && stale.length === 0, `unmapped: ${unmapped.slice(0, 8)}; not on the page: ${stale.slice(0, 8)}`);
    // v147 (owner, 6 Dec: "Upadate ATRAM review in monitoring/REVIEW_COMMAND.md command prompt that covers and recheck
    // everything in the pages/tabs"): the map is the recheck list, so it must match the page's shape - each id listed
    // under the tab it is on (the header and footer under All), every section holding an id the map names, and the
    // map's section counts, in total and tab by tab, the page's.
    const TABN = { macro: "Macro", funds: "Funds", port: "Portfolios", budget: "Budget", report: "Report" };
    const mapTab = {};
    mapTxt.split("\n").filter(l => /^\| (All|Macro|Funds|Portfolios|Budget|Report) \|/.test(l)).forEach(l => {
      const c = l.split("|"), t = c[1].trim();
      [...c[2].matchAll(/`([A-Za-z][\w-]*)`/g)].forEach(m => (mapTab[m[1]] = mapTab[m[1]] || new Set()).add(t)); });
    const lay = await p.evaluate(TN => {
      const o = { all: [], secs: [] };
      [...document.querySelectorAll("body [id]")].forEach(e => {
        if (e.id === "D" || e.id === "app" || /^(t|p)-/.test(e.id)) return;
        if (!e.closest(".panel > section")) {
          const pn = e.closest(".panel"); o.all.push([e.id, pn ? TN[pn.id.slice(2)] : "All"]); } });
      Object.keys(TN).forEach(t => document.querySelectorAll(`#p-${t} > section`).forEach((s, i) =>
        o.secs.push({ tab: TN[t], i: i + 1, ids: [...s.querySelectorAll("[id]")].map(e => e.id) })));
      return o; }, TABN);
    const wrongTab = lay.secs.flatMap(s => s.ids.filter(id => !(mapTab[id] && mapTab[id].has(s.tab))).map(id => `${s.tab}:${id}`))
      .concat(lay.all.filter(([id, t]) => !(mapTab[id] && (mapTab[id].has("All") || mapTab[id].has(t)))).map(([id, t]) => t + ":" + id));
    const noId = lay.secs.filter(s => !s.ids.some(id => mapTab[id])).map(s => `${s.tab} ${s.i}`);
    const NUMW = w => { const u = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
      "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"],
      t = { twenty: 20, thirty: 30, forty: 40, fifty: 50 }, [a, b] = String(w).toLowerCase().split("-");
      return u.includes(a) ? u.indexOf(a) : (t[a] || NaN) + (b ? u.indexOf(b) : 0); };
    const cnt = mapTxt.match(/Five tabs, ([a-z-]+) sections \(Macro (\d+), Funds (\d+), Portfolios (\d+), Budget (\d+), Report (\d+)\)/);
    const perTab = Object.values(TABN).map(t => lay.secs.filter(s => s.tab === t).length);
    const cntOk = !!cnt && NUMW(cnt[1]) === lay.secs.length && perTab.every((n, k) => +cnt[k + 2] === n);
    ck(`the section map is the recheck list: each id under the tab it is on, every section mapped, and its counts the page's (${lay.secs.length} sections: ${perTab.join("/")})`,
      wrongTab.length === 0 && noId.length === 0 && cntOk,
      `wrong tab: ${wrongTab.slice(0, 6)}; unmapped sections: ${noId}; map says ${cnt ? cnt.slice(1).join("/") : "no count"}`);
    await p.close();
  }
  await b.close();
  console.log(rows.join("\n"));
  console.log(`\n${rows.length} page checks, ${fail.length} failed`);
  process.exit(fail.length ? 1 : 0);
})();
