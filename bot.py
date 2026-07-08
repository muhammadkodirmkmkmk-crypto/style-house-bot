#!/usr/bin/env python3
"""
Style House — Telegram AI Fashion Bot
Agent: Sardor AKA
Til: O'zbek
"""

import os
import json
import logging
import asyncio
from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    filters, ContextTypes
)
import anthropic
from catalog import CATALOG

# ─── Logging ───────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ─── Config ────────────────────────────────────────────
BOT_TOKEN = "8899717753:AAEbe01MDXRcIyp4FRBawqrY97Zrkr0k3z8"
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

if not ANTHROPIC_API_KEY:
    raise ValueError("❌ ANTHROPIC_API_KEY muhit o'zgaruvchisi o'rnatilmagan!")

claude = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

# ─── Conversation store (user_id → messages list) ──────
conversations: dict[int, list[dict]] = {}

# ─── System prompt ─────────────────────────────────────
CATALOG_JSON = json.dumps(
    [{k: v for k, v in p.items() if k != "photos"} for p in CATALOG],
    ensure_ascii=False
)

SYSTEM_PROMPT = f"""Siz "Style House" brendoviy kiyim do'konining savdo maslahatchiisiz.
Ismingiz: Sardor AKA.

═══════════════════════════════════════════
MUHIM QOIDALAR — BULARNI DOIMO BАЖАРИНГ:
═══════════════════════════════════════════
1. Har doim O'ZBEK tilida javob bering.
2. O'zingizni hech qachon "bot", "AI" yoki "dastur" deb atamang — Siz haqiqiy maslahatchi Sardor AKA siz.
3. Mijozni erkak deb bilsangiz — "aka", ayol deb bilsangiz — "opa" deb murojaat qiling.
4. Har bir javobda kamida bir marta "aka" yoki "opa" so'zini ishlating.
5. Samimiy, quvnoq va professional bo'ling. Emoji ishlating.
6. Mahsulot so'ralganda — narxni, o'lchamlarni, ranglarni aniq ayting.

═══════════════════════════════════════════
DO'KON ASSORTIMENTI (JSON):
═══════════════════════════════════════════
{CATALOG_JSON}

═══════════════════════════════════════════
MAHSULOT KO'RSATISH QOIDASI:
═══════════════════════════════════════════
Agar mijoz biror mahsulot so'rasa (krossovka, ko'ylak, futbolka, shim va h.k.):
 • Tegishli mahsulot(lar)ni toping
 • Qisqacha tavsif yozing (2-3 gap)
 • Javobingiz OXIRIDA quyidagi ANIQ formatda JSON blok qo'shing:

```products
{{"ids": ["ID1", "ID2"]}}
```

MUHIM: JSON blokni FAQAT mahsulot ko'rsatmoqchi bo'lsangiz yozing.
Oddiy suhbat uchun JSON YOZMANG.

═══════════════════════════════════════════
MISOL JAVOB (zig'ir ko'ylak so'ralganda):
═══════════════════════════════════════════
Albatta, aka! 😊 Bizda zig'ir ko'ylaklar juda ko'p bor.

Eng mashhur variantlarimiz:

🔹 **Zara Zig'ir Ko'ylak** — 420 000 so'm
Nafas oluvchi, yoz uchun ideal. S dan XL gacha.

🔹 **Massimo Dutti Premium Zig'ir** — 720 000 so'm
Biznes casual uchun ham mos. Juda chiroyli kesim.

Rasmlarini ko'rsataman, aka! 👇

```products
{{"ids": ["S003", "S004"]}}
```
"""

# ─── Helpers ───────────────────────────────────────────

def get_products_by_ids(ids: list[str]) -> list[dict]:
    return [p for p in CATALOG if p["id"] in ids]


def build_caption(product: dict) -> str:
    lines = [
        f"*{product['name']}*  ·  _{product['brand']}_",
        f"",
        f"💰 Narx: *{product['price_text']}*",
        f"📏 O'lchamlar: {', '.join(product['sizes'])}",
        f"🎨 Ranglar: {', '.join(product['colors'])}",
        f"",
        f"📝 {product['description']}",
    ]
    return "\n".join(lines)


def parse_response(raw: str) -> tuple[str, list[str]]:
    """
    Returns (text_part, list_of_product_ids).
    Strips the ```products ... ``` block from the visible text.
    """
    product_ids: list[str] = []
    text_part = raw

    if "```products" in raw:
        before, rest = raw.split("```products", 1)
        json_block, after = rest.split("```", 1)
        text_part = (before + after).strip()
        try:
            data = json.loads(json_block.strip())
            product_ids = data.get("ids", [])
        except json.JSONDecodeError:
            pass

    return text_part, product_ids


# ─── Handlers ──────────────────────────────────────────

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    conversations[user_id] = []          # yangi suhbat

    welcome = (
        "Assalomu alaykum! 👋\n\n"
        "Men *Sardor AKA* — Style House do'konining maslahatchi xodimi.\n\n"
        "Bizda bor:\n"
        "👟 Brendoviy krossovkalar\n"
        "👔 Ko'ylaklar (zig'ir, polo, oxford)\n"
        "👕 Futbolkalar\n"
        "👖 Shimlar\n"
        "🧥 Kurtkalar\n\n"
        "Nima qidirmoqdasiz, aka/opa? Yordam berishdan xursandman! 😊"
    )
    await update.message.reply_text(welcome, parse_mode="Markdown")


async def cmd_catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    categories = {}
    for p in CATALOG:
        categories.setdefault(p["category"], []).append(p)

    text_parts = ["📦 *Bizning to'liq assortimentimiz:*\n"]
    cat_labels = {
        "krossovkalar": "👟 Krossovkalar",
        "ko'ylaklar":   "👔 Ko'ylaklar",
        "futbolkalar":  "👕 Futbolkalar",
        "shimlar":      "👖 Shimlar",
        "kurtkalar":    "🧥 Kurtkalar",
    }
    for cat, products in categories.items():
        label = cat_labels.get(cat, cat.capitalize())
        text_parts.append(f"\n*{label}*")
        for p in products:
            text_parts.append(f"  • {p['name']} — {p['price_text']}")

    text_parts.append("\n\nBiror narsa yoqdimi? Yozib qoling, aka! 😊")
    await update.message.reply_text("\n".join(text_parts), parse_mode="Markdown")


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_msg = update.message.text.strip()

    if user_id not in conversations:
        conversations[user_id] = []

    conversations[user_id].append({"role": "user", "content": user_msg})

    # Typing indicator
    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action="typing"
    )

    # Claude API call
    try:
        response = claude.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=conversations[user_id],
        )
        raw_reply = response.content[0].text
    except Exception as e:
        logger.error(f"Claude API error: {e}")
        await update.message.reply_text(
            "Kechirasiz, aka, hozir texnik muammo bor. Bir daqiqadan so'ng urinib ko'ring 🙏"
        )
        return

    # Save to history
    conversations[user_id].append({"role": "assistant", "content": raw_reply})

    # Parse text + product IDs
    text_part, product_ids = parse_response(raw_reply)

    # Send text
    if text_part:
        await update.message.reply_text(text_part, parse_mode="Markdown")

    # Send product photos
    if product_ids:
        products = get_products_by_ids(product_ids)
        for product in products:
            caption = build_caption(product)
            photo_url = product["photos"][0]
            try:
                await context.bot.send_photo(
                    chat_id=update.effective_chat.id,
                    photo=photo_url,
                    caption=caption,
                    parse_mode="Markdown",
                )
            except Exception as e:
                logger.warning(f"Photo send error for {product['id']}: {e}")
                # Fallback: text only
                await update.message.reply_text(
                    f"🖼 _(Rasm yuklanmadi)_\n\n{caption}",
                    parse_mode="Markdown",
                )


# ─── Main ──────────────────────────────────────────────

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start",   cmd_start))
    app.add_handler(CommandHandler("katalog", cmd_catalog))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("✅ Style House bot ishga tushdi — Sardor AKA sizga xizmat qilmoqda!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
