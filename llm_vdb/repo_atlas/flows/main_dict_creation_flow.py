import os
import subprocess
import codecs
import ast

class MainDictCreationFlow:
    def __init__(self, github_url):
        pass
    
    def download_github_repository(self, github_url):
        # Check if 'output' folder exists; if not, create it
        input_folder = "input"
        if not os.path.exists(input_folder):
            os.makedirs(input_folder)

        # Extract the repository name from the GitHub URL
        repo_name = github_url.split("/")[-1].replace(".git", "")

        # Define the path where the repository will be cloned
        repo_path = os.path.join(input_folder, repo_name)

        try:
            # Clone the GitHub repository using the git command
            subprocess.run(["rm", "-rf", "./input/*"])
            subprocess.run(["git", "clone", github_url, repo_path], check=True)
            subprocess.run(["rm", "-rf", "./input/*/README.md"])
            print(f"Repository '{repo_name}' downloaded successfully to '{repo_path}'")
        except subprocess.CalledProcessError as e:
            print(f"Error: {e}")
            raise e
        except Exception as e:
            print(f"An error occurred: {e}")
            raise e

    def extract_functions(self, code, file_name, file_path):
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


    def populate_main_dict(self, directory_path):
        file_list = []

        for root, _, files in os.walk(directory_path):
            for file in files:
                if file.endswith(".py"):
                    file_path = os.path.join(root, file)
                    with codecs.open(file_path, "r", "utf-8") as file_content:
                        code = file_content.read()
                    
                    file_name = os.path.basename(file_path)
                    file_list.append(self.extract_functions(code, file_name, file_path))
        return file_list