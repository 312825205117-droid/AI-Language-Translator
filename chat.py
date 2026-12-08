import streamlit as st

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓"
)

st.markdown("""
<style>
.stApp {
    background-color: #FFF0F5;
}
h1 {
    color: #D63384;
    text-align: center;
}
.stButton button {
    background-color: #E75480;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🎓 College FAQ Chatbot")
st.write("Welcome! Ask me anything about our college.")

# College FAQ database
faq = {
    "admission": "Admissions are open for eligible students. Contact the college office for details.",
    "courses": "Our college offers courses in IT, Computer Science, Commerce and other departments.",
    "fees": "For fee details, please contact the college administration office.",
    "library": "The college library is open on working days.",
    "timing": "College working hours are generally from 9 AM to 4 PM.",
    "holidays": "Holiday details will be announced by the college administration.",
    "placement": "The placement cell provides career guidance and placement support.",
    "contact": "Please contact the college office for official information."
}

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask your question here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    question = user_input.lower()

    answer = "Sorry, I don't know that answer. Please contact your college office."

    for keyword, response in faq.items():
        if keyword in question:
            answer = response
            break

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.markdown("---")
st.caption("College FAQ Chatbot | Developed using Python and Streamlit")