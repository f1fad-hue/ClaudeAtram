#!/usr/bin/env python3
"""
ATRAM 4-Fund Portfolio Engine
=============================
Deterministic, auditable model. Pure stdlib except one numpy pass: from v139 the A/B search covers every
5%-grid mix of the eleven funds (30,045,015 of them), which a Python loop cannot walk in time. The pass is
vectorised, and any mix it measures within a hair of a rounding or budget boundary is re-measured with the
stdlib arithmetic (_measure), so the picks, counts and frontier are exactly what the loop would give.

Everything below is derived from the VERIFIED INPUTS block, which cites the
authoritative source for each number. Change an input -> every downstream
figure recomputes. No hard-coded outputs.

Run:  python3 engine.py            -> human-readable audit report
      python3 engine.py --json     -> machine-readable payload for the dashboard
"""
import datetime as _dt
import json, math, re, sys
from decimal import Decimal, ROUND_HALF_UP
from itertools import combinations
import numpy as _np

# Two different dates, which this model had been conflating. AS_OF is the market
# data date - the last trading session every price, yield and level comes from.
# REVIEW_DATE is when a human last worked through the page. On a weekend review they
# differ, and reference data retrieved during the review is legitimately NEWER than
# the market snapshot: a look-through read today is not "stale by -2 days".
# NO WEEKDAY IS TYPED HERE. The comment on REVIEW_DATE said "(Saturday)" on a
# Sunday, because a weekday written beside a date is a second copy of the date
# that nobody updates. Both weekdays are derived and checked below instead.
AS_OF = "2026-12-04"        # newest completed session carried (v145): Friday 4 Dec's in Seoul, Tokyo and Manila and the
                            # peso's, and FedWatch after the payrolls; Thursday 3 Dec's in New York, the VIX and the Brent and
                            # WTI settles; the 10-year at 2 Dec (the H.15 and a market close agree), the 2- and 30-year at
                            # 1 Dec (2 Dec in market closes only). v143: Thursday 3 Dec's in Seoul, Tokyo and Manila and the
                            # peso's; the VIX at 2 Dec (now in agreeing sources); New York, the Brent and WTI settles and
                            # FedWatch held at 2 Dec (3 Dec not yet traded at the cut-off); Treasuries held at 1 Dec's par
                            # curve (2 Dec's in one source). v140-v142: Wednesday 2 Dec's in New York, the Brent and WTI
                            # settles, Seoul, Tokyo, Manila and the peso; the VIX at 1 Dec (2 Dec's close in one source at
                            # 18.39, another print 18.37); Treasuries at 1 Dec's par curve (2 Dec's not yet published);
                            # FedWatch at 2 Dec, after ADP. v137: Tuesday 1 Dec's in Seoul, Tokyo and Manila and the
                            # 1 Dec T-bill auction; Monday 30 Nov's in New York, the VIX, Treasuries and the Brent (January's
                            # last day) and WTI settles, and Seoul's and Tokyo's; Manila shut on 30 Nov (Bonifacio Day); the
                            # peso held at 27 Nov (1 Dec's close in one source). v136: Friday 27 Nov's everywhere - New York's half day
                            # after Thanksgiving (26 Nov, shut), the VIX, Treasuries, the Brent and WTI settles (Brent
                            # also settled on 26 Nov; WTI did not), Seoul, Tokyo, Manila and the peso. v135: Wednesday
                            # 25 Nov's in Seoul, Tokyo and Manila and
                            # the peso's; Tuesday 24 Nov's in New York, the VIX and the Brent and WTI settles (New
                            # York's 25 Nov session still open at the cut-off); Treasuries at 20 Nov and FedWatch at
                            # 19 Nov, both held on disputed reads. v132: Tuesday 24 Nov's in Seoul and Tokyo; Monday 23 Nov's
                            # in New York, the VIX, the Brent and WTI settles (WTI's January) and the peso; Manila
                            # at 23 Nov (24 Nov's close not yet reported); Treasuries at 20 Nov (the official 23 Nov
                            # curve not yet published). v124: Monday 23 Nov's in Seoul and Manila and the 23 Nov
                            # T-bill auction; Tokyo shut (Labor Thanksgiving Day). Until v123:
                            # Friday 20 Nov's closes in New York,
                            # Seoul, Tokyo and Manila, the VIX's, the peso's and the Treasury curve's; from v118
                            # the oil settles too (Brent's January, WTI's December on its last trading day). The
                            # VIX futures board, VIX3M and FedWatch's read are 19 Nov's; the 16 Nov T-bill auction
REVIEW_DATE = "2026-12-04"  # when this review was worked through (v145: Friday 4 Dec, 16:10 UTC, after Asia's 4 Dec
                            # sessions, Philippine November inflation and the US payrolls, New York's 4 Dec session open;
                            # v144: 4 Dec, the command and the notes only; v143: Thursday 3 Dec, 10:35 UTC, after Seoul, Tokyo and
                            # Manila closed their 3 Dec sessions and before New York opened; v142: 3 Dec, D retired, no data
                            # moved; v141: Thursday 3 Dec, 00:54 UTC, no session closed since
                            # v140; v140: 3 Dec, 00:07 UTC, before Asia's 3 Dec sessions closed; v138: Tuesday 1 Dec, 16:35 UTC; v137: 1 Dec, 12:00 UTC; v136: Sunday 29 Nov)

# ----------------------------------------------------------------------------
# INVESTMENT HORIZON
# The mandate horizon. Every horizon-dependent quantity below derives from this
# constant rather than hard-coding a number of years, because on 8 Sep the
# horizon moved 5 -> 10 and the previous build had "5" spelled out in a dozen
# places. Changing this one line moves the long volatility point, the horizon
# blend's long bucket, the peso compounding, the drawdown scaling and every
# label that names the horizon.
# ----------------------------------------------------------------------------
HORIZON_Y = 10.0
HZ_LABEL = f"{HORIZON_Y:.0f}Y"          # "10Y"
DD_CALIB_Y = 5.0                        # the window the -20%/-33% medians describe

# ----------------------------------------------------------------------------
# 1. VERIFIED INPUTS  (source-cited; see SOURCES dict at bottom)
# ----------------------------------------------------------------------------

MACRO = {
    # THE FED MOVED. 16 September 2026: +25bp to 3.75-4.00%, the first increase
    # since 2023, and UNANIMOUS - the three July dissenters got the whole committee.
    # The "Hawkish repricing" stress row was written when a second hike returning to
    # the 2026 strip was the tail; the dot plot now has it as the median.
    "fed_funds_lower": 3.75,
    "fed_funds_upper": 4.00,
    "fed_dot_2026": 4.1,          # median end-2026 policy rate, i.e. one more hike
    "fed_dots_one_more": 12,      # of 18, at 4.125%
    "fed_dots_two_more": 4,       # of 18, at 4.375%
    "fed_dots_participants": 18,
    "fed_dot_one_more_level": 4.125,   # midpoint the 12 project
    "fed_dot_two_more_level": 4.375,   # midpoint the 4 project
    # SEPTEMBER CPI (BLS, 14 Oct): headline +0.6% m/m, 3.7% y/y from 3.4%, against
    # a 3.6% Dow Jones consensus; core +0.3% m/m (0.2% expected), 2.6% y/y from 2.4%
    # (2.5% expected). Gasoline +9.1% m/m and +34.2% y/y - over half the monthly
    # rise; energy +20.4% y/y; shelter 3.2% from 3.0%; food 2.5% from 2.7%;
    # airline fares +22% y/y (CNBC, CBS, CNN, Fox Business citing BLS).
    # The page had quoted a 3.7% consensus for this print - Admiral Markets'
    # preview figure, not the Dow Jones survey most reports measured it against.
    "us_cpi_headline": 3.7,
    # Every figure the inflation note quotes is an input. Until 2026-09-26 five of
    # them were not, and "traced" only by coincidence - the July priors (2.5, 3.2)
    # to the ECB rate and a VIX move, fuel oil's +52% to Asia's EPS growth, the
    # 0.2% consensus to a VIX future's maturity. July's food rate (3.0%) could not
    # be re-verified and is no longer quoted.
    "us_cpi_core": 2.6,   # Sep (14 Oct); August's 2.4 retired in v90, nothing read it
    # v98, OCTOBER CPI (BLS, 10 Nov, 13:30 UTC): +0.4% on the month against 0.3% expected, after
    # September's 0.6%; core +0.3% against 0.2%; shelter the largest part of the rise, gasoline +1.0%
    # after September's 9.1%. NO 12-MONTH RATE WAS PUBLISHED: the BLS collected no October 2025
    # prices during last year's funding lapse, so September's 3.7% and 2.6% above stay the latest
    # annual figures (BLS's release, read through search; CNBC; Kiplinger).
    "us_cpi_oct_mom": 0.4, "us_cpi_oct_mom_consensus": 0.3, "us_cpi_sep_mom": 0.6,
    "us_core_cpi_oct_mom": 0.3, "us_core_cpi_oct_mom_consensus": 0.2,
    "us_cpi_oct_gasoline_mom": 1.0, "us_cpi_sep_gasoline_mom": 9.1,
    # AUGUST PCE (BEA, 30 Sep): headline +0.3% m/m and 3.4% y/y against 3.7%
    # expected, core +0.2% and 3.0% against 0.3% and 3.3%. The July headline was
    # REVISED DOWN to 3.4% - the 3.7% carried above as us_pce_12m is July's first
    # print, kept for the record and no longer quoted as current. Part of the
    # improvement is the BEA's annual methodology overhaul (software, legal
    # services, portfolio fees), not prices cooling, and the notes say so.
    "us_pce_aug": 3.4,
    "us_core_pce_aug": 3.0,
    # SEPTEMBER PCE (BEA, 29 Oct; Econoday, Xinhua): headline +0.5% m/m and 3.6% y/y, core
    # +0.3% and 3.1%, core in line with the 3.1% consensus; real spending flat and the
    # saving rate down to 3.8%, the lowest in almost four years.
    "us_pce_sep": 3.6, "us_core_pce_sep": 3.1,
    # v135: OCTOBER PCE, 25 Nov 8:30 ET, after the 24 Nov close carried: headline 3.8% on the year from 3.6%, core 3.3%, the
    # most since November 2023, each +0.3% on the month, as expected (Benzinga; Reuters, via the Fresno Chamber; Traders
    # Agency). Q3 GDP's second estimate 4.3%, revised up from 3.4% against 3.5% expected (same). Initial claims 189k in
    # the week to 21 Nov against 200k expected, from a revised 202k, tying the year's low (Reuters, via KELO; FXStreet;
    # Stock Analysis). Conference Board confidence, 24 Nov 10:00 ET: 103.3 from 91.9, its highest since January 2025
    # (the Conference Board, via PR Newswire; Advisor Perspectives; AP, via the Anchorage Daily News).
    "us_pce_oct": 3.8, "us_core_pce_oct": 3.3, "us_pce_mom_oct": 0.3, "us_core_pce_mom_oct": 0.3,
    "us_gdp_q3_second": 4.3, "us_gdp_q3_second_consensus": 3.5,
    "us_conf_board_nov": 103.3, 
    "us_pce_mom_sep": 0.5, "us_core_pce_mom_sep": 0.3, "us_saving_rate_sep": 3.8,
    # US THIRD-QUARTER GDP, advance (BEA, 29 Oct; NAW; Advisor Perspectives): 3.4% at an
    # annual rate against 3.1% expected (WSJ survey) and 2.2% in the second quarter, on
    # inventories, equipment and consumer and government spending, less exports.
    # A DATING ERROR THAT WAS PUBLISHED FOR TWO DAYS. 4.94 was carried as the
    # 18 September close and it is the SEVENTEENTH's - the Fed's own H.15 gives
    # 4.94 for 17 Sep, and CNBC has the 10-year falling "more than 7 basis points"
    # that day after the hike. Friday the 18th went the OTHER way, rising 5-7bp to
    # hover near 5%, and the notes built "the rate leg eased too" on top of the
    # wrong day. Caught on 2026-09-21 by the chain: Monday's close of 4.951, down
    # "more than 4 basis points", backs out to a Friday near 4.99 - which 4.94
    # cannot produce. Third instance of this failure mode after the 15 Sep VIX
    # print and the 14 Sep equity figures: a real number on the wrong date.
    #
    # ONE BASIS: OFFICIAL CLOSES ONLY. Rebuilt 2026-09-23, because every problem
    # this series has had traces to mixing two kinds of number. CNBC's bond stories
    # are written DURING the session and quote yields to 3dp; the Treasury's daily
    # par curve and the Fed's H.15 (which is built from it) publish the ~3:30pm
    # close to 2dp. The series had both. So:
    #  - "4.951% on 21 Sep" was a CNBC mid-session print presented as a close. The
    #    official close was 4.96. Proven by the chain: Tuesday's CNBC story put the
    #    10-year "less than 1 basis point lower at 4.959%" - 0.1bp below 4.96, and
    #    impossible against a 4.951 close.
    #  - the 18 Sep "dispute" (4.99 / 5.00 / 5.01) was not three readings of one
    #    close; it was intraday quotes set beside the official close. On the
    #    official basis it is 5.01 - which is +7bp on the 17th's 4.94, matching the
    #    reported "+7bp", and -5bp into the 21st's 4.96, matching "fell more than
    #    4bp". It chains both ways. The withheld session is RESOLVED.
    #  - 5.016 on the 16th was a 3dp CNBC print, so it is not in this series.
    # The precision is the signature, and a check now enforces it: a 3dp value in
    # this series is an intraday quote that has leaked in.
    "ust_10y_basis": "official close: Treasury daily par curve / Fed H.15, 2dp",
    "ust_10y_history": [
        ("2026-09-17", 4.94),    # Federal Reserve H.15
        ("2026-09-18", 5.01),    # Treasury par yield "finished Friday at 5.01%"
        ("2026-09-21", 4.96),    # FRED DGS10; CNBC's 4.951 was mid-session
        ("2026-09-22", 4.97),    # settled slightly higher; CNBC's 4.959 was mid-session
        ("2026-09-23", 5.12),    # CONFIRMED 2026-09-26 - see below
        ("2026-09-24", 5.18),    # FRED DGS10; the intraday peak that day was 5.223
        ("2026-09-25", 5.17),    # Treasury par curve (Advisor Perspectives, Wolf Street)
        ("2026-09-28", 5.24),    # CONFIRMED 2026-10-03: FRED DGS10 agrees with StreetStats
        ("2026-09-29", 5.26),    # FRED DGS10; CNBC's 5.253 was mid-session
        ("2026-09-30", 5.29),    # FRED DGS10; CNBC's 5.298 was mid-session
        ("2026-10-01", 5.24),    # StreetStats par curve (2-year 4.78, 30-year 5.61)
        # 2 OCT RESOLVED 2026-10-07 at 5.28: FRED DGS10 has 5.28, and Monday's 5.31
        # was reported "+3 basis points", which only 5.28 gives. The rival 5.27 was
        # Trading Economics' market quote. The dispute record is kept below.
        ("2026-10-02", 5.28),
        ("2026-10-05", 5.31),    # FRED DGS10; par curve 2-year 4.84, 30-year 5.66
        # 6 OCT RESOLVED 2026-10-10: FRED DGS10 now has 5.27 - the figure the market
        # quotes gave, but carried only now that an official source has it.
        ("2026-10-06", 5.27),
        ("2026-10-07", 5.28),    # FRED DGS10; intraday 5.365% before the 10-year auction
        ("2026-10-08", 5.22),    # FRED DGS10; Treasury par curve 5.22, 2-year 4.75
        # 9 Oct CONFIRMED 2026-10-15: FRED DGS10 and H.15 both have 5.24.
        ("2026-10-09", 5.24),
        # 12 Oct: Columbus Day - the bond market was shut, so there is no close.
        ("2026-10-13", 5.21),    # FRED DGS10 / H.15; 2-year 4.79 (T10Y2Y 0.42)
        # 14 Oct CONFIRMED 2026-10-17 by FRED DGS10 / H.15 at 5.19. After the CPI it
        # ran from ~5.19 to ~5.33 within half an hour, then reversed as stocks fell.
        ("2026-10-14", 5.19),
        ("2026-10-15", 5.10),    # FRED DGS10 / H.15; Treasury par curve 2-year 4.77, 30-year 5.43
        # 16 Oct RESOLVED 2026-10-20: the Fed's H.15 of 19 Oct and FRED DGS10 have
        # 5.09. The market quotes had been 5.081-5.098 (MND, CNBC, Investing).
        ("2026-10-16", 5.09),
        # 19 Oct CONFIRMED 2026-10-21 on the par curve by two more sources: Vantage
        # ("5.15% daily par yield on 19 October") and Forecasts.org (5.15), beside
        # Forbes and Stock Market Watch. CNBC's market basis 5.146%.
        ("2026-10-19", 5.15),
        # 20 Oct: Treasury par curve 5.12, "down 3 basis points" (Forbes' Treasury-
        # rates page) - chains off 5.15; Investing.com's market close 5.133. The Fed's
        # H.15 now has the 20th at 5.12 (2-year 4.79, 30-year 5.42).
        ("2026-10-20", 5.12),
        # 21 Oct: 5.13, +1bp (Forbes' Treasury-rates page, the par curve; Trading
        # Economics 5.13 on the market basis). FRED's T10Y2Y for the 21st is 0.32, which
        # is 5.13 less the par curve's 4.81 2-year - so the official spread pins it too.
        ("2026-10-21", 5.13),
        # 22 Oct: 4.96, -17bp, on the par curve (StockMarketWatch's table, "official U.S.
        # Treasury data"; 24/7 Wall St: "Treasury's official par yield curve shows the
        # 10-year closing at 4.96%, down from 5.13%"). Market basis: CNBC 4.972% late,
        # the biggest one-day fall since 10 Mar 2023; Trading Economics 4.96; MND 4.966.
        ("2026-10-22", 4.96),
        # 23 Oct: 5.00, +4bp, on the par curve - two republications of the Treasury's
        # table (ETF Trends' "Treasury Yields Snapshot" and a second curve table: 3-month
        # 4.22, 2-year 4.69, 10-year 5.00, 30-year 5.33). Market basis 4.988 (Investing.com;
        # Reuters "about 4.99%"); CNBC: "back to 5%" on the week.
        ("2026-10-23", 5.00),
        # 26 Oct OFFICIAL: 5.00 (FRED DGS10, from the Fed's H.15 release of 27 Oct, whose
        # table runs to the 26th), unchanged; the market basis had it near 4.99.
        ("2026-10-26", 5.00),
        # 27 Oct: 4.99, -1bp, on the par curve (Forbes' Treasury-rates page; StockMarketWatch's
        # table, "official U.S. Treasury data"); market close 4.993% (Investing.com, Portfolio
        # Terminal). FRED's T10Y2Y for the 27th is 0.29 = 4.99 - 4.70. MND's 5.019 is not carried.
        ("2026-10-27", 4.99),
        # 28 Oct: 5.05, +6bp, after the Fed held - the first official close above 5% since
        # the 21st (the par curve as JOLT Journal reprints it; Forbes' Treasury-rates page has
        # the 29th "down 7 basis points", which lands here). Held in v83, when only market
        # quotes were reachable (Investing.com 5.015, CNBC 5.02 intraday).
        ("2026-10-28", 5.05),
        # 29 Oct: 4.98, -7bp, after the GDP beat and September PCE (Forbes' Treasury-rates
        # page; the par curve via JOLT Journal); ^TNX's 4.989 is the market close.
        ("2026-10-29", 4.98),
        # 30 Oct: 4.94, -4bp, as the tech sell-off sent money into Treasuries (WRE News:
        # "Treasury's official 10-year constant-maturity rate" 4.98% on the 29th to 4.94% on
        # the 30th; Credit Market Close: "10Y nominal yield: 4.94% | Previous 4.98% | -4bp").
        # Trading Economics' 4.93 is a market close; Investing.com's 4.898 is not carried.
        ("2026-10-30", 4.94),
        # 2 Nov: 4.91, -3bp, as oil fell 7.6% - the par curve (StockMarketWatch's table, "official
        # U.S. Treasury data"; MarketScreener citing the Treasury's daily par curve). Withheld in
        # v88 on the first source alone; the market closes (Investing.com 4.878, CappNotes 4.893,
        # Trading Economics 4.92) are kept in ust_10y_disputed_2nov.
        ("2026-11-02", 4.91),
        # 3 Nov: 4.95, +4bp, as investors weighed the vote, jobs data and Iran (CNBC) - the par
        # curve (StockMarketWatch; Forbes). 4.91 + 0.04 = 4.95.
        ("2026-11-03", 4.95),
        # 4 Nov: 4.90 (-5bp) on the Treasury's par curve (Spot the Money and StockMarketWatch,
        # citing the Treasury), and FRED's DGS10 has 4.90. 5 Nov NOT ROLLED: CNBC's 4.839% at
        # midday and Investing.com's 4.877% are market quotes; the par close is in no source yet.
        ("2026-11-04", 4.90),
        # v97 (7 Nov): 5 Nov 4.84, -6bp, as the AI sell-off sent money into Treasuries (CappNotes;
        # Benzinga, "fell to 4.84% from 4.90%"), the par close Forbes' page implies with its +2bp on
        # the 6th, and FRED's T10Y2Y of 0.38 against the 2-year's 4.46. 4.90 - 0.06 = 4.84.
        ("2026-11-05", 4.84),
        # 6 Nov 4.86, +2bp after the payrolls (dshort's Treasury Yields Snapshot, on the Treasury's par
        # curve; Forbes' Treasury-rates page; CappNotes). 4.84 + 0.02 = 4.86.
        ("2026-11-06", 4.86),
        # v98: 9 Nov 4.88, +2bp, ahead of October's CPI and after a soft 3-year auction (CappNotes,
        # "edged up to 4.88% from 4.86%"; the Weekend Spread, "4.88%, up 2 basis points"; the Motley
        # Fool; Trading Economics). 4.86 + 0.02 = 4.88. The Treasury's own table and FRED are
        # blocked; FRED's T10Y3M (via search) has 0.64 for the 9th. Investrade's "beneath 4.85%"
        # is a session comment.
        ("2026-11-09", 4.88),
        # 10 Nov 4.99, +11bp, back to 5% on the hot CPI, Waller's remarks and a soft ten-year auction
        # (Trading Economics, 4.99%; CNN's markets page, 4.986%; CNBC, 4.992% in the afternoon).
        # 4.88 + 0.11 = 4.99. Investing.com's close, 4.998, rounds to 5.00 (ust_10y_disputed_10nov).
        # These are market closes: the Treasury's own table is blocked, and 11 Nov is a bond holiday.
        ("2026-11-10", 4.99),
        # v104: 12 Nov 5.10, +11bp, back over 5% as oil jumped and Nvidia's chief executive resigned
        # (the Fed's H.15 for 12 Nov; StockMarketWatch's par-curve table; CappNotes, "climbed about
        # 12 bps to 5.10%"). 13 Nov 5.15, +5bp, after October's producer prices rose 6.5% on the year
        # (the Treasury's par table for 13 Nov; Stockinsky, "closed at 5.15%"; CappNotes). CNBC's 5.14%
        # and Mortgage News Daily's 5.141 are market closes, not the par curve.
        ("2026-11-12", 5.10),
        ("2026-11-13", 5.15),
        # v117: 16 Nov 5.12, -3bp, the session withheld in v110 on market quotes alone, now on the
        # official curve (the Fed's H.15 and FRED's DGS10; StockMarketWatch's par table). 17 Nov 5.10
        # (H.15 and DGS10; StockMarketWatch; 24/7 Wall St.). 18 Nov 5.07, -3bp, the day of the FOMC
        # minutes (DGS10; Forbes' Treasury-rates page). 19 Nov 5.04, -3bp (the Treasury's par curve, via
        # BondStats; StockMarketWatch). 20 Nov 4.92, -12bp, a fifth straight fall and the first close
        # under 5% since 10 Nov, as the stock rout sent money into Treasuries (StockMarketWatch's par
        # table; Advisor Perspectives' snapshot, via ETF Trends). CNBC's 4.932 and Investing.com's
        # 4.942 are market closes; Trading Economics' 4.99 is a stale quote (ust_10y_disputed_20nov).
        ("2026-11-16", 5.12),
        ("2026-11-17", 5.10),
        ("2026-11-18", 5.07),
        ("2026-11-19", 5.04),
        ("2026-11-20", 4.92),
        # v136: 27 Nov 4.94 on the Treasury's par table, as stocks rallied and money left havens in the half-day session
        # (the Treasury's table, via search; Trading Economics; StreetStats; the Weekly Spread). Investing.com's 4.934,
        # Mortgage News Daily's 4.935 and the TNX's 4.936 are market closes (ust_10y_disputed_27nov). 23-25 Nov not carried.
        ("2026-11-27", 4.94),
        # v137: 30 Nov 4.93 on the Treasury's par curve (via Econlearn and AllInvestView), the month's last session; FRED's
        # T10Y2Y, 0.19, agrees with the 2-year's 4.74. CNBC's 4.944 and Trading Economics' 4.95 are market closes
        # (ust_10y_disputed_30nov).
        ("2026-11-30", 4.93),
        # v140: 1 Dec 5.06 on the Treasury's par table (via search; its 3-month, 4.32, matches FRED's DGS3MO), up 13bp and
        # back above 5% for the first time since 20 Nov as October's job openings reached 7.74m (Archyde; Startup Fortune;
        # Stockinsky). 4.93 + 0.13 = 5.06. 2 Dec's par row is not yet published; its market closes are other prints
        # (ust_10y_disputed_2dec).
        ("2026-12-01", 5.06),
        # v145: 2 Dec 5.07, up 1bp, FRED's DGS10 (the Fed's H.15, updated 3 Dec) and StreetStats' close agreeing, the dispute
        # v140 recorded (5.07 against 5.071) settled. 5.06 + 0.01 = 5.07.
        ("2026-12-02", 5.07),
    ],
    # 23 Sep is the 5.104% market-close print (CNBC, Wolf Street: "+13.7bp to
    # 5.104") rounded to 2dp, NOT a Treasury par-curve / H.15 figure: neither was
    # reachable from the review environment. On this series' own basis that is
    # exactly the mixing the 3dp tripwire exists to stop, so the point is marked
    # provisional rather than passed off as official. CNBC's own prior reference
    # (5.104 - 0.137 = 4.967) rounds to the official 4.97, so the two bases agree
    # to within a basis point here - but "agree" is a finding for the next review
    # to make, not an assumption. A check allows only the LATEST point to be
    # provisional: the next session's roll fails until this one is confirmed.
    # CONFIRMED 2026-09-26, and it was NOT the rounded print: the official close
    # was 5.12, two basis points above the 5.10 carried provisionally. StreetStats'
    # par-curve table dated 23 Sep gives 10-year 5.12 - and its 2-year (4.90) and
    # 30-year (5.40) on the same row match that day's market readings (4.889,
    # 5.398), which pins the table to the right date; Forbes' Treasury-rates page
    # for the 23rd also reads 5.12, and Saxo had it "closed above 5.11%". CNN's
    # "closed at 5.11%" is a press figure, not the par curve; it is kept in the
    # dispute record with the provisional 5.10. The week then chains on one basis:
    # 5.01 on the 18th to 5.17 on the 25th is +16bp, which is exactly Wolf Street's
    # "rose by 16 basis points during the week, to 5.17%". The 24th's 5.18 is the
    # 3:30pm official close; CNBC's market close that day was ~5.16 (its Friday
    # story has the 10-year "rising less than 1bp to 5.163%") - the two bases differ
    # by two basis points on the day, and in DIRECTION on Friday (-1bp official,
    # +<1bp market). The series carries one basis, so the prose says "little
    # changed" for Friday and quotes no direction.
    # 28 Sep: StreetStats' par-curve row gives 10-year 5.24 (2-year 4.94, 30-year
    # 5.56); Yahoo's close-of-day story also has 5.24. CNBC's market basis had it
    # "roughly 9.5bp to 5.25%", intraday "tops 5.25%" (Seeking Alpha). One par-curve
    # source is one source, so the point is PROVISIONAL until a second confirms it.
    # CONFIRMED 2026-10-03: FRED DGS10 also has 5.24 for the 28th, so the point is
    # no longer provisional.
    # 2 OCT WITHHELD. Two candidates for the official close - 5.27 (Trading
    # Economics, "+0.03") and 5.28 (a par-curve table: 2-year 4.83 plus a 0.45 spread)
    # - and neither is the Treasury's own release. CNBC's market basis had the
    # 10-year "almost 5 basis points" higher at 5.281% after an early fall on the
    # weak payrolls. The VIX rule: a close two sources disagree on is not carried.
    # 20 OCT CONFIRMED 2026-10-21: two republications of the Treasury par curve
    # (YourBestSavings and Forbes' Treasury-rates page) both read 5.12, and Mortgage
    # News Daily's market close was 5.123 - the 23 Sep rule (two par-curve sources).
    "ust_10y_provisional": [],
    # 21 Oct was held back on 22 Oct on market quotes alone (Trading Economics 5.13,
    # Investing.com 5.127, CNBC intraday 5.109); carried from 2026-10-22 on the par curve.
    # 22 Oct was held back on 23 Oct on market quotes alone; carried from 2026-10-23 on
    # the par curve. Investing.com's 22 Oct table (5.065) is wrong on any basis.
    "ust_10y_provisional_basis": "Treasury par curve; FRED H.15 pending",
    "ust_10y_disputed_23sep": [5.10, 5.11, 5.12],
    # 6 Oct was NOT CARRIED on 7 Oct: only market-basis quotes existed (Trading
    # Economics and the CBOE ^TNX at 5.27; CNBC 5.286% mid-session). RESOLVED
    # 2026-10-10 at 5.27 when FRED DGS10 published it. The market quote is kept.
    # 2 Nov WITHHELD (v88): one par-curve republication (StockMarketWatch, 4.91%, the 2-year
    # 4.59%) and market closes that differ by four basis points - Investing.com 4.878, CappNotes
    # 4.893, Trading Economics 4.92. The series, the 2-year and the 30-year hold at 30 Oct.
    # 3 Nov withheld in v92 on market closes only; CARRIED in v93 on the par curve: 4.95%, +4bp
    # (StockMarketWatch, "the Treasury's par yield curve"; Forbes' Treasury-rates page), with the
    # 2-year at 4.61% (StockMarketWatch; the Fed's H.15) and the 30-year at 5.32% (H.15); FRED's
    # 10s-2s spread reads 0.34 for the day, 4.95 - 4.61. The 4 Nov curve was not yet published.
    "ust_10y_withheld": [],
    "ust_10y_disputed_2nov": [4.878, 4.893, 4.91, 4.92],
    # The three figures that made 18 Sep look disputed, kept as the record of a
    # mixed-basis error rather than deleted: two were intraday market quotes.
    # ONE name for the intraday peak, and it MOVED again on 23 Sep - the close
    # itself (5.10) now exceeds the OLD peak (5.04, 15 Sep), and the new intraday
    # high (5.135, "highest since July 2007") is well clear of it. The prior
    # record is kept, dated, rather than overwritten - the same pattern used for
    # the VIX 2026 low when IT moved and got missed for nine days.
    # MOVED AGAIN on 24 Sep: CNBC "surged more than 10bp to 5.223%, levels not
    # reached since June 2007" late in the session (Saxo: "as high as 5.22%").
    # The 24 Sep close (5.18) is now carried beside it. The peak did NOT move on the
    # 25th: CNBC's Friday story dates the post-2007 high to Thursday.
    # MOVED AGAIN on 28 Sep: "tops 5.25%" (Seeking Alpha / Helious), CNBC "roughly
    # 9.5bp to 5.25%, the highest since 2007". 5.25 is a floor on the day's high,
    # not its exact print, and the prose says "above 5.25%" accordingly.
    # MOVED AGAIN on 1 Oct: CNBC "hit an intraday high of 5.342% to reach its
    # highest level going back to April 3, 2002, before easing 5 basis points to
    # 5.243%". The superlative changed with it - 2002, not 2007 - and the prose
    # says so. The 28 Sep floor of 5.25 is kept as the prior record.
    # MOVED AGAIN on 5 Oct: "jumped to 5.349%, its highest level since April 3,
    # 2002" (CNBC), after the ISM services report; 1 Oct's 5.342% is the prior.
    # MOVED AGAIN on 7 Oct: 5.365% before the 10-year auction (MarketScreener /
    # Quartz; CNBC 5.35%, NBC "as high as 5.36%"), still below the 5.379% of
    # 3 April 2002, so the superlative stays "since April 2002". The auction then
    # cleared at 5.3%, the highest 10-year auction yield since November 2000, with
    # indirect bidders taking 80.3%.
    "ust_10y_peak": 5.365, "ust_10y_peak_date": "2026-10-07",
    # The superlative is DATA, not markup: the Report typed "its highest since 2007"
    # beside a field that moved past the 2007 peak on 1 Oct.
    "ust_10y_peak_since": "April 2002",
    "ust_10y_peak_prev": 5.349, "ust_10y_peak_prev_date": "2026-10-05",
    # The 2-year had NO date field and was 12 days stale - 4.63 from 11 Sep, when
    # the actual level had risen 11bp - because the lag check added on 21 Sep
    # listed the 10-year and 30-year and missed it. These two are CNBC session
    # readings (3dp), labelled as such; no official close was found for either,
    # and the prose calls them readings, not closes.
    # CORRECTED on the 23 Sep re-verification: the first pass carried 4.947 for
    # the 2-year - which does not chain with CNBC's own "+11bp" off a ~4.77 prior -
    # and 5.39 for the 30-year, a 2dp figure in a 3dp series, with a superlative
    # ("since July 2004") the source does not make. CNBC's end-of-session story:
    # 2-year "jumped more than 11bp to 4.889%, highest since May 2024"; 30-year
    # "gained more than 9bp to 5.398%, highest since June 2007".
    # 24 Sep (CNBC): 2-year "rose more than 4bp to 4.941%" - 4.889 + 0.052, it
    # chains. The 30-year was "last about 10bp higher, hitting a high of 5.501%, a
    # level not seen since June 2004"; "about" is not a reading, so the carried
    # level stays the 23 Sep 5.398 and the session HIGH is carried as its own dated
    # field rather than passed off as a close.
    # 25 Sep (CNBC, "little changed to end a volatile week"): 2-year "down more
    # than 3bp at 4.856%", 30-year "higher by more than 2bp at 5.488%". Neither
    # chains to the prior reading here, and neither is expected to: both ends are
    # mid-session quotes (the 2-year's implies a ~4.89 Thursday close, not the
    # 4.941 read DURING Thursday). The Treasury par curve has Friday's 2-year at
    # 4.81 and 30-year at 5.50 (20-year 5.55, highest since June 2004) - a
    # different basis, recorded in CLAIMS and not mixed in here.
    # 28 Sep (CNBC): 2-year "rose roughly 8bp to 4.93%", 30-year "advanced 8bp to
    # 5.57%, a level not touched since 2004". The 30-year's reading IS the session
    # high as far as any source says, so the high moves with it.
    # 2 Oct (CNBC, after the payrolls): 2-year "higher by 5 basis points at
    # 4.839%", 30-year "added 2 basis points at 5.629%". The 30-year's high is the
    # 30 Sep reading of 5.632% (CNBC), "around its highest level since 2002"; on
    # 29 Sep it had "surpassed 5.61%" intraday (5.623% at one point).
    # 6 Oct (CNBC, "Treasury yields slide as surge to multiyear highs cools"):
    # 2-year "down more than 3 basis points at 4.80%", 30-year "down less than 1
    # basis point at 5.659%". The 30-year's HIGH moved on 5 Oct: it "rose at least
    # 7 basis points to 5.7%", a level not seen since late May 2002 (Bloomberg),
    # 5.69% in another report - carried at the 2dp figure, 5.69.
    # 9 Oct (CNBC, "Treasury yields steady as traders wrap up volatile week"):
    # 2-year "more than 3 basis points higher at 4.789%" (par 8 Oct 4.75 + 3.9bp),
    # 30-year "fell less than 1 basis point to 5.60%". The 30-year HIGH moved on
    # 7 Oct to 5.733% (MarketScreener / Quartz; NBC 5.73%), the highest since 2002.
    # 14 Oct (CNBC afternoon): 2-year "up slightly at 4.808%", after its highest
    # since 29 Sep on the CPI; 30-year down about 4bp at 5.517%. StreetStats' table
    # (4.86 / 5.56) is undated within the day and not carried.
    # 16 Oct (CNBC, "yields waver as traders wrap up volatile week"): 2-year "down
    # more than 3 basis points at 4.715%", 30-year "rose less than 1 basis point to
    # 5.434%"; the 10-year 5.085%. Par curve 15 Oct: 4.77 / 5.10 / 5.43.
    # 20 Oct, TREASURY PAR CURVE (YourBestSavings / Forbes republications, 2026-10-21):
    # 2-year 4.79%, 30-year 5.42% (-6bp; Trading Economics' OTC quote 5.43%); FRED's
    # T10Y2Y for the 20th is 0.33, which is 5.12 - 4.79. From here the 2-year and
    # 30-year are carried on the same official-close basis as the 10-year.
    # 21 Oct, par curve (Forbes): 2-year 4.81%, 30-year 5.42%; T10Y2Y 0.32 = 5.13 - 4.81.
    # 22 Oct, par curve (StockMarketWatch's table): 2-year 4.65% (-16bp), 30-year 5.29%
    # (-13bp); CNBC's market closes 4.659% and 5.296% agree within a basis point.
    # 23 Oct, par curve (the same two republications): 2-year 4.69% (+4bp), 30-year
    # 5.33% (+4bp).
    # 26 Oct, par curve (StockMarketWatch's table; Forbes): 2-year 4.68% (-1bp), 30-year
    # 5.31% (-2bp); 5.00 - 4.68 = 0.32 on the 10-year's own 26 Oct close. CNBC's
    # mid-session 4.716% / 5.299% are not carried.
    # 27 Oct, par curve (StockMarketWatch's table): 2-year 4.70% (+2bp); FRED's T10Y2Y 0.29
    # is 4.99 - 4.70. Its 30-year 5.30% has no second source, so the 30-year stays at 26 Oct.
    # 30 Oct, par curve (Forbes' Treasury-rates page): 2-year 4.56%, 30-year 5.31%. FRED's
    # T10Y2Y for the 30th is 0.38 = 4.94 - 4.56, and Credit Market Close has the 2-year at
    # 4.56%; CNBC's market closes 4.596% and 5.315% and Trading Economics' 4.60 / 5.31 are the
    # market basis. Both rolled in v86, before Monday's roll would have put them past the
    # audit's five-day bound (the 2-year at 27 Oct, the 30-year at 26 Oct).
    # 2 Nov, par curve (StockMarketWatch; MarketScreener citing the Treasury): 2-year 4.59%
    # (+3bp); 4.91 - 4.59 = 0.32. The 30-year's 5.28% (-3bp), held in v89 on MarketScreener
    # alone, ROLLED in v91 on Forbes' Treasury-rates page for 2 Nov, which has the same three
    # levels and the 30-year 35bp lower on the month.
    # 3 Nov, par curve: 2-year 4.61% (+2bp; StockMarketWatch; the Fed's H.15), 30-year 5.32%
    # (+4bp; H.15, with CappNotes' and CNBC's market closes at the same 5.32). 4.95 - 4.61 = 0.34,
    # FRED's T10Y2Y for the day.
    # 4 Nov, par curve (Spot the Money and StockMarketWatch, citing the Treasury): 2-year 4.58%
    # (-3bp), 30-year 5.28% (-4bp). 4.90 - 4.58 = 0.32.
    # v97: 2-year 4.46% on 5 Nov, -12bp (CappNotes; Benzinga, "dropped to 4.46% from 4.58%"); its 6 Nov
    # close is reported as 4.51 (dshort), 4.524 (Briefs) and 4.53 (Trading Economics) and not carried.
    # 30-year 5.26% on 6 Nov, +1bp (CappNotes; Forbes' par page); 5 Nov is reported as 5.25 (CappNotes)
    # and 5.31 (Stocktwits' weekly) - a dispute, though the 6 Nov level stands on two sources and
    # 5.28 - 0.03 + 0.01 = 5.26 by CappNotes' moves.
    # v98: the 2-year closed 9 Nov at 4.56, "from 4.51%, up 5 bps" (CappNotes; the Weekend Spread,
    # "4.56%, up 5 basis points"). The 4.51 they chain from is dshort's 6 Nov figure, now in two
    # sources, but that day's dispute is settled only with the Treasury's own table, blocked here,
    # so it stays recorded and 6 Nov is not carried. The 30-year was flat at 5.26 on 9 Nov (the
    # same two). Its 5 Nov dispute is SETTLED at 5.25: FRED's DGS30 (the Fed's H.15, via search)
    # has 5.25 for the 5th and 5.26 for the 6th, with CappNotes; Stocktwits' 5.31 was the outlier.
    # 10 Nov: the 2-year 4.74, +18bp, its sharpest rise of this record (CNBC, 4.736%; CNN's markets
    # page, 4.739%, +0.180). 4.56 + 0.18 = 4.74. CappNotes has 4.73, "+17 bps"
    # (ust_2y_disputed_10nov). The 30-year's 10 Nov close, 5.352% (+9.6bp), is in one feed (CNBC and
    # a Reuters copy of the same figures), so 9 Nov's stands.
    # v104: the 2-year 4.86 on 12 Nov (the Fed's H.15; StockMarketWatch's par table; CappNotes'
    # 4.88 is a market close, ust_2y_disputed_12nov) and 4.88 on 13 Nov (the Treasury's par table;
    # Stockinsky; CNBC's market close 4.855-4.872). 4.74 + 0.12 = 4.86; 4.86 + 0.02 = 4.88. The
    # 30-year 5.47 on 13 Nov (the Treasury's par table; Forbes' rate page, 5.47%; CNBC 5.472-5.481).
    # v110: 16 Nov NOT CARRIED - market quotes only (a newsletter's 5.115%, another's 5.12%, Trading Economics'
    # 5.14%, Investing.com's 5.137%); FRED's DGS10 for 16 Nov is due 17 Nov, after the cut-off. The 2-year
    # (4.819-4.86%) and 30-year (5.46-5.48%) likewise. v117: 16 Nov SETTLED at 5.12 on the official curve
    # (the series above); the withheld quotes' input is retired.
    # v117: the 2-year 4.76 and the 30-year 5.40 on 19 Nov, down 4bp and 1bp (the Treasury's par curve, via
    # BondStats, "2Y 4.76%, 10Y 5.04%, 30Y 5.40%; 2s10s 28 bp"; StockMarketWatch's par table). The 2-year's
    # 18 Nov close is implied from the reported 4bp fall. 20 Nov held in v117; CARRIED in v118 on the Treasury's
    # own par table for 20 Nov (2-year 4.63, 10-year 4.92, 30-year 5.31, via search) and CappNotes' Closing Look
    # ("the 2-year down 13 bps to 4.63%, the 30-year down 9 bps to 5.31%"). 4.76 - 0.13 = 4.63; 5.40 - 0.09 =
    # 5.31. CNBC's 4.634 and 5.316 are market quotes; StreetStats' 5.33 and Trading Economics' 5.36 are other
    # prints (ust_30y_disputed_20nov).
    # v136: 27 Nov, the Treasury's par table: 2-year 4.69, from 4.61 on 25 Nov (FRED's DGS2), +8bp (a daily recap
    # agreeing); 30-year 5.33 (Trading Economics; Yahoo's TYX). The Weekly Spread's and StreetStats' 4.72 for the 2-year
    # is another print (ust_2y_disputed_27nov).
    # v137: 30 Nov, the Treasury's par curve (via Econlearn and AllInvestView): 2-year 4.74, 10-year 4.93, 30-year 5.31; FRED's
    # T10Y2Y, 0.19, agrees (4.93 - 4.74). Market closes are other prints: CNBC's 4.731 and Longbridge's 4.733 for the
    # 2-year, CNBC's 4.944 and Trading Economics' 4.95 for the 10-year (ust_2y_disputed_30nov, ust_10y_disputed_30nov).
    # v140: 1 Dec, the Treasury's par table (via search): 2-year 4.84 (+10bp), 30-year 5.41 (+10bp; "its biggest daily gain
    # since 15 May" in market terms) (Archyde; Startup Fortune; Stockinsky). 4.74 + 0.10 = 4.84; 5.31 + 0.10 = 5.41. 2 Dec:
    # market closes only - the 2-year 4.87 (StreetStats; Trading Economics), the 10-year 5.07-5.071 (StreetStats;
    # Investing.com), the 30-year 5.41-5.42 - not carried until the official row is readable.
    "ust_2y": 4.84, "ust_2y_date": "2026-12-01",
    "ust_2y_prev": 4.74,           # its 30 Nov close, for the note's "from"
    # v145: the 10-year's 2 Dec dispute SETTLED at 5.07 - FRED's DGS10 (the Fed's H.15) and StreetStats' close agree. The
    # 2- and 30-year stay at 1 Dec: their 2 Dec figures are market closes, the 2-year 4.87 against the 4.86 FRED's 10-2
    # spread (0.21) implies, the 30-year 5.41-5.42. 3 Dec: the 10-year 5.08 on the Treasury's curve (24/7 Wall St.),
    # 5.10 (StreetStats) and 5.06 (Trading Economics) - not carried.
    "ust_2y_disputed_2dec": [4.86, 4.87], "ust_30y_disputed_2dec": [5.41, 5.42],
    "ust_10y_disputed_3dec": [5.06, 5.08, 5.10],
    "ust_2y_disputed_30nov": [4.731, 4.733],
    "ust_10y_disputed_30nov": [4.944, 4.95],
    "ust_2y_disputed_27nov": [4.72],
    "ust_10y_disputed_27nov": [4.934, 4.935, 4.936],
    "ust_2y_disputed_12nov": [4.86, 4.88],
    "ust_2y_disputed_10nov": [4.73, 4.74],
    "ust_10y_disputed_10nov": [4.99, 5.00],
    "ust_2y_disputed_6nov": [4.51, 4.524, 4.53],
    "ust_30y": 5.41, "ust_30y_date": "2026-12-01",
    "ust_30y_disputed_20nov": [5.31, 5.316, 5.33, 5.36],
    "ust_10y_disputed_20nov": [4.92, 4.932, 4.942, 4.99],
    # v133: 23 Nov - the official curve not yet readable; market closes disagree: DealPlexus 4.92, Investing.com 4.927,
    # Reuters 4.94 (+2.4bp; the 2-year +7.4bp to 4.69). 20 Nov held.
    "ust_10y_disputed_23nov": [4.92, 4.927, 4.94],
    # v135: 24 Nov - the official curve not yet readable; reads disagree: Trading Economics-style 4.84, Longbridge 4.9038
    # (-4bp), a Treasury-table read of 4.91, StreetStats 4.93. 20 Nov held.
    "ust_30y_disputed_5nov": [5.25, 5.31],
    "ust_30y_high": 5.733, "ust_30y_high_date": "2026-10-07",  # highest since 2002
    "ust_curve_basis": "Treasury par curve closes (from 20 Oct; mid-session readings before)",

    # The September meeting is DECIDED, so these now describe the NEXT move rather
    # than a meeting that has happened. Carrying a "September odds" field past the
    # September decision would be an input describing the past as if it were pending.
    # The prose quotes DELTAS, and a delta is only auditable if both ends are
    # published inputs. Two deltas, two baselines: the ONE-DAY move is off the 22nd
    # (55%, CNBC: "increased from 55% on Tuesday, an 18-percentage-point increase"),
    # and the move since the decision is off the first post-meeting reading (50.9%,
    # 17 Sep). The first pass published "jumped from 50.9% to 73% in a day" - the
    # WEEK's move described as the day's, which is the 4.94%-dated-the-18th error
    # in a different field.
    # DATED. Its date lived only in this comment, the defect every other market
    # series was cured of on 21 Sep; the Fed odds were missed. A secondary read on
    # 24 Sep put October at 73.5% and a desk note at "70%" - consistent with no
    # material change, and neither is FedWatch itself, so 73.0 stays, dated.
    # 26 Sep: a secondary page citing FedWatch "as of 25 Sep" reads 75.8% - the
    # same direction, a couple of points firmer, and still not the tool itself.
    # Held at 73.0 on the same rule; the 5-day bound on its date still passes.
    # 28 Sep: secondary reads disagree - 72.3% ("CME FedWatch as of 28 Sep", via a
    # tracker) and 64.2% (a weekly note, "from 57.6% a week earlier"). Recorded as a
    # range; neither is the tool, and 73.0 (23 Sep) is at its 5-day bound today.
    # 2 OCT, AFTER THE PAYROLLS (CNBC citing FedWatch): "only a 17% chance that
    # the Fed increases rates by a quarter percentage point" in October. The week-
    # earlier column of the same tool had HOLD at 35.8%, i.e. a hike at 64.2% -
    # which corroborates the 28 Sep weekly note's 64.2% and settles that disputed
    # range at its low end. December: 66.2% for a hike by then (FedWatch, 2 Oct).
    # 6 OCT (Benzinga citing CME FedWatch): October 21.6%, December 86.2% - the
    # December meeting firmed back toward where it stood before the payrolls.
    # 14 OCT, AFTER THE CPI: about 22% before the release, ~50% at 9:21am ET (CME's
    # own FedWatch account: "jumped to 50% post-CPI, from 22% a day ago"), 41.5% at
    # midday, then 31.6% October and 89.7% December at 7:23pm ET (FXStreet via
    # FinanceFeeds). Forbes' 2:45pm read (66% hold) and a 33.8% late print agree
    # within three points; Reuters' factbox has December at 89.5%. The latest
    # dated pair is carried; the intraday peak is kept beside it.
    # 15-16 OCT: the PPI (+1.3% m/m) did NOT lift the odds - energy did the work -
    # and Chair Warsh gave no signal on the 16th. CME FedWatch: 85.1% hold for
    # October, i.e. 14.9% for a hike, and 88.9% for a hike by December (Invezz,
    # 16 Oct); Schwab had October at 17% "from around 45% Wednesday"; CNBC "more
    # than 80%" hold. Goldman reads a pause in October and a final hike in December.
    # 19-20 OCT: no reading of the tool itself was reachable. Secondary reads agree
    # on the shape and not the decimals - October hold 82.8-85.1% (a hike at
    # ~15-17%; Forbes "about 15%" on the 19th), December 82.8% to 94% by source
    # and hour. None is carried; the 16 Oct pair stays, dated, inside its 5-day bound.
    # 21 OCT: secondary reads again agree on the shape - October hold 82.8-83.9%,
    # December 90-94% - and none is the tool.
    # 22 OCT, 09:12 GMT (FXStreet citing CME FedWatch): "about an 84% chance" of a hold
    # next week, i.e. 16% for a hike, and 90% for a hike in December. Other reads that
    # day span 13-16% (October) and 86-91.5% (December, fattail.ai's cumulative); the
    # dated, tool-cited pair is carried and the 16 Oct pair becomes its baseline.
    # 23 OCT (FXStreet citing the CME FedWatch Tool): a 92.8% chance of a hold next week,
    # i.e. 7.2% for a hike - Yahoo has the same 7.2% - and 80.5% for a hike by December.
    # The 22 Oct pair (16% / 90%) is its baseline; that read was before the Treasury rally.
    # 26 OCT (FXStreet citing the CME FedWatch Tool, 05:32 GMT): a 90.6% chance of a
    # hold on the 28th, i.e. 9.4% for a hike, and 79.7% for a hike in December. A
    # futures calculation on CME's method that morning had 90.0% / 10.0%, and CNBC's
    # close report "a 90% likelihood" of a hold; the tool-cited pair is carried. The
    # 23 Oct pair (7.2% / 80.5%) is its baseline. Polymarket and Kalshi (about 7% on the
    # 25th) are not the tool and are not carried.
    # 27 OCT, near the close (Kiplinger's live page citing the CME FedWatch Tool: a 92.8%
    # chance of a hold, from 90.6% earlier in the day; Forbes about 93% at 4:30pm ET):
    # 7.2% for an October hike. December reads that day run from 71% to above 80% across
    # outlets that do not say when they read the tool, so the 26 Oct 79.7% stays, dated.
    # 28 OCT, THE OCTOBER MEETING DECIDED: a hold at 3.75-4.00%, 10-2, Governor Cook and
    # Cleveland's Hammack preferring a quarter-point hike (the Fed's statement; CNBC; Fox
    # Business). The statement has inflation "elevated". It was priced: FedWatch had a
    # 92.8% hold on the eve (7.2% for a hike). The October odds fields are RETIRED with
    # the meeting, as September's were on 17 Sep - an "October odds" input surviving the
    # October decision would describe the past as pending (runbook 20); the readings
    # stay in CLAIMS. The next move is December's.
    "fed_oct_decision_date": "2026-10-28",
    "fed_oct_votes_hold": 10, "fed_oct_votes_hike": 2,
    # December, after the decision (28 Oct): "CME's FedWatch tool is currently
    # projecting an 85% likelihood" of a hike (ABC News); "85% probability" (Kiplinger);
    # Finimize 86.0% and Yahoo 84% at 1:27pm ET are other reads of the same afternoon.
    # The baseline is the tool-cited 79.7% of 26 Oct; the 27 Oct reads were untimed.
    # Carried at the sources' own precision (v81): "85%", not "85.0%" - a decimal no source
    # gave (CNBC's 85.7% is a different read of the same afternoon).
    # 29 Oct, after GDP and September PCE: 79.6% (Fox Business and IBTimes, citing the tool,
    # "down from 84.2%" the day before - another read of the 28th's afternoon than the 85%
    # carried). FXStreet's 74.9% and FXEmpire's ~83% are other hours of the same day.
    # 2 Nov, after oil's fall, reads differ by source and hour - Reuters 76.6% (via Kitco), CNBC
    # about 75%, Tradingpedia about 73% on the 3rd against 80% a week earlier - and none is
    # in two sources, so the 29 Oct read is carried. All agree the odds fell.
    # v91: Reuters' 2 Nov gold story has 77% "down from 80% a week earlier" (MarketScreener,
    # mining.com, Business Recorder - one story, syndicated); on 3 Nov Schwab's open has 77% and
    # FXStreet's afternoon item 79%. Still no two independent reads of one day: held, at its bound.
    # v92 ROLLED, on the day the 29 Oct read would have passed its bound: on 4 Nov, before the
    # ADP and ISM releases, ActionForex ("approximately 79.2%, compared with 77.4% at Tuesday's
    # settlement") and Benzinga ("a 79.2% likelihood") read the tool alike. TechFlow's 81.2% (pre-ADP)
    # and Futunn's 78.9% are other hours of the same day. The baseline is the 29 Oct read.
    # v94 HELD: after the 5 Nov sell-off the reads fall but disagree - "about 66%" at Thursday's
    # close (Pomegra) and 68.7% on the 6th before payrolls (Jinshi via TechFlow) - one source
    # each, so the 4 Nov read is carried inside its five-day bound (to 9 Nov).
    # v95: the reads after the 6 Nov payrolls - Daily Economics, Fox Business, BlockBeats, Real
    # Estate News - are four numbers in four sources; none is carried.
    "fed_hike_odds_dec_disputed_6nov_post": [75.1, 76.8, 77.7, 79.1],
    # v98 RE-QUOTED AT 9 NOV, on the day the 4 Nov read passed its five-day limit: 84%, "up from
    # 76% a day prior" (FXStreet, two pieces citing the tool), 84.2% on Monday (Forexuro), with
    # Investing.com's "nearly 85%" and TheStreet Pro's 85% beside them; Friday's 76.8% chains to
    # the "76%". Carried at the whole number the two agree on. The Weekend Spread's "near 80%",
    # Leaf Ye's 78% and CappNotes' "near 77%" are earlier in the day or stale
    # (fed_hike_odds_dec_disputed_9nov). 10 NOV IS NOT CARRIED: Governor Waller's London speech
    # moved it, and the reads after it are 84.4% (TechFlow), 96.3% (Cointelegraph) and about 99%
    # (investingLive).
    "fed_hike_odds_dec_disputed_9nov": [77.0, 78.0, 80.0, 85.0],
    "fed_hike_odds_dec_disputed_10nov": [84.4, 96.3, 99.0],
    # After the CPI (13:30 UTC, 10 Nov) the tool "fully priced" at least a quarter-point (Reuters),
    # the quarter-point itself at 84.7% to 88.3% and a HALF-POINT at 11%, 11.7%, 13.6%, 14% and
    # 15.3% by read (Bloomingbit; InvestmentNews; BigGo; Axios; TradingKey) - no two alike, so the
    # 9 Nov read stays the one carried.
    # v100 RE-QUOTED AT 10 NOV, AFTER THE CPI, two days before the 9 Nov read's five-day limit: the
    # tool no longer prices a hold. Investing.com: "no longer pricing in the possibility of a December
    # hold", 88.8% for a quarter-point and 11.2% for a half; Bloomingbit: "unchanged 0%"; Reuters: a
    # quarter-point "fully priced"; and the Manila Times on 11 Nov, a "112-percent chance" of a
    # quarter-point. A hike by the meeting is carried at 100; the quarter/half split is not (the
    # half-point reads below, Investing.com's 11.2% added). The 84.4%, 96.3% and 99% reads of 10 Nov
    # were taken after Waller spoke and before the CPI.
    "fed_50bp_odds_dec_10nov": [11.0, 11.2, 11.7, 13.6, 14.0, 15.3],
    "fed_waller_core_trigger": 0.3,   # the monthly core CPI at which Waller would consider a half-point
    # v104 RE-QUOTED AT 13 NOV, the 10 Nov read's limit being 15 Nov: still no hold priced. Stocktwits
    # (Benzinga's weekend read, after Friday's close): 88.5% for a quarter-point and 11.5% for a half
    # at the 8-9 Dec meeting; KuCoin's 12 Nov read: "100% implied probability of a rate hike"; a
    # 16 Nov read has 95% and 5%. A hike by the meeting is carried at 100; the split is not.
    # v113 RE-QUOTED AT 16 NOV: the Motley Fool's 16 Nov read of the tool, "a 100% chance of a Fed rate hike
    # in December"; Jin10's 17 Nov read (via TechFlow), 95.7% for a quarter-point and 4.3% for a half - a hike
    # by the meeting at 100 again. TheStreet's "roughly 93%" is the quarter-point share alone.
    # v117 RE-QUOTED AT 19 NOV, after the FOMC minutes and Governor Waller's 19 Nov remarks: Seoul Economic
    # Daily's 19 Nov read, 95.7% for a quarter-point and 4.3% for a half; its 20 Nov read, after Waller, 90.0%
    # and 10.0%; another Thursday read, 90.7% and 9.3% (Trading and Investment News) - a hike by the meeting at
    # 100 in every read; the half-point between 4.3% and 10% by read and hour, the split not carried.
    "fed_50bp_odds_dec_19nov": [4.3, 9.3, 10.0],
    # v135 RE-QUOTED AT 25 NOV, 19 Nov's read having reached its five-day limit: MarketSpeaker's 25 Nov snapshot, "December
    # Fed Hike Odds Near 98%", 97.8% for a quarter-point and 2.2% for a hold; PANews, 97.8% with October's PCE. The first
    # read since the minutes to put weight on a hold.
    # v136 RE-QUOTED AT 27 NOV: 98.9% for a quarter-point (Longbridge; MarketIntelLabs' explainer, 98.9% on 27 Nov against
    # 97.0% in its 25 Nov column).
    # v137 RE-QUOTED AT 30 NOV, the 27 Nov read two days from its limit: a hike by the meeting at 100, a hold at 0, in two
    # reads that split it differently - Jin10's (via Binance Square and FX Broker Trust's 1 Dec breakfast), 94.1% a
    # quarter-point and 5.9% a half; MarketIntelLabs' 30 Nov snapshot, 95.8% and 4.2%. The split is not carried.
    # v140 RE-QUOTED AT 2 DEC, after November's ADP count: a hike by the meeting at 100 again, in two reads - CNBC's, 91.5% a
    # quarter-point and 8.5% a half; Squawk News', 100% with about 8% on a half. Jin10's pre-ADP read (via Binance Square),
    # 91.2% a quarter-point, gives no half. The split is not carried.
    # v145 RE-QUOTED AT 4 DEC, after November's payrolls: a hike by the meeting at 100, a hold at 0, in two reads that split
    # it differently - Bloomingbit's and Trading and Investment News', 92.6% a quarter-point and 7.4% a half; AOL's, 88% and
    # 13%, "essentially unchanged" from before the release. The split is a range.
    "fed_hike_odds_dec": 100.0,   # a hike by the 9 Dec meeting (FedWatch); printed "100.0%", as the tool shows it, so it cannot be mistaken for 19 Nov's "100%"
    "fed_hike_odds_dec_date": "2026-12-04",
    "fed_50bp_odds_dec_4dec": [7.4, 13.0],
    # v133: 23 Nov reads disagree - Gate (CME FedWatch) 91.4% a quarter-point, 8.6% a hold; CNBC "roughly 98%". 19 Nov held.
    "fed_hike_odds_dec_disputed_23nov": [91.4, 98.0],
    # v135: other 25 Nov reads, not carried: 96.4% (Stocktwits) and 99.8% (Longbridge; Lookonchain, before the release).
    "fed_hike_odds_dec_prev": 100.0, "fed_hike_odds_dec_prev_date": "2026-12-02",
    # The 22 Oct evening reads (TheStreet 76%, Reuters about 80%) were recorded as a range
    # in v65 and are superseded by the 23 Oct tool read.
    # A settled reading of a DECIDED meeting. Kept for the record, and registered
    # in RESOLVED_ODDS below so prose quoting it has to say which meeting and when:
    # the US regional note said "the hike is 92.0% priced" in the present tense for
    # five days after the hike had been delivered.
    "fed_hike_odds_sep_final": 92.0,
    "fed_hike_odds_sep_date": "2026-09-16",
    # SEPTEMBER PAYROLLS (BLS, 2 Oct): +29k against an 84k consensus; unemployment
    # 4.2% from 4.1%. August REVISED to +133k from +162k, July to -10k from +21k
    # (60k fewer in total). The first prints are kept, named as such.
    "us_ism_mfg_sep": 54.5, # 1 Oct
    # ISM MANUFACTURING, October (2 Nov): 55.5 from 54.5, a tenth month of expansion;
    # production 59.0, the highest since November 2021; prices 75.2, a ninth reading above
    # 70; employment 52.4 (ISM via PR Newswire; Rio Times; TD Economics). The consensus is
    # reported differently by source, so none is carried for October.
    "us_ism_mfg_oct": 55.5, "us_ism_mfg_oct_prices": 75.2,
    # v138: November (ISM, 1 Dec, 10:00 ET - after New York's 30 Nov close, the session carried): 55.4 from 55.5, against
    # 55.0 expected, an eleventh month of expansion; prices 70.2, down 5.0 (ISM's release, via PR Newswire; Advisor
    # Perspectives; StockAnalysis).
    "us_ism_mfg_nov": 55.4, "us_ism_mfg_nov_consensus": 55.0, "us_ism_mfg_nov_prices": 70.2,
    # v145: ISM SERVICES, November (ISM, 3 Dec, 10:00 ET, inside New York's 3 Dec session): 55.8 from 54.5, against 54.5
    # expected; new orders 61.9, the highest since December 2021; employment 48.9, down 2.5 and back in contraction; prices
    # 68.5, down 4.5, the first reading under 70 in five months (ISM's release, via PR Newswire; TD Economics; TMGM).
    "us_ism_svc_nov": 55.8, "us_ism_svc_nov_consensus": 54.5, "us_ism_svc_nov_orders": 61.9,
    "us_ism_svc_nov_employment": 48.9, "us_ism_svc_nov_prices": 68.5,
    # ISM SERVICES, September (5 Oct): 54.9 from 55.4, a slight miss; prices paid
    # 74.0 from 72.6, employment 50.1. Consensus is reported as 55.0 and 55.2 in
    # different places, so no consensus is carried.
    # ISM SERVICES, October (4 Nov): 54.5 from 54.9 against 54.8 expected; prices 73.0 from 74.0;
    # new orders 55.9 from 59.8 (ISM via PR Newswire; investingLive; The Private Banker). Held in
    # v92 on ISM's release alone.
    # JOLTS, September (BLS, 3 Nov): openings about 7.52m, the most since May, from an upward-revised
    # 7.19m in August; quits rate 2.1% from 1.9% (BLS "little changed at 7.5 million"; Daily
    # Economics; FatTail). FACTORY ORDERS, September (Census, 3 Nov): +1.8% against about 1.2-1.3%
    # expected, ex-transport +1.3% (Forex Factory; Daily Economics).
    # v138: JOLTS, October (BLS, 1 Dec): openings up 214k to 7.739m from a revised 7.53m, against about 7.45m expected, the
    # most since May 2024 (Reuters, via Investing.com; StockAnalysis; Breitbart).
    "us_jolts_oct_m": 7.74, 
    # ADP, October (4 Nov): private payrolls +86k against 69k in Reuters' poll, September revised
    # down to +86k (Reuters; Investing.com).
    "us_adp_oct": 86_000, "us_adp_oct_consensus": 69_000,
    # v140: ADP, November (2 Dec): 76k private jobs against 80k expected (Reuters' poll), October revised down to 67k from 86k;
    # pay for job-stayers 3.3% on the year (CNBC; Reuters, via Investing.com; IBTimes).
    "us_adp_nov": 76_000, "us_adp_nov_consensus": 80_000, "us_adp_oct_rev": 67_000,
    # v140: Korea's November CPI (Ministry of Data and Statistics, 2 Dec): 2.7% from 2.8%, under the 2.85% expected, core 2.9%
    # from 2.8% (the Korea Times; Korea JoongAng Daily; Seoul Economic Daily).
    "kr_cpi_nov": 2.7, # kr_cpi_oct (2.8) is below
    # v140: the World Bank's Philippine Economic Update (2 Dec): 2026 growth cut to 2.5% from 3.7%, 2027 to 4.6% from 5.2%
    # (BusinessWorld; Rappler; the Manila Standard).
    "wb_ph_gdp_2026": 2.5, "wb_ph_gdp_2026_oct": 3.7, 
    # Initial claims, week to 7 Nov (Labor Department, 12 Nov; Reuters, via Investing.com; FXStreet;
    # RTTNews): 200,000, up 9,000 from the week to 31 Oct, revised to 191,000 from 189,000, against
    # 195,000 expected; the four-week average unchanged at 195,250. (v102: the 31 Oct inputs RETIRED.)
    # v117: week to 14 Nov (Labor Department, 19 Nov; Reuters, via Breitbart; CTASC; FXTribune): 203,000, up
    # 1,000 from the week to 7 Nov, revised to 202,000, against 197,000 expected; continuing claims up 70,000
    # to 1.763 million in the week to 7 Nov, the most since late August.
    # v145: week to 28 Nov (Labor Department, 3 Dec; StockAnalysis; FXStreet; Reuters, via the Korea Times): 181,000, down
    # 10,000 from a revised 191,000, against 195,000 expected - the fewest since May 1969; continuing claims 1.730 million.
    "us_claims_nov28": 181_000, "us_claims_nov28_consensus": 195_000, "us_claims_low_since_year": 1969,
    # OCTOBER RETAIL SALES (Census, 17 Nov; TheStreet; BigGo Finance; Finimize): +0.2% on the month, in line,
    # after September's 0.8%; the control group +0.6% against 0.4% expected; motor vehicles -1.6%.
    "us_retail_oct": 0.2, "us_retail_oct_control": 0.6, "us_retail_oct_control_consensus": 0.4,
    # NVIDIA'S THIRD QUARTER, fiscal 2027 (17 Nov, after the close; its release and the SEC filing; Panabee;
    # StockTitan): revenue $115.8bn, up 103% on a year, against about $109bn expected; data centre $107.6bn,
    # up 110%; fourth-quarter guidance $130.0bn, plus or minus 3%, with no data-centre compute revenue from
    # China assumed. The shares fell after the results (Yahoo Finance; the Motley Fool).
    "nvda_q3_rev_bn": 115.8, "nvda_q3_rev_yoy": 103, "nvda_q3_rev_consensus_bn": 109,
    "nvda_q4_guide_bn": 130.0,
    # Michigan sentiment, October preliminary (9 Oct): 46.3 from 48.1 against 48.0
    # expected, near May's record low of 44.8; year-ahead inflation expectations
    # 4.7% from 4.6%, five-year 3.5% from 3.4%.
    # SEPTEMBER RETAIL SALES and PPI (15 Oct): sales +0.8% against 0.3% expected,
    # August revised to +1.3%; gas stations +6.4%, ex-gas only +0.2%. PPI final
    # demand +1.3% m/m - the largest since March 2022 - and 6.3% y/y, against about
    # 0.5% expected (sources differ, 0.5-0.6); core +0.5% m/m, 5.0% y/y; energy
    # goods +10.8% (CNBC, CNN, US News / Reuters).
    "us_retail_sep": 0.8,
    "us_ppi_sep_mom": 1.3, "us_ppi_sep_yoy": 6.3,
    # OCTOBER PPI (BLS, 13 Nov; Babypips; Economy.com; StockTitan): final demand +0.3% on the month,
    # against 0.4% expected, and 6.5% on the year, from 6.3% - the largest 12-month rise since November
    # 2022; core (less food, energy and trade) +0.5%; September revised to +1.4% from +1.3%; goods
    # 10.2% on the year. InflationTheGuide's "2.3%" matches nothing and is not carried.
    # JAPAN'S Q3 GDP, first estimate (Cabinet Office, 16 Nov 08:50 JST - before the cut-off): -0.1% at
    # an annual rate, about flat on the quarter, against 0.3% growth expected (Reuters' poll); private
    # consumption -0.3%, net exports -0.6 points on energy imports (Xinhua, "Japan's economy shrinks 0.1
    # pct in Q3"; AP, via MLQ). The second estimate is due 7 Dec.
    "jp_gdp_q3_saar": -0.1, 
    "us_ppi_oct_mom": 0.3, "us_ppi_oct_mom_consensus": 0.4, "us_ppi_oct_yoy": 6.5,
    "us_ppi_core_oct_mom": 0.5, "us_ppi_sep_mom_rev": 1.4,
    # FINAL, 23 Oct (the university's release; Advisor Perspectives; CollisionWeek): 48.0,
    # from 48.1 in September, revised up from the 46.3 preliminary and the lowest since May.
    # THE NOTES QUOTED THE PRELIMINARY from the final's release until v85 (runbook 122).
    # NOVEMBER'S FIRST READ (6 Nov), MISSED BY THE v94-v102 REVIEWS and found in v104: 51.0, a three-
    # month high, from 48.0, against 48.0 expected; year-ahead inflation expectations 4.3% from 4.7%
    # (investingLive, "51.0 vs 48.0 expected"; ABA Banking Journal; Advisor Perspectives). The final is
    # due 20 Nov.
    # v117: NOVEMBER'S FINAL (20 Nov): 51.5, up from the 51.0 first read and October's 48.0, against 51.6
    # expected; expectations 52.9, current conditions 49.4; still 9% below February, before the war (the
    # university's release; Bloomberg; Sinclair's report).
    "us_umich_nov": 51.5, "us_umich_nov_below_feb_pct": 9,
    "us_umich_latest_date": "2026-11-20", "us_umich_latest_final": True,    # November's final
    # FRANCE. The 10-year OAT-Bund spread reached about 140bp, last seen in the
    # euro debt crisis (Rothschild, UBS), with the 2026 deficit now expected at
    # 5.4% of GDP against a 5.0% target.
    "fr_oat_spread_bp": 140, "fr_deficit_2026": 5.4, "fr_deficit_target": 5.0,
    # 14 Oct: 135.5bp (OAT 4.81%, Bund 3.45%; Ideal Investisseur), as the Assembly
    # opened the budget on 13 Oct; Allianz Trade sees 120-150bp to year-end.
    "fr_oat_spread_14oct": 135.5,
    # US OCTOBER PAYROLLS (BLS, 6 Nov, 8:30 ET - before New York's 6 Nov open, which is not carried):
    # +165,000 against 59,000 expected (Dow Jones; LSEG 65,000), unemployment 4.1% from 4.2%,
    # average hourly earnings +0.4% on the month and 3.1% on the year (CNBC; Fox Business; Benzinga).
    # September as first reported (BLS, 2 Oct: CNBC; the Washington Post), the print the 3 Oct cut rested
    # on; Fox Business has it revised up by 31,000 in the October report.
    "us_payrolls_sep": 29_000,
    "us_payrolls_oct": 165_000, "us_payrolls_oct_consensus": 59_000,
    # v145: US NOVEMBER PAYROLLS (BLS, 4 Dec, 8:30 ET - before New York's 4 Dec open; the 3 Dec session is the one carried):
    # -6,000 against 80,000 to 86,000 expected (Unusual Whales; CNBC, Dow Jones), the BLS calling it little changed;
    # September revised to +3,000 (from 60,000 in the October report) and October to +144,000 (from 165,000), together
    # 78,000 lower, the three-month average about 47,000; unemployment 4.0% from 4.1% as the labour force shrank by
    # 178,000; average hourly earnings +0.2% on the month and 3.0% on the year (the BLS's release; CNBC; Babypips;
    # Morningstar; StockTitan).
    "us_payrolls_nov": -6_000, "us_payrolls_nov_consensus_range": [80_000, 86_000],
    "us_payrolls_oct_rev": 144_000, "us_payrolls_sep_rev": 3_000, "us_payrolls_rev_2m": -78_000,
    "us_ahe_nov_yoy": 3.0,
    "us_unemployment": 4.0, "us_unemployment_oct": 4.1,
    # S&P Global flash PMI, September 2026 (released 23 Sep), vs the August finals.
    # The headline Manufacturing PMI, 57.0 from 53.9 (a 52-month high). The first
    # pass carried 56.7 from 53.1 under this name - that is the Manufacturing
    # OUTPUT index, a different series in the same release.
    "ecb_depo": 2.50,          # HIKED 10 Sep 2026 (+25bp); MRO 2.65, MLF 2.90, effective 16 Sep
    # HELD 29 Oct (the ECB's statement; Euronews): all three rates unchanged, no commitment
    # on the path; Lagarde announced she will step down early, in February.
    "ecb_oct_decision_date": "2026-10-29",
    # FINAL, 17 Sep: 3.2%, revised down from the 3.3% flash of 1 Sep that this
    # model carried for three weeks. Energy 14.3% y/y, contributing +1.29pp. The
    # note's "excluding energy was 2.2%" had no input behind it - it traced only
    # because an unrelated 2.2 (SK Hynix -2.2%) sat elsewhere in the prose - and
    # is replaced by the energy contribution Eurostat actually publishes.
    # SEPTEMBER FLASH (Eurostat, 2 Oct): 3.8% against 3.6% expected, the highest
    # since 2023; energy 18.8% from 14.3%, services 3.2% from 3.0%. A flash, so it
    # is named as one until the 16 Oct final.
    "ea_hicp_sep_final": 3.8, # Eurostat, 16 Oct: final = flash
    # v140: Eurostat's November flash (1 Dec): 3.7% from 4.0% in October, under the 3.9% expected; core 2.4% from 2.6%,
    # energy 18.1% from 21.0%, services 3.1% from 3.3% (Eurostat; FourWeekMBA; MLQ). MISSED until v140: v120-v138 printed
    # September's 3.8% as the latest, October's 4.0% never carried and November's flash missed by v138.
    "ea_hicp_nov_flash": 3.7, "ea_core_nov_flash": 2.4, "ea_energy_nov_flash": 18.1, "ea_hicp_nov_consensus": 3.9,
    "ea_hicp_oct": 4.0, "ea_core_oct": 2.6, "ea_energy_oct": 21.0,
    # EURO AREA COMPOSITE PMI, October final (HCOB/S&P Global, 4 Nov): 51.7 from 53.1, a four-month
    # low, under the 51.9 flash; services 51.4 from 53.0; France 46.6 (Reuters via Investing.com;
    # Trading and Investment News).
    "ea_pmi_comp_oct": 51.7, "ea_pmi_comp_sep": 53.1, "ea_pmi_comp_oct_flash": 51.9,
    # Services, final (4 Nov): 51.4, revised down from a 51.7 flash (FX.co; Trading and
    # Investment News; investingLive had the flash).
    "ea_pmi_svc_oct": 51.4, "ea_pmi_svc_oct_flash": 51.7,
    # v138: NOVEMBER'S FLASH (HCOB, 23 Nov - not added until now): composite 51.7, unchanged; services 51.2 against 51.8
    # expected (investingLive; FX.co; Spazio Crypto). Manufacturing 52.9 flash, confirmed at 53.0 on 1 Dec from 52.7, a
    # 54-month high (IndexBox; InstaForex).
    "ea_pmi_comp_nov_flash": 51.7, "ea_pmi_svc_nov_flash": 51.2, 
    # v143: the euro area's November finals (S&P Global/HCOB, 3 Dec): composite 51.9, above its 51.7 flash and October's 51.7;
    # services 51.4, above a 51.2 flash and level with October; new business about flat and services staffing cut at the
    # fastest pace in nearly six years (Reuters, via KFGO; PIQ Markets; MLQ; FX.co).
    "ea_pmi_comp_nov": 51.9, "ea_pmi_svc_nov": 51.4,
    "ea_pmi_mfg_nov": 53.0, 
    # v95: September retail volumes, Eurostat's 6 Nov release (10:00 UTC, before v94's run, which
    # missed it): -0.7% on the month against -0.1% expected, +0.4% on the year, August revised to
    # +0.4% (Eurostat; Sharecast; Trading Economics).
    "ea_retail_sep_mom": -0.7, "ea_retail_sep_consensus": -0.1,
    # BANK OF JAPAN - hiked 18 Sep, and the yen FELL. This matters to the Asia
    # sleeve in the opposite direction to the obvious one: a hike that weakens the
    # currency is the market saying the cycle is nearly done, not that carry has
    # improved. Three months from the previous move against six before it, so the
    # pace quickened even as the board split.
    "boj_rate": 1.25,          # 18 Sep, +25bp - highest since 1995
    # HELD 30 Oct at 1.25%, 8-1, Takata for 1.5%, the board saying its 2% target is met and
    # flagging a hike as soon as December (FXStreet / ING; Maaal).
    "boj_oct_decision_date": "2026-10-30",
    "boj_oct_vote_hold": 8, "boj_oct_vote_hike": 1, 
    # BoJ Tankan, Q3 (1 Oct): large manufacturers +24 from +22 (25 expected), a
    # sixth straight rise and the highest in eight years, on AI-related demand.
    # CHINA Q3 (NBS, 19 Oct): GDP +4.5% y/y against 4.4% expected (Reuters poll),
    # up from 4.3% in Q2, +1.2% q/q - the bottom of the 4.5-5% target. Exports did
    # the work; September retail sales rose only 1.1% and property and fixed-asset
    # investment fell (Reuters via US News, China Daily, Anadolu).
    "china_gdp_q3": 4.5, "china_gdp_q3_consensus": 4.4,
    # CHINA'S OFFICIAL PMIs, October (NBS, 31 Oct; Reuters via Nikkei Asia and Al Arabiya;
    # Channel NewsAsia): manufacturing 49.3 from 50.1, a third contraction in four months,
    # as export orders and holiday spending faded; non-manufacturing 49.7 from 50.2. The
    # forecast is reported as 50.0 and as 49.9, so none is carried.
    "china_pmi_oct": 49.3, "china_pmi_sep": 50.1, 
    # v137: China's official November PMIs (NBS, 30 Nov): manufacturing 49.4 from 49.3, in line, still under 50;
    # non-manufacturing flat at 49.7 (PIQ Markets; QNC News; Qazinform).
    "china_pmi_nov": 49.4, 
    # v137: Korea's November exports (trade ministry, 1 Dec): $121.64bn, a record, up 100.2% on the year; chips up 264.9% to
    # $62.98bn, more than half the total for the first time (CNBC; Seoul Economic Daily; StockAnalysis).
    "kr_exports_nov_bn": 121.64, "kr_chip_exports_nov_yoy": 264.9,
    # v137: the S&P Global Philippines manufacturing PMI, November: 48.4 from 49.1, a third month in contraction
    # (BusinessWorld; GMA).
    "ph_pmi_nov": 48.4, "ph_pmi_oct": 49.1,
    # CHINA'S PRIVATE SERVICES PMI, October (RatingDog/S&P Global, 4 Nov): 50.8 from 51.6, the
    # weakest since July; composite 52.0 from 52.4 (FXStreet; investingLive; Reuters via Yahoo).
    "china_svc_pmi_oct": 50.8, 
    # v143: China's private services PMI, November (RatingDog/S&P Global, 3 Dec): 51.4 from 50.8, against 50.6 expected; the
    # composite 52.3; staffing fell for the first time since April and confidence hit a four-month low (Reuters, via WHTC;
    # PIQ Markets).
    "china_svc_pmi_nov": 51.4, 
    # v143: Japan's services PMI, November final (S&P Global, 3 Dec): 50.9 from 51.7, a six-month low, above its 50.5 flash;
    # the composite 51.7 from 52.1; firms' optimism the lowest since August 2020 (Reuters, via Investing.com; PIQ Markets;
    # Trading Economics).
    "jp_svc_pmi_nov": 50.9, "jp_svc_pmi_oct": 51.7,
    # v98: CHINA'S OCTOBER PRICES (NBS, 9 Nov): CPI +0.7% on the year from 0.9%, against 0.8%
    # expected; PPI +5.7% from 5.0%, against 5.3% expected, the fastest since June 2022, on energy
    # and AI-related electronics (Xinhua; SCMP; AFP, via the Manila Times).
    "china_cpi_oct": 0.7, "china_cpi_sep": 0.9, "china_cpi_oct_consensus": 0.8,
    "china_ppi_oct": 5.7, "china_ppi_sep": 5.0, "china_ppi_oct_consensus": 5.3,
    # Japan's corporate goods prices, October (BoJ, 12 Nov 08:50 JST - 11 Nov 23:50 UTC; Reuters, via
    # Yahoo Finance; investingLive; News On Japan): 7.1% on the year from 6.8%, against 6.5% expected,
    # +0.7% on the month; import prices in yen +24.8%.
    "jp_cgpi_oct": 7.1, "jp_cgpi_sep": 6.8, "jp_cgpi_oct_consensus": 6.5,
    # CHINA'S OCTOBER TRADE (customs, 10 Nov, 03:00 UTC, inside this review's cut-off): exports
    # +35.2% on the year against 33.5% expected, imports +41.6% from 31.0%, the surplus down to
    # $105.3bn from $133.53bn (CNBC; SCMP; investingLive).
    # v110: October activity, released 16 Nov - every measure under forecast (CNBC; Investing.com; Quartz;
    # investingLive): retail sales +0.4% on the year (0.8% expected; 1.1% in September), industrial output +4.8%
    # (5.3%; 5.5%), fixed-asset investment -8.1% for January-October (-7.0% expected; -7.2% to September).
    # KOREA'S CPI, October (3 Nov): 2.8% from 2.9%, core 2.8%; petroleum products +14.9% on a year,
    # held down about 0.8 points by the fuel-price ceiling (Korea JoongAng Daily; The Herald
    # Business; Xinhua; Reuters via TradingView, poll 2.85%).
    "kr_cpi_oct": 2.8, "kr_cpi_sep": 2.9,
    # 22 OCT, BSP DECIDED (BusinessWorld, Rappler, Tribune, astig.ph): the Monetary
    # Board raised the target RRP rate 50bp to 5.50%, its fourth straight hike and
    # the first half-point since February 2023, where 20 of 22 analysts in
    # BusinessWorld's poll had expected 25bp; the overnight deposit and lending rates
    # rose to 5.00% and 6.00%. Governor Remolona: "We're not hiking the policy rate to
    # defend the peso"; more is possible at the 17 Dec meeting. H1 GDP growth was 2.6%.
    "bsp_rrp": 5.50, "bsp_hike_bp": 50,
    "bsp_decision_date": "2026-10-22", "bsp_next_meeting": "2026-12-17",
    # PSA REVISED Q2 to 2.4% from 2.3% (BusinessWorld; BusinessMirror, 6 Nov); Q1 2.8%. The third
    # quarter is due 9 Nov; BusinessWorld's poll of 16 economists has a 2.7% median.
    "ph_gdp_q3_poll": 2.7,
    # v98: THIRD QUARTER, PSA, 9 Nov: 2.1% on the year, under every forecast and, the pandemic
    # apart, the slowest since the fourth quarter of 2009; 0.1% on the quarter; 2.5% over nine
    # months against a 3.5-4.5% target; farm output down 4.8% (PSA; BusinessWorld; Rappler;
    # Manila Bulletin; BusinessMirror).
    "ph_gdp_q3": 2.1, "ph_gdp_9m": 2.5,
    "ph_gdp_target_lo": 3.5, "ph_gdp_target_hi": 4.5,   # the government's 2026 growth target
    # BANK OF KOREA held its base rate at 3.00% on 22 Oct, pausing its tightening
    # (Aju Press, TradingKey).
    # v136: RAISED 25bp to 3.25% on 26 Nov, 5-2 (Hwang Kun-il and Lee Soo-hyung for a hold), its highest since November
    # 2024, as 32 of 34 analysts expected; 2026 growth forecast 3.9% from 3.3%, 2027 4.1% from 2.9% (Korea JoongAng Daily;
    # Reuters, via AOL; Central Banking; MLQ). NewsLantern's "held at 3%" is not carried.
    "bok_rate": 3.25, "bok_rate_prev": 3.00, 
    # v136: Philippine November inflation is due on 4 Dec (the PSA's 2026 calendar; Philstar, 29 Nov), BSP seeing 7.2-8.2%
    # (Philstar; Astig.ph). US November CPI is due on 10 Dec at 8:30 ET (the BLS schedule, via FedRateCalc and ChartWatch).
    "bsp_nov_cpi_fcst_lo": 7.2, "bsp_nov_cpi_fcst_hi": 8.2,
    # The headline decelerated for a fourth month, but the largest single food
    # component went the other way and hard. The peso sleeve's real-carry argument
    # rests on a FIFTH deceleration; a staple re-accelerating 2.3pp in one month is
    # the most concrete thing working against it, and the note had only the oil
    # price to point at.
    # BSP's month-ahead range for SEPTEMBER (30 Sep): 6.4-7.4%, from August's 6.1%
    # - weather-hit food, pump prices and the weaker peso. A FORECAST; the PSA
    # print is due 6 Oct, and nothing is scored on it before then.
    # PH SEPTEMBER CPI (PSA, 6 Oct): 7.2%, inside BSP's range and above a 6.7%
    # poll median - matching April's 7.2%, the three-year high. Core 4.7% from
    # 4.1%, the highest since October 2023. Food 6.7% from 4.6%, transport 14.6%
    # from 13.5%, housing and utilities 8.4% from 7.9%; the bottom 30% of
    # households saw 9.0%.
    "ph_cpi_sep": 7.2,
    # BSP's month-ahead range for October (30 Oct): 7.1-8.1% (BusinessWorld; Tribune; GMA;
    # BusinessMirror). PSA publishes on 5 Nov.
    # PH OCTOBER CPI (PSA, 5 Nov): 7.8% from 7.2%, the fastest since February 2023 and inside BSP's
    # 7.1-8.1% range; core 5.4% from 4.8% (PSA; Philstar; PTV; Trading Economics). Transport
    # 20.1% from 14.6%; food 6.4% from 6.8%. PSA's September core is 4.8% where its first
    # release had 4.7% (ph_core_cpi_sep, carried as published then).
    "ph_cpi_oct": 7.8, "ph_cpi_oct_transport": 20.1,
    # v145: PH NOVEMBER CPI (PSA, 4 Dec, 9:00 PHT - 01:00 UTC, before Manila's 4 Dec session): 7.4% from 7.8%, inside BSP's
    # 7.2-8.2% range and under the 7.6% a Manila Times poll expected; core 5.4%, unchanged; transport 16.1% from 20.1%,
    # 65.7% of the slowdown; January-November 5.8% (PSA; Philstar; the Tribune; the Manila Times; Rappler).
    "ph_cpi_nov": 7.4, "ph_core_cpi_nov": 5.4, "ph_cpi_nov_transport": 16.1, "ph_cpi_nov_poll": 7.6,
    # The peso came OFF its record and this model did not notice for five days.
    # Until 2026-09-19 it carried the 11 Sep close of 62.68 and described it as
    # "another record low"; by then 62.86 (14 Sep) was the record and the peso had
    # recovered to 62.749. Spot and the record are separate inputs now, because
    # conflating a dated record with a moving level is what produced the error:
    # the record only ever moves one way, spot does not.
    # Trade date is checked against publication date - a wire story dated the 15th
    # reports the 14th's close.
    # 21 Sep's "HELD" placeholder is now resolved: the 22 Sep figure that had been
    # missing turned up in a 23 Sep recap - the peso APPRECIATED 5.5 centavos to
    # 62.725 on the 22nd on US-Iran talk optimism (BusinessWorld), which is what
    # the discarded "62.625" should have looked like and did not - a weakening
    # claim on a session that strengthened. 23 Sep: flat, "matched its previous
    # session's close" - two independent radar.ph/Manila Times pieces agree.
    # 25 Sep: +27 centavos to 62.465 from 62.735, the first gain in two sessions
    # (radar.ph). Chains exactly: 62.735 - 0.270 = 62.465.
    # THE 24 SEP PRIOR WAS MISDATED. The last review carried 62.725 as the 23 Sep
    # close and called the 24th "a centavo weaker after a flat 23rd". BusinessWorld's
    # own sequence is 62.78 (21 Sep) -> 62.725 (22nd, +5.5 centavos) -> 62.585 (23rd,
    # a two-week high, +14 centavos) -> 62.735 (24th, -15 centavos); its 24 Sep
    # story says so in terms ("fell by 15 centavos ... from Wednesday's two-week high
    # of P62.585"). 62.725 was TUESDAY's close. The Manila Times called the 23rd
    # "flat", which is the reading the last review took; BusinessWorld and radar.ph
    # chain through all four sessions and it does not, so 62.585 is carried.
    # 28 Sep: "weakened by eight centavos to close at P62.545 ... from P62.465 on
    # Friday" (BAP data via Tribune / headtopics); 62.465 + 0.080 = 62.545.
    # 29 Sep 62.565 (+2 centavos), 30 Sep 62.64 (+7.5), 1 Oct 62.775 (+13.5, a
    # fourth straight loss), 2 Oct 62.535 (-24, "snapping its four-session losing
    # streak") - radar.ph each day; every step chains to the half-centavo.
    # 5 Oct 62.621 (+8.6 centavos, radar.ph); 6 Oct "slid by 15 centavos to end at
    # P62.771 ... from its P62.621 finish on Monday" (BusinessWorld, BAP data).
    # One 6 Oct report repeated Monday's 62.621 as Tuesday's close; BusinessWorld's
    # chain settles it.
    # 7 Oct 62.75 (Tribune, "settled at P62.750"); 8 Oct "slid by 15 centavos to
    # end at P62.90 ... a new record-low finish, eclipsing the P62.86 logged on
    # Sept. 14" (BusinessWorld, BAP data; radar.ph the same); 9 Oct 62.801
    # (radar.ph, "a 10-centavo gain" - 9.9 centavos to the tenth). BusinessWorld:
    # the 15 Sep intraday 62.925 is still the weakest the peso has traded.
    # 13 Oct 62.80; 14 Oct "7 centavos weaker" at 62.87 (BusinessWorld, BAP data;
    # radar.ph 62.870); 15 Oct 63.06, the first close past 63 and a record, after
    # an intraday low of 63.15 (Manila Bulletin, Tribune, BusinessWorld).
    # 16 Oct 62.985, a 7.5-centavo rebound, after an intraday 63.23 - the weakest
    # print on record (Manila Times, radar.ph).
    # 19 Oct 63.09, 10.5 centavos weaker and a record close, past the 63.06 of the
    # 15th, on the hot US inflation data (Tribune, radar.ph, astig.ph). 20 Oct
    # 63.09 again, unchanged - a record close for a second day - after trading
    # 62.98-63.11 (Manila Times).
    # 21 Oct 63.361, 27.1 centavos (0.43%) weaker - a record close - after an
    # intraday 63.373, the weakest print on record, on dollar strength and oil
    # (Tribune, radar.ph). 63.09 + 0.271 = 63.361.
    # 22 Oct 63.52, 15.9 centavos weaker - a record close for a fourth straight
    # session - after opening at 63.31 and trading 63.30-63.545, on the BSP's 50bp
    # hike and Gulf risk (BusinessWorld, Manila Bulletin, Manila Times).
    # 63.361 + 0.159 = 63.52.
    # 23 Oct 63.615, 9.5 centavos weaker, another record close, after opening at 63.35
    # and touching 63.62 - the weakest print on record (Manila Times; Filipino Times,
    # citing BAP data). 63.52 + 0.095 = 63.615. Remolona the same day: the hike was not
    # to defend the peso; BSP intervenes a little, to limit inflationary swings (Tribune).
    # 26 Oct 63.95, 33.5 centavos weaker, a record close, after opening at 63.535;
    # weighted average 63.859 (BusinessWorld, Philstar, Manila Bulletin, BAP data) on
    # oil and the Gulf. 63.615 + 0.335 = 63.95.
    # 27 Oct 64.17, 22 centavos weaker - the first close past 64, a record for a sixth
    # straight session - after opening at 63.95 and touching 64.20 (Rappler, BAP data;
    # the Manila Times has the range 63.90-64.20). 63.95 + 0.22 = 64.17. Remolona: BSP
    # will not defend a level and intervenes only to cushion excessive moves (Rappler).
    # 28 Oct 64.025, 14.5 centavos STRONGER, ending the run of record closes, after
    # opening at 64.08 and trading to 63.94 (Philstar; Tribune, BAP data). 64.17 - 0.145
    # = 64.025. A Manila Bulletin figure of 63.92 for the 27th (via astig.ph) is against
    # Philstar, Inquirer, Bombo Radyo and Tribune's chain, and is not carried.
    # 29 Oct 63.85, 17.5 centavos stronger, after opening at 63.88 and trading 63.80-63.91,
    # on the President's reassurance, the Fed's hold and cheaper oil (BusinessWorld, BAP
    # data; GMA; Philstar). 64.025 - 0.175 = 63.85. Friday's 63.74 is in one aggregator only.
    # 30 Oct 63.74, 11 centavos stronger, a third straight gain from the 27 Oct record, after
    # opening at 63.67 and trading 63.61-63.77 (Tribune, BAP data; Philstar). 63.85 - 0.11 =
    # 63.74. Held in v84 while only an aggregator had it.
    # 3 Nov, held in v88 on one source: 63.47, 27 centavos stronger after the All Souls' Day
    # holiday, on Middle East peace hopes (GMA, BAP data; BusinessWorld, "Peso climbs on ME
    # peace hopes"). 63.74 - 0.27 = 63.47. GMA calls it a third straight gain; on this series'
    # closes it is the fourth (28, 29 and 30 Oct were gains too), so no streak is quoted.
    # 4 Nov HELD (v92) on one source: BusinessWorld, on BAP data, has 63.535, 6.5 centavos weaker
    # before October's CPI, on $1.32bn traded; Trading Economics has the rate falling to 63.48.
    # 63.47 + 0.065 = 63.535 chains, but one source is not two, and the two prints differ.
    # 4 Nov ROLLED in v93: 63.535, 6.5 centavos weaker before October's CPI, on $1.32bn traded
    # (BusinessWorld, BAP data; GMA, "shed 6.5 centavos to close at P63.535:$1"). 63.47 + 0.065
    # = 63.535. Trading Economics' 63.48 is a session quote.
    # 5 Nov ROLLED in v94: 62.97, 56.5 centavos stronger, as the dollar fell after the vote and
    # oil eased (BusinessWorld, BAP data, "Peso returns to P62 level"; the Manila Times; Philstar;
    # Manila Bulletin). 63.535 - 0.565 = 62.97. Trading Economics' 62.991 is a session quote.
    # 6 Nov NOT ROLLED: the Manila Times' 63.055 (8.5 centavos weaker) is in one source.
    # v95: 63.055 confirmed (the Manila Times; the Tribune), 8.5 centavos weaker; a Tribune
    # sidebar's 62.75 matches neither and is not carried.
    # 9 Nov ROLLED in v98: 63.31, 25.5 centavos weaker, on the dollar's strength and the
    # third-quarter GDP miss (BusinessWorld, BAP data, "Peso weakens sharply"; Malaya, "Peso
    # weakens to 63.31 per dollar on soft GDP"; PNA). 63.055 + 0.255 = 63.31.
    # 10 Nov: 62.91, 40 centavos stronger, as oil fell (BusinessWorld, BAP data, "Peso jumps to P62
    # level as oil prices go down"; a second report, "Peso claws back P62-to-$1 level on lower oil
    # prices", via Headtopics). 63.31 - 0.40 = 62.91. Trading Economics' 62.95 is a session quote.
    # 11 Nov: 63.25, 34 centavos weaker, after the hot US CPI raised the odds of more Fed hikes (the
    # Manila Times, "Peso, PSEi weaken"; the Daily Tribune; Headtopics). 62.91 + 0.34 = 63.25.
    # 12 Nov (v102): 63.70, 45 centavos weaker, a second day down, on dollar demand, oil and the Fed
    # (the Daily Tribune, "Nvidia turmoil weighs on PSEi; peso weakens"; the Inquirer). 63.25 + 0.45 =
    # 63.70. The Inquirer's "weakest on record" is not carried: the 27 Oct close of 64.17 is weaker.
    # 13 Nov NOT ROLLED (v104): the Daily Tribune has 63.72 and the Manila Times 63.68 ("the dollar
    # traded at"); no two agree, so 12 Nov's close is kept (usdphp_disputed_13nov). BSP's reference
    # rate was 63.559.
    # 13 Nov SETTLED in v110 at 63.72: BusinessWorld (BAP data, 16 Nov) gives "its P63.72 finish on
    # Friday", agreeing with the Tribune; the Manila Times' 63.68 is recorded. 63.70 + 0.02 = 63.72.
    # 16 Nov (v110): 63.94, 22 centavos weaker, its weakest close in more than two weeks, on the strong
    # dollar, US rate-hike bets and oil (BusinessWorld, BAP data, "Peso slides as strong dollar weighs";
    # the Manila Times, "PSEi plunges to 6-year low; peso nears P64:$1"). 63.72 + 0.22 = 63.94.
    # v117: 17 Nov 63.67, 27 centavos stronger (BusinessWorld, BAP data; the Manila Times' 18 Nov report, "from
    # Tuesday's P63.67") - held in v115 on one source, now in two. 63.94 - 0.27 = 63.67. 18 Nov 63.71, 4 centavos
    # weaker (the Manila Times, "Peso weakens slightly against dollar"; BusinessWorld). 19 Nov 63.665, 4.5
    # centavos stronger (the Manila Times, "PSEi sinks to 6.5-year low; peso strengthens"; the Tribune's 20 Nov
    # report, "from P63.665"). 20 Nov 63.81, 14.5 centavos weaker, after opening at 63.77 and trading
    # 63.745-63.92, the weighted average 63.852 (the Manila Times, "Peso weakens to P63.81 against US dollar";
    # the Tribune, BAP data). 63.665 + 0.145 = 63.81. BSP's reference rate (63.696) is another measure.
    "usdphp_disputed_13nov": [63.68, 63.72],
    # v132: 23 Nov P63.845, 3.5 centavos weaker, now in two reports (BusinessWorld, "Peso slips as volume thins before US
    # data"; the Manila Times, "Peso down; PSEi climbs", 24 Nov). 63.81 + 0.035 = 63.845. CARRIED (held in v124 on one).
    # v135: 24 Nov P63.775, 7 centavos stronger (the Manila Times, "Peso closes higher; PSEi extends rebound"; BusinessWorld's
    # 25 Nov report, "from its P63.775 finish on Tuesday"). 63.845 - 0.07 = 63.775. 25 Nov P63.675, 10 centavos stronger, on
    # lower crude prices and bets on a BSP hike in December (BusinessWorld, "Peso strengthens before US PCE, GDP data", citing
    # BAP; the Manila Times, "Peso gains, closes at P63.675 to $1"; GMA). 63.775 - 0.10 = 63.675. BSP's weighted average
    # (63.782) is another measure.
    # v136: 26 Nov P63.72, 4.5 centavos weaker, on hawkish Fed bets and the Gulf (BusinessWorld, "Peso down on hawkish Fed
    # bets, Middle East jitters"; the Manila Times, "Peso, PSEi weakens"). 27 Nov P63.73, a centavo weaker, opening at
    # 63.69 and trading 63.69-63.74 (the Manila Times, "Peso weakens slightly to P63.73"; GMA; the Tribune).
    # v137: HELD at 27 Nov. Manila was shut on 30 Nov; 1 Dec's close, P63.79, 6 centavos weaker on the factory PMI, is in one
    # report (GMA, on BAP data; Headtopics is a copy), and Trading Economics' 63.766 is a live quote - not carried.
    # v140: 1 Dec P63.79, 6 centavos weaker, a third straight fall, on the factory PMI and a firm dollar (Malaya Business
    # Insight, citing BAP; BusinessWorld, "Peso nears P64 level"; GMA) - now in two sources. 2 Dec P63.93, 14 centavos weaker,
    # opening at 63.85 and trading 63.83-63.96, on US yields and Fed hike bets and the World Bank's growth cut (GMA, "Peso
    # weakens to near P64"; the Manila Times, "Peso weakens further"). 63.73 + 0.06 = 63.79; 63.79 + 0.14 = 63.93. Trading
    # Economics' 63.965 is a live quote.
    # v143: 3 Dec P64.148, 21.8 centavos weaker, a fifth straight fall and its weakest close since the record 64.17 of 27 Oct,
    # as the dollar rose to a 21-month high on bets on more Fed hikes (the Inquirer, "Peso falls to weakest close in over a
    # month as dollar rallies"; GMA, "Peso dives to P64.148:$1"). 63.93 + 0.218 = 64.148.
    # v145: 4 Dec P64.055, 9.3 centavos stronger, ending five straight falls, trading 63.97-64.13, on softer oil and the slower
    # November inflation (Malaya Business Insight, on BAP data; GMA, "Peso inches up to P64.055:$1"; the Manila Times).
    # 64.148 - 0.093 = 64.055.
    "usdphp": 64.055,          # 4 Dec
    "usdphp_date": "2026-12-04",
    "usdphp_prev": 64.148,     # 3 Dec close
    "usdphp_4dec_range": [63.97, 64.13],
    "usdphp_prev_date": "2026-12-03",
    "usdphp_chg": -0.093,
    "usdphp_record": 64.17,        # 27 Oct close - the weakest close on record
    "usdphp_record_date": "2026-10-27",
    # The weakest print on record is the 27 Oct intraday 64.20 (Rappler; the Manila
    # Times' range tops at the same 64.2).
    # 24, not 23. BusinessWorld counted 62.625 (8 Sep) as the 23rd record of 2026
    # and 62.68 (11 Sep) as the 24th; this model had the count attached to the
    # level below it from launch until 2026-09-19. It is carried as-of the 11 Sep
    # print because that is the last record published with a running YTD count.
    # 62.86 is at least one more, but no source states its ordinal and an ordinal
    # cannot be derived from a price, so it is not asserted. The 22 Oct close is
    # BusinessWorld's 35th record of the year and GMA's 30th; the two disagree, so
    # neither replaces the 11 Sep count. (26 Oct: Philstar's "37th", which chains with
    # BusinessWorld's count, still against GMA's - not carried.)
    "usdphp_2025_close": 58.79,    # 29 Dec 2025 - the YTD base, move DERIVED below
    # 25 Sep: +95.95 (+1.67%), the first gain after a run of losses that took the
    # index to a 10-month low on the 24th. 5730.02 + 95.95 = 5825.97 exactly.
    # 28 Sep: -37.10 (-0.64%) to 5788.87 (Tribune); 5825.97 - 37.10 = 5788.87.
    # 29 Sep 5738.40 (-50.47), 30 Sep 5679.48 (-58.92), 1 Oct 5629.47 (-50.01, a
    # 2026 low), 2 Oct 5629.03 (-0.44, -0.01%), a fifth straight loss (radar.ph).
    # 5 Oct +114.18 (+2.03%) to 5743.21, snapping a five-session slide; 6 Oct
    # -66.09 (-1.15%) to 5677.12 as September inflation surprised (Inquirer).
    # 7 Oct +59.57 (+1.05%) to 5736.69 (Tribune); 8 Oct -126.30 (-2.20%) to
    # 5610.39, a new 2026 low, on the record-low peso and oil (radar.ph, Manila
    # Bulletin); 9 Oct +90.60 (+1.61%) to 5700.99 (radar.ph, InsiderPH, Yahoo).
    # 13 Oct 5701.54; 14 Oct -84.31 (-1.48%) to 5617.23 (BusinessWorld); 15 Oct
    # +45.94 (+0.82%) to 5663.17 on bargain hunting (Manila Bulletin, Inquirer).
    # 16 Oct +119.53 (+2.11%) to 5782.70 on an MSCI warning on Indonesia and lower
    # yields (Manila Bulletin; Manila Times has +119.47, which misses 5663.17).
    # 19 Oct +15.20 (+0.26%) to 5797.90, a third straight gain, after an intraday
    # 5830.19 (Tribune; one report +14.98, which misses 5782.70). 20 Oct +8.27
    # (+0.14%) to 5806.17 as investors waited on the BSP (Inquirer, Manila Times).
    # 21 Oct +15.34 (+0.26%) to 5821.51, a fifth straight gain, on foreign buying
    # (Tribune, radar.ph, BusinessWorld). A Manila Times page dated the 21st carries
    # the 20th's 5806.17.
    # 22 Oct -41.78 (-0.72%) to 5779.73, ending the five-session rally on profit-
    # taking before the BSP decision (Inquirer; Investing.com range 5743.29-5805.52).
    # 5821.51 - 41.78 = 5779.73.
    # 23 Oct: -51.10 (-0.88%) to 5728.63 (Inquirer; Bloomberg PCOMP), on the BSP's hike
    # and the weaker peso; down 54.07 (0.94%) on the week. 5779.73 - 51.10 = 5728.63.
    # 26 Oct: -87.45 (-1.53%) to 5641.18, the lowest close in almost two weeks, on the
    # BSP's hike and the peso (BusinessWorld; Trading Economics). 5728.63 - 87.45 =
    # 5641.18. The all-shares index fell 1.01% to 3161.12.
    # 27 Oct: +120.01 (+2.13%) to 5761.19, its best day since 1 Sep, on bargain hunting
    # after the 26th's fall, as the peso passed 64 (BusinessWorld; Inquirer). 5641.18 +
    # 120.01 = 5761.19. The all-shares index rose 1.67% to 3213.96.
    # 28 Oct: -107.64 (-1.87%) to 5653.55 on inflation fears, with energy costs and the
    # peso past 64 (Inquirer; Tribune). 5761.19 - 107.64 = 5653.55. Only Mining and Oil
    # rose; Services fell 2.95%.
    # 29 Oct: +52.03 (+0.92%) to 5705.58, back above 5,700 on bargain hunting as the peso
    # recovered, on thin trade (Inquirer; BusinessWorld). 5653.55 + 52.03 = 5705.58. The
    # 30 Oct close (Trading Economics 5680.35) is in one source and not carried.
    # 30 Oct: -25.23 (-0.44%) to 5680.35 on oil and fears of renewed US strikes on Iran,
    # investors defensive before the long weekend - 2 Nov, All Souls' Day, is a market
    # holiday (Inquirer; Tribune; Trading Economics). 5705.58 - 25.23 = 5680.35.
    # 3 Nov: -56.18 (-0.99%) to 5624.17, 79 advances to 106 declines, on oil and the
    # geopolitical risk before the US vote (PSE Edge's index summary; Trading Economics).
    # 5680.35 - 56.18 = 5624.17. Yahoo's 5662.65 misses the exchange's own figure.
    # 4 Nov: +70.75 (+1.26%) to 5694.92 on bargain hunting, cheaper crude and renewed hopes of
    # US-Iran talks, ahead of October's CPI on the 5th (BusinessWorld, "Philippine stocks rebound
    # on bargain hunting"; Yahoo Finance; Bloomberg). 5624.17 + 70.75 = 5694.92. GMA's
    # "5,964.92" transposes two digits and does not chain.
    # 5 Nov: +83.22 (+1.46%) to 5778.14 as the peso rebounded and crude eased, 122 advances to
    # 74 declines (BusinessWorld, "Philippine shares jump as risk appetite improves"; the Manila
    # Times; PNA). 5694.92 + 83.22 = 5778.14. 6 Nov NOT ROLLED: no close was found; the Tribune's
    # "5,700.99" is the 9 Oct close and does not chain.
    # 6 Nov ROLLED in v95: -16.19 (-0.28%) to 5761.95. 9 Nov (v98): -84.03 (-1.46%) to 5677.92,
    # under 5,700, 100 declines to 74 advances, after third-quarter GDP grew 2.1% (PNA, "Stocks,
    # peso end weaker on sluggish Q3 GDP growth"; the Tribune; the Financial District).
    # 5761.95 - 84.03 = 5677.92.
    # 10 Nov: +38.23 (+0.67%) to 5716.15, its high of the day, on late buying as crude fell
    # (BusinessWorld, "Stocks go up as oil price slide boosts sentiment"; Investing.com's and
    # Bloomberg's quote pages, the same close). 5677.92 + 38.23 = 5716.15.
    # 11 Nov: -22.95 (-0.40%) to 5693.20, back under 5,700, on the hot US CPI, the peso's fall and
    # lower foreign direct investment (the Daily Tribune, "PSEi slips, peso weakens as FDI falls";
    # the Chronicle, "PSEi slips, peso depreciates on lower FDIs"). 5716.15 - 22.95 = 5693.20. The
    # Manila Times' -22.81 does not chain (psei_disputed_11nov_pts). 12 Nov: no report by the cut-off.
    # 12 Nov (v102): -32.65 (-0.57%) to 5660.55, every sector down, mining and oil most, 131 decliners
    # to 41 advancers, on BMI's lower growth forecast and Nvidia's turmoil (the Inquirer, "PSEi retreats
    # as investors fret over growth"; the Daily Tribune). 5693.20 - 32.65 = 5660.55.
    # 13 Nov (v104): -67.06 (-1.18%) to 5593.49, its lowest close of 2026, under 8 Oct's 5610.39, as
    # the peso weakened and foreigners sold a net P260.51 million (the Inquirer, "PSEi drops to 2026
    # low as peso weakens"; the Daily Tribune, "PSEi closes at year's lowest as index drops 1.18%";
    # the PSE's own post). 5660.55 - 67.06 = 5593.49. The Manila Times' 5660.55 is 12 Nov's close.
    # 16 Nov (v110): -111.61 (-2.00%) to 5481.88, its lowest close since 18 May 2020 (5,479.35), on
    # stagflation worries, bets on more US rate hikes and the peso's fall; only five index members rose
    # (BusinessWorld, "Economic worries drag PSEi to over six-year low"; the Manila Times, "PSEi plunges
    # to 6-year low; peso nears P64:$1"; the Tribune). 5593.49 - 111.61 = 5481.88.
    # v115: 17 Nov +19.00 (+0.35%) to 5500.88, ending a four-day slide on bargain hunting, the gain capped by
    # Wall Street's losses and weak regional markets (BusinessWorld, "Stocks halt four-day slump on bargain
    # hunting"; CNBC's .PSI quote). 5481.88 + 19.00 = 5500.88. The peso's 17 Nov close, P63.67 on BAP data, is
    # in BusinessWorld only (Trading Economics has 63.78), so the peso stays at 16 Nov.
    # v117: 18 Nov +10.96 (+0.20%) to 5511.84 (the Inquirer, "PSEi inches up, but economic concerns linger";
    # the Manila Times, "Peso weakens; PSEi closes up"). 5500.88 + 10.96 = 5511.84. 19 Nov -33.93 (-0.62%) to
    # 5477.91, under 16 Nov's close and the lowest since May 2020, on inflation worries, the peso, slowing
    # growth and the US-Iran fighting (the Manila Times; the Tribune). 5511.84 - 33.93 = 5477.91. 20 Nov
    # -170.93 (-3.12%) to 5306.98, the lowest close since April 2020 (the Inquirer; GMA; the Tribune has
    # "since March 2020"), ICTSI the heaviest loser after reports that South Africa threatened to revoke its
    # Durban terminal licence, only five index members rising, as the AI sell-off hit Asia (the Inquirer, "ICTSI
    # sell-off drags PSEi to 6-year low"; GMA; the Tribune). 5477.91 - 170.93 = 5306.98.
    "psei_20nov_chg_pct": -3.12,   # v118: 20 Nov under its own key
    # v124: 23 Nov +46.09 (+0.87%) to 5353.07, regaining ground after Friday's sell-off, an intraday high of 5419.49
    # but unable to hold 5,400 (the Inquirer, "PSEi regains ground after steep sell-off"; Bloomberg's PCOMP quote).
    # 5306.98 + 46.09 = 5353.07. Trading Economics' 5,399 (+1.73%) is an intraday print, not carried.
    "psei_20nov": 5306.98,
    # v135: 24 Nov +103.07 (+1.93%) to 5456.14, back above 5,400 (the Tribune, "PSEi rebounds 1.93% to reclaim 5,400 level";
    # the Manila Times). 5353.07 + 103.07 = 5456.14. 25 Nov +37.27 (+0.68%) to 5493.41, a third straight gain, its highest
    # close in a week, bargain hunters buying ICTSI and SM Investments, between 5424.34 and 5516.74 (BusinessWorld, "PHL
    # stocks rise for third day on bargain hunting"; the PNA; GMA; the Manila Bulletin). 5456.14 + 37.27 = 5493.41.
    # v136: 26 Nov -3.28 (-0.06%) to 5490.13 as investors took profits after three gains (the Tribune, "PSEi ends
    # three-day rally"; the Manila Times). 27 Nov +121.84 (+2.22%) to 5611.97, at the session high, as the regional rally
    # lifted shares (the Tribune, "PSEi jumps 2.22%"; Business Upturn, range 5487.54-5611.97). 5493.41 - 3.28 = 5490.13;
    # 5490.13 + 121.84 = 5611.97.
    # v137: Manila shut on 30 Nov (Bonifacio Day). 1 Dec -43.53 (-0.78%) to 5568.44, ICTSI down 7.99% as investors took
    # profits after Friday's rally, and November's manufacturing PMI fell to 48.4 (BusinessWorld, "PSEi dips, weighed by
    # manufacturing contraction"; the Inquirer, "ICTSI rout sends PSEi into the red"; Business Upturn). 5611.97 - 43.53 =
    # 5568.44. The Tribune's 6,135.35 is a misprint.
    # v140: 2 Dec -28.89 (-0.52%) to 5539.55, on the growth outlook (the World Bank cut its 2026 forecast to 2.5% the same day)
    # and higher global bond yields; industrials the only sector up (the Inquirer, "PSEi extends decline on profit-taking,
    # inflation worries"; the Tribune, "PSEi slips 0.52%"; the Manila Times). 5568.44 - 28.89 = 5539.55.
    # v143: 3 Dec +103.33 (+1.87%) to 5642.88, at the session high after a low of 5,564.29, on bargain hunting after two days
    # of falls and positioning before November's inflation report on 4 Dec (GMA, "PSEi rebounds by 1.87% on bargain
    # hunting"; Business Upturn). 5539.55 + 103.33 = 5642.88.
    # v145: 4 Dec -98.20 (-1.74%) to 5544.68, at the session low after 5,628.72 in the morning, all six sectors lower
    # (GMA, "PSEi down 1.74%"; the Manila Standard; Business Upturn). 5642.88 - 98.20 = 5544.68. A Business Upturn roundup's
    # 5,590.10 (-0.94%) is another print (psei_disputed_4dec).
    "psei": 5544.68, "psei_chg_pts": -98.20, "psei_chg_pct": -1.74,
    "psei_date": "2026-12-04", "psei_disputed_4dec": [5590.10],
    "psei_3dec": 5642.88, "psei_3dec_chg_pct": 1.87, "psei_4dec_high": 5628.72,
    "psei_2dec_chg_pct": -0.52,
    "psei_1dec_chg_pct": -0.78,
    "psei_27nov_chg_pct": 2.22, 
    "psei_prev": 5642.88, 
    "psei_low_since": "April 2020",         # 20 Nov's close (the Inquirer; GMA)
    "psei_disputed_11nov_pts": [-22.95, -22.81],
    # PH T-BILLS, 21 Sep auction (BusinessWorld / BusinessMirror). CORRECTED
    # 2026-09-24: 5.138 / 5.517 / 5.717 had been here since the build on 2 Sep,
    # never refreshed, and since 13 Sep the look-through stamped them with the
    # page's own as-of date as "the live curve" - 22 days and ~30bp stale on every
    # tenor by the time it was caught. The rates now carry their AUCTION date, the
    # previous auction for the chain, and a bound on age against the weekly cadence.
    # 28 Sep auction (BusinessMirror, Context.ph): 5.535 (+10.4bp), 5.862 (+4.1bp),
    # 6.115 (+7.2bp) - "mostly slightly higher for the sixth straight week"; every
    # move chains off the 21 Sep rates below.
    # 5 Oct auction (BusinessMirror): 5.667 (+13.2bp), 5.971 (+10.9bp), 6.214
    # (+9.9bp) - "investors sought higher returns on inflation bet", a day before
    # the CPI print. Seventh straight weekly rise in the 364-day.
    # 12 Oct auction (BusinessWorld, BusinessMirror): 5.845 (+17.8bp), 6.171
    # (+20.0bp), 6.351 (+13.7bp), partially awarded at P39.9bn of P45bn on BSP
    # hike bets.
    # 19 Oct auction: 5.992 (+14.7bp) and 6.229 (+5.8bp) (BusinessWorld,
    # BusinessMirror, Context.ph); 364-day 6.444 (Business Recorder; +9.3bp off
    # 6.351). Partially awarded, P44.23bn of P45bn - a ninth straight weekly rise
    # and the highest since November 2023 (RCBC). Context.ph's "364-day 5.278%" is
    # the 35-day cash-management bill and is not carried.
    # 26 Oct auction, the first after BSP's 50bp hike (BusinessWorld, two pieces): 91-day
    # 6.624 (+63.2bp, full P20bn), 182-day 6.43 (+20.1bp, P11.88bn of P15bn), 364-day
    # 6.583 (+13.9bp, P5.8bn of P10bn); P47.68bn raised against a P55bn plan. ONE SOURCE,
    # but its prior-week rates are exactly the 19 Oct record below, and every move chains.
    # 3 Nov auction (Tuesday; 2 Nov was a holiday) NOT ROLLED (v92): partially awarded at higher
    # yields. The 182-day 6.646 (+21.6bp off 6.43, BusinessWorld) and 364-day 6.756 (off 6.583,
    # Context.ph) chain off this record, but the 91-day does not: BusinessWorld has 6.438, "up
    # 17.4 bps from 6.264%" - a prior that contradicts the 6.624 carried for 26 Oct, from the same
    # paper's two 26 Oct pieces - and BusinessMirror puts 5.607% on the 91-day where BusinessWorld
    # calls it the 35-day bill. treasury.gov.ph is blocked to this review. Held inside the
    # 14-day bound (to 9 Nov); the 26 Oct 91-day is now itself in dispute.
    # v98 ROLLED TO THE 9 NOV AUCTION, which both papers report alike and which chains off the
    # 3 Nov one: 91-day 6.493 (+5.5bp from 6.438), 182-day 6.719 (+7.3bp from 6.646), 364-day
    # 6.855 (+9.9bp from 6.756), P45bn fully awarded on P85.077bn of tenders - a twelfth straight
    # weekly rise (BusinessWorld, "Debt yields climb further as high inflation bolsters rate hike
    # bets"; BusinessMirror, "Yields highest in years amid stagflation concerns"). The 3 Nov
    # rates are in three sources (BusinessWorld, BusinessMirror, Context.ph). ERROR RECORDED: the
    # 26 Oct 91-day carried since v84, 6.624 (+63.2bp), is contradicted by both papers' 3 Nov
    # reports, which chain from 6.264 (+27.2bp) - most likely a transposed figure in the first
    # report. The BTr's table is blocked, so the dispute stays on record, but the page no longer
    # quotes that auction.
    # 16 Nov auction (v110; BusinessWorld, "BTr partially awards T-bills as yields rise further";
    # BusinessMirror, "T-bills yields swing high to levels not seen in years"; Context.ph; the BTr's
    # table via search): 6.567 (+7.4bp), 6.748 (+2.9bp), 6.932 (+7.7bp), each chaining off 9 Nov. The
    # 364-day was undersubscribed and partially awarded (P7.26bn of P10bn; Context.ph's P7.5bn is not
    # carried). The 91- and 182-day are the highest since about 2006 (BusinessMirror). The streak is
    # DERIVED: BusinessWorld's 12 straight weekly rises through 9 Nov, plus 16 Nov's rise in every tenor.
    # 23 Nov auction (v124; Context.ph, "T-bill yields climb as market prices in further rate hikes"; BusinessWorld,
    # "T-bill yields move up as inflation risks persist"; the Chronicle, whose 182-day "6.578%" is a misprint against
    # both): 6.584 (+1.7bp), 6.758 (+1.0bp), 6.956 (+2.4bp), each chaining off 16 Nov; P31.4bn awarded of a P35bn offer
    # cut from P45bn, on P69.2bn of tenders. A fourteenth straight weekly rise (the Chronicle; DERIVED: 13 + 23 Nov's
    # rise in every tenor).
    # 1 Dec auction (v137; held a day late for Bonifacio Day; Context.ph, "Treasury bill yields ease as auction offer
    # trimmed"; the Chronicle, on the BTr's results): 6.564 (-2.0bp), 6.752 (-0.6bp), 6.968 (+1.2bp), each chaining off 23
    # Nov; P23.9bn awarded of a P25bn offer, the 364-day partly rejected. The 91- and 182-day fell, ENDING the run of
    # weekly rises in every tenor at fourteen (ph_tbill_weekly_rises is the run to 23 Nov; ph_tbill_streak_on is False).
    "ph_tbill_91": 6.564, "ph_tbill_182": 6.752, "ph_tbill_364": 6.968,
    "ph_tbill_prev": [6.584, 6.758, 6.956],       # 23 Nov auction
    "ph_tbill_chg_bp": [-2.0, -0.6, 1.2],         # as reported
    "ph_tbill_weekly_rises": 14,                  # straight weekly rises in short-term rates to 23 Nov (12 to 9 Nov, BusinessWorld, + 16 and 23 Nov)
    "ph_tbill_date": "2026-12-01",
    "ph_tbill_cadence_d": 7,                      # BTr auctions T-bills weekly
    # THE PESO BOND FUNDS WERE REMOVED 2026-10-21 (owner: "remove from the lists and
    # portfolio allocations the atram long term and medium term peso bond"). Their
    # inputs - the PH government curve that priced the Long Term Peso Bond, its fee,
    # mandate and volatility estimate - went with them.
    # ATRAM Global Dividend Feeder Fund -> Fidelity Funds - Global Dividend Fund
    # (KIID; BusinessWorld 21 Jul 2026). ATRAM's own code is ATRGLDV (its fund
    # page); the model carried a placeholder, ATRGDIV, until 2026-10-21. Target OCF
    # 1.04%, PUBLISHED by Fidelity for the Y-Acc-USD class; the class the feeder
    # holds is not published.
    # TRUST FEE 1.20 -> 1.50 (2026-10-21), PUBLISHED: ATRAM's fund page for the PHP
    # class lists "Trust Fee (incl Distribution Fee, if any) 1.50% p.a.", and
    # uitf.com.ph has 1.50% for the USD class. uitf.com.ph's PHP-class page still
    # shows 1.10%, the level before the feeder increases. The 1.20% carried since
    # the fund was added was an estimate, made when no schedule had been found.
    "gdiv_trust_fee": 1.50, "gdiv_target_ocf": 1.04, "gdiv_div_drag": 0.3,
    # JPM LTCMA global equity, 2027 edition (2026 edition: 7.0%).
    "ltcma_global_eq": 7.5, "ltcma_global_eq_prev": 7.0,
    # JPM LTCMA 2027 fixed income (press release, 19 Oct 2026): global aggregate bonds
    # 5.3%, "the highest in two decades"; US investment-grade credit 6.1%. The bond legs
    # of the two multi-asset funds are built on them (2026-10-22). No 2027 figure for
    # Asian credit was found; US investment grade stands in for it, flagged as a proxy.
    "ltcma_global_agg": 5.3, "ltcma_us_ig": 6.1,
    # THE 22-FUND LIST, SEARCHED (owner, 2026-10-22: "Update portfolio A from 22 atram
    # list"). A fund enters the universe once its fees are confirmed - its trust fee on
    # ATRAM's own page or on two current listings that agree, and its target fund named
    # with a published charge - the standard the owner set for US Equity Opportunity on
    # 2026-10-21. The rest are held out, each with what is missing, and re-checked on
    # every roll. Eleven in, eleven out.
    "list22_held_out": [
        # v89: a search shows uitf.com.ph's USD-class page at 1.50% p.a. against the 1.20% recorded
        # here; the site cannot be read from the review environment, so neither is confirmed. At
        # 1.50% the held-out run gives it none of A, B or C.
        ["US Equity Opportunity", "trust fee not confirmed: uitf.com.ph's listings read 1.20% (about 17 months old) and, in a 3 Nov search, 1.50% (USD class); at 1.50% it takes none of A or B (owner's hold, 2026-10-21)"],
        # v113: the trust fee is 1.00% on ATRAM's own fund page, uitf.com.ph's NAVpu page and DragonFi - the
        # 0.90% carried as its one listing since v63 was wrong (runbook 154). Still held out: the target.
        ["Global Bond Income", "target named only in a 2020 disclosure (PIMCO GIS Diversified Income), whose charge runs 0.69-1.59% by class; the trust fee, 1.00%, is confirmed (ATRAM; uitf.com.ph; DragonFi)"],
        ["Global AI", "trust fee listings disagree (1.20% and 1.50%); target fund not named in any document found"],
        ["Global Multi-Asset Income", "trust fee listings disagree (1.15%, 1.19%, 1.25%)"],
        ["Global Capital Accumulation FoF", "trust fee on one listing only (0.90%, USD class)"],
        ["Global Equity High Income", "launched 29 Sep 2026 with a 1.50% trust fee, against the MSCI ACWI Minimum Volatility index (ATRAM's fund page, one source); target fund not named in any document found"],
        ["Global Natural Resources", "no fee or target fund found"],
        ["Global Gold Equity", "launched 15 Jul 2026 and managed by BlackRock against the MSCI ACWI Select Gold Miners index (ATRAM's fund page); the target fund itself is not named in any document found"],
        ["Global Financials", "current 1.50% trust fee on one secondary source; target and its charge last published in 2020"],
        # v93: its target switched from Allianz Income and Growth to the Franklin Income Fund, fully
        # invested 27 Mar 2026, with a new benchmark (ATRAM's fact sheet via Investa; one source).
        ["US Multi-Asset Income", "trust fee on one listing only (1.50%, USD class); its target switched from Allianz Income and Growth to the Franklin Income Fund on 27 Mar 2026 (ATRAM's fact sheet, one source), so its 2020 KIIDS no longer describes it"],
        ["Peso Liquid", "no current fee found; the same job as the money market"],
    ],
    # THE 21 OCT REVIEW of the ATRAM list on the JPM 2027 assumptions. Its best-worst-
    # case pick (the old B, 35% in the Long Term Peso Bond) went with the bond funds;
    # what remains is the review's date, scope and search limits.
    "pd_review_date": "2026-10-21",
    # The review's search, shared by both picks: at most 5 funds, at most 35% in any
    # one, at least 5% in peso cash, on the 5% grid - until v139. LIMITS REMOVED (owner, 2026-12-02: "Then remove
    # the cap to portfolio a and b", then "Remove also the 5% cash floor and the five fund limit"): A and B may now
    # hold any of the eleven funds in any 5% steps - no single-fund cap (100), no cash floor (0), no fund limit
    # (all eleven). The 5% grid stays, so a fund held is held at 5% or more.
    "pd_review_max_funds": 11, "pd_review_max_w": 100, "pd_review_min_cash": 0,
    "pd_limits_removed_date": "2026-12-02",
    # THE 21 OCT REVIEW'S OWN PICK (pa_review_*) RETIRED 2026-11-01 (v87): it described a
    # search on the old -27.17% budget that called Global Health Care unmodelled, A no longer
    # matches it, and its two-week clock would have failed on 5 Nov. A, B and C are re-chosen
    # from the same list on every roll; the record is history in the changelog (v59-v86).
    # THE LIST (owner, 2026-10-21): 24 funds with ATRAM US Equity Opportunity and US
    # Multi-Asset Income added, then 22 with the Long Term and Medium Term Peso Bond
    # funds removed. US Equity Opportunity's weight turns on its trust fee, not
    # confirmed: uitf.com.ph lists 1.20% on a page about 17 months old, and ATRAM moved
    # its sister feeders to 1.50% on 14 Sep. It is HELD OUT at the owner's choice.
    # RE-RUN 2026-10-28 UNDER THE MAXIMUM-GROWTH RULE AT THE BAND'S 25% (v77;
    # model/heldout_sens.py: the fund built by build_fund(), its pairs from the factor
    # model, the rule re-run over the eleven funds plus it): at 1.20%, 20% of A and 20% of
    # B; at 1.50%, 15% of A and none of B (none of either from v88). (Under the 0.05pp tie of v75-v76: 20 / 20 and
    # 0 / 0; at the derived 26.97% to v74, A / B / the since-retired C: 20 / 25 / 10 and
    # 20 / 0 / 5.)
    # GLOBAL BOND INCOME, the held-out fund that would move the picks most, the same way:
    # at its listed trust fee (1.00% from v113, 0.90% recorded before) with the target's institutional
    # 0.69% charge, 35% of A and 35% of B; with the retail 1.59%, 20% of A and none of B (25% and 20% at
    # 0.90%; v75-v76: 35 / 35 and
    # 30 / 0; at 26.97%, A / B / C: 35 / 35 / 25 and 25 / 20 / 10). Its gross is the LTCMA's investment-grade
    # credit figure - an assumption for a fund whose target is not confirmed.
    # These are RESULTS OF A RUN, so they carry the run's budget: heldout_run_cap must be
    # the live budget, or the check fails and the script must be re-run (v75: the budget
    # moved to 25% and these sat at their 26.97% values until the review caught it).
    "review_list_n": 22, "review_list_prev_n": 24, "review_list_date": "2026-10-21",
    "review_list_removed": ["Long Term Peso Bond", "Medium Term Peso Bond"],
    # Other share classes' charges quoted beside two target funds' (v83: typed in the notes
    # until now, the audit's two standing "figure without its own input" warnings).
    "ghcp_target_iacc_ter": 0.89,   # Fidelity Global Healthcare, I-Acc class
    "geo_target_at_ter": 1.95,      # Allianz Thematica, retail AT class (Citywire)
    "useq_trust_listed": 1.20, "useq_trust_peer": 1.50,
    "useq_ocf_clean": 0.85, "useq_ocf_retail": 1.81,
    # RE-RUN 2026-11-16 (v107) on the new forecasts - no volatility tilt, a valuation tilt for years
    # 1-5 - at the live 25% budget: A's weights come back identical (its 10-year view did not move);
    # B and D moved: US Equity Opportunity at 1.20% takes 15% of B (20%) and 10% of D (15%); Global
    # Bond Income at its high charge 10% of D (15%); Asian Multi-Asset Income at 1.20% 20% of B (30%);
    # Global Infra at a 1.10% charge 15% of D (10%). The live picks reproduce (A 7.31% / -24.9%, B
    # 7.20% / -24.9%, D 7.25% / -24.8%).
    # RE-RUN 2026-11-12 on the 11-12 Nov inputs (v100): every weight below came back identical, and
    # the live picks reproduce (A 7.31% / -24.9%, B 7.1% / -24.9%, C 7.14% / -24.9%, D 7.16% / -24.9%).
    # RE-RUN 2026-11-04 on the 4 Nov inputs (v92): every weight below came back identical, and
    # the live picks reproduce (A 7.31% / -24.9%, B 7.1% / -24.9%, C 7.14% / -24.9%).
    # RE-RUN 2026-11-03 on the 3 Nov inputs (v88, after the fund-list cache fix in _uf100):
    # every weight came back identical but one - at 1.50%, US Equity Opportunity takes none of A
    # (15% to v87). The run's A, B and C without it are the live picks.
    # RE-RUN 2026-11-21 (v117) on the 20 Nov inputs - the re-quoted VIX curve's higher long-run vol and the
    # factor loadings scaled to it - at the live 25% budget. US Equity Opportunity takes 15% of A at either
    # charge (20% and none until v116), 15% of B at 1.20% and 10% of D; Global Bond Income at its retail charge
    # 30% of A (20%) and 5% of B (none), at the institutional charge 30% of D (35%); Asian Multi-Asset Income at
    # 1.20% 25% of B (20%) and 25% of D (30%); Global Infra at 1.00% 10% of A (15%), 25% of B (none) and 15% of D
    # (20%), at 1.10% none of A or B and 10% of D (15%). The live picks reproduce (A 7.24% / -24.9%, B 7.14% /
    # -24.9%, D 7.20% / -25.0%).
    # RE-RUN 2 Dec 2026 (v139) with A and B over every 5%-grid mix - no cap, cash floor or fund limit (the
    # owner, 2 Dec): US Equity Opportunity 10% of A and 5% of B at 1.20% (15, 15), none of either at 1.50%
    # (15, 10); Global Bond Income 55% of A and B at the 0.69% charge (35, 35), 15% of A at 1.59% (30); Global
    # Infra at 1.00% 15% of A and B (10, 25), at 1.10% 10% of A and 15% of B (none of either). D's, under its
    # own unchanged rule, came back identical. The live picks reproduce (A 7.29% / -24.9%, B and D 7.19% / -24.9%).
    "useq_w_a_listed": 10, "useq_w_b_listed": 5, "useq_w_a_peer": 0, "useq_w_b_peer": 0,
    # RE-RUN 2026-10-30 on the 30 Oct inputs (v84): every weight below came back identical.
    # (Portfolio C's weights in these runs - useq_w_c_*, gbi_w_c_*, amip_w_c_alt, ginf_w_c_alt and
    # ginf_cagr_c_alt - RETIRED in v101 with C itself.)
    # v96: Portfolio D in the same re-runs (model/heldout_sens.py, 7 Nov).
    # v99: re-run 12 Nov under D's new rule (Nasdaq the largest of two to five funds).
    # (D's weights in these runs - useq_w_d_*, gbi_w_d_*, amip_w_d_alt, ginf_w_d_alt and ginf_cagr_d_alt - RETIRED in
    # v142 with D itself.)
    # v113: 1.00% on ATRAM's fund page, uitf.com.ph and DragonFi (0.90% carried to v112 from one listing).
    "gbi_trust_listed": 1.00, "gbi_target_low": 0.69, "gbi_target_high": 1.59,
    # RE-RUN 2026-11-17 (v113) at the corrected 1.00% trust fee: every weight came back identical but Global
    # Bond Income's at its target's retail 1.59% charge - 20% of A (25%) and none of B (20%); D 10% as before.
    # The live picks reproduce (A 7.31% / -24.9%, B 7.20% / -24.9%, D 7.25% / -24.8%).
    "gbi_w_a_low": 55, "gbi_w_b_low": 55,
    "gbi_w_a_high": 15, "gbi_w_b_high": 5,
    # ASIA EQUITY OPPORTUNITY's mandate floor, as its look-through note quotes it (v92: the note's
    # "70%" had been traced only by coincidence, to two unrelated inputs since retired).
    "aseq_mandate_div_min_pct": 70,
    # GLOBAL INFRA EQUITY'S TARGET CHARGE, DISPUTED (v93): ATRAM's fact sheet has 0.80%; HSBC's own
    # documents give the IC class 1.00% (estimated, 30 Sep 2025 report) and Hargreaves Lansdown the
    # BC GBP class 1.10% (4 Sep 2026); Citywire's ZD is 0.15%. The class the feeder holds is not
    # published, so 0.80% is carried and the two alternatives are run (heldout_sens).
    "ginf_target_alt": [1.00, 1.10],
    # The run (heldout_sens, 16 Nov - v107's forecasts - at the live budget and rule): the fund's net on
    # the 1/3/5/10-year view at each alternative, its weight in A and B, and their CAGRs on their own views.
    "ginf_net_alt": [7.06, 6.96],
    "ginf_w_a_alt": [15, 10], "ginf_w_b_alt": [15, 15],
    "ginf_cagr_a_alt": [7.25, 7.24], "ginf_cagr_b_alt": [7.16, 7.14],
    # OTHER TARGET-CHARGE FIGURES FOUND IN v93, recorded beside the charges carried (TARGET_CHECKS):
    "aseq_target_alt": 1.82,          # Investing.com, an HKD class, undated (one source)
    "aseq_mgmt_fee": 1.5,             # J.P. Morgan's HK factsheet, end-Aug 2026
    "gall_a2_ocf": 1.77, "gall_a2_ocf_aug": 1.78,   # BlackRock SG page (30 Oct) / Aug factsheet
    "ghcp_target_iacc": 0.89,         # Fidelity's I-Acc class
    "geo_target_at": 1.95,            # Allianz Thematica AT (H2-SGD), 30 Oct 2026
    "gct_target_z": 1.14, "gct_target_a_usd": 1.87,  # Invesco Z (31 Aug) / A USD (HL)
    # v95: Invesco's 28 Aug notice (its Taiwan site; Manulife IM's Hong Kong copy) - from 28 Sep the
    # target may hold up to 10% of its assets in China A-shares through Stock Connect; management,
    # risk profile and fees unchanged.
    "gct_china_a_cap_pct": 10, "gct_mandate_from": "2026-09-28", "gct_notice_date": "2026-08-28",
    "ginf_target_ic": 1.00, "ginf_target_bc": 1.10, "ginf_target_zd": 0.15,
    "amip_target_mgmt": 1.25,         # HSBC factsheet, A Acc HKD, 31 Aug 2026
    # v98, THE WEEK'S FULL CHECK: each feeder's 1-year peso return from uitf.com.ph's daily table
    # (as of 5 Nov 2026, read through search; the site itself is blocked). Global Dividend's USD
    # class is beside its peso class, so the pair gives the peso's own 1-year move on that table.
    "feeder_1y_date": "2026-11-05",
    "feeder_1y": {"ATRASEQ": 18.23, "ATRGTEC": 19.89, "ATRGLDV": 22.80, "ATRGHCP": 20.55,
                  "M_GINF": 19.35, "M_GCT": -16.87, "ATRAMIP": 14.53},
    "gldv_feeder_usd_1y": 14.99,
    # Global Allocation's is on ATRAM's own page instead, a day earlier.
    "gall_feeder_1y": 13.55, "gall_feeder_1y_date": "2026-11-04",
    # The one target with a dated 1-year figure near the feeders' date: Fidelity Global Technology
    # Y-Acc-USD, 13.37% in dollars to 3 Nov 2026 (Endowus).
    "gtec_target_1y": 13.37, "gtec_target_1y_date": "2026-11-03",
    # v127's 1-year returns beside the payout (jepq_ucits_1y_*, FUND_1Y) RETIRED in v129: the owner wanted last year's
    # payout, not last year's return ("dividend payout 12 ttm vs dividend payout 1yr past ... not the past 1yr return").
    # ASIA EQUITY OPPORTUNITY'S TRUST FEE, DISPUTED (v98): ATRAM's fund page now shows 1.50% p.a.
    # (incl. distribution fee), beside a KIIDS dated July 2026 and a Declaration of Trust dated
    # 16 Jul 2026; uitf.com.ph's listing still has 1.20%, and the 1.18% carried is the earlier
    # KIIDS's trustee and auditor fees. One source for the new figure, so the old one is kept.
    "aseq_trust_page": 1.50, "aseq_trust_listing": 1.20, "aseq_dot_date": "2026-07-16",
    # Nasdaq Equity Income's target charge as confirmed in v93 (justETF; Fidelity UK): the
    # forecast's fee_target must equal it while the check reads "confirmed".
    "qiap_target_confirmed": 0.35,
    "heldout_run_cap": 25.0, "heldout_run_tie": 0.0, "heldout_run_date": "2026-12-04",
    # ASIAN MULTI-ASSET INCOME'S DISPUTED TRUST FEE (v75 CLAIMS; on the page from v77): ATRAM's
    # page has 1.50%, carried; the October 2025 KIID and uitf.com.ph 1.20%. Re-run 2026-10-28
    # (heldout_sens.run_refee) under the maximum-growth rule at 25%: the fund's net rises
    # 0.30pp, and A holds 35% of it (7.39% on its 10-year view), B 20% (7.26%; 30% before v107) -
    # against 20% and none at 1.50%. Results of a run, at the run's budget and rule above.
    "amip_trust_alt": 1.20, "amip_w_a_alt": 35, "amip_w_b_alt": 25,
    # BRENT NOW CARRIES ITS OWN DATE, which it never had - the date lived in this
    # comment, so nothing could check the level's age or say a session was missing.
    # That is the same gap the 10-year had, and the 10-year's cost two days of a
    # wrong number.
    # 21 SEPTEMBER WAS WITHHELD, AND TUESDAY RESOLVED IT - AGAINST THE HEURISTIC.
    # Four Monday settles were in circulation (100.06, 100.34, 101.40, 101.5), each
    # chaining off the 18th by its own percentage. The Brent-WTI spread favoured
    # the ~101.4 / 97.86 pair, because it held Friday's 3.57; this model declined to
    # publish on one structural argument against two sources. Tuesday settled
    # Brent 99.25 (-1%) and WTI 94.59 (-1.2%), and those moves only fit a Monday of
    # 100.34 / 95.78 - the spread-favoured pair would need Tuesday falls of -2.1%
    # and -3.3%. The spread did not hold: it went 3.57 -> 4.56 -> 4.66 and STAYED
    # wide. Had the heuristic been published on Monday, it would have published the
    # wrong settle. Monday is now carried, recovered by the chain from the next day.
    # BRENT IS A DATED SERIES NOW, like the VIX and the 10-year. brent, brent_date,
    # brent_prev and brent_prev_date are DERIVED from its last two points below.
    # Until 2026-09-23 they were four typed scalars, and the page bound a HISTORICAL
    # paragraph ("Tuesday settled Brent at...") to the live ones - the next roll
    # would have printed Wednesday's settle, dated Wednesday, as Tuesday's.
    "brent_history": [
        ("2026-09-18", 103.87),  # CNBC, -0.9%
        ("2026-09-21", 100.34),  # recovered by the chain from the 22nd - see below
        ("2026-09-22", 99.25),   # -1.09%, fifth straight down session
        ("2026-09-23", 103.08),  # +3.86%, snapping the five-session losing streak
        # 24 Sep. CNBC: "gained 3.4% to close at $106.60", after a session high of
        # $108.23 when Houthi missiles were fired at Yanbu and Taif (all six were
        # intercepted). Trading Economics carried 106.39 (+3.21%) - it also chains
        # off 103.08, so the arithmetic cannot pick; the settlement report can, and
        # the TE figure is a feed snapshot, not a settle. Recorded in CLAIMS.
        ("2026-09-24", 106.60),
        # 25 Sep. CNBC: "declined 2.14% to settle at $104.32" as Iran asked the US
        # to return to the June memorandum; 106.60 x 0.9786 = 104.32. Feed quotes
        # of $105.70 (-0.85%) and $104.47 (-2.00%) were intraday. An AP line that
        # Brent "dropped below $98" matches no settle in the week and is not
        # carried.
        ("2026-09-25", 104.32),
        # 28 Sep: "gained 96 cents to close at $105.28 ... after climbing as high as
        # $108.83" on Trump's rejection of Iran's plan (Reuters via Rigzone/CNBC;
        # investingLive "settled up 0.9%"). 104.32 + 0.96 = 105.28.
        ("2026-09-28", 105.28),
        # 29 Sep: "closed down $2.69, or 2.6%, at $102.59" as Saudi Arabia restored
        # about half the East-West pipeline's flow (Reuters via Rigzone/Yahoo).
        ("2026-09-29", 102.59),
        # 30 Sep: NOVEMBER'S LAST TRADING DAY. It "expired at $103.50", +0.9%;
        # December settled +1.9% at $98.03 the same day, $5.47 below it.
        ("2026-09-30", 103.50),
        # FROM 1 OCT THE FRONT MONTH IS DECEMBER. "December Brent settled at $102.31,
        # up 4.37% or $4.28" after Chinese refiners halted fuel exports and a third
        # US carrier was reported heading to the region: 98.03 + 4.28 = 102.31. The
        # move is off DECEMBER's own 30 Sep settle, not November's expiry - see
        # brent_roll_priors.
        ("2026-10-01", 102.31),
        # 2 Oct: "settled at US$102.25, down just US$0.06, or 0.06%" (EnergyNow,
        # Reuters); Reuters' like-for-like front-month weekly change was +0.11%.
        ("2026-10-02", 102.25),
        # 5 Oct: "Brent for December settlement dipped 1.9% to settle at $100.32" as
        # Saudi Aramco cut its Asian price to a six-year low (Bloomberg).
        ("2026-10-05", 100.32),
        # 6 Oct: RECOVERED, not reported. No settlement story was found; one
        # summary gives "front-month settle 100.58", and both 7 Oct quotes measure
        # their moves from it (101.50 "+0.92"; 101.51 "+0.93"). Carried on that
        # corroboration - see brent_recovered - with no reported move.
        ("2026-10-06", 100.58),
        # 7 OCT WITHHELD: CNBC has 8 Oct "gained 4% to close at $104.28" and
        # Bloomberg "4.1%", which put 7 Oct at 100.27 / 100.17 - "closed near $100"
        # (Bloomberg) - while a daily table shows 101.90 (+1.31%), likely a
        # post-settlement print after The Atlantic's report on Iran strike options.
        # 8 Oct: $104.28 (CNBC; Bloomberg "settle above $104", the highest since
        # September) on Iran's tanker attacks and Hurricane Isaias.
        ("2026-10-08", 104.28),
        # 9 Oct: "ended at US$104.72 a barrel, gaining 44 cents, or 0.42%"
        # (Business Recorder; Yahoo the same close and move): 104.28 + 0.44.
        ("2026-10-09", 104.72),
        # 12 Oct: "rose 1.8% to $106.65" (TheStreet); 13 Oct "settled 0.90% lower
        # ... at $105.69" (FNN, Investing.com) - which also re-confirms the 12th;
        # 14 Oct "added 37 cents to close at $106.06" (CNBC, Newsquawk) after the
        # Houthi strike on Aramco's Dhahran headquarters.
        ("2026-10-12", 106.65),
        ("2026-10-13", 105.69),
        ("2026-10-14", 106.06),
        # 15 Oct: "settled down 14 cents, or 0.13%, at $105.92" (Reuters via Yahoo;
        # CNBC; Investing.com) as the US weighed easing shadow-fleet sanctions.
        # 16 Oct: "settled $3.94, or 3.7%, higher at $109.86, the highest since
        # May 19" (Reuters via Detroit News / Investing.com) on Hormuz attacks and
        # Ukraine's threat to Russian refineries. 105.92 + 3.94 = 109.86.
        ("2026-10-15", 105.92),
        ("2026-10-16", 109.86),
        # 19 Oct: "-0.3%" to $109.55 (Reuters; PFL, Investing.com), after topping
        # $110 on the Houthi claims against Saudi airports and Aramco.
        # 20 Oct: December "fell 0.7% to settle at $108.79", off a session high of
        # $111.99, a five-month high (CNBC; Pomegra has the $109.55 prior), on the
        # Qatar-Pakistan proposal. A $105.76 quote after the news is not a settle.
        ("2026-10-19", 109.55),
        ("2026-10-20", 108.79),
        # 21 Oct: December "ended the session up three cents at $108.82" (Reuters via
        # FN News; CNBC "added 3 cents to close at $108.82"; Yahoo BZ=F 108.82).
        # Investing.com's 110.15 is an intraday table value and is not carried.
        ("2026-10-21", 108.82),
        # 22 Oct: "rose $4.35, or 4.0 percent, to settle at $113.17", its highest close
        # since 4 May (Reuters via AsiaOne, Yahoo, MarineLink), as Aramco evacuated its
        # Dhahran headquarters. 108.82 + 4.35 = 113.17. One report says "since May 18";
        # most say 4 May.
        ("2026-10-22", 113.17),
        # 23 Oct: "settled at $116.72 a barrel, up $3.55, or 3.1%, the highest close since
        # April 29", +6.2% on the week, a third weekly gain (CNBC; Rio Times; BigGo), as the
        # Houthi strikes went on and a new US strike on Iran was floated. 113.17 + 3.55 =
        # 116.72. Investing.com's 111.70 is its series after rolling to January.
        ("2026-10-23", 116.72),
        # 26 Oct: "lost 91 cents to close at $115.81" after briefly topping $117, as the
        # Saudi defence minister met Iran's president in Tehran (CNBC); Reuters "down 0.8%"
        # (via Yahoo, Investing.com). 116.72 - 0.91 = 115.81. December, as on the 23rd.
        ("2026-10-26", 115.81),
        # 27 Oct: "lost 1.7% to close at $113.88" (CNBC); "drops US$1.93 a barrel" on the
        # Iran talks (The Nation). 115.81 - 1.93 = 113.88. Investing.com's 110.93 is
        # another contract. December expires on 30 Oct: the next roll crosses to January,
        # about $4.6 lower (Mitrade), and needs January's own prior.
        ("2026-10-27", 113.88),
        # 28 Oct: "Brent for December advanced 1.3% to settle at $115.32" (CNBC; Rigzone the
        # same), on the Wall Street Journal's report that the US told Gulf states to prepare for
        # strikes on Iran after the midterms. 113.88 + 1.44 = 115.32; 1.44 / 113.88 is +1.26%.
        # Still December, which expires on the 30th. Held in v79-v80 on CNBC alone.
        ("2026-10-28", 115.32),
        # 29 Oct: "fell 44 cents to close at $114.88" (CNBC), and Reuters' next-morning
        # December quote, "+$1.20 ... to $116.08" (Gulf Today), lands on the same settle.
        # 115.32 - 0.44 = 114.88. The move was reported in cents and is carried in cents
        # (brent_reported_pts), not as a percentage. Investing.com's 110.80 and
        # World Oil Monitor's 109.71 are January, which takes over as front month on 2 Nov.
        ("2026-10-29", 114.88),
        # 30 Oct, DECEMBER'S LAST DAY: "settled up $2.76, or 2.4 percent, at $117.64 a barrel,
        # after touching a high of $118", the highest settle since the end of April, as a
        # tanker caught fire in Hormuz (Reuters via the Korea Times and Rallies; Press News
        # Agency). 114.88 + 2.76 = 117.64. January, front month from 2 Nov, settled up $2.63
        # at $113.43 the same day (Reuters via the Korea Times and CNBC; Yahoo Finance's BZ=F,
        # 113.43 +2.63, +2.37% - two sources from v87) - the prior the 2 Nov roll needs, to go
        # into brent_roll_priors on that day. Brent rose 13.6% in October.
        ("2026-10-30", 117.64),
        # 2 Nov, JANUARY now the front month: "settled $8.66, or 7.63%, lower to $104.77 a
        # barrel" (Reuters via FinanceFeeds and Finimize; Gulf News; Zee Business), the
        # sharpest fall in three months, as Iran and Qatar held a third day of talks on ending
        # the war and Trump said a deal "could happen". 113.43 - 8.66 = 104.77, off January's
        # own 30 Oct settle (brent_roll_priors). Session low $103.28 (Gulf News).
        ("2026-11-02", 104.77),
        # 3 Nov: "shed $1.17 to settle at $103.60" (CNBC; SBS, -1.12%), a second day lower: the
        # reported US strike on Qeshm Island lifted it to about $106 in the morning, and hopes for
        # a deal through Qatar took it back. 104.77 - 1.17 = 103.60. January - one contract.
        ("2026-11-03", 103.60),
        # 4 Nov: "settled US$8.98, or 8.7 per cent lower, at US$94.62" (Reuters via AsiaOne);
        # $94.62, its lowest settle since 31 Aug (CNN); -$8.98 (-8.67%) (Investrade), as the
        # midterm rebuke raised bets on an exit from the Iran war. 103.60 - 8.98 = 94.62.
        # January - one contract. FinanceFeeds' 93.52 and World Today News' 98.80 are each in
        # one outlet (brent_disputed_4nov); the Reuters settle, with two others, resolves it.
        ("2026-11-04", 94.62),
        # 5 Nov: "Brent finished up $3.67, or 3.88% at $98.29 a barrel" as new attacks on tankers
        # fed supply worries (Reuters, via Investing.com and Yahoo Finance; BigGo Finance, "Oil
        # Jumps 3.9% on New Tanker Strikes"). 94.62 + 3.67 = 98.29. January - one contract.
        ("2026-11-05", 98.29),
        # 6 Nov: "Brent rose 3 cents to settle at $98.32" (CNBC); $98.32 (Bloomberg via Rigzone;
        # EnergyNow), its biggest weekly drop since 2022 on hopes of a deal with Iran after the
        # midterms. 98.29 + 0.03 = 98.32. January - one contract.
        ("2026-11-06", 98.32),
        # 9 Nov: "Brent crude futures settled down $5.75, or 5.85%, at $92.57 a barrel" as Trump
        # said fresh strikes on Iran were highly unlikely while the talks progress (Reuters, via
        # Investing.com; SBS News, January Brent -5.85%; GuruFocus, "January Brent settled at
        # $92.57"; Bloomberg, "sank 5.9% to settle above $92"). 98.32 - 5.75 = 92.57. January -
        # one contract. It fell more than $7 in post-settlement trade, to its lowest since late
        # August. Archyde's 92.97 and Trading Economics' 93.90 are session prices.
        ("2026-11-09", 92.57),
        # 10 Nov: "Brent ... settled down 1.17% at $91.49 a barrel", after a session low of $89.16,
        # its first print under $90 since August, as Trump called the war effectively over and
        # Tehran said no talks were under way (CNBC; BigGo Finance, "Brent settled at $91.49, down
        # 1.17%"). 92.57 x (1 - 0.0117) = 91.49. January - one contract. Trading Economics' 91.68
        # is its own mark.
        ("2026-11-10", 91.49),
        # 11 Nov: "Brent futures settled US$1.27, or 1.39%, higher at US$92.76" after Iran's security
        # chief said no enriched material would leave the country (Reuters, via The Star; Vantage
        # Markets' 12 Nov settlement table). v102, under the owner's tightened rule (a rewrite of a wire
        # counts as the wire): MLQ, carried in v100 as the second source, is a rewrite and no longer
        # counts; Vantage's own settlement table is the independent second. 91.49 + 1.27 =
        # 92.76. January - one contract (it expires 30 Nov). JournalArta's 92.81 is one outlet
        # (brent_disputed_11nov).
        ("2026-11-11", 92.76),
        # v104: 12 Nov $95.82, +$3.06 (+3.30%), on Houthi claims of strikes on a Saudi East-West
        # pipeline pumping station, Yanbu and an Aramco building, and Iranian reports of blasts on four
        # tankers in Hormuz - none confirmed (Reuters, via Investing.com and Yahoo, "Oil settles $3
        # higher"; CappNotes; Investrade). 92.76 + 3.06 = 95.82. January - one contract.
        ("2026-11-12", 95.82),
        # 13 Nov $95.84, +$0.02, as traders weighed mixed signs on US-Iran talks and the IEA said the
        # market is in surplus this quarter for the first time since the war began (EnergyNow, "WTI
        # Closes at $88.56, Brent at $95.84"; FinanceFeeds, "settled at $95.84, up 2 cents"; Bloomberg
        # via Rigzone). 95.82 + 0.02 = 95.84. Down $2.48 (2.52%) on the week. Quotes of $96.29-96.67
        # were taken in the session.
        ("2026-11-13", 95.84),
        # v110: 16 Nov $92.44, -$3.40 (-3.6%), as recovering flows through Hormuz reinforced
        # expectations of a supply surplus, though fresh tanker incidents underscored the risks
        # (Reuters, via Rallies and Newsquawk's settlement wrap; CNBC, the same $92.44). 95.84 - 3.40 =
        # 92.44. January - one contract (it expires 30 Nov). HDFC Sky's 94.86 and Trading Economics'
        # 94.88 were session prices.
        ("2026-11-16", 92.44),
        # v117: 17 Nov $93.14, +$0.70, swinging in a $3 range as the Gulf fighting resumed (Jin10, via
        # Longbridge, "Brent crude futures settle at $93.14 per barrel, up 70 cents"; Bloomberg via Rigzone,
        # "near $93"). 92.44 + 0.70 = 93.14. MarketScreener's $93.15 was a session print. 18 Nov $91.95,
        # -$1.19 (-1.28%), as the EIA counted a 3.4m-barrel US crude build (Reuters, via FinanceFeeds and the
        # Nation; CNBC, "fell 1.3%"). 93.14 - 1.19 = 91.95. 19 Nov $91.98, +$0.03, tanker attacks against the
        # surplus outlook (QNA, "Brent edges higher"; Investing.com's table, +0.03%). 91.95 + 0.03 = 91.98.
        # January - one contract. 20 Nov held in v117 on EnergyNow's closing report alone; CARRIED in v118:
        # $92.57, +$0.59 (+0.64%), as fears of renewed escalation resurfaced, down 3.41% on the week, a third weekly
        # fall (Xinhua, via Bernama, "Brent crude for January delivery added 0.59 U.S. dollars"; EnergyNow;
        # FinanceFeeds' 21 Nov week-ahead; Kitco's PM report). 91.98 + 0.59 = 92.57. CNBC's $92.22 and Trading
        # Economics' $90.06 were session prices; Investing.com's $92.49 is another print (brent_disputed_20nov).
        ("2026-11-17", 93.14),
        ("2026-11-18", 91.95),
        ("2026-11-19", 91.98),
        ("2026-11-20", 92.57),
        # v132: 23 Nov, January, $89.37, -$3.20 (-3.46%), its lowest close since August, as Libya's Sharara line reopened
        # (Newsquawk's settlement wrap; the Nation, Thailand). 92.57 - 3.20 = 89.37. Investing.com's 86.28 / 86.78 and
        # Trading Economics' 90.63 are other prints (brent_disputed_23nov).
        ("2026-11-23", 89.37),
        # v135: 24 Nov, January, $91.40, +$2.03 (+2.27%), after touching $88.10, its weakest since 27 Aug, as attacks around
        # Hormuz rose (CNBC, 25 Nov; World Oil Monitor's daily closes; FXStreet). 89.37 + 2.03 = 91.40.
        ("2026-11-24", 91.40),
        # v136: 25 Nov $94.61, +$3.21 (+3.5%), as the Houthis claimed an attack on Saudi Arabia's Ras Tanura refinery (the
        # Nation, Thailand; Yahoo Finance's BZ=F history). 91.40 + 3.21 = 94.61. 26 Nov, Thanksgiving, ICE open: $96.57,
        # +2.07%, the day a projectile hit Aramco's Jazan refinery (The Edge's commodities wrap, Kuwait; 27 Nov's reported
        # fall implies it). 27 Nov $95.44, -$1.13 (-1.2%), up 3.1% on the week, its first weekly gain in November, before
        # Sunday's OPEC+ meeting (Reuters, via Business Recorder and political.org; MLQ; FinanceFeeds). 96.57 - 1.13 = 95.44.
        ("2026-11-25", 94.61),
        ("2026-11-26", 96.57),
        ("2026-11-27", 95.44),
        # v137: 30 Nov, JANUARY'S LAST DAY: "added 0.2% to settle at $95.66" (Reuters, via Rigzone; The Library's settlement
        # report; CappNotes). 95.44 + 0.22 = 95.66. February, front month from 1 Dec, settled $0.40 lower at $90.44 the same
        # day, $5.22 under January (Rigzone; CappNotes; The Library) - the prior the 1 Dec roll needs, in brent_roll_priors.
        # Brent fell about 19% in November, its first monthly fall since June, as Gulf exports rose (Rigzone; the Nation).
        ("2026-11-30", 95.66),
        # v140: 1 Dec, FEBRUARY, the front month: $94.79, +$4.35 (+4.81%) off its own 30 Nov settle, $90.44, as the IRGC said
        # three tankers hit mines leaving the Strait and Saudi defences intercepted Houthi missiles fired at Riyadh (The
        # Circuitry; the Nation; BigGo; EnergyNow). 90.44 + 4.35 = 94.79. CMB News' 94.68 is another print
        # (brent_disputed_1dec). 2 Dec $95.33, +$0.54 (+0.6%), as the IRGC claimed more strikes and an LNG carrier was hit off
        # Oman (Newsquawk's crude wrap; Bloomberg, via Rigzone; The Circuitry). 94.79 + 0.54 = 95.33.
        ("2026-12-01", 94.79),
        ("2026-12-02", 95.33),
        # v145: 3 Dec $92.94, -$2.39 (-2.5%), February, as record US output and a 3.3m-barrel crude build outweighed the Gulf
        # attacks (the Nation; political.org; CappNotes; USO News, via Rallies). 95.33 - 2.39 = 92.94.
        ("2026-12-03", 92.94),
    ],
    "brent_disputed_1dec": [94.68],
    "brent_disputed_23nov": [86.28, 86.78, 90.63],
    "brent_disputed_20nov": [92.49, 92.57],
    # ACROSS A ROLL the reported move is off the NEW contract's prior settle, which
    # is not in the front-month series. Carried here, dated by the session it is the
    # prior FOR, so the chain check uses the right base instead of failing or being
    # waived. (WTI's 22 Sep roll was handled by implying the prior; here a published
    # December settle exists, so it is typed and checked.)
    # v140: FEBRUARY'S 30 Nov settle, $90.44 (Rigzone; CappNotes; The Library), carried as brent_next_30nov in v137, moved
    # here with 1 Dec's settle: the prior that session chains from.
    "brent_roll_priors": {"2026-10-01": 98.03, "2026-11-02": 113.43, "2026-12-01": 90.44},
    # 3 Nov, ASIAN TRADE, not a settle: January at $105.25 by 0104 GMT after reports of a US
    # strike on Iran's Qeshm Island (Reuters via MarketScreener; The National, "cross $105").
    "brent_disputed_11nov": [92.76, 92.81],   # JournalArta's settle against Reuters and MLQ
    # Reuters' like-for-like front-month weekly change to 2 Oct (December vs
    # December), the honest week-on-week figure across the roll.
    # A settle with no reported move of its own, recovered from the NEXT session's
    # quotes: each [level, points change] must land on it. The 21 Sep settle was
    # recovered the same way from the 22nd's move; this makes the method a check.
    "brent_recovered": {"2026-10-06": [[101.50, 0.92], [101.51, 0.93]]},
    # EVERY SESSION'S REPORTED MOVE, like the VIX's. A single brent_chg_reported
    # field held only the latest, so the moment it rolled, the notes' historical
    # moves (+3.4% on the 24th, -2.14% on the 25th) lost their input and would have
    # traced only by coincidence. Now each is an input and each must reproduce from
    # the previous settle in the series. (2026-09-29)
    "brent_reported_moves": {"2026-09-23": 3.86, "2026-09-24": 3.4,
                             "2026-09-25": -2.14, "2026-09-28": 0.92,
                             "2026-09-29": -2.6, "2026-09-30": 0.9,
                             "2026-10-01": 4.37, "2026-10-02": -0.06,
                             "2026-10-05": -1.9, "2026-10-09": 0.42,
                             "2026-10-12": 1.8, "2026-10-13": -0.90,
                             "2026-10-14": 0.35, "2026-10-15": -0.13,
                             "2026-10-16": 3.7, "2026-10-19": -0.3,
                             "2026-10-20": -0.7, "2026-10-21": 0.03,
                             "2026-10-22": 4.0, "2026-10-23": 3.1,
                             "2026-10-26": -0.8, "2026-10-27": -1.7,
                             "2026-10-28": 1.3, "2026-11-10": -1.17, "2026-11-12": 3.3},
    # A MOVE REPORTED IN CENTS (v84) is carried in cents, not turned into a percentage no
    # source printed: CNBC's 29 Oct "fell 44 cents". Each must land on the settle exactly.
    "brent_reported_pts": {"2026-12-03": -2.39, "2026-12-02": 0.54, "2026-12-01": 4.35, "2026-11-30": 0.22, "2026-11-27": -1.13, "2026-11-26": 1.96, "2026-11-25": 3.21, "2026-11-24": 2.03, "2026-11-23": -3.20, "2026-11-20": 0.59, "2026-11-19": 0.03, "2026-11-18": -1.19, "2026-11-17": 0.70,
                           "2026-11-16": -3.40, "2026-11-13": 0.02, "2026-10-29": -0.44, "2026-10-30": 2.76, "2026-11-02": -8.66,
                           "2026-11-03": -1.17, "2026-11-04": -8.98, "2026-11-05": 3.67,
                           "2026-11-06": 0.03, "2026-11-09": -5.75, "2026-11-11": 1.27},
    "brent_disputed_4nov": [93.52, 94.62, 98.80],
    # 28 Sep: $108.83 intraday on the rejection - ABOVE the $108.75 SETTLE high of
    # 15 Sep (verified 2026-09-29: "Brent finished up $3.07 at $108.75 ... highest
    # close since May 19"), so the settle high stands and this is an intraday one.
    # A DATED RECORD, like the moves: rolling a single field to the 28th took the
    # 24 Sep $108.23 the geopolitics note still quotes off the inputs (the audit's
    # trace caught it on 2026-09-29). The latest entry is the current session high.
    "brent_session_highs": {"2026-09-24": 108.23, "2026-09-28": 108.83,
                            "2026-10-20": 111.99, "2026-10-30": 118.00},
    # 23 SEP - WITHHELD ON THE FIRST PASS, RESOLVED ON THE SECOND. Three pairs were
    # in circulation, and TWO Brent legs chained off the 22nd by their own reported
    # moves: 98.44 at -0.82% and 103.08 at +3.86%. A candidate that reproduces its
    # own percentage proves only that the arithmetic was done; it cannot pick between
    # two. What picks is DIRECTION: every post-settlement headline has oil UP and
    # "snapping a five-day losing streak" (CNBC: "rose 3.9% to close at $103.08"),
    # which 98.44 cannot be - it matches the morning reporting of a sixth down
    # session, which the settle reversed.
    # The WTI legs that "missed the 22nd by $2-5" missed nothing. The October WTI
    # contract's last trading day was 22 Sep (3 business days before the 25th), so
    # 94.59 was October's final settle and every Wednesday print was NOVEMBER. The
    # first pass chained across a contract roll, found a gap, and read it as a
    # dispute. The roll dates are now derived from the exchange rules below, and a
    # chain across a roll fails instead of passing or blocking silently.
    "brent_withheld": ["2026-10-07"],
    "brent_disputed_23sep": [98.44, 101.61, 103.08],
    "wti_disputed_23sep": [89.31, 92.16, 92.54],
    # 27 Oct, held in v76-v77 on three prints of one source each (CNBC 99.90,
    # Macrotrends 99.82, Investing.com 100.16). RESOLVED in v78: DTN's settle report
    # repeats CNBC's 99.90 with its points (-$1.86), so it is carried below.
    # The four Monday candidates, kept as the record of the dispute - and of the
    # heuristic that picked the wrong one.
    "brent_disputed": [100.06, 100.34, 101.40, 101.50],
    # (The recovered Monday settle is brent_prev below - one name for one number.
    # A separate "brent_21sep" with the same value was added and removed in the
    # same review: two inputs for one quantity is how ust_10y_peak and
    # ust_10y_intraday drifted apart.)
    # MOVED 2026-10-17: 16 Oct's $109.86 is the highest settle since 19 May, on the
    # December contract - past November's $108.75 of 15 Sep.
    # MOVED 2026-10-23: 22 Oct's $113.17, the highest close since 4 May, on December.
    # MOVED 2026-10-26: 23 Oct's $116.72, the highest close since 29 April, on December.
    # MOVED 2026-10-30: 30 Oct's $117.64, December's final settle, "the highest since the end
    # of April" (Reuters) - the source gives no exact day, so none is typed.
    "brent_high": 117.64,
    "brent_high_since": "the end of April",
    "brent_high_prev": 116.72, "brent_high_prev_date": "2026-10-23",
    # DATED, because the page hard-typed "on 10 September" against it and was wrong
    # by five days from the moment the high moved. A dated figure whose date lives
    # only in prose is a figure whose date is not maintained.
    "brent_high_date": "2026-10-30",
    "brent_closure": 130.0,    # the Hormuz full-closure level the stress row models;
                               # published so the scenario and the notes citing it
                               # cannot drift apart
    "brent_disinflation": 65.0,  # the level the bull-case row has oil mean-revert to.
                                 # Typed in that row's prose until v62, where it "traced"
                                 # only by coinciding with a 65% four-fund weight.
    # Year-ago base. brent_yoy is DERIVED from it below rather than typed, so the
    # level and the change can never drift apart the way the quoted figures did on
    # 2026-09-10. RE-ANCHORED 2026-09-24: the base had been $65.50, implied by the
    # 4 Sep pair ($96.28 at +46.99%) and never moved since - so by the 23rd the
    # "y/y" was measured against a date 19 days off the anniversary, overstating it
    # (+57.4% instead of +54.8%). Now CNBC's verified 22 Sep 2025 settle, one day
    # off, and DATED so a check can bound the drift: a week, then re-anchor.
    # RE-ANCHORED 2026-10-03, before the week bound failed: CNBC's 5 Oct 2025 story
    # has Brent "closed up 42 cents, or 0.7%, at $64.53" on Friday 3 Oct 2025 - one
    # day off the anniversary of 2 Oct, and LIKE FOR LIKE: on both dates the front
    # month was the December contract (November 2025 also expired on 30 Sep).
    # RE-ANCHORED 2026-10-10 to the exact anniversary: on 9 Oct 2025 "the December
    # Brent contract ended the session down $1.03 at $65.22" (Sprague; Reuters
    # "settling 1.6% lower") on the Gaza ceasefire - December then as now.
    # RE-ANCHORED 2026-10-15: on 15 Oct 2025 December Brent "fell 0.77% to settle
    # at $61.91", down 48 cents and $1.41 over two sessions (Dow Jones Data Talk),
    # which puts 14 Oct 2025 at $62.39 and 13 Oct at $63.32 - December then as now.
    # RE-ANCHORED 2026-10-17 to 15 Oct 2025, the settle Dow Jones reports directly
    # ($61.91, -0.77%), one day off the anniversary of 16 Oct.
    # AT ITS BOUND on 2026-10-23: against the 22 Oct settle it is seven days off. DTN
    # has 23 Oct 2025 at $65.97, +$3.38, which puts 22 Oct 2025 at $62.59 - one source,
    # by subtraction. The next roll must re-anchor or fail the week bound.
    # RE-ANCHORED 2026-10-26 to the EXACT anniversary, and the bound TIGHTENED to three
    # days. On 23 Oct 2025 Brent "rose $3.40, or 5.4%, to settle at $65.99" on the US
    # sanctions on Rosneft and Lukoil (Reuters via Yahoo, the Globe and Mail); DTN has
    # $65.97 and MEES $65.85, but MEES's own 22 Oct $62.59 plus Reuters' $3.40 is $65.99.
    # AT ITS BOUND on 2026-10-27: against the 26 Oct settle it is three days off (26 Oct
    # 2025 was a Sunday). 24 Oct 2025's $65.94 has one source (newsonair) and is not
    # carried; it would move the y/y by 0.1pp. The next roll must re-anchor to 27 Oct
    # 2025 or fail the bound.
    # RE-ANCHORED 2026-10-28 to the EXACT anniversary of the 27 Oct settle: on 27 Oct 2025
    # December Brent "settled down 32 cents at $65.62" as OPEC+ output plans outweighed
    # US-China trade hopes (Sprague Energy; Reuters via Investing.com / Oil and Gas 360).
    # 65.94 - 0.32 = 65.62, which also chains the single-source 24 Oct. EIA's spot 65.52
    # is a different basis.
    # RE-ANCHORED 2026-11-03 (v88) for the 2 Nov settle, whose anniversary (2 Nov 2025) was a
    # Sunday: on Friday 31 Oct 2025 "Brent crude futures settled at $65.07 a barrel ... up 7
    # cents" (Reuters' OPEC+ story via CNBC, Yahoo and Hargreaves Lansdown), two days off. It
    # was December 2025's last day, so the base is the front month as quoted that day, as
    # every settle in the series is; January 2026's own quote for the 31st and the 3 Nov 2025
    # settle (one day off) were not found in two sources.
    # The week bound let v67 compare 22 Oct 2026 with 15 Oct 2025 ($61.91) when 22 Oct
    # 2025 was $62.59: +82.8% y/y published against +80.8% on the anniversary. A base
    # one week off is fine for a slow series and wrong for one that moved 5.4% in a day.
    # v93: HELD PAST ITS BOUND, AND SAID SO. With Brent at 4 Nov the 31 Oct 2025 base is four days
    # off the anniversary, one past the three-day limit; no 1-7 Nov 2025 settle was found in two
    # sources (investing.com and FRED, which carry the series, are blocked to the review). The
    # check passes only while the page names the base's own date beside the y/y.
    # RE-ANCHORED 2026-11-10 (v98), ending the flag: for the 9 Nov settle, whose anniversary (9 Nov
    # 2025) was a Sunday, the base is Monday 10 Nov 2025 - "Brent crude for January delivery
    # increased by 43 cents, or 0.68 percent, to settle at 64.06 dollars a barrel" (Xinhua; Reuters,
    # via Pipeline & Gas Journal, the same 43 cents) - one day off, and January then as now. The
    # 31 Oct 2025 base ($65.07) had been past its three-day bound since v93. With the 10 Nov 2026
    # settle carried it is the exact anniversary.
    # RE-ANCHORED 2026-11-17 (v110): the 16 Nov 2026 settle's anniversary was a Sunday, and the
    # 10 Nov 2025 base would sit six days off. Friday 14 Nov 2025, two days off and January then as
    # now: "Brent crude futures settled up $1.38, or 2.19%, at $64.39" after a Ukrainian strike paused
    # Novorossiysk's exports (Reuters, via EnergyNow and Yahoo Finance; the Al Attiyah Foundation's
    # weekly energy review of 15 Nov 2025). Monday 17 Nov 2025's $64.20 (-19 cents) is in one wire.
    # RE-ANCHORED 2026-11-21 (v117): with the 19 Nov 2026 settle carried, the 14 Nov 2025 base sat five days
    # off. Wednesday 19 Nov 2025 is the exact anniversary, January then as now: "Brent crude futures fell
    # US$1.38, or 2.1%, to settle at US$63.51 a barrel" on a US push to end the war in Ukraine (Reuters, via
    # The Star); the next session's "slipped 0.20% to settle at $63.38" (Bloomberg, via Rigzone) chains from it.
    # RE-ANCHORED 2026-11-29 (v136): with the 27 Nov 2026 settle carried, the 19 Nov 2025 base sat eight days off.
    # Friday 28 Nov 2025 is a day off the anniversary (27 Nov 2025 was Thanksgiving), January then as now: "the
    # front-month January contract settled down 14 cents, or 0.22%, at $63.20" (Reuters, via The Star; Xinhua). The
    # National's $62.38 is February's.
    # RE-ANCHORED 2026-12-03 (v140): with the 2 Dec 2026 settle carried, the 28 Nov 2025 base sat four days off. Tuesday 2 Dec
    # 2025 is the exact anniversary, February then as now (January 2026 expired on 28 Nov 2025): "Brent crude futures settled
    # 72 cents lower, or 1.14%, at US$62.45 a barrel" on doubts over a Russia-Ukraine deal (Reuters, via The Star; Yahoo
    # Finance's BZ=F history, 62.45).
    "brent_yr_ago": 62.45,
    "brent_yr_ago_date": "2025-12-02",
    "brent_yr_ago_bound_d": 3,
    # HORMUZ. Two different things get measured here and they do not agree, so both
    # are carried. VESSEL COUNTS differ ~5x across sources because they count
    # different things; OIL VOLUME is what actually reaches this portfolio, through
    # the Brent price. Until 2026-09-12 this model published only the vessel count
    # and called it a "~93% shutdown", which described a supply collapse its own
    # Brent input contradicted.
    # PortWatch publishes WEEKLY, on Tuesdays, so this reading is structurally a
    # few days behind and carrying it undated let it go fourteen days stale: 6 was
    # the 6 September count and was still here on the 19th. Both the reading and
    # its date are inputs now, and a check bounds the gap.
    # REFRESHED 2026-11-01 (v87), on the day the 18 Oct reading reached its two-cycle bound:
    # PortWatch's newest published day is 25 Oct, 2 transits against the 85 baseline (Straits
    # Daily Brief, 29 and 31 Oct briefs).
    # REFRESHED 2026-11-10 (v98), a day past the two-cycle bound the 25 Oct reading reached on
    # 8 Nov: PortWatch's newest published day is 1 Nov, 1 transit against the 85 baseline, 4.4 a
    # day over the week to it (Straits Daily Brief, 10 Nov; hormuz.now's traffic page).
    # REFRESHED 2026-11-12 (v100), three days before the 1 Nov reading's two-cycle bound: PortWatch's
    # newest published day is 8 Nov, 3 transits against the 85 baseline, 3.9 a day over the week to it
    # (Straits Daily Brief, 11 and 12 Nov; hormuz.now's FAQ).
    # REFRESHED 2026-11-21 (v121), a day before the 8 Nov reading's 14-day bound: PortWatch's newest published
    # day is 15 Nov, 2 transits against the 85 baseline (Straits Daily Brief, 19 Nov; hormuz.now's traffic
    # table, its PortWatch column). hormuz.now's own AIS count for the day, 6, is another measure, not carried.
    # REFRESHED 2026-11-29 (v136), on the 15 Nov reading's 14-day bound: PortWatch's newest published day is 22 Nov, 1
    # transit against the 85 baseline, 2.7 a day over the week to it (the Straits Daily Brief, 28 Nov; hormuz.now's
    # traffic page). Elestrecho's 3 a day for the week is another measure.
    "hormuz_transits": 3,          # v145: IMF PortWatch, 29 Nov - 3 transits, the 7-day average 1.7 (MacroMicro; straits.live; hormuz.now); 1 on 22 Nov
    "hormuz_transits_date": "2026-11-29",
    # v145: CENTCOM's count of commercial vessels its forces have turned back from Iran's ports under the blockade (Gulf News,
    # 4 Dec); the New York Times' count (2 Dec, citing US officials) of ships hit leaving the Strait under US escort in the
    # second half of November, which the Pentagon disputes (Gulf News; Business Standard; National Security Journal).
    "centcom_turned_back": 163, "nyt_escorted_ships_hit_nov": 15,   # latest published day (Straits Daily Brief, 28 Nov; hormuz.now)
    "hormuz_transits_cadence_d": 7,   # weekly Tuesday publication
    "hormuz_baseline": 85,         # pre-crisis transits/day, SAME PortWatch basis
                                   # (measured 28 Feb 2025 - 27 Feb 2026)
    # v144: Lloyd's 14 a day (week to 23 Aug, cargo over 10,000 dwt) and the US government's "around 30" RETIRED with the
    # note's vessel-count range: three months old, and the note now reads PortWatch beside Kpler's volume.
    # Goldman's OWN pair, kept together. Mixing their 15.5 with a 20.0 baseline taken
    # from a different (Hormuz-transit-only) source gave a 22% loss, which flatly
    # contradicts Goldman's own "two-thirds of pre-war" headline. Their note says
    # exports are 15-16 mb/d and "still 7 to 8 mb/d below pre-conflict", so their
    # baseline is ~23, and 15.5/23.0 = 67% - two-thirds, as stated. Two measures of
    # the same strait are not interchangeable just because both are in mb/d.
    "hormuz_flow_now": 15.5,       # mb/d Gulf crude+products, Goldman 28 Aug (15-16)
    "hormuz_flow_gap": 7.5,        # mb/d still below pre-conflict, Goldman (7-8)
    "hormuz_flow_prewar": 23.0,    # mb/d, = 15.5 + 7.5, Goldman's implied baseline
    "hormuz_flow_trough": 5.5,     # mb/d, March trough (5-6)
    # The flow reading's OWN date. It matters more than usual now: Goldman's
    # two-thirds was measured on 28 August, and on 11 September drone strikes
    # launched from Iraq hit Saudi Arabia's East-West (Petroline) pipeline, which
    # Riyadh then shut. That pipeline was carrying roughly 5 mb/d to the Red Sea
    # port of Yanbu specifically to BYPASS Hormuz - so a material part of the
    # recovery Goldman measured has since been taken out, and the 15.5 figure is
    # stale in a knowable direction. No post-shutdown flow number has been
    # published, so none is invented here.
    # GOLDMAN'S OWN SERIES, RE-READ (29-30 Sep, Bloomberg/gCaptain): Persian Gulf oil
    # exports, dark flows included, "recovered to 23.3 mb/d over the last week, a
    # level in line with the 2025 average" - against the 23.0 pre-war baseline their
    # 28 Aug note implied. JPMorgan, separately: Middle East CRUDE exports 17.5 mb/d,
    # 98% of pre-war, but PRODUCTS only 58%. Carried as their own fields; the 28 Aug
    # pair above is the prior reading and stays as the record.
    "petroline_bypass": 5.0,       # mb/d rerouted via the pipeline before the strike
    # The STRIKE and the SHUTDOWN are different days and the model's notes had been
    # conflating them. Accounts also disagree on the strike: one dates the pumping
    # station hit 10 Sep, another says "last Thursday" (the 11th) from a 18 Sep
    # story. The shutdown is corroborated; the strike date is recorded as disputed
    # rather than silently picked, because nothing downstream depends on it.
    # REPAIR, which the model had no view of at all - so "still shut" was carrying
    # an implied permanence the reporting does not support. Aramco is bypassing the
    # damaged section, targeting half capacity within days and full in about six
    # weeks (16 Sep); regional officials cited by AP on 18 Sep put repairs at three
    # to five weeks with only partial flows during the work. Both are INTENTIONS
    # and ESTIMATES, not deliveries: no Saudi crude had left Yanbu since 11 Sep.
    "petroline_target_pct": 50,
    # Kpler's independent read, and a check on the 5.0 carried above: it puts the
    # Yanbu export loss at 2.5-2.7 mb/d, which is about half of 5.0 - consistent
    # with a line running at the ~50% Aramco is targeting.
    "yanbu_loss_lo": 2.5, "yanbu_loss_hi": 2.7,
    # RESTARTED 22 Sep (three sources briefed on it, via Reuters). Running "well
    # below normal throughput": a couple of days to reach 40%, and six to eight
    # weeks to full - a longer tail than Aramco's own six-week target of the 16th.
    # One cargo was scheduled to load at Yanbu that day, for China. These are the
    # first DELIVERIES rather than intentions: the pipe is moving oil again.
    # The same report dates the shutdown 13 Sep; 11 Sep is carried because it is
    # the contemporaneous report and matches Yanbu going dry that day. Recorded,
    # not resolved by picking.
    # v144: petroline_restart and yanbu_first_cargo (both 22 Sep) RETIRED with the note's September narrative.
    # SAUDI CRUDE EXPORTS, the newest VOLUME reading (2026-09-26). Two trackers,
    # one direction: Bloomberg tanker-tracking has September heading for 5.28
    # mb/d, Kpler (via CNBC, 25 Sep) 6.0 - both the highest since the war began,
    # rerouted through Hormuz on the US-escorted channel off Oman. August was 3.1
    # (Kpler, via AzerTac) to 3.4 (CNBC). The growth note had carried "Saudi
    # output is still down ~1.9 mb/d" - August's PRODUCTION drop (6.2 mb/d, -23%
    # m/m), undated and in the present tense a month on; its 1.9 traced only to an
    # unrelated Japanese CPI figure.
    # 28 Sep (Reuters, Kpler): Saudi on track for ~5.4 mb/d in September - inside
    # the range - but AUGUST at 2.446 mb/d, below the 3.1-3.4 carried; the August
    # range is widened to the sources rather than one picked.
    # THE REGION'S VOLUME, the newest and broadest reading (Reuters/Kpler, 27-28
    # Sep): Saudi, UAE, Iraq, Oman, Qatar, Kuwait and Iran together exported 12.8
    # mb/d in September, the most since the war began, against 18.8 in February;
    # exports via Hormuz ~7.4 mb/d. And the pipeline: exports via the East-West
    # line resumed on 28 Sep at ~3.5 mb/d (Bloomberg), half its 7.0 capacity.
    # MONDAY 28 SEP, INTRADAY ONLY - after Washington rejected Iran's seven-day
    # plan on the 26th, Brent traded higher, but the snapshots disagree (+1.74% to
    # $106.14 in one, +4% to ~$108.48 in another) and neither is a settle. So no
    # level or move from Monday is quoted or carried: the note says only that
    # Brent traded higher. See CLAIMS.
    # THE WEEK'S ESCALATION, as facts: Rubio told Iran's UN delegation on Monday
    # 28 Sep to leave New York (it flew to Doha early on the 29th; Iran says it left
    # on schedule); a tanker was hit by an "unknown projectile" in the Strait on
    # 2 Oct (UKMTO: small fire, blackout, no casualties), after strikes on 29 Sep and
    # 1 Oct; a third US carrier group was reported heading to the region (WSJ,
    # 1 Oct). And the other side: Washington sent a counter-proposal through Qatar,
    # which Araghchi put to Iran's cabinet.
    # CHINA halted gasoline, diesel and jet fuel exports beyond Hong Kong and Macau
    # "until further notice" (1 Oct) - a PRODUCTS shock for Asian importers, the
    # Philippines among them, separate from crude volume.
    # US SPR: DOE offered the LAST 40 million barrels of the 172m-barrel release
    # (bids due 6 Oct; exchange, not sale), leaving the reserve under 284 million
    # barrels, the lowest since 1982.
    # 5-6 OCT. Saudi Aramco cut November Arab Light to Asia to $5 BELOW the
    # regional benchmark, from $2 below - a six-year low, where traders expected a
    # rise: producers racing for market share as Hormuz flows return. The energy
    # minister put East-West pipeline flows at 5.8 mb/d (6 Oct), from ~3.5 on
    # 28 Sep. The G7 plans a 100-million-barrel crude-and-diesel release. And
    # against all of it: UKMTO logged nine attacks in the Strait in October by
    # the 6th - half September's whole-month total - and on 5 Oct the IRGC
    # turned a tanker back off Khasab under threat of attack. Qatar is working
    # with China to restart talks; Iran's president called talks with the US
    # "meaningless".
    # 7-9 OCT. Reuters counted at least 12 tankers attacked between 28 Sep and
    # 5 Oct, the most intense week of the war; a chemical tanker was hit off Qatar
    # on 7 Oct with crew casualties (UKMTO), and another struck and set on fire
    # east of Fujairah on 8 Oct. Hurricane Isaias shut in more than 70% of US Gulf
    # crude output by 9 Oct. The President said on 8 Oct the US would not strike
    # Iran before the 3 Nov midterms, after The Atlantic reported the White House
    # had asked for strike options; on 9 Oct he called talks "productive". China
    # resumed refined-fuel exports after its Golden Week halt.
    # 12-15 OCT. The Singapore-flagged container ship GFS Pride sank after a
    # projectile strike on 13 Oct (crew of 21 evacuated); GFS Giselle was hit on
    # the 14th. Reuters: more than 20 vessels, mostly tankers, attacked in October
    # by the 14th. Houthi missiles hit Saudi Aramco's Dhahran headquarters on the
    # night of 13 Oct. Kpler: crude through Hormuz 8.5 mb/d in the week to 12 Oct,
    # nearly 40% below pre-war. IEA (10 Oct): Hormuz flows rose 3.7 mb/d to 10.9
    # mb/d in September. Iran called the US reply to its ceasefire plan
    # "insufficient" (11 Oct).
    # 16 Oct (CNBC citing Kpler): Hormuz shipments 9.4 mb/d in the week to Wednesday
    # 14 Oct, "about 70% of the average before the Iran war"; Middle East shipments
    # including the bypass pipelines ~14 mb/d, nearly 20% below. Up from 8.5 mb/d
    # (week to 12 Oct, "nearly 40% below"). A "68% cut" in one weekly review could
    # not be traced to any source and is not carried.
    # 21 Oct (Kpler via Bloomberg, Seeking Alpha / TradingView, The National, WSJ):
    # in the week to 18 Oct, oil through Hormuz INCLUDING Gulf of Oman transfers was
    # about 14 mb/d, 82% of pre-war (preliminary); the Gulf's exports by every route
    # were above 24 mb/d against 23.3 pre-war. Bloomberg: the October-to-date average
    # is still below pre-war. NOT like-for-like with the 9.4 mb/d crude-only reading
    # of the week to 14 Oct (history here; retired as an input in v90, nothing read it), not a trend.
    "hormuz_crude_kpler": 14, "hormuz_crude_kpler_week": "2026-10-18",
    "gulf_exports_kpler": 24, "gulf_exports_prewar": 23.3,
    # 16-17 Oct: two tankers attacked 68-78 nm northeast of Al Jubayl, Saudi
    # Arabia (UKMTO; one by an RPG from a small boat); the IRGC says the Strait is
    # "closed" and a supertanker hit a mine, CENTCOM that traffic continues. Iran
    # sent a seven-day reopening plan via Qatar. The US is weighing easing
    # sanctions on "shadow fleet" tankers to cut freight costs (Reuters, 15 Oct).
    # 17-20 OCT. The IRGC says a supertanker carrying more than 2m barrels hit a
    # naval mine south of the Strait and exploded (17 Oct; vessel unnamed, nothing
    # independent). On 19 Oct the Houthis claimed strikes on Riyadh and Abha
    # airports, Aramco at Yanbu, Shaybah and Saudi naval forces - unconfirmed by
    # Riyadh - and Saudi Arabia postponed next week's investment conference. Kpler:
    # at least 18 vessels fired on in two weeks (CNBC, 20 Oct). On 20 Oct Qatar and
    # Pakistan put a compromise to both sides (Al-Araby; Israel's Channel 12 says
    # the US approved and Iran gave preliminary consent); a diplomat told Bloomberg
    # a deal is not close. Lavrov was in Tehran on the 19th. The US waived the new
    # Russia sanctions and tariffs on 16 Oct for a 60-day review.
    # 21 Oct: Iran's speaker Ghalibaf said Tehran would not trust Washington until
    # its conditions for reopening the Strait were met; CENTCOM called the IRGC's
    # mine claims false. Brent rose about 1.5% in Asian trading (CNBC, AA).
    # 22 Oct: the US ordered non-emergency diplomats and families out of Saudi Arabia
    # after Houthi strikes - an attack on King Fahd International Airport in Dammam
    # killed one and injured eight, and a drone on an Aramco-run field killed two
    # (Reuters via NewsNation, ThePrint, Haaretz). The New York Times reports US and
    # Israeli plans for renewed strikes on Iran after the midterms (CNBC); indirect
    # talks continue.
    # UPDATED 2026-10-23: the Saudi civil aviation authority raised the airport toll
    # to two dead, eight injured; the energy ministry has two contractors, a Filipino
    # and a Nepali, killed by drone debris at the Shaybah field - four dead and ten
    # injured in all (Arab News; Dawn). Aramco then ordered the first full evacuation
    # of its Dhahran headquarters since fighting resumed in July (Reuters via Detroit
    # News, Business Recorder). The 22 Oct Asian-session Brent move (+1.7%) is gone
    # from the notes now that the day's settle is carried, and from the inputs.
    # BusinessWorld poll (20 Oct, "Inflation risks to keep BSP hawkish"): 20 of 22
    # analysts expect +25bp to 5.25% on 22 Oct, the other two +50bp.
    "bsp_poll_hike": 20, "bsp_poll_n": 22,
    "hormuz_kpler_pct_of_prewar": 82,       # Kpler's own figure, week to 18 Oct
    "hormuz_crude_kpler_below_pct": 18,     # = 100 - 82, the loss the page quotes
    # THE QUEUE, on a stated basis and as a SERIES. 436 was a 30 August reading on
    # an undisclosed basis and sat here for three weeks. These three are one
    # source, one methodology, one daily snapshot time: AIS-visible vessels holding
    # position away from berth in the Hormuz and Gulf watch box, excluding ships
    # within 25 km of a working port. Three points, because two would have let this
    # note call 369 -> 357 a drawdown; 376 the next day says it is oscillating.
    # EXTENDED 2026-09-26 from the same brief: 401 (21st), 443 (22nd), 407 (25th),
    # 422 (26th). "One daily snapshot time" above was NOT true: the briefs stamp
    # their counts at different hours (11:49 UTC on the 21st, 02:49 UTC on the
    # 25th), so these are intraday snapshots and only the RANGE carries meaning.
    "hormuz_queue": [("2026-09-18", 369), ("2026-09-19", 357), ("2026-09-20", 376),
                     ("2026-09-21", 401), ("2026-09-22", 443), ("2026-09-25", 407),
                     ("2026-09-26", 422), ("2026-09-27", 262), ("2026-09-28", 233),
                     ("2026-10-02", 147), ("2026-10-06", 242),
                     ("2026-10-07", 206),    # 02:50 UTC each
                     # EXTENDED 2026-11-01 (v87) from the 29 Oct brief: "35 ... holding
                     # position away from berth, down from 139 on October 11" - its stamps
                     # not given, so, like the rest, read only as a range.
                     ("2026-10-11", 139), ("2026-10-29", 35)],
    # That reading is now OUT OF DATE and was carried too long: through 2026-09-18
    # this comment still said the VIX had "fallen BACK toward the 2026 low", which
    # widened the gap to the futures curve. It did the opposite. Spot ran to 17.20
    # on 15 Sep and settled 15.44 on the 18th, so realised volatility has spent a
    # fortnight CLOSING the gap to the strip from below.
    # 5 Sep 2026 was a SATURDAY. One aggregator reported a "5 Sep close of 14.53";
    # there is no such close, and it was discarded. Friday 4 Sep is the last print
    # that belongs to the curve's quote date.
    # THE CURVE'S t=0. This is the spot that belongs to VIX_QUOTE_DATE, and it must
    # stay paired with the futures strip below: the bootstrap integrates forward
    # variance from spot through the strip, so a spot from one date and a strip
    # from another is not a term structure, it is two half-curves glued together.
    # RE-QUOTED 2026-10-03, the day before the 4 Sep strip hit its 30-day stop: the
    # curve is now the 2 Oct close, so its spot is 2 Oct's 15.31 - the same number
    # as the latest close, legitimately, because the strip and the spot are one
    # market close again. The check that guarded against silent replacement now
    # tests the stronger thing: the curve's spot is the close ON its quote date.
    # RE-QUOTED 2026-10-10 to the 5 Oct settlements - see vix_futs_levels.
    # RE-QUOTED 2026-10-21 to the 20 Oct settlements - see vix_futs_levels.
    # RE-QUOTED v117 (2026-11-21) to the 19 Nov settlements - see vix_futs_levels.
    "vix_spot": 28.44,         # 19 Nov close (Thursday) - the curve's own spot
    # AN INDEPENDENT READ ON THE SAME SHAPE. VIX3M is a market-published constant-
    # maturity 3-month implied vol - it is not an input to the bootstrap, so the
    # ratio it implies is a free test of whether the forward-variance integration
    # produces a term structure the market would recognise. Both legs are from one
    # source on one date, and the published IVTS reproduces from them exactly
    # (15.84 / 18.60 = 0.8516), which is why the pair is trusted.
    # RE-READ 2026-10-03: VIX3M 18.58, published with a VIX3M/VIX ratio of 1.13 -
    # which reproduces from 18.58 / 16.39, the 1 OCT close, not from 2 Oct's 15.31.
    # The pair is trusted on the same test as the 11 Sep one (18.60 / 15.84, kept
    # in CLAIMS): its published ratio reproduces from its own two legs. So it is
    # dated 1 Oct, the date its spot belongs to.
    # RE-READ 2026-10-10: FRED's VXVCLS has VIX3M 17.72 on 7 Oct, with the VIX at
    # 15.08 that day. An observation AFTER the strip's quote date, which the old
    # pair was not: 18.58 / 16.39 was 1 Oct, a day BEFORE the 2 Oct strip, and a
    # check cannot test a curve against a market it predates.
    # RE-READ 2026-10-17: thetrading.tools has VIX3M 18.49 with the VIX at 16.46 on
    # 15 Oct (ratio 0.8902, day 133 of contango). Cboe's 15 Oct settlements carry
    # the October future at 17.42, against the strip's 17.46 - the front of the
    # 5 Oct strip still held on the 15th. None found for 16 Oct.
    # RE-READ 2026-10-20: FRED's VXVCLS has VIX3M 19.60 on 19 Oct, with the VIX at
    # 18.44 - the 5 Oct strip read -7.19% against it.
    # RE-READ 2026-10-21: thetrading.tools has VIX3M 18.99 with the VIX at 17.31 at
    # the 20 Oct close (IVTS 0.9115 = 17.31 / 18.99) - the same close as the
    # re-quoted strip below.
    # RE-READ v117: VIX3M 27.03 at the 19 Nov close (Cboe's VIX3M dashboard, its previous close on the 20th;
    # Options Analysis Suite's term structure, VIX9D 29.26, VIX 28.44, VIX3M 27.03, VIX6M 26.85) - the same
    # close as the re-quoted strip, the curve inverted from nine days to six months. Yahoo's 28.09 for
    # 20 Nov is in one source and has no strip beside it.
    "vix3m": 27.03, "vix3m_spot": 28.44, "vix3m_date": "2026-11-19",
    "vix6m_19nov": 26.85,
    # SPOT HISTORY, newest last. This replaced a sprawl of one-off fields -
    # vix_latest / vix_next_close / vix_prev_close / vix_prev / vix_spike - that had
    # grown around a single two-day episode and did not generalise: adding the
    # 14-15 Sep closes would have needed another pair of them. One list, everything
    # else derived from it. Each close is a CONFIRMED session close; the chain is
    # self-checking because each day's percentage move must reproduce the next
    # day's level. (Refactor 2026-09-16.)
    "vix_history": [
        ("2026-09-02", 16.34),   # Hormuz spike close
        ("2026-09-03", 15.20),
        ("2026-09-04", 14.32),   # the curve's quote date
        ("2026-09-09", 16.46),
        ("2026-09-10", 17.84),   # broke a 28-session 14-17 range
        ("2026-09-11", 15.84),
        # 14 Sep is solid: 15.84 x 1.0795 = 17.10, and the session after Friday the
        # 11th is Monday the 14th. One outlet dated that same +7.95% move to the
        # 15th; the arithmetic chain off a confirmed close settles it.
        ("2026-09-14", 17.10),   # +7.95%
        # 15 and 16 Sep were WITHHELD on 2026-09-16 because the figures reported for
        # the 15th - "16.93, down 0.27 or -1.57%" - could not chain off a 17.10
        # prior. They were real; they were mis-dated. Those figures belong to the
        # 16th, and the missing link is a 17.20 close on the 15th, against which
        # -0.27 and -1.57% both reconcile exactly. The chain discipline held: the
        # numbers were not published until they could be made to add up.
        ("2026-09-15", 17.20),
        # 16 SEP ONWARD WAS MISDATED, AND IT CHANGED THE STORY. Corrected 2026-09-25.
        # 16.93 ("-0.27, -1.57%") was a PRE-DECISION intraday quote, not the close:
        # the index "rose 3% to 17.71" on Fed day. From the 17th every close had been
        # filed one session late - 15.44 under the 18th, 14.81 under the 21st, 14.87
        # under the 22nd, 14.21 under the 23rd - which is why the two 17 Sep
        # descriptors ("nearly 13%", "-12.8%") "did not reconcile": both are the
        # 17th's move off 17.71, and they reproduce it exactly. On the right dates
        # EVERY reported move chains off the previous close:
        #   17.20 x 1.0297 = 17.71   (16th, "rose 3%")
        #   17.71 x 0.8718 = 15.44   (17th, "-12.8%")
        #   15.44 x 0.9592 = 14.81   (18th, "-4.08%"; ALFRED/VIXCLS has 14.81 on the 18th)
        #   14.81 x 1.0041 = 14.87   (21st, "+0.41%")
        #   14.87 x 0.9556 = 14.21   (22nd, "-4.44%", a 21-session low)
        #   14.21 x 1.0683 = 15.18   (23rd, "rose 7%")
        #   15.18 + 0.49   = 15.67   (24th, "+0.49, +3.23%")
        # The page's "VIX fell on the day yields jumped" was the misdating talking:
        # on 23 Sep the VIX ROSE 6.8% with the 10-year's jump, the ordinary pairing.
        ("2026-09-16", 17.71),   # +2.97%, Fed day
        ("2026-09-17", 15.44),   # -12.82%, post-Fed relief rally (one report: 15.42)
        ("2026-09-18", 14.81),   # -4.08%, triple witching
        ("2026-09-21", 14.87),   # +0.41%
        ("2026-09-22", 14.21),   # -4.44%, a 21-session low
        ("2026-09-23", 15.18),   # +6.83%, with the 10-year's biggest jump since April 2025
        ("2026-09-24", 15.67),   # +3.23%
        # CORRECTED 2026-09-28 from 14.85 / -5.24%, which came from ONE unattributed
        # search summary and was published in v41. Three sources give 14.87,
        # "-0.80, -5.11%", day range 14.68-15.94 (Portfolio Terminal, PC Thematic,
        # Zacks): 15.67 - 0.80 = 14.87. Both pairs reproduce from 15.67, so the
        # chain check could not pick; the count and the points descriptor did.
        ("2026-09-25", 14.87),   # -0.80 / -5.11%
        # 28 SEP RESOLVED 2026-10-03, by the NEXT session: Zacks' 29 Sep recap has the
        # index "up 8.1% to 16.07", and Tuesday's "down 0.2% to 16.04" chains off 16.07
        # (16.07 x 0.998 = 16.04) but not off the rival 16.30, from which 16.04 would
        # be -1.6%. Two sources plus the chain, against one.
        ("2026-09-28", 16.07),   # +1.20 / +8.07%
        ("2026-09-29", 16.04),   # -0.2% (Zacks)
        ("2026-09-30", 16.34),   # +1.9% (Zacks); thetrading.tools 16.3
        ("2026-10-01", 16.39),   # +0.3% (Zacks)
        # 2 Oct: "down 6.59% (-1.08)" to 15.31 - 16.39 - 1.08 = 15.31. A substack
        # brief printed -6.53%, which does not reproduce from 16.39 and is not carried.
        ("2026-10-02", 15.31),
        ("2026-10-05", 15.52),   # +1.4% (Zacks)
        ("2026-10-06", 15.01),   # -0.51 / -3.29% (Zacks)
        ("2026-10-07", 15.08),   # +0.47% (Investing.com historical)
        ("2026-10-08", 15.41),   # +2.19% (Investing.com; StreetStats 15.41 from 15.08)
        # 9 Oct: "14.84, down 0.57 (-3.70%)" (Cboe, Yahoo, Investing.com). Vista's
        # weekly recap had 14.82 / -0.59 off the same 15.41; three sources to one.
        ("2026-10-09", 14.84),
        ("2026-10-12", 15.21),   # +2.49% (FRED VIXCLS, Investing.com)
        ("2026-10-13", 15.27),   # FRED VIXCLS; +0.39% derived from the two closes
        ("2026-10-14", 16.87),   # +1.60 / +10.48% on the CPI (Yahoo, Investing.com)
        ("2026-10-15", 16.46),   # FRED VIXCLS, thetrading.tools; -2.43% derived
        # 16 Oct: "+3.53 (+21.45%)" to 19.99 (Investing.com, Yahoo), intraday 22.31,
        # above 22 for the first time in four months (CNBC) on the AI sell-off.
        ("2026-10-16", 19.99),
        # 19 Oct: 18.44, -7.75%, range 17.39-18.93 (Investing.com historical,
        # Bloomberg 4:15pm; The Daily Macro Brief). A 17.72 "-2.27" print was
        # intraday.
        ("2026-10-19", 18.44),
        # 20 Oct RESOLVED 2026-10-21: 17.31, -6.13% (CappNotes' Closing Look, PC
        # Thematic, Cboe's own spot 17.31). 18.44 x (1 - 0.0613) = 17.31. The single
        # market summary's 17.60 was WRONG - withholding it was right.
        ("2026-10-20", 17.31),
        # 21 Oct 16.68, -0.63 (-3.64%) (Bloomberg VIX:IND at 4:15pm; Yahoo; PC
        # Thematic). Cboe's page shows 16.68 with a 0.00% change field, a display slip.
        ("2026-10-21", 16.68),
        # 22 Oct 19.03, +2.35 (+14.09%) (Cboe's own page; Yahoo, stamped 4:31pm;
        # Volatility Therapy). 16.68 + 2.35 = 19.03. Investing.com's 18.84 is not
        # carried: the same table has the 10-year at 5.065% on a day every other source
        # has it near 4.96%. Intraday high 20.30 (Investrade).
        ("2026-10-22", 19.03),
        # 23 Oct 19.45, +0.42 (+2.21%) (Yahoo, stamped 3:15pm CDT; Investing.com: open
        # 19.18, range 18.87-20.66; Saxo). 19.03 + 0.42 = 19.45. A Nordfx line with 19.0
        # (+14%) is the 22nd's move.
        ("2026-10-23", 19.45),
        # 26 Oct 18.39, -1.06 (-5.45%) (Yahoo's history, open 19.66, range 17.79-19.84;
        # Investing.com; Cboe's own spot 18.39). 19.45 - 1.06 = 18.39. AD HOC News' 18.30
        # (-5.9%) is the one outlier and is not carried; the v72 pass withheld this
        # close the same evening, when the figures still ran from 18.2 to 19.5.
        ("2026-10-26", 18.39),
        # 27 Oct 17.52, -0.87 (-4.7%) (Cboe's own spot 17.52; AD HOC News, the same close
        # and prior). 18.39 - 0.87 = 17.52. Doug's Daily Diary has 17.51 (-4.79%), a cent
        # apart, and is kept as disputed, not carried.
        ("2026-10-27", 17.52),
        # 28 Oct 16.91, -0.61 (-3.48%), after the Fed held (Cboe's own spot; Yahoo Finance's
        # close; CNBC, prior 17.52; PC Thematic "cooled to 16.91, from 17.52"). 17.52 - 0.61 =
        # 16.91. One recap's 16.83 is not carried; Investing.com's 17.32 and Bloomberg's 17.41
        # are intraday snapshots (13:32 ET for Bloomberg).
        ("2026-10-28", 16.91),
        # 29 Oct 17.20, +0.29 (+1.71%), as Alphabet's quarter hit tech (AD HOC News, range
        # 16.21-17.36; Investing.com's table; PC Thematic "ticked up to 17.20 from 16.91";
        # CappNotes). 16.91 + 0.29 = 17.20.
        ("2026-10-29", 17.20),
        # 30 Oct 19.42, +2.22 (+12.91%), as the tech sell-off deepened (Yahoo Finance's close;
        # Cboe's own page, 19.42 and +12.91%). 17.20 + 2.22 = 19.42. Investing.com's 18.97 is
        # an earlier snapshot; an intraday 23.93 (below) took out the 16 Oct high.
        ("2026-10-30", 19.42),
        # 2 Nov 21.15, +1.73 (+8.91%), back above 20 as the Nasdaq fell and hedging rose before
        # the midterms, though the Dow gained (Cboe's own page, 21.15 against a 19.42 close and
        # +8.91%; Yahoo Finance's close; CNBC's quote page has it as the previous close on the
        # 3rd). 19.42 + 1.73 = 21.15. AD HOC News' 18.73 (-3.55%) is against all three.
        ("2026-11-02", 21.15),
        # 3 Nov 20.83, -0.32 (-1.51%), RESOLVED in v93 by Cboe's own page (its "Close" 20.83 on
        # the 4th) with Yahoo's close, StreetStats and The Industry Spread's 20.834 - and AD HOC
        # News' own 4 Nov story chains from 20.83. 21.15 - 0.32 = 20.83. The 20.29, 20.44 and
        # 20.51 of the v92 dispute were pre-final prints (vix_disputed_3nov keeps them).
        ("2026-11-03", 20.83),
        # 4 Nov 16.61, -4.22 (-20.26%), as the vote's hedges came off with stocks up and oil down
        # (Cboe's page, 9:15 pm ET; Motley Fool via Yahoo, 16.61 -4.22). 20.83 - 4.22 = 16.61.
        # AD HOC News' 17.89 (-14.11%) at 4:32 pm and Yahoo's "-17.27%" are against them
        # (vix_disputed_4nov).
        ("2026-11-04", 16.61),
        # 5 Nov 28.18, +11.57 (+69.66%), as the AI sell-off took the Nasdaq into correction
        # (Yahoo Finance's market news; AD HOC News, "VIX closes at 28.18 after 69.66% surge";
        # CappNotes; Saxo's options brief). 16.61 + 11.57 = 28.18. AD HOC News' earlier "jumps
        # 38.05% to 22.93" is an intraday print (vix_disputed_5nov).
        ("2026-11-05", 28.18),
        # 6 Nov 25.64, -2.54 (-9.01%). WITHHELD in v95 and v97 on six conflicting reports, and
        # SETTLED in v98 on the primary: Cboe's own VIX page (its 9 Nov snapshot, 9:15 pm ET)
        # gives a previous close of 25.64, as do CappNotes, Yahoo Finance, Saxo's 9 Nov options
        # brief and AD HOC News' second report. 28.18 - 2.54 = 25.64. The other five prints stay
        # in vix_6nov_reports.
        ("2026-11-06", 25.64),
        # 9 Nov 19.92, -5.72 (-22.31%), the first close under 20 since the sell-off, as stocks had
        # their best day since April (Cboe's page, 9:15 pm ET; CappNotes; the Weekend Spread; AD HOC
        # News, citing Moomoo). 25.64 - 5.72 = 19.92. JournalArta's 20.02 (-21.92%) is one outlet
        # (vix_disputed_9nov); Benzinga's 20.19 and ChainCatcher's 21.48 are intraday.
        ("2026-11-09", 19.92),
        # 10 Nov 19.46, -0.46 (-2.31%), on the hot CPI. WITHHELD in v98 on three reports; SETTLED in v100
        # on the primary: Cboe's own VIX page, stamped 9:15 pm ET on 10 Nov, has 19.46, -2.31% (-0.46),
        # as CNN's markets page, CappNotes and Saxo's 11 Nov options brief do. 19.92 - 0.46 = 19.46.
        # AD HOC News' 20.17 and Cboe's 5:15 pm snapshot of 20.57 stay in vix_10nov_reports.
        ("2026-11-10", 19.46),
        # 11 Nov 17.49, -1.97 (-10.12%), as stocks rebounded (CappNotes' Closing Look; Yahoo Finance; AD
        # HOC News; Cboe Insights). 19.46 - 1.97 = 17.49 - under the 19.5 long run for the first time
        # since 4 Nov. The Weekend Spread's 17.82 and a 17.54 (-9.85%) are other prints
        # (vix_disputed_11nov).
        ("2026-11-11", 17.49),
        # v104: 12 Nov 18.70, +1.21 (+6.92%), snapping a four-day fall as Nvidia's chief executive
        # resigned (CappNotes' Closing Look; FRED's VIXCLS). 17.49 + 1.21 = 18.70.
        ("2026-11-12", 18.70),
        # 13 Nov 19.30, +0.60 (+3.21%), a second rise, still 0.20 under the 19.5 long run (CappNotes;
        # CNBC's quote page, prior close 18.70; Hollowpoint Trading, "VIX adds 0.60 point"). 18.70 +
        # 0.60 = 19.30. A 19.35 (a weekly) and a 19.39 (+0.69) are other prints (vix_disputed_13nov).
        ("2026-11-13", 19.30),
        # v110: 16 Nov 22.91, +3.61 (+18.70%), its biggest rise since 5 Nov, as Nvidia led a broad
        # sell-off a day before its results - back above the 19.5 long run (CappNotes' Closing Look;
        # Yahoo Finance's Cboe quote, 22.91 +3.61, range 19.84-24.52; CNN, "surged 19%"). 19.30 + 3.61 =
        # 22.91. The Weekend Spread's 23.72, JournalArta's 22.42 (+16.17%) and Macrotrends' 23.01 are
        # other prints (vix_disputed_16nov); Bloomberg's 24.49 was intraday.
        ("2026-11-16", 22.91),
        # v117: 17 Nov 25.46, +2.55 (+11.13%), the day of Nvidia's results, range 22.36-27.73 (Yahoo Finance's
        # Cboe history; PC Thematic's daily report; OptionCharts). 22.91 + 2.55 = 25.46. 18 Nov 24.56, -0.90
        # (-3.53%) (Yahoo Finance UK's history, range 23.45-26.26; Investing.com's table, -3.53%); AD HOC News'
        # 24.52 (-3.69%) does not chain to 19 Nov's reported points (vix_disputed_18nov). 19 Nov 28.44, +3.88
        # (+15.80%), as the Nasdaq fell 2.25% (VIXChart, citing Cboe; AD HOC News; Saxo's 20 Nov brief). 24.56 +
        # 3.88 = 28.44. 20 Nov 35.89, +26.20%, its first close above 30 since March and the highest in this
        # series (AD HOC News, "VIX jumps 26.20% to 35.89"; Yahoo Finance's quote page; Nacionale; CNBC, "topped
        # 30 for the first time since March"). 28.44 x 1.2620 = 35.89. thetrading.tools' 37.65 is another print
        # (vix_disputed_20nov); Bloomberg's intraday 40 is in one source.
        ("2026-11-17", 25.46),
        ("2026-11-18", 24.56),
        ("2026-11-19", 28.44),
        ("2026-11-20", 35.89),
        ("2026-11-23", 26.62),   # v132: -9.27 (-25.83%), hedges unwound in the relief rally (CappNotes; AD HOC News; Yahoo's quote)
        ("2026-11-24", 26.36),   # v135: -0.26 (-0.98%), nearly flat as tech fears persisted (AD HOC News; Macrotrends; Investing.com's table)
        # v136: 25 Nov 28.29, +7.32%, after 34.95 intraday, as the PCE, the revised growth and the proposed tariffs hit
        # stocks (AD HOC News; Yahoo Finance's history; portfolio-terminal). 26.36 x 1.0732 = 28.29. A Substack's 28.03
        # is another print. 27 Nov 23.81, -15.8% (4.5 points), its lowest close since 16 Nov (TheStreet; CNBC's and
        # Swingfolio's 23.81; Macrotrends). 28.29 - 4.48 = 23.81. CNBC's -2.99 (-11.16%) and Investing.com's 26.80 are
        # from Cboe's Thanksgiving overnight session on 26 Nov, not a regular close (vix_disputed_26nov).
        ("2026-11-25", 28.29),
        ("2026-11-27", 23.81),
        # v137: 30 Nov 21.96, -7.77%, as stocks rose into the month-end (CappNotes' Closing Look; StockMarketWatch's digest;
        # the Company Chronicle, "VIX falls to 22"). 23.81 x (1 - 0.0777) = 21.96. The Weekend Spread's 21.68 and Vistap's
        # 21.72 are other prints (vix_disputed_30nov).
        ("2026-11-30", 21.96),
        # v140: 1 Dec 19.26, -2.70 (-12.3%), its lowest close since 12 Nov, as stocks rose and the chip names led (24/7 Wall
        # St., "Fear is draining out of the stock market"; Saxo's options brief; Macrotrends). 21.96 - 2.70 = 19.26. 2 Dec's
        # close is 18.39 in one report (AD HOC News, -4.52%) and 18.37 in another (TheStreet) - held (vix_disputed_2dec).
        # v143: 2 Dec 18.38, -4.57%, its lowest close since 11 Nov, as the Dow rose and the Nasdaq fell on Nvidia - now in
        # agreeing sources (Yahoo Finance's quote; Investing.com's table; StockMarketWatch's digest). 19.26 x (1 - 0.0457) =
        # 18.38. AD HOC News' 18.39, TheStreet's 18.37 and Nacionale's 18.35 stay as other prints (vix_disputed_2dec).
        ("2026-12-01", 19.26),
        ("2026-12-02", 18.38),
        # v145: 3 Dec 18.46, +0.08 (+0.44%), little changed before the payrolls (AD HOC News; StockMarketWatch's digest;
        # JournalArta). 18.38 + 0.08 = 18.46. The Weekend Spread's 18.40 is another print (vix_disputed_3dec).
        ("2026-12-03", 18.46),
    ],
    # EACH SESSION'S REPORTED MOVE, at the precision it was reported. The series
    # above was self-checking only in a comment ("each day's percentage move must
    # reproduce the next day's level"), and nothing enforced it - which is how 16.93
    # sat in the 16th and every later close sat one session late for a week, with
    # the two descriptors that would have exposed it filed as "not reconciling". A
    # reported move is now an input, and a check requires it to reproduce from the
    # previous close in the series. Integers are moves reported to 0dp ("rose 3%").
    "vix_reported_moves": {
        "2026-09-14": 7.95, "2026-09-16": 3, "2026-09-17": -12.8,
        "2026-09-18": -4.08, "2026-09-21": 0.41, "2026-09-22": -4.44,
        "2026-09-23": 7, "2026-09-24": 3.23, "2026-09-25": -5.11,
        "2026-09-28": 8.07, "2026-09-29": -0.2, "2026-09-30": 1.9,
        "2026-10-01": 0.3, "2026-10-02": -6.59,
        "2026-10-05": 1.4, "2026-10-06": -3.29,
        "2026-10-07": 0.47, "2026-10-08": 2.19, "2026-10-09": -3.70,
        "2026-10-12": 2.49, "2026-10-13": 0.39, "2026-10-14": 10.48,
        "2026-10-15": -2.43, "2026-10-16": 21.45, "2026-10-19": -7.75,
        "2026-10-20": -6.13,
        "2026-10-21": -3.64, "2026-10-22": 14.09, "2026-10-23": 2.21,
        "2026-10-26": -5.45, "2026-10-27": -4.7, "2026-10-28": -3.48,
        "2026-10-29": 1.71, "2026-10-30": 12.91, "2026-11-02": 8.91,
        "2026-11-03": -1.51, "2026-11-04": -20.26, "2026-11-05": 69.66,
        "2026-11-06": -9.01, "2026-11-09": -22.31, "2026-11-10": -2.31,
        "2026-11-11": -10.12, "2026-11-12": 6.92, "2026-11-13": 3.21,
        "2026-11-16": 18.70, "2026-11-17": 11.13, "2026-11-18": -3.53, "2026-11-19": 15.80,
        "2026-11-20": 26.20, "2026-11-23": -25.83, "2026-11-24": -0.98, "2026-11-25": 7.32, "2026-11-27": -15.8, "2026-11-30": -7.77, "2026-12-01": -12.3, "2026-12-02": -4.57, "2026-12-03": 0.44,
    },
    # 28 Sep WITHHELD: two reports, 16.07 ("+1.20, +8.07%") and 16.30 ("+1.43,
    # +9.62%), and BOTH reproduce from 14.87 - the chain cannot choose, and one
    # source each is the situation that published a wrong close on 25 Sep. Up on
    # the day either way; not carried until a third source settles it.
    # 20 Oct was withheld on 2026-10-20 (one source, 17.60) and RESOLVED on the 21st
    # at 17.31 by three; the record keeps both.
    # 3 Nov WITHHELD (v89): 20.51 (-0.64, -3.03%) is in AD HOC News alone - the one source that
    # was wrong on 2 Nov; the series holds at 2 Nov. v91: Yahoo's quote page has 20.44 (-0.71,
    # -3.36%) - two prints that disagree, so still withheld (vix_disputed_3nov).
    # v92: four prints now. Yahoo's quote page reads 20.83 (-0.32, -1.51%) "at close", and The
    # Industry Spread has 20.834 - two that agree and chain off 21.15 - but AD HOC News has 20.51
    # three times, Investing.com's table 20.29 (its close equal to its low), and Yahoo's own page
    # read 20.44 a day ago. Sources that conflict are not resolved by counting them: held.
    # v95: 6 Nov withheld - Benzinga 23.67, AD HOC News 23.72, Yahoo Finance 23.86; three
    # numbers, none in two sources, so 5 Nov's close is carried (every one is above the long run).
    # v98: 6 Nov SETTLED at 25.64 (see the series) - Cboe's page and four others. 10 NOV WITHHELD:
    # CNN's markets page and CappNotes have 19.46 (-2.31%, which chains from 19.92), AD HOC News 20.17
    # (+1.26%) and Cboe's own page, at 5:15 pm ET, 20.57. Two sources agree, but the primary's page
    # does not, and the figures sit on either side of the 19.5 long run the budget's VIX guard reads:
    # 9 Nov's close is carried until Cboe's close for the day is read.
    # v100: 10 Nov SETTLED at 19.46 - Cboe's page at 9:15 pm ET, with CNN, CappNotes and Saxo. Nothing
    # is withheld.
    "vix_withheld": [],
    "vix_10nov_reports": {"CNN and CappNotes": 19.46, "AD HOC News": 20.17, "Cboe page snapshot": 20.57},
    # v97: CappNotes' Closing Look and Yahoo Finance now both close 6 Nov at 25.64 (-2.54, -9.01%, which
    # chains from 28.18), against Benzinga's 23.67, AD HOC News' 23.72, Yahoo's earlier 23.86, Cboe's
    # page snapshot of 24.77 and Investing.com's 25.81. A recorded dispute is settled only by the
    # primary (Cboe, unreachable here) and one independent source: still held.
    # v98: the record of the settled dispute; the 24.77 "page snapshot" was a session print.
    "vix_6nov_reports": {"Benzinga": 23.67, "AD HOC News": 23.72, "Yahoo Finance in the session": 23.86,
                         "Cboe page snapshot": 24.77, "CappNotes and Yahoo Finance": 25.64, "Investing.com": 25.81},
    "vix_disputed_9nov": [19.92, 20.02],    # JournalArta against Cboe's page and three others
    "vix_disputed_11nov": [17.49, 17.54, 17.82],
    "vix_disputed_16nov": [22.42, 22.91, 23.01, 23.72],
    "vix_disputed_18nov": [24.52, 24.56],
    "vix_disputed_20nov": [35.89, 37.65],
    "vix_disputed_13nov": [19.30, 19.35, 19.39],   # the Weekend Spread's 17.82 and a 17.54 against four
    "vix_disputed_3nov": [20.29, 20.44, 20.51, 20.83],   # resolved at 20.83 (Cboe) in v93
    "vix_disputed_4nov": [16.61, 17.23, 17.89],   # Cboe and Motley Fool against AD HOC News and Yahoo
    "vix_disputed_5nov": [22.93, 28.18],    # AD HOC News' intraday print against four closes
    # A VERIFIED SHOCK DAY (v94): 5 Nov's +69.66% is past the 40% misdating tripwire, and real -
    # four closes agree and the S&P fell 4.36% the same session. Each such day carries the S&P's
    # move that day; the tripwire passes it only if that move is at least 2%, so a misdated print
    # still fails.
    "vix_shock_days": {"2026-11-05": -4.36},
    "spx_5nov_chg_pct": -4.36,   # read by name by the VIX shock-day check (the S&P's own move on the shock day)
    # MOVED 2026-10-17: 22.31 intraday on 16 Oct (The Weekly Debrief; CNBC "above
    # 22 for the first time in four months"), past 10 Sep's 18.17.
    # MOVED 2026-10-30: 23.93 intraday on 30 Oct (Yahoo Finance's day range 18.03-23.93;
    # Investrade: "spiked as high as 23.93 ... taking out Friday 10/16 22.31 high").
    # MOVED in v94 to the 5 Nov CLOSE, 28.18, the highest level two sources confirm: the session's
    # high is at least the close. CNBC and GuruFocus had 28.09 at mid-morning; Reuters' 28.36 is in
    # one source and not carried.
    # MOVED in v117 to the 20 Nov CLOSE, 35.89, on the same rule: the session's high is at least the close.
    # Bloomberg's report that it touched 40 late in the session is in one source (AD HOC News repeats it) and
    # is not carried.
    "vix_latest_high": 35.89,
    "vix_latest_high_date": "2026-11-20",
    # Session context. These were accidentally deleted on 2026-09-16 when the VIX
    # block above was refactored - the replaced range ran past its intended end and
    # swallowed them. Nothing caught it, because the "every published input is
    # cited" check finds orphaned inputs, not REMOVED ones; the prose that cited
    # them is what failed. Restored with the 15 Sep session.
    # EQUITIES NOW CARRY A DATE. On 2026-09-21 every other market series got a
    # date field and a lag bound, and these three did not - their date was in the
    # comment above them, which is the exact failure that review was fixing.
    # 23 Sep. The Dow chains to the cent again: 51863.69 - 352.10 = 51511.59.
    # The two-record Nasdaq streak broke here: hot PMI + hawkish Barr + a weak 5y
    # auction sent the 10-year to a new post-2007 high, and duration assets sold
    # off across the board for the first time since the Fed hike itself.
    # 24 Sep (AP): flat after several turns - S&P -1.90 to 7704.13, Nasdaq +3.34 to
    # 26939.37, Dow -161.61 to 51349.98. The Dow chains to the cent; the Nasdaq's
    # points land one cent off (26936.04 + 3.34 = 26939.38), inside the rounding of
    # the prior close, and its percentage chains. Saxo's Dow of 51355.15 does not
    # reproduce its own -0.31% and is not carried.
    # 25 Sep (AP): up together - S&P +39.28 to 7743.41, Nasdaq +129.34 to
    # 27068.72, Dow +478.64 to 51828.62. AP rounds the percentages to 1dp; CNBC
    # reports S&P +0.51% and Dow +0.93%, the same as the points over the prior close
    # give, and the Nasdaq's +0.48% is those points. Every one chains. The
    # S&P and Dow land to the cent; the Nasdaq's points land one cent off again
    # (26939.37 + 129.34 = 27068.71), the same rounding in the prior close.
    # 28 Sep (CNBC close): Dow -347.11 (-0.67%) to 51481.51, S&P -0.77% to 7683.69,
    # Nasdaq -0.92% to 26820.38 - "weighed down by a jump in Treasury yields". The
    # Dow chains to the cent (51828.62 - 347.11); the other two chain at 2dp.
    # 29 Sep: S&P -12.85 to 7670.84, Nasdaq -22.84 to 26797.54, Dow -131.59 to
    # 51349.92 - every one to the cent. (Zacks/CNBC printed the S&P at "-0.16%";
    # 12.85 / 7683.69 is -0.167%, so the points are carried and the move derived.)
    # 30 Sep (AP): S&P -19.30 to 7651.54, Nasdaq +63.52 to 26861.06, Dow -443.87 to
    # 50906.05 - each to the cent. 1 Oct: S&P +0.19% to 7666.45, Nasdaq +0.04% to
    # 26871.60, Dow +20.51 to 50926.56.
    # 2 Oct (AP): S&P +56.27 to 7722.72, Nasdaq +319.27 to 27190.86 - a RECORD
    # close - and Dow +250.40 to 51176.96, after the weak payrolls cut the odds of
    # an October hike. The S&P and Dow chain to the cent; the Nasdaq's points land
    # a cent off (26871.60 + 319.27 = 27190.87), the prior close's rounding again.
    # 24/7 Wall St printed the S&P at 7722.57; it does not reproduce AP's points.
    # 5 Oct (AP): S&P +51.23 to 7773.95, its first close above 7,800 intraday
    # aside; Nasdaq +286.45 to a record 27477.31; Dow +90.94 to 51267.90.
    # 6 Oct (AP, CNBC): S&P +44.98 (+0.58%) to 7818.93, a RECORD close above its
    # August high; Nasdaq +122.48 (+0.45%) to a record 27599.79; Dow +253.38
    # (+0.49%) to 51521.28. Every one chains to the cent.
    # 7 Oct (AP): S&P -0.2%, Dow -0.7%, Nasdaq -0.2% as the 10-year hit a 2002
    # high; the 8 Oct points put the closes at 7801.77, 51179.87 and 27538.69.
    # 8 Oct (AP): S&P -36.41 (-0.47%) to 7765.36, Nasdaq -345.35 (-1.25%) to
    # 27193.34 on a tech sell-off, Dow +51.77 to 51231.64.
    # 9 Oct (TheStreet, Yahoo): S&P +46.18 (+0.59%) to 7811.54, Nasdaq +172.83
    # (+0.64%) to 27366.17, Dow +423.37 (+0.83%) to 51655.01. Each chains to the
    # cent. The S&P's record close is still 7818.93 (6 Oct).
    # 9 Oct's Dow was 51654.95 on AP's basis: Monday's +195.60 to 51850.55 and the
    # week-to-date -33.47 both land there, six cents off the 51655.01 carried.
    # 12 Oct (AP): S&P -4.30 to 7807.24, Nasdaq -120.27 to 27245.90, Dow +195.60
    # to 51850.55. 13 Oct (AP): S&P -1.79 to 7805.45, Nasdaq -41.52 to 27204.38,
    # Dow -180.45 to 51670.10. 14 Oct (AP): S&P -86.51 (-1.1%) to 7718.94, the
    # worst day since July, Nasdaq -511.51 (-1.9%) to 26692.87, Dow to 51621.48
    # (week-to-date -33.47), on the CPI and a chip sell-off (SOX -4.3%).
    # 15 Oct (AP): S&P +25.12 to 7744.06, Nasdaq +20.16 to 26713.03, Dow +556.21 to
    # 52177.69; the week-to-date points (S&P -67.48, Nasdaq -653.14, Dow +522.74)
    # land on 9 Oct again. 16 Oct (AP): S&P -84.62 (-1.1%) to 7659.44, Nasdaq
    # -572.99 (-2.1%) to 26140.03, Dow -175.28 (-0.3%) to 52002.41 - the worst week
    # for the S&P and Nasdaq since June. The Nasdaq's points land a cent off
    # (26713.03 - 572.99 = 26140.04), the prior close's rounding.
    # 19 Oct (Anadolu): S&P +31.29 (+0.41%) to 7690.73, Nasdaq +290.85 (+1.11%) to
    # 26430.89, Dow -36.38 (-0.07%) to 51966.03, as AI stocks rebounded. The
    # Nasdaq's points again land a cent off (26140.03 + 290.85 = 26430.88).
    # 20 Oct (CNBC, Yahoo's summary): S&P +21.84 (+0.28%) to 7712.57, Nasdaq -6.07
    # (-0.02%) to 26424.82, Dow +529.85 (+1.02%) to 52495.88 on industrial
    # earnings beats; money rotated from tech into value.
    # 21 Oct (AP via KVUE, CNBC): S&P +44.60 (+0.58%) to 7757.17, a third straight
    # gain; Nasdaq +278.04 (+1.05%) to 26702.86; Dow +360.21 (+0.69%) to 52856.09, as
    # SpaceX and Tesla led tech higher. A moomoo recap quoting +0.28% / -0.02% is the
    # 20th's session.
    # 22 Oct (AP via ABC News; CNBC): S&P -93.74 (-1.21%) to 7663.43, its worst day
    # since July; Nasdaq -694.00 (-2.60%) to 26008.86; Dow +11.89 (+0.02%) to
    # 52867.98, after Meta's spending outlook and Lam Research's guidance sent chip
    # stocks down more than 6%. All three chain to the cent.
    # 23 Oct (AP via Yahoo, "How major US stock indexes fared"; TV News Check; Dean FI):
    # S&P -39.75 (-0.52%) to 7623.68; Nasdaq -53.52 (-0.21%) to 25955.34; Dow -652.82
    # (-1.23%) to 52215.16, as oil topped $100 for WTI; energy the only clear gainer, and
    # the Philadelphia semiconductor index +0.44% after the 22nd's sell-off. All three
    # chain to the cent.
    # 26 Oct (CNBC's close report; TheStreet; Yahoo): S&P +53.09 (+0.70%) to 7676.77;
    # Nasdaq +214.04 (+0.82%) to 26169.38; Dow +146.42 (+0.28%) to 52361.58, as
    # Anthropic's IPO filing lifted the AI trade after back-to-back weekly losses for the
    # S&P and the Nasdaq, with the Fed on the 28th and 163 S&P companies reporting this
    # week. All three chain to the cent off the 23 Oct closes.
    # 27 Oct (TheStreet; TradingKey): S&P +45.83 (+0.60%) to 7722.60; Nasdaq +308.43
    # (+1.18%) to 26477.81; Dow +15.99 (+0.03%) to 52377.57, chip stocks extending the
    # rally on the eve of the Fed's decision as oil slid. All three chain to the cent off
    # the 26 Oct closes. A 24/7 Wall St. 7732.80 is an intraday print.
    # 28 Oct (CNBC's close report; AP via KRMG; Brownfield for the Dow): S&P +21.38
    # (+0.28%) to 7743.98; Nasdaq +72.04 (+0.27%) to 26549.85; Dow +97.53 (+0.19%) to
    # 52475.10 - a third straight gain for all three, the Fed holding at 2pm. All three
    # chain to the cent off the 27 Oct closes. Reuters-based 7739.58 was mid-session.
    # 29 Oct (AP via WTOP and KVUE; TheStreet): S&P -23.59 (-0.30%) to 7720.39, its first
    # fall in four sessions; Nasdaq -365.13 (-1.38%) to 26184.72; Dow -132.54 (-0.25%) to
    # 52342.56 - Alphabet's quarter (a revenue miss and negative free cash flow on its AI
    # spending) took the largest one-day bite out of its market value on record. All three
    # chain to the cent off the 28 Oct closes. AP rounds the moves to 0.3%, 1.4%, 0.3%.
    # 30 Oct (AP via AOL and the Washington Times; CNBC's close, -1.82% and -2.86%;
    # MarketScreener): S&P -140.32 (-1.82%) to 7580.07, its worst day since June and a third
    # straight weekly loss; Nasdaq -747.72 (-2.86%) to 25437.00; Dow -572.25 (-1.09%) to
    # 51770.31 - Intel's worst day since 1974 on its forecast, Amazon lower on its profit,
    # Nvidia down 4.2%. All three chain to the cent off the 29 Oct closes.
    # 2 Nov (AP via Yahoo and myMotherLode; StockTitan; TheStreet; CappNotes): S&P -0.51% to
    # 7541.40, a third straight loss and its lowest close since 31 Jul; Nasdaq -1.07% to
    # 25164.32; Dow +213.67 (+0.41%) to 51983.98 - oil's sharpest fall in three months on
    # US-Iran diplomacy lifted the Dow while AI stocks pulled the Nasdaq lower (Oracle -8% on a
    # $20bn raise; Marvell -13% on its Lumentum deal). The S&P's -38.67 and the Nasdaq's
    # -272.68 are the closes' own differences (no source printed points); both reproduce the
    # reported percentages. BBN Times' 25164.36 is four cents off and not carried.
    # 3 Nov, ELECTION DAY (Yahoo Finance's closing tables; TradingKey and Kiplinger for the Dow;
    # Investing.com and Yahoo for the Nasdaq; CNBC "+0.36%" and AP "+0.4%" for the S&P): S&P
    # +27.52 (+0.36%) to 7568.92, snapping a three-session slide; Nasdaq +0.83% to 25372.01 as
    # the chipmakers rebounded (AMD +3.65% before its results); Dow -197.26 (-0.38%) to
    # 51786.72, Apple down about 2% on its holiday-quarter margin outlook. 7541.40 + 27.52 =
    # 7568.92; 51983.98 - 197.26 = 51786.72. Investing.com's 7567.72 and 51786.15 are earlier
    # prints. THE NASDAQ'S 2 NOV CLOSE IS NOW DISPUTED: Yahoo's +207.65 lands on 25372.01 from
    # 25164.36 (BBN Times; a recap citing official closing data, -272.64), not from the
    # 25164.32 carried (AP; AD HOC News; StockTitan; CappNotes). Kept as carried and recorded
    # (nasdaq_disputed_2nov); the +207.69 here is the closes' own difference, and the 0.04
    # moves no percentage at 2dp.
    # 4 Nov, the first session on the midterm result (AP via WTOP and KRMG; CNBC; Yahoo
    # Finance's quote pages; TheStreet; Investrade): S&P +119.70 (+1.58%) to 7688.62, its best
    # day since August; Nasdaq +364.50 (+1.44%) to 25736.51; Dow +1569.40 (+3.03%) to 53356.12,
    # its best day since April 2025 and back above 53000 for the first time since 8 Sep, as
    # Democrats took both chambers and oil fell 9%; Apple closed at a record, above $5tn.
    # 7568.92 + 119.70 = 7688.62; 25372.01 + 364.50 = 25736.51; 51786.72 + 1569.40 = 53356.12.
    # A "7,689.58" in one recap is in no other source and not carried.
    # 5 Nov, THE AI SELL-OFF (CNBC, "Nasdaq tumbles into correction territory on AI tech wreck";
    # Fox Business; CappNotes; StockTitan): S&P -334.89 (-4.36%) to 7353.73; Nasdaq -5.52% to
    # 24315.00, in correction against its October record; Dow -1833.06 (-3.44%) to 51523.06, as
    # Qualcomm's guidance and fears that a Democratic Congress would slow the data-centre build-out
    # took the chipmakers down. 7688.62 - 334.89 = 7353.73; 53356.12 - 1833.06 = 51523.06. THE
    # NASDAQ'S POINTS: one table prints -1421.52, which lands on 24314.99 from the 25736.51
    # carried; the close is 24315.00 in four sources, so the move carried is the closes' own
    # difference, -1421.51 (nasdaq_disputed_5nov_pts); it moves no percentage at 2dp.
    # 6 Nov, A PARTIAL REBOUND (CNBC; the Motley Fool; UPI; AP via Yahoo): S&P +23.13 (+0.31%) to
    # 7376.86; Nasdaq +264.42 (+1.09%) to 24579.42 as the chipmakers bounced and October's payrolls
    # beat; Dow -237.33 (-0.46%) to 51285.73. 7353.73 + 23.13 = 7376.86; 24315.00 + 264.42 =
    # 24579.42; 51523.06 - 237.33 = 51285.73. The S&P lost 2.7% on the week.
    # 9 Nov, THE BROAD REBOUND (CNBC; the Motley Fool via Yahoo; AP via BNN Bloomberg and TV News
    # Check, "Dow Jumps 1,104; Nasdaq Climbs 674; S&P 500 Adds 173"): S&P +173.08 (+2.35%) to
    # 7549.94, its best day since April; Nasdaq +673.72 (+2.74%) to 25253.14; Dow +1104.02
    # (+2.15%) to 52389.75, as oil fell 5.85% and the chipmakers recovered. 7376.86 + 173.08 =
    # 7549.94; 24579.42 + 673.72 = 25253.14; 51285.73 + 1104.02 = 52389.75. TheStreet's live
    # page figures (S&P +0.87%) are intraday and not carried.
    # 10 Nov, THE HOT CPI (CappNotes; AP, "How major US stock indexes fared"; Kiplinger; StockTitan):
    # S&P -29.01 (-0.38%) to 7520.93; Nasdaq -187.26 (-0.74%) to 25065.88; Dow -157.86 (-0.30%) to
    # 52231.89, as October's core CPI beat forecasts, yields jumped and Nvidia fell a second day.
    # 7549.94 - 29.01 = 7520.93; 25253.14 - 187.26 = 25065.88; 52389.75 - 157.86 = 52231.89. THE
    # NASDAQ'S CLOSE: AP prints 25,065.87 beside the same -187.26, a cent under what its own move
    # gives from the prior close; the chained figure is carried (nasdaq_disputed_10nov). Investrade's
    # Dow (52,233, -156.43) is one outlet; TheStreet's page is intraday.
    # 11 Nov, THE AI REBOUND (CappNotes' Closing Look; Yahoo Finance; CNBC, "about 25,466, up 1.6%"):
    # S&P +98.45 (+1.31%) to 7619.38; Nasdaq +400.31 (+1.60%) to 25466.19; Dow +254.60 (+0.49%) to
    # 52486.49, as CoreWeave's results lifted the AI names, with the bond market shut for Veterans
    # Day. 7520.93 + 98.45 = 7619.38; 25065.88 + 400.31 = 25466.19; 52231.89 + 254.60 = 52486.49.
    # THE NASDAQ'S CLOSE: AP (via KRMG, myMotherLode and La Nacion - one wire) has 25,375.96, +310.09
    # (+1.24%), against the three; recorded (nasdaq_disputed_11nov), not carried. After the close
    # Nvidia fell sharply on reports that its board may remove Jensen Huang (Forbes; Axios; Yahoo
    # Finance) - in the 12 Nov session, which is not carried.
    # 12 Nov, HUANG RESIGNS (CappNotes' Closing Look; AP, "How major US stock indexes fared Thursday";
    # StockTitan): S&P -26.98 (-0.35%) to 7592.40; Nasdaq -100.10 (-0.39%) to 25366.09; Dow -189.40
    # (-0.36%) to 52297.09, after Nvidia said Jensen Huang had resigned (Nvidia -4.34%) and oil jumped
    # on attacks on Saudi energy sites; the S&P erased a sharp opening drop. 7619.38 - 26.98 = 7592.40;
    # 25466.19 - 100.10 = 25366.09; 52486.49 - 189.40 = 52297.09. Eurasia Business News' morning
    # figures (Nasdaq 25,289.57) were intraday.
    # 13 Nov (CappNotes; AP, via WTOP and the Washington Post; TheStreet; CNBC): S&P -30.73 (-0.40%)
    # to 7561.67; Nasdaq -229.82 (-0.91%) to 25136.27; Dow +50.46 (+0.10%) to 52347.55, as the
    # Nvidia turmoil weighed on tech and October's producer prices rose 6.5% on the year. 7592.40 -
    # 30.73 = 7561.67; 25366.09 - 229.82 = 25136.27; 52297.09 + 50.46 = 52347.55. The week: S&P +2.5%,
    # its first weekly gain since early October. A Yahoo item printing the 12 Nov Dow beside 13 Nov is
    # a mis-dated copy and is not carried.
    # 16 Nov (v110; Reuters, via MarketScreener, "Wall Street ends sharply lower on AI jitters ahead of
    # Nvidia results, Anthropic IPO"; CappNotes' Closing Look; AP, via BNN Bloomberg and WPTF): S&P
    # -145.08 (-1.92%) to 7416.59, its third straight fall; Nasdaq -626.51 (-2.49%) to 24509.76; Dow
    # -739.38 (-1.41%) to 51608.17, as Nvidia fell 4.1% to its lowest close since July 2025 a day before
    # its results, decliners beat advancers 3.45 to 1 on the NYSE, and the VIX jumped. 7561.67 - 145.08
    # = 7416.59; 25136.27 - 626.51 = 24509.76; 52347.55 - 739.38 = 51608.17. The Weekend Spread's
    # 7,416.60 / 51,608.35 and Investrade's -144.55 / -737.24 are other snapshots; 24/7 Wall St.'s
    # -1.98% is intraday.
    # v117, THE WEEK TO 20 NOV (AP, via WTOP, ABC News and the Yakima Herald; CNBC; CappNotes' Closing Looks;
    # FRED's SP500 for 18 Nov). 17 Nov: S&P -76.06 (-1.03%) to 7340.53, a five-month low, Nasdaq -181.37
    # (-0.74%) to 24328.38, Dow -848.75 (-1.64%) to 50759.42, every sector lower, before Nvidia's results.
    # 18 Nov: S&P -16.90 (-0.23%) to 7323.63, a fifth straight fall and the longest since June, Nasdaq +101.51
    # (+0.42%) to 24429.89, Dow -561.25 (-1.11%) to 50198.17, Nvidia falling despite its beat, the FOMC minutes
    # hawkish. 19 Nov: S&P -147.80 (-2.02%) to 7175.83, Nasdaq -550.69 (-2.25%) to 23879.20, Dow -1101.11
    # (-2.19%) to 49097.06, more than 90% of the S&P's members down as the AI sell-off deepened on the day of
    # Anthropic's listing. 20 Nov: S&P -265.44 (-3.70%) to 6910.39, a seventh straight fall, into correction;
    # Dow -949.73 (-1.93%) to 48147.33, into correction; Nasdaq -1261.47 (-5.28%) to 22617.73, below where it
    # began 2026. The week: S&P -651.28 (-8.6%), its worst since April 2025, Dow -4200.22, Nasdaq -2518.54
    # (AP). 7175.83 - 265.44 = 6910.39; 23879.20 - 1261.47 = 22617.73; 49097.06 - 949.73 = 48147.33. 24/7
    # Wall St.'s closing card (-3.97%, 6955.80) is intraday. The 16 Nov moves are kept under their own keys.
    # v132: 23 Nov: S&P +326.78 (+4.73%) to 7237.17, out of correction; Nasdaq +1471.83 (+6.51%) to 24089.56, its best day
    # since April 2025; Dow +1447.98 (+3.01%) to 49595.31 - after Nvidia's board reinstated Jensen Huang as chief
    # executive (the Motley Fool; CappNotes' Closing Look; Pomegra, "Dow gains 1,448"). 6910.39 + 326.78 = 7237.17;
    # 22617.73 + 1471.83 = 24089.56; 48147.33 + 1447.98 = 49595.31. 24/7 Wall St.'s card (7243.94, +4.8%) is a snapshot.
    # v135: 24 Nov: S&P -36.08 (-0.50%) to 7201.09, its eighth fall in nine sessions; Nasdaq -356.02 (-1.48%) to 23733.54
    # as chip and server stocks gave back part of Monday's surge; Dow +423.39 (+0.85%) to 50018.70, back above 50,000
    # (CappNotes' Closing Look, 24 Nov; Startup Fortune, "The Dow closes at 50,019 while Nasdaq drops 1.48%";
    # StockMarketWatch's digest). 7237.17 - 36.08 = 7201.09; 24089.56 - 356.02 = 23733.54; 49595.31 + 423.39 = 50018.70.
    # v136: 25 Nov: S&P -18.31 (-0.25%) to 7182.78 after falling as much as 3.2% on the proposed tariffs, the AI names and
    # the PCE; Nasdaq -147.74 (-0.62%) to 23585.80, down as much as 4.6%; Dow +164.25 (+0.33%) to 50182.95, erasing an
    # intraday fall of more than 1,100 points (GuruFocus; CappNotes; JournalArta). Business Upturn's 7183.40 / 23566.51 /
    # 50237.37 is another print (us_disputed_25nov). 26 Nov shut (Thanksgiving). 27 Nov, a half day: S&P +114.71 (+1.60%)
    # to 7297.49; Nasdaq +543.70 (+2.31%) to 24129.50; Dow +591.99 (+1.18%) to 50774.94, chipmakers leading (CappNotes'
    # Closing Look; JBizNews; Swingfolio; BigGo). 7201.09 - 18.31 = 7182.78; 7182.78 + 114.71 = 7297.49; 23733.54 -
    # 147.74 = 23585.80; 23585.80 + 543.70 = 24129.50; 50018.70 + 164.25 = 50182.95; 50182.95 + 591.99 = 50774.94.
    # v137: 30 Nov, the month's last session: S&P +47.24 (+0.65%) to 7344.73; Nasdaq +349.71 (+1.45%) to 24479.21; Dow
    # +48.79 (+0.10%) to 50823.73, the AI and memory-chip names rebounding (the Motley Fool; the Company Chronicle; Yahoo
    # Finance's quote). 7297.49 + 47.24 = 7344.73; 24129.50 + 349.71 = 24479.21; 50774.94 + 48.79 = 50823.73. Prints of
    # 50,988.23 and 50,904.00 for the Dow are not carried (dow_disputed_30nov).
    # v140: 1 Dec: S&P +59.47 (+0.81%) to 7404.20; Nasdaq +320.84 (+1.31%) to 24800.05; Dow +111.60 (+0.22%) to 50935.33, the
    # chip and AI names leading after the President floated a US government stake in Nvidia (the AP's closing summary, via the
    # Motley Fool and Business Upturn; The Library). 7344.73 + 59.47 = 7404.20; 24479.21 + 320.84 = 24800.05; 50823.73 +
    # 111.60 = 50935.33. 7406.73 / 24810.47 / 50934.41 are other prints (us_disputed_1dec). 2 Dec: S&P -2.94 (-0.04%) to
    # 7401.26; Nasdaq -111.04 (-0.45%) to 24689.01; Dow +321.99 (+0.63%) to 51257.32, money rotating from tech into health
    # care and defensives as Nvidia fell (the AP's "How major US stock indexes fared", via WTOP and the Seattle Times; Vista
    # Partners; JournalArta). 7404.20 - 2.94 = 7401.26; 24800.05 - 111.04 = 24689.01; 50935.33 + 321.99 = 51257.32. Business
    # Upturn's 7408.63 / 24725.96 / 51297.80 was filed at 15:55 ET (us_disputed_2dec).
    # v145: 3 Dec: S&P +4.72 (+0.06%) to 7405.98, after falling about 0.8% early; Nasdaq +84.01 (+0.34%) to 24773.02, the
    # chipmakers and cybersecurity names rallying as Nvidia's chief executive testified to the Senate; Dow -100.45 (-0.20%)
    # to 51156.87, ending a seven-session winning streak (Reuters, via Yahoo Finance; the AP, via 111things; CEO Economy;
    # CappNotes; BBN Times). 7401.26 + 4.72 = 7405.98; 24689.01 + 84.01 = 24773.02; 51257.32 - 100.45 = 51156.87.
    "equity_date": "2026-12-03",
    "spx_close": 7405.98, "spx_chg_pct": 0.06, "spx_chg_pts": 4.72,
    "nasdaq_close": 24773.02, "nasdaq_chg_pct": 0.34, "nasdaq_chg_pts": 84.01,
    "dow_close": 51156.87, "dow_chg_pct": -0.20, "dow_chg_pts": -100.45,
    "dow_win_streak_3dec": 7,
    "spx_1dec_chg_pct": 0.81, "nasdaq_1dec_chg_pct": 1.31, "dow_1dec_chg_pct": 0.22,
    "us_disputed_1dec": [7406.73, 24810.47, 50934.41], "us_disputed_2dec": [7408.63, 24725.96, 51297.80],
    "dow_disputed_30nov": [50904.00, 50988.23],
    "spx_27nov": 7297.49, "nasdaq_27nov": 24129.50, "dow_27nov": 50774.94,   # 27 Nov under its own keys, for the week
    "us_disputed_25nov": [7183.40, 23566.51, 50237.37],
    # v136: 25 Nov the US proposed tariffs on 14 trading partners after a Section 301 probe into excess capacity, the
    # highest 20% on China (Reuters, via US News and Yahoo Finance; Al Jazeera).
    "nasdaq_23nov_chg_pct": 6.51, # 23 Nov's moves, kept for its prose
    "spx_13nov": 7561.67, "nasdaq_13nov": 25136.27, "dow_13nov": 52347.55,   # the week's base closes
    # v118: 20 Nov's closes under their own keys, so the week's moves and the prose dated 20 Nov stay on 20 Nov
    # after the next roll (a check holds them equal to the latest while equity_date is 20 Nov).
    "spx_20nov": 6910.39, "nasdaq_20nov": 22617.73, "dow_20nov": 48147.33,
    "nasdaq_disputed_11nov": [25375.96, 25466.19],
    "nasdaq_disputed_10nov": [25065.87, 25065.88],
    # 10 Nov's, 9 Nov's and 6 Nov's moves under their own keys, for prose that stays on those days.
    "nasdaq_disputed_5nov_pts": [-1421.51, -1421.52],
    # The 5 Nov moves under their own keys, for prose that must stay on 5 Nov after the roll; a
    # check held each equal to the latest while equity_date was 5 Nov, and the VIX tripwire reads
    # the S&P's from here once the shock day is not the latest.
    "nasdaq_5nov_chg_pct": -5.52, 
    "nasdaq_disputed_2nov": [25164.32, 25164.36],
    "spx_record_close": 7818.93, "spx_record_date": "2026-10-06",
    # Previous closes, published so the CHAIN is checkable in code rather than
    # asserted in a sentence. This is the discipline that caught the 10-year's
    # dating error today and the VIX's on 17 Sep: a print that will not reproduce
    # the next session's published move is not a print.
    "spx_prev": 7401.26, "nasdaq_prev": 24689.01, "dow_prev": 51257.32,
    # WTI rolled on 22 Sep: October's final settle was 94.59, and from the 23rd the
    # front month is NOVEMBER. Its +1.81% is a move off November's own 22 Sep settle,
    # which no source found reports - so that prior is IMPLIED from the move, not
    # typed, and a check refuses to call a cross-roll pair a chain.
    # 24 Sep: November again, so this IS a chain - off November's own 23 Sep settle.
    # CNBC: "climbed 2.7% to settle at $94.61"; 92.16 x 1.0266 = 94.61.
    # 25 Sep: November again. "Settled Friday at $92.41, down $2.20" (EnergyNow);
    # CNBC: "dropping 2.33% to settle at $92.41". 94.61 - 2.20 = 92.41 to the cent,
    # and -2.20 / 94.61 = -2.33%: the reported move and the points agree. The
    # "-7.87% on the week" in the same reports runs off 100.30 - OCTOBER's 18 Sep
    # settle - so it crosses the 22 Sep roll and is not quoted here.
    # 28 Sep: November again, "rose 0.2% to $92.60" (investingLive); 92.60 - 92.41
    # = +0.19, i.e. +0.21% - the 2dp move is derived from the two settles.
    # 29 Sep -3.22 to 89.38; 30 Sep +1.04 to 90.42; 1 Oct "+$2.45, or 2.7%" to
    # 92.87; 2 Oct "US$91.11 ... falling US$1.76, or 1.90%, from Thursday's $92.87"
    # as DOE offered the SPR's last 40m barrels. November is still the front month
    # (last trade 20 Oct), so every step is one contract.
    # 5 Oct: "Monday's settlement of US$89.43" (EnergyNow), "fell 1.8%"
    # (Bloomberg); 89.43 / 91.11 = -1.84%. 6 Oct is NOT carried: two 7 Oct quotes
    # imply 89.44 and 89.43 - flat on the day either way, but a cent apart.
    # 6 Oct 89.44 and 7 Oct 88.28 (-1.30%, a daily table); 8 Oct "advanced 3.6% to
    # settle at $91.49" (CNBC: 88.28 x 1.0364); 9 Oct "rose 36 cents, or 0.39%, to
    # US$91.85" (Business Recorder): 91.49 + 0.36.
    # 13 Oct "up 0.43% at $94.14" (FNN, Investing.com); 14 Oct "settles USD 0.95
    # higher at 95.09" (Newsquawk; +1.01%, a three-week high). November is still
    # the front month (last trade 20 Oct).
    # 15 Oct "rose about 3% to close at $97.97" (CNBC); 16 Oct "closed $3.44, or
    # 3.5%, higher at $101.41", the highest since 17 Sep (Reuters). 97.97 + 3.44.
    # 19 Oct +2.25 (+2.2%) to 103.66; 20 Oct, its LAST TRADING DAY, November
    # "closed at $101.79 per barrel and expired" (CNBC), -1.80% off 103.66. From
    # 21 Oct the front month is December, which settled at $98.28 (-0.26) - a
    # $3.51 backwardation across the roll. The next roll needs December's own prior.
    # 21 Oct, DECEMBER now the front month: "fell 67 cents to settle at $97.15"
    # (CNBC; Reuters via FN News), -0.68%. Across the roll the prior is implied from
    # the move (97.82); the $98.28 and $98.21 quoted for December on the 20th were
    # session prices, not that day's settle, and are not carried.
    # 22 Oct: "rose $2.32, or 2.4 percent, to settle at $99.47" (Reuters via AsiaOne,
    # MarineLink). 97.15 + 2.32 = 99.47; 2.32 / 97.15 is +2.39%.
    # 23 Oct: "closes up $3.80, or 3.8%; settles at $103.27" (MarketScreener; Investing.com
    # +3.82%; CNBC). 99.47 + 3.80 = 103.27; 3.80 / 99.47 is +3.82%.
    # 26 Oct: "fell $1.51 to settle at $101.76" (CNBC; Reuters via Yahoo). 103.27 - 1.51
    # = 101.76; 1.51 / 103.27 is -1.46%.
    # 27 Oct: "fell $1.86, or 1.83%, to settle at $99.90" (DTN; CNBC $99.90, -1.83%).
    # 101.76 - 1.86 = 99.90; 1.86 / 101.76 is -1.83%.
    # 28 Oct: "gained 2.9% to settle at $102.78" (CNBC; Rigzone the same). 99.90 + 2.88 =
    # 102.78; 2.88 / 99.90 is +2.88%, the reported 2.9% to 1dp. December again - one contract.
    # 29 Oct: 102.00, -$0.78 (-0.76%) (Investing.com's table), held in v84 against World Oil
    # Monitor's 102.20 and RESOLVED by the 30 Oct move, which lands on 102.00.
    # 30 Oct: "WTI settled $2.12, or 2.08 percent, higher at $104.12" (Reuters via the Korea
    # Times and Rallies). 102.00 + 2.12 = 104.12; 2.12 / 102.00 is +2.08%. December - one
    # contract. WTI rose 15.2% in October.
    # 2 Nov: "fell $7.66, or 7.36%, to close at $96.46" (Reuters via Zee Business and
    # FinanceFeeds); "December WTI Crude Oil Contract Closes Down $7.66 ... Settles at $96.46"
    # (MarketScreener). 104.12 - 7.66 = 96.46; 7.66 / 104.12 is -7.36%. December - one
    # contract (last trade 20 Nov, by cl_last_trade; this comment said 19 Nov until v93).
    # Babypips' "near $96.90" is a session price.
    # 3 Nov: "lost 37 cents to close at $96.09" after dipping below $95 (CNBC; SBS, -0.38%), a
    # second day lower as Qatar said it was still working toward a deal. 96.46 - 0.37 = 96.09;
    # 0.37 / 96.46 is -0.38%. December - one contract.
    # 4 Nov: "December WTI Crude Oil Contract Closes Down $7.97, or 8.3%; Settles at $88.12"
    # (MarketScreener); $88.12, -$7.97 (Investrade). 96.09 - 7.97 = 88.12; 7.97 / 96.09 is
    # -8.29%. December - one contract.
    # 5 Nov: "closed $2.40, or 2.72% higher at $90.52" (Reuters via Investing.com; investingLive,
    # "WTI crude oil settles at $90.52, up 2.72%"). 88.12 + 2.40 = 90.52. December - one contract.
    # 6 Nov: "rose 31 cents to $90.83" (CNBC; Bloomberg via Rigzone; EnergyNow, "WTI closes
    # below $91"). 90.52 + 0.31 = 90.83; 0.31 / 90.52 is +0.34%. December - one contract.
    # 9 Nov: "December WTI crude fell 4.4% to $86.85 per barrel" (GuruFocus; SBS News, the
    # December contract -4.38%; Reuters, via Investing.com). 90.83 - 3.98 = 86.85; 3.98 / 90.83
    # is -4.38%. December - one contract (last trade 20 Nov). World Oil Monitor's 88.23 and
    # Trading Economics' 86.70 are other prints and not carried.
    # 10 Nov: "WTI crude fell 0.93% to settle at $86.04" (CNBC; BigGo Finance, "closed 0.93% lower
    # at $86.04"). 86.85 - 0.81 = 86.04; 0.81 / 86.85 is -0.93%. December - one contract.
    # 11 Nov: "US West Texas Intermediate crude gained 49 cents, or 0.57%, to US$86.53" (Reuters, via
    # The Star; Vantage Markets' settlement table - v102, MLQ dropped as a rewrite of the wire).
    # 86.04 + 0.49 = 86.53; 0.49 / 86.04 is +0.57%. December - one contract (last trade 20 Nov).
    # v104: 12 Nov $88.74, +$2.21 (+2.55%) (Reuters, via Investing.com; EnergyNow's 13 Nov table, "down
    # US$0.18" to 88.56, which puts Thursday at 88.74). 86.53 + 2.21 = 88.74. 13 Nov $88.56, -$0.18
    # (-0.20%) (EnergyNow; OilPriceAPI's daily close). 88.74 - 0.18 = 88.56. December - one contract
    # (last trade 20 Nov).
    # v110: 16 Nov $85.72, -$2.84 (-3.2%) (Reuters, via Rallies; Newsquawk's settlement wrap, "WTI
    # (December) settled at USD 85.72/bbl, down 2.84"). 88.56 - 2.84 = 85.72. December - one contract
    # (last trade 20 Nov). CNBC's $85.39 and Tokenpost's $86.04 were other prints and are not carried
    # (wti_disputed_16nov).
    # v117: 17 Nov $86.01, +$0.29 (+0.34%) (MarketScreener, "December WTI crude oil contract closes up $0.29 ...
    # settles at $86.01"; Bloomberg via Rigzone). 85.72 + 0.29 = 86.01. 18 Nov $83.26, -$2.75 (-3.2%), its lowest
    # close since 26 Aug, on the EIA's crude build (Reuters, via FinanceFeeds and the Nation). 86.01 - 2.75 =
    # 83.26. 19 Nov $83.21, -$0.05 (-0.06%) (QNA, "US crude slips"; EnergyNow's 20 Nov report, "Thursday's $83.21
    # settlement"). 83.26 - 0.05 = 83.21. December - one contract.
    # v118: 20 Nov, DECEMBER'S LAST TRADING DAY, $83.98, +$0.77 (+0.93%) (Xinhua, via Bernama, "gained 0.77 U.S.
    # dollars, or 0.93 percent, to settle at 83.98"; EnergyNow; Kitco), down 5.17% on the week. 83.21 + 0.77 =
    # 83.98. Held in v117 on one source. January is the front month from 23 Nov; the next roll needs its own prior.
    # v132: 23 Nov, JANUARY, the front month since December expired on 20 Nov: $80.17, -$3.24 (Newsquawk, "WTI (F7)
    # settles USD 3.24 lower at 80.17"; the Nation, "US crude settled at US$80.17"). Its prior is January's OWN 20 Nov
    # settle, 80.17 + 3.24 = 83.41 - the item v124 left due - so the move is within one contract: -3.24 / 83.41 is
    # -3.88%. December's last settle, 83.98 on 20 Nov, is history (wti_dec_final).
    # v135: 24 Nov, January, $82.05, +$1.88 (+2.35%), after touching $79.07, its lowest since 10 Aug (CNBC, 25 Nov; World
    # Oil Monitor). 80.17 + 1.88 = 82.05; the prior is January's own 23 Nov settle, so no roll is crossed.
    # v136: 25 Nov, January, $83.68, +$1.63 (+1.99%) (Investing.com's history; the CMB News wrap); DTN's $83.62 was filed
    # before the settle (wti_disputed_25nov). No 26 Nov settle (Thanksgiving). 27 Nov $83.08, -$0.60 (-0.7%) (MLQ; Reuters,
    # via political.org; EnergyNow). 82.05 + 1.63 = 83.68; 83.68 - 0.60 = 83.08. The same contract throughout.
    # v137: 30 Nov, January, $82.40, -$0.68 (-0.82%), its biggest monthly fall since March 2020 (Reuters, via Rigzone; CNBC;
    # The Circuitry). 83.08 - 0.68 = 82.40. The same contract.
    # v140: 1 Dec, January, $86.41, +$4.01 (+4.87%), on the Gulf's tanker strikes (The Circuitry; the Nation; CMB News;
    # Investing.com's history). 2 Dec $86.99, +$0.58 (+0.67%), despite a 3.3m-barrel US crude build (Newsquawk's crude wrap,
    # "WTI (F7) settles USD 0.58 higher at 86.99"; Bloomberg, via Rigzone; The Circuitry). 82.40 + 4.01 = 86.41; 86.41 +
    # 0.58 = 86.99. The same contract.
    # v145: 3 Dec $84.36, -$2.63 (-3.02%), after $84.14 intraday, as US crude stocks rose 3.3m barrels and output stayed at
    # a record (DTN; Bloomberg, via Rigzone; the Nation). 86.99 - 2.63 = 84.36. The same contract.
    "wti_settle": 84.36, "wti_chg_pct": -3.02,
    "wti_date": "2026-12-03", "wti_contract": "2027-01",
    "wti_prev": 86.99, "wti_prev_date": "2026-12-02",

    "wti_disputed_25nov": [83.62],
    "wti_dec_final": 83.98,
    "wti_disputed_16nov": [85.39, 85.72],
    "wti_expired_contract": "2026-12",
    # The 2026 low MOVED and this model did not notice for nine days. 14.18 on
    # 17 Aug was widely reported as the year's low at the time, and was carried as
    # such; on 4 Sep the index slid to 13.80 just before the payrolls release and
    # then rebounded to close 14.32. Both are kept - the August print is still cited
    # historically, but it is no longer the low.
    "vix_2026_low": 13.80,     # 4 Sep intraday, before the payrolls print
    "vix_2026_low_date": "2026-09-04",
    # RETIRED 2026-09-25: vix_1m_avg 15.28, vix_1m_low 13.80, vix_1m_high 16.82.
    # A "30-day range" typed on ~2 Sep and never rolled: the Volatility tab printed
    # "13.80-16.82" for three weeks while the index closed at 17.84 and traded to
    # 18.17 on 10 Sep - a range that excluded its own high. Undated statistics over
    # a moving window are a clock nobody winds. The tile now derives its range from
    # vix_history and the two dated intraday extremes.
    # VIX futures strip. Effective centre = expiry + 15 days, because a VIX future
    # settles on 30-day forward implied vol; that centre is the t at which the
    # contract's level is the forward vol, and it is what the bootstrap interpolates
    # between. Four contracts are observable, so the curve no longer has to guess
    # across a five-month gap between Sep and Dec.
    # Levels only. The MATURITIES are derived below from the contract settlement
    # rule and VIX_QUOTE_DATE - see the note there for why they are no longer typed.
    # ROLLED 2026-09-16: the September contract settles today, and a settled
    # contract is not a forward price. Dropped rather than carried - the expiry
    # guard added on 14 Sep fires the moment it settles, which is what it was for.
    # The three that remain are still 4 September quotes and still stale; that is
    # disclosed rather than fixed, because no fresher strip has been found in
    # FOURTEEN consecutive days of looking - 20 days of age against a 30-day bound
    # on 2026-09-24 (Cboe and vixcentral are unreachable from the build host; the
    # one secondary figure found repeats the 4 Sep levels). Dropping the front contract moves the horizon blend by 0.04
    # and changes no fund's volatility tilt.
    # As of 2026-09-19 the cost of that staleness is MEASURED, not guessed: against
    # VIX3M on 11 Sep, re-anchored to the same spot, this curve reads 4.97% LOW.
    # The direction matters - the model's implied vol, and therefore its forecast
    # drawdowns, are marginally understated rather than overstated. Two checks now
    # bound it: the residual itself, and a hard stop when the strip passes one
    # roll window.
    # RE-QUOTED 2026-10-03 - the first fresh strip in 29 days of looking: Oct 18.65,
    # Nov 19.21, Dec 19.35, Jan 20.38 (Investing.com's VIX futures board, "as of
    # 2 October", via search). ONE source, so it is tested against something it
    # never saw: re-anchored to the VIX3M date's spot, its 3-month vol reads
    # within a quarter of a percent of the published VIX3M (see VIX3M_RESID). A
    # TradingView snapshot of the October contract at 20.40, undated, also lands
    # inside the 10% band - so VIX3M cannot tell the two apart, and the dated
    # reading is carried. January joins the strip, so the bootstrap reaches 0.34y.
    # RE-QUOTED 2026-10-10 - AND THE 2 OCT STRIP WAS WRONG FOR ITS DATE. Tested
    # against VIX3M on 6 and 7 Oct, re-anchored to each day's spot, the "2 Oct"
    # strip read 4.2-4.4% HIGH; it matched only the 1 Oct VIX3M (-0.3%) - the one
    # pair the old check had, dated a day before the strip. VIX fell 6.6% on 2 Oct,
    # so either the board was a 1 Oct snapshot labelled 2 Oct or the futures fell
    # about a point that day; either way it priced the wrong market. The 5 Oct
    # Cboe settlements (thetrading.tools): Oct 17.46, Nov 18.14, Dec 18.55, Jan
    # 19.33. Tested the same way they read -0.6% (6 Oct) and -0.9% (7 Oct); a
    # second source's 7 Oct settlements (Oct 17.33, Nov 17.65) sit just below them,
    # as the VIX did. An undated TradingView snapshot (Nov 20.70, Dec 20.65) is not
    # carried.
    # RE-QUOTED 2026-10-21 - the October contract settles today, so the 5 Oct strip
    # could not run past it. The 20 Oct Cboe settlements (thetrading.tools, the
    # 5 Oct strip's source): Nov 18.4881, Dec 18.6965 - October 17.2209 has settled
    # and is dropped. January was not found as a settlement (Cboe's board shows
    # 19.52 beside an intraday 17.34 spot, undated) and is not carried, so the curve
    # mean-reverts to the long run beyond December. Saxo's 19 Oct November 18.75
    # sits beside it, as the VIX did. Tested against the same close's VIX3M.
    # NOT RE-QUOTED in v92, though the strip is overtaken: the one later board reached is The
    # Industry Spread's 3 Nov settlements - November 19.8993 (from 20.3752 on the 2nd), December
    # 19.5477, January 20.1804, spot 20.834 - in no second source, and its spot is one of the four
    # disputed 3 Nov closes. cdn.cboe.com is blocked to this review. Its 30-day window ends 19 Nov,
    # a day after the November contract settles (18 Nov); re-quote before then or flag.
    # v94, STILL NOT RE-QUOTED, and now overtaken by 63%: Saxo's 6 Nov options brief has the 5 Nov
    # board in backwardation - November 23.75, December 21.65 under a 28.18 spot - and Cboe's own
    # settlement page (via search) has December at 17.9817 on 4 Nov. One source each, and a
    # Substack's "front future 25.55" disagrees; held to the 19 Nov window and flagged.
    # v98, STILL NOT RE-QUOTED: Saxo's 9 Nov options brief has the 6 Nov board still inverted -
    # November 22.25, 13.2% under a 25.64 spot, December 21.10 - again one source; nothing for
    # 9 Nov's close was found. Held to the 19 Nov window and flagged.
    # The 3 Nov and 5 Nov boards' own inputs (19.90 / 19.55 / 20.18; 23.75 / 21.65) RETIRED in v98:
    # nothing read them once the note quoted the newest board.
    # v100, STILL NOT RE-QUOTED: Saxo's 11 Nov options brief has the board back in contango - November
    # 19.20, December 19.77, an overnight quote - and Cboe's settlement page (via search) has November
    # (VX/X6) at 19.9067 on 10 Nov and 20.0091 on 9 Nov; nothing has December's settle. One source each,
    # and not the same session: held to the 19 Nov window and flagged. The 6 Nov board's input
    # (22.25 / 21.10) RETIRED: the note quotes the newest board.
    # v117 RE-QUOTED, two days past the 20 Oct strip's window: Cboe's daily settlement page has the 19 Nov
    # board - December (VX/Z6) 24.5357, from 21.9372 on the 18th, and January (VX/F7) 23.989 - and VIXChart's
    # term-structure page, citing Cboe's settlement, the same 24.54 and 23.99 under a 28.44 spot, in
    # backwardation. Two republications of the exchange's own settlement, as the 10-year's par curve is
    # taken. Saxo's 20 Nov brief prices December near 24.38 and January near 23.83 by put-call parity, a
    # different measure, and agrees on the shape. The November contract settled on 18 Nov and is off the
    # strip. The 11 Nov and 10 Nov boards' inputs (Saxo's 19.20 / 19.77, Cboe's 19.9067) RETIRED: the note
    # quotes the board carried.
    "vix_futs_levels": [("Dec", 2026, 12, 24.54), ("Jan", 2027, 1, 23.99)],
    "vix_futs_parity_20nov": [24.38, 23.83],
    "vix_fut_sep": 24.54,
    "vix_fut_dec": 24.54,
    # The superseded board, kept so its error is MEASURED on the page rather than
    # described: the same VIX3M test is run on it below. Now the 20 Oct strip (v117; the 5 Oct strip until
    # then - Oct 17.46, Nov 18.14, Dec 18.55, Jan 19.33).
    "vix_futs_prev_levels": [("Nov", 2026, 11, 18.49), ("Dec", 2026, 12, 18.70)],
    "vix_futs_prev_date": "2026-10-20",
    "vix_longrun": 19.5,
    "variance_risk_premium": 3.5,
    # IMF WEO, OCTOBER 2026 (13 Oct; the IMF's page; Yahoo Finance UK; EACCNY; Fortune):
    # euro area 1.1% in 2026, from July's 0.9%, and 1.2% in 2027, unchanged; world 3.1% and
    # 3.4% (imf_world_* below). THE SECOND TIME AN EDITION WAS MISSED: until v85 the Europe
    # note and the Report read July's 0.9% for 17 days after October's was out, because the
    # age bound (120 days) was wider than the cycle it guards (runbook 123); from v86 the
    # check reads the IMF's release calendar instead (WEO_WINDOWS; runbook 125). The July
    # update's global and emerging-market fields, which nothing read, are retired.
    "imf_weo_vintage": "2026-10-13",
    "imf_ea_2026": 1.1,
    # v108, for the regions' year-1 readings: the same October WEO's 2027 figures. Euro area 1.2%
    # (IMF; Yahoo Finance UK - unchanged from July's 1.2%); the US 2.3% in 2026 and 2027 (the IMF's
    # own Chapter 1; IANS, 12 Oct 2026).
    "imf_ea_2027": 1.2, "imf_us_2026": 2.3, "imf_us_2027": 2.3,
    # FactSet Earnings Insight, 23 Oct: forward 12-month P/E 18.7 for the S&P 500, below
    # its five-year (19.8) and ten-year (19.1) averages and the 19.0 of 30 Sep; 24% of
    # the index reported, 83% beating EPS estimates by 2.1% in aggregate (five-year
    # average 7.5%); Q3 blended growth 29.5%, from 29.2%; health care the one sector
    # with earnings down on a year.
    # v104 ROLLED: FactSet's 6 Nov update has the forward P/E at 17.7 on 5 Nov (7353.73 / $415.82 =
    # 17.68), the lowest since 1 Nov 2023 (17.5), against 22.0 at the start of the year - the E
    # rising 33.6% this year against the price's 7.4% (FactSet's report and its 9 Nov post; FX News
    # Group, "S&P 500 Forward P/E Falls to Three-Year Low"). Its season counts (88% reported, 84%
    # beating, growth 31.4%) are in FactSet's own pages only, so the 30 Oct counts are kept.
    # v110: FactSet's 13 Nov Earnings Insight (18.3x; Q3 blended growth 31.9%, 91% reported) was read through
    # search from FactSet's own PDF only; no second source by the cut-off.
    # v113 ROLLED: FactSet's 13 Nov edition has the forward P/E at 18.3 on 12 Nov (price 7,592.40, that day's
    # close), back above the 17.7 of 5 Nov, below the five- and ten-year averages and the 19.0 of 30 Sep, the
    # price down 0.8% since 30 Sep and the forward EPS up 3.3% (FactSet's report; FourWeekMBA, citing the
    # 18.3x). Its season counts (91% reported, 84% beating) are still in FactSet's own pages only.
    # v117: FactSet's 20 Nov edition was not found by the cut-off, so the 13 Nov edition's reading stands, with
    # the price it was struck on (7,592.40, the 12 Nov close) so the week's fall can be measured against it.
    # Newer Nasdaq-100 forward readings disagree - 17.86x (Dollar Liquidity, 19 Nov), 18.75x (ETFdb), 19.1x
    # (Bustudy, 19 Nov) - and are not carried (ndx_fwd_pe_disputed_19nov).
    "spx_fwd_pe_price": 7592.40,
    "ndx_fwd_pe_disputed_19nov": [17.86, 18.75, 19.1],
    # v136: FactSet's 20 Nov edition (EarningsInsight_112026) puts it at 17.1x, read through search; no second source
    # found and no 27 Nov edition (Thanksgiving), so 18.3x stays carried (spx_fwd_pe_20nov_one_source).
    "spx_fwd_pe_20nov_one_source": 17.1,
    "spx_fwd_pe": 18.3, "spx_fwd_pe_date": "2026-11-12", "spx_fwd_pe_prev": 17.7,
    "spx_fwd_pe_prev_date": "2026-11-05",
    "spx_fwd_pe_5y": 19.8, "spx_fwd_pe_10y": 19.1, "spx_fwd_pe_q3end": 19.0, "spx_fwd_pe_ytd_start": 22.0,
    # ROLLED in v94 to FactSet's 30 Oct update, now in a second source (GainingGreen, citing it):
    # 60% reported, 82% beating, by 1.9% in aggregate - the smallest surprise since Q4 2022 if it
    # holds - and Q3 blended growth 30.2%, from 29.5%; forward P/E still 18.7.
    "factset_date": "2026-10-30",
    "factset_beat_pct": 82, 
    "factset_q3_growth": 30.2, 
    # THE FIVE-YEAR EVIDENCE (2026-10-27), for the 5-year driver and regional readings.
    # Fed September SEP medians (FRED's FEDTARMD; TD Economics): 3.9% at end-2028, 3.6%
    # at end-2029, longer run 3.2% (some tables 3.25%). Five-year breakevens 2.37% on
    # 6 Oct (MacroMicro) and 2.48% on 23 Oct (FRED via commentary), 5y5y 2.20% on 23 Oct.
    # IMF October WEO: world 3.1% (2026), 3.4% (2027); Philippines 3.4% and 5.1%
    # (Philstar; Manila Bulletin). BSP after its 22 Oct hike: inflation 6.1% (2026), 6.0%
    # (2027), 3.3% (2028) (Philstar, Rappler, GMA). Shiller CAPE 40.7 in October
    # (Macroradar 40.71, thetrading.tools 40.7; GuruFocus 40.19 on 1 Oct), record 44.2
    # (Dec 1999), long-run median about 16.6. Long-term S&P EPS growth forecast 16.7%,
    # against 22.3% forecast and 9.5% realised a year since 1992 (Klement; Finimize) -
    # one analyst's figures. Brent December 2029 $72.32 and December 2030 $69.16 on
    # 15 Oct, front month $105.92 (CME settlements via Baratelli Institute; "low-$70s by
    # 2030", Commodity Board).
    # The end-2027 median, 4.1% (v71, for the 3-year view): FRED's FEDTARMD and the FRED
    # blog's SEP note, MUFG's 4.125% median dot; its own input, not the 2026 one reused.
    # The feeder's stated benchmark, 75% Nasdaq-100 Index (ATRAM's fund page for the A PHP
    # class; uitf.com.ph's A and D USD listings; the fact sheet). Its own input from v73:
    # until then the 75 in the fund's note traced only by landing within rounding of an
    # unrelated number (Brent's 75.5% y/y).
    "atrqiap_bench_ndx_pct": 75,
    "fed_sep_2027": 4.1, "fed_sep_2028": 3.9, "fed_sep_2029": 3.6, "fed_sep_longrun": 3.2,
    "be_5y_6oct": 2.37, "be_5y": 2.48, "be_5y5y": 2.20,
    "imf_world_2026": 3.1, "imf_world_2027": 3.4, "imf_ph_2026": 3.4, "imf_ph_2027": 5.1,
    # THE YEAR-1 EVIDENCE (v103, 15 Nov 2026), for the budget gauge's 1-year view (owner, 15 Nov:
    # "Update drawdown budget with 1, 3, 5, 10yrs deep research and analysis of macro economics
    # sentiments and market trends"). Each pair is two sources; a range where they differ.
    # The policy rate the futures price for late 2027: RateProbability's meeting table, 4.73% for
    # September 2027; the December 2027 SOFR future's implied rate, 4.78% (UCL Financial
    # Journalism) - against the Fed's own 4.1% median for the end of 2027. A range, not a figure.
    "fed_mkt_2027_lo": 4.73, "fed_mkt_2027_hi": 4.78,
    # US PCE inflation in 2027: 2.3% in the Philadelphia Fed's Q3 2026 survey of forecasters and in
    # the FOMC's June projections (core 2.4% in the survey).
    "us_pce_2027": 2.3, "us_core_pce_2027": 2.4,
    # The EIA's November STEO (inputs finalised 5 Nov; the EIA's release; Rigzone; Anadolu): Brent
    # $85.78 on average in 2027, from $83.74 a month earlier; Hormuz disruption easing to 1.9 mb/d
    # in the first half of 2027 and 1.3 mb/d in the second (the STEO, via Oil & Gas Journal).
    "eia_brent_2027": 85.78, "eia_brent_2027_prev": 83.74,
    "eia_hormuz_h1_2027": 1.9, "eia_hormuz_h2_2027": 1.3,
    # THE SIX-MONTH EVIDENCE (v112, 17 Nov 2026), for the gauge's months 1-6. The same STEO has global
    # stocks building 3.5 mb/d on average in the first half of 2027, which takes Brent below $90 only in
    # the second quarter (Rigzone; Dow Jones, via Morningstar; Oil & Gas Journal).
    "eia_stockbuild_h1_2027": 3.5, "eia_brent_q2_2027_below": 90,
    # S&P 500 earnings growth expected for 2027: 15% (LSEG I/B/E/S, via Reuters on 1 Oct, carried by
    # 24/7 Wall St.) and 16.1% (FactSet, 6 Nov) - a range, not a figure. The same FactSet report has
    # the forward P/E at 17.7 on 5 Nov, carried from v104 as spx_fwd_pe with its own date.
    "spx_eps_2027_lo": 15.0, "spx_eps_2027_hi": 16.1,
    "bsp_cpi_2026": 6.1, "bsp_cpi_2027": 6.0, "bsp_cpi_2028": 3.3,
    # v106 RE-READ: the cyclically adjusted P/E has eased to 38.9 in November, from October's 40.7, as
    # prices fell from the 6 Oct record (HistoryOfMarket, 38.9 at 6 Nov; the Buffett Indicator tracker,
    # 38.9); other November prints are 38.43 (MacroMicro), 38.8 (Chartrow, 12 Nov) and 39.86 (GuruFocus,
    # 1 Nov) - cape_disputed_nov. Still above every month but the 1999-2000 peak's.
    "cape": 38.9, "cape_date": "2026-11-06", "cape_prev": 40.7, "cape_high": 44.2, "cape_median": 16.6,
    "cape_disputed_nov": [38.43, 38.8, 38.9, 39.86],
    # Ten-year US equity return forecasts, for the valuation part's years 6-10 (v106): Vanguard 4.8-6.8%
    # a year (raised in the third quarter from 4.2-6.2%, on elevated valuations; Morningstar's and
    # Beinsure's reports of its model) against J.P. Morgan's 7.5% for US large caps (ltcma_edition).
    "vanguard_us_10y_lo": 4.8, "vanguard_us_10y_hi": 6.8,
    "ltg_eps": 16.7, "ltg_hist_fcst": 22.3, "ltg_hist_real": 9.5,
    "brent_dec2029": 72.32, "brent_dec2030": 69.16, "brent_front_15oct": 105.92,
    # December 2027 Brent, for the 3-year view (2026-10-27): $87.82 on a 22 Oct quote
    # (Farmbucks, intraday) and $86.46 on an undated table (Oilprice) - two quotes $1.36
    # apart, so carried as a range, not a settle.
    "brent_dec2027_lo": 86.46, "brent_dec2027_hi": 87.82,
    # Two newer NDX forward multiples disagree with each other - MacroMicro 20.50 for
    # October, Siblis 23.26 for September - so neither replaces the last verified 22.4.
    "ndx_fwd_pe_disputed": [20.50, 23.26],
    "ndx_fwd_pe": 22.4,
    "ndx_fwd_pe_10y": 22.9,
    "ndx_fwd_pe_5y": 24.7,
    "sxxp_fwd_pe": 15.37,
    "asia_fwd_pe": 10.5,
    "asia_eps_2026": 52.5,
    "asia_eps_2027": 27.5,
    # 11 Sep closes - the sell-off the Asia note describes. The note also carried
    # Nikkei -1.9%, KOSPI -1.8%, Samsung -3.5% and SK Hynix -2.2% with no inputs
    # behind them (they traced to unrelated 1.9 / 2.2 figures); on 2026-09-26 none
    # could be re-verified, and one source dates the leg down to the 10th, so the
    # percentages were dropped and the sell-off is dated 10-11 Sep.
    # 24 Sep: the Nikkei reopened from the 23 Sep equinox holiday +0.76% at 65,513.94
    # (TradingKey close). Corroborated by construction: Trading Economics' intraday
    # +0.99% at 65,665 implies the same prior close (~65,020) - two reports agreeing
    # on the base they moved from. Korea was shut for Chuseok, so the KOSPI has no
    # newer print than the one above.
    # 25 Sep: +1.30% to 66,364.20, a fifth straight gain (Business Standard). A
    # widely syndicated 66,345.07 (+831.08, +1.27%) was stamped 14:56 - before the
    # 15:30 close - and its own points miss the 24 Sep base by 0.05: an intraday
    # print. 65,513.94 x 1.0130 = 66,365; the close chains to its percentage.
    # 28 Sep: -486.58 (-0.73%) to 65,877.62 after touching 67,035 (News On Japan);
    # 66,364.20 - 486.58 = 65,877.62, which also re-confirms Friday's close.
    # 30 Sep: +1.94% (+1,270-odd) to 66,753.72, its highest close since 19 Aug; 1 Oct:
    # +2,203.00 (+3.30%) to 68,956.72 on Micron's forecast, the highest since 17 Aug;
    # 2 Oct: -647.26 (-0.94%) to 68,309.46 on profit-taking before the US payrolls
    # (Xinhua/Kyodo). 66,753.72 + 2,203.00 = 68,956.72 and 68,956.72 - 647.26 =
    # 68,309.46. A rival 66,866.47 for 30 Sep does not reproduce 1 Oct's points.
    # 5 Oct +1,637.40 (+2.40%) to 69,946.86; 6 Oct +737.12 (+1.05%) to 70,683.98,
    # the first close above 70,000 since 1 July (Kyodo / Edge). Both chain.
    # 7 Oct 70035.71 (-0.92%); 9 Oct 69030.92, -11.19 (-0.02%), after recovering
    # most of a near-900-point fall as SoftBank slid (Nikkei Inc., FRED, Il Sole).
    # The 8 Oct close is the one Nikkei's own move implies, 69042.11; a daily table
    # had 68520.50 (-2.16%), which Friday's published move does not reproduce.
    # 14 Oct 67744.29, a fifth straight fall; 15 Oct -3318.34 (-4.9%) to 64425.95,
    # the third-largest points fall on record, as Advantest and Tokyo Electron led
    # an AI and rate sell-off (Nikkei Inc., Japan Times).
    # 16 Oct +898.34 (+1.39%) to 65324.29 (Yahoo historical; Reuters via ad-hoc
    # news). Investing.com and Trading Economics' 65,619 (+1.66-1.85%) was a feed
    # snapshot and does not reproduce the points.
    # 19 Oct -407.59 (-0.62%) to 64916.70, after a 1,400-point intraday fall to
    # 63831.78 (uCapital, BBN Times, News On Japan); 20 Oct -841.28 (-1.30%) to
    # 64075.42 on AI-investment worries and oil (AP).
    # 21 Oct +545.82 (+0.85%) to 64621.24 as AI stocks led a rebound (AP; Il Sole 24
    # Ore / Radiocor). Investing.com's 64,696.00 (+0.97%) is a feed value.
    # 22 Oct -1713.40 (-2.65%) to 62907.84 on AI and chip selling with Brent back
    # above $110 (TradingKey, TradingView). A Reuters-based Investing.com headline has
    # -2.40%, which does not reproduce from 64621.24; the 2.65% does, exactly.
    # 23 Oct: -214.68 (-0.34%) to 62693.16 (Reuters; Nikkei's index page), tech off its
    # lows; 62907.84 - 214.68 = 62693.16. Investing.com's "-0.25%" was a pre-close print.
    # 26 Oct: -503.51 (-0.80%) to 62189.65, a third straight fall, on chip selling
    # (TokenPost; TradingKey 62189.60). 62693.16 - 503.51 = 62189.65.
    # 27 Oct: +1078.72 (+1.73%) to 63268.37 as chip and AI stocks rallied, SoftBank +5%
    # (Yahoo historical; AD HOC News; CNBC's live blog +1.73%). 62189.65 + 1078.72 =
    # 63268.37. v76-v77 CARRIED 63268.32 (+1078.67), five hundredths low: the 1.73% chain
    # check passes either way, so only re-reading the points caught it. Investing.com's
    # "+1.78%" headline does not reproduce from 62189.65; the 1.73% does.
    # 28 Oct: +685.82 (+1.08%) to 63954.19, Kioxia leading chips after SK hynix's quarter
    # (Jiji; AD HOC News "686 points higher"; Il Sole 24 Ore +1.08%). 63268.37 + 685.82 =
    # 63954.19 - which also confirms the corrected 27 Oct close. Held in v76-v77 among four
    # prints (63954.14, Yahoo's 64000.18, Investing.com's 64232 kept as the record).
    # 29 Oct: +705.28 (+1.10%) to 64659.47, a third straight gain on chip and AI shares
    # before the BoJ (Nikkei Indexes' own close; FRED NIKKEI225; News on Japan). 63954.19 +
    # 705.28 = 64659.47. v83 RECORDED 64594.00 (+639.81, Reuters via Investing.com) as
    # verified: a pre-close print, never carried, and wrong (runbook 119).
    # 30 Oct: -1369.36 (-2.12%) to 63290.11 as the AI sell-off reached Tokyo after
    # Alphabet's quarter and the BoJ held (Japan Daily Sun; News on Japan; CNBC -2.12%).
    # 64659.47 - 1369.36 = 63290.11. Trading Economics' 63154 (-2.33%) does not chain.
    # 2 Nov WITHHELD in v88: two closes, and BOTH chain off 63290.11 - 63081.86 (-208.25, -0.33%)
    # and Investing.com's 63108.00 (-182.11, -0.29%). RESOLVED in v89 at 63081.86 by four
    # sources: Reuters via Business Recorder and Arab News Japan ("ended 0.33% lower at
    # 63,081.86"), BBN Times, AD HOC News, and BigGo's "falls 208 points", as Kioxia fell 15.8% on
    # its outlook and Tokyo Electron's forecast limited the loss. Investing.com's was a pre-close
    # print. Tokyo was shut on 3 Nov (Culture Day).
    # 4 Nov, Tokyo's first session on the US midterm result: -893.23 (-1.42%) to 62188.63, after
    # falling as far as 60030.10 (-4.84%) at 13:37 on fears that a Democratic Congress would
    # restrict data-centre building; Kioxia, SoftBank Group and Tokyo Electron led the losses
    # (AD HOC News; CNBC, "pared some losses to close 1.42% lower at 62,188.63"). 63081.86 -
    # 893.23 = 62188.63; 893.23 / 63081.86 is 1.416%. Investing.com's automated "down 1.41%"
    # is the same move truncated.
    # 5 Nov: -1110.73 (-1.79%) to 61077.90, a fourth straight fall (Trading Economics, 61078 and
    # -1.79%; FINCHANNEL has 61077.90 as the 6 Nov session's prior). 62188.63 - 1110.73 =
    # 61077.90. Investing.com's automated "down 1.66%" does not reproduce from 62188.63.
    "nikkei_disputed_5nov_pct": [-1.66, -1.79],
    # 6 Nov: -3643.13 (-5.96%) to 57434.77, below 60,000, SoftBank and Advantest among the
    # heaviest losers as the AI sell-off reached Tokyo (Nikkei Indexes' own close; AP via
    # 96.1 BBB; AD HOC News; FINCHANNEL). 61077.90 - 3643.13 = 57434.77; 3643.13 / 61077.90 is
    # 5.965%. Investing.com's "down 6.04%" does not reproduce.
    # 9 Nov: +1340.73 (+2.33%) to 58775.50, out of bear-market territory as the chipmakers
    # recovered (Reuters, via MarketScreener; TokenPost, "closed at 58,775.50, up 1,340.73 points,
    # or 2.33%"). 57434.77 + 1340.73 = 58775.50. Investing.com's automated "up 2.51%" and Trading
    # Economics' 2.42% do not reproduce.
    # 10 Nov: +1684.08 (+2.87%) to 60459.58, back above 60,000, as the US chipmakers' rebound
    # carried over (AD HOC News, "Nikkei 225 closes at 60,459.58, up 2.87%"; AP, via CP24).
    # 58775.50 + 1684.08 = 60459.58.
    # 11 Nov: +789.01 (+1.31%) to 61248.59, a third straight gain as the chipmakers rallied
    # (TokenPost; AD HOC News; BBN Times; IBTimes). 60459.58 + 789.01 = 61248.59.
    # 12 Nov HELD: Investing.com's automated report has 60,816.00 (-432.59, -0.71%), which chains,
    # Business Upturn 60,758.34 (-0.80%) and, in v102, News On Japan "about 429 points" lower, near
    # 60,819 - three figures, none in two sources (nikkei_disputed_12nov).
    "nikkei_disputed_12nov": [60758.34, 60816.00, 60819.36],
    # v104: 12 Nov 60,819.36, -429.23 (-0.70%), snapping a three-day rise on the Nvidia news (Yahoo
    # Finance's history, 60,819.36; News On Japan via BBN Times, "fell about 429 points ... near
    # 60,819"; Investing.com, -0.71%). 61248.59 - 429.23 = 60819.36. 13 Nov 61,142.35, +322.99
    # (+0.53%), as chip stocks recovered (CNBC; Trading Economics' table; Vantage Markets). 60819.36 +
    # 322.99 = 61142.35 - the 13 Nov move chains only from 60,819.36, not from the 60,816.00 or
    # 60,758.34 also reported for 12 Nov (nikkei_disputed_12nov, open until Nikkei's own figure).
    # v110: 16 Nov 59,662.02, -1,480.33 (-2.42%), under 60,000, as Advantest (-11.1%) and Tokyo
    # Electron (-7.1%) took 1,072 points of the fall on doubts over AI data-centre spending after
    # Nvidia's chief executive resigned (Xinhua, "Tokyo stocks end lower, Nikkei falls below 60,000";
    # Jiji, via AD HOC News; IBTimes). 61142.35 - 1480.33 = 59662.02. The Topix fell 1.02% to 3,901.37.
    # A 59,676 (-1,467) does not chain (nikkei_disputed_16nov).
    "nikkei_disputed_16nov": [59662.02, 59676.0],
    # v113: 17 Nov 58,860.43, -801.59 (-1.34%), a second straight fall, under 59,000, on tighter US curbs on
    # AI-chip exports and caution before Nvidia's results, Advantest and SoftBank the biggest drags (IndexBox;
    # InfoQuest; NEWSTOP; Yahoo, via AFP). 59662.02 - 801.59 = 58860.43. Prints of 58,928 (Investing.com,
    # -1.23%) and 58,981.99 (Business Upturn, -1.14%) were taken before the close, and TradingKey's 58,860.38
    # does not chain; none is carried.
    "nikkei_13nov": 61142.35, 
    # v117: 18 Nov 59,024.28, +163.85 (+0.28%), its first gain in three sessions (Nikkei Indexes' own data;
    # Yahoo Finance; Longbridge, "closing at 59,024"). 58860.43 + 163.85 = 59024.28. 19 Nov 59,444.21, +419.93
    # (+0.71%), SoftBank and Tokyo Electron rallying (Nikkei Indexes; Yahoo Finance; Longbridge). 59024.28 +
    # 419.93 = 59444.21. 20 Nov 56,436.65, -3,007.56 (-5.06%), a six-month low, as the AI chip sell-off spread
    # from Wall Street, down 7.7% on the week (Investing.com, "Nikkei 225 down"; Reuters, via MarketScreener;
    # 24/7 Wall St.). 59444.21 - 3007.56 = 56436.65. GuruFocus' 56,517.50 (-4.90%) and Yahoo's 57,309.97 do not
    # chain (nikkei_disputed_20nov).
    "nikkei_disputed_20nov": [56436.65, 56517.50, 57309.97],
    "nikkei_20nov": 56436.65, "nikkei_20nov_chg_pct": -5.06,   # v118: 20 Nov under its own keys
    # v132: 24 Nov, Tokyo's first session since the holiday: +2207.98 (+3.91%) to 58644.63, after rising as much as 5.01%,
    # Advantest up 12.5%, on Jensen Huang's return to Nvidia (Yahoo Finance's quote; Rallies.ai, "Japan's Nikkei soars on
    # Huang's Nvidia comeback"). 56436.65 + 2207.98 = 58644.63. Trading Economics' 58,778 (+4.15%) and Investing.com's
    # +4.11% are other prints (nikkei_disputed_24nov).
    # v135: 25 Nov -1633.01 (-2.78%) to 57011.62 as the chip sell-off in New York on 24 Nov reached Tokyo, SoftBank Group
    # and Kioxia among the heaviest fallers (CNBC's quote page; TradingKey, "Japan, South Korea Stocks Plunge at Close").
    # 58644.63 - 1633.01 = 57011.62.
    # v136: 26 Nov +487.54 (+0.86%) to 57499.16, after 58251.93 in the morning (Longbridge; Nero Signal); Yahoo's 57,886.95
    # is another print (nikkei_disputed_26nov). 27 Nov +1211.95 (+2.11%) to 58711.11 as the chipmakers led, Tokyo's core
    # inflation of 2.9% notwithstanding (Longbridge, "KOSPI surges 4.3%, Nikkei 225 rises 2.1%"; TokenPost). 57011.62 +
    # 487.54 = 57499.16; 57499.16 + 1211.95 = 58711.11.
    # v137: 30 Nov +1359.64 (+2.32%) to 60070.75, back above 60,000 for the first time since 13 Nov on dip-buying of the AI
    # and chip names, Kioxia up 12.38% (Xinhua, via Bernama; Longbridge; GuruFocus); down 5.09% in November (Longbridge).
    # 1 Dec +285.10 (+0.47%) to 60355.85, a fourth straight gain (CNBC; Yahoo Finance's history; Longbridge). 58711.11 +
    # 1359.64 = 60070.75; 60070.75 + 285.10 = 60355.85. Investing.com's 60,349.00 (+0.46%) and Business Upturn's 60,436.46
    # are other prints (nikkei_disputed_1dec).
    # v140: 2 Dec +276.88 (+0.46%) to 60632.73, a fifth straight gain, after touching 61,764.47 (+2.33%) as the AI and chip
    # names rallied, then fading on profit-taking (AD HOC News; The Library; BigGo Finance). 60355.85 + 276.88 = 60632.73. A
    # print of 60,623 (+0.44%) is another (nikkei_disputed_2dec).
    # v143: 3 Dec +977.17 (+1.61%) to 61609.90, a sixth straight gain, the tech names leading, SoftBank Group up nearly 9% and
    # Kioxia over 7% (Longbridge; Investing.com, +1.61%; TradingKey; MarketScreener). 60632.73 + 977.17 = 61609.90.
    # v145: 4 Dec -1665.17 (-2.70%) to 59944.73, its first close under 60,000 in a week, after 62,157.84 in the morning,
    # SoftBank Group down more than 7% on the same OpenAI report (Jiji; Nikkei Indexes; FRED; TradingKey). 61609.90 -
    # 1665.17 = 59944.73.
    "nikkei_latest": 59944.73, "nikkei_latest_chg_pct": -2.70, "nikkei_latest_chg_pts": -1665.17,
    "nikkei_latest_date": "2026-12-04", "nikkei_disputed_24nov": [58778.0],
    "nikkei_3dec": 61609.90, "nikkei_3dec_chg_pct": 1.61, "nikkei_4dec_chg_pct": -2.70, "nikkei_round_level_4dec": 60000,
    "nikkei_2dec_chg_pct": 0.46,
    "nikkei_disputed_2dec": [60623.0], 
    "nikkei_1dec_chg_pct": 0.47,
    "nikkei_disputed_1dec": [60349.00, 60436.46],
    "nikkei_disputed_26nov": [57886.95],
    "nikkei_latest_prev": 61609.90,       # v145: 3 Dec's close
    # KOREA REOPENED from Chuseok on 28 Sep: KOSPI -191.18 (-2.70%) to 6,889.74 from
    # 7,080.92 on the 23rd; Samsung Electronics -5.43%, SK Hynix -5.05%; foreigners
    # net sold 3.24tn won (Korea Times, Seoul Economic Daily, IBTimes).
    # 29 Sep -0.27% to 6,870.81. 2 Oct: +32.39 (+0.46%) to 7,003.74, back above
    # 7,000 as Samsung (+2.79%) and SK Hynix (+3.21%) rebounded late on Micron's
    # results (Seoul Economic Daily, SBS).
    # Korea shut 5 Oct (National Foundation Day, observed). 6 Oct: -62.35 (-0.89%)
    # to 6,941.39 as foreigners sold chips ahead of earnings; Samsung -1.45%, SK
    # Hynix -3.69% (Seoul Economic Daily).
    # 7 Oct -137.49 (-1.98%) to 6803.90 (Yonhap); 8 Oct -177.97 (-2.62%) to
    # 6625.93, a third straight fall on oil and US rate fears (Korea Exchange via
    # JoongAng). Korea was shut on 9 Oct (Hangeul Day). Samsung's preliminary Q3
    # operating profit (8 Oct) was 107.4tn won, the first above 100tn, against a
    # 106.1tn consensus; TSMC's September revenue was +54.6% on a year earlier.
    # 14 Oct -26.54 (-0.44%) to 6008.81, a sixth straight loss (Asia Business
    # Daily, Seoul Economic Daily); 15 Oct -454.59 (-7.57%) to 5554.22 after a
    # circuit breaker halted trading, the lowest close since 7 April and 20.7%
    # below the 7003.74 of 2 Oct - a bear market in seven sessions. Foreigners net
    # sold 3.62tn won; SK Hynix and Samsung each fell about 10% on rate and AI
    # funding fears, after China's CXMT flagged a new DRAM design on 12 Oct.
    # 16 Oct +113.83 (+2.05%) to 5668.05 after touching 5809.94; foreigners net
    # buyers for the first time in nine sessions (Aju Press). Indonesia fell 11%
    # and tripped a circuit breaker on an MSCI downgrade warning.
    # 19 Oct +99.96 (+1.76%) to 5768.01 after opening more than 3% lower;
    # institutions bought, foreigners and retail sold (Seoul Economic Daily, SBS,
    # JoongAng). 20 Oct -215.27 (-3.73%) to 5552.74, the lowest close since 7
    # April, as foreigners and institutions sold (Seoul Economic Daily citing KRX;
    # KED Global). AP's 5539.05 ("-4%") was a pre-close figure; a KuCoin flash's
    # 5553.08 misses its own points. The index is down 17% in October, the worst
    # of the major markets.
    # 21 Oct +182.92 (+3.29%) to 5735.66 as chip stocks rallied after the US earnings
    # rebound (AP via WSLS; TokenPost "closes 3.29% higher").
    # 22 Oct -201.89 (-3.52%) to 5533.77, below the 20 Oct close, as the Bank of Korea
    # paused and chips sold - SK Hynix -5.48%, Samsung Electronics -4.02% (Aju Press,
    # TradingKey). 5735.66 - 201.89 = 5533.77.
    # 23 Oct: +16.53 (+0.30%) to 5550.30 after opening -2.36% at 5403.17 and touching
    # 5305.98 - a 4% intraday fall reversed - as SK Hynix rose 4.42% on halting
    # Solidigm's IPO review; Samsung +0.47% to 215,500 won; foreigners net sellers
    # (KED Global, Korea JoongAng Daily, Asia Business Daily). 5533.77 + 16.53 = 5550.30.
    # 26 Oct CORRECTED 2026-10-27: -80.83 (-1.46%) to 5469.47, a seven-month low, as
    # foreigners net sold 695.5bn won (Asia Business Daily; UPI citing Korea Exchange
    # data; Korea JoongAng Daily; Businesskorea). 5550.30 - 80.83 = 5469.47. v69-v72
    # carried TokenPost's 5469.59 (-80.71) and set the exchange figure aside as "a feed
    # value": both reproduce from 5550.30, so the chain could not choose, and the one
    # with the exchange behind it was the one dropped. Samsung Electronics -1.16%.
    # 27 Oct: +168.87 (+3.09%) to 5638.34 after a 4.9% intraday rise that triggered a
    # sidecar on program buying, as Anthropic's IPO filing revived the AI trade before
    # SK Hynix reports on the 28th (Asia Business Daily; Seoul Economic Daily;
    # MoneyToday). 5469.47 + 168.87 = 5638.34. A report that SK Hynix is weighing a
    # special dividend of about 16tn won is NOT a decision: the company says it is
    # reviewing shareholder returns and has decided nothing (MoneyToday).
    # 28 Oct: +374.10 (+6.63%) to 6012.44, after touching 6032.28, as SK hynix's record
    # quarter lifted the chipmakers and foreigners and institutions bought more than 1.7tn
    # won (Newsis; SBS Biz; Newspim; LCNews). 5638.34 + 374.10 = 6012.44. A 6023.73
    # (+6.8%) in one English report does not reproduce the exchange's points.
    # SK hynix (company release, 28 Oct; investingLive): third-quarter operating profit
    # 83.33tn won, +632% on a year and above the ~77tn expected, on revenue of 104.6tn,
    # and about 100tn won of shareholder returns planned for 2026 - 30tn or more in
    # dividends, 60tn or more in buybacks. It settles the 27 Oct dividend report.
    # 29 Oct: -74.78 (-1.24%) to 5937.66, back below 6,000 as Samsung fell more than 4% on
    # its detailed quarter (Seoul Economic Daily; SBS). 6012.44 - 74.78 = 5937.66.
    # 30 Oct: -206.92 (-3.48%) to 5730.74 after Alphabet's quarter revived the AI-spending
    # fear; a sell-side sidecar triggered at 10:05 and foreigners sold 1.6tn won (Seoul
    # Economic Daily; Korea Times). 5937.66 - 206.92 = 5730.74.
    # 2 Nov: +128.34 (+2.24%) to 5859.08 after opening at 5637.77, as investors bought the
    # chip heavyweights back (Seoul Economic Daily; Trading Economics; CNBC has the level).
    # 5730.74 + 128.34 = 5859.08. CNBC's "+2.38%" misses the points; Bloomingbit's "falls
    # 1.5%" was the morning.
    # 3 Nov: -210.29 (-3.59%) to 5648.79, as AI-spending fears hit Samsung Electronics and
    # SK hynix and caution before the US midterms; foreigners net sold about 1.5tn won, the
    # KOSDAQ -4.08% to 704.39 (Seoul Economic Daily; Financial News; Korea JoongAng Daily;
    # SBS; Bloomingbit). 5859.08 - 210.29 = 5648.79.
    # 4 Nov: +35.01 (+0.62%) to 5683.80 after a 7% swing on the US midterm count - opened at
    # 5786.13, high 5828.13, low 5421.72 in the afternoon on fears of tighter rules for AI data
    # centres; foreigners net sold 2.5072tn won (Seoul Economic Daily, "KOSPI Closes Up 0.62% at
    # 5,683.80"; Korea JoongAng Daily; BigGo). 5648.79 + 35.01 = 5683.80.
    # 5 Nov: -300.00 (-5.28%) to 5383.80 as SK hynix fell 9.5% and Samsung Electronics 7.6%
    # (Yonhap via FourWeekMBA; Trading Economics, 5384 and -5.28%). 5683.80 - 300.00 = 5383.80.
    # 6 Nov: -324.11 (-6.02%) to 5059.69, after a fall at the open tripped a circuit breaker
    # (Seoul Economic Daily, "KOSPI Plunges 6.02% to Close at 5,059.69"; the Korea Herald, citing
    # the exchange; AD HOC News; BigGo). 5383.80 - 324.11 = 5059.69. Seoul suspended the 140%
    # margin-collateral rule for three months from 9 Nov (Seoul Economic Daily; BigGo).
    # 9 Nov: -40.84 (-0.81%) to 5018.85, a third straight fall after a 2% intraday rise faded,
    # foreigners net sellers for a seventh session (Seoul Economic Daily, citing the Korea
    # Exchange; AD HOC News; the Korea Times; FN News). 5059.69 - 40.84 = 5018.85. TokenPost's
    # "-0.79%" does not reproduce.
    # 10 Nov: +220.28 (+4.39%) to 5239.13, ending three straight falls; a buy-side sidecar halted
    # program trading after a 4.55% open, Samsung Electronics +4.74% and SK hynix +6.69% (the
    # Korea Times; Korea JoongAng Daily; Seoul Economic Daily; CNBC). 5018.85 + 220.28 = 5239.13.
    # JournalArta's 5,235.14 (+4.31%) was written before the close.
    # 11 Nov: +136.23 (+2.60%) to 5375.36, a second day up (AD HOC News; BigGo; Yonhap; the Seoul
    # Economic Daily's 12 Nov report chains from it). 5239.13 + 136.23 = 5375.36.
    # 12 Nov: -32.63 (-0.61%) to 5342.73 (Seoul Economic Daily; Yonhap, via K-VIBE), after Nvidia's
    # fall in New York's after-hours. 5375.36 - 32.63 = 5342.73.
    # v104: 13 Nov 5290.53, -52.20 (-0.98%), under 5,300 as early gains faded and foreigners sold
    # (Seoul Economic Daily, "KOSPI Surrenders 5,300 Line After Early Gains Fade"; Bloomingbit, "Kospi
    # Closes Below 5,300"; Yahoo's prior close 5,342.73). 5342.73 - 52.20 = 5290.53. It opened 2.05%
    # higher at 5,452.41.
    # v110: 16 Nov 5100.50, -190.03 (-3.59%), a third straight fall, barely holding 5,100 as
    # foreigners sold 1.37tn won of tech shares on the Nvidia turmoil and ahead of its results and
    # Anthropic's listing; the Kosdaq fell 4.86% to 665.65 (NoCutNews; Korea JoongAng Daily; Yonhap, via
    # AD HOC News). 5290.53 - 190.03 = 5100.50. AD HOC's 13:02 print of 5,235.61 was midday.
    # v113: 17 Nov 4968.48, -132.02 (-2.59%), a fourth straight fall and its first close under 5,000 since
    # February, chipmakers sliding on AI-demand worries and US curbs on AI-chip exports before Nvidia's results,
    # foreigners selling again (Seoul Economic Daily, "KOSPI Falls 2.59% to Close at 4,968.48"; the Korea Herald;
    # Korea JoongAng Daily; SBS). 5100.50 - 132.02 = 4968.48. The foreign sale is put at 1.44-1.56tn won in
    # different reports, so no figure is carried.
    "kospi_13nov": 5290.53, 
    # v117: 18 Nov 5067.44, +98.96 (+1.99%), snapping a four-day fall and back above 5,000 (Longbridge; CNBC's
    # Asia close). 4968.48 + 98.96 = 5067.44. 19 Nov 5137.89, +70.45 (+1.39%), the Kosdaq +3.32% (CNBC; CappNotes'
    # Closing Look). 5067.44 + 70.45 = 5137.89. Longbridge's 5,099.34 (+0.63%) was a midday print. 20 Nov
    # 4869.96, -267.93 (-5.21%), back under 5,000, a ten-month low, Samsung Electronics down 7.01% and SK hynix
    # about 6% as foreigners and institutions sold, a sell-side sidecar halting program trading; down 7.9% on the
    # week (derived below) (SBS; KED Global; Financial News; 24/7 Wall St.). 5137.89 - 267.93 = 4869.96.
    "kospi_20nov": 4869.96, "kospi_20nov_chg_pct": -5.21,   # v118: 20 Nov under its own keys (see spx_20nov)
    # v124: 23 Nov 4708.54, -161.42 (-3.31%), its lowest close since 13 Jan (4692.64 then), down about 5% during the
    # session, which set off a sell-side sidecar, before institutions bought in the afternoon, on AI-valuation worries,
    # the plunge in US chip stocks and the prospect of more rate hikes; the Kosdaq -1.58% to 635.45, its lowest close
    # since 9 Dec 2024 (Seoul Economic Daily, "KOSPI Closes Down 3.31% at 4,708.54"; the Kyunghyang Shinmun, "'Black
    # Monday' averted"; SBS). 4869.96 - 161.42 = 4708.54.
    # v132: 24 Nov +297.49 (+6.32%) to 5006.03, back above 5,000 as chipmakers rallied on Huang's return (Seoul Economic
    # Daily; K-VIBE). 4708.54 + 297.49 = 5006.03. Prints of 5,020.63 (Business Upturn), 5,030.43 (Yahoo's table) and
    # 5,041.28 (Huo Xing, via KuCoin) do not agree with each other and are not carried (kospi_disputed_24nov).
    # v135: 25 Nov -308.52 (-6.16%) to 4697.51, Samsung Electronics -9.87% and SK Hynix -11.05%, as the US chip slump
    # returned (the Korea Daily, citing the Korea Exchange; TradingKey). 5006.03 - 308.52 = 4697.51, still above 13 Jan's
    # 4692.64, so its lowest close since then. TradingKey's 4,697.52 is a rounding (kospi_disputed_25nov).
    # v136: 26 Nov +13.70 (+0.29%) to 4711.21, after 4817.77 intraday (Longbridge; Yahoo's previous close). 27 Nov +204.47
    # (+4.34%) to 4915.68, on hopes of a larger state-backed stabilisation fund and the chip rebound (Yahoo Finance's quote;
    # Longbridge; TokenPost). 4697.51 + 13.70 = 4711.21; 4711.21 + 204.47 = 4915.68.
    # v137: 30 Nov +305.49 (+6.21%) to 5221.17, a buy-side sidecar set off during the session, as financial firms agreed to
    # fund the stock-market stabilisation fund and the chipmakers rallied (the Asia Business Daily, citing the Korea
    # Exchange; Seoul Economic Daily; PIQ Markets). 1 Dec +63.41 (+1.21%) to 5284.58, a fourth straight gain, paring a rise
    # of more than 3% as November's exports doubled on chips (Seoul Economic Daily; the Korea Times; Yonhap, via MLQ).
    # 4915.68 + 305.49 = 5221.17; 5221.17 + 63.41 = 5284.58. KuCoin's and TokenPost's 5,158.98 (+4.95%) is another print
    # (kospi_disputed_30nov).
    # v140: 2 Dec +64.28 (+1.22%) to 5348.86, a fifth straight gain, after rising more than 3% to 5,461.10 as foreigners
    # bought the chipmakers (Seoul Economic Daily; PIQ Markets; AD HOC News). 5284.58 + 64.28 = 5348.86.
    # v143: 3 Dec +169.41 (+3.17%) to 5518.27, a sixth straight gain and its first close above 5,500 since 4 Nov, after
    # 5,548.02 intraday, as pension funds and foreigners (a net 739.5bn won) bought Samsung Electronics, SK Hynix and the
    # power-equipment makers, the last on US permitting reform (Seoul Economic Daily; SBS; the Korea Times; MLQ).
    # 5348.86 + 169.41 = 5518.27.
    # v145: 4 Dec -276.72 (-5.01%) to 5241.55, ending six straight gains, after opening 1.83% higher and touching 5,682.55,
    # a sell-side sidecar set off at 2:43 pm, Samsung Electronics and SK Hynix down more than 6%, as the Wall Street Journal
    # reported OpenAI's November revenue about 20% under its own target (the Korea Times; the Korea Herald; Digital Today;
    # MLQ). 5518.27 - 276.72 = 5241.55. TradingKey's 5,241.52 (-5.02%) is another print (kospi_disputed_4dec).
    "kospi_latest": 5241.55, "kospi_latest_chg_pts": -276.72, "kospi_latest_chg_pct": -5.01,
    "kospi_latest_date": "2026-12-04", "kospi_latest_prev": 5518.27,
    "kospi_3dec": 5518.27, "kospi_3dec_chg_pct": 3.17, "kospi_4dec_chg_pct": -5.01, "kospi_disputed_4dec": [5241.52], "kospi_4dec_high": 5682.55,
    # v145: the 4 Dec report (the Wall Street Journal, via the Korea Times and Startup Fortune): OpenAI ended November with
    # revenue running about 20% under its own target; Samsung Electronics and SK Hynix fell more than 6%, SoftBank Group
    # more than 7% (the Korea Herald; TradingKey).
    "openai_rev_below_target_pct": 20, "kr_chip_majors_4dec_drop_pct": 6, "softbank_4dec_drop_pct": 7,
    "kospi_2dec_chg_pct": 1.22, "kospi_round_level_3dec": 5500,
    "kospi_1dec_chg_pct": 1.21, 
    "kospi_30nov_chg_pct": 6.21, "kospi_disputed_30nov": [5158.98],
    "vix_disputed_26nov": [26.80],   # Cboe's Thanksgiving overnight session (Investing.com; CNBC's -2.99 base), not a close
    "vix_disputed_30nov": [21.68, 21.72],   # v137: the Weekend Spread's and Vistap's prints against 21.96
    "vix_disputed_3dec": [18.40],   # v145: the Weekend Spread's 3 Dec print, against the 18.46 carried
    "vix_disputed_2dec": [18.35, 18.37, 18.39],   # v143: Nacionale's, TheStreet's and AD HOC News' 2 Dec prints, against the 18.38 carried
    "vix_futs_1dec_one_source": [19.60, 20.27],   # v140: thetrading.tools' 1 Dec settlements, December and January - one source
    # v136: Tokyo's November CPI (27 Nov): core 2.9% from 2.6%, against 3.0% expected, the fastest since July 2025; core
    # ex energy 2.5% from 2.6%; headline 2.8% from 2.7% (Trading Economics; MLQ; ActionForex).
    "jp_tokyo_core_cpi_nov": 2.9, "jp_tokyo_core_cpi_oct": 2.6, "jp_tokyo_core_cpi_nov_consensus": 3.0,
    "kospi_disputed_25nov": [4697.52],
    "kospi_disputed_24nov": [5020.63, 5030.43, 5041.28],
    "kospi_6nov_chg_pct": -6.02, "kospi_5nov_chg_pct": -5.28, 
    "kospi_3nov_chg_pct": -3.59, 
    "skhynix_q3_op_tn": 83.33, "skhynix_q3_op_yoy": 632, 
    "kospi_2oct": 7003.74,
    # TSMC Q3 (15 Oct): net income NT$763.06bn, +68.7% y/y, against NT$746.34bn
    # expected (LSEG); a sixth straight record quarter.
    "tsmc_q3_ni_yoy": 68.7, 
    "samsung_q3_op_tn": 107.4,
    # JPM LTCMA, ROLLED 2026-10-21 to the 2027 edition (published 19 Oct 2026): US
    # large cap 7.5% (+80bp on resilient profits), EM equity 7.1% (down as the AI and
    # capex tailwinds normalise) - developed markets above emerging for the first
    # time in the series. Every fund here moves to it together. The 2026 edition's
    # figures are kept as the record.
    "ltcma_edition": 2027,
    "ltcma_us_eq": 7.5, "ltcma_us_eq_prev": 6.7,
    "ndx_growth_premium": 1.3,     # NDX total return over US large cap in the build-up
    "qiap_capture": 78,            # covered-call upside capture, % of the NDX
    # EVERY COMPONENT OF EVERY GROSS RETURN IS AN INPUT, AND THE GROSS IS COMPUTED
    # FROM THEM. Until 2026-09-25 the three equity gross returns were typed beside a
    # note giving their recipe, and nothing checked one against the other. Two
    # happened to agree. The Nasdaq Equity Income figure did not: its note builds
    # 8.0% x 78% + 0.5% = 6.74%, and the engine carried 7.2% from the first build
    # on 2 Sep - 0.46pp of return, in the sleeve the optimiser put 70% into. The
    # 12 Sep traceability fix had made 78% and 1.3% inputs so the prose would
    # trace, but never wired them into the calculation: decorative inputs.
    "qiap_premium_lr": 0.5,        # option premium harvest at LONG-RUN implied vol, %/yr (E)
    "asia_target_mgmt_fee": 1.50,  # JPMAM's published management fee for the HK unit trust
    "asia_rerating": 1.0,          # re-rating credit in the Asia base, %/yr (E) - see CLAIMS
    "asia_div_drag": 0.5,          # dividend tilt's lower growth capture, %/yr (E)
    "tech_growth_premium": 3.5,    # tech earnings-growth premium over US large cap, %/yr (E)
    "tech_derating": 1.2,          # tech multiple de-rating drag, %/yr (E)
    "ltcma_em_eq": 7.1, "ltcma_em_eq_prev": 7.8,
}

# ----------------------------------------------------------------------------
# 1a. CRUDE CONTRACT ROLLS - derived, not typed
#     A settle only chains to the previous settle OF THE SAME CONTRACT. On
#     2026-09-23 the first pass compared November WTI prints against October's
#     final settle (the October contract expired on the 22nd), found a $2-5 gap,
#     and withheld a settle that was never in dispute. Which contract is the front
#     month on a given day is set by the exchange calendar, so - like the VIX
#     maturities below - it is derived here and never typed. Business days are
#     weekdays; exchange holidays are not modelled, which can move a last trading
#     day by one session around a holiday and is stated rather than hidden.
# ----------------------------------------------------------------------------
def _bizdays_before(d, n):
    while n:
        d -= _dt.timedelta(days=1)
        if d.weekday() < 5:
            n -= 1
    return d


def cl_last_trade(y, m):
    """NYMEX WTI (CL), delivery month (y, m): trading ends 3 business days before
    the 25th of the prior month, or 4 if the 25th is not a business day."""
    py, pm = (y - 1, 12) if m == 1 else (y, m - 1)
    d25 = _dt.date(py, pm, 25)
    return _bizdays_before(d25, 3 if d25.weekday() < 5 else 4)


def brent_last_trade(y, m):
    """ICE Brent, delivery month (y, m): trading ends on the last business day of
    the second month before delivery."""
    py, pm = (y, m - 2) if m > 2 else (y - 1, m + 10)
    d = _dt.date(py + (pm == 12), pm % 12 + 1, 1) - _dt.timedelta(days=1)
    while d.weekday() >= 5:
        d -= _dt.timedelta(days=1)
    return d


def front_contract(iso, last_trade):
    """The delivery month ('YYYY-MM') that is front month on date iso."""
    d = _dt.date.fromisoformat(iso)
    y, m = d.year, d.month
    while last_trade(y, m) < d:
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return f"{y}-{m:02d}"


# ----------------------------------------------------------------------------
# 1b. VIX FUTURES MATURITIES - derived, not typed
#     The strip's levels are quoted at a market close; its MATURITIES are a
#     function of the calendar. They used to be four hard-typed constants, and on
#     2026-09-10 an audit backed all four out to an implied base date of
#     6 September 2026 - a SUNDAY, matching neither the quote date (4 Sep, the
#     Friday close every level here comes from) nor AS_OF. Nothing checked them,
#     so the time axis had drifted away from the prices sitting on it, and would
#     have drifted further every time AS_OF moved.
#
#     They are now derived. A VIX future settles on the Wednesday 30 days before
#     the third Friday of the month AFTER the contract month; on that date it
#     pays out on 30-day forward implied vol, so the t at which the contract's
#     level IS the forward vol is the settlement date plus 15 days - the centre
#     of the 30-day window it prices. Maturities are measured from the QUOTE
#     DATE, not from AS_OF: the whole curve, spot included, is one market close,
#     and measuring a 4 Sep curve from a 9 Sep origin would misdate every point.
# ----------------------------------------------------------------------------

VIX_QUOTE_DATE = "2026-11-19"   # Thursday close - the date every VIX level here is from (v117)
VIX_FWD_WINDOW_D = 30           # a VIX future pays on 30-day forward implied vol
# The IMF's WEO months and the day by which each edition has been out in recent years
# (latest seen: 30 Jan 2024, 22 Apr 2025, 29 Jul 2025, 22 Oct 2024) - an ASSUMPTION about
# the calendar, read by the edition check (v86).
WEO_WINDOWS = ((1, 31), (4, 25), (7, 31), (10, 25))

def _third_friday(y, m):
    return [_dt.date(y, m, d) for d in range(15, 22)
            if _dt.date(y, m, d).weekday() == 4][0]

def vix_settlement(y, m):
    """Settlement date of the VIX future for contract month (y, m)."""
    ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
    return _third_friday(ny, nm) - _dt.timedelta(days=VIX_FWD_WINDOW_D)

def vix_maturity(y, m, quote=None):
    """Years from the quote date to the centre of the contract's 30-day window."""
    q = _dt.date.fromisoformat(quote or VIX_QUOTE_DATE)
    centre = vix_settlement(y, m) + _dt.timedelta(days=VIX_FWD_WINDOW_D // 2)
    return (centre - q).days / 365.0

# Everything about the latest spot derives from the history list - nothing is typed
# twice. The percentage move is computed, not asserted, so the chain cannot disagree
# with itself the way separate `latest` and `prev_close` fields could.
_VH = MACRO["vix_history"]
MACRO["vix_latest_date"], MACRO["vix_latest"] = _VH[-1]
# A dated close from the series, for prose that names a session other than the latest (v93).
_vh_close = lambda d: dict(_VH)[d]
MACRO["vix_prev_close"] = _VH[-2][1]
# The move the PAGE prints is the REPORTED one, at the precision it was reported.
# Until 2026-09-26 it was recomputed from the two rounded closes, which is not the
# same number: on 25 Sep the Volatility lede printed "-5.23%" from 14.85 / 15.67
# while the driver note beside it, and the source, said -5.24%. Two figures for one
# move on one page. (That pair was itself wrong - see vix_history: 14.87, -5.11% -
# but the rule stands whatever the data.) The recomputed value is kept,
# under its own name, for the audit; the chain check below ties the two together.
_vrep = MACRO["vix_reported_moves"][MACRO["vix_latest_date"]]
MACRO["vix_latest_chg_pct"] = float(_vrep)
# v121: vix_latest_chg_dp, vix_episode_high(_date) and vix_series_start RETIRED - published, and read by no
# note, page or check since the sentences that needed them were rewritten (the notes now read the series).

# The 10-year's headline level, its prior and its move, all DERIVED from the
# series. ust_10y was a scalar with its date in a comment, and the comment was
# wrong for two days. A series cannot carry a date it does not have.
_UH = MACRO["ust_10y_history"]
MACRO["ust_10y_date"], MACRO["ust_10y"] = _UH[-1]

_BH = MACRO["brent_history"]
MACRO["brent_date"], MACRO["brent"] = _BH[-1]
MACRO["brent_prev_date"], MACRO["brent_prev"] = _BH[-2]
# ON A ROLL DAY THE PRIOR IS THE NEW CONTRACT'S OWN (v88). The series' previous entry is the
# expired contract's last settle; the day's move is off the new contract's settle that same
# day. Until v88 the prior was always the series' previous entry, so on 2 Nov the page would
# have printed "down $12.87" (-10.94%, December's 117.64 to January's 104.77) for a session
# whose reported move is -$8.66 (-7.63%). The check on the pair's contract caught it.
MACRO["brent_prev_contract"] = front_contract(MACRO["brent_prev_date"], brent_last_trade)
if MACRO["brent_date"] in MACRO["brent_roll_priors"]:
    MACRO["brent_prev"] = MACRO["brent_roll_priors"][MACRO["brent_date"]]
    MACRO["brent_prev_contract"] = front_contract(MACRO["brent_date"], brent_last_trade)
# November WTI's 22 Sep settle, implied by its reported move - see wti_contract.
# Implied ONLY when no published prior was entered; a check requires that to
# coincide exactly with a contract roll.
MACRO["wti_prev_implied"] = "wti_prev" not in MACRO
if MACRO["wti_prev_implied"]:
    MACRO["wti_prev"] = round(MACRO["wti_settle"] / (1 + MACRO["wti_chg_pct"] / 100), 2)
MACRO["brent_yoy"] = round((MACRO["brent"] / MACRO["brent_yr_ago"] - 1) * 100, 2)
# ONE DECIMAL FROM THE EXACT RATIO, half-up (v94). Every quote printed the 2dp figure at 1dp, so
# 51.053% became 51.05 and then "51.0%" - a rounding of a rounding, a tenth low.
from decimal import Decimal as _Dec, ROUND_HALF_UP as _HUP
MACRO["brent_yoy_1dp"] = float(((_Dec(str(MACRO["brent"])) / _Dec(str(MACRO["brent_yr_ago"])) - 1) * 100)
                               .quantize(_Dec("0.1"), rounding=_HUP))
# A BASE PAST ITS BOUND IS NAMED, NOT HIDDEN (v93). Inside the three-day bound the move is
# "y/y"; past it, every quote of it names the base's own date, so no reader takes a
# four-day-short comparison for a year.
_yb = _dt.date.fromisoformat(MACRO["brent_yr_ago_date"])
_ya = _dt.date.fromisoformat(MACRO["brent_date"])
MACRO["brent_yr_ago_gap_d"] = abs((_ya.replace(year=_ya.year - 1) - _yb).days)
MACRO["brent_yr_ago_stale"] = MACRO["brent_yr_ago_gap_d"] > MACRO["brent_yr_ago_bound_d"]
MACRO["brent_yoy_on"] = (f"on its {_yb.day} {_yb:%b} {_yb.year} settle" if MACRO["brent_yr_ago_stale"]
                         else "y/y")
# On the week: against the settle seven calendar days earlier, same contract or None.
_wk = (_dt.date.fromisoformat(MACRO["brent_date"]) - _dt.timedelta(days=7)).isoformat()
# Same contract only (v88): on 2 Nov the settle seven days earlier was December's and the
# latest January's, so a "weekly change" between them would be the roll, not the market.
# A ROLL-DAY WEEK (v95): on 6 Nov the settle seven days earlier is 30 Oct's, December's last day,
# so the rule above gave no weekly change - but January's own 30 Oct settle is on record as the
# roll prior of the next session (brent_roll_priors["2026-11-02"]), which IS the same contract.
_bhd = dict(MACRO["brent_history"])
_cur_c = front_contract(MACRO["brent_date"], brent_last_trade)
_nxt = next((d for d, _ in MACRO["brent_history"] if d > _wk), None)
MACRO["brent_wk_base"] = (
    _bhd[_wk] if _wk in _bhd and front_contract(_wk, brent_last_trade) == _cur_c
    else MACRO["brent_roll_priors"][_nxt] if (_wk in _bhd and _nxt in MACRO["brent_roll_priors"]
                                              and front_contract(_nxt, brent_last_trade) == _cur_c)
    else None)
MACRO["brent_wk_chg_pct"] = (round((MACRO["brent"] / MACRO["brent_wk_base"] - 1) * 100, 1)
                             if MACRO["brent_wk_base"] else None)
# The page says which contract when the week spans a roll: the continuous front month fell further,
# from December's last settle, and a reader comparing the two needs to know they differ.
MACRO["brent_wk_via_roll"] = bool(MACRO["brent_wk_base"]) and _wk in _bhd and front_contract(_wk, brent_last_trade) != _cur_c
# "16 of 18 dot-plot participants" - the 16 is the one-more and two-more groups
# together, derived so the note's count has its own input rather than tracing to
# whatever else happens to equal 16.
# How far spot sits below the four-month high, and the day's move, both DERIVED so
# the notes quoting them cannot drift from the levels they come from.
# NOT ACROSS A ROLL. The $108.75 settle high of 15 Sep is November's; December,
# front month since 1 Oct, traded $5.47 below November on the day it took over.
# "X% below the high" between two contracts measures the roll, not the market -
# the same reason WTI's cross-roll weekly change is not quoted. Derived only when
# the high and the latest settle are the same contract, else None, and the page
# says which contract the high belongs to.
MACRO["brent_high_contract"] = front_contract(MACRO["brent_high_date"], brent_last_trade)
MACRO["brent_contract"] = front_contract(MACRO["brent_date"], brent_last_trade)
MACRO["brent_off_high_pct"] = (round((1 - MACRO["brent"] / MACRO["brent_high"]) * 100, 2)
                               if MACRO["brent_high_contract"] == MACRO["brent_contract"] else None)
# None when the latest settle was RECOVERED rather than reported (see
# brent_recovered); the checks then require the recovery instead.
MACRO["brent_chg_reported"] = MACRO["brent_reported_moves"].get(MACRO["brent_date"])
MACRO["brent_session_high_date"], MACRO["brent_session_high"] = max(
    MACRO["brent_session_highs"].items())
# The peso's year-to-date loss of VALUE, which is what a peso holder experiences:
# 1 - base/spot, not spot/base - 1. Both conventions are in circulation and they
# differ by half a point at this level, so the one that reaches the portfolio is
# the one computed, and it is computed rather than typed.
MACRO["usdphp_ytd_pct"] = round(
    (1 - MACRO["usdphp_2025_close"] / MACRO["usdphp"]) * 100, 2)
MACRO["kospi_off_2oct_pct"] = round((1 - MACRO["kospi_latest"] / MACRO["kospi_2oct"]) * 100, 1)
# v117: Seoul's and Tokyo's week to 20 Nov, DERIVED from the 13 Nov closes (24/7 Wall St. reported -7.9% and -7.7%).
MACRO["kospi_wk_20nov_pct"] = round((MACRO["kospi_20nov"] / MACRO["kospi_13nov"] - 1) * 100, 1)
MACRO["nikkei_wk_20nov_pct"] = round((MACRO["nikkei_20nov"] / MACRO["nikkei_13nov"] - 1) * 100, 1)
# v118: Brent's week to 20 Nov, DERIVED from the series (January at both ends; EnergyNow reported -3.41%).
MACRO["brent_wk_20nov_pct"] = round((dict(MACRO["brent_history"])["2026-11-20"]
                                     / dict(MACRO["brent_history"])["2026-11-13"] - 1) * 100, 2)
MACRO["spx_off_record_pct"] = round((1 - MACRO["spx_close"] / MACRO["spx_record_close"]) * 100, 1)
# v117: the price's move since FactSet's reading, and the multiple it implies on that reading's earnings -
# this review's arithmetic on a dated estimate, DERIVED, never typed, and printed as such.
MACRO["spx_since_fwd_pe_pct"] = round((MACRO["spx_close"] / MACRO["spx_fwd_pe_price"] - 1) * 100, 1)
MACRO["spx_fwd_pe_implied"] = round(MACRO["spx_fwd_pe"] * MACRO["spx_close"] / MACRO["spx_fwd_pe_price"], 1)
# v117: the week to 20 Nov, DERIVED from the 13 Nov base closes (AP reported -8.6%, -8% and -10%).
MACRO["spx_wk_20nov_pct"] = round((MACRO["spx_20nov"] / MACRO["spx_13nov"] - 1) * 100, 1)
MACRO["nasdaq_wk_20nov_pct"] = round((MACRO["nasdaq_20nov"] / MACRO["nasdaq_13nov"] - 1) * 100, 1)
MACRO["dow_wk_20nov_pct"] = round((MACRO["dow_20nov"] / MACRO["dow_13nov"] - 1) * 100, 1)
MACRO["spx_wk_27nov_pct"] = round((MACRO["spx_27nov"] / MACRO["spx_20nov"] - 1) * 100, 1)
MACRO["nasdaq_wk_27nov_pct"] = round((MACRO["nasdaq_27nov"] / MACRO["nasdaq_20nov"] - 1) * 100, 1)
MACRO["dow_wk_27nov_pct"] = round((MACRO["dow_27nov"] / MACRO["dow_20nov"] - 1) * 100, 1)
# v137: Brent's November on the front month, each end its contract's last day (December's 30 Oct, January's 30 Nov) - the
# basis of the reported "nearly 19%" (Dow Jones, via The Library; the Nation).
MACRO["brent_nov_chg_pct"] = round((dict(MACRO["brent_history"])["2026-11-30"]
                                    / dict(MACRO["brent_history"])["2026-10-30"] - 1) * 100, 1)
MACRO["brent_feb_30nov"] = MACRO["brent_roll_priors"]["2026-12-01"]
# v140: 1 Dec's move on February, off its own 30 Nov settle - the roll day's reported +4.81% (the Nation; The Circuitry)
MACRO["brent_1dec_chg_pct"] = round((dict(MACRO["brent_history"])["2026-12-01"] / MACRO["brent_roll_priors"]["2026-12-01"] - 1) * 100, 2)
MACRO["brent_jan_feb_spread_30nov"] = round(dict(MACRO["brent_history"])["2026-11-30"] - MACRO["brent_feb_30nov"], 2)
MACRO["brent_wk_27nov_pct"] = round((dict(MACRO["brent_history"])["2026-11-27"]
                                     / dict(MACRO["brent_history"])["2026-11-20"] - 1) * 100, 2)
MACRO["brent_chg_pts"] = round(MACRO["brent"] - MACRO["brent_prev"], 2)
MACRO["usdphp_chg_ctvo"] = round((MACRO["usdphp"] - MACRO["usdphp_prev"]) * 100, 1)
# The vessel-count drop the geopolitics note quotes in order to correct it. Derived
# rather than typed so the figure and the counts it comes from cannot drift apart -
# and so the note's own arithmetic is auditable rather than asserted.
MACRO["hormuz_vessel_drop_pct"] = round(
    (1 - MACRO["hormuz_transits"] / MACRO["hormuz_baseline"]) * 100, 0)
# How stale the PortWatch reading is at this review, against its own publication
# cadence. Derived, so it cannot be described as fresh once it is not.
MACRO["hormuz_transits_age_d"] = (
    _dt.date.fromisoformat(REVIEW_DATE)
    - _dt.date.fromisoformat(MACRO["hormuz_transits_date"])).days

MACRO["vix_futs"] = [(lbl, round(vix_maturity(y, m), 4), lvl)
                     for lbl, y, m, lvl in MACRO["vix_futs_levels"]]
# BY LABEL, not by position. "vix_fut_dec" was the strip's LAST contract, which
# was December until January joined on 2026-10-03 - and the page then printed
# January's 20.38 as "December future" and "prices 20.38 by December". The front
# contract keeps its historical name (vix_fut_sep) and is still the first.
MACRO["vix_fut_sep"] = MACRO["vix_futs"][0][2]
MACRO["vix_fut_dec"] = next(lvl for lbl, _, lvl in MACRO["vix_futs"] if lbl == "Dec")
# The gaps the volatility note quotes, DERIVED so the note cannot type them (v94).
MACRO["vix_lr_gap"] = round(MACRO["vix_latest"] - MACRO["vix_longrun"], 2)
# (vix_strip_gap RETIRED v121: the note states the strip's distance as _STRIP_MOVE, and nothing read it.)
# THE LATEST PH CPI, BY MONTH (v95). The real-yield card read September's 7.2% for two days after
# October's 7.8% was out - the second time it lagged a release (August's 6.1% in October) - because
# the payload named one month's key. It now takes the newest monthly print on record before AS_OF's
# month; the audit re-derives the choice from the payload.
_MONS3 = "jan feb mar apr may jun jul aug sep oct nov dec".split()
_asm = _dt.date.fromisoformat(AS_OF).month
MACRO["ph_cpi_latest_key"] = min((k for k in MACRO if re.fullmatch(r"ph_cpi_(" + "|".join(_MONS3) + ")", k)),
                                 key=lambda k: (_asm - (_MONS3.index(k[7:]) + 1)) % 12 or 12)
MACRO["ph_cpi_latest"] = MACRO[MACRO["ph_cpi_latest_key"]]
MACRO["ph_cpi_latest_month"] = _dt.date(2000, _MONS3.index(MACRO["ph_cpi_latest_key"][7:]) + 1, 1).strftime("%B")
# v97: the 6 Nov reports by source; the dispute list is read from them, so the prose and the list agree.
MACRO["vix_disputed_6nov"] = sorted(MACRO["vix_6nov_reports"].values())
MACRO["vix_disputed_10nov"] = sorted(MACRO["vix_10nov_reports"].values())
# (vix_withheld_lo_lr_gap, the lowest withheld report against the long run, RETIRED in v98 with the
# dispute it described: nothing is withheld, and the note reads the settled close.)
# (vix_spike_retraced_pct, the share of the 5 Nov jump given back, RETIRED v121: v98-v100's notes quoted it,
# no text has since v117, and with the VIX above its 5 Nov close it read -67%, a "retrace" that is a new high.)
MACRO["iran_frozen_funds_bn"] = 8    # the Iranian funds frozen in Qatar in the reported framework (Israel Hayom; Oilprice)
# THE 1-YEAR GAP TEST (v98). The peso's 1-year fall against the dollar as the feeder table itself
# implies it (one fund, two unit classes); a target's dollar return carried into pesos by it; and
# the gap to the feeder, which should be about the trust fee.
MACRO["fx_1y_implied_pct"] = round(((1 + MACRO["feeder_1y"]["ATRGLDV"] / 100)
                                    / (1 + MACRO["gldv_feeder_usd_1y"] / 100) - 1) * 100, 2)
MACRO["gtec_target_1y_php"] = round(((1 + MACRO["gtec_target_1y"] / 100)
                                     * (1 + MACRO["fx_1y_implied_pct"] / 100) - 1) * 100, 2)
MACRO["gtec_gap_1y_pp"] = round(MACRO["gtec_target_1y_php"] - MACRO["feeder_1y"]["ATRGTEC"], 2)

# ----------------------------------------------------------------------------
# 1c. PENDING CATALYSTS
#     Scheduled events that land AFTER the as-of date and are therefore NOT in
#     any number on this page. They are listed so a reader knows what the model
#     cannot know yet, and checked so the page can never describe an event in the
#     future tense once its date has passed - the failure mode that has produced
#     four stale-figure defects in this changelog.
# ----------------------------------------------------------------------------

# Postponed with no new date, so it is NOT a dated catalyst. Recorded here rather
# than dropped, because "the thing that was going to resolve this did not happen" is
# itself information the page should carry. (2026-09-14.)
# Emptied 2026-10-21: the Oman talks called off on 14 Sep were superseded by the
# UN meeting of 22 Sep and then the Qatar-Pakistan channel; five weeks on, the entry
# described history, not a pending event. The mechanism stays for the next one.
POSTPONED = []

# The day of a dated input, "29 Oct" (v84; defined here from v92, so the catalysts can use it): a note's date moves with the value it dates.
def _dval(d):
    d_ = _dt.date.fromisoformat(d)
    return f"{d_.day} {d_:%b}"
def _dday(k):
    return _dval(MACRO[k])
# A count in prose, as a word under ten (v92): "reported four ways" reads the list it counts.
def _nword(n):
    return ("zero one two three four five six seven eight nine".split()[n] if 0 <= n < 10 else str(n))

# 29-30 Oct (v84): US GDP and September PCE, the ECB's hold and the BoJ's hold happened
# and moved into the notes; October payrolls joins.
# v92 (4 Nov): the midterm result is RETIRED - Democrats won both chambers (CBS; CNN; Variety),
# Asia's 4 Nov sessions carried here traded on it, and the notes say New York's first session on
# it is not in these numbers. The next scheduled releases and decisions join, each dated by its
# source: PSA's October CPI on 5 Nov (BusinessWorld; BusinessMirror); BLS's October CPI on 10 Nov
# (Thrive in Markets and eco3min, from the BLS schedule); the FOMC decides on 9 Dec, the second
# day of its 8-9 Dec meeting; BSP's next meeting is bsp_next_meeting; the ECB decides on 17 Dec
# (its own calendar; eco3min); the BoJ on 18 Dec, the second day of its 17-18 Dec meeting
# (Finance Calendar; TradersWeek; MNI).
# v95 (6 Nov): three dates now in two sources join - China's October CPI on 9 Nov (Lundgreen's
# Investor Insights; Trading Economics' week ahead), Nvidia's third-quarter results on 17 Nov
# (Investing.com, from the company's notice; MarketBeat), the Bank of Korea on 26 Nov
# (Investing.com's calendar; Robinhood's event contract). US PPI on 13 Nov is in one source.
CATALYSTS = [
    # v94: the US October jobs report (6 Nov) RETIRED - out at 8:30 ET, 165k, in the growth note.
    # v94: Philippine October inflation (5 Nov) RETIRED - 7.8%, now in the notes.
    # v98: Philippine third-quarter GDP (9 Nov) RETIRED - 2.1%, in the notes; China's October CPI
    # (9 Nov) RETIRED - 0.7%, with the 5.7% PPI, in the notes. ADDED: US October producer prices on
    # 13 Nov and retail sales on 17 Nov (fedratecalc's November calendar; Smart Calendars; TradingKey's
    # week ahead for the PPI) and the APEC leaders' meeting in Shenzhen on 18-19 Nov (the APEC China
    # 2026 record; the News Tribune; SCMP). US October CPI (10 Nov) RETIRED - out at 13:30 UTC, +0.4% and
    # core +0.3%, in the inflation and monetary notes.
    # v100: nothing on the calendar has passed (the PPI is on 13 Nov). ADDED: the minutes of the 27-28 Oct
    # FOMC on 18 Nov at 2 pm ET (the Fed's monetary-policy page; fedratecalc's minutes schedule). Nvidia's
    # date re-confirmed for 17 Nov (Nvidia's 28 Oct notice, via Investing.com; MarketBeat).
    # v104: US October producer prices (13 Nov) RETIRED - +0.3% on the month, 6.5% on the year, in the
    # inflation and monetary notes; Japan's third-quarter GDP (16 Nov, 08:50 JST, before the cut-off)
    # RETIRED - -0.1% at an annual rate, in the growth note.
    # v117: US October retail sales (17 Nov) RETIRED - +0.2%, the control group +0.6%, in the growth note;
    # Nvidia's third-quarter results (17 Nov) RETIRED - $115.8bn of revenue against about $109bn expected, in the
    # earnings note; the FOMC minutes (18 Nov) RETIRED - almost all members expecting further hikes, in the
    # monetary note; the APEC leaders' meeting (18-19 Nov) RETIRED - held; no outcome found in two sources by the
    # cut-off, so none is quoted. Not added: October PCE and the second estimate of third-quarter GDP, both dated
    # 25 Nov by one calendar only (FinanceCalendar).
    # v118: APEC's outcome found (RFE/RL; Fox News; SCMP), in the geopolitics and Asia notes. ADDED: October PCE and
    # the second estimate of third-quarter GDP on 25 Nov at 8:30 ET, now on the BEA's own release schedule (BEA 26-40,
    # 26-41) as well as FinanceCalendar.
    # v136: RETIRED the 25 Nov US releases (New York's 27 Nov session is carried) and the 26 Nov Bank of Korea decision
    # (a hike to 3.25%, in the Asia note). ADDED Philippine November inflation on 4 Dec and US November CPI on 10 Dec.
    # v122: ADDED the OPEC+ ministerial meeting on 29 Nov, which sets the 2027 output framework (OPEC's 1 Nov statement;
    # Reuters, via Engineering News; FinanceFeeds' week ahead), and the US November jobs report on 4 Dec at 8:30 ET, the
    # last before the Fed (BLS's release schedule; FinanceCalendar; ForexFundamentals). Not added: Philippine November
    # inflation, whose release date is in no schedule found (a third-party site's "no later than 4 Dec" only).
    # v137: RETIRED the OPEC+ meeting (29 Nov) - no 2027 targets set; first-quarter targets kept, a decision in June or
    # sooner (Bloomberg, via BusinessDay; AP; Rigzone), in the geopolitics note.
    # v145: RETIRED Philippine November inflation (4 Dec) - 7.4%, from 7.8%, in the Philippines and inflation notes. The US
    # jobs report stays until New York's 4 Dec session is carried: it is out, and in no US price yet.
    ("2026-12-04", "US November jobs report",
     f"Out at 8:30 ET, after the session carried, and in no US price yet: payrolls fell by {abs(MACRO['us_payrolls_nov']):,} "
     f"against {MACRO['us_payrolls_nov_consensus_range'][0]:,} to {MACRO['us_payrolls_nov_consensus_range'][1]:,} expected, "
     f"September and October revised down {abs(MACRO['us_payrolls_rev_2m']):,}, and unemployment eased to "
     f"{MACRO['us_unemployment']}% from {MACRO['us_unemployment_oct']}% (the BLS; CNBC) - the last print before the Fed."),
    ("2026-12-09", "Fed decision",
     f"FedWatch has a hike at {MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}, "
     f"the meeting the {_nword(MACRO['fed_oct_votes_hike'])} dissents of {_dday('fed_oct_decision_date')} pointed at; "
     f"October's core CPI, {MACRO['us_core_cpi_oct_mom']}% on the month, met Governor Waller's test for considering a "
     "half-point."),
    ("2026-12-10", "US November CPI",
     f"At 8:30 ET (the BLS's schedule), a day after the Fed: October's core rose {MACRO['us_core_cpi_oct_mom']}% on the "
     "month."),
    (MACRO["bsp_next_meeting"], "BSP decision",
     f"Governor Remolona has left it open after the half-point of {_dday('bsp_decision_date')}; October's and "
     "November's inflation decide it."),
    ("2026-12-17", "ECB decision",
     "No commitment was made in October; Lagarde's last months, with energy inflation still high."),
    ("2026-12-18", "BoJ decision",
     f"The BoJ held at {MACRO['boj_rate']:.2f}% on {_dday('boj_oct_decision_date')} with a hike flagged for December."),
]
# WHICH CLOCK DECIDES THAT A CATALYST HAS HAPPENED (2026-10-28). AS_OF is the newest
# session carried, often Asia's, a day ahead of New York's. A US event is past once a US
# session ON OR AFTER its date is carried, so it is read against the US equity date;
# every other catalyst against AS_OF.
# v122: ONE RULE FOR WHICH EVENTS ARE AMERICAN, the audit's own pattern. Until v122 this was a hand list naming
# "Fed decision" alone, so the 25 Nov PCE was read against Asia's clock, while the audit's pattern missed "Fed
# decision": on the next day Asia led New York, each would have retired a different event a day early. Each
# catalyst now publishes its clock, and the audit holds it to the audit's own pattern.
US_CATALYST_RE = r"^(Fed decision|FOMC\b|Nvidia\b|US .*\b(GDP|PCE|CPI|PPI|payrolls|jobs report|retail sales|midterm))"
CATALYST_CLOCK = {n: "equity_date" for _, n, _ in CATALYSTS if re.match(US_CATALYST_RE, n)}
# v136: the self-test named one event ("US October PCE"), so retiring that event once it had passed broke the build;
# it now asks that the US pattern catch the Fed and at least one US release, whichever are listed.
assert "Fed decision" in CATALYST_CLOCK and any(n.startswith("US ") for n in CATALYST_CLOCK)

# ----------------------------------------------------------------------------
# 2. VOLATILITY TERM STRUCTURE
#    Piecewise forward-variance curve bootstrapped from the observable VIX
#    complex, then mean-reverted to the long-run anchor.
#      sigma(0->T) = sqrt( (1/T) * integral_0^T sigma_f(t)^2 dt )
# ----------------------------------------------------------------------------

KAPPA = 1.5   # OU mean-reversion speed on vol beyond the last liquid future

def _seg_var(s_a, s_b, dt):
    """Integral of a linearly-interpolated vol segment's variance.
    For sigma(t) = a + b t, mean of sigma^2 = (a^2 + a*b_end + b_end^2)/3."""
    return (s_a * s_a + s_a * s_b + s_b * s_b) / 3.0 * dt

# Knots: spot at t=0, then each observable future at its effective centre.
VOL_KNOTS = [(0.0, MACRO["vix_spot"])] + [(t, v) for _, t, v in MACRO["vix_futs"]]

def fwd_vol(t):
    """Forward 30-day implied vol (annualised, %) at time t years from now.

    Piecewise-linear through every observable point on the strip, then
    OU mean-reversion toward the long-run anchor past the last liquid contract.
    """
    if t <= 0:
        return VOL_KNOTS[0][1]
    for (ta, va), (tb, vb) in zip(VOL_KNOTS, VOL_KNOTS[1:]):
        if t <= tb:
            return va + (vb - va) * (t - ta) / (tb - ta)
    t_last, v_last = VOL_KNOTS[-1]
    vinf = MACRO["vix_longrun"]
    return vinf + (v_last - vinf) * math.exp(-KAPPA * (t - t_last))

def _fwd_vol_on(knots, t):
    """fwd_vol against an arbitrary knot set - used to re-anchor the curve to a
    different t=0 without mutating the published one."""
    if t <= 0:
        return knots[0][1]
    for (ta, va), (tb, vb) in zip(knots, knots[1:]):
        if t <= tb:
            return va + (vb - va) * (t - ta) / (tb - ta)
    t_last, v_last = knots[-1]
    vinf = MACRO["vix_longrun"]
    return vinf + (v_last - vinf) * math.exp(-KAPPA * (t - t_last))

def _horizon_vol_on(knots, T, n=4000):
    h, acc = T / n, 0.0
    for i in range(n):
        acc += _seg_var(_fwd_vol_on(knots, i * h), _fwd_vol_on(knots, (i + 1) * h), h)
    return math.sqrt(acc / T)

def horizon_vol(T, n=4000):
    """Annualised implied vol for a 0->T horizon via forward-variance integration."""
    return _horizon_vol_on(VOL_KNOTS, T, n)

# THE FORECAST HORIZONS (owner, 2026-10-27: "macroeconomic drivers ..., market trend ...,
# regional rankings ... and volatility deep analysis of 3, 5 and 10yrs forecast"). 5 and
# 10 years in v70; 1, 3, 5 and 10 in v68-v69; 3, 6 and 12 months plus the 10-year anchor
# until v67. Each view covers the years since the one before it: the 3-year view years
# 1-3, the 5-year view years 4-5, the 10-year view years 6-10.
HZ_KEYS = ("3Y", "5Y", HZ_LABEL)
HORIZONS = [("3Y", 3.0), ("5Y", 5.0), (HZ_LABEL, HORIZON_Y)]
VOL_TS = []
_prev = (0.0, 0.0)
for lbl, T in HORIZONS:
    iv = horizon_vol(T)
    # THE FORWARD VOL OF THE YEARS THIS VIEW GOVERNS (2026-10-26): the 3-year point is
    # the average over years 0-3, so years 2-3 alone are what is left once year 1 is
    # taken out of the variance. Built from the PRINTED implied figures, so a reader
    # reproduces it from the table.
    _ivr = round(iv, 2)
    fwd = math.sqrt((T * _ivr ** 2 - _prev[0] * _prev[1] ** 2) / (T - _prev[0]))
    VOL_TS.append({
        "label": lbl, "years": T, "from_years": _prev[0],
        "implied": _ivr, "forward": round(fwd, 2),
        "realised": round(iv - MACRO["variance_risk_premium"], 2),
        # 1-sigma and 2-sigma S&P-equivalent move over the horizon
        "move_1sd": round(iv * math.sqrt(T), 2),
        "move_2sd": round(2 * iv * math.sqrt(T), 2),
    })
    _prev = (T, _ivr)
SP_VOL_LT = next(v["implied"] for v in VOL_TS if v["label"] == HZ_LABEL)

# What the stale strip costs, measured rather than asserted. Re-anchor the curve to
# the spot of the VIX3M observation date, integrate to 0.25y, and compare with the
# market's own 3-month index. Same t=0, same strip, so the residual is the strip's
# age and nothing else. It is NEGATIVE, which means this model's implied vol sits
# below the market's - so its forecast drawdowns are, if anything, a touch small.
# RE-ANCHORED IN TIME AS WELL AS LEVEL (2026-10-10): each future's maturity is
# shortened by the days from the strip's quote date to the VIX3M date, so the
# comparison prices the same calendar window the published index does. Until
# then only the spot was moved, and the VIX3M pair predated the strip.
_V3M_EL = (_dt.date.fromisoformat(MACRO["vix3m_date"])
           - _dt.date.fromisoformat(VIX_QUOTE_DATE)).days / 365.0
VIX3M_MODEL = _horizon_vol_on([(0.0, MACRO["vix3m_spot"])]
                              + [(t - _V3M_EL, v) for t, v in VOL_KNOTS[1:] if t - _V3M_EL > 0], 0.25)
VIX3M_RESID = round((VIX3M_MODEL / MACRO["vix3m"] - 1) * 100, 2)
# THE TWO TOLERANCES THE PAGE QUOTES, as data (2026-10-20). Each was a literal in
# its check and typed again into the page's wording ("Past 20%"), so the check and
# the sentence describing it could drift apart - the defect the drawdown anchors
# had until 17 Oct. The page now reads both from vol_channel.
VIX3M_BOUND_PCT = 10.0       # |VIX3M_RESID| beyond this rejects the strip
STRIP_OVERTAKEN_PCT = 20.0   # a latest close this far from the strip's spot flags it
# The superseded 2 Oct board on the same test, same VIX3M date and spot.
_PREV_EL = (_dt.date.fromisoformat(MACRO["vix3m_date"])
            - _dt.date.fromisoformat(MACRO["vix_futs_prev_date"])).days / 365.0
_PREV_KN = [(vix_maturity(y, m, MACRO["vix_futs_prev_date"]) - _PREV_EL, lvl)
            for _, y, m, lvl in MACRO["vix_futs_prev_levels"]]
VIX3M_PREV_RESID = round((_horizon_vol_on([(0.0, MACRO["vix3m_spot"])]
                                          + [(t, v) for t, v in _PREV_KN if t > 0], 0.25)
                          / MACRO["vix3m"] - 1) * 100, 2)

# ----------------------------------------------------------------------------
# 3. REGIONAL MACRO-DRIVER SCORES
#    Scored on 1-5, 3 neutral (v120). Until v119 they were researched on 1-10 and
#    rescaled by 1->1, 5.5->3.0, 10->5; the fund tilt coefficient, 0.675 per 1-5
#    point, is the 0.30 per 1-10 point it replaced.
#    Each score is an evidence-weighted judgement over the seven drivers in
#    DRIVERS below, blended across horizons by HZ_W.
#
#    HORIZON BLEND WEIGHTS: each view's share of the ten-year holding (below). The
#    judgement weights they replaced (3M 10 / 6M 15 / 12M 25 / 10Y 50 from 2026-09-08,
#    and 15/25/30/30 before) are in monitoring/CHANGELOG.md.
# ----------------------------------------------------------------------------

# EACH VIEW'S WEIGHT IS THE SHARE OF THE TEN-YEAR HOLDING IT GOVERNS (since 2026-10-26):
# the 3-year view years 1-3 (30%), the 5-year view years 4-5 (20%), the 10-year view
# years 6-10 (50%). A ten-year CAGR is
# (to first order) the average of its annual returns, so a view that holds for k of the
# ten years moves it by k/10 of its annual effect. The weights are DERIVED from the
# horizons, not chosen, and a check holds them there. (5 and 10 years carried 50 / 50 in
# v70; 1, 3, 5 and 10 carried 10 / 20 / 20 / 50 in v68-v69; the 3M/6M/12M/10Y split of
# 10/15/25/50 was a judgement.)
_HZ_YEARS = dict(HORIZONS)
HZ_W = {h: round((_HZ_YEARS[h] - (_HZ_YEARS[HZ_KEYS[i - 1]] if i else 0.0)) / HORIZON_Y, 2)
        for i, h in enumerate(HZ_KEYS)}

# ----------------------------------------------------------------------------
# 3b. VOLATILITY RAMP - the optimiser's volatility channel
#     Until 2026-09-05 each fund's volatility tilt was a hand-set constant: the
#     term structure was computed and displayed, but never actually fed the
#     allocation. It does now. The ramp is how far the horizon-blended implied
#     vol sits ABOVE spot - i.e. how much repricing the option market is still
#     pointing at - using the same horizon weights as the regional blend.
# ----------------------------------------------------------------------------
# READ ON FORWARD VOL (2026-10-26). Each horizon's weight is the share of the ten years
# it governs, so it is paired with the vol of THOSE years - the curve's forward vol over
# them - not with the 0-to-T average, which would count year 1 again inside the 3-, 5-
# and 10-year points. Over the four segments the forwards' variance averages back to the
# 10-year implied variance exactly; the blend of vols sits a hair below it.
VOL_BLEND = sum(v["forward"] * HZ_W[v["label"]] for v in VOL_TS)
# MEASURED FROM THE LONG-RUN LEVEL, NOT FROM SPOT. Corrected 2026-09-25. Every
# fund's base return is a long-run (LTCMA) return, and a long-run return already
# assumes average volatility - the 19.5 long-run VIX this model's own curve
# converges to. Measuring the ramp from TODAY's low spot credited the covered-call
# sleeve (+0.96pp) and charged Global Technology (-0.56pp) for volatility rising to
# a level both bases already assume: the rise was counted in the base and again in
# the tilt. The ramp is the deviation of the horizon-blended curve from the long-run level.
# From v107 it tilts no forecast (the volatility tilt retired with the Volatility tab); it is
# published as context in the volatility driver's note.
# ROUNDED TO THE PUBLISHED 2dp before any tilt is taken from it (2026-10-21): the
# unrounded -0.454 gave Global Technology +0.06 where the printed -0.45 x -0.122
# gives +0.05, so the page's own figures did not reproduce its tilt.
VOL_RAMP  = round(VOL_BLEND - MACRO["vix_longrun"], 2)
VOL_RAMP_REF = "long-run"

# VOL_SENS RETIRED v107 (owner, 2026-11-16: "Remove volatility tab"): the fund forecasts read
# macro sentiment, market trend and market valuation only. The curve still sets each fund's
# volatility (SP_VOL_LT, the drawdown model) and the VIX still guards a budget raise.



def cagr2(w, nets):
    """THE PRINTED CAGR (v88): the exact decimal sum of weight x net, rounded half-up -
    the reader's route and the project's convention (rnd). Weights sit on the 5% grid and
    every net is published at 2dp, so the exact sum lands on x.xx5 often: A's 10-year CAGR
    is exactly 7.305. Built-in round() on the float sum printed it 7.30 (half-even on a
    binary value just below 7.305), and which way such a tie fell depended on the order of
    the additions and the Python version. Here it is exact, so it falls the same way always."""
    s_ = sum(Decimal(repr(round(wi, 10))) * (n if isinstance(n, Decimal) else Decimal(repr(n)))
             for wi, n in zip(w, nets) if wi)
    return float(Decimal(s_).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def rnd(x, ndigits=2):
    """Round-half-up (ties away from zero) to ndigits, unlike Python's built-in
    round() which rounds half-to-even. The driver-tilt scale factors (2.5,
    1.333...) can land a product exactly on a .5-at-the-next-digit boundary
    (e.g. 0.25*2.5=0.625, -0.05*2.5=-0.125), where banker's rounding silently
    diverges from the round-half-up convention every other verifier in this
    project assumes. Used for every tilt calculation so engine.py and the
    independent checklist/audit verifiers agree at the boundary."""
    q = Decimal(1).scaleb(-ndigits)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def wavg2(pairs):
    """A weighted average of 2dp scores, exact, half-up to 2dp. From v119 the macro drivers are
    scored on 1-5 natively (owner, 2026-11-21: "Macroeconomics drivers update it 1-5 guauge. No more
    1-10."), so the headline gauge, its horizon path and each driver's ten-year blend are built here
    from the 1-5 scores themselves, not rescaled from a 1-10 composite."""
    s_ = sum(Decimal(repr(w)) * Decimal(repr(v)) for w, v in pairs)
    return float(s_.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


NEUTRAL_5 = 3.0                 # the 1-5 neutral: the macro drivers, the regions, the trend and valuation

# Each equity market's volatility relative to the S&P, used twice: by the fund
# volatilities below (where each sleeve then applies its own structure factor) and
# by the trend channel, which measures the MARKET. All three are assumptions, and
# CLAIMS.md records them as estimates.
NDX_SP_BETA = 1.22     # Nasdaq-100
ASIA_SP_BETA = 1.05    # Asia Pacific ex-Japan / Asia ex-Japan
TECH_SP_BETA = 1.30    # concentrated global technology
# Added 2026-10-22 with the 22-fund universe, ASSUMPTIONS like the three above:
HC_SP_BETA = 0.85      # global health care (S&P Global 1200 Health Care)
ACWI_SP_BETA = 1.00    # global equity (MSCI ACWI), a little below the S&P's long-run vol

# ----------------------------------------------------------------------------
# 3c. MARKET TREND - 1-year momentum, 3- and 5-year reversal, the trend channel
#     Added 2026-10-07 at the portfolio owner's instruction: the optimised
#     portfolios are to be built on market trend analysis as well as macro
#     sentiment, volatility and the regional rankings, at 3, 6 and 12 months
#     with the 10-year horizon.
#
#     WHAT IS MEASURED. Each equity sleeve's MARKET - the index its target fund
#     is run against, or the closest liquid proxy for it - over the three
#     trailing windows ending at the last completed month-end. Not the feeder's
#     own NAV: the question is which way the market is moving, and a manager's
#     stock selection is not a market trend.
#
#     HOW IT IS SCORED. A raw return means nothing until it is set against what
#     this model already expects of that market and how much the market moves.
#     Each window's return becomes a z-score against the sleeve's own long-run
#     drift and volatility:
#         z_h = (ln(1 + R_h) - h * ln(1 + mu)) / (sigma * sqrt(h))
#     so a +28% half-year counts for less in a 24%-vol market than in a 20%-vol
#     one, and a market that simply did what its long-run return says scores
#     neutral. It is mapped onto the same 1-5 scale as every other score here:
#     3 + z, clipped to [1, 5], so two standard deviations either way hits the
#     bound.
#
#     THE THREE HORIZONS (2026-10-27; 5/10 years in v70, 1/3/5/10 in v68-v69, 3, 6
#     and 12 months before). The evidence says a trend means different things at
#     different distances, and each view is scored by the years it covers:
#       MOMENTUM, YEAR 1. Time-series momentum - a market's own trailing 12 months
#            predicting its next 12 - is one of the best-documented effects in
#            finance, and it fades within about a year (Moskowitz, Ooi and Pedersen,
#            2012). Signal: z of the trailing four quarters.
#       REVERSAL, YEARS 2-5. The same study finds it partly reverses in years two to
#            five, and long-horizon losers outrun winners over the next three to five
#            years (De Bondt and Thaler, 1985). Signal: the mean z of the trailing 3-
#            and 5-year annualised returns, at half momentum's weight because reversal
#            is the weaker and less consistent effect.
#       NOTHING AFTER YEAR 5: over that distance a trend carries no signal this
#            model can defend, so the 10-year view is neutral.
#     A view's score is 3 + (its years of momentum / its years) x z(1y) - (its years
#     of reversal / its years) x 0.5 x z(3y, 5y): the 3-year view (years 1-3) is a
#     third momentum and two-thirds reversal, the 5-year view (years 4-5) all
#     reversal, the 10-year view (years 6-10) neither. The shares are DERIVED from the
#     horizons. The blend uses the same HZ_W weights as the regional rankings.
#
#     HOW MUCH IT IS WORTH. TREND_TILT_PER_PT is an ASSUMPTION, recorded as one.
#     The highest blend the scheme can produce is 4.0 (both trend views at the 5.0
#     bound, the anchor at 3.0). That is taken as worth about +3pp of return across
#     the ten-year mandate - 0.30pp a year - so 0.30 per point.
#     Under half the regional coefficient on purpose: momentum lasts a year and
#     reversal is uncertain, priced here into a ten-year forecast.
#     The "trend_off" what-if re-runs the optimiser without it, so its effect on
#     the allocation is published rather than asserted.
#
#     WHAT IT OVERLAPS. The regional rankings include a Valuation driver, and a
#     rally makes a market dearer: that lowers the regional score while it raises
#     this one. The two are allowed to pull against each other - that is the
#     value-against-momentum tension, not a double count.
#
#     The peso sleeve has no trend tilt. Its "trend" is the rate path, which the
#     rates channel already carries.
# ----------------------------------------------------------------------------
# QUARTERLY, NOT MONTHLY (2026-11-03). The window is built from the calendar quarters
# below (TREND_Q), so it ends on the last completed QUARTER-end before AS_OF. Until v88
# the comment and its check said "month-end", which only held while AS_OF sat in the
# month after a quarter-end: the first roll into November failed it, with nothing about
# the window wrong. It rolls to 31 Dec once Q4's returns are published, in January.
TREND_END = "2026-09-30"          # the last completed quarter-end before AS_OF
TREND_TILT_PER_PT = 0.30
TREND_ANCHOR = NEUTRAL_5          # the 10Y trend score: neutral, by the evidence above
TREND_Q = ("2025Q4", "2026Q1", "2026Q2", "2026Q3")      # oldest first
TREND_H = (("1Y", 4, 1.00),)     # momentum signal: label, quarters, years
TREND_LONG = (("3Y", 3.0), ("5Y", 5.0))   # reversal signals: label, years (annualised inputs)
TREND_REVERSAL = 0.5             # reversal's weight per unit of z, against momentum's 1.0
TREND_MOM_YEARS = (0.0, 1.0)     # the years momentum governs
TREND_REV_YEARS = (1.0, 5.0)     # the years reversal governs; nothing after
def _overlap(a, b, lo, hi):
    return max(0.0, min(b, hi) - max(a, lo))
# For each horizon, the share of the years it covers that momentum and reversal govern:
# DERIVED from the horizons (3Y: 1/3 and 2/3; 5Y: 0 and 1; 10Y: 0 and 0).
TREND_W = {}
_a = 0.0
for _h, _T in HORIZONS:
    TREND_W[_h] = {"mom": round(_overlap(_a, _T, *TREND_MOM_YEARS) / (_T - _a), 4),
                   "rev": round(_overlap(_a, _T, *TREND_REV_YEARS) / (_T - _a), 4)}
    _a = _T
TREND_VIEWS = tuple(h for h in HZ_KEYS if TREND_W[h]["mom"] or TREND_W[h]["rev"])
# The month-end the trailing 3- and 5-year returns are sought to. Each sleeve's own
# figures carry their own dates (trail_date): until 2026-10-26 the page said all five
# ran to this date, when health care's run to 31 Aug and the ACWI table shows none.
TREND_LONG_END = "2026-09-30"
TREND_INPUTS = {
    "ATRQIAP": {
        "market": "Nasdaq-100", "proxy": "Invesco QQQ, total return",
        "mu": MACRO["ltcma_us_eq"] + MACRO["ndx_growth_premium"], "beta": NDX_SP_BETA,
        # Monthly total returns, compounded to quarters. They reproduce the index
        # provider's own quarters to within a basis point (the factsheet is a
        # PRICE index, QQQ a total return net of its fee), and the 2025 months
        # compound to the 20.77% calendar-year return published beside them.
        "monthly": {"2025Q4": [4.78, -1.56, -0.67], "2026Q1": [1.23, -2.34, -4.84],
                    "2026Q2": [15.69, 10.57, -0.15], "2026Q3": [-6.57, 4.18, 3.32]},
        "cross_check": {"2026Q2": 27.74, "2026Q3": 0.58},
        "source": "PortfoliosLab, QQQ monthly total returns; Nasdaq-100 factsheet "
                  "(30 Sep 2026) for the Q2 and Q3 cross-check",
        # Annualised NAV total returns to 30 Sep 2026, the one source dated to the month-
        # end; PortfoliosLab (26.61%, 14.54%) and FinanceCharts (26.35%, 15.87%), undated,
        # sit 1.4-1.8pp lower on 3 years.
        "trail_ann": {"3Y": 28.0, "5Y": 16.3},
        "trail_source": "AAII ETF Evaluator, QQQ at NAV to 30 Sep 2026",
        "trail_date": {"3Y": "2026-09-30", "5Y": "2026-09-30"},
    },
    "ATRASEQ": {
        "market": "MSCI AC Asia ex Japan",
        "proxy": "the index in USD; the target fund's Asia Pacific ex-Japan benchmark also "
                 "holds Australia, which no monthly series reachable here isolates",
        "mu": MACRO["ltcma_em_eq"] + MACRO["asia_rerating"], "beta": ASIA_SP_BETA,
        # Quarters where a quarterly review states one; Q3 from its months, which
        # Schroders' Q3 review describes as "a slight decline" - what they compound
        # to. The September month is from a single source; its sensitivity is
        # measured below (TREND_ALT) rather than assumed small.
        "quarterly": {"2025Q4": 4.3, "2026Q1": -1.13, "2026Q2": 27.7},
        "monthly": {"2026Q3": [-3.18, 3.3, -0.25]},
        "cross_check": {},
        "source": "Schroders quarterly markets reviews (Q4 2025 +4.3%, Q2 2026 +27.7%) "
                  "and monthly reviews (Aug 2026 +3.3%); Shikhara CIO's Desk (Q1 2026 "
                  "-1.13%, Jul 2026 -3.18%); MSCI index factsheet (Sep 2026 -0.25%)",
        # The index ETF's (AAXJ) standardised returns to 30 Sep 2026; iShares' own table,
        # dated 19 Oct, reads 24.8% and 8.65%. An ETF's return is net of its fee, so the
        # index itself ran a little higher.
        "trail_ann": {"3Y": 24.8, "5Y": 8.6},
        "trail_source": "ETF Research Center, AAXJ standardised performance to 30 Sep 2026; "
                        "iShares AAXJ performance table (19 Oct 2026)",
        "trail_date": {"3Y": "2026-09-30", "5Y": "2026-09-30"},
    },
    "ATRGTEC": {
        "market": "Global technology, S&P Global 1200 IT",
        "proxy": "iShares Global Tech ETF (IXN), total return",
        "mu": MACRO["ltcma_us_eq"] + MACRO["tech_growth_premium"] - MACRO["tech_derating"],
        "beta": TECH_SP_BETA,
        # The target fund's benchmark is MSCI ACWI IT; IXN tracks the S&P Global
        # 1200 IT, the closest proxy with a published monthly series. The Jan-Aug
        # 2026 months compound to the 28.22% year-to-date published with them.
        "monthly": {"2025Q4": [7.11, -5.47, 1.39], "2026Q1": [2.03, -0.35, -6.36],
                    "2026Q2": [20.29, 19.58, 0.60], "2026Q3": [-8.17, 1.35, 4.4]},
        "cross_check": {},
        "source": "PortfoliosLab, IXN monthly total returns (September 2026 from a "
                  "second performance tracker)",
        # THE ONE TRAILING INPUT SOURCES DISAGREE ON. Schwab's page dated 30 Sep reads
        # 37.6% and 22.0%, but its one-year 45.0% is 7.6pp above what the monthly series
        # above compounds to (37.43%), so it is not on this channel's basis; it is run as
        # the alternative (TREND_ALT). The figures used agree across three trackers.
        "trail_ann": {"3Y": 31.4, "5Y": 18.8},
        "trail_source": "Yahoo Finance trailing returns (3-year 31.38% to 6 Oct 2026, 5-year "
                        "18.79% to 1 Sep 2026); PortfoliosLab (31.25%, 18.78%) and MyPlanIQ (5-year "
                        "18.85% to 24 Aug) agree",
        "trail_date": {"3Y": "2026-10-06", "5Y": "2026-09-01"},
        # v110: the 5-year figure is 76 days old on 16 Nov; Yahoo's 9 Sep table (3-year 33.91%) shows
        # no 5-year figure, and no other dated one was found. Held and flagged, as health care's.
        "trail_stale": "the 5-year held past the 75-day limit: no newer figure in two sources",
    },
    # ---- added 2026-10-22 with the 22-fund universe ----
    "ATRGHCP": {
        "market": "Global health care, S&P Global 1200 Health Care",
        "proxy": "iShares Global Healthcare ETF (IXJ), total return; the target fund's "
                 "benchmark is MSCI ACWI Health Care, which no monthly series reachable here gives",
        "mu": MACRO["ltcma_global_eq"], "beta": HC_SP_BETA,
        # The Q4 2025 months compound to +10.6%: BlackRock has global health care up "more
        # than 10%" in the quarter, leading every sector. iShares' own NAV returns to 30 Sep
        # 2026 - September -1.96%, year-to-date 5.93%, one year 16.81% - against these
        # months' -2.03%, 5.79% and 16.98%: within 0.2pp, the gap between price and NAV.
        # (AAII's "20.7% year-to-date to 31 Aug" agrees with no other source and is not used.)
        "monthly": {"2025Q4": [2.85, 8.30, -0.73], "2026Q1": [1.41, 2.98, -8.03],
                    "2026Q2": [-0.65, 1.69, 5.03], "2026Q3": [1.91, 3.97, -2.03]},
        "cross_check": {},
        "source": "PortfoliosLab, IXJ monthly total returns; BlackRock (Q4 2025) and iShares' "
                  "NAV returns to 30 Sep 2026 as cross-checks",
        # A month earlier than the others: no source reached gives the 30 Sep figures.
        "trail_ann": {"3Y": 8.6, "5Y": 4.8},
        "trail_source": "AAII, IXJ annualised NAV returns to 31 Aug 2026; Yahoo Finance "
                        "(8.58%, 4.80% to 21 Sep) agrees",
        "trail_date": {"3Y": "2026-08-31", "5Y": "2026-08-31"},
        # v110: HELD PAST THE 75-DAY LIMIT, AND SAID SO. On 16 Nov the 31 Aug figures are 77 days old;
        # no 30 Sep or 31 Oct 3- and 5-year figures were found in two sources (PortfoliosLab's undated
        # 10.08% / 6.33% and ETFdb's undated 14.41% / 7.08% disagree with each other and with AAII). The
        # check passes only while this flag is set, the page prints the 31 Aug date beside them, and
        # they are under 105 days old; refresh from iShares' quarter-end table when two sources agree.
        "trail_stale": "held past the 75-day limit: no newer figures in two sources",
    },
    "M_GEO": {
        "market": "Global equity, MSCI ACWI",
        "proxy": "the index in USD; the target fund, Allianz Thematica, is a thematic "
                 "global equity fund run against MSCI ACWI",
        "mu": MACRO["ltcma_global_eq"], "beta": ACWI_SP_BETA,
        # The index's own quarters, all four (2026-10-22). Aristotle Capital: Q4 2025 +3.29%
        # (Maseco +3.4%), Q1 2026 -3.20%, Q2 +14.93% with 11.25% for the half - which
        # -3.20% and +14.93% compound to. Q3 +1.6% and 13.0% for the year to date (Maseco,
        # Goldstone): 11.25% and 1.6% compound to 13.03%. Until 2026-10-22 the 2026
        # quarters were the ETF's from ETFreplay (-2.21 / 14.17 / 1.14), one source whose
        # table also printed a Q4 2026 that cannot exist yet, and up to 1pp off the index.
        "quarterly": {"2025Q4": 3.29, "2026Q1": -3.20, "2026Q2": 14.93, "2026Q3": 1.6},
        "cross_check": {},
        "source": "Aristotle Capital quarterly commentaries (Q4 2025 - Q2 2026, MSCI ACWI); "
                  "Maseco and Goldstone Q3 2026 market reviews",
        # The index ETF (ACWI); the cached page does not show its as-of date, and Yahoo
        # Finance and Dividend.com agree within 0.5pp.
        "trail_ann": {"3Y": 21.75, "5Y": 11.62},
        "trail_source": "iShares MSCI ACWI ETF performance table; Yahoo Finance and "
                        "Dividend.com agree",
        "trail_date": {"3Y": None, "5Y": None},    # the cached table shows no as-of date
    },
}
# The inputs sources disagree on materially: AAXJ, the ETF on the same Asia index,
# published 25.73% for the quarter Schroders puts at 27.7%; and Schwab's 30 Sep page has
# Global Technology's 3- and 5-year returns at 37.6% and 22.0%. The trend is re-run on
# both alternatives at once and the allocation checked against it.
TREND_ALT = {"ATRASEQ": {"2026Q2": 25.73}, "ATRGTEC": {"3Y": 37.6, "5Y": 22.0}}

def _compound(xs):
    p = 1.0
    for x in xs:
        p *= 1 + x / 100
    return (p - 1) * 100

def trend_build(fid, override=None):
    """The published trend record for one sleeve, built on the reader's route:
    every figure from the PRINTED (rounded) figures before it."""
    t = TREND_INPUTS[fid]
    q = {}
    for k in TREND_Q:
        if k in t.get("monthly", {}):
            q[k] = round(_compound(t["monthly"][k]), 2)
        else:
            q[k] = t["quarterly"][k]
    trail = dict(t["trail_ann"])
    for k, v in (override or {}).items():
        if k in TREND_Q:
            q[k] = v
        else:
            assert k in trail, k
            trail[k] = v
    # REALISED, NOT IMPLIED (corrected 2026-10-10). A trailing return is a realised
    # outcome, so its z-score divides by realised volatility: the 10Y implied level
    # less the variance risk premium this model already publishes. Dividing by
    # implied vol, as the first version did, shrank every z by ~18% - the premium
    # options charge over delivered volatility, counted as if it were risk.
    mu = round(t["mu"], 2)
    sigma = round(t["beta"] * (SP_VOL_LT - MACRO["variance_risk_premium"]), 2)
    ret, z, score = {}, {}, {}
    for lbl, nq, yrs in TREND_H:
        ret[lbl] = round(_compound([q[k] for k in TREND_Q[-nq:]]), 2)
        z[lbl] = round((math.log(1 + ret[lbl] / 100) - yrs * math.log(1 + mu / 100))
                       / (sigma / 100 * math.sqrt(yrs)), 2)
    # The 3- and 5-year returns are ANNUALISED, so h * ln(1 + mu) on the cumulative
    # return becomes sqrt(h) * (ln(1 + R) - ln(1 + mu)) / sigma - the same z.
    for lbl, yrs in TREND_LONG:
        ret[lbl] = trail[lbl]
        z[lbl] = round(math.sqrt(yrs) * (math.log(1 + ret[lbl] / 100) - math.log(1 + mu / 100))
                       / (sigma / 100), 2)
    z_rev = round(sum(z[l] for l, _ in TREND_LONG) / len(TREND_LONG), 2)
    for h in HZ_KEYS:
        w = TREND_W[h]
        score[h] = (round(min(5.0, max(1.0, 3.0 + w["mom"] * z[TREND_H[0][0]]
                                       - w["rev"] * TREND_REVERSAL * z_rev)), 2)
                    if h in TREND_VIEWS else TREND_ANCHOR)
    blend = round(sum(score[h] * w for h, w in HZ_W.items()), 2)
    return {"market": t["market"], "proxy": t["proxy"], "source": t["source"],
            "mu": mu, "beta": t["beta"], "sigma": sigma,
            "quarters": q, "monthly": t.get("monthly", {}), "cross_check": t["cross_check"],
            "trail_source": t["trail_source"], "trail_date": t["trail_date"],
            "trail_stale": t.get("trail_stale"),
            "ret": ret, "z": z, "z_rev": z_rev, "score": score, "blend": blend,
            "tilt": rnd((blend - TREND_ANCHOR) * TREND_TILT_PER_PT)}

TREND = {fid: trend_build(fid) for fid in TREND_INPUTS}
TREND_ALT_BUILT = {fid: trend_build(fid, ov) for fid, ov in TREND_ALT.items()}

# THE 3-, 5- AND 10-YEAR SCORES (2026-10-27). The 3-year score is each region's outlook
# averaged over years 1-3, the 5-year score over years 4-5, each researched from the
# year-by-year evidence (the Fed's own rate path, inflation pricing and BSP's forecasts by
# year, the IMF's growth path, cyclically adjusted valuations and the Brent curve by
# contract year) weighed against the cycle now. The 10-year anchor is unchanged. Each
# region's note closes with the reasoning for its 3- and 5-year scores.
def _a_an(x):
    """The article a number takes when read aloud: an 8.07%, an 11%, an 18%; a 7.2%."""
    w = str(x).split(".")[0].lstrip("-")
    return "an" if w.startswith("8") or w in ("11", "18") else "a"

def _fed_26_27():
    """The Fed's end-2026 and end-2027 medians in one phrase, joined only while they agree."""
    a, b = MACRO["fed_dot_2026"], MACRO["fed_sep_2027"]
    return f"{a}% at the end of 2026 and 2027" if a == b else f"{a}% at the end of 2026 and {b}% at the end of 2027"

_u10 = dict(MACRO["ust_10y_history"])
# Where the latest Brent settle sits against its high, worded for either case (v85): the
# note said "below the $116.72 of the 23rd" on the day Brent closed above it.
def _brent_vs_high():
    if MACRO["brent"] >= MACRO["brent_high"]:
        return f"its highest close since {MACRO['brent_high_since']}"
    # Across a roll the high is the OLD contract's (v88: December's 30 Oct against
    # January's 2 Nov), and the sentence says so rather than reading as one contract's fall.
    if MACRO["brent_high_contract"] != MACRO["brent_contract"]:
        return (f"below the ${MACRO['brent_high']:.2f} the "
                f"{_dt.date.fromisoformat(MACRO['brent_high_contract'] + '-01'):%B} contract settled at on "
                f"{_dday('brent_high_date')}, the front month's highest close since {MACRO['brent_high_since']}")
    return (f"below the ${MACRO['brent_high']:.2f} of {_dday('brent_high_date')}, its highest close since "
            f"{MACRO['brent_high_since']}")
_brent_expiry = brent_last_trade(*map(int, MACRO["brent_contract"].split("-"))).isoformat() == MACRO["brent_date"]
_brent_month = f"{_dt.date.fromisoformat(MACRO['brent_contract'] + '-01'):%B}"
_wti_month = f"{_dt.date.fromisoformat(MACRO['wti_contract'] + '-01'):%B}"

# Brent's 2 Nov fall, quoted BY DATE in the geopolitics note and its summary (v89; above REGIONS from v93, which quotes it too): derived from
# the series and the roll record, so it cannot become the latest session's move as the series rolls.
_b2 = dict(MACRO["brent_history"])["2026-11-02"]
MACRO["brent_2nov_chg_pct"] = round((_b2 / MACRO["brent_roll_priors"]["2026-11-02"] - 1) * 100, 2)

# v137: a bill-rate move in words, its sign read from the reported change (the notes typed "rose" until a week fell).
def _bp_move(bp):
    return f"{'rose' if bp > 0 else 'fell' if bp < 0 else 'held'}" + (f" {abs(bp)}bp" if bp else "")

# v110: each latest session's sources and reason, by date (see the US note).
US_LATEST_REASON = {
    "2026-12-03": (" (Reuters, via Yahoo Finance; the AP; CEO Economy; CappNotes), the chipmakers and "
                   "cybersecurity names rallying as Nvidia's chief executive testified to the Senate, after an early fall, the Dow "
                   f"ending a {_nword(MACRO['dow_win_streak_3dec'])}-session winning streak; the S&P is {MACRO['spx_off_record_pct']}% "
                   f"under its record. ISM services rose to {MACRO['us_ism_svc_nov']} in November that day, against "
                   f"{MACRO['us_ism_svc_nov_consensus']} expected, new orders {MACRO['us_ism_svc_nov_orders']}, the highest since "
                   f"December 2021, but employment {MACRO['us_ism_svc_nov_employment']}, back in contraction (ISM's release; TD "
                   "Economics). After the close, on 4 Dec, November's payrolls fell by "
                   f"{abs(MACRO['us_payrolls_nov']):,} against {MACRO['us_payrolls_nov_consensus_range'][0]:,} to "
                   f"{MACRO['us_payrolls_nov_consensus_range'][1]:,} expected (the BLS; CNBC; Babypips)"),
}
ASIA_LATEST_REASON = {
    ("2026-12-04", "2026-12-04"): (
        "Seoul and Tokyo fell hard on 4 Dec after the Wall Street Journal reported OpenAI's November revenue running about "
        f"{MACRO['openai_rev_below_target_pct']}% under its own target: the KOSPI "
        f"{'rose' if MACRO['kospi_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['kospi_latest_chg_pct']):.2f}% to "
        f"{MACRO['kospi_latest']:,.2f}, ending six straight gains, after opening higher and touching "
        f"{MACRO['kospi_4dec_high']:,.2f}, a sell-side sidecar set off and Samsung Electronics and SK Hynix down more than "
        f"{MACRO['kr_chip_majors_4dec_drop_pct']}% (the Korea Times; the Korea Herald; Digital Today; MLQ), and the Nikkei "
        f"{'rose' if MACRO['nikkei_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['nikkei_latest_chg_pct']):.2f}% to "
        f"{MACRO['nikkei_latest']:,.2f}, its first close under {MACRO['nikkei_round_level_4dec']:,} in a week, SoftBank Group "
        f"down more than {MACRO['softbank_4dec_drop_pct']}% (Jiji; Nikkei Indexes; TradingKey). On 3 Dec they had risen "
        f"{MACRO['kospi_3dec_chg_pct']:.2f}% and {MACRO['nikkei_3dec_chg_pct']:.2f}%, the KOSPI to {MACRO['kospi_3dec']:,.2f}, "
        f"its first close above {MACRO['kospi_round_level_3dec']:,} since 4 Nov, and the Nikkei to {MACRO['nikkei_3dec']:,.2f} "
        "(Seoul Economic Daily; SBS; Longbridge); that day China's private services PMI rose to "
        f"{MACRO['china_svc_pmi_nov']} from {MACRO['china_svc_pmi_oct']} and Japan's eased to {MACRO['jp_svc_pmi_nov']} from "
        f"{MACRO['jp_svc_pmi_oct']}, a "
        "six-month low (Reuters, via WHTC and Investing.com; PIQ Markets). Korea's November exports had doubled to a record "
        f"${MACRO['kr_exports_nov_bn']}bn on chips (CNBC; Seoul Economic Daily), China's official factory PMI was "
        f"{MACRO['china_pmi_nov']} in November, still under 50 (PIQ Markets; QNC News), and on 26 Nov the Bank of Korea raised "
        f"its rate to {MACRO['bok_rate']:.2f}% from {MACRO['bok_rate_prev']:.2f}% (Korea JoongAng Daily; Reuters)."),
}
PH_PESO_REASON = {
    "2026-12-04": (", ending five straight falls, after trading between "
                   f"{MACRO['usdphp_4dec_range'][0]:.2f} and {MACRO['usdphp_4dec_range'][1]:.2f}, on softer oil and November's "
                   "slower inflation (Malaya Business Insight, on BAP data; GMA; the Manila Times)"),
}
PSEI_REASON = {
    "2026-12-04": (f", at the session low after {MACRO['psei_4dec_high']:,.2f} in the morning, all six sectors lower, on growth "
                   "worries as Seoul and Tokyo fell (the Manila Standard; GMA; Business Upturn); on 3 Dec it had risen "
                   f"{MACRO['psei_3dec_chg_pct']:.2f}% to {MACRO['psei_3dec']:,.2f} on bargain hunting (GMA; Business Upturn), and on 20 Nov "
                   f"{abs(MACRO['psei_20nov_chg_pct']):.2f}% to {MACRO['psei_20nov']:,.2f}, its lowest close since "
                   f"{MACRO['psei_low_since']} (the Inquirer; GMA; the Tribune)"),
}
REGIONS = {
    "US": {
        "3Y": 3.0, "5Y": 3.33, HZ_LABEL: 3.44,
        "why": (f"Held. On {_dday('equity_date')} the Nasdaq "
                f"{'rose' if MACRO['nasdaq_chg_pct'] > 0 else 'fell'} {abs(MACRO['nasdaq_chg_pct']):.2f}% to "
                f"{MACRO['nasdaq_close']:.2f}, the S&P "
                f"{'rose' if MACRO['spx_chg_pct'] > 0 else 'fell'} {abs(MACRO['spx_chg_pct']):.2f}% to {MACRO['spx_close']:.2f} "
                f"and the Dow {'rose' if MACRO['dow_chg_pct'] > 0 else 'fell'} {abs(MACRO['dow_chg_pct']):.2f}% to "
                f"{MACRO['dow_close']:.2f}"
                # v110: the latest session's sources and reason, KEYED BY ITS DATE - a roll that does not write
                # the new session's own stops the build here, instead of printing the last session's reason.
                + US_LATEST_REASON[MACRO["equity_date"]]
                # v144: concise - the sessions from 30 Oct to 13 Nov and September's prints went to the changelog.
                + ". The economy is mixed: GDP grew at a "
                f"{MACRO['us_gdp_q3_second']}% annual rate in the third quarter on the second estimate, against "
                f"{MACRO['us_gdp_q3_second_consensus']}% expected (Benzinga; Reuters), and initial claims fell to "
                f"{MACRO['us_claims_nov28'] // 1000}k in the week to 28 Nov, the fewest since {MACRO['us_claims_low_since_year']} "
                "(the Labor Department; FXStreet), but hiring stalled: September and October were revised down "
                f"{abs(MACRO['us_payrolls_rev_2m']):,} between them, to {MACRO['us_payrolls_sep_rev']:,} and "
                f"{MACRO['us_payrolls_oct_rev']:,}, and unemployment eased to {MACRO['us_unemployment']}% from "
                f"{MACRO['us_unemployment_oct']}% only as the labour force shrank (the BLS; Morningstar). "
                f"Inflation is: October's core PCE rose {MACRO['us_core_pce_oct']}% on the year, and its consumer prices "
                f"{MACRO['us_cpi_oct_mom']}%, core {MACRO['us_core_cpi_oct_mom']}%, each a tenth above forecast; "
                f"{_nword(MACRO['fed_oct_votes_hike'])} Fed voters wanted a hike on {_dday('fed_oct_decision_date')}, FedWatch has one by "
                f"December at {MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}, and the 10-year closed at "
                f"{MACRO['ust_10y']:.2f}% on {_dday('ust_10y_date')}. The consumer reads are split: the Conference Board's index "
                f"rose to {MACRO['us_conf_board_nov']} in November while Michigan's ended it at {MACRO['us_umich_nov']} (the "
                f"Conference Board; the university). The index was on {MACRO['spx_fwd_pe']}x forward earnings on "
                f"{_dday('spx_fwd_pe_date')}, below its five- and ten-year averages. The anchor holds at 3.44 on two structural "
                "points: the US is a net energy EXPORTER, a relative tailwind with "
                f"Brent +{MACRO['brent_yoy_1dp']:.1f}% {MACRO['brent_yoy_on']}, and NDX at {MACRO['ndx_fwd_pe']}x forward on its "
                f"last verified reading sat below its 10y and 5y averages; J.P. Morgan's {MACRO['ltcma_edition']} lift to US large "
                f"caps ({MACRO['ltcma_us_eq']}% from {MACRO['ltcma_us_eq_prev']}%) is already in every US fund's base return. "
                "THREE YEARS: 3.0, 0.44 below the 3.44 anchor. The Fed's own path keeps "
                f"policy above its {MACRO['fed_sep_longrun']}% long-run rate through all three - "
                f"{_fed_26_27()}, {MACRO['fed_sep_2028']}% at end-2028 - "
                f"and the cyclically adjusted P/E is {MACRO['cape']}, against a {MACRO['cape_high']} record "
                f"and a {MACRO['cape_median']} long-run median: a valuation that has historically cost "
                "the next years' returns. FIVE YEARS (years 4-5): "
                f"3.33, as policy reaches neutral ({MACRO['fed_sep_2029']}% at end-2029) and the "
                "AI spending has either paid or been digested."),
    },
    "EUROPE": {
        "3Y": 2.22, "5Y": 2.56, HZ_LABEL: 2.56,
        "why": f"Held. The ECB held its deposit rate at {MACRO['ecb_depo']:.2f}% on {_dday('ecb_oct_decision_date')}, after the 10 Sep hike, and made no commitment on December; inflation was {MACRO['ea_hicp_nov_flash']}% in November's flash, from {MACRO['ea_hicp_oct']}% in October and {MACRO['ea_hicp_sep_final']}% in September, energy {MACRO['ea_energy_nov_flash']}% and core {MACRO['ea_core_nov_flash']}% from {MACRO['ea_core_oct']}% (Eurostat; FourWeekMBA); Lagarde said she will step down early, in February. The October composite PMI was confirmed at {MACRO['ea_pmi_comp_oct']}, under its {MACRO['ea_pmi_comp_oct_flash']} flash and a four-month low, France the weakest, and services at {MACRO['ea_pmi_svc_oct']}, under a {MACRO['ea_pmi_svc_oct_flash']} flash; November's final composite, out on 3 Dec, was {MACRO['ea_pmi_comp_nov']}, above its {MACRO['ea_pmi_comp_nov_flash']} flash, and services {MACRO['ea_pmi_svc_nov']} against a {MACRO['ea_pmi_svc_nov_flash']} flash, Germany strong and France contracting, though new business was about flat and services firms cut staff at the fastest pace in nearly six years (Reuters, via KFGO; PIQ Markets; MLQ), and manufacturing was confirmed on 1 Dec at {MACRO['ea_pmi_mfg_nov']}, a 54-month high (investingLive; FX.co; IndexBox); September's retail volumes fell {abs(MACRO['ea_retail_sep_mom'])}% on the month against a {abs(MACRO['ea_retail_sep_consensus'])}% fall expected, led down by Germany (Eurostat; Quartz). The 10-year OAT-Bund spread eased to {MACRO['fr_oat_spread_14oct']}bp on 14 Oct from about {MACRO['fr_oat_spread_bp']}bp as the Assembly took up a budget meant to cut the deficit to {MACRO['fr_deficit_target']}% of GDP from {MACRO['fr_deficit_2026']}%. Europe is the largest net energy importer here, facing Brent +" f"{MACRO['brent_yoy_1dp']:.1f}% {MACRO['brent_yoy_on']} against IMF growth of {MACRO['imf_ea_2026']}% this year; the offset is real - at {MACRO['sxxp_fwd_pe']:.1f}x forward it is the cheapest large market after Asia. "
                 "THREE YEARS: 2.22. The largest energy importer pays the most while oil stays "
                 f"high - December 2027 Brent was quoted at ${MACRO['brent_dec2027_hi']} on 22 Oct (another "
                 f"table has ${MACRO['brent_dec2027_lo']}) - "
                 f"and growth starts at {MACRO['imf_ea_2026']}% under an ECB that hiked into it (the IMF's October "
                 f"upgrade, too small to offset oil's new high); a {MACRO['sxxp_fwd_pe']:.1f}x market is the offset. FIVE YEARS (years 4-5): 2.56, at the anchor, as the shock fades - on 15 Oct "
                 f"the Brent curve settled near ${MACRO['brent_dec2029']} for December 2029 and "
                 f"${MACRO['brent_dec2030']} for December 2030.",
    },
    "ASIA": {
        # TEN-YEAR ANCHOR 7.5 -> 7.0 (2026-10-21): half its case was the base return.
        # It cited J.P. Morgan's EM equity assumption, which IS the Asia fund's base,
        # so the same number was counted in the base and again in the tilt.
        "3Y": 3.44, "5Y": 3.67, HZ_LABEL: 3.67,
        "why": ("Held; the ten-year anchor at 3.67 since 21 Oct. "
                # v110: the latest session's moves, sources and reasons, keyed by its date (see US_LATEST_REASON)
                + ASIA_LATEST_REASON[(MACRO["kospi_latest_date"], MACRO["nikkei_latest_date"])]
                # v144: concise - the October and early-November sessions, APEC and China's October data went to the
                # changelog; the note keeps the latest sessions and the case for the score.
                + f" The KOSPI is {MACRO['kospi_off_2oct_pct']}% below its {MACRO['kospi_2oct']:.2f} close of 2 Oct, after the "
                "October and November sell-off in the AI and chip names. China grew "
                f"{MACRO['china_gdp_q3']}% in the third quarter against {MACRO['china_gdp_q3_consensus']}% expected, on exports, "
                f"and the BoJ, at {MACRO['boj_rate']:.2f}%, has flagged December for a hike (the Japan Times; Reuters, via "
                f"Investing.com). The earnings did not break: TSMC's third-quarter profit rose {MACRO['tsmc_q3_ni_yoy']}% to a "
                f"record, and Samsung's quarter was a record {MACRO['samsung_q3_op_tn']}tn won. Oil is the importers' problem, "
                f"Brent at ${MACRO['brent']:.2f} on {_dday('brent_date')}. The anchor was cut because half its case was the "
                "base return, counted twice: J.P. Morgan's EM equity assumption is the Asia fund's base, and the "
                f"{MACRO['ltcma_edition']} edition cuts it to {MACRO['ltcma_em_eq']}% from {MACRO['ltcma_em_eq_prev']}%, below US "
                f"large caps. What remains is valuation: {MACRO['asia_fwd_pe']}x forward before the fall against consensus EPS "
                f"growth of ~{MACRO['asia_eps_2026']}% and ~{MACRO['asia_eps_2027']}%, a two-decade-wide discount. Held: a "
                "report on one AI customer's revenue asks whether the spending goes on, the three-year question, not this "
                "year's earnings, which the suppliers keep beating; the discount it widens is the case for the five-year "
                "reading. THREE YEARS: 3.44, 0.22 below the 3.67 anchor - the autumn selling and an importer's oil "
                "bill weigh on the first years. FIVE YEARS (years 4-5): 3.67, at the anchor, as earnings that grew into a "
                "discounted multiple re-rate it."),
    },
    "PHILIPPINES": {
        "3Y": 2.89, "5Y": 3.11, HZ_LABEL: 3.0,
        # v144: concise - the peso's day-by-day run from 3 Nov to 27 Nov, the PSEi's from 3 to 13 Nov and the disputed 26 Oct
        # bill rate went to the changelog; the note keeps the latest closes, the macro case and the readings.
        "why": (f"Held. BSP raised its policy rate {MACRO['bsp_hike_bp']}bp to {MACRO['bsp_rrp']:.2f}% on {_dday('bsp_decision_date')}, "
                f"twice the 25bp that {MACRO['bsp_poll_hike']} of {MACRO['bsp_poll_n']} analysts expected - its fourth straight hike "
                "and the first half-point since February 2023 - and the bill market repriced for "
                f"{MACRO['ph_tbill_weekly_rises']} straight weeks to 23 Nov. At the {_dday('ph_tbill_date')} auction 91-day bills "
                f"{_bp_move(MACRO['ph_tbill_chg_bp'][0])} to {MACRO['ph_tbill_91']}%, 182-day bills "
                f"{_bp_move(MACRO['ph_tbill_chg_bp'][1])} to {MACRO['ph_tbill_182']}% and 364-day bills "
                f"{_bp_move(MACRO['ph_tbill_chg_bp'][2])} to {MACRO['ph_tbill_364']}% (Context.ph; the Chronicle)"
                + (", ending the run" if min(MACRO['ph_tbill_chg_bp']) <= 0 else "") + ". The economy slowed under the hikes: "
                f"third-quarter GDP grew {MACRO['ph_gdp_q3']}% on the year, against the {MACRO['ph_gdp_q3_poll']}% BusinessWorld's "
                f"poll expected - the pandemic apart, the slowest since 2009 - and {MACRO['ph_gdp_9m']}% over nine months against a "
                f"government target of {MACRO['ph_gdp_target_lo']}-{MACRO['ph_gdp_target_hi']}% (PSA; BusinessWorld; Rappler), and on "
                f"2 Dec the World Bank cut its 2026 forecast to {MACRO['wb_ph_gdp_2026']}% from {MACRO['wb_ph_gdp_2026_oct']}% "
                "(BusinessWorld; Rappler). "
                "The peso closed at " + f"{MACRO['usdphp']:.3f}".rstrip("0")
                + f" on {_dday('usdphp_date')}, {abs(MACRO['usdphp_chg_ctvo']):g} centavo{'' if abs(MACRO['usdphp_chg_ctvo']) == 1 else 's'} "
                f"{'stronger' if MACRO['usdphp_chg_ctvo'] < 0 else 'weaker'}"
                + PH_PESO_REASON[MACRO["usdphp_date"]]
                + ", after " + f"{MACRO['usdphp_prev']:.3f}".rstrip("0") + f" on {_dday('usdphp_prev_date')}, its weakest "
                f"close since the record {MACRO['usdphp_record']:.2f} of {_dday('usdphp_record_date')} - "
                f"{_a_an(MACRO['usdphp_ytd_pct'])} {MACRO['usdphp_ytd_pct']}% loss of purchasing power against the dollar this year; BSP intervenes only to cushion excessive moves. The PSEi "
                f"{'rose' if MACRO['psei_chg_pct'] > 0 else 'fell'} {abs(MACRO['psei_chg_pct']):.2f}% to {MACRO['psei']:,.2f} on "
                f"{_dday('psei_date')}"
                + PSEI_REASON[MACRO["psei_date"]]
                # v145: November's print replaces October's here (October's 7.8% was the fastest since February 2023).
                + ". November "
                f"inflation slowed to {MACRO['ph_cpi_nov']}% from {MACRO['ph_cpi_oct']}%, inside BSP's {MACRO['bsp_nov_cpi_fcst_lo']}-"
                f"{MACRO['bsp_nov_cpi_fcst_hi']}% range and under the {MACRO['ph_cpi_nov_poll']}% a poll expected, core "
                f"{MACRO['ph_core_cpi_nov']}% and transport {MACRO['ph_cpi_nov_transport']}% from {MACRO['ph_cpi_oct_transport']}% "
                "(PSA; Philstar; the Tribune; the Manila Times): against it every tenor's real yield is below zero"
                + (" by more than a point" if max(MACRO['ph_tbill_91'], MACRO['ph_tbill_182'], MACRO['ph_tbill_364'])
                   - MACRO['ph_cpi_nov'] < -1 else "")
                + ". This sleeve's job - zero "
                "duration risk and high nominal carry - is unimpaired. Its purchasing "
                f"power is not. THREE YEARS: 2.89. BSP sees inflation at {MACRO['bsp_cpi_2026']}% this "
                f"year and {MACRO['bsp_cpi_2027']}% next, then {MACRO['bsp_cpi_2028']}% in 2028, inside its "
                "2-4% target, while the IMF has growth recovering to "
                f"{MACRO['imf_ph_2027']}% in 2027 from {MACRO['imf_ph_2026']}%, a 2026 figure the third quarter now puts "
                "out of reach: the real carry is about "
                "nil for two of the three years. Held on the GDP miss: this sleeve is paid the bill rate, still "
                "near its highs, and slower growth cuts neither it nor the fund's unit price. FIVE YEARS (years 4-5): 3.11, a little above "
                "neutral, as a policy rate set against 6% inflation meets inflation back near 3%."),
    },
}
# THE YEAR AHEAD, BY REGION (owner, 2026-11-16, v108: "Update portfolio B and D based on 1, 3, 5,
# 10yrs macroeconomics sentiments, regional rankings, market trends and market valuations"). Each
# region's reading for the next twelve months, researched from the year-ahead evidence, as the drivers'
# was in v103. The 3-year score above is the average of years 1-3 and stays what the blend reads, so
# YEARS 2-3 are IMPLIED: (3 x the 3-year score - year 1) / 2. Read as year 1, years 2-3, years 4-5 and
# years 6-10 at 10 / 20 / 20 / 50 - the years each covers - the blend is the one the 3/5/10 weights
# give, so no year counts twice and no forecast moves; the page shows the path. A check holds each
# path moving from year 1 toward the 5-year score, never past it.
REGION_Y1 = {
    "US": (2.78,
        f"The year ahead is the hiking end of the cycle: the futures price the Fed to about "
        f"{MACRO['fed_mkt_2027_lo']}-{MACRO['fed_mkt_2027_hi']}% by late 2027, above its own {MACRO['fed_sep_2027']}% "
        f"median (RateProbability; SOFR futures), with the 10-year at {MACRO['ust_10y']:.2f}%. Against it, analysts "
        f"expect S&P 500 earnings to grow about {MACRO['spx_eps_2027_lo']:.0f}-{MACRO['spx_eps_2027_hi']}% in 2027 "
        f"(LSEG I/B/E/S; FactSet), the S&P is on {MACRO['spx_fwd_pe']}x forward, below its {MACRO['spx_fwd_pe_5y']}x "
        f"and {MACRO['spx_fwd_pe_10y']}x averages, and the IMF has growth "
        + (f"holding at {MACRO['imf_us_2027']}% in 2026 and 2027" if MACRO['imf_us_2026'] == MACRO['imf_us_2027']
           else f"at {MACRO['imf_us_2026']}% this year and {MACRO['imf_us_2027']}% in 2027") + " (IMF; IANS)",
        "as policy eases"),
    "EUROPE": (2.0,
        f"The largest energy importer here meets the year with Brent still averaging ${MACRO['eia_brent_2027']:.2f} "
        f"in the EIA's 2027 forecast (EIA; Rigzone), the ECB at {MACRO['ecb_depo']:.2f}% with inflation at "
        f"{MACRO['ea_hicp_nov_flash']}% in November's flash, a composite PMI of {MACRO['ea_pmi_comp_nov']} in November and the IMF's euro area growing "
        f"{MACRO['imf_ea_2027']}% in 2027 after {MACRO['imf_ea_2026']}% (IMF; Yahoo Finance UK); "
        f"{MACRO['sxxp_fwd_pe']:.1f}x forward is the offset, and oil costs most in year 1",
        "as the oil curve falls"),
    "ASIA": (3.22,
        f"Asia ex-Japan earnings are forecast to grow about {MACRO['asia_eps_2027']}% in 2027 on "
        f"{MACRO['asia_fwd_pe']}x forward, but year 1 carries the importers' oil bill (Brent "
        f"${MACRO['eia_brent_2027']:.2f} on the EIA's 2027 average), a Bank of Japan with a December hike in view after "
        f"Japan's economy shrank at a {abs(MACRO['jp_gdp_q3_saar'])}% annual rate in the third quarter, China's October "
        "activity missing every forecast, and the selling since October",
        "as earnings re-rate the multiple"),
    "PHILIPPINES": (2.67,
        f"The cash sleeve earns the bill rate, {MACRO['ph_tbill_91']:.2f}-{MACRO['ph_tbill_364']:.2f}% at the "
        f"{_dday('ph_tbill_date')} auction, with BSP at {MACRO['bsp_rrp']:.2f}%; BSP sees inflation at "
        f"{MACRO['bsp_cpi_2027']}% in 2027, from {MACRO['ph_cpi_nov']}% in November, so the year's real carry is thin, "
        f"and the IMF's {MACRO['imf_ph_2027']}% growth moves neither the bill rate nor the unit price",
        f"as inflation nears {MACRO['bsp_cpi_2028']}% in 2028"),
}
REGION_Y23 = {k: round((3 * REGIONS[k]["3Y"] - REGION_Y1[k][0]) / 2, 3) for k in REGION_Y1}
def _gap_words(d):
    """How far year 1 sits from the 3-year score, on 1-5: '0.22 under', 'level with'."""
    a = abs(d)
    return "level with" if a < 1e-9 else f"{a:.2f} {'under' if d < 0 else 'over'}"
def _sc(x):
    """A 1-5 score as the notes print it: 3.0, 2.78, and an implied span to three places (3.555)."""
    t = f"{x:.3f}".rstrip("0")
    return t + "0" if t.endswith(".") else t
def _y1_text(k):
    sc, ev, why23 = REGION_Y1[k]; t3 = REGIONS[k]["3Y"]; y23 = REGION_Y23[k]
    return (f"{ev}: {_sc(sc)}, {_gap_words(sc - t3)} the three-year {_sc(t3)}; years 2-3 read {_sc(y23)}"
            + (", neutral," if abs(y23 - NEUTRAL_5) < 1e-9 else "") + f" {why23}.")
assert set(REGION_Y1) == set(REGIONS)
assert all(min(REGION_Y1[k][0], REGIONS[k]["5Y"]) <= REGION_Y23[k] <= max(REGION_Y1[k][0], REGIONS[k]["5Y"])
           for k in REGIONS), "a region's years 2-3 must lie between its year 1 and its years 4-5"

# v120 (owner, 2026-11-21: "Regional driver update them to 1-5 gauge"): the regions are scored on 1-5,
# 3 neutral, like the macro drivers from v119 - until v119 they were researched on 1-10 and rescaled,
# and the history comments above keep the scores of their day. The blend is the horizon-weighted
# average of the printed scores, the reader's route (since 2026-09-20, when blending on 1-10 and
# rescaling printed a US blend of 3.15 beside four scores a reader blended to 3.14).
for r in REGIONS.values():
    r["blend"] = round(sum(r[h] * w for h, w in HZ_W.items()), 2)
# v108: each region's year 1 and implied years 2-3, and the year-1 reasoning.
REGION_SPLIT_W = {"1Y": 0.1, "Y23": 0.2, "5Y": 0.2, HZ_LABEL: 0.5}
for _k, r in REGIONS.items():
    r["1Y"], r["y1_why"] = REGION_Y1[_k][0], _y1_text(_k)
    r["Y23"] = REGION_Y23[_k]
    # the reader's route on the four printed spans gives the published blend
    r["blend_split"] = round(sum(r[h] * w for h, w in REGION_SPLIT_W.items()), 2)
    assert r["blend_split"] == r["blend"], (_k, r["blend_split"], r["blend"])

# ----------------------------------------------------------------------------
# 4. BROAD MACRO GAUGE (1-5) - weighted composite of seven drivers
#    The drivers are scored on 1-5, 3 neutral (v119; researched on 1-10 and rescaled
#    until v118), and the headline gauge is their weighted average.
# ----------------------------------------------------------------------------

# Brent's weekly change, when there is a same-contract one to quote (v88).
_brent_wk_txt = ((f"{abs(MACRO['brent_wk_chg_pct'])}% {'higher' if MACRO['brent_wk_chg_pct'] > 0 else 'lower'} "
                  + (f"than the {_brent_month} contract's own settle a week earlier and " if MACRO["brent_wk_via_roll"]
                     else "on the week and "))
                 if MACRO["brent_wk_chg_pct"] is not None else "")

# The strip's distance from the market, for the volatility note (v98): the same test the payload's
# "overtaken" flag and its check use.
_STRIP_MOVE = (MACRO["vix_latest"] / MACRO["vix_spot"] - 1) * 100
_STRIP_OVER = abs(_STRIP_MOVE) > STRIP_OVERTAKEN_PCT
# The volatility score the last review carried and the one before the v94 cut, quoted by its note.

# THE SCORES THE LAST PUBLISHED REVIEW CARRIED (v95). Each review sets this to the previous
# review's scores before rescoring; the verb check reads it, and the audit compares it with the
# committed release. v95 opened with the growth note still saying "RAISED to 4.25" and the
# volatility note "CUT to 1.5" - v94's moves - in a review that held both.
# The last review's scores, on 1-5: v120's, unchanged since v117's two moves (v119 carried v117's 1-10
# scores across by the fixed map 1 -> 1, 5.5 -> 3, 10 -> 5 at 2dp, which is what the page published).
DRIVER_PREV = ("v144", {"Monetary policy & liquidity": 1.44, "Inflation trajectory": 1.44,
                       "Growth momentum": 2.44, "Corporate earnings": 3.67, "Valuation support": 4.33,
                       "Volatility & risk appetite": 1.44, "Geopolitics & energy": 1.11})
# (Defined above DRIVERS from v117, whose notes quote the score they move from.)

# v118: what the latest VIX close was, keyed by its session (see US_SUMMARY_BY_DATE), so the claim cannot
# outlive the close it describes; the "highest close" is also read from the series.
VIX_LATEST_REASON = {
    "2026-12-03": ("little changed before the 4 Dec payrolls, a third close running under its long run (AD HOC News; "
                   "StockMarketWatch's digest; JournalArta)"),
}
# v119 (owner, 2026-11-21: "Macroeconomics drivers update it 1-5 guauge. No more 1-10."): every score,
# path point and reading below is on 1-5, 3 neutral, and moves on that scale. The history comments
# above each driver keep the scores of their day: before v119 those are on the retired 1-10 scale
# (1 -> 1, 5.5 -> 3, 10 -> 5 on 1-5).
DRIVERS = [
    # v144 (owner, 2026-12-04: "make the pages and tabs concise"): the run of FedWatch reads since 6 Nov, the disputed
    # prints and the 10-year's closes from 2 to 24 Nov went to the changelog; the note keeps the case and the latest.
    ("Monetary policy & liquidity", 0.2, 1.44,
     f"HELD at 1.44. The Fed held at {MACRO['fed_funds_lower']:.2f}-{MACRO['fed_funds_upper']:.2f}% on {_dday('fed_oct_decision_date')}, "
     f"{MACRO['fed_oct_votes_hold']}-{MACRO['fed_oct_votes_hike']}, Governor Cook and Cleveland's Hammack for a hike, and the "
     "minutes, out on 18 Nov, have almost all members judging further hikes likely appropriate, a couple open to more than "
     "a quarter-point in December if inflation disappoints (CNBC; FXStreet). Inflation has not helped: October's core CPI "
     f"rose {MACRO['us_core_cpi_oct_mom']}% on the month against {MACRO['us_core_cpi_oct_mom_consensus']}% expected, the "
     f"{MACRO['fed_waller_core_trigger']}% Governor Waller set for considering a half-point (BLS; CNBC), and October's core "
     f"PCE rose {MACRO['us_core_pce_oct']}% on the year. FedWatch has a hike by the 9 Dec meeting at "
     f"{MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}, after November's payrolls fell by "
     f"{abs(MACRO['us_payrolls_nov']):,}, a half-point at {min(MACRO['fed_50bp_odds_dec_4dec'])}% to "
     f"{max(MACRO['fed_50bp_odds_dec_4dec']):.0f}% (Bloomingbit; Trading and Investment News; AOL), as on "
     f"{_dday('fed_hike_odds_dec_prev_date')}: one weak month did not move it. On official closes the 10-year was "
     f"{_u10['2026-11-30']:.2f}% on 30 Nov, {_u10['2026-12-01']:.2f}% on 1 Dec, back above 5% for the first time since 20 Nov "
     f"as October's job openings reached {MACRO['us_jolts_oct_m']}m, and {MACRO['ust_10y']:.2f}% on {_dday('ust_10y_date')} "
     "(the Fed's H.15, via FRED; StreetStats), with the 2-year at "
     f"{MACRO['ust_2y']:.2f}% ({_dday('ust_2y_date')}), from {MACRO['ust_2y_prev']:.2f}% a session earlier, and the 30-year "
     f"at {MACRO['ust_30y']:.2f}% ({_dday('ust_30y_date')}) (the Treasury's par table; Archyde; Startup Fortune); their "
     f"next rows are market closes only, and 3 Dec's 10-year is {min(MACRO['ust_10y_disputed_3dec']):.2f}% to "
     f"{max(MACRO['ust_10y_disputed_3dec']):.2f}% in three reads, not carried. "
     f"The 10-year's {_dday('ust_10y_peak_date')} intraday high of "
     f"{MACRO['ust_10y_peak']}%, above the {_dday('ust_10y_peak_prev_date')} peak of {MACRO['ust_10y_peak_prev']}%, was the "
     f"highest since {MACRO['ust_10y_peak_since']}. The ECB held at {MACRO['ecb_depo']:.2f}% on "
     f"{_dday('ecb_oct_decision_date')} and the BoJ on {_dday('boj_oct_decision_date')} at {MACRO['boj_rate']:.2f}%, "
     f"{MACRO['boj_oct_vote_hold']}-{MACRO['boj_oct_vote_hike']}, with a hike flagged for December. "
     f"Manila's short-term bill rates rose for {MACRO['ph_tbill_weekly_rises']} straight weeks to 23 Nov, through BSP's "
     f"{MACRO['bsp_hike_bp']}bp hike to {MACRO['bsp_rrp']:.2f}%: at "
     f"the {_dday('ph_tbill_date')} auction 91-day bills {_bp_move(MACRO['ph_tbill_chg_bp'][0])} to {MACRO['ph_tbill_91']}%, "
     f"182-day bills {_bp_move(MACRO['ph_tbill_chg_bp'][1])} to {MACRO['ph_tbill_182']}% and 364-day bills "
     f"{_bp_move(MACRO['ph_tbill_chg_bp'][2])} to {MACRO['ph_tbill_364']}% (Context.ph; the Chronicle)"
     + (", ending the run" if min(MACRO['ph_tbill_chg_bp']) <= 0 else "") + ". "
     f"Held: a December hike is the path the score assumed, priced at {MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}; a half-point is a minority "
     "price, not the expectation. It would be cut if the half-point became the base case."),
    ("Inflation trajectory", 0.15, 1.44,
     f"HELD at 1.44. October's CPI rose {MACRO['us_cpi_oct_mom']}% on the month against {MACRO['us_cpi_oct_mom_consensus']}% "
     f"expected, after September's {MACRO['us_cpi_sep_mom']}%, and core {MACRO['us_core_cpi_oct_mom']}% against "
     f"{MACRO['us_core_cpi_oct_mom_consensus']}%, shelter the largest part of the rise and gasoline up "
     f"{MACRO['us_cpi_oct_gasoline_mom']}% after September's {MACRO['us_cpi_sep_gasoline_mom']}%; the BLS printed no 12-month "
     "rate, having collected no October 2025 prices in last year's shutdown, so September's are the last annual "
     f"figures (BLS; CNBC). September PCE prices rose {MACRO['us_pce_mom_sep']}% on the month and {MACRO['us_pce_sep']}% on "
     f"the year, from {MACRO['us_pce_aug']}% in August; core rose {MACRO['us_core_pce_mom_sep']}% and "
     f"{MACRO['us_core_pce_sep']}%, from {MACRO['us_core_pce_aug']}%, in line with forecasts; October's, out on 25 Nov after "
     f"New York's 24 Nov close, rose {MACRO['us_pce_mom_oct']}% on the month and {MACRO['us_pce_oct']}% on the year, core "
     f"{MACRO['us_core_pce_mom_oct']}% and {MACRO['us_core_pce_oct']}%, the most since November 2023, as expected (Benzinga; "
     "Reuters). October's producer prices "
     f"rose {MACRO['us_ppi_oct_mom']}% on the month against {MACRO['us_ppi_oct_mom_consensus']}% expected and "
     f"{MACRO['us_ppi_oct_yoy']}% on the year, from {MACRO['us_ppi_sep_yoy']}% and the most since November 2022, core "
     f"{MACRO['us_ppi_core_oct_mom']}%, after September's {MACRO['us_ppi_sep_mom_rev']}% (revised from "
     f"{MACRO['us_ppi_sep_mom']}%), the largest since March 2022 (BLS; Babypips; Economy.com). September's CPI was "
     f"{MACRO['us_cpi_headline']}% (core {MACRO['us_cpi_core']}%). Brent settled at ${MACRO['brent']:.2f} on {_dday('brent_date')}, "
     f"{'up' if MACRO['brent_chg_pts'] > 0 else 'down'} ${abs(MACRO['brent_chg_pts']):.2f}"
     f"{' on the ' + _brent_month + ' contract' + chr(39) + 's last day' if _brent_expiry else ''}, {_brent_vs_high()}, "
     f"{_brent_wk_txt}{MACRO['brent_yoy_1dp']:.1f}% above the ${MACRO['brent_yr_ago']:.2f} of "
     + (f"{_dval(MACRO['brent_yr_ago_date'])} {MACRO['brent_yr_ago_date'][:4]}, {_nword(MACRO['brent_yr_ago_gap_d'])} days short of a year "
        "(no nearer settle was found in two sources)" if MACRO["brent_yr_ago_stale"] else "a year earlier")
     + f"; {_wti_month} WTI settled at "
     f"${MACRO['wti_settle']:.2f} on {_dday('wti_date')}. The euro area's November flash is {MACRO['ea_hicp_nov_flash']}%, from "
     f"{MACRO['ea_hicp_oct']}% in October and under the {MACRO['ea_hicp_nov_consensus']}% expected, energy "
     f"{MACRO['ea_energy_nov_flash']}% from {MACRO['ea_energy_oct']}% and core {MACRO['ea_core_nov_flash']}% (Eurostat; "
     f"FourWeekMBA; MLQ), and Philippine inflation slowed to {MACRO['ph_cpi_nov']}% in November from "
     f"{MACRO['ph_cpi_oct']}%, inside BSP's {MACRO['bsp_nov_cpi_fcst_lo']}-{MACRO['bsp_nov_cpi_fcst_hi']}% range, core "
     f"{MACRO['ph_core_cpi_nov']}% and transport {MACRO['ph_cpi_nov_transport']}% from {MACRO['ph_cpi_oct_transport']}% (PSA; "
     f"Philstar; the Tribune); ISM's services prices index fell to {MACRO['us_ism_svc_nov_prices']} in November, its first "
     "reading under 70 in five months (ISM's release; TD Economics). China's factory-gate "
     f"prices rose {MACRO['china_ppi_oct']}% on the year in October from {MACRO['china_ppi_sep']}%, against "
     f"{MACRO['china_ppi_oct_consensus']}% expected and the fastest since June 2022, on energy and AI-related electronics, "
     f"while its consumer prices slowed to {MACRO['china_cpi_oct']}% from {MACRO['china_cpi_sep']}%, against "
     f"{MACRO['china_cpi_oct_consensus']}% expected (Xinhua; SCMP). Japan's corporate goods prices rose "
     f"{MACRO['jp_cgpi_oct']}% on the year in October from {MACRO['jp_cgpi_sep']}%, against {MACRO['jp_cgpi_oct_consensus']}% "
     "expected (the BoJ; Reuters, via Yahoo Finance). Held: oil's fall has begun to reach the price indexes abroad - "
     "Manila's transport and the euro area's energy - but not the US core the Fed is hiking on; October's, a tenth above "
     "forecast and led by shelter, is more than energy passing through, and 1.44 already scores an inflation problem. "
     "Next: a US November core CPI (10 Dec) of 0.2% or less on the month raises it to 1.56; another above forecast keeps it."),
    # CUT 4.25 -> 4.0 on 3 Oct on September's 29k payrolls; RAISED back 4.0 -> 4.25 (v94, 2026-11-06)
    # on October's 165k, the reversal of the reason for the cut.
    # v144 (owner, 2026-12-04: "make the pages and tabs concise"): September's prints, China's October data, the October
    # PMIs and Michigan's run went to the changelog; the note keeps the latest of each and the case.
    # CUT 4.25 -> 4.0 (1-10) on 3 Oct on September's 29k payrolls; RAISED back on 6 Nov (v94) on October's 165k, the
    # reversal of the reason for the cut. CUT 2.44 -> 2.33 (v145, 2026-12-04): the reason back - November's payrolls -6k,
    # September revised to 3k and October to 144k. The same step (0.25 on 1-10, 0.11 here), not more: claims are at a
    # 1969 low and services orders are rising. Next step written in the note.
    ("Growth momentum", 0.15, 2.33,
     "CUT to 2.33 from 2.44, back where the 3 Oct review put it on September's payrolls, on the reason that cut rested on: "
     f"November's payrolls fell by {abs(MACRO['us_payrolls_nov']):,} against {MACRO['us_payrolls_nov_consensus_range'][0]:,} "
     f"to {MACRO['us_payrolls_nov_consensus_range'][1]:,} expected, and September and October were revised down "
     f"{abs(MACRO['us_payrolls_rev_2m']):,} between them, to {MACRO['us_payrolls_sep_rev']:,} and "
     f"{MACRO['us_payrolls_oct_rev']:,} (the BLS; CNBC; Babypips; Morningstar); unemployment eased to "
     f"{MACRO['us_unemployment']}% from {MACRO['us_unemployment_oct']}% only as the labour force shrank, and hourly earnings "
     f"rose {MACRO['us_ahe_nov_yoy']}% on the year, under inflation. The rest of the US is not weakening: GDP grew at a "
     f"{MACRO['us_gdp_q3_second']}% annual rate in the third quarter on the second estimate (Benzinga; Reuters), initial "
     f"claims fell to {MACRO['us_claims_nov28'] // 1000}k in the week to 28 Nov, against {MACRO['us_claims_nov28_consensus'] // 1000}k "
     f"expected, the fewest since {MACRO['us_claims_low_since_year']} (the Labor Department; FXStreet), ISM manufacturing was "
     f"{MACRO['us_ism_mfg_nov']} in November and services {MACRO['us_ism_svc_nov']}, new orders "
     f"{MACRO['us_ism_svc_nov_orders']}, the highest since December 2021, though services employment fell to "
     f"{MACRO['us_ism_svc_nov_employment']} (ISM's releases; TD Economics), and October's job openings were "
     f"{MACRO['us_jolts_oct_m']}m, the most since May 2024 (Reuters, via Investing.com). The consumer is the weak point: "
     f"October's retail sales rose {MACRO['us_retail_oct']}%, the control group {MACRO['us_retail_oct_control']}% (Census; "
     f"TheStreet), the saving rate is {MACRO['us_saving_rate_sep']}%, and Michigan sentiment ended November at "
     f"{MACRO['us_umich_nov']}, {MACRO['us_umich_nov_below_feb_pct']}% below February (the university; Bloomberg). Abroad, "
     f"China's official factory PMI was {MACRO['china_pmi_nov']} in November, its private services PMI "
     f"{MACRO['china_svc_pmi_nov']} (PIQ Markets; Reuters, via WHTC); Korea's November exports doubled to a record "
     f"${MACRO['kr_exports_nov_bn']}bn, chips up {MACRO['kr_chip_exports_nov_yoy']}% (CNBC; Seoul Economic Daily); the euro "
     f"area's November composite was confirmed at {MACRO['ea_pmi_comp_nov']} and manufacturing at {MACRO['ea_pmi_mfg_nov']}, "
     "a 54-month high, though services firms cut staff (Reuters, via KFGO; FX.co); Japan's economy shrank at a "
     f"{abs(MACRO['jp_gdp_q3_saar'])}% annual rate in the third quarter and its services PMI eased to "
     f"{MACRO['jp_svc_pmi_nov']} in November (Xinhua; AP; Reuters, via Investing.com); and Philippine growth slowed to "
     f"{MACRO['ph_gdp_q3']}% in the third quarter, against {MACRO['ph_gdp_q3_poll']}% expected, its factory PMI to "
     f"{MACRO['ph_pmi_nov']} in November (PSA; BusinessWorld; GMA). Cut by the step it was raised by, not more: layoffs are "
     "at a 1969 low and services orders are rising, so hiring has stalled rather than turned. Next: December's payrolls "
     "beating forecasts, or November's revised into a gain, put it back to 2.44; a second fall takes it to 2.22."),
    # v144: concise - the daily record of the AI sell-off from 29 Oct to 23 Nov went to the changelog. Fixed with it: the
    # note said the Nasdaq "rose -0.45% on 23 Nov, its best day since April 2025", reading the latest session's move
    # (nasdaq_chg_pct) beside a typed date; 23 Nov's own move is nasdaq_23nov_chg_pct.
    ("Corporate earnings", 0.2, 3.67,
     "HELD at 3.67, still the strongest pillar; the market is pricing the financing and the politics, not the profits. "
     f"FactSet's {_dday('factset_date')} count has {MACRO['factset_beat_pct']}% of reporting companies beating estimates, with "
     f"third-quarter growth blended at {MACRO['factset_q3_growth']}%. On 17 Nov Nvidia reported revenue of "
     f"${MACRO['nvda_q3_rev_bn']}bn, up {MACRO['nvda_q3_rev_yoy']}% on a year, against about "
     f"${MACRO['nvda_q3_rev_consensus_bn']}bn expected, and guided to ${MACRO['nvda_q4_guide_bn']:.1f}bn for the quarter ahead "
     "with nothing from China assumed (its release and SEC filing; StockTitan) - and its shares fell, and the Nasdaq lost "
     f"{abs(MACRO['nasdaq_wk_20nov_pct'])}% in the week to 20 Nov (AP; CNBC), on fears for the AI build-out's financing and "
     "Jensen Huang's removal; it rose "
     f"{MACRO['nasdaq_23nov_chg_pct']:.2f}% on 23 Nov, its best day since April 2025, when the board reinstated him (the Motley "
     "Fool; CappNotes). The suppliers' numbers are records: SK hynix's third-quarter operating profit was "
     f"{MACRO['skhynix_q3_op_tn']:.1f}tn won, up {MACRO['skhynix_q3_op_yoy']}% on a year; TSMC's net income rose "
     f"{MACRO['tsmc_q3_ni_yoy']}%, above forecast; Samsung's quarter was a record {MACRO['samsung_q3_op_tn']}tn won. Asia "
     f"ex-Japan EPS of ~+{MACRO['asia_eps_2026']}% (2026) and ~+{MACRO['asia_eps_2027']}% (2027) stands. On 4 Dec the Wall "
     f"Street Journal reported OpenAI's November revenue running about {MACRO['openai_rev_below_target_pct']}% under its own "
     f"target, and Seoul fell {abs(MACRO['kospi_4dec_chg_pct']):.2f}% and Tokyo {abs(MACRO['nikkei_4dec_chg_pct']):.2f}% "
     "(the Korea Times; Jiji). Held: the profits keep coming and the quarter's growth estimate rose; what is questioned - "
     "again on 4 Dec - is whether the spending that buys them goes on, which is the three-year reading's question, not "
     "this quarter's."),
    # RAISED 8.0 -> 8.5 (v117, 2026-11-21): the S&P fell 8.6% in the week to 20 Nov on earnings estimates still
    # rising, the condition the v94-v116 hold ("the S&P has risen since") said was missing. HELD (v118).
    ("Valuation support", 0.1, 4.33,
     f"HELD at 4.33, where the 21 Nov morning review (v117) raised it from 4.11: the S&P has fallen {abs(MACRO['spx_since_fwd_pe_pct'])}% since "
     f"FactSet's {MACRO['spx_fwd_pe']}x forward reading of {_dday('spx_fwd_pe_date')} (struck at {MACRO['spx_fwd_pe_price']:,.2f}), "
     "on earnings estimates that have not fallen - the largest supplier beat and raised its guidance on 17 Nov - so on "
     f"that reading's earnings the {MACRO['spx_close']:,.2f} close of {_dday('equity_date')} prices it near "
     f"{MACRO['spx_fwd_pe_implied']}x, this review's arithmetic rather than a published figure, against its five-year "
     f"({MACRO['spx_fwd_pe_5y']}x) and ten-year ({MACRO['spx_fwd_pe_10y']}x) averages. FactSet's 20 Nov edition puts it at "
     f"{MACRO['spx_fwd_pe_20nov_one_source']}x, in no second source yet, so it is not carried. FactSet had it at "
     f"{MACRO['spx_fwd_pe_prev']}x on {_dday('spx_fwd_pe_prev_date')}, the lowest since November 2023, and "
     f"{MACRO['spx_fwd_pe_q3end']:.1f}x on 30 Sep; it began the year at {MACRO['spx_fwd_pe_ytd_start']}x, forward earnings "
     "rising far faster than the price since (FactSet; FourWeekMBA; FX News Group). The close is "
     f"{MACRO['spx_off_record_pct']}% below the {MACRO['spx_record_close']:,.2f} record of {_dday('spx_record_date')}"
     + (", a correction" if MACRO["spx_off_record_pct"] >= 10 else "") + ". Asia was on "
     f"{MACRO['asia_fwd_pe']}x forward before its October fall and is cheaper on the same earnings: the KOSPI closed at "
     f"{MACRO['kospi_latest']:,.2f} on {_dday('kospi_latest_date')}, {MACRO['kospi_off_2oct_pct']}% below its 2 Oct close. "
     f"NDX at {MACRO['ndx_fwd_pe']}x forward on its last verified reading sat below its 10y ({MACRO['ndx_fwd_pe_10y']}x) "
     f"and 5y ({MACRO['ndx_fwd_pe_5y']}x) averages; newer readings - {MACRO['ndx_fwd_pe_disputed'][0]:.1f}x and "
     f"{MACRO['ndx_fwd_pe_disputed'][1]:.1f}x earlier in November, "
     f"{', '.join(f'{v:g}x' for v in MACRO['ndx_fwd_pe_disputed_19nov'][:-1])} and "
     f"{MACRO['ndx_fwd_pe_disputed_19nov'][-1]:g}x by 19 Nov (Dollar Liquidity; ETFdb; Bustudy) - disagree and are not "
     f"carried; Europe is at {MACRO['sxxp_fwd_pe']:.1f}x. Raised 0.22, not more: the "
     f"{MACRO['spx_fwd_pe_implied']}x is arithmetic on a week-old estimate, and on ten-year earnings the S&P is still on "
     f"{MACRO['cape']} ({_dday('cape_date')}), near its record - the three-year reading's question. It goes back to 4.11 "
     f"if FactSet's next reading puts the forward multiple back at {MACRO['spx_fwd_pe']}x or above."),
    # RAISED 2.5 -> 2.75 (2026-10-21); HELD 2026-10-22 as the VIX eased again but
    # Asia sold off and the Gulf escalated. CUT 2.75 -> 2.5 (2026-10-23): the VIX's
    # 14% jump on the AI sell-off undid the calm the raise rested on. HELD to v87.
    # CUT 2.5 -> 2.25 (v88, 2026-11-03): the hold rested on closes under the long run, and
    # 2 Nov's is above it, the highest in the series.
    # HELD at 2.25 (v92): the 3 Nov closes disagree, and every print is above the long run.
    # RAISED 2.25 -> 2.5 (v93, 2026-11-04), the undo the v88-v92 note pre-committed to: the first
    # confirmed close after the vote, 16.61 on 4 Nov, is back below the long run.
    # CUT 2.5 -> 1.5 (v94, 2026-11-06): the VIX's 69.66% jump to 28.18 on 5 Nov, 8.68 points
    # above the long run, as the AI sell-off returned in New York, Seoul and Tokyo.
    # RAISED 1.5 -> 2.0 (v98, 2026-11-10): the VIX's 22.31% fall to 19.92 on 9 Nov, its first close
    # under 20 since the sell-off and 0.42 above the long run, with the S&P's best day since April:
    # half the v94 cut restored. Not 2.5 while it is above the long run and Seoul is still selling.
    # RAISED 2.0 -> 2.5 (v100, 2026-11-12), back to where it stood before the v94 cut: both conditions
    # the v98 note set are met - the VIX closed at 17.49 on 11 Nov, under the long run after the
    # settled 19.46 of 10 Nov, and Seoul rose two sessions running - and the newest futures board
    # found is in contango.
    # CUT 2.0 -> 1.0 (v117, 2026-11-21): the VIX closed at 35.89 on 20 Nov, above the 28.18 of 5 Nov that the
    # v94 cut to 1.5 was made on, the highest close in the series, as the S&P fell into correction. HELD (v118).
    # RAISED 1.0 -> 1.22 (v135, 2026-11-25): the step the v132 note set - the VIX closed at 26.36 on 24 Nov, its
    # second close running under the 28.18 of 5 Nov, after 26.62 on 23 Nov.
    # CUT 1.22 -> 1.0 (v136, 2026-11-29): the step the v135 note set - the VIX closed at 28.29 on 25 Nov, back above
    # 5 Nov's 28.18; 23.81 on 27 Nov is the first close back under it.
    # RAISED 1.0 -> 1.22 (v137, 2026-12-01): the step the v136 note set - the VIX closed at 21.96 on 30 Nov, its second
    # close running under 5 Nov's 28.18, after 23.81 on 27 Nov.
    # RAISED 1.22 -> 1.44 (v140, 2026-12-03): the step the v137 note set - the VIX closed at 19.26 on 1 Dec, under its long-run
    # 19.5. Next step written in the note: a close under 4 Nov's 16.61 to 1.67; two closes back above 19.5 to 1.22.
    # HELD (v141, 2026-12-03, the same data date): no session closed since v140.
    # HELD (v143, 2026-12-03): 2 Dec's 18.38, now carried, is a second close under 19.5 and above 16.61 - neither trigger.
    ("Volatility & risk appetite", 0.1, 1.44,
     "HELD at 1.44, where v140 (3 Dec) raised it from 1.22 on the step v137 set for a close under the long run: the VIX "
     f"{'rose' if MACRO['vix_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['vix_latest_chg_pct'])}% to {MACRO['vix_latest']:.2f} "
     f"on {_dday('vix_latest_date')}, " + VIX_LATEST_REASON[MACRO["vix_latest_date"]] + f", "
     f"{abs(MACRO['vix_lr_gap']):.2f} points "
     f"{'under' if MACRO['vix_lr_gap'] < 0 else 'over'} its long-run {MACRO['vix_longrun']}. On 20 Nov it had closed at "
     f"{_vh_close('2026-11-20'):.2f}, its first close above 30 since March and the highest in this series, which starts on "
     f"{_dval(MACRO['vix_history'][0][0])} (AD HOC News; Yahoo Finance's quote; CNBC), as the S&P fell into correction; "
     f"passing the {_vh_close('2026-11-05'):.2f} close of 5 Nov, it took the score to 1.0, the floor. The futures "
     f"curve is RE-QUOTED to Cboe's {_dval(VIX_QUOTE_DATE)} settlements (VIXChart's copy), the first fresh board since 20 Oct: "
     f"December {MACRO['vix_futs_levels'][0][3]:.2f} and January {MACRO['vix_futs_levels'][1][3]:.2f} under a "
     f"{MACRO['vix_spot']:.2f} spot, in backwardation - the market prices the spike fading - and Saxo's parity read "
     f"({MACRO['vix_futs_parity_20nov'][0]:.2f} and {MACRO['vix_futs_parity_20nov'][1]:.2f}) agrees on the shape; VIX3M "
     f"was {MACRO['vix3m']} and VIX6M {MACRO['vix6m_19nov']} that day. The curve carried is "
     + ("OVERTAKEN" if _STRIP_OVER else "no longer overtaken")
     + f": the latest close is {abs(_STRIP_MOVE):.1f}% {'above' if _STRIP_MOVE > 0 else 'below'} its spot, "
     + ("past" if _STRIP_OVER else "inside") + f" the {STRIP_OVERTAKEN_PCT:.0f}% flag, "
     # v137: the direction follows the move - above the spot the stale strip is a floor under near-term volatility; below
     # it (30 Nov's 21.96 against 19 Nov's 28.44) it prices more than the market now does, a ceiling. The note had only
     # the first wording, written when the VIX was above the strip's spot.
     + (("so it is a floor under the near-term volatility this page prices, not a ceiling" if _STRIP_MOVE > 0
         else "so it prices more near-term volatility than the market now does - a ceiling, not a floor")
        if _STRIP_OVER else "so it still prices the near term")
     + (". No board for the latest close was found in two sources to replace it; one tracker (thetrading.tools) puts "
        f"{_dday('vix_latest_date')}'s settlements in contango, December {MACRO['vix_futs_1dec_one_source'][0]:.2f} and January "
        f"{MACRO['vix_futs_1dec_one_source'][1]:.2f} - one source, not carried" if _STRIP_OVER and MACRO["vix_latest_date"] == "2026-12-01" else "")
     + ". Tested against that day's VIX3M it gives "
     f"{VIX3M_MODEL:.2f} at three months, {abs(VIX3M_RESID):.2f}% {'below' if VIX3M_RESID < 0 else 'above'}, inside "
     f"the {VIX3M_BOUND_PCT:.0f}% bound; on forward vol it sits at "
     f"{VOL_BLEND:.2f}, {abs(VOL_RAMP):.2f} {'below' if VOL_RAMP < 0 else 'above'} the long run. "
     + (f"On 30 Nov it had closed at {_vh_close('2026-11-30'):.2f}, the second close running under the "
        f"{_vh_close('2026-11-05'):.2f} of 5 Nov, which took the score back to 1.22 from the floor; 1 Dec's close of "
        f"{_vh_close('2026-12-01'):.2f}, under {MACRO['vix_longrun']}, was the step that note set, and "
        + (f"{_dday('vix_latest_date')}'s is another under it, neither trigger below. " if MACRO["vix_latest_date"] != "2026-12-01" else "")
        + f"AD HOC News' {max(MACRO['vix_disputed_2dec']):.2f}, TheStreet's {sorted(MACRO['vix_disputed_2dec'])[1]:.2f} and "
        f"Nacionale's {min(MACRO['vix_disputed_2dec']):.2f} for 2 Dec are other prints. Next: a close under "
        f"{_vh_close('2026-11-04'):.2f}, 4 Nov's, the last before November's spike, would take it to 1.67; two closes running back "
        f"above {MACRO['vix_longrun']} would take it back to 1.22, and one above {_vh_close('2026-11-05'):.2f} to 1.0. "
        if MACRO["vix_latest"] < MACRO["vix_longrun"] else
        f"A close under {MACRO['vix_longrun']} would take it to 1.44, and one back above {_vh_close('2026-11-05'):.2f} to "
        "1.0. ") +
     "It moves the headline gauge only: the drawdown budget gauge reads the six-month and later readings, and the tilts "
     "and the forecasts read their own inputs."),
    # CUT 1.22 -> 1.11 (v136, 2026-11-29): the trigger the note carried - a strike on Gulf energy facilities, priced: a
    # projectile hit Aramco's Jazan refinery on 26 Nov, a day after the Houthis claimed an attack on Ras Tanura, and Brent
    # rose 3.5% and 2.1% on the two days, its first weekly gain in November. HALF A STEP, not the usual 0.22: a full step
    # lands on 1.0, the floor, which the 11 Sep rule keeps for a state with nothing worse modelled, and the stress test
    # still models a full closure with Brent at $130 (the check "no driver sits at the scale floor...").
    # HELD (v137, 2026-12-01), the owner keeping 1.11 (29 Nov): the 29 Nov strike on an IRGC mine-laying drone is not the
    # trigger - no convoy ship was attacked and oil fell - and Iran's offer to reopen the Strait on its terms is not talks.
    # v144 (owner, 2026-12-04: "make the pages and tabs concise"): the note keeps the score's case - the latest
    # evidence, the volume read, why it sits where it does and what moves it. The day-by-day record from 30 Oct to
    # 28 Nov it had grown into (2,681 words) lives in the changelog and the history comment above.
    ("Geopolitics & energy", 0.1, 1.11,
     "HELD at 1.11, where the 29 Nov review cut it and the owner kept it; the owner's decision is pending on the trigger "
     "below. On 1 Dec the IRGC claimed three mine strikes that no maritime authority confirmed, and Saudi defences "
     f"intercepted Houthi missiles fired at Riyadh (AP; Arab News): February Brent rose {MACRO['brent_1dec_chg_pct']:.2f}% "
     f"to ${dict(MACRO['brent_history'])['2026-12-01']:.2f}. On 2 Dec UKMTO verified a projectile strike on an LNG carrier "
     "off Oman, and the President said the US is not looking for an agreement with Iran (ABC News; Al Jazeera); the IRGC "
     "claimed more mine strikes on 3 and 4 Dec, unconfirmed (Business Recorder; Oilprice), and CENTCOM says it has turned "
     f"back {MACRO['centcom_turned_back']} vessels from Iran's ports (Gulf News). On 2 Dec the New York Times, citing US "
     f"officials, reported that Iranian drones and missiles hit at least {MACRO['nyt_escorted_ships_hit_nov']} ships leaving "
     "the Strait under US escort in late November, and that US jets strike Iran's coastal air-defence and missile sites "
     "about every other day; the Pentagon disputes it (Gulf News; Business Standard; SBS). Confirmed, it is the clash with "
     "the convoy the trigger names - and that step lands on 1.0, the floor, which the floor rule keeps for a full closure. "
     f"Brent settled at ${MACRO['brent']:.2f} on {_dday('brent_date')}, "
     f"{'up' if MACRO['brent_reported_pts'][MACRO['brent_date']] > 0 else 'down'} "
     f"${abs(MACRO['brent_reported_pts'][MACRO['brent_date']]):.2f}, record US output outweighing the attacks, after an "
     f"{abs(MACRO['brent_nov_chg_pct'])}% fall over November (Rigzone; the Nation). Read on volume, the measure this note "
     f"goes by: Kpler had oil through Hormuz at about {MACRO['hormuz_crude_kpler']} mb/d in the week to "
     f"{_dday('hormuz_crude_kpler_week')}, {100 - MACRO['hormuz_crude_kpler_below_pct']}% of pre-war, the last week in two "
     f"sources, and the Gulf's exports by every route above {MACRO['gulf_exports_kpler']} mb/d against "
     f"{MACRO['gulf_exports_prewar']} pre-war; vessel counts are not supply - IMF PortWatch counted "
     f"{MACRO['hormuz_transits']} transit{'' if MACRO['hormuz_transits'] == 1 else 's'} on {_dday('hormuz_transits_date')} "
     f"against {_a_an(MACRO['hormuz_baseline'])} {MACRO['hormuz_baseline']} baseline, a "
     f"{MACRO['hormuz_vessel_drop_pct']:.0f}% drop. The 29 Nov review cut it from 1.22 when a projectile hit Saudi Aramco's "
     f"Jazan refinery and oil ended the week {MACRO['brent_wk_27nov_pct']:.2f}% higher (Saudi Arabia's energy ministry, via "
     "Al Jazeera; Reuters) - half a step, because 1.0, the floor, is kept for a full closure with Brent at "
     f"${MACRO['brent_closure']:.0f}, which the stress test models. Held: a tanker hit near the Strait is the strike November "
     "saw most weeks. Next: a strike that shuts a Gulf export terminal, or a confirmed clash with the convoy, would put it "
     "on the floor - the owner's decision; the talks resuming or the Strait reopening raise it; a quiet week does neither."),
]

# THE DRIVERS AT 3, 5 AND 10 YEARS (2026-10-27). Each score above is the reading NOW:
# the evidence in its note is about the cycle in force. The 3-year reading is the
# driver's expected average over years 1-3 and the 5-year reading over years 4-5, each
# researched from the year-by-year evidence its "why" names. Every driver is neutral at
# ten years: a cycle's extremes do not last a decade, and the funds' base returns are
# long-run assumptions that already carry the average cycle, so a 10-year reading away
# from neutral would count it twice. A check holds each path moving from the reading now
# toward neutral, never past it.
DRIVER_NEUTRAL = NEUTRAL_5
_VOL3Y = next(v["implied"] for v in VOL_TS if v["label"] == "3Y")   # the curve's 3-year implied vol, for the path note
DRIVER_PATH = {
    "Monetary policy & liquidity": {"3Y": 2.11, "5Y": 2.78,
        "why": f"The Fed's own September path keeps its rate above the {MACRO['fed_sep_longrun']}% it "
               f"calls neutral for three years - {_fed_26_27()}, "
               f"{MACRO['fed_sep_2028']}% in 2028 - and BSP, hiking now, only hints at easing in 2027: 2.11 "
               f"for years 1-3. Then {MACRO['fed_sep_2029']}% in 2029, close to neutral: 2.78 for years 4-5."},
    "Inflation trajectory": {"3Y": 2.22, "5Y": 2.89,
        "why": f"BSP sees {MACRO['bsp_cpi_2026']}% this year and {MACRO['bsp_cpi_2027']}% in 2027 before "
               f"{MACRO['bsp_cpi_2028']}% in 2028, and the US prices {MACRO['be_5y_6oct']}-{MACRO['be_5y']}% a year "
               "over five years (October breakevens): 2.22 for years 1-3. The market puts the five "
               f"after at about {MACRO['be_5y5y']}%, near target: 2.89 for years 4-5."},
    "Growth momentum": {"3Y": 2.56, "5Y": 2.89,
        "why": f"The IMF has the world at {MACRO['imf_world_2026']}% this year and {MACRO['imf_world_2027']}% "
               f"next and the Philippines recovering to {MACRO['imf_ph_2027']}% in 2027 but below its "
               "potential, with a hiking cycle and an energy shock in train: 2.56 for years 1-3, "
               "2.89 for years 4-5 as policy turns."},
    "Corporate earnings": {"3Y": 3.44, "5Y": 3.0,
        "why": f"Analysts' long-term S&P growth forecast is {MACRO['ltg_eps']}%, in the top tenth this "
               f"century, and this quarter is growing at {MACRO['factset_q3_growth']}%: 3.44 for years 1-3. "
               f"But since 1992 they forecast {MACRO['ltg_hist_fcst']}% a year and got "
               f"{MACRO['ltg_hist_real']}%: neutral by years 4-5 as margins revert."},
    "Valuation support": {"3Y": 3.44, "5Y": 3.0,
        "why": f"Asia at {MACRO['asia_fwd_pe']}x and Europe at {MACRO['sxxp_fwd_pe']:.1f}x are cheap, and the S&P's forward multiple, "
               f"{MACRO['spx_fwd_pe']}x, is below its averages, but on ten-year earnings the S&P is on {MACRO['cape']} "
               f"({_dday('cape_date')}), from {MACRO['cape_prev']} in October and near the {MACRO['cape_high']} record: 3.44 "
               "for years 1-3, neutral for years 4-5, where the base returns already price the starting multiple - "
               f"Vanguard's model puts US stocks at {MACRO['vanguard_us_10y_lo']}-{MACRO['vanguard_us_10y_hi']}% a year for "
               f"the decade on those valuations, against the {MACRO['ltcma_us_eq']}% J.P. Morgan assumption the funds are built on."},
    "Volatility & risk appetite": {"3Y": 2.55, "5Y": 3.0,
        "why": f"The VIX curve's own 3-year implied volatility, on the {_dval(VIX_QUOTE_DATE)} strip, is "
               f"{_VOL3Y:.2f}, {abs(_VOL3Y - MACRO['vix_longrun']):.2f} {'over' if _VOL3Y > MACRO['vix_longrun'] else 'under'} "
               f"the {MACRO['vix_longrun']} long run, and the hiking cycle and the Gulf keep risk appetite below "
               "neutral: 2.55 for years 1-3, the spike priced to fade within them; neutral for years 4-5."},
    "Geopolitics & energy": {"3Y": 1.89, "5Y": 2.78,
        "why": "The oil market prices the shock out slowly: December 2027 Brent was quoted at "
               f"${MACRO['brent_dec2027_hi']} on 22 Oct (another table has ${MACRO['brent_dec2027_lo']}), still far above pre-war - 1.89 for "
               f"years 1-3. December 2029 settled at ${MACRO['brent_dec2029']} and December 2030 at "
               f"${MACRO['brent_dec2030']} on 15 Oct, against ${MACRO['brent_front_15oct']} for the front "
               "month: 2.78 for years 4-5, a premium still above pre-war."},
}
for _n, _, _s, _ in DRIVERS:
    DRIVER_PATH[_n][HZ_LABEL] = DRIVER_NEUTRAL

# THE 1-YEAR VIEW (owner, 2026-11-15, v103), for the drawdown budget gauge. Each driver's reading
# for the next twelve months, researched from the year-ahead evidence. The 3-year reading above is
# the average of years 1-3 and stays what the portfolios read, so YEARS 2-3 are IMPLIED by it:
# (3 x the 3-year reading - the year-1 reading) / 2. Splitting the view this way moves no fund
# forecast and no pick; it lets the gauge read the year ahead on its own evidence. A check holds each
# path moving from the reading now toward neutral, year by year, never past it.
VOL_1Y = round(horizon_vol(1.0), 2)
VOL_FWD_Y23 = round(math.sqrt((3 * horizon_vol(3.0) ** 2 - VOL_1Y ** 2) / 2), 2)
DRIVER_Y1 = {
    "Monetary policy & liquidity": (1.44,
        f"The futures price the Fed to about {MACRO['fed_mkt_2027_lo']}-{MACRO['fed_mkt_2027_hi']}% by late 2027, "
        f"above its own {MACRO['fed_sep_2027']}% median for the end of 2027 (RateProbability; SOFR futures), BSP "
        f"is at {MACRO['bsp_rrp']:.2f}% after its {MACRO['bsp_hike_bp']}bp hike and the BoJ has a December hike flagged: "
        "the next twelve months are the hiking end of the cycle, as hostile as now - 1.44."),
    "Inflation trajectory": (1.78,
        f"US PCE inflation is forecast at {MACRO['us_pce_2027']}% in 2027, core {MACRO['us_core_pce_2027']}% (the "
        f"Philadelphia Fed's forecasters; the FOMC's June median), and the EIA has Brent averaging "
        f"${MACRO['eia_brent_2027']:.2f} in 2027 (${MACRO['eia_brent_2027_prev']:.2f} a month earlier), below this year's; but BSP sees {MACRO['bsp_cpi_2027']}% in the "
        f"Philippines in 2027 and Japan's producer prices rose {MACRO['jp_cgpi_oct']}% in October - 1.78, easing "
        "from 1.44 now."),
    "Growth momentum": (2.56,
        f"The IMF has the world growing {MACRO['imf_world_2027']}% in 2027, from {MACRO['imf_world_2026']}%, and "
        f"the Philippines {MACRO['imf_ph_2027']}% from {MACRO['imf_ph_2026']}%, and US jobless claims are "
        f"{MACRO['us_claims_nov28'] // 1000}k, the fewest since {MACRO['us_claims_low_since_year']}, though November's payrolls "
        "fell - better than now, held back by the hikes: 2.56."),
    "Corporate earnings": (3.67,
        f"Analysts expect S&P 500 earnings to grow about {MACRO['spx_eps_2027_lo']:.0f}-{MACRO['spx_eps_2027_hi']}% "
        f"in 2027 (LSEG I/B/E/S, via Reuters; FactSet) and Asia ex-Japan about {MACRO['asia_eps_2027']}%: as "
        "strong as now - 3.67."),
    "Valuation support": (4.0,
        f"After November's fall, still {abs(MACRO['spx_since_fwd_pe_pct'])}% below FactSet's price, the S&P is near {MACRO['spx_fwd_pe_implied']}x on the earnings of its "
        f"{_dday('spx_fwd_pe_date')} reading ({MACRO['spx_fwd_pe']}x), below its averages, and Asia on {MACRO['asia_fwd_pe']}x; "
        f"a year is too short for the {MACRO['cape']} cyclically adjusted multiple to bite, but the discount narrows "
        "as prices recover: 4.0, from 3.89 on 17 Nov, the year ahead starting from a lower price."),
    "Volatility & risk appetite": (1.67,
        f"The VIX closed at {MACRO['vix_latest']:.2f} on {_dday('vix_latest_date')}, "
        f"{abs(MACRO['vix_lr_gap']):.2f} points {'under' if MACRO['vix_lr_gap'] < 0 else 'over'} its {MACRO['vix_longrun']} "
        f"long run, and the curve's own one-year implied volatility is {VOL_1Y:.2f}; the hiking cycle, the Gulf and a "
        + ("sell-off that has taken the S&P into correction" if MACRO["spx_off_record_pct"] >= 10
           else f"November's sell-off, the S&P still {MACRO['spx_off_record_pct']}% below its record,")
        + " keep risk appetite below neutral for the year ahead - 1.67, "
        "from 1.89 on 17 Nov: the futures price the spike fading, not the year back to calm."),
    "Geopolitics & energy": (1.44,
        f"The EIA assumes the Hormuz disruption eases to {MACRO['eia_hormuz_h1_2027']} mb/d in the first half of 2027 "
        f"and {MACRO['eia_hormuz_h2_2027']} mb/d in the second; shipping is still far below pre-war, the attacks go on, "
        "US jets strike Iran's coastal sites by one report every other day, and Tehran denies talks: 1.44, a little better "
        "than now."),
}
DRIVER_Y23 = {n: round((3 * DRIVER_PATH[n]["3Y"] - DRIVER_Y1[n][0]) / 2, 3) for n in DRIVER_Y1}
# THE SIX-MONTH VIEW (owner, 2026-11-17, v112: "Update also the drawdown budget gauge of macroeconomic
# sentiments, market trends and market valuations based on deep researchs and analysis of 6months, 1yr,
# 3yrs, 5yrs and 10yrs"; the weights the owner chose: months 1-6 and 7-12 at 10% each, years 2-3 and 4-5
# at 40% each, the 10-year view shown as the anchor and not weighted). Each driver's reading for the next
# six months, researched from the half-year evidence. Year 1 stays the researched reading the forecasts
# read, so MONTHS 7-12 ARE IMPLIED: 2 x the year-1 reading - the six-month reading. The path rule holds
# now -> months 1-6 -> months 7-12 -> years 2-3 -> years 4-5 -> neutral, so where year 1 equals the
# reading now, or years 2-3 equal year 1, the six-month reading can only equal year 1 (Monetary, Growth
# and Earnings): the research confirms it rather than sets it.
# v140: the monthly series the release clock watches (prefix of their month-keyed inputs) and its limit in days.
RELEASE_CLOCK_FAMILIES = ["us_cpi", "us_core_cpi", "us_ppi", "us_pce", "us_core_pce", "us_payrolls", "us_adp", "us_retail",
                          "us_ism_mfg", "ph_cpi", "ph_pmi", "ea_hicp", "ea_pmi_comp", "kr_cpi", "china_pmi", "china_cpi",
                          "china_ppi", "jp_tokyo_core_cpi"]
RELEASE_CLOCK_D = 45
DRIVER_M6_DATE = "2026-12-04"   # v145: re-read on 4 Dec (payrolls -6k, Philippine inflation 7.4%, ISM services 55.8, claims at a 1969 low, the OpenAI report); growth's and inflation's re-worded on the new prints, none moved. v140: re-read on 3 Dec (Brent +5.4% over 1-2 Dec on the Gulf's tanker claims, the VIX under its long run, a December hike 100.0% priced, the 10-year back over 5%); none moved - volatility's 1.44 now equals its half-year reading. v132: re-read on 24 Nov (New York +4.7% on Huang's reinstatement, the VIX -25.8%, Brent -3.5%, Seoul +6.3%, Tokyo +3.9%; a December hike still ~100% priced); none moved - one relief session is not a new path
VOL_6M = round(horizon_vol(0.5), 2)
VOL_FWD_M712 = round(math.sqrt(2 * VOL_1Y ** 2 - VOL_6M ** 2), 2)   # the forward vol of months 7-12
DRIVER_M6 = {
    "Monetary policy & liquidity": (1.44,
        "The futures price the Fed's December hike and more into early 2027, a majority chance of another by "
        "March (TheStreet, citing FedWatch; RateProbability), and most banks expect BSP to hike again on "
        f"{_dday('bsp_next_meeting')} (BusinessMirror; the Tribune, citing BPI): the half-year ahead is the hiking end "
        "of the cycle, as hostile as now - 1.44, as for the year."),
    "Inflation trajectory": (1.56,
        f"Prices rise fastest in the months just ahead: US PCE inflation was {MACRO['us_pce_oct']}% in October, and "
        f"Philippine inflation, though it slowed to {MACRO['ph_cpi_nov']}% in November, transport {MACRO['ph_cpi_nov_transport']}%, "
        "is still far above BSP's target; the EIA "
        f"sees stocks rebuilding {MACRO['eia_stockbuild_h1_2027']} mb/d in the first half of 2027 but Brent below "
        f"${MACRO['eia_brent_q2_2027_below']} only in the second quarter (Rigzone; Dow Jones) - 1.56, a little better "
        "than now, the easing landing in months 7-12."),
    "Growth momentum": (2.56,
        f"The US grew {MACRO['us_gdp_q3_second']}% in the third quarter and ISM services rose to {MACRO['us_ism_svc_nov']} in "
        f"November, but payrolls fell by {abs(MACRO['us_payrolls_nov']):,}, the Philippines grew {MACRO['ph_gdp_q3']}% and "
        f"China's factory PMI is {MACRO['china_pmi_nov']}, and the hikes still to land weigh on the half-year ahead: 2.56, a "
        "little better than now as layoffs stay low, as for the year."),
    "Corporate earnings": (3.67,
        f"S&P earnings grew {MACRO['factset_q3_growth']}% in the third quarter and analysts expect "
        f"{MACRO['spx_eps_2027_lo']:.0f}-{MACRO['spx_eps_2027_hi']}% for 2027 (LSEG I/B/E/S; FactSet); the half-year "
        "ahead reports the strongest of it: 3.67, as now."),
    "Valuation support": (4.11,
        f"The S&P is near {MACRO['spx_fwd_pe_implied']}x on the earnings of FactSet's {MACRO['spx_fwd_pe']}x reading, below "
        f"its {MACRO['spx_fwd_pe_5y']}x five-year and {MACRO['spx_fwd_pe_10y']}x ten-year averages, and Asia on "
        f"{MACRO['asia_fwd_pe']}x; six months is too short for the discount to close or for the {MACRO['cape']} "
        "cyclically adjusted multiple to bite: 4.11, between now and the year's 4.0."),
    "Volatility & risk appetite": (1.44,
        f"The VIX closed at {MACRO['vix_latest']:.2f} on {_dday('vix_latest_date')}, "
        f"{'under' if MACRO['vix_lr_gap'] < 0 else 'over'} its {MACRO['vix_longrun']} long run, the curve's own six-month implied volatility is {VOL_6M:.2f} and VIX6M was {MACRO['vix6m_19nov']} on "
        "19 Nov; with the Fed and BSP still hiking, the Gulf fighting widening and the S&P "
        + ("in correction" if MACRO["spx_off_record_pct"] >= 10 else f"still {MACRO['spx_off_record_pct']}% below its record")
        + ", the half-year ahead stays well below neutral - 1.44, between now and the year's 1.67."),
    "Geopolitics & energy": (1.33,
        f"The EIA has the Hormuz disruption at {MACRO['eia_hormuz_h1_2027']} mb/d through the first half of 2027, "
        f"easing to {MACRO['eia_hormuz_h2_2027']} mb/d only in the second, and Brent above "
        f"${MACRO['eia_brent_q2_2027_below']} until the second quarter: the six months ahead carry most of what is "
        "left of the shock - 1.33, between now and the year's 1.44."),
}
DRIVER_M712 = {n: round(2 * DRIVER_Y1[n][0] - DRIVER_M6[n][0], 3) for n in DRIVER_M6}
# Each driver's path averaged over the ten years (the reading its tilts take), and the
# gauge at each horizon - the headline GAUGE stays the reading now.
DRIVER_BLEND = {n: wavg2((w, DRIVER_PATH[n][h]) for h, w in HZ_W.items()) for n, _, _, _ in DRIVERS}
GAUGE_PATH = {h: wavg2((w, DRIVER_PATH[n][h]) for n, w, _, _ in DRIVERS) for h in HZ_KEYS}

# ONE-LINE SUMMARIES, shown by default; the full note sits one tap behind each.
# A check requires every number in a summary to appear in its full note, so a
# summary cannot drift from the reasoning it abbreviates.
# v118: THE REGIONAL SUMMARIES ARE KEYED BY THEIR SESSION, like the notes' latest reasons (v110): each tells the
# story of one session ("the S&P's seventh straight fall", "its lowest close since April 2020"), so a roll that
# does not write the new session's stops the build instead of printing the old story beside new numbers.
US_SUMMARY_BY_DATE = {
    "2026-12-03": f"Held: the Nasdaq {'rose' if MACRO['nasdaq_chg_pct'] > 0 else 'fell'} {abs(MACRO['nasdaq_chg_pct']):.2f}% and the S&P {'rose' if MACRO['spx_chg_pct'] > 0 else 'fell'} {abs(MACRO['spx_chg_pct']):.2f}% on {_dday('equity_date')} as the chipmakers rallied while Nvidia's chief executive testified to the Senate, the S&P {MACRO['spx_off_record_pct']}% under its record; ISM services rose to {MACRO['us_ism_svc_nov']} in November, and after the close, on 4 Dec, payrolls fell by {abs(MACRO['us_payrolls_nov']):,} while unemployment eased to {MACRO['us_unemployment']}%; FedWatch has a December hike at {MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}.",
}
ASIA_SUMMARY_BY_DATE = {
    ("2026-12-04", "2026-12-04"): f"Held: the KOSPI {'rose' if MACRO['kospi_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['kospi_latest_chg_pct']):.2f}% to {MACRO['kospi_latest']:,.2f} and the Nikkei {'rose' if MACRO['nikkei_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['nikkei_latest_chg_pct']):.2f}% to {MACRO['nikkei_latest']:,.2f} on {_dday('kospi_latest_date')}, ending six straight gains, on a report that OpenAI's revenue is running under its target; China's private services PMI rose to {MACRO['china_svc_pmi_nov']} in November and Japan's eased to {MACRO['jp_svc_pmi_nov']}, after Korea's November exports doubled to a record ${MACRO['kr_exports_nov_bn']}bn on chips.",
}
PH_SUMMARY_BY_DATE = {
    ("2026-12-04", "2026-12-04"): f"Held: November inflation slowed to {MACRO['ph_cpi_nov']}% from {MACRO['ph_cpi_oct']}%, inside BSP's {MACRO['bsp_nov_cpi_fcst_lo']}-{MACRO['bsp_nov_cpi_fcst_hi']}% range, before BSP meets on {_dday('bsp_next_meeting')}; the PSEi {'rose' if MACRO['psei_chg_pct'] > 0 else 'fell'} {abs(MACRO['psei_chg_pct']):.2f}% to {MACRO['psei']:,.2f} on {_dday('psei_date')} on growth worries while the peso closed at {f"{MACRO['usdphp']:.3f}".rstrip("0")}, {abs(MACRO['usdphp_chg_ctvo']):g} centavos {'stronger' if MACRO['usdphp_chg_ctvo'] < 0 else 'weaker'}, and 91-day bills {'rose' if MACRO['ph_tbill_chg_bp'][0] > 0 else 'fell'} to {MACRO['ph_tbill_91']}% at the {_dday('ph_tbill_date')} auction.",
}
SUMMARY = {
    "Monetary policy & liquidity": f"Held: the October minutes have almost all members expecting further hikes and FedWatch has a December hike at {MACRO['fed_hike_odds_dec']}% on {_dday('fed_hike_odds_dec_date')}, {'as' if MACRO['fed_hike_odds_dec'] == MACRO['fed_hike_odds_dec_prev'] else 'from ' + str(MACRO['fed_hike_odds_dec_prev']) + '%'} on {_dday('fed_hike_odds_dec_prev_date')}; the 10-year closed at {MACRO['ust_10y']:.2f}% on {_dday('ust_10y_date')}, the 2-year at {MACRO['ust_2y']:.2f}%{' on ' + _dday('ust_2y_date') if MACRO['ust_2y_date'] != MACRO['ust_10y_date'] else ''}, and Manila's 91-day bill rate {_bp_move(MACRO['ph_tbill_chg_bp'][0]).split()[0]} to {MACRO['ph_tbill_91']}% on {_dday('ph_tbill_date')}.",
    "Inflation trajectory": f"Held: October's CPI rose {MACRO['us_cpi_oct_mom']}% on the month and core {MACRO['us_core_cpi_oct_mom']}%, each a tenth above forecast, while Philippine inflation slowed to {MACRO['ph_cpi_nov']}% in November; Brent settled at ${MACRO['brent']:.2f} on {_dday('brent_date')}, +{MACRO['brent_yoy_1dp']:.1f}% {MACRO['brent_yoy_on']}.",
    "Growth momentum": f"Cut to 2.33 from 2.44: US payrolls fell by {abs(MACRO['us_payrolls_nov']):,} in November against {MACRO['us_payrolls_nov_consensus_range'][0]:,} to {MACRO['us_payrolls_nov_consensus_range'][1]:,} expected, September and October revised down {abs(MACRO['us_payrolls_rev_2m']):,}, though claims are {MACRO['us_claims_nov28'] // 1000}k, the fewest since {MACRO['us_claims_low_since_year']}, and ISM services rose to {MACRO['us_ism_svc_nov']}; Philippine growth slowed to {MACRO['ph_gdp_q3']}% in the third quarter against {MACRO['ph_gdp_q3_poll']}% expected, and the consumer is still the weak point.",
    # v147: led with 20-23 Nov's sessions two weeks on; the case now, from the note (a day's move reads its day's key)
    "Corporate earnings": f"Held, the strongest pillar: third-quarter growth is blended at {MACRO['factset_q3_growth']}% (FactSet, {_dday('factset_date')}) and Nvidia's revenue rose {MACRO['nvda_q3_rev_yoy']}% on a year to ${MACRO['nvda_q3_rev_bn']}bn, guiding to ${MACRO['nvda_q4_guide_bn']:.1f}bn. What is questioned is the spending, not the profits: on 4 Dec a Wall Street Journal report of OpenAI's November revenue about {MACRO['openai_rev_below_target_pct']}% under its own target sent Seoul down {abs(MACRO['kospi_4dec_chg_pct']):.2f}% and Tokyo {abs(MACRO['nikkei_4dec_chg_pct']):.2f}%.",
    "Valuation support": f"Held at 4.33, raised from 4.11 on 21 Nov: the S&P has fallen {abs(MACRO['spx_since_fwd_pe_pct'])}% since FactSet's {MACRO['spx_fwd_pe']}x reading on earnings estimates that have not, putting it near {MACRO['spx_fwd_pe_implied']}x against five- and ten-year averages of {MACRO['spx_fwd_pe_5y']}x and {MACRO['spx_fwd_pe_10y']}x; the KOSPI is {MACRO['kospi_off_2oct_pct']}% below its 2 Oct close.",
    "Volatility & risk appetite": f"Held at 1.44, raised from 1.22 on 3 Dec on the step the note set: the VIX {'rose' if MACRO['vix_latest_chg_pct'] > 0 else 'fell'} {abs(MACRO['vix_latest_chg_pct'])}% to {MACRO['vix_latest']:.2f} on {_dday('vix_latest_date')}, {abs(MACRO['vix_lr_gap']):.2f} points {'under' if MACRO['vix_lr_gap'] < 0 else 'over'} its long-run {MACRO['vix_longrun']}; the futures curve carried, re-quoted to {_dval(VIX_QUOTE_DATE)}, is in backwardation{' and now overtaken' if _STRIP_OVER else ''}. It moves the headline gauge only.",
    "Geopolitics & energy": f"Held at 1.11, the owner's decision pending: the New York Times reports, and the Pentagon disputes, that Iranian drones and missiles hit at least {MACRO['nyt_escorted_ships_hit_nov']} ships leaving the Strait under US escort in late November - the clash with the convoy the trigger names, if confirmed, and a step onto the floor the floor rule keeps for a full closure; the IRGC claimed more mine strikes, unconfirmed, and February Brent settled at ${MACRO['brent']:.2f} on {_dday('brent_date')}, having fallen {abs(MACRO['brent_nov_chg_pct'])}% in November.",
    "US": US_SUMMARY_BY_DATE[MACRO["equity_date"]],
    "EUROPE": f"Held: the ECB kept its deposit rate at {MACRO['ecb_depo']:.2f}% on {_dday('ecb_oct_decision_date')} with inflation at {MACRO['ea_hicp_nov_flash']}% in November's flash, from {MACRO['ea_hicp_oct']}%, the composite PMI confirmed at {MACRO['ea_pmi_comp_nov']} for November, above its {MACRO['ea_pmi_comp_nov_flash']} flash, services at {MACRO['ea_pmi_svc_nov']}, while manufacturing was confirmed at a 54-month high of {MACRO['ea_pmi_mfg_nov']}.",
    "ASIA": ASIA_SUMMARY_BY_DATE[(MACRO["kospi_latest_date"], MACRO["nikkei_latest_date"])],
    "PHILIPPINES": PH_SUMMARY_BY_DATE[(MACRO["psei_date"], MACRO["usdphp_date"])],
}

GAUGE = wavg2((w, s) for _, w, s, _ in DRIVERS)   # headline, 1-5
GAUGE_NEUTRAL = NEUTRAL_5
# The gauge at each horizon (GAUGE_PATH, above), blended on the reader's route.
GAUGE_BLEND = round(sum(GAUGE_PATH[h] * w for h, w in HZ_W.items()), 2)

# ----------------------------------------------------------------------------
# 5. FUNDS - verified structure, fees, and the return build-up
# ----------------------------------------------------------------------------

# Expected PHP depreciation against the USD, %/yr, applied to every unhedged
# sleeve - so this constant moves three of the four funds and deserves a stated
# derivation. It used to carry the comment "PPP-implied (PH ~3.9% infl vs US
# ~2.4%)", which computes to 1.5, not 2.0; the number and its own justification
# disagreed and nothing checked either. (Audit 2026-09-10.)
#
# What it actually is: a 10-year blend between the two differentials this model
# already carries. Relative PPP says expected depreciation IS the inflation
# differential. At the long-run anchors that is ~3.9% PH (BSP's 2-4% target band,
# upper half) less ~2.4% US = ~1.5pp. On the CURRENT prints it is 6.1% less 3.4%
# = ~2.7pp. A ten-year mandate spends its first years nearer the second number
# and the rest nearer the first, so the constant sits between them rather than at
# either end. The check below asserts exactly that bracket, so if PH inflation
# converges past 2.0pp above the US - or the long-run anchors move above it -
# this stops being defensible and says so.
FX_DRIFT = 2.0
# Published volatility figures behind the covered-call sleeve's vol beta.
# Source: J.P. Morgan JEPQ fact sheet, 31 July 2026 (since-inception annualised).
JEPQ_VOL = 13.9         # JEPQ annualised standard deviation, %
NDX_VOL  = 20.4         # Nasdaq-100 annualised standard deviation, same window, %
JEPQ_BETA = 0.81        # 5-year monthly beta vs the index, published

FX_PPP_PH_LR = 3.9      # long-run PH inflation anchor (BSP 2-4% band, upper half)
FX_PPP_US_LR = 2.4      # long-run US inflation anchor
FX_VOL   = 6.0          # USD/PHP annualised vol, %
FX_CORR  = -0.20        # peso weakens in risk-off -> cushions PHP-denominated USD assets

FUNDS = [
    {
        "id": "ATRPHMM", "name": "ATRAM Peso Money Market Fund",
        "short": "Peso Money Market", "ccy": "PHP", "region": "PHILIPPINES",
        "target": "Own mandate: outperform PH bank deposits, average portfolio duration <= 1 year",
        "target_verified": True,
        # CORRECTED 2026-10-21: 0.71% came from a superseded KIIDS (trustee ~0.70%).
        # The current KIIDS has 0.57% trustee + 0.01% other, as a share of average
        # daily NAV; uitf.com.ph and GCash list the trust fee at 0.50% p.a. The KIIDS
        # figure is the higher and is what the fund actually bore, so it is used.
        "fee_feeder": 0.58, "fee_target": 0.00,
        "fee_parts": [["trustee", 0.57], ["other", 0.01]],
        "fee_feeder_prev": 0.71,
        "fee_note": "{parts} as a share of average daily NAV (KIIDS; the listed trust fee is 0.50% p.a.), was 0.71% on a superseded KIIDS",
        "gross_usd": None,                 # PHP asset - no FX translation
        "gross_local": 4.85,
        # Bound to the auction inputs 2026-10-03. It quoted the 21 Sep auction a week
        # after the 28 Sep rates were rolled in - the figures traced, but to the
        # PREVIOUS auction (ph_tbill_prev), which is the coincidence the trace now lists.
        "gross_note": f"10y average PH short-rate path. Anchored on the PH bill curve - 91d {MACRO['ph_tbill_91']}%, 182d {MACRO['ph_tbill_182']}%, 364d {MACRO['ph_tbill_364']}% at the {_dt.date.fromisoformat(MACRO['ph_tbill_date']).day} {_dt.date.fromisoformat(MACRO['ph_tbill_date']):%b} auction, higher across the curve than when this assumption was set on 2 Sep - with BSP at {MACRO['bsp_rrp']:.2f}% after a fourth consecutive hike (a half-point on 22 Oct), reverting toward a ~4.50% neutral policy rate by year 3-5. Held at 4.85% and flagged rather than re-fitted: the rise sits in the part of the path that reverts within a few years, which lifts a ten-year average by roughly a tenth of a point, a little more after the half-point - inside this assumption's precision, but a known upward bias until it is re-fitted. CUT from 5.25% when the mandate lengthened to 10 years: the elevated front end is a 1-3 year feature, so over a decade far more of the path sits at neutral and the average falls toward it.",
        "vol_beta": 0.021, "fx_exposed": False,
        "macro_tilt": {"rates": +0.25, "energy": +0.05},
        "dd_k_adj": 0.0, "cash_like": True,
        "dd_k_why": "Not applicable - the cash sleeve is floored by a rate shock, not by the equity formula.",
    },
    {
        "id": "ATRQIAP", "name": "ATRAM Nasdaq Equity Income Feeder Fund",
        "short": "Nasdaq Equity Income", "ccy": "PHP (unhedged)", "region": "US",
        "target": "Target fund: JPMorgan Nasdaq Equity Premium Income Active UCITS ETF "
                  f"(IE000U9J8HX9). Stated benchmark: {MACRO['atrqiap_bench_ndx_pct']}% Nasdaq-100 Index.",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 0.35,
        # THE CLASS HELD (owner, 2026-10-21): the A PHP unit class - 1.50% trust fee incl.
        # distribution fee on ATRAM's fund page and uitf.com.ph. The D classes list 0.50%
        # and are not what this portfolio holds.
        "fee_note": "1.50% ATRAM trust fee incl. distribution fee, A PHP unit class (the class held) + 0.35% target-fund TER (both verified)",
        # COMPUTED (was a typed 7.2 that its own recipe did not produce). The premium
        # is the harvest at LONG-RUN implied vol: the base is a no-view return, and
        # "earned back as implied vol rises 14.3 -> 19.4" - the old wording - was the
        # same rise the volatility tilt pays for. It is counted there, once.
        "gross_usd": round((MACRO["ltcma_us_eq"] + MACRO["ndx_growth_premium"])
                           * MACRO["qiap_capture"] / 100 + MACRO["qiap_premium_lr"], 2),
        "gross_note": (f"NDX long-run total return of {MACRO['ltcma_us_eq'] + MACRO['ndx_growth_premium']:.1f}% "
                       f"(JPM LTCMA {MACRO['ltcma_edition']} US large cap {MACRO['ltcma_us_eq']}%, was {MACRO['ltcma_us_eq_prev']}%, + {MACRO['ndx_growth_premium']}% NDX "
                       f"growth premium, valuation neutral at {MACRO['ndx_fwd_pe']}x vs {MACRO['ndx_fwd_pe_10y']}x 10y avg), times "
                       f"~{MACRO['qiap_capture']}% covered-call upside capture, plus "
                       f"~{MACRO['qiap_premium_lr']}%/yr of option premium at long-run implied vol."),
        # NDX vol relative to the S&P (1.22, assumption) times the covered-call
        # vol factor, which is no longer a magic number: J.P. Morgan's own fact
        # sheet (31 Jul 2026) puts JEPQ since-inception annualised standard
        # deviation at 13.9% against the Nasdaq-100's 20.4%, i.e. 0.681. The 0.68
        # carried here for months happened to be right to two decimals, but it was
        # unsourced; it is now derived from two published figures.
        "vol_beta": NDX_SP_BETA * (JEPQ_VOL / NDX_VOL), "fx_exposed": True,
        "macro_tilt": {"rates": -0.10, "energy": -0.10},
        # WAS -0.10 until 2026-09-24, on the reason that "realised drawdowns run
        # shallower than the raw volatility implies". But k multiplies THIS sleeve's
        # volatility, which is already JEPQ's own (0.681x the Nasdaq-100) - the
        # premium's cushion is in sigma, and the premium itself is in the return, so
        # the cut counted it a third time. The shape argument runs the other way:
        # capped upside with near-full downside is NEGATIVELY skewed, which if
        # anything raises drawdown per unit of volatility. Set to the anchor rather
        # than to a higher figure this model has no measurement for. It mattered
        # little at 30-50% of the portfolio; at 75% it set the allocation.
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: the premium's cushion is already in this sleeve's volatility (0.681x the Nasdaq-100) and its return; capped upside with full downside is negatively skewed, which argues against a lower k, not for one.",
    },
    {
        "id": "ATRASEQ", "name": "ATRAM Asia Equity Opportunity Feeder Fund",
        "short": "Asia Equity", "ccy": "PHP (unhedged)", "region": "ASIA",
        "target": "Target fund: JPMorgan Asia Equity Dividend Fund (Asia Pacific ex-Japan). "
                  "Feeder launched 08 Dec 2016.",
        "target_verified": True,
        # RAISED 0.80 -> 1.55 on 2026-09-09. The 0.80% carried since launch was an
        # unanchored guess. J.P. Morgan publishes a MANAGEMENT FEE of 1.50% p.a. for
        # this fund, so the ongoing charge cannot be 0.80% - it is at least the
        # management fee. 1.55% = the published 1.50% plus ~0.05% operating costs.
        # Still an ESTIMATE, because the exact OCF for the share class ATRAM's feeder
        # buys is not published; but it is now anchored on a published figure.
        # CORRECTED 2026-09-25: this said the estimate "errs HIGH". It cannot know
        # that. The target is a HONG KONG unit trust (HK ISINs, JPMorgan Funds (Asia)
        # Ltd), and HK unit trusts typically add trustee and administration costs to
        # the management fee, so the true OCF is more likely ABOVE 1.55% than below.
        # COMPONENTS AS DATA (2026-10-15 review): the note quoted 1.17% and 0.01%
        # that existed nowhere else, so the audit could not tie them to the fee.
        # The note is now built from these parts, and a check requires them to sum
        # to fee_feeder.
        "fee_feeder": 1.18, "fee_target": 1.55,
        "fee_parts": [["trustee", 1.17], ["auditor", 0.01]],
        "fee_note": "{parts} (verified KIIDS; ATRAM's fund page now shows a higher trust fee, one source - see the "
                    "fund's target check) + ~1.55% estimated target-fund OCF "
                    "(ESTIMATE, anchored on JPMAM's published 1.50% management fee for "
                    "this Hong Kong unit trust; exact share-class OCF not published, and "
                    "trustee/admin costs may put it higher)",
        "gross_usd": round(MACRO["ltcma_em_eq"] + MACRO["asia_rerating"] - MACRO["asia_div_drag"], 2),
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} EM equity {MACRO['ltcma_em_eq']}% (was {MACRO['ltcma_em_eq_prev']}%) + ~{MACRO['asia_rerating']}% "
                       f"re-rating from a {MACRO['asia_fwd_pe']}x forward multiple against ~{MACRO['asia_eps_2026']}%/~{MACRO['asia_eps_2027']}% EPS growth, less "
                       f"~{MACRO['asia_div_drag']}% for the dividend tilt's lower growth capture."),
        # ASSUMPTION, not a published figure: Asia Pacific ex-Japan vol at ~1.05x
        # the S&P, times ~0.92 for the dividend tilt's lower beta. Neither leg is
        # sourced to a manager document, and CLAIMS.md records it as an estimate.
        # Unlike the covered-call factor next door, no published pair was found to
        # anchor it. (Reviewed 2026-09-13.)
        "vol_beta": ASIA_SP_BETA * 0.92, "fx_exposed": True,
        "macro_tilt": {"rates": -0.05, "energy": -0.20},
        "asia_rerating_share": 1.0,     # the whole fund carries the re-rating credit
        "dd_k_adj": +0.05, "cash_like": False,
        "dd_k_why": "Above 1.65: Asian equity drawdowns carry more crash kurtosis and liquidity gapping than a developed-market index.",
    },
    {
        "id": "ATRGTEC", "name": "ATRAM Global Technology Feeder Fund",
        "short": "Global Technology", "ccy": "PHP (unhedged)", "region": "GLOBAL_TECH",
        "target": "Target fund: Fidelity Funds - Global Technology Fund. Benchmark: "
                  "MSCI ACWI Information Technology. Target-fund 5y annualised: 15.20% "
                  "(W GBP class, to 20 Aug 2026).",
        "target_verified": True,
        # PROMOTED from a 0.95% estimate to Fidelity's PUBLISHED 1.04% OCF for the
        # W-Acc-GBP class (AMC 0.80% + operating costs), the same class this model
        # already cites for the fund's realised 5-year return. (Verified 2026-09-09.)
        # FEEDER FEE RAISED 1.15% -> 1.50% FROM 14 SEP 2026 (A unit class), with five
        # other ATRAM feeders at 1.20% -> 1.50%, under an amended Declaration of
        # Trust; ATRAM's fund page now lists 1.50%. This model carried 1.15% for a
        # month after the change. Caught 2026-10-15. Asia Equity Opportunity is not
        # on the list; Nasdaq Equity Income was already at 1.50%.
        "fee_feeder": 1.50, "fee_target": 1.04,
        "fee_feeder_prev": 1.15, "fee_feeder_from": "2026-09-14",
        "target_amc": 0.80,   # Fidelity's annual management charge inside the 1.04% OCF
        "fee_note": "1.50% ATRAM trust fee from 14 Sep 2026, up from 1.15% (published) "
                    "+ 1.04% target-fund OCF (PUBLISHED by Fidelity for the W-Acc-GBP "
                    "and Y-Acc-USD classes, AMC {amc:.2f}%)",
        "gross_usd": round(MACRO["ltcma_us_eq"] + MACRO["tech_growth_premium"] - MACRO["tech_derating"], 2),
        "gross_note": (f"US large cap {MACRO['ltcma_us_eq']}% (JPM LTCMA {MACRO['ltcma_edition']}; was {MACRO['ltcma_us_eq_prev']}%) + {MACRO['tech_growth_premium']}% "
                       f"tech earnings-growth premium - {MACRO['tech_derating']}% multiple de-rating drag. "
                       f"Deliberately well BELOW the target fund's realised 15.20% 5y, which was earned "
                       f"inside an AI capex boom and is not a forecast."),
        # ASSUMPTION: concentrated global tech at ~1.30x the S&P. Cross-check
        # rather than confirmation - Fidelity publishes a 3-year annualised
        # volatility of 17.23% for this fund (USD I Acc, Jun 2026), which implies
        # a ~1.30 beta only if S&P REALISED vol over that window was ~13.3%. That
        # is plausible but unverified here, and the two are not the same quantity:
        # this beta is applied to FORWARD implied vol, not trailing realised.
        # Recorded as an estimate. (Reviewed 2026-09-13.)
        "vol_beta": TECH_SP_BETA, "fx_exposed": True,
        "macro_tilt": {"rates": -0.40, "energy": -0.15},
        "dd_k_adj": +0.15, "cash_like": False,
        "dd_k_why": "Well above 1.65: concentrated long-duration growth has the fattest left tail on the sheet - the 2022 de-rating took the sector far past what 1.65 sigma predicts.",
    },
]

for _f in FUNDS:
    if "fee_parts" in _f:
        _f["fee_note"] = _f["fee_note"].replace("{parts}", " + ".join(
            f"{v:.2f}% {k}" for k, v in _f["fee_parts"]))
    if "target_amc" in _f:
        _f["fee_note"] = _f["fee_note"].format(amc=_f["target_amc"])

# MSCI ACWI IT regional decomposition, used to score the Global Tech sleeve
ACWI_IT_MIX = {"US": 0.72, "ASIA": 0.16, "EUROPE": 0.12}
# The Global Dividend sleeve, DERIVED 2026-10-21 from the
# target fund's country weights. It was an ESTIMATE of US 50 / Europe 38 / Asia 12;
# the fund's 30 Sep 2026 factsheet has Germany 11.2, France 9.6, Switzerland 8.9,
# Japan 7.4, Spain 5.9, Taiwan 4.0, Netherlands 3.1, South Korea 1.8. Its US and UK
# weights are not in the text reachable here; they are taken from an older listing
# of the same fund (DFO: US 21.16, UK 13.31; the UK OEIC sister, 6 Oct: 21.7 / 14.1).
# The mix is the identified 86.4% renormalised; Japan joins Asia, as in the ACWI IT
# mix above.
GDIV_GEO = {"US": [("USA", 21.16)],
            "EUROPE": [("Germany", 11.2), ("France", 9.6), ("Switzerland", 8.9),
                       ("Spain", 5.9), ("Netherlands", 3.1), ("UK", 13.31)],
            "ASIA": [("Japan", 7.4), ("Taiwan", 4.0), ("South Korea", 1.8)]}
_GG = {r: sum(v for _, v in xs) for r, xs in GDIV_GEO.items()}
GDIV_MIX = {"US": round(_GG["US"] / sum(_GG.values()), 3),
            "EUROPE": round(_GG["EUROPE"] / sum(_GG.values()), 3)}
GDIV_MIX["ASIA"] = round(1 - GDIV_MIX["US"] - GDIV_MIX["EUROPE"], 3)
# The six funds added 2026-10-22. ESTIMATES: each target's benchmark split by region,
# rounded (MSCI ACWI Health Care is roughly two-thirds US; listed infrastructure about
# half; a thematic or consumer global fund about three-fifths), not the funds' own
# published country weights, which were not reachable for these six. Japan joins
# Asia, as in the two mixes above. Recorded in CLAIMS.md as estimates.
REGION_MIX = {
    "GLOBAL_TECH": ACWI_IT_MIX, "GLOBAL_DIV": GDIV_MIX,
    "GLOBAL_HC": {"US": 0.66, "EUROPE": 0.25, "ASIA": 0.09},
    "GLOBAL_INFRA": {"US": 0.50, "EUROPE": 0.33, "ASIA": 0.17},
    "GLOBAL_EQ_OPP": {"US": 0.60, "EUROPE": 0.15, "ASIA": 0.25},
    "GLOBAL_CONS": {"US": 0.62, "EUROPE": 0.13, "ASIA": 0.25},
    "GLOBAL_ALLOC": {"US": 0.60, "EUROPE": 0.20, "ASIA": 0.20},
}

REGIONAL_TILT_PER_PT = 0.675    # % of net CAGR per point of 1-5 macro score above neutral
NEUTRAL = NEUTRAL_5             # 0.675 per 1-5 point (0.30 per point of the 1-10 scale retired in v119, x 9/4)

# ---- The Monetary and Geopolitics drivers, TRANSMITTED -----------------------
# Until 2026-09-23 they were not. Each fund's rates and energy tilt was a typed
# constant, and the Monetary and Geopolitics drivers - scored separately, above -
# fed only the headline gauge, which itself feeds nothing. Since launch the
# Monetary driver had moved 4.0 -> 3.5 -> 2.5 -> 2.25 and Geopolitics 2.5 -> 1.5
# -> 1.0 -> 1.5 -> 1.25 -> 1.5 (on the 1-10 scale of the day), and Global Tech's rates tilt stayed at -0.40 and
# its energy tilt at -0.15 through every one of those moves. The page said the
# optimiser was built from the macro drivers; it was built from constants that
# happened to have been written the same day the drivers first were.
#
# They are transmitted now the same way the volatility ramp is: signal times a
# structural sensitivity. The typed per-fund values in FUNDS are kept, and
# RE-READ as what they always implicitly were - each fund's tilt at the driver
# readings in force when they were written (commit 918c280, 2 Sep: Monetary 4.0,
# Geopolitics 2.5). Calibrating there states the ORIGINAL judgment rather than
# making a new one; the tilt today is what that judgment implies at today's
# readings. Linear in distance from neutral (3 on 1-5; 5.5 on the 1-10 scale of 2 Sep), the minimal assumption.
# The recommended allocation does not change - it was checked before this went
# in - but every fund's forecast does, and every future driver move now reaches
# the returns and the optimiser, which is what the page has always claimed.
#
# READ ACROSS THE HORIZONS (since 2026-10-26). Until v67 the tilt took each driver's
# current reading as though it held for all ten years, while the regional and
# volatility channels already averaged their horizons. A Monetary reading of 1.44 that
# is expected to average 2.11 over three years and 2.78 over the next two does not drag
# a ten-year return as one held for the decade would. The reading is the driver's path averaged over the ten
# years with the HZ_W weights (DRIVER_BLEND); the 10-year view alone (Portfolio A's
# column) reads the 10-year point, which is neutral, so it carries no rates or energy
# tilt.
# v119: the 2 Sep readings on 1-5, as the page published them that day (4.0 and 2.5 on the 1-10
# scale then in use, by the fixed map).
TILT_CAL = {"monetary": 2.33, "geopolitics": 1.67,
            "date": "2026-09-02", "commit": "918c280"}
MON_BLEND = DRIVER_BLEND["Monetary policy & liquidity"]
GEO_BLEND = DRIVER_BLEND["Geopolitics & energy"]
assert TILT_CAL["monetary"] != DRIVER_NEUTRAL and TILT_CAL["geopolitics"] != DRIVER_NEUTRAL, \
    "a calibration reading at neutral carries no information about sensitivity"
def _drv_scale(reading, cal):
    return (reading - DRIVER_NEUTRAL) / (cal - DRIVER_NEUTRAL)
RATES_SCALE = _drv_scale(MON_BLEND, TILT_CAL["monetary"])
ENERGY_SCALE = _drv_scale(GEO_BLEND, TILT_CAL["geopolitics"])
RATES_SCALE_10Y = _drv_scale(DRIVER_PATH["Monetary policy & liquidity"][HZ_LABEL], TILT_CAL["monetary"]) + 0.0
ENERGY_SCALE_10Y = _drv_scale(DRIVER_PATH["Geopolitics & energy"][HZ_LABEL], TILT_CAL["geopolitics"]) + 0.0

def regional_score(region_key, h="blend"):
    """The fund's regional score: the horizon blend, or one horizon's score."""
    if region_key in REGION_MIX:
        return sum(REGIONS[r][h] * w for r, w in REGION_MIX[region_key].items())
    return REGIONS[region_key][h]

# ---- Per-fund return, volatility and drawdown -------------------------------

DD_K = 1.65      # calibrated: 1.65*sigma - 0.5*mu reproduces the observed median
DD_MU = 0.50     # rolling-5y max drawdown of the S&P 500 (~-20%) and NDX (~-33%)
# The two anchors as data: (sigma, mu, median rolling-5y max drawdown), all in %.
# Typed into the page until 2026-10-17 and never checked; a check below now
# requires DD_K and DD_MU to reproduce both within half a point.
DD_CALIB = {"S&P 500": (15.5, 11.0, 20.0), "Nasdaq-100": (24.0, 13.0, 33.0)}
MM_SHOCK_BP, MM_DURATION_Y = 100, 0.5   # the cash sleeve's rate-shock floor

# Expected maximum drawdown is NOT horizon-invariant: a longer window gives the
# path more time to find its worst peak-to-trough, so the same fund carries a
# deeper expected drawdown over 10 years than over 5. The calibration anchors
# above are rolling-FIVE-year medians, so lengthening the mandate cannot just
# relabel them.
#
# For a diffusion, expected maximum drawdown scales with sigma*sqrt(T), so the
# whole calibrated quantity scales by sqrt(T / T_calib). At a 10-year horizon
# that is sqrt(2) = 1.414, which turns the S&P anchor into ~-28% and the NDX
# anchor into ~-47% - both plausible for rolling 10-year windows, and both
# DERIVED from the 5-year calibration rather than re-fitted by eye to numbers
# this model has not verified at a primary source.
#
# The drift term scales with the same factor because it is an annualised rate
# offsetting the same window; scaling only the volatility term would quietly
# assume drift stops helping as the horizon lengthens.
DD_HORIZON_SCALAR = math.sqrt(HORIZON_Y / DD_CALIB_Y)

def combine_fx(sig_asset):
    """Total PHP-denominated vol for an unhedged USD asset."""
    return math.sqrt(sig_asset**2 + FX_VOL**2 + 2 * FX_CORR * sig_asset * FX_VOL)

# THE VALUATION CHANNEL (v107, owner 2026-11-16: "Update portfolio B and D based on 1, 3, 5, 10yrs
# macroeconomics sentiments, market trends and market valuations"). The valuation driver's own
# path, on 1-5, read over the ten years as years 1, 2-3, 4-5 and 6-10 (10 / 20 / 20 / 50, the
# share of the ten each covers - the 3-year view's 30% split into year 1 and years 2-3), at the
# regional rankings' rate per point, on a fund's equity share; cash carries none. Years 6-10 are
# neutral, because the J.P. Morgan base returns already price today's multiples - so the
# 10-year view (Portfolio A's) carries no valuation tilt and nothing is counted twice.
VAL_DRIVER = "Valuation support"
VAL_SPAN_W = {"1Y": 0.1, "3Y": 0.2, "5Y": 0.2, HZ_LABEL: 0.5}
VAL_PATH_5 = {"1Y": DRIVER_Y1[VAL_DRIVER][0], "3Y": rnd(DRIVER_Y23[VAL_DRIVER]),
              "5Y": DRIVER_PATH[VAL_DRIVER]["5Y"], HZ_LABEL: DRIVER_NEUTRAL}
VAL_BLEND_5 = round(sum(w * VAL_PATH_5[h] for h, w in VAL_SPAN_W.items()), 4)
VAL_TILT_PER_PT = REGIONAL_TILT_PER_PT

def build_fund(f):
    fee = f["fee_feeder"] + f["fee_target"]
    if f["fx_exposed"]:
        gross_php = f["gross_usd"] + FX_DRIFT
    else:
        gross_php = f["gross_local"]
    base_net = gross_php - fee

    sig_asset = f["vol_beta"] * SP_VOL_LT
    sig = sig_asset if not f["fx_exposed"] else combine_fx(sig_asset)

    # macro overlay
    t = f["macro_tilt"]
    rs = regional_score(f["region"])
    # Every component rounded to the 2dp it is PUBLISHED at, and the total built
    # from those, so the transmission table's column adds up on the page.
    # A MULTI-ASSET FUND'S equity share carries the regional and trend tilts, which
    # score equity markets; its bond leg carries the rates and energy tilts with the
    # rest of the fund (2026-10-22). 1.0 for every equity fund, which leaves them
    # exactly as before.
    share = f.get("equity_share", 1.0)
    reg_tilt = rnd((rs - NEUTRAL) * REGIONAL_TILT_PER_PT * share if share != 1.0
                   else (rs - NEUTRAL) * REGIONAL_TILT_PER_PT)
    vshare = 0.0 if f["cash_like"] else share
    val_tilt = rnd((VAL_BLEND_5 - NEUTRAL) * VAL_TILT_PER_PT * vshare) + 0.0   # market valuation, years 1-5
    rates_tilt = rnd(t["rates"] * RATES_SCALE)     # derived from the Monetary driver
    energy_tilt = rnd(t["energy"] * ENERGY_SCALE)  # derived from Geopolitics & energy
    # The market whose 1/3/5-year trend the fund carries: its own by default, or another
    # fund's (a multi-asset fund's equity market); None where no series was sourced.
    mkt = f.get("trend_market", f["id"])
    trend_tilt = (rnd(TREND[mkt]["tilt"] * share) + 0.0 if mkt in TREND and share != 1.0
                  else TREND[mkt]["tilt"] if mkt in TREND else 0.0)   # 1/3/5-year market trend
    tilt_total = rnd(reg_tilt + rates_tilt + energy_tilt + trend_tilt + val_tilt)
    macro_net = base_net + tilt_total
    # THE 10-YEAR VIEW ALONE (2026-10-26), Portfolio A's column: the same channels read
    # at the 10-year horizon only - the regional score's 10-year anchor, the drivers' 10-year
    # readings, the trend's neutral anchor and valuation's (neutral: the base prices it).
    rs10 = regional_score(f["region"], HZ_LABEL)
    reg10 = rnd((rs10 - NEUTRAL) * REGIONAL_TILT_PER_PT * share if share != 1.0
                else (rs10 - NEUTRAL) * REGIONAL_TILT_PER_PT) + 0.0
    val10 = rnd((VAL_PATH_5[HZ_LABEL] - NEUTRAL) * VAL_TILT_PER_PT * vshare) + 0.0
    rates10 = rnd(t["rates"] * RATES_SCALE_10Y) + 0.0
    energy10 = rnd(t["energy"] * ENERGY_SCALE_10Y) + 0.0
    tilt10 = rnd(reg10 + rates10 + energy10 + val10)
    net10 = base_net + tilt10

    k = DD_K + f["dd_k_adj"]
    def dd(mu):
        raw = (k * sig - DD_MU * mu) * DD_HORIZON_SCALAR
        if f["cash_like"]:
            # Money market: bounded by a MM_SHOCK_BP parallel shock on ~MM_DURATION_Y
            # less one year of carry - it cannot behave like an equity fund. This
            # floor is NOT horizon-scaled: a rate shock on a half-year duration
            # book is the same size whether you hold it 5 years or 10.
            return max(0.5, min(raw, 0.9))
        return max(raw, 0.0)

    return {
        **{q: f[q] for q in ("id", "name", "short", "ccy", "region", "target",
                             "target_verified", "fee_note", "gross_note")},
        # The code the page prints. It is the id unless the id is only this model's
        # label - ATRLTPB has no ATRAM code confirmed, so its slide shows Bloomberg's.
        "code": f.get("code", f["id"]),
        "fee_feeder": f["fee_feeder"], "fee_target": f["fee_target"],
        "fee_feeder_prev": f.get("fee_feeder_prev"), "fee_feeder_from": f.get("fee_feeder_from"),
        "fee_parts": f.get("fee_parts"), "target_amc": f.get("target_amc"),
        "fee_total": round(fee, 2),
        "gross_php": round(gross_php, 2),
        "fx_drift": FX_DRIFT if f["fx_exposed"] else 0.0,
        "net_base": round(base_net, 2),
        "regional_score": round(rs, 2),
        "tilt_regional": round(reg_tilt, 2),
        "tilt_rates": rates_tilt, "tilt_energy": energy_tilt, "tilt_valuation": val_tilt,
        "tilt_trend": trend_tilt,
        "equity_share": share, "trend_market": mkt if mkt in TREND else None,
        # the regional mix the score is read from (None for a single-region fund), so the
        # independent audit re-derives the score instead of trusting it
        "region_mix": REGION_MIX.get(f["region"]),
        "asia_rerating_share": f.get("asia_rerating_share", 0.0),
        "role": f.get("role"), "exposure": f.get("exposure"),
        "tilt_rates_cal": t["rates"], "tilt_energy_cal": t["energy"],
        "tilt_total": round(tilt_total, 2),
        "net_macro": round(macro_net, 2),
        "regional_score_10y": round(rs10, 2), "tilt_regional_10y": reg10,
        "tilt_rates_10y": rates10, "tilt_energy_10y": energy10, "tilt_valuation_10y": val10,
        "tilt_total_10y": round(tilt10, 2), "net_10y": round(net10, 2),
        "vol": round(sig, 2), "vol_beta": f["vol_beta"],
        "dd_k": round(k, 2), "dd_k_why": f["dd_k_why"],
        "dd_base": round(-dd(base_net), 1),
        "dd_macro": round(-dd(macro_net), 1),
        "dd_10y": round(-dd(net10), 1),
        # THE TARGET FUND ITSELF (the ETF / SICAV each feeder buys): the same
        # exposure, in pesos, net of its OWN charge only - i.e. the sleeve's
        # return with the feeder's fee added back. Derived, not a separate
        # estimate; the gap to net_macro is exactly what the feeder layer costs.
        # None for the money market, whose "target" is its own mandate.
        "target_net_macro": None if f["cash_like"] else round(macro_net + f["fee_feeder"], 2),
        "target_dd_macro": None if f["cash_like"] else round(-dd(macro_net + f["fee_feeder"]), 1),
    }

F = [build_fund(f) for f in FUNDS]

# ---- The funds beyond the original four ----------------------------------------
# Global Dividend from the 21 Oct review of the ATRAM list, and six more from the
# owner's 22-fund list (2026-10-22). Every one is built by build_fund() - the same
# fees, FX drift, tilts and drawdown rule as the original four - so A and B are
# measured on one basis. The Long Term Peso Bond that sat beside Global Dividend was
# removed on 2026-10-21 at the owner's instruction.
ADD_FUNDS = [
    {
        "id": "ATRGLDV", "name": "ATRAM Global Dividend Feeder Fund",
        "short": "Global Dividend", "ccy": "PHP (unhedged)", "region": "GLOBAL_DIV",
        "target": "Target fund: Fidelity Funds - Global Dividend Fund.",
        "target_verified": True,
        "fee_feeder": MACRO["gdiv_trust_fee"], "fee_target": MACRO["gdiv_target_ocf"],
        "fee_note": (f"{MACRO['gdiv_trust_fee']:.2f}% ATRAM trust fee incl. distribution fee "
                     f"(PUBLISHED on ATRAM's fund page) + {MACRO['gdiv_target_ocf']:.2f}% target-fund OCF "
                     f"(PUBLISHED by Fidelity for the Y-Acc-USD class; the class the feeder "
                     f"holds is not published)"),
        "gross_usd": round(MACRO["ltcma_global_eq"] - MACRO["gdiv_div_drag"], 2),
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} global equity {MACRO['ltcma_global_eq']}% "
                       f"(was {MACRO['ltcma_global_eq_prev']}%) less ~{MACRO['gdiv_div_drag']}% for "
                       f"the dividend tilt's lower growth capture."),
        "vol_beta": 0.80, "fx_exposed": True,      # ASSUMPTION: quality-dividend equity at ~0.80x the S&P
        "macro_tilt": {"rates": -0.08, "energy": 0.0},
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: a diversified dividend portfolio's left tail is the market's.",
    },
    # ---- THE SIX ADDED 2026-10-22, from the owner's 22-fund list ----
    # Each passed the list's fee standard (MACRO["list22_held_out"] has the eleven that
    # did not). Built by build_fund() like every other sleeve. What is ESTIMATED is
    # named in each note and in CLAIMS.md: the volatility betas, the rates and energy
    # sensitivities, the regional mixes and the drawdown-k adjustments are judgments on
    # the funds' mandates, as they were for Global Dividend. SECTOR AND THEME FUNDS CARRY
    # NO SECTOR PREMIUM: J.P. Morgan's LTCMA publishes regional assumptions, not sector
    # ones, so each is built on global equity and differs from the others through its
    # fees, volatility, correlations and macro tilts. (Global Technology's premium is
    # this model's own named input, kept as it was.)
    {
        "id": "ATRGHCP", "name": "ATRAM Global Health Care Feeder Fund",
        "short": "Global Health Care", "ccy": "PHP (unhedged)", "region": "GLOBAL_HC",
        "target": "Target fund: Fidelity Funds - Global Healthcare Fund (the feeder's KIID, "
                  "target information as of 27 Feb 2026). Benchmark: MSCI ACWI Health Care.",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 1.05,
        "fee_feeder_prev": 1.20, "fee_feeder_from": "2026-09-14",
        "fee_note": "1.50% ATRAM trust fee incl. distribution fee from 14 Sep 2026, up from 1.20% "
                    "(ATRAM's fund page and uitf.com.ph) + 1.05% target-fund TER (PUBLISHED on the "
                    f"feeder's fact sheet; Fidelity's I-Acc class shows {MACRO['ghcp_target_iacc_ter']:.2f}%)",
        "gross_usd": MACRO["ltcma_global_eq"],
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} global equity {MACRO['ltcma_global_eq']}%, "
                       f"with no sector premium: the LTCMA publishes regional, not sector, assumptions."),
        "vol_beta": HC_SP_BETA, "fx_exposed": True,       # ASSUMPTION: health care at ~0.85x the S&P
        "macro_tilt": {"rates": -0.05, "energy": 0.0},
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: a defensive sector, but a single-sector book; its left tail is taken as the market's.",
        "role": "Defensive equity — health care, two-thirds US",
        "exposure": ["Fidelity Funds — Global Healthcare Fund (Luxembourg SICAV)",
                     "Benchmark: MSCI ACWI Health Care",
                     "Pharmaceuticals, biotech, devices and insurers; largest holdings Eli Lilly and AbbVie (Aug 2026)"],
    },
    {
        "id": "M_GINF", "code": "code not confirmed", "name": "ATRAM Global Infra Equity Feeder Fund",
        "short": "Global Infra Equity", "ccy": "PHP (unhedged)", "region": "GLOBAL_INFRA",
        "target": "Target fund: HSBC Global Investment Funds - Global Infrastructure Equity "
                  "(since March 2025, replacing UBS (Lux) Infrastructure Equity).",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 0.80,
        "fee_feeder_prev": 1.20, "fee_feeder_from": "2026-09-14",
        "fee_note": "1.50% ATRAM trust fee from 14 Sep 2026, up from 1.20% (uitf.com.ph A PHP units; "
                    "the 14 Sep repricing) + 0.80% target-fund TER (PUBLISHED on the feeder's fact sheet; DISPUTED: no "
                    "HSBC class found charges it - see the fund's target check)",
        "gross_usd": MACRO["ltcma_global_eq"],
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} global equity {MACRO['ltcma_global_eq']}%, "
                       f"with no sector premium: the LTCMA publishes no listed-infrastructure line."),
        "vol_beta": 0.85, "fx_exposed": True,             # ASSUMPTION: listed infrastructure ~0.85x
        "macro_tilt": {"rates": -0.20, "energy": +0.05},  # bond-like; pipelines gain from energy
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: regulated, contracted cash flows; no fatter tail than the market's is claimed.",
        "role": "Real-asset equity — utilities, pipelines, towers",
        "exposure": ["HSBC GIF — Global Infrastructure Equity (Luxembourg SICAV)",
                     "Listed infrastructure: utilities, energy pipelines, transport, communications towers",
                     "Target since March 2025 (was UBS (Lux) Infrastructure Equity)"],
    },
    {
        "id": "M_GEO", "code": "14UF05P", "name": "ATRAM Global Equity Opportunity Feeder Fund",
        "short": "Global Equity Opportunity", "ccy": "PHP (unhedged)", "region": "GLOBAL_EQ_OPP",
        "target": "Target fund: Allianz Global Investors Fund - Allianz Thematica (since April 2021). "
                  "A thematic global equity fund.",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 1.00,
        "fee_feeder_prev": 1.20, "fee_feeder_from": "2026-09-14",
        "fee_note": "1.50% ATRAM trust fee from 14 Sep 2026, up from 1.20% (ATRAM's fund page, "
                    "uitf.com.ph PHP class) + 1.00% target-fund TER (PUBLISHED in the feeder's KIID, "
                    f"31 Mar 2026; Allianz's retail AT class lists {MACRO['geo_target_at_ter']:.2f}%)",
        "gross_usd": MACRO["ltcma_global_eq"],
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} global equity {MACRO['ltcma_global_eq']}%, "
                       f"with no theme premium."),
        "vol_beta": ACWI_SP_BETA * 1.15, "fx_exposed": True,   # ASSUMPTION: thematic, ~1.15x the market
        "macro_tilt": {"rates": -0.20, "energy": -0.10},
        "dd_k_adj": +0.05, "cash_like": False,
        "dd_k_why": "A little above 1.65: thematic growth with a mid-cap tilt gaps further than the broad market.",
        "role": "Thematic global equity — long-run themes",
        "exposure": ["Allianz Global Investors Fund — Allianz Thematica (Luxembourg SICAV)",
                     "Global equities picked by structural theme",
                     "Target since April 2021 (was Fidelity Global Thematic Opportunities)"],
    },
    {
        "id": "M_GCT", "code": "20UF19P", "name": "ATRAM Global Consumer Trends Feeder Fund",
        "short": "Global Consumer Trends", "ccy": "PHP (unhedged)", "region": "GLOBAL_CONS",
        "target": "Target fund: Invesco Global Consumer Trends Fund.",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 0.97,
        "fee_feeder_prev": 1.20, "fee_feeder_from": "2026-09-14",
        "fee_note": "1.50% ATRAM trust fee from 14 Sep 2026, up from 1.20% (ATRAM's fund page) + "
                    "0.97% target-fund TER (PUBLISHED in the feeder's later KIID; an earlier one had 1.04%)",
        "gross_usd": MACRO["ltcma_global_eq"],
        "gross_note": (f"JPM LTCMA {MACRO['ltcma_edition']} global equity {MACRO['ltcma_global_eq']}%, "
                       f"with no sector premium."),
        "vol_beta": 1.75, "fx_exposed": True,             # ASSUMPTION: concentrated consumer growth
        "macro_tilt": {"rates": -0.25, "energy": -0.15},
        "dd_k_adj": +0.15, "cash_like": False,
        "dd_k_why": "Well above 1.65: a concentrated consumer-growth book; its 2022 fall ran far past what 1.65 sigma predicts.",
        "role": "Consumer growth — the most volatile fund here",
        "exposure": ["Invesco Global Consumer Trends Fund (Luxembourg SICAV)",
                     "Consumer discretionary, e-commerce and leisure, global",
                     "Concentrated growth book"],
    },
    {
        "id": "ATRAMIP", "name": "ATRAM Asian Multi-Asset Income Feeder Fund",
        "short": "Asian Multi-Asset Income", "ccy": "PHP (unhedged)", "region": "ASIA",
        "target": "Target fund: Schroder Asian Asset Income Fund (named at launch, Sep 2022). "
                  "Benchmark: 50% MSCI AC Asia Pacific ex Japan + 50% Bloomberg EM Asia.",
        "target_verified": True,
        "fee_feeder": 1.50, "fee_target": 1.54,
        "fee_note": "1.50% ATRAM trust fee incl. distribution fee (ATRAM's fund page; DragonFi) + "
                    "~1.54% target-fund charge (ESTIMATE: Schroders' published class A figure, Mar 2025; "
                    "the class the feeder holds is not published). DISPUTED: the October 2025 KIID and "
                    f"uitf.com.ph list a {MACRO['amip_trust_alt']:.2f}% trust fee; at it, A would hold "
                    f"{MACRO['amip_w_a_alt']}% of this fund and B {MACRO['amip_w_b_alt']}%",
        # Half the page's Asia equity sleeve, half Asian credit. No 2027 LTCMA figure for
        # Asian credit was found, so US investment grade stands in for it.
        "gross_usd": round(0.5 * (MACRO["ltcma_em_eq"] + MACRO["asia_rerating"] - MACRO["asia_div_drag"])
                           + 0.5 * MACRO["ltcma_us_ig"], 2),
        "gross_note": (f"Half equity, half bonds, as its benchmark: the Asia equity build (JPM LTCMA "
                       f"{MACRO['ltcma_edition']} EM equity {MACRO['ltcma_em_eq']}% + {MACRO['asia_rerating']}% re-rating "
                       f"- {MACRO['asia_div_drag']}% dividend drag) and {MACRO['ltcma_us_ig']}% for Asian credit "
                       f"(the LTCMA's US investment-grade figure, a proxy)."),
        "vol_beta": 0.48, "fx_exposed": True,             # ASSUMPTION: a 50/50 Asian book
        "macro_tilt": {"rates": -0.10, "energy": -0.15},  # Asia imports its oil
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: the bond half damps the Asian equity tail.",
        "equity_share": 0.5, "trend_market": "ATRASEQ", "asia_rerating_share": 0.5,
        "role": "Asian income — half equity, half credit",
        "exposure": ["Schroder Asian Asset Income Fund (Hong Kong unit trust)",
                     "Asia Pacific ex-Japan dividend equities and Asian USD credit, about half each",
                     "Benchmark 50% MSCI AC Asia Pacific ex Japan / 50% Bloomberg EM Asia"],
    },
    {
        "id": "M_GALL", "code": "14UF06", "name": "ATRAM Global Allocation Feeder Fund",
        "short": "Global Allocation", "ccy": "PHP (unhedged)", "region": "GLOBAL_ALLOC",
        "target": "Target fund: BlackRock Global Funds - Global Allocation Fund (A2 USD).",
        "target_verified": True,
        # CORRECTED 1.20 -> 1.50 (v98, 2026-11-10): ATRAM's own fund page shows 1.50% p.a. (incl.
        # distribution fee), as do DragonFi and uitf.com.ph's A PHP class; the 1.20% carried came
        # from an older fact sheet and two listings that have not been updated. The date of the
        # change is not published; it was not among the six funds repriced on 14 Sep.
        "fee_feeder": 1.50, "fee_target": 1.13,
        "fee_feeder_prev": 1.20,
        "fee_note": "1.50% ATRAM trust fee incl. distribution fee (ATRAM's fund page; DragonFi; uitf.com.ph's "
                    "A PHP class), corrected from the 1.20% of an older fact sheet and two stale listings + "
                    "1.13% target-fund TER (PUBLISHED on the feeder's fact sheet; the A2 USD class this record "
                    f"names is {MACRO['gall_a2_ocf']}% at BlackRock - see the fund's target check)",
        "gross_usd": round(0.6 * MACRO["ltcma_global_eq"] + 0.4 * MACRO["ltcma_global_agg"], 2),
        "gross_note": (f"Three-fifths global equity ({MACRO['ltcma_global_eq']}%) and two-fifths global "
                       f"bonds ({MACRO['ltcma_global_agg']}%, JPM LTCMA {MACRO['ltcma_edition']} global aggregate)."),
        "vol_beta": 0.55, "fx_exposed": True,             # ASSUMPTION: a 60/40 global book
        "macro_tilt": {"rates": -0.10, "energy": -0.05},
        "dd_k_adj": 0.0, "cash_like": False,
        "dd_k_why": "At the 1.65 anchor: a balanced book; its bond share is already in its volatility.",
        "equity_share": 0.6, "trend_market": "M_GEO",
        "role": "Balanced — global stocks and bonds, managed",
        "exposure": ["BlackRock Global Funds — Global Allocation Fund (Luxembourg SICAV)",
                     "About 60% global equities, 40% bonds and cash, moved by the manager"],
        # v147: "The most diversified single fund on the list" retired - a typed superlative nothing measures
    },
]
F_ADD = [build_fund(f) for f in ADD_FUNDS]
_ADD_IX = {f["id"]: i for i, f in enumerate(ADD_FUNDS)}

# ---- Target-fund checks (v93) ------------------------------------------------
# THE TARGET FUND IS CHECKED, NOT ONLY ITS CHARGE. Each feeder's target, share class, charge,
# benchmark, holdings and events, as found at this review. The managers' own sites (J.P. Morgan,
# Fidelity, HSBC, Allianz, Invesco, Schroders, BlackRock) and atram.com.ph / uitf.com.ph are
# blocked to the review, so every line rests on search results; a charge is "confirmed" only
# where two sources give the class's own figure and it is the one carried. The feeders' 1-year
# returns sit on the blocked sites: one was found (Global Dividend), and no target's, so the
# feeder-versus-target gap test could not run for any fund.
_GA = lambda k, i: MACRO[k][i]

# ---- Correlation matrix -----------------------------------------------------
# Order: ATRPHMM, ATRQIAP, ATRASEQ, ATRGTEC
CORR = [
    [1.00, 0.00, 0.00, 0.00],
    [0.00, 1.00, 0.66, 0.88],
    [0.00, 0.66, 1.00, 0.74],
    [0.00, 0.88, 0.74, 1.00],
]
CORR_NOTE = ("Money market is treated as uncorrelated to the equity sleeves. "
             "Nasdaq Equity Income / Global Technology at 0.88 is the binding "
             "constraint - both are US mega-cap-tech engines, so holding both "
             "at size buys far less diversification than it appears to.")

# The typed five-fund block: the four-fund matrix above unchanged, plus Global Dividend,
# whose pairs came from the 21 Oct review's factor model (its fit reproduces the 0.88 /
# 0.66 / 0.74 above). Order: MM, Nasdaq Income, Asia, Tech, Global Dividend.
CORR_5 = [r + [x] for r, x in zip(CORR, (0.00, 0.61, 0.59, 0.69))] + [
    [0.00, 0.61, 0.59, 0.69, 1.00],
]

# THE FACTOR MODEL BEHIND EVERY PAIR OUTSIDE THAT BLOCK (2026-10-22). Eleven funds make
# 55 pairs; typing them would be 55 numbers nobody could check. They come instead from
# the 21 Oct review's factor model, whose fit reproduces the typed block above to two
# decimals (a check below holds it to that): each fund's USD return loads on six factors
# - G global equity, GW growth, EM emerging markets, CY cyclicals and commodities, RG
# global rates (duration), RP peso rates - plus its own idiosyncratic part, so that its
# volatility is exactly the one build_fund() gives it; every unhedged fund then carries
# the same peso coupling (FX_CORR with its own return) that combine_fx() applies. The
# loadings are ESTIMATES, recorded in CLAIMS.md. The typed block is kept as published.
FACTORS = ("G", "GW", "EM", "CY", "RG", "RP")
FACTOR_LOADINGS = {
    "ATRPHMM": {"RP": 0.2},
    "ATRQIAP": {"G": 12.0, "GW": 7.5, "RG": 3.0},
    "ATRASEQ": {"G": 12.9, "GW": 6.1, "EM": 11.3, "CY": 3.0, "RG": 1.0},
    "ATRGTEC": {"G": 21.7, "GW": 11.9, "RG": 5.0},
    "ATRGLDV": {"G": 13.5, "GW": -2.0, "CY": 4.0, "RG": 2.0},
    "ATRGHCP": {"G": 12.0, "RG": 3.0},
    "M_GINF": {"G": 11.0, "CY": 3.0, "RG": 6.0},
    "M_GEO": {"G": 18.0, "GW": 7.0, "CY": 3.0, "RG": 3.0},
    "M_GCT": {"G": 19.0, "GW": 13.0, "CY": 6.0, "RG": 4.0},
    "ATRAMIP": {"G": 5.5, "EM": 4.5, "RG": 2.5},
    "M_GALL": {"G": 9.0, "GW": 1.5, "RG": 3.0},
}

# THE LOADINGS ARE IN VOLATILITY POINTS AT THE FIT'S VOL LEVEL (v117). They were fitted on 21-22 Oct, when the
# curve's 10-year implied vol was 19.42 (the 20 Oct strip), and each fund's own vol is vol_beta x SP_VOL_LT - so
# when the v117 re-quote moved SP_VOL_LT to the 19 Nov strip's, the factor parts stayed put while every fund's
# total vol rose, the idiosyncratic shares grew and every pair outside the typed block fell: the check that the
# fit reproduces the block failed. A correlation is not a function of the vol level the strip happens to
# price, so the loadings scale with it, and the fit's correlations hold at any level.
FACTOR_FIT_VOL_LT = 19.42

def factor_corr(specs):
    """Peso-terms correlations from the factor model, for the specs given."""
    rows = []
    for f in specs:
        s = f["vol_beta"] * SP_VOL_LT                      # the asset's own volatility
        L = [FACTOR_LOADINGS[f["id"]].get(k, 0.0) * SP_VOL_LT / FACTOR_FIT_VOL_LT for k in FACTORS]
        sq = sum(x * x for x in L)
        if sq > s * s:                                     # factors may not exceed the total
            k_ = math.sqrt((s * s - 1e-6) / sq); L = [x * k_ for x in L]; sq = s * s - 1e-6
        u = 1.0 if f["fx_exposed"] else 0.0
        rows.append((L, s * s - sq, u, FX_CORR * FX_VOL * s * u))
    n = len(rows)
    cov = [[sum(a * b for a, b in zip(rows[i][0], rows[j][0])) + (rows[i][1] if i == j else 0.0)
            + rows[j][2] * rows[i][3] + rows[i][2] * rows[j][3] + rows[i][2] * rows[j][2] * FX_VOL ** 2
            for j in range(n)] for i in range(n)]
    sd = [math.sqrt(cov[i][i]) for i in range(n)]
    return [[cov[i][j] / (sd[i] * sd[j]) for j in range(n)] for i in range(n)]

_ALL_SPECS = FUNDS + ADD_FUNDS
_FC = factor_corr(_ALL_SPECS)
_NU = len(_ALL_SPECS)
# Published at two decimals, like the typed block; the typed block wins inside itself.
CORR_U = [[(CORR_5[i][j] if i < 5 and j < 5 else (1.0 if i == j else round(_FC[i][j], 2)))
           for j in range(_NU)] for i in range(_NU)]
# BOUND to the matrix: the ranges are read from it, never typed.
_IDX = {f["id"]: i for i, f in enumerate(_ALL_SPECS)}
_GDIV_EQ = CORR_U[_IDX["ATRGLDV"]][1:4]
_ADD_EQ = [CORR_U[i][j] for i in range(5, _NU) for j in range(1, _NU) if j != i]
CORR_U_NOTE = (f"Global Dividend moves with the other equity sleeves "
               f"({min(_GDIV_EQ):.2f}-{max(_GDIV_EQ):.2f}): a different style of equity, "
               f"not a hedge. The six added from the 22-fund list run "
               f"{min(_ADD_EQ):.2f}-{max(_ADD_EQ):.2f} with the other funds, from a factor model "
               f"fitted to the original block. With the peso bond funds removed, the money "
               f"market is the only sleeve that does not fall with equities.")

# Every portfolio function takes an optional UNIVERSE - (funds built, fund specs,
# correlation). The default is the four original funds, which the budget's reference
# baseline is measured on; every pick passes the eleven-fund UNIV.
def _univ(u):
    return u if u is not None else (F, FUNDS, CORR)

# EVERY PORTFOLIO SUM IS math.fsum (v88). The search's _measure() added its terms in a
# plain loop and port_ret() with the built-in sum(), which Python 3.12 made compensated:
# on 3.13 the two differ in the last bit, and at a value sitting on x.xx5 the printed
# figure flips - one step of the budget gauge printed CAGR 7.20 beside its own "best"
# 7.21, and the stress rows moved by 0.01 with the interpreter. fsum is exactly rounded,
# so every path, and every Python, gets the same number.
def port_vol(w, u=None):
    Fs, _, C = _univ(u)
    s = [w[i] * Fs[i]["vol"] for i in range(len(w))]
    return math.sqrt(math.fsum(s[i] * s[j] * C[i][j] for i in range(len(w)) for j in range(len(w))))

def port_ret(w, key, u=None):
    Fs, _, _ = _univ(u)
    return math.fsum(w[i] * Fs[i][key] for i in range(len(w)))

def port_k(w, u=None):
    """Weight-averaged drawdown coefficient, ex-cash (cash contributes no equity DD)."""
    _, FS, _ = _univ(u)
    eq = math.fsum(w[i] for i in range(len(w)) if not FS[i]["cash_like"])
    if eq <= 0:
        return DD_K
    return DD_K + math.fsum(w[i] * FS[i]["dd_k_adj"] for i in range(len(w))
                            if not FS[i]["cash_like"]) / eq

def port_dd(w, key, u=None):
    mu = port_ret(w, key, u)
    return -max((port_k(w, u) * port_vol(w, u) - DD_MU * mu) * DD_HORIZON_SCALAR, 0.0)

def summarise(w, key, u=None):
    r, v, d = port_ret(w, key, u), port_vol(w, u), port_dd(w, key, u)
    # The peso illustration is computed from the ROUNDED figures the page shows,
    # not the raw ones, so a reader who multiplies out the displayed CAGR gets
    # exactly the peso number printed beside it. Using the raw values instead
    # left a ~P235 gap that nobody could reconcile. (Audit 2026-09-03.)
    # Every published RATIO is built from the published (rounded) inputs for the
    # same reason: ret_per_dd used raw r and raw d while cagr and maxdd printed
    # rounded, so a reader dividing 7.33 by 28.9 got 0.254 against a printed
    # 0.253 - two of the four portfolios failed to reconcile. The 2026-09-03 fix
    # was applied to the peso figures and missed the ratios three lines above
    # them. (Audit 2026-09-10.)
    # The PUBLISHED drawdown is rebuilt from the published cagr and vol, not
    # rounded down from the raw one. The two agreed today - but only by luck of
    # where the numbers fell: the baseline under macro came out -29.0019 raw
    # against -29.0080 by the reader's route, 0.006pp from rounding to different
    # tenths. The page invites the reader to reproduce the drawdown from the k,
    # vol and CAGR printed beside it, so that route is the one that defines the
    # number. This is the same fix already applied to the peso figures (2026-09-03)
    # and the ratios (2026-09-10), and the scenario rows have always worked this
    # way; the headline rows were the last place the raw value still surfaced.
    # port_dd() itself is UNCHANGED and still raw - the optimiser's constraint must
    # test the true drawdown, not a display value.  (Audit 2026-09-20.)
    r_d, v_d = cagr2(w, [f[key] for f in _univ(u)[0]]), round(v, 2)
    d_d = round(-max((port_k(w, u) * v_d - DD_MU * r_d) * DD_HORIZON_SCALAR, 0.0), 1)
    return {
        "weights": [round(x * 100, 1) for x in w],
        "cagr": r_d, "vol": v_d, "maxdd": d_d,
        "ret_per_dd": round(r_d / abs(d_d), 3) if d_d else None,
        "sharpe_like": round((r_d - MACRO["ph_tbill_364"]) / v_d, 3),
        "terminal_1m": round(1_000_000 * (1 + r_d / 100) ** HORIZON_Y),
        # The drawdown applied to the OPENING peso value. Read it as "the worst
        # this is expected to look for money invested today", before any growth
        # cushion has been built - which is the number that matters to someone
        # deciding now. It is deliberately NOT the trough of the modelled path:
        # drawdown is defined peak-to-trough, and a drawdown arriving late in a
        # 10-year mandate starts from a peak well above P1,000,000. The page
        # used to label this "Value at expected trough", which asserted the
        # second reading while computing the first. (Audit 2026-09-10.)
        "worst_1m_from_open": round(1_000_000 * (1 + d_d / 100)),
    }

# ----------------------------------------------------------------------------
# 5b. STOCK-LEVEL LOOK-THROUGH
#     Published holdings of the target funds. Only what a manager actually
#     discloses goes here; where a target fund does not publish current
#     holdings, that is recorded as a gap rather than filled with a guess.
# ----------------------------------------------------------------------------

_GDIV_T3 = round(sum(v for _, v in GDIV_GEO["EUROPE"][:3]), 1)
_GDIV_US = round(GDIV_GEO["US"][0][1], 1)
LOOKTHROUGH = {
    "ATRPHMM": {
        "dp": 3,
        "kind": "instruments",
        # Dated by the AUCTION, not by AS_OF. The 2026-09-13 fix replaced a wrong
        # "2026-08" label with AS_OF on the theory that these were the live curve;
        # they were not refreshed again, so AS_OF made a 2 Sep curve look current
        # for eleven days. A date must belong to the number it labels.
        "as_of": MACRO["ph_tbill_date"],
        "note": "A money market fund holds paper, not shares: the T-bill curve is "
                "its look-through.",
        "rows": [["91-day T-bill", MACRO["ph_tbill_91"]],
                 ["182-day T-bill", MACRO["ph_tbill_182"]],
                 ["364-day T-bill", MACRO["ph_tbill_364"]]],
        "unit": "% yield",
        "source": "Bureau of the Treasury PH auction results",
    },
    "ATRQIAP": {
        "dp": 1,
        "kind": "stocks",
        # REFRESHED 2026-10-03 to the 31 August factsheet: the 31 July sheet had
        # reached 64 days against the 60-day bound. Tesla enters at 2.1% and Lam
        # Research leaves; Micron moves up to fifth. The sector weight is DROPPED,
        # not carried over: the July sheet's 47.7% Information Technology was not
        # re-read for August, and a July figure beside August rows would be a
        # mixed-date table. (The 2dp "September" list in circulation is the same
        # data at the same $42.21bn of assets - an August sheet re-labelled - and
        # is not carried.)
        # REFRESHED 2026-10-31 to the 30 September factsheet: the 31 August sheet
        # reached 61 days at this review. It is a different list, not a relabel - AMD
        # 4.0% from 3.1%, Meta 3.0% from 2.4%, Micron past Alphabet, Lam Research in
        # and Broadcom out. Schwab's 30 Sep table has the same top three at 2dp
        # (7.36 / 6.40 / 5.19) and the ten at 43.33%; the 1dp rows sum to 43.5.
        # REFRESHED 2026-12-01 (v137) to the 31 October factsheet, the 30 Sep list having passed 60 days: two sources -
        # J.P. Morgan's own sheet at 1dp and Fidelity's quote page at 2dp for 30 Oct, the month's last session (Apple
        # 6.99, NVIDIA 6.99, Microsoft 5.60, Micron 4.32, Alphabet 4.08, Amazon 3.81, AMD 3.45, Meta 2.67, Tesla 2.40,
        # Walmart 2.00). Apple ties NVIDIA for first; Walmart enters and Lam Research leaves; the ten sum to 42.4.
        "as_of": "2026-10-31",
        "note": "Top 10 of the strategy, from the US-listed JEPQ factsheet; the "
                "feeder holds the UCITS sister fund, which runs the same strategy.",
        "rows": [["Apple", 7.0], ["NVIDIA", 7.0], ["Microsoft", 5.6],
                 ["Micron Technology", 4.3], ["Alphabet Class C", 4.1],
                 ["Amazon", 3.8], ["Advanced Micro Devices", 3.5],
                 ["Meta Platforms", 2.7], ["Tesla", 2.4], ["Walmart", 2.0]],
        "unit": "% of fund",
        "source": "J.P. Morgan Asset Management JEPQ factsheet, 31 October 2026; Fidelity's JEPQ holdings table, 30 Oct 2026",
    },
    "ATRASEQ": {
        "dp": 1,
        "kind": "gap",
        "as_of": None,
        # RETRIED 2026-10-03, and the note was wrong about the gap's size: an
        # aggregator now shows a 30 April 2026 top 10 (TSMC 9.65%, Samsung pref
        # 5.32%, Tencent 4.64% ...), not only 2023 data. It is still five months
        # old - past the 60-day bound every look-through is held to - and not from
        # JPMorgan itself, so it is described, not shown.
        "note": "No current holdings from a primary source. The newest list found "
                "is an aggregator's from 30 April 2026, past the 60-day limit, so it "
                f"is not shown. The mandate is verified: at least {MACRO['aseq_mandate_div_min_pct']}% in "
                "dividend-paying Asia Pacific ex-Japan equities.",
        "rows": [],
        "unit": None,
        "source": "gap recorded rather than filled - retry at each manual review",
    },
    "ATRGTEC": {
        "dp": 1,
        # FLAGGED STALE 2026-12-01 (v137), the owner's rule of 29 Nov: the 30 Sep sheet passed 60 days on 30 Nov and no
        # 31 Oct list is in two sources (an aggregator's 31 Aug table; Fidelity's undated class page, 9.57 / 7.06 / 5.74,
        # the 30 Sep figures). The weights are hidden until a newer list is found in two sources.
        "kind": "gap",
        # UPGRADED 2026-10-10 from sector weights to the stocks themselves. The
        # note here said Fidelity published "no current top-10 list at a source
        # reachable from here"; its 31 August 2026 factsheet (Singapore edition,
        # 98 positions) now is. Nine holdings are shown, not ten: the sheet's text
        # drops the NAME of a 2.1% position between Oracle and Netflix, and a
        # holding is not guessed. The ICB sector table shown until today was dated
        # by when it was read (13 Sep), because its page carried no date; these
        # GICS sectors and the geography come from the dated sheet.
        # CHECKED 2026-10-23: a 30 Sep sheet is listed (95 positions; TSMC 9.6,
        # Microsoft 7.1, Apple 5.7), but two reads of it disagree on its date and its
        # country table, so it is not carried. The 31 Aug sheet stays, inside the
        # 60-day bound until 30 Oct.
        # REFRESHED 2026-10-31 to the 30 September sheet: the August one reached 61
        # days. Its date is now settled by the document's own name (G-TEC, 20260930),
        # and the same six leaders read the same way again. Only six are legible, so six
        # are shown; the sector and country tables were not read, so none is carried -
        # an August table beside September rows would be a mixed-date table.
        "as_of": None,
        # "Less American than its benchmark" was cut 2026-10-15: the benchmark's
        # country weights are not an input, and the ~72% US figure the page typed
        # for them had no source.
        "note": "Fidelity Funds - Global Technology Fund. Its 30 September sheet led with Taiwan Semiconductor, "
                "Microsoft and Apple, but it is past the 60-day limit and no 31 October list was found in two "
                "sources, so no weights are shown until a newer list is.",
        "rows": [],
        "unit": None,
        "source": "Fidelity Funds - Global Technology Fund factsheet, 30 September 2026 "
                  "(Fidelity International, Singapore edition); retry at each review",
    },
    # ---- the fund beyond the original four (2026-10-21) ----
    "ATRGLDV": {
        "dp": 1,
        # FLAGGED STALE 2026-12-01 (v137), the owner's rule of 29 Nov: the 30 Sep sheet passed 60 days on 30 Nov. The only
        # 31 Oct list found is the UK OEIC's (Trustnet: Roche 3.6, Unilever 3.5, TSMC 3.4), a sister fund, not the
        # target, and Fidelity's own SICAV class page is undated. The stock weights are hidden; the country mix, a model
        # input dated by its own sheet (geo_as_of), still sets the fund's regional mix and is shown with its date.
        "kind": "gap",
        # The target fund's 30 Sep 2026 factsheet (Singapore edition). The UK OEIC
        # run by the same manager shows the same names at 31 Aug (TSMC 3.7, Roche
        # 3.6, Deutsche Boerse 3.5, Unilever 3.3, Vinci 3.2) - a cross-check, not
        # the source.
        "as_of": None,
        "geo_as_of": "2026-09-30",
        # Bound to GDIV_GEO, not typed: the comparison is computed, published beside
        # the note so the figure traces, and worded from it.
        "geo_top3_pct": _GDIV_T3, "geo_us_pct": _GDIV_US,
        "note": ("Fidelity Funds - Global Dividend Fund (US$21.4bn), the feeder's target. Its 30 September sheet led "
                 "with Taiwan Semiconductor, Deutsche Boerse, Unilever and Roche, but it is past the 60-day limit and no "
                 "31 October list of the fund itself was found in two sources, so no weights are shown until a newer "
                 "list is. Its country mix, from the same sheet, still sets the model: Germany, France and Switzerland "
                 f"together ({_GDIV_T3:.1f}%) {'outweigh' if _GDIV_T3 > _GDIV_US else 'trail'} the US "
                 f"({_GDIV_US:.1f}%, from an older listing)."),
        "rows": [],
        "unit": None,
        "geo": [["Germany", 11.2], ["France", 9.6], ["Switzerland", 8.9]],
        "source": "Fidelity Funds - Global Dividend Fund factsheet, 30 September 2026 "
                  "(Fidelity International, Singapore edition); retry at each review",
    },
    # ---- the six added from the 22-fund list (2026-10-22): declared gaps ----
    # Each target is named and its charge sourced, but no current top-10 table was
    # reachable for any of them, so none is typed from memory.
    # WITHDRAWN 2026-10-31: the 31 Aug partial (Eli Lilly 8.7%, AbbVie 7.4%, 41 positions)
    # reached 61 days, and the 30 Sep sheet's table was not reachable. Described, not shown.
    "ATRGHCP": {"kind": "gap",
                "note": "Fidelity Funds - Global Healthcare Fund. Its 31 August sheet led with Eli "
                        "Lilly and AbbVie, but it is past the 60-day limit and the 30 September "
                        "table was not reachable, so no weights are shown.",
                "source": "Fidelity Funds - Global Healthcare Fund factsheet (Singapore edition); retry at each review"},
    "M_GINF": {"kind": "gap",
               "note": "HSBC GIF Global Infrastructure Equity. The newest holdings list found is a year old, "
                       "past the 60-day limit, so no weights are shown.",
               "source": "ATRAM Global Infra Equity Feeder Fund fact sheet (target change, March 2025)"},
    "M_GEO": {"kind": "gap",
              "note": "Allianz Thematica. No holdings table was reachable.",
              "source": "ATRAM Global Equity Opportunity Feeder Fund KIID, 31 March 2026"},
    "M_GCT": {"kind": "gap",
              "note": "Invesco Global Consumer Trends Fund. The one top 10 found is for 31 August, in one "
                      "source and past the 60-day limit, so no weights are shown.",
              "source": "ATRAM Global Consumer Trends Feeder Fund KIID"},
    "ATRAMIP": {"kind": "gap",
                "alloc": [["equities", 50.17], ["bonds", 38.85], ["cash", 5.89]],
                "note": "Schroder Asian Asset Income Fund: 50.17% equities, 38.85% bonds and 5.89% cash "
                        "on an undated aggregator page; no holdings table was reachable.",
                "source": "Investing.com holdings page (undated); BusinessWorld, 6 Sep 2022 (the target)"},
    "M_GALL": {"kind": "gap",
               "note": "BlackRock Global Funds - Global Allocation Fund. No holdings table was reachable.",
               "source": "ATRAM Global Allocation Feeder Fund fact sheet"},
}

# ---- Target-fund checks (v93) -------------------------------------------------
# One dated finding per fund, from this review's search: the target, its share class and
# charge, its holdings, and any merger, closure or manager change. Every charge, date and
# what-if figure reads its input, so the finding cannot drift from the forecast it checks.
_FB = {f["id"]: f for f in F + F_ADD}
_ft = lambda fid: f"{_FB[fid]['fee_target']:.2f}%"
_lt = lambda fid: f"{_dval(LOOKTHROUGH[fid]['as_of'])} {LOOKTHROUGH[fid]['as_of'][:4]}"
TARGET_CHECKS = {
    "ATRPHMM": ("no target",
        "No target fund: it holds Philippine deposits and bills directly. Its "
        f"{_FB['ATRPHMM']['fee_feeder']:.2f}% all-in charge is from its KIIDS; ATRAM's page was not re-read (blocked)."),
    "ATRQIAP": ("confirmed",
        "Target confirmed: JPMorgan Nasdaq Equity Premium Income Active UCITS ETF, USD (dist), IE000U9J8HX9 "
        f"(ATRAM's launch notices; justETF). Its {MACRO['qiap_target_confirmed']:.2f}% charge is confirmed (justETF; "
        "Fidelity UK). Its benchmark is given as the Nasdaq-100 (justETF); the \"75% Nasdaq-100\" in this record is "
        f"not reconciled. The holdings shown are its US-listed sister fund's, labelled as such, refreshed to {_lt('ATRQIAP')} "
        "at this review (J.P. Morgan's factsheet; Fidelity's table). The feeder launched "
        "in 2026, so it has no 1-year return to compare. No merger, closure or manager change found."),
    "ATRASEQ": ("disputed",
        f"TRUST FEE DISPUTED, found at this review: ATRAM's fund page now shows {MACRO['aseq_trust_page']:.2f}% a year, "
        f"beside a July 2026 KIIDS and a Declaration of Trust dated {_dday('aseq_dot_date')}, against the "
        f"{_FB['ATRASEQ']['fee_feeder']:.2f}% carried from the earlier KIIDS; uitf.com.ph's listing still has "
        f"{MACRO['aseq_trust_listing']:.2f}%. It is one source, so the figure carried is kept; at "
        f"{MACRO['aseq_trust_page']:.2f}% its net total-return CAGR falls "
        f"{MACRO['aseq_trust_page'] - _FB['ATRASEQ']['fee_feeder']:.2f}pp, and none of A, B or C holds it, so none "
        "can change. Target: JPMorgan Asia Equity Dividend Fund, a Hong Kong unit trust (J.P. Morgan's factsheet, 30 Sep). "
        f"Its {MACRO['aseq_mgmt_fee']}% management fee is published; the {_ft('ATRASEQ')} charge carried is an "
        f"estimate, and Investing.com lists {MACRO['aseq_target_alt']}% for an HKD class (undated, one source). "
        "Only a top five was found, past the 60-day limit. The feeder returned "
        f"{MACRO['feeder_1y']['ATRASEQ']}% in pesos in the year to {_dday('feeder_1y_date')} (uitf.com.ph); no dated "
        "target figure was found, so the gap test was not run. No events found."),
    "ATRGTEC": ("partly confirmed",
        "Target: Fidelity Funds - Global Technology Fund (MSCI ACWI Information Technology). Its 30 Sep holdings list, "
        "Fidelity's own, passed the 60-day limit on 30 Nov and no 31 Oct list is in two sources, so its weights are "
        f"hidden (the owner's rule of 29 Nov). The {_ft('ATRGTEC')} charge is re-found for its Y-Acc-USD class "
        "(Citywire) and its W-Acc-GBP class (Hargreaves Lansdown); the class the feeder holds is not published. "
        f"1-YEAR TEST RUN: the feeder returned {MACRO['feeder_1y']['ATRGTEC']}% in pesos in the year to "
        f"{_dday('feeder_1y_date')} (uitf.com.ph) and the target's Y-Acc-USD class {MACRO['gtec_target_1y']}% in dollars "
        f"to {_dday('gtec_target_1y_date')} (Endowus); with the dollar's {MACRO['fx_1y_implied_pct']}% gain on the peso, as "
        f"Global Dividend's two unit classes imply it, that is {MACRO['gtec_target_1y_php']}% in pesos, a gap of "
        f"{MACRO['gtec_gap_1y_pp']} points - about the trust fee, {_FB['ATRGTEC']['fee_feeder_prev']:.2f}% until 14 Sep "
        f"and {_FB['ATRGTEC']['fee_feeder']:.2f}% since. FOUND AT THIS REVIEW: a 22 Oct notice from Fidelity "
        "International lists this fund's share classes among those affected by proposed amendments to Articles 23 and 27 "
        "of Fidelity Funds' Articles of Incorporation and a new Article 24; the 1 Oct meeting lacked a quorum and a "
        "reconvened meeting is being prepared (Endowus' copy of the notice, one source). It changes the umbrella's "
        "articles, not this fund's fees or mandate as reported, so its net total-return CAGR does not move; no other events found."),
    "ATRGLDV": ("partly confirmed",
        "Target: Fidelity Funds - Global Dividend Fund. Its 30 Sep holdings list passed the 60-day limit on 30 Nov; the "
        "only 31 Oct list found is the UK sister fund's (Trustnet), so its stock weights are hidden (the owner's rule of "
        "29 Nov). "
        f"The {_ft('ATRGLDV')} charge is its Y-Acc-USD figure (Fidelity; Investing.com); the class the feeder holds is "
        f"not published. The feeder returned {MACRO['feeder_1y']['ATRGLDV']:.2f}% in pesos and its USD class "
        f"{MACRO['gldv_feeder_usd_1y']}% in the year to {_dday('feeder_1y_date')} (uitf.com.ph); the target's figures "
        "found are for 30 Sep and 17 Oct and disagree, so the gap test was not run. No events found."),
    "ATRGHCP": ("partly confirmed",
        f"Target: Fidelity Funds - Global Healthcare Fund. The {_ft('ATRGHCP')} charge on the feeder's fact sheet is "
        "the ongoing charge Citywire lists for the Y-Acc-USD class, found at this review; Fidelity's I-Acc class is "
        f"{MACRO['ghcp_target_iacc']}% and the class held is not published. "
        "Only partial holdings lists were found, so none is shown. The feeder returned "
        f"{MACRO['feeder_1y']['ATRGHCP']}% in pesos in the year to {_dday('feeder_1y_date')} (uitf.com.ph); no dated "
        "target figure was found, so the gap test was not run. No events found."),
    "M_GINF": ("disputed",
        f"Target: HSBC GIF Global Infrastructure Equity (since March 2025). DISPUTED: the {_ft('M_GINF')} charge on "
        f"ATRAM's fact sheet matches no HSBC class found - IC {MACRO['ginf_target_ic']:.2f}% (estimated), BC GBP "
        f"{MACRO['ginf_target_bc']:.2f}%, ZD {MACRO['ginf_target_zd']:.2f}% - and the class held is not published. "
        f"At {_GA('ginf_target_alt', 0):.2f}% its net total-return CAGR on the 1/3/5/10-year view is {_GA('ginf_net_alt', 0):.2f}%; "
        f"A would hold {_GA('ginf_w_a_alt', 0)}% ({_GA('ginf_cagr_a_alt', 0):.2f}% on its 10-year view), B "
        f"{_GA('ginf_w_b_alt', 0)}% ({_GA('ginf_cagr_b_alt', 0):.2f}%). "
        f"At {_GA('ginf_target_alt', 1):.2f}% it nets "
        f"{_GA('ginf_net_alt', 1):.2f}%, and A holds {_GA('ginf_w_a_alt', 1)}% ({_GA('ginf_cagr_a_alt', 1):.2f}%) and B "
        f"{_GA('ginf_w_b_alt', 1)}% ({_GA('ginf_cagr_b_alt', 1):.2f}%). The newest "
        "full holdings list found is a year old. The feeder returned "
        f"{MACRO['feeder_1y']['M_GINF']}% in pesos in the year to {_dday('feeder_1y_date')} (uitf.com.ph); the one "
        "target figure found is undated, so the gap test was not run. No events found."),
    "M_GEO": ("unconfirmed",
        "Target: Allianz Global Investors Fund - Allianz Thematica; benchmark MSCI AC World, net (Allianz's page). "
        f"The {_ft('M_GEO')} charge is from the feeder's KIID (31 Mar 2026); Allianz's retail AT class lists "
        f"{MACRO['geo_target_at']}% (Citywire; HSBC's copy of Allianz's 31 Aug factsheet), and the class held is not "
        "published. A top six was found at this review, at 31 Aug (the same factsheet: Microsoft, Apple, Nvidia, "
        "TSMC, Amazon, Alphabet) - one source and past the 60-day limit, so none is shown. A UK fund "
        "of the same name was converted into Allianz Best Styles Global AC Equity on 6 Mar 2026 (Fidelity's adviser "
        "notices, one source); it is not the Luxembourg fund the feeder holds, which Allianz still prices. "
        "No 1-year return was found for the feeder, so the gap test was not run. No events found."),
    "M_GCT": ("mandate change",
        "Target: Invesco Global Consumer Trends Fund. MANDATE CHANGE, missed at the 4 Nov check: from "
        f"{_dday('gct_mandate_from')} it may hold up to {MACRO['gct_china_a_cap_pct']}% of its assets in China A-shares "
        "through Stock Connect, and Invesco says how it is managed and its risk profile are unchanged (its "
        f"{_dday('gct_notice_date')} notice, Manulife's copy; its key facts, Hang Seng's copy). The fees are not touched "
        "and it stays a global consumer "
        "fund, so its base return, tilt and net total-return CAGR do not move. "
        f"The {_ft('M_GCT')} charge is from the feeder's later KIID; "
        f"Invesco's Z class shows {MACRO['gct_target_z']}% ongoing costs (31 Aug) and its A USD class "
        f"{MACRO['gct_target_a_usd']}%, and the class held is not published. The 31 Aug top 10, now in two sources, is "
        "past the 60-day limit. The 1-year test was not run: the feeder lost "
        f"{abs(MACRO['feeder_1y']['M_GCT'])}% in pesos in the year to {_dday('feeder_1y_date')} (uitf.com.ph), and the "
        "target's figures found are a month older and disagree. No other events found."),
    "ATRAMIP": ("manager change",
        "Target: Schroder Asian Asset Income Fund, a Hong Kong unit trust. MANAGER CHANGE: a 14 Oct 2026 notice "
        "appoints Schroder Investment Management Limited as an additional sub-manager; the structure, risk profile "
        "and fees are unchanged (the notice, as copied by Taishin and HSBC), so its net total-return CAGR does not move. The "
        f"{_ft('ATRAMIP')} charge is an estimate; the A class's management fee is {MACRO['amip_target_mgmt']}% "
        "(HSBC's factsheet, 31 Aug). No top 10 found. The feeder returned "
        f"{MACRO['feeder_1y']['ATRAMIP']}% in pesos in the year to {_dday('feeder_1y_date')} (uitf.com.ph); the target's "
        "figures found are for August and disagree, so the gap test was not run."),
    "M_GALL": ("disputed",
        f"TRUST FEE CORRECTED at this review: {_FB['M_GALL']['fee_feeder']:.2f}% on ATRAM's fund page, DragonFi and "
        f"uitf.com.ph's A PHP class, against the {_FB['M_GALL']['fee_feeder_prev']:.2f}% carried from an older fact "
        f"sheet; its net total-return CAGR falls {_FB['M_GALL']['fee_feeder'] - _FB['M_GALL']['fee_feeder_prev']:.2f}pp, and none of "
        "A, B or C holds it, so none changes. "
        "Target: BlackRock Global Funds - Global Allocation Fund. SHARE-CLASS MISMATCH: this record names the A2 "
        f"USD class, which BlackRock lists at {MACRO['gall_a2_ocf']}% (30 Oct 2026; {MACRO['gall_a2_ocf_aug']}% in "
        f"August), against the {_ft('M_GALL')} on ATRAM's fact sheet carried here - the class or the charge is wrong. "
        f"At {MACRO['gall_a2_ocf']}% its net falls {MACRO['gall_a2_ocf'] - _FB['M_GALL']['fee_target']:.2f}pp more. "
        "BlackRock's September prospectus liquidates two other Global "
        "Funds sub-funds and merges a third; this one continues (its UK and Singapore prospectuses). The feeder "
        f"returned {MACRO['gall_feeder_1y']}% in pesos in the year to {_dday('gall_feeder_1y_date')} (ATRAM's page); the "
        "target's figure on BlackRock's page is unlabelled, so the gap test was not run. No events found."),
}
TARGET_CHECK_DATE = REVIEW_DATE
# The findings above were researched on 4 Nov; on 6 Nov (v94) ATRAM's notices and the target
# managers' notices were re-searched, and nothing changed. v95's search (6-7 Nov) found Invesco's
# 28 Aug mandate notice for Global Consumer Trends, missed on 4 Nov, so that fund's full check was
# redone at this review (TARGET_CHECK_FIRST_BY). The page says so beside each finding.
# v98 (10 Nov): the first review of a new week, so the full check was redone for every fund -
# trust fee, target, class, charge, mandate, holdings and the 1-year test.
# v104 (16 Nov): the first review of the week, so the full check was redone: ATRAM's notices (none new; the
# 14 Sep trust-fee rise to 1.50% stands, its fund pages showing 1.50% for the feeders it named), each
# target manager's notices (Fidelity's 22 Oct articles notice found, above; nothing for J.P. Morgan,
# Schroders, HSBC, Allianz, Invesco or BlackRock), the Nasdaq target's 0.35% charge (justETF;
# finanzen.net) and the holdings (no 31 Oct top 10 in two sources, so the 30 Sep lists stay, inside
# their 60-day limit to 29 Nov). The 1-year test could not be refreshed: uitf.com.ph's daily table is
# blocked and not indexed past January, so the 5 Nov figures stand, dated as such.
TARGET_CHECK_FIRST = "2026-11-16"
TARGET_CHECK_FIRST_BY = {}
for _f in F + F_ADD:
    _st, _tx = TARGET_CHECKS[_f["id"]]
    _f["target_check"] = {"date": TARGET_CHECK_DATE, "first": TARGET_CHECK_FIRST_BY.get(_f["id"], TARGET_CHECK_FIRST),
                          "status": _st, "text": _tx}

# ----------------------------------------------------------------------------
# 6. PORTFOLIOS
# ----------------------------------------------------------------------------

# --- The budget's reference: the original no-view baseline -------------------
# A 20% liquidity buffer and the three equity engines held near-equally. It was
# Portfolio A until 2026-10-21, when the owner replaced A with the 22-fund review's
# highest-return pick (PA_W below). It stays here as the REFERENCE the drawdown
# budget is measured from, so the budget means what it meant: replacing it with
# the new A would make the budget depend on the portfolio it is used to judge.
BASELINE_W = [0.20, 0.30, 0.25, 0.25]
BASE = summarise(BASELINE_W, "net_base")
BASE_UNDER_MACRO = summarise(BASELINE_W, "net_macro")

# --- The drawdown budget ----------------------------------------------------
# Objective: the user asked for maximum net CAGR with drawdown held to a
# minimum. A pure max-return solve just buys the highest-return sleeve; a pure
# min-DD solve just buys cash. The defensible reading is: cut the reference's
# drawdown by a hard, stated amount and take the best return inside that:
#   maxDD <= baseline maxDD - 2.0pp  (a hard, stated improvement)
# 2.0pp was the stated improvement at the 5-year calibration. Drawdowns are
# ~41% deeper at a 10-year horizon, so holding the budget at a flat 2.0pp would
# quietly LOOSEN the objective. It is scaled by the same factor as the drawdowns
# it constrains, so the constraint means what it meant before.
DD_BUDGET_IMPROVEMENT = round(2.0 * DD_HORIZON_SCALAR, 2)
DD_CAP_DERIVED = abs(BASE_UNDER_MACRO["maxdd"]) - DD_BUDGET_IMPROVEMENT
# THE OWNER'S 25% IS THE BASE FROM v75 (2026-10-27: "Apply the 25% drawdown to all
# portfolios"), after a sweep of the rule from 18% to 32% found the trade-off of
# Portfolio C (retired in v76) bending there: below 25% each point of drawdown accepted
# earned about 0.11pp a year, above it about 0.07pp. Until v74 the budget was the
# derivation above (-26.97% on 26 Oct); it stays published beside it as the reference it
# replaced, and it is the ceiling the gauge may raise the budget towards, never past.
# FROM v77 THE BAND SETS THE BUDGET (owner, 2026-10-28: "Use the budget drawdown band to
# portfolio A and B"): DD_CAP is the gauge's recommended step - the base while the
# reading sits in the hold band, or a guard is not clear; the band's step once two
# month-end reviews in a row read it and, for a raise, both risk guards are clear.
DD_BUDGET_OWNER = 25.0
DD_BUDGET_OWNER_DATE = "2026-10-27"
DD_BUDGET_BAND_DATE = "2026-10-28"

# ----------------------------------------------------------------------------
# THE DRAWDOWN BUDGET GAUGE (owner, 2026-10-27: "a best recommended gauge 1 to 5 when to
# increase the drawdown of the portfolio based on macro sentiments, volatility, market
# trends of 3, 5 and 10yrs"). FROM v77 IT SETS THE BUDGET (owner, 2026-10-28: "Use the budget
# drawdown band to portfolio A and B"): DD_CAP is the recommended step below, which leaves
# the owner's 25% base only when the guards allow it. It reads, at each view, two things
# this model already publishes on 1-5, 3 neutral:
#   MACRO  the driver gauge at that horizon (GAUGE_PATH) - the seven drivers' path;
#   TREND  the market-trend score at that horizon, averaged over the trend markets.
# A view's reading is the mean of the two.
# VOLATILITY LEFT THE READING IN v90 (owner, 2026-11-03: "Remove the volatility at the
# drawdown band"). From v75 it was a third part - each view's forward implied volatility
# against the long run, a point per 10% - and it read 3.13 and 3.01 on 3 Nov: the curve
# mean-reverts to the long run within months, so at 3 and 5 years it sat near neutral by
# construction and mostly pulled the other two toward the middle. It was also counted
# twice: volatility already deepens every mix's drawdown estimate, which the budget is
# measured against, and the VIX guard below blocks a raise while it is high. It stays as
# that guard, and the forward volatility is published beside the readings as context.
# THE GAUGE READS THE FIRST FIVE YEARS, each span weighted by the years it covers (the spans
# below: 3 and 5 years at 60 / 40 until v103, year 1 / 2-3 / 4-5 at 20 / 40 / 40 to v111, months
# 1-6 / 7-12 / years 2-3 / 4-5 at 10 / 10 / 40 / 40 from v112). The 10-year view is neutral by
# construction for the drivers, the trend and valuation, so it carries no timing information - it
# is what the fixed budget itself stands for. Weighted in, it would pin the gauge between 2 and 4
# and make the outer bands unreachable, so it is shown as the anchor, not weighted (runbook 107).
# The reading maps to a step of the budget (DDG_BANDS); a step away from 25% is acted on
# only when two consecutive month-end reviews read the same band, and a RAISE also needs
# both risk guards clear: the Geopolitics & energy reading above 2.0 (1-10) - the Hormuz
# tail the stress grid prices - and the VIX at or below its long run. Until v105 the ceiling
# was 27%, the derived budget the owner's figure replaced, and the floor 24%.
# WIDENED TO 20-30% (owner, 2026-11-16, v105: "Wider the band of budget drawdown to 20-30%"):
# five one-point steps each side of the 25% base, the hold band 2.50-3.50 unchanged and the
# rest of 1-5 cut into equal 0.30 widths, so a step is as far in the reading on either side.
# The guards and the two-review rule are unchanged; the derived 26.97% now sits inside the band,
# at its 27% step.
# RE-SCALED TO WHERE THE GAUGE CAN GO (owner, 2026-11-16, v109: "Okay update it to best and
# recommended"): the 0.30 steps assumed the reading could travel the whole of 1-5, but 80% of it
# is years 2-5, whose paths step back toward neutral and whose trend is reversal, and each view
# averages three parts. Stylized extremes run through the gauge's own construction (DDG_REACH below)
# span about 2.0 to 3.7, so under 0.30 steps the budget could only ever reach 23-26%. The hold band
# narrows to 2.80-3.20 and each one-point step is 0.15 wide: the worst case reaches 20%, the best
# 29%, a strong but expensive boom holds at 25%, and the two-review rule and both raise guards are
# unchanged. The tested alternatives - 0.20 steps (21-28% used) and 0.10 steps (floors early, an
# expensive boom cuts) - did worse.
# THREE PARTS FROM v106 (owner, 2026-11-16: "Update also the drawdown budget gauge macroeconomic
# sentiments, market trends and market valuations based on deep researchs and analysis of 1, 3, 5,
# and 10yrs"): market valuation is read as its own part, beside the macro drivers and the market
# trend. So that it is not counted twice, the macro part is the other six drivers, their weights
# scaled to sum to one; the Macro tab's headline gauge keeps all seven.
DDG_READING_OF = ("macro", "trend", "valuation")   # the parts a view's reading averages (v90; v106)
DDG_VAL = "Valuation support"
DDG_PARTS_DATE = "2026-11-16"
# 1, 3, 5 AND 10 YEARS (owner, 2026-11-15, v103, to v111): year 1, years 2-3 and years 4-5 at 20 / 40 /
# 40, years 2-3 implied by the 3-year reading and the researched year 1 (DRIVER_Y1), so the split
# refines the reading without counting year 1 twice. Until v103 it read 3 and 5 years at 60 / 40.
# SIX MONTHS, 1, 3, 5 AND 10 YEARS (owner, 2026-11-17, v112): year 1 is split into months 1-6, researched,
# and months 7-12, implied, so the spans are 10 / 10 / 40 / 40 of the first five years; the 10-year view
# is shown beside them as the anchor - neutral by construction, it is the 25% base - and not weighted.
DDG_SPANS = {"6M": (0.0, 0.5), "12M": (0.5, 1.0), "3Y": (1.0, 3.0), "5Y": (3.0, 5.0)}
DDG_SPAN_LABEL = {"6M": "Months 1-6", "12M": "Months 7-12", "3Y": "Years 2-3", "5Y": "Years 4-5",
                  HZ_LABEL: "Years 6-10"}
DDG_SPLIT_DATE = "2026-11-17"
DDG_VIEWS = tuple(DDG_SPANS)
DDG_W = {h: round((b - a) / DDG_SPANS[DDG_VIEWS[-1]][1], 2) for h, (a, b) in DDG_SPANS.items()}
DDG_RULE_WIDE_DATE = "2026-11-16"
DDG_HOLD = (2.8, 3.2)            # the hold band at the owner's 25% (v109; 2.50-3.50 until then)
DDG_STEP_W = 0.15                # each one-point step's width in the reading (v109; 0.30 in v105-v108)
DDG_RESCALE_DATE = "2026-11-16"
DDG_FLOOR, DDG_CEIL = 20.0, 30.0  # owner, 2026-11-16
_n_dn = int(DD_BUDGET_OWNER - DDG_FLOOR); _n_up = int(DDG_CEIL - DD_BUDGET_OWNER)
# The end steps take the rest of 1-5: 20% everything below 2.20, 30% everything from 3.80.
DDG_BANDS = (  # [lo, hi) on the 1-5 reading, the budget it points to, the action
    [(1.0 if i == 0 else round(DDG_HOLD[0] - (_n_dn - i) * DDG_STEP_W, 2),
      round(DDG_HOLD[0] - (_n_dn - 1 - i) * DDG_STEP_W, 2), DDG_FLOOR + i, f"Tighten to {DDG_FLOOR + i:.0f}%")
     for i in range(_n_dn)]
    + [(DDG_HOLD[0], DDG_HOLD[1], DD_BUDGET_OWNER, f"Hold at {DD_BUDGET_OWNER:.0f}%")]
    + [(round(DDG_HOLD[1] + i * DDG_STEP_W, 2), round(DDG_HOLD[1] + (i + 1) * DDG_STEP_W, 2) if i < _n_up - 1 else 5.0001,
        DD_BUDGET_OWNER + 1 + i, f"Raise to {DD_BUDGET_OWNER + 1 + i:.0f}%") for i in range(_n_up)])
DDG_GEO_FLOOR = 1.44   # v119: 2.0 on the retired 1-10 scale, by the fixed map
DDG_REVIEWS_NEEDED = 2
# Month-end readings on record, oldest first: (month-end, reading). Until two share a
# band, no step is taken. October's (v88, 2026-11-03) is the reading on the month's last
# session, the 30 Oct closes. It is typed, not recomputed, because a month-end review
# records what the page read at the month-end; later corrections to those inputs do not
# rewrite it. RESTATED v90 on the new rule, so the next month-end is compared like for like:
# 2.80 without volatility (macro 2.62 / 2.90, trend 3.01 / 2.61 at 3 and 5 years, unchanged
# since 30 Oct; readings 2.82 / 2.76, half-up), against the 2.89 published with it. Both are
# the hold band. A check requires every month-end since the band began to have its review.
# RESTATED v103 on the 1/3/5 rule: unchanged at 2.80. Splitting years 1-3 into year 1 and years 2-3
# preserves the 3-year average by construction, and no trend score sits at a bound, so the weighted
# reading is the same; the check below recomputes both rules and holds them equal to the cent.
# RESTATED v106 on the three-part rule (macro without valuation, trend, valuation): 2.93, from 2.80.
# The paths, the valuation path and the trend window are unchanged since 30 Oct, so the 30 Oct
# inputs read on the new rule give what today's do - 3-year view 2.52 / 3.01 / 3.44, reading 2.99;
# years 4-5 2.89 / 2.61 / 3.00, reading 2.83; 60 / 40, 2.93. Still the hold band.
# v137: NOVEMBER'S REVIEW, on the 30 Nov closes (the review of 1 Dec): 2.93, the hold band again - no driver path, the
# valuation path or the trend window moved since 30 Oct's restatement; volatility, which moved, is not in the reading.
DDG_REVIEWS = [("2026-10-31", 2.93), ("2026-11-30", 2.93)]
DDG_RULE_DATE = "2026-11-15"
# v110: the date the year-1 readings were last researched - not the owner's rule date above, which the
# v103 check compared with the data date by mistake and which would have failed at the first roll.
DRIVER_Y1_DATE = "2026-12-04"   # v145: re-read on 4 Dec with the six-month readings; none moved. v140: re-read on 3 Dec (as the six-month readings); none moved. v132: re-read on 24 Nov (Huang reinstated, oil lower, the Fed still priced to hike); none moved
_VOL_FWD = {v["label"]: v["forward"] for v in VOL_TS}   # context beside the readings, not in them

def _ddg_trend(h):
    return round(sum(TREND[f]["score"][h] for f in TREND) / len(TREND), 2)

def _trend_span(fid, a, b):
    """One sleeve's trend score for the years a-b: momentum's and reversal's shares of those years,
    as TREND_W gives the portfolio views - so years 4-5 reproduce the 5-year score exactly."""
    t = TREND[fid]
    wm = _overlap(a, b, *TREND_MOM_YEARS) / (b - a); wr = _overlap(a, b, *TREND_REV_YEARS) / (b - a)
    return round(min(5.0, max(1.0, 3.0 + wm * t["z"][TREND_H[0][0]] - wr * TREND_REVERSAL * t["z_rev"])), 2)
# THE SIX-MONTH TREND (v112): months 1-6 read the past two quarters' momentum - the half-year return as a
# z in the sleeve's own drift and volatility, the shorter look-back of time-series momentum and the
# six-month window of Jegadeesh and Titman (1993). Months 7-12 are what the past year's momentum leaves
# once months 1-6 are taken out, so year 1 reads as before and is not counted twice.
def _trend_6m(fid):
    t = TREND[fid]
    r = round(_compound([t["quarters"][k] for k in TREND_Q[-2:]]), 2)
    z = round((math.log(1 + r / 100) - 0.5 * math.log(1 + t["mu"] / 100)) / (t["sigma"] / 100 * math.sqrt(0.5)), 2)
    return {"ret": r, "z": z, "score": round(min(5.0, max(1.0, 3.0 + z)), 2)}
TREND_6M = {f: _trend_6m(f) for f in TREND}
TREND_Y1 = {f: _trend_span(f, 0.0, 1.0) for f in TREND}
def _trend_span_v112(fid, h):
    if h == "6M":
        return TREND_6M[fid]["score"]
    if h == "12M":
        return round(min(5.0, max(1.0, 2 * TREND_Y1[fid] - TREND_6M[fid]["score"])), 2)
    return _trend_span(fid, *DDG_SPANS[h])
TREND_SPAN = {h: {f: _trend_span_v112(f, h) for f in TREND} for h in DDG_SPANS}

# THE FOUR ANALYSES, YEAR BY YEAR (v108, owner 2026-11-16): what each portfolio reads, on 1-5 (3
# neutral), at year 1, years 2-3, years 4-5 and years 6-10. A reads the last column alone; B and D
# weight the four by the years each covers (10 / 20 / 20 / 50). The macro rows are the two drivers
# whose paths set the rates and energy tilts; the trend row is the five markets' average; each row's
# B-and-D reading is checked against the blend the forecasts actually use.
_AB_W = [0.1, 0.2, 0.2, 0.5]
_RNAME = {"US": "United States", "EUROPE": "Europe", "ASIA": "Asia ex-Japan", "PHILIPPINES": "Philippines (cash)"}
def _ab_row(analysis, name, v):
    return {"analysis": analysis, "name": name, "v": v,
            "bd": round(sum(w * x for w, x in zip(_AB_W, v)), 2), "a": v[-1]}
_MDRV = (("Monetary policy & liquidity", "Monetary (rates tilt)"), ("Geopolitics & energy", "Geopolitics (energy tilt)"))
ANALYSES_BY_YEAR = {
    "spans": ["Year 1", "Years 2-3", "Years 4-5", "Years 6-10"], "w_bd": _AB_W, "w_a": [0.0, 0.0, 0.0, 1.0],
    "rows": [_ab_row("Regional ranking", _RNAME[k], [r["1Y"], r["Y23"], r["5Y"], r[HZ_LABEL]]) for k, r in REGIONS.items()]
          + [_ab_row("Macro sentiment", lbl, [DRIVER_Y1[n][0], rnd(DRIVER_Y23[n]), DRIVER_PATH[n]["5Y"],
                                              DRIVER_PATH[n][HZ_LABEL]]) for n, lbl in _MDRV]
          + [_ab_row("Market trend", "Five markets, average",
                     [round(sum(TREND_Y1.values()) / len(TREND), 2)]
                     + [round(sum(TREND_SPAN[h].values()) / len(TREND), 2) for h in ("3Y", "5Y")] + [NEUTRAL])]
          + [_ab_row("Market valuation", "Multiples vs averages",
                     [VAL_PATH_5[h] for h in ("1Y", "3Y", "5Y", HZ_LABEL)])],
}
# Each B-and-D reading is the blend the forecasts use, within a rounding step: the regions' published
# blend, the drivers' 3/5/10 blend, the trend sleeves' mean blend, the valuation channel's blend.
_ABR = {r["name"]: r for r in ANALYSES_BY_YEAR["rows"]}
assert all(abs(_ABR[_RNAME[k]]["bd"] - REGIONS[k]["blend"]) < 0.0051 for k in REGIONS)
assert all(abs(_ABR[lbl]["bd"] - DRIVER_BLEND[n]) < 0.0101 for n, lbl in _MDRV)
assert abs(_ABR["Five markets, average"]["bd"] - sum(TREND[f]["blend"] for f in TREND) / len(TREND)) < 0.0101
assert abs(_ABR["Multiples vs averages"]["bd"] - VAL_BLEND_5) < 0.0051

_MACW = sum(w for n, w, _, _ in DRIVERS if n != DDG_VAL)
DDG_MACRO_W = {n: w / _MACW for n, w, _, _ in DRIVERS if n != DDG_VAL}
def _macro_part(v):
    """The gauge's macro part: the six drivers other than valuation, re-weighted, on 1-5."""
    return rnd(sum(w * v[n] for n, w in DDG_MACRO_W.items()))   # half-up, as the valuation part (v121)
_DV = {"1Y": {n: DRIVER_Y1[n][0] for n in DRIVER_Y1}, "6M": {n: DRIVER_M6[n][0] for n in DRIVER_M6},
       "12M": DRIVER_M712, "3Y": DRIVER_Y23,
       "5Y": {n: DRIVER_PATH[n]["5Y"] for n in DRIVER_PATH}, HZ_LABEL: {n: DRIVER_NEUTRAL for n in DRIVER_PATH}}
_VFWD = {"6M": VOL_6M, "12M": VOL_FWD_M712, "3Y": VOL_FWD_Y23, "5Y": _VOL_FWD["5Y"], HZ_LABEL: _VOL_FWD[HZ_LABEL]}
DDG_PARTS = {h: {"macro": _macro_part(_DV[h]), "trend": round(sum(TREND_SPAN[h].values()) / len(TREND), 2),
                 "valuation": rnd(_DV[h][DDG_VAL]), "vol_forward": _VFWD[h]} for h in DDG_VIEWS}
# THE 10-YEAR ANCHOR (v112): shown beside the four weighted spans and not weighted - every part neutral by
# construction (the drivers at neutral, no trend signal past year 5, the base returns pricing today's
# multiples), so it reads the owner's 25% base itself. Weighted in, it would pin the gauge (runbook 107).
DDG_PARTS[HZ_LABEL] = {"macro": _macro_part(_DV[HZ_LABEL]), "trend": TREND_ANCHOR,
                       "valuation": rnd(_DV[HZ_LABEL][DDG_VAL]), "vol_forward": _VFWD[HZ_LABEL]}
# THE 10-YEAR ANCHOR'S HISTORY: shown beside the weighted views from v75 to v106, dropped in v107 (owner,
# 2026-11-16: "...1, 3, and 5yrs"), shown again from v112 (owner, 2026-11-17: "...6months, 1yr, 3yrs,
# 5yrs and 10yrs"), always neutral by construction and never weighted. It still sets Portfolio A's view.
for _h, _p in DDG_PARTS.items():
    _p["years"] = DDG_SPAN_LABEL[_h]
# EXACT HALF-UP (v90), as every printed CAGR is from v88: the mean of two 2dp parts ends in
# a 5 half the time, and binary round() sent 2.815 to 2.81 and 2.755 to 2.75. Next to a band
# edge that is the difference between holding the budget and stepping it.
def _hu2(x):
    return float(x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
for _h in DDG_PARTS:
    _p = DDG_PARTS[_h]
    _p["reading"] = _hu2(sum(Decimal(repr(_p[k])) for k in DDG_READING_OF) / len(DDG_READING_OF))
DDG_VALUE = _hu2(sum(Decimal(repr(DDG_PARTS[h]["reading"])) * Decimal(repr(DDG_W[h])) for h in DDG_VIEWS))
# The v103-v111 rule on the same inputs: year 1 whole at 20%. The split cannot move the reading beyond a
# rounding step, since months 7-12 are implied from year 1; a check holds it.
_Y1P = {"macro": _macro_part(_DV["1Y"]), "trend": round(sum(TREND_Y1.values()) / len(TREND), 2),
        "valuation": rnd(_DV["1Y"][DDG_VAL])}
_Y1P["reading"] = _hu2(sum(Decimal(repr(_Y1P[k])) for k in DDG_READING_OF) / len(DDG_READING_OF))
DDG_VALUE_V111 = _hu2(Decimal(repr(_Y1P["reading"])) * Decimal("0.2")
                      + sum(Decimal(repr(DDG_PARTS[h]["reading"])) * Decimal("0.4") for h in ("3Y", "5Y")))
DDG_BAND = next(b for b in DDG_BANDS if b[0] <= DDG_VALUE < b[1])
# THE GAUGE'S REACH (v109): stylized extremes - not a backtest, the gauge has weeks of history - run
# through the gauge's own construction. Each driver's reading is held for year 1 and steps back toward
# neutral by years 2-3 and 4-5 (60% and 85% of the way, as today's Monetary path does: 64% / 86%);
# the trend is momentum in year 1 and reversal after it; valuation is the valuation driver's path.
# The steps are sized so the worst case reaches the 20% floor and the best the 29-30% steps.
_REACH_BACK = (0.0, 0.0, 0.60, 0.85)   # v112: months 1-6 and 7-12 both hold year 1's reading
def _reach(drv, mom, rev):
    sp = []
    for i, h in enumerate(DDG_VIEWS):
        v = {n: drv[n] + _REACH_BACK[i] * (DRIVER_NEUTRAL - drv[n]) for n in drv}
        sp.append((_macro_part(v) + (mom if DDG_SPANS[h][1] <= 1.0 else rev) + rnd(v[DDG_VAL])) / 3)
    return round(sum(DDG_W[h] * x for h, x in zip(DDG_VIEWS, sp)), 2)
_RD = ("Monetary policy & liquidity", "Inflation trajectory", "Growth momentum", "Corporate earnings",
       "Valuation support", "Volatility & risk appetite", "Geopolitics & energy")
assert set(_RD) == {n for n, _, _, _ in DRIVERS}
# v119: the drivers on 1-5, the v109 cases (set on 1-10) carried across by the fixed map, so every
# case lands where it did.
_REACH_IN = (   # name, the seven drivers in _RD's order, year-1 momentum and later reversal, all on 1-5
    ("Every input at its best", (4.56,) * 7, 5.0, 3.5),
    ("A strong but expensive boom, 2021-like", (3.89, 3.67, 4.33, 4.56, 1.67, 4.33, 3.67), 4.5, 2.0),
    ("A crash, cheap afterwards, 2008- or 2020-like", (4.11, 3.44, 1.22, 1.22, 4.33, 1.0, 2.56), 1.0, 4.0),
    ("A stagflation shock, expensive going in", (1.0, 1.0, 1.22, 1.44, 1.44, 1.0, 1.0), 1.0, 2.5),
    ("Every input at its worst", (1.0,) * 7, 1.0, 2.0))
# The v105-v108 steps, kept to show what the re-scaling changed: hold 2.50-3.50, 0.30 a step.
DDG_HOLD_V105, DDG_STEP_W_V105 = (2.5, 3.5), 0.3
def _cap_v105(g):
    if g < DDG_HOLD_V105[0]: return DDG_FLOOR + min(_n_dn - 1, int((g - 1.0) / DDG_STEP_W_V105 + 1e-9))
    if g < DDG_HOLD_V105[1]: return DD_BUDGET_OWNER
    return DD_BUDGET_OWNER + 1 + min(_n_up - 1, int((g - DDG_HOLD_V105[1]) / DDG_STEP_W_V105 + 1e-9))
DDG_REACH = []
for _n, _dv, _m, _r in _REACH_IN:
    _g = _reach(dict(zip(_RD, _dv)), _m, _r)
    DDG_REACH.append({"name": _n, "drivers": dict(zip(_RD, _dv)), "momentum": _m, "reversal": _r,
                      "back": list(_REACH_BACK), "value": _g,
                      "cap": next(b[2] for b in DDG_BANDS if b[0] <= _g < b[1]), "cap_v105": _cap_v105(_g)})
_geo_now = next(s_ for n_, _, s_, _ in DRIVERS if n_.startswith("Geopolitics"))
DDG_GUARDS = [
    {"name": "persistence", "ok": (len(DDG_REVIEWS) >= DDG_REVIEWS_NEEDED and all(
        next(b for b in DDG_BANDS if b[0] <= v_ < b[1]) == DDG_BAND
        for _, v_ in DDG_REVIEWS[-DDG_REVIEWS_NEEDED:])),
     "reviews": len(DDG_REVIEWS), "needed": DDG_REVIEWS_NEEDED, "applies_to": "any step"},
    {"name": "geopolitics", "ok": _geo_now > DDG_GEO_FLOOR, "reading": _geo_now,
     "floor": DDG_GEO_FLOOR, "applies_to": "raise"},
    {"name": "vix", "ok": MACRO["vix_latest"] <= MACRO["vix_longrun"], "reading": MACRO["vix_latest"],
     "longrun": MACRO["vix_longrun"], "applies_to": "raise"},
]
_raise = DDG_BAND[2] > DD_BUDGET_OWNER
_step_ok = all(g_["ok"] for g_ in DDG_GUARDS
               if g_["applies_to"] == "any step" or (g_["applies_to"] == "raise" and _raise))
DDG_RECOMMENDED = DDG_BAND[2] if (DDG_BAND[2] != DD_BUDGET_OWNER and _step_ok) else DD_BUDGET_OWNER
DDG_BLOCKED_BY = [g_["name"] for g_ in DDG_GUARDS if DDG_BAND[2] != DD_BUDGET_OWNER and not g_["ok"]
                  and (g_["applies_to"] == "any step" or _raise)]

DD_CAP = DDG_RECOMMENDED

# ONE SELECTION RULE FOR EVERY PORTFOLIO - unified 2026-10-07 at the owner's
# instruction ("the best and recommended approach to reach max growth ... while
# controlling the drawdown to minimum"). From then until v76 it took the best CAGR the
# budget allows and, among the portfolios within 0.05pp of it, the one with the LOWEST
# drawdown: a return difference below the model's precision was not worth more drawdown.
# MAXIMUM GROWTH FROM v77 (owner, 2026-10-28: "the best and recommended approach to
# reach maximum growth 10yrs cagr minus fund fees ... Use the budget drawdown band"):
# the drawdown is held by the band's budget, so the rule takes the HIGHEST net CAGR the
# budget allows; a shallower drawdown decides only between mixes that print the same
# CAGR (then the lower true drawdown, then the mix generated first).
# On the v76 inputs at 25% it adds 0.04pp a year to A and 0.05pp to B for 0.4pp and
# 0.6pp more drawdown - the size of the tolerance it replaces, inside the budget.
PIN_TIE_PP = 0.0

# The rule itself is _Pick, below with the search: it streams every mix once.

# PORTFOLIO C, RETIRED (owner, 2026-11-12, v101: "Remove and clean up the portfolio C"). It was the
# owner's pinned variant - Nasdaq Equity Income held at exactly 50%, the one exemption from the 35%
# cap, the rest chosen by the one rule on the 1/3/5/10-year view - from 2026-09-25 to v75 and again
# from v82 (restored 2026-10-29) to v100. Its own pass over the pinned set is gone with it; A, B and
# D read nothing of it, so no other pick moves. D, the owner's Nasdaq-led portfolio, keeps its own
# rule (Nasdaq Equity Income the largest holding of two to five funds). A check holds C gone.

# ONE RULE FOR A AND B, OVER ONE UNIVERSE (2026-10-21, at the owner's instruction:
# "make the portfolio a, b and c to max growth 10yrs net cagr with minimum drawdown",
# with B and C "based on macro economics drivers, market trend, volatility, regional
# rankings ... of 3, 6, and 12 months with horizon of 10yrs"). Every pick is the page's
# one rule - the best net CAGR the drawdown budget allows, then the lowest drawdown
# within the tie - over every fund on the owner's 22-fund list whose fees are
# confirmed (eleven since 2026-10-22; five from 21 Oct, when the peso bond funds left,
# and six before), under the review's limits: at most 5 funds, 35% in any one, at
# least 5% peso cash. What differs is the COLUMN the rule reads:
#   A  net_10y    the four analyses read at the 10-year horizon alone (2026-10-26; the
#                 long-run assumptions with no view, net_base, until v67); from v107
#                 (owner, 2026-11-16) the four are the regional ranking, macro
#                 sentiment, market trend and market valuation
#   B  net_macro  the four analyses at every horizon - the regional ranking, the
#                 market trend and the drivers' rates and energy tilts over years
#                 1-3, 4-5 and 6-10, and the valuation path at 1, 3, 5 and 10 years
#                 weighted 10/20/20/50 by the years each covers (v107; the volatility
#                 curve tilted it until v106)
# (C, B with Nasdaq Equity Income held at 50%, was retired in v76; D, C over four funds,
# in v74.)
# Until v56 A and B were FIXED weights from the review; the engine now chooses both
# itself, on every roll. (The review's own 21 Oct pick, published beside A until v86, was
# retired in v87: it no longer described anything on the page.)
# The four-fund optimiser that ran beside them off the page, kept only for its own
# checks, was retired on 2026-10-22 (v62); the baseline above is all that is left of it.
UNIV = (F + F_ADD, FUNDS + ADD_FUNDS, CORR_U)
UNIV_IDS = [f["id"] for f in UNIV[1]]
FRONTIER_SPACING = 0.9     # a frontier point every 0.9pp of drawdown
UNIV_MAX_FUNDS = MACRO["pd_review_max_funds"]
UNIV_MAX_W = MACRO["pd_review_max_w"] / 100
UNIV_MIN_CASH = MACRO["pd_review_min_cash"] / 100

# WHAT WOULD CHANGE THIS VIEW - computed, not asserted. The page's list said that
# "Brent below $70 and the Fed cutting" would send Global Technology "back to a full
# weight"; re-running the optimiser showed the allocation does not move at all. Each
# counterfactual here is the SAME rule on an alternative return column, inside the
# SAME drawdown budget (DD_CAP), so the only thing that differs is the input named.
for _f in F + F_ADD:
    _f["net_noval"] = round(_f["net_macro"] - _f["tilt_valuation"], 2)  # no valuation channel (v107)
    _f["net_neutral"] = round(_f["net_macro"] - _f["tilt_rates"]
                              - _f["tilt_energy"], 2)                  # drags at neutral
    _f["net_notrend"] = round(_f["net_macro"] - _f["tilt_trend"], 2)   # no trend channel
    # Asia's trend on the alternative source for its one disputed quarter, for every fund
    # that carries Asia's trend (a multi-asset fund at its equity share)
    _m = _f["trend_market"]
    _f["net_trend_alt"] = round(_f["net_macro"] - _f["tilt_trend"]
                                + ((TREND_ALT_BUILT[_m]["tilt"] if _f["equity_share"] == 1.0
                                    else rnd(TREND_ALT_BUILT[_m]["tilt"] * _f["equity_share"]) + 0.0)
                                   if _m in TREND_ALT_BUILT else _f["tilt_trend"]), 2)

# THE TWO ASSUMPTIONS THE 2026-09-25 CORRECTION LEFT CARRYING THE RESULT, tested
# the same way: the Asia base's +1.0% re-rating credit (which overlaps both the
# LTCMA's own valuation component and the Valuation driver in the regional tilt),
# and its ESTIMATED target-fund charge (a Hong Kong unit trust whose trustee and
# admin costs may put the OCF above the 1.55% carried). A result that one
# assumption can overturn is published with that assumption named.
ASIA_FEE_STRESS = 0.25
# (The 2026-09-25 correction record that fed a Report note was retired on
# 2026-10-15 with the note; the correction itself is in monitoring/CHANGELOG.md.)
for _f in F + F_ADD:
    _aseq = _f["id"] == "ATRASEQ"
    # Every fund that carries the credit loses it, at its share (2026-10-22: the Asian
    # multi-asset fund's equity half carries it too).
    _f["net_asia_norerate"] = round(_f["net_macro"] - MACRO["asia_rerating"] * _f["asia_rerating_share"], 2)
    _f["net_asia_fee_hi"] = round(_f["net_macro"] - (ASIA_FEE_STRESS if _aseq else 0.0), 2)
# The alternative columns the universe what-ifs are run on.
_WI_COL = {"valuation_off": "net_noval", "drags_neutral": "net_neutral",
           "asia_no_rerating": "net_asia_norerate", "asia_fee_hi": "net_asia_fee_hi",
           "trend_off": "net_notrend", "trend_alt": "net_trend_alt"}
# EACH PORTFOLIO ON ITS OWN HORIZON (owner, 2026-10-28: "Update portfolio A to 10yrs
# horizon and portfolio B to 3, 5, 10yrs horizons"). A is chosen on the 10-year column,
# so its what-ifs are measured there too: the same change applied to the 10-year view.
# That view carries no rates, energy or trend tilt and the curve's years 6-10, so four
# of the six leave A where it is by construction - which is the finding, not a gap.
for _f in F + F_ADD:
    _f["net10_noval"] = round(_f["net_10y"] - _f["tilt_valuation_10y"], 2)
    _f["net10_neutral"] = round(_f["net_10y"] - _f["tilt_rates_10y"] - _f["tilt_energy_10y"], 2)
    _f["net10_notrend"] = _f["net_10y"]          # the 10-year trend anchor is neutral
    _f["net10_trend_alt"] = _f["net_10y"]
    _f["net10_asia_norerate"] = round(_f["net_10y"] - MACRO["asia_rerating"] * _f["asia_rerating_share"], 2)
    _f["net10_asia_fee_hi"] = round(_f["net_10y"] - (ASIA_FEE_STRESS if _f["id"] == "ATRASEQ" else 0.0), 2)
_WI_COL10 = {k: "net10_" + v[4:] for k, v in _WI_COL.items()}

# ---- THE SEARCH (rewritten 2026-10-22 for the eleven-fund universe) ----------
# Until v62 the universe was every point of a 21^(n-1) grid, filtered - fine for five
# funds, impossible for eleven. The limit-respecting mixes are generated directly
# instead: the money market (5-35%) plus up to four other funds, each 5-35%, on the 5%
# grid, summing to 100 - the same set, in a fixed order.
# Each mix is measured by the SAME ARITHMETIC as port_ret / port_vol / port_k /
# summarise(), term for term in index order, so a pick re-measured by summarise()
# lands on exactly the figures the search saw. Feasible means inside the budget as
# computed AND as shown: the raw drawdown alone admits a mix that PRINTS over the cap
# ([25, 30, 25, 20] at 26.1477 raw against a 26.17 cap printed -26.2, 2026-09-20); the
# printed one alone admits one up to 0.05pp genuinely over it (2026-09-03).
# THE RULE'S ORDER, now total: the lowest published drawdown, then the higher published
# CAGR, then the lower TRUE drawdown, then the mix generated first. The third key was
# added with the search: two mixes can print the same drawdown and CAGR, and the one
# that is genuinely shallower should win, not whichever the loop met first.
_UN = len(UNIV_IDS)
_UF, _US, _UC = UNIV
_VOL = [f["vol"] for f in _UF]
# The funds' nets in hundredths, for the exact printed CAGR. A DERIVED COPY OF _UF, so it is
# rebuilt whenever _UF is rebound or one of its funds replaced (v88): heldout_sens.py rebinds
# _UF to the list plus a held-out fund, and to the list with one fund rebuilt at another fee.
# A copy taken once at import (as in 7b27e41) crashed the first and would have scored the
# second on the old fee without a sound. The source funds are held, so their ids cannot be
# reused while the copy stands.
_UF100_SRC, _UF100 = (), []
def _uf100():
    global _UF100_SRC, _UF100
    if len(_UF100_SRC) != len(_UF) or any(a is not b for a, b in zip(_UF100_SRC, _UF)):
        _UF100_SRC = tuple(_UF)
        _UF100 = [{k: round(v * 100) for k, v in f.items() if k.startswith("net") and isinstance(v, float)}
                  for f in _UF]
    return _UF100
_ADJ = [f["dd_k_adj"] for f in _US]
_CASH = [f["cash_like"] for f in _US]
# (v139: _MAXU and _CASHU, the cap and floor in units, retired with the limits.)

def _comps(total, parts, lo, hi):
    """Every way to split `total` units into `parts` ordered parts, each in [lo, hi]."""
    if parts == 1:
        if lo <= total <= hi:
            yield (total,)
        return
    for x in range(lo, min(hi, total - lo * (parts - 1)) + 1):
        for rest in _comps(total - x, parts - 1, lo, hi):
            yield (x,) + rest

def _measure(idx, units, cols):
    """Raw and published figures for one mix on each column, by summarise()'s arithmetic."""
    w = [u / 20 for u in units]
    sv = [w[a] * _VOL[i] for a, i in enumerate(idx)]
    v = math.sqrt(math.fsum(sv[a] * sv[b] * _UC[i][j] for a, i in enumerate(idx) for b, j in enumerate(idx)))
    eq = math.fsum(w[a] for a, i in enumerate(idx) if not _CASH[i])
    if eq <= 0:
        k = DD_K
    else:
        k = DD_K + math.fsum(w[a] * _ADJ[i] for a, i in enumerate(idx) if not _CASH[i]) / eq
    v_d = round(v, 2)
    uf100 = _uf100()
    out = []
    for col in cols:
        mu = math.fsum(w[a] * _UF[i][col] for a, i in enumerate(idx))
        raw = -max((k * v - DD_MU * mu) * DD_HORIZON_SCALAR, 0.0)
        # the printed CAGR exactly, as cagr2() rounds it: units of 5% x hundredths, /20
        s_ = sum(units[a] * uf100[i][col] for a, i in enumerate(idx))
        r_d = ((s_ + 10) // 20 if s_ >= 0 else -((-s_ + 10) // 20)) / 100
        d_d = round(-max((k * v_d - DD_MU * r_d) * DD_HORIZON_SCALAR, 0.0), 1)
        out.append((r_d, d_d, raw))
    return out

def _key(m):
    """The rule's total order on a measured mix (r_d, d_d, raw, seq, idx, units)."""
    return (abs(m[1]), -m[0], abs(m[2]), m[3])

class _Pick:
    """The rule, streamed: the best feasible CAGR, and every feasible mix within the tie.
    The cap is the live budget unless an alternative is named (the budget gauge's steps)."""
    def __init__(self, cap=None):
        self.best, self.band, self.n = -1e9, [], 0
        self.cap = DD_CAP if cap is None else cap
    def add(self, m):
        r_d, d_d, raw = m[0], m[1], m[2]
        if abs(raw) > self.cap + 1e-9 or abs(d_d) > self.cap + 1e-9:
            return
        self.n += 1
        if r_d > self.best:
            self.best = r_d
            self.band = [x for x in self.band if x[0] >= r_d - PIN_TIE_PP - 1e-9]
        if r_d >= self.best - PIN_TIE_PP - 1e-9:
            self.band.append(m)
    def result(self):
        band = [x for x in self.band if x[0] >= self.best - PIN_TIE_PP - 1e-9]
        win = min(band, key=_key)
        return [u / 20 for u in _full_units(win[4], win[5])], band, win

def _full_units(idx, units):
    """The mix as a full weight-unit vector over the universe."""
    u = [0] * _UN
    for i, x in zip(idx, units):
        u[i] = x
    return u

_WI_KEYS = list(_WI_COL)
# "live" is the macro column again, sent down the what-if path: a check requires it to
# return the published B, so the what-ifs are proved to answer the same question.
_WI_COL["live"] = "net_macro"; _WI_COL10["live"] = "net_10y"; _WI_KEYS.append("live")
_COLS_U = ["net_10y", "net_macro"] + [_WI_COL[k] for k in _WI_KEYS]
# PORTFOLIO D, RETIRED (owner, 2026-10-27: "Remove portfolio D"). From v66 to v73 it was
# the since-retired C's pinned set restricted to four funds - Money Market, Nasdaq Equity
# Income, Asia Equity, Global Technology - and came out of C's loop; removing it changes no other
# pick, because nothing else read its result. A check holds it gone.
_PK = {"a": _Pick(), "b": _Pick()}
_PK.update({("b", k): _Pick() for k in _WI_KEYS})
# The budget gauge's alternative steps (2026-10-27), chosen by the same rule in the same
# pass: what A and B would hold if the budget moved to each - every band's step but the
# one in force.
DDG_STEPS = tuple(sorted({b[2] for b in DDG_BANDS} - {DD_CAP}))
_PKX = {(x, c): _Pick(c) for x in "ab" for c in DDG_STEPS}
# v139: THE SEARCH, VECTORISED. With no cap, floor or fund limit the set is every 5%-grid mix of the eleven funds,
# 30,045,015 of them (20 units in 11 parts), and the loop below this comment used to walk 322,725. It is now one numpy
# pass in blocks, measuring each mix by _measure's formulas; a mix measured within 1e-7 of a rounding boundary (the
# volatility at 2dp, the drawdown at 1dp) or of a budget it is tested against is re-measured by _measure itself, so
# every printed figure, count and pick is the stdlib arithmetic's. The _Pick objects, the frontier buckets and the best
# ratio are filled exactly as the loop filled them.
_FRONT_BUCKET, _BEST_RATIO_M, UNIV_N_TOTAL = {}, None, 0
_GRID_CACHE = {}
def univ_grid(n=None, total=20):
    """Every composition of `total` units of 5% into n funds (each 0 or more), as an int8 array; row = seq."""
    n = _UN if n is None else n
    if (n, total) not in _GRID_CACHE:
        T = [_np.array([[m]], dtype=_np.int8) for m in range(total + 1)]
        for p_ in range(2, n + 1):
            ms_ = range(total + 1) if p_ < n else [total]
            T2 = [None] * (total + 1)
            for m in ms_:
                T2[m] = _np.concatenate([_np.concatenate([_np.full((len(T[m - x]), 1), x, _np.int8), T[m - x]], axis=1)
                                        for x in range(m + 1)])
            T = T2
        _GRID_CACHE[(n, total)] = T[total]
    return _GRID_CACHE[(n, total)]

def _row_mix(row):
    idx = tuple(int(i) for i in _np.nonzero(row)[0])
    return idx, tuple(int(row[i]) for i in idx)

def univ_scan(jobs, frontier_col=None, block=2_000_000):
    """The rule over the whole grid. jobs: {name: (column, cap)} -> {name: _Pick filled}. With frontier_col, also the
    frontier buckets and the best pure ratio on that column, over every mix (feasible or not). Returns
    (picks, buckets, best_ratio, n_total). Reads the search's globals (_UF, _US, _UC, ...), which the held-out
    script rebinds."""
    G_ = univ_grid()
    vol = _np.array(_VOL, float); C_ = _np.array(_UC, float); adj = _np.array(_ADJ, float)
    nc = ~_np.array(_CASH, bool)
    cols = sorted({c for c, _ in jobs.values()} | ({frontier_col} if frontier_col else set()))
    R = {c: _np.array([f[c] for f in _UF], float) for c in cols}
    R100 = {c: _np.array([round(f[c] * 100) for f in _UF], _np.int64) for c in cols}
    caps_of = {c: sorted({cap for c2, cap in jobs.values() if c2 == c}) for c in cols}
    picks = {k: _Pick(cap) for k, (c, cap) in jobs.items()}
    buckets, best_ratio = {}, None
    eps = 1e-7
    def near_half(x):          # within eps of a .5 boundary in its last printed place
        return _np.abs(x - _np.floor(x) - 0.5) < eps
    for s0 in range(0, len(G_), block):
        u = G_[s0:s0 + block]
        w = u.astype(_np.float64) / 20.0
        sv = w * vol
        v = _np.sqrt(_np.maximum(((sv @ C_) * sv).sum(1), 0.0))
        eq = w[:, nc].sum(1)
        k = _np.where(eq > 0, DD_K + (w[:, nc] @ adj[nc]) / _np.where(eq > 0, eq, 1.0), DD_K)
        vd = _np.round(v, 2)
        flag_v = near_half(v * 100)
        for c in cols:
            s_ = u.astype(_np.int64) @ R100[c]
            rd = _np.where(s_ >= 0, (s_ + 10) // 20, -((-s_ + 10) // 20)) / 100.0
            mu = w @ R[c]
            raw = _np.maximum((k * v - DD_MU * mu) * DD_HORIZON_SCALAR, 0.0)
            pre = _np.maximum((k * vd - DD_MU * rd) * DD_HORIZON_SCALAR, 0.0)
            dd = _np.round(pre, 1)
            flag = flag_v | near_half(pre * 10)
            for cap in caps_of[c]:
                flag |= _np.abs(raw - cap) < eps
            for i in _np.nonzero(flag)[0]:          # re-measured exactly, by the stdlib arithmetic
                r_d, d_d, raw_e = _measure(*_row_mix(u[i]), [c])[0]
                rd[i], dd[i], raw[i] = r_d, abs(d_d), abs(raw_e)
            for name, (c2, cap) in jobs.items():
                if c2 != c:
                    continue
                P = picks[name]
                ok = (raw <= cap + 1e-9) & (dd <= cap + 1e-9)
                nok = int(ok.sum())
                if not nok:
                    continue
                P.n += nok
                cb = float(rd[ok].max())
                if cb > P.best:
                    P.best = cb
                    P.band = [x for x in P.band if x[0] >= cb - PIN_TIE_PP - 1e-9]
                for i in _np.nonzero(ok & (rd >= P.best - PIN_TIE_PP - 1e-9))[0]:
                    idx, un = _row_mix(u[i])
                    P.band.append(_measure(idx, un, [c])[0] + (s0 + int(i), idx, un))
            if c == frontier_col:
                seq = _np.arange(s0, s0 + len(u))
                bk = _np.rint(dd * 10).astype(_np.int64)
                order = _np.lexsort((seq, raw, -rd, bk))
                first = order[_np.concatenate(([True], bk[order][1:] != bk[order][:-1]))]
                for i in first:
                    idx, un = _row_mix(u[i])
                    m_ = _measure(idx, un, [c])[0] + (s0 + int(i), idx, un)
                    cur = buckets.get(abs(m_[1]))
                    if cur is None or _key(m_) < _key(cur):
                        buckets[abs(m_[1])] = m_
                pos = dd > 0
                if pos.any():
                    q = _np.where(pos, rd / _np.where(pos, dd, 1.0), -1.0)
                    floor_q = max(float(q.max()), best_ratio[0] if best_ratio else -1.0) - 0.0011
                    for i in _np.nonzero(q >= floor_q)[0]:
                        idx, un = _row_mix(u[i])
                        m_ = _measure(idx, un, [c])[0] + (s0 + int(i), idx, un)
                        if not m_[1]:
                            continue
                        rt = round(m_[0] / abs(m_[1]), 3)
                        if best_ratio is None or rt > best_ratio[0] or (rt == best_ratio[0] and _key(m_) < _key(best_ratio[1])):
                            best_ratio = (rt, m_)
    return picks, buckets, best_ratio, len(G_)

_JOBS = {"a": ("net_10y", DD_CAP), "b": ("net_macro", DD_CAP)}
_JOBS.update({("b", k_): (_WI_COL[k_], DD_CAP) for k_ in _WI_KEYS})
_JOBS.update({(x, c): ("net_10y" if x == "a" else "net_macro", c) for x in "ab" for c in DDG_STEPS})
_scan, _FRONT_BUCKET, _BEST_RATIO_M, UNIV_N_TOTAL = univ_scan(_JOBS, frontier_col="net_macro")
for _j, _P in _scan.items():
    if isinstance(_j, tuple) and _j[1] in DDG_STEPS and _j[0] in "ab" and not isinstance(_j[1], str):
        _PKX[_j] = _P
    else:
        _PK[_j] = _P

# PORTFOLIO D, RETIRED AGAIN (owner, 2026-12-03, v142: "Then remove portfolio D and do house cleanup"). D -
# Nasdaq Equity Income strictly the largest of two to five funds, no cap and no cash floor (owner, 7 Nov; re-set
# 12 Nov, v99) - had held the same mix as B since v139 lifted A and B's limits: 50% Nasdaq Equity Income, 20% Asian
# Multi-Asset Income, 15% Global Health Care, 15% Global Infra Equity, 7.19% / -24.9% on the 1/3/5/10-year view.
# Its own search pass (174,390 mixes), its picks at every budget step and what-if, its payload, checks and
# held-out record went with it; A, B and C read nothing of it, so none moved. (The D of v66-v73 was retired on
# 27 Oct; this is the second D retired.)

# PORTFOLIO C RE-SET (owner, 2026-11-23, v125: "Update portfolio C to be a dividend income paying portfolio
# from the 22 atram lists"; then, asked: the four income payers plus the money market, no main fund,
# the same growth rule, two to all of them, the rule picks). C is now an INCOME portfolio: only funds
# that pay income to their unitholders, with Peso Money Market as its cash buffer. Of the eleven funds
# the search admits, four pay: Nasdaq Equity Income monthly, Asia Equity Opportunity, Global Dividend
# and Asian Multi-Asset Income quarterly (C_PAYOUT, below, with its sources). The income funds still
# held out - Global Bond Income, Global Multi-Asset Income, US Multi-Asset Income - stay out until their
# fees are confirmed, the owner's standard of 21 Oct, which this request did not change. C's set: any two
# to five of those five funds, each at 5% or more, on the 5% grid; no fund has to be the largest, the
# money market is allowed but not required, and there is no single-fund cap (as the C of v111 and D).
# Otherwise the one rule, on B's 1/3/5/10-year view: the highest net CAGR inside the band's budget, as
# computed and as shown, a shallower drawdown deciding exact ties and then fewer funds (the enumeration
# order, as D); at the live budget, at every step and on every what-if. Each count's own best is
# published beside it. The rule ranks growth after all fees, not payout yield: what a fund distributes
# is part of its return, not added to it. (The C of v111-v124 - Money Market, Nasdaq Equity Income the
# largest, Global Technology - is history in the changelog; Global Technology pays nothing.)
C_FUNDS = ("ATRPHMM", "ATRQIAP", "ATRASEQ", "ATRGLDV", "ATRAMIP")
C_MIN_FUNDS, C_MAX_FUNDS = 2, len(C_FUNDS)
C_RULE_DATE = "2026-11-23"
# WHAT EACH FUND PAYS (v125 for C's funds; v126 for all eleven, with each payer's trailing-12-month yield, owner
# 2026-11-23: "Add each portfolio their annual dividend pay out ttm"). "Pays" needs two sources; the frequency is what
# the newest one says. NO ATRAM FEEDER'S OWN PAYOUT RATE WAS FOUND - its fact sheets' distribution tables did not come
# through search - so `ttm` is the TARGET fund's trailing-12-month distribution yield, in its own currency: each
# feeder states it aims to distribute as its target does. Whether ATRAM passes that rate on or pays it net of its own
# trust fee is not published, so each portfolio shows both (`port_income`). A fund on no income-paying list carries
# no payout and a zero yield; that it pays nothing rests on one source (First Metro Securities' list) and is flagged.
_NO_PAY_SRC = "not on First Metro Securities' list of income-paying funds (one source)"
FUND_PAYOUT = {
    "ATRQIAP": {"freq": "monthly", "basis": "income from the target fund's option premiums and dividends, not guaranteed",
                "sources": "BusinessWorld and the Daily Tribune at its April 2026 launch (both may rest on one ATRAM release); "
                           "the target's own class distributes (justETF)",
                "ttm": 11.4, "ttm_sources": "the target ETF's trailing 12 months: Parqet 11.39%, ETF Atlas 11.49% (11 Nov 2026); "
                                            "ATRAM's launch report: 9-11% a year historically; monthly payouts this year ran "
                                            "8.88-16.12% annualised (J.P. Morgan's distribution notice)"},
    "ATRASEQ": {"freq": "quarterly", "basis": "dividends from Asia Pacific ex-Japan equities, through JPMorgan Asia Equity Dividend",
                "sources": "First Metro Securities' list of income-paying funds; a unit income distribution notice of 22 Oct 2026 "
                           "(Etiqa); the 2021 KIIDS said monthly",
                "ttm": 2.7, "ttm_sources": "the target's (mth) USD class: Investing.com, trailing 12 months 2.71% (one source)"},
    "ATRGLDV": {"freq": "quarterly", "basis": "dividends from global equities, through Fidelity Global Dividend",
                "sources": "First Metro Securities' list of income-paying funds; the 2021 KIIDS (Seedbox) records payouts, "
                           "then monthly",
                "ttm": 2.3, "ttm_sources": "the target's A-QINCOME class: Fidelity's factsheet, historic yield 2.30% (30 Sep 2026); "
                                           "Hargreaves Lansdown 2.30% (May 2026); Investing.com's trailing 12 months, 2.23%"},
    "ATRAMIP": {"freq": "quarterly", "basis": "bond interest and equity and REIT dividends, through Schroder Asian Asset Income",
                "sources": "First Metro Securities' list of income-paying funds; the launch report of September 2022 (PhilBizNews)",
                "ttm": 6.0, "ttm_sources": "the target's A Dis USD class: Investing.com, trailing 12 months 5.95%; HSBC's copy of "
                                           "Schroders' factsheet, a historical payout of 6% a year (31 Jul 2026)"},
    "ATRPHMM": {"freq": None, "basis": "no payout: interest accrues in the unit price",
                "sources": "allowed as the cash buffer at the owner's choice of 23 Nov", "ttm": 0.0, "ttm_sources": ""},
}
for _f in ("ATRGTEC", "ATRGHCP", "M_GINF", "M_GEO", "M_GCT", "M_GALL"):
    FUND_PAYOUT[_f] = {"freq": None, "basis": "no payout found: gains and income stay in the unit price",
                       "sources": _NO_PAY_SRC, "ttm": 0.0, "ttm_sources": ""}
PAYOUT_TTM_DATE = "2026-11-23"
C_PAYOUT = {f: FUND_PAYOUT[f] for f in C_FUNDS}
# LAST YEAR'S PAYOUT BESIDE THIS YEAR'S (v129, owner 2026-11-23: "Update dividend payout 12 ttm vs dividend payout 1yr
# past in all 4 portfolios not the past 1yr return"). Each payer's distribution yield for the year before (calendar
# 2025, the nearest full year the sources give; the trailing 12 months overlap it by December 2025), from its target as
# this year's is. Schroder Asian Asset Income's 2025 payouts were not found: its target pays at a set annualised rate,
# 6% a year on the 2026 record dates found, so 2025 is ASSUMED at that rate and flagged (`prior_assumed`). A payer with
# no figure carries None, and a portfolio holding it shows no prior year. Funds that pay nothing paid nothing then too.
PAYOUT_PRIOR_LABEL = "2025"
FUND_PAYOUT["ATRQIAP"].update({"prior": 10.5, "prior_assumed": False, "prior_sources":
    "the target ETF's 2025 distributions: Parqet, EUR 2.35 a unit, a 10.45% yield; justETF, EUR 2.37, 9.63% on its own "
    "price basis (disputed); DivvyDiary, USD 2.66 paid in 2025"})
FUND_PAYOUT["ATRAMIP"].update({"prior": 6.0, "prior_assumed": True, "prior_sources":
    "ASSUMED: no 2025 payout record found; the target pays at a set annualised rate, 6% a year on the record dates found "
    "(HSBC's copy of Schroders' factsheet, 31 Jul 2026; Schroders, 30 Jun 2026)"})
FUND_PAYOUT["ATRGLDV"].update({"prior": 2.4, "prior_assumed": False, "prior_sources":
    "the target's A-QINCOME class: Fidelity's factsheet, historic yield 2.37% (31 Dec 2025); POEMS, 12-month yield 2.34% "
    "on its 2025 payouts"})
FUND_PAYOUT["ATRASEQ"].update({"prior": None, "prior_assumed": False, "prior_sources":
    "no clean 2025 yield found (DBS lists 0.41 a unit for 2025 and for 2024, unlabelled)"})
# THE NEXT 12 MONTHS (v130, owner 2026-11-23: "Update dividend payout 12 ttm vs dividend payout 1yr forecast in all 4
# portfolios"). A FORECAST AT THE LATEST RATE: each payer's most recent payout, annualised by its manager or a data
# site - what the next 12 months pay if the rate holds. It is not guaranteed: a covered-call fund's premium income moves
# with volatility, and a set-rate fund can cut its rate. A payer with no forward rate found carries None.
PAYOUT_FWD_BASIS = "the latest payout rate, annualised"
FUND_PAYOUT["ATRQIAP"].update({"fwd": 12.4, "fwd_sources":
    "J.P. Morgan's distribution notice, latest monthly payout annualised 12.37% (10 Sep 2026); DivvyDiary, 12.88% after "
    "the 12 Nov payout of USD 0.2751 a unit (higher; one site)"})
FUND_PAYOUT["ATRAMIP"].update({"fwd": 6.0, "fwd_sources":
    "the target's set payout rate, 6% a year, paid monthly (HSBC's copy of Schroders' factsheet, 31 Jul 2026; Schroders' "
    "Asian income range pays 6.0% a year at 31 Aug 2026); not guaranteed and may be paid from capital"})
FUND_PAYOUT["ATRGLDV"].update({"fwd": 2.4, "fwd_sources":
    "DivvyDiary's forward yield, 2.46% on the USD class and 2.33% on the EUR class (one site)"})
FUND_PAYOUT["ATRASEQ"].update({"fwd": None, "fwd_sources": "no forward rate found"})
for _f, _r in FUND_PAYOUT.items():
    if not _r["freq"]:
        _r.update({"prior": 0.0, "prior_assumed": False, "prior_sources": "", "fwd": 0.0, "fwd_sources": ""})
# The income payers still held out (First Metro Securities' list: Global Multi-Asset Income monthly, the
# other two quarterly); each must be on the held-out list, and joins C's set only once admitted.
C_HELD_OUT_INCOME = ["Global Bond Income", "Global Multi-Asset Income", "US Multi-Asset Income"]
# C BY THE OWNER'S AGE (v131, owner 2026-11-23: "Update also portfolio C with my current age born Dec 30, 1983"; asked,
# "Stocks <= 110 - age"). C holds at most (110 - age)% in stocks, the age taken on the review date, so the cap steps down
# one point on each birthday without anyone typing it. A fund's stock share is its equity share (Asian Multi-Asset
# Income half, the others whole) and the money market none.
OWNER_BIRTH = "1983-12-30"
C_AGE_RULE = 110
def _age_on(iso):
    b, d = _dt.date.fromisoformat(OWNER_BIRTH), _dt.date.fromisoformat(iso)
    return d.year - b.year - ((d.month, d.day) < (b.month, b.day))
OWNER_AGE = _age_on(REVIEW_DATE)
C_EQUITY_CAP = C_AGE_RULE - OWNER_AGE
_nb = _dt.date.fromisoformat(OWNER_BIRTH).replace(year=_dt.date.fromisoformat(REVIEW_DATE).year)
C_CAP_NEXT_DATE = (_nb if _nb > _dt.date.fromisoformat(REVIEW_DATE) else _nb.replace(year=_nb.year + 1)).isoformat()
def _stock_share(fid):
    return 0.0 if UNIV[1][UNIV_IDS.index(fid)]["cash_like"] else UNIV[1][UNIV_IDS.index(fid)].get("equity_share", 1.0)
def c_stock_pct(w_pct):
    """A mix's share in stocks, %, from its weights in % on the universe."""
    return rnd(sum(x * _stock_share(f) for f, x in zip(UNIV_IDS, w_pct) if x), 2)
def c_mixes():
    """Every C mix as (indices ascending, units of 5%): two to five of C's funds, each at least one unit -
    no main fund, no single-fund cap, cash not required - with at most C_EQUITY_CAP% in stocks (v131). Fewer
    funds first, as D."""
    cidx = sorted(UNIV_IDS.index(f) for f in C_FUNDS)
    for k in range(C_MIN_FUNDS, C_MAX_FUNDS + 1):
        for idx in combinations(cidx, k):
            sh = [_stock_share(UNIV_IDS[i]) for i in idx]
            for comp in _comps(20, k, 1, 20):
                if sum(u * 5 * e for u, e in zip(comp, sh)) <= C_EQUITY_CAP + 1e-9:
                    yield idx, comp
_PK["c"] = _Pick()
_PK.update({("c", k): _Pick() for k in _WI_KEYS})
_PK.update({("cn", n): _Pick() for n in range(C_MIN_FUNDS, C_MAX_FUNDS + 1)})   # each count's own best
_PKX.update({("c", c): _Pick(c) for c in DDG_STEPS})
UNIV_N_C_BY, C_BY_N_SHALLOW = {n: 0 for n in range(C_MIN_FUNDS, C_MAX_FUNDS + 1)}, {}
UNIV_N_C = 0
for _seq, (_idx, _u) in enumerate(c_mixes()):
    _ms = _measure(_idx, _u, _COLS_U)
    UNIV_N_C += 1; UNIV_N_C_BY[len(_idx)] += 1
    _cm = _ms[1] + (_seq, _idx, _u)
    _PK["c"].add(_cm)
    _PK[("cn", len(_idx))].add(_cm)
    C_BY_N_SHALLOW[len(_idx)] = max(C_BY_N_SHALLOW.get(len(_idx), -1e9), _cm[1])
    for _c in DDG_STEPS:
        _PKX[("c", _c)].add(_cm)
    for _k, _m in zip(_WI_KEYS, _ms[2:]):
        _PK[("c", _k)].add(_m + (_seq, _idx, _u))

PA_W, PA_BAND, _ = _PK["a"].result()
PB_W, PB_BAND, _ = _PK["b"].result()        # Portfolio B
PC_W, PC_BAND, _ = _PK["c"].result()        # Portfolio C, the income portfolio (v125)
PC_N = sum(1 for x in PC_W if x)
# Each count's best, for the table the page prints beside C: the rule run within that count alone.
C_BY_COUNT = []
for _n in range(C_MIN_FUNDS, C_MAX_FUNDS + 1):
    _pn = _PK[("cn", _n)]
    _row = {"n": _n, "n_feasible": _pn.n, "n_total": UNIV_N_C_BY[_n], "shallowest": C_BY_N_SHALLOW[_n]}
    if _pn.n:
        _w, _b, _win = _pn.result()
        _row.update({"weights": [round(x * 100) for x in _w], "cagr": _win[0], "maxdd": _win[1]})
    C_BY_COUNT.append(_row)
PA_BAND_N, PB_BAND_N, PC_BAND_N = len(PA_BAND), len(PB_BAND), len(PC_BAND)
UNIV_N_FEAS = {x: _PK[x].n for x in "abc"}
PA, PA_BASE = summarise(PA_W, "net_macro", UNIV), summarise(PA_W, "net_base", UNIV)
# Each on the 10-year view alone too: A's own column, and the second lens for B.
PA_10, PB_10 = (summarise(w, "net_10y", UNIV) for w in (PA_W, PB_W))
PB, PB_BASE = summarise(PB_W, "net_macro", UNIV), summarise(PB_W, "net_base", UNIV)
PC, PC_BASE, PC_10 = (summarise(PC_W, c_, UNIV) for c_ in ("net_macro", "net_base", "net_10y"))

def _hu0(x):
    """Half-up to a whole peso (x is never negative here)."""
    return int(Decimal(repr(x)).quantize(Decimal(1), rounding=ROUND_HALF_UP))
def port_income(w):
    """A portfolio's income over the trailing 12 months (v126), from its weights and each fund's payout record:
    the yield if ATRAM passes on its targets' rates (`ttm_pct`) and if it pays them net of its own trust fee
    (`net_pct`), the pesos a year on P1,000,000 for each, the monthly and quarterly payments within it, and the
    share held in funds that pay nothing. A payout is part of a fund's return, not added to it."""
    wp = [round(x * 100) for x in w]                       # weights as fractions, as every pick carries them
    rows, g, n, mo, qu, none_w = [], 0.0, 0.0, 0.0, 0.0, 0
    for fid, x, spec in zip(UNIV_IDS, wp, UNIV[1]):
        if not x: continue
        r = FUND_PAYOUT[fid]
        if not r["freq"]:
            none_w += x; continue
        net = rnd(max(r["ttm"] - spec["fee_feeder"], 0.0), 2)
        amt = x * r["ttm"] * 100
        rows.append({"id": fid, "w": x, "freq": r["freq"], "ttm": r["ttm"], "net": net, "per_1m": _hu0(amt)})
        g += x * r["ttm"]; n += x * net
        if r["freq"] == "monthly": mo += amt
        else: qu += amt
    # v129: the same weights at last year's payout rates, the change, and how much of last year's rests on an assumption
    miss = [fid for fid, x in zip(UNIV_IDS, wp) if x and FUND_PAYOUT[fid]["prior"] is None]
    pg = None if miss else sum(x * FUND_PAYOUT[fid]["prior"] for fid, x in zip(UNIV_IDS, wp) if x)
    return {"ttm_pct": rnd(g / 100, 2), "net_pct": rnd(n / 100, 2), "per_1m": _hu0(g * 100), "per_1m_net": _hu0(n * 100),
            "monthly_1m": _hu0(mo / 12), "quarterly_1m": _hu0(qu / 4), "no_payout_w": none_w, "funds": rows,
            "prior_pct": None if pg is None else rnd(pg / 100, 2), "prior_per_1m": None if pg is None else _hu0(pg * 100),
            "change_pp": None if pg is None else rnd(rnd(g / 100, 2) - rnd(pg / 100, 2), 2), "prior_missing": miss,
            "prior_assumed_w": sum(x for fid, x in zip(UNIV_IDS, wp) if x and FUND_PAYOUT[fid].get("prior_assumed")),
            **_fwd_income(wp, g)}
def _fwd_income(wp, g):
    """v130: the same weights at each payer's latest annualised rate - the next 12 months if the rates hold - and the
    change from the last 12 months."""
    miss = [fid for fid, x in zip(UNIV_IDS, wp) if x and FUND_PAYOUT[fid]["fwd"] is None]
    fg = None if miss else sum(x * FUND_PAYOUT[fid]["fwd"] for fid, x in zip(UNIV_IDS, wp) if x)
    return {"fwd_pct": None if fg is None else rnd(fg / 100, 2), "fwd_per_1m": None if fg is None else _hu0(fg * 100),
            "fwd_change_pp": None if fg is None else rnd(rnd(fg / 100, 2) - rnd(g / 100, 2), 2), "fwd_missing": miss}

# EACH FUND'S OWN VERSUS (v146, owner 2026-12-06: "Update the funds with 12months ttm vs 12months forward"; "Funds tab").
# The Funds tab sets every paying fund's last 12 months against its next 12 at the latest rate, as the Portfolios tab
# does for each portfolio: the pesos a year on P1,000,000 at each rate and the change between them, from the same
# record; None where no forward rate was found. A non-payer carries zeros.
for _r in FUND_PAYOUT.values():
    _r.update({"per_1m": _hu0(_r["ttm"] * 10000), "fwd_per_1m": None if _r["fwd"] is None else _hu0(_r["fwd"] * 10000),
               "fwd_change_pp": None if _r["fwd"] is None else rnd(_r["fwd"] - _r["ttm"], 2)})

# The universe's macro frontier and the best pure ratio, for the Portfolios chart and
# the "why not simply maximise return" note - the same set B is chosen from. The
# frontier is every bucket's best mix (by the rule's order) that beats every shallower
# bucket on CAGR, thinned to FRONTIER_SPACING with B always kept.
_univ_par, _best_u = [], -1e9
for _dd in sorted(_FRONT_BUCKET):
    _m = _FRONT_BUCKET[_dd]
    if _m[0] > _best_u + 1e-9:
        _univ_par.append(_m); _best_u = _m[0]
UNIV_FRONTIER, _last_u = [], None
_PBU = [round(x * 20) for x in PB_W]
for _m in _univ_par:
    _w = _full_units(_m[4], _m[5])
    if _last_u is None or abs(_m[1]) >= _last_u + FRONTIER_SPACING or _w == _PBU:
        UNIV_FRONTIER.append({"maxdd": abs(_m[1]), "dd": _m[1], "cagr": _m[0],
                              "weights": [x * 5.0 for x in _w]}); _last_u = abs(_m[1])
_brw = [x / 20 for x in _full_units(_BEST_RATIO_M[1][4], _BEST_RATIO_M[1][5])]
UNIV_BEST_RATIO = (_brw, summarise(_brw, "net_macro", UNIV))

# THE UNIVERSE WHAT-IFS (2026-10-21): B RE-CHOSEN by the rule on each alternative
# column, A re-measured on it (A is chosen on the 10-year column, which reads none of the
# near-horizon inputs these change). All six come out of the one search above.
def _wi_entry(k):
    b = _PK[("b", k)].result(); c = _PK[("c", k)].result()
    a = summarise(PA_W, _WI_COL10[k], UNIV)   # A on its own (10-year) view, v80
    return {"b": {"weights": [round(x * 100) for x in b[0]], "cagr": b[2][0], "maxdd": b[2][1]},
            "c": {"weights": [round(x * 100) for x in c[0]], "cagr": c[2][0], "maxdd": c[2][1]},
            "a": {"cagr": a["cagr"], "maxdd": a["maxdd"]}}
WHAT_IF_UNIV = {k: _wi_entry(k) for k in _WI_KEYS if k != "live"}


def _alt_entry(cap):
    out = {}
    for x in "abc":
        if cap == DD_CAP:
            w_, n_, best = {"a": PA_W, "b": PB_W, "c": PC_W}[x], _PK[x].n, _PK[x].best
        else:
            w_, _band, _ = _PKX[(x, cap)].result(); n_, best = _PKX[(x, cap)].n, _PKX[(x, cap)].best
        col_ = "net_10y" if x == "a" else "net_macro"      # each on its own horizon (v80)
        m_ = summarise(w_, col_, UNIV)
        out[x] = {"weights": [round(v * 100) for v in w_], "cagr": m_["cagr"], "maxdd": m_["maxdd"],
                  "vol": m_["vol"], "ret_per_dd": m_["ret_per_dd"], "n_feasible": n_, "best": best,
                  "hormuz_dd": next(r for r in run_scenarios(w_, col_, UNIV)
                                    if r["name"].startswith("Hormuz"))["maxdd"]}
    return out
def ddg_alt():
    """A, B and C at each step, measured when the payload is built (the stress grid comes later)."""
    return {c: _alt_entry(c) for c in sorted(set(DDG_STEPS) | {DD_CAP})}
# The stress size the page quotes. Until v62 only the four-fund what-ifs carried it,
# so the page's sentence fell back to a typed "0.25pp" that nothing tied to this input.
WHAT_IF_UNIV["asia_fee_hi"]["stress_pp"] = ASIA_FEE_STRESS

# ----------------------------------------------------------------------------
# 7. SCENARIO / STRESS GRID
# ----------------------------------------------------------------------------
# Each scenario is an additive shock (pp, annualised over 5y) per fund and a
# vol multiplier, keyed to a live, named risk in the current macro picture.
# Global Dividend carries shocks too (ESTIMATES, 2026-10-21): about half the
# Nasdaq sleeve's hit in each equity row.
SCENARIOS = [
    ("Hormuz escalation", "Already partly running since the late-August tanker strikes. "
     f"This row models the tail: full Strait closure and Brent to ${MACRO['brent_closure']:.0f}+ from "
     f"${MACRO['brent']:.0f}. Global CPI re-accelerates, the Fed is forced to hike, and "
     "multiples compress hardest at the long end.",
     {"ATRPHMM": +0.5, "ATRQIAP": -4.5, "ATRASEQ": -6.5, "ATRGTEC": -7.5, "ATRGLDV": -3.0,
     "ATRGHCP": -2.0, "M_GINF": -2.0, "M_GEO": -5.0, "M_GCT": -6.5, "ATRAMIP": -3.0, "M_GALL": -2.5}, 1.60),
    ("Hawkish repricing", "A second hike on top of the one the dot plot already has "
     f"(median {MACRO['fed_dot_2026']}% for end-2026) - {MACRO['fed_dots_two_more']} of "
     # Bound to the input 2026-10-03: "a 4.1% unemployment rate" was typed, and
     # went stale the day September's report moved it to 4.2%.
     f"{MACRO['fed_dots_participants']} participants see it. The Fed hikes into a "
     f"{MACRO['us_unemployment']}% unemployment rate; duration-heavy growth de-rates.",
     {"ATRPHMM": +0.8, "ATRQIAP": -2.5, "ATRASEQ": -2.0, "ATRGTEC": -5.0, "ATRGLDV": -1.5,
     "ATRGHCP": -1.0, "M_GINF": -2.5, "M_GEO": -3.5, "M_GCT": -4.5, "ATRAMIP": -1.5, "M_GALL": -2.0}, 1.30),
    ("AI capex digestion", "Partly running since 5 Nov: the Nasdaq fell "
     f"{abs(MACRO['nasdaq_5nov_chg_pct']):.2f}% into correction on 5 Nov, and the KOSPI {abs(MACRO['kospi_5nov_chg_pct']):.2f}% "
     f"on 5 Nov and {abs(MACRO['kospi_6nov_chg_pct']):.2f}% on 6 Nov, on fears for the AI build-out, before any earnings "
     f"cut. This row models the cut: the semis order book rolls over and the {MACRO['asia_eps_2026']}% Asia EPS "
     "estimate is cut. Hits the AI supply chain and mega-cap tech together.",
     {"ATRPHMM": 0.0, "ATRQIAP": -3.5, "ATRASEQ": -5.5, "ATRGTEC": -8.0, "ATRGLDV": -1.0,
     "ATRGHCP": 0.0, "M_GINF": -0.5, "M_GEO": -3.5, "M_GCT": -3.0, "ATRAMIP": -2.5, "M_GALL": -1.5}, 1.45),
    ("Disinflation restart", f"Oil mean-reverts to ${MACRO['brent_disinflation']:.0f}, headline CPI falls to 2%, "
     "Fed cuts. The bull case: multiples expand, vol collapses.",
     {"ATRPHMM": -0.9, "ATRQIAP": +2.5, "ATRASEQ": +3.5, "ATRGTEC": +4.5, "ATRGLDV": +1.5,
     "ATRGHCP": +1.0, "M_GINF": +2.0, "M_GEO": +3.5, "M_GCT": +4.5, "ATRAMIP": +2.0, "M_GALL": +2.0}, 0.80),
    # The direction is read, not typed (v94): with the VIX at 28 the curve is below spot, and
    # "drifts up" would have described the opposite of the modelled path.
    ("Grind-on base case", ("Vol settles back to the 19-20 the futures curve priced on " + _dval(VIX_QUOTE_DATE)
                            if MACRO["vix_latest"] > MACRO["vix_fut_dec"] else
                            "Vol drifts up to the 19-20 the futures curve already prices")
     + ", earnings hold, no policy accident. The modelled path.",
     {"ATRPHMM": 0.0, "ATRQIAP": 0.0, "ATRASEQ": 0.0, "ATRGTEC": 0.0, "ATRGLDV": 0.0,
     "ATRGHCP": 0.0, "M_GINF": 0.0, "M_GEO": 0.0, "M_GCT": 0.0, "ATRAMIP": 0.0, "M_GALL": 0.0}, 1.00),
]

def run_scenarios(w, key, u=None):
    Fs, _, C = _univ(u)
    n = len(w)
    rows = []
    for name, desc, shock, volmul in SCENARIOS:
        r = math.fsum(w[i] * (Fs[i][key] + shock[Fs[i]["id"]]) for i in range(n))
        s = [w[i] * Fs[i]["vol"] * volmul for i in range(n)]
        v = math.sqrt(math.fsum(s[i] * s[j] * C[i][j] for i in range(n) for j in range(n)))
        # The horizon scalar belongs here exactly as it does in port_dd(). It was
        # MISSING from 2026-09-07, when the mandate moved to 10 years, until the
        # 2026-09-09 audit: every other drawdown on the page was scaled and these
        # were not, so the stress table understated the tail by a factor of 1.414
        # while sitting next to headline figures that did not. The "Grind-on base
        # case" row - zero shock, 1.0 vol multiplier - is the tell: it must
        # reproduce the headline portfolio exactly, and it did not.
        # Built from the ROUNDED cagr and vol, for the same reason summarise() is:
        # a reader dividing out the printed row must land on the printed drawdown.
        # Computed from raw r and v, two of the ten rows were 0.1 out from their own
        # printed inputs. This is the THIRD place this defect has appeared - the
        # peso figures on 2026-09-03, ret_per_dd on 2026-09-11, and here - each time
        # because the fix was applied where it was found rather than everywhere the
        # pattern occurs. (Audit 2026-09-14.)
        # net + shock added in decimal: as floats, 7.81 - 4.5 is 3.3099999999999996
        r_d = cagr2(w, [Decimal(repr(Fs[i][key])) + Decimal(repr(shock[Fs[i]["id"]])) for i in range(n)])
        v_d = round(v, 2)
        d = -max((port_k(w, u) * v_d - DD_MU * r_d) * DD_HORIZON_SCALAR, 0.0)
        rows.append({"name": name, "desc": desc, "cagr": r_d,
                     "vol": v_d, "maxdd": round(d, 1)})
    return rows

# ----------------------------------------------------------------------------
# 8. SOURCES
# ----------------------------------------------------------------------------
SOURCES = [
    # v145: 3-4 Dec - New York, the VIX, oil and Treasuries on 3 Dec; payrolls, ISM services, claims and FedWatch; Philippine
    # November inflation; Seoul, Tokyo, Manila and the peso on 4 Dec; the Gulf; PortWatch
    ('CEO Economy', 'S&P 500 edges up 0.06% to 7,405.98 as chip stocks surge, 3 Dec 2026',
     'https://ceoeconomy.com/article/nyse-market-close-2026-12-03'),
    ('Yahoo Finance (Reuters)', 'Wall Street ends mixed after US senators grill Nvidia CEO - Nasdaq 24,773.02, Dow 51,156.87, 3 Dec 2026',
     'https://finance.yahoo.com/markets/stocks/articles/wall-st-futures-fall-investors-111841181.html'),
    ('111things (the AP)', 'Nasdaq rises and Dow falls in mixed Dec. 3 market close',
     'https://111things.com/business-economy/nasdaq-dow-us-stock-market-close-december-3-2026/'),
    ('CappNotes', 'Closing Look, Thursday 3 Dec 2026 - the Dow ends a seven-day winning streak; Brent and WTI settles',
     'https://cappnotes.substack.com/p/closing-look-thursday-december-3'),
    ('BBN Times', 'Nasdaq gains 0.34% to 24,773.02 as chipmakers and cybersecurity stocks rally during Jensen Huang testimony',
     'https://bbntimes.com/technology/nasdaq-gains-0-34-to-24-773-02-as-chipmakers-and-cybersecurity-stocks-rally-during-jensen-huang-testimony'),
    ('AD HOC News', 'VIX closed Thursday at 18.46 as payrolls put volatility in focus, 3 Dec 2026',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closed-thursday-at-18-46-as-payrolls-put-volatility-in-focus/70634333'),
    ('StockMarketWatch', 'Market Digest, Thursday 3 Dec 2026 - the VIX 18.46',
     'https://stockmarketwatch.com/digest/2026-12-03'),
    ('JournalArta', 'VIX rises 0.44% to 18.46 after a steep five-day decline, 3 Dec 2026',
     'https://journalarta.com/en/2026/12/04/vix-edges-up-to-18-46-but-stays-below-its-50-day-average/'),
    ('The Nation (Thailand)', 'Brent falls 2.5% on Dec 3 as US oil output hits a record - $92.94; WTI $84.36',
     'https://www.nationthailand.com/news/world/40074244'),
    ('political.org', 'Oil edges higher after sharp drop as Hormuz tanker attacks collide with supply-glut fears - Brent -$2.39 to $92.94',
     'https://political.org/2026/12/03/oil-edges-higher-after-sharp-drop-as-hormuz-tanker-attacks-collide-with-supply-glut-fears/'),
    ('DTN', 'WTI settles below $85 on growing US supplies - January -$2.63 to $84.36, 3 Dec 2026',
     'https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/03/wti-settles-85-growing-us-supplies'),
    ('Rigzone (Bloomberg)', 'Oil falls as traders take profits, 3 Dec 2026',
     'https://www.rigzone.com/news/wire/oil_falls_as_traders_take_profits-03-dec-2026-185235-article/'),
    ('24/7 Wall St.', 'The 10-year Treasury now yields 5.08% - the Treasury\'s curve for 3 Dec (ust_10y_disputed_3dec)',
     'https://247wallst.com/investing/2026/12/04/the-10-year-treasury-now-yields-5-08-raising-the-bar-for-dividend-stocks/'),
    ('CNBC', 'Jobs report November 2026: payrolls drop 6,000, unemployment 4%',
     'https://www.cnbc.com/2026/12/04/jobs-report-november-2026-.html'),
    ('BLS', 'The Employment Situation, November 2026',
     'https://www.bls.gov/news.release/archives/empsit_12042026.htm'),
    ('Babypips', 'US jobs report November 2026: payrolls fall 6,000, September and October revised down 78,000',
     'https://www.babypips.com/news/headline-us-jobs-report-november-2026-payrolls-fall-6000-fed'),
    ('Morningstar', 'November US jobs report: 6,000 fall in payrolls, October revised to 144,000',
     'https://www.morningstar.com/economy/november-us-jobs-report-6000-fall-payrolls-sharply-below-forecasts'),
    ('ISM, via PR Newswire', 'Services PMI at 55.8%; November 2026 ISM Services PMI Report',
     'https://www.prnewswire.com/news-releases/services-pmi-at-55-8-november-2026-ism-services-pmi-report-302955892.html'),
    ('TD Economics', 'U.S. ISM Services Index, November 2026 - new orders 61.9, employment 48.9, prices 68.5',
     'https://economics.td.com/us-ism-non-manufacturing-index'),
    ('FXStreet', 'US initial jobless claims dropped to 181K, week to 28 Nov 2026',
     'https://www.fxstreet.com/news/us-initial-jobless-claims-dropped-to-181k-last-week-202612031339'),
    ('StockAnalysis', 'US jobless claims fall from 191,000 to 181,000 in Thanksgiving week',
     'https://stockanalysis.com/news/jobless-claims-december-3-2026/'),
    ('Bloomingbit', 'Weak November jobs report fails to shake bets on a December Fed hike - FedWatch 92.6% / 7.4%',
     'https://en.bloomingbit.io/feed/news/125915'),
    ('AOL', 'Here\'s what the November jobs report says about the US labor market - FedWatch 88% / 13%',
     'https://www.aol.com/articles/november-jobs-report-says-us-141930000.html'),
    ('Philstar', 'Inflation slows to 7.4 percent in November',
     'https://www.philstar.com/headlines/2026/12/05/2574682/inflation-slows-74-percent-november'),
    ('The Manila Times', 'Inflation slows to 7.4% in Nov - transport 16.1%',
     'https://www.manilatimes.net/2026/12/04/business/%20/inflation-slows-to-74-in-nov/2483541'),
    ('Philstar', 'BSP sees November inflation reaching 7.2%-8.2%',
     'https://www.philstar.com/business/2026/11/28/2573263/bsp-sees-november-inflation-reaching-72-82'),
    ('The Korea Times', "KOSPI's 7-day rally derailed by OpenAI revenue concerns, 4 Dec 2026",
     'https://www.koreatimes.co.kr/economy/20261204/kospis-7-day-rally-derailed-by-openai-revenue-concerns'),
    ('The Korea Herald', 'Seoul shares tumble 5% to end 6-day winning streak, 4 Dec 2026',
     'https://www.koreaherald.com/article/10959575'),
    ('Digital Today', 'KOSPI snaps six-session rally, triggers sell sidecar after 5 percent plunge',
     'https://www.digitaltoday.co.kr/en/view/135323/kospi-snaps-six-session-rally-triggers-sell-sidecar-after-5-pct-plunge'),
    ('MLQ', 'Kospi sinks 5% and Nikkei falls 2.7% as OpenAI report hits AI stocks',
     'https://mlq.ai/news/kospi-sinks-5-and-nikkei-falls-27-as-openai-report-hits-ai-stocks/'),
    ('Jiji Press', 'Nikkei plunges, ends below 60,000 for 1st time in week - 59,944.73, 4 Dec 2026',
     'https://jen.jiji.com/business/markets/2026120404215/'),
    ('Nikkei Indexes', 'Nikkei 225 historical data - 4 Dec 2026 close 59,944.73',
     'https://indexes.nikkei.co.jp/en/nkave/archives/data'),
    ('TradingKey', 'OpenAI revenue news hits AI trade; Kospi closes down 5.02%, Nikkei falls 2.70% (kospi_disputed_4dec)',
     'https://www.tradingkey.com/analysis/stocks/more/262334729-japan-south-korea-stocks-kospi-nikkei-softbank-sk-hynix-samsung-kioxia-tradingkey'),
    ('GMA News', 'PSEi down 1.74% to 5,544.68, 4 Dec 2026',
     'https://www.gmanetwork.com/news/money/economy/1011671/psei-down-1-74-to-5-544-68/story/'),
    ('The Manila Standard', 'Stocks fall on rising growth worries, 4 Dec 2026',
     'https://manilastandard.net/business/business-stocks/314826783/stocks-fall-on-rising-growth-worries.html'),
    ('Business Upturn', 'Philippine shares decline on Friday, PSEi sheds 1.74%',
     'https://businessupturn.com/asia/southeast-asia/philippines/philippine-shares-decline-on-friday-psei-sheds-1-74/'),
    ('Malaya Business Insight', 'Peso snaps five-day slide, gains 9.3 centavos - 64.055, 4 Dec 2026',
     'https://malaya.com.ph/business/business-news/peso-snaps-five-day-slide-gains-9-3-centavos/'),
    ('GMA News', 'Peso inches up to P64.055:$1, 4 Dec 2026',
     'https://www.gmanetwork.com/news/money/economy/1011683/peso-inches-up-to-p64-055-1/story/'),
    ('Gulf News', 'Hormuz turns into war zone: 69 US drones lost, 15 ships hit despite US protection (the New York Times\' report)',
     'https://gulfnews.com/world/mena/hormuz-turns-into-war-zone-69-us-drones-lost-15-ships-hit-despite-us-protection-is-america-losing-its-grip-on-the-strait-1.500769474'),
    ('Business Standard', 'Iran targets ships, downs US drones as Strait of Hormuz fighting escalates',
     'https://www.business-standard.com/world-news/iran-targets-ships-downs-us-drones-as-strait-of-hormuz-fighting-escalates-126120300294_1.html'),
    ('SBS', 'US-Iran clash in the Strait of Hormuz reaches its highest level since summer - US airstrikes every other day',
     'https://news.sbs.co.kr/amp/news.amp?news_id=N1008875539'),
    ('Oilprice', 'Iran claims three more tankers hit mines in Hormuz',
     'https://oilprice.com/Latest-Energy-News/World-News/Iran-Claims-Three-More-Tankers-Hit-Mines-in-Hormuz.html'),
    ('Gulf News', 'Middle East escalates: Iran reports tanker blasts; CENTCOM has turned back 163 vessels',
     'https://gulfnews.com/world/mena/middle-east-tensions-iran-reports-more-tanker-blasts-in-hormuz-saudi-arabia-intercepts-houthi-missile-1.500770828'),
    ('MacroMicro (IMF PortWatch)', 'Strait of Hormuz daily transit calls - 3 on 29 Nov 2026, 7-day average 1.71',
     'https://en.macromicro.me/charts/94482/imf-strait-of-hormuz-number-of-ships-and-transit-volume'),
    ('straits.live', 'How many ships passed through the Strait of Hormuz - 3 on 29 Nov',
     'https://straits.live/today'),
    # v143: 3 Dec - Seoul, Tokyo, Manila and the peso; the VIX's 2 Dec close; China's, Japan's and the euro area's services
    # PMIs; the Gulf
    ('Seoul Economic Daily', 'KOSPI closes up 169.41 points, or 3.17%, at 5,518.27, 3 Dec 2026',
     'https://en.sedaily.com/market/2026/12/03/kospi-closes-up-16941-points-or-317-percent-at-551827'),
    ('SBS', 'KOSPI reclaims 5,500 level with 3.2% gain for sixth straight session, 3 Dec 2026',
     'https://news.sbs.co.kr/english/article.do?news_id=N1008876378'),
    ('The Korea Times', 'KOSPI rises for 6th day to hit 5,500, 3 Dec 2026',
     'https://koreatimes.co.kr/economy/20261203/kospi-rises-for-6th-day-to-hit-5500'),
    ('MLQ', 'Kospi jumps 3.2% to 5,518 as power-equipment stocks surge; Nikkei up 1.6%, 3 Dec 2026',
     'https://mlq.ai/news/kospi-jumps-32-to-5518-as-power-equipment-stocks-surge-nikkei-up-16/'),
    ('Longbridge', 'Japanese stocks close at 61,609, up 977 points, 3 Dec 2026',
     'https://longbridge.com/en/news/307575730'),
    ('Investing.com', 'Japan stocks higher at close of trade; Nikkei 225 up 1.61%, 3 Dec 2026',
     'https://www.investing.com/news/stock-market-news/japan-stocks-higher-at-close-of-trade-nikkei-225-up-161-5063436'),
    ('TradingKey', 'Japan, South Korea stocks extend gains as the KOSPI closes up 3.17%; SoftBank rises nearly 9%, 3 Dec 2026',
     'https://www.tradingkey.com/analysis/stocks/more/262332781-japan-south-korea-stocks-kospi-nikkei-softbank-sk-hynix-samsung-kioxia-tradingkey'),
    ('GMA News', 'PSEi rebounds by 1.87% on bargain hunting, 3 Dec 2026',
     'https://www.gmanetwork.com/news/money/economy/1011569/psei-rebounds-by-1-87-on-bargain-hunting/story/'),
    ('Business Upturn', 'PSEi climbs 1.87% to close at session high of 5,642.88, 3 Dec 2026',
     'https://businessupturn.com/asia/southeast-asia/philippines/psei-climbs-1-87-to-close-at-session-high-of-5-642-88/'),
    ('GMA News', 'Peso dives to P64.148:$1, 3 Dec 2026',
     'https://gmanetwork.com/news/money/economy/1011578/peso-dives-to-p64-148-1/story'),
    ('Philippine Daily Inquirer', 'Peso falls to weakest close in over a month as dollar rallies, 3 Dec 2026',
     'https://business.inquirer.net/623891/peso-falls-to-weakest-close-in-over-a-month-as-dollar-rallies'),
    ('Rates.my, citing Yahoo Finance', 'US stocks today, 3 Dec 2026: the VIX 18.38 at 2 Dec\'s close, -4.6%, its lowest since 11 Nov',
     'https://rates.my/insights/us-stocks-today-3-december-2026'),
    ('Reuters via WHTC', "China's services activity growth quickens, but employment falls, private PMI shows - 51.4 in November",
     'https://whtc.com/2026/12/02/chinas-services-activity-growth-quickens-but-employment-falls-private-pmi-shows/'),
    ('PIQ Markets', 'China services PMI rises to 51.4 in November, employment falls',
     'https://piqmarkets.com/story/china-services-pmi-rises-to-51-4-in-november-employment-falls'),
    ('Reuters via Investing.com', "Japan's services expansion slows to six-month low in November, PMI shows - 50.9",
     'https://www.investing.com/news/economic-indicators/japans-services-expansion-slows-to-sixmonth-low-in-november-pmi-shows-5062975'),
    ('PIQ Markets', 'Japan services PMI falls to 50.9 in November, six-month low',
     'https://piqmarkets.com/story/japan-services-pmi-falls-to-50-9-in-november-six-month-low'),
    ('Reuters via KFGO', 'Euro zone services growth constrained by high costs and political uncertainty, PMI shows - 3 Dec 2026',
     'https://kfgo.com/2026/12/03/euro-zone-services-growth-constrained-by-high-costs-and-political-uncertainty-pmi-shows/'),
    ('PIQ Markets', 'Euro zone services PMI holds at 51.4 as demand stalls again',
     'https://piqmarkets.com/story/euro-zone-services-pmi-holds-at-51-4-as-demand-stalls-again'),
    ('Business Recorder (Reuters, citing Fars)', "Iran's Revolutionary Guards say tanker hit sea mine in Strait of Hormuz, 3 Dec 2026",
     'https://www.brecorder.com/news/40451912/irans-revolutionary-guards-say-tanker-hit-sea-mine-in-strait-of-hormuz-fars-reports'),
    ('Asharq Al-Awsat', "Iran's Revolutionary Guards say tanker hit sea mine in Strait of Hormuz, 3 Dec 2026",
     'https://english.aawsat.com/world/5348529-irans-revolutionary-guards-say-tanker-hit-sea-mine-strait-hormuz'),
    # v141: the same data date - a third print for the VIX's 2 Dec close
    ('StockMarketWatch', "Market Digest, Wednesday 2 Dec 2026 - the VIX -4.57% to 18.38, carried from v143",
     'https://stockmarketwatch.com/digest/2026-12-02'),
    # v140: 1-2 Dec - New York, oil, the VIX, Treasuries, ADP and FedWatch, Seoul, Tokyo, Manila, the peso, the euro area's
    # flash inflation, the World Bank on the Philippines, and the Gulf
    ('Associated Press via WTOP', 'How major US stock indexes fared Wednesday 12/2/2026 - S&P 7,401.26, Nasdaq 24,689.01, Dow 51,257.32',
     'https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-wednesday-12-2-2026'),
    ('The Seattle Times / Associated Press', 'How major US stock indexes fared Wednesday 12/2/2026 - the S&P nearly unchanged, the Dow +0.6%, the Nasdaq -0.4%',
     'https://www.seattletimes.com/business/how-major-us-stock-indexes-fared-wednesday-12-2-2026/'),
    ('Vista Partners', 'Dow hits 51,257 as health care and defensives lead; tech slips on Nvidia scrutiny, 2 Dec 2026',
     'https://vistapglobal.com/dow-hits-51257-as-healthcare-and-defensives-lead-tech-slips-on-nvidia-scrutiny-and-salesforce-sinks-after-the-bell-wednesday-december-2-2026-ant-crm-eprx-evr-googl-ibb-ko-lly-modd/'),
    ('JournalArta', 'Stock market today: Dow gains, Nasdaq falls at the close, 2 Dec 2026',
     'https://journalarta.com/en/2026/12/03/stock-market-today-dow-rises-as-nasdaq-falls-at-the-close/'),
    ('Business Upturn', 'US stocks mixed at close as the Dow rises while the Nasdaq slips - a 15:55 ET print (us_disputed_2dec)',
     'https://businessupturn.com/usa/money/us-markets/us-stocks-mixed-at-close-as-dow-rises-while-nasdaq-slips/'),
    ('The Motley Fool', 'Stock market today, 1 Dec 2026: stocks roar back after a brutal November - S&P 7,404.20 (+0.81%), Nasdaq 24,800.05 (+1.31%)',
     'https://www.fool.com/coverage/stock-market-today/2026/12/01/stock-market-today-dec-1-stocks-roar-back-after-a-brutal-november-is-wall-street-setting-up-for-a-december-rally/'),
    ('Business Upturn', "US stocks rise at close as the Nasdaq leads December's gains, 1 Dec 2026",
     'https://businessupturn.com/usa/money/us-markets/us-stocks-rise-at-close-as-nasdaq-leads-december-gains/'),
    ('The Library', 'United States markets closing report: the Nasdaq leads as chip and AI names surge and oil jumps, 1 Dec 2026',
     'https://thelibraryestate.com/united-states-markets-closing-report-nasdaq-leads-a-higher-close-as-chip-and-ai-names-surge-and-oil-jumps-dec-1-2026/'),
    ('24/7 Wall St.', 'Fear is draining out of the stock market at a pace rarely seen in 36 years - the VIX 19.26 on 1 Dec, -12.3%, its lowest close since 12 Nov',
     'https://247wallst.com/investing/2026/12/02/fear-is-draining-out-of-the-stock-market-at-a-pace-rarely-seen-in-36-years/'),
    ('Saxo', "Stocks stop moving as one - options brief, 2 Dec 2026: the VIX 19.26 at 1 Dec's close",
     'https://www.home.saxo/content/articles/options/stocks-stop-moving-as-one---options-brief---2-december-2026-02122026'),
    ('AD HOC News', 'VIX closes at 18.39 as volatility retreats 4.52%, 2 Dec 2026 - one source (vix_disputed_2dec)',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-18-39-as-volatility-retreats-4-52-prozent/70590806'),
    ('TheStreet', 'Stock market today, 2 Dec 2026 - the VIX 18.37, its lowest close since 11 Nov (vix_disputed_2dec)',
     'https://pro.thestreet.com/stock-market-today/2026-12-02'),
    ('The Circuitry', 'Brent settles at $94.79 and WTI at $86.41 as oil jumps nearly 5%, 1 Dec 2026',
     'https://thecircuitry.to/article/brent-settles-at-9479-and-wti-at-8641-as-oil-jumps-nearly-5-mx57s6w6'),
    ('The Circuitry', 'Brent settles at $95.33 and WTI at $86.99 as oil extends its rally, 2 Dec 2026',
     'https://thecircuitry.to/article/brent-settles-at-9533-and-wti-at-8699-as-oil-extends-its-rally-mx6na76q'),
    ('The Nation (Thailand)', 'Oil gains nearly 5% on 1 December as Hormuz fears mount - February Brent $94.79 (+4.81%), WTI $86.41 (+4.87%)',
     'https://www.nationthailand.com/news/world/40074157'),
    ('Bloomberg, via Rigzone', 'Oil climbs as supply risks intensify - February Brent $95.33 (+0.6%), January WTI $86.99 (+0.7%), a 3.3m-barrel crude build, 2 Dec 2026',
     'https://www.rigzone.com/news/oil_climbs_as_supply_risks_intensify-02-dec-2026-185224-article'),
    ('Newsquawk, via Stocknow', 'Crude wrap: WTI (F7) settles USD 0.58 higher at 86.99/bbl; Brent (G7) settles USD 0.54 higher, 2 Dec 2026',
     'https://stocknow.ai/en/breaking-news/e9vkqhlqconuowm47zz62qv7/crude-wrap-wti-f7-settles-usd-0-58-higher-at-86-99-bbl-brent-g7-settles-usd-0-54'),
    ('CMB News', 'Crude oil prices, 2 Dec 2026: risk premium rebuilds - February Brent 94.68 for 1 Dec (brent_disputed_1dec)',
     'https://commodity-board.com/oil-futures-snap-higher-as-middle-east-risk-premium-rebuilds'),
    ('Reuters, via The Star', 'Oil eases on doubts over Russia-Ukraine peace plan - Brent settled 72 cents lower at US$62.45, 2 Dec 2025 (the year-ago base)',
     'https://www.thestar.com.my/business/2025/12/03/oil-eases-on-doubts-over-russia-ukraine-peace-plan'),
    ('Archyde', '10-year Treasury yield hits 5.06% after job openings jump, 1 Dec 2026',
     'https://www.archyde.com/10-year-treasury-yield-hits-5-06-after-job-openings-jump/'),
    ('Startup Fortune', '10-year Treasury yield jumps back above 5% as job openings hit a two-year high - the 2-year 4.84%, the 30-year 5.41%, 1 Dec 2026',
     'https://startupfortune.com/10-year-treasury-yield-jumps-back-above-5-as-job-openings-hit-two-year-high/'),
    ('CNBC', 'Private companies added 76,000 jobs in November, close to expectations - FedWatch 91.5% a quarter-point, 8.5% a half, 2 Dec 2026',
     'https://www.cnbc.com/2026/12/02/private-companies-added-76000-jobs-in-november-close-to-expectations.html'),
    ('Reuters, via Investing.com', 'US private payrolls increase moderately in November, ADP says - 76k against 80k expected, October revised to 67k',
     'https://www.investing.com/news/economic-indicators/us-private-payrolls-increase-moderately-in-november-adp-says-5061634'),
    ('Squawk News', 'Gold futures climb as softer ADP data weighs on the dollar - FedWatch 100% for a December hike, about 8% on a half-point, 2 Dec 2026',
     'https://squawknews.com/news/1008243-gold-futures-climb-to-3-672-as-softer-adp-data-weighs-on-dollar'),
    ('Seoul Economic Daily', 'KOSPI closes at 5,348.86, up 64.28 points or 1.22%, 2 Dec 2026',
     'https://en.sedaily.com/market/2026/12/02/kospi-closes-at-534886-up-6428-points-or-122-percent'),
    ('PIQ Markets', 'KOSPI ends 1.22% higher, fifth straight winning session, 2 Dec 2026',
     'https://piqmarkets.com/story/kospi-ends-1-22-higher-fifth-straight-winning-session'),
    ('AD HOC News', 'Nikkei 225 closes 0.46% higher as AI shares lead gains - 60,632.73, 2 Dec 2026',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-0-46-prozent-higher-as-ai-shares-lead-gains/70579704'),
    ('The Library', 'Japan markets pre-market briefing: a fifth straight Nikkei gain as AI enthusiasm fades and investors take profits, 3 Dec 2026',
     'https://thelibraryestate.com/japan-markets-pre-market-briefing-fifth-straight-nikkei-gain-as-ai-enthusiasm-fades-and-investors-take-profits-dec-3-2026/'),
    ('The Korea Times', 'Consumer prices up 2.7% in November, in the 2% range for a third month, 2 Dec 2026',
     'https://www.koreatimes.co.kr/economy/20261202/consumer-prices-up-27-in-nov-remain-in-2-range-for-3rd-month'),
    ('Korea JoongAng Daily', 'South Korea inflation eases to 2.7% in November as farm prices fall; core 2.9%',
     'https://www.koreajoongangdaily.com/business/inflation-eases-to-27-in-november-as-agricultural-prices-fall/13001169'),
    ('The Inquirer', 'PSEi extends decline on profit-taking, inflation worries - 5,539.55, -0.52%, 2 Dec 2026',
     'https://business.inquirer.net/623729/psei-extends-decline-on-profit-taking-inflation-worries'),
    ('The Tribune', 'PSEi slips 0.52% as inflation, oil instability weigh, 2 Dec 2026',
     'https://tribune.net.ph/2026/12/02/psei-slips-052-as-inflation-oil-instability-weigh'),
    ('GMA News', 'Peso weakens to near P64 per US dollar - P63.93, 14 centavos weaker, 2 Dec 2026',
     'https://www.gmanetwork.com/news/money/economy/1011455/peso-weakens-to-near-p64-per-us-dollar/story/'),
    ('The Manila Times', 'Peso weakens further; PSEi extends losses - P63.93 from P63.79, 2 Dec 2026',
     'https://www.manilatimes.net/2026/12/03/business/top-business/peso-weakens-further-psei-extends-losses/2482416'),
    ('Malaya Business Insight', 'Peso slips for third straight session to 63.79 per dollar, 1 Dec 2026',
     'https://malaya.com.ph/business/business-news/peso-slips-for-third-straight-session-to-63-79-per-dollar'),
    ('BusinessWorld', 'Peso nears P64 level as strong US data support Fed hike view, 2 Dec 2026',
     'https://bworldonline.com/banking-finance/2026/12/02/798227/peso-nears-p64-level-as-strong-us-data-support-fed-hike-view/'),
    ('BusinessWorld', 'World Bank cuts Philippine growth forecast to 2.5% - from 3.7%; 2027 4.6% from 5.2%, 2 Dec 2026',
     'https://bworldonline.com/top-stories/2026/12/02/798310/world-bank-cuts-philippine-growth-forecast-to-2-5/'),
    ('Rappler', 'World Bank lowers Philippine growth forecast to 2.5% for 2026 - Philippines Economic Update, December 2026',
     'https://www.rappler.com/business/economy/world-bank-philippines-economic-update-december-2026-edition/'),
    ('Eurostat', 'Euro area annual inflation down to 3.7% - November flash, from 4.0% in October; core 2.4%, energy 18.1%, 1 Dec 2026',
     'https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-01122026-ap'),
    ('FourWeekMBA', 'Eurozone inflation cools to 3.7% as energy slows to 18.1%, 1 Dec 2026',
     'https://fourweekmba.com/ai-eurozone-inflation-cools-to-3-7-as-energy-slows-to-18-1/'),
    ('ABC News', "Iran live updates - a US official calls Iran's claims of ships struck in the Strait false; Trump says the US is not looking for an agreement, 1-2 Dec 2026",
     'https://abcnews.com/International/live-updates/iran-live-updates-centcom-claims-strike-iranian-minelaying/?id=138525913'),
    ('Al Jazeera', 'Iran war live: tanker attacked in the Hormuz Strait as energy threats continue, 2 Dec 2026',
     'https://www.aljazeera.com/news/liveblog/2026/12/2/iran-war-live-saudi-arabia-qatar-sign-defence-pact-for-joint-coordination'),
    ('HNGN', 'Trump rules out Iran deal as a projectile hits a Hormuz tanker, 2 Dec 2026',
     'https://www.hngn.com/articles/274022/20261202/trump-rules-out-iran-deal-projectile-hits-hormuz-tanker.htm'),
    ('Arab News', 'Saudi air defenses intercept Houthi missiles targeting the Riyadh and Jazan regions, 1 Dec 2026',
     'https://www.arabnews.com/saudi-arabia/saudi-air-defenses-intercept-houthi-missiles-targeting-riyadh-jazan-regions-3014821'),
    ('Al Arabiya', 'Saudi air defenses intercept two Houthi cruise missiles, six drones, coalition says, 1 Dec 2026',
     'https://english.alarabiya.net/News/middle-east/2026/12/01/saudi-air-defenses-intercept-two-houthi-cruise-missiles-six-drones-coalition-says'),
    # v112: the six-month evidence for the budget gauge
    ("Dow Jones, via Morningstar", "EIA sees global oil stock builds in the fourth quarter - builds of 3.5 mb/d in the first half of 2027, Brent below $90 in the second quarter, 10 Nov 2026",
     "https://www.morningstar.com/news/dow-jones/2026111012360/eia-sees-global-oil-stock-builds-in-fourth-quarter"),
    ("TheStreet", "Fed rate hike fears grow ahead of December meeting - FedWatch odds of hikes in January and March 2027, Nov 2026",
     "https://www.thestreet.com/fed/fed-rate-hike-fears-december-inflation-2027"),
    ("BusinessMirror", "'50-bps rate hike still needed in December' - BSP's 17 Dec meeting, 11 Nov 2026",
     "https://businessmirror.com.ph/2026/11/11/50-bps-rate-hike-still-needed-in-december/"),
    ("Daily Tribune", "BSP tightening cycle likely not over - BPI sees at least 25bp in December, 25 Oct 2026",
     "https://tribune.net.ph/2026/10/25/bsp-tightening-cycle-likely-not-over-bpi"),
    ("Rigzone", "Oil rises with Iran attack report - Brent +1.3% to $115.32, WTI +2.9% to $102.78, 28 Oct 2026",
     "https://www.rigzone.com/news/oil_rises_with_iran_attack_report_israeli_election_in_focus-28-oct-2026-184958-article"),
    ("CNBC", "Oil prices rise as U.S. reportedly tells Gulf countries to prepare for Iran strikes after midterm elections (citing the Wall Street Journal), 28 Oct 2026",
     "https://www.cnbc.com/2026/10/28/oil-price-today-wti-brent-hormuz.html"),
    ("The Hill", "Oil prices climb as Trump, Pentagon mull fresh strikes on Iran, 28 Oct 2026",
     "https://thehill.com/policy/energy-environment/6136014-oil-gas-prices-surge-reports-fresh-iran-strikes-white-house/"),
    ("The National", "Oil prices up due to Houthi strikes and US threat to renew Iran war, 28 Oct 2026",
     "https://thenationalnews.com/business/energy/2026/10/28/oil-prices-up-due-to-houthi-strikes-and-us-threat-to-renew-iran-war"),
    ("Federal Reserve", "Federal Reserve issues FOMC statement - target range held at 3.75-4.00%, Cook and Hammack for a hike, 28 Oct 2026",
     "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm"),
    ("CNBC", "Fed holds rates steady, 10-2, two officials for a hike, 28 Oct 2026",
     "https://www.cnbc.com/2026/10/28/fed-interest-rate-decision-october-2026.html"),
    ("CNBC", "Stock market news for 28 Oct 2026 - S&P +0.28% to 7,743.98, Nasdaq +0.27% to 26,549.85, Dow +0.19% to 52,475.10",
     "https://www.cnbc.com/2026/10/27/stock-market-today-live-updates.html"),
    ("Associated Press via KRMG", "How major US stock indexes fared Wednesday 10/28/2026 - S&P +21.38, Nasdaq +72.04, Dow +97.53",
     "https://krmg.com/2026/10/28/how-major-us-stock-indexes-fared-wednesday-10-28-2026/"),
    ("ABC News", "Federal Reserve holds interest rates steady as midterm elections loom - FedWatch 85% for a December hike, 28 Oct 2026",
     "https://abcnews.com/Business/federal-reserve-set-issue-interest-rate-decision-midterm/story?id=137599228"),
    ("Kiplinger", "October Fed meeting live - 85% priced for a December hike, 28 Oct 2026",
     "https://www.kiplinger.com/investing/live/fed-meeting-updates-and-commentary-october-2026"),
    ("DTN", "WTI near $100 ahead of Hormuz diplomacy and the Fed - December WTI -$1.86 (-1.83%) to settle at $99.90, 27 Oct 2026",
     "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/10/27/wti-100-ahead-hormuz-diplomacy-fed"),
    ("AD HOC News", "Nikkei 225 closes 686 points higher as Kioxia leads chips - 63,954.19, 28 Oct 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-686-points-higher-as-kioxia-leads-chips/70425452"),
    ("Il Sole 24 Ore", "Tokyo: the Nikkei closes up 1.08%, the Wall Street effect boosts tech, 28 Oct 2026",
     "https://en.ilsole24ore.com/art/tokyo-stock-exchange-nikkei-closes-up-108-per-cent-wall-street-effect-boosts-tech-sector-AJ5waXwB"),
    ("AD HOC News", "Nikkei 225 gains 1.7 percent as the AI rally extends - 63,268.37 (+1,078.72), 27 Oct 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-gains-1-7-percent-as-ai-rally-extends-after-close/70422671"),
    ("CNBC", "Oil today, 27 Oct 2026 - Brent -1.7% to settle at $113.88, WTI $99.90, on Iran diplomacy",
     "https://www.cnbc.com/2026/10/27/oil-today-iran-us-crude-wti-brent-trump.html"),
    ("The Nation (Thailand)", "Brent drops US$1.93 a barrel on October 27 amid Iran talks",
     "https://www.nationthailand.com/news/world/40072812"),
    ("Sprague Energy", "27 Oct 2025 - December Brent settled down 32 cents at $65.62, WTI $61.31 (the year-ago base)",
     "https://www.spragueenergy.com/framework-agreed-to-avoid-100-u-s-tariffs-on-chinese-goods/"),
    ("Oil and Gas 360 / Investing.com (Reuters)", "Oil settles lower as OPEC plans to increase oil output - Brent $65.62, 27 Oct 2025",
     "https://www.oilandgas360.com/oil-settles-lower-as-opec-plans-to-increase-oil-output/"),
    ("The Philippine Star", "Peso rebounds 14.5 cents to P64.025 vs dollar, 28 Oct 2026",
     "https://www.philstar.com/business/2026/10/28/2566343/peso-rebounds-145-cents-p64025-vs-dollar"),
    ("Daily Tribune", "Peso rebounds, but stays above P64; PSEi slumps - 64.025 and 5,653.55, 28 Oct 2026",
     "https://tribune.net.ph/2026/10/28/peso-rebounds-but-stays-above-p64-psei-slumps"),
    ("Philippine Daily Inquirer", "Inflation fears drag PSEi down 1.87% - 5,653.55, 28 Oct 2026",
     "https://business.inquirer.net/618558/inflation-fears-drag-psei-down-1-87"),
    ("Newsis", "KOSPI closes 6.63% higher - 6,012.44 (+374.10), 28 Oct 2026",
     "https://www.newsis.com/view/NISI20261028_0021508701"),
    ("SBS Biz", "KOSPI back above 6,000 after ten sessions, +6.63% to 6,012.44, 28 Oct 2026",
     "https://biz.sbs.co.kr/article/20000342741"),
    ("SK hynix", "SK hynix announces 3Q26 financial results - operating profit KRW 83.3tn, ~KRW 100tn of 2026 shareholder returns",
     "https://news.skhynix.com/en/q3-2026-business-results/"),
    ("investingLive", "SK Hynix Q3 operating profit beats at 83tn won, unveils 100tn won shareholder payout plan",
     "https://investinglive.com/stocks/sk-hynix-q3-operating-profit-beats-at-83tn-won-unveils-100tn-won-shareholder-payout-plan/"),
    # ---- added 2026-10-10, the 7-9 Oct roll ----
    ("KTVB / Associated Press", "How major US stock indexes fared Wednesday 10/7/2026 - S&P -0.2%, Dow -0.7%, Nasdaq -0.2%",
     "https://www.ktvb.com/article/syndication/associatedpress/how-major-us-stock-indexes-fared-wednesday-1072026/616-452f0082-36eb-4068-ac36-10d6db740e41"),
    ("La Nacion / Associated Press", "How major US stock indexes fared Thursday 10/8/2026 - S&P 7765.36 (-36.41), Nasdaq 27193.34 (-345.35), Dow 51231.64 (+51.77)",
     "https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-thursday-1082026-nid08102026/"),
    ("TheStreet", "Stock market today, 9 Oct 2026 - S&P 7811.54 (+46.18), Nasdaq 27366.17 (+172.83), Dow 51655.01 (+423.37)",
     "https://www.thestreet.com/stock-market-today/stock-market-today-dow-jones-sp-500-nasdaq-updates-oct-09-2026"),
    ("CNBC", "10-year Treasury yield backs off from 24-year high after solid bond auction - 5.3% auction, 80.3% indirect, 7 Oct 2026",
     "https://www.cnbc.com/2026/10/07/treasury-yields-auction-fomc-minutes.html"),
    ("MarketScreener", "US 10-year yield backs away from 24-year high after note sale - intraday 5.365%, 30-year 5.733%, 7 Oct 2026",
     "https://www.marketscreener.com/news/us-10-year-yield-back-away-from-24-year-high-after-treasury-note-sale-ce785ddedd8ef224"),
    ("CNBC", "Treasury yields steady as traders wrap up volatile week - 2-year 4.789%, 30-year 5.60%, 9 Oct 2026",
     "https://www.cnbc.com/2026/10/09/us-treasurys-bond-yields-midterms.html"),
    ("ETF Trends / Advisor Perspectives", "Treasury yields snapshot, 9 Oct 2026 - 10-year 5.24% on the Treasury par curve (provisional here until FRED)",
     "https://www.etftrends.com/fixed-income-content-hub/treasury-yields-snapshot-october-9-2026/"),
    ("Federal Reserve", "Minutes of the FOMC, 15-16 September 2026, released 7 Oct 2026",
     "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261007a.htm"),
    ("Bloomberg", "Fed minutes show officials all backed September hike; most see another by year-end, 7 Oct 2026",
     "https://www.bloomberg.com/news/articles/2026-10-07/fed-minutes-show-hawkish-unity-behind-september-rate-hike"),
    ("CNBC", "Oil prices jump as Iran steps up tanker attacks, hurricane threatens US Gulf production - Brent $104.28 (+4%), WTI $91.49 (+3.6%), 8 Oct 2026",
     "https://www.cnbc.com/2026/10/08/oil-prices-today-brent-wti-hormuz.html"),
    ("Business Recorder / Reuters", "Oil prices settle higher - Brent $104.72 (+0.44), WTI $91.85 (+0.36), Isaias shuts over 70% of US Gulf output, 9 Oct 2026",
     "https://brecorder.com/news/40443543/oil-prices-settle-higher"),
    ("Yahoo Finance / Bloomberg", "Oil edges higher on Iran strike options report and storm impact - Brent closed near $100, 7 Oct 2026 (the withheld session)",
     "https://finance.yahoo.com/energy/articles/oil-edges-higher-iran-strike-220255409.html"),
    ("Sprague Energy", "The crude market reacts to the Israel-Hamas ceasefire - December Brent $65.22 on 9 Oct 2025, the year-ago base",
     "https://www.spragueenergy.com/the-crude-market-reacts-to-the-israel-and-hamas-ceasefire-agreement/"),
    ("BusinessWorld", "Peso plunges to new all-time-low close - P62.90 from P62.75, past P62.86 of 14 Sep; 62.925 intraday still the trough, 8 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/08/785623/peso-plunges-to-new-all-time-low-close-on-contagion-oil-supply-fears/"),
    ("radar.ph", "Peso rebounds from new low as PSEi gains 90 points - P62.801, PSEi 5700.99, 9 Oct 2026",
     "https://radar.ph/peso-rebounds-from-new-low-as-psei-gains-90-points-october-9-2026/"),
    ("radar.ph", "Peso plummets to new historic low - P62.90; PSEi -126.30 to 5610.39, 8 Oct 2026",
     "https://radar.ph/breaking-peso-plummets-to-new-historic-low-october-8-2026/"),
    ("Tribune", "PSEi rebounds 1.05% after inflation-driven selloff - 5736.69, peso P62.750, 7 Oct 2026",
     "https://tribune.net.ph/2026/10/07/psei-rebounds-105-after-inflation-driven-selloff"),
    ("Il Sole 24 Ore", "Tokyo: the Nikkei closes down 0.02% at 69,030.92, 9 Oct 2026",
     "https://en.ilsole24ore.com/art/tokyo-stock-exchange-nikkei-index-closes-up-002-per-cent-AJg9qMeB"),
    ("Korea JoongAng Daily", "Kospi closes down 2.62% to 6,625.93, a third day of losses on inflation worries, 8 Oct 2026",
     "https://www.koreajoongangdaily.com/business/kospi-closes-down-262-to-continue-slide-to-third-day-on-inflation-worries/12911756"),
    ("Seoul Economic Daily", "Samsung Electronics Q3 operating profit tops 100 trillion won for the first time - 107.4tn, 8 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/08/samsung-electronics-posts-record-107-trillion-won-quarterly"),
    ("TSMC", "September 2026 revenue report - NT$511.86bn, +54.6% y/y",
     "https://pr.tsmc.com/english/news/3343"),
    ("FXStreet / University of Michigan", "Consumer sentiment 46.3 in October (preliminary); 1-year inflation expectations 4.7%, 5-year 3.5%, 9 Oct 2026",
     "https://www.fxstreet.com/news/uom-consumer-sentiment-index-expected-to-decline-in-october-amid-high-oil-prices-202610091000"),
    ("Admiral Markets", "US CPI September 2026 preview - release 14 Oct, 3.7% headline consensus",
     "https://admiralmarkets.com/analytics/traders-blog/us-cpi-preview-september-2026-forecasts-and-the-core-cpi-outlook"),
    ("Rothschild & Co", "France: fiscal pressure - OAT-Bund spread near 140bp, 2026 deficit 5.4%, October 2026",
     "https://www.rothschildandco.com/en-us/newsroom/insights/2026/10/wm-strategy-blog-france-fiscal-pressure/"),
    ("Al Hurra / Reuters", "Tanker attacks spread inside the Gulf as Hormuz traffic hits a two-month low - at least 12 tankers attacked 28 Sep-5 Oct",
     "https://alhurra.com/en/45443"),
    ("Al Jazeera / UKMTO", "Tanker hit by multiple projectiles off the north coast of Qatar, casualties reported, 7 Oct 2026",
     "https://www.aljazeera.com/news/2026/10/8/tanker-hit-by-multiple-projectiles-off-north-coast-of-qatar-ukmto-says"),
    ("NBC News", "Trump's pledge not to strike Iran before the midterms fails to soothe oil markets, 8 Oct 2026",
     "https://www.nbcnews.com/business/energy/oil-prices-stocks-trump-iran-rcna602248"),
    ("Straits Daily Brief", "Strait of Hormuz status, 7 Oct 2026 - 206 vessels holding position; PortWatch 4 transits on 4 Oct",
     "https://straits.live/briefs/2026-10-07"),
    ("FRED (St. Louis Fed)", "VXVCLS - Cboe 3-month volatility index: 17.72 on 7 Oct 2026, the VIX3M test of the re-quoted curve; 19.60 on 19 Oct",
     "https://fred.stlouisfed.org/series/VXVCLS"),
    ("Investing.com", "CBOE Volatility Index historical data - 15.08 (7 Oct), 15.41 (8 Oct), 14.84 (9 Oct), 15.21 (12 Oct, +2.49%), 16.87 (14 Oct, +10.48%), 19.99 (16 Oct), 18.44 (19 Oct, -7.75%)",
     "https://www.investing.com/indices/volatility-s-p-500-historical-data"),
    # ---- added 2026-10-07, the 5-6 Oct roll ----
    ("Philippine Statistics Authority", "Summary Inflation Report, September 2026 - headline 7.2%, core 4.7%, food 6.7%, transport 14.6%, bottom 30% of households 9.0%",
     "https://psa.gov.ph/content/summary-inflation-report-consumer-price-index-2018100-september-2026"),
    ("BusinessWorld", "Philippine inflation heats up to 3-year high - 7.2% in September against a 6.7% poll median, 6 Oct 2026",
     "https://bworldonline.com/top-stories/2026/10/06/784925/philippine-inflation-heats-up-to-3-year-high/"),
    ("BusinessWorld", "Peso sinks as euro zone woes, inflation fears dent sentiment - P62.771 from P62.621, 6 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/06/785004/peso-sinks-as-euro-zone-woes-inflation-fears-dent-sentiment/"),
    ("radar.ph", "Peso resets gains as PSEi gains 114 points - PSEi 5,743.21, peso P62.621, 5 Oct 2026",
     "https://radar.ph/peso-resets-gains-as-psei-gains-114-points-october-5-2026/"),
    ("Philippine Daily Inquirer", "Inflation jump drags PSEi down to 5,677 - 5,677.12, -66.09 (-1.15%), 6 Oct 2026",
     "https://business.inquirer.net/614535/inflation-jump-drags-psei-down-to-5677"),
    ("BusinessMirror", "Investors sought higher returns on inflation bet - T-bills 5.667% / 5.971% / 6.214%, 5 Oct 2026 auction",
     "https://businessmirror.com.ph/2026/10/05/investors-sought-higher-returns-on-inflation-bet/"),
    ("CNBC", "10-year Treasury yield rises to fresh 2002 high to start the week - 5.349%, 5 Oct 2026",
     "https://www.cnbc.com/2026/10/05/treasury-yields-bonds-fed-rates.html"),
    ("CNBC", "Treasury yields slide as surge to multiyear highs cools - 2-year 4.80%, 30-year 5.659%, 6 Oct 2026",
     "https://www.cnbc.com/2026/10/06/treasury-yields-fed-fomc-minutes.html"),
    ("Bloomberg", "Treasury yields hit 24-year highs as long bonds extend selloff - 30-year near 5.7%, 5 Oct 2026",
     "https://www.bloomberg.com/news/articles/2026-10-05/treasuries-slump-pushes-long-end-yields-to-fresh-24-year-highs"),
    ("Benzinga / CME FedWatch", "October Fed hike odds fall to 21.6%; December 86.2%, 6 Oct 2026",
     "https://www.benzinga.com/markets/economic-data/26/10/62185721/jim-cramer-says-interest-rates-can-fall-too-as-october-fed-hike-odds-fall-to-21-6-heres-what-traders-are-betting-on"),
    ("ISM via PR Newswire", "Services PMI at 54.9%, September 2026 - prices 74.0%, from 55.4% and 72.6% in August",
     "https://www.morningstar.com/news/pr-newswire/20261005la62389/services-pmi-at-549-september-2026-ism-services-pmi-report"),
    ("Mankato Free Press / AP", "How major US stock indexes fared Tuesday 10/6/2026 - S&P 7818.93 (record), Nasdaq 27599.79 (record), Dow 51521.28",
     "https://www.mankatofreepress.com/news/business/how-major-us-stock-indexes-fared-tuesday-10-6-2026/article_f884ef77-b48c-5fa7-9f66-ff8a954a52cb.html"),
    ("Yahoo Finance / Zacks", "Stock Market News for Oct 6, 2026 - VIX up 1.4% to 15.52 (5 Oct session)",
     "https://finance.yahoo.com/markets/stocks/articles/stock-market-news-oct-6-054400913.html"),
    ("Yahoo Finance / Zacks", "Stock Market News for Oct 7, 2026 - VIX down 3.29% to 15.01 (6 Oct session)",
     "https://finance.yahoo.com/markets/stocks/articles/stock-market-news-oct-7-074400333.html"),
    ("Rigzone / Bloomberg", "Oil slides on Saudi price cut - Brent December settled $100.32, -1.9%, 5 Oct 2026",
     "https://www.rigzone.com/news/oil_slides_on_saudi_price_cut-05-oct-2026-184777-article"),
    ("Bloomberg", "Saudis cut flagship oil price to Asia to lowest in six years - November Arab Light $5 below, from $2 below",
     "https://www.bloomberg.com/news/articles/2026-10-05/saudis-cut-flagship-oil-price-to-asia-to-lowest-in-six-years"),
    ("Fortune", "Current price of oil as of 7 Oct 2026 - Brent $101.51, +93 cents (recovers the 6 Oct settle of $100.58)",
     "https://fortune.com/article/price-of-oil-10-07-2026/"),
    ("EnergyNow", "Oil slides more than 2% as recovering Gulf exports and emergency stock release ease supply fears - WTI settled $89.43 on 5 Oct; G7 100m-barrel release",
     "https://energynow.com/2026/10/oil-slides-more-than-2-as-recovering-gulf-exports-and-emergency-stock-release-ease-supply-fears/"),
    ("Bloomberg", "Key Saudi pipeline flows at 5.8 million barrels, minister says, 6 Oct 2026",
     "https://www.bloomberg.com/news/articles/2026-10-06/key-saudi-pipeline-flows-at-5-8-million-barrels-minister-says"),
    ("Bloomberg", "Iran increases tanker attacks in Hormuz as oil shipments near pre-war levels - UKMTO: nine attacks in October by the 6th, 18 in September",
     "https://www.bloomberg.com/news/articles/2026-10-06/iran-ramps-up-ship-attacks-in-hormuz-as-oil-and-gas-flows-climb"),
    ("Gulf News", "Iran's president says talks with the US 'meaningless', 6 Oct 2026",
     "https://gulfnews.com/world/mena/us-iran-war-tehran-rejects-military-solution-saudi-led-coalition-backs-yemen-offensive-against-houthis-1.500698388"),
    ("Straits Daily Brief", "Strait of Hormuz status, 6 Oct 2026 - 242 vessels holding position; IRGC turned a tanker back off Khasab on 5 Oct",
     "https://straits.live/briefs/2026-10-06"),
    ("Edge Consultancy", "Asia market wrap 6 October 2026 - Nikkei 70,683.98, its first close above 70,000 since 1 July",
     "https://edgeconsultancykw.com/asia-market-wrap-6-october-2026/"),
    ("Seoul Economic Daily", "KOSPI closes down 0.89% at 6,941.39 - Samsung -1.45%, SK Hynix -3.69%, 6 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/06/kospi-closes-down-089-percent-at-694139"),
    # ---- added 2026-10-07, the market-trend channel ----
    ("PortfoliosLab", "Invesco QQQ monthly total returns, 2025-2026 (Nasdaq-100 trend; 2025 compounds to 20.77%)",
     "https://portfolioslab.com/symbol/QQQ"),
    ("PortfoliosLab", "iShares Global Tech ETF (IXN) monthly total returns, 2025-2026 (global technology trend)",
     "https://portfolioslab.com/symbol/IXN"),
    ("Nasdaq", "Nasdaq-100 index factsheet, 30 Sep 2026 - Q2 +27.74%, Q3 +0.58% (trend cross-check)",
     "https://indexes.nasdaqomx.com/docs/FS_XNDX.pdf"),
    ("Schroders", "Quarterly markets review Q4 2025 - MSCI AC Asia ex Japan +4.3% in US dollars",
     "https://www.schroders.com/en/global/individual/insights/quarterly-markets-review---q4-2025/"),
    ("Schroders", "Quarterly markets review Q2 2026 - MSCI Asia ex Japan +27.7% in US dollars",
     "https://www.schroders.com/en/global/individual/insights/quarterly-markets-review---q2-2026/"),
    ("Schroders", "Monthly markets review August 2026 - MSCI AC Asia ex Japan +3.3%",
     "https://www.schroders.com/en-us/us/institutional/insights/monthly-markets-review---august-2026/"),
    ("Schroders", "Monthly markets review July 2026 - MSCI AC Asia ex Japan -3.2% in US dollars",
     "https://www.schroders.com/en/global/individual/insights/monthly-markets-review---july-2026/"),
    ("Schroders", "Quarterly markets review Q3 2026 - MSCI AC Asia ex Japan 'a slight decline' in the quarter",
     "https://www.schroders.com/en-gb/uk/intermediary/insights/quarterly-markets-review---q3-2026/"),
    ("Shikhara", "From the CIO's Desk, Asia Quarterly Q1 2026 - MSCI AC Asia ex Japan -1.13% in USD",
     "https://shikhara.com/from-the-cios-desk-asia-quarterly-q1-2026/"),
    ("Shikhara", "From the CIO's Desk, Asia Insights July 2026 - MSCI AC Asia ex Japan -3.18% in USD",
     "https://shikhara.com/from-the-cios-desk-asia-insights-july-2026/"),
    ("MSCI", "MSCI AC Asia ex Japan Index factsheet (USD), 30 Sep 2026 - one month -0.25%",
     "https://www.msci.com/documents/10199/255599/msci-ac-asia-ex-japan-index-usd-net.pdf"),
    ("BlackRock iShares", "iShares MSCI All Country Asia ex Japan ETF (AAXJ) - 3-month 25.73%, the trend's alternative Asia figure",
     "https://www.ishares.com/us/products/239601/ishares-msci-all-country-asia-ex-japan-etf"),
    ("Moskowitz, Ooi and Pedersen", "Time series momentum, Journal of Financial Economics 104(2), 2012 - trends persist about a year, then partly reverse",
     "https://doi.org/10.1016/j.jfineco.2011.11.003"),
    # ---- added 2026-10-03, the 2 Oct roll ----
    ("CNBC", "September 2026 jobs report - payrolls +29k vs 84k consensus, unemployment 4.2%, August revised to +133k, July to -10k",
     "https://www.cnbc.com/2026/10/02/jobs-report-september-2026.html"),
    ("CNBC", "Traders see little chance of an October hike - CME FedWatch 17% after the payrolls, 2 Oct 2026",
     "https://www.cnbc.com/2026/10/02/fed-rate-hike-odds-decline-after-september-jobs-report.html"),
    ("CNBC", "Treasury yields fall from multiyear highs - 10-year intraday 5.342%, highest since 3 April 2002, 1 Oct 2026",
     "https://www.cnbc.com/2026/10/01/us-treasury-bond-yield.html"),
    ("CNBC", "10-year Treasury yield ticks higher despite weak jobs report - 10-year 5.281%, 2-year 4.839%, 30-year 5.629%, 2 Oct 2026",
     "https://www.cnbc.com/2026/10/02/treasury-yields-bonds-nonfarm-payrolls.html"),
    ("CNBC", "10-year yield higher as traders look past inflation data - 30-year 5.632%, 30 Sep 2026",
     "https://www.cnbc.com/2026/09/30/treasury-yields-bonds-selloff.html"),
    ("FRED (St. Louis Fed)", "DGS10 - 10-year constant maturity: 5.24 (28 Sep), 5.26 (29 Sep), 5.29 (30 Sep), 5.28 (2 Oct), 5.31 (5 Oct), 5.27 (6 Oct), 5.28 (7 Oct), 5.22 (8 Oct) 2026",
     "https://fred.stlouisfed.org/series/DGS10"),
    ("FRED (St. Louis Fed)", "FEDTARMD - FOMC projections, median federal funds rate: 4.1 for 2026 and 2027, 3.9 for 2028, 3.6 for 2029 (September 2026 SEP)",
     "https://fred.stlouisfed.org/series/FEDTARMD"),
    ("FRED Blog", "FOMC Summary of Economic Projections, September 2026 - the median at 4.1% through 2027, 3.9% by end-2028",
     "https://fredblog.stlouisfed.org/2026/09/fomc-summary-of-economic-projections-september-2026/"),
    ("Yahoo Finance / BEA", "August 2026 PCE - headline 3.4% y/y vs 3.7% expected, core 3.0% vs 3.3%",
     "https://finance.yahoo.com/economy/policy/articles/u-core-pce-inflation-rises-132052964.html"),
    ("Eurostat", "Euro area annual inflation up to 3.8% - September 2026 flash, energy 18.8%",
     "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-02102026-ap"),
    ("The Japan Times", "Tankan Q3 2026 - large manufacturers +24 from +22, sixth straight rise",
     "https://www.japantimes.co.jp/business/2026/10/01/companies/tankan-better-sentiment/"),
    ("WTOP / Associated Press", "How major US stock indexes fared Friday 10/2/2026 - S&P 7722.72, Nasdaq 27190.86 (record), Dow 51176.96",
     "https://wtop.com/news/2026/10/how-major-us-stock-indexes-fared-friday-10-2-2026"),
    ("Yahoo Finance / Zacks", "Stock Market News for Sep 30, 2026 - VIX down 0.2% to 16.04 (29 Sep session)",
     "https://sg.finance.yahoo.com/news/stock-market-news-sep-30-071000168.html"),
    ("Investing.com", "S&P 500 VIX futures contracts board - Oct 18.65, Nov 19.21, Dec 19.35, Jan 20.38, 2 Oct 2026",
     "https://www.investing.com/indices/us-spx-vix-futures-contracts"),
    ("Yahoo Finance / Reuters", "Oil prices settle down on signs Middle East exports recovering - Brent $102.59, WTI $89.38, 29 Sep 2026",
     "https://finance.yahoo.com/energy/articles/oil-prices-rise-second-session-003313319.html"),
    ("Tokenpost / Reuters", "Brent crude settles at $102.31 after 4.4% gain - December contract, 1 Oct 2026",
     "https://www.tokenpost.com/news/investing/26265"),
    ("EnergyNow", "Oil ends volatile week mixed - Brent $102.25, WTI $91.11, SPR's final 40m barrels, 2 Oct 2026",
     "https://energynow.com/2026/10/oil-ends-volatile-week-mixed-as-emergency-reserve-release-knocks-wti-lower-but-brent-holds-above-102/"),
    ("CNBC", "OPEC+ opts for modest hike - Brent closed $64.53 on 3 Oct 2025, the year-ago base",
     "https://www.cnbc.com/2025/10/05/opec-raises-oil-production-again-with-modest-a-hike-from-november.html"),
    ("gCaptain / Bloomberg", "JPMorgan and Goldman see Mideast oil flows near pre-war levels - Goldman 23.3 mb/d, JPM crude 17.5 mb/d (98%), products 58%",
     "https://gcaptain.com/jpmorgan-and-goldman-see-mideast-oil-flows-near-pre-war-levels/"),
    ("ABC News / AP", "Rubio orders visiting Iranian UN delegation to leave NYC ahead of schedule, 30 Sep 2026",
     "https://abcnews.com/US/wireStory/rubio-orders-visiting-iranian-delegation-leave-nyc-ahead-136908428"),
    ("Straits Daily Brief", "Strait of Hormuz status, 2 Oct 2026 - 147 vessels holding position; PortWatch 1 transit on 27 Sep",
     "https://straits.live/briefs/2026-10-02"),
    ("radar.ph", "Peso rebounds sharply as PSEi holds near 5,600 - P62.535, PSEi 5,629.03, 2 Oct 2026",
     "https://radar.ph/peso-rebounds-sharply-as-psei-holds-near-5600-october-2-2026/"),
    ("Tribune", "BSP sees September inflation rising to within 6.4 to 7.4%, 30 Sep 2026",
     "https://tribune.net.ph/2026/09/30/bsp-sees-september-inflation-rising-to-within-64-to-74-2"),
    ("Seoul Economic Daily", "KOSPI reclaims 7,000 as Samsung Electronics rebounds late - 7,003.74, 2 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/02/kospi-reclaims-7000-as-samsung-electronics-rebounds-late"),
    ("Xinhua", "Tokyo stocks end lower on profit-taking - Nikkei 68,309.46, 2 Oct 2026",
     "https://english.news.cn/asiapacific/20261002/15332f987dcb40cba0dc62de276864ef/c.html"),
    ("Federal Reserve", "FOMC statement, 29 July 2026 - target range 3.50-3.75%",
     "https://www.federalreserve.gov/newsevents/pressreleases/monetary20260729a.htm"),
    ("US BLS", "Consumer Price Index, July 2026 - headline +3.4% y/y, core +2.5% y/y",
     "https://www.bls.gov/news.release/cpi.nr0.htm"),
    ("European Central Bank", "Monetary policy decision, 11 June 2026 - deposit rate 2.25%",
     "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp260611~4d41bd5e83.en.html"),
    ("Bangko Sentral ng Pilipinas", "Key rates - RRP 5.00% after the 27 August 2026 hike, a third consecutive move and +75bp cumulative since April",
     "https://www.bsp.gov.ph/SitePages/Statistics/KeyRates.aspx"),
    ("US BLS", "Employment Situation, August 2026 - nonfarm payrolls +162,000 against a "
     "53,000 consensus; unemployment rate steady at 4.1%",
     "https://www.bls.gov/news.release/empsit.nr0.htm"),
    ("CNBC", "US payrolls rose 162,000 in August, much more than expected; unemployment "
     "at 4.1%; Fed hike odds for September rose to ~58% from 49.4%",
     "https://www.cnbc.com/2026/09/04/jobs-report-august-2026.html"),
    ("Eurostat", "Flash estimate, 1 September 2026 - euro area annual inflation 3.3% in "
     "August, up from 2.9% in July, energy +14.3% y/y",
     "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-01092026-ap"),
    ("CME Group / FedWatch", "Fed funds futures - 58% implied probability of a 25bp hike "
     "at the 15-16 September 2026 FOMC, up from 49.4% before the August payrolls beat; "
     "the second hike has slipped to January 2027",
     "https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html"),
    ("CNBC", "Jackson Hole roundup - Chair Warsh cites PCE at 3.7% over 12 months and 4.1% "
     "annualised over 6, lifting September hike odds",
     "https://www.cnbc.com/2026/08/31/jackson-hole-fed-chair-kevin-warsh-hawkish-rate-hikes-analysts.html"),
    ("Reuters (via Investing.com)", "Economist poll - ECB to raise a second time in September "
     "to 2.50%, then done; shortest hiking campaign in 15 years",
     "https://www.investing.com/news/economy-news/ecb-to-raise-rates-a-second-time-in-september-but-then-done-say-economists-reuters-poll-4887563"),
    ("Bloomberg", "Oil market news, 3 September 2026 - Hormuz commodity transits ~5 vessels "
     "against a 10-day average of 14. NOTE: that 10-day average was itself already "
     "collapsed; this model now states throughput against the ~85/day pre-crisis baseline",
     "https://www.bloomberg.com/news/articles/2026-09-02/latest-oil-market-news-and-analysis-for-sept-3"),
    ("Philippine Statistics Authority", "Consumer Price Index series - headline inflation "
     "6.1% y/y in August 2026, easing from 6.2% in July and 6.4% in June; a fourth "
     "consecutive monthly slowdown and a five-month low, year-to-date average 5.2%. "
     "The deceleration came from food, 4.6% from 5.2%, while RICE accelerated to "
     "19.4% from 17.1%",
     "https://psa.gov.ph/price-indices/cpi-ir"),
    ("European Central Bank", "Monetary policy decision, 23 July 2026 - deposit rate HELD at 2.25% after the June hike",
     "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp260723~29f24d99bc.en.html"),
    ("BSP Monetary Policy Report", "February 2026 economic outlook and inflation path",
     "https://www.bsp.gov.ph/Price%20Stability/MonetaryPolicyReport/FullReport-February2026.pdf"),
    ("CNBC", "VIX hits 14.18 on 17 August, reported at the time as the 2026 low. It was, until 4 September, when the index slid to 13.80 before the payrolls print. The curve is read against the long-run level, not either low",
     "https://www.cnbc.com/2026/08/17/stock-market-volatility-vix-wall-street.html"),
    ("Reuters (via KFGO)", "ECB to raise a second time on 10 Sep then stop - all 65 economists polled 31 Aug-3 Sep forecast 2.50%, 91% see it held to year end",
     "https://kfgo.com/2026/09/03/ecb-to-raise-rates-a-second-time-in-september-but-then-done-say-economists-reuters-poll/"),
    ("Bloomberg", "Economists see a final ECB hike next week, splitting with market pricing",
     "https://www.bloomberg.com/news/articles/2026-09-04/economists-see-final-ecb-hike-next-week-in-split-with-markets"),
    ("Wikipedia (chronology, secondary)", "2026-2028 world oil market chronology - Hormuz escalation timeline, cross-checked against the primary reports cited here",
     "https://en.wikipedia.org/wiki/2026%E2%80%932028_world_oil_market_chronology"),
        ("Bureau of the Treasury PH", "T-bill auction results, 21 September 2026 - 91d 5.431% (+8.3bp), 182d 5.821% (+4.0bp), 364d 6.043% (+12.1bp), as reported by BusinessWorld and BusinessMirror",
     "https://www.treasury.gov.ph/?cat=13"),
    ("IMF", "World Economic Outlook, October 2026 - 'Resilience Under Strain, Urgent Choices': world 3.1% "
     "(2026) / 3.4% (2027), euro area 1.1% / 1.2% (July: 0.9% / 1.2%), 13 Oct 2026",
     "https://www.imf.org/en/publications/weo/issues/2026/10/13/world-economic-outlook-october-2026"),
    # v108: the US 2027 figure behind the regions' year-1 readings
    ("IMF", "World Economic Outlook, October 2026, Chapter 1 - United States 2.3% in 2026 and 2.3% in 2027",
     "https://www.imf.org/-/media/files/publications/weo/2026/october/english/ch1.pdf.md"),
    ("IANS via Social News XYZ", "IMF sees US growth at 2.3 pc through 2027, 12 Oct 2026",
     "https://www.socialnews.xyz/2026/10/12/imf-sees-us-growth-at-2-3-pc-through-2027/"),
    ("Yahoo Finance UK", "IMF forecasts 3.1% global growth in 2026, with eurozone at 1.1%",
     "https://uk.finance.yahoo.com/news/imf-forecasts-3-1-global-024937434.html"),
    ("Cboe", "VIX index and VIX futures term structure - the page's 9 Nov 2026 snapshot (9:15 pm ET): spot 19.92, -5.72 (-22.31%), previous close 25.64; its 10 Nov snapshot (9:15 pm ET): 19.46, -0.46 (-2.31%), the settled 10 Nov close (read through search; the site is blocked to the review)",
     "https://www.cboe.com/tradable-products/vix/"),
    ("US EIA", "Crude oil and petroleum product prices, Q1 2026",
     "https://www.eia.gov/todayinenergy/detail.php?id=67424"),
    ("Military Times", "US launches new barrage of strikes on Iran around the Strait of Hormuz, 1 September 2026 - roughly 100 targets",
     "https://www.militarytimes.com/news/your-military/2026/09/01/us-launches-new-barrage-of-strikes-on-iran-around-strait-of-hormuz/"),
    ("Axios", "US strikes Iranian oil tankers for the first time, 2 September 2026 - new 'tanker for tanker' retaliation policy",
     "https://www.axios.com/2026/09/02/iran-tankers-hormuz-attacks-oil"),
    ("The Manila Times", "Peso closes weaker at P62.749 to the dollar, 18 September 2026 - down 1.9 centavos from P62.73, with PH 10-year yields around 7.50%. This is the level the model carries",
     "https://www.manilatimes.net/2026/09/18/business/peso-closes-weaker-at-p627491/2428119"),
    ("GMA News", "Peso closes at a fresh record low of P62.86 to the dollar, 14 September 2026 - the sixth record of the month, from P62.68 on the 11th. The record and the current level are separate inputs; this is the record",
     "https://www.gmanetwork.com/news/money/economy/1002326/peso-closes-at-fresh-record-low-of-p62-86-to-us-dollar/story/"),
    ("BusinessWorld", "Peso rebounds after hitting the P62.90 range, 16 September 2026 - closed P62.835 on the 15th with an intraday trough of P62.925, the weakest print on record",
     "https://bworldonline.com/banking-finance/2026/09/16/777421/peso-rebounds-after-hitting-p62-90-range/"),
    ("Federal Reserve", "H.15 Selected Interest Rates (Daily) - the 10-year closed 4.94% on 17 September 2026 (once published here as the EIGHTEENTH's close); 5.24 on 9 Oct and 5.21 on 13 Oct (14 Oct release); 5.09 on 16 Oct (19 Oct release)",
     "https://www.federalreserve.gov/releases/h15/"),
    ("CNBC", "Treasury yields ease as global borrowing costs tumble, 21 September 2026 - the 10-year fell more than 4bp to 4.951% and the 30-year to 5.284%, after the 10-year hit a 19-year high of 5.041% the previous week",
     "https://www.cnbc.com/2026/09/21/treasury-yields-government-bonds.html"),
    ("CNBC", "Stock market news for 21 September 2026 - S&P 500 +1.49% to 7,764.70, Nasdaq +2.26% to 27,122.09 (a record close, its first since June), Dow +366.19 points (+0.71%) to 52,048.83",
     "https://www.cnbc.com/2026/09/20/stock-market-today-live-updates.html"),
    ("CNBC", "US crude tumbles back below $100 after Trump says he is open to talking to Iran at the UN, 21 September 2026 - a fourth session of losses; the Petroline closure read as less disruptive than feared and Hormuz flows resilient. The SETTLE is disputed and is not carried",
     "https://www.cnbc.com/2026/09/21/iran-us-oil-prices-crude-saudi-arabia-.html"),
    ("CNBC", "Iranian President Pezeshkian to head to New York for the UN meeting as Trump warns of no-deal consequences, 21 September 2026 - Trump addresses the UNGA on the 22nd weighing a 'big decision' on new strikes; Pezeshkian speaks the day after",
     "https://www.cnbc.com/2026/09/21/us-iran-war-trump-hormuz.html"),
    ("radar.ph", "Peso slips further as PSEi extends decline to a second session, 21 September 2026 - the peso lost 3.1 centavos to P62.78; the PSEi shed 12.12 points (0.21%) to 5,843.79",
     "https://radar.ph/peso-slips-further-as-psei-extends-decline-to-second-session-september-21-2026/"),
    ("IMF PortWatch", "Strait of Hormuz daily transit calls - 1 transit on 20 September 2026 (8 on 13 September) against a pre-crisis baseline of 85/day, via the Straits Daily Brief (baseline measured 28 Feb 2025 to 27 Feb 2026). Published weekly on Tuesdays, so the reading is structurally a few days behind",
     "https://portwatch.imf.org/pages/cc317ba850e34c4dadbead6f7b336fb1"),
    ("TradingKey", "Nikkei 225 closes up 0.76% at 65,513.94 on its return from holiday; "
     "South Korean markets closed (Chuseok), 24 September 2026",
     "https://www.tradingkey.com/analysis/stocks/more/262184314-japan-south-korea-stocks-kospi-nikkei-softbank-kioxia-tradingkey"),
    ("Straits Daily Brief", "Strait of Hormuz status, 18-20 September 2026 - AIS-visible vessels holding position away from berth in the Hormuz and Gulf watch box, excluding ships within 25 km of a working port: 369, 357 and 376",
     "https://straits.live/briefs/2026-09-20"),
    ("Bloomberg", "Saudi Arabia seeks to resume half of its key oil pipeline within days, 16 September 2026 - Aramco bypassing the damaged section, targeting full capacity in about six weeks",
     "https://www.bloomberg.com/news/articles/2026-09-16/saudis-seek-to-resume-half-of-key-oil-pipeline-within-days"),
    ("Engineering News-Record", "Saudi Aramco works to bypass damage on the East-West pipeline - regional officials cited on 18 September put repairs at three to five weeks with only partial flows meanwhile; no Saudi crude had left Yanbu since 11 September; Yanbu stocks below 15 million barrels, a four-to-seven-day buffer; Kpler puts the Yanbu export loss at 2.5-2.7 mb/d",
     "https://www.enr.com/articles/63668-saudi-aramco-works-to-bypass-damage-on-critical-east-west-oil-pipeline"),
    ("Bank of Japan", "Statement on Monetary Policy, 18 September 2026 - policy rate raised 25bp to 1.25%, the highest since 1995, on a 7-2 vote with Asada and Sato dissenting",
     "https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k260918a.pdf"),
    ("CNBC", "Bank of Japan raises rates to a 31-year high, 18 September 2026 - and the yen FELL, the split vote casting doubt on the pace of further tightening",
     "https://www.cnbc.com/2026/09/18/japan-raises-rates-30-year-high-yen-jgb.html"),
    ("Reuters", "Japan core CPI rose 1.7% y/y in August 2026, released 18 September - below the 1.8% consensus and down from 1.8% in July; ex fresh food and fuel 1.9%",
     "https://www.investing.com/news/economic-indicators/japans-august-core-consumer-prices-rise-17-yryr-4906565"),
    ("CNBC", "Stock market close, 18 September 2026 - S&P 500 7,650.50 (+0.17%), Nasdaq 26,522.55 (+0.39%), Dow 51,682.64 (-0.18%, -95.40 points) on triple witching",
     "https://www.cnbc.com/2026/09/17/stock-market-today-live-updates.html"),
    ("CNBC", "Oil prices, 18 September 2026 - Brent settled $103.87 (-0.9%), WTI $100.30 (-1.6%); Brent lost nearly 1% on the week, WTI finished flat",
     "https://www.cnbc.com/2026/09/18/oil-prices-today-brent-wti-saudi-arabia-houthi.html"),
    ("thetrading.tools", "VIX term structure - the 20 Oct 2026 Cboe settlements carried from 21 Oct (Nov 18.4881, Dec 18.6965; October 17.2209 settles 21 Oct), VIX3M 18.99 with VIX 17.31 (ratio 0.9115); before them the 5 Oct settlements (Oct 17.46, Nov 18.14, Dec 18.55, Jan 19.33)",
     "https://www.thetrading.tools/vix-term-structure"),
    ("J.P. Morgan Asset Management", "2026 Long-Term Capital Market Assumptions - US equity 6.7%, EM equity 7.8%",
     "https://am.jpmorgan.com/us/en/asset-management/adv/about-us/media/press-releases/jp-morgan-releases-2026-long-term-capital-market-assumptions/"),
    ("J.P. Morgan Asset Management", "Nasdaq Equity Premium Income Active UCITS ETF (IE000U9J8HX9) factsheet - 0.35% TER",
     "https://am.jpmorgan.com/content/dam/jpm-am-aem/asiapacific/sg/en/literature/fact-sheet/factsheet-jpmorgan-nasdaq-equity-premium-income-active-ucits-etf.pdf"),
    ("Fidelity International", "Fidelity Funds - Global Technology Fund factsheet, 31 August 2026 (Singapore) - top holdings TSMC 9.1%, Microsoft 6.9%, Apple 5.4%; GICS IT 65.7%; USA 53.5%, Taiwan 10.8% - the stock-level look-through since 10 Oct",
     "https://www.fidelityinternational.com/legal/documents/SG-en/hffs.SG-en.SG.G-TEC.pdf"),
    ("ATRAM Trust Corporation", "Fund pages and KIIDS - fees, target funds, benchmarks",
     "https://www.atram.com.ph/funds/selector"),
    ("UITF.com.ph (TOAP)", "Official Philippine UITF daily NAVpu portal",
     "https://www.uitf.com.ph/"),
    ("BusinessWorld", "ATRAM launches Nasdaq income feeder fund - 1.50% fee, 75% NDX benchmark",
     "https://bworldonline.com/banking-finance/2026/04/29/746186/atram-launches-nasdaq-income-feeder-fund/"),
    ("Philippine Star", "ATRAM launches Nasdaq feeder fund",
     "https://www.philstar.com/business/2026/04/29/2524247/atram-launches-nasdaq-feeder-fund"),
    ("J.P. Morgan Asset Management", "JEPQ factsheet, 31 August 2026 - top-10 holdings used for the stock-level look-through",
     "https://am.jpmorgan.com/content/dam/jpm-am-aem/americas/us/en/literature/fact-sheet/etfs/FS-JEPQ.PDF"),
    ("Fidelity International", "Global Technology Fund W-Acc-GBP (LU1033663649) portfolio - ICB sector composition, the look-through until 10 Oct",
     "https://www.fidelity.co.uk/factsheet-data/factsheet/LU1033663649-fid-funds-global-tech-fd-w-acc-gbp/portfolio"),
    ("Morningstar", "JPMorgan Nasdaq Equity Premium Income - strategy and risk analysis",
     "https://www.morningstar.com/etfs/xnas/jepq/quote"),
    ("Siblis Research / STOXX", "STOXX Europe 600 P/E - trailing 19.67, forward 15.37",
     "https://siblisresearch.com/data/europe-pe-ratio/"),
    ("J.P. Morgan Private Bank", "2026 Asia Mid-Year Outlook - Asia ex-Japan 10.5x forward",
     "https://privatebank.jpmorgan.com/apac/en/insights/markets-and-investing/asf/2026-asia-mid-year-outlook"),
    ("S&P Global", "US Flash Composite PMI, September 2026 - 58.4 from 56.0, strongest since "
     "July 2021; services 58.7 (56.0 consensus); manufacturing PMI 57.0 from 53.9, a 52-month "
     "high (manufacturing output index 56.7); input prices highest since October 2022",
     "https://www.pmi.spglobal.com/Public/Home/PressRelease/7c2acaf676064c92bab19610524887d3"),
    ("Federal Reserve", "Governor Michael Barr remarks, 23 September 2026 - 'in my base case, "
     "further policy adjustments are likely to be needed'",
     "https://wolfstreet.com/2026/09/23/bond-bloodbath-treasury-10-year-yield-spikes-13-basis-points-breaks-out-hits-5-10-after-hot-pmis-with-inflation-written-all-over/"),
    ("CNBC", "10-year Treasury yield rockets to 19-year high, 23 September 2026 - 10-year "
     "+13bp to 5.104% (market print; intraday peak 5.135%), 2-year +11bp to 4.889% "
     "(highest since May 2024), 30-year +9bp to 5.398% (highest since June 2007)",
     "https://www.cnbc.com/2026/09/23/treasury-yields-oil-inflation-fed.html"),
    ("CNBC", "Market sees next Fed hike in October, following Barr comments and hot "
     "inflation reading, 23 September 2026 - CME FedWatch October odds 73%, from 55% "
     "on Tuesday",
     "https://www.cnbc.com/2026/09/23/market-sees-next-fed-hike-in-october-following-barr-comments-hot-inflation.html"),
    ("CNN", "10-year Treasury yield hits 5.1% for first time in 19 years, 23 September 2026",
     "https://www.cnn.com/2026/09/23/investing/us-bond-market-fed"),
    ("Yahoo Finance / Reuters", "US stock market close, 23 September 2026 - S&P 500 "
     "-0.75% to 7,706.03, Nasdaq -1.13% to 26,936.04, Dow -0.68% (-352.10pts) to 51,511.59",
     "https://finance.yahoo.com/markets/live/stock-market-today-wednesday-september-23-dow-sp-500-nasdaq-080556640.html"),
    ("BusinessWorld", "Peso appreciates 5.5 centavos to P62.725 on US-Iran talk optimism, "
     "22 September 2026",
     "https://bworldonline.com/banking-finance/2026/09/23/780530/peso-rebounds-on-hopes-for-us-iran-talks/"),
    ("radar.ph", "Peso holds steady as PSEi falls for fourth straight session, "
     "23 September 2026 - peso flat at P62.725, PSEi -19.42pts to 5,795.14",
     "https://radar.ph/peso-holds-steady-as-psei-falls-for-fourth-straight-session-september-23-2026/"),
    ("CNBC", "Iran's president blames US, Israel for global instability in defiant UN "
     "speech, 23 September 2026",
     "https://www.cnbc.com/2026/09/23/iran-united-nations-trump-israel.html"),
    ("Reuters / Hydrocarbon Processing", "Saudi Arabia's East-West pipeline restart status, "
     "23 September 2026 - targeting 4mb/d of 7mb/d capacity, 40% within days, full restart "
     "6-8 weeks; ~14mb loaded onto 7 VLCCs at Ras Tanura on 20 September",
     "https://www.hydrocarbonprocessing.com/news/2026/09/saudi-arabia-restarts-east-west-oil-pipeline/"),
    ("CNBC", "Oil prices rise, snap five day losing streak as Iran vows it will not "
     "surrender, 23 September 2026 - Brent +3.9% to $103.08, WTI (November) +1.8% to $92.16",
     "https://www.cnbc.com/2026/09/23/iran-us-talks-crude-oil-un-wti.html"),
    ("MarketScreener / Dow Jones", "October WTI crude contract closes down $1.19, or 1.2%, "
     "settles at $94.59 - the expiring contract's final settle, 22 September 2026",
     "https://www.marketscreener.com/news/october-wti-crude-oil-contract-closes-down-1-19-or-1-2-settles-at-94-59-per-barrel-november-br-ce785ad8d08af725"),
    ("NBC News", "Treasury yields surge to near 20-year high as oil jumps back above $103 "
     "per barrel, 23 September 2026 - sharpest one-day 10-year jump since 9 April 2025",
     "https://www.nbcnews.com/business/energy/treasury-yields-oil-stocks-rcna599398"),
    ("CNBC", "Oil prices dip as Iraq increases exports, 22 September 2025 - Brent settled "
     "$66.57, the year-ago base for Brent's y/y change",
     "https://www.cnbc.com/amp/2025/09/22/oil-is-little-changed-as-russia-mideast-concerns-offset-by-oversupply-worry.html"),
    ("CNBC", "10-year Treasury yield is little changed to end a volatile week, 25 September "
     "2026 - 10-year +<1bp to 5.163% after Thursday's post-June-2007 high; 30-year +2bp to "
     "5.488%; 2-year -3bp to 4.856%",
     "https://www.cnbc.com/2026/09/25/treasury-yields-bonds-debt.html"),
    ("Advisor Perspectives (dshort)", "Treasury Yields Snapshot, 25 September 2026 - "
     "10-year finished at 5.17%, 2-year at 4.81% (Treasury par curve)",
     "https://www.advisorperspectives.com/dshort/updates/2026/09/25/treasury-yields-snapshot-september-25-2026"),
    ("Wolf Street", "Long-Term Treasury Yields Rise to 5.5%, 25 September 2026 - 10-year +16bp "
     "on the week to 5.17%; 20-year 5.55%, highest since June 2004; 30-year 5.50%",
     "https://wolfstreet.com/2026/09/25/long-term-treasury-yields-rise-to-5-5-mortgage-rates-to-7-5-as-bond-market-grapples-with-a-complex-reality/"),
    ("StreetStats", "US Treasury par yield curve - 23 September 2026 row: 10-year 5.12%, "
     "2-year 4.90%, 30-year 5.40%",
     "https://streetstats.finance/rates/treasuries"),
    ("CNBC", "U.S. crude oil falls nearly 8% for the week after Tehran and Washington hold "
     "talks at the U.N., 25 September 2026 - Brent -2.14% to $104.32",
     "https://www.cnbc.com/2026/09/25/oil-falls-as-potential-diplomatic-solution-to-iran-conflict-arises.html"),
    ("EnergyNow", "Oil ends week lower as US-Iran truce hopes hit WTI, 25 September 2026 - "
     "WTI (November) settled $92.41, down $2.20",
     "https://energynow.com/2026/09/oil-ends-week-lower-as-u-s-iran-truce-hopes-hit-wti-while-middle-east-supply-risks-keep-brent-above-100/"),
    ("CNBC", "Iran offers to reopen Strait of Hormuz within 7 days and restart nuclear "
     "talks, 25 September 2026",
     "https://www.cnbc.com/2026/09/25/us-iran-trump-hormuz-.html"),
    ("CNBC", "Saudi Arabia crude oil exports hit highest level since Iran war began despite "
     "pipeline outage, 25 September 2026 - 6 million b/d in September per Kpler, via a "
     "US-escorted channel along Oman's coast; August 3.4 million b/d",
     "https://www.cnbc.com/2026/09/25/saudi-arabia-oil-iran-war-pipeline-strait-hormuz-red-sea-houthis.html"),
    ("Bloomberg", "Saudis' Gulf oil surge drives exports to highest since war began, "
     "24 September 2026 - September heading for 5.28 million b/d",
     "https://www.bloomberg.com/news/articles/2026-09-24/saudis-gulf-oil-surge-drives-exports-to-highest-since-war-began"),
    ("Straits Daily Brief", "Strait of Hormuz status, 21-26 September 2026 - vessels holding "
     "position away from berth: 401, 443, 407, 422; PortWatch's latest transit reading still "
     "1 on 20 September",
     "https://straits.live/briefs/2026-09-26"),
    ("Eurostat", "Annual inflation up to 3.2% in the euro area, 17 September 2026 - final "
     "August HICP, revised from the 3.3% flash; energy 14.3%, contributing +1.29pp",
     "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-17092026-ap"),
    ("Euronews", "Saudi Arabia reports fresh Houthi attacks as France offers military "
     "support to protect Yanbu, 25 September 2026",
     "https://www.euronews.com/2026/09/25/saudi-arabia-reports-fresh-houthi-attacks-as-france-offers-military-support-to-protect-yan"),
    ("CNBC", "Stock market news for Sept. 25, 2026 - S&P 500 +0.51% to 7,743.41, Dow "
     "+478.64 (+0.93%) to 51,828.62, Nasdaq +0.5% to 27,068.72; WTI -2.33% to $92.41",
     "https://www.cnbc.com/2026/09/24/stock-market-today-live-updates.html"),
    ("BEA / BLS", "Release schedules - Personal Income and Outlays, August 2026, on "
     "30 September; Employment Situation, September 2026, on 2 October",
     "https://www.bls.gov/schedule/news_release/current_year.asp"),
    # ---- added 2026-10-15, the 12-15 Oct roll ----
    ("CNBC", "CPI inflation report, September 2026 - headline 3.7% y/y (+0.6% m/m) vs 3.6% expected; core 2.6% (+0.3%)",
     "https://www.cnbc.com/2026/10/14/cpi-inflation-report-september-2026.html"),
    ("CBS News", "September CPI report shows inflation accelerated to 3.7% as energy costs soared - gasoline +9.1% m/m",
     "https://www.cbsnews.com/news/september-cpi-report-inflation-energy-costs/"),
    ("Fox Business", "September CPI: shelter 3.2% y/y, food 2.5%, gasoline +34.2% (BLS release summary)",
     "https://foxbusiness.com/economy/cpi-inflation-september-2026"),
    ("ABC News / Associated Press", "How major US stock indexes fared Wednesday 10/14/2026 - S&P 7718.94 (-86.51), Nasdaq 26692.87 (-511.51); week-to-date Dow -33.47",
     "https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-wednesday-10142026-137270020"),
    ("WTOP / Associated Press", "How major US stock indexes fared Monday 10/12/2026 - S&P 7807.24, Nasdaq 27245.90, Dow 51850.55 (+195.60)",
     "https://wtop.com/national/2026/10/how-major-us-stock-indexes-fared-monday-10-12-2026"),
    ("KVUE / Associated Press", "How major US stock indexes fared Tuesday 10/13/2026 - S&P 7805.45 (-1.79), Nasdaq 27204.38 (-41.52), Dow 51670.10 (-180.45)",
     "https://www.kvue.com/article/syndication/associatedpress/how-major-us-stock-indexes-fared-tuesday-10132026/616-79e921f9-f51b-49be-8ffb-40f942bd73c3"),
    ("CNBC", "Oil, 14 Oct 2026 - Brent settled $106.06 (+37 cents) after the IEA warning and the Houthi strike on Aramco",
     "https://www.cnbc.com/2026/10/14/oil-rises-amid-growing-tensions-between-saudis-and-iran-backed-houthis.html"),
    ("FNN (Financial News)", "[Oil prices] Brent settles down 0.9% at $105.69; WTI rises 0.43% to $94.14, 13 Oct 2026",
     "https://en.fnnews.com/news/202610140452085589"),
    ("Newsquawk", "Crude wrap: WTI (X6) settles USD 0.95 higher at 95.09/bbl; Brent (Z6) USD 0.37 higher at 106.06/bbl",
     "https://www.newsquawk.com/headlines/crude-wrap-wti-x6-settles-usd-095-higher-at-9509bbl-brent-z6-settles-usd-037-higher-at-10606bbl"),
    ("TheStreet", "Stock market today, 12 Oct 2026 - S&P moderates; Brent +1.8% to $106.65",
     "https://www.thestreet.com/stock-market-today/stock-market-today-oct-12-2026-dow-futures-climb-as-wall-street-gears-up-for-busy-week"),
    ("TradingView / Dow Jones Newswires", "Data Talk, 15 Oct 2025 - front-month ICE Brent fell 0.77% to settle at $61.91, down $1.41 over two sessions (the y/y base)",
     "https://it.tradingview.com/news/DJN_DN20251015007406%3A0-front-month-ice-brent-crude-fell-0-77-to-settle-at-61-91-data-talk"),
    ("FRED", "CBOE Volatility Index: VIXCLS - 15.21 (12 Oct), 15.27 (13 Oct)",
     "https://fred.stlouisfed.org/series/vixcls"),
    ("StockMarketWatch", "Treasury par yield curve, 14 Oct 2026 - 10-year 5.19%, -2bp",
     "https://stockmarketwatch.com/bonds"),
    ("CNBC", "10-year Treasury yield dips as traders look ahead to Thursday's reports - 2-year 4.808%, 30-year 5.517%, 14 Oct",
     "https://www.cnbc.com/2026/10/14/us-treasury-yields-cpi-inflation-report.html"),
    ("FinanceFeeds", "Fed rate hike in October? Odds after the 3.7% CPI - FedWatch 31.6% October, 89.7% December (FXStreet, 7:23pm ET 14 Oct)",
     "https://financefeeds.com/will-the-fed-hike-on-28-october-what-the-odds-did-after-a-3-7-cpi/"),
    ("Manila Bulletin", "Peso crashes past P63:$1, hits weakest-ever close of 63.06, 15 Oct 2026",
     "https://mb.com.ph/2026/10/15/peso-crashes-past-631-hits-weakest-ever-close"),
    ("BusinessWorld", "Peso extends slide before US consumer inflation data - closes at P62.87, 14 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/14/786942/peso-extends-slide-before-us-consumer-inflation-data/"),
    ("Manila Bulletin", "PSEi snaps two-day slide after holding 5,600 support: +45.94 to 5,663.17, 15 Oct 2026",
     "https://mb.com.ph/2026/10/15/psei-snaps-two-day-slide-after-holding-5600-support"),
    ("BusinessWorld", "PSEi plunges to 5,600 level as sell-off continues: -84.31 to 5,617.23, 14 Oct 2026",
     "https://bworldonline.com/stock-market/2026/10/14/786880/psei-plunges-to-5600-level-as-sell-off-continues/"),
    ("BusinessWorld", "BTr partially awards T-bills as yields climb on rate hike bets - 5.845 / 6.171 / 6.351%, 12 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/12/786345/btr-partially-awards-t-bills-as-yields-climb-on-rate-hike-bets/"),
    ("The Asia Business Daily", "KOSPI closes down more than 7% as circuit breaker is triggered - 5,554.22, 15 Oct 2026",
     "https://www.asiae.co.kr/en/article/2026101515453239955"),
    ("Seoul Economic Daily", "KOSPI closes down 0.44% at 6,008.81, 14 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/14/kospi-closes-down-044-percent-at-600881"),
    ("The Japan Times", "Nikkei 225 falls 5% on rate and AI concerns - 64,425.95, 15 Oct 2026",
     "https://www.japantimes.co.jp/business/2026/10/15/nagata-nikkei-decline/"),
    ("TSMC (SEC Form 6-K)", "Third-quarter 2026 results - net income NT$763.06bn, +68.7% y/y; revenue NT$1,494.24bn",
     "https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm"),
    ("CNBC", "Nvidia, SK Hynix, ASML, SoftBank: global tech rout on AI funding worries, 15 Oct 2026",
     "https://www.cnbc.com/2026/10/15/sk-hynix-samsung-softbank-stocks-asia-tech-rout-ai-funding-worries.html"),
    ("gCaptain", "Containership sinks as Hormuz attacks spiral out of control - GFS Pride, 13 Oct 2026",
     "https://gcaptain.com/containership-sinks-as-hormuz-attacks-spiral-out-of-control/"),
    ("CNBC", "Container ship sinks in Strait of Hormuz as Iran steps up attacks, 14 Oct 2026",
     "https://www.cnbc.com/2026/10/14/container-ship-sinks-strait-hormuz-as-iran-war-attacks.html"),
    ("Investing.com (Reuters)", "Container ship sinks in Strait of Hormuz amid Iran attacks - Kpler: Hormuz crude 8.5 mb/d in the week to 12 Oct",
     "https://in.investing.com/news/economy-news/container-ship-sinks-in-strait-of-hormuz-amid-iran-attacks-5633558"),
    ("France 24", "Blasts rock Riyadh as Houthis vow to continue striking Saudi airports, oil facilities - Aramco building hit, 14 Oct 2026",
     "https://www.france24.com/en/middle-east/20261014-live-saudi-arabia-reports-aramco-building-hit-and-four-wounded-in-houthi-missile-attacks"),
    ("IEA", "Oil Market Report - October 2026: Hormuz flows +3.7 mb/d to 10.9 mb/d in September",
     "https://www.iea.org/reports/oil-market-report-october-2026"),
    ("CBS News", "Iran calls U.S. response 'insufficient' amid stalled talks to end the war",
     "https://www.cbsnews.com/live-updates/iran-war-trump-us-elections-saudi-arabia-yemen-houthis/"),
    ("ATRAM Trust Corporation", "ATRAM Global Technology Feeder Fund (A PHP unit class) - trust fee 1.50% p.a.",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGTEC"),
    ("Poor Pinoy Investor", "ATRAM feeder fund fees increasing 14 September 2026 - Global Technology 1.15% to 1.50%; five others 1.20% to 1.50%",
     "https://poorpinoyinvestor.com/atram-feeder-fund-fee-increase-2026/"),
    ("Ideal Investisseur", "OAT / Bund spread: 135.5bp as of 14 Oct 2026 (OAT 4.81%, Bund 3.45%)",
     "https://www.ideal-investisseur.fr/en/markets/oat-bund-spread.html"),
    ("Inquirer", "Consensus builds for further BSP rate increases - a fourth hike expected on 22 Oct",
     "https://business.inquirer.net/615592/consensus-builds-for-further-bsp-rate-increases"),
    ("FXStreet", "Japanese yen: BoJ hawkishness supports JPY against US dollar - MUFG, 15 Oct 2026",
     "https://www.fxstreet.com/news/japanese-yen-boj-hawkishness-supports-jpy-against-us-dollar-mufg-202610150745"),
    # ---- added 2026-10-17, the 15-16 Oct roll ----
    ("WTOP / Associated Press", "How major US stock indexes fared Thursday 10/15/2026 - S&P 7744.06 (+25.12), Nasdaq 26713.03 (+20.16), Dow 52177.69 (+556.21)",
     "https://wtop.com/news/2026/10/how-major-us-stock-indexes-fared-thursday-10-15-2026"),
    ("ABC News / Associated Press", "How major US stock indexes fared Friday 10/16/2026 - S&P 7659.44 (-84.62), Nasdaq 26140.03 (-572.99), Dow 52002.41 (-175.28)",
     "https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-friday-10162026-137331951"),
    ("CNBC", "September producer price index and retail sales - PPI +1.3% m/m, retail sales +0.8%",
     "https://www.cnbc.com/2026/10/15/september-producer-price-index-retail-sales-data.html"),
    ("US News / Reuters", "US producer prices post largest gain in 4-1/2 years; expensive gasoline boosts retail sales, 15 Oct 2026",
     "https://money.usnews.com/investing/news/articles/2026-10-15/us-producer-prices-post-largest-increase-in-4-1-2-years-in-september"),
    ("Yahoo Finance / Reuters", "Brent oil slips as US weighs easing sanctions on global shadow fleet - settled $105.92 (-0.13%), 15 Oct 2026",
     "https://finance.yahoo.com/energy/articles/oil-prices-fall-investors-weigh-012948990.html"),
    ("Investing.com / Reuters", "Oil touches $110 a barrel for first time since May - Brent settled $109.86 (+3.7%), WTI $101.41 (+3.5%), 16 Oct 2026",
     "https://www.investing.com/news/commodities-news/oil-edges-down-as-investors-weigh-possible-us-sanctions-on-shadow-fleet-4952926"),
    ("CNBC", "Brent oil touches $110 as Iran escalates Hormuz attacks - Kpler: Hormuz shipments 9.4 mb/d in the week to 14 Oct, ~70% of pre-war",
     "https://www.cnbc.com/2026/10/16/oil-price-today-iran-strait-hormuz-ukraine-russia.html"),
    ("CNBC", "Wall Street's fear gauge is ripping; traders see it going even higher - VIX above 22 intraday, 16 Oct 2026",
     "https://www.cnbc.com/2026/10/16/wall-streets-fear-gauge-is-ripping-traders-see-it-going-even-higher.html"),
    ("CNBC", "U.S. Treasury yields waver as traders wrap up volatile week - 10-year 5.085%, 2-year 4.715%, 30-year 5.434%, 16 Oct",
     "https://www.cnbc.com/2026/10/16/us-treasury-yields-investors-hot-inflation-data-.html"),
    ("Invezz", "Fed rate-hold odds jump to 85% even as Warsh offers no clues - CME FedWatch 85.1% hold, December hike 88.9%, 16 Oct 2026",
     "https://invezz.com/news/2026/10/16/fed-rate-hold-odds-jump-to-85-even-as-warsh-offers-no-clues-on-policy-path/"),
    ("The Manila Times", "Peso rebounds from record low, closes at P62.985:$1 after an intraday P63.23, 16 Oct 2026",
     "https://www.manilatimes.net/2026/10/16/business/peso-rebounds-from-record-low-closes-at-p629851/2447280"),
    ("Manila Bulletin", "PSEi surges as MSCI Indonesia warning, lower yields lift sentiment: +119.53 to 5,782.70, 16 Oct 2026",
     "https://mb.com.ph/2026/10/16/psei-surges-as-msci-indonesia-warning-lower-yields-lift-sentiment"),
    ("Aju Press", "Foreigners end eight-day sell-off as KOSPI, Nikkei rebound - KOSPI +113.83 to 5,668.05, 16 Oct 2026",
     "https://www.ajupress.com/view/20261016153219133"),
    ("Vantage Markets", "Nikkei 225 rises after a 4.90% drop - close 65,324.29 (+898.34), 16 Oct 2026",
     "https://www.vantagemarkets.com/market-news/nikkei-225-rises-after-4-90-percent-drop-october-16-2026/"),
    ("Eurostat", "Annual inflation up to 3.8% in the euro area - September 2026 final, 16 October 2026",
     "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-16102026-ap"),
    ("ANI / UKMTO", "Tanker struck by unknown projectile near Al Jubail in Saudi Arabia, 16-17 Oct 2026",
     "https://aninews.in/news/world/europe/tanker-struck-by-unknown-projectile-near-al-jubail-in-saudi-arabia-ukmto20261017130404/"),
    ("Meduza / Reuters", "US weighs easing sanctions on shadow fleet tankers, 15 Oct 2026",
     "https://meduza.io/en/news/2026/10/15/us-weighs-easing-sanctions-on-shadow-fleet-tankers"),
    ("Admiral Markets", "ECB meeting October 2026: dates (28-29 October) and what markets watch",
     "https://admiralmarkets.com/analytics/traders-blog/ecb-meeting-october-2026"),
    # ---- added 2026-10-20, the 19-20 Oct roll ----
    ("Anadolu Agency", "US stocks close Monday mixed as tech shares rise: S&P 7690.73 (+31.29), Nasdaq 26430.89 (+290.85), Dow 51966.03 (-36.38), 19 Oct 2026",
     "https://aa.com.tr/en/economy/us-stocks-close-monday-mixed-as-tech-shares-raise/4093958"),
    ("CNBC", "Dow jumps 500 points as earnings optimism steadies market: Dow 52495.88 (+529.85), S&P 7712.57 (+0.28%), Nasdaq 26424.82 (-0.02%), 20 Oct 2026",
     "https://www.cnbc.com/2026/10/19/stock-market-today-live-updates.html"),
    ("CNBC", "Oil prices fall as traders hope for diplomatic progress in Middle East - Brent settled $108.79 (-0.7%), session high $111.99; November WTI expired at $101.79, December $98.28, 20 Oct 2026",
     "https://www.cnbc.com/2026/10/20/oil-price-wti-brent-crude.html"),
    ("Rigzone / Bloomberg", "Oil slips as Iran talks fuel volatility - a diplomat disputes reports that a US-Iran deal is close, 20 Oct 2026",
     "https://www.rigzone.com/news/oil_slips_as_iran_talks_fuel_volatility-20-oct-2026-184889-article"),
    ("CNBC", "Brent oil tops $109 after Houthi militants claim attacks on Saudi airports and Aramco facilities, 19 Oct 2026",
     "https://www.cnbc.com/2026/10/18/oil-price-today-ukraine-russia-iran-strait-hormuz.html"),
    ("Al Arabiya", "Tanker explodes after hitting mine in Strait of Hormuz: Iran's IRGC - supertanker with more than 2m barrels, unnamed, 17 Oct 2026",
     "https://english.alarabiya.net/News/middle-east/2026/10/17/tanker-explodes-after-hitting-mine-in-strait-of-hormuz-iran-s-irgc"),
    ("The New Arab", "Exclusive: mediators submit new peace proposal to Iran, US - the Qatar-Pakistan compromise, 20 Oct 2026",
     "https://www.newarab.com/news/exclusive-mediators-submit-new-peace-proposal-iran-us"),
    ("CNBC", "Trump waives broad new Russia sanctions and tariffs before they take effect - a 60-day review, 16-17 Oct 2026",
     "https://www.cnbc.com/2026/10/17/trump-waives-russia-related-sanctions-tariffs-before-they-take-effect-.html"),
    ("Straits Daily Brief", "Strait of Hormuz status, 20 Oct 2026 - IMF PortWatch 4 transits on 18 Oct against an 85/day baseline",
     "https://straits.live/briefs/2026-10-20"),
    ("Forbes Advisor", "Treasury rates today - 10-year par yield 5.15% on 19 Oct 2026, 5.12% on 20 Oct (down 3 basis points) and 5.13% on 21 Oct, with the 2-year 4.81% and 30-year 5.42%; 4.99% on 27 Oct (down 1bp)",
     "https://www.forbes.com/advisor/investing/treasury-rates/"),
    ("CNBC", "Treasury yields move higher as investors assess the US inflation backdrop - 10-year 5.146%, 19 Oct 2026",
     "https://www.cnbc.com/2026/10/19/bonds-treasurys-us-yields.html"),
    ("Trading Economics", "US 10-year Treasury note yield: 5.12% on 20 Oct 2026, down 2bp (market basis)",
     "https://tradingeconomics.com/united-states/government-bond-yield"),
    ("Forbes", "What to look for from the Fed's October meeting - markets firmly expect a December hike, about 15% for October, 19 Oct 2026",
     "https://www.forbes.com/sites/simonmoore/2026/10/19/what-to-look-for-from-the-feds-october-meeting/"),
    ("The Daily Macro Brief", "VIX 18.44, VIX3M (VXV) 19.60, ratio 0.94 - the 19 Oct close, 20 Oct 2026",
     "https://dn12448583.substack.com/p/the-daily-macro-brief-october-20"),
    ("Saxo", "The front end drains, the tails do not - options brief: October VIX future 18.67, November 18.75, spot 18.44, 20 Oct 2026",
     "https://home.saxo/en-gb/content/articles/options/the-front-end-drains-the-tails-do-not---options-brief---20-october-2026-20102026"),
    ("Daily Tribune", "Peso sets another record low, stocks gain: P63.09 to the dollar; PSEi up 15.20 to 5,797.90, 19 Oct 2026",
     "https://tribune.net.ph/2026/10/19/peso-sets-another-record-low-stocks-gain"),
    ("The Manila Times", "Peso closes at record-low P63.09 for second straight day, 20 Oct 2026",
     "https://www.manilatimes.net/2026/10/20/business/peso-closes-at-record-low-p6309-for-second-straight-day/2449446"),
    ("Philippine Daily Inquirer", "PSEi clears 5,800 as bargain hunting lifts stocks: up 8.27 to 5,806.17, 20 Oct 2026",
     "https://business.inquirer.net/616826/psei-clears-5800-as-bargain-hunting-lifts-stocks"),
    ("BusinessWorld", "Yields on short-term bills climb - 91-day 5.992% (+14.7bp), 182-day 6.229% (+5.8bp), 19 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/19/787915/yields-on-short-term-bills-climb/"),
    ("Business Recorder / Reuters", "Philippines awards $861mn of T-bill and cash-management bill offers - 364-day 6.444%, 19 Oct 2026",
     "https://www.brecorder.com/news/40444916/philippines-awards-861mn-worth-of-t-bill-cash-management-bill-offers"),
    ("Seoul Economic Daily", "KOSPI closes up 1.76% at 5,768.01, 19 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/19/kospi-closes-up-176-percent-at-576801"),
    ("Seoul Economic Daily", "KOSPI closes down 3.73% at 5,552.74 (-215.27, Korea Exchange), 20 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/20/kospi-closes-down-373-percent-at-555274"),
    ("uCapital", "Nikkei 225 falls 0.62% to 64,916.70 at the Tokyo close, 19 Oct 2026",
     "https://ucapital.com/en/news/markets/nikkei-225-tokyo-close-oct-19-2026-6ad5bcb64bc7e3d4606f0be5"),
    ("Gulf Today / Associated Press", "Asian shares mostly decline after AI stocks lead a rebound on Wall Street - Nikkei down 1.3% to 64,075.42, 20 Oct 2026",
     "https://www.gulftoday.ae/business/2026/10/20/asian-shares-mostly-decline-after-ai-stocks-lead-a-rebound-on-wall-street"),
    ("US News / Reuters", "China's economic growth picks up in the third quarter, beating expectations - 4.5% against 4.4%, 19 Oct 2026",
     "https://money.usnews.com/investing/news/articles/2026-10-18/chinas-economic-growth-picks-up-in-third-quarter-beating-expectations"),
    # ---- added 2026-10-21, the two funds beyond the original four ----
    ("Fidelity", "Fidelity Funds - Global Dividend Fund Y-Acc-USD: ongoing charge 1.04%",
     "https://www.fidelity.co.uk/factsheet-data/factsheet/LU0605515963USD-fidelity-funds---global-dividend-fund-y-acc-usd/charges-and-key-documents"),
    ("Seedbox / ATRAM", "ATRAM Global Dividend Feeder Fund KIIDS: target fund Fidelity Funds - Global Dividend Fund",
     "https://file.seedbox.ph/ATRAM%20GLOBAL%20DIVIDEND%20FEEDER%20FUND%20KIIDS_Jan_2021.pdf"),
    ("BusinessWorld", "ATRAM offers global feeder funds via PERA: the Global Dividend feeders invest in the Fidelity Global Dividend Fund, 21 Jul 2026",
     "https://bworldonline.com/banking-finance/2026/07/21/764648/atram-offers-global-feeder-funds-via-pera/"),
    ("PR Newswire / J.P. Morgan", "J.P. Morgan 2027 Long-Term Capital Market Assumptions: 60/40 at 7.0%; US large cap 7.5%, global equities 7.5%, emerging markets 7.1%, global aggregate bonds 5.3%, 19 Oct 2026",
     "https://www.prnewswire.com/news-releases/jp-morgan-releases-2027-longterm-capital-market-assumptions-projecting-7-0-return-for-6040-portfolio-over-10-15-years-302912421.html"),
    # ---- added 2026-10-21, the 21 Oct roll ----
    ("Daily Tribune", "Peso plunges to fresh record low as PSEi extends recovery: P63.361, 27.1 centavos weaker; PSEi up 15.34 to 5,821.51, 21 Oct 2026",
     "https://tribune.net.ph/2026/10/21/peso-plunges-to-fresh-record-low-as-psei-extends-recovery"),
    ("Radar PH", "Peso tumbles to all-time low again: P63.361 close, P63.373 intraday; PSEi up for a fifth session, 21 Oct 2026",
     "https://radar.ph/peso-tumbles-to-all-time-low-again-october-21-2026/"),
    ("BusinessWorld", "Stocks climb further as market eyes BSP decision, 21 Oct 2026",
     "https://bworldonline.com/stock-market/2026/10/21/788381/stocks-climb-further-as-market-eyes-bsp-decision/"),
    ("WSLS / Associated Press", "Asian shares are mixed, with Kospi up 3% after US stocks rally on strong earnings - KOSPI 5,735.66, Nikkei 64,621.24, 21 Oct 2026",
     "https://www.wsls.com/business/2026/10/21/asian-shares-are-mixed-with-kospi-up-3-after-us-stocks-rally-on-strong-earnings/"),
    ("Il Sole 24 Ore", "Tokyo: Nikkei up 0.85% at the close, shares lead the rebound, 21 Oct 2026",
     "https://en.ilsole24ore.com/art/tokyo-stock-exchange-nikkei-up-085-per-cent-at-close-shares-lead-the-rebound-AJ4ojypB"),
    ("CappNotes", "Closing Look, Tuesday 20 October 2026 - VIX 17.31",
     "https://cappnotes.substack.com/p/closing-look-tuesday-october-20-2026"),
    ("PC Thematic", "Daily market report, 20 Oct 2026 - VIX 17.31",
     "https://pcthematic.substack.com/p/daily-market-report-october-20-2026"),
    ("Vantage Markets", "US 10-year Treasury yield: 5.15% daily par yield on 19 October, 20 Oct 2026",
     "https://www.vantagemarkets.com/market-news/us-10-year-treasury-yield-cpi-reaction-october-20-2026/"),
    ("Forecasts.org", "10-year Treasury constant maturity, daily: 5.15 on 19 Oct 2026",
     "https://www.forecasts.org/10yrT.htm"),
    ("Anadolu Agency", "Oil rises as Iran tensions, US crude stock draw fuel supply concerns - Ghalibaf: no trust in Washington until Iran's conditions for reopening the Strait are met, 21 Oct 2026",
     "https://www.aa.com.tr/en/energy/oil/oil-rises-as-iran-tensions-us-crude-stock-draw-fuel-supply-concerns/60411"),
    ("IBTimes Australia", "Iran says mines set tankers ablaze in the Strait of Hormuz as the US military calls Tehran's claims false, Oct 2026",
     "https://www.ibtimes.com.au/iran-claims-mines-stopped-tankers-strait-hormuz-1877113"),
    # ---- added 2026-10-21, the two D funds on the Funds tab ----
    ("ATRAM", "ATRAM Global Dividend Feeder Fund (PHP Unit Class), fund code ATRGLDV: trust fee incl. distribution fee 1.50% p.a.; KIIDS July 2026",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGLDV"),
    ("uitf.com.ph", "ATRAM Global Dividend Feeder Fund (USD Unit Class): trust fee structure 1.50% p.a.",
     "https://uitf.com.ph/daily_navpu_details.php?fund_id=544&bank_id=31"),
    ("Fidelity International", "Fidelity Funds - Global Dividend Fund factsheet, 30 Sep 2026: US$21.4bn; top 10 TSMC 4.0%, Deutsche Boerse 3.4%, Unilever 3.4%, Roche 3.4%, Vinci 3.1% ...; Germany 11.2%, France 9.6%, Switzerland 8.9%, Japan 7.4%",
     "https://www.fidelityinternational.com/legal/documents/SG-en/hffs.SG-en.SG.G-GDMUS.pdf"),
    ("DFO Fairsheets", "Fidelity Funds - Global Dividend Fund: U.S.A. 21.16%, United Kingdom 13.31% (older listing)",
     "https://dfo.sg/fairsheets/funds/fidelity-funds-global-dividend-fund"),
    ("Trustnet", "Fidelity Global Dividend W Inc (UK OEIC, same manager), factsheet 6 Oct 2026: USA 21.7%, UK 14.1%; holdings at 31 Aug",
     "https://www2.trustnet.com/Factsheets/FundFactsheetPDF.aspx?fundCode=0OF2E&univ=O"),
    # ---- added 2026-10-21, the 24-fund list ----
    ("uitf.com.ph", "ATRAM US Equity Opportunity Feeder Fund (PHP Unit Class): trust fee 1.20% p.a. (page about 17 months old); benchmark MSCI USA Growth; inception 27 May 2025; NAVPU 126.02 on 18 Oct 2026",
     "https://uitf.com.ph/daily_navpu_details.php?fund_id=550&bank_id=31"),
    ("Seedbox / ATRAM", "ATRAM US Equity Opportunity Feeder Fund KIIDS, Feb 2021: target fund Franklin Templeton Investment Funds - Franklin U.S. Opportunities Fund",
     "https://file.seedbox.ph/ATRAM%20US%20EQUITY%20OPPORTUNITY%20FEEDER%20FUND%20KIIDS_Feb_2021.pdf"),
    ("Finect", "Franklin U.S. Opportunities Fund I(acc)USD: ongoing charges 0.85% (management 0.70%)",
     "https://www.finect.com/fondos-inversion/LU0195948665-Franklin_us_opportunities_iaccusd"),
    ("Franklin Templeton", "Franklin U.S. Opportunities Fund C(acc)USD factsheet, 30 Sep 2026: NVIDIA 10.37%, Microsoft 5.30%, Amazon 4.42% (top issuers at 31 Aug)",
     "https://www.franklintempletonoffshore.com/download/en-os/factsheet/21a1951a-931c-48fc-9d2b-5750d38f3542/Factsheet-FranklinUSOpportunitiesFund-C(acc)USD-4913-F--NRC-en-OS.PDF"),
    ("uitf.com.ph", "ATRAM US Multi-Asset Income Feeder Fund (A USD Unit Class): trust fee 1.50% p.a.; benchmark 50% MSCI USA High Dividend Yield / 25% Bloomberg US HY Very Liquid / 25% Bloomberg US Aggregate",
     "https://www.uitf.com.ph/home/daily_navpu_details.php?fund_id=624&bank_id=31"),
    ("Seedbox / ATRAM", "ATRAM US Multi-Asset Income Feeder Fund KIIDS, Dec 2020: target fund Allianz Income and Growth",
     "https://file.seedbox.ph/ATRAM%20US%20MULTI-ASSET%20INCOME%20FEEDER%20FUND%20KIIDS_Dec%202020.PDF"),
    ("Finect", "Allianz Income and Growth AM USD: ongoing charges 1.56% (management 1.50%); a third each in equities, high yield and convertibles",
     "https://www.finect.com/fondos-inversion/LU0820561818-Allianz_income_and_growth_am_usd"),
    # ---- added 2026-10-21, the v57 scrub ----
    ("Bloomberg", "Middle East oil flows near prewar levels defy Hormuz attacks - Kpler: Gulf crude and condensate a high of 24.6 mb/d in the week to 18 Oct; October to date still below prewar, 21 Oct 2026",
     "https://www.bloomberg.com/news/articles/2026-10-21/middle-east-oil-flows-near-prewar-levels-defy-hormuz-attacks"),
    ("Seeking Alpha / TradingView", "Middle East oil flows now surpass levels before the US-Iran war, Kpler says - Hormuz incl. Gulf of Oman transfers ~14 mb/d, 82% of prewar; all routes >24 vs 23.3 mb/d, 21 Oct 2026",
     "https://www.tradingview.com/news/seekingalpha:313ed4e49094b:0-middle-east-oil-flows-now-surpass-levels-before-u-s-iran-war-kpler-says/"),
    ("The National", "Non-Iran Middle East oil exports recover to prewar levels with Hormuz alternatives, 21 Oct 2026",
     "https://www.thenationalnews.com/business/energy/2026/10/21/non-iran-middle-east-oil-exports-recover-to-prewar-levels-with-hormuz-alternatives/"),
    ("YourBestSavings (US Treasury par curve)", "Treasury yields today, 20 Oct 2026 - 2-year 4.79%, 10-year 5.12%, 30-year 5.42% on the daily par curve",
     "https://yourbestsavings.com/treasury-yields/"),
    ("FRED (St. Louis Fed)", "T10Y2Y - 10-year minus 2-year Treasury constant maturity: 0.33 on 20 Oct 2026, 0.32 on 21 Oct",
     "https://fred.stlouisfed.org/series/T10Y2Y"),
    ("uitf.com.ph", "ATRAM Peso Money Market Fund (A Unit Class) - trust fee structure 0.50% p.a.",
     "https://www.uitf.com.ph/daily_navpu_details.php?fund_id=203"),
    ("GCash Help Centre", "GFunds fees - ATRAM Peso Money Market Fund trust fee 0.50%",
     "https://help.gcash.com/hc/en-us/articles/30841717008025-GFunds-fees"),
    ("Seedbox / ATRAM Trust", "ATRAM Peso Money Market Fund KIIDS - trustee 0.57%, other 0.01% of average daily NAV",
     "https://file.seedbox.ph/ATRAM_Peso_Money_Market_Fund_KIIDS.pdf"),
    ("Fidelity International", "Global Technology Fund Y-Acc-USD factsheet, 30 Jun 2026 - OCF 1.04% (30.04.25), AMC 0.80%",
     "https://www.fidelityinternational.com/FILPS/Documents/en/current/mf.en.gb.LU1560650563.pdf"),
    ("BusinessWorld", "Inflation risks to keep BSP hawkish - poll: 20 of 22 analysts expect +25bp to 5.25% on 22 Oct, two +50bp, 20 Oct 2026",
     "https://bworldonline.com/top-stories/2026/10/20/788200/inflation-risks-to-keep-bsp-hawkish/"),
    # ---- added 2026-10-22, the 21-22 Oct roll ----
    ("AP via KVUE", "How major US stock indexes fared Wednesday 10/21/2026 - S&P 7757.17 (+0.6%), Nasdaq +1.1%, Dow +0.7%",
     "https://www.kvue.com/article/syndication/associatedpress/how-major-us-stock-indexes-fared-wednesday-10212026/616-7b5f5e36-88da-4c68-b7a1-1ed8d1bc2cb5"),
    ("CNBC", "S&P 500 notches 3-day win streak, Nasdaq jumps 1% as SpaceX and Tesla rally - S&P 7757.17, Nasdaq 26702.86, Dow 52856.09 (+360.21), 21 Oct 2026",
     "https://www.cnbc.com/2026/10/20/stock-market-today-live-updates.html"),
    ("Bloomberg", "Cboe Volatility Index (VIX:IND) - 16.68, -0.63 (-3.64%) at the 21 Oct 2026 close",
     "https://www.bloomberg.com/quote/VIX:IND"),
    ("PC Thematic", "Daily market report, 21 Oct 2026 - VIX cooled to 16.68 from 17.31",
     "https://pcthematic.substack.com/p/daily-market-report-october-21-2026"),
    ("CNBC", "Oil price today: WTI, Brent rise on Middle East worries - Brent +3 cents to $108.82, WTI -67 cents to $97.15, 21 Oct 2026",
     "https://www.cnbc.com/2026/10/21/oil-price-today-wti-brent-rise-on-middle-east-worries.html"),
    ("FN News / Reuters", "Oil prices end mixed; Brent at $108.82, WTI at $97.15, 21 Oct 2026",
     "https://en.fnnews.com/news/202610220446553314"),
    ("BusinessWorld", "Philippine central bank hikes key rate by 50 bps amid inflation woes - RRP 5.50%, 22 Oct 2026",
     "https://bworldonline.com/top-stories/2026/10/22/788621/philippine-central-bank-hikes-key-rate-by-50-bps-amid-inflation-woes/"),
    ("Rappler", "Bangko Sentral raises interest rates to 5.50% as inflation, peso woes mount - overnight deposit 5.00%, lending 6.00%, 22 Oct 2026",
     "https://www.rappler.com/business/bangko-sentral-pilipinas-monetary-policy-interest-rates-october-2026/"),
    ("Daily Tribune", "BSP delivers jumbo 50-basis-point rate hike - peso at P63.52 shortly after the announcement, 22 Oct 2026",
     "https://tribune.net.ph/2026/10/22/bsp-delivers-jumbo-50-basis-point-rate-hike"),
    ("Inquirer", "PSEi snaps 5-day rally on profit-taking - -41.78 (-0.72%) to 5779.73; peso record low P63.545, 22 Oct 2026",
     "https://business.inquirer.net/617332/psei-snaps-5-day-rally-on-profit-taking"),
    ("BusinessWorld", "Peso closes at record low for fourth straight day - P63.52, 15.9 centavos weaker, 22 Oct 2026",
     "https://bworldonline.com/top-stories/2026/10/22/788742/peso-closes-at-record-low-for-fourth-straight-day/"),
    ("Manila Bulletin", "Peso falls to historic low of 63.52 despite surprise BSP rate hike - opened 63.31, range 63.30-63.545, 22 Oct 2026",
     "https://mb.com.ph/2026/10/22/peso-falls-to-historic-low-of-6352-despite-surprise-bsp-rate-hike"),
    ("Manila Times", "Peso sinks to another record low, P63.52, 22 Oct 2026",
     "https://www.manilatimes.net/2026/10/22/business/peso-sinks-to-another-record-low-p6352/2451534"),
    ("Aju Press", "KOSPI wipes out prior gains as BOK pauses rate hikes - -201.89 (-3.52%); SK Hynix -5.48%, Samsung -4.02%, 22 Oct 2026",
     "https://www.ajupress.com/view/20261022153542644"),
    ("TradingKey", "Japan and South Korea stocks slump; KOSPI -3.52% to 5533.77, Nikkei -2.65% to 62907.84, 22 Oct 2026",
     "https://www.tradingkey.com/analysis/stocks/more/262231586-japan-south-korea-stocks-kospi-nikkei-softbank-sk-hynix-samsung-kioxia-tradingkey"),
    ("FXStreet", "US Dollar Index falls to near 101.50 due to Fed rate pause bets - CME FedWatch ~84% hold for October, 90% for a December hike, 22 Oct 2026",
     "https://www.fxstreet.com/news/united-states-dollar-index-falls-to-near-10150-due-to-fed-rate-pause-bets-202610220912"),
    ("NewsNation / Reuters", "US orders diplomats to leave Saudi Arabia after Houthi strikes - Dammam airport attack kills one, injures eight, 22 Oct 2026",
     "https://www.newsnationnow.com/world/us-orders-diplomats-leave-saudi-arabia/"),
    ("CNBC", "US pulls diplomats from Saudi Arabia as it reportedly readies Iran strikes after midterms (New York Times), 22 Oct 2026",
     "https://www.cnbc.com/2026/10/22/us-iran-trump-hormuz-.html"),
    ("ThePrint / Reuters", "US orders diplomats to depart Saudi Arabia amid Houthi strikes; drone on an Aramco field kills two, 22 Oct 2026",
     "https://theprint.in/world/us-orders-diplomats-to-depart-saudi-arabia-amid-houthi-strikes-1-dead-in-airport-attack/3078403/"),
    ("Nation Thailand", "Brent rises to US$110.11 a barrel on 22 Oct as US orders some diplomats out of Saudi Arabia",
     "https://www.nationthailand.com/news/world/40072588"),
    ("Endowus", "Fidelity Global Dividend Fund (LU0605515963, Y-Acc-USD) - fund fees 1.04% p.a.",
     "https://endowus.com/investment-funds-list/fidelity-global-dividend-fund-LU0605515963"),
    # ---- added 2026-10-22, the 22-fund list searched (v63) ----
    ("ATRAM Trust", "ATRAM Global Health Care Feeder Fund (ATRGHCP) - trust fee incl. distribution fee 1.50% p.a.",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGHCP"),
    ("uitf.com.ph", "ATRAM Global Health Care Feeder Fund - daily NAVpu, trust fee 1.50% p.a., benchmark MSCI ACWI Health Care",
     "https://www.uitf.com.ph/daily_navpu_details.php?fund_id=435"),
    ("investa.ph / ATRAM", "ATRAM Global Health Care Feeder Fund fact sheet - target Fidelity Funds Global Healthcare, TER 1.05%",
     "https://storage.investa.ph/files/Fund/52/PDF/52_FundFactSheet_1763395696.pdf"),
    ("Fidelity International", "Fidelity Funds - Global Healthcare Fund factsheet, 31 Aug 2026 (Singapore) - Eli Lilly 8.7%, AbbVie 7.4%, 41 positions",
     "https://www.fidelityinternational.com/legal/documents/SG-en/hffs.SG-en.SG.G-HCR.pdf"),
    ("uitf.com.ph", "ATRAM Global Infra Equity Feeder Fund (A PHP units) - trust fee 1.50% p.a.",
     "https://www.uitf.com.ph/daily_navpu_details.php?fund_id=434"),
    ("Seedbox / ATRAM", "ATRAM Global Infra Equity Feeder Fund fact sheet - target changed to HSBC GIF Global Infrastructure Equity, March 2025; TER 0.80%",
     "https://file.seedbox.ph/ATRAM_GLOBAL_INFRA_EQUITY_FEEDER_FUND_KIIDS.pdf"),
    ("ATRAM Trust", "ATRAM Global Equity Opportunity Feeder Fund (PHP unit class) - trust fee 1.50% p.a.",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=14UF05P"),
    ("Seedbox / ATRAM", "ATRAM Global Equity Opportunity Feeder Fund KIID - target Allianz Thematica since April 2021; target TER 1.00% (31 Mar 2026)",
     "https://file.seedbox.ph/ATRAM_GLOBAL_EQUITY_OPPORTUNITY_FEEDER_FUND_KIIDS.pdf"),
    ("Citywire", "Allianz Global Investors Fund - Allianz Thematica AT USD - ongoing charge 1.95%",
     "https://citywire.com/selector/fund/allianz-global-investors-fund-allianz-thematica/c579592"),
    ("ATRAM Trust", "ATRAM Global Consumer Trends Feeder Fund - trust fee 1.50% p.a.",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=20UF19P"),
    ("investa.ph / ATRAM", "ATRAM Global Consumer Trends Feeder Fund fact sheet - target Invesco Global Consumer Trends, TER 0.97%",
     "https://storage.investa.ph/files/Fund/50/PDF/50_FundFactSheet_1763395688.pdf"),
    ("ATRAM Trust", "ATRAM Asian Multi-Asset Income Feeder Fund (ATRAMIP) - trust fee 1.50% p.a.; benchmark 50% MSCI AC APxJ / 50% Bloomberg EM Asia",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRAMIP"),
    ("BusinessWorld", "ATRAM Trust launches new fund - the Asian multi-asset income feeder, target Schroder Asian Asset Income Fund, Sep 2022",
     "https://bworldonline.com/banking-finance/2022/09/06/472618/atram-trust-launches-new-fund/"),
    ("Schroders", "Schroder Asian Asset Income Fund - Product Key Facts (class A USD ongoing charges)",
     "https://api.schroders.com/document-store/HKUT-Asian-Asset-Income-Fund-PKFSAPAC-HKEN.pdf"),
    ("uitf.com.ph", "ATRAM Global Allocation Feeder Fund (PHP unit class) - trust fee 1.20% p.a.",
     "https://www.uitf.com.ph/home/daily_navpu_details.php?fund_id=433&bank_id=31"),
    ("investa.ph / ATRAM", "ATRAM Global Allocation Feeder Fund fact sheet - target BGF Global Allocation A2 USD, TER 1.13%",
     "https://storage.investa.ph/files/Fund/40/PDF/40_FundFactSheet_1767270656.pdf"),
    ("J.P. Morgan Asset Management", "2027 Long-Term Capital Market Assumptions press release - global aggregate bonds 5.3%, US investment-grade credit 6.1%, US large cap 7.5%",
     "https://am.jpmorgan.com/us/en/asset-management/adv/about-us/media/press-releases/jp-morgan-releases-2027-long-term-capital-market-assumptions/"),
    ("PortfoliosLab", "iShares Global Healthcare ETF (IXJ) - monthly total returns, Oct 2025 - Sep 2026",
     "https://portfolioslab.com/symbol/IXJ"),
    ("BlackRock", "Healthcare making a comeback? - global health care up more than 10% in Q4 2025",
     "https://www.blackrock.com/au/insights/ishares/2026-comeback-year-for-healthcare"),
    ("Aristotle Capital", "4Q 2025 commentary - MSCI ACWI +3.29% (net, USD) in the quarter",
     "https://www.aristotlecap.com/wp-content/uploads/2026/01/GE-Adv-Commentary-2025-12.pdf"),
    ("Aristotle Capital", "1Q 2026 commentary - MSCI ACWI -3.20% in the quarter",
     "https://www.aristotlecap.com/wp-content/uploads/2026/04/GE-Adv-Commentary-2026_03.pdf"),
    ("Aristotle Capital", "2Q 2026 commentary - MSCI ACWI +14.93% in the quarter, 11.25% year to date",
     "https://www.aristotlecap.com/wp-content/uploads/2026/07/GE-Adv-Commentary-2026_06.pdf"),
    ("Maseco", "Q3 2026 global market review - MSCI ACWI +1.6% in the quarter, 13.0% year to date",
     "https://masecoasia.com/q3-2026-global-market-review-and-perspective/"),
    ("Goldstone Financial Group", "Q3 2026 market recap - MSCI ACWI +1.6% in Q3, +13.0% year to date",
     "https://www.goldstonefinancialgroup.com/q3-2026-market-review/"),
    ("iShares", "iShares Global Healthcare ETF (IXJ) - NAV returns to 30 Sep 2026: 1 month -1.96%, YTD 5.93%, 1 year 16.81%",
     "https://www.ishares.com/us/products/239744/ishares-global-healthcare-etf"),
    ("uitf.com.ph", "ATRAM Global Bond Income Feeder Fund - trust fee 1.00% p.a. (held out: target not confirmed)",
     "https://www.uitf.com.ph/daily_navpu_details.php?fund_id=364"),
    ("ATRAM", "ATRAM Global Bond Income Feeder Fund - fund page: trust fee 1.00% p.a., incl. distribution fee (v113)",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=19UF17P"),
    ("DragonFi", "ATRAM Global Bond Income Feeder Fund - trust fee 1.00% (v113)",
     "https://www.dragonfi.ph/market/funds/19UF17"),
    ("uitf.com.ph", "ATRAM US Equity Opportunity Feeder Fund (USD unit class) - trust fee 1.20% p.a. (held out: stale listing)",
     "https://www.uitf.com.ph/daily_navpu_details.php?fund_id=260"),
    ("Yahoo Finance", "CBOE Volatility Index (^VIX) - 19.42, +2.22 (+12.91%), day range 18.03-23.93, at the 30 Oct 2026 close (a live quote page; 16.91 at the 28 Oct close)",
     "https://finance.yahoo.com/quote/%5EVIX/"),
    ("CNBC", "CBOE Market Volatility Index (.VIX) - last 16.91, previous close 17.52, 28 Oct 2026",
     "https://www.cnbc.com/quotes/.VIX"),
    ("PC Thematic", "Daily market report, 28 Oct 2026 - VIX cooled to 16.91 from 17.52",
     "https://pcthematic.substack.com/p/daily-market-report-october-28-2026"),
    ("Associated Press via WTOP", "How major US stock indexes fared Thursday 10/29/2026 - S&P -23.59 to 7720.39, Nasdaq -365.13 to 26184.72, Dow -132.54 to 52342.56",
     "https://wtop.com/national/2026/10/how-major-us-stock-indexes-fared-thursday-10-29-2026/"),
    ("TheStreet", "Stock market today, 29 Oct 2026 - S&P 500 falls after Alphabet and Microsoft issue divergent earnings",
     "https://www.thestreet.com/stock-market-today/stock-market-today-dow-jones-sp-500-nasdaq-updates-oct-29-2026"),
    ("Yahoo Finance", "Alphabet loses $475 billion in market value, the biggest drop in its history, 29 Oct 2026",
     "https://finance.yahoo.com/markets/article/alphabet-heads-for-a-500-billion-drop-in-market-value-the-biggest-in-its-history-134824763.html"),
    ("Bureau of Economic Analysis", "GDP (advance estimate), third quarter 2026 - real GDP +3.4% at an annual rate, 29 Oct 2026",
     "https://www.bea.gov/news/2026/gdp-advance-estimate-3rd-quarter-2026"),
    ("NAW", "First estimate: 3Q US GDP growth accelerated to 3.4%, from 2.2%",
     "https://www.naw.org/mdm/news/first-estimate-3q-u-s-gdp-growth-accelerated-to-3-4/"),
    ("Bureau of Economic Analysis", "Personal income and outlays, September 2026 - PCE prices +0.5% m/m, 3.6% y/y; core +0.3%, 3.1%",
     "https://www.bea.gov/news/2026/personal-income-and-outlays-september-2026"),
    ("Xinhua", "US inflation accelerates in September on higher energy prices - saving rate 3.8%, 30 Oct 2026",
     "https://english.news.cn/20261030/380498ce182143719fe19189f4065b3d/c.html"),
    ("Fox Business", "Fed's preferred inflation gauge rose in September as third-quarter GDP beats expectations - FedWatch 79.6% for a December hike",
     "https://www.foxbusiness.com/economy/september-2026-pce-inflation"),
    ("IBTimes", "September's inflation was in line with expectations; odds of a rate hike dropped but remain high - 79.6% from 84.2%",
     "https://www.ibtimes.com/septembers-inflation-was-line-expectations-odds-rate-hike-dropped-remain-high-3809143"),
    ("European Central Bank", "Monetary policy decisions, 29 Oct 2026 - the three key rates unchanged, deposit facility 2.50%",
     "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261029~9a493adf17.en.html"),
    ("Euronews", "ECB holds rates at 2.5% as Lagarde announces early exit, 29 Oct 2026",
     "https://www.euronews.com/2026/10/29/ecb-holds-rates-at-25-as-lagarde-announces-early-exit-with-inflation-near-double-the-targe"),
    ("FXStreet / ING", "Japanese yen: weakness to persist despite a hawkish BoJ - held at 1.25%, 8-1, Takata for 1.5%, 30 Oct 2026",
     "https://www.fxstreet.com/news/japanese-yen-weakness-against-us-dollar-to-persist-despite-hawkish-boj-ing-202610301248"),
    ("Maaal", "Bank of Japan keeps interest rates unchanged and declares its inflation target met, 30 Oct 2026",
     "https://maaal.com/en/news/details/bank-of-japan-keeps-inter-b/"),
    ("Nikkei Indexes", "Nikkei Stock Average - 29 Oct 2026 close 64,659.47, +705.28 (+1.10%)",
     "https://indexes.nikkei.co.jp/en/nkave/index/profile"),
    ("News on Japan", "Japan stocks rise for a third day as the Nikkei reclaims 64,000 - 64,659.47, 29 Oct 2026",
     "https://newsonjapan.com/article/151176.php"),
    ("News on Japan", "Japan stocks plunge 1,369 points as the AI selloff hits Tokyo - 63,290.11, 30 Oct 2026",
     "https://newsonjapan.com/article/151189.php"),
    ("Japan Daily Sun", "Nikkei 225 drops 1,369.36 points (-2.12%) to 63,290.11 amid the AI selloff, 30 Oct 2026",
     "https://japandailysun.com/business/japan-stocks-plunge-1369-points-as-ai-selloff-hits-tokyo-financial-markets"),
    ("Seoul Economic Daily", "KOSPI falls 1.24% to close at 5,937.66, 29 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/29/kospi-falls-124-percent-to-close-at-593766"),
    ("SBS", "KOSPI falls 1.2% below 6,000 again; Samsung Electronics plunges over 4%, 29 Oct 2026",
     "https://news.sbs.co.kr/english/article.do?news_id=N1008821474"),
    ("Seoul Economic Daily", "KOSPI closes down 3.48% at 5,730.74, 30 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/30/kospi-closes-down-348-percent-at-573074"),
    ("Korea Times", "KOSPI falls 3.48% as US tech earnings fuel AI investment concerns, 30 Oct 2026",
     "https://www.koreatimes.co.kr/economy/others/20261030/kospi-falls-348-as-us-tech-earnings-fuel-ai-investment-concerns"),
    ("Philippine Daily Inquirer", "PSEi rebounds to 5,705 on bargain hunting, up 52.03 (0.92%), 29 Oct 2026",
     "https://business.inquirer.net/618703/psei-rebounds-to-5705-on-bargain-hunting"),
    ("BusinessWorld", "Philippine stocks rise as peso extends recovery - PSEi 5,705.58, 29 Oct 2026",
     "https://bworldonline.com/stock-market/2026/10/29/790161/philippine-stocks-rise-as-peso-extends-recovery/"),
    ("BusinessWorld", "Peso strengthens further as Fed pauses rate hike cycle - P63.85 from P64.025, 29 Oct 2026",
     "https://bworldonline.com/banking-finance/2026/10/29/790244/peso-strengthens-further-as-fed-pauses-rate-hike-cycle/"),
    ("GMA News", "Peso rebounds to P63.85:$1 after two days above the 64 level, 29 Oct 2026",
     "https://www.gmanetwork.com/news/money/economy/1007622/peso-rebounds-to-p63-85-1-after-two-days-above-64-level/story/"),
    ("AD HOC News", "VIX closes at 17.20 after a volatile session, up 0.29 (1.71%), 29 Oct 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-17-20-after-volatile-session/70430489"),
    ("PC Thematic", "Daily market report, 29 Oct 2026 - VIX ticked up to 17.20 from 16.91",
     "https://pcthematic.substack.com/p/daily-market-report-october-29-2026"),
    ("JOLT Journal", "Treasury yields on 29 Oct 2026: 10-year at 4.98% on the par curve, from 5.05% on the 28th",
     "https://www.joltjournal.com/finance/treasury-yields-october-29-2026/"),
    ("CNBC", "Oil price today, 29 Oct 2026 - Brent fell 44 cents to close at $114.88",
     "https://www.cnbc.com/2026/10/29/oil-price-today-wti-brent.html"),
    ("Gulf Today / Reuters", "Oil prices rise, Brent reaches $116.08 - December +$1.20 at 0323 GMT, 30 Oct 2026",
     "https://www.gulftoday.ae/business/2026/10/30/oil-prices-rise-brent-reaches-11608-pb"),
    ("CNBC", "Iran claims four tankers struck mines in Hormuz as strike fears grow after the midterms, 30 Oct 2026",
     "https://www.cnbc.com/2026/10/30/iran-trump-hormuz-oil-middle-east-.html"),
    ("Las Vegas Review-Journal / AP", "Mideast developments: Iran says 3 oil tankers struck mines; Central Command calls the claim false, 30 Oct 2026",
     "https://www.reviewjournal.com/news/politics-and-government/3-oil-tankers-struck-mines-in-the-strait-of-hormuz-iran-says-3906664/"),
    ("Gulf News", "Hormuz tensions rise as Iran reports tanker incidents; UKMTO confirms an incident off Oman, 30 Oct 2026",
     "https://gulfnews.com/world/mena/middle-east-war-iran-claims-tankers-hit-mines-in-strait-of-hormuz-ukmto-confirms-strike-off-oman-fired-us-general-reportedly-admitted-iran-leaks-1.500729137"),
    ("Finance Calendar", "US Employment Situation (non-farm payrolls), October 2026 - release 6 Nov 2026",
     "https://www.financecalendar.com/event/us-employment-situation-non-farm-payrolls-october-2026/"),
    ("Washington Times / AP", "Wall Street drops to its worst day since June after the sell-off for tech stocks deepens - S&P 500 7,580.07, Nasdaq 25,437.00, Dow 51,770.31, 30 Oct 2026",
     "https://www.washingtontimes.com/news/2026/oct/30/wall-street-falls-worst-day-since-june-sell-tech-stocks-deepens/"),
    ("ABC News (Australia)", "Wall Street drops to its worst day since June; Amazon lower after its profit report, 31 Oct 2026",
     "https://www.abc.net.au/news/2026-10-31/wall-street-drops-to-its-worst-day-since-june/107331332"),
    ("Stock Titan", "Stock market today, 30 Oct 2026 - Intel has its worst day since 1974 as the tech sell-off deepens",
     "https://stocktitan.net/articles/stock-market-today-live-october-30-2026"),
    ("Investrade", "Market review, 30 Oct 2026 - the VIX spiked as high as 23.93, taking out the 16 Oct 22.31 high",
     "https://investrade.com/market-review-october-30-2026/"),
    ("Korea Times / Reuters", "Oil jumps 2%, settles at 6-month highs on fears of escalation in Iran - Brent December $117.64 (+$2.76) at expiry, WTI $104.12 (+$2.12), 30 Oct 2026",
     "https://www.koreatimes.co.kr/world/20261031/oil-jumps-2-settles-at-6-month-highs-on-fears-of-escalation-in-iran"),
    ("Rallies / Reuters", "Oil jumps 2%, settles at six-month highs on fears of escalation in Iran, 30 Oct 2026",
     "https://rallies.ai/news/oil-jumps-2-settles-at-six-month-highs-on-fears-of-escalation-in-iran-6ce8eedea1b78f5d"),
    ("Daily Tribune", "Peso extends recovery as PSEi slips 0.44 percent - P63.74 from P63.85; PSEi 5,680.35, 30 Oct 2026",
     "https://tribune.net.ph/2026/10/30/peso-extends-recovery-as-psei-slips-044-percent"),
    ("Philstar", "Shares tumble, peso gains ahead of Undas break, 31 Oct 2026",
     "https://www.philstar.com/business/2026/10/31/2566735/shares-tumble-peso-gains-ahead-undas-break"),
    ("Philippine Daily Inquirer", "Looming oil price surge pulls PSEi back to 5,600 - down 25.23 (0.44%) to 5,680.35, 30 Oct 2026",
     "https://business.inquirer.net/618875/looming-oil-price-surge-pulls-psei-back-to-5600"),
    ("University of Michigan", "Surveys of Consumers, October 2026 final - sentiment 48.0, from 48.1 in September and a 46.3 first read",
     "https://news.umich.edu/as-concerns-over-purchasing-power-dominate-consumer-sentiment-moves-sideways/"),
    ("Advisor Perspectives", "Consumer sentiment at five-month low - October final 48.0, 23 Oct 2026",
     "https://www.advisorperspectives.com/dshort/updates/2026/10/23/consumer-sentiment-at-five-month-low"),
    ("CNBC", "Tankers defy sharp escalation of Iranian attacks to keep crude flowing through the Strait of Hormuz (Kpler weekly flows), 30 Oct 2026",
     "https://www.cnbc.com/2026/10/30/tanker-attack-strait-hormuz-iran-war-oil.html"),
    ("WRE News", "10-Year Treasury yield falls to 4.94% as October ends - the official constant-maturity rate 4.98% on 29 Oct, 4.94% on 30 Oct 2026",
     "https://wrenews.com/treasury-10-year-yield-494-october-30-2026-mortgage-outlook/"),
    ("Credit Market Close", "Credit market close, 30 Oct 2026 - 10Y nominal yield 4.94%, previous 4.98%, -4bp",
     "https://cloudzhu.substack.com/p/credit-market-close-october-30-ai"),
    ("Al Arabiya / Reuters", "China's factory activity marks third contraction in four months - official manufacturing PMI 49.3 in October from 50.1, 31 Oct 2026",
     "https://english.alarabiya.net/business/economy/2026/10/31/china-s-factory-activity-marks-third-contraction-in-four-months"),
    ("Nikkei Asia / Reuters", "China's factory activity marks third contraction in four months - non-manufacturing PMI 49.7 from 50.2, 31 Oct 2026",
     "https://asia.nikkei.com/economy/china-s-factory-activity-marks-third-contraction-in-four-months"),
    ("Straits Daily Brief", "Strait of Hormuz news, 31 Oct 2026 - IMF PortWatch 2 transits on 25 Oct, its most recent published day, against an 85/day baseline",
     "https://straits.live/briefs/2026-10-31"),
    ("Straits Daily Brief", "Strait of Hormuz news, 29 Oct 2026 - 35 AIS-visible vessels holding position away from berth, down from 139 on 11 Oct",
     "https://straits.live/briefs/2026-10-29"),
    ("Yahoo Finance", "Brent Crude Oil Last Day Financial Futures (BZ=F) - 113.43, +2.63 (+2.37%), January's settle on 30 Oct 2026",
     "https://finance.yahoo.com/quote/BZ%3DF/"),
    # v92 (4 Nov)
    ("AD HOC News", "Nikkei 225 closes 1.42 percent lower at 62,188.63 - down 893.23 from 63,081.86, 4 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-1-42-percent-lower-at-62-188-63/70456600"),
    ("CNBC", "Asia-Pacific markets live: the Nikkei fell more than 4% before paring losses to close 1.42% lower at 62,188.63, 4 Nov 2026",
     "https://cnbc.com/2026/11/03/stock-market-today-live-updates.html"),
    ("Seoul Economic Daily", "KOSPI Closes Up 0.62% at 5,683.80, 4 Nov 2026",
     "https://en.sedaily.com/finance/2026/11/04/kospi-closes-up-062-percent-at-568380"),
    ("Seoul Economic Daily", "KOSPI Swings 7% Before Closing Higher as U.S. Democrats Surge - opened 5,786.13, low 5,421.72, foreigners net sold 2.5072tn won, 4 Nov 2026",
     "https://en.sedaily.com/finance/2026/11/04/kospi-swings-7-percent-before-closing-higher-as-us"),
    ("Korea JoongAng Daily", "Kospi closes higher as U.S. midterm results lift battery stocks - 5,683.80, up 35.01, 4 Nov 2026",
     "https://www.koreajoongangdaily.com/business/kospi-closes-higher-on-early-us-midterm-election-outcome/12955854"),
    ("BusinessWorld", "Philippine stocks rebound on bargain hunting - PSEi +70.75 (+1.26%) to 5,694.92, 4 Nov 2026",
     "https://bworldonline.com/stock-market/2026/11/04/791468/philippine-stocks-rebound-on-bargain-hunting-6/"),
    ("Yahoo Finance", "PSEi INDEX (PSEI.PS) historical data - 5,694.92 on 4 Nov 2026",
     "https://finance.yahoo.com/quote/PSEI.PS/history/"),
    ("BusinessWorld", "Peso weakens before October inflation data - 63.535 on BAP data, 4 Nov 2026 (one source; not carried)",
     "https://bworldonline.com/banking-finance/2026/11/04/791506/peso-weakens-before-october-inflation-data/"),
    ("ActionForex", "Democrats Sweep Congress, Stocks Rebound and Dollar Sinks - FedWatch about 79.2% for a December hike, from 77.4% at Tuesday's settlement, 4 Nov 2026",
     "https://www.actionforex.com/action-insight/market-overview/659840-democrats-sweep-congress-stocks-rebound-and-dollar-sinks-whats-really-being-repriced/"),
    ("Benzinga", "Stock Market Today: futures rise as Democrats take control of Congress - a 79.2% likelihood of a December hike, 4 Nov 2026",
     "https://www.benzinga.com/markets/equities/26/11/62854452/stock-market-today-dow-jones-sp-500-futures-rise-as-democrats-take-control-of-congress-amd-amgn-nvo-in-focus"),
    ("CBS News", "2026 midterm election results as Democrats decisively win control of House and Senate, 4 Nov 2026",
     "https://www.cbsnews.com/live-updates/election-day-2026-midterms/"),
    ("CNN", "2026 Midterm Election Results Live: Democrats take control of Congress, 4 Nov 2026",
     "https://www.cnn.com/2026/11/04/politics/live-news/midterm-election-congress"),
    ("Daily Times", "US approves Qatar-presented draft deal with Iran: sources, 4 Nov 2026",
     "https://dailytimes.com.pk/1576535/us-approves-qatar-presented-draft-deal-with-iran-sources/"),
    ("The Destination", "US Approves Qatar-Presented Draft Deal to Ease Iran Tensions, 4 Nov 2026",
     "https://dailythedestination.com/us-approves-qatar-presented-draft-deal-to-ease-iran-tensions/"),
    ("investingLive", "Iran says Hormuz stays shut until demands met as US deal remains far off, 4 Nov 2026",
     "https://investinglive.com/commodities/update-iran-says-hormuz-stays-shut-until-demands-met-as-us-deal-remains-far-off"),
    ("The Korea Times / Reuters", "Iran, US still far apart on deal to end war as Qatar pushes mediation, 4 Nov 2026",
     "https://www.koreatimes.co.kr/world/20261104/iran-us-still-far-apart-on-deal-to-end-war-as-qatar-pushes-mediation"),
    ("Straits Daily Brief", "Strait of Hormuz news, 4 Nov 2026 - PortWatch's latest published day still 25 Oct (2 transits)",
     "https://straits.live/briefs/2026-11-04"),
    ("AD HOC News", "VIX closes at 20.51, down 3.03% on November 3 - one of four disputed 3 Nov prints",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-20-51-down-3-03-prozent-on-november-3/70452919"),
    ("The Industry Spread", "VIX to 19.55: spot is rich to the curve - 3 Nov 2026 VX settlements, November 19.8993, December 19.5477, January 20.1804 (one source; not carried)",
     "https://theindustryspread.com/vix-spot-rich-to-futures-curve/"),
    ("CappNotes", "Closing Look, Tuesday 3 Nov 2026 - 10-year 4.95%, 2-year 4.61%, 30-year 5.32% (market closes, not the par curve; not carried)",
     "https://cappnotes.substack.com/p/closing-look-tuesday-november-3-2026"),
    ("CNBC", "Treasury yields rise as investors weigh midterm vote, jobs data and Iran tensions, 3 Nov 2026 (market quotes; not carried)",
     "https://www.cnbc.com/2026/11/03/us-treasury-yields-bonds.html"),
    ("BLS", "Job Openings and Labor Turnover Summary, September 2026 - openings little changed at 7.5 million, 3 Nov 2026",
     "https://www.bls.gov/news.release/jolts.nr0.htm"),
    ("Daily Economics", "Openings Jump, Factory Orders Surge - JOLTS about 7.52m, factory orders +1.8%, 3 Nov 2026",
     "https://dailyeconomics.substack.com/p/openings-jump-factory-orders-surge"),
    ("Forex Factory", "US factory orders up 1.8% in September, 3 Nov 2026",
     "https://www.forexfactory.com/news/1434682-us-factory-orders-up-18-in-september"),
    ("Reuters via Investing.com", "US private payrolls rise in October, ADP says - up 86,000 against 69,000 forecast, 4 Nov 2026",
     "https://www.investing.com/news/economic-indicators/us-private-payrolls-rise-in-october-adp-says-4999414"),
    ("Investing.com", "U.S. private payrolls rise by 86,000 in October, ADP says, 4 Nov 2026",
     "https://www.investing.com/news/economic-indicators/us-private-payrolls-rise-by-86000-in-october-adp-says-4999417"),
    ("ISM via PR Newswire", "Services PMI at 54.5%; October 2026 ISM Services PMI Report, 4 Nov 2026 (one source at review; not carried)",
     "https://www.prnewswire.com/news-releases/services-pmi-at-54-5-october-2026-ism-services-pmi-report-302928112.html"),
    ("FXStreet", "China's RatingDog Services PMI eases to 50.8 in October, 4 Nov 2026",
     "https://www.fxstreet.com/news/chinas-ratingdog-services-pmi-eases-to-508-in-october-202611040148"),
    ("investingLive", "China services PMI slows to 50.8 in October as price cuts meet rising costs, 4 Nov 2026",
     "https://investinglive.com/news/china-services-pmi-slows-to-50-8-in-october-as-price-cuts-meet-rising-costs/"),
    ("Korea JoongAng Daily", "South Korea inflation slows to 2.8% in October as fuel costs surge, 3 Nov 2026",
     "https://www.koreajoongangdaily.com/business/consumer-prices-up-28-in-october-remain-in-2-range-for-2nd-month/12951998"),
    ("Xinhua", "S. Korea's October inflation remains high amid surging oil, food prices, 3 Nov 2026",
     "https://english.news.cn/asiapacific/20261103/e55b8582541f4ed2945f91f4b508f4af/c.html"),
    ("Reuters via Investing.com", "Euro zone economic growth slows to four-month low in October, PMI shows - composite 51.7 from 53.1, 4 Nov 2026",
     "https://www.investing.com/news/economy-news/euro-zone-economic-growth-slows-to-fourmonth-low-in-october-pmi-shows-4997820"),
    ("Trading and Investment News", "Euro Zone PMI: slumps to a four-month low of 51.7 in October 2026",
     "https://www.tradingandinvestmentnews.co.uk/euro-zone-pmi-october/"),
    ("BusinessWorld", "BSP: Inflation likely between 7.1-8.1% in October, 30 Oct 2026",
     "https://bworldonline.com/top-stories/2026/10/30/790449/bsp-inflation-likely-between-7-1-8-1-in-october/"),
    ("Daily Tribune", "BSP: October inflation may reach 8.1 percent, 30 Oct 2026",
     "https://tribune.net.ph/2026/10/30/bsp-october-inflation-may-reach-81-percent"),
    ("BusinessMirror", "October inflation could hit 3-year high of 7.1-8.1% - PSA releases on 5 Nov, 31 Oct 2026",
     "https://businessmirror.com.ph/2026/10/31/october-inflation-could-hit-3-year-high-of-7-1-8-1/"),
    ("Context.ph", "Treasury bill yields climb as inflation fears persist - 364-day 6.756% from 6.583%, 3 Nov 2026 (auction not carried)",
     "https://context.ph/2026/11/03/treasury-bill-yields-climb-as-inflation-fears-persist/"),
    ("BusinessMirror", "T-bill yields near 8-year highs on inflation bets - the 3 Nov 2026 auction, 91-day 6.438% from 6.264% (the base of the 9 Nov auction's moves)",
     "https://businessmirror.com.ph/2026/11/03/t-bill-yields-near-8-year-highs-on-inflation-bets/"),
    ("Thrive in Markets", "Next CPI release: Tue 10 Nov 2026, 13:30 UTC (BLS schedule)",
     "https://thriveinmarkets.com/calendar/dates/cpi-2026/"),
    ("eco3min", "Next US CPI release - October 2026 CPI on 10 Nov 2026, 8:30 ET",
     "https://eco3min.fr/en/next-us-cpi-release/"),
    ("European Central Bank", "Meetings of the Governing Council - monetary policy meeting 16-17 December 2026",
     "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html"),
    ("Finance Calendar", "Bank of Japan Rate Decision - Friday, 18 December 2026",
     "https://www.financecalendar.com/event/bank-of-japan-rate-decision-december-2026/"),
    ("TradersWeek", "Bank of Japan meeting dates 2026 - 17-18 December",
     "https://tradersweek.com/economic-calendar/boj-rate-decision"),
    # v94 (6 Nov)
    ("CNBC", "U.S. economy added 165,000 jobs in October, way more than expected; unemployment rate at 4.1%, 6 Nov 2026",
     "https://www.cnbc.com/2026/11/06/jobs-report-october-2026.html"),
    ("Fox Business", "October jobs report: US economy added 165,000 jobs last month - August and September revised up, 6 Nov 2026",
     "https://www.foxbusiness.com/economy/us-jobs-report-october-2026"),
    ("Benzinga", "October jobs report: payrolls smash estimates at 165K, 6 Nov 2026",
     "https://www.benzinga.com/markets/economic-data/26/11/62974776/october-jobs-report-nonfarm-payrolls-unemployment-rate"),
    ("The Washington Post", "U.S. economy added 29,000 jobs in September, missing estimates, 2 Oct 2026",
     "https://www.washingtonpost.com/business/2026/10/02/us-economy-added-29000-jobs-september-missing-estimates/"),
    ("CNBC", "Dow drops 1,800 points; Nasdaq tumbles into correction territory on AI tech wreck - S&P 7,353.73 (-4.36%), Nasdaq 24,315.00 (-5.52%), Dow 51,523.06 (-1,833.06), 5 Nov 2026",
     "https://www.cnbc.com/2026/11/04/stock-market-today-live-updates.html"),
    ("Fox Business", "Nasdaq tumbles 5%, Dow plunges more than 1,800 points, 5 Nov 2026",
     "https://www.foxbusiness.com/markets/stocks-nov-5-2026"),
    ("CappNotes", "Closing Look, Thursday 5 November 2026 - the closes, the chip losses and the VIX at 28.18",
     "https://cappnotes.substack.com/p/closing-look-thursday-november-5"),
    ("StockTitan", "The stock market today, 5 November 2026, closed sharply lower as the AI chip sell-off spread",
     "https://www.stocktitan.net/articles/stock-market-today-live-november-5-2026"),
    ("Reuters via Investing.com", "Brent crude jumps, settles up over $3 after tanker attacks - Brent +$3.67 (3.88%) to $98.29, WTI +$2.40 (2.72%) to $90.52, 5 Nov 2026",
     "https://www.investing.com/news/commodities-news/oil-falls-for-a-fourth-day-on-expectations-for-lower-risk-of-iran-war-escalation-5002042"),
    ("Yahoo Finance (Reuters)", "Brent crude jumps, settles up over $3 after tanker attacks, 5 Nov 2026",
     "https://ca.finance.yahoo.com/news/oil-falls-fourth-day-expectations-045943628.html"),
    ("investingLive", "WTI crude oil settles at $90.52, up 2.72%, 5 Nov 2026",
     "https://investinglive.com/commodities/wti-crude-oil-settles-at-90-52-up-2-72-as-buyers-defend-key-support/"),
    ("BigGo Finance", "Oil jumps 3.9% on new tanker strikes, yet Brent still set for a weekly plunge, 6 Nov 2026",
     "https://finance.biggo.com/news/710c1c97-f1aa-4cb4-b6c2-d77568cd5e81"),
    ("Yahoo Finance", "Markets news, 5 Nov 2026: Nasdaq plunges more than 5%, Dow drops 1,800 points - the VIX at 28.18, +69.66%",
     "https://finance.yahoo.com/markets/stocks/articles/stock-market-today-futures-mixed-130952710.html"),
    ("AD HOC News", "VIX closes at 28.18 after a 69.66% surge ahead of the US jobs report, 5 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-28-18-after-69-66-prozent-surge-ahead-of-us-jobs-report/70469496"),
    ("AD HOC News", "VIX jumps 38.05% to 22.93 - an intraday print of 5 Nov 2026 (vix_disputed_5nov)",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-jumps-38-05-prozent-to-22-93-as-equity-volatility-surges/70466652"),
    ("CNBC", "Wall Street's fear gauge surges the most since April - above 28 within 90 minutes of the open, 5 Nov 2026",
     "https://www.cnbc.com/2026/11/05/wall-streets-fear-gauge-surges-the-most-since-april-why-traders-think-it-should-be-even-higher.html"),
    ("Saxo", "Options brief, 6 Nov 2026 - the VIX at 28.18, the curve in backwardation: November 23.75, December 21.65 (one source)",
     "https://home.saxo/en-mena/content/articles/options/eight-times-the-priced-move---options-brief---6-november-2026-06112026"),
    ("Cboe", "US futures daily settlement prices - December VIX (VX/Z6) 17.9817 on 4 Nov 2026 (via search; one source)",
     "https://www.cboe.com/markets/us/futures/market-statistics/settlement/futures/daily"),
    ("Seoul Economic Daily", "KOSPI plunges 6.02% to close at 5,059.69, -324.11, 6 Nov 2026",
     "https://en.sedaily.com/finance/2026/11/06/kospi-plunges-602-percent-to-close-at-505969"),
    ("The Korea Herald", "Kospi plunges 6% amid brutal AI sell-off - 5,059.69, a circuit breaker at the open, 6 Nov 2026",
     "https://www.koreaherald.com/article/10928857"),
    ("AD HOC News", "KOSPI closes 6.02% lower at 5,059.69 after a trading halt, 6 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/kospi-closes-6-02-prozent-lower-at-5-059-69-after-trading-halt/70469507"),
    ("FourWeekMBA (Yonhap)", "Samsung, SK hynix lose $144bn as the KOSPI closes down 5.3% at 5,383.80, 5 Nov 2026",
     "https://fourweekmba.com/ai-samsung-sk-hynix-lose-144b-as-kospi-closes-down-5-3/"),
    ("Trading Economics", "South Korea stock market - 5384 on 5 Nov 2026, -5.28%",
     "https://tradingeconomics.com/south-korea/stock-market"),
    ("Seoul Economic Daily", "Korea eases margin-call rules as the KOSPI clings to 5,000 - the 140% collateral rule suspended for three months, 6 Nov 2026",
     "https://en.sedaily.com/finance/2026/11/06/korea-eases-margin-call-rules-as-kospi-clings-to-5000"),
    ("BigGo Finance", "South Korea suspends the 140% margin collateral rule for three months as the KOSPI plunges below 5,000, 6 Nov 2026",
     "https://finance.biggo.com/news/e504d8b8-b6fa-4ffa-b594-c739ce5e5578"),
    ("Nikkei Indexes", "Nikkei Stock Average - 57,434.77, -3,643.13 (-5.96%), 6 Nov 2026",
     "https://indexes.nikkei.co.jp/en/nkave"),
    ("AP via 96.1 BBB", "Global shares skid after AI worries send Wall Street tumbling - the Nikkei 6.0% lower at 57,434.77, 6 Nov 2026",
     "https://www.961bbb.com/2026/11/06/closing-bell-global-shares-skid-after-ai-worries-send-wall-street-tumbling/"),
    ("AD HOC News", "Nikkei 225 drops 5.96% to 57,434.77 as the AI sell-off deepens, 6 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-drops-5-96-prozent-to-57-434-77-as-ai-sell-off-deepens/70469621"),
    ("FINCHANNEL", "Asia stock sell-off deepens as the Nikkei loses 5.96% after the Wall Street rout - prior close 61,077.90, 6 Nov 2026",
     "https://finchannel.com/asia-stock-selloff-deepens-as-nikkei-loses-5-96-after-wall-street-rout/140765/american-business-trends/markets/2026/11/"),
    ("Trading Economics", "Japan stock market - 61078 on 5 Nov 2026, -1.79%, a fourth straight fall",
     "https://tradingeconomics.com/japan/stock-market"),
    ("Investing.com", "Japan stocks lower at close of trade; Nikkei 225 down 1.66% - the automated 5 Nov figure that does not reproduce (nikkei_disputed_5nov_pct)",
     "https://www.investing.com/news/stock-market-news/japan-stocks-lower-at-close-of-trade-nikkei-225-down-166-5002366"),
    ("BusinessWorld", "Philippine shares jump as risk appetite improves - PSEi +83.22 (+1.46%) to 5,778.14, 5 Nov 2026",
     "https://bworldonline.com/stock-market/2026/11/05/791764/philippine-shares-jump-as-risk-appetite-improves/"),
    ("The Manila Times", "Peso rebounds to P62, helps stocks extend rally, 6 Nov 2026",
     "https://www.manilatimes.net/2026/11/06/business/top-business/peso-rebounds-to-p62-helps-stocks-extend-rally/2463439"),
    ("BusinessWorld", "Peso returns to P62 level on broad dollar weakness following US election results - P62.97, 56.5 centavos stronger, 5 Nov 2026",
     "https://bworldonline.com/banking-finance/2026/11/05/791788/peso-returns-to-p62-level-on-broad-dollar-weakness-following-us-election-results/"),
    ("The Philippine Star", "Stocks rise as peso strengthens back to 62:$1, 6 Nov 2026",
     "https://www.philstar.com/business/2026/11/06/2568141/stocks-rise-peso-strengthens-back-621"),
    ("Manila Bulletin", "Peso bounces back to P62 vs US dollar, but economists warn it may not last, 5 Nov 2026",
     "https://mb.com.ph/2026/11/05/peso-bounces-back-to-62-vs-us-dollar-but-economists-warn-it-may-not-last"),
    ("The Manila Times", "Peso weakens slightly to P63:$1 - P63.055 on 6 Nov 2026 (one source)",
     "https://www.manilatimes.net/2026/11/06/business/peso-weakens-slightly-to-p631/2463900"),
    ("PSA", "Summary inflation report, consumer price index (2018=100), October 2026 - 7.8%, core 5.4%",
     "https://psa.gov.ph/content/summary-inflation-report-consumer-price-index-2018100-october-2026"),
    ("The Philippine Star", "Inflation heats up to 7.8% in October, 6 Nov 2026",
     "https://www.philstar.com/business/2026/11/06/2568143/inflation-heats-78-october"),
    ("PTV News", "PSA notes accelerated headline inflation rate in October 2026",
     "https://ptvnews.ph/psa-notes-accelerated-headline-inflation-rate-in-october-2026/"),
    ("Spot the Money", "Treasury yield curve - 4 Nov 2026 par yields: 2-year 4.58%, 10-year 4.90%, 30-year 5.28%",
     "https://spotthemoney.com/rates/treasury-yields/"),
    ("TechFlow (Jinshi)", "The probability of the Fed raising rates in December is 68.7% (CME FedWatch), 6 Nov 2026 (one source)",
     "https://www.techflowpost.com/en-US/newsletter/143261"),
    ("Pomegra", "Fed rate hike odds slip to 66% ahead of the jobs report, 5 Nov 2026 (one source)",
     "https://pomegra.io/news/fed-rate-hike-odds-slip-to-66-ahead-of-jobs-report"),
    ("ActionForex", "US jobless claims fall to 189K as layoffs stay subdued, week to 31 Oct 2026",
     "https://www.actionforex.com/live-comments/659958-us-jobless-claims-fall-to-189k-as-layoffs-stay-subdued-but-continuing-claims-edge-higher/"),
    ("US Department of Labor", "Unemployment insurance weekly claims news release - 189,000 initial claims, week ending 31 Oct 2026",
     "https://www.dol.gov/ui/data.pdf"),
    ("Reuters via Investing.com", "Qualcomm slumps as weak smartphone chip sales overshadow data-center momentum, 5 Nov 2026",
     "https://investing.com/news/stock-market-news/qualcomm-slumps-as-weak-smartphone-chip-sales-overshadow-datacenter-momentum-5002833"),
    ("SiliconANGLE", "The chips are down: Qualcomm falls on revenue miss, weak guidance; Arm and GlobalFoundries do little better, 4 Nov 2026",
     "https://siliconangle.com/2026/11/04/qualcomms-stock-falls-on-revenue-miss-and-weak-guidance-arm-and-globalfoundries-do-little-better/"),
    ("FactSet", "S&P 500 earnings season update, 30 Oct 2026 - Q3 blended growth 30.2% from 29.5%, surprises 1.9%, forward P/E 18.7",
     "https://insight.factset.com/sp-500-earnings-season-update-october-30-2026"),
    ("GainingGreen", "Q3 2026 earnings: why the other 493 are outgrowing the Mag 7 - FactSet's 30.2%, 82% beating with 60% reported",
     "https://gaininggreen.com/article/q3-2026-earnings-other-493"),
    ("FX.co", "Euro area services PMI revised lower - 51.4 final for October 2026",
     "https://www.fx.co/en/forex-news/3271898"),
    ("Al Jazeera", "Iran says tankers struck in Hormuz amid fears of new US attack, 5 Nov 2026",
     "https://www.aljazeera.com/news/2026/11/5/iran-says-tankers-struck-in-hormuz-amid-fears-of-new-us-attack"),
    ("Splash247", "Seafarer missing in Gulf tanker strike as Iran redraws its Hormuz blacklist, Nov 2026",
     "https://splash247.com/seafarer-missing-in-gulf-tanker-strike-as-iran-redraws-hormuz-blacklist/"),
    ("Arab News", "Tanker reports explosion near Oman's Khasab while transiting the Strait of Hormuz, UKMTO says, 6 Nov 2026",
     "https://www.arabnews.com/middle-east/tanker-reports-explosion-near-omans-khasab-while-transiting-strait-of-hormuz-ukmto-says-3010151"),
    ("Breitbart", "Persian Gulf tanker struck by projectiles off the coast of Qatar (UKMTO), 5 Nov 2026",
     "https://www.breitbart.com/middle-east/2026/11/05/persian-gulf-tanker-struck-projectiles-off-coast-qatar/"),
    ("Energy News", "Iran says tankers caught fire near the Strait of Hormuz after hitting mines, Nov 2026",
     "https://energynews.pro/en/iran-says-tankers-caught-fire-near-the-strait-of-hormuz-after-hitting-mines"),
    ("Al Jazeera", "Why is Iran exempting India, China, Qatar, Iraq from Hormuz restrictions? 6 Nov 2026",
     "https://www.aljazeera.com/news/2026/11/6/why-is-iran-exempting-india-china-qatar-iraq-from-hormuz-restrictions"),
    ("BusinessWorld", "Poll: Q3 GDP growth likely slowed to 2.7% - the PSA releases on 9 Nov, 5 Nov 2026",
     "https://bworldonline.com/top-stories/2026/11/05/791814/poll-q3-gdp-growth-likely-slowed-to-2-7/"),
    ("BusinessWorld", "Philippines Q2 GDP revised upward to 2.4%, 6 Nov 2026",
     "https://bworldonline.com/top-stories/2026/11/06/792007/philippines-q2-gdp-revised-upward-to-2-4/"),
    ("BusinessMirror", "PSA revises Q2 growth from 2.3% to 2.4%, 6 Nov 2026",
     "https://businessmirror.com.ph/2026/11/06/psa-revises-q2-growth-from-2-3-to-2-4/"),
    ("KED Global", "Another 'Black Friday' for the Kospi with over 6% fall; officials scurry to contain fallout with stopgap measures, 6 Nov 2026",
     "https://www.kedglobal.com/korean-stock-market/newsView/ked202611060003"),
    # v93 (4 Nov, late)
    ("Cabinet Office, ESRI", "Release schedule - July-September 2026 GDP, first preliminary estimate 16 Nov 2026 at 8:50 JST; second preliminary 8 Dec",
     "https://www.esri.cao.go.jp/en/sna/kouhyou/kouhyou_top.html"),
    ("Finance Calendar", "Japan GDP, November 2026 - the July-September first estimate on 16 Nov",
     "https://www.financecalendar.com/?p=2463"),
    ("AP via WTOP", "How major US stock indexes fared Wednesday 11/4/2026 - S&P +119.70 to 7,688.62, Dow +1,569.40 to 53,356.12, Nasdaq +364.50 to 25,736.51",
     "https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-wednesday-11-4-2026"),
    ("Yahoo Finance", "Stock market today: Dow surges 1,500 points in best day of 2026, S&P 500 and Nasdaq rally after the midterms, 4 Nov 2026",
     "https://finance.yahoo.com/markets/live/stock-market-today-dow-sp-500-nasdaq-midterm-elections-091834396.html"),
    ("TheStreet", "Stock Market Today (Nov. 4, 2026): stocks rise, oil collapses after Dems sweep midterm elections",
     "https://www.thestreet.com/stock-market-today/stock-market-today-dow-jones-sp-500-nasdaq-updates-nov-04-2026"),
    ("Investrade", "Market Review, 4 Nov 2026 - WTI settled $88.12 (-$7.97), Brent $94.62 (-$8.98, -8.67%)",
     "https://investrade.com/market-review-november-04-2026/"),
    ("Reuters via AsiaOne", "Oil slumps after midterm election rebuke to Trump raises bets on Iran war exit - Brent settled $8.98 lower at $94.62, 4 Nov 2026",
     "https://www.asiaone.com/money/oil-slumps-after-midterm-election-rebuke-trump-raises-bets-iran-war-exit"),
    ("CNN", "Dow has best post-midterm elections day in 44 years as Democrats take control of Congress - Brent settled at $94.62, lowest since 31 Aug, 4 Nov 2026",
     "https://cnn.com/2026/11/04/investing/us-markets-midterm-elections"),
    ("FinanceFeeds", "Brent Crude Oil Price: $93.52 After a 10% Crash - one of the disputed 4 Nov prints",
     "https://financefeeds.com/brent-crude-oil-price-93-iran-bull-105-bear-88/"),
    ("World Today News", "Brent crude futures drop below $100 amid US midterm results - $98.80, one of the disputed 4 Nov prints",
     "https://www.world-today-news.com/brent-crude-futures-drop-below-100-amid-us-midterm-results/"),
    ("MarketScreener", "December WTI Crude Oil Contract Closes Down $7.97, or 8.3%; Settles at $88.12 per Barrel, 4 Nov 2026",
     "https://www.marketscreener.com/news/december-wti-crude-oil-contract-closes-down-7-97-or-8-3-settles-at-88-12-per-barrel-january-br-ce785fdfde8df625"),
    ("Cboe", "VIX Volatility Products - VIX 16.61, -4.22 (-20.26%), previous close 20.83, 4 Nov 2026",
     "https://www.cboe.com/tradable-products/vix"),
    ("StreetStats", "VIX S&P 500 Volatility and MOVE - 3 Nov close 20.83",
     "https://streetstats.finance/markets/volatility"),
    ("AD HOC News", "VIX ends November 4 at 17.89, down 14.11 percent - a 4:32 pm print, one of the disputed 4 Nov figures",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-ends-november-4-at-17-89-down-14-11-percent/70459805"),
    ("GMA News", "Peso dips vs. US dollar on October inflation worries - closed P63.535:$1, 4 Nov 2026",
     "https://gmanetwork.com/news/money/economy/1008277/peso-dips-vs-us-dollar-on-october-inflation-worries/story"),
    ("investingLive", "October US ISM services 54.5 vs 54.8 expected; new orders 55.9 from 59.8, 4 Nov 2026",
     "https://investinglive.com/news/october-us-ism-services-vs-54-8-expected/"),
    ("The Private Banker", "US services growth cools to 54.5 as new orders drop almost four points, yet prices paid stay near 73, 4 Nov 2026",
     "https://leprivatebanker.com/2026/11/04/us-services-growth-cools-to-54-5-as-new-orders-drop-almost-four-points-yet-prices-paid-stay-near-73/"),
    ("Business Standard", "US-Iran draft proposes uranium transfer, reopening Hormuz within 7 days, 31 Oct 2026",
     "https://www.business-standard.com/amp/world-news/us-iran-draft-proposes-uranium-transfer-reopening-hormuz-within-7-days-126103100083_1.html"),
    ("Dawn", "Iran ready to reopen Hormuz in two days as Trump hints at deal",
     "https://www.dawn.com/news/2041754/iran-ready-to-reopen-hormuz-in-two-days-as-trump-hints-at-deal"),
    ("justETF", "JPMorgan Nasdaq Equity Premium Income Active UCITS ETF USD (dist), IE000U9J8HX9 - TER 0.35%, benchmark Nasdaq-100",
     "https://www.justetf.com/en/etf-profile.html?isin=IE000U9J8HX9"),
    ("Fidelity UK", "JPM Nasdaq Equity Premium Income Active UCITS ETF USD Dist - key statistics, ongoing charge 0.35%",
     "https://www.fidelity.co.uk/factsheet-data/factsheet/IE000U9J8HX9GBP-jpmorgan-etfs-ireland-icav/key-statistics"),
    ("HSBC Asset Management", "HSBC GIF Global Infrastructure Equity factsheet - IC class ongoing charge 1.000% (estimated), report of 30 Sep 2025",
     "https://www.assetmanagement.hsbc.co.uk/api/v1/download/document/lu2449327621/gb/en/factsheet"),
    ("Hargreaves Lansdown", "HSBC GIF Global Infrastructure Equity (BC GBP) Accumulation - ongoing charge 1.10%, 4 Sep 2026",
     "https://www.hl.co.uk/funds/fund-discounts,-prices--and--factsheets/search-results/h/hsbc-gif-global-infrastructure-equity-bc-gbp-accumulation"),
    ("Citywire", "HSBC GIF Global Infrastructure Equity ZD - ongoing charge 0.15%",
     "https://citywire.com/funds-insider/fund/hsbc-gif-global-infrastructure-equity-zd/c903549"),
    ("Taishin Bank / Schroders", "Schroder Asian Asset Income Fund notice to unitholders, 14 Oct 2026 - Schroder Investment Management Limited appointed sub-manager; structure and risk profile unchanged",
     "https://www.taishinbank.com.tw/invst/export/sites/invst/doc/public/REF20261019-1.pdf"),
    ("HSBC / Schroders", "Schroder Asian Asset Income Fund factsheet, 31 Aug 2026 - A Acc HKD management fee 1.25%",
     "https://www.hfi.hsbc.com.hk/data/hk/invest/unit/ut_fs_U62640_en.pdf"),
    ("Allianz Global Investors", "Allianz Thematica AT USD - benchmark MSCI AC World Index Total Return (Net)",
     "https://lu.allianzgi.com/en-lu/our-funds/funds/list/allianz-thematica-at-usd"),
    ("Allianz Global Investors", "Allianz Thematica AT (H2-SGD) - total expense ratio 1.95%, 30 Oct 2026",
     "https://sg.allianzgi.com/en-sg/retail/products-solutions/recognised-fund/allianz-thematica-at-h2-sgd-sgd"),
    ("J.P. Morgan Asset Management", "JPMorgan Asia Equity Dividend Fund factsheet, end-Aug 2026 - management fee 1.5% p.a.",
     "https://am.jpmorgan.com/content/dam/jpm-am-aem/asiapacific/hk/en/literature/fact-sheet/jpmorgan_asia_equity_dividend_e.pdf"),
    ("Investing.com", "JPMorgan Asia Equity Dividend - total expenses 1.82% (HKD class, undated)",
     "https://www.investing.com/funds/jpmorgan-asia-equity-dividend-mth-u-holdings"),
    ("Invesco", "Invesco Global Consumer Trends Fund factsheet, 31 Aug 2026 (Z AUD Hgd) - ongoing costs 1.14%",
     "https://dng-api.invesco.com/cache/v1/accounts/en_LU/shareclasses/LU1701683481/factsheet?idType=isin&documentType=MR&productType=GPR"),
    ("Hargreaves Lansdown", "Invesco Global Consumer Trends A USD Accumulation - ongoing charge 1.87%",
     "https://www.hl.co.uk/funds/fund-discounts,-prices--and--factsheets/search-results/i/invesco-consumer-trends-a-usd-accumulation-inclusive"),
    ("BlackRock", "BGF Global Allocation Fund A2 USD - ongoing charge 1.77%, net assets at 30 Oct 2026",
     "https://www.blackrock.com/sg/en/products/228333/bgf-global-allocation-fund-a2-usd"),
    ("BlackRock", "BGF Global Allocation Fund A2 USD factsheet, August 2026 - ongoing charge 1.78%",
     "https://www.blackrock.com/americas-offshore/en/literature/fact-sheet/bgf-global-allocation-fund-class-a2-usd-factsheet-lu0072462426-lm-en-individual.pdf"),
    ("Investa / ATRAM", "ATRAM US Multi-Asset Income Feeder Fund fact sheet - fully invested in the Franklin Income Fund from 27 Mar 2026",
     "https://storage.investa.ph/files/Fund/48/PDF/48_FundFactSheet_1787710319.pdf"),
    # v95 (6 Nov, cut-off 23:32 UTC)
    ("CNBC", "S&P 500 rises, Nasdaq rebounds as chip stocks recover after Thursday's rout - S&P 7,376.86 (+0.31%), Nasdaq 24,579.42 (+1.09%), Dow 51,285.73 (-237.33), 6 Nov 2026",
     "https://www.cnbc.com/2026/11/05/stock-market-today-live-updates.html"),
    ("The Motley Fool", "Stock market today, 6 Nov 2026: Micron jumps as chip stocks rebound from Thursday's rout",
     "https://www.fool.com/coverage/stock-market-today/2026/11/06/stock-market-today-nov-6-micron-technology-jumps-as-chip-stocks-rebound-from-thursday-s-rout/"),
    ("UPI", "Nasdaq rebounds as tech stocks recover; Dow slips, 6 Nov 2026",
     "https://www.upi.com/Top_News/US/2026/11/06/nasdaq-rebounds-tech-stocks/5901794005326"),
    ("AP via Yahoo Finance", "How major US stock indexes fared, Friday 6 Nov 2026",
     "https://au.finance.yahoo.com/news/major-us-stock-indexes-fared-212037857.html"),
    ("CNBC", "Oil prices: Brent settles at $98.32, WTI at $90.83, 6 Nov 2026",
     "https://www.cnbc.com/2026/11/06/oil-price-today-brent-wti.html"),
    ("Bloomberg via Rigzone", "Oil posts biggest weekly drop since 2022, 6 Nov 2026",
     "https://www.rigzone.com/news/wire/oil_posts_biggest_weekly_drop_since_2022-06-nov-2026-185035-article/"),
    ("EnergyNow", "Oil prices plunge 13% in one week as US election results raise hopes of Iran peace deal - WTI closes below $91, Brent below $99, 6 Nov 2026",
     "https://energynow.com/2026/11/oil-prices-plunge-13-in-one-week-as-u-s-election-results-raise-hopes-of-iran-peace-deal-wti-closes-below-91-brent-below-99/"),
    ("AD HOC News", "VIX closes at 23.72, down 15.83%, as volatility eases, 6 Nov 2026 (vix_disputed_6nov)",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-23-72-down-15-83-prozent-as-volatility-eases/70472314"),
    ("Benzinga", "Stock market today: Nasdaq 100 rebounds as chip stocks recover and payrolls beat - the VIX at 23.67, 6 Nov 2026 (vix_disputed_6nov)",
     "https://www.benzinga.com/markets/equities/26/11/62998202/stock-market-today-nasdaq-100-rebounds-chip-stocks-payrolls-beat"),
    ("Daily Tribune", "PSEi ends lower, peso slips back to P63 per dollar - PSEi -16.19 to 5,761.95; P63.055, 6 Nov 2026",
     "https://tribune.net.ph/2026/11/06/psei-ends-lower-peso-slips-back-p63-per-dollar"),
    ("The Manila Times", "Peso logs 1% weekly gain; stock market ends lower - PSEi 5,761.95, 7 Nov 2026",
     "https://www.manilatimes.net/2026/11/07/business/top-business/peso-logs-1-weekly-gain-stock-market-ends-lower/2464355"),
    ("Philippine News Agency", "PSEi, PHP end week down due to uncertainties, 6 Nov 2026",
     "https://www.pna.gov.ph/article/psei-php-end-week-down-due-to-uncertainties"),
    ("Daily Economics", "Jobs surge, hike odds rise - FedWatch's December hike at 75.1% from 66.9%, 6 Nov 2026 (fed_hike_odds_dec_disputed_6nov_post)",
     "https://dailyeconomics.substack.com/p/jobs-surge-hike-odds-rise"),
    ("BlockBeats via KuCoin", "US nonfarm payrolls boost the probability of a December Fed hike to 77.7%, 6 Nov 2026 (fed_hike_odds_dec_disputed_6nov_post)",
     "https://www.kucoin.com/news/flash/u-s-nonfarm-payrolls-boost-probability-of-fed-rate-hike-in-december-to-77-7"),
    ("Real Estate News", "Housing market may see more churn after strong job gains - a December hike at 79.1% on FedWatch, 6 Nov 2026 (fed_hike_odds_dec_disputed_6nov_post)",
     "https://www.realestatenews.com/2026/11/06/housing-market-may-see-more-churn-after-strong-job-gains"),
    ("The Private Banker", "Treasuries slip as payrolls beat lifts Fed December hike bets near 70%, 6 Nov 2026",
     "https://leprivatebanker.com/2026/11/06/treasuries-slip-as-payrolls-beat-lifts-fed-december-hike-bets-near-70-unwinding-part-of-thursdays-haven-rally/"),
    ("CNBC", "10-year Treasury yield is little changed after stronger-than-expected October jobs report, 6 Nov 2026 (a session reading)",
     "https://www.cnbc.com/2026/11/06/treasury-yields-inch-lower-as-investors-look-ahead-to-key-jobs-data-.html"),
    ("Finimize", "Strong US jobs report pushed Treasury yields higher - the 10-year 4.878% in the session, 6 Nov 2026",
     "https://finimize.com/content/strong-us-jobs-report-pushed-treasury-yields-higher"),
    ("Eurostat", "Volume of retail trade down by 0.7% in the euro area and by 0.6% in the EU - September 2026, released 6 Nov 2026",
     "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-06112026-ap"),
    ("Sharecast", "Eurozone retail sales decline more than expected - -0.7% against -0.1% forecast, 6 Nov 2026",
     "https://www.sharecast.com/news/international-economic/eurozone-retail-sales-decline-more-than-expected--24068588.html"),
    ("Quartz", "Eurozone retail sales fell sharply in September, led by a slump in Germany, 6 Nov 2026",
     "https://qz.com/eurozone-retail-sales-september-germany-slump-110626"),
    ("TASS", "US continues talks with Iran - Trump, 6 Nov 2026",
     "https://tass.com/world/2214091"),
    ("The Times of Israel", "US-Iran talks show signs of progress even as Trump weighs renewed strikes, 6 Nov 2026",
     "https://timesofisrael.com/us-iran-talks-show-signs-of-progress-even-as-trump-weighs-renewed-strikes"),
    ("Fox News", "Trump weighs resuming Iran war as CENTCOM prepares for possible strikes, 5-6 Nov 2026",
     "https://www.foxnews.com/live-news/iran-war-news-trump-israel-elections-november-5"),
    ("Kurdistan24", "US prepares for possible Iran strikes while regional mediators seek deal, 6 Nov 2026",
     "https://www.kurdistan24.net/en/story/951089/us-prepares-for-possible-iran-strikes-while-regional-mediators-seek-deal"),
    ("House of Saud (citing Axios)", "Qatar submits a 48-hour, two-stage plan to the US and Iran; neither has accepted, 6 Nov 2026 (one report)",
     "https://houseofsaud.com/qatar-48hr-plan-hormuz-nov6/"),
    ("Straits Daily Brief", "Strait of Hormuz news, 6 Nov 2026 - 136 AIS-visible vessels holding position (one source, not carried); PortWatch still at 25 Oct",
     "https://straits.live/briefs/2026-11-06"),
    ("Lundgreen's Investor Insights", "Next week in China, 9-13 November 2026 - October CPI and PPI on 9 Nov",
     "https://www.lundgreensinvestorinsights.com/next-week-in-china-9-13-november-2026/"),
    ("Trading Economics", "Week ahead from 9 Nov 2026 - China's October inflation and trade data",
     "https://tradingeconomics.com/calendar?article=29378&g=top&importance=2&startdate=2026-11-06"),
    ("Investing.com", "Nvidia schedules its Q3 fiscal 2027 earnings call for 17 Nov (re-confirmed 12 Nov 2026)",
     "https://www.investing.com/news/company-news/nvidia-schedules-q3-fiscal-2027-earnings-call-for-nov-17-93CH-4980909"),
    ("MarketBeat", "Nvidia Q3 2027 earnings date - 17 Nov 2026, after the close",
     "https://www.marketbeat.com/earnings/reports/2026-11-17-nvidia-co-stock/"),
    ("Investing.com", "South Korea interest rate decision - next release 26 Nov 2026; 3.00% on 22 Oct",
     "https://www.investing.com/economic-calendar/interest-rate-decision-473"),
    ("Robinhood", "Bank of Korea decision, 26 Nov 2026 - event contract",
     "https://robinhood.com/us/en/prediction-markets/economics/events/bank-of-korea-decision-november-26-2026-nov-26-2026/"),
    ("Seoul Economic Daily", "Korea to hold rate in October, raise in November: survey - 18 of 20 name November, 18 Oct 2026",
     "https://en.sedaily.com/finance/2026/10/18/korea-to-hold-rate-in-october-raise-in-november-survey"),
    ("The Kyunghyang Shinmun", "Prevailing view points to another base-rate hike by the Bank of Korea in November, 22 Oct 2026",
     "https://www.khan.co.kr/en/article/202610221648047/"),
    ("Manulife Investment Management (HK), Invesco's notice", "Invesco Funds notice to shareholders, 28 Aug 2026 - Global Consumer Trends may hold up to 10% in China A-shares via Stock Connect from 28 Sep 2026",
     "https://www.manulifeim.com.hk/content/dam/wam/hk/en/funds/announcement/20260828-invesco-notice-to-shareholders.pdf"),
    ("Hang Seng Bank, Invesco's key facts", "Invesco Global Consumer Trends Fund - product key facts, 28 Aug 2026: up to 10% of NAV in China A-shares via Stock Connect",
     "https://cms.hangseng.com/ods/0c00001oo1/odmm/0c00001oo1odmm1431127e_20260828.pdf"),
    ("Fidelity Adviser Solutions", "Mergers and launches - Allianz Thematica Fund C Acc (GB00BMV5S813) converted into Allianz Best Styles Global AC Equity, 6 Mar 2026",
     "https://adviserservices.fidelity.co.uk/secure/important-updates/fund-updates/mergers-and-launches/"),
    ("BlackRock", "BlackRock Global Funds prospectus, 17 Sep 2026 - two other sub-funds liquidated from 23 Sep",
     "https://www.blackrock.com/uk/literature/prospectus/blackrock-global-funds-prospectus-en.pdf"),
    ("BlackRock", "BlackRock Global Funds Singapore prospectus, 24 Sep 2026 - Global Allocation Fund listed",
     "https://www.blackrock.com/sg/en/literature/prospectus/bgf-singapore-prospectus-sg.pdf"),
    # v97 (7 Nov, cut-off 07:51 UTC)
    ("CappNotes", "Closing Look, Friday 6 November 2026 - the VIX 25.64 (-9.01%), the 10-year 4.86%, the 30-year 5.26% (vix_disputed_6nov)",
     "https://cappnotes.substack.com/p/closing-look-friday-november-6-2026"),
    ("Benzinga", "Nasdaq's 5.5% wipeout and AI's next reality check - the 10-year to 4.84% from 4.90%, the 2-year to 4.46% from 4.58%, 5 Nov 2026",
     "https://www.benzinga.com/opinion/26/11/62970305/nasdaq-wipeout-ai-next-reality-check-irs-new-tax-brackets"),
    ("dshort via ETF Trends", "Treasury Yields Snapshot, 6 Nov 2026 - the 10-year 4.86%, the 2-year 4.51%, on the Treasury's par curve",
     "https://www.etftrends.com/fixed-income-content-hub/treasury-yields-snapshot-november-6-2026/"),
    ("Yahoo Finance", "Stock market today, Friday 6 November 2026 - Nasdaq and S&P rebound, Dow slips to cap a bruising week for AI stocks",
     "https://finance.yahoo.com/markets/live/stock-market-today-friday-november-6-dow-sp-500-nasdaq-jobs-report-earnings-135953863.html"),
    ("Trading Economics", "US 2-year note yield - 4.53% on 6 Nov 2026 (ust_2y_disputed_6nov)",
     "https://tradingeconomics.com/united-states/2-year-note-yield"),
    ("Briefs", "Treasury yields jump after hot jobs report - the 2-year 4.524%, 6 Nov 2026 (ust_2y_disputed_6nov)",
     "https://www.briefs.co/news/treasury-yields-climb-as-a-hotter-jobs-report-resets-rate-hi/"),
    ("Stocktwits", "The weekly spread: what shaped US Treasury yields and the dollar this week - the 30-year 5.31% on 5 Nov (ust_30y_disputed_5nov)",
     "https://stocktwits.com/news-articles/markets/equity/the-weekly-spread-what-shaped-us-treasury-yields-and-the-dollar-this-week/cNGlQjfR94M"),
    ("Al Jazeera", "Iran war live, 6 Nov 2026 - the IRGC says a US drone was downed over Qeshm and tankers hit (one source, not carried)",
     "https://www.aljazeera.com/amp/news/liveblog/2026/11/6/iran-war-live-trump-warns-us-may-have-to-destroy-rest-of-iran"),
    ("Trading Economics", "China balance of trade - October data scheduled for 10 Nov 2026 (one source, not listed)",
     "https://tradingeconomics.com/china/balance-of-trade"),
    # v98 (10 Nov, cut-off 23:50 UTC, moved forward twice from 04:29)
    ("CNBC", "Stock market news for 9 Nov 2026 - the S&P 500 +2.35% to 7,549.94, its best day since April; the Dow +1,104.02; the Nasdaq +2.74%",
     "https://www.cnbc.com/2026/11/08/stock-market-today-live-updates.html"),
    ("The Motley Fool via Yahoo Finance", "Stock market today, 9 Nov 2026: markets rally as semiconductor gains lift the Nasdaq - the 10-year up 2bp to 4.88%",
     "https://finance.yahoo.com/markets/stocks/articles/stock-market-today-nov-9-222339218.html"),
    ("AP via BNN Bloomberg", "US stocks rally as oil prices swing lower, 9 Nov 2026",
     "https://bnnbloomberg.ca/markets/dow-jones/2026/11/09/world-markets-bounce-back-after-a-recovery-for-ai-stocks-on-wall-street"),
    ("TV News Check", "Dow jumps 1,104; Nasdaq climbs 674; S&P 500 adds 173 - 9 Nov 2026",
     "https://tvnewscheck.com/business/article/dow-jumps-1104-nasdaq-climbs-674-sp-500-adds-173/"),
    ("Reuters via Investing.com", "Oil down more than $7 a barrel in post-settlement trade as Trump signals restraint on Iran - Brent settled down $5.75 (5.85%) at $92.57, 9 Nov 2026",
     "https://www.investing.com/news/commodities-news/oil-falls-on-open-as-trump-says-fresh-iran-attacks-unlikely-5010359"),
    ("SBS News", "Oil prices plunge as Trump signals restraint on further Iran strikes - January Brent -5.85%, December WTI -4.38%, 9 Nov 2026",
     "https://news.sbs.co.kr/english/article.do?news_id=N1008838192"),
    ("GuruFocus", "Oil prices drop amid Middle East tensions and diplomatic optimism - December WTI $86.85, January Brent $92.57, 9 Nov 2026",
     "https://www.gurufocus.com/news/9186258/oil-prices-drop-amid-middle-east-tensions-and-diplomatic-optimism"),
    ("Bloomberg", "Oil falls to August lows on signs of Iran war peace progress - Brent sank 5.9% to settle above $92, 9 Nov 2026",
     "https://www.bloomberg.com/news/articles/2026-11-09/oil-falls-on-unconfirmed-report-that-iran-eased-hormuz-demands"),
    ("Xinhua via The Star", "Crude futures settle higher - January Brent +43 cents (0.68%) to $64.06, 10 Nov 2025 (the year-ago base)",
     "https://www.thestar.com.my/news/world/2025/11/11/crude-futures-settle-higher"),
    ("Reuters via Pipeline & Gas Journal", "Oil rises as tight fuel supplies offset crude surplus fears - Brent +43 cents, WTI $60.13, 10 Nov 2025",
     "https://pgjonline.com/news/2025/november/oil-rises-as-tight-fuel-supplies-offset-crude-surplus-fears"),
    ("CappNotes", "Closing Look, Monday 9 November 2026 - the VIX -22.31% to 19.92; the 2-year 4.56% from 4.51%; the 10-year 4.88% from 4.86%",
     "https://cappnotes.substack.com/p/closing-look-monday-november-9-2026"),
    ("The Weekend Spread", "The Close, Monday 9 November 2026 - the VIX 19.92, its first close under 20 since the sell-off; the 10-year 4.88%, the 2-year 4.56%, the 30-year flat at 5.26%",
     "https://theweekendspread.substack.com/p/the-close-monday-november-9-2026"),
    ("AD HOC News", "VIX closes at 19.92 after 22.31% slide, 9 Nov 2026 (Moomoo data; previous close 25.64)",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-19-92-after-22-31-prozent-slide/70483293"),
    ("JournalArta", "Stock market today: S&P 500 up 2.35%, Nasdaq up 2.74% - the VIX at 20.02, 9 Nov 2026 (vix_disputed_9nov)",
     "https://journalarta.com/en/2026/11/10/stock-market-today-sp-500-surges-2-35-to-7549-94-and-nasdaq-jumps-2-74-as-oil-falls-and-vix-drops/"),
    ("Saxo", "The spike settles, the curve stays inverted - options brief, 9 Nov 2026: the VIX at 25.64 on 6 Nov, November future 22.25, December 21.10 (one source; the strip is not re-quoted)",
     "https://www.home.saxo/content/articles/options/the-spike-settles-the-curve-stays-inverted---options-brief---9-november-2026-09112026"),
    ("FRED", "DGS30, 30-year Treasury constant maturity - 5.25% on 5 Nov and 5.26% on 6 Nov 2026 (read through search; settles ust_30y_disputed_5nov)",
     "https://fred.stlouisfed.org/series/dgs30"),
    ("FXStreet", "Gold defies Fed hike bets - FedWatch has a December hike at 84%, up from last Friday's 76%, 9 Nov 2026",
     "https://www.fxstreet.com/news/gold-defies-fed-hike-bets-tops-4-100-as-oil-rout-hits-the-usd-202611092026"),
    ("TheStreet Pro", "AI bounce drives broad market rally - December hike odds at 85% from 77%, 9 Nov 2026 (fed_hike_odds_dec_disputed_9nov)",
     "https://pro.thestreet.com/market-commentary/ai-bounce-drives-broad-market-rally"),
    ("PSA", "GDP grows by 2.1 percent in the third quarter of 2026, 9 Nov 2026",
     "https://psa.gov.ph/content/gdp-grows-21-percent-third-quarter-2026"),
    ("BusinessWorld", "Philippine GDP grows 2.1% in Q3, weakest since pandemic - against a 2.7% poll median; 0.1% on the quarter, 9 Nov 2026",
     "https://bworldonline.com/top-stories/2026/11/09/792325/philippine-gdp-grows-2-1-in-q3-weakest-since-pandemic/"),
    ("Rappler", "Philippine economic growth slows further to 2.1% in Q3 2026 - 2.5% over nine months",
     "https://www.rappler.com/business/gross-domestic-product-philippines-q3-2026/"),
    ("BusinessWorld", "Peso weakens sharply on strong dollar, Q3 GDP disappointment - 63.31 from 63.055, 9 Nov 2026",
     "https://bworldonline.com/banking-finance/2026/11/09/792503/peso-weakens-sharply-on-strong-dollar-q3-gdp-disappointment/"),
    ("Malaya Business Insight", "Peso weakens to 63.31 per dollar on soft GDP, 9 Nov 2026",
     "https://malaya.com.ph/business/business-news/peso-weakens-to-63-31-per-dollar-on-soft-gdp/"),
    ("PNA", "Stocks, peso end weaker on sluggish Q3 GDP growth - the PSEi -84.03 (-1.46%) to 5,677.92, 9 Nov 2026",
     "https://www.pna.gov.ph/article/stocks-peso-end-weaker-on-sluggish-q3-gdp-growth"),
    ("Daily Tribune", "Slower growth tanks stocks as peso weakens - the PSEi 5,677.92, the peso 63.31, 9 Nov 2026",
     "https://tribune.net.ph/2026/11/09/slower-growth-tanks-stocks-as-peso-weakens"),
    ("BusinessWorld", "Debt yields climb further as high inflation bolsters rate hike bets - 91-day 6.493%, 182-day 6.719%, 364-day 6.855%, P45bn fully awarded, 9 Nov 2026",
     "https://bworldonline.com/banking-finance/2026/11/09/792504/debt-yields-climb-further-as-high-inflation-bolsters-rate-hike-bets/"),
    ("BusinessMirror", "Yields highest in years amid stagflation concerns - the 9 Nov 2026 T-bill auction, 91-day 6.493% from 6.438%",
     "https://businessmirror.com.ph/2026/11/09/yields-highest-in-years-amid-stagflation-concerns/"),
    ("Reuters via MarketScreener", "Japan's Nikkei rebounds from bear market as tech stocks recover, 9 Nov 2026",
     "https://marketscreener.com/news/japan-s-nikkei-rebounds-from-bear-market-as-tech-stocks-recover-ce785fd3d88cfe27"),
    ("TokenPost", "Nikkei 225 gains 2.33% to 58,775.50 as South Korea's KOSPI falls, 9 Nov 2026",
     "https://www.tokenpost.com/news/investing/52115"),
    ("Seoul Economic Daily", "KOSPI erases 2% rally, clings to 5,000 line - 5,018.85, -40.84 (-0.81%), 9 Nov 2026",
     "https://en.sedaily.com/finance/2026/11/09/kospi-erases-2-percent-rally-clings-to-5000-line"),
    ("The Korea Times", "KOSPI barely holds 5,000, fails to regain momentum, 9 Nov 2026",
     "https://www.koreatimes.co.kr/economy/20261109/kospi-barely-holds-5000-fails-to-regain-momentum"),
    ("Xinhua", "China's CPI up 0.7 pct in October, 9 Nov 2026",
     "https://english.news.cn/20261109/8cba51c016304f11a089bb1d290bf020/c.html"),
    ("SCMP", "China's factory-gate inflation accelerates in October with the highest increase since 2022 - PPI +5.7% against 5.3% expected",
     "https://www.scmp.com/economy/economic-indicators/article/3373727/chinas-factory-gate-prices-continue-rise-ppi-most-2022-amid-iran-war"),
    ("CNBC", "China exports, imports soar past expectations in October - exports +35.2%, imports +41.6%, 10 Nov 2026",
     "https://www.cnbc.com/2026/11/10/china-trade-october-exports-imports-surplus-.html"),
    ("SCMP", "China's imports outpace exports in October - the surplus $105.3bn from $133.53bn, 10 Nov 2026",
     "https://www.scmp.com/economy/economic-indicators/article/3373871/chinas-imports-outpace-exports-october-beijing-seeks-address-imbalance"),
    ("The Japan Times", "BOJ summary suggests good chance of December interest rate hike, 10 Nov 2026",
     "https://www.japantimes.co.jp/business/2026/11/10/economy/boj-summary-opinions-october/"),
    ("Reuters via Investing.com", "Some in BOJ called for faster rate hikes, October summary shows, 10 Nov 2026",
     "https://www.investing.com/news/economy-news/some-in-boj-called-for-faster-rate-hikes-october-summary-shows-5013794"),
    ("Axios", "Trump to meet Qatari prime minister about mediation efforts with Iran, 9 Nov 2026",
     "https://www.axios.com/2026/11/09/trump-qatar-prime-minister-iran-war-mediation"),
    ("Arab News", "Trump says Iran war is militarily effectively over after Qatar PM talks, 9 Nov 2026",
     "https://www.arabnews.com/middle-east/trump-says-iran-war-is-militarily-effectively-over-after-qatar-pm-talks-3010816"),
    ("Israel Hayom", "$8 billion lifeline? Iranian deal set to land on Trump's desk, 9 Nov 2026",
     "https://www.israelhayom.com/2026/11/09/8-billion-lifeline-iranian-deal-set-to-land-on-trumps-desk/"),
    ("Oilprice", "Oil sinks to $94 as Iran's $8 billion Hormuz deal heads to Trump, 9 Nov 2026",
     "https://oilprice.com/Latest-Energy-News/World-News/Oil-Sinks-to-94-as-Irans-8-Billion-Hormuz-Deal-Heads-to-Trump.html"),
    ("Splash247", "Hormuz suffers weekend of fire - two tankers hit on 7 Nov 2026 (UKMTO), a bulk carrier disabled by US forces",
     "https://splash247.com/hormuz-suffers-weekend-of-fire/"),
    ("Seatrade Maritime", "Crew abandon tanker in Hormuz, US strikes bulker in Gulf of Oman, 7 Nov 2026",
     "https://www.seatrade-maritime.com/security/crew-abandon-tanker-in-hormuz-us-strikes-bulker-in-gulf-of-oman"),
    ("The Maritime Executive", "Tanker burns after strike in Strait of Hormuz, 7 Nov 2026",
     "https://maritime-executive.com/article/tanker-burns-after-strike-in-strait-of-hormuz"),
    ("Straits", "Strait of Hormuz news, 10 Nov 2026 - PortWatch's latest day is 1 Nov: 1 transit against an 85 baseline",
     "https://straits.live/briefs/2026-11-10"),
    ("hormuz.now", "How many ships crossed the Strait of Hormuz today - its daily table's PortWatch column: 1 on 1 Nov 2026 (4.4 a day over the week to it); 2 on 15 Nov (v121)",
     "https://hormuz.now/traffic"),
    ("fedratecalc", "November 2026 US economic calendar - PPI on 13 Nov, retail sales on 17 Nov, FOMC minutes on 18 Nov",
     "https://fedratecalc.com/us-economic-calendar/november-2026/"),
    ("TradingKey", "The week ahead: October CPI and PPI due, 9-13 Nov 2026",
     "https://tradingkey.com/analysis/stocks/us-stocks/262294759-week-ahead-october-cpi-ppi-coreweave-cisco-applied-materials-tradingkey"),
    ("Smart Calendars", "US economic calendar 2026 - advance retail sales for October on 17 Nov 2026",
     "https://www.smartcalendars.ai/en/feeds/us-economic-calendar"),
    ("Wikipedia", "APEC China 2026 - the economic leaders' meeting in Shenzhen on 18-19 Nov 2026",
     "https://en.wikipedia.org/wiki/APEC_China_2026"),
    ("News Tribune", "Trump thinks he will meet Xi and Putin at China APEC summit, 9 Nov 2026",
     "https://www.newstribune.com/news/2026/nov/09/trump-thinks-he-will-meet-xi-and-putin-at-china-apec-summit/"),
    ("ATRAM", "ATRAM Global Allocation Feeder Fund (PHP unit class) fund page - trust fee 1.50% p.a.; 1-year return 13.55% at 4 Nov 2026 (read through search)",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGAAP"),
    ("DragonFi", "ATRAM Global Allocation Feeder Fund - trust fee 1.50% a year",
     "https://dragonfi.ph/market/funds/14UF06"),
    ("ATRAM", "ATRAM Asia Equity Opportunity Feeder Fund fund page - trust fee 1.50% p.a., KIIDS dated July 2026, Declaration of Trust dated 16 Jul 2026; 1 year 18.24% to 11 Nov 2026 (read through search; one source)",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRASEQ"),
    ("uitf.com.ph", "Daily NAVpu, ATRAM Trust - the feeders' 1-year returns as of 5 Nov 2026, and ROI-YOY to 11 Nov 2026 (read through search)",
     "https://uitf.com.ph/daily_navpu.php?bank_id=31"),
    ("Endowus", "Fidelity Global Technology Fund, LU1560650563 - 1-year return 13.37% as of 3 Nov 2026",
     "https://endowus.com/en-hk/investment-funds-list/fidelity-global-technology-fund-LU1560650563"),
    ("Citywire", "Fidelity Funds - Global Technology Fund: Y-Acc-USD ongoing charge 1.04%",
     "https://citywire.com/selector/fund/fidelity-funds-global-technology-fund/c11177"),
    ("Citywire", "Fidelity Funds - Global Healthcare Fund: Y-Acc-USD ongoing charge 1.05%",
     "https://citywire.com/funds-insider/fund/fidelity-funds-global-healthcare-fund/c59880"),
    ("HSBC (Allianz's factsheet)", "Allianz Thematica factsheet, 31 Aug 2026 - TER 1.95%; top holdings Microsoft, Apple, Nvidia, TSMC, Amazon, Alphabet",
     "https://www.hfi.hsbc.com.hk/data/hk/invest/unit/ut_fs_U63213_en.pdf"),
    ("ATRAM", "ATRAM Global Equity High Income Feeder Fund fund page - launched 29 Sep 2026, trust fee 1.50% p.a., benchmark MSCI ACWI Minimum Volatility (held out)",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGHIP"),
    ("ATRAM", "ATRAM Global Gold Equity Feeder Fund fund page - launched 15 Jul 2026, managed by BlackRock, benchmark MSCI ACWI Select Gold Miners IMI (held out)",
     "https://www.atram.com.ph/funds/uitf-funds/details?fund=ATRGLDP"),
    ("AD HOC News", "Nikkei 225 closes at 60,459.58, up 2.87% (+1,684.08), 10 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-at-60-459-58-up-2-87-prozent/70485879"),
    ("AP via CP24", "World shares rise after technology shares advance on Wall Street ahead of US inflation data, 10 Nov 2026",
     "https://www.cp24.com/news/money/2026/11/10/world-shares-rise-after-technology-shares-advance-on-wall-street-ahead-of-us-inflation-data/"),
    ("The Korea Times", "Korean stocks surge over 4% as risk appetite returns - the KOSPI 5,239.13, +220.28 (+4.39%), 10 Nov 2026",
     "https://www.koreatimes.co.kr/economy/20261110/korean-stocks-surge-over-4-as-risk-appetite-returns"),
    ("Korea JoongAng Daily", "Kospi jumps 4.4% as Samsung, SK hynix rally and oil prices fall, 10 Nov 2026",
     "https://www.koreajoongangdaily.com/business/kospi-gains-439-driven-by-technology-shares-hopes-of-end-to-iran-war/12965633"),
    ("Seoul Economic Daily", "Samsung, SK hynix lead KOSPI 4.4% rebound past 5,200 - the first buy-side sidecar in nine sessions, 10 Nov 2026",
     "https://en.sedaily.com/market/2026/11/10/samsung-sk-hynix-lead-kospi-44-percent-rebound-past-5200"),
    ("BusinessWorld", "Stocks go up as oil price slide boosts sentiment - the PSEi +38.23 (+0.67%) to 5,716.15, 10 Nov 2026",
     "https://bworldonline.com/stock-market/2026/11/10/792843/stocks-go-up-as-oil-price-slide-boosts-sentiment/"),
    ("Investing.com", "PSEi Composite quote page - close 5,716.15, previous close 5,677.92, 10 Nov 2026",
     "https://www.investing.com/indices/psei-composite"),
    ("BusinessWorld", "Peso jumps to P62 level as oil prices go down - 62.91 from 63.31 on BAP data, 10 Nov 2026",
     "https://bworldonline.com/banking-finance/2026/11/10/792833/peso-jumps-to-p62-level-as-oil-prices-go-down/"),
    ("Headtopics", "Peso claws back P62-to-$1 level on lower oil prices - 62.91, 10 Nov 2026 (a second report's copy)",
     "https://ph.headtopics.com/news/peso-claws-back-p62-to-1-level-on-lower-oil-prices-89715180"),
    ("FXStreet", "Swiss franc holds ground as the dollar consolidates ahead of CPI - FedWatch's December hike at 84%, up from 76% a day prior",
     "https://www.fxstreet.com/news/swiss-franc-holds-ground-as-us-dollar-consolidates-ahead-of-cpi-inflation-data-202611100543"),
    ("Forexuro", "Fed rate hike odds for December 2026: what to watch - FedWatch at 84.2% on Monday 9 Nov",
     "https://forexuro.com/articles/fed-rate-hike-odds-december-2026"),
    ("TechFlow", "CME FedWatch: December Fed rate hike probability rises to 84.4%, 10 Nov 2026 (fed_hike_odds_dec_disputed_10nov)",
     "https://www.techflowpost.com/en-US/newsletter/143857"),
    ("Cointelegraph", "Bitcoin price targets $74,000 after Fed's Waller supports December rate hike - FedWatch to 96.3% from 76.3%, 10 Nov 2026 (fed_hike_odds_dec_disputed_10nov)",
     "https://cointelegraph.com/markets/bitcoin-price-eyes-74k-fed-rate-hike-expected-after-waller-speech"),
    ("investingLive", "Fed's Waller says a half-point rate hike in December may be needed if core CPI comes in hot, 10 Nov 2026 (fed_hike_odds_dec_disputed_10nov)",
     "https://investinglive.com/central-banks/fed-s-waller-says-a-half-point-rate-hike-in-december-may-be-needed-if-core-cpi-comes-in-hot/"),
    ("CNBC", "Fed Governor Waller sees December hike likely, opens door to possible half-point increase, 10 Nov 2026",
     "https://www.cnbc.com/2026/11/10/fed-governor-waller-sees-december-hike-likely.html"),
    ("FXStreet", "Fed's Waller: further policy tightening will be needed, 10 Nov 2026",
     "https://www.fxstreet.com/news/feds-waller-further-policy-tightening-will-be-needed-202611100908"),
    ("MEED", "Saudi Arabia's East-West pipeline targeted in latest attack - a limited fire in the Madinah region, operations unaffected, 9 Nov 2026",
     "https://www.meed.com/saudi-arabias-east-west-pipeline-targeted-in-latest-attack"),
    ("The Maritime Executive", "Saudi Arabia confirms strike on East-West pipeline, 9 Nov 2026",
     "https://maritime-executive.com/article/saudi-arabia-confirms-strike-on-east-west-pipeline"),
    ("Rigzone", "Aramco Tower targeted - debris from a Houthi attack on Riyadh, 8 Nov 2026",
     "https://www.rigzone.com/news/aramco_tower_targeted-09-nov-2026-185044-article"),
    ("Al Jazeera", "Saudi Arabia downs missiles fired at Riyadh after Houthi attack on pipeline, 10 Nov 2026",
     "https://www.aljazeera.com/news/2026/11/10/saudi-arabia-downs-missiles-fired-at-riyadh-after-houthi-attack-on-pipeline"),
    ("CNBC", "CPI inflation report, October 2026 - headline +0.4% against 0.3% expected, core +0.3% against 0.2%, 10 Nov 2026",
     "https://www.cnbc.com/2026/11/10/cpi-inflation-report-october-2026.html"),
    ("Kiplinger", "October CPI report clears the way for a December rate hike - September's headline +0.6%, 10 Nov 2026",
     "https://www.kiplinger.com/investing/economy/october-2026-cpi-report-what-to-expect"),
    ("CappNotes", "Closing Look, Tuesday 10 November 2026 - S&P -29.01 (-0.38%) to 7,520.93, Dow -157.86 to 52,231.89, Nasdaq -0.74% to 25,065.88; the VIX 19.46; the 2-year 4.73%",
     "https://cappnotes.substack.com/p/closing-look-tuesday-november-10"),
    ("AP via KRMG", "How major US stock indexes fared Tuesday 11/10/2026 - the Nasdaq -187.26 to 25,065.87 (nasdaq_disputed_10nov)",
     "https://krmg.com/2026/11/10/how-major-us-stock-indexes-fared-tuesday-11-10-2026/"),
    ("Kiplinger", "Stocks drop as rate-hike worries rise - Dow 52,231, S&P 7,520, Nasdaq 25,065, 10 Nov 2026",
     "https://www.kiplinger.com/investing/stocks/stocks-drop-as-rate-hike-worries-rise-stock-market-today"),
    ("StockTitan", "The stock market today, 10 Nov 2026, closed lower on the day BLS data show core prices rising again",
     "https://www.stocktitan.net/articles/stock-market-today-live-november-10-2026"),
    ("CNBC", "Brent crude briefly dips below $90 for the first time since August on Iran hopes - Brent settled -1.17% at $91.49, WTI -0.93% at $86.04, 10 Nov 2026",
     "https://www.cnbc.com/2026/11/10/oil-prices-trump-iran.html"),
    ("BigGo Finance", "Brent crude sinks below $90 intraday as Trump signals the Iran war is nearing an end - settles $91.49 and $86.04, 10 Nov 2026",
     "https://finance.biggo.com/news/568111ca-a740-4c08-9e8f-d295490f156a"),
    ("CNBC", "10-year Treasury yield races back to 5% as inflation data and Waller's comments drive rate-hike expectations - 2-year 4.736%, 10-year 4.992%, 30-year 5.352%, 10 Nov 2026",
     "https://www.cnbc.com/2026/11/10/us-bonds-treasurys-yields.html"),
    ("CNN", "Markets data page, 10 Nov 2026, 5:46 pm ET - the VIX 19.46, the 2-year 4.739%, the 10-year 4.986%",
     "https://www.cnn.com/markets"),
    ("AD HOC News", "VIX ends at 20.17 as inflation concerns return, 10 Nov 2026 (vix_10nov_reports)",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-ends-at-20-17-as-inflation-concerns-return/70488707"),
    ("Reuters via Rallies", "US yields climb, stocks fall as inflation data boosts chances for a larger Fed rate hike - FedWatch fully prices a quarter-point, from 84% on Monday, 10 Nov 2026",
     "https://rallies.ai/news/us-yields-climb-stocks-fall-as-inflation-data-boosts-chances-for-larger-fed-rate-hike-8f1429f5f934f7c5"),
    ("Bloomingbit", "Odds of a 50-basis-point December Fed hike jump to 11% from 1.1% before the CPI, 10 Nov 2026 (fed_50bp_odds_dec_10nov)",
     "https://en.bloomingbit.io/feed/news/124114"),
    ("Axios", "Get ready for rate hike(s) - a half-point at 14% on FedWatch, 10 Nov 2026 (fed_50bp_odds_dec_10nov)",
     "https://www.axios.com/2026/11/10/federal-reserve-rate-hikes"),
    ("Reuters via Investing.com", "Iran's top security official says no talks under way with the US, 10 Nov 2026",
     "https://www.investing.com/news/commodities-news/irans-top-security-official-says-no-talks-underway-with-us-5016341"),
    # v100 (12 Nov, cut-off 07:15 UTC)
    ("CappNotes", "Closing Look, Wednesday 11 November 2026 - S&P 7,619.38, Nasdaq 25,466.19, Dow 52,486.49, the VIX 17.49",
     "https://cappnotes.substack.com/p/closing-look-wednesday-november-11"),
    ("Yahoo Finance", "Stock market today, Wednesday 11 November 2026 - Nasdaq leads as AI shares rebound; the bond market shut for Veterans Day",
     "https://finance.yahoo.com/markets/live/stock-market-today-wednesday-november-11-dow-sp-500-nasdaq-nvidia-treasurys-veterans-day-140638547.html"),
    ("AP via KRMG", "How major US stock indexes fared, 11 Nov 2026 - the Nasdaq at 25,375.96 (nasdaq_disputed_11nov)",
     "https://krmg.com/2026/11/11/how-major-us-stock-indexes-fared-wednesday-11-11-2026/"),
    ("Cboe Insights", "CoreWeave earnings alleviate some AI-spending fears, 11 Nov 2026",
     "https://www.cboe.com/insights/posts/core-weave-earnings-alleviate-some-ai-spending-fears"),
    ("Forbes", "Nvidia shares plunge as board reportedly prepares to oust CEO Jensen Huang, 12 Nov 2026 (after New York's 11 Nov close)",
     "https://www.forbes.com/sites/siladityaray/2026/11/12/nvidia-shares-plunge-as-board-reportedly-prepares-to-oust-ceo-jensen-huang/"),
    ("Axios", "Nvidia shares fall after hours on reports about Jensen Huang's future, 11 Nov 2026",
     "https://www.axios.com/2026/11/11/nvidia-jensen-huang-affair-shares"),
    ("Cboe Insights", "Hot CPI report puts fire under interest-rate hike possibilities - the VIX down 2.3% to below 20, 10 Nov 2026",
     "https://www.cboe.com/insights/posts/hot-cpi-report-puts-fire-under-interest-rate-hike-possibilities"),
    ("AD HOC News", "VIX closes at 17.49, down 10.12 percent after volatile session, 11 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-at-17-49-down-10-12-percent-after-volatile-session/70494361"),
    ("The Weekend Spread", "The Close, Wednesday 11 November 2026 - the VIX at 17.82 (vix_disputed_11nov)",
     "https://theweekendspread.substack.com/p/the-close-wednesday-november-11-2026"),
    ("Saxo", "Bonds take the hit, equity volatility eases - options brief, 11 Nov 2026: the VIX closed at 19.46; November future 19.20, December 19.77, contango (one source; retired in v117)",
     "https://www.home.saxo/en-mena/content/articles/options/bonds-take-the-hit-equity-volatility-eases---options-brief---11-november-2026-11112026"),
    ("Cboe", "US futures daily settlement prices - the 19 Nov 2026 board carried (VX/Z6 24.5357, VX/F7 23.989; v117); VX/X6 at 19.9067 on 10 Nov and 20.0091 on 9 Nov (read through search)",
     "https://www.cboe.com/us/futures/market_statistics/settlement/"),
    ("Reuters via The Star", "Oil rises 1% as Iran vows to retain enriched uranium - Brent settles $92.76 (+1.27), WTI $86.53 (+0.49), 11 Nov 2026",
     "https://www.thestar.com.my/business/2026/11/12/oil-rises-1-as-iran-vows-to-retain-enriched-uranium"),
    ("MLQ", "Brent rises as Iran denies talks, and the EIA sees oil near $100 through year-end - Brent $92.76, WTI $86.53, 11 Nov 2026 (a rewrite of the wire; not counted as a second source from v102)",
     "https://mlq.ai/news/brent-rises-as-iran-denies-talks-and-the-eia-sees-oil-near-100-through-year-end/"),
    ("JournalArta", "Oil rises on Iran nuclear-material standoff - Brent at $92.81, 11 Nov 2026 (brent_disputed_11nov)",
     "https://journalarta.com/en/2026/11/11/oil-rises-iran-nuclear-material-standoff/"),
    ("Investing.com", "Fed rate hike odds in December at 88% after hot CPI - no longer pricing a hold; a half-point at 11.2%, 10 Nov 2026",
     "https://www.investing.com/news/economy-news/fed-rate-hike-odds-in-december-at-88-after-hot-cpi-cme-fedwatch-5017585"),
    ("The Manila Times", "Peso, PSEi weaken - the peso at P63.25, 34 centavos weaker; a \"112-percent chance\" of a December quarter-point, 11 Nov 2026",
     "https://www.manilatimes.net/2026/11/12/business/top-business/peso-psei-weaken/2467921"),
    ("Daily Tribune", "PSEi slips, peso weakens as FDI falls, inflation rises - the PSEi at 5,693.20, 11 Nov 2026",
     "https://tribune.net.ph/2026/11/11/psei-slips-peso-weakens-as-fdi-falls-inflation-rises"),
    ("The Chronicle", "PSEi slips, peso depreciates on lower FDIs - the PSEi down 0.40% to 5,693.20, 11 Nov 2026",
     "https://thechronicle.com.ph/psei-slips-peso-depreciates-on-lower-fdis/"),
    ("AD HOC News", "Nikkei 225 closes 1.31 percent higher at 61,248.59, 11 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-closes-1-31-percent-higher-at-61-248-59/70491764"),
    ("BBN Times", "Nikkei 225 rises to 61,248.59 for a third straight gain as chip stocks rally, 11 Nov 2026",
     "https://www.bbntimes.com/financial/nikkei-225-rises-to-61-248-59-for-a-third-straight-gain-as-chip-stocks-rally"),
    ("Investing.com", "Japan stocks lower at close of trade; Nikkei 225 down 0.71% - 60,816.00, 12 Nov 2026 (nikkei_disputed_12nov)",
     "https://www.investing.com/news/stock-market-news/japan-stocks-lower-at-close-of-trade-nikkei-225-down-071-5020465"),
    ("Business Upturn", "Nikkei 225 falls on Thursday as Tokyo shares retreat from session highs - 60,758.34, 12 Nov 2026 (nikkei_disputed_12nov)",
     "https://businessupturn.com/asia/east-asia/japan/nikkei-225-falls-on-thursday-as-tokyo-shares-retreat-from-session-highs/"),
    ("AD HOC News", "KOSPI closes 2.60 percent higher at 5,375.36 on tech rally, 11 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/kospi-closes-2-60-prozent-higher-at-5-375-36-on-tech-rally/70493902"),
    ("Seoul Economic Daily", "KOSPI falls 0.61% to close at 5,342.73, 12 Nov 2026",
     "https://en.sedaily.com/market/2026/11/12/kospi-falls-061-percent-to-close-at-534273"),
    ("K-VIBE", "KOSPI closes at 5,342.73, 12 Nov 2026 (Yonhap)",
     "https://korean-vibe.com/article/179564242320883"),
    ("The Korea Times", "Korea adds 139,000 jobs in October, above 100,000 for the fourth month, 11 Nov 2026",
     "https://www.koreatimes.co.kr/southkorea/20261111/korea-adds-139000-jobs-in-october-above-100000-for-4th-month"),
    ("Seoul Economic Daily", "Korea adds 139,000 jobs in October, but youth employment hits a six-year low, 11 Nov 2026",
     "https://en.sedaily.com/economy/2026/11/11/korea-adds-139000-jobs-in-october-but-youth-employment-hits"),
    ("Mehr News Agency", "Rezaei rejects Washington's claim of talks with Iran as lies, Nov 2026",
     "https://en.mehrnews.com/news/249312/Rezaei-rejects-Washington-s-claim-of-talks-with-Iran-as-lies"),
    ("Press TV", "Iran's security chief: US claims of Qatar talks a 'pure lie', meant to lower oil prices, 10 Nov 2026",
     "https://www.presstv.co.uk/Detail/2026/11/10/780426/us-claims-of-qatar-talks-are-a-pure-lie-meant-to-drop-oil-prices-iran-snsc-chief"),
    ("RFE/RL", "Iranian security chief insists enriched uranium won't leave country, Nov 2026",
     "https://www.rferl.org/a/iran-enriched-uranium-transfer-russia-us-war/33895253.html"),
    ("bne IntelliNews", "Iran's IRGC says two more tankers hit mines in Strait of Hormuz, 11 Nov 2026 (unconfirmed by any maritime authority)",
     "https://intellinews.com/iran-s-irgc-says-two-more-tankers-hit-mines-in-strait-of-hormuz-483977"),
    ("Straits", "Strait of Hormuz news, 12 Nov 2026 - IMF PortWatch 3 transits on 8 Nov against an 85 baseline",
     "https://straits.live/briefs/2026-11-12"),
    ("hormuz.now", "Strait of Hormuz FAQ - PortWatch's latest day, 8 Nov 2026: 3 transits, 3.9 a day over the week",
     "https://hormuz.now/faq"),
    ("Federal Reserve", "Monetary policy - upcoming dates: FOMC minutes of the 27-28 Oct meeting on 18 Nov 2026",
     "https://www.federalreserve.gov/monetarypolicy.htm"),
    ("fedratecalc", "FOMC minutes release schedule - the October meeting's minutes on 18 Nov 2026 at 2 pm ET",
     "https://fedratecalc.com/fomc-minutes-release-schedule/"),
    ("MarketBeat", "Nvidia (NVDA) earnings date - 17 Nov 2026, after the close",
     "https://www.marketbeat.com/stocks/NASDAQ/NVDA/earnings/"),
    # v102 (12 Nov, cut-off 15:45 UTC)
    ("Vantage Markets", "Brent crude oil falls 21%, outpacing WTI - the 11 Nov 2026 futures settlements, Brent $92.76 and WTI $86.53",
     "https://www.vantagemarkets.com/market-analysis/brent-crude-oil-price-wti-peace-hopes-ukousd-usousd-november-12-2026/"),
    ("Philippine Daily Inquirer", "PSEi retreats as investors fret over growth - 5,660.55, down 32.65, 12 Nov 2026",
     "https://business.inquirer.net/620568/psei-retreats-as-investors-fret-over-growth"),
    ("Daily Tribune", "Nvidia turmoil weighs on PSEi; peso weakens - the peso at P63.70, 12 Nov 2026",
     "https://tribune.net.ph/2026/11/12/nvidia-turmoil-weighs-on-psei-peso-weakens"),
    ("News On Japan", "Nikkei falls 429 points as Nvidia turmoil rattles Tokyo stocks, 12 Nov 2026 (nikkei_disputed_12nov)",
     "https://newsonjapan.com/article/151344.php"),
    ("NVIDIA", "NVIDIA announces CEO transition - Jensen Huang resigns; Colette Kress interim CEO, 12 Nov 2026",
     "https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition"),
    ("SEC EDGAR", "NVIDIA Corp Form 8-K - CEO transition, 12 Nov 2026",
     "https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm"),
    ("Axios", "Jensen Huang, an architect of the AI boom, resigns as Nvidia CEO, 12 Nov 2026",
     "https://www.axios.com/2026/11/12/nvidia-jensen-huang-out"),
    ("Reuters via Investing.com", "US weekly jobless claims increase, but labor market firming - 200,000, week to 7 Nov 2026",
     "https://www.investing.com/news/economic-indicators/us-weekly-jobless-claims-increase-but-labor-market-firming-5021926"),
    ("FXStreet", "US initial jobless claims rose to 200K last week, 12 Nov 2026",
     "https://www.fxstreet.com/news/us-initial-jobless-claims-rose-to-200k-last-week-202611121337"),
    ("Bank of Japan", "Corporate Goods Price Index, October 2026 (preliminary): up 7.1% on the year and 0.7% on the month",
     "https://www.boj.or.jp/en/statistics/pi/cgpi_release/cgpi2610.pdf"),
    ("Reuters via Yahoo Finance", "Japan wholesale inflation accelerates, keeps alive rate hike view, 12 Nov 2026",
     "https://finance.yahoo.com/economy/policy/articles/japan-wholesale-inflation-accelerates-keeps-005627937.html"),
    ("investingLive", "Japan wholesale inflation speeds up to 7.1%, beating forecasts, 12 Nov 2026",
     "https://investinglive.com/central-banks/japan-wholesale-inflation-speeds-up-to-7-1-beating-forecasts-and-firming-boj-hike-bets/"),
    ("The Media Line", "G7 demands end to Iranian shipping attacks, 11 Nov 2026",
     "https://themedialine.org/mideast-daily-news/g7-demands-end-to-iranian-shipping-attacks-calls-for-hezbollah-disarmament/"),
    ("Iran International", "G7 warns Iran of continued pressure if diplomacy fails, 11 Nov 2026",
     "https://www.iranintl.com/en/202611111088"),
    # v103: the year-1 evidence behind the budget gauge's 1-year view
    ("RateProbability", "Fed funds futures meeting table - about 4.73% priced for September 2027",
     "https://rateprobability.com/fed"),
    ("UCL Financial Journalism", "Is the market pricing one Fed hike? - the December 2027 SOFR future implies about 4.78%",
     "https://uclfinancialjournalism.substack.com/p/is-the-market-pricing-one-fed-hike"),
    ("Federal Reserve", "FOMC summary of economic projections, 17 Jun 2026 - PCE inflation 2.3% in 2027",
     "https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20260617.htm"),
    ("Federal Reserve Bank of Philadelphia", "Third Quarter 2026 Survey of Professional Forecasters - PCE 2.3%, core 2.4% in 2027",
     "https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/spf-q3-2026"),
    ("US Energy Information Administration", "Short-Term Energy Outlook, November 2026 - global oil markets",
     "https://www.eia.gov/outlooks/steo/report/global_oil.php"),
    ("Rigzone", "EIA raises 2026, 2027 oil price forecasts yet again - Brent $85.78 in 2027, from $83.74, 12 Nov 2026",
     "https://www.rigzone.com/news/eia_raises_2026_2027_oil_price_forecasts_yet_again-12-nov-2026-185067-article/"),
    ("Anadolu Agency", "EIA raises oil price forecast for 4th straight month amid Mideast disruptions, Nov 2026",
     "https://www.aa.com.tr/en/energy/oil/eia-raises-oil-price-forecast-for-4th-straight-month-amid-mideast-disruptions/60877"),
    ("Oil & Gas Journal", "EIA sees Brent near $100/bbl through year-end 2026 - Hormuz disruption easing to 1.9 and 1.3 mb/d in 2027",
     "https://www.ogj.com/general-interest/economics-markets/news/55418180/eia-sees-brent-near-100-bbl-through-yearend-2026-as-middle-east-supply-constraints-persist"),
    ("FactSet", "Earnings Insight, 6 Nov 2026 - CY2027 S&P 500 earnings growth 16.1%",
     "https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_110626A.pdf"),
    ("24/7 Wall St. (Reuters, LSEG I/B/E/S)", "Wall Street expects S&P 500 profit growth to slow from 35% to 15% in 2027, 3 Oct 2026",
     "https://247wallst.com/investing/2026/10/03/wall-street-expects-sp-500-profit-growth-to-collapse-from-35-to-15-in-2027/"),
    # v104: the 12-13 Nov sessions, the October PPI, November Michigan, Japan GDP and the week's fund check
    ("CappNotes", "Closing Look - Thursday, 12 Nov 2026: VIX +6.92% to 18.70; 10-year 5.10%; Brent +3.30% to $95.82",
     "https://cappnotes.substack.com/p/closing-look-thursday-november-12"),
    ("CappNotes", "Closing Look - Friday, 13 Nov 2026: S&P 7,561.67, Nasdaq 25,136.27, Dow 52,347.55; VIX 19.30; 10-year 5.15%",
     "https://cappnotes.substack.com/p/closing-look-friday-november-13-2026"),
    ("AP, via WTOP", "How major US stock indexes fared, 13 Nov 2026",
     "https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-friday-11-13-2026/"),
    ("AP, via Yahoo Finance", "How major US stock indexes fared, 12 Nov 2026",
     "https://finance.yahoo.com/markets/world-indices/articles/major-us-stock-indexes-fared-211731317.html"),
    ("TheStreet", "Stock market today, 13 Nov 2026: Nasdaq and S&P 500 end lower as the Nvidia drama roils tech",
     "https://www.thestreet.com/stock-market-today/stock-market-today-dow-jones-sp-500-nasdaq-updates-nov-13-2026"),
    ("StockTitan", "Stocks close slightly lower, 12 Nov 2026, as Nvidia says Jensen Huang resigned",
     "https://www.stocktitan.net/articles/stock-market-today-live-november-12-2026"),
    ("CNBC", "10-year Treasury yield moves as traders weigh the producer price report, 13 Nov 2026",
     "https://www.cnbc.com/2026/11/13/treasury-yields-fed-rates.html"),
    ("Hollowpoint Trading", "Point Blank: VIX adds 0.60 point while the equity board remains split, 13 Nov 2026",
     "https://hollowpointtrading.substack.com/p/point-blank-vix-adds-060-point-while"),
    ("FRED (St. Louis Fed)", "VIXCLS - Cboe Volatility Index daily close: 18.70 on 12 Nov 2026",
     "https://fred.stlouisfed.org/series/VIXCLS"),
    ("Reuters, via Investing.com", "Oil settles $3 higher on attacks on Saudi energy sites, Strait of Hormuz disruptions, 12 Nov 2026",
     "https://www.investing.com/news/commodities-news/oil-prices-drop-more-than-1-as-hopes-for-iran-ukraine-peace-talks-pressure-markets-5020171"),
    ("Investrade", "Market review, 12 Nov 2026 - Brent $95.82; 10-year 5.11%",
     "https://investrade.com/market-review-november-12-2026/"),
    ("EnergyNow", "Oil prices fall for a second week as a supply surplus emerges - WTI closes at $88.56, Brent at $95.84, 13 Nov 2026",
     "https://energynow.com/2026/11/oil-prices-fall-for-second-straight-week-as-global-supply-surplus-emerges-wti-closes-at-88-56-brent-at-95-84/"),
    ("FinanceFeeds", "Brent crude $95.84: week ahead after a second weekly loss - settled up 2 cents, 13 Nov 2026",
     "https://financefeeds.com/brent-crude-oil-price-95-84-saturday-week-ahead-second-weekly-loss-bull-98-bear-91"),
    ("Rigzone / Bloomberg", "Crude fluctuates as Iran tensions persist; the IEA sees a surplus this quarter, 13 Nov 2026",
     "https://www.rigzone.com/news/crude_fluctuates_as_iran_tensions_persist-13-nov-2026-185085-article"),
    ("OilPriceAPI", "Oil prices today - WTI closed at $88.56 on 13 Nov 2026",
     "https://www.oilpriceapi.com/oil-prices-today"),
    ("US Department of the Treasury", "Daily Treasury par yield curve rates, 2026 - 13 Nov: 2-year 4.88%, 10-year 5.15%, 30-year 5.47%",
     "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026"),
    ("Stockinsky", "10-year Treasury yield today - 5.15% on 13 Nov 2026; 2-year 4.88%",
     "https://stockinsky.com/rates/us"),
    ("Stocktwits / Benzinga", "Markets brace for another Fed hike in December - 88.5% a quarter-point, 11.5% a half (FedWatch, after 13 Nov)",
     "https://stocktwits.com/news-articles/markets/equity/markets-are-bracing-for-another-fed-rate-hike-in-december-but-could-it-be-twice-as-big-as-expected/cNGDebvR9JS"),
    ("KuCoin News", "CME FedWatch shows a 100% probability of a December Fed hike, 12 Nov 2026",
     "https://www.kucoin.com/news/flash/cme-fedwatch-shows-100-probability-of-fed-hike-in-december-bitcoin-faces-pressure"),
    ("US Bureau of Labor Statistics", "Producer Price Index news release summary, October 2026 - final demand +0.3%, 13 Nov 2026",
     "https://www.bls.gov/news.release/ppi.nr0.htm"),
    ("Babypips", "US producer prices cool monthly, hit a 4-year annual high - October 2026 PPI 6.5% y/y",
     "https://www.babypips.com/news/headline-us-ppi-october-2026-producer-prices-annual-inflation-fed"),
    ("Moody's Economy.com", 'United States producer price index - October 2026, 6.5% on the year',
     "https://www.economy.com/united-states/producer-price-index-ppi"),
    ("investingLive", "November US UMich preliminary consumer sentiment 51.0 vs 48.0 expected, 6 Nov 2026",
     "https://investinglive.com/news/november-us-umich-prelim-consumer-sentiment-vs-48-0-expected/"),
    ("ABA Banking Journal", "Preliminary consumer sentiment rises in November, 6 Nov 2026",
     "https://bankingjournal.aba.com/2026/11/preliminary-consumer-sentiment-rises-in-november/"),
    ("Advisor Perspectives", "Consumer sentiment recovers significantly - November preliminary, 6 Nov 2026",
     "https://www.advisorperspectives.com/dshort/updates/2026/11/06/consumer-sentiment-recovers-significantly"),
    ('Xinhua', "Japan's economy shrinks 0.1 pct in Q3, 16 Nov 2026",
     "https://english.news.cn/20261116/3fd985793e7941dda99b129e265dd98c/c.html"),
    ('AP, via MLQ', "Japan's economy shrinks at a 0.1% annualized pace in the third quarter as imports jump and consumers cut back, 16 Nov 2026",
     "https://mlq.ai/news/japans-economy-shrinks-at-a-01-annualized-pace-in-the-third-quarter-as-imports-jump-and-consumers-cut-back/"),
    ("FactSet", "Lowest forward 12-month P/E ratio for the S&P 500 in more than 3 years - 17.7 on 5 Nov 2026",
     "https://insight.factset.com/lowest-forward-12-month-p/e-ratio-for-the-sp-500-in-more-than-3-years"),
    ("FX News Group", "S&P 500 forward P/E falls to a three-year low, Nov 2026",
     "https://fxnewsgroup.com/forex-news/institutional/sp-500-forward-p-e-falls-to-three-year-low-is-the-valuation-reset-creating-an-opportunity-or-signalling-more-risks/"),
    ("Seoul Economic Daily", "KOSPI surrenders the 5,300 line after early gains fade, 13 Nov 2026",
     "https://en.sedaily.com/market/2026/11/13/kospi-surrenders-5300-line-after-early-gains-fade"),
    ("Bloomingbit", "Kospi closes below 5,300 after the shock Nvidia exit, 13 Nov 2026",
     "https://en.bloomingbit.io/feed/news/124355"),
    ("Yahoo Finance", "Nikkei 225 historical data - 60,819.36 on 12 Nov 2026",
     "https://finance.yahoo.com/quote/%5EN225/history/"),
    ("BBN Times / News On Japan", "Nikkei 225 snaps a three-day winning streak, falls 0.7% to around 60,819 on Nvidia turmoil, 12 Nov 2026",
     "https://www.bbntimes.com/global-economy/nikkei-225-snaps-three-day-winning-streak-falls-0-7-to-around-60-819-on-nvidia-turmoil"),
    ("Vantage Markets", "Why the Nikkei 225 climbed back as AI chip stocks recovered, 13 Nov 2026",
     "https://www.vantagemarkets.com/en/market-analysis/why-nikkei-225-climbed-chip-stocks-recovered-jp225-november-13-2026/"),
    ("CNBC", "Stock market news for 13 Nov 2026 - the Nikkei ends at 61,142.35",
     "https://www.cnbc.com/2026/11/12/stock-market-today-live-updates.html"),
    ("Philippine Daily Inquirer", "PSEi drops to 2026 low as peso weakens, 13 Nov 2026",
     "https://business.inquirer.net/620796/psei-drops-to-2026-low-as-peso-weakens"),
    ('Daily Tribune', "PSEi closes at year's lowest as index drops 1.18%; peso at 63.72, 13 Nov 2026 (usdphp_disputed_13nov)",
     "https://tribune.net.ph/2026/11/13/psei-closes-at-years-lowest-as-index-drops-118"),
    ("The Manila Times", "Peso, PSEi post losses - the dollar at 63.68, 13 Nov 2026 (usdphp_disputed_13nov)",
     "https://www.manilatimes.net/2026/11/13/business/top-business/peso-psei-post-losses/2468843"),
    ('CBS News', "Live updates: Iran war - the talks stalled on the Strait of Hormuz and Iran's nuclear material, Nov 2026",
     "https://www.cbsnews.com/live-updates/iran-war-trump-us-strait-hormuz-persian-gulf/"),
    ("The New Arab", "Trump says he may hold off on Iran attacks barring new provocations, Nov 2026",
     "https://www.newarab.com/news/trump-says-may-hold-iran-attacks-barring-new-provocations"),
    ("Endowus (Fidelity International notice)", "Notice to shareholders from Fidelity Funds, 22 Oct 2026 - Articles 23, 24 and 27; reconvened meeting",
     "https://endowus.com/en-hk/fund-notices/notice-to-shareholders-from-fidelity-inv-intl-lu---22-10-2026"),
    ("NVIDIA", "NVIDIA sets conference call for third-quarter financial results - 17 Nov 2026",
     "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Sets-Conference-Call-for-Third-Quarter-Financial-Results/"),
    # v106: the valuation part - November CAPE readings and ten-year return forecasts
    ("HistoryOfMarket", "Shiller PE ratio today - 38.9 on 6 Nov 2026 (cape_disputed_nov)",
     "https://historyofmarket.com/sp500/pe/"),
    ("Buffett Indicator", "S&P 500 P/E ratio - live Shiller PE 38.9, trailing P/E 25.1, Nov 2026",
     "https://buffettindicator.org/pe-ratio"),
    ("Chartrow", "Shiller PE ratio today - 38.8 on 12 Nov 2026 (cape_disputed_nov)",
     "https://chartrow.com/sp500/shiller-pe"),
    ("GuruFocus", "S&P 500 Shiller CAPE ratio - 39.86, 1 Nov 2026 (cape_disputed_nov)",
     "https://www.gurufocus.com/economic_indicators/56/sp-500-shiller-cape-ratio"),
    ("MacroMicro", "US S&P 500 cyclically adjusted price-earnings ratio - 38.43 for Nov 2026 (cape_disputed_nov)",
     "https://en.macromicro.me/series/1632/us-shiller-cape"),
    ("Morningstar", "Are investors expecting too much from the stock market? - Vanguard's 4.8-6.8% ten-year US equity range",
     "https://www.morningstar.com/markets/are-investors-expecting-too-much-stock-market"),
    ("Beinsure", "Stock market return forecast: Fidelity and Vanguard predict slower growth - Vanguard 4.8-6.8% a year",
     "https://beinsure.com/stock-market-return-forecast-fidelity-vanguard-prediction/"),
    # v110: the 16 Nov sessions
    ("CappNotes", "Closing Look - Monday, 16 Nov 2026: S&P -1.92%, Nasdaq -626.51 to 24,509.76, Dow -739.38 to 51,608.17; VIX 22.91 (+18.70%)",
     "https://cappnotes.substack.com/p/closing-look-monday-november-16-2026"),
    ("Reuters, via MarketScreener", "Wall Street ends sharply lower on AI jitters ahead of Nvidia results, Anthropic IPO - S&P 7,416.59, 16 Nov 2026",
     "https://www.marketscreener.com/news/wall-street-slumps-on-ai-jitters-ahead-of-nvidia-results-anthropic-ipo-ce785edfdd8ef425"),
    ("AP, via BNN Bloomberg", "Stocks tumble on Wall Street as Nvidia leads another sell-off in technology companies, 16 Nov 2026",
     "https://www.bnnbloomberg.ca/markets/nasdaq/2026/11/16/stocks-decline-on-tech-sell-off-as-concerns-over-the-nvidia-fallout-persist/"),
    ("CNN", "Stocks slide to kick off major week for Wall Street - the VIX surged 19%, 16 Nov 2026",
     "https://www.cnn.com/2026/11/16/business/stocks-nvidia-ai-anthropic"),
    ("The Weekend Spread", "The Close: Monday, 16 Nov 2026 - VIX 23.72 (vix_disputed_16nov); 10-year 5.115% on market quotes",
     "https://theweekendspread.substack.com/p/the-close-monday-november-16-2026"),
    ("Reuters, via Rallies", "Oil settles lower as recovering Middle East exports bolster surplus outlook - Brent $92.44 (-$3.40), WTI $85.72 (-$2.84), 16 Nov 2026",
     "https://rallies.ai/news/oil-settles-lower-as-recovering-middle-east-exports-bolster-surplus-outlook-ae7928db1c064e7a"),
    ("Newsquawk", "US market wrap, 16 Nov 2026 - WTI December settled $85.72 (-2.84), Brent January $92.44 (-3.40)",
     "https://www.newsquawk.com/headlines/us-market-wrap---16th-november-2026-risk-off-trade-as-tech-rout-resumes-supporting-havens-"),
    ("CNBC", "US crude oil declines on recovering Middle East exports - Brent $92.44, WTI $85.39 (wti_disputed_16nov), 16 Nov 2026",
     "https://cnbc.com/amp/2026/11/16/us-crude-oil-declines-to-87-a-barrel-on-recovering-middle-east-exports.html"),
    ("NoCutNews", "Foreign selling sends KOSPI down 3.6% to barely hold 5,100; KOSDAQ down 4.9%, 16 Nov 2026",
     "https://en.nocutnews.co.kr/news/6607581"),
    ("Korea JoongAng Daily", "Kospi tanks over 3% with tech share sell-off as Nvidia turmoil stokes AI bubble concerns - 5,100.50, 16 Nov 2026",
     "https://www.koreajoongangdaily.com/business/kospi-tanks-over-3-with-tech-share-selloff-as-nvidia-turmoil-stokes-ai-bubble-concerns/12975391"),
    ("Xinhua", "Tokyo stocks end lower, Nikkei falls below 60,000 - 59,662.02, -1,480.33 (-2.42%), 16 Nov 2026",
     "https://english.news.cn/20261116/103f5b70c83e4eebbf5826438d5a283d/c.html"),
    ("Jiji, via AD HOC News", "Nikkei 225 falls 2.42% as chip sell-off pushes index below 60,000, 16 Nov 2026",
     "https://www.ad-hoc-news.de/boerse/news/marktberichte/nikkei-225-falls-2-42-prozent-as-chip-sell-off-pushes-index-below-60-000/70522199"),
    ("BusinessWorld", "Economic worries drag PSEi to over six-year low - 5,481.88, -111.61 (-2%), 16 Nov 2026",
     "https://bworldonline.com/stock-market/2026/11/16/794329/economic-worries-drag-psei-to-over-six-year-low/"),
    ("The Manila Times", "PSEi plunges to 6-year low; peso nears P64:$1, 16 Nov 2026",
     "https://www.manilatimes.net/2026/11/17/business/top-business/psei-plunges-to-6-year-low-peso-nears-p641/2471452"),
    ("Daily Tribune", "Market rout sends PSEi back to pandemic-era depths, 16 Nov 2026",
     "https://tribune.net.ph/2026/11/16/market-rout-sends-psei-back-to-pandemic-era-depths"),
    ("BusinessWorld", "Peso slides as strong dollar weighs - P63.94 from P63.72, 16 Nov 2026 (settles usdphp_disputed_13nov)",
     "https://bworldonline.com/banking-finance/2026/11/16/794279/peso-slides-as-strong-dollar-weighs/"),
    ("BusinessWorld", "BTr partially awards T-bills as yields rise further - 6.567% / 6.748% / 6.932%, 16 Nov 2026",
     "https://bworldonline.com/banking-finance/2026/11/16/794280/btr-partially-awards-t-bills-as-yields-rise-further/"),
    ("BusinessMirror", "T-bills yields swing high to levels not seen in years, 16 Nov 2026",
     "https://businessmirror.com.ph/2026/11/16/t-bills-yields-swing-high-to-levels-not-seen-in-years/"),
    ("Context.ph", "T-bill yields climb as rate hike prospects persist, 16 Nov 2026",
     "https://context.ph/2026/11/16/t-bill-yields-climb-as-rate-hike-prospects-persist/"),
    ("CNBC", "China's slowdown deepens in October as industrial output, retail sales, investment miss estimates, 16 Nov 2026",
     "https://www.cnbc.com/2026/11/16/china-retail-sales-october-industrial-output-investment.html"),
    ("Investing.com", "China factory output, retail sales miss forecasts in October, 16 Nov 2026",
     "https://uk.investing.com/news/economic-indicators/china-factory-output-retail-sales-miss-forecasts-in-oct-4983530"),
    ("Quartz", "China's economy stumbles as retail sales, factory output and investment all miss, 16 Nov 2026",
     "https://qz.com/china-october-economic-data-retail-sales-investment-miss-111626"),
    ("gCaptain", "UKMTO reports two tanker attacks in Strait of Hormuz, 16 Nov 2026",
     "https://gcaptain.com/ukmto-reports-two-tanker-attacks-in-strait-of-hormuz/"),
    ("JNS", "Tanker struck by projectile in Strait of Hormuz, fire reported, 16 Nov 2026",
     "https://www.jns.org/news/world/tanker-struck-by-projectile-in-strait-of-hormuz-fire-reported"),
    ("The Jerusalem Post", "Fourth oil tanker struck in Strait of Hormuz, Iran says, Nov 2026",
     "https://www.jpost.com/middle-east/iran-news/article-915102"),
    ("EnergyNow (Reuters)", "Oil settles up more than 2% as Russian port suspends oil exports - Brent $64.39 (+$1.38), 14 Nov 2025, the year-ago base",
     "https://energynow.ca/2025/11/oil-settles-up-more-than-2-as-russian-port-suspends-oil-exports-after-ukrainian-attack/"),
    ("Al Attiyah Foundation", "Weekly energy market review, 15 Nov 2025 - Brent $64.39 on 14 Nov 2025",
     "https://marhaba.qa/al-attiyah-foundation-weekly-energy-market-review-15-november-2025/"),
    ("FactSet", "Earnings Insight, 13 Nov 2026 - forward 12-month P/E 18.3, Q3 blended growth 31.9% (one source; not carried)",
     "https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_111326.pdf"),
    # v117 (21 Nov): the week to 20 Nov.
    # v118 (21 Nov): the open items closed.
    ('Bernama (Xinhua)', 'Crude Futures Settle Higher - WTI December $83.98 (+$0.77), Brent January $92.57 (+$0.59), 20 Nov 2026',
     'https://www.bernama.com/en/world/news.php?id=2637384'),
    ('FinanceFeeds', 'Brent Crude Price $92.57: 8 Days to OPEC+ 2027 Quota Call (week ahead, 21 Nov 2026)',
     'https://financefeeds.com/brent-crude-oil-price-92-57-saturday-week-ahead-opec-plus-29-november-bull-96-bear-89/'),
    ('Kitco', 'Gold falls toward $3,500, silver slides as stock markets enter correction territory - PM report, 20 Nov 2026 (oil settles)',
     'https://kitco.com/news/article/2026-11-20/gold-falls-toward-3500-silver-slides-stock-markets-enter-correction'),
    ('US Treasury', 'Daily Treasury Par Yield Curve Rates, November 2026 - 20 Nov: 2-year 4.63, 10-year 4.92, 30-year 5.31 (read through search)',
     'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611'),
    ('CappNotes', 'Closing Look - Friday, November 20, 2026 (2-year -13bp to 4.63%, 30-year -9bp to 5.31%)',
     'https://cappnotes.substack.com/p/closing-look-friday-november-20-2026'),
    ('BEA', 'Release Schedule - GDP (second estimate), 3rd quarter 2026, and Personal Income and Outlays, October 2026: 25 Nov 2026, 8:30 am',
     'https://www.bea.gov/index.php/news/schedule/full'),
    ('RFE/RL', '4-Point Declaration Issued After Trump, Xi, And Putin Hold First-Ever Trilateral Meeting (APEC, Shenzhen)',
     'https://www.rferl.org/a/trump-and-putin-hold-brief-apec-meeting/33901539.html'),
    ('Fox News', 'Trump, Putin, Xi issue joint peace declaration at APEC summit in China',
     'https://www.foxnews.com/world/trump-putin-xi-issue-4-point-declaration-historic-summit'),
    ('China Briefing', 'Shenzhen APEC 2026: Trump-Xi Talks, Takeaways for Businesses',
     'https://www.china-briefing.com/news/apec-2026-in-shenzhen-what-the-leaders-meeting-and-trump-xi-talks-mean-for-business/'),
    ('SCMP', "Apec summit: Xi says meeting with Trump, Putin was 'fruitful'",
     'https://www.scmp.com/news/china/diplomacy/article/3374977/world-leaders-gather-talk-trade-and-investment-apec-chinas-tech-hub-shenzhen'),
    ('AP, via WTOP', 'How major US stock indexes fared Tuesday 11/17/2026 - S&P 7,340.53 (-76.06), Nasdaq 24,328.38, Dow 50,759.42',
     'https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-tuesday-11-17-2026'),
    ('CNBC', 'Dow closes below 50,000; Nasdaq falls 2% as Anthropic IPO fails to resuscitate AI trade - 18-19 Nov 2026',
     'https://www.cnbc.com/2026/11/18/stock-market-today-live-updates.html'),
    ('AP, via ABC News', 'How major US stock indexes fared Thursday 11/19/2026 - S&P 7,175.83, Dow 49,097.06, Nasdaq 23,879.20',
     'https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-thursday-11192026-138303454'),
    ('AP, via the Yakima Herald', 'How major US stock indexes fared Friday 11/20/2026 - S&P 6,910.39 (-265.44), Dow 48,147.33, Nasdaq 22,617.73; the week',
     'https://www.yakimaherald.com/news/nation_and_world/business/how-major-us-stock-indexes-fared-friday-11-20-2026/article_963ce6d2-85a3-5fd6-981d-e60b72a58fbb.html'),
    ('CNBC', 'S&P 500 and Dow close in correction; Nasdaq erases 2026 gain as AI rout picks up steam - 20 Nov 2026',
     'https://www.cnbc.com/2026/11/19/stock-market-today-live-updates.html'),
    ('CappNotes', 'Closing Look - Wednesday, November 18, 2026',
     'https://cappnotes.substack.com/p/closing-look-wednesday-november-18'),
    ('Nvidia', 'NVIDIA Announces Financial Results for Third Quarter Fiscal 2027 - revenue $115.8bn, data centre $107.6bn, Q4 outlook $130.0bn +/- 3%',
     'https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027'),
    ('SEC EDGAR (Nvidia)', 'Nvidia Q3 FY2027 press release, exhibit to its 8-K',
     'https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm'),
    ('Panabee', 'Nvidia (NVDA) Q3 2027 Earnings: Revenue Grows 103% to $115.8 Billion',
     'https://www.panabee.com/news/nvidia-earnings-q3-2027'),
    ('CNBC', 'Fed minutes October 2026: Officials expect more rate hikes, worry about AI',
     'https://www.cnbc.com/2026/11/18/fed-minutes-october-2026.html'),
    ('FXStreet', 'Fed Minutes keep further rate hikes firmly on the table, 18 Nov 2026',
     'https://www.fxstreet.com/news/fed-minutes-set-to-provide-further-clues-on-the-central-banks-hiking-pace-202611181500'),
    ('Seoul Economic Daily', 'U.S. Dec. Rate Hike Odds at 95.7% as Fed Resists Bigger Move, 19 Nov 2026 (fed_50bp_odds_dec_19nov)',
     'https://en.sedaily.com/society/2026/11/19/us-dec-rate-hike-odds-at-957-percent-as-fed-resists-bigger'),
    ('Seoul Economic Daily', "Fed's Waller Signals Possible Half-Point Hike, Lifting December Odds to 10%, 20 Nov 2026",
     'https://en.sedaily.com/economy/2026/11/20/feds-waller-signals-possible-half-point-hike-lifting'),
    ('Trading and Investment News', 'Fed December Rate Hike Odds Near 95% as Officials Back More (90.7% / 9.3%)',
     'https://www.tradingandinvestmentnews.co.uk/fed-december-rate-hike-officials/'),
    ('BigGo Finance', "Fed Governor Waller Hints at 'Shock Therapy' - odds of a big December hike triple",
     'https://finance.biggo.com/news/2a53d043-5722-4c6b-9f18-9873a48e3841'),
    ('Bloomberg', 'University of Michigan Sentiment Index Rises to 51.5 in November, 20 Nov 2026',
     'https://www.bloomberg.com/news/articles/2026-11-20/us-consumer-sentiment-rises-on-improved-post-election-outlook'),
    ('University of Michigan', 'Surveys of Consumers - November 2026 final',
     'https://www.sca.isr.umich.edu/'),
    ('Breitbart (Reuters)', 'U.S. Jobless Claims Edge Higher, Still Near 57 Year Lows - 203,000, week to 14 Nov 2026',
     'https://www.breitbart.com/economy/2026/11/19/u-s-jobless-claims-edge-higher-still-near-57-year-lows/'),
    ('CTASC', 'Initial Jobless Claims Rose by 1,000 in Week Ending November 14',
     'https://ctasc.com/initial-jobless-claims-rose-by-1000-in-week-ending-november-14/'),
    ('TheStreet Pro', 'October Retail Sales Beat Across the Board Despite Falling Auto Sales',
     'https://pro.thestreet.com/market-commentary/october-retail-sales-beat-across-the-board-despite-falling-auto-sales'),
    ('BigGo Finance', 'US October Retail Sales Rise Just 0.2%; core spending still holds up',
     'https://finance.biggo.com/news/c63919ae-6d6c-4d14-bcc1-2810f0ef7e0b'),
    ('AD HOC News', 'VIX jumps 26.20% to 35.89 as tech selloff intensifies, 20 Nov 2026',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-jumps-26-20-prozent-to-35-89-as-tech-selloff-intensifies-bloomberg-reports-late-session-touch/70541190'),
    ('AD HOC News', 'VIX jumps 15.80% to 28.44 as tech selloff revives volatility, 19 Nov 2026',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-jumps-15-80-prozent-to-28-44-as-tech-selloff-revives-volatility/70538098'),
    ('AD HOC News', 'VIX Ends November 18 at 24.52, Down 3.69 Percent (vix_disputed_18nov)',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-ends-november-18-at-24-52-down-3-69-percent/70533036'),
    ('Yahoo Finance UK', 'CBOE Volatility Index (^VIX) historical data - 17 Nov 25.46, 18 Nov 24.56',
     'https://uk.finance.yahoo.com/quote/%5EVIX/history/'),
    ('PC Thematic', 'Daily Market Report: November 17, 2026 - VIX 25.46',
     'https://pcthematic.substack.com/p/daily-market-report-november-17-2026'),
    ('VIXChart', 'VIX Today - 19 Nov 2026 close 28.44 (+3.88), Cboe futures board: December 24.54, January 23.99',
     'https://vixchart.com/'),
    ('Saxo', 'Stocks fall together as near-term volatility jumps - Options Brief, 20 Nov 2026 (vix_futs_parity_20nov)',
     'https://www.home.saxo/content/articles/options/stocks-fall-together-as-near-term-volatility-jumps---options-brief---20-november-2026-20112026'),
    ('Cboe', 'VIX3M Index Dashboard - previous close 27.03 (19 Nov 2026)',
     'https://www.cboe.com/us/indices/dashboard/vix3m/'),
    ('Options Analysis Suite', 'VIX Term Structure: VIX9D, VIX, VIX3M, VIX6M - 19 Nov 2026',
     'https://www.optionsanalysissuite.com/market/vix-term-structure'),
    ('StockMarketWatch', '10-Year Treasury Yield Today - par-curve table, 16-20 Nov 2026',
     'https://stockmarketwatch.com/bonds/10-year-treasury-yield'),
    ('BondStats', 'US rates close with the 10-year at 5.04% - 19 Nov 2026: 2Y 4.76%, 10Y 5.04%, 30Y 5.40%',
     'https://www.bondstats.org/daily/2026-11-19/'),
    ('ETF Trends (Advisor Perspectives)', 'Treasury Yields Snapshot: November 20, 2026 - 10-year 4.92%, 2-year 4.63%',
     'https://www.etftrends.com/fixed-income-content-hub/treasury-yields-snapshot-november-20-2026/'),
    ('CNBC', 'Treasury yields move sharply lower as investors flee to safe havens, 20 Nov 2026 (ust_10y_disputed_20nov)',
     'https://www.cnbc.com/2026/11/20/treasury-yields-bonds-inflation.html'),
    ('Longbridge (Jin10)', 'Brent Crude Futures Settle at $93.14 per Barrel, Up 70 Cents, 17 Nov 2026',
     'https://longbridge.com/en/news/305867698'),
    ('Rigzone (Bloomberg)', 'Oil Prices Swing as Gulf Attacks Continue, 17 Nov 2026',
     'https://www.rigzone.com/news/wire/oil_prices_swing_as_gulf_attacks_continue-17-nov-2026-185107-article/'),
    ('MarketScreener', 'December WTI Crude Oil Contract Closes Up $0.29; Settles at $86.01, 17 Nov 2026',
     'https://www.marketscreener.com/news/december-wti-crude-oil-contract-closes-up-0-29-or-0-3-settles-at-86-01-per-barrel-january-bren-ce785edcdc88f223'),
    ('FinanceFeeds (Reuters)', 'Brent Crude Oil Price: $92.12 Thursday After EIA Build and Hormuz Mine Reports - 18 Nov settles $91.95 / $83.26',
     'https://financefeeds.com/brent-crude-oil-price-92-12-thursday-eia-build-hormuz-mines-bull-96-bear-88/'),
    ('The Nation (Thailand)', 'Oil falls on Nov 18 as US crude stocks rise by 3.4m barrels',
     'https://www.nationthailand.com/news/world/40073656'),
    ('QNA', 'Oil Prices End Largely Unchanged as Brent Edges Higher and US Crude Slips - 19 Nov settles $91.98 / $83.21',
     'https://qna.org.qa/en/news/news-details?id=oil-prices-end-largely-unchanged-as-brent-edges-higher-and-us-crude-slips&date=20%2F11%2F2026'),
    ('EnergyNow', 'Oil Prices Rebound Friday but Fall for Third Straight Week - WTI $83.98, Brent $92.57, 20 Nov 2026',
     'https://energynow.com/2026/11/oil-prices-rebound-friday-on-middle-east-tensions-but-fall-for-third-straight-week-wti-closes-at-83-98-brent-at-92-57/'),
    ('The Star (Reuters)', 'Oil falls on renewed push to end Russia-Ukraine war - Brent $63.51 (-$1.38), 19 Nov 2025, the year-ago base',
     'https://www.thestar.com.my/business/2025/11/20/oil-falls-on-renewed-push-to-end-russia-ukraine-war'),
    ('Rigzone (Bloomberg)', 'Oil Slips as Peace Talks Advance - Brent $63.38 (-0.20%), 20 Nov 2025',
     'https://www.rigzone.com/news/wire/oil_slips_as_peace_talks_advance-20-nov-2025-182361-article/?rss=true'),
    ('Fox News', 'Iran launches drone assault on Kuwait after US strike on IRGC missile site on Qeshm Island',
     'https://www.foxnews.com/world/us-carries-out-self-defense-strike-irgc-missile-launch-site-qeshm-island'),
    ('Gulf News', 'Gulf Crisis Deepens: Iran Targets Bahrain, US Responds with Strikes on Qeshm',
     'https://gulfnews.com/world/mena/middle-east-war-iran-attacks-bahrain-kuwait-drone-threats-keep-gulf-on-high-alert-as-us-hits-irans-qeshm-1.500751444'),
    ('Yahoo News', 'Iran fires at Kuwait after US strike on Iranian island',
     'https://www.yahoo.com/news/articles/bahrain-issues-clear-threat-alert-001609990.html'),
    ('gCaptain (Bloomberg)', 'Iran Intensifies Hormuz Tanker Attacks Just as Oil Prices Slide, 19 Nov 2026',
     'https://gcaptain.com/iran-intensifies-hormuz-tanker-attacks-just-as-oil-prices-slide/'),
    ('Insurance Journal (Bloomberg)', 'Iran Intensifies Hormuz Tanker Attacks Just as Oil Prices Slide',
     'https://www.insurancejournal.com/news/international/2026/11/19/893122.htm'),
    # v124: Monday 23 Nov - Seoul, Manila, the T-bill auction, the withheld peso, Tokyo's holiday
    ('Seoul Economic Daily', 'KOSPI Closes Down 3.31% at 4,708.54, 23 Nov 2026',
     'https://en.sedaily.com/market/2026/11/23/kospi-closes-down-331-percent-at-470854'),
    ('The Kyunghyang Shinmun', "'Black Monday' averted - KOSPI ends at 4708, 23 Nov 2026",
     'https://www.khan.co.kr/en/article/202611231641007/'),
    ('SBS', 'KOSPI, Which Plunged Up to 5% During Intraday Trading, Closes Down 3% at 4,708, 23 Nov 2026',
     'https://news.sbs.co.kr/english/article.do?news_id=N1008859318'),
    ('The Inquirer', 'PSEi regains ground after steep sell-off - up 0.87% to 5,353.07, 23 Nov 2026',
     'https://business.inquirer.net/622491/psei-regains-ground-after-steep-sell-off'),
    ('Bloomberg', 'PCOMP:IND quote - the PSEi at 5,353.07, 23 Nov 2026',
     'https://www.bloomberg.com/quote/PCOMP:IND'),
    ('Context.ph', 'T-bill yields climb as market prices in further rate hikes - the 23 Nov 2026 auction',
     'https://context.ph/2026/11/23/t-bill-yields-climb-as-market-prices-in-further-rate-hikes/'),
    ('BusinessWorld', 'T-bill yields move up as inflation risks persist - the 23 Nov 2026 auction',
     'https://bworldonline.com/banking-finance/2026/11/23/796008/t-bill-yields-move-up-as-inflation-risks-persist/'),
    ('The Chronicle', "Monday's Treasury bill auction yields mixed results - 23 Nov 2026 (its 182-day 6.578% a misprint)",
     'https://thechronicle.com.ph/mondays-treasury-bill-auction-yields-mixed-results/'),
    ('BusinessWorld', 'Peso slips as volume thins before US data - P63.845, 23 Nov 2026 (one source, not carried)',
     'https://bworldonline.com/banking-finance/2026/11/23/796032/peso-slips-as-volume-thins-before-us-data/'),
    ('JPX', 'Market Holidays - 23 Nov 2026, Labor Thanksgiving Day',
     'https://www.jpx.co.jp/english/corporate/about-jpx/calendar/'),
    # v123: the convoy is reported from 20 Nov, not after the close (v122 dated it with the Bahrain attack)
    ('Euronews', 'Iran readies tanker convoy at Kharg Island to test US oil blockade, 20 Nov 2026',
     'https://www.euronews.com/2026/11/20/iran-readies-tanker-convoy-at-kharg-island-to-test-us-oil-blockade'),
    ('Iran International', 'Iran hardliners push tanker convoy to defy US blockade, 20 Nov 2026',
     'https://www.iranintl.com/en/202611204994'),
    # v122: the weekend's Gulf events, after the 20 Nov close
    ('Euronews', 'Iran attacks US bases in Bahrain as its tankers get ready to break the US blockade, 21 Nov 2026',
     'https://euronews.com/2026/11/21/iran-attacks-us-bases-in-bahrain-as-its-tankers-get-ready-to-break-the-us-blockade'),
    ('Outlook India', 'Iran Attacks Bahrain: Industrial Facility Hit, US Bases Targeted, 21 Nov 2026',
     'https://outlookindia.com/international/iran-attacks-bahrain-industrial-facility-us-bases-missile-drone-strikes'),
    ('The Jerusalem Post', 'Iran prepares oil tanker convoy to break US naval blockade, threatens Gulf facilities',
     'https://www.jpost.com/middle-east/iran-news/article-915644'),
    # v122: the calendar's two new dates
    ('OPEC', 'Saudi Arabia, Russia, Iraq, Kuwait, Kazakhstan, Algeria, and Oman reaffirm commitment to market stability - December targets held; next meeting 29 Nov 2026 (1 Nov 2026)',
     'https://www.opec.org/pr-detail/2033620-1-november-2026.html'),
    ('Engineering News (Reuters)', 'OPEC+ keeps December oil output targets steady ahead of tougher call for 2027, 2 Nov 2026',
     'https://engineeringnews.co.za/article/opec-keeps-december-oil-output-targets-steady-ahead-of-tougher-call-for-2027-2026-11-02'),
    ('BLS', 'Schedule of releases for December 2026 - the Employment Situation for November, Fri 4 Dec 2026, 8:30 a.m. ET',
     'https://www.bls.gov/schedule/2026/12_sched_list.htm'),
    ('FinanceCalendar', 'US Employment Situation (non-farm payrolls), December 2026 - 4 Dec',
     'https://www.financecalendar.com/event/us-employment-situation-non-farm-payrolls-december-2026/'),
    ('ForexFundamentals', 'US Non-Farm Payrolls (NFP), 4 Dec 2026',
     'https://forexfundamentals.com/economic-calendar/nfp/2026-12-04'),
    # v121: PortWatch's 15 Nov transit count, two publishers
    ('Straits Daily Brief', 'Strait of Hormuz News, November 19, 2026 - IMF PortWatch: 2 transits on 15 Nov against 85 pre-crisis',
     'https://straits.live/briefs/2026-11-19'),
    # v121: Trump's 2027 remark (three sources) and the one-source Hormuz count that is not carried
    ('CBS News', 'Live Updates: Trump says next move on Iran may not come until 2027 as Tehran denies chemical weapons claim, 20-21 Nov 2026',
     'https://www.cbsnews.com/live-updates/iran-war-trump-tehran-denies-chemical-weapons/'),
    ('Time', "'We've Got Time': Trump Suggests Iran War Will Continue Into 2027, 20 Nov 2026",
     'https://time.com/article/2026/11/20/iran-war-trump-strikes-major-decision-january-2027/'),
    ('Gulf News', 'Will US strike Iran again? Trump says decision can wait until 2027',
     'https://gulfnews.com/world/americas/will-us-strike-iran-again-trump-says-decision-can-wait-until-2027-1.500754568'),
    ('The Jerusalem Post', 'Iran grows more aggressive in Strait of Hormuz despite surge in oil traffic - a US official: 28 million barrels on 18 Nov (one source, not carried)',
     'https://www.jpost.com/middle-east/iran-news/article-915531'),
    ('Investing.com', 'Japan shares lower at close of trade; Nikkei 225 down, 20 Nov 2026',
     'https://in.investing.com/news/stock-market-news/japan-shares-lower-at-close-of-trade-nikkei-225-down-477-5716902'),
    ('MarketScreener (Reuters)', "Japan's Nikkei falls more than 4% as tech stocks track Wall Street declines",
     'https://www.marketscreener.com/news/japan-s-nikkei-falls-more-than-4-as-tech-stocks-track-wall-street-declines-ce785ed2de8bf727'),
    ('Longbridge', 'Japanese and South Korean Stock Markets Both Close Higher, 18 Nov 2026',
     'https://longbridge.com/en/news/305924958'),
    ('SBS', 'Samsung Electronics Plummets 7% and SK Hynix 6% as Foreigners and Institutions Sell Off, 20 Nov 2026',
     'https://news.sbs.co.kr/english/article.do?news_id=N1008856141'),
    ('KED Global', 'Kospi tanks to 10-month low on China chip fears, 20 Nov 2026',
     'https://www.kedglobal.com/korean-stock-market/newsView/ked202611200008'),
    ('Financial News', 'US semiconductor shock sends Samsung Electronics and SK hynix tumbling, 20 Nov 2026',
     'https://en.fnnews.com/news/202611201418180072'),
    ('24/7 Wall St.', 'Taiwan Stock Market Falls 6.2% as KOSPI Closes Down 5.2% and Nikkei 225 Drops 5.1%, 20 Nov 2026',
     'https://247wallst.com/investing/2026/11/20/taiwan-stock-market-falls-6-2-to-cap-its-worst-week-since-1991-as-kospi-closes-down-5-2-and-nikkei-225-drops-5-1-in-ai-chip-selloff/'),
    ('Business Inquirer', 'ICTSI sell-off drags PSEi to 6-year low, 20 Nov 2026',
     'https://business.inquirer.net/621936/ictsi-sell-off-drags-psei-to-6-year-low'),
    ('GMA News', 'PSEi sinks to 5,300 level, weakest since April 2020',
     'https://www.gmanetwork.com/news/money/economy/1010215/psei-sinks-to-5-300-level-weakest-since-april-2020/story/'),
    ('Daily Tribune', 'PSEi plunges to weakest close since March 2020, 20 Nov 2026',
     'https://tribune.net.ph/2026/11/20/psei-plunges-to-weakest-close-since-march-2020'),
    ('Business Inquirer', 'PSEi inches up, but economic concerns linger, 18 Nov 2026',
     'https://business.inquirer.net/621606/psei-inches-up-but-economic-concerns-linger'),
    ('The Manila Times', 'PSEi tumbles to lowest since May 2020 amid investor concerns, 19 Nov 2026',
     'https://www.manilatimes.net/2026/11/19/business/psei-tumbles-to-lowest-since-may-2020-amid-investor-concerns/2473934'),
    ('The Manila Times', 'PSEi sinks to 6.5-year low; peso strengthens, 19 Nov 2026 session',
     'https://www.manilatimes.net/2026/11/20/business/top-business/psei-sinks-to-65-year-low-peso-strengthens/2474544'),
    ('The Manila Times', 'Peso weakens to P63.81 against US dollar, 20 Nov 2026',
     'https://www.manilatimes.net/2026/11/20/business/peso-weakens-to-p6381-against-us-dollar/2474823'),
    ('The Manila Times', 'Peso weakens slightly against dollar - P63.71 from P63.67, 18 Nov 2026',
     'https://www.manilatimes.net/2026/11/18/business/peso-weakens-slightly-against-dollar/2472845'),
    ('Dollar Liquidity', 'Nasdaq-100 Forward P/E Ratio Today: 17.86x (2026-11-19) (ndx_fwd_pe_disputed_19nov)',
     'https://dollarliquidity.com/en/valuation/nasdaq-100-forward-pe'),
    ('ETFdb', 'AI Stocks: Down But Not Out? - Nasdaq-100 blended forward P/E 18.75',
     'https://etfdb.com/etf-strategist-channel/are-ai-stocks-down-but-not-out/'),
    # v133: 23 Nov Treasuries and FedWatch (disputed, held); the Gulf after the close
    ('Reuters (via TradingView)', 'Shorter-dated Treasury yields rise as Nvidia brings back CEO Huang - 23 Nov 2026: 10-year +2.4bp to 4.94%, 2-year +7.4bp to 4.69% (ust_10y_disputed_23nov)',
     'https://www.tradingview.com/news/reuters.com,2026:newsml_L6N4740ZN:0-shorter-dated-treasury-yields-rise-as-nvidia-brings-back-ceo-huang/'),
    ('Investing.com', 'United States 10-Year Bond Yield Historical Data - 23 Nov 2026 close 4.927 (ust_10y_disputed_23nov)',
     'https://www.investing.com/rates-bonds/u.s.-10-year-bond-yield-historical-data'),
    ('DealPlexus', 'US 10-Year Treasury Yield - 4.92% on 23 Nov 2026 (ust_10y_disputed_23nov)',
     'https://www.dealplexus.com/markets/us-10-year-treasury-yield'),
    ('CNBC', '2-year Treasury yield jumps as stocks rebound, investors await New York Fed President Williams speech - 23 Nov 2026: roughly 98% for a December quarter-point (fed_hike_odds_dec_disputed_23nov)',
     'https://www.cnbc.com/2026/11/23/treasury-yields-bonds-fed.html'),
    ('Gate', 'Fed December Rate Hike Probability Hits 91.4% According to CME FedWatch - 23 Nov 2026 (fed_hike_odds_dec_disputed_23nov)',
     'https://www.gate.com/news/detail/fed-december-rate-hike-probability-hits-914-according-to-cme-fedwatch-25797317'),
    ('The Jerusalem Post', 'Iranian attacks on ships near Strait of Hormuz hit highest level since war began - Nov 2026',
     'https://www.jpost.com/middle-east/iran-news/article-915773'),
    ('ABC News', 'Iran live updates: Iranian attacks spike over past week, Trump says - 23-24 Nov 2026',
     'https://abcnews.com/International/live-updates/iran-live-updates-tehran-strait-hormuz-safe-demands/?id=138369648'),
    ('CNBC', 'Iran says three tankers hit mines in Hormuz despite U.S. escort, as Treasury widens sanctions - 24 Nov 2026',
     'https://cnbc.com/2026/11/24/iran-trump-hormuz-crude-.html'),
    ('Gulf News', 'Middle East conflict: Iran warns Hormuz ships, rules out US talks until 7 conditions met; fresh sanctions target Iran\'s shadow banking network - 24 Nov 2026',
     'https://gulfnews.com/world/mena/middle-east-conflict-us-investigates-iran-over-cyberattacks-on-50-ships-as-fresh-sanctions-target-irans-shadow-banking-network-1.500758688'),
    # v132: Monday 23 Nov in New York, the VIX and oil; Tuesday 24 Nov in Seoul and Tokyo; the peso's 23 Nov; Nvidia; the Gulf
    ('The Motley Fool', 'Stock Market Today, Nov. 23: Markets Rebound From Correction on AI Relief Rally - S&P 500 +4.73% to 7,237.17',
     'https://www.fool.com/coverage/stock-market-today/2026/11/23/stock-market-today-nov-23-markets-rebound-from-correction-on-ai-relief-rally/'),
    ('CappNotes', 'Closing Look, Monday 23 Nov 2026 - S&P 7,237.17, Nasdaq 24,089.56 (+6.51%), VIX 26.62',
     'https://cappnotes.substack.com/p/closing-look-monday-november-23-2026'),
    ('Pomegra', 'Stock Market Today: Dow Gains 1,448, Nasdaq Soars 6.5% - 23 Nov 2026',
     'https://pomegra.io/news/stock-market-today-dow-gains-1448-nasdaq-soars-65'),
    ('NVIDIA', 'NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director, 23 Nov 2026',
     'https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director'),
    ('Al Jazeera', 'Nvidia board reinstates Jensen Huang as CEO, 23 Nov 2026',
     'https://www.aljazeera.com/economy/2026/11/23/nvidia-board-reinstates-jensen-huang-as-ceo'),
    ('Axios', 'Nvidia board reinstates Jensen Huang as CEO, 23 Nov 2026',
     'https://www.axios.com/2026/11/23/nvidia-board-jensen-huang-as-ceo'),
    ('CNBC', 'Trump sealed deal for Nvidia to rehire Jensen Huang as CEO, 23 Nov 2026',
     'https://www.cnbc.com/2026/11/23/trump-nvidia-jensen-huang.html'),
    ('NBC News', 'Jensen Huang reinstated as Nvidia CEO after Trump pushes board, 23 Nov 2026',
     'https://www.nbcnews.com/tech/tech-news/nvidia-reinstates-jensen-huang-rcna610864'),
    ('AD HOC News', 'VIX Falls 25.83% as Relief Rally Eases Market Volatility - 26.62 on 23 Nov 2026',
     'https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-falls-25-83-prozent-as-relief-rally-eases-market-volatility/70547867'),
    ('Newsquawk', 'Oil market analysis - WTI (F7) settles USD 3.24 lower at 80.17; Brent (F7) USD 3.20 lower at 89.37, 23 Nov 2026',
     'https://newsquawk.com/headlines/market-analysis-oil-prices-are-subdued-after-sliding-yesterday-with-wti-testing-usd-80bbl-to-the-downside'),
    ('The Nation (Thailand)', "Brent falls 3.46% on 23 Nov as Libya's Sharara line reopens - US$89.37, its lowest close since August",
     'https://nationthailand.com/news/world/40073845'),
    ('Rallies.ai', "Japan's Nikkei soars on Huang's Nvidia comeback; suppliers gain over 10% - 58,644.63, +3.91%, 24 Nov 2026",
     'https://rallies.ai/news/japans-nikkei-soars-on-huangs-nvidia-comeback-suppliers-gain-over-10-49b64b668f138454'),
    ('FourWeekMBA', "Advantest Ends Up 12.5% as Asia Closes on Huang's Return, 24 Nov 2026",
     'https://fourweekmba.com/ai-asia-closes-first-session-after-huangs-return/'),
    ('Seoul Economic Daily', 'KOSPI Closes at 5,006.03, Up 297.49 Points or 6.32%, 24 Nov 2026',
     'https://en.sedaily.com/market/2026/11/24/kospi-closes-at-500603-up-29749-points-or-632-percent'),
    ('K-VIBE', 'KOSPI skyrockets - 6.32% to 5,006.03, 24 Nov 2026',
     'https://korean-vibe.com/article/179565842246537'),
    ('The Manila Times', 'Peso down; PSEi climbs - P63.845 from P63.81, 23 Nov 2026',
     'https://www.manilatimes.net/2026/11/24/business/top-business/peso-down-psei-climbs/2476662'),
    ('The Jerusalem Post', 'IRGC: Three tankers hit mines, exploded while transiting Hormuz with US support, 23 Nov 2026 (unconfirmed)',
     'https://www.jpost.com/middle-east/iran-news/article-915899'),
    ('The Business Standard', 'IRGC claims three oil tankers hit naval mines in Strait of Hormuz, 23 Nov 2026',
     'https://www.tbsnews.net/worldbiz/middle-east/irgc-claims-three-oil-tankers-hit-naval-mines-strait-hormuz-1612351'),
    ('DataPortuaria', 'Iran Prepares 14-Tanker Convoy to Challenge U.S. Blockade - the foreign ministry calls it speculation',
     'https://dataportuaria.com/en/destacadas/iran-prepares-14-tanker-convoy-to-challenge-u-s-blockade-b75838'),
    # v125: Portfolio C, the income portfolio - what each fund pays (C_PAYOUT)
    ('First Metro Securities', 'Income-Paying Funds - ATRAM Asian Multi-Asset Income, Asia Equity Opportunity, Global Dividend, '
     'Global Bond Income and US Multi-Asset Income quarterly; Global Multi-Asset Income monthly',
     'https://help.firstmetrosec.com.ph/hc/en-us/articles/26994012816281-Income-Paying-Funds'),
    ('Daily Tribune', 'ATRAM launches Nasdaq income feeder fund - monthly income from a covered-call strategy, 28 Apr 2026',
     'https://tribune.net.ph/2026/04/28/atram-launches-nasdaq-income-feeder-fund'),
    ('The Philippine Business and News', 'ATRAM unveils Asian Multi-Asset Income Feeder Fund - aims to pay dividend income every quarter, 12 Sep 2022',
     'https://thephilbiznews.com/2022/09/12/atram-unveils-asian-multi-asset-income-feeder-fund/'),
    ('Etiqa Philippines', 'Fund price and statistics - ATRAM unit income distribution notice for Asia Equity Opportunity, 22 Oct 2026',
     'https://etiqa.com.ph/fund-price-and-statistics'),
    ('DragonFi', 'ATRAM Global Multi-asset Income Feeder Fund - aims to distribute income monthly, as its target fund',
     'https://help.dragonfi.ph/hc/en-us/articles/60112340334873-ATRAM-Global-Multi-asset-Income-Feeder-Fund'),
    # v126: each payer's trailing-12-month yield (FUND_PAYOUT ttm), read from its target fund
    ('Parqet', 'JPMorgan Nasdaq Equity Premium Income Active UCITS ETF USD (dist) - dividend yield, trailing 12 months, 11.39%',
     'https://app.parqet.com/en/etf/jpmorgan-nasdaq-equity-premium-income-active-ucits-etf-usd-dist-IE000U9J8HX9/dividends'),
    ('ETF Atlas', 'JPM Nasdaq Equity Premium Income Active UCITS ETF USD Dist - dividend yield 11.49%, 1-year return 9.87% (NAV), 11 Nov 2026',
     'https://etfatlas.com/etf-details/IE000U9J8HX9'),
    ('J.P. Morgan Asset Management', 'Nasdaq Equity Premium Income Active UCITS ETF - distribution notice, monthly payouts Dec 2025 - Sep 2026, annualised 8.88-16.12%',
     'https://am.jpmorgan.com/content/dam/jpm-am-aem/asiapacific/sg/en/supplemental/dividend-information/distribution-notice-nasdaq-equity-premium-income.pdf'),
    ('Investing.com', 'Schroder Asian Asset Income Fund A Dis USD - trailing-12-month yield 5.95%',
     'https://www.investing.com/funds/schroder-asian-asset-income-fund-us'),
    ('Investing.com', 'JPMorgan Asia Equity Dividend (mth) USD - trailing-12-month yield 2.71%',
     'https://ph.investing.com/funds/jpmorgan-asia-equity-dividend-mth-u'),
    ('Fidelity International', 'Fidelity Funds - Global Dividend Fund A-QINCOME(G)-EUR factsheet, 30 Sep 2026 - historic yield 2.30%, quarterly',
     'https://www.fidelityinternational.com/FILPS/Documents/en/current/mf.en.xx.LU0731782404.pdf'),
    ('Hargreaves Lansdown', 'Fidelity Global Dividend: May 2026 fund update - yields 2.30%',
     'https://www.hl.co.uk/funds/research-and-news/fidelity-global-dividend-may-2026-fund-update'),
    ('Investing.com UK', 'Fidelity Funds - Global Dividend Fund A-QINCOME G - trailing-12-month yield 2.23%',
     'https://uk.investing.com/funds/global-dividend-fund-a-qincome-g-us'),
    # v137 (1 Dec): the 30 Nov and 1 Dec sessions, the Brent expiry, the par curve, FedWatch, OPEC+, the Gulf, holdings.
    ('The Motley Fool', 'Stock Market Today, Nov. 30, 2026 - AI stocks rebound; S&P 7,344.73 (+0.65%), Nasdaq 24,479.21 (+1.45%), Dow 50,823.73',
     'https://www.fool.com/coverage/stock-market-today/2026/11/30/stock-market-today-nov-30-ai-stocks-rebound-but-s-and-p-500-and-nasdaq-post-worst-november-since-2008/'),
    ('The Company Chronicle', 'Stocks close: S&P 500 +0.65%, Nasdaq +1.45%, VIX falls to 22, 30 Nov 2026',
     'https://thecompanychronicle.com/story/stocks-close-sp500-up-0-6-percent-nasdaq-1-4-percent-vix-falls-to-22-november-30-2026'),
    ('CappNotes', 'Closing Look, Monday 30 Nov 2026 - the VIX 21.96; February Brent $90.44',
     'https://cappnotes.substack.com/p/closing-look-monday-november-30-2026'),
    ('StockMarketWatch', 'Market Digest, Monday 30 Nov 2026 - the VIX -7.77% to 21.96',
     'https://stockmarketwatch.com/digest/2026-11-30'),
    ('Rigzone (Reuters)', 'Oil Posts First Monthly Drop Since June - January Brent $95.66 at expiry, February $90.44, WTI $82.40, 30 Nov 2026',
     'https://www.rigzone.com/news/wire/oil_posts_first_monthly_drop_since_june-30-nov-2026-185202-article/'),
    ('The Library', 'Oil settles mixed as January Brent expires, closing a steep November loss, 30 Nov 2026',
     'https://thelibraryestate.com/futures-options-market-report-oil-settles-mixed-as-january-brent-expires-closing-a-steep-november-loss-nov-30-2026/'),
    ('CNBC', 'U.S. crude oil posts biggest monthly loss since March 2020, 30 Nov 2026',
     'https://www.cnbc.com/2026/11/30/oil-prices-brent-wti-opec-iran-war.html'),
    ('Econlearn', '10-Year Treasury Yield Today and the Yield Curve - the par curve for 30 Nov 2026: 2-year 4.74%, 10-year 4.93%, 30-year 5.31%',
     'https://www.econlearn.org/economy-today/treasury-yields'),
    ('AllInvestView', 'US Treasury Yield Curve Today - 30 Nov 2026',
     'https://www.allinvestview.com/yield-curve/'),
    ('MarketIntelLabs', 'Fed rate hike probability nears 96%, curve flattens - FedWatch 95.8% / 4.2%, 30 Nov 2026',
     'https://marketintellabs.com/research/fed-december-hike-curve-flattens-jolts-payrolls'),
    ('FX Broker Trust', 'Financial Breakfast, 1 December 2026: FedWatch 0% hold, 94.1% a quarter-point, 5.9% a half',
     'https://www.fxbrokertrust.com/insights/financial-breakfast-1-december-ratehike-bets-weigh-on-gold-oil-posts-first-monthly-drop-since-june'),
    ('Bernama (Xinhua)', "Japan's benchmark Nikkei reclaims 60,000 on dip-buying of AI, chip shares - 60,070.75, +2.32%, 30 Nov 2026",
     'https://www.bernama.com/en/world/news.php?id=2641673'),
    ('Longbridge', 'Japanese stocks surge past 60,000, closing up 1,359 points or 2.32%; still down 5.09% in November',
     'https://longbridge.com/en/news/307167375'),
    ('Yahoo Finance', 'Nikkei 225 (^N225) historical data - 1 Dec 2026 close 60,355.85',
     'https://finance.yahoo.com/quote/^N225/history/'),
    ('The Asia Business Daily', 'KOSPI closes up more than 6% on foreign buying; buy-sidecar triggered - 5,221.17, 30 Nov 2026',
     'https://view.asiae.co.kr/en/article/2026113015461097381'),
    ('Seoul Economic Daily', 'KOSPI surges 6.21% to close at 5221.17, 30 Nov 2026',
     'https://en.sedaily.com/market/2026/11/30/kospi-surges-621-percent-to-close-at-522117'),
    ('MLQ (Yonhap)', 'Kospi pares a 3% jump to close up 1.2% as the Nikkei gains - 5,284.58, 1 Dec 2026',
     'https://mlq.ai/news/kospi-pares-a-3-jump-to-close-up-12-as-the-nikkei-gains-and-hong-kong-slips/'),
    ('CNBC', 'South Korea exports more than double in November as chip shipments surge 265%, 1 Dec 2026',
     'https://www.cnbc.com/2026/12/01/south-korea-exports-double-as-chip-shipments-surge-265percent.html'),
    ('Seoul Economic Daily', "Korea's November exports hit a record $121.6 billion, doubling, 1 Dec 2026",
     'https://en.sedaily.com/economy/2026/12/01/koreas-november-exports-hit-record-1216-billion-doubling'),
    ('PIQ Markets', "China's official manufacturing PMI holds at 49.4 in November, 30 Nov 2026",
     'https://piqmarkets.com/story/china-s-official-manufacturing-pmi-holds-at-49-4-in-november'),
    ('QNC News', 'China factory activity stays in contraction in November as official PMI edges up to 49.4',
     'https://qncnews.com/2026/11/30/china-factory-activity-stays-in-contraction-in-november-as-official-pmi-edges-up-to-49-4/'),
    ('BusinessWorld', 'PSEi dips, weighed by manufacturing contraction - 5,568.44, 1 Dec 2026',
     'https://bworldonline.com/stock-market/2026/12/01/797811/psei-dips-weighed-by-manufacturing-contraction/'),
    ('Inquirer', 'ICTSI rout sends PSEi into the red, 1 Dec 2026',
     'https://business.inquirer.net/623591/ictsi-rout-sends-psei-into-the-red'),
    ('GMA News', 'Peso slides on lower manufacturing data - P63.79, 1 Dec 2026 (one source; not carried)',
     'https://www.gmanetwork.com/news/money/economy/1011326/peso-slides-on-lower-manufacturing-data/story/'),
    ('Context.ph', 'Treasury bill yields ease as auction offer trimmed, 1 Dec 2026',
     'https://context.ph/2026/12/01/treasury-bill-yields-ease-as-auction-offer-trimmed/'),
    ('The Chronicle', 'Treasury bill auction yields mixed results - 6.564% / 6.752% / 6.968%, 1 Dec 2026',
     'https://thechronicle.com.ph/treasury-bill-auction-yields-mixed-results/'),
    ('US Central Command', 'U.S. forces destroy IRGC sea drone to disrupt mine-laying attempt in Strait of Hormuz, 29 Nov 2026',
     'https://www.centcom.mil/MEDIA/PUBLIC-RELEASES/Article/4660734/us-forces-destroy-irgc-sea-drone-to-disrupt-mine-laying-attempt-in-strait-of-ho/'),
    ('Arab News', 'US says it destroyed Iranian sea drone attempting to lay mines in Strait of Hormuz',
     'https://www.arabnews.com/middle-east/us-says-it-destroyed-iranian-sea-drone-attempting-to-lay-mines-in-strait-of-hormuz-3014544'),
    ('CNBC', 'Third tanker hits naval mine in Strait of Hormuz, IRGC claims, 30 Nov 2026',
     'https://www.cnbc.com/2026/11/30/us-iran-war-trump-hormuz-tanker-mine-irgc.html'),
    ('Al Jazeera', "Iran's 'two-day proposal' to open Strait of Hormuz on table, Araghchi says, 30 Nov 2026",
     'https://aljazeera.com/news/2026/11/30/irans-two-day-proposal-to-open-strait-of-hormuz-on-table-araghchi-says'),
    ('BusinessDay (Bloomberg)', 'Opec+ fails to agree on key 2027 decisions as rifts emerge, 29 Nov 2026',
     'https://www.businessday.co.za/world/2026-11-29-opec-fails-to-agree-on-key-2027-decisions-as-rifts-emerge/'),
    ('The Washington Times (AP)', 'Major OPEC+ members end meeting without disclosing 2027 production targets, 29 Nov 2026',
     'https://www.washingtontimes.com/news/2026/nov/29/major-opec-members-end-meeting-without-disclosing-2027-production/'),
    ('The Nation, Thailand', 'Brent falls nearly 19% in November as Gulf oil exports rise',
     'https://www.nationthailand.com/news/world/40074120'),
    ('Fidelity', 'JEPQ quote and top-10 holdings, 30 Oct 2026 (Apple 6.99, NVIDIA 6.99, Microsoft 5.60)',
     'https://digital.fidelity.com/prgw/digital/research/quote/dashboard/summary?symbol=JEPQ'),
    ('Trustnet', 'Fidelity Global Dividend W Inc (UK OEIC) factsheet - 31 Oct 2026 top 10; the sister fund, not the target',
     'https://www.trustnet.com/factsheets/O/gmty/fidelity-global-dividend/'),
    ('Seoul Economic Daily', 'BOJ chief signals further rate hikes, boosting December odds, 30 Nov 2026',
     'https://en.sedaily.com/world/2026/11/30/boj-chief-signals-further-rate-hikes-boosting-december-odds'),
    ('investingLive', "BOJ governor Ueda says that his comments today aren't intended to signal anything on December meeting",
     'https://investinglive.com/central-banks/boj-governor-ueda-says-that-his-comments-today-aren-t-intended-to-signal-anything-on-december-meeting/'),
    ('MarketChameleon', 'JEPQ dividend history - $0.5392 paid 4 Nov 2026',
     'https://marketchameleon.com/Overview/JEPQ/Dividends/'),
    # v138 (1 Dec, 16:35 UTC): ISM, JOLTS, the euro area's PMIs, the Gulf on 1 Dec.
    ('ISM (PR Newswire)', 'Manufacturing PMI at 55.4%; November 2026 ISM Manufacturing PMI Report, 1 Dec 2026',
     'https://www.prnewswire.com/news-releases/manufacturing-pmi-at-55-4-november-2026-ism-manufacturing-pmi-report-302952974.html'),
    ('Advisor Perspectives', 'ISM Manufacturing PMI: activity expands for 11th straight month, November 2026',
     'https://www.advisorperspectives.com/dshort/updates/2026/12/01/ism-manufacturing-pmi-november-2026'),
    ('StockAnalysis', 'US manufacturing index edges down from 55.5 to 55.4 in November, beating forecasts',
     'https://stockanalysis.com/news/ism-manufacturing-november-2026/'),
    ('Investing.com (Reuters)', 'US job openings increase to highest level in nearly 2-1/2 years - 7.739m in October, 1 Dec 2026',
     'https://www.investing.com/news/economy-news/us-job-openings-increase-to-highest-level-in-nearly-212-years-5059110'),
    ('StockAnalysis', 'US job openings rise to 7.74 million in October, the most since May 2024 and above forecasts',
     'https://stockanalysis.com/news/jolts-job-openings-october-2026/'),
    ('investingLive', 'Eurozone November flash services PMI 51.2 vs 51.8 expected',
     'https://investinglive.com/news/eurozone-november-flash-services-pmi-51-2-vs-51-8-expected/'),
    ('FX.co', 'Eurozone private sector momentum holds steady as HCOB composite PMI stays at 51.7 in November',
     'https://www.fx.co/en/forex-news/3302266'),
    ('IndexBox', 'Euro zone manufacturing PMI hits 54-month high of 53.0 in November',
     'https://www.indexbox.io/blog/euro-zone-manufacturing-growth-hits-4-12-year-high-in-november/'),
    ('Asharq Al-Awsat (AP)', 'Iran says three tankers hit naval mines near Strait of Hormuz, 1 Dec 2026',
     'https://english.aawsat.com/world/5347654-iran-says-three-tankers-hit-naval-mines-near-strait-hormuz'),
    ('ABC News', 'Iran live updates: IRGC Navy claims 3 tankers hit mines in Strait of Hormuz',
     'https://abcnews.com/International/live-updates/iran-live-updates-centcom-claims-strike-iranian-minelaying/?id=138525913&entryId=138527111'),
    ('Khaleej Times', 'Mediator Qatar says efforts ongoing to revive US-Iran talks, 1 Dec 2026',
     'https://www.khaleejtimes.com/world/mena/us-israel-iran-saudi-arabia-yemen-war-live-updates-december-1-2026'),
]

# ----------------------------------------------------------------------------
# 9. OUTPUT
# ----------------------------------------------------------------------------

def payload():
    return {
        "as_of": AS_OF, "macro": MACRO, "vol_ts": VOL_TS,
        # Named for the constant it publishes, not for a horizon. It was
        # "sp_vol_5y" until 2026-09-10 and had held the TEN-year implied vol
        # since the mandate lengthened - a field whose name contradicted its
        # contents is exactly how a correct number gets used wrongly.
        "sp_vol_lt": SP_VOL_LT,
        "regions": {k: {**v, "summary": SUMMARY[k]} for k, v in REGIONS.items()},
        "hz_weights": HZ_W,
        # v107: the 3-year view's 30% is years 1-3, read as year 1 (10%) and years 2-3 (20%)
        "hz_split": {"1Y": 0.1, "3Y": 0.2, "5Y": 0.2, HZ_LABEL: 0.5},
        "analyses_by_year": ANALYSES_BY_YEAR,
        "val_channel": {"driver": VAL_DRIVER, "w": VAL_SPAN_W, "path_5": VAL_PATH_5, "blend_5": VAL_BLEND_5,
                        "per_pt": VAL_TILT_PER_PT, "date": "2026-11-16"},
        "vol_channel": {"blend": round(VOL_BLEND, 2), "spot": MACRO["vix_spot"],
                        "longrun": MACRO["vix_longrun"], "ramp_ref": VOL_RAMP_REF,
                        "quote_date": VIX_QUOTE_DATE,
                        "latest": MACRO["vix_latest"],
                        "latest_date": MACRO["vix_latest_date"],
                        "latest_gap": round(MACRO["vix_latest"] - MACRO["vix_spot"], 2),
                        "ramp": round(VOL_RAMP, 2), "basis": "forward",
                        "kappa": KAPPA, "vrp": MACRO["variance_risk_premium"],
                        # How far the latest close has moved from the curve's own
                        # spot. Past 20% the strip is flagged on the page as
                        # overtaken by the market (added 2026-10-17, when the VIX
                        # closed 28.8% above the 5 Oct strip's spot).
                        "spot_move_pct": round((MACRO["vix_latest"] / MACRO["vix_spot"] - 1) * 100, 1),
                        "overtaken": abs(MACRO["vix_latest"] / MACRO["vix_spot"] - 1)
                                     > STRIP_OVERTAKEN_PCT / 100,
                        "overtaken_pct": STRIP_OVERTAKEN_PCT,
                        "vix3m_bound_pct": VIX3M_BOUND_PCT,
                        # The independent market read, and the measured cost of the
                        # strip's age. Published so the page can state the gap
                        # rather than the reader having to infer it.
                        "vix3m": MACRO["vix3m"], "vix3m_date": MACRO["vix3m_date"],
                        "vix3m_model": round(VIX3M_MODEL, 2),
                        "vix3m_resid": VIX3M_RESID,
                        "vix3m_prev_strip_resid": VIX3M_PREV_RESID,
                        "prev_strip_date": MACRO["vix_futs_prev_date"],
                        "strip_age_d": (_dt.date.fromisoformat(REVIEW_DATE)
                                        - _dt.date.fromisoformat(VIX_QUOTE_DATE)).days},
        # Each driver is scored on 1-5, 3 neutral (v119, owner: "No more 1-10"; until v118 it
        # was researched on 1-10 and rescaled). The headline gauge is the weighted average of
        # these scores, exact and half-up; the check block re-derives it.
        "drivers": [{"name": n, "weight": w,
                     "score": s, "note": t, "summary": SUMMARY[n],
                     "prev_score": DRIVER_PREV[1][n], "prev_review": DRIVER_PREV[0],
                     # the 3/5/10-year path, its reasoning, and its ten-year average - the
                     # reading the rates and energy tilts take
                     "path": {h: DRIVER_PATH[n][h] for h in HZ_KEYS},
                     "blend": DRIVER_BLEND[n], "path_why": DRIVER_PATH[n]["why"]}
                    for n, w, s, t in DRIVERS],
        "driver_scale": {"min": 1, "max": 5, "neutral": NEUTRAL_5},
        "gauge": GAUGE, "gauge_neutral": GAUGE_NEUTRAL,
        "gauge_path": GAUGE_PATH, "gauge_blend": GAUGE_BLEND,
        "funds": F, "corr": CORR, "corr_note": CORR_NOTE,
        "lookthrough": LOOKTHROUGH,
        "acwi_it_mix": ACWI_IT_MIX, "gdiv_mix": GDIV_MIX,
        # The covered-call sleeve's vol factor, published so it is auditable rather
        # than a constant folded into vol_beta.
        "jepq_vol": JEPQ_VOL, "ndx_vol": NDX_VOL, "jepq_beta": JEPQ_BETA,
        "cc_vol_factor": round(JEPQ_VOL / NDX_VOL, 4),
        "fx": {"drift": FX_DRIFT, "vol": FX_VOL, "corr": FX_CORR,
               "ppp_lr": round(FX_PPP_PH_LR - FX_PPP_US_LR, 2),
               "ppp_now": round(MACRO["ph_cpi_sep"] - MACRO["us_cpi_headline"], 2)},
        "vix_quote_date": VIX_QUOTE_DATE,
        "review_date": REVIEW_DATE,
        # Published so the page never has to type them: the regional tilt coefficient
        # and the peso sleeve's real yield were the last two hard-typed figures in the
        # static markup with no payload counterpart. (Audit 2026-09-11.)
        "regional_tilt_per_pt": REGIONAL_TILT_PER_PT,
        # The market-trend channel: every figure from window returns to tilt, on
        # the reader's route, plus the one disputed input re-run on its alternative.
        "trend": {"end": TREND_END, "tilt_per_pt": TREND_TILT_PER_PT,
                  "vol_basis": round(SP_VOL_LT - MACRO["variance_risk_premium"], 2),
                  "vrp": MACRO["variance_risk_premium"],
                  "anchor": TREND_ANCHOR, "quarters": list(TREND_Q),
                  "horizons": [{"label": l, "quarters": n, "years": y} for l, n, y in TREND_H],
                  "long": [{"label": l, "years": y} for l, y in TREND_LONG],
                  "reversal": TREND_REVERSAL, "long_end": TREND_LONG_END,
                  "views": list(TREND_VIEWS), "w": TREND_W,
                  "mom_years": list(TREND_MOM_YEARS), "rev_years": list(TREND_REV_YEARS),
                  "sleeves": TREND, "alt": TREND_ALT, "alt_built": TREND_ALT_BUILT},
        # The calibration record for the driver transmission, published so the
        # page-level and independent harnesses can re-derive every rates and energy
        # tilt from the driver scores without importing this file.
        "driver_tilt_cal": {**TILT_CAL, "neutral": DRIVER_NEUTRAL,
                            "reading": "blend",
                            "monetary_blend": MON_BLEND, "geopolitics_blend": GEO_BLEND,
                            "rates_scale": round(RATES_SCALE, 6),
                            "energy_scale": round(ENERGY_SCALE, 6),
                            "rates_scale_10y": round(RATES_SCALE_10Y, 6),
                            "energy_scale_10y": round(ENERGY_SCALE_10Y, 6)},
        # On the LATEST print. It read August's 6.1% for two days after September's
        # 7.2% was out, and the page typed the month - "against August inflation".
        # (The PPP differential above stays on August: it needs the US figure for
        # the same month, and US September CPI is not out.)
        # v95: on the newest month (ph_cpi_latest), and across all three tenors - it quoted the 91- and
        # 364-day ends, while the 182-day, the lowest, was left out of the range.
        "real_yield": {
            "cpi": MACRO["ph_cpi_latest"], "month": MACRO["ph_cpi_latest_month"],
            "lo": min(MACRO["ph_tbill_91"], MACRO["ph_tbill_182"], MACRO["ph_tbill_364"]),
            "hi": max(MACRO["ph_tbill_91"], MACRO["ph_tbill_182"], MACRO["ph_tbill_364"]),
            "ry_lo": round(min(MACRO["ph_tbill_91"], MACRO["ph_tbill_182"], MACRO["ph_tbill_364"]) - MACRO["ph_cpi_latest"], 2),
            "ry_hi": round(max(MACRO["ph_tbill_91"], MACRO["ph_tbill_182"], MACRO["ph_tbill_364"]) - MACRO["ph_cpi_latest"], 2),
        },
        "catalysts": [{"date": d, "what": w, "why": y, "clock": "us" if w in CATALYST_CLOCK else "as_of"}
                      for d, w, y in CATALYSTS],
        "postponed": [{"what": w, "why": y} for w, y in POSTPONED],
        "dd_model": {"k": DD_K, "mu_coef": DD_MU,
                     "calib": {k_: list(v_) for k_, v_ in DD_CALIB.items()},
                     "mm_shock_bp": MM_SHOCK_BP, "mm_duration_y": MM_DURATION_Y,
                     "horizon_y": HORIZON_Y, "calib_y": DD_CALIB_Y,
                     # 4dp left a 2.5e-04 error in every drawdown - enough to
                     # flip portfolios sitting on the budget boundary.
                     "horizon_scalar": round(DD_HORIZON_SCALAR, 9),
                     # 5dp, not 3. At 3dp the published k is LOSSY enough to move a
                     # reconstructed scenario drawdown by a rounding step: the AI
                     # capex row reproduces as -42.34 from the exact k and -42.35
                     # from 1.618, which print as -42.3 and -42.4. The page shows it
                     # formatted; the payload should not throw the precision away.
                     "baseline_k": round(port_k(BASELINE_W), 5),
                     # the portfolios the page shows (D retired v142)
                     "a_k": round(port_k(PA_W, UNIV), 5), "b_k": round(port_k(PB_W, UNIV), 5),
                     "c_k": round(port_k(PC_W, UNIV), 5),
                     "note": "1.65 is the calibration anchor, not the coefficient every sleeve "
                             "uses. Each fund carries a declared adjustment for the shape of its "
                             "own left tail; the portfolio coefficient is the weighted average "
                             "across the equity sleeves. The whole quantity is then scaled by "
                             "sqrt(horizon / calibration window), because expected maximum "
                             "drawdown grows with the square root of the horizon - the -20% and "
                             "-33% anchors are rolling FIVE-year medians and cannot simply be "
                             "relabelled for a longer mandate."},
        # The drawdown budget's reference (off the page): DD_CAP is its macro drawdown
        # less DD_BUDGET_IMPROVEMENT, so a reader can re-derive the budget from it.
        "baseline": {"weights": [round(x*100) for x in BASELINE_W],
                     "base": BASE, "under_macro": BASE_UNDER_MACRO,
                     "scenarios": run_scenarios(BASELINE_W, "net_macro")},
        "portfolio_a": {"weights": [round(x * 100) for x in PA_W], "ids": UNIV_IDS, "income": port_income(PA_W),
                        "macro": PA, "base": PA_BASE, "ten": PA_10, "column": "net_10y",
                        "band_n": PA_BAND_N, "n_feasible": UNIV_N_FEAS["a"],
                        "scenarios": run_scenarios(PA_W, "net_10y", UNIV),   # its own horizon (v80)
                        "dd_cap": round(DD_CAP, 2),
                        # inside the budget on the 1/3/5/10-year view AS COMPUTED AND AS SHOWN
                        # (v77: the printed figure alone called A inside at -25.0% while its true
                        # drawdown there was 25.0035%)
                        "in_budget": abs(PA["maxdd"]) <= DD_CAP + 1e-9
                                     and abs(port_dd(PA_W, "net_macro", UNIV)) <= DD_CAP + 1e-9},
        "dd_budget": {"cap": DD_CAP, "source": "band", "base": DD_BUDGET_OWNER, "base_source": "owner",
                      "date": DD_BUDGET_OWNER_DATE, "band_date": DD_BUDGET_BAND_DATE,
                      "derived_ref": round(DD_CAP_DERIVED, 2), "improvement": DD_BUDGET_IMPROVEMENT},
        "dd_gauge": {"value": DDG_VALUE, "views": list(DDG_VIEWS), "w": DDG_W,
                     "spans": {h: list(v) for h, v in DDG_SPANS.items()}, "rule_date": DDG_RULE_DATE,
                     "y1_date": DRIVER_Y1_DATE, "m6_date": DRIVER_M6_DATE, "split_date": DDG_SPLIT_DATE,
                     "anchor": HZ_LABEL, "value_v111": DDG_VALUE_V111,
                     # the 1-year research (v103) and the six-month research (v112): each driver now, in
                     # months 1-6, months 7-12 (implied), year 1, years 2-3 (implied) and years 4-5, and
                     # each trend market in each span
                     "drivers": [{"name": n, "weight": w, "now": s_, "m6": DRIVER_M6[n][0], "why_m6": DRIVER_M6[n][1],
                                  "m712": DRIVER_M712[n], "y1": DRIVER_Y1[n][0], "why": DRIVER_Y1[n][1],
                                  "y23": DRIVER_Y23[n], "y3_avg": DRIVER_PATH[n]["3Y"], "y45": DRIVER_PATH[n]["5Y"]}
                                 for n, w, s_, _ in DRIVERS],
                     "trend_spans": {h: v for h, v in TREND_SPAN.items()},
                     "trend_y1": TREND_Y1, "trend_6m": TREND_6M, "vol_6m": VOL_6M, "vol_1y": VOL_1Y,
                     "parts_date": DDG_PARTS_DATE,
                     "macro_w": {n: round(w, 6) for n, w in DDG_MACRO_W.items()},
                     "valuation": {"name": DDG_VAL, "now": next(s_ for n_, _, s_, _ in DRIVERS if n_ == DDG_VAL),
                                   "m6": DRIVER_M6[DDG_VAL][0], "m712": DRIVER_M712[DDG_VAL],
                                   "why_m6": DRIVER_M6[DDG_VAL][1],
                                   "y1": DRIVER_Y1[DDG_VAL][0], "y23": DRIVER_Y23[DDG_VAL],
                                   "y45": DRIVER_PATH[DDG_VAL]["5Y"],
                                   "why_y1": DRIVER_Y1[DDG_VAL][1], "why_path": DRIVER_PATH[DDG_VAL]["why"],
                                   "cape": MACRO["cape"], "cape_date": MACRO["cape_date"],
                                   "spx_fwd_pe": MACRO["spx_fwd_pe"], "spx_fwd_pe_date": MACRO["spx_fwd_pe_date"],
                                   "spx_fwd_pe_5y": MACRO["spx_fwd_pe_5y"], "spx_fwd_pe_10y": MACRO["spx_fwd_pe_10y"],
                                   "ndx_fwd_pe": MACRO["ndx_fwd_pe"], "asia_fwd_pe": MACRO["asia_fwd_pe"],
                                   "sxxp_fwd_pe": MACRO["sxxp_fwd_pe"], "cape_high": MACRO["cape_high"],
                                   "cape_median": MACRO["cape_median"], "ltcma_us_eq": MACRO["ltcma_us_eq"],
                                   "vanguard_us_10y": [MACRO["vanguard_us_10y_lo"], MACRO["vanguard_us_10y_hi"]]},
                     "parts": DDG_PARTS, "reading_of": list(DDG_READING_OF), "longrun": MACRO["vix_longrun"],
                     "bands": [{"lo": b[0], "hi": min(b[1], 5.0), "cap": b[2], "action": b[3]}
                               for b in DDG_BANDS], "band_rule_date": DDG_RULE_WIDE_DATE,
                     "hold": list(DDG_HOLD), "step_w": DDG_STEP_W, "rescale_date": DDG_RESCALE_DATE,
                     "hold_v105": list(DDG_HOLD_V105), "step_w_v105": DDG_STEP_W_V105,
                     "reach": DDG_REACH,
                     "band": {"lo": DDG_BAND[0], "hi": min(DDG_BAND[1], 5.0), "cap": DDG_BAND[2],
                              "action": DDG_BAND[3]},
                     "guards": DDG_GUARDS, "recommended_cap": DDG_RECOMMENDED,
                     "blocked_by": DDG_BLOCKED_BY, "reviews": DDG_REVIEWS,
                     "alt": {f"{c:.0f}": v for c, v in ddg_alt().items()}},
        "universe": {"limits": {"max_funds": UNIV_MAX_FUNDS, "max_w": round(UNIV_MAX_W * 100),
                           "min_cash": round(UNIV_MIN_CASH * 100), "n_funds": len(UNIV_IDS),
                           "removed_date": MACRO["pd_limits_removed_date"]},
                "n_total": UNIV_N_TOTAL,
                "n_list": len(UNIV_IDS) + len(MACRO["list22_held_out"]),
                "held_out": [{"short": a, "why": b} for a, b in MACRO["list22_held_out"]],
                "tie_pp": PIN_TIE_PP, "frontier": UNIV_FRONTIER,
                "best_ratio": {"weights": UNIV_BEST_RATIO[1]["weights"], **UNIV_BEST_RATIO[1]},
                "what_if": WHAT_IF_UNIV},
        "portfolio_b": {"weights": [round(x * 100) for x in PB_W], "ids": UNIV_IDS, "income": port_income(PB_W),
                        "column": "net_macro", "band_n": PB_BAND_N,
                        "n_feasible": UNIV_N_FEAS["b"],
                        "shorts": [f["short"] for f in UNIV[1]],
                        "funds": F_ADD, "macro": PB, "base": PB_BASE, "ten": PB_10,
                        "scenarios": run_scenarios(PB_W, "net_macro", UNIV),
                        "corr": CORR_U, "corr_note": CORR_U_NOTE,
                        # the factor model behind every pair outside the typed block, so the
                        # audit rebuilds those pairs rather than reading them
                        "factors": {"names": list(FACTORS), "loadings": FACTOR_LOADINGS,
                                    "fx_corr": FX_CORR, "fx_vol": FX_VOL, "typed_block": 5},
                        "dd_cap": round(DD_CAP, 2),
                        "in_budget": abs(PB["maxdd"]) <= DD_CAP + 1e-9
                                     and abs(port_dd(PB_W, "net_macro", UNIV)) <= DD_CAP + 1e-9,
                        "review": {k[10:]: MACRO[k] for k in MACRO if k.startswith("pd_review_")}},
        # PORTFOLIO C (re-set v125, owner 2026-11-23): the income portfolio - two to five of the four
        # income-paying funds and Peso Money Market, no main fund, no cap, by the one rule on the
        # 1/3/5/10-year view; each fund's payout record beside it.
        "portfolio_c": {"weights": [round(x * 100) for x in PC_W], "ids": UNIV_IDS, "income": port_income(PC_W),
                        "macro": PC, "base": PC_BASE, "ten": PC_10, "column": "net_macro",
                        "funds": list(C_FUNDS), "payout": C_PAYOUT, "held_out_income": C_HELD_OUT_INCOME, "rule_date": C_RULE_DATE,
                        "n_funds": PC_N, "min_funds": C_MIN_FUNDS, "max_funds": C_MAX_FUNDS, "by_count": C_BY_COUNT,
                        # v131: the owner's age rule - stocks at most (110 - age)% - with C's own stock share
                        "age": OWNER_AGE, "age_rule": C_AGE_RULE, "equity_cap": C_EQUITY_CAP, "cap_next_date": C_CAP_NEXT_DATE,
                        "stock_pct": c_stock_pct([round(x * 100) for x in PC_W]),
                        "band_n": PC_BAND_N, "n_feasible": UNIV_N_FEAS["c"], "n_total": UNIV_N_C,
                        "scenarios": run_scenarios(PC_W, "net_macro", UNIV),
                        "dd_cap": round(DD_CAP, 2),
                        "in_budget": abs(PC["maxdd"]) <= DD_CAP + 1e-9
                                     and abs(port_dd(PC_W, "net_macro", UNIV)) <= DD_CAP + 1e-9},
        # v126: what each of the eleven funds pays, for the income each portfolio shows
        "fund_payout": FUND_PAYOUT, "payout_ttm_date": PAYOUT_TTM_DATE,
        "payout_prior_label": PAYOUT_PRIOR_LABEL,                       # v129 (v127's fund_1y retired)
        "payout_fwd_basis": PAYOUT_FWD_BASIS,                           # v130
        "sources": [{"org": o, "what": w, "url": u} for o, w, u in SOURCES],
    }

def report():
    p = payload()
    L = []
    A = L.append
    A(f"ATRAM PORTFOLIO ENGINE - audit report  (as of {AS_OF})")
    A("=" * 78)
    A("\n[1] VOLATILITY TERM STRUCTURE (forward-variance integration of the VIX complex)")
    A(f"    spot VIX {MACRO['vix_spot']}  |  front fut ({MACRO['vix_futs'][0][0]}) {MACRO['vix_fut_sep']}  |  "
      f"Dec fut {MACRO['vix_fut_dec']}  |  long-run anchor {MACRO['vix_longrun']}")
    A(f"    {'H':<5}{'implied':>10}{'forward':>10}{'realised':>10}{'1sd move':>11}{'2sd move':>11}")
    for v in p["vol_ts"]:
        A(f"    {v['label']:<5}{v['implied']:>9.2f}%{v['forward']:>9.2f}%{v['realised']:>9.2f}%"
          f"{v['move_1sd']:>10.2f}%{v['move_2sd']:>10.2f}%")
    A(f"    forward-vol blend {p['vol_channel']['blend']}  (context and the drawdown model; no return tilt from v107)")
    A("\n[2] REGIONAL MACRO-DRIVER RANKING (1-5, neutral 3.0)")
    A(f"    {'region':<14}" + "".join(f"{h:>6}" for h in HZ_KEYS) + f"{'blend':>8}")
    for k, v in sorted(p["regions"].items(), key=lambda t: -t[1]["blend"]):
        A(f"    {k:<14}" + "".join(f"{v[h]:>6}" for h in HZ_KEYS) + f"{v['blend']:>8}")
    tr = p["trend"]
    A(f"\n[2b] MARKET TREND (to {tr['end']}; z vs long-run drift and vol; view = 3 + mom share x z(1Y) "
      f"- rev share x {TREND_REVERSAL} z(3Y,5Y): " + ", ".join(f"{h} {TREND_W[h]['mom']}/{TREND_W[h]['rev']}"
                                                             for h in HZ_KEYS) + ")")
    A(f"    {'sleeve':<10}{'1Y':>8}{'3Y pa':>8}{'5Y pa':>8}   {'z 1Y/3Y/5Y':<18}{'z rev':>6}"
      + "".join(f"{h:>7}" for h in TREND_VIEWS) + f"{'blend':>7}{'tilt':>7}")
    for k, v in tr["sleeves"].items():
        A(f"    {k:<10}{v['ret']['1Y']:>7.2f}%{v['ret']['3Y']:>7.2f}%{v['ret']['5Y']:>7.2f}%   "
          f"{'/'.join(f'{v[chr(122)][h]:+.2f}' for h in ('1Y', '3Y', '5Y')):<18}"
          f"{v['z_rev']:>+6.2f}" + "".join(f"{v['score'][h]:>7.2f}" for h in TREND_VIEWS)
          + f"{v['blend']:>7.2f}{v['tilt']:>+7.2f}")
    A("\n[3] BROAD MACRO GAUGE (drivers scored 1-5, 3 neutral)")
    for d in p["drivers"]:
        A(f"    {d['name']:<30} w={d['weight']:.2f}  score={d['score']:.2f} / 5")
    A(f"    {'HEADLINE GAUGE':<30}            {p['gauge']} / 5"
      f"   (neutral {p['gauge_neutral']})")
    A(f"    {'driver path (1-5)':<30}" + "".join(f"{h:>6}" for h in HZ_KEYS) + f"{'blend':>8}")
    for d in p["drivers"]:
        A(f"    {d['name']:<30}" + "".join(f"{d['path'][h]:>6g}" for h in HZ_KEYS) + f"{d['blend']:>8}")
    A(f"    {'GAUGE (1-5)':<30}" + "".join(f"{p['gauge_path'][h]:>6}" for h in HZ_KEYS)
      + f"{p['gauge_blend']:>8}")
    A(f"    rates scale {p['driver_tilt_cal']['rates_scale']:.4f} (Monetary {MON_BLEND} blended), "
      f"energy scale {p['driver_tilt_cal']['energy_scale']:.4f} (Geopolitics {GEO_BLEND} blended)")
    A(f"\n[4] FUNDS - net {HZ_LABEL} CAGR after ALL fees, and expected max drawdown")
    A(f"    {'fund':<22}{'fee':>7}{'gross':>8}{'base':>8}{'tilt':>7}{'macro':>8}"
      f"{'vol':>8}{'DD base':>9}{'DD macro':>10}")
    for f in p["funds"] + p["portfolio_b"]["funds"]:
        A(f"    {f['short']:<22}{f['fee_total']:>6.2f}%{f['gross_php']:>7.2f}%"
          f"{f['net_base']:>7.2f}%{f['tilt_total']:>+7.2f}{f['net_macro']:>7.2f}%"
          f"{f['vol']:>7.2f}%{f['dd_base']:>8.1f}%{f['dd_macro']:>9.1f}%")
    A(f"\n[5] PORTFOLIOS   (order: {' / '.join(p['portfolio_b']['shorts'])})")
    b, o = p["baseline"], p["portfolio_b"]
    A(f"    BASELINE  weights {b['weights']}   (the budget's reference, four original funds; off the page)")
    A(f"      strategic view : CAGR {b['base']['cagr']}%  vol {b['base']['vol']}%  "
      f"maxDD {b['base']['maxdd']}%  ret/DD {b['base']['ret_per_dd']}")
    A(f"      macro view     : CAGR {b['under_macro']['cagr']}%  vol {b['under_macro']['vol']}%  "
      f"maxDD {b['under_macro']['maxdd']}%  ret/DD {b['under_macro']['ret_per_dd']}")
    A(f"    DD budget {o['dd_cap']}% (the band's step from the owner's {DD_BUDGET_OWNER:.0f}% base of {DD_BUDGET_OWNER_DATE}); the derivation it replaced "
      f"|{b['under_macro']['maxdd']}| - {DD_BUDGET_IMPROVEMENT} = {round(DD_CAP_DERIVED, 2)}%; "
      f"budget gauge {DDG_VALUE} -> {DDG_BAND[3]}, recommended {DDG_RECOMMENDED:.0f}%; "
      f"rule: best CAGR in budget, then lowest DD within {p['universe']['tie_pp']:.2f}pp; "
      f"{p['universe']['n_total']} mixes under the limits")
    for lab, key, rule in (("PORTFOLIO A", "portfolio_a", "the 10-year view"), ("PORTFOLIO B", "portfolio_b", "the 1/3/5/10-year view"),
                           ("PORTFOLIO C", "portfolio_c", "the 1/3/5/10-year view, two to five of the income-paying funds and the money market")):
        pq = p[key]
        A(f"    {lab} weights {pq['weights']}   (the rule on {rule}; {pq['n_feasible']} feasible, {pq['band_n']} in band)")
        if "ten" in pq:
            A(f"      10-year view   : CAGR {pq['ten']['cagr']}%  vol {pq['ten']['vol']}%  "
              f"maxDD {pq['ten']['maxdd']}%  ret/DD {pq['ten']['ret_per_dd']}")
        A(f"      macro view     : CAGR {pq['macro']['cagr']}%  vol {pq['macro']['vol']}%  "
          f"maxDD {pq['macro']['maxdd']}%  ret/DD {pq['macro']['ret_per_dd']}")
        A(f"      strategic view : CAGR {pq['base']['cagr']}%  vol {pq['base']['vol']}%  "
          f"maxDD {pq['base']['maxdd']}%  ret/DD {pq['base']['ret_per_dd']}")
    for k, v in p["universe"]["what_if"].items():
        A(f"    what-if {k:<17}: B {v['b']['weights']} {v['b']['cagr']}%   "
          f"A {v['a']['cagr']}% / {v['a']['maxdd']}%")
    br = p["universe"]["best_ratio"]
    A(f"    best pure ret/DD  : {br['weights']}  CAGR {br['cagr']}%  "
      f"maxDD {br['maxdd']}%  ratio {br['ret_per_dd']}")
    A("\n[6] SCENARIOS (Portfolio B)")
    for s in o["scenarios"]:
        A(f"    {s['name']:<24} CAGR {s['cagr']:>6.2f}%   vol {s['vol']:>5.2f}%   maxDD {s['maxdd']:>6.1f}%")
    A("\n[7] SANITY CHECKS")
    checks = []
    checks.append(("the budget's reference holds the four original funds on the 5% grid, summing to 100",
                   sum(b["weights"]) == 100 and len(b["weights"]) == 4
                   and all(x > 0 and x % 5 == 0 for x in b["weights"])))
    # NOTE: horizon vol is NOT necessarily monotone in T. It converges toward the
    # long-run anchor, and when the last liquid future sits ABOVE that anchor the
    # 1Y window can average above the 5Y window. The correct invariant is
    # convergence, not monotonicity. (Bug found 2026-09-02: the old monotone
    # assertion failed the moment spot VIX rose to 16.44, on data that was right.)
    anchor = MACRO["vix_longrun"]
    checks.append(("horizon vol converges toward the long-run anchor",
                   abs(p["vol_ts"][-1]["implied"] - anchor)
                   <= abs(p["vol_ts"][0]["implied"] - anchor) + 1e-9))
    checks.append(("every horizon vol is in a sane 10-40% band",
                   all(10 <= v["implied"] <= 40 for v in p["vol_ts"])))
    checks.append(("headline gauge within 1-5", 1 <= p["gauge"] <= 5))
    checks.append(("the headline gauge is the weighted driver scores, exact and half-up",
                   p["gauge"] == wavg2((d["weight"], d["score"]) for d in p["drivers"])))
    # v119: the drivers are scored on 1-5 natively; nothing about them is published on 1-10.
    checks.append(("no driver figure is published on the retired 1-10 scale (v119)",
                   not any(k.endswith("_10") or k in ("path_5", "blend_5") for d in p["drivers"] for k in d)
                   and not any(k.endswith("_10") for k in p if k.startswith("gauge"))
                   and "neutral_10" not in p["driver_tilt_cal"]
                   and p["driver_scale"] == {"min": 1, "max": 5, "neutral": NEUTRAL_5}))
    # The 1-5 neutral appears in three payload fields (gauge_neutral,
    # driver_scale.neutral, and implicitly the regional NEUTRAL). Three copies of
    # one constant is a drift risk with no upside, so tie them together rather
    # than trusting them to stay equal. (Audit 2026-09-09.)
    checks.append(("every published 1-5 neutral is the same number",
                   p["driver_scale"]["neutral"] == p["gauge_neutral"] == NEUTRAL_5))
    checks.append(("the drivers' neutral, the tilts' neutral and the gauge's are the 1-5 neutral",
                   DRIVER_NEUTRAL == p["driver_tilt_cal"]["neutral"] == p["gauge_neutral"] == NEUTRAL_5))
    # Prose-vs-payload regression guards. These are TARGETED, not general
    # contradiction detection: they encode the two specific ways the scenario
    # descriptions drifted from the macro block. On 2026-09-09 the "Hawkish
    # repricing" row still said two hikes were priced, three days after the
    # monetary-policy driver on the same page was corrected to one.
    _prose = " ".join(x["desc"] for x in
                      p["portfolio_b"]["scenarios"] + p["baseline"]["scenarios"])
    checks.append(("no scenario asserts a hike count the macro block does not price",
                   "two hikes are priced" not in _prose
                   and "two hikes priced" not in _prose))
    checks.append(("the Brent anchor quoted in scenario prose matches the input",
                   f"${MACRO['brent']:.0f}" in _prose))
    # The September hike odds. This must test HAND-WRITTEN prose: the scenario rows
    # now interpolate the input directly, so checking them proved nothing - the
    # 2026-09-11 bite test passed with the input reverted to 58, because the prose
    # had moved with it. A bare presence test is no better, because the notes also
    # carry the figure's own history ("up from 58% a week ago"), which would satisfy
    # a presence check with a stale number. So this reads the FedWatch sentence in
    # the monetary-policy driver note - the one place the live figure is asserted -
    # and requires the first percentage in it to be the input.
    # Tracks the NEXT decision, not one that has happened. The field this read was
    # renamed on 2026-09-17 when the September meeting decided: an input called
    # "September odds" surviving past the September meeting would describe the past
    # as though it were still pending.
    _odds = MACRO["fed_hike_odds_dec"]   # the next meeting since 28 Oct (October decided)
    _mon = next(d[3] for d in DRIVERS if d[0].startswith("Monetary"))
    _m = re.search(r"FedWatch[^.]*?(\d+(?:\.\d+)?)%", _mon)
    checks.append(("the live hike odds asserted in the monetary note match the input",
                   _m is not None and abs(float(_m.group(1)) - _odds) < 0.05))

    # GENERAL prose-vs-input guard, replacing what used to be one-off string
    # checks. A handful of inputs get quoted by name all over the notes; when one
    # moves, every note that quotes it has to move too. On 2026-09-10 Brent was
    # being quoted three different ways on one page - "$95" in the growth driver
    # against an input of $96.28, and "+40% y/y" in the US and Europe notes while
    # the geopolitics driver on the same page said the y/y had "WIDENED to +47.0%
    # from +40.3% a week ago". Two notes carried the superseded number and the
    # page contradicted itself. This scans every note for the named quantities
    # and requires each quote to round to the input it names.
    # Scope: prose that describes the CURRENT market. Scenario descriptions are
    # excluded by construction - "Brent to $130+ from $96" is a counterfactual,
    # not a quote of the input, and the scenario rows keep their own anchor check
    # above. Scoping this correctly is the point: loosening the tolerance until
    # $130 passed would have made the guard useless for its actual job.
    # Catalyst text is on the page and carries the same quotes, so it is scanned
    # with the rest. It was outside this join until 2026-09-19, which is why the
    # catalyst note kept its own private copy of the stale "$109" for nine days.
    # v110: the year-1 readings' reasons are prose the page prints too (Budget and Macro tabs); until v110
    # the oil-quote checks below never read them.
    _notes_all = ([d[3] for d in DRIVERS] + [r["why"] for r in REGIONS.values()]
                  + [r["y1_why"] for r in REGIONS.values()] + [v[1] for v in DRIVER_Y1.values()]
                  + [f["gross_note"] for f in FUNDS] + [f["fee_note"] for f in FUNDS]
                  + [c[2] for c in CATALYSTS] + [p[1] for p in POSTPONED])
    _all_prose = " ".join(_notes_all)
    # A quoted Brent figure must match SOME published Brent input, not only spot:
    # the notes legitimately cite the dated session high ($108 on 10 Sep) beside
    # the current level ($105.82). Requiring every quote to equal spot would have
    # forced the true statement out of the prose to satisfy the check - the same
    # scoping mistake the scenario counterfactual exposed on 2026-09-10.
    _brent_ok = [MACRO["brent"], MACRO["brent_high"], MACRO["brent_prev"],
                 MACRO["brent_closure"], MACRO["brent_session_high"],
                 # the dated forward curve the 5-year readings cite (2026-10-27)
                 MACRO["brent_dec2029"], MACRO["brent_dec2030"], MACRO["brent_front_15oct"],
                 MACRO["brent_dec2027_lo"], MACRO["brent_dec2027_hi"],
                 # the EIA's 2027 average, this month's and last month's (v110: a forecast, not a price)
                 MACRO["eia_brent_2027"], MACRO["eia_brent_2027_prev"]]
    _quoted = [
        (r"Brent[^.]{0,20}?\$(\d+(?:\.\d+)?)", _brent_ok, 1.0, "Brent level"),
        (r"Brent \+(\d+(?:\.\d+)?)%", [MACRO["brent_yoy"]], 1.0, "Brent y/y"),
    ]
    # v98: A DATED EARLIER SETTLE IS A PUBLISHED INPUT TOO. The list above knows the latest settle and
    # the one before it, so "Brent settled at $98.32 on 6 Nov" passed only while 6 Nov was one of
    # those two, and failed the day the series moved two sessions on. A quote that equals a settle in
    # the series to the cent is accepted (its date is the dated-quote check's business); the $1
    # tolerance stays for the rounded quotes of the named levels only.
    _bh_exact = [v for _, v in MACRO["brent_history"]] + list(MACRO["brent_roll_priors"].values())
    for pat, wants, tol, lab in _quoted:
        found = [float(x) for x in re.findall(pat, _all_prose)]
        checks.append((f"every {lab} quoted in prose matches a published input",
                       bool(found) and all(any(abs(v - w) <= tol for w in wants)
                                           or (lab == "Brent level" and any(abs(v - h) < 0.005 for h in _bh_exact))
                                           for v in found)))

    # ...but "matches SOME published input" is too weak on its own, and it stayed
    # too weak for nine days. Three notes said "Brent at $109 works directly
    # against" in the present tense while spot was $103.87; $109 is within
    # tolerance of the dated four-month HIGH, so the check above passed every day
    # the sentence was wrong. A quote only earns the dated inputs by being dated.
    # Sentences carrying a date, or the "$130" closure counterfactual, may cite a
    # dated or hypothetical level; an undated present-tense quote must be spot.
    # A DATE here means a day pinned to a month ("15 Sep", "2 September"), not a
    # bare year: the first version of this check accepted any 19xx/20xx token, so
    # "BSP's own 2027 forecast is 5.4% - and Brent at $109" read as dated and the
    # injected staleness passed. A forecast year does not date a price.
    _DATED = re.compile(r"\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
                        r"[a-z]*\b", re.I)
    # Dateness attaches to the QUOTE, not the sentence. The first version tested
    # whole sentences, so one sentence holding both a current level and a dated
    # high ("$104 oil ... the $108.75 peak of 15 Sep") exempted BOTH - and a
    # re-injected stale $106 passed. A date earns only the quote it sits beside.
    # Not only quotes that say "Brent", either: the earnings note said "$106 oil"
    # with no benchmark named, under a pattern that required the word.
    _OILQ = re.compile(r"Brent[^.;]{0,20}?\$(\d+(?:\.\d+)?)"
                       r"|\$(\d{2,3}(?:\.\d+)?)(?= oil\b)"
                       r"|oil (?:price )?(?:at|near|around) \$(\d{2,3}(?:\.\d+)?)")
    _DATE_WINDOW = 45     # chars either side of the quote a date may sit in
    _undated = []
    for _q in _OILQ.finditer(_all_prose):
        _v = float(next(g for g in _q.groups() if g))
        if abs(_v - MACRO["brent_closure"]) <= 1.0:
            continue              # the full-closure counterfactual, not a quote
        if any(abs(_v - MACRO[k]) < 0.005 for k in ("eia_brent_2027", "eia_brent_2027_prev")):
            continue              # the EIA's 2027 forecasts, to the cent: a forecast, not a price (v110)
        _ctx = _all_prose[max(0, _q.start() - _DATE_WINDOW):_q.end() + _DATE_WINDOW]
        if _DATED.search(_ctx):
            continue              # dated quotes may cite a dated input
        _undated.append(_v)
    checks.append(("every UNDATED crude level in prose is the current spot",
                   all(abs(v - MACRO["brent"]) <= 1.0 for v in _undated)))

    # Look-through freshness and ordering. The JEPQ table sat on the 30 June fact
    # sheet until 2026-09-13 - 73 days stale - by which point Tesla had left the top
    # ten and Broadcom had entered, and six of the ten weights had moved. The
    # existing check only asked whether the weights summed to a plausible 30-60%,
    # which a stale-but-coherent table passes. Fund fact sheets are monthly, so 60
    # days allows one publication lag and no more.
    def _lt_date(t):
        """Normalise a YYYY / YYYY-MM / YYYY-MM-DD as-of to the end of its period."""
        parts = t.split("-")
        if len(parts) == 3:
            return _dt.date.fromisoformat(t)
        if len(parts) == 2:
            y, m = int(parts[0]), int(parts[1])
            ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
            return _dt.date(ny, nm, 1) - _dt.timedelta(days=1)
        return _dt.date(int(parts[0]), 12, 31)

    _LT_MAX_AGE_D = 60
    _asof_d = _dt.date.fromisoformat(REVIEW_DATE)
    for _k, _v in LOOKTHROUGH.items():
        if not _v.get("as_of"):
            continue
        _age = (_asof_d - _lt_date(_v["as_of"])).days
        # Labelled with the date it is measured against and the age (v86): it read "of the
        # as-of date" while measuring to the review date, and printed no age, so three
        # tables a day from expiry passed v85 silently and failed the next morning.
        checks.append((f"{_k} look-through is within {_LT_MAX_AGE_D} days of the review "
                       f"({_age}d, {_LT_MAX_AGE_D - _age}d left)",
                       0 <= _age <= _LT_MAX_AGE_D))
    # Weight-ranked kinds only. A yield curve is ordered by TENOR, and the money
    # market rows (5.138 / 5.517 / 5.717) ascend correctly - the first version of
    # this check called that a defect.
    checks.append(("weight-ranked look-through rows descend",
                   all(all(v["rows"][i][1] >= v["rows"][i + 1][1]
                           for i in range(len(v["rows"]) - 1))
                       for v in LOOKTHROUGH.values()
                       if v.get("rows") and v["kind"] in ("stocks", "sectors"))))

    # The covered-call vol factor must be the published ratio, not a typed constant.
    _q = next(f for f in FUNDS if f["id"] == "ATRQIAP")
    checks.append(("the covered-call vol factor is the published JEPQ/NDX ratio",
                   abs(_q["vol_beta"] / NDX_SP_BETA - JEPQ_VOL / NDX_VOL) < 1e-9))
    checks.append(("the published JEPQ vol is below the index it is written on",
                   JEPQ_VOL < NDX_VOL and 0.5 < JEPQ_VOL / NDX_VOL < 0.85))

    # The Hormuz disruption must be stated on the measure that reaches this
    # portfolio. Until 2026-09-12 the page published a vessel-count drop
    # (6 of ~85) as "a ~93% shutdown", which describes a supply collapse that the
    # model's own Brent input contradicts: Goldman puts Gulf flows at ~2/3 of
    # pre-war. These assert the volume measure is published, that it is the one
    # quoted, and that the vessel counts are published as the disputed range they
    # are rather than as a single settled number.
    _geo_note = next(d[3] for d in DRIVERS if d[0].startswith("Geopolitics"))
    # ON THE NEWEST VOLUME READING (2026-10-15). This tested for Goldman's 28 Aug
    # 15.5 mb/d, so the note had to keep quoting a seven-week-old figure to pass -
    # a check pinning stale prose in place. It now reads the latest dated measure.
    _flow_loss = MACRO["hormuz_crude_kpler_below_pct"] / 100
    checks.append(("Hormuz is quoted on oil volume, not vessel count alone",
                   "mb/d" in _geo_note and str(MACRO["hormuz_crude_kpler"]) in _geo_note))
    # v144: the vessel-count range check (PortWatch, Lloyd's, the US claim) RETIRED with Lloyd's and the US claim.
    # NOT a string check on "93% shutdown": the note now quotes that phrase in order
    # to correct it, and a literal search cannot tell an assertion from a retraction -
    # the same trap as the $130 counterfactual on 2026-09-10. What is actually
    # required is that both measures are published, so a reader can see how far apart
    # they are, and that the two disagree by enough to be worth stating.
    # REVISED 2026-10-21: this asserted a 20-50% volume loss - a FACT about the inputs
    # written as an invariant (runbook 74). Kpler's week to 18 Oct put the loss at 18%
    # and the check failed on a true input. What it exists to require is that both
    # measures are published as fractions of their own baselines, and quoted.
    _vessel_loss = 1 - MACRO["hormuz_transits"] / MACRO["hormuz_baseline"]
    checks.append(("both the vessel-count and volume measures are published",
                   0 < _flow_loss < 1 and 0 < _vessel_loss < 1
                   and MACRO["hormuz_crude_kpler_below_pct"] == 100 - MACRO["hormuz_kpler_pct_of_prewar"]
                   and f"{100 - MACRO['hormuz_crude_kpler_below_pct']}% of pre-war" in _geo_note))
    checks.append(("the two Hormuz measures are far enough apart to require both",
                   _vessel_loss - _flow_loss > 0.3))
    checks.append(("the Gulf flow baseline is the source's own, not a borrowed one",
                   abs(MACRO["hormuz_flow_now"] + MACRO["hormuz_flow_gap"]
                       - MACRO["hormuz_flow_prewar"]) < 1e-9
                   and 0.64 < MACRO["hormuz_flow_now"] / MACRO["hormuz_flow_prewar"] < 0.70))
    checks.append(("the flows trough is below the current reading",
                   MACRO["hormuz_flow_trough"] < MACRO["hormuz_flow_now"]
                   < MACRO["hormuz_flow_prewar"]))

    # A driver cannot sit at the floor of its scale while the page models a state
    # strictly worse than the one it describes. On 2026-09-11 geopolitics & energy was
    # scored 1.0 - "no room left to worsen" - beside a Hormuz row modelling full
    # closure and Brent above $130 against a settle of $104.61. Both cannot be true.
    _geo = next(d for d in DRIVERS if d[0].startswith("Geopolitics"))
    checks.append(("no driver sits at the scale floor while a worse state is modelled",
                   _geo[2] > 1.0 and MACRO["brent_closure"] > MACRO["brent"]))

    # ---- the volatility time axis ------------------------------------------
    # Every maturity on the strip must reproduce from the contract settlement
    # rule and the quote date. Until 2026-09-10 they were four typed constants
    # that backed out to an implied base date of Sunday 6 September - neither the
    # quote date nor AS_OF - and nothing was checking them.
    # THE TWO HEADLINE DATES THEMSELVES. Neither was checked: AS_OF is the last
    # completed trading session, so it cannot land on a weekend, and REVIEW_DATE is
    # when a human worked through the page, so it cannot precede the data it was
    # reviewing. The weekday used to be typed in a comment beside REVIEW_DATE and
    # said "Saturday" on a Sunday - a second copy of a date that nobody maintains.
    _asof = _dt.date.fromisoformat(AS_OF)
    _revd = _dt.date.fromisoformat(REVIEW_DATE)
    checks.append((f"the as-of date is a trading weekday ({_asof:%A})",
                   _asof.weekday() < 5))

    # A PROBABILITY FOR A MEETING THAT HAS HAPPENED must be quoted with the meeting
    # it belongs to. "the hike is 92.0% priced" read as pending for five days after
    # the hike was delivered, because the input was correctly kept "for the record"
    # and the sentence reading it was not updated. Renaming a field is half the fix;
    # the prose that reads it is the other half (runbook 20).
    # This is a narrow guard, and says so: it fires only where the VALUE is quoted.
    # It cannot police tense in general, and pretending otherwise would be the
    # "right words are present" check this project has been caught writing before.
    RESOLVED_ODDS = [("fed_hike_odds_sep_final", "fed_hike_odds_sep_date")]
    for _vk, _dk in RESOLVED_ODDS:
        _d = _dt.date.fromisoformat(MACRO[_dk])
        checks.append((f"{_vk} describes a meeting that has actually happened",
                       _d <= _asof))
        _needle = f"{MACRO[_vk]:.1f}%"
        _day = f"{_d.day} {_d:%b}"
        _hits = [s for s in re.split(r"(?<=[.;])\s+", _all_prose) if _needle in s]
        checks.append((f"every sentence quoting {_needle} names its meeting date "
                       f"({_day})",
                       all(_day in s or f"{_d.day} {_d:%B}" in s for s in _hits)))

    # The target-fund level is the SAME exposure with the feeder's fee added back,
    # and its drawdown comes out of the same formula - nothing else may differ.
    checks.append(("every target fund's forecast is its feeder's plus the feeder fee, "
                   "and its drawdown reproduces from the same k and vol",
                   all(f2["target_net_macro"] is None if f2["id"] == "ATRPHMM" else
                       abs(f2["target_net_macro"] - f2["net_macro"] - f2["fee_feeder"]) < 0.0051
                       and f2["target_dd_macro"] >= f2["dd_macro"]   # the fee deepens the feeder's
                       and abs(-(f2["dd_k"] * f2["vol"] - DD_MU * f2["target_net_macro"])
                               * DD_HORIZON_SCALAR - f2["target_dd_macro"]) < 0.08
                       for f2 in F)))
    # Every summary number must be stated in the full note it abbreviates.
    _NUMRE = re.compile(r"\d+(?:\.\d+)?")
    _full = {**{d[0]: d[3] for d in DRIVERS}, **{k: v["why"] for k, v in REGIONS.items()}}
    _own = {d[0]: (f"{d[2]}", f"{d[2]:.2f}", f"{d[2]:.1f}") for d in DRIVERS}   # a driver's own score
    _drift = [(k, n) for k, t in SUMMARY.items() for n in _NUMRE.findall(t)
              if not re.fullmatch(r"(19|20)\d\d", n) and n not in _full[k]
              and n not in _own.get(k, ())]
    checks.append((f"every summary's figures are stated in its full note ({_drift or 'all'})",
                   not _drift and set(SUMMARY) == set(_full)))
    # NO UNFORMATTED PLACEHOLDER (v95): splitting an f-string across two literals dropped the second
    # one's f, and the monetary note printed "{_dday('ust_10y_peak_date')}" - no check saw it.
    _brace_txt = (_notes_all + list(SUMMARY.values()) + [c[1] for c in CATALYSTS]
                  + [t for _, t in TARGET_CHECKS.values()] + [r["why"] for r in REGIONS.values()]
                  + [x[1] for x in SCENARIOS] + [p.get("why", "") if isinstance(p, dict) else str(p) for p in DRIVER_PATH.values()])
    _braces = [m.group(0) for t in _brace_txt for m in re.finditer(r"\{[^{}]{1,80}\}", t)]
    checks.append((f"no published text carries an unformatted placeholder ({_braces[:2] or 'none'})", not _braces))
    # THE VERB IS THIS REVIEW'S MOVE (v95): HELD, RAISED or CUT, read against DRIVER_PREV.
    def _verb(t):
        m = re.match(r"(HELD|RAISED|CUT)\b", t.upper())
        return m.group(1) if m else None
    _vwant = {n: ("HELD" if sc == DRIVER_PREV[1][n] else "RAISED" if sc > DRIVER_PREV[1][n] else "CUT")
              for n, _, sc, _ in DRIVERS if n in DRIVER_PREV[1]}
    _vbad = [n for n, _, _, t in DRIVERS if n in _vwant and (_verb(t) != _vwant[n] or _verb(SUMMARY[n]) != _vwant[n])]
    checks.append((f"each driver's note and summary open with the move its score made since {DRIVER_PREV[0]} "
                   f"({_vbad or 'all agree'})",
                   set(DRIVER_PREV[1]) == {d[0] for d in DRIVERS} and not _vbad))
    # PH T-BILLS: each tenor's reported move reproduces from the previous auction,
    # and the auction is no older than two weekly cycles at review.
    _tb = [MACRO["ph_tbill_91"], MACRO["ph_tbill_182"], MACRO["ph_tbill_364"]]
    # v140: THE RELEASE CLOCK. The euro area's September HICP (3.8%) stood as "the euro area is at" for two months: October's
    # 4.0% was never carried and November's flash was missed. Each monthly series' newest month carried must end no more
    # than RELEASE_CLOCK_D days before the review - every one of these publishes within about five weeks of its month.
    _MON3 = "jan feb mar apr may jun jul aug sep oct nov dec".split()
    _rev = _dt.date.fromisoformat(REVIEW_DATE)
    def _newest_month_end(fam):
        ms = [_MON3.index(m.group(1)) + 1 for k in MACRO
              for m in [re.match(rf"^{fam}_({'|'.join(_MON3)})(?:_|$)", k)] if m]
        if not ms:
            return None
        mo = max(ms, key=lambda x: (x <= _rev.month, x))     # a month after the review's is last year's
        yr = _rev.year if mo <= _rev.month else _rev.year - 1
        return _dt.date(yr + (mo == 12), mo % 12 + 1, 1) - _dt.timedelta(days=1)
    _rc_late = [(f, str(_newest_month_end(f))) for f in RELEASE_CLOCK_FAMILIES
                if not _newest_month_end(f) or (_rev - _newest_month_end(f)).days > RELEASE_CLOCK_D]
    checks.append((f"every monthly series carries a month released within {RELEASE_CLOCK_D} days of its end "
                   f"({len(RELEASE_CLOCK_FAMILIES)} series; {_rc_late or 'none late'})", not _rc_late))
    checks.append(("every T-bill tenor's reported move reproduces from the prior auction",
                   all(abs((_tb[i] - MACRO["ph_tbill_prev"][i]) * 100 - MACRO["ph_tbill_chg_bp"][i])
                       <= 0.05 + 1e-9 for i in range(3))))
    _tba = (_revd - _dt.date.fromisoformat(MACRO["ph_tbill_date"])).days
    checks.append((f"the T-bill auction is within two weekly cycles ({_tba}d of "
                   f"{2 * MACRO['ph_tbill_cadence_d']}d)",
                   0 <= _tba <= 2 * MACRO["ph_tbill_cadence_d"]))
    checks.append(("the T-bill look-through is dated by its auction, not by the page",
                   LOOKTHROUGH["ATRPHMM"]["as_of"] == MACRO["ph_tbill_date"]))
    # HORMUZ COUNTS. The transit reading sat undated and went fourteen days stale.
    # PortWatch publishes weekly, so one cadence of lag is structural and two means
    # a publication was missed - the bound is derived from the cadence, not chosen.
    _hd = _dt.date.fromisoformat(MACRO["hormuz_transits_date"])
    _hc = MACRO["hormuz_transits_cadence_d"]
    checks.append(("the transit reading is not dated after the review",
                   _hd <= _revd))
    checks.append((f"the transit reading is within two publication cycles "
                   f"({MACRO['hormuz_transits_age_d']}d of {2 * _hc}d)",
                   MACRO["hormuz_transits_age_d"] <= 2 * _hc))
    # The queue is a SERIES now, for the reason the note gives: two points out of
    # three read as a drawdown that the third contradicts.
    _hqd = [d for d, _ in MACRO["hormuz_queue"]]
    checks.append(("the vessel queue is in date order with no repeats",
                   _hqd == sorted(set(_hqd)) and len(_hqd) == len(set(_hqd))))
    checks.append(("no vessel-queue reading is dated after the review",
                   all(_dt.date.fromisoformat(d) <= _revd for d in _hqd)))
    checks.append(("the queue needs 3+ points before any note calls a direction",
                   len(MACRO["hormuz_queue"]) >= 3))
    # Kpler's Yanbu loss against the model's own pre-strike throughput: a line
    # running at the targeted half should cost about half of what it carried.
    # Independent numbers that agree are worth asserting; if they stop agreeing,
    # one of them has moved and the note that reconciles them is wrong.
    _ymid = (MACRO["yanbu_loss_lo"] + MACRO["yanbu_loss_hi"]) / 2
    _half = MACRO["petroline_bypass"] * MACRO["petroline_target_pct"] / 100
    checks.append((f"Kpler's Yanbu loss is about half the pre-strike throughput "
                   f"({_ymid:.2f} vs {_half:.2f} mb/d)", abs(_ymid - _half) <= 0.5))
    # (the review-date-vs-as-of ordering is already asserted below, beside the
    # catalyst checks - not duplicated here)
    # THE IMF EDITION IS A CALENDAR, NOT AN AGE (v86). The April WEO sat here for 2.5
    # months after the July update superseded it, and July's for 17 days after October's
    # under a 120-day age bound. v85 tightened that to 105 days, which would have failed
    # in late January in a year like 2024, when the October edition was 112 days old and
    # no newer one existed. The WEO comes in January and July (updates) and April and
    # October (full reports), and each has been out by these days of its month in recent
    # years (latest seen: 30 Jan 2024, 22 Apr 2025, 29 Jul 2025, 22 Oct 2024). Once a
    # month's window has closed by the review date, that edition exists and is the one
    # carried - no false alarm in a late year, and no edition missed past its window.
    _weo_due = max(_dt.date(y, m, 1) for y in (_revd.year - 1, _revd.year)
                   for m, last in WEO_WINDOWS if _dt.date(y, m, last) <= _revd)
    _weo = _dt.date.fromisoformat(MACRO["imf_weo_vintage"])
    checks.append((f"the IMF WEO edition carried is the newest due ({_weo:%b %Y} carried, {_weo_due:%b %Y} due)",
                   _weo_due <= _weo <= _revd))
    # A PRELIMINARY READING HAS A FINAL (v85). Michigan's final comes two weeks after its
    # first read; the notes quoted October's 46.3 for a week after the 48.0 final was out.
    # Aged to the review date (v86): a final released after the last session carried is
    # still out by the time the page is reviewed.
    # v104: and the reading carried is the NEWEST - a first read or a final every two weeks or so.
    # November's 6 Nov first read sat unread for ten days behind October's final, because this
    # check asked only whether the October reading was final.
    _um = (_revd - _dt.date.fromisoformat(MACRO["us_umich_latest_date"])).days
    checks.append(("Michigan sentiment is the final reading, or its first read is under two weeks old, and no newer edition is due",
                   (MACRO["us_umich_latest_final"] or _um < 14) and _um <= 21))
    # A US catalyst is read against the last US session carried (CATALYST_CLOCK).
    _cat_clock = lambda n: (_dt.date.fromisoformat(MACRO[CATALYST_CLOCK[n]]) if n in CATALYST_CLOCK
                            else _asof)
    checks.append(("every pending catalyst is dated after the last session of its own market carried",
                   all(_dt.date.fromisoformat(d) > _cat_clock(n) for d, n, _ in CATALYSTS)
                   and set(CATALYST_CLOCK) <= {n for _, n, _ in CATALYSTS}
                   and all(MACRO[k] <= AS_OF for k in CATALYST_CLOCK.values())))
    checks.append(("catalysts are listed in date order",
                   [d for d, _, _ in CATALYSTS] == sorted(d for d, _, _ in CATALYSTS)))

    checks.append((f"the review date is not before the market as-of date "
                   f"({_revd:%A} {REVIEW_DATE} vs {_asof:%A} {AS_OF})",
                   _revd >= _asof))
    _q = _dt.date.fromisoformat(VIX_QUOTE_DATE)
    checks.append(("the VIX quote date is a trading weekday", _q.weekday() < 5))
    # The latest observed spot may be the curve's own close (a same-day strip, as
    # from 2026-10-03) or newer; never OLDER - a curve quoted after the latest close
    # would be pricing a session the series has not recorded.
    _vl = _dt.date.fromisoformat(MACRO["vix_latest_date"])
    checks.append(("the latest VIX observation is a weekday", _vl.weekday() < 5))
    checks.append(("the latest VIX observation is not older than the curve quote",
                   _vl >= _q))
    # The spot series may legitimately lag AS_OF when a session's close cannot be
    # confirmed - on 2026-09-16 the 15 Sep print was withheld because three reported
    # figures for it were mutually inconsistent. A lag is acceptable; a SILENT lag is
    # not, so it is surfaced and bounded. More than a few sessions behind means the
    # series has quietly stopped tracking.
    _vix_lag = (_dt.date.fromisoformat(AS_OF)
                - _dt.date.fromisoformat(MACRO["vix_latest_date"])).days
    checks.append((f"the VIX series lags the as-of date by {_vix_lag} day(s)",
                   0 <= _vix_lag <= 5))
    # THE SAME BOUND, ON EVERY MARKET SERIES. Only the VIX had one. Brent, WTI and
    # the 10-year carried their dates in comments, so nothing could see them age -
    # and the 10-year's comment was WRONG for two days, saying 18 Sep over a level
    # that belongs to the 17th. A date a check cannot read is not a date.
    # Five calendar days covers a long weekend plus one withheld session; past that
    # the series has quietly stopped tracking rather than deliberately paused.
    for _lbl, _dk in (("Brent", "brent_date"), ("WTI", "wti_date"),
                      ("the 10-year", "ust_10y_date"), ("the 30-year", "ust_30y_date"),
                      ("the 2-year", "ust_2y_date"), ("equities", "equity_date"),
                      ("the peso", "usdphp_date"), ("the PSEi", "psei_date"),
                      ("the Nikkei", "nikkei_latest_date")):
        _sd = _dt.date.fromisoformat(MACRO[_dk])
        _lag = (_asof - _sd).days
        checks.append((f"{_lbl} is dated and lags the as-of date by {_lag} day(s)",
                       0 <= _lag <= 5))
    # EVERY INDEX MOVE REPRODUCES FROM ITS OWN PREVIOUS CLOSE. The chain rule, in
    # code. The percentage is published to 2dp, so the bound is half a unit of that
    # on the implied level - derived from the publication precision, not chosen.
    for _lbl, _c, _p, _pc in (("S&P", "spx_close", "spx_prev", "spx_chg_pct"),
                              ("Nasdaq", "nasdaq_close", "nasdaq_prev", "nasdaq_chg_pct"),
                              ("Dow", "dow_close", "dow_prev", "dow_chg_pct")):
        _implied = MACRO[_p] * (1 + MACRO[_pc] / 100)
        checks.append((f"the {_lbl}'s move reproduces from its own previous close "
                       f"({_implied:,.2f} vs {MACRO[_c]:,.2f})",
                       abs(_implied - MACRO[_c]) <= MACRO[_p] * 0.00005 + 0.01))
    # Oil gets the same chain - but ONLY WITHIN ONE CONTRACT. The first pass on
    # 2026-09-23 chained November WTI prints against October's final settle, found
    # a $2-5 gap and withheld a settle that was never disputed. The front month on
    # each date is derived from the exchange calendar (section 1a).
    _wti_front = front_contract(MACRO["wti_date"], cl_last_trade)
    _wti_prev_front = front_contract(MACRO["wti_prev_date"], cl_last_trade)
    checks.append((f"WTI is quoted on the front-month contract for its date ({_wti_front})",
                   MACRO["wti_contract"] == _wti_front))
    _wti_rolled = _wti_prev_front != _wti_front
    checks.append(("a WTI roll is declared exactly when the calendar says one happened",
                   _wti_rolled == (MACRO["wti_expired_contract"] == _wti_prev_front)
                   and (not _wti_rolled or cl_last_trade(
                       *map(int, MACRO["wti_expired_contract"].split("-")))
                       == _dt.date.fromisoformat(MACRO["wti_prev_date"]))))
    # Across a roll the prior is IMPLIED by the reported move (so a chain check
    # would be circular); within one contract it must be a published settle, and
    # then the move has to reproduce from it at its reported (2dp) precision.
    checks.append(("WTI's prior is implied exactly when it crosses a roll",
                   MACRO["wti_prev_implied"] == _wti_rolled))
    checks.append(("WTI's reported move reproduces from its own contract's prior",
                   _wti_rolled or abs(MACRO["wti_prev"] * (1 + MACRO["wti_chg_pct"] / 100)
                                      - MACRO["wti_settle"])
                   <= MACRO["wti_prev"] * 0.00005 + 0.01))
    # The prior's contract: the previous session's front month, or on a roll day the new
    # contract itself, whose own prior is in brent_roll_priors.
    _bfront = [MACRO["brent_prev_contract"], front_contract(MACRO["brent_date"], brent_last_trade)]
    checks.append(("on a Brent roll day the prior is the new contract's own, from the roll record",
                   MACRO["brent_prev"] == (MACRO["brent_roll_priors"].get(MACRO["brent_date"])
                                           or dict(MACRO["brent_history"])[MACRO["brent_prev_date"]])))
    checks.append((f"Brent's latest pair is one contract ({_bfront[1]}), so it can chain",
                   _bfront[0] == _bfront[1]))
    # NOT "is one of the candidates" - that passed for every candidate, the wrong
    # ones included, and was caught by its own bite test the day it was written.
    # The question is whether the REPORTED move lands on the settle from this prior,
    # at the precision the move was reported - derived from the figure itself (a
    # 0dp "fell 1%" allows half a percent, a 2dp "+3.86%" half a basis point).
    _bdp = len(repr(MACRO["brent_chg_reported"]).split(".")[1]) \
        if isinstance(MACRO["brent_chg_reported"], float) else 0
    checks.append(("Brent's reported move reproduces from its own previous settle "
                   "(or the settle is recovered)",
                   MACRO["brent_chg_reported"] is None
                   or abs(MACRO["brent_prev"] * (1 + MACRO["brent_chg_reported"] / 100)
                          - MACRO["brent"])
                   <= MACRO["brent_prev"] * 0.5 * 10 ** -_bdp / 100 + 0.01))
    # A RECOVERED settle earns its place only if EVERY next-session quote lands on
    # it - level less its own points change - to the cent; one quote is not two.
    checks.append(("every recovered Brent settle is reproduced by two or more next-session quotes",
                   all(d in dict(MACRO["brent_history"]) and len(qs) >= 2
                       and all(abs(lv - pt - dict(MACRO["brent_history"])[d]) <= 0.005 + 1e-9
                               for lv, pt in qs)
                       for d, qs in MACRO["brent_recovered"].items())))
    _bd = [d for d, _ in MACRO["brent_history"]]
    checks.append(("the Brent series is weekdays, in date order, no duplicates, "
                   "none after the as-of date",
                   _bd == sorted(set(_bd))
                   and all(_dt.date.fromisoformat(d).weekday() < 5 for d in _bd)
                   and _bd[-1] <= AS_OF))
    # A fixed year-ago base read against a moving settle stops being "year on
    # year" as the anniversary drifts. THREE DAYS since 2026-10-26 (a week before): the
    # week let a 5.4% one-day jump fall between the base and the anniversary.
    _anniv = _dt.date.fromisoformat(MACRO["brent_date"]).replace(year=_dt.date.fromisoformat(
        MACRO["brent_date"]).year - 1)
    # PAST THE BOUND IS FLAGGED, NOT FAILED QUIETLY (v93): a base more than three days off may
    # stand only while every quote of the y/y on the page names the base's own date.
    _yb_txt = f"{_dval(MACRO['brent_yr_ago_date'])} {MACRO['brent_yr_ago_date'][:4]}"
    _yoy_q = [t for t in _notes_all + list(SUMMARY.values()) if f"{MACRO['brent_yoy_1dp']:.1f}%" in t]
    _ygap = abs((_anniv - _dt.date.fromisoformat(MACRO["brent_yr_ago_date"])).days)
    checks.append((f"Brent's year-ago base is within {MACRO['brent_yr_ago_bound_d']} days of the anniversary, or every "
                   f"quote of the y/y names the base's own date ({_ygap}d)",
                   _ygap == MACRO["brent_yr_ago_gap_d"]
                   and (_ygap <= MACRO["brent_yr_ago_bound_d"]
                        or (bool(_yoy_q) and all(_yb_txt in t for t in _yoy_q)
                            and not any("of a year earlier" in t for t in _yoy_q)))))
    # A dispute record is only a record if it contains the settle that resolved it.
    for _dk, _ck in (("2026-09-21", "brent_disputed"), ("2026-09-23", "brent_disputed_23sep")):
        checks.append((f"the {_dk} Brent dispute record contains the settle that resolved it",
                       dict(MACRO["brent_history"]).get(_dk) in MACRO[_ck]))
    checks.append(("the 23 Sep 10-year dispute record contains the official close that resolved it",
                   dict(MACRO["ust_10y_history"]).get("2026-09-23") in MACRO["ust_10y_disputed_23sep"]))
    checks.append(("the 23 Sep WTI candidates are all one contract, the one that settled",
                   MACRO["wti_date"] != "2026-09-23"
                   or MACRO["wti_settle"] in MACRO["wti_disputed_23sep"]))
    # The PSEi had no chain check at all: its move was stated in a comment. Both the
    # point and the percentage move must reproduce from the published prior close,
    # at the precision each is published (2dp).
    # THE PESO CHAINS, and its prior is DATED. The last review filed Tuesday's close
    # as Wednesday's and called the 24th "a centavo weaker after a flat 23rd"; with a
    # date on the prior and the reported centavo move checked, that cannot recur
    # silently.
    checks.append(("the peso's reported move reproduces from its dated prior close",
                   MACRO["usdphp_prev_date"] < MACRO["usdphp_date"]
                   and abs((MACRO["usdphp"] - MACRO["usdphp_prev"]) - MACRO["usdphp_chg"]) < 0.0005))
    # EVERY REPORTED BRENT MOVE reproduces from the previous settle in the series,
    # on the level, at the move's own precision - the VIX rule, now for Brent.
    _bh = MACRO["brent_history"]
    _bprev = {d: v for (_, v), (d, _) in zip(_bh, _bh[1:])}
    # Across a roll the move is off the NEW contract's own prior settle. A session
    # whose front month differs from the previous session's MUST have that prior
    # recorded, and only such a session may - so a roll can neither be chained
    # through silently nor used to excuse an ordinary day's mismatch.
    _brolls = {d for (pd, _), (d, _) in zip(_bh, _bh[1:])
               if front_contract(pd, brent_last_trade) != front_contract(d, brent_last_trade)}
    checks.append(("every Brent roll in the series has its new contract's prior, and only rolls do",
                   set(MACRO["brent_roll_priors"]) == _brolls))
    _bprev.update({d: v for d, v in MACRO["brent_roll_priors"].items() if d in _bprev})
    _bcur = dict(_bh)
    def _bmove_ok(d, pct):
        _dp = 0 if isinstance(pct, int) else len(repr(pct).split(".")[1])
        return d in _bprev and (abs(_bprev[d] * (1 + pct / 100) - _bcur[d])
                                <= _bprev[d] * 0.5 * 10 ** -_dp / 100 + 0.005 + 1e-9)
    checks.append(("every reported Brent move reproduces from the previous settle in the series",
                   all(_bmove_ok(d, p) for d, p in MACRO["brent_reported_moves"].items())))
    checks.append(("every Brent move reported in cents lands on its settle to the cent, and no session has both",
                   all(d in _bprev and abs(_bprev[d] + pt - _bcur[d]) <= 0.005 + 1e-9
                       for d, pt in MACRO["brent_reported_pts"].items())
                   and not set(MACRO["brent_reported_pts"]) & set(MACRO["brent_reported_moves"])))
    checks.append(("every Brent session high is on a series date and at/above that day's settle",
                   all(d in _bcur and _bcur[d] <= h and d <= AS_OF
                       for d, h in MACRO["brent_session_highs"].items())))
    checks.append(("the latest Brent settle carries a reported move (percent or cents) or a recovery",
                   (MACRO["brent_date"] in MACRO["brent_reported_moves"]
                    or MACRO["brent_date"] in MACRO["brent_reported_pts"])
                   != (MACRO["brent_date"] in MACRO["brent_recovered"])))
    checks.append(("the KOSPI's point and percent moves reproduce from its prior close",
                   abs(MACRO["kospi_latest_prev"] + MACRO["kospi_latest_chg_pts"]
                       - MACRO["kospi_latest"]) < 0.005
                   and abs(MACRO["kospi_latest_chg_pts"] / MACRO["kospi_latest_prev"] * 100
                           - MACRO["kospi_latest_chg_pct"]) <= 0.005 + 1e-9))
    # THE POINTS CHAIN, wherever a source prints points (v78). The percent chain's bound
    # is half a unit of the published 2dp - about 3 points on the Nikkei - so it passed the
    # 27 Oct close that v76-v77 carried five hundredths low (63268.32). Points are printed
    # to the cent, so their chain is exact, and it is what catches that error:
    # 63268.32 + 685.82 is the 63954.14 one source printed for the 28th. The KOSPI, the
    # PSEi and the Dow carried points already; the S&P, the Nasdaq and the Nikkei now do.
    for _lbl, _c, _p, _pt in (("S&P", "spx_close", "spx_prev", "spx_chg_pts"),
                              ("Nasdaq", "nasdaq_close", "nasdaq_prev", "nasdaq_chg_pts"),
                              ("Nikkei", "nikkei_latest", "nikkei_latest_prev", "nikkei_latest_chg_pts")):
        checks.append((f"the {_lbl}'s point move chains to the cent from its prior close",
                       abs(MACRO[_p] + MACRO[_pt] - MACRO[_c]) < 0.005))
    checks.append(("the Nikkei's move reproduces from its own previous close",
                   abs(MACRO["nikkei_latest_prev"] * (1 + MACRO["nikkei_latest_chg_pct"] / 100)
                       - MACRO["nikkei_latest"]) <= MACRO["nikkei_latest_prev"] * 0.00005 + 0.01))
    # Session highs are dated and sit where a high must: at or above that day's
    # carried level, and never after the as-of date.
    checks.append(("Brent's session high is dated in the series and at/above that day's settle",
                   MACRO["brent_session_high_date"] in dict(MACRO["brent_history"])
                   and dict(MACRO["brent_history"])[MACRO["brent_session_high_date"]]
                   <= MACRO["brent_session_high"]
                   and MACRO["brent_session_high_date"] <= AS_OF))
    # The high may predate the latest reading (24 Sep's 5.501 against Friday's
    # 5.488); what it may not be is BELOW it - a reading above the carried high
    # means the high moved and nobody rolled it.
    # "At or above": when the reading IS the new high (28 Sep, 5.57) the two are
    # equal; a reading ABOVE the carried high still fails.
    checks.append(("the 30-year's session high is dated, not after the as-of date, and at or above the reading",
                   MACRO["ust_30y_high_date"] <= AS_OF
                   and MACRO["ust_30y_high"] >= MACRO["ust_30y"]))
    checks.append(("the next-meeting (December) FedWatch reading is dated, after its baseline, within 5 days",
                   MACRO["fed_hike_odds_dec_prev_date"] < MACRO["fed_hike_odds_dec_date"] <= AS_OF
                   and (_asof - _dt.date.fromisoformat(MACRO["fed_hike_odds_dec_date"])).days <= 5))
    # A DECIDED MEETING LEAVES NO LIVE ODDS BEHIND (v79): no input still names the
    # October odds, and the decision is dated on or before the as-of and the US session
    # carried, with its vote adding up to the twelve voters.
    checks.append(("the October meeting is recorded as decided: no October odds input left, the vote adds to 12, dated by the US session",
                   not any(k.startswith("fed_hike_odds_oct") for k in MACRO)
                   and MACRO["fed_oct_votes_hold"] + MACRO["fed_oct_votes_hike"] == 12
                   and MACRO["fed_oct_decision_date"] <= MACRO["equity_date"] <= AS_OF))
    checks.append(("the PSEi's point and percent moves reproduce from its prior close",
                   abs(MACRO["psei_prev"] + MACRO["psei_chg_pts"] - MACRO["psei"]) < 0.005
                   and abs(MACRO["psei_chg_pts"] / MACRO["psei_prev"] * 100
                           - MACRO["psei_chg_pct"]) <= 0.005 + 1e-9))
    checks.append(("the Dow's point move reproduces from the two closes",
                   abs((MACRO["dow_close"] - MACRO["dow_prev"])
                       - MACRO["dow_chg_pts"]) < 0.005))

    # ONE BASIS IN THE 10-YEAR SERIES. Official closes publish to 2dp; CNBC's
    # mid-session prints run to 3dp. Both had been in this series, which is how a
    # mid-session 4.951 got published as Monday's close and how an intraday quote
    # beside an official close looked like a three-way dispute over Friday's.
    # A value with a third decimal is an intraday quote that has leaked in.
    checks.append(("every 10-year close is on the official 2dp basis",
                   "official close" in MACRO["ust_10y_basis"]
                   and all(round(v, 2) == v for _, v in MACRO["ust_10y_history"])))
    # PROVISIONAL is allowed for the LATEST point only - it is what keeps a market
    # print from quietly becoming an official close. The next session's roll moves
    # it off the end and fails this until the reviewer confirms it and clears the
    # flag. Any note that calls the series "official closes" while quoting the
    # provisional point has to say so.
    _uhd = [d for d, _ in MACRO["ust_10y_history"]]
    checks.append(("only the latest 10-year point may be provisional",
                   all(d == _uhd[-1] for d in MACRO["ust_10y_provisional"])))
    _prov_txt = f"{MACRO['ust_10y']:.2f}%"
    checks.append(("a provisional 10-year point names the basis it is provisional on, not a figure",
                   not MACRO["ust_10y_provisional"]
                   or (MACRO.get("ust_10y_provisional_basis")
                       and not re.search(r"\d\.\d", MACRO["ust_10y_provisional_basis"]))))
    checks.append(("no note passes a provisional 10-year point off as an official close",
                   not MACRO["ust_10y_provisional"]
                   or all("provisional" in t for t in _notes_all
                          if "official close" in t and _prov_txt in t)))
    # DAY FORMS a note may use for a dated input: "17th", "17 Sep", "17 September".
    def _dayforms(iso):
        _d = _dt.date.fromisoformat(iso)
        _sfx = "th" if 11 <= _d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(_d.day % 10, "th")
        return (f"{_d.day}{_sfx}", f"{_d.day} {_d:%b}", f"{_d.day} {_d:%B}")
    # NO KEY IS TYPED TWICE IN ONE DICT. Python keeps the later of two equal keys and says
    # nothing: v72's first pass added a 23 Oct December baseline above the 22 Oct one under
    # the same name, and the note printed the 22nd's 90.0% as the 23rd's. Every dict
    # literal in this file is parsed and its constant keys counted.
    import ast as _ast
    _dupkeys = []
    for _n in _ast.walk(_ast.parse(open(__file__, encoding="utf-8").read())):
        if isinstance(_n, _ast.Dict):
            _ks = [k.value for k in _n.keys if isinstance(k, _ast.Constant)]
            _dupkeys += [(_n.lineno, k) for k in sorted({k for k in _ks if _ks.count(k) > 1})]
    checks.append((f"no dict literal in the engine types a key twice ({len(_dupkeys)} found)",
                   not _dupkeys))
    # FEDWATCH HAS TWO BASELINES and each delta must use its own. The first pass
    # printed "jumped from 50.9% to 73% in a day": the week's move as the day's.
    checks.append(("the FedWatch readings are dated in order, none after the as-of date",
                   MACRO["fed_hike_odds_dec_prev_date"] < MACRO["fed_hike_odds_dec_date"] <= AS_OF))
    _oneday = [m for t in _notes_all
               for m in re.finditer(r"from (\d+(?:\.\d+)?)% to (\d+(?:\.\d+)?)% in a day", t)]
    checks.append(("every 'in a day' FedWatch move is quoted off the previous session",
                   all(abs(float(m.group(1)) - MACRO["fed_hike_odds_dec_prev"]) < 0.05
                       and abs(float(m.group(2)) - MACRO["fed_hike_odds_dec"]) < 0.05
                       for m in _oneday)))
    # A reading not re-found on the review date may be quoted, but only with its date.
    _decq = f"{MACRO['fed_hike_odds_dec']}%"
    # A whole-number figure is matched as a whole token (v81): "85%" is inside "18.85%".
    _decre = re.compile(r"(?<![\d.])" + re.escape(_decq))
    checks.append(("the December odds are quoted only beside the date they were verified",
                   all(any(f in sent for f in _dayforms(MACRO["fed_hike_odds_dec_date"]))
                       for t in _notes_all for sent in re.split(r"(?<=[.;])\s", t)
                       if _decre.search(sent))))
    # A DAILY CLOSE QUOTED WITH A DATE CARRIES ITS OWN DATE (v83). The valuation note said
    # "The S&P closed at 7743.98 on the 27th" from v79 to v82: the level rolled to the 28th
    # and the typed ordinal did not. In every note and summary, a sentence that quotes one of
    # these closes and names any day must name the close's own day among them.
    # v137: every month, not September to November only - "1 Dec" was not read as a day, so a close quoted beside
    # a December date passed unchecked, and a sentence naming only "30 Nov" and "1 Dec" counted as naming 30 alone.
    _dayre = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)\b|\b(\d{1,2}) (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b")
    _closes = [(k, d) for k, d in (("spx_close", "equity_date"), ("nasdaq_close", "equity_date"),
               ("dow_close", "equity_date"), ("nikkei_latest", "nikkei_latest_date"),
               ("kospi_latest", "kospi_latest_date"), ("psei", "psei_date"), ("usdphp", "usdphp_date"),
               ("brent", "brent_date"), ("wti_settle", "wti_date"), ("vix_latest", "vix_latest_date"))]
    _bad_days = []
    # v118: TWO SESSIONS CAN SHARE A CLOSE. Brent settled at $92.57 on 9 Nov and again on 20 Nov, and the
    # geopolitics note quotes 9 Nov's beside 9 Nov. A close kept as a dated series is accepted beside any day
    # of that series that carries the same value (the audit's rule since v113).
    _series_of = {"brent": "brent_history", "vix_latest": "vix_history"}
    for t in _notes_all + list(SUMMARY.values()):
        for sent in re.split(r"(?<=[.;])\s", t):
            days = {int(a or b) for a, b in _dayre.findall(sent)}
            if not days: continue
            for k, dk in _closes:
                v = MACRO[k]
                # v135: a close quoted at three decimals (the peso's 63.675) is not matched at two (63.67 is 17 Nov's
                # own close), and a close is a level, so a figure followed by "%" (FedWatch's 91.4%) is not one.
                forms = ({f"{v:.2f}", f"{v:,.2f}"} if round(v, 2) == v else set()) | {f"{v}", f"{v:,}"}
                _own = {_dt.date.fromisoformat(MACRO[dk]).day} | (
                    {_dt.date.fromisoformat(d_).day for d_, x_ in MACRO[_series_of[k]] if x_ == v}
                    if k in _series_of else set())
                if any(re.search(r"(?<![\d.,])" + re.escape(f_) + r"(?![\d%])", sent) for f_ in forms) \
                        and not (_own & days):
                    _bad_days.append((k, sent[:160]))
    # v137: THE TENORS ROLL TOGETHER, OR SAY WHY NOT. The v137 draft rolled the 2- and 30-year to 30 Nov and left the
    # 10-year's series at 27 Nov, and its note read "it closed at 4.94% on 27 Nov, the month's last session": every
    # check passed. A tenor behind the newest Treasury date must carry a dispute or withheld record for that date.
    _ust_dates = {"2y": MACRO["ust_2y_date"], "10y": MACRO["ust_10y_date"], "30y": MACRO["ust_30y_date"]}
    _ust_new = max(_ust_dates.values())
    _ust_tag = f"{_dt.date.fromisoformat(_ust_new).day}{_dt.date.fromisoformat(_ust_new):%b}".lower()
    checks.append(("the 2-, 10- and 30-year carry the same date, or a tenor left behind records why",
                   all(d_ == _ust_new or f"ust_{t_}_disputed_{_ust_tag}" in MACRO
                       or _ust_new in MACRO.get(f"ust_{t_}_withheld", [])
                       for t_, d_ in _ust_dates.items())))
    checks.append((f"every daily close quoted beside a date is quoted beside its own ({len(_bad_days)} not)",
                   not _bad_days))
    # v135: A ROLE KEY MUST NOT BE QUOTED BESIDE A TYPED DATE. usdphp_prev means "the close before the latest"; after
    # v132's roll it held 20 Nov's 63.81 while its sentence still read "firmed to ... on 19 Nov", and every check passed
    # because the figure and the date both existed. A fixed date gets its own key; a role key sits beside its role's date.
    _rolekey = re.findall(r"MACRO\['[a-z0-9_]+_prev'\][^}]*\}[%x]? on \d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b",
                          open(__file__, encoding="utf-8").read())
    checks.append((f"no role key (*_prev) is quoted beside a typed date ({len(_rolekey)} found)", not _rolekey))
    # THE DOT PLOT'S OWN INPUTS MUST REPRODUCE ITS MEDIAN: participants not in the
    # one- or two-more groups sit at today's midpoint, and each group is a whole
    # number of 25bp steps above it.
    _fmid = (MACRO["fed_funds_lower"] + MACRO["fed_funds_upper"]) / 2
    _dots = sorted([_fmid] * (MACRO["fed_dots_participants"] - MACRO["fed_dots_one_more"]
                              - MACRO["fed_dots_two_more"])
                   + [MACRO["fed_dot_one_more_level"]] * MACRO["fed_dots_one_more"]
                   + [MACRO["fed_dot_two_more_level"]] * MACRO["fed_dots_two_more"])
    _dmed = (_dots[len(_dots) // 2 - 1] + _dots[len(_dots) // 2]) / 2
    # THE DRAWDOWN CALIBRATION REPRODUCES ITS OWN ANCHORS. Stated on the page for a
    # month and never asserted: k*sigma - mu_coef*mu must land within half a point of
    # each published median, or k is not calibrated to what the page says it is.
    checks.append(("the drawdown k reproduces both calibration anchors (" + ", ".join(
                       f"{n_} {DD_K * sg_ - DD_MU * mu_:.1f} vs {dd_:.0f}"
                       for n_, (sg_, mu_, dd_) in DD_CALIB.items()) + ")",
                   all(abs(DD_K * sg_ - DD_MU * mu_ - dd_) <= 0.5
                       for sg_, mu_, dd_ in DD_CALIB.values())))
    # A SETTLE HIGH ONLY MOVES UP. When it moves, the old one is kept as the prior,
    # which must be older and lower - otherwise the "highest since" claim is wrong.
    checks.append(("the Brent settle high moved up from an older, lower prior",
                   MACRO["brent_high_prev_date"] < MACRO["brent_high_date"]
                   and MACRO["brent_high_prev"] < MACRO["brent_high"]
                   and MACRO["brent_high"] >= max(v for d_, v in MACRO["brent_history"]
                                                  if front_contract(d_, brent_last_trade)
                                                  == MACRO["brent_contract"])))
    checks.append(("every itemised fee sums to the fee it itemises",
                   all(abs(sum(v for _, v in f_["fee_parts"]) - f_["fee_feeder"]) < 1e-9
                       for f_ in FUNDS if "fee_parts" in f_)))
    checks.append(("the dot-plot distribution reproduces its published median",
                   abs(MACRO["fed_dot_one_more_level"] - _fmid - 0.25) < 1e-9
                   and abs(MACRO["fed_dot_two_more_level"] - _fmid - 0.50) < 1e-9
                   and round(_dmed, 1) == MACRO["fed_dot_2026"]))
    # v144: the Petroline-restart and Lloyd's-date checks RETIRED with the prose and inputs they bound (the note keeps the
    # score's case; its September and August narrative went). A dated count it quotes is held by the checks below.
    _mon_note = next(d[3] for d in DRIVERS if d[0].startswith("Monetary"))
    # THE NOTE'S 10-YEAR RUN IS THE SERIES, DATE BY DATE. Added 2026-09-26 after the
    # 23rd was confirmed at 5.12 and the note went on saying "5.11% on the 23rd":
    # the parenthetical beside it was edited, the figure was not, and nothing tied
    # the sentence to ust_10y_history. Every "X.XX% on the Nth" in this note that
    # names a day in the series must carry that day's close.
    # Day-of-month keys (the prose names days that way); a day number that occurs
    # twice in the series - it will once the series crosses a month end - is
    # ambiguous and is dropped rather than guessed. Shared with the bp check below.
    _days = [_dt.date.fromisoformat(d).day for d, _ in MACRO["ust_10y_history"]]
    _uniq = {x for x in _days if _days.count(x) == 1}
    _uh_by_day = {_dt.date.fromisoformat(d).day: v for d, v in MACRO["ust_10y_history"]
                  if _dt.date.fromisoformat(d).day in _uniq}
    _mon_run = (re.findall(r"(\d\.\d\d)% on the (\d+)(?:st|nd|rd|th)", _mon_note)
                + re.findall(r"(\d\.\d\d)% on (\d+) Sep", REGIONS["US"]["why"]))
    # A DAILY BASIS-POINT MOVE IS A DIFFERENCE OF TWO CLOSES IN THE SERIES. The
    # growth note said the 10-year "jumped 13bp on 23 Sep" - the market-close
    # basis - while the page's own official series has 4.97 -> 5.12, i.e. 15bp.
    # Any "Nbp on DD Sep" in a note, for a day the series holds, must be that
    # day's change on the series' basis.
    _uh = MACRO["ust_10y_history"]
    _uh_chg = {_dt.date.fromisoformat(d).day: round((v - pv) * 100)
               for (_, pv), (d, v) in zip(_uh, _uh[1:])
               if _dt.date.fromisoformat(d).day in _uniq}
    _bp_claims = [(int(bp), int(dd)) for t in _notes_all
                  for bp, dd in re.findall(r"(\d+)bp on (\d+) Sep", t)]
    checks.append(("every daily 10-year bp move quoted in a note is the series' own change",
                   all(_uh_chg.get(dd, bp) == bp for bp, dd in _bp_claims)))
    # v98: THE RUN IS NOW DATED "on 2 Nov", NOT "on the 2nd". The pattern above read only "on the
    # Nth", so once the note named its days by month the check found nothing to test and failed on
    # its count. The dated run is parsed from the 10-year's own sentence (the note's other "% on"
    # figures are policy rates) and every close in it must be in the series on that date - none
    # skipped.
    _run_txt = re.search(r"On official closes the 10-year was (.*?) with the 2-year", _mon_note)
    _mon_run_d = (re.findall(r"(\d\.\d\d)% on (\d{1,2}) ([A-Z][a-z]{2})\b", _run_txt.group(1))
                  if _run_txt else [])
    _uh_by_md = {(_dt.date.fromisoformat(d).day, _dt.date.fromisoformat(d).strftime("%b")): v
                 for d, v in MACRO["ust_10y_history"] if d[:4] == AS_OF[:4]}
    checks.append(("every 10-year close the Monetary and US notes list matches the series on its date",
                   len(_mon_run) + len(_mon_run_d) >= 3
                   and all(abs(float(v) - _uh_by_day[int(dd)]) < 1e-9
                           for v, dd in _mon_run if int(dd) in _uh_by_day)
                   and all(abs(float(v) - _uh_by_md.get((int(dd), mon), -9)) < 1e-9
                           for v, dd, mon in _mon_run_d)))
    checks.append(("the superseded 10-year peak is older and lower, and quoted as it was",
                   MACRO["ust_10y_peak_prev_date"] < MACRO["ust_10y_peak_date"]
                   and MACRO["ust_10y_peak_prev"] < MACRO["ust_10y_peak"]
                   # Quoted at its OWN precision: formatting to 2dp would demand
                   # "5.13%" for a 5.135% print - a misquote the check would enforce.
                   and f"{_dayforms(MACRO['ust_10y_peak_prev_date'])[1]} peak of "
                       f"{MACRO['ust_10y_peak_prev']}%" in _mon_note))
    # The 2-year and 30-year are MID-SESSION readings, and are labelled so. The
    # label is only worth something if the prose honours it: a sentence saying
    # the 2-year "closed" at a mid-session print is the exact error that put
    # 4.951 into the 10-year series as Monday's close.
    _mid = "mid-session" in MACRO["ust_curve_basis"]
    checks.append(("no note calls a mid-session 2-year or 30-year reading a close",
                   not _mid or not re.search(r"(2|30)-year (?:closed|close[sd]? at|settled)",
                                             _all_prose)))

    # A WITHHELD SESSION IS A DELIBERATE ACT and has to look like one: it must name
    # a real trading day, at or before the as-of date, that the series does not
    # contain. Otherwise "withheld" drifts into a list nobody maintains.
    for _lbl, _wk, _series in (
            ("VIX", "vix_withheld", [d for d, _ in MACRO["vix_history"]]),
            ("the 10-year", "ust_10y_withheld", [d for d, _ in MACRO["ust_10y_history"]]),
            ("Brent", "brent_withheld", [d for d, _ in MACRO["brent_history"]])):
        for _w in MACRO.get(_wk, []):
            _wd = _dt.date.fromisoformat(_w)
            checks.append((f"{_lbl}'s withheld session {_w} is a weekday "
                           f"at/before the as-of date, and absent from the series",
                           _wd.weekday() < 5 and _wd <= _asof and _w not in _series))

    checks.append(("every VIX close in the series is on a weekday",
                   all(_dt.date.fromisoformat(d).weekday() < 5
                       for d, _ in MACRO["vix_history"])))
    checks.append(("the VIX series is in date order with no duplicates",
                   [d for d, _ in MACRO["vix_history"]]
                   == sorted({d for d, _ in MACRO["vix_history"]})))
    checks.append(("the latest VIX observation is not after the as-of date",
                   _vl <= _dt.date.fromisoformat(AS_OF)))
    # THE VIX'S DIRECTION IS A CLAIM, and the prose made it wrong for three reviews:
    # "fell on the day yields jumped" was a series filed one session late. Any note
    # that says the VIX fell or rose must agree with the sign of the latest move.
    _vdir = re.findall(r"VIX (fell|rose|fall|rise|falling|rising)\b", _all_prose + " "
                       + " ".join(SUMMARY.values()))
    _vup = MACRO["vix_latest_chg_pct"] > 0
    checks.append(("every 'VIX fell/rose' in prose agrees with the latest move's sign",
                   all((w.startswith("r") == _vup) for w in _vdir)))
    # WAS "the December future is above the latest VIX close". The page's wording
    # has been signed by the data since 2026-10-15, so the claim it guarded is gone;
    # on 16 Oct the market crossed it (VIX 19.99 against a December future of 18.55)
    # and the check would have failed on a fact, not a defect. It now guards what
    # matters instead: a strip the market has moved far from is flagged, not hidden.
    _smove = abs(MACRO["vix_latest"] / MACRO["vix_spot"] - 1)
    checks.append((f"a strip the market has moved >{STRIP_OVERTAKEN_PCT:.0f}% from is flagged "
                   f"({_smove * 100:.1f}%)",
                   p["vol_channel"]["overtaken"] == (_smove > STRIP_OVERTAKEN_PCT / 100)))
    # A misdated or intraday value shows up first as an outlier move. 40% is beyond
    # any 2026 session and inside a genuine shock day (Aug 2024 closed +65%).
    _vh = MACRO["vix_history"]
    # A DAY-KEYED MOVE THAT IS ALSO THE LATEST (v94). Prose that must stay on its day reads a key
    # named for it (nasdaq_5nov_chg_pct) while the same session is the series' latest; the two
    # copies must agree, or the page prints two moves for one session.
    _latest_of = {"spx": ("equity_date", "spx_chg_pct"), "nasdaq": ("equity_date", "nasdaq_chg_pct"),
                  "dow": ("equity_date", "dow_chg_pct"), "kospi": ("kospi_latest_date", "kospi_latest_chg_pct"),
                  "nikkei": ("nikkei_latest_date", "nikkei_latest_chg_pct"), "psei": ("psei_date", "psei_chg_pct")}
    _MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()
    _dup = [(k, v) for k, v in MACRO.items()
            if re.match(r"^(spx|nasdaq|dow|kospi|nikkei|psei)_\d{1,2}(" + "|".join(_MON) + r")_chg_pct$", k)]
    _dup_same = []
    for k, v in _dup:
        _ser, _rest = k.split("_", 1)
        _day = int(re.match(r"\d+", _rest).group()); _mon = _MON.index(_rest[len(str(_day)):len(str(_day)) + 3]) + 1
        _dk, _ck = _latest_of[_ser]
        _ld = _dt.date.fromisoformat(MACRO[_dk])
        if (_ld.month, _ld.day) == (_mon, _day):
            _dup_same.append((k, v == MACRO[_ck]))
    checks.append((f"a day-keyed move whose day is the series' latest equals the latest move ({len(_dup_same)} of "
                   f"{len(_dup)} keys on the latest day)",
                   all(ok for _, ok in _dup_same)))
    _vsd = MACRO["vix_shock_days"]
    def _spx_on(d):
        _d = _dt.date.fromisoformat(d)
        return (MACRO["spx_chg_pct"] if MACRO["equity_date"] == d
                else MACRO.get(f"spx_{_d.day}{_MON[_d.month - 1]}_chg_pct"))
    checks.append(("no VIX close-to-close move in the series exceeds 40% unless it is a recorded shock day "
                   f"the S&P's own move confirms ({len(_vsd)} recorded; misdating tripwire)",
                   all(abs(b / a - 1) < 0.40 or (d in _vsd and abs(_vsd[d]) >= 2.0)
                       for (_, a), (d, b) in zip(_vh, _vh[1:]))
                   and all(_spx_on(d) == v for d, v in _vsd.items())))
    _vprev = dict(zip([d for d, _ in _vh[1:]], [v for _, v in _vh[:-1]]))
    _vcur = dict(_vh)
    # ON THE LEVEL, not the percentage - the same form as the index chains above.
    # Both closes are rounded to 2dp, so a percentage recomputed from them carries
    # that rounding too; the first version compared it against the reported move
    # at the move's own precision alone, and on 2026-09-26 rejected an internally
    # consistent print: "-5.24% to 14.85" off 15.67 is 14.849, which IS 14.85 - but
    # 14.85 / 15.67 recomputes to -5.23%. (That print later proved to be the wrong
    # close - 14.87 - which is the point: a chain check tests consistency, not
    # truth; the source count settles truth.) The bound is half a unit of the reported move on
    # the implied level plus half a cent for the carried close's own rounding. A
    # misdated close still misses by dollars, not fractions of a cent.
    def _vmove_ok(d, pct):
        _dp = 0 if isinstance(pct, int) else len(repr(pct).split(".")[1])
        return d in _vprev and (abs(_vprev[d] * (1 + pct / 100) - _vcur[d])
                                <= _vprev[d] * 0.5 * 10 ** -_dp / 100 + 0.005 + 1e-9)
    checks.append(("every reported VIX move reproduces from the previous close in the series",
                   all(_vmove_ok(d, pct) for d, pct in MACRO["vix_reported_moves"].items())))
    checks.append(("the latest VIX close carries a reported move (the chain reaches today)",
                   MACRO["vix_latest_date"] in MACRO["vix_reported_moves"]))
    # The Volatility tile prints the intraday extremes beside the range of closes
    # since the series starts, so both must fall inside that window and bracket it.
    _vcl = [v for _, v in _vh]
    checks.append(("the VIX intraday extremes are dated inside the series and bracket its closes",
                   _vh[0][0] <= MACRO["vix_2026_low_date"] <= MACRO["vix_latest_date"]
                   and _vh[0][0] <= MACRO["vix_latest_high_date"] <= MACRO["vix_latest_date"]
                   and MACRO["vix_2026_low"] <= min(_vcl) and MACRO["vix_latest_high"] >= max(_vcl)))
    # v118: A DAY KEY EQUALS THE LATEST WHILE ITS DAY IS THE LATEST. The 20 Nov keys carry the week's moves and
    # the prose dated 20 Nov; while each market's latest session is 20 Nov they must be the latest figures, so a
    # typo in either cannot pass, and after the roll they keep 20 Nov's.
    _k20 = [("spx_20nov", "spx_close", "equity_date"), ("nasdaq_20nov", "nasdaq_close", "equity_date"),
            ("dow_20nov", "dow_close", "equity_date"), ("kospi_20nov", "kospi_latest", "kospi_latest_date"),
            ("kospi_20nov_chg_pct", "kospi_latest_chg_pct", "kospi_latest_date"),
            ("nikkei_20nov", "nikkei_latest", "nikkei_latest_date"),
            ("nikkei_20nov_chg_pct", "nikkei_latest_chg_pct", "nikkei_latest_date"),
            ("psei_20nov_chg_pct", "psei_chg_pct", "psei_date")]
    # v147: the 4 Dec keys the earnings note and summary read (they read the latest until v147, beside a typed "4 Dec")
    _k4d = [("kospi_4dec_chg_pct", "kospi_latest_chg_pct", "kospi_latest_date"),
            ("nikkei_4dec_chg_pct", "nikkei_latest_chg_pct", "nikkei_latest_date")]
    checks.append(("each 4 Dec day key equals the latest figure while its market's latest session is 4 Dec",
                   all(MACRO[a] == MACRO[b] for a, b, dk in _k4d if MACRO[dk] == "2026-12-04")))
    checks.append(("each 20 Nov day key equals the latest figure while its market's latest session is 20 Nov",
                   all(MACRO[a] == MACRO[b] for a, b, dk in _k20 if MACRO[dk] == "2026-11-20")))
    checks.append(("the latest VIX move reproduces from its own prior close",
                   abs(MACRO["vix_prev_close"] * (1 + MACRO["vix_latest_chg_pct"] / 100)
                       - MACRO["vix_latest"]) < 0.02))
    # FREE CORROBORATION OF THE BOOTSTRAP, and a measurement of what the stale
    # strip costs. VIX3M is a market-published constant-maturity 3-month implied
    # vol; it is not an input here, so comparing it to the model's sigma(0->0.25)
    # tests the forward-variance integration against something it never saw.
    # The two are seven days apart, so the comparison RE-ANCHORS the curve to the
    # spot of the VIX3M date rather than budgeting a tolerance for the mismatch:
    # same t=0, same strip, one number each. The first version compared ratios at
    # different spots inside a 0.10 band and bit on nothing.
    # The bound is one full mis-quote of the strip. Moving every future 10% moves
    # this residual 6.7 points, so +/-10% passes a correct curve, fails a strip
    # priced 10% too low (-11.7%), and fails a flat curve (-14.8%).
    checks.append((f"the bootstrapped 3M vol tracks VIX3M at the same spot "
                   f"({VIX3M_MODEL:.2f} vs {MACRO['vix3m']:.2f}, {VIX3M_RESID:+.2f}%)",
                   abs(VIX3M_RESID) <= VIX3M_BOUND_PCT))
    # A TEST MUST NOT PREDATE WHAT IT TESTS. The 2 Oct strip was checked against a
    # 1 Oct VIX3M - the only pair then available - and matched it to 0.3% while
    # missing 6-7 Oct by over 4%: it fitted the market of the day BEFORE its own
    # date. (Found 2026-10-10.) The VIX3M reading must be on or after the strip's
    # quote date, and on a date the spot series carries at the stated level.
    checks.append(("the VIX3M check is dated on/after the strip it tests, at a carried close",
                   MACRO["vix3m_date"] >= VIX_QUOTE_DATE
                   and dict(MACRO["vix_history"]).get(MACRO["vix3m_date"]) == MACRO["vix3m_spot"]))
    # Was "spot != latest", which guarded a 4 Sep curve against having its t=0
    # swapped for a newer close. With a same-day strip the two are EQUAL by right,
    # so the test is now the one that was always meant: the curve's spot is the
    # carried close on the strip's own quote date.
    checks.append(("the curve's spot is the carried close on the strip's own quote date",
                   VOL_KNOTS[0][1] == MACRO["vix_spot"]
                   and dict(MACRO["vix_history"]).get(VIX_QUOTE_DATE) == MACRO["vix_spot"]))
    checks.append(("the VIX quote date is not after the model as-of date",
                   _q <= _dt.date.fromisoformat(AS_OF)))
    # The strip has an EXPIRY, and nothing said so. It has not been re-quoted since
    # 4 Sep - fifteen days at this review, after nine consecutive days of failing to
    # find a fresh one - and a stale strip ages silently because the spot paired
    # with it ages in lockstep, so every internal consistency check still passes.
    # The bound is one roll window, the same 30 days the contracts themselves are
    # defined on: past that, the front contract this strip was quoted against has
    # settled and been replaced, so the curve describes a set of contracts that no
    # longer exists. Derived from VIX_FWD_WINDOW_D rather than chosen.
    checks.append((f"the VIX strip is younger than one roll window "
                   f"({(_dt.date.fromisoformat(REVIEW_DATE) - _q).days}d of "
                   f"{VIX_FWD_WINDOW_D}d)",
                   (_dt.date.fromisoformat(REVIEW_DATE) - _q).days < VIX_FWD_WINDOW_D))
    checks.append(("every VIX future settles on a Wednesday",
                   all(vix_settlement(y, m).weekday() == 2
                       for _, y, m, _ in MACRO["vix_futs_levels"])))
    checks.append(("every VIX settlement is 30 days before a third Friday",
                   all((vix_settlement(y, m) + _dt.timedelta(days=30)).weekday() == 4
                       and 15 <= (vix_settlement(y, m)
                                  + _dt.timedelta(days=30)).day <= 21
                       for _, y, m, _ in MACRO["vix_futs_levels"])))
    checks.append(("every published maturity reproduces from the settlement rule",
                   all(abs(t - vix_maturity(y, m)) < 5e-5
                       for (_, t, _), (_, y, m, _)
                       in zip(MACRO["vix_futs"], MACRO["vix_futs_levels"]))))
    # A settled contract is not on the curve. The September contract settles
    # 16 September and nothing in this model knew that: maturities are measured to
    # the 30-day window CENTRE, so the front maturity stays positive until 1 October
    # and the existing positivity check would not fire for another two weeks - by
    # which point the bootstrap would have been interpolating through a contract
    # that stopped trading. Checked against REVIEW_DATE, so it fires the day the
    # contract expires rather than a fortnight later. (Audit 2026-09-14.)
    _rev = _dt.date.fromisoformat(REVIEW_DATE)
    _settled = [lbl for lbl, y, m, _ in MACRO["vix_futs_levels"]
                if vix_settlement(y, m) <= _rev]
    checks.append(("no contract on the strip has already settled",
                   not _settled))
    _days_to_front = (vix_settlement(*MACRO["vix_futs_levels"][0][1:3]) - _rev).days
    checks.append((f"front contract has {_days_to_front} days to settlement",
                   _days_to_front > 0))

    checks.append(("maturities are positive and strictly increasing",
                   all(t > 0 for _, t, _ in MACRO["vix_futs"])
                   and all(a[1] < b[1] for a, b
                           in zip(MACRO["vix_futs"], MACRO["vix_futs"][1:]))))

    # ---- the FX drift bracket ----------------------------------------------
    # FX_DRIFT moves three of the four sleeves, so it must stay inside the two
    # inflation differentials this model already carries: the long-run PPP anchor
    # below it and the current print above it. Its old comment claimed a pure PPP
    # derivation that computed to 1.5 against a constant of 2.0.
    _ppp_lr = FX_PPP_PH_LR - FX_PPP_US_LR
    # Month-matched: September PH (7.2) against September US (3.7). Until
    # 2026-10-15 it paired August with August, the latest month both had.
    _ppp_now = MACRO["ph_cpi_sep"] - MACRO["us_cpi_headline"]
    checks.append((f"FX drift sits between long-run PPP ({_ppp_lr:.1f}) and the "
                   f"current differential ({_ppp_now:.1f})",
                   _ppp_lr <= FX_DRIFT <= _ppp_now))

    # The zero-shock scenario is an identity, not an approximation: no shock and a
    # 1.0 volatility multiplier is the modelled path, so it must reproduce the
    # headline row of the portfolio it describes - CAGR, vol AND drawdown. Only
    # the drawdown ever disagreed, and nothing was checking it. (Audit 2026-09-09.)
    # Each portfolio's zero-shock row is its OWN headline (v80): A's on the 10-year view.
    _own = lambda q: q["ten"] if q["column"] == "net_10y" else q["macro"]
    for lab, port, scens in [("baseline", p["baseline"]["under_macro"], p["baseline"]["scenarios"])] + [
            (f"Portfolio {x.upper()}", _own(p[f"portfolio_{x}"]), p[f"portfolio_{x}"]["scenarios"])
            for x in "abc"]:
        base_row = next((x for x in scens if x["name"].startswith("Grind")), None)
        checks.append((f"{lab} zero-shock scenario reproduces the headline row",
                       base_row is not None
                       and abs(base_row["cagr"] - port["cagr"]) < 0.011
                       and abs(base_row["vol"] - port["vol"]) < 0.011
                       and abs(base_row["maxdd"] - port["maxdd"]) < 0.06))
    # and every scenario drawdown must carry the same horizon scaling as the rest
    # Every scenario row must reproduce from ITS OWN printed figures and the
    # published k - the guarantee check B makes for the fund table.
    #
    # This began as a derived-tolerance bound: half a unit in the last published
    # place of each input, propagated through d = (k*v - 0.50*r)*scalar. That bound
    # is correct and useless. As k is published less precisely its error term grows,
    # so the tolerance grows in lockstep with the error it is meant to police - the
    # check can never fail on precision, which is exactly what it was added to
    # catch. Three bite tests passed in a row before that became obvious.
    #
    # The honest question is not "is the error inside a bound I derived" but "does a
    # reader reconstructing from the published row land on the printed number". That
    # is asserted directly, with no tolerance to get wrong. (Audit 2026-09-14.)
    checks.append(("every scenario drawdown of A, B and C reproduces from its own printed row",
                   all(round(-max((p["dd_model"][f"{x_}_k"] * x["vol"] - DD_MU * x["cagr"])
                                  * DD_HORIZON_SCALAR, 0.0), 1) == x["maxdd"]
                       for x_ in "abc" for x in p[f"portfolio_{x_}"]["scenarios"])))
    # THE SAME QUESTION, asked of the four headline rows. It was only ever asked of
    # the scenarios, and the headline rows reached the reader's answer by luck: the
    # baseline under macro came out -29.0019 raw against -29.0080 by the reader's
    # route, 0.006pp from rounding to different tenths.  (Audit 2026-09-20.)
    _hd_rows = [(p["baseline"]["base"], p["dd_model"]["baseline_k"]),
                (p["baseline"]["under_macro"], p["dd_model"]["baseline_k"])] + [
               (p[f"portfolio_{x_}"][r_], p["dd_model"][f"{x_}_k"]) for x_ in "abc" for r_ in ("base", "macro")]
    checks.append(("every headline drawdown reproduces from its own printed row",
                   all(round(-max((_k * x["vol"] - DD_MU * x["cagr"])
                                  * DD_HORIZON_SCALAR, 0.0), 1) == x["maxdd"]
                       for x, _k in _hd_rows)))
    checks.append(("every driver score is reported in 1-5",
                   all(1 <= d["score"] <= 5 for d in p["drivers"])))
    checks.append(("every driver score, path point, year-1 and six-month reading is a 2dp figure on 1-5",
                   all(round(v, 2) == v and 1 <= v <= 5
                       for d in p["drivers"] for v in [d["score"], d["prev_score"]] + list(d["path"].values()))
                   and all(round(r_[k], 2) == r_[k] and 1 <= r_[k] <= 5 for r_ in p["dd_gauge"]["drivers"]
                           for k in ("now", "m6", "y1", "y3_avg", "y45"))))
    # Tolerance DERIVED, not picked. Until v118 each reported score was a 1-10 score rescaled
    # and rounded (+-0.005), and the bound was 0.010. From v119 the scores are the figures
    # themselves and the gauge is their exact weighted average, so the only rounding left is
    # the gauge's own 2dp: 0.005.
    _comp_bound = 0.005
    checks.append(("the weighted composite of the reported driver scores is the gauge",
                   abs(sum(d["weight"] * d["score"] for d in p["drivers"]) - p["gauge"])
                   <= _comp_bound))
    checks.append(("driver weights still sum to 1 after the rescale",
                   abs(sum(d["weight"] for d in p["drivers"]) - 1.0) < 1e-9))
    checks.append(("every regional score is reported in 1-5",
                   all(1 <= v[h] <= 5 for v in p["regions"].values()
                       for h in HZ_KEYS + ("blend",))))
    # v120: the regions are scored on 1-5 natively; nothing regional is published on 1-10.
    checks.append(("every regional score is a 2dp figure on 1-5, and none is published on the retired 1-10 scale (v120)",
                   all(round(v[h], 2) == v[h] for v in p["regions"].values() for h in HZ_KEYS + ("1Y",))
                   and not any(k.endswith("_10") for v in p["regions"].values() for k in v)))
    checks.append(("every regional blend reproduces from the scores printed beside it",
                   all(v["blend"] == round(sum(v[h] * w for h, w in HZ_W.items()), 2)
                       for v in p["regions"].values())))
    checks.append(("the regional rate, 0.675 a 1-5 point, is the 0.30 a 1-10 point it replaced, x 9/4",
                   abs(REGIONAL_TILT_PER_PT - 0.30 * 9 / 4) < 1e-9))
    # Horizon consistency. On 8 Sep the mandate moved 5y -> 10y; these assert the
    # horizon is one number everywhere rather than a label that drifted from the
    # maths behind it.
    dm = p["dd_model"]
    checks.append(("the volatility term structure's long point is the mandate horizon",
                   p["vol_ts"][-1]["label"] == HZ_LABEL
                   and abs(p["vol_ts"][-1]["years"] - HORIZON_Y) < 1e-9))
    checks.append(("the horizon blend's long bucket is the mandate horizon",
                   HZ_LABEL in p["hz_weights"] and list(p["hz_weights"]) == list(HZ_KEYS)
                   and list(HZ_KEYS)[-1] == HZ_LABEL))
    checks.append(("horizon blend weights sum to 1",
                   abs(sum(p["hz_weights"].values()) - 1.0) < 1e-9))
    # Asserted, not commented: a long mandate must not be run off near-term signal.
    checks.append(("the mandate-horizon bucket carries at least half the blend",
                   p["hz_weights"][HZ_LABEL] >= 0.50 - 1e-9))
    checks.append(("no single sub-year bucket outweighs the mandate horizon",
                   all(v <= p["hz_weights"][HZ_LABEL] + 1e-9
                       for k, v in p["hz_weights"].items() if k != HZ_LABEL)))
    # THE UNIVERSE IS THE COMPLETE GRID UNDER THE LIMITS, counted a second way: each
    # fund 0..max_w in 5% steps, cash at least min_cash, the units summing to 20. A
    # limit left behind in the filter, or one dropped from it, changes the count.
    # Counted by dynamic programme over (units used, funds held), fund by fund - not by
    # walking the grid, which over eleven funds is 8^11 points (it hung the first run
    # of v63, 2026-10-22).
    _lim = p["universe"]["limits"]; _mx = _lim["max_w"] // 5
    _dp = {(0, 0): 1}
    for _i in range(len(UNIV_IDS)):
        _lo = _lim["min_cash"] // 5 if _i == 0 else 0
        _nx = {}
        for (_t, _h), _c in _dp.items():
            for _x in range(_lo, _mx + 1):
                if _t + _x <= 20 and _h + (1 if _x else 0) <= _lim["max_funds"]:
                    _key_ = (_t + _x, _h + (1 if _x else 0))
                    _nx[_key_] = _nx.get(_key_, 0) + _c
        _dp = _nx
    _cnt = sum(_c for (_t, _h), _c in _dp.items() if _t == 20)
    checks.append((f"the universe enumeration is the complete 5% grid under the limits ({_cnt} mixes)",
                   p["universe"]["n_total"] == _cnt))
    # Every frontier point is efficient: no limit-respecting mix has at least its
    # CAGR at no more drawdown. And B is ON it, as the chart draws it.
    # (each drawdown bucket's best CAGR dominates every mix in it, so the buckets stand
    # in for all 322,000-odd mixes)
    _allp = [(m[0], abs(m[1])) for m in _FRONT_BUCKET.values()]
    checks.append(("every universe frontier point is efficient (no mix beats it on both axes)",
                   all(not any(c >= f["cagr"] + 1e-9 and d <= abs(f["dd"]) + 1e-9 for c, d in _allp)
                       for f in p["universe"]["frontier"])))
    checks.append(("Portfolio B is a frontier point",
                   any([round(x) for x in f["weights"]] == p["portfolio_b"]["weights"]
                       for f in p["universe"]["frontier"])))
    _br = p["universe"]["best_ratio"]
    checks.append(("the universe's best pure ratio is the highest ret/DD of any limit-respecting mix",
                   _br["ret_per_dd"] == _BEST_RATIO_M[0]
                   and _br["ret_per_dd"] == round(_br["cagr"] / abs(_br["maxdd"]), 3)
                   and all(m[0] / abs(m[1]) <= _br["ret_per_dd"] + 0.0005 for m in _FRONT_BUCKET.values() if m[1])))
    # THE REPORT'S SECTION 4 IS TYPED, so its claims are asserted here: the heading
    # "Global Technology: the deepest drawdown, the smallest weight" and the bullets
    # "the most rate-sensitive holding" and "the deepest expected drawdown on the
    # sheet". "The highest return" was in the heading until 2026-10-15, when the
    # 1.15% -> 1.50% trust-fee correction put Asia Equity's net forecast above it;
    # the page now states the rank from the data instead of typing it.
    # (The "smallest weight" claim left the heading with the four-fund optimum it
    # described, v62. "The deepest drawdown" left it on 2026-10-22, when Global Consumer
    # Trends joined the universe deeper still: the page now states the rank from the
    # data. The claim still typed - the most rate-sensitive - is tested across all funds.)
    _five = p["funds"] + p["portfolio_b"]["funds"]
    _gt = next(f for f in _five if f["id"] == "ATRGTEC")
    checks.append(("the Report's typed Global Technology claim still holds across every fund "
                   "(the most rate-sensitive)",
                   all(_gt["tilt_rates"] <= f["tilt_rates"] for f in _five)))
    # The what-if helper must BE the rule: on the live column it has to return the
    # published B, or its counterfactuals answer a different question.
    _live = _wi_entry("live")
    checks.append(("the what-if helper reproduces the published B on live inputs",
                   _live["b"]["weights"] == p["portfolio_b"]["weights"]
                   and _live["a"]["cagr"] == p["portfolio_a"]["ten"]["cagr"]))
    checks.append(("each what-if column differs from the live one by exactly the tilt it removes",
                   all(abs(f2["net_macro"] - f2["net_noval"] - f2["tilt_valuation"]) < 0.0051
                       and abs(f2["net_macro"] - f2["net_neutral"] - f2["tilt_rates"]
                               - f2["tilt_energy"]) < 0.0051
                   and abs(f2["net_macro"] - f2["net_notrend"] - f2["tilt_trend"]) < 0.0051
                   and abs(f2["net_macro"] - f2["net_asia_fee_hi"]
                           - (p["universe"]["what_if"]["asia_fee_hi"]["stress_pp"]
                              if f2["id"] == "ATRASEQ" else 0.0)) < 0.0051
                   for f2 in p["funds"] + p["portfolio_b"]["funds"])))
    checks.append(("every region is scored at the mandate horizon",
                   all(HZ_LABEL in v for v in p["regions"].values())))
    checks.append(("the drawdown horizon scalar is sqrt(horizon / calibration window)",
                   abs(dm["horizon_scalar"] - math.sqrt(dm["horizon_y"] / dm["calib_y"]))
                   < 5e-5))
    checks.append(("the drawdown scalar is >1 for a horizon longer than the calibration",
                   (dm["horizon_scalar"] > 1) == (dm["horizon_y"] > dm["calib_y"])))
    checks.append(("peso terminal value compounds over the mandate horizon",
                   all(abs(1_000_000 * (1 + p[f"portfolio_{x_}"]["macro"]["cagr"] / 100) ** HORIZON_Y
                           - p[f"portfolio_{x_}"]["macro"]["terminal_1m"]) < 1.0 for x_ in "abc")))
    # The drawdown card publishes a formula. These assert the formula, using the
    # coefficients the page prints, reproduces the drawdowns the page prints -
    # the audit that was missing when 1.65 was shown as if it applied to every
    # sleeve while three of four actually used a different k. (Audit 2026-09-05.)
    # Tolerance is DERIVED, not guessed: the check reads the page's rounded values,
    # so the bound is the drawdown's own display rounding (1dp -> 0.05) plus the
    # error each rounded input contributes through the formula. Picking a round
    # number here is how a check gets quietly loosened until it stops biting -
    # this one fired on 7 Sep at a real 0.0614 and the bound below is why.
    def dd_tol(k, mu_coef, vol_dp=0.005, k_dp=0.0, ret_dp=0.005):
        hs = p["dd_model"]["horizon_scalar"]
        return 0.05 + (k * vol_dp + k_dp + mu_coef * ret_dp) * hs
    for fd in p["funds"]:
        if fd["id"] == "ATRPHMM":
            continue
        pred = ((fd["dd_k"] * fd["vol"] - p["dd_model"]["mu_coef"] * fd["net_macro"])
                * p["dd_model"]["horizon_scalar"])
        checks.append((f"{fd['id']} drawdown reproduces from its published k",
                       abs(-pred - fd["dd_macro"])
                       <= dd_tol(fd["dd_k"], p["dd_model"]["mu_coef"])))
    checks.append(("every fund's drawdown coefficient carries a stated reason",
                   all(len(fd.get("dd_k_why", "")) > 30 for fd in p["funds"])))
    for lab, mm, kk in [("baseline", p["baseline"]["under_macro"], p["dd_model"]["baseline_k"])] + [
            (f"Portfolio {x_.upper()}", p[f"portfolio_{x_}"]["macro"], p["dd_model"][f"{x_}_k"]) for x_ in "abc"]:
        pred = ((kk * mm["vol"] - p["dd_model"]["mu_coef"] * mm["cagr"])
                * p["dd_model"]["horizon_scalar"])
        # portfolio k is published to 3dp, so it contributes vol * 0.0005
        checks.append((f"{lab} drawdown reproduces from its published k",
                       abs(-pred - mm["maxdd"])
                       <= dd_tol(kk, p["dd_model"]["mu_coef"],
                                 k_dp=mm["vol"] * 0.0005)))
    for lab, w, kkey in [("baseline", BASELINE_W, "baseline_k")] + [
            (f"Portfolio {x_.upper()}", [x / 100 for x in p[f"portfolio_{x_}"]["weights"]], f"{x_}_k") for x_ in "abc"]:
        eq = [(w[i], _five[i]["dd_k"]) for i in range(len(w))
              if not UNIV[1][i]["cash_like"]]
        avg = sum(x * kx for x, kx in eq) / sum(x for x, _ in eq)
        # Bound derived from how precisely k is PUBLISHED, which changed on
        # 2026-09-14 from 3dp to 5dp. The 0.006 that stood here was set when the
        # figure printed at 3dp and was left behind by that change - against a 5dp
        # value it is roughly 1200x looser than the arithmetic warrants, so it would
        # have passed a materially wrong weighted average. A tolerance is only as
        # good as the precision it was derived from, and it must move with it.
        _k_pub = p["dd_model"][kkey]
        _k_dec = len(repr(float(_k_pub)).split(".")[1].rstrip("0")) if "." in repr(float(_k_pub)) else 0
        checks.append((f"{lab} portfolio k is the ex-cash weighted average of the sleeve k's",
                       abs(avg - _k_pub) <= 0.5 * 10 ** (-_k_dec) + 1e-12))
    checks.append(("every fund net CAGR is below its gross",
                   all(f["net_base"] < f["gross_php"] for f in p["funds"])))
    lt = p["lookthrough"]
    checks.append((f"look-through recorded for all {len(UNIV_IDS)} funds, Global Dividend included",
                   set(lt) == {f["id"] for f in FUNDS + ADD_FUNDS}))
    checks.append(("the Global Dividend mix is the target fund's country weights, renormalised",
                   abs(sum(GDIV_MIX.values()) - 1) < 1e-9
                   and all(abs(GDIV_MIX[r] - _GG[r] / sum(_GG.values())) < 0.0015 for r in _GG)
                   and LOOKTHROUGH["ATRGLDV"]["geo"] == [list(x) for x in GDIV_GEO["EUROPE"][:3]]))
    checks.append(("look-through gaps are declared, not fabricated",
                   all(v["kind"] == "gap" or v["rows"] for v in lt.values())))
    checks.append(("JEPQ top-10 weights are plausible (sum 30-60%)",
                   30 <= sum(r[1] for r in lt["ATRQIAP"]["rows"]) <= 60))
    # regression: peso figures must be reproducible from the displayed numbers
    def _ties(m):
        return (abs(1_000_000 * (1 + m["cagr"] / 100) ** HORIZON_Y - m["terminal_1m"]) < 1.0
                and abs(1_000_000 * (1 + m["maxdd"] / 100)
                        - m["worst_1m_from_open"]) < 1.0)
    vc = p["vol_channel"]
    checks.append(("the curve's forward-vol blend (context and the fund volatilities; no return tilt) is read against the long-run level",
                   vc["ramp_ref"] == "long-run"
                   and abs(vc["blend"] - vc["longrun"] - vc["ramp"]) < 0.011))
    # v107: no volatility tilt; the valuation tilt is the valuation path over years 1, 2-3, 4-5 and
    # 6-10 at 10/20/20/50, at the regional rate per point, on the equity share, none for cash.
    _vc = p["val_channel"]; _dv = next(d for d in p["drivers"] if d["name"] == VAL_DRIVER)
    _vb = round(0.1 * DRIVER_Y1[VAL_DRIVER][0] + 0.2 * rnd(DRIVER_Y23[VAL_DRIVER])
                + 0.2 * _dv["path"]["5Y"] + 0.5 * _dv["path"][HZ_LABEL], 4)
    checks.append(("every fund's valuation tilt reproduces from the valuation path (years 1, 2-3, 4-5, 6-10 at 10/20/20/50), none for cash and none at 10 years; no volatility tilt",
                   _vc["blend_5"] == _vb and _vc["w"] == {"1Y": 0.1, "3Y": 0.2, "5Y": 0.2, HZ_LABEL: 0.5}
                   and all(f2["tilt_valuation"] == rnd((_vb - NEUTRAL) * _vc["per_pt"]
                                                       * (0.0 if f2["id"] == "ATRPHMM" else f2["equity_share"])) + 0.0
                           and f2["tilt_valuation_10y"] == 0.0 and "tilt_vol" not in f2 and "tilt_vol_10y" not in f2
                           for f2 in p["funds"] + p["portfolio_b"]["funds"])))
    # v108: each region's year 1 is researched, its years 2-3 implied by the 3-year score, the path
    # monotone to years 4-5, and the four printed spans at 10/20/20/50 give the published blend.
    checks.append(("every region reads year 1 (researched), years 2-3 (implied), 4-5 and 6-10, and those four printed spans at 10/20/20/50 give its blend",
                   all(r["Y23"] == round((3 * r["3Y"] - r["1Y"]) / 2, 3)
                       and min(r["1Y"], r["5Y"]) <= r["Y23"] <= max(r["1Y"], r["5Y"]) and len(r["y1_why"]) > 80
                       and r["blend"] == round(0.1 * r["1Y"] + 0.2 * r["Y23"] + 0.2 * r["5Y"] + 0.5 * r[HZ_LABEL], 2)
                       for r in p["regions"].values())))
    _ab = p["analyses_by_year"]
    checks.append(("the four analyses' year-by-year table: A reads years 6-10 alone, B and C the four spans at 10/20/20/50, each row its forecasts' blend",
                   _ab["w_bd"] == [0.1, 0.2, 0.2, 0.5] and _ab["w_a"] == [0.0, 0.0, 0.0, 1.0]
                   and [r["analysis"] for r in _ab["rows"]].count("Regional ranking") == len(p["regions"])
                   and {r["analysis"] for r in _ab["rows"]} == {"Regional ranking", "Macro sentiment", "Market trend", "Market valuation"}
                   and all(r["bd"] == round(sum(w * x for w, x in zip(_ab["w_bd"], r["v"])), 2) and r["a"] == r["v"][-1]
                           for r in _ab["rows"])
                   and all(r["v"][-1] == NEUTRAL for r in _ab["rows"] if r["analysis"] != "Regional ranking")))
    # THE DRIVERS REACH THE RETURNS. The check that was missing for three weeks
    # is not "are the tilts plausible" - constant tilts are perfectly plausible -
    # but "does a driver score MOVE them". Each tilt must reproduce from its
    # calibration anchor and the driver score as PUBLISHED in the drivers list, so
    # editing a driver without the tilts following, or reverting a tilt to a typed
    # constant, both fail here.
    # Since 2026-10-26 the reading is each driver's horizon path averaged with the
    # published horizon weights, re-derived here from the published path.
    _dp = {d["name"]: wavg2((w, d["path"][h]) for h, w in p["hz_weights"].items()) for d in p["drivers"]}
    def _toward(seq, neu):
        """Each step moves toward neutral or holds, and never crosses it."""
        return all(min(x, neu) <= y <= max(x, neu) for x, y in zip(seq, seq[1:]))
    checks.append(("every driver's path moves from its reading now toward neutral, ends neutral, and averages as published",
                   all(_toward([d["score"]] + [d["path"][h] for h in HZ_KEYS], DRIVER_NEUTRAL)
                       and d["path"][HZ_LABEL] == DRIVER_NEUTRAL
                       and list(d["path"]) == list(HZ_KEYS) and _dp[d["name"]] == d["blend"]
                       and all(1 <= v <= 5 for v in d["path"].values()) and d["path_why"]
                       for d in p["drivers"])))
    checks.append(("the gauge at each horizon is the weighted composite of the driver path, moving from the headline toward neutral",
                   all(p["gauge_path"][h] == wavg2((d["weight"], d["path"][h]) for d in p["drivers"]) for h in HZ_KEYS)
                   and _toward([p["gauge"]] + [p["gauge_path"][h] for h in HZ_KEYS], NEUTRAL_5)
                   and p["gauge_blend"] == round(sum(p["gauge_path"][h] * w for h, w in p["hz_weights"].items()), 2)))
    _rs = (_dp["Monetary policy & liquidity"] - DRIVER_NEUTRAL) / (TILT_CAL["monetary"] - DRIVER_NEUTRAL)
    _es = (_dp["Geopolitics & energy"] - DRIVER_NEUTRAL) / (TILT_CAL["geopolitics"] - DRIVER_NEUTRAL)
    checks.append(("every rates tilt is transmitted from the Monetary driver",
                   all(f2["tilt_rates"] == rnd(f2["tilt_rates_cal"] * _rs) for f2 in p["funds"])))
    checks.append(("every energy tilt is transmitted from the Geopolitics driver",
                   all(f2["tilt_energy"] == rnd(f2["tilt_energy_cal"] * _es) for f2 in p["funds"])))
    # THE 10-YEAR VIEW (2026-10-26), Portfolio A's column, re-derived from the published
    # 10-year scores: each region's anchor, the curve's years 6-10, the drivers' 10-year
    # readings (neutral, so no rates or energy tilt) and no trend.
    _all_f = p["funds"] + p["portfolio_b"]["funds"]
    def _rs10(f2):
        mix = f2["region_mix"] or {f2["region"]: 1.0}
        return sum(p["regions"][r][HZ_LABEL] * w for r, w in mix.items())
    checks.append(("every fund's 10-year column re-derives from the 10-year scores",
                   all(abs(f2["regional_score_10y"] - round(_rs10(f2), 2)) < 1e-9
                       and f2["tilt_regional_10y"] == rnd((_rs10(f2) - NEUTRAL) * REGIONAL_TILT_PER_PT
                                                          * (f2["equity_share"] if f2["equity_share"] != 1.0 else 1.0)) + 0.0
                       and f2["tilt_rates_10y"] == 0.0 and f2["tilt_energy_10y"] == 0.0
                       and f2["tilt_total_10y"] == rnd(f2["tilt_regional_10y"] + f2["tilt_valuation_10y"])
                       and abs(f2["net_10y"] - round(f2["net_base"] + f2["tilt_total_10y"], 2)) < 0.006
                       for f2 in _all_f)))
    # THE FORWARD VOLS reproduce from the printed implied column, segment by segment,
    # and the blend the vol channel reads is their horizon-weighted average.
    _fw_ok, _pv = True, (0.0, 0.0)
    for v in p["vol_ts"]:
        _fw = math.sqrt((v["years"] * v["implied"] ** 2 - _pv[0] * _pv[1] ** 2) / (v["years"] - _pv[0]))
        _fw_ok = _fw_ok and abs(v["forward"] - _fw) < 0.006 and v["from_years"] == _pv[0]
        _pv = (v["years"], v["implied"])
    checks.append(("every forward vol reproduces from the printed implied curve, and the blend is their weighted average",
                   _fw_ok and abs(vc["blend"] - sum(v["forward"] * p["hz_weights"][v["label"]]
                                                    for v in p["vol_ts"])) < 0.006))
    # THE TREND'S FOUR HORIZONS: 1-year momentum on the quarters, 3- and 5-year reversal
    # on the annualised trailing returns, the anchor at neutral - all from printed figures.
    _tr = p["trend"]
    def _trend_ok(v):
        ok = True
        for h in _tr["long"]:
            l, y = h["label"], h["years"]
            zz = round(math.sqrt(y) * (math.log(1 + v["ret"][l] / 100) - math.log(1 + v["mu"] / 100))
                       / (v["sigma"] / 100), 2)
            ok = ok and v["z"][l] == zz
        zr = round(sum(v["z"][h["label"]] for h in _tr["long"]) / len(_tr["long"]), 2)
        ok = ok and v["z_rev"] == zr
        for h in HZ_KEYS:
            w = _tr["w"][h]
            want = (round(min(5.0, max(1.0, 3.0 + w["mom"] * v["z"]["1Y"] - w["rev"] * _tr["reversal"] * zr)), 2)
                    if h in _tr["views"] else _tr["anchor"])
            ok = ok and v["score"][h] == want
        ok = ok and v["score"][HZ_LABEL] == _tr["anchor"] and list(v["score"]) == list(HZ_KEYS)
        return ok and v["blend"] == round(sum(v["score"][h] * w for h, w in p["hz_weights"].items()), 2)
    checks.append(("every trend view is scored by its years of momentum and reversal, neutral at 10, from its printed returns",
                   all(_trend_ok(v) for v in list(_tr["sleeves"].values()) + list(_tr["alt_built"].values()))
                   and all(set(v["ret"]) == {"1Y", "3Y", "5Y"} for v in _tr["sleeves"].values())))
    _tds = [d_ for v in _tr["sleeves"].values() for d_ in v["trail_date"].values() if d_]
    # v110: a sleeve past 75 days passes only flagged, with its date printed in its source, and under 105.
    _tage = lambda d_: (_dt.date.fromisoformat(AS_OF) - _dt.date.fromisoformat(d_)).days
    _dlong = lambda d_: f"{_dt.date.fromisoformat(d_).day} {_dt.date.fromisoformat(d_):%b %Y}"
    checks.append(("every dated trailing return is on or before the as-of date and under 75 days old, or flagged stale with its date shown",
                   all(set(v["trail_date"]) == {"3Y", "5Y"} for v in _tr["sleeves"].values())
                   and all(0 <= _tage(d_) <= 75
                           or (v.get("trail_stale") and _tage(d_) <= 105 and _dlong(d_) in v["trail_source"])
                           for v in _tr["sleeves"].values() for d_ in v["trail_date"].values() if d_)
                   and all(not v.get("trail_stale") or any(_tage(d_) > 75 for d_ in v["trail_date"].values() if d_)
                           for v in _tr["sleeves"].values())))
    checks.append(("the trend's momentum and reversal shares are the years each view covers: 3Y 1/3 and 2/3, 5Y all reversal, 10Y neither",
                   _tr["w"] == {"3Y": {"mom": 0.3333, "rev": 0.6667}, "5Y": {"mom": 0.0, "rev": 1.0},
                                HZ_LABEL: {"mom": 0.0, "rev": 0.0}} and _tr["views"] == ["3Y", "5Y"]))
    checks.append(("the horizon weights are each view's share of the ten years and sum to 1",
                   p["hz_weights"] == {"3Y": 0.3, "5Y": 0.2, HZ_LABEL: 0.5}
                   and abs(sum(p["hz_weights"].values()) - 1) < 1e-9))
    checks.append(("every fund's tilt column adds up to its published total",
                   all(rnd(f2["tilt_regional"] + f2["tilt_rates"] + f2["tilt_energy"]
                             + f2["tilt_trend"] + f2["tilt_valuation"]) == f2["tilt_total"]
                       for f2 in p["funds"])))
    # ---- the market-trend channel (added 2026-10-07) ----
    _tr = p["trend"]
    _end = _dt.date.fromisoformat(_tr["end"])
    _ao = _dt.date.fromisoformat(AS_OF)
    _qe = lambda y, m: _dt.date(y, m, 1) - _dt.timedelta(days=1)     # the day before a quarter starts
    _last_qe = _qe(_ao.year, 3 * ((_ao.month - 1) // 3) + 1)         # the last quarter-end before AS_OF
    checks.append(("the trend window ends on the last quarter-end before the as-of date, the end of its last quarter",
                   _end == _last_qe and _end < _ao
                   and TREND_Q[-1] == f"{_end.year}Q{(_end.month - 1) // 3 + 1}"))
    def _cmp(xs):
        q_ = 1.0
        for x in xs: q_ *= 1 + x / 100
        return (q_ - 1) * 100
    checks.append(("every trend quarter reproduces from its months, where months are given",
                   all(abs(v["quarters"][k] - round(_cmp(m), 2)) < 1e-9
                       for v in _tr["sleeves"].values() for k, m in v["monthly"].items())))
    checks.append(("every trend quarter is within 0.05pp of the index provider's own figure",
                   all(abs(v["quarters"][k] - x) <= 0.05
                       for v in _tr["sleeves"].values() for k, x in v["cross_check"].items())))
    checks.append(("the QQQ 2025 months compound to the published calendar-year 20.77%",
                   abs(_cmp([2.16, -2.70, -7.59, 1.40, 9.18, 6.39, 2.42, 0.95, 5.38]
                            + TREND_INPUTS["ATRQIAP"]["monthly"]["2025Q4"]) - 20.77) < 0.01))
    checks.append(("the IXN Jan-Aug 2026 months compound to the published 28.22% year-to-date",
                   abs(_cmp(TREND_INPUTS["ATRGTEC"]["monthly"]["2026Q1"]
                            + TREND_INPUTS["ATRGTEC"]["monthly"]["2026Q2"]
                            + TREND_INPUTS["ATRGTEC"]["monthly"]["2026Q3"][:2]) - 28.22) < 0.01))
    _ok = True
    for fid, v in _tr["sleeves"].items():
        for h in _tr["horizons"]:
            r_ = round(_cmp([v["quarters"][k] for k in _tr["quarters"][-h["quarters"]:]]), 2)
            z_ = round((math.log(1 + r_ / 100) - h["years"] * math.log(1 + v["mu"] / 100))
                       / (v["sigma"] / 100 * math.sqrt(h["years"])), 2)
            _ok &= (r_ == v["ret"][h["label"]] and z_ == v["z"][h["label"]])
        _ok &= v["score"][HZ_LABEL] == _tr["anchor"] == NEUTRAL_5
        _ok &= v["blend"] == round(sum(v["score"][k] * w for k, w in p["hz_weights"].items()), 2)
        _ok &= v["tilt"] == rnd((v["blend"] - _tr["anchor"]) * _tr["tilt_per_pt"])
        _ok &= abs(v["sigma"] - round(v["beta"] * (p["sp_vol_lt"] - MACRO["variance_risk_premium"]), 2)) < 1e-9
    checks.append(("every trend return, z-score, score, blend and tilt reproduces from the printed figure before it",
                   _ok))
    checks.append(("the trend scheme can never move a sleeve by more than its stated full-signal 0.30pp",
                   all(abs(v["tilt"]) <= 0.30 + 1e-9 for v in _tr["sleeves"].values())))
    # Every fund, all eleven (2026-10-22): its trend market's tilt, at its equity share;
    # none where no series is sourced, and none for cash.
    _all11 = p["funds"] + p["portfolio_b"]["funds"]
    checks.append(("every fund's trend tilt is its market's published tilt at its equity share; cash carries none",
                   all(f2["tilt_trend"] == ((_tr["sleeves"][f2["trend_market"]]["tilt"] if f2["equity_share"] == 1.0
                                             else rnd(_tr["sleeves"][f2["trend_market"]]["tilt"] * f2["equity_share"]) + 0.0)
                                            if f2["trend_market"] else 0.0)
                       for f2 in _all11)
                   and "ATRPHMM" not in _tr["sleeves"]
                   and all(f2["trend_market"] in (None, *_tr["sleeves"]) for f2 in _all11)))
    checks.append(("each trend market's beta is the one its fund's volatility is built on",
                   abs(FUNDS[1]["vol_beta"] - TREND_INPUTS["ATRQIAP"]["beta"] * JEPQ_VOL / NDX_VOL) < 1e-12
                   and abs(FUNDS[2]["vol_beta"] - TREND_INPUTS["ATRASEQ"]["beta"] * 0.92) < 1e-12
                   and abs(FUNDS[3]["vol_beta"] - TREND_INPUTS["ATRGTEC"]["beta"]) < 1e-12
                   and abs(ADD_FUNDS[_ADD_IX["ATRGHCP"]]["vol_beta"] - TREND_INPUTS["ATRGHCP"]["beta"]) < 1e-12
                   and abs(ADD_FUNDS[_ADD_IX["M_GEO"]]["vol_beta"] - TREND_INPUTS["M_GEO"]["beta"] * 1.15) < 1e-12))
    # EVERY GROSS RETURN REPRODUCES FROM ITS NAMED COMPONENTS, and every component
    # it uses is quoted in its own note. The typed-7.2 defect is exactly the case
    # this catches: a number that its documented recipe does not produce.
    _M = MACRO
    _recipes = {
        "ATRQIAP": ((_M["ltcma_us_eq"] + _M["ndx_growth_premium"]) * _M["qiap_capture"] / 100
                    + _M["qiap_premium_lr"],
                    [_M["qiap_capture"], _M["qiap_premium_lr"], _M["ltcma_us_eq"], _M["ndx_growth_premium"]]),
        "ATRASEQ": (_M["ltcma_em_eq"] + _M["asia_rerating"] - _M["asia_div_drag"],
                    [_M["ltcma_em_eq"], _M["asia_rerating"], _M["asia_div_drag"]]),
        "ATRGTEC": (_M["ltcma_us_eq"] + _M["tech_growth_premium"] - _M["tech_derating"],
                    [_M["ltcma_us_eq"], _M["tech_growth_premium"], _M["tech_derating"]]),
        # the six added 2026-10-22: global equity with no sector premium, and the two
        # multi-asset blends from their legs
        **{k: (_M["ltcma_global_eq"], [_M["ltcma_global_eq"]]) for k in ("ATRGHCP", "M_GINF", "M_GEO", "M_GCT")},
        "ATRAMIP": (0.5 * (_M["ltcma_em_eq"] + _M["asia_rerating"] - _M["asia_div_drag"]) + 0.5 * _M["ltcma_us_ig"],
                    [_M["ltcma_em_eq"], _M["asia_rerating"], _M["asia_div_drag"], _M["ltcma_us_ig"]]),
        "M_GALL": (0.6 * _M["ltcma_global_eq"] + 0.4 * _M["ltcma_global_agg"],
                   [_M["ltcma_global_eq"], _M["ltcma_global_agg"]]),
    }
    _fsrc = {f2["id"]: f2 for f2 in FUNDS + ADD_FUNDS}
    checks.append(("every equity gross return reproduces from its named components",
                   all(abs(_fsrc[k]["gross_usd"] - v) < 0.005 for k, (v, _) in _recipes.items())))
    checks.append(("every component of a gross return is quoted in that fund's note",
                   all(all(f"{c}%" in _fsrc[k]["gross_note"] for c in comps)
                       for k, (_, comps) in _recipes.items())))
    checks.append(("no base return credits volatility rising from spot (counted once, in the tilt)",
                   not any(re.search(r"implied vol rises|as vol rises|->\s*19", f2["gross_note"])
                           for f2 in FUNDS)))
    checks.append(("peso figures reconcile with the displayed CAGR and drawdown",
                   _ties(p["baseline"]["under_macro"])
                   and all(_ties(p[f"portfolio_{x_}"][r_]) for x_ in "abc" for r_ in ("macro", "base"))))
    # regression: no feasible portfolio may exceed the stated drawdown budget
    cap = p["portfolio_b"]["dd_cap"]
    # Each pick on the column it was CHOSEN on, by the raw route: A on the 10-year view
    # since v68 (this read the long-run column, A's before then, until v77), B on the macro
    # view. On another column a pick may sit outside; the page says so from in_budget.
    checks.append(("no pick exceeds the drawdown budget on the column it was chosen on",
                   abs(port_dd(PA_W, "net_10y", UNIV)) <= DD_CAP + 1e-9
                   and abs(port_dd(PB_W, "net_macro", UNIV)) <= DD_CAP + 1e-9
                   and abs(port_dd(PC_W, "net_macro", UNIV)) <= DD_CAP + 1e-9))
    # FEASIBILITY MUST MEAN THE SAME THING ON BOTH ROUTES. The constraint is tested
    # on the true drawdown, deliberately; the page prints the reader-reproducible
    # one. Nothing had been asserting that a portfolio admitted by the first is not
    # shown breaching the cap by the second. They agree today, but only because the
    # two routes happen to land the same side of every boundary - the same
    # coincidence that let the headline rows reconcile by luck.
    checks.append(("every feasible portfolio respects the cap on the PUBLISHED "
                   "drawdown too",
                   all(abs(m[1]) <= DD_CAP + 1e-9 and abs(m[2]) <= DD_CAP + 1e-9
                       for x in _PK for m in _PK[x].band)))
    # The published cap must BE the enforced cap. Publishing a rounded, looser
    # figure made this very check unable to bite: it read the published 26.0
    # while the optimiser enforced 25.97. (Audit 2026-09-08.)
    checks.append(("the published drawdown cap is the one actually enforced, the same for A, B and C",
                   abs(cap - DD_CAP) < 5e-9
                   and p["portfolio_a"]["dd_cap"] == p["portfolio_b"]["dd_cap"] == p["portfolio_c"]["dd_cap"]))
    # THE OWNER'S BUDGET (v75): 25%, enforced on every pick; the derivation it replaced is
    # published beside it, and a reader can still rebuild that from the reference baseline.
    checks.append(("the budget is the band's recommended step from the owner's 25% base, the one enforced, dated",
                   cap == p["dd_budget"]["cap"] == p["dd_gauge"]["recommended_cap"] == DDG_RECOMMENDED
                   and p["dd_budget"]["base"] == 25.0 == DD_BUDGET_OWNER and p["dd_budget"]["source"] == "band"
                   and p["dd_budget"]["date"] <= p["dd_budget"]["band_date"] <= AS_OF))
    # MAXIMUM GROWTH (v77): each pick is the highest net CAGR its budget allows - nothing
    # feasible prints a higher CAGR on its column.
    checks.append(("A and B are the highest net CAGR the budget allows on their own column (no tie tolerance)",
                   PIN_TIE_PP == 0.0 == p["universe"]["tie_pp"]
                   and _PK["a"].best == p["portfolio_a"]["ten"]["cagr"] and _PK["b"].best == p["portfolio_b"]["macro"]["cagr"]))
    checks.append(("the derived reference it replaced is the baseline's macro drawdown less the stated improvement",
                   abs(p["dd_budget"]["derived_ref"] - round(abs(p["baseline"]["under_macro"]["maxdd"])
                                                              - DD_BUDGET_IMPROVEMENT, 2)) < 5e-9
                   and abs(DD_BUDGET_IMPROVEMENT - round(2.0 * p["dd_model"]["horizon_scalar"], 2)) < 5e-9))
    # THE BUDGET GAUGE (v75): every part re-derived from the published inputs it reads.
    _dg = p["dd_gauge"]
    # Years 4-5 and the 10-year anchor are the published driver gauge and trend at those views; year 1
    # and years 2-3 are the spans' own (v103, checked below). Every part reads the mean of its two.
    # v106: three parts - the six drivers other than valuation, re-weighted; the trend; valuation alone.
    _ndv = [d for d in p["drivers"] if d["name"] != DDG_VAL]; _wsum = sum(d["weight"] for d in _ndv)
    _vd = next(d for d in p["drivers"] if d["name"] == DDG_VAL)
    checks.append(("the budget gauge's parts are the six non-valuation drivers' paths, the trend scores and the valuation path where the views coincide, each reading their mean",
                   all(_dg["parts"][h]["macro"] == rnd(sum(d["weight"] * d["path"][h] for d in _ndv) / _wsum)
                       and _dg["parts"][h]["valuation"] == rnd(_vd["path"][h])
                       and _dg["parts"][h]["trend"] == round(sum(v["score"][h] for v in p["trend"]["sleeves"].values())
                                                             / len(p["trend"]["sleeves"]), 2)
                       for h in ("5Y",))
                   and all(_dg["parts"][h]["reading"] == _hu2(sum(Decimal(repr(_dg["parts"][h][k])) for k in _dg["reading_of"])
                                                              / len(_dg["reading_of"]))
                           for h in _dg["parts"])
                   and abs(sum(_dg["macro_w"].values()) - 1) < 1e-5 and DDG_VAL not in _dg["macro_w"]))
    # v90 (owner, 2026-11-03): volatility is out of the reading. It may be published beside it
    # as context - the curve's own forward vol - but no volatility score may come back in.
    checks.append(("volatility is not in the budget gauge's reading: context only, and the VIX guard on a raise",
                   _dg["reading_of"] == ["macro", "trend", "valuation"]
                   and all(set(_dg["parts"][h]) == {"macro", "trend", "valuation", "reading", "vol_forward", "years"}
                           for h in _dg["parts"])
                   and all(_dg["parts"][h]["vol_forward"] == next(v["forward"] for v in p["vol_ts"] if v["label"] == h)
                           for h in ("5Y", HZ_LABEL))
                   and _dg["parts"]["6M"]["vol_forward"] == round(horizon_vol(0.5), 2) == _dg["vol_6m"]
                   and _dg["vol_1y"] == round(horizon_vol(1.0), 2)
                   and abs(0.5 * _dg["parts"]["6M"]["vol_forward"] ** 2 + 0.5 * _dg["parts"]["12M"]["vol_forward"] ** 2
                           - _dg["vol_1y"] ** 2) < 0.15
                   and "vol_step" not in _dg
                   and any(g["name"] == "vix" and g["applies_to"] == "raise" for g in _dg["guards"])))
    # v112 (owner, 2026-11-17): months 1-6 and 7-12, years 2-3 and 4-5 at 10/10/40/40; the 10-year
    # anchor shown, neutral on every part, and not weighted.
    checks.append(("the budget gauge reads months 1-6, months 7-12, years 2-3 and years 4-5 by their share of the first five years (10/10/40/40), the 10-year anchor shown, neutral and unweighted",
                   _dg["views"] == ["6M", "12M", "3Y", "5Y"] and _dg["w"] == {"6M": 0.1, "12M": 0.1, "3Y": 0.4, "5Y": 0.4}
                   and _dg["spans"] == {"6M": [0.0, 0.5], "12M": [0.5, 1.0], "3Y": [1.0, 3.0], "5Y": [3.0, 5.0]}
                   and _dg["value"] == _hu2(sum(Decimal(repr(_dg["parts"][h]["reading"])) * Decimal(repr(_dg["w"][h]))
                                                for h in _dg["views"]))
                   and 1.0 <= _dg["value"] <= 5.0 and list(_dg["parts"]) == ["6M", "12M", "3Y", "5Y", HZ_LABEL]
                   and _dg["anchor"] == HZ_LABEL and HZ_LABEL not in _dg["w"]
                   and all(_dg["parts"][HZ_LABEL][k] == NEUTRAL_5 for k in ("macro", "trend", "valuation", "reading"))))
    # THE 1-YEAR VIEW (v103). Years 2-3 are implied, so year 1 and years 2-3 average back to the
    # 3-year reading the portfolios read; every path moves from the reading now toward neutral, year by
    # year, never past it; the macro parts are the weighted drivers on 1-5; the trend parts are each
    # sleeve's span score, and years 4-5 reproduce the 5-year trend exactly.
    _ddr = _dg["drivers"]
    _toward = lambda xs: all((a - DRIVER_NEUTRAL) * (b - DRIVER_NEUTRAL) >= 0
                             and abs(b - DRIVER_NEUTRAL) <= abs(a - DRIVER_NEUTRAL) + 1e-9
                             for a, b in zip(xs, xs[1:]))
    checks.append(("each driver's year-1 and six-month readings are researched and dated, months 7-12 and years 2-3 are implied, and the path moves toward neutral",
                   len(_ddr) == len(DRIVERS) and AS_OF <= _dg["y1_date"] <= REVIEW_DATE
                   and AS_OF <= _dg["m6_date"] <= REVIEW_DATE
                   and all(1.0 <= r["y1"] <= 5.0 and len(r["why"]) > 60 and 1.0 <= r["m6"] <= 5.0 and len(r["why_m6"]) > 60
                           and abs((r["y1"] + 2 * r["y23"]) / 3 - r["y3_avg"]) < 1e-9
                           and abs((r["m6"] + r["m712"]) / 2 - r["y1"]) < 1e-9
                           and r["y3_avg"] == DRIVER_PATH[r["name"]]["3Y"] and r["y45"] == DRIVER_PATH[r["name"]]["5Y"]
                           and _toward([r["now"], r["m6"], r["m712"], r["y23"], r["y45"], DRIVER_NEUTRAL])
                           and _toward([r["now"], r["y1"], r["y23"], r["y45"], DRIVER_NEUTRAL]) for r in _ddr)))
    _ddn = [r for r in _ddr if r["name"] != DDG_VAL]; _ddv = next(r for r in _ddr if r["name"] == DDG_VAL)
    _w6 = sum(r["weight"] for r in _ddn)
    _spk = {"6M": "m6", "12M": "m712", "3Y": "y23", "5Y": "y45"}
    checks.append(("the gauge's macro parts are the six non-valuation drivers for each span, re-weighted, on 1-5",
                   all(_dg["parts"][h]["macro"] == rnd(sum(r["weight"] * r[k] for r in _ddn) / _w6) for h, k in _spk.items())))
    checks.append(("the gauge's valuation parts are the valuation driver's own path, span by span, on 1-5, and the Budget tab's record of it is that path",
                   all(_dg["parts"][h]["valuation"] == rnd(_ddv[k]) for h, k in _spk.items())
                   and all(_dg["valuation"][k] == _ddv[k] for k in ("now", "m6", "m712", "y1", "y23", "y45"))))
    # v112: months 1-6 are each sleeve's half-year momentum, z from its last two quarters; months 7-12 what
    # year 1's momentum leaves (2 x year 1 - months 1-6), so the two halves average back to year 1.
    _t6ok = all(_dg["trend_6m"][f]["ret"] == round(_compound([TREND[f]["quarters"][k] for k in TREND_Q[-2:]]), 2)
                and _dg["trend_spans"]["6M"][f] == _dg["trend_6m"][f]["score"]
                == round(min(5.0, max(1.0, 3.0 + _dg["trend_6m"][f]["z"])), 2)
                and (abs(_dg["trend_spans"]["6M"][f] + _dg["trend_spans"]["12M"][f] - 2 * _dg["trend_y1"][f]) < 0.0051
                     or _dg["trend_spans"]["12M"][f] in (1.0, 5.0))
                and _dg["trend_y1"][f] == round(min(5.0, max(1.0, 3.0 + TREND[f]["z"]["1Y"])), 2) for f in TREND)
    checks.append(("the gauge's trend parts average each sleeve's span score; months 1-6 are the half-year momentum, months 7-12 the rest of year 1's, and years 4-5 the 5-year trend",
                   all(_dg["parts"][h]["trend"] == round(sum(_dg["trend_spans"][h].values()) / len(TREND), 2)
                       for h in _dg["views"]) and _t6ok
                   and all(_dg["trend_spans"]["5Y"][f] == TREND[f]["score"]["5Y"] for f in TREND)))
    # v112: splitting year 1 into halves cannot move the reading - months 7-12 are implied from year 1 -
    # so the same inputs on the v103-v111 rule (year 1 whole, 20/40/40) land within a rounding step.
    checks.append((f"splitting year 1 into months 1-6 and 7-12 leaves the reading where year 1 whole puts it ({_dg['value']} vs {_dg['value_v111']})",
                   abs(_dg["value"] - _dg["value_v111"]) <= 0.011 and _dg["value_v111"] == DDG_VALUE_V111))
    # The split cannot move the reading: the same inputs read on the pre-v103 rule (3 and 5 years at
    # 60 / 40) land within a rounding step of it - the restated month-end review rests on this.
    _vp = {h: {n: DRIVER_PATH[n][h] for n in DRIVER_PATH} for h in ("3Y", "5Y")}
    _old = _hu2(sum(Decimal(repr(_hu2((Decimal(repr(_macro_part(_vp[h]))) + Decimal(repr(_ddg_trend(h)))
                                       + Decimal(repr(rnd(_vp[h][DDG_VAL])))) / 3))) * Decimal(w)
                    for h, w in (("3Y", "0.6"), ("5Y", "0.4"))))
    checks.append((f"splitting year 1 out leaves the reading where the 3-and-5-year rule puts it ({_dg['value']} vs {_old})",
                   abs(_dg["value"] - _old) <= 0.011))
    _bands = _dg["bands"]
    # ONE NUMBER, ONE ARITHMETIC (v88): each budget step prints the CAGR its own search
    # ranked on. Two summation routes printed 7.20 beside a "best" of 7.21 on Python 3.13.
    checks.append(("every budget step's printed CAGR is the best its search found",
                   all(e["cagr"] == e["best"] for alt in p["dd_gauge"]["alt"].values() for e in alt.values())))
    checks.append(("the gauge's bands tile 1-5 without a gap, step 1pp from 20% to 30% (owner, 16 Nov), hold at the owner's 25% from 2.80 to 3.20 and each inner step 0.15 wide (owner, 16 Nov, v109)",
                   _bands[0]["lo"] == 1.0 and _bands[-1]["hi"] == 5.0
                   and all(a["hi"] == b["lo"] for a, b in zip(_bands, _bands[1:]))
                   and [b["cap"] for b in _bands] == [float(c) for c in range(20, 31)]
                   and any(b["cap"] == p["dd_budget"]["base"] and (b["lo"], b["hi"]) == (2.8, 3.2) for b in _bands)
                   and _dg["hold"] == [2.8, 3.2] and _dg["step_w"] == 0.15
                   # every step but the two end ones is 0.15 wide; the ends take the rest of 1-5
                   and all(abs(b["hi"] - b["lo"] - 0.15) < 1e-9 for b in _bands[1:-1] if b["cap"] != p["dd_budget"]["base"])
                   and (_bands[0]["hi"], _bands[-1]["lo"]) == (2.2, 3.8)
                   and any(b["cap"] == p["dd_budget"]["base"] and b["lo"] <= 3.0 < b["hi"] for b in _bands)
                   and _dg["band"]["lo"] <= _dg["value"] < _dg["band"]["hi"] + (1e-9 if _dg["band"]["hi"] == 5.0 else 0)))
    # runbook 107: a weighted view that is neutral by construction pins the gauge inside
    # its outer bands. Drive the weighted views to 1 and to 5, the 10-year held where it is.
    _ext = lambda v: round(sum((v if h != HZ_LABEL else _dg["parts"][h]["reading"]) * w
                               for h, w in _dg["w"].items()), 2)
    checks.append(("every band of the gauge is reachable: the weighted views at 1 and at 5 reach the 20% and 30% bands",
                   _ext(1.0) < _bands[0]["hi"] and _ext(5.0) >= _bands[-1]["lo"]))
    # v109: and REALISTICALLY reachable - the stylized worst case reaches the floor, the best case one of
    # the top two steps, and an expensive boom does not raise the budget.
    _rc = {r["name"]: r for r in _dg["reach"]}
    checks.append(("the band fits the gauge's reach: the worst stylized case reaches 20%, the best 29% or more, an expensive boom no raise",
                   _rc["Every input at its worst"]["cap"] == 20.0 and _rc["Every input at its best"]["cap"] >= 29.0
                   and _rc["A strong but expensive boom, 2021-like"]["cap"] <= p["dd_budget"]["base"]
                   and all(next(b["cap"] for b in _bands if b["lo"] <= r["value"] < b["hi"] or (b["hi"] == 5.0 and r["value"] == 5.0)) == r["cap"]
                           for r in _dg["reach"])))
    _gd = {g["name"]: g for g in _dg["guards"]}
    _rz = _dg["band"]["cap"] > p["dd_budget"]["base"]
    _okstep = all(g["ok"] for g in _dg["guards"] if g["applies_to"] == "any step" or (_rz and g["applies_to"] == "raise"))
    checks.append(("the recommendation follows the band only when every guard that applies is clear, never past the 20-30% band",
                   _gd["geopolitics"]["ok"] == (_gd["geopolitics"]["reading"] > _gd["geopolitics"]["floor"])
                   and _gd["vix"]["ok"] == (p["macro"]["vix_latest"] <= p["macro"]["vix_longrun"])
                   and _gd["persistence"]["ok"] == (_gd["persistence"]["reviews"] >= _gd["persistence"]["needed"]
                                                    and _gd["persistence"]["ok"])
                   and _dg["recommended_cap"] == (_dg["band"]["cap"] if _okstep else p["dd_budget"]["base"])
                   and _bands[0]["cap"] <= _dg["recommended_cap"] <= _bands[-1]["cap"]
                   # the derived reference the base replaced sits inside the widened band
                   and _bands[0]["cap"] <= p["dd_budget"]["derived_ref"] <= _bands[-1]["cap"]))
    # THE MONTH-END RECORD IS KEPT (v88): the October review was due at the 31 Oct roll and
    # nothing would have failed had it been skipped. Every month-end from the band's first
    # month to the as-of date has one reading, in order, on the 1-5 scale.
    _me, _y, _m = [], *map(int, DD_BUDGET_BAND_DATE.split("-")[:2])
    while True:
        _d_me = (_dt.date(_y + _m // 12, _m % 12 + 1, 1) - _dt.timedelta(days=1))
        if _d_me >= _asof: break
        _me.append(_d_me.isoformat()); _y, _m = _y + _m // 12, _m % 12 + 1
    checks.append(("every month-end since the band began setting the budget has its gauge review on record",
                   [d_ for d_, _ in DDG_REVIEWS] == _me
                   and all(1.0 <= v_ <= 5.0 for _, v_ in DDG_REVIEWS)
                   and [list(r) for r in _dg["reviews"]] == [list(r) for r in DDG_REVIEWS]))
    _alt = _dg["alt"]
    checks.append(("the gauge's step in force is the published A, B and C, and each step's picks sit inside their own cap",
                   all(_alt[f"{DD_CAP:.0f}"][x]["weights"] == p[f"portfolio_{x}"]["weights"] for x in "abc")
                   and all(abs(_alt[c][x]["maxdd"]) <= float(c) + 1e-9 for c in _alt for x in "abc")
                   and all(set(_alt[c]) == {"a", "b", "c"} for c in _alt)))
    # EACH ON ITS OWN HORIZON (v80): the step in force reports A on its 10-year view and B
    # on the 1/3/5/10-year view, and so do A's what-ifs - and on the 10-year view the four
    # near-horizon what-ifs (volatility, drags, trend twice) cannot move A at all.
    _wiu = p["universe"]["what_if"]
    checks.append(("A and B are reported on their own horizons: the step in force and A's what-ifs on the 10-year view, B's on 1/3/5/10",
                   _alt[f"{DD_CAP:.0f}"]["a"]["cagr"] == p["portfolio_a"]["ten"]["cagr"]
                   and _alt[f"{DD_CAP:.0f}"]["a"]["maxdd"] == p["portfolio_a"]["ten"]["maxdd"]
                   and _alt[f"{DD_CAP:.0f}"]["b"]["cagr"] == p["portfolio_b"]["macro"]["cagr"]
                   and _alt[f"{DD_CAP:.0f}"]["c"]["cagr"] == p["portfolio_c"]["macro"]["cagr"]
                   and all(_wiu[k]["a"]["cagr"] == p["portfolio_a"]["ten"]["cagr"]
                           for k in ("valuation_off", "drags_neutral", "trend_off", "trend_alt"))))
    checks.append(("a looser step never lowers the best return the rule can reach",
                   all(_alt[a][x]["best"] <= _alt[b][x]["best"] + 1e-9
                       for x in "abc" for a, b in zip(sorted(_alt, key=float), sorted(_alt, key=float)[1:]))))
    checks.append(("the published horizon scalar reproduces the enforced one",
                   abs(p["dd_model"]["horizon_scalar"] - DD_HORIZON_SCALAR) < 5e-9))
    # PORTFOLIO B (chosen by the rule since v56). The checks are about measurement:
    # the grid, the matrix it is measured with, the budget, and that every figure
    # re-derives from the funds' own inputs.
    _pb = p["portfolio_b"]; _bw = _pb["weights"]
    _nu = len(UNIV_IDS)
    checks.append((f"Portfolio B: {_nu} weights on the 5% grid summing to 100",
                   len(_bw) == _nu and sum(_bw) == 100 and all(x % 5 == 0 for x in _bw)))
    _cd = CORR_U
    checks.append((f"the {_nu}-fund correlation extends the four-fund one: same block, symmetric, unit diagonal, positive definite",
                   all(_cd[i][j] == CORR[i][j] for i in range(4) for j in range(4))
                   and len(_cd) == _nu and all(len(r) == _nu for r in _cd)
                   and all(_cd[i][j] == _cd[j][i] for i in range(_nu) for j in range(_nu))
                   and all(_cd[i][i] == 1.0 for i in range(_nu)) and _chol_pd(_cd)))
    _bmu = sum(w / 100 * f["net_macro"] for w, f in zip(_bw, p["funds"] + _pb["funds"]))
    checks.append((f"Portfolio B's CAGR re-derives from its {_nu} funds ({_bmu:.2f} vs {_pb['macro']['cagr']})",
                   abs(_bmu - _pb["macro"]["cagr"]) < 0.005))
    checks.append((f"Portfolio B sits inside the drawdown budget ({_pb['macro']['maxdd']}% vs -{DD_CAP:.2f}%)",
                   _pb["in_budget"] and abs(_pb["macro"]["maxdd"]) <= DD_CAP + 1e-9))
    _fg = _pb["funds"][0]
    checks.append(("Global Dividend's fee is its trust fee plus its target fund's",
                   abs(_fg["fee_total"] - MACRO["gdiv_trust_fee"] - MACRO["gdiv_target_ocf"]) < 1e-9))
    checks.append(("no peso bond fund is left in the universe (removed 2026-10-21)",
                   not any("Bond" in f["name"] for f in UNIV[1])))
    # THE 22-FUND LIST (2026-10-22): every fund either searched or held out with its
    # reason, none both; and the factor model behind the added pairs reproduces the
    # typed block it was fitted to, to the two decimals both are published at.
    _ho = [x["short"] for x in p["universe"]["held_out"]]
    checks.append(("the 22-fund list is fully accounted for: searched or held out with a reason, never both",
                   p["universe"]["n_list"] == MACRO["review_list_n"] == 22
                   and not set(_ho) & set(p["portfolio_b"]["shorts"])
                   and len(set(_ho)) == len(_ho)
                   and all(len(x["why"]) > 20 for x in p["universe"]["held_out"])
                   and "US Equity Opportunity" in _ho))
    checks.append(("the factor model reproduces the typed five-fund block within 0.01",
                   all(abs(_FC[i][j] - CORR_5[i][j]) <= 0.01 + 1e-9 for i in range(5) for j in range(5))))
    # PORTFOLIO A: the highest 10-year net CAGR inside the drawdown budget (v77 rule).
    _pa = p["portfolio_a"]; _aw = _pa["weights"]
    _cons = lambda w: (len(w) == _nu and sum(w) == 100 and all(x % 5 == 0 for x in w)
                       and sum(1 for x in w if x) <= MACRO["pd_review_max_funds"]
                       and max(w) <= MACRO["pd_review_max_w"]
                       and w[0] >= MACRO["pd_review_min_cash"])
    # A FEE NOTE THAT SAYS NO PICK HOLDS THE FUND is a claim about the picks, and the
    # picks move on every roll. Global Allocation's carries one (its 1.50% re-run,
    # 2026-10-22); if a later roll put it in A or B, the note would go false
    # silently. (2026-10-23)
    # v98: the claim moved from Global Allocation's fee note to the target checks (it and Asia
    # Equity Opportunity each say "none of A, B, C or D holds it" - "A, B or D" from v101, "A, B or C"
    # from v142, D's retirement); the check reads both texts and every portfolio.
    _held_none = [i for i, f in enumerate(UNIV[0])
                  if re.search(r"(none|neither)(?: of A, B or C)? holds it",
                               f.get("fee_note", "") + " " + f["target_check"]["text"])]
    checks.append(("a fee note that says no portfolio holds its fund is still true",
                   bool(_held_none) and all(PA_W[i] == 0 and PB_W[i] == 0 and PC_W[i] == 0
                                            for i in _held_none)))
    checks.append(("Portfolios A and B obey the review's limits: 5% grid, at most "
                   f"{MACRO['pd_review_max_funds']} funds, {MACRO['pd_review_max_w']}% in any one, "
                   f"{MACRO['pd_review_min_cash']}% cash",
                   _cons(_aw) and _cons(_bw)))
    # THE ONE RULE, RE-CHECKED ON EACH PICK'S OWN SET: nothing feasible beats it by
    # more than the tie, and nothing inside the tie has a shallower drawdown.
    # The pick re-measured by summarise() must land on the figures the search saw.
    def _rule_ok(x, w):
        best = _PK[x].best; mine = summarise([v / 100 for v in w],
            "net_10y" if x == "a" else "net_macro", UNIV)   # C on B's column
        band = [m for m in _PK[x].band if m[0] >= best - PIN_TIE_PP - 1e-9]
        return (mine["cagr"] >= best - PIN_TIE_PP - 1e-9 and abs(mine["maxdd"]) <= DD_CAP + 1e-9
                and not any(abs(m[1]) < abs(mine["maxdd"]) - 1e-9 for m in band)
                and any(_full_units(m[4], m[5]) == [v // 5 for v in w] and m[0] == mine["cagr"]
                        and m[1] == mine["maxdd"] for m in band))
    checks.append(("A and B are each the rule's pick on their own column: A the 10-year view, B the 1/3/5/10-year blend",
                   _rule_ok("a", _aw) and _rule_ok("b", _bw)))
    # PORTFOLIO D, RETIRED (v142): nothing in the payload, the what-ifs, the budget steps or the drawdown
    # coefficients may still carry it.
    checks.append(("Portfolio D is retired: no portfolio_d, no D in any what-if or budget step, no d_k",
                   "portfolio_d" not in p and "d_k" not in p["dd_model"]
                   and all("d" not in v for v in p["universe"]["what_if"].values())
                   and all("d" not in v for v in p["dd_gauge"]["alt"].values())))
    # PORTFOLIO C, THE INCOME PORTFOLIO (owner, 2026-11-23, v125; the C of v111-v124 and the 50%-pinned C
    # before it are history). It must be two to five of C's five funds - the four that pay income and the
    # money market - each at 5% or more, nothing else; no main fund and no cap; the rule's pick over every
    # such mix on the 1/3/5/10-year view, inside the budget on both routes - and so in every what-if and
    # step. Every fund it may hold carries a payout record, and only the money market pays nothing.
    _wiv = p["universe"]["what_if"].values()
    _pc = p["portfolio_c"]; _cw = _pc["weights"]
    _cin = [UNIV_IDS.index(f) for f in C_FUNDS]
    _cok = lambda w: (len(w) == _nu and sum(w) == 100 and all(x % 5 == 0 for x in w)
                      and all(x == 0 for i, x in enumerate(w) if i not in _cin)
                      and C_MIN_FUNDS <= sum(1 for x in w if x) <= C_MAX_FUNDS)
    checks.append(("Portfolio C is two to five of the income funds and the money market, the rule's pick inside the budget on both routes",
                   _cok(_cw) and _pc["funds"] == list(C_FUNDS) and "fund" not in _pc and _pc["column"] == "net_macro"
                   and (_pc["min_funds"], _pc["max_funds"]) == (C_MIN_FUNDS, C_MAX_FUNDS) == (2, len(C_FUNDS))
                   and _pc["n_funds"] == sum(1 for x in _cw if x)
                   and _PK["c"].best == _pc["macro"]["cagr"] and _rule_ok("c", _cw)
                   and _pc["n_feasible"] == _PK["c"].n and _pc["n_total"] == UNIV_N_C == len(list(c_mixes()))
                   and _pc["in_budget"] and abs(port_dd(PC_W, "net_macro", UNIV)) <= DD_CAP + 1e-9
                   and all(_cok(v["c"]["weights"]) for v in _wiv) and all(_cok(_alt[c]["c"]["weights"]) for c in _alt)
                   and p["dd_model"]["c_k"] == round(port_k(PC_W, UNIV), 5)
                   and not any(re.fullmatch(r"[a-z]+_w_c_[a-z]+", k) for k in MACRO)))
    # v131: the age rule - C's age is the owner's on the review date, its cap 110 less it, and C, every count's best,
    # every what-if and every budget step hold no more than the cap in stocks
    _cst = lambda w: c_stock_pct(w) <= C_EQUITY_CAP + 1e-9
    checks.append(("Portfolio C holds no more in stocks than 110 less the owner's age, in every what-if, step and count",
                   _pc["age"] == OWNER_AGE == _age_on(REVIEW_DATE) and _pc["equity_cap"] == C_AGE_RULE - OWNER_AGE == 110 - OWNER_AGE
                   and _pc["stock_pct"] == c_stock_pct(_cw) and _cst(_cw) and _pc["cap_next_date"] > REVIEW_DATE
                   and _age_on(_pc["cap_next_date"]) == OWNER_AGE + 1
                   and all(_cst(v["c"]["weights"]) for v in _wiv) and all(_cst(_alt[c]["c"]["weights"]) for c in _alt)
                   and all(_cst(r["weights"]) for r in _pc["by_count"] if r["n_feasible"])))
    _pay = _pc["payout"]
    checks.append(("each of C's funds carries a payout record - the four income funds monthly or quarterly with sources, the money market none",
                   set(_pay) == set(C_FUNDS) and all(_pay[f]["sources"] and _pay[f]["basis"] for f in C_FUNDS)
                   and [f for f in C_FUNDS if _pay[f]["freq"] is None] == ["ATRPHMM"]
                   and all(_pay[f]["freq"] in ("monthly", "quarterly") for f in C_FUNDS if f != "ATRPHMM")
                   and all(f in UNIV_IDS for f in C_FUNDS)
                   and _pc["held_out_income"] == C_HELD_OUT_INCOME
                   and set(C_HELD_OUT_INCOME) <= {h[0] for h in MACRO["list22_held_out"]}))
    # v126: EVERY FUND'S PAYOUT AND EVERY PORTFOLIO'S INCOME. Every fund the search admits has a payout record;
    # a payer has a frequency, a trailing-12-month yield and its sources, a non-payer neither; C's set is exactly
    # the payers and the money market; and each portfolio's income re-derives from its weights - per fund, the
    # yield, the yield net of the trust fee, the pesos a year on P1,000,000, the monthly and quarterly payments.
    _fp = p["fund_payout"]
    _payers = [f for f in UNIV_IDS if _fp[f]["freq"]]
    checks.append(("every fund carries a payout record: a payer its frequency, trailing-12-month yield and sources, a non-payer none; C's set is the payers and the money market",
                   set(_fp) == set(UNIV_IDS) and p["payout_ttm_date"] == PAYOUT_TTM_DATE <= REVIEW_DATE
                   and all(_fp[f]["freq"] in ("monthly", "quarterly") and 0 < _fp[f]["ttm"] < 20 and _fp[f]["ttm_sources"]
                           and _fp[f]["sources"] for f in _payers)
                   and all(_fp[f]["ttm"] == 0 and not _fp[f]["ttm_sources"] and _fp[f]["sources"] for f in UNIV_IDS if f not in _payers)
                   and set(C_FUNDS) == set(_payers) | {"ATRPHMM"}))
    _incok = True
    for _k in ("portfolio_a", "portfolio_b", "portfolio_c"):
        _q = p[_k]; _in = _q["income"]; _g = _n = _mo = _qu = 0.0; _rows = []
        for _f, _x in zip(UNIV_IDS, _q["weights"]):
            if not _x or not _fp[_f]["freq"]: continue
            _fee = UNIV[1][UNIV_IDS.index(_f)]["fee_feeder"]; _nt = rnd(max(_fp[_f]["ttm"] - _fee, 0.0), 2)
            _rows.append((_f, _x, _fp[_f]["ttm"], _nt)); _g += _x * _fp[_f]["ttm"]; _n += _x * _nt
            if _fp[_f]["freq"] == "monthly": _mo += _x * _fp[_f]["ttm"] * 100
            else: _qu += _x * _fp[_f]["ttm"] * 100
        _incok = _incok and ([(r["id"], r["w"], r["ttm"], r["net"]) for r in _in["funds"]] == _rows
                             and _in["ttm_pct"] == rnd(_g / 100, 2) and _in["net_pct"] == rnd(_n / 100, 2)
                             and _in["per_1m"] == _hu0(_g * 100) and _in["per_1m_net"] == _hu0(_n * 100)
                             and _in["monthly_1m"] == _hu0(_mo / 12) and _in["quarterly_1m"] == _hu0(_qu / 4)
                             and _in["no_payout_w"] + sum(r[1] for r in _rows) == 100
                             and _in["net_pct"] <= _in["ttm_pct"] and sum(r["per_1m"] for r in _in["funds"]) - _in["per_1m"] in (-1, 0, 1))
    checks.append(("each portfolio's trailing-12-month income re-derives from its weights and the funds' payout records", _incok))
    # v129: last year's payout beside this year's: every payer has a prior-year figure with sources (or None, said), a
    # non-payer zero; each portfolio's prior year, its pesos and the change re-derive; the assumed share is the weight
    # in funds whose prior year is assumed
    _pr = all(("prior" in _fp[f]) and (_fp[f]["prior"] is None or 0 <= _fp[f]["prior"] < 20) for f in UNIV_IDS) \
        and all(_fp[f]["prior_sources"] for f in _payers) and all(_fp[f]["prior"] == 0 for f in UNIV_IDS if f not in _payers) \
        and p["payout_prior_label"] == PAYOUT_PRIOR_LABEL and "fund_1y" not in p
    for _k in ("portfolio_a", "portfolio_b", "portfolio_c"):
        _in = p[_k]["income"]; _w = p[_k]["weights"]
        _ms = [f for f, x in zip(UNIV_IDS, _w) if x and _fp[f]["prior"] is None]
        _pg = None if _ms else sum(x * _fp[f]["prior"] for f, x in zip(UNIV_IDS, _w) if x)
        _pr = _pr and _in["prior_missing"] == _ms and "ret_1y_pct" not in _in and (
            _pg is None and _in["prior_pct"] is None or
            _in["prior_pct"] == rnd(_pg / 100, 2) and _in["prior_per_1m"] == _hu0(_pg * 100)
            and _in["change_pp"] == rnd(_in["ttm_pct"] - _in["prior_pct"], 2)) \
            and _in["prior_assumed_w"] == sum(x for f, x in zip(UNIV_IDS, _w) if x and _fp[f].get("prior_assumed"))
    checks.append(("each portfolio's payout a year earlier re-derives from its funds' prior-year rates, with the change and the assumed share", _pr))
    # v130: the next 12 months at the latest rates: every payer has a forward rate with sources (or None, said), a
    # non-payer zero; each portfolio's forecast, its pesos and the change from the last 12 months re-derive
    _fw = all("fwd" in _fp[f] and (_fp[f]["fwd"] is None or 0 <= _fp[f]["fwd"] < 25) for f in UNIV_IDS) \
        and all(_fp[f]["fwd_sources"] for f in _payers) and all(_fp[f]["fwd"] == 0 for f in UNIV_IDS if f not in _payers) \
        and p["payout_fwd_basis"] == PAYOUT_FWD_BASIS
    for _k in ("portfolio_a", "portfolio_b", "portfolio_c"):
        _in = p[_k]["income"]; _w = p[_k]["weights"]
        _ms = [f for f, x in zip(UNIV_IDS, _w) if x and _fp[f]["fwd"] is None]
        _fg = None if _ms else sum(x * _fp[f]["fwd"] for f, x in zip(UNIV_IDS, _w) if x)
        _fw = _fw and _in["fwd_missing"] == _ms and (
            _fg is None and _in["fwd_pct"] is None or
            _in["fwd_pct"] == rnd(_fg / 100, 2) and _in["fwd_per_1m"] == _hu0(_fg * 100)
            and _in["fwd_change_pp"] == rnd(_in["fwd_pct"] - _in["ttm_pct"], 2))
    checks.append(("each portfolio's next-12-month payout at the latest rates re-derives from its funds, with the change from the last 12 months", _fw))
    # v146: each fund's own versus on the Funds tab - its pesos on P1,000,000 at each rate and the change - re-derives
    checks.append(("each fund's last 12 months against its next 12, in pesos on P1,000,000 and the change, re-derives from its payout record",
                   all(_fp[f]["per_1m"] == _hu0(_fp[f]["ttm"] * 10000)
                       and (_fp[f]["fwd"] is None and _fp[f]["fwd_per_1m"] is None and _fp[f]["fwd_change_pp"] is None
                            or _fp[f]["fwd_per_1m"] == _hu0(_fp[f]["fwd"] * 10000)
                            and _fp[f]["fwd_change_pp"] == rnd(_fp[f]["fwd"] - _fp[f]["ttm"], 2)) for f in UNIV_IDS)
                   and all(_fp[f]["per_1m"] == 0 and _fp[f]["fwd_per_1m"] == 0 and _fp[f]["fwd_change_pp"] == 0
                           for f in UNIV_IDS if f not in _payers)))
    # Each count's best is the rule run within that count alone: the rows cover every C mix once, each
    # row's best is one of its own mixes, and C is the best of the rows, at its own count.
    _bc = _pc["by_count"]; _bcf = [r for r in _bc if r["n_feasible"]]
    checks.append(("Portfolio C's table by number of funds covers every C mix once and C is its best row",
                   sum(r["n_total"] for r in _bc) == _pc["n_total"] and sum(r["n_feasible"] for r in _bc) == _pc["n_feasible"]
                   and [r["n"] for r in _bc] == list(range(C_MIN_FUNDS, C_MAX_FUNDS + 1))
                   and all(_cok(r["weights"]) and sum(1 for x in r["weights"] if x) == r["n"] and abs(r["maxdd"]) <= DD_CAP + 1e-9
                           and r["shallowest"] >= r["maxdd"] for r in _bcf)
                   and all(abs(r["shallowest"]) > DD_CAP + 1e-9 for r in _bc if not r["n_feasible"])
                   and max(r["cagr"] for r in _bcf) == _pc["macro"]["cagr"]
                   and next(r for r in _bc if r["n"] == _pc["n_funds"])["weights"] == _cw))
    _cmu = sum(w / 100 * f["net_macro"] for w, f in zip(_cw, p["funds"] + p["portfolio_b"]["funds"]))
    checks.append((f"Portfolio C's CAGR re-derives from its funds ({_cmu:.2f} vs {_pc['macro']['cagr']})",
                   abs(_cmu - _pc["macro"]["cagr"]) < 0.005))
    checks.append(("every universe what-if re-chooses B and C and re-measures A",
                   all({"a", "b", "c"} <= set(v) <= {"a", "b", "c", "stress_pp"} and len(v["b"]["weights"]) == _nu and len(v["c"]["weights"]) == _nu
                       for v in _wiv)
                   and _wi_entry("live")["b"]["weights"] == p["portfolio_b"]["weights"]
                   and _wi_entry("live")["c"]["weights"] == p["portfolio_c"]["weights"]))
    _amu = sum(w / 100 * f["net_macro"] for w, f in zip(_aw, p["funds"] + _pb["funds"]))
    checks.append((f"Portfolio A's CAGR re-derives from its funds ({_amu:.2f} vs {_pa['macro']['cagr']})",
                   abs(_amu - _pa["macro"]["cagr"]) < 0.005))
    # The 24-fund re-run is recorded, not applied: the held picks hold none of the new
    # fund, and the recorded weights fall as its assumed fee rises.
    checks.append(("the review list's re-run is recorded consistently and the universe excludes the unconfirmed fund",
                   MACRO["review_list_n"] + len(MACRO["review_list_removed"]) == MACRO["review_list_prev_n"]
                   and MACRO["review_list_date"] >= MACRO["pd_review_date"]
                   and MACRO["useq_trust_listed"] < MACRO["useq_trust_peer"]
                   and MACRO["useq_ocf_clean"] < MACRO["useq_ocf_retail"]
                   and MACRO["useq_w_a_listed"] >= MACRO["useq_w_a_peer"] >= 0
                   and MACRO["useq_w_b_listed"] >= MACRO["useq_w_b_peer"] >= 0
                   and MACRO["gbi_target_low"] < MACRO["gbi_target_high"]
                   and all(MACRO[f"gbi_w_{x}_low"] >= MACRO[f"gbi_w_{x}_high"] >= 0 for x in "ab")
                   and "ATRUSEQ" not in p["portfolio_b"]["ids"]))
    # TARGET FUNDS (v93): every feeder's target is checked at every review, a "confirmed" charge is
    # the one the forecast uses, and a disputed charge on a fund that A, B or C holds has its
    # what-if on record, run in this review at the live budget, with weights inside the limits.
    _tc_all = F + F_ADD
    checks.append(("every fund carries a target-fund check dated this review, with a status and a finding",
                   all(f.get("target_check", {}).get("date") == REVIEW_DATE
                       and f["target_check"]["status"] and len(f["target_check"]["text"]) > 40 for f in _tc_all)
                   and set(TARGET_CHECKS) == {f["id"] for f in _tc_all}))
    checks.append((f"a target charge marked confirmed is the charge the forecast carries (Nasdaq Equity Income "
                   f"{MACRO['qiap_target_confirmed']:.2f}%)",
                   all(f["fee_target"] == MACRO["qiap_target_confirmed"] for f in _tc_all
                       if f["target_check"]["status"] == "confirmed" and f["id"] == "ATRQIAP")
                   and sum(f["target_check"]["status"] == "confirmed" for f in _tc_all) == 1))
    _held = {fid for k in ("portfolio_a", "portfolio_b", "portfolio_c")
             for fid, w in zip(p[k]["ids"], p[k]["weights"]) if w}
    checks.append(("a disputed target charge on a fund A, B or C holds has its what-if on record, in limits",
                   all(f["id"] != "M_GINF" or (
                       len(MACRO["ginf_target_alt"]) == len(MACRO["ginf_w_a_alt"]) == len(MACRO["ginf_net_alt"]) == 2
                       and all(0 <= w <= MACRO["pd_review_max_w"] for k in ("ginf_w_a_alt", "ginf_w_b_alt") for w in MACRO[k])
                       and all(a > f["fee_target"] for a in MACRO["ginf_target_alt"])
                       and all(n < f["net_macro"] for n in MACRO["ginf_net_alt"]))
                       for f in _tc_all if f["target_check"]["status"] == "disputed" and f["id"] in _held)
                   and "M_GINF" in _held))
    checks.append(("the held-out funds' what-if weights were run at the live drawdown budget and rule, on or before today",
                   MACRO["heldout_run_cap"] == p["dd_budget"]["cap"] and MACRO["heldout_run_tie"] == PIN_TIE_PP
                   # run in this review, or on the date of an owner's rule change after it (v139: A and B's limits)
                   and AS_OF <= MACRO["heldout_run_date"] <= max(REVIEW_DATE, MACRO["pd_limits_removed_date"])
                   # the disputed-fee re-run (same run, same budget and rule): a lower fee than the
                   # one carried, weights inside the limits, and the note on the page quoting them
                   and MACRO["amip_trust_alt"] < next(f["fee_feeder"] for f in UNIV[1] if f["id"] == "ATRAMIP")
                   and all(0 <= MACRO[k] <= MACRO["pd_review_max_w"] for k in ("amip_w_a_alt", "amip_w_b_alt"))
                   and f"A would hold {MACRO['amip_w_a_alt']}% of this fund and B {MACRO['amip_w_b_alt']}%"
                       in next(f["fee_note"] for f in UNIV[1] if f["id"] == "ATRAMIP")))
    checks.append(("portfolio vol < weighted-average vol for A, B and C (diversification works)",
                   all(p[f"portfolio_{x_}"]["macro"]["vol"]
                       < sum(w / 100 * f["vol"] for w, f in zip(p[f"portfolio_{x_}"]["weights"], _five))
                       for x_ in "abc")))
    for name, ok in checks:
        A(f"    [{'PASS' if ok else 'FAIL'}] {name}")
    A(f"\n    {sum(1 for _, ok in checks if ok)}/{len(checks)} checks passed")
    return "\n".join(L), all(ok for _, ok in checks)

def _chol_pd(M):
    """True if M is positive definite (Cholesky succeeds)."""
    n = len(M); L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            sm = M[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                if sm <= 0:
                    return False
                L[i][i] = math.sqrt(sm)
            else:
                L[i][j] = sm / L[j][j]
    return True

if __name__ == "__main__":
    if "--json" in sys.argv:
        print(json.dumps(payload(), indent=1))
    else:
        txt, ok = report()
        print(txt)
        sys.exit(0 if ok else 1)
