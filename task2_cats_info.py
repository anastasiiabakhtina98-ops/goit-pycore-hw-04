from pprint import pprint

def get_cats_info(path):
    cats = []
    try: 
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    parts = line.split(',')
                    if len(parts) != 3:
                        print(f"Missing line with incorrect format: '{line}'")
                        continue

                    cat_id = parts[0]
                    cat_name = parts[1]
                    cat_age = parts[2]

                    cat_info = {
                        "id": cat_id,
                        "name": cat_name,
                        "age": cat_age
                    }
                    cats.append(cat_info)

                except Exception as e:
                    print(f"Error parsing line '{line}': {e}")
                    continue

        return cats

    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
        return[]
    except PermissionError:
        print(f"Error: Insufficient permissions to read file '{path}'")  
        return[]
    except Exception as e:
        print(f"Unexpected error: {e}")
        return[]     
                
cats_info = get_cats_info("cats_list.txt")
pprint(cats_info)