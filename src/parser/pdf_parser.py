"""
PDF Parser Module
Extracts text, equations, figures, tables, and captions from PDFs.
"""

import fitz  # PyMuPDF
import pdfplumber
import re
from typing import Dict, List, Any, Optional


class PDFParser:
    """Parse PDF and extract structured content."""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = None
        self.content = {
            "prose": [],
            "equations": [],
            "figures": [],
            "tables": [],
            "captions": []
        }
    
    def parse(self) -> Dict[str, Any]:
        """Parse the PDF and return structured content."""
        try:
            # Open PDF with PyMuPDF
            self.doc = fitz.open(self.pdf_path)
            
            # Extract text and identify equations
            full_text = ""
            for page_num, page in enumerate(self.doc):
                text = page.get_text()
                full_text += text + "\n"
                
                # Extract images/figures
                self._extract_figures(page, page_num)
            
            # Close document
            self.doc.close()
            
            # Open with pdfplumber for table extraction
            with pdfplumber.open(self.pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    # Extract tables
                    tables = page.extract_tables()
                    if tables:
                        for table in tables:
                            self.content["tables"].append({
                                "page": page_num,
                                "data": table
                            })
            
            # Parse equations from text
            self._extract_equations(full_text)
            
            # Extract captions
            self._extract_captions(full_text)
            
            # Store prose (text without equations)
            self.content["prose"] = self._clean_text(full_text)
            
            return self.content
            
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return self.content
    
    def _extract_figures(self, page, page_num: int):
        """Extract images/figures from a page."""
        images = page.get_images(full=True)
        for img_index, img in enumerate(images):
            self.content["figures"].append({
                "page": page_num,
                "index": img_index,
                "xref": img[0],
                "width": img[2],
                "height": img[3]
            })
    
    def _extract_equations(self, text: str):
        """Extract equations using regex patterns."""
        # Common equation patterns
        patterns = [
            r'\$[^\$]+\$',  # Inline math: $equation$
            r'\$\$[^\$]+\$\$',  # Display math: $$equation$$
            r'\\begin\{equation\}.*?\\end\{equation\}',  # LaTeX equation
            r'\\begin\{align\}.*?\\end\{align\}',  # LaTeX align
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.DOTALL)
            for match in matches:
                self.content["equations"].append({
                    "latex": match,
                    "type": "latex"
                })
    
    def _extract_captions(self, text: str):
        """Extract figure and table captions."""
        # Common caption patterns
        patterns = [
            r'Figure\s+\d+[\.:]\s*([^\n]+)',
            r'Fig\.\s+\d+[\.:]\s*([^\n]+)',
            r'Table\s+\d+[\.:]\s*([^\n]+)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                self.content["captions"].append(match.strip())
    
    def _clean_text(self, text: str) -> str:
        """Clean text by removing equations and extra whitespace."""
        # Remove LaTeX equations
        text = re.sub(r'\$\$[^\$]+\$\$', '', text)
        text = re.sub(r'\$[^\$]+\$', '', text)
        text = re.sub(r'\\begin\{equation\}.*?\\end\{equation\}', '', text, flags=re.DOTALL)
        
        # Clean whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
