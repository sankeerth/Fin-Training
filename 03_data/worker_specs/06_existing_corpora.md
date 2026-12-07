# Worker specification for existing financial corpora

## Selection

Audit source_index.csv rows for FinTrain, PIXIU/FIT, Yahoo-derived corpora, FNSPID and CCFinance. Do not download all subsets. Read cards, licenses, file lists and provenance first; pin revisions and choose only subsets serving named capabilities. Record training-use and evaluation-use permissions separately.

## Pilot contract

Stream or project metadata columns where possible. Inspect a bounded sample by year, publisher, task and edge case after collection is authorized. Validate source identity, date precision, original/derived text, language, missingness, duplication, message roles, tokenizer artifacts, generated labels and known benchmark overlap. Uploader tags do not resolve original-content rights.

For FinTrain, inspect how raw text and supervised messages are represented; do not interpret a whole serialized conversation inside an assistant field as a clean demonstration. Rebuild chat formatting for our tokenizer from auditable semantic roles and apply the intended loss mask. For FNSPID, resolve conflicting licensing notices and audit original timestamp parsing before accepting converted dates.

For CCFinance, evaluate availability at the decision timestamp independently of its usable flag; publication date plus later crawl is insufficient proof of that historical text version. Check source-text joins and preserve original text hashes. Do not download embedded vectors when a metadata/text pilot does not need them.

## Split and output

Exclude public benchmark tests and related source contexts from all training and generation. Cluster duplicates before splitting. Keep outcome columns inaccessible to teachers generating contemporary explanations. Deliver candidate subset manifests, rights/quality findings, accepted/rejected examples and estimated usable coverage. Stop at ambiguous provenance, corrupted roles or unexplained date inconsistencies rather than guessing.

## Upstream archive restriction

Fine-News states that its source bulk text is restricted to academic research and that publisher rights remain. Treat it as restricted pending suitability for this project, not a default free trading-model corpus. INFINI-NEWS index/derived metadata terms differ from article-body terms. Its local index also requires a matching engine build; a generic engine can yield incorrect retrievals according to the card. Do not download a terabyte-scale index just to test one publisher.

## Earnings calls and reasoning collections

Qualify Strux and other earnings-call collections separately from ordinary articles. Preserve prepared remarks, speaker roles and Q&A; distinguish call start/end, publication and transcript correction times. Return-based Strong Buy/Buy/Hold classes are future outcomes, not contemporaneous expert labels. Prevent those classes from entering evidence or teacher instructions. For FinCoT/Fin-R1-derived collections, deduplicate original financial QA documents and benchmark questions before training. A teacher's positive judgment is not an independently verified numerical answer.

S223 is a derivative of the already indexed FelixDrinkall news family, not independent historical breadth. Its card describes corpus, annotated, theme-cluster and synthetic-variant configurations; group splits by parent article/event and relevant semantic family rather than trusting the literal `train` container. Reconcile its reported 61,752 corpus rows against upstream versions before combining collections. Themes and KG triplets are generated annotations, not automatically expert labels. A visible preview maps the geographic dateline FARGO to WFC as an organization; audit exact entity spans and ticker linkage before copying these labels into demonstrations or retrieval graphs. Preserve source text versus derived tags, generator identity and adjudication. Do not treat a field named gold as proof of independent financial correctness.

S225 is a paper corpus-size lead only. The IJCAI 2020 FinBERT paper's 19 GB YahooFinance claim does not establish a released reusable article archive. Code/model distribution and corpus distribution are separate. Do not substitute sentiment/QA improvements for a return-forecast result or confuse different teams' checkpoints sharing the FinBERT name.

## Review-driven dated instruction leads: S248 and S250

Do not bulk-import either collection. DatedInstruct has pinned year-specific file configs but a minimal card; the inspected file list/card lacks an explicit license declaration. Reconcile each year's source/document cutoff and the current DatedGPT instruction recipe before acquisition. Lexical overlap with an old source does not prevent a modern teacher from rearranging words into an unsupported or hindsight-selected conclusion. Require source spans, original source IDs and claim checks; retain unknown provenance.

ChronoInstruct-SFT-v1 revision `e104f50dc8e477f60d8d5302e1f5b7c5821815ef` has a structured conversation (input/instruction/output), a string containing classifier JSON and a source field. The first three public previews match that shape and carry label 0/confidence 10; this is neither a representative audit nor independent temporal truth. The model card's stage totals are 425,119, whereas the dataset card declares 647,944. Reconcile which revision/subset/duplication or packaging explains the difference before training. The dataset card advertises ODC-BY and notes separate upstream terms. Do not turn classifier confidence into verified finance labels or a factual answer key. Audit source/benchmark overlap and preserve original parent IDs before any later bounded row pilot.


### ChronoInstruct qualification advanced: rejected labels are present

Revision-matched hosted statistics (`x-revision=e104f50dc8e477f60d8d5302e1f5b7c5821815ef`, partial=false) report source counts 1,100 / 82,612 / 564,232, totaling 647,944. A five-row boundary preview includes row 1101 and row 1103 with parsed classifier label 1 / confidence 10. The published split therefore is not an already-retained label 0 / confidence 10 pool. A filtered-query attempt timed out; the bounded direct preview succeeded, without retries or a full download. Evidence is in chrono_models_2026-12-06.json.

A later approved worker must parse classifier JSON explicitly, require the documented integer label 0 and confidence 10, quarantine malformed/ambiguous labels, and report input/accepted/rejected counts by parent source. Compare resulting counts with the model card's stated 1,097 / 67,136 / 356,886; do not silently force a match. Preserve parent IDs and hashes, and independently audit the retained content. Classifier retention is still not ground truth. This finding concerns the released dataset packaging; it does not prove that any released checkpoint trained on rejected records. Exact model-training manifests remain unverified.

### Filter implementation follow-through

An independent replication describes filtering the 647,944-row release down to 425,119; this is a reported reconstruction, not our verified original-training count. Our targeted previews now span all three source groups (ten records total); two Tulu boundary records also carry rejection labels. The non-v1 dataset URL resolves to the pinned v1 artifact, so that alias alone is not evidence of a different corpus.

Use a strict label contract: parsed mapping; `type(label) is int and label == 0`; `type(confidence) is int and confidence == 10`. Missing, Boolean, out-of-range or unparsable labels are not accepted. If an older release actually uses Python-literal strings, qualify a bounded safe literal parser with size/depth limits and retain the original bytes; do not use unrestricted eval or silently drop a whole source. Current sampled Tulu labels parsed as JSON, so the replication's broader format claim remains unverified here.

The inspected replication accepts missing confidence, uses unpinned dataset loading and omits revision/tokenizer/template from its packed-data cache key. Repair those before reusing the ideas. Split source/event/template groups before packing, preserve response masks, check zero-target-token blocks and prevent responses whose required prompt was lost across chunks. Do not use matched loss curves as proof that the dataset is temporally clean or our financial model improves.


The pre-2000 acceptance rule belongs to this particular chronological-control recipe. It is not a project-wide limit on the financial specialist's knowledge or final training data. A contemporary deployment candidate may use qualified newer material and all mature history, with a new version and fresh forward evaluation. Do not remove modern ETF/options knowledge from the main curriculum merely to imitate this control.

The selected primary ChronoInstruct paper sections now independently confirm maximum-confidence label0 filtering; they also state English/non-code exclusions. Our label predicate is necessary, not a complete reconstruction of all preparation. Audit those additional conditions and exact retained record hashes before describing a replica as the official training set. The paper's accepted-stage total agrees with425119; a matching count alone does not establish row identity or released-checkpoint lineage. Do not run another corpus scan to replace a missing authoritative manifest.
