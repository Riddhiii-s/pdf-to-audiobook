import re
from pypdf import PdfReader

class Book:
    def __init__(self, path):
        self.reader = PdfReader(path)

    def all_text(self):
        pages = [page.extract_text() or "" for page in self.reader.pages]
        return "\n".join(pages)

class TextCleaner:
    def clean(self, text):
        text = re.sub(r"-\n(?=[a-z])", "", text)  # rejoin split words
        return " ".join(text.split())

    def chunks(self, text, size=2000):
        result, current = [], ""
        for sentence in re.split(r"(?<=[.!?]) ", text):
            if current and len(current) + len(sentence) > size:
                result.append(current.strip())
                current = ""
            current += sentence + " "
        if current.strip():
            result.append(current.strip())
        return result
import asyncio
import edge_tts

class Speaker:
    def __init__(self, voice="en-US-AvaMultilingualNeural", rate="-5%"):
        self.voice = voice
        self.rate = rate  # negative means slower

    def save(self, text, filename):
        speech = edge_tts.Communicate(text, self.voice, rate=self.rate)
        asyncio.run(speech.save(filename))

