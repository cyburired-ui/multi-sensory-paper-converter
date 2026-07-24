"""
Enhanced PDF Parser Module
Extracts text, equations, figures, tables, and captions with high accuracy.
"""

import fitz
import pdfplumber
import re
import io
from PIL import Image
from typing import Dict, List, Any, Optional, Tuple
from collections import defaultdict


class PDFParser:
    """Advanced PDF parser with comprehensive extraction capabilities."""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = None
        self.content = {
            "prose": "",
            "equations": [],
            "figures": [],
            "tables": [],
            "captions": [],
            "metadata": {},
            "pages": []
        }
        
        # Equation patterns
        self.equation_patterns = [
            r'\$\$[^\$]+\$\$',  # Display math
            r'\$[^\$]+\$',      # Inline math
            r'\\begin\{equation\}.*?\\end\{equation\}',
            r'\\begin\{align\}.*?\\end\{align\}',
            r'\\begin\{eqnarray\}.*?\\end\{eqnarray\}',
            r'\\begin\{gather\}.*?\\end\{gather\}',
            r'\\begin\{multline\}.*?\\end\{multline\}',
            r'\\begin\{split\}.*?\\end\{split\}',
            r'\\\[.*?\\\]',     # Display math alternative
            r'\\\(.*?\\\)',     # Inline math alternative
            r'[a-zA-Z]\s*=\s*[0-9a-zA-Z\+\-\*\/\(\)\^]+',  # Simple equations
        ]
        
        # Caption patterns
        self.caption_patterns = [
            r'(?:Figure|Fig\.)\s*(\d+)\s*[:\.]\s*([^\n]+)',
            r'(?:Table|Tab\.)\s*(\d+)\s*[:\.]\s*([^\n]+)',
            r'(?:Scheme|Sche\.)\s*(\d+)\s*[:\.]\s*([^\n]+)',
        ]
    
    def parse(self) -> Dict[str, Any]:
        """Parse the PDF and return structured content."""
        print("  📄 Opening PDF...")
        
        try:
            # Open with PyMuPDF
            self.doc = fitz.open(self.pdf_path)
            
            # Extract metadata
            self.content["metadata"] = {
                "pages": len(self.doc),
                "title": self.doc.metadata.get("title", ""),
                "author": self.doc.metadata.get("author", ""),
                "subject": self.doc.metadata.get("subject", ""),
                "creator": self.doc.metadata.get("creator", ""),
                "producer": self.doc.metadata.get("producer", ""),
                "creation_date": self.doc.metadata.get("creationDate", ""),
            }
            
            print(f"  📚 Document has {len(self.doc)} pages")
            
            # Process each page
            full_text = ""
            for page_num, page in enumerate(self.doc):
                print(f"    📃 Processing page {page_num + 1}/{len(self.doc)}...")
                
                # Get text
                text = page.get_text()
                full_text += text + "\n\n"
                
                # Extract images
                self._extract_figures(page, page_num)
                
                # Store page content
                self.content["pages"].append({
                    "number": page_num + 1,
                    "text": text,
                    "figures": len(page.get_images(full=True)),
                })
            
            self.doc.close()
            
            # Extract tables using pdfplumber
            print("  📊 Extracting tables...")
            with pdfplumber.open(self.pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    tables = page.extract_tables()
                    if tables:
                        for table in tables:
                            if table and len(table) > 0:
                                self.content["tables"].append({
                                    "page": page_num + 1,
                                    "data": table,
                                    "rows": len(table),
                                    "columns": len(table[0]) if table else 0
                                })
            
            # Extract equations
            print("  📐 Extracting equations...")
            self._extract_equations(full_text)
            
            # Extract captions
            print("  🏷️  Extracting captions...")
            self._extract_captions(full_text)
            
            # Clean prose
            print("  📝 Cleaning prose...")
            self.content["prose"] = self._clean_text(full_text)
            
            print(f"  ✅ Done! Found:")
            print(f"     - {len(self.content['equations'])} equations")
            print(f"     - {len(self.content['figures'])} figures")
            print(f"     - {len(self.content['tables'])} tables")
            print(f"     - {len(self.content['captions'])} captions")
            
            return self.content
            
        except Exception as e:
            print(f"  ❌ Error parsing PDF: {e}")
            return self.content
    
    def _extract_figures(self, page, page_num: int):
        """Extract images/figures from a page with metadata."""
        images = page.get_images(full=True)
        for img_index, img in enumerate(images):
            try:
                # Extract image data
                xref = img[0]
                base_image = self.doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # Get image dimensions
                pix = fitz.Pixmap(self.doc, xref)
                width = pix.width
                height = pix.height
                pix = None
                
                self.content["figures"].append({
                    "page": page_num + 1,
                    "index": img_index + 1,
                    "xref": xref,
                    "width": width,
                    "height": height,
                    "format": image_ext,
                    "size_bytes": len(image_bytes),
                    "image_data": image_bytes,
                })
            except Exception as e:
                # Fallback: store without image data
                self.content["figures"].append({
                    "page": page_num + 1,
                    "index": img_index + 1,
                    "width": img[2] if len(img) > 2 else 0,
                    "height": img[3] if len(img) > 3 else 0,
                })
    
    def _extract_equations(self, text: str):
        """Extract equations using multiple patterns."""
        equations_set = set()  # Use set to avoid duplicates
        
        for pattern in self.equation_patterns:
            matches = re.findall(pattern, text, re.DOTALL | re.MULTILINE)
            for match in matches:
                # Clean the equation
                clean_eq = self._clean_equation(match)
                if clean_eq and len(clean_eq) > 2:
                    equations_set.add(clean_eq)
        
        # Convert to list and sort by length (shorter first)
        for eq in sorted(equations_set, key=len):
            self.content["equations"].append({
                "latex": eq,
                "type": self._detect_equation_type(eq),
            })
    
    def _clean_equation(self, eq: str) -> str:
        """Clean an equation string."""
        # Remove common noise
        eq = re.sub(r'^\$\$|\$\$$', '', eq)
        eq = re.sub(r'^\$|\$$', '', eq)
        eq = re.sub(r'^\\\(|\\\)$', '', eq)
        eq = re.sub(r'^\\\[|\\\]$', '', eq)
        eq = re.sub(r'^\\begin\{[^}]+\}|\\end\{[^}]+\}$', '', eq)
        eq = eq.strip()
        
        # Remove empty braces
        eq = re.sub(r'\{\}', '', eq)
        
        return eq
    
    def _detect_equation_type(self, eq: str) -> str:
        """Detect the type of equation."""
        if "frac" in eq:
            return "fraction"
        elif "sum" in eq:
            return "summation"
        elif "int" in eq:
            return "integral"
        elif "sqrt" in eq:
            return "square_root"
        elif "=" in eq:
            return "equality"
        else:
            return "expression"
    
    def _extract_captions(self, text: str):
        """Extract figure and table captions with metadata."""
        for pattern in self.caption_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE | re.MULTILINE)
            for match in matches:
                # match is a tuple (number, caption_text)
                if len(match) >= 2:
                    caption_text = match[1].strip()
                    # Remove trailing dots and spaces
                    caption_text = re.sub(r'\.$', '', caption_text)
                    self.content["captions"].append({
                        "number": match[0],
                        "text": caption_text,
                        "type": "figure" if "Figure" in pattern or "Fig" in pattern else "table"
                    })
    
    def _clean_text(self, text: str) -> str:
        """Clean prose text by removing equations and extra whitespace."""
        # Remove all types of equations
        for pattern in self.equation_patterns:
            text = re.sub(pattern, '', text, flags=re.DOTALL)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\n+', '\n', text)
        
        return text.strip()
    
    def get_figure_images(self) -> List[Tuple[int, Image.Image]]:
        """Extract figures as PIL Images for processing."""
        images = []
        for fig in self.content["figures"]:
            if "image_data" in fig:
                try:
                    img = Image.open(io.BytesIO(fig["image_data"]))
                    images.append((fig["page"], img))
                except Exception:
                    pass
        return images
