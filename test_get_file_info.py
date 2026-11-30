from functions import get_file_info

def test_get_file_info():

    # lists info of all files from the working directory
    print(get_file_info.get_file_info("calculator", "."))

    # lists info of all files from the pkg directory
    print(get_file_info.get_file_info("calculator", "pkg"))

    # Gives an error message becuse 'main.py' is a file and not a directory
    print(get_file_info.get_file_info("calculator", "main.py"))

    # Gives an error message because 'non_existent_directory' does not exist
    print(get_file_info.get_file_info("calculator", "non_existent_directory"))

    # Gives an error message because '../' is outside of the working directory
    print(get_file_info.get_file_info("calculator", "../"))

test_get_file_info()    