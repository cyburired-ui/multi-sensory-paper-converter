"""
Audio Generator Module
Converts spoken text to audio files using TTS.
"""

import os
import tempfile
from typing import Optional, List


class AudioGenerator:
    """Generate audio from spoken text."""
    
    def __init__(self, engine: str = "gtts"):
        self.engine = engine
    
    def text_to_speech(self, text: str, output_path: str = None) -> Optional[str]:
        """
        Convert text to speech and save to file.
        
        Args:
            text: Text to speak
            output_path: Path to save audio file
            
        Returns:
            Path to audio file or None if failed
        """
        if not text:
            return None
            
        try:
            from gtts import gTTS
            
            if output_path is None:
                output_path = tempfile.mktemp(suffix=".mp3")
            
            # Ensure the directory exists
            os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
            
            tts = gTTS(text, lang='en', slow=False)
            tts.save(output_path)
            
            return output_path
            
        except ImportError:
            print("⚠️ gTTS not installed. Install with: pip install gTTS")
            return None
        except Exception as e:
            print(f"⚠️ Error generating audio: {e}")
            return None
    
    def batch_convert(self, texts: List[str], output_dir: str) -> List[str]:
        """
        Convert multiple texts to audio files.
        
        Args:
            texts: List of texts to convert
            output_dir: Directory to save audio files
            
        Returns:
            List of paths to audio files
        """
        os.makedirs(output_dir, exist_ok=True)
        audio_files = []
        
        for i, text in enumerate(texts):
            if text:
                output_path = os.path.join(output_dir, f"audio_{i+1}.mp3")
                result = self.text_to_speech(text, output_path)
                if result:
                    audio_files.append(result)
        
        return audio_files
