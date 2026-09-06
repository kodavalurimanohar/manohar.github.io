import requests
import pandas as pd


def get_exchange_rates(base="USD"):
    url = f"https://open.er-api.com/v6/latest/{base}"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print("Error:", response.status_code)
        return None


# Get real-time data
data = get_exchange_rates("USD")

if data:
    rates = data["rates"]

    # Convert API data into a Pandas DataFrame
    df = pd.DataFrame(
        list(rates.items()),
        columns=["Currency", "Rate"]
    )

    print("\n🌍 Real-Time Currency Exchange Rates")
    print("------------------------------------")
    print(df.head(10))

    # Basic analysis
    print("\n📊 Statistics")
    print("Number of currencies:", len(df))
    print("Highest rate:", df["Rate"].max())
    print("Lowest rate:", df["Rate"].min())
    print("Average rate:", df["Rate"].mean())

    # USD → INR
    inr_rate = rates.get("INR")

    print("\n💰 1 USD =", inr_rate, "INR")