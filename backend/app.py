import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])



llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")


class ChatData(BaseModel):
    url: str
    question: str

@app.post("/ask")
async def ask_ai(data: ChatData):
    try:
        
        loader = WebBaseLoader(data.url)

        loader.requests_kwargs = {'headers': {'User-Agent': 'Mozilla/5.0'}} 
        
        docs = loader.load()
        full_text = "\n".join([doc.page_content for doc in docs])

        

        template = """You are an expert assistant. Use ONLY the following context to answer the question. 
        If the answer is not in the context, say "Context not present in the page ."
        
        Context: {context}
        
        Question: {question}
        
        Answer:"""
        
        prompt = ChatPromptTemplate.from_template(template)
        chain = prompt | llm | StrOutputParser()

        answer = chain.invoke({"context": full_text, "question": data.question})
        return {"answer": answer}

    except Exception as e:

        return {"answer": f"Oops! Error: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)