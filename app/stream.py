import time
import pandas as pd

def stream_data():
    df = pd.read_csv("data/sample_stream.csv")

    for _, row in df.iterrows():
        yield row.to_dict()
        time.sleep(1)