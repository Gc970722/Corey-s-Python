import json

# 1. Read the dummy JSON file
with open('users.json', 'r') as json_file:
    # json.load() converts the JSON file directly into a Python list of dictionaries
    user_records = json.load(json_file)

    # Create a new list to hold our filtered data
    new_records = []

    for person in user_records:
        # Print each record (similar to your commented-out print line)
        # print(person)

        # Keep only the fields we want (similar to your fieldNames list)
        filtered_person = {
            'f_name': person['f_name'],
            'l_name': person['l_name'],
            'e_mail': person['e_mail']
        }
        new_records.append(filtered_person)

    # 2. Write the updated data to a new JSON file
    with open('A_11_new_names.json', 'w') as new_file:
        # indent=4 formats the output neatly with 4 spaces instead of one long line
        json.dump(new_records, new_file, indent=4)
