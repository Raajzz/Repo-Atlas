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
    # github_repo_url = input("Enter GitHub repository URL: ")
    # download_github_repository(github_repo_url)
    main_code_list = populate_main_dict("input")   
    print(json.dumps(main_code_list, indent=4))
    main_code_list = generate_code_desc(main_code_list)
    combined_desc = generate_combined_desc(main_code_list)
    return main_code_list, combined_desc
    
def demonstrate_output(main_code_list, combined_desc):
    print("Codes and their description:\n\n")
    for each_file in main_code_list:
        for each_dict in each_file:
            print("File Name: " + each_dict["file_name"])
            print("File Path: " + each_dict["file_route"])
            print("Function Name: " + each_dict["function_name"])
            print("Function Description: " + each_dict["function_code_desc"])
            print("\n")
    print(combined_desc)

def main():
    
    # main_code_list = []
    # combined_desc = None 
    # main_code_list, combined_desc = get_code_descriptions()
    
    # print("\n")
    # demonstrate_output(main_code_list, combined_desc)
    
    # vdb_list = []
    # for each_file in main_code_list:
    #     for dict in each_file:
    #         temp_dict = {
    #             "file_route": dict["file_route"],
    #             "function_name": dict["function_name"],
    #             "function_code_desc": dict["function_code_desc"]
    #         }
    #         vdb_list.append(temp_dict)
    
    # print(vdb_list)
    client = weaviate.Client(
    url=os.environ["WEAVIATE_DB_URL"],
    auth_client_secret=weaviate.AuthApiKey(api_key=os.environ["WEAVIATE_API_KEY"]),
    additional_headers={
        "X-OpenAI-Api-Key": os.environ["OPENAI_API_KEY"]
        }
    )
    vdb_list = [{'file_route': 'input\\py_requests_v3\\main.py', 'function_name': 'main', 'function_code_desc': 'The given code defines a main function that calls on a url variable containing a specific web address. It then uses the PyRequests library to make a GET request to the specified URL and assigns the response to a variable called response. Finally, it prints out the response, which is likely in JSON format. This code can be used to retrieve data from the specified URL and perform further actions on it, such as parsing or manipulating the data. It is a concise and efficient way to make HTTP requests and handle their responses in a Python program.'}, {'file_route': 'input\\py_requests_v3\\main.py', 'function_name': 'get_json_data', 'function_code_desc': 'This code is a function that takes in a URL and uses the "requests" library to send a GET request to that URL. It then checks the response for any errors using the "raise_for_status" function and if there are none, it converts the response into a JSON format and returns it. If there are any errors, it prints an error message. This code is useful for fetching data from a remote server in a JSON format and handling any potential errors that may occur during the process. It also utilizes exception handling to catch and handle errors in a more organized and controlled manner.'}, {'file_route': 'input\\py_requests_v3\\main.py', 'function_name': 'post_json_data', 'function_code_desc': 'The given code is a function that takes in a URL and data in JSON format as parameters. It uses the requests library to make a POST request to the specified URL with the given data. It then checks the response for any errors and if there are none, it converts the response into a JSON format and prints it. If an error occurs during the request, it will print a message stating the error. This code is useful for sending data to a server or API using a POST request and handling any potential errors that may occur.'}]
    # create_weaviate_class(client, "code_desc_new_5")
    # add_data(client, vdb_list)
    response = query_single_record(client)
    print(json.dumps(response, indent=4))

if __name__ == "__main__":
    main()