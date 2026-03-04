from functions.get_files_info import get_files_info




def main():
    files_info = get_files_info("calculator", ".")
    print(f"Result for current directory:\n{files_info}")
    files_info = get_files_info("calculator", "pkg")
    print(f"Result for 'pkg' directory:\n{files_info}")
    files_info = get_files_info("calculator", "/bin")
    print(f"Result for '/bin':\n{files_info}")
    files_info = get_files_info("calculator", "../")
    print(f"Result for '../':\n{files_info}")




if __name__ == "__main__":
    main()
