FIELDS = ["id", "name", "email"]

def produce():
    return {f: f for f in FIELDS}
