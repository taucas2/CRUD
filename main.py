from list_CRUD import *
petlist = the_list()
id_counter = 3
while True:
    basic_info()
    inputas = input()
    match inputas:
        case "1":
            for pet in petlist:
                pet_info_list(pet)
        case "2":
            id_counter = add_pet_list(petlist,id_counter)
        case "3":
            edit_pet_list(petlist)
        case "4":
            remove_from_list(petlist)
        case "5":
            print("close program")
            break