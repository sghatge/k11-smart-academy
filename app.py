import os, random, re, csv, io
from pathlib import Path
import streamlit as st
from question_bank import QUESTIONS, SCENARIOS, GLOSSARY
st.set_page_config(page_title="K11 Smart Academy",page_icon="💪",layout="wide")
st.markdown("""<style>.main .block-container{max-width:1180px;padding-top:1.4rem}.hero{padding:1.3rem 1.5rem;border-radius:18px;background:linear-gradient(120deg,#102b3f,#176b67);color:white}.hero h1{color:white;margin:0}.hero p{color:#e5f4f2;margin:.35rem 0 0}div[data-testid="stMetric"]{border:1px solid rgba(128,128,128,.22);padding:12px;border-radius:12px}</style>""",unsafe_allow_html=True)
for k,v in {"attempted":0,"correct":0,"history":[],"done":[]}.items():
    if k not in st.session_state: st.session_state[k]=v
def get_gemini_key():
    key = os.getenv("GEMINI_API_KEY", "")
    if not key:
        try:
            key = st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            key = ""
    return key

api_key = get_gemini_key()
st.sidebar.markdown("### Learning mode")
mode = st.sidebar.radio(
    "Choose experience",
    ["Free Mode", "AI Mode"],
    index=0,
    help="Free Mode needs no API key. AI Mode uses Gemini when a key is configured."
)
if "gemini_verified" not in st.session_state:
    st.session_state.gemini_verified = None
if mode == "AI Mode" and api_key:
    st.sidebar.info("Gemini API key detected")
    if st.sidebar.button("Verify Gemini connection", use_container_width=True):
        try:
            from google import genai
            check_client = genai.Client(api_key=api_key)
            check_client.models.generate_content(
                model="gemini-2.5-flash",
                contents="Reply with exactly: K11 GEMINI CONNECTION OK"
            )
            st.session_state.gemini_verified = True
        except Exception as exc:
            st.session_state.gemini_verified = False
            st.session_state.gemini_error = type(exc).__name__
    if st.session_state.gemini_verified is True:
        st.sidebar.success("Gemini API verified")
    elif st.session_state.gemini_verified is False:
        st.sidebar.error("Gemini verification failed")
        st.sidebar.caption("Check the key, model access, API status and usage limits.")
        st.sidebar.caption("Error type: " + st.session_state.get("gemini_error", "Unknown"))
    else:
        st.sidebar.warning("Key detected — not yet verified")
elif mode == "AI Mode":
    st.sidebar.warning("Gemini key not configured")
    st.sidebar.caption("Add GEMINI_API_KEY under Streamlit App Settings → Secrets.")
else:
    st.sidebar.info("Free Mode — no API key needed")
pages=["Dashboard","Syllabus Mapper","Study Guide","AI Tutor","Question Bank","Mock Examination","Client Role-play","Demo & Experiments","Glossary","My Progress"]
page=st.sidebar.radio("K11 Smart Academy",pages)
ASSETS = Path(__file__).parent / "assets"
def show_asset(filename, caption=None, width=None):
    asset = ASSETS / filename
    if asset.exists():
        st.image(str(asset), caption=caption, use_container_width=True)
domains=sorted(set(q["domain"] for q in QUESTIONS))
levels=["Beginner","Intermediate","Advanced"]
def ai(prompt):
    if mode != "AI Mode":
        return None
    key = get_gemini_key()
    if not key:
        return None
    try:
        from google import genai
        return genai.Client(api_key=key).models.generate_content(model="gemini-2.5-flash",contents="You are a careful fitness-science study tutor. Explain with examples. Never diagnose or prescribe clinical treatment. Encourage faculty validation and qualified referral where needed.\n"+prompt).text
    except Exception as e:return f"AI unavailable: {type(e).__name__}"
def record(q,ans):
    st.session_state.attempted+=1
    ok=ans==q["answer"]
    st.session_state.correct+=int(ok)
    st.session_state.history.append((q["domain"],ok))
    return ok
if page=="Dashboard":
    show_asset("k11_smart_academy_hero.png", "Learn • Practise • Assess • Apply")
    st.markdown('<div class="hero"><h1>K11 Smart Academy</h1><p>Student learning, practice and coaching simulation workspace.</p></div>',unsafe_allow_html=True)
    a,b,c,d=st.columns(4);a.metric("Practice questions",len(QUESTIONS));b.metric("Attempted",st.session_state.attempted);c.metric("Accuracy",f"{round(100*st.session_state.correct/max(1,st.session_state.attempted))}%");d.metric("Role-plays completed",len(st.session_state.done))
    st.subheader("Explore your learning modules")
    module_cards = [
        ("Study Guide","module_study_guide.png","Topic notes, diagrams and worked examples"),
        ("Practice Questions","module_practice_questions.png","510 MCQs with explanations"),
        ("AI Tutor","module_ai_tutor.png","Gemini-powered learning support"),
        ("Mock Examination","module_mock_exam.png","Exam-style practice and review"),
        ("Client Role-play","module_client_roleplay.png","Trainer–client communication practice"),
        ("Demo & Experiments","module_demos.png","Interactive fitness-science activities"),
        ("Syllabus Mapper","module_syllabus_mapper.png","Map official topics and identify gaps"),
        ("Progress Tracker","module_progress.png","Review learning progress"),
        ("Glossary","module_glossary.png","Fitness-science terminology"),
    ]
    cards=st.columns(3)
    for i,(title,asset,desc) in enumerate(module_cards):
        with cards[i%3]:
            show_asset(asset)
            st.markdown(f"**{title}**")
            st.caption(desc)
    st.info("510 practice items, 8 client scenarios, mock exams, answer explanations, bespoke module artwork and interactive experiments. Free Mode works without an API key.")

elif page=="Syllabus Mapper":
    st.title("🗂️ K11 Syllabus Alignment & Study Planner")
    show_asset("module_syllabus_mapper.png", "Bespoke syllabus-mapping module artwork")
    st.write("Upload your official course syllabus or module outline. This tool extracts topics, compares them with the current learning bank, and creates a draft revision map.")
    st.warning("No official K11 syllabus has been supplied yet. Until you upload one, this is a mapping framework—not a claim that the practice bank matches K11's actual curriculum.")
    uploaded=st.file_uploader("Upload official syllabus (PDF, DOCX or TXT)",type=["pdf","docx","txt"])
    syllabus_text=""
    if uploaded:
        suffix=uploaded.name.rsplit(".",1)[-1].lower()
        try:
            raw=uploaded.getvalue()
            if suffix=="txt":
                syllabus_text=raw.decode("utf-8",errors="ignore")
            elif suffix=="pdf":
                try:
                    from pypdf import PdfReader
                    reader=PdfReader(io.BytesIO(raw))
                    syllabus_text="\n".join(page.extract_text() or "" for page in reader.pages)
                except Exception as ex:
                    st.error("Could not extract PDF text. Try a text-based PDF or upload a DOCX/TXT version.")
            elif suffix=="docx":
                try:
                    from docx import Document
                    doc=Document(io.BytesIO(raw))
                    syllabus_text="\n".join(p.text for p in doc.paragraphs)
                    for table in doc.tables:
                        for row in table.rows:
                            syllabus_text+="\n"+" | ".join(cell.text for cell in row.cells)
                except Exception:
                    st.error("Could not read this DOCX. Try saving the syllabus as PDF or TXT.")
        except Exception:
            st.error("The file could not be read.")
    if syllabus_text.strip():
        st.success(f"Extracted approximately {len(syllabus_text.split())} words from {uploaded.name}.")
        with st.expander("Preview extracted syllabus text"):
            st.text(syllabus_text[:12000])
        # Detect likely syllabus headings and lines. Preserve meaningful text, remove noise.
        lines=[re.sub(r"\s+"," ",x).strip(" •\t-") for x in syllabus_text.splitlines()]
        candidates=[]
        for line in lines:
            if 4 <= len(line) <= 120 and len(line.split()) <= 16:
                cleaned=re.sub(r"^\d+(\.\d+)*[\s.)-]+","",line).strip()
                if cleaned and cleaned.lower() not in {"contents","learning outcomes","course overview","page"}:
                    candidates.append(cleaned)
        # De-duplicate while preserving order.
        seen=set(); topics=[]
        for x in candidates:
            key=x.lower()
            if key not in seen:
                seen.add(key); topics.append(x)
        st.subheader("Detected syllabus topics")
        if not topics:
            st.info("No clear headings detected. Use the manual topic box below to add module headings.")
        manual=st.text_area("Edit or add syllabus topics (one topic per line)",value="\n".join(topics[:100]),height=220)
        chosen=[x.strip() for x in manual.splitlines() if x.strip()]
        if chosen:
            bank_terms=[(q["term"],q["domain"],q["level"]) for q in QUESTIONS]
            rows=[]
            for topic in chosen:
                words=set(re.findall(r"[a-zA-Z]{4,}",topic.lower()))
                scored=[]
                for term,domain,level in bank_terms:
                    term_words=set(re.findall(r"[a-zA-Z]{4,}",term.lower()))
                    overlap=len(words & term_words)
                    if overlap:
                        scored.append((overlap,term,domain,level))
                scored.sort(reverse=True)
                unique=[]
                for item in scored:
                    if item[1] not in [u[1] for u in unique]:
                        unique.append(item)
                if unique:
                    rows.append((topic,"Potential match",", ".join(x[1] for x in unique[:4]),unique[0][2]))
                else:
                    rows.append((topic,"Faculty review needed","No direct keyword match","Unmapped"))
            st.subheader("Draft syllabus-to-content map")
            st.caption("Keyword matches are suggestions only. Similar terminology, learning outcomes and practical competencies require faculty review.")
            for topic,status,matches,domain in rows:
                with st.container(border=True):
                    st.markdown(f"**{topic}**")
                    st.caption(f"{status} · {domain}")
                    st.write(matches)
            out=io.StringIO()
            writer=csv.writer(out)
            writer.writerow(["Syllabus topic","Mapping status","Potential question-bank matches","Suggested domain","Faculty validation"])
            for topic,status,matches,domain in rows:
                writer.writerow([topic,status,matches,domain,"Required"])
            st.download_button("Download syllabus mapping CSV",out.getvalue().encode("utf-8"),"k11_syllabus_alignment_draft.csv","text/csv",type="primary")
            st.metric("Syllabus topics detected",len(chosen))
            st.metric("Topics with potential matches",sum(1 for r in rows if r[1]=="Potential match"))
    else:
        st.subheader("What the mapper will produce")
        st.markdown("""
        1. Extract module headings and learning outcomes from the uploaded syllabus.
        2. Identify potentially related concepts in the current practice bank.
        3. Flag unmapped syllabus topics for new question development.
        4. Export a CSV for faculty review.
        5. Use the approved map to prioritise study and mock-exam coverage.
        """)
        st.info("Upload the actual K11 syllabus to complete the alignment accurately. Do not use the generic question bank as an official exam blueprint.")

elif page=="Study Guide":
    st.title("📘 Interactive Fitness Science Study Guide")
    st.write("Explore each chapter with dedicated artwork, key concepts, practical application and a quick knowledge check.")
    chapters = [
        {"name":"Exercise Science","image":"chapter_exercise_science.png","intro":"Understand how the body responds to one session and adapts across repeated training.","concepts":[("Acute response","A short-term change during or immediately after one exercise session."),("Chronic adaptation","A longer-term change that develops through repeated training and adequate recovery."),("Specificity","Adaptation reflects the demands practised."),("Progressive overload","A planned increase in training demand as readiness allows."),("Recovery","The process and conditions that support restoration and adaptation after training.")],"scenario":"A learner's heart rate rises during a brisk walk. This is an acute response. If repeated training makes the same walk feel easier over several weeks, that may reflect chronic adaptation."},
        {"name":"Anatomy & Biomechanics","image":"chapter_anatomy_biomechanics.png","intro":"Connect anatomical structures, joint actions, movement planes and muscle actions to exercise technique.","concepts":[("Sagittal plane","Divides the body into left and right portions; many flexion and extension movements occur here."),("Frontal plane","Divides the body into front and back portions."),("Transverse plane","Divides the body into upper and lower portions."),("Concentric action","A muscle shortens while producing force."),("Eccentric action","A muscle lengthens while producing force.")],"scenario":"During a controlled squat, observe the hip, knee and ankle actions from a safe viewing angle. Describe what you see before offering one clear coaching cue."},
        {"name":"Training & Coaching","image":"chapter_training_coaching.png","intro":"Apply training principles and communication skills to practical coaching decisions.","concepts":[("FITT","Frequency, Intensity, Time and Type."),("Warm-up","Preparation for the demands of a training session."),("Regression","A modification that makes a task more accessible."),("Progression","A planned increase in challenge as readiness allows."),("Adherence","Consistency in following an agreed programme.")],"scenario":"A learner cannot yet complete a controlled floor push-up. Offer an accessible regression, coach quality repetitions and progress only when the learner is ready."},
        {"name":"Nutrition","image":"chapter_nutrition.png","intro":"Build foundational nutrition literacy while respecting professional boundaries and referral requirements.","concepts":[("Macronutrients","Protein, carbohydrate and fat are required in relatively large amounts."),("Micronutrients","Vitamins and minerals are needed in relatively small amounts."),("Energy balance","The relationship between energy intake and expenditure over time."),("Dietary fibre","Carbohydrate that is not fully digested and supports digestive health."),("Hydration","Maintaining adequate body-fluid balance.")],"scenario":"When comparing two food labels, check serving sizes and compare relevant values such as fibre, sugars and sodium. Avoid universal claims or individualised clinical diet prescriptions."},
        {"name":"Professional Practice","image":"chapter_professional_practice.png","intro":"Practise safe, ethical and client-centred conduct within your competence and role.","concepts":[("Consent","Explain the activity and obtain appropriate agreement before proceeding."),("Confidentiality","Protect private client information and share it only appropriately."),("Scope of practice","Work within your competence, qualification and permitted activity."),("Referral","Direct a person to an appropriately qualified professional."),("Escalation","Follow the appropriate procedure to raise a safety concern or seek qualified help.")],"scenario":"If a client reports sharp pain, stop the activity, do not diagnose, follow facility escalation procedures and recommend appropriate qualified assessment."}
    ]
    for idx, ch in enumerate(chapters):
        with st.container(border=True):
            st.subheader(f"Chapter {idx+1} · {ch['name']}")
            st.image(str(ASSETS / ch["image"]), use_container_width=True)
            st.write(ch["intro"])
            concept_visuals = {
                "Acute response":"concept_cardio_oxygen.jpg", "Chronic adaptation":"concept_training_adaptation.jpg",
                "Specificity":"concept_training_adaptation.jpg", "Progressive overload":"concept_progressive_overload.jpg", "Recovery":"concept_training_adaptation.jpg",
                "Sagittal plane":"concept_movement_planes.jpg", "Frontal plane":"concept_movement_planes.jpg", "Transverse plane":"concept_movement_planes.jpg",
                "Concentric action":"concept_muscle_actions.jpg", "Eccentric action":"concept_muscle_actions.jpg",
                "FITT":"concept_progressive_overload.jpg", "Warm-up":"concept_coaching_feedback.jpg", "Regression":"concept_coaching_feedback.jpg",
                "Progression":"concept_progressive_overload.jpg", "Adherence":"concept_coaching_feedback.jpg",
                "Macronutrients":"concept_nutrition_energy.jpg", "Micronutrients":"concept_nutrition_energy.jpg", "Energy balance":"concept_nutrition_energy.jpg",
                "Dietary fibre":"concept_nutrition_energy.jpg", "Hydration":"concept_nutrition_energy.jpg",
                "Consent":"concept_professional_safety.jpg", "Confidentiality":"concept_professional_safety.jpg", "Scope of practice":"concept_professional_safety.jpg",
                "Referral":"concept_professional_safety.jpg", "Escalation":"concept_professional_safety.jpg"
            }
            with st.expander("📖 Learn the key concepts", expanded=(idx==0)):
                for term, definition in ch["concepts"]:
                    with st.container(border=True):
                        image_name = concept_visuals.get(term)
                        visual_col, text_col = st.columns([1, 2])
                        with visual_col:
                            if image_name and (ASSETS / image_name).exists():
                                st.image(str(ASSETS / image_name), caption=term, use_container_width=True)
                        with text_col:
                            st.markdown(f"**{term}**")
                            st.write(definition)
                            st.caption("Study cue: explain the concept in your own words, then connect it to a safe, observable gym example.")
            with st.expander("🏋️ Apply it: practical scenario"):
                st.write(ch["scenario"])
                st.caption("Think about the principle, the evidence you can observe, and the safest next step.")
            bank = [q for q in QUESTIONS if q["domain"] == ch["name"]]
            if bank:
                q = bank[(idx * 7) % len(bank)]
                qkey = f"chapter_quiz_{idx}"
                st.markdown("**⚡ Quick knowledge check**")
                st.write(q["question"])
                answer = st.radio("Choose one answer", q["options"], key=f"{qkey}_answer", index=None, label_visibility="collapsed")
                if st.button("Check my answer", key=f"{qkey}_check"):
                    if answer is None:
                        st.warning("Choose an answer first.")
                    elif answer == q["options"][q["answer"]]:
                        st.session_state[f"{qkey}_result"] = True
                    else:
                        st.session_state[f"{qkey}_result"] = False
                    st.session_state[f"{qkey}_shown"] = True
                if st.session_state.get(f"{qkey}_shown"):
                    if st.session_state.get(f"{qkey}_result"):
                        st.success("Correct — well done!")
                    else:
                        st.error("Not quite. Review the explanation below and try another question in the Question Bank.")
                    st.info(q["explanation"])
    st.divider()
    st.subheader("🃏 Revision flashcards")
    flash_terms = [x for x in GLOSSARY if x[0] in {t for c in chapters for t,d in c["concepts"]}]
    if flash_terms:
        term, definition = st.selectbox("Choose a term", flash_terms, format_func=lambda x:x[0], key="study_flashcard")
        if st.toggle("Reveal definition", key="study_flashcard_reveal"):
            st.success(definition)
    st.warning("Use official K11 course materials and faculty notes as the authority for examinable terminology. This independent learning prototype is not official K11 software.")

elif page=="AI Tutor":
    st.title("🤖 AI Fitness Science Tutor")
    show_asset("module_ai_tutor.png", "Bespoke AI Tutor module artwork")
    if mode == "Free Mode":
        st.info("Free Mode is active. Switch to AI Mode in the sidebar to use Gemini. All other learning features remain available without an API key.")
    elif not api_key:
        st.warning("AI Mode is selected, but no Gemini API key is configured. Add GEMINI_API_KEY in Streamlit App Settings → Secrets, then save and wait for the app to restart.")
    elif st.session_state.gemini_verified is not True:
        st.info("A key is present, but the live Gemini connection has not yet been verified. Use 'Verify Gemini connection' in the sidebar before relying on AI responses.")
    topic=st.selectbox("Topic",domains);level=st.selectbox("Level",levels)
    prompt=st.text_area("Ask a question",placeholder="Explain eccentric muscle action using a squat.")
    if st.button("Explain",type="primary",disabled=not prompt.strip()):
        result=ai(f"Topic: {topic}. Level: {level}. Question: {prompt}. Provide definition, analogy, gym example, misconception and 3 self-test questions.")
        if result:st.write(result)
        else:
            st.info("Gemini responses are unavailable in Free Mode or until GEMINI_API_KEY is configured. Here are related offline study-bank explanations.")
            for q in [x for x in QUESTIONS if x["domain"]==topic][:4]:st.markdown(f"**{q['term']}** — {q['explanation']}")
elif page=="Question Bank":
    st.title("🧠 510 Topic-wise Practice Questions")
    show_asset("module_practice_questions.png", "Bespoke practice-question module artwork")
    st.caption("Use the question bank to practise recall, application and exam-style reasoning.")
    a,b,c=st.columns(3);domain=a.selectbox("Topic",["All"]+domains);level=b.selectbox("Difficulty",["All"]+levels);n=c.selectbox("Question count",[5,10,15,20])
    pool=[q for q in QUESTIONS if (domain=="All" or q["domain"]==domain) and (level=="All" or q["level"]==level)]
    st.caption(f"{len(pool)} questions match this filter.")
    if st.button("Generate practice set",type="primary") and pool:st.session_state.practice=random.sample(pool,min(n,len(pool)));st.session_state.practice_result=None
    if st.session_state.get("practice"):
        with st.form("practice"):
            answers=[]
            for i,q in enumerate(st.session_state.practice):
                st.markdown(f"**{i+1}. {q['question']}**")
                answers.append(st.radio("Select",q["options"],key=f"pq{i}",label_visibility="collapsed"))
            submit=st.form_submit_button("Submit answers")
        if submit:
            score=0
            for q,a in zip(st.session_state.practice,answers):
                score+=record(q,q["options"].index(a))
            st.session_state.practice_result=(score,len(answers),answers)
        if st.session_state.get("practice_result"):
            score,total,answers=st.session_state.practice_result
            st.subheader(f"Score: {score}/{total} ({round(score/total*100)}%)")
            for q,a in zip(st.session_state.practice,answers):
                st.markdown(f"**{q['term']}** — Correct answer: {q['options'][q['answer']]}. {q['explanation']}")
elif page=="Mock Examination":
    st.title("⏱️ Mock Examination")
    show_asset("module_mock_exam.png", "Bespoke mock-examination module artwork")
    st.write("20 mixed questions sampled from the complete bank. Suggested time limit is self-managed; this prototype does not enforce a countdown.")
    mins=st.select_slider("Suggested time (minutes)",[20,25,30,40,45],value=30)
    if st.button("Start new mock exam",type="primary"):st.session_state.exam=random.sample(QUESTIONS,20);st.session_state.exam_result=None
    if st.session_state.get("exam"):
        st.info(f"Suggested time: {mins} minutes.")
        with st.form("exam"):
            answers=[]
            for i,q in enumerate(st.session_state.exam):
                st.markdown(f"**Q{i+1}. {q['question']}**")
                answers.append(st.radio("Answer",q["options"],key=f"ex{i}",label_visibility="collapsed"))
            submit=st.form_submit_button("Submit examination")
        if submit:
            score=sum(a==q["options"][q["answer"]] for q,a in zip(st.session_state.exam,answers))
            st.session_state.exam_result=(score,answers)
            for q,a in zip(st.session_state.exam,answers):record(q,q["options"].index(a))
        if st.session_state.get("exam_result"):
            score,answers=st.session_state.exam_result;pct=round(score/20*100)
            st.subheader(f"Result: {score}/20 — {pct}%")
            st.success("Strong performance." if pct>=80 else "Good progress—review explanations and weak topics." if pct>=60 else "Revise the foundations and try a fresh paper.")
            weak={}
            for q,a in zip(st.session_state.exam,answers):
                if a!=q["options"][q["answer"]]:weak[q["domain"]]=weak.get(q["domain"],0)+1
            if weak:st.write("Priority revision: "+", ".join(sorted(weak,key=weak.get,reverse=True)))
            with st.expander("Review answers and explanations"):
                for q,a in zip(st.session_state.exam,answers):st.markdown(f"**{q['term']}** — You chose: {a}. Correct: {q['options'][q['answer']]}. {q['explanation']}")
elif page=="Client Role-play":
    st.title("🎭 Trainer–Client Role-play")
    show_asset("module_client_roleplay.png", "Bespoke trainer–client role-play artwork")
    show_asset("dashboard_visual_concept.png", "Practice professional trainer–client communication")
    s=st.selectbox("Choose scenario",SCENARIOS,key="scen")
    st.subheader(s["title"]);st.info("**Client situation:** "+s["brief"]);st.write("**Your task:** "+s["task"])
    response=st.text_area("Write your trainer response",height=140)
    if st.button("Review response",type="primary",disabled=not response.strip()):
        st.session_state.roleplay=response;st.session_state.active=s
        if s["title"] not in st.session_state.done:st.session_state.done.append(s["title"])
    if st.session_state.get("active",{}).get("title")==s["title"] and st.session_state.get("roleplay"):
        st.subheader("Self-assessment rubric")
        for item in s["rubric"]:st.checkbox(item,key="rub_"+s["title"]+item)
        st.markdown("**Suggested reasoning**");st.write(s["model"])
        feedback=ai(f"Give constructive feedback on this fitness student roleplay. Scenario: {s['brief']} Criteria: {s['rubric']}. Student response: {st.session_state.roleplay}")
        if feedback:st.markdown("**AI feedback**");st.write(feedback)
        else:st.caption("AI feedback requires optional Gemini API key. Use the rubric for self-review.")
elif page=="Demo & Experiments":
    st.title("🧪 Interactive Demos & Fitness Science Experiments")
    st.write("Explore simplified learning models. These are educational demonstrations, not clinical assessments or personalised exercise prescriptions.")
    tabs=st.tabs(["Muscle activation","Movement analysis","Energy systems","BMI & body composition","1RM predictor","Heart-rate zones"])
    with tabs[0]:
        show_asset("demo_muscle_activation.png", "Bespoke muscle activation lab visual")
        st.subheader("Muscle activation learning demo")
        exercise=st.selectbox("Choose an exercise",["Squat","Biceps curl","Push-up","Lat pulldown"])
        focus={"Squat":"Quadriceps, gluteals and trunk stabilisers","Biceps curl":"Elbow flexors, especially biceps brachii","Push-up":"Pectoralis major, triceps and anterior deltoids","Lat pulldown":"Latissimus dorsi, elbow flexors and scapular stabilisers"}
        st.success(f"Primary muscles and supporting groups: {focus[exercise]}")
        st.caption("Muscle contribution varies with technique, anatomy, range of motion and load.")
    with tabs[1]:
        show_asset("module_demos.png", "Movement analysis lab")
        st.subheader("Squat movement observation")
        depth=st.select_slider("Observed squat depth",["Quarter squat","Parallel","Below parallel"])
        knees=st.selectbox("Knee tracking",["Generally aligned with toes","Knees move inward","Not clearly visible"])
        trunk=st.selectbox("Trunk position",["Controlled and stable","Excessive forward lean","Loss of trunk control"])
        st.write("Observation summary")
        st.write(f"- Depth: {depth}\n- Knee tracking: {knees}\n- Trunk: {trunk}")
        st.info("Use multiple viewing angles and qualified coaching judgement; a single visual cue does not diagnose injury risk.")
    with tabs[2]:
        show_asset("demo_energy_systems.png", "Bespoke energy systems lab visual")
        st.subheader("Energy-system emphasis explorer")
        duration=st.slider("Effort duration (seconds)",5,900,30,5)
        if duration<=10: label="Very short, explosive efforts: phosphagen contribution is prominent"
        elif duration<=120: label="High-intensity efforts: glycolytic contribution increases alongside oxidative metabolism"
        else: label="Longer efforts: oxidative metabolism becomes increasingly important"
        st.success(label)
        st.caption("All three energy systems contribute continuously; relative contribution changes with intensity and duration.")
    with tabs[3]:
        show_asset("experiment_body_composition.png", "Bespoke body composition experiment visual")
        st.subheader("BMI calculator")
        h=st.number_input("Height (cm)",100.0,230.0,170.0,step=1.0)
        w=st.number_input("Weight (kg)",25.0,250.0,70.0,step=0.5)
        bmi=w/((h/100)**2)
        st.metric("BMI",f"{bmi:.1f}")
        st.caption("BMI is a screening measure and does not directly measure body fat or distinguish fat from lean mass.")
    with tabs[4]:
        show_asset("experiment_1rm.png", "Bespoke estimated one-repetition maximum visual")
        st.subheader("Estimated 1RM (Epley equation)")
        load=st.number_input("Load lifted (kg)",1.0,500.0,60.0,step=2.5)
        reps=st.slider("Repetitions completed",1,12,8)
        est=load*(1+reps/30)
        st.metric("Estimated 1RM",f"{est:.1f} kg")
        st.caption("A mathematical estimate, not a recommendation to attempt a maximal lift. Use appropriate supervision and safety procedures.")
    with tabs[5]:
        show_asset("experiment_heart_rate.png", "Bespoke heart-rate zone experiment visual")
        st.subheader("Estimated heart-rate zones")
        age=st.number_input("Age (years)",15,90,25)
        max_hr=220-age
        low=round(max_hr*.70); high=round(max_hr*.80)
        st.metric("Estimated 70–80% zone",f"{low}–{high} bpm")
        st.caption("220 − age is a rough population estimate. Individual maximum heart rate varies; this is not medical guidance.")
elif page=="Glossary":
    st.title("📚 Searchable Glossary")
    show_asset("module_glossary.png", "Bespoke glossary module artwork")
    search=st.text_input("Search terms")
    found=[x for x in GLOSSARY if search.lower() in x[0].lower() or search.lower() in x[1].lower()]
    for term,definition in found:
        with st.expander(term):st.write(definition)
    st.caption(f"{len(found)} terms shown.")
elif page=="My Progress":
    st.title("📈 My Progress")
    show_asset("module_progress.png", "Bespoke progress-tracking module artwork")
    accuracy=round(100*st.session_state.correct/max(1,st.session_state.attempted))
    a,b,c=st.columns(3);a.metric("Attempted",st.session_state.attempted);b.metric("Correct",st.session_state.correct);c.metric("Accuracy",f"{accuracy}%")
    st.progress(accuracy/100)
    if st.session_state.history:
        stats={}
        for topic,ok in st.session_state.history:
            v=stats.setdefault(topic,[0,0]);v[0]+=1;v[1]+=int(ok)
        for topic,(total,correct) in stats.items():
            pct=round(correct/total*100);st.write(f"**{topic}:** {pct}% ({correct}/{total})");st.progress(pct/100)
    else:st.info("Attempt practice questions or a mock exam to build your progress report.")
    st.caption("Progress is session-only and resets when the session ends.")
st.divider()
st.caption("Independent educational prototype, not affiliated with K11. Faculty should review content before formal student use. Not medical advice.")
