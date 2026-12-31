file_name = "attendance.txt"

try:
    students_data = []
    print("Lotfan ettelaate 4 daneshjoo ra vared konid")

    for i in range(1, 5):
        name = input(f"Name daneshjoo {i}: ")
        status = input(f"Vaziate hozoor (Hazer / Ghayeb) baraye {name}: ")
        
        students_data.append(f"{name}:{status}\n")

    with open(file_name, "w", encoding="utf-8") as file:
        file.writelines(students_data)

    print("\nEttelaat ba movafaqiat dar file zakhire shod.\n")

except IOError as e:
    print(f"Khata dar neveshtane file: {e}")


try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()

    print("--- Mohtavaye File (attendance.txt) ---")
    print(content)

    students_count = content.strip().count("\n") + 1 if content.strip() else 0

    print("---------------------------------------")
    print(f"Tedade daneshjooyane sabt shode: {students_count}")

except FileNotFoundError:
    print(f"Khata: File ba name '{file_name}' peyda nashod.")
except IOError as e:
    print(f"Khata dar khandane file: {e}")
