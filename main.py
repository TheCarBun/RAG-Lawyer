from read_pdf import extract_text, split_text
from ragdb import init_chroma, add_to_db, query_chroma
from agno.agent import Agent
from agno.models.ollama import Ollama


# -------------------------------
collection = init_chroma()

raw_text = extract_text(
    filepath="contract path.pdf")
doc_list = split_text(raw_text)

add_to_db(collection, doc_list)
# -------------------------------

model = Ollama(id="llama3.2:3b")

# instructions = """You are an experienced corporate lawyer who is well versed with writing and evaluating corporate contracts.
# You are given a contract in form of a PDF that you can access with a tool `query_db` that requires an argument "query".To use query_db(query) tool you need to pass some queries into it and it will search the contract then return matching results.
# **NOTE:** You are able to access only a part of the contract by using query_db tool. You have to perform **multiple queries** in order to know more about the contract.

# Things to check in contract(Separate query for each point):
# - Job Title and Responsibilities
# - Compensation details
# - Work Schedule and Hours
# - Benefits
# - Confidentiality and Intellectual Property
# - Termination Clause
# - Start Date
# - Probationary Period
# - Governing Law
# - etc.

# Make sure you query each points mentioned above before generating a query of your own(which is indicated by ".etc").
# You need to carefully evalute the contract and check every possible mistakes or points that can be added to it.
# Generate queries for using the tool `query_db` to find more details about the contract then evalute each answer a form a highly detailed report of what you can evaluate from the whole contract.

# """

with open("instructions.txt", 'r', encoding='utf-8') as f:
    instructions = f.read()

# -------------------------------


def search_contract(query):
    results = query_chroma(collection, [query])
    return results

# -------------------------------


agent = Agent(
    model=model,
    name="Lawyer Agent",
    instructions=instructions,
    tools=[search_contract],
    show_tool_calls=True,
    markdown=True,
    debug_mode=True
)

agent.print_response(
    "Write a detailed report for the contract provided to you.", stream=True)
