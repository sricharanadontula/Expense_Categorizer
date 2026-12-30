
from schemas import ExpenseAnalysis


def validate_input(expense_description: str):

    if not expense_description or not expense_description.strip():
        raise ValueError("Expense description cannot be empty.")

    if len(expense_description) > 500:
        raise ValueError("Expense description cannot exceed 500 characters.")

    return expense_description.strip()


def validate_output(result: dict):

    # Validate AI output against the Pydantic schema
    validated_result = ExpenseAnalysis(**result)

    return validated_result.model_dump()
