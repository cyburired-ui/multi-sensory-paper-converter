import streamlit as st
import os
import json
import zipfile
import io
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
import sys

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the converter
from main import MultiSensoryConverter

st.set_page_config(
    page_title="Multi-Sensory Paper Converter",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1e3c72;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #2a5298;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border-radius: 10px;
        padding: 1rem;
        border-left: 5px solid #28a745;
    }
    .info-box {
        background-color: #d1ecf1;
        border-radius: 10px;
        padding: 1rem;
        border-left: 5px solid #17a2b8;
    }
    .stButton > button {
        width: 100%;
        background-color: #1e3c72;
        color: white;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">📄 Multi-Sensory Paper Converter</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Making STEM Literature Accessible for Blind and Low-Vision Researchers</div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🚀 About")
    st.markdown("""
    This tool converts STEM research papers into:
    - 🎧 **Audio Narration** (spoken equations)
    - 🖐️ **Tactile Graphics** (embossing-ready SVG)
    - 📊 **Figure Summaries** (structured semantic descriptions)
    """)
    st.markdown("---")
    st.markdown("### 📚 Features")
    st.markdown("""
    - ✅ PDF parsing & structure extraction
    - ✅ Equation-to-speech logic
    - ✅ Tactile-graphic generation
    - ✅ Semantic figure summarization
    """)

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    st.success(f"✅ File uploaded: {uploaded_file.name}")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name
    
    if st.button("🚀 Convert PDF"):
        with st.spinner("Processing your PDF..."):
            try:
                output_dir = tempfile.mkdtemp()
                converter = MultiSensoryConverter()
                converter.convert(tmp_path, output_dir)
                
                st.success("✅ Conversion completed!")
                
                # Show report
                report_path = Path(output_dir) / "report.json"
                if report_path.exists():
                    with open(report_path) as f:
                        report = json.load(f)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("📝 Prose", report.get("prose_length", 0))
                    with col2:
                        st.metric("📐 Equations", report.get("equation_count", 0))
                    with col3:
                        st.metric("🖼️ Figures", report.get("figure_count", 0))
                
                # Create ZIP download
                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, 'w') as zip_file:
                    for root, dirs, files in os.walk(output_dir):
                        for file in files:
                            file_path = Path(root) / file
                            arcname = file_path.relative_to(output_dir)
                            zip_file.write(file_path, arcname)
                
                zip_buffer.seek(0)
                st.download_button(
                    label="📥 Download Results (ZIP)",
                    data=zip_buffer,
                    file_name=f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip",
                    mime="application/zip"
                )
                
                shutil.rmtree(output_dir)
                os.unlink(tmp_path)
                
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.markdown("*Built for Accessibility | Generative AI | 2026*")
