# ❌ 旧的导入方式（会报警告）
# from langchain.memory import ChatMessageHistory

# ✅ 新的导入方式
from langchain_community.chat_message_histories import ChatMessageHistory
import os
import dotenv
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 创建大模型实例
llm = ChatOpenAI(model="gpt-4o-mini")
history = ChatMessageHistory()

history.add_ai_message("我是一个无所不能的小智")
history.add_user_message("你好，我叫小明，请介绍一下你自己")
history.add_user_message("我是谁呢？")

# reponse=llm.invoke(history.messages)
# print(reponse)

from langchain.memory import ConversationBufferMemory

# 2.实例化ConversationBufferMemory对象
memory = ConversationBufferMemory(return_messages=True)
# 3.保存消息到内存中
# memory.save_context(inputs = {"input": "你好，我是人类"}, outputs = {"output": "你好，我是AI助手"})
# memory.save_context(inputs = {"input": "很开心认识你"}, outputs = {"output": "我也是"})
#
# # 4.读取内存中消息（返回消息内容的纯文本）
# print(memory.load_memory_variables({}))





# 3.保存消息到内存中
memory.save_context({"input": "hi"}, {"output": "whats up"})

print("---")
# 4.读取内存中消息（返回消息）
# print(memory.load_memory_variables({}))

# 5.读取内存中消息( 访问原始消息列表)
print(memory.load_memory_variables({"input": "hi"}))

print(memory.chat_memory.messages)
