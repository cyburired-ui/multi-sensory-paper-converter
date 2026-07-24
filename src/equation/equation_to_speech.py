"""
Enhanced Equation-to-Speech Logic Module
Converts LaTeX equations into natural spoken mathematical narration.
"""

import re
from typing import Dict, List, Optional, Tuple
import json


class EquationToSpeech:
    """Convert LaTeX equations to natural spoken narration."""
    
    def __init__(self):
        self.symbol_map = self._load_symbol_map()
        self.function_map = self._load_function_map()
        self.operator_map = self._load_operator_map()
        
    def _load_symbol_map(self) -> Dict:
        """Load mapping of mathematical symbols to spoken equivalents."""
        return {
            # Greek letters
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
            "pi": "pi",
            "rho": "rho",
            "sigma": "sigma",
            "tau": "tau",
            "upsilon": "upsilon",
            "phi": "phi",
            "chi": "chi",
            "psi": "psi",
            "omega": "omega",
            # Greek uppercase
            "Alpha": "Alpha",
            "Beta": "Beta",
            "Gamma": "Gamma",
            "Delta": "Delta",
            "Theta": "Theta",
            "Lambda": "Lambda",
            "Pi": "Pi",
            "Sigma": "Sigma",
            "Phi": "Phi",
            "Psi": "Psi",
            "Omega": "Omega",
            # Math operators
            "sum": "summation of",
            "int": "integral of",
            "iint": "double integral of",
            "iiint": "triple integral of",
            "oint": "contour integral of",
            "prod": "product of",
            "coprod": "coproduct of",
            "bigcup": "union of",
            "bigcap": "intersection of",
            "bigvee": "logical or of",
            "bigwedge": "logical and of",
            "bigoplus": "direct sum of",
            "bigotimes": "tensor product of",
            "lim": "limit of",
            "inf": "infimum of",
            "sup": "supremum of",
            "max": "maximum of",
            "min": "minimum of",
            # Relations
            "approx": "approximately equal to",
            "neq": "not equal to",
            "equiv": "equivalent to",
            "sim": "similar to",
            "simeq": "approximately equal to",
            "cong": "congruent to",
            "propto": "proportional to",
            "perp": "perpendicular to",
            "parallel": "parallel to",
            "le": "less than or equal to",
            "leq": "less than or equal to",
            "ge": "greater than or equal to",
            "geq": "greater than or equal to",
            "ll": "much less than",
            "gg": "much greater than",
            # Arrows
            "rightarrow": "approaches",
            "leftarrow": "from",
            "Leftrightarrow": "if and only if",
            "implies": "implies",
            "to": "to",
            "mapsto": "maps to",
            # Other
            "infty": "infinity",
            "partial": "partial derivative of",
            "nabla": "del",
            "forall": "for all",
            "exists": "there exists",
            "notin": "not in",
            "in": "in",
            "subset": "subset of",
            "supset": "superset of",
            "subseteq": "subset or equal to",
            "supseteq": "superset or equal to",
            "cup": "union",
            "cap": "intersection",
            "circ": "composed with",
            "bullet": "bullet",
            "cdot": "dot",
            "times": "times",
            "div": "divided by",
            "pm": "plus or minus",
            "mp": "minus or plus",
            "sqrt": "square root of",
            "root": "root of",
        }
    
    def _load_function_map(self) -> Dict:
        """Load mapping of math functions to spoken equivalents."""
        return {
            "sin": "sine of",
            "cos": "cosine of",
            "tan": "tangent of",
            "csc": "cosecant of",
            "sec": "secant of",
            "cot": "cotangent of",
            "arcsin": "arc sine of",
            "arccos": "arc cosine of",
            "arctan": "arc tangent of",
            "log": "log of",
            "ln": "natural log of",
            "lg": "log base ten of",
            "exp": "exponential of",
            "det": "determinant of",
            "tr": "trace of",
            "rank": "rank of",
            "dim": "dimension of",
            "ker": "kernel of",
            "im": "image of",
            "Re": "real part of",
            "Im": "imaginary part of",
            "arg": "argument of",
        }
    
    def _load_operator_map(self) -> Dict:
        """Load mapping of operators to spoken equivalents."""
        return {
            "+": "plus",
            "-": "minus",
            "*": "times",
            "/": "divided by",
            "=": "equals",
            "<": "less than",
            ">": "greater than",
            "≤": "less than or equal to",
            "≥": "greater than or equal to",
            "≠": "not equal to",
            "≈": "approximately",
            "±": "plus or minus",
            "∓": "minus or plus",
            "×": "times",
            "÷": "divided by",
            "∞": "infinity",
            "∂": "partial",
            "∇": "nabla",
            "∑": "summation",
            "∫": "integral",
            "√": "square root",
            "π": "pi",
            "θ": "theta",
        }
    
    def convert(self, equation_latex: str) -> Dict[str, str]:
        """
        Convert LaTeX equation to spoken narration with structure.
        
        Args:
            equation_latex: LaTeX string of the equation
            
        Returns:
            Dictionary with spoken_text, structured_logic, and metadata
        """
        # Clean the equation
        cleaned = self._clean_latex(equation_latex)
        
        # Parse structure
        parsed = self._parse_structure(cleaned)
        
        # Generate spoken text with proper phrasing
        spoken = self._generate_spoken(parsed)
        
        # Add pauses for readability
        spoken = self._add_pauses(spoken)
        
        # Generate structured logic
        structured = self._get_structured_logic(parsed)
        
        return {
            "spoken_text": spoken,
            "structured_logic": structured,
            "latex_original": equation_latex,
            "equation_type": parsed["type"],
            "complexity": parsed.get("complexity", "simple"),
        }
    
    def _clean_latex(self, latex: str) -> str:
        """Remove LaTeX formatting commands and delimiters."""
        # Remove math mode delimiters
        latex = re.sub(r'^\$\$+|\$\$+$', '', latex)
        latex = re.sub(r'^\$+|\$+$', '', latex)
        latex = re.sub(r'^\\\(|\\\)$', '', latex)
        latex = re.sub(r'^\\\[|\\\]$', '', latex)
        
        # Remove begin/end tags
        latex = re.sub(r'^\\begin\{[^}]+\}', '', latex)
        latex = re.sub(r'\\end\{[^}]+\}$', '', latex)
        
        return latex.strip()
    
    def _parse_structure(self, latex: str) -> Dict:
        """Parse the LaTeX structure in detail."""
        components = []
        complexity = "simple"
        
        # Check for complex structures
        if "\\frac" in latex:
            complexity = "complex"
        if "\\sum" in latex or "\\int" in latex:
            complexity = "complex"
        if "\\sqrt" in latex:
            complexity = "medium"
        
        # Parse based on type
        if "\\frac" in latex:
            eq_type = "fraction"
            components = self._parse_fraction(latex)
        elif "\\sum" in latex:
            eq_type = "summation"
            components = self._parse_summation(latex)
        elif "\\int" in latex:
            eq_type = "integral"
            components = self._parse_integral(latex)
        elif "\\sqrt" in latex:
            eq_type = "square_root"
            components = self._parse_square_root(latex)
        elif "=" in latex:
            eq_type = "equality"
            components = self._parse_equality(latex)
        else:
            eq_type = "expression"
            components = self._parse_expression(latex)
        
        return {
            "type": eq_type,
            "components": components,
            "original": latex,
            "complexity": complexity,
        }
    
    def _parse_fraction(self, latex: str) -> List[str]:
        """Parse a fraction into numerator and denominator."""
        # Extract numerator and denominator
        frac_match = re.search(r'\\frac\{([^}]*)\}\{([^}]*)\}', latex)
        if frac_match:
            numerator = self._clean_component(frac_match.group(1))
            denominator = self._clean_component(frac_match.group(2))
            return ["numerator: " + numerator, "denominator: " + denominator]
        return ["fraction"]
    
    def _parse_summation(self, latex: str) -> List[str]:
        """Parse a summation."""
        # Extract the expression
        sum_match = re.search(r'\\sum([^{]*)', latex)
        if sum_match:
            expr = self._clean_component(sum_match.group(1))
            return ["sum of " + expr]
        return ["summation"]
    
    def _parse_integral(self, latex: str) -> List[str]:
        """Parse an integral."""
        int_match = re.search(r'\\int([^{]*)', latex)
        if int_match:
            expr = self._clean_component(int_match.group(1))
            return ["integral of " + expr]
        return ["integral"]
    
    def _parse_square_root(self, latex: str) -> List[str]:
        """Parse a square root."""
        sqrt_match = re.search(r'\\sqrt\{([^}]*)\}', latex)
        if sqrt_match:
            expr = self._clean_component(sqrt_match.group(1))
            return ["square root of " + expr]
        return ["square root"]
    
    def _parse_equality(self, latex: str) -> List[str]:
        """Parse an equality expression."""
        parts = latex.split("=")
        if len(parts) >= 2:
            left = self._clean_component(parts[0])
            right = self._clean_component(parts[1])
            return ["left side: " + left, "right side: " + right]
        return ["expression"]
    
    def _parse_expression(self, latex: str) -> List[str]:
        """Parse a general expression."""
        # Clean and split by operators
        clean = self._clean_component(latex)
        return [clean]
    
    def _clean_component(self, text: str) -> str:
        """Clean a text component."""
        # Replace symbols
        for symbol, spoken in self.symbol_map.items():
            text = text.replace(f"\\{symbol}", spoken)
        
        for func, spoken in self.function_map.items():
            text = text.replace(f"\\{func}", spoken)
        
        # Remove braces and commands
        text = re.sub(r'\\[a-zA-Z]+', '', text)
        text = re.sub(r'[{}]', '', text)
        
        # Clean whitespace
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def _generate_spoken(self, parsed: Dict) -> str:
        """Generate natural spoken narration."""
        eq_type = parsed["type"]
        components = parsed["components"]
        
        if eq_type == "fraction" and len(components) >= 2:
            return f"fraction with {components[0]} over {components[1]}"
        elif eq_type == "summation":
            return f"summation of {components[0] if components else 'expression'}"
        elif eq_type == "integral":
            return f"integral of {components[0] if components else 'expression'}"
        elif eq_type == "square_root":
            return f"square root of {components[0] if components else 'expression'}"
        elif eq_type == "equality" and len(components) >= 2:
            return f"{components[0]} equals {components[1]}"
        else:
            return " ".join(components) if components else "mathematical expression"
    
    def _add_pauses(self, text: str) -> str:
        """Add pauses for natural reading."""
        # Add pauses after periods and commas
        text = re.sub(r'\.', '. Pause.', text)
        text = re.sub(r',', ', Pause.', text)
        
        # Add pauses between clauses
        text = re.sub(r' over ', ' over ... ', text)
        text = re.sub(r' plus ', ' plus ... ', text)
        text = re.sub(r' minus ', ' minus ... ', text)
        text = re.sub(r' equals ', ' equals ... ', text)
        
        return text
    
    def _get_structured_logic(self, parsed: Dict) -> str:
        """Get structured logic breakdown."""
        lines = [f"Equation Type: {parsed['type']}"]
        lines.append(f"Complexity: {parsed.get('complexity', 'simple')}")
        lines.append(f"Components: {', '.join(parsed['components'])}")
        return "\n".join(lines)
    
    def to_audio_file(self, text: str, output_path: str):
        """Convert spoken text to audio file (uses gTTS if available)."""
        try:
            from gtts import gTTS
            import os
            
            tts = gTTS(text, lang='en', slow=False)
            tts.save(output_path)
            return output_path
        except ImportError:
            print("  ⚠️ gTTS not installed. Install with: pip install gTTS")
            return None
        except Exception as e:
            print(f"  ⚠️ Error generating audio: {e}")
            return None
