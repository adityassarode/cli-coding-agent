from functions.write_file import write_file

def test_write_file():

    # writes content to the file 'test.txt' in the working directory
    print(write_file("calculator", "test.txt", "This is a test file."))

    # writes content to the file 'test.txt' in the 'pkg' directory
    print(write_file("calculator", "pkg/test.txt", "This is a test file in the pkg directory."))

    # Creates the new directory 'new_directory' and writes content to the file 'test.txt' in it
    print(write_file("calculator", "new_directory/test.txt", "This is a test file in a non-existent directory."))

    # Returns an error message because '../test.txt' is outside of the working directory
    print(write_file("calculator", "../test.txt", "This is a test file outside the working directory."))

    # Returns an error message because 'pkg' is a directory and not a file
    print(write_file("calculator", "pkg", "This is a test file in a directory."))
    
test_write_file()