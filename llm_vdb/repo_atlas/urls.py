from django.urls import path
from repo_atlas.views import CreateVectorDatabase, QueryVectorDatabase

urlpatterns = [
    path('create/', CreateVectorDatabase.as_view(), name="create_vector_database"),
    path('query/', QueryVectorDatabase.as_view(), name="query_vector_database")
]

