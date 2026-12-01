# Thai language starter

PyBot is a rule-based chatbot. This addition provides a small set of Thai
conversation rules without adding dependencies or changing the runtime.

## Currently recognized phrases

- Greetings: สวัสดี, หวัดดี, ดีจ้า
- About PyBot: คุณชื่ออะไร, คุณเป็นใคร
- Small talk: สบายดีไหม, เป็นไงบ้าง
- Politeness: ขอบคุณ, ขอบคุณมาก
- Farewells: ลาก่อน, ไปก่อนนะ, บาย
- Help and clarification: ช่วยอะไรได้บ้าง, ไม่เข้าใจ

Thai phrases are matched as substrings because Thai writing does not
consistently separate words with spaces. Keep phrase patterns distinctive to
avoid matching unrelated sentences. Unknown Thai input returns None so the
existing PyBot modules can still answer.

## Add a phrase

Edit `PHRASES` in `bot/modules/thai.py`. Each entry is a tuple containing
a tuple of recognized phrases and one reply. Add a test to
`tests/test_thai.py` for every new intent.

Run the focused tests:

```sh
python -m unittest discover -s tests -p 'test_thai.py'
```

Run the full command-line test suite:

```sh
python -m unittest discover -s tests
```

This is an initial phrase-based Thai conversation layer, not full Thai
language understanding or a translation of PyBot's English knowledge base.
