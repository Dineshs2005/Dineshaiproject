from transformers import pipeline
from langgraph.graph import StateGraph, END
from typing import TypedDict
from memory_store import LongTermMemory


class AgentState(TypedDict):
    question: str
    context: str
    answer: str


pipe = pipeline(
    task="text-generation",
    model="gpt2",
    max_new_tokens=120,
    temperature=0.3,
    do_sample=True
)

memory = LongTermMemory()


def retrieve(state: AgentState):
    context = memory.search(state["question"])
    return {"context": context}


def generate(state: AgentState):

    prompt = f"""
You are an AI Smart Health Support Assistant.

Use the given context to provide basic health advice.
Do not give dangerous medical advice.
Suggest consulting a doctor if needed.

Context:
{state['context']}

User Symptoms:
{state['question']}

Health Advice:
"""

    result = pipe(prompt)

    full_output = result[0]["generated_text"]

    answer = full_output.split("Health Advice:")[-1].strip()

    return {"answer": answer}


def build_graph():

    builder = StateGraph(AgentState)

    builder.add_node("retrieve", retrieve)
    builder.add_node("generate", generate)

    builder.set_entry_point("retrieve")

    builder.add_edge("retrieve", "generate")
    builder.add_edge("generate", END)

    graph = builder.compile()

    return graph
