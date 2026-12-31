# Changelog

Newest first. Every error found gets recorded before it gets fixed.

## 2026-12-31 — v158: full review - New York, Tokyo, Seoul and oil to 30 Dec; no score or portfolio moves; the tabs 13% shorter; 105 dead inputs retired; seven errors, four of them published

The owner's instruction (the same words as v152 and v154-v157): "Do debugging. Do code review. Do sanity check. Do deep hunt
and search for any errors to record and rectify it. Do update and validate everything. Do house clean up. Do make the
pages/tabs concise." Cut-off: 31 Dec, 01:40 UTC, before New York's last session of 2026. **Closed since v157 (30 Dec):** one
session, 30 Dec, in New York, Tokyo, Seoul and oil; Manila and the peso ended their year on 29 Dec. Periodic items: the T-bill
clock; the week's fund check was done in v157, and the month-end band review waits for 31 Dec's close. Primary sites refuse
connections here; each was read through search.

**Rolled (two sources each, each chaining from the prior close):**
- New York on 30 Dec: the S&P 7,331.44 (-0.84%), a third straight fall and 6.2% under its record; the Nasdaq 24,729.82 (-0.83%); the
  Dow 49,962.51 (-0.98%) (the AP; CEO Economy; StockMarketWatch). The VIX 16.82 (+8.17%) (AD HOC News; StockMarketWatch;
  Swingfolio).
- Year-ends: Tokyo 61,060.46 (+0.50%), +21.3% on the year (Nation Thailand, on Jiji; BigGo Finance); Seoul 5,177.80 (-1.16%), +22.9%
  (Seoul Economic Daily; Korea JoongAng Daily; NoCut News).
- February Brent $87.03 (-2.62%) on its last trade, March $84.32; February WTI $76.36 (-3.26%), as US crude stocks rose (Nation
  Thailand; BBN Times; Edge Consultancy). Brent is 40.5% over a year earlier.
- Treasuries on the par curve to 29 Dec: the 10-year 5.07, the 2-year 4.85, unchanged, the 30-year 5.46 (Forbes; Trend & Ticker).
  30 Dec is in one source and not carried.
- **The Fed's December minutes**: every official behind the hike, almost all seeing more to come, a couple open to a half-point, most
  judging that progress on inflation had stalled (CNBC; Bloomberg; stockanalysis.com). FedWatch's January hike 85% in two reads (CNBC;
  PANews).
- The Chicago PMI 53.9 from 57.4; Korea's December CPI 2.9% from 2.7%. China's December PMI is in one source and not carried.
- The Gulf: the Houthis claimed strikes on Saudi energy storage and a pumping station and warned ships out of seven Red Sea ports;
  UKMTO reported three ships hit on 30 Dec; Trump met his security team with no decision reported. Kpler's week to 27 Dec, 11.7 mb/d
  and 69% of pre-war; PortWatch 3 transits on 27 Dec.

**Scores. All seven held**; the gauge 2.33, the budget reading 2.93, a hold at 25%. Volatility's triggers read against 16.82: under 19.5
and over 14.21. Geopolitics stays at 1.11: a warning is not a shut terminal, and no escorted ship's hit is confirmed; whether the run of
attacks is the clash the trigger means is still the owner's call.

**Portfolios.** Unchanged: A 7.35% / -24.9%, B 7.26% / -25.0%, C 6.53% / -19.8%. The VIX curve is still 22 Dec's; no later board is in
two sources. The held-out re-run matched all 20 recorded figures and is re-dated 31 Dec.

**Errors found, each recorded before it was fixed:**
1. **Published: the Report's what-ifs read "B holds ... for 7.33% (unchanged)"**, as if the return had not moved, when only the weights
   had not. They now read "B keeps its weights, at 7.33%".
2. **Published: Global Technology's macro tilt called "one of the deepest"**, a word for a drawdown on a figure of -0.02pp. Now "one of the
   lowest".
3. **Published: v157's changelog said every input was read; 70 of 655 were not.** The cleanup check had two holes: it took an
   assignment (`MACRO["k"] = ...`) for a read (15 of them), and it excused whole families by pattern (55), every month and session back to August, where
   the readers want only the newest. Both closed; it fails on v157's files and found one more (`kospi_3nov_chg_pct`) on this review's.
4. **Published: a Sources title carried an internal key** ("(vix_10nov_reports)"). Removed with the key.
5. In this review's cleanup: three inputs were retired that code reads by a built name (the S&P's 5 Nov move, November's PPI and ADP).
   The VIX shock-day check and the release clock failed at once and they went back.
6. In the roll, before it printed: two equal 2-year closes would have read "from 4.85% on 28 Dec"; the note says "unchanged from".
7. A plan to archive superseded source links, dropped: its rule also took out a source still supporting the S&P's 2027 earnings growth.

**House cleanup:** 105 inputs retired and 10 added (655 to 560): August to October's releases, November's weekly moves and their
base closes, spent daily moves, a superseded 10-year peak, and two engine checks that could no longer fire (the 20 Nov and 4 Dec day
keys). `m_day20` now makes its key on the payload's own latest day, so it cannot go stale. Sources +30 (1,632).

**Concision: 5,596 words visible (6,435), 13% fewer.** The nine funds with no current holdings list fold under one line; the full
correlation matrix folds; payout rows that repeated the payout card left the headline table; the limits and band sentences are said
once. Notes in words: monetary 386, inflation 404, growth 401 (409), earnings 338, valuation 239, volatility 274, geopolitics 394 (406);
the US 379, Europe 342, Asia 382, the Philippines 409.

**The T-bill clock FAILS, by the rule as written:** the 14 Dec yields are 17 days old against 14, and no auction is held before 4 Jan;
the owner's call is open.

**Checks:** engine 271/272, the T-bill clock the one failure (three checks retired: two spent, one on the superseded peak); audit
332/333, the same failure; page 31/31; the held-out re-run matched; mutants 115/115 caught.

**Rechecked:** the rendered page's text compared line by line with v157's, and every changed line read; phone and desktop views;
Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:** the T-bill clock (failing, to 4 Jan); FedWatch's reads, five days to 4 Jan; Michigan's 21-day clock, 8 Jan;
PortWatch's 14 days to 10 Jan; B's drawdown, -25.0%, against the 25.00% budget; the trend sleeves' 105 days, 13 Jan (technology's 19
Jan); the VIX strip, 20 Jan; Nasdaq Equity Income's holdings, 29 Jan.

**Due before the next review:** 31 Dec, New York's last session, US claims and the month-end band review; 1 Jan, the chip law; 4 Jan, the
T-bill auction, the 2027 budget and the week's fund check (4-10 Jan), with ATRAM's 6 Dec notice; 5 Jan, Philippine inflation; 8 Jan,
the jobs report and FactSet; 13 Jan, US CPI (the inflation step); 22 Jan, the BoJ; 27 Jan, the Fed; 29 Jan, March Brent's last trade;
4 Feb, the ECB; February, BSP. The owner's answers on geopolitics, the T-bill clock and the ATRAM notice.

## 2026-12-30 — v157: full review - every market to 29 Dec; inflation and volatility raised on their stated steps; the VIX curve re-quoted, so A and B are one mix again; C's stock cap at 67%; nine errors, six of them published

The owner's instruction (the same words as v152 and v154-v156): "Do debugging. Do code review. Do sanity check. Do deep hunt
and search for any errors to record and rectify it. Do update and validate everything. Do house clean up. Do make the
pages/tabs concise." Cut-off: 30 Dec, 02:04 UTC; Asia's 30 Dec sessions were still open and Manila is shut on 30-31 Dec. **Closed
since v156 (22 Dec):** 22, 23, 24 and 28-29 Dec. Periodic items: C's stock cap (the owner's birthday), the week's full fund check
(28 Dec-3 Jan), the T-bill clock. Primary sites refuse connections here; each was read through search.

**Rolled (two sources each, each chaining from the prior close):**
- New York: the S&P 7,318.07 (22 Dec), 7,378.44, 7,430.93, 7,418.97 and **7,393.40 on 29 Dec** (-0.34%), 5.4% under its record; the
  Nasdaq 24,936.33; the Dow 50,455.94 (the AP; Swingfolio; StockMarketWatch; CEO Economy; Portfolio Terminal; Investrade).
- The VIX 17.35, **15.68 on 23 Dec**, 14.82, 15.43 and 15.55 (AD HOC News; Investing.com; StockMarketWatch; Swingfolio).
- **The VIX futures curve, overtaken since 18 Dec, RE-QUOTED: Cboe's 22 Dec settlement, January at 19.46 under a 17.35 spot**
  (InsiderFinance; thetrading.tools), from 23.75 under 25.40 on 15 Dec; VIX3M 20.13 that close (FRED), 5.79% over the curve's own
  three months, inside the 10% bound. Newer boards are in one source each and not carried: 23 Dec (19.01, 19.95) and 28 Dec
  (17.86, 18.87, Cboe's own page).
- Tokyo 60,755.81 (+1.35%); Seoul 5,238.44 (+1.93%), after -2.05% on 28 Dec on the US chip curbs (AD HOC News; HK MoneyClub;
  Seoul Economic Daily). Manila's year-end: the PSEi 5,725.05, a fourth straight rise and the lowest year-end since 2011; **the peso's
  record-low close is now 28 Dec's 64.30**, the year ending at 64.28 after 64.485 in the session (the Tribune; the Manila Bulletin;
  the Manila Times; BusinessWorld; astig.ph).
- February Brent $93.90, $90.65, $90.80, $90.15 and **$89.37 on 29 Dec** (Nation Thailand; Edge Consultancy), 44.3% over a year
  earlier, the base re-anchored to 29 Dec 2025's $61.94 (PFL; Yahoo Finance); February WTI $78.93.
- Treasuries on the par curve to 28 Dec: the 10-year 5.04, the 2-year 4.85, the 30-year 5.44 (the Treasury; FRED; Forbes). 21 Dec's
  provisional 5.02 is confirmed (FRED). 29 Dec is not carried: no par row was readable. FedWatch's January hike 85% (28 Dec, two
  reads).
- **November's core PCE +0.2% on the month (0.3% expected)**, 3.4% on the year; third-quarter GDP's final estimate 4.3%; claims 181k
  and a 184.5k average; consumer confidence 92.2 from 102.4; Tokyo's December core CPI 3.1%; S&P Global cut Nvidia's rating to AA-
  on weak controls; the US ban on Blackwell-class chips to China, law from 1 Jan.
- The Gulf: 13 vessels hit on 14-20 Dec, a weekly record (BBC Verify), two more tankers on 28 Dec (GMA, on Reuters); a Houthi strike on
  a Jeddah power plant; the IRGC's claim of three tankers under US air cover hitting mines is unconfirmed. Kpler's month to 21 Dec,
  11.7 mb/d and 68% of pre-war, now stands beside the week to 16 Dec (58%), which was a low; the Report quotes the month.
  PortWatch: 3 transits on 20 Dec.
- Calendar: PCE retired; the Fed's minutes (30 Dec) and **Philippine December inflation (5 Jan)** added.

**Scores. Inflation RAISED 1.56 → 1.67**, the step the 12 Dec review set (November's core PCE at 0.2% or less). **Volatility RAISED
1.44 → 1.67**, the step the 19 Dec review set (a close under 4 Nov's 16.61: 15.68 on 23 Dec). Next steps are in each note: December's
core CPI (13 Jan) at 0.2% or less raises inflation to 1.78, at 0.3% or more cuts it to 1.56; one VIX close over 19.5 cuts volatility to
1.44, one under 22 Sep's 14.21 raises it to 1.89. The other five held: earnings at 3.67, a rating being an opinion of Nvidia's
controls and not a restatement; geopolitics at 1.11, neither trigger met as written and the owner's decision still open. The gauge
2.33 (2.29); the budget reading 2.93, a hold at 25%. Readings: inflation's six months 1.67 (1.56), volatility's 1.78 (1.44) and its
year 1.89 (1.67), back where it stood before 20 Nov, because the futures no longer price a spike; no forecast or budget moves on them.

**Portfolios.** Only the re-quoted curve moved A and B: the ten-year level is 19.48% (19.88%), so every fund's volatility and drawdown
fall. A and B are one mix, 50% Nasdaq Equity Income, 25% Global Infra Equity, 15% Asian Multi-Asset Income and 10% Global Health
Care: A 7.35% / -24.9% (7.30%), B 7.26% / -25.0% (7.19%). **C at the 67% cap: 65% Nasdaq Equity Income and 35% Peso Money Market,
6.53% / -19.8%** (6.61% / -20.8%), payout 7.41% (7.71%). Sensitivity: on Cboe's 28 Dec board A and C are unchanged and B moves 5
points from Global Infra Equity to Global Health Care. The held-out re-run changed nine figures: US Equity Opportunity at 1.20%
would take 15% of A (10%) and 10% of B, at 1.50% 5% of A (none); the rest are in the register.

**The week's full fund check (28 Dec-3 Jan).** Done: the managers' and their owners' notices (no change of control found), the feeders'
1-year returns to 22 Dec (uitf.com.ph), the 30 Nov holdings lists re-sought (still one source each). Nasdaq Equity Income's unit
price is 0.51% over its launch price (4.72% under on 16 Dec), payouts not counted. **Open: ATRAM's documents page lists a 6 Dec notice,
"Amendments to the Plan Rules of Selected ATRAM UITFs", whose text no search returns; which funds it touches is not known.** Not
done, as last week: ATRAM's own pages, the feeders' share classes, a second source for any newer top 10 - the full check stays 16 Nov.

**Errors found, each recorded before it was fixed:**
1. **Published in v154-v156 (the runbook and changelogs): February Brent's last trade given as 31 Dec.** `brent_last_trade` had no
   year-end clause; ICE ends trading a business day earlier when the last one is the eve of New Year's Day, so it is 30 Dec. Fixed,
   with an engine check, the rule written again in the audit, and mutant `m_bfront`.
2. **v156 said ATRAM had no December notice.** Its documents page lists one of 6 Dec (above).
3. **The register's FedWatch row read "Not carried" from v154 through v156** while the page carried 83%.
4. **The register's VIX quote-date row read 19 Nov from v154 through v156** while the strip was quoted at 15 Dec.
5. **The register's Portfolio A row led with v139's mix from v154 through v156.** Two audit checks now hold these rows to the payload;
   both fail on v156's register.
6. **The calendar lacked the Philippines' December inflation** (5 Jan), though the rule asks for the last print before BSP's next
   meeting.
7. In this review's roll, before it printed: the peso's `rstrip("0")` would have written 64.30 as 64.3. One helper now prints every
   peso price at its own precision, never under two decimals.
8. The cap's next step printed as "66% from 30 Dec" on 30 Dec itself; it now carries its year. The Report's curve line rounded 19.45% to
   19.4%; it prints two decimals.
9. **The mutation run would have passed on nothing**: with the T-bill check failing on the clean page, every mutant would have read as
   caught by that line. The clean page's failures are now read first and never counted.

**The T-bill clock FAILS, by the rule as written:** the 14 Dec yields are 16 days old against 14. The Bureau of the Treasury's calendar
has no auction before 4 Jan, so they are the newest there are; the owner has been asked since v154 whether the year-end break counts
as a holiday, and has not answered, so the rule is unchanged. The notes name the next auction's date.

**House cleanup and concision:** 45 inputs retired (ten dispute records past two weeks, with the source titles that named them;
October's PCE, the 12 Dec claims, two spent superlatives, seven inputs only trimmed sentences read) and 33 added (667 to 655, every one
read). Dead branches for 15 and 18 Dec's oil taken out. The owner's birth date, quoted in
three documents, now stands in the engine alone. Sources +56 (1,602). Notes in words: monetary 371, inflation 377 (396), growth
409, earnings 338 (359), valuation 239, volatility 263 (303), geopolitics 406; the US 379, Europe 342, Asia 376, the Philippines 409.
Macro tab 1,478 visible (1,485); all tabs 6,435 visible (6,438) of 48,275, the rise in the folded text being the Sources list.

**Checks:** engine 274/275, the T-bill clock the one failure (one new: ICE's year-end rule); audit 332/333, the same failure (three
new); page 31/31; the held-out re-run recorded and re-dated 30 Dec; mutants 115/115 (one new, `m_bfront`), run on
the committed files against v156's baseline, the T-bill line not counted.

**Rechecked:** the rendered page's text compared line by line with v156's, and every changed line read; phone and desktop views in light
and dark; Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:** the T-bill clock (failing, to 4 Jan); FedWatch's reads, five days to 2 Jan; PortWatch's 14 days to 3 Jan; B's
drawdown, -25.0%, against the 25.00% budget; Michigan's 21-day clock, 8 Jan; the trend sleeves' 105 days, 13 Jan (technology's 19
Jan); the VIX strip, 20 Jan, the day January settles; Nasdaq Equity Income's holdings, 29 Jan.

**Due before the next review:** 30 Dec, February Brent's last trade and the Fed's minutes; 31 Dec, New York's last session and the
month-end band review; 1 Jan, the chip law; 4 Jan, the T-bill auction and the 2027 budget; 5 Jan, Philippine inflation; the next weekly
fund check (4-10 Jan), with ATRAM's 6 Dec notice; 8 Jan, the jobs report and FactSet; 13 Jan, US CPI (the inflation step); 22 Jan, the
BoJ; 27 Jan, the Fed; 29 Jan, March Brent's last trade; 4 Feb, the ECB; February, BSP. The owner's answers on geopolitics and on the
T-bill clock.

## 2026-12-22 — v156: full review - every market to 21 Dec; the peso's record-low close; Kpler's Hormuz flow down to 58% of pre-war; every score held; ten errors, six of them published

The owner's instruction (the same words as v152, v154 and v155): "Do debugging. Do code review. Do sanity check. Do deep
hunt and search for any errors to record and rectify it. Do update and validate everything. Do house clean up. Do make the
pages/tabs concise." Cut-off: 22 Dec, 02:26 UTC; Tokyo's, Seoul's and Manila's 22 Dec sessions were still open. **Closed
since v155 (19 Dec, 20:06 UTC):** every market's 21 Dec session. Periodic items: the week's full fund check (21-27 Dec,
below) and January WTI's last trade (21 Dec). Primary sites refuse connections here; each was read through search.

**Rolled (two sources each, each chaining from the prior close):**
- New York: the S&P +0.66% to 7,349.16, its fourth straight rise, the longest run since October; the Nasdaq +0.52% to
  25,017.28; the Dow +0.45% to 49,799.83 (CEO Economy; Swingfolio; StockMarketWatch; the AP, via WPTF; CNBC). The S&P is
  6.0% under its record.
- The VIX 17.00 (-2.24%), its lowest close since 4 Nov (AD HOC News; StockMarketWatch; Yahoo Finance's quote).
- Seoul: the KOSPI +2.72% to 5,290.34, its highest since 10 Dec, as Korea's 1-20 December exports set a record, +83.5% on the
  year, chips +237.3% to $39.28bn (Seoul Economic Daily; PIQ Markets; Korea JoongAng Daily; Xinhua). Tokyo: the Nikkei
  +1.58% to 61,438.76, its highest since 3 Dec (AD HOC News; Business Recorder, on Reuters).
- Manila: **the peso 64.237, 5.2 centavos weaker, A RECORD-LOW CLOSE** past 7 Dec's 64.195, on bets the Fed will hike again
  (BusinessWorld; the Tribune); the PSEi -1.24% to 5,527.63 in thin holiday trade (the Tribune; the Manila Bulletin; the
  Inquirer; BusinessWorld).
- February Brent $90.61 (+$0.59) (Reuters, via MarineLink; Rigzone, on Bloomberg; Global Oil Shock), 51.5% over a year
  earlier on a base three days short of the anniversary, inside its bound. **January WTI expired at $81.94** (+$0.69)
  (Reuters, via MarineLink; The Circuitry); February settled at $81.67 (Bloomberg) or $81.64 (Reuters).
- Treasuries: the 10-year 5.02 (+4bp), the 2-year 4.86 (+5bp), the 30-year 5.41 (+4bp), each off 18 Dec's par row (CEO
  Economy; Helious; Trading Economics; the Daily Letter). The par row itself was not readable by the cut-off; Trading
  Economics' 2-year, 4.87, is recorded (`ust_2y_disputed_21dec`).
- **FedWatch CARRIED for the first time for January: 83%** (FXStreet, 21 Dec; 24/7 Wall St., 20 Dec), alike. The notes and the
  page now print one figure when the reads agree and a range when they do not.
- **Kpler's Hormuz volume, 14 mb/d in the week to 18 Oct since v90, REFRESHED: 9.9 mb/d on 10-16 Dec, 58% of pre-war**, from
  82% (Iran International; Free Malaysia Today, on the AFP; Oil & Gas Middle East), on the same 17.1 mb/d base; the Gulf's
  exports by every route stayed near their pre-war 23 mb/d in early December (Kpler, via Rigzone).
- The Gulf: UKMTO reported a bulk carrier and a tanker hit in the Strait and a tanker off Sohar on 20-21 Dec (Gulf News; SRN
  News, on Reuters; Middle East Eye); Rubio said the US is not close to a deal, Iran that it has no negotiations with
  Washington (CNBC; Press TV). No export terminal reported shut; no escorted ship's hit confirmed.
- Not carried: a VIX futures board (VIXChart alone, 19.60 and 20.41 at 18 Dec); the Philippine record count (the Tribune 35th,
  BusinessWorld 40th); Seoul's 21 Dec foreign flows (disputed); the Chicago Fed index (one source); the trend sleeves'
  newer returns (Fidelity alone has 30 Nov's).
- Calendar: nothing retired; the 23 Dec PCE entry now names the third estimate of third-quarter GDP out with it.

**Scores: every one HELD.** Volatility 1.44: 17.00 is the first close since the 18 Dec step, under 19.5 and over 16.61, neither
trigger. Geopolitics 1.11: the volume through the Strait fell by a third from October's, but neither trigger is met as written
and the owner's decision is still open. **The headline gauge 2.29; the budget reading 2.93, a hold at 25%.** A 7.30% / -24.9%, B
7.19% / -24.8%, C 6.61% / -20.8%, weights and payouts unchanged. The six-month and year-1 readings re-dated 22 Dec, none moved.

**The week's full fund check (21-27 Dec).** Done: ATRAM's notices (none for December), each target manager's and its owner's (no
change of control found); the feeders' 1-year returns rolled from 9 to 16 Dec (uitf.com.ph); **Global Dividend's 1-year test,
run for the first time**: the target +15.1% in dollars to 30 Nov (Fidelity's factsheet; its price, $42.93, on Cbonds' $37.29 of
28 Nov 2025), 24.84% in pesos, the feeder 21.01% to 27 Nov (DragonFi), a gap of 3.83 points - the 1.50% trust fee plus the
payouts, which leave the unit price; 30 Nov holdings lists found for Global Technology and Global Allocation, in one source
each, so their weights stay hidden. Asia Equity's payout frequency is now disputed: ATRAM's notices of 22 Oct and 20 Nov
(Etiqa) are a month apart against First Metro's "quarterly"; no portfolio holds it. Nasdaq Equity Income's unit price was 4.72%
under its launch price on 16 Dec, payouts not counted. The held-out eleven: no blocker cleared. Not done, as last week: ATRAM's
own pages, the feeders' share classes, a second source for any newer top 10 - so the full check stays dated 16 Nov.

**Errors found, each recorded before it was fixed:**
1. **Published in v155: the six-month volatility reading ended "stays well below neutral - 1.44, as now the year's 1.67"** - v155
   made one branch "as now" and left "the year's 1.67" shared by both (the trap of v150, a shared word across branches).
2. **Three funds' slides contradicted themselves on their holdings since v153**: Global Infra Equity's look-through said "the newest
   list found is a year old" beside a target check naming HSBC's 30 Sep top 10; Asia Equity's an aggregator's 30 April list
   beside J.P. Morgan's 30 Sep; Global Equity Opportunity's "no holdings table was reachable" beside one of 31 Aug. Each list is
   now typed once (`LT_NEWEST`), its reason worked out from its date; an engine check and an audit check hold it (mutants
   `m_ltwhy`, `m_lttwo`).
3. **The money market's build-up said BSP stood at 5.75% "after a fourth consecutive hike (a half-point on 22 Oct)"** after its
   fifth, on 17 Dec (v154, v155), and called the assumption's lean "a known upward bias" when the hikes put it low. The count is
   read from the input; a new audit check covers every count of BSP's hikes (mutant `m_bsphike`).
4. **Global Health Care's slide typed "largest holdings Eli Lilly and AbbVie (Aug 2026)"**, a list retired from the look-through
   on 31 Oct. Removed.
5. **The look-through's label said "not published"** for funds whose lists are published but in one source or too old; now "not
   shown".
6. In this review's roll, before it printed: **the record the peso passed was formatted to two decimals**, which suited 64.17 and
   would have printed 64.195 as 64.19 or 64.20.
7. The page's setup line and the note's check assumed the FedWatch reads always differ: equal reads would have printed
   "83-83%".
8. "The Strait is shut", carried since v154, stood beside oil passing it at more than half its pre-war volume. The note now says
   only that neither talks nor a reopening has come.
9. In this review's draft, the Report's setup line called 21 Dec's 10-year an "official close", though the Treasury's par row was
   not readable: the day is now flagged provisional, which the page prints beside it.
10. In this review's draft, **the new check on BSP's hikes read nothing in the text it was written for**: its pattern ended a
   sentence at the decimal point of "5.75%", so it passed on every input. The first full mutation run missed `m_bsphike`
   (113/114) and showed it; the check now reads past decimals and fails if it finds fewer than three counts.

**Code review and house cleanup:** the held-out script's eight independent runs now run side by side in four processes (3 minutes 5
seconds, from 4 minutes 23), its figures equal to the sequential run's, line for line. The mutation run takes names
(`mutate.py m_bsphike`) to re-test a check while it is written, and prints each result as it lands. 17 inputs retired (three dispute records past
two weeks, `vix_disputed_4dec`, `vix_disputed_7dec` and `kospi_disputed_4dec`, with five source titles that named them; 11 and 18
Dec's closes and weeks; 7 Dec's returns from ATRAM's page and DragonFi's; the Fujairah count) and 18 added (666 to 667, every one
read). The weekly-check sentence on each of eleven slides is 27 words, from 46; the holdings no longer appear twice on a slide.
Version numbers taken out of two notes and a summary ("where v145 cut it" is "cut from 2.44 on 4 Dec"). The technology sleeve's
3-year return (6 Oct) passed 75 days and is flagged stale. Sources +38 (1,546 listed); four re-cited URLs take their newest use in
their titles. Notes in words: monetary 371, inflation 396, growth 409, earnings 359, valuation 239, volatility 303, geopolitics 408;
the US 368, Europe 342, Asia 349, the Philippines 392. Macro tab 1,485 visible of 7,031; Funds 1,345 of 1,667;
all tabs 6,438 visible of 47,405 (v155: 6,417 of 46,720; the rise is the Sources list).

**Checks:** engine 274/274 (one new: each hidden holdings list typed once); audit 330/330 (three new: Global Dividend's 1-year test,
a hidden list's reason from its date, every count of BSP's hikes); page 31/31; the held-out re-run 20/20 (re-dated 22 Dec); mutants
114/114 (four new: `m_gldvgap`, `m_ltwhy`, `m_lttwo`, `m_bsphike`).

**Rechecked:** the rendered page's text compared line by line with v155's, and every changed line read, plus the fund slides, the
setup line, the what-ifs and the calendar in full; Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and
footer.

**Near limits:**
- Brent's year-ago base (18 Dec 2025) is at its three-day bound: the next settle carried needs a nearer base (22 Dec 2025's).
- The 10-year is provisional: confirm 21 Dec's par row and clear the flag, or the next roll fails on it.
- The VIX futures strip is OVERTAKEN (33.1% under its spot); its 30-day limit is 14 Jan.
- FedWatch's January reads, 21 Dec: five days run to 26 Dec.
- The T-bill clock: the 14 Dec auction reaches 14 days on 28 Dec, the next auction in January (the owner's call, asked in v154).
- A on the macro view: -25.003%, just past the budget before rounding.
- C: 67.5% in stocks against a 68% cap that steps to 67% on 30 Dec (65% Nasdaq Equity Income and 35% Peso Money Market then, 6.53%
  / -20.3%).

**Due before the next review:** 22 Dec, US consumer confidence; 22 Dec's roll of WTI to February; 23 Dec, US PCE (core at 0.2% or
less raises inflation to 1.67) and third-quarter GDP's third estimate; 27 Dec, PortWatch's 14 days; 28 Dec, the T-bill clock; the
next weekly fund check (28 Dec to 3 Jan); 30 Dec, C's cap to 67%; 31 Dec, the month-end band review and February Brent's last
trade; 8 Jan, the December jobs report, FactSet's next edition and the end of Michigan's 21-day edition clock; 13 Jan, CPI and the
trend sleeves' 105-day bound (technology's 19 Jan); 14 Jan, the strip's 30 days; 22 Jan, the BoJ; 27 Jan, the Fed; 29 Jan, the
Nasdaq Equity Income holdings' 60 days; 4 Feb, the ECB; February, BSP. The owner's answers on geopolitics and on the T-bill clock.

## 2026-12-19 — v155: full review - every market to 18 Dec; the VIX under its long run raises volatility to 1.44; the BoJ hikes to 1.50%; seven errors, two from v154 and before

The owner's instruction (the same words as v152 and v154): "Do debugging. Do code review. Do sanity check. Do deep hunt
and search for any errors to record and rectify it. Do update and validate everything. Do house clean up. Do make the
pages/tabs concise." Cut-off: 19 Dec, 20:06 UTC, a Saturday, every market shut. **Closed since v154 (18 Dec, 02:47
UTC):** Seoul, Tokyo, Manila and the peso on 18 Dec; New York and the VIX on 18 Dec, a record quadruple-witching expiry;
the Brent and WTI settles of 18 Dec; the Treasury par curve of 17 and 18 Dec; **the BoJ's 18 Dec decision; Michigan's
December final**; and, missed by v154, November's US housing starts (17 Dec, error 1). Periodic items: none - the week's
fund check was v154's (this review re-searched ATRAM's notices on 19 Dec: none); January WTI's last trade is Monday 21
Dec. Primary sites refuse connections here; each was read through search.

**Rolled (two sources each, each chaining from the prior close):**
- New York, 18 Dec: **the S&P +1.46% to 7,301.33**, its third straight rise, every sector up again, 3.3% higher on the week;
  the Nasdaq +1.92% to 24,888.18; the Dow +1.23% to 49,574.63 (CEO Economy; News Daily About Equities; Swingfolio;
  TheStreet; Yahoo Finance). The S&P is 6.6% under its record.
- **The VIX 17.39 (-14.67%)**, under its 19.5 long run for the first time since 3 Dec and the lowest close since 4 Nov (News
  Daily About Equities; Swingfolio; Yahoo Finance's quote); Hyperdash's 17.21 recorded (`vix_disputed_18dec`).
- Tokyo: the Nikkei +1.20% to 60,482.35, 5.1% higher on the week (AD HOC News; Edge Consultancy; HK MoneyClub). Seoul: the
  KOSPI -0.06% to 5,150.48 after touching 5,236.44, foreigners net sellers of 296.6bn won as Micron's forecast cooled the
  chipmakers (Seoul Economic Daily; SBS; Korea JoongAng Daily; News1); Tokenpost's 5,150.36 recorded.
- Manila: the PSEi +0.67% to 5,597.12 on foreign buying around FTSE's rebalancing (the Tribune; Malaya Business Insight; the
  Inquirer); the peso 64.185, 1.5 centavos weaker, its second-weakest close (GMA; Malaya Business Insight; the Tribune); 7
  Dec's 64.195 is still the record close.
- February Brent $90.02 (+$0.36), 6.2% higher on the week, its biggest weekly gain in two months; January WTI $81.25
  (-$0.26) (Energy News Beat; The Circuitry). **Brent's year-ago base RE-ANCHORED** to 18 Dec 2025's $59.82, the exact
  anniversary (Reuters, via Yahoo Finance; Xinhua, via The Star): Brent is +50.5% y/y; v154's +43.5% was on a base ten days
  early ($62.49, 8 Dec 2025) - the gap the clock flags, now closed.
- Treasuries on the par curve: the 10-year 4.99 (17 Dec, +9bp) and 4.98 (18 Dec), 10bp higher on the week; the 2-year 4.81
  on both days; the 30-year 5.37 (18 Dec) (FRED's DGS10 and T10Y2Y; Goodman Macro; StockMarketWatch; BondStats; Flash
  Finance; Rateworkbench). All three tenors roll to 18 Dec together.
- **The BoJ: +25bp to 1.50%, 7-2** (Asada and Sato for a hold), effective 21 Dec, the year's third hike and the highest since
  1995, no date for the next (stockanalysis.com; UPI; Babypips; SmartScope). Next meeting 21-22 Jan.
- **Michigan's December final: 56.4**, from a 55.7 first read and November's 51.5, the highest since February; year-ahead
  inflation expectations 3.5% (stockanalysis.com; Advisor Perspectives; US News America; the Company Chronicle).
- November's housing starts: 1.191m, -7.1%, against 1.254m expected; single-family the fewest since May 2020 (the Census
  Bureau, via stockanalysis.com; the ABA Banking Journal; investingLive; GV Wire, on Reuters).
- The Gulf: on 18 Dec Iran struck at the ship-to-ship transfer zones off Oman and Fujairah (Reuters, via Yahoo News; Clash
  Report); the Houthis claimed strikes on Saudi refineries and a gas plant, and Riyadh confirmed only a fire at a Jazan
  power substation, with no disruption to oil (The New Arab; Business Recorder; OilPrice). On 19 Dec Iran's Guards claimed
  four more tankers hit by mines, unverified; CENTCOM says the routes are clear (Deccan Herald, on Reuters; SBS;
  Investing.com). No export terminal shut; no escorted ship's hit confirmed. IMF PortWatch: 1 transit on 13 Dec against an
  85 baseline (straits.live; hormuz.now).
- Not carried: FedWatch's January odds after 17 Dec (TheStreet's 85% is one read; the 17 Dec reads, 83-85%, stay quoted);
  FactSet's 18 Dec forward P/E of 16.9x (FactSet only; no edition on 25 Dec or 1 Jan, the next on 8 Jan); a VIX futures
  board after 15 Dec (Kalkine's January 21.35 at 17 Dec's close is one source), so the 15 Dec strip is held and flagged
  OVERTAKEN, the VIX 31.5% under its 25.40 spot.
- Calendar: RETIRED Michigan's final and the BoJ (18 Dec), each in its notes; the BoJ's 22 Jan entry now reads the 18 Dec
  hike.

**Scores: Volatility RAISED 1.22 -> 1.44** on the step the 8 Dec review set (a close back under the 19.5 long run); its next
steps, as v140 set them at 1.44: a close under 4 Nov's 16.61 raises it to 1.67, two closes running back over 19.5 cut it to
1.22. The step moved to 18 Dec and the check holds the score to it. **Every other score HELD**: monetary 1.44 (the BoJ's
hike tightens abroad; no Fed meeting since 9 Dec); inflation 1.56 (the step is November's core PCE on 23 Dec); growth 2.33
(Michigan up, housing starts down); earnings 3.67; valuation 4.33; **geopolitics 1.11** - the attacks hit tankers and a
substation, not an export terminal, and no escorted ship's hit is confirmed, so neither trigger is met as written; the
owner's decision is still open. **The headline gauge 2.29** (2.27); the budget reading 2.93, a hold at 25%. The volatility
score moves the headline gauge only, so **A, B and C keep their weights and figures**: A 7.30% / -24.9% (10-year view), B
7.19% / -24.8%, C 6.61% / -20.8%; payouts as v154. The driver readings re-dated 19 Dec; volatility's six-month reading now
says "as now" against the new score.

**Errors found, each recorded before it was fixed:**
1. **November's US housing starts (17 Dec, 8:30 ET) were missed by v154**, out six hours before its cut-off. The release
   checklist had no row for them; added (around the 17th). Now in the growth note.
2. **The register's PortWatch row read 15 Nov's count from v121 to v154** while the engine rolled to 29 Nov, 6 Dec and 13
   Dec: no check read the row. Rewritten, and a new audit check holds it to the payload's count and day (mutant `m_pwreg`).
3. **The README's held-out sentence said US Equity Opportunity "would take 10% of A and 5% of B"**; v154's re-run moved
   B's to 10% and the sentence stayed. Fixed; a new audit check reads it against `useq_w_*` (mutant `m_useqrd`).
4. **In this review's draft, the US note gave 15 Dec's move to a pronoun** ("On 15 Dec it had fallen 1.30%"), which the
   day-key check cannot read - the v149 trap. Found when `m_dayref` went NO-OP; the S&P is named again, and a new audit
   check fails any dated move given to "it" or "they" (mutant `m_pronoun`).
5. **In this review's draft, the new "lowest close since" helper** would have printed "its lowest close since" the day
   before on any day the VIX rose; it now needs the lower close five sessions back, and a new engine check holds the date
   to the series.
6. **In this review's draft, "its biggest weekly gain in two months" was typed into the geopolitics note**, which no session
   keys; it now prints only on its own date (`brent_wk_best_date`).
7. Caught in the draft by review and the checks: "its third straight rise" after the Dow (the S&P's), "chip names" twice in
   one sentence, a comma left by a trim, two new inputs nothing read (Michigan's long-run expectations, dropped).

**House cleanup and conciseness:** 18 inputs retired - two dispute records past two weeks (`ust_30y_disputed_3dec`,
`vix_disputed_3dec`), the day keys of 14-17 Dec that the new notes no longer read (`dow_15dec_chg_pct`,
`nikkei_14dec_chg_pct`, `softbank_17dec_chg_pct`, `kioxia_17dec_chg_pct`, `kospi_15dec_chg_pct`,
`kospi_foreign_net_sell_15dec_tn`, `kospi_16dec_low`, `psei_16dec_chg_pct`) and the clauses trimmed for length (Korea's
November exports, October's remittances, Goldman's Gulf export estimates, the Araghchi hours, Michigan's first-read
consensus); 21 added (663 to 666, every one read). Sources +47 (1,508 listed); the two URLs already listed (FRED's DGS10,
hormuz.now's FAQ) and two re-cited (StockMarketWatch's curve, FRED's T10Y2Y) take their newest use in their titles (lesson
216). Notes in words: monetary 376, inflation 395, growth 408, earnings 359, valuation 240, volatility 310, geopolitics 419
(452 in the draft, trimmed); the US 371, Europe 342, Asia 336, the Philippines 405. Macro tab 1,479 visible of 7,038; all
tabs 6,417 visible of 46,720 (v154: 6,491 of 45,938; the Report -104 visible, two calendar entries retired).

**Checks:** engine 273/273 (one new: the VIX's lowest-close date; one rewritten: the volatility trigger from the 18 Dec
step); audit 327/327 (three new: the register's PortWatch row, the README's held-out sentence, a dated move given to a
pronoun); page 31/31; the held-out re-run 20/20 (re-dated 19 Dec); mutants 110/110 on the final tree (three new: `m_pwreg`, `m_useqrd`, `m_pronoun`; `m_dayref` caught again once the S&P was named).

**Rechecked:** every tab read on the rendered page - the setup line, the calendar, the volatility card (overtaken), the
budget's guards (the VIX now clear, geopolitics not), the fund slides, the Sources list; Macro 6/6 · Funds 6/6 ·
Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:**
- The VIX futures strip is OVERTAKEN (31.5% under its spot); its 30-day limit is 14 Jan.
- FedWatch's January reads are dated 17 Dec: five days run to 22 Dec.
- January WTI's last trade is Monday 21 Dec: the next review rolls WTI to February.
- The T-bill clock: the 14 Dec auction reaches 14 days on 28 Dec, the next auction in January (the owner's call, asked in
  v154: treat the year-end break as a holiday, or let the check fail from 29 Dec).
- A on the macro view: -25.003%, just past the budget before rounding (as v154).
- C: 67.5% in stocks against a 68% cap that steps to 67% on 30 Dec (C would then hold 65% Nasdaq Equity Income and 35%
  Peso Money Market, 6.53% / -20.3%, on v154's inputs, which this review did not move).

**Due before the next review:** 21 Dec, January WTI's last trade; 22 Dec, FedWatch's five days; 23 Dec, US PCE (the
inflation step to 1.67); 27 Dec, PortWatch's 14 days; 28 Dec, the T-bill clock; 30 Dec, C's cap to 67%; 31 Dec, February
Brent's last trade; 8 Jan, the December jobs report, FactSet's next edition and the end of Michigan's 21-day edition
clock (January's first read is expected on the second Friday, 9 Jan - confirm it in two calendars and calendar it); 13 Jan, CPI and the trend sleeves' 105-day
bound; 14 Jan, the strip's 30 days; 22 Jan, the BoJ; 27 Jan, the Fed; 29 Jan, the Nasdaq Equity Income holdings' 60 days;
4 Feb, the ECB; February, BSP. The owner's answers on geopolitics and on the T-bill clock.

## 2026-12-18 — v154: full review - every market to 17 Dec; the ECB and BSP hike, a record day of tanker attacks; every score held, A moves on a near-tie; fourteen errors, one in the draft's own clock

The owner's instruction (the same words as v152): "Do debugging. Do code review. Do sanity check. Do deep hunt and search
for any errors to record and rectify it. Do update and validate everything. Do house clean up. Do make the pages/tabs
concise." Cut-off: 18 Dec, 02:47 UTC, before Tokyo's and Seoul's closes. **Closed since v153 (13 Dec, 02:04 UTC):** Seoul,
Tokyo, Manila and the peso on 14-17 Dec; New York and the VIX on 14-17 Dec; the Brent and WTI settles of 14-17 Dec; the
Treasury par curve of 14-16 Dec (17 Dec's not found); **US November PPI, retail sales and jobless claims; the ECB's and
BSP's 17 Dec hikes**; the December flash PMIs, the Philly Fed, China's November activity, Japan's Tankan and November CPI
(out on 18 Dec, before the cut-off); Oracle's and Micron's results; the year's last T-bill auction (14 Dec); the VIX's
December future settled on 16 Dec. The BoJ decides on 18 Dec, after the cut-off. Periodic items: the week's fund check
(14-18 Dec, below); Brent's year-ago base is nine days from its anniversary (error 10). Primary sites refuse connections
here; each was read through search.

**Rolled (two sources each, each chaining from the prior close):**
- New York: 14 Dec S&P -1.15% to 6,984.58; **15 Dec -1.30% to 6,893.46, the lowest close since 13 Apr**, on November's hot
  core producer prices, the Dow -1.62%, its fifth straight fall, erasing its gain for the year (Swingfolio; DeanFi;
  investingLive); 16 Dec +1.17% to 6,974.08 on chips; **17 Dec +3.19% to 7,196.60, its second-best day of the year**, the
  Nasdaq +4.14% to 24,420.18, the Dow +2.21% to 48,973.79, Nvidia +11.9% on reports that Anthropic seeks about $17bn of
  debt to buy its chips (the AP, via the Toledo Blade; Swingfolio; CNBC; the Motley Fool; TipRanks); the S&P is 8.0%
  under its record. 15 Dec's Dow 47,718.78 is one source (`us_disputed_15dec`); 16 Dec's reads are settled by 17 Dec's
  +222.52.
- The VIX: 24.61 (+5.85%), 25.40 (+3.21%), 23.77 (-6.42%), 20.38 (-14.26%) (AD HOC News; StreetStats; StockMarketWatch;
  Zacks; Macrotrends; Vistap Global).
- Seoul: 5,131.24 (+1.32%), 5,010.04 (-2.36%, foreigners net sellers of 2.8tn won), 5,039.69 (an intraday low of
  4,862.12), 5,153.66 (+2.26%) (Korea JoongAng Daily; Seoul Economic Daily; SBS; AD HOC News). Tokyo: 58,683.56 (+1.94%,
  on the Tankan), 58,198.21, 58,033.11, 59,765.96 (+2.99%; SoftBank Group +11.23%, Kioxia +10.72%) (AD HOC News; BBN
  Times; Business Recorder).
- Manila: the PSEi 5,580.13, 5,604.59, 5,522.55 (-1.46%), 5,560.05 (+0.68%) (Malaya Business Insight; the Tribune; the
  Inquirer; BusinessWorld; GMA); the peso 64.18, 64.08, 63.991 (a two-week high), 64.17 after BSP's decision
  (BusinessWorld; GMA; the Tribune; Rappler); 7 Dec's 64.195 is still the record close. **The 14 Dec auction, the year's
  last:** 91-day 6.438% (-11.0bp), 182-day 6.643% (-8.7bp), 364-day 6.861% (-9.7bp) (BusinessWorld; BusinessMirror; the
  Manila Bulletin).
- February Brent: 84.78 (+0.01), **83.17 (-1.61) on 15 Dec, the lowest since 6 Aug**, 86.18 (+3.01), **89.66 (+3.48) on
  17 Dec** on the tanker attacks (DTN; The Circuitry; AsiaOne, on Reuters; Business Recorder); January WTI 77.52, 76.08
  (the lowest since 5 Aug), 78.34, 81.51.
- Treasuries on the par curve: the 10-year 4.86 / 4.84 / 4.90 (14-16 Dec); the 2-year 4.71 (16 Dec; 15 Dec's 4.67 and
  4.69 disagree, `ust_2y_disputed_15dec`); the 30-year 5.24 (15 Dec; 16 Dec's 5.30 is one par read against CNBC's 5.301
  close, `ust_30y_disputed_16dec`) (StreetStats; StockMarketWatch; FRED's T10Y2Y; Helious; Macrotrends). 17 Dec's par
  curve was not found by the cut-off.
- Releases: **US November PPI -0.1% on the month, core +0.4% against 0.2% expected**, 5.7% and 4.9% on the year
  (Babypips; First Trust); retail sales unchanged, ex-autos flat against +0.2% expected, ex-gasoline +0.5% (Census, via
  HDFC Sky and TipRanks; CNBC); claims 181,000 in the week to 12 Dec, from a revised 195,000, the four-week average 187,000,
  the fewest since June 1969 (Reuters, via ANI; FXStreet); the Philly Fed 2.3 from 6.3; the December flash composite PMI
  51.3 from 53.7, services 51.7 against 54.4, the euro area's 51.3, a six-month low (stockanalysis.com; WHTC, on Reuters).
  China's November industrial output 4.6% against 5.0%, retail sales 0.5% against 0.7%, fixed-asset investment -8.9% to
  November, property -22.1% (CNBC; investingLive). Japan's Tankan +27 from +24, the highest since May 1991; its November
  core CPI 2.6% from 2.2% (Reuters, via Investing.com; GazeWire). Philippine remittances $3.27bn in October, +3%.
- Central banks, 17 Dec: **the ECB +25bp to a 2.75% deposit rate**, its third hike of 2026, no commitment on the next
  move, Lagarde's last meeting, the next on 4 Feb (the ECB; Babypips; CNBC); **BSP +25bp to 5.75%**, its fifth straight,
  as 19 of 22 analysts expected, dropping its readiness for more; its forecasts 5.9% for 2026 (6.1%) and 5.2% for 2027
  (6.0%) (Rappler; BusinessWorld; the Tribune; Philstar). The BoE's hold is in one source, not carried.
- FedWatch, the 27 Jan meeting: 85% after the PPI (InvestmentNews) and nearly 83% on 17 Dec (FXStreet), not alike, so
  not carried; the note and the page quote the range of two reads.
- Earnings: Oracle's fiscal second quarter, revenue $22.1bn (+38%) against $21.3bn, cloud infrastructure +146%, the backlog
  $638bn from $664bn (Oracle; SiliconANGLE; stockanalysis.com); Micron's fiscal first quarter, revenue $63.61bn (+366%),
  guidance $66.5-69.5bn against $67.4bn, its shares lower after hours on its margins (Investing.com; Seeking Alpha).
  FactSet's 11 Dec edition: 16.6x forward on 10 Dec, the five-year average 19.7x (FactSet; Gotrade); the valuation step is
  now measured from the 18.3x of 12 Nov (`spx_fwd_pe_raised_from`).
- The Gulf: **at least eight tankers were hit in 24 hours on 16-17 Dec, the war's record**, three by drones near Fujairah
  (Reuters, via Yahoo News and AsiaOne; Al Jazeera); the Guards declared a new phase of control; Iran's foreign minister
  offered to reopen the Strait within 48 hours if the US honours June's Islamabad memorandum; CENTCOM called the claims of
  mined escorted tankers false (13 Dec). No export terminal shut; no escorted ship's hit confirmed.
- The Senate convicted the Vice President on 17 Dec, 15-4 (the Manila Times; GMA).
- Calendar: RETIRED US PPI, retail sales, BSP and the ECB (each in its notes); ADDED the US December Michigan final (18
  Dec), the BoJ's 22 Jan decision and the ECB's 4 Feb; BSP's first 2027 meeting is expected in February, no date
  published, so `bsp_next_meeting` is retired.
- **The week's fund check (14-18 Dec):** no notice from ATRAM, the managers or their owners; Nasdaq Equity Income's
  look-through refreshed to its US sister fund's 30 Nov top 10 (J.P. Morgan's fact sheet; Fidelity: Apple 7.6%, Microsoft
  5.5%, NVIDIA 5.5%), so its 60-day limit moves to 29 Jan. Not done: ATRAM's own pages (search only), the feeders' share
  classes, any other top 10 in two sources, a target return near a feeder's latest, the payers in two new sources (the
  target ETF's December payout, $0.2249, is in one). The full check stays dated 16 Nov.

**Scores: every one HELD.** Monetary 1.44 (core producer prices ran hot, but no Fed meeting has met since the hike the score
assumed; the ECB and BSP tightened with it); inflation 1.56 (its next step is November's core PCE on 23 Dec); growth 2.33
(claims at a 57-year low against flat retail sales and softer surveys); earnings 3.67 (Oracle and Micron beat; the
question is the financing); valuation 4.33 (FactSet's 16.6x); volatility 1.22 (eight closes since the 7 Dec step, none
under 19.5 or over 28.18: 17 Dec's 20.38 is 0.88 over); **geopolitics 1.11** - the record day of attacks hit tankers, not
a terminal, and no escorted ship's hit is confirmed, so neither trigger is met as written; whether it is the clash the
trigger means is the owner's call. The headline gauge 2.27; the budget reading 2.93, a hold at 25%. The driver readings
(six months, year 1) re-read and re-dated 18 Dec.

**Portfolios: A moves on a near-tie; B and C keep their weights.**
- A: 5pp from Global Health Care to Global Infra Equity - 50% Nasdaq Equity Income, 25% Global Infra Equity, 20% Asian
  Multi-Asset Income, 5% Global Health Care - at 7.301% / -24.932% on its 10-year view, against v153's mix (50 / 20 / 20 / 10), now
  7.290% / -24.773%: 0.01pp apart. No forecast moved; the re-quoted VIX board (error 1) lowered every fund's volatility a
  little, which reordered the two. On the 1/3/5/10-year view A is at -25.003%, just past the budget before rounding (the
  page says so).
- B: 50 / 20 / 15 / 15 at 7.19% / -24.8% (-24.9%). C: 65 / 30 / 5 at 6.61% / -20.8% (-20.9%), 67.5% in stocks against the
  68% cap.
- An independent check (v152's scratch script on the engine's own maths) found no 5-point move that beats A, B or C.
- Payouts as v153: A and B 6.90% to 7.40%, C 7.71% to 8.36%.
- The held-out re-run changed seven recorded figures: US Equity Opportunity at its listed fee takes 10% of B (5%);
  Global Infra Equity at its alternative charges takes 10% / 5% of A (15 / 10) and 15 / 10% of B (15 / 15), at 7.26 / 7.26%
  (7.25 / 7.24) and 7.16 / 7.15% (7.16 / 7.14). Re-dated 18 Dec.
- **C on 30 Dec:** the cap steps to 67% on the owner's birthday, under C's 67.5%. On today's inputs the rule then picks 65%
  Nasdaq Equity Income and 35% Peso Money Market, 6.53% at -20.3%, 65.0% in stocks (a scratch run of the engine's C search
  at 67%).

**Errors found, each recorded before it was fixed:**
1. **The VIX strip could not stand once its December contract settled (16 Dec).** The engine stopped (StopIteration): the
   key `vix_fut_dec` looked the contract up by its label. The strip is RE-QUOTED to Cboe's 15 Dec settlement, January
   23.75 under a 25.40 spot, in backwardation (squawkflow; thetrading.tools), with VIX3M 25.83 that close (VIXChart; one
   source, for the test only). The last contract is now read by position (`vix_fut_last_lbl`, `vix_fut_last`), and the
   base-case scenario reads it. Retired: `vix_fut_dec`, `vix_futs_parity_20nov`, `vix_futs_8dec_reads`, `vix6m_19nov`.
2. **The release clock failed a print that was not late.** October's PCE was 48 days past its month at review, over the
   45-day limit, while November's is scheduled for 23 Dec (this year's delayed calendar). The engine and the audit now pass
   a family whose next month is on the calendar within 60 days of that month's end (`RELEASE_CLOCK_EVENT`).
3. **The Michigan check failed a first read whose final was due after the cut-off.** 4 Dec's 55.7 was exactly 14 days old;
   the final comes at 10:00 ET on 18 Dec. The engine and the audit pass it at 14 days when "US December Michigan final" is
   on the calendar for that day. The entry is added, and Michigan joins the US clock (`US_CATALYST_RE`).
4. **The trend sleeves' trailing returns passed their 105-day bound.** Global health care's (IXJ) were to 31 Aug, global
   technology's 5-year (IXN) to 1 Sep. IXJ is refreshed to iShares' 30 Sep table, 3Y 9.05% and 5Y 5.53% (Schwab's 5.5%
   agrees). IXN's 5-year is 18.2% (AAII; Yahoo 18.17%), undated, as M_GEO's. The 30 Sep figures (QQQ, AAXJ, IXJ) are
   flagged `trail_stale` until the year-end tables; the bound falls on 13 Jan.
5. **In this review's draft, the release clock's next month did not turn the year.** The new pass put December's next month
   in January of the SAME year (2026-01-31), so a January print on the calendar would never have counted: a false failure in
   every January review. The audit's twin had it right; the two agreed only on the months they had been run on. Fixed through
   one helper (`_next_month_end`); a new engine check pins Nov to 31 Dec, Dec to 31 Jan of the next year and Jan to 28 Feb.
   Found by code review.
6. **Phrases typed for one week.** The earnings note's "This week Oracle's revenue rose" and "this week it answered itself
   with more borrowing" (the draft). And the Report's Hormuz what-if, typed in the page script: "Brent's fall prices a surplus
   the Strait's own barrels have not delivered", true of the slide into 15 Dec but false after Brent rose $6.49 on 16-17 Dec.
   The note now names the fiscal quarters; the what-if now says only that later figures differ by source, week and measure.
   Both found at the recheck.
7. **The register's PH T-bill row had stood at 1 Dec's auction since v137**; now 14 Dec's. **The README's C line said "0.52pp
   a year below B"**, which had been 0.58 since v152's figures. Both pre-existing.
8. **The Philippines note** repeated the 16 Dec peso clause and quoted GMA's "stronger US retail sales" beside flat
   November sales; rewritten (BSP's softer signals beside its hike, and dearer oil).
9. **A tenor left behind:** the 30-year was held at 15 Dec with no record of why; `ust_30y_disputed_16dec` added.
10. **Brent's year-ago base is nine days from its anniversary**, past the 3-day clock: the inflation summary now names the
    base ("on its 8 Dec 2025 settle", `brent_yoy_on`). No nearer 2025 settle was found in two sources.
11. **Notes over the word budget after the roll:** growth 474, geopolitics 505, the US 455, the Philippines 453; each trimmed
    (below).
12. Caught in the draft by the checks: a lost f-string prefix (`{MACRO['tsmc_q3_ni_yoy']}` printed raw; the placeholder
    check); the 10-year run check needing "with the 2-year" in the monetary note; 11.23 and 10.72 typed with no input (the
    traced-numbers check; now `softbank_17dec_chg_pct`, `kioxia_17dec_chg_pct`); the audit expecting "no longer overtaken"
    where the note's branch says "not overtaken" (the audit now accepts either); seven duplicate source URLs; three new
    inputs nothing read (`us_claims_dec5_rev`, `us_retail_nov`, `us_retail_nov_ex_auto`, now in the growth note).
13. **This review's dedupe kept the older titles.** Removing the seven duplicate URLs kept each URL's first entry, so the J.P.
    Morgan fact sheet read "31 August 2026" beside the page's 30 Nov look-through (it had been 31 Oct since v137), and
    StreetStats' curve read "23 September", FRED's spread "20 Oct", VIXChart "19 Nov", thetrading.tools "20 Oct",
    StockMarketWatch's bond page "9 Dec" and Fidelity's holdings "30 Oct". Each title now names its newest use, the
    earlier in brackets. The register's JEPQ look-through row still showed the 31 Oct list, and its target row v137's
    refresh; both rewritten. Found at the source recheck.
14. **`m_dayref` planted nothing (NO-OP), so the first mutant run read 105/106.** Its target sentence, the Asia note's
    10 Dec KOSPI rise, went with this roll - the fifth time since v144 (3 Nov, 23 Nov, 3 Dec, 4 Dec, 10 Dec). It now
    finds its target in the payload, the first "On <day> the <index> had" in a region note, and moves the day back one;
    run alone, it was caught (`kospi_15dec_chg_pct`).

**House cleanup and conciseness:** 72 inputs retired, 78 added (657 to 663, every one read). Retired: 17 dispute records -
the 15 older than two weeks (the 10-, 2- and 30-year's of 27 Nov to 2 Dec, `brent_disputed_1dec`, `us_disputed_1dec` and
`_2dec`, `dow_disputed_30nov`, `nikkei_disputed_1dec` and `_2dec`, `kospi_disputed_30nov`, `vix_disputed_30nov` and
`_2dec`) and two of the old chain that nothing reads (`kospi_disputed_9dec`, `psei_disputed_4dec`); the inputs nothing read
(`ecb_oct_decision_date`, `ea_pmi_svc_oct` and `_flash`, `boj_oct_*`, `jp_svc_pmi_nov`, `china_exports_nov_*`,
`china_imports_nov_yoy`, `china_svc_pmi_nov`, `usdphp_intraday_record`, `ph_tbill_weekly_rises`,
`us_gdp_q3_second_consensus`, `us_ism_svc_nov_*`, `us_jolts_oct_m`, `ph_unemp_oct` and `_sep`, `jp_gdp_q3_saar_prelim`,
the House and Knesset vote counts); the day keys of 4-11 Dec and the week-to-11-Dec derivations; the claims of 28 Nov and
5 Dec, superseded; FactSet's earlier readings (`spx_fwd_pe_prev`, its date, the 20 Nov one-source read), replaced by
`spx_fwd_pe_raised_from`; the four VIX keys of error 1. **39 Sources titles named 25 dispute keys retired in earlier
reviews** (`vix_disputed_5nov` to this review's `kospi_disputed_9dec`): the names removed, and a new audit check holds every
input a title names to the payload (mutant `m_srcgone`); `m_srcdisp` now plants its title in the copied engine, since no
title carries a retired key any more. Sources +89 entries less 7 duplicates (1,461 listed). The week's fund-check line, on all 11 slides, cut from 66 words to 48.
Notes in words: monetary 384, inflation 409, growth 401, earnings 359, valuation 240, volatility 301, geopolitics 414; the
US 409, Europe 347, Asia 378, the Philippines 414.
Macro tab 1,449 visible of 7,099; all tabs 6,491 visible of 45,938 (v152: 6,472 of 44,458; the Report +32 visible from the
calendar's new entries; the Sources list folded).

**Checks:** engine 272/272 (one new: the clock's year turn; two widened: the release clock's and Michigan's calendar
passes); audit 324/324 (one new: a Sources title names only live inputs; the two calendar passes written again; the
overtaken wording accepts either form); page 31/31; the held-out re-run 20/20; mutants 107/107 on the final tree (one new,
`m_srcgone`; `m_dayref` retargeted and `m_srcdisp` re-planted, each run alone first; the first full run read 105/106,
error 14).

**Rechecked:** every tab read on the rendered page - the setup line, the calendar, the what-ifs, the span readings, the
fund slides and their check line, the payout table, the stock-level cards; Macro 6/6 · Funds 6/6 · Portfolios 7/7 ·
Budget 6/6 · Report 5/5 · header and footer, and the Sources list against the inputs. Five findings, each fixed: error 6's
two phrases, the fund-check line's length, error 13's titles and register rows, and the 39 titles naming retired keys.

**Near limits:**
- The VIX strip: 17 Dec's close is 19.8% under the strip's 15 Dec spot, against the 20% flag for an overtaken strip.
- A on the macro view: -25.003%, just past the budget before rounding.
- C: 67.5% in stocks against a 68% cap that steps to 67% on 30 Dec (above).
- The T-bill clock: the 14 Dec auction reaches its 14 days on 28 Dec, and the next auction is in January. The owner's
  call: treat the year-end break as a holiday, or let the check fail from 29 Dec.
- PortWatch's 6 Dec transit count reaches 14 days on 20 Dec (its 13 Dec count is in one source).
- Kpler's Hormuz week is still 18 Oct (Bloomberg's 22.9 mb/d for the week to 7 Dec is one source).

**Due before the next review:** 18 Dec, the BoJ and Michigan's December final; 20 Dec, PortWatch's 14 days; 21 Dec,
January WTI's last trade; 23 Dec, US PCE (the inflation step to 1.67); 28 Dec, the T-bill clock; 30 Dec, C's cap to 67%;
31 Dec, February Brent's last trade; 8 Jan, the December jobs report; 13 Jan, CPI and the trend sleeves' 105-day bound;
14 Jan, the new strip's 30 days; 22 Jan, the BoJ; 27 Jan, the Fed; 29 Jan, the Nasdaq Equity Income holdings' 60 days;
4 Feb, the ECB; February, BSP. The owner's answer on geopolitics.

## 2026-12-13 — v153: the week's check of all 22 funds - no fee or target change, A, B and C re-validated and unchanged; Nuveen's purchase of Schroders missed since 1 Oct

The owner's instruction: "Update and validate all 22 atram funds and allocations". Cut-off: 13 Dec, 02:04 UTC, a Sunday.
No market has traded since v152 (11 Dec closes), so the market data, the scores, the gauge (2.27) and the budget (25%) are
as v152 left them; the data date stays 11 Dec and the review date moves to 13 Dec. ATRAM's site, uitf.com.ph and the
managers' sites refuse connections here; each was read through search.

**The 11 funds the portfolios choose from** (each record rewritten and dated 13 Dec; no trust fee, target, charge or
mandate changed, so no forecast moved):
- **Peso Money Market:** the A class's trust fee is 0.50% (uitf.com.ph; GCash's fee page), new as an input
  (`phmm_trust_fee`); the 0.58% all-in charge from its KIIDS is carried.
- **Nasdaq Equity Income:** no event. The UCITS line's own newest top 10 is one aggregator's at 14 Oct, so the US sister
  fund's 31 Oct list (J.P. Morgan; Fidelity) stays, labelled. Launched in 2026, so no 1-year return.
- **Asia Equity:** the trust-fee dispute holds - ATRAM's page 1.50%, uitf.com.ph 1.20% on 13 Dec, 1.18% carried from the
  earlier KIIDS. J.P. Morgan's own top 10 at 30 Sep (TSMC, Samsung Electronics) is past the 60-day limit, so none is shown.
  1-year 15.72% in pesos to 9 Dec (uitf.com.ph; ATRAM's page 15.45% to 7 Dec).
- **Global Technology:** trust fee 1.50% since 14 Sep (uitf.com.ph; DragonFi). The 31 Oct top 10 is on Fidelity's
  Singapore factsheet alone, its weights disagreeing with other reads, so the weights stay hidden. 1-year 16.56% in pesos
  and 7.00% in dollars to 9 Dec (DragonFi 20.59% to 3 Dec). The gap test was not re-run: Endowus' 13.37% to 3 Nov is still
  the newest target figure, so the 5 Nov test (a gap of 1.18 points) stays the record.
- **Global Dividend:** Fidelity Singapore's 31 Oct top 10 (Roche, Unilever, TSMC) is one source, so the weights stay
  hidden. 1-year 22.19% in pesos and 13.02% in dollars to 9 Dec (ATRAM's page 22.44% to 7 Dec); the pair puts the dollar
  8.11% up on the peso over the year (`fx_1y_implied_now_pct`).
- **Global Health Care:** uitf.com.ph still shows 1.20%, the fee before the 14 Sep rise; the 1.50% is carried (ATRAM's
  page; the notice, via Poor Pinoy Investor). The newest holdings found are at 31 Aug (Fidelity Singapore; FSM), past the
  limit. 1-year 17.78%.
- **Global Infra Equity:** HSBC's AM2OSGD class, 1.86% (its own 30 Sep factsheet), added to the charges listed; the class
  held is not published. HSBC's 30 Sep top 10 is past the limit. 1-year 21.31% (DragonFi 20.64% to 4 Dec).
- **Global Equity Opportunity:** the AT class's charge 1.95% (Citywire) and 1.90% (Investing.com); its 1-year return found
  for the first time, 7.31% in pesos and -0.83% in dollars.
- **Global Consumer Trends:** 1-year -15.85%.
- **Asian Multi-Asset Income:** the ownership change (error 1). 1-year 12.32%.
- **Global Allocation:** BlackRock's October factsheet 1.77% (its Swiss edition 1.78%; `gall_a2_ocf_aug` renamed
  `gall_a2_ocf_alt`). 1-year 9.56% to 9 Dec (ATRAM's page 9.26% to 7 Dec).
- The 5 Nov set the table replaces, kept here: Asia Equity 18.23, Global Technology 19.89, Global Dividend 22.80 (USD class
  14.99), Global Health Care 20.55, Global Infra Equity 19.35, Global Consumer Trends -16.87, Asian Multi-Asset Income
  14.53; Global Allocation 13.55 to 4 Nov (ATRAM's page; `gall_feeder_1y` retired).
- The payers: no notice of a stop, a start or a new rate was found (searched 13 Dec), so the rates carried stand; that
  each still pays was not re-confirmed in two new sources (below).
- The long-run assumptions: J.P. Morgan's 2027 edition is still the newest, US large caps at 7.5% (its 19 Oct release;
  Funds Society).

**The 11 held out - none admitted** (the standard: the trust fee on ATRAM's page or in two agreeing listings, and the
target named with a published charge):
- US Equity Opportunity: the fee still unconfirmed (1.20% and 1.50%).
- Global Bond Income: the target named only in a 2020 disclosure; ATRAM's page lists KIIDS to September 2026, not readable.
- Global AI: the fee 1.20% (uitf.com.ph) against 1.50% (DragonFi); no target named.
- Global Multi-Asset Income: 1.25% on uitf.com.ph and DragonFi's fee page, 1.15% in DragonFi's help article; the target,
  the JPMorgan Global Income Fund since July 2024, is on one 2025 fact sheet and its charge was not found.
- Global Capital Accumulation FoF: one listing (0.90%). Global Equity High Income: one source, no target named. Global
  Natural Resources: nothing found.
- Global Gold Equity: the A USD fee 1.50% in two listings (uitf.com.ph; DragonFi), but no target named.
- Global Financials: 1.50% on ATRAM's page, one of the six raised on 14 Sep; its target and charge last published in 2020.
- US Multi-Asset Income: 1.50% in two listings; the Franklin Income Fund named on one; its charge not found.
- Peso Liquid: no current fee found.

**Allocations validated:** A, B and C hold the weights of v152 and every forecast is unchanged.
- An independent check (a scratch script on the engine's own return, volatility and drawdown maths over the 11 funds) tried
  every 5-point move between two funds:
  - A: none beat 7.29% on the 10-year return within the 25% budget (-24.9%).
  - B: none beat 7.19% on the macro return (-24.9%).
  - C: none beat 6.61% (-20.9%) within its five funds and the 68% stock cap (it holds 67.5%).
- Payouts as v152: A and B 6.90% to 7.40%, C 7.71% to 8.36%.
- The held-out re-run: none of its 20 recorded figures differ; re-dated 13 Dec.

**Errors found, each recorded before it was fixed:**
1. **Nuveen's acquisition of Schroders, completed on 1 Oct, was missed by every fund check since,** the full checks of 5 and
   16 Nov among them (Nuveen's release; Schroders' media centre; MarketScreener; PR Newswire). Schroders manages Asian
   Multi-Asset Income's target, which A and B hold at 20% and C at 5%. The searches asked for fund notices (fees, targets,
   mergers, closures) under the fund's and the manager's names, and a change of control at the manager's owner is in no
   fund notice; it was found on 13 Dec in a Schroder letter of 16 Oct to another fund. Now on the slide
   (`amip_parent_acq_date`). Schroders runs separately for 12-18 months and keeps its investment teams, and the fund's
   fees and mandate are unchanged, so no forecast moves. The weekly check now also searches each manager's owner for an
   acquisition or a change of control (step 2; the procedure; a known trap; lesson 214).
2. **The 1-year test would have rolled with the returns it tested.** The test pairs Global Technology's 5 Nov feeder return
   with the target's 3 Nov return, both read from `feeder_1y`. Rolling that table to 9 Dec would have set a 9 Dec return
   against a 3 Nov one and printed a gap of 4.51 points, against the true 1.18. That is well beyond the fee stack, so it
   would have read as a wrong fee or target. Found in the draft before it printed. The test now has its own dated inputs
   (`gtec_test_date`, `gtec_test_feeder_1y`, `gtec_test_gldv_*`). The audit re-derives the gap from them and holds the test
   date within seven days of the target's.
3. **The review's new sources were cited and not listed** (Nuveen, Schroders, MarketScreener, PR Newswire; DragonFi's
   pages for three held-out funds; ATRAM's Global Financials page). This is the trap of lesson 200, found by reading the
   diff; all eight are added.
4. Caught in the draft by the checks:
   - A typed 20.64 with no input, caught by the traced-numbers check (now `ginf_feeder_1y_dragonfi`).
   - A new input nothing read (`fx_1y_implied_now_pct`, now on Global Dividend's slide).
   - The scratch allocation check was first wrong twice. It ran on the default four-fund set (an IndexError). It also took
     the payload's equity share, which counts the money market as all stock, so C read 97.5% stocks and the cap test was
     empty. Re-run over the 11 with the engine's `_stock_share()`.

**Not done, so the full check stays dated 16 Nov:**
- ATRAM's own fund pages were readable only through search.
- The class each feeder holds is not published.
- No top 10 newer than 60 days is in two sources.
- No target return near 9 Dec was found.
- No payer's distributions were re-confirmed in two new sources.
The week-gap line on every slide now names the week, 8-13 Dec, and these five items.

**Checks:**
- Engine 271/271.
- Audit 322/322. One check was tightened: the 1-year test reads its own dated inputs. v152's 323 differ only in
  conditional checks, compared on a copy of v152's tree.
- Page 31/31; the held-out re-run 20/20; mutants 106/106 (run on a9da5c7; the payers item added to the slides after, a sentence no mutant or check reads).

**Due before the next review:**
- 14 Dec: the T-bill auction and the new week's fund check.
- 15 Dec: US PPI. 16 Dec: retail sales and the VIX's December future.
- 17 Dec: BSP and the ECB. 18 Dec: the BoJ.
- 19 Dec: the VIX strip's 30-day limit. 21 Dec: January WTI's last trade.
- 23 Dec: US PCE (the inflation step to 1.67).
- 30 Dec: the Nasdaq Equity Income holdings list's 60 days and C's cap step.
- 31 Dec: February Brent's last trade.
- 8 Jan: the December jobs report. 13 Jan: CPI. 27 Jan: the Fed.
- The owner's answer on geopolitics.

## 2026-12-12 — v152: full review - November's CPI raises inflation to 1.56; every market to 11 Dec; nine errors, two in the checker

The owner's instruction: "Do debugging. Do code review. Do sanity check. Do deep hunt and search for any errors to record
and rectify it. Do update and validate everything. Do house clean up. Do make the pages/tabs concise." Cut-off: 12 Dec,
10:52 UTC, every market shut for the weekend. **Closed since v151 (10 Dec, 02:21 UTC):** Seoul, Tokyo, Manila and the peso
on 10 and 11 Dec; New York and the VIX on 10 and 11 Dec; the Brent and WTI settles of 9 (by the chain), 10 and 11 Dec; the
Treasury par curve of 9, 10 and 11 Dec; **US November CPI (10 Dec)**; US jobless claims (10 Dec); Broadcom's results (9 Dec,
after the close). Periodic items: the weekly full fund check (opened 8 Dec) re-tried and still incomplete; Brent's year-ago
base is three days from its anniversary (inside the clock); no expiry this week (January WTI's last trade is 21 Dec).
Primary sites (ATRAM, uitf.com.ph, Cboe, CME, the Treasury, FRED) refuse connections here; read through search.

**Rolled (two sources each, each chaining from the prior close):**
- **US November CPI: all items -0.1% on the month, gasoline -8.6%; core +0.2%** after three months at 0.3%; 3.7% and 2.9%
  on the year (core 2.6% in September); shelter +0.4% (the BLS; Babypips; HousingWire; Benzinga; Yahoo Finance). Claims
  193,000 in the week to 5 Dec, +12,000, against 191,000 expected (the Labor Department, via stockanalysis.com and US News
  America).
- New York: **10 Dec S&P -2.91% to 7,046.57**, its deepest fall since 20 Nov, Nasdaq -3.03% to 23,334.34, Dow -3.13% to
  49,148.59, every sector down, on the sticky core, the Fed and AI financing - Nscale paused a data centre while it seeks
  funding, Nvidia about -5.5% (Portfolio Terminal; CEO Economy; GuruFocus; MarketScreener). 11 Dec S&P +0.28% to 7,066.17,
  Nasdaq +1.09% to 23,587.96, Dow -0.31% to 48,993.88, Broadcom up nearly 9% on results that beat (revenue $35.44bn, AI chips
  +245%, guidance $38.7bn) (the Motley Fool; CNBC; Quartz; Zacks). The week: S&P -3.2%, Nasdaq -2.5%, Dow -3.5%.
- The VIX: 10 Dec 26.23 (+26.53%) (AD HOC News; Portfolio Terminal; DeanFi), 11 Dec 23.25 (-11.36%) (Yahoo Finance's
  history; Portfolio Terminal; Macrotrends); AD HOC News' 23.29 recorded (`vix_disputed_11dec`).
- Seoul: 10 Dec 5,351.09 (+1.71%) (the Korea Times; PIQ Markets; Bloomingbit); **11 Dec 5,064.32 (-5.36%)**, a sell-side
  sidecar, foreigners net sellers of about 2.5tn won (Seoul Economic Daily; AD HOC News; JKN). Tokyo: 10 Dec 59,814.04
  (+0.77%) (AD HOC News; Business Recorder; BigGo); 11 Dec 57,564.61 (-3.76%) (Investingcube; COINOTAG; Yahoo Finance).
- Manila: the PSEi 5,646.63 (-0.28%) on 10 Dec, 5,574.54 (-1.28%) on 11 Dec on fears of a BSP hike (BusinessWorld; GMA;
  Malaya Business Insight; the Inquirer); the peso 64.065 on 10 Dec, 64.075 on 11 Dec after **touching 64.25 intraday, the
  weakest on record** (GMA; the Manila Times; the Manila Standard); 7 Dec's 64.195 is still the record close.
- **February Brent: 9 Dec $89.70 SETTLED** - the Nation's read, chained by The Circuitry's 10 Dec "up 48 cents"; 10 Dec
  $90.18; **11 Dec $84.77, -6.0%, the lowest since August**, 7.5% lower on the week (The Circuitry; FinanceFeeds; Newswire).
  January WTI $81.91 (10 Dec) and $77.20 (11 Dec, -5.75%).
- Treasuries on the par curve: the 10-year 4.92 / 4.93 / 4.88 (9-11 Dec), 13bp lower on the week; the 2-year 4.78 / 4.78 /
  4.74; the 30-year 5.31 / 5.30 / 5.26 (FRED; StockMarketWatch; Forbes; Portfolio Terminal; The Private Banker;
  InsiderFinance; FRED's T10Y2Y, 0.14). v151's 9 Dec market-close records retired.
- FedWatch, the 27 Jan meeting: three reads after the CPI, none alike - 80% (Tilt), 74% (roic.ai), 71.2% (Jin10, via
  Gate) - none carried; the note and the page quote the range and the count.
- Michigan's December first read (4 Dec, missed - error 3): 55.7, the best since February, against 53 expected; year-ahead
  expectations 3.5% from 3.7% (Advisor Perspectives; the Rio Times; FXBrokerTrust).
- The Gulf: on 10 Dec the US House passed a fourth Iran war-powers resolution, 213-208, which the White House says lacks
  the force of law (The Defense Post; ABC News; ANI); Israel's Knesset installed Gadi Eisenkot's government, 58-50 (US News,
  on Reuters; The National); Iran awaits a US reply, talking through intermediaries, its navy saying Hormuz stays shut
  (Samaa; Telangana Today). Goldman Sachs: the Gulf's exports 25.2 mb/d in the first week of December, from 20.4 in November
  (OilPrice; TipInsights). No export terminal shut.
- Calendar: US November CPI retired; ADDED US PPI (15 Dec), retail sales (16 Dec), PCE (23 Dec), the December jobs report
  (8 Jan) and CPI (13 Jan), each in two schedules (the BLS's or the Census Bureau's, and a second calendar).
- Fund notices: none from ATRAM or the managers (searched 12 Dec). One source has the target ETF's next distribution
  ($0.2249, ex 10 Dec, paid 30 Dec) - not carried. The weekly full check stays incomplete; each slide now reads "re-tried 9,
  10 and 12 Dec".

**Scores: Inflation RAISED 1.44 -> 1.56** on the step the 10 Dec review stated (November's core CPI at 0.2% or less); its
next steps: November's core PCE (23 Dec) at 0.2% or less raises it to 1.67, December's core CPI (13 Jan) at 0.3% or more
cuts it back to 1.44. **Every other score HELD**: monetary 1.44 (the hike assumed; the January reads not carried);
earnings 3.67 (Broadcom's beat; Nvidia's numbers unchanged - the question is the financing); volatility 1.22 (26.23 and
23.25, over 19.5 and under 28.18); geopolitics 1.11, the owner's decision still pending (the House vote is symbolic, no
talks resumed, the Strait still shut). **The gauge 2.27**, from 2.25; the budget reading 2.93, a hold at 25%; A, B and C
unchanged. The driver readings (six months, year 1) re-read and re-dated 12 Dec. The held-out re-run re-dated 12 Dec,
none of its 20 recorded figures differing.

**Errors found, each recorded before it was fixed:**
1. **Dispute records kept by a Sources title.** v150's age check counted a key's name anywhere in the code that was not a
   comment, so 15 records from 5 to 23 Nov survived because the title of the source that reported them named the key
   ("... (nikkei_disputed_12nov)"). The check now reads the code without SOURCES; **20 records retired** (the 15 and five
   the check already flagged).
2. **The audit read its own comments.** Its v150 comment named a real dispute key as an example, and this review's draft
   another: a record planted under that name (in both payload copies, by hand) passed as read. The audit now strips the
   comments from its own file and from the held-out script before it counts; planted again and seen to fail; mutant
   `m_srcdisp`.
3. **Michigan's December first read (4 Dec, 55.7) was missed by v148-v151.** The edition check allowed 21 days after
   November's final (20 Nov), so it failed only now, at 22 days. Carried. The window stays - January's first read comes three
   weeks or more after December's final - so the release checklist now lists Michigan's first read (the first or second
   Friday) for a review to look for, rather than wait for the check.
4. **WTI's last-trade rule counted weekends only.** With 25 Dec a Friday holiday, CME's rule ends January (CLF27) on Monday
   21 Dec; the engine had 22 Dec, which would have named the front contract a day late at the next roll (crudeoilprice.org's
   expiry calendar; FuturesSpecs; Barchart). Fixed with the exchange's holidays; a check pins 21 Dec.
5. **The page's setup line still typed ", before the decision"** beside the January reads (v151's fix for the same trap kept
   one phrase); the reads after the CPI would have printed as before the decision. Dropped: the reads' date says when.
6. **The check on the January reads took exactly two** ("X% and Y%"); three reads would have failed the build or, worse, been
   quoted as two. It now holds the range and the count to the inputs.
7. **Two readings typed the score they eased from**: the inflation year-1 reading's "easing from 1.44 now" outlived the raise,
   and the six-month reading's "a little better than now" became false at 1.56 ("as now"). The first now reads the score.
8. **Phrases typed for one session, in this review's draft** - "the lowest since August", "on the week" from a typed 4 Dec
   base, "as the stock sell-off sent buyers to bonds" - found by code review; each now reads its session (`brent_low_since`,
   `wti_low_since`, the engine's weekly move, the 10-year a week back from its own row).
9. Caught in the draft by the checks: a slice cut at an f-string's `}` (two SyntaxErrors); a comment squeeze that dropped the
   code line above it (KeyError, `ust_10y_peak_prev`); a lost f-string prefix, twice (the placeholder checks); a Japanese
   wholesale-price figure in the Asia summary that its note does not state; weekly moves at 2dp that the audit re-derives at
   1dp from day-keyed closes; new keys read only through built names. Two source titles named retired dispute keys.

**House cleanup and conciseness:** the engine's daily diaries cut to a header and the sessions carried - the peso (145
lines), the PSEi, the Nikkei, the KOSPI, New York, the VIX and Brent series, WTI, the 10-, 2- and 30-year, the T-bills,
the Gulf's supply from September, October's attacks, the VIX futures history and the calendar's - every day of them is in
this changelog (v1-v151): **12,149 lines to about 10,700**. 20 dispute records and 15 unread inputs retired
(`usdphp_disputed_13nov`, `houthi_khamis_injured_8dec`, `nvda_4dec_drop_pct`, `nvda_8dec_chg_pct`, `nvda_fall_streak_8dec`,
`nvda_10q_extra_days`, `us_umich_nov_below_feb_pct`, `psei_high_since_9dec`, `kospi_foreign_net_sell_9dec_bn`,
`us_claims_nov28_consensus`, `us_ppi_core_oct_mom`, `us_ppi_oct_mom_consensus`, `us_ppi_sep_yoy`,
`openai_rev_below_target_pct`, `kr_chip_majors_4dec_drop_pct`): inputs 635 to 645 net of this roll's. Notes in words:
monetary 356, inflation 393, growth 401, earnings 291 (from 362), valuation 276, volatility 334, geopolitics 411; US 408,
Europe 321, Asia 382, the Philippines 396. Macro tab 1,470 visible of 7,015; all tabs 6,472 visible of 44,458 (the Report
+135 visible: the five new calendar events; the Sources list +73, folded).

**Checks:** engine 271/271 (one rewritten: the January reads' range and count; one new: WTI's last trade on CME's
calendar); audit 323/323 (two tightened: the dispute-record age reads code without SOURCES; the read text drops comments);
page 31/31; the held-out re-run 20/20; mutants 106/106 - 104 in the full run, and the two it reported as no-ops (`m_dayref`, `m_rolekey`), whose target sentences went with the trims, retargeted (the Asia note's 10 Dec rise; the stress test's 5 Nov row) and run alone, both caught (one new: `m_srcdisp`).

**Rechecked:** every tab read on the rendered page - the setup line, the calendar, the what-ifs, the span readings, the
stress-test text, the fund slides' check line; Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header
and footer.

**Near limits:** none within two days. **Due before the next review:** the T-bill auction on 14 Dec and the new week's full
fund check; US PPI on 15 Dec; retail sales and the VIX's December future on 16 Dec; BSP and the ECB on 17 Dec, the BoJ on
18 Dec; the VIX strip's 30-day limit on 19 Dec; January WTI's last trade on 21 Dec; US PCE on 23 Dec (the inflation step
to 1.67); the Nasdaq Equity Income holdings list's 60 days and C's cap step on 30 Dec; February Brent's last trade on 31
Dec; the December jobs report on 8 Jan and CPI on 13 Jan; the Fed on 27 Jan; the owner's answer on geopolitics.

## 2026-12-10 — v151: full review after the Fed's 9 Dec hike - New York and the VIX to 9 Dec, Nvidia's 10-Q; every score held

The owner's instruction: "Do debugging. Do code review. Do sanity check. Do deep hunt and search for any errors to record
and rectify it. Do update and validate everything. Do house clean up. Do make the pages/tabs concise." Cut-off: Thursday
10 Dec, 02:21 UTC. **Closed since v150 (9 Dec, 15:33 UTC):** New York's and the VIX's 9 Dec sessions; **the Fed's
decision (9 Dec, 19:00 UTC)**; the Brent and WTI settles and the Treasury curve of 9 Dec (below: not carried); Nvidia's
10-Q; Japan's November corporate goods prices (10 Dec, 08:50 JST). **Not since:** Seoul, Tokyo and Manila on 10 Dec (open
at the cut-off); US November CPI (10 Dec, 13:30 UTC). Primary sites (ATRAM, uitf.com.ph, Cboe, the Treasury, FRED) refuse
connections here; read through search.

**Rolled (two sources each, each chaining from the prior close):**
- **The Fed, 9 Dec: +25bp to 4.00-4.25%, 12-0**, the second hike of 2026 and the one the monetary score assumed (the Fed's
  statement and implementation note; Advisor Perspectives; Business Upturn); interest on reserves 4.15% from 10 Dec. The
  December projections: the median 4.6% for the end of 2027 (4.1% in September), 4.1% for 2028 (3.9%), 3.6% for 2029
  (unchanged), the longer run 3.4% (3.2%) (the Fed's projections; stockanalysis.com; EconoTimes). FedWatch's December
  hike, at 100 from 10 Nov to 7 Dec, is resolved (`fed_hike_odds_dec_final`, in RESOLVED_ODDS). The next meeting is
  26-27 Jan (the Fed's revised 2027 calendar; ICBA; Bloomberg Government); FedWatch put a hike there at 64.8% (8 Dec, Saxo)
  and 67% (9 Dec, CBS News) before the decision - not alike, so neither is carried and the note quotes both.
- New York, 9 Dec: S&P 7,258.07 (+0.99, +0.01%), Nasdaq 24,063.38 (+37.28, +0.16%), Dow 50,735.17 (-3.63, -0.01%) (the AP,
  via the Toledo Blade; CNBC; Yahoo Finance; The Library), the S&P having fallen as much as about 1.4% on the projections
  before chip stocks led it back.
- The VIX, 9 Dec: 20.73 (-1.10, -5.04%) (MSN's and Investing.com's quotes; StockMarketWatch; Swingfolio). InsiderFinance's
  20.79 at 3:59pm ET recorded (`vix_disputed_9dec`).
- **Nvidia filed its delayed 10-Q on 9 Dec with no restatement**; it discloses SEC, Justice Department and Commerce
  investigations into matters related to Megaspeed (CNBC; the filing on EDGAR).
- Japan's November corporate goods prices +7.7% on the year, matching the year's high, against 7.2% expected; October
  revised to 7.4% from 7.1% (the BoJ; investingLive; PIQ Markets).
- **Not carried, recorded:** Brent's 9 Dec settle in four reads, none alike - $89.70 (the Nation), $90.10 (PrimeXBT),
  $90.41 (Trading Economics), $90.62 (Investing.com) (`brent_disputed_9dec`); WTI's $82.35 in one source
  (`wti_disputed_9dec`); Treasuries' 9 Dec in market closes only - the 2-year about 4.80, the 10-year 4.96 (TheStreet) and
  4.98 (Trading Economics) - the par rows not yet readable. Brent, WTI and the 2- and 10-year stay at 8 Dec.
- Calendar: the Fed's 9 Dec decision retired, its 27 Jan decision added. The BLS's 8 Jan jobs and 13 Jan CPI dates not
  added: one source (the BLS's 2027 schedule).
- Fund notices: none from ATRAM or the managers (searched 10 Dec). The weekly full check re-tried 10 Dec and still
  incomplete; each slide's line now reads "re-tried 9 and 10 Dec".

**Scores: all HELD** (DRIVER_PREV is v150's). Monetary 1.44: the hike was the score's assumption; its stated steps are
now a half-point, or the 2027 median raised above 4.6%, to 1.22, and the futures pricing no 2027 hike to 1.67. **A
judgement for the owner to see: the monetary three-year path holds at 2.11** (five-year 2.78) - the December path is
higher, but so is the longer-run rate it is measured against: the path sits over the new 3.4% by 1.2, 0.7 and 0.2 points,
against 0.9, 0.7 and 0.4 over 3.2% in September, about the same on average. Earnings 3.67 on the note's stated step (the
10-Q filed, no restatement); its next step: a restatement or a finding that changes reported numbers cuts it to 3.44.
Volatility 1.22: 9 Dec's 20.73 is the second close since the 7 Dec step, over 19.5 and under 28.18 - neither trigger.
Geopolitics held at 1.11, the owner's decision still pending. The gauge 2.25; the budget reading 2.93, a hold at 25%; A,
B and C unchanged. The driver readings (six months, year 1) re-read and re-dated 10 Dec; none moved. The held-out re-run
re-dated 10 Dec, none of its 20 recorded figures differing.

**Errors found, each recorded before it was fixed:**
1. **The page's setup line typed one meeting's words**: "The Fed held at" and "FedWatch has a hike by December at" - after
   the 9 Dec hike both would have misprinted. Found by the roll. The line now reads the decision's inputs
   (`fedverb`, `fedrange`, `fedheld`, `fedvote`, `fedmeet`, `oddsnext`, `oddsnextd`), and a new audit check holds the
   monetary note and summary to the decision as its inputs have it (planted by hand and seen to fail; mutant `m_fedverb`).
2. **The stress test's "Hawkish repricing" quoted the September dots for 2026**, a hike delivered on 9 Dec. It now models a
   hike beyond the December median for 2027 (4.6%).
3. **The monetary trigger "if a half-point became the base case"** was moot once the meeting was decided; restated against
   the next meeting and the 2027 median (above).
4. **The monetary note's "the hike the score assumed and FedWatch had priced" and the summary's "as priced"** were true of
   a hike only. Found by code review; each now sits in a branch on the move, and a hold was rendered from a copy of the
   engine to read both branches ("held at 4.00-4.25% on 9 Dec, 12-0, and its projections put the median at 4.6%...").
5. Found by the recheck pass: "4.6% at the end of 2027, from 4.1% in September, 4.1% in 2028" read as two Septembers (now
   "(4.1% in September)"); "after falling as much as about 1.4%" followed three indexes (now "the S&P having fallen").
6. **The register's rolled rows kept earlier reviews' sources in their source column** - the Fed funds row named the
   28 Oct statement, the projections row September's, the odds row ActionForex and IBTimes, the VIX row nine sources back
   to November - while each headline cell named this review's. Found by the deep hunt after v150 corrected only the
   "Last verified" cells; each source column now names the sources its headline uses.
7. Caught in the draft by the checks: two new inputs unread (`fed_sep_2028_prev`, `nvda_10q_due_extended`; now read in
   the path note and the filing-deadline branch); a script's pattern that missed the US year-1 line, which starts
   mid-line (nothing written until it matched).

**House cleanup and conciseness:** 23 inputs retired with the December meeting - every live December odds key, its
baselines and disputed reads (`fed_hike_odds_dec*`, `fed_50bp_odds_dec_*`), the September dots for 2026 and their
distribution (`fed_dot_2026`, `fed_dots_*`, `fed_dot_*_level`), the October decision's record (`fed_oct_*`) and Japan's
September prices and October consensus - against 23 added: inputs 635 to 635. The FedWatch history comment, about 150
lines of every read from 17 Sep, cut to a paragraph (this changelog, v59-v150, keeps it); the dot-plot distribution check
replaced by one on the December projections, the "in a day" check made an absence check, the next meeting's checks rewritten. Engine 292 lines
out, 223 in. Notes in words: monetary 386, inflation 392, growth 374, earnings 362, valuation 276, volatility 331,
geopolitics 398; US 381, Europe 321, Asia 402, the Philippines 380. Macro tab 1,489 visible of 7,067; all tabs 6,356
visible of 43,358 (the Sources list +25 entries, folded).

**Checks:** engine 270/270 (five rewritten or replaced for a decided meeting); audit 323/323 (one new: the decision as its inputs have
it); page 31/31; the held-out re-run 20/20; mutants 105/105 (one new: `m_fedverb`).

**Rechecked:** every tab scanned for the decision's stale words (the 2026 dots, "held at 3.75", "by December", "in a
day", "before the Fed"): only source titles and Asia's and Manila's 9 Dec closes, which did come before the decision. The
setup line, the monetary, earnings and US notes and the budget's span readings read through. Macro 6/6 · Funds 6/6 ·
Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:** none within two days; FedWatch's January reads (9 Dec) reach their five days on 14 Dec. **Due before the
next review:** US November CPI at 13:30 UTC today (the inflation step: core at 0.2% or less raises it to 1.56); Asia and
Manila on 10 Dec; Brent's 9 Dec settle and the Treasuries' 9 Dec par rows; the T-bill auction on 14 Dec and next week's
full fund check; the VIX's December future settles on 16 Dec; BSP and the ECB on 17 Dec, the BoJ on 18 Dec; the VIX
strip's 30-day limit on 19 Dec; the Nasdaq Equity Income holdings list's 60 days and C's cap step on 30 Dec; the Fed on
27 Jan; the owner's answer on geopolitics.

## 2026-12-09 — v150: full review - debugging, code review, sanity check and an error hunt; markets to 9 Dec (Asia, Manila) and 8 Dec (New York, the VIX, oil, Treasuries); every score held

The owner's instruction (sent twice): "Do debugging. Do code review. Do sanity check. Do deep hunt and search for any
errors to record and rectify it. Do update and validate everything. Do house clean up and make the pages/tabs concise."
Cut-off: Wednesday 9 Dec, 15:33 UTC. **Closed since v149 (8 Dec, 02:20 UTC):** Seoul and Tokyo on 8 and 9 Dec; Manila
and the peso on 9 Dec (**shut on 8 Dec, the Immaculate Conception**); New York, the VIX, the Brent and WTI settles and the
Treasury curve on 7 Dec (par rows) and 8 Dec. **Not since:** New York's 9 Dec session (open at the cut-off) and the Fed's
decision (19:00 UTC). Periodic items: the weekly full fund check, opened at v149, re-tried and still incomplete; Brent's
year-ago base is on its anniversary (8 Dec 2025); the VIX strip is overtaken and its December contract settles on 16 Dec -
a board was sought (below). Primary sites (ATRAM, uitf.com.ph, Cboe, the Treasury, FRED) refuse connections here; read
through search.

**Rolled (two sources each, each chaining from the prior close):**
- Seoul: 8 Dec 5,328.41 (+104.47, +2.00%) after opening 2.11% lower (SBS; Seoul Economic Daily; MoneyToday); 9 Dec
  5,260.88 (-67.53, -1.27%), chips down before the Fed, foreigners net sellers of 923.4bn won (Seoul Economic Daily; AD HOC
  News; the Korea Times). Business Upturn's 5,263.25 recorded. 7 Dec's 5,223.94 confirmed by the chain; its dispute retired.
- Tokyo: 8 Dec 60,012.33 (+388.97, +0.65%) (AD HOC News; FRED; BBN Times); 9 Dec **59,354.99 (-657.34, -1.10%) on
  Nikkei's own report, the index's publisher, and Radiocor** - the AP's 59,313.58, Business Upturn's 59,321.67, Trading
  Economics' 59,336 and Investing.com's 59,368 recorded (`nikkei_disputed_9dec`).
- Manila, 9 Dec: the PSEi 5,662.43 (+54.13, +0.97%), its highest close since 11 Nov (BusinessWorld; GMA; the Manila
  Bulletin; the Inquirer); the peso 64.14, 5.5 centavos stronger, off 7 Dec's record-low 64.195 (GMA; Globe Verge).
- New York, 8 Dec: S&P 7,257.08 (+34.54, +0.48%), Nasdaq 24,026.10 (+200.06, +0.84%), Dow 50,738.80 (+318.19, +0.63%) (the
  AP's table, via the Herald Review; CNBC; Portfolio Terminal; Swingfolio). Nvidia -0.8%, a fifth day, as the Justice
  Department unsealed an indictment over Megaspeed's diversion of Nvidia servers to China; Nvidia is not charged and
  received subpoenas as a witness (Yahoo Finance; NBC News; Al Jazeera). Its 10-Q was not reported filed by the cut-off.
- **The VIX's 7 Dec close SETTLED at 23.26** (+7.34%) - Nacionale, Macrotrends' Cboe history, Saxo and StockMarketWatch
  agree, and 8 Dec's reported -1.43 chains from it; TheStreet's 23.25 and AD HOC News' 23.45 stay as prints. 8 Dec 21.83
  (-6.15%) (AD HOC News; CNBC's and Investing.com's quotes); Beinsure's 21.54 recorded.
- The VIX futures board of 8 Dec in two reads, both in contango but not alike (December 20.90-21.70, January 22.00-22.02:
  Beinsure; Saxo) - not re-quoted; the 19 Nov strip stays, flagged overtaken, its December contract settling 16 Dec.
- February Brent $90.75 (+$0.86, +0.96%), January WTI $82.29 (+$0.70, +0.86%) (The Circuitry; SunSirs; Newsquawk). Brent
  +45.22% y/y on the anniversary of its 8 Dec 2025 base.
- Treasuries on the par curve: the 10-year 5.01% on 7 and 8 Dec, flat since 4 Dec (FRED's DGS10; the Fed Gazette; Forbes);
  the 2-year 4.79% (7 Dec) and 4.83% (8 Dec) (FRED's DGS2; Forbes; FRED's 10-2 spread, 0.22 and 0.18); the 30-year 5.37% on
  7 Dec (the par row via Kalshi; Forbes), its 8 Dec 5.38 in one par source (`ust_30y_disputed_8dec`). v149's 7 Dec
  market-close records retired, the session now carried on the par basis.
- Releases: China's November CPI +0.6% (as expected) and PPI +5.3% (from 5.7%, against 5.2%) (Xinhua; China Daily);
  China's November exports +30.2% (30.5% expected), imports +41.8% (the AP; Global Times; MLQ); Philippine unemployment
  5.7% in October, a three-month high, from 5.4% (PSA, via BusinessWorld, BusinessMirror and Rappler); the EIA's
  December STEO: Brent about $85 in 2027, $77 by its fourth quarter, stocks building 3.4 mb/d in the first half (Oil & Gas
  Journal; Engine) - the table figure was not readable, so the headline's precision is carried (`eia_brent_2027` 85).
- The Gulf: on 7 Dec a projectile struck the Qatari LNG carrier Umm Slal in the Strait (Qatar blamed Iran; Iran said a
  mine); on 8 Dec a Houthi drone hit a Saudi gas facility at Khamis Mushait, four hurt, the plant still running; CENTCOM
  disabled a tanker leaving an Iranian port (166 vessels redirected since July); the US sanctioned an Iranian oil
  shipping network. No export terminal shut. IMF PortWatch: 2 transits on 6 Dec against an 85 baseline (IBTimes;
  straits.live), from 3 on 29 Nov.
- Not carried: FactSet's landing page shows the forward P/E at 17.5x (five- and ten-year averages 19.7x and 19.1x) in an
  undated edition, one source; FedWatch stays at 7 Dec's read (no 8 Dec read in two sources).
- Fund notices: none from ATRAM or the managers (searched 9 Dec). The weekly full check stays incomplete (ATRAM's pages and
  uitf.com.ph unreadable); its line on each slide now reads "This week's full check (8 Dec, re-tried 9 Dec)".

**Scores: all HELD** (DRIVER_PREV is v149's, volatility 1.22). Volatility: 8 Dec's 21.83, the first close since the 7 Dec
step, is over 19.5 and under 28.18 - neither trigger. Earnings: the indictment does not charge Nvidia and restates no
number; the 10-Q trigger is due today. Geopolitics: the carrier and the gas plant shut no export terminal; the owner's
decision still pending. The gauge 2.25; the budget reading 2.93, a hold at 25%; A, B and C unchanged. The driver readings
(six months, year 1) re-read and re-dated 9 Dec; none moved. The held-out re-run re-dated 9 Dec, none of its 20 recorded
figures differing.

**Errors found, each recorded before it was fixed:**
1. **The house-cleanup check counted a comment as a read.** It counted a key's name anywhere in the engine's text, so a key
   named only in its own explanatory comment ("another print (nikkei_disputed_24nov)") passed: 29 dispute records back to
   23 Sep and an expired contract's last settle (`wti_dec_final`) sat in the payload. The audit now reads the engine with its
   comments stripped, exempts dispute records by their pattern, and a new check keeps an unread dispute record to two weeks
   before the data date. **20 records and `wti_dec_final` retired.** Both checks planted by hand and seen to fail; mutant
   `m_commentread`.
2. **Six fund records said "this review" for findings of 10 Nov, 16 Nov and 1 Dec** - "TRUST FEE DISPUTED, found at this
   review" (Asia Equity), "FOUND AT THIS REVIEW: a 22 Oct notice" (Global Technology), "refreshed to 31 Oct 2026 at this
   review" (Nasdaq Equity Income), and three more - printed on every slide since as if new. Each now names its day; a new
   audit check fails on "this review" in a fund record or fee note (mutant `m_thisrev`).
3. **The peso sentence would have printed the record twice** - with the prior close the record itself ("after 64.195 on
   7 Dec; the record close is 64.195 of 7 Dec"). Found by code review before it printed; a third branch names the record once.
4. **The volatility year-1 reading printed "a November's sell-off"**: a conditional's shared article suited only the "in
   correction" branch. Fixed in the branch.
5. **The register's FedWatch row still read "100.0% on 2 Dec"** (v140) while the page carried the 4 and 7 Dec reads, and
   the rolled rows' "Last verified" cells still read 21 Nov. Both corrected on every row this review rolls.
6. **The unsettled-close counter typed its specifics into a general loop** (v149's `_VIX_UNSET_TXT`: three reads and three
   source names, whatever the day). Retired with 7 Dec's settlement; the note now reads the closes since the step, and an
   engine check holds the score to them (1.22 until a close under 19.5, 1.44; one above 28.18, 1.0).
7. Found by the recheck pass: "5.08% on 3 Dec, the high since" (now "its December high", read from the series); "that day's
   VIX3M", which pointed at 8 Dec once 8 Dec's board was quoted before it (now "19 Nov's"); the Asia note's "after the KOSPI
   had fallen 5.01% on 4 Dec", which skipped 7 Dec; the peso sentence's order; the KOSPI's "7003.74" and the US note's index
   levels without thousands separators; the EIA's December stock build credited to the November outlook's sources, and its
   Hormuz path unlabelled (now "the EIA's November outlook").
8. The 10-year sentence listed 1, 2 and 3 Dec and then the latest: on 8 Dec it would have skipped 4 and 7 Dec. A flat run
   is now said once, read from the series ("as at every close since 4 Dec").
9. Caught in the draft by the checks: an f-string splice (SyntaxError), a lost f-string prefix (the placeholder check), a
   summary's bare "7" (the summary-figure check), three duplicate source URLs.

**House cleanup and conciseness:** 21 dispute records and inputs retired as above, and 12 more the rewritten notes no longer
read (`ph_gdp_9m`, `ph_gdp_target_lo/hi`, `centcom_turned_back`, `ukmto_fujairah_nm_5dec`, `irgc_tankers_claimed_5dec`,
`vix_futs_1dec_one_source`, `us_conf_board_nov`, `china_gdp_q3`, `china_gdp_q3_consensus`, `bok_rate`, `bok_rate_prev`),
and those the roll superseded (China's September prices and October consensus, 7 Dec's dispute records, the peso's 7 Dec
range, `psei_4dec`): inputs 656 to 635, net of this roll's new ones. The AS_OF and REVIEW_DATE comments, a history of
every review back to v123, cut to this review's (the changelog keeps them); the date-keyed notes pruned to 8-9 Dec. Notes
trimmed to the ~400-word budget: Asia 448 to 402 (China's PMI and Q3 GDP, the BoK's hike), the US 418 to 393 (the consumer
surveys), geopolitics 418 to 398 (the F-16, CENTCOM's count); the earnings and geopolitics summaries from 117 and 103 words
to 70 and 71. Macro tab 1,560 words visible after the roll to 1,481; all tabs 6,360 visible of 42,892 (the Sources list +64 entries,
folded). The harness's bytecode cache removed.

**Checks:** engine 270/270; audit 322/322 (two new: comment-only reads, dispute-record age; one new: undated findings);
page 31/31; the held-out re-run 20/20; mutants 104/104 (two new: `m_commentread`, `m_thisrev`; `m_orphlist` now caught by the dispute-record age check).

**Rechecked:** Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:** none within two days. **Due before the next review:** the Fed at 19:00 UTC today and Nvidia's 10-Q by
today (the earnings trigger: not filed, or restated, cuts it to 3.44); US November CPI and Japan's November corporate goods
prices on 10 Dec; the T-bill auction on 14 Dec and next week's full fund check; the VIX's December future settles on 16 Dec;
BSP and the ECB on 17 Dec, the BoJ on 18 Dec; the VIX strip's 30-day limit on 19 Dec; the Nasdaq Equity Income holdings
list's 60 days and C's cap step on 30 Dec; the owner's answer on geopolitics.

## 2026-12-08 — v149: the review to 8 Dec - every market at 7 Dec but the VIX and Treasuries; volatility CUT to 1.22

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Tuesday 8 Dec, 02:20 UTC
(Seoul and Tokyo open on 8 Dec, not closed). **Closed since v148 (6 Dec, 15:51 UTC):** Seoul, Tokyo, Manila and the peso
on 7 Dec; New York, the VIX and the Brent and WTI settles of 7 Dec; Manila's 7 Dec T-bill auction; Japan's revised
third-quarter GDP (8 Dec, 08:50 JST). No market holiday. Periodic items: **the weekly full fund check fell due and could
not be completed** (below); Brent's year-ago base re-anchored; no expiry (the December VIX future settles on 16 Dec).

**Rolled (two sources each, each chaining from the prior close):**
- Seoul and Tokyo, 7 Dec: the KOSPI 5,223.94 (-17.61, -0.34%) after swinging over 200 points, chips down (SBS; Seoul
  Economic Daily; FnNews; 5,229.62 recorded, `kospi_disputed_7dec`); the Nikkei 59,623.36 (-321.37, -0.54%) (AD HOC News;
  TradingKey; 59,645.76 and 59,675 recorded, `nikkei_disputed_7dec`).
- Manila, 7 Dec: the PSEi 5,608.30 (+63.62, +1.15%) on bargain hunting (the Inquirer; Philstar; The Financial District;
  5,560 recorded); **the peso a record-low close at 64.195**, 14 centavos weaker, past the 64.17 of 27 Oct (the Tribune;
  the Filipino Times; astig.ph); T-bills 6.548 / 6.730 / 6.958%, every tenor lower (BusinessWorld; BusinessMirror;
  Context.ph).
- New York, 7 Dec: S&P 7,222.54 (-74.53, -1.02%), Nasdaq 23,826.04 (-360.74, -1.49%), Dow 50,420.61 (-340.18, -0.67%)
  (the AP's table, via the Seattle Times and KRMG; Swingfolio; StockMarketWatch; 24/7 Wall St.'s 7,218.43 recorded).
  Nvidia fell again on a reported US probe into a former Megaspeed executive and a shareholder suit over Jensen Huang's
  reinstatement (Forbes; Decrypt; finviz); Tesla after it ended merger talks with SpaceX.
- **The VIX's 7 Dec close is NOT carried:** 23.25, 23.26 and 23.45 in three reads, none alike (TheStreet; StockMarketWatch;
  AD HOC News; `vix_disputed_7dec`). 4 Dec's 21.67 stays the latest.
- February Brent $89.89 (-$1.74, -1.90%), January WTI $81.59 (-$1.56, -1.88%) (The Circuitry; Rigzone; EnergyNow). Brent's
  year-ago base re-anchored to 8 Dec 2025's $62.49: +43.85% y/y.
- Treasuries: **the 30-year's 4 Dec row SETTLED at 5.37%** (the Treasury's table; the Fed's H.15 of 7 Dec) and
  `ust_30y_disputed_4dec` retired; the curve stays at 4 Dec (2-year 4.79%, 10-year 5.01%). 7 Dec's are market closes only
  (the 10-year 5.00-5.04% in four reads), recorded as `ust_{2y,10y,30y}_disputed_7dec`.
- FedWatch: a 9 Dec hike 100.0% on 7 Dec, a half-point 6.4% (CNBC; Wisevoter).
- Japan's third quarter revised to a 0.8% annualised contraction from 0.1% (Reuters, via Nikkei Asia; FXStreet).
- The Gulf, 7 Dec: UKMTO reported a tanker struck by an unknown projectile inside the Strait, the IRGC claimed more mine
  strikes, a US F-16 was lost near Hormuz, and Iran's nuclear chief said the supreme leader has not authorised talks (Gulf
  News; the Khaleej Times; RFE/RL; The New Arab). No terminal was reported shut; oil fell as returning Gulf supply
  outweighed the attacks.
- Nvidia's 10-Q: the five extra days end on 9 Dec (`nvda_10q_due_extended`); not yet filed at the cut-off.

**Scores:** DRIVER_PREV is v148's published scores.
- **Volatility CUT to 1.22 from 1.44, on the step v148's note set** (two closes running back over the 19.5 long run): 4 Dec's
  21.67 is the first, and 7 Dec's, uncarried, is over 19.5 in every read - the trigger asks only the side, which every
  source agrees on. The engine counts an unsettled day only when every read is over the long run and only after an unbroken
  run in the series (`_VIX_UNSETTLED`); mixed reads stop the count. The note and summary say the level is not carried and why
  the step is taken. Next: a close back under 19.5 raises it to 1.44; one above 28.18 cuts it to 1.0. It moves the headline
  gauge only: **2.25**, from 2.28.
- **Earnings HELD at 3.67:** the reported probe and the suit are about governance; the trigger (the 10-Q not filed by 9 Dec, or a
  restatement, cuts it to 3.44) is not yet met.
- **Geopolitics HELD at 1.11, the owner's decision still pending.** Monetary, inflation, growth and valuation held; the
  growth note adds Japan's revision.
- The budget reading 2.93, a hold at 25%; A, B and C unchanged (nothing that moved feeds a forecast). The driver readings
  (six months, year 1) re-read and re-dated 8 Dec; none moved. The held-out re-run re-dated 8 Dec, none of its 20 recorded
  figures differing.

**The weekly full fund check (due at the first review from 7 Dec) could not be completed.** Covered: ATRAM's and each
manager's notices (none new), the trust fee on listing pages for Global Technology, Global Equity Opportunity and Global
Dividend (1.50%, one source each), the holdings lists (nothing newer in two sources), the payers' rates (6 Dec), J.P.
Morgan's 2027 assumptions (unchanged). Not re-done: ATRAM's own fund pages (not readable), the target share classes and
charges, and the 1-year test (uitf.com.ph blocked). TARGET_CHECK_FIRST stays 16 Nov; each fund's record says what was not
re-done (`TARGET_CHECK_WEEK_GAP`).

**Errors found, each recorded before it was fixed:**
1. **The T-bill sentence ended ", ending the run"** in the monetary and Philippines notes: true of 1 Dec's auction, the first
   lower after the 14 weeks, and false of 7 Dec's. It now reads the auction's own moves (", every tenor lower" when every
   tenor fell). A roll's word in a fixed line again (v148's trap).
2. **The peso sentence called the prior close "its weakest since the record"**, a level word that a record close makes false.
   It now reads the record keys: a record close says so and names the one it passed; otherwise it names the record.
3. Found by the recheck pass: **the earnings summary**, the Macro tab's visible line, led with 4 Dec alone; it now adds 7
   Dec's fall. **The US note's "Inflation is:"** dangled since v145 turned its partner, "The economy is not the problem", into
   "The economy is mixed"; it now reads "Inflation is the problem:". **The Nvidia probe was attributed to the FBI** in three
   places, a detail the sources' headlines do not carry (the DOJ, Forbes; "a US investigation", finviz); it now reads "US
   authorities".
4. Caught in the draft by the engine: inserting the 7 Dec Gulf comment swallowed `kr_chip_majors_4dec_drop_pct` into the
   comment (a KeyError); restored to its own line.
5. **The mutant `m_dayref` was MISSED (101/102), and it found a blind spot.** Retargeted to the Asia note's 4 Dec falls,
   it planted "On 3 Dec" beside 4 Dec's 5.01% and no check failed: the audit's day-key check reads only sentences that
   name the series, and the roll had written "On 4 Dec they had fallen 5.01% and 2.70%" (and "Seoul fell", "sent Seoul
   down" in the earnings note and summary). The three sentences now name the KOSPI and the Nikkei, so the check reads
   them (11 quotes), and the mutant is caught on the re-run. The rewording made `m_rolekey` a NO-OP (it planted into
   "Seoul fell"); retargeted to "the KOSPI fell", and caught.
- Trimmed to the word budget: the Philippines note to 396 words (the pandemic aside, BSP's intervention line and the 20 Nov
  PSEi clause to here), inflation to 387 (September's PCE, CPI and the PPI revision to here).
- Retired with the roll (nothing reads them): `us_cpi_core`, `us_pce_mom_sep`, `us_core_pce_mom_sep`, `china_svc_pmi_oct`,
  `jp_svc_pmi_oct`, `psei_20nov`, `psei_low_since`, `nikkei_3dec`, `nikkei_round_level_4dec`, `kospi_3dec`,
  `kospi_4dec_high`, `kospi_round_level_3dec`, `softbank_4dec_drop_pct`; the date-keyed notes pruned to 7 Dec.

**Checks:** engine 270/270; audit 320/320 (after the first commit, run against v148 as its baseline, `BASELINE_REF=1ea14be`); page 31/31, and the live copy 31/31 with its payload matching; the held-out re-run 20/20; mutants 102/102 on the last re-run (101/102 before the two fixes above).

**Rechecked:** Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer.

**Near limits:** the VIX's and the Treasuries' 4 Dec closes reach their 5-day limit at a data date of 9 Dec, so the next review must carry newer closes or record why. **Due before the next review:** Seoul, Tokyo and Manila on 8 Dec; the VIX's 7 Dec close
settled or kept recorded; the Treasuries' 7 Dec par rows; Nvidia's 10-Q by 9 Dec (the earnings trigger); the Fed on 9 Dec;
US November CPI on 10 Dec (inflation's trigger: core 0.2% or less raises it to 1.56); BSP and the ECB on 17 Dec, the BoJ on
18 Dec; the weekly full fund check, still open; the VIX strip (19 Nov) reaches its 30-day limit on 19 Dec; the NEI holdings
list (31 Oct) reaches 60 days and C's cap steps down on 30 Dec; the owner's answer on geopolitics.

## 2026-12-06 — v148: the review to 6 Dec - New York, the VIX, oil and Treasuries to 4 Dec; every score held

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Sunday 6 Dec, 15:51 UTC.
**Closed since v145 (4 Dec, 16:10 UTC):** New York's 4 Dec session, the VIX's and the Brent and WTI settles of 4 Dec,
the Treasury curve's 3 and 4 Dec rows. **Not since:** Asia (weekend; Seoul and Tokyo reopen about 00:00-06:30 UTC on
7 Dec, Manila about 01:30). No market holiday. Periodic items: none due (the weekly full fund check falls on the first
review from 7 Dec; no expiry - the December VIX future settles on 16 Dec, WTI's January contract in mid-December; the
31 Oct holdings list reaches 60 days and C's cap steps down on 30 Dec). No release in the families tracked fell between
the cut-offs; FactSet's 4 Dec edition was not found (the 20 Nov one, 17.1x, stays in one source).

**Rolled (two sources each, each chaining from the prior close):**
- New York, 4 Dec: S&P 7,297.07 (-108.91, -1.47%), Nasdaq 24,186.78 (-586.24, -2.37%), Dow 50,760.79 (-396.08,
  -0.77%), Nvidia -7.8% to $138.81 after it said it would delay its 10-Q while it reviews senior managers' unreported
  relationships, Jensen Huang's among them, taking the five extra days the SEC allows (the AP's table, via STL.News;
  Portfolio Terminal; the Eastern Herald; Forbes; Business Standard; Swingfolio). Over the week, on the 27 Nov keys,
  -0.01%, +0.24% and -0.03% (Portfolio Terminal agrees).
- VIX 21.67 (+3.21, +17.39%), the first close over the 19.5 long run since 30 Nov (Fidelity's and Yahoo Finance's quotes;
  Globicus' 21.7); AD HOC News' 19.99 recorded (`vix_disputed_4dec`).
- February Brent $91.63 (-$1.31, -1.41%), January WTI $83.15 (-$1.21, -1.43%) (EnergyNow; The Circuitry). Brent y/y
  46.73% on the 2 Dec 2025 base, two days from the anniversary.
- Treasuries on the par curve: the 10-year 5.08% on 3 Dec (24/7 Wall St.; treasurycalculator.com) - **v145's 3 Dec
  dispute (5.06/5.08/5.10) SETTLED and its record retired** - and 5.01% on 4 Dec (ETF Trends; StockMarketWatch); the
  2-year 4.79% on 4 Dec from 4.86%. The 30-year stays at 1 Dec's 5.41%: its 3 and 4 Dec rows (5.42, 5.37) are in the
  Treasury's table only, by search (`ust_30y_disputed_3dec`, `ust_30y_disputed_4dec`).
- FedWatch: a hike by 9 Dec still 100.0% on 4 Dec's close; the Motley Fool's half-point 4.4% (5 Dec) joins the 7.4-13%
  range.
- The Gulf, after the close: on 5 Dec UKMTO reported a tanker struck by a projectile 18 nautical miles east of Fujairah,
  its fire out and its crew safe (Reuters, via gCaptain; Middle East Eye), as the IRGC claimed five tankers caught fire
  (Al Jazeera; Gulf News); on 6 Dec Iran's navy claimed another mine strike, and Iran's foreign minister met Saudi
  Arabia's (the Times of Israel). No terminal was reported shut. PortWatch has nothing after 29 Nov.
- Fund notices: none from ATRAM or the target managers (searched 6 Dec).

**Scores: all HELD.** DRIVER_PREV is v147's published scores (growth 2.33).
- **Volatility HELD at 1.44:** 4 Dec's 21.67 is the first close back over 19.5 since 1 Dec's step - one of the two the
  step back to 1.22 needs. The budget's VIX guard is no longer clear.
- **Earnings HELD at 3.67:** Nvidia's delayed filing is about how the company is run, not its reported numbers. Written
  as its next step: the 10-Q not filed inside the five extra days, or the quarter restated, cuts it to 3.44.
- **Geopolitics HELD at 1.11, the owner's decision still pending:** the weekend's strike off Fujairah shut no terminal
  and is in no price yet.
- **Growth HELD at 2.33**, where v145 cut it; monetary, inflation and valuation held (no new FactSet reading; the S&P's
  fall puts the multiple near 17.6x on FactSet's 12 Nov earnings).
- The headline gauge 2.28; the budget reading 2.93, a hold at 25%, both raise guards failing. A, B and C unchanged:
  nothing that moved feeds a forecast (the VIX's level sets no fund's volatility; the strip does).
- The driver readings (six months, year 1) re-read and re-dated 6 Dec; none moved.

**Errors found, each recorded before it was fixed:**
1. **The volatility note had no wording for one close over the long run.** It branched on "every close under 19.5" and
   "the score has stepped"; 4 Dec's close would have printed "a close under 19.5 would take it to 1.44" beside a score of
   1.44. It now counts the closes over the long run since 1 Dec's step (`_VIX_ABOVE`) and words 0, 1 and 2+; an engine
   check holds the score to the trigger (two closes take it to 1.22).
2. **The Report's Brent line said "before February took over as front month"** of December's 30 Oct high, skipping
   January, the front month from 31 Oct to 30 Nov - wrong since v140. It now says the high is another contract's, so no
   distance from it is quoted.
3. Caught by the audit in the draft: the US summary said payrolls fell by 6,000 and the note did not; the 4 Dec reason
   now says it. The geopolitics note grew to 419 words and was trimmed to 378.
- Retired with the roll: the 3 Dec US and VIX reasons and the US summary (date-keyed), `dow_win_streak_3dec`, the US
  jobs report from the calendar (New York's 4 Dec session is carried), the earnings note's 20-23 Nov sessions (two weeks
  old; the history comment keeps them).

4. The mutant `m_dayref` became a NO-OP when the earnings note's 23 Nov sentence was retired; retargeted to the Asia
   note's 3 Dec KOSPI and Nikkei moves, and caught.

**Checks:** engine 270/270; audit 320/320 before the first commit (319 after it: the last-review-scores check runs only
while the notes differ from HEAD); page 31/31; the held-out re-run 20/20, none of its recorded figures differing,
re-dated 6 Dec; mutants 102/102.

**Rechecked:** Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer. Over the ~400-word
budget, untouched by this roll: Asia 425 words, the Philippines 441, inflation 424 - for the next roll of each.

**Near limits:** the 30-year's 1 Dec close reaches its 5-day limit at a data date of 6 Dec, so the next review must roll it
or record why. **Due before the next review:** Seoul, Tokyo, Manila and the peso on 7 Dec; the weekly full fund check
(first review from 7 Dec; it re-dates TARGET_CHECK_FIRST, still 16 Nov); Nvidia's 10-Q inside its five extra days (the
earnings trigger); the Fed on 9 Dec; US November CPI on 10 Dec (inflation's trigger: core 0.2% or less raises it to
1.56); BSP and the ECB on 17 Dec, the BoJ on 18 Dec; a FactSet edition in two sources; the owner's answer on geopolitics.

## 2026-12-06 — v147: the review command's recheck pass; the first pass finds four errors

The owner's instruction: "Upadate ATRAM review in monitoring/REVIEW_COMMAND.md command prompt that covers and recheck
everything in the pages/tabs". No data rolled: the data date stays 4 Dec, the review date 4 Dec.

**The command (monitoring/REVIEW_COMMAND.md):**
- A **recheck pass** in step 10, after the last rebuild and before the mutants: the section map walked row by row on the
  rendered page at phone width, light and dark, every fold open; each row's check against the payload and sources, every
  sentence's figures, dates and comparisons against the figures beside them and the other tabs, stale and typed words.
  The run sheet gains it as item 5; a rule change ends with it; the report gives a "Rechecked" tally per tab.
- Step 2's weekly check re-reads the slides' role and look-through lines against the targets' documents; step 9 makes
  words typed in the page's script claims; the map's Fund slides, Look-through and Budget rows say so.
- The map states its counts (30 sections: Macro 6, Funds 6, Portfolios 7, Budget 6, Report 5).

**Checks added:**
- Page (31): the map's shape - each id under the tab it is on, every section holding a mapped id, the counts the page's;
  each fund slide's role line, and the Report's Global Technology heading, claim a superlative only where the payload
  bears it out. Each planted by hand and seen to fail: a typed superlative, an id under the wrong tab, a count off, an
  unmapped section.
- Audit (319): no engine line prints a market's latest move beside a typed day without that market's own date - a scan
  of the source. Planted (the old earnings line) and seen to fail; mutant `m_rolekey` plants it, through a new hook that
  lets a mutant edit the copied engine source (`__engine_sub__`).
- Engine (269): the 4 Dec day keys equal the latest while 4 Dec is the latest.

**Errors found by the first recheck pass, each recorded before it was fixed:**
1. **Global Technology's slide role said "at the deepest drawdown"** - false since Global Consumer Trends (−82.1% to its
   −58.2%) joined on 22 Oct, the day the Report's heading was bound to the data and the slide's typed line was missed.
   The role lines now read the payload (Asia Equity's "cheapest earnings on the sheet" too: 10.5x against 15.4x, 18.3x
   and 22.4x, true).
2. **The Report's Global Technology heading** said "the most rate-sensitive" whenever another fund was deeper, untested.
   True (its rates tilt, −0.19, is the most negative); now tested.
3. **The earnings note printed Seoul's and Tokyo's latest moves beside "On 4 Dec"** - right today, wrong after the next
   roll. Now `kospi_4dec_chg_pct` (−5.01) and `nikkei_4dec_chg_pct` (−2.70).
4. **The earnings summary** - the Macro tab's visible line - led with 20-23 Nov's sessions; rewritten to the case now
   (growth blended at 30.2%, Nvidia's quarter, and 4 Dec's OpenAI report and the falls in Seoul and Tokyo). No score moved.
- Retired: Global Allocation's look-through line "The most diversified single fund on the list", a superlative nothing
  measures.
- Noted, not an error: the Budget tab's years 2-3 driver column keeps a third decimal (2.445) by design (v119), where the
  Portfolios tab rounds it (2.45); the map's Budget row now says so.

**Rechecked:** Macro 6/6 · Funds 6/6 · Portfolios 7/7 · Budget 6/6 · Report 5/5 · header and footer. No forecast, pick,
budget, payout or score moved. **Still due before the next review** (v145's list, unchanged): New York's 4 Dec close,
the VIX and the oil settles; the 2- and 30-year Treasuries (at 1 Dec; their limit is 6 Dec); the weekly full fund check
(first review from 7 Dec); the Fed on 9 Dec, US CPI on 10 Dec, BSP and the ECB on 17 Dec; the owner's answer on
geopolitics.

## 2026-12-06 — v146: the Funds tab sets each fund's payout, last 12 months against the next 12

The owner's instruction: "Update the funds with 12months ttm vs 12months forward", then "Funds tab". The Portfolios tab
already set each portfolio's last 12 months against its next 12 (v130); the Funds tab showed no payout at all.

**Added:**
- A Payout section on the Funds tab, after Side by side (`fpay`, `fpaynote`, `fpaysrc`): each paying fund's last 12
  months against its next 12 at the latest rate, on ₱1,000,000, with the change - Nasdaq Equity Income ~11.4% (₱114,000)
  → ~12.4% (₱124,000), +1.0pp; Global Dividend ~2.3% → ~2.4%, +0.1pp; Asian Multi-Asset Income ~6.0% → ~6.0%; Asia
  Equity ~2.7%, no forward rate found - and one row naming the seven that pay nothing out. The note says the rates are
  the target funds', dated 23 Nov, not guaranteed, and inside each net CAGR; the sources fold under it.
- Each fund slide: a line "Payout, last → next 12m" (e.g. "Monthly · ~11.4% → ~12.4%"; "None").
- The engine carries each fund's pesos at both rates and the change (`per_1m`, `fwd_per_1m`, `fwd_change_pp`).

**The rates, re-searched 6 Dec:** nothing newer with two sources, so the record keeps its 23 Nov date (re-dated only
when re-read). Nasdaq Equity Income's November payout, USD 0.2751 a unit (ex 12 Nov, paid 27 Nov), is now in two
sources (Dividend Registry, TipRanks), but no new annualised rate is; Asia Equity's target still shows no forward rate;
no Fidelity factsheet newer than 30 Sep was found. No forecast, pick, budget or portfolio payout moved.

**Checks:** engine 268 (each fund's versus re-derives); audit 318 (the same, independently); page 29 (the table, the
non-payer row, every slide's line and the note's date against the payload); planted errors 101/101 (a fund's change and
its forward pesos). The review command's step 3, payout clock and section map (30 sections) cover the new section.

## 2026-12-04 — v145: the review to 4 Dec - Growth cut to 2.33 on November's payrolls; geopolitics held pending the owner

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Friday 4 Dec, 16:10 UTC.
**Closed since v143:** New York's, the VIX's and the Brent and WTI settles of 3 Dec; Seoul's, Tokyo's and Manila's 4 Dec
sessions and the peso's; Philippine November inflation (01:00 UTC) and the US payrolls (13:30 UTC). **Not yet:** New
York's 4 Dec session (open), the oil settles of 4 Dec. No market holiday. Periodic items: none due (the weekly fund check
falls on the first review from 7 Dec; no expiry; the 31 Oct holdings list reaches 60 days on 30 Dec; C's cap on 30 Dec).

**Rolled (two sources each, each chaining from the prior close):**
- New York, 3 Dec: S&P 7,405.98 (+0.06%), Nasdaq 24,773.02 (+0.34%), Dow 51,156.87 (-0.20%), ending a seven-session
  streak, the chipmakers and cybersecurity names rallying while Nvidia's chief executive testified to the Senate.
- VIX 18.46 on 3 Dec (+0.44%), a third close under 19.5; the Weekend Spread's 18.40 recorded.
- Brent $92.94 (-$2.39, -2.5%) and WTI $84.36 (-$2.63, -3.02%) on 3 Dec, record US output and a 3.3m-barrel build
  outweighing the Gulf attacks. Brent y/y 48.82% on the 2 Dec 2025 settle.
- The 10-year to 2 Dec at 5.07% - FRED's DGS10 (the H.15) and StreetStats agree, settling v140's 2 Dec dispute; the 2-
  and 30-year stay at 1 Dec (their 2 Dec figures are market closes; disputes recorded); 3 Dec's 10-year reads 5.06-5.10.
- FedWatch, 4 Dec, after the payrolls: a hike by 9 Dec at 100.0% in two reads that split it 92.6/7.4 and 88/13.
- Seoul and Tokyo, 4 Dec: KOSPI 5,241.55 (-5.01%, a sell-side sidecar) and Nikkei 59,944.73 (-2.70%) after the Wall
  Street Journal reported OpenAI's November revenue about 20% under its own target; TradingKey's 5,241.52 recorded.
- Manila, 4 Dec: PSEi 5,544.68 (-1.74%); the peso 64.055, 9.3 centavos stronger, ending five straight falls.
- PortWatch: 3 transits on 29 Nov (its clock had two days left).
- **Releases:** US November payrolls -6,000 (80,000-86,000 expected), September revised to 3,000 and October to
  144,000, unemployment 4.0% from 4.1% on a shrinking labour force, earnings +3.0% y/y; ISM services 55.8, new orders
  61.9, employment 48.9, prices 68.5; claims 181,000, the fewest since 1969; Philippine November inflation 7.4% from 7.8%
  (BSP's range 7.2-8.2%, a poll's 7.6%), core 5.4%, transport 16.1%.

**Scores:**
- **Growth CUT 2.44 -> 2.33**: the reason for its 3 Oct cut (September's payrolls) back, stronger - November -6,000
  and 78,000 revised away. The same step it was raised by on 6 Nov, not more: claims at a 1969 low and services orders
  rising say hiring has stalled, not turned. Next written: December's payrolls beating, or November's revised into a
  gain, restores 2.44; a second fall takes it to 2.22. Effect: the headline gauge 2.29 -> 2.28; growth tilts no forecast,
  so no fund, portfolio or budget figure moves.
- **Geopolitics HELD at 1.11, the owner's decision asked:** the New York Times (2 Dec, citing US officials) reports
  Iranian drones and missiles hit at least 15 ships leaving the Strait under US escort in late November; the Pentagon
  disputes it. Confirmed, that is the note's "clash with the convoy" trigger - but its step lands on 1.0, the floor, which
  the floor rule keeps for a full closure while the stress test models one at $130. The trigger as written since v136
  ("takes it to 1.0") collided with that rule; the note now says the step is the owner's.
- Inflation HELD at 1.44 (oil's fall now reaches Manila's and the euro area's indexes, not yet the US core); a stated step
  added: a US November core CPI (10 Dec) of 0.2% or less raises it to 1.56. Volatility, monetary, earnings and valuation
  HELD (FactSet: nothing newer than 17.1x, one source; the 18.3x trigger not met).
- The budget gauge's readings re-read and re-dated (4 Dec); none moved: 2.93, hold at 25%. A, B and C, their payouts and
  the budget are v144's.

**Errors found and fixed:**
- The volatility summary said "its lowest close since 12 Nov" - 1 Dec's - beside 2 Dec's and 3 Dec's closes, false for
  both. Removed; the day's reason is date-keyed.
- Superseded prints in the readings: inflation's six-month reading on October's Philippine CPI and September's PCE;
  growth's on the first Q3 estimate (3.4%; 4.3% since) and China's October PMI; growth's year-1 on 14 Nov's claims;
  Europe's on the October composite; the Philippines' on October's CPI. All moved to the newest.
- The inflation note said oil's fall "has not yet reached a price index"; Manila's transport inflation fell to 16.1%.
- "the AP, via 111things" tripped the number-trace check; the wire is named in prose.
- The new house-cleanup check first flagged the Treasury tenors' disputes, which the engine reads by a built name; the
  audit's exemption now covers them. 26 inputs the replaced passages had read were retired (two kept by quoting them).

**Checks:** engine 267/267; audit 318/318; validator 28/28; held-out 20/20; mutants 99/99 caught.

**Due before the next review:** New York's 4 Dec close and the VIX, the oil settles; the Treasuries' 2-4 Dec par rows (the
2- and 30-year are three days behind the 10-year); the weekly full fund check (first review from 7 Dec, re-dating the
slides' full-check date); the Fed on 9 Dec, US November CPI on 10 Dec, BSP on 17 Dec; the owner's answer on geopolitics.

## 2026-12-04 — v144: the review command covers every section and id; house cleanup; the notes made concise

The owner's instructions: **"Update the ATRAM review in monitoring/REVIEW_COMMAND.md that covers everything in the pages
and tabs"**, then, while it ran, **"Include house cleanup and make the pages and tabs concise"**. No data was rolled: the
data date stays 3 Dec and no score, pick, budget or payout moved.

**The review command (audited against the rendered page with `struct.js --ids`):**
- The section map names every element id the page renders (174), the header and footer included; it named about half.
  The page check now fails on an id the map does not name (bite-tested by removing `hzrem`).
- New rules: when the fund slides' full-check date moves (`TARGET_CHECK_FIRST`; the slides still say 16 Nov though the
  weekly checks ran on 23 Nov and 1 Dec, both on search results - the next, from 7 Dec, re-dates it); Kpler's Hormuz
  volume quoted with its week (18 Oct, 46 days old, the last week in two sources) and sought at each weekly check; the
  Report read against current holdings; a word budget for the notes; house cleanup every review. Five known traps and
  three clock rows added. The v144 note at the top lists the nine gaps.

**Concise (folded "Why" text 10,800 → 4,100 words; visible text unchanged at about 6,300):**
- Rewritten to the case for each score - the latest sessions, the evidence, what moved it last and its trigger:
  geopolitics 2,681 → 395 words, Asia 1,379 → 521, the US 1,053 → 463, the Philippines 1,028 → 531, monetary 940 → 316,
  growth 797 → 277, earnings 559 → 196, volatility 438 → 361. The day-by-day record they carried stays in this changelog
  and in the engine's history comments.
- The Report: "Where the weight goes" is one compact line per fund; the Global Technology section says first that none
  of A, B or C holds it and folds the case.

**House cleanup:**
- The eight date-keyed note dicts keep only their current entry (53 past entries removed).
- 284 inputs nothing read are retired (918 → 634); the payload is 466 KB from 509 KB. Kept: the release clock's monthly
  families, read by pattern. Restored after the first pass: `spx_5nov_chg_pct`, which the VIX shock-day check reads by a
  constructed name.
- Retired with the prose they served: Lloyd's vessel count (week to 23 Aug), the US government's count, the 22 Sep
  Petroline dates, and their three checks.
- **The audit now checks every input is read by name** (engine, page, audit, validator, held-out script; not the
  mutants, which name what they plant). New mutant `m_orphlist` plants a list input, which the baseline check skips.
- `monitoring/harness/struct.js` committed (lost with the scratchpad in v142's reset).

**Errors found:**
- The earnings note and summary said the Nasdaq "rose -0.45% on 23 Nov, its best day since April 2025": the latest
  session's move (`nasdaq_chg_pct`) beside a typed date. 23 Nov's was +6.51%. Fixed in both.
- The README and the register quoted the derived budget reference as −26.97%; the payload has had −27.77% since v117.
  Fixed; the audit now checks both.
- "Where the weight goes" called Asian Multi-Asset Income one of "B's four equity funds"; it is half bonds.
- The Philippines note said the bill rate "rose again"; 91-day bills fell 2bp at the 1 Dec auction.
- The growth note still called the mid-November sell-off "the week's stock rout".
- Found by the work: mutant `m_dayref` had become a no-op (its target passage was trimmed); retargeted to 23 Nov's
  Nasdaq move in the earnings note.

**Checks:** engine 267/267 (270: three retired with their inputs); audit 318/318 (two added: every input read, the
derived reference); validator 28/28 (one added: the section map); held-out 20/20; mutants 99/99 (`m_orphlist` added).

## 2026-12-03 — v143: Asia, Manila and the peso to 3 Dec; the VIX's 2 Dec close carried; November's services PMIs

The owner's instruction (given while v142 was in progress): "Run the ATRAM review in monitoring/REVIEW_COMMAND.md".
Run on top of v142. Cut-off: Thursday 3 Dec, 10:35 UTC. **Closed since v141:** Seoul, Tokyo and Manila's 3 Dec sessions
and the BAP peso close. **Not yet:** New York's 3 Dec session (opens 14:30 UTC), the Brent and WTI settles, Treasuries'
2 Dec par row in a second source. No market holiday. Periodic items: none due (the weekly fund check and November's band
review were done on 1 Dec; no expiry; no holdings list reaches 60 days; C's age cap steps down on 30 Dec).

**Rolled (two sources each, each chaining from the prior close):**
- KOSPI **5,518.27** (+169.41, +3.17%), a sixth straight gain, its first close above 5,500 since 4 Nov, pension funds and
  foreigners buying the chipmakers and power-equipment makers (Seoul Economic Daily; SBS; the Korea Times; MLQ).
- Nikkei **61,609.90** (+977.17, +1.61%), a sixth straight gain, SoftBank Group up nearly 9% (Longbridge; Investing.com;
  TradingKey).
- PSEi **5,642.88** (+103.33, +1.87%), at the session high, on bargain hunting before November's inflation report (GMA;
  Business Upturn).
- Peso **64.148**, 21.8 centavos weaker, a fifth straight fall and its weakest close since the record 64.17 of 27 Oct, as
  the dollar rose to a 21-month high (the Inquirer; GMA, on BAP data). Year-to-date loss of purchasing power 8.35%.
- VIX **18.38** on 2 Dec (−4.57%), its lowest close since 11 Nov: held in v140-v141 with no two prints alike, now in
  agreeing sources (Yahoo Finance's quote; Investing.com; StockMarketWatch's digest). AD HOC News' 18.39, TheStreet's 18.37
  and Nacionale's 18.35 stay as other prints.
- **Releases (3 Dec):** China's private services PMI 51.4 from 50.8 (50.6 expected), staffing down; Japan's services PMI
  50.9 final, a six-month low; the euro area's final composite 51.9 (flash 51.7) and services 51.4 (flash 51.2), services
  staffing cut at the fastest pace in nearly six years. In the Asia, Europe and growth notes.
- **The Gulf:** the IRGC said another tanker hit a mine in the eastern Strait on 3 Dec; not independently confirmed (Fars,
  via Business Recorder; Asharq Al-Awsat). Geopolitics held at 1.11: the strike November saw most weeks, not a terminal
  shut or a clash with the convoy.

**Held:** New York, Brent ($95.33) and WTI ($86.99), and FedWatch (100.0%) at 2 Dec, the session not yet traded; the
Treasury curve at 1 Dec - StreetStats has 2 Dec at 4.87 / 5.07 / 5.41%, one source, and FRED's 0.21 10-2 spread for 2 Dec
does not reconcile with its 0.20.

**What moved:** no score. Volatility HELD at 1.44 - 18.38 is a second close under 19.5 and above 16.61, neither trigger;
its note now says 1 Dec's close fired v140's step and 2 Dec's is another under it. A, B and C, their payouts, the budget
(2.93, hold at 25%) and the headline gauge are v142's. ATRAM: no notice found since July's PERA funds.

**Errors found (in the work, caught by the checks):** the roll left two chain inputs on 2 Dec (`nikkei_latest_prev`, the
peso's `usdphp_chg`), and the Asia note typed "5,500" with no input behind it; three PMI figures were added that nothing
read. All fixed before the commit.

**Checks:** engine 270/270; audit 316/316; validator 27/27; held-out 20/20; mutants 98/98 caught.

**Due before the next review:** New York's 3 Dec close, the VIX, the Brent and WTI settles and ISM services (15:00 UTC); the
Treasuries' 2 Dec and 3 Dec par rows; Philippine November inflation and the US jobs report (4 Dec); the Fed on 8-9 Dec
and BSP on 17 Dec.

## 2026-12-03 — v142: Portfolio D retired; house cleanup

The owner's instruction, after confirming A and B have no allocation limits: **"Then remove portfolio D and do house
cleanup"**. D - Nasdaq Equity Income strictly the largest of two to five funds, each at least 5%, no cap or cash floor,
on B's rule, view and budget (v96, re-set v99) - had held B's mix exactly since v139 (50% Nasdaq Equity Income, 20%
Asian Multi-Asset Income, 15% Global Health Care, 15% Global Infra Equity; 7.19% / −24.9%). Its search was separate, so
**no other pick moved**: A, B and C, their payouts and the budget are v141's.

**Removed:**
- Engine: D's search (174,390 mixes), its constants and generator, `portfolio_d`, D's drawdown coefficient (`d_k`),
  D in every what-if and budget step, the report entry, and D's nine held-out figures (`useq_w_d_*`, `gbi_w_d_*`,
  `amip_w_d_alt`, `ginf_w_d_alt`, `ginf_cagr_d_alt`). New check: nothing of D is in the payload. Six checks that ran
  over "abd" now run over "abc", so C is covered where D was.
- Page: D's donut, its section, Report card 7, D's column in the budget steps and every "A, B, C and D". The
  drawdown table read `DM.d_k` and would have thrown once it was gone; the page's error check found it. The Report's
  one-sentence verdict now names a concentration of 40% or more in one fund (B holds 50% in Nasdaq Equity Income),
  which the drawdown model does not price.
- Audit: D's checks and its own re-run of D's 174,390 mixes; an independent check that D stays gone.
- Validator: three donuts, an A-B-C table, and a check that nothing of D is left on the page.
- Mutants: D's four (`m_dshift`, `m_dextra`, `m_dlead`, `m_dcount`) went; `m_vol`, `m_inc` and `m_fwd` now mutate C,
  B and A; new `m_dback` and `m_dwhatif` plant D back in the payload and a what-if.
- Held-out script: D left both runs; it now compares 20 recorded figures, not 29.
- Docs: the README's table and rule text, the register's rule, payout and D rows (D marked RETIRED, kept as history),
  the review command (text block, steps 2, 5, 6, 9 and 11, the section map and the report template) and the runbook.

**House cleanup:** `univ_mixes` (no caller since the vectorised search, v139) removed from the engine; the audit's
`_pickD` renamed `_pick` (C uses it); stale "B and D" comments on the 10/20/20/50 split now say B and C. No stray
files; no dead page helpers.

**Errors found:** none in the published figures. Two in the work: the what-if check first rejected the payload's
`stress_pp` key (now a subset check), and the page's drawdown table read D's coefficient (above).

**Checks:** engine 270/270 (274 in v141: D's own checks went, one was added); audit 315/315 (328: D's re-run went, one
added); validator 27/27; held-out 20/20; mutants 98/98 caught (100: four went, two added).

## 2026-12-03 — v141: the review run again on the same data date - nothing moved; the VIX's 2 Dec close still disputed

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Thursday 3 Dec, 00:54 UTC,
47 minutes after v140's. **No session closed in between**: Seoul, Tokyo and Manila were trading their 3 Dec sessions,
so the data date stays 2 Dec under the command's same-day procedure.

**Done:**
- `DRIVER_PREV` set to v140's published scores, so volatility, raised to 1.44 in v140, now reads **HELD at 1.44**
  ("where v140 raised it"), in its note and summary.
- **Re-tried what v140 held:** the VIX's 2 Dec close now has a third print - 18.38 (StockMarketWatch's digest), beside
  18.39 (AD HOC News) and 18.37 (TheStreet) - and no two agree, so 1 Dec's 19.26 stays (`vix_disputed_2dec`); the
  Treasury's 2 Dec par row is not yet readable (market closes only); no new VIX futures board in two sources.
- **News since 00:07 UTC**: nothing that moves a score or an input - the Gulf reports found are the 1-2 Dec claims
  already carried; China's Caixin services PMI and Asia's closes come later today.
- Periodic items: none due (the weekly fund check and November's band review were done on 1 Dec).

**What moved:** nothing. A, B, C and D, their payouts, the budget (2.93, hold at 25%) and the headline gauge (2.29) are
v140's.

**Errors found:** none in the page or the code. The review command's same-day procedure did not say how a score that
moved last time is restated, or that the report should name the next closes; both added (its v141 note).

**Checks:** engine 274/274; audit 328/328; validator 28/28; held-out 29/29; mutants 100/100 caught.

**Due before the next review** (unchanged from v140): Asia's 3 Dec closes (about 06:30-07:00 UTC) and New York's (21:00);
ISM services and the euro area's final composite PMI (3 Dec); the US jobs report, Philippine November inflation and
FactSet (4 Dec); the VIX's 2 Dec close in a second source; the 2 Dec Treasury curve; a current VIX futures board.

Not personal financial advice.

## 2026-12-03 — v140: the review to 2 Dec; volatility raised to 1.44 on its stated step; the Gulf's tanker claims priced in oil; the euro area's inflation two releases late, fixed, and a release clock added; the review command audited again

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md. Update above the command prompt that
covers everything!" Cut-off: Thursday 3 Dec, 00:07 UTC, before Asia's 3 Dec closes. **Data date 2 Dec**: New York, the
Brent and WTI settles, Seoul, Tokyo, Manila and the peso at 2 Dec; the VIX at 1 Dec (2 Dec's close in one source);
Treasuries at 1 Dec's par curve (2 Dec's not yet published); FedWatch at 2 Dec. No periodic item fell due: the weekly
fund check and November's band review were done in v137 (1 Dec), and no contract expired.

**What moved:**
- **Volatility RAISED 1.22 → 1.44**, the step v137's note set: the VIX closed at **19.26 on 1 Dec** (−12.3%), under its
  19.5 long run, its lowest close since 12 Nov (24/7 Wall St.; Saxo; Macrotrends). The next step is written in its place:
  a close under 4 Nov's 16.61 takes it to 1.67; two closes back above 19.5 take it to 1.22. It moves the headline gauge
  only: **2.27 → 2.29**. No fund's forecast, drawdown or pick moved.
- **Nothing else moved.** A, B, C and D hold their v139 weights; the budget gauge reads 2.93, hold at 25%.

**Markets (two sources each, every close chained from the last):**
- **New York**: 1 Dec S&P +0.81% to 7,404.20, Nasdaq +1.31% to 24,800.05, the chip names leading after the President
  floated a US stake in Nvidia; 2 Dec S&P −0.04% to 7,401.26, Nasdaq −0.45% to 24,689.01, Dow +0.63% to 51,257.32 as money
  rotated into health care (the AP; Vista Partners; JournalArta; the Motley Fool; Business Upturn).
- **Oil**: February Brent **$94.79 (+4.81%) on 1 Dec** off its own 30 Nov $90.44 (the roll prior v137 held), then
  **$95.33 (+0.6%) on 2 Dec**; January WTI $86.41 (+4.87%) and $86.99 (+0.67%) (The Circuitry; the Nation; Bloomberg, via
  Rigzone; Newsquawk). CMB News' 94.68 for 1 Dec is a dispute. **The year-ago base was re-anchored** to the exact
  anniversary, 2 Dec 2025's $62.45 (Reuters, via The Star; Yahoo's history): +52.7% y/y.
- **Treasuries** (1 Dec, par): 2-year 4.84, 10-year **5.06** (back over 5%, on October's job openings), 30-year 5.41.
- **FedWatch** (2 Dec, after ADP's 76k): a December hike at 100.0%, a half-point at 8.0-8.5% (CNBC; Squawk News).
- **Asia** (2 Dec): the KOSPI +1.22% to 5,348.86 and the Nikkei +0.46% to 60,632.73, each a fifth straight gain; the PSEi
  −0.52% to 5,539.55; the peso 63.79 on 1 Dec (now in two sources) and **63.93 on 2 Dec**, 14 centavos weaker.
- **Releases**: ADP 76k in November (80k expected; October revised to 67k); Korea's CPI 2.7% (core 2.9%); the World
  Bank cut its 2026 Philippine growth forecast to **2.5% from 3.7%** (2 Dec); the euro area's November flash, **3.7%**.
- **The Gulf**: on 1 Dec the IRGC claimed three tankers mined, unconfirmed and called false by a US official, and Saudi
  defences intercepted Houthi cruise missiles fired at Riyadh; on 2 Dec an LNG carrier was hit off Khasab (UKMTO
  verified), and the President said the US is not seeking a deal with Iran. **Geopolitics HELD at 1.11**: no terminal
  shut and no clash with the convoy, the stated trigger; the market priced the claims in oil instead.

**Held**: the VIX's 2 Dec close (18.39 in AD HOC News, 18.37 in TheStreet, `vix_disputed_2dec`); Treasuries' 2 Dec
(market closes only); the VIX futures board (19 Nov, OVERTAKEN, a ceiling; one tracker puts 1 Dec in contango at 19.60 /
20.27, one source); the holdings lists for Global Technology and Global Dividend (no newer list found).

**Errors found and fixed:**
1. **The euro area's inflation was two releases late.** The inflation note, the Europe region and its year-1 reading
   quoted September's 3.8% as current from v120 to v139; October's 4.0% was never carried, and v138 missed November's
   flash (1 Dec, before its cut-off). Now 3.7% (November flash), from 4.0%. **A release clock** is added to the engine
   and, written again, to the audit: each of eighteen monthly series must carry a month ending within 45 days of the
   review. Planted (September as the newest euro month), it fails; a mutant now plants it too.
2. **Level words in the readings**: volatility's six-month reading said "over its long run" with the VIX under it, and
   its year-1 reading "a sell-off that has taken the S&P into correction" with the S&P 5% off its record. Both are now
   conditional.
3. Draft slips the checks caught: two spliced sentences lost their f-prefix again (the placeholder check); a duplicate
   key (`kr_cpi_oct`); a non-role key named `_prev` beside a typed date; "Brent rose $4.35" read as a $4.35 Brent price;
   two sources already on the list added twice; a figure quoted without its own day (the Nasdaq's 1 Dec move).

**The review command** (at the owner's request): audited against the rendered page (`struct.js`) and the v138-v140 runs.
Eight gaps closed - a release clock and the step-1 check of every "latest" print; release-checklist rows for the euro
area's flash HICP, Korea's CPI, ADP and the World Bank's and ADB's updates; a **rule-change procedure** (from v139); the
section map's Report and Feasible-set rows; level words in the readings; two naming traps; the run times; the blocked
web-fetch route. See its v140 note.

**Checks:** engine 274/274; audit 328/328; validator 28/28; held-out 29/29; mutants 100/100 caught (one added: the release clock).

**Due before the next review:**
- **4 Dec**: the US November jobs report, Philippine November inflation (BSP's range 7.2-8.2%), FactSet's edition; ISM
  services and the euro area's final composite PMI (3 Dec).
- The VIX's 2 Dec close in a second source; Treasuries' 2 Dec par row; a current VIX futures board.
- 31 Oct or 30 Nov holdings for Global Technology and Global Dividend; the v135 and v136 sources.
- The weekly fund check on the first review from Monday 7 Dec.

**Your decisions**: what to do with D while B holds the same mix (keep it as a reference, give it a new rule, or retire
it); the D stickiness rule; Asian Multi-Asset Income's 2025 payout record is still assumed.

Not personal financial advice.

## 2026-12-02 — v139: A and B with no single-fund cap, no cash floor and no fund limit - every 5% mix of the eleven funds searched; B lands on D's mix

The owner's instructions, after asking why A and B shared one mix and why D led on the 10-year CAGR: "Then remove the
cap to portfolio a and b", then "Remove also the 5% cash floor and the five fund limit". **The decision is the owner's,
recorded as a choice, not a finding.** No market input moved; the data date stays 1 Dec. C and D keep their own rules
(D's two-to-five-fund limit is its own, from 12 Nov, and stays).

**The rule:** A and B are still the highest net total-return CAGR after all fees inside the 25% budget (A on the
10-year view, B on the 1/3/5/10-year), now over **every 5%-step mix of the eleven funds - 30,045,015** (322,725 under
the old limits). The engine searches them in one numpy pass and re-measures every mix within reach of a rounding edge
or the budget with its stdlib arithmetic, so the picks are exact; the audit re-derives them on its own grid (built the
other way round, volatility from a Cholesky factor). The engine now needs numpy.

**What moved:**

| | A (10-year view) | B (1/3/5/10-year view) |
|---|---|---|
| v138, under the limits | 5% cash, 35% Nasdaq Equity Income, 10% Global Technology, 25% Global Infra Equity, 25% Asian Multi-Asset Income - 7.24% / −24.9% | the same mix - 7.13% / −24.9% |
| **v139, no limits** | **50% Nasdaq Equity Income, 20% Global Infra Equity, 20% Asian Multi-Asset Income, 10% Global Health Care - 7.29% / −24.9%** | **50% Nasdaq Equity Income, 20% Asian Multi-Asset Income, 15% Global Health Care, 15% Global Infra Equity - 7.19% / −24.9% (D's mix)** |
| Inside the budget | 6,934,300 (2 at its CAGR) | 6,862,335 (3 at its CAGR) |
| Payout, last 12 months, on ₱1,000,000 | 6.90%, ₱69,000 (₱58,500 net) from 5.49%, ₱54,900 | the same |
| Payout, next 12 months (forecast) | 7.40%, ₱74,000 from 5.84% | the same |

- **The cap was binding**: both held Nasdaq Equity Income at exactly 35%. Without it the rule lifts it to 50%.
- **The cash floor was binding**: both held the minimum 5%. Without it they hold none; Asian Multi-Asset Income's lower
  volatility holds the budget instead, at a higher return than cash.
- **The five-fund limit was not binding**: both still hold four funds.
- **Global Technology drops out** of both: once Nasdaq Equity Income can rise past 35%, a second US mega-cap tech
  sleeve (correlation 0.88) no longer earns its drawdown.
- **B is now D's mix**, because D's rule (Nasdaq Equity Income the largest) does not bind once B can choose freely. A
  holds 5pp more Global Infra Equity and 5pp less Global Health Care than B.

**What it costs:** half the money with one manager and one target ETF (J.P. Morgan's Nasdaq covered-call fund), no
peso cash to rebalance from, and every fund unhedged. The drawdown model prices volatility, correlation and gap risk,
but not one manager or one strategy holding half the money. That risk is now in A and B as well as D.

**The held-out re-run** (`model/heldout_sens.py`, now about 5 minutes): US Equity Opportunity at 1.20% would take 10%
of A and 5% of B (15 and 15), none of either at 1.50%; Global Bond Income at its 0.69% institutional charge 55% of A and
B (35 and 35), at 1.59% 15% of A (30); Global Infra at a 1.00% target charge 15% of A and B (10 and 25), at 1.10% 10%
and 15% (none of either); Asian Multi-Asset Income at 1.20% 35% of A and 25% of B (as before). D came back identical.
The engine's typed record holds the new figures, and the script's self-check reads none different.

**Errors found and fixed:**
1. **Every sentence written around a limit**: "100% in any one and at least 0% cash", "A and B both hold 0% in the
   money market ... keeps each inside the budget", "within the 100% single-fund limit", "past the 100% cap A and B
   keep", "fills the money market to the cap", C's "without the single-fund cap" (implying A and B had one), D's
   "without the single-fund cap or the cash floor". The validator passed them all. Limits now go through one phrase
   helper with a no-limit branch, and each sentence is conditional on whether a limit exists.
2. **D's fund limit was the review's limit** (`D_MAX_FUNDS = UNIV_MAX_FUNDS`), so lifting A and B's limit would have
   let D grow to eleven funds; the engine's own check caught it. D's limit is now its own constant (2 to 5).
3. **The audit's pure-Python enumeration of 30 million mixes did not finish**; it was rewritten on numpy with exact
   rechecks, and its scan is cached by a hash of its inputs and source.
4. **A new input, the limits' removal date, was read by nothing** (the audit's dead-input check); it is now in the
   payload and printed on the page.
5. **CLAIMS' payout rows carried C's figures from before v131's age rule** (9.51%, 10.16% and 8.93% against today's
   7.71%, 8.36% and 7.13%), stale for nine versions. They were found while A and B's rows were rewritten and are now
   corrected.
6. **Three mutants** assumed the old limits. The cap and cash-floor mutants tested limits that no longer exist (m_cash
   would have planted a negative weight in A); both now move 5% within A or B and are caught as a wrong pick. m_holds
   planted "none of A, B or D holds it" on Global Technology, which A and B no longer hold, so the plant became true and
   went uncaught (98/99); it now plants on A's largest holding, read from the payload.

**When B and D are the same mix**, the page says so once ("D holds B's mix") instead of listing the mix twice.

**Checks:** engine 273/273; audit 309/309; validator 28/28; held-out 29/29; mutants 99/99 caught.

**For the owner:** with B and D now the same mix, D adds nothing of its own. Options: keep D as the Nasdaq-led
reference, give D a different rule, or retire it. Nothing changes until you decide.

Not personal financial advice.

## 2026-12-01 — v138: the review run again the same day - ISM, JOLTS and the euro area's PMIs added; the Gulf on 1 Dec; nothing moved

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Tuesday 1 Dec, 16:35 UTC,
four and a half hours after v137's. **No session closed in between**: New York, the VIX, Treasuries and the Brent and
WTI settles for 1 Dec were still open, so the data date stays 1 Dec (Asia, Manila) and 30 Nov (New York, oil). The
periodic items (the weekly fund check, the month-end review) were done in v137 the same day.

**Added (releases after the 30 Nov close, marked as such):**
- **ISM manufacturing, November:** 55.4 from 55.5, against 55.0 expected, an eleventh month of expansion; prices 70.2,
  down 5.0 (ISM's release; Advisor Perspectives; StockAnalysis).
- **JOLTS, October:** 7.74m openings from a revised 7.53m, against 7.45m expected, the most since May 2024 (Reuters, via
  Investing.com; StockAnalysis).
- **Euro area PMIs, November:** composite flash 51.7, unchanged; services flash 51.2 against 51.8 expected;
  manufacturing confirmed at 53.0 on 1 Dec, a 54-month high (investingLive; FX.co; IndexBox).
- **The Gulf, 1 Dec:** the IRGC again claimed tanker mine strikes on a route it calls unauthorised, unconfirmed by UKMTO
  or the JMIC; Qatar says its efforts to revive the US-Iran talks go on. Neither is a stated trigger, and neither is in a
  price yet.
- 11 sources added to the list.

**Held:**
- **The peso** at 27 Nov's 63.73. 1 Dec's close is still in one report (GMA); the UN's 63.715 operational rate and
  Trading Economics' 63.766 are not closes. **Its five-day limit is 2 Dec.**
- **FedWatch** at 30 Nov's 100.0%. Reads after ISM (94/6 on FXStreet; a 3.6% half-point on Panthere) still put a hike at
  100.
- **Every score.** Volatility now reads HELD at 1.22 against v137's published scores (`DRIVER_PREV` rolled to v137).
- The gauge (2.27), the budget (2.93, hold at 25%), A, B, C and D, and their payouts.

**Errors found and fixed:**
1. **The euro area's November flash PMIs (23 Nov) were never recorded** - v124 to v137 missed them, and the Europe note
   still led with October's "four-month low". Added; the review command now carries a monthly release checklist.
2. **"Its prices index is 75.2"** (ISM, October) was present tense and had gone stale with November's 70.2. Now "was".
3. Draft slip caught by the placeholder check: two spliced sentences lost their f-string prefix.

**Not done:** the v135 and v136 sources for the Sources list - v138's standard-mode searches found none of their
articles; extended searches are due.

**The review command:** a same-day review procedure, a monthly release checklist and three traps added (see its v138 note).

**Checks:** engine 273/273; audit 309/309; validator 28/28; held-out 29/29; mutants 99/99 caught.

**Due before the next review:**
- **2 Dec:** the peso's limit - 1 Dec's or 2 Dec's close in two sources.
- New York, the VIX, Treasuries and oil for 1 Dec; when 1 Dec's Brent settle is carried, move February's $90.44 into
  `brent_roll_priors["2026-12-01"]`.
- A VIX futures board for a current close; ISM services (3 Dec); the euro area's final composite (3 Dec); Philippine
  inflation and the US jobs report (4 Dec); FactSet's 4 Dec edition.
- 31 Oct or 30 Nov holdings for Global Technology and Global Dividend; the v135 and v136 sources.
- Asian Multi-Asset Income's 2025 payout record; the D stickiness rule, still awaiting the owner.

Not personal financial advice.

## 2026-12-01 — v137: the review run from REVIEW_COMMAND.md - to 30 Nov and 1 Dec; volatility raised to 1.22 on its stated step; January Brent's expiry; November's band review; two holdings lists flagged stale, one refreshed; the review command audited and rewritten

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md. Check and analyze this command prompt
to cover everthing the pages and tabs. Update it and make better and recommended". Cut-off: Tuesday 1 Dec, 12:00 UTC.
The data date is 1 Dec:
- Seoul, Tokyo and Manila at their 1 Dec closes, and the 1 Dec T-bill auction.
- New York, the VIX, Treasuries and the Brent and WTI settles at 30 Nov, the month's last session.
- Manila was shut on 30 Nov for Bonifacio Day.

**Sources:** this container reaches only package registries; every primary site was read through search (lesson 155).

**Periodic items:** the weekly full fund check (the first review of the week); January Brent's expiry (30 Nov); the
month-end band review for November; three holdings lists past 60 days; FedWatch at two days from its limit.

| Market | v136 | v137 | Note |
|---|---|---|---|
| S&P 500 / Nasdaq / Dow | 7,297.49 / 24,129.50 / 50,774.94 (27 Nov) | 7,344.73 / 24,479.21 / 50,823.73 (30 Nov) | +0.65% / +1.45% / +0.10%, the AI and memory-chip names rebounding (the Motley Fool; the Company Chronicle; Yahoo) |
| VIX | 23.81 (27 Nov) | 21.96 (30 Nov) | −7.77% (CappNotes; StockMarketWatch; the Company Chronicle); 21.68 and 21.72 are other prints |
| Brent | $95.44 (January) | $95.66 (January's last day) | +$0.22; February settled $90.44, $5.22 under, the front month from 1 Dec; −18.7% in November on the front month |
| WTI (January) | $83.08 | $82.40 | −0.82%, its biggest monthly fall since March 2020 |
| Nikkei | 58,711.11 (27 Nov) | 60,355.85 (1 Dec) | +2.32% on 30 Nov, back above 60,000, then +0.47% |
| KOSPI | 4,915.68 (27 Nov) | 5,284.58 (1 Dec) | +6.21% on 30 Nov (a buy-side sidecar, the stabilisation fund), then +1.21% as November's exports doubled |
| PSEi | 5,611.97 (27 Nov) | 5,568.44 (1 Dec) | −0.78%, ICTSI −7.99%; the factory PMI 48.4 |
| USD/PHP | 63.73 | **held** at 63.73 (27 Nov) | 1 Dec's 63.79 is in one report (GMA); within two days of its limit (2 Dec) |
| US 2 / 10 / 30-year | 4.69 / 4.94 / 5.33% (27 Nov) | 4.74 / 4.93 / 5.31% (30 Nov) | The Treasury's par curve (via Econlearn and AllInvestView); FRED's T10Y2Y, 0.19, agrees |
| FedWatch, December | 98.9% (27 Nov) | **100.0%** (30 Nov) | Re-quoted: two reads agree on a hike at 100, splitting it 94.1/5.9 and 95.8/4.2 |
| T-bills 91/182/364 | 6.584 / 6.758 / 6.956% (23 Nov) | 6.564 / 6.752 / 6.968% (1 Dec) | −2.0 / −0.6 / +1.2bp: fourteen straight weekly rises end |

**Other inputs:**
- **OPEC+ (29 Nov):** no 2027 targets; first-quarter targets kept; a decision in June or sooner, after a capacity review
  in March (Bloomberg, via BusinessDay; AP; Rigzone). Retired from the calendar.
- **The Gulf:** on 29 Nov a US aircraft destroyed an IRGC sea drone trying to lay mines in the Strait, before any were
  laid; Central Command says the main routes are clear. The IRGC claims tanker mine strikes (unconfirmed). On 30 Nov
  Iran said its two-day proposal to reopen the Strait stays on the table if the US meets its terms.
- **Releases:** China's official November PMI 49.4 (non-manufacturing 49.7); Korea's November exports a record
  $121.64bn, +100.2%, chips +264.9%; the Philippines' factory PMI 48.4 from 49.1; Governor Ueda's 30 Nov remarks.
- **Not found:** a VIX futures board for 30 Nov in two sources (the 19 Nov strip is kept, now flagged overtaken); FactSet
  published no edition on 27 Nov (Thanksgiving), so 18.3x stays; no PortWatch week after 22 Nov; ISM's November PMI is
  out after the cut-off.

**What moved:**
- **Volatility raised 1.0 → 1.22**, the step the v136 note set: 30 Nov's 21.96 is the second close running under
  5 Nov's 28.18. The next step: a close under 19.5 takes it to 1.44; one back above 28.18 to 1.0.
- **Geopolitics held at 1.11**, as the owner decided on 29 Nov. The 29 Nov drone strike is a strike on a mine-layer,
  not "a clash with the convoy": no ship was hit and oil fell. Iran's offer is not the talks resuming.
- **Effect:** the headline gauge goes 2.25 → 2.27 (volatility moves only the gauge). The budget reading holds at 2.93
  and the budget at 25%. A, B, C and D, their payouts and C's 67.5% stock share (cap 68%) are unchanged.

**November's month-end band review:** 2.93 on the 30 Nov closes, the hold band again (October's 2.93 was too). Two
reviews now share the hold band; a raise would need two in a raise band, and the geopolitics and VIX guards still block.

**The weekly fund check (search results only):**
- **Notices:** no ATRAM notice found. Fidelity's 9-12 Nov notices (liquidity tools, swing pricing, Articles) are
  recorded since v124; nothing changes a fee or mandate. No notice from J.P. Morgan, HSBC, Invesco, Allianz, Schroders
  or BlackRock.
- **Trust fees:** no change found.
- **Holdings (the owner's rule of 29 Nov):**
  - **Nasdaq Equity Income REFRESHED** to the US-listed JEPQ's 31 Oct factsheet, in two sources (J.P. Morgan's sheet;
    Fidelity's 30 Oct table): Apple 7.0, NVIDIA 7.0, Microsoft 5.6, Micron 4.3, Alphabet 4.1, Amazon 3.8, AMD 3.5,
    Meta 2.7, Tesla 2.4, Walmart 2.0.
  - **Global Technology FLAGGED STALE:** no 31 Oct list in two sources. Its weights are hidden; the note names its last
    leaders.
  - **Global Dividend FLAGGED STALE:** the only 31 Oct list found is the UK sister fund's (Trustnet), not the target. Its
    stock weights are hidden; its country mix, which sets the model, stays, shown with its own 30 Sep date.
- **Payers:** Nasdaq Equity Income's target paid $0.5392 a share in November (MarketChameleon; TopDividendETFs). Rates
  not re-read, so the payout record keeps its date.
- **The 1-year gap test** was not run: uitf.com.ph is blocked.
- **The held-out re-run** matches all 29 recorded figures.

**Errors found and fixed (none published):**
1. **The 10-year was not rolled.** The draft rolled the 2- and 30-year to 30 Nov and left the 10-year at 27 Nov; its note
   read "it closed at 4.94% on 27 Nov, the month's last session". Every check passed. Fixed, with a new engine check: the
   three tenors share a date, or the one left behind records why (lesson 198).
2. **A date pattern knew only September to November.** The check that a close is quoted beside its own day did not read
   "1 Dec" as a day, so four correct sentences failed and a wrong December one would have passed. Every month is now in
   both date patterns (lesson 197).
3. **The overtaken strip's wording ran one way.** With the VIX 22.8% below the strip's spot, the note would have called
   the strip "a floor under near-term volatility"; below the spot it is a ceiling. Both directions are now written
   (lesson 199).
4. **The README's data paragraph had been stale since v136**, which re-dated it and left the 23-24 Nov text. Rewritten.
5. **The Sources list had no v135 or v136 entries** for the sources their notes cite. v137's 38 are added; v135's and
   v136's are listed as due (their links were not kept in this session).
6. The T-bill sentences said "rose" and "a 14th straight weekly rise" as typed words; the 1 Dec auction fell. The verb is
   now read from each move's sign, and the run is quoted to 23 Nov.
7. An 11 Nov sentence ("risen 1.60% and 1.31%") did not name its indices, and the S&P's 27 Nov 1.60% matched the
   Nasdaq's figure there. The sentence now names both.
8. A comment had slid onto the wrong input line in the draft; moved back.
9. Draft errors caught by the checks before publishing: February's prior placed in `brent_roll_priors` before 1 Dec's
   settle exists (the roll check refused it; it is now its own input until then); the Nikkei's prior close not rolled;
   an unread input.

**The review command (the owner's second request):** audited against the rendered page (`struct.js`: five tabs, thirty
sections) and against the checks. Ten gaps found and closed: a run sheet; one table of freshness clocks; a known-traps
checklist; a rule for stated triggers; procedures for a month-end review and a contract roll; the Sources list; the
README's paragraph; stale holdings with a model country mix; a section map with element ids and what to check; a report
template. See the table at the top of `monitoring/REVIEW_COMMAND.md`.

**Checks:** engine 273/273 (two 60-day holdings checks fall away with the hidden lists; one added); audit 309/309;
validator 28/28; held-out 29/29; mutants 99/99 caught.

**Due before the next review:**
- **2 Dec:** the peso's five-day limit (held at 27 Nov) - 1 Dec's close needs a second source.
- When 1 Dec's Brent settle is carried, move February's $90.44 into `brent_roll_priors["2026-12-01"]`.
- A VIX futures board for a current close (the 19 Nov strip is overtaken).
- US ISM manufacturing (1 Dec, after the cut-off); Philippine November inflation and the US jobs report, both 4 Dec; the
  Fed, 9 Dec; US November CPI, 10 Dec; the BSP and the ECB, 17 Dec; the BoJ, 18 Dec.
- 31 Oct or 30 Nov holdings for Global Technology and Global Dividend, in two sources.
- FactSet's 4 Dec edition (its 20 Nov 17.1x is in one source).
- The v135 and v136 sources to add to the Sources list.
- Asian Multi-Asset Income's 2025 payout record; the D stickiness rule, still awaiting the owner.

Not personal financial advice.

## 2026-11-29 — v136: the review run from REVIEW_COMMAND.md - to 27 Nov across Thanksgiving; volatility and geopolitics cut on their stated triggers; Treasuries re-quoted; Brent's base re-anchored

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Sunday 29 Nov, 12:00 UTC,
before OPEC+ met (13:00 GMT). The data date is Friday 27 Nov, New York's half day:
- New York was shut on 26 Nov for Thanksgiving.
- Brent settled on 26 Nov on ICE; WTI did not settle.
- Manila is shut on 30 Nov for Bonifacio Day.

**Sources:** this container reaches only package registries; every primary site was read through search (lesson 155).

**Funds:** no ATRAM or target-manager notice found. The weekly full check is due on 30 Nov.
- **Holdings:** three 30 Sep top-10 lists reach their 60-day limit today: Global Technology, Global Dividend and Nasdaq
  Equity Income. No 31 Oct list is in two sources:
  - Global Dividend: Trustnet only.
  - Global Technology: the newest dated lists are 31 Aug and 20 Sep.
  - Nasdaq Equity Income: a 14 Oct snapshot.
- **The owner's decision for 30 Nov**, as v124 set it: carry the managers' own documents alone, or flag the three lists
  stale.

| Market | v135 | v136 | Note |
|---|---|---|---|
| S&P 500 / Nasdaq / Dow | 7,201.09 / 23,733.54 / 50,018.70 (24 Nov) | 7,297.49 / 24,129.50 / 50,774.94 (27 Nov) | 25 Nov: −0.25% / −0.62% / +0.33% on the proposed tariffs and the PCE; 27 Nov: +1.60% / +2.31% / +1.18%. The S&P's best week since April 2025 (+5.6%); the Dow's since October 2022 |
| VIX | 26.36 (24 Nov) | 23.81 (27 Nov) | 28.29 on 25 Nov (+7.32%), back above 5 Nov's 28.18; then −15.8%, its lowest close since 16 Nov. Investing.com's 26.80 for 26 Nov is Cboe's Thanksgiving overnight value, not a close |
| Brent (January) | $91.40 | $95.44 | $94.61 on 25 Nov (Ras Tanura claim), $96.57 on 26 Nov (Jazan strike), −$1.13 on 27 Nov; +3.10% on the week, its first weekly gain in November. Y/y +51.01% on a **re-anchored** base, $63.20 on 28 Nov 2025 |
| WTI (January) | $82.05 | $83.08 | $83.68 on 25 Nov; no 26 Nov settle |
| Nikkei | 57,011.62 (25 Nov) | 58,711.11 (27 Nov) | +0.86%, then +2.11% |
| KOSPI | 4,697.51 (25 Nov) | 4,915.68 (27 Nov) | +0.29%, then +4.34%, on hopes of a larger stabilisation fund |
| PSEi | 5,493.41 (25 Nov) | 5,611.97 (27 Nov) | −0.06%, then +2.22% at the session high |
| USD/PHP | 63.675 | 63.73 | 63.72 on 26 Nov |
| US 2 / 10 / 30-year | 4.63 / 4.92 / 5.31% (20 Nov) | 4.69 / 4.94 / 5.33% (27 Nov) | **Re-quoted** on the Treasury's par table, the 20 Nov readings at their five-day limit. The 2-year's 4.72% (Weekly Spread; StreetStats) is another print |
| FedWatch, December | 97.8% (25 Nov) | 98.9% (27 Nov) | Longbridge; MarketIntelLabs |
| Bank of Korea | 3.00% | **3.25%** (26 Nov, 5-2) | Growth forecasts lifted: 2026 to 3.9%, 2027 to 4.1% |

**Other inputs:**
- **Tokyo's November core CPI:** 2.9%, against 3.0% expected.
- **US tariff proposal, 25 Nov:** 14 trading partners, the highest 20%, on China.
- **FactSet's 20 Nov edition:** 17.1x, in one source only, so 18.3x stays carried.
- **Hormuz:** PortWatch's newest published day is 22 Nov, with 1 transit (refreshed at its 14-day limit).
- **Calendar:** the 25 Nov US releases and the 26 Nov Bank of Korea decision are retired. Added: Philippine November
  inflation on 4 Dec (BSP sees 7.2-8.2%) and US November CPI on 10 Dec.

**What moved:**
- **Volatility cut 1.22 → 1.0**, the step the v135 note set for a close back above 5 Nov's 28.18; 25 Nov's 28.29 was
  one. 27 Nov's 23.81 is the first close back under it.
- **Geopolitics cut 1.22 → 1.11**, on the trigger the note carried: a strike on Gulf energy facilities, once priced.
  - On 26 Nov a projectile hit Aramco's Jazan refinery and killed a worker (Saudi energy ministry, via Al Jazeera).
  - Brent rose on both days and had its first weekly gain in November.
  - **Half a step, not the usual 0.22.** A full step lands on 1.0, and the engine's 11 Sep rule keeps the floor for a
    state with nothing worse modelled; the stress test still models a full closure at $130. This is the review's
    judgment, and the owner may overrule it.
- **Effect:** the headline gauge goes 2.28 → 2.25. The budget reading holds at 2.93 and the budget at 25%. A, B, C and
  D, their payouts and C's 67.5% stock share (cap 68%) are unchanged. The held-out re-run matches all 29 recorded
  figures.

**Errors found and fixed (none published):**
1. The 10-year passage printed the latest close beside "its first close under 5% since 10 Nov", a fact of 20 Nov
   alone. It also quoted the 2-year and 30-year "a session earlier" with 20 Nov's sources. After the roll it would have
   called 27 Nov's 4.94% the first close under 5%. The 20 Nov sentence now reads its own series point, and the 27 Nov
   figures have their own sentence and sources.
2. The Asia note's "the Bank of Korea on hold at 3.00% since 22 Oct" became false on 26 Nov. It now describes the hike,
   with a fixed key for 22 Oct's rate.
3. The calendar's self-test asserted one event by name ("US October PCE"), so retiring that past event broke the build.
   It now asks for any US release.
4. The role-key check (lesson 195) missed a unit sign: "}% on 25 Nov" slipped through. It is widened.
5. The peso sentence would have read "recovered to 63.72 on 26 Nov", which was a weakening. It now steps through 24,
   25 and 26 Nov.
6. "1 centavos" now reads "1 centavo".
7. The geopolitics note's "Since the 20 Nov close, and so in no price here" had been stale since 23 Nov. It is removed.
8. The OPEC+ entry said Brent was lower on the week on the surplus outlook. It now says 3.10% higher on the week, its
   first weekly gain in November.
9. Two draft errors were caught by the checks before publishing:
   - an unformatted placeholder;
   - geopolitics first set at the floor, which the floor check refused.

**Checks:** engine 274/274; audit 311/311; validator 28/28; held-out 29/29; mutants 99/99 caught.

**The owner's decisions, 29 Nov, after publishing:**
- **Holdings:** flag the three lists stale. From 30 Nov, Global Technology's, Global Dividend's and Nasdaq Equity
  Income's weights are hidden, as for other funds past 60 days, until a 31 Oct or 30 Nov list is found in two sources.
  The review command now states this as the standing rule.
- **Geopolitics:** keep 1.11.

**Due before the next review:**
- **30 Nov:**
  - the weekly full fund check, and **flagging the three holdings lists stale**, per the owner's decision;
  - January Brent's expiry (February becomes the front month);
  - the month-end band review;
  - Manila shut.
- OPEC+'s outcome (29 Nov, after the cut-off).
- FedWatch's five-day limit, 2 Dec.
- Philippine November inflation and the US jobs report, both 4 Dec.
- The Fed, 9 Dec; US November CPI, 10 Dec.
- Asian Multi-Asset Income's 2025 payout record.
- The D stickiness rule, still awaiting the owner.

Not personal financial advice.

## 2026-11-25 — v135: the review run from REVIEW_COMMAND.md - to 24-25 Nov; volatility raised to 1.22; FedWatch re-quoted; a published peso error fixed

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md". Cut-off: Wednesday 25 Nov, 18:45 UTC.
New York's 25 Nov session was still open, and 26 Nov is Thanksgiving, so New York, oil and the VIX are carried at 24 Nov;
Asia, Manila and the peso at 25 Nov. **Sources:** this container reaches only package registries; every primary site was
refused by the proxy (403) and read through search (lesson 155). **Funds:** no ATRAM or target-manager notice found. The
weekly full check was done on 23 Nov and is next due on 30 Nov.

| Market | v134 | v135 | Note |
|---|---|---|---|
| S&P 500 / Nasdaq / Dow | 7,237.17 / 24,089.56 / 49,595.31 (23 Nov) | 7,201.09 / 23,733.54 / 50,018.70 (24 Nov) | −0.50% / −1.48% / +0.85%: chips gave back part of 23 Nov's surge; the S&P 7.9% under its record |
| VIX | 26.62 | 26.36 | A second close running under 5 Nov's 28.18, so **volatility RAISED 1.0 → 1.22**, the step the 23 Nov note set |
| Brent | $89.37 | $91.40 | +$2.03 after touching $88.10, its weakest since 27 Aug, as attacks around Hormuz rose; y/y +43.91% on the named 19 Nov 2025 base |
| WTI (January) | $80.17 | $82.05 | +$1.88, the same contract |
| Nikkei | 58,644.63 (24 Nov) | 57,011.62 (25 Nov) | −2.78% |
| KOSPI | 5,006.03 (24 Nov) | 4,697.51 (25 Nov) | −6.16%, its lowest close since 13 Jan; Samsung −9.87%, SK Hynix −11.05% |
| PSEi | 5,353.07 (23 Nov) | 5,456.14 (24 Nov), 5,493.41 (25 Nov) | +1.93%, then +0.68%: a third straight gain |
| USD/PHP | 63.845 (23 Nov) | 63.775 (24 Nov), 63.675 (25 Nov) | Stronger on lower oil and bets on a BSP hike |
| FedWatch, December | 100% (19 Nov) | **97.8% (25 Nov), 2.2% for a hold** | Re-quoted at its five-day limit (MarketSpeaker; PANews); 96.4% and 99.8% are other prints |
| Treasuries | 4.92% (20 Nov) | Held | 23 Nov and 24 Nov reads disagree, 4.84% to 4.94%; the official curve was not readable |

**Releases:**
- **24 Nov, during the session:** the Conference Board's confidence index jumped to 103.3 from 91.9, its highest since
  January 2025.
- **25 Nov, after the 24 Nov close:**
  - October PCE 3.8% and core 3.3%, the most since November 2023, as expected;
  - Q3 GDP revised up to 4.3% from 3.4%, against 3.5% expected;
  - initial claims 189k against 200k expected.

  These are in no carried price yet. The calendar lists them until a US session on or after 25 Nov is carried (27 Nov).

**Gulf:** on 25 Nov the IRGC said two more tankers hit mines, and Iran's army a third. Iranian media said US drones were
shot down. None of it is independently confirmed. The geopolitics score holds at 1.22.

**What moved:**
- the volatility score, 1.0 → 1.22, which moves only the headline gauge: 2.26 → 2.28;
- the budget reading stays 2.93, so the budget holds at 25%;
- A, B, C and D keep their weights, figures and payouts, and C holds 67.5% in stocks against its 68% cap;
- the held-out re-run (25 Nov) matches all 29 recorded figures.

**Errors found and fixed:**
1. **Published since v132:** the Philippine note said the peso "firmed to 63.810 on 19 Nov". It printed `usdphp_prev`,
   which after v132's roll held 20 Nov's 63.81, beside the typed date 19 Nov; 19 Nov's close was 63.665. The figure now
   has its own key, `usdphp_19nov`, and the sentence carries 20, 23 and 24 Nov. A new engine check fails on any role key
   quoted beside a typed date (lesson 195).
2. The engine's and the audit's own-date close checks matched the peso's 63.675 at two decimals (63.67, 17 Nov's own
   close) and Brent's 91.40 inside FedWatch's "91.4%". Both now match a three-decimal close as printed and skip a figure
   followed by "%".
3. The monetary note's "it is fully priced" and "no read since October's CPI puts any weight on a hold" became false at
   97.8%, with a 2.2% hold. Both now quote the reading and its date.
4. The volatility summary still said "as the S&P fell into correction". It now describes the second close under 28.18.
5. The US note's "The consumer is the weak point" contradicted the Conference Board's jump. It now reads "split" and names
   both readings.
6. The geopolitics summary's "mined on 23 and 25 Nov" left "23" undated. It now writes both dates out.
7. "Monday's surge" became "23 Nov's surge" (lesson 194).
8. The calendar's 25 Nov entry still previewed September's figures. It now states the releases and that no carried price
   has them yet.

**Checks:** engine 274/274 (one added); audit 311/311; validator 28/28; held-out 29 compared, none differ; mutants 99/99 caught.

**Due before the next review:**
- New York's 25 Nov close. US Thanksgiving is 26 Nov (New York shut), and 27 Nov is a half day.
- The Bank of Korea decision on 26 Nov.
- The official 23 and 24 Nov Treasury curve.
- OPEC+ and the three funds' holdings on 29 Nov.
- On 30 Nov: January Brent's expiry, the month-end band review and the weekly full fund check.
- Asian Multi-Asset Income's 2025 payout record.
- The D stickiness rule, still awaiting the owner.

Not personal financial advice.

## 2026-11-24 — v134: every CAGR labelled "net total-return CAGR"

At the owner's instruction: "Update all portfolio to net total-return cagr". It follows the question "Is our net CAGR the
same as net total-return CAGR?", to which the answer was yes. Each forecast is built from total-return capital-market
assumptions (dividends and coupons included), after ATRAM's trust fee and the target fund's charge, with every payout
reinvested, in pesos. **Only the labels change; no figure moves.**

**Relabelled:**
- **Portfolios tab:**
  - the headline table's row;
  - the donuts, now a two-line label inside the ring (checked at phone width);
  - the lens and versus tables;
  - "who wins where";
  - C's and D's fund-count tables;
  - the feasible-set and stress notes;
  - the chart's tooltip.
- **Budget tab:** the steps note.
- **Funds tab:** the Side by side header, the slides' build-up rows and the correlated-sentiment note, so a fund's figure and
  a portfolio's read the same.
- **Fund notices:** six engine sentences.
- **Report tab:** "Method & limits", which now defines the term: after both fee layers, payouts reinvested and inside it,
  never on top; a paying fund's unit price grows by about its payout less; before tax.
- **Docs:** the README and the review command.

**Checks:** engine 273/273; audit 310/310 (the one check fewer than v133 is the last-review-scores check, which runs only
when a driver's note differs from the last commit); validator 28/28; mutants 99/99 caught.

Not personal financial advice.

## 2026-11-24 — v133: the review run from REVIEW_COMMAND.md at 08:30 UTC - two disputes held, the Gulf after the close

The owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md", 45 minutes after v132's 07:45 UTC
cut-off. Cut-off: Tuesday 24 Nov, 08:30 UTC. The data date stays 24 Nov. There is no market holiday, and New York's
24 Nov session had not opened.

**Sources.** This container reaches only package registries, so every primary site was refused by the proxy (403):
- the exchanges: Cboe, CME, ICE, PSE, KRX, JPX;
- the agencies: the US Treasury, the Fed, BLS, FRED, IMF PortWatch, the Bureau of the Treasury, PSA, BSP;
- uitf.com.ph, atram.com.ph, J.P. Morgan, Fidelity, Schroders.

All were read through search (lesson 155).

| Item | Status | Why |
|---|---|---|
| PSEi, USD/PHP 24 Nov | Held at 23 Nov (5,353.07; 63.845) | Manila's 24 Nov close was not reported by the cut-off |
| US Treasuries 23 Nov | Held at 20 Nov (4.92%) | The official curve was not readable. Market closes disagree: DealPlexus 4.92%, Investing.com 4.927, Reuters 4.94% (+2.4bp; the 2-year +7.4bp to 4.69%). Recorded as `ust_10y_disputed_23nov` |
| FedWatch, December | Held at 19 Nov (100%) | 23 Nov reads disagree: Gate 91.4% for a quarter-point and 8.6% for a hold, against CNBC's "roughly 98%". Recorded as `fed_hike_odds_dec_disputed_23nov`. A third figure, 93.2%, could not be traced to a source and is not used |
| Gulf | Added to the note | UKMTO's attack counts for October and November are the highest since the war began (the Jerusalem Post; ABC News). After the close, on 24 Nov, the US Treasury widened sanctions on Iran's exchange houses and shadow banking network (CNBC; Gulf News). The geopolitics score holds at 1.22: attacks are up but Brent keeps falling, so the evidence is not decisive |
| Releases | None since v132 | Next: US October PCE and Q3 GDP (second estimate) on 25 Nov |
| ATRAM notices | None found (v132's search, 24 Nov) | The weekly full check was done 23 Nov |

**Nothing moved.** The gauge is 2.26 and the budget reading 2.93, so the budget holds at 25%. A, B, C and D keep their
weights, figures and payouts. C holds 67.5% in stocks against its 68% cap.

**Wording fixed:** the 1-year valuation note read "4.7% from FactSet's price". It now reads "still 4.7% below FactSet's
price".

**Checks:** engine 273/273; audit 311/311; validator 28/28; mutants 99/99 caught (re-run after the engine change).

**Due before the next review:**
- Manila's and the peso's 24 Nov closes; New York, oil and the VIX for 24 Nov.
- The official 23 Nov Treasury curve, to settle `ust_10y_disputed_23nov`.
- A FedWatch re-quote, to settle `fed_hike_odds_dec_disputed_23nov`.
- US October PCE and Q3 GDP on 25 Nov; the Bank of Korea on 26 Nov; US Thanksgiving on 26 Nov.
- OPEC+ on 29 Nov; the three funds' holdings by 29 Nov.
- January Brent's expiry and the month-end band review on 30 Nov.
- Asian Multi-Asset Income's 2025 payout record, to replace the assumed 6%.
- The D stickiness rule, still awaiting the owner.

Not personal financial advice.

## 2026-11-24 — v132: full review to 24 Nov; the review command rewritten for the code, every tab and the payouts

At the owner's instruction: debug, code-review and sanity-check; hunt errors and fix them; clean up and keep the tabs
concise; re-verify the data and math, the 22 funds and their targets, every portfolio, the drawdown budget at 6 months,
1, 3, 5 and 10 years, the four analyses, the mixes and the payouts; and "Update this command prompt to cover everything in
programming, pages and tabs". Cut-off Tuesday 24 Nov, 07:45 UTC.

| Market | v131 | v132 | Note |
|---|---|---|---|
| S&P 500 / Nasdaq / Dow | 6,910.39 / 22,617.73 / 48,147.33 (20 Nov) | 7,237.17 / 24,089.56 / 49,595.31 (23 Nov) | +4.73% / +6.51% / +3.01%: Nvidia reinstated Jensen Huang; the S&P left correction (7.4% below its record, from 11.6%) |
| VIX | 35.89 | 26.62 | −25.83%; the first close back under 5 Nov's 28.18; the volatility score held at 1.0 (a second close under it moves it) |
| Brent | 92.57 | 89.37 | Its lowest close since August; Libya's Sharara line reopening |
| WTI | 83.98 (Dec) | 80.17 (Jan) | Across the roll; the January contract's 20 Nov settle, 83.41, is implied by its move |
| Nikkei | 56,436.65 (20 Nov) | 58,644.63 (24 Nov) | Tokyo shut on 23 Nov for Labor Thanksgiving Day; Advantest +12.5% |
| KOSPI | 4,708.54 (23 Nov) | 5,006.03 (24 Nov) | +6.32%; three other figures recorded as disputes |
| USD/PHP | 63.81 (20 Nov) | 63.845 (23 Nov) | 23 Nov's close confirmed by two sources (no longer withheld) |
| PSEi | 5,353.07 (23 Nov) | held | 24 Nov not out at the cut-off |
| Treasuries / FedWatch | 4.92% (20 Nov) / ~100% for December (19 Nov) | held | The 23 Nov curve was not published; Williams ruled out a half-point |

**What moved in the portfolios: nothing.** The gauge stays at 2.26 and the budget reading at 2.93, so the budget holds at 25%.
No driver score moved: each 6-month and 1-year reading was re-read and re-dated 24 Nov, and one relief session is not a new
path. A, B, C and D keep their weights and figures, and every payout is unchanged. The payouts were re-computed by hand, for
example C: 0.65 × 11.4 + 0.05 × 6.0 = 7.71% for the last 12 months and 8.36% for the next 12. C's stock share, 67.5%, is
inside its 68% cap.

**Errors found and fixed:**
1. The geopolitics note quoted a crude price as "that day"; undated quotes must equal the current Brent. Now "on 16 Nov".
2. The geopolitics summary quoted Brent's 89.37, which the full note did not carry. The 23 Nov sentence was added.
3. WTI rolled from December to January. December's last settle (83.98) is not January's prior, so the prior is now implied
   by the move (83.41), which closes v124's due item.
4. After the roll, the Nikkei's chain check (prior close + move = new close) failed until its prior was set to 20 Nov's
   56,436.65, Tokyo's last session before the 23 Nov holiday.
5. The peso's 63.845 printed as 63.84 or 63.85. It now prints to three decimals.
6. The volatility note said "OVERTAKEN" while the flag had cleared. The wording now follows the flag ("no longer overtaken").
7. The Dow's 20 Nov move was an input nothing read. It is now quoted in the US note.
8. The 6-month volatility note said "the S&P in correction" after the S&P left it. The phrase now follows the S&P's distance
   from its record.
9. The 1-year valuation note said "After the week's fall the S&P is near 17.4x", but the 17.4x already includes Monday's
   rebound. It now says the S&P is 4.7% below FactSet's price; the US note's "before the week's fall" now names 13-20 Nov.
10. The README said every portfolio holds 20-35% Asian Multi-Asset Income. C holds 5%, D 20%, A and B 25%.
11. The review command still described the retired three-fund C. Its section map also pointed C's payout rows at the budget
    step.
12. The driver reading dates and the held-out run date lagged the data date. Both were re-dated, and the held-out script was
    re-run: its 29 recorded figures match.

**The review command (monitoring/REVIEW_COMMAND.md), rewritten:**
- a step for the dividend payouts: the payers and their schedules, the rates for the last 12 months, 2025 and the next 12,
  a hand recomputation, and the "inside the CAGR, never on top" rule;
- C's current rule: two to five of the income funds and the money market, no main fund and no cap, at most 110 less the
  age in stocks;
- a step for the code: each file and command, and a code-review checklist covering inputs read by name, date-keyed notes,
  rolling series, shared rules, half-up rounding, conditional wording, the page's ids and fold, and privacy;
- the 6-month span named in the budget step;
- the ask-before list extended to C's set, the age rule and the payout basis;
- the report-back extended to C's stock share and the payouts;
- the map of all thirty sections on five tabs, re-pointed to the renumbered steps.

**Funds:** no ATRAM or target-manager notice found on 24 Nov. The weekly full check was done on 23 Nov (v124) and is not
due.

**Checks:** engine 273/273; audit 311/311; validator 28/28; mutants 99/99 caught.

Not personal financial advice.

## 2026-11-23 — v131: Portfolio C capped in stocks by the owner's age (110 less it)

At the owner's instruction: "Update also portfolio C with my current age born [date in the engine only]". Asked how the age should shape
C, the owner chose stocks at most 110 less the age: 68% at 42 today, 67% from 30 Dec, a point less each birthday.

| Portfolio C | Before (v125-v130) | Now |
|---|---|---|
| Mix | 65% Nasdaq Equity Income, 35% Asian Multi-Asset Income | 65% Nasdaq Equity Income, 30% Peso Money Market, 5% Asian Multi-Asset Income |
| In stocks | 82.5% | 67.5% (cap 68%) |
| 1/3/5/10-year net CAGR / drawdown | 7.07% / −25.0% | 6.61% / −20.9% |
| Return per unit of drawdown | 0.283 | 0.316, the highest of the four |
| Payout, last 12 months / next 12 (forecast) | 9.51% / 10.16% | 7.71% / 8.36% |

**Why this mix:** a fund's stock share is its equity share (Asian Multi-Asset Income half, the other payers whole, the money
market none). Within 68%, keeping Nasdaq Equity Income at 65% and holding cash returns more (6.61%) than swapping it for Asian
Multi-Asset Income (35% / 65% at 6.56%, which pays more: 7.89%). The cap, not the drawdown budget, now binds: C's mix is the
same at every budget step from 21% to 30%.

**What changed:** engine `OWNER_BIRTH`, the age on the review date, `C_EQUITY_CAP`, `c_stock_pct()`, the cap in `c_mixes()`,
and `age`, `age_rule`, `equity_cap`, `cap_next_date`, `stock_pct` on `portfolio_c` (the birth date itself is not in the
page's data); one check added (273). Page: C's lede states the rule, the cap now and from the next birthday, and C's stock
share; the method note, the Report card and the verdict mention it. Audit: the age re-derived from the birth date in the
engine source and the review date, the cap held in C's own generator, its what-ifs and steps (310). Validator: one check
(28). Mutants: two added (99). Docs: README, register, review command, lesson 193.

**Checks:** engine 273/273; audit 310/310; validator 28/28; mutants 99/99 caught.

Not personal financial advice.

## 2026-11-23 — v130: payout, last 12 months vs next 12 months, as a versus table

At the owner's instruction: "Update dividend payout 12 ttm vs dividend payout 1yr forecast in all 4 portfolios", then
"Make it vs".

| On ₱1,000,000 | Last 12 months | vs | Next 12 months (forecast) | Change |
|---|---|---|---|---|
| A | 5.49% · ₱54,900 | vs | 5.84% · ₱58,400 | +0.35pp · +₱3,500 |
| B | 5.49% · ₱54,900 | vs | 5.84% · ₱58,400 | +0.35pp · +₱3,500 |
| C | 9.51% · ₱95,100 | vs | 10.16% · ₱101,600 | +0.65pp · +₱6,500 |
| D | 6.90% · ₱69,000 | vs | 7.40% · ₱74,000 | +0.50pp · +₱5,000 |

**The forecast** is each payer's latest payout rate, annualised - what the next 12 months pay if the rates hold: Nasdaq
Equity Income 12.4% (J.P. Morgan's 12.37% for September; DivvyDiary 12.88% after November's payout), against 11.4% over the
last 12 months; Asian Multi-Asset Income 6.0% (its target's set rate); Global Dividend 2.4% (DivvyDiary); Asia Equity
Opportunity none found. The rise is all Nasdaq Equity Income: its monthly payouts have been running above its 12-month
average. Not guaranteed: a covered-call fund's income moves with volatility, and a set-rate fund can cut its rate.

**What changed:** engine `fwd`, `fwd_sources` on each payout record, `fwd_pct`, `fwd_per_1m`, `fwd_change_pp`,
`fwd_missing` in each portfolio's income, `payout_fwd_basis`; one check added (272). Page: the headline table's two payout
rows now give the forecast and the change (2025 moved into the card's folded detail); the income card opens with the versus
table, its fund-by-fund tables (2025, last 12 months, next 12 months) folded under "Fund by fund, and 2025". Audit (309) and
validator (27) checks added; mutants two added (97). Docs: README, register, review command.

**Checks:** engine 272/272; audit 309/309; validator 27/27; mutants 97/97 caught.

Not personal financial advice.

## 2026-11-23 — v129: the payout over the last 12 months against the year before; v127's 1-year return retired

At the owner's instruction: "Update dividend payout 12 ttm vs dividend payout 1yr past in all 4 portfolios not the past 1yr
return".

| | A | B | C | D |
|---|---|---|---|---|
| Payout yield, last 12 months (est.) | 5.49% | 5.49% | 9.51% | 6.90% |
| Payout yield, 2025, today's weights (est.) | 5.18% | 5.18% | 8.93% | 6.45% |
| Change | +0.31pp | +0.31pp | +0.58pp | +0.45pp |
| On ₱1,000,000: last 12 months / 2025 | ₱54,900 / ₱51,750 | ₱54,900 / ₱51,750 | ₱95,100 / ₱89,250 | ₱69,000 / ₱64,500 |
| Held in a fund whose 2025 rate is assumed | 25% | 25% | 35% | 20% |

**Each payer's 2025 rate** (from its target, as this year's): Nasdaq Equity Income 10.5% (Parqet 10.45%; justETF's 9.63% on its
own price basis disputed; DivvyDiary USD 2.66 paid), against 11.4% now; Asian Multi-Asset Income 6.0% ASSUMED (no 2025 record
found; its target pays a set 6% a year on the 2026 record dates found); Global Dividend 2.4% (Fidelity 2.37%, POEMS 2.34%);
Asia Equity Opportunity none found. Calendar 2025 overlaps the last 12 months by December 2025. So all of each portfolio's
rise comes from Nasdaq Equity Income paying more.

**Retired:** v127's 1-year return rows - `jepq_ucits_1y_*`, `FUND_1Y`, `ret_1y_*`, `fund_1y`, their checks, page rows and table,
mutants and register row (kept as history).

**What changed:** engine `prior`, `prior_sources`, `prior_assumed` on each payout record, `prior_pct`, `prior_per_1m`,
`change_pp`, `prior_missing`, `prior_assumed_w` in each portfolio's income, `payout_prior_label`; the check replaced (271).
Page: the headline table's two rows and the income card's rows now compare the two years, with a fund-by-fund table. Audit
(308) and validator (26) checks replaced; mutants: two replaced (95). Docs: README, register, review command, lesson 192.

**Checks:** engine 271/271; audit 308/308; validator 26/26; mutants 95/95 caught.

**Due:** Asian Multi-Asset Income's 2025 payout record, to replace the assumption; Asia Equity Opportunity's 2025 yield.

Not personal financial advice.

## 2026-11-23 — v128: house clean-up; every tab made concise

At the owner's instruction: "Do house clean up and make the page/tabs concise."

**Concise.** Visible words per tab (phone width, everything folded closed), before → after:
Portfolios 3,450 → 2,180; Budget 1,945 → 983; Report 1,924 → 1,364; Macro 1,697 → 1,474; Funds 2,548 → 2,483 (its
tables and fund slides). Nothing was deleted:
- A fold runs once the page has rendered: any paragraph or list item over 60 words keeps its opening sentence and folds
  the rest under "More", inside the same element; an element split by the fold keeps its id on the shown part only.
  45 folds today.
- The Portfolios lede now gives each portfolio's rule and result in a line (A, B, C, D), the method under "How"; C's and
  D's ledes lead with what they hold and return; the Budget lede leads with the budget in force and the reading, its
  history under "How".
- The held-out funds' what-ifs moved under the list's toggle; C's payout table shows what each fund pays from, its
  sources under "Sources"; the income note opens with its takeaway.

**House clean-up.**
- Code: no unused engine function or constant, page helper, harness name or orphan style found (scanned).
- Files: 144 stale scratch files removed (one-off edit scripts, old data snapshots, old page copies, old logs and
  screenshots), 12 MB to 784 KB; the reusable page-check scripts and the latest run logs kept. Caches stay git-ignored.

**Checks:** engine 271/271; audit 308/308; validator 26/26 (one added: no paragraph shows more than 90 words before its
"More"); mutants 95/95 from v127 (neither the payload nor the audit changed).

Not personal financial advice.

## 2026-11-23 — v127: each portfolio's payout beside its 1-year return

At the owner's instruction: "Update payout 12 ttm vs 1yr in all 4 portfolios". Asked what "1yr" means, the owner chose
the 1-year return.

| | A | B | C | D |
|---|---|---|---|---|
| Payout, trailing 12 months (est.) | 5.49% | 5.49% | 9.51% | 6.90% |
| 1-year return, unit price, to 11 Nov | 15.62% | 15.62% | 15.28% | 15.74% |
| 1-year return with the payout (approx.) | 21.11% | 21.11% | 24.79% | 22.64% |
| The payout's share of it | 26% | 26% | 38% | 30% |

**Each held fund's 1-year unit-price return to 11 Nov** (uitf.com.ph's ROI-YOY, read through search, one source each):
Peso Money Market 2.84% (row date not shown), Global Technology 23.99%, Global Health Care 17.24%, Global Infra Equity
15.90%, Asian Multi-Asset Income 14.25%. Nasdaq Equity Income has no year of its own (launched January 2026): a stand-in of
15.83%, its target's 9.87% in dollars (ETF Atlas, NAV-based, one source), carried into pesos by the dollar's 6.79% 1-year
gain, less its 1.50% trust fee. Global Dividend, Global Equity Opportunity, Global Consumer Trends and Global Allocation have
no 11 Nov figure; none of A-D holds them.

**Read with care:** the unit-price table leaves the payouts out, so the payout is added beside it, approximately. The date is
before the week to 20 Nov, when the Nasdaq fell 10.0%: the equity funds' figures are lower now. A past year is not a forecast.

**What changed:**
- Engine: `jepq_ucits_1y_usd` and its date, `FUND_1Y`, the stand-in, and `ret_1y_pct`, `ret_1y_total_pct`,
  `payout_share_pct` in every portfolio's `income`; `fund_1y` and `ret_1y_date` in the payload. One check added: 271.
- Page: two unranked rows in the headline table; three rows and a fund-by-fund table in the income card, now titled
  "Income paid, trailing 12 months, against the 1-year return"; the note gives the basis, date and stand-in.
- Audit: each portfolio's 1-year figures and the stand-in re-derived (308); the v126 income check compares its own keys.
  Validator: the rows and the fund table show the payload's figures (25). Mutants: two added: 95.
- Docs: README rows, a register row, the review command, lesson 190.

**Checks:** engine 271/271; audit 308/308; validator 25/25; mutants 95/95 caught.

**Due:** re-read the 1-year figures after the sell-off (a date after 20 Nov, every held fund on it); a second source for each.

Not personal financial advice.

## 2026-11-23 — v126: every portfolio shows its trailing-12-month payout

At the owner's instruction: "Add each portfolio their annual dividend pay out ttm".

**The figures (estimated; on ₱1,000,000):**

| | A | B | C | D |
|---|---|---|---|---|
| Payout yield, trailing 12 months | 5.49% | 5.49% | 9.51% | 6.90% |
| A year | ₱54,900 | ₱54,900 | ₱95,100 | ₱69,000 |
| A year, net of ATRAM's trust fee | ₱45,900 (4.59%) | ₱45,900 (4.59%) | ₱80,100 (8.01%) | ₱58,500 (5.85%) |
| Paid each month / each quarter | ₱3,325 / ₱3,750 | ₱3,325 / ₱3,750 | ₱6,175 / ₱5,250 | ₱4,750 / ₱3,000 |
| Held in funds that pay nothing | 40% | 40% | 0% | 30% |

**Why "estimated":** no ATRAM fund's own payout rate was found - its fact sheets' distribution tables did not come through
search. Each paying fund is read at its target fund's trailing-12-month distribution yield, which each feeder says it aims
to pass on:
- Nasdaq Equity Income 11.4%, monthly (Parqet 11.39%; ETF Atlas 11.49%; J.P. Morgan's notice: monthly payouts this year
  8.88-16.12% annualised; ATRAM's launch: 9-11% historically).
- Asian Multi-Asset Income 6.0%, quarterly (Investing.com 5.95%; HSBC's copy of Schroders' factsheet, 6% a year).
- Asia Equity Opportunity 2.7%, quarterly (Investing.com 2.71% - one source).
- Global Dividend 2.3%, quarterly (Fidelity's factsheet 2.30%; Hargreaves Lansdown 2.30%; Investing.com 2.23%).
- Nothing from Global Technology, Global Health Care, Global Infra Equity, Global Equity Opportunity, Global Consumer
  Trends or Global Allocation (on no income-paying list found - one source), or from the money market.
- The net row subtracts each fund's carried trust fee, since whether ATRAM pays out before or after it is not published.

A payout is part of each fund's return, not added to it. Nasdaq Equity Income pays ~11.4% against a 7.68% forecast, so its
unit price is expected to drift down; the page says so.

**What changed:**
- Engine: `FUND_PAYOUT` (all eleven funds; C's `C_PAYOUT` now reads from it), `port_income()`, `income` on every
  portfolio, `fund_payout` and `payout_ttm_date` in the payload. Two checks added: 270.
- Page: two unranked rows in the headline table, an "Income paid, trailing 12 months" card fund by fund, and C's payout
  table shows each fund's yield and its sources.
- Audit: the payout records and every portfolio's income re-derived (307). Validator: the card and the headline rows
  show the payload's figures (24). Mutants: three added (a portfolio's payout off, a net yield off, a non-payer given a
  yield): 93.
- Sources: Parqet, ETF Atlas, J.P. Morgan's distribution notice, Investing.com (three pages), Fidelity's factsheet,
  Hargreaves Lansdown.
- Docs: README table rows, a register row, the review command (re-read the yields in the weekly fund check), lesson 189.

**Checks:** engine 270/270; audit 307/307; validator 24/24; mutants 93/93 caught.

**Due:** read ATRAM's own distribution tables when reachable and replace the targets' yields; a second source for Asia
Equity Opportunity's yield and for the non-payers.

Not personal financial advice.

## 2026-11-23 — v125: Portfolio C re-set as the dividend-income portfolio

At the owner's instruction: "Update portfolio C to be a dividend income paying portfolio from the 22 atram lists".
Asked before building, the owner chose: the four income payers plus Peso Money Market as a cash buffer; no main fund;
the same growth rule; two to all of the funds, the rule choosing the count.

**Which funds pay income (two sources for "pays"):**
- Nasdaq Equity Income, monthly (BusinessWorld; the Daily Tribune - launch reports of 28-29 Apr 2026 that may rest on one
  ATRAM release; its target's share class distributes, justETF).
- Asia Equity Opportunity, quarterly (First Metro Securities' list of income-paying funds; an ATRAM unit income distribution
  notice of 22 Oct 2026, via Etiqa; its 2021 KIIDS said monthly).
- Global Dividend, quarterly (First Metro Securities; its 2021 KIIDS records payouts, then monthly). The frequency rests on
  one current source.
- Asian Multi-Asset Income, quarterly (First Metro Securities; PhilBizNews' launch report, Sep 2022).
- Paying but held out, fees not confirmed: Global Bond Income, Global Multi-Asset Income (monthly; DragonFi), US Multi-Asset
  Income. The owner's admission standard of 21 Oct is unchanged, so they stay out of every portfolio.
- Paying nothing: Peso Money Market (the cash buffer, allowed), Global Technology, Global Health Care, Global Infra Equity,
  Global Equity Opportunity, Global Consumer Trends, Global Allocation.

**The rule:** two to five of those five funds, each at least 5%, on the 5% grid; no main fund, no single-fund cap, cash
allowed but not required. The highest net CAGR on B's 1/3/5/10-year view inside the band's budget, a shallower drawdown
deciding exact ties and then fewer funds. Payouts count inside each fund's net CAGR, as if reinvested, not on top of it.

**The pick:** **65% Nasdaq Equity Income, 35% Asian Multi-Asset Income, 7.07% / −25.0%** on the 1/3/5/10-year view
(7.19% / −24.9% on the 10-year), 0.06pp a year below B. 10,621 mixes, 7,565 inside the budget, one at the best CAGR.
- Each count's best: two 7.07%; three 7.05% (adding 5% Asia Equity Opportunity); four 7.03%; five 7.02%.
- It holds no cash: the two funds fit inside the budget without it.
- It sits at the budget's edge (−25.0%), and 65% in one fund is past the 35% cap A and B keep.
- Was (v111-v124): 70% Nasdaq Equity Income, 25% Peso Money Market, 5% Global Technology, 6.94% / −24.8%.
- A, B and D did not move: C's search is its own.

**What changed:**
- Engine: `C_FUNDS` (five funds), `C_PAYOUT` (each fund's payout record and sources), `C_HELD_OUT_INCOME`, `c_mixes()`
  (two to five funds, no main fund), `C_BY_COUNT` (each count's best) in place of the table by Nasdaq weight; the payload's
  `portfolio_c` carries `payout`, `held_out_income`, `n_funds`, `min_funds`, `max_funds` and `by_count`, and no `fund` or
  `by_q`. Two engine checks rewritten, one added (the payout records): 268.
- Page: C's section shows what each fund pays and its sources, then the best mix at each number of funds; the Portfolios
  lede, the Report's C card, the cash sentence, the one-sentence verdict, the frontier and the lenses describe the income C.
- Audit: C re-picked from its own set-then-split generator, each count's best re-derived, the set held to the payout records
  and every what-if held to the set. Validator: C's section states its mix, marks its count, and prints each fund's payout
  and sources. Mutants: three C mutants replaced by four (a non-paying fund in C, C moved to another count's best, a
  count's shallowest mix off, a payout record lost): 90.
- Sources: First Metro Securities, the Daily Tribune, PhilBizNews, Etiqa and DragonFi added; BusinessWorld's launch report and
  the 2021 Global Dividend KIIDS were already on the list.
- Docs: README, the register (a new C row; the three-fund row kept as history), the review command (the weekly fund check
  re-confirms each income fund's payout), runbook lesson 188.

**Checks:** engine 268/268; audit 305/305; validator 23/23; mutants 90/90 caught.

**Due:** re-confirm Global Dividend's quarterly frequency from a second current source; the rest of v124's due list stands.

Not personal financial advice.

## 2026-11-23 — v124: Monday's Asian sessions rolled, the weekly fund check, and a stale what-if record fixed; no score, budget or pick moved

At the owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md".

**Pre-flight.**
- Cut-off: 23 Nov, 10:53 UTC.
  - Closed and rolled: Seoul's and Manila's 23 Nov sessions, and the 23 Nov T-bill auction.
  - Not yet closed, held at 20 Nov: New York, the VIX, Treasuries, and the Brent and WTI settles.
  - Tokyo was shut (Labor Thanksgiving Day; JPX).
- Sources: search results only. There is no direct page fetch, and uitf.com.ph and the agencies' sites are blocked.
- Periodic items: this is the first review of the week, so the full fund check is due (below). The month-end band
  review is due 30 Nov; January Brent expires the same day.

**Markets, two sources each:**
- **KOSPI** 4,708.54, −161.42 (−3.31%) on 23 Nov (Seoul Economic Daily; the Kyunghyang Shinmun; SBS).
  - Its lowest close since 13 Jan.
  - It was down about 5% during the session, which set off a sell-side sidecar, before institutions bought.
  - The Kosdaq fell 1.58% to 635.45, its lowest close since December 2024.
- **PSEi** 5,353.07, +46.09 (+0.87%) (the Inquirer; Bloomberg's quote).
  - It touched 5,419.49 but could not hold 5,400.
  - Trading Economics' 5,399 is an intraday print and not carried.
- **T-bills, 23 Nov auction:** 6.584% / 6.758% / 6.956%, up 1.7 / 1.0 / 2.4bp, a 14th straight weekly rise (Context.ph;
  BusinessWorld; the Chronicle, whose 182-day 6.578% is a misprint).
  - P31.4bn was awarded of a P35bn offer, cut from P45bn, on P69.2bn of tenders.
  - This moves only the risk-free rate in the Sharpe-like ratios, by 0.002. No fund forecast moved.
- **Peso HELD at 20 Nov's 63.81.** 23 Nov's 63.845 is in BusinessWorld only; Trading Economics' 63.849 is a live quote.
  The note quotes it as not carried.
- **The year-1 and six-month driver readings** were re-read on 23 Nov's evidence and re-dated (the checks require
  it). None moved: Seoul's fall and the bill rates fit the readings, and New York, the VIX and oil have not traded.
- **Not carried:**
  - Brent in Asian trade on Monday (about $92.7, a quote, not a settle).
  - Tehran's "the Strait will be safe if its demands are met" (one source).

**The weekly full fund check (search results only):**
- **Notices.**
  - No ATRAM notice was found.
  - Fidelity's notices of 9 and 11 Nov concern liquidity tools and swing pricing for other funds.
  - Its notices of 10 and 12 Nov list Global Dividend share classes, but their text cannot be read through search.
    They are recorded as open, to be read when a page can be fetched.
  - No notice was found from HSBC, Invesco, Allianz, Schroders or BlackRock, or for J.P. Morgan's Nasdaq ETF.
- **Trust fees:** no change found; the 16-17 Nov check stands.
- **Top-10 holdings** (three funds reach their 60-day bound on 29 Nov):
  - Global Technology: Fidelity's 31 Oct factsheet, as a search snippet.
  - Global Dividend: Trustnet's 31 Oct list.
  - Nasdaq Equity Income: no 31 Oct list, only a 14 Oct snapshot on StockAnalysis.

  Each is one source, and a second search could not confirm the Global Technology weights, so the 30 Sep lists stand.
  **Due by 29 Nov.** If no second source is found by then, either the manager's own factsheet alone is carried as
  primary, or the section is flagged stale; that is the owner's decision.
- **The 1-year gap test** was not run: uitf.com.ph is blocked.
- **The held-out what-if** was re-run (below).

**Error found and fixed: the held-out what-if record had been stale since v119.**
- The engine carries the held-out script's results as typed figures, shown on the Portfolios tab and in Global
  Infra Equity's target note. After v119 changed Asian Multi-Asset Income's forecast, the run gave different
  weights, but the record was only re-dated:
  - US Equity Opportunity at the 1.50% peer fee: B's share is 10%, not 0.
  - US Equity Opportunity at the 1.20% listed fee: D's share is 5%, not 10%.
  - Global Bond Income at the 1.59% retail target charge: D's share is 5%, not 10%.
  - Global Infra Equity at a 1.00% target charge: B's CAGR is 7.08%, not 7.09%.
  - Global Infra Equity at 1.10%: D holds 15%, not 10%, at 7.14%, not 7.15%.
- The page printed the older run from v119 to v123, and every check passed: the check asked only for limits and a
  date.
- **Fixed:** the record is corrected, and `model/heldout_sens.py` now compares all 29 recorded figures with what it
  computes, and fails on any difference.

**Near-ties:** A, B and C each have one best mix; **D is a three-way tie at 7.19%**.

**Unchanged:**
- The gauge, 2.26.
- The budget gauge, 2.93: hold at 25%, all three guards blocking.
- A 7.24% / −24.9%.
- B 7.13% / −24.9%.
- C 6.94% / −24.8%.
- D 7.19% / −24.9%.
- Nasdaq Equity Income, unchanged.

**Checks:** engine 267/267; audit 305/305; validator 23/23; held-out record 29/29; mutants 89/89 caught.

**Due before the next review:**
- New York, oil, the VIX and Treasuries at 23 Nov.
- January WTI's 20 Nov settle and chain.
- Tokyo's 24 Nov session.
- The peso.
- The three funds' holdings, by 29 Nov.
- Fidelity's 10/12 Nov Global Dividend notices.
- US Thanksgiving on 26 Nov.
- January Brent's expiry and the month-end band review, on 30 Nov.

Not personal financial advice.

## 2026-11-22 — v123: the review run from REVIEW_COMMAND.md - no session since 20 Nov; one date corrected; nothing moved

At the owner's instruction: "Run the ATRAM review in monitoring/REVIEW_COMMAND.md".

**Pre-flight.**
- Cut-off: 22 Nov, 08:34 UTC, a Sunday, hours after v122. No session has closed since 20 Nov anywhere carried: New
  York, Manila, Tokyo and Seoul, the Brent and WTI settles, and Treasuries.
- Sources: search results only. There is no direct page fetch in this session, so the exchanges', agencies',
  uitf.com.ph's and ATRAM's own pages were read through search results.
- Periodic items: the weekly full fund check falls on Monday's review (last done 16-17 Nov); the month-end band
  review is due on 30 Nov; no quarter-end roll is due.
- Holidays and contract dates the next roll crosses:
  - Tokyo is shut on Mon 23 Nov, Labor Thanksgiving Day, with JPX's group-wide disaster-recovery test on 21-23 Nov
    (JPX's calendar and holiday-trading page; FinanceCalendar).
  - US Thanksgiving is Thu 26 Nov.
  - January WTI is the front month from 23 Nov.
  - January Brent expires Mon 30 Nov (ICE's rule: the last business day of the second month before; no expiry
    page found).

**Error found and fixed.** v122 dated the Kharg tanker convoy with the 21 Nov Bahrain attack, "since the 20 Nov
close". The convoy is reported from 20 Nov (Euronews, 20 Nov; Iran International), so it belongs to the session carried.
No Iranian official has confirmed it, and it has not sailed.
- The geopolitics note and summary now date the convoy to 20 Nov, and keep the Bahrain attack after the close.
- CLAIMS' Gulf row is corrected.
- Geopolitics is HELD at 1.22.

**Searched again, nothing new in two sources:**
- No US response to the Bahrain attack; CENTCOM's "no impacts to American forces" is from an earlier strike.
- No convoy sailing.
- No ATRAM UITF notice. A PSE disclosure for an ATRAM "AETF" (NAV per share 93.40 on 18 Nov) is an exchange-traded
  fund, not in the 22-fund list.
- January WTI's 20 Nov settle is not in two sources. The next roll needs it to chain January's first move.

**Near-ties (the command's new rule):** A, B and C each have one best mix. **D is a three-way tie at 7.19%**: the
shallower drawdown decides, and a 0.01pp nudge can swap Health Care and Infra by 5%.

**Unchanged:**
- The gauge, 2.26.
- The budget gauge, 2.93: hold at 25%, all three guards blocking.
- A 7.24% / −24.9%.
- B 7.13% / −24.9%.
- C 6.94% / −24.8%.
- D 7.19% / −24.9%.
- Nasdaq Equity Income, unchanged.

**Checks:** engine 267/267; audit 305/305; validator 23/23; mutants 89/89 caught.

**Due before the next review:**
- Roll Monday's Seoul and Manila sessions and New York's; Tokyo resumes on 24 Nov.
- January WTI's 20 Nov settle, and its chain.
- The weekly full fund check.
- Three funds' holdings, which reach the 60-day bound on 29 Nov.
- Brent's January expiry on 30 Nov.
- The 30 Nov month-end band review.

Not personal financial advice.

## 2026-11-22 — v122: the review made to cover every tab; weekend Gulf escalation noted, two calendar events added, a calendar-clock bug fixed; no score, budget or pick moved

At the owner's instruction, the full review again, and: "Can you make this better and recommended. Make it cover
everything in the pages/tabs."

**The review command, made to cover every tab.** `monitoring/REVIEW_COMMAND.md` is the owner's standing review command.
It was last updated on 17 Nov (v112) and had gone stale:
- it still said "geopolitics above 2.0" (1.44 on 1-5 since v119);
- it gave the budget gauge's spans as 1/3/5 years at 20/40/40;
- it did not say that the drivers and regions are now on 1-5.

It is brought up to date, and it now has:
- **a map of all thirty sections on the five tabs**, each with the step that covers it;
- a rule for news after the cut-off: in its note, marked as in no price yet; a score moves only on decisive evidence;
- a rule for near-tie picks: flag them, say what would flip them, and call a tie-break a tie-break;
- the calendar's shared US-clock rule;
- the Report's setup figures and "Method & limits" by name;
- a page check that every section renders.

The owner's own list left out these sections, now named in the map:
- the correlation matrix;
- the look-through and stock-level holdings;
- the feasible set;
- the stress tests;
- the peso values;
- the drawdown model;
- the Report's live figures, calendar, sources and limits.

**Checks added for the sections only the engine checked:**
- **Audit (+6):**
  - the Feasible-set frontier re-derived from every one of the 322,725 mixes (each point from its weights, each
    point efficient, B on it);
  - the best pure ratio as the true maximum;
  - the correlation matrix positive semi-definite, with the Funds tab's four-fund copy as its corner;
  - the volatility term structure re-derived from its own rows;
  - each catalyst's clock.
- **Validator (+1):** every one of the thirty sections renders after its tab is opened, none is a stub, and nothing in
  them is left empty.
- **Mutants (+4):** `m_front`, `m_volts`, `m_corrpsd`, `m_catclock`.

**New, in two sources or more:**
- **Gulf, 21 Nov, after the 20 Nov close and so in no price.**
  - Iran fired two waves of drones and missiles at US bases in Bahrain. Bahrain said it intercepted several, and that
    a fire broke out at a civilian industrial compound, with no injuries.
  - Iran is assembling a convoy of more than 14 tankers near Kharg Island to run the US blockade, and warns of a
    "fierce military response" (Euronews; Outlook India; the Jerusalem Post).
  - The IRGC's claims of hits on US radars and an F-16 are denied by US Central Command and not carried.
  - Geopolitics is **HELD at 1.22** until a market has priced it. The note says a clash with the convoy or a strike on
    Gulf energy facilities would cut it.
- **Calendar:**
  - ADDED the OPEC+ ministerial meeting on Sun 29 Nov, which sets the 2027 output framework (OPEC's 1 Nov
    statement; Reuters, via Engineering News; FinanceFeeds).
  - ADDED the US November jobs report on Fri 4 Dec, the last before the Fed (the BLS's schedule; FinanceCalendar;
    ForexFundamentals).
  - Not added: Philippine November CPI (no release date in a schedule found) and US November CPI on 10 Dec (one
    source).

**Errors found and fixed:**
1. **The engine and the audit disagreed on which calendar events are American.**
   - The engine read "Fed decision" alone against the US session, and so read the 25 Nov PCE against Asia's clock.
   - The audit's pattern missed "Fed decision".
   - On the next weekday Asia's data led New York's, each would have retired a different event a day early. Both
     passed today only because the two clocks agree.
   - One rule now decides: the engine publishes each catalyst's clock, and the audit holds it to its own pattern.
2. **The standing review command was stale** in three places (above).
3. **A hypothetical score typed into a note** ("would take this score to 1.11") was caught by the audit's
   every-number-traces rule before publishing, and reworded.

**Searched again:** FactSet's 20 Nov edition, a 20 Nov VIX board, a newer CAPE and a November Hormuz flow figure; none
is in two sources. No ATRAM notice. The three wide tables on phone (the trend table, the correlation matrix, the
held-out what-if) scroll inside their own frames; the page does not scroll sideways.

**Unchanged:**
- The gauge, 2.26.
- The budget gauge, 2.93: hold at 25%, all three guards blocking.
- A 7.24% / −24.9%.
- B 7.13% / −24.9%.
- C 6.94% / −24.8%.
- D 7.19% / −24.9%, a three-way tie at the best CAGR.

**Checks:** engine 267/267; audit 305/305; validator 23/23; mutants 89/89 caught.

**Due next:** the holdings of three funds reach their 60-day bound on 29 Nov; Monday's Asian sessions are the first to
price the weekend.

Not personal financial advice.

## 2026-11-21 — v121: full review the same Saturday - one Gulf development, a transit count refreshed a day before its bound, six dead figures retired; no score, budget or pick moved

At the owner's instruction, the full review again:
- debugging, code review and a sanity check;
- a hunt for errors, and a clean-up;
- re-research and re-verification of the data and math, the 22 funds, every portfolio, the budget at
  6 months, 1, 3, 5 and 10 years, the four analyses at 1, 3, 5 and 10 years, and the mixes and fund counts.

No market has traded since Friday 20 Nov's close, so no price could roll. This pass re-searched what v117 and v118
held back, and turned on the code changed today (v119-v120).

**New, in two sources or more:**
- **Gulf, 20 Nov.** Trump said his next move on Iran might not come until 2027 ("not rushing into any decision").
  He also said, without evidence, that Iran may be working on chemical or biological weapons, which Tehran denied
  (CBS News; Time; Gulf News). This is in the geopolitics note and summary.
  - Geopolitics is **HELD at 1.22**: a deferred decision is not an opening of the Strait.
  - The tanker attacks go on, and PortWatch still counts almost no transits.
- **IMF PortWatch's Hormuz count**, refreshed a day before the 8 Nov reading's 14-day bound. Its newest published
  day is 15 Nov: **2 transits** against the 85 baseline, a 98% drop (Straits Daily Brief, 19 Nov; the PortWatch
  column of hormuz.now's table). hormuz.now's own AIS count, 6, is another measure and is not carried.

**Searched again, still not in two sources:**
- FactSet's 20 Nov edition, so 18.3x stands.
- A 20 Nov VIX futures board or VIX3M, so the 19 Nov board stands.
- A newer CAPE, so 38.9 stands. The 40.3 in a CFA Institute post of 18 Nov is September's figure.
- A November Hormuz flow figure two sources agree on. A US official's 28 million barrels on 18 Nov is in the
  Jerusalem Post and its reprints only.
- FedWatch's 96.9% for a quarter-point (BigGo Finance). A hike by December is still 100% priced.

No ATRAM notice dated November was found. Global Health Care's September fact sheet was posted on 14 Nov. Fees
stand from the 16-17 Nov full check.

**Errors found and fixed:**
1. **Six derived VIX figures were published and read by nothing:** `vix_spike_retraced_pct`,
   `vix_latest_chg_dp`, `vix_episode_high`, `vix_episode_high_date`, `vix_series_start` and `vix_strip_gap`.
   - The first was written for v98's "71% of the 5 Nov jump given back". With the VIX above its 5 Nov close it
     read **−67%**, a "retrace" that is a new high, and its audit check kept passing.
   - All six are retired, with that check and its mutant `m_retr`.
   - A sweep found 49 other inputs that nothing reads by name. They are the disputed prints the engine's comments
     cite as the record of each dispute, and they stay.
2. **The runbook described a model that no longer exists:**
   - "Drivers and regions are researched on 1–10" (stale since today);
   - "each fund's volatility tilt is gap × sensitivity ... `VOL_SENS`" (retired in v107);
   - "the one function `pick()`" (the selector is `_Pick`, and it chooses C and D too).

   All three are rewritten.
3. **The budget gauge's macro part rounded half-even, its valuation part half-up.** Since v119 the macro part used
   Python's `round()` and the valuation part the half-up `rnd()` every printed CAGR uses. Both are half-up now, in
   the engine and in the audit. No figure moved: there was no tie.
4. **Stale 1-10 wording in the engine's comments:**
   - the regional section's header;
   - the tilt transmission's "5.5 neutral" and its worked example.

   The published last-review label still said "v117" while the scores are v120's; it now says "v120" (the scores
   are unchanged).

**Coming up:** three funds' holdings (Nasdaq Equity Income, Global Technology, Global Dividend, as of 30 Sep)
reach their 60-day bound on 29 Nov. The October fact sheets are due before then.

**Unchanged:**
- The gauge, 2.26.
- The budget gauge, 2.93: hold at 25%, all three guards blocking a raise.
- A 7.24% / −24.9% (10-year view).
- B 7.13% / −24.9%.
- C 6.94% / −24.8%.
- D 7.19% / −24.9%, four funds the best count.

**Checks:** engine 267/267; audit 298/298 (the retrace check retired, the last-review check back because the
geopolitics note changed); validator 22/22; mutants 85/85 caught (from 86, `m_retr` retired).

Not personal financial advice.

## 2026-11-21 — v120: the regional rankings scored on 1-5, 3 neutral; no forecast, pick or budget moved

At the owner's instruction: "Regional driver update them to 1-5 gauge."

**What changed.** The four regional rankings follow the macro drivers (v119) onto 1-5. Until v119 they were
researched on 1-10 and rescaled. Every 3-, 5- and 10-year score and every year-1 reading is now a 1-5 figure,
carried across by the fixed map 1 → 1, 5.5 → 3, 10 → 5 at 2dp. No score was re-researched and none moved:

| Region | Year 1 | Years 2-3 (implied) | 3Y | 5Y | 10Y | Blend |
|---|---|---|---|---|---|---|
| United States | 2.78 | 3.11 | 3.00 | 3.33 | 3.44 | 3.29 |
| Europe | 2.00 | 2.33 | 2.22 | 2.56 | 2.56 | 2.46 |
| Asia ex-Japan | 3.22 | 3.55 | 3.44 | 3.67 | 3.67 | 3.60 |
| Philippines (cash) | 2.67 | 3.00 | 2.89 | 3.11 | 3.00 | 2.99 |

The notes read on the same scale: "THREE YEARS: 3.0, 0.44 below the 3.44 anchor", "the ten-year anchor at 3.67",
"2.78, 0.22 under the three-year 3.0".

On the page:
- The regional "Why" panels lose their "research scale x / 10" label.
- The payload drops its `_10` fields.
- The engine's `to5()` rescale is retired, as nothing uses it now.

Nothing on the page is on 1-10.

**What it moved: nothing that reaches a return.** The blends were always taken on the 1-5 scores. The
regional tilt reads the blends and the 10-year scores, and every one is the same figure as before. So no fund
forecast, pick, drawdown or budget reading changed. One displayed figure did: Asia's implied years 2-3 is 3.55
on 1-5 (3 × 3.44 − 3.22, halved), against 3.56 when it was implied on 1-10 and rescaled. Its four spans still
give the 3.60 blend.

**Also fixed:**
- The engine's section header still said the drivers are "researched and scored on a 1-10 scale", which was
  stale since v119.
- The US note said "the anchor holds at 6.5". It now says 3.44.

**Checks:**
- **Engine 267** (from 268). Two rescale checks became one: every regional score is a 2dp figure on 1-5, and
  none is published on 1-10.
- **Audit 298.** Its regional checks re-derive on 1-5. The last-review check runs only when the driver notes
  differ from the baseline, and here they do not.
- **Validator 22.** The no-1-10 check now covers the regional table and its notes and the year-by-year table.
- **Mutants 86/86 caught** (from 85). New: `m_reg10` re-publishes a region's `blend_10`. `m_regy1` moves a year 1 on 1-5.

Not personal financial advice.

## 2026-11-21 — v119: the macro drivers scored on 1-5, 3 neutral - no more 1-10; one knife-edge tilt moved, and D re-picked a near-tie

At the owner's instruction: "Macroeconomics drivers update it 1-5 guauge. No more 1-10."

**What changed.** Until v118 each of the seven macro drivers was researched on 1-10 (5.5 neutral) and shown on
1-5. From v119 every driver figure is on 1-5, 3 neutral, and moves on that scale:
- the scores, the 3-, 5- and 10-year paths, the six-month and year-1 readings and the last review's scores;
- the geopolitics guard's floor, 2.0 → **1.44**;
- the rates and energy tilts' calibration, Monetary 4.0 → **2.33** and Geopolitics 2.5 → **1.67**, the 2 Sep
  readings as the page showed them that day;
- the gauge's stylized reach cases.

Each was carried across by the fixed map 1 → 1, 5.5 → 3, 10 → 5, at 2dp. No score was re-researched and none
moved: Monetary 1.44, Inflation 1.44, Growth 2.44, Earnings 3.67, Valuation 4.33, Volatility 1.00, Geopolitics
1.22. The headline gauge is now the exact weighted average of the 1-5 scores, half-up: **2.26**, as before.

On the page:
- The driver rows lose their "research scale x / 10" label, and the composite its "3.84 / 10".
- The Budget tab's tables are headed "Macro drivers, 1–5 (3 neutral)" and "Market valuation, 1–5 (3 neutral)".
  The valuation table's separate 1-10 row is gone.
- The guards read "Geopolitics & energy reads 1.22 against a floor of 1.44".
- The Report's line ends "on 1–5, 3 neutral".

The regional rankings are not drivers. They are still researched on 1-10 and shown on 1-5, as before.

**What it moved.** Quarter points on 1-10 are ninths on 1-5, so every converted reading rounds. Years 2-3 are
implied as (3 × the 3-year reading − year 1) / 2, which magnifies the rounding:
- Valuation's 3-year 3.444 became 3.44, and its years 2-3 went from 3.167 (3.17) to **3.16**.
- That took the valuation blend from 3.134 to **3.132**.
- Asian Multi-Asset Income has half its assets in equities, and its valuation tilt sat on a rounding edge (0.0452).
  It fell to 0.0446, so **0.05 → 0.04pp**, and its forecast went from 5.96% to 5.95%.
- **B (= A's mix): 7.14% → 7.13%**, the same mix. A on its 10-year view is unchanged at 7.24% / −24.9%. C is
  unchanged at 6.94% / −24.8%.
- **D re-picked a near-tie: 50% Nasdaq Equity Income, 20% Asian Multi-Asset Income, 15% Global Health Care, 15%
  Global Infra Equity** (from 10% and 20%). That is 7.19% / −24.9%, against 7.20% / −25.0%. Four funds is still
  the best count; four and five tie at 7.19%, and the shallower drawdown decides.
- The budget gauge stays **2.93, hold at 25%**. Its years 2-3 reading went 2.83 → 2.82: macro 2.69 → 2.68,
  valuation 3.17 → 3.16.
- No rates or energy tilt moved. The scales shifted in the third decimal: rates ×0.467 → ×0.463, energy
  ×0.283 → ×0.286.

No market input moved. Every change above is the conversion's own rounding, so it is stated here rather than
dressed as a market call.

**Errors found and fixed.**
1. **A score below the scale.** The volatility note said "0.5 is kept for a VIX above 45". On 1-10 the floor was
   1.0, and the driver already sat on it. On 1-5 the note now says 1.0 is the floor and no lower score is left. The
   undo conditions read as scores ("back to 1.22", "to 1.44") instead of "the half-point" and "the point".
2. **Volatility's 3-year reading could not round to nearest.** 4.5 on 1-10 is 2.556. At 2.56, years 2-3 would read
   3.005, past neutral, which the path rule forbids. It is carried at **2.55** (years 2-3 2.99).
3. **CLAIMS' driver rows had not recorded v117's two moves.** The row still showed Valuation 8.0 and Volatility
   2.0; the year-1 row showed Valuation 7.5 and Volatility 3.5. Both rows now lead with the v119 figures on 1-5 and
   v117's Valuation 8.0 → 8.5 and Volatility 2.0 → 1.0.
4. **The README's held-out snapshot was stale.** It said US Equity Opportunity, at its listed 1.20% fee, would take
   20% of A; `model/heldout_sens.py` gives 15% of A and 15% of B, as it did in v118. It said that at a 1.20% fee
   Asian Multi-Asset Income would rise to 35% of A "against 20% now"; A holds 25% (since v117). Both are corrected.

**Checks:**
- **Engine 268** (from 269). Five checks of the 1-10 → 1-5 rescale were retired or merged into four on the native
  scale:
  - the gauge is the exact weighted average of the scores;
  - no driver figure is published on 1-10;
  - every driver figure is a 2dp value on 1-5;
  - the drivers', tilts' and gauge's neutral is 3.
- **Audit 299.** Its driver checks re-derive everything on 1-5, and the last-review check compares with the
  baseline's published 1-5 score.
- **Validator 22** (from 21). New: no driver surface on the rendered page shows "1–10", "/ 10", "research scale"
  or a 5.5 neutral, and both Budget tables are headed 1-5. It fails on v118's page.
- **Mutants 85/85 caught** (from 84). New: `m_old10` re-publishes a driver's `score_10`. `m_path` and `m_m6path`
  were re-set to the 1-5 neutral.

Not personal financial advice.

## 2026-11-21 — v118: full review the same Saturday - v117's open items closed, a latent roll bug and four smaller errors fixed; no score, budget or pick moved

At the owner's instruction, the full review again:
- debugging, code review and a sanity check;
- a hunt for errors, and a clean-up;
- re-research and re-verification of the data and math, the 22 funds, every portfolio, the budget at
  6 months, 1, 3, 5 and 10 years, and the four analyses at 1, 3, 5 and 10 years.

Reviewed Saturday 21 Nov, a few hours after v117, with no session since 20 Nov's close. No market could roll, so
this pass closed what v117 held back and turned on v117's own work.

**What v117 held back, now confirmed in a second source:**
- **Oil, 20 Nov:** Brent's January $92.57 (+$0.59, −3.41% on the week) and WTI's December $83.98 on its last
  trading day (+$0.77) (Xinhua via Bernama; FinanceFeeds; Kitco; EnergyNow). January WTI is the front month from
  23 Nov. Brent's y/y is +45.76% against 19 Nov 2025, one day off the anniversary.
- **Treasury curve, 20 Nov:** the 2-year at 4.63% (−13bp) and the 30-year at 5.31% (−9bp), on the Treasury's own
  par table and CappNotes' close. The curve is now all at 20 Nov.
- **APEC (Shenzhen, 19 Nov):**
  - Trump and Xi agreed to draft an action plan for "a constructive relationship of strategic stability" but set
    no new tariff rates or rare-earth quotas (China Briefing; SCMP).
  - The US, Chinese and Russian leaders issued a four-point declaration that does not mention the Gulf (RFE/RL;
    Fox News).
  - It is in the Asia and geopolitics notes.
- **US October PCE and the second estimate of Q3 GDP, 25 Nov, 8:30 ET:** now on the BEA's own schedule. Added to
  the calendar.

**Still not in two sources:**
- FactSet's 20 Nov edition, so 18.3x stands.
- A 20 Nov VIX futures board or VIX3M, so the 19 Nov board stands.
- A post-sell-off FedWatch read. Reads range 90-96% for a quarter-point; a hike by December is still 100%.
- A newer CAPE (38.9 stands).
- A November Hormuz flow figure two sources agree on.

ATRAM's fees were spot-checked again with nothing new; the 16-17 Nov full check stands.

**Errors found and fixed.**
1. **A latent roll bug in v117's own code.** The week's moves were computed from the LATEST close against 13 Nov:
   the S&P's −8.6%, the Nasdaq's −10.0%, the Dow's −8.0%, the KOSPI's −7.9% and the Nikkei's −7.7%. So were the
   volatility note's "Asia sold off on 20 Nov" figures and the Bank of Korea entry. At the next roll every one of
   them would have printed a six-session move, or Monday's, under a "20 Nov" label, and no check would have
   failed.
   - They are now read from explicit 20 Nov keys (`spx_20nov`, `kospi_20nov_chg_pct`, ...).
   - A new engine check holds each key equal to the latest while 20 Nov is the latest session.
   - A new audit check re-derives each week from its own two day-keyed closes. The new mutant `m_day20` proves the
     audit catches a key that drifts.
2. **Three regional summaries and the volatility note's opening told one session's story under the latest
   figures.** These are "the S&P's seventh straight fall", "its lowest close since April 2020" and "its first close
   above 30 since March". They are now keyed by their session, like the notes' latest reasons (v110), so a roll that
   does not rewrite them stops the build. "The highest close in this series" is read from the series.
3. **Two sessions can share a close, and both checks said they couldn't.** Brent settled at $92.57 on 9 Nov and
   again on 20 Nov, and the geopolitics note quotes 9 Nov's beside 9 Nov. The engine's and the audit's
   "close beside its own day" checks both flagged it. Each now accepts a dated series' value beside any day of that
   series that carries it, as the audit's day-keyed check has since v113.
4. **The README still dated Brent's y/y base at 14 Nov 2025.** v117 had re-anchored it to 19 Nov 2025. Corrected.

**Scores:**
- **DRIVER_PREV is now v117's published scores**, so the two moves of the morning read **HELD**:
  - valuation at 8.5, raised from 8.0 in v117;
  - volatility at 1.0, cut from 2.0 in v117.
- The other five are held: Monetary 2.0, Inflation 2.0, Growth 4.25, Earnings 7.0, Geopolitics 1.5.
- Nothing in today's evidence moves a score. Brent's +$0.59 on Friday sits inside a third weekly fall, and the
  week's yields and oil are what v117 scored.

**The budget gauge, 6 months to 10 years:**
- **Readings unchanged:** months 1-6 3.53, months 7-12 3.13, years 2-3 2.83, years 4-5 2.84, the anchor 3.00.
- **The gauge is 2.93, hold at 25%,** and all three guards still block a raise.
- **Regional readings and trend inputs held**, the trend's quarter-end data unchanged.

**Portfolios and funds:** every weight, CAGR and drawdown is unchanged from v117.

| Portfolio | Mix | 1/3/5/10 view | 10-year view |
| --- | --- | --- | --- |
| A = B | 5 / 35 / 0 / 10 / 0 / 0 / 25 / 0 / 0 / 25 / 0 | 7.14% / −24.9% | 7.24% / −24.9% |
| C | 25 / 70 / 5 | 6.94% / −24.8% | |
| D | 50 Nasdaq / 20 Infra / 20 Asian MAI / 10 Health Care | 7.20% / −25.0%, four funds | 7.29% |

- The held-out what-ifs re-run identically (every weight and CAGR as recorded in v117).
- The 11-fund table is v117's.

**Checks:**
- engine 269/269 (one new);
- audit 299/299 (one new);
- page validator 21/21;
- mutants: 84/84 caught, the new `m_day20` among them, run on the final build.

## 2026-11-21 — v117: full review on the week to 20 Nov - the AI sell-off rolled in, the VIX curve re-quoted, volatility cut to 1.0 and valuation raised to 8.5, the budget held at 25%; four errors found and fixed

At the owner's instruction: run debugging, code review and a sanity check; hunt and fix errors; clean up; and
re-research and re-verify:
- the data and math;
- the 22 funds with their target funds, fees, 10-year net CAGRs and drawdowns;
- every portfolio's net 10-year CAGR, drawdown, mix and number of funds;
- the drawdown budget at 6 months, 1, 3, 5 and 10 years;
- the four analyses (macro sentiment, market trend, market valuation, regional ranking) at 1, 3, 5 and 10 years.

Reviewed Saturday 21 Nov, every 20 Nov session closed. **The data date moves from 17 Nov to 20 Nov.**

**The week.** The AI sell-off came back and spread:
- The S&P 500 fell seven sessions running and **8.6% on the week**, its worst week since April 2025, to 6,910.39 on
  20 Nov (−3.70% that day), 11.6% under its 6 Oct record: a correction. The Dow fell 8.0% and is in correction too.
  The Nasdaq fell 10.0%, 5.28% on 20 Nov alone, to 22,617.73, below where it began 2026 (AP; CNBC; CappNotes).
- Nvidia beat and raised on 17 Nov: revenue $115.8bn, up 103%, against about $109bn expected; Q4 guided to
  $130.0bn ± 3%. Its shares fell anyway.
- The VIX closed at **35.89** on 20 Nov (+26.2%), its first close above 30 since March and the highest in this
  record, 16.39 over its 19.5 long run.
- Seoul fell 5.21% and Tokyo 5.06% on 20 Nov (7.9% and 7.7% on the week). Manila fell 3.12% to 5,306.98, its lowest
  close since April 2020.
- The 10-year fell five sessions running to 4.92%, the stock rout sending money into Treasuries.
- The FOMC minutes (18 Nov) had almost all members expecting further hikes. FedWatch still prices a December hike
  fully, a half-point at up to 10% after Waller.
- In the Gulf, US jets struck Iran's Qeshm Island (17 Nov) and Iran fired at Kuwait. Tanker attacks are now nearly
  daily, and the talks have made no major progress. Brent still eased, to $91.98 on 19 Nov, on a surplus outlook
  and a 3.4m-barrel US crude build.

**What rolled.** These move to 20 Nov's closes:
- New York, Seoul, Tokyo and Manila;
- the VIX;
- the peso, 63.81. Its 17 Nov close (63.67) is now in two sources.
- the 10-year, on the par curve: 16 Nov at 5.12, withheld in v110, is settled on the official curve, then 5.10,
  5.07, 5.04 and 4.92.

These move to 19 Nov:
- the 2-year (4.76%) and the 30-year (5.40%). Their 20 Nov prints are in one par snapshot, or disagree.
- Brent ($91.98) and WTI ($83.21). The 20 Nov settles ($92.57 and $83.98, December's expiry) are in EnergyNow's
  report only.
- FedWatch, and the VIX futures board.

Other inputs:
- US claims: 203k in the week to 14 Nov.
- October retail sales: +0.2%; the control group +0.6%.
- Michigan's November final: 51.5.
- Nvidia's quarter.

**Not found in two sources by the cut-off:**
- FactSet's 20 Nov edition. Its 13 Nov reading, 18.3x, stands.
- APEC's outcome.
- The 25 Nov PCE date.
- Any newer Hormuz flow figure that two sources agree on.

**Errors found and fixed.**
1. **The VIX futures curve was past its 30-day window.** The engine's check failed: the 20 Oct strip ran out on
   19 Nov, the day after its November contract settled. It is RE-QUOTED to Cboe's 19 Nov settlements: December 24.54,
   January 23.99, under a 28.44 spot, in backwardation. That board is in Cboe's page and in VIXChart's copy, and
   Saxo's put-call parity read agrees on the shape. It tests at −6.53% against VIX3M's 27.03 the same day, inside the
   10% bound.

   The curve's 10-year implied vol moves from 19.42 to 19.96. That deepens every fund's expected drawdown by about
   3%; Nasdaq Equity Income goes from −32.0% to −33.0%.
2. **The factor model tied every correlation to the volatility level.** Its loadings are in vol points, fitted when
   the 10-year vol was 19.42. When the re-quote raised each fund's own vol, the factor parts stayed put, so every pair
   outside the typed block fell. The engine's check that the fit reproduces the typed block failed. The loadings now
   scale with the vol level (`FACTOR_FIT_VOL_LT`), so the fitted correlations hold at any level. A correlation is
   not a function of the level the strip happens to price.
3. **The Budget tab said "each 1.20 below 2.80 tightens it a point".** The step is 0.15. The sentence read the width
   of the lowest band (1.00-2.20) instead of the band beside the hold zone, and has done so since the v109
   re-scale. Fixed, and a new validator check holds the sentence to the payload's `step_w` both ways. It fails on
   v116's page.
4. **The audit's register check matched by substring.** The 30-year row's headline read **5.47% (13 Nov)** from
   v110 to v116 against a payload of 5.40: "5.4" sits inside "5.47%", so the check passed. It now matches whole
   numbers, and the row is current.

Also fixed in passing:
- Brent's year-ago base, the 14 Nov 2025 settle, would sit five days off the anniversary, past the three-day bound.
  It is re-anchored to the exact anniversary, 19 Nov 2025's $63.51 (Reuters via The Star; Rigzone's next session
  chains from it): **+44.83%** y/y.
- The VIX intraday high must bracket the closes. It moves to the 20 Nov close, 35.89, on the v94 rule (the high is at
  least the close); Bloomberg's intraday 40 is in one source.
- `DRIVER_PREV` is defined above the drivers, whose notes now quote the score they move from. The unused
  `DRIVER_PREV_VOL` is gone.
- Retired with what they recorded: the 10-year's withheld 16 Nov quotes, and the 11 Nov and 10 Nov futures boards.
- The Bank of Korea entry on the calendar cited 6 Nov's fall. It now reads the latest close.
- The Hormuz scenario's sentence now says November's flows are lower and differ by source.
- Past catalysts retired: retail sales, Nvidia, the FOMC minutes, APEC.

**Scores** (1-10; DRIVER_PREV is v116's published scores):
- **Volatility & risk appetite CUT 2.0 → 1.0.** The VIX is at 35.89, above the 28.18 of 5 Nov that the v94 cut to 1.5
  was made on. 0.5 is kept for a VIX above 45 that holds.
- **Valuation support RAISED 8.0 → 8.5.** The S&P has fallen 9.0% since FactSet's 18.3x reading of 12 Nov, on
  estimates that have not fallen. On that reading's earnings the 20 Nov close is near 16.7x, which is this review's
  arithmetic and is printed as such. Raised by half a point only: the estimate is a week old, and the CAPE (38.9) is
  near its record. It goes back to 8.0 if FactSet's next reading is 18.3x or more.
- **Held:** Monetary 2.0 (a half-point is still the minority price), Inflation 2.0, Growth 4.25, Earnings 7.0 (the
  largest supplier beat and raised), Geopolitics 1.5 (worse in deeds, not a full closure).
- **The headline gauge:** 2.26 of 5 (3.84 of 10).

**The budget gauge at 6 months, 1, 3, 5 and 10 years.**
- **Volatility:** months 1-6 cut 2.5 → 2.0 (six-month implied vol 24.18; VIX6M 26.85 on 19 Nov); year 1 cut
  3.0 → 2.5 (one-year 22.90). The 3-year path stays 4.5 (3-year implied vol 20.97, now above the long run).
- **Valuation:** months 1-6 raised 7.75 → 8.0, year 1 7.5 → 7.75; the 3-year path stays 6.5.
- **The rest:** every 3- and 5-year path is unchanged.

The gauge reads only the spans from months 1-6 onward, and the halves of year 1 average back to it, so the reading
moves only through the 3- and 5-year paths and the trend. Readings:

| Span | Reading | Macro | Trend | Valuation | 17 Nov reading |
| --- | --- | --- | --- | --- | --- |
| Months 1-6 | 3.53 | 2.13 | 4.34 | 4.11 | 3.51 |
| Months 7-12 | 3.13 | | | | 3.11 |
| Years 2-3 | 2.83 | | | | 2.83 |
| Years 4-5 | 2.84 | | | | 2.83 |
| Years 6-10 (anchor) | 3.00 | | | | 3.00 |

**The gauge is 2.93, hold at 25%,** for A, B, C and D. All three guards block a raise:
- one month-end review of two (30 Nov next);
- geopolitics at 1.5, which needs above 2.0;
- the VIX at 35.89, which needs 19.5 or under.

Regional readings are held. The trend inputs are quarter-end and unchanged; the sigma moves with the vol level.

**Portfolios** (the rule and the 25% budget unchanged; the curve's higher vol makes the budget bind tighter):

| | Mix (MM / Nasdaq Inc / Asia / Tech / Gl Div / Health / Infra / Eq Opp / Cons / Asian MAI / Gl Alloc) | 1/3/5/10 | 10-year view | Was (v116) |
| --- | --- | --- | --- | --- |
| A | 5 / 35 / 0 / 10 / 0 / 0 / 25 / 0 / 0 / 25 / 0 | 7.14% / −24.9% | **7.24% / −24.9%** | 30 Infra / 20 Asian MAI, 7.31% |
| B | the same mix | **7.14% / −24.9%** (150,907 of 322,725 inside the budget) | 7.24% | 7.20% |
| C | 25 / 70 / 0 / 5 / 0 ... | **6.94% / −24.8%** | 7.01% / −24.8% | 25 / 65 / 10, 7.01% |
| D | 0 / 50 / 0 / 0 / 0 / 10 / 20 / 0 / 0 / 20 / 0 | **7.20% / −25.0%** (four funds) | 7.29% / −24.9% | 15 Health / 15 Asian MAI, 7.25% |

D's best by count:
- two funds: 7.08% / −25.0%;
- three: 7.17% / −24.9%;
- four: 7.20% / −25.0%;
- five: 7.19% / −25.0%.

Four is still the best number. The held-out what-ifs were re-run at the live budget; the weights are recorded in the
engine.

**The 22 funds.** ATRAM's pages and the target managers' notices were searched again. ATRAM's pages list undated
notices (plan-rule amendments for Nasdaq Equity Income; a target-fund name and cut-off change for Global Health
Care) whose text could not be read in any source. No fee or target change was found in two sources, so the fees
stand.

| Fund | Fees (trust + target) | Net 10-yr, 10-year view | Net 10-yr, 1/3/5/10 | Drawdown |
| --- | --- | --- | --- | --- |
| Peso Money Market | 0.58 + 0 | 4.27% | 4.39% | −0.5% |
| Nasdaq Equity Income | 1.50 + 0.35 | 7.81% | 7.68% | −33.0% |
| Asia Equity | 1.18 + 1.55 | 7.32% | 7.28% | −40.6% |
| Global Technology | 1.50 + 1.04 | 9.51% | 9.24% | −58.2% |
| Global Dividend | 1.50 + 1.04 | 6.62% | 6.60% | −32.4% |
| Global Health Care | 1.50 + 1.05 | 7.11% | 7.12% | −34.2% |
| Global Infra Equity | 1.50 + 0.80 | 7.33% | 7.26% | −34.1% |
| Global Equity Opportunity | 1.50 + 1.00 | 7.25% | 7.09% | −49.2% |
| Global Consumer Trends | 1.50 + 0.97 | 7.29% | 7.14% | −82.1% |
| Asian Multi-Asset Income | 1.50 + 1.54 | 6.04% | 5.96% | −19.7% |
| Global Allocation | 1.50 + 1.13 | 6.12% | 6.04% | −22.4% |

The net CAGRs are unchanged except Nasdaq Equity Income's 1/3/5/10 (+0.01) and Asian Multi-Asset Income's (+0.01).
Every drawdown is about 3% deeper on the curve's higher long-run vol.

**Checks:**
- engine 268/268;
- audit 298/298;
- page validator 21/21, with one new check;
- mutants: 83/83 caught, run on the final build;
- sources: 65 added, every figure in two.

## 2026-11-17 — v116: full review - dead inputs swept, two audit gaps closed, every fund and portfolio re-verified; nothing moved

At the owner's instruction (sent twice): run debugging, code review and a sanity check; hunt and fix errors; clean up;
and re-verify:
- the data and math;
- the 22 funds with their target funds, fees, 10-year net CAGRs and drawdowns;
- every portfolio's net CAGR, drawdown, mix and number of funds;
- the budget gauge at 6 months, 1, 3, 5 and 10 years;
- the four analyses at 1, 3, 5 and 10 years.

Cut-off 16:30 UTC on Tue 17 Nov, ninety minutes after v115. New York's 17 Nov session was still open, so no market
input could roll.

**Errors found and fixed.**
1. **Seventeen inputs nothing read** were cleared. They were:
   - `us_pce_12m`, `us_ppi_core_mom`, `us_ppi_core_yoy`, `us_umich_oct_date`, `us_umich_oct_final`, `us_ahe_oct_yoy`,
     `ph_core_cpi_sep`, `vix_latest_high_prev(_date)`, `dow_13nov_chg_pct`;
   - the four `psei_2026_low*` keys;
   - three I added in v113: `fed_50bp_odds_dec_17nov`, `gbi_trust_v112`, `spx_fwd_pe_2prev`.

   The disputed-print records stay, as records. The payload is otherwise identical: every other input, block and
   figure is unchanged.
2. **The audit's dead-input check counted a number as used if its value appeared anywhere in the prose.** That is
   how v113's 4.3 got through. A new input must now be read by name; the new mutant `m_orphan` plants exactly that
   case, and it is caught (runbook 177).
3. **The audit never re-derived the peso drift.** Only the engine checked that the 2.0-point drift sits between the
   long-run inflation gap (1.5) and September's (3.5: Philippines 7.2% less US 3.7%; October has no US twelve-month
   rate). The audit now re-derives it and checks every foreign fund carries it.
4. **Trailing whitespace** left by the cleanup was removed.

**Checked and unchanged.**
- **Text:** every note and tab was scanned for repeated words, broken spacing, unbalanced brackets and figures beside
  the wrong day. The few hits were false positives, and every 16 Nov phrase sits beside 16 Nov.
- **Funds:**
  - Fees as of the 16 Nov check, with Global Bond Income's trust fee corrected to 1.00% in v113.
  - Held-out Global Capital Accumulation is at 0.90% on uitf.com.ph, as carried. US Multi-Asset Income lists 1.50% on
    both unit classes, the same site, and its target is still single-sourced.
  - The peso's 17 Nov close is still in one source.

| Fund | Fees (trust + target) | Net 10-yr, 10-year view | Net 10-yr, 1/3/5/10 | Drawdown |
| --- | --- | --- | --- | --- |
| Peso Money Market | 0.58 + 0 | 4.27% | 4.39% | −0.5% |
| Nasdaq Equity Income | 1.50 + 0.35 | 7.81% | 7.67% | −32.0% |
| Asia Equity | 1.18 + 1.55 | 7.32% | 7.28% | −39.4% |
| Global Technology | 1.50 + 1.04 | 9.51% | 9.24% | −56.5% |
| Global Dividend | 1.50 + 1.04 | 6.62% | 6.60% | −31.5% |
| Global Health Care | 1.50 + 1.05 | 7.11% | 7.12% | −33.2% |
| Global Infra Equity | 1.50 + 0.80 | 7.33% | 7.26% | −33.1% |
| Global Equity Opportunity | 1.50 + 1.00 | 7.25% | 7.09% | −47.7% |
| Global Consumer Trends | 1.50 + 0.97 | 7.29% | 7.14% | −79.7% |
| Asian Multi-Asset Income | 1.50 + 1.54 | 6.04% | 5.95% | −19.2% |
| Global Allocation | 1.50 + 1.13 | 6.12% | 6.04% | −21.8% |

- **Sanity check on Global Consumer Trends' −79.7%,** the deepest on the sheet. It comes from an assumed volatility
  beta of 1.75. The target's factsheets show 3-year volatility of 25.4% (Oct 2021), 26.7% (Apr 2022) and 23.9%
  (Nov 2025), all via Morningstar. The model's 33.3% is implied volatility; on the same realised basis it is 27.9%,
  a few points conservative, not an error. The fund is in no portfolio. Changing the assumption is the owner's call,
  so it is recorded, not changed.
- **Portfolios:** A 7.31% / −24.9% (10-year view), B 7.20% / −24.9%, C 7.01% / −25.0%, D 7.25% / −24.8%, with the
  same mixes and numbers of funds (A and B five, C three, D four).
- **The gauge:** 2.93, hold at 25%.
- **The analyses:** every regional, macro, trend and valuation reading is as in v115.

**Checks.** Engine 268, audit 297 (one new), validator 20, mutants 83/83 (one new).

Not personal financial advice.

## 2026-11-17 — v115: A on 10 years and B, C and D on 1/3/5/10 years, re-researched and re-picked; Manila to 17 Nov; all four unchanged

At the owner's instruction (sent twice):
- **A:** update on 10 years of deep research and analysis of macro sentiment, market trends, regional rankings and
  market valuations.
- **B, C and D:** the same at 1, 3, 5 and 10 years.

Cut-off 15:00 UTC on Tue 17 Nov. New York's 17 Nov session was open, not closed.

**What was re-researched, horizon by horizon.**

- **Regional rankings, 10 years** (A's whole view, half of B's, C's and D's): US 6.5, Europe 4.5, Asia 7.0,
  Philippines 5.5 on 1-10. No house published a new decade outlook in November. The current editions still put US
  equities at about 5-6% a year and developed ex-US at 7-8% (BNY; Schwab; Morningstar; Invesco; Cohen & Steers;
  Vanguard), on high US valuations and a weaker dollar. The anchors' reasons already carry this, and J.P. Morgan's
  2027 assumptions, which the base returns use, carry the rest. Held.
- **Regional rankings, years 1-5:** year 1 US 5.0, Europe 3.25, Asia 6.0, Philippines 4.75; 3-year US 5.5,
  Europe 3.75, Asia 6.5, Philippines 5.25; years 4-5 US 6.25, Europe 4.5, Asia 7.0, Philippines 5.75. Held. Asia's
  slide under 5,000 widens the valuation discount its year-1 reading already counts, and Manila's bounce ends a
  four-day slide without changing the case.
- **Macro sentiment:**
  - Every driver score and path is unchanged, and FedWatch is at 100% for a December hike.
  - US October retail sales were released at 13:30 UTC: +0.2%, as expected, after a revised +0.8% (AP; Tribune
    India). They join the notes with New York's 17 Nov session, when the calendar's clock reads them as past. An
    in-line print would move no reading.
- **Market trend:** the windows run to 30 Sep and roll at the quarter-end, in January. IXJ's and IXN's trailing
  returns stay held and flagged stale, with nothing newer in two sources.
- **Market valuation:** the S&P on 18.3x on 12 Nov, lower since, and the CAPE at 38.9. Held at 8.0, with the same
  path.

**Rolled: Manila's PSEi to 17 Nov.**
- **Close:** 5,500.88, +19.00 (+0.35%), ending a four-day slide on bargain hunting, the gain capped by Wall
  Street's losses and weak regional markets (BusinessWorld; CNBC's quote). 5,481.88 + 19.00 = 5,500.88.
- **Peso:** its 17 Nov close, P63.67 on BAP data, is in BusinessWorld only (Trading Economics has 63.78), so the
  peso stays at 16 Nov.
- **Notes:** the 16 Nov and 13 Nov moves now read from their own keys, not from "the previous close".

**The picks: every mix the same.**

| | Weights | Own view | Feasible |
| --- | --- | --- | --- |
| A | 5 / 35 / 0 / 10 / 0 / 0 / 30 / 0 / 0 / 20 / 0 | 7.31% / −24.9% (10-year) | 165,565 |
| B | the same mix | 7.20% / −24.9% (1/3/5/10) | 164,826 |
| C | 25 / 65 / 0 / 10 (cash / Nasdaq / - / Tech) | 7.01% / −25.0% | 14 of 54 |
| D | 0 / 50 / 0 / 0 / 0 / 15 / 20 / 0 / 0 / 15 / 0 | 7.25% / −24.8% | 37,481 |

Every fund's net CAGR is unchanged. The budget gauge is 2.93, hold at 25%.

**Errors caught by the checks before publishing.**
- The PSEi's 16 Nov figures read "the day after" instead of naming 16 Nov.
- The single-source peso close was entered as an input nothing read; it is now a comment.

**Checks.** Engine 268. Audit 296. Validator 20. Mutants 82/82.

Not personal financial advice.

## 2026-11-17 — v114: the bottom tab bar spans the full width

At the owner's request, from a phone screenshot with the tab bar circled: "Can you arrange/align the circle in the
photo". The five tabs (Macro, Funds, Portfolios, Budget, Report) sat in the left five-sixths of the bar, with an
empty strip on the right.

**The error.** The bar was still a six-column grid (`repeat(6, 1fr)`) after the Volatility tab was removed in v107,
so the five tabs took 65px columns on a 390px phone and the sixth column stayed empty. v107's check counted five
tabs and five panels but never measured where the tabs sat.

**The fix.** One equal column per tab, however many there are (`grid-auto-flow: column; grid-auto-columns: 1fr`).
The validator now checks, at 360px and 412px, that the first tab starts at the bar's left edge, the last ends at its
right edge, and every tab has an equal width.

No data, figure or portfolio changed. Validator 20 (two new); engine 268; audit 296 - the driver-verb check runs
only when the data date moves against the last commit, and v113's commit carries the same 17 Nov.

## 2026-11-17 — v113: Seoul and Tokyo to 17 Nov; FedWatch re-quoted; FactSet's 18.3x carried; Global Bond Income's fee corrected; A, B, C and D unchanged; budget 25%

At the owner's instruction: run debugging, code review and a sanity check; hunt and fix errors; clean up; and
re-research and re-verify:
- the data and math, the 22 funds, their target funds and fees, and every portfolio's net 10-year CAGR;
- the budget gauge at 6 months, 1, 3, 5 and 10 years;
- the four analyses at 1, 3, 5 and 10 years;
- every portfolio's mix and number of funds.

**Cut-off and data date.** Cut-off 12:00 UTC on Tue 17 Nov.
- Tokyo, Seoul and Manila had closed their 17 Nov sessions. Tokyo's and Seoul's are carried, two sources each.
- Manila's and the peso's 17 Nov closes were not yet reported in two sources, so they stay at 16 Nov.
- New York had not opened, so New York, the VIX, the oil settles and Treasuries stay at 16 Nov (the Treasury curve
  at 13 Nov).
- The as-of date is 17 Nov, Seoul's and Tokyo's close; the README and `AS_OF` name whose close each date is.

| Market | 17 Nov | Move | Sources |
| --- | --- | --- | --- |
| KOSPI | 4,968.48 | −132.02 (−2.59%), a fourth straight fall, first close under 5,000 since February | Seoul Economic Daily; the Korea Herald; Korea JoongAng Daily; SBS |
| Nikkei 225 | 58,860.43 | −801.59 (−1.34%), a second straight fall, under 59,000 | IndexBox; InfoQuest; NEWSTOP; Yahoo via AFP |

Both chain exactly from 16 Nov. The reasons: chipmakers slid on US curbs on AI-chip exports and ahead of Nvidia's
results; Advantest and SoftBank were the biggest drags in Tokyo. Investing.com's 58,928 and Business Upturn's
58,981.99 were taken before the close, and TradingKey's 58,860.38 does not chain. The foreign sale in Seoul is
reported at 1.44-1.56tn won, so no figure is carried.

**Re-quoted and rolled.**
- **FedWatch:** a hike by 9 Dec at 100% on 16 Nov (the Motley Fool). Jin10's 17 Nov read, via TechFlow, has 95.7%
  for a quarter-point and 4.3% for a half. TheStreet's "roughly 93%" is the quarter-point share alone.
- **FactSet's forward P/E:** 18.3 on 12 Nov (its 13 Nov edition; FourWeekMBA the second source), up from 17.7 on
  5 Nov, still under the 19.8 and 19.1 averages. The S&P has fallen since. Valuation holds at 8.0.

**Errors found and fixed.**
1. **Global Bond Income's trust fee was 0.90%; it is 1.00%.** That is the figure on ATRAM's own fund page,
   uitf.com.ph's NAVpu page and DragonFi. The 0.90% was carried since v63 as its "one listing", and the held-out
   what-if script had it typed in. The script now reads the engine's input, and the re-run at 1.00% moves one
   case: at the target's retail 1.59% charge the fund would take 20% of A (was 25%) and none of B (was 20%).
   Every other held-out weight came back identical, and the fund stays held out: its target is named only in a
   2020 disclosure (runbook 176).
2. **C's note said Peso Money Market "does not fall".** Its modelled drawdown is −0.5%. The note now says it
   barely falls and does not fall with the other two.
3. **The audit's calendar check compared Nvidia's results with Seoul's date.** They come after New York's close
   and belong to the US session.
4. **The audit flagged a correct sentence.** The KOSPI fell 3.59% on 3 Nov and on 16 Nov, and a figure shared by
   two keyed days was read as one day's figure beside the other's date. It now accepts any day of the same
   series that carries the figure.
5. **The audit never checked C's budget.** Its budget-in-force check listed A, B and D; C, added in v111, is now
   in it.
6. **The driver verbs read against v109.** This is a new review, so they now read against v112's published
   scores: Volatility is "HELD at 2.0" (cut in v110), not "CUT".
7. **House cleanup.** Comments in the engine and audit still described the pre-v112 gauge ("the 3- and 5-year
   views only", "1, 3 and 5 years only", "no 10-year anchor in its parts"). The held-out script's docstring
   described the retired C.

**Checked and unchanged.**
- **Fund forecasts, regions and drivers:** every net 10-year CAGR, every regional reading and every driver score
  is the same.
- **Portfolios:** A 7.31% / −24.9% (10-year view), B 7.20% / −24.9%, C 7.01% / −25.0%, D 7.25% / −24.8%.
- **The gauge:** 2.93, hold at 25% (months 1-6 3.51, 7-12 3.11, years 2-3 and 4-5 2.83, the anchor 3.00). All
  three raise guards still block.
- **The 22 funds:** a notices search found nothing new since the 16 Nov check. US Equity Opportunity, Global AI,
  Global Multi-Asset Income and Global Financials were searched again, and nothing newer was found.
- **IXJ's and IXN's trailing returns:** BlackRock's 30 Sep figures are for an AUD-listed fund. Both stay flagged
  stale, at 78 and 77 days, inside the 105-day limit.
- **Gulf:** Iran's claim on 17 Nov that six ships hit mines is unverified and not carried. The 16 Nov incidents
  are in the note.
- **Not carried, one source only:** a 16 Nov VIX futures board (vixchart), the 16 Nov 10-year (intraday prints
  only), and the Philadelphia Fed's Q4 survey (not yet readable).

**Checks.**
- Engine 268.
- Audit 297.
- Validator 18.
- Mutants 82/82.

**Due before the next review.**
- New York's 17 Nov session.
- US October retail sales and Nvidia's results (17 Nov).
- Manila's and the peso's 17 Nov closes.
- The 16 Nov Treasury curve.
- The FOMC minutes and APEC (18 Nov).
- A VIX futures board in two sources before 19 Nov.
- The WTI roll (20 Nov).
- Michigan's final reading (20 Nov).
- The Philadelphia Fed's Q4 survey.
- IXJ's and IXN's trailing returns.
- The month-end band review (30 Nov).

A model's reading, not personal financial advice.

## 2026-11-17 — v112: the budget gauge reads six months, 1, 3, 5 and 10 years; 2.93, hold at 25%, unchanged

At the owner's instruction: "Update also the drawdown budget gauge of macroeconomic sentiments, market trends and
market valuations based on deep researchs and analysis of 6months, 1yr, 3yrs, 5yrs and 10yrs." Asked how to weight
them, the owner chose months 1-6 and 7-12 at 10% each, years 2-3 and 4-5 at 40% each, with the 10-year view shown as
the anchor and not weighted. No market input moved; the data date stays 16 Nov, and no portfolio moves.

**The spans.** Year 1 is split. Months 1-6 are researched on their own. Months 7-12 are implied: 2 x the year-1
reading, less months 1-6, so the halves average back to the researched year 1 the forecasts read, and no span counts
twice. The path rule extends: now -> months 1-6 -> months 7-12 -> years 2-3 -> years 4-5 -> neutral, never past it.

| | Months 1-6 | Months 7-12 | Years 2-3 | Years 4-5 | Years 6-10 (anchor) |
| --- | --- | --- | --- | --- | --- |
| Macro (six drivers) | 2.15 | 2.30 | 2.67 | 2.89 | 3.00 |
| Market trend | 4.39 | 3.24 | 2.61 | 2.61 | 3.00 |
| Market valuation | 4.00 | 3.78 | 3.22 | 3.00 | 3.00 |
| **Reading** | **3.51** | **3.11** | 2.83 | 2.83 | 3.00 |
| Weight | 10% | 10% | 40% | 40% | none |

The gauge is **2.93, hold at 25%**, the same as year 1 read whole: the split shows that the half-year ahead reads
stronger than the one after it (momentum and cheap forward multiples now, against the harshest macro of the cycle),
but it moves the reading only when the research moves year 1. All three raise guards still block.

**The six-month research.** Driver readings on 1-10 (now -> months 1-6 -> months 7-12):
- **Inflation** 2.0 -> 2.25 -> 3.25. Philippine inflation was 7.8% in October, transport 20.1%, and US PCE 3.6% in
  September. The EIA's November STEO has stocks rebuilding 3.5 mb/d in the first half of 2027 but Brent below $90
  only in the second quarter (Rigzone; Dow Jones via Morningstar; Oil & Gas Journal).
- **Valuation** 8.0 -> 7.75 -> 7.25: the S&P on 17.7x forward against 19.8x and 19.1x averages; six months is too
  short for the discount to close.
- **Volatility** 2.0 -> 2.5 -> 3.5: the VIX at 22.91 over its 19.5 long run; the curve's six-month implied level
  is 18.59.
- **Geopolitics** 1.5 -> 1.75 -> 2.25: the EIA's Hormuz disruption at 1.9 mb/d through H1 2027, 1.3 only in H2.
- **Monetary 2.0, Growth 4.5, Earnings 7.0:** pinned to year 1 by the path rule. The research confirms them: more Fed
  hikes priced into early 2027 (TheStreet, citing FedWatch; RateProbability); most banks expect another BSP hike on
  17 Dec (BusinessMirror; Daily Tribune, citing BPI); US Q3 growth 3.4% against the Philippines' 2.1%; S&P earnings
  growing 30.2% this quarter.

The six-month trend reads the last two quarters' momentum, z in each sleeve's own drift and volatility: Nasdaq-100
4.52, Asia ex-Japan 4.72, Global Technology 5.00 (at the bound), Health Care 3.63, ACWI 4.06. Months 7-12 are what
year 1's momentum leaves.

**The 10-year anchor** reads 3.00 on every part and is shown, not weighted. The Fed's longer-run rate is 3.2%, US
inflation is priced at about 2.2% for the five years after the next five, no trend signal lasts past year 5, and the
base returns price today's multiples. That is what the 25% base stands for; weighted in, it would only pull the gauge
toward 3 (runbook 107).

**Left out, one source each:**
- FactSet's Q4 2026 and Q1 2027 earnings growth (28.4% and 19.5%);
- a Cleveland Fed November CPI nowcast;
- a GDPNow print;
- Cboe's May 2027 VIX future (22.08 on 13 Nov).

**Checks.**
- **Engine 268:** spans 10/10/40/40 with the anchor neutral and unweighted; six-month readings researched and dated;
  months 7-12 implied; paths monotone through both halves; the six-month trend reproduces from the quarters; the
  split leaves the reading within a rounding step of year 1 whole (2.93 vs 2.93).
- **Audit 296:** re-derives every span, the six-month trend from the quarters, the halves, the reach on 10/10/40/40
  and the year-1-whole comparison. It now also checks C's budget, which v111 missed.
- **Validator 18:** the Budget table shows the four spans at their weights and the anchor.
- **Mutants:** new `m_t6`, `m_m6`, `m_m6path`, `m_anchor` and `m_m6date`; `m_tspan` and `m_valpart` moved to the new
  spans.

**Page.** The Budget tab's tables use short span heads (1-6m, 7-12m, 2-3y, 4-5y, 6-10y) so five spans fit at 390px.
The driver table puts each weight under its name. The evidence panel gives each driver's six-month and year-1
reasons. The eyebrow reads 6M / 1Y / 3Y / 5Y / 10Y.

Not personal financial advice.

## 2026-11-17 — v111: Portfolio C added - the owner's three funds, Nasdaq Equity Income the main; 25 / 65 / 10 at 7.01%; A, B and D unchanged

At the owner's instruction: "Add portfolio C with atram nasdaq equity as the main with atram global tech and atram
peso money market based on 1, 3, 5, 10yrs macroeconomics sentiments, regional rankings, market trends and market
valuations", then "That is a 3 funds portfolio". No market input moved; the data date stays 16 Nov.

**The rule, as built.** C holds exactly Peso Money Market, Nasdaq Equity Income and Global Technology, each at least
5%, Nasdaq Equity Income strictly the largest (the main fund), on the 5% grid. No single-fund cap: three funds with
Nasdaq the largest cannot keep 35%. Its cash is the money market it must hold. Otherwise B's rule on B's view: the
highest net CAGR after all fees inside the band's budget, a shallower drawdown breaking exact ties, on the four
analyses at 1, 3, 5 and 10 years (10/20/20/50). It is re-chosen at the live budget, at every budget step and on every
what-if. The key `portfolio_c`, retired with the 50%-pinned C in v101, is reused; the guards that held it absent were
rewritten, not deleted (runbook 151).

**The pick.** 54 mixes, 14 inside the 25% budget, one at the best CAGR:

| | Weights (Nasdaq / cash / Tech) | 1/3/5/10-year | 10-year view | vs B |
| --- | --- | --- | --- | --- |
| C | 65 / 25 / 10 | **7.01% / −25.0%** (vol 12.67%) | 7.10% / −24.9% | −0.19pp a year, 0.1pp more drawdown |

Each Nasdaq weight's best (published as `by_q`, shown on the page): 40% 6.91%, 45% 6.84%, 50% 6.76%, 55% 6.92%,
60% 6.84%, **65% 7.01%**, 70% 6.93%; from 75% nothing fits (the shallowest mix at 75% falls −25.8%). Global
Technology nets more than Nasdaq Equity Income (9.24% against 7.67%) but falls further (−56.5% against −32.0%), so
more Nasdaq leaves less room for Global Technology inside the budget, and less needs more cash. The curve is not
monotone on the 5% grid. Budget steps 20-30%: 6.52 / 6.60 / 6.68 / 6.76 / 6.84 / **7.01** / 7.09 / 7.17 / 7.26 /
7.34 / 7.42%. What-ifs: valuation off moves C to 70 / 25 / 5 at 6.86%; with the drags neutral (7.05%) and the trend
off (7.04%) it keeps its weights. Hormuz: 3.46% / −45.4%. Nasdaq Equity Income and Global Technology move together
at a correlation of 0.88, so the money market is C's only cushion. The drawdown model does not price 65% with one
manager.

**Page.** A fourth donut, a C column in the weights, headline, lenses, stress, peso and budget-step tables, "who wins
where" over six pairs, a C mark on the efficient-mix chart (the four labels now take their own sides: A above, B
left, D right, C below), a C section with its table by Nasdaq weight, a Report card (6; D's card is now 7), C in
the cash line, the conclusion, the one-sentence verdict and every what-if, C's weight on each fund slide, and C's
drawdown coefficient beside A's, B's and D's. Phone width: no new sideways scroll; the six-column budget-step table
fits at 390px.

**Checks.**
- Engine 267 (was 266): C's check rewritten from "retired" to "the owner's three funds, the rule's pick inside the
  budget on both routes, in every what-if and step"; a C CAGR re-derivation; a check that the `by_q` rows cover
  every C mix once and C is their best; `c_k` is now C's own mix (it was held absent for the old C).
- Audit 294: C re-picked from its own triple loop over the 5% grid, its three views and every `by_q` row
  re-derived.
- Validator 17: four donuts, the A-B-C-D weights table row for row, C's section (mix, CAGR, drawdown, a row per
  Nasdaq weight with C's marked), and the lede's four CAGRs.
- Mutants: `m_cback` (the retired C back) replaced by `m_cfour` (C holding a fourth fund), `m_cpick` (C moved to
  another feasible row with its headline matched), `m_cq` (a weight's shallowest mix off) and `m_cold` (the old
  C's held-out inputs back).

**Errors found.** None in the published figures. Two layout faults were caught on the phone screenshots before
publishing: C's donut title wrapped to two lines beside D's, so it was shortened to "Three funds"; and the four
picks' labels on the efficient-mix chart overlapped, so each now takes its own side.

Not personal financial advice.

## 2026-11-17 — v110: markets roll to 16 Nov; volatility cut to 2.0 as the VIX closes back above its long run; year-1 readings re-researched; A, B and D unchanged; budget 25%, every raise guard now blocks

At the owner's instruction: run debugging, code review and a sanity check; hunt and fix errors; clean up; and
re-research and re-verify the data and math, the 22 funds, every portfolio's net 10-year CAGR, the budget gauge
at 1, 3 and 5 years (macro sentiment, market valuations and market trends), the four analyses at 1, 3, 5 and 10
years, and every portfolio's mix and fund selection.

**Cut-off and sources.**
- **Cut-off:** 02:00 UTC on Tue 17 Nov. By then New York, the VIX, the oil settles, Seoul, Tokyo, Manila and the
  peso had closed for 16 Nov; no Asian session of the 17th had.
- **Blocked:** every primary site was refused by the environment's network policy (proxy 403), as before: Cboe,
  CME, PSE, the Treasury, FRED, uitf.com.ph, atram.com.ph, BSP, PSA, PortWatch, the Fed, BLS, the BTr, JPX, KRX
  and ICE. Everything was read through search results.
- **Periodic items:** the weekly full fund check was done on 16 Nov. No month-end or quarter-end falls due (the
  band review is due 30 Nov). The WTI December contract's last trade is 20 Nov, and the VIX futures window ends
  19 Nov.

**Sessions rolled to 16 Nov.** Each chains from 13 Nov and is confirmed by two sources.

| Market | 16 Nov | Move | Sources |
| --- | --- | --- | --- |
| S&P 500 | 7,416.59 | −145.08 (−1.92%), third straight fall | Reuters, via MarketScreener; CappNotes |
| Nasdaq | 24,509.76 | −626.51 (−2.49%) | Reuters; CappNotes |
| Dow | 51,608.17 | −739.38 (−1.41%) | Reuters; CappNotes |
| VIX | 22.91 | +3.61 (+18.70%), back above 19.5 | CappNotes; Yahoo's Cboe quote |
| Brent, January | $92.44 | −$3.40 | Reuters, via Rallies; Newsquawk; CNBC |
| WTI, December | $85.72 | −$2.84 | Reuters; Newsquawk |
| KOSPI | 5,100.50 | −190.03 (−3.59%) | NoCutNews; Korea JoongAng Daily |
| Nikkei | 59,662.02 | −1,480.33 (−2.42%) | Xinhua; Jiji |
| PSEi | 5,481.88 | −111.61 (−2.00%), lowest since May 2020 | BusinessWorld; the Manila Times; the Tribune |
| Peso | 63.94 | 22 centavos weaker | BusinessWorld; the Manila Times |
| T-bills, 16 Nov auction | 6.567 / 6.748 / 6.932% | 364-day partly awarded | BusinessWorld; BusinessMirror; Context.ph |

**Settled.** The peso's 13 Nov close at 63.72 (the Tribune and BusinessWorld's 16 Nov report).

**Re-anchored.** Brent's year-ago base, to the 14 Nov 2025 settle of $64.39 (Reuters, via EnergyNow; the Al
Attiyah Foundation). It is two days off the Sunday anniversary; 10 Nov 2025 would have sat six days off. The y/y
is now +43.6%.

**Held, and why.**
- **Treasuries at 13 Nov.** 16 Nov had market quotes only (10-year 5.115-5.14%) and no par-curve figure by the
  cut-off.
- **FedWatch at 13 Nov (100%).** The one read dated 16 Nov (Admiral Markets: 91.1% for 25bp, 8.9% for 50bp, still
  100% in all) has no second source.
- **FactSet's forward P/E at 17.7x.** Its 13 Nov edition (18.3x; Q3 growth 31.9%) was read in its own PDF only.
- **Two trend sleeves' trailing returns, flagged.** IXJ's 3- and 5-year to 31 Aug and IXN's 5-year to 1 Sep, now
  76-77 days old. No newer figure was found in two sources.

**Disputes recorded.** VIX 22.42 / 23.01 / 23.72; WTI $85.39 (CNBC); Nikkei 59,676.

**Releases added.**
- **China's October activity** (16 Nov) missed on every measure: retail sales +0.4% (0.8% expected), industrial
  output +4.8% (5.3%), investment −8.1% for the year to date (−7.0%) (CNBC; Investing.com; Quartz).
- **The Gulf, 16 Nov.** UKMTO reported two tanker incidents near Hormuz, and Iran's navy said tankers struck mines
  (gCaptain; JNS; the Jerusalem Post). Oil flows through the Strait are recovering (Reuters; CNBC).

**The four analyses, re-judged.**
- **Macro sentiment: volatility CUT 2.5 → 2.0.** This is the condition v100 set when it raised it: a VIX close back
  above 19.5 undoes the raise. Its year-1 reading is cut 3.5 → 3.0, which implies 5.25 for years 2-3. The other
  six drivers hold:
  - Growth at 4.25: China's miss against a US economy still beating forecasts.
  - Geopolitics at 1.5: flows recovering, attacks continuing.
  - Monetary, inflation, earnings and valuation unchanged.
  - The headline gauge moves 2.31 → 2.28.
- **Regional rankings:** all four held at 1, 3, 5 and 10 years, their year-1 readings re-checked. China's miss
  joins Asia's year-1 evidence.
- **Market trend:** the window ends 30 Sep, so it is unchanged until the quarter-end roll.
- **Market valuation:** held at 8.0 now and 7.5 for year 1.

**The budget gauge (1, 3 and 5 years).** The year-1 research is dated 17 Nov.

| Span | Macro | Trend | Valuation | Reading |
| --- | --- | --- | --- | --- |
| Year 1 | 2.23 | 3.81 | 3.89 | 3.31 |
| Years 2-3 | 2.67 | 2.61 | 3.22 | 2.83 |
| Years 4-5 | 2.89 | 2.61 | 3.00 | 2.83 |

The gauge reads **2.93, hold at 25%**, unchanged. **All three guards now block a raise:** one month-end review of
two, geopolitics at 1.5, and the VIX at 22.91.

**Funds.** No notice from ATRAM or any target manager was found: J.P. Morgan, Fidelity, HSBC, Schroders, Allianz,
Invesco and BlackRock. Fees and targets are unchanged, so every fund forecast is unchanged.

**Portfolios: A, B and D unchanged.**
- **A:** 5 / 35 / 10 / 30 / 20, 7.31% / −24.9%.
- **B:** A's mix, 7.20% / −24.9%.
- **D:** 50 / 20 / 15 / 15, 7.25% / −24.8%, four funds.
- **Nasdaq Equity Income** nets 7.67%.

Volatility tilts no forecast (v107), so its cut moves only the gauges.

**Errors found and fixed (recorded before fixing).**
1. **The year-1 check compared the wrong date.** Since v103 it compared the data date with `rule_date`, the date
   the owner set the 1/3/5 rule, so it failed at the first roll past 15 Nov. The readings now carry their own
   `y1_date`, and the engine and the audit both check it (runbook 173).
2. **The year-1 volatility text was hard-coded "under its long run".** That was false at 22.91. It now reads the
   gap.
3. **The geopolitics note put 13 Nov's reason beside 16 Nov's Brent.** "Mixed signs on the talks" sat beside the
   latest settle, $92.44.
4. **The Asia note put 13 Nov's reasons beside 16 Nov's figures.** The Nikkei's fall read "as chip stocks
   recovered", and the KOSPI's carried 13 Nov's reason and sources. 61,142.35 was labelled 12 Nov's close, and
   "Seoul and Tokyo split" when both fell.
5. **The US note's 16 Nov moves carried 13 Nov's sources and no reason.**
6. **The summaries skipped 13 Nov.** The Nikkei read "after a 0.70% fall on 12 Nov" though it rose on 13 Nov.
   Items 3-6 are fixed by date-keyed reason tables that stop the build when a roll does not write the new
   session's own (runbook 172).
7. **The T-bill sentence was hard-coded "fully awarded".** The 16 Nov 364-day was partly awarded.
8. **The oil-quote checks never read the year-1 texts.** They do now, with the EIA's 2027 forecasts accepted as
   forecasts.
9. **The audit's day check had two faults.** It matched "3 Nov" inside "13 Nov", and it flagged the KOSPI's 16 Nov
   fall because 3 Nov's fall was also 3.59%.
10. **The review command said "six tabs".** There are five since v107.
11. **Errors made during this review, caught by the checks:**
    - "Brent fell $3.40 to $92.44" read as a $3.40 Brent level.
    - An f-string prefix was lost in the valuation note.
    - Two duplicate source URLs and an http link were added.
    - Five figures were typed into notes before they were inputs (3.45, 1.37, 60,000, 1,072, 5,479.35).

**Checks.** Engine 265/265 · audit 283/283 · page 16/16 · mutants 74/74 caught. All five tabs read at 390px with no
script errors and no horizontal scroll. Two new mutants: the year-1 research older than the data, and a stale
trailing return unflagged.

**Within two days of a limit.**
- FedWatch's 13 Nov read (18 Nov).
- The VIX futures strip (window ends 19 Nov).
- WTI December's last trade (20 Nov).

**Due before the next review.**
- The 16 Nov Treasury par curve (FRED, 17 Nov).
- New York's 17 Nov session.
- US October retail sales and Nvidia's results (17 Nov).
- The FOMC minutes and APEC (18 Nov).
- A VIX futures board in two sources before 19 Nov.
- The WTI roll to January (20 Nov).
- Michigan's final reading (20 Nov).
- A second source for FactSet's 13 Nov edition, or its 20 Nov edition.
- The Philadelphia Fed's Q4 survey.
- IXJ's and IXN's trailing returns.
- A FedWatch re-quote.
- The month-end band review (30 Nov).

A model's reading, not personal financial advice.

## 2026-11-16 — v109: the budget band fitted to where the gauge can go - hold 2.80-3.20, one point per 0.15; nothing moves today

At the owner's instruction, after asking whether the band-to-gauge ratio was the best: "Okay update it to best and
recommended." **Market data is unchanged** (v104, closes to 13 Nov).

**The problem.** v105 cut the gauge's 1-5 scale into 0.30-wide one-point steps around a 2.50-3.50 hold band, as if
the reading could travel the whole scale. It cannot, for three reasons:
- Four-fifths of the reading is years 2-5.
- In those years every driver's path steps back toward neutral, and the trend is reversal.
- Each view averages three parts (macro, trend, valuation).

Stylized extremes run through the gauge's own construction read about 2.0 to 3.7, so only 23-26% could ever be
reached. Six of the eleven steps the owner asked for were dead. These are not a backtest: the gauge has weeks of
history.

**The rule now.** Hold at 25% from 2.80 to 3.20, then one point per 0.15 of the reading:

| Reading | Budget |
| --- | --- |
| below 2.20 | 20% |
| 2.20-2.35 | 21% |
| 2.35-2.50 | 22% |
| 2.50-2.65 | 23% |
| 2.65-2.80 | 24% |
| **2.80-3.20** | **25% (hold)** |
| 3.20-3.35 | 26% |
| 3.35-3.50 | 27% |
| 3.50-3.65 | 28% |
| 3.65-3.80 | 29% |
| 3.80 and above | 30% |

The guards and the two-review rule are unchanged.

**The stylized cases** (published as `dd_gauge.reach`; drivers step 60% / 85% back to neutral by years 2-3 / 4-5):

| Case | Gauge | 0.15 steps | 0.30 steps |
| --- | --- | --- | --- |
| Every input at its best | 3.70 | 29% | 26% |
| A strong but expensive boom, 2021-like | 2.80 | 25% | 25% |
| A crash, cheap afterwards, 2008- or 2020-like | 3.23 | 26% | 25% |
| A stagflation shock, expensive going in | 2.25 | 21% | 24% |
| Every input at its worst | 2.04 | 20% | 23% |

**Alternatives tested and rejected.**
- 0.20 steps around a 2.70-3.30 hold use only 21-28%.
- 0.10 steps around a 2.85-3.15 hold put stagflation and the worst case on the same 20% floor, cut an expensive
  boom to 24%, and change the budget more often.

0.15 is the one that spreads the cases across the whole band, holds an expensive boom at 25%, and makes a raise
slightly harder to reach than a cut. That fits the tail: each point earns B 0.07-0.11pp a year but deepens its
Hormuz loss about 1.7 points.

**Today.** The gauge reads 2.93, inside the new hold band, so the budget stays at 25% for A, B and D and nothing
moves:
- **A**: 7.31% / −24.9%.
- **B**: 7.20% / −24.9%.
- **D**: 7.25% / −24.8%.

A raise now needs a reading of 3.20 (was 3.50), held at two month-end reviews, with geopolitics above 2.0 and the
VIX at or below 19.5. The 31 Oct review (2.93) is in the same hold band.

**On the page (Budget tab).**
- The bands table shows the new edges.
- "Why 20% to 30%" records the re-scaling.
- A new paragraph, "Why 0.15 a step", tabulates the five cases on the new and the old steps.

**Checks added.**
- **Engine** (265): the bands tile 1-5 with the 2.80-3.20 hold and 0.15 inner steps, and end steps at 2.20 and
  3.80. The band fits the reach: the worst case reaches 20%, the best 29% or more, and an expensive boom does not
  raise the budget.
- **Audit** (280): the bands re-derived from the owner's rule; every stylized case re-derived from its published
  inputs through the audit's own six-driver macro part, then banded on both the new and the old steps.
- **Mutants** (72): the old hold band put back; a case's reading moved off its inputs.

**Errors found and fixed.**
1. **The page's first draft re-typed the old steps in JavaScript** (2.5, 3.5, 0.3) to show where each case landed
   before. The engine now publishes `cap_v105`, `hold_v105` and `step_w_v105`, and the audit re-derives them.
2. **The five cases first printed as one run-on sentence** whose commas could not be parsed. They are a table now.
3. **The tab read-through showed "âˆ’" for the minus signs** in the "What each step buys" table. A check of the
   rendered cell found U+2212, the right character: the garbling was in the capture, not the page.

**Checks.** Engine 265/265 · audit 280/280 · page 16/16 · mutants 72/72 caught. All five tabs read at 390px with no
script errors and no horizontal scroll.

A model's reading, not personal financial advice.

## 2026-11-16 — v108: the regional rankings read year 1 on their own, so all four analyses are read at 1, 3, 5 and 10 years; A, B and D re-derive unchanged

At the owner's instruction: "Update portfolio A based on 10yrs macroeconomics sentiments, regional rankings, market
trends and market valuations from the 22 atrams lists selections. Update portfolio B and D based on 1, 3, 5, 10yrs
macroeconomics sentiments, regional rankings, market trends and market valuations from the 22 atrams lists
selections." **Market data is unchanged** (v104, closes to 13 Nov).

**What was missing.** The regional rankings were already one of v107's four analyses, but they were read at 3, 5
and 10 years only, with year 1 inside the 3-year score. Macro sentiment (v103), the market trend (momentum) and
market valuation (v107) each had a year-1 reading; the regions did not.

**The year-1 readings (1-10).** Each is researched from year-ahead evidence and sits half a point under its
three-year score. Years 2-3 are implied as (3 × the 3-year score − year 1) / 2.

| Region | Year 1 | Years 2-3 | Years 4-5 | Years 6-10 | Why year 1 is lower |
| --- | --- | --- | --- | --- | --- |
| US | 5.0 | 5.75 | 6.25 | 6.5 | The hiking end of the cycle (futures 4.73-4.78% by late 2027 against the Fed's 4.1%; 10-year 5.15%), against 15-16.1% earnings growth, 17.7x forward and IMF growth of 2.3% |
| Europe | 3.25 | 4.0 | 4.5 | 4.5 | Oil costs most in year 1 (EIA Brent $85.78 for 2027); ECB 2.50%, inflation 3.8%, PMI 51.7, IMF 1.2% growth; 15.4x forward the offset |
| Asia ex-Japan | 6.0 | 6.75 | 7.0 | 7.0 | Importers' oil bill, Japan's −0.1% third quarter and a BoJ hike in view, against ~27.5% earnings growth on 10.5x |
| Philippines (cash) | 4.75 | 5.5 | 5.75 | 5.5 | Thin real carry: bills 6.49-6.86% against BSP's 6.0% inflation for 2027 |

New sources: the IMF's October 2026 WEO, Chapter 1, and IANS (12 Oct 2026), for US growth of 2.3% in 2026 and 2027.
Not used for want of a second source: a euro-area 2027 earnings figure (Bloomberg Intelligence's 9%), and a China
2027 IMF figure whose vintage could not be confirmed.

**Why nothing moves.** On 1-5, the four spans at 10 / 20 / 20 / 50 reproduce every region's published blend exactly:
US 3.29, Europe 2.46, Asia 3.60 and Philippines 2.99. So every fund forecast and every pick re-derives unchanged:
- **A**, 10-year view: 7.31% / −24.9%.
- **B**, 1/3/5/10-year view: A's mix, 7.20% / −24.9%.
- **D**: 7.25% / −24.8%.
- **Budget**: 25%, gauge 2.93.

A 10% year-1 column beside the 3-year score's 30% would have counted year 1 twice and moved every forecast with no
new evidence (runbook 169).

**On the page.**
- **Macro tab.** The regional ranking shows year 1, years 2-3, years 4-5 and years 6-10, and the blend. Each
  region's *Why* opens with its year-1 reasoning. The eyebrows read 1Y / 3Y / 5Y / 10Y.
- **Portfolios tab.** A new table, "The four analyses, year by year", shows every reading A, B and D take, on 1-5:
  the four regions, the two macro drivers behind the rates and energy tilts, the five markets' trend and market
  valuation. Each is shown at year 1, years 2-3, years 4-5 and years 6-10, with B and D's 10/20/20/50 reading
  beside it. A reads the last span alone.
- **Wording.** The Portfolios summary and the drivers' note say year 1 is researched on its own.

**Checks added.**
- **Engine** (264): every region's year 1, implied years 2-3, monotone path and four-span blend; and the
  year-by-year table's weights, rows and readings.
- **Audit** (279): the same for each region, independently, including that its note states both readings; and the
  table re-derived cell by cell from the drivers, trend sleeves, valuation path and regions, each row within a
  rounding step of the blend the forecasts use.
- **Mutants** (70): a region's year 1 moved without re-implying years 2-3; a table cell moved with its reading.

**Errors found and fixed.**
1. **The year-1 notes first typed their own scores** ("5.0, half a point under the three-year 5.5"). They now
   derive them.
2. **The first derivation read the 3-year score after the 1-5 rescale** and printed "5, 2 points over the
   three-year 3". It now reads the research-basis score.
3. **At 390px the region table's headers ran together** ("YRS 2–3YRS 4–5"). Shortened to 1Y / 2–3Y / 4–5Y / 6–10Y.
4. **An unused input (`imf_us_2026`) failed the audit's orphan check.** The US note now quotes it.

**Checks.** Engine 264/264 · audit 279/279 · page 16/16 · mutants 70/70 caught. All five tabs read at 390px with no
script errors and no horizontal scroll.

A model's reading, not personal financial advice.

## 2026-11-16 — v107: A on 10 years, B and D on 1, 3, 5 and 10, from regional ranking, macro, trend and valuation; the Volatility tab removed; the gauge reads 1, 3 and 5 years; B moves to A's mix (7.20%), D rises to 7.25%

At the owner's instructions:
- "Update portfolio A based on 10yrs macroeconomics sentiments, market trends and market valuations from the 22
  atrams lists selections. Update portfolio B and D based on 1, 3, 5, 10yrs macroeconomics sentiments, market
  trends and market valuations from the 22 atrams lists selections. Remove volatility tab and do a house cleanup."
- "All portfolio still use the budget drawdown band."
- "Update also the drawdown budget gauge macroeconomic sentiments, market trends and market valuations based on
  deep researchs and analysis of 1, 3, and 5yrs."

**Market data is unchanged** (v104, closes to 13 Nov); the research is v106's. Three choices the instructions left
open were made as recommended and are recorded here for the owner to overrule:
1. The volatility tilt leaves every forecast, not just the tab. Volatility still sets each fund's volatility, so
   its drawdown.
2. Valuation tilts years 1-5 only. At 10 years it is neutral, because J.P. Morgan's long-run base already prices
   valuation.
3. B and D weight the years 10 / 20 / 20 / 50 by the years each reading covers. This is the old 30 / 20 / 50 split
   with year 1 read on its own.

**The four analyses** are now the regional ranking, macro sentiment (the rates and energy tilts), the market trend
and market valuation. Volatility is no longer one of them.
- **A** reads all four at 10 years alone. There macro, trend and valuation are neutral by construction, so A is
  unchanged: 5 / 35 / 10 / 30 / 20 (MM / Nasdaq Income / Tech / Infra / Asian Multi-Asset), **7.31% / −24.9%**.
- **B and D** read them at 1, 3, 5 and 10 years: year 1 10%, years 2-3 20%, years 4-5 20%, years 6-10 50%.
  - The ranking, macro and trend already read year 1 inside years 1-3 (30%), so for them nothing changes.
  - Valuation reads year 1 on its own: the valuation driver's path on 1-5 is 3.89 / 3.22 / 3.00 / 3.00, which
    blends to **3.133**.
  - At the regional rate, 0.675pp a point, that adds **+0.09pp to each equity fund**, +0.04pp to Asian
    Multi-Asset Income and +0.05pp to Global Allocation, on their equity shares. Cash gets nothing.
- **The volatility tilt is retired.** It had moved the forecasts −0.02 to +0.01pp (Nasdaq Equity Income −0.02).
  Nasdaq Equity Income nets 7.67% (from 7.56%).

**What moved.**

| | v106 | v107 |
| --- | --- | --- |
| A (10-year view) | 7.31% / −24.9% | 7.31% / −24.9%, unchanged |
| B (1/3/5/10-year view) | 10 / 35 / 5 / 20 GHC / 30, 7.10% / −24.9% | **5 / 35 / 10 / 30 / 20 AMAI = A's mix, 7.20% / −24.9%** |
| D (Nasdaq-led) | 50 / 20 / 15 / 15, 7.16% / −24.9% | same weights, **7.25% / −24.8%** |
| Budget | 25% (band 20-30%) | 25%, the band's budget for A, B and D |
| Gauge | 2.93 on 1/3/5 with a 10-year anchor | **2.93 on 1/3/5 only** |

- **Why B moved.** The valuation tilt lifts the equity funds by more than the multi-asset fund. Asian Multi-Asset
  Income (20%) replaces Global Health Care, and 5pp moves from cash to Global Technology. On B's view A and B are
  now one mix: the rule picks there what it picks on A's.
- **D** keeps its four funds. Each count's best: two 7.07%, three 7.22%, four 7.25%, five 7.25% at −24.9% (four wins
  the tie).
- **Budget steps.** Every step still applies to all three portfolios (CAGR / drawdown):

  | Step | A | B | D |
  | --- | --- | --- | --- |
  | 20% | 6.81 / −19.9 | 6.76 / −20.0 | 6.76 / −20.0 |
  | 30% | 7.75 / −29.9 | 7.64 / −30.0 | 7.67 / −29.8 |

- **What-ifs.** Without the valuation tilt, B holds the same mix for 7.12% and D its weights for 7.17%.
- **Held out, re-run.**
  - US Equity Opportunity at its listed 1.20% would take 20% of A, **15% of B** (was 20%) and **10% of D** (was 15%).
  - Global Bond Income at 1.59% would take **10% of D** (was 15%).
  - Asian Multi-Asset Income at the disputed 1.20% would take **20% of B**, as now (was 30% against none).
  - Global Infra at a 1.00% / 1.10% target charge: B 7.14% / 7.14%, and D 20% / **15%** (7.21% / 7.20%).

**The gauge** reads year 1, years 2-3 and years 4-5 only, at 20 / 40 / 40, each the mean of macro, trend and
valuation. The 10-year anchor (3.00) is no longer read or shown: it is neutral by construction, it is what the 25%
base stands for, and it sets A's forecasts. It never entered the value, so the value holds: **2.93, hold at 25%**.
- The payload's `dd_gauge.parts` has three spans.
- The Budget tab says why 10 years is not read.

**The Volatility tab is removed.** Five tabs remain: Macro, Funds, Portfolios, Budget and Report.
- Its drawdown model moved to the Portfolios tab: "How each drawdown is estimated". That covers each fund's
  volatility, k, calibration and the money-market floor.
- The vol chart, the tilt tables and the horizon-weight and curve sentences went with it.
- The Report's section 2 now reads "Volatility, in the drawdowns only".

**Errors found and fixed (recorded before fixing).**
1. **A second `m_band` mutant silently replaced the first** (the v105 one).
   - Python keeps the last definition, so the run counted 63 mutants where 64 were written.
   - Renamed to `m_band30`, and `mutate.py` now asserts every mutant name is defined once.
2. **The new engine check used `_all_f` before its definition.** It now reads the payload's own fund lists.
3. **The audit's valuation re-derivation called `to5` before the audit defines it.** It now uses a local rescale.
4. **`heldout_sens.py` crashed on the retired `VOL_SENS`.** The line is removed.
5. **The engine's log line printed the retired `ramp_10y`.** It is rewritten.
6. **The Portfolios lede still said B "reads them at 3Y, 5Y and 10Y (3Y 30% / 5Y 20% / 10Y 50%)".**
   - It read the old `hz_weights`.
   - It now reads `hz_split`: year 1, years 2-3, years 4-5 and years 6-10.
7. **D's lede listed "volatility" among the four analyses, "read at 3, 5 and 10 years".** Corrected.
8. **With B on A's mix, the A-against-B sentences went false.**
   - The Report's conclusion read "cutting expected maximum drawdown from −24.9% to −24.9%".
   - Its lede said "the same return ... with less risk", and the one-sentence verdict "0.0pp more drawdown".
   - The Portfolios note said "level with A's 7.20%, with 0.0pp less drawdown".
   - Each now tests for the same weights first and says A and B are one mix (runbook 168).

**House cleanup.**
- **CSS.** Removed the four rules the Volatility tab left (`.legend`, `.lgi`, `.stat`, `.stats`) and six older
  dead ones (`.callout`, `.chip.neu`, `tr.tot`, `.kv dd.wrap`, `.vsbadge`, `.mon .idx`). A scan now finds no
  unused class.
- **Engine.** Removed the dead names `GAUGE_Y1`, `GAUGE_Y23` (replaced by v106's parts) and `UNIV_BEST`.
- **Payload.** The `jepq_vol`, `ndx_vol`, `jepq_beta` and `acwi_it_mix` fields were published but read nowhere.
  The audit now re-derives the covered-call factor from them and checks the tech sleeve's mix.
- **Comments.** The A/B column comment in the engine now names the four analyses and the year split.
- **Audit.** It re-derives every fund's valuation tilt from the driver path and checks the published channel
  (blend, weights = `hz_split`).
- **Validator.** It requires five tabs and no Volatility tab.
- **Mutants.** Four new ones: a valuation tilt moved with its total and net, the blend off its path, `tilt_vol`
  back on a fund, and the covered-call factor off its inputs.

**Checks.** Engine 262/262 · audit 274/274 · page 16/16 · mutants 68/68 caught. All five tabs read at 390px with no
script errors and no horizontal scroll.

A model's reading, not personal financial advice.

## 2026-11-16 — v106: market valuation becomes the budget gauge's third part, researched at 1, 3, 5 and 10 years; the gauge reads 2.93, hold at 25%; A, B and D unchanged

At the owner's instruction: "Update also the drawdown budget gauge macroeconomic sentiments, market trends and
market valuations based on deep researchs and analysis of 1, 3, 5, and 10yrs." **Market data is unchanged** (v104,
closes to 13 Nov).

**The rule.** Each view now reads the mean of three parts, where it read two (macro drivers and market trend):
1. **Macro sentiment** - the six drivers other than valuation, their weights scaled to sum to one.
2. **Market trend** - unchanged.
3. **Market valuation** - the valuation driver's own path, on 1-5.

Valuation was already a tenth of the macro drivers. Reading it beside them unchanged would have counted it twice,
so the macro part leaves it out. The Macro tab's headline gauge (2.31) keeps all seven drivers. The spans and
weights (year 1 20%, years 2-3 40%, years 4-5 40%; years 6-10 the anchor), the 20-30% band and the guards are
unchanged.

**The readings (1-5).**

| Span | Macro (six) | Trend | Valuation | Reading |
| --- | --- | --- | --- | --- |
| Year 1 | 2.25 | 3.81 | 3.89 | 3.32 |
| Years 2-3 | 2.66 | 2.61 | 3.22 | 2.83 |
| Years 4-5 | 2.89 | 2.61 | 3.00 | 2.83 |
| Years 6-10 | 3.00 | 3.00 | 3.00 | 3.00 |

**Gauge 2.93**, from 2.80: valuation lifts it, because forward multiples sit below their averages. It stays in the
hold band (2.50-3.50), so the budget stays at 25% and A (7.31% / −24.9%), B (7.10% / −24.9%) and D (7.16% / −24.9%)
do not move. The 31 Oct month-end review is restated at 2.93: the paths, the valuation path and the trend window
are unchanged since 30 Oct, so the same inputs give the same reading. Guards: one month-end review of two;
geopolitics 1.5 fails; the VIX clear at 19.30.

**The research, span by span.**
- **Valuation.**
  - Now 8.0 (on 1-10). The S&P 500 is on 17.7x forward earnings (5 Nov), the lowest since 2023 and below its
    19.8x and 19.1x averages (FactSet; FX News Group).
  - **The CAPE has eased to 38.9 (6 Nov) from 40.7 in October** (HistoryOfMarket; the Buffett Indicator), still
    near the 44.2 record. Other November prints - 38.43, 38.8 and 39.86 - are recorded as disputes.
  - Year 1, 7.5: too short for the CAPE to bite, while the discount narrows as prices recover.
  - Years 1-3, 6.5, so years 2-3 6.0: Asia and Europe cheap, the S&P below its forward averages, the CAPE near a
    record.
  - Years 4-5 and 6-10, 5.5: the funds' ten-year base returns already price the starting multiple. Vanguard's
    model has US stocks at 4.8-6.8% a year for the decade, against J.P. Morgan's 7.5%.
  - Every valuation score held: the CAPE's fall and the lower forward P/E confirm it, and neither moves it.
  - Not re-read in two sources, so held: Nasdaq-100 forward P/E (22.4x carried; MacroMicro 24.53 and
    HistoryOfMarket 19.2-22.4 disagree), Asia ex-Japan (10.5x), Europe (15.4x, from 5 Sep) and the PSEi.
- **Macro sentiment.** Every score held at each span.
  - The new evidence since 15 Nov reinforces the readings without moving them: October PPI +6.5% on the year,
    Japan's Q3 contraction, FedWatch's 100% December hike, the 10-year at 5.15%, Michigan's 51.0.
  - The 5y5y inflation forward is 2.17% on 12 Nov in FRED only; 23 Oct's 2.20 is kept.
- **Market trend.** Held. The window is the four quarters to 30 Sep and the trailing 3- and 5-year runs to that
  date; it rolls after 31 Dec, when the fourth quarter closes.

**Page.**
- The readings table gains a "Market valuation" row, and labels the macro row "six, without valuation".
- The research section gains a market-valuation card: now, year 1, years 2-3, years 4-5 and years 6-10 on 1-10
  and on 1-5, with the evidence.
- The driver table marks valuation as read on its own, and its total row is the six-driver macro part.
- "Why these two" is now "Why these three".

**Checks.**
- The engine and the audit re-derive the six-driver macro part from the drivers' own weights, and the valuation
  part from its path.
- The restatement check reads the three parts.
- A new mutant (a valuation part off its path).
- Seven sources added: the CAPE readings and the Vanguard reports.

**Due:** a November forward P/E in two sources for the Nasdaq-100, Asia ex-Japan, Europe (15.4x is from 5 Sep) and
the PSEi; a second source for the 5y5y.

Checks: engine 264/264; audit 260/260; page 16/16 at phone width; mutation test 64/64 caught. The Budget tab was
read at phone width.

## 2026-11-16 — v105: the drawdown budget band widened to 20-30% at the owner's instruction; budget 25%, A, B and D unchanged

At the owner's instruction: "Wider the band of budget drawdown to 20-30%". **Market data is unchanged** (v104,
cut-off 02:00 UTC on 16 Nov, closes to 13 Nov).

**The rule.** The band ran 24-27% in four bands: under 2.50 → 24%, 2.50-3.50 → 25%, 3.50-4.25 → 26%, 4.25 and
over → 27%. It now runs **20% to 30% in one-point steps**. The 25% base still holds from 2.50 to 3.50, and the rest
of the 1-5 reading is cut into equal 0.30 widths on each side:

| Reading | Budget |
| --- | --- |
| 1.00-1.30 | 20% |
| 1.30-1.60 | 21% |
| 1.60-1.90 | 22% |
| 1.90-2.20 | 23% |
| 2.20-2.50 | 24% |
| 2.50-3.50 | 25% (hold) |
| 3.50-3.80 | 26% |
| 3.80-4.10 | 27% |
| 4.10-4.40 | 28% |
| 4.40-4.70 | 29% |
| 4.70-5.00 | 30% |

**Unchanged**, because the instruction names only the band:
- the guards (two month-end reviews in the same band; geopolitics above 2.0 and the VIX at or under its long run
  before a raise);
- the rule that the budget moves to the band's step once they clear.

The derived 26.97% the 25% base replaced now sits inside the band, at its 27% step.

**Effect today: none.** The gauge reads 2.80, inside the unchanged hold band, so the budget stays at 25% and A
(7.31% / −24.9%), B (7.10% / −24.9%) and D (7.16% / −24.9%) do not move. The steps (CAGR / drawdown):

| Budget | A | B | D | B, Hormuz |
| --- | --- | --- | --- | --- |
| 20% | 6.81 / −19.9 | 6.67 / −20.0 | 6.67 / −20.0 | −36.8 |
| 25% | 7.31 / −24.9 | 7.10 / −24.9 | 7.16 / −24.9 | −44.9 |
| 30% | 7.75 / −29.9 | 7.53 / −29.9 | 7.57 / −29.9 | −53.7 |

Each point of drawdown buys B 0.07-0.11pp a year across the band, with no step where the trade-off turns. B's
Hormuz loss deepens about 1.7 points per point of budget.

**What the finer band changes.** The persistence guard reads bands. Outside the hold band, two month-end readings
must now land within 0.30 of each other to count as the same band (runbook 165).

**Page.** The Budget tab's bar, band table, step table (now eleven rows) and notes read the bands from the
payload. "Why the steps stop at 27% and 24%" is replaced by "Why 20% to 30%". The sentence "by one step at a time"
is corrected to "to the band's step": the budget has always moved straight to the band's step once the guards
clear (error 1).

**Checks.**
- The engine's band check now asserts the eleven steps and equal widths.
- Its ceiling check asserts the band instead of 27%.
- The audit re-derives the band from the owner's three facts.
- A new mutant (a band past 30%) is caught.

**Errors found and fixed (recorded before fixing).**
1. The page and the claims register said the budget moves "by one step at a time". The engine has always moved
   it straight to the band's step. With four bands the difference was at most two points; with eleven it would be
   five. The text now says what the rule does.
2. The runbook's gauge section still described three parts (volatility included), 3Y/5Y/10Y views and 60/40
   weights - stale since v90 and v103. Rewritten.
3. Made in this change: the new mutant was named `m_band`, a name already taken by the "gauge outside its band"
   mutant. Python kept the second definition, silently dropping the first, and the run counted 62 mutants where 63
   were written. Renamed `m_band30`, and the harness now refuses to run if any mutant name is defined twice.

Checks: engine 263/263; audit 260/260; page 16/16 at phone width; mutation test 63/63 caught. The Budget tab was
read at phone width.

## 2026-11-16 — v104: New York, oil, the VIX, Treasuries, Seoul, Tokyo and Manila roll to 13 Nov; October PPI, November Michigan and Japan's Q3 GDP added; FactSet's 17.7x forward P/E carried; the week's fund check; A, B and D unchanged

A full review at the owner's instruction (debug, code review, sanity check, error hunt, cleanup, and a re-check
of the data, the 22 funds, the portfolios, the budget gauge and the four analyses). Cut-off **02:00 UTC on Mon
16 Nov**. Closed by then: New York's, the VIX's, the oil settles' and the Treasury market's 12 and 13 Nov sessions;
Seoul's, Tokyo's and Manila's 13 Nov sessions. No Asian 16 Nov session had closed. Every primary site tested -
Cboe, CME, ICE, PSE, KRX, JPX, the US Treasury, the Fed, BLS, FRED, IMF PortWatch, the Bureau of the Treasury, PSA,
BSP, uitf.com.ph and atram.com.ph - returned no connection (the Default environment); primary figures were read
through search results. Periodic items: **the weekly full fund check** (this is the week's first review); no
month-end (30 Nov) or quarter-end. Contract dates: the VIX's November future settles 18 Nov and the strip's window
ends 19 Nov; WTI December's last trade is 20 Nov; Brent January expires 30 Nov.

**Rolled.**
- S&P 500 7,561.67 (−0.40%), Nasdaq 25,136.27 (−0.91%), Dow 52,347.55 (+0.10%) on 13 Nov, after 12 Nov's falls
  (−0.35%, −0.39%, −0.36%) as Nvidia said Jensen Huang had resigned (CappNotes; AP; TheStreet; StockTitan).
- VIX 18.70 (+6.92%) on 12 Nov and 19.30 (+3.21%) on 13 Nov, still 0.20 under the 19.5 long run (CappNotes;
  FRED; CNBC; Hollowpoint).
- Brent January $95.82 (+3.30%) on 12 Nov, on unconfirmed Houthi claims against Saudi oil sites and Iranian
  reports of tanker blasts, and $95.84 (+$0.02) on 13 Nov; WTI December $88.74 and $88.56 (Reuters; EnergyNow;
  FinanceFeeds; Rigzone).
- Treasury par curve: 10-year 5.10% (12 Nov) and 5.15% (13 Nov); 2-year 4.86% and 4.88%; 30-year 5.47% (the
  Treasury's table; the Fed's H.15; Stockinsky; StockMarketWatch; Forbes).
- KOSPI 5,290.53 (−0.98%); Nikkei 61,142.35 (+0.53%) after 60,819.36 (−0.70%) on 12 Nov, which now chains both
  ways (the 12 Nov dispute stays open for Nikkei's own figure); PSEi 5,593.49 (−1.18%), **a new 2026 low**.
- FedWatch re-quoted at 13 Nov: a December hike still 100% priced (Stocktwits; KuCoin).

**Held:** the peso at 12 Nov's 63.70 (13 Nov reported as 63.72 and 63.68); the 9 Nov T-bill auction (16 Nov's
results come after the cut-off); PortWatch's 8 Nov count (its latest publication); the VIX futures strip, flagged,
to the end of its window on 19 Nov; FactSet's 30 Oct season counts (its 6 Nov counts are in FactSet's own pages
only).

**Added.** US October PPI: +0.3% on the month against 0.4% expected, 6.5% on the year, the most since November
2022 (BLS; Babypips; Economy.com). Michigan's November first read, 51.0 against 48.0 expected (see error 1).
Japan's Q3 GDP, −0.1% at an annual rate against +0.3% expected (Xinhua; AP). FactSet's forward P/E: 17.7x on
5 Nov, from 18.7x, the lowest since November 2023 (FactSet; FX News Group). The Gulf: the 12 Nov claims, the IEA's
surplus call, the stalled talks. Calendar: US PPI and Japan's GDP retired; nothing new in two sources. 42 sources
added to the Report tab's list, each with its link.

**Funds - the week's full check.**
- ATRAM's notices: none new; the 14 Sep trust-fee rise stands.
- Target managers' notices: one found - Fidelity's 22 Oct notice amending its umbrella's articles, which names
  Global Technology's classes. It is no fee or mandate change, so no forecast moves.
- Nasdaq Equity Income's target charge reconfirmed at 0.35% (justETF; finanzen.net).
- No 31 Oct holdings were found in two sources, so the 30 Sep lists stay; their limit is 29 Nov.
- The 1-year test could not be refreshed: uitf.com.ph is blocked and not indexed, so the 5 Nov figures stand.
- Held-out what-if re-run: every weight identical.

**Scores.** Every score HELD (DRIVER_PREV unchanged). Volatility stays at 2.5: its undo was set at a VIX close
above the long run, and 19.30 is under it, though the VIX rose two sessions running and Seoul fell twice. Gauge
2.31. The budget gauge holds at 2.80 (year 1 3.12, years 2-3 2.67, years 4-5 2.76). Hold at 25%; guards: one
month-end review of two, geopolitics 1.5 (fails), the VIX clear at 19.30.

**Portfolios (re-run, unchanged).** A 7.31% / −24.9% (10-year view); B 7.10% / −24.9%; D 7.16% / −24.9%, four
funds. The futures strip the volatility model reads is unchanged, so no fund's drawdown moved.

**Errors found and fixed (recorded before fixing).**
1. **Michigan's November first read (6 Nov, 51.0) was missed by the v94-v103 reviews.** The check only asked
   whether October's reading was final. The reading is now carried, and the check requires the newest edition
   (a reading no more than 21 days old), with a planted-error test for it.
2. FactSet's 6 Nov update (forward P/E 17.7) was not rolled by v100 or v102. It is now carried under its own date.
3. The volatility note and summary hard-coded "fell" beside the latest move. They would have printed "fell 3.21%"
   for a rise; the engine's sign check caught it. The verb now comes from the move's sign.
4. **The geopolitics note bound the latest Brent settle to 11 Nov's move and sources** ("$95.84 on 13 Nov, up
   $1.27 (Reuters, via The Star; Vantage Markets)"), and no check caught it. Each Brent figure in that note is now
   read by its own date.
5. The monetary note had static text beside rolling figures:
   - "after October's CPI, from 100% on 10 Nov"
   - "the last close carried"
   - the 2-year's 10 Nov sources beside a 13 Nov figure
   - "its 10 Nov close being in one source" beside the 30-year
   Its summary also said the CPI came "then", after a 13 Nov read. All rewritten.
6. Other notes printed one day's wording beside another day's figure:
   - The Asia note called the 13 Nov Nikkei "a third straight gain", after a fall, with 11 Nov's sources.
   - It explained 13 Nov's KOSPI with "Nvidia's fall in New York's after-hours".
   - The US note printed fixed sources beside whichever session was latest.
   All are now date-guarded or rewritten.
7. The Philippine note restated "its 2026 low" after the PSEi had just set it. Removed.
8. The valuation note's reasoning, "the discount widened on a fall in prices, not a rise in earnings", is wrong for
   the year: FactSet's forward EPS rose 33.6% against the price's 7.4%. It now cites only the 30 Oct-5 Nov step,
   which did come with the sell-off.
9. Made in this review and caught by the engine's placeholder check before publishing: a line of the valuation note
   lost its f-string prefix. Fixed.
10. The audit flagged a new Michigan input that nothing read. Removed.

**Within two days of a limit:** FedWatch's 13 Nov read (five-day limit, 18 Nov). Also near: the VIX futures strip
(window ends 19 Nov), WTI December's last trade (20 Nov), PortWatch (22 Nov) and the T-bill auction (23 Nov).

**Due before the next review.**
- New York's 16 Nov session.
- Asia's 16 Nov closes.
- The 16 Nov T-bill auction.
- US retail sales and Nvidia's results (17 Nov).
- The FOMC minutes (18 Nov).
- A new VIX futures board in two sources before 19 Nov.
- The WTI roll to January (20 Nov).
- Michigan's final (20 Nov).
- FactSet's 13 Nov update.
- The Philadelphia Fed's Q4 survey.
- A Brent settle nearer 13 Nov 2025 for the y/y base.
- The month-end band review (30 Nov).

Checks: engine 263/263; audit 260/260; page 16/16 at phone width; mutation test 62/62 caught (one new mutant: a
final Michigan reading past its next edition). All six tabs read at phone width.

## 2026-11-15 — v103: the drawdown budget reads 1, 3, 5 and 10 years, with a researched year ahead; the gauge holds at 2.80, 25%; A, B and D unchanged

At the owner's instruction: "Update drawdown budget with 1, 3, 5, 10yrs deep research and analysis of macro
economics sentiments and market trends." **Market data is unchanged** (v102, cut-off 15:45 UTC on 12 Nov);
this change adds evidence about the year ahead, not new closes. B and D keep their 3/5/10-year view, A its
10-year view: the owner's instruction names the budget.

**The rule.** The gauge read the 3- and 5-year views at 60 / 40. It now reads three spans of the first five
years, each weighted by the years it covers: **year 1 (20%), years 2-3 (40%) and years 4-5 (40%)**, with years
6-10 shown as the neutral anchor. Year 1 is researched on its own. Years 2-3 are implied: the 3-year reading the
portfolios use is the average of years 1-3, so years 2-3 = (3 x the 3-year reading - year 1) / 2. That keeps
every fund forecast and pick where it was and counts no year twice. The trend splits the same way: year 1 is
momentum (the past four quarters' z) and the later spans are reversal (the trailing 3- and 5-year runs).

**The year-1 research, on 1-10 (5.5 neutral), now → year 1.**
- Monetary policy 2.0 → 2.0. The futures price about 4.73-4.78% for late 2027 (RateProbability; the December
  2027 SOFR future, UCL Financial Journalism), above the Fed's own 4.1% median. BSP is at 5.50% and the BoJ
  has a December hike flagged.
- Inflation 2.0 → 2.75. US PCE inflation is forecast at 2.3% in 2027, core 2.4% (Philadelphia Fed survey,
  Q3 2026; FOMC June). The EIA has Brent averaging $85.78 in 2027, up from $83.74 a month earlier (EIA STEO;
  Rigzone; Anadolu). Against that, BSP sees 6.0% in the Philippines and Japan's producer prices rose 7.1%.
- Growth 4.25 → 4.5. The IMF has the world at 3.4% in 2027 and the Philippines at 5.1%.
- Earnings 7.0 → 7.0. S&P 500 growth of 15-16.1% in 2027 (LSEG I/B/E/S via Reuters; FactSet, 6 Nov).
- Valuation 8.0 → 7.5. The discount narrows as prices recover.
- Volatility 2.5 → 3.5. The curve's one-year implied volatility is 18.87, under the 19.5 long run.
- Geopolitics 1.5 → 2.0. The EIA assumes the Hormuz disruption eases to 1.9 then 1.3 mb/d in 2027; the
  Strait stays shut.

**Readings (1-5).**
| Span | Macro | Trend | Reading |
| --- | --- | --- | --- |
| Year 1 | 2.42 | 3.81 | 3.12 |
| Years 2-3 | 2.72 | 2.61 | 2.67 |
| Years 4-5 | 2.90 | 2.61 | 2.76 |

**The gauge is 2.80: hold at 25%.** On the old rule it also read 2.80; the engine and the audit both check
that the split lands within a rounding step of it. The 31 Oct month-end review is restated on the new rule,
unchanged at 2.80. The guards are unchanged:
- persistence: 1 of 2 reviews on record; the next is 30 Nov.
- geopolitics: 1.5, which must be above 2.0 before any raise; this guard fails.
- the VIX: clear, at 17.49.

**Portfolios: A, B and D are unchanged**, with every weight identical:
- A: 7.31% / −24.9%
- B: 7.10% / −24.9%
- D: 7.16% / −24.9%, four funds

**Page.** The Budget tab's readings table gains a "Years covered" row. A new section, "The year ahead", shows
each driver now, in year 1, in years 2-3 and in years 4-5, with the evidence for each year-1 reading, and each
market's trend by span. Ten sources were added to the Report tab's list, each with its link.

**Errors found and fixed (recorded before fixing).**
1. In this session's earlier hypothetical answer, a 1/3/5/10 gauge was given as 2.76. That figure
   double-counted year 1, because it reused the 1-3-year average for years 2-3. On the correct split the
   gauge is 2.80.
2. The new check dated the rule against the data date (`rule_date <= REVIEW_DATE`). The rule is dated
   15 Nov and the data 12 Nov, so the check failed. It now requires `AS_OF <= rule_date`.
3. The parts check compared every view's macro reading with the 3- and 5-year driver gauge. It is now
   restricted to the views where the two coincide (years 4-5, years 6-10). The year-1 and years 2-3 parts are
   re-derived from the drivers instead.
4. The audit flagged a new input that nothing read (the EIA's previous 2027 Brent forecast). The inflation
   note now quotes it.
5. Read at phone width:
   - The spans printed capitalised and hyphenated mid-sentence ("Years 2-3"); they now print as "years 2–3".
   - A draft trend note would have said every market reads below 3 after year 1. Global health care reads
     3.07, so the note is now built from the scores.
   - "Every market read" now reads "Every market reads".
6. Found while researching: FactSet's 6 Nov Earnings Insight has the S&P 500's forward P/E at 17.7 on 5 Nov,
   from 18.7 on 30 Oct. The v100 and v102 reviews kept the 30 Oct figures. They stay held here, because this
   change is not a market review; see the due list below.

**Due before the next review.**
- FactSet's 6 Nov update (forward P/E 17.7) and its 13 Nov update. Roll the FactSet block once a second
  source is found.
- The Philadelphia Fed's Q4 2026 survey, due mid-November. Re-read year 1's inflation evidence when it is out.
- The month-end band review on 30 Nov, the first under the new rule.
- Carried from v102: the VIX futures strip (November settles 18 Nov; the window ends 19 Nov), WTI December's
  last trade on 20 Nov and Brent January's expiry on 30 Nov.

Checks: engine 263/263; audit 259/259; page 16/16 at phone width; mutation test 61/61 caught (two new
mutants: a year-1 score that no longer splits the 3-year path, and a market's year-1 trend off its z). The
Budget tab was read at phone width.

## 2026-11-12 — v102: Manila's 12 Nov closes in; the oil settles re-sourced under the tightened wire rule; jobless claims, Japan's producer prices, the G7 statement and Nvidia's CEO change added; A, B and D unchanged

The first review under the updated command (`REVIEW_COMMAND.md`). Cut-off **15:45 UTC on Thu 12 Nov**, eight
and a half hours after v100's. Closed by then: Seoul's, Tokyo's and Manila's 12 Nov sessions. Not closed: New
York's 12 Nov session (it opened at 14:30 UTC) and the Treasury market's. Every primary site tested - Cboe,
CME, ICE, PSE, KRX, JPX, the US Treasury, the Fed, BLS, FRED, IMF PortWatch, the Bureau of the Treasury, PSA,
BSP, uitf.com.ph, atram.com.ph and the managers' sites - returned no connection; this session runs on the
Default environment and cannot be moved to the ClaudeAtram one. Periodic items: none due (the weekly full
check ran on 10 Nov; the month-end band review is 30 Nov; the trend window rolls after 31 Dec). Contract
dates ahead: the VIX's November future settles 18 Nov, WTI's December last trades 20 Nov, Brent's January
expires 30 Nov.

**Rolled.** PSEi 5,660.55 (−0.57%) and the peso 63.70 (45 centavos weaker) on 12 Nov (the Inquirer; the
Daily Tribune). **Held:** the Nikkei at 11 Nov - its 12 Nov close is reported three ways (60,816.00,
60,758.34, about 60,819); New York, the VIX and the oil settles at 11 Nov; Treasuries at 10 Nov; FedWatch's
10 Nov read (100%, good to 15 Nov); the 9 Nov T-bill auction; the VIX futures strip to its 19 Nov window.

**Re-sourced.** The owner's command now counts a rewrite of a wire story as the wire. v100 carried the
11 Nov Brent and WTI settles on Reuters and MLQ; MLQ is a rewrite, so it no longer counts. Vantage Markets'
own settlement table gives the same $92.76 and $86.53, so the settles stand on Reuters and Vantage.

**Added.** US initial claims 200,000 in the week to 7 Nov, against 195,000 expected (Reuters; FXStreet),
replacing the week to 31 Oct. Japan's corporate goods prices +7.1% on the year in October, against 6.5%
expected (the BoJ; Reuters). The G7 foreign ministers' 11 Nov call on Iran to stop attacking ships (the Media
Line; Iran International). **Nvidia: Jensen Huang resigned as chief executive on 12 Nov**, Colette Kress
interim (Nvidia's release and 8-K; Axios); the shares were about 10% lower before New York opened - not yet a
close, so no figure moves on it. It is the event that matters most for Nasdaq Equity Income: Nvidia was its
target's largest holding at the last look-through (7.4% of the US sister fund, 30 Sep).

**Scores.** DRIVER_PREV set to v101's published scores. Every score HELD; Volatility at 2.5 (its raise
stands; a VIX close above 19.5 would undo it, and New York's 12 Nov session had not closed). Gauge 2.31; band
2.80, hold at 25%; guards as v100 (persistence 1 of 2, geopolitics 1.5, the VIX clear at 17.49).

**Portfolios (re-run, unchanged).** A 7.31% / −24.9% (10-year view); B 7.10% / −24.9%; D 7.16% / −24.9%,
four funds. The held-out what-if re-ran and every weight came back identical.

**Funds.** Not the week's first review. No ATRAM or target-manager notice found.

**Errors found and fixed (recorded before fixing).**
1. Rolling the peso and the PSEi to 12 Nov would have printed 11 Nov's reasons ("after the hot US CPI";
   "on the hot US CPI ... lower foreign direct investment") beside 12 Nov's moves. Each reason now sits with
   its own date, the latest behind a date guard.
2. A source description written in this review, "(preliminary) - +7.1%", tripped the audit's malformed-sign
   check; reworded.
3. Read at phone width: the Asia note said Tokyo's 12 Nov close "is reported two ways" - three since this
   review; it now counts the dispute list.
4. The peso's latest close printed as "63.7" in the Philippines note and its summary - the raw float, which
   dropped the trailing zero; both now print two decimals.
5. The volatility note said the 10 Nov VIX close was "withheld in the last review" - true in v100, false once
   v101 and v102 followed; it now names the 10 Nov review.

Checks: engine 259/259; audit 255/255; page 16/16 at phone width; mutation test 59/59 caught, re-run after
the last wording fixes. All six tabs read at phone width.

## 2026-11-12 — v101: Portfolio C retired at the owner's request; A, B and D unchanged

At the owner's instruction: "Remove and clean up the portfolio C". **Market data is unchanged** (the v100
review, cut-off 07:15 UTC on 12 Nov). C - Nasdaq Equity Income held at exactly 50%, the one exemption from
the 35% cap, the rest by B's rule on the 3/5/10-year view - was first added on 25 Sep, retired in v76,
restored in v82 and is now retired again. Its last pick, for the record: 5% Peso Money Market, 50% Nasdaq
Equity Income, 20% Global Health Care, 20% Global Infra Equity, 5% Asian Multi-Asset Income, 7.14% / −24.9%.

**Nothing else moves.** C had its own pinned search (8,289 mixes); A, B and D read nothing of it. A stays
7.31% / −24.9% (10-year view), B 7.10% / −24.9% and D 7.16% / −24.9% (3/5/10-year view); the budget is 25%,
the band 2.80. The held-out what-if re-ran without C and every A, B and D weight came back identical.
D keeps its own names and rule (Nasdaq Equity Income the largest of two to five funds, no cap, no cash
floor): the letters are not reshuffled, so "D" means what it meant yesterday.

**Removed.**
- **Engine:** C's pinned search pass and its `univ_mixes(pinned=...)` branch, `PIN_W`, its picks
  (live, every what-if, every budget step), `PC_*`, the `portfolio_c` payload and `c_k`; the held-out
  inputs `useq_w_c_*`, `gbi_w_c_*`, `amip_w_c_alt`, `ginf_w_c_alt` and `ginf_cagr_c_alt`, and the prose
  that quoted them. Its five checks went with it; a new one holds it gone, and no note may name C as a
  portfolio.
- **Page:** C's donut, its column in the versus, headline, stress, peso and budget-step tables, its mark
  on the frontier, its line in every what-if, the fund slides' "Weight in A / B / C / D", and every sentence
  comparing D or B with C. Where a comparison carried information it now reads against B or D: D's lede
  sets it beside B (0.06pp above, the same drawdown), the one-sentence verdict names D's trade-off (no cap
  or cash floor) in place of C's, the conclusion gives D's return per drawdown, and the cash note says D
  holds none. Section titles read "A vs B vs D" and "three portfolios".
- **Audit:** C's re-derivations, limits, pin and pick re-run, its mix count, and C in the budget check
  and the "none holds it" check; a new check holds C absent from the payload, the what-ifs, the steps and
  the coefficients. **Validator:** three donuts, none for C; the A-B-D table; the lede's three CAGRs.
  **Mutants:** `m_pin` (C off its pin) retired; `m_cback` plants C back in the payload and must be caught;
  `m_vol` now perturbs D's volatility.
- **heldout_sens.py:** C's pinned pass; A, B and D are re-run.

**Errors found and fixed while cleaning up (recorded before fixing).**
1. Six engine check loops written over A, B and C had never covered D - each portfolio's zero-shock
   stress row, its scenario drawdowns (labelled "of A and B" since v56), its drawdown re-derivation from
   the coefficient, its peso values and its coefficient's provenance: they now run over A, B and D, and D
   passes each.
2. The payload's comment on `portfolio_d` still said "exactly two other funds", the v96 rule replaced in
   v99. Corrected.

Checks: engine 259/259 (C's five gone, one added); audit 254/254 (C's rows gone, one added); page 16/16 at
phone width; mutation test 59/59 caught, `m_cback` (C planted back) among them. All six tabs read at phone
width: no sentence names C as a portfolio, and the Portfolios tab lays A and B side by side with D centred
beneath.

## 2026-11-12 — v100: markets rolled to 11-12 Nov; the VIX's 10 Nov close settled at 19.46 and 11 Nov's 17.49 under the long run; Volatility raised 2.0 → 2.5; FedWatch re-quoted at 100%; A, B, C and D unchanged

Cut-off **07:15 UTC on Thu 12 Nov**. Closed by then: New York's 11 Nov session (stocks only - the bond market
shut for Veterans Day), Brent's and WTI's 11 Nov settles, Seoul's and Tokyo's 12 Nov sessions, Manila's 12 Nov
session (closed 07:00 UTC; no report by the cut-off). Every primary host tested (Cboe, treasury.gov, FRED,
treasury.gov.ph, PSA, BSP, uitf.com.ph, atram.com.ph, the managers' sites, bls.gov, investing.com) returned no
connection; everything below was read through search results, Cboe's and ATRAM's pages included.

**Rolled.** S&P 7,619.38 (+1.31%), Nasdaq 25,466.19 (+1.60%), Dow 52,486.49 (+0.49%) on 11 Nov as CoreWeave's
results lifted the AI names (CappNotes; Yahoo Finance; CNBC); AP's 25,375.96 for the Nasdaq is recorded as a
dispute. Brent $92.76 (+$1.27, January) and WTI $86.53 (+$0.49, December) on 11 Nov (Reuters via The Star;
MLQ), after Iran's security chief said its enriched material stays in Iran; JournalArta's $92.81 recorded.
VIX **17.49** on 11 Nov (−10.12%), under the 19.5 long run (CappNotes; Yahoo; AD HOC News; Cboe Insights).
KOSPI 5,375.36 (+2.60%) on 11 Nov and **5,342.73 (−0.61%) on 12 Nov** (Seoul Economic Daily; Yonhap). Nikkei
61,248.59 (+1.31%) on 11 Nov. PSEi 5,693.20 (−0.40%) and the peso 63.25 (34 centavos weaker) on 11 Nov.
PortWatch's Hormuz count to 8 Nov: 3 transits (Straits Daily Brief; hormuz.now), three days before the 1 Nov
reading's limit.

**Settled.** The VIX's 10 Nov close, withheld in v98 on three reports: Cboe's own page at 9:15 pm ET reads
19.46 (−0.46, −2.31%), with CNN, CappNotes and Saxo - the primary and an independent source, as the rule asks.

**Re-quoted.** FedWatch, a hike by 9 Dec: **100% on 10 Nov after the CPI** (from 84% on 9 Nov). Investing.com
("no longer pricing in the possibility of a December hold"), Bloomingbit ("unchanged 0%"), Reuters ("fully
priced") and the Manila Times ("112-percent chance" of a quarter-point) agree no weight is left on a hold. The
quarter/half split is still not carried (a half-point at 11% to 15.3% by read).

**Held.** Treasuries at 10 Nov (no 11 Nov session); the 30-year at 9 Nov. Tokyo's 12 Nov close, reported as
60,816.00 (Investing.com) and 60,758.34 (Business Upturn). Manila's and the peso's 12 Nov closes (no report by the
cut-off). The VIX futures strip (20 Oct settlements) - Saxo's 11 Nov board (November 19.20, December 19.77, in
contango) and Cboe's 10 Nov November settle (19.9067) are one source each and not the same session; flagged, to
its 19 Nov window. The 9 Nov T-bill auction (the next is 16 Nov).

**Scores.** DRIVER_PREV set to v99's published scores first. **Volatility RAISED 2.0 → 2.5**, the rest of
v94's cut restored, on both conditions v98's note set: the VIX closed under its long run (19.46, then 17.49 -
92% of the 5 Nov jump given back) and Seoul stopped selling (+4.39%, +2.60%); the newest board found is in
contango. It moves the headline gauge only: **2.28 → 2.31**. Every other score HELD; Monetary at 2.0 on a hike
now fully priced (the score already assumed it), Geopolitics at 1.5 (Tehran calls the talks reports "pure lies"
and keeps the Strait shut until its conditions are met; the IRGC claims two more tankers hit mines, unconfirmed).
No fund's net CAGR or drawdown moves: the 3- and 5-year paths, the tilts and the band read their own inputs.

**Budget band.** 2.80 → hold at 25% (unchanged). Guards: persistence 1 of 2 (the next month-end review is
30 Nov); geopolitics 1.5, under its 2.0 floor; **the VIX guard clears** (17.49 ≤ 19.5) for the first time
since 4 Nov. Steps: 24% A 7.20 / −23.8, B 7.02 / −23.8, C 7.03 / −23.7, D 7.07 / −24.0; 26% A 7.39 / −25.9,
B 7.18 / −25.8, C 7.21 / −25.7, D 7.24 / −25.8; 27% A 7.48 / −26.8, B 7.28 / −26.9, C 7.30 / −26.9, D 7.33 / −26.9.

**Portfolios (re-run, unchanged).** A 7.31% / −24.9%; B 7.10% / −24.9%; C 7.14% / −24.9%; D 7.16% / −24.9%
(four funds). The held-out what-if re-ran (model/heldout_sens.py) and every weight came back identical.

**Funds.** Not the week's first review (the full check was 10 Nov). ATRAM's and the target managers' notices
were searched again: nothing new - no fee change, merger, closure, manager change, target switch or new fund.

**Calendar.** Nothing passed (the PPI is 13 Nov). Added the FOMC minutes, 18 Nov 2 pm ET (the Fed's own page;
fedratecalc). Nvidia's 17 Nov date re-confirmed; its note now mentions the 11 Nov reports on Jensen Huang.

**Errors found and fixed (recorded before fixing).**
1. The US one-line summary said the Nasdaq and S&P rose "on 11 Nov on a hot October CPI" - a reason typed
   beside the moves, which rolled while it did not. Now behind the same date guard as the long note's
   (runbook 159).
2. The volatility note said the strip's settlements "sit X points under" the latest close, with the gap's sign
   unread: with the VIX at 17.49 under December's 18.70 it would have printed "-1.21 points under". Direction
   now read from the sign.
3. The geopolitics summary said "Brent fell to" the latest settle, which rose on 11 Nov; and the geopolitics note
   put 10 Nov's session low beside the latest settle. Both now read the series by date.
4. The Budget tab's lede gave the budget "for A, B and C"; D is chosen inside the same budget. Now names D.
5. In this review's own edits, caught by the checks before publishing: 11 Nov's Brent move entered both in cents
   and as a percentage (the house rule allows one); a sentence "Brent rose $1.27 to..." that the prose-level
   check read as a $1.27 Brent level; two sources entered twice (Cboe's VIX page, Nvidia's date notice) -
   merged into their existing rows.

**Due before the next review.** The VIX futures strip: November settles 18 Nov and the window ends 19 Nov -
re-quote December and January or flag. WTI's December contract last trades 20 Nov - roll to January. FedWatch's
10 Nov read reaches its five-day limit on 15 Nov. US PPI (13 Nov), Japan's Q3 GDP (16 Nov), retail sales and
Nvidia (17 Nov), FOMC minutes and APEC (18 Nov). The month-end band review on 30 Nov. Treasuries roll on the
12 Nov session.

Checks: engine 262/262 (the per-session "withheld" check drops out with nothing withheld); audit 268/268;
page 16/16 at phone width; mutation test below.

## 2026-11-12 — v99: Portfolio D re-set - Nasdaq Equity Income as the main fund, the number of funds chosen by the rule: four, 7.16% / −24.9%

At the owner's instruction: "Update portfolio D as the atram nasdaq equity income as main fund with best and
recommended number of allocations in a portfolio based on the macroeconomic sentiment, market trend,
volatility, regional rankings deep analysis of 3, 5, 10yrs and with in the drawdown band". **Market data is
unchanged** (to 10 Nov, the v98 review); only D's rule, and everything that reads it, moved.

**The rule.** D was Nasdaq Equity Income and exactly two other funds (v96-v98). It is now every mix with Nasdaq
Equity Income strictly the largest holding (the main fund) of two to five funds, each at least 5%, on the 5%
grid - still with no single-fund cap and no cash floor (the owner's choice of 7 Nov), and within the review's
five-fund limit, which the owner has not waived. B's rule (the highest net CAGR on the 3/5/10-year view, from
the four analyses at 3, 5 and 10 years, inside the band's budget; a shallower drawdown decides exact ties)
picks over the whole set, so **the best number of funds is the number in the best mix**, and the
recommendation is that same number: the house rule since v77 admits no tolerance band, so a fund earns its
place by adding return, however small. 174,390 mixes, 36,898 inside the 25% budget.

**The answer: four funds.** 50% Nasdaq Equity Income, 20% Global Infra Equity, 15% Global Health Care, 15%
Asian Multi-Asset Income: **7.16% / −24.9%** on the 3/5/10-year view (7.34% / −24.7% on the 10-year), 0.03pp
above the old D and 0.02pp above C. Each count's best inside the budget, now on the page:

| Funds | Best mix | Net CAGR | Drawdown |
|---|---|---|---|
| 2 | Nasdaq 65, Asian Multi-Asset 35 | 6.98% | −24.3% |
| 3 | Nasdaq 55, Global Infra 25, Asian Multi-Asset 20 (the v96-v98 D) | 7.13% | −24.9% |
| **4** | **Nasdaq 50, Global Infra 20, Global Health Care 15, Asian Multi-Asset 15** | **7.16%** | **−24.9%** |
| 5 | Nasdaq 40, Global Infra 25, Asian Multi-Asset 20, Global Health Care 10, Global Technology 5 | 7.16% | −25.0% |

Five ties four on return with 0.1pp more drawdown, so four wins the tie. Six (7.14%) and seven (7.12%) were
checked once, outside the limit, and return less: each extra 5% minimum forces money into weaker funds.
Budget steps: 24% 7.07% / −24.0%, 26% 7.24% / −25.8%, 27% 7.33% / −26.9%. A, B and C are unchanged.

**What-ifs re-run (12 Nov) under the new rule:** D's universe what-ifs and budget steps come out of the same
search; the held-out re-run gives US Equity Opportunity at 1.20% 15% of D, Global Bond Income 35% (0.69%
target) or 15% (1.59%), Asian Multi-Asset Income at 1.20% 30%, Global Infra at 1.00% 20% (7.12%) and at 1.10%
10% (7.11%). A, B and C's what-if weights are unchanged.

**Built:** the engine's D generator, its per-count picks (`portfolio_d.by_count`, `n_funds`, `min_funds`,
`max_funds`, `rule_date`; `partners` retired), and four checks - the shape (Nasdaq strictly largest, two to
five funds), the set counted a second way (brute force over every split), the rule's pick, and the best count
(each count's best re-run, D the best of them). The held-out run date may now follow the review up to an
owner's rule change. The audit re-derives D from its own generator (Nasdaq's weight the outer loop) and each
count's best. The page's D section has a table of the best mix at each count and a note on why the chosen
count wins; every sentence about D reads the count (the versus lede, the Report card, the B-against-D note).
Mutants: `m_dfour` became `m_dextra` (one fund more than the pick); `m_dlead` (Nasdaq no longer the largest)
and `m_dcount` (a count's best off its re-run) added.

**Errors found and fixed:**
1. The first page build passed a class name where the table helper takes an attributes object; caught on
   reading the code before the first render, not in production.
2. The count note opened a sentence in lower case ("three funds return...").
3. The count table, built as four columns, ran off a phone's width: the mix column scrolled out of view and
   rows two and three looked empty. Each count is now two lines - the figures, then the mix wrapping
   beneath - found on the 390px read-through before publication.

**Verified:** engine 263/263, audit 267/267 (against v98; its cross-check of the last review's scores is skipped,
as the driver notes are unchanged), page 16/16 (the live copy too), mutants 59/59.

## 2026-11-10 — v98: the week's first review - markets to 10 Nov, a hot October CPI, the VIX's 6 Nov dispute settled on Cboe's own page; Volatility raised to 2.0; Global Allocation's trust fee corrected; A, B, C and D unchanged

At the owner's instruction, the review command. **Cut-off 23:50 UTC on Tue 10 Nov.** The review was paused
twice, and each time the cut-off moved forward rather than publish a page a session behind: 04:29 UTC (New
York's 9 Nov close), 12:45 UTC (Asia's 10 Nov closes; committed as a checkpoint, never published), then
New York's 10 Nov close. Sessions closed by the cut-off: 10 Nov in Manila, Tokyo, Seoul and New York, with
oil's settles, the VIX and Treasuries. 11 Nov (Asia) had not closed; US bonds are shut on the 11th.
**Published at about 20:30 UTC on Wed 11 Nov**, after a third pause (a worker restart). By then Manila, Tokyo
and Seoul had closed their 11 Nov sessions; they are NOT in this build, and New York's 11 Nov session was
still open. This time the cut-off was not moved: each move restarts research, scoring and the full check
cycle, and the build at 23:50 UTC on 10 Nov had passed every check. The next review rolls 11 Nov onward.

**The environment:** all 18 primary hosts refused again - cboe.com, cdn.cboe.com, home.treasury.gov,
fred.stlouisfed.org, treasury.gov.ph, psa.gov.ph, bsp.gov.ph, uitf.com.ph, atram.com.ph, am.jpmorgan.com,
fidelityinternational.com, assetmanagement.hsbc.co.uk, blackrock.com, lu.allianzgi.com, dng-api.invesco.com,
schroders.com, justetf.com, bworldonline.com (and investing.com, storage.investa.ph). The ClaudeAtram
environment allows them; this session still cannot be moved to it. Everything was read through search
results, which this time included snapshots of Cboe's VIX page, FRED's series pages, the BLS release,
uitf.com.ph's daily table and ATRAM's own fund pages. Left unverified: Cboe's 10 Nov VIX close and its
futures settlements, the Treasury's own curve (10 Nov; the 2-year's 6 Nov close), the BTr's auction tables,
each target's KIID and share class.

**Rolled (two independent sources each, each adding up from the prior close):**
- New York: 9 Nov S&P 7,549.94 (+2.35%, its best day since April), Nasdaq 25,253.14, Dow 52,389.75; 10 Nov
  S&P 7,520.93 (-29.01, -0.38%), Nasdaq 25,065.88 (-0.74%), Dow 52,231.89 (-0.30%) on the hot CPI.
- Oil: January Brent $92.57 on 9 Nov (-5.85%) and $91.49 on 10 Nov (-1.17%, after a low of $89.16);
  December WTI $86.85 and $86.04. One contract each; no roll.
- VIX: 19.92 on 9 Nov (-22.31%). **The 6 Nov dispute is settled at 25.64**: Cboe's own page gives it as the
  previous close, with CappNotes, Yahoo Finance and Saxo.
- Treasuries: 10-year 4.88% on 9 Nov and 4.99% on 10 Nov (+11bp); 2-year 4.56% and 4.74% (+18bp); 30-year
  5.26% on 9 Nov. The 30-year's 5 Nov dispute is settled at 5.25 (FRED's DGS30 with CappNotes).
- FedWatch: re-quoted at 84% on 9 Nov (FXStreet; Forexuro's 84.2%; Reuters' "84% on Monday").
- Asia, 10 Nov: Nikkei 60,459.58 (+2.87%; +2.33% on the 9th), KOSPI 5,239.13 (+4.39%; -0.81% on the 9th),
  PSEi 5,716.15 (+0.67%; -1.46% on the 9th), the peso 62.91 (63.31 on the 9th).
- PH T-bills: the 9 Nov auction, 6.493% / 6.719% / 6.855%, chained off the 3 Nov one.
- Hormuz transits: PortWatch's 1 Nov count (1 against 85), two days after the old reading's bound.
- Brent's year-ago base: re-anchored to 10 Nov 2025 ($64.06, two sources), ending the flag carried since v93.

**Held, and why:** the VIX's 10 Nov close - CNN and CappNotes have 19.46, AD HOC News 20.17, Cboe's own
page (5:15 pm ET) 20.57; two sources agree, but the primary's page does not, and the figures straddle the
19.5 long run the budget's VIX guard reads, so 9 Nov's stands; the 30-year's 10 Nov close (5.352%, one
feed); the 2-year's 6 Nov close (still needs the Treasury's own table); FedWatch after the CPI (fully
priced for a quarter-point, a half-point at 11% to 15.3% by read); the VIX futures curve (Saxo's 6 Nov
board is one source; the 20 Oct strip is no longer overtaken - 15.1% from its spot against a 20% flag -
and its window ends 19 Nov).

**Releases and events added:** **US October CPI (10 Nov): +0.4% on the month against 0.3% expected, core
+0.3% against 0.2%; the BLS published no 12-month rate** (no October 2025 prices were collected in last
year's shutdown), so September's 3.7% and 2.6% stay the last annual figures. Governor Waller's London
speech the same morning set core at 0.3% as his test for considering a half-point in December; it was met.
Philippine third-quarter GDP, 2.1% against 2.7% polled (9 Nov); China's October CPI 0.7% and PPI 5.7%
(9 Nov) and trade, exports +35.2%, imports +41.6% (10 Nov); the BoJ's Summary of Opinions (10 Nov); the
Gulf - two tankers hit and a bulker disabled on 7 Nov, the East-West pipeline attacked on 9 Nov, Trump's
meeting with Qatar's prime minister and the reported $8bn framework, which Tehran denies, its top security
official saying on 10 Nov that no talks are under way. Calendar: Philippine GDP, China's CPI and the US CPI
retired; US producer prices (13 Nov), US retail sales (17 Nov) and the APEC leaders' meeting (18-19 Nov)
added, two sources each.

**Scored:** **Volatility & risk appetite RAISED 1.5 -> 2.0**, half of v94's cut restored: on 9 Nov the VIX
gave back 71% of its 5 Nov jump and closed under 20, 0.42 above its long run, on the S&P's best day since
April; not 2.5 while its last confirmed close is above the long run and the last futures board found was
inverted. Effect: the headline gauge 2.26 -> 2.28 and nothing else - volatility is not in the 3- or 5-year
readings, the tilts or the band, so no fund's net CAGR or drawdown and no portfolio moves. **Monetary and
Inflation HELD at 2.0** through the hot CPI: a December hike is the path the monetary score assumed and is
now fully priced, a half-point a minority price; core a tenth above forecast is more than energy passing
through, but 2.0 already scores an inflation problem and oil's fall has not reached a price index. Every
other driver and all four regions held (the Philippines on the GDP miss: the money-market sleeve is paid
the bill rate, which rose again). The trend window is unchanged (no quarter closed). Band: 2.80, hold at
25%; guards - persistence 1 of 2 (next month-end 30 Nov), geopolitics 1.5 against 2.0, the VIX 19.92
against 19.5 - all still fail.

**Funds, the week's full check:**
- **Global Allocation's trust fee corrected 1.20% -> 1.50%** (ATRAM's own fund page, DragonFi and
  uitf.com.ph's A PHP class): its net CAGR falls 0.30pp to 5.99%. None of A, B, C or D holds it.
- **Asia Equity Opportunity's trust fee recorded as disputed**: ATRAM's page shows 1.50% (one source)
  against the 1.18% carried; kept at 1.18%, and the what-if at 1.50% (-0.32pp) gives it none of A, B, C or D.
- Global Health Care's 1.05% target charge matched to Fidelity's Y-Acc-USD class (Citywire): partly confirmed.
- The first 1-year test run: Global Technology's feeder returned 19.89% in pesos against 21.07% for its
  target carried into pesos, a 1.18-point gap, about its trust fee. For the other feeders the test is
  recorded as not run, each with what is missing (no dated target figure near 5 Nov).
- No fee change, merger, closure, manager change or target switch found in the managers' notices. Held-out
  funds: Global Equity High Income and Global Gold Equity gained launch dates, benchmarks and (the first) a
  trust fee from ATRAM's pages, but neither page names the target fund; all eleven stay out. The held-out
  what-if reproduces every weight; its Global Allocation case, now the fee carried, was replaced by Asia
  Equity's.

**Portfolios:** A (5/35/10/30/20 in Money Market, Nasdaq Equity Income, Global Technology, Global Infra,
Asian Multi-Asset) 7.31% / -24.9% on the 10-year view; B 7.10% / -24.9%; C 7.14% / -24.9%; D 7.13% / -24.9%
- all unchanged. The stress rows' oil levels ($130 closure, $65 disinflation) still bracket a $91.49 Brent.

**Errors found and fixed:**
1. The 26 Oct 91-day T-bill rate carried since v84, 6.624% (+63.2bp), is contradicted by both papers' 3 Nov
   reports, which chain from 6.264%. The page no longer quotes that auction; the dispute stays on record.
2. Global Allocation's trust fee was 0.30pp too low (above): three earlier full checks did not read ATRAM's
   own page.
3. The check on the 10-year closes listed in the monetary note read only "on the 28th"-style dates; once the
   note named its days by month it had nothing to test. It now parses the dated run and requires every close
   in it to be in the series.
4. The check that a "none holds it" claim is true read only fee notes and only A, B and C; it now reads the
   target checks too, and D.
5. The audit never re-derived the curve's "overtaken" flag; it does now, with the 1-year gap, the VIX retrace
   and the "none holds it" claim (four new checks, four new mutants).
6. Two source URLs were listed twice (caught by the audit before publication).
7. A sentence quoted the dollar's 6.79% gain as "the peso's fall"; reworded.
8. The planted-error test crashed: the mutant that moves a day-keyed copy of a series' latest move found
   none to move, because every such copy was a session behind after the roll. It now plants a disagreeing
   copy when none exists, so the check it tests is always exercised.
9. The geopolitics note printed "1 transits"; the count now takes its own plural.
10. A held-out fund's line still said "none of A, B or C"; it names D too.
11. The feasible-mix counts in the README and the register moved (D's 1,951 to 1,941, C's 3,551 to 3,544)
    when Global Allocation's corrected fee deepened its drawdown by 0.2pp; both documents were updated.
12. The planted-error test missed one mutant: the number it plants in a note, 13.37, had become a real
    input (a target fund's 1-year return), and the audit cannot flag a number an input carries. The mutant
    now chooses a number that appears nowhere in the payload.
13. The engine's check on Brent levels in prose knew only the latest settle and the one before it, so a
    dated earlier settle ("$98.32 on 6 Nov") failed once the series had moved two sessions on. It now
    accepts any settle in the series to the cent.
14. The audit's day-keyed check flagged "the S&P fell 0.38% ... and the Dow fell 0.30%" because the Dow's
    3 Nov move was also 0.38%. It now attributes a figure to the series named nearest before it.
15. A summary called 10 Nov's fall "the S&P's best day since April" for one build (the phrase belonged to
    9 Nov); caught on the read-through and reworded.

**Cleanup:** retired vix_withheld_lo_lr_gap, vix_futs_unconfirmed_3nov / _5nov / _date, ph_tbill_next_date,
ph_gdp_h1, gldv_feeder_1y / _date and brent_yr_ago_disputed (nothing read them); the Brent weekly, the
real-yield line and the overtaken wording read their inputs.

**Verified:** engine 262/262, audit 267/267 (against v97, the last published release; the checkpoint
commit was never published), page 16/16, mutants 57/57.

## 2026-11-07 — v97: Saturday review - Treasuries rolled to 5-6 Nov; the VIX's 6 Nov close reported six ways and still held; D in every versus view; A, B, C and D unchanged

At the owner's instruction, the review command, and "All portfolio vs". **Cut-off 07:51 UTC on Sat 7 Nov.**
No market has traded since Friday 6 Nov's closes (New York, oil and the VIX; Manila, Tokyo and Seoul), so every
market is where v95 left it except the figures held then.

**The environment:** the 18 primary hosts refused again - cboe.com, cdn.cboe.com, home.treasury.gov,
fred.stlouisfed.org, treasury.gov.ph, psa.gov.ph, bsp.gov.ph, uitf.com.ph, atram.com.ph, am.jpmorgan.com,
fidelityinternational.com, assetmanagement.hsbc.co.uk, blackrock.com, lu.allianzgi.com, dng-api.invesco.com,
schroders.com, justetf.com, bworldonline.com; the ClaudeAtram environment that allows them cannot be used from
this session. Left unverified: Cboe's 6 Nov VIX close and futures settlements, the Treasury's own par curve, the
BTr's auctions, PSA's and BSP's pages, each target's KIID and class, the feeders' 1-year returns.

**Updated (two sources each, each adding up from the prior close):**
- **The 10-year: 4.84% on 5 Nov** (-6bp; CappNotes; Benzinga, "fell to 4.84% from 4.90%"; the par close Forbes'
  +2bp implies; FRED's T10Y2Y 0.38) and **4.86% on 6 Nov** (+2bp; dshort's par-curve snapshot via ETF Trends;
  Forbes' Treasury-rates page; CappNotes). **The 2-year 4.46% on 5 Nov** (-12bp; CappNotes; Benzinga). **The
  30-year 5.26% on 6 Nov** (+1bp; CappNotes; Forbes).

**Held, and why:**
- **The VIX at 5 Nov's 28.18.** Its 6 Nov close is now reported six ways: 23.67 (Benzinga), 23.72 (AD HOC
  News), 23.86 (Yahoo in the session), 24.77 (Cboe's page snapshot), **25.64 (CappNotes and Yahoo Finance's
  close, -9.01%, which chains)** and 25.81 (Investing.com). Two non-primary sources now agree, but a recorded
  dispute is settled only with the primary and one independent source, and Cboe is unreachable. Every report is
  above the long-run 19.5, so the VIX guard is red on any of them. Fix: cdn.cboe.com (allowed in ClaudeAtram).
- **The 2-year's 6 Nov close** (4.51 / 4.524 / 4.53) and **the 30-year's 5 Nov** (5.25 / 5.31): disputes recorded.
- **FedWatch at 4 Nov's 79.2% - its five-day bound is 9 Nov, within two days.** The post-payroll reads still
  run 73-79% with no two alike. Fix: CME's FedWatch page itself (add cmegroup.com to ClaudeAtram) or two reads
  stamped the same hour.
- **PH T-bills at 26 Oct - the 14-day bound is 9 Nov, within two days**; Monday's auction is the next roll. Fix:
  the BTr's own results (treasury.gov.ph, allowed in ClaudeAtram).
- **PortWatch at 25 Oct - the bound is 8 Nov, tomorrow.** If it publishes nothing newer before the next review,
  the vessel count is flagged stale on the page; fix: PortWatch itself, or two of Windward, hormuz.now and the
  Straits Daily Brief counting the same day. The volume read (Kpler) is unaffected.
- **The VIX futures strip (20 Oct), overtaken**: no 6 Nov settlement found; window ends 19 Nov.
  **Brent's year-ago base, flagged** (31 Oct 2025).
- **The Gulf:** the IRGC's 6 Nov claims - a US drone downed over Qeshm, more tankers hit - are in one source
  (Al Jazeera's live blog) and not carried; no 7 Nov development found. **Releases:** none since v95; China's
  October trade data is due on 10 Nov in one source (Trading Economics) and stays off the calendar.

**Scored - every score held:** the Treasury rolls sit inside the monetary view (a December hike still the
likely path), and the VIX is held. Gauge 2.26; band 2.80, hold at 25%; guards unchanged. No fund's net CAGR or
drawdown moved, and **A, B, C and D are unchanged** (7.31% / 7.10% / 7.14% / 7.13%, -24.9% each).

**Target funds:** not the first review of the week (the full check was 4 Nov; Global Consumer Trends' on 7 Nov),
so notices only: nothing new from ATRAM or the managers. **The held-out what-if, re-run: every weight
reproduces, D's included.**

**All versus (owner: "All portfolio vs"):** D joins A, B and C in every head-to-head: the donut grid (2x2), who
holds what, the headline forecast, the three lenses, who wins where and all six pairs, the frontier chart (D
marked, 0.03pp above the line - it keeps neither the cap nor the cash floor), the stress test, the peso table (a
row per portfolio now, so four fit a phone), a D-against-B sentence, and a D column in the Budget tab's steps.
D's own section keeps its rule, its caveats and why its two partners.

**Errors found and fixed:**
- **DRIVER_PREV still named v94** through v95 and v96: the label of the scores the verb check compares with.
  Now v96 (the scores were the same, so no verdict changed).
- **The volatility note typed its six 6 Nov figures** into the sentence; they now read a named input
  (`vix_6nov_reports`), from which the dispute list is derived.
- A first draft quoted 5 Nov's 28.18 beside "6 Nov"; the engine's date check failed it before publishing.
- The page check of the weights table compared three portfolios; with D a column it compares four.
- The four-column peso table overflowed a phone's width; transposed.

**Checks:** engine 262/262; audit 263/263 (the last-review scores against the committed release run again, as
the notes changed); page 16/16; mutants 53/53.

## 2026-11-07 — v96: Portfolio D - Nasdaq Equity Income plus two other funds on the 3/5/10-year view inside the band (55 / 25 / 20, 7.13% / −24.9%); A, B and C unchanged

At the owner's instruction: "Make portfolio D with atram nasdaq equity income plus 2 other fund with 3, 5, 10yrs
horizon and with in the drawdown band", then "... based on macroeconomic sentiment, market trend, volatility,
regional rankings deep analysis of 3, 5, 10yrs and with in the drawdown band". No market input changed; the
data stay at v95's 6 Nov.

**The rule, and the owner's choice of limits:** D is Nasdaq Equity Income and exactly two other funds of the
eleven, each at least 5%, in 5% steps, chosen by B's rule on B's inputs - the highest net CAGR after all fees on
the 3/5/10-year view (the macro drivers, the market trend, the volatility curve and the regional ranking, each at
3, 5 and 10 years) whose drawdown is inside the band's budget, as computed and as shown. The review's limits (35%
in any one fund, 50% for C's Nasdaq, at least 5% peso cash) would have made one of D's two partners the money
market, so the owner was asked first and chose **no single-fund cap and no cash floor**; A, B and C keep every
limit. (The options offered: Nasdaq up to 50% with no cash floor, 7.11%; C's limits with cash, 6.95%; A and B's
35% cap, 6.48%.)

**D:** 55% Nasdaq Equity Income, 25% Global Infra Equity, 20% Asian Multi-Asset Income - **7.13% / −24.9%** on
the 3/5/10-year view, 7.34% / −24.8% on the 10-year, 0.01pp below C. 7,695 mixes; 1,951 inside the budget; one at
the best CAGR. Its partners are the two that cushion the Nasdaq fund's falls at the least cost: correlations of
0.56 and 0.49 with it. At the band's steps: 24% 7.05% / −24.0%, 26% 7.22% / −25.9%, 27% 7.32% / −27.0% (Global
Health Care replaces Asian Multi-Asset Income at 27%). Stress: Hormuz 3.56% / −45.4%, AI capex 4.58% / −40.2%.
It holds no peso cash; all three funds are unhedged.

**Re-runs:** D is re-chosen on every universe what-if (it keeps its weights without the trend, with the drags
at neutral and with a flat curve; it changes only without Asia Equity's re-rating credit) and in the held-out and
disputed-fee re-runs: Global Bond Income at its institutional charge would take 55% of it; at Global Infra's 1.00%
or 1.10% charge D swaps Global Infra for Global Health Care (7.10%); at Asian Multi-Asset Income's 1.20% trust fee
it keeps its weights at 7.19%.

**The page:** a Portfolio D section on the Portfolios tab (donut, figures, stress, steps, why these two); D's line
under the Budget tab's steps; a D card and D in every what-if on the Report; "Weight in A / B / C / D" on each fund.

**Checks:** engine 259 -> 262 (D's grid and fund count, its set of 7,695 each once, the rule on it inside the
budget, its CAGR from its funds; the checks that held the retired v74 D's key absent are replaced, not deleted);
audit 252 -> 262 (D re-derived on three views, its budget, its grind row, its coefficient, and its pick re-run
from the audit's own generator); page 15 -> 16 (D's donut and lede); mutants 51 -> 53 (m_dshift, m_dfour).
Runbook 151.

## 2026-11-07 — v95: New York steadies on 6 Nov and Brent ends 13.3% lower on the week; the VIX's 6 Nov close disputed and held; Invesco's mandate change for Global Consumer Trends found; every score held; A, B and C unchanged

At the owner's instruction, the revised review command. **Cut-off 23:32 UTC on Fri 6 Nov**; the work finished on
the 7th, so REVIEW_DATE is 7 Nov. Closed by the cut-off: New York, oil and the VIX on 6 Nov; Manila, Tokyo and
Seoul on 6 Nov.

**The environment:** all 18 primary hosts tested at the start were refused - cboe.com, cdn.cboe.com,
home.treasury.gov, fred.stlouisfed.org, treasury.gov.ph, psa.gov.ph, bsp.gov.ph, uitf.com.ph, atram.com.ph,
am.jpmorgan.com, fidelityinternational.com, assetmanagement.hsbc.co.uk, blackrock.com, lu.allianzgi.com,
dng-api.invesco.com, schroders.com, justetf.com, bworldonline.com. The **ClaudeAtram** environment allows them;
this session cannot be moved onto it while it runs, so everything rests on search results. Left unverified:
Cboe's VIX close and futures settlements, the Treasury's 5-6 Nov par curve, the BTr's auction results, PSA's and
BSP's own pages, each target's KIID and class, the feeders' 1-year returns.

**Updated (two sources each, each adding up from the prior close):**
- **New York, 6 Nov:** S&P 7376.86 (+23.13, +0.31%), Nasdaq 24579.42 (+264.42, +1.09%), Dow 51285.73 (-237.33,
  -0.46%) (CNBC; the Motley Fool; UPI; AP), the chipmakers bouncing as October's payrolls beat. The 5 Nov
  sell-off is kept under its own keys (spx_5nov, dow_5nov, nasdaq_5nov).
- **Brent $98.32** (+$0.03) and **WTI $90.83** (+$0.31, +0.34%) on 6 Nov (CNBC; Bloomberg via Rigzone;
  EnergyNow). No roll: January Brent to 30 Nov, December WTI to 20 Nov. Brent is 13.3% below January's own
  30 Oct settle (see the errors).
- **The PSEi 5761.95** (-16.19, -0.28%; the Tribune; the Manila Times; PNA) and **the peso 63.055** (8.5 centavos
  weaker; the Manila Times; the Tribune) on 6 Nov; a Tribune sidebar's 62.75 matches neither (`usdphp_disputed_6nov`).
- **Releases:** euro-area September retail volumes **-0.7%** on the month against -0.1% expected (Eurostat;
  Sharecast; Quartz), out at 10:00 UTC on 6 Nov, which v94 missed. No US, PH, Japanese, Korean or Chinese release
  or central-bank decision fell between v94's run and the cut-off; China's October trade data was not out.
- **The Gulf, 6 Nov:** Trump said the talks with Iran go on (TASS; the Times of Israel) while Washington weighs
  renewed strikes, Central Command preparing options (Fox News; Kurdistan24). Qatar's 48-hour, two-stage plan
  (Axios, via House of Saud) and the IRGC's claim of fires on two tankers and a tug (Straits Daily Brief) are one
  report each. No UKMTO incident after the Khasab explosion v94 carried. PortWatch has published nothing after
  25 Oct; Straits Daily Brief's 136 vessels holding position on 6 Nov is one source.

**Held, and why:**
- **The VIX at 5 Nov's 28.18; 6 Nov WITHHELD.** Benzinga has 23.67, AD HOC News 23.72 (-15.83%), Yahoo's quote
  page 23.86: three numbers, none in two sources (`vix_withheld`, `vix_disputed_6nov`). Every one is above the
  long-run 19.5, the lowest by 4.17, so the VIX guard is red on any of them. The page says so.
- **The VIX futures strip (20 Oct), OVERTAKEN by 62.8%**: Saxo's 5 Nov board (November 23.75, December 21.65)
  and a newsletter's 25.55 front month disagree, and nothing is published for 6 Nov. Its window ends 19 Nov.
  Fix: Cboe's settlement file (cdn.cboe.com, allowed in ClaudeAtram).
- **Treasuries at the 4 Nov par close**: the 5 Nov close is in one source (10-year 4.84%, 2-year 4.46%; FRED's
  T10Y2Y of 0.38 agrees but is a spread); 6 Nov has session readings only (4.83-4.88%). Bound **9 Nov**.
- **FedWatch at 4 Nov's 79.2%**: after the payrolls, 75.1% (Daily Economics), 76.8% (Fox Business), 77.7%
  (BlockBeats), 79.1% (Real Estate News) and "near 70%" (The Private Banker) - no two alike. Bound **9 Nov**.
- **PH T-bills at 26 Oct**: the 3 Nov results still do not chain. Bound **9 Nov**. Fix: the BTr's own results.
- **PortWatch at 25 Oct: bound 8 Nov - within two days of its limit.** If PortWatch publishes nothing newer, the
  next review flags the vessel count stale. The volume read (Kpler, week to 18 Oct) is unaffected.
- **Brent's year-ago base, FLAGGED** (31 Oct 2025, six days off): FRED and Investing.com would settle it.

**Scored - every score held; gauge 2.26:**
- **Volatility 1.5**: one partial rebound in New York does not restore the risk appetite the cut was about, and
  every report of the 6 Nov VIX is above the long run. **Growth 4.25**: the payrolls are counted; Europe's
  shoppers joined the slowdown. **Monetary 2.0**: odds that swing between 70% and 79% after one report, before
  October's CPI, are not a turn in policy. **Geopolitics 1.5**: talks that go on while strikes are prepared are
  not an opening of the Strait. Inflation 2.0, earnings 7.0 and valuation 8.0 had no new evidence.
- **No fund's net CAGR or drawdown moved** (Nasdaq Equity Income 7.56% / -32.1%). **A, B and C are unchanged**:
  A 7.31%, B 7.10%, C 7.14%, -24.9% each. **Drawdown band 2.80, hold at 25%**; guards: one month-end review of
  two (the next is due 30 Nov), geopolitics 1.5 fails, the VIX fails.
- The trend window stays at 30 Sep until the quarter closes; the correlation and driver-to-fund checks pass.

**Target funds - notices searched (ATRAM, JPMorgan, Fidelity, HSBC, Allianz, Invesco, BlackRock, Schroders):**
- **Global Consumer Trends - MANDATE CHANGE, missed on 4 Nov.** Invesco's 28 Aug notice (Manulife IM's copy) and
  the fund's key facts (Hang Seng's copy): from 28 Sep the target may hold up to 10% in China A-shares through
  Stock Connect; management, risk profile and fees unchanged. **Its net CAGR does not move**, its global-equity
  base still matches its asset class and region, and none of A, B or C holds it. Its full check was redone: the
  1.50% trust fee from 14 Sep stands, the class held is unpublished, the 31 Aug top 10 is now in two sources but
  past the 60-day limit, and **the 1-year test was not run**: the feeder's return is in one source (uitf.com.ph,
  -20.88% to 3 Nov, which does not square with its -4.09% of 7 Oct without a 16% fall in a month) and the
  target's in none.
- **Cleared:** a UK fund named Allianz Thematica was converted into Allianz Best Styles Global AC Equity on
  6 Mar 2026 - not the Luxembourg fund the feeder holds, which Allianz still prices (30 Oct). BlackRock's 17 Sep
  prospectus liquidates two other Global Funds sub-funds; Global Allocation continues.
- Nothing else: no fee change, merger, closure, manager change, target switch or new fund; no 2026 notice for
  JPMorgan's Nasdaq Equity Premium Income UCITS ETF. **The held-out what-if, re-run: every weight reproduces.**

**The calendar:** nothing retired (nothing scheduled fell between the two 6 Nov reviews). **Added**, each date in
two sources: China's October CPI, 9 Nov (Lundgreen's Investor Insights; Trading Economics); Nvidia's
third-quarter results, 17 Nov after the close (Investing.com; MarketBeat); the Bank of Korea, 26 Nov
(Investing.com; Robinhood). US October PPI, 13 Nov, is in one source and stays off.

**Errors found and fixed:**
- **The verbs were last review's.** The growth note opened "RAISED to 4.25" and the volatility note "CUT to
  1.5" - v94's moves - in a review that held both, and nothing tied a verb to a move. New check, engine and audit:
  each note's and summary's first word must be the move its score made since the last review (`DRIVER_PREV`,
  published as `prev_score_10`); the audit also checks those scores against the committed release.
- **A dropped f prefix.** Splitting a monetary-note sentence across two literals printed
  "{_dday('ust_10y_peak_date')}" on the page; no check looked for one. New check: the engine scans every
  published text and the audit every payload string (2,580) for an unformatted placeholder.
- **The real-yield card read September's CPI.** The Report's cash card set the T-bills against 7.2% for two days
  after October's 7.8% was out - the second time (August's 6.1% in October) - because the payload named one
  month's key. It now reads the newest PH CPI on record (`ph_cpi_latest`), which the audit re-derives. Its range
  also skipped the 182-day bill, the lowest: now 6.43-6.62%, real -1.37 to -1.18pp (was "6.62% to 6.58%",
  -0.58 to -0.62pp).
- **The VIX tripwire's witness went blind on the roll.** It confirmed a shock day's S&P move only while that day
  was the latest; with New York at 6 Nov it compared nothing. It now reads the day-keyed spx_5nov_chg_pct.
- **The day-copy mutant went blind too.** It planted its error in nasdaq_5nov, no longer the latest day, so the
  check it tests could not see it; it now picks a day-keyed copy on its series' latest day.
- **Brent's week across a roll.** The settle seven days before 6 Nov was December's last, so no weekly change
  was quoted, though January's own 30 Oct settle is on record as the roll prior. Now quoted - 13.3% below the
  same contract - with the contract named, since the continuous front month fell 16.4%. The audit re-derives it
  from the roll record.
- **Euro-area retail sales**, out before v94's run, were missed. Added.
- **"No events found" for Global Consumer Trends** (v93, v94) was wrong. Corrected in the record and the register.
- A computed gap ("4.17") in the volatility note had no input: now `vix_withheld_lo_lr_gap`. An input added
  this review that nothing read (`ea_retail_sep_yoy`) was retired before publishing.
- Wording: the US note's "On 6 Nov ...; on 6 Nov" (6 Nov's reason now prints only while it is the latest session),
  the peso's "and eased ..., and rebounded".

**Checks:** engine 256 -> 259 (the withheld session, the verb, the placeholder); audit 247 -> 252 (the verb, the
last-review scores against the release, Brent's week, the placeholder, the real-yield card); mutants 48 -> 51
(m_verb, m_brace, m_rycpi; m_daydup by state). Runbook 146-150.

## 2026-11-06 — v94: the AI sell-off returns - Nasdaq into correction, the VIX +70%, Seoul and Tokyo down 11% and 8%; volatility cut 2.5 -> 1.5, growth raised 4.0 -> 4.25 on 165k payrolls; A, B and C unchanged

At the owner's instruction, the review command with target funds. Run 13:15-14:45 UTC on 6 Nov: Asia's 6 Nov
sessions closed; New York's 6 Nov session not open; the US October payrolls out at 8:30 ET.

**The environment:** every direct fetch is still refused by the review's network policy (cboe.com,
bworldonline.com, reuters.com, home.treasury.gov, cmegroup.com tested at the start). A personal environment,
**ClaudeAtram**, was created with the primary sources this review needs allowed (FRED, the Treasury, Cboe, the
Bureau of the Treasury PH, PSA, BSP, uitf.com.ph, atram.com.ph, Investa, BusinessWorld, the managers' sites,
justETF, Investing.com). This session could not move onto it, so everything here still rests on search
results; a session started on it can read the primaries. Left unverified: each target's KIID and class held,
the feeders' 1-year returns, Cboe's futures settlements, the Treasury's 5 Nov curve, the BTr's auction results.

**Updated (two sources each, each adding up from the prior close):**
- **New York, 5 Nov, the AI sell-off:** S&P 7353.73 (-334.89, -4.36%), Nasdaq 24315.00 (-5.52%, in correction),
  Dow 51523.06 (-1833.06, -3.44%) (CNBC; Fox Business; CappNotes; StockTitan), on Qualcomm's guidance and fears
  that a Democratic Congress would slow the data-centre build-out. One table's Nasdaq -1421.52 lands on 24314.99;
  the move carried is the closes' own -1421.51 (`nasdaq_disputed_5nov_pts`).
- **Brent $98.29** (+$3.67, +3.88%; Reuters via Investing.com and Yahoo; BigGo) and **WTI $90.52** (+$2.40,
  +2.72%; Reuters; investingLive) on 5 Nov, on new tanker attacks. No roll (January Brent to 30 Nov, December
  WTI to 20 Nov).
- **The VIX 28.18** on 5 Nov (+11.57, +69.66%; Yahoo Finance; AD HOC News; CappNotes; Saxo); AD HOC's "22.93"
  is an intraday print. The session high is carried at the close, the highest level two sources confirm
  (Reuters' 28.36 is one source).
- **Seoul 5059.69** on 6 Nov (-6.02%, a circuit breaker at the open; Seoul Economic Daily; the Korea Herald)
  after 5383.80 on 5 Nov (-5.28%; Yonhap via FourWeekMBA; Trading Economics); Seoul suspended its margin-collateral
  rule for three months. **Tokyo 57434.77** on 6 Nov (-5.96%; Nikkei Indexes; AP) after 61077.90 on 5 Nov
  (-1.79%); Investing.com's automated -1.66% and -6.04% do not reproduce.
- **The PSEi 5778.14** (+1.46%) and **the peso 62.97** (56.5 centavos stronger) on 5 Nov (BusinessWorld; the
  Manila Times; Philstar).
- **Treasuries, 4 Nov par:** 10-year 4.90%, 2-year 4.58%, 30-year 5.28% (Spot the Money; StockMarketWatch; FRED).
- **Releases:** PH October CPI **7.8%** (core 5.4%, inside BSP's 7.1-8.1%; PSA; Philstar; PTV); **US October
  payrolls +165k** against 59k expected, unemployment 4.1% (CNBC; Fox Business; Benzinga); initial claims 189k
  (Labor Department; ActionForex); euro-area services PMI final 51.4 (FX.co; Trading and Investment News);
  PSA's Q2 GDP revised to 2.4% (BusinessWorld; BusinessMirror); **FactSet's 30 Oct count** - Q3 growth 30.2%,
  82% beating, the smallest surprise since late 2022 - now in a second source (GainingGreen), after v87 held it.
- **The Gulf:** tankers struck off northern Qatar and inside the Gulf on 5 Nov, a waterline explosion east of
  Khasab on 6 Nov (UKMTO via Breitbart and Arab News; Splash247; Al Jazeera); Iran exempts ships from India,
  China, Iraq and Qatar (Al Jazeera; Splash247); the draft deal unsigned.

**Scored:**
- **Volatility CUT 2.5 -> 1.5**, a full point: the VIX 8.68 above its long run, the risk appetite the 4 Nov raise
  rested on broken across three markets in two sessions. Not to 1.0: markets sold off and closed.
- **Growth RAISED 4.0 -> 4.25**, undoing the 3 Oct cut, whose reason was September's 29k payrolls: October's
  165k, unemployment down to 4.1%. Not more: the consumer, Europe, China and the Philippines are slowing.
- Every other score held - earnings (growth rose to 30.2%; the sell-off is about the spending, a three-year
  question), valuation (cheaper on prices, not earnings), geopolitics (attacks quicker, but no full closure).
- **Effect:** both move the headline gauge only, **2.29 -> 2.26**. The 3/5/10-year paths, the tilts and the band
  read their own inputs, so no fund's net CAGR or drawdown moves, and **A, B and C are unchanged** (7.31% /
  7.10% / 7.14%, -24.9% each). **Drawdown band 2.80, hold at 25%**; guards: one month-end review of two,
  geopolitics 1.5 fails, **the VIX guard red again** (28.18).

**Held, and why:**
- **The VIX futures strip (20 Oct), OVERTAKEN by 62.8%** and flagged on the page: Saxo's 5 Nov board (November
  23.75, December 21.65, in backwardation) and Cboe's 4 Nov December settle (17.98) are one source each. Its
  window ends 19 Nov. Fix: Cboe's settlement file (cdn.cboe.com, allowed in ClaudeAtram).
- **PH T-bills at 26 Oct, the 14-day bound reached on 9 Nov**: the 3 Nov 91-day does not chain (its prior is
  reported as 6.264, against the 6.624 carried). Fix: the BTr's own 26 Oct and 3 Nov results (treasury.gov.ph,
  allowed in ClaudeAtram), then roll to the 9 Nov auction.
- **FedWatch at its 4 Nov read** (bound 9 Nov): the 5-6 Nov reads (66%, 68.7%) disagree, and none is after the
  payrolls. **The 5 Nov Treasury curve, Manila's 6 Nov close and the peso's** (63.055, one source).
- **PortWatch at 25 Oct (bound 8 Nov)**: the source has published nothing newer. **Brent's year-ago base,
  FLAGGED** (31 Oct 2025, five days off): FRED and Investing.com, allowed in ClaudeAtram, would settle it.
- **Calendar dates in one source** (BoK 26 Nov, Nvidia 17 Nov, China CPI 9 Nov) stay off.

**Target funds:** ATRAM's notices and the target managers' notices re-searched; nothing new since the 4 Nov
checks, which stand. The page now says "Checked 4 Nov; notices re-searched 6 Nov". **Global Infra Equity's
share class**, the one open fact that would move A and B, is still unpublished. The held-out what-if re-run:
every weight reproduces.

**The calendar:** retired PH October CPI (5 Nov) and the US October jobs report (6 Nov, out before New York's
session on it, quoted in the growth note as the Michigan final was in v86); added **PH third-quarter GDP, 9 Nov**
(BusinessWorld's date and its 2.7% poll; BusinessMirror).

**Errors found and fixed:**
- **A rounding of a rounding:** Brent's y/y printed "51.0%" for 51.053% - the 2dp 51.05 formatted at 1dp. Every
  one-decimal quote now reads a half-up rounding of the exact ratio (`brent_yoy_1dp`), and the audit re-derives it
  from the two settles.
- **The footer said the as-of date was the "Philippine close"** while 6 Nov came from Tokyo and Seoul, with Manila
  at 5 Nov. It now names the closes the as-of date is, from the series.
- **The VIX misdating tripwire (40%) could not tell a real shock from a misdated print.** 5 Nov's +69.66% failed
  it. A move past 40% now passes only as a recorded shock day whose same-session S&P move is at least 2%
  (`vix_shock_days`), so a misdated close still fails.
- **The intraday high fell below a close:** 23.93 (30 Oct) against 5 Nov's 28.18 close; the range check caught it.
- **Relative words that would have gone stale on this roll** (runbook 137): the peso "recovered to {prev} on Middle
  East peace hopes" would have put 3 Nov's reason on 4 Nov's weakening; the PSEi's "on bargain hunting" on 5 Nov's
  rise; the Asia note's "Tokyo's first session since the Culture Day holiday" on 6 Nov. Each is pinned to its day.
- **"Grind-on" said vol "drifts up" to the curve** with the VIX nine points above it; the direction now reads
  the inputs. The AI-capex stress row now says it is partly running.
- **The Report's volatility section said nothing of an overtaken curve** the Volatility tab flagged; it does now.
- **Hand-typed figures** in the monetary note (the 26 Oct T-bills) and the inflation note (the euro area's 3.8%
  and 2.5%, the Philippines' 7.2%) now read their inputs.
- **The planted-error test's note mutant had gone quiet**, as the guard mutant did in v93 (runbook 141): it
  replaced the words "HELD at" in the Growth note, and the day Growth was RAISED it changed nothing (47 of 48).
  It now plants its number after the note's first sentence, whatever the wording.
- **Slips of this review, caught before publishing:** a quoting script turned apostrophes into broken strings
  in the source list; a Brent move ($3.67) sat where the prose check expects a level; the calendar was out of
  order; the prior closes were not rolled; two inline differences (8.68, 9.48) had no input.

**New checks:** a day-keyed move on its series' latest day equals the latest move (engine and audit); every
one-decimal Brent y/y quote is the exact ratio rounded half-up (audit); the VIX tripwire's shock-day witness
(engine). **Harnesses:** engine **256/256**; audit **247 checks, 0 failures**; validator **15/15** (and on the live
copy); mutations **48/48 caught** (two added: a y/y rounded from its own rounding, a day-keyed copy off the latest move).

**Due before the next review:** PortWatch's bound (8 Nov); PH Q3 GDP and the T-bill bound and auction (9 Nov),
FedWatch's bound (9 Nov) and China's CPI; US CPI (10 Nov); Japan's GDP (16 Nov); Nvidia's results (17 Nov, one
source); the VIX November settle (18 Nov) and the strip's window (19 Nov); WTI December's last trade (20 Nov);
the Bank of Korea (26 Nov, one source); Brent January's expiry and **the November month-end gauge review (30
Nov)**. Open: Brent's year-ago base; Global Infra Equity's share class.

Not personal financial advice.

## 2026-11-04 — v93: every market to 4 Nov; the volatility cut undone; the target funds checked for the first time; a published v92 sentence corrected; A, B and C unchanged

At the owner's instruction, the review command with target funds added (owner, 4 Nov: "Does cover also
the target funds if not add it"). Run 22:00-23:10 UTC on 4 Nov, after New York's close and the oil
settles; Asia's 5 Nov sessions had not opened.

**Blocked from the review environment:** every direct fetch - the managers' sites (am.jpmorgan.com,
fidelityinternational.com, assetmanagement.hsbc.com, allianzgi.com, invesco.com, schroders.com,
blackrock.com), atram.com.ph, uitf.com.ph, fund databases (justetf.com, morningstar, hl.co.uk,
fundsupermart, trustnet, citywire, storage.investa.ph, seedbox.ph, dragonfi.ph), cdn.cboe.com,
home.treasury.gov, federalreserve.gov, FRED and the news sites. Everything was read through search
results. Left unverified: each target's own KIID and the share class each feeder holds, the feeders'
1-year returns, Cboe's futures settlements and the Treasury's 4 Nov curve.

**Updated (two sources each, each adding up from the prior close):**
- **New York, 4 Nov:** S&P 7688.62 (+119.70, +1.58%), Nasdaq 25736.51 (+364.50, +1.44%), Dow 53356.12
  (+1569.40, +3.03%, its best day since April 2025) - the first session after Democrats won both chambers.
- **Brent $94.62** (-$8.98, -8.67%; Reuters via AsiaOne, CNN, Investrade), its lowest settle since 31 Aug;
  FinanceFeeds' $93.52 and World Today News' $98.80 are each in one outlet. **WTI $88.12** (-$7.97;
  MarketScreener, Investrade).
- **The VIX:** 3 Nov resolved at **20.83** by Cboe's own page (with Yahoo, StreetStats, The Industry Spread);
  4 Nov **16.61** (-20.26%; Cboe, Motley Fool via Yahoo), against AD HOC News' 17.89 and Yahoo's -17.27%.
- **Treasuries, 3 Nov par:** 10-year 4.95%, 2-year 4.61%, 30-year 5.32% (StockMarketWatch, Forbes, the Fed's
  H.15). **The peso 63.535** (BusinessWorld, GMA). **ISM services** 54.5 against 54.8 expected, prices 73.0.
- **The Gulf:** the draft as reported since 31 Oct would end the US blockade and reopen the Strait within
  seven days of an understanding (Business Standard; Dawn); no agreement, the Strait still shut.

**Scored:** **Volatility raised back 2.25 -> 2.5**, the undo the 3 Nov cut pre-committed to: the first
confirmed close after the vote is below the long run. It moves the headline gauge only (2.28 -> 2.29);
the 3/5/10-year paths, the tilts and the drawdown band read their own inputs. Every other score held.
**Drawdown band 2.80, hold at 25%**; guards: one month-end review of two, geopolitics 1.5 fails, **the VIX
guard now clear** (16.61). **A, B and C unchanged** (7.31% / 7.10% / 7.14%, -24.9% each).

**Target funds (new):** a dated check per fund, shown on its slide and in the register, and three engine
checks. Findings:
- **Nasdaq Equity Income: confirmed** - JPMorgan Nasdaq Equity Premium Income Active UCITS ETF, 0.35%.
- **Global Infra Equity: charge DISPUTED.** ATRAM's fact sheet says 0.80%; HSBC's classes found are 1.00%
  (IC, estimated), 1.10% (BC GBP) and 0.15% (ZD), and the class held is unpublished. Carried at 0.80%
  under the evidence rule. **What-if run:** at 1.00% B drops the fund (7.07%) and A halves it to 15%
  (7.26%); at 1.10% A drops it too. The one fund-level fact this review could not settle that moves A and B.
- **Global Allocation: share-class mismatch** - the record names A2 USD, which BlackRock lists at 1.77%,
  against the 1.13% carried. Not held, so A, B and C cannot change.
- **Asian Multi-Asset Income: manager change** - Schroders' 14 Oct notice adds a London sub-manager; fees,
  structure and risk unchanged.
- **US Multi-Asset Income (held out): target switch** found - Allianz Income and Growth to Franklin Income,
  27 Mar 2026 - and recorded; its record had the 2020 target.
- Health Care, Equity Opportunity and Consumer Trends: each charge is the feeder's document's and matches
  no published retail class; the class held is unpublished. Asia Equity's estimate stands beside an
  undated 1.82%. No merger or closure found anywhere.
- **The feeder-versus-target 1-year test could not run** for any fund: the returns are on blocked sites.

**The calendar:** nothing on it has passed since v92 (ISM services was never on it). **Added:** Japan's
third-quarter GDP, first estimate, 16 Nov ([the Cabinet Office's schedule](https://www.esri.cao.go.jp/en/sna/kouhyou/kouhyou_top.html);
[Finance Calendar](https://www.financecalendar.com/?p=2463)). **Not added, one source each:** the Bank of
Korea's 26 Nov decision (QNA); Nvidia's results, 17 Nov in Nvidia's own notice, while the calendars still
estimate 18 Nov; China's October CPI, 9 Nov (one calendar site). The PH third-quarter GDP date was not found.

**Held, and why:** the 4 Nov Treasury curve (not yet published); PH T-bills at 26 Oct (the 3 Nov auction's
91-day does not chain; bound 9 Nov); PortWatch at 25 Oct (bound 8 Nov); the VIX futures strip at 20 Oct (one
later source; no longer overtaken, window ends 19 Nov); FedWatch at its 4 Nov morning read (post-ISM reads
disagree). **Brent's year-ago base, FLAGGED:** 31 Oct 2025 is four days off the 4 Nov anniversary, one past
its bound; no 1-7 Nov 2025 settle was found in two sources. Instead of failing quietly, the page now names
the base's date beside every quote of the y/y, and the engine and the audit fail if any quote drops it.

**Errors found and fixed:**
- **A v92 sentence was published wrong, and this review's roll made it worse.** The earnings note
  printed "on 4 Nov the KOSPI rose 0.62% on the same fear, before the chipmakers took the Nasdaq back
  0.83% that evening; Apple fell about 2% the same day". Written in v89 for 3 Nov, it read the KOSPI's
  and the Nasdaq's latest moves, so v92's KOSPI roll printed a rise "on the same fear", beside a
  Nasdaq move and an Apple fall that came before it; this review's US roll would have put Apple's fall on
  4 Nov, the day Apple closed at a record. It is now pinned to 3 Nov by its own keys
  (`nasdaq_3nov_chg_pct` restored), and the Asia note's "a day after falling 3.59%" names its day.
  **New audit check:** a figure keyed to a day is quoted only in a sentence that names that day (28
  quotes), with a planted error to prove it.
- **The planted-error test's guard mutant had gone quiet.** It flipped the VIX guard by name, and became a
  no-op the day the VIX closed under its long run. The run failed loudly (42 of 43) rather than passing.
  It now flips whichever guard is red, and a second mutant flips the VIX guard either way.
- **"The equity fund here least tied to the US tech sleeves"** (Global Dividend's slide) compared it with
  Asia Equity only. Global Health Care (0.57 and 0.64) and Global Infra Equity (0.56 and 0.63) are less
  tied. The claim now prints only when it holds against every fund.
- **Hand-typed figures now read their inputs.** Asia's "~52% and ~28%" EPS growth (the input is 52.5% and
  27.5%, as the Funds tab showed), its 10.5x and Europe's 15.4x in four notes, and the AI-capex scenario's
  "52%". Every charge and holdings date in the target-fund checks.
- **The target-fund checks' own slips:** "C 7.1%" for 7.10%; "the KIIDS's"; Global Infra's and Consumer
  Trends' look-through notes still said "no holdings table was reachable" beside checks that found a
  year-old list and a 31 Aug one; the two disputed funds' fee notes did not mention the dispute. The
  Method section now names the disputed charges beside the estimates.
- The peso note's "after the President signalled support" now uses its source's wording, "the
  President's reassurance".
- **Three sentences would have pinned a day's reason on the next day's move** (runbook 137): the
  geopolitics note's "settled at ... as Qatar said it was still working toward a deal" (3 Nov's reason, about
  to sit beside 4 Nov's 8.7% fall), the monetary note's "then 4.95% on 3 Nov as oil fell" (yields rose that
  day), and the peso's "kept recovering" beside a 6.5-centavo fall. The US note's "New York's first session
  on it is not in these numbers" and "oil's sharpest fall in three months" were true until this roll.
- **The WTI record said December last trades 19 Nov**; the exchange rule the engine applies gives 20 Nov.
- **A target switch was missing** (US Multi-Asset Income), and **a share class and its charge disagree**
  (Global Allocation): both recorded.
- **Slips of this review, caught before publishing:** a 2 Nov Brent move quoted above the line that derives
  it (KeyError); an input added and never quoted (`nasdaq_3nov_chg_pct`, the audit's orphan check).

**House cleanup:** `vix_above_lr_prev_date` retired (its sentence went with the cut); the v92 3 Nov 10-year
market-quote record retired with the par close that replaced it; the target-fund record moved below the
look-through it now reads; the scratch files removed.

**Harnesses:** engine **255/255**; audit **245 checks, 0 failures**; validator **15/15** (and on the
live copy); mutations **46/46 caught** (three added in v93: the VIX guard flipped either way, a day-keyed move put beside another day, a target-fund check from an old review).

**Due before the next review:** PH October CPI (5 Nov, 01:00 UTC) and Asia's 5 Nov sessions; US payrolls
(6 Nov); PortWatch's bound (8 Nov); the T-bills' bound (9 Nov) and FedWatch's (9 Nov); US CPI (10 Nov); the
VIX strip (18-19 Nov); WTI December's last trade (20 Nov); Brent January's expiry and the November
month-end gauge review (30 Nov). Open: Brent's year-ago base; **Global Infra Equity's share class**, the
one target-fund fact that would move A and B.

Not personal financial advice.

## 2026-11-04 — v92: Asia's 4 Nov closes and FedWatch rolled; the midterm result retired from the calendar, the next events added; 109 inputs nothing read retired; A, B and C unchanged

At the owner's instruction, the review command, run 14:50-15:45 UTC on 4 Nov: Tokyo, Seoul and
Manila had closed for the 4th; New York (opened 14:30 UTC) and the Brent and WTI settles had not.

**Blocked from the review environment:** every direct fetch is refused by the proxy - cdn.cboe.com,
home.treasury.gov, federalreserve.gov, fred.stlouisfed.org, treasury.gov.ph, finance.yahoo.com,
bworldonline.com, pna.gov.ph, context.ph, businessmirror.com.ph, philstar.com, inquirer.net,
manilatimes.net, straits.live, actionforex.com, benzinga.com, koreajoongangdaily.com, en.sedaily.com,
ad-hoc-news.de, plus atram.com.ph, uitf.com.ph and the other fund hosts as in v89. Every figure
below was cross-checked through search results only. What that left unverified: Cboe's own VIX
close and futures settlements, the Treasury's 3 Nov par curve, the BTr's own 3 Nov auction table,
and the fund pages (fees, holdings).

**Updated (two sources each, each chaining off the prior close):**
- **Nikkei 62,188.63 (4 Nov)**, -893.23 (-1.42%), Tokyo's first session after Culture Day and its
  first on the US result, after touching 60,030.10 (AD HOC News; CNBC).
- **KOSPI 5,683.80 (4 Nov)**, +35.01 (+0.62%), after a 7% swing; foreigners sold 2.5tn won (Seoul
  Economic Daily; Korea JoongAng Daily).
- **PSEi 5,694.92 (4 Nov)**, +70.75 (+1.26%), on bargain hunting before October's CPI
  (BusinessWorld; Yahoo Finance; Bloomberg). GMA's "5,964.92" transposes two digits.
- **FedWatch 79.2% (4 Nov)** for a December hike, from 79.6% on 29 Oct - rolled on the day the
  29 Oct read would have passed its five-day bound (ActionForex; Benzinga, both before the ADP and
  ISM releases).
- **Releases since v91:** JOLTS September ~7.52m and factory orders +1.8% (3 Nov); ADP October
  +86,000 against 69,000; the euro area's October composite PMI confirmed at 51.7, a four-month
  low; China's private services PMI 50.8 from 51.6; Korea's October CPI 2.8% from 2.9% (3 Nov). No
  central-bank decision since v91 in the US, the Philippines, the euro area, Japan, Korea or China;
  the Bank of Korea's 3.00% hold (22 Oct) is now quoted.
- **The Gulf:** on 4 Nov Washington was reported to have approved a Qatari draft memorandum (Daily
  Times; The Destination, citing sources); Tehran called the response unconvincing and said Hormuz
  stays shut until seven conditions are met (investingLive; the Korea Times, citing Reuters). The
  midterms are counted: Democrats won both chambers (CBS; CNN).
- **The event calendar:** the midterm result RETIRED (it is known, and Asia's carried sessions
  traded on it); added PH October CPI (5 Nov), US October CPI (10 Nov), the Fed (9 Dec), BSP and the
  ECB (17 Dec) and the BoJ (18 Dec), each dated by its source; US October payrolls (6 Nov) stays.

**Held, and why:**
- **New York, Brent and WTI at 3 Nov**: their 4 Nov sessions had not closed.
- **The VIX at 2 Nov (21.15).** The 3 Nov close is reported four ways - Investing.com 20.29, Yahoo
  20.44 then 20.83, AD HOC News 20.51 (`vix_disputed_3nov`). The Industry Spread's 20.834 agrees with
  Yahoo's later print, but sources that conflict are not resolved by counting them.
- **The VIX futures strip at 20 Oct, though overtaken.** The one later board, The Industry Spread's
  3 Nov settlements (Nov 19.8993, Dec 19.5477, Jan 20.1804), is in no second source. FLAGGED: its
  30-day window ends 19 Nov and the November contract settles on 18 Nov. Proposed fix: re-quote from
  two settlement sources before 18 Nov, or allow cdn.cboe.com in the environment's network settings.
- **The 2-, 10- and 30-year at 2 Nov**: 3 Nov has market closes only (CappNotes 4.95, Investing.com
  4.950, CNBC 4.948); no par-curve republication reached (`ust_10y_withheld`).
- **The peso at 3 Nov (63.47)**: 4 Nov's 63.535 (BusinessWorld, BAP data) chains but stands alone,
  and Trading Economics has 63.48 (`usdphp_disputed_4nov`).
- **PH T-bills at 26 Oct**, inside the 14-day bound (to 9 Nov): the 3 Nov auction's 182- and 364-day
  rates chain, but its 91-day does not - BusinessWorld has 6.438% "from 6.264%", against the 6.624%
  carried for 26 Oct, so **the 26 Oct 91-day is itself now disputed** (`ph_tbill_disputed_26oct_91`).
  FLAGGED: proposed fix, confirm both auctions from the BTr's own table (treasury.gov.ph, blocked).
- **PortWatch at 25 Oct** (2 transits): the 4 Nov brief still has it as the newest published day;
  inside its 14-day bound to 8 Nov.
- **ISM services (October, 54.5)**: in ISM's own release only at review; not carried.
- **Brent's year-ago base (31 Oct 2025)**: at its three-day limit for a 3 Nov settle. FLAGGED: the 4 Nov
  settle needs a 1-7 Nov 2025 base in two sources, or the check fails when Brent rolls.
- **Funds:** no fee change, merger, closure or new fund found for November (ATRAM's and uitf.com.ph's
  pages blocked; search results only). Look-throughs: Nasdaq Equity Income, Global Technology and
  Global Dividend at 30 Sep (35 days of 60), Peso Money Market at 26 Oct. The held-out what-if was
  **re-run on the 4 Nov inputs: every weight identical** (US Equity Opportunity, Global Bond Income,
  the disputed Asian Multi-Asset Income fee, Global Allocation at 1.50%).

**Scored, all held.** Gauge 2.28; regions Asia 3.60, US 3.29, Philippines 2.99, Europe 2.46. The
Volatility note now reads "HELD at 2.25, the cut from 2.5 of 3 Nov": every 3 Nov print is above the
19.5 long run, so the cut stands on any of them. **The drawdown band reads 2.80 (3Y 2.82, 5Y 2.76):
hold at 25%**; guards - one month-end review on record (two needed), geopolitics 1.5 (needs above
2.0 to raise) and the VIX 21.15 (needs 19.5 or under) - block any raise; none is in play. **A, B
and C unchanged**: A 7.31% / -24.9% on its 10-year view, B 7.10% / -24.9%, C 7.14% / -24.9%.

**Errors found and fixed:**
- **The audit's number-tracing check passed by coincidence.** The Asia Equity Opportunity
  look-through quoted its mandate floor, "at least 70%", with no input behind it; the check counted
  it traced because two unrelated inputs (a $70bn five-year auction and a 70% Gulf shut-in) also read
  70. Retiring those exposed it; the floor is an input now. The check itself still accepts any
  matching number in the payload: proposed for the next review, tie each number to an input its
  f-string actually reads (runbook 138).
- **The README contradicted the engine for a review**: it said the 30-year was held at 30 Oct; v91
  had rolled it to 2 Nov.
- **Three sentences would have turned false on this roll**, because they described the day before in
  relative terms beside figures that roll: the Asia note's "a day after rebounding 2.24%" (the day
  before 4 Nov was a 3.59% fall), the volatility note's "Asia took the next leg: the KOSPI fell" (it
  rose 0.62%), and the Philippine note's "back from the All Souls' Day holiday" on the 4 Nov move.
  Each now reads the keyed move of its own day (runbook 137).
- **A stale figure quoted as current**: "the yen near 158.48" in the Asia note was a 14 Oct reading.
  Dropped; the input retired.
- **An input lost in an earlier cleanup**: the euro area's 18.8% energy inflation was typed in the
  Europe note while its input sat inside a comment. Restored as `ea_energy_sep`.
- **The Volatility note still announced the cut** ("CUT to 2.25") three reviews after it.
- **Found reading the six tabs as a user:** the Macro tab's trend note said moves since 30 September
  "enter at the next month-end", but the trend windows roll only at quarter-ends (the engine's rule
  since v88) - they enter on 31 December, and the page now names that date from the payload. The
  Volatility lede said "The VIX closed 21.15 on Monday 2 November" with nothing to say 3 Nov is held
  back; it now says the next close is not carried because its reports disagree. The Fed catalyst
  read "the 2 dissents"; now "the two dissents". Re-reading the rendered notes: the US note's "2 Fed
  voters" (now "two"), the volatility note's "December 18.7" beside a tab printing 18.70, and the
  geopolitics note's "the vote that held strikes back" - the Qeshm strike came the night before the
  vote, so it now says the vote before which Washington had pledged not to strike.
- **Hand-typed figures with inputs, now read from them** (runbook 136, applied to figures): the Philippine note (the
  26 Oct auction's three rates and moves, BSP's 50bp to 5.50%, "20 of 22 analysts", September CPI
  7.2% and core 4.7%, H1 growth 2.6%); Asia (the KOSPI's 7,003.74, China's 4.5% against 4.4%, TSMC's
  68.7%, Samsung's 107.4tn won); Europe (HICP 3.8%, energy 18.8%, core 2.5%, the OAT-Bund 135.5bp and
  140bp, the 5.0% and 5.4% deficits, 15.4x); the US note (PPI 1.3%, retail sales 0.8%, NDX 22.4x); the
  inflation note (PPI 6.3%, 0.5%, 5.0%; CPI 3.7%, core 2.6%); valuation (NDX 22.4x, 22.9x, 24.7x;
  Europe 15.4x); earnings (TSMC NT$763.06bn against NT$746.34bn, Samsung); geopolitics (Lloyd's 14 a
  day to 23 Aug over 10,000 dwt, the US's 30, Gulf exports 24 against 23.3 mb/d, the 1,200 km
  pipeline); and the Nasdaq Equity Income return note (22.4x against 22.9x).
- **Slips of this review, caught by its own checks before publishing:** ADP stored in thousands
  where the audit reads "86k" as 86,000 (now stored in jobs); a source title's "- +86,000" tripping
  the malformed-sign check; a doubled "not a closure" in the geopolitics note; apostrophes turned to
  quotes in the new source titles; a summary saying "4 ways" where its note said "four" (both now
  read the list they count).

**House cleanup:** **109 inputs that nothing read retired** - September CPI, PCE and retail
sub-items no note quotes, the Saudi pipeline and Yanbu detail of September, BoJ vote counts, Tankan,
several dispute-era fields, and six derived fields (`vix_latest_chg_pct_calc`, `brent_chg_pct` and
others); the dispute records (`*_disputed_*`, withheld lists) are kept as the record. `_dday` moved
ahead of the catalysts so they can date themselves; `_dval` and `_nword` added. Scratch files removed.

**Harnesses:** engine **254/254**; audit **242 checks, 0 failures**; validator **15/15**;
mutations **43/43 caught**, none missed or crashed (run three times: before and after the read-through fixes).

**Due before the next review:** PH October CPI (5 Nov); US payrolls (6 Nov); PortWatch's bound (8 Nov)
and the T-bills' (9 Nov); US October CPI (10 Nov); the VIX strip (November VX settles 18 Nov, window
ends 19 Nov); WTI's December contract last trades 20 Nov; Brent's January contract expires 30 Nov,
the November month-end gauge review the same day; FedWatch rolls every five days or fewer; Brent's
year-ago base before its next settle is carried.

Not personal financial advice.

## 2026-11-03 — v91: late review on the 3 Nov close - the 30-year rolled, FedWatch and the VIX held, eight hand-typed dates wired; A, B and C unchanged

At the owner's instruction, the review command. Run at 23:40 UTC, an hour after v89: no market
session had closed since (Tokyo and Seoul open for 4 Nov at 00:00 UTC, Manila at 01:30; New
York's 3 Nov close is carried), so this pass re-tried every held figure, then hunted errors.

**Blocked from the review environment:** atram.com.ph, uitf.com.ph, schroders.com,
investing.com, home.treasury.gov, fred.stlouisfed.org, cnbc.com, am.jpmorgan.com,
morningstar.com, bworldonline.com (as in v89). Fund pages and the Treasury's own curve were read
through search results only.

**Updated:** the **30-year, 2 Nov, 5.28%** (−3bp; Forbes' Treasury-rates page and MarketScreener
citing the par curve), held in v89 on one source.

**Held:**
- **FedWatch at 29 Oct (79.6%), now at its five-day limit.** Reuters' 2 Nov gold story has 77% "down
  from 80% a week earlier" - one story, syndicated (MarketScreener, mining.com, Business Recorder);
  on 3 Nov Schwab's open has 77% and FXStreet's afternoon item 79%. No two independent reads of one
  day. It must roll at the next review or the freshness check fails.
- **The VIX at 2 Nov.** 3 Nov now has two prints that disagree: AD HOC News 20.51, Yahoo's quote page
  20.44 (`vix_disputed_3nov`).
- **The 2- and 10-year at 2 Nov**: no 3 Nov par-curve figure yet. **PH T-bills** at 26 Oct, **the
  Hormuz count** at 25 Oct (the 3 Nov PortWatch release is not out in any brief), **Brent's year-ago
  base** at 31 Oct 2025 (no 1-7 Nov 2025 settle in two sources; at its three-day limit).
- Funds, fees and holdings: nothing new since v89's check two hours earlier.

**Scored, all held**; gauge 2.28; regions 3.60 / 3.29 / 2.99 / 2.46; **the drawdown band 2.80, hold
at 25%** (3Y 2.82, 5Y 2.76; guards: one month-end review on record, geopolitics 1.5 and the VIX
21.15 both block a raise). **A, B and C unchanged.**

**Errors found and fixed (code review of the notes):**
- **Eight dates were typed beside figures that carry their own date** (seven inputs), and one was about to be wrong:
  "from 85% on the 28th" beside FedWatch's previous read would have printed the old date the day
  FedWatch rolls. Now read from their inputs: FedWatch's previous read, the Fed's and the ECB's
  October decisions, the BoJ's (it read "a day later"), the 10-year's two peaks, and the VIX's
  intraday high (runbook 136).

**Harnesses:** engine **253/253**; audit **242 checks, 0 failures**; validator **15/15**;
mutations **43/43 caught**, none missed or crashed.

Not personal financial advice.

## 2026-11-03 — v90: volatility out of the drawdown band (owner); the audit now re-derives the gauge; house cleanup; A, B and C unchanged

At the owner's instruction: "Remove the volatility at the drawdown band. Do house cleanup."

**The drawdown band now reads two things, not three.** Each view's reading is the mean of the
driver gauge and the market-trend score at that horizon; volatility is out of it. It stays in two
places: as the guard that blocks a raise while the VIX is above its long run, and as context beside
the readings (the curve's forward volatility, 3Y 19.24 and 5Y 19.49 against 19.5). Why, as
recommended before the change: the curve mean-reverts to its long run within months, so at 3 and 5
years it read 3.13 and 3.01 - near neutral by construction - and mostly pulled the other two toward
the middle; and volatility was already counted, in every mix's drawdown estimate and in the guard.
- **The gauge reads 2.80** (3Y 2.82, 5Y 2.76), from 2.89: **hold at 25%**, unchanged, and **A, B and C
  are unchanged** (A 7.31% on its 10-year view, B 7.10% and C 7.14% on the 3/5/10-year; −24.9% each).
- **October's month-end review is restated on the new rule**, 2.80 from the 2.89 published, so the
  November review is compared like for like; both are the hold band.
- The Budget tab, the engine's checks, the claims register and the README say so.

**Errors found and fixed:**
- **The change created a rounding fault, caught before publishing.** A mean of two 2dp readings ends
  in a 5 half the time, and Python's round() sent 2.815 to 2.81 and 2.755 to 2.75 (gauge 2.79). The
  readings and the value are now exact half-up, the convention every printed CAGR follows from v88
  (runbook 135).
- **The independent audit never re-derived the gauge.** It checked the bands and the budget, not the
  readings - and I said in this session that it rebuilt them; it did not, only the engine's own checks
  did. It now re-derives each view's reading from the driver gauge and the trend sleeves, the value
  from the horizon weights, each guard from what it guards, and the budget in force (runbook 134).
- **The audit's budget check would have failed falsely.** It took the band's step as the budget, so
  the first time a new band was read before two month-end reviews (the engine correctly holding at
  25%) it would have reported an error. It now applies the guards itself.
- Three planted errors test the new checks: a view reading nudged, volatility put back into the
  value, a red guard shown clear.

**House cleanup:**
- **25 inputs retired that nothing read**: no code, no note, no page element, and not a dispute
  record - the 11 Sep Nikkei and KOSPI levels, the 14 Oct intraday 10-year, August's core CPI,
  September's CPI energy rate, Samsung's Q3 consensus, the previous Kpler Hormuz reading, and fifteen
  dates of October Gulf incidents no note has described since they rotated out (the incident log
  stays in the comments as history). 517 inputs to 492; every note's text is identical.
- **Five dates and levels typed in the notes now read their inputs**: the peso's record date, the
  PSEi's 2026 low date, the S&P's record close and date, BSP's decision date and next meeting.
- The volatility step (`vol_step`) and its page text are gone with the volatility part.
- The Budget tab's guard sentence read "none is clear and geopolitics and the VIX are not"; reworded.
- Scratch files cleared.

**Harnesses:** engine **253/253**; audit **242 checks, 0 failures**; validator **15/15**;
mutations **43/43 caught** (40 plus the three gauge mutants), none missed or crashed.

Not personal financial advice.

## 2026-11-03 — v89: Election Day closes, the 2 Nov Nikkei and 10-year resolved, the peso rolled, the midterms re-dated to their result; A, B and C unchanged

At the owner's instruction, the rewritten review command: "ATRAM review: bring the dashboard up to
today, check every number, and publish it." Evidence rule: two independent sources that agree and
chain, or the last confirmed figure is kept and the dispute recorded.

**Blocked from the review environment** (the proxy refuses the connection): atram.com.ph,
uitf.com.ph, schroders.com, investing.com, home.treasury.gov, fred.stlouisfed.org, cnbc.com,
am.jpmorgan.com, morningstar.com and bworldonline.com. Every figure below came through search
results; what that left unverified is listed under Held and in the fund check.

**Updated (two sources or more, each chaining):**
- **US, 3 Nov (Election Day)**: S&P 7,568.92 (+27.52, +0.36%), snapping a three-session slide;
  Nasdaq 25,372.01 (+0.83%) on the chipmakers; Dow 51,786.72 (−197.26, −0.38%) on Apple's margin
  outlook (Yahoo Finance; TradingKey; Kiplinger; Investing.com; CNBC; AP).
- **Brent, 3 Nov**: $103.60, −$1.17 (−1.12%), a second day lower after the Qeshm strike report;
  **WTI** $96.09, −$0.37 (CNBC; SBS). Brent +59.21% y/y.
- **Peso, 3 Nov**: 63.47, 27 centavos stronger after the holiday (GMA, BAP data; BusinessWorld) -
  held in v88 on one source.
- **Nikkei, 2 Nov**: 63,081.86 (−208.25, −0.33%), **resolving v88's withheld session** by four
  sources (Reuters via Business Recorder and Arab News Japan; BBN Times; AD HOC News; BigGo).
- **Treasuries, 2 Nov par curve**: 10-year 4.91% (−3bp), 2-year 4.59% (+3bp) (StockMarketWatch;
  MarketScreener citing the Treasury), **resolving the 10-year withheld in v88**.

**Held:** the VIX at 2 Nov's 21.15 (3 Nov's 20.51 is in AD HOC News alone, the source that was wrong
on 2 Nov - withheld); the 30-year at 30 Oct (2 Nov's 5.28% in one source); FedWatch at 29 Oct's
79.6% (3 Nov reads of 73%, 75% and 77%, none in two sources); PH T-bills at 26 Oct (no 2-3 Nov
auction found); the Hormuz count at 25 Oct (PortWatch's Tuesday release not yet out); Brent's
year-ago base at 31 Oct 2025 (no 1-7 Nov 2025 settle in two sources).

**Funds (the 22):** fees unchanged and confirmed where reachable - ATRAM's 14 Sep rise on six feeder
funds is the 1.50% carried; Asian Multi-Asset Income's page still reads 1.50%. **New:** a search
shows uitf.com.ph's US Equity Opportunity USD-class page at 1.50%, against the 1.20% recorded; it
stays held out (the owner's hold), and at 1.50% the held-out run gives it none of A, B or C. No
merger, closure or new fund since Global Gold Equity (10 Sep). Holdings: Global Technology's
carried table matches Fidelity's 30 Sep factsheet; Nasdaq Equity Income's 30 Sep table is inside
its 60 days, with no October month-end edition out yet; Global Health Care's newest factsheet found
is 31 Aug, past the 60-day bound, so its gap stays; Global Infra Equity's and Asian Multi-Asset
Income's targets have no dated table in two sources. No fund input moved, so the held-out what-if
of 3 Nov stands.

**Scored, all held:** nothing carried moves a driver or region - the VIX is held, oil fell, the
10-year eased, and the talks have no deal while a strike was reported. Gauge 2.28; regions 3.60 /
3.29 / 2.99 / 2.46; drawdown gauge 2.89, hold at 25%. **A, B and C are unchanged** (A 7.31% on its
10-year view; B 7.10% and C 7.14% on the 3/5/10-year; −24.9% each).

**Errors found and fixed:**
- **The midterms would have left the calendar unpriced.** With New York's 3 Nov close carried, the
  "US midterm elections" catalyst (3 Nov) failed its own clock - correctly, since the vote had
  happened - but the polls closed after the close, so its result is in none of these numbers. It is
  re-dated to 4 Nov as "US midterm results", the first session that can price it (runbook 133).
- **Nine sentences would have printed the latest move beside an older date or the wrong story** (six in
  five notes, three summaries): "Brent fell 1.12%, its sharpest fall in three months" (2 Nov's −7.63%
  was meant); "the 10-year at 4.91% on the 30th"; the Nikkei's 2 Nov −0.33% twice as "on the 30th";
  the Nasdaq's 3 Nov rise as "fell again as Oracle set out to raise money"; the S&P's 3 Nov rise as "a
  third straight loss"; and the earnings, geopolitics and US summaries. Each now reads its own day's field (`brent_2nov_chg_pct`, derived
  from the series and the roll record; `nikkei_30oct_chg_pct`; `nasdaq_2nov_chg_pct`;
  `dow_2nov_chg_pct`; the 10-year's own 30 Oct close).
- **An input nobody read**: `spx_2nov_chg_pct`, added in this roll, was caught by the audit's orphan
  check and removed.
- **The Nasdaq's 2 Nov close is disputed**, found by the chain: Yahoo's 3 Nov +207.65 lands on
  25,372.01 from 25,164.36 (BBN Times; a recap citing official closing data), not from the 25,164.32
  carried. Kept as carried and recorded (`nasdaq_disputed_2nov`); the 0.04 moves no percentage.

**Known for the next rolls:** FedWatch's 29 Oct read is at its five-day bound (0 days left) and must
be replaced; the 30-year has one day left; **Brent's year-ago base fails the three-day bound at the
next Brent settle** unless a 1-7 Nov 2025 settle is found in two sources; the midterm results (4 Nov);
the PortWatch release; Philippine October CPI (5 Nov) and US October payrolls (6 Nov); the PH T-bill
clock runs to 9 Nov and the VIX strip's to 19 Nov.

**Harnesses:** engine **252/252**; audit **238 checks, 0 failures**; validator **15/15**;
mutations **40/40 caught** on the final payload, none missed or crashed.

Not personal financial advice.

## 2026-11-03 — v88: the harnesses rebuilt in the repo, every CAGR printed exactly, the first roll into November (Brent onto January, the trend window, October's month-end gauge review), Volatility cut to 2.25; A and B unchanged, C 5pp from Infra to Health Care

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Harnesses rebuilt, now in the repo** (`monitoring/harness/`). A container reset took the
scratchpad's audit, validator and mutation harness for the second time. They were rewritten from
the published rule and now live beside what they check: `audit.py` (238 checks, independent of the
engine: fees, nets, tilts and drawdowns re-derived; every portfolio, every budget step and the rule
itself re-run over all 322,725 mixes and the 8,289 pinned ones; freshness with days left; chains;
prose traceability; the register; sources), `validate.js` (15 page checks at 412px and 360px),
`mutate.py` (40 planted errors) and `rebuild.sh` (runbook 128).

**Rolled (two sources or more):**
- **US, 2 Nov**: S&P −0.51% to 7,541.40, a third straight loss and its lowest close since July;
  Nasdaq −1.07% to 25,164.32; Dow +213.67 (+0.41%) to 51,983.98, as oil's fall lifted cyclicals and
  the AI trade fell again (AP via Yahoo; StockTitan; TheStreet; CappNotes).
- **Brent onto January, 2 Nov**: $104.77, −$8.66 (−7.63%) off January's own $113.43, the sharpest
  fall in three months, on Iran's indirect talks through Qatar (Reuters via FinanceFeeds and
  Finimize; Gulf News; Zee Business). **WTI** $96.46, −$7.66 (−7.36%), December (MarketScreener;
  Reuters). The **year-ago base** re-anchored to 31 Oct 2025's $65.07 (Reuters via CNBC, Yahoo and
  Hargreaves Lansdown), two days off the anniversary: **+61.01% y/y**.
- **VIX, 2 Nov**: 21.15, +8.91% (Cboe's page; Yahoo; CNBC's quote page), above the long-run 19.5
  for the first time since 16 Oct and the series high. AD HOC News' 18.73 is against all three.
- **KOSPI**: 2 Nov 5,859.08 (+2.24%), 3 Nov 5,648.79 (−3.59%) on AI-spending fears before the US
  vote (Seoul Economic Daily; Financial News; JoongAng; SBS). **PSEi** 3 Nov 5,624.17 (−0.99%), back
  from the All Souls' Day holiday (PSE Edge; Trading Economics).
- **ISM manufacturing, October**: 55.5 from 54.5, production 59.0, prices 75.2 (ISM via PR
  Newswire; Rio Times; TD Economics).

**Held (single-source or conflicting):** the Nikkei's 2 Nov (63,081.86 and 63,108.00 both chain
off Friday; Tokyo shut on the 3rd); the peso's 3 Nov (63.47 in an aggregator and a rate site only);
the 10-year's 2 Nov, withheld (one par-curve figure, market closes four basis points apart), with
the 2- and 30-year; FedWatch (Reuters 76.6%, CNBC ~75%, Tradingpedia ~73% - three reads, none in
two sources; all agree the odds fell).

**Scored:** **Volatility & risk appetite cut 2.5 → 2.25**: its hold rested on closes under the long
run, and 2 Nov's is above it at the series high; if the pre-vote hedging gives back after the
result, the cut is undone. **Geopolitics held at 1.5**: talks without a deal, and reports of a US
strike on Qeshm Island on the 3rd (Brent $105.25 in Asian trade). Growth held at 4.0 on the ISM
beat (factories, not the consumer). The other drivers, the regions and their paths held. Gauge
**2.29 → 2.28**; regions 3.60 / 3.29 / 2.99 / 2.46; the drawdown gauge **2.89, hold at 25%**, with
October's month-end review now on record and the VIX guard red (it applies only to a raise).

**Portfolios:** A and B are unchanged in weight; **A's 10-year CAGR prints 7.31%** (its exact sum,
7.305, printed 7.30 under binary rounding); B 7.10%. **C moves 5pp from Global Infra Equity to Global
Health Care** (5 / 50 / 0 / 0 / 0 / 20 / 20 / 0 / 0 / 5 / 0; 7.14% / −24.9%, vol 12.83%, 10-year
7.31%): its exact sum, 7.135, printed 7.13 before and now ties the old pick's 7.142 at 7.14%, both
at −24.9%, and the rule's next key, the drawdown before rounding, is shallower. Stress rows that
moved on exact printing: A Disinflation 9.58 → 9.59; B Hawkish 5.10 → 5.11, AI capex 5.32 → 5.33;
C's rows re-derived on its new mix. Held-out re-run on the 3 Nov inputs: every weight identical
except US Equity Opportunity at 1.50%, now none of A (15% to v87).

**Errors found and fixed:**
- **Printed CAGRs depended on the Python version.** Portfolio sums mixed the built-in `sum` (compensated
  from Python 3.12, plain before) with plain loops, so a CAGR at a rounding edge could print
  differently by version and by code path. Every portfolio sum is now `math.fsum`.
- **A CAGR at exactly x.xx5 was printed by binary rounding**, so 7.305 printed 7.30 and 7.135 printed
  7.13. The printed CAGR is now the exact decimal sum of weight × net, rounded half-up (`cagr2`), and
  the search ranks the same figure in integer arithmetic. It is what moved A's print, C's pick and
  four stress rows (runbook 129).
- **My own bug in the fix, caught before commit:** scenario net + shock was added in float before
  the decimal sum.
- **The search's cache of the nets was taken once, at import.** `heldout_sens.py` rebinds the fund
  list: the held-out run crashed, and the fee re-runs would have scored the rebuilt fund on its OLD
  fee without a sound. The cache is now rebuilt whenever the list or any fund in it changes, and the
  held-out run was re-done on it (runbook 130).
- **On a roll day Brent's prior was the expired contract's settle**: the page would have printed
  "down $12.87" (−10.94%, December's $117.64 to January's $104.77) for a −$8.66 (−7.63%) session.
  The prior is now the new contract's own, from the roll record; the pair-contract check caught it
  (runbook 131).
- **Brent's weekly change crossed the roll.** Its comment said "same contract or None" and its code
  did not check: it would have printed "9.5% lower on the week" against December's 26 Oct settle.
  It is now same-contract only, and the note drops the phrase when there is none (runbook 131).
- **The trend window's check said "month-end" for a quarterly window**, so it failed on the first
  roll into November with nothing wrong. It now requires the last completed quarter-end and that
  the last quarter carried is the one ending there (runbook 132).
- **October's month-end gauge review was due at the 31 Oct roll and nothing would have failed if it
  were skipped.** Recorded (2.89, the hold band, the reading published on 30 Oct) and a check now
  requires every month-end's review since the band began setting the budget (runbook 132).
- **The midterms would have read as past against Asia's 3 Nov session.** Added to the US catalyst
  clock (the audit already read them against the US session).
- **Five notes read the latest move beside an earlier date** - "on the 30th the KOSPI fell" over the
  latest change would have printed 3 Nov's −3.59% as Friday's. Each now reads its own day's field
  (`kospi_30oct_chg_pct`, `nasdaq_30oct_chg_pct`, `spx_30oct_chg_pct`, `psei_30oct_chg_pct`).
- **Brent's high across a roll** now names its contract ("on the December contract").
- **The Growth note typed the ISM figures**; it reads them from inputs.
- **I first set the VIX's 2 Nov close aside as disputed**, misreading a quote page's "close" field
  as the day's; Cboe's and Yahoo's own pages and CNBC's previous close agree on 21.15.

**Known for the next rolls:** Wednesday 4 Nov - FedWatch's 29 Oct read is at its five-day bound
(0 days left) and must be replaced; the peso, the Nikkei and the 2-, 10- and 30-year have one day
left (Thursday 5 Nov); the midterm results land; the VIX strip (20 Oct) is flagged overtaken and its
30-day window closes on 19 Nov; PortWatch publishes Tuesdays; Philippine October CPI (5 Nov) and US
October payrolls (6 Nov) follow. The trend window rolls to 31 Dec once Q4's returns are out.

**Harnesses:** engine **252/252**; audit **238 checks, 0 failures**; validator **15/15** locally
and on the live copy (published as version 88, its payload identical to the build); mutations
**40/40 caught** on the final payload, none missed or crashed.

Not personal financial advice.

## 2026-11-01 — v87: Sunday review - the Hormuz transit count refreshed on the day it expired, the 21 Oct review record retired before its clock failed, January Brent's prior confirmed; A, B and C unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Refreshed (two sources or more, or the series' own source):**
- **Hormuz vessel count**: IMF PortWatch's newest published day is 25 Oct, **2 transits** against
  the 85-a-day baseline (98% down; 4 on 18 Oct) (Straits Daily Brief, 29 and 31 Oct). The 18 Oct
  reading reached its two-cycle bound today. The queue off berth adds 139 (11 Oct) and 35 (29 Oct).
- **January Brent's 30 Oct settle**, $113.43 (+$2.63), now has two sources (Reuters via CNBC;
  Yahoo Finance's BZ=F, +2.37%) - the prior Monday's switch to January needs.

**Scored, all held:** no market has traded since Friday. The weekend's Hormuz reports are claims
on both sides (Iran's Revolutionary Guard: four tankers struck mines; US Central Command: the main
routes are clear and Iran's naval craft have left the Strait), so Geopolitics holds at 1.5 on the
volume rule. Gauge 2.29, regions 3.60 / 3.29 / 2.99 / 2.46, the drawdown gauge 2.89 (hold at 25%),
and **A, B and C are unchanged** (7.30%, 7.10%, 7.14%; −24.9% each).

**Not carried:** Korea's October exports (the headline growth is reported as 93.7% and as 76.1%,
and the "259.4%" chip figure in circulation is September's first twenty days); FactSet's 30 Oct
update (still one source); a 30 Oct-5 Nov 2025 Brent settle for the year-ago base (none found in
two sources); a 30 Oct FedWatch reading (none found).

**Errors found and fixed:**
- **A record nobody saw still had a clock.** Portfolio A's payload carried the 21 Oct review's own
  pick (its mix, 7.06% / −26.3%, pool of eleven) under a two-week check that would have failed on
  5 Nov. It described a search on the old −27.17% budget, its comment called Global Health Care "a
  fund this page does not model" (modelled since 22 Oct), and the page showed it only when A matched
  it, which A no longer does. **Retired** from the engine, the payload and the page; the audit's check
  of it now checks that it stays retired, and mutant m27 now restores the retired flag (runbook 127).
- **The Hormuz transit count expired today** (14 of 14 days); refreshed above. The days-left labels
  added in v86 made it visible in the review that had to act on it.
- **The vessel-count sentence was typed** ("4 transits on 18 Oct ... a 95% drop"); it now reads the
  count, its date, the baseline and the derived drop from their inputs.

**Known for the next rolls:** Monday 2 Nov - Brent's year-ago base must move to a 30 Oct-5 Nov 2025
settle, January becomes the front month (its prior is recorded), Manila is closed; Wednesday 4 Nov -
the 29 Oct FedWatch reading passes its five-day bound; the US midterms (3 Nov) pass as a catalyst;
Philippine October CPI (5 Nov) and US October payrolls (6 Nov) follow.

**Harnesses:** engine **248/248** (one fewer: the retired record's check); audit **428 checks, 0
failures, 0 warnings**; validator 26/26 on the live copy; mutations: m27 repointed at the retired
flag; 70 defined and listed, each dry-applied to the payload before the run. v87's own run, on a
frozen copy of the tree committed as d54f4e0, split across four workers: **70/70 caught on the
first pass**, no crashes - m27 caught by the new retirement check (recorded after that commit).

Not personal financial advice.

## 2026-10-31 — v86: weekend review - the 2-, 10- and 30-year's 30 Oct official closes, China's October PMIs, three fund holdings tables refreshed or withdrawn, an IMF check that would have failed falsely replaced; A, B and C unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Rolled (two sources or more):**
- **Treasuries, 30 Oct, official closes**: the 10-year **4.94%** (−4bp, as the tech sell-off sent
  money into bonds; WRE News; Credit Market Close); the 2-year **4.56%** (Forbes; Credit Market
  Close; FRED's T10Y2Y 0.38 = 4.94 − 4.56); the 30-year **5.31%** (Forbes; Trading Economics;
  CNBC's market close 5.315%).
- **China's official PMIs, October** (NBS, 31 Oct; Reuters via Nikkei Asia and Al Arabiya;
  Channel NewsAsia): manufacturing **49.3** from 50.1, a third contraction in four months;
  non-manufacturing **49.7** from 50.2. In the growth and Asia notes.
- **Holdings**: JEPQ's **30 September** top 10 (J.P. Morgan's factsheet; Schwab's table has the
  same top three at 2dp and the ten at 43.33%) - a different list from August, not the relabel
  rejected on 10 Oct; Fidelity Global Technology's 30 September sheet, the six legible leaders.

**Scored, all held:** Monetary 2.0 (yields lower, the December odds unchanged); Growth 4.0 (China's
contraction fits "not a turn in the cycle"); Asia's 3 / 5 / 10-year scores (one month's PMI against
record chip earnings). Gauge 2.29, regions 3.60 / 3.29 / 2.99 / 2.46, the drawdown gauge 2.89
(hold at 25%), and **A, B and C are unchanged** (7.30%, 7.10%, 7.14%; −24.9% each).

**Not carried:** FactSet's 30 Oct update (still in FactSet's own pages only); a FedWatch reading
for 30 Oct (none found); January Brent's 30 Oct settle ($113.43, one wire relayed); a later Kpler
week (one report); weekend Hormuz claims (no new confirmed event); a Trump remark that Iran wants
to talk (no dated second source). Blocked from this session, so read through search results only:
schroders.com, investing.com, atram.com.ph, uitf.com.ph, fidelityinternational.com,
english.news.cn and globaltimes.cn.

**Errors found and fixed:**
- **v85's own IMF check would have failed falsely in a late January.** Its 105-day age bound
  fails when an October edition passes 105 days with no newer one out - 112 days passed between
  the October 2023 and January 2024 editions. The engine and audit now read the IMF's calendar
  (January, April, July, October, and the day of the month each has been out by): once a month's
  window has closed, its edition must be the one carried (runbook 125).
- **Three fund holdings tables expired the morning after v85 shipped**: JEPQ, Global Technology and
  Global Health Care, all at 31 August, 61 days old at this review - though the engine's own comment
  of 23 Oct said "inside the 60-day bound until 30 Oct". JEPQ and Global Technology are refreshed to
  30 September; Global Health Care's partial is withdrawn, as no September table was reachable.
  Global Technology's August sector and country tables are dropped rather than shown beside
  September rows, and the page now shows its country line only when a dated one is carried
  (runbook 126).
- **The 2- and 30-year were one session from failing** the five-day bound (at 27 and 26 Oct):
  Monday's roll would have failed both the engine and the audit. Rolled to 30 Oct.
- **The freshness check misdescribed itself**: "within 60 days of the as-of date" while measuring
  to the review date, and printing no age. It now says "of the review" and prints the days left.
- **The rate sentence compared all three yields to the 10-year's intraday high** and typed both
  peak figures; it now names the 10-year and reads both peaks from their inputs.
- **A register row broke its table**: a quotation containing "|" split the 10-year row into extra
  cells, caught by the audit before publishing.
- **"December WTI" was typed**; it is now read from the contract, before December expires in November.

**Cleanup:** v85's backups and helper scripts removed; the page's Global Technology line, which
assumed a country table, now checks for one.

**Known for Monday's roll (2 Nov):** Brent's year-ago base (27 Oct 2025) falls outside its
three-day bound, and no 30 Oct-5 Nov 2025 settle has two sources yet; January becomes Brent's front
month (its 30 Oct prior is in one wire so far); Manila is closed for All Souls' Day.

**Harnesses:** engine **249/249** (one fewer: Global Health Care no longer carries a dated table);
audit **428 checks, 0 failures, 0 warnings**; validator 26/26 on the live copy; mutations: one added
(JEPQ's table back on its August date), 70 defined and listed, each dry-applied to the
payload before the run. v86's own run, on a frozen copy of the tree committed as b882421, split
across four workers: **70/70 caught on the first pass**, no crashes - the calendar-based IMF
check catching July's edition, and the audit's 60-day bound catching JEPQ's August date
(recorded after that commit).

Not personal financial advice.

## 2026-10-30 — v85: the 30 Oct session rolled - the S&P's worst day since June, Brent's December expiry at a six-month high, the VIX at 19.42; Michigan's final and the IMF's October outlook replace stale figures; A, B and C unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Rolled (two sources or more, each chained to its prior close):**
- **New York, 30 Oct** (AP via the Washington Times; ABC News; Stock Titan; CNBC): S&P 7,580.07
  (−140.32, −1.82%), its worst day since June and a third weekly loss; Nasdaq 25,437.00 (−747.72,
  −2.86%); Dow 51,770.31 (−572.25, −1.09%), as Intel had its worst day since 1974 on a weak forecast
  and Amazon's profit disappointed.
- **The VIX, 30 Oct**: 19.42 (+2.22, +12.91%), intraday high 23.93 past 16 Oct's 22.31, still under
  the long-run 19.5 at the close (Yahoo Finance; Cboe; Investrade). Investing.com's 18.97 is an
  earlier snapshot.
- **Brent, 30 Oct**: December's final settle $117.64 (+$2.76, carried in cents), the highest since
  the end of April (Reuters via the Korea Times and Rallies). January, front month from 2 Nov,
  settled $113.43 the same day - recorded for the roll.
- **WTI**: $104.12 on 30 Oct (+$2.12, +2.08%), which resolves 29 Oct at $102.00 (Investing.com's
  table), the print held in v84 against 102.20.
- **Manila, 30 Oct**: the peso 63.74, 11 centavos stronger (Tribune, BAP data; Philstar); the PSEi
  5,680.35 (−0.44%) on oil and fears of US strikes on Iran before the 2 Nov holiday (Inquirer;
  Tribune; Trading Economics). Both were held in v84 on one source each.
- **Hormuz**: the British military said a tanker caught fire after a small boat attached two
  explosives to it (Reuters) - an attack confirmed, beside the same day's mine claims that
  US Central Command called false.

**Scored, all held:** Volatility stays at 2.5 - the close is under the long run, and 2.5 is the
score the 23 Oct AI sell-off set; a spike that gave back most of its rise is a test, not a regime.
Geopolitics stays at 1.5 - one confirmed attack is not a closure, the last confirmed flows were near
14 mb/d, and 1.0 stays reserved for full closure with Brent above $130. Europe's 3-year score stays
at 3.75: the IMF's upgrade is too small to offset oil's new high. Gauge 2.29, regions 3.60 / 3.29 /
2.99 / 2.46, the drawdown gauge 2.89 (hold at 25%; the VIX guard clear at 19.42 against 19.5), and
**A, B and C are unchanged** (7.30%, 7.10%, 7.14%; −24.9% each).

**Not carried:** FactSet's 30 Oct update (blended growth 30.2%, all eleven sectors growing) - in
FactSet's own pages only, so the dated 23 Oct count stays; a Kpler week of lower Hormuz flows (CNBC
only) and October's average flow (sources differ); an official 30 Oct 10-year close (held at 29
Oct). cnbc.com and insight.factset.com cannot be fetched from this session, so their figures come
from search results.

**Errors found and fixed:**
- **Michigan's preliminary reading was quoted for a week after the final** - "46.3" in the US and
  growth notes, against the 48.0 final of 23 Oct (University of Michigan; Advisor Perspectives;
  CollisionWeek). The register's own row said "final on 23 Oct". The engine and audit now fail a
  first read older than two weeks (runbook 122).
- **The IMF's July euro-area growth (0.9%) stood for 17 days after the October WEO (1.1%, 13 Oct)**,
  in the Europe note - typed there, not read from the input - and the Report. The edition-age bound
  (120 days) was wider than the quarterly cycle it guards; it is now 105 days in the engine and the
  audit (runbook 123). The October WEO, which the 3-year growth path has quoted since v71, was not in
  the source list; it is now. Two register rows still read July; one is updated, one retired.
- **Two notes would have put Brent "below" a high it had just passed** ("$117.64 ... below the $116.72
  of the 23rd"): a helper now words both cases, as the page already did, and the audit fails the
  phrase (runbook 124). Caught in the rewrite, before publishing.
- **Context typed into notes went stale on the roll**: "its first fall in four sessions", "no later
  week has been published" (a later Kpler week was reported on the 30th) and "mines claimed are not
  mines confirmed" (an attack was confirmed). Each rewritten from the session's own evidence.
- **The peso's run miscounted in the draft** ("a second straight gain"; 28, 29 and 30 Oct were all
  gains). Caught before publishing.
- **A source listed twice** (Yahoo's VIX quote page), caught by the audit and merged into one entry.

**Cleanup:** five inputs nothing read are gone - the July update's global and emerging-market
figures (`imf_global_2026`, `imf_global_2027`, `imf_emde_2026`) and Michigan's preliminary five-year
expectations (`us_umich_infl_5y`, `_prev`), never re-read against the final; one register row
retired; a comment orphaned by an earlier removal deleted.

**Harnesses:** engine **250/250**; audit **429 checks, 0 failures, 0 warnings**; validator 26/26 on
the live copy; mutations: three added (a first read kept past its final; July's IMF edition back;
Brent "below" a high it reached), 69 defined and listed, each dry-applied to the payload
before the run. v85's own run, on a frozen copy of the tree taken before two wording fixes (the
geopolitics lead and an engine comment, which no mutant touches), split across four workers:
**68/69 caught on the first pass. The miss was the new Brent check's own mutant (m72)**: its
pattern stopped at any full stop, so the decimal point in "up $2.76" ended the match before it
reached "below the $117.64". A decimal point is no longer read as a sentence end; m72 re-run on
the fixed audit: caught. **69/69** (recorded after the v85 commit).

Not personal financial advice.

## 2026-10-30 — v84: rolled to 30 Oct - US GDP, September PCE, the ECB's and BoJ's holds, the Alphabet sell-off, Hormuz mine claims; a wrong "verified" Tokyo close recorded; notes shortened; A, B and C unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Make the page concise. Do house cleanup."

**Rolled (two sources or more, each chained to its prior close):**
- **New York, 29 Oct** (AP via WTOP and KVUE; TheStreet): S&P 7,720.39 (−23.59, −0.30%), its
  first fall in four sessions; Nasdaq 26,184.72 (−365.13, −1.38%); Dow 52,342.56 (−132.54, −0.25%),
  as Alphabet's quarter (a revenue miss and negative free cash flow on its AI spending) took the
  largest one-day bite out of its market value on record.
- **The VIX, 29 Oct**: 17.20 (+0.29, +1.71%) (AD HOC News; Investing.com; PC Thematic; CappNotes).
- **The 10-year**: 5.05% on 28 Oct (+6bp, held in v83 on market quotes alone) and **4.98% on 29 Oct**
  (−7bp) on the par curve (Forbes' Treasury-rates page; JOLT Journal).
- **Brent, 29 Oct**: $114.88 for December, down 44 cents (CNBC), which Reuters' next-morning quote
  (+$1.20 to $116.08, via Gulf Today) lands on. Carried as a move in cents (below).
- **FedWatch**: a December hike at 79.6% on 29 Oct (Fox Business; IBTimes), from 85% on the 28th.
- **Seoul**: 5,937.66 on 29 Oct (−1.24%) and **5,730.74 on 30 Oct (−3.48%)**, a sell-side sidecar
  on the AI-spending scare (Seoul Economic Daily; Korea Times; SBS).
- **Tokyo**: **64,659.47 on 29 Oct (+1.10%)** (Nikkei Indexes; FRED; News on Japan) and **63,290.11
  on 30 Oct (−2.12%)** (Japan Daily Sun; News on Japan) after the BoJ held.
- **Manila, 29 Oct**: the peso 63.85, 17.5 centavos stronger (BusinessWorld; GMA; Philstar); the
  PSEi 5,705.58 (+0.92%) (Inquirer; BusinessWorld).
- **Releases and decisions**: US third-quarter GDP +3.4% at an annual rate against 3.1% expected
  (BEA); September PCE prices +0.5% and 3.6% y/y, core +0.3% and 3.1%, the saving rate 3.8% (BEA;
  Xinhua); the ECB held at 2.50% and Lagarde will leave early, in February; the BoJ held at 1.25%,
  8–1, with a hike flagged for December. On 30 Oct Iran claimed tankers had struck mines in Hormuz;
  US Central Command called it false (CNBC; AP; Gulf News).

**Scored, all held:** every driver and region keeps its score - the GDP beat rests on inventories
with real spending flat; core PCE is firming within the December-hike path already scored; the mine
claims are unconfirmed and 1.0 stays reserved for full closure. Gauge 2.29, regions 3.60 / 3.29 /
2.99 / 2.46, the drawdown gauge 2.89 (hold at 25%), and **A, B and C are unchanged** (7.30%, 7.10%,
7.14%). The held-out runs were re-run on the 30 Oct inputs and came back identical.

**Not carried:** WTI's 29 Oct settle (102.00 and 102.20 disagree; held at 28 Oct); the 2-year and
30-year for 28-29 Oct (no exact official print found); Manila's 30 Oct closes (one source each).
cnbc.com, financefeeds.com and gulftoday.ae cannot be fetched from this session, so their figures
come from search results.

**Errors found and fixed:**
- **v83 recorded a wrong Tokyo close as "verified, not carried"**: 64,594.00 (+639.81, Reuters via
  Investing.com; Trading Economics 64,595) for 29 Oct. The index provider's close is 64,659.47
  (+705.28). Both press figures chained from the 28 Oct close, so the chain proved only the
  arithmetic, not the timing (runbook 119). It never reached the page.
- **A move reported in cents would have been typed as a percentage no source printed** (−0.38%).
  Brent now carries cents-reported moves as cents, and the engine and audit check each to the cent.
- **The fault-injection harness would have crashed on this roll**: mutant m66 typed "on 28 Oct", the
  date the note it mutates had just rolled past. It now derives the day from the data (runbook 120).
- **A note's phrasing was read as data**: "the BoJ at 1.25% on the 30th" in the monetary note was
  parsed by the 10-year check as a 10-year close on the 30th; the 2- and 30-year quotes too. They
  now carry their dates in parentheses (runbook 121).
- **A malformed sign in three new strings** ("week - +75.1%" and two source titles), caught by the
  page validator before publishing.

**Concise and cleanup:** every driver and region note rewritten around the week's evidence, with
each date taken from its value's own date; the market detail of 22-27 Oct is gone from the notes,
and with it **24 inputs nothing read any more** (each confirmed unread by the engine and the page,
then removed); the Report's Hormuz what-if loses its second set of flow figures. Words shown by
default: 6,462 → **6,365**.

**Harnesses:** engine **249/249**; audit **425 checks, 0 failures, 0 warnings**; validator 26/26 on
the live copy; mutations: two added (a Brent cents move a cent off; the Nikkei's prior back on the
pre-close print). v84's own run, on a frozen copy of the tree committed as a30f1e7: **66/66 caught**,
every defined mutant listed and each one dry-applied to the payload before the run (recorded after
that commit).

Not personal financial advice.

## 2026-10-29 — v83: review of v82; the VIX rolled to 28 Oct; a close quoted a day early since v79; C carried into three more passages; the page shorter; A, B and C unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Make the page concise. Do house cleanup."

**Rolled (two sources or more):** the VIX's 28 Oct close, **16.91**, −0.61 (−3.48%), as the Fed held
(Cboe's spot; Yahoo Finance; CNBC, prior 17.52; PC Thematic). 17.52 − 0.61 = 16.91. One recap's
16.83 is kept as disputed; Investing.com's 17.32 and Bloomberg's 17.41 were intraday. The VIX
guard stays clear (16.91 against 19.5) and the gauge stays at 2.89; no weight, CAGR or drawdown moved.

**Verified, not carried:** Tokyo's 29 Oct close, 64,594.00 (+639.81, +1.00%; Reuters via
Investing.com; Trading Economics 64,595), and Seoul's, 5,937.66 (−74.78, −1.24%; Seoul Economic
Daily; SBS), both chaining from the carried 28 Oct closes. The data date stays at 28 Oct: Manila's
29 Oct closes were not yet published, and moving it would mark the 29 Oct ECB decision and US GDP
release as past. **Not rolled:** the 10-year's 28 Oct official close (the Treasury curve and FRED
cannot be reached from this session; Investing.com has 5.015, CNBC 5.02 intraday); the December
odds, which ran from 78.4% to 85.7% across same-day sources (85% on 28 Oct is kept).
**Fees:** no ATRAM fee change found; GCash's undated 1.15% for Global Technology is the fee before
the 14 Sep repricing the fund note records.

**Errors found and fixed:**
- **The S&P's 28 Oct close was quoted "on the 27th" (v79-v82).** The valuation note typed the
  ordinal beside a level that rolled. The day now comes from the equity date, and the engine and
  the audit each check that every daily close quoted beside a date names its own day (runbook 117).
- **Three passages still read A and B only after v82 restored C:** the Report's Asia what-if
  ("Neither A nor B holds it", and no word that C moves without the re-rating credit, to 7.12%),
  the market-trend note, and the Volatility tab's portfolio k line. Each now carries C.
- **"Two portfolios, head to head"** and a head-to-head note that left C out: now three.
- **A page-script error in this pass's own first edit** (a second `moves` in one scope) blanked
  the Report until the console check caught it; renamed before anything else ran.
- **The VIX could be published a session behind its own series and the audit would pass it.** The
  audit now requires the latest and prior closes to be the series' last two points, as it already
  did for Brent (runbook 118).

**Concise:** the Portfolios note drops the own-horizon figures the donuts, lede and table already
give; the Report's conclusion drops the lede's; a what-if mix already spelled out is not spelled out
again; the step-down sentence on the Budget tab says "per point of drawdown" once, not three times;
the versus note loses its repeat of the table note. Words shown by default: **6,569 → 6,462**, with C
in three more places.

**House cleanup:** two unused page helpers removed; the audit's two standing warnings (Fidelity's
0.89% I-Acc and Allianz's 1.95% AT class charges, typed in fee notes) cleared by giving each figure
an input; the "two calmer sessions before the Fed" line now reads three, around the hold.

**Harnesses:** engine **248/248**; audit **423 checks, 0 failures, 0 warnings** (the first run
without a standing warning since they appeared); validator **26/26** on the live copy; mutations:
two added (a close quoted on the wrong day; the VIX a session behind its series - the second
MISSED until the audit's series check was added). v83's own run, on a frozen copy of the tree
committed as 692a0f6: **64/64 caught**, every defined mutant listed (recorded after that commit).

Not personal financial advice.

## 2026-10-29 — v82: Portfolio C restored - Nasdaq Equity Income at 50%, the rest by the one rule on the 3/5/10-year view, inside the band budget; A and B unchanged

At the owner's instruction: "Make portfolio C with 50% atram nasdaq equity income allocation based
on 3, 5, 10yrs volatility, market trend, macroeconomic sentiments and regional rankings deep
analysis from the 22 atram lists. Use budget drawdown band for portfolio C."

**C (engine `portfolio_c`, retired in v76):** B's rule (maximum growth), B's inputs - the four
analyses read at 3, 5 and 10 years and weighted 30 / 20 / 50 (`net_macro`) - and the band's budget
(25% now), with ATRAM Nasdaq Equity Income held at exactly 50%. The pin is the one fund exempt from
the 35% cap; it counts against the five-fund limit, and the 5% cash floor holds. The rest is chosen
over the other ten confirmed-fee funds of the 22-fund list: 8,289 pinned mixes, 3,551 inside the
budget, one at the highest CAGR. **5% Peso Money Market, 50% Nasdaq Equity Income, 15% Global
Health Care, 25% Global Infra Equity, 5% Asian Multi-Asset Income: 7.14% / −24.9%** (vol 12.85%,
ret/DD 0.287; 10-year view 7.32% / −24.8%; drawdown coefficient 1.65, so (1.65 × 12.85 − 0.5 ×
7.14) × √2 = 24.9).
- **Against B on the same view and budget it returns 0.04pp a year more at the same printed
  drawdown.** That is the cap, not skill: B may not hold more than 35% of any fund, and the drawdown
  model prices volatility and tail shape, not one manager holding half the money. The page and the
  report say so; the report's one-line recommendation stays B.
- **Budget steps:** 24% 7.03 / −23.7 (Asian Multi-Asset Income up to 15%), 26% 7.21 / −25.7, 27%
  7.30 / −26.9. **What-ifs:** its weights hold under flat vol (7.15), neutral drags (7.20), no trend
  (7.16), the alternative trend and the Asia fee stress (7.14); with no Asia re-rating it swaps
  Asian Multi-Asset Income for 10% Global Allocation and 5pp less Infra (7.12). **Stresses:** Hormuz
  3.97 / −45.1, hawkish 5.08 / −35.4, AI capex 5.14 / −39.8, disinflation 9.10 / −17.6.
- **Held-out funds, re-run for C** (`model/heldout_sens.py`): US Equity Opportunity takes none of C
  at 1.20% or 1.50%; Global Bond Income 25% at its target's 0.69% institutional charge, none at the
  1.59% retail; Global Allocation at 1.50% none of A, B or C; Asian Multi-Asset Income at the
  disputed 1.50% keeps C's 5%. The run date (29 Oct) is checked to sit between the data date and the
  review date, which moves to 29 Oct.
- **A and B do not move:** C's pinned search is separate, and nothing in A's or B's reads it.

**Page:** a third donut, centred beneath A and B; C's column in the who-holds-what, head-to-head,
lens, budget-step, stress (now CAGR over drawdown, so three portfolios fit a phone) and peso tables;
C on the frontier (0.04pp above the line it is not drawn from, and the page says why); every
what-if, the cash line, the held-out note and each fund's weight line name C.

**Errors found and fixed:**
- **A's "macro-adjusted" lens row repeated its 10-year view (v80-v81).** The lens table read each
  portfolio's own headline, which for A has been the 10-year view since v80, so A showed 7.30% twice
  and never its 3/5/10-year 7.11%. It now reads each column by name, labelled "3/5/10-year view",
  and the validator checks every lens row against its column (new row 11b; it fails on v81's page).
- **"10Y view" beside "3/5/10-year view"** survived in that table's labels: now "10-year view".
- **The Global Allocation fee note said "A and B are unchanged, as neither holds it"** - true of C
  too, so it now names all three; the engine's check that the note stays true already covered C.
- **Ties printed three times** ("A and B and C, −24.9% and −24.9% and −24.9%"): a shared value now
  prints once ("A, B and C, all −24.9%").
- **The mutation run reported "all caught" with four C mutants missing.** The edit that listed them
  was blocked along with an unrelated command, so 58 of 62 ran. The harness now refuses to run
  unless every defined mutant is listed, and prints the count (runbook 116).

**Harnesses:** engine **247/247**; audit **420 checks, 0 failures** (2 standing warnings) - it
re-derives C's pinned search with its own depth-first walk (the pin held, the cap waived for it
alone), C's pick, band and feasible count, every C what-if and budget step, C's coefficient,
CAGR/vol/drawdown on all three columns, its budget flag on both routes, and the README and CLAIMS C
rows; validator **26 rows** (row 1 passes on the live copy); mutations: three "C stays retired"
mutants become C faults (the pin slipping to 45%, a C step's mix typed, a C what-if typed as B's),
plus C on A's column, its pinned search size, its grind-on row on the wrong view and its flag
flipped - **62/62 caught** on a frozen copy.

Not personal financial advice.

## 2026-10-28 — v81: review of v80; Brent and WTI rolled to 28 Oct; the claim register's tables repaired; A and B unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Rolled (two sources each):** Brent's 28 Oct December settle **$115.32**, +$1.44 (+1.26%; reported
+1.3%) and WTI's **$102.78**, +$2.88 (+2.88%; reported +2.9%), on the report that the US told Gulf
states to prepare for strikes on Iran after the midterms (CNBC; Rigzone - held in v79-v80 on CNBC
alone). Both chain to the cent within the December contract; Brent's expires on the 30th. Brent is
now +75.74% on a year, +6.0% on the week and 1.20% below its 23 Oct high. The drivers hold; no fund
forecast, weight, CAGR or drawdown moved.

**Not rolled:** the VIX's 28 Oct close (the "17.52" some pages show is the 27th's; the intraday prints
run 16.88-17.32); the 10-year's 28 Oct official close (not yet published; it traded near 5.03%).

**Errors found and fixed:**
- **Twenty-six CLAIMS rows sat under the wrong header.** The portfolio, gauge and fund-list rows had
  five cells under the three-column "Modelled assumptions" table, so the rendered register dropped
  their Kind, Source and Last-verified columns. They now have their own table ("Portfolios, budget
  and fund list"), the two assumption rows that followed them went back to theirs, and the audit
  requires every row to match its header's cell count - it fails on the v80 register (runbook 114).
- **A CLAIMS row given an extra cell while writing this roll** (Brent y/y) - the same slip as v77's
  budget row, which the new check now catches.
- **The December odds printed "85.0%"**, a decimal none of the sources gave ("85%"): carried at
  their precision, with the date-beside-the-odds check matching whole tokens so "85%" no longer
  collides with figures like "18.85%".
- **"10Y view" beside "3/5/10-year view"** in the labels v80 added: now "10-year view" throughout.

**Re-verified, unchanged:** A 7.30% / −24.9% on its 10-year view and B 7.10% / −24.9% on the
3/5/10-year view, re-derived independently by the audit over all 322,725 mixes; each drawdown
re-derived by hand from the published k, volatility and CAGR (A: (1.666 × 12.75 − 0.5 × 7.30) ×
√2 = 24.9; B: (1.658 × 12.75 − 0.5 × 7.10) × √2 = 24.9); every fund forecast, fee and what-if; the
gauge (2.89, hold at 25%).

**Mutations:** v79's run finished **56/56 caught**, v80's **58/58**, and v81's own run, on a frozen copy of commit e4be871, **58/58** (recorded after that commit). No mutant has been missed since the frozen-copy runs began in v76.

**Docs:** README (data dates), CLAIMS (Brent, WTI, Brent y/y, the 28 Oct session, next-move odds, the
new table), runbook lesson 114.

**Checks:** engine 241/241; independent audit 410/410 (2 standing warnings, both fund fee notes);
page validator 25/25 on the published copy (version 81, payload identical to `model/data.json`).

## 2026-10-28 — v80: each portfolio shown on its own horizon - A on 10 years, B on 3, 5 and 10; A and B unchanged

At the owner's instruction: "Update portfolio A to 10yrs horizon and portfolio B to 3, 5, 10yrs
horizons", then "Update portfolio A based on 10yrs volatility, market trend, macroeconomic
sentiments and regional rankings deep analysis from the 22 atram lists. Update portfolio B based
on 3, 5, 10yrs ... from the 22 atram lists." It followed the question of why the donut gave A
7.11% and B 7.10%.

**The selection already did this; the display did not.** Since v68 A has been chosen on the four
analyses read at 10 years (`net_10y`) and since v71 B on all four at 3, 5 and 10 years weighted
30 / 20 / 50 (`net_macro`), over the eleven funds of the 22-fund list whose fees are confirmed. But
the page showed A on B's 3/5/10-year view - 7.11% / −25.0% at the centre of a donut headed "10-year
view" - so the two could be compared on one basis. **From v80 every headline shows each portfolio on
its own horizon**: A **7.30% / −24.9%** on the 10-year view, B **7.10% / −24.9%** on the 3/5/10-year
view, both inside the 25% budget there. The like-for-like figures stay, labelled: on the 3/5/10-year
view A is 7.11% / −25.0% (just past the budget before rounding, which is why B cannot hold A's mix);
on the 10-year view B is 7.26% / −24.8%.

**What each analysis adds, on each portfolio's own horizon** (net CAGR after all fees, in pp):

| | Strategic | Regional | Volatility | Rates & energy (macro) | Trend | Net |
|---|---|---|---|---|---|---|
| A, 10-year | 7.09 | +0.22 | 0.00 | 0.00 | 0.00 | **7.30** |
| B, 3/5/10-year | 7.07 | +0.11 | −0.01 | −0.05 | −0.01 | **7.10** |

At 10 years the macro drivers are neutral (the base returns carry the average cycle), the volatility
curve's years 6-10 sit at the long-run 19.5, and the trend's momentum and reversal evidence does not
reach past year five - so the regional ranking is the analysis that moves A, by construction, not by
omission. B reads all four, the drags of the near years included.

**Changed:**
- Engine: A's stress table, the Budget tab's steps and A's what-ifs are measured on its 10-year view
  (new 10-year what-if columns; four of the six leave A unchanged there, since that view carries no
  volatility, rates, energy or trend tilt; removing the Asia re-rating credit takes it to 7.21%
  through Asian Multi-Asset Income's equity half). A check pins the step in force and the what-ifs to
  each portfolio's own horizon.
- Page: the donuts, the head-to-head table (with "Both on the 3/5/10-year view" and "Both on the 10Y
  view" rows), "Who wins where", the ₱1M table, the stress table, the Portfolios note, the Report's
  lede, conclusion and what-ifs, the trend note and the Budget step note.
- Audit: the grind-on row, the budget steps and A's what-ifs re-derived on A's own view (the what-ifs
  from the published 10-year tilts); a new check on the step in force; README's table on own horizons.
- Validator row 11: the head-to-head table and the donut centres carry each portfolio's own figures.
- README and CLAIMS on own horizons (A's worst case on ₱1M is ₱751,000 on its view).

**Not changed:** the rule, the budget, the 28 Oct data, A's and B's weights. Brent's, WTI's and the
VIX's 28 Oct closes still have one source each and stay at 27 Oct.

**Checks:** engine 241/241; independent audit 408/408 (2 standing warnings, both fund fee notes);
page validator 25/25 on the published copy (version 80, payload identical to `model/data.json`);
mutations: 58 on a frozen copy, the two new ones (A's grind-on row back on B's view; the step in
force showing A on B's view) caught in a quick run - the full count, and v79's, follow in the next.

## 2026-10-28 — v79: the Fed held; rolled to the 28 Oct US close; review; the page made concise; A and B unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Make the page concise. Do house cleanup."

**The Fed held at 3.75–4.00% on 28 Oct, 10–2**, Governor Cook and Cleveland's Hammack
preferring a 25bp hike, the statement calling inflation elevated (the Fed's statement; CNBC; Fox
Business). It was priced - 92.8% for a hold on the eve - so the monetary driver holds at 2.0. The
**October odds are retired with the meeting**, as September's were on 17 Sep: no October-odds
input is left, the next move is December's - **85.0%** for a hike by 9 Dec on 28 Oct (ABC News and
Kiplinger citing FedWatch), from 79.7% on the 26th - and the FOMC leaves the pending catalysts.

**Rolled (two sources each):**
- US equities, 28 Oct: S&P **7,743.98** (+21.38, +0.28%), Nasdaq **26,549.85** (+72.04, +0.27%), Dow
  **52,475.10** (+97.53, +0.19%), a third straight gain (CNBC; AP via KRMG; Brownfield for the Dow).
  All three chain to the cent, on points and on percent.
- The 10-year's 27 Oct official close **4.99%** (−1bp; Forbes, StockMarketWatch) and the 2-year's
  **4.70%** (StockMarketWatch; FRED's T10Y2Y 0.29 = 4.99 − 4.70).
- Geopolitics, 28 Oct: the US reportedly told Gulf states to be ready for a short, intense campaign
  against Iran after the 3 Nov midterms (the Wall Street Journal via CNBC; The Hill; The National).
  The driver holds at 1.5, already the stress case's floor; the midterms catalyst says so.

**Not rolled, one source each so far:** Brent's and WTI's 28 Oct settles (CNBC: $115.32, +1.3%;
$102.78, +2.9%), the VIX's 28 Oct close, the 30-year's 27 Oct 5.30%. They stay at 27 Oct (26 Oct
for the 30-year).

**Errors found and fixed:**
- **The Report's setup read a field the roll retired.** It would have said "FedWatch had an October
  hike at undefined% on Invalid Date"; it now states the decision, the vote and December's odds. No
  harness caught it: the engine checks MACRO, and the page reads the payload by name. The audit now
  requires every macro field the page script reads to exist in the payload (it fails on the v78
  page against the v79 payload, as it should) - runbook 112.
- **The fee note said the Money Market's fee was "raised to 0.58% from 0.71% on Invalid Date"** -
  live since the fee changes were grouped on 22 Oct. The 0.71% was a superseded KIIDS, so the fee was
  corrected down, not raised, and the correction has no date. The verb and the date now come from
  the data. The validator's malformed-text scan knew NaN and undefined but not "Invalid Date"; it
  does now.
- **A crashed audit was scored as a missed mutant.** Removing a field the audit read raised a
  KeyError, and the harness counts only [FAIL] lines. The check now reports the missing field, and
  the harness counts a crash as caught and says so (runbook 113).
- **Stale timing prose**: "nothing new from the Fed before Wednesday's decision", "the FOMC decides on
  28 Oct", "on the eve of the Fed's decision" and the US note's October odds, all now past tense or
  gone. An orphaned input (`ust_10y_mkt_23oct`, its one reader trimmed) and a duplicate source URL
  (Forbes' Treasury page, already listed) were removed.

**Checked and left, with the evidence recorded:** Global Consumer Trends' expected drawdown of −79.8%
- the deepest on the sheet - comes from an assumed volatility beta of 1.75 (33.3% volatility) and a
tail factor of 1.80. The evidence brackets it rather than settling it: the India-listed feeder of
the same strategy shows a 3-year standard deviation of 28.0% on one source and 37.8% on another, and
a worst fall of 51–53% (2022: −44.6%). Neither portfolio holds the fund, and at any of these
volatilities its drawdown keeps it out, so the assumption stays, flagged. The tab bar's sixth tab was
checked at 360, 393 and 412px wide - it fits; a screenshot's crop had suggested otherwise.

**Concise (owner: "Make the page concise"):** about 7% fewer words on screen (6,575 → 6,111) with
nothing removed that a figure depends on. Each fund slide folds its stated target behind its one-line
net figure; the trend's two disputed inputs move into "How the trend is scored"; the Portfolios lede,
the driver-path note, the trend lede, the Budget tab's reading, step and lede notes, the frontier
paragraph, the cash and Hormuz items and the geopolitics note are tightened.

**Re-verified, unchanged:** A (5 / 35 / 10 Tech / 30 Infra / 20 AMI: 7.30% / −24.9% on its 10-year
view) and B (10 / 35 / 5 Tech / 20 Health / 30 Infra: 7.10% / −24.9% on the 3/5/10-year view),
re-derived independently by the audit over all 322,725 mixes; every fund forecast, fee, drawdown and
what-if; the gauge (2.89, hold at 25%). Against v78's payload only market data, the Fed fields and
prose differ.

**Docs:** README (data dates), CLAIMS (Fed funds, next-move odds, the 28 Oct session, 10-year,
2-year, 30-year), runbook lessons 112–113.

**Checks:** engine 240/240; independent audit 407/407 (2 standing warnings, both fund fee notes);
page validator 25/25 on the published copy (version 79, payload identical to `model/data.json`);
mutations: 56 mutants on a frozen copy, the two new ones (October's odds back; a field the page reads
missing) caught in a quick run - the full count follows in the next.

## 2026-10-28 — v78: review of v76–v77; the Nikkei corrected and rolled to 28 Oct, WTI to 27 Oct; A and B unchanged

At the owner's instruction: "Run debugging. Run code review. Run sanity check. Hunt and search
for any errors to record and rectify it. ... Do house cleanup."

**Errors found and fixed:**
- **The Nikkei's 27 Oct close was carried five hundredths low** in v76–v77: 63,268.32
  (+1,078.67, from one source) for 63,268.37 (+1,078.72; Yahoo historical, AD HOC News). The
  only chain on it was the percent's, whose bound - half a unit of the published 2dp - is about
  3 index points, so it passed. The next session caught it: 685.82 points onto 63,268.32 gives
  63,954.14, the one 28 Oct print no second source repeats, while 63,268.37 gives the 63,954.19
  that three do. The S&P, the Nasdaq and the Nikkei now carry their points and chain on them to
  the cent, as the KOSPI, the PSEi and the Dow already did (three engine checks; the audit's
  index chains; runbook 111).
- **The Budget tab broke at its own end steps.** At a 27% budget the step note read the step
  above, which does not exist (`AL[undefined]`, a TypeError that stops the rest of the tab);
  at 24% the "Going down" sentence divided 0 by 0. Neither is live - the band holds at 25% -
  but both are states the band can reach. The note now takes the step below when there is
  none above; the reasoning prices the step into 24% from the one above when the budget is
  already 24%; a step that removes no drawdown says so. Tested by rendering the tab at 24%,
  26% and 27%.
- **A number word past twelve printed "undefined".** Counts read `WN[n]`, and only one call had
  a fallback; one helper (`wn`) now falls back to the numeral everywhere, the Funds tab header
  included. Latent: every count today is twelve or under (eleven funds; two mixes at B's CAGR).
- **A check's name claimed a comparison its body never made**: "the review's two picks order
  as their rules say: A the higher base case, the best-worst-case pick the better worst case",
  from the D era. The body tests that the 22-fund review record holds together; the name now
  says so (runbook 110).
- **The monetary driver's note typed the 2-year and 30-year** (4.69%, 5.33%); the audit's
  untraced-number check caught them on the roll, and they now read the inputs.
- **Stale comments and names**: Portfolio A "fixed like D"; "A, B and C moved to one rule ...
  now five" (eleven); "the lens verdict, A against D"; "FIVE FUNDS ON THIS TAB" (eleven, five
  with page roles); B's weight on the fund slides named `wD`.

**Rolled (two sources each):**
- WTI: 27 Oct December settle **$99.90**, −$1.86 (−1.83%) off $101.76 (DTN; CNBC) - resolves
  the dispute held in v76–v77.
- Nikkei: 28 Oct **63,954.19**, +685.82 (+1.08%), Kioxia leading chips after SK hynix's quarter
  (Jiji; AD HOC News; Il Sole 24 Ore).
- Treasury par curve, 26 Oct: 2-year **4.68%** (−1bp), 30-year **5.31%** (−2bp)
  (StockMarketWatch; Forbes) - both had reached their five-day bound.

**Not rolled:** the 10-year's 27 Oct official close (the H.15 table runs to the 26th; market
close 4.993%); the VIX futures strip (no full later strip found); the FOMC decides at 2pm ET
today, after this as-of.

**Re-verified, unchanged:** fund fees (GCash's 1.15% for Global Technology is the fee before
14 Sep, already recorded as raised to 1.50%; the Money Market's 0.58% KIIDS basis against its
0.50% listing); the net 10-year CAGR and drawdown of A (7.30% / −24.9% on its 10-year view)
and B (7.10% / −24.9% on the 3/5/10-year view); the macro, volatility, trend and regional
readings at 3, 5 and 10 years; the gauge (2.89, hold at 25%); and the picks, re-derived
independently by the audit over all 322,725 mixes. Against v77's payload only market data and
prose differ - no fund forecast, weight, CAGR or drawdown moved, so the held-out what-ifs stand.

**Mutations:** v76's run finished **49/49 caught**, v77's **52/52**. v78 adds two - the
Nikkei's prior close 0.05 low, the S&P's points 0.05 off - and its full run, on a frozen copy
of commit 6c7dacd, finished **54/54 caught** (recorded after that commit). Every run since v76
has been on a frozen copy, so no count reads files that changed under it.

**Docs:** README (data dates), CLAIMS (2-year, 30-year, WTI, Nikkei), runbook lesson 111.

**Checks:** engine 239/239; independent audit 406/406 (2 standing warnings, both fund fee
notes); page validator 25/25 on the published copy (version 78, payload identical to
`model/data.json`).

## 2026-10-28 — v77: maximum growth for A and B inside the band's drawdown budget

At the owner's instruction: "Do the best and recommended approach to reach maximum growth
10yrs cagr minus fund fees forecasts to portfolio A and B. Use the budget drawdown band to
portfolio A and B." No market input changed: the data are v76's (28 Oct).

**The rule: maximum growth.** Since 2026-10-07 the rule took the best net CAGR inside the
budget, then the lowest drawdown within 0.05pp of it - a return gain below the model's
precision was not worth more drawdown. With the drawdown now held by the band's budget, it
takes the **highest net CAGR after all fund fees** whose drawdown is inside the budget as
computed and as shown; a shallower drawdown decides only between mixes that print the same
CAGR (`PIN_TIE_PP` 0.05 → 0).

| | v76 | v77, maximum growth | Change |
|---|---|---|---|
| A (10-year view) | 5 / 30 / 15 Tech / 20 Infra / 30 AMI: 7.26% / −24.5% | 5 / 35 / 10 Tech / 30 Infra / 20 AMI: 7.30% / −24.9% | +0.04pp a year for 0.4pp more drawdown |
| B (3/5/10-year view) | 5 / 35 / 10 Tech / 25 Infra / 25 AMI: 7.05% / −24.3% | 10 / 35 / 5 Tech / 20 Health / 30 Infra: 7.10% / −24.9% | +0.05pp for 0.6pp more drawdown |

(Money market / Nasdaq Equity Income first. A's figures are on its own 10-year view, B's on
the 3/5/10-year view.) Both sit inside the 25% budget. If Hormuz closes outright, A's modelled
fall deepens to −45.5% (from −45.0%) and B's to −44.9% (from −44.3%); the worst case on ₱1M
is ₱750,000 for A and ₱751,000 for B. The gain is the size of the tolerance it replaces - at
the edge of what the model can tell apart - and the page says so.

**The budget: the band's.** The gauge is now computed before the search, and `DD_CAP` is its
recommended step from the owner's 25% base (`dd_budget.source` "band", `base` 25). It reads
2.89 - hold at 25% - so the budget is 25% today. It leaves the base only when two month-end
reviews in a row read another band and, for a raise, both risk guards are clear (Geopolitics
is 1.5, under its 2.0 floor). The gauge's steps are now every band but the one in force, so a
step re-chooses A and B by the same rule.

**Re-run under the new rule (the held-out what-ifs record their budget and rule):** US Equity
Opportunity 20 / 20 at 1.20% and 15 / none at 1.50%; Global Bond Income 35 / 35 at the
institutional charge and 25 / 20 at the retail one; Global Allocation at 1.50% still in
neither. **The Asian Multi-Asset Income fee dispute now decides B's Asia sleeve:** at the 1.20%
in its October 2025 KIID, A would hold 35% of it and B 30%, against 20% and none at the carried
1.50%. That is now on the page, in the fund's fee note, and checked against the run.

**Errors found and fixed:**
- **A's budget flag read the printed drawdown alone.** On the 3/5/10-year view A prints −25.0%
  against the 25% budget and sits 0.0035pp past it before rounding, so the flag said inside
  while the search - which requires both routes (runbook 27) - treated A as outside on that
  view. That is why B, chosen on that view, returns 0.01pp less than A there. `in_budget` now
  uses both routes, in the engine and the audit, and the page says why A is outside on that
  view though inside on its own (runbook 110).
- **The "no pick exceeds the budget on the column it was chosen on" check read A on the
  long-run column** (`net_base`), A's column before v68, not the 10-year view it has been chosen
  on since. It passed only because the long-run drawdown is the deeper of the two. It reads
  `net_10y`.
- **The Budget tab said the 27% step "returns the portfolios held before"** - true of the old
  rule's 27% picks (v74's), false under maximum growth. The sentence is gone.
- **Validator row 16 assumed A sits inside the budget on B's view**; it now requires B to beat
  A there only when A is inside, and A to be inside on its own view. (Row 25 also read the old
  "Recommended budget" phrase.)

**Docs:** README (table, rule, budget, the fee dispute), CLAIMS (A, B, selection rule, budget,
gauge, worst case, drawdown k, held-out and Asian Multi-Asset Income rows), runbook (step 2's
rule and budget, step 2c, lesson 110).

**Not changed:** the 28 Oct data; the FOMC decides at 2pm ET today, after this as-of.

**Checks:** engine 236/236; independent audit 406/406 (2 standing warnings, both fund fee
notes); page validator 25/25 on the published copy (version 77, payload identical to
`model/data.json`); mutations (52 mutants) still running at this commit - the count follows in the next.

## 2026-10-28 — v76: Portfolio C removed; rolled to the 28 Oct Manila and Seoul closes; A and B unchanged

At the owner's instruction: "Remove portfolio C. Do house cleanup", with the full review
(debug, code review, sanity check; re-research and re-verify the data and math, funds, ETFs,
stocks and fees, net 10-year CAGR and drawdown, the trend, macro, volatility and regional
analyses at 3, 5 and 10 years, and the selections from the 22-fund list).

**What C was:** B's rule and inputs with Nasdaq Equity Income held at exactly 50% (exempt from
the 35% cap), from 2026-09-25. At removal it held 5 / 50 / 0 / 0 / 0 / 10 / 25 / 0 / 0 / 10 / 0
- money market, Nasdaq Equity Income, Global Health Care, Global Infra Equity, Asian
Multi-Asset Income - at 7.09% / −24.3% on the 3/5/10-year view.

**Removed:**
- **Engine:** the pinned search (`PIN_W`, the pinned branch of `univ_mixes`, its loop), C's
  pick and band, the `portfolio_c` payload block, its coefficient `c_k`, the C entry in every
  what-if and every budget-gauge step, the held-out funds' C weights (`useq_w_c_*`,
  `gbi_w_c_*`), its report lines, and every check's C clause. A new check holds it gone: no
  key, no pinned search, no C what-if or gauge step, no C held-out weight, no `c_k`.
  `model/heldout_sens.py` re-runs A and B only.
- **Page:** C's donut and section, the C column in the versus, headline and lens tables, the
  C rows in "Who wins where" (one pair now, A vs B), C in the what-if, trend, cash, technology,
  fund-card and frontier notes, and C's pin in the limits note. The Budget tab's steps table
  shows A and B, and its last column is now B's modelled fall if Hormuz closes.
- **Harnesses:** the audit's pinned walk and every C check; its payload and page-label checks
  now fail if C returns. Validator row 17 (C's requirement since 2026-09-25) now asserts its
  absence; rows 2, 12, 13, 16, 22, 23 and 25 check two portfolios. Mutants m5, m8, m20 and m23
  retargeted (m20 and m23 now put C and its coefficient back); m51 (a C budget step) and m52
  (a C what-if) added.
- **Docs:** the README table's C column and bullet (a retirement note in their place), the
  CLAIMS Portfolio C row marked RETIRED, C removed from the budget, selection-rule, drawdown-k,
  worst-case peso, gauge and held-out rows, and the runbook.

**Unchanged, verified:** A's and B's weights and every figure - macro, 10-year, strategic,
stress rows - are identical to v75 (only the Hormuz row's text moves, quoting Brent at $114),
as is every what-if's B, the frontier, the budget-gauge reading (2.89, hold at 25%) and A's and
B's steps. The held-out what-ifs
re-run for A and B give the same weights (US Equity Opportunity 20 / 20 and none; Global Bond
Income 35 / 35 and 30 / none).

**Rolled to 28 Oct** (each from two sources, each chaining from its previous close):
- **Peso**: 64.025, 14.5 centavos stronger, ending the run of record closes; the record stays
  the 27 Oct 64.17 (Philstar; Tribune). A Manila Bulletin 63.92 for the 27th (via astig.ph) is
  against four sources and is not carried.
- **PSEi**: −1.87% to 5,653.55 on inflation fears (Inquirer; Tribune).
- **KOSPI**: +6.63% to 6,012.44 (Newsis; SBS Biz; Newspim; LCNews) on SK hynix's record quarter:
  operating profit 83.3tn won, +632% on a year, and about 100tn won of 2026 shareholder returns
  (the company's release). That settles the dividend report v73 reworded. A 6,023.73 in one
  English report does not reproduce.
- **Brent, 27 Oct**: $113.88, −$1.93, on the Iran talks (CNBC; The Nation) - the settle v75
  withheld on one source. Its **year-ago base is re-anchored** to the exact anniversary: on 27
  Oct 2025 December Brent settled at $65.62, −32 cents (Sprague Energy; Reuters via
  Investing.com), which also chains 24 Oct 2025. Brent +73.54% y/y.
- **10-year, 26 Oct official**: 5.00%, unchanged (FRED DGS10 from the Fed's H.15 of 27 Oct).

**Held:** WTI at 26 Oct (its 27 Oct prints, 99.82 / 99.90 / 100.16, have one source each); the
Nikkei at 27 Oct (four 28 Oct prints from 63,954 to 64,232, none repeated); the 10-year's 27
Oct official close (not published); FedWatch's December figure at 26 Oct (28 Oct reads of
84.3-84.4% from one outlet); a 28 Oct Houthi claim on a Saudi refinery (one source). **The FOMC
decides at 2pm ET today, after this as-of**, and the ECB and US GDP/PCE follow on the 29th. No
driver, region, trend or volatility score moved: a rebound in Seoul and a fall in Manila are
sessions, not 3- or 5-year evidence. Fees: no ATRAM repricing notice since 14 Sep was found;
every fund carries its last verification.

**Due at the next roll:** Brent's December contract expires on 30 Oct - the series crosses to
January (about $4.6 lower) and needs January's own prior. The 2-year and 30-year are at their
five-day bound (23 Oct) and must roll.

**Errors found and fixed:**
- **The catalyst check took a date for a clock** (engine and audit). "Every pending catalyst
  is dated after the as-of date" failed the moment AS_OF reached Manila's 28 Oct close, because
  the FOMC is dated the 28th but decides at 2pm in New York, after it. Rolling AS_OF back would
  have hidden the Asian closes; loosening the check would let a decided event sit as pending. A
  US decision or release is now read against the last US session carried (`CATALYST_CLOCK` in
  the engine; the audit types its own rule), everything else against AS_OF (runbook 109).
- **A fee-note check matched one exact phrase.** Global Allocation's note says no portfolio
  holds the fund; with two portfolios it now says "neither holds it", and the check, which
  searched for "none holds it", went false. It accepts either.
- **The audit's orphan check knows only some aliases.** Moving the page's Global Bond Income
  reads to a local `M_` alias made two inputs look unread, because the check recognises
  `D.macro.`, `M.` and `m.` only. The page reads them through `D.macro.` again.
- **Validator row 17 first read a hidden table's header with `innerText`**, which runs the cells
  together; it reads the cells.
- **House cleanup:** the runbook's steps 2b and 2c had been out of order since v75; the CLAIMS
  "27 Oct session" row still said Brent's 27 Oct settle had one source.

**Checks:** engine 235/235; independent audit 406/406 (2 standing warnings, both fund fee
notes); page validator 25/25 on the published copy (version 76, payload identical to
`model/data.json`); mutations (49 mutants) still running at this commit - the count follows in the next.

## 2026-10-27 — v75: the owner's 25% drawdown budget for A, B and C; a budget gauge on its own tab; rolled to the 27 Oct US close

At the owner's instruction: "Apply the 25% drawdown to all portfolios. Can you make a best
recommended gauge 1 to 5 when to increase the drawdown of the portfolio based on macro
sentiments, volatility, market trends of 3, 5 and 10yrs in a separate tab with reasonings",
with the full review (debug, code review, sanity check; re-research and re-verify the data
and math, funds, ETFs, stocks and fees, net 10-year CAGR and drawdown, the trend, macro,
volatility and regional analyses at 3, 5 and 10 years, and the A-C selections from the
22-fund list) and house cleanup.

**The budget: 25%, the owner's** (`DD_BUDGET_OWNER`, dated 2026-10-27). It replaces the
derived 26.97% (the reference baseline's macro drawdown less 2.83pp), which is still
computed and published as `dd_budget.derived_ref` so it can be re-derived. Every pick and
every what-if sits inside it. The rule re-chose all three over the same eleven funds:

| | v74 at 26.97% | v75 at 25% | Cost / gain |
|---|---|---|---|
| A (10-year view) | 5 / 30 / 20 Tech / 20 Infra / 25 AMI: 7.23% / −26.6% | 5 / 30 / 15 Tech / 20 Infra / 30 AMI: 7.07% / −24.6% | −0.16pp a year for 2.0pp of drawdown |
| B (3/5/10) | 5 / 35 / 5 Tech / 25 Health / 30 Infra: 7.23% / −26.3% | 5 / 35 / 10 Tech / 25 Infra / 25 AMI: 7.05% / −24.3% | −0.18pp for 2.0pp |
| C (50% Nasdaq Income) | 5 / 50 / 5 Tech / 35 Infra / 5 AMI: 7.26% / −26.7% | 5 / 50 / 10 Health / 25 Infra / 10 AMI: 7.09% / −24.3% | −0.17pp for 2.4pp |

(Money market / Nasdaq Equity Income first, then the rest; CAGR and drawdown on the
3/5/10-year macro view, net of all fees.) A moves 5pp from Technology to Asian Multi-Asset
Income; B drops Health Care for 25% Asian Multi-Asset Income, with 5pp more Technology and
5pp less Infra; C takes 10pp from Infra and 5pp from Technology into 10% Health Care and
5pp more Asian Multi-Asset Income. For C the step from 25% down to 24% costs 0.11pp a
year and the step up to 26% buys 0.07pp, which is why 25% sits at its knee.

**The gauge** (`dd_gauge`, the new Budget tab, sixth in the bar). Advisory: it never moves
the budget. Each of the 3Y, 5Y and 10Y views reads 1-5 as the mean of the driver gauge on
that view's path, the forward implied vol against the long-run 19.5 (3 at the long run, a
point per 10% below it, clipped 1-5; the 10% step is an assumption and says so) and the
mean trend score of the five trend markets. The gauge is 60% of the 3Y view and 40% of
the 5Y view (their shares of the first five years); the 10Y view is shown as the anchor
but not weighted. Bands: under 2.5 tighten to 24%, 2.5-3.5 hold at 25%, 3.5-4.25 raise to
26%, 4.25 and over raise to 27% (the derived figure, the ceiling). A step needs two
month-end reviews in the same band; a raise also needs Geopolitics above 2.0 and the VIX
at or under 19.5. **It reads 2.89 → hold at 25%** (3Y 2.92: macro 2.62, vol 3.13, trend
3.01; 5Y 2.84: 2.90, 3.01, 2.61). Even a reading of 3.5 or more would not raise it today:
no month-end review is on record yet (the first is due at the 31 Oct roll) and Geopolitics
is 1.5, under its 2.0 floor. The VIX guard is clear at 17.52. The tab's step table
rebuilds A, B and C by the rule at 24%, 26% and 27%, so each step's price is shown, not
asserted: 6.97-6.98% at −23.4% for 24%, up to 7.23-7.26% at −26.3% to −26.7% for 27% -
which reproduces v74's three picks exactly.

**Rolled to 27 Oct** (each from two sources, each chaining from the previous close):
- **US equities**: S&P +0.60% to 7,722.60, Nasdaq +1.18% to 26,477.81, Dow +0.03% to
  52,377.57, chip stocks extending the rally on the eve of the Fed (TheStreet; TradingKey).
  A 7,732.80 S&P print is intraday and was not used.
- **VIX**: 17.52, −4.7% (Cboe's spot; AD HOC News). Doug's Daily Diary's 17.51 is kept as
  disputed, not carried.
- **FedWatch**: an October hike at 7.2% near the close (Kiplinger citing the CME tool, 92.8%
  hold; Forbes about 93%). The December figure stays at the 26 Oct 79.7%: the 27 Oct reads
  run from 71% to above 80% across outlets that do not say when they read it.

**Withheld:** the 27 Oct Brent and WTI settles ($113.88 and $99.90 from one source only;
oil stays at the 26 Oct $115.81 / $101.76), and the 10-year's 26 Oct official close (FRED
and H.15 have not published it; the 23 Oct 5.00% stays). Brent's year-ago base (23 Oct
2025) is at its three-day bound: the next oil roll must re-anchor it to 27 Oct 2025.
No driver, region, trend or volatility score moved: one more up session is not 3- or
5-year evidence. Only the notes that quote the rolled figures changed.

**Fees re-checked:** Global Infra Equity re-verified at a 1.50% trust fee plus a 0.80%
target-fund TER; the other funds carry their v73 verification. The one open dispute
remains the Asian Multi-Asset Income trust fee: 1.50% on ATRAM's page (carried) against
1.20% in its October 2025 KIID and on uitf.com.ph. At 1.20%, A and B keep their weights
(7.16% and 7.13%) and C moves 5pp from Infra to Health Care (7.11%); logged in CLAIMS.

**Errors found and fixed (all before publishing):**
- **The held-out funds' what-if weights were still the 26.97% run's.** `useq_w_*` and
  `gbi_w_*` are results of `model/heldout_sens.py` typed in as inputs, and the page and
  README quote them; the budget moved under them and every check still passed, because
  the checks tested their order, not the budget they were run at. Re-run at 25%: US Equity
  Opportunity at its listed 1.20% would take 20% of A, 20% of B and none of C (was 20 / 25
  / 10), at 1.50% none of any (was 20 / 0 / 5); Global Bond Income 35 / 35 / 30 at the
  institutional charge (was 35 / 35 / 25) and 30 / 0 / 0 at the retail one (was 25 / 20 /
  10). Global Allocation at 1.50% still changes nothing. The run's cap and date are now
  inputs, and a check fails while the cap is not the live budget (runbook 108).
- **The CLAIMS row for the 22-fund list quoted an older run** (10 / 25 / 10 and 0 / 5 / 5
  for US Equity Opportunity, 35 / 25 / 10 and 30 / 0 / 0 for Global Bond Income), which
  disagreed with the engine before v75 as well. It now carries the 25% run, with the
  26.97% figures as history.
- **The gauge's first design could not reach its outer bands.** It weighted the 10-year
  view at 50%, and that view reads 3.0 by construction (the driver paths end at neutral,
  the forward vol converges on the long run, the trend is neutral at 10 years), so the
  gauge could only move between 2.0 and 4.0: the 24% and 27% bands were decoration. It now
  reads the 3- and 5-year views only, and a new engine check drives the weighted views to
  1 and to 5 and requires both outer bands to be crossed (runbook 107).
- **`ddg_alt()` was called at module level before `run_scenarios` was defined** (a
  NameError on the first run). The step table is now built when the payload is.
- **The tab's renderer used `dlong` and `num`, which exist only inside another tab's
  renderer**, so it threw and left the tab blank. It defines its own.
- **The tab's prose was typed for today's state** ("hold", "Geopolitics blocks a raise").
  Every such sentence is now chosen from the payload, so it cannot go stale when the
  reading moves.
- **The step table overflowed at 412px**; its cells now stack CAGR over drawdown.
- **Validator row 25 read `innerText` inside a closed `<details>`**, which is empty, so
  it could not see the reasoning text. It reads `textContent`.

**Harnesses:** engine checks for the owner's budget, the derived reference, the gauge's
parts, weights, bands, reachability and guards, the 25% step equalling the published A-C,
a looser step never lowering the best return, and the held-out what-ifs run at the
live budget (237 in all). The independent audit types
the 25% and the gauge's weights, step and bands itself and rebuilds every step's A, B and
C by its own walk (414 checks). Validator row 25 renders the Budget tab and checks its
reading, bands, guards and steps against the payload; tab count 6. Mutants m47 (budget
put back on the derived figure), m48 (gauge value typed), m49 (a raise recommended past a
guard), m50 (a step's mix typed).

**House cleanup:** README's portfolio table, budget text and tab list; CLAIMS rows for the
budget, the gauge, A-C, the feasible counts, the 27 Oct session, the VIX and the Fed odds;
runbook step 2 (the owner's budget), step 2b (re-run the held-out what-ifs when the budget
moves), new step 2c (the month-end gauge review) and lessons 107 and 108.

**Checks:** engine 237/237; independent audit 414/414 (2 standing warnings, both fund fee notes); page validator 25/25 on the
published copy (version 75, payload identical to `model/data.json`); mutations 47/47 caught, the four new ones (budget back on the derived figure, gauge reading typed, a raise past a guard, a step's mix typed) among them.

## 2026-10-27 — v74: Portfolio D removed; A, B and C unchanged

At the owner's instruction: "Remove portfolio D. Do house cleanup."

**What D was:** C's rule - Nasdaq Equity Income held at 50%, the rest chosen on the
3/5/10-year view under the same budget - over four funds only: Peso Money Market, Asia
Equity and Global Technology beside the pin (owner, 2026-10-23; v66-v73). At removal it
held 25 / 50 / 5 / 20 at 7.07% / −26.8%.

**Removed:**
- **Engine:** D's subset of C's search loop, its pick and tie, the `portfolio_d` payload
  block, its drawdown coefficient `d_k`, the D entry in every what-if, its report lines
  and six checks (its three own and its entry in three per-portfolio ones). A new check
  holds it gone: no key, no what-if entry, no `d_k`.
- **Page:** the fourth donut, the "Portfolio D" section with its what-if table, the D
  column in the versus and headline tables, the three D pairs in "Who wins where", and
  the D clauses in the Portfolios lede, the Report's cap and cash notes. The versus grid
  now sets A and B side by side with C centred beneath at the same size.
- **Harnesses:** the audit's independent four-fund walk and D's band, what-if and CLAIMS
  checks; the payload's retired-keys list now names `portfolio_d`; validator row 23 now
  asserts D's absence (donut, section, table columns, what-ifs, `d_k`), rows 13 and 22
  check three donuts and three-column tables; mutants m13, m35 and m36 removed, m45 (D
  comes back) and m46 (a D what-if comes back) added.
- **Docs:** the README table's D column and bullet (a retirement note in their place),
  the CLAIMS D row marked RETIRED, D removed from the feasible counts, the worst-case
  peso row and the runbook.

**Unchanged, verified:** A, B and C are byte-identical in the payload to v73, and every
what-if's B and C is identical. D was a subset of C's search and nothing else read it.

**Error found and fixed in the harness:** the audit's README table check read a fixed
slice of four columns, so it would have passed a README that kept D's column beside three
correct ones. It now reads every cell, and the header must name exactly A, B and C.

**Checks:** engine 228/228 (D's checks out, the retirement check in); independent audit
406/406 (2 standing warnings, both fund fee notes); page validator 24/24 on the
published copy (version 74, payload identical to `model/data.json`); mutations 43/43
caught, the two new ones (D and a D what-if put back) among them.

## 2026-10-27 — v73: review of v72; rolled to Tuesday 27 Oct; KOSPI corrected; A, B, C and D unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research, fact-check
and re-verify the data and math, funds, ETFs, stocks and fees, net 10-year CAGR and
drawdown, the market trend, macro, volatility and regional analyses at 3, 5 and 10
years, and the A-D selections from the 22-fund list; house cleanup.

**Rolled (each cross-checked, each chaining from its previous close):**
- **Peso, 27 Oct**: 64.17, 22 centavos weaker, the first close past 64 and a record for
  a sixth session (Rappler and the Manila Times on BAP data). Year-to-date loss 8.38%.
- **PSEi, 27 Oct**: +2.13% to 5,761.19, its best day since 1 Sep (BusinessWorld; Inquirer).
- **KOSPI, 27 Oct**: +3.09% to 5,638.34, a sidecar on program buying, as Anthropic's IPO
  filing revived the AI trade before SK Hynix reports (Asia Business Daily; Seoul
  Economic Daily; MoneyToday). **Nikkei**: +1.73% to 63,268.32 (TradingKey; CNBC).
- **VIX, 26 Oct**: 18.39, −5.45% (Yahoo's history, Investing.com, Cboe; AD HOC's 18.30
  is the one outlier).
- **Brent and WTI, 26 Oct**: $115.81 (−$0.91) and $101.76 (−$1.51) as Saudi Arabia's
  defence minister, with Turkish and Pakistani officials, met Iran's president; the four
  agreed to keep talking (CNBC; Reuters via Yahoo and Investing.com; Al Jazeera).

**Held:** the 10-year at its 23 Oct official close (FRED and the Fed's H.15 have not
published 26 Oct; the secondary prints run 4.986-5.00%); the VIX futures curve at the
20 Oct settlements (no later strip found); FedWatch at its 26 Oct read; Brent's year-ago
base at 23 Oct 2025 ($65.99), now exactly at its three-day bound - 24 Oct 2025's $65.94
has one source - so the next roll must re-anchor to 27 Oct 2025. No driver, region,
trend or volatility score moved: no new 3- or 5-year evidence, and a rebound session
after a sell-off is not a regime. A, B, C and D, every fund's net return and drawdown,
and every what-if are identical to v72.

**Errors found and fixed:**
- **The 26 Oct KOSPI was the wrong one of two prints** (v69-v72): 5,469.59 (−80.71,
  TokenPost) was carried and the exchange figure, 5,469.47 (−80.83, −1.46%; Korea
  Exchange data via UPI, Asia Business Daily, JoongAng), was set aside as "a feed
  value". Both chain from 5,550.30, so the arithmetic could not choose; the source had
  to, and the wrong one was trusted.
- **"Planned" was a report**: the Asia note said SK Hynix rose "ahead of its planned
  16tn-won special dividend"; the company says it is reviewing shareholder returns and
  has decided nothing. It now says so.
- **A fund figure traced by coincidence**: the 75 in Nasdaq Equity Income's "75%
  Nasdaq-100" benchmark had no input, and from this roll the audit's ±0.5 tolerance
  matched it to Brent's +75.5% y/y, silencing its warning. Verified (ATRAM's fund page,
  uitf.com.ph, the fact sheet) and made an input.
- **A Brent sentence the oil checks misread**: "Brent settled $0.91 lower at $115.81"
  put the change where the checks read the level; caught by two engine checks before
  publishing and reworded.

**House cleanup:** nine CLAIMS rows rolled (USD/PHP, PSEi, the peso's YTD loss, Brent,
WTI, Brent y/y, Nikkei, KOSPI, VIX); two 23 Oct VIX intraday inputs no longer quoted
removed; the README's data line dated.

**Checks:** engine 233/233; independent audit 416/416 (2 standing warnings, both fund
fee notes); page validator 24/24 on the published copy (version 73, payload identical to `model/data.json`); mutations 44/44 caught.

## 2026-10-27 — v72: review of v71; US equities rolled to Monday 26 Oct; A, B, C and D unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research, fact-check
and re-verify the data and math, funds, ETFs, stocks and fees, net 10-year CAGR and
drawdown, market trend, macro, volatility, regional rankings and the A-D selections from
the 22-fund list; house cleanup.

**Rolled (cross-checked):**
- **US equities, 26 Oct** (CNBC's close report, TheStreet, Yahoo): S&P 7,676.77 (+0.70%),
  Nasdaq 26,169.38 (+0.82%), Dow 52,361.58 (+0.28%), as Anthropic's IPO filing lifted
  the AI trade after two weekly losses. All three chain to the cent off 23 Oct.
- **FedWatch, 26 Oct** (FXStreet citing the tool; a futures calculation on CME's method;
  CNBC): an October hike at 9.4% (from 7.2%), a December hike at 79.7% (from 80.5%).
- **Gulf, 26 Oct**: the Houthis claimed new strikes on the East-West pipeline's pumping
  stations and Riyadh's airport; the coalition said it destroyed five missile-storage
  tunnels in Yemen (Reuters); Saudi, Turkish and Pakistani officials held talks in Tehran.

**Held, not guessed:** the 26 Oct VIX close (published figures run from about 18.2 to
19.5, and Cboe's own page contradicts itself), the Brent and WTI settles (only intraday
prints, $114-115 and $101-102), and the 10-year close (only intraday, about 4.98%). Each
stays at its 23 Oct value until the closes agree.

**Re-verified, unchanged:** the peso's 26 Oct close of 63.95 is both the day's high and
its close (Manila Bulletin on BAP data, the Manila Times, Philstar) - a Manila Times
line calling it an intraday record is the same print; the PSEi's 5,641.18; FactSet's
23 Oct figures (29.5% blended growth, 83% beating, 18.7x forward); the Nasdaq Equity
Income target's 0.35% TER (justETF, HL, finanzen); the 1.50% trust fee on the A PHP
classes. A, B, C and D, every fund's net return and every what-if are identical to v71:
index levels do not feed the return model, and no driver or region score moved on one
session.

**Errors found and fixed:**
- **A duplicated dict key, silently resolved** (introduced and caught in this pass): the
  new 23 Oct December baseline went in above the old 22 Oct one under the same name, and
  Python kept the later, so the Monetary note printed the 22nd's 90.0% as the 23rd's. The
  22 Oct reading now has its own name, and a new engine check parses every dict literal
  in the engine and fails on any key typed twice (none in v71).
- **A session move read as another day's**: the volatility note's "the Dow fell 1.23%"
  read the live `dow_chg_pct`, which a roll would have turned into Monday's +0.28% with
  the word "fell" still in front of it. The 23 Oct moves are now their own inputs.
- **"a 8.07% loss"**: the article now follows the number as read aloud.
- **A heading branch that could never run**: the driver heading searched the 10-year
  view, which is neutral by construction, for "near neutral", so its "still below"
  branch was dead; it now searches only the views before the anchor.
- **Missing CLAIMS row**: the 23 Oct session was never registered (v67-v71); it is now,
  beside 26 Oct.

**Checks:** engine 233/233 (one added: no duplicated dict keys); independent audit
414/414 (3 standing warnings); page validator 24/24 on the published copy (version 72, payload identical to `model/data.json`); mutations 44/44 caught.

## 2026-10-27 — v71: every portfolio on 3, 5 and 10-year forecasts

At the owner's instruction: "Update all portfolio based on macroeconomic drivers deep
analysis, market trend deep analysis, regional rankings deep analysis and volatility deep
analysis of 3, 5 and 10yrs forecast. Do the best and recommended approach to reach max
growth 10yrs cagr minus fund fees forecast while controlling the drawdown to minimum to all
portfolios. Do house cleanup." Market data unchanged (26 Oct; US to 23 Oct).

**The three horizons, analysis by analysis** (weights: each view's share of the ten years -
3Y years 1-3 30%, 5Y years 4-5 20%, 10Y years 6-10 50%):
- **Macro drivers**: each driver's 3-year reading is its expected average over years 1-3
  and its 5-year reading over years 4-5, researched year by year: the Fed's September
  medians (4.1% at the end of 2026 and 2027, 3.9% in 2028, 3.6% in 2029, 3.2% long run),
  BSP's inflation path (6.1% / 6.0% / 3.3% for 2026-2028), five-year and 5y5y breakevens,
  the IMF's growth path, long-term EPS forecasts against their record, the CAPE, and the
  Brent curve for December 2027 ($86.46-87.82) and 2029 ($72.32). Monetary 3.5 / 5.0,
  Inflation 3.75 / 5.25, Growth 4.5 / 5.25, Earnings 6.5 / 5.5, Valuation 6.5 / 5.5,
  Volatility 4.5 / 5.5, Geopolitics 3.0 / 5.0; the gauge reads 2.29 now, 2.62 at 3Y, 2.90
  at 5Y, 3.00 at 10Y. Each step sits between the one before it and neutral, by check.
- **Regional ranking**: 3-year / 5-year scores US 5.5 / 6.25, Europe 3.75 / 4.5, Asia
  6.5 / 7.0, Philippines 5.25 / 5.75; 10-year anchors unchanged. Blends (1-5): Asia 3.60,
  US 3.29, Philippines 2.99, Europe 2.46.
- **Market trend**: two scored views. The past year is momentum for year 1 ahead, the past
  3 and 5 years reversal for years 2-5, and each view takes them by the share of its own
  years in each window: 3Y = 3 + ⅓ z(1Y) − ⅔ × 0.5 z(3Y, 5Y); 5Y = 3 − 0.5 z(3Y, 5Y); 10Y
  neutral. The shares are derived from the year windows in the engine, not typed.
- **Volatility**: the curve at 3Y, 5Y and 10Y (19.24 / 19.34 / 19.42%), read on forward vol
  over each view's own years (19.24 / 19.49 / 19.50%).

**The portfolios:** A 5 / 30 / 0 / 20 / 0 / 0 / 20 / 0 / 0 / 25 at 7.23% / −26.6%
(unchanged); **B 5 / 35 / 0 / 5 / 0 / 25 / 30 at 7.23% / −26.3%** (was 10% cash, 10%
Global Technology, 20% Health Care and 25% Infra at 7.19% / −26.0%); C 5 / 50 / 0 / 5 / 0 /
0 / 35 / 0 / 0 / 5 at 7.26% / −26.7%; D 25 / 50 / 5 / 20 at 7.07% / −26.8%. All inside the
−26.97% budget.

**What the regrouping alone does, and what the evidence does.** The trend and volatility
channels are invariant to the regrouping (the trend blend is 3 + 0.1 z(1Y) − 0.2 z(3Y, 5Y)
either way; the forward variances average to the 10-year implied however the years are cut),
so their tilts did not move. Averaged over years 1-5, the year-by-year readings land within
0.15 of v70's five-year readings. What moved B is Monetary: the Fed path above neutral
through 2028 and near it in 2029 gives a ten-year average of 4.80 against 4.75, so the
rates drag shrinks (×0.467 from ×0.50). Rerun with Monetary held at 4.75, the rule picks
10 / 35 / 0 / 10 / 0 / 15 / 30 at 7.20% / −26.1%. B is a near-tie the rule settles, not a
conviction call.

**Errors found and fixed in the rebuild:**
- **One year's input reused for another**: the 3-year notes gave the Fed's median as 4.1%
  "at the end of 2026 and 2027" from the 2026 input alone; traceability passed because the
  number existed. Cross-checked (FRED's FEDTARMD, the FRED blog, MUFG's 4.125% median dot),
  the 2027 median is also 4.1%; it is now its own input (`fed_sep_2027`), and the prose
  joins the two years only while the inputs agree.
- **The Fed's projection path had no listed source on the page**: FRED's FEDTARMD series
  and the FRED blog's September SEP note are added to the sources.
- **Two dated Brent forward quotes failed the Brent prose checks**: December 2027 Brent
  ($86.46 and $87.82, two tables) is now a published input the checks know, dated "on 22
  Oct" beside the figure.
- **The page's trend and driver tables read v70 keys** (`T.view`, `w_mom`, `w_rev`, the
  first horizon taken as the 5-year one) that a third horizon breaks; both now loop over
  the published views, and the driver heading names the first horizon near neutral.

**House cleanup:** the 5/10-year wording replaced in the engine, page, README, CLAIMS and
runbook; the held-out fund results re-run on the new engine (unchanged: US Equity
Opportunity at 1.20% would take 20% of A, 25% of B and 10% of C); a mutant added for the
trend shares (the 3-year view left on v70's 1/5 momentum split).

**Checks:** engine 232/232; independent audit 414/414 (3 standing warnings); page validator
24/24 on the published copy (version 71, payload identical to `model/data.json`); mutations 44/44 caught (one added: the 3-year trend view on v70's split).

## 2026-10-27 — v70: every portfolio on 5 and 10-year forecasts

At the owner's instruction: "Update all portfolio based on macroeconomic drivers deep
analysis, market trend deep analysis, regional rankings deep analysis and volatility deep
analysis of 5 and 10yrs forecast. Do the best and recommended approach to reach max growth
10yrs cagr minus fund fees forecast while controlling the drawdown to minimum to all
portfolios. Do house cleanup." Market data unchanged (26 Oct; US to 23 Oct).

**The two horizons, analysis by analysis** (weights: each view's share of the ten years,
5Y years 1-5 and 10Y years 6-10, half each):
- **Macro drivers**: each driver's 5-year reading is its expected average over years 1-5,
  from medium-term evidence - the Fed's September projections (3.9% at end-2028, 3.6% at
  end-2029, 3.2% long run), five-year breakevens (2.37-2.48%), the IMF's October growth
  path, BSP's 2028 inflation forecast (3.3%), long-term EPS forecasts against their record,
  the CAPE and the Brent curve. Monetary 4.0, Inflation 4.5, Growth 4.75, Earnings 6.0,
  Valuation 6.0, Volatility 5.0, Geopolitics 3.75; the gauge reads 2.29 now, 2.72 at 5Y.
- **Regional ranking**: 5-year scores US 5.75, Europe 4.0, Asia 6.75, Philippines 5.5,
  10-year anchors unchanged.
- **Market trend**: one 5-year score, momentum for its first year and reversal for its
  other four (3 + 0.2 z(1Y) − 0.8 × 0.5 z(3Y, 5Y)); the 10-year anchor neutral.
- **Volatility**: the curve at 5Y and 10Y (19.34 / 19.42%), read on forward vol.

**The portfolios:** A 5 / 30 / 0 / 20 / 0 / 0 / 20 / 0 / 0 / 25 at 7.22% / −26.6%
(unchanged); **B 10 / 35 / 0 / 10 / 0 / 20 / 25 at 7.19% / −26.0%** (was 15% Health Care,
30% Infra, 7.20% / −26.1%); C 5 / 50 / 0 / 5 / 0 / 0 / 35 / 0 / 0 / 5 at 7.25% / −26.7%;
D 25 / 50 / 5 / 20 at 7.06% / −26.8%. All inside the −26.97% budget.

**What the regrouping alone does, and what the evidence does.** Collapsing 1, 3 and 5 years
into one 5-year average reproduces the v69 blend exactly - the trend tilts and the
volatility ramp do not move, and could not. What moved the portfolios is where the
five-year evidence differs from the v69 paths' own 5-year averages: the US 5.75 against
5.9 (the CAPE at 40.7, a Fed above its long run until 2029), Geopolitics 3.75 against 3.3
(a Brent curve near $72 for December 2029), Valuation 6.0 against 7.2.

**Errors found and fixed in the rebuild:**
- **A check that assumed four horizons**: "the horizon blend's long bucket is the mandate
  horizon" required exactly four weights; it now requires the published weights to be the
  horizons themselves, ending on the mandate.
- **A check that a 50/50 split cannot pass**: the audit's "the anchor dominates" took the
  largest weight, which ties at half; it now asks the anchor for at least half.
- **Dated forward oil prices read as undated spot**: the Europe note's December 2029 Brent
  level sat 45 characters from its date; the note now dates the curve first, and the
  forward curve is a published input the Brent checks know.

**House cleanup:** the 1/3/5/10-year wording removed from the engine, page, README and
CLAIMS; the driver table shows the reading now beside its 5- and 10-year readings; the
held-out fund results re-run (US Equity Opportunity at 1.20% would now take 25% of B).

**Checks:** engine 231/231; independent audit 408/408 (3 standing warnings; fewer checks
than v69 because there are fewer horizons to re-derive); page validator 24/24 on the
published copy (version 70, payload identical to `model/data.json`); mutations 43/43 caught
(the driver-path and horizon-weight mutants moved to the 5- and 10-year keys).

## 2026-10-26 — v69: rolled to Monday 26 Oct; review of v68; A, B, C and D unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research and
re-verify the data and math, funds and fees, net 10-year CAGR and drawdown, market
trend, macro, volatility, regional rankings and the selections from the 22-fund list;
house cleanup.

**A, B, C and D are unchanged:** A 7.22% / −26.6% (7.43% / −26.4% on its 10-year view),
B 7.20% / −26.1%, C 7.26% / −26.7%, D 7.07% / −26.8%, all inside the −26.97% budget.
Every driver and regional score is held, and nothing rolled feeds a fund return: the
trend windows end at 30 Sep and the vol curve stays on the 20 Oct strip.

**Rolled:** US closes to Friday 23 Oct (S&P 7623.68, −0.52%; Nasdaq 25955.34, −0.21%; Dow
52215.16, −1.23%; VIX 19.45, +2.21%; 10-year 5.00% on the par curve, 2-year 4.69%,
30-year 5.33%; Brent $116.72, +3.1%, the highest close since 29 April; WTI $103.27);
Asia and Manila to Monday 26 Oct (KOSPI 5469.59, −1.45%; Nikkei 62189.65, −0.80%;
PSEi 5641.18, −1.53%; the peso a record 63.95); the 26 Oct T-bill auction (91-day
6.624%, +63.2bp, the first after BSP's 50bp hike). FactSet's 23 Oct earnings count (83%
beating, Q3 growth 29.5%) and the S&P's forward P/E (18.7×, below its five- and ten-year
averages) enter the earnings and valuation notes. FedWatch stays at 23 Oct's 7.2% /
80.5%: the 26 Oct readings found disagree (79.7% to 81.0% for December).

**Errors found and fixed:**
- **Brent's year-on-year was measured a week off its anniversary.** The one-week bound
  let v67-v68 compare 22 Oct 2026 with 15 Oct 2025 ($61.91) when 22 Oct 2025 was $62.59:
  +82.8% published against +80.8%. The base is now the exact anniversary (23 Oct 2025,
  $65.99, the day the Rosneft and Lukoil sanctions lifted Brent 5.4%), the bound is
  three days, and the three settles reported for it ($65.85, $65.97, $65.99) are kept.
- **The trend section said every 3- and 5-year return ran to 30 Sep.** Health care's run
  to 31 Aug, global technology's to 6 Oct and 1 Sep, and the ACWI table shows no date.
  Each sleeve now carries `trail_date`, the page prints them, and a check bounds their age.
- **v68 left two retired horizons in prose**: the Philippines note's "the 12-month and
  ten-year horizons stay neutral" (now "the 3-, 5- and 10-year"), and the driver-table
  heading "Hostile for a year, near neutral by 5Y", typed, now read from the gauge path.
  Its note's "a hiking cycle that ends by year four" overstated the Monetary path (5.0 at
  five years, not neutral) and now says the tightening is expected to fade.
- **A note that would have printed a fall as a gain.** The volatility note's "reversed
  into a {latest KOSPI move} gain" would have read "−1.45% gain" on this roll; the 23 Oct
  move is a dated input of its own (`kospi_23oct_chg_pct`), as lesson 97 asks.
- **A past catalyst.** The 26 Oct T-bill auction left the catalyst list once it happened;
  US third-quarter GDP and September PCE (29 Oct) joined it.

**House cleanup:** five inputs no longer quoted anywhere removed
(`fed_hike_odds_oct_postcpi`, `vix_22oct_intraday_high`, `wti_nov_final`,
`kospi_21oct_chg_pct`, and the 22 Oct S&P and Nasdaq moves); the BSP's 17 Dec meeting is
quoted again in the Philippines note rather than left as an orphan.

**Checks:** engine 231/231 (new: every dated trailing return on or before the as-of and
under 75 days old; the Brent year-ago bound at three days); independent audit 420/420 (3
standing warnings); page validator 24/24 on the published copy (version 69, payload
identical to `model/data.json`); mutations 43/43 caught.

## 2026-10-26 — v68: every portfolio on 1, 3, 5 and 10-year forecasts

At the owner's instruction: "Update all portfolio based on macroeconomic drivers deep
analysis, market trend deep analysis, regional rankings deep analysis and volatility deep
analysis of 1, 3, 5 and 10yrs forecast. Do the best and recommended approach to reach max
growth 10yrs cagr minus fund fees forecast while controlling the drawdown to minimum to
all portfolios", and "do house cleanup also". Market data unchanged (23 Oct; US to 22 Oct).

**The four horizons, analysis by analysis:**
- **Weights are arithmetic now, not judgement**: each view's share of the ten years it
  governs - 1Y 10% (year 1), 3Y 20% (years 2-3), 5Y 20% (years 4-5), 10Y 50% (6-10).
- **Regional ranking**: 1-year scores are the old 3-, 6- and 12-month views across the year;
  3- and 5-year scores are new, between them and the unchanged 10-year anchors (US 5.0 /
  6.0 / 6.25 / 6.5; Europe 3.0 / 3.75 / 4.25 / 4.5; Asia 5.5 / 6.75 / 7.0 / 7.0;
  Philippines 5.25 / 5.5 / 5.5 / 5.5), each note closing with its reasoning.
- **Macro drivers**: each of the seven has a 1/3/5/10-year path (`DRIVER_PATH`), its
  1-year point the researched score and every path neutral at ten years. The gauge reads
  2.29 / 2.68 / 2.89 / 3.00 across them.
- **Market trend**: the past year as MOMENTUM (3 + z); the past 3 and 5 years, annualised,
  as REVERSAL (3 − 0.5z); 10 years neutral. Trailing returns sourced for all five markets.
- **Volatility**: the curve at 1Y / 3Y / 5Y / 10Y (18.87 / 19.24 / 19.34 / 19.42%), and the
  channel reads each horizon's FORWARD vol over its own years.
- **A is chosen on the 10-year view** (`net_10y`: the analyses at 10 years alone), B on all
  four horizons, C and D on them with Nasdaq Equity Income at 50%.

**The portfolios:** A 5 / 30 / 0 / 20 / 0 / 0 / 20 / 0 / 0 / 25 / 0 at 7.22% / −26.6%
(7.43% / −26.4% on its own view); B 10 / 35 / 0 / 10 / 0 / 15 / 30 at **7.20% / −26.1%**;
C 5 / 50 / 0 / 5 / 0 / 0 / 35 / 0 / 0 / 5 at 7.26% / −26.7%; D 25 / 50 / 5 / 20 at 7.07% /
−26.8%. All inside the −26.97% budget. Were (v67) 6.91 / 6.88 / 6.95 / 6.80%.

**Errors found and fixed:**
- **The rates and energy tilts held a 1-year reading for ten years.** The regional and
  volatility channels averaged their horizons; the drivers' tilts took today's Monetary 2.0
  and Geopolitics 1.5 as permanent. On the ten-year path they read 4.75 and 4.40: rates
  ×0.50 (was ×2.333), energy ×0.367 (was ×1.333). The largest single reason every forecast
  rose about 0.3pp; Global Technology's rates drag went from −0.93pp to −0.20pp.
- **The vol blend would have counted year 1 four times.** The implied figure at 3, 5 and 10
  years is the average from today, so pairing it with weights for years 2-3, 4-5 and 6-10
  re-counts year 1 inside each. It now reads forward vol; the ramp is −0.08 (was −0.45).
- **The held-out fund results were from the old engine.** US Equity Opportunity and Global
  Bond Income were re-run (`model/heldout_sens.py`, A on the 10-year view): at 1.20% US
  Equity Opportunity would take 20% of A, 20% of B and 10% of C (was 10 / 25 / 10).
- **A disputed trailing return.** Schwab's 30 Sep page puts Global Technology at 37.6% and
  22.0% a year over 3 and 5 years, but its one-year 45.0% is 7.6pp above what the monthly
  series compounds to (37.43%). Three trackers agree on 31.4% and 18.8%; Schwab's pair runs
  as `trend_alt` beside Asia's disputed quarter, and nothing moves.
- **The Europe and Philippines notes named retired horizons** ("Held, 3M at 2.25", "6M and
  longer held", "Near horizons held"); reworded.

**House cleanup:** the superseded horizon-weight history (the 2026-09-08 reweighting) cut
from the engine to one line pointing here; dead branches in the trend note's Asia sentence
removed; the README result table, CLAIMS register and disclaimer brought up to the eleven
funds and four horizons.

**Checks:** engine 230/230 (seven new: driver paths, horizon gauges, the 10-year column,
forward vols, the trend's four horizons, the weights' derivation, the 10-year vol ramp);
independent audit 418/418 (3 standing warnings), re-deriving every new figure from typed
sources; page validator 24/24 on the published copy (new: the driver table at four
horizons); mutations 43/43 caught (seven new). One old mutant, Asian Multi-Asset Income
borrowing Asia's full trend tilt, had become a no-op - half of −0.01 rounds to −0.01 - and
now drifts the tilt instead, so it can never pass by rounding.

## 2026-10-23 — v67: rolled to Friday 23 Oct; A, B, C and D unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research and
re-verify the data and math, funds and fees, net 10-year CAGR and drawdown, market
trend, macro, volatility, regional rankings and the selections from the 22-fund list;
house cleanup.

**A, B, C and D are unchanged:** A 7.21% / −26.4% long-run (6.91% / −26.6% macro), B
6.88% / −26.0%, C 6.95% / −26.8%, D 6.80% / −26.4%. Nothing rolled feeds a fund return:
the drivers and regions that do are held, and the trend windows end at 30 Sep.

**Errors found and fixed:**
- **The Report described three portfolios after D joined.** "A, B and C come from one
  rule..." and the cash section ("C 5%") left D out; both now name it (D holds 20% cash).
- **Notes that print a move from the latest input would have flipped its sign.** The Asia,
  earnings and volatility notes printed the KOSPI's and Nikkei's latest moves as "fell
  X%"; rolled to Friday's +0.30% KOSPI they would have read "fell 0.3%". The 22 Oct moves
  are now dated inputs of their own (`kospi_22oct_chg_pct`, `nikkei_22oct_chg_pct`,
  `psei_22oct_chg_pct`, `kospi_21oct_chg_pct`), and the 23 Oct ones are worded as gains
  or losses from the data.
- **A backwards sentence caught in proofreading:** the first draft of the monetary note
  had the 10-year falling "to 5.13% on the 21st - from 4.96%". Fixed before the engine
  ran; the redraft then failed the check that the note lists at least three dated closes
  matching the series, and now lists them day by day.
- **"0.3%"** for a move published at 2dp: now formatted as 0.30%.

**Rolled:**
- **Peso 63.615 (23 Oct)**, 9.5 centavos weaker, a record close after a record 63.62
  intraday (Manila Times, Filipino Times, BAP data); 7.58% loss of purchasing power this
  year. Remolona: BSP intervenes only a little, to limit inflationary swings.
- **PSEi 5,728.63 (−0.88%)** on the hike and the peso (Inquirer, Bloomberg).
- **KOSPI 5,550.30 (+0.30%)**, a 4% intraday fall reversed as SK Hynix rose 4.42% on
  halting Solidigm's IPO review; **Nikkei 62,693.16 (−0.34%)**.
- **10-year 4.96% (22 Oct, par curve)**, −17bp (StockMarketWatch's table; 24/7 Wall St
  citing Treasury's curve) - held back on 23 Oct on market quotes; 2-year 4.65%, 30-year
  5.29%.
- **FedWatch (23 Oct, tool-cited):** October 7.2%, December 80.5%, from 16% and 90%.
- **As-of date 23 Oct** (PH/Asia Friday close; US series at Thursday 22 Oct).

**Verified, unchanged:** Brent $113.17 and the VIX 19.03 (22 Oct); the US closes of the
22nd; the held-out fees. Iran's claim of seven tankers hit is unconfirmed and disputed
by Washington, so the geopolitics note keeps the confirmed 22 Oct facts.

**Not carried:** the 23 Oct US session (trading when this was built). **Next roll:**
Brent's year-ago base (15 Oct 2025) is at its one-week bound against the 22 Oct settle;
the 23 Oct settle needs a newer base.

**House cleanup:** the orphaned `kospi_20oct_close` and `ust_10y_mkt_22oct` and the
superseded `fed_dec_post_selloff_reads` removed. The v66 mutation run never finished
cleanly - the first crashed when a rebuild rewrote the payload it was reading, the
second was stopped once this roll began editing the engine it copies - so the full set,
D's three included, runs on this build.

## 2026-10-23 — v66: Portfolio D (four funds), and all four portfolios head to head

At the owner's instruction: "Make a portfolio D compose 50% atram nasdaq equity income
with atram global tech, atram asia equity and atram peso money market based [on the]
macroeconomics drivers ..., regional rankings ..., volatility ... and market trend
analysis of 3, 6, and 12 months with 10yrs horizon", and then: "Make all portfolios
to be versus".

**Portfolio D: 20 Money Market / 50 Nasdaq Equity Income / 20 Asia / 10 Global
Technology, 6.80% / −26.4%** (long-run 6.91%; vol 13.12%; ret/DD 0.258). C's pin,
C's rule and C's macro inputs, over those four funds only: 43 mixes under the limits,
18 inside the budget, 2 in the tie - the other is 25 / 50 / 5 / 20 at 6.85% / −27.0%,
and D is the shallower. It is the mix C held from v59 to v62, before Global Health Care
joined the search. Against C: 0.15pp a year less for 0.4pp less drawdown. D's search
is C's loop restricted to the four funds, so nothing is measured twice and D can never
beat C (a check holds both).

How D holds up: unchanged under a flat volatility view and the lower Asia trend figure;
with the rates and oil tilts off, Asia's fee higher or the market trend off, it moves to
25 / 50 / 5 / 20; without Asia's re-rating, to 30 / 50 / 0 / 20 (6.75%). Its worst
shortfall against the best four-fund mix under any one alternative is 0.20pp (no Asia
re-rating).

**All four, versus.** The Portfolios tab now opens on A vs B vs C vs D: four donuts in
two rows, one table of who holds what, and a head-to-head table with the best figure in
each row marked - net CAGR, long-run CAGR, drawdown, volatility, return per drawdown,
P1M after ten years and the three stress drawdowns. A "who wins where" card names the
leader on each measure and sets every pair against every other. The strategic-vs-macro
lens covers all four. C and D keep their own sections, without repeating their donuts.

**Checks:** engine 223 (D's limits, its four funds, its rule pick, its re-derivation,
its what-ifs, subset of C); audit 389 (an independent walk over D's four funds rebuilds
D, its tie and its six what-ifs; the README table has a D column; D's CLAIMS row);
validator 23 (four donuts in two rows; the A-B-C-D tables fit a phone; D's own row);
mutations 36 (D holding a fifth fund, D's weights drifting, a D what-if typed).

**Retired with it:** the audit and validator checks that required "nothing left of
Portfolio D" - written for the old review-pick D (retired in v59), now replaced by
checks that the new D is what it claims and that nothing of the old one returned; the
A-to-B legend and the A-vs-B-only headline table and delta card.

## 2026-10-23 — v65: the AI sell-off rolled in; volatility cut to 2.5; allocations unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research and
re-verify the data and math, funds and fees, net 10-year CAGR and drawdown, market
trend, macro, volatility, regional rankings and the selections from the 22-fund list;
house cleanup.

**A, B and C are unchanged:** A 7.21% / −26.4% long-run (6.91% / −26.6% macro), B
6.88% / −26.0%, C 6.95% / −26.8%. Nothing that moves fund returns changed: the
monetary and geopolitics scores, the two that feed the rates and energy tilts, are
held, and the trend windows end at 30 Sep. The held-out sensitivities re-run to the
same weights.

**Errors found and fixed:**
- **The peso's streak count was disputed.** v64 called 22 Oct "its fourth record close
  in a row" (BusinessWorld); Tribune counts the third, because 20 Oct's 63.09 tied the
  19th's. The page now gives no count.
- **"The Fed pricing has barely moved"** was true of the 22 Oct morning read and false by
  that evening: after the Treasury rally, December read 76-80% against the 90% carried.
  The note now says when the 90% was read and records the later range as not carried.
- **A claim with no guard.** Global Allocation's fee note says "none holds it" - true
  today, false the day a roll put it in a pick. A new engine check (217) holds it to the
  picks, and the 1.50% re-run behind it is now in `model/heldout_sens.py`, not only in a
  scratch script.
- **An orphaned input and a stale toll.** The 22 Oct Asian-session Brent move (+1.7%)
  lost its last quote when the settle was carried and is removed. The Dammam airport
  toll was 1 dead; the civil aviation authority raised it to 2 (four dead, ten injured
  across the two sites).

**Rolled to 22 Oct (US):**
- **S&P 7,663.43 (−1.21%), its worst day since July; Nasdaq 26,008.86 (−2.60%); Dow
  52,867.98 (+0.02%)** - Meta's spending plans and Lam Research's guidance sent chip
  stocks down more than 6%. All three chain to the cent.
- **VIX 19.03 (+14.09%)**, intraday 20.30 (Cboe, Yahoo, Volatility Therapy; 16.68 + 2.35).
  Investing.com's 18.84 is not carried: its same-day table has the 10-year at 5.065%.
- **Brent $113.17 (+$4.35, +4.0%)**, the highest close since 4 May, as Aramco evacuated
  Dhahran. WTI $99.47 (+2.39%), a chain within December, so its
  prior is now typed. Brent +82.8% y/y; its 15 Oct 2025 base is at the one-week bound and
  must be re-anchored next roll (DTN implies 22 Oct 2025 at $62.59, one source).
- **Gulf:** four dead and ten injured in Saudi Arabia on 22 Oct; Aramco's first full
  Dhahran evacuation since July.

**Scores:** Volatility & risk appetite **cut 2.75 → 2.5**, undoing the 21 Oct raise,
which rested on a VIX that has since jumped 14%; not lower, as it is still under its
19.5 long run and its 22.31 high of 16 Oct. Gauge 2.30 → 2.29. Every other driver and
region held; their notes now carry the sell-off, the oil break and the Gulf strikes.

**Verified, unchanged:** held-out fees (US Equity Opportunity, Global AI, Global Bond
Income: no new confirmed fee); Nasdaq Equity Income's look-through (31 Aug, still the
latest JPMorgan sheet); Global Technology's (a 30 Sep sheet is listed, but two reads
disagree on its date and country table, so the 31 Aug sheet stays, valid to 30 Oct).

**Not carried:** the 10-year for 22 Oct (market quotes near 4.96%, about −17bp, the
biggest one-day fall since March 2023; no par curve yet); FedWatch on the 23rd (after
the as-of date); the 23 Oct PH, Korea and Japan closes (not published when this was
built).

## 2026-10-22 — v64: review, fact-check and roll; allocations unchanged

At the owner's instruction: debug, code-review and sanity-check; re-research and
re-verify the data and math, funds, ETFs and fees, net 10-year CAGR and drawdown,
market trend, macro, volatility, regional rankings and allocations; house cleanup.

**A, B and C are unchanged:** A 7.21% / −26.4% long-run (6.91% / −26.6% macro), B
6.88% / −26.0%, C 6.95% / −26.8%. Every change below was re-run through the search.

**Errors found and fixed:**
- **Equity Opportunity's trend (MSCI ACWI) was on one source.** The 2026 quarters were
  ETFreplay's ETF figures (−2.21 / 14.17 / 1.14), a table that also printed a Q4 2026
  that cannot exist yet, and up to 1pp off the index. Their cross-check compared
  quarters ending 30 Sep with an iShares year-to-date figure running to 20 Oct, so it
  checked nothing. Now the index's own quarters: Q1 −3.20%, Q2 +14.93% (Aristotle
  Capital; 11.25% for the half), Q3 +1.6% (Maseco, Goldstone; 13.0% year to date, which
  the four compound to). The audit checks both totals. The trend tilt moves 0.08 →
  0.09, Global Technology's by +0.01pp through the shared z-scores; B's feasible count
  is 198,762 (was 198,748).
- **Health Care's trend cited a cross-check that disagrees with everything else.**
  AAII's "20.7% to 31 Aug" is replaced by iShares' own NAV returns to 30 Sep (−1.96%
  September, 5.93% YTD, 16.81% one year); the PortfoliosLab months give −2.03%, 5.79%
  and 16.98%, within 0.2pp. A new audit check holds them there.
- **The fee standard was read two ways.** Global AI is held out because its listings
  disagree; Global Allocation was admitted at 1.20% while DragonFi lists 1.50%. Re-run
  at 1.50%: A, B and C unchanged, since none holds it at either fee. Recorded in its fee
  note and CLAIMS row; the fund stays at the 1.20% two listings agree on.
- **A stale comment** called the 20 Oct 10-year "PROVISIONAL until FRED publishes it"
  after it had been confirmed; the Fed's H.15 now has it at 5.12.

**Rolled:**
- **Peso 63.52 (22 Oct)**, 15.9 centavos weaker, a fourth straight record close after a
  record 63.545 intraday (BusinessWorld, Manila Bulletin, Manila Times). Withheld in v61
  while only Tribune's "shortly after the announcement" figure existed. YTD loss of
  purchasing power 7.45% (was 7.21%). The record count stays 24 as of 11 Sep:
  BusinessWorld calls the 22 Oct close the 35th record of 2026, GMA the 30th.
- **Treasuries to 21 Oct** on the par curve (Forbes): 10-year 5.13% (+1bp), 2-year
  4.81%, 30-year 5.42%; FRED's T10Y2Y of 0.32 is 5.13 − 4.81. Held back in v61 on
  market quotes alone.

**Verified, unchanged:** J.P. Morgan's 2027 US investment-grade 6.1% and global
aggregate 5.3% (its own press release); the six funds repriced to 1.50% on 14 Sep
(Global Technology, Equity Opportunity, Infra, Consumer Trends, Financials, Health
Care); Global Allocation not among them.

**Not carried:** the US session of 22 Oct (still trading when this was built), so the
S&P, VIX and Brent stay at 21 Oct.

**House cleanup:** the unused `product` import, `PIN_UNIV` and the dead `slide_note`
payload field removed; stale comments rewritten; the page's `FA` alias replaced by
`FALL`, the one list of all funds; the `ust_10y_mkt_21oct` and `usdphp_withheld_22oct`
holding fields retired with the points they held.

## 2026-10-22 — v63: A, B and C chosen from the 22-fund ATRAM list

At the owner's instruction: "Update portfolio A from 22 atram list and maximum growth
10yrs net cagr with minimum drawdown. Update portfolio b and c from 22 atram list based
on macroeconomic drivers ... market trend ... regional rankings ... volatility ... of 3,
6, and 12 months with 10yrs horizon." C keeps Nasdaq Equity Income at 50%, and A stays
on the 10-year long-run returns (owner, the same day).

**The universe, from five funds to eleven.** Every fund on the list is searched once its
fees are confirmed: its trust fee on ATRAM's own page or on two current listings that
agree, and its target fund named with a published charge. That is the standard the
owner set for US Equity Opportunity on 21 Oct, applied to every fund.
- **Added (six):** Global Health Care, Global Infra Equity, Global Equity Opportunity,
  Global Consumer Trends, Asian Multi-Asset Income and Global Allocation. All are built
  by `build_fund()` like the others.
- **Held out (eleven), each with what is missing (`list22_held_out`):** US Equity
  Opportunity, Global Bond Income, Global AI, Global Multi-Asset Income, Global Capital
  Accumulation, Equity High Income, Natural Resources, Gold Equity, Global Financials,
  US Multi-Asset Income and Peso Liquid.

**The picks** (macro view; A chosen on the long-run view):

| | Mix | Forecast | Was (v62) |
|---|---|---|---|
| **A** | 5 MM / 35 Nasdaq Income / 5 Global Tech / 20 Health Care / 35 Infra | 7.21% / −26.4% long-run (6.91% / −26.6% macro) | 6.97% / −26.3% long-run |
| **B** | 5 MM / 35 Nasdaq Income / 15 Asia / 35 Health Care / 10 Infra | 6.88% / −26.0% | 6.77% / −26.3% |
| **C** | 5 MM / 50 Nasdaq Income / 10 Asia / 35 Health Care | 6.95% / −26.8% | 6.80% / −26.4% |

Health Care and Infra do the diversifying work: 0.56-0.64 correlated with the two US-tech
sleeves, against 0.88 between those two. Global Technology falls to 5% of A and none of
B or C.

**How each added fund is built** (CLAIMS.md has one row per fund):
- **Fees:** published trust fees and target-fund charges. Asian Multi-Asset Income's
  target charge is an estimate, Schroders' class A figure.
- **Gross:** sector and theme funds are built on J.P. Morgan's 2027 global equity
  figure with no premium, since the LTCMA publishes regions, not sectors. The two
  multi-asset funds are blended from their legs on the LTCMA's 2027 bond figures
  (global aggregate 5.3%, US investment-grade 6.1% as a proxy for Asian credit).
- **Correlations:** from the 21 Oct review's factor model, now in the engine.
  It reproduces the typed five-fund block within 0.01.
- **Market trend:** two new series, global health care (IXJ) and global equity (MSCI
  ACWI). The multi-asset funds carry their equity market's trend, and their regional
  tilt, at their equity share. Global Infra Equity and Global Consumer Trends have no
  sourced series and carry none.
- **Estimates:** volatility betas, rates and energy sensitivities, regional mixes,
  drawdown-k adjustments and stress shocks, all on the funds' mandates and recorded.

**The search, rewritten.** The old universe was every point of a 21^(n-1) grid,
filtered. That is fine at five funds and impossible at eleven, about 30 million points.
- **Engine:** generates the 322,725 limit-respecting mixes directly (the money market
  plus up to four funds) and measures each with the same arithmetic as `summarise()`.
  The six what-ifs, the frontier and the best ratio come out of the same single pass.
  The build takes about 11 seconds.
- **Tie-break:** the rule's order gained a third key, the lower true drawdown, for
  mixes that print the same drawdown and CAGR.
- **Audit:** re-derives everything with its own depth-first search (22 seconds) and
  rebuilds every added correlation pair from the published factor loadings.

**What the held-out funds would do** (`model/heldout_sens.py`, now in the repo):
- **US Equity Opportunity at its listed 1.20%:** 10% of A, 25% of B, 10% of C.
- **US Equity Opportunity at 1.50%:** none of A, 5% of B, 5% of C.
- **Global Bond Income at its listed 0.90%:** 35% / 25% / 10% if its target charges the
  0.69% institutional rate; 30% of A and none of B or C at the 1.59% retail rate.

The page shows both.

**Found on the way**
- **A count check that hung the engine.** v62's second count of the universe walked
  every grid point; over eleven funds that is 8^11. It is now a dynamic programme.
- **"Global Technology: the deepest drawdown"** stopped being true when Global Consumer
  Trends joined at −80.3%. The Report's heading and bullet now state the rank from the
  data. The engine check now asserts only the claim still typed, "the most
  rate-sensitive".
- **Fixed widths everywhere:**
  - the CLAIMS check compared six weights;
  - number words stopped at "six" and "eight";
  - the validator expected three trend markets;
  - the page had six colours.
  All are now derived from the universe. The page has eleven colour slots.
- **Tables that would not fit a phone at eleven columns:** the transmission table and
  the added-funds table are now a row per fund. The correlation matrix is the full
  11 × 11, compact.
- **What-if weights printed as eleven slash-separated numbers** now name the holdings.
- **A's donut** showed its macro-view figure under a "Long-run view" label. A's own
  10-year long-run figure is now printed beneath it.
- **A mutant that would have gone blind.** Global Dividend's regional score is now read
  from its published mix, so typing `gdiv_mix` wrong would have passed. A check now
  requires the two copies to agree.
- **Mutations:** 34, all caught. m20 is now derived from the real weights; m31-m34
  cover the held-out register, equity shares, factor-model pairs and borrowed trends.
- **The Asia re-rating what-if:** with eleven funds, B's and C's forecasts rise
  without the credit (6.89% and 7.00% against 6.88% and 6.95%). The rule takes the
  shallowest mix inside the tie, and the credit changes which mixes are in it.

Engine 216/216, audit 376/376, validator 22/22 on the published copy, mutations 34/34.
Runbook: step 2b (re-check the held-out funds); invariant 1 extended; lessons 86-90.
Not personal advice.

## 2026-10-22 — v62: the four-fund optimiser retired

At the owner's instruction ("Retire the four fund optimi[ser]"). The internal
four-fund optimum, the old Portfolio B, had been off the page since v56, kept "for
its checks". **Nothing the page shows changes**: A, B and C are 25/30/0/25/20,
30/35/10/25/0 and 20/50/20/10/0 at 6.72%, 6.77% and 6.80%, as in v61.

**Removed.** From the engine: the four-fund enumeration and its feasible set, the
four-fund B and pinned C, the strict-maximum disclosure, the 50%-cap
counterfactual, the Global Technology stub and the tech-sleeve gap, the four-fund
what-ifs and frontier, the four-fund best ratio, and the 5% per-fund floor that
only that rule used. From the payload (about 8.7KB): `optimized`, `pinned`,
`best_ratio`, `stub`, `tech_gap`, `min_sleeve`, `cap_counterfactual`, `what_if`,
`frontier` and `dd_model.optimized_k`. The engine run takes under a second.

**Kept.** The 20/30/25/25 baseline, off the page, as the budget's reference: the
−27.17% budget is its macro drawdown less 2.83pp. A new check rebuilds the budget
from the printed baseline.

**Moved to what the page shows.** The checks on shared machinery now test A, B and
C instead of the four-fund optimum. These cover the zero-shock scenario row, every
scenario and headline drawdown rebuilt from its printed row and published k, each
k as the ex-cash average of its funds, the peso figures, the budget on the column
each pick was chosen on, the what-if helper rebuilding the live B and C, and
diversification. New checks:
- the universe count rebuilt a second way (2,065 mixes);
- every universe frontier point efficient, and B on it;
- the best ratio rebuilt;
- the Asia fee column against its published stress.

The Report's typed Global Technology claims are now tested across all five funds.
Engine 213/213 (was 227), audit 289/289 (was 306), and the mutation set has 30
entries. m2, m5, m6 and m8 were replaced by universe equivalents, and m29 and m30
were added.

**Found on the way**
- **The page's Asia fee stress was typed.** The What-ifs sentence reads
  `universe.what_if.asia_fee_hi.stress_pp`, but only the four-fund what-ifs carried
  it, so the page has shown a typed "0.25pp" fallback since v56. The universe
  what-if now publishes it, and the audit ties it to the column.
- **A number that traced by coincidence.** The bull-case row's "$65" oil passed the
  every-number-traces check only because a 65% weight sat in the four-fund
  frontier. It is now an input (`brent_disinflation`).
- **Two what-if conventions.** The retired helper re-derived the budget on each
  alternative column. The universe what-ifs the page shows hold it at the live
  27.17%, which is also how A is chosen. On 22 Oct the convention decides three of
  the six B answers (vol flat, drags neutral, no re-rating), because 21 mixes sit
  in B's 0.05pp band. The page's convention is kept and now stated in the engine.
- **A new mutant was a no-op.** The first m5 moved 5pp into cash from "the largest
  fund other than the pin". On 22 Oct that fund was cash itself, so the harness
  reported MISSED for a check that works (lesson 80 again). It now never draws from
  cash or the pin, and asserts the mutant differs.
- Three checks were dropped, not moved:
  - "B beats the baseline on return per drawdown" was a fact, not an invariant.
  - "B trails the baseline past the tie only when the baseline breaks the budget":
    the baseline always breaks the budget by construction, so it reduced to the
    budget itself.
  - The disputed Asia quarter's effect on B and C: the page states it from the
    data.
- README: "the same mix the old four-fund C held" dropped. Runbook: step 2 states
  the one budget; lesson 39 names `WHAT_IF_UNIV`; a "100." that rendered as a list
  item was re-wrapped; lessons 83-85 added. CLAIMS: the drawdown k, budget,
  selection rule, floor, cap, frontier and Asia re-rating rows updated. The k row
  had read "A, C and D".

Not personal advice.

## 2026-10-22 — v61: rolled to 22 Oct; BSP's jumbo hike; Gulf escalation; allocations unchanged

Rolled to the Philippine and Asian close of Thursday 22 Oct and the US close of
Wednesday 21 Oct. **A, B and C do not move** (25/30/0/25/20, 30/35/10/25/0,
20/50/20/10/0 at 6.72%, 6.77%, 6.80%): every driver and region score was held, so
no fund forecast changed.

**Rolled (two or more sources unless noted)**
- **BSP +50bp to 5.50%** on 22 Oct, a fourth straight hike and the first half-point
  since February 2023, against a poll in which 20 of 22 expected 25bp; corridor
  5.00-6.00%; next meeting 17 Dec. The BSP catalyst is replaced by the 26 Oct T-bill
  auction, the first after the hike. The Bank of Korea held at 3.00%.
- US, 21 Oct: S&P 7,757.17 (+0.58%, a third straight gain), Nasdaq 26,702.86
  (+1.05%), Dow 52,856.09 (+0.69%); VIX **16.68** (−3.64%), a third close below the
  long run; Brent **$108.82** (+3 cents; Investing.com's 110.15 was intraday); WTI
  **December $97.15** (−0.68%), the front month since November expired at $101.79.
- Asia, 22 Oct: KOSPI **5,533.77** (−3.52%) as chips sold (SK Hynix −5.48%, Samsung
  −4.02%); Nikkei **62,907.84** (−2.65%; a Reuters-based headline's −2.40% does not
  reproduce); PSEi **5,779.73** (−0.72%), ending a five-session rally.
- FedWatch: October hike **16%**, December **90%** (FXStreet 22 Oct 09:12 GMT citing
  the tool), replacing the 16 Oct pair as its five-day bound expired.
- Geopolitics: the US ordered diplomats out of Saudi Arabia after Houthi strikes
  killed three; the New York Times reports US and Israeli strike plans for after the
  midterms. **Held at 1.5** (volume still near 14 mb/d; 1.0 kept for full closure).
  Volatility **held at 2.75** (VIX lower, but Asia sold off and the Gulf escalated).

**Not carried, recorded:** the 22 Oct peso close (63.52 "shortly after the
announcement" vs a 63.545 record intraday; the 21 Oct 63.361 stays); the 10-year for
21 Oct (market quotes ~5.13%, no par curve yet); a 21 Oct VIX futures strip (only a
single-source front-month 18.35), so the vol curve stays at the 20 Oct settlements.

**Errors found and fixed**
- **A date check pointed the wrong way.** The 22-fund review check required the
  review to be dated on or after the as-of date, so it failed the moment the data
  rolled past the day it was run. It now requires the review not to post-date the
  data and to be within 14 days.
- **False precision on the page:** the Report printed FedWatch as "16.0%" and "90.0%";
  odds now print at the reading's own precision.
- **A December WTI prior was a session price.** The $98.28 carried for December on 20
  Oct does not chain to the 21 Oct report ("fell 67 cents to $97.15"); the prior is
  now implied across the roll, as the model's rule says.
- **Stale runbook rules:** "hold all four funds at 5% or more", "no single-fund cap"
  and invariant 1 ("all four funds appear in both portfolios") described the
  pre-v56 model. Rewritten for the one rule over the universe.
- **The page title counted funds** ("Peso Four-Fund Macro Desk", over five funds). It
  is now "ATRAM Peso Macro Desk", which does not go stale when the list changes.

**Confirmed:** Global Dividend's Y-Acc-USD OCF of 1.04% (Investing.com, Cbonds,
Endowus). The money market's interest-rate note is now bound to BSP's rate.

**House cleanup:** the four-fund optimiser (off the page, ~8.6KB of payload, read by
24 engine checks) is kept for now and flagged; retiring it means re-pointing those
checks at the universe and is a change of its own.

Verification: engine 227/227, audit 306/306, validator 22/22 on the published copy,
mutation harness 28/28.

## 2026-10-21 — v60: the list count stated as 22 from 24

The owner confirmed the list: 22 funds, down from 24, with the ATRAM Long Term and
Medium Term Peso Bond funds removed. The page now says "down from 24", and an engine
check requires the arithmetic (22 + the two removed = 24) instead of the looser
"more than the original review's 22". No figure moves. Engine 227/227, audit
304/304, validator 22/22 on the published copy.

## 2026-10-21 — v59: the peso bond funds removed; nothing left of Portfolio D

At the owner's instruction: "Remove from the lists and portfolio allocations the atram
long term and medium term peso bond", and "No more portfolio d".

**The universe is five funds**: Peso Money Market, Nasdaq Equity Income, Asia Equity,
Global Technology and Global Dividend (2,065 mixes within the review's limits). The
same rule re-chose all three:

| | Weights (MM / NQ Inc / Asia / Tech / Gl Div) | Macro view | With the bond fund (v58) |
|---|---|---|---|
| **A** (long-run) | 25 / 30 / 0 / 25 / 20 | 6.72% / −26.4%, 0.255 | 7.13% / −25.8% |
| **B** (macro) | 30 / 35 / 10 / 25 / 0 | 6.77% / −26.3%, 0.257 | 7.12% / −25.7% |
| **C** (NQ Inc 50%) | 20 / 50 / 20 / 10 / 0 | 6.80% / −26.4%, 0.258 | 7.08% / −25.6% |

The bond fund earned 6.16% at 5.8% volatility; without it the drawdown budget is met
with 20-30% cash instead, which costs about 0.35pp a year. C is now the same mix as
the internal four-fund pin: Global Dividend does not enter it.

- **Engine:** the Long Term Peso Bond's spec, inputs (the PH curve, fee, mandate,
  volatility estimate), correlation row, volatility sensitivity, stress shocks,
  look-through, its what-if and its five checks are gone, as is the review's
  best-worst-case record that held 35% of it. The four-fund what-ifs no longer carry
  A and D re-measurements (the universe what-ifs do). The Medium Term Peso Bond was
  never in the engine; it is gone from the review model's list.
- **No more Portfolio D:** the page had shown only A, B and C since v55, but the payload
  key was still `portfolio_d` and the code still said D throughout. Now `portfolio_b`,
  `universe` (was `six`), `b_k` (was `d_k`), `useq_w_b_*` (was `useq_w_d_*`); engine
  names `PB_W`, `UNIV`, `CORR_U`, `ADD_FUNDS`; page ids `donutB`, `pblede`, `pbnote`,
  `pbtab`, `addfunds`. The audit fails if the key, a D label or a D id comes back.
- **The review model, re-run without either bond fund** (its 11 screened funds, money
  market 0.58%, and the page's −27.17% budget - it had carried −27.27%, a budget from
  before the 2027 roll): its long-run pick is 15 MM / 35 Nasdaq Inc / 15 Global Tech /
  10 Global Dividend / 25 **Global Health Care** at 7.06% / −26.3%. Global Health Care
  is not one of this page's funds, so A cannot match it; the page says so. US Equity
  Opportunity at 1.20%: 25% of A, 20% of B, 15% of C; at 1.50%: none of A, 10% of B, 5%
  of C. The list is 22 funds.
- **Page:** the Report's cash section is now "Cash, the only buffer"; the bond what-if,
  the bond slide, its role, look-through and build-up row, and the "35% of B sits in
  one Philippine bond fund" warning are gone; fund counts ("five funds", "2,065
  portfolios") are read from the payload rather than typed "six". Fixed on the way:
  Global Dividend's correlations were read from matrix row 5, which no longer exists
  (now by id); the trend note's Asia clause checked only B's forecast and read "B's 10%
  and C's 20% ... is"; the US Equity Opportunity sentence could print "none of A and
  10% of B".
- **Sources:** four that only supported the bond fund are removed (290 remain).
- **Checks:** engine 227 (bond checks out; a check that no bond fund is left); audit
  G2/G4 rewritten for any fund count (304); validator rows 3, 13, 16, 17 and 22 read
  the fund count from the payload and fail on a bond slide or a D key; mutation
  harness 28/28 (new: the `portfolio_d` key back, a bond fund back in the ids, the bond
  what-if back, A claiming the review's mix).

Research since v57: no new closes (US markets still open at 19:00 UTC). Brent traded
near $110 on the 21st and the 10-year near 5.09% intraday; neither is carried.

## 2026-10-21 — v58: Nasdaq Equity Income's unit class stated

The owner confirmed the holding is the **A PHP unit class** of ATRAM Nasdaq Equity
Income. That is the class the model already priced (1.50% trust fee incl. distribution
fee + 0.35% target-fund TER), so no figure moves; the fee note and the claims row now
name the class, and the D classes' 0.50% is recorded as not held. Engine 231/231, audit
309/309, validator 22/22 on the published copy.

## 2026-10-21 — Scrub v57: money-market fee corrected, Hormuz volume and the curve rolled, B moves on the tie's edge

A full debug, review and fact-check pass at the owner's request. US markets were still
open (17:00 UTC), so the roll is to the 20 Oct US close and the 21 Oct Asian close.

**Errors found and fixed**
- **Money-market fee stale for years (data).** ATRPHMM carried 0.71% "all-in" from a
  superseded KIIDS (trustee ~0.70%). The current KIIDS has 0.57% trustee + 0.01% other
  as a share of average daily NAV; uitf.com.ph and GCash list the trust fee at 0.50%
  p.a. Now 0.58%, carried as components like Asia Equity's. Every portfolio holds 5% of
  it, so every forecast rises about 0.01pp.
- **B moved on the tie's edge (consequence, not a defect).** The fee lifted 5 / 25 / 0 /
  35 / 30 / 5 to 7.138% raw, so the 0.05pp band now starts at 7.088% and v56's B (5 / 20
  / 0 / 35 / 35 / 5, 7.084%) falls 0.004pp outside it. The rule now picks **5 / 20 / 5 /
  35 / 35 / 0 — 7.12% / −25.7%**, 5% Asia Equity in place of 5% Global Dividend. A
  (7.13% / −25.8%) is unchanged; C is unchanged in weights, 7.08% / −25.6%.
- **An engine check asserted a fact about the inputs (runbook 74, again).** "Both Hormuz
  measures are published" required a 20-50% volume loss; Kpler's new week puts it at
  18% and the check failed on a true input. It now requires both measures as fractions
  of their own baselines, and quoted.
- **Page text that was true by luck:** the trend note said "none of A, B or C holds
  Asia Equity" (B now does; the reason is read from the weights); "0.276 → 0.277, 0%
  better" (a gain under 1% now gets a decimal); "C ... with 0.1pp less drawdown: the
  price of holding half the portfolio in one fund" (the clause now follows the signs);
  the US Equity Opportunity sentence used B's 1.50%-fee weight for C; "35% in any one
  and 5% cash" read the floor as a share (now "at least 5%"); the Report's rule steps
  read the tie from the retired four-fund key; "The oil price follows the first
  [volume]" is false now that volume recovered and Brent did not.
- **CLAIMS misattribution (v56):** the 24-fund row credited US Equity Opportunity's B
  and C shares to "the engine's six-fund rule"; they come from the review model with
  the page's tilts, since the engine does not model that fund.
- **A mutation went silent:** m22 typed B's vol-flat weights as 5 / 25 / 0 / 35 / 35 / 0,
  which the fee correction made the TRUE answer, so it mutated nothing. It is now
  derived from the real weights.

**Rolled (cross-checked, two or more sources)**
- US 2-year **4.79%** and 30-year **5.42%** on the 20 Oct Treasury par curve (were 16 Oct
  session readings, 4.715% and 5.434%); FRED's T10Y2Y 0.33 agrees. Both now carry the
  10-year's official-close basis. The 10-year's 20 Oct **5.12%** is confirmed (two
  par-curve republications, the 23 Sep rule) and no longer provisional.
- Hormuz on volume: Kpler, week to 18 Oct, **about 14 mb/d through the Strait with Gulf
  of Oman transfers, 82% of pre-war (preliminary)**; the Gulf's exports by every route
  above 24 mb/d against 23.3. Not like-for-like with the 9.4 mb/d crude-only week to
  14 Oct, so no trend is drawn. **Geopolitics held at 1.5**: one preliminary week,
  Bloomberg has October to date still below pre-war, attacks continue, the deal is
  stalled, and Brent sits within 1% of its five-month high.
- BSP: BusinessWorld's poll, 20 of 22 expect +25bp to 5.25% on 22 Oct, two +50bp.
- The review model re-run with the corrected fee on its own 13-fund pool: A unchanged
  (7.68%, 14 in the tie). US Equity Opportunity at 1.20%: 30% of A, **30% of B** (was
  25%), 25% of C; at 1.50%: **15% of A** (was 5%), none of B or C. Searched over all 22
  with nothing screened, the review model would add 15% Global AI (fee unverified, a
  near-duplicate of Global Technology), which the review screened out.

**Confirmed unchanged:** Brent $108.79 (20 Oct), VIX 17.31 and VIX3M 18.99, S&P
7,712.57, peso 63.361 (record), PSEi 5,821.51, Nikkei 64,621.24, KOSPI 5,735.66, PH CPI
7.2% (core 4.7%), ECB 2.50% and BoJ 1.25% (holds expected), Nasdaq Equity Income 1.50% +
0.35% (JEPQ UCITS), Global Technology 1.50% + 1.04% (also 1.04% for Y-Acc-USD), Global
Dividend 1.50%, Long Term Peso Bond 1.00%.

**Not carried, recorded:** the PH 5-year for 20 Oct — Manila Bulletin 7.678%, the
Treasury's table (as reported) 7.768%, the day's July 2031 bond at 7.830%. The 15 Oct
curve stays until two sources agree. FedWatch stays at its 16 Oct reading: newer
figures (December ~90%, October under 20%) come from one secondary source each.

**House cleanup:** the dead "D only" tag code and set, a duplicate of `six_feasible`
inside the what-if builder, and ~20 engine comments and check names that still said
"Portfolio D" (the payload was byte-identical before and after). The engine printout now
lists the six-fund what-ifs.

Verification: engine 231/231, audit 309/309, validator 22/22 on the published copy,
mutation harness 26/26 (one added: the money-market fee reverting).

## 2026-10-21 — A, B and C chosen by one rule over six funds; B and C on the macro view

At the owner's instruction: "make portofolio b and c based on macro economics drivers
deep analysis, market trend deep analysis, volatility deep analysis, regional rankings
deep analysis of 3, 6, and 12months with horizon of 10yrs. Make the portfolio a, b and c
to max growth 10yrs net cagr with minimum drawdown."

A and B had been fixed weights carried over from the 22-fund review's own model, and C
was chosen over the four original funds only. Now the engine chooses all three, by the
page's one rule (the best 10-year net CAGR after fees inside the −27.17% budget, then
the lowest drawdown within 0.05pp), over every 5%-step mix of the six funds within the
review's limits: at most 5 funds, 35% in any one (C's pin exempt), at least 5% peso cash
(8,775 mixes).

| | Column | Weights (MM / NQ Inc / Asia / Tech / LT Bond / Gl Div) | Macro view | Feasible / in tie |
|---|---|---|---|---|
| **A** | long-run (`net_base`) | 5 / 25 / 0 / 35 / 35 / 0 (unchanged; the review's pick) | 7.13% / −25.8%, 0.276 | 7,197 / 4 |
| **B** | macro (`net_macro`) | **5 / 20 / 0 / 35 / 35 / 5** (was 5 / 35 / 0 / 20 / 35 / 5) | **7.08% / −25.3%**, 0.280 (was 6.91% / −21.8%) | 7,102 / 12 |
| **C** | macro, Nasdaq Inc at 50% | **5 / 50 / 0 / 20 / 25 / 0** (was 20 / 50 / 20 / 10) | **7.07% / −25.6%**, 0.276 (was 6.78% / −26.4%) | 394 / 3 |

B's macro view is the regional ranking and the market trend, each at 3, 6 and 12 months
blended against the 10-year anchor, the volatility curve, and the seven drivers' rates
and energy tilts - the inputs the Macro and Volatility tabs already show. B gives up
the old pick's stress-test objective (best worst case), which the instruction does not
ask for, and gains 0.17pp a year at 3.5pp more drawdown, still inside the budget.

- **Engine:** `six_grid`, `six_ok`, `six_feasible` and three `pick` calls replace the
  fixed weights; new payload `portfolio_c` and `six` (limits, enumeration size, tie,
  the six-fund macro frontier, and `what_if` with B and C RE-CHOSEN and A re-measured
  on every alternative column, the weaker-bond case included). `portfolio_a` and
  `portfolio_d` gain `column`, `band_n` and `n_feasible`; `portfolio_a.is_review_pick`
  publishes whether A is still the review's mix. C's drawdown coefficient now comes
  from its six-fund weights (1.68158, was the four-fund pin's 1.68125). Engine checks
  231 (from 229): the review's-limits check now covers C, and two are new - each pick
  being the rule's pick on its own column, and every six-fund what-if. The two checks
  that still named "Portfolio D" now say B.
- **Page:** "A vs B · one rule, two views"; the lede, rule steps, feasible-set chart
  (now 8,775 six-fund mixes), C's section, Report what-ifs (now B and C re-chosen,
  with the weight order stated once), trend note and the Funds tab's weights read the
  new payload. Fixed on the way: the frontier sentence read "C ... on it" with no
  verb; the "maximise return alone" corner still described one fund at 35% when the
  cap makes it a mix; section 4 of the Report still promised "the A–B gap" in Global
  Technology, which both now hold at 35%; Global Technology's role still read "held
  small"; the bond note still said "the review that picked B".
- **Docs:** README result table and text; CLAIMS rows for A, B, C and the selection
  rule (the review-only row for B is marked superseded); runbook invariant 78.
- **Checks:** audit section G4 re-derives the enumeration, all three picks (feasible
  counts and tie bands included), C's figures and k, the six-fund frontier and every
  six-fund what-if from the payload alone; the CLAIMS check now requires portfolio
  weights in order, not merely present. Validator rows 16, 17 and 22 test the new
  meanings. Six new mutations (C typed back to the four-fund pin, B on the wrong
  column, a six-fund what-if typed, C's k off the old pin, B's band count, a frontier
  point dropped), all caught.

US Equity Opportunity stays out until its trust fee is confirmed: in this rule it would
take 30% of A, 25% of B and 25% of C at the listed 1.20%, and 5% of A, none of B or C,
at 1.50%.

Verification: engine 231/231, audit 309/309, validator 22/22 on the published copy
(v56, payload identical to the repo), mutation harness 25/25.

## 2026-10-21 — Portfolio D relabelled Portfolio B

At the owner's instruction ("change the label of portfolio d to portfolio b now"): the
review's best-worst-case pick, shown as D since it took the retired four-fund B's place,
is now labelled **B** everywhere on the page. Weights and figures are unchanged:
5 / 35 / 0 / 20 / 35 / 5 at 6.91% / −21.8%.

- **Page:** the A-vs-B donuts, the A / B / C table (now in that order), the headline,
  lens, stress and peso tables, the frontier mark, the Report ("Why B"), the trend note,
  the Volatility tab's portfolio k, and each Funds slide's "Weight in A / B / C".
- **Engine:** the bond fund's correlation note ("the review that picked B") and the
  printout; the payload key stays `portfolio_d`, and the internal four-fund optimum
  stays `optimized`, off the page.
- **Docs:** README's result table is A / B / C; the claims rows are relabelled.
- **Checks:** the validator's label row now requires "Portfolio B" and no "Portfolio D".
  Its first version matched "Portfolio B" case-sensitively, but the page prints the
  donut eyebrow in capitals, so the check failed on a true page; the same blind spot
  meant the previous version's "no Portfolio B" test could not have seen "PORTFOLIO B"
  either. Both directions are case-insensitive now. The audit checks the label in the
  page source and README.

Verification: engine 229/229, audit 296/296 (the claims check now also reads A's row),
validator 22/22 on the published copy, mutation harness 19/19.

## 2026-10-21 — The review list is now 24 funds; A and D held until the one fund that would change them has a confirmed fee

Market data unchanged (21 Oct). The owner sent an updated list of 24 ATRAM funds: the
22 plus **ATRAM US Equity Opportunity** (target: Franklin U.S. Opportunities) and
**ATRAM US Multi-Asset Income** (target: Allianz Income and Growth). Both were added to
the review model and both picks re-run on the same search.

- **US Multi-Asset Income** makes neither pick: 5.64% net after 3.06% of fees.
- **US Equity Opportunity** enters both, and how far depends on its trust fee:

| Its trust fee / target charge | A | D (worst case) |
|---|---|---|
| 1.20% listed / 0.85% clean class | 30% (with 5% Medium Term Peso Bond) | 30% (7.11%) |
| 1.50%, Global Technology's fee since 14 Sep / 0.85% | 5% | 15% (7.05%) |
| 1.20% / 1.81% retail class | 0% — A unchanged | 5% (6.96%) |
| 1.50% / 1.81% | 0% — A unchanged | 0% — a 5% satellite moves inside the tie (6.93%) |

The only fee found, 1.20%, is on a uitf.com.ph page about 17 months old; the share class
the feeder holds is not published. A pick that moves this much on one unconfirmed fee is
not a pick to publish. **At the owner's choice, A and D are held** and the page says why
(a note under the A-vs-D lede, bound to the recorded figures). The engine records the
re-run (`review_list_n`, `useq_*`) and checks it is consistent and that neither held
portfolio contains the unconfirmed fund. Seven sources added.

Next step, when the fund's fact sheet confirms the fee: add US Equity Opportunity (and,
for A at the listed fee, the Medium Term Peso Bond) to the engine and apply the rule.

## 2026-10-21 — Portfolio B retired and D in its place; Portfolio A is now the 22-fund review's highest-return pick

Market data unchanged (21 Oct). At the owner's instruction: "Remove portfolio b and
replace it by portfolio d. Update portfolio A using the 22 fund review pick with max
10yrs net cagr growth minus the fund fees with minimum drawdown."

| | Weights (MM / Nasdaq Inc / Asia / Tech / LT Peso Bond / Global Dividend) | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| **A, highest return** (new) | **5 / 25 / 0 / 35 / 35 / 0** | 7.13% | −25.8% | 0.276 |
| C, Nasdaq Income 50% | 20 / 50 / 20 / 10 / 0 / 0 | 6.78% | −26.4% | 0.257 |
| **D, best worst case** (in B's place) | 5 / 35 / 0 / 20 / 35 / 5 | 6.91% | −21.8% | 0.317 |
| *A until today: 20 / 30 / 25 / 25* | | *6.93%* | *−30.0%* | *0.231* |
| *B until today: 20 / 60 / 10 / 10* | | *6.81%* | *−26.5%* | *0.257* |

### 1. How A was chosen

The 22-fund review's own search, re-run today on the corrected inputs (the Global
Dividend fee at 1.50%): about a million mixes of up to 5 funds, at most 35% in any
one, at least 5% peso cash. The rule the owner named: the best base-case 10-year net
CAGR after fees inside the drawdown budget; then, among the 19 mixes within 0.05pp of
it, the lowest drawdown. It did not move from the review's first run: **5% Peso Money
Market / 35% Long Term Peso Bond / 25% Nasdaq Equity Income / 35% Global
Technology**, 7.67% / −25.4% on the review's basis. Like D it is FIXED here and
measured on the page's basis: 7.13% / −25.8%, inside the −27.17% budget.

**Disclosed, not hidden:** A goes OVER the budget (−27.3%) in one of the review's six
stress tests, bonds and tech falling together; D stays inside in all six. A's worst
case is 6.87% against D's 6.91%.

### 2. What changed on the page

- **Portfolios:** A and D side by side where A and B were, one A / C / D table,
  C below. Headline forecast, strategic-vs-macro lens, stress table and peso table
  are A against D. The frontier now marks A, C and D: A and D, from all 22 funds,
  both sit above the four-fund line.
- **Report:** rewritten as "Why D", against A. Every what-if now re-measures A and D
  on its alternative column (they are fixed, so a what-if moves their forecast, not
  their weights) and re-chooses C. New what-if: **the bond fund's own estimates**
  (7.0% gross and 7.5% volatility, the review's case) — A 6.89% / −26.4%, D 6.67% /
  −22.4%. The Global Technology stub and the 50%-cap counterfactual, which described
  B, are gone from the page.
- **Funds:** each slide states the fund's weight in A, C and D; the "D only" tag is
  gone, since A holds the Long Term Peso Bond too.
- **The drawdown budget does not move.** It is still the original 20 / 30 / 25 / 25
  baseline's drawdown less 2.83pp (−27.17%); that baseline is kept only as the
  budget's reference. Measuring the budget from the new A would make it depend on
  the portfolio it is used to judge. Runbook invariant 77.
- The engine still derives the four-fund optimum (B) internally: C is chosen by the
  same rule on the same feasible set, and the checks re-apply it. Nothing on the page
  shows it.

### 3. Found while doing it

- **D's review pick on corrected inputs.** With the Global Dividend fee at 1.50%, the
  review's best-worst-case rule now puts D's 5% in Global Health Care instead of
  Global Dividend (worst case 6.92% against 6.91%, base 7.38% / −21.5% for both —
  inside the tie). D is kept as approved; the swap is offered to the owner, not made.
- **The trend note** said what B and C would hold without the trend; it now gives A's
  and D's re-measured forecasts and C's weights.
- A first validator draft wrote `\b` as a backspace character into its own regex; the
  check that "Portfolio B" is gone could never have failed. Caught on its first run.

### 4. Verification

Engine 228/228 (five new: A and D inside the review's limits, A re-derives, A's
grind-on row, the two picks order as their rules say, every what-if carries A and D).
Audit 295/295 with a new section re-deriving A, every what-if for A and D, and the
weaker-bond case. Validator 22/22, its portfolio rows rewritten for A, C and D and
requiring that no "Portfolio B" remains. Mutation harness 19/19 (two new: A's weights
drift, a D what-if typed).

## 2026-10-21 — The Funds tab shows all six funds; three errors in the Global Dividend fund fixed

Market data unchanged (21 Oct). At the owner's request the Funds tab now covers
every ATRAM fund a portfolio holds: the four of A, B and C, then the Long Term Peso
Bond and Global Dividend funds that Portfolio D adds, each marked "D only".

### 1. What the tab gained

- Six fund slides (was four), each with its return build-up, fees, target and
  Portfolio D weight; the heading and lede count the funds from the payload.
- The side-by-side, fee, look-through and stock-level sections list all six.
- **Long Term Peso Bond** look-through: the fund publishes no holdings, so the PH
  government curve it is priced off is shown (2Y 7.055% · 5Y 7.679% · 10Y 8.016%,
  15 Oct, ADB), with its benchmark, the BPI Philippine Government Bond Index.
- **Global Dividend** look-through: the target fund's top 10 at 30 Sep 2026 (TSMC
  4.0%, Deutsche Boerse, Unilever and Roche 3.4% ...) and its largest countries.

### 2. Errors found, recorded before they were fixed

1. **The fund code was invented.** ATRAM's code for the Global Dividend Feeder Fund
   is **ATRGLDV** (its fund page); the model carried `ATRGDIV`. Renamed everywhere.
   The Long Term Peso Bond has no ATRAM code confirmed, so its slide now prints its
   Bloomberg ticker (PRUPIBA) rather than the model's label `ATRLTPB` as if it
   were ATRAM's.
2. **The trust fee was 0.30pp low.** ATRAM's own page lists 1.50% p.a. including
   distribution fee, and uitf.com.ph has 1.50% for the USD class. The model carried
   1.20% as an ESTIMATE. Now PUBLISHED 1.50%; uitf.com.ph's PHP-class page still
   shows 1.10%, the level before the feeder increases. The page's Method & limits
   now counts one fee estimate, not two.
3. **The regional mix was a guess, and a wrong one.** US 50 / Europe 38 / Asia 12
   was typed as an estimate; the target fund's 30 Sep factsheet puts Germany, France
   and Switzerland alone at 29.7%, and an older listing has the US at 21%. The mix is
   now DERIVED from the country weights (US 24.5 / Europe 60.2 / Asia 15.3), checked
   against them, and published.

**Effect:** Global Dividend net 6.64% → 6.22% (fee −0.30, regional tilt −0.12).
**Portfolio D 6.93% → 6.91%**, drawdown −21.8% unchanged, return per drawdown
0.318 → 0.317 — still 0.10pp above B at 4.7pp less drawdown. The 21 Oct review's
own figures (7.38% / −21.5%) were computed on the 1.20% estimate and are quoted as
recorded.

A first draft of the Global Dividend slide called it "the least US-tech-heavy
equity on this tab" — false beside an Asia fund with no US tech. It now states the
correlations (0.69 / 0.61) against Asia Equity's (0.74 / 0.66), compared in the data.

### 3. Verification

Engine 223/223 (three new: all six look-throughs present, the mix reproduces its
country weights, and the two new look-throughs' freshness). Audit 287/287. Validator
22/22, its fund row now requiring six slides and six rows in every fund table.
Mutation harness 17/17 (two new: the mix back to the guess, the fee back to 1.20).

## 2026-10-21 — Roll to Wednesday 21 Oct and the J.P. Morgan 2027 assumptions: the budget now costs B real return, D leads on this page's own basis, and nine errors fixed

Market data as of 21 Oct (Philippine and Asian closes; US series carry Tuesday 20
Oct, their latest close). Review date 21 Oct. Every fund now runs on J.P. Morgan's
2027 long-term capital market assumptions.

| | Weights | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| A, baseline | 20 / 30 / 25 / 25 | 6.93% | −30.0% | 0.231 |
| B, optimised | **20 / 60 / 10 / 10** (was 25 / 15 / 55 / 5) | 6.81% | −26.5% | 0.257 |
| C, Nasdaq Income 50% | **20 / 50 / 20 / 10** (was 20 / 50 / 25 / 5) | 6.78% | −26.4% | 0.257 |
| D, 22-fund review pick | 5 / 35 / 0 / 20 + 35 LT Peso Bond + 5 Global Dividend | 6.93% | −21.8% | 0.318 |

### 1. The 2027 assumptions, applied to every fund together

- US large cap 7.5% (from 6.7%), EM equity 7.1% (from 7.8%), global equity 7.5%
  (from 7.0%). The edition is an input (`ltcma_edition`), every gross note names it,
  and the 2026 figures are kept as `_prev`.
- Effect: Nasdaq Equity Income gross 9.36% (was 8.74%), Global Technology 11.80%
  (was 11.00%), Asia Equity 9.60% (was 10.30%). Global Technology is now the
  highest-return sleeve, and the baseline holds 25% of it.
- **B trails the baseline by 0.12pp, outside the 0.05pp tie**, for a drawdown 3.5pp
  shallower. The baseline is outside the budget; B is the best the budget allows.
- **D now returns 6.93% at −21.8%**: 0.12pp above B at 4.7pp less drawdown, level
  with the baseline at 8.2pp less. Its weights are unchanged; the page now measures
  them on the same edition the review used, and says so from the data.

### 2. Errors found, recorded before they were fixed

1. **A fact written as an invariant.** The engine check "B gives up no more CAGR to
   the baseline than the tie band", and the same rule in the audit and validator,
   failed on the 2027 roll — on a fact, not a defect. All three now state the rule
   that is true: B may trail past the tie only when the baseline breaks the budget.
   Runbook invariant 74.
2. **"Inside the tie" was typed, twice.** `#vsbase` and the Report lede said "inside
   the tie" whenever B trailed A, at any size. Both are now banded on the tie, and
   the Headline card no longer says the baseline's tech weight "costs drawdown
   without buying return" when it buys 0.12pp. The validator reads both sentences.
3. **The volatility tilt was taken from the unrounded ramp.** −0.454 gave Global
   Technology +0.06 while the page printed −0.45 × −0.122 = +0.05. The ramp is now
   rounded to its published 2dp first; the engine check used Python's banker's
   `round()` where every tilt uses half-up `rnd()`, and the audit allowed 0.011 of
   slack. Both are now exact. Runbook invariant 76; mutation m14.
4. **Asia's ten-year anchor counted the base twice.** Its note cited J.P. Morgan's EM
   assumption "the highest of any equity block" — which IS the Asia fund's base
   return. Anchor 7.5 → 7.0 on the 1–10 research scale, the reason removed; the US
   anchor, which never cited it, holds at 6.5 although its base rose 0.8pp. Runbook
   invariant 75.
5. **D's correlation note was typed** ("0.05–0.14", "about 0.35"). The review recorded
   0.37. Both figures are now bound to `CORR_D` and `pd_review_stress_corr`. Mutation m15.
6. **D's note read the bond fund as `weights[4]`** — position, not identity. It is now
   found by id.
7. **D's note typed the edition** ("measured on J.P. Morgan's 2026 assumptions …
   the 2027 edition the review used is not yet rolled in"), stale the moment this
   roll landed. It compares `pd_review_ltcma` with `ltcma_edition` and is worded
   from the comparison.
8. **"One fee estimate left" and "four named funds" were typed in the markup** after
   D brought a second estimate (the Global Dividend trust fee) and two more funds.
   Both are now counted from the payload ("Two fee estimates", "six").
9. **Small defects:** the Volatility tab printed "The latest close is 0.0% above the
   curve's own spot" at a fresh quote; the Funds slides printed "(-15)" with a hyphen
   for a minus; the Report printed "a 11% gain". A −0.0 volatility tilt is now 0.0.
   D's added funds carry no market-trend tilt, and the page now says so.

### 3. Market roll

- **VIX 20 Oct RESOLVED at 17.31** (−6.13%) by three sources. The single source's
  17.60 that was withheld on the 20th was wrong.
- **Volatility curve re-quoted** at the 20 Oct Cboe settlements, Nov 18.49 · Dec
  18.70; the October contract settled on the 21st. January was not found as a
  settlement and is not carried. Against the 20 Oct VIX3M of 18.99 the curve reads
  −3.66% (the 5 Oct strip it replaces: −4.66%). Blended 19.05, 0.45 below the long run.
- **10-year:** 19 Oct confirmed at 5.15 by two more par-curve sources; 20 Oct 5.12
  carried as PROVISIONAL.
- **FedWatch:** still the 16 Oct pair (14.9% October, 88.9% by December), now AT its
  5-day bound. The next roll fails unless a dated reading of the tool is found.
- **Peso** a record 63.361 (intraday 63.373); YTD loss of purchasing power 7.21%.
  **PSEi** 5,821.51, a fifth straight gain.
- **KOSPI** +3.29% to 5,735.66, 18.1% below 2 Oct; **Nikkei** +0.85% to 64,621.24.
- **Geopolitics:** on 21 Oct Iran's speaker Ghalibaf said Tehran would not trust
  Washington until its conditions for reopening the Strait were met; CENTCOM called
  the mine claims false. Brent rose about 1.5% in Asian trading from the $108.79 settle.
- Look-throughs: no 30 Sep fact sheet found for JEPQ or Fidelity Global Technology;
  31 Aug stays (51 days, inside the 60-day bound).

### 4. Scores

- **Volatility & risk appetite 2.5 → 2.75**: the reason for the last cut — the VIX above
  the long run on spot — has reversed for two closes, on a re-quoted curve.
- **Asia 10Y anchor 7.5 → 7.0** (error 4). Every other driver and region held.
- Gauge 2.29 → 2.30.

### 5. House cleanup, a shorter page

- C's own A/B/C table removed: the A–D table in D's section carries every row.
- Catalysts cut to one or two sentences each; the five-week-old postponed Oman talks
  retired (the mechanism stays).
- Driver and region summaries no longer print a 1–10 score beside a 1–5 tile
  ("Held at 2.0" beside 1.44); the research score stays in each note.
- Words per tab at 412px: Report 1,379 → 1,278, Portfolios 827 → 779, Macro 870 → 855.

### 6. Verification

- Engine 220/220. Audit 285/285 against the v50 payload, 0 warnings. Validator 22/22
  on the published copy. Mutation harness 15/15 caught, two new (m14, m15).

## 2026-10-21 — Add Portfolio D: the 22-fund review pick, measured on this page's basis

Market data unchanged: still the Tuesday 20 Oct closes, review date 20 Oct. This
change adds a portfolio; it does not roll the markets.

| | Weights | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| A, baseline | 20 / 30 / 25 / 25 | 6.74% | −30.1% | 0.224 |
| B, optimised | 25 / 15 / 55 / 5 | 6.76% | −26.3% | 0.257 |
| C, Nasdaq Income 50% | 20 / 50 / 25 / 5 | 6.54% | −25.6% | 0.255 |
| **D, 22-fund review pick** | **5 / 35 / 0 / 20 + 35 LT Peso Bond + 5 Global Dividend** | **6.53%** | **−22.1%** | **0.295** |

D returns the same as C (inside the 0.05pp tie) with a drawdown 3.5pp shallower.
It also has the best return per unit of drawdown of the four, and the shallowest
drawdown in every stress row: Hormuz −40.7% against C's −46.7%, Hawkish −31.7%
against −36.0%.

### 1. What D is

**Where the weights come from:** the owner's 21 Oct review of all 22 ATRAM funds.
- Basis: J.P. Morgan's 2027 assumptions (published 19 Oct).
- Rule: the best worst-case CAGR across six stress tests, staying inside the
  −27.27% drawdown budget in every one.
- Result: 7.38% / −21.5%, 6.91% at worst.

**The weights are FIXED here, not re-optimised.** The page measures them as it
measures A, B and C:
- the same fees, FX drift, tilts, drawdown rule and stress table;
- the J.P. Morgan 2026 assumptions every other fund here still runs on.

The page quotes both numbers, each with its basis.

**The two added funds are built by `build_fund()`, for D only:**
- **ATRAM Long Term Peso Bond Fund (35%)**
  - Fee: 1.00% trust fee (DragonFi).
  - Mandate: average portfolio life ≤ 7 years.
  - Gross: 7.68%, the PH curve's 5-year point at the 15 Oct close (ADB).
  - Volatility: 5.8%, an estimate.
  - Macro tilt: −0.52. Net 6.16% on the macro view.
- **ATRAM Global Dividend Feeder Fund (5%)**
  - Target: Fidelity Funds – Global Dividend.
  - Fees: 1.04% target OCF (Y-Acc-USD, published) plus 1.20% trust fee (an
    estimate).
  - Gross: J.P. Morgan global equity 7.0% − 0.3% dividend drag.
  - Net 6.15% on the macro view.

### 2. Engine changes

- **Optional universe:** `port_vol / port_ret / port_k / port_dd / summarise /
  run_scenarios` now take an optional universe, so D is computed by the same code
  as A, B and C. Called without one, they are unchanged: A, B and C, every
  what-if and all 211 earlier checks reproduce exactly.
- **Six-fund correlation matrix `CORR_D`:** the four-fund block is unchanged. The
  new pairs come from the review's factor model, which reproduces the four-fund
  pairs (0.88 / 0.66 / 0.74) exactly.
- **Stress shocks:** the five stress rows carry shocks for the two added funds.
  These are estimates and are recorded in CLAIMS.
- **Ten new engine checks (211 → 221):**
  - D's weights are on the 5% grid.
  - `CORR_D` extends `CORR`: same block, symmetric, unit diagonal, positive definite.
  - D's CAGR re-derives from its six funds.
  - D sits inside the budget.
  - D's grind-on row reproduces D.
  - The added funds' fees add up.
  - The PH curve is upward-sloping and dated within 14 days of the as-of date.
  - The bond fund's gross is the curve's 5-year point, and its volatility the
    stated estimate.
  - The review is quoted as recorded, with its drawdown inside the same budget.

### 3. Errors found while adding it, all fixed

1. **D's table overflowed a phone screen** (four columns with full peso values);
   D's column was cut off. Shortened to A–D headers and short labels, with peso
   values in millions. The validator now checks that the table fits its container.
2. **A missing full stop** between the bond fund's mandate and its fee note.
3. **The recorded review drawdown was an orphan input:** the page read it through
   a generic loop. It is now used by a real check: the review's own drawdown must
   sit inside the same budget.

**The review that picked D first corrected its own model** (all recorded in the
owner-facing reply):
- FX coupling did not match this engine.
- Its three correlations were off (0.85 / 0.70 / 0.62).
- Bonds and tech had no rate link.
- The bond fund was priced off the 10-year yield and not its ≤7-year average life.
- The Global Dividend target fee used the UK fund's class.
- Drawdowns were tested only on the raw value.
- The search skipped 9 funds untested.
- Two macro tilts were typed by hand.
- The local check ignored the cash limit.
- One stress matrix was not positive definite.

### 4. Not yet done, and flagged

- **This page is on J.P. Morgan's 2026 assumptions.** The 2027 edition (US large
  cap 7.5%, EM 7.1%) makes the Asia note's "EM equity at 7.8%, the highest of any
  equity block" stale. Rolling it in would change B and C, so it is left for the
  owner's decision.
- **The October VIX future settles today (21 Oct).** The next market roll must
  re-quote the strip or drop October.
- **The 16 Oct FedWatch reading** reaches its 5-day bound with that roll.
- **Unverified inputs:** the Global Dividend trust fee, and the bond fund's own
  yield and duration. Check them on the funds' fact sheets.

### 5. Verification

- **Engine:** 221 / 221 checks.
- **Independent audit:** 278 checks, 0 failures, 0 warnings. A new G2 section
  re-derives D's funds, matrix and both views from the payload, and README and
  CLAIMS rows are checked for D.
- **Validator:** 22 rows; the new row 22 checks D's donut, payload weights, budget
  and the A–D table's fit.
- **Mutation harness:** 13 of 13 caught, including D's weights drifting and the
  bond fund priced off the 10-year.
- **Sources:** 6 added, 259 in all.

Not personal advice.

## 2026-10-20 — Roll to Tuesday 20 Oct: a record peso, Asia's selling resumes, a volatility curve that now reads low, and five errors fixed

All markets are Tuesday 20 Oct closes, except the VIX (19 Oct; 20 Oct withheld)
and the 10-year (19 Oct, provisional). The review date is 20 Oct.

| | Weights | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| A, baseline | 20 / 30 / 25 / 25 | 6.74% | −30.1% | 0.224 |
| B, optimised | **25 / 15 / 55 / 5** | 6.76% | −26.3% | 0.257 |
| C, Nasdaq Income 50% | **20 / 50 / 25 / 5** | 6.54% | −25.6% | 0.255 |

Every score held, so no allocation or forecast moved. The gauge is **2.29**.

### 1. Data, 19–20 Oct

- **Equities, 20 Oct**: S&P 7,712.57 (+0.28%), Nasdaq 26,424.82 (−0.02%), Dow
  52,495.88 (+1.02%) on industrial earnings beats, money rotating from tech into
  value; on 19 Oct S&P 7,690.73, Nasdaq 26,430.89, Dow 51,966.03.
- **10-year**: 16 Oct RESOLVED at 5.09% (Fed H.15, FRED). **19 Oct 5.15%,
  provisional** on the Treasury par curve. 20 Oct has only market quotes (5.12%)
  and is not carried.
- **Fed odds**: the 16 Oct FedWatch reading (October 14.9%, December 88.9%) is
  still the latest dated one. Secondary reads on 19–20 Oct agree on the shape,
  not the decimals, and are not carried.
- **VIX**: **18.44 (−7.75%) on 19 Oct**, back below the long-run 19.5. 20 Oct is
  withheld: one source has 17.60. VIX3M 19.60 on 19 Oct.
- **Oil**: Brent 109.55 (19 Oct), then **108.79 (−0.7%) on 20 Oct**, off a
  $111.99 session high, on the Qatar–Pakistan proposal; y/y +75.72%. **November
  WTI expired on 20 Oct at $101.79**; December, the front month from 21 Oct,
  settled at $98.28.
- **Asia**: KOSPI +1.76% to 5,768.01 (19 Oct), then **−3.73% to 5,552.74** (20
  Oct), the lowest close since 7 April and 20.7% below 2 Oct; Nikkei 64,916.70
  then 64,075.42 (−1.30%). **China's Q3 GDP grew 4.5%** against 4.4% expected, on
  exports; September retail sales grew 1.1%.
- **Philippines**: the **peso closed at a record 63.09 on 19 and 20 Oct** (YTD
  loss 6.82%); PSEi 5,806.17, a fourth straight gain. The 19 Oct auction lifted
  bills to **5.992% / 6.229% / 6.444%**, a ninth straight weekly rise; BSP is
  expected to hike to 5.25% on 22 Oct.
- **Hormuz**: the IRGC claims a mined supertanker (17 Oct). On 19 Oct the Houthis
  claimed strikes on Saudi airports and Aramco sites; Riyadh has not confirmed
  them. Kpler counts at least 18 vessels fired on in two weeks. On 20 Oct a
  Qatar–Pakistan compromise was reported and disputed. PortWatch has 4 transits on
  18 Oct. No newer Kpler volume reading than 9.4 mb/d (week to 14 Oct).
- **Funds and fees**: no change found. No fee notice from ATRAM; JEPQ UCITS ongoing
  charges still 0.35%. The 31 Aug look-throughs are 50 days old, inside the 60-day
  bound.

### 2. Scores

Every driver and region held. Volatility stays at **2.5**: the VIX is back under
the long run, but for one session only, and Asia is still selling. Asia's 3M stays
at **4.0** after last week's cut, though the KOSPI fell to a new low for the move.

### 3. The volatility curve now reads low

Re-anchored to the 19 Oct spot, the 5 Oct strip gives 18.19 at three months against
a VIX3M of 19.60: **−7.19%**, inside the ±10% bound but past half of it (−3.04% on
15 Oct). So the model's implied vol and forecast drawdowns run **shallow**. The
superseded 2 Oct board now reads −2.51%: the market has risen to where that board
was. Saxo's 20 Oct brief (October 18.67, November 18.75) points the same way, but
it is one source and covers two contracts, so it is not carried. The latest close
is 18.8% above the strip's spot, under the 20% flag.

**The October contract settles on 21 Oct**, and the "no contract on the strip has
settled" check will fail at the next review by design. That review must re-quote
the strip or drop October. The 16 Oct FedWatch reading reaches its 5-day bound on
the 21st too.

### 4. Errors found and fixed

1. **The page typed the overtaken threshold** ("Past 20%") beside a check holding
   its own 0.20. It is now one engine constant, `STRIP_OVERTAKEN_PCT`, which the
   check uses and the page reads.
2. **The page called a −7.19% gap "a touch shallow".** The wording was signed by
   the residual but not sized. The ±10% bound is now an engine constant
   (`VIX3M_BOUND_PCT`) that the page reads. Past half the bound, the page now says
   the drawdowns run shallow and names the bound.
3. **An unused binding** (`p_vc :=`) in the strip-flag check, left by the last
   roll. Removed.
4. **A new input with no reader** (`wti_next_contract`) was caught by the audit's
   orphan check and removed. The comment already names the contract.
5. **A draft source description would have printed " - +"**, the malformed sign
   the validator rejects. The new insertion guard caught it before it reached the
   page.

Recorded and not carried:

- **KOSPI and Nikkei**: AP's KOSPI 5,539.05 ("−4%") was a pre-close figure, and a
  KuCoin flash's 5,553.08 misses its own points. Investing.com's Nikkei 64,699.50
  for 19 Oct was an intraday snapshot.
- **VIX**: a 17.72 "−2.27" print for 19 Oct was intraday.
- **Philippines**: Context.ph's "364-day 5.278%" is the 35-day cash-management
  bill. A PSEi "+14.98" misses 5,782.70.
- **Brent**: $105.76 is a quote after the news, not a settle.
- **Misdated source**: CNBC's live page dated 19 Oct describes 20 Oct's session.

### 5. Verification

- Engine **212 / 212** checks; one new check covers the withheld VIX session.
  Independent audit: **260 checks, 0 failures, 0 warnings**. Validator: 21 rows,
  all passing on the published copy. Mutation harness: 11 of 11 caught.
- **25 sources added** (253 in all, unique, https). Three existing entries (FRED
  VXVCLS, Investing.com VIX history, Fed H.15) were re-described, not duplicated.
- Every reported move reproduces from the previous close: S&P, Nasdaq (a cent off
  on 19 Oct's points, the prior close's rounding), Dow, Brent, WTI, VIX, KOSPI,
  Nikkei, PSEi, peso and T-bills.

Not personal advice.

## 2026-10-17 — Roll to Friday 16 Oct: a VIX spike past the carried curve, hot producer prices, Brent at a five-month high, and seven errors fixed

All markets are Friday 16 Oct closes; the review date is 17 Oct.

| | Weights | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| A, baseline | 20 / 30 / 25 / 25 | 6.74% | −30.1% | 0.224 |
| B, optimised | **25 / 15 / 55 / 5** | 6.76% | −26.3% | 0.257 |
| C, Nasdaq Income 50% | **20 / 50 / 25 / 5** | 6.54% | −25.6% | 0.255 |

No allocation or forecast moved: the two scores that changed (inflation and
volatility) feed the gauge, not the fund tilts. The gauge is **2.29** (was 2.32).

### 1. Data, 15–16 Oct

- **US producer prices (15 Oct)**: +1.3% m/m in September, the largest since
  March 2022, 6.3% y/y, against about 0.5% expected; core +0.5% / 5.0%.
  **Retail sales** +0.8% against 0.3% (August revised to +1.3%; ex-gas +0.2%).
- **Fed odds** fell anyway: October 14.9% on 16 Oct (from 31.6% after the CPI),
  December 88.9%. Chair Warsh gave no signal.
- **10-year**: 14 Oct's 5.19% CONFIRMED by FRED; 15 Oct 5.10%. 16 Oct has only
  market quotes (5.085%) and is not carried. 2-year 4.715%, 30-year 5.434%.
- **Equities, 16 Oct**: S&P 7,659.44 (−1.09%), Nasdaq 26,140.03 (−2.14%), Dow
  52,002.41 — the worst week for the S&P and Nasdaq since June, on AI-debt fears.
- **VIX**: 16.46 (15 Oct), then **19.99 (+21.45%) on 16 Oct**, intraday 22.31.
- **Oil**: Brent 105.92 (15 Oct) then **109.86 (+3.7%), the highest settle since
  19 May**; WTI 97.97 then 101.41. Brent y/y +77.45% on a base moved one day closer
  to the anniversary (61.91, 15 Oct 2025).
- **Asia, 16 Oct**: KOSPI 5,668.05 (+2.05%), still 19.1% below 2 Oct; Nikkei
  65,324.29 (+1.39%). **Peso** 62.985 after a record intraday 63.23; **PSEi**
  5,782.70 (+2.11%).
- **Euro area**: September inflation confirmed at 3.8% (core 2.5%). ECB on 29 Oct
  added to the catalysts; the 16 Oct HICP item retired.
- **Hormuz**: tankers attacked off Al Jubayl, Saudi Arabia; the IRGC says the
  Strait is "closed". On volume, Kpler had crude through Hormuz at **9.4 mb/d** in
  the week to 14 Oct (about 70% of pre-war), up from 8.5.
- **Funds**: no 30 Sep factsheet from J.P. Morgan (JEPQ) or Fidelity yet; the
  31 Aug look-throughs stand at 47 days, inside the 60-day bound.

### 2. Scores

Inflation **2.25 → 2.0** (the PPI confirmed the CPI; Brent at a five-month
high). Volatility **2.75 → 2.5** (VIX above the long-run 19.5 on spot).
Geopolitics **held at 1.5**: the attacks spread, but the volume measure the note
goes by improved. Monetary held at 2.0 (a December hike is still ~89% priced).
Every region held.

### 3. The volatility curve, overtaken

Friday's VIX (19.99) is **28.8% above the 5 Oct strip's own spot** and above its
December future (18.55). The strip still held on 15 Oct — re-anchored it reads
17.93 against that day's VIX3M of 18.49 (−3.04%), and Cboe's October future
settled 17.42 against the strip's 17.46 — but no 16 Oct settlements or VIX3M were
found. The strip stays in the forecasts, and the page now **flags it as overtaken**
whenever the latest close is more than 20% from the curve's spot. A re-quoted
curve near the long run is the Report's "volatility curve" case (B to 20 / 30 /
45 / 5 at 6.78%, inside the tie).

### 4. Errors found and fixed

1. **A check guarded a market fact, not a defect.** "The December future is above
   the latest VIX close" failed the moment the VIX spiked. The page's wording had
   been signed by the data since 15 Oct, so the claim it guarded no longer existed.
   It is replaced by a check that the strip is flagged when the market has moved
   more than 20% from it.
2. **The drawdown calibration was typed into the page and never checked.** k = 1.65,
   the −20% / −33% anchors and their σ and µ, the 0.50 drift coefficient, the
   √(T/5) scaling, κ = 1.5 and the cash sleeve's 100bp / 0.5y floor are now engine
   data the page reads, and a new check confirms k reproduces both anchors (20.1 and
   33.1 against 20 and 33).
3. **Two fee notes quoted figures with no input** (Asia Equity's 1.17% trustee and
   0.01% auditor fees; Fidelity's 0.80% AMC) — the audit's two standing warnings.
   The components are now fields, the notes are built from them, and a check
   requires itemised parts to sum to the fee. The audit runs with no warnings.
4. **The Report would have printed "0.00% below the $109.86 it reached on 16
   October"** once Brent set a new high. It now says "its highest settle since
   19 May".
5. **The settle high moved and had to be re-anchored**: $109.86 (16 Oct) replaces
   November's $108.75, which is kept as the prior, and a new check requires a moved
   high to be above an older, lower prior.
6. **The VIX intraday high (18.17, 10 Sep) no longer bracketed the closes** once
   the VIX closed at 19.99. Moved to 22.31 (16 Oct).
7. **Dead page code**: a no-op string replace and two redundant aliases in the
   gauge sub-line, left by the last roll.

### 5. Verification

- Engine **211 / 211** (three new checks). Independent audit **257 checks, 0
  failures, 0 warnings**. Validator 21 rows, all passing on the published copy.
  Mutation harness 11 of 11 caught.
- **18 sources added** (228 in all, unique, https); one existing entry
  (thetrading.tools) re-described rather than duplicated.
- Every reported move reproduces from the previous close: S&P, Nasdaq (a cent
  off on points, the prior close's rounding), Dow, Brent, WTI, VIX, KOSPI, Nikkei,
  PSEi, peso. AP's week-to-date points land on 9 Oct for the second time.

Not personal advice.

## 2026-10-15 — Roll to Thursday 15 Oct: a stale Global Technology fee, a hot CPI, Asia's crash, a concise page, and fifteen errors fixed

Asian and Philippine data are Thursday 15 Oct closes; US series carry their latest
close, Wednesday 14 Oct (the page says so beside the as-of date).

| | Weights | Net 10Y CAGR | Drawdown | Return / DD |
|---|---|---|---|---|
| A, baseline | 20 / 30 / 25 / 25 | 6.74% (was 6.84%) | −30.1% | 0.224 |
| B, optimised | **25 / 15 / 55 / 5** | 6.76% (was 6.81%) | −26.3% | 0.257 |
| C, Nasdaq Income 50% | **20 / 50 / 25 / 5** | 6.54% (was 6.57%) | −25.6% | 0.255 |

Neither allocation moved. B is now 0.02pp **above** the baseline, inside the tie;
most of A's fall is the fee correction below (Global Technology is 25% of A, 5% of
B). The gauge is **2.32** (was 2.36).

### 1. Fees: the Global Technology trust fee was a month stale

ATRAM raised the ATRGTEC trust fee **from 1.15% to 1.50% on 14 Sep 2026** (A unit
class), with five other feeders moving 1.20% → 1.50%, under an amended Declaration
of Trust; ATRAM's own fund page lists 1.50%. The model carried 1.15%, marked
"verified", for a month. Corrected: the fund's all-in fee is 2.54% and its net
forecast 7.59% (was 7.96% before this roll). Asia Equity Opportunity is not on the
list; Nasdaq Equity Income was already 1.50%. The fee now carries its previous
value and effective date, and the Funds tab states the change.

Knock-on: the Report's typed heading "Global Technology: the highest return, the
smallest weight" became false — Asia Equity (7.64%) now forecasts above it. The
heading is now "the deepest drawdown, the smallest weight", the rank is computed
on the page, and the engine check asserts only the claims still typed.

Every other fee re-checked: Nasdaq Equity Income 1.50% + 0.35% TER (ATRAM page,
DragonFi); Peso Money Market 0.71% all-in (KIIDS); Asia Equity 1.18% + the 1.55%
estimate (the one estimate left, unchanged); Fidelity W-Acc-GBP OCF 1.04%.

### 2. Data, 12–15 Oct

- **US September CPI (14 Oct)**: 3.7% y/y (+0.6% m/m) against a 3.6% Dow Jones
  consensus; core 2.6% (+0.3%) against 2.5%. Gasoline +34.2% y/y. The page had
  quoted a 3.7% consensus — Admiral Markets' preview, not the survey the print
  was measured against.
- **Fed odds**: October 31.6% late on 14 Oct (from 22%; ~50% intraday), December
  89.7%.
- **10-year**: 9 Oct 5.24% CONFIRMED by FRED; 13 Oct 5.21%; 14 Oct 5.19%
  provisional (par curve). 12 Oct had no close (Columbus Day). 2-year 4.808%,
  30-year 5.517% (14 Oct readings).
- **Equities, 14 Oct**: S&P 7,718.94 (−1.11%, worst since July), Nasdaq 26,692.87
  (−1.88%), Dow 51,621.48. AP's week-to-date points put 9 Oct's Dow at 51,654.95,
  six cents below the 51,655.01 carried then.
- **Asia, 15 Oct**: KOSPI 5,554.22 (−7.57%, circuit breaker), 20.7% below 2 Oct;
  Nikkei 64,425.95 (−4.9%). TSMC Q3 profit NT$763.06bn, +68.7%, above consensus.
- **Peso**: record close 63.06 (15 Oct), the first past 63; intraday 63.15. PSEi
  5,663.17. T-bills 5.845 / 6.171 / 6.351% (12 Oct auction).
- **Oil**: Brent 106.65 / 105.69 / 106.06 (12–14 Oct), +70.0% y/y on a re-anchored
  base (62.39, 14 Oct 2025). WTI 95.09.
- **VIX**: 15.21 / 15.27 / 16.87 (12–14 Oct, +10.48% on the CPI). The 5 Oct strip
  is still the curve (10 days old; no fresher settlements found).
- **Hormuz**: a container ship sunk (13 Oct), more than 20 vessels attacked in
  October, Aramco's Dhahran headquarters hit; Kpler crude through Hormuz 8.5 mb/d
  (week to 12 Oct); PortWatch 2 transits (11 Oct).

### 3. Scores

Inflation **2.5 → 2.25** (the print it was held for came in hot on both measures).
Volatility **3.0 → 2.75** (VIX +10.48%, Korean circuit breaker). Geopolitics
**1.75 → 1.5** (ships sinking, Aramco struck, talks stalled). US 3M **4.25 → 4.0**.
Asia 3M **5.0 → 4.0**, 6M **5.5 → 5.0**: the buyers left, not the earnings; 12M
and the ten-year anchor held. Monetary, growth, earnings, valuation, Europe and the
Philippines held. Every driver and region note was rewritten shorter.

### 4. The page, made concise

Visible words per tab: Macro 1,419 → 871, Volatility 1,000 → 399, Portfolios
1,273 → 597, Report 1,779 → 1,373, Funds 1,273 → 1,061 (mostly the four slides).
Page height at 412px falls by 12% (Funds) to 48% (Volatility).

Method detail — the curve construction, the drawdown calibration, the trend
formula and sources, the strategic lens, the scenario assumptions and "why
not maximise return" — moved into collapsed "how" panels; nothing was deleted
that a check reads. Fees moved above the look-through on the Funds tab.

### 5. Errors found and fixed

1. **The peso table printed "+-5,435" in the gain colour** whenever B ended below
   A: the Δ column hard-coded "+" and green. Now signed by value; the validator has
   a new row rejecting malformed signs, NaN or "undefined" anywhere on the page with
   every collapsible open (it fails on the previous commit).
2. **Global Technology's trust fee**, above.
3. **The Report's "highest return" heading**, above.
4. **"~72% US · ~16% Asia · ~12% Europe by index weight"** was typed into the
   look-through with no source. Replaced by the fund's own published country split;
   the note's "less American than its benchmark" went with it.
5. **"Distributes ~9% p.a."** was typed with no model input. Replaced by the TER
   from the payload.
6. **Numbers typed into markup** — 10.5×, 52% / 28%, 0.88 (twice), 1.55% / 1.50%,
   BSP 5.00% — are now bound to the payload.
7. **The gauge sub-line was typed** ("volatility has stepped back but not stood
   down") and went false the day volatility was cut. Now named from the scores.
8. **The volatility chart labelled the curve's 5 Oct spot "spot VIX"** beside a
   tile showing the 14 Oct close. Now "curve spot 15.52 (5 Oct)".
9. **The gap column printed a hyphen** ("-0.53") where every other figure uses a
   minus sign; two tiles hard-coded "+" (latent). All signed by value.
10. **A check pinned stale prose**: "Hormuz is quoted on oil volume" required
    Goldman's 28 Aug 15.5 mb/d in the note, seven weeks after newer readings. It now
    reads the newest dated measure (Kpler, week to 12 Oct); the Report's Hormuz line
    moved with it.
11. **The FX drift bracket paired August PH CPI with US headline** after both
    September prints existed. Now month-matched: 7.2 − 3.7 = 3.5pp.
12. **The stub sentence said Global Technology "costs nothing in expected
    return"** while its 5% floor cost 0.4pp of drawdown. It now states both, and
    that the minimum weight, not the forecast, keeps it in.
13. **The trend windows end 30 Sep and the page did not say so** while the KOSPI
    was 20.7% below its 2 Oct close. The page now flags any move after the window.
14. **The conclusion said B "raises" or "lowers" the CAGR** for differences inside
    the tie. Inside the tie it now says the forecasts are level.
15. **The 25 Sep correction note** sat atop the Report three weeks on, with a
    payload record nothing else used. Retired; the history is here.

### 6. House cleanup

- **98 inputs and 6 derived fields removed** that nothing read — not the engine,
  not the page, not a note (superseded payrolls, PMIs, August CPI components,
  chip-stock moves, earlier Hormuz flows). Payload 111.5 KB → 103.7 KB.
- Dead page code removed (the correction note, a guard for a missing element).
- Look-through notes shortened.
- **36 sources added** for this roll (210 in all, every one https and unique); two
  existing entries (Fed H.15, Investing.com VIX) re-described rather than duplicated.

### 7. Verification

- Engine **208 / 208**. Independent audit **253 checks, 0 failures**, 2 standing
  warnings. Validator **21 rows**, all passing on the published copy (the viewport
  row needs the host). No JavaScript errors; no horizontal scroll at 412px.
- Mutation harness: **11 of 11** caught.
- B's optimum stays flat: the strict maximum, 25 / 10 / 60 / 5, is 0.05pp higher
  for 0.7pp more drawdown. With the fee correction alone and no rescoring, that gap
  rounds to 0.06pp and the rule takes it — the knife-edge is recorded in CLAIMS.

Not personal advice.

## 2026-10-10 — Roll to Friday 9 Oct: a mis-dated volatility curve caught and re-quoted, the trend channel put on realised risk, and thirteen errors fixed

The market snapshot rolls to **Friday 9 Oct**; the review date is 10 Oct.

- **A, baseline**: 20 / 30 / 25 / 25, at 6.84% and −30.1%.
- **B, optimised**: **25 / 15 / 55 / 5**, at 6.81% and −26.3%. It is still 0.03pp
  below the baseline, inside the tie, with a drawdown 3.8pp shallower.
- **C, Nasdaq Income at 50%**: **20 / 50 / 25 / 5**, at 6.57% and −25.6%.
- The gauge is **2.36**; the drivers are unchanged.

Neither allocation moved. The forecasts moved slightly, mostly through the
re-quoted volatility curve, which lowers every fund's volatility and its
volatility tilt.

### 1. The volatility curve was wrong for its date

**What the curve was.** Since 3 Oct the curve had been built on a futures board
labelled "as of 2 October": Oct 18.65, Nov 19.21, Dec 19.35, Jan 20.38.

**What the test found.** It was tested against the market's 3-month index,
VIX3M, re-anchored to that day's spot:

- on 1 Oct it read −0.3%;
- on 6 Oct it read **+4.4%**;
- on 7 Oct it read **+4.16%**.

It fitted the market of the day before its own date.

**Why the old check missed it.** The only VIX3M reading available then was dated
1 Oct, a day before the strip it was testing.

**What explains it.** The VIX fell 6.6% on 2 Oct. Either the board was a 1 Oct
snapshot labelled 2 Oct, or the futures fell about a point that day. Either way,
it priced the wrong market for five days.

**Fixed.**

- **Re-quoted** to the 5 Oct Cboe settlements: Oct 17.46, Nov 18.14, Dec 18.55,
  Jan 19.33. They read −0.87% against VIX3M on 7 Oct and −0.6% on 6 Oct.
- **A new check** requires the VIX3M reading to be dated on or after the strip it
  tests.
- **The comparison now shifts the curve forward in time**, by the days since its
  quote date, not only in level. Until now only the spot was moved.
- **The superseded board is kept** and measured on the same test, so the page
  states its +4.16% error rather than describing it.

**Effect.** Horizon vols fall to 17.58 / 18.42 / 18.92 / 19.44%. The blend falls
to 18.97, against the long-run 19.5. The volatility tilts move to −0.11pp for
Nasdaq Equity Income and +0.06pp for Global Technology.

### 2. The trend channel scored realised returns against implied risk

Each trend z-score divided a trailing return by **implied** volatility. Implied
vol carries the 3.5-point premium options charge over delivered volatility, so
every z was shrunk by about 18%.

**Fixed.** The divisor is now the realised-equivalent level the model already
publishes: 19.44 − 3.5 = 15.94, times each market's beta. The tilts rise to
+0.12 (Nasdaq-100), +0.15 (Asia ex Japan) and +0.16 (global tech). Global tech's
six-month score now reaches the 5.0 cap.

**Neither portfolio's weights move.** The trend lifts B's forecast by 0.11pp and
C's by 0.10pp.

### 3. A check asserted what the data no longer supported

The engine checked that Asia's disputed second quarter "does not move Portfolio B
or C". On the 10 Oct inputs it does move B, to 25 / 15 / 50 / 10 at 6.82%, which
is 0.01pp from B and inside a five-portfolio band.

Asserting invariance on a flat optimum invites someone to loosen the check. It is
replaced by a bound: the disputed input may move neither forecast by more than
the 0.05pp tie. The page now states the move and its size, and the audit
re-derives both.

### 4. Data rolled to 9 Oct, each figure chained to its prior

- **US equities:**
  - 7 Oct: S&P 7,801.77, Dow −0.66%.
  - 8 Oct: S&P 7,765.36; Nasdaq 27,193.34 (−1.25%).
  - 9 Oct: **S&P 7,811.54, Nasdaq 27,366.17, Dow 51,655.01**.
  - Every close chains to the cent. The S&P's record close is still 7,818.93
    (6 Oct).
- **10-year:**
  - **6 Oct resolved at 5.27** now that FRED has published it; 7 Oct 5.28;
    8 Oct 5.22.
  - **9 Oct 5.24 is provisional** (Treasury par curve; FRED publishes on 13 Oct).
  - Intraday **5.365% on 7 Oct**, the highest since April 2002 but still short of
    that year's 5.379%.
  - The 10-year auction cleared at **5.3%**, the highest since November 2000,
    with 80.3% to indirect bidders.
  - The 30-year reached a high of 5.733%.
- **FOMC minutes:** every participant backed the September hike, and most saw
  another by year-end as appropriate.
- **FedWatch:** still carried at 6 Oct (21.6% / 86.2%). The 9 Oct readings
  (16–18%) came with no dated December figure.
- **VIX:** 15.08, then 15.41, then **14.84**.
- **Brent:**
  - **$104.28** (8 Oct, +4%, on tanker attacks and Hurricane Isaias), then
    **$104.72** (9 Oct).
  - **7 Oct withheld:** the reported moves imply about 100.2, against a 101.90
    print in a daily table.
  - The year-ago base is re-anchored to the exact anniversary, $65.22, giving
    **+60.56%**.
- **WTI:** 88.28, then 91.49, then **91.85**.
- **Peso:**
  - A **record-weak close of 62.90 on 8 Oct**, then **62.801** on 9 Oct.
  - The 62.925 intraday trough of 15 Sep stands.
  - YTD loss of purchasing power: 6.39%.
- **PSEi:** a **2026 low of 5,610.39** on 8 Oct, then **5,700.99** on 9 Oct.
- **Nikkei:** **69,030.92** (9 Oct, −0.02%). A daily table's 68,520.50 for 8 Oct
  is not carried, because Nikkei's own published move contradicts it.
- **KOSPI:** **6,625.93** (8 Oct, −2.62%); Korea was shut on 9 Oct.
- **Samsung's preliminary Q3:** **107.4tn won**, a record, against a 106.1tn
  consensus. **TSMC's September revenue:** +54.6% y/y.
- **Michigan sentiment:** **46.3**, near its record low. Five-year inflation
  expectations rose to **3.5%**.
- **US September CPI:** due 14 Oct with a **3.7%** consensus; now a catalyst.
- **Geopolitics:**
  - At least **12 tankers attacked** in the week to 5 Oct, including one off
    Qatar with casualties.
  - The President pledged **no US strike on Iran before the 3 Nov midterms**.
  - PortWatch counted **4 transits**; the queue was **206**.
- **France:** the OAT–Bund spread is at **~140bp**.

### 5. Scores

- **Europe 3M cut 2.5 → 2.25.** French fiscal stress (a ~140bp spread, a 5.4%
  deficit) has joined the energy shock.
- **Every driver is held**, each with its rationale rewritten to the evidence:
  - Monetary: the minutes said what the dots had, and yields ended below their
    peak.
  - Inflation: expectations worsened, but no print arrived; 14 Oct is the test.
  - Growth: sentiment is near its record low, while activity is still in
    expansion.
  - Earnings: Samsung beat narrowly, and the market sold the news.
  - Geopolitics: attacks spread inside the Gulf, while a US strike is off the
    table until 3 Nov.
- The gauge is unchanged at 2.36.

### 6. Funds and stocks

- **Global Technology look-through, upgraded from sector weights to stocks.** It
  now uses Fidelity's 31 Aug factsheet: TSMC 9.1, Microsoft 6.9, Apple 5.4 and six
  more. The note had said no top-10 list was reachable.
  - The tenth holding, 2.1%, is unnamed in the reachable text and is left out
    rather than guessed.
  - The fund is 53.5% US, against its benchmark's 72%. Re-weighting the regional
    score on it is OPEN, because the full country table is not reachable.
- **JEPQ:** 31 Aug is still JPMorgan's latest sheet; re-checked on 10 Oct.
- **The Asia target's holdings:** the newest list is from April, so the gap
  stays declared.

### 7. Errors found, recorded, fixed

1. **The "2 Oct" VIX strip priced 1 Oct's market** (section 1).
2. **The VIX3M comparison shifted the curve in level only,** not in time.
3. **The VIX3M check accepted a reading dated before the strip.**
4. **Trend z-scores used implied volatility** (section 2).
5. **The Report's "provisional" label was hard-wired** to the 23 Sep market print
   (5.104%). It would have printed that beside the 9 Oct close. A provisional
   point now names its own basis, and a check refuses a basis that is a figure.
6. **An invariance check could not survive a flat optimum** (section 3).
7. **The Global Technology look-through note was outdated:** it said no holdings
   list was reachable, and its sector table was dated by when it was read.
8. **The JEPQ note's "checked" date was a week stale.**
9. **"98 positions" would have traced by coincidence** to JPMorgan's 98% crude
   figure. It now has its own input.
10. **A check used the literal 1.22** where the named beta constant now exists.
11. **The trend note's "none of them over the last three" was ambiguous.**
    Reworded.
12. **The top-level README's result table had no check.** The audit now compares
    it with the payload (new section I2).
13. **The volatility lede quoted a provisional close without saying so.** It now
    carries the same flag as the Report.

Caught before commit, not shipped:

- a note sentence ("5.60% on the 9th") that the 10-year listing check read as a
  10-year close;
- an unverified estimate of my own in CLAIMS, removed.

### 8. Verification

- **Engine:** 208/208 checks.
- **Independent audit:** 247 checks, 0 failures. It has a new README-drift
  section, a VIX3M date rule, and the time-shifted VIX3M re-derivation.
- **Mutation tests:** 11 of 11 caught. Three are new: a VIX3M reading dated
  before the strip, trend sigma moved back onto implied volatility, and B's CAGR
  drifting.
- **Validator:** 19/20 locally; the viewport row passes only on the published
  copy.

## 2026-10-07 — Roll to Tuesday 6 Oct, a market-trend channel, one selection rule for every portfolio, and fourteen errors fixed

The market snapshot rolls to **Tuesday 6 Oct**; the review date is 7 Oct. The owner
asked for three portfolios on a ten-year horizon:

- a baseline;
- an optimised portfolio built on macro sentiment, volatility, **market trend** and
  regional rankings at 3, 6 and 12 months with the 10-year anchor;
- a donut with Nasdaq Equity Income at 50%.

All three are to be picked by "the best and recommended approach to reach max growth
... while controlling the drawdown to minimum". The results:

- **A, baseline**: 20 / 30 / 25 / 25, at 6.84% and −30.2%.
- **B, optimised**: **25 / 15 / 55 / 5**, at 6.81% and −26.4%. It was
  25 / 10 / 60 / 5; **the rule change moved it, not the data**.
- **C**: **20 / 50 / 25 / 5**, at 6.60% and −25.7%, unchanged.
- The gauge is **2.36**.

### 1. One selection rule for every portfolio (owner's instruction)

The 2026-09-29 finding is closed. B took the strict maximum while C took the
lowest drawdown within 0.05pp of its best, so a difference below the model's
precision decided B.

**What changed in the engine.** One function, `pick()`, now chooses every
portfolio: the best CAGR in budget, then the lowest drawdown within 0.05pp. It
chooses:

- B and C;
- the 50%-cap counterfactual;
- the Global Technology stub's counterfactual;
- every what-if, each of which now reports C as well as B.

**The strict maximum stays visible.** It is published beside B as
`optimized.strict`: 25 / 10 / 60 / 5 at 6.86% and −27.1%, so 0.05pp more return
for 0.7pp more drawdown.

**Consequence, stated on the page.** B now forecasts **0.03pp less than the
baseline**: 6.81% against 6.84%, inside the tie. Its drawdown is 3.8pp shallower,
and return per drawdown improves 0.226 → 0.258. Under the strict rule B was 0.02pp
ahead, so the baseline was never meaningfully behind on return. Four passages typed
"better on both axes" or assumed a positive edge:

- the improvement card;
- the "Why not simply maximise return?" paragraph;
- the rationale lede;
- the both-lenses note.

Each is now generated from the numbers.

### 2. A market-trend channel at 3 / 6 / 12 months

**What is measured.** For each equity sleeve, its market's trailing returns to
**30 Sep**:

- the Nasdaq-100, through QQQ;
- MSCI AC Asia ex Japan;
- global technology, through IXN.

**How it is scored.** Each window becomes a z-score against the sleeve's own
long-run drift and volatility. That score maps to 3 + z on 1–5 and is blended
with the regional weights. **The 10Y score is held at 3.0**, because momentum
fades within about a year and partly reverses (Moskowitz, Ooi and Pedersen,
2012). The tilt is (blend − 3) × 0.30, an assumption recorded as one.

**The tilts.** They are +0.10, +0.12 and +0.13pp. **Without the channel neither B
nor C moves**; it lifts B's forecast by 0.09pp and C's by 0.08pp.

**One input is disputed.** Asia's Q2 is +27.7% in Schroders' figure but 25.73%
for AAXJ. It is re-run on the lower figure as `trend_alt`, and neither portfolio
moves.

**Sources are all new.** There are 13 of them. Every quarter is compounded in
code from its months where they are given. The Nasdaq-100's Q2 and Q3 agree with
the index factsheet within 0.01pp.

**Shared betas.** The three market betas (1.22 / 1.05 / 1.30) are now named
constants. The fund volatilities and the trend channel both use them.

**Where it shows.** The page gains a "Market trend" section and a sixth row in
the transmission table. The rationale report gains a "What would change this
view" bullet for it.

### 3. Data rolled to 6 Oct, each figure chained to its prior

- **US equities, 6 Oct:**
  - S&P **7,818.93 (+0.58%), a record** above its August high;
  - Nasdaq **27,599.79 (+0.45%), a record**;
  - Dow **51,521.28 (+0.49%)**.
  - 5 Oct and 6 Oct each chain to the cent.
- **10-year:**
  - 5 Oct **5.31%** (FRED DGS10).
  - **2 Oct resolved at 5.28**: Monday's "+3bp" only fits 5.28.
  - **6 Oct not carried**, because only market-basis quotes exist.
  - **Intraday peak 5.349% on 5 Oct, the highest since April 2002.**
  - The 30-year high moved to 5.69%, also on 5 Oct.
- **FedWatch (6 Oct):** October **21.6%**, December **86.2%**.
- **ISM services:** **54.9**, with prices paid **74.0**.
- **PH CPI (Sep):** **7.2%** against a 6.7% poll; core 4.7%; bottom 30% of
  households 9.0%.
- **PH T-bills (5 Oct):** 5.667 / 5.971 / 6.214%.
- **Peso (6 Oct):** **62.771**, a 6.34% loss this year.
- **PSEi:** 5,743.21 on 5 Oct, then **5,677.12** on 6 Oct.
- **Brent:**
  - **$100.32** (5 Oct, −1.9%).
  - **$100.58** (6 Oct), *recovered*. No settlement story exists; two 7 Oct
    quotes both measure from it. A new check requires two witnesses for any
    recovered settle.
  - Up 55.87% y/y.
- **WTI:** $89.43 (5 Oct). 6 Oct is not carried: two implied settles a cent
  apart.
- **VIX:** 15.52 (5 Oct, +1.4%), then **15.01** (6 Oct, −3.29%).
- **Nikkei:** **70,683.98**, the first close above 70,000 since 1 July.
- **KOSPI:** **6,941.39** (−0.89%).
- **Energy:**
  - Saudi November price to Asia **$5 below**, a six-year low.
  - Petroline at **5.8 mb/d**.
  - A G7 release of **100m barrels** is planned.
- **Hormuz security:**
  - UKMTO: **9 attacks in October by the 6th** against 18 in all of September.
  - The queue off berth is back up to **242**.

### 4. Scores

- **Inflation trajectory 2.75 → 2.5**, on the Philippine print and US services
  prices.
- **Valuation support 8.25 → 8.0**, on records set on a 2002-high discount rate.
- **Philippines 3M and 6M 5.5 → 5.0**: September CPI was the test this note had
  named, and it failed.
- Every other driver and region is held, each with its rationale rewritten to the
  6 Oct evidence. The gauge goes 2.38 → 2.36.

### 5. Errors found, recorded, fixed

1. **The real yield used August CPI** for two days after September's 7.2% was out,
   and the page typed the month ("against August inflation"). Fixed: the payload
   carries the CPI and its month.
2. **The peso slide** typed "August inflation printed 6.1%, a fourth consecutive
   slowdown". It is now a template on the payload.
3. **December FedWatch odds** in the US note had no date. Fixed.
4. **A coincidental trace.** "The poorest 30% of households" traced to an
   unrelated 30. It now has its own input, `ph_cpi_bottom_hh_pct`.
5. **The stub counterfactual tested only the raw drawdown.** FEASIBLE tests both
   the raw and the published one, so the stub could have been measured against a
   portfolio that *prints* over budget. Both are tested now.
6. **The stub counterfactual used the strict maximum.** That compared the stub
   against a rule B no longer uses. Fixed by the rule change.
7. **The 6 Oct inputs had no entries in the sources list.** The page's
   "every number traces to one of these" was false for them. 24 sources are added, and
   FRED's entry now names 2 and 5 Oct.
8. **The top-level README's result table** still showed the 2 Sep build: a 5-year
   horizon, 15 / 45 / 35 / 5, 7.31%. It is replaced with the current three
   portfolios.
9. **The engine's report** printed driver research scores at one decimal (1.75
   showed as "1.8"). This is the defect invariant 56 fixed on the page.
10. **The improvement card** would have printed "+−0.03pp" under "Better on both
    axes at once" once B's edge turned negative. The heading, sign and sentence
    are now conditioned on the data.
11. **"The winner is the one that beats the baseline on both sides at once"** was
    typed in markup and false under the new rule. It is now computed.
12. **The rationale lede** said "a thin return edge" for a negative edge. Now
    conditioned.
13. **Two "1-year" figures** from searches (Nasdaq-100 +34.38%, IXN +58.08%) could
    not be twelve months to 30 Sep on their own monthly series. Not used, and
    recorded in CLAIMS.
14. **Fourteen CLAIMS rows** still carried 2 Oct values the payload had moved past;
    the independent audit flagged each one. All are rolled to 6 Oct with their
    chains.

### 6. Verification

- **Engine:** 205/205 checks.
- **Independent audit:** 237 checks, 0 failures. It has a new section, B1,
  which re-derives every trend figure from the published months. Its section G
  re-derives the one rule for B, C, the strict alternative, the cap
  counterfactual, the stub and all six what-ifs (with C).
- **Mutation tests:** eight deliberate faults, all eight caught.
- **Validator:** two new requirements, the third donut and the trend analysis, so
  it now has 20 rows. They pass 19/20 locally; the 20th, the viewport, is added
  by the host.

## 2026-10-03 — Roll to Friday 2 Oct: fresh VIX curve, Brent across its roll, Monetary up and Growth down, and nine errors fixed

The market snapshot rolls to **Friday 2 Oct**; the review date is 3 Oct. The
allocations do not move:

- B stays **25 / 10 / 60 / 5** (6.78%, −27.2%).
- C stays **20 / 50 / 25 / 5** (6.52%, −25.8%).
- The baseline is 6.76%, −30.3%. The gauge is **2.38**.

### 0. The verification harness was lost and rebuilt

The container was reset between reviews and the scratch harness (independent
audit, requirement validator, dump tool) went with it. The session transcript had
been compacted, so the sources could not be recovered. All three were rebuilt
from scratch:

- **The audit** reads only `model/data.json` and refuses to run if the page's
  embedded payload differs. It re-derives:
  - every fund net from its components;
  - the gauge and the regional blends;
  - the volatility curve, by re-integration;
  - every chain;
  - the full enumeration, feasible set, optimum, near-tie band, Portfolio C, the
    cap counterfactual, all four what-ifs and the efficient frontier.
- **It traces every number in every note to an input** and lists the pairings,
  so a coincidental trace is visible.
- **It fails on any input added since the last commit that nothing reads.**
- **It was proven first against the last committed version:** 173 checks, 0
  failures, matching the old audit's clean result.
- **On the rolled data it runs 182 checks, 0 failures.** Its one warning is a fee
  component quoted from the fund documents.

The validator passes 17/18 locally; the 18th, the viewport tag, is added only by
the host.

### 1. Data rolled to 2 Oct, each figure chained to its prior

- **US equities:**
  - 2 Oct: S&P **7,722.72 (+0.73%)**, Nasdaq **27,190.86 (+1.19%), a record**,
    Dow **51,176.96 (+0.49%)**.
  - The three sessions before are in CLAIMS, every one to the cent.
- **Yields, official closes:**
  - 29 Sep **5.26**, 30 Sep **5.29**, 1 Oct **5.24**.
  - 28 Sep's provisional 5.24 is confirmed by FRED.
  - **2 Oct is withheld**: the candidates are 5.27 and 5.28, and neither is the
    Treasury's own figure.
  - **Intraday peak 5.342% on 1 Oct, the highest since April 2002.**
  - 30-year high 5.632% (30 Sep).
- **Fed odds:** after September payrolls (+29k against 84k, unemployment 4.2%),
  FedWatch has October at **17%**, from 73% on 23 Sep, and December at **66.2%**.
- **Inflation:**
  - August PCE: headline **3.4%** and core **3.0%**, against 3.7% and 3.3%
    expected, partly on a BEA methodology change.
  - Euro-area September flash: **3.8%**, with energy at 18.8%.
  - BSP projects Philippine September CPI at **6.4–7.4%**.
- **VIX:**
  - 28 Sep is **resolved at 16.07**: the next session's −0.2% chains only from it.
  - Then 16.04, 16.34, 16.39 and **15.31 (−6.59%)** on 2 Oct.
- **Brent:**
  - **The front month rolled on 30 Sep**, November to December.
  - 2 Oct settle **$102.25** (December); +0.11% on the week, like for like.
  - **WTI** $91.11.
- **Philippines:** peso **62.535**; PSEi **5,629.03**, a fifth straight loss and a
  2026 low.
- **Asia:**
  - Nikkei **68,309.46**.
  - KOSPI **7,003.74**; Samsung +2.79%, SK Hynix +3.21%.
  - Tankan for large manufacturers **+24**.
- **Hormuz:**
  - Goldman's own Gulf export series is back at **23.3 mb/d**, against its 23.0
    pre-war level.
  - JPMorgan has crude at 98% of pre-war, products at 58%.
  - The queue is down to **147** vessels.

### 2. Expiring inputs re-anchored before their bounds failed

- **VIX futures curve.**
  - Re-quoted: Oct 18.65 · Nov 19.21 · Dec 19.35 · Jan 20.38 (2 Oct). The 4 Sep
    curve was one day from its 30-day stop.
  - One source, so it was tested against VIX3M, which it never saw: **18.54
    against 18.58, −0.22%.**
  - The blend moves 18.88 → **19.40**, so the vol tilts shrink to −0.02pp
    (Nasdaq Equity Income) and +0.01pp (Global Technology).
- **Brent y/y base.** Now **$64.53 (3 Oct 2025)**, one day off the anniversary
  and like for like: December was the front month on both dates.
- **FedWatch.** Re-sourced from the tool itself (CNBC citing it, 2 Oct).
- **JEPQ holdings.**
  - Refreshed to the **31 August** fact sheet; the July sheet had reached 64
    days against the 60-day bound.
  - Tesla in, Lam Research out.
  - The July sector weight is dropped rather than shown beside August rows.

### 3. Scores

- **Monetary policy 1.75 → 2.0**, half of the 23 Sep cut. Both tests the note
  named came in soft and October odds fell to 17%. Only half comes back because
  the long end did not follow.
- **Growth momentum 4.25 → 4.0.** The 23 Sep raise is reversed, as the catalyst
  list said a weak payrolls print would do.
- **Held:** the other five drivers and all four regions.
  - Geopolitics is held because the volume facts improved and the security facts
    worsened, in the same week.

The Monetary raise moves the rates scale from ×2.5 to ×2.333 and lifts every
equity fund's net. **Neither portfolio moves.**

### 4. Errors found and fixed

1. **The page printed January as December.** `vix_fut_dec` was the strip's last
   contract by position, which became January when January joined. The page
   printed "December future 20.38" and "prices 20.38 by December". It is now
   selected by label: 19.35.
2. **Scores shown at the wrong precision.** The Report printed Geopolitics &
   energy as "scored 1.8", and the driver cards printed research scores of
   1.75, 2.75 and 8.25 as 1.8, 2.8 and 8.3. Scores now print at the precision
   they are set.
3. **A Brent comparison across a contract roll.** "Below the $108.75 high" set
   December against November's settle high. `brent_off_high_pct` is now derived
   only within one contract; otherwise the page names the contract the high
   belongs to.
4. **A stale superlative typed into the page.** The Report read "its highest
   since 2007" while the peak moved to a 2002 high. It is now bound to
   `ust_10y_peak_since`.
5. **A mislabelled source.** The sources list called the JEPQ sheet "30 June
   2026" while the look-through used 31 July.
6. **A typed figure in a scenario.** "Hawkish repricing" said the Fed "hikes into
   a 4.1% unemployment rate". It is now bound to the input (4.2%).
7. **A fund note on the previous auction.** The Peso Money Market gross-return
   note quoted the **21 Sep** auction a week after the 28 Sep rates were rolled
   in. It traced only because `ph_tbill_prev` held the old rates. It is now
   bound to the live auction.
8. **Coincidental traces.** The Europe note's "up from 0.7%" (April's IMF figure)
   and the Monetary note's "16 of 18" matched unrelated inputs. Both now have
   their own input: `imf_ea_2026_apr`, and `fed_dots_any_more`, derived.
9. **CLAIMS rows stale before this roll:**
   - worst-case peso values: ₱744k / ₱711k against the page's ₱728k / ₱697k;
   - horizon vols: the old curve's figures;
   - the energy scale: ×1.333 since the 29 Sep raise made it ×1.25;
   - the vessel-count drop: "~93%" where PortWatch's 1 against 85 is 99%;
   - the Asia fund's gap note said only 2023 holdings were reachable, where an
     aggregator now shows 30 April 2026. That is still past the 60-day bound,
     so it stays a gap.

New engine checks:

- every Brent roll must carry the new contract's prior, and only rolls may;
- the curve's spot must be the carried close on its own quote date;
- the latest VIX close may equal the curve's date, never precede it.

The engine passes 193/193.

### 5. Open

- **Portfolio B's selection rule is still the owner's call.** Four portfolios sit
  within 0.05pp of its 6.78%. C's rule would give 25 / 15 / 55 / 5 at 6.73% /
  −26.5%.
- **Philippine September CPI on 6 Oct.** BSP's range sits above August's 6.1%.
  The PH region and the Inflation driver are held until the print.
- **The 2 Oct 10-year** needs a Treasury figure to resolve between 5.27 and 5.28.
- **The euro-area flash** is final on 16 Oct.
- **The harness** lives outside the repo by design. It was lost once; committing
  it is the owner's choice.

## 2026-09-29 — Roll to Monday 28 Sep, Geopolitics raised on volume, and Portfolio B's optimum found not sharp

The market snapshot rolls to **Monday 28 Sep**; the review date is 29 Sep. The
allocations do not move:

- B stays **25 / 10 / 60 / 5** (6.76%, −27.1%).
- C stays **20 / 50 / 25 / 5** (6.46%, −25.7%).
- The baseline is 6.72%, −30.1%.
- The gauge is **2.38**.

### 1. Data rolled to 28 Sep, each figure chained to its prior

- **US equities:**
  - S&P **7,683.69 (−0.77%)**.
  - Nasdaq **26,820.38 (−0.92%)**.
  - Dow **51,481.51 (−0.67%, −347.11)**, which chains to the cent.
- **US yields:**
  - 10-year **5.24%**. This is the official close but **provisional**: only one
    par-curve source has it. Only the latest point may be provisional.
  - The intraday peak moved to **5.25%**; the 24 Sep 5.223% is kept, dated.
  - 30-year **5.57%**, its highest since 2004. 2-year **4.93%**.
- **Brent** settled at **$105.28, +0.92%** (+0.96, chained both ways), after trading
  as high as **$108.83** on the rejection headline. It sits 3.19% below the $108.75
  settle high and is +58.15% y/y.
- **WTI** settled at **$92.60, +0.21%**.
- **Philippines:**
  - Peso **62.545**, 8 centavos weaker; 6.00% YTD loss.
  - PSEi **5,788.87, −0.64%**.
  - T-bills **5.535 / 5.862 / 6.115%**, +10.4 / +4.1 / +7.2bp.
- **Asia:**
  - Nikkei **65,877.62, −0.73%**, after touching 67,035.
  - KOSPI **6,889.74, −2.70%** on its return from Chuseok, with Samsung −5.43% and
    SK Hynix −5.05%.
- **Hormuz queue:** **262 and 233** on the 27th and 28th, the lowest in the series.
  It is published as a range, not scored.
- **FedWatch:**
  - Two secondary reads disagree, **64.2% and 72.3%**. They are recorded as a dated
    range; neither is the tool itself.
  - The 23 Sep 73.0 is at its five-day bound.
- **VIX 28 Sep withheld.**
  - 16.07 (+8.07%) and 16.30 (+9.62%) both reproduce from 14.87, and each has one
    source. That is the situation that published a wrong close on 25 Sep.
  - 14.87 (25 Sep) stays the latest carried close. The note says Monday was up
    either way.

### 2. Geopolitics & energy raised 1.5 → 1.75

The note says to score the Strait on volume. The volume data turned:

- Middle East crude exports hit **12.8 mb/d** in September, the most since the war
  began (Kpler).
- Hormuz flows are running toward **7.4 mb/d** under escort.
- Saudi exports are **5.3–6.0 mb/d**, up from 2.4–3.4 in August.
- The East–West pipeline resumed exports at **~3.5 mb/d** on 28 Sep.

The 26 Sep draft was withdrawn when Trump rejected Iran's plan. On 28 Sep the market
tested that headline: Brent traded to $108.83 and settled only +0.92%.

The score stops at 1.75 because:

- regional exports are still ~6 mb/d below February's 18.8;
- the Strait is escorted, not open;
- there is no deal.

Both portfolios were re-optimised on the new score, and neither moves.

### 3. Errors found and fixed

- **An untraceable intraday high.** The Geopolitics note's "$108.23 intraday on
  24 Sep" had no input behind it. The engine carried one "session high" field, which
  the 28 Sep roll overwrote with $108.83. The audit's trace check caught it.
  - Session highs are now a dated record, `brent_session_highs`.
  - A check requires each one to sit on a series date and at or above that day's
    settle.
- **Brent's reported moves lived only in prose.** They are now an input,
  `brent_reported_moves` (23, 24, 25 and 28 Sep).
  - A check requires every one to reproduce from the previous settle.
  - A second check requires the latest settle to carry one.
- **Saudi August exports were overstated.** The range read 3.1–3.4 mb/d, but
  Kpler's own August figure is **2.446**. It now reads **2.4–3.4**.
- **The 30-year high check rejected a true reading.** It required the high to be
  strictly **above** the reading, so it failed the day the reading *was* the high.
  It is now `>=`, and it still fails a reading above the high.
- **The KOSPI had no chain check.** Its point and percent moves are now both
  reproduced from the pre-holiday close.
- **Stale CLAIMS rows.** Brent, Brent y/y, USD/PHP, the 2-year and the 10-year still
  read 25 Sep; the audit failed all five. The Asia re-rating row still quoted the
  what-if as 40/15/5/40 at 6.32%; on the rolled data it is **25/30/25/20 at 6.33%**.

### 4. Finding: Portfolio B's optimum is not sharp, and B and C use different rules

- **B** takes the single best CAGR inside the budget.
- **C** takes the lowest drawdown within 0.05pp of its best, because a difference
  smaller than the model's own rounding is not worth more drawdown.

Applied to B's own candidates:

- **five** portfolios sit within 0.05pp of B's 6.76%;
- C's rule would pick **25 / 15 / 55 / 5 at 6.71% / −26.3%**;
- that gives up 0.05pp of return for 0.8pp less drawdown.

Every what-if is flat too. Without the Asia re-rating credit, **22** portfolios sit
within 0.05pp of the optimum.

Both results are true under their stated rules. So this is a design inconsistency,
not a false statement, and the choice of rule is the owner's. The page now
publishes the band beside B (Portfolio tab) and beside the Asia what-if (Report). An
engine check requires the band function to reproduce Portfolio C from C's own
candidates. **B is not changed** pending that decision.

### 5. Bounds at their edge on the next roll

- **Brent y/y base:** 22 Sep 2025 is six days off the anniversary today. A 29 Sep
  settle is seven days off, the last that passes; from 30 Sep it fails, so a base
  nearer 30 Sep–2 Oct 2025 must be sourced first.
- **FedWatch 73.0:** it is five days old. Re-source it from the tool or retire it.
- **VIX strip:** it is 25 days old. The hard stop fires at 30, about 4 Oct.
- **10-year 28 Sep:** provisional, and needs a second par-curve source.

## 2026-09-28 — Staleness sweep: stale IMF, euro inflation and payrolls, coincidental traces, and the weekend's rejection

The market snapshot is still Friday 25 Sep; this pass swept every claim by age, then
re-checked the week-old ones. The allocations do not move: B stays **25 / 10 / 60 / 5**
and C stays **20 / 50 / 25 / 5**.

### 1. Stale inputs found and corrected

- **The 25 Sep VIX close published in v41 was wrong.**
  - v41 had **14.85 (−5.24%)**, from one unattributed search summary. Three sources
    give **14.87, −0.80 / −5.11%**, day range 14.68–15.94: Portfolio Terminal,
    PC Thematic and Zacks.
  - Both pairs reproduce from Thursday's 15.67, so the chain check could not tell
    them apart. It tests consistency, not truth. The number of agreeing sources and
    the points descriptor settled it.
- **IMF.** The engine, the Europe note and the Report carried the **April** WEO for
  2½ months after the **July update** superseded it.
  - Global 3.1 / 3.2 → **3.0 / 3.4**.
  - US 2.4 / 2.0 → **2.3 / 2.2**.
  - Euro area 0.7 → **0.9** (2027: 1.2).
  - Advanced economies 1.8 / 1.7 → **1.7 / 1.8**.
  - The Report's "0.7%" was typed into the HTML, where no check could see it. It is
    now bound to the payload.
- **Euro-area August inflation.** The engine held the 3.3% flash; the final (17 Sep)
  was **3.2%**. The note's "excluding energy 2.2%" had no input behind it and is
  replaced by Eurostat's energy contribution (+1.29pp).
- **US payrolls.**
  - July's first print (−23k) was kept for three weeks after the 4 Sep revision to
    **+21k**.
  - An unsourced "12-month average 31,000", equal to June's revised figure and read
    by nothing, was removed.
- **Register rows with impossible provenance.**
  - The Fed funds row cited the 29 Jul statement and a 5 Sep verification for a
    16 Sep hike.
  - The "September FOMC vote" row was stamped verified before the vote.
  - Both are now sourced to 16 Sep (12–0).
- **Refreshed with their sources:**
  - Nasdaq-100 forward P/E, 22.4× as of 25 Sep. A 25× July reading was a different
    date and basis.
  - PH core inflation (August, 4.1%).
  - BSP: no meeting since 27 Aug; the next is 22 Oct, now a catalyst.
  - Hormuz queue, extended to 26 Sep (357–443, oscillating). The "one daily snapshot
    time" claim was false: the briefs stamp different hours.

### 2. Figures that traced only by coincidence

The trace check matched a prose number to *any* input with the same value, so a
dozen figures passed while pairing with unrelated fields:

| Figure in the note | What it matched |
|---|---|
| fuel oil +52% | Asia EPS growth |
| core "from 2.5%" | the ECB rate |
| shelter "from 3.2%" | a VIX move |
| 0.2% consensus | a VIX maturity |
| "52-month high" | Asia EPS growth |
| Saudi output "down ~1.9 mb/d" | Japan's core CPI |
| Samsung −3.5%, SK Hynix −2.2%, Nikkei −1.9%, KOSPI −1.8% | unrelated fields |

- **Verified figures** now have their own inputs.
- **Figures that could not be re-verified were removed:** July food CPI and the
  11 Sep single-stock moves. One source dates that sell-off to the 10th.
- **The Saudi "1.9"** was August's production drop, stated in the present tense a
  month later. September exports are at a wartime high of **5.3–6.0 mb/d**
  (Bloomberg, Kpler).
- **The growth note's "10-year jumped 13bp on 23 Sep"** was on the market basis. On
  the page's official series it is **15bp**. A new check requires every quoted daily
  bp move to equal the series' own change (bite-tested).

### 3. Geopolitics: a drafted raise withdrawn

- **Drafted Saturday:** a quarter-point raise to 1.75 on the Saudi volume recovery.
  Allocations were unchanged at 1.5, 1.75 or 2.0.
- **Withdrawn before publication** once the weekend's news landed:
  - Trump rejected Iran's seven-day plan on the 26th.
  - The WSJ reported he expects strikes to resume after the midterms.
  - Brent traded higher on Monday. Intraday snapshots ranged from +1.7% to +4% with
    no settle, so no Monday figure is quoted.
- **Held at 1.5**, with both facts in the note.
- **A false sentence was corrected:** "not scored at the floor or near it" at 1.5 on
  a 1–10 scale.

### 4. Code review

- **The two date-keyed checks added on the 26th** keyed on day-of-month. They now
  drop ambiguous days, so they will not collide when the series crosses into
  October.
- **The Report's typed verb "holds"** is now neutral wording, so a changed score
  cannot make it false.
- **New staleness guard.** A check now fails once the carried IMF WEO edition is
  over 120 days old. It is bite-tested: the April edition fails at 164 days.
- **Two audit failures from this pass's own edits were caught and fixed.** One was
  an unconsumed input; the other was a register row that bolded the wrong figure.

### 5. Checks

Engine 185/185; independent audit 0 failures; checklist 27/27; validator 18/18 on
the published copy (v42), whose payload is identical to the local build.

## 2026-09-26 — Friday's closes, the 10-year confirmed, and four errors in the checks and prose

Market data now runs to Friday 25 Sep in both markets (no Saturday sessions). The
allocations do not move: B stays **25 / 10 / 60 / 5** (6.76% / −27.1%) and C stays
**20 / 50 / 25 / 5** (6.46% / −25.7%). None of Friday's inputs reaches a forecast:
the VIX spot and the 10-year are context, and the volatility tilt runs off the strip.

### 1. Data refreshed (every move chains off the previous close)

- **Equities:** S&P 7,743.41 (+0.51%), Nasdaq 27,068.72 (+0.48%), Dow 51,828.62
  (+0.93%, +478.64). The S&P and Dow chain to the cent; the Nasdaq's points land one
  cent off, the same prior-close rounding as the 24th.
- **VIX:** 14.85 (−5.24%), falling back as yields steadied.
- **Brent:** $104.32 (−2.14%) as Iran set out a phased Hormuz reopening. An AP line
  that Brent "dropped below $98" matches no settle in the week and is not carried.
- **WTI:** $92.41, November contract (−$2.20, −2.33%). The "−7.87% on the week" in
  the same reports runs off October's settle, across the roll, and is not quoted.
- **10-year, official basis:** 23 Sep **5.12%** (was provisional at 5.10), 24 Sep
  **5.18%**, 25 Sep **5.17%**. 5.01 → 5.17 is +16bp, matching Wolf Street's weekly
  figure. No point is provisional now.
- **2-year and 30-year:** 25 Sep session readings, 4.856% and 5.488%. The 30-year's
  5.501% high of the 24th is kept.
- **Geopolitics prose:** Araghchi's step-by-step reopening timeline, and France's
  pledge of air defences for Yanbu. The score is held at 1.5.
- **Catalysts added:** US August PCE (30 Sep) and September payrolls (2 Oct).
- **FedWatch:** a secondary 75.8% read on the 25th is recorded. 73.0 stays, since it
  is not the tool itself.

### 2. Errors found and fixed

- **The 23 Sep 10-year was provisional at 5.10 and is 5.12.**
  - StreetStats' par-curve row for that date reads 10-year 5.12. Its 2-year (4.90)
    and 30-year (5.40) match that day's market readings, which pins the row's date.
  - Forbes also reads 5.12, and Saxo had "closed above 5.11%".
  - The first pass of this review took CNN's "closed at 5.11%", a press figure, and
    was corrected before publishing.
- **My own edit left "5.11% on the 23rd" in the Monetary note** after the series
  moved to 5.12. The parenthetical beside it was updated; the figure was not.
  - Nothing tied the note's run of closes to the series.
  - A new check now does, for the Monetary and US notes. It was bite-tested with
    5.11 and with a wrong 24th.
- **The VIX chain check rejected a correct print.**
  - "−5.24% to 14.85" off 15.67 gives 14.849, which is 14.85. The check compared
    the reported move with a percentage recomputed from two rounded closes (−5.23%),
    allowing only half a unit of the move's own precision.
  - It now tests the implied level with half a cent for the close's rounding.
  - Bite-tested: a one-session misdating and a 5-cent shift both still fail.
- **The Volatility lede printed "−5.23%" beside a note saying "−5.24%".** The page
  now prints the reported move at its reported precision. The recomputed value is
  published as `vix_latest_chg_pct_calc`.

### 3. Code review of the 25 Sep correction and Portfolio C

- **Portfolio C is re-derived independently in the audit harness** (7 new checks).
  The pinned feasible count (11), the best pinned CAGR (6.47%), the chosen weights
  under the stated rule, the published CAGR/drawdown, the budget, and the zero-shock
  scenario all reproduce.
- **Report generator edge cases.**
  - "The most exposed" covered-call sleeve and its "+" sign were typed; both now come
    from the published sensitivities.
  - The Global Technology fallback sentence claimed "the deepest drawdown"
    unconditionally; it is now conditional on the data.
  - The typed section 4 heading and bullets (highest return, smallest weight, most
    rate-sensitive, deepest drawdown) are now asserted by an engine check.
- **Wording.**
  - "Having run through $108.75" implied Brent went past its high; it now reads
    "below the $108.75 it reached".
  - Portfolio C's stress rows now use the stress table's scenario names.
  - The Valuation note no longer calls Friday's bounce "resuming the de-rating".
- **Housekeeping.** An orphaned "last completed week" comment, whose fields were
  retired, has been removed.
- **Asia re-rating credit.** CLAIMS now records the case for keeping it beside the
  case against: the LTCMA is priced at its own as-of valuation, a year old. It
  stays OPEN, with the what-if published.

### 4. Checks

Engine 183/183; independent audit 0 failures; checklist 27/27; validator 18/18 on
the published copy.

## 2026-09-25 (third pass) — Portfolio C: Nasdaq Equity Income pinned at 50%

Added at the owner's request: a third donut on the Portfolios tab with Nasdaq
Equity Income fixed at 50%. The other three funds are optimised on the same
inputs, grid, floor and drawdown budget as Portfolio B.

- **Rule, published and checked:** take the best CAGR the budget allows, then the
  lowest drawdown among portfolios within 0.05pp of it. 11 candidates fit; the best
  CAGR is 6.47% at 20 / 50 / 20 / 10.
- **Result:** **20 / 50 / 25 / 5**, 6.46% / −25.7%, return per drawdown 0.251 (the
  highest of the three). It costs 0.30pp a year against Portfolio B.
- **Robustness:** without Asia's +1.0% re-rating credit, C returns 6.21% against
  B's 6.16%, so C is the more robust of the two to the assumption that decides B.
- **Checks:** the engine asserts the pin, the grid, the budget and the rule (180/180).
  Headings bind the pin value rather than typing it (checklist G caught a typed
  "50%" on the first build).

## 2026-09-25 (second pass) — The dominant sleeve's return was overstated twice; the allocation moves to 25 / 10 / 60 / 5

This pass re-derived the assumptions set on day one instead of only the market prices.
Two errors had been in the engine since the first build on 2 Sep, both in the sleeve
the optimiser put 70% into.

### 1. Errors found and fixed

- **Nasdaq Equity Income's gross return was typed, and wrong.** The engine carried
  **7.2%** beside a note whose own recipe gives (6.7 + 1.3) × 78% + 0.5 = **6.74%**.
  - The other two equity funds matched their notes, so spot checks passed.
  - The 12 Sep traceability fix had made 78% and 1.3% into inputs so the prose would
    trace, but nothing consumed them.
  - Every gross return is now computed from named inputs, and a check reproduces it
    (bite-tested with the old 7.2).
  - Cross-check: a beta build (JEPQ beta 0.65–0.69, cash 3.0–3.5%, 0.5% premium)
    gives ~6.75–7.1%. 6.74% sits at its low end; 7.2% sat above it.
- **The volatility rise was counted twice.** Every base return is a long-run (LTCMA)
  return, which already assumes long-run volatility, yet the volatility tilt was
  measured from today's spot:
  - Nasdaq Equity Income was paid +0.96pp for volatility rising to a level its base
    already assumed, and its note even credited the same rise ("earned back as
    implied vol rises 14.1 → 19.4").
  - Global Technology was charged −0.56pp for it.
  - The tilt is now the curve's gap to the long-run 19.5: −0.62 points, so −0.13pp
    and +0.08pp.
  - Checks require the long-run reference and reject a base note that credits a
    rise from spot.
- **The frontier chart drew its edge above the optimum.** It plotted the best
  portfolio in each whole-percent drawdown bucket. The −27 bucket was won by
  [25, 5, 65, 5] at −27.8%, over the budget, so the line ran above the optimum the
  page says sits on it. The chart now plots the efficient set, and checks assert
  efficiency and that the optimum is on it; the audit rebuilds the set
  independently.
- **Asia Equity's target is a Hong Kong unit trust,** not the Luxembourg SICAV the
  page said (HK ISINs, JPMorgan Funds (Asia) Ltd). The claim that its 1.55% fee
  estimate "errs high" is withdrawn: HK unit trusts typically add trustee and admin
  costs, so the true figure is more likely higher.
- **The Report was written around the old answer.** "One sleeve carries the
  portfolio", "let that sleeve carry the portfolio" and "cash goes to X%: drawdown
  control comes from the equity mix" all went false at once. The Report is now
  generated from the allocation, sentence by sentence, with a dated correction
  notice.

### 2. Result

| | Before | After |
|---|---|---|
| Nasdaq Equity Income net forecast | 8.00% | **6.45%** |
| Asia Equity / Global Technology | 7.53% / 7.10% | 7.53% / **7.74%** |
| Optimised | 15 / 70 / 10 / 5, 7.46%, −26.9% | **25 / 10 / 60 / 5, 6.76%, −27.1%** |
| Baseline | 7.06%, −29.9% | 6.72%, −30.1% |

The return edge over the baseline is now thin (+0.04pp); most of the improvement is
risk (3.0 points less drawdown).

### 3. Still open, and published as such

- **The Asia +1.0% re-rating credit** overlaps the LTCMA's valuation component and
  the Valuation driver in the regional tilt. Without it the optimiser holds
  **40 / 15 / 5 / 40 at 6.32%**, below the baseline. It is kept this pass: removing
  it consistently means re-deriving Global Technology's −1.2% de-rating and the
  regional layer, a redesign rather than a fix. The Report names it as the
  assumption that decides the allocation.
- **Asia's fee:** +0.25pp keeps the weights and costs 0.15pp (6.61%).
- **Global Technology's target share class** is unverified (W-Acc-GBP OCF used).
- **Re-verified this pass:** LTCMA 2026 US large cap 6.7% and EM 7.8%; the ATRAM
  Nasdaq feeder's 1.5% trust fee.
- **Unreachable:** ATRAM/Seedbox documents, the LTCMA cash figure, and the JPMorgan
  HK fact sheet.
- **No 25 Sep US close:** the only "close" found repeats 24 Sep to the cent.
- **Harnesses:** engine 178/178, audit 0 failures, checklist 27/27, validate 18/18
  on the published copy.

## 2026-09-25 — The VIX series was filed a day late for a week, and the page's volatility story was built on it

### 1. Errors found and fixed

- **VIX series misdated from 16 Sep (the big one).** 16.93 on the 16th was a
  pre-decision intraday quote; the close was **17.71** ("rose 3%"). From the 17th,
  every close had been filed one session late. Corrected series: 17.71 (16th) ·
  15.44 (17th) · 14.81 (18th) · 14.87 (21st) · 14.21 (22nd) · **15.18 (23rd)** ·
  **15.67 (24th)**. On these dates every reported move reproduces from the previous
  close. That includes the two 17 Sep descriptors ("nearly 13%", −12.8%) the last
  review had discarded as "not reconciling": both are the 17th's move off 17.71.
  - **Knock-on:** "VIX fell on the day yields jumped" was false. On 23 Sep the VIX
    **rose** 7% with the 10-year's jump, the ordinary pairing. The Volatility
    heading, intro, driver note and summary were all written on the error, and all
    are rewritten. The score holds at 3.0.
  - **New checks:** each session's reported move is now an input
    (`vix_reported_moves`), and a check requires it to reproduce from the previous
    close in the series; it fails against the old series (bite-tested). A second
    check makes any "VIX fell/rose" in the prose agree with the sign of the latest
    move.
- **Volatility tiles.** "Spot VIX" showed the curve's 4 Sep spot (14.32) for three
  weeks. The "30-day range 13.80–16.82, avg 15.28" was typed on about 2 Sep and
  never rolled, so it excluded the 10 Sep close of 17.84 and the intraday 18.17.
  Spot is now the latest close; the range is derived from the dated series, and
  the intraday extremes carry dates plus a check that they bracket the closes.
  The `vix_1m_*` fields are retired.
- **Peso misdated.** The 24 Sep review filed Tuesday's 62.725 as Wednesday's
  close and called the 24th "a centavo weaker after a flat 23rd". BusinessWorld's
  sequence is 62.725 (22nd) → **62.585 (23rd, a two-week high)** → 62.735 (24th,
  −15 centavos). The prior is now dated, and the reported centavo move is checked.
- **Fed odds undated.** The October FedWatch reading's date lived only in a
  comment, the defect every other series was cured of on 21 Sep. It is now a field
  with a lag bound.
- **Peak check enforced a misquote.** It formatted the superseded 10-year peak to
  2dp, which would have required quoting 5.135% as "5.13%". It now uses the
  value's own precision.
- **Report ordering.** "The 10-year ended at 5.10% … after an intraday 5.223% on
  24 September" read as the close coming after a later high. Both dates are now
  bound.

### 2. Data: 24 Sep US closes, 25 Sep PH and Japan

| Series | New | Notes |
|---|---|---|
| S&P / Nasdaq / Dow | 7,704.13 / 26,939.37 / 51,349.98 | −0.02 / +0.01 / −0.31%, flat; chains |
| Brent | $106.60 (+3.4%) | session high $108.23 on Houthi missiles at Yanbu (all intercepted); TE's 106.39 also chains but is a feed snapshot |
| WTI (Nov) | $94.61 (+2.7%) | a true chain this time, no roll |
| 10-year | peak 5.223% (24 Sep) | 23 Sep close stays provisional at 5.10; two secondary sources say 5.12, still unconfirmed |
| 2-year / 30-year | 4.941% / high 5.501% | 30-year's highest since June 2004 |
| PSEi | 5,825.97 (+1.67%) | chains |
| USD/PHP | 62.465 (+27 centavos) | chains; year-to-date loss 5.88% |
| Nikkei | 66,364.20 (+1.30%) | the syndicated 66,345.07 was a 14:56 intraday print |

- **Scores and allocation:** no driver score changes. The 24th moved the long end,
  not the October odds; the Houthi missiles missed; Iran's seven-day Hormuz offer
  is conditional, and the Strait is still closed. The gauge stays 2.37 and the
  allocation stays **15 / 70 / 10 / 5**, 7.46% / −26.9%.
- **Harnesses:** engine 174/174, audit 0 failures, checklist 27/27, validate 18/18
  on the published copy.

## 2026-09-24 (fifth pass) — Concision, and four sentences that had gone false

### 1. The page, shortened

Visible words by tab, before → after (fold-outs closed):

| Tab | Before | After |
|---|---:|---:|
| Macro | 3,371 | 768 |
| Volatility | 1,417 | 960 |
| Funds | 1,395 | 1,230 |
| Portfolios | 1,094 | 879 |
| Report | 2,420 | 1,595 |
| **Total** | **9,697** | **5,432** (−44%) |

- Each driver and region now shows a one-line summary; the full note sits under a
  **Why** fold-out, unchanged. A new check fails if a summary quotes a number its
  full note does not contain.
- The Report was rewritten end to end, with every bound id kept; history
  narration (the oil-withholding story, the 15 Sep dating note, the cap timeline)
  was cut from the page. It stays here and in CLAIMS.
- Scenario, catalyst and look-through notes were shortened in the engine. Dead JS
  bindings (`od1*`, `od2*`, `wtiexpd`, `brdisp`) were removed.

### 2. Errors found while cutting

- **Funds, look-through:** "security-level holdings … are not reproduced here"
  directly above a JEPQ top-ten table. The sentence now points to the holdings.
- **Volatility, ramp note:** "spot has since risen toward it, which would narrow
  the ramp". It was true on 18 Sep. On 23 Sep spot (14.21) is *below* the curve's own
  spot (14.32). The note now says only what stays true: the ramp changes when the strip
  is re-quoted.
- **Volatility, curve age:** "(-0.11 from the latest close)" read as the curve's
  spot sitting below the latest close; it is 0.11 *above*. It is now worded rather
  than signed, with an ASCII hyphen where the page uses U+2212.
- **Report lede:** set a 23 Sep spot against a December future without saying the
  future is a 4 Sep quote ("still prices"). Both dates are now bound on the line.
- **Portfolios:** the baseline's "combined 55%" in US tech was typed; it is now
  derived from the baseline weights.
- **Conclusion:** "a 17% gain in the thing that actually compounds". A return-to-
  drawdown ratio does not compound, so the phrase was cut.
- The first edit reused a helper name from another scope (`dm`), which threw, and
  the fix's `sed` briefly renamed the other one too. `validate.js`'s JS-error row
  caught both before anything was published.

### 3. Re-verified, unchanged

- **JEPQ top ten:** JPMorgan's 31 July sheet is still the latest published.
- **VIX futures strip:** still 4 Sep, 20 days old against a 30-day bound. Cboe and
  vixcentral are unreachable from the build host, and the one secondary figure found
  repeats the 4 Sep levels, so it corroborates the strip rather than refreshing it.
- **US 10-year, 23 Sep:** still provisional at 5.104%. Treasury, FRED and the
  aggregator are all unreachable. Reporting ("toward 5.1%", intraday above 5.12%)
  is consistent.
- Engine 163/163, audit 244/0, checklist 27/27, validate 18/18 on the published
  copy. Allocation unchanged: **15 / 70 / 10 / 5**, 7.46% / −26.9%.

## 2026-09-24 (fourth pass) — The requirement validator was checking the wrong panel, and the T-bill curve was 22 days old under today's date

### 1. Every requirement, validated with a verdict

`validate.js` (scratchpad) was rewritten as a strict validator: one PASS/FAIL row
per user requirement with the evidence it was judged on, non-zero exit on failure,
run against the **published** page (the host supplies the viewport). The old one
dumped JSON with no verdict, and five fields had read `false` for weeks without
anyone acting:

- three because it read `document.body.innerText` **after** visiting every tab —
  only the last, visible panel — so the own-target, correlated-sentiment and
  volatility-math checks never saw the text they looked for;
- two because they looked for "Net 5y CAGR" and a "5Y" region key, labels the
  10-year mandate retired on 8 Sep.

All five were harness faults, not page faults — confirmed on the page itself. The
new validator's first run also produced three false failures of its own (a
composite row counted as a driver, holdings rendered as rows not table rows, a
hidden panel's text losing its CSS uppercase), each traced to the selector and
fixed rather than loosened.

### 2. Requirement 6 was only partly met: ETF and stocks

"Slides of each fund, ETF and stocks with forecast net 10Y CAGR minus fees and
expected drawdown": the slides carried the fund level only.

- **Target fund (ETF / SICAV) level** now on every slide: the same exposure net of
  its own charge only — the feeder's forecast with the feeder fee added back, its
  drawdown from the same k and volatility. Nasdaq Equity Income 8.00% → target
  **9.50%** (−30.8%); Asia Equity 7.53% → **8.71%** (−38.4%); Global Technology
  7.10% → **8.25%** (−57.2%); money market: no target fund. Derived and checked
  (bite-tested), not a separate estimate.
- **Stocks**: the look-through holdings stay; the page now states why no per-stock
  10-year forecast is shown — no authoritative source publishes one, and inventing
  one would break the sourcing requirement.

### 3. Data: the PH T-bill curve

5.138 / 5.517 / 5.717% had not changed since the dashboard was built on **2 Sep**.
Since 13 Sep the look-through labelled them with the page's as-of date as "the live
curve", and CLAIMS called them verified on 5 Sep. The 21 Sep auction: **5.431 /
5.821 / 6.043%** (+8.3 / +4.0 / +12.1bp on the week, each chained to the prior
auction in code). Now dated by auction with a two-cycle age bound — reverting the
label to the page date, or the rates to 2 Sep, both fail (bite-tested). Knock-ons:
Sharpe-style ratios fall (optimised 0.128 → 0.104); the real 364-day yield is
**−0.06%**, barely negative; the Report's hard-typed "T-bills at 5.14% to 5.72%" is
now bound; the money market's 4.85% path assumption is held and flagged as
carrying a small upward bias rather than silently re-fitted. Allocation unchanged:
**15 / 70 / 10 / 5**.

### 4. Smaller corrections

- The Valuation note said "today added to it" of the 23 Sep session, a day old.
- The stub-cost fallback carried typed history ("0.15pp a week ago … until
  today") that would print false text if the cost returned to zero.

`engine.py` **162/162** · `audit.py` **0 failures** · `checklist.js` **27/27** ·
`validate.js` **18/18** against the published page.

## 2026-09-24 (third pass) — The dominant sleeve's drawdown multiplier double-counted its own cushion; the allocation moves to 15 / 70 / 10 / 5

### 1. An error in the model, found because the cap removal made it load-bearing

The income sleeve (ATRQIAP) carried a drawdown k of **1.55**, below the 1.65
anchor, on the reason that "realised drawdowns run shallower than the raw
volatility implies". But k multiplies the sleeve's *own* volatility, which is
already JEPQ's — 0.681× the raw Nasdaq-100 — and the option premium is already
in its return. The same cushion was counted three times. Covered calls are
negatively skewed (capped upside, full downside), which argues against a lower
k, not for one. **Set to the 1.65 anchor** rather than to a higher figure this
model has no measurement for.

| | Before | After |
|---|---|---|
| Optimised | 15 / 75 / 5 / 5 · 7.48% · −25.4% | **15 / 70 / 10 / 5 · 7.46% · −26.9%** |
| Baseline | 20 / 30 / 25 / 25 · 7.06% · −29.1% | 20 / 30 / 25 / 25 · 7.06% · **−29.9%** |
| Drawdown budget | −26.27% | −27.07% |
| Old 50% cap would choose | 15 / 50 / 30 / 5 · 7.36% · −25.8% | 15 / 50 / 30 / 5 · 7.36% · **−26.9%** |

Why it matters now and did not before: at 30–50% of the portfolio the
adjustment moved the result a little; at 75% it set it. The 70/75 boundary is
thin — 15 / 75 / 5 / 5 misses the budget by 0.06pp — so the income sleeve's
estimates carry this allocation, and the page now says so.

**Sensitivity of the allocation to that sleeve** (run before the fix, so read the
directions, not the digits): vol factor 0.681 → 0.81 moves it to 20 / 65 / 10 / 5;
→ 0.90 to 20 / 50 / 25 / 5; FX correlation −0.20 → 0 leaves the weights unchanged
but deepens the drawdown 2.2pp.

### 2. A false claim on the page, found by running it

"What would change this view" said Brent under $70 and the Fed cutting would send
Global Technology "back to a full weight". With the rates and energy drags at
neutral, the optimiser holds **15 / 70 / 10 / 5** — unchanged; the forecast rises
to 7.72%. The input that actually decides the concentration is the **volatility
ramp**: at zero the optimiser holds **20 / 25 / 50 / 5** (6.88%), and a
backwardated curve pushes further (25 / 10 / 60 / 5 at a −2 ramp). Both
counterfactuals are now engine outputs (`WHAT_IF`), checked to run on the live
optimiser and re-derived independently by the audit. The "Asia EPS revisions"
item, irrelevant once Asia sits at the floor, is replaced by the income sleeve's
own estimates.

### 3. Data refreshed

- **PH, 24 Sep** (Manila closes before New York opens, so AS_OF moves to 24 Sep
  with US series one session behind — the footer now says so): peso **62.735**
  (+1 centavo), PSEi **5,730.02** (−65.12, −1.12%). Both chain; the PSEi had no
  chain check at all and now has one (bite-tested). USD/PHP YTD loss 6.27% → 6.29%.
- **Hormuz vessel counts**: PortWatch **1 transit on 20 Sep** (was 8 on 13 Sep).
  Lloyd's 14/day was quoted undated for a month; it now carries "the week to
  23 Aug" in prose, enforced by a check. The page's "Gulf exports are 15.5 mb/d"
  (a 28 Aug reading, before the pipeline strike) now reads "were … on 28 August".
- **Nikkei 65,513.94 (24 Sep)**, past the 11 Sep sell-off the Asia note describes;
  Korea shut for Chuseok.
- **23 Sep oil re-corroborated**: a mislabelled "settle" of WTI $89.89 (−0.70%) is
  a morning quote, but 89.89 / 0.993 = **90.52** — independent confirmation of the
  November WTI prior that was implied yesterday.

### 4. House cleanup

- **Retired**: the PH 10-year yield (7.50%, 18 Sep — not refreshable, not
  load-bearing, and six days behind the lag bound once AS_OF moved; the bound is
  not loosened to keep a figure) and `usdphp_prev2` (unused).
- A contrived check I wrote this pass (a peso move under 100 centavos) was removed
  before commit: it tested nothing.
- The audit's per-sleeve k table existed as four inline copies; now one constant.
- An unverified characterisation I wrote ("a strong market for the strategy") was
  replaced with the checkable fact (history begins May 2022).

`engine.py` **158/158** · `audit.py` **0 failures** · `checklist.js` **27/27** ·
`validate.js` clean.

## 2026-09-24 (later) — Single-fund cap removed at the owner's instruction: the allocation moves to 15 / 75 / 5 / 5

**A decision, not a finding.** The 50% single-sleeve cap (added 9 Sep) was
removed on the portfolio owner's instruction, after the trade-off was laid out:

| | With 50% cap | No cap (now) |
|---|---|---|
| Weights (cash / Nasdaq Income / Asia / Global Tech) | 15 / 50 / 30 / 5 | **15 / 75 / 5 / 5** |
| 10-year net CAGR (macro view) | 7.36% | **7.48%** |
| Expected max drawdown | −25.8% | **−25.4%** |
| Return per unit of drawdown | 0.285 | **0.294** |
| ₱1m after 10 years | ₱2,034,347 | **₱2,057,200** |
| Feasible / enumerated | 252 / 633 | **365 / 969** |

The 25 points come entirely out of Asia Equity, whose after-fee forecast (7.53%)
sits below Nasdaq Equity Income's (8.00%) at higher volatility; with no cap
nothing holds Asia above the 5% floor. What now stops the concentration is the
drawdown budget: one more step from cash into the income sleeve (10 / 80 / 5 / 5)
reaches −27.1% against a −26.27% budget. The cost is concentration — three
quarters of the portfolio in one feeder, one manager, one covered-call strategy
on one index — and the gain rests on the model's most assumption-driven estimates
for that one fund. The page says so, and publishes the capped counterfactual
beside the choice (`cap_counterfactual`, derived and checked, not typed).

**Also moved, and stated:** keeping 5% in Global Technology now costs **0.20pp**
of CAGR (was 0.03pp) — without it the best in-budget portfolio is 10 / 85 / 5 / 0
at 7.68%. Optimised drawdown k 1.618 → **1.574**.

### What the change touched

- **Engine**: `MAX_SLEEVE` removed; `MIN_SLEEVE` (5%) is the only per-fund bound.
  The cap checks were replaced, not deleted: every portfolio must hold all four
  funds at the floor, the enumeration must be the complete 5% grid above it
  (969 = C(19,3), so a cap left behind in the loop would fail), and the published
  counterfactual must be the best capped point in budget.
- **Page**: the Portfolios feasible-set text and objective; Report section 3,
  rewritten from "two overweights" to "one sleeve carries the portfolio, by
  choice", with Asia at the floor explained; the conclusion, which had said
  "put the proceeds into the cheapest earnings growth available" — Asia, now 5%.
- **Retired inputs**: `korea_ytd` / `taiwan_ytd` (+71% / +49%) left with the old
  Asia paragraph. Both were dated **20 July** and had been quoted in the Report as
  current; Taiwan's only surviving "citation" was the number 49 appearing
  elsewhere by coincidence.
- **Frontier chart**: points were plotted and labelled at their whole-percent
  bucket — "−28%" for a −28.7% portfolio, and the optimised marker sat beside its
  own frontier point. Each point now carries its own drawdown (`dd`), checked to
  lie in its bucket.
- **Independent audit**: its frontier re-derivation bucketed on the RAW
  drawdown rounded, while the engine (correctly, invariant 28) buckets on the
  PUBLISHED one rebuilt from the printed vol and CAGR. The capped set never
  straddled the difference; the uncapped one does ([10, 70, 15, 5]: raw −26.94,
  published −27.0). Fixed in the audit, which now also re-derives the capped
  counterfactual and asserts the cap is gone from the payload rather than set wide.
- A lowercase sentence start in the income-sleeve line, pre-existing, fixed.

`engine.py` **154/154** · `audit.py` **0 failures** · `checklist.js` **27/27** ·
`validate.js` clean · screenshots of the Portfolios note, Report section 3 and the
frontier at 412px.

## 2026-09-24 — Last pass withheld an oil settle over a contract roll, and six of its figures did not survive a second look

Same trading session (AS_OF stays 23 Sep; the US had not reopened), reviewed
again against post-close reporting. The allocation is unchanged at
**15 / 50 / 30 / 5**, 7.36% macro-view CAGR, −25.8% drawdown — none of what
follows feeds the optimiser. That claim was tested rather than asserted: the
two drivers that transmit into returns were swept across Monetary 1.0–5.5 ×
Geopolitics 1.0–2.5, and the allocation did not move anywhere on that grid
(CAGR 7.32%–7.52%). Stated plainly because it cuts both ways: the macro drivers
move the forecast, and the 50% single-sleeve cap and the drawdown budget set
the allocation.

### 1. The 23 Sep oil settle was never in dispute

Last pass withheld it because "every WTI leg misses Tuesday's WTI close by
$2–5". The October WTI contract's last trading day was **22 Sep** (NYMEX: three
business days before the 25th of the prior month); $94.59 was October's final
settle, and every Wednesday WTI print was **November**. The "miss" was a
comparison across contracts. On the Brent side, two of the three candidates
reproduced their own reported moves off $99.25 (98.44 at −0.82%, 103.08 at
+3.86%), which proves only that each source did its arithmetic. What decides it
is independent: every post-settlement headline found has oil UP and "snapping a
five-day losing streak" (CNBC: "rose 3.9% to close at $103.08"; NBC News: "oil
jumps back above $103"; FXStreet: "WTI snaps five-day losing streak"). 98.44
matches the morning reporting of a sixth down session, which the settle reversed.

**Published: Brent $103.08, +3.86%; WTI $92.16, +1.81% (November).** November's
own 22 Sep settle was not found, so the WTI prior ($90.52) is implied by the
move and flagged as implied.

**Root fix:** front months are now derived from the exchange rules
(`cl_last_trade`, `brent_last_trade`, `front_contract`), and a chain across a
roll fails instead of blocking or passing. ICE Brent's November contract expires
**30 Sep** — this would otherwise have recurred next week.

### 2. Six figures corrected

| Figure | Last pass | Corrected | Why |
|---|---|---|---|
| 2-year | 4.947% | **4.889%** | CNBC: "+11bp to 4.889%"; 4.947 does not chain with +11bp off ~4.77 |
| 30-year | 5.39%, "highest since July 2004" | **5.398%, highest since June 2007** | a 2dp figure in a 3dp series, with a superlative the source does not make |
| FedWatch one-day move | "from 50.9% to 73% in a day" | **55% → 73%** (+18pp) | 50.9% was the 17th; the week's move was published as the day's |
| Manufacturing PMI | 56.7 from 53.1 | **57.0 from 53.9** | 56.7/53.1 is the manufacturing *output* index |
| Brent y/y base | $65.50, implied on 4 Sep and never moved (would read +57.4% at $103.08) | **$66.57 (22 Sep 2025) → +54.84%** | 19 days off its anniversary; now dated, and bounded to a week |
| Optimised drawdown k (CLAIMS) | 1.626 | **1.618** | the 15/45/35/5 allocation's k, stale for 15 days since the 9 Sep move to 15/50/30/5 |

### 3. Overclaims, now labelled

- **The 10-year's 5.10% is provisional.** It is the 5.104% market-close print
  rounded to 2dp — exactly the mixing invariant 32 forbids — and CLAIMS credited
  it to the Treasury par curve and H.15, neither of which was reachable. Now
  `ust_10y_provisional`: only the latest point may carry it, the page says so,
  and the next roll fails until it is confirmed.
- **December's 88.5%** was described as "unchanged since the 17th". It was not
  re-found on the 23rd; it is now quoted only beside its verification date.
- **"Two drivers moved on 23 September"** (Report tab): four did.

### 4. Bugs found in the page

- **A historical note bound to live fields.** "Tuesday settled Brent at…" read
  `m.brent`, `m.brent_prev`, `m.brent_chg_pct`. Rolling Brent to the 23rd would
  have printed "$103.08 on Wednesday 23 September, down 3.86%" as Tuesday's
  fall. Brent is now a dated series (`brent_history`), and both oil disputes
  are narrated in one note that reads points by date.
- The intraday peak rendered as **5.13%** (`toFixed(2)` on 5.135) in two places.
- Three dead bindings (`voddspct`, `vwti`, `wtichg`) removed.
- Two more stale notes the last pass missed: the FOMC catalyst still said
  "October is close to a coin flip at 50.9%", and the earnings note quoted
  "$99 oil".

### 5. Harness weaknesses found and fixed

- **Last pass "cited" seven orphaned inputs with a comment naming them** — which
  satisfies the audit's letter and none of its purpose. Replaced by checks that
  use them: the dot-plot distribution must reproduce its published median; the
  Petroline restart date must sit beside the restart in the geopolitics note;
  the superseded 10-year peak must be older, lower and quoted as it was. The
  one input with no role (`fed_vote`) was deleted; CLAIMS keeps the record.
- **Every new check was bite-tested** by re-injecting the error it guards
  against. One did not bite: the Petroline check passed a mutated 21 Sep
  restart because the note mentions "the 21st" for another reason. Tightened to
  a window before "restarted the".
- **The CLAIMS register check** (scratchpad `audit.py`) matched any number in a
  row within 0.011, which is how the Brent row still reading $99.25 passed (the
  row also listed 103.08 as a candidate) and how 1.626 passed against 1.61765.
  It now reads the bolded headline at its own published precision.

### Harness results

`engine.py` **152/152** (was 136; +16 checks, all bite-tested) · `audit.py`
**0 failures** of 240, under the tightened register check · `checklist.js`
**27/27** · `validate.js` `jsErrors: []`, no horizontal overflow · screenshots of
the rewritten Volatility oil note and Report setup at 412px.

## 2026-09-23 (second pass) — A Fed-hawkish repricing re-verified the allocation, a peso gap resolved, oil withheld a second time, and a banker's-rounding bug in the tilt math no one had hit until today

> **Corrected on 2026-09-24 — see the entry above.** This entry's oil
> withholding was a contract-roll artifact (23 Sep has since been published at
> $103.08); its 2-year (4.947), 30-year (5.39, "since July 2004"), manufacturing
> PMI (56.7/53.1 — the output index) and "50.9% → 73% in a day" were wrong; the
> 10-year's 5.10% is a provisional market print, not an official close; **four**
> driver scores moved, not six; the rounding bug was latent for hours, not eleven
> days; and checklist.js had four transient failures in that review, not two. The
> entry is left as written, because the record of an error is part of the record.

### The macro refresh

Three things arrived the same day and repriced the front of the curve harder than
at any point since the Fed's own hike: the September flash PMI (composite **58.4**,
from 56.0 — the strongest US private-sector expansion since July 2021, with input
costs rising the fastest since October 2022), a weak **$70bn 5-year note auction**,
and Fed Governor Barr — a sitting voting member — saying "in my base case, further
policy adjustments are likely to be needed." CME FedWatch's October odds jumped
**50.9% → 73%** in a day — the biggest one-day move in Treasuries since April 2025.
On official closes the 10-year went 4.94/5.01/4.96/4.97/**5.10%**, a 13bp jump and
the largest single-session move in this series, after peaking intraday at
**5.135%** — the highest since July 2007, superseding the 15 Sep peak of 5.04%
(preserved as `ust_10y_peak_prev`/`ust_10y_peak_prev_date`, the same pattern used
for the VIX 2026 low). The 2-year traded near 4.947% (highest since May 2024), the
30-year near 5.39% (highest since July 2004). Equities gave back the UN-week gains:
S&P −0.75% to 7706.03, Nasdaq −1.13% to 26936.04 (ending its two-session record
streak), Dow −0.68% to 51511.59. The VIX, paradoxically, fell a third straight
session to 14.21 (−4.44%) — published as a genuine disagreement between the rates
and equity-vol markets, not resolved by picking a side.

Six driver scores moved: Monetary policy & liquidity cut again, 2.25 → **1.75**
(the "what is priced is absorbed" argument that had held it for a week broke).
Growth momentum was *raised*, 4.0 → **4.25**, on the PMI print itself — kept in its
own lane rather than double-counted in Monetary's cut. Inflation trajectory cut
slightly, 3.0 → **2.75**, on the PMI's input-cost reading. Valuation support raised,
8.0 → **8.25**, on today's broad de-rating. Volatility & risk appetite and
Geopolitics & energy both held, at 3.0 and 1.5.

**The recommended allocation is unchanged: 15 / 50 / 30 / 5** — re-verified against
the driver-tilt transmission mechanism added earlier today, on a materially
different macro day than the one it was built and tested against. Macro-view CAGR
moved 7.39% → **7.36%**; drawdown essentially flat at −25.8%. This is the central
"revalidate the portfolio allocations" answer for today's review: the allocation is
robust to a hawkish Fed surprise, only the forecast figures shifted at the margin.

### The peso gap, resolved

Yesterday's review left the 22 Sep USD/PHP close **HELD at the 21st's 62.780**,
pending verification, because the only level found under the 22nd's date was the
8 Sep record (62.625) mis-pasted onto the wrong day. A 23 Sep recap article gives
the genuine 22 Sep close: **62.725**, appreciating 5.5 centavos — consistent with
"rebounded" and distinct from the record it had been confused with. The peso then
held flat at 62.725 on the 23rd. 62.780 (21 Sep) is preserved as `usdphp_prev2` for
the audit trail, the same pattern used elsewhere for superseded records.

### Oil withheld a second time — the discipline vindicated again

21 Sep's oil settle was withheld last session on the ground that no candidate
reconciled against both the Brent and WTI legs; it was resolved a day later by the
chain, proving the discipline correct. The same test was applied to **23 Sep** and
produced the same verdict: three candidate settle pairs (Brent 98.44/101.61/103.08,
WTI 89.31/92.16/92.54), and while one Brent leg chains exactly off the verified
22nd (99.25), every WTI leg misses the 22nd's WTI close (94.59) by several dollars.
A settle that agrees on one leg and fails the other is not verified. **Withheld,
not guessed** — published as a disputed range (`brent_disputed_23sep` /
`wti_disputed_23sep`) rather than an asserted settle.

### A hand-typed figure caught before publication

A first draft of the Philippines regional note described the peso's year-to-date
loss of purchasing power as "6.5%", typed by eye. The actual derived figure —
`round((1 - usdphp_2025_close / usdphp) * 100, 2)` at the new 62.725 spot — is
**6.27%**. Caught by checking the arithmetic before committing the sentence, not by
a harness; recorded because it is exactly the class of error this review discipline
exists to catch.

### The rounding-convention bug

The driver-tilt transmission mechanism (added earlier today) computes each fund's
rates and energy tilt as `round(calibrated_tilt * scale, 2)`, where `scale` is
derived from how far the current driver score sits from its calibration anchor.
Today's Monetary scale factor came out to exactly **2.5** for the first time,
and two funds' tilt products landed exactly on a .5-at-the-second-decimal
boundary: ATRPHMM's `0.25 * 2.5 = 0.625` and ATRASEQ's `-0.05 * 2.5 = -0.125`.

Python's built-in `round()` uses banker's rounding (ties to even):
`round(0.625, 2) == 0.62`, `round(-0.125, 2) == -0.12`. The independent
`checklist.js` verifier's `r2()` helper uses round-half-up:
`Math.round(0.625*100+1e-9)/100 === 0.63`. The two verifiers silently disagreed by
exactly 0.01 at the boundary — invisible until today's scale factor happened to
produce an exact tie, eleven days after the transmission mechanism itself was
added and bite-tested.

**Fix:** added a `rnd()` helper to `model/engine.py` (`decimal.Decimal` +
`ROUND_HALF_UP`) and applied it to every tilt calculation (`reg_tilt`, `vol_tilt`,
`rates_tilt`, `energy_tilt`, `tilt_total`) and to the self-checks that re-derive
them. Round-half-up is the more defensible convention for a financial model.
The independent `audit.py` re-derivation of the same arithmetic carried the same
bug (it re-derives the transmission from the published driver scores, never
importing the engine) and got the same fix, so the two verifiers now agree at
the boundary rather than one silently exploiting the other's blind spot.

### House cleanup: seven uncited inputs

The independent audit checks that every published input is cited somewhere in
code, prose or markup — an uncited input is dead weight that can coincidentally
whitelist a wrong page figure. Today's changes introduced three new orphans:
`ust_10y_peak_prev_date`, `brent_disputed_23sep` and `wti_disputed_23sep` (all
recorded as numbers/dates but never quoted verbatim — the prose says "15 Sep" and
"three incompatible settle pairs", not the ISO dates or the disputed levels
themselves). The audit also surfaced four pre-existing orphans that had never
been caught before: `fed_vote`, `fed_dot_two_more_level`, `petroline_restart` and
`yanbu_first_cargo`. All seven are now cited via a documentation block in
`engine.py` that names each field explicitly, immediately after the `MACRO` dict.

The same audit pass caught eleven prose numbers with no backing input at all —
the PMI figures (58.4, 56.0, 58.7, 56, 56.7, 53.1) and the $70bn auction size,
written straight into the Monetary and Growth driver notes without ever being
recorded as data. Six new `MACRO` fields (`us_pmi_composite_sep/aug`,
`us_pmi_services_sep/consensus`, `us_pmi_manufacturing_sep/aug`,
`us_5y_auction_size_bn`) now back every one of them.

### Stale static text found beyond the payload (page-level sweep)

Three narrative issues would not have been caught by any payload-only check,
because the text was hardcoded rather than computed: (1) the Report tab's "1 · The
setup" card still attributed the day's driver movement to geopolitics & energy
(true on the 22nd, stale today) — rewritten to describe today's actual two-driver,
opposite-direction move. (2) The Volatility tab's headline and lede still described
the yield curve as "range-bound just under 5%" — rewritten around today's new
post-2007 high and the rates/vol paradox. (3) The 10-year peak reference had "15
September" hardcoded beside a value that had just moved to a new date — replaced
with a dynamic binding (`ust10pkd`) off `ust_10y_peak_date`.

### Harness results

`model/engine.py` self-check: **136/136**. `checklist.js`: **27/27** (was 27, with
2 transient failures during this review — the rounding mismatch on check 15, and a
duplicate-element-id pair on the Volatility tab from an added paragraph — both
fixed before commit). `audit.py` (scratchpad, independent, never imports the
engine): **0 failures** on the final payload, run for the first time this session.
`validate.js` (Playwright): `jsErrors: []`, allocation and CAGR/drawdown figures
confirmed matching. Screenshots of the Volatility and Report tabs at 412px
confirmed the new narrative renders correctly.

## 2026-09-23 — The macro drivers never reached the portfolio, and the check for it read the words, not the wiring

### The finding

The page says the optimised portfolio is built from the macro drivers. It was not.
Each fund's **rates** and **energy** tilt — the "Policy-rate / duration bias" and
"Energy shock & geopolitics" rows of the correlated-sentiment table — was a typed
constant. The Monetary and Geopolitics drivers fed only the headline gauge, and the
gauge feeds nothing.

The history shows it plainly. Since launch the Monetary driver has moved
**4.0 → 3.5 → 2.5 → 2.25** and Geopolitics **2.5 → 1.5 → 1.0 → 1.5 → 1.25 → 1.5**,
and Global Technology's rates tilt stayed at **−0.40** and its energy tilt at
**−0.15** through every one of those moves. Seven driver changes in three weeks; not
one reached a fund's return, the optimiser, or the allocation.

**Checklist item 15 passed the whole time**, because it asked whether the words
"broad macro", "correlated sentiment", "volatility term structure" and "regional
rankings" appeared on the page. They did. It is failure mode (d) from this project's
own list — a check written as "the right words are present" rather than "the
quantities stand in the right relation" — on the requirement that matters most.

### The fix

The drivers are transmitted now exactly the way the volatility ramp already was:
signal × structural sensitivity. The typed per-fund values are kept and **re-read as
what they always implicitly were**: each fund's tilt at the driver readings in force
when they were written — Monetary 4.0, Geopolitics 2.5, commit `918c280`, 2 Sep.
Calibrating there states the *original* judgment rather than making a new one; the
tilt today is what that judgment implies at today's readings. Linear in distance
from the 5.5 neutral, which is the minimal assumption and is stated as one.

| | rates | energy | net CAGR |
|---|---|---|---|
| Peso Money Market | +0.25 → **+0.54** | +0.05 → **+0.07** | 4.60 → **4.91** |
| Nasdaq Equity Income | −0.10 → **−0.22** | −0.10 → **−0.13** | 8.20 → **8.05** |
| Asia Equity | −0.05 → **−0.11** | −0.20 → **−0.27** | 7.68 → **7.55** |
| Global Technology | −0.40 → **−0.87** | −0.15 → **−0.20** | 7.77 → **7.25** |

**The recommended allocation does not change: 15 / 50 / 30 / 5.** That was checked
in the scratchpad before anything went into the engine. Optimised CAGR 7.48% →
**7.39%**, drawdown −25.7% → **−25.8%**; baseline 7.24% → **7.10%**. Every future
driver move now reaches the returns, which is what the page has always said.

Checklist item 15 now re-derives every tilt channel from its own signal —
regional from the regional blend, volatility from the ramp, rates and energy from
the published driver scores and calibration record — and **fails when the engine is
reverted to typed constants** (bite-tested). The verifier re-derives the same
thing independently.

The money-market sleeve's post-tilt return (4.91%) now exceeds its gross yield
(4.85%): a hawkish-rates tailwind larger than its fee. Checklist item 6 had been
comparing the post-tilt figure to gross and failed on a correct number; the
requirement is "net CAGR minus fees", so it now compares the after-fee return.

The Portfolios lede also claimed all four inputs are "blended across 3, 6 and 12
months". Two are. It says what the code does now, including that until today the
rates and energy tilts were constants.

### The 10-year: one basis, and every earlier problem traced to mixing two

CNBC's bond stories are written **during** the session and quote yields to 3dp.
The Treasury's daily par curve and the Fed's H.15, built from it, publish the
~3:30pm **close** to 2dp. This model's 10-year series had both, and that one fact
explains all three of its problems:

- **Monday's "4.951% close" was a mid-session print; the close was 4.96%.** Tuesday's
  CNBC story had the 10-year "less than 1 basis point lower at 4.959%" — 0.1bp below
  4.96, and impossible against a 4.951 close.
- **The 18 Sep "dispute" was not three readings of one close.** 4.99 and 5.00 were
  intraday quotes; 5.01% was the Treasury par close. On the official basis it chains
  both ways: +7bp on the 17th's 4.94 (matching the reported "+7bp") and −5bp into the
  21st's 4.96 (matching "fell more than 4bp"). **The withheld session is resolved.**
- 5.016% on the 16th was a 3dp print and is out of the series.

The series is official closes only now — 4.94 · 5.01 · 4.96 · 4.97 — and **the
precision is the signature**: a check fails on any 3dp value in it. The 2-year and
30-year are 3dp mid-session readings with no official close found, so they are
labelled as readings, and another check fails if any note calls them a close.

**The 2-year had no date field and was 12 days stale** — 4.63% from 11 Sep against
~4.743% now. The lag bound added on the 21st listed the 10- and 30-year and missed
it. **Equities had no date field either**: every other market block was dated on the
21st and the three index closes were not, their date living in a comment — the
exact failure that review was fixing.

### Monday's oil: withheld, then resolved — against the heuristic

On the 21st four Brent settles were in circulation and the Brent–WTI spread
favoured the ~101.4 / 97.86 pair, because it held Friday's 3.57. The page declined to
publish a settle on one structural argument against two sources.

**Tuesday settled Brent 99.25 (−1%) and WTI 94.59 (−1.2%), and those moves fit only a
Monday of 100.34 / 95.78** — the pair the spread argument had ruled out. The
spread-favoured pair would need Tuesday falls of −2.1% and −3.3%. The spread went
3.57 → 4.56 → 4.66 and stayed wide.

**Had the heuristic been published on Monday, the page would have printed the wrong
settle.** That is the strongest vindication the withholding discipline has had.

The check I first wrote for it was wrong, and its own bite test caught that. "The
previous settle is one of the disputed candidates" passed for *every* candidate,
including the wrong one — the "matches SOME published input" weakness from the 19th,
reintroduced two days later by the person who wrote that runbook entry. Replaced
with the chain itself: Tuesday's reported move must land on Tuesday's settle from
this prior, at the precision the move was reported. At Brent's 0dp "1%" two
candidates near 100 both fit; what eliminates 100.06 is its WTI partner, which
misses WTI's 1dp move by $1.8.

### Echoes, three of them

Tuesday's research turned up three figures stamped with the wrong date: an S&P
"7,764.70" for the 22nd (Monday's close, impossible beside its own "+0.02%"); a VIX
"16.34" (the **2 September** close already in the series, which would be +10% on a
flat day); and a peso "P62.625, a new all-time low" (the **8 September** record,
pasted under Tuesday). All three failed the chain and were discarded. The VIX close
used instead, 14.87, is corroborated **backwards**: a live quote on the 23rd showed
14.25 "down 4.17%", and 14.25 / (1 − 0.0417) = 14.87.

The peso is held at 21 Sep: it rebounded on the 22nd, but no genuine close was found.

### The UN week, and one score restored

- **Petroline restarted on 22 Sep**, with a cargo loading at Yanbu for China — the
  first deliveries rather than intentions. Well below normal: 40% within a couple of
  days, six to eight weeks to full. One report dates the shutdown 13 Sep; 11 Sep is
  carried and the dissent recorded.
- **Trump at the UNGA**: a deal with Iran "after the midterms"; without one he could
  "annihilate" Iran. **Witkoff and Kushner met an Iranian delegation for three hours**
  (one account says indirectly). No outcome. Pezeshkian speaks today.
- **Geopolitics 1.25 → 1.5, restored and no higher.** The 14 Sep cut named two
  reasons — the bypass shut and the Oman talks called off. On 22 Sep both reversed as
  facts, not prices. It stops at 1.5 because the Strait is still closed, the deal is
  six weeks out, and the restart is at 40%.
- **Volatility held at 3.0** for a second review. Of the two reasons given on the
  21st, one resolved (the UN binary passed without an event) and one stands (the strip
  has not moved since 4 Sep). Raising on half the evidence is the same mistake as
  cutting on half of it.
- Gauge 2.39 → **2.40**. The resolved UN catalyst was retired; Pezeshkian's stays.

### Also

- **The verifier bucketed the frontier with `round()`**; the engine uses `floor()`.
  It compared the optimum against the next bucket up and passed for weeks because that
  bucket happened to hold a CAGR at least as high. The same mismatch produced sixteen
  phantom frontier "bugs" earlier. It now also requires the optimum to be the
  bucket's *own* portfolio, not one within a cent.
- Two verifier tolerances were a full cent (0.011) on sums that are exact by
  construction; now float noise.
- CLAIMS.md carried two "US 30-year" rows, the stale one never removed.
- A duplicate `brent_21sep` input was added and removed in the same review — one
  name for one number, as runbook 22 already says.
- JEPQ look-through: 31 July is still JPM's latest sheet. **The 60-day check will fail
  on 30 Sep** if August is not out; that will be a publication lag, and should be
  recorded as one rather than suppressed.
- VIX strip: 19 days, thirteenth day of searching, against a 30-day bound.

### Harnesses

Engine 128 → **135**. Verifier 235 → **240**, 0 failures. Checklist **27**, with
items 6 and 15 rewritten. Playwright DOM clean. Every new check bite-tested; one of
mine failed its own bite test and was replaced the same hour.

## 2026-09-21 — 4.94% was the seventeenth's close, and this page published it as the eighteenth's for two days

The chain rule caught it. Monday's 10-year closed 4.951%, down "more than 4 basis
points" — which backs out to a Friday near 4.99%, and 4.94% cannot produce that.

### The error

The Federal Reserve's own H.15 gives **4.94% for 17 September**. CNBC has the
10-year falling "more than 7 basis points" that day, after the hike. Friday the
18th went the **other way**, rising 5–7bp to hover near 5%.

This model published 4.94% as the 18 September close from 2026-09-19, and wrote
prose on top of it: *"the rate leg eased too, the US 10-year closing 4.94% on
18 Sep"*. The level was real. The date was wrong, and the narrative built on the
date was wrong with it.

**Third instance of this exact failure mode** — after the 15 September VIX print
(a real close attached to the wrong session) and the 14 September equity figures
(Friday's numbers republished as Monday's). A real number on the wrong date is the
hardest kind of error to see, because every sanity check on the number passes.

**The 18th is now WITHHELD.** Sources put it at 4.99, 5.00 and 5.01 — they agree it
rose and disagree by two basis points on where it landed. Those three levels are
published as an input, so the page can show *why* the session is withheld rather
than assert that it is.

### Why it survived two reviews: a date in a comment is not a date

`ust_10y` was a scalar with `# 18 Sep close` beside it. Nothing could read that
comment, so nothing could check the level's age, notice a missing session, or
chain it. **Brent, WTI, the 30-year, the peso, the PSEi and the PH 10-year all had
the same shape** — the VIX was the only series with a real date.

All of them are dated inputs now, and the 10-year is a series like the VIX, able to
carry a gap. Three new families of check:

- **Every market series is bounded against `AS_OF`** — five calendar days, enough
  for a long weekend plus one withheld session.
- **A withheld session must look deliberate**: a real weekday, at or before
  `AS_OF`, genuinely absent from its own series.
- **Every index move reproduces from its own published previous close.** The chain
  rule, in code rather than in a sentence. Previous closes for all three indices
  are published inputs now.

### 21 September, carried

- **Nasdaq 27,122.09 (+2.26%) — a record close, its first since June.** S&P
  7,764.70 (+1.49%), Dow 52,048.83 (+0.71%, +366.19 points). The Dow chains to the
  cent: 52,048.83 − 366.19 = 51,682.64, exactly the close carried before today.
- **VIX 14.81, −4.08%** — and 15.44 × (1 − 0.0408) = 14.81 exactly. Below where
  spot sat before the 10 September break.
- **10-year 4.951%, 30-year 5.284%** (the 30-year had been 5.36% from 11 Sep).
- **Peso 62.780**, −3.1 centavos, chaining exactly off 62.749. **PSEi 5,843.79**,
  −12.12 points, which adds back to 5,855.91 — the 18th's close.

### 21 September oil, withheld

Every source agrees crude fell a fourth session, on UN General Assembly diplomacy,
on the Petroline closure being read as less disruptive than first feared, and on
Hormuz flows proving resilient. **None agrees where it settled.**

Brent is reported at **100.06 (−3.67%), 100.34 (−3.4%), 101.40 (−$2.51) and 101.5
(−2.3%)**; WTI at 95.78, 97.56, 97.86 and 97.9. Each level reproduces the 18th by
its own percentage, so the chain rule — which resolved the VIX dispute on the 17th
and found today's 10-year error — cannot choose between them.

The **Brent–WTI spread** favours the ~101.4 / 97.86 pair: 3.54 against Friday's
3.57, where the alternatives imply 4.56 and 2.50. That is one structural argument
against two sources, and it is not enough to publish a settle by. The direction is
in the notes; the level is not. The page says so, and shows the four candidates.

### Two scores that did not move, and why

**Volatility held at 3.0.** VIX 14.81 is below its pre-break level and the rate leg
confirmed it — a case for another half point, two days after the last one. Declined
on two grounds. A **dated binary sits inside 48 hours**: Trump addresses the UNGA
on the 22nd weighing what he has called a big decision on new strikes, and Iran's
president speaks the day after. Marking down risk the day before that is marking
down risk *into* an event. And the thing this portfolio is actually paid on has not
moved — the strip is still the 4 September quote, so falling spot **widens** the
ramp rather than confirming calm. Spot is one of the two pieces; the curve is the
other, and it has not spoken since 4 September.

**Geopolitics held at 1.25.** The market repriced the whole complex downward on the
21st. This page does not follow it: the reporting that moved the price sits beside
reporting that Trump is weighing new strikes, that Tehran remains defiant, and that
Yanbu has a four-to-seven-day buffer. A market pricing de-escalation ahead of a
binary is taking a view, not producing a fact this page can score.

Both UNGA speeches are pending catalysts now.

### A verifier that died mid-run

`_cited()` called `float()` on a list. The first list-valued input that was not also
named in the engine body — `ust_10y_disputed` — raised `TypeError` and took the
whole verifier down before it reported anything. A list is cited when every scalar
inside it is, and the helper recurses now.

Worth naming: the verifier failed **loudly**, which is why it took thirty seconds
to find. A harness that crashes is a better harness than one that silently skips.

### Harnesses

Engine 115 → **128**. Verifier 222 → **235**, 0 failures. Checklist **27**.
Playwright DOM clean. Twenty-two new checks, every family bite-tested by injecting
the defect it catches. The date bounds and the chain rule exist in the engine
**and** independently in the verifier, which never imports it — the same
belt-and-braces the undated-crude rule got on the 19th.

## 2026-09-20 — One region in four did not add up, and nobody could have noticed from the page

A Sunday: no new session, so `AS_OF` holds at Friday 18 September and this was a
maths-and-sources pass. It found more than the news did.

### The US regional blend printed 3.15 above four scores that average 3.14

The blend is defined as the horizon-weighted average of the four horizon scores
shown beside it. The engine computed it on the **1–10 research scale** and then
rescaled the result, while printing the four horizons rescaled individually.

`to5()` is affine and the horizon weights sum to 1, so blending-then-rescaling
equals rescaling-then-blending — **exactly**. That identity is what made this look
safe. It stops holding the moment either side is rounded, and `to5()` rounds to
2dp. One region in four fell on the wrong side of it.

The reader's route is the definition now: the blend is the weighted average of the
values actually printed. `blend_10` is still published on the research basis and
still checked against the research-scale horizons — it is simply no longer
`to5()` of itself, and the check that asserted it was has been split in two.

**And the table still did not add up on screen.** The payload was right, but the
page printed horizons at 1dp against a 2dp blend, so 2.56 rendered as "2.6" and a
reader blending what they could see got 3.13. The row is at 2dp throughout now,
and **check I** verifies the arithmetic against the RENDERED cells, not the payload.

### Headline drawdowns reconciled by luck

The page invites a reader to reproduce each drawdown from the `k`, vol and CAGR
printed beside it. Those drawdowns were rounded down from the raw computation
instead. They agreed — the baseline under macro coming out −29.0019 raw against
−29.0080 by the reader's route, **0.006pp from rounding to different tenths**.

Both are published from the reader's route now, as the peso figures (2026-09-03),
the ratios (2026-09-10) and the scenario rows already were. `port_dd()` itself is
unchanged and still raw: the optimiser's constraint must test the true drawdown,
not a display value.

A no-op today, verified. The bite test had to construct the divergence: nudge the
Asia sleeve +0.294pp and the raw route publishes −28.9 while the printed row gives
−29.0. The new check fails on that, and passes with the fix.

### Fixing the blend surfaced a second defect immediately

`n_feasible` fell 252 → 251, and the new consistency check failed. The portfolio
`[25, 30, 25, 20]` has a raw drawdown of **26.1477** — inside the 26.17 cap — and
publishes **−26.2**. A reader comparing the printed drawdown against the printed
cap sees a portfolio admitted in breach of its own stated constraint.

This had been latent; the blend fix moved returns by a hundredth and broke the
coincidence hiding it. Feasibility now requires the cap to hold **on both routes**.
Testing only the raw value admits what prints as a breach; testing only the rounded
one admits a portfolio genuinely over budget by up to 0.05pp, which is the
2026-09-03 finding that put the raw test there in the first place. Neither rule
alone is right.

Weights unchanged at 15/50/30/5. Optimised CAGR 7.49 → **7.48**, baseline 7.25 →
**7.24**.

### "The hike is 92.0% priced" — four days after it was delivered

The US regional note said it in the present tense. `fed_hike_odds_sep_final` was
correctly renamed and kept "for the record" when the meeting resolved; the sentence
reading it was not touched. That is runbook 20's other half, and it is now a check:
any sentence quoting a resolved meeting's odds must name the meeting's date, and
the input must describe a meeting that has actually happened.

The check is narrow and says so in its own comment — it fires only where the value
is quoted, and cannot police tense in general. Pretending otherwise would be the
"right words are present" check this project has been caught writing before.

### A weekday typed beside a date said Saturday on a Sunday

`REVIEW_DATE`'s comment. A weekday written next to a date is a second copy of that
date that nobody maintains. Both weekdays are derived now, and two checks assert
what the comment used to claim: `AS_OF` must be a trading weekday, and the review
date must not precede it. A duplicate ordering check three hundred lines apart was
removed rather than left to drift.

### Hormuz: a count fourteen days stale, and a queue that is not a trend

**IMF PortWatch transits: 6 → 8**, and the 6 was dated **6 September**. PortWatch
publishes weekly on Tuesdays, so some lag is structural — but the reading carried
no date, so nothing could tell structural lag from neglect. Both the reading and
its date are inputs now, with a bound derived from the cadence: two publication
cycles, because at more than that a publication has been missed.

**The vessel queue is a series, not a number.** It was 436 from 30 August, on an
undisclosed basis, and had sat for three weeks. The replacement is three points on
one stated methodology — AIS-visible, holding off berth, excluding ships within
25 km of a working port: **369 (18th), 357 (19th), 376 (20th)**. The first two
alone read as a drawdown; the third says it is oscillating. A check requires three
points before any note calls a direction.

The old 436 is **dropped, not compared against**. Its basis is unknown, so setting
it beside a figure with a stated basis is the mixed-basis error this model already
made once with Goldman's flow reading. The verifier caught the numeral sitting in
prose with nothing to trace to.

### Petroline has a repair timetable, and the notes did not know

They said "still shut", which carries an implied permanence the reporting does not
support. Aramco is bypassing the damaged section, targeting **50% of capacity
within days** and full in **about six weeks**; regional officials put repairs at
**three to five weeks** with only partial flows meanwhile.

Against that, the downside is worse than the notes had: **no Saudi crude has left
Yanbu since 11 September**, stocks there are below **15 million barrels** — a
**four-to-seven-day** buffer — and term cargoes to European refiners are being
cancelled or deferred.

A dated path back is genuinely better than none; a four-day buffer is genuinely
worse. **Geopolitics held at 1.25.** They do not net to a score change and
manufacturing one would be noise.

Kpler's independent Yanbu export loss of **2.5–2.7 mb/d** is about half the 5.0
mb/d the line was carrying — what a line running at the targeted half would cost.
A check asserts that agreement, so if either number moves the note reconciling them
fails rather than quietly becoming wrong.

**The strike date is disputed** and recorded as such: one account dates the
pumping-station hit 10 Sep, another says "last Thursday" — the 11th — from an
18 September story. The shutdown is corroborated and nothing downstream depends on
the strike date, so it is not resolved by picking.

### Re-verified, unchanged

- **PH August CPI 6.1%** — re-checked against PSA and three Philippine outlets
  after one search summary put inflation at "6.2% as of mid-September". That is
  July's figure. 6.1% stands.
- **JEPQ look-through** — 31 July 2026 is still the latest published fact sheet
  and all ten weights match. The 51-day age is JPM's publication lag, not model
  staleness; the 60-day check will fail around 29 Sep if the August sheet is late.
- **BSP forecasts** — 6.1% for 2026 and 5.4% for 2027 both confirmed.
- Portfolio arithmetic re-derived from scratch against the payload alone: all four
  metric sets, all 633 enumerated portfolios, all 29 frontier buckets, the
  correlation matrix (symmetric, unit-diagonal, PSD, min eigenvalue 0.110), the
  drawdown calibration (S&P −20.075 vs −20 observed, NDX −33.100 vs −33), every
  fund's fee stack, FX translation and volatility. Zero mismatches.

### New, and material

**Rice.** August's deceleration came from food falling to 4.6% from 5.2% — while
**rice accelerated to 19.4% from 17.1%**, +2.3pp in a month. The peso note argued
against a fifth deceleration on the oil price alone. A staple re-accelerating like
that is the more concrete risk, and the model was not carrying it.

### Harnesses

Engine 103 → **115**. Verifier 218 → **222**, 0 failures. Checklist 26 → **27**.
Playwright DOM clean.

Twelve new checks. Every one bite-tested by injecting the defect it is meant to
catch — and for the two reconcilability checks the injection had to be
*constructed*, because the defect they guard is invisible until the numbers move.

## 2026-09-19 — The peso came off its record, and three notes quoted a Brent price that was five days dead

A week of resolutions: the Fed hiked, the Bank of Japan hiked, triple witching cleared,
and volatility went back inside the range it broke. Most of what this review found is
the wreckage those resolutions left in prose that was written for the week before.

### "Brent at $109" survived nine days of checks because the check was scoped wrong

Three notes — the Philippines regional note, the inflation driver and the PH CPI
catalyst — said *"Brent at $109 works directly against"* in the present tense while
Brent settled **$103.87**. The prose-vs-input scan passed them every day, because it
asked whether a quoted level matched **some** published Brent input, and $109 is within
tolerance of the dated four-month high of $108.75.

That scoping was deliberate once: it was added so a note could legitimately cite a
dated session high beside the current level. The defect is that it never distinguished
the two cases. A quote only earns the dated inputs by being dated.

The new check separates them, and getting it right took three attempts, each of which
failed its own bite test:

1. **First version** treated a bare year as a date, so *"BSP's own 2027 forecast is
   5.4% — and Brent at $109"* read as dated. A forecast year does not date a price.
2. **Second version** tested whole sentences. One sentence holding both a current
   level and a dated high exempted **both**. Dateness attaches to the quote, not the
   sentence — the check now looks in a 45-character window around each quote.
3. **Third version** still required the literal word "Brent", so the earnings note's
   *"$106 oil"* — no benchmark named — was invisible. Now three patterns cover it.

All four sites bite-tested by re-injection. Catalyst and postponed prose were also
outside the scanned set entirely, which is why the catalyst kept its own private copy
of the stale figure; they are inside it now.

### The peso came off its record and the model carried the record as if it were spot

`usdphp` was **62.68**, the 11 Sep close, described as *"another record low"*. By this
review it was neither current nor the record:

- **62.86** on 14 Sep is the weakest **close** on record (the sixth record of September)
- **62.925** on 15 Sep is the weakest **intraday** print
- **62.749** on 18 Sep is where it actually is, down 1.9 centavos from 62.73

Spot and the record are separate inputs now. Conflating a dated record with a moving
level is what produced the error: the record only ever moves one way, spot does not.

**And the record count was off by one.** BusinessWorld counted 62.625 (8 Sep) as the
23rd record of 2026 and 62.68 (11 Sep) as the **24th**; this model had 23 attached to
the level above it, from launch. 62.86 is at least one more, but no source states its
ordinal and an ordinal cannot be derived from a price, so nothing is asserted.

**The source entry was also describing a figure the model had stopped using.** It read
*"the peso has since printed a FIFTH record of P62.59 on 4 September, **which is the
figure this model uses**"* — while the model used 62.68. Replaced with the three
sources actually behind the inputs.

### "Its highest since 2007" was printed against the wrong number, on the page

The volatility tab said the 10-year *"closed 4.94% after touching **5.02%**, its
highest since 2007"*. The element was fed `ust_10y_prev` — the previous close — while
the intraday peak the superlative belongs to is **5.04%**. It was right only while the
previous close and the peak coincided, and they stopped coinciding on the 18th.

Two duplicate inputs were feeding this confusion: `ust_10y_peak` and
`ust_10y_intraday`, same value, same date, different names. One name now.

The same defect had a second instance: the report tab dated the Brent four-month high
*"on 10 September"* when it belongs to the **15th**. `brent_high_date` is an input now
— a dated figure whose date lives only in prose is a figure whose date is not
maintained.

### The first heading on the page was a hard-typed number, one tenth wrong

`<h2>A 2.7 market: strong earnings, hostile policy</h2>` sat above a gauge reading
**2.39**. Neither C1 nor C2 could see it: both scan only elements carrying
`class="num"`, and a figure written straight into an `<h2>` carries nothing. C1 would
not have flagged it even if it had scanned — 2.7 traces, because it is also the CPI
food print.

**New check G**: a heading either carries no number, or gets it from an element with an
id. Bite-tested by re-injection.

### What the stale VIX strip costs is now measured, not disclosed

The strip has not been re-quoted since 4 September — **15 days**, the ninth consecutive
day of searching without a fresh one. Until now that was disclosed and left there. A
stale strip ages silently, because the spot paired with it ages in lockstep and every
internal consistency check still passes.

**VIX3M is a free test.** It is a market-published constant-maturity 3-month implied
vol, and it is not an input to the bootstrap. Re-anchor this curve to the spot of the
VIX3M observation date, integrate to three months, and it reads **17.68** against a
published **18.60** — **−4.97%**. Same t=0, same strip, so the residual is the strip's
age and nothing else.

The sign matters and is now stated on the page: this model's implied volatility is
**low** against the market's, so its forecast drawdowns are if anything a touch
shallow.

Two new checks bound it. The residual itself, at ±10% — derived, not picked: moving
every future 10% moves the residual 6.7 points, so the band passes a correct curve,
fails a strip priced 10% too low (−11.7%) and fails a flat curve (−14.8%). And a hard
stop once the strip passes **one 30-day roll window**, because past that the front
contract it was quoted against has settled and the curve describes contracts that no
longer exist. The bound is `VIX_FWD_WINDOW_D`, the same constant the maturities are
derived from.

### The page claimed the curve had moved. It had not.

*"Move the curve and that number moves with it; this week it moved, and the sleeve's
edge grew."* The ramp is `blend − curve spot`, and both legs come from the 4 Sep
curve, so the ramp cannot move until the strip is re-quoted. What moved was delivered
volatility, toward the curve rather than the curve toward it.

### October odds were printed as September odds

The report tab: *"FedWatch puts **the 16 September hike** at 50.9%"*. The September
hike happened on the 16th. 50.9% is `fed_hike_odds_oct`. The field was correctly
renamed when the meeting resolved; the prose that read it was not.

### Resolved and carried forward

- **BoJ hiked 18 Sep, +25bp to 1.25%** — highest since 1995, **7–2** (Asada and Sato
  dissenting), three months from the last move against six before it. **The yen FELL**,
  USD/JPY 156.86, a two-week low: a hike that weakens the currency prices the end of a
  cycle, not improving carry. The board tightened into core CPI that had **slowed** to
  1.7% from 1.8% hours earlier, on a demand gauge at 1.9%.
- The resolved BoJ catalyst was removed from the pending list.
- **18 Sep session**: S&P 7,650.50 (+0.17%), Nasdaq 26,522.55 (+0.39%), Dow 51,682.64
  (−0.18%). Week: −0.1% / +0.7% / −1.7%, the Dow's third straight losing week and worst
  since March. Chain verified: 51,682.64 + 95.40 = 51,778.04, and 95.40/51,778.04 =
  0.18% ✓.
- **Brent $103.87**, WTI **$100.30**, 10-year **4.94%**.
- The 15 September VIX note on the page still said the close was withheld. It was
  resolved on the 17th as a **dating** error, not a level dispute; the page now says so.
- The `vix_spot` commentary still read *"has since fallen BACK toward the 2026 low …
  which widens the gap to the futures curve"*. It did the opposite.

### A sentence read "from one market close, , and the strip has not been re-quoted"

Two `<b>` elements printed the curve's quote date and **both carried `id="vquoted"`**.
`getElementById` returns the first match, so the second was never filled and rendered
as nothing between two commas.

Nothing could see it. The payload was right, the setter reported success, no JS error
was thrown, and every data-level check passed. It was found by looking at the rendered
page.

**Checks H and H2**: no duplicate element id anywhere on the page, and no element the
renderer targets may render empty. Both bite-tested by restoring the duplicate.

### Scores

**Volatility & risk appetite 2.5 → 3.0.** What earns it is structural, not price: the
three dated events holding a premium in the front of the curve — the Fed hike, the BoJ
hike, a triple-witching expiry — all cleared without a volatility event. Geopolitics
was deliberately **not** raised beside it: crude easing 4.5% off a peak is a price, and
the Petroline bypass is still shut.

Gauge 2.37 → **2.39**. Weights unchanged at 15/50/30/5.

### Harnesses

Engine 100 → **103**. Verifier 212 → **218**, 0 failures. Checklist 23 → **26**.
Playwright DOM clean, no JS errors.

**Twelve new checks, every one bite-tested by injecting the defect it is meant to
catch** —
and three of them failed their first bite test and had to be rewritten before they bit.
Both the undated-crude rule and the strip-age bound exist in the engine *and*
independently in the verifier, which never imports the engine; the verifier also
re-derives the VIX3M residual on its own 200,000-point Riemann sum. Catalyst and
postponed prose were outside the verifier's prose scan too, and are inside it now.

## 2026-09-17 — The Fed moved, and yesterday's withheld print turns out to have been mis-dated

The FOMC hiked. Yesterday's decision to withhold a VIX close that would not chain is
resolved, and it resolved in favour of the discipline rather than against it.

### The Fed raised to 3.75-4.00%, unanimously

First increase since 2023, and the three July dissenters carried the whole committee.
Warsh: the Fed had "removed a dose of accommodation" and would deliver a "timelier
return" to 2%. The dot plot is the harder part — median end-2026 policy rate **4.1%**,
with **12 of 18** participants at 4.125% and another **4 at 4.375%**, so 16 of 18 see
at least one more hike this year and a quarter see two. October is close to a coin
flip at 50.9%; cumulative odds of at least one more by December are 88.5%.

The 10-year closed **5.016%**, back above 5%. Equities reversed intraday gains once
Warsh spoke: S&P 7,551.81, Dow 51,461.90 (−1.21%), Nasdaq 25,978.42. Brent settled
**$105.83**, off the $108.75 high.

Monetary policy cut 2.5 → 2.25; gauge 2.39 → 2.37. Weights unchanged at 15/50/30/5.

### The withheld VIX print was real — and mis-dated

Yesterday this model refused to publish a 15 September close reported as *"16.93,
down 0.27 points or −1.57%"*, because those three figures could not chain off a
corroborated 17.10 prior.

They were correct figures. They belong to **16 September**. The missing link is a
**17.20** close on the 15th, against which −0.27 and −1.57% both reconcile exactly.
The chain now reads 17.10 → 17.20 → 16.93 and closes without a residual.

This is the clearest vindication the chain rule has had. Publishing those numbers
yesterday would have put a real close on the wrong day and broken the series; the
rule caught a **dating** error, not a value error, which is the harder of the two to
see. Both closes are now carried.

### The September-odds field outlived its meeting

`fed_hike_odds_sep` described a decision that has happened. An input named for a
pending event that has since resolved is worse than a stale number — it asserts the
past is still open. Replaced with `fed_hike_odds_oct` and a cumulative December
figure, the check that reads the FedWatch sentence repointed, and the FOMC catalyst
rolled from 16 September to 28 October.

Same class as the postponed Oman talks on the 14th: **a catalyst list is only honest
if entries leave it when they resolve.**

### The page broke again, the same way

Renaming that field and `ust_10y_intraday` left three `toFixed()` calls on
`undefined`. Engine 100/100 and verifier all-green while the page threw on load —
`validate.js` caught it.

**Third time in four days.** The pattern is now unmistakable and worth stating as a
rule rather than an observation: *every* rename or removal of a payload field is a
page change, because the page reads the payload by name. The data-level harnesses
cannot see it by construction. The runbook now says to grep the page for a field
name before renaming it, not after.

### Also

- Catalysts went out of date order when the FOMC entry was rolled to October — caught
  by the ordering check, which exists precisely because a list that looks sorted is
  not the same as one that is.
- Four prose figures went stale behind the input changes ($104.61, $96, +66.0%,
  +7.95%) and were caught by prose traceability rather than by eye.

**Checks: engine 100, independent verifier 212, requirements checklist 23/23.**

## 2026-09-16 — The strip rolled, a refactor that deleted four inputs, and a VIX close that would not chain

FOMC day, and the day the September VIX contract settles. The expiry guard written
on Monday fired on schedule, which is the first time a check here has caught
something before it became a defect rather than after.

### The strip is rolled

The September contract settled today and is dropped: a settled contract is not a
forward price. The three that remain are still 4 September quotes — a sixth day of
searching produced nothing but the same levels beside a spot near 14.9, which dates
them rather than confirming them. Dropping the front contract moves the horizon blend
by 0.04 and changes **no** fund's volatility tilt, so the roll is safe; the curve now
runs on 3 contracts and 4 knots, and the page says so.

### Market inputs refreshed

The 10-year closed **5.00%** on 15 September after touching **5.04%** — its highest
since 2007. Brent settled **$108.75** (+66.0% y/y), WTI $105.83, and equities have
fallen in six of the last seven sessions. FOMC odds 92%. Volatility & risk appetite
cut 3.0 → 2.5 and growth 4.5 → 4.0; gauge 2.44 → 2.39. Weights unchanged.

### A VIX close that would not chain

The 15 September close was reported as *"16.93, down 0.27 points or −1.57%"*. Those
three cannot all be true against a 17.10 prior: −0.27 gives 16.83 and −1.58%, while
16.93 is −0.17 and −0.99%; for −1.57% to land on 16.93 the prior would have to be
17.20. **No close is published for the 15th.**

The 14th, by contrast, is solid — and by arithmetic rather than by counting sources.
One outlet dated the +7.95% move to the 15th, but 15.84 (a confirmed 11 September
close) × 1.0795 = 17.10, and the session after Friday the 11th is Monday the 14th.
The chain settles the date.

### The VIX fields were refactored into a series — and the refactor deleted four inputs

`vix_latest` / `vix_next_close` / `vix_prev_close` / `vix_prev` / `vix_spike` had
grown around a single two-day episode and did not generalise: adding two more closes
would have needed another pair of fields. They are now one `vix_history` list with
everything derived from it, so the move percentage is computed rather than asserted
and cannot disagree with the levels.

**The replacement range ran past its intended end and silently deleted
`spx_close`, `wti_settle`, `brent_wk_pct` and the equity levels.** Nothing caught it
directly: the "every published input is cited" check finds *orphaned* inputs, not
*removed* ones. What surfaced it was the prose that cited them failing traceability —
a check built for a different purpose catching this one sideways. Restored.

Three new checks on the series itself: every close on a weekday, dates in order with
no duplicates, and the published move reproducing from the last two closes. The
verifier re-derives the whole chain rather than just the last pair.

### A lag that is now stated rather than silent

Withholding the 15th leaves the VIX series one session behind `AS_OF`. That is the
right outcome, but a *silent* lag is not: a check now reports the gap in its own name
and fails beyond five sessions. A series that quietly stops tracking is the failure
mode this is for.

### The page broke and the engine could not see it

Removing those fields left four `toFixed()` calls on `undefined` in the volatility
lede. **All 100 engine checks and all 212 verifier checks passed** while the page threw
a JS error on load — both harnesses read the payload, and the payload was fine.

`validate.js` caught it. This is the second time in three days that a page-level
failure was invisible to the data-level checks (the catalyst block on the 14th was
the first), and it is the same lesson from the other direction: **the payload being
correct says nothing about the page working.** The lede is rewritten around the
current picture rather than patched.

### Also

- `$105` was still being quoted as the *current* Brent level in three notes. It passed
  the traceability guard by matching the prior settle at $104.61 — traceable, and
  wrong for what the sentence claims. A figure can be sourced and still be the wrong
  figure for its sentence.
- One of my own edits duplicated "a four-month high" inside a sentence. Caught by
  reading the rendered output rather than by any check.

**Checks: engine 97 → 100, independent verifier 209 → 212, requirements checklist 23/23.**

## 2026-09-14 (second pass) — The Hormuz bypass was shut, and both harnesses carried the same wrong constant

Research turned up two developments that matter more than anything in the code, and
the code review found a tolerance that was wrong in *both* the engine and the
supposedly independent verifier.

### The bypass is shut

Drone strikes launched from Iraq on 10-11 September hit Saudi Arabia's **East-West
(Petroline) pipeline** and Riyadh closed it on the 11th; satellite imagery shows fire
damage at a pumping station. That 1,200 km line to Yanbu on the Red Sea was moving
roughly **5.0 mb/d specifically to route around the Strait**.

This undercuts the offset this model was leaning on. Goldman's "two-thirds of pre-war"
reading — 15.5 mb/d against a 23.0 mb/d baseline, published here two days ago — is
dated **28 August**, and a material part of what it measured ran through the line
that is now shut. No post-shutdown flow figure has been published, so none is
invented: the flow reading now carries its own as-of date and the note says plainly
that two-thirds is the last measured level and is **stale in a knowable direction**.

### The diplomacy was called off

The Oman meeting at which Iran was to unveil the temporary shipping lane agreed with
Muscat was postponed on the day, "in the interests of consensus", with no new date.
Last week's note said this model was not pricing that diplomacy. That was right.

It is no longer a dated catalyst, but it is **not dropped either** — a new
`POSTPONED` block carries it, because "the thing that was going to settle this did
not happen" is information, and silently removing the row would read as though the
meeting had gone ahead.

Geopolitics & energy cut **1.5 → 1.25**. Still not at the floor, for the same reason
as before: the stress table models full closure and Brent above $130. Gauge 2.46 → 2.44.

### Monday's close: mislabelled data, discarded

One search returned S&P 7,657 / Nasdaq 26,333.04 / Dow 52,573.29 / VIX 15.84 as
Monday's close. Every one of those is **Friday's** figure to the decimal, and
same-day reporting had Monday *falling* on oil and AI names. A day cannot be both
+0.9% and lower. Discarded, and recorded in CLAIMS as discarded. Market inputs stay
at Friday's close.

### A hand-picked tolerance, wrong in both harnesses

Cutting a driver to 1.25 broke the check that the weighted composite of the reported
1-5 scores equals the headline gauge. The error was **0.0065** against a hand-picked
tolerance of **0.006**.

The score was not the problem. Each reported score is `to5()` rounded to 2dp and the
weights sum to 1, so the composite carries up to 0.005 of rounding, and the gauge
itself rounds for another 0.005: the **derived** bound is 0.010. The 0.006 had been
passing only because the scores happened to round favourably.

Worse, the independent verifier carried **the same 0.006** and failed the same way on
the same day. Both sides wrong in the same direction is exactly what an independent
verifier exists to prevent — and it did not, because the constant had been *copied*
rather than re-derived. Both are now derived from publication precision.

This is the second time a hand-picked tolerance has been the defect rather than the
check (the first was 0.0614 against a hand-picked 0.06 on 2026-09-06).

### A tolerance left behind by a precision change

Yesterday `port_k` moved from 3dp to 5dp. The check that the portfolio k equals the
ex-cash weighted average still allowed **0.006** — roughly **1200x** looser than a 5dp
figure warrants, and it would have passed a materially wrong average. Now derived
from the published precision, and verified to bite on a 0.001 perturbation that the
old tolerance swallowed. The tech-gap check had the opposite problem, 0.006 where
three 2dp figures propagate to 0.015 — too tight is a defect too, it just waits
longer to fire.

**The rule these three share:** a tolerance is only as good as the precision it was
derived from, and it must move when that precision moves. A copied constant does
neither.

**Checks: engine 97, independent verifier 209, requirements checklist 23/23.**

## 2026-09-14 — A contract that expires on Wednesday, and a tolerance that policed itself

Monday. No 14 September market data was reported yet when this ran, so the market
inputs stand at Friday's close; `REVIEW_DATE` moves to today, `AS_OF` stays at
2026-09-11. Research corrected one date, and the code review found three defects
plus two flaws in checks I wrote during the same pass.

### The front VIX contract settles on Wednesday and nothing knew

The strip's September contract settles **16 September**. Maturities are measured to
the centre of the 30-day window each contract prices, so the front maturity stays
*positive* until 1 October — which means the existing "maturities are positive and
strictly increasing" check would not have fired for another fortnight, while the
bootstrap interpolated through a contract that had stopped trading.

Now checked against `REVIEW_DATE`, so it fires the day a contract expires. Verified
by moving the review date to Thursday: both the expiry guard and the days-to-front
check fail.

### The BoJ catalyst was on the wrong day

Listed as 17 September. The Bank of Japan meets **17-18** and the decision lands on
the **18th**. The FOMC entry was right (15-16, decision the 16th) — the error was
dating one two-day meeting from its start and the other from its decision.

### Scenario drawdowns did not reconcile, for the third time

Two of the ten stress rows were 0.1 out from their own printed cagr and vol. This is
the same defect as the peso figures (2026-09-03) and `ret_per_dd` (2026-09-11): a
published figure computed from raw values while its inputs print rounded. Each time
it was fixed where it was found rather than everywhere the pattern occurs.

The substantive cause here was different, though, and worth separating: the
**published `port_k` was lossy**. At 3dp, the AI-capex row reconstructs to −42.34
from the exact coefficient and −42.35 from the published 1.618 — which print as
−42.3 and −42.4. Published at 5dp now. Rounding the scenario inputs as well is a
consistency fix, not a caught bug, and it is recorded as such.

### The stub counterfactual could have dropped a second fund

`_best_without(3)` forces Global Technology to zero and re-optimises. It required
non-zero sleeves to be at least 5% — but permitted *other* sleeves to be zero too,
so a two-fund portfolio like [50, 50, 0, 0] was reachable. The stub's "cost" would
then be measured against something the objective forbids, which is precisely the
error the concentration-cap guard beside it was added to prevent.

It is not binding today — the answer is [15, 50, 35, 0], holding all three — so this
is a latent bug closed by reasoning rather than by a failing test, and it is recorded
that way rather than dressed up as a catch.

### Two checks I wrote in this same pass were wrong

**A check that compared the engine to itself.** The new scenario-reconstruction check
computed `round(port_k(OPT_W), 5)` locally instead of reading the published value —
so it could not detect the payload publishing a lossier figure, the one thing it
existed to catch.

**A tolerance that policed itself.** Having fixed that, the check still would not
fire. It used a bound derived from half a unit in the last published place of each
input, propagated through the drawdown formula. That bound is correct and useless:
as `k` is published less precisely its error term grows, so the tolerance grows in
lockstep with the error it is meant to police. Three bite tests passed in a row
before this became obvious.

The honest question was never "is the error inside a bound I derived" but "does a
reader reconstructing from the published row land on the printed number". That is
now asserted directly, with no tolerance to get wrong — and it fails immediately at
3dp and 2dp.

This is the fourth first-run-green check in a week. Yesterday's note said a check
written as "the right words are present" rarely holds while one written as "the
quantities stand in the right relation" usually does. Today adds the sharper
version: **a tolerance derived from the same quantity it is checking cannot detect a
defect in that quantity.** When the check and the thing checked share a parameter,
the check is a tautology wearing arithmetic.

### The catalyst block had been missing from the page for three days

The worst find of the pass, and it was found by eye rather than by any check.

The **"Not in these numbers yet"** block — the pending-catalyst list added on
10 September — was deleted from the markup by the conciseness edit on the 11th. That
edit replaced the whole "Keeping this current" section, and the catalyst card sat
inside the replaced range. Three days, three reviews, and nothing caught it:

- The payload still carried all four catalysts.
- The engine still checked they were in date order and still pending.
- The verifier still re-derived them independently.
- `validate.js` reported **no JS errors** — because the renderer opens with
  `if (!host || !D.catalysts) return;`, so a missing mount point is a silent no-op.

Every check validated the data. None validated that the data reached the screen. The
defensive guard I wrote to make the renderer robust is exactly what hid its absence.

Restored, and **check F** added: every payload collection the page is meant to render
must actually appear in the DOM — exact counts for lists (catalysts, sources, fund
slides), at-least counts for charts that legitimately draw extra marks. Verified by
deleting the mount point again.

Two of the five selectors were wrong on the first run, and both were mine rather than
the page's: the driver list has 7 drivers plus a weighted-composite row, and the
frontier draws 42 circles for 29 points because it marks both portfolios. Checked
before filing.

**Checks: engine 95 → 97, independent verifier 209, requirements checklist 22 → 23.**

## 2026-09-13 — Stale reference data, and a magic number that turned out to be right

Sunday. No market data since Friday's close, so this was a scrub of the things that
do not move with the tape — and most of what it found had been sitting there for
weeks.

### The 2026 VIX low moved on 4 September and the model did not notice

The page carried **14.18 (17 August)** as the year's low, which is what it was when
the model adopted it. On **4 September the index slid to 13.80** just before the
payrolls release, then rebounded to close 14.32. The low had been superseded for nine
days. Both are now carried — the August print is still cited historically, but it is
no longer the low — and the source entry that called 14.18 "the complacency baseline
this model measures the ramp against" is corrected: the ramp is measured against the
curve, not against either low.

The same research also re-dated the one-month high: two accounts put the spike peak
at **16.82 on 2 September**, not 16.80 on the 1st. That is coherent with the 2 Sep
*close* of 16.34 being the spike; a 1 Sep intraday high above a higher 2 Sep close
was not.

### A magic number, finally sourced — and it was right

`vol_beta` for the covered-call sleeve was `1.22 * 0.68`. The **0.68** had been an
unsourced constant since launch, flagged as undocumented on 10 September and never
resolved. J.P. Morgan's own JEPQ fact sheet (31 July 2026) publishes a
since-inception annualised standard deviation of **13.9%** against the Nasdaq-100's
**20.4%** — a ratio of **0.681**.

So the constant was right to two decimals, and had been for months. That is worth
being clear about: being correct is not the same as being *sourced*, and an unsourced
number that happens to be right is still a number nobody can check. It is now derived
from the two published figures, both are in the payload, and the independent verifier
reads them from there rather than hard-coding its own copy — it had been carrying the
same `1.22 * 0.68` on its side, so the two agreed with each other and with nothing
else.

The other two vol betas (Asia 1.05 × 0.92, Global Tech 1.30) remain **assumptions**
and are now labelled as such in the code and in CLAIMS.md. Fidelity publishes a 3-year
annualised volatility of 17.23% for the Global Technology fund, which implies a ~1.30
beta only if S&P realised vol over that window was ~13.3% — plausible, unverified, and
not the same quantity, since this beta applies to forward implied vol. Recorded as a
cross-check, not a confirmation.

### Look-through data was a month and a half stale

The JEPQ table was on the **30 June** fact sheet, 73 days old. On the 31 July sheet,
**Tesla has left the top ten and Broadcom has entered**, and six of the ten weights
had moved. The existing check only asked whether the weights summed to a plausible
30-60%, which a stale-but-coherent table passes comfortably.

Fidelity's sector breakdown had moved too — every weight, and the residual line
changed from "Managed funds 0.94%" to "Cash and equivalents 0.47%".

Both refreshed. New checks: look-through data must be within 60 days of the review
(one monthly publication lag and no more), and weight-ranked rows must descend.

### Three date problems underneath that

- The money-market look-through was dated **"2026-08"** while carrying *today's*
  T-bill yields — and it carried them as a hand-typed copy of `MACRO`'s values with
  nothing tying the two together. Now derived from the same inputs and dated properly.
- The Fidelity entry was dated **"2026"**. A year is not a date and cannot be checked
  for staleness. It is now the retrieval date, with the note saying so explicitly:
  Fidelity's page does not publish its own snapshot date at the source reachable from
  here, so the figures are its latest month-end, not a 13 September position.
- Fixing those exposed a conflation the model had lived with from the start.
  **`AS_OF` and the review date are different things.** `AS_OF` is the market data
  date — the last trading session every price comes from. On a weekend review,
  reference data retrieved during the review is legitimately *newer* than the market
  snapshot; the first version of the freshness check called that "stale by −2 days".
  `REVIEW_DATE` now exists alongside `AS_OF`, both appear in the footer, and a check
  asserts the review is never before the market date.

### Two of my own checks were wrong before the data was

- The ordering check flagged the money-market rows as out of order. They are a yield
  **curve**, ordered by tenor: 5.138 / 5.517 / 5.717 ascends correctly. Scoped to
  weight-ranked kinds.
- C1 scanned only static markup, so figures hard-typed into the page's own JavaScript
  prose maps were invisible — the money-market bullet carried a `"Live curve: 91d
  5.14% · 182d 5.52% · 364d 5.72%"` copy of the T-bill inputs. Derived now, and C1
  extended to scan those maps.

C1's extension also confirmed yesterday's finding again. Injecting a wrong `4.11%`
into that bullet, **C1 passed** — 4.11 coincides with something among ~400 payload
numbers — and **C2's ratchet caught it**. Value-matching cannot catch a wrong figure
whose value collides; only the ratchet stops one being introduced.

### One thing I checked and did not file

The Asia fund's slide appeared to show "~72% US · ~16% Asia · ~12% Europe", which
would be the Global Tech index mix on the wrong card. It was not: reading the slides
individually shows each has its own bullets. The apparent overlap was an artifact of
`innerText` concatenating across sibling cards in my query, not a rendering bug.

**Checks: engine 88 → 95, independent verifier 209, requirements checklist 22/22.**
Six new checks verified to bite.

## 2026-09-12 — The page's central geopolitical claim was contradicted by its own oil price

Saturday, markets closed, so the 11 September inputs are complete for the week.
Research closed the last two open gaps and turned up a substantive error in the
driver that carries the portfolio's largest macro risk.

### "A ~93% shutdown" was the wrong measure

The geopolitics note read the Hormuz disruption off **vessel counts** — 6 transits a
day against a ~85 baseline — and called it *"a ~93% shutdown"*. Two things are wrong
with that.

**The vessel counts themselves disagree by about five times.** IMF PortWatch logs 6 a
day across all transits; Lloyd's List Intelligence logs 14, counting only cargo
vessels over 10,000 dwt; the US government claims around 30. Al Jazeera ran a piece
on 3 September specifically about the gap between US-claimed transits and ship-tracker
data. This model published one of those numbers as settled fact.

**More importantly, vessel count is not supply.** Goldman puts Gulf crude and product
exports at 15.5 mb/d against a ~23 mb/d pre-war baseline — about two-thirds, up from
a 5.5 mb/d trough in March — with roughly 5 mb/d moving through dark crossings and
ship-to-ship transfers. That is about a **third** of supply lost, not 93%.

The tell was internal, and it had been sitting on the page for days: **$105 oil is
not what a 93% shutdown prices.** The model's own Brent input contradicted its own
geopolitics narrative, and nothing was comparing them.

Both measures are now published and both appear on the page, with the point stated
plainly: they measure different things and the oil price follows the volume one. The
score is **held at 1.5 rather than raised** on the flows recovery, because that
recovery is already in the $104.61 price — crediting the driver for it would count
the same good news twice.

Four checks added, three verified to bite.

### A mixed baseline inside the fix

The first version of the correction paired Goldman's 15.5 mb/d with a 20.0 mb/d
baseline taken from a different source measuring Hormuz transit alone. That gives a
22% loss — which flatly contradicts Goldman's own "two-thirds" headline. Their note
says exports are 15-16 mb/d and "still 7 to 8 mb/d below pre-conflict", so their
baseline is ~23, and 15.5/23.0 = 67%.

Caught because the percentage is **derived rather than typed**: printing it showed 22%
where the source said a third. Two measures of the same strait are not
interchangeable just because both are quoted in mb/d. The baseline is now tied to the
source's own pair by a check.

### Gaps closed

- **The 11 September VIX close is confirmed: 15.84, −11.21%.** Yesterday only a midday
  −12.50% was available. The close also corroborates the 10 Sep figure arithmetically:
  15.84 / (1 − 0.1121) = 17.84, against one outlet that printed "near 17.89".
- **Iran and the GCC meet in Oman on Monday 14 September** — now a catalyst, and the
  single largest swing factor for the energy driver. One search summary dated it the
  15th; the Monday after Friday 11 September 2026 is the **14th**.
- The VIX futures strip still has no fresh quote. Third day open, still recorded open.

### Prose traceability — the hole flagged yesterday, now closed

checklist.js C1 scans only the static page markup, so numbers written into the
**payload's own notes** were never checked. That is how the monetary note kept
asserting the 10-year "closed 4.92%" after the input moved to 4.96%, and the earnings
note kept "$106 oil" against a $104.61 settle — the Brent guard missed the second
because it only looks within 20 characters of the word "Brent".

The verifier now requires every number in every driver, region and fund note to be a
rounding of some payload quantity. It flagged 15 on its first run. Two were the stale
figures above. The rest were **model assumptions living only in prose with no
published counterpart** — the 78% covered-call upside capture, the 1.3pp NDX growth
premium, the 5.25% pre-lengthening short-rate assumption, the Nikkei and KOSPI closes,
Lloyd's 10,000 dwt threshold. All are now inputs, which is where a number that moves
the model belongs.

Exclusions are stated rather than fudged: calendar years are labels, tenors like
"364d" are identifiers, and index names that contain a number ("S&P 500") are names.

### A check that passed while its subject vanished

The bite test caught one of the new checks failing to fail. "The disputed vessel
counts are all published" tested that three strings appear in the note — so collapsing
all three counts to the same number passed it, while the disagreement the check exists
to record had disappeared. It now asserts the counts are distinct and the spread is
at least threefold.

That is the third time a first-run-green check has turned out not to bite. The
pattern is consistent enough to name: **a check written as "the right words are
present" almost never holds; one written as "the quantities stand in the right
relation" usually does.**

**Checks: engine 82 → 88, independent verifier 208 → 209, requirements checklist
22/22.**

## 2026-09-11 (second pass) — The breakout reversed, and a driver was scored below its own stress row

Full checklist run plus a research pass to close the three gaps recorded this
morning. All 22 requirements pass. Two of the three gaps are closed with confirmed
figures, and the volatility call published earlier today needed correcting within
hours.

### The correction

This morning's page was headlined **"The calm broke — from the spot side"**, on the
10 September VIX close of 17.84. The very next session reversed most of it: the
S&P 500 rose 0.86% to 7,656.98, its first gain in five; WTI settled down 2.4% at
$100.05; Brent settled down 2.8%; and the VIX was **−12.50% at midday** on news that
Tehran will meet Gulf states in Oman about the Strait.

So the range break did not hold. The headline is now **"A range break that did not
hold"**, and the driver note says plainly that this model has twice mistaken a single
session for a regime change and is not doing it a third time. No confirmed 11 Sep VIX
close was found, so none is carried — the reversal is recorded as the intraday move
it verifiably was.

### A driver scored below the worst case on its own page

Geopolitics & energy was at **1.0, the floor of the research scale**, with a note
saying the driver had "no room left to worsen". On the same page, the Hormuz row of
the stress table models full Strait closure and Brent above $130 against a settle of
$104.61 — a strictly worse state. Both cannot be true.

Raised to 1.5, and the inconsistency is now machine-checked: no driver may sit at the
scale floor while the page models a state worse than the one it describes. The
closure level is published as an input so the scenario and every note citing it
cannot drift apart. Verified to bite.

### Gaps closed

- **Brent now has a confirmed settle** — $104.61 on 11 Sep, −2.8% on the day, +8.7%
  on the week, still above $100. This morning's figure was a timestamped intraday
  print because sources spread $102–108 with no settle confirmed.
- **The 2-year Treasury yield is no longer stale** — 4.63% on 11 Sep against the
  4.377% carried since 7 Sep, a 25bp move. The 10-year is 4.96% and the 30-year 5.36%.
- **The VIX futures strip still has no fresh quote.** Every source found still echoes
  the 4 September levels beside a spot near 14.9. The curve stays on its quote date;
  the gap remains open and is recorded as open.

### A new check, and a flaw in it found by its own bite test

The verifier now asserts that **every published input is cited somewhere** — in code,
in prose, or in the page markup. This is the inverse of checklist C1: C1 says every
figure on the page traces to an input, this says every input reaches the page.

It matters more than housekeeping. An uncited input is a number sitting in the
payload that can whitelist a *wrong* page figure by coincidence — which is exactly how
a stale −40% drawdown passed C1 yesterday, by matching an unrelated frontier weight.
Fewer unused numbers means a stricter C1.

It immediately found eight orphans, most created by yesterday's conciseness pass:
`ust_10y_wk_high`, `ust_2y`, `ust_30y`, `ea_hicp_2027`, `ph_core_jul`,
`bsp_infl_2027`, `brent_wk`, `ltcma_6040plus`. Five were dropped as no longer earning
their place; three were freshly researched and are now cited in the notes.

**The first version of this check was broken, and its own bite test caught it.** A
probe input of 1234.56 was reported as cited. The cause: the check generated an
"abbreviated thousands" candidate as `value/1000` rounded, which for anything between
1000 and 9999 produces the token **"1"** — and "1" matches somewhere in any document.
Worse, that bug had made the check pass on the eight real orphans above, so its first
green run was false. Fixed by only generating that candidate when it is a distinctive
token, and requiring every candidate to be at least two characters.

Two lessons, both already in this file in other forms: a check is not verified until
you have watched it fail, and a check that passes on its first run deserves more
suspicion than one that fails.

### Also

- The US note still said the 10-year "closed 4.92%" after the input moved to 4.96%.
  Payload prose is not covered by C1, which only scans static page markup — noted as
  a remaining hole rather than papered over.
- `checklist.js` requirement 6 was still labelled "net 5y CAGR" three days after the
  mandate went to ten years. The check itself was correct; only its name was stale.

**Checks: engine 81 → 82, independent verifier 207 → 208, requirements checklist
22/22.** Both new checks verified to bite.

## 2026-09-11 (editing pass) — Made the page concise, and found three stale figures doing it

Asked to make the page concise. It is **28% shorter** — 54,333 to 39,062 characters
of rendered text, 30.2 to 22.7 phone screens — with no requirement dropped: still
81/81 engine checks, 207 verifier checks and the full requirements checklist.

### What was cut

- **Driver and region notes, 10,845 → 4,937 chars.** These had accumulated a running
  commentary on the model's own past mistakes — "this model said last week…",
  "previously MARKED DOWN from 6.05…", "the previous read was wrong in an instructive
  way". That history is real and worth keeping, but its home is this file, not a
  driver tile on a phone. The notes now lead with the judgement and the two or three
  numbers behind it.
- **The on-page review runbook, ~1,100px.** It duplicated `monitoring/README.md`,
  was an operator's checklist rather than anything a reader of the portfolio needs,
  and had itself gone stale (it still described the VIX bootstrap as "spot plus the
  two nearest futures"; it has used four contracts since 8 September). Replaced by
  the one paragraph that matters: nothing refreshes itself, the header carries the
  as-of date, and the procedure lives in the repo.
- **The sources list, ~2,650px** — nearly three phone screens. All 37 sources and
  every link are still there, now behind a `<details>` summary showing the count.
- The drawdown-model card, the report's setup and conclusion sections, the peso note
  and the fee-provenance note, all trimmed without losing a claim.

### Three stale figures found while editing

Reading the page closely for length is a different pass from checking it for
correctness, and it turned up three things three days of audits had missed:

1. **Global Technology's drawdown was printed as −40%** against a modelled **−57.6%**.
   Hard-typed, and 17 points wrong.
2. **"Bootstrapped piecewise from the three observable points"** — the curve has used
   five knots (spot plus four futures) since 8 September.
3. **"Spot fell back toward its 2026 low while the curve held"** — last week's story,
   printed in the week spot broke out to 17.84.

All three now render from the payload.

### The check that should have caught them, and did not

`checklist.js` carried a check named "no stale hard-typed figures found this pass".
It was a **denylist of specific strings from past incidents** — `16.44`, `0.23pp`,
`out of 969`, and so on. A denylist can only catch a figure that has already been
found stale once. It passed clean on all three of the above, because they were new.
This is the same failure mode as the targeted prose guards on 9 September: a list of
yesterday's mistakes is not a detector.

Replaced with the positive form of runbook invariant 3, in two parts:

- **C1 — traceability.** Every hard-typed number in the static markup must be a
  rounding of some payload number. Getting to zero violations required publishing
  `regional_tilt_per_pt` and a derived `real_yield` block, which were the last two
  page figures with no payload counterpart.
- **C2 — ratchet.** C1 has a limit worth stating plainly: it cannot catch a figure
  whose *wrong* value happens to coincide with an unrelated model number. The −40%
  is exactly that case — 40.0 appears in the payload as a frontier weight — so C1
  alone would not have caught it either. C2 freezes the count of hard-typed figures
  at 41, all of them inputs and constants. A new hard-typed figure cannot be added
  without tripping it. Verified by reinstating the −40%: C1 passes, C2 fails.

That pairing is the actual lesson. The first check tells you a figure came from
nowhere; only the second stops a wrong one being typed in the first place.

## 2026-09-11 (research + audit) — The calm broke, and the curve did not move with it

Search was available again after being down for all of 10 September, so this was a
full input refresh as well as an audit. Nearly every macro input moved, the broad
gauge fell 2.65 → 2.43, and the optimised weights did not change at all.

### What actually happened in the market

- **The ECB hiked.** Deposit rate +25bp to **2.50%** on 10 Sep, MRO 2.65%, MLF
  2.90%, effective 16 Sep — the second and final move of its shortest campaign
  since 2011, taken explicitly because the energy shock will hold inflation above
  target for an extended period.
- **August CPI printed on 11 Sep.** Headline **3.4%** unchanged and in line; core
  **2.4%** y/y, better than the 2.5% this model carried; but core rose 0.3% m/m
  against a 0.2% consensus, headline 0.4% m/m with gasoline contributing over a
  third, gasoline **+27.4%** y/y and fuel oil **+52%**. Disinflation intact
  underneath, energy eating it in real time.
- **September FOMC went from a coin-flip to near-certainty.** CME FedWatch
  **58% → 70% → 85.6%** across 4, 10 and 11 September. The US 10-year closed
  **4.92%**, a ten-year high.
- **Brent went through $108** on 10 Sep, highest since 19 May, **+61.6% y/y**
  against +47% a week ago. Saudi output fell ~1.9 mb/d after Houthi strikes; US
  CENTCOM confirmed five Iranian tankers destroyed; tanker rates at record highs.
- **The peso set another record low**, 62.68 on 11 Sep, 62.775 intraday.
- **The VIX broke out.** Closed **17.84** on 10 Sep, +8.38%, after touching 18.17 —
  ending a 28-session range of 14 to 17.

### The judgement call this pass turned on

For three weeks the central claim on this page was that the market was priced for
calm it did not expect to keep: spot near its 2026 low while the curve priced 19+
by December. **That gap has now closed from the spot side.** The obvious move was
to re-anchor the volatility curve on 17.84 and re-run everything.

That would have been wrong, and the model does not do it. The futures strip has
not been re-quoted since 4 September. Every source found on 11 September still
echoes the same four contract levels — 16.57 / 18.41 / 19.08 / 19.26 — *alongside
a spot of about 14.9*, which dates those quotes rather than confirming them.
Splicing a 10 September spot onto a 4 September strip does not produce a newer
term structure; it produces a front-month backwardation that no market printed,
and that artefact would flow straight through the vol ramp into every fund's tilt
and into the optimiser.

So the curve keeps its own spot of 14.32, paired with the strip it was bootstrapped
from and with the `VIX_QUOTE_DATE` introduced yesterday. The latest observation is
published as a separate, separately-dated field, the 3.52-point divergence is stated
on the page rather than buried, and the news is carried by the volatility **driver
score**, which is a judgement, rather than by the curve, which is an arithmetic
object requiring a consistent snapshot. Six checks enforce the separation, including
one that fails if the curve's t=0 is ever silently replaced by the latest spot.

### Scores

Gauge **2.65 → 2.43** (1–5). Geopolitics & energy cut to the **floor** of its scale;
monetary policy 3.5 → 2.5; growth 5.5 → 4.5; earnings 7.5 → 7.0; volatility &
risk appetite 3.5 → 3.0. Valuation support was the one improvement, 7.5 → 8.0 —
the same earnings got cheaper. Regions: US 5.5/5.5/6.0/6.5 → 4.5/5.0/5.5/6.5,
Europe 3.0/3.5/4.0/4.5 → 2.5/3.0/3.5/4.5, Asia 6.0/6.5/7.0/7.5 → 5.0/5.5/6.5/7.5,
Philippines 6.0/6.0/5.5/5.5 → flat 5.5. Every ten-year anchor held; all the cuts
are at horizons under a year, which is what a terms-of-trade shock should do to a
ten-year mandate.

Two notes now record calls that went against this model rather than quietly
dropping them: the Asia note says plainly that last week's read of the early-September
bounce was too generous at the near horizon, and the volatility note says that being
right about the repricing a week later by a different route is **not** the same as
having been right when it first made the call and retracted it.

### Result

Optimised weights are **unchanged at 15 / 50 / 30 / 5** despite every input moving.
Net CAGR 7.58% → 7.49%, drawdown −25.6% → −25.7%, baseline 7.33% → 7.25%. The
allocation is not sensitive to a week of bad news, which is worth more as evidence
than a reshuffle would have been.

### Defects found and fixed

1. **A guard that had stopped biting.** The scenario rows now interpolate the hike
   odds from the input, so the check that "prose matches the input" passed with the
   input reverted to 58 — the prose moved with it. A presence test was no better,
   because the notes legitimately carry the figure's history ("up from 58% a week
   ago"), which satisfies a presence check with a stale number. The guard now reads
   the FedWatch sentence in the monetary-policy note — the one place the live figure
   is asserted by hand — and requires the first percentage in it to be the input.
   Verified to bite.
2. **The Brent guard was too narrow in the other direction.** Written on 10 Sep to
   require every quoted Brent figure to equal spot, it rejected the true statements
   "passed $108 on 10 Sep" and "at $106 rather than $96". The rule should be that a
   quoted figure matches *some published input*, not that it matches spot, so the
   dated high and the prior level are now published and the guard accepts any of the
   three. Same scoping lesson as the $130 counterfactual, in the opposite direction.
3. **The odds check's number format was hard-coded.** It rendered the input with
   `:.0f`, which matched "58%" but not "85.6%", so refreshing the input failed a
   check that was testing the formatter rather than the prose.
4. **`brent_yoy` was a typed constant** beside a typed `brent`. They were consistent
   only because someone kept them so. The y/y is now derived from the level and a
   published year-ago base, so the two cannot drift apart.
5. Stale page narrative: the volatility panel headline and lede, the rationale-report
   lede, the `#volpara` term-structure paragraph and the whole "what changed this
   week" block all still described the calm holding. Rewritten, and every figure in
   them now renders from the payload rather than being typed.

### Honest limits on this pass

- **Brent has no confirmed settle.** Intraday sources on 10 Sep spread $102 to $108.
  The level is carried as a timestamped print ($105.82, 11 Sep 09:15 ET) rather than
  presented as a close, and CLAIMS.md records the spread.
- **One outlet printed two different VIX closes for 10 Sep** — 17.84 (+8.38%) and
  17.47 (+6.14%). Both imply the same 16.46 prior close. 17.84 is carried, confirmed
  by a second independent search, and the discrepancy is recorded rather than hidden.
- **The 2-year Treasury yield is stale.** No 10 Sep print was found; it is marked
  STALE in CLAIMS.md rather than rolled forward on the 10-year's move.
- **Hormuz transits** are 6 on PortWatch's latest published day, reported via search
  rather than read at PortWatch. A separate non-PortWatch estimate put traffic nearer
  10/day on 10 Sep; both are recorded.
- 14.53 surfaced again as a "7 September" VIX print. 7 September 2026 was **Labor
  Day** and US markets were closed, so there is no such close — the same figure this
  model discarded on 2026-09-08 when it was labelled 5 September, which was a
  Saturday. Discarded again.

**Checks: engine 76 → 81, independent verifier 197 → 207, requirements checklist
21/21.** All six new checks verified to bite by injecting the defect they target.

## 2026-09-10 (audit) — A time axis three days off its own prices, and a peso figure that meant something else

**No research was possible this pass.** `WebSearch` was unavailable for every
query attempted and direct fetches are blocked by the egress proxy, so not one
input was refreshed and `AS_OF` stays at 2026-09-09. Everything below is math,
code and internal-consistency work, which needs no network. Six defects.

### 1. The VIX futures maturities were measured from a Sunday

The strip's four maturities were hard-typed constants. Backing each one out
against the contract settlement rule — a VIX future settles the Wednesday 30 days
before the third Friday of the following month, and prices the 30-day window
centred 15 days later — gives an implied base date of **6 September 2026 for all
four**. That is a Sunday. It is neither the quote date (Friday 4 September, the
close every level on the strip comes from) nor `AS_OF` (9 September).

So the forward-variance integration was running a 4 September curve off a
6 September origin: the time axis had drifted away from the prices sitting on it,
and would have drifted further every time `AS_OF` moved without anyone noticing,
because nothing checked a typed constant.

The effect was small — the horizon blend moves 18.93 → 18.92, the ramp 4.613 →
4.595, and one fund's volatility tilt by 0.01pp — but the mechanism was broken,
and 3M implied vol did move 17.43 → 17.35. Maturities are now **derived** from
`vix_settlement()` and a new `VIX_QUOTE_DATE`, so the base date is provably the
quote date. `MACRO["vix_futs_levels"]` carries levels and contract months only;
there is nothing left to type wrongly.

Six checks added. The strong one lives in the independent verifier, which
re-derives the settlement calendar from scratch and asserts that **every
published maturity implies the same base date and that it is the quote date** —
the check that would have caught this the day it was introduced. The engine-side
checks (quote date is a weekday, quote date is not after `AS_OF`, settlements
land on Wednesdays 30 days before a third Friday) are tripwires against
re-hardcoding rather than independent verification, and are described that way.

### 2. "Value at expected trough" was not the trough

The peso illustration printed ₱744,000 under the label *Value at expected
trough*, computed as the drawdown applied to the opening ₱1,000,000. But the same
page defines drawdown as the expected 10-year maximum, **peak to trough**. Those
two statements cannot both hold: at 7.58% for ten years the modelled peak is
about ₱2.08M, so a peak-to-trough drawdown of 25.6% arriving late in the mandate
troughs near ₱1.54M, not ₱744k — a factor of two apart.

The number is worth printing; it is the worst case for money invested *today*,
before any growth cushion exists, which is the number that matters to someone
deciding now. The label asserted the other reading. Renamed to
`worst_1m_from_open`, relabelled on the page as "Worst case for money invested
today", and the note now states explicitly that it is deliberately not the low
point of the modelled path and why.

### 3. Two published ratios could not be reconciled from the published figures

`ret_per_dd` and `sharpe_like` were computed from raw values while `cagr`,
`vol` and `maxdd` printed rounded. A reader dividing the printed 7.33 by the
printed 28.9 got 0.254 against a printed 0.253; two of the four portfolios
failed to reconcile.

This is the *same defect* fixed on 2026-09-03 for the peso figures, whose whole
point was that a reader who multiplies out the displayed CAGR should get the
displayed peso number. That fix was applied to `terminal_1m` and missed the two
ratios three lines above it in the same function. Both now build from the
published figures.

The verifier had a check for this and it passed anyway: its tolerance was 0.002
and the error was 0.001. That is the second time a tolerance has been the bug
rather than the check. Tightened to 6e-4 — the last published digit — and a
matching check added for `sharpe_like`, which reconciled only by luck.

### 4. The page contradicted itself on Brent, twice

Brent was quoted three ways at once: `$95` in the growth-momentum driver against
an input of `$96.28`; `+40% y/y` in the US and Europe region notes while the
geopolitics driver on the same page said the year-on-year had *"WIDENED to +47.0%
from +40.3% a week ago"*. The Europe note was a full week behind — it carried the
superseded pair (`+40%` from `+32%`) that the geopolitics note describes as last
week's. A reader comparing the US note to the Asia note saw two different numbers
for one input.

Fixed, and generalised. The three prose guards added on 2026-09-09 were
deliberately targeted at specific strings; targeted guards do not catch the next
instance of the same class. There is now a **general prose-vs-input scan**: every
driver note, region note and fund note is scanned for the named quantities and
each quote must match the input it names.

Worth recording how the guard first failed. Scoped to include scenario
descriptions, it flagged `"Brent to $130+ from $96"` — the Hormuz closure
counterfactual, which is correct prose. The fix was to scope the guard to notes
describing the *current* market, not to widen the tolerance until $130 passed;
a guard loose enough to accept $130 would never catch a $95. Scenario rows keep
their own anchor check.

### 5. `FX_DRIFT` did not match the derivation printed beside it

`FX_DRIFT = 2.0` carried the comment *"PPP-implied PHP depreciation vs USD
(PH ~3.9% infl vs US ~2.4%)"*. That differential is 1.5, not 2.0. The constant
adds directly to the gross return of three of the four sleeves, and neither the
number nor its stated justification was checked.

The constant is left at 2.0 — it is defensible for a ten-year mandate, sitting
between long-run relative PPP (1.5pp) and the current print differential (6.1
less 3.4 = 2.7pp), and moving a lever this large on judgement alone during a pass
with no research would have been worse than leaving it. What is fixed is the
dishonesty: the comment now states the actual reasoning, the two anchors are
named constants, and a check asserts `1.5 <= FX_DRIFT <= 2.7` from the model's
own inflation inputs. If PH inflation converges past 2.0pp above the US, the
check fails and says so.

### 6. The independent verifier audited a stale payload

The verifier reads only `model/data.json`, deliberately, so the engine cannot
mark its own homework. Nothing forced that file to be current. After the engine
changed above, the verifier ran clean — 184 checks, zero failures — against the
*previous* payload, because `--json` prints to stdout and the redirect into
`model/data.json` had been skipped.

A verifier that can silently audit superseded numbers is worse than no verifier,
because it produces false confidence. It now asserts, before anything else, that
`model/data.json` is byte-identical to the payload embedded in `dashboard.html`.
It also no longer depends on the working directory, having died twice on that.

### Also

- `macro_tilt["regional"]` was set on all four funds and read nowhere. It
  shadowed the live `region` field and had already silently diverged from it on
  the money-market sleeve (`None` against `"PHILIPPINES"`). Removed. The
  2026-09-09 dead-code sweep looked for unused constants, functions and
  parameters, and did not look for unused dict keys.
- The runbook had drifted from the model it describes: the regional tilt formula
  was still the pre-rescale `(score − 5.5) × 0.30`, the horizon table still said
  `5Y`, and it still described the VIX complex as "spot plus the two nearest
  futures" when the bootstrap has used four contracts since 2026-09-08. Two
  near-identical "how to run it" sections merged into one.
- The egress note assumed `WebSearch` as the fallback when `WebFetch` is blocked.
  Both were unavailable today. The runbook now says what to do when there is no
  research channel at all: refresh nothing, move no dates, and say so.
- The payload field `sp_vol_5y` had held the **ten-year** implied vol since the
  mandate lengthened on 8 September. The value was right and every consumer used
  it correctly, but a field whose name contradicts its contents is how a correct
  number eventually gets used wrongly. Renamed `sp_vol_lt`, after the constant it
  publishes rather than after a horizon.
- Added a **pending-catalyst block** to the page, listing scheduled events dated
  after `AS_OF` that no number on the page accounts for — today the ECB decision
  (10 Sep), US August CPI (11 Sep) and the FOMC (16 Sep), all three of which hit
  inputs currently doing real work. Two checks assert the list is in date order
  and that every entry is genuinely still pending, so the page cannot describe a
  passed event in the future tense.

### On `AS_OF`

It stays at **2026-09-09** even though this pass ran on the 10th. No input was
refreshed, so moving it would assert a currency the data does not have. The
as-of date describes when the numbers were verified, not when someone last
looked at the file.

**Checks: engine 65 → 76, independent verifier 184 → 197, requirements checklist
21/21.** All eight new checks were verified to bite by injecting the defect they
target and confirming the failure.

## 2026-09-09 (audit) — The stress table was on a different horizon from the rest of the page

Validation-only pass: no new research, no input changes. Three defects found by
looking where nothing was looking. One is serious.

### 1. Scenario drawdowns were never horizon-scaled

When the mandate moved to ten years on 7 September, `DD_HORIZON_SCALAR` was
applied in `build_fund()` and in `port_dd()` — but **not in `run_scenarios()`**.
For two days the stress table published drawdowns on the *five-year* calibration
while every other drawdown on the page was on the ten-year one, understating the
tail by a factor of 1.414.

The tell was sitting in plain sight: the **"Grind-on base case"** row is defined
as zero shock and a 1.0 volatility multiplier — *"the modelled path"* — so it
must reproduce the headline portfolio exactly. CAGR matched (7.58%), volatility
matched (13.54%), and drawdown read **−18.1% against a headline −25.6%**. The
same portfolio, described two ways, on one page.

| Scenario (optimised) | Published | Corrected |
|---|---|---|
| Hormuz escalation | −33.5% | **−47.4%** |
| Hawkish repricing | −25.7% | **−36.3%** |
| AI capex digestion | −29.9% | **−42.2%** |
| Disinflation restart | −12.5% | **−17.7%** |
| Grind-on base case | −18.1% | **−25.6%** |

Fixed, and **three checks added**: both zero-shock rows must reproduce their
headline row on all three figures, and every scenario drawdown must reproduce
from the published coefficients including the scalar. All three verified to bite
by reverting the fix. The independent verifier gained a whole scenario block —
it had never re-derived the stress engine at all.

### 2. The "Hawkish repricing" scenario contradicted the driver on the same page

Its description said *"two hikes are priced for Sep-16 and Dec"*. The
monetary-policy driver was corrected on 5 September to say the opposite —
*"still one move, not the two this model previously asserted, since the December
hike has slipped to January 2027"*. The correction was applied in one place and
not the other, and nothing compared them.

Rewritten to say what the row actually is: a **tail**, modelling the market
coming round to the dissenters, explicitly against a base case of roughly one
hike at 58%. Also fixed *"The 3 July dissents"* → *"The three July dissenters"*
(it read as a date; the FOMC was 28–29 July), and the Brent anchor now
interpolates `MACRO["brent"]` instead of carrying a typed \$95.

**Three targeted regression guards added** — no scenario may assert a hike count
the macro block doesn't price; the Brent anchor and the September odds quoted in
prose must match the inputs. Two verified to bite by injecting the old text.

### 3. One constant published three times

The 1–5 neutral appeared as `gauge_neutral`, `driver_scale.neutral` and the
regional `NEUTRAL_5`. Three copies of one number with nothing tying them
together. Now asserted equal in both harnesses.

### What was checked and found sound

Worth recording, because "no finding" is a result:

- **The efficient frontier is correct.** All 30 buckets independently reproduced;
  every point is the max-CAGR portfolio in its bucket and respects the cap.
  My first re-derivation reported **16 mismatches** — all phantom, because I
  bucketed with `round()` on unrounded drawdowns where the engine uses
  `floor()` on rounded ones. The bucketing rule is part of the claim, and I
  nearly filed sixteen false bugs by not reproducing it exactly. The check now
  in the verifier encodes the rule explicitly.
- `best_ratio`, the look-through tables, the source list, fee arithmetic and the
  peso reconciliation all re-derived clean.
- Dead-code sweep: no unused constants, no uncalled functions, no orphaned
  parameters. Three payload keys the page never reads (`acwi_it_mix`, `fx`,
  and the now-tied `gauge_neutral`) are engine- and verifier-side inputs, not
  clutter. `tilt_regional` / `tilt_rates` / `tilt_energy` appeared unused by a
  naive scan but are read through dynamic string keys — checked before reporting.

**Verification:** engine **57 → 65** checks. Independent verifier **171 → 184**,
0 failures. Checklist 21/21. Repo 8 tracked files.

## 2026-09-09 (later) — Driver sentiments moved to 1–5; the page is now one scale throughout

Requested change, and the last one needed: the seven driver scores were the only
1–10 surface left. Gauge and regional rankings had already moved.

Handled exactly as the regions were on 5 September. The drivers stay
**researched on 1–10** — that is the granularity the evidence supports, and every
driver note is written against it ("held below 6", "held at 1.5 rather than cut
further"). Rewriting sourced prose onto five points would destroy information and
risk drift. So the score is rescaled once, at the reported value, and **each note
now carries its research-scale score** the way the region rationales already do.

| Driver | Reported | Researched |
|---|---|---|
| Monetary policy & liquidity | **2.11** | 3.5 |
| Inflation trajectory | **1.89** | 3.0 |
| Growth momentum | **3.00** | 5.5 |
| Corporate earnings | **3.89** | 7.5 |
| Valuation support | **3.89** | 7.5 |
| Volatility & risk appetite | **2.11** | 3.5 |
| Geopolitics & energy | **1.22** | 1.5 |

One property worth stating because it makes the page self-consistent rather than
merely relabelled: `to5` is **affine** and the driver weights sum to 1, so
blending-then-rescaling and rescaling-then-blending give the same number. The
weighted composite of the *reported* scores therefore **is** the headline gauge,
2.65. Both the engine and the independent verifier now assert that rather than
assuming it.

Also changed: bars fill against 5 rather than 10; the neutral hairline moves from
55% to 60% of the track (3.0 of 5, where it was 5.5 of 10) — Growth momentum at
exactly 3.00 lands on it, which is a free visual check; and the colour thresholds
are the old 1–10 breaks (6.5 / 4.5) carried across **by the same map**, so no
driver changes colour as a result of the rescale.

### A hand-typed rescale was wrong, and now there is a guard

Rewriting the report prose, I typed `to5(4.0)` as **2.44**. It is **2.33**. Caught
by re-deriving every figure I had just written rather than trusting the typing —
and the honest lesson is that this is the fourth time a hard-typed derived figure
has gone wrong on this page.

So the checklist gained a guard that parses the rendered prose for every
"reported (researched)" pair and asserts the pair actually satisfies `to5`.
**Verified to bite**: reintroducing 2.44 makes it fail, restoring 2.33 makes it
pass. A check that has never been seen to fail is not evidence of anything.

**Verification:** engine **53 → 57** checks. Independent verifier **171 checks,
0 failures** — it failed first, correctly, because it was still reading `score`
as the research value; it now re-derives both scales and the affine property
independently. Checklist **20 → 21**, all passing. Repo 8 tracked files.

## 2026-09-09 — Two fee errors, and an optimiser with no diversification constraint

The most consequential review so far. Chasing the two target-fund fee estimates
to primary sources changed the recommended allocation, and the change exposed a
missing constraint that had been hidden by luck.

### 1. The Asia fee estimate was wrong by ~0.75pp a year

`ATRASEQ`'s target-fund ongoing charge carried **0.80%** — an unanchored guess
the register had honestly flagged as "not located". J.P. Morgan publishes a
**1.50% management fee** for the JPMorgan Asia Equity Dividend Fund. An ongoing
charge cannot be *below* the management fee, so 0.80% was not merely uncertain,
it was **impossible**.

Corrected to **1.55%** (published 1.50% plus ~0.05% operating costs). Still an
estimate — the OCF for the exact share class ATRAM's feeder buys is not
published — but now anchored on a published figure and erring high rather than
low. All-in stack **1.98% → 2.73%**, the highest on the sheet.

Consequence: Asia Equity's forecast net CAGR falls **8.54% → 7.79%** and the
sleeve drops **from first to third**. Its macro case is unchanged and still the
strongest — this is a cost finding, not a change of view — but it was being
overweighted partly on a return that a fee error had inflated.

### 2. The Global Tech estimate is no longer an estimate

Fidelity **publishes** the Global Technology Fund's OCF: **1.04%** for the
W-Acc-GBP class (AMC 0.80% + operating costs) — the same class this model
already cites for the fund's realised five-year return. Promoted from a 0.95%
estimate to a verified figure. The JEPQ UCITS TER of 0.35% was re-confirmed
across three independent sources and stands.

One fee estimate now remains on the page, down from two.

### 3. The optimiser had no diversification constraint — and nobody could tell

With Asia's return corrected, the optimiser immediately proposed **15 / 75 / 5 / 5**
— 75% in a single fund. A "four-fund portfolio" that is one fund plus three stubs,
and flatly against the argument the report itself makes ("it is the same bet,
twice"). **The page argued the principle; the code never encoded it.**

It had never bound before, because the drawdown budget happened to do the job by
accident. That is the worst kind of missing constraint: invisible until the day
it matters.

Added an explicit **50% single-sleeve cap**, stated on the page as part of the
objective rather than applied silently, with three checks asserting it (both
portfolios respect it, the enumerated set respects it, and the stub
counterfactual obeys the same cap so its "cost" is measured against something
the objective would actually allow). It is not reverse-engineered to reproduce
the old answer — the previous optimum was 45%, comfortably inside it.

Enumerated set **969 → 633** portfolios; feasible **252**.

### 4. A check that encoded a contingent fact as a law

`the Global Tech stub cost is derived, and the stub is genuinely dearer` asserted
`cost > 0`. That stopped being true today: the counterfactual is drawn from a
*different* feasible set, so its best point can be better, equal or worse than
the chosen one. **The stub is now free** — it cost 0.15pp a week ago, and the fee
corrections closed the gap.

Same failure mode as the "vol term structure is monotone rising" invariant on
4 September: a fact that was true when written, written in as a law. The check now
asserts the arithmetic identity and reports the sign as a finding. The page's
"That option is not free" claim — true yesterday, false today — is replaced by
text that states whichever way the sign falls, and says plainly that it changed.

### 5. Result

| | Before | After |
|---|---|---|
| Baseline | 7.54% / −28.8% | **7.33% / −28.9%** |
| Optimised | **15/45/35/5**, 7.82% / −25.8% | **15/50/30/5**, 7.58% / −25.6% |
| Return per drawdown | 0.262 → 0.304 | **0.253 → 0.296** |

Returns fall because the fees are real and were understated. The optimised
portfolio still beats the baseline on both axes, and by a slightly wider relative
margin (17% vs 15%).

### 6. Also

- Peso **62.625**, the 23rd record-low close of 2026 — and a dating check:
  a wire story dated the 9th reports the **8th's** close. Trade date is now
  recorded against publication date, with the prior session (62.586, not a
  record) noted so the sequence is auditable.
- The rationale's hard-typed allocation figures (45%, 35%, 5%) and the "Why
  15 / 45 / 35 / 5" heading now render from the payload — they would have gone
  stale the moment the weights moved, which is exactly what happened today.

**Verification:** engine **50 → 53** checks. Independent verifier **167 checks,
0 failures** — it disagreed with the engine on the feasible-set size until it was
taught the cap *from the payload*, which is the behaviour that makes it worth
having. Checklist 20/20. Repo 8 tracked files; harness 44KB.

## 2026-09-08 — Review: the horizon blend was never reweighted, and the published cap was looser than the enforced one

Research and audit pass. Two model defects found, two relevance gaps closed, one
input refreshed. No claim was found to be factually wrong this week — the two I
had flagged as single-sourced both corroborated.

### 1. The horizon blend was carried onto a doubled mandate unchanged

`HZ_W` was `3M 15 / 6M 25 / 12M 30 / long 30`, unchanged when the mandate moved
from five years to ten on 7 September. Two things were wrong with it:

- **The comment above it claimed the blend "keeps the long anchor dominant."
  It did not.** 70% of the weight sat on horizons under a year against 30% on
  the anchor. The comment described an intent the numbers contradicted, and
  nothing checked it — the same class of defect as the drawdown formula on
  5 September: prose asserting something the code did not do.
- Whatever the right near-term weight is for a five-year mandate, it is not also
  right for a ten-year one. Doubling the holding period without touching the
  weights silently doubles how much a three-month signal counts per year held.

Now **`3M 10 / 6M 15 / 12M 25 / 10Y 50`** — near-term signals keep half the
weight, the anchor genuinely dominates, and **three new checks assert it**
(weights sum to 1; the mandate bucket carries ≥50%; no sub-year bucket outweighs
it) rather than trusting a comment.

Effect: regional blends rise toward their long anchors (Asia 3.61 → 3.70,
US 3.20 → 3.28), and the volatility ramp widens **+4.38 → +4.61** because the
long-horizon vol point now carries half the blend against spot. Optimised CAGR
**7.76% → 7.82%**, return-per-drawdown **0.300 → 0.304**. Weights hold at
15/45/35/5.

### 2. The published drawdown cap was looser than the enforced one

`dd_cap` was published as `round(DD_CAP, 1)` = **26.0** while the optimiser
enforced **25.97**. Consequences:

- An independent re-derivation from the published payload got **370** feasible
  portfolios where the engine got 368. The verifier caught this; it is the
  reason it exists.
- Worse, **the engine's own budget check read the published cap**, so it could
  not bite: it would have passed a chosen portfolio breaching the real budget by
  up to 0.03pp.

Compounding it, `horizon_scalar` was published to 4dp, leaving a 2.5e-04 error
in every drawdown — enough on its own to flip portfolios sitting on the boundary.

Both now published at the precision they are enforced at, the budget check reads
the enforced cap, and **two new checks assert that the published cap and scalar
*are* the enforced ones**. A published constraint that differs from the applied
constraint is worse than no published constraint.

### 3. Relevance: the macro read was one-sided on the driver that matters most

Monetary policy carries the largest driver weight (20%) and the note presented
the hawkish case as settled. It is not. Goldman's Jan Hatzius argues market
pricing for the funds rate is **still too hawkish**, calls a September hike
"very unlikely" on softer retail sales and cooling inflation, and expects
3.50–3.75% held through 2026 with cuts pushed to 2027. Sources also differ on
the September odds — 58% post-payrolls against ~30% in the Goldman piece.

Score **held at 3.5**, deliberately: the tightening that has already *happened*
is not in dispute (ECB hikes 10 Sep, BSP three moves, 2-year at a 20-month high).
But the note now carries the dissent and flags this as the driver most likely to
move on the 11 Sep CPI and 16 Sep FOMC.

### 4. Relevance: a new demand-side channel, cutting both ways

China has cut crude imports and refinery runs enough to moderate the price
surge — Brent is above $96 after +9.3% on the week, a smaller move than a ~93%
Hormuz shutdown alone implies, and that gap *is* the Chinese demand cut. Added
to both the energy driver and the Asia rationale, with its two-sidedness stated:
it caps the input-cost tax on every net importer in this portfolio, while being
the clearest read yet on the Chinese demand weakness that would hurt Asian
earnings. Iran's new threatened restricted zone inside the Gulf is recorded too.

### 5. Corroborated, refreshed, and swept

- **Peso confirmed and moved**: 62.59 on 4 Sep verified at two outlets (Manila
  Bulletin, Tribune — "fifth record low in six sessions"). It has since printed
  **62.625 on 8 Sep, the 23rd record-low close of 2026**. The rationale now also
  states *why* — dollar strength and the oil import bill, not a domestic
  solvency signal — because that is what justifies still holding the sleeve.
- **VIX complacency corroborated independently**: the contango regime was on its
  **92nd day** as of 18 August (VIX 15.84 vs VIX3M 19.27). This is the thesis's
  central claim and it now has support beyond the single strip quote.
- Brent +9.3% on the week and the 30-year at 5.233% added.
- **Four stale mandate references** left inside the regional rationales after
  the horizon change ("the 5-year anchor holds at 6.5", "the 12M and 5Y anchors")
  — found by sweeping the payload's prose fields for horizon strings, not just
  the page's. Genuine five-year *facts* (the Fidelity fund's realised 5y return,
  the NDX 5y average P/E) were left alone.
- The horizon blend weights were typed into the page prose in two places; both
  now render from the payload.

**Verification:** engine **45 → 50** checks. Independent verifier **163 checks,
0 failures**. Checklist 20/20. Repo at 8 tracked files; harness 44KB.

## 2026-09-08 — Mandate horizon moved 5 years → 10 years

Requested change. It is not a relabel: the horizon is load-bearing in three
places, and pretending otherwise would have published numbers that no longer
mean what they say.

### The horizon is now one constant

`HORIZON_Y = 10.0` in the engine, `HY` / `HYL` in the page — both derived from
the payload. Previously "5" was spelled out in a dozen places across the engine,
the page prose, the page's JavaScript, the verifier and the checklist, which is
why this change touched so much. It should not have to be hunted down again:
the long volatility point, the horizon blend's long bucket, every regional score
key, the peso compounding, the drawdown scaling and every visible label now all
derive from that one number. **Six new engine checks assert exactly that** — that
the vol curve's last point, the blend's long bucket and every region's long score
really are the mandate horizon, and that peso terminal value compounds over it.

### What actually changed in the maths

**1. Expected drawdown is not horizon-invariant.** The `k·σ − 0.50µ` calibration
reproduces S&P −20% and NDX −33%, and those are **rolling five-year medians**.
A ten-year window gives the path twice as long to find its worst peak-to-trough,
so the anchors cannot simply be relabelled. Expected maximum drawdown of a
diffusion scales with σ√T, so the whole calibrated bracket is scaled by

```
√(T / T_calib) = √(10 / 5) = 1.4142
```

which turns the anchors into ~−28% (S&P) and ~−47% (NDX) — plausible for
ten-year windows, and **derived** from the five-year calibration rather than
re-fitted by eye to ten-year medians this model has not verified at a primary
source. The drift term scales with the same factor because it is an annualised
rate offsetting the same window; scaling only the volatility term would quietly
assume drift stops helping as the horizon lengthens. The scalar is published on
the page and in the payload, so the printed formula still reproduces every
printed drawdown — the five drawdown-reproduction checks failed the moment the
scalar was introduced without it, which is the check doing its job.

The money-market floor is deliberately **not** scaled: a 100bp shock on a
half-year duration book is the same size at five years or ten.

**2. The optimiser's budget had to scale too.** The objective was "at least
2.0pp below the baseline's drawdown". With drawdowns ~41% deeper, a flat 2.0pp
would have quietly *loosened* the constraint. It scales with the drawdowns it
constrains: **2.83pp**, so the objective means what it meant before.

**3. One return assumption was genuinely a five-year average.** The peso money
market's gross was a "5y average PH short-rate path" at **5.25%**. The elevated
front end is a 1–3 year feature, so over a decade far more of the path sits at
the ~4.50% neutral rate. Cut to **4.85%**. Every other return input is a
long-horizon capital-market assumption (JPM LTCMA is a 10–15 year framework) and
is, if anything, better suited to the longer mandate than the shorter one.

**Left alone deliberately** — genuine five-year facts, not mandate references:
the Fidelity target fund's realised 15.20% five-year return, the NDX five-year
average forward P/E of 24.7×, and the rolling-five-year calibration medians
themselves.

### Result

| | 5-year mandate | 10-year mandate |
|---|---|---|
| Baseline | 7.57% / −20.3% | **7.49% / −28.8%** |
| Optimised | 7.82% / −18.2% | **7.76% / −25.8%** |
| Return per drawdown | 0.374 → 0.431 | **0.260 → 0.300** |
| ₱1,000,000 becomes | ₱2.11m at 10y | **₱2,111,426** |

Weights hold at **15/45/35/5**. CAGRs dip slightly on the money-market cut;
drawdowns deepen by the √2 scalar. Return-per-drawdown falls in level — a longer
window simply contains more drawdown — but the optimised portfolio's *relative*
advantage over the baseline widens, 15% → 15.4%.

**Verification:** engine **39 → 45** checks. Independent verifier **162 checks,
0 failures** — its own horizon now reads from the payload rather than assuming
five years, which is what surfaced the five stale assumptions inside it
(terminal compounding, the DD recomputation, the feasible-set count, the
optimality proof and the budget). Checklist 20/20, with its horizon assertions
and stale-figure guard both keyed to the payload.

## 2026-09-07 — Deep scrub: the volatility read was wrong, and correcting it moved the model

Full research pass against live sources. Four factual errors found in inputs this
model had presented as verified, one of them load-bearing. Correcting them
materially improved the optimised portfolio's forecast, which is the point of
checking.

### 1. The central volatility claim was wrong — and wrong in the flattering direction

Last week's page led with "the calm was priced, and it has started to break":
spot VIX 16.44 on 2 Sep, +10.2% on the day, off a 2026 low of 14.13 set 28 Aug.
Almost none of that survived contact with the sources.

| Claim | Published | Verified |
|---|---|---|
| Spot VIX | 16.44 (2 Sep) | **14.32** (4 Sep close) |
| 2026 low | 14.13 on 28 Aug | **14.18 on 17 Aug** |
| Sep future | 17.92 | **16.57** |
| Dec future | 20.38 | **19.26** |

The VIX did spike to **16.34** on 2 Sep on the Hormuz strikes — then gave the
entire move back: 15.20 on 3 Sep, 14.32 at Friday's close, within 0.14 of the
2026 low. The thesis was not merely stale, it was **inverted**: the complacency
did not break, it re-asserted itself while a shooting war ran in the Strait of
Hormuz.

One aggregator reported a "5 September close of 14.53". **5 September 2026 was a
Saturday.** There is no such close, and the figure was discarded — a weekday
check is now part of accepting any market print.

### 2. The bootstrap was interpolating across a gap it no longer had to

The curve was built from two observable futures (Sep, Dec) with a five-month
linear guess between them. Four contracts are quoted — Sep 16.57, Oct 18.41,
Nov 19.08, Dec 19.26 — so the bootstrap now interpolates through all of them.
The knots are data, not constants, so adding the next contract is an input
change rather than a code change.

### 3. What that does to the portfolio

This is the whole reason the volatility channel was wired into the optimiser on
5 September. Spot fell toward its low while the curve held, so:

```
ramp = 18.68% blended implied − 14.32 spot = +4.36 vol points   (was +2.87)
```

Every sleeve's tilt moved with it, with nobody re-typing a number. The
covered-call sleeve's volatility tilt goes **+0.60 → +0.92pp**, Global
Technology's **−0.35 → −0.53pp**. Consequences:

- **The two US-tech sleeves have swapped places.** Nasdaq Equity Income now
  forecasts **8.21%** net against Global Technology's **7.92%** — it wins on
  return *and* on risk (16.0% vol vs 24.7%). The report's "for a forecast net
  CAGR only 0.22pp lower" is now false in the other direction; the page states
  the dominance instead, rendered from the funds.
- **Optimised forecast rises 7.66% → 7.82%**, drawdown improves −18.4% → −18.2%,
  return-per-drawdown **0.415 → 0.431** (a 15% gain over baseline, was 13%).
  Weights hold at **15/45/35/5** — the budget still binds there.
- **The Global Tech stub costs more now: 0.08pp → 0.15pp.** Stated, not buried.

### 4. Three more corrections

- **Hormuz throughput was measured against the wrong baseline.** The page cited
  ~5 transits "against a 10-day average of 14" — but that average was itself
  already collapsed. Against the **~85/day pre-crisis baseline**, the 6 transits
  PortWatch logged on 30 Aug are a **~93% shutdown**, with 436 vessels holding.
  The conflict is also now direct rather than proxy.
- **Brent +40.3% → +46.99% y/y**, $94.86 → **$96.28**. The shock is still widening.
- **Peso 62.565 → 62.59**, a *fifth* consecutive record low, not a fourth.
  10-year 4.76% → **4.784%** (4.818% intraweek, highest since Nov 2023);
  2-year **4.377%**, highest since Jan 2025.

### 5. Scores that moved, and why

- **Volatility & risk appetite 4.0 → 3.5.** Cut *because* the previous read was
  wrong: absorbing a live Hormuz conflict without repricing vol is more
  complacency, not less.
- **Asia 3M 5.5 → 6.0.** Last week's cut assumed the 2 Sep selloff was a
  persistent energy de-rating. It reversed in three sessions on AI and memory
  demand — SK Hynix ~+7% on the week, Nikkei +1.26% to 65,021, KOSPI back in
  bull-market territory. The selloff was macro, the earnings never moved.
- **ECB confirmed and strengthened:** all 65 economists in the 31 Aug–3 Sep
  Reuters poll see +25bp to 2.50% on 10 Sep, 91% see it held to year end —
  the shortest hiking campaign since 2011.

Gauge **2.68 → 2.65**.

### 6. A check fired, and the tolerance was the bug

`optimized drawdown reproduces from its published k` failed at a real gap of
**0.0614** against a hand-picked `< 0.06`. The check was right and the tolerance
was wrong: it ignored the rounding each published input contributes through the
formula. Both the engine and the independent verifier now **derive** the bound —
display rounding (0.05) plus each input's propagated contribution — rather than
carrying a round number that would drift into meaninglessness. A magic constant
is how a check gets quietly loosened until it stops biting.

Also fixed: the monetary-policy driver note still ended with a stale "US 10-year
4.76%" after its opening sentence had been updated to 4.784% — caught by widening
the checklist's stale-figure guard to every figure corrected this week, which is
now how that guard is maintained. (The guard excludes the sources list, where
descriptions legitimately quote older articles verbatim.) Also: a duplicated row
in the verifier's claim-register map, and the last hard-typed figures in the prose (the conclusion's six numbers, the Hormuz
scenario, the Asia horizons, the ramp arithmetic, the VIX stat card's 2026 low)
are now rendered from the payload.

**Verification:** engine **39/39**. Independent verifier **160 checks, 0
failures**, with the forward-variance curve re-integrated from the payload's own
futures strip on a 200,000-step grid using its own knots. Claim register updated
and now **20 rows machine-checked**. All 16 checklist items plus 4 build-health
checks: **20/20**.

## 2026-09-05 — Audit: the published drawdown formula did not reproduce the published drawdowns

Full revalidation pass. Four defects found, all four rectified. The first is the
serious one.

### 1. The drawdown card published a formula that was wrong for three of four funds

The Volatility tab stated expected drawdown as `1.65 × σ − 0.50 × µ` and said the
coefficients were calibrated against the S&P and Nasdaq medians. True as far as it
went — but the engine has always applied a **per-fund adjustment** to that
coefficient, and nothing on the page said so:

| Sleeve | k actually used |
|---|---|
| Peso Money Market | 1.65 (floored separately anyway) |
| Nasdaq Equity Income | **1.55** |
| Asia Equity | **1.70** |
| Global Technology | **1.80** |

A reader checking the arithmetic would have found it failed. Global Technology's
−40.8% is −37.1% under the formula as printed. Worse, it reaches the headline: the
portfolio coefficients are 1.675 (baseline) and 1.626 (optimised), so the stated
formula gives **−20.2% → −18.8%** where the page prints **−20.5% → −18.4%**. The
improvement the whole report turns on would have read 1.4pp instead of 2.1pp.

The adjustments themselves are defensible — left tails genuinely are not the same
shape across a covered-call fund, an EM index and concentrated long-duration
growth — so the fix is disclosure, not deletion. Each `k` is now published with the
reason it differs from the anchor, the portfolio coefficients are printed, and
**six new checks assert that every drawdown on the page reproduces from the `k`
printed beside it.** No number changed; the page now supports the numbers it prints.

This is the failure mode worth naming: the engine's own checks all passed, because
they verified the code against itself. Nothing checked the code against the page's
*claim* about the code.

### 2. The cost of the Global Technology stub was understated by 2.7x

The report says keeping a 5% stub rather than cutting to zero costs "roughly
0.03pp of portfolio CAGR". Re-derived against the optimiser's own objective — max
CAGR subject to the drawdown cap — the best portfolio that drops the sleeve
entirely (10/65/25/0) returns **7.74%** against 7.66%. The stub costs **0.08pp**.
The 0.03 was correct for an earlier set of tilts and was never re-derived.

Now computed in the engine and rendered from the payload, with the counterfactual
allocation named so the reader can check the claim rather than take it. The
recommendation is unchanged — it is a deliberate purchase of optionality — but it
is now priced honestly.

### 3. A stale sleeve-comparison figure

"…for a forecast net CAGR only **0.23pp** lower" — the actual gap between Global
Technology (8.10%) and Nasdaq Equity Income (7.88%) is **0.22pp**. Now rendered
from the two funds it describes.

### 4. The peso-cash section still argued from July's inflation print

The report claimed "with July inflation at 6.2%, the real yield is roughly −1pp"
while the Philippines region rationale on the same page had already been updated to
August's 6.1% and said the gap "narrowed … to roughly −0.4pp". The page contradicted
itself. Corrected to the August print and stated as the range it actually is:
**−0.95pp at the 91-day bill to −0.40pp at the 364-day**, with the improvement from
July made explicit. The Global-Tech-adjacent money-market slide note carried the
same stale July figure and is fixed too.

### 5. The claim register itself had drifted — eleven rows

`monitoring/CLAIMS.md` exists to catch exactly this class of problem, and it had
the problem. Eleven rows no longer matched the model they certify:

| Row | Register said | Model says |
|---|---|---|
| BSP target RRP rate | 4.75% | **5.00%** |
| BSP last move | +25bp (June) | **+25bp on 27 Aug, third consecutive** |
| Spot VIX | 14.13 | **16.44** (14.13 is the 30-day low) |
| Horizon vol 3M/6M/12M/5Y | 17.94 / 19.10 / 19.54 / 19.55 | **18.27 / 19.25 / 19.62 / 19.57** |
| Brent crude | $91.28 | **$94.86** |
| Brent y/y | +32.02% | **+40.33%** |
| PHP depreciation drift | 1.5% p.a. | **2.0% p.a.** |
| Regional tilt sensitivity | 0.30pp above 5.5 | **0.675pp above 3.0** |
| Drawdown model | 1.65σ − 0.50µ | **per-sleeve k, 1.55–1.80** |
| Header + assumptions preamble | "Job 2 walks this file each Sunday" | no automation since 3 Sep |

All corrected, and rows added for the volatility ramp, the per-sleeve and portfolio
drawdown coefficients, the reporting scales, and the volatility sensitivities.

The structural fix matters more than the corrections: **the register is now
machine-checked.** The independent verifier parses `CLAIMS.md` and asserts eighteen
of its rows against `model/data.json` on every run. A register that certifies stale
figures is worse than no register — it converts drift into false assurance.

### Also

- The driver-bar caption said the bars "run 1–10"; they fill in proportion to the
  score from zero. Caption now describes the encoding accurately.
- Removed a check written this session that could not fail (`… or True`) and
  replaced it with one that re-derives the portfolio coefficient as the ex-cash
  weighted average.

**Verification:** engine **29 → 39** checks. The independent verifier — which reads
only `data.json` and never imports the engine — gained the drawdown-reproduction,
derived-figure and claim-register blocks and now runs **159 checks, 0 failures**. Volatility
integration re-done on a 20,000-step grid, portfolio algebra recomputed with an
explicit double loop, correlation matrix re-tested for positive-definiteness by
Cholesky, and the 969-portfolio enumeration re-counted from scratch — all agree.
All 16 original checklist items re-verified against the rendered page at 412px,
plus 4 build-health checks: **20/20**.

**House cleanup:** repo stays at 8 tracked files with nothing stray. The review
harness in the scratchpad went from 5.1MB of accumulated one-offs to 40KB — six
near-identical screenshot scripts collapsed into one parameterised `shot.js`, and
the stale payload snapshots, duplicated page copies and old PNGs deleted. What
remains is the three things worth re-running (`audit.py`, `validate.js`,
`checklist.js`) plus a README saying how. `model/__pycache__` removed.

## 2026-09-05 — Regional rankings moved to the same 1–5 scale

Follow-up to the gauge change below: the four regional rankings now report on
**1–5** as well, so every sentiment number on the page reads against one scale.

This one had a trap the gauge did not. Regional scores are not display-only —
they drive each fund's return tilt through `(score − neutral) × coefficient`.
Rescaling the scores without rescaling the coefficient would have silently moved
every allocation. So the coefficient was restated in 1–5 units:

```
0.675pp per 1–5 point  ==  0.30pp per 1–10 point   (0.30 × 9/4)
neutral 3.0            ==  neutral 5.5
```

Verified rather than asserted: the full payload was diffed before and after.
**Every weight, CAGR, drawdown, volatility, tilt, scenario and frontier point is
byte-identical.** The only fields that changed are the four reported regional
scores (`5.70 → 3.09`, `5.95 → 3.20`, `6.80 → 3.58`, `5.84 → 3.15`).

- Heatmap shading anchors rescaled from the research scale, not re-picked by eye
  (`2.5 → 1.67`, span `6 → 2.67`), so the colour breaks land in the same places.
- Each region's "why" note is sourced prose written against 1–10 ("the 5-year
  anchor holds at 6.5", "Neutral, 5.5"). Rewriting those would have risked drift
  in researched text, so each note now carries a one-line header stating its
  research-scale blend and that the horizon figures inside it are on that scale.
- The Asia paragraph in the report quoted `5.5 / 6.5 / 7.0 / 7.5`; now
  `3.0 / 3.44 / 3.67 / 3.89`, rescaled rather than restated.
- Fund detail "Regional score … / 10" → "… / 5".

**Checks:** engine 25 → **29**. The verifier's regional block now re-derives the
blend on the research scale, confirms every reported score is the exact rescale
of it, and — the check that actually matters — confirms each fund's tilt equals
what the old 1–10 formula would have produced. **0 failures.**

## 2026-09-05 — Headline macro gauge moved to a 1–5 scale

Requested change: report the overall macro-driver sentiment gauge on **1–5**
rather than 1–10.

The seven drivers keep their **1–10** scores — that is the granularity the
underlying evidence supports, and every driver note is written against it
("held below 6", "held at 1.5 rather than cut further"). Rescoring them onto
five points would have destroyed real information and risked drift in the
sourced rationales. Instead the composite is rescaled once, at the headline:

```
gauge_5 = 1 + (gauge_10 − 1) × 4/9      # 1→1,  5.5→3.0,  10→5
```

Endpoints map to endpoints, so the driver-scale neutral of 5.5 lands exactly on
the 1–5 neutral of 3.0 — the dial's neutral is a real midpoint, not an
approximation. Today: **4.78 / 10 → 2.68 / 5**, displayed as **2.7**.

Changed with it:

- Dial geometry rebuilt for a 1–5 sweep: the four state bands become
  `1–2 / 2–3 / 3–4 / 4–5`, ticks every 0.5 with integer majors, labels at
  1 / 3 / 5.
- Verdict thresholds rescaled from the driver scale, not re-invented:
  `3.5 → 2.11`, `5.5 → 3.00`, `7.5 → 3.89`. The reading is unchanged —
  *Neutral, tilted cautious*.
- Header chip, `/10` suffix, section heading and the rationale prose all follow.
  The rationale's "rather than a 3 or an 8" is now "rather than a 1.9 or a 4.1",
  those being the same two anchors rescaled.
- The driver card's composite row shows both numbers (`4.78 / 10 → 2.7`) so the
  two scales can never be silently confused.
- The one place a driver-scale figure still appears in prose (inflation cut
  3.5 → 3.0) is now explicitly labelled as the 1–10 driver scale.

Regional scores stay 1–10 throughout: they feed the fund tilts through
`(score − 5.5) × 0.30`, so rescaling them would have moved allocations. It did
not, and no weight, CAGR or drawdown changed.

**Checks:** engine 22 → **25** (headline in 1–5, composite in 1–10, the rescale
is exact, and the neutral maps to the neutral). The independent verifier's
`gauge = Σ(weight × score)` check was pointing at the headline field and so
failed on the new payload — correctly. It now re-derives both numbers and the
rescale separately: **0 failures**.

## 2026-09-05 — Volatility analysis now actually drives the optimiser

The optimised portfolio was described as being built on macro sentiment,
correlated sentiment and regional rankings. Volatility was analysed in depth on
its own tab — a forward-variance integration across 3M / 6M / 12M / 5Y — but
**it never fed the allocation.** Each fund's volatility tilt was a hard-coded
constant (`vol_path: +0.60`, `-0.35`, and so on) sitting in the fund definitions.
The regional tilt was properly derived as `(score − 5.5) × 0.30`; the volatility
tilt was simply typed in.

That is now fixed. The channel is:

**ramp = horizon-blended implied vol − spot VIX**, using the same
`3M 15% / 6M 25% / 12M 30% / 5Y 30%` weights as the regional blend. Today:
`19.31% − 16.44 = +2.87 vol points` — how much repricing the option market is
still pointing at.

Each sleeve then earns or pays that ramp through a structural sensitivity, in pp
of 5-year CAGR per vol point:

| Sleeve | Sensitivity | Why |
|---|---|---|
| Nasdaq Equity Income | **+0.210** | writes calls on ~78% of a Nasdaq-100 book at ~1.22× market vol; premium scales with implied vol |
| Global Technology | **−0.122** | highest vol beta (1.30) and longest-duration equity; a higher vol regime lifts the discount rate on distant cash flows |
| Asia Equity | **0.000** | effects cancel — higher discount rate against an already-compressed 10.5× multiple and a duration-shortening dividend tilt |
| Peso Money Market | **+0.035** | cash gains marginally as risk-off keeps the front end bid |

These are properties of how each fund is built, not views on the market, and the
sensitivities should change only if a fund's structure changes.

**The output is unchanged.** The derived tilts reproduce the previous hand-set
values exactly (+0.10 / +0.60 / 0.00 / −0.35), so allocations stay at
**20/30/25/25** and **15/45/35/5** and forecasts stay at **7.50% / −20.5%** and
**7.66% / −18.4%**. That was deliberate: the mechanism becomes genuine without an
unexplained jump in the answer. What changes is that **the weights will now move
when the volatility curve moves** — previously they could not.

### Surfaced on the page

- The Portfolios tab now names all four inputs the optimised portfolio is built
  from, rather than the vague "takes the macro read seriously".
- A new card in the Volatility tab shows the ramp arithmetic and the per-sleeve
  sensitivity table, so a reader can see the curve turn into an allocation.
- The correlated-sentiment transmission row is now labelled from live data
  (`Volatility ramp 16.4 → 19.3`) instead of a typed string that would go stale.
- The rationale no longer calls the +0.60pp tilt "an estimate" — it shows the
  ramp, the sensitivity and their product.

### Three new sanity checks (19 -> 22)

- the ramp equals blended implied vol minus spot
- every volatility tilt is derived from the ramp, not hand-set
- the covered-call sleeve is the only one paid by a rising ramp

Validation: engine **22/22**, independent re-derivation **0 failures**, all
sixteen original requirements **16/16 PASS** plus four build-health checks.

## 2026-09-05 — Review: two releases landed, three defects fixed

Full manual review: macro refresh, fact-check, independent maths audit, code
review, cleanup, and validation of all sixteen original requirements. As-of
2026-09-03 -> 2026-09-05.

### New data — two scheduled releases since the last review

**US August payrolls (BLS, 4 Sep): +162,000 against a 53,000 consensus**,
unemployment steady at 4.1%, versus a 31,000 twelve-month average. This retires
the −23k July print the model had been treating as evidence of a cracking labour
market — it was noise, not trend. Growth momentum raised **5.0 -> 5.5**, and the
US near-horizon score **5.0 -> 5.5**.

**PH August CPI (PSA, 4 Sep): 6.1%**, easing from 6.2% — a fourth consecutive
monthly slowdown and a five-month low, inside BSP's own 5.5–6.5% range. Against
364-day T-bills at 5.72% the real-yield gap narrows from about −1pp to −0.4pp, so
the money market sleeve is losing purchasing power far more slowly. Philippines
3M and 6M raised **5.5 -> 6.0**; the 12M and 5Y anchors held at 5.5 because the
year-to-date average is still 5.2%.

Fed odds refreshed: **58%** for the 15–16 Sep FOMC, up from 49.4% the day before
on the payrolls beat — and *down* from the 66% recorded on 3 Sep, a reminder that
a point-in-time probability is not a standing fact.

### Defects found and fixed

1. **Duplicate source URL.** Adding an August PSA row created a second entry on
   the same `psa.gov.ph/price-indices/cpi-ir` URL as the July row. Merged into one
   row covering the series. Caught by the audit's duplicate check.

2. **Two stale corner-solution figures.** The "why not simply maximise return?"
   passage quoted the min-drawdown portfolio at 5.42% / −2.0%; the Philippines
   rescore moved it to 5.47% / −1.9%. **Fixed structurally rather than by hand:**
   both corner solutions now render from the payload at load time, so they cannot
   drift again. This is the first real bite taken out of the standing
   "53 hard-coded prose figures" risk.

3. **The gauge dial and the prose disagreed.** The dial and header showed
   **4.8** (one decimal) while the rationale said **4.78**. For a composite of
   seven subjective half-point judgements, two decimals is false precision anyway.
   Prose now reads 4.8, matching the dial. The validator was tightened to compare
   on displayed precision, so this class of mismatch is caught in future.

### Effect on the portfolio: none

Gauge **4.78** (unchanged on net — the growth upgrade offset the earlier
inflation cut). Both allocations hold at **20/30/25/25** and **15/45/35/5**.
Forecasts nudge to **7.50% / −20.5%** and **7.66% / −18.4%**; return per unit of
drawdown **0.366 -> 0.415**, a 13% gain.

### Validation

All **sixteen original requirements** re-validated against the rendered page:
**16/16 PASS**, plus three build-health checks. Engine **19/19**. Independent
re-derivation (reads only `data.json`, never imports the engine): **0 failures**.
Sources 31 -> 33, all https, no duplicates. Palette still passes colour-vision
validation. `__pycache__` removed; tree clean; 8 tracked files.

### Still pending

US August CPI publishes **11 September** and the FOMC decides **16 September**;
the ECB decides **10 September**. All three will move the inflation and policy
reads. Worth a re-run after each.

## 2026-09-03 — Manual review: two factual errors corrected

Full review run by hand: macro refresh, source fact-check, independent maths
audit, code review and cleanup. As-of moved 2026-09-02 -> 2026-09-03.

### Error 1 — the page overstated how much Fed tightening was priced

Both the US regional rationale and the monetary-policy driver note claimed **"the
market now prices TWO hikes (Sep-16 and Dec), not a hold"**, and the report
repeated it as "two more Fed hikes rather than a hold". That was wrong.

CME FedWatch puts the 16 September hike at roughly **66%** — one move. A December
hike *was* fully priced about a week ago but has since **slipped to January 2027**.
Two hikes is a house view (Barclays), not market pricing. The claim made the
hawkish read look more certain than the market actually is, in a portfolio whose
biggest single call is cutting long-duration tech because of that hawkishness.
Corrected in the engine and in the report prose.

### Error 2 — "core CPI 2.5% is the one clean anchor" no longer held

The model leaned on contained US core CPI as the offsetting good news in an
otherwise hostile inflation picture. But **PCE — the measure the Fed actually
targets — is running 3.7% over twelve months and 4.1% annualised over six**,
which is precisely what Chair Warsh cited at Jackson Hole to justify a hawkish
turn. Leaning on core CPI while ignoring PCE was cherry-picking the friendlier
gauge. The inflation driver is cut **3.5 -> 3.0** and the rationale now leads
with PCE.

### New verified data

| Input | Value | Source |
|---|---|---|
| Euro area HICP, Aug flash | **3.3%**, up from 2.9% | Eurostat, 1 Sep |
| Euro area energy inflation | **+14.3%** y/y, from 10.3% | Eurostat |
| ECB 10 Sep expectation | +25bp to 2.50%, then done | Reuters poll |
| US PCE | 3.7% / 4.1% ann. | via CNBC Jackson Hole |
| US 10-year | 4.76% | market data |
| PH core inflation, Jul | 4.2%, from 4.4% | PSA |
| Hormuz transits | ~5 vessels vs 14 10-day avg | Bloomberg |

Sources 26 -> 31, all https, no duplicates.

### Effect on the portfolio: none

Gauge **4.78 -> 4.70**. Both allocations unchanged at **20/30/25/25** and
**15/45/35/5**; forecasts unchanged at 7.48% / -20.5% and 7.64% / -18.5%.

Worth being explicit about why: the seven drivers feed the **gauge only**. Fund
tilts come from the regional scores and the volatility, rate and energy channels,
none of which moved materially in one day. A driver rescore is a change to the
summary judgement, not to the allocation mechanism. That separation is by design
— but it does mean the gauge can drift without the weights responding, which a
reader should understand.

### Audit — clean

Independent re-derivation (reads only `model/data.json`, never imports the
engine): **0 failures, 0 warnings.** Volatility integration re-derived at 200,000
steps; drawdown calibration still -20.2% S&P / -33.1% NDX; correlation matrix
positive semi-definite; 969 portfolios enumerated independently with matching
count and confirmed optimum; gauge, blends and every regional tilt re-derived;
fee arithmetic exact. Engine **19/19**.

**31 prose figures cross-checked against the payload — zero stale**, including
confirmation that no "two hikes" claim survives anywhere.

Page renders clean at 412px: no JS errors, no SVG label outside its viewBox, no
horizontal scroll, light theme holds, 31 sources linked. Palette still passes
colour-vision validation under `--pairs all`.

### House cleanup

`model/__pycache__` removed; working tree clean; 8 tracked files.

## 2026-09-03 — Automation deleted; review is now manual

At the owner's request, both Sunday routines were deleted:

- `trig_01UxqDnGKQh8QML6z2fziamx` — Sun 6am, macro relevance + source fact-check
- `trig_01WrfrLEAfdpzEpJjM8enrgN` — Sun 4pm, math, code and sanity audit

Verified afterwards: **zero ATRAM routines remain active.** Eight spent one-shot
check-ins survive with `enabled=false` and `ended_reason=run_once_fired`; they
cannot fire and the default routines view hides fired one-shots, so they are
invisible clutter rather than live automation.

Three routines belonging to a **different project** (`ClaudeBinance`, Sundays at
06:00 and 16:00 UTC) were deliberately **not** touched — they are outside this
repo's scope and deleting them on an ambiguous instruction would have been
destructive.

### The page was claiming automation it no longer had

Deleting the routines made the dashboard's own Report tab false: it still said
"Two jobs, every Sunday" and described runs that would never happen. This is the
same class of error as the stale "three jobs" section found earlier today — the
page describing a maintenance regime that had changed underneath it.

Rewritten as **"Reviewed by hand"**: a four-step runbook in the order the review
should actually be done — refresh inputs, re-score and re-optimise, re-verify
claims, audit before publishing — with an explicit statement that there is no
automated refresh and that figures older than a week should be read as forecasts
on stale inputs. The renderer's "↻ … · weekly" suffix was removed with it.

One more stale promise, at source: the Asia Equity look-through gap note read
"Sunday job 2 retries weekly". Now "retry at each manual review".

A grep for `Sunday`, `auto run`, `weekly` and `↻` across the page and engine
returns nothing. `monitoring/README.md` is now a manual runbook rather than an
automation spec, and the root README matches.

Verified after the change: engine 19/19, page renders clean at 412px with no JS
errors, no SVG overflow and no horizontal scroll, 26 sources intact.

## 2026-09-03 — Audit: three real bugs found and fixed

Full adversarial audit run by hand rather than by firing the routine. Every
figure was re-derived from first principles by a script that reads only
`model/data.json` — it never imports the engine's own functions, so the engine
cannot mark its own homework. 120+ independent assertions.

### Bug 1 — peso figures did not reconcile with the page's own CAGR

`summarise()` compounded the RAW return while the page displayed the ROUNDED
one, so a reader multiplying out the printed CAGR could not reproduce the printed
peso value. The optimised portfolio showed 7.64% and P1,445,237, but
1,000,000 x 1.0764^5 = P1,445,002 — a **P235 gap with no visible explanation**,
and P462 on the trough row. On a page whose footer promises "all figures
computed from the published model engine", a figure the reader cannot check is
a defect. Terminal and trough are now compounded from the displayed values, so
the arithmetic ties out exactly.

### Bug 2 — the optimiser admitted portfolios over its own drawdown budget

Feasibility tested `round(d, 1) <= DD_CAP`, so a portfolio with a true drawdown
of −18.5099% displayed as −18.5% and was admitted against an 18.5% cap. Four
portfolios were inside the feasible set that should not have been, exceeding the
budget by up to 0.017pp. **The winner was unaffected** — 15/45/35/5 is still the
max-CAGR point under either test, verified independently — but a constraint that
says "<=" must actually mean it. Now tested on the true value.

### Bug 3 — dead code

`IDX`, a fund-id-to-index map, was built on every run and never read. Removed.

### Regression checks added (16 -> 19)

- peso figures reconcile with the displayed CAGR and drawdown
- no chosen portfolio exceeds the drawdown budget
- the optimum really is the max-CAGR point inside the budget

### What was checked and found correct

- **Volatility integration.** All four horizons re-derived with a 200,000-step
  Riemann sum against the engine's 4,000 — agreement to <0.02pp. Realised-equivalent,
  1-sigma and 2-sigma moves all consistent.
- **Drawdown calibration.** Still reproduces −20.2% for the S&P 500 and −33.1%
  for the Nasdaq-100 on their historical sigma/mu.
- **Correlation matrix.** Symmetric, unit diagonal, all |rho| <= 1, and positive
  semi-definite by Cholesky.
- **Portfolio variance.** Quadratic form re-derived for both portfolios; matches.
- **Optimiser.** 969 portfolios enumerated independently — count matches exactly,
  and the chosen point is confirmed optimal inside the budget.
- **Frontier.** Drawdowns strictly increasing, every point 5%-granular and summing
  to 100, optimised portfolio sits on the edge.
- **Gauge and regions.** Composite, all four horizon blends, the ACWI-IT mix
  weighting and every regional tilt re-derived from scratch; all match.
- **Fees.** gross − fees = net, and the four tilt components sum to the total,
  for all four funds.
- **39 hard-coded prose figures** cross-checked against the payload. **Zero stale.**
- **Plausibility.** Money market drawdown cash-like at −0.5%, no fund CAGR above
  15% or below 0, portfolio CAGR does not exceed its best component, portfolio
  drawdown shallower than its worst.
- **Page.** JS parses, no runtime errors, no SVG label outside its viewBox, no
  horizontal scroll at 412px, light theme holds, 26 https sources.
- **Palette.** Still passes colour-vision validation under `--pairs all`.

### Standing risk, not a bug

53 numeric literals live in the page's authored prose rather than coming from the
engine. All 39 checkable ones are currently correct, but this is structurally how
the "17 automated checks" error got in last time. The prose-vs-payload cross-check
above is now part of the audit and should be re-run every week.

## 2026-09-03 — Consolidated to two jobs; house cleanup

The three-job schedule is now two. The old "source scrub & fact-check" job
(11am, `trig_01QdvbeW9nq3kDzeUa93R2Ww`) is **deleted**; its work is folded into
the 6am job as Phase C.

| # | Job | Sunday PHT | Cron (UTC) | Model |
|---|---|---|---|---|
| 1 | Macro relevance + source fact-check | 06:03 | `3 22 * * 6` | Sonnet 5 |
| 2 | Math, code and sanity audit | 16:11 | `11 8 * * 0` | Opus 5 |

### Why

Two reasons, both evidenced by this week's failures.

**Rate limit.** The account limit is a five-hour rolling window and three
research-heavy sessions do not fit in one. Six runs were attempted on 2026-09-02
and exactly one produced usable output; every failure was the limit, not the
jobs. Two jobs ~10 hours apart give each its own window with room to spare.

**Duplicated research.** The macro refresh and the fact-check were both
re-reading the same central-bank and fund-manager sources. Merging them removes
a whole pass over the same material.

Job 1 now runs in four phases — macro refresh, re-score and re-optimise, source
fact-check, then validate/publish — pushing after each. Job 2 audits job 1's
output and has an explicit new step: confirm job 1 actually pushed rather than
only republishing.

### House cleanup

- Deleted the redundant 11am routine.
- Removed `model/__pycache__/` (untracked build residue).
- Rewrote `monitoring/README.md` and the root `README.md` for the two-job
  system; removed the stale three-job schedule tables.
- Fixed a routine name that had been stored HTML-escaped (`&amp;`).
- Repo is now 8 tracked files: the engine, its generated payload, the page, and
  four docs. Nothing else.

### Left alone deliberately

Three unrelated routines on this account belong to a different project
(`ClaudeBinance`) and were not touched. They fire Sundays at 06:02, 11:06 and
16:05 UTC. Job 2 fires at 08:11 UTC, which sits between two of them — if
rate-limit failures recur on Sundays, that interleaving is the first suspect.

## 2026-09-03 — Jobs 2 and 3 smoke test: both lost their work

Fired together at 23:27 UTC on 2026-09-02, after the rate-limit window reset.

| Job | Model | Outcome | Pushed | Republished |
|---|---|---|---|---|
| 2 source scrub | Sonnet 5 | stalled 23:39, resumed ~06:10, **completed** 06:17 | **no** | no |
| 3 math & code audit | Opus 5 | **failed** 23:40 on the five-hour limit | no | no |

Job 3 died 13 minutes in. Job 2 sat frozen on the limit for ~6.5 hours, resumed
when the window reset, and finished — its usage moved from $5.93/72,343 output
tokens to $7.39/77,459, so it did real work after resuming. It then pushed
nothing. Its container is gone and, unlike job 1, there is no published artifact
to recover it from: that research is simply lost.

**No damage, though.** The repo/page drift check passes (payloads deep-equal),
16/16 engine checks pass, the branch is clean at `3096b53`, and the artifact is
untouched. That is the push-before-republish ordering working as intended — a
run that dies now leaves nothing behind, instead of job 1's failure mode where
the page moved ahead of the repo.

### The finding that matters

**Job 2 ran with the hardened brief and still did not push.** That brief already
said, in capitals, that a republish without a matching commit is a failed run and
that the report must state the pushed SHA. Instruction-only enforcement is not
enough when the commit is the LAST step of a long run: the run may never reach
its last step.

Root cause is structural, not motivational. So all three briefs are rewritten
again around **commit early, commit often**:

- first push must land within 15 minutes, before the work is finished;
- push after every phase, or every few claims, not once at the end;
- explicit statement that there may be no end of run, because the five-hour
  limit stalls or kills a session without warning.

A run that dies half-way should now leave half its work safely on the branch.

### Tally for the day

Six job runs attempted, one produced usable output (job 1's Opus run), and even
that needed hand recovery. Every failure traces to the same five-hour rate-limit
window rather than to the jobs themselves. Three research jobs do not fit in one
window on any model. The Sunday schedule spaces them five hours apart, which is
the configuration that has never actually been tried — every manual test has
crammed them together.

## 2026-09-02 — Job 1 run on Opus: good work, but it never pushed

Job 1 was fired alone at 18:26 UTC on `claude-opus-5` (session
`cse_013jknbydkPpk617yZm6eHi9`). It ran ~15 minutes, completed, and republished
the artifact at 18:37:59Z. **It pushed nothing to the branch.** The live page
moved to a new macro vintage while the repo stayed at `c650455`, so the engine
in git no longer reproduced the published page — a direct violation of the
invariant that every figure on the page comes from `model/engine.py`.

Its research was good and is now recovered into the repo. What it found:

| Input | Was | Now |
|---|---|---|
| BSP policy rate | 4.75% | **5.00%** (3 hikes since April, +75bp) |
| PH CPI | — | **6.2% Jul**, 6.4% Jun — well above target |
| BSP inflation forecast | — | 6.1% (2026), 5.4% (2027) |
| USD/PHP | — | **62.565**, an all-time low |
| Brent | $91.28 | **$94.86** (+40.3% y/y) |
| VIX spot | 14.13 | **16.44** |
| ECB | hiked June | **held at 2.25%** on 23 July |
| Gauge | 5.3 | **4.78** |
| Sources | 21 | **26** |

Every regional score was cut (US 6.23→5.88, Europe 4.38→3.88, Asia 7.22→6.80,
PH 6.05→5.50), geopolitics went 2.5→1.5 on the Iran tanker strikes, and the FX
drift assumption rose 1.5%→2.0% on the peso's new low. **Both allocations held:
baseline 20/30/25/25 and optimised 15/45/35/5.** Forecasts rose to 7.48% /
−20.5% and 7.64% / −18.5%.

### Recovery

`model/engine.py` was reconstructed from the published payload and now
reproduces the live artifact's data block **exactly** (verified by deep
equality). `dashboard.html` was recovered from the live page so job 1's
narrative edits survive. No republish was needed — the live page was already
correct; it was the repo that was behind.

### Real bug found, in our own code

Reconstruction failed the sanity check `vol term structure is monotone rising`
on data that was correct. **The check encoded a false invariant.** Horizon
volatility is not monotone in T: it converges toward the long-run anchor, so
when the last liquid future sits above that anchor (Dec 20.38 vs anchor 19.5)
the 12M window can average above the 5Y window — which is exactly what happened
once spot VIX rose to 16.44 (12M 19.62 vs 5Y 19.57). The original build only
passed because spot was low enough to make the curve incidentally monotone.

Replaced with two correct invariants: horizon vol must **converge toward the
anchor** (`|σ5Y − anchor| ≤ |σ3M − anchor|`), and every horizon must sit in a
sane 10–40% band. Now 16/16 checks pass.

### Process fix

Job 1 republished a page whose engine failed a sanity check, and skipped its
push. Both routine briefs have been rewritten so that **commit and push happen
BEFORE the republish**, and the job must state the pushed commit SHA in its
report. A republish without a matching pushed commit is now defined as a failed
run.

## 2026-09-02 — Smoke test of all three routines: ABORTED on rate limit

All three routines were fired manually at 12:18 UTC to prove the monitoring
system works end to end. **All three failed**, none of them for a reason to do
with the jobs themselves.

| Job | Session | Ran for | Outcome |
|---|---|---|---|
| 1 macro relevance | `cse_01XLyRLZHRT6HW7cubaZumzp` | ~4m25s | failed — session limit |
| 2 source scrub | `cse_01Le4o3RQUuuZHeGSvhrRdtZ` | ~3m56s | failed — session limit |
| 3 math & code audit | `cse_01RW4B5qisvro9583iCvCPeZ` | ~3m31s | failed — session limit |

Every one reported `You've hit your session limit · resets 5:10pm (UTC)` with
`rate_limit_info.status = rejected` on the five-hour window. Firing three
research-heavy sessions concurrently, on top of this session's own work,
exhausted the shared five-hour budget within about four minutes.

**Nothing was committed and nothing was republished.** `origin/claude/android-
portfolio-macro-dashboard-awmpce` stayed at `6e9c697`, no `Smoke test` sections
were written to this file, and the artifact was untouched. The concurrency
mitigations (rebase-before-push, job 1 owning the republish, separate changelog
headings) were therefore never exercised — the run died before any job reached
the write stage.

### What this does and does not prove

- **Proved:** the routines fire, mint sessions, and start work. All three
  reached RUNNING and began their briefs.
- **Not proved:** that any job completes, commits, republishes, or that the
  conflict handling works. That still needs a clean run.

### Actions taken

1. Model for all three routines changed from the inherited `claude-sonnet-5`
   to **`claude-opus-5`** at the user's request. Schedules unchanged.
2. Do **not** fire all three at once again. On the real Sunday schedule they are
   70 minutes apart, which is well clear of the limit. If they must be tested
   manually, fire one, let it finish, then fire the next.

## 2026-09-02 — Checklist audit (run 2)

Full re-validation of every requirement against the live page and the engine.
22 DOM assertions run headlessly at 412px; 15 engine sanity checks. All pass.

### Errors found and rectified

1. **The three Sunday routines had no schedule and would never have fired.**
   They were created with the parameter named `cron` when the API expects
   `cron_expression`; the field was silently dropped and all three were stored
   as poke-only routines with `next_run_at = 0001-01-01T00:00:00Z`. Detected by
   listing the account's triggers and noticing the ATRAM three were missing from
   a `recurring: true` filter. Fixed with `update_trigger`; all three now show
   `next_run_at = 2026-09-06` (Sunday) at 01:12 / 02:23 / 03:37 UTC — 09:12 /
   10:23 / 11:37 PHT.
2. **Inconsistent decimal precision inside a single look-through column.**
   The renderer used `v.toFixed(v < 10 ? 1 : 2)`, so the Global Technology
   sector list showed `65.30%` next to `7.3%`. Replaced with a per-list `dp`
   field carried in the engine, so every figure in one column is formatted alike.
3. **Requirement gap: no stock-level detail on the fund slides.** The brief asked
   for funds, ETFs *and stocks*; the page had funds and ETFs plus index-level
   exposure only. Added a stock-level look-through section (see below).

### Added

- `LOOKTHROUGH` block in the engine, with three new sanity checks covering it.
- Verified top-10 equity holdings for the Nasdaq Equity Income sleeve
  (J.P. Morgan JEPQ factsheet, 30 June 2026): NVIDIA 6.7%, Apple 5.8%, Micron
  5.6%, Alphabet C 5.0%, Microsoft 3.9%, AMD 3.9%, Amazon 3.7%, Lam Research
  2.9%, Tesla 2.4%, Meta 2.4%. Sector tilt IT 50.9% / Comm Svcs 10.2% /
  Cons Disc 9.2%.
- Verified sector composition for Global Technology (Fidelity factsheet,
  LU1033663649): Technology 65.30%, Consumer Discretionary 11.73%, Industrials
  10.74%, Telecoms 7.33%, Real Estate 2.73%, Energy 1.43%, Managed funds 0.94%.
- Money market sleeve shown as its instrument curve rather than shares.

### Recorded as a gap, not filled

- **Asia Equity holdings are unverified.** The JPMorgan Asia Equity Dividend
  Fund's current positions could not be confirmed from any reachable primary
  source; the most recent published holdings found were from 2023 and are too
  stale to show. The page states this explicitly with a "not published" chip
  rather than substituting index constituents. Sunday job 2 retries weekly.
- **Fidelity does not publish a current top-10 at a reachable source**, so that
  sleeve shows sector composition only. Also retried weekly.

## 2026-09-02 — Initial build

- Built `model/engine.py`: volatility term structure by forward-variance
  integration, seven-driver macro gauge, four-region ranking across
  3M/6M/12M/5Y, per-fund return build-up net of all fees, drawdown model,
  full enumeration of the 969 five-percent-granular allocations, scenario grid.
- Baseline portfolio (5-year horizon, no cycle view): **20 / 30 / 25 / 25**
  → 6.98% strategic CAGR, −20.8% expected max drawdown.
- Optimised portfolio (macro-adjusted, drawdown-budgeted): **15 / 45 / 35 / 5**
  → 7.31% CAGR, −18.6% expected max drawdown, return-per-drawdown 0.393.
- Macro gauge: **5.3 / 10**.
- All 12 engine sanity checks pass.
- Chart palette validated for colour-vision safety under `--pairs all`.
- Published to https://claude.ai/code/artifact/307440fd-2952-4b4c-b55c-51725163be31
- Registered the three Sunday routines.

### Known limitations recorded at build time

- `atram.com.ph`, `uitf.com.ph`, `fred.stlouisfed.org`, `bworldonline.com` and
  most primary-source domains are blocked by this environment's egress proxy.
  All figures were therefore verified through `WebSearch` results quoting those
  primary sources, not by direct fetch of the source documents. Job 2 should
  retry direct fetches each week.
- Two target-fund ongoing charges (JPM Asia Equity Dividend, Fidelity Global
  Technology) are estimates at 0.80% and 0.95%. Both are labelled "part est."
  on the page's fee table.
