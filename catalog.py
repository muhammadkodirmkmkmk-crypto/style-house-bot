"""
Style House — Mahsulotlar katalogi
Rasmlarni o'zgartirish uchun: har bir mahsulotdagi "photos" ro'yxatini yangilang
"""

CATALOG = [

    # ═══════════════════════════════════════════
    #  👟  KROSSOVKALAR
    # ═══════════════════════════════════════════
    {
        "id": "K001",
        "category": "krossovkalar",
        "name": "Nike Air Force 1 '07",
        "brand": "Nike",
        "price": 1_200_000,
        "price_text": "1 200 000 so'm",
        "sizes": ["40", "41", "42", "43", "44", "45"],
        "colors": ["Oq", "Qora", "Qora/Oq"],
        "description": "Klassik legendar krossovka — har qanday uslubga mos",
        "keywords": ["nike", "air force", "af1", "krossovka", "kros", "poyabzal", "oyoq kiyim", "tufli"],
        # 👇 Shu yerga o'z rasmlaringiz URL yoki file_id ni kiriting
        "photos": [
            "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=700&q=80"
        ],
    },
    {
        "id": "K002",
        "category": "krossovkalar",
        "name": "Adidas Ultraboost 22",
        "brand": "Adidas",
        "price": 1_450_000,
        "price_text": "1 450 000 so'm",
        "sizes": ["40", "41", "42", "43", "44"],
        "colors": ["Qora", "Oq", "Kulrang"],
        "description": "Eng yumshoq podoshvali sport krossovkasi, yugurish uchun ideal",
        "keywords": ["adidas", "ultraboost", "krossovka", "sport", "yugurish", "running"],
        "photos": [
            "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=700&q=80"
        ],
    },
    {
        "id": "K003",
        "category": "krossovkalar",
        "name": "Air Jordan 1 Retro High OG",
        "brand": "Jordan / Nike",
        "price": 2_100_000,
        "price_text": "2 100 000 so'm",
        "sizes": ["40", "41", "42", "43", "44", "45"],
        "colors": ["Qizil/Qora/Oq (Chicago)", "Ko'k/Oq (Royal)"],
        "description": "Barcha zamonlarning eng mashhur krossovkasi — kollektor uchun must-have",
        "keywords": ["jordan", "air jordan", "jordan 1", "aj1", "nike", "krossovka", "kollektor"],
        "photos": [
            "https://images.unsplash.com/photo-1556906781-9a412961a28c?w=700&q=80"
        ],
    },
    {
        "id": "K004",
        "category": "krossovkalar",
        "name": "New Balance 574",
        "brand": "New Balance",
        "price": 980_000,
        "price_text": "980 000 so'm",
        "sizes": ["40", "41", "42", "43", "44"],
        "colors": ["Kulrang/Ko'k", "Yashil", "Qora"],
        "description": "Qulay retro uslubdagi kundalik krossovka",
        "keywords": ["new balance", "nb", "574", "krossovka", "retro", "kundalik"],
        "photos": [
            "https://images.unsplash.com/photo-1539185441755-769473a23570?w=700&q=80"
        ],
    },
    {
        "id": "K005",
        "category": "krossovkalar",
        "name": "Puma Suede Classic",
        "brand": "Puma",
        "price": 760_000,
        "price_text": "760 000 so'm",
        "sizes": ["40", "41", "42", "43", "44", "45"],
        "colors": ["Qora/Oq", "Ko'k", "Qizil/Oq"],
        "description": "Zamshdan tayyorlangan klassik Puma, ko'cha uslubi uchun",
        "keywords": ["puma", "suede", "krossovka", "zamsh"],
        "photos": [
            "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?w=700&q=80"
        ],
    },

    # ═══════════════════════════════════════════
    #  👔  KO'YLAKLAR (Shirts)
    # ═══════════════════════════════════════════
    {
        "id": "S001",
        "category": "ko'ylaklar",
        "name": "Lacoste Polo Ko'ylak",
        "brand": "Lacoste",
        "price": 780_000,
        "price_text": "780 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Oq", "Ko'k", "Yashil", "Qizil", "Qora"],
        "description": "Klassik Lacoste polo, 100% paxta, timsollar bilan",
        "keywords": ["polo", "lacoste", "ko'ylak", "shirt", "paxta"],
        "photos": [
            "https://images.unsplash.com/photo-1586363104862-3a5e2ab60d99?w=700&q=80"
        ],
    },
    {
        "id": "S002",
        "category": "ko'ylaklar",
        "name": "Tommy Hilfiger Chiziqli Ko'ylak",
        "brand": "Tommy Hilfiger",
        "price": 850_000,
        "price_text": "850 000 so'm",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["Oq/Ko'k chiziqli", "Qizil/Oq chiziqli"],
        "description": "Klassik Tommy chiziqli ko'ylak, casual va smart uchun",
        "keywords": ["tommy", "hilfiger", "ko'ylak", "shirt", "chiziqli", "striped"],
        "photos": [
            "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=700&q=80"
        ],
    },
    {
        "id": "S003",
        "category": "ko'ylaklar",
        "name": "Zara Zig'ir Ko'ylak",
        "brand": "Zara",
        "price": 420_000,
        "price_text": "420 000 so'm",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["Oq", "Bej", "Ko'k", "Yashil", "Kulrang"],
        "description": "Nafas oluvchi zig'ir ko'ylak — yoz uchun ideal tanlov",
        "keywords": ["zig'ir", "zigir", "kanop", "linen", "zara", "ko'ylak", "yozgi", "shirt", "yengil"],
        "photos": [
            "https://images.unsplash.com/photo-1602810316498-ab67cf68c8e1?w=700&q=80"
        ],
    },
    {
        "id": "S004",
        "category": "ko'ylaklar",
        "name": "Massimo Dutti Premium Zig'ir",
        "brand": "Massimo Dutti",
        "price": 720_000,
        "price_text": "720 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Oq", "Kulrang", "Bej", "Ko'k"],
        "description": "Mukammal kesimli premium zig'ir ko'ylak — biznes casual uchun ham",
        "keywords": ["zig'ir", "zigir", "linen", "massimo", "dutti", "premium", "ko'ylak", "biznes"],
        "photos": [
            "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=700&q=80"
        ],
    },
    {
        "id": "S005",
        "category": "ko'ylaklar",
        "name": "Ralph Lauren Oxford Ko'ylak",
        "brand": "Ralph Lauren",
        "price": 950_000,
        "price_text": "950 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Oq", "Ko'k", "Pushti", "Sariq"],
        "description": "Ikonik Oxford matosidan tayyor RL ko'ylag'i — har kuni kiysa bo'ladi",
        "keywords": ["ralph", "lauren", "oxford", "ko'ylak", "shirt", "klasik", "button down"],
        "photos": [
            "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=700&q=80"
        ],
    },

    # ═══════════════════════════════════════════
    #  👕  FUTBOLKALAR (T-Shirts)
    # ═══════════════════════════════════════════
    {
        "id": "T001",
        "category": "futbolkalar",
        "name": "Supreme Box Logo Tee",
        "brand": "Supreme",
        "price": 680_000,
        "price_text": "680 000 so'm",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["Oq", "Qora", "Qizil"],
        "description": "Ko'chaning ikonasi — Supreme box logo futbolka",
        "keywords": ["supreme", "futbolka", "t-shirt", "street", "box logo", "hype"],
        "photos": [
            "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=700&q=80"
        ],
    },
    {
        "id": "T002",
        "category": "futbolkalar",
        "name": "Stone Island Logo Tee",
        "brand": "Stone Island",
        "price": 1_100_000,
        "price_text": "1 100 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Qora", "Oq", "Kulrang", "Ko'k"],
        "description": "Premium Stone Island, yeng ustida kompas logosi bilan",
        "keywords": ["stone island", "futbolka", "t-shirt", "premium", "italian"],
        "photos": [
            "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=700&q=80"
        ],
    },
    {
        "id": "T003",
        "category": "futbolkalar",
        "name": "Essentials Fear of God",
        "brand": "Fear of God Essentials",
        "price": 890_000,
        "price_text": "890 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Qora", "Kulrang", "Krem"],
        "description": "Oversize kesimli minimalstik Essentials futbolka",
        "keywords": ["essentials", "fear of god", "fog", "futbolka", "oversized", "minimal"],
        "photos": [
            "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=700&q=80"
        ],
    },
    {
        "id": "T004",
        "category": "futbolkalar",
        "name": "Gucci GG Logo Tee",
        "brand": "Gucci",
        "price": 2_800_000,
        "price_text": "2 800 000 so'm",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["Qora", "Oq"],
        "description": "Original Gucci logo futbolkasi — luxury kiyim ixlosmandlari uchun",
        "keywords": ["gucci", "futbolka", "t-shirt", "luxury", "brendoviy", "original"],
        "photos": [
            "https://images.unsplash.com/photo-1529374255404-311a2a4f1fd9?w=700&q=80"
        ],
    },

    # ═══════════════════════════════════════════
    #  👖  SHIMLAR (Pants / Jeans)
    # ═══════════════════════════════════════════
    {
        "id": "P001",
        "category": "shimlar",
        "name": "Levi's 501 Original Jins",
        "brand": "Levi's",
        "price": 680_000,
        "price_text": "680 000 so'm",
        "sizes": ["28/32", "30/32", "32/32", "34/32", "36/32"],
        "colors": ["Medium Blue", "Qora", "Stonewash"],
        "description": "1873-yildan beri ishlab chiqilgan original straight-fit jins",
        "keywords": ["jins", "levi's", "levis", "501", "shim", "denim", "straight"],
        "photos": [
            "https://images.unsplash.com/photo-1542272604-787c3835535d?w=700&q=80"
        ],
    },
    {
        "id": "P002",
        "category": "shimlar",
        "name": "Zara Kargo Shim",
        "brand": "Zara",
        "price": 520_000,
        "price_text": "520 000 so'm",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["Bej", "Zarg'aldoq yashil", "Qora"],
        "description": "Zamonaviy kargo, qulay katta cho'ntaklari bilan",
        "keywords": ["kargo", "cargo", "shim", "zara", "pants", "ko'cha"],
        "photos": [
            "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=700&q=80"
        ],
    },

    # ═══════════════════════════════════════════
    #  🧥  KURTKALAR (Jackets)
    # ═══════════════════════════════════════════
    {
        "id": "J001",
        "category": "kurtkalar",
        "name": "The North Face Puffer",
        "brand": "The North Face",
        "price": 1_950_000,
        "price_text": "1 950 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Qora", "Ko'k", "Yashil"],
        "description": "Issiq, engil, suv o'tkazmaydigan to'ldirma kurtka — qish uchun ideal",
        "keywords": ["kurtka", "jacket", "north face", "tnf", "puffer", "qish", "issiq", "paxmoq"],
        "photos": [
            "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=700&q=80"
        ],
    },
    {
        "id": "J002",
        "category": "kurtkalar",
        "name": "Carhartt Detroit Jacket",
        "brand": "Carhartt",
        "price": 1_350_000,
        "price_text": "1 350 000 so'm",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "colors": ["Jigarrang", "Qora", "Yashil"],
        "description": "Bardoshli Carhartt kurtka — workwear klassikasi, hozir ham trenddа",
        "keywords": ["carhartt", "kurtka", "jacket", "workwear", "detroit"],
        "photos": [
            "https://images.unsplash.com/photo-1548126032-079a0fb0099d?w=700&q=80"
        ],
    },
]
