from rest_framework.views import View
from rest_framework.response import Response
from rest_framework import status

class CreateVectorDatabase(View):
    def post(self, request):
        try:
            github_url = request.data.get("github_url")
            
        except Exception as e:
            return Response(
                {
                    "error": "Error occurred while creating the vector database",
                    "error_data": str(e)
                },
                status.HTTP_500_INTERNAL_SERVER_ERROR
            )