import pandas as pd

class NullDataframe(Exception):
    """Exception for sending None as a pandas-dataframe."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


class WrongKey(Exception):
    """Exception for column names that does not exists in dataframe."""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


def deduplicate(df:pd.DataFrame, keys:list = []):
    if df is None:
        raise NullDataframe("df cannot be None")

    for key in keys:
        if key not in df.columns:
            raise WrongKey(f"key '{key}' not found in dataframe columns")

    if keys:
        return df.drop_duplicates(subset=keys)
    return df.drop_duplicates()

