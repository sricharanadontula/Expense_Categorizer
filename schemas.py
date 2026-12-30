
from pydantic import BaseModel, Field
from typing import Literal


class ExpenseAnalysis(BaseModel):
    expense_category: Literal[
        "Food & Groceries",
        "Transportation",
        "Utilities",
        "Healthcare",
        "Education",
        "Entertainment",
        "Shopping",
        "Housing",
        "Travel",
        "Personal Care",
        "Other"
    ] = Field(description="The category of the expense")

    expense_type: Literal[
        "Essential",
        "Non-Essential",
        "Unclear"
    ] = Field(description="Whether the expense is necessary")

    confidence_note: str = Field(
        description="A short explanation supporting the classification"
    )
