"""
Equation-to-Speech Logic Module
Converts LaTeX equations into spoken mathematical logic.
"""

import re
from typing import Dict, List, Optional


class EquationToSpeech:
    """Convert LaTeX equations to spoken narration."""
    
    def __init__(self):
        self.symbol_map = {
            "alpha": "alpha",
            "beta": "beta",
            "gamma": "gamma",
            "delta": "delta",
            "epsilon": "epsilon",
            "zeta": "zeta",
            "eta": "eta",
            "theta": "theta",
            "iota": "iota",
            "kappa": "kappa",
            "lambda": "lambda",
            "mu": "mu",
            "nu": "nu",
            "xi": "xi",
            "omicron": "omicron",
            "pi": "pi",
            "rho": "rho",
            "sigma": "sigma",
            "tau": "tau",
            "upsilon": "upsilon",
            "phi": "phi",
            "chi": "chi",
            "psi": "psi",
            "omega": "omega",
            "sum": "summation of",
            "int": "integral of",
            "frac": "fraction",
            "sqrt": "square root of",
            "infty": "infinity",
            "times": "times",
            "div": "divided by",
            "pm": "plus or minus",
            "geq": "greater than or equal to",
            "leq": "less than or equal to",
            "neq": "not equal to",
            "approx": "approximately",
            "rightarrow": "approaches",
            "leftarrow": "from",
        }
    
    def convert(self, equation_latex: str) -> Dict[str, str]:
        """
        Convert LaTeX equation to spoken narration.
        
        Args:
            equation_latex: LaTeX string of the equation
            
        Returns:
            Dictionary with spoken_text and structured_logic
        """
        # Clean the equation
        cleaned = self._clean_latex(equation_latex)
        
        # Parse structure
        parsed = self._parse_structure(cleaned)
        
        # Generate spoken text
        spoken = self._generate_spoken(parsed)
        
        return {
            "spoken_text": spoken,
            "structured_logic": self._get_structured_logic(parsed),
            "latex_original": equation_latex
        }
    
    def _clean_latex(self, latex: str) -> str:
        """Remove LaTeX formatting commands."""
        # Remove math mode delimiters
        latex = re.sub(r'^\$+|\$+$', '', latex)
        latex = re.sub(r'^\\\(|\\\)$', '', latex)
        latex = re.sub(r'^\\\[|\\\]$', '', latex)
        return latex.strip()
    
    def _parse_structure(self, latex: str) -> Dict:
        """Parse the LaTeX structure."""
        # Identify equation type
        eq_type = "simple"
        if "\\frac" in latex:
            eq_type = "fraction"
        if "\\sum" in latex:
            eq_type = "summation"
        if "\\int" in latex:
            eq_type = "integral"
        if "\\sqrt" in latex:
            eq_type = "square_root"
        
        # Extract components
        components = self._extract_components(latex)
        
        return {
            "type": eq_type,
            "components": components,
            "original": latex
        }
    
    def _extract_components(self, latex: str) -> List[str]:
        """Extract individual components from equation."""
        # Replace LaTeX commands with spoken equivalents
        text = latex
        for symbol, spoken in self.symbol_map.items():
            text = text.replace(f"\\{symbol}", spoken)
        
        # Remove remaining braces and commands
        text = re.sub(r'\\[a-zA-Z]+', '', text)
        text = re.sub(r'[{}]', '', text)
        
        # Split by common operators
        components = re.split(r'([+\-*/=])', text)
        return [c.strip() for c in components if c.strip()]
    
    def _generate_spoken(self, parsed: Dict) -> str:
        """Generate spoken narration from parsed structure."""
        components = parsed["components"]
        eq_type = parsed["type"]
        
        if eq_type == "fraction":
            return self._speak_fraction(components)
        elif eq_type == "summation":
            return self._speak_summation(components)
        elif eq_type == "integral":
            return self._speak_integral(components)
        elif eq_type == "square_root":
            return self._speak_square_root(components)
        else:
            return " ".join(components)
    
    def _speak_fraction(self, components: List[str]) -> str:
        """Speak a fraction."""
        return f"fraction with numerator {components[0]} over denominator {components[1]}"
    
    def _speak_summation(self, components: List[str]) -> str:
        """Speak a summation."""
        return f"summation of {components[0]}"
    
    def _speak_integral(self, components: List[str]) -> str:
        """Speak an integral."""
        return f"integral of {components[0]}"
    
    def _speak_square_root(self, components: List[str]) -> str:
        """Speak a square root."""
        return f"square root of {components[0]}"
    
    def _get_structured_logic(self, parsed: Dict) -> str:
        """Get structured logic breakdown."""
        return f"Type: {parsed['type']}\nComponents: {', '.join(parsed['components'])}"
