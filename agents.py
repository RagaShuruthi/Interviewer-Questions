from langchain_ollama import OllamaLLM
from prompts import INTERVIEWER_PROMPT, EVALUATOR_PROMPT

llm = OllamaLLM(model="llama3.2:latest")

def generate_question(role, difficulty):
    prompt = INTERVIEWER_PROMPT.format(
        role=role,
        difficulty=difficulty
    )
    return llm.invoke(prompt)

def evaluate_answer(role, question, answer):
    prompt = EVALUATOR_PROMPT.format(
        role=role,
        question=question,
        answer=answer
    )
    return llm.invoke(prompt)