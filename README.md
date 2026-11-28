# K11 Smart Academy — Offline Student Learning Prototype

A standalone Streamlit learning companion with locally stored study content, practice questions, mock assessments, role-play, interactive demonstrations and visual teaching aids.

## API-key-free operation
- No Gemini or other external AI integration.
- No API key is read from environment variables or Streamlit Secrets.
- No external model calls are required.
- The Offline Concept Tutor searches local question-bank and glossary content.

If an old `GEMINI_API_KEY` remains in Streamlit settings, this code does not use it. You may remove it from App settings → Secrets. Never publish credentials.

## Included
- Five learning modules: Exercise Science; Anatomy & Biomechanics; Training & Coaching; Nutrition; Professional Practice.
- Topic-wise question bank and explanations.
- Syllabus mapper for PDF, DOCX and TXT (draft mapping; faculty validation required).
- Offline Concept Tutor, mock examinations, trainer–client role-play, glossary and session progress.
- Interactive educational demonstrations and calculators.
- Bespoke chapter, concept, module and experiment artwork (stored in `assets/` in the complete project package).

## Run locally
```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud
Deploy the repository with branch `main` and main file `app.py`. No Secrets are required. The app must include the full `assets/` directory alongside `app.py`.

## Curriculum
See [CURRICULUM_GUIDE.md](CURRICULUM_GUIDE.md) for programme outcomes, module teaching plans, lesson sequences, practical activities, knowledge checks, a suggested five-week study sequence, assessment guidance and faculty validation checklist.

## Scope and safety
This is an independent educational prototype, not official K11 material and not affiliated with or endorsed by K11 School of Fitness Sciences. No authorised K11 syllabus has been supplied; alignment to current K11 curriculum or examinations is unverified. Questions are learning aids, not official exam questions. Qualified faculty must review content before formal use. Fitness demonstrations are simplified educational tools, not medical advice, diagnosis, clinical nutrition advice or personalised exercise prescriptions. Progress is session-only.
