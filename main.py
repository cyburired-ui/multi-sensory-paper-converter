#!/usr/bin/env python3
"""
Multi-Sensory Paper Converter - Main Entry Point
End-to-end automated pipeline for BLV researchers.
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any

from src.parser.pdf_parser import PDFParser
from src.equation.equation_to_speech import EquationToSpeech
from src.tactile.tactile_generator import TactileGenerator
from src.summarizer.figure_summarizer import FigureSummarizer


class MultiSensoryConverter:
    """Main orchestrator for the multi-sensory paper conversion pipeline."""
    
    def __init__(self):
        self.parser = None
        self.equation_converter = EquationToSpeech()
        self.tactile_generator = TactileGenerator()
        self.figure_summarizer = FigureSummarizer()
    
    def convert(self, pdf_path: str, output_dir: str = "./output"):
        """
        Convert a PDF to multi-sensory output package.
        
        Args:
            pdf_path: Path to the input PDF
            output_dir: Directory to save outputs
        """
        print(f"\n{'='*60}")
        print(f"MULTI-SENSORY PAPER CONVERTER")
        print(f"{'='*60}")
        print(f"Input: {pdf_path}")
        print(f"Output: {output_dir}")
        print(f"{'='*60}\n")
        
        # Step 1: Parse PDF
        print("[1/4] Parsing PDF structure...")
        self.parser = PDFParser(pdf_path)
        content = self.parser.parse()
        
        print(f"  ✓ Found {len(content['prose'])} prose sections")
        print(f"  ✓ Found {len(content['equations'])} equations")
        print(f"  ✓ Found {len(content['figures'])} figures")
        print(f"  ✓ Found {len(content['tables'])} tables")
        print(f"  ✓ Found {len(content['captions'])} captions\n")
        
        # Step 2: Convert equations
        print("[2/4] Converting equations to speech logic...")
        equation_results = []
        for i, eq in enumerate(content.get("equations", [])):
            result = self.equation_converter.convert(eq.get("latex", ""))
            equation_results.append(result)
            print(f"  ✓ Equation {i+1}: {result['spoken_text'][:50]}...")
        print()
        
        # Step 3: Generate tactile graphics
        print("[3/4] Generating tactile SVG graphics...")
        tactile_results = []
        for i, fig in enumerate(content.get("figures", [])):
            fig["id"] = f"figure_{i+1}"
            fig["caption"] = content.get("captions", [""])[i] if i < len(content.get("captions", [])) else ""
            result = self.tactile_generator.generate(fig)
            tactile_results.append(result)
            print(f"  ✓ Figure {i+1}: {result['specifications']['type']}")
        print()
        
        # Step 4: Generate summaries
        print("[4/4] Generating semantic figure summaries...")
        summary_results = []
        for i, fig in enumerate(content.get("figures", [])):
            fig["id"] = f"figure_{i+1}"
            caption = content.get("captions", [""])[i] if i < len(content.get("captions", [])) else ""
            result = self.figure_summarizer.summarize(fig, caption)
            summary_results.append(result)
            print(f"  ✓ Figure {i+1}: {result['figure_type']}")
        print()
        
        # Package outputs
        print("Saving outputs...")
        self._save_outputs(output_dir, content, equation_results, tactile_results, summary_results)
        
        print(f"\n{'='*60}")
        print("✅ Conversion complete!")
        print(f"Output saved to: {output_dir}")
        print(f"{'='*60}\n")
    
    def _save_outputs(self, output_dir: str, content: Dict, equations: list, 
                      tactile: list, summaries: list):
        """Save all outputs to files."""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Save prose content
        (output_path / "prose.txt").write_text(content.get("prose", ""))
        
        # Save equation results
        eq_file = output_path / "equations.json"
        eq_file.write_text(json.dumps(equations, indent=2))
        
        # Save tactile SVGs
        tactile_dir = output_path / "tactile_svgs"
        tactile_dir.mkdir(exist_ok=True)
        for i, result in enumerate(tactile):
            svg_path = tactile_dir / f"figure_{i+1}.svg"
            svg_path.write_text(result["svg_string"])
        
        # Save summaries
        summary_file = output_path / "summaries.json"
        summary_file.write_text(json.dumps(summaries, indent=2))
        
        # Save combined report
        report = {
            "prose_length": len(content.get("prose", "")),
            "equation_count": len(equations),
            "figure_count": len(tactile),
            "summary_count": len(summaries),
            "figures": summaries
        }
        (output_path / "report.json").write_text(json.dumps(report, indent=2))


def main():
    """Command-line entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Multi-Sensory Paper Converter for BLV Researchers"
    )
    parser.add_argument(
        "pdf_path",
        help="Path to the input PDF file"
    )
    parser.add_argument(
        "-o", "--output",
        default="./output",
        help="Output directory (default: ./output)"
    )
    
    args = parser.parse_args()
    
    # Validate input file exists
    if not Path(args.pdf_path).exists():
        print(f"❌ Error: File not found: {args.pdf_path}")
        sys.exit(1)
    
    # Run conversion
    converter = MultiSensoryConverter()
    converter.convert(args.pdf_path, args.output)


if __name__ == "__main__":
    main()
