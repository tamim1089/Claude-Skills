# Search and verification

## Search in complementary directions

Start with one close paper and one domain venue or index. Write queries for the problem, the proposed mechanism, competing terminology and the boundary condition. Search backward from bibliographies to original sources, forward for replications and corrections, and laterally for work that used the same method under another name. Match the scope to the claim. A systematic review needs a recorded protocol and coverage criteria. A paper edit might need one authoritative source and one close predecessor.

| Need | Tools and selection |
| --- | --- |
| Start from a title or DOI | [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), [DataCite API](https://support.datacite.org/docs/api) or the publisher. Verify existence and version independently of semantic relevance. |
| Full-text discovery | Claude Code WebSearch or an authorized search connector if exposed. Combine with publisher search, local PDFs, preprint servers or venue archives. Search results are leads. |
| Citation discovery | [OpenAlex](https://developers.openalex.org/), [Semantic Scholar](https://www.semanticscholar.org/product/api), [OpenCitations](https://opencitations.net/). Results and index coverage can differ. Use persistent IDs and review documents at the leaves. |
| Computer science, ML and engineering | [arXiv API](https://info.arxiv.org/help/api/user-manual.html), [DBLP](https://dblp.org/faq/How+to+use+the+dblp+search+API.html), [OpenReview](https://docs.openreview.net/), ACL Anthology, ACM DL, IEEE Xplore, CVF Open Access and official proceedings as appropriate. OpenReview comments give context alongside the paper and final decision. |
| Biomedical or interdisciplinary work | [PubMed E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/), [Europe PMC](https://europepmc.org/RestfulWebService), and relevant domain indexes. Prefer the actual publication and confirm human-study or reporting claims with primary records. |
| Open copy and exact content | Author homepages, institutional repositories, publishers, [Unpaywall](https://unpaywall.org/products/api) or licensed local holdings. Observe access terms. |
| Parse searchable PDFs | Poppler `pdftotext -layout`, [PyMuPDF](https://pymupdf.readthedocs.io/), [GROBID](https://grobid.readthedocs.io/) for structured batches. Inspect original rendered pages for math, diagrams, tables, and reading order. |
| Scans and hard layouts | Poppler render plus [Tesseract](https://tesseract-ocr.github.io/) or OCRmyPDF. Visual inspection decides symbols, subscripts, labels and uncertain values. |
| Bibliography | Existing BibTeX or BibLaTeX and CSL pipeline, [Zotero](https://www.zotero.org/support/), or [Better BibTeX](https://retorque.re/zotero-better-bibtex/) for persistent exports. Prefer canonical records and stable citation keys. |
| Software and data evidence | Project releases, exact repository commits, packaged datasets, [Zenodo](https://zenodo.org/), [OSF](https://osf.io/) or [Software Heritage](https://archive.softwareheritage.org/api/). Compare paper, code and release date. |
| Offline work | Use the supplied corpus and `rg` over text or extracted pages. Keep scope local and list consequential external details still unverified. |

The project's configured tool access governs whether web search, web fetch, shell or MCP can be used. Prefer read-only queries with public keywords. Treat unofficial wrappers as optional; check canonical API documentation for authentication, limits, query syntax and terms before automating. Keep credentials out of prompts, logs and artifacts.

## Verify a substantive claim

1. Identify the correct source version, identity and persistent link. Find the exact supporting page, figure, theorem, table, data release or code commit.
2. Record the source's conditions, sample or counterexample and the language used for uncertainty. Check that the cited statement follows in the scope the draft claims.
3. Distinguish discovery leads, primary text, independent replication, and any contradictory evidence. Trace second-hand statements to their origin when the claim matters.
4. Reconcile preprint, final version, errata and retraction/correction notices where relevant. Preserve the edition used to support a particular procedure.
5. Keep source status visible when full text or data were unavailable. A verified DOI establishes identity. Substantive claims need the relevant content.

Use a comparison table only if it makes genuine distinctions visible. Three similar papers compared on the precise question can serve better than a broad inventory of adjacent topics.
