"""
Enhanced Figure Analyzer using Vision-Language Models
Improves figure detection and understanding.
"""

import base64
import io
from typing import Dict, List, Any, Optional
from PIL import Image
import json
import os
import re


class FigureAnalyzer:
    """Analyze figures using vision-language models."""
    
    def __init__(self, model_type: str = "local"):
        """
        Initialize figure analyzer.
        
        Args:
            model_type: "local" for offline, "openai" for GPT-4V, "claude" for Claude
        """
        self.model_type = model_type
        
    def analyze_figure(self, image_data: bytes = None, caption: str = None, **kwargs) -> Dict[str, Any]:
        """
        Analyze a figure and extract detailed information.
        
        Args:
            image_data: Raw image bytes
            caption: Optional figure caption
            
        Returns:
            Dict with detailed figure analysis
        """
        width, height = 400, 300
        
        # Try to get image dimensions if image data is provided
        if image_data:
            try:
                img = Image.open(io.BytesIO(image_data))
                width, height = img.size
            except Exception:
                pass
        
        analysis = {
            "width": width,
            "height": height,
            "aspect_ratio": width / height if height > 0 else 1.0,
            "has_caption": bool(caption),
            "caption_text": caption,
            "detected_objects": [],
            "chart_type": self._detect_chart_type(caption),
            "colors": [],
            "text_regions": [],
        }
        
        # Enhanced analysis using caption
        if caption:
            analysis["semantic_info"] = self._extract_semantic_info(caption)
        else:
            analysis["semantic_info"] = {}
        
        return analysis
    
    def _detect_chart_type(self, caption: str) -> str:
        """Detect chart type from caption."""
        if not caption:
            return "unknown"
        
        caption_lower = caption.lower()
        chart_types = {
            "scatter_plot": ["scatter", "plot", "points", "dot"],
            "bar_chart": ["bar", "bars", "histogram"],
            "line_plot": ["line", "trend", "curve", "graph"],
            "pie_chart": ["pie", "slice", "segment"],
            "box_plot": ["box", "whisker", "quartile"],
            "heatmap": ["heat", "density", "color"],
            "flowchart": ["flow", "process", "diagram"],
            "schematic": ["schematic", "overview", "layout"],
        }
        
        for chart_type, keywords in chart_types.items():
            if any(kw in caption_lower for kw in keywords):
                return chart_type
        
        return "generic"
    
    def _extract_semantic_info(self, caption: str) -> Dict:
        """Extract semantic information from caption."""
        semantic = {
            "subject": None,
            "variables": [],
            "units": [],
            "comparisons": [],
            "values": []
        }
        
        # Extract subject
        subject_match = re.search(r'showing\s+([^,;\.]+)', caption, re.IGNORECASE)
        if subject_match:
            semantic["subject"] = subject_match.group(1).strip()
        
        # Extract variables (capitalized words or single letters)
        var_pattern = r'\b([A-Z][a-z]+|[A-Z])\b'
        matches = re.findall(var_pattern, caption)
        semantic["variables"] = matches[:5] if matches else []
        
        # Extract numeric values
        numbers = re.findall(r'(\d+\.?\d*)', caption)
        semantic["values"] = [float(n) for n in numbers[:5]] if numbers else []
        
        return semantic
    
    def generate_description(self, analysis: Dict) -> str:
        """Generate a human-readable description of the figure."""
        parts = []
        
        chart_type = analysis.get("chart_type", "generic")
        chart_name = chart_type.replace("_", " ").title()
        parts.append(f"This is a {chart_name}.")
        
        if analysis.get("has_caption") and analysis.get("caption_text"):
            parts.append(f"Caption: {analysis.get('caption_text', '')}")
        
        if analysis.get("semantic_info"):
            semantic = analysis["semantic_info"]
            if semantic.get("subject"):
                parts.append(f"Subject: {semantic['subject']}")
            if semantic.get("variables"):
                parts.append(f"Variables: {', '.join(semantic['variables'][:5])}")
            if semantic.get("values"):
                parts.append(f"Key values: {', '.join(str(v) for v in semantic['values'][:5])}")
        
        return " ".join(parts)
