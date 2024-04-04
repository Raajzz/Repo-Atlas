from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate
from django.conf import settings

class DescGenerationUtilsFlow:
    def __init__(self, main_code_list):
        self.main_code_list = main_code_list
        self.llm = OpenAI(openai_api_key= settings.OPENAI_API_KEY)
    
    def generate_code_desc(self):
        template = """Describe given code in 100 words\n\n{code}"""
        prompt = PromptTemplate(
            input_variables = ["code"],
            template = template
        )
        for each_file in self.main_code_list:
            for each_dict in each_file:
                function_code = each_dict["function_code"]
                final_prompt = prompt.format(code = function_code)
                output = self.llm(final_prompt)
                each_dict["function_code_desc"] = output.strip().replace("return None\n\n", "")
        return self.main_code_list

    def generate_combined_desc(self):
        template = """Given the below file name, function name and function description, generate a comprehensive summary on how the different functions and files are linked in 100 words\n\n{template_string}"""
        template_string = ""
        for each_file in self.main_code_list:
            for each_dict in each_file:
                template_string += "File name: " + each_dict["file_name"] + "\nFunction name: " + each_dict["function_name"] + "\nFunction Code:\n" + each_dict["function_code"] + "\n\n\n"
        template_string = template_string.strip()
        prompt = PromptTemplate(
            input_variables = ["template_string"],
            template = template
        )
        final_prompt = prompt.format(template_string = template_string)
        output_combined_desc = self.llm(final_prompt)
        return output_combined_desc.strip()

