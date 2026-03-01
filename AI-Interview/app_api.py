from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import JSONResponse

from chains import (
    question_chain,
    approach_chain,
    test_chain,
    debug_chain,
    optimization_chain,
    evaluation_chain,
)

app = FastAPI(title="AI-Interview DSA API")


class QuestionRequest(BaseModel):
    topic: str
    difficulty: str


class ApproachRequest(BaseModel):
    question: str


class TestRequest(BaseModel):
    question: str
    answer: str
    language: str


class DebugRequest(BaseModel):
    failed_tests: list


class EvaluateRequest(BaseModel):
    question: str
    answer: str
    language: str


@app.get("/")
def home():
    return {"status": "ok", "service": "AI-Interview DSA API"}


@app.post("/dsa/question")
def generate_question(req: QuestionRequest):
    q = question_chain.invoke({"topic": req.topic, "difficulty": req.difficulty})
    return {"question": q}


@app.post("/dsa/approach")
def get_approach(req: ApproachRequest):
    resp = approach_chain.invoke({"question": req.question})
    return {"approach": resp}


@app.post("/dsa/test")
def run_tests(req: TestRequest):
    resp = test_chain.invoke({"question": req.question, "answer": req.answer, "language": req.language})
    # test_chain uses a JSON parser so resp should be a dict-like object
    return JSONResponse(content=resp)


@app.post("/dsa/debug")
def debug(req: DebugRequest):
    resp = debug_chain.invoke({"failed_tests": req.failed_tests})
    return {"debug": resp}


@app.post("/dsa/optimize")
def optimize(req: ApproachRequest):
    resp = optimization_chain.invoke({"question": req.question})
    return {"optimization": resp}


@app.post("/dsa/evaluate")
def evaluate(req: EvaluateRequest):
    resp = evaluation_chain.invoke({"question": req.question, "answer": req.answer, "language": req.language})
    # `resp` is a pydantic model from PydanticOutputParser — convert to dict
    try:
        return resp.dict()
    except Exception:
        return JSONResponse(content=resp)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app_api:app", host="0.0.0.0", port=8600, reload=True)
