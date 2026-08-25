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
    return None

