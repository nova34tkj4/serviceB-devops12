import sys
# Third-party dependencies (must be installed first)
import requests
from tabulate import tabulate

def fetch_crypto_prices():
    """Fetches real-time cryptocurrency data from a public API."""
    url = "https://coingecko.com"
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum,cardano,solana",
        "order": "market_cap_desc"
    }
    
    try:
        # Utilizing the 'requests' dependency
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        sys.exit(1)

def main():
    print("Fetching live market data...")
    data = fetch_crypto_prices()
    
    # Process data into rows for the table
    table_rows = []
    for coin in data:
        table_rows.append([
            coin["name"],
            coin["symbol"].upper(),
            f"${coin['current_price']:,}",
            f"{coin['price_change_percentage_24h']:.2f}%"
        ])
    
    # Utilizing the 'tabulate' dependency to display formatted output
    headers = ["Asset Name", "Ticker", "Price (USD)", "24h Change"]
    print("\n" + tabulate(table_rows, headers=headers, tablefmt="grid"))

if __name__ == "__main__":
    main()
