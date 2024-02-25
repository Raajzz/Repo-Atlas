import weaviate
from dotenv import load_dotenv
import json

load_dotenv()

def add_data(client, data):
    client.batch.configure(batch_size = 100)
    with client.batch as batch:
        for file_data in data:
            properties = {
                "file_route": file_data["file_route"],
                "function_name": file_data["function_name"],
                "function_code_desc": file_data["function_code_desc"]
            }
            batch.add_data_object(
                data_object = properties,
                class_name = "code_desc_new_5"
            )

def create_weaviate_class(client, class_name):

    # Creating schema for weaviate database
    class_obj = {
        "class": class_name,
        "vectorizer": "text2vec-openai",
        "moduleConfig": {
            "text2vec-openai": {},
            "generative-openai": {}
        }
    }
    
    #creating a new class
    try:
        client.schema.create_class(class_obj)
    except weaviate.UnexpectedStatusCodeException as e:
        print(e)

def query_all_records(client):
    response = (
        client.query
        .get("code_desc_new_5", ["file_route", "function_name", "function_code_desc"])
        .do()
    )
    return response

def query_single_record(client):
    query_text = input("Enter the query text: ")

    response = (
        client.query
        .get("code_desc_new_5", ["file_route", "function_name", "function_code_desc"])
        .with_near_text({"concepts": query_text})
        .with_limit(1)
        .do()
    )
    
    return response