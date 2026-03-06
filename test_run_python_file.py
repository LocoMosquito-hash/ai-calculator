from functions.run_python_file import run_python_file

def main():
    result_run = run_python_file("calculator", "main.py")
    print(f"Result for 'main.py':\n{result_run}")
    result_run = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f"Result for '3 + 5':\n{result_run}")
    result_run = run_python_file("calculator", "tests.py")
    print(f"Result for 'tests.py':\n{result_run}")
    result_run = run_python_file("calculator", "../main.py")
    print(f"Result for '../main.py':\n{result_run}")
    result_run = run_python_file("calculator", "nonexistent.py")
    print(f"Result for 'nonexistent.py':\n{result_run}")
    result_run = run_python_file("calculator", "lorem.txt")
    print(f"Result for 'lorem.txt':\n{result_run}")

    # result_run = run_python_file("calculator", "../")
    # print(f"Result for '../':\n{result_run}")




if __name__ == "__main__":
    main()
