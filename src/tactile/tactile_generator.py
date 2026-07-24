"""
Tactile-Graphic Description Generator Module
Analyzes figures and outputs embossing-ready SVG specifications.
"""

import svgwrite
from typing import Dict, List, Any, Optional
import re


class TactileGenerator:
    """Generate tactile-graphic SVG from figure images."""
    
    def __init__(self):
        self.svg_config = {
            "width": 800,
            "height": 600,
            "stroke_width": 2,
            "stroke_color": "black",
            "fill_color": "none"
        }
        self.textures = {
            "solid": "solid",
            "dots": "dots",
            "dashes": "dashes",
            "crosshatch": "crosshatch"
        }
    
    def generate(self, figure_data: Dict) -> Dict[str, Any]:
        """
        Generate tactile SVG from figure data.
        
        Args:
            figure_data: Dictionary with figure information
            
        Returns:
            Dictionary with SVG string and specifications
        """
        # Analyze figure
        analysis = self._analyze_figure(figure_data)
        
        # Build SVG
        svg_string = self._build_svg(analysis)
        
        return {
            "svg_string": svg_string,
            "specifications": analysis,
            "figure_id": figure_data.get("id", "unknown")
        }
    
    def _analyze_figure(self, figure_data: Dict) -> Dict:
        """Analyze figure structure."""
        # Extract basic info
        analysis = {
            "type": self._detect_figure_type(figure_data),
            "elements": [],
            "labels": [],
            "dimensions": {
                "width": figure_data.get("width", 800),
                "height": figure_data.get("height", 600)
            }
        }
        
        # Detect elements (simplified)
        if analysis["type"] == "scatter_plot":
            analysis["elements"].append({
                "type": "points",
                "count": 50,
                "texture": "dots"
            })
            analysis["elements"].append({
                "type": "axes",
                "texture": "solid"
            })
        elif analysis["type"] == "bar_chart":
            analysis["elements"].append({
                "type": "bars",
                "count": 5,
                "texture": "solid"
            })
            analysis["elements"].append({
                "type": "axes",
                "texture": "solid"
            })
        elif analysis["type"] == "line_plot":
            analysis["elements"].append({
                "type": "lines",
                "count": 1,
                "texture": "solid"
            })
            analysis["elements"].append({
                "type": "axes",
                "texture": "solid"
            })
        else:
            # Generic figure
            analysis["elements"].append({
                "type": "generic",
                "texture": "solid"
            })
        
        return analysis
    
    def _detect_figure_type(self, figure_data: Dict) -> str:
        """Detect the type of figure."""
        # Simplified detection based on available data
        # In reality, this would use a vision model
        caption = figure_data.get("caption", "").lower()
        
        if "scatter" in caption or "plot" in caption:
            return "scatter_plot"
        elif "bar" in caption:
            return "bar_chart"
        elif "line" in caption:
            return "line_plot"
        elif "histogram" in caption:
            return "histogram"
        elif "schematic" in caption or "diagram" in caption:
            return "schematic"
        else:
            return "generic_figure"
    
    def _build_svg(self, analysis: Dict) -> str:
        """Build SVG string from analysis."""
        dwg = svgwrite.Drawing(
            size=(analysis["dimensions"]["width"], analysis["dimensions"]["height"])
        )
        
        # Add background
        dwg.add(dwg.rect(
            insert=(0, 0),
            size=(analysis["dimensions"]["width"], analysis["dimensions"]["height"]),
            fill="white"
        ))
        
        # Add elements based on analysis
        for element in analysis["elements"]:
            if element["type"] == "axes":
                self._add_axes(dwg, analysis["dimensions"])
            elif element["type"] == "points":
                self._add_points(dwg, analysis["dimensions"], element.get("count", 20))
            elif element["type"] == "bars":
                self._add_bars(dwg, analysis["dimensions"], element.get("count", 5))
            elif element["type"] == "lines":
                self._add_lines(dwg, analysis["dimensions"])
            else:
                self._add_generic(dwg, analysis["dimensions"])
        
        # Add braille label placeholder
        self._add_braille_label(dwg, analysis["dimensions"])
        
        return dwg.tostring()
    
    def _add_axes(self, dwg, dimensions: Dict):
        """Add axes to SVG."""
        width = dimensions["width"]
        height = dimensions["height"]
        margin = 80
        
        # X-axis
        dwg.add(dwg.line(
            start=(margin, height - margin),
            end=(width - margin, height - margin),
            stroke="black",
            stroke_width=2
        ))
        
        # Y-axis
        dwg.add(dwg.line(
            start=(margin, margin),
            end=(margin, height - margin),
            stroke="black",
            stroke_width=2
        ))
        
        # Tick marks
        for i in range(5):
            x = margin + (i * (width - 2 * margin) // 4)
            dwg.add(dwg.line(
                start=(x, height - margin - 10),
                end=(x, height - margin + 5),
                stroke="black",
                stroke_width=1
            ))
            
            y = height - margin - (i * (height - 2 * margin) // 4)
            dwg.add(dwg.line(
                start=(margin - 5, y),
                end=(margin + 10, y),
                stroke="black",
                stroke_width=1
            ))
    
    def _add_points(self, dwg, dimensions: Dict, count: int):
        """Add data points to SVG."""
        import random
        width = dimensions["width"]
        height = dimensions["height"]
        margin = 80
        
        random.seed(42)
        for _ in range(count):
            x = margin + random.randint(10, width - 2 * margin - 10)
            y = margin + random.randint(10, height - 2 * margin - 10)
            dwg.add(dwg.circle(
                center=(x, y),
                r=5,
                fill="black",
                stroke="black",
                stroke_width=1
            ))
    
    def _add_bars(self, dwg, dimensions: Dict, count: int):
        """Add bars to SVG."""
        width = dimensions["width"]
        height = dimensions["height"]
        margin = 80
        
        bar_width = (width - 2 * margin) // (count * 2)
        for i in range(count):
            x = margin + i * (bar_width * 2) + bar_width // 2
            bar_height = (height - 2 * margin) * (i + 1) // (count + 1)
            y = height - margin - bar_height
            dwg.add(dwg.rect(
                insert=(x, y),
                size=(bar_width, bar_height),
                fill="black",
                stroke="black",
                stroke_width=1
            ))
    
    def _add_lines(self, dwg, dimensions: Dict):
        """Add lines to SVG."""
        width = dimensions["width"]
        height = dimensions["height"]
        margin = 80
        
        points = []
        for i in range(10):
            x = margin + i * (width - 2 * margin) // 9
            y = height - margin - (i * (height - 2 * margin) // 9) * 0.7
            points.append((x, y))
        
        dwg.add(dwg.polyline(
            points=points,
            fill="none",
            stroke="black",
            stroke_width=3
        ))
    
    def _add_generic(self, dwg, dimensions: Dict):
        """Add generic shape."""
        width = dimensions["width"]
        height = dimensions["height"]
        
        dwg.add(dwg.rect(
            insert=(50, 50),
            size=(width - 100, height - 100),
            fill="none",
            stroke="black",
            stroke_width=2
        ))
        dwg.add(dwg.text(
            "Tactile Graphic",
            insert=(width // 2 - 50, height // 2),
            fill="black",
            font_size=20
        ))
    
    def _add_braille_label(self, dwg, dimensions: Dict):
        """Add braille label placeholder."""
        width = dimensions["width"]
        height = dimensions["height"]
        
        dwg.add(dwg.text(
            "BRAILLE LABEL",
            insert=(width // 2 - 40, height - 20),
            fill="black",
            font_size=12
        ))
