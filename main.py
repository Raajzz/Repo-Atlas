import json
from code_desc_generation import download_github_repository, populate_main_dict, generate_code_desc, generate_combined_desc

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
    
    main_code_list = []
    combined_desc = None 
    main_code_list, combined_desc = get_code_descriptions()
    
    print(json.dumps(main_code_list, indent=4))

# def json_stuff():
#     main_code_list = []
#     with open("./input_to_vdb.json", "r") as json_file:
#         main_code_list = json.loads(json_file)
#     return main_code_list

# def main():
#     main_code_list = json_stuff()
#     vdb_list = []
#     for dict in main_code_list:
#         temp_dict = {
#             "file_route": dict["file_route"],
#             "file_code_desc": dict["file_code_desc"]
#         }
#         vdb_list.append(temp_dict)

if __name__ == "__main__":
    main()