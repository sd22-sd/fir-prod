import streamlit as st
import tempfile
import os
from copy import deepcopy

from main import run_pipeline
from src.output_excel.excel_exporter import json_to_excel

st.set_page_config(page_title="FIR Intelligence", layout="wide")

st.title("FIR Extraction System")

files = st.file_uploader("Upload PDFs", type=["pdf"], accept_multiple_files=True)

if files:
    if st.button("Process"):

        results = []
        progress = st.progress(0)

        for i, file in enumerate(files):

            with st.spinner(f"Processing {file.name}"):

                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(file.read())
                    path = tmp.name

                try:
                    result = run_pipeline(path)
                    results.append(deepcopy(result))

                    st.subheader(file.name)
                    st.json(result)

                finally:
                    os.remove(path)

            progress.progress((i + 1) / len(files))

        st.success("Done")

        excel_path = "output.xlsx"
        json_to_excel(results, excel_path)

        with open(excel_path, "rb") as f:
            st.download_button("Download Excel", f, "fir_data.xlsx")