# here we cann add any tools we want to use in our agent. For example, we can add a tool to search the web, or a tool to access a database.

from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import tool
from datetime import datetime

search = DuckDuckGoSearchRun() # creates an instance of the DuckDuckGoSearchRun class, which is a tool that allows the agent to perform web searches using the DuckDuckGo search engine.


# docstring donated by """ <content>  """ is mandatory for the tool to understand what this function does
@tool
def save_to_txt(data:str, filename:str="research_paper.txt")->str: 
    """Saves the research output to a text file. If the file already exists, it appends the new data to the existing content."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") # generates a timestamp in the format YYYYMMDD_HHMMSS to ensure that each saved file has a unique name.
    formatted_text = f"---Research Output ---\nTimestamp: {timestamp}\n\n{data}" # formats the research output with a header and timestamp for better organization and readability.
    with open(filename, "a", encoding="utf-8") as f: # opens the specified file in append mode, allowing new research outputs to be added without overwriting existing content.
        f.write(formatted_text + "\n\n") # writes the formatted research output to the file, followed by two new lines for separation.
    
    return f"data successfully saved in {filename}" # returns a confirmation message indicating that the data has been successfully saved to the specified file.




@tool
def search_tool(query:str)->str:
    """useful for when you need to answer questions about current events. You should ask targeted questions"""
    return search.run(query) # defines a function called search that takes a query as input and returns the result of the DuckDuckGo search. The function is decorated with the @tool decorator, which indicates that it is a tool that can be used by the agent.

api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100) # creates an instance of the WikipediaAPIWrapper class, which is a tool that allows the agent to access information from Wikipedia.
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper) # creates an instance of the WikipediaQueryRun class, passing the api_wrapper as an argument. This tool allows the agent to perform queries on Wikipedia using the API wrapper.