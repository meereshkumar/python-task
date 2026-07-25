def find_topper(student_dict):
    """Finds and displays the name and mark of the student with the highest score."""
    if not student_dict:
        print("No valid records found.")
        return
    
    # Find the key with the maximum value in the dictionary
    topper_name = max(student_dict, key=student_dict.get)
    topper_mark = student_dict[topper_name]
    
    print(f"\nTopper: {topper_name} with a score of {topper_mark}")


def main():
    student_records = {}

    # 1. Read the records from the file
    try:
        with open("students.txt", "r") as file:
            for line in file:
                # Remove leading/trailing whitespaces and skip empty lines
                line = line.strip()
                if not line:
                    continue
                
                # Split the name and mark by comma
                try:
                    name, mark_str = line.split(",")
                    
                    # 4. Ignore invalid records (non-numeric marks) using exception handling
                    mark = int(mark_str.strip())
                    
                    # 2. Store the valid student names and marks in a dictionary
                    student_records[name.strip()] = mark
                    
                except ValueError:
                    # Catches both splitting errors and non-numeric int conversions (like 'abc')
                    print(f"Skipping invalid record: {line}")
                    
    except FileNotFoundError:
        print("Error: The file 'students.txt' was not found. Please create it first.")
        return

    # 5. Display the complete dictionary
    print("\nComplete Student Dictionary:")
    print(student_records)

    # 3. Call the function to find and display the topper
    find_topper(student_records)


if __name__ == "__main__":
    main()