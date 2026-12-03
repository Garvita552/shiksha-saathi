# Shiksha Saathi – शिक्षा साथी

Bilingual (English/Hindi) education, scholarship and career guidance app for students
(FEC20 project, Arya College of Engineering & IT, Jaipur – Kukas Village).

## Tech stack
- Python 3.10+ and Streamlit (hosting wrapper, `app.py`)
- HTML, CSS and vanilla JavaScript (the app itself, `assets/shiksha_saathi.html`)
- Browser Web Speech API for read-aloud and voice search

## Project structure
```
shiksha-saathi-streamlit/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/config.toml
└── assets/shiksha_saathi.html
```

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Open http://localhost:8501

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and push these files (the `app.py` must be at the repo root).
   ```bash
   git init && git add . && git commit -m "Shiksha Saathi"
   git branch -M main
   git remote add origin https://github.com/<your-username>/shiksha-saathi.git
   git push -u origin main
   ```
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app** → choose the repository, branch `main`, main file `app.py`.
4. Click **Deploy**. Wait for the build to finish and note your URL.
5. (Optional) For correct WhatsApp/SMS share links: App → Settings → Secrets, add
   `APP_URL = "https://your-app-name.streamlit.app"` and save.

## Updating content
Edit the data arrays in `assets/shiksha_saathi.html` (SCH, RES, COURSES, EXAMS, SLIDES, QUIZ),
commit and push; Streamlit redeploys automatically. Always verify scholarship details on official
websites before adding them.

## Disclaimer
Not an official government app. Eligibility and approval are decided by the relevant authority.
