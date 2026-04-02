import re

def normalize_vehicle(v):
    if not v:
        return v
    return re.sub(r"[^A-Z0-9]", "", v.upper())


def normalize_output(data):

    # Ensure new fields exist
    data.setdefault("occurrence_address", None)
    data.setdefault("occurrence_direction_distance", None)

    # Vehicle cleanup
    data["accused_vehicle"] = normalize_vehicle(data.get("accused_vehicle"))
    data["victim_vehicle"] = normalize_vehicle(data.get("victim_vehicle"))

    return data