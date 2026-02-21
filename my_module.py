print("Importing my_modele")

test = "Test String"

def find_index(search_list, target):
    for index, value in enumerate(search_list):
        if target == value:
            return index

    return -1
