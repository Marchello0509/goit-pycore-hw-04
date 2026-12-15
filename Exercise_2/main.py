def get_cats_info(file_path: str) -> list[dict[str, str]]:
    cats = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                id_cat, name, age = line.split(",")
                cats.append({
                    "id": id_cat,
                    "name": name,
                    "age": age
                })

        return cats
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except UnicodeDecodeError:
        print(f"File \"{file_path}\" is not in UTF-8 encoding")
    except ValueError:  
        print("Incorrect data in the file")

    return []

cats_info = get_cats_info("Exercise_2/cat_file.txt")
print(cats_info)