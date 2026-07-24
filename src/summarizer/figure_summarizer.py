"""
Enhanced Semantic Figure Summarization Engine
Generates comprehensive structured summaries of figures.
"""

from typing import Dict, List, Any, Optional, Tuple
import re
from collections import defaultdict


class FigureSummarizer:
    """Generate comprehensive semantic summaries of figures."""
    
    def __init__(self):
        self.figure_types = {
            "scatter_plot": ["scatter", "plot", "points"],
            "bar_chart": ["bar", "bars", "histogram"],
            "line_plot": ["line", "trend", "curve"],
            "pie_chart": ["pie", "slice", "segment"],
            "box_plot": ["box", "whisker", "quartile"],
            "heatmap": ["heat", "density", "color"],
            "schematic": ["schematic", "diagram", "overview"],
            "flowchart": ["flow", "chart", "process"],
            "generic": ["figure", "image", "illustration"]
        }
        
        self.trend_keywords = {
            "increasing": ["increase", "rise", "grow", "up", "higher", "ascend"],
            "decreasing": ["decrease", "fall", "drop", "down", "lower", "descend"],
            "stable": ["stable", "constant", "flat", "steady", "unchanged"],
            "peak": ["peak", "maximum", "max", "highest", "top"],
            "valley": ["valley", "minimum", "min", "lowest", "bottom"],
            "cyclic": ["cycle", "periodic", "seasonal", "pattern"],
            "exponential": ["exponential", "fast", "rapid", "accelerate"],
            "logarithmic": ["logarithmic", "slow", "decelerate"],
        }
    
    def summarize(self, figure_data: Dict, caption: str = None) -> Dict[str, Any]:
        """Generate comprehensive semantic summary of a figure."""
        fig_type = self._detect_figure_type(figure_data, caption)
        axes = self._extract_axes(figure_data, caption)
        trends = self._detect_trends(figure_data, caption)
        key_points = self._extract_key_points(figure_data, caption)
        significance = self._extract_statistical_significance(caption)
        relationships = self._extract_relationships(caption)
        context = self._extract_context(caption)
        
        summary_text = self._generate_summary_text(
            fig_type, axes, trends, key_points, significance, relationships, context
        )
        
        summary_bullets = self._generate_summary_bullets(
            fig_type, axes, trends, key_points, significance
        )
        
        return {
            "figure_type": fig_type,
            "axes": axes,
            "trends": trends,
            "key_points": key_points,
            "statistical_significance": significance,
            "relationships": relationships,
            "context": context,
            "summary_text": summary_text,
            "summary_bullets": summary_bullets,
            "caption": caption,
            "confidence": self._calculate_confidence(caption, fig_type),
            "recommended_actions": self._get_recommended_actions(fig_type),
        }
    
    def _detect_figure_type(self, figure_data: Dict, caption: str) -> str:
        if not caption:
            return "generic"
        
        caption_lower = caption.lower()
        for fig_type, keywords in self.figure_types.items():
            if any(keyword in caption_lower for keyword in keywords):
                return fig_type
        return "generic"
    
    def _extract_axes(self, figure_data: Dict, caption: str) -> Dict:
        axes = {
            "x": {"label": None, "unit": None, "range": None, "scale": None},
            "y": {"label": None, "unit": None, "range": None, "scale": None}
        }
        
        if not caption:
            return axes
        
        caption_lower = caption.lower()
        
        x_patterns = [r'x[- ]axis[:\s]*([^,;\.]+)', r'against\s+([^,;]+)', r'versus\s+([^,;]+)']
        for pattern in x_patterns:
            match = re.search(pattern, caption_lower)
            if match:
                axes["x"]["label"] = match.group(1).strip()
                break
        
        y_patterns = [r'y[- ]axis[:\s]*([^,;\.]+)']
        for pattern in y_patterns:
            match = re.search(pattern, caption_lower)
            if match:
                axes["y"]["label"] = match.group(1).strip()
                break
        
        return axes
    
    def _detect_trends(self, figure_data: Dict, caption: str) -> List[Dict]:
        trends = []
        if not caption:
            return [{"direction": "unknown", "context": "No clear trend detected", "confidence": "low"}]
        
        caption_lower = caption.lower()
        for trend_type, keywords in self.trend_keywords.items():
            for keyword in keywords:
                if keyword in caption_lower:
                    trends.append({
                        "direction": trend_type,
                        "context": f"Shows {keyword} trend",
                        "confidence": "medium"
                    })
                    break
        
        if not trends:
            trends.append({"direction": "unknown", "context": "No clear trend detected", "confidence": "low"})
        
        return trends
    
    def _extract_key_points(self, figure_data: Dict, caption: str) -> List[Dict]:
        key_points = []
        if not caption:
            return key_points
        
        number_pattern = r'(\d+\.?\d*)\s*([a-zA-Z]+)?'
        matches = re.findall(number_pattern, caption)
        
        for i, (value, unit) in enumerate(matches[:5]):
            try:
                key_points.append({
                    "value": float(value),
                    "unit": unit if unit else "unknown",
                    "description": f"Data point {i+1}: {value}{' ' + unit if unit else ''}",
                })
            except ValueError:
                continue
        
        return key_points
    
    def _extract_statistical_significance(self, caption: str) -> Optional[Dict]:
        if not caption:
            return None
        
        caption_lower = caption.lower()
        significance = {}
        
        p_match = re.search(r'p\s*[<>=]\s*(\d+\.?\d*)', caption_lower)
        if p_match:
            try:
                significance["p_value"] = float(p_match.group(1))
            except ValueError:
                pass
        
        if "**" in caption or "p < 0.01" in caption_lower:
            significance["significance_level"] = "high"
        elif "*" in caption or "p < 0.05" in caption_lower:
            significance["significance_level"] = "medium"
        elif "significant" in caption_lower:
            significance["significance_level"] = "significant"
        
        return significance if significance else None
    
    def _extract_relationships(self, caption: str) -> List[Dict]:
        relationships = []
        if not caption:
            return relationships
        
        caption_lower = caption.lower()
        patterns = [
            r'([a-zA-Z]+)\s+and\s+([a-zA-Z]+)\s+are\s+([a-zA-Z]+)',
            r'([a-zA-Z]+)\s+increases\s+with\s+([a-zA-Z]+)',
            r'([a-zA-Z]+)\s+decreases\s+with\s+([a-zA-Z]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, caption_lower)
            if match:
                groups = match.groups()
                if len(groups) >= 2:
                    relationships.append({
                        "type": "connection",
                        "entities": list(groups[:2]),
                        "description": match.group(0),
                    })
        
        return relationships
    
    def _extract_context(self, caption: str) -> Dict:
        context = {"subject": None, "conditions": [], "comparisons": [], "time_period": None}
        
        if not caption:
            return context
        
        caption_lower = caption.lower()
        
        subject_match = re.search(r'showing\s+([^,;\.]+)', caption_lower)
        if subject_match:
            context["subject"] = subject_match.group(1).strip()
        
        condition_matches = re.findall(r'under\s+([^,;\.]+)', caption_lower)
        context["conditions"] = [c.strip() for c in condition_matches]
        
        return context
    
    def _generate_summary_text(self, fig_type: str, axes: Dict, trends: List,
                               key_points: List, significance: Dict,
                               relationships: List, context: Dict) -> str:
        parts = []
        
        fig_type_readable = fig_type.replace("_", " ").title()
        parts.append(f"This is a {fig_type_readable}.")
        
        if context.get("subject"):
            parts.append(f"It shows {context['subject']}.")
        
        x_label = axes.get("x", {}).get("label")
        y_label = axes.get("y", {}).get("label")
        if x_label and y_label:
            parts.append(f"The x-axis shows {x_label}, and the y-axis shows {y_label}.")
        elif x_label:
            parts.append(f"The x-axis shows {x_label}.")
        
        trend_descriptions = [t["context"] for t in trends if t["direction"] != "unknown"]
        if trend_descriptions:
            parts.append("Data shows: " + ", ".join(trend_descriptions[:2]) + ".")
        
        if key_points:
            point_desc = [p["description"] for p in key_points[:3]]
            if point_desc:
                parts.append("Key values: " + ", ".join(point_desc) + ".")
        
        if significance:
            if significance.get("p_value"):
                parts.append(f"Statistically significant (p = {significance['p_value']}).")
            elif significance.get("significance_level") == "high":
                parts.append("Highly statistically significant.")
            elif significance.get("significance_level") == "medium":
                parts.append("Statistically significant.")
        
        if relationships:
            for rel in relationships[:2]:
                parts.append(f"{rel['description'].capitalize()}.")
        
        if context.get("conditions"):
            parts.append(f"Conditions: {', '.join(context['conditions'][:3])}.")
        
        return " ".join(parts)
    
    def _generate_summary_bullets(self, fig_type: str, axes: Dict, trends: List,
                                   key_points: List, significance: Dict) -> List[str]:
        bullets = []
        bullets.append(f"Type: {fig_type.replace('_', ' ').title()}")
        
        x_label = axes.get("x", {}).get("label")
        y_label = axes.get("y", {}).get("label")
        if x_label or y_label:
            bullets.append(f"Axes: {x_label or 'N/A'} vs {y_label or 'N/A'}")
        
        trend_str = ", ".join([t["direction"] for t in trends if t["direction"] != "unknown"])
        if trend_str:
            bullets.append(f"Trends: {trend_str}")
        
        if key_points:
            values = [str(p.get("value", "")) for p in key_points[:3] if p.get("value")]
            if values:
                bullets.append(f"Key values: {', '.join(values)}")
        
        if significance:
            if significance.get("p_value"):
                bullets.append(f"Significance: p = {significance['p_value']}")
            elif significance.get("significance_level"):
                bullets.append(f"Significance: {significance['significance_level']}")
        
        return bullets
    
    def _calculate_confidence(self, caption: str, fig_type: str) -> str:
        score = 0
        
        if fig_type != "generic":
            score += 1
        if caption:
            score += 1
            if len(caption) > 50:
                score += 1
            if caption and ("p" in caption or "significant" in caption.lower()):
                score += 1
            if caption and any(kw in caption.lower() for kw in ["increase", "decrease", "trend"]):
                score += 1
        
        if score >= 4:
            return "high"
        elif score >= 2:
            return "medium"
        else:
            return "low"
    
    def _get_recommended_actions(self, fig_type: str) -> List[str]:
        actions = []
        
        if fig_type in ["scatter_plot", "line_plot"]:
            actions.append("Consider adding a trend line for clarity")
            actions.append("Highlight key data points")
        elif fig_type == "bar_chart":
            actions.append("Order bars by value for better readability")
        elif fig_type == "pie_chart":
            actions.append("Order slices by size")
        elif fig_type == "heatmap":
            actions.append("Add explicit color legend")
        
        actions.append("Ensure all axes are clearly labeled")
        actions.append("Provide a descriptive caption")
        
        return actions
