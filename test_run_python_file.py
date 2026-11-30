from functions.run_python_file import run_python_file

def test_run_python_file():

    # Should print the calculator's usage instructions
    print(run_python_file("snake/snake_game.py"))

    # # Should run the calculator and return the rendered result  
    # print(run_python_file("calculator", "main.py", ["3 + 5"]))

    # # Should run the calculator's tests successfully
    # print(run_python_file("calculator", "tests.py"))

    # # This should return an error because '../main.py' is outside of the working directory
    # print(run_python_file("calculator", "../main.py"))

    # # This should return an error because 'nonexistent.py' does not exist
    # print(run_python_file("calculator", "nonexistent.py"))  

test_run_python_file()