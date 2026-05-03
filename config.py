md5_text_path="D:\\ML\\RAG\\Project\\data\\md5.txt"
collection_name="RAG"
persist_directory="D:\\ML\\RAG\\Project\\chrom_db"
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_char_number = 1000        # 文本分割的阈值
similarity_threshold = 1            # 检索返回匹配的文档数量
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"
session_config={
         "configurable": {
            "session_id": "user_001",
        }
    }