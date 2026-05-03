from langchain_community.llms.tongyi import Tongyi
from langchain_chroma import Chroma
import config as cf
from vector_store import VectorStoreService
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from langchain_core.prompts import PromptTemplate,MessagesPlaceholder,ChatPromptTemplate
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from file_meomery import get_history
def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)

    return prompt
class RagService(object):
    def __init__(self):
        self.model=Tongyi()
        self.vector_service=VectorStoreService(DashScopeEmbeddings())
        self.prompt_template=ChatPromptTemplate.from_messages([
            ("system","根据我提供的参考资料为主,简介回答问题，参考资料为{context}"),
            ("system","并且我提供了对话历史,如下"),
            MessagesPlaceholder("history"),
            ("user","这是我的问题：{input},请回答")
        ])
        self.chain=self.get_chain()
    def get_chain(self):
        #先拿到向量数据库检索器
        retrival=self.vector_service.getRetrive()
        def get_document(docs:list[Document]):
            if not docs:
                return "无参考资料"
            else:
                format_str=""
                for doc in docs:
                    format_str+=f"文档片段：{doc.page_content}\n,文档元数据：{doc.metadata}\n\n"
                return format_str
        def get_value(value):
            return value['input']
        def get_dict(value):
            new_value={}
            new_value['input']=value['input']['input']
            new_value["context"] = value["context"]
            new_value["history"] = value["input"]["history"]
            return new_value
        chain=({"input":RunnablePassthrough(),
                "context":RunnableLambda(get_value)|retrival|get_document
                }|RunnableLambda(get_dict)|self.prompt_template)|print_prompt|self.model|StrOutputParser()
        chat_chain=RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history"        
        )
        return chat_chain
if __name__=="__main__":
    session_config={
         "configurable": {
            "session_id": "user_001",
        }
    }
    res=RagService().chain.invoke({'input':'体重180斤，如何推荐'},session_config)
    print(res)
