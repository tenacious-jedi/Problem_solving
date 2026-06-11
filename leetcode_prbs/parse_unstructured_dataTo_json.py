#Parsing problem: :You are given a raw string variable containing data records separated by | (pipe). Inside each record, fields are listed in the key:value format and separated by ; (semicolon).
#    Write a function parseData(raw_string) that parses this unstructured string into a structured list of dictionaries (or a JSON array representation).ConstraintsUnused trailing or leading spaces around keys and values should be stripped.If a field is missing, it should either be omitted or mapped to null (depending on the target representation).Records may contain trailing delimiters.
#
#  ExampleInput:"id:101;name:Alice;department:Engineering | id:102;name:Bob;department:HR;status:active | "
#   Output (Structured Data Representation):json[ { "id": "101", "name": "Alice", "department": "Engineering" }, { "id": "102", "name": "Bob", "department": "HR", "status": "active" } ]

import json
def parseInput(input):
    result = []
    for item in input.split("|"):
        result.append(item.split(";"))
       
def parseData(inputstring):
    result = []
    records = inputstring.split('|')
    for record in records:
        record = record.strip()
        if not record:
            continue
        data_dict = {}
        fields = record.split(';')
        
        for field in fields:
            field = field.strip()
            if not field:
                continue
            parts = field.split(':', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                value = parts[1].strip()
                data_dict[key] = value
        result.append(data_dict)
    json_output= json.dumps(result, indent=2)
    return json_output  

def main():
    #Testdata
    input = "id:101;name:Alice;department:Engineering | id:102;name:Bob;department:HR;status:active | "
    print (parseData(input))
main()
