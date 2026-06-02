import time
from dotenv import load_dotenv
from scanner import TOP_PAIRS, analyze
from discord_webhook import send_discord
load_dotenv()
while True:
    try:
        msg='🚀 SUPPORT & RESISTANCE SIGNALS (1H)\n\n'
        for pair in TOP_PAIRS:
            data=analyze(pair)
            if not data or data['signal']=='WAIT':
                continue
            emoji='🟢' if data['signal']=='BUY' else '🔴'
            msg += f"{emoji} {data['signal']} SIGNAL\nCoin: {data['symbol']}\nPrice: {data['price']}\nSupport: {data['support']}\nResistance: {data['resistance']}\nRSI: {data['rsi']}\n\n"
        send_discord(msg)
        print('sent')
    except Exception as e:
        print(e)
    time.sleep(3600)
