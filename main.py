petlist = [
            {
                "id": 1,
                "name": "Kovas",
                "species": "dog",
                "gender": "male",
                "birth_year": 2022
            },
            {
                "id": 2,
                "name": "Atila",
                "species": "dog",
                "gender": "female",
                "birth_year": 2021
            },
            {
                "id": 3,
                "name": "Bilis",
                "species": "dog",
                "gender": "male",
                "birth_year": 2019
            }
        ]
id_counter = 3
while True:
    print("---------------------------------------------")
    print("1. pet info")
    print("2. add pet to the list")
    print("3. edit pet list")
    print("4. remove pet from the list")
    print("5. exit program")
    print("---------------------------------------------")
    inputas = input()
    match inputas:
        case "1":
            for pet in petlist:
                print(f"{pet["id"]}. Pets name: {pet["name"]}. Species: {pet["species"]}. "
                      f"Gender: {pet["gender"]}. Year of birth: {pet["birth_year"]}.")
        case "2":
            print("add pet to the list")
            print("pets name?")
            name = input()
            print("what species is it?")
            species = input()
            print("what gender is it?")
            gender = input()
            print("birth year?")
            birth_year = int(input())
            id_counter += 1
            pet = {
                "id": id_counter,
                "name": name,
                "species": species,
                "gender": gender,
                "birth_year": birth_year
            }
            petlist.append(pet)
        case "3":
            print("edit pet list")
            print("pet id")
            edit_id = input()
            for pet in petlist:
                if edit_id == str(pet["id"]):
                    print(f"{pet["id"]}. Pets name: {pet["name"]}. Species: {pet["species"]}. "
                          f"Gender: {pet["gender"]}. Year of birth: {pet["birth_year"]}.")
                    print("name")
                    pet["name"] = input()
                    print("species")
                    pet["species"]= input()
                    print("gender")
                    pet["gender"] = input()
                    print("birth year")
                    pet["birth_year"] = input()
        case "4":
            print("remove pet from the list")
            print("pet id")
            del_id = input()
            for pet in petlist:
                if del_id == str(pet["id"]):
                    print(f"{pet["id"]}. Removin: Pets name: {pet["name"]}. Species: {pet["species"]}. "
                          f"Gender: {pet["gender"]}. Year of birth: {pet["birth_year"]}.")
                    petlist.remove(pet)
        case "5":
            print("close program")
            break