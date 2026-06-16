import pandas as pd, numpy as np
from src.indicators import sma, ema, rsi, macd
def _s(): return pd.Series(np.arange(1,101, dtype=float))
def test_sma_len(): assert len(sma(_s(),10))==100
def test_ema_monotonic(): assert ema(_s(),10).iloc[-1] > ema(_s(),10).iloc[0]
def test_rsi_bounds():
    r = rsi(_s().pct_change().fillna(0).cumsum()+100, 14).dropna()
    assert ((r>=0)&(r<=100)).all()
def test_macd_shape():
    m,s,h = macd(_s()); assert len(m)==len(s)==len(h)==100
