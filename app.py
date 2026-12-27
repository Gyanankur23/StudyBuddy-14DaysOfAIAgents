"""StudyBuddy - Streamlit app.

Run:  streamlit run app.py
"""

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from studybuddy.chat import chat as chat_reply
from studybuddy.chains import (
    explain_chain,
    make_flashcards,
    make_quiz,
    study_chain,
    summarise_chain,
)
from studybuddy.kb import ensure_index
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain

st.set_page_config(page_title="StudyBuddy", page_icon="📚", layout="wide")
st.title("📚 StudyBuddy")

# --- Sidebar ---------------------------------------------------------------
with st.sidebar:
    st.header("Settings")
    topic = st.text_input("Topic", value="Transformers & RAG")
    provider = st.selectbox("LLM provider", ["gemini", "groq", "ollama"])
    st.divider()
    st.caption("Modes: Chat, Explain, Flashcards, Quiz, Summarise, Ask my notes")

mode = st.radio(
    "What do you want to do?",
    ["Chat", "Explain", "Flashcards", "Quiz", "Summarise my notes", "Ask my notes"],
    horizontal=True,
)

# --- Chat -------------------------------------------------------------------
if mode == "Chat":
    if "history" not in st.session_state:
        st.session_state.history = []

    for msg in st.session_state.history:
        with st.chat_message("assistant" if isinstance(msg, AIMessage) else "user"):
            st.write(msg.content)

    if user_text := st.chat_input("Ask StudyBuddy anything..."):
        st.session_state.history.append(HumanMessage(content=user_text))
        with st.chat_message("user"):
            st.write(user_text)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = chat_reply(st.session_state.history, user_text, provider)
            st.write(reply)
        st.session_state.history.append(AIMessage(content=reply))

# --- Explain / Study ---------------------------------------------------------
elif mode == "Explain":
    action = st.radio("Action", ["Explain", "Study (explain + revision bullets)"], horizontal=True)
    if st.button("Run", type="primary"):
        with st.spinner("Working..."):
            if action == "Explain":
                st.write(explain_chain(topic, provider))
            else:
                result = study_chain(topic, provider)
                st.subheader("Explanation")
                st.write(result["explanation"])
                st.subheader("Revision bullets")
                for b in result["revision_bullets"]:
                    st.markdown(f"- {b}")

# --- Flashcards ---------------------------------------------------------------
elif mode == "Flashcards":
    if st.button("Generate flashcards", type="primary"):
        with st.spinner("Generating flashcards..."):
            deck = make_flashcards(topic, provider)
        for card in deck.cards:
            with st.expander(card.front):
                st.write(card.back)

# --- Quiz ---------------------------------------------------------------------
elif mode == "Quiz":
    if st.button("Generate quiz", type="primary"):
        with st.spinner("Generating quiz..."):
            quiz = make_quiz(topic, provider)
        for i, q in enumerate(quiz.questions, start=1):
            st.markdown(f"**Q{i}. {q.question}**")
            choice = st.radio(
                "Your answer",
                q.options,
                key=f"q{i}",
                index=None,
                horizontal=True,
            )
            if choice is not None:
                picked = q.options.index(choice)
                if picked == q.correct_index:
                    st.success("Correct!")
                else:
                    st.error(f"Not quite - correct answer: {q.options[q.correct_index]}")
            st.divider()

# --- Summarise my notes ---------------------------------------------------------
elif mode == "Summarise my notes":
    docs = load_all("data")
    st.caption(f"Loaded {len(docs)} document(s) from data/")
    map_reduce = st.checkbox("Use map-reduce summarisation")
    if st.button("Summarise", type="primary"):
        with st.spinner("Summarising..."):
            out = summarise_chain(docs, mode="map-reduce" if map_reduce else "stuff", provider=provider)
        st.write(out)

# --- Ask my notes (RAG) -----------------------------------------------------------
elif mode == "Ask my notes":
    question = st.text_input("Ask a question about your notes")
    if st.button("Ask", type="primary") and question:
        with st.spinner("Checking knowledge base..."):
            ensure_index()
        with st.spinner("Retrieving & answering..."):
            result = rag_chain(question, provider=provider)
        st.write(result["answer"])
        with st.expander("Sources"):
            for d in result["sources"]:
                st.markdown(
                    f"**{d.metadata.get('source', 'notes')}** "
                    f"(p.{d.metadata.get('page', '?')})"
                )
                st.write(d.page_content[:500] + ("..." if len(d.page_content) > 500 else ""))
