#username generator
full_name = input("Enter your full name: ").strip()
birth_year = input("Enter your birth year: ").strip()
parts = full_name.split()
if len(parts) >= 2:
    username = parts[0].lower() + "_" + parts[-1].lower() + birth_year
else:
    username = full_name.lower().replace(" ", "") + birth_year
print("Username:", username)
