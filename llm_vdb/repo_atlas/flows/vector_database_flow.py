import weaviate
import os
from django.conf import settings
import uuid

class VectorDatabaseFlow:
    def __init__(self):
        self.client = weaviate.Client(
            url=settings.WEAVIATE_DB_URL,
            auth_client_secret=weaviate.AuthApiKey(api_key=settings.WEAVIATE_API_KEY),
            additional_headers={
                "X-OpenAI-Api-Key": settings.OPENAI_API_KEY
                }
            )
        self.class_name

    @staticmethod
    def vdb_list_creation(main_code_list):
        vdb_list = []
        for each_file in main_code_list:
            for dict in each_file:
                temp_dict = {
                    "file_route": dict["file_route"],
                    "function_name": dict["function_name"],
                    "function_code_desc": dict["function_code_desc"]
                }
                vdb_list.append(temp_dict)
        return vdb_list

    def create_weaviate_class(self):
        self.class_name = uuid.uuid4()
        # Creating schema for weaviate database
        class_obj = {
            "class": self.class_name,
            "vectorizer": "text2vec-openai",
            "moduleConfig": {
                "text2vec-openai": {},
                "generative-openai": {}
            }
        }
        
        #creating a new class
        try:
            self.client.schema.create_class(class_obj)
        except weaviate.UnexpectedStatusCodeException as e:
            raise e
        return self.class_name

    def add_data(self, data):
        self.client.batch.configure(batch_size = 100)
        with self.client.batch as batch:
            for file_data in data:
                properties = {
                    "file_route": file_data["file_route"],
                    "function_name": file_data["function_name"],
                    "function_code_desc": file_data["function_code_desc"]
                }
                batch.add_data_object(
                    data_object = properties,
                    class_name = self.class_name
                )
    
    def query_all_records(self):
        response = (
            self.client.query
            .get(self.class_name, ["file_route", "function_name", "function_code_desc"])
            .do()
        )
        return response

    def query_single_record(self, query_text):
        response = (
            self.client.query
            .get(self.class_name, ["file_route", "function_name", "function_code_desc"])
            .with_near_text({"concepts": query_text})
            .with_limit(1)
            .do()
        )
        
        return response

