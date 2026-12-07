tasks = []
while True:
    print("\n1. Add  2. Show  3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        tasks.append(input("Task: "))
    elif choice == "2":
        for i, t in enumerate(tasks, 1): print(f"{i}. {t}")
    else: break
