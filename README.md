# Support Assistant AI Agent

## Overview
This project is an AI Support Agent that answers customer FAQs using a 
hybrid system:
1. Checks internal FAQ knowledge base
2. If no FAQ match → Uses AI model to answer
3. Escalates complex queries

## Features
- FAQ-based instant responses
- AI-generated answers for unknown queries
- Streamlit web interface
- Clean minimal architecture

## Tech Stack
- Python
- Streamlit
- LangChain
- OpenAI GPT (GPT-4o-mini or any allowed model)

## How to Run
pip install -r requirements.txt  
export OPENAI_API_KEY="your_key_here"  
streamlit run app.py  

## Potential Improvements
- Add vector database (Pinecone, Chroma)
- Add user authentication
- Add voice input support
- Add chat history
