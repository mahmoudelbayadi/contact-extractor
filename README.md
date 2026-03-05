# Contact Extractor — استخراج بيانات التواصل

> **Python script that automatically extracts emails, phone numbers, and website links from raw text files and exports them to a structured Excel file.**

---

## المشكلة | The Problem

ملفات نصية فيها رسائل وتعليقات وملاحظات من عملاء — بيانات التواصل مدفونة جوه النصوص وتحتاج استخراج يدوي مرهق.

---

## الحل | The Solution

```
Input:  messages_raw.txt  (raw text with mixed content)
Output: extracted_contacts.xlsx  (3 sheets: Emails / Phones / Links)
```

---

## المخرجات | Output Structure

| Sheet | المحتوى |
|-------|---------|
| Emails | كل الإيميلات المستخرجة بدون تكرار |
| Phones | أرقام الهواتف (مصرية / سعودية / إماراتية وغيرها) |
| Links | روابط المواقع كاملة كما وردت في النص |

---

## مثال | Example

**Input (text):**
```
You can reach me at ahmed.saber@gmail.com or call me on +201012345678.
Our website is https://www.sabercorp.com
```

**Output (Excel):**

| Email | Phone | Link |
|-------|-------|------|
| ahmed.saber@gmail.com | +201012345678 | https://www.sabercorp.com |

---

## هيكل المشروع | Project Structure

```
2026_02_contact-extractor/
├── inputs/
│   └── messages_raw.txt
├── outputs/
│   └── extracted_contacts.xlsx
├── scripts/
│   └── extractor.py
└── README.md
```

---

## طريقة التشغيل | How to Run

```bash
pip install pandas openpyxl phonenumbers
python scripts/extractor.py
```

---

## نتائج الاختبار | Test Results

```
===========  Extraction Summary  ===========
Emails : 18
Phones : 15
Links  : 15
============================================
```

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Phonenumbers](https://img.shields.io/badge/Phonenumbers-8.13-orange)

---

## 💼 هل عندك ملف مشابه؟

أرسل لي ملفك النصي وستحصل على Excel منظم فيه كل بيانات التواصل جاهزة للاستخدام.
