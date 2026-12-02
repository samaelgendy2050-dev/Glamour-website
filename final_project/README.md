# 🌹 Glamour Rose — Django E-Commerce Project

## مشروع متجر الكوزميتيك باستخدام Django

---

## 📁 هيكل المشروع (Project Structure)

```
glamour_final/
│
├── glamour_shop/           ← إعدادات المشروع الرئيسية
│   ├── settings.py         ← إعدادات Django (DATABASE, STATIC, TEMPLATES)
│   ├── urls.py             ← الروابط الرئيسية للمشروع
│   └── wsgi.py
│
├── shop/                   ← التطبيق الرئيسي (App)
│   ├── models.py           ← نماذج قاعدة البيانات (Category, Product)
│   ├── views.py            ← الـ Views (home, product_list, product_detail, about, contact)
│   ├── urls.py             ← روابط التطبيق
│   ├── admin.py            ← لوحة التحكم
│   └── migrations/         ← ملفات قاعدة البيانات
│
├── templates/              ← قوالب HTML
│   ├── base.html           ← القالب الأساسي (extends)
│   ├── partials/
│   │   ├── navbar.html     ← شريط التنقل (include)
│   │   └── footer.html     ← التذييل (include)
│   └── shop/
│       ├── home.html       ← الصفحة الرئيسية
│       ├── product_list.html ← قائمة المنتجات
│       ├── product_detail.html ← تفاصيل المنتج
│       ├── about.html      ← من نحن
│       └── contact.html    ← تواصل معنا
│
├── static/                 ← الملفات الثابتة
│   ├── css/style.css       ← تنسيق CSS كامل
│   └── js/main.js          ← JavaScript
│
├── load_data.py            ← سكريبت إضافة البيانات التجريبية
└── manage.py               ← أداة إدارة Django
```

---

## 🏃 تشغيل المشروع

```bash
# 1. تثبيت المكتبات
pip install django

# 2. تطبيق قاعدة البيانات
python manage.py migrate

# 3. إضافة البيانات التجريبية
python load_data.py

# 4. إنشاء مستخدم Admin (اختياري)
python manage.py createsuperuser

# 5. تشغيل السيرفر
python manage.py runserver
```

ثم افتح: **http://127.0.0.1:8000**

---

## 📊 الجداول في قاعدة البيانات

### Category (الفئات)
| الحقل | النوع | الوصف |
|-------|-------|-------|
| id | AutoField | المعرّف الأساسي |
| name | CharField | اسم الفئة |
| slug | SlugField | الرابط الاختصاري |
| description | TextField | وصف الفئة |
| icon | CharField | أيقونة إيموجي |

### Product (المنتجات)
| الحقل | النوع | الوصف |
|-------|-------|-------|
| id | AutoField | المعرّف الأساسي |
| name | CharField | اسم المنتج |
| category | ForeignKey | ربط بجدول Category |
| description | TextField | وصف المنتج |
| price | DecimalField | السعر بالجنيه المصري |
| image_url | URLField | رابط الصورة |
| is_featured | BooleanField | مميز أم لا |
| is_new | BooleanField | وصل حديثاً |
| is_bestseller | BooleanField | الأكثر مبيعاً |
| rating | DecimalField | التقييم من 5 |
| reviews_count | IntegerField | عدد المراجعات |
| created_at | DateTimeField | تاريخ الإضافة |

---

## 🎯 Django Template Tags المستخدمة

| Tag | مكان الاستخدام | الغرض |
|-----|----------------|-------|
| `{% extends %}` | كل صفحة | توريث القالب الأساسي |
| `{% block %}` | base.html + الصفحات | تحديد مناطق قابلة للتعديل |
| `{% include %}` | base.html | تضمين navbar و footer |
| `{% for %}` | كل صفحة | عرض المنتجات والفئات |
| `{% if %}` | كل صفحة | شروط العرض (featured, new, etc.) |
| `{% url %}` | كل صفحة | إنشاء الروابط |
| `{% load static %}` | كل صفحة | تحميل ملفات CSS/JS/Images |
| `{% static %}` | base.html | رابط الملف الثابت |
| `{% csrf_token %}` | contact.html | حماية النماذج |

---

## 🌐 الصفحات المتاحة

| الصفحة | الرابط | الـ View |
|--------|--------|----------|
| الرئيسية | `/` | `home` |
| كل المنتجات | `/products/` | `product_list` |
| فلترة بالفئة | `/products/?category=skincare` | `product_list` |
| تفاصيل منتج | `/products/1/` | `product_detail` |
| من نحن | `/about/` | `about` |
| تواصل معنا | `/contact/` | `contact` |
| لوحة الأدمن | `/admin/` | Django Admin |

---

## ✨ المميزات

- **5 فئات**: Skincare, Makeup, Fragrance, Haircare, Body Care
- **22 منتج** بصور حقيقية من Unsplash
- **فلترة** المنتجات بالفئة
- **صفحة تفاصيل** مع منتجات مشابهة
- **تصميم Responsive** يعمل على الموبايل والكمبيوتر
- **ألوان متناسقة** (ورد ذهبي وكريمي)
- **لوحة Admin** لإدارة المنتجات

---

*مشروع جامعي — Django Framework — 2025*
