# Ажил 4 — Зохиомол хэрэглэгчдийн CSV

OpenAI Codex (GPT-6), 2026-12-19

Хэрэглэгчийн хүсэлт — «4-р үе шатыг төлөвлөгөөний дагуу гүйцээ. commit hiihku tur bji»

## Төлөвлөгөөнөөс боловсруулсан prompt, v1

> PII агуулаагүй, бодит мэт боловч бүрэн зохиомол 20 хэрэглэгчийн CSV үүсгэ. Толгой нь name,email,age,country,role байна. Толгойг 20 мөрд бүү тооц. Бүх талбарыг бөглө. И-мэйл бүр давхардалгүй, example.org домэйнтэй байна. Нас нь 0-ээс их, 120-оос бага бүхэл тоо байна. Өөр өөр орны хэрэглэгчдийг оруул.

## AI-ийн анхны гаралт

```csv
name,email,age,country,role
Саруул,saruul01@example.org,24,Mongolia,editor
Mira,mira02@example.org,37,Canada,viewer
Тэмүүлэн,temuulen03@example.org,28,Mongolia,admin
Hana,hana04@example.org,19,Japan,viewer
Arun,arun05@example.org,46,India,editor
Энэрэл,enerel06@example.org,31,Mongolia,viewer
Lina,lina07@example.org,52,Germany,admin
Noah,noah08@example.org,26,Australia,viewer
Анир,anir09@example.org,22,Mongolia,editor
Sora,sora10@example.org,35,Japan,viewer
Elio,elio11@example.org,43,Italy,editor
Номин,nomin12@example.org,29,Mongolia,admin
Ayla,ayla13@example.org,21,Turkey,viewer
Leo,leo14@example.org,58,France,viewer
Хулан,khulan15@example.org,34,Mongolia,editor
Nora,nora16@example.org,41,Norway,admin
Ravi,ravi17@example.org,33,India,viewer
Уянга,uyanga18@example.org,27,Mongolia,editor
Emil,emil19@example.org,62,Denmark,viewer
Iris,iris20@example.org,39,Canada,editor
```

## Шалгалт

Codex төлөвлөгөөний таван шалгуураар [скрипт](../check_data.py) бичиж, [алдаатай CSV](../users-bad.csv)-г тусад нь бэлтгэсэн. [Зориуд оруулсан зургаан асуудлыг](../results/check-bad.txt) илрүүлсний дараа [эхний хувилбарт](../results/check-v1.txt) асуудал илрээгүй тул prompt-ын хоёр дахь хувилбар ашиглаагүй.

## Скриптийн давтан шалгалт — OpenAI Codex (GPT-6), 2026-12-18

**Хүсэлт** — «4-р шатны дутуу ажил болох check_data.py-г өөрөө бичиж, дахин шалгах даалгаврыг чи гүйцээ. commit hiihku tur bji»

Codex шалгагчийг шинэчлэн бичиж, [19 тест](../test_check_data.py) нэмж, өгөгдлийг өөрчлөлгүй давтан шалгав. Алдаатай файлд 6, эхний файлд 0 асуудал илэрсэн. [Нэгдсэн шалгалт](../results/pytest-with-check-data.txt)-д 84 тест тэнцсэн.
