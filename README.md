# K11 Smart Academy — Offline Student Prototype

API-key-free Streamlit learning companion. No Gemini SDK, external AI service, environment key or Streamlit Secret is used. The Offline Concept Tutor searches local question-bank and glossary content.

## Features
- Five study modules: Exercise Science; Anatomy & Biomechanics; Training & Coaching; Nutrition; Professional Practice.
- Topic question bank, explanations and mock examinations.
- Syllabus mapper for PDF, DOCX and TXT (draft mapping only; faculty validation required).
- Offline Concept Tutor, trainer–client role-play, glossary, progress tracker and interactive demos.
- Bespoke chapter, concept, module and experiment artwork belongs in `assets/`.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud
Deploy branch `main`, main file `app.py`. No Secrets are required. The complete `assets/` directory must be committed beside the application.

## Curriculum
See [CURRICULUM_GUIDE.md](CURRICULUM_GUIDE.md) for programme outcomes, module teaching plans, practical activities, knowledge checks, a suggested five-week study sequence, assessment approach and faculty validation checklist.

## Important scope
Independent educational prototype; not official K11 material and not affiliated with K11 School of Fitness Sciences. No authorised K11 syllabus has been supplied, so alignment is unverified. Questions are learning aids, not official exam questions. Faculty review is required before formal use. Fitness demonstrations are simplified educational tools, not medical advice or personalised prescriptions. Progress is session-only.
