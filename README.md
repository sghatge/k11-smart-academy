# K11 Smart Academy — Visual Student Prototype

A standalone, independent learning companion prototype for fitness-science students.

## Included
- 510 topic-wise practice questions generated from 51 introductory concepts.
- Syllabus Mapper for PDF, DOCX and TXT course outlines; mapping is a draft suggestion and requires faculty validation.
- Study guide, AI tutor (optional Gemini API key), mock examinations, trainer-client role-play, glossary and progress tracking.
- Four bespoke visual assets integrated into the Streamlit experience and included in `assets/`.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

Optional AI: set `GEMINI_API_KEY` in your environment or Streamlit secrets. The app remains usable in demo mode without it.

## Visual assets
- `assets/k11_smart_academy_hero.png` — dashboard hero.
- `assets/study_guide_desk.png` — study guide visual.
- `assets/squat_biomechanics_infographic.png` — squat biomechanics learning visual.
- `assets/dashboard_visual_concept.png` — trainer-client practice visual.

## Important notes
This is an independent educational prototype and is not affiliated with or endorsed by K11 School of Fitness Sciences. No official K11 syllabus has been supplied, so the question bank and study content are not verified against K11's current curriculum or exam blueprint. Questions, explanations, mappings and visual teaching aids should be reviewed by qualified faculty before formal use. Not medical advice. Progress is session-only.

## Deploy on Streamlit Community Cloud
1. Push the contents of this folder to a GitHub repository (the `app.py` file must be at the repository root).
2. Sign in at https://share.streamlit.io/ using the GitHub account that can access the repository.
3. Select **Create app**, choose the repository, branch `main`, and file path `app.py`.
4. Select **Deploy**. The app runs without an AI key; for Gemini tutoring, add `GEMINI_API_KEY` under **App settings → Secrets**.

This project is a Streamlit application and should be hosted on Streamlit Community Cloud or another service that supports persistent Streamlit processes and WebSockets. Vercel's standard serverless deployment is not a suitable host for the Streamlit server process.


## Dual-mode operation

- **Free Mode** is the default and requires no API key. Static study content, question bank, mock exams, glossary, syllabus mapper and progress tools remain available.
- **AI Mode** uses Google Gemini for generated tutoring and role-play feedback when `GEMINI_API_KEY` is configured.
- Create a key in your own Google AI Studio account: https://aistudio.google.com/apikey
- In Streamlit Community Cloud, open **App → Settings → Secrets** and add:

```toml
GEMINI_API_KEY = "your_private_key"
```

Never commit a real API key to GitHub. The repository includes only `.streamlit/secrets.toml.example` as a template.


## Bespoke visual edition

The `assets/` directory includes original K11 Smart Academy artwork for the dashboard, each learning module, and each interactive demonstration/experiment. The Streamlit app displays module-specific artwork and includes a new **Demo & Experiments** area with educational calculators and visual learning activities (muscle activation, movement observation, energy systems, BMI, estimated 1RM, and estimated heart-rate zones).

All calculations are simplified educational demonstrations. They are not clinical assessments or personalised training prescriptions.


## Pending configuration and live verification

1. Open the app in Streamlit Community Cloud.
2. Open the app menu → Settings → Secrets.
3. Add `GEMINI_API_KEY = "your_private_key"` and save.
4. Wait for Streamlit to restart the app.
5. Select AI Mode and click **Verify Gemini connection** in the sidebar.
6. Open AI Tutor and ask a test question.

The sidebar distinguishes a detected key from a verified live API response. Do not commit real credentials to GitHub. If the key was previously placed in a local environment variable, it may be detected even before Streamlit Secrets is configured; use Streamlit Secrets for the hosted deployment.
