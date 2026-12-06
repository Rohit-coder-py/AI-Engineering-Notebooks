import streamlit as st
import numpy as np
import pandas as pd
import os


st.write("Book to Audio Podcast")


file  = st.file_uploader("Enter any book  pdf : ")


if file:
    st.success("Book Uploaded Suceesfully")
    
else:
    st.warning("Not any Book Uploaded")