def count_high_salary(employee_dict):
    """Counts employees earning more than ₹50,000."""
    count = 0
    print("\nEmployees earning more than ₹50,000:")
    
    for name, salary in employee_dict.items():
        if salary > 50000:
            print(f"  {name}: ₹{salary}")
            count += 1
    
    print(f"Total: {count}")


def main():
    employee_records = {}
    
    try:
        with open("employees.txt", "r") as file:
            for line in file:
                line = line.strip()
                
                if line == "":  # Skip empty lines
                    continue
                
                try:
                    name, salary_str = line.split(",")
                    salary = int(salary_str.strip())
                    employee_records[name.strip()] = salary
                    
                except ValueError:
                    print(f"Invalid: {line}")
    
    except FileNotFoundError:
        print("File not found!")
        return
    
    # Display results
    print("\nEmployee Dictionary:")
    print(employee_records)
    
    count_high_salary(employee_records)


if __name__ == "__main__":
    main()