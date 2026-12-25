import os

import streamlit as st

import avatar
import db
from checks import check

TYPES = ["name", "email", "phone", "address", "number", "text"]


def say(text, mood="normal"):
    audio, seconds = avatar.speak(text)
    st.session_state.speech = (text, mood, audio, seconds)


def start():
    st.session_state.questions = db.get_questions()
    st.session_state.answers = []
    st.session_state.done = False
    say(db.get_messages()["welcome"] + " " + st.session_state.questions[0][0], "happy")


def show_avatar():
    text, mood, audio, seconds = st.session_state.speech
    st.image(avatar.draw(mood, seconds))
    st.info(text)
    if audio:
        st.audio(audio, format="audio/wav", autoplay=True)


def interview():
    if "questions" not in st.session_state:
        st.write("Press the button to meet your interviewer.")
        if st.button("Start interview"):
            start()
            st.rerun()
        return

    show_avatar()
    questions = st.session_state.questions
    answers = st.session_state.answers
    step = len(answers)

    if st.session_state.done:
        if st.button("New interview"):
            start()
            st.rerun()

    elif step < len(questions):
        question, kind = questions[step]
        st.progress(step / len(questions))
        with st.form("answer", clear_on_submit=True):
            answer = st.text_input("Your answer")
            sent = st.form_submit_button("Reply")
        if sent:
            problem = check(kind, answer)
            if problem:
                say(problem, "confused")
            else:
                answers.append((question, answer.strip()))
                if len(answers) < len(questions):
                    say("Got it. " + questions[len(answers)][0], "happy")
                else:
                    say("Please check your details. Should I save them?")
            st.rerun()

    else:
        for question, answer in answers:
            st.write(f"**{question}**")
            st.text(answer)
        if st.button("Yes, save"):
            db.save_candidate(answers)
            st.session_state.done = True
            say(db.get_messages()["closing"], "happy")
            st.rerun()
        if st.button("No, start again"):
            start()
            st.rerun()


def admin():
    password = st.text_input("Admin password", type="password")
    if password != os.getenv("ADMIN_PASSWORD", "admin123"):
        return

    messages = db.get_messages()
    welcome = st.text_area("Welcome message", messages["welcome"])
    closing = st.text_area("Closing message", messages["closing"])

    st.write("Questions")
    rows = [{"question": q, "type": t} for q, t in db.get_questions()]
    edited = st.data_editor(
        rows,
        num_rows="dynamic",
        column_config={"type": st.column_config.SelectboxColumn(options=TYPES, default="text", required=True)},
    )

    if st.button("Save changes"):
        questions = [(r["question"].strip(), r["type"] or "text") for r in edited if (r.get("question") or "").strip()]
        if questions:
            db.save_questions(questions)
            db.save_message("welcome", welcome)
            db.save_message("closing", closing)
            st.success("Saved")
        else:
            st.error("Add at least one question")

    st.write("Saved responses")
    st.dataframe(db.get_responses())


db.setup()
st.title("AI Interview Assistant")
if st.sidebar.radio("Menu", ["Interview", "Admin"]) == "Interview":
    interview()
else:
    admin()
