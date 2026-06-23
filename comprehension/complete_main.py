def get_numbers_of_arch_users(list_of_users_os: list[str]) -> int:
    list_of_Arch_users = [os for os in list_of_users_os if os == "Arch"]

    total_Arch_users = len(list_of_Arch_users)

    return total_Arch_users
