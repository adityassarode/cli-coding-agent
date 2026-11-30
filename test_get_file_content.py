from functions.get_file_content import get_file_content

def test_get_file_content():

    # prints the content of the file 'future-of-ai.txt' 
    print(get_file_content("calculator", "future-of-ai.txt"))

    # prints the content of the file 'calculator.py' from the 'pkg' directory
    print(get_file_content("calculator", "pkg/calculator.py"))

    # Returns an error message because 'non_existent_file.py' does not exist
    print(get_file_content("calculator", "non_existent_file.py"))

    # Returns an error message because 'pkg' is a directory and not a file
    print(get_file_content("calculator", "pkg"))

    # Returns an error message because 'bin/cat' does not exist in the working directory
    print(get_file_content("calculator", "bin/cat"))
          
          
test_get_file_content()
