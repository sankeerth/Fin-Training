# Optional research routes — no required provider or coverage promise

The model can use other relevant pre-cutoff sources. This is a starting menu, not a prepared evidence packet or the author's disclosed vendor list. Access/coverage must be tested and version-qualified; do not buy subscriptions or bypass restrictions for the starter.

| Need | Candidate original route | Main check |
|---|---|---|
| Company financials, filings, guidance and material announcements | Issuer investor-relations releases and [SEC APIs/archives](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | Issuer/security identity; report period versus public release; amendments; acceptance/dissemination; guidance is not consensus |
| Equity/ETF prices and actions | Ordinary permitted date-bounded vendor API, Yahoo historical routes, or a qualified free account feed such as [Tiingo](https://www.tiingo.com/about/pricing) | Exact history/quotas; raw versus adjusted; historical symbol/share class; splits/dividends; no automatic delisted coverage |
| Nasdaq index context | [FRED NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM) and [NASDAQ100](https://fred.stlouisfed.org/series/NASDAQ100) | Index price closes do not supply ETF OHLC, constituents or total returns |
| S&P500 index context | [FRED SP500](https://fred.stlouisfed.org/series/SP500) and qualified original index history | FRED notes rolling daily-history limits; validate actual returned dates, not HTTP status. Never replace SPX levels with SPY prices |
| Jobs/inflation and revisions | [BLS](https://www.bls.gov/bls/news-release/) and [ALFRED](https://alfred.stlouisfed.org/) | Exact historical version and release clock; period/units; consensus requires its own earlier source |
| Policy and scheduled events | [Federal Reserve calendars/releases](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) | Statement, minutes, projections and press conference have different clocks; upcoming event date is not an observed outcome |
| Volatility and options definitions | [Cboe VIX history](https://www.cboe.com/tradable-products/vix/vix-historical-data/) and contract-specific exchange specifications | VIX versus individual option IV; exercise/settlement/multiplier; an index level does not supply a historical executable option quote |
| Constituent/breadth context | Dated original index/issuer/exchange notices and qualified effective-dated membership | Do not project current membership backward or silently remove missing/failed names |

For clock fields in the output, `observation_end` is the latest actually observed data used, not the date of a scheduled future event. If only a byline date is visible, record unknown exact-version availability rather than invent an intraday timestamp. A present-day mutable page and a genuine archived/captured version are different evidence classes. Keep concise source/use notes for this noncommercial research.

## Concrete next-condition release leads, December13 discovery

These primary routes were located for a later earnings/macro evidence condition. They are **not in the initial price-only packets**, and are not accepted historical-version records merely because search returned a matching date. Qualify raw bytes, core-content extraction, corrections and original availability before exposing them. Do not add them selectively after inspecting a model's forecast outcomes.

| Primary source route | Displayed release date / potential use | Required qualification |
|---|---|---|
| [NVIDIA fiscal2027 Q3 release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | Nov17,2026; possible B11/B14 company evidence | Release is not the later10-Q. Prefer separately timestamped SEC exhibit/original publisher copy; check exact version. Never import December follow-up reporting into November inputs. |
| [Palo Alto fiscal2027 Q1 release](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-reports-fiscal-first-quarter-2027-financial) and [publisher PDF](https://investors.paloaltonetworks.com/node/21041/pdf) | Nov18,2026; possible B12 | GAAP versus non-GAAP, acquisitions/share basis and guidance versus consensus; independently establish release/version clock. |
| [Micron fiscal2026 Q4 release exhibit](https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm) | Sept30,2026; possible B08 and earlier sector context | Confirm accession acceptance/public release clock, fiscal period, guidance and units. Do not use the subsequent December earnings release for November analysis. |
| [Federal Reserve2026 FOMC release index](https://www.federalreserve.gov/newsevents/pressreleases/2026-press-fomc.htm) | Locate Oct28 statement for B06 onward; earlier cases require earlier meetings | A current index also lists later meetings: it must not be handed wholesale to the candidate. Fetch eligible statement directly, distinguish statement/minutes/projections/transcript clocks, and preserve any access failure. |

General web discovery during curation exposes the coordinator to later reporting. This is an additional reason to disclose reviewer exposure and freeze candidate evidence/configurations independently of outcomes. Candidate tools must not inherit the curator's search snippets or broader browser state.
