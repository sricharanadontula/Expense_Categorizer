
import pytest
from guardrails import validate_input
from schemas import ExpenseAnalysis


# Test valid expense descriptions
@pytest.mark.parametrize("description", [
    "Paid monthly electricity bill",
    "Bought groceries from supermarket",
    "Paid college tuition fees",
    "Booked a flight ticket",
    "Purchased movie tickets"
])
def test_valid_input(description):
    assert validate_input(description) == description


# Test empty input
def test_empty_input():
    with pytest.raises(ValueError):
        validate_input("")


# Test whitespace input
def test_whitespace_input():
    with pytest.raises(ValueError):
        validate_input("   ")


# Test input exceeding 500 characters
def test_long_input():
    with pytest.raises(ValueError):
        validate_input("a" * 501)


# Test valid structured output
def test_valid_output():
    result = ExpenseAnalysis(
        expense_category="Utilities",
        expense_type="Essential",
        confidence_note="Electricity is a household utility."
    )
    assert result.expense_category == "Utilities"
    assert result.expense_type == "Essential"


# Test invalid category
def test_invalid_category():
    with pytest.raises(ValueError):
        ExpenseAnalysis(
            expense_category="Electronics",
            expense_type="Essential",
            confidence_note="Invalid category."
        )


# Test invalid expense type
def test_invalid_expense_type():
    with pytest.raises(ValueError):
        ExpenseAnalysis(
            expense_category="Shopping",
            expense_type="Necessary",
            confidence_note="Invalid expense type."
        )


from expense_engine import categorize_expense


# Evaluation dataset: input and expected output

EVALUATION_DATASET = [
    # Food & Groceries
    {"description": "Bought vegetables and groceries", "expected_category": "Food & Groceries", "expected_type": "Essential"},
    {"description": "Purchased monthly groceries from supermarket", "expected_category": "Food & Groceries", "expected_type": "Essential"},

    # Transportation
    {"description": "Paid monthly bus pass", "expected_category": "Transportation", "expected_type": "Essential"},
    {"description": "Paid taxi fare to office", "expected_category": "Transportation", "expected_type": "Essential"},

    # Utilities
    {"description": "Paid monthly electricity bill", "expected_category": "Utilities", "expected_type": "Essential"},
    {"description": "Paid monthly internet bill", "expected_category": "Utilities", "expected_type": "Essential"},

    # Healthcare
    {"description": "Purchased prescribed medicines", "expected_category": "Healthcare", "expected_type": "Essential"},
    {"description": "Paid hospital consultation fees", "expected_category": "Healthcare", "expected_type": "Essential"},

    # Education
    {"description": "Paid university tuition fees", "expected_category": "Education", "expected_type": "Essential"},
    {"description": "Purchased textbooks for college", "expected_category": "Education", "expected_type": "Essential"},

    # Entertainment
    {"description": "Purchased movie tickets", "expected_category": "Entertainment", "expected_type": "Non-Essential"},
    {"description": "Paid for a music streaming subscription", "expected_category": "Entertainment", "expected_type": "Non-Essential"},

    # Shopping
    {"description": "Bought a luxury designer handbag", "expected_category": "Shopping", "expected_type": "Non-Essential"},
    {"description": "Purchased a new pair of sunglasses", "expected_category": "Shopping", "expected_type": "Non-Essential"},

    # Housing
    {"description": "Paid monthly apartment rent", "expected_category": "Housing", "expected_type": "Essential"},
    {"description": "Paid house maintenance charges", "expected_category": "Housing", "expected_type": "Essential"},

    # Travel
    {"description": "Booked flight tickets for vacation", "expected_category": "Travel", "expected_type": "Non-Essential"},
    {"description": "Paid hotel charges during holiday", "expected_category": "Travel", "expected_type": "Non-Essential"},

    # Personal Care
    {"description": "Paid for a haircut at a salon", "expected_category": "Personal Care", "expected_type": "Essential"},
    {"description": "Purchased skincare products", "expected_category": "Personal Care", "expected_type": "Essential"},

    # Other
    {"description": "Paid a government document processing fee", "expected_category": "Other", "expected_type": "Essential"},
    {"description": "Paid an unspecified service charge", "expected_category": "Other", "expected_type": "Unclear"},

    # Ambiguous descriptions
    {"description": "Paid bill", "expected_category": "Other", "expected_type": "Unclear"},
    {"description": "Spent some money", "expected_category": "Other", "expected_type": "Unclear"},
    {"description": "Made a payment", "expected_category": "Other", "expected_type": "Unclear"}
]



def run_llm_evaluation():
    category_correct = 0
    type_correct = 0
    fully_correct = 0

    print("\n===== EXPENSE CATEGORIZER EVALUATION =====")

    for item in EVALUATION_DATASET:
        result = categorize_expense(item["description"])

        category_match = (
            result["expense_category"] == item["expected_category"]
        )

        type_match = (
            result["expense_type"] == item["expected_type"]
        )

        if category_match:
            category_correct += 1

        if type_match:
            type_correct += 1

        if category_match and type_match:
            fully_correct += 1

        print("\nExpense:", item["description"])
        print("Expected:", item["expected_category"], "/", item["expected_type"])
        print("Predicted:", result["expense_category"], "/", result["expense_type"])
        print("Correct:", category_match and type_match)

    total = len(EVALUATION_DATASET)

    print("\n===== EVALUATION RESULTS =====")
    print(f"Category Accuracy: {category_correct / total * 100:.2f}%")
    print(f"Type Accuracy: {type_correct / total * 100:.2f}%")
    print(f"Overall Accuracy: {fully_correct / total * 100:.2f}%")


if __name__ == "__main__":
    run_llm_evaluation()
