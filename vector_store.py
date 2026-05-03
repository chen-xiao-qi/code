from langchain_chroma import Chroma
import config as cf
class VectorStoreService(object):
    def __init__(self,embedding):
         """
        :param embedding: 嵌入模型的传入
        """
         self.embedding=embedding
         self.vector_store=Chroma(
              collection_name=cf.collection_name,
              embedding_function=embedding,
              persist_directory=cf.persist_directory
         )#加载向量数据库保证从这里面开始检索 
    def getRetrive(self):
         return self.vector_store.as_retriever(search_kwargs={"k":cf.similarity_threshold})#返回一个检索器，相当于将数据库进行封装
if __name__=="__main__":
     from langchain_community.embeddings import DashScopeEmbeddings
     retrive=VectorStoreService(DashScopeEmbeddings()).getRetrive()
     print(retrive.invoke("我的体重180斤，尺码推荐"))
         
    