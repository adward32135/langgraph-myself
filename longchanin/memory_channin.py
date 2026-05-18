# 1. 导入依赖包
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
import os
import dotenv
# 2. 设置 API 密钥
os.environ["TAVILY_API_KEY"] = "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"

# 3. 定义搜索工具
search_tool = TavilySearchResults(max_results=2)
dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 4. 定义LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# 5. 定义记忆组件(以ConversationBufferMemory为例)
memory = ConversationBufferMemory(
    memory_key="chat_history",  #必须是此值，通过initialize_agent()的源码追踪得到
    return_messages=True
)

# 6. 创建 AgentExecutor
agent_executor = initialize_agent(
    tools=[search_tool],
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory, #在AgentExecutor中声明
    verbose=True
)


# 7. 测试对话
# 第一个查询
# query1="北京明天的天气怎么样？"
# result1 = agent_executor.invoke(query1)
# print(f"查询结果: {result1}")
#
# # print("\n=== 继续对话 ===")
# query2="上海呢"
# result2=agent_executor.invoke(query2)
# print(f"分析结果: {result2}")

# 8. 测试对话
# 第一个查询
print("=== 查询昨天的新闻 ===")
result1 = agent_executor.invoke("昨天的新闻头条是什么？")
print(f"查询结果: {result1}")

# 第二个查询（基于上下文）
print("\n=== 用中文总结 ===")
result2 =  agent_executor.invoke("用中文总结一下")
print(f"总结结果: {result2}")

# 可以继续对话
print("\n=== 继续对话 ===")
result3 =  agent_executor.invoke("这些新闻对股市有什么影响？")
print(f"分析结果: {result3}")