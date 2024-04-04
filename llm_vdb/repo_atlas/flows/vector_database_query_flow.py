from django.conf import settings
import weaviate

class VectorDatabaseQueryFlow:
    def __init__(self, class_name):
        self.client = weaviate.Client(
            url=settings.WEAVIATE_DB_URL,
            auth_client_secret=weaviate.AuthApiKey(api_key=settings.WEAVIATE_API_KEY),
            additional_headers={
                "X-OpenAI-Api-Key": settings.OPENAI_API_KEY
                }
            )
        self.class_name = class_name
    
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