
import gradio as gr
from expense_engine import categorize_expense


def gradio_app(expense_description):

    try:
        result = categorize_expense(expense_description)
        return result

    except ValueError as e:
        return {
            "error": str(e)
        }

    except Exception as e:
        return {
            "error": f"Something went wrong: {str(e)}"
        }


demo = gr.Interface(
    fn=gradio_app,

    inputs=gr.Textbox(
        lines=3,
        placeholder="Example: Paid monthly electricity bill",
        label="Enter Your Expense Description"
    ),

    outputs=gr.JSON(
        label="Expense Categorization Result"
    ),

    title="AI Expense Categorizer",
    
    description=(
        "An intelligent expense categorization system "
        "powered by Generative AI. Enter an expense description "
        "to identify its category and necessity."
    ),

    submit_btn="Categorize Expense",
    clear_btn="Clear"
)


if __name__ == "__main__":
    demo.launch()
