import yfinance as yf
import pandas as pd

class NSEMomentumScreener:
    def __init__(self):
        # Professional tip: Always keep your ticker list clean
        self.nifty50 = [
            "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS", "BHARTIARTL.NS",
            "INFY.NS", "ITC.NS", "SBIN.NS", "LICI.NS", "HINDUNILVR.NS",
            "LT.NS", "AXISBANK.NS", "KOTAKBANK.NS", "ADANIENT.NS", "SUNPHARMA.NS"
            # Add more from ind_nifty50list.csv
        ]

    def scan(self, window=20):
        print(f"--- Scanning {len(self.nifty50)} Stocks for {window}-Day Momentum ---")
        results = []
        
        for symbol in self.nifty50:
            try:
                # Fetch 2 months of data to calculate 20-day momentum safely
                data = yf.download(symbol, period="2mo", interval="1d", progress=False)
                if data.empty: continue
                
                # Flatten columns if necessary
                if isinstance(data.columns, pd.MultiIndex):
                    data.columns = data.columns.get_level_values(0)

                # Calculate ROC: (Current / Price n days ago) - 1
                current_price = data['Close'].iloc[-1]
                past_price = data['Close'].iloc[-window]
                momentum = ((current_price - past_price) / past_price) * 100
                
                results.append({'Symbol': symbol, 'Price': round(current_price, 2), 'Momentum': round(momentum, 2)})
            except:
                continue
                
        # Sort by highest momentum
        df = pd.DataFrame(results).sort_values(by='Momentum', ascending=False)
        return df.head(5)

# --- Execution ---
screener = NSEMomentumScreener()
top_picks = screener.scan()

print("\n🚀 TOP 5 MOMENTUM STOCKS (NIFTY 50) 🚀")
print(top_picks.to_string(index=False))