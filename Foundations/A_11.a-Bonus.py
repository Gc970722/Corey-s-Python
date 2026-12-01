import json

# JSON data stored as a multi-line string
json_string = '''
{
    "users": [
        {"f_name": "Neha", "l_name": "Gupta", "active": true},
        {"f_name": "Vikram", "l_name": "Singh", "active": false}
    ]
}
'''

# Convert JSON string to a Python dictionary
data = json.loads(json_string)

# Loop through and modify data
for user in data['users']:
    print(f"{user['f_name']} - Active: {user['active']}")

# Convert Python dictionary back into a formatted JSON string
updated_json_string = json.dumps(data, indent=2)
print(updated_json_string)
