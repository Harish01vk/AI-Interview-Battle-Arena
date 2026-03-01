from langchain_core.prompts import ChatPromptTemplate

def get_question_prompt():
    return ChatPromptTemplate.from_template("""
You are a strict DSA interviewer.
Generate one {difficulty} level DSA question from topic: {topic}.
Do NOT give the solution.
""")
def get_approach_prompt():
    return ChatPromptTemplate.from_template("""
You are a strict DSA interviewer.

Problem:
{question}

The candidate has not written code yet.

Ask them:
1. What is your approach?
2. What data structures will you use?
3. What is the time complexity?
4. What is the space complexity?

Do NOT reveal hints or solutions.
Be concise and interview-style.
""")

def get_test_simulation_prompt():
    return ChatPromptTemplate.from_template("""
You are acting as a code execution engine.

Problem:
{question}

Candidate {language} Code:
{answer}

Simulate running this code.

1. Generate 3 test cases including edge cases.
2. For each test:
   - Input
   - Expected Output
   - Predicted Output
   - Pass/Fail

Return STRICT JSON:
{{
  "tests": [
    {{
      "input": "...",
      "expected_output": "...",
      "predicted_output": "...",
      "result": "Pass or Fail"
    }}
  ]
}}
""")
def get_debug_prompt():
    return ChatPromptTemplate.from_template("""
You are a strict interviewer.

The candidate's solution failed these tests:
{failed_tests}

Ask guiding debugging questions without giving the answer.
""")
def get_optimization_prompt():
    return ChatPromptTemplate.from_template("""
You are a senior engineer.

The solution passed all tests.

Ask optimization and variant questions such as:
- Can this be done in O(n)?
- Can space be reduced?
- What if input is streaming?
- What if duplicates exist?
""")

def get_evaluation_prompt():
    return ChatPromptTemplate.from_template("""
You are a Lead Software Engineer evaluating a candidate's {language} solution.

Question:
{question}

Candidate's {language} Code:
{answer}

Evaluate the code specifically for {language} best practices, time/space complexity, and edge cases.

IMPORTANT: Return ONLY a valid JSON object. No preamble, no markdown code blocks.
Required Keys:
- technical_depth (integer 0-10)
- problem_solving (integer 0-10)
- communication_clarity (integer 0-10)
- overall_score (String: e.g., "Excellent", "Good", "Needs Improvement")
- strengths (List of strings)
- weaknesses (List of strings)
- improvement_plan (String)
""")