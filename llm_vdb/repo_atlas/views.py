from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from repo_atlas.flows.desc_generation_driver_flow import DescGenerationDriverFlow
from repo_atlas.flows.vector_database_flow import VectorDatabaseFlow
from repo_atlas.flows.vector_database_query_flow import VectorDatabaseQueryFlow
from repo_atlas.utils import demonstrate_output, uuid_string

import logging

# Get a logger instance
logger = logging.getLogger('my_app_name')

class CreateVectorDatabase(APIView):
    
    def __init__(self):
        self.main_code_list = None
        self.combined_desc = None
        self.class_name = None
        
    def post(self, request):
        try:
            logger.info(request.data.get("github_url"))
            self.main_code_list, self.combined_desc = DescGenerationDriverFlow().desc_generation_driver(request.data.get("github_url"))
            demonstrate_output(self.main_code_list, self.combined_desc)
            self.class_name = uuid_string()
            vector_db = VectorDatabaseFlow(self.class_name)
            vector_db.create_vdb_list(self.main_code_list)
            vector_db.create_weaviate_class()
            vector_db.add_data()
            return Response(
                {
                    "success": True,
                    "message": "Vector database created successfully.",
                    "vector_database_class_name": self.class_name
                },
                status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {
                    "error": "Error occurred while creating the vector database",
                    "error_data": str(e)
                },
                status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class QueryVectorDatabase(APIView):
    
    def __init__(self):
        self.query_text = None
        self.vector_db_query = None

    def post(self, request):
        if self.vector_db_query is None or request.data.get("new_vector_db"):
            self.vector_db_query = VectorDatabaseQueryFlow(request.data.get("class_name"))
        
        try:
            query_type = request.data.get("query_type")
            self.query_text = request.data.get("query_text")
            result = None
            if(query_type == "all"):
                result = self.vector_db_query.query_all_records()
            else:
                result = self.vector_db_query.query_single_record(self.query_text)
            return Response(
                {
                    "success": True,
                    "message": "Successfully queried the vector database",
                    "result": result
                },
                status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Error occurred while querying the vector database",
                    "error": str(e)
                },
                status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            
    