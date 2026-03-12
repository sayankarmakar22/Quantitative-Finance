import yfinance as yf

class Data:
    def __init__(self,ticker,period,interval):
        self.ticker = ticker
        self.period = period
        self.interval = interval

    def fetchData(self,instrument_dir):
        ticker = yf.Ticker(self.ticker)
        data = ticker.history(period=self.period,interval=self.interval)
        filename = self.ticker + self.period + self.interval + ".csv"
        filepath = "Data-"+ instrument_dir + "/"+filename
        data.to_csv(filepath)
        print(data.columns , "\n", data.describe())
        return filepath

