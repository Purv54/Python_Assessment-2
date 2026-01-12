import re

def search_repairs(repairs, pattern):
    result = []
    regex = re.compile(pattern, re.IGNORECASE)

    for repair in repairs:
        if regex.search(repair):
            result.append(repair)

    return result

def search_by_status(repairs, status):
    result = []
    pattern = re.compile(status, re.IGNORECASE)

    for model, stat in repairs:
        if pattern.search(stat):
            result.append(f"{model} - {stat}")

    return result
