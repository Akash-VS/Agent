
import streamlit as st
import requests

st.title("Weather Agent")

city = st.text_input("Enter City")

if st.button("Get Weather"):

    api_key = "030b5b8f52032ad80dc1f405e7a11ad7"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        st.write("\n----- Weather Report -----")
        st.write("City:", data["name"])
        st.write("Country:", data["sys"]["country"])
        st.write("Temperature:", data["main"]["temp"], "°C")
        st.write("Feels Like:", data["main"]["feels_like"], "°C")
        st.write("Humidity:", data["main"]["humidity"], "%")
        st.write("Weather:", data["weather"][0]["main"])
        st.write("Description:", data["weather"][0]["description"])
        st.write("Wind Speed:", data["wind"]["speed"], "m/s")
    else:
        st.error("City not found or API key is invalid.")
