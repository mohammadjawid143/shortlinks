
# توضیح پروژه

این پروژه یک سرویس ساده برای کوتاه کردن لینک‌ها است.

کاربر می‌تواند:
- یک URL وارد کند
- لینک کوتاه دریافت کند
- با باز کردن لینک کوتاه به آدرس اصلی منتقل شود
- برای لینک زمان انقضا مشخص کند

پروژه با استفاده از Django و Docker پیاده‌سازی شده و قابلیت اجرا روی سیستم لوکال را دارد.

---

# تکنولوژی‌های استفاده شده

| تکنولوژی | توضیح |
|---|---|
| Python | زبان اصلی پروژه |
| Django | فریمورک Backend |
| SQLite | دیتابیس پروژه |
| Docker | اجرای پروژه در Container |
| Docker Compose | مدیریت سرویس‌ها |

---

# ساختار پروژه

```text
shortlinks/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── manage.py
│
├── shortlinks/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── links/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── ...
```

---

# نحوه اجرای پروژه

## 1- Clone پروژه

```bash
git clone YOUR_REPOSITORY_LINK
```

---

## 2- ورود به پوشه پروژه

```bash
cd shortlinks
```

---

# اجرای پروژه با Docker

## 1- Build و اجرای پروژه

```bash
docker compose up --build
```

پس از اجرا پروژه روی آدرس زیر در دسترس خواهد بود:

```text
http://localhost:8000
```

---

# اجرای Migration ها

اگر Migration جدید وجود داشت:

```bash
docker compose exec web python manage.py makemigrations
```

سپس:

```bash
docker compose exec web python manage.py migrate
```

---

# ساخت Superuser

برای ورود به پنل مدیریت:

```bash
docker compose exec web python manage.py createsuperuser
```

سپس:
- username
- email
- password

را وارد کنید.

---

# پنل مدیریت

آدرس پنل مدیریت:

```text
http://localhost:8000/admin
```

---

# API های پروژه

# ساخت لینک کوتاه

## Endpoint

```http
POST /api/short-links
```

---

## Request Body

```json
{
  "url": "https://example.com/products/123"
}
```

---

## Response

```json
{
  "short_url": "http://localhost:8000/s/a8K2xQ",
  "code": "a8K2xQ"
}
```

---

# ریدایرکت به لینک اصلی

## Endpoint

```http
GET /s/<code>
```

---

## عملکرد

در صورت معتبر بودن لینک:
- کاربر به URL اصلی منتقل می‌شود.

در صورت منقضی شدن لینک:
- خطای مناسب نمایش داده می‌شود.

در صورت وجود نداشتن کد:
- پاسخ 404 برگردانده می‌شود.

---

# اعتبارسنجی‌ها

در پروژه موارد زیر بررسی می‌شوند:

- خالی نبودن URL
- معتبر بودن ساختار URL
- بررسی وجود لینک
- بررسی تاریخ انقضا

---

# مدل ذخیره‌سازی

اطلاعات زیر در دیتابیس ذخیره می‌شوند:

| فیلد | توضیح |
|---|---|
| original_url | لینک اصلی |
| short_code | کد کوتاه |
| created_at | زمان ایجاد |
| expires_at | زمان انقضا |

---

# نحوه تولید لینک کوتاه

برای تولید لینک کوتاه:
- از کد تصادفی استفاده شده است.
- طول کد کوتاه ثابت است.
- برای جلوگیری از تکراری شدن، یکتا بودن بررسی می‌شود.

---

# مدیریت خطاها

برخی خطاهای مدیریت شده:

| خطا | رفتار سیستم |
|---|---|
| URL خالی | نمایش خطا |
| URL نامعتبر | نمایش خطا |
| لینک منقضی شده | جلوگیری از ریدایرکت |
| کد نامعتبر | پاسخ 404 |

---

# اجرای پروژه بدون Docker

## ساخت Virtual Environment

### ویندوز

```bash
python -m venv venv
```

فعال‌سازی:

```bash
venv\Scripts\activate
```

---

## نصب وابستگی‌ها

```bash
pip install -r requirements.txt
```

---

## اجرای Migration

```bash
python manage.py migrate
```

---

## اجرای پروژه

```bash
python manage.py runserver
```


# بخش‌های کامل نشده

- تست‌های Unit کامل نشده‌اند.
- رابط کاربری Frontend ساده است.
- سیستم آمار بازدید اضافه نشده است.

---

# نکات مهم

- پروژه روی سیستم لوکال تست شده است.
- Docker و Django به درستی اجرا می‌شوند.
- Migration ها اعمال شده‌اند.
- پروژه قابل توسعه است.

---
