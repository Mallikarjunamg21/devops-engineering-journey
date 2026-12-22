def getData():
    with open('names.txt', 'r') as file:
        names = file.read()
        for i, name in enumerate(names.splitlines()):
            print(f"{i}: {name.strip()}")
        return names.splitlines()