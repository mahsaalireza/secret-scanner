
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


            
