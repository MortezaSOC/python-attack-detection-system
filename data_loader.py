import pandas as pd
class DataLoader:
    def __init__(self,data_l):
        self.data_l=data_l
        if not isinstance(self.data_l,str):
            raise TypeError("file path must be a str")
        if not self.data_l.endswith(".csv"):
            raise ValueError("file should be a csv file")
    def __repr__(self):
        return f"Dataloader with data_l:{self.data_l}"
    def load_data(self):
        try:
            data=pd.read_csv(self.data_l,usecols=["timestamp","username","source_ip","event_type",
                    "status","device","country","department"])
        except FileNotFoundError:
            print(f"file not found in this path:{self.data_l}")
            return pd.DataFrame()
        except PermissionError:
            print(f"file is open or denied file:{self.data_l}")
            return pd.DataFrame()
        return data.iloc[:,~data.columns.str.contains("^Unnamed")]
    def data_info(self):
        return self.load_data().info()
