
# Project Description

- Below is the model that encapsulates the necessary information needed regarding a code file.

```json

{
    "file_name": "____.py",
    "file_route": "____/____/____.py",
    "file_code": "...",
    "file_code_desc": "..."
}

```

1. We'll be asking the user for a github url and then we'll be downloading the files present in that url inside a directory called input.
2. We'll read from the input directory and then we'll fill up the `file_code` with the code inside of the file, the `file_name` shall point to the name of the family and finally, the `file_route` shall point to the route of the file itself.
3. After which, we'll iterate through the created list and then we'll give it to chatgpt and then fill the `file_code_desc` which filles in the description of the code.
4. After filling up the `file_code_desc` with chatgpt, we'll have another function that'll combine the three file descriptions and then we try to get a summary of the combined descriptions.

- For demonstrative purposes, provide the input GitHub URL as `https://github.com/Raajzz/py_request_v2`

---

# Integrating with weaviate vector database

- Weaviate vector database will allow us to store the vector embeddings of the below structure

```json
{
    "file_route": "____/____/____.py",
    "file_code_desc": "..."
}
```

- Which inturn would allow us to search and find the necessary `file_route` and `file_code_desc` thereby providing us the position of the file and what the file does.

1. Firstly, we'll extract the `file_route` and `file_code_desc` from the overall `main_code_desc` dictionary.
2. After which, we'll create a `weaviate` client by providing the vector database url, the weaviate api key and the openai api key for performing vector embeddings. Once we have the client, we can use this client to create a new class, add objects or perform queries.  
3. We create the class within a try..except block as creating a class with a duplicate name will throw an exception.
4. After creating a class, we add the needed objects by passing in the client and the data, we batch input the data into the vector database.
5. Once we have added all the data, we can now get a query from the user and then perform a fetch operation on the vector database. We then prettify the response and then print it to the user.
