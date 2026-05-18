from langchain.chains.sql_database.query import create_sql_query_chain
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI


import os
import dotenv
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
# 创建大模型实例
llm = ChatOpenAI(model="gpt-4o-mini")

# 连接 MySQL 数据库
db_user = "root"
db_password = "root"  #根据自己的密码填写
db_host = "10.1.196.22"
db_port = "30025"
db_name = "test_db"

# mysql+pymysql://用户名:密码@ip地址:端口号/数据库名
db = SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}")

print("哪种数据库：", db.dialect)
print("获取数据表：", db.get_usable_table_names())
# 执行查询
res = db.run("SELECT `salary` FROM `employees` WHERE `name` = 'Alice'")
print("查询结果：", res)


chain = create_sql_query_chain(llm=llm, db=db)
response = chain.invoke({"question": "数据表employees中Alice工资是多少"})
# print(response)
# response = chain.invoke({"question": "查询departments表中一共有多少个部门？"})
# print(response)
# response = chain.invoke({"question": "查询last_name叫King的基本情况"})
# print(response)
# # 限制使用的表
# response = chain.invoke({"question": "一共有多少个员工？", "table_names_to_use": ["employees"]})
print(response)




