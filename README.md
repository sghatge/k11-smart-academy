# K11 Smart Academy

A Streamlit-based fitness science learning companion with study modules, practice questions, mock examinations, trainer-client role-play, syllabus mapping, bespoke visual assets, and interactive educational demos.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Gemini AI mode

Free Mode works without an API key. To enable Gemini-powered tutoring, add a private Streamlit Secret:

```toml
GEMINI_API_KEY = "your_private_key"
```

Create a key at https://aistudio.google.com/apikey. Never commit real API keys to this repository.

## Streamlit Community Cloud

Deploy this repository by selecting `app.py` as the main file. Add `GEMINI_API_KEY` in App Settings → Secrets. The app's AI Mode includes a live connection verification control.

## Educational scope

Independent student learning prototype; not affiliated with or endorsed by K11. Practice content is not an official exam bank. Interactive calculators are educational demonstrations, not medical assessments or personalised exercise prescriptions. Faculty review and the official syllabus are required before formal academic use.
