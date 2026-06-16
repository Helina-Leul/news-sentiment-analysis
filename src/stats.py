import numpy as np, pandas as pd
def daily_return(close): return close.pct_change()*100
def pearson(x, y):
    s = pd.concat([x,y], axis=1).dropna()
    return s.corr().iloc[0,1]
def sharpe(returns, rf=0):
    r = returns.dropna()
    return np.sqrt(252)*(r.mean()-rf)/r.std()
