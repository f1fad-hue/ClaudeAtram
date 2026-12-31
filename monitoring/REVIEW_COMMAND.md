# The review command

The owner's standing instruction for every review. A session told "Run the ATRAM review in
monitoring/REVIEW_COMMAND.md" follows this file, and every change to it is versioned. The runbook
(`monitoring/README.md`) says how; this file says what.

**Rewritten 2026-12-01 (v137)** at the owner's request: "Check and analyze this command prompt to cover
everything the pages and tabs. Update it and make better and recommended." The v132 text is kept in substance.
What the audit of it found, and what changed:

| # | Gap in the v132 command | Found how | Now |
|---|---|---|---|
| 1 | No order of work: a review had to infer the sequence, and the mutation run (about 5 min since v139) blocks edits to four files | v137 run | **Run sheet** (step 0) |
| 2 | Freshness limits scattered across the engine, the audit and the steps | v137 audit of the checks | **One table of clocks** |
| 3 | The traps learned in reviews were only in the runbook's lessons | lessons 155, 192-196 and v137's | **Known traps** checklist (step 8) |
| 4 | No rule for applying the next step a note states, or for when it collides with the model's other rules | v136 (geopolitics at the floor) | Step 4, **stated triggers** |
| 5 | No procedure for a month-end band review or a contract expiry | v137 (both fell on 30 Nov) | **Procedures** section |
| 6 | Sources cited in the notes were not required in the Sources list: v135 and v136 added none | v137 count of the register | Step 7 requires it |
| 7 | The README's data paragraph: v136 rolled its date and left the text describing 23-24 Nov | v137 read of the README | Step 10 requires the rewrite |
| 8 | Stale holdings: no rule for a fund whose country mix sets the model (Global Dividend) | v137, applying the 29 Nov rule | Step 2 |
| 9 | The section map named sections but not the element that fills each, or what to check | v137 run of `struct.js` against the page | **Section map**, with ids and checks |
| 10 | The report back had a list, not a shape | v132-v136 reports | **Report template** |

**v138 (1 Dec, the same day):** a second review on an unchanged data date showed three more gaps, now closed: a
procedure for a same-day review; a monthly release checklist (the euro area's 23 Nov flash PMIs had gone unrecorded for a
week); and three traps (a lost f-string prefix, standard search missing recent items, a missed release).

**v139 (2 Dec):** A and B lost their limits at my request - no single-fund cap, no cash floor, no fund limit. Step 6
states the new rule and asks for each one's largest weight, its cash share and whether B lands on D's mix; step 9 gives
the new run times (the engine about 50 s, the held-out script about 5 minutes) and the numpy requirement.

**v140 (3 Dec), at my request ("Update above the command prompt that covers everything!"):** an audit of this file
against the rendered page and the v138-v140 runs found eight more gaps, now closed:

| # | Gap | Found how | Now |
|---|---|---|---|
| 1 | No clock on a monthly print quoted as "the latest": the euro area's September inflation (3.8%) was published as current for two months, October's 4.0% never carried | v140 read of the inflation note | A **release clock**, enforced by the engine and the audit (each of 18 series' newest month within 45 days) and in the clocks table; step 1 checks every "latest" print against the checklist |
| 2 | The release checklist had no row for the euro area's flash inflation (the last business day or the 1st), Korea's CPI, ADP or the World Bank's and ADB's country updates | v140 | Rows added |
| 3 | No procedure for a rule change: v139's limits went in ten lines of code and some twenty sentences of prose | v139 | **A rule change by the owner**, in Procedures |
| 4 | The section map's Report row stopped at section 6; the page has D, the conclusion and the what-ifs | v140 `struct.js` run | Row rewritten; Feasible set row checks the limit wording |
| 5 | Words fixed in the six-month and year-1 readings ("over its long run", "in correction") went false when the data moved | v140 | Known trap; step 4 covers the readings' wording |
| 6 | A key named `_prev` that is not a role (`wb_ph_gdp_2026_prev`) trips the role-key check; a move written "Brent rose $4.35" reads as a $4.35 price | v140 | Known traps |
| 7 | The run times were stale: the mutation run takes about 5 minutes since v139, not 15 | v139-v140 runs | Step 9 and the run sheet |
| 8 | The web-fetch agent cannot reach news hosts here (DNS), only search | v140 | Before-you-start note |

**v141 (3 Dec, the same day):** run 47 minutes after v140's cut-off, with no session closed. The same-day procedure now
says how a score that just moved is restated as HELD, and that the report opens by naming the next closes.

**v142 (3 Dec):** Portfolio D retired at my request ("Then remove portfolio D and do house cleanup"). The portfolios are
A, B and C throughout: the text block, steps 2, 5, 6, 9 and 11, the section map (29 sections; Report's numbered
sections now six) and the report template. D had held B's mix since v139.

**v145 (4 Dec):** a full review. Three known traps added from it (a superlative in an unkeyed summary, a source named
with digits, a trigger that lands on the floor).

**v146 (6 Dec):** at my request ("Update the funds with 12months ttm vs 12months forward"; "Funds tab"), the Funds tab
sets each paying fund's last 12 months against its next 12: a table (`fpay`) and a line on each slide. Step 3, the
payout clock and the section map (30 sections) cover it.

**v152 (12 Dec), at my request (the same words):** a full review; inflation raised on its stated step. The house-cleanup checks no longer count a Sources title or a comment in the checker's own file as a read (mutant `m_srcdisp`); WTI's last-trade rule now knows the exchange's holidays; the engine's daily diaries moved to the changelog (about 1,450 lines). Two known traps added (a check that reads its own comments; a phrase typed for one session in a general note).

**v153 (13 Dec), at my request ("Update and validate all 22 atram funds and allocations"):** the week's full check of the 22 funds and a validation of A, B and C, all three unchanged. It found no fee or target change, and one missed event: Nuveen's purchase of Schroders on 1 Oct, the owner of Asian Multi-Asset Income's target manager. The full check stays dated 16 Nov (five items not done). Steps 2 and the procedure now search each manager's owner. The 1-year test has its own dated inputs, so the returns can roll without it. One known trap added (a change of control filed by the parent, not the fund).

**v154 (18 Dec), at my request (the same words as v152):** a full review; every score held, and A moved on a near-tie (0.01pp) when the re-quoted VIX board lowered every fund's volatility. Three clocks learned the calendar: the release clock passes a series whose next month is scheduled within 60 days of that month's end (November's PCE, due 23 Dec); Michigan's check passes a first read exactly two weeks old when its final is on the calendar that day; and the VIX strip is re-quoted when its front contract settles, its last contract read by position, not by label. A new engine check pins the clock's year turn, which this review's draft got wrong (the audit's twin had it right). A new audit check holds every input a Sources title names to the payload (mutant `m_srcgone`), and `m_dayref` now finds its sentence in the payload, after going NO-OP at a fifth roll. Seven known traps added (a contract that settles under a label lookup; a scheduled print read as late; a year turn in date arithmetic; a hard bound on a quarter-end table; a direction typed in the page script; "this week" in a note; a dedupe that keeps the oldest title).

**v155 (19 Dec), at my request (the same words as v152):** a full review; volatility raised to 1.44 on its stated step (a VIX close under the long run), the step moved to 18 Dec with its next triggers; A, B and C unchanged. Three audit checks added - the register's PortWatch row and the README's held-out sentence against the payload, and no dated move given to a pronoun - with mutants `m_pwreg`, `m_useqrd` and `m_pronoun`; the release checklist gains US housing starts. One known trap added (a copy of a figure that no check reads) and one extended (the pronoun).

**v156 (22 Dec), at my request (the same words as v152):** a full review; every score held, the peso at a record-low close, Kpler's Hormuz volume refreshed (58% of pre-war, from 82% in October). Each hidden holdings list is now typed once (`LT_NEWEST`) and its reason worked out from its date; the audit gains that check, Global Dividend's own 1-year test and a check on every count of BSP's hikes (mutants `m_ltwhy`, `m_lttwo`, `m_gldvgap`, `m_bsphike`). FedWatch's reads print as one figure when they agree. The held-out script runs its eight jobs side by side (about 3 minutes). The release checklist gains Korea's 1-20 day exports, China's loan prime rates and US consumer confidence. Four known traps added (a fact typed in two blocks of one slide; a count that a roll leaves behind; a format that fits today's value; a check that reads nothing).

**v157 (30 Dec), at my request (the same words as v152):** a full review over the year-end; inflation and volatility each raised to 1.67 on their stated steps, the VIX curve re-quoted to 22 Dec, so A and B are one mix again, and C at the 67% stock cap. Brent's last trade learned ICE's year-end rule. The audit gains three checks (the front Brent contract, the register's FedWatch and quote-date rows, its three portfolio rows), and the mutation run no longer counts a check the clean page already fails (mutant `m_bfront`). The T-bill check fails by its rule until the 4 Jan auction, my call still open. Four known traps added (a rule's holiday clause; a register row no check reads; a stripped zero; a mutation run on a failing page).

**v158 (31 Dec), at my request (the same words as v152):** a full review before New York's last session; no score or portfolio moves, the tabs 13% shorter (nine funds' holdings gaps and the correlation matrix now fold), and 105 dead inputs retired. The cleanup check no longer takes an assignment for a read or excuses a family's old months and sessions. One known trap added (an input read by a built name).

**v151 (10 Dec), at my request (the same words as v150):** a full review after the Fed's 9 Dec hike. A decided
meeting now leaves one record (`fed_last_*`, `fed_hike_odds_dec_final` in RESOLVED_ODDS) and the next meeting's reads
(`fed_next_decision_date`, `fed_hike_odds_jan_reads`); the setup line reads them, and the audit checks the notes say the
decision as its inputs have it (mutant `m_fedverb`). One known trap added (a word typed for one meeting).

**v150 (9 Dec), at my request ("Do debugging. Do code review. Do sanity check. Do deep hunt ... Do update and validate
everything. Do house clean up and make the pages/tabs concise."):** a full review. The audit's house cleanup now reads the
engine without its comments and keeps an unread dispute record to two weeks; a fund record may not say "this review". Four
known traps added (a comment counted as a read; "this review" in a record that outlives it; a shared word across a
conditional's branches; a prior close that is also the record).

**v149 (8 Dec):** a full review; volatility cut on its stated step with the VIX's level uncarried. Two known traps added
(a close not carried that a trigger counts; a pronoun that hides a figure from its check); the weekly full fund check could not be completed and says so on each slide.

**v148 (6 Dec):** a full review. Two known traps added from it (a trigger that counts closes, a roll's word in a fixed
line).

**v147 (6 Dec), at my request ("Upadate ATRAM review in monitoring/REVIEW_COMMAND.md command prompt that covers and
recheck everything in the pages/tabs"):** an audit of this file against the rendered page (`struct.js --ids`) and the
page's own script found six gaps, and the first recheck pass, run at once, four errors; all now closed:

| # | Gap | Found how | Now |
|---|---|---|---|
| 1 | No recheck pass: step 10 said "open all five tabs and read them as a user would", with nothing to tick and nothing reported | v147 read | **The recheck pass** (step 10): the section map walked row by row on the rendered page, light and dark, every fold open; the report gives the tally per tab |
| 2 | The map was checked for ids only: an id filed under the wrong tab, a section with no mapped id, or a section added without the map's count changing all passed | v147 read of `validate.js` | The page check tests each id's tab, that every section is mapped, and the map's counts against the page's |
| 3 | Words typed in the page's script were never re-read: Global Technology's slide said "at the deepest drawdown" while Global Consumer Trends forecast −82.1% to its −58.2% | v147 scan of the page script for superlatives | The role lines read the payload; the page check tests every role's superlative; step 9 makes typed words claims |
| 4 | A superlative typed in the engine's fund text: Global Allocation's "the most diversified single fund on the list", which nothing measures | the same scan | Retired |
| 5 | The weekly check re-read fees, targets and holdings, not the slides' role and look-through lines (target names, mandates, benchmarks, former targets) | v147 read of step 2 | Step 2 and the map's Look-through row |
| 6 | The report gave the checks' counts, not what the reviewer read | v147 | The template's "Rechecked" line |
| 7 | The Report's Global Technology heading said "the most rate-sensitive" whenever another fund was deeper, untested (true today: its rates tilt, −0.19, is the sheet's most negative) | the recheck pass | Read from the payload; page-checked |
| 8 | The earnings note printed Seoul's and Tokyo's latest moves beside a typed "On 4 Dec": right until the next roll, then wrong. The engine's role-key check reads the rendered text, so it cannot see this until the roll | the recheck pass, then a scan of the source | Fixed-day keys (`kospi_4dec_chg_pct`, `nikkei_4dec_chg_pct`); **the audit now scans the engine source** for a latest move beside a typed day (mutant `m_rolekey`, the first to plant into the source) |
| 9 | The earnings summary, the Macro tab's visible line, led with 20-23 Nov's sessions two weeks on | the recheck pass | Rewritten to the case now, from the note |
| 10 | The Budget tab prints a driver's years 2-3 reading to three places (2.445) where the Portfolios tab rounds it (2.45): by design since v119, but unexplained to a reviewer | the recheck pass | Noted in the map's Budget row, so a recheck does not re-flag it |

**v144 (4 Dec), at my request ("Update the ATRAM review in monitoring/REVIEW_COMMAND.md that covers everything in the
pages and tabs", then "Include house cleanup and make the pages and tabs concise"):** an audit of this file against the
rendered page (`monitoring/harness/struct.js`, now committed) found nine gaps, now closed:

| # | Gap | Found how | Now |
|---|---|---|---|
| 1 | The section map named about half the page's element ids; the header, the footer, the fund slides' rail, the what-ifs and a dozen tables were missing, and nothing tied the map to the page | `struct.js --ids` | Map rewritten with every id; **the page check fails on an id the map does not name** |
| 2 | The notes behind "Why" had become diaries: geopolitics 2,681 words, Asia 1,379, the US 1,053, the Philippines 1,028, monetary 940 | `struct.js` word counts | Rewritten to the case for each score (folded text 10,800 → 4,100 words); **a word budget** in step 10 |
| 3 | The date-keyed note dicts kept 53 past entries, though step 9 said retire them | v144 read of the engine | Each keeps only its current entry |
| 4 | 284 inputs nothing read sat in the payload; the audit flagged only inputs new since the last commit | v144 scan | Retired; **the audit now checks every input** (mutant `m_orphlist`) |
| 5 | The earnings note and summary said the Nasdaq "rose -0.45% on 23 Nov, its best day since April 2025" - the latest move beside a typed date (6.51% was 23 Nov's) | v144 rewrite | Fixed; known trap |
| 6 | The README and the register quoted the derived budget reference as −26.97%; the page has read −27.77% since v117 | v144 read | Fixed; audit check |
| 7 | The fund slides say "Checked 16 Nov": the weekly checks of 23 Nov and 1 Dec ran but nothing said when to re-date `TARGET_CHECK_FIRST` | v144 read | Step 2 and the clocks table |
| 8 | The Report's Hormuz what-if quotes Kpler's flow for the week to 18 Oct with no clock | v144 read | Clocks table; step 1 |
| 9 | "Where the weight goes" called Asian Multi-Asset Income one of "B's four equity funds"; the Global Technology section opened with the case for a fund none of A, B or C holds | v144 read | Page fixed; step 7 reads the Report against the holdings |

Earlier changes (v101-v136) are in `monitoring/CHANGELOG.md`.

```text
ATRAM review: bring the dashboard up to today, check every number on every tab and the
code that makes it, fix what's wrong, clean up, keep it concise, and publish it to
https://claude.ai/artifact/6z2thyg2HaHjFtcbjKhnUY
(code: f1fad-hue/ClaudeAtram, branch claude/android-portfolio-macro-dashboard-awmpce).
The portfolios are A, B and C. C is my dividend-income portfolio. I hold Nasdaq Equity Income.

0. Run sheet (do the steps in this order)
  1. Pre-flight: read the runbook and the newest changelog entry; carry its "due" list;
     name the cut-off and the sessions closed; list the periodic items due (below).
  2. Research (steps 1-3): markets, releases, the Gulf, then the funds. Two sources each.
  3. Roll the engine (steps 1-6): inputs, date-keyed notes, scores by their stated
     triggers, calendar, band review, portfolios. Run the engine after each part.
  4. Error hunt (step 8) with the known-traps list.
  5. Rebuild, then the recheck pass (step 10): the section map walked on the rendered
     page; fix what it finds before the mutants copy the page.
  6. Docs that the mutants copy FIRST: the claims register and the README.
  7. Start the held-out re-run and the mutants; while they run, write the changelog,
     the runbook's lessons and any change to this file.
  8. Commit, push, publish, check the live copy, report (step 11).

Before you start
• Read the runbook (monitoring/README.md) and the newest changelog entry, and carry
  forward its "due before the next review" list.
• Test the primary sources and name any that are blocked:
  ◦ the exchanges: Cboe, CME FedWatch, ICE, PSE, KRX, JPX;
  ◦ the agencies: the US Treasury, the Fed, BLS, FRED, IMF PortWatch, the Bureau of the
    Treasury, PSA, BSP;
  ◦ uitf.com.ph, atram.com.ph and the target managers' sites.
  If only search reaches them, say so (lesson 155) and read the primary through search. The
  web-fetch agent cannot resolve news or agency hosts here either (v140); search is the route.
• Check the tools: `python3 -c "import numpy"` (A and B's search needs it) and Playwright
  for the page check.
• State the cut-off time (UTC) and any market holiday (US, PH, Japan, Korea, ICE). Say
  which sessions had closed by then: New York, Manila, Tokyo, Seoul, the Brent and WTI
  settles, Treasuries, the T-bill auction. If the work pauses, move the cut-off forward at
  most twice, then publish with the gaps named.
• Set AS_OF to the newest session carried and REVIEW_DATE to today. Say which periodic
  items fall due (the Procedures section has each one's steps):
  ◦ the weekly full fund check, on the first review of each week (Monday to Sunday);
  ◦ a month-end band review, on the first review on or after a month's last session;
  ◦ a quarter-end trend roll, once the quarter's index returns are published;
  ◦ any contract expiry or roll (Brent, WTI, VIX futures);
  ◦ a holdings list reaching 60 days;
  ◦ C's age cap, which steps down one point on my birthday (30 Dec).

Evidence rules (apply to everything below)
• Use a figure only if two independent sources agree and it adds up with the previous one
  (prior close + reported move = new close). Syndicated copies of one wire story, and
  rewrites of it, count as one source. Record any outlier as a dispute.
• If no two independent sources agree, or only one exists, keep the last confirmed figure
  and record the dispute. Never pick one of the conflicting figures.
  ◦ A dispute is settled only when the primary source (the exchange, agency or manager)
    and one independent source agree.
  ◦ Re-try every open dispute and withheld session at each review.
• Re-quote a held reading as soon as two sources agree on the quantity carried, even if
  they disagree on a detail; record the detail as a dispute (FedWatch: a hike at 100% in
  two reads that split it 94.1/5.9 and 95.8/4.2).
• A reason, a move or a date written beside a figure must belong to that figure's session.
• For a fund or target fund, the manager's own document (factsheet, KIID, prospectus) is
  the primary source. Confirm it with a second: ATRAM's disclosure, uitf.com.ph or a fund
  database.
• If a held figure reaches its freshness limit (the clocks table), flag it and propose a
  fix. List anything within two days of its limit. Never let a check fail quietly.
• If a site is blocked, name it and list what it left unverified. Don't fill gaps from memory.
• Cite sources as links in the report, and add each new one to the Sources list (step 7).

1. Market data and events (Macro and Report tabs)
• Roll each market to its newest completed session:
  ◦ the S&P 500, Nasdaq and Dow;
  ◦ the PSEi, KOSPI and Nikkei;
  ◦ the peso (the BAP close);
  ◦ the Brent and WTI settles: the front contract; watch expiries, rolls and the year-ago
    base (Procedures);
  ◦ the VIX;
  ◦ the 2-, 10- and 30-year Treasury closes on the par curve. The three roll together, or
    the one left behind records why (a dispute or withheld record for the day);
  ◦ FedWatch's odds for the next Fed meeting;
  ◦ the PH T-bill auction (weekly, Monday; a holiday moves it).
  Say which sessions were updated and which were held, and why.
• Add the economic releases and central-bank decisions since the last review, including any
  released while you work: US, PH, euro area, Japan, Korea, China. Go through the monthly
  release checklist (below) for the dates the review spans, so none is skipped.
• Check every monthly print a note quotes as the latest (CPI, HICP, PCE, PMIs, payrolls,
  ADP, retail sales, GDP) against the checklist: if a newer one is out, carry it, and say
  which month the quoted one is (the release clock). A figure published as "the euro area
  is at 3.8%" two releases late is wrong, not old.
• Add the valuation and earnings inputs: FactSet's weekly forward P/E and earnings season
  (no edition on a US holiday week), and the Nasdaq-100 and Asia forward P/E.
• Add a new IMF outlook when one is out (January, April, July, October).
• Add the Gulf: Hormuz flows and transits (PortWatch, weekly), attacks, talks, OPEC+. Kpler's weekly oil volume
  (`hormuz_crude_kpler`, the geopolitics note and the Report's Hormuz what-if) is quoted with its week; seek a newer
  week in two sources at each weekly check, and say how old the one carried is.
• Refresh the VIX futures curve if any of these hold: it is 30 days old, its front
  contract is near settlement, or the VIX has moved past the 20% overtaken flag. If no
  board is found in two sources, keep it, flag it overtaken, and make the note's wording
  follow the direction of the move (above the strip's spot it is a floor; below it, a
  ceiling). Re-test it against VIX3M.
• Refresh anything else close to its freshness limit, or say why it's held.
• Update the event calendar:
  ◦ Retire events that have passed or been released, recording the outcome in its note.
  ◦ Add the next ones: at least everything due before the next Fed, BSP, ECB and BoJ
    decisions (jobs, CPI and PCE prints, OPEC+ meetings, Philippine inflation). Confirm
    each date with two sources.
  ◦ A US release or the Fed is past once a US session on or after its date is carried.
    Everything else is past once the data date reaches it. The engine and the audit share
    this rule.
• News after the cut-off (a weekend, or while you work) goes in its note, marked as after
  the close and in no price yet.
  ◦ A score moves on it only if the evidence is decisive.
  ◦ Otherwise the note says, in words, what would move it, not a typed score.
• Words that depend on a level must follow the data: "in correction", "a record",
  "overtaken", "the lowest since", "fully priced", "straight weekly rises". Rewrite any
  relative date ("Friday", "the week's fall", "Sunday's meeting") that a roll has made
  ambiguous.

2. The 22 ATRAM funds and their target funds (Funds tab)
• Every review: search ATRAM's notices and the target managers' notices for any of these:
  a fee change, merger, closure, manager change, target switch, share-class or mandate
  change, or new fund.
• At each full check, also search each target manager's owner for an acquisition or a
  change of control. It is filed by the parent company and reaches no fund notice: Nuveen's
  purchase of Schroders (1 Oct) was missed until 13 Dec (v153).
• Full check on the first review of each week, or whenever a notice turns up:
  ◦ ATRAM level: each fund's trust fee, read from ATRAM's own fund page.
  ◦ Target level, for each feeder:
    - its target fund, share class and currency;
    - the target's own charge for that class, its mandate and its benchmark;
    - its top-10 holdings with as-of dates (the Look-through and Stock level sections;
      60-day limit). A list past 60 days with no replacement in two sources is flagged stale
      and its weights are hidden, until a newer list is found in two sources (my decision,
      29 Nov 2026). The fund's entry becomes a declared gap naming its last leaders without
      weights. A country mix that sets the model (Global Dividend's) stays, shown with its
      own date (geo_as_of); a sister fund's list (a UK OEIC for a Luxembourg SICAV) is not
      the target's.
  ◦ Compare each feeder's 1-year peso return with its target's. A gap well beyond the fee
    stack means a fee or a target is wrong. If either return can't be found, record the
    test as not run.
  ◦ The slide's role line and the look-through lines (target name, mandate, benchmark, any
    former target, a dated leaders line) still match the target's documents (v147).
  ◦ Re-date each fund's target-check record and say what was found. Two dates show on each slide: the notices search
    (`TARGET_CHECK_DATE`, every review) and the last full check (`TARGET_CHECK_FIRST`, or `TARGET_CHECK_FIRST_BY` for
    one fund). Move the full-check date to this review when every item above was covered, search results included;
    if an item could not be done (a blocked page), keep the date and name the item in the fund's record.
• Each fund's net 10-year total-return CAGR and drawdown must follow from its inputs:
  ◦ the long-run return assumption (the J.P. Morgan edition in use), matched to the target's
    asset class and region;
  ◦ the fee stack (ATRAM's trust fee plus the target's charge);
  ◦ the four analyses' tilts;
  ◦ the volatility model.
  The peso translation must stay inside its PPP bracket. Check the Side by side and Fee
  transparency tables against the slides.
• For each held-out fund, say what still blocks it, including any target fund not yet
  named. Re-run model/heldout_sens.py for A and B; it must report "recorded figures
  that differ from this run: none". C holds only its five named funds; a held-out income
  fund joins it only once admitted.

3. Dividend payouts (Portfolios tab: C's "What each fund pays", the payout card, the
   headline rows; Funds tab: the payout table and each slide's payout line, v146)
• The payers are:
  ◦ monthly: Nasdaq Equity Income;
  ◦ quarterly: Asia Equity, Global Dividend and Asian Multi-Asset Income.
  Every other fund pays nothing out, and the money market's interest stays in its unit price.
• In the weekly check, re-confirm each payer still pays and how often: ATRAM's distribution
  notices and a broker's income-paying list, two sources for "pays".
  ◦ A fund that stops paying leaves C's set.
  ◦ An admitted fund that starts paying joins it.
  Both are my call, so ask.
• Read each payer's rates. Until ATRAM's own distribution tables can be read, each rate is
  its target fund's, from two sources, to one decimal.
  ◦ Last 12 months: its trailing-12-month yield. Check that the funds on no income-paying
    list still pay nothing.
  ◦ The year before: its payout yield for the last full year (2025 until the 2026 figures
    publish), read the same way. Replace an ASSUMED rate (Asian Multi-Asset Income's 2025)
    as soon as its record is found.
  ◦ Next 12 months: its latest payout rate, annualised; the manager's notice first, a data
    site second. This is a forecast, not a promise: a covered-call fund's income moves with
    volatility, and a set rate can be cut.
• Recompute every portfolio's payout by hand for at least one portfolio, and check:
  ◦ the yield is the sum of weight × rate;
  ◦ the pesos on ₱1,000,000, and the same net of ATRAM's trust fee;
  ◦ the monthly and quarterly payments;
  ◦ the share held in funds that pay nothing, and the share resting on an assumed rate;
  ◦ the versus table (next 12 months against the last 12) and the 2025 row;
  ◦ on the Funds tab, each payer's last 12 months against its next 12, its pesos on ₱1,000,000
    and the change, and every non-payer named in the "Pay nothing out" row.
• A payout is inside each fund's net total-return CAGR, never added to it. Say so wherever
  a payout is shown.
• Re-date the payout record only when its rates are re-read.

4. The four analyses at 6 months and 1, 3, 5 and 10 years (Macro, Budget and Portfolios tabs)
• Every score is on 1-5, with 3 neutral: the drivers from v119, the regions from v120.
  Moves are judged on that scale, and no 1-10 figure is published.
• The four analyses:
  ◦ Regional rankings: US, Europe, Asia and the Philippines, each with a researched year-1
    reading; years 2-3 are implied.
  ◦ Macro sentiment: seven driver scores now, plus their year-1, 3-year and 5-year paths;
    neutral at 10 years.
  ◦ Market trend: the quarters, z-scores and reversal.
  ◦ Market valuation: the valuation driver's path. It tilts years 1-5 only, weighted
    10/20/20 of the ten years, and is neutral at 10, where the long-run base prices it.
• Volatility tilts no forecast. It sets each fund's volatility and expected drawdown, and
  the VIX guards a raise. It moves only the headline gauge.
• Keep each score unless the evidence moves it, measured against the last published scores
  (DRIVER_PREV, set to them at the start of each roll). Each note opens with HELD, RAISED
  or CUT against them.
• STATED TRIGGERS. A note that says what would move its score ("a second close under 5
  Nov's 28.18 takes it to 1.22") is applied as written when the event happens, and the
  next step is written in its place. Before writing a trigger, check it against the model's
  other rules (the floor rule keeps 1.0 for a state with nothing worse modelled). If a
  trigger fires but another rule blocks it, or the evidence is borderline (a strike on a
  mine-layer is not "a clash with the convoy"), say so in the note and ask me.
• When a score moves, give the evidence and its effect on:
  ◦ the headline gauge;
  ◦ each fund's and each portfolio's net 10-year total-return CAGR and drawdown.
  Say so when it moves only the gauge.
• Re-read the driver readings (six months, year 1) and re-date them, even if none moved. Read
  their words against the data too: "over its long run", "in correction" and "after the
  close" in a reading are level words like any other and need their conditional.
• Roll the trend window when a quarter closes and its returns are published.
• Check that each of these still follows from its inputs:
  ◦ the correlations (Correlated sentiment);
  ◦ the driver-to-fund tilts;
  ◦ each fund's volatility beta and drawdown coefficient ("How each drawdown is estimated");
  ◦ each fund's valuation tilt.
  Check that "the four analyses, year by year" table matches the blends the forecasts use.
• Re-check a modelled assumption only when its source updates, and say if none did: the
  VIX long run, the variance risk premium, the drawdown calibration, peso volatility.

5. The drawdown budget band at 6 months, 1, 3, 5 and 10 years (Budget tab)
• Recompute the gauge from three inputs: the macro drivers (without valuation), market trend
  and market valuation.
  ◦ Spans and weights: months 1-6, months 7-12, years 2-3 and years 4-5, weighted
    10/10/40/40.
  ◦ Years 6-10 are shown as the anchor and not weighted: neutral by construction, what the
    25% base stands for.
• Re-read the valuation evidence: the forward P/E for the S&P, Nasdaq-100, Asia and Europe;
  the CAPE; ten-year return forecasts.
• Re-research each driver's readings and say which moved. Months 7-12 are implied.
  ◦ Year 1, the year ahead: Fed and SOFR futures, the Philadelphia Fed survey, FOMC
    projections, the EIA's STEO, the IMF, 2027 earnings.
  ◦ Six months, the half-year ahead: FedWatch's next meetings, BSP's next decision, the
    latest inflation prints, the STEO's quarterly path, the VIX curve, forward multiples.
• Check the guards before any raise:
  ◦ two month-end reviews in the same band;
  ◦ geopolitics above its 1.44 floor;
  ◦ the VIX at or under its long run.
  Record the month-end review when one is due (Procedures).
• Report the budget in force. The band runs from 20% to 30%, one point a step; it holds at
  25% from 2.80 to 3.20 and moves one step per 0.15 of the reading.
• Report what each step does to A, B and C, and to B in a Hormuz closure. The band's
  budget is every portfolio's budget.

6. Portfolios A, B and C (Portfolios tab)
• Re-run the selection under the current rules: the highest net total-return CAGR after all
  fees inside the drawdown budget. A shallower drawdown breaks only exact ties.
  ◦ A and B: every mix of the eleven funds in 5% steps - no single-fund cap, no cash floor,
    no fund limit (my choice, 2 Dec 2026; 5 funds, 35% and 5% cash until v138). A is chosen
    on the 10-year view; B on the 1/3/5/10-year view, weighted 10/20/20/50. Report the largest
    single-fund weight and the cash share of each, and flag any fund at 40% or more: the
    drawdown model does not price one manager's concentration. (Portfolio D, Nasdaq Equity
    Income the largest of two to five funds, was retired on 3 Dec 2026, v142.)
  ◦ C: two to five of its five funds, on the 1/3/5/10-year view:
    - Peso Money Market (a cash buffer, not required), Nasdaq Equity Income, Asia Equity,
      Global Dividend and Asian Multi-Asset Income;
    - each at least 5%, in 5% steps;
    - no main fund and no single-fund cap;
    - at most (110 − my age)% in stocks. The age is taken on the review date. Asian
      Multi-Asset Income counts as half stocks and the money market as none.
    The rule picks the number of funds, and each count's best is shown. Report C's stock
    share against its cap, and say when the cap rather than the budget binds.
• Flag any pick in a near-tie: more than one mix printing the best CAGR, or a runner-up
  within 0.01pp. Say what would flip it, and say plainly when a change of mix is a tie-break,
  not a view.
• Check and re-run:
  ◦ the head-to-head tables, the lenses and "who wins where";
  ◦ the stress scenarios against today's markets (for example the oil levels in the Hormuz
    escalation and disinflation-restart rows);
  ◦ the what-ifs, the feasible set and frontier, and the peso table;
  ◦ the number of mixes searched and the number inside the budget.
• Ask me before changing any rule or assumption:
  ◦ the 25% base, the band, its 2.80-3.20 hold, its 0.15 steps and its guards;
  ◦ the budget gauge's spans (months 1-6 and 7-12, years 2-3 and 4-5) and their
    10/10/40/40 weights;
  ◦ the selection rule, A and B having no limits, and the fund list;
  ◦ C's fund set, its 110 − age rule and how a fund's stock share is counted;
  ◦ the 1/3/5/10-year weights, and the valuation tilt applying to years 1-5 only;
  ◦ the 1-5 scales, the score triggers' floor rule;
  ◦ the payout basis: target-fund yields, the year-before and next-12-month readings, any
    assumed rate, and the net-of-trust-fee line;
  ◦ the holdings rule (60 days; stale lists hidden).

7. Report tab
• Read the rationale report, the conclusion and the what-ifs against the other tabs, and against what each portfolio
  holds now:
  ◦ "Where the weight goes": one line per B holding, its weight in A, its net forecast, volatility and drawdown, and its
    rank among B's funds (funds, not "equity funds": Asian Multi-Asset Income is half bonds);
  ◦ the Global Technology and cash sections say who holds them, if anyone, before the case;
  ◦ the conclusion's one sentence names any fund at 40% or more;
  ◦ each what-if re-chooses B and C on the changed input (`wiasia`, `wi1`-`wi3`), and the Hormuz line's flow is dated
    (`hzflow`, `hzflowd`).
• The header (`asof`, `hg`) and the footer (`asof2`, `revd`) carry the data date, the headline gauge and the review date.
• Check the setup's live figures against the Macro tab: the Fed's range, the odds, the
  10-year, Brent, BSP, the ECB, the BoJ, the IMF, Asia's earnings and multiple, the gauge,
  geopolitics and volatility.
• Check the "Not in these numbers yet" calendar, and "Method & limits": fee estimates,
  correlations, and the footer's data and review dates.
• Sources: every source a note cites at this review is in the Sources list, with what it
  gave and a working https link; none is listed twice; every dispute names its sources.

8. Error hunt (throughout)
• Debug, code-review and sanity-check the engine, the page, the audit, the held-out script
  and the docs.
• Look hardest at anything this update crosses:
  ◦ oil contract rolls, month- and quarter-ends, holidays, event dates, freshness limits;
  ◦ target-fund switches and share-class mismatches;
  ◦ inputs that roll by date;
  ◦ sentences that quote a move, a reason or a date beside a figure;
  ◦ birthdays (C's cap).
• Go through the known traps (below) one by one.
• Scan the whole payload for words a roll makes stale: weekdays, "this week", "half day",
  "after the cut-off", "not yet", "meets", "expires", holiday names.
• Confirm each check recalculates what it claims to. A check that only compares the page
  with itself proves nothing. When a check is added, plant the error it is for and see it
  fail.
• Record each error in the changelog, then fix it.

9. The code (programming)
• Files, and what each does:
  ◦ model/engine.py: every input (markets, funds, payouts, the owner's birth date as
    OWNER_BIRTH); the scores, the forecasts, the searches for A, B and C and the payload; its own
    checks. `python3 model/engine.py` runs the checks (about 50 s); `--json` prints the payload.
    A and B's search over 30,045,015 mixes needs numpy; every mix near a rounding edge or the
    budget is re-measured by the stdlib arithmetic.
  ◦ model/heldout_sens.py: the held-out and disputed-fee re-runs (about 3 minutes, four processes; run it in
    the background). It self-checks
    the figures it has recorded; re-date heldout_run_date when it is re-run.
  ◦ monitoring/harness/rebuild.sh: writes model/data.json and embeds it in dashboard.html.
  ◦ monitoring/harness/audit.py: an independent re-implementation. From the inputs and the
    payload it re-derives the picks, the payouts, the budget, the dates, the register and
    the text rules. Its own numpy grid takes about 90 s cold; the scan is cached in the temp
    directory, keyed by its inputs and the audit's source, so a re-run takes seconds.
  ◦ monitoring/harness/validate.js: renders the page at phone width with Playwright. It
    checks that every section is filled, nothing overflows, no paragraph over 90 words
    shows, and every element id is named in this file's section map; `--live` (after the path) checks the published copy.
  ◦ monitoring/harness/struct.js: the page as a reader meets it - each tab's sections, their ids (`--ids`) and the words
    visible before any fold against all of them. Run it for the section map and the word budget.
  ◦ monitoring/harness/mutate.py: plants errors (mutants) in the published payload; the
    audit must catch every one (`-j 4`, about 5 minutes; longer when a mutant moves an input
    the audit's scan cache is keyed on). A mutant that tests a rule must read its target from
    the payload, not name a fund: a fund the picks drop makes the planted error true (v139's
    m_holds). It copies engine.py, CLAIMS.md,
    README.md and dashboard.html per mutant: don't edit those while it runs.
  ◦ dashboard.html: the page. Its script renders the payload; the concise fold runs last.
• Code-review checklist:
  ◦ Every input is read by name, and every number in a note traces to an input. No figure
    or date is typed by hand where an input exists, and inputs nothing reads are retired - the audit fails on one
    (v144). Before deleting an input, grep for code that builds its name (the release clock's families; the VIX
    shock-day check's `spx_<day><mon>_chg_pct`).
  ◦ Date-keyed notes gain an entry for each new date and keep ONLY that entry (v144: 53 past entries had piled up): US_LATEST_REASON and US_SUMMARY_BY_DATE (equity date); ASIA_LATEST_REASON and
    ASIA_SUMMARY_BY_DATE (KOSPI date, Nikkei date); PH_PESO_REASON (peso date), PSEI_REASON
    (PSEi date), PH_SUMMARY_BY_DATE (PSEi date, peso date); VIX_LATEST_REASON (VIX date).
  ◦ A day's own prose reads that day's fixed keys (spx_27nov, ust_2y_27nov), never the
    latest or a role key (`*_prev`) beside a typed date. The audit scans the engine source
    for a latest move beside a typed day (v147).
  ◦ Rolling series (Brent, the VIX, the 10-year) append; they never overwrite. Across a
    roll the reported move is off the new contract's own prior (brent_roll_priors).
  ◦ Shared rules are written once in the engine and again, independently, in the audit: the
    event "past" rule, half-up rounding, the selection rule, the age cap, the payout sums.
  ◦ Printed figures round half-up. A difference is taken from the printed values, so the
    page adds up.
  ◦ Conditional wording follows its data, in both directions: "in correction" only at 10%
    or more below the record; "OVERTAKEN" with its flag, a floor above the strip's spot and
    a ceiling below it; rose/fell from the sign; the cap's next step on the next birthday.
  ◦ Words typed in the page's script are claims like the notes: a role line, a look-through
    line or a heading that ranks or compares ("deepest", "cheapest", "most volatile",
    "first") is read from the payload, as each slide's note is, or removed. The page check
    tests the role lines' superlatives (v147).
  ◦ A date pattern knows all twelve months.
  ◦ The page shows no "undefined", "NaN" or empty cell, and no duplicate id. The fold keeps
    the first sentence and leaves tables whole. Light and dark both read.
  ◦ Privacy: the owner's birth date stays in engine.py. No personal detail goes in the page,
    the payload or a commit. Secret-scan the staged diff.

10. Verify, clean up, publish
• Run in this order, and all must pass:
  ◦ `python3 model/engine.py`;
  ◦ `sh monitoring/harness/rebuild.sh`;
  ◦ `python3 monitoring/harness/audit.py`;
  ◦ `NODE_PATH=/opt/node22/lib/node_modules node monitoring/harness/validate.js $PWD/dashboard.html`;
  ◦ `python3 model/heldout_sens.py` (none of its recorded figures may differ);
  ◦ `python3 monitoring/harness/mutate.py -j 4`, re-run after any later code change.
  ◦ `NODE_PATH=/opt/node22/lib/node_modules node monitoring/harness/struct.js $PWD/dashboard.html`: the words visible
    and in all on each tab, for the report.
• The recheck pass (v147), after the last rebuild and before the mutants: the section map
  below is the recheck list. Walk it row by row on the rendered page at phone width, in
  light and dark, with every fold open:
  ◦ check each row's "What to check" against the payload and that step's sources;
  ◦ read every sentence's figures, dates, moves and comparisons against the figures beside
    them and the other tabs (a figure the Report quotes is the Macro tab's; a weight it
    names is the Portfolios tab's);
  ◦ look for wording a roll has made stale, and for anything typed rather than read from
    the payload.
  Tally the sections rechecked on each tab for the report, and name any row not rechecked
  and why. Record a finding in the changelog, fix it, rebuild, and recheck the rows it
  touched.
• House cleanup, every review: retire inputs nothing reads (the audit names them); prune the date-keyed dicts to the
  current entry; remove dead code, unused helpers and temp files; make any hand-typed figure or date read its input;
  re-read the README's and the register's figures that the page recomputes (the derived budget reference).
• Keep it concise (my instruction, 4 Dec 2026: "make the pages and tabs concise"):
  ◦ Each section leads with its figures and a one-line takeaway, and the rest folds under "More". The page folds any
    paragraph over 60 words, and the page check fails one that shows more than 90. Write a new note so its first
    sentence is the point.
  ◦ A driver's or region's note is the case for its score NOW: the latest sessions (the last week at most), the
    evidence that holds the score, what moved it last, and its trigger. About 400 words at most; a region's three- and
    five-year readings count. An older session, a superseded print or a dispute that no longer matters goes to the
    changelog, not the note.
  ◦ Run `struct.js` before and after: report the words visible and in all on each tab, and say which note grew.
• Update, in this order: the claims register (each headline it checks, and a row for each
  target fund), the README (its data paragraph rewritten, not only its date), then the
  changelog, the runbook's lessons and this file.
• Commit and push, then publish to the same dashboard link and check the live copy
  (`validate.js --live`, and the embedded payload matches model/data.json).

11. Report back, briefly (the template below)
• Start with three lines:
  ◦ what changed for A, B and C;
  ◦ the budget in force;
  ◦ what moved for Nasdaq Equity Income, the fund I hold.
• A table of A, B and C: weights, net total-return CAGR and drawdown, what changed and
  why. Add C's number of funds, C's stock share against its age cap, and the
  drawdown band's reading and guards.
• Each portfolio's payout: the last 12 months against the next 12, with the share resting
  on an assumed rate.
• Any target-fund change found (switch, share class, charge, merger, closure, holdings) and
  its effect on the fund's net total-return CAGR.
• Then list:
  ◦ blocked sources;
  ◦ what was held, and why;
  ◦ disputes opened or settled;
  ◦ errors found and fixed;
  ◦ anything within two days of its limit;
  ◦ the recheck tally: sections rechecked on each tab, and any row not rechecked;
  ◦ what's due before the next review;
  ◦ any decision that is mine.
• Mark it "not personal financial advice."
```

## Freshness clocks

Every held figure has a clock. The engine and the audit both enforce these; the review lists anything within two days
of its limit.

| Input | Limit | Measured against | Where it shows |
|---|---|---|---|
| S&P 500, Nasdaq, Dow | 5 days | the data date (AS_OF) | Macro: drivers, US region; Report: setup |
| KOSPI, Nikkei, PSEi | 5 days | the data date | Macro: Asia and Philippines regions |
| Peso (BAP close) | 5 days | the data date | Macro: Philippines region; Portfolios: in pesos |
| Brent and WTI settles | 5 days | the data date | Macro: inflation, geopolitics; Portfolios: stress test |
| VIX close | 5 days | the data date | Macro: volatility; Budget: guards |
| 2-, 10- and 30-year Treasuries | 5 days | the data date | Macro: monetary; Report: setup |
| FedWatch, next meeting | 5 days | the data date | Macro: monetary; Report: setup and calendar |
| PH T-bill auction | 14 days (two weekly cycles) | the review date | Macro: monetary, Philippines; Funds: Peso Money Market look-through |
| Hormuz transits (PortWatch) | 14 days (two publication cycles) | the review date | Macro: geopolitics |
| VIX futures strip | under 30 days, and refreshed when overtaken (20%) or its front contract nears settlement; re-quoted by the day a contract on it settles (v154: December settled on 16 Dec) | the review date | Macro: volatility; Portfolios: how each drawdown is estimated |
| Top-10 holdings | 60 days; past it, hidden (owner, 29 Nov) | the review date | Funds: look-through, stock level |
| Feeder 1-year returns | 75 days, or flagged stale with the date shown | the data date | Funds: target checks |
| Trend sleeves' trailing 3- and 5-year returns | 75 days; then flagged stale (`trail_stale`) with the date in the source, to a hard 105 days (v110; two sleeves passed it in v154) | the data date | Budget: the trend reading; Funds: each slide's trend line |
| Brent's year-ago base | within 3 days of the anniversary, or the base's own date quoted | the Brent date | Macro: inflation |
| IMF outlook | the newest edition whose release window has closed | the review date | Macro: growth; Budget: year 1 |
| Michigan sentiment | the final, or a first read under two weeks old; at exactly two weeks, only while its final is on the calendar for that day, after the cut-off (v154) | the review date | Macro: growth |
| Driver readings (6 months, year 1) | re-dated at every review | the review date | Budget: the research by span |
| Target-fund checks: notices searched | dated this review | the review date | Funds: each slide's record; Report |
| Target-fund checks: the full check | moved by the weekly check when every item was covered; 7 days, or the slide says what was not re-done (v144) | the review date | Funds: each slide ("Checked ...") |
| Kpler Hormuz oil volume (`hormuz_crude_kpler_week`) | no mechanical limit: quoted with its week, a newer week sought at each weekly check, its age stated in the report | the review date | Macro: geopolitics; Report: the Hormuz what-if |
| Held-out re-run | on or after the data date | the data date | Portfolios: adding funds |
| Payout record | re-dated only when re-read | — | Portfolios: C, payout card; Funds: payout table, each slide |
| Monthly prints quoted as the latest (CPI, HICP, PCE, PMIs, payrolls, ADP, retail sales) | the newest release out by the review date, per the checklist; mechanically, each series' newest month carried ends within 45 days (engine and audit, v140), or its next month is on the calendar within 60 days of that month's end ("US November PCE"; v154) | the review date | Macro: inflation, growth, regions; Budget: year 1 |

## Monthly release checklist

Roughly where each recurring release falls; confirm each date in two calendars. A review checks every row whose date it
spans.

| When | Releases |
|---|---|
| Last day to 3rd | China's official PMIs (last day); ISM manufacturing (1st business day), US JOLTS; the Philippines', the euro area's and Japan's final manufacturing PMIs; **the euro area's flash HICP (the last business day or the 1st)**; Korea's exports (1st) and **CPI (around the 2nd)**; **ADP (the Wednesday before the jobs report)**; FactSet resumes after a US holiday week |
| 3rd to 7th | ISM services; euro area final composite and services PMIs; Philippine inflation (around the 5th; on the calendar from BSP's month-end range on, v157); the US jobs report (first Friday); **Michigan's first read (the first or second Friday; v148-v151 missed December's)** |
| Irregular | The World Bank's and the ADB's country updates (the Philippines; East Asia), the IMF's Article IV and WEO updates, BSP's month-ahead inflation range (late month) |
| 8th to 15th | US CPI and PPI; China's CPI, PPI and trade; Japan's corporate goods prices; the Fed (eight meetings a year) |
| 15th to 20th | US retail sales; **US housing starts (around the 17th; v154 missed November's)**; China's activity data; euro area final HICP; Japan's GDP (quarterly) |
| 20th to 25th | Flash PMIs (euro area, Japan, US); Michigan's final sentiment; **China's loan prime rates (the 20th); Korea's exports for the month's first 20 days (the 21st); US consumer confidence (the Conference Board, around the last Tuesday; 22 Dec in 2026)** |
| 25th to month-end | US PCE and GDP revisions; Tokyo CPI; the BoK, the BSP, the ECB and the BoJ by their own calendars; Brent's front contract expires on the last business day two months before delivery (December's a business day earlier, v157) |

## Known traps

Each has cost a review a published error or a rebuild. Go through them at step 8.

| Trap | What happened | Guard |
|---|---|---|
| Primary sites blocked | The container reaches only package registries | Read the primary through search; name the site (lesson 155) |
| Syndicated copies | Reuters via Rigzone, Business Recorder and political.org is one source | Count wires once |
| A role key beside a fixed date | "firmed to 63.810 on 19 Nov" printed 20 Nov's close (v135) | Fixed-date keys for a day's prose (lesson 195); the engine's regex |
| A level word that goes stale | "in correction", "fully priced", "a 14th straight weekly rise" | Conditional wording read from the data (lesson 194) |
| A trigger that collides with a rule | Geopolitics to 1.0 refused by the floor rule (v136) | Check a trigger when it is written; ask the owner (lesson 196) |
| A tenor left behind | v137's draft rolled the 2- and 30-year to 30 Nov but not the 10-year, and called 27 Nov "the month's last session" | The tenors roll together or record why (engine check, v137; lesson 198) |
| A date pattern short of months | The close-beside-its-day check read only Sep-Nov, so "1 Dec" was not a day (v137) | All twelve months in every date regex (lesson 197) |
| One-way conditional wording | "OVERTAKEN ... a floor under near-term volatility" printed when the VIX fell below the strip (v137) | Write both directions (lesson 199) |
| Holiday sessions | Cboe's Thanksgiving overnight VIX (26.80) is not a close; ICE trades US holidays; Manila shuts on its own holidays | A holiday print is a dispute, not a close |
| A contract's last day | January Brent expired 30 Nov at $95.66; February settled $90.44 the same day | The Procedures section's roll steps |
| A coincidence of figures | The S&P's 1.60% on 27 Nov equalled the Nasdaq's 1.60% on 11 Nov, and an ambiguous sentence was flagged | Name the index beside each move |
| The README's paragraph | v136 rolled its date and left the 23-24 Nov text | Rewrite the paragraph (lesson 200) |
| The Sources list | v135 and v136 cited sources in notes and added none to the list | Add every new source (lesson 200) |
| A sister fund's list | Trustnet's 31 Oct Global Dividend list is the UK OEIC's, not the SICAV the feeder holds | A list is the target's own, or it is not used |
| A release missed for a week | The euro area's 23 Nov flash PMIs were not recorded until 1 Dec (v138) | The monthly release checklist |
| A lost f-string prefix | Splicing a sentence into an f-string left `{MACRO[...]}` printed raw (v138; the placeholder check caught it) | Run the engine after each splice |
| Search mode | Standard search often misses items from the last few days; v138's standard searches found none of v136's sources | Extended search for anything recent |
| A print quoted as the latest, two releases late | The euro area's September 3.8% stood as current to v139; October's 4.0% was never carried and November's 3.7% flash was missed by v138 | The release clock (lesson 203) |
| Level words in the readings | Volatility's six-month reading said "over its long run" with the VIX under it, the year-1 reading "into correction" with the S&P 5% off its record (v140) | Conditionals in the readings too |
| A key named `_prev` that is not a role | `wb_ph_gdp_2026_prev` beside "2 Dec" tripped the role-key check (v140) | Name a key by its date or edition (`_oct`), keep `_prev` for "the close before the latest" |
| A move read as a level | "February Brent rose $4.35 to $94.79" put a $4.35 Brent price in the prose checks (v140) | Write a move as a percentage, or "by $X" after the level |
| A planted error that became true | m_holds planted "none holds it" on Global Technology, which A and B dropped in v139 | Mutants read their target from the payload |
| A limit lifted | v139: "100% in any one", "at least 0% cash", "past the cap A and B keep" | The rule-change procedure; write limits through one helper with a no-limit branch |
| A note that became a diary | The geopolitics note reached 2,681 words of day-by-day record (v144) | The word budget in step 10; history to the changelog |
| Inputs orphaned by a prune | Trimming notes left 284 inputs nothing read, unseen by a check that looked only at new ones (v144) | The audit checks every input |
| A name built in code | Deleting unread inputs by grep removed `spx_5nov_chg_pct`, which the VIX shock-day check reads by a constructed name (v144) | Grep for the name's pattern, then run the engine |
| A role key beside a typed date, in prose | "rose -0.45% on 23 Nov, its best day since April 2025" read `nasdaq_chg_pct` (v144); "On 4 Dec ... Seoul fell" read `kospi_latest_chg_pct`, right only until the roll (v147) | A dated day reads its day's key (`nasdaq_23nov_chg_pct`, `kospi_4dec_chg_pct`); the audit's source scan (v147) |
| A doc figure the page recomputes | The derived budget reference: −26.97% in the README and the register, −27.77% on the page from v117 (v144) | The audit checks both docs against the payload |
| A superlative in a summary not keyed by date | The volatility summary said "its lowest close since 12 Nov" - 1 Dec's reason - beside 2 Dec's 18.38 and 3 Dec's 18.46 (v145) | A day's superlative goes in its date-keyed reason, or is computed from the series |
| A source named with digits | "the AP, via 111things" put "111" into the number-trace check (v145) | Name the wire in the prose; list the outlet in Sources |
| A superlative typed in the page | Global Technology's slide role said "at the deepest drawdown" while Global Consumer Trends forecast −82.1% to its −58.2% (v147) | Role lines read the payload; the page check tests each superlative; step 9 |
| A trigger that counts closes | The volatility note worded "every close under 19.5" and "the score has stepped", not the close between; 4 Dec's first close over would have printed "would take it to 1.44" beside 1.44 (v148) | Word each count a trigger can reach (0, 1, 2+); an engine check holds the score to the count |
| A pronoun hides a figure from its check | The roll wrote "On 4 Dec they had fallen 5.01% and 2.70%" (and "Seoul fell"); the day-key check reads only sentences that name the series, so a wrong day there passed, and `m_dayref` was missed (v149) | A sentence quoting an index's move names the index (the KOSPI, the Nikkei, the PSEi, the S&P, the Nasdaq, the Dow), not "they" or a city The audit now fails a dated move given to "it" or "they" (v155, after this review's draft wrote "On 15 Dec it had fallen"; mutant `m_pronoun`) |
| A change of control above the manager | Nuveen bought Schroders, the manager of Asian Multi-Asset Income's target, on 1 Oct. Every fund check missed it until 13 Dec, the full checks of 5 and 16 Nov among them: the searches asked for fund notices under the fund's and the manager's names, and the parent's deal is in none (v153) | Search each manager's owner at each full check (step 2; lesson 214) |
| A check that reads its own comments | The audit counted a key's name in its own source text, comments included, as a read; its v150 comment named a real dispute key as an example, so a record planted under that name passed (v152); 15 records also survived because a Sources title named them | The checker reads code without comments or the Sources list; plant a record and see it fail; mutant `m_srcdisp` |
| A phrase typed for one session in a general note | "The lowest since August", "on the week" from a typed base date, "as the sell-off sent buyers to bonds" written into notes that are not keyed by session (v152 draft, found by review) | A level or reason word either sits in a date-keyed entry or reads its own dated key (`brent_low_since_date`); a week is measured from the series, not a typed date |
| A word typed for one meeting | The page's setup line typed "The Fed held at" and "FedWatch has a hike by December at"; after the 9 Dec hike both would have misprinted, and the stress test quoted 2026 dots already delivered (v151) | Say a decision from its inputs (`_fed_move`, `fedverb`); a phrase true of one outcome ("the hike the score assumed", "as priced") sits in a branch on the move; mutant `m_fedverb` |
| A comment counted as a read | The house-cleanup check counted a key's name anywhere in the engine, so 29 dispute records back to 23 Sep and an expired contract's last settle passed on the strength of their own comments (v150) | The audit reads the engine with its comments stripped; dispute records are exempt by pattern but kept to two weeks; mutant `m_commentread` |
| "This review" in a record that outlives it | Six fund records said "found at this review" for findings of 10 Nov, 16 Nov and 1 Dec, and every later slide printed them as new (v150) | A finding names its day; the audit fails on "this review" in a fund record or fee note; mutant `m_thisrev` |
| A shared word across a conditional's branches | "the hiking cycle, the Gulf and a " + ("sell-off ... into correction" or "November's sell-off") printed "a November's sell-off" (v150); v155's "as now" ran into the shared "the year's 1.67" and was published so (v156) | Put every word inside the branch that needs it; read both branches aloud, in the rendered page |
| A prior close that is also the record | The peso sentence's branches were "a record close" or "after X; the record close is Y": with the prior close the record, it would print 64.195 twice (v150, found before it printed) | Name the case where two roles share one figure, and give it its own words |
| A close not carried that a trigger counts | 7 Dec's VIX close was 23.25, 23.26 or 23.45 by source, so the series kept 4 Dec's 21.67; the trigger (two closes over 19.5) asked only the side, which every read agreed on (v149) | The engine counts an unsettled day only when every read is on one side and only after an unbroken run (`_VIX_UNSETTLED`); the note says the level is not carried and why the step is taken; mixed reads stop the count |
| A roll's word in a fixed line | The Report's Brent line said "before February took over as front month" of December's high, skipping January (v140-v147) | Say only what holds for any number of rolls |
| A trigger that lands on the floor | v144's rewrite kept "a clash with the convoy takes it to 1.0", which the floor rule forbids while the stress test models worse (v145) | A trigger whose step meets the floor says it is the owner's decision |
| A contract that settles under a label lookup | The VIX's December future settled on 16 Dec; `vix_fut_dec` looked it up by its label and the engine stopped (StopIteration) (v154) | Re-quote the strip by the day a contract on it settles; read the last contract by position (`vix_fut_last`) |
| A scheduled print read as late | October's PCE was 48 days past its month, over the 45-day clock, while November's was scheduled for 23 Dec on this year's delayed calendar (v154) | A series whose next month is on the calendar within 60 days of that month's end is not late; the calendar entry carries the proof |
| A year turn in date arithmetic | The draft's next-month helper put December's next month in January of the same year; the audit's twin had it right, and the two agreed only on the months they were run on (v154) | Compute a next month from the first day after a month's end; an engine check pins Nov, Dec and Jan |
| A hard bound on a quarter-end table | The trend sleeves' trailing returns come from quarter-end tables, so 31 Aug and 1 Sep figures passed the 105-day bound before the next table (v154) | Refresh each quarter's table when it appears; flag at 75 days (`trail_stale`); the bound's date goes in the review's near limits |
| A direction typed in the page script | The Report's Hormuz what-if typed "Brent's fall prices a surplus" in static page text; Brent rose $6.49 on 16-17 Dec (v154) | No level or direction word in static text; say it from the payload, or say only what holds either way |
| "This week" in a note | The earnings note's "This week Oracle's revenue rose" and "this week it answered itself" would have outlived the week (v154 draft) | Name the day, the session or the fiscal quarter |
| A dedupe that keeps the oldest title | Removing seven duplicate URLs kept each URL's first entry, so the J.P. Morgan fact sheet read "31 August 2026" beside a 30 Nov look-through, and six more titles named old dates (v154) | A URL cited again takes its newest use in its title, the earlier in brackets; read the surviving entry after any dedupe |
| A fact typed in two blocks of one slide | The look-through and the target check each typed the newest holdings list found, and for three funds from v153 they named different ones ("a year old" beside "HSBC's 30 Sep top 10") (v156) | Type it once and let both read it (`LT_NEWEST`); a reason that follows from a date is worked out from the date; mutants `m_ltwhy`, `m_lttwo` |
| A count that a roll leaves behind | The money market's build-up said BSP's rate followed "a fourth consecutive hike" after the fifth; the rate beside it had rolled (v154-v155) | Read counts from their input (`_ordw`); read the fund build-ups at each central-bank decision; mutant `m_bsphike` |
| A format that fits today's value | The record the peso passed was printed at two decimals, right for 64.17 and wrong for 64.195 (v156, found before it printed); equal FedWatch reads would have printed "83-83%" | Print a level at its own precision; ask what the format does when the value changes shape: another decimal, two equal ends |
| A check that reads nothing | v156's check on BSP's hikes ended a sentence at the "." of "5.75%", found no count in the text it was written for, and passed; its mutant was the only witness | A check that searches prose also counts what it found and fails on too few; run its mutant alone first (`mutate.py m_name`), then the full run |
| A copy of a figure that no check reads | The register's PortWatch row read 15 Nov's count from v121 to v154, and the README's held-out sentence kept "5% of B" after v154's re-run, while the engine's figures were right (v155) | Every figure a doc quotes as current is held to the payload by a check, or is written as history with its version; the audit now reads both |
| A rule's holiday clause | `brent_last_trade` took the last business day of the month; ICE ends a day earlier on the eve of New Year's Day, so the due lists of v154-v156 dated February's last trade a day late (v157) | Read an exchange rule to its end, exceptions included, and pin one real date for each; WTI's rule missed its holidays the same way (v152) |
| A register row no check reads | The FedWatch, VIX quote-date and Portfolio A rows stood two to three reviews behind the page (v154-v156) | Every register row that states a live figure is held to the payload; when a value rolls, search the register for its old one |
| A stripped zero | `f"{x:.3f}".rstrip("0")` prints 64.237 and 64.28 correctly and 64.30 as 64.3 (v157, found before it printed) | One helper per kind of price (`_php`), with a floor on its decimals |
| A mutation run on a failing page | With one check failing on the clean page, every mutant reads as caught by that line (v157) | The run reads the clean page's failures first and does not count them; its first line names them |
| An input read by a built name | Retiring what no search finds took out three inputs that code reads as `f"spx_{day}_chg_pct"` or by family (v158, caught at once by their checks); the cleanup check had the opposite fault and excused every member of such a family | Before retiring, look for keys built from parts; excuse only the member the reader wants (the newest month, a recent session), and re-run all four checkers before writing it up |

## Procedures

**Weekly full fund check** (the first review of each week). Notices for all 22 funds and their managers, and each
manager's owner (an acquisition or change of control, v153); each trust fee
on ATRAM's page; each target's class, charge, mandate and benchmark; the top-10 lists (refresh any found in two sources,
flag any past 60 days); the payers and their rates; the long-run assumptions' edition; the 1-year gap test; the held-out
re-run. Record each fund's finding in its target-check record.

**Contract expiry and roll**
- *Brent* (ICE): the front contract's last day is the last business day two months before delivery, or the business day
  before it when that day is the eve of Christmas Day or New Year's Day (February 2027 ends on 30 Dec 2026). On that day carry
  the expiring contract's settle in the series and say "on the X contract's last day"; record the next contract's settle
  the same day as its own input (as `brent_next_30nov`). When the next session is carried, move that settle into
  `brent_roll_priors[next date]` so the move chains within one contract.
- *WTI* (NYMEX): trading ends three business days before the 25th of the month before delivery (four if the 25th is not a
  business day). The first session after the roll chains off the new contract's own prior.
- *VIX futures*: the strip's front month settles 30 days before the next month's third Friday; refresh the board when the
  front contract nears settlement.
- Re-check the year-ago base (within three days of the anniversary, on the same contract month where possible).

**Month-end band review** (the first review on or after a month's last session): read the budget gauge on the month's
last-session inputs, add `(month-end, reading)` to `DDG_REVIEWS`, and say whether two reviews now share a band. Volatility
is not in the reading.

**Quarter-end trend roll**: once the quarter's index returns are published, add the quarter to the trend window and
drop the oldest; re-derive the z-scores and the reversal.

**C's age cap**: on the owner's birthday the cap steps down one point; re-run C and say whether the cap binds.

**A second review on the same data date** (no session closed since the last): keep AS_OF; re-date REVIEW_DATE's note;
set DRIVER_PREV to the scores just published, so a score that moved last time now reads HELD; carry the releases and news
since the last cut-off (marked as after the close where they are); re-try anything held on one source; skip the periodic
items already done that day; re-run every check, the held-out script and the mutants. A score that moved last time has
its note and summary rewritten to open with HELD ("where vN raised it"), and its history comment gains a HELD line.
Open the report by saying no session has closed and naming the next ones (Seoul and Tokyo about 06:30 UTC, Manila about
07:00, New York, the VIX and the oil settles about 21:00), so I can choose to wait for them (v141).

**Stated trigger fires**: apply the step, write the next one, check it against the floor rule and the guards, and say in
the summary which trigger fired. Anchor the next step to a level in the series (v140: "a close under 16.61, 4 Nov's"),
add the move to the driver's history comment, and check that its six-month and year-1 readings still run from the new
score toward neutral.

**A rule change by the owner** (v139): record the owner's words in the changelog first. Then, in order: the engine's
inputs and rule (a limit lifted is a constant changed, and any rule that borrowed it gets its own, as D's fund limit did in v139);
the search's size, and whether the audit can still enumerate it; every sentence that names the rule, through one
helper with both branches; the held-out record (re-run, then re-type every figure that moved); the mutants written
for the old rule; the claims register's rule rows, the README's rule text and table, this file's step 6; then the
recheck pass (step 10). Report what each portfolio holds now, what the rule was binding, and any new concentration.

## Every section, and the step that covers it (v137; rewritten v144 from `struct.js --ids`)

Five tabs, thirty sections (Macro 6, Funds 6, Portfolios 7, Budget 6, Report 5), and the header and footer around
them. This table is the recheck list (step 10). Every element id the page renders is named below: the page check
(`validate.js`) fails on an id this map does not name, on one listed under another tab, on a section with no id named
here, and on counts that differ from the page's (v147), so a new section or field comes here with the step that covers
it. A review that skips a row has not covered the page. Visible / all is the words a reader sees
before opening any fold against the words in all of them (v158: 5,596 / 48,637, the folded Sources list 30,340).

| Tab | Section (element ids) | What to check | Step |
|---|---|---|---|
| All | Header (`asof`, `hg`) and footer (`asof2`, `revd`) | The data date, the headline gauge, the review date | 1, 10 |
| Macro | Overall driver gauge (`ghead`, `gauge`, `gv`, `gverdict`, `gsub`) | The headline equals the weighted scores; the verdict's words fit the number | 4 |
| Macro | Driver breakdown (`drivers`) | Seven scores; each summary and note opens HELD/RAISED/CUT against the last published; summaries' figures appear in the notes; triggers stated; each note inside the word budget | 1, 4, 10 |
| Macro | Drivers now / 3Y / 5Y / 10Y (`dphead`, `dptab`, `dpnote`) | Paths, ten-year averages, the gauge at each horizon | 4 |
| Macro | Regional ranking (`rhead`, `hzw1`, `tiltpp`, `rtab`, `rwhy`) | Four regions' scores, the horizon weights and the tilt per point; each latest session's reason keyed by its date; each note inside the word budget | 1, 4, 10 |
| Macro | Market trend (`trendlede`, `trendtab`, `trendnote`, `trendmath`, `trendsrc`) | Quarters, z-scores, reversal; quarter-end roll; the sources | 4 |
| Macro | Correlated sentiment (`corrtab`, `corrnote`, `cmat`) | The matrix (folded since v158) and how each driver lands | 4 |
| Funds | Fund slides (`fundsh`, `fundsheld`, `rail`, `dots`) | Eleven funds' jobs, fee stacks, forecasts, payout (last → next 12 months) and weight in A / B / C; each role line's claim, a superlative read from the payload (v147); each slide's note against its figures; the funds none holds; each target-check record and its two dates; Global Dividend's country line dated by its own sheet | 2 |
| Funds | Side by side (`ftab`) | Each fund's net CAGR, drawdown and volatility | 2 |
| Funds | Payout (`fpay`, `fpaynote`, `fpaysrc`) | Each payer's last 12 months against its next 12, on ₱1,000,000, and the change; the non-payers named; the rates' date and sources (v146) | 3 |
| Funds | Fee transparency (`feetab`, `feenote`) | Feeder and target layers; estimates marked | 2 |
| Funds | Look-through (`ltab`) | Regions and sectors underneath; each typed line (target, mandate, benchmark, former target) against the target's documents; a dated leaders line follows the 60-day rule | 2 |
| Funds | Stock level (`stocks`) | Top holdings dated within 60 days; the funds without a list fold under one line with their count and each reason (v158) | 2 |
| Portfolios | A vs B vs C (`vssec`, `pblede`, `listnote`, `donutA`, `donutB`, `donutC`, `donutAlr`, `donutBlr`, `donutClr`, `vswt`, `pbnote`, `abylede`, `abytab`, `abynote`, `addfunds`, `addfnote`) | The donuts and the weights table; the 22-fund list note; the four analyses year by year; adding funds (the held-out re-run) | 2, 4, 6 |
| Portfolios | Portfolio C (`csec`, `chead`, `clede`, `cpay`, `cpaynote`, `ccount`, `ccountnote`, `cnote`) | Stock share against the age cap; what each fund pays and its sources; each count's best | 3, 6 |
| Portfolios | Headline forecast (`hlsec`, `ptab`, `payvs`, `inctab`, `prtab`, `incnote`, `deltacard`, `pvs`, `ptab2`, `lenswin`) | The A-C table (no payout rows since v158); the payout card (next vs last 12 months), fund by fund and 2025 (`prtab`); who wins where and the versus pairs; the three lenses | 3, 6 |
| Portfolios | Feasible set (`ntotal`, `ntotal2`, `ntotal3`, `sixlim`, `nfeas`, `frontread`, `frontier`, `capnote`, `extremes`) | Mixes searched and inside the budget; the frontier; the extremes; the limit wording matches the rule in force (none for A and B since v139); the derived budget reference | 6 |
| Portfolios | Stress test (`stab`, `sdesc`) | Scenario oil levels against today's markets; what each scenario assumes | 6 |
| Portfolios | In pesos (`pesotab`) | ₱1,000,000 over ten years ties to each CAGR and drawdown | 6 |
| Portfolios | How each drawdown is estimated (`spv`, `fxv`, `fvoltab`, `ddform`, `ddk`, `ddcal`, `ddscal`, `ddktab`, `mmfloor`, `ddkport`) | The volatility term structure, the peso's volatility, betas, k and each portfolio's k, the money market's floor | 4, 6 |
| Budget | The reading and the budget (`ddhead`, `ddlede`, `ddbar`, `ddbarnote`) | The reading, the band, the budget in force | 5 |
| Budget | What each view says (`ddtab`, `ddtabnote`) | 6M, 7-12M, 2-3Y, 4-5Y and the 10Y anchor | 5 |
| Budget | The research by span (`ddy1`, `ddy1note`, `ddy1why`, `ddval`, `ddvalnote`, `ddtr`, `ddtrnote`) | Driver, valuation and trend readings, re-dated, their words read against the data; the years 2-3 column keeps a third decimal by design (v119), where the Portfolios tab rounds it | 4, 5 |
| Budget | The bands and the guards (`ddbands`, `ddguards`, `ddrule`) | Two month-end reviews in a band; geopolitics' floor; the VIX guard | 5 |
| Budget | What each step buys (`ddstepsh`, `ddsteps`, `ddstepnote`) | A to C at 20% to 30%, and B in a closure | 5, 6 |
| Budget | Why (`ddwhy`) | The rule and its history | 5 |
| Report | Rationale report (`whyalloc`, `rlede`) | Why B, read against the Portfolios tab | 7 |
| Report | 1 · The setup (`fedverb`, `fedrange`, `fedheld`, `fedvote`, `fedmeet`, `oddsnext`, `oddsnextd`, `ust10`, `ust10prov`, `ust10d`, `ust10pk`, `ust10pkd`, `ust10since`, `brentnow`, `brentyoy`, `brentyoyon`, `brenthighline`, `bspnow`, `ecbnow`, `imfea`, `bojnow`, `eps26`, `eps27`, `asiape`, `gaugenow`, `dvgeo`, `dvvol`) | Each live figure against the Macro tab: the Fed, the odds, the 10-year, Brent, BSP, the ECB, the BoJ, the IMF, Asia's earnings and multiple, the gauge, geopolitics, volatility | 1, 7 |
| Report | 2 · Volatility (`volpara`, `rampmath`) | The curve's date and levels; overtaken or not | 4, 7 |
| Report | 3 · Where the weight goes (`rweights`, `capwhy`) | One line per B holding with its weight in A; the rule's limits in force; B's moves against A | 6, 7 |
| Report | 4 · Global Technology (`gthead`, `techgap`, `gtcorr`, `gtecrates`, `gtddline`) | Who holds it first, then the case | 7 |
| Report | 5 · Cash (`rcashwhy`, `tblo`, `tbhi`, `tbd`, `rymonth`, `rycpi`, `rylo`, `ryhi`) | Who holds the money market; the T-bill range and auction date; the real yield against the latest CPI | 1, 7 |
| Report | 6 · Portfolio C, the conclusion and the what-ifs (`rccard`, `concl`, `rone`, `wikey`, `wiasia`, `wi1`, `wi2`, `wi3`, `hormuzdd`, `hzflow`, `hzflowd`, `hzrem`) | C against B; the one sentence and any fund at 40% or more; each what-if re-chosen; the Hormuz line's flow dated | 6, 7 |
| Report | Keeping this current (`catalysts`, `postponed`) | Past events retired; the next ones before each central bank; anything postponed | 1, 7 |
| Report | Sources (`srccount`, `sources`) | Every cited source listed once with a working link; disputes name their sources | 7 |
| Report | Method & limits (`feeest`, `gtcorr2`, `nfunds`) | Fee estimates, correlations, the number of funds | 7 |

## Report template

```text
ATRAM review vN - <date>, cut-off <time> UTC

A/B/C: <unchanged | what changed>. Budget: <reading> of 5, <hold | step> at <budget>%. Rules: <any change>.
Nasdaq Equity Income: <what moved>.

| | A | B | C |
| Weights | ... |
| Net total-return CAGR / drawdown | ... |
| Payout, last 12 → next 12 months | ... |
(C: <n> funds, stocks <x>% against a <cap>% cap. Band guards: ...)

What moved: <scores, with the trigger or evidence>. Markets: <one line each>.
Funds: <notices, fees, holdings, payers>.
Held: ... · Disputes: ... · Errors fixed: ... · Near limits: ... · Due next: ... · Your decision: ...
Checks: engine n/n; audit n/n; page n/n; held-out n/n; mutants n/n.
Rechecked: Macro n/6 · Funds n/6 · Portfolios n/7 · Budget n/6 · Report n/5 · header and footer. Not rechecked: ...
Sources: <links>
Not personal financial advice.
```
