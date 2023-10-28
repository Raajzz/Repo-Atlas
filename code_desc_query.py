import weaviate
import os
from dotenv import load_dotenv
import json

load_dotenv()

def add_data(client, data):
    client.batch.configure(batch_size = 100)
    with client.batch as batch:
        for file_data in data:
            properties = {
                "file_route": file_data["file_route"],
                "file_code_desc": file_data["file_code_desc"]
            }
            batch.add_data_object(
                data_object = properties,
                class_name = "code_desc"
            )

def create_weaviate_class(client):

    # Creating schema for weaviate database
    class_obj = {
        "class": "code_desc",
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
    
    data = None
    with open("./input_to_vdb_condensed.json", "r") as json_file:
        data = json.load(json_file)
    add_data(client, data)

def query_all_records(client):
    all_response = (
        client.query
        .get("code_desc", ["file_route", "file_code_desc"])
        .do()
    )
    print(json.dumps(all_response, indent=4))

def query_single_record(client):
    query_text = input("Enter the query text: ")

    response = (
        client.query
        .get("code_desc", ["file_route", "file_code_desc"])
        .with_near_text({"concepts": query_text})
        .with_limit(1)
        .do()
    )
    
    return response

def main():
    # Initializing weaviate client
    client = weaviate.Client(
        url=os.environ["WEAVIATE_DB_URL"],
        auth_client_secret=weaviate.AuthApiKey(api_key=os.environ["WEAVIATE_API_KEY"]),
        additional_headers={
            "X-OpenAI-Api-Key": os.environ["OPENAI_API_KEY"]
        }
    )

    response = query_single_record(client)
    
    print(json.dumps(response, indent=4))

if __name__=="__main__":
    main()