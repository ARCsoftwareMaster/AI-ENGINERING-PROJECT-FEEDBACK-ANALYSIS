import re

def classify_with_regex(log_message):
    regex_patterns = {
        r"User User\d+ logged (in/out)": "User Action",
        r"": "",
        r"": "",
        r"": "",
        r"": "",
        r"": "",
        r"": ""
    }
    
    for pattern, label in regex_patterns.items():
        if re.search(pattern, log_message, re.IGNORECASE):
            return label
    return None

if __name__ == "__main__":
    print(classify_with_regex(""))
    print(classify_with_regex(""))
    print(classify_with_regex(""))
    print(classify_with_regex(""))
    print(classify_with_regex(""))
    print(classify_with_regex(""))

