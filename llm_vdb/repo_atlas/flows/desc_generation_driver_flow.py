from rest_framework.views import View
from rest_framework.response import Response
from rest_framework import status
from llm_vdb.repo_atlas.flows.main_dict_creation_flow import MainDictCreationFlow
from llm_vdb.repo_atlas.flows.desc_generation_utils_flow import DescGenerationUtilsFlow
import json

class DescGenerationDriverFlow:
    def __init__(self):
        pass
    
    def desc_generation_driver(self, github_url):
        try:
            MainDictCreationFlow().download_github_repository(github_url)
            main_code_list = MainDictCreationFlow().populate_main_dict("input")
            print(json.dumps(main_code_list))
            desc_gen_utils_obj = DescGenerationUtilsFlow(main_code_list) 
            main_code_list = desc_gen_utils_obj.generate_code_desc()
            combined_desc = desc_gen_utils_obj.generate_combined_desc()
            
            return main_code_list, combined_desc
            
        except Exception as e:
            raise e