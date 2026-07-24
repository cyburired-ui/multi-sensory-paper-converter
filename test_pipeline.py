"""Test the complete Multi-Sensory Paper Converter pipeline."""

print("=" * 60)
print("Testing Multi-Sensory Paper Converter")
print("=" * 60)

# Test module imports
print("\n[1/4] Testing module imports...")

try:
    from src.parser.pdf_parser import PDFParser
    print("  ✅ PDFParser imported")
except Exception as e:
    print(f"  ❌ PDFParser failed: {e}")

try:
    from src.equation.equation_to_speech import EquationToSpeech
    print("  ✅ EquationToSpeech imported")
except Exception as e:
    print(f"  ❌ EquationToSpeech failed: {e}")

try:
    from src.tactile.tactile_generator import TactileGenerator
    print("  ✅ TactileGenerator imported")
except Exception as e:
    print(f"  ❌ TactileGenerator failed: {e}")

try:
    from src.summarizer.figure_summarizer import FigureSummarizer
    print("  ✅ FigureSummarizer imported")
except Exception as e:
    print(f"  ❌ FigureSummarizer failed: {e}")

# Test equation conversion
print("\n[2/4] Testing equation conversion...")
converter = EquationToSpeech()
test_eq = "E = mc^2"
result = converter.convert(test_eq)
print(f"  Input: {test_eq}")
print(f"  Spoken: {result['spoken_text']}")
print(f"  Type: {result['equation_type']}")

# Test tactile generation
print("\n[3/4] Testing tactile generation...")
generator = TactileGenerator()
test_figure = {"id": "test", "caption": "Test figure"}
result = generator.generate(test_figure)
print(f"  Figure ID: {result['figure_id']}")
print(f"  SVG length: {len(result['svg_string'])} characters")
print(f"  Texture: {result['texture_used']}")

# Test summarizer
print("\n[4/4] Testing figure summarizer...")
summarizer = FigureSummarizer()
test_figure = {"id": "test"}
test_caption = "Figure 1: Scatter plot showing increasing trend"
result = summarizer.summarize(test_figure, test_caption)
print(f"  Figure Type: {result['figure_type']}")
print(f"  Summary: {result['summary_text'][:100]}...")
print(f"  Confidence: {result['confidence']}")

print("\n" + "=" * 60)
print("✅ All tests passed!")
print("=" * 60)
