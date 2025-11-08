import streamlit as st
from PyPDF2 import PdfWriter
import tempfile
import os

st.set_page_config(page_title="PDF Merger App", page_icon="📚", layout="centered")
st.title("📚 PDF Merger Web App")

st.markdown("Upload multiple PDF files and merge them into one with a single click!")

# File uploader
uploaded_files = st.file_uploader("Upload your PDF files:", type="pdf", accept_multiple_files=True)

# Temporary directory to handle files
if uploaded_files:
    st.write(f"**{len(uploaded_files)} PDF(s) uploaded.**")
    if st.button("Merge PDFs"):
        merger = PdfWriter()
        temp_dir = tempfile.mkdtemp()

        # Save uploaded files temporarily and merge
        for uploaded_file in uploaded_files:
            temp_path = os.path.join(temp_dir, uploaded_file.name)
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.read())
            merger.append(temp_path)

        # Write merged file
        merged_path = os.path.join(temp_dir, "merged.pdf")
        with open(merged_path, "wb") as f:
            merger.write(f)
        merger.close()

        # Offer download
        with open(merged_path, "rb") as merged_file:
            st.download_button(
                label="📥 Download Merged PDF",
                data=merged_file,
                file_name="merged.pdf",
                mime="application/pdf"
            )
        
        st.success("✅ PDFs merged successfully!")

st.markdown("---")
st.caption("Made with ❤️ using Streamlit & PyPDF2")
