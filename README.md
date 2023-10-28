
# Project Description

- Here, I'll write the Input Output dictionary model that'll be used for our project.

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

- For demonstrative purposes, provide the input GitHub URL as `https://github.com/Raajzz/llm_vdb.git`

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
2. We'll connect the python file with weaviate sandbox. We'll use OpenAI itself right now, if that isn't working out then we'll move onto using some other model with better rate policy (although, it's much better to use OpenAI itself for creating the necessary embeddings). 

