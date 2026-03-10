from CalculateVolatility import calculateVolatility
from FetchData import Data
from MA import MovingAverage


class TraderSide:
    def __init__(self,ticker,period,interval,instrument_dir):
        self.ticker = ticker
        self.period = period
        self.interval = interval
        self.instrument_dir = instrument_dir

    def getData(self):
        data = Data(ticker, period, interval)
        return data.fetchData(instrument_dir)

    def cal_volatility(self):
        cal_volatility = calculateVolatility(ticker, interval, period, instrument_dir)
        cal_volatility.calVolatility()




ticker = input("Enter Ticker: ")
period = input("Enter Period: ")
interval = input("Enter Interval: ")
instrument_dir = input("Enter Instrument Directory: ")

trader = TraderSide(ticker,period,interval,instrument_dir)
filepath = trader.getData()

print("saved to : " ,filepath, "\n")

moving_avg = MovingAverage(filepath)
moving_avg.cal_weekly_volatility()
moving_avg.crossover_ma_20_8(ticker)



