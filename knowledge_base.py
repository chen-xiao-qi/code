#信息提取与存储
import os
import config as cf
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime
def check_md5(md5_str:str):
     """检查传入的md5字符串是否已经被处理过了
        return False(md5未处理过)  True(已经处理过，已有记录）
    """
    #第一步检测是否有md5.text的文件
     if not os.path.exists(cf.md5_text_path):
          #创建该文件，返回false
          open(cf.md5_text_path,"w",encoding='utf-8').close()
          return False
     else:
          #如果有这个文件就打开这个文件，提取每行的内容与参数比对，提取的内容要去除空格与换行的处理
          for line in open(cf.md5_text_path,'r',encoding='utf-8').readlines():
               line=line.strip()
               if line==md5_str:
                    return True
          return False
#将未识别的字符串保存到txt文件中
def save_md5(md5_str:str):
     with open(cf.md5_text_path,'a',encoding='utf-8')as f:
          f.write(md5_str+'\n')
#将字符串转换成md5字符串
def get_md5str(input:str,encoding='utf-8'):
      # 将字符串转换为bytes字节数组
      str_bytes=input.encode(encoding=encoding)
      #创建md5对象
      md5_obj=hashlib.md5()
      #将字符串赋值给他
      md5_obj.update(str_bytes)
      md5_hex=md5_obj.hexdigest()#转换成16进制
      return md5_hex
#这一步建立一个类将字符串转化成向量
class KnowledgeBaseService(object):
     def __init__(self):
          #向量数据库的初始化
          os.makedirs(cf.persist_directory,exist_ok=True)# 如果文件夹不存在则创建，如果存在则跳过
          self.chroma=Chroma(collection_name=cf.collection_name,embedding_function=DashScopeEmbeddings(),persist_directory=cf.persist_directory)#表名,转向量模型，存放的目录
          #文本分割器
          self.spliter=RecursiveCharacterTextSplitter(
               chunk_size=cf.chunk_size,#分割后的文本段最大长度
               chunk_overlap=cf.chunk_overlap,# 连续文本段之间的字符重叠数量
               separators=cf.separators , # 自然段落划分的符号
                length_function=len
          )
     def upload_str(self,data:str,filename):
           """将传入的字符串，进行向量化，存入向量数据库中"""
           #先将字符串变为md5格式
           md5_hdx=get_md5str(data)
           if check_md5(md5_hdx):
                return "已在向量数据库中"
           else:
                #字符串分割，有一个分割的判断长度
                if len(data)>cf.max_split_char_number:
                     text=self.spliter.split_text(data)#列表形式
                else:
                     text=[data]
               #将字符串存入数据向量库中
                metadata={
                     "filename":filename,
                     "creat_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                     "user":"陈小奇"
                }
                self.chroma.add_texts(texts=text,metadatas=[metadata])
                save_md5(md5_hdx)
                return "成功导入向量数据库中"
"""if __name__=="__main__":
    test=KnowledgeBaseService()
    r=test.upload_str("陈小奇好帅","testfile")
    print(r)  """
    