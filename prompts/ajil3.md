# Ажил 3 — Эвдэрсэн локаторыг солих

OpenAI Codex (GPT-6), 2026-12-19

Хэрэглэгчийн хүсэлт — «3-р үе шатыг төлөвлөгөөний дагуу гүйцээ. commit hiihku tur bji»

## Төлөвлөгөөнөөс боловсруулсан prompt

> v1 дээр ажилласан `#loginBtn` локатор v2 дээр `TimeoutError: locator.click` алдаа өглөө. Доорх v2 DOM-оос хуучин «Нэвтрэх» товчийг орлох CSS локатор санал болгож, сонголтдоо яагаад итгэлтэй байгаагаа тайлбарла. Семантик локатортой харьцуулах тул хоёр аргыг тусдаа тестээр шалга.

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

## AI-ийн хариултын гол хэсэг

`form.auth-form button[type="submit"]` сонгоно. И-мэйл болон нууц үгийн талбаруудтай формд ганц submit товч байгаа бөгөөд «Нэвтрэх» гэсэн бичвэр нь v1-тэй таарч байна. Энэ DOM дээр сонголтод итгэлтэй байна. Гэхдээ формын класс өөрчлөгдвөл дахин шалгах хэрэгтэй.

[Playwright тестэд](../tests_pw/login.spec.ts) сонгосон товчны бичвэрийг шалгаад дарна. Семантик хувилбарт `page.getByRole('button', { name: 'Нэвтрэх' })` ашиглана. Хоёр тестэд формын submit үйл явдлыг барьж, хуудас дахин ачаалахаас сэргийлээд үйл явдал үүссэнийг батална.
