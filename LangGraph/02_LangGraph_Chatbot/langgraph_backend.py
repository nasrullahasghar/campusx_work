from dotenv import load_dotenv
from langchain_groq import ChatGroq
from typing import TypedDict , Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph , START ,END

load_dotenv()

class ChatState(TypedDict):

    messages: Annotated[list[BaseMessage],add_messages]

llm = ChatGroq(model="openai/gpt-oss-120b")

def chat_node(state:ChatState):

    # take the user query from state
    messages = state["messages"]
    # send to llm
    responses = llm.invoke(messages)
    # response store state
    return {"messages":[responses]}

checkpointer = MemorySaver()
graph = StateGraph(ChatState)

graph.add_node("chat_node",chat_node)

graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)

chatbot = graph.compile(checkpointer=checkpointer)




