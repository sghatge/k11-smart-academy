# K11 Smart Academy — Offline Visual Learning Prototype

An independent Streamlit learning companion for introductory fitness-science study. This release is designed to run **without an API key, external AI service, learner account or paid integration**.

> **Academic status:** This is not official K11 software and is not affiliated with or endorsed by K11 School of Fitness Sciences. No authorised K11 syllabus has been supplied. The curriculum and question bank are therefore not verified against K11's current course structure or examination blueprint. Faculty validation is required before formal student use.

## What is included

- Five visual study chapters: Exercise Science; Anatomy & Biomechanics; Training & Coaching; Nutrition; Professional Practice.
- Concept-specific artwork embedded alongside 25 core concepts.
- Offline Concept Tutor that searches the included local question bank and explanations.
- 510 topic-wise practice questions, answer explanations and difficulty filters.
- Mock examination, trainer–client role-play, glossary and session progress tracker.
- Interactive educational demonstrations: muscle activation, movement observation, energy systems, BMI, estimated 1RM and estimated heart-rate zones.
- Syllabus Mapper for PDF, DOCX and TXT outlines. Its keyword matches are suggestions and require faculty review.
- Full teaching guide in [`CURRICULUM_GUIDE.md`](CURRICULUM_GUIDE.md).

## API-key-free design

- No Gemini integration or Google GenAI SDK.
- No API key is read from environment variables or Streamlit Secrets.
- No AI-mode toggle or external model request.
- Tutor content is retrieved from local question-bank and glossary data.
- No API key is needed in Streamlit Community Cloud Secrets.

If an old `GEMINI_API_KEY` secret remains in your Streamlit app settings, it is no longer used by this code. You may remove it from **App settings → Secrets**. Never publish or commit a real credential. If a key was exposed publicly, revoke it in the provider console.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Push the project files and the complete `assets/` directory to a GitHub repository.
2. In Streamlit Community Cloud, create an app from that repository.
3. Select branch `main` and main file path `app.py`.
4. Deploy. No Secrets configuration is required for this offline release.

## Project structure

```text
.
├── app.py
├── question_bank.py
├── requirements.txt
├── CURRICULUM_GUIDE.md
├── README.md
└── assets/
    ├── chapter_*.png
    ├── concept_*.jpg
    ├── module_*.png
    └── demo_*.png / experiment_*.png
```

## Curriculum outline

| Module | Focus |
|---|---|
| 1 | Exercise Science |
| 2 | Anatomy & Biomechanics |
| 3 | Training & Coaching |
| 4 | Nutrition |
| 5 | Professional Practice |

See `CURRICULUM_GUIDE.md` for programme-level outcomes, detailed lesson sequences, practical activities, formative checks, a suggested five-week schedule, assessment guidance and faculty validation checklist.

## Safety and limitations

- Practice questions are educational aids, not official K11 examination questions.
- Curriculum alignment is unverified until mapped against an authorised syllabus by faculty.
- Illustrations are visual teaching aids, not clinical/anatomical reference diagrams.
- Fitness calculations and scenarios are simplified learning demonstrations, not medical advice, diagnosis, clinical nutrition advice or personalised exercise prescriptions.
- Progress is session-only and resets when the Streamlit session ends.

## Quality checks

```bash
python -m py_compile app.py question_bank.py
```

Run the app locally and verify the dashboard, all five study chapters, concept images, Offline Concept Tutor, question bank, mock examination, role-play, demos, glossary and progress page before classroom use.
