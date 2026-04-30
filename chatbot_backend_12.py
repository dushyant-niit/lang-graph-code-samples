from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import os
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

llm = ChatOpenAI(
    model="mistral-large-latest",
    temperature=0,
    base_url="https://api.mistral.ai/v1",
    api_key=os.getenv("MISTRAL_API_KEY")
)

class ChatState(TypedDict):

    messages: Annotated[list[BaseMessage], add_messages]


def chat_node(state: ChatState):
    
    # take query from user state
    messages = state['messages']

    # send to llm
    response = llm.invoke(messages)

    # store response back in state
    return {'messages': [response]}


checkpointer = MemorySaver()

graph = StateGraph(ChatState)

# add modes
graph.add_node('chat_node',chat_node)

# add edges
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

chatbot = graph.compile(checkpointer=checkpointer)
