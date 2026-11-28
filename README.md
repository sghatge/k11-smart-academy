# K11 Smart Academy — APT-aligned Offline Visual Learning Prototype

Independent Streamlit learning companion. The curriculum reference is now **K11 Advanced Personal Trainer (APT)**, based on K11's public December 2025 prospectus and current APT course webpage. This is not official K11 software and is not affiliated with or endorsed by K11.

Syllabus headings and course facts are source-attributed. Study explanations, images and practice questions are independently authored, not K11-issued teaching material or official examination questions. Faculty validation is required before formal student use.

## APT course structure
- Theory: 45 sessions × 3 hours = 132 hours.
- Practical: December 2025 prospectus lists 25 × 2.5 hours (62.5 hours); current K11 APT webpage lists 28 × 2.5 hours (70 hours).
- Total face-to-face hours differ: 194.5 in the prospectus versus 202 on the current course page. Confirm the applicable batch timetable directly with K11.

See the existing [Curriculum & Teaching Guide](CURRICULUM_GUIDE.md), [official APT syllabus reference](OFFICIAL_K11_APT_SYLLABUS.md) and [APT curriculum mapping](APT_CURRICULUM_MAPPING.md). Earlier CPT documents are retained for audit history and marked superseded.

## App features
- APT Syllabus page with all eight official sections and corresponding existing chapter/concept artwork.
- Five independent study chapters: Exercise Science; Anatomy & Biomechanics; Training & Coaching; Nutrition; Professional Practice.
- Offline Concept Tutor, question bank, mock examination, trainer–client role-play, glossary, progress tracking and interactive educational demonstrations.
- PDF, DOCX and TXT syllabus mapper; keyword matches are suggestions and require faculty review.
- No API key, external AI service, learner account or paid integration required.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud
Repository: `sghatge/k11-smart-academy` · Branch: `main` · Main file: `app.py`. No Secrets required.

## Assets
The app reuses the existing `assets/` library. See the image register in [APT_CURRICULUM_MAPPING.md](APT_CURRICULUM_MAPPING.md).

## Safety and limitations
- Practice questions are independent learning aids, not official K11 exam questions.
- Practical execution and trauma-response skills require qualified in-person instruction; this app does not certify competency.
- Illustrations are teaching aids, not clinical reference diagrams.
- Fitness calculations are simplified educational demonstrations, not medical advice or personalised prescriptions.
- Progress is session-only.

## Quality check
```bash
python -m py_compile app.py question_bank.py
```
