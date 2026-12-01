"""Small, deterministic Thai-language conversation rules.

This is an additive starter for Thai input. It deliberately handles only common
conversation phrases; unknown Thai sentences are left to the existing modules.
Extend PHRASES and add tests when adding a new intent.
"""
import re
import unicodedata

PRIORITY = -990  # above the greeting floor, below topic-specific answers

# Phrase groups are ordered from specific to general. Keep phrases distinctive:
# Thai does not put spaces between every word, so substring matching is used.
PHRASES = (
    (("คุณชื่ออะไร", "ชื่ออะไร", "เธอชื่ออะไร", "ชื่อของคุณ"),
     "ฉันชื่อ PyBot เป็นแชตบอตที่ทำงานด้วยกฎและรูปแบบข้อความ มีอะไรให้ช่วยไหม"),
    (("คุณเป็นใคร", "เธอเป็นใคร", "นี่ใคร"),
     "ฉันคือ PyBot แชตบอตที่ตอบข้อความด้วยกฎที่เขียนไว้ ยินดีที่ได้คุยด้วยนะ"),
    (("สบายดีไหม", "เป็นไงบ้าง", "เป็นอย่างไรบ้าง", "โอเคไหม"),
     "ขอบคุณที่ถามนะ ฉันพร้อมช่วยเสมอ แล้วคุณล่ะ เป็นอย่างไรบ้าง"),
    (("ขอบคุณมาก", "ขอบคุณนะ", "ขอบใจนะ", "ขอบคุณ"),
     "ยินดีเลย มีอะไรให้ช่วยอีกก็บอกได้"),
    (("ลาก่อน", "ไปก่อนนะ", "ไว้คุยกัน", "บาย"),
     "แล้วคุยกันใหม่นะ ขอให้วันนี้เป็นวันที่ดี"),
    (("สวัสดี", "หวัดดี", "ดีจ้า", "ดีครับ", "ดีค่ะ", "hello", "hi"),
     "สวัสดี! ยินดีที่ได้คุยกัน มีอะไรให้ช่วยไหม"),
    (("ช่วยอะไรได้บ้าง", "ทำอะไรได้บ้าง", "คุณทำอะไรได้"),
     "ฉันตอบคำถามและพูดคุยจากกฎกับข้อมูลที่เตรียมไว้ได้ แต่ไม่ได้เข้าใจภาษาไทยได้ทุกประโยค"),
    (("ไม่เข้าใจ", "พูดอีกที", "อธิบายอีกครั้ง"),
     "ขอโทษนะ ช่วยพิมพ์ใหม่หรือบอกเพิ่มเติมอีกนิดได้ไหม"),
)

def normalize_thai(text):
    """Normalize Unicode and whitespace without stripping Thai tone/vowel marks."""
    text = unicodedata.normalize("NFC", str(text or "")).casefold()
    return re.sub(r"\\s+", " ", text).strip()


def respond(text, memory):
    """Return a Thai conversational reply for a known phrase, otherwise None."""
    clean = normalize_thai(text)
    if not clean:
        return None
    for phrases, reply in PHRASES:
        if any(phrase in clean for phrase in phrases):
            return reply
    return None
