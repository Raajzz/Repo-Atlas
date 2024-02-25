from rest_framework.views import View
from rest_framework.response import Response
from rest_framework import status
from repo_atlas.flows.desc_generation_driver_flow import DescGenerationDriverFlow
from repo_atlas.utils import demonstrate_output

class CreateVectorDatabase(View):
    def __init__(self):
        self.main_code_list = None
        self.combined_desc = None
        
    def post(self, request):
        try:
            self.main_code_list, self.combined_desc = DescGenerationDriverFlow().desc_generation_driver(request.data.get("github_url"))
            demonstrate_output(self.main_code_list, self.combined_desc)
            
        except Exception as e:
            return Response(
                {
                    "error": "Error occurred while creating the vector database",
                    "error_data": str(e)
                },
                status.HTTP_500_INTERNAL_SERVER_ERROR
            )