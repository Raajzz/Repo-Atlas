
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
