import pandas as pd
def sma(s, n): return s.rolling(n).mean()
def ema(s, n): return s.ewm(span=n, adjust=False).mean()
def rsi(s, n=14):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    rs = up.rolling(n).mean() / dn.rolling(n).mean()
    return 100 - 100/(1+rs)
def macd(s, fast=12, slow=26, signal=9):
    m = ema(s,fast) - ema(s,slow)
    sig = m.ewm(span=signal, adjust=False).mean()
    return m, sig, m - sig
