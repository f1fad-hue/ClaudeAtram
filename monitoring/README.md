# Review runbook

**There is no automation. This is a manual runbook.**

Both Sunday routines were deleted on 2026-09-03 at the owner's request — the
review is now done by hand. Nothing re-runs on a schedule, nothing republishes
the artifact on its own, and no figure on the page refreshes itself. The page
carries an as-of date; once that date is more than a week old, treat every
forward-looking number as a forecast built on stale inputs.

This file is what to do when you sit down to review it. `REVIEW_COMMAND.md` is the
owner's standing review command - what each review must cover, tab by tab. `CLAIMS.md` is the
checklist of every figure and where it came from. `CHANGELOG.md` is the history,
including every bug found so far and how it was fixed — read it before changing
anything, because several of the traps are subtle and already documented.

## The review, in order

**1. Refresh the macro inputs** — the `VERIFIED INPUTS` block in
`model/engine.py`. Policy rates (Fed, ECB, BSP), prices (US CPI from BLS, PH CPI
from PSA, Brent), the VIX complex (spot plus the four observable futures — LEVELS only; the
maturities are derived from the settlement calendar, do not type them), the PH
T-bill curve and USD/PHP. Primary sources only. If one is unreachable, leave the
prior value and mark it stale — never guess.

**2. Re-score and re-optimise.** Seven drivers and four regions across
3Y / 5Y / 10Y (since v71; 5Y / 10Y in v70, 1Y / 3Y / 5Y / 10Y in v68-v69, 3M / 6M / 12M /
10Y before), then the gauge. Each driver's score is its reading now; its 3-year reading (the
expected average over years 1-3) and 5-year reading (years 4-5) live in `DRIVER_PATH`, each
step between the one before it and neutral, and are re-judged whenever the year-by-year
evidence or the reading now moves far enough to change them.
Drivers and regions are scored on 1–5, 3 neutral (drivers from v119, regions from v120,
owner 21 Nov 2026; both were researched on 1–10 and rescaled until then), and so are the
headline gauge and every part of the budget gauge. The horizon weights are each view's share of the ten
years (30 / 20 / 50) and are not to be tuned. Every portfolio is built from the
same four analyses (owner, 16 Nov 2026, v107) — the regional rankings, macro sentiment
(the drivers' rates and energy tilts, read on each driver's ten-year path), **market
valuation** (the valuation driver's path at year 1, years 2-3, years 4-5 and years 6-10,
weighted 10 / 20 / 20 / 50 by the years each covers, `VAL_BLEND_5`, at the regional rate per
point on each fund's equity share; neutral at 10, where the long-run base prices it) and the
**market trend**: each equity sleeve's market over the past year
(momentum, for year 1 ahead) and the past 3 and 5 years annualised (reversal, for years
2-5), each view taking them by the share of its years inside each window, z-scored against its own long-run drift and volatility, with the 10Y
score held neutral. A reads them at 10 years alone; B and C at 1, 3, 5 and 10. Year 1 is
researched on its own for every analysis (the regions' `REGION_Y1` from v108, the drivers'
`DRIVER_Y1` from v103); years 2-3 are implied by each three-year reading, so the blends do not
change. Re-judge each region's year 1 with its three-year score: a check holds years 2-3 between
year 1 and years 4-5. The volatility curve tilts no forecast from
v107 (the `VOL_SENS` tilt and the Volatility tab are retired): its ten-year level sets each
fund's volatility and so its expected drawdown (Portfolios tab, "How each drawdown is
estimated"), and the VIX guards a raise of the budget. Refresh `TREND_INPUTS` (quarters and
`trail_ann`) and `TREND_END` at each month-end; a check fails once the window is a
month stale. Every
quarter must reproduce from its months where months are given, and a "1-year"
figure from a search is never used unless the months behind it reproduce it.
Every portfolio — A, B, C and every what-if — is
chosen by the one selector, `_Pick`: maximum growth since v77 - the highest net CAGR
inside the budget (as computed and as shown), a shallower drawdown deciding only between
mixes that print the same CAGR (`PIN_TIE_PP = 0`; the lowest drawdown within 0.05pp of the
best until v76). The tilts are derived rather than judged: the regional tilt is
`(score − 3.0) × 0.675` on 1–5 (the old `(score − 5.5) × 0.30` on 1–10); the rates and
energy tilts are each fund's calibrated tilt scaled by its driver's ten-year blend; the
valuation tilt is the valuation path's blend at the regional rate; and there has been no
volatility tilt since v107 (`VOL_SENS` retired) - the volatility curve sets each fund's
volatility and so its expected drawdown. Never change a score without rewriting
its rationale to cite the new evidence. Re-run the engine: it re-chooses A and B
by the one rule over the whole universe (C by the same rule over its own set) (eleven funds from the owner's 22-fund list
since 2026-10-22) - A and B over every mix, with no single-fund cap, no cash floor and no fund limit since v139
(owner, 2 Dec 2026; at most 5 funds, 35% in any one and 5% cash until v138) - on the 5% grid, each
summing to 100. A fund may be held at 0%. Every pick, and every what-if, sits inside ONE
drawdown budget: **the band's step from the owner's 25% base** (`DD_CAP = DDG_RECOMMENDED`,
v77; the base `DD_BUDGET_OWNER`, set 2026-10-27, v75). Never type a budget: the band moves it
through its guards (step 2c), and only the owner moves the base. The derivation it replaced (the 20/30/25/25 reference baseline's macro
drawdown less 2.83pp, 26.97% at v74) is still computed and published as
`dd_budget.derived_ref`, and the baseline stays in the payload, off the page, so it can
be re-derived; do not replace the baseline with a current pick, or the reference would
depend on the portfolio it judges. (The internal four-fund optimiser that ran beside the
picks was retired on 2026-10-22, v62.)

**2b. Re-check the 22-fund list's held-out funds** (`list22_held_out`). A fund enters
the search once its fees are confirmed - its trust fee on ATRAM's own page or on two
current listings that agree, and its target fund named with a published charge - and
not before. When one is confirmed, build it like the others (`ADD_FUNDS`, its factor
loadings, its vol sensitivity, its shocks in every scenario row, its look-through) and
remove it from the held-out list; the check that every one of the 22 is searched or
held out, never both, fails until both are done. Re-run `model/heldout_sens.py` for US Equity
Opportunity and Global Bond Income when their fees, the universe or **the drawdown budget**
move, and update `useq_w_*` / `gbi_w_*` with `heldout_run_cap` and `heldout_run_date`; a
check fails while the recorded cap is not the live one.

**2c. Read the drawdown-budget gauge** (`dd_gauge`, the Budget tab) at each month-end.
Each view reads 1-5 as the mean of three parts (v106; volatility left the reading in v90): the
macro drivers other than valuation, their weights scaled to one; the mean trend score of the five
trend markets; and market valuation, the valuation driver's own path on 1-5 - each over the span.
Valuation is left out of the macro part so it counts once (lesson 166).
From v103 the views are year 1, years 2-3 and years 4-5, weighted 20 / 40 / 40 by the years
of the first five each covers; years 6-10 are shown as the anchor and not weighted (neutral by
construction, lesson 107). Year 1 is researched (`DRIVER_Y1`); years 2-3 are implied by it and
the 3-year path (lesson 162). The bands (owner, 2026-11-16, v105): one-point steps from 20% to
30% - 2.50-3.50 holds at 25%, each 0.30 below 2.50 tightens a point (20% under 1.30) and each
0.30 above 3.50 raises a point (30% from 4.70). Until v105 they were under 2.5 → 24%, 2.5-3.5 →
25%, 3.5-4.25 → 26%, 4.25 and over → 27%. A step is
recommended only when (a) two month-end reviews running land in the same band - append
each review's reading to `DDG_REVIEWS` with its date, never a mid-month one - and, for
a raise, (b) Geopolitics scores above 2.0 and (c) the VIX closes at or under its
long-run 19.5. Since v77 (owner, 2026-10-28) the recommended step IS the budget for A and
B: when the guards clear, the next roll re-chooses both at the new step, and the CHANGELOG
records the step. `DD_BUDGET_OWNER` (the base) changes only on the owner's instruction,
with its date. Never type a band, weight or guard into the page; the step table is rebuilt
by the rule at each cap. Re-run `model/heldout_sens.py` whenever the budget steps.

**2d. Clear the catalysts on their own market's clock.** AS_OF is the newest session
carried, usually Manila's or Seoul's; a US decision or data print (the FOMC, GDP, PCE, CPI)
happens after both have closed. Remove a US catalyst once a US session on or after its date is
carried (`CATALYST_CLOCK`, the US equity date), every other one once AS_OF reaches its date.

**3. Re-verify the claims** in `CLAIMS.md`, marking each VERIFIED / CHANGED /
STALE / UNREACHABLE with the date. Do not promote a claim from "verified via
search result" to "verified at primary source" unless you actually opened the
document.

**4. Audit before publishing.** Run the engine — every check must pass, and never
loosen one to get green. A check can encode a false assumption; one did, and the
fix is recorded in the changelog. Confirm the published page and the engine still
agree figure for figure. Cross-check the figures written into the page's prose
against the payload. Render at 412px and look at it.

**5. Publish, then push** — or better, push first. The repo is the source of
truth; the artifact is a rendering of it.

## Invariants — a job must never break these

1. A and B are chosen by the one rule over the whole universe; neither is set by
   hand. A fund at 0% is allowed. A fund removed from the list (the two peso bond
   funds, 2026-10-21) never comes back without the owner's instruction. Every fund
   on the 22-fund list is either searched or held out with its reason (v63).
   The 50%-pinned Portfolio C was retired at the owner's request on 2026-10-28 (v76) and
   again on 2026-11-12 (v101), the four-fund D on 2026-10-27 (v74); neither comes back
   without the owner's instruction. The keys carry the owner's later portfolios - C from
   v125 (the four income funds and the money market; the owner's three funds v111-v124) -
   chosen by the same rule over its own set, never set by hand. The later D (v96, Nasdaq
   Equity Income the largest of two to five funds) was retired on 2026-12-03 (v142);
   the engine and the audit each check that nothing of it comes back.

2. Every allocation weight ends in **5 or 0** and each portfolio sums to **100**.
3. Every figure on the page comes from `model/engine.py`. If a model OUTPUT is
   typed into `dashboard.html` by hand, it is a bug — move it into the payload and
   render it. `checklist.js` enforces this two ways: C1 requires every hard-typed
   figure to be a rounding of some payload number, and C2 is a ratchet freezing the
   count of hard-typed figures at 41 (all inputs and constants, no outputs). C1
   alone is not enough — it cannot catch a wrong figure whose value coincides with
   an unrelated model number, which is exactly how a stale −40% drawdown survived.
   Raise the ratchet only with a reason.
4. `python3 model/engine.py` exits 0 with all sanity checks passing *before*
   anything is republished.
5. Only primary sources. The issuing institution's own publication, never an
   aggregator or a secondary quote of it.
6. An unverifiable number is **labelled on the page as an estimate**, never
   quietly presented as fact.
7. Light theme, mobile-first, bottom tab bar. Do not redesign it.
8. Anything the calendar determines is **derived, never typed**. VIX futures
   maturities come from the settlement rule and `VIX_QUOTE_DATE`; typing them
   is how the time axis silently drifted three days off its own prices.
9. Every number in a driver, region or fund note must be a rounding of a published
   input — not just the named quantities. The verifier enforces this; it is how a
   stale "closed 4.92%" and a "$106 oil" survived guards that only looked near the
   word "Brent". A model assumption stated only in prose is not published: if a
   number moves the model, it goes in the inputs.
10. State a disruption on the measure that reaches the portfolio. Hormuz was
   published as a "~93% shutdown" from vessel counts while oil flows were at
   two-thirds of pre-war — a claim the model's own Brent input contradicted. Where
   sources disagree, publish the range, not the most dramatic number.
11. Never pair one source's current reading with another source's baseline. Goldman's
   15.5 mb/d against a 20.0 mb/d baseline from a different measure gave 22% where
   the source said a third. Keep a source's own pair together.
12. Reference data (fund fact sheets, holdings, sector splits) must carry a real
   date — day precision, not "2026" — and be within 60 days of `REVIEW_DATE`. The
   JEPQ table sat on a 73-day-old sheet with Tesla in a top ten it had already left.
13. `AS_OF` is the market data date; `REVIEW_DATE` is when a human last worked the
   page. They are not the same on a weekend, and reference data retrieved during a
   review is legitimately newer than the market snapshot.
17. A market print that will not CHAIN is not a print. Every close must reproduce
   the next day's published move; where three reported figures for one session are
   mutually inconsistent, publish none of them and say the series lags. The
   arithmetic chain also settles disputed DATES - a move off a confirmed close can
   only belong to the next trading session.
19. Renaming or removing a payload field IS a page change - the page reads fields by
   name, and no data-level check can see the break. Grep `dashboard.html` for the
   field name BEFORE the rename. Three page breaks in four days came this way.
20. An input named for a pending event must be renamed when that event resolves.
   `fed_hike_odds_sep` outliving the September FOMC asserted that a decided meeting
   was still open. Catalysts leave the list when they happen; so do their inputs.
   The rename is only half of it: GREP THE PROSE that reads the field. The report
   tab still said "FedWatch puts the 16 September hike at 50.9%" after the field
   had correctly become `fed_hike_odds_oct`, so the number was right and the
   sentence was a lie.
21. A prose check that asks "does this quote match SOME published input" is not a
   staleness check. "Brent at $109" passed for nine days because $109 is within a
   dollar of the dated four-month high, while spot was $103.87. Scope by CONTEXT,
   not by loosening or tightening tolerance: an undated present-tense quote must be
   spot; only a quote sitting beside a date may cite a dated input. Dateness
   attaches to the QUOTE, not to its sentence - one sentence holding both a current
   level and a dated high will otherwise exempt both. And do not key the pattern on
   a benchmark's name: "$106 oil" names nothing and drifted underneath a regex that
   required the word "Brent".
22. A superlative is a claim about WHICH number, not just how big. "Its highest
   since 2007" was rendered from `ust_10y_prev` - correct only while the previous
   close and the intraday peak coincided, which ended the day they diverged. If a
   figure carries a superlative, bind it to the input that owns the superlative,
   and DATE it: `brent_high` had its date typed into prose and was wrong by five
   days from the moment the high moved.
23. A stale input ages SILENTLY when everything paired with it ages too. The VIX
   strip and its spot are quoted together, so every internal consistency check kept
   passing while the pair drifted 15 days from the market. Two things fix that, and
   both are needed: an EXPIRY derived from the data's own structure (one 30-day
   roll window, because past that the front contract has settled), and an
   INDEPENDENT reading that the model never sees - VIX3M measured the error at
   -4.97% and gave its sign, which disclosure alone never did.
220. AN EXEMPTION GROWS WHILE NOBODY LOOKS AT IT. The cleanup check excused inputs read by pattern - a release series, an index's
   daily move - by the shape of their names. The readers want one member of each family, the newest; the exemption covered all
   of them, for ever, so fifty-five dead figures gathered under it while the changelog reported that every input was read. An
   exemption is a claim that something else is watching: write it as narrowly as that something reads, and count what it lets
   through, not only what it stops (v158).
219. A TEST THAT ALREADY FAILS HIDES EVERY OTHER TEST BEHIND IT. The year-end left one check failing by its own rule, honestly,
   for a reason outside the model. The mutation run asks only "did the audit fail?", so with that line red every planted
   error would have read as caught, and the run would have printed a perfect score while testing nothing. A detector is
   measured against its state before the plant: read the clean page's failures first, set them aside, and count only what
   the planted error adds. The same holds for anyone reading the checks: one known red line is where a new one hides, so
   name it, date its end, and compare the list, not the count (v157).
218. ONE FACT, ONE PLACE - EVEN ON ONE SLIDE. Each fund's slide carried the newest holdings list found in two blocks, the
   look-through and the target check. v153 refreshed one and not the other, and for ten days three funds' slides disagreed
   with themselves: "the newest list found is a year old" beside "HSBC's 30 Sep top 10, past the 60-day limit". Every check
   passed: each block's figures traced, and no check compared the two. Agreement between copies is not worth checking when
   the second copy need not exist. Type the fact once, let every sentence read it, and work out what follows from it (too
   old, or one source) from its date, so the reason cannot outlive the fact (v156).
217. A FIGURE COPIED INTO A DOCUMENT NEEDS A READER, OR A DATE. The engine rolled PortWatch's count four times and the
   held-out weights once, each checked; the register's row and the README's sentence that quoted them were read by no check,
   so one stood a month stale and the other a review. A copy outside the payload is a second source of the same figure, and
   it ages silently unless something compares it with the first. Either hold it to the payload with a check, or write it as
   history - "at v121", "until v153" - so it cannot be read as now (v155).
216. REMOVING A DUPLICATE IS AN EDIT TO WHAT SURVIVES. The duplicate-URL check passed once seven repeated sources were
   removed, but the entries kept were the old ones: the J.P. Morgan fact sheet's title said 31 August beside a look-through
   of 30 Nov, and the register's row still listed 31 Oct. A check that counts duplicates cannot see which copy is right. When
   a cited page is re-read, its one entry takes the newest use, and the rows that quote it move with it (v154).
215. A CLOCK MEASURES AGE; LATENESS NEEDS THE CALENDAR. Three checks failed this review on figures that were not
   stale: October's PCE at 48 days, with November's scheduled for 23 Dec; Michigan's first read at exactly 14 days, its final
   due hours after the cut-off; and the VIX strip, whose December contract settled under a lookup by its label. Each clock
   knew how old a figure was, not whether a newer one existed yet. Let the calendar answer: a print on the calendar inside
   its window is not late, a final due after the cut-off is not missed, a strip is re-quoted by the day a contract on it
   settles. The first fix carried its own bug - December's next month in the same year - which the audit's independent twin
   did not share. Two implementations agree only on the cases they are run on, so pin the edges (a year turn, a month's
   end) with a check of their own (v154).
214. A NOTICES SEARCH FINDS ONLY WHAT IS FILED AS A NOTICE. Every fund check searched each fund and its manager for fee,
   target, merger, closure and manager notices, and for ten weeks found nothing for Asian Multi-Asset Income. Yet on 1 Oct
   its target's manager, Schroders, was bought outright by Nuveen. A change of control is announced by the parent company,
   not the fund, and reaches a fund's holders, if at all, in a letter like the one sent on 16 Oct to another Schroder
   fund. Search the owner as well as the manager. The same goes for any fact one level above the thing checked: it needs
   its own search, because the thing's own documents will not carry it (v153).
213. A CHECKER IS CODE TOO, AND ITS COMMENTS ARE NOT READS. v150 taught the audit that a comment naming a key is not a
   read of it - in the engine. The audit's own file was still counted whole, and its comment explaining the fix named a real
   dispute key as the example, so that key could never be found unread; the Sources list did the same for 15 more, each
   title naming the record it supported. A rule about what counts as evidence has to be applied to the checker's own text
   and to every list that merely mentions things, and the only proof is to plant the case and watch it fail - which is how
   this one was found: the planted record passed (v152).
212. AN EVENT THE MODEL WAITS FOR CHANGES THE WORDS AROUND IT, NOT ONLY THE NUMBER. The Fed's 9 Dec hike moved one
   input, the target range, and that was the easy part. The page's setup line typed "The Fed held at" and "FedWatch has a
   hike by December at"; the stress test quoted the 2026 dots the hike delivered; a trigger waited for "a half-point to
   become the base case" of a meeting already decided; the note said "the hike the score assumed" as if no other outcome
   were possible. Each was true the day it was written and every check passed, because each read a figure that was right.
   When a scheduled decision lands, list every sentence that names it, its meeting or its odds, and make each one say the
   outcome from the inputs - or sit in a branch on the outcome - before the figure is rolled (v151).
211. A CHECK THAT COUNTS NAMES CAN BE SATISFIED BY THE EXPLANATION OF THE THING IT SHOULD FIND. The house-cleanup check
   asked whether each input's name appeared in the engine more often than its definition - and every dispute record's
   definition carried a comment naming it, so the comment was the read. 29 records back to 23 Sep and an expired
   contract's last settle had sat in the payload since v144 made the check "every input", each excused by its own note.
   The same review found six fund records saying "found at this review" for findings three to four weeks old: a word
   that is true when written and false at every later review, which no check of the payload could see because the text
   never changed. Both are the same fault - a check reading a proxy (a name, a phrase) rather than the property (a read in
   code; a dated finding). The audit now strips comments before it counts, keeps dispute records by their pattern and
   their age, and fails on "this review" in a record (v150).
210. A CLOSE NOT SETTLED CAN STILL BE KNOWN ON THE SIDE THAT MATTERS. 7 Dec's VIX close came in three reads - 23.25,
   23.26, 23.45 - none alike, so the two-source rule kept 4 Dec's 21.67 as the latest. The volatility trigger asked a
   coarser question: two closes over 19.5. Every read answered it the same way, so holding the score would have let a
   dispute about the second decimal overrule an answer no source disputes. A trigger reads the question it was written
   for: an unsettled day counts when every read agrees on the side, a mixed day stops the count, and the note says both
   that the level is not carried and why the step is taken (v149). The same review found two words a roll had made
   false - ", ending the run" of a T-bill auction, "its weakest since the record" of a close that was the record - both
   now read from the inputs they describe. And `m_dayref` was missed: the day-key check reads
   only sentences that name an index, and the roll had written "they had fallen 5.01%" - a pronoun is a sentence the
   check cannot see, so a quoted move names its index.
209. A TRIGGER THAT COUNTS NEEDS A SENTENCE FOR EVERY COUNT. The volatility note's next step was "two closes running back
   above 19.5 would take it back to 1.22", but its wording had two branches: all closes under the long run, or the step
   already taken. The first close over it (4 Dec, 21.67) fell between them and would have published "a close under 19.5
   would take it to 1.44" beside a score of 1.44. A trigger written as a count is a small state machine: each count it
   can reach gets its words, and a check holds the score to the count (v148).
208. A CHECK THAT READS THE OUTPUT CANNOT SEE A SENTENCE THAT IS RIGHT TODAY. The earnings note printed "On 4 Dec ...
   Seoul fell 5.01%" from the KOSPI's latest move. On the data date it is true, so every check of the rendered text
   passed; at the next roll it would print 7 Dec's move beside "4 Dec". The fault is in the source - a typed day beside a
   role key - so the guard reads the source (v147), and its mutant plants into the source, the first that does. The same
   trap had cost v135 and v144; a third time is a reason for a mechanical guard, not a known-traps row.
207. A CLAIM TYPED IN THE PAGE IS NEVER RE-READ BY A CHECK OF THE PAYLOAD. On 22 Oct the Report's Global Technology
   heading was bound to the data because Global Consumer Trends had a deeper drawdown; the slide's role line, typed in
   the page's script, kept "at the deepest drawdown" for six weeks. The checks re-derived every number and every note,
   and none read the page's own words. A recheck pass that walks the rendered page, with every fold open, found it in its
   first minutes (v147). Typed words are claims: a superlative or comparison is read from the payload or removed, and the
   page check tests the role lines'. The map the pass walks is checked for its shape too - each id under its own tab,
   every section mapped, its counts the page's - because a list of names cannot say where they are.
206. A REWRITE KEEPS WHAT IT DOES NOT RE-CHECK. v144 shortened the geopolitics note from 2,681 words to 395 and carried
   its trigger forward unread: "a clash with the convoy takes it to 1.0", which the floor rule has forbidden since 11 Sep
   while the stress test models a full closure at $130. Two days later the New York Times reported that very clash, and
   the note's own instruction could not be carried out. The same review found a superlative in an unkeyed summary ("its
   lowest close since 12 Nov") that had outlived its day by two sessions. A rewrite is a re-check: each trigger it keeps
   is read against the rules it would meet, a step that meets the floor is written as the owner's decision, and a day's
   superlative lives in that day's keyed reason.
205. A FOLD HIDES LENGTH FROM THE READER AND FROM THE REVIEW. Every note sat behind "Why", so the page check (no
   paragraph over 90 words visible) passed while the geopolitics note grew to 2,681 words of day-by-day record and the
   seven driver and four region notes to 10,800 words between them. Each review added a session and none took one
   away; the date-keyed dicts kept 53 past entries, and 284 inputs that only those passages read stayed in the payload,
   unseen by an orphan check that looked only at inputs new since the last commit. Inside that length two errors hid:
   the earnings note and summary read the latest Nasdaq move beside "23 Nov" ("rose -0.45% ... its best day since April
   2025"), and the README and register kept a derived budget reference the page had recomputed eight versions earlier.
   v144 rewrote the notes to the case for each score, pruned the dicts, retired the inputs, made the audit check every
   input, and tied the review command's section map to the page's ids. Length is a defect a check can count:
   `struct.js` counts it, and step 10 sets the budget.
204. A PORTFOLIO THAT COPIES ANOTHER IS A QUESTION FOR THE OWNER, NOT A COLUMN TO KEEP. From v139, when A and B lost
   their limits, D's own rule no longer bound and D held B's mix to the point. The review command asked each run to say
   so and keep the decision on the list; on 3 Dec the owner retired D. Removing it touched the engine's search, payload
   and 270 checks, the page's donut, section, report card and every "A, B, C and D", the audit's own re-run of D, four
   mutants, both held-out runs and nine figures of their record, and every document. Two things made it safe: a check
   in the engine and the audit that D stays gone (planted back as `m_dback` and `m_dwhatif`, each caught), and the
   page's error check, which found the one place - the drawdown table's `DM.d_k` - that would have broken the tab.
203. A PRINT WITH NO CLOCK IS CURRENT UNTIL SOMEONE NOTICES. The euro area's September inflation, 3.8%, was quoted as
   "the euro area is at" from v120 to v139. October's 4.0% came and went uncarried, and v138 - whose cut-off was six hours
   after November's flash - missed that too. Every market close here has a five-day clock; the monthly releases had
   none, so nothing failed. Each of eighteen monthly series now carries a clock in the engine and the audit (its newest
   month must end within 45 days of the review), the release checklist gained the flash HICP, and step 1 asks of every
   "latest" print whether a newer one is out. A clock is what turns "old" into "wrong" before a reader has to.
202. A LIMIT LIFTED IS A RULE CHANGED IN EVERY SENTENCE THAT NAMED IT. The owner removed A and B's cap, cash
   floor and fund limit on 2 Dec. The engine change was ten lines of rule and a new search (30,045,015 mixes, numpy
   with every mix near a rounding edge re-measured by the stdlib arithmetic; the audit on its own grid). The rest was
   prose: "100% in any one and at least 0% cash", "keeps each inside the budget" over a 0% cash line, "past the
   35% cap A and B keep", "fills the money market to the cap" - every sentence written around a limit printed
   nonsense once the limit was gone, and the validator passed them all. Write limits through one phrase helper with
   a no-limit branch, and read every tab after a rule change. Two more: a pure-Python audit of 30 million mixes did not
   finish, so a search's size decides its tool; and four CLAIMS payout figures for C had been stale since v131,
   found only because A and B's rows were rewritten beside them.
201. A RECURRING RELEASE NEEDS A CALENDAR, NOT A MEMORY. The euro area's flash PMIs came out on 23 Nov and seven
   reviews passed without recording them; the Europe note led with October's "four-month low" while November's flash
   had already printed. Each review went looking for the news it expected. The review command now has a monthly release
   checklist, and a review checks every row whose dates it spans.
200. A ROLL IS NOT DONE UNTIL THE DOCUMENTS AROUND THE NUMBERS ARE ROLLED TOO. v136 changed the README's data date
   and left its paragraph describing 23-24 Nov, and v135 and v136 cited some forty sources in their notes and added none
   to the Sources list. Nothing checked either: the audit reads the README's date and the register's headlines only.
   The review command now names both, and the paragraph is rewritten, not re-dated.
199. A WORD CHOSEN BY A CONDITION MUST BE RIGHT ON BOTH SIDES OF IT. The volatility note said an overtaken futures
   strip is "a floor under the near-term volatility, not a ceiling" - written when the VIX had risen past it. On 30 Nov
   the VIX fell 22.8% below the strip's spot, and the same words printed: below the spot a stale strip prices more
   volatility than the market does, a ceiling. When a flag fires in either direction, write both branches.
198. SERIES THAT ROLL TOGETHER MUST BE CHECKED TOGETHER. v137's draft rolled the 2- and 30-year to 30 Nov and left the
   10-year's series at 27 Nov, and the note read "it closed at 4.94% on 27 Nov, the month's last session". Every check
   passed: each tenor was inside its five-day limit. The engine now requires the three tenors to share a date, or the
   one left behind to carry a dispute or withheld record for the newer day.
197. A DATE PATTERN MUST KNOW EVERY MONTH. The check that a close is quoted beside its own day read "(\d+) (Sep|Oct|
   Nov)", written in September. On 1 Dec "1 Dec" was not a day at all, so a sentence naming "30 Nov" and "1 Dec" counted
   as naming 30 Nov alone and four correct sentences failed; a wrong one naming only December would have passed. Every
   date regex now lists all twelve months.
196. A TRIGGER WRITTEN INTO A NOTE MUST BE CHECKED AGAINST THE MODEL'S OTHER RULES WHEN IT IS WRITTEN. The
   geopolitics note promised "a step toward the floor" on a strike on Gulf energy facilities. From 1.22 the usual step
   lands on 1.0, which the 11 Sep rule forbids while the stress test models a full closure, and the conflict surfaced
   only when the trigger fired, mid-review, with a judgment call to make. Write each trigger with its destination
   score ("would take it to 1.11"), and test the destination against the engine's rules on the day it is written.
195. A KEY NAMED FOR ITS ROLE MUST NOT BE QUOTED BESIDE A FIXED DATE. `usdphp_prev` means "the close before the
   latest". v132's roll moved it to 20 Nov's 63.81 while its sentence still read "firmed to ... on 19 Nov", and the page
   printed the wrong close for three versions with every check passing: the figure existed and so did the date. Give a
   fixed date its own key (`usdphp_19nov`); quote a role key only beside its role's date (`_dday('usdphp_prev_date')`).
   The engine now fails on any `*_prev` quoted beside a typed date.
194. A WORD THAT DESCRIBES A LEVEL IS A FIGURE, AND GOES STALE LIKE ONE. v132's roll took the S&P out of correction
   (11.6% → 7.4% below its record), and every check passed while a note still said "the S&P in correction" and another
   priced the rebound "after the week's fall". The checks trace numbers, not words. So after every roll, scan the payload
   for level words ("in correction", "record", "overtaken", "lowest since") and relative dates ("Friday", "the week's",
   "today"), and bind each level word to the input that decides it, as the overtaken flag already is.
193. A RULE THAT DEPENDS ON A DATE MUST READ THE DATE, NOT A TYPED RESULT. v131 caps C's stocks at 110 less the owner's
   age. Typing "68" would have been right until 30 Dec and wrong after it, with every check still passing. The engine
   stores the birth date and takes the age on the review date; the audit re-derives the age from the birth date in the
   engine's source and the review date on its own; and the page says when the cap next steps. A cap can also silently
   become the binding limit: C's mix is now the same at every drawdown-budget step from 21% to 30%, so the budget no
   longer moves it - the page and the register say so.
192. WHEN ASKING WHAT A WORD MEANS, OFFER THE READING CLOSEST TO THE WORDS. "Payout 12 ttm vs 1yr" was asked about, and
   the options offered were next year's payout, the 1-year return, or both - but not the plainest reading, the payout a
   year earlier. The owner picked the return, then corrected it (v129): "dividend payout 12 ttm vs dividend payout 1yr
   past ... not the past 1yr return". The question should have offered the like-for-like comparison - the same measure
   one period back - first. v127's return rows were retired whole (inputs, payload, checks, mutants), not left beside the
   new rows.
191. CONCISE IS A RULE THE PAGE ENFORCES, NOT A ONE-OFF EDIT. v128 found the Portfolios tab showing 3,450 words and
   the Budget tab 1,945, most of it method and sourcing a reader needs only on asking. Deleting it would lose the record,
   so the page folds instead: after rendering, any paragraph over 60 words keeps its opening sentence and folds the rest
   under "More", inside the same element (so every check that reads it still reads all of it, and an element split by
   the fold keeps its id on the shown part only). The ledes were rewritten to lead with each result. The page check fails
   any paragraph showing more than 90 words, so the next note added cannot quietly undo it - and a note's first sentence
   has to carry its point, because that is the sentence a reader sees.
190. A PAST RETURN AND A PAYOUT MUST BE ON THE SAME FOOTING BEFORE THEY ARE COMPARED. v127 sets each portfolio's
   trailing-12-month payout beside its 1-year return. The 1-year figures come from a table of unit prices, which fall by
   every payout, so for a paying fund the payout is not inside them; the page adds the two and says it is approximate
   (today's payout rate, the year's price change). All the 1-year figures share one date, 11 Nov, the newest with every
   held fund, and the page says that date is before the week the Nasdaq fell 10%. A fund with no year of its own gets a
   stand-in that is named as one, and a fund with no figure on that date leaves its portfolio blank rather than averaged
   around.
189. AN ESTIMATE IS LABELLED AS ONE, WITH WHAT IT STANDS IN FOR. v126 shows each portfolio's trailing-12-month payout,
   but no ATRAM fund's own payout rate could be read; the figures stand on the target funds' yields, which each feeder
   says it passes on, with a second figure net of ATRAM's trust fee because neither basis is published. So the rows say
   "est.", are not ranked as a best, name every yield's sources and flag the one-source ones, and the payout is never
   added to a forecast: a fund paying more than it earns (Nasdaq Equity Income, ~11.4% against 7.68%) gives the
   difference back in its unit price. When ATRAM's own distribution tables become readable, they replace the targets'.
188. A PORTFOLIO DEFINED BY WHAT ITS FUNDS DO MUST CARRY THE EVIDENCE THAT THEY DO IT. v125 made C the dividend-income
   portfolio: its set is the funds that pay income to their unitholders, and that is a fact about each fund, not a
   setting. So the set is not a typed list alone - each fund carries a payout record (frequency, what it pays from, its
   sources; "pays" on two), the engine and the audit both hold the set to those records, the page prints them beside
   C, and the weekly fund check re-confirms them. A fund that stops paying, or an admitted fund that starts, changes C's
   set - and that is the owner's call. The income itself is not added to the forecast: a payout leaves the unit price
   lower by what it pays, so each fund's net CAGR already counts it.
187. A RECORD OF A RUN MUST BE CHECKED AGAINST THE RUN. The engine carries the held-out what-if's results as typed
   figures, and its check asked only that they sit inside the limits and carry a recent run date. v119 changed Asian
   Multi-Asset Income's forecast; the script's output moved (US Equity Opportunity's B at the peer fee 0 -> 10%, D at
   the listed fee 10 -> 5%, Global Bond Income's D at the high fee 10 -> 5%, Global Infra Equity's B and D figures),
   and the page printed the old run for five releases while every check passed. The script now compares all 29
   recorded figures with what it computes and fails on any difference. Re-dating a run is not re-recording it.
186. TWO CHECKS OF ONE RULE MUST SHARE THE RULE. The engine decided which calendar events are American from a hand list
   ("Fed decision" alone) and the audit from a pattern (which missed "Fed decision"), so on the next weekday Asia's data
   led New York's, each would have retired a different event a day early - and both would have passed today, when the
   two clocks agree. Where an engine check and an audit check must classify the same thing, publish the engine's
   classification and hold it to the audit's own rule.
185. A DERIVED FIGURE OUTLIVES ITS SENTENCE. `vix_spike_retraced_pct` was written in v98 for "71% of the 5 Nov jump
   given back"; the sentence went in v117, the figure stayed, and once the VIX closed above its 5 Nov level it read
   -67% - a "retrace" that is a new high - while its audit check passed, because the arithmetic was right. Five other
   VIX figures were published and read by nothing. A check on a number no reader sees guards nothing: sweep for
   derived inputs that no note, page or check reads, and retire them with their checks.
184. A SCALE CHANGE IS A ROUNDING, AND A ROUNDING CAN MOVE A KNIFE EDGE. v119 moved the macro drivers from 1-10 to
   1-5 by the fixed map (1 -> 1, 5.5 -> 3, 10 -> 5). Quarter points on 1-10 are ninths on 1-5, so every reading
   rounds at 2dp, and an implied span magnifies it: years 2-3 are (3 x the 3-year reading - year 1) / 2, so
   Valuation's 3-year 3.444 -> 3.44 took years 2-3 from 3.167 to 3.16. That was enough to tip one fund's valuation
   tilt across a rounding edge (Asian Multi-Asset Income 0.0452 -> 0.0446, so 0.05 -> 0.04) and re-pick D's
   near-tie. A second rounding can also break a rule outright: Volatility's 3-year 2.556 rounded to 2.56 puts years
   2-3 at 3.005, past neutral, so it is carried at 2.55. Before converting a scale, run the payload both ways and
   diff it; say what moved and why, and do not round a reading across a rule the checks enforce.
183. TWO SESSIONS CAN SHARE A CLOSE. Brent settled at $92.57 on 9 Nov and again on 20 Nov; the moment 20 Nov was
   carried, both "close beside its own day" checks flagged the note's 9 Nov sentence. A dated series' value is in
   its place beside any day of that series that carries it - read the series, do not assume a level is unique.
182. A FIGURE DATED IN PROSE IS DATED IN ITS KEY. v117 computed the week's moves from the LATEST close against 13 Nov
   and printed them as "the week to 20 Nov"; the next roll would have printed a six-session move under that label,
   and nothing would have failed, because the arithmetic stays right while the meaning moves. Any figure the prose
   ties to a day reads a key named for that day (`spx_20nov`), checked equal to the latest while that day is the
   latest; and a sentence that tells one session's story is keyed by the session, so a roll that forgets it
   stops the build.
181. A WIDTH IS READ FROM THE STEP IT DESCRIBES. The Budget tab's sentence took "each step down" from the first
   band below the hold zone in the list - the lowest, 1.00-2.20 - so from v109 it read "each 1.20 below 2.80"
   while every step was 0.15. Nothing checked the sentence against the payload's `step_w`, and the eye reads past
   a plausible number. A sentence that states a parameter is checked against that parameter (validate.js, v117).
180. A SUBSTRING IS NOT A MATCH. The register check accepted a headline that CONTAINED the payload's value as
   text, so "5.4" (the 30-year's 5.40 printed %g) passed inside a stale "5.47% (13 Nov)" for six releases.
   Numbers in prose are matched as whole numbers, never as substrings.
179. A FIT IN ABSOLUTE UNITS IS A FIT AT ONE LEVEL. The factor loadings were fitted in volatility points when the
   curve's 10-year vol was 19.42; when the v117 re-quote raised it, every fund's own vol rose with it but the
   factor parts did not, so every off-block correlation fell and the check that the fit reproduces the typed
   block failed - the first re-quote since the fit. Scale the parts with the level they were fitted at
   (`FACTOR_FIT_VOL_LT`), and let the check that the fit reproduces its source stand guard.
178. A STRIP HAS AN EXPIRY, AND A SPIKE IS WHEN IT ARRIVES. The 20 Oct VIX strip ran past its 30-day window in
   the week the VIX doubled. Re-quote while it is calm if you can; when it must be done in a spike, take the
   exchange's settlement in two copies, test it against VIX3M on the same close, and expect it to be flagged
   overtaken at once - a re-quote moves the long-run vol, every fund's drawdown and, through the budget, the
   picks, and the report has to say that this, not the drivers, is why the mixes moved.
177. A NUMBER IS NOT USED BECAUSE ITS VALUE APPEARS. The dead-input check accepted a number whose value showed up
   anywhere in the prose, so v113's fed_50bp_odds_dec_17nov (4.3) passed on someone else's 4.3, and seventeen
   inputs nothing read had built up. A new input must be read by name (v116); the old ones were swept by hand.
   The same care applies to sanity checks: compare like with like. Global Consumer Trends' 33.3% volatility looked
   far above its target's published 24-27%, but the model's figure is implied volatility; on the realised basis
   (less the variance risk premium) it is 27.9%, a few points conservative rather than wrong.
176. A SIDE SCRIPT READS ITS INPUTS FROM THE ENGINE, OR IT DRIFTS. The held-out what-if typed Global Bond
   Income's trust fee, 0.90%, into heldout_sens.py, while the engine carried the same figure as an input. When
   ATRAM's own page turned out to say 1.00% (v113), fixing the engine alone would have left the re-run at 0.90%
   and published weights for a fee the page no longer stated. The script now reads gbi_trust_listed. And a
   held-out fund's "one listing" is still a fee: read it from the manager's page every week (runbook 154).
   Also from v113: two keyed days can share a figure (the KOSPI fell 3.59% on 3 Nov and on 16 Nov), so the
   audit accepts a figure beside any day of its own series that carries it.
175. A SPAN SPLIT INTO A RESEARCHED HALF AND AN IMPLIED HALF CANNOT MOVE THE READING. v112 split year 1 into
   months 1-6 (researched) and 7-12 (2 x year 1 - months 1-6) at 10/10: the halves average back to year 1, so
   the gauge read 2.93 either way. That is the honest design - the half-year shows where in the year the
   pressure sits without counting year 1 twice - but say so to the owner up front: the new research moves the
   budget only through year 1. And the path rule (now -> each span -> neutral, never past it) pins a short
   reading wherever the longer ones are flat: where year 1 equals the reading now, months 1-6 can only equal
   it too. Research those to confirm, not to set; and a figure with one source is left out of the note, not
   rounded into it (FactSet's quarterly growth, a nowcast, one futures quote were all dropped in v112).
174. A NEW PORTFOLIO IS A COLUMN IN EVERY TABLE AND A NAME IN EVERY LIST. Adding C (v111) touched about thirty
   places on the page alone: every "A, B and D", every `["a", "b", "d"]`, every table header, the donut grid,
   the frontier's labels, the Report's cards, the fund slides' weights and the drawdown coefficients. Find
   them by searching for the list of names and for each other portfolio's payload key, not by memory; then
   make the validator count the portfolios it draws and the audit re-pick the new one from its own generator.
   And a pick over a fixed set of funds is not monotone in its main fund's weight on a 5% grid, so its table
   shows each weight's best rather than a sentence that says "more is better".
173. A CHECK MUST COMPARE THE DATE IT MEANS. v103's year-1 check required the data date to be no later than
   `rule_date` - the date the owner SET the 1/3/5 rule (15 Nov), not the date the year-1 readings were researched.
   It passed by accident until the first roll past 15 Nov, then failed for a reason that had nothing to do with
   freshness. The readings now carry their own `y1_date`, checked against the data and the review date by the
   engine and the audit, and the page keeps `rule_date` for what it is: the owner's rule.
172. A REASON IS KEYED TO ITS SESSION, OR IT OUTLIVES IT. v104 printed 13 Nov's reasons only while 13 Nov was the
   latest session, but the citations beside the latest figures were plain text, so after the roll the Nikkei's
   2.42% fall read "as chip stocks recovered", the KOSPI's 3.59% "as early gains faded" with 13 Nov's sources,
   61,142.35 was labelled 12 Nov's close, and Brent's $92.44 carried 13 Nov's "mixed signs on the talks". The
   latest session's reasons and sources now live in dicts keyed by its date (US_LATEST_REASON,
   ASIA_LATEST_REASON, PH_PESO_REASON, PSEI_REASON): a roll that does not write the new session's own stops the
   build. The year-1 volatility text likewise said "under its long run" as a fixed word; it now reads the gap.
171. A HELD FIGURE PAST ITS LIMIT IS FLAGGED, NOT REPLACED. Two trailing returns crossed the 75-day limit (IXJ's to
   31 Aug, IXN's five-year to 1 Sep) with no newer figure in two sources. The fix is the Brent-base pattern: hold,
   flag (`trail_stale`), print the date beside the figure, and bound the flag (105 days) - never a single-source
   number, never a quietly widened limit.
170. SIZE A SCALE TO WHAT CAN REACH IT. The 20-30% band cut the gauge's 1-5 into 0.30 steps as if the
   reading could travel all of it. It cannot: four-fifths of it is years 2-5, whose paths step back to
   neutral and whose trend is reversal, and each view averages three parts. Stylized extremes run
   through the gauge's own construction read about 2.0 to 3.7, so six of the eleven steps could never
   fire. The steps now fit that reach (hold 2.80-3.20, 0.15 a step), the engine publishes the cases and
   the audit re-derives them, and a check fails if the worst case stops reaching 20% or the best 29%.
   When a scale is widened, test where the input can actually land before calling the ends usable.
169. SHOWING A YEAR IS NOT COUNTING IT AGAIN. Asked to read the regional rankings at 1, 3, 5 and 10 years,
   the tempting move is a fourth column weighted 10% beside the 3-year score's 30%; but the 3-year score
   already averages years 1-3, so year 1 would count twice and every forecast would move for no new
   evidence. Year 1 is researched on its own and years 2-3 implied, as the drivers' were in v103; the
   four printed spans at 10/20/20/50 reproduce every region's blend exactly, the engine and the audit
   both check it, and A, B and D re-derive unchanged. The table that shows all four analyses year by
   year is checked cell by cell against the blends the forecasts use, so it cannot drift from them.
168. TWO PICKS THAT AGREE NEED THEIR OWN SENTENCE. When the valuation tilt moved B onto A's mix, every
   sentence written for a gap between them still ran: "moving from A to B ... cutting expected maximum
   drawdown from −24.9% to −24.9%", "the same return, with less risk", "0.0pp more drawdown". The
   numbers were right and the sentences false. Each A-against-B sentence now tests for the same weights
   first and says so; read the Portfolios and Report tabs whenever a pick lands on another's mix.
167. A RETIRED TAB HANDS ON ITS INPUTS' OTHER JOBS. Removing the Volatility tab could not remove the
   volatility curve: it still sets every fund's volatility, so every drawdown, the budget and the picks.
   Only its tilt on the forecasts was retired (it moved them -0.02 to +0.01pp); the drawdown model
   moved to the Portfolios tab, the validator now requires five tabs and no Volatility tab, and a
   mutant puts `tilt_vol` back on a fund. A scan for classes and ids nothing uses found four rules
   the tab left (legend, lgi, stat, stats) and six older ones; the engine's dead names (two gauge
   readings v106 replaced, an unused best-mix table) went too.
166. A PART PROMOTED OUT OF A COMPOSITE LEAVES THE COMPOSITE. When valuation became the gauge's own part, it
   was already a tenth of the macro drivers; reading both would have counted it twice. The macro part now
   re-weights the other six to one, the Macro tab's headline keeps all seven, and the engine and the audit
   both re-derive the six-driver part from the drivers' own weights.
165. A WIDER BAND IS A FINER ONE, AND THE PERSISTENCE GUARD READS BANDS. Widening the budget to 20-30% in
   one-point steps cut the reading into 0.30-wide bands outside the hold band, so "two month-end reviews in
   the same band" now asks two readings to land within 0.30 of each other: a move from 3.6 to 3.9 is two
   bands, not one. The guard was left as the owner set it; say so when a reading straddles a band edge.
164. A CHECK THAT ASKS "IS IT FINAL?" MUST ALSO ASK "IS THERE A NEWER ONE?". Michigan's November first read sat
   unread for ten days behind October's final because the check asked only whether October's reading was final.
   A monthly series is checked for its age against its release rhythm (no reading older than one cycle and a
   half), not only for its own status.
163. THE SOURCES, THE VERB AND THE COMPARISON ARE DATED TOO. Rolling a session moved every figure, and the words
   around them stayed: "the VIX fell" beside a rise, "a third straight gain" beside a gain after a fall, 11 Nov's
   sources beside 13 Nov's close, and the latest Brent settle beside 11 Nov's move. Lesson 159 dates the reason;
   the verb comes from the sign, and the sources, the move and any streak go behind the same date guard as the
   reason, or are read by the figure's own date key.
162. SPLITTING A VIEW MUST NOT COUNT A YEAR TWICE. Asked to read the budget at 1, 3, 5 and 10 years, a
   first answer reused the 1-3-year average for "years 2-3" beside a researched year 1 and got 2.76 - year 1
   counted twice. The 3-year reading IS the average of years 1-3, so years 2-3 = (3 x it - year 1) / 2; the
   gauge then reads 2.80 on the same inputs, as the old rule did. When a span is cut out of a view, derive
   the remainder from the view and check the pieces re-average to it (the engine and the audit both do).
161. A TIGHTER EVIDENCE RULE RE-OPENS WHAT IT WOULD HAVE REFUSED. When the owner's command started counting
   a rewrite of a wire as the wire (12 Nov), the 11 Nov oil settles - carried on Reuters and MLQ, a rewrite -
   were re-checked the same day and re-sourced to an independent second (Vantage Markets' settlement table).
   A rule change applies to the figures on the page, not only to the next ones.
160. A RETIRED PORTFOLIO IS HELD GONE, NOT JUST DELETED. Removing C's code is half the job: a check in the
   engine and one in the audit assert it is absent from the payload, the what-ifs, the budget steps and the
   coefficients, and a mutant plants it back. Every loop or sentence written "A, B and C" is re-read, not
   renamed: six engine checks over "abc" had never covered D, and now do. The letters of the portfolios that
   remain are kept, so a name means the same thing across reviews.
159. A REASON IS DATED LIKE A NUMBER. The US one-line summary said the Nasdaq and the S&P rose "on 11 Nov on
   a hot October CPI": the moves rolled to 11 Nov and the reason, typed beside them, stayed on 10 Nov's fall.
   The long note had its reason behind an `equity_date ==` guard; the summary did not. A reason for the
   latest session is written behind the same date guard as the note's, or not at all.
158. A HELD READING IS RE-QUOTED WHEN THE EVENT IT WAITED FOR HAS HAPPENED. FedWatch's 9 Nov 84% was carried
   past a CPI that four sources agree took a hold to zero, because the quarter/half split after it disagreed.
   The figure carried is "a hike by the meeting"; when sources agree on that, it rolls, and the disagreement
   about its split is recorded beside it, not used to hold the whole.
157. A NUMBER THAT IS CHOSEN IS SEARCHED, NOT FIXED. "Best and recommended number of funds" is an output, so
   D's set spans every count the limits allow and the one rule picks the count with the mix; each count's
   own best is published beside it so the reader sees the price of one fund more or fewer. With no tie band,
   a fund earns its place by adding return; a shallower drawdown settles only exact ties. If a materiality
   band is ever wanted (fewest funds within X pp of the best), it is the owner's rule to set, not the model's.
156. A PAUSED REVIEW MOVES ITS CUT-OFF. v98 was cut off at 04:29 UTC and then paused for eight hours, in which
   Manila, Tokyo and Seoul closed. Publishing the first cut-off would have shipped Asia a session behind on a
   page dated that day. Roll what has closed, re-quote what the new data date puts past its limit (FedWatch
   was), and state the cut-off that was actually used. But a cut-off cannot chase the clock: after a
   second move, if the review pauses again, publish the verified build with its cut-off stated and the
   sessions it misses named, and let the next review roll them (v98 did, on 11 Nov).
155. THE PRIMARY SOURCE CAN OFTEN BE READ THROUGH SEARCH. Cboe, FRED, uitf.com.ph and atram.com.ph are blocked
   to the review, but a search restricted to the site returns a dated snapshot of the page. Cboe's own
   "previous close" settled the VIX's 6 Nov dispute after two reviews; FRED's DGS30 settled the 30-year's.
   Say "read through search", keep the snapshot's time, and still prefer the allowed environment.
154. A FEE IS READ FROM THE MANAGER'S OWN PAGE EVERY WEEK. Global Allocation's 1.20% trust fee was carried for
   weeks against a listing that said 1.50%, on the reasoning that the fund was not among the six repriced on
   14 Sep. ATRAM's own fund page said 1.50% all along. The weekly check reads each fund's page first; an
   older fact sheet and a stale listing do not outvote it.
153. THE 1-YEAR TEST NEEDS THREE DATED FIGURES. uitf.com.ph's daily table gives every feeder's 1-year peso
   return; a fund with both a peso and a dollar class on that table gives the exchange-rate move by division;
   the target's own 1-year return must be dated within a few days of the feeder's. Where the third is
   missing, record the test as not run and say which figure is missing.
152. A CHECK THAT COUNTS A PHRASE BREAKS WHEN THE PROSE IS REWORDED. The 10-year run check looked for "on the
   28th"; a note that said "on 2 Nov" left it nothing to test, and it failed on its count. Parse the sentence
   the figures live in and test every figure in it, so a rewording cannot empty the check.
151. A RETIRED KEY IS REUSED ONLY BY REWRITING ITS GUARD. The engine and the audit both held `portfolio_d`
   absent since v74. The owner's new D (v96) reuses the key for a different portfolio, so those checks were
   replaced by D's own - its set, its rule, its re-derived figures - not deleted, and the register keeps the
   old D as history beside the new one.
150. A WEEK THAT SPANS A ROLL HAS ONE HONEST CHANGE. On 6 Nov the settle seven days earlier was December
   Brent's last, so the engine quoted no weekly change, though January's own 30 Oct settle was on record as the
   roll prior. Read the new contract's roll prior, and name the contract: the continuous front month's fall is
   a different, larger number, and a reader comparing them needs to know why they differ.
149. A CHECK OR A MUTANT PINNED TO "THE LATEST DAY" GOES BLIND WHEN THE SERIES ROLLS. The VIX tripwire's witness
   compared the S&P's move only while the shock day was the latest; the day-copy mutant planted its error in a
   5 Nov key. Both went quiet the session New York rolled to 6 Nov. Witnesses read day-keyed records; mutants
   pick their target by state.
148. A CARD THAT NAMES A MONTH'S KEY GOES STALE ON THE NEXT RELEASE. The real-yield card read ph_cpi_sep for two
   days after October's print, the same failure its own comment recorded for August. Read the newest month on
   record (ph_cpi_latest), and let the audit re-derive the choice. A range across tenors spans all of them.
147. AN F-STRING SPLIT ACROSS LITERALS NEEDS ITS f ON EACH. The monetary note printed "{_dday(...)}" because the
   second half of a split sentence lost its prefix. The engine scans every published text and the audit every
   payload string for an unformatted placeholder.
146. THE VERB IS THIS REVIEW'S MOVE. A note that opens RAISED or CUT announces a change; carried into the next
   review that holds the score, it announces a move that did not happen. Before rescoring, set DRIVER_PREV to
   the scores the last published review carried; the engine and the audit read each note's first word against
   it, and the audit checks DRIVER_PREV against the committed release.
145. A COPY UNDER A DAY'S NAME MUST EQUAL THE LATEST WHILE IT IS THE LATEST. Prose pinned to 5 Nov reads
   nasdaq_5nov_chg_pct, the same session the rolling nasdaq_chg_pct carries; two inputs for one move drift
   unless something holds them equal. The engine and the audit now do, for every series.
144. THE AS-OF DATE IS SOMEBODY'S CLOSE: NAME WHOSE. The footer called 6 Nov "the Philippine close" because it
   was written when Manila was always the last market carried. When Tokyo and Seoul run a session ahead, a
   label that assumes which market set the date is wrong; read it from the series.
143. A TRIPWIRE NEEDS A WITNESS, NOT AN EXCEPTION. The 40% VIX move check guards against misdated closes, and a
   real +69.66% day tripped it. Raising the threshold would blind it; waiving the day would hide it. A
   shock day passes only when another market's own move the same session confirms it.
142. A ROUNDING OF A ROUNDING IS NOT A ROUNDING. 98.29 / 65.07 is +51.053%; rounded to 2dp it is 51.05, and
   51.05 printed at 1dp is "51.0" in binary floating point, a tenth low. A figure shown at fewer places than
   it is stored must be rounded, half-up, from the exact value, not from the stored one.
141. PLANT AN ERROR BY STATE, NOT BY NAME. The guard mutant set "the VIX guard" clear, and the day the VIX
   closed under its long run it changed nothing. The harness reports a mutant that changes nothing as
   not caught, so the run failed instead of passing, and that is the reason it does. A mutant that names a
   field whose value moves with the market will go quiet one day: pick its target by its state ("a guard
   that is red"), and keep one per branch.
140. A CHARGE BELONGS TO A SHARE CLASS. The target funds publish a charge per class - Global Infra's
   HSBC classes run from 0.15% to 1.10% - and a feeder's fact sheet gives one figure without naming the
   class. A charge whose class cannot be named is not confirmed, however official its document; on a fund
   that A, B or C holds, run the alternatives (Global Infra at 1.00% takes it out of B). And a record that
   names a class must carry that class's charge: Global Allocation's named A2 USD beside 1.13%, where A2 is
   1.77%.
139. A DISPUTE IS SETTLED BY THE PRIMARY SOURCE, NOT BY A COUNT. The 3 Nov VIX had two agreeing prints in v92
   and was held, rightly: four outlets disagreed and none was the exchange. In v93 Cboe's own page gave
   20.83 and the outlier's own next story chained from it. Resolve when the primary (the exchange, or the
   agency carrying its settle) and one independent source agree; until then, hold and record.
138. A NUMBER THAT TRACES BY COINCIDENCE IS NOT TRACED. The audit counts a note's number as sourced if any
   number in the payload matches it, and with five hundred inputs most small numbers match something.
   The Asia Equity Opportunity look-through's "70%" mandate floor had no input; it passed because a $70bn
   auction and a 70% shut-in also read 70, and retiring those two exposed it. Retiring dead inputs is
   also a test of the tracing check: re-run the audit after every retirement and read what newly fails.
137. RELATIVE WORDS BESIDE A ROLLING FIGURE GO STALE ON THE ROLL. "A day after rebounding 2.24%",
   "Asia took the next leg: the KOSPI fell", "back from the holiday" were true of the session they were
   written for and false the moment the KOSPI and the PSEi rolled - the f-strings updated the level and
   the sign, and the words around them did not. Before rolling a series, read every sentence that quotes
   it for "a day after", "the next", "again", "back from", "since", and make the day they refer to an
   input with its own key.
136. A DATE BESIDE A FIELD IS A COPY OF THAT FIELD'S DATE. "From 85% on the 28th" was right only until
   FedWatch rolled; the prior's date was an input all along. When a sentence names the day of a figure
   that has a *_date input, the sentence reads the input - search the notes for typed dates on every
   review, not just the ones the roll is about to move.
135. A MEAN OF TWO TIES HALF THE TIME. Averaging two 2dp figures lands on a final 5 whenever their sum is
   odd in the last digit, and binary round() sends it down. Three parts hid it; two exposed it on the first
   build. Any figure a band or a rule reads gets exact half-up rounding, like the printed CAGRs.
134. AN AUDIT CHECKS WHAT IT RE-DERIVES, NOTHING MORE. The audit's gauge checks read the published value
   against the published bands - so a wrong reading inside the right band passed, and so did my claim
   that it had rebuilt the gauge. A check that takes a published figure as its input confirms only that
   the page agrees with itself. Re-derive from the inputs, and when describing what a check covers,
   read the check.
133. AN EVENT IS PRICED WHEN ITS RESULT IS, NOT WHEN IT HAPPENS. The midterms were dated to the vote,
   and the clock read them as past once New York's 3 Nov close was carried - but the polls closed
   after that close, so no number on the page had seen the result. Date an event by the first
   session that can price it: an after-the-close release, a vote, an overnight decision.
132. A CHECK WRITTEN IN ONE MONTH MUST SURVIVE THE NEXT. The trend window's check said "the last
   month-end before AS_OF" for a window built from quarters; it held through October only because
   30 Sep is both, and failed on the first roll into November with nothing wrong. The month-end
   gauge review "due at the 31 Oct roll" had no check at all. When a rule is written, read it
   against the next boundary it will cross - the month, the quarter, the contract - not this one.
131. A ROLL DAY HAS TWO PRIORS, AND A COMMENT IS NOT A GUARD. On 2 Nov the series' previous entry was
   December's last settle and the day's move was off January's own: taking the first printed
   "down $12.87" for a $8.66 fall. The weekly change's comment said "same contract or None" and the
   code never compared contracts. Derive the contract on both sides of every comparison.
130. A DERIVED COPY MUST FOLLOW ITS SOURCE. The nets in hundredths were copied from the fund list once,
   at import; a script that rebinds the list then read the old copy - a crash for a list one longer,
   a silent wrong answer for one fund rebuilt. Rebuild a copy when its source changes, or do not
   keep one.
129. PRINT WHAT YOU RANK, EXACTLY. The rule ranks printed CAGRs, so the print is part of the rule. A
   binary float rounds 7.305 down and 7.135 to 7.13; the exact decimal sum rounds them half-up, the
   way the page reads. Print the exact figure, rank the same figure, and sum in a way (fsum) that no
   interpreter version changes.
128. KEEP THE CHECKS WITH WHAT THEY CHECK. The audit, the validator and the mutation harness lived in
   a scratchpad, and a container reset took them twice. They live in `monitoring/harness/` now,
   versioned with the engine, the page and the register they read.
127. A RECORD NOBODY SEES STILL TICKS. The 21 Oct review's own pick sat in A's payload, shown only
   if A matched it, under a two-week clock that would have failed a page that never displayed it.
   When a record no longer describes anything on the page, retire it - and make the audit check
   that it stays retired - rather than refreshing it to keep a check quiet.
126. A KNOWN EXPIRY IS A TASK, NOT A COMMENT. "Inside the 60-day bound until 30 Oct" sat in the
   engine for a week, v85 shipped on the 30th, and three holdings tables failed at the next review;
   the 2- and 30-year were one session from the same failure. Expiry checks now print the days left,
   and anything within a week of its bound is refreshed in the review that sees it.
125. A RELEASE CALENDAR IS NOT AN AGE. An age bound tight enough to catch a missed IMF edition
   quickly (105 days) fails falsely in a late year (112 days from October 2023 to January 2024); one
   loose enough not to (120) misses an edition for weeks. The check reads the publisher's calendar:
   once a release window has closed, that edition must be the one carried.
124. A SENTENCE COMPARING A LEVEL TO ITS HIGH MUST SURVIVE THE DAY THEY MEET. "Brent settled at
   $117.64, below the $116.72 of the 23rd" is what two notes would have printed on 30 Oct. Wording
   that depends on which side of a threshold a value sits is computed for both sides, and the audit
   fails the false one. Its first pattern stopped at any "." - including the decimal point in
   "$2.76" - and missed its own mutant: a check is not written until its mutant has failed it.
123. A FRESHNESS BOUND WIDER THAN THE CYCLE IT GUARDS GUARDS NOTHING. The IMF publishes quarterly; a
   120-day bound let July's edition pass for 17 days after October's. The bound is one cycle plus a
   week, and a figure a note quotes is read from its input, never typed beside it.
122. A FIRST READ HAS A FINAL, AND THE FINAL HAS A DATE. Michigan's October preliminary stood in two
   notes for a week after the final, while the register row said "final on 23 Oct". A preliminary
   reading carries its release date and a final flag, and the checks fail it two weeks on.
121. A NOTE IS PARSED; WRITE IT SO THE PARSER READS WHAT YOU MEANT. The 10-year check reads every
   "X.XX% on the Nth" in the monetary note as a 10-year close, so "the BoJ at 1.25% on the 30th" and
   the 2-year's "4.70% on the 27th" failed it. Other rates now carry their dates in parentheses.
120. A MUTANT THAT TYPES A DATE BREAKS ON THE NEXT ROLL, LIKE A NOTE THAT DOES. m66 replaced "on
   28 Oct" in a note that had rolled to the 29th; the harness would have crashed, not caught. A
   mutant derives what it mutates from the data, as the notes now do.
119. THE INDEX PROVIDER'S CLOSE OUTRANKS TWO PRESS PRINTS THAT AGREE. Reuters' 64,594.00 and Trading
   Economics' 64,595 for Tokyo's 29 Oct close agreed, and both chained from the carried 28 Oct close -
   and both were early. Nikkei Indexes (and FRED) had 64,659.47. A chain proves the arithmetic, not
   the timing; where the exchange or index provider publishes its own close, that is the source.
118. CHECK THE PUBLISHED VALUE AGAINST ITS OWN SERIES, FOR EVERY SERIES. Brent's latest was held to
   the last point of its history; the VIX's was not, so a latest typed a session behind passed
   the audit (a mutant found it). Every series that publishes a "latest" beside its history needs
   the same check.
117. A TYPED ORDINAL BESIDE A ROLLED VALUE IS A SECOND COPY OF THE DATE. "The S&P closed at
   7743.98 on the 27th" was true for one roll and wrong for four: the level moved, "the 27th" did
   not. Derive the day from the value's own date, and check every quoted close against it.
116. A RUN THAT REPORTS NO MISSES MUST SAY HOW MANY RAN. Four new C mutants were defined, but
   the edit that listed them was blocked with another command; the run printed 58 lines, every one
   caught, and read as a clean pass. The harness now compares the mutants it lists with the ones
   defined, refuses to start on a gap, and prints the count first.
115. A HEADLINE MOVED IS A HEADLINE MOVED EVERYWHERE IT IS READ. v80 made A's headline its 10-year
   view; the lens table used the headline as its "macro-adjusted" row, so A showed the 10-year
   figure twice for two versions. Name the column you mean (`q.macro`), not the variable that
   happens to hold it today, and check tables cell by cell, not just their totals.
114. A TABLE'S SHAPE IS PART OF WHAT IT SAYS. Twenty-six CLAIMS rows - the portfolios, the
   gauge, the fund list - had five cells under the three-column "Modelled assumptions" header,
   so the rendered register silently dropped their Kind, Source and Last-verified columns; and a
   row given an extra cell (v77, and again while writing v81) passed every check, because the
   checks read only the bold value. The audit now requires every row to have its header's cell
   count. A precision is part of what a figure says, too: "85.0%" claimed a decimal the sources
   ("85%") never gave, and is now carried as they printed it.
113. A CRASH IS NOT A PASS, AND NOT A CATCH EITHER. A mutant that removed a field made the
   audit raise a KeyError; the mutation harness counted only [FAIL] lines, so it scored the crash
   MISSED - right by accident, since a crashed audit reports nothing after the line that died. The
   check now reports a missing field as a failure, and the harness counts a crash as caught and
   says it crashed, so neither reading can pass silently.
112. RETIRING A FIELD RETIRES ITS READERS - ALL OF THEM. When the Fed decided on 28 Oct the
   October odds were retired with the meeting, as September's were, and the engine's checks
   moved to December's. The page read the old field by name, and its Report setup would have
   said "an October hike at undefined% on Invalid Date". The validator's scan for malformed
   text did not know "Invalid Date", so a second breakage of the same kind - the fee note's
   "raised to 0.58% from 0.71% on Invalid Date", live since 22 Oct, on a fee that was CUT and
   never dated - had passed it for a week. The audit now requires every macro field the page
   script reads to exist in the payload, and the scan knows "Invalid Date".
111. A PERCENT CHAIN CANNOT SEE A CENTS ERROR. The Nikkei's 27 Oct close was carried at 63,268.32
   (+1,078.67) for two versions; the true close was 63,268.37 (+1,078.72). The only chain on it was
   the percent's, whose bound - half a unit of the published 2dp - is about 3 index points, so it
   passed. What caught it was the next session: 685.82 points onto 63,268.32 gives 63,954.14, the
   one 28 Oct print no second source repeats, while 63,268.37 gives the 63,954.19 that three do.
   Wherever a source prints points, carry them and chain on them to the cent; the S&P, the Nasdaq
   and the Nikkei now do, as the KOSPI, the PSEi and the Dow already did.
110. A FLAG IS A CLAIM, AND IT IS COMPUTED THE WAY THE CLAIM IS. A's `in_budget` read the printed
   drawdown alone. Under the maximum-growth rule A prints −25.0% on the 1/3/5/10-year view against a
   25% budget and sits 0.0035pp past it before rounding, so the flag said inside while the search
   (raw AND printed, runbook 27) correctly treated A as outside - which is why B, picked on that
   view, returns 0.01pp less than A there. Every flag that restates a constraint uses the
   constraint's own test.
109. A DATE IS NOT A CLOCK. "Every pending catalyst is dated after the as-of date" assumed that
   anything dated on the as-of day had happened. Rolled to Manila's 28 Oct close, it failed on the
   FOMC, which decides at 2pm New York time that day - after the as-of and before any US session
   that could carry it. Moving the as-of back would have hidden the Asian closes; loosening the
   check to "on or after" would have let a decided event sit as pending for a day. The fix was to
   say which market's clock decides each event.
108. A TYPED RESULT CARRIES THE ASSUMPTIONS OF THE RUN THAT MADE IT. The held-out funds'
   what-if weights are outputs of `heldout_sens.py` typed in as inputs; when the budget moved
   from 26.97% to 25%, every check on them still passed, because they were checked for order
   (listed fee ≥ peer fee) and not for the budget they were run at. Record each run's
   assumptions beside its results and check them against the live ones.
107. A GAUGE THAT WEIGHTS A NEUTRAL-BY-CONSTRUCTION VIEW CANNOT REACH ITS OUTER BANDS. The
   10-year view reads 3.0 on every part by design (the driver paths end at neutral, the
   curve's forward vol converges on the long run, the trend score is taken at neutral at
   10 years), so the first draft, weighting it 50%, could move only between 2 and 4: the
   24% and 27% bands were unreachable whatever the market did. Before a band is drawn,
   drive every input to its extreme and show each band can be reached.
106. A CHECK THAT READS A FIXED SLICE CANNOT SEE WHAT IS ADDED BESIDE IT. The README table
   check compared columns two to five, so when D's column was due to go, a README that kept
   it would still have passed on A, B and C. Compare the whole row, and the header too.
105. A TOLERANCE THAT TRACES CAN ALSO HIDE. A number with no input of its own will, sooner or
   later, land within rounding of one that has: the fund's "75%" benchmark started tracing
   to Brent's +75.5% y/y the day oil fell, and its warning went quiet. When a warning
   disappears without a fix, ask what it matched.
104. WHEN TWO PRINTS BOTH CHAIN, THE SOURCE DECIDES. The KOSPI's 5,469.59 and 5,469.47 each
   reproduced from 5,550.30 with their own points change; the arithmetic could not pick,
   so a news aggregator was preferred to the exchange's own figure for four versions.
   Prefer the print that names the exchange, and keep the other in the comment beside it.
103. A DICT TAKES THE LAST WORD SILENTLY. Adding a newer baseline above an older one under
   the same key left both in the source and only one in the data, and the note printed the
   older day's 90.0% as the newer day's. Nothing errors on a duplicated key, so the engine now
   parses itself and counts them. When a value gets a successor, rename the old one first.
102. A NUMBER THAT MATCHES IS NOT A NUMBER THAT IS SOURCED. The 3-year notes said the Fed's
   median was 4.1% "at the end of 2026 and 2027" off the 2026 input alone; the traceability
   check passed because 4.1 was in the payload. The 2027 median turned out to be 4.1% too
   (FRED, MUFG), but nothing had checked it. Give each year its own input, and let the prose
   join two years only while their inputs agree.
101. REGROUPING HORIZONS IS ARITHMETIC; ONLY EVIDENCE MOVES A PORTFOLIO. Folding the 1-,
   3- and 5-year views into one 5-year average reproduced the old blend to the cent - the
   trend and volatility channels could not move, and did not. Every change in v70 came from
   five-year evidence that disagreed with the old path's average. When horizons change, say
   which part of the result is the new grouping and which is the new research.
100. A TOLERANCE IS SIZED TO THE SERIES, NOT TO THE CALENDAR. A year-ago base "within a
   week" is harmless for a series that drifts and wrong for one that jumped 5.4% in a day:
   Brent's y/y was 2pp high for two releases while every check passed. Ask what the
   series can do inside the bound before choosing the bound.
99. A READING IS NOT A FORECAST UNTIL IT SAYS HOW LONG IT LASTS. The rates and energy
   tilts took a Monetary score of 2.0 as if it held for ten years, beside regional and
   volatility channels that had always averaged their horizons. The inconsistency took
   0.73pp a year off Global Technology's forecast through its rates tilt alone, and no check
   could see it, because each channel was right on its own terms. Give every signal a path.
98. A WEIGHT AND THE QUANTITY IT WEIGHTS MUST COVER THE SAME YEARS. Implied vol at three
   years is the average from today; a weight for years two and three applied to it counts
   year one again. When the weights became shares of the holding period, the vol channel
   had to move to forward vol with them.
97. A NOTE THAT PRINTS "THE LATEST MOVE" DOES NOT KNOW WHICH WAY IT WENT. "The KOSPI fell
   {latest_chg}%" was true for one session and would have printed "fell 0.3%" for a 0.3%
   gain the next. A move that a sentence describes in the past gets its own dated input;
   only a sentence written for either sign may read the latest one.
96. A NAME THAT COMES BACK NEEDS ITS OLD GUARDS REWRITTEN, NOT DELETED. "Nothing left of
   Portfolio D" guarded against the retired review pick for four versions; the owner's new
   four-fund D tripped it on day one. The guard was right about the old D and wrong about
   the name: it now checks that the new D is what it claims, and that the old one's fields
   have not come back with it.
95. A TIMESTAMP IS PART OF A PROBABILITY. "FedWatch had December at 90% on 22 Oct" was
   the 09:12 GMT read; by the close the Treasury rally had it near 76-80%. A quote
   that moves inside a day carries its hour, or the prose built on it ("has barely
   moved") goes false the same afternoon.
94. A CLAIM ABOUT THE PICKS NEEDS A CHECK ON THE PICKS. "None holds it" in a fee note
   is true only until the next roll changes A, B or C. Every sentence that describes
   the selection gets a check against the selection, or it is a guess with a date.
93. ONE STANDARD MEANS ONE READING OF IT. Global AI was held out because its
   listings disagree (1.20% and 1.50%); Global Allocation was let in at 1.20% with
   DragonFi listing 1.50%. Two of three agreeing is not "no disagreement". The
   resolution here was to measure it - at 1.50% no pick changes - and say so; where a
   disagreement would move a pick, the fund waits.
92. A CROSS-CHECK MUST COVER THE SAME PERIOD. ACWI's 2026 quarters "compounded to
   12.92% against iShares' 12.90% year to date to 20 October" - quarters ending 30 Sep
   against a figure running to 20 Oct. The match was luck, and it hid a single-source
   series up to 1pp off the index. Check like against like, or it checks nothing.
91. ONE SOURCE THAT DISAGREES WITH EVERY OTHER IS NOT A SECOND OPINION. AAII had IXJ
   up 20.7% to 31 Aug; the monthly series compounds to 8.0% for January-August, and
   iShares' own NAV has 5.93% to 30 Sep after a -1.96% September - which is where
   8.0% lands. A cross-check is two sources agreeing, not one source cited.
90. EVERY FIXED WIDTH IS A UNIVERSE SIZE WRITTEN DOWN. Going from five funds to
   eleven broke, one by one: a CLAIMS check comparing the first six weights, number
   words that stopped at "six" and "eight", a validator expecting exactly three trend
   markets, six colour slots, and a count check that walked 8^11 grid points and hung
   the engine. None was wrong for five funds. Read a fixed length as an assumption
   about the universe, and derive it from the universe instead.
89. NO PREMIUM THE SOURCE DOES NOT PUBLISH. J.P. Morgan's LTCMA gives regions, not
   sectors, so health care, infrastructure, themes and consumer funds are all built
   on global equity. That is consistent, not neutral: listed infrastructure on a 7.5%
   equity return is the assumption most likely to flatter it, and it holds 35% of A.
   Name the assumption beside the weight it carries.
88. A NEW FUND CAN FALSIFY AN OLD SUPERLATIVE. "Global Technology: the deepest
   drawdown" was a heading, true for five funds and false the day Global Consumer
   Trends joined at -80%. A superlative over a set is a claim about the set; compute
   it, or it goes stale on the first addition.
87. ONE STANDARD FOR EVERY FUND. The owner held US Equity Opportunity out until its
   fee was confirmed; applied to the whole list, the same rule holds out ten more.
   The fund that would move the picks most (Global Bond Income, 30-35% of A) is held
   out by it too, and is shown as a sensitivity rather than quietly admitted.
86. GENERATE WHAT THE LIMITS ALLOW; DO NOT FILTER A GRID. A 21^(n-1) grid filtered
   down to the limit-respecting mixes is fine at five funds and impossible at eleven
   (30 million points against 322,725 valid ones). Generate the valid set directly,
   measure it with the same arithmetic as the published summary, and keep a second,
   differently written generator in the audit.
85. A COUNTERFACTUAL SAYS WHAT IT HOLDS FIXED. The retired four-fund what-ifs
   re-derived the drawdown budget on each alternative column; the universe what-ifs
   the page shows hold it at the live 27.17%, as A is chosen. On 22 Oct the choice
   decided three of the six B answers (B's band held 21 mixes). Neither is wrong;
   an unstated one is. The engine comment now names the budget it holds.
84. A NUMBER CAN TRACE BY COINCIDENCE. The bull-case row's "$65" oil passed the
   every-number-traces check for weeks because a 65% weight sat in the four-fund
   frontier in the payload. Retiring the frontier exposed it. An assumed level in
   prose gets its own named input (`brent_disinflation`), never a lucky match.
83. CODE THAT NOTHING SHOWS STILL COSTS CHECKS, AND HIDES GAPS. The four-fund
   optimiser stayed "for its checks" after the page stopped showing it: about 25
   engine checks, an audit section and four mutations defended an answer no reader
   saw, while the page's Asia fee sentence read `stress_pp`, which only those hidden
   what-ifs carried, and fell back to a typed "0.25pp". When the page drops a
   result, retire the code, and move each check to the thing that is shown.
82. A DATE BOUND POINTS ONE WAY. "The review is dated on/after the as-of date" was
   true on the day the review ran and false the next morning, when the data rolled
   past it. A recorded analysis may not post-date the data it is read beside; it
   may be older, within a stated age. Write the bound as "not after, and within N".
81. A KEY OUTLIVES ITS LABEL. Portfolio D was relabelled B on the page in v55, but the
   payload key, the variables and the element ids kept saying D for four more
   versions, until the owner had to say "no more portfolio d". When a label changes,
   the key changes with it, and a check forbids the old one.
80. A MUTATION IS DERIVED FROM THE TRUTH, NOT TYPED BESIDE IT. m22 typed a wrong
   what-if answer; a fee correction then made that typed vector the right answer and
   the harness reported MISSED for a check that was working. A mutant is the real
   value moved, so it can never coincide with the real value.
79. A FEE IS DATED BY ITS DOCUMENT. The money market's 0.71% was "verified" against a
   KIIDS that had been superseded; the fund's trust fee had since fallen to 0.50%, and
   the model carried the old figure for years. Every fee names the document it came
   from, and a scrub re-reads the fund's current listing, not the note.
78. A PICK IS CHOSEN WHERE IT IS MEASURED. A and B were fixed weights carried over
   from the 22-fund review's own factor model and then measured on this page's basis,
   where the best-worst-case B gave up 0.22pp a year to A for an objective nobody
   had asked this page to pursue. Since v56 the engine chooses A, B and C itself, by
   one rule over the six funds within the review's limits, each on a NAMED column
   (`portfolio_*.column`): A on the long-run returns, B and C on the macro view. The
   review's agreement is published as a flag (`portfolio_a.is_review_pick`), not
   asserted, and audit G4 re-chooses all three and every six-fund what-if from the
   payload alone.
77. A BUDGET IS NOT MEASURED FROM THE PORTFOLIO IT JUDGES. When the owner replaced
   Portfolio A with the review's highest-return pick, the drawdown budget - "A's
   drawdown less 2.83pp" - would have moved with it, and a riskier A would have
   loosened the budget that judges A. The original 20 / 30 / 25 / 25 baseline stays
   in the engine as the budget's reference only, and the page says so.
76. A TILT IS TAKEN FROM THE FIGURE THE PAGE PRINTS. The volatility tilt was taken
   from the unrounded ramp (-0.454) while the page printed -0.45, so Global
   Technology showed +0.06 where the printed figures give +0.05. The ramp is rounded
   to its published precision before any tilt uses it, and the audit now checks the
   tilt exactly, with no tolerance to hide in.
75. A TILT MAY NOT CITE THE BASE IT TILTS. Asia's ten-year anchor was justified by
   J.P. Morgan's EM equity assumption - which IS the Asia fund's base return - so the
   same number lifted the base and again the regional tilt. When the 2027 edition
   cut EM to 7.1% the double count showed. A regional score argues from what the
   base does not already carry: valuation, energy exposure, policy.
74. A FACT ABOUT THE INPUTS IS NOT AN INVARIANT. "B gives up no more return to the
   baseline than the tie" held for three weeks because the inputs happened to make it
   true; on the 2027 roll the budget began to cost B 0.12pp and the check failed on a
   fact, not a defect. It now states the rule that is actually true - B may trail the
   baseline past the tie only when the baseline breaks the budget - and the page
   words "inside the tie" only when it is.
73. A PORTFOLIO PICKED ELSEWHERE IS MEASURED HERE, NOT RE-CHOSEN. D's weights come
   from a wider review on a different basis. Its two added funds are built by the
   same build_fund(), its risk by the same functions with the six-fund universe passed
   in, and the page quotes BOTH numbers - the review's and this page's - each with its
   basis, so neither can stand in for the other.
72. A TOLERANCE A SENTENCE QUOTES IS A TOLERANCE THE CHECK OWNS. "Past 20%" was
   typed into the page beside a check holding its own 0.20, and the VIX3M bound of
   10% lived only in its check while the page called the gap "a touch" whatever its
   size. Both bounds are engine constants the page reads, and wording about a gap
   is banded against its bound, not only signed: -7.19% is not "a touch".
71. A CALIBRATION IS DATA, AND IT MUST REPRODUCE ITS ANCHORS. k = 1.65 and the
   -20% / -33% medians it is calibrated to sat in the page's HTML for a month; no
   check asked whether k still produced them. They are engine data now, and a check
   recomputes both anchors from k on every run.
70. A FEE THE NOTE ITEMISES IS ITEMISED IN THE DATA. "1.17% trustee + 0.01%
   auditor" lived only in a sentence. Components are fields, the sentence is built
   from them, and the parts must sum to the fee.
69. A CHECK GUARDS A DEFECT, NOT A MARKET STATE. "The December future is above
   spot" was true for weeks and failed on a 21% VIX spike - a fact, not an error.
   Where the page's wording follows the data, the check should test the wording's
   honesty (here: a stale strip is flagged), not demand that the market cooperate.
68. A NUMBER TYPED INTO MARKUP IS A NUMBER NO CHECK CAN SEE. 10.5x, 52% / 28%,
   0.88, 1.55% / 1.50%, "~9% p.a." and "~72% US" sat in the page's HTML; two had no
   source at all. Every figure on the page now comes from the payload.
67. A TRAILING WINDOW SAYS WHERE IT ENDS. The trend windows end at a month-end;
   on 15 Oct the KOSPI was 20.7% below its 2 Oct close and nothing said the windows
   could not see it. The page now flags any move after the window's end.
66. A DELTA IS SIGNED BY ITS VALUE, NEVER BY ITS EXPECTED DIRECTION. The peso
   table hard-coded "+" and the gain colour and printed "+-5,435". The validator
   rejects malformed signs anywhere on the page, with every collapsible open.
65. A CHECK MUST NOT PIN STALE PROSE. "Hormuz is quoted on oil volume" demanded
   Goldman's 28 Aug figure in the note, so the note kept quoting it for seven
   weeks. A check tests the newest dated reading, not the one it was written for.
64. A FEE IS A DATED FACT. ATRAM repriced the Global Technology trust fee on
   14 Sep; the model carried the old "verified" 1.15% for a month. Every feeder fee
   is re-read from the manager's current fund page at each review, and a changed
   fee carries its previous value and effective date.
63. A SNAPSHOT OUTSIDE THE ENGINE NEEDS A CHECK OR IT ROTS. The top-level
   README's result table showed the 2 Sep build for a month before anyone looked.
   It is now compared with the payload by the review audit on every run.
62. A LABEL NAMES ITS OWN BASIS, NOT A NEIGHBOUR'S FIGURE. The Report's
   "provisional" tag printed the 23 Sep market print (5.104%) beside ANY
   provisional 10-year close - right once, then wrong the next time a point was
   provisional, which was 9 Oct. A provisional point now carries the basis it is
   provisional on, and a check refuses a basis that is a number.
61. A REALISED OUTCOME IS MEASURED AGAINST REALISED RISK. The trend channel's
   z-scores divided trailing returns by IMPLIED volatility, which carries the
   3.5-point premium options charge over delivered volatility - shrinking every
   z by ~18%. The model publishes the realised-equivalent level; that is the one a
   realised return is compared with.
60. A TEST MUST NOT PREDATE WHAT IT TESTS. The "2 Oct" VIX futures board was
   validated against the 1 Oct VIX3M - the only reading available - and matched it
   to 0.3%, while missing 6-7 Oct by over 4%: it priced the market of the day
   before its own date. The VIX3M reading must now be dated on or after the strip,
   and the comparison shifts the curve forward in time, not only in level.
59. A RETURN IS SCORED AGAINST WHAT WAS ALREADY EXPECTED, AND ONLY FROM ITS
   OWN PARTS. The trend channel z-scores each window against the sleeve's long-run
   drift and volatility, so a market that merely did what its base return says
   scores neutral. Two "1-year" figures surfaced in its research (Nasdaq-100
   +34.38%, global tech +58.08%) that their own monthly series show cannot be twelve
   months to the window end. A summary's period label is a claim; compound the
   months before using the total.
58. A SETTLE RECOVERED FROM THE NEXT SESSION NEEDS TWO WITNESSES. Brent's 6 Oct
   settle was never reported; it is carried because two 7 Oct quotes both measure
   their moves from it. A check now requires two or more next-session quotes for
   every recovered settle, and the page carries no move for that day. One quote is
   a guess with arithmetic attached.
57. ONE OBJECTIVE, ONE RULE. Two portfolios chosen to the same stated objective
   must be chosen by the same function. Every pick on the page now goes through
   `pick()`, and both harnesses re-apply it to each portfolio's own candidates. A
   rule change can move the headline comparison: under it B gives up 0.03pp of
   forecast return to the baseline, inside the tie, and the page says so in words
   generated from the numbers rather than "better on both axes" typed in markup.
56. A NUMBER IS SHOWN AT THE PRECISION IT IS SET. Geopolitics was scored 1.75 and the
   Report printed "1.8"; the driver cards showed 8.25 as 8.3. A rounded score is a
   different score. Format each value at its own precision, never at the
   template's.
55. POSITION IS NOT IDENTITY. `vix_fut_dec` was "the last contract on the strip".
   That was true for three weeks, then January joined and the page printed
   January's level as December's. Select by the name the prose uses, never by
   where the item happens to sit in a list.
54. A CONTRACT ROLL IS NOT A PRICE MOVE. Brent's front month went November to
   December on 30 Sep, and December was $5.47 cheaper the same day. A move across
   a roll is measured from the NEW contract's prior, which is recorded. A
   comparison across a roll, such as "below the high" or "on the week", is
   retired, or stated like for like, or the contract is named.
53. A BOUND THAT PASSES TODAY CAN FAIL ON THE NEXT ROLL. The Brent y/y base passed
   its one-week bound at six days (two sessions from failing), FedWatch its five-day
   bound at five (one session), the VIX strip its 30-day stop at 25. A check that passes says nothing about tomorrow, so
   every review lists the bounds within one roll of failing, with what must be
   sourced before then.
52. A HIGH IS A DATED RECORD, AND SO IS EVERY REPORTED MOVE. One "session high"
   field was overwritten by the next day's roll, which left "$108.23 on 24 Sep"
   in prose with nothing behind it. Brent's moves lived only in sentences. Both
   are now dated records, and each entry is checked against the series on its own
   date: a high at or above that day's settle, a move reproducing from the prior.
51. A SELECTION RULE IS PART OF THE RESULT. Portfolio C took the lowest drawdown
   within 0.05pp of its best return; Portfolio B took the strict maximum, and five
   portfolios sat inside that band. When a difference smaller than the model's
   rounding decides the answer, publish the band beside the answer. And when two
   answers on one page use different rules, say so and leave the choice to the
   owner. (The owner chose on 2026-10-07: see 57.)
50. A VALUE UPDATE IS NOT A VERIFICATION. The Fed funds row read "raised 25bp on
   16 Sep" while citing the 29 Jul statement and a 5 Sep verification - both before
   the event. The IMF rows said "April" for 2½ months after the July update, and
   July payrolls kept their first print for three weeks after the revision. When a
   figure changes, its source and date change in the same edit, and a sweep lists
   every row by age before each review.
49. A NUMBER THAT TRACES BY COINCIDENCE IS UNTRACED. "Excluding energy 2.2%", "fuel
   oil +52%", "Samsung -3.5%", "Saudi output down ~1.9 mb/d" and a dozen more passed
   the trace check because an unrelated input happened to hold the same value. The
   test is the pairing, not the match: every figure in a note has its own input,
   and a review lists each prose number beside the input it traced to.
48. A DRAFTED CALL IS NOT A PUBLISHED ONE. A quarter-point raise to Geopolitics was
   drafted on the volume data and withdrawn when the weekend's rejection of Iran's
   plan, and Monday's oil rally, landed. Record the draft and why it did not ship; do not quietly overwrite.
47. EDITING A SENTENCE IS NOT EDITING ITS NUMBERS. Confirming the 23 Sep 10-year
   at 5.12 changed the parenthetical beside it and left "5.11% on the 23rd" standing;
   nothing tied the note's run of closes to the series. Every "X.XX% on the Nth" in
   the Monetary and US notes is now checked against the series by date, and the
   Report's typed Global Technology claims are asserted against the payload.
46. ONE MOVE, ONE NUMBER ON THE PAGE. The Volatility lede recomputed the VIX move
   from two rounded closes (-5.23%) beside a note quoting the source (-5.24%). Where
   a reported figure exists the page prints it, at its reported precision; the
   recomputed one is published under its own name for the audit.
45. A CHECK'S TOLERANCE MUST INCLUDE THE ROUNDING OF ITS OWN INPUTS. The VIX
   reported-move check recomputed a percentage from two 2dp closes and held it to
   the move's own precision, so it rejected a correct "-5.24% to 14.85" (15.67 x
   0.9476 = 14.849). Test on the implied level, as the index chains do, and allow
   the carried close's half-cent - a misdated close still misses by dollars.
44. A PLOT'S BUCKETS ARE NOT ITS CLAIM. The frontier was the best portfolio in each
   whole-percent drawdown bucket, so a point just over the budget could win the
   optimum's bucket and draw the "edge" above a portfolio the page says sits on it.
   Build the chart from the property the prose asserts (here, efficiency), and check
   that property rather than the construction.
43. COUNT EACH EFFECT ONCE, AGAINST THE SAME REFERENCE. Every base return here is a
   long-run return, which already assumes long-run volatility; the volatility tilt was
   measured from today's spot, so the rise to the long-run level was counted in the
   base and again in the tilt (+0.96pp to one sleeve, -0.56pp to another). A tilt is
   a deviation, and it must be a deviation from what the base already contains. The
   same test, applied to Asia's re-rating credit, is still open (see CLAIMS).
42. A NUMBER BESIDE ITS OWN RECIPE MUST BE COMPUTED FROM IT. The Nasdaq Equity
   Income gross return was typed as 7.2% for 23 days beside a note whose arithmetic
   gives 6.74%. The traceability fix of 12 Sep made the recipe's numbers into inputs
   so the prose would trace - and never connected them to the calculation. An input
   nothing consumes is decoration. Every gross return is now computed from named
   inputs, a check reproduces it, and the dangerous case (the sleeve that decides the
   allocation) is the one to re-derive first each review, not the market prices.
41. A HARNESS THAT PRINTS WITHOUT A VERDICT IS NOT A CHECK. `validate.js` dumped
   JSON, and five of its fields read `false` for weeks - three because it read
   `document.body.innerText` after visiting every tab (only the last, visible
   panel), two because they looked for "5y"/"5Y" labels the 10-year mandate no
   longer prints. Nothing failed, so nothing was fixed. Every harness states
   PASS/FAIL per requirement and exits non-zero on failure; and requirement 1 is
   validated against the PUBLISHED copy, because the host supplies the viewport.
40. A DATE MUST BELONG TO THE NUMBER IT LABELS. The T-bill look-through was
   labelled with the page's as-of date on the theory that it was "the live curve";
   it was never refreshed after 2 Sep, so the label made a 22-day-old curve look
   current. Date a figure by its own observation (the auction, the fact sheet, the
   close), bound its age against its own cadence, and never borrow a date.
39. "WHAT WOULD CHANGE THIS VIEW" IS A COUNTERFACTUAL THE ENGINE CAN RUN - SO RUN IT.
   The Report said that Brent under $70 and the Fed cutting would send Global
   Technology "back to a full weight". Re-running the optimiser with the rates and
   energy drags at neutral left the allocation exactly where it was; the input that
   actually decides the concentration - the volatility ramp - was listed as a
   footnote. Every trigger on that list is now an engine counterfactual
   (`WHAT_IF_UNIV` since v62), checked to reproduce B and C on the live column and
   re-derived by the audit.
38. A RISK ADJUSTMENT APPLIES TO THE QUANTITY IT WAS REASONED ABOUT. The income
   sleeve's drawdown k was cut 1.65 -> 1.55 because its drawdowns "run shallower than
   the RAW volatility implies" - but k multiplies its own volatility, already 0.681x
   the raw index, and the option premium is already in its return. One cushion,
   counted three times. It was harmless at 30% of the portfolio and set the
   allocation at 75%: an assumption's error grows with the weight riding on it, so
   when a sleeve becomes dominant, re-read every adjustment attached to it.
37. A REGISTER CHECK READS THE HEADLINE, AT THE HEADLINE'S OWN PRECISION. The
   CLAIMS check matched ANY number in a row within 0.011. A Brent row still reading
   "$99.25" passed on 2026-09-23 because the same row listed 103.08 as a disputed
   candidate, and an optimised drawdown k of "1.626" - the 15/45/35/5 allocation's -
   passed against the model's 1.61765 for fifteen days, from the 9 Sep move to
   15/50/30/5. A register figure matches only
   when the model value rounds to it at the register's published precision, and
   where a row bolds its headline, only the headline counts.
36. HISTORY BINDS TO DATED POINTS, NEVER TO ROLLING FIELDS. The page's account of
   the 21 Sep oil dispute ("Tuesday settled Brent at...") was bound to `brent`,
   `brent_prev` and `brent_chg_pct` - the LIVE fields. The next roll would have
   printed Wednesday's +3.86% settle, dated Wednesday, as Tuesday's fall. Any input
   that a narrative quotes after it has stopped being current belongs in a dated
   series (`brent_history`, like `vix_history` and `ust_10y_history`) and is read by
   date. The same goes for a FIXED BASE under a rolling ratio: Brent's "y/y" was
   measured against a base implied on 4 Sep and never moved, 19 days off its
   anniversary by the 23rd. A base carries its date, and a check bounds the drift.
35. A SETTLE CHAINS ONLY TO THE PREVIOUS SETTLE OF THE SAME CONTRACT. On 2026-09-23
   the October WTI contract expired, and every later WTI print was November; the
   first pass compared them with October's final settle, found a $2-5 "miss", and
   withheld a settle that was never in dispute. Front months are set by the exchange
   calendar (NYMEX CL: 3 business days before the 25th of the prior month; ICE Brent:
   last business day of the second month prior), so they are DERIVED (invariant 8)
   and a chain across a roll fails. And a candidate that reproduces its OWN reported
   percentage proves only that its arithmetic was done - on the 23rd two Brent prints
   did. What picks between them is independent evidence: the post-settlement
   direction ("snapped a five-day losing streak").
34. TWO VERIFIERS THAT ROUND DIFFERENTLY WILL EVENTUALLY DISAGREE ABOUT A NUMBER
   THAT IS OTHERWISE CORRECT. The driver-tilt transmission multiplies a typed
   constant by a scale factor derived from a driver score; on 2026-09-23 that
   scale hit exactly 2.5 for the first time, and two funds' tilt products landed
   exactly on a .5-at-the-2dp boundary (0.25*2.5=0.625, -0.05*2.5=-0.125). Python's
   `round()` rounds half-to-even (0.625->0.62); the independent checklist's `r2()`
   rounds half-up (0.625->0.63). Both are "correct" roundings of a correct number,
   and they silently disagreed by 0.01 at the boundary - latent from the moment the
   transmission was added that morning, and invisible until the afternoon's driver
   move happened to produce an exact tie. Pick ONE convention
   (round-half-up is the more defensible one for a financial model) and use it
   EVERYWHERE two things must agree bit-for-bit on a rounded value: the engine, the
   independent audit's re-derivation of the same arithmetic, and any verifier that
   checks it. A tolerance does not fix this - the disagreement is exactly 0.01, not
   noise - the rounding function itself has to match.
33. A REQUIREMENT IS CHECKED ON ITS MECHANISM, NOT ITS WORDING. Checklist item 15
   ("optimised from macro + correlated sentiment + volatility + regional") asked
   whether those words appeared on the page, and passed for three weeks while no
   macro driver reached any fund: the rates and energy tilts were typed constants.
   For every requirement that says "X is built from Y", the check must perturb or
   re-derive Y and show X move. If a check would pass on a page whose code does
   nothing, it is testing the copywriting.
32. WHEN A SERIES MIXES TWO KINDS OF NUMBER, EVERY SYMPTOM LOOKS LIKE A DIFFERENT
   BUG. The 10-year's wrong date, its "disputed" session and its intraday-as-close
   error were one defect: CNBC mid-session prints (3dp) mixed with official closes
   (2dp). State the basis of every series, keep one basis per series, and use the
   precision as a tripwire.
31. A HEURISTIC THAT CANNOT BE CHECKED IS NOT EVIDENCE. The Brent-WTI spread
   "favoured" the wrong Monday settle; the next session's chain found the right
   one. Withholding cost one day of a stale number. Publishing on the heuristic
   would have cost a wrong one. And a check of the form "value is one of the
   candidates" is the runbook-21 weakness again - it passes the wrong candidate.
30. A DATE IN A COMMENT IS NOT A DATE. `ust_10y` was a scalar with `# 18 Sep
   close` beside it; the comment was WRONG for two days and nothing could read it
   to find out. Every market input carries its own date field now, every one is
   bounded against AS_OF, and any series that can have a gap is a SERIES, not a
   scalar. The same applies to a weekday typed beside a date (runbook 20 region).
29. THE CHAIN RULE BELONGS IN CODE, not in a sentence. "A print that will not
   reproduce the next session's published move is not a print" has now caught a
   value dispute (15 Sep VIX), a dating error in that dispute (17 Sep), and a
   dating error nobody had questioned (the 10-year, 21 Sep). Publish the PREVIOUS
   close as an input so the chain is checkable rather than asserted. And a real
   number on the wrong date is the hardest error to see, because every sanity
   check on the NUMBER passes.
28. EVERY PUBLISHED FIGURE IS COMPUTED FROM THE FIGURES PUBLISHED BESIDE IT, not
   from the raw values behind them. This has now been the defect five times. An
   exact algebraic identity does NOT exempt a step: to5() is affine and the
   horizon weights sum to 1, so blending then rescaling equals rescaling then
   blending - until either side is rounded, and to5() rounds to 2dp. That printed
   a US regional blend of 3.15 above four scores averaging 3.14. And agreement
   today is not the same as correctness: the headline drawdowns matched the
   reader's route by 0.006pp of luck. When a bite test cannot fail on live data,
   CONSTRUCT the divergence and prove the check fires on it.
26. The rule reaches the SCREEN, not just the payload. The regional row was right
   in the payload and still did not add up rendered, because the horizons printed
   at 1dp against a 2dp blend. Check the arithmetic against the DOM cells.
27. When two rules each admit what the other rejects, apply BOTH. Feasibility on
   the raw drawdown admits a portfolio that PRINTS as over budget; feasibility on
   the rounded one admits a portfolio genuinely over budget by up to 0.05pp. The
   cap must hold as computed AND as shown. A fix that surfaces a second defect the
   same day usually means the first was hiding it, not causing it.
25. A DUPLICATE ELEMENT ID renders the second one empty and nothing can see it.
   `getElementById` returns the first match, so the payload is right, the setter
   reports success, no JS error is thrown, and every data-level check passes while
   a sentence reads "from one market close, , and the strip has not been re-quoted".
   Two checks now: no duplicate id on the page, and no renderer target left empty.
   LOOK AT THE RENDERED PAGE every pass - this was found by reading a screenshot,
   not by a harness.
24. C1 and C2 only see elements carrying `class="num"`. A live figure written
   straight into a heading is invisible to both - "A 2.7 market" sat above a gauge
   reading 2.39 in the first heading on the page, and C1 would not have flagged it
   even if it had scanned, because 2.7 traces: it is also the CPI food print.
   Check G now requires a heading to carry no number or to read one from an id.
18. Refactoring a block of inputs can delete inputs. The "every published input is
   cited" check finds orphans, not removals. After any structural edit, diff the
   input keys before and after.
16. Derive every tolerance from the publication precision of the figures it
   compares, and re-derive it when that precision changes. A hand-picked constant
   has now been the defect twice, and a 0.006 left behind by a 3dp-to-5dp change
   was 1200x too loose. Never copy a tolerance into the verifier - re-derive it
   there, or both harnesses fail the same way on the same day.
15. Validate that data reaches the SCREEN, not just that it is correct in the
   payload. The catalyst block was deleted from the markup and went unnoticed for
   three days because every check validated the payload and the renderer's own
   `if (!host) return` guard swallowed the missing mount point. Defensive guards
   hide missing mount points; count rendered rows against payload rows.
14a. A tolerance derived from the same quantity it is checking cannot detect a
   defect in that quantity. Prefer "does the reader land on the printed number" to
   any propagated-error bound. And never let a check recompute a value the payload
   already publishes — that compares the engine to itself.
14. An unsourced constant that happens to be right is still unsourced. `vol_beta`
   carried 0.68 for months; J.P. Morgan publishes 13.9/20.4 = 0.681. Derive it from
   the published pair, and make the verifier read the same published figures rather
   than keeping its own copy of the constant.

## Authoritative source set

Central banks and statistical agencies: federalreserve.gov, bls.gov,
ecb.europa.eu, bsp.gov.ph, treasury.gov.ph, imf.org, eia.gov, cboe.com.
Fund managers' own documents: ATRAM (atram.com.ph), J.P. Morgan Asset
Management (am.jpmorgan.com), Fidelity International, and the TOAP UITF
portal (uitf.com.ph).

> Note: several of these domains are blocked by the network egress proxy in
> this environment. When `WebFetch` returns `EGRESS_BLOCKED`, fall back to
> `WebSearch`, and record in `CLAIMS.md` that the figure was verified via
> search result rather than a direct fetch of the primary document.
>
> Both channels can be down at once — on 2026-09-10 `WebSearch` was unavailable
> for every query and no research was possible at all. When that happens: do not
> refresh a single input. Leave every value at its prior figure, leave `AS_OF`
> where it is, say plainly in the report that the pass was validation-only, and
> do the math/code half of the review, which needs no network. A model whose
> inputs are honestly a week old is worth more than one carrying numbers that
> were guessed to look current.

## Running the engine

```
python3 model/engine.py                      # audit report + checks (exit 0 = pass)
python3 model/engine.py --json > model/data.json   # regenerate the payload
```

`--json` writes to **stdout**; it does not update `model/data.json` on its own.
That matters more than it looks: on 2026-09-10 the independent verifier — which
reads only `model/data.json` — passed 184 checks against a payload one engine-run
behind, because the redirect had been skipped. Both commands above, then re-embed
into `dashboard.html`'s `<script id="D">` block, in that order, every time. The
verifier now refuses to run unless `model/data.json` is byte-identical to the
payload the page carries, so this cannot pass silently again.

The engine has no third-party dependencies.

