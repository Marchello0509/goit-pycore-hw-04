def calculate_salary_stats(file_path: str) -> tuple[float, float]:
    total_salary = 0.0
    total_employees = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue
                
                _, salary = line.split(",")
                total_salary += float(salary)
                total_employees += 1
        
        return total_salary, total_salary / total_employees
    except FileNotFoundError:
        print(f"File not found: \"{file_path}\"")
    except UnicodeDecodeError:
        print(f"File \"{file_path}\" is not in UTF-8 encoding")
    except ZeroDivisionError:
        print(f"File \"{file_path}\" is empty: no salary data")
    except ValueError:  
        print("Incorrect data in the file")

    return 0, 0
    
total, average = calculate_salary_stats("Exercise_1/salary_log.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")