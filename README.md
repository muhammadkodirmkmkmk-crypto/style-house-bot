# 👟 Style House — Telegram AI Bot (Sardor AKA)

O'zbek tilida javob beruvchi brendoviy kiyim do'koni uchun Telegram AI agent.

---

## ⚡ Ishga tushirish (3 qadam)

### 1. Kutubxonalarni o'rnating
```bash
pip install -r requirements.txt
```

### 2. Anthropic API kalitini o'rnating
**Mac / Linux:**
```bash
export ANTHROPIC_API_KEY="sk-ant-api03-..."
```
**Windows (CMD):**
```cmd
set ANTHROPIC_API_KEY=sk-ant-api03-...
```
**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="sk-ant-api03-..."
```

> 🔑 API kalitni https://console.anthropic.com/settings/keys sahifasidan oling

### 3. Botni ishga tushiring
```bash
python bot.py
```

---

## 🖼 O'z rasmlaringizni qo'shish

`catalog.py` faylida har bir mahsulotda `"photos"` ro'yxati bor.
Uni quyidagicha yangilang:

**Variant 1 — URL orqali:**
```python
"photos": [
    "https://sizning-saytingiz.com/foto1.jpg"
]
```

**Variant 2 — Telegram file_id orqali (tavsiya etiladi):**
1. Botga rasmni yuboring
2. `@getidsbot` ga o'sha rasmni forward qiling
3. U sizga `file_id` beradi
4. `catalog.py` dagi `photos` ga kiriting:
```python
"photos": [
    "AgACAgIAAxkBAAI..."   # Telegram file_id
]
```

---

## 🛠 Yangi mahsulot qo'shish

`catalog.py` faylida mavjud mahsulot shablonidan ko'chirib, yangi mahsulot qo'shing:

```python
{
    "id": "K006",                      # Unikal ID (K=krossovka, S=shirt, T=tee, P=pants, J=jacket)
    "category": "krossovkalar",
    "name": "Nike Dunk Low",
    "brand": "Nike",
    "price": 1_100_000,
    "price_text": "1 100 000 so'm",
    "sizes": ["40", "41", "42", "43"],
    "colors": ["Oq/Yashil", "Qora"],
    "description": "Klassik Dunk, hozir yana trendda",
    "keywords": ["nike", "dunk", "krossovka"],
    "photos": ["https://..."],
},
```

---

## 💬 Bot buyruqlari

| Buyruq | Tavsif |
|--------|--------|
| `/start` | Salomlashish |
| `/katalog` | Barcha mahsulotlar ro'yxati |

---

## 📁 Fayl tuzilmasi

```
style_house_bot/
├── bot.py          ← Asosiy bot (AI agent logikasi)
├── catalog.py      ← Barcha mahsulotlar va narxlar
├── requirements.txt
└── README.md
```
