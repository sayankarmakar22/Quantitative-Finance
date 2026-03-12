# from Tools.CalculateVolatility import calculateVolatility
# from Tools.FetchData import Data
#
#
#
# class TraderSide:
#     def __init__(self,ticker,period,interval,instrument_dir):
#         self.ticker = ticker
#         self.period = period
#         self.interval = interval
#         self.instrument_dir = instrument_dir
#
#     def getData(self):
#         data = Data(ticker, period, interval)
#         return data.fetchData(instrument_dir)
#
#     def cal_volatility(self):
#         cal_volatility = calculateVolatility(ticker, interval, period, instrument_dir)
#         cal_volatility.calVolatility()
#
#
#
# nifty50 = [
# "ADANIENT.NS","ADANIPORTS.NS","APOLLOHOSP.NS","ASIANPAINT.NS",
# "AXISBANK.NS","BAJAJ-AUTO.NS","BAJFINANCE.NS","BAJAJFINSV.NS",
# "BEL.NS","BHARTIARTL.NS","BPCL.NS","BRITANNIA.NS",
# "CIPLA.NS","COALINDIA.NS","DRREDDY.NS","EICHERMOT.NS",
# "GRASIM.NS","HCLTECH.NS","HDFCBANK.NS","HDFCLIFE.NS",
# "HEROMOTOCO.NS","HINDALCO.NS","HINDUNILVR.NS","ICICIBANK.NS",
# "INDUSINDBK.NS","INFY.NS","ITC.NS","JSWSTEEL.NS",
# "KOTAKBANK.NS","LT.NS","M&M.NS","MARUTI.NS",
# "NESTLEIND.NS","NTPC.NS","ONGC.NS","POWERGRID.NS",
# "RELIANCE.NS","SBILIFE.NS","SBIN.NS","SHRIRAMFIN.NS",
# "SUNPHARMA.NS","TATACONSUM.NS","TATASTEEL.NS",
# "TCS.NS","TECHM.NS","TITAN.NS","ULTRACEMCO.NS",
# "WIPRO.NS"
# ]
#
# for cmp in nifty50:
#     ticker = cmp
#     period = "10y"
#     interval = "1d"
#     instrument_dir = "Nifty50Securities"
#
#     trader = TraderSide(ticker, period, interval, instrument_dir)
#     filepath = trader.getData()
#
#     print("saved to : ", filepath, "\n")
from Tools.MA import MovingAverage

moving_avg = MovingAverage("Data-TataPower/tatapower.ns8y1d.csv")
# moving_avg.cal_weekly_volatility()
# moving_avg.crossover_ma_20_8("tatapower.ns")
moving_avg.vwap_dma_crossover(100,7)



