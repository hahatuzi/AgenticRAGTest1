import os

from transformers import AutoTokenizer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_community.document_loaders import TextLoader
from tqdm import tqdm
import logging
import os
from pathlib import Path
# 将output目录下的所有文件都进行split

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info(f"开始加载文档...")

# 读取所有文件
output_dir = Path("output")
source_docs = []
# 确保输出路径是否存在
for file in output_dir.glob("*.txt"):
    try:
        loader = TextLoader(str(file), encoding="utf-8")
        docs = loader.load()
        source_docs.extend(docs)
        print(f"已加载文件：{file.name}")
    except Exception as e:
        logger.error(f"文件{file.name}加载出错：{str(e)}")

logger.info(f"共加载文档{len(source_docs)}个")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,  # 分段的最大字符数
    chunk_overlap=20,  # 分段之间允许重叠字符数
    add_start_index=True,
    strip_whitespace=True,
    separators=["\n\n", "\n", "."," ", ""]
)

logger.info(f"开始分割文档...")
docs_processed = []
unique_texts = {}

for doc in tqdm(source_docs):
    new_docs = text_splitter.split_documents([doc])
    for new_doc in new_docs:
        if new_doc.page_content not in unique_texts:
            unique_texts[new_doc.page_content] = True
            docs_processed.append(new_doc)

logger.info(f"已经处理了{len(docs_processed)}个唯一文档块")

logger.info("正在初始化嵌入模型。。。")
embedding_model = HuggingFaceEmbeddings(model_name = "BAAI/bge-small-zh-v1.5")

logger.info("正在创建向量数据库。。。")
vectordb = FAISS.from_documents(documents=docs_processed, embedding=embedding_model)
logger.info("向量数据库创建成功")

vectordb.save_local("vector_db")
logger.info("向量数据库保存成功")


