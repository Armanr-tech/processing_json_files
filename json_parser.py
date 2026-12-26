import json

with open("similarity_simplified.jsonl", "r", encoding="utf-8") as file:
    for line in file:
        data = json.loads(line)
        print(data)

print(data["question1"])
print(data["question2"])

json_string = json.dumps(data)
print('Dict_to_string: ', json_string, type(json_string))

with open("similarity_simplified.jsonl", "r", encoding="utf-8") as file:
    line = file.readline()
    parsed_lines = json.loads(line)

print(data)
