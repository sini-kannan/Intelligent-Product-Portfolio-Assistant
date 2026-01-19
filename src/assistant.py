from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.agents import Tool, initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from src.config import SYSTEM_PROMPT

def draft_email_tool(query):
    """
    Drafts an email based on the query. 
    The query should contain the recipient and the topic.
    This is a dummy implementation that users can expand.
    """
    # In a real app, this might use an LLM or a template
    return f"DRAFT EMAIL:\n\nSubject: Regarding your inquiry\n\n{query}\n\nBest regards,\n[Your Name]"

def get_assistant_agent(vector_store):
    """
    Creates an agent with access to the knowledge base (RAG) and email tool.
    """
    llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")
    
    # RAG Tool
    from langchain.prompts import PromptTemplate
    
    prompt_template = SYSTEM_PROMPT + "\n\nContext:\n{context}\n\nQuestion:\n{question}\nAnswer:"
    PROMPT = PromptTemplate(
        template=prompt_template, input_variables=["context", "question"]
    )
    chain_type_kwargs = {"prompt": PROMPT}

    retriever = vector_store.as_retriever()
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm, 
        chain_type="stuff", 
        retriever=retriever,
        chain_type_kwargs=chain_type_kwargs
    )
    
    tools = [
        Tool(
            name="ProductKnowledgeBase",
            func=qa_chain.run,
            description="Useful for when you need to answer questions about product features, pricing, or specifications. Input should be a fully formed question."
        ),
        Tool(
            name="EmailDrafter",
            func=draft_email_tool,
            description="Useful for when you need to draft an email. Input should be the context and instructions for the email."
        )
    ]
    
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    
    agent = initialize_agent(
        tools, 
        llm, 
        agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION, 
        verbose=True, 
        memory=memory,
        handle_parsing_errors=True
    )
    
    return agent
