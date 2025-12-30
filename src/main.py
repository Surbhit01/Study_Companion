#!/usr/bin/env python
import sys
import warnings
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
from utility import parse_markdown_json
from crew import StudyCompanion

# from Study_Companion.src.utility import parse_markdown_json
# from study_companion.crew import StudyCompanion

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
load_dotenv()

def run():
    """
    Run the crew.
    """
    print("\nWelcome to your Study Companion!\n")
    user_input = "Explain random forest to me in details with examples."

    inputs = {
        'input': user_input,
    }

    try:
        result = StudyCompanion().crew().kickoff(inputs=inputs)
        print("Study material generated successfully!")
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def main():
    """
    Streamlit app to interact with the Study Companion crew. This is same as run function but with a web interface.
    """
    user_input = st.text_input("What would you like to learn:")
    if st.button("Generate Material"):
        if not user_input.strip():
            st.warning("Please enter a topic before generating.")
        else:
            inputs = {
                'input': user_input,
            }
            try:
                result = StudyCompanion().crew().kickoff(inputs=inputs)
                st.success("Study material generated successfully!")
                # print(result.raw)
                result_display = parse_markdown_json(result.raw)
                st.title(f"{result_display['topic']}")
                st.markdown("---")

                # Now display content sections
                for section, text in result_display["content"].items():
                    st.markdown(f"## {section.capitalize()}")
                    st.markdown(text)
            except Exception as e:
                raise Exception(f"An error occurred while running the crew: {e}")

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "Random Forest Algorithm"
    }
    try:
        StudyCompanion().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        StudyCompanion().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        StudyCompanion().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    # run()
    main()