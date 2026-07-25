from producer import FIELDS, produce

def serialize():
    rec = produce()
    return {k: rec[k] for k in ["id", "name"]}
