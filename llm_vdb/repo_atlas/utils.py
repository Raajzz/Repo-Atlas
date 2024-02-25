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