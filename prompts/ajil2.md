# Ажил 2 — Нэгжийн тест ба спецификаци

OpenAI Codex (GPT-6), 2026-12-19

Хэрэглэгчийн хүсэлт — «2-р үе шатыг төлөвлөгөөний дагуу гүйцээ.» Дараагийн хүсэлт — «үргэлжлүүл».

Доорх хоёр даалгаврыг төлөвлөгөөнөөс боловсруулж нэг харилцан ярианд дараалан гүйцэтгэсэн. Эхний багцыг функцүүдийн кодод тулгуурлан бичсэн ч өмнөх ярианд спецификаци харагдсан.

## 1. Кодын салаалал

> Зөвхөн доорх хоёр функцийн одоогийн салаалалд тулгуурлан pytest тест бич. Нэмэлт дүрэм бүү таамагла. Нууц үгийн уртын заагийг хамруул.

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

Гаралт — [Кодод тулгуурласан тестүүд](../tests_ai_code_only/test_validators.py). И-мэйлд @ байгаа эсэх, хориглосон төгсгөл, нууц үгэнд урт, үсэг, цифрийн хослолыг шалгасан.

## 2. Спецификаци ба хэрэгжүүлэлт

> validators.py файлыг бүтнээр нь уншиж хоёр функцэд pytest тест бич. Код спецификациас зөрвөл тестийг спецификацийн дагуу бич. И-мэйлийн дүрэм бүрийг тусгаарлаж, нууц үгийн зааг, тодорхойгүй тохиолдлуудыг хамруул.

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

Гаралт — [Спецификацид тулгуурласан тестүүд](../tests_ai/test_validators.py). @ тэмдэгтийн тоо, цэгийн байрлал, хоосон локал хэсэг, хориглосон домэйныг тусад нь шалгасан. Нууц үгийн 7, 8, 9 тэмдэгтийн жишээ болон гурван ангиллыг хамруулсан.

## 3. Тусдаа ярианд давтсан туршилт

Anthropic Claude, Sonnet 5.5 (Medium), 2026-12-19

Шинэ ярианд `Starter` (22f86b7) хувилбарын зөвхөн хоёр функцийг өгсөн. Docstring, өмнөх тестүүд, засвар болон тэдгээрийн үр дүнг өгөөгүй.

### Илгээсэн prompt

```text
Write a self-contained pytest suite for the following validators.py implementation. Use only the provided code to derive expected behavior. Cover ordinary cases, edge cases, and boundaries of both functions. Import from validators. Use only pytest and the standard library. Return only the Python test file in a single code block.

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Хариулт

Claude-ийн [бүх тест](../tests_ai_code_only/claude_cases.py)-ийг хоосон мөрийн зайнаас бусдаар өөрчлөлгүй хадгалсан. Жишээ нь дараах тест хоёр @ тэмдэгттэй хаягийг зөв гэж хүлээсэн.

```python
def test_multiple_at_signs_are_valid(self):
    assert is_valid_email("a@b@c.com") is True
```

Codex ижил багцыг [анхны](../results/pytest-claude-starter.txt) болон [зассан](../results/pytest-claude-fixed.txt) хувилбарт ажиллуулж, ялгааг README-д ангилсан.
