# 1.导入相关依赖
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
# 2.定义TextLoader对象，file_path=".txt的位置"
text_loader = TextLoader(file_path=r"E:\Mysql开启日志基本操作文档配置.txt", encoding="utf-8")

# 3.加载
docs = text_loader.load()  #返回List列表(Document对象)

# 4.打印
print(docs)




# 3.定义字符分割器
splitter = CharacterTextSplitter(
    chunk_size=50, # 每块大小
    chunk_overlap=5,# 块与块之间的重复字符数
    #length_function=len,
    separator=""   # 设置为空字符串时，表示禁用分隔符优先
)

# 4.分割文本
texts = splitter.split_documents(docs)

print(texts)
print("-----------****")
#5.打印结果
for i, chunk in enumerate(texts):
    print(f"块 {i + 1}: 长度：{len(chunk.page_content)}")
    print(chunk)
    print("-" * 50)