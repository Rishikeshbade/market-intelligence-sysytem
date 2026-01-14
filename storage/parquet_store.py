import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def save_parquet(data, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df = pd.DataFrame(data)
    table = pa.Table.from_pandas(df)
    pq.write_table(table, filepath, compression="snappy")
