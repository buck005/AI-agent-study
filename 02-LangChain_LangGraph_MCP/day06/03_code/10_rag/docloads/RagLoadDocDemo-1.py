# # Docx 完整 RAG 示例：读取 docx + 文本切分 + Redis 向量库
# > 环境：使用`Docx2txtLoader`避开 unstructured 的 numpy、nltk 一堆坑；结合你前面的 Redis‑Stack (26379 端口)、DashScopeEmbeddings。
from langchain_community.document_loaders import Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Redis
from langchain_community.embeddings import DashScopeEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

# 1.加载docx文档
loader = Docx2txtLoader(file_path="assets/alibaba-more.docx")
documents = loader.load()
print(f"原始文档数量：{len(documents)}")

# 2.文本切分 RAG核心
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,          # 每块最大字符
    chunk_overlap=80,        # 块之间重叠，保证上下文连贯
    separators=["\n\n", "\n", "。", "，", " "]
)
split_docs = text_splitter.split_documents(documents)
print(f"切分之后片段数量：{len(split_docs)}")

# 3.初始化embedding（通义embedding）
# embeddings = DashScopeEmbeddings(model="text-embedding-v2")
embeddings = DashScopeEmbeddings(
    model="text-embedding-v3",  # 支持 v1 或 v2
    dashscope_api_key=os.getenv("QWEN_API_KEY")  # 从环境变量读取
)
# 1. 初始化阿里千问 Embedding 模型


# 4.存入Redis向量数据库，端口26379
vector_store = Redis.from_documents(
    documents=split_docs,
    embedding=embeddings,
    redis_url="redis://localhost:26379",
    index_name="docx_rag_index",
)

# 5.构建检索器，k返回top2相关片段
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

# 6.测试检索
query = "文档里面主要讲了什么？"
res_docs = retriever.invoke(query)
print("=" * 80)
print(f"res_docs:{res_docs}")
print("====检索结果====")
for idx, doc in enumerate(res_docs):
    print(f"\n【片段{idx+1}】")
    print(doc.page_content)
    print(f"来源元数据：{doc.metadata}")
