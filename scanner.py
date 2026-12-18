
import os
from pathlib import Path




def scan_line(line):
    terms = ["password", "secret", "token", "api_key"]
    if "=" not in line:
            return None
    
    name, value = line.split("=", 1)
    for term in terms:
        if term in name.lower():
            value = value.strip()
            inside = value.strip("'\"").strip()
            if value.startswith(("'", '"')) and inside:
                 return f'value assigned to {term}'

    return None


# Function to scan one file 
def scan_file(path) -> list:
        finding = []

        with open(path,'r',encoding="utf-8") as file:
             for line_number, line in enumerate(file, start=1):
                  reason = scan_line(line)
                  if reason:
                       finding.append({'file': Path(path).name , 'line': line_number, 'reason': reason})
                       

        return finding



if __name__ == "__main__":
    with open("sample.py", "w", encoding="utf-8") as f:
        f.write('x = 1\npassword = "hunter2"\ny = 2\nz = 3\napi_key = "abc123"\n')
    print(scan_file("sample.py"))                    






            