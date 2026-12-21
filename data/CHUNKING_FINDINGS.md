# Chunking and embedding findings

## Chunks
- Splitter: LangChain RecursiveCharacterTextSplitter, at most 900 characters, overlap 150, applied page by page (a chunk never crosses a page, so each citation is one page).
- The splitter cuts at natural places, so chunks are a bit shorter than 900 (average 788 in the first build).
- Each chunk keeps: chunk_id, source, page, chapter, section, type (text or table), text.

## Tables
- 121 tables found: 18 on Glossary or Index pages (skipped), 13 too messy (a piece stays over 1200 characters after cutting between rows, skipped), 90 used.
- A used table is cut between rows, with its header repeated in every piece. The plain text of the page stays as a fallback.

## Token limit
- The embedding model reads at most 512 tokens. Characters are not tokens: number-heavy chunks reached 596 tokens for 899 characters (about 1.5 characters per token, against about 4 for normal text).
- 19 chunks were over 512 tokens (14 tables, 5 text, all in the Airframe).
- Fix: a repair pass cuts again every chunk over 480 tokens. After it, no chunk is over 512.

## Dropped content
- Front pages (cover, preface, contents) and Index pages: 727 chunks, 9.4% of the first build. A contents line ranked 2nd in a French test question.
- The Glossary is kept.

## Embeddings
- Model: multilingual-e5-small, prefix "passage: " for chunks and "query: " for questions, normalized vectors.
- Result: 6978 chunks, shape (6978, 384), 13.1 minutes on CPU, saved in data/parsed/embeddings.npy. Row i belongs to chunk i of chunks.json, so rebuild both together (the order is the link).

## First search test (3 questions, informal, not a measurement)
- Table question (derating factor, 12V motor): the two clean table chunks (Airframe 513, Powerplant 230) ranked 1st and 2nd.
- Oil level question: the right sections ranked 1st and 2nd.
- French question about a hydraulic pump: weak, 2 of 5 relevant. Reasons to add query rewriting, keyword search and a reranker.

## Known limits
- The content of the table chunks was checked by eye on a few tables only.
- E5 scores stay between 0.83 and 0.90, so only the ranking means something.