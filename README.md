# MATCHIQ
A Streamlit adaptation of [Resume Job Match](https://github.com/itistamtran/resume_job_match) by itistamtran. Original README preserved in UPSTREAM_README.md. Upstream README declares MIT; the supplied archive lacks a standalone license and copyright notice. Confirm upstream licensing and any required notice before publishing. No original third-party datasets or GIF are redistributed here.

## Run locally
Use Python 3.11 in a fresh virtual environment.
```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
streamlit run app/interface.py
```
First search downloads all-MiniLM-L6-v2 from Hugging Face; internet and sufficient memory are required. No API key required. The catalog contains 12 fictional jobs. Upload a CSV with title, company, location, description columns (1–2000 rows) to search your own data. Only upload data you have permission to process. No live vacancies or application links are promised.

## Deploy to Streamlit Community Cloud
After confirming licensing, upload the contents of this folder (including hidden configuration files) to a GitHub repository. In share.streamlit.io create an app, choose the repository and branch, set entrypoint `app/interface.py`, and select Python 3.11 in advanced settings. Deploy. Use sample resume and click Find matching jobs. Confirm results and skill gaps; test upload and CSV export. If model download or memory fails, inspect hosting logs. Dependencies and hosted UI have not been executed in the preparation environment.

## Architecture and changes
Upstream embedding and cosine ranking modules retained. New technical vocabulary skill-gap analysis, sample catalog, optional CSV upload, input validation, session invalidation, native Streamlit UI and CSV export. Job vectors are generated at search time to match the selected catalog. Original datasets omitted because redistribution rights were not established and they contain real resumes. The original archive remains unchanged. Skills are literal mentions, not verified proficiency; cosine scores are not probabilities. Long inputs may be truncated by the embedding model. No OCR, LLM, RAG, external database or REST API is implemented.

## Verification
Seven core unit tests passed in preparation environment, plus Python syntax compilation. Streamlit and sentence-transformers installation was unavailable, so model inference, UI and deployment remain unverified. Run the local and hosted smoke checks before claiming a live project.
