# Exploring Trends Across Banned Books in Prisons as They Pertain to Public Health Topics

## Central Questions:
### Health Literacy & Censorship:
What proportion of banned titles across states fall into health, mental health, addiction recovery, psychology, medical reference, or LGBTQ+ health categories?
### Consistency & Transparency Across States:
How do stated ban reasons (and the number of reasons that may be classified as vague or missing) differ across states—especially as it pertains to health-related books versus non-health-related books?
### Cross-state Overlap
Are certain health/self-help authors or titles banned in multiple states, or are bans mostly unique to individual state policies?

## Project Plan:
### Ingest & Normalize via Python & DuckDB:
Load raw state files: standardize column names, trim/lowercase titles and authors, log raw counts and missing values per state.
### Deduplicate & Classify:
- Use lightweight string normalization to cluster slight misspellings
- Build a transparent, rule-based keyword tag classifier
- Query the Open Library API for subjects/genres of matched titles as cross-reference
### Analyze & Visualize:
Generate 2-3 clean charts and document data limitations.
