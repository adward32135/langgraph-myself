# 1.导入相关包
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
import os
import dotenv

# 2.定义搜索化工具
# ① 设置 TAVILY_API 密钥
os.environ["TAVILY_API_KEY"] = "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"  # 需要替换为你的 Tavily API 密钥

# ② 定义搜索工具
search = TavilySearchResults(max_results=1)


# 3.自定义提示词模版
prompt = ChatPromptTemplate.from_messages([
        ("system","您是一位乐于助人的助手，请务必使用 tavily_search_results_json 工具来获取信息。"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
])
dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 4.定义LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
)

# 5.创建Agent对象
agent = create_tool_calling_agent(
    llm = llm,
    tools = [search],
    prompt = prompt
)


# 6.创建AgentExecutor执行器
agent_executor = AgentExecutor(agent=agent, tools=[search], verbose=True)

# 7.测试
agent_executor.invoke({"input": "今天北京的天气怎么样？?"})