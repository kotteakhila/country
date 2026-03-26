import streamlit as st  # To create webpage
import requests  # To call API

st.title("🌍 Country Info App")

# Input for country name
country = st.text_input("Enter Country Name:")

# Button to fetch info
if st.button("Get Info"):
    if not country.strip():
        st.warning("Please enter a country name.")
    else:
        url = f"https://restcountries.com/v3.1/name/{country}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            for c in data:
                st.subheader(c["name"]["common"])
                st.write("**Capital:**", c.get("capital", ["N/A"])[0])
                st.write("**Population:**", c.get("population", "N/A"))
                st.write("**Region:**", c.get("region", "N/A"))
                st.write("**Subregion:**", c.get("subregion", "N/A"))
                st.write("**Languages:**", ", ".join(c.get("languages", {}).values()))
                st.write("**Currencies:**", ", ".join([v['name'] for v in c.get("currencies", {}).values()]))
                st.image(c["flags"]["png"])
                st.write("---")
        else:
            st.error("Country not found!")

