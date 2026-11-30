from functions.delete_path import delete_path

def test_delete_path():

    
    print(delete_path("test.txt"))
    print(delete_path("snake/")) #returns error message because the directory is not empty
    print(delete_path("snake/snake.py")) 
    print(delete_path("snake")) 
    print(delete_path("another_directory")) 
    print(delete_path("non_existent_file.txt")) #returns error message bescause the file does not exist
    print(delete_path("../outside_directory"))  #returns error message because the file is outside the working directory
    print(delete_path("non_existent_directory"))  #returns error message because the directory does not exist

test_delete_path()