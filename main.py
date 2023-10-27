import os
import subprocess
import codecs
from dotenv import load_dotenv

from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

load_dotenv()

API_KEY = os.environ["OPENAI_API_KEY"]
llm = OpenAI(openai_api_key = API_KEY)


def download_github_repository(repo_url):
    # Check if 'output' folder exists; if not, create it
    input_folder = "input"
    if not os.path.exists(input_folder):
        os.makedirs(input_folder)

    # Extract the repository name from the GitHub URL
    repo_name = repo_url.split("/")[-1].replace(".git", "")

    # Define the path where the repository will be cloned
    repo_path = os.path.join(input_folder, repo_name)

    try:
        # Clone the GitHub repository using the git command
        subprocess.run(["git", "clone", repo_url, repo_path], check=True)
        print(f"Repository '{repo_name}' downloaded successfully to '{repo_path}'")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


def populate_main_dict(directory_path):
    file_list = []

    for root, _, files in os.walk(directory_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                with codecs.open(file_path, "r", "utf-8") as file_content:
                    code = file_content.read()
                file_name = os.path.basename(file_path)
                file_dict = {
                    "file_name": file_name,
                    "file_route": file_path,
                    "file_code": code,
                    "file_code_desc": ""
                }
                file_list.append(file_dict)
    return file_list


def generate_code_desc(main_code_list):
    template = """Describe given code in 100 words\n\n{code}"""
    prompt = PromptTemplate(
        input_variables = ["code"],
        template = template
    )
    for each_dict in main_code_list:
        file_code = each_dict["file_code"]
        final_prompt = prompt.format(code = file_code)
        output = llm(final_prompt)
        each_dict["file_code_desc"] = output.strip()
    return main_code_list


def generate_combined_desc(main_code_list):
    template = """Given the below code location and code description, generate a comprehensive summary on how the different files are linked and the project functions in 100 words\n\n{template_string}"""
    template_string = ""
    for each_dict in main_code_list:
        template_string += "File name: " + each_dict["file_name"] + "\nFile Code:\n" + each_dict["file_code"] + "\n\n\n"
    template_string = template_string.strip()
    prompt = PromptTemplate(
        input_variables = ["template_string"],
        template = template
    )
    final_prompt = prompt.format(template_string = template_string)
    output_combined_desc = llm(final_prompt)
    return output_combined_desc.strip()


def main():
    main_code_list = []
    github_repo_url = input("Enter GitHub repository URL: ")
    download_github_repository(github_repo_url)
    main_code_list = populate_main_dict("input")
    main_code_list = generate_code_desc(main_code_list)
    combined_desc = generate_combined_desc(main_code_list)
    print("Codes and their description:\n\n")
    for each_dict in main_code_list:
        print("File Name: " + each_dict["file_name"])
        print("File Path: " + each_dict["file_route"])
        print("File Description: " + each_dict["file_code_desc"])
        print("\n")
    print("\nCombined Description:\n")
    print(combined_desc)


if __name__ == "__main__":
    main()