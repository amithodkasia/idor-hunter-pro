import re

patterns = [
    r"id=\d+",
    r"user_id=\d+",
    r"account_id=\d+"
]

def mutate(val):
    return [val+1, val-1, 999, 1]

def scan(endpoints, session):
    results = []
    for url in endpoints:
        for p in patterns:
            match = re.search(p, url)
            if match:
                id_val = int(match.group().split("=")[1])
                for m in mutate(id_val):
                    test = url.replace(str(id_val), str(m))
                    r = session.get(test)
                    if r.status_code == 200:
                        results.append(test)
    return results