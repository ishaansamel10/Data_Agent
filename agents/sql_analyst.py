import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.llm_pick import pick_llm
from models.schema import AgentSchema

#------------------------------------------------ AI AGENT CODE ----------------------------------------------------------

def curate_ques(state:AgentSchema)->AgentSchema:

    user_question=state.user_question # dot notation cause this is a Pydantic Model

    llm=pick_llm("low")

    response=ll.invoke(f"Enrich or Curate the following question for better understanding: {user_question}")

    state.curated_ques=response
    return state





