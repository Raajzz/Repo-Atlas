def demonstrate_output(main_code_list, combined_desc):
    print("Codes and their description:\n\n")
    for each_file in main_code_list:
        for each_dict in each_file:
            print("File Name: " + each_dict["file_name"])
            print("File Path: " + each_dict["file_route"])
            print("Function Name: " + each_dict["function_name"])
            print("Function Description: " + each_dict["function_code_desc"])
            print("\n")
    print(combined_desc)

import uuid

def uuid_string():
    # Define a custom string alphabet (lowercase letters only)
    custom_alphabet = 'abcdefghijklmnopqrstuvwxyz'
    
    # Generate a UUID
    my_uuid = uuid.uuid4()
    
    # Take the first 10 characters of the UUID's hexadecimal representation
    hex_representation = my_uuid.hex[:10]
    
    # Encode the first 10 characters using the custom alphabet
    encoded_string = ''
    for char in hex_representation:
        index = int(char, 16)
        encoded_string += custom_alphabet[index % len(custom_alphabet)]
    
    return encoded_string

