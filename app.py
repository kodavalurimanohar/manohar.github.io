import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Real-Time Currency Analyzer",
    page_icon="💱",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("💱 Real-Time Currency Exchange Rate Analyzer")

st.write(
    "Real-time currency analysis, conversion, data processing "
    "and visualization."
)


# =========================================================
# REFRESH BUTTON
# =========================================================

if st.button("🔄 Refresh Live Data"):
    st.rerun()


# =========================================================
# FETCH REAL-TIME DATA
# =========================================================

url = "https://open.er-api.com/v6/latest/USD"

try:

    response = requests.get(url, timeout=10)

    if response.status_code == 200:

        data = response.json()

        if data.get("result") == "success":

            rates = data["rates"]

            updated_time = datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

            st.info(
                f"🕐 Last updated: {updated_time}"
            )


            # =================================================
            # RAW DATA
            # =================================================

            currencies = [
                "INR",
                "EUR",
                "GBP",
                "JPY",
                "AUD",
                "CAD"
            ]

            values = [
                rates.get(currency)
                for currency in currencies
            ]


            # =================================================
            # CREATE DATAFRAME
            # =================================================

            df = pd.DataFrame({
                "Currency": currencies,
                "Exchange Rate": values
            })


            # =================================================
            # DATA CLEANING
            # =================================================

            # Remove missing values
            df = df.dropna()

            # Remove duplicate currencies
            df = df.drop_duplicates(
                subset=["Currency"]
            )

            # Make sure exchange rate is numeric
            df["Exchange Rate"] = pd.to_numeric(
                df["Exchange Rate"],
                errors="coerce"
            )

            # Remove invalid values
            df = df[
                df["Exchange Rate"] > 0
            ]


            # =================================================
            # DATA TRANSFORMATION
            # =================================================

            # Round exchange rates
            df["Exchange Rate"] = df[
                "Exchange Rate"
            ].round(4)


            # =================================================
            # KEY METRICS
            # =================================================

            st.subheader("📊 Key Statistics")

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "🇮🇳 USD → INR",
                    f"₹{rates['INR']:.2f}"
                )

            with col2:

                st.metric(
                    "🇪🇺 USD → EUR",
                    f"{rates['EUR']:.4f}"
                )

            with col3:

                st.metric(
                    "🇬🇧 USD → GBP",
                    f"{rates['GBP']:.4f}"
                )

            with col4:

                st.metric(
                    "💱 Currencies Available",
                    len(rates)
                )


            # =================================================
            # CURRENCY CONVERTER
            # =================================================

            st.subheader("💰 Currency Converter")

            col1, col2, col3 = st.columns(3)

            with col1:

                amount = st.number_input(
                    "Enter Amount",
                    min_value=0.01,
                    value=1000.0,
                    step=100.0
                )

            with col2:

                from_currency = st.selectbox(
                    "From Currency",
                    [
                        "INR",
                        "USD",
                        "EUR",
                        "GBP",
                        "JPY",
                        "AUD",
                        "CAD"
                    ]
                )

            with col3:

                to_currency = st.selectbox(
                    "To Currency",
                    [
                        "USD",
                        "INR",
                        "EUR",
                        "GBP",
                        "JPY",
                        "AUD",
                        "CAD"
                    ]
                )


            # =================================================
            # CONVERSION
            # =================================================

            if from_currency == to_currency:

                converted_amount = amount

            elif from_currency == "USD":

                converted_amount = (
                    amount * rates[to_currency]
                )

            elif to_currency == "USD":

                converted_amount = (
                    amount / rates[from_currency]
                )

            else:

                amount_in_usd = (
                    amount / rates[from_currency]
                )

                converted_amount = (
                    amount_in_usd * rates[to_currency]
                )


            st.success(
                f"💵 {amount:,.2f} {from_currency} = "
                f"{converted_amount:,.2f} {to_currency}"
            )


            # =================================================
            # CLEANED DATA TABLE
            # =================================================

            st.subheader("🧹 Cleaned Exchange Rate Data")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )


            # =================================================
            # BAR CHART
            # =================================================

            st.subheader("📊 Currency Comparison")

            fig = px.bar(
                df,
                x="Currency",
                y="Exchange Rate",
                title="USD Exchange Rates"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


            # =================================================
            # STATISTICAL ANALYSIS
            # =================================================

            st.subheader("📈 Statistical Analysis")

            highest_rate = df[
                "Exchange Rate"
            ].max()

            lowest_rate = df[
                "Exchange Rate"
            ].min()

            average_rate = df[
                "Exchange Rate"
            ].mean()


            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Highest Rate",
                    f"{highest_rate:.4f}"
                )

            with col2:

                st.metric(
                    "Lowest Rate",
                    f"{lowest_rate:.4f}"
                )

            with col3:

                st.metric(
                    "Average Rate",
                    f"{average_rate:.4f}"
                )


            # =================================================
            # HISTORICAL DATA
            # =================================================

            st.divider()

            st.subheader(
                "📈 7-Day USD → INR Historical Trend"
            )

            historical_dates = []
            historical_rates = []

            end_date = datetime.now().date()

            start_date = (
                end_date - timedelta(days=7)
            )

            current_date = start_date


            while current_date <= end_date:

                date_string = current_date.strftime(
                    "%Y-%m-%d"
                )

                historical_url = (
                    f"https://api.frankfurter.app/"
                    f"{date_string}?from=USD&to=INR"
                )

                try:

                    historical_response = (
                        requests.get(
                            historical_url,
                            timeout=10
                        )
                    )

                    if historical_response.status_code == 200:

                        historical_data = (
                            historical_response.json()
                        )

                        if "rates" in historical_data:

                            historical_dates.append(
                                date_string
                            )

                            historical_rates.append(
                                historical_data[
                                    "rates"
                                ]["INR"]
                            )

                except requests.exceptions.RequestException:

                    pass


                current_date += timedelta(days=1)


            # =================================================
            # HISTORICAL DATAFRAME
            # =================================================

            historical_df = pd.DataFrame({
                "Date": historical_dates,
                "USD → INR": historical_rates
            })


            # =================================================
            # HISTORICAL DATA CLEANING
            # =================================================

            if not historical_df.empty:

                historical_df = (
                    historical_df.dropna()
                )

                historical_df = (
                    historical_df.drop_duplicates()
                )

                historical_df["Date"] = pd.to_datetime(
                    historical_df["Date"]
                )

                historical_df["USD → INR"] = pd.to_numeric(
                    historical_df["USD → INR"],
                    errors="coerce"
                )

                historical_df = historical_df[
                    historical_df["USD → INR"] > 0
                ]


                # =================================================
                # HISTORICAL TRANSFORMATION
                # =================================================

                historical_df["USD → INR"] = (
                    historical_df["USD → INR"].round(2)
                )


                # =================================================
                # DISPLAY HISTORICAL DATA
                # =================================================

                st.subheader(
                    "📅 Historical Exchange Rate Data"
                )

                st.dataframe(
                    historical_df,
                    use_container_width=True,
                    hide_index=True
                )


                # =================================================
                # LINE CHART
                # =================================================

                historical_fig = px.line(
                    historical_df,
                    x="Date",
                    y="USD → INR",
                    markers=True,
                    title="7-Day USD → INR Trend"
                )

                historical_fig.update_layout(
                    xaxis_title="Date",
                    yaxis_title="1 USD in INR"
                )

                st.plotly_chart(
                    historical_fig,
                    use_container_width=True
                )


                # =================================================
                # TREND ANALYSIS
                # =================================================

                first_rate = (
                    historical_df[
                        "USD → INR"
                    ].iloc[0]
                )

                latest_rate = (
                    historical_df[
                        "USD → INR"
                    ].iloc[-1]
                )

                change = (
                    latest_rate - first_rate
                )

                percentage_change = (
                    change / first_rate
                ) * 100


                st.subheader(
                    "📌 7-Day Trend Analysis"
                )

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Starting Rate",
                        f"₹{first_rate:.2f}"
                    )

                with col2:

                    st.metric(
                        "Latest Rate",
                        f"₹{latest_rate:.2f}"
                    )

                with col3:

                    st.metric(
                        "Change",
                        f"{percentage_change:.2f}%"
                    )


            else:

                st.warning(
                    "Historical data could not be loaded."
                )


            # =================================================
            # PROJECT INFORMATION
            # =================================================

            st.divider()

            st.subheader("📚 Project Information")

            st.write(
                """
                **Project:** Real-Time Currency Exchange Rate
                Analysis & Visualization

                **Data Collection:** Real-time currency API

                **Data Cleaning:**
                - Removed missing values
                - Removed duplicate records
                - Converted values to numeric format
                - Removed invalid exchange rates

                **Data Transformation:**
                - Rounded exchange rates
                - Converted dates into datetime format
                - Calculated percentage change

                **Visualization:**
                - Bar chart
                - Historical line chart
                - Statistical metrics
                """
            )


            # =================================================
            # SOURCE
            # =================================================

            st.caption(
                "Real-time source: ExchangeRate-API | "
                "Historical source: Frankfurter API | "
                "Base Currency: USD"
            )


        else:

            st.error(
                "Currency API returned an unsuccessful response."
            )

    else:

        st.error(
            f"Unable to fetch currency data. "
            f"Status Code: {response.status_code}"
        )


except requests.exceptions.RequestException as e:

    st.error(
        f"Internet/API connection error: {e}")