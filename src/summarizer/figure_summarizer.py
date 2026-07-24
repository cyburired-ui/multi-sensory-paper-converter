"""
Semantic Figure Summarization Engine Module
Generates structured summaries of figures including axes, trends, and key data points.
"""

from typing import Dict, List, Any, Optional
import re


class FigureSummarizer:
    """Generate semantic summaries of figures."""
    
    def __init__(self):
        self.figure_types = ["scatter_plot", "bar_chart", "line_plot", "histogram", "schematic", "generic"]
    
    def summarize(self, figure_data: Dict, caption: str = None) -> Dict[str, Any]:
        """
        Generate semantic summary of a figure.
        
        Args:
            figure_data: Dictionary with figure information
            caption: Figure caption text (optional)
            
        Returns:
            Dictionary with structured summary
        """
        # Detect figure type
        fig_type = self._detect_figure_type(figure_data, caption)
        
        # Extract axes information
        axes = self._extract_axes(figure_data, caption)
        
        # Detect trends
        trends = self._detect_trends(figure_data, caption)
        
        # Extract key data points
        key_points = self._extract_key_points(figure_data, caption)
        
        # Extract statistical significance
        significance = self._extract_statistical_significance(caption)
        
        # Generate summary text
        summary_text = self._generate_summary_text(
            fig_type, axes, trends, key_points, significance
        )
        
        return {
            "figure_type": fig_type,
            "axes": axes,
            "trends": trends,
            "key_points": key_points,
            "statistical_significance": significance,
            "summary_text": summary_text,
            "caption": caption
        }
    
    def _detect_figure_type(self, figure_data: Dict, caption: str) -> str:
        """Detect the type of figure."""
        if caption:
            caption_lower = caption.lower()
            if "scatter" in caption_lower:
                return "scatter_plot"
            elif "bar" in caption_lower:
                return "bar_chart"
            elif "line" in caption_lower or "trend" in caption_lower:
                return "line_plot"
            elif "histogram" in caption_lower:
                return "histogram"
            elif "schematic" in caption_lower or "diagram" in caption_lower:
                return "schematic"
        
        # Default
        return "generic_figure"
    
    def _extract_axes(self, figure_data: Dict, caption: str) -> Dict:
        """Extract axes information from caption."""
        axes = {"x": None, "y": None, "x_unit": None, "y_unit": None}
        
        if caption:
            # Try to extract axis information from caption
            # Example: "Figure 1: X-axis (Time in seconds) vs Y-axis (Temperature in °C)"
            x_match = re.search(r'X[- ]axis[:\s]*([^,;]+)', caption, re.IGNORECASE)
            y_match = re.search(r'Y[- ]axis[:\s]*([^,;]+)', caption, re.IGNORECASE)
            
            if x_match:
                axes["x"] = x_match.group(1).strip()
            if y_match:
                axes["y"] = y_match.group(1).strip()
            
            # Try to extract units
            unit_match = re.search(r'in\s+([^,;]+)', caption, re.IGNORECASE)
            if unit_match:
                unit = unit_match.group(1).strip()
                if axes["x"]:
                    axes["x_unit"] = unit
                if axes["y"]:
                    axes["y_unit"] = unit
        
        return axes
    
    def _detect_trends(self, figure_data: Dict, caption: str) -> List[Dict]:
        """Detect trends in the figure."""
        trends = []
        
        if caption:
            caption_lower = caption.lower()
            
            # Look for trend keywords
            if "increasing" in caption_lower or "increase" in caption_lower:
                trends.append({"direction": "increasing", "description": "Data shows an increasing trend"})
            if "decreasing" in caption_lower or "decrease" in caption_lower:
                trends.append({"direction": "decreasing", "description": "Data shows a decreasing trend"})
            if "stable" in caption_lower or "constant" in caption_lower:
                trends.append({"direction": "stable", "description": "Data remains stable"})
            if "peak" in caption_lower or "maximum" in caption_lower:
                trends.append({"direction": "peak", "description": "Data shows a peak"})
            if "minimum" in caption_lower or "lowest" in caption_lower:
                trends.append({"direction": "minimum", "description": "Data shows a minimum"})
        
        # Default if no trends found
        if not trends:
            trends.append({"direction": "unknown", "description": "No clear trend detected"})
        
        return trends
    
    def _extract_key_points(self, figure_data: Dict, caption: str) -> List[Dict]:
        """Extract key data points from caption."""
        key_points = []
        
        if caption:
            # Look for numerical values
            numbers = re.findall(r'(\d+\.?\d*)', caption)
            if numbers:
                for i, num in enumerate(numbers[:3]):  # Limit to 3 points
                    key_points.append({
                        "value": float(num),
                        "description": f"Data point {i+1}: {num}"
                    })
        
        return key_points
    
    def _extract_statistical_significance(self, caption: str) -> Optional[Dict]:
        """Extract statistical significance markers."""
        if caption:
            caption_lower = caption.lower()
            
            significance = {}
            
            # Look for p-values
            p_match = re.search(r'p\s*[<>=]\s*(\d+\.?\d*)', caption_lower)
            if p_match:
                significance["p_value"] = float(p_match.group(1))
            
            # Look for significance stars
            if "**" in caption or "p < 0.01" in caption_lower:
                significance["significance_level"] = "high"
            elif "*" in caption or "p < 0.05" in caption_lower:
                significance["significance_level"] = "medium"
            
            if significance:
                return significance
        
        return None
    
    def _generate_summary_text(self, fig_type: str, axes: Dict, trends: List, 
                               key_points: List, significance: Dict) -> str:
        """Generate human-readable summary text."""
        parts = []
        
        # Figure type
        parts.append(f"This is a {fig_type.replace('_', ' ')}.")
        
        # Axes
        if axes.get("x"):
            parts.append(f"The x-axis shows {axes['x']}.")
        if axes.get("y"):
            parts.append(f"The y-axis shows {axes['y']}.")
        
        # Trends
        for trend in trends:
            if trend["direction"] != "unknown":
                parts.append(f"{trend['description']}.")
        
        # Key points
        if key_points:
            points_str = ", ".join([p["description"] for p in key_points[:3]])
            parts.append(f"Key values: {points_str}.")
        
        # Significance
        if significance:
            if significance.get("p_value"):
                parts.append(f"Statistically significant (p = {significance['p_value']}).")
            elif significance.get("significance_level") == "high":
                parts.append("Highly statistically significant.")
            elif significance.get("significance_level") == "medium":
                parts.append("Statistically significant.")
        
        return " ".join(parts)
