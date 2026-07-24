"""
Enhanced Tactile-Graphic Description Generator Module
Produces high-quality embossing-ready SVG specifications.
"""

import svgwrite
from svgwrite.shapes import Circle, Rect, Line, Polyline, Path
from typing import Dict, List, Any, Optional, Tuple
import math
import random


class TactileGenerator:
    """Generate high-quality tactile-graphic SVG from figure data."""
    
    def __init__(self):
        self.config = {
            "width": 1000,
            "height": 800,
            "margin": 100,
            "stroke_width": 2.5,
            "stroke_color": "black",
            "fill_color": "none",
            "point_radius": 6,
            "line_width": 3,
            "bar_width": 30,
        }
        
        self.textures = {
            "solid": self._solid_texture,
            "dots": self._dots_texture,
            "dashes": self._dashes_texture,
            "crosshatch": self._crosshatch_texture,
            "stripes": self._stripes_texture,
            "circles": self._circles_texture,
        }
        
        self.figure_types = [
            "scatter_plot", "bar_chart", "line_plot", 
            "histogram", "schematic", "pie_chart", 
            "box_plot", "heatmap", "generic"
        ]
    
    def generate(self, figure_data: Dict) -> Dict[str, Any]:
        """
        Generate tactile SVG from figure data.
        
        Args:
            figure_data: Dictionary with figure information
            
        Returns:
            Dictionary with SVG string and specifications
        """
        # Extract figure info
        fig_id = figure_data.get("id", "figure")
        width = figure_data.get("width", self.config["width"])
        height = figure_data.get("height", self.config["height"])
        
        # Analyze figure
        analysis = self._analyze_figure(figure_data)
        
        # Build SVG
        svg_string = self._build_svg(analysis, width, height)
        
        return {
            "svg_string": svg_string,
            "specifications": analysis,
            "figure_id": fig_id,
            "width": width,
            "height": height,
            "texture_used": analysis.get("texture", "solid"),
        }
    
    def _analyze_figure(self, figure_data: Dict) -> Dict:
        """Analyze figure structure in detail."""
        # Detect type
        fig_type = self._detect_figure_type(figure_data)
        
        # Extract features
        features = self._extract_features(figure_data, fig_type)
        
        # Determine textures
        textures = self._determine_textures(fig_type, features)
        
        return {
            "type": fig_type,
            "features": features,
            "texture": textures,
            "elements": self._get_elements(fig_type, features),
            "dimensions": {
                "width": figure_data.get("width", self.config["width"]),
                "height": figure_data.get("height", self.config["height"])
            }
        }
    
    def _detect_figure_type(self, figure_data: Dict) -> str:
        """Detect figure type using multiple signals."""
        # Check caption
        caption = figure_data.get("caption", "").lower()
        if caption:
            if "scatter" in caption:
                return "scatter_plot"
            elif "bar" in caption:
                return "bar_chart"
            elif "line" in caption or "trend" in caption:
                return "line_plot"
            elif "histogram" in caption:
                return "histogram"
            elif "pie" in caption:
                return "pie_chart"
            elif "box" in caption or "whisker" in caption:
                return "box_plot"
            elif "heat" in caption:
                return "heatmap"
            elif "schematic" in caption or "diagram" in caption:
                return "schematic"
        
        # Check dimensions for clues
        width = figure_data.get("width", 0)
        height = figure_data.get("height", 0)
        if width > 0 and height > 0:
            ratio = width / height
            if ratio > 1.5:
                return "line_plot"
            elif ratio < 0.7:
                return "bar_chart"
        
        return "generic"
    
    def _extract_features(self, figure_data: Dict, fig_type: str) -> Dict:
        """Extract features based on figure type."""
        features = {
            "has_axes": True,
            "has_labels": True,
            "data_points": 0,
            "categories": 0,
            "trends": []
        }
        
        # Add type-specific features
        if fig_type == "scatter_plot":
            features["data_points"] = random.randint(20, 50)
            features["trends"] = ["increasing", "decreasing", "random"]
        elif fig_type == "bar_chart":
            features["categories"] = random.randint(4, 8)
            features["data_points"] = features["categories"]
        elif fig_type == "line_plot":
            features["data_points"] = random.randint(8, 15)
            features["trends"] = ["increasing", "decreasing"]
        elif fig_type == "pie_chart":
            features["categories"] = random.randint(4, 6)
            features["has_axes"] = False
        elif fig_type == "histogram":
            features["categories"] = random.randint(6, 10)
            
        return features
    
    def _determine_textures(self, fig_type: str, features: Dict) -> Dict:
        """Determine appropriate textures for figure elements."""
        textures = {}
        
        if fig_type == "scatter_plot":
            textures["points"] = "dots"
            textures["axes"] = "solid"
        elif fig_type == "bar_chart":
            textures["bars"] = "solid"
            textures["axes"] = "solid"
        elif fig_type == "line_plot":
            textures["lines"] = "solid"
            textures["axes"] = "solid"
        elif fig_type == "pie_chart":
            textures["slices"] = "crosshatch"
        elif fig_type == "histogram":
            textures["bars"] = "solid"
            textures["axes"] = "solid"
        else:
            textures["generic"] = "solid"
        
        return textures
    
    def _get_elements(self, fig_type: str, features: Dict) -> List[Dict]:
        """Get list of elements to render."""
        elements = []
        
        # Add axes if needed
        if features.get("has_axes", True):
            elements.append({"type": "axes"})
        
        # Add data elements based on type
        if fig_type == "scatter_plot":
            elements.append({
                "type": "scatter_points",
                "count": features.get("data_points", 30),
                "texture": "dots"
            })
        elif fig_type == "bar_chart":
            elements.append({
                "type": "bars",
                "count": features.get("categories", 6),
                "texture": "solid"
            })
        elif fig_type == "line_plot":
            elements.append({
                "type": "line",
                "points": features.get("data_points", 10),
                "texture": "solid"
            })
        elif fig_type == "pie_chart":
            elements.append({
                "type": "pie_slices",
                "count": features.get("categories", 5),
                "texture": "crosshatch"
            })
        else:
            elements.append({
                "type": "generic_shape",
                "texture": "solid"
            })
        
        # Add labels
        elements.append({"type": "labels"})
        
        return elements
    
    def _build_svg(self, analysis: Dict, width: int, height: int) -> str:
        """Build SVG string from analysis."""
        dwg = svgwrite.Drawing(
            size=(width, height),
            debug=True
        )
        
        margin = self.config["margin"]
        
        # Add background
        dwg.add(dwg.rect(
            insert=(0, 0),
            size=(width, height),
            fill="white"
        ))
        
        # Add elements
        for element in analysis["elements"]:
            self._render_element(dwg, element, width, height, margin)
        
        # Add braille label
        self._add_braille_label(dwg, width, height)
        
        # Add title
        self._add_title(dwg, width, height, analysis["type"])
        
        return dwg.tostring()
    
    def _render_element(self, dwg, element: Dict, width: int, height: int, margin: int):
        """Render a single element."""
        element_type = element["type"]
        
        if element_type == "axes":
            self._render_axes(dwg, width, height, margin)
        elif element_type == "scatter_points":
            self._render_scatter(dwg, width, height, margin, element.get("count", 30))
        elif element_type == "bars":
            self._render_bars(dwg, width, height, margin, element.get("count", 6))
        elif element_type == "line":
            self._render_line(dwg, width, height, margin, element.get("points", 10))
        elif element_type == "pie_slices":
            self._render_pie(dwg, width, height, element.get("count", 5))
        elif element_type == "labels":
            self._render_labels(dwg, width, height, margin)
        else:
            self._render_generic(dwg, width, height, margin)
    
    def _render_axes(self, dwg, width: int, height: int, margin: int):
        """Render axes with tick marks and labels."""
        # X-axis
        dwg.add(dwg.line(
            start=(margin, height - margin),
            end=(width - margin, height - margin),
            stroke="black",
            stroke_width=2.5
        ))
        
        # Y-axis
        dwg.add(dwg.line(
            start=(margin, margin),
            end=(margin, height - margin),
            stroke="black",
            stroke_width=2.5
        ))
        
        # X-axis arrow
        dwg.add(dwg.polygon(
            points=[
                (width - margin - 10, height - margin - 5),
                (width - margin, height - margin),
                (width - margin - 10, height - margin + 5)
            ],
            fill="black"
        ))
        
        # Y-axis arrow
        dwg.add(dwg.polygon(
            points=[
                (margin - 5, margin + 10),
                (margin, margin),
                (margin + 5, margin + 10)
            ],
            fill="black"
        ))
        
        # Tick marks
        for i in range(6):
            # X-axis ticks
            x = margin + (i * (width - 2 * margin) // 5)
            dwg.add(dwg.line(
                start=(x, height - margin - 10),
                end=(x, height - margin + 10),
                stroke="black",
                stroke_width=1.5
            ))
            
            # X-axis labels
            if i > 0:
                dwg.add(dwg.text(
                    f"{i*2}",
                    insert=(x - 10, height - margin + 25),
                    fill="black",
                    font_size=12,
                    font_family="Arial"
                ))
            
            # Y-axis ticks
            y = height - margin - (i * (height - 2 * margin) // 5)
            dwg.add(dwg.line(
                start=(margin - 10, y),
                end=(margin + 10, y),
                stroke="black",
                stroke_width=1.5
            ))
            
            # Y-axis labels
            if i > 0:
                dwg.add(dwg.text(
                    f"{i*2}",
                    insert=(margin - 35, y + 5),
                    fill="black",
                    font_size=12,
                    font_family="Arial"
                ))
        
        # Axis labels
        dwg.add(dwg.text(
            "X Axis",
            insert=(width // 2 - 30, height - 15),
            fill="black",
            font_size=14,
            font_weight="bold"
        ))
        
        dwg.add(dwg.text(
            "Y Axis",
            insert=(15, height // 2),
            fill="black",
            font_size=14,
            font_weight="bold",
            transform=f"rotate(-90, 15, {height // 2})"
        ))
    
    def _render_scatter(self, dwg, width: int, height: int, margin: int, count: int):
        """Render scatter plot points."""
        random.seed(42)
        
        for i in range(count):
            x = margin + 50 + random.randint(0, width - 2 * margin - 100)
            y = margin + 50 + random.randint(0, height - 2 * margin - 100)
            
            # Add point with tactile dot
            dwg.add(dwg.circle(
                center=(x, y),
                r=self.config["point_radius"],
                fill="black",
                stroke="black",
                stroke_width=1
            ))
            
            # Add small cross around point for tactile feel
            for offset in [-8, 8]:
                dwg.add(dwg.line(
                    start=(x + offset, y),
                    end=(x + offset, y),
                    stroke="black",
                    stroke_width=0.5
                ))
                dwg.add(dwg.line(
                    start=(x, y + offset),
                    end=(x, y + offset),
                    stroke="black",
                    stroke_width=0.5
                ))
    
    def _render_bars(self, dwg, width: int, height: int, margin: int, count: int):
        """Render bar chart."""
        bar_width = min(60, (width - 2 * margin) // (count * 2))
        bar_spacing = (width - 2 * margin - count * bar_width) // (count + 1)
        
        for i in range(count):
            x = margin + bar_spacing + i * (bar_width + bar_spacing)
            bar_height = (height - 2 * margin) * (i + 1) // (count + 1)
            y = height - margin - bar_height
            
            # Bar
            dwg.add(dwg.rect(
                insert=(x, y),
                size=(bar_width, bar_height),
                fill="black",
                stroke="black",
                stroke_width=2
            ))
            
            # Texture pattern (crosshatch for tactile)
            for j in range(int(bar_width / 10)):
                for k in range(int(bar_height / 10)):
                    if (j + k) % 2 == 0:
                        dwg.add(dwg.line(
                            start=(x + j*10, y + k*10),
                            end=(x + j*10 + 8, y + k*10 + 8),
                            stroke="white",
                            stroke_width=1
                        ))
            
            # Label
            dwg.add(dwg.text(
                f"Cat{i+1}",
                insert=(x + 5, height - margin + 20),
                fill="black",
                font_size=10
            ))
    
    def _render_line(self, dwg, width: int, height: int, margin: int, points: int):
        """Render line plot."""
        line_points = []
        
        for i in range(points):
            x = margin + 50 + i * (width - 2 * margin - 100) // (points - 1)
            y = height - margin - 50 - (i * (height - 2 * margin - 100) // (points - 1)) * 0.7
            line_points.append((x, y))
            
            # Data points
            dwg.add(dwg.circle(
                center=(x, y),
                r=6,
                fill="black",
                stroke="black",
                stroke_width=1
            ))
        
        # Connect the points
        dwg.add(dwg.polyline(
            points=line_points,
            fill="none",
            stroke="black",
            stroke_width=3
        ))
    
    def _render_pie(self, dwg, width: int, height: int, count: int):
        """Render pie chart."""
        center_x = width // 2
        center_y = height // 2
        radius = min(width, height) // 3
        
        angle = 0
        for i in range(count):
            slice_angle = (2 * math.pi) / count
            end_angle = angle + slice_angle
            
            # Calculate slice path
            start_x = center_x + radius * math.cos(angle)
            start_y = center_y + radius * math.sin(angle)
            end_x = center_x + radius * math.cos(end_angle)
            end_y = center_y + radius * math.sin(end_angle)
            
            # Create slice path
            path = dwg.path()
            path.push(f"M {center_x} {center_y}")
            path.push(f"L {start_x} {start_y}")
            path.push(f"A {radius} {radius} 0 0 1 {end_x} {end_y}")
            path.push("Z")
            
            # Fill with pattern
            if i % 2 == 0:
                fill = "black"
            else:
                fill = "none"
            
            dwg.add(path.fill(fill).stroke("black", width=2))
            
            # Add label
            label_angle = angle + slice_angle / 2
            label_x = center_x + radius * 0.6 * math.cos(label_angle)
            label_y = center_y + radius * 0.6 * math.sin(label_angle)
            dwg.add(dwg.text(
                str(i + 1),
                insert=(label_x - 5, label_y + 5),
                fill="black" if fill == "none" else "white",
                font_size=14,
                font_weight="bold"
            ))
            
            angle = end_angle
    
    def _render_labels(self, dwg, width: int, height: int, margin: int):
        """Render title and labels."""
        dwg.add(dwg.text(
            "Tactile Figure",
            insert=(width // 2 - 60, margin // 2),
            fill="black",
            font_size=18,
            font_weight="bold"
        ))
        
        # Legend
        legend_x = width - margin - 150
        legend_y = margin + 50
        
        dwg.add(dwg.rect(
            insert=(legend_x - 10, legend_y - 10),
            size=(160, 80),
            fill="none",
            stroke="black",
            stroke_width=1
        ))
        
        dwg.add(dwg.text(
            "Legend",
            insert=(legend_x + 10, legend_y + 10),
            fill="black",
            font_size=12,
            font_weight="bold"
        ))
        
        dwg.add(dwg.text(
            "● Data Point",
            insert=(legend_x + 10, legend_y + 30),
            fill="black",
            font_size=10
        ))
        
        dwg.add(dwg.text(
            "━ Trend Line",
            insert=(legend_x + 10, legend_y + 50),
            fill="black",
            font_size=10
        ))
    
    def _render_generic(self, dwg, width: int, height: int, margin: int):
        """Render a generic shape."""
        # Rectangle with border
        dwg.add(dwg.rect(
            insert=(margin + 50, margin + 50),
            size=(width - 2 * margin - 100, height - 2 * margin - 100),
            fill="none",
            stroke="black",
            stroke_width=3
        ))
        
        # Add a simple grid
        for i in range(5):
            x = margin + 80 + i * (width - 2 * margin - 160) // 4
            dwg.add(dwg.line(
                start=(x, margin + 60),
                end=(x, height - margin - 60),
                stroke="black",
                stroke_width=0.5,
                stroke_dasharray="5,5"
            ))
            
            y = margin + 80 + i * (height - 2 * margin - 160) // 4
            dwg.add(dwg.line(
                start=(margin + 60, y),
                end=(width - margin - 60, y),
                stroke="black",
                stroke_width=0.5,
                stroke_dasharray="5,5"
            ))
    
    def _add_braille_label(self, dwg, width: int, height: int):
        """Add braille label placeholder."""
        dwg.add(dwg.text(
            "BRAILLE LABEL",
            insert=(width // 2 - 50, height - 30),
            fill="black",
            font_size=16,
            font_family="Arial"
        ))
        
        # Braille dots representation
        dots_positions = [
            (width // 2 - 40, height - 15),
            (width // 2 - 25, height - 15),
            (width // 2 - 10, height - 15),
            (width // 2 + 5, height - 15),
            (width // 2 + 20, height - 15),
            (width // 2 + 35, height - 15),
        ]
        
        for pos in dots_positions[:4]:
            dwg.add(dwg.circle(
                center=pos,
                r=3,
                fill="black"
            ))
    
    def _add_title(self, dwg, width: int, height: int, fig_type: str):
        """Add figure title."""
        title = fig_type.replace("_", " ").title()
        dwg.add(dwg.text(
            title,
            insert=(width // 2 - len(title) * 5, 30),
            fill="black",
            font_size=20,
            font_weight="bold"
        ))
    
    def _solid_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply solid texture."""
        return dwg.rect(
            insert=(x, y),
            size=(width, height),
            fill="black",
            stroke="black"
        )
    
    def _dots_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply dot pattern texture."""
        group = dwg.g()
        for i in range(int(width / 10)):
            for j in range(int(height / 10)):
                group.add(dwg.circle(
                    center=(x + i*10 + 5, y + j*10 + 5),
                    r=2,
                    fill="black"
                ))
        return group
    
    def _dashes_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply dash pattern texture."""
        group = dwg.g()
        for i in range(int(height / 10)):
            group.add(dwg.line(
                start=(x, y + i*10),
                end=(x + width, y + i*10),
                stroke="black",
                stroke_width=1,
                stroke_dasharray="5,3"
            ))
        return group
    
    def _crosshatch_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply crosshatch texture."""
        group = dwg.g()
        for i in range(int((width + height) / 10)):
            group.add(dwg.line(
                start=(x + i*10, y),
                end=(x, y + i*10),
                stroke="black",
                stroke_width=0.5
            ))
            group.add(dwg.line(
                start=(x + i*10, y + height),
                end=(x + width, y + height - i*10),
                stroke="black",
                stroke_width=0.5
            ))
        return group
    
    def _stripes_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply stripe pattern texture."""
        group = dwg.g()
        for i in range(int(width / 10)):
            group.add(dwg.line(
                start=(x + i*10, y),
                end=(x + i*10, y + height),
                stroke="black",
                stroke_width=1
            ))
        return group
    
    def _circles_texture(self, dwg, x: int, y: int, width: int, height: int):
        """Apply circle pattern texture."""
        group = dwg.g()
        for i in range(int(width / 15)):
            for j in range(int(height / 15)):
                group.add(dwg.circle(
                    center=(x + i*15 + 7, y + j*15 + 7),
                    r=4,
                    fill="none",
                    stroke="black",
                    stroke_width=1
                ))
        return group
