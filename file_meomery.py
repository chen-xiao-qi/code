import os
import json 
from typing import Sequence
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict
def get_history(session_id):
    return ChatmessageHistory(session_id, "D:\\ML\\RAG\\Project\\chat_history")
class ChatmessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,path):
        self.session_id=session_id
        self.path=path#文件夹路径
        self.file_path=os.path.join(path,session_id)
        os.makedirs(os.path.dirname(self.file_path),exist_ok=True)#判断目录是否存在
    def add_messages(self, messages):
        all_messages=list(self.messages)
        all_messages.extend(messages)
        new_messages = [message_to_dict(message) for message in all_messages]
        with open(self.file_path,'w',encoding='utf-8')as f:
            json.dump(new_messages,f)
    @property       # @property装饰器将messages方法变成成员属性用
    def messages(self) -> list[BaseMessage]:
        # 当前文件内： list[字典]
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                messages_data = json.load(f)    # 返回值就是：list[字典]
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def clear(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)