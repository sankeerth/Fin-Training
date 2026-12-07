# Books, free access and curriculum decisions

Research continuation: December 5–6, 2026, Pacific. The [book index](book_index.csv) records individual editions, author/publisher pages, free access routes, inspection depth, conditions, capabilities and disposition. This is a broad first pass across foundations, forecasting, options, systematic research and discretionary trading; it is not an exhaustive bibliography or a claim to have read every book.

## What changes in the training plan

Books supply a coherent foundation that a collection of news articles cannot: definitions, assumptions, derivations, units, counterexamples and research procedures. They complement original releases and historical observations. They do not supply a timestamped ledger of achievable trades or proof of forecasting skill.

Use a small chapter-level curriculum before importing whole books. Favor original, independently checked demonstrations grounded in permitted references. Keep current contract facts in OCC/Cboe product evidence, current market information in dated retrieval, and forecast outcomes in the separate outcome ledger. An old book can teach a durable identity while containing obsolete execution conventions.

The proposed first adaptation remains verified SFT after an untouched baseline. Books do not by themselves justify continued pretraining. Test retrieval over a qualified reference set first; where the model repeatedly fails durable concepts or procedures, add targeted demonstrations. Only compare chapter-based domain adaptation with instruction replay if those failures persist and the material is usable. Compare any book addition at a fixed task count and training/inference budget against the existing mixture.

## Free-first core

| Role | Recommended starting references | Access actually established | Proposed use |
|---|---|---|---|
| Financial statements, discounting, return concepts | B001/B002 OpenStax *Principles of Finance* | Complete HTML and exact official 2e PDF endpoint; HEAD 200 | Select finance/statistics chapters needed for C01/C03/C10; avoid unrelated business breadth |
| Forecasting workflow and validation | B003 Hyndman/ Athanasopoulos *Forecasting: Principles and Practice*, 3e | Complete free HTML | Naive baselines, rolling-origin assessment, horizon-specific and distributional scores |
| Statistical learning | B004 *Introduction to Statistical Learning with Applications in Python* | Author download page and actual Drive redirect verified; payload not acquired | Regularization, fitting versus evaluation, classification and model-selection assumptions |
| Portfolio estimation and research discipline | B007 Palomar *Portfolio Optimization* | Author PDF endpoint returned HTTP 200 application/pdf; free HTML and companion examples | Estimation error, constraints, portfolio interactions and backtesting pitfalls |
| Probability | B008 Blitzstein/Hwang *Introduction to Probability*, 2e | Harvard explicitly advertises the free online book; link reaches Drive viewer | Conditional probability, expectation, dependence and tail-risk reasoning |
| Financial econometrics | B011 Zivot online computational-finance text | Free HTML; exact PDF not established | Returns, covariance, regression and portfolio examples, subject to independent calculation |
| Current options foundations | Existing S014 OIC and product-specific OCC/Cboe materials | See source index and author audits | Contract mechanics and strategy taxonomy before paid books; preserve current product distinctions |

These are proposed starting references, not accepted training documents. Do not generate one training item for every page. The earlier 24-task preparation menu is deferred under the ordered roadmap; select only failure-relevant references after baseline diagnosis and source qualification. Use failure analysis to justify later expansion.

B005 ISLR/R and B006 *Elements of Statistical Learning* are useful alternatives/deeper references, but importing both plus ISLP would repeat many concepts. B009 Boyd/Vandenberghe and B010 *Mathematics for Machine Learning* address advanced or prerequisite gaps; neither belongs wholesale in a swing-trading seed corpus.

B012 Welch's current fifth edition has free chapter PDFs. B013 is the **separate fourth edition** with an explicit open-edition notice and an LLM source-attribution condition. The author links CC BY-NC-ND 4.0 and adds conditions; do not relabel this simply “unrestricted open.” Keep it conditional until the exact intended use and attribution behavior are satisfied. B014 *Money and Banking* is a free older foundation, requiring current official cross-checks. B015 *Reminiscences* is a historical narrative with US public-domain status, low priority for model competence.

## Valuable commercial references and free substitutes

| Capability | Reputed reference candidates | Decision before spending |
|---|---|---|
| Options mechanics and Greeks | B016 Hull; B017 Natenberg; B021 Passarelli | OIC/OCC/Cboe, official courses and independent calculators first; use publisher samples to identify remaining gaps |
| Broad options strategies | B018 McMillan; B020 Sinclair *Positional Option Trading* | Build one consistent strategy representation with exact legs, exercise, settlement and scenarios; public strategy lessons first |
| Volatility, skew and management | B019 Sinclair *Volatility Trading*; B022 Gatheral; B023 Taleb | Separate volatility estimation, pricing assumptions and realized outcomes; Gatheral has a verified free publisher chapter, not the full book |
| Orders, spreads and liquidity | B024 Harris *Trading and Exchanges* | Teach execution costs and order semantics from primary current market documentation; the book is a deeper reference |
| Technical methods | B025 Murphy; B026 Grimes; B027 Kaufman; later additions in the index | Use the vocabulary/formula taxonomy while demanding deterministic definitions and out-of-sample tests for claimed efficacy |
| Validation and systematic research | B028 Aronson; B029/B030 Chan; B031 Carver; B032 López de Prado; B034 Pardo | Free FPP3/Palomar, author research and already indexed validation papers first; no subscription/purchase needed now |
| Financial time series and asset pricing | B033 Tsay; B038 Cochrane; B039 Campbell/Lo/MacKinlay | Use free author references and selected publisher chapters; broader graduate theory is optional |
| Psychology and interviews | B035 Elder; B036 Douglas; B037 Schwager | Secondary source criticism and process lessons; human motivational advice is not a primary LLM training objective |
| Valuation | B040 Damodaran and existing S040 material | Public author slides/course material first. The companion-material index does not establish a full freely downloadable textbook |

Publisher excerpts and Look Inside previews remain partial. They are not complete downloadable books, and a retail ebook is not a bulk training archive. No purchase is recommended at this stage. Lower priority does not mean a book lacks educational merit; it means its marginal value to this model's measured failures is not yet established.

## Access findings that affect the collection plan

- ISLP, ISLR and ESL author download links now use small HTML redirect pages to Google Drive. Three familiar raw `.pdf` addresses returned 404 in this check. Preserve the actual author route and resolved target rather than relying on copied old URLs. The Drive book payloads were not downloaded.
- Boyd, MML and Palomar PDF endpoints returned HTTP 200 with PDF content type in bounded HEAD checks. That qualifies an endpoint, not a full-file checksum or an extraction-quality audit.
- OpenStax's first-edition PDF was indexed, but the bounded HEAD request returned 403. Free HTML works; publisher-advertised free PDF is a separate route to qualify. Do not work around an access denial or call the first-edition URL a second-edition file.
- Cochrane's official page offers a **sample chapter** and companion material. A complete free *Asset Pricing* book was not established.
- Verified Wiley excerpts include Gatheral chapter 1 and Tsay chapter 1. Download filenames alone are insufficient to identify edition/title; check the excerpt's title, copyright and chapter heading.
- Free online reading, free file download and conditions for including text in an adaptation corpus are separate fields. Record them concisely; the project remains noncommercial research.

## Two inspected lessons and their project-specific adaptations

[FPP3 chapter 5](https://otexts.com/fpp3/toolbox.html) distinguishes residual accuracy from true rolling-origin forecast accuracy, evaluates horizons separately and supplies simple forecasting benchmarks. Project application: every forecast record needs its actual origin, eligible inputs, horizon and baseline. Report proper distribution scores alongside point errors; a low price-level RMSE is not evidence of profitable options decisions. This adaptation adds market-data timing and execution constraints beyond the book's general examples.

[Palomar section 8.3](https://portfoliooptimizationbook.com/book/8.3-dangers-backtesting.html) explains how repeatedly adjusting to test results destroys the holdout. [Section 8.4](https://portfoliooptimizationbook.com/book/8.4-backtesting-market-data.html) distinguishes fitting, model selection and historical evaluation procedures. Project application: record every trial, freeze promotion tests, and use information-interval-aware chronological validation for overlapping return labels. Do not copy a generic split percentage or shuffled-fold illustration into our market policy. Numerical success on a selected historical portfolio does not validate an LLM's event interpretation.

## Proposed teaching and scoring design

| Lesson group | Original training task | Independent evaluation design |
|---|---|---|
| Returns and statements | Calculate a return with distributions; reconcile a period and release date | New issuer/event and arithmetic, with gross/net and adjusted/raw traps |
| Indicators | State formula and compute from a supplied sequence; explain a conditional interpretation | Independently computed values, boundary cases, scale changes and alternate implementation conventions |
| Probability | Distinguish conditional event probability, option pricing measure and uncertainty in an estimate | New multi-step scenarios with missing base rates and incompatible quantities |
| Options | Compare leg exposures and expiry payoffs, then explain what cannot be inferred before expiry | Independent payoff grids and current product specifications; altered multiplier, exercise style and settlement |
| Forecast validation | Identify future inputs and improper score/split choices | New timelines with overlapping labels, revisions, delayed documents and repeated test selection |
| Portfolio | Reconcile aggregate exposure and a constrained allocation | New correlated positions, infeasible constraints and independent solver/math checks |
| Strategy claims | Translate a narrative into a falsifiable rule and identify missing evidence | Blind comparison against simple controls; no credit merely for repeating a famous author's terminology |

Published exercises can diagnose familiarity but cannot be our sealed promotion suite. A model or teacher may already have seen both question and answer. Keep all visible book exercises and variants out of claims about independent generalization. Author new compositions with different structure and independently verified keys, preserve evaluation ownership before generation, and document remaining pretraining contamination uncertainty.

Claims about chart patterns, support/resistance, CAN SLIM, SEPA or anchored VWAP need explicit definitions and recorded design choices. A chart should carry as-of inputs, axes, adjustments and label timing; later candles or hindsight annotations cannot enter a historical decision input. Anchors chosen at a turning point known only later are a direct leakage risk. Changing wording or numbers in a famous example does not automatically make it independent.

## Next book-specific qualification

Use [worker specification 09](worker_specs/09_books_and_reference_texts.md) for a bounded chapter pilot. Prioritize one free finance chapter, one forecasting/validation section and one official options lesson. Freeze edition and errata; assess formulas, units, figures and code dependencies. Do not bulk-download the reading list. Broader discovery continues for missing capabilities, with acquisition driven by the baseline's actual gaps.

## Additional free options reference and classic coverage

B046 is the [OCC options disclosure document](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document), with an actual linked [96-page PDF](https://www.theocc.com/getcontentasset/a151a9ae-d784-4a15-bdeb-23a029f50b70/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/riskstoc.pdf). The inspected landing names June 2024 and explains its settlement update. Keep that version label and confirm later revisions before operational use. It is a high-priority official reference, alongside exact product specs; it is not a forecast or trading strategy label.

B047 [Options Playbook](https://www.optionsplaybook.com/option-strategies-expand-all) supplies public strategy HTML, including a readable long-call-spread lesson. Its separate free/pro memberships do not establish a full print-book PDF archive or a historical complete trade ledger. B048–B050 add Edwards/Magee/Bassetti, Pring and Nison to the technical vocabulary references. Their full free author editions were not established.

S215/S216 record CMT/CFA curriculum access as optional scope checks. The inspected CMT FAQ says its core curriculum became digital-only from 2025; the CFA Foundations page describes a paid course and a public syllabus. Do not buy/enroll or assume an old recommended reading list is the complete current official curriculum. Free foundations and actual capability testing come first.

## Macro interpretation and reporting-quality gap additions

B051 [*The Fed Explained*](https://www.federalreserve.gov/aboutthefed/files/the-fed-explained.pdf) is a complete free official book, eleventh edition August 2021. It strengthens C04's policy framework. B052 Baumohl and B053 Tainer add economic-release interpretation references; their historical schedules and definitions require current BLS/BEA/Fed cross-checks. B054 *Financial Shenanigans* adds reporting-quality hypotheses: cash versus earnings, one-off effects and misleading performance metrics. Hindsight-selected fraud cases are educational examples, not labels for what was provable before disclosure. No paid book is a prerequisite for the pilot.

## Convenient free reading/download routes

| Reference | Author/official route | Qualification |
|---|---|---|
| Palomar | [Complete PDF](https://portfoliooptimizationbook.com/book/portfolio-optimization-book.pdf) | PDF endpoint checked; full-file extraction not run |
| Boyd/Vandenberghe | [Complete PDF](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) | PDF endpoint checked; textbook copyright retained |
| Mathematics for Machine Learning | [Complete PDF](https://mml-book.github.io/book/mml-book.pdf) | PDF endpoint checked; author route |
| ISLP | [Author download](https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html) | Redirect inspected; Drive payload not downloaded |
| ISLR 2e | [Corrected author download](https://hastie.su.domains/ISLR2/ISLRv2_corrected_June_2023.pdf.download.html) | Redirect inspected; alternate to Python edition |
| Elements of Statistical Learning | [Author download](https://hastie.su.domains/ElemStatLearn/printings/ESLII_print12_toc.pdf.download.html) | Corrected printing; redirect inspected |
| Harvard probability book | [Harvard-linked free book](https://probabilitybook.net/) | Author viewer route; direct payload not checked |
| FPP3 | [Complete HTML](https://otexts.com/fpp3/) | Free reading; full PDF not established |
| OpenStax 2e | [Official second-edition PDF](https://assets.openstax.org/oscms-prodcms/media/documents/Principles_of_Finance_2e_-_WEB_.pdf) | Official catalog API now supplies exact 2e PDF; HEAD 200 |
| Zivot | [Complete available HTML](https://bookdown.org/compfinezbook/introFinRbook/) | Evolving course text; PDF not established |
| OCC options reference | [Official PDF](https://www.theocc.com/getcontentasset/a151a9ae-d784-4a15-bdeb-23a029f50b70/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/riskstoc.pdf) | Versioned disclosure, not a trade signal |
| Federal Reserve | [The Fed Explained PDF](https://www.federalreserve.gov/aboutthefed/files/the-fed-explained.pdf) | Official 11e publication |

Further complete/partial routes and conditions, including Welch, Money and Banking, Gutenberg and publisher excerpts, are in the index. These links are an access index for later selection, not an instruction to fetch all files now.

## Jansen: match the book edition to the code

B055/B056 add Stefan Jansen's financial ML workflow. The [publisher's second-edition record](https://www.packtpub.com/en-us/product/machine-learning-for-algorithmic-trading-9781839217715) and author repository are different access products: companion code is free, while a complete free author/publisher book PDF was not established. Current repository main describes the **third edition**; the second-edition branch is retained separately. Do not use main to reproduce instructions from the 2020 second-edition book.

The selected third-edition case-study READMEs provide useful implementation questions about source qualification, costs, holdouts and numerical baselines. They are not independently reproduced results or our selected execution stack. The options study depends on licensed AlgoSeek inputs. A separate 8.6 MB daily-equity sample is publicly listed with an author statement of redistribution permission; this needs data-specific qualification and is not a free option-chain archive. The advertised primer site was inaccessible in this check, so its complete reading/download access remains unverified.

For our plan, inspect and adapt small relevant components before adopting an entire environment. The author's hold-to-expiry short-straddle case is a research reference, not a new mandatory strategy or holding-period restriction. Its cited options-cost paper reinforces comparing matched net economic outcomes, not promoting the most accurate-looking gross signal.

## Risk forecasts and statistical-data references

B057 Danielsson's [Financial Risk Forecasting companion](https://www.financialriskforecasting.com/) is particularly useful free material: an extensive [HTML notebook](https://www.financialriskforecasting.com/notebook/), code, seminars and versioned [lecture PDFs](https://www.financialriskforecasting.com/slides/). A concrete [backtesting/stress-testing slide PDF](https://www.financialriskforecasting.com/files/Danielsson-Financial-Risk-Forecasting-Slides-8.pdf) is accessible. These supplements are distinct from the 2011 commercial book; updated slides do not imply a new print edition or a freely downloadable full textbook. Preserve the slides' stated CC BY-NC-ND condition and qualify the other assets separately.

B058 Gentle's [book site](https://mason.gmu.edu/~jgentle/books/statfinbk/) offers a preface, contents, errata, selected exercise help and [example data/code](https://mason.gmu.edu/~jgentle/books/statfinbk/statfindata.htm), not an established complete free book. The data page explicitly warns that adjusted values reflect old download snapshots. It also notes a retroactive ticker substitution in a DJIA list: useful evidence that even an academic companion requires identity/version checks. S232 indexes this small-data lead without acquiring its CSVs.

B059 Meucci is a deeper estimation-risk/allocation reference, with publisher-advertised free supplements and author-hosted chapter leads. Full free book access was not established. None of these broader risk/portfolio references changes US stock/ETF/index/options scope or requires capital-budget decisions now.

Risk prediction is a distinct scoring task. Teaching a model to define VaR/expected shortfall is different from showing that its future tail forecasts are calibrated and useful. Use numerical forecast controls, sign/units checks and independent out-of-sample scoring; no expert can annotate the one true probability distribution for every future market event.

## Resolved OpenStax second-edition download

The public OpenStax catalog API now supplies the exact [second-edition PDF](https://assets.openstax.org/oscms-prodcms/media/documents/Principles_of_Finance_2e_-_WEB_.pdf); a bounded HEAD request returned 200, application/pdf and 30,902,513 bytes. [Evidence](../07_research/access_probes/openstax_finance_2e_2026-12-06.json) preserves the discovery route. This resolves B002's direct-download gap; it does not change the older B001 URL's 403 finding or prove complete extraction quality. No PDF body was downloaded. Preserve edition, source credits, errata and an acquired-file checksum when preparation begins.

## Broader finance classics: context rather than a new trading mandate

B060–B066 add Graham/Zweig, Graham/Dodd, Malkiel, Shiller, Ilmanen, Pedersen and Penman. They cover financial-statement analysis, valuation, competing views of efficiency, market frictions and risk premia. Their purpose is to prevent a fluent specialist from knowing only trading vocabulary. Select relevant concepts and counterarguments; do not teach one long-term investment philosophy as a mandatory swing policy or regard a respected author's assertion as a future-return label.

Complete free publisher/author editions were not established for these titles. Shiller has a publisher-hosted chapter excerpt. Penman's qualified fifth edition is distinct from a future-dated sixth-edition regional listing; do not label an announced 2027 edition available now. AQR's Ilmanen page is an overview with a publisher link, not proof that a generated webpage PDF is the whole book. Original free Berkshire letters and Oaktree memos are separately indexed reference alternatives to paid compilations, with their own provenance and scope.
