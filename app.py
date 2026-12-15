import streamlit as st
import requests

url = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

response = requests.get(url)
data = response.json()
data = dict(data[0])

st.title("Astronomical Picture of the Day!")
st.subheader(data["title"])

if data["media_type"] == "image":
    st.image(data["hdurl"] or data["url"])
else:
    st.video(data["url"])

st.caption(f"Date: {data["date"]}")
st.caption(f"Image Credit and Copyright : {data["credit"]}",
           unsafe_allow_html=True)

st.markdown(
    data["explanation"],
    unsafe_allow_html=True,
)