
"""
File: prompt_template.py

Description
-----------
Demonstrates reusable prompts using LangChain PromptTemplate.

PromptTemplate allows us to define dynamic placeholders
that can be filled with values at runtime.
"""

from pathlib import Path
import sys

# Add project root to Python module search path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from langchain_core.prompts import PromptTemplate 
from llm_client import get_llm
from utils.helpers import print_separator, print_title

def main() -> None:
    """Demonstrates PromptTemplate."""
    print_title("PromptTemplate")

    llm = get_llm()

    prompt_template = PromptTemplate.from_template(
        """
            You are an expert {profession}.
            Explain the concept of {topic} in simple terms.
            Keep the explanation under {word_limit} words.

        """
    )

    prompt = prompt_template.invoke(
        {
            "profession":"AI Engineer",
            "topic":"AI Engineer",
            "word_limit":100
        }
    )

    print("Formatted Prompt:\n")
    print(prompt.text)

    print_separator()

    # Generate LLM response
    response = llm.invoke(prompt)

    print("LLM Response:\n")
    print(response.content[0]["text"])


if __name__ == "__main__":
    main()