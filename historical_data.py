import requests
import pandas as pd
from datetime import datetime, timedelta


def get_historical_rates():

    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=7)

    dates = []
    rates = []

    current_date = start_date

    while current_date <= end_date:

        date_string = current_date.strftime("%Y-%m-%d")

        url = (
            f"https://api.frankfurter.app/"
            f"{date_string}?from=USD&to=INR"
        )

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            if "rates" in data:

                dates.append(date_string)
                rates.append(data["rates"]["INR"])

        current_date += timedelta(days=1)


    df = pd.DataFrame({
        "Date": dates,
        "USD_INR": rates
    })

    return df


# Test
df = get_historical_rates()

print(df)