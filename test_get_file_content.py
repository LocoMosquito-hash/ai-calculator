from functions.get_file_content import get_file_content




def main():
    # files_info = get_files_info("calculator", ".")
    # print(f"Result for current directory:\n{files_info}")
    # files_info = get_files_info("calculator", "pkg")
    # print(f"Result for 'pkg' directory:\n{files_info}")
    # files_info = get_files_info("calculator", "/bin")
    # print(f"Result for '/bin':\n{files_info}")
    # files_info = get_files_info("calculator", "../")
    # print(f"Result for '../':\n{files_info}")
    # file_content = get_file_content("calculator", "lorem.txt")
    # print(file_content)
    file_content = get_file_content("calculator", "main.py")
    print(f"Result for 'calculator/main.py':\n{file_content}")
    file_content = get_file_content("calculator", "pkg/calculator.py")
    print(f"Result for 'calculator/pkg/calculator.py':\n{file_content}")
    file_content = get_file_content("calculator", "/bin/cat")
    print(f"Result for 'calculator/bin/cat':\n{file_content}")
    file_content = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"Result for 'calculator/pkg/does_not_exist.py':\n{file_content}")




if __name__ == "__main__":
    main()
