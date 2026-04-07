import pandas as pd

def json_to_excel(results, path):

    df = pd.DataFrame(results)

    # Rename for better Excel readability
    df = df.rename(columns={
        "occurrence_direction_distance": "Direction & Distance",
        "occurrence_address": "Occurrence Address"
    })

    df.to_excel(path, index=False)