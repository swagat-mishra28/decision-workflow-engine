from pydantic import BaseModel


class ApplicationRequest(BaseModel):

    request_id: str
    applicant_name: str
    credit_score: int
    income: float
    loan_amount: float