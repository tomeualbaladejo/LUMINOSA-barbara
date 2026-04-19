from copy import deepcopy


CATEGORY_META = {
    "face": {
        "slug": "face",
        "name": "Rostro",
        "description": "Esenciales de tez luminosa con un acabado difuminado y favorecedor.",
        "image": "images/foundation-model.svg",
    },
    "eyes": {
        "slug": "eyes",
        "name": "Ojos",
        "description": "Definición refinada y pigmento luminoso para cada mirada.",
        "image": "images/glow-quad-palette.svg",
    },
    "lips": {
        "slug": "lips",
        "name": "Labios",
        "description": "Hidratación, brillo y color pensados para un acabado impecable.",
        "image": "images/hydra-shine-lip-gloss.svg",
    },
}


PRODUCTS = [
    {
        "slug": "liquid-foundation",
        "name": "LUMINOSA Base Fluida",
        "category": "face",
        "price": 56,
        "rating": 4.9,
        "reviews": 128,
        "image": "images/foundation-bottle.svg",
        "gallery": ["images/foundation-bottle.svg", "images/foundation-model.svg"],
        "short_description": "Una base satinada y ligera que perfecciona la piel sin perder su naturalidad.",
        "description": "Diseñada para difuminar la textura y realzar la luminosidad natural, esta fórmula ligera como un sérum se funde con la piel con un acabado de segunda piel. Su textura es ingrávida, la cobertura modulable y el resultado final se siente pulido, luminoso y muy actual.",
        "benefits": ["Cobertura media modulable", "Acabado satinado soft-focus", "Envase airless en oro rosado"],
        "shades": ["Beige neutro", "Nude cálido", "Arena dorada"],
        "featured": True,
        "best_seller": True,
        "new_arrival": False,
    },
    {
        "slug": "veil-skin-tint",
        "name": "Veil Skin Tint",
        "category": "face",
        "price": 44,
        "rating": 4.8,
        "reviews": 86,
        "image": "images/foundation-model.svg",
        "gallery": ["images/foundation-model.svg", "images/foundation-bottle.svg"],
        "short_description": "Un tinte ultraligero que unifica el tono y deja una luminosidad fresca y natural.",
        "description": "Para los días de maquillaje imperceptible, Veil Skin Tint suaviza e hidrata respetando la personalidad de tu piel. Aporta un acabado limpio y sutilmente radiante que se mantiene bonito de la mañana a la noche.",
        "benefits": ["Cobertura ligera y luminosa", "Confort durante todo el día", "Textura inspirada en el cuidado facial"],
        "featured": False,
        "best_seller": False,
        "new_arrival": True,
    },
    {
        "slug": "glow-quad-palette",
        "name": "Paleta Glow Quad",
        "category": "eyes",
        "price": 49,
        "rating": 4.9,
        "reviews": 142,
        "image": "images/glow-quad-palette.svg",
        "gallery": ["images/glow-quad-palette.svg", "images/volume-mascara.svg"],
        "short_description": "Cuatro tonos neutros de inspiración editorial para definir y dar dimensión con luz.",
        "description": "Un cuarteto refinado de pigmentos sedosos en acabados shimmer, satinado y mate. La paleta va de una calidez cotidiana a una mirada de noche sutilmente esculpida con tonos que favorecen y se difuminan con facilidad.",
        "benefits": ["Alta pigmentación", "Textura sedosa y fácil de difuminar", "Armonía de tonos de día a noche"],
        "featured": False,
        "best_seller": True,
        "new_arrival": False,
    },
    {
        "slug": "volume-mascara",
        "name": "Máscara Volume",
        "category": "eyes",
        "price": 34,
        "rating": 4.7,
        "reviews": 94,
        "image": "images/volume-mascara.svg",
        "gallery": ["images/volume-mascara.svg", "images/glow-quad-palette.svg"],
        "short_description": "Longitud, curvatura y definición con un negro intenso de acabado brillante.",
        "description": "Su cepillo de precisión separa cada pestaña mientras la fórmula, rica pero ligera, crea volumen con densidad y sin apelmazar. El resultado es una mirada abierta, elegante y duradera.",
        "benefits": ["Cepillo anti-grumos", "Efecto pestaña elevada", "Negro profundo y brillante"],
        "featured": False,
        "best_seller": True,
        "new_arrival": False,
    },
    {
        "slug": "hydra-shine-lip-gloss",
        "name": "Gloss Hydra-Shine",
        "category": "lips",
        "price": 31,
        "rating": 4.9,
        "reviews": 176,
        "image": "images/hydra-shine-lip-gloss.svg",
        "gallery": ["images/hydra-shine-lip-gloss.svg", "images/foundation-model.svg"],
        "short_description": "Un gloss rosa envolvente con brillo espejo y una sensación cómoda e hidratante.",
        "description": "Enriquecido con confort y un delicado reflejo nacarado, Hydra-Shine envuelve los labios en un acabado jugoso y brillante. Su textura es suave, nada pegajosa, y aporta un toque pulido tanto sola como sobre labial.",
        "benefits": ["Brillo efecto espejo", "Fórmula centrada en el confort", "Sutil destello rosado"],
        "shades": ["Velo pétalo", "Halo rosado", "Champán suave"],
        "featured": True,
        "best_seller": True,
        "new_arrival": True,
    },
    {
        "slug": "petal-lustre-balm",
        "name": "Bálsamo Petal Lustre",
        "category": "lips",
        "price": 28,
        "rating": 4.6,
        "reviews": 63,
        "image": "images/hydra-shine-lip-gloss.svg",
        "gallery": ["images/hydra-shine-lip-gloss.svg", "images/foundation-bottle.svg"],
        "short_description": "Un híbrido entre bálsamo y gloss que deja los labios suaves, cuidados y con un tono delicado.",
        "description": "Petal Lustre Balm combina el confort de un tratamiento con un acabado rosado translúcido. Está pensado para retoques rápidos, belleza natural con intención y un brillo elegante que se siente lujoso.",
        "benefits": ["Núcleo bálsamo hidratante", "Tinte sutil y pulido", "Esencial para llevar siempre contigo"],
        "featured": False,
        "best_seller": False,
        "new_arrival": True,
    },
]


TESTIMONIALS = [
    {"name": "Mila R.", "quote": "Las texturas se sienten elegantes, el packaging es precioso y cada acabado se ve sofisticado sobre la piel."},
    {"name": "Sofia T.", "quote": "LUMINOSA tiene ese equilibrio poco común entre suavidad y sofisticación. Nada resulta excesivo."},
    {"name": "Nadia C.", "quote": "La base se ha convertido en mi imprescindible diario. Radiante, natural y discretamente lujosa."},
]


NAV_LINKS = [
    {"endpoint": "home", "label": "Inicio"},
    {"endpoint": "shop", "label": "Tienda"},
    {"endpoint": "shop", "label": "Más vendidos", "params": {"sort": "best-selling"}},
    {"endpoint": "about", "label": "Sobre nosotros"},
    {"endpoint": "contact", "label": "Contacto"},
]


def all_products():
    return deepcopy(PRODUCTS)


def category_meta():
    return deepcopy(CATEGORY_META)


def get_category(slug):
    return deepcopy(CATEGORY_META.get(slug))


def get_product(slug):
    for product in PRODUCTS:
        if product["slug"] == slug:
            return deepcopy(product)
    return None


def get_products_by_category(slug):
    return [deepcopy(product) for product in PRODUCTS if product["category"] == slug]


def best_sellers():
    return [deepcopy(product) for product in PRODUCTS if product.get("best_seller")]


def new_arrivals():
    return [deepcopy(product) for product in PRODUCTS if product.get("new_arrival")]


def related_products(product, limit=3):
    matches = [deepcopy(item) for item in PRODUCTS if item["slug"] != product["slug"] and item["category"] == product["category"]]
    return matches[:limit]


def filter_products(products, search="", category="all", price="all", sort="featured"):
    items = list(products)
    search_text = search.strip().lower()

    if category != "all":
        items = [item for item in items if item["category"] == category]

    if price == "under-35":
        items = [item for item in items if item["price"] < 35]
    elif price == "35-50":
        items = [item for item in items if 35 <= item["price"] <= 50]
    elif price == "50+":
        items = [item for item in items if item["price"] > 50]

    if search_text:
        items = [item for item in items if search_text in f"{item['name']} {item['short_description']}".lower()]

    if sort == "price-low":
        items.sort(key=lambda item: item["price"])
    elif sort == "price-high":
        items.sort(key=lambda item: item["price"], reverse=True)
    elif sort == "newest":
        items.sort(key=lambda item: item.get("new_arrival", False), reverse=True)
    elif sort == "best-selling":
        items.sort(key=lambda item: item.get("best_seller", False), reverse=True)
    else:
        items.sort(key=lambda item: item.get("featured", False), reverse=True)

    return items
