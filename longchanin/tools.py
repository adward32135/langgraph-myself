from langchain_core.tools import StructuredTool


def search_function(query: str):
    return "LangChain"


search = StructuredTool.from_function(
    func=search_function,
    name="Search1",
    description="useful for when you need to answer questions about current events"
)

print(search.name)
print(search.description)
print(search.args)

print(search.invoke("hello"))


