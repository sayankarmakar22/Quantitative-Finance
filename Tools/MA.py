import matplotlib
from matplotlib import pyplot as plt
matplotlib.use("TkAgg")
import pandas as pd
import numpy as np



class MovingAverage:
    def __init__(self, dataset):
        self.dataset = pd.read_csv(dataset).round(3)
        self.dataset.dropna(inplace=True)
        self.dataset.drop("Dividends", axis=1, inplace=True)
        self.dataset.drop("Stock Splits", axis=1, inplace=True)
        # print(self.dataset.describe(),"\n")

    def cal_weekly_volatility(self):
        self.dataset["Weekly Volatility"] = self.dataset["Close"].pct_change().rolling(window=7).std().round(3)*100
        days = self.dataset.loc[np.where(self.dataset["Weekly Volatility"] > 0)]
        print("Data Description : ", days["Weekly Volatility"].describe())
        print("Mean of weekly volatility: " ,days["Weekly Volatility"].mean().round(3))

    def crossover_ma_20_8(self,ticker):

        self.dataset["ma_20"] = self.dataset["Close"].ewm(span=20, adjust=True).mean().round(2)
        self.dataset["ma_8"] = self.dataset["Close"].ewm(span=8, adjust=True).mean().round(2)

        self.dataset["signal"] = np.where(self.dataset["ma_20"] > self.dataset["ma_8"], 1, 0)
        self.dataset["CrossOver"] = self.dataset["signal"].diff()

        buy = self.dataset[self.dataset["CrossOver"] == 1]
        buy.to_csv(f"Signals/buy-{ticker}_ma_20_8.csv")
        sell = self.dataset[self.dataset["CrossOver"] == -1]
        sell.to_csv(f"Signals/sell-{ticker}_ma_20_8.csv")

    # VWAP week closing crossing up DMA 100 close on 1D/1W TF -> buy
    # VWAP week closing crossing down DMA 100 close on 1D/1W TF -> sell
    def vwap_dma_crossover(self,dma,vwap):
        self.dataset[f'dma_{dma}'] = self.dataset["Close"].rolling(window=dma).mean().round(2)

        self.dataset[f"vwap_{vwap}"] = (((((self.dataset["High"] + self.dataset["Low"] + self.dataset["Close"])/3).__round__(2)) * self.dataset["Volume"]).rolling(window=vwap).sum()
                                        / self.dataset["Volume"].rolling(window=vwap).sum()
                                        ).round(2)
        self.dataset["buy_vwap_dma"] = False
        self.dataset["sell_vwap_dma"] = False

        self.dataset.loc[self.dataset[f'vwap_{vwap}'] > self.dataset[f'dma_{dma}'],'buy_vwap_dma'] = True
        # self.dataset.loc[self.dataset[f'vwap_{vwap}'] < self.dataset[f'dma_{dma}'],'sell_vwap_dma'] = True

        print(self.dataset["buy_vwap_dma"].value_counts())
        buy = self.dataset[self.dataset["buy_vwap_dma"]]
        # buy = list((self.dataset["buy_vwap_dma"] == True).drop(False))
        # print(buy)
        buy_max = buy["High"].rolling(7).max()
        print(buy_max)
        buy_max.to_csv("Signals/VWAP_DMA_BUY.csv")


