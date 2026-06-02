import ccxt, pandas as pd, ta
okx = ccxt.okx()
TOP_PAIRS=['BTC/USDT','ETH/USDT','SOL/USDT','XRP/USDT','DOGE/USDT']
def analyze(symbol):
    try:
        ohlcv=okx.fetch_ohlcv(symbol,timeframe='1h',limit=50)
        df=pd.DataFrame(ohlcv,columns=['time','open','high','low','close','volume'])
        price=df['close'].iloc[-1]
        support=df['low'].tail(20).min()
        resistance=df['high'].tail(20).max()
        rsi=ta.momentum.RSIIndicator(df['close'],window=14).rsi().iloc[-1]
        signal='WAIT'
        if price<=support*1.01 and rsi<45: signal='BUY'
        elif price>=resistance*0.99 and rsi>65: signal='SELL'
        return {'symbol':symbol,'price':round(price,6),'support':round(support,6),'resistance':round(resistance,6),'rsi':round(float(rsi),2),'signal':signal}
    except Exception:
        return None
