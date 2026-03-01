from langchain_core.output_parsers import (
    StrOutputParser,
    PydanticOutputParser,
    JsonOutputParser
)
from prompts import (
    get_question_prompt,
    get_evaluation_prompt,
    get_approach_prompt,
    get_test_simulation_prompt,
    get_debug_prompt,
    get_optimization_prompt
)
from llm_config import get_model
from schemas import EvaluationSchema

# Initialize model
model = get_model()

# -------------------------
# Question
# -------------------------
question_chain = get_question_prompt() | model | StrOutputParser()

# -------------------------
# Approach
# -------------------------
approach_chain = get_approach_prompt() | model | StrOutputParser()

# -------------------------
# Test Simulation
# -------------------------
test_parser = JsonOutputParser()
test_chain = get_test_simulation_prompt() | model | test_parser

# -------------------------
# Debug
# -------------------------
debug_chain = get_debug_prompt() | model | StrOutputParser()

# -------------------------
# Optimization
# -------------------------
optimization_chain = get_optimization_prompt() | model | StrOutputParser()

# -------------------------
# Final Evaluation
# -------------------------
evaluation_parser = PydanticOutputParser(
    pydantic_object=EvaluationSchema
)
evaluation_chain = get_evaluation_prompt() | model | evaluation_parser