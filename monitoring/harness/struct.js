// The page's structure as a reader meets it: every tab's sections, the element ids inside each, and the words a reader
// sees before opening any fold against the words in all of them (v144; the review command's section map is checked
// against this).
//   NODE_PATH=/opt/node22/lib/node_modules node monitoring/harness/struct.js <abs path to html> [--ids]
// --ids also lists every element id per section. Ids outside the tabs (header, footer) are listed first.
const { chromium } = require("playwright");
(async () => {
  const file = process.argv[2], withIds = process.argv.includes("--ids");
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto("file://" + file);
  await p.waitForTimeout(1200);
  const outside = await p.evaluate(() => [...document.querySelectorAll("body [id]")]
    .filter(e => !e.closest(".panel") && e.id !== "D").map(e => e.id));
  console.log("Outside the tabs: " + outside.join(", "));
  let totV = 0, totA = 0;
  for (const t of ["macro", "funds", "port", "budget", "report"]) {
    await p.click("#t-" + t);
    await p.waitForTimeout(300);
    const rows = await p.evaluate(([t, withIds]) => {
      const pn = document.getElementById("p-" + t), out = [];
      // Text inside a closed <details> is folded: neither its own text nor its children's is visible.
      const hidden = e => !e.checkVisibility() || e.matches("details:not([open])")
        || !!e.closest("details:not([open]) > :not(summary)");
      pn.querySelectorAll(":scope > section").forEach((s, i) => {
        let vis = 0, all = 0;
        const it = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
        while (it.nextNode()) {
          const n = it.currentNode, k = n.textContent.trim().split(/\s+/).filter(Boolean).length;
          all += k;
          if (n.parentElement && !hidden(n.parentElement)) vis += k;
        }
        const lab = ((s.querySelector(".eyebrow") || s.querySelector("h3") || {}).innerText || "").replace(/\s+/g, " ");
        const h2 = ((s.querySelector("h2") || {}).innerText || "").replace(/\s+/g, " ").slice(0, 70);
        out.push({ line: `${i + 1}. [${lab}] ${h2}`, vis, all,
                   ids: withIds ? [...s.querySelectorAll("[id]")].map(e => e.id).join(", ") : "" });
      });
      return out;
    }, [t, withIds]);
    const v = rows.reduce((a, r) => a + r.vis, 0), a = rows.reduce((x, r) => x + r.all, 0);
    totV += v; totA += a;
    console.log(`\n== ${t}: ${rows.length} sections, ${v} words visible of ${a}`);
    for (const r of rows) {
      console.log(`  ${r.line}  (${r.vis} visible / ${r.all})`);
      if (r.ids) console.log(`     ids: ${r.ids}`);
    }
  }
  console.log(`\nAll tabs: ${totV} words visible of ${totA}.`);
  await b.close();
})();
