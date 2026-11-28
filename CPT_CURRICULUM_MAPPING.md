# K11 CPT — Curriculum-to-App Mapping and Gap Register

**Repository:** `sghatge/k11-smart-academy`  
**Baseline:** K11 School of Fitness Sciences, *Prospectus* (December 2025 PDF)  
**Official source:** https://www.keleven.com/wp-content/uploads/2025/12/K11-School-of-Fitness-Sciences-Prospectus-2.pdf  
**Companion reference:** [OFFICIAL_K11_CPT_SYLLABUS.md](OFFICIAL_K11_CPT_SYLLABUS.md)  
**Status:** Initial content mapping; not faculty-approved

> **Interpretation rule:** “Mapped” means the existing app's broad learning area is a plausible destination for the official topic. It does not mean that the app currently teaches every subtopic adequately or that K11 has approved the content. A topic marked “gap” must be added and reviewed before claiming coverage.

## 1. Executive summary

The app's original five learning areas were:
1. Exercise Science
2. Anatomy & Biomechanics
3. Training & Coaching
4. Nutrition
5. Professional Practice

The official CPT syllabus is organised into eight sections. The five app areas provide useful containers, but they do not fully represent the official section structure. In particular, the app needs explicit coverage and navigation for cardio regulations, fitness testing and scheduling, the five body-part lecture/demo groups, trauma response, rules and regulations, exercise classification, and the two unit tests.

The current mapping is therefore **partial**. Do not display “100% K11 syllabus aligned” or equivalent claims.

## 2. Section-by-section mapping

| Official CPT section | Official topics in the prospectus | Existing app destination | Mapping status | Required action |
|---|---|---|---|---|
| I. Introductory Sessions | Rules & Regulations; Introduction to Fitness; Body Composition; Exercise Selection Criteria; Workload & Intensity; Stretching; Classification of Exercises; Training Techniques | Exercise Science; Training & Coaching; Professional Practice | Partial | Add explicit topic pages/checks for rules, body composition, exercise classification and training techniques; map workload/intensity and stretching to appropriate lessons |
| II. Pure Sciences | Skeletal System; Nervous and Energy System; Muscular System; Cardiorespiratory System; Kinesiology; Unit Test 1 | Anatomy & Biomechanics; Exercise Science | Partial | Add nervous/energy and cardiorespiratory system topics; verify skeletal and muscular system depth; create a Unit Test 1 practice area |
| III. Body Part Lectures & Demonstrations | Back; Legs; Chest & Shoulder; Abdominal Group; Arms, with the named muscles in the official reference | Anatomy & Biomechanics; Training & Coaching | Partial / significant gap | Create five explicit body-part chapters with muscle-group coverage and demonstration/observation learning activities; do not imply practical competency from reading alone |
| IV. Cardio | Cardio Regulations | Exercise Science | Gap / unverified | Add a dedicated Cardio Regulations topic based on faculty-supplied teaching material; prospectus provides only the topic heading |
| V. Fitness Testing & Scheduling | Fitness Testing; Scheduling; Unit Test 2; Understanding Assessment Criteria | Training & Coaching; Exercise Science | Partial / significant gap | Add explicit fitness-testing, scheduling and assessment-criteria learning units; create a Unit Test 2 practice area |
| VI. Ancillary Sessions | Basic Nutrition | Nutrition | Partial | Retain introductory nutrition material, then review its exact scope and terminology with faculty |
| VII. Emergency Life-Saving Techniques | Trauma Response Session | Professional Practice | Gap / unverified | Add a clearly signposted trauma-response learning placeholder and link to approved training; do not simulate certification or replace in-person First Aid/CPR/AED instruction |
| VIII. Career-Building Session | Principal’s Address on Professional Ethics and Personality Development | Professional Practice | Partial | Add professional ethics and personality-development learning/reflection content; review against faculty guidance |

## 3. Body-part chapter coverage checklist

The official syllabus names the following groups and muscles. Use these as coverage checks, not as a substitute for K11's lectures or demonstrations.

### Back
- Latissimus Dorsi
- Trapezius
- Erector Spinae

### Legs
- Quadriceps
- Gluteal group
- Hamstrings
- Calves

### Chest and shoulder
- Pectoralis major
- Deltoid group
- Rotator Cuff group

### Abdominal group
- Rectus Abdominis
- Internal & External Oblique
- Transversus Abdominis
- Multifidus
- Quadratus Lumborum

### Arms
- Biceps Brachii
- Triceps Brachii
- Brachialis
- Brachioradialis
- Wrist Extensors & Flexors

## 4. App implementation backlog

| Priority | Work item | Acceptance evidence |
|---|---|---|
| P0 | Replace generic five-module-only curriculum claims with the eight official CPT section labels and clear source/version attribution | App and documentation identify the December 2025 prospectus as the selected reference |
| P0 | Build a visible syllabus mapper for all eight sections and their topics | Every topic above appears with a mapping status |
| P0 | Add five body-part chapter landing pages and muscle coverage checklists | Back, legs, chest/shoulder, abdominal group and arms each have explicit coverage |
| P0 | Add Unit Test 1 and Unit Test 2 placeholders/knowledge-check groupings | Unit tests are visible but not described as official exam questions |
| P1 | Add explicit fitness testing, scheduling and assessment-criteria study units | Each topic has learner notes and faculty-review status |
| P1 | Add cardio regulations and trauma-response learning placeholders | Source gap is disclosed; no unsupported procedural instructions or certification claims |
| P1 | Expand professional ethics/personality-development reflection content | Learner reflection activity exists and is faculty-review flagged |
| P1 | Review Basic Nutrition topic for CPT scope | Content is limited to what faculty approves for CPT |
| P2 | Review all existing practice questions against the official topic map | Each question has a topic/section tag and reviewer status |
| P2 | Add practical observation records for the five body-part demonstrations | Clearly labelled practice/observation records; no claim of competency sign-off |

## 5. Question-bank governance

The repository contains an existing practice question bank. Until every item is reviewed, use these labels:
- **Independent practice question** — authored for this app; not an official K11 question.
- **Mapped to CPT topic** — topic mapping has been assigned against the prospectus.
- **Faculty reviewed** — a qualified reviewer has checked accuracy, terminology and level.
- **Approved for use** — only when an authorised K11 reviewer has explicitly approved it.

Recommended metadata for each question:
`question_id`, `official_section`, `official_topic`, `app_module`, `difficulty`, `answer_rationale`, `source_basis`, `review_status`, `reviewer_role`, `review_date`.

Do not label the question bank “K11 exam questions” or imply it reproduces the official examination.

## 6. Content and safety boundaries

- A syllabus heading is not enough evidence to write detailed teaching instructions. Obtain faculty notes or approved learning resources for detailed content.
- Trauma Response is a course topic; this app cannot deliver or certify First Aid, CPR or AED competence.
- Practical exercise execution requires supervised instruction and assessment. A learner reading an app page is not a practical pass.
- The prospectus does not specify detailed pass marks, exam weighting, a practical session-by-session plan or the content of Unit Tests 1 and 2.
- Do not invent those details.
- This independent prototype is not affiliated with, endorsed by or operated by K11.

## 7. Faculty validation workflow

1. Obtain the current batch-specific authorised CPT handbook, timetable and faculty learning material.
2. Confirm that the December 2025 prospectus remains the applicable syllabus version.
3. Review every mapping row and resolve gaps.
4. Review each practice question and answer rationale.
5. Review all safety-sensitive content, particularly exercise execution and trauma response.
6. Record reviewer name/role, review date, evidence and approval status.
7. Only after explicit approval, change the app's status from “mapping framework” to the approved wording supplied by K11.

## 8. Source and provenance

Primary source: K11 School of Fitness Sciences, *Prospectus* (December 2025 PDF), CPT section. The prospectus specifies 32 theory sessions (93 hours), 12 practical sessions (30 hours), 123 total face-to-face hours, the eight theory sections, theory examination, practical viva and NSQF Level-4 examination.

[Open the official K11 prospectus PDF](https://www.keleven.com/wp-content/uploads/2025/12/K11-School-of-Fitness-Sciences-Prospectus-2.pdf)

Companion source-transcribed reference: [OFFICIAL_K11_CPT_SYLLABUS.md](OFFICIAL_K11_CPT_SYLLABUS.md).
