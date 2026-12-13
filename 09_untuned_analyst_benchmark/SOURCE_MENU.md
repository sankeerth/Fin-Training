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
