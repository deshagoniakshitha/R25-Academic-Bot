
import streamlit as st
import urllib.request
import json
from academic_data import academic_data
from pdf_search import search_pdf

st.set_page_config(
    page_title="R25 Academic Bot",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 R25 Academic Assistant")
st.caption("Your AI-powered college academic companion")

with st.sidebar:
    st.title("R25 Academic Bot")
    st.write("Your academic dashboard")
    page = st.radio(
        "Navigation",
        ["Home", "Subjects", "AI Chatbot", "Notes Generator", "Quiz Generator"]
    )

if page == "Home":
    st.header("Welcome to R25 Academic Bot!")
    st.write("Your one-stop academic assistant.")
    st.info("Ask questions about your R25 curriculum.")

elif page == "Subjects":
    st.header("Your Academic Subjects")

    for semester, details in academic_data.items():
        if semester.startswith("semester"):
            st.subheader(semester.replace("_", " ").title())

            for category, subjects in details.items():
                st.write(category.replace("_", " ").title())

                for code, subject in subjects.items():
                    st.write(f"• {code} - {subject}")

elif page == "AI Chatbot":
    st.header("Ask Your Academic Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your academic question...")

    if question:
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.write(question)

        pdf_context = search_pdf(question)

        prompt = f"""
        You are an R25 Academic Assistant for MLRITM CSM students.

        Use the following information from the official R25 Regulations PDF:
        {pdf_context}

        Additional academic information:
        {json.dumps(academic_data)}

        Student question:
        {question}

        Instructions:
        - Answer using the provided R25 information.
        - Mention page numbers when possible.
        - If the information is not available, clearly say so.
        - Explain in simple language.
        """

        data = {
            "model": "llama3.2:3b",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }

        try:
            req = urllib.request.Request(
                "http://localhost:11434/api/chat",
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )

            response = urllib.request.urlopen(req)
            result = json.loads(response.read().decode("utf-8"))
            answer = result["message"]["content"]

        except Exception as e:
            answer = f"Error connecting to Ollama: {e}"

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.write(answer)

elif page == "Notes Generator":
    st.header("📚 R25 Notes Generator")
    st.write("Generate study notes using your R25 Regulations PDF.")

    topic = st.text_input("Enter subject or topic")

    note_type = st.selectbox(
        "Choose notes format",
        ["Short Notes", "Detailed Notes", "5-Mark Answers", "10-Mark Answers"]
    )

    if st.button("Generate Notes"):
        if topic:
            with st.spinner("Generating your notes..."):
                pdf_context = search_pdf(topic)

                prompt = f"""
                You are an R25 academic notes generator.

                Use this information from the R25 PDF:
                {pdf_context}

                Subject or topic: {topic}
                Format: {note_type}

                Generate clear, well-organized study notes.
                Use headings and bullet points.
                Do not invent information missing from the PDF.
                """

                data = {
                    "model": "llama3.2:3b",
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "stream": False
                }

                try:
                    req = urllib.request.Request(
                        "http://localhost:11434/api/chat",
                        data=json.dumps(data).encode("utf-8"),
                        headers={"Content-Type": "application/json"}
                    )

                    response = urllib.request.urlopen(req)
                    result = json.loads(
                        response.read().decode("utf-8")
                    )

                    st.markdown(result["message"]["content"])

                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter a topic.")

elif page == "Quiz Generator":
    st.header("📝 R25 Quiz Generator")
    st.write("Create practice questions from your R25 syllabus.")

    topic = st.text_input("Enter subject or topic", key="quiz_topic")

    number = st.selectbox(
        "Number of questions",
        [5, 10, 15]
    )

    quiz_type = st.selectbox(
        "Question type",
        ["Multiple Choice Questions", "Short Answer Questions"]
    )

    if st.button("Generate Quiz"):
        if topic:
            with st.spinner("Creating your quiz..."):
                pdf_context = search_pdf(topic)

                prompt = f"""
                You are an R25 academic quiz generator.

                Use this PDF information:
                {pdf_context}

                Topic: {topic}
                Number of questions: {number}
                Question type: {quiz_type}

                Generate questions based on the supplied information.
                For MCQs, provide four options and mark the correct answer
                separately in an answer key at the end.
                For short answers, provide an answer key at the end.
                Do not invent syllabus facts.
                """

                data = {
                    "model": "llama3.2:3b",
                    "messages": [
                        {"role": "user", "content": prompt}
                    ],
                    "stream": False
                }

                try:
                    req = urllib.request.Request(
                        "http://localhost:11434/api/chat",
                        data=json.dumps(data).encode("utf-8"),
                        headers={"Content-Type": "application/json"}
                    )

                    response = urllib.request.urlopen(req)
                    result = json.loads(
                        response.read().decode("utf-8")
                    )

                    st.markdown(result["message"]["content"])

                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter a topic.")


