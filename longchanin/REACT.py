# 1.导入相关包
from langchain.agents import AgentExecutor, create_react_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
import os
import dotenv
# 2.定义搜索化工具
tools = [TavilySearchResults(max_results=1,tavily_api_key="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")]

# 3.自定义提示词模版
template = '''Answer the following questions as best you can. You have access to the following tools:
            {tools}

            Use the following format:

            Question: the input question you must answer
            Thought: you should always think about what to do
            Action: the action to take, should be one of [{tool_names}]
            Action Input: the input to the action
            Observation: the result of the action
            ... (this Thought/Action/Action Input/Observation can repeat N times)
            Thought: I now know the final answer
            Final Answer: the final answer to the original input question

            Begin!

            Question: {input}
            Thought:{agent_scratchpad}'''

# template1 = '''
#     请尽可能准确地回答以下问题。您可以使用以下工具：{tools}
#     请使用以下格式：
#     问题：您必须回答的输入问题
#     思考：您应该始终思考要做什么
#     行动：要采取的行动，应为 [{tool_names}] 中的一个
#     行动输入：行动的输入
#     观察：行动的结果
#     ……（此思考/行动/行动输入/观察可重复 N 次）
#     思考：我现在知道最终答案了
#     最终答案：对原始输入问题的最终答案
#     开始！
#     问题：{question}
#     思考：{agent_scratchpad}
# '''

prompt = PromptTemplate.from_template(template)
dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 4.定义LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
)

# 5.创建Agent对象
agent = create_react_agent(llm, tools, prompt)

# 6.创建AgentExecutor执行器
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 7.测试
agent_executor.invoke({"input": "今天北京的天气怎么样？?"})