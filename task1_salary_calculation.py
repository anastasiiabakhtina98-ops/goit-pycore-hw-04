
def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            total = 0
            count = 0

            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    parts = line.split(',')
                    if len(parts) != 2:
                        print(f"Missing line with incorrect format: '{line}'")
                        continue
                    name = parts[0]
                    salary = float(parts[1])
                    total += salary
                    count += 1

                except ValueError:
                    print(f"Missing line with incorrect salary value: '{line}'")
                    continue
            if count > 0:
                average = total/count
                return(total, average)
            else:
                print(f"The file does not contain valid data")
                return (0,0)
            
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
        print(f"Check if the file exists in the folder with the Python script")
        return(0,0)
    except PermissionError:
        print(f"Error: Insufficient permissions to read file '{path}'")
        return(0,0)


total, average = total_salary("dev_salaries.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")







