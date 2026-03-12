from fastapi import FastAPI
from models.request_models import ApplicationRequest
from engine.workflow_engine import WorkflowEngine


# create FastAPI app
app = FastAPI(title="Configurable Decision Workflow Engine")

# initialize workflow engine
engine = WorkflowEngine("configs/workflow.json")


@app.get("/")
def home():
    return {"message": "Workflow Decision Engine Running"}


@app.post("/process-request")
def process_request(request: ApplicationRequest):

    request_data = request.dict()

    result = engine.execute(request_data)

    return {
        "request_id": request_data["request_id"],
        "decision_trace": result
    }