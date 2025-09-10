import os
import pandas as pd

class DatasetUtils:
    def load_annotations(self, path):
        if path.endswith(".csv"):
            return pd.read_csv(path)
        elif path.endswith(".json"):
            return pd.read_json(path)
        else:
            return None
