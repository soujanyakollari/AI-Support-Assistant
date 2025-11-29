import json
import streamlit as st
from openai import OpenAI

client = OpenAI(api_key="your_key_here")   # <--- ADD THIS

# Load FAQ knowledge base
with open("faqs.json", "r") as f:
    faq_data = json.load(f)

def find_answer(question):
    for key in faq_data:
        if key.lower() in question.lower():
            return faq_data[key]
    return None

st.title("🛠️ AI Support Assistant")
st.write("Ask any support-related question!")

question = st.text_input("Enter your question:")

if st.button("Ask"):
    faq_answer = find_answer(question)

    if faq_answer:
        st.success("📌 Answer from FAQ:")
        st.write(faq_answer)
    else:
        st.info("🤖 No FAQ matched. Generating AI answer...")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful support assistant."},
                {"role": "user", "content": question}
            ]
        )

        st.write(response.choices[0].message.content)
        st.warning("⚠️ This may need human support.")
