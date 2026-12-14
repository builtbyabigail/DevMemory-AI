from datetime import datetime
while True:
    print("\n==============================")
    print("        DEVMEMORY AI")
    print("==============================")

    print("\n1. Save a new work session")
    print("2. View previous work sessions")
    print("3. Search by project name")
    print("12. Search by task or problem")
    print("4. Exit")
    print("5. Filter tasks by status")
    print("6. Count total work sessions")
    print("7. Delete a work session")
    print("8. Edit a work session")
    print("9. Export work sessions")
    print("10. View project summary")
    print("11. View recent work sessions")


    choice = input("\nEnter your choice (1-12): ")

    if choice == "1":
        while True:
            project = input("Enter project name: ").strip()
            if project:
                break
            print("Project name cannot be empty!")

        date_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        while True:
            task = input("What task did you work on? ").strip()
            if task:
                break
            print("Task cannot be empty!")

        while True:
            problem = input("What problem did you face? ").strip()
            if problem:
                break
            print("Problem cannot be empty!")

        while True:
            completed = input("What did you complete? ").strip()
            if completed:
                break
            print("Completed work cannot be empty!")

        while True:
            status = input("Task status (Pending/In Progress/Completed): ").strip().title()

            if status in ["Pending", "In Progress", "Completed"]:
                break
            print("Invalid status! Please enter Pending, In Progress, or Completed.")

        with open("sessions.txt", "a", encoding="utf-8") as file:
            file.write("\n--- NEW WORK SESSION ---\n")
            file.write("Project: " + project + "\n")
            file.write("Date & Time: " + date_time + "\n")
            file.write("Task: " + task + "\n")
            file.write("Problem: " + problem + "\n")
            file.write("Completed: " + completed + "\n")
            file.write("Status: " + status + "\n")

        print("Work session saved successfully!")
    elif choice == "2":

        with open("sessions.txt", "r", encoding="utf-8") as file:
            print("\n", file.read())

    elif choice == "3":

        search_name = input("Enter project name to search: ")

        with open("sessions.txt", "r", encoding="utf-8") as file:
            sessions = file.read()

        blocks = sessions.split("--- NEW WORK SESSION ---")
        found = False

        for block in blocks:
            if search_name.lower() in block.lower() and block.strip():
                print(block)
                found = True

        if not found:
            print("No sessions found!")
    elif choice == "8":
            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            valid_blocks = [block for block in blocks if block.strip()]

            if not valid_blocks:
                print("No work sessions found.")
            else:
                for index, block in enumerate(valid_blocks, start=1):
                    print(f"\nSession {index}:")
                    print(block)

                try:
                    edit_number = int(input("Enter session number to edit: "))

                    if 1 <= edit_number <= len(valid_blocks):
                        block = valid_blocks[edit_number - 1]
                        details = {}

                        for line in block.strip().splitlines():
                            if ": " in line:
                                key, value = line.split(": ", 1)
                                details[key] = value

                        for field in ["Project", "Task", "Problem", "Completed", "Status"]:
                            old_value = details.get(field, "")
                            new_value = input(f"{field} ({old_value}): ")
                            details[field] = new_value if new_value else old_value

                        new_block = ""
                        for field in ["Date & Time", "Project", "Task", "Problem", "Completed", "Status"]:
                            if field in details:
                                new_block += field + ": " + details[field] + "\n"

                        valid_blocks[edit_number - 1] = new_block

                        with open("sessions.txt", "w", encoding="utf-8") as file:
                            for item in valid_blocks:
                                file.write("--- NEW WORK SESSION ---\n")
                                file.write(item.strip() + "\n")

                        print("Work session updated successfully.")
                    else:
                        print("Invalid session number.")

                except ValueError:
                    print("Please enter a valid number.")        
    elif choice == "7":
            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            valid_blocks = [block for block in blocks if block.strip()]

            if not valid_blocks:
                print("No work sessions found.")
            else:
                for index, block in enumerate(valid_blocks, start=1):
                    print(f"\nSession {index}:")
                    print(block)

                try:
                    delete_number = int(input("Enter session number to delete: "))

                    if 1 <= delete_number <= len(valid_blocks):
                        del valid_blocks[delete_number - 1]

                        with open("sessions.txt", "w", encoding="utf-8") as file:
                            for block in valid_blocks:
                                file.write("--- NEW WORK SESSION ---\n")
                                file.write(block.strip() + "\n")

                        print("Work session deleted successfully.")
                    else:
                        print("Invalid session number.")

                except ValueError:
                    print("Please enter a valid number.")
    elif choice == "9":
            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            with open("DevMemory_Export.txt", "w", encoding="utf-8") as file:
                file.write(sessions)

            print("Work sessions exported successfully!")
            print("File name: DevMemory_Export.txt") 
    elif choice == "10":
            search_project = input("Enter project name: ")

            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            found = False

            for block in blocks:
                if "project: " + search_project.lower() in block.lower():
                    print(block)
                    found = True

            if not found:
                print("No sessions found for this project.") 
    elif choice == "11":
            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            valid_blocks = [block for block in blocks if block.strip()]

            if not valid_blocks:
                print("No work sessions found.")
            else:
                recent_blocks = valid_blocks[-3:]

                for index, block in enumerate(reversed(recent_blocks), start=1):
                    print(f"\nRecent Session {index}:")
                    print(block)  
    elif choice == "12":
            search_text = input("Enter task or problem keyword: ").strip().lower()

            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            found = False

            for block in blocks:
                if search_text and (
                    any(
                        line.lower().startswith(("task: ", "problem: "))
                        and search_text in line.lower()
                        for line in block.splitlines()
                    )
                ):
                    print(block)
                    found = True

            if not found:
                print("No matching task or problem found.")                                                
    elif choice == "4":pass
    elif choice == "5":
            status_filter = input("Enter status (Pending/In Progress/Completed): ")

            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")

            for block in blocks:
                if "Status: " + status_filter in block:
                    print(block)

    elif choice == "6":
            with open("sessions.txt", "r", encoding="utf-8") as file:
                sessions = file.read()

            blocks = sessions.split("--- NEW WORK SESSION ---")
            total = 0

            for block in blocks:
                if block.strip():
                    total += 1

            print("Total work sessions:", total)
    
    print("Thank you for using DevMemory AI!")
    break

else:
    print("Invalid choice! Try again.")