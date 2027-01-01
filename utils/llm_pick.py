from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()


def pick_llm(level: str):
    """
    Picks the appropriate LLM based on the level of the question.

    Args:
    level (str): The level of the question, can be "easy", "medium" or "hard".

    Returns:
    str: The name of the LLM to be used.
    
    """
    if level.lower()=="low":
        llm=ChatOpenAI(model_name="gpt-6-luna")
    elif level.lower()=="medium":
        llm=ChatOpenAI(model_name="gpt-6-terra")
    elif level.lower()=="hard":
        llm=ChatOpenAI(model_name="gpt-6-sol")
    else:
        raise ValueError(f"Unsupported level:{level}")
    
    return llm

llm_obj=pick_llm("low")
print(llm_obj.invoke("what is the capital of India"))