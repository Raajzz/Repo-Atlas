import os
import subprocess
import codecs
import json
from dotenv import load_dotenv
import ast

from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate

load_dotenv()

API_KEY = os.environ["OPENAI_API_KEY"]
print(API_KEY)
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
        subprocess.run(["rm", "-rf", "./input/*"])
        subprocess.run(["git", "clone", repo_url, repo_path], check=True)
        subprocess.run(["rm", "-rf", "./input/*/README.md"])
        print(f"Repository '{repo_name}' downloaded successfully to '{repo_path}'")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def extract_functions(code, file_name, file_path):
    functions_data = []
    tree = ast.parse(code)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            function_name = node.name
            function_code = ast.unparse(node)

            function_dict = {
                "file_name": file_name,
                "file_route": file_path,
                "function_code": function_code,
                "function_name": function_name,
                "function_code_desc": ""
            }
            functions_data.append(function_dict)

    return functions_data

def populate_main_dict(directory_path):
    file_list = []

    for root, _, files in os.walk(directory_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                with codecs.open(file_path, "r", "utf-8") as file_content:
                    code = file_content.read()
                
                file_name = os.path.basename(file_path)
                file_list.append(extract_functions(code, file_name, file_path))
    return file_list

def generate_code_desc(main_code_list):
    template = """Describe given code in 100 words\n\n{code}"""
    prompt = PromptTemplate(
        input_variables = ["code"],
        template = template
    )
    for each_file in main_code_list:
        for each_dict in each_file:
            function_code = each_dict["function_code"]
            final_prompt = prompt.format(code = function_code)
            output = llm(final_prompt)
            each_dict["function_code_desc"] = output.strip().replace("return None\n\n", "")
    return main_code_list


def generate_combined_desc(main_code_list):
    template = """Given the below file name, function name and function description, generate a comprehensive summary on how the different functions and files are linked in 100 words\n\n{template_string}"""
    template_string = ""
    for each_file in main_code_list:
        for each_dict in each_file:
            template_string += "File name: " + each_dict["file_name"] + "\nFunction name: " + each_dict["function_name"] + "\nFunction Code:\n" + each_dict["function_code"] + "\n\n\n"
    template_string = template_string.strip()
    prompt = PromptTemplate(
        input_variables = ["template_string"],
        template = template
    )
    final_prompt = prompt.format(template_string = template_string)
    output_combined_desc = llm(final_prompt)
    return output_combined_desc.strip()
