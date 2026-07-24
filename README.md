# Multi-Sensory Paper Converter

### Making STEM Literature Accessible for Blind and Low-Vision Researchers

---

## Overview

The Multi-Sensory Paper Converter is an automated pipeline that converts STEM research papers into a multi-sensory package for blind and low-vision (BLV) researchers.

**It transforms PDFs into:**
- Audio Narration (spoken equations with mathematical structure)
- Tactile Graphics (embossing-ready SVG specifications)
- Figure Summaries (structured semantic descriptions)

---

## Problem Statement

Current OCR pipelines and screen readers treat technical PDFs as undifferentiated streams. Equations are read symbol-by-symbol with no mathematical structure. Figures are skipped or reduced to generic alt-text.

No existing tool integrates audio equation narration, tactile-graphic production, and semantic figure summarization into a single automated pipeline.

---

## Features

- PDF Parsing - Extracts text, equations, figures, tables, and captions
- Equation-to-Speech - Converts LaTeX to spoken mathematical logic
- Tactile Graphics - Generates embossing-ready SVG specifications
- Figure Summaries - Creates structured semantic figure descriptions
- Audio Output - Generates MP3 files for all spoken content
- Web Interface - Easy-to-use Streamlit app for upload and conversion
- Batch Download - All outputs packaged in a single ZIP file

---

## Technical Architecture

Input PDF -> Document Parsing -> (Equation-to-Speech | Tactile Graphics | Figure Summaries) -> Output Package

The output package contains:
- Audio narration with spoken equation logic
- Tactile SVG files for embossing
- Structured figure summaries in JSON format

---

## Technology Stack

- PDF Parsing: PyMuPDF (fitz), pdfplumber
- Equation Extraction: LaTeX pattern matching
- Tactile Graphics: svgwrite
- Audio Generation: gTTS
- Web Interface: Streamlit
- Deployment: Streamlit Cloud
- Language: Python 3.10+

---

## Installation and Usage

### Local Setup

Clone the repository:
git clone https://github.com/cyburired-ui/multi-sensory-paper-converter.git
cd multi-sensory-paper-converter

Create virtual environment:
python -m venv venv
source venv/bin/activate  (On Windows: venv\Scripts\activate)

Install dependencies:
pip install -r requirements.txt

Run the web app:
streamlit run app.py

### Command Line Usage

python main.py path/to/paper.pdf -o ./output

### Web Interface (Recommended)

Open the deployed app:
https://multi-sensory-paper-converter.streamlit.app

Upload a STEM research paper (PDF)
Click Convert PDF
Download the results ZIP file

---

## Output Structure

output/
├── prose.txt
├── equations.json
├── summaries.json
├── report.json
├── audio/
│   ├── equation_1.mp3
│   ├── equation_2.mp3
│   └── summary_1.mp3
└── tactile_svgs/
    ├── figure_1.svg
    └── figure_2.svg

---

## Expected Outcomes

- Validated Multi-Sensory Conversion Pipeline
- Benchmark Corpus of Annotated STEM Papers
- Deployable Accessibility Tool for BLV Researchers
- Evaluated Fidelity Against Human-Produced Alternatives

---

## Reference

Palani, H., Adnin, R., and Nagar, S. (2025). Kanak: Automating the Generation of Accessible STEM Materials for Blind and Low-vision Students. Proceedings of the 37th Australian Conference on Human-Computer Interaction, 287-299. https://doi.org/10.1145/3764687.3764694

---

## License

This project is licensed under the MIT License.

---

## Author

cyburired-ui

---

Built for Accessibility | Generative AI | 2026
