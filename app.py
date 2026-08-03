import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(
    page_title="Excel File Merger",
    page_icon="📂",
    layout="wide"
)

# Show banner image
st.image("background.png", use_container_width=True)

uploaded_files = st.file_uploader(
    "Upload Excel Files",
    type=["xlsx"],
    accept_multiple_files=True
)
