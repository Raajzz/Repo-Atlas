import weaviate
import os
import json
from dotenv import load_dotenv
from code_desc_generation import download_github_repository, populate_main_dict, generate_code_desc, generate_combined_desc
from code_desc_query import create_weaviate_class, add_data, query_single_record

load_dotenv()

def get_code_descriptions():
    main_code_list = []
    combined_desc = None
    github_repo_url = input("Enter GitHub repository URL: ")
    download_github_repository(github_repo_url)
    main_code_list = populate_main_dict("input")
    main_code_list = generate_code_desc(main_code_list)
    combined_desc = generate_combined_desc(main_code_list)
    return main_code_list, combined_desc

def demonstrate_output(main_code_list, combined_desc):
    print("Codes and their description:\n\n")
    for each_dict in main_code_list:
        print("File Name: " + each_dict["file_name"])
        print("File Path: " + each_dict["file_route"])
        print("File Description: " + each_dict["file_code_desc"])
        print("\n")
    print("\nCombined Description:\n")
    print(combined_desc)

def main():
    
    # main_code_list = []
    # combined_desc = None 
    # main_code_list, combined_desc = get_code_descriptions()
    
    # vdb_list = []
    
    # for dict in main_code_list:
    #     temp_dict = {
    #         "file_route": dict["file_route"],
    #         "file_code_desc": dict["file_code_desc"]
    #     }
    #     vdb_list.append(temp_dict)
    
    client = weaviate.Client(
    url=os.environ["WEAVIATE_DB_URL"],
    auth_client_secret=weaviate.AuthApiKey(api_key=os.environ["WEAVIATE_API_KEY"]),
    additional_headers={
        "X-OpenAI-Api-Key": os.environ["OPENAI_API_KEY"]
        }
    )
    
    # create_weaviate_class(client, "code_desc_new_2")
    # add_data(client, vdb_list)
    response = query_single_record(client)
    print(json.dumps(response, indent=4))

if __name__ == "__main__":
    main()