
from config import llm
from schemas import ExpenseAnalysis
from guardrails import validate_input, validate_output
from cache import get_cached_result, set_cached_result
from langfuse_config import langfuse_handler

structured_llm = llm.with_structured_output(ExpenseAnalysis)


def categorize_expense(expense_description: str):

    # 1. Input guardrail
    expense_description = validate_input(expense_description)

    # 2. Check Redis cache BEFORE calling Gemini
    cached_result = get_cached_result(expense_description)

    if cached_result is not None:
        print("Cache HIT")
        return cached_result

    print("Cache MISS")

    # 3. Call Gemini only if cache is empty
    prompt = f"""
    You are an intelligent expense categorization assistant.

    Analyze the following expense description.

    Rules:
    1. Choose only from the allowed expense categories.
    2. Classify as Essential, Non-Essential, or Unclear.
    3. Never invent missing information.
    4. If the description does not identify the expense clearly,
    choose Other and Unclear.
    5. Words like "bill", "payment", or "spent money" alone
    are insufficient to identify a category.
    6. Do not assume a bill is a utility bill unless electricity,
    water, internet, or another utility is explicitly mentioned.
    7. Provide a short explanation.

    Expense: {expense_description}
    """

    result = structured_llm.invoke(
        prompt,
        config={
            "callbacks": [langfuse_handler]
        }
    )

    # 4. Output guardrail
    validated_result = validate_output(result.model_dump())

    # 5. Save result in Redis
    set_cached_result(expense_description, validated_result)

    return validated_result
