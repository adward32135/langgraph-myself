# 1. 导入依赖包
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_experimental.utilities.python import PythonREPL
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
import os
import dotenv
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import  ChatPromptTemplate
from langchain.agents import AgentExecutor, create_tool_calling_agent

# 2. 定义 AVILY_KEY 密钥
os.environ["TAVILY_API_KEY"] = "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"

# 3. 定义搜索工具
# search = TavilySearchResults(max_results=2)

# search_tool = Tool(
#     name="search_tool",
#     func=search.run,
#     description="用于互联网信息的检索"
#
# )
# tools = [search_tool]
#或者
search = TavilySearchResults(max_results=2)
tools = [search]
dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 4. 定义LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0
)

# 5. 定义提示词模板
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个有用的助手，可以回答问题并使用工具。"),
    ("placeholder", "{chat_history}"),  #  存储多轮对话的历史记录 如果你没有显式传入 chat_history，Agent 会默认将其视为空列表 []
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# 6. 定义记忆组件(以ConversationBufferMemory为例)
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# 7.创建Agent对象
agent = create_tool_calling_agent(llm, tools, prompt)


# 8.创建AgentExecutor执行器对象(通过源码可知，memory参数声明在AgentExecutor父类中)
agent_executor = AgentExecutor(agent=agent,memory=memory ,tools=tools, verbose=True)


# 9. 测试对话
# 第一个查询
result1 =  agent_executor.invoke({"input":"北京的天气是多少"})
print(f"查询结果: {result1}")

# print("\n=== 继续对话 ===")
result2=agent_executor.invoke({"input":"上海呢"})
print(f"分析结果: {result2}")