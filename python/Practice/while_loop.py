while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Show all grades")
    print("4. Exit")

    choice = input("Choose 1-4: ").strip()

    if choice == "1":
        print("Add student selected.")
    elif choice == "2":
        print("Update grade selected.")
    elif choice == "3":
        print("Show grades selected.")
    elif choice == "4":
        print("Goodbye.")
        break
    else:
        print("Choose a valid option.")