import numpy as np
import pandas as pd


class calculateVolatility:
    def __init__(self,instrument_name,interval,period,instrument_dir):
        self.filepath = "Data-"+ instrument_dir+"/" +instrument_name + period+ interval+".csv"
        self.instrument_name = instrument_name
        self.interval = interval

    def calVolatility(self):
        df = pd.read_csv(self.filepath)
        df["Returns"] = np.log(df["Close"] / df["Close"].shift(1))
        volatility = df["Returns"].std()
        print(f"{self.instrument_name} {self.interval} Volatility:  {(volatility * 100):.2f}")
        return self.filepath








