"""
Expanded demo catalog for AI Dress.

Run with:  python seed_data.py

This creates outfits for EVERY category (male + female) and a full set of
component products for every outfit, so no page in the app is ever empty.

To reset and re-seed from scratch:
    rm ai_dress.db        (Windows:  del ai_dress.db)
    python seed_data.py
"""
from database import Base, engine, SessionLocal
import models

Base.metadata.create_all(bind=engine)
db = SessionLocal()

IMG = {
    "suit": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600",
    "gown": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=600",
    "casual": "https://images.unsplash.com/photo-1490114538077-0a7f8cb49891?w=600",
    "gym": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=600",
    "party": "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?w=600",
    "traditional": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600",
    "trek": "https://images.unsplash.com/photo-1551632811-561732d1e306?w=600",
    "tour": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=600",
    "formal": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600",
    "shirt": "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=600",
    "shoes": "https://images.unsplash.com/photo-1549298916-b41d501d3772?w=600",
    "watch": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
    "belt": "https://images.unsplash.com/photo-1624222247344-550fb60583dc?w=600",
    "bag": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=600",
    "jewel": "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=600",
}

SHOP = "https://www.example-retailer.com/products"

# category key -> (male category name, female category name, image, style)
CATEGORY_SPEC = [
    ("gym",         "Gym Costume",          "Gym Wear",          IMG["gym"],         "Sporty"),
    ("marriage",    "Marriage Costume",     "Marriage Wear",     IMG["suit"],        "Formal"),
    ("engagement",  "Engagement Costume",   "Engagement Wear",   IMG["party"],       "Semi-Formal"),
    ("function",    "Function Costume",     "Function Wear",     IMG["traditional"], "Ethnic"),
    ("tour",        "Tour Costume",         "Tour Wear",         IMG["tour"],        "Comfort"),
    ("trekking",    "Trekking Costume",     "Trekking Wear",     IMG["trek"],        "Outdoor"),
    ("party",       "Party Costume",        "Party Wear",        IMG["party"],       "Party"),
    ("casual",      "Casual Wear",          "Casual Wear",       IMG["casual"],      "Casual"),
    ("formal",      "Formal Wear",          "Formal Wear",       IMG["formal"],      "Formal"),
    ("traditional", "Traditional Wear",     "Traditional Wear",  IMG["traditional"], "Ethnic"),
]

# category key -> list of (outfit name, description, price, image) for MALE
MALE_OUTFITS = {
    "gym": [
        ("Performance Training Set", "Breathable training tee with stretch joggers.", 79, IMG["gym"]),
        ("Compression Workout Kit", "Compression top and shorts for heavy sessions.", 95, IMG["gym"]),
        ("Everyday Gym Combo", "Loose cotton tee with tapered track pants.", 65, IMG["gym"]),
    ],
    "marriage": [
        ("Classic Wedding Suit", "Tailored three-piece suit for a formal wedding.", 249, IMG["suit"]),
        ("Modern Wedding Outfit", "Contemporary slim-cut wedding formalwear.", 289, IMG["suit"]),
        ("Premium Sherwani Look", "Embroidered sherwani with matching accessories.", 320, IMG["traditional"]),
    ],
    "engagement": [
        ("Blush Engagement Suit", "Light-toned suit with soft pastel accents.", 215, IMG["party"]),
        ("Velvet Blazer Ensemble", "Velvet blazer with tailored trousers.", 245, IMG["suit"]),
        ("Indo-Western Set", "Fusion jacket over kurta and trousers.", 198, IMG["traditional"]),
    ],
    "function": [
        ("Festive Kurta Set", "Silk kurta with churidar and stole.", 135, IMG["traditional"]),
        ("Nehru Jacket Combo", "Kurta paired with a printed Nehru jacket.", 160, IMG["traditional"]),
        ("Smart Function Look", "Printed shirt with structured chinos.", 110, IMG["casual"]),
    ],
    "tour": [
        ("Weekend Travel Set", "Breathable shirt with quick-dry cargo pants.", 89, IMG["tour"]),
        ("Coastal Holiday Look", "Linen shirt with relaxed shorts.", 75, IMG["casual"]),
        ("City Explorer Combo", "Polo tee with stretch travel trousers.", 82, IMG["tour"]),
    ],
    "trekking": [
        ("Trail Ready Kit", "Moisture-wicking layer with hiking trousers.", 145, IMG["trek"]),
        ("Mountain Layer Set", "Insulated jacket with trekking base layers.", 185, IMG["trek"]),
        ("Day Hike Combo", "Light shell jacket with convertible pants.", 120, IMG["trek"]),
    ],
    "party": [
        ("Midnight Party Look", "Dark satin shirt with slim black trousers.", 130, IMG["party"]),
        ("Statement Blazer Set", "Patterned blazer over a plain tee.", 175, IMG["suit"]),
        ("Smart Casual Night Out", "Textured shirt with tailored denim.", 105, IMG["casual"]),
    ],
    "casual": [
        ("Everyday Denim Look", "Cotton tee with straight-fit denim.", 68, IMG["casual"]),
        ("Layered Weekend Set", "Overshirt layered on a plain crew tee.", 88, IMG["casual"]),
        ("Relaxed Linen Combo", "Linen shirt with drawstring trousers.", 79, IMG["casual"]),
    ],
    "formal": [
        ("Office Essential Suit", "Charcoal two-piece for daily office wear.", 199, IMG["formal"]),
        ("Business Meeting Look", "Crisp shirt with tailored formal trousers.", 125, IMG["formal"]),
        ("Executive Navy Suit", "Structured navy suit with fine detailing.", 235, IMG["suit"]),
    ],
    "traditional": [
        ("Silk Dhoti Set", "Traditional silk dhoti with angavastram.", 118, IMG["traditional"]),
        ("Classic Kurta Pyjama", "Cotton kurta with matching pyjama.", 92, IMG["traditional"]),
        ("Festive Panche Look", "Handloom veshti with a silk-bordered shirt.", 105, IMG["traditional"]),
    ],
}

FEMALE_OUTFITS = {
    "gym": [
        ("Active Studio Set", "Supportive sports top with high-rise leggings.", 85, IMG["gym"]),
        ("Seamless Training Kit", "Seamless set built for stretch and movement.", 99, IMG["gym"]),
        ("Everyday Gym Combo", "Relaxed tee with performance leggings.", 70, IMG["gym"]),
    ],
    "marriage": [
        ("Elegant Wedding Gown", "Flowing gown with embroidered detailing.", 349, IMG["gown"]),
        ("Bridal Silk Saree Look", "Handwoven silk saree with jewellery set.", 395, IMG["traditional"]),
        ("Designer Lehenga Set", "Embellished lehenga with dupatta.", 420, IMG["traditional"]),
    ],
    "engagement": [
        ("Pastel Engagement Gown", "Soft pastel gown with delicate beadwork.", 275, IMG["gown"]),
        ("Embroidered Anarkali", "Floor-length anarkali with fine embroidery.", 240, IMG["traditional"]),
        ("Contemporary Ring Set", "Structured dress with statement accessories.", 210, IMG["party"]),
    ],
    "function": [
        ("Festive Saree Look", "Georgette saree with contrast blouse.", 165, IMG["traditional"]),
        ("Printed Kurta Set", "Printed kurta with palazzo and dupatta.", 128, IMG["traditional"]),
        ("Occasion Midi Dress", "Midi dress suited for daytime functions.", 140, IMG["casual"]),
    ],
    "tour": [
        ("Travel Comfort Set", "Breathable top with wide-leg travel pants.", 92, IMG["tour"]),
        ("Beach Holiday Look", "Flowy cotton dress with sun accessories.", 78, IMG["casual"]),
        ("City Walk Combo", "Knit top with stretch jeans and sneakers.", 85, IMG["tour"]),
    ],
    "trekking": [
        ("Trail Performance Set", "Quick-dry layer with hiking trousers.", 150, IMG["trek"]),
        ("Alpine Layer Kit", "Insulated jacket with thermal base layers.", 190, IMG["trek"]),
        ("Day Trek Combo", "Light shell with convertible trek pants.", 125, IMG["trek"]),
    ],
    "party": [
        ("Midnight Cocktail Dress", "Fitted cocktail dress with subtle shimmer.", 155, IMG["party"]),
        ("Sequin Evening Look", "Sequinned top with tailored trousers.", 168, IMG["party"]),
        ("Slip Dress Ensemble", "Satin slip dress with layered jewellery.", 135, IMG["gown"]),
    ],
    "casual": [
        ("Everyday Denim Look", "Cotton tee with high-rise straight jeans.", 72, IMG["casual"]),
        ("Relaxed Linen Set", "Linen shirt with matching wide trousers.", 89, IMG["casual"]),
        ("Weekend Knit Combo", "Soft knit top with pleated skirt.", 80, IMG["casual"]),
    ],
    "formal": [
        ("Office Blazer Set", "Structured blazer with tailored trousers.", 185, IMG["formal"]),
        ("Business Shirt Look", "Crisp shirt with pencil skirt.", 120, IMG["formal"]),
        ("Executive Suit Set", "Neutral-tone suit for client meetings.", 220, IMG["formal"]),
    ],
    "traditional": [
        ("Kanjivaram Silk Saree", "Classic silk saree with temple border.", 280, IMG["traditional"]),
        ("Cotton Handloom Saree", "Light handloom saree for daily wear.", 110, IMG["traditional"]),
        ("Salwar Kameez Set", "Traditional salwar set with dupatta.", 98, IMG["traditional"]),
    ],
}

# Component templates: (product_type, name suffix, brand, price, image, size, color, rating)
MALE_COMPONENTS = [
    ("Blazer",  "Tailored Blazer",      "Hugo & Fitch", 129, IMG["suit"],   "M",  "Navy",  4.5),
    ("Shirt",   "Cotton Dress Shirt",   "Hugo & Fitch", 39,  IMG["shirt"],  "M",  "White", 4.7),
    ("Pant",    "Tailored Trousers",    "Hugo & Fitch", 59,  IMG["formal"], "32", "Navy",  4.4),
    ("Shoes",   "Leather Oxford Shoes", "Carrington",   89,  IMG["shoes"],  "9",  "Black", 4.6),
    ("Watch",   "Steel Chronograph",    "Meridian",     149, IMG["watch"],  "One Size", "Silver", 4.3),
    ("Belt",    "Leather Formal Belt",  "Carrington",   35,  IMG["belt"],   "34", "Black", 4.2),
]

FEMALE_COMPONENTS = [
    ("Top",       "Signature Top",        "Belle Atelier", 79,  IMG["gown"],   "M", "Ivory", 4.6),
    ("Bottom",    "Matched Bottom",       "Belle Atelier", 69,  IMG["casual"], "M", "Beige", 4.4),
    ("Footwear",  "Block Heel Sandals",   "Verona",        95,  IMG["shoes"],  "7", "Nude",  4.5),
    ("Jewellery", "Statement Jewel Set",  "Aurelle",       120, IMG["jewel"],  "One Size", "Gold", 4.7),
    ("Bag",       "Structured Handbag",   "Verona",        110, IMG["bag"],    "One Size", "Tan", 4.3),
    ("Watch",     "Slim Dial Watch",      "Meridian",      135, IMG["watch"],  "One Size", "Rose Gold", 4.4),
]


def slug(text):
    return text.lower().replace(" ", "-").replace("&", "and")


def seed():
    if db.query(models.Category).first():
        print("Database already has data.")
        print("To re-seed from scratch, delete ai_dress.db and run this again.")
        return

    cat_lookup = {}

    # --- Categories ---
    for key, male_name, female_name, image, style in CATEGORY_SPEC:
        for gender, name in [(models.Gender.male, male_name), (models.Gender.female, female_name)]:
            cat = models.Category(
                category_name=name,
                gender=gender,
                image=image,
                description=f"Curated {name.lower()} looks, styled as complete outfits.",
            )
            db.add(cat)
            cat_lookup[(key, gender)] = cat
    db.commit()

    outfit_count = 0
    product_count = 0

    # --- Outfits + their component products ---
    for key, male_name, female_name, image, style in CATEGORY_SPEC:
        for gender, outfit_map, components in [
            (models.Gender.male, MALE_OUTFITS, MALE_COMPONENTS),
            (models.Gender.female, FEMALE_OUTFITS, FEMALE_COMPONENTS),
        ]:
            category = cat_lookup[(key, gender)]
            for outfit_name, desc, price, outfit_img in outfit_map[key]:
                outfit = models.Outfit(
                    category_id=category.category_id,
                    outfit_name=outfit_name,
                    image=outfit_img,
                    description=desc,
                    price=price,
                    style=style,
                    sizes="S,M,L,XL" if gender == models.Gender.male else "XS,S,M,L",
                )
                db.add(outfit)
                db.commit()
                db.refresh(outfit)
                outfit_count += 1

                for ptype, pname_suffix, brand, pprice, pimg, psize, pcolor, prating in components:
                    product = models.Product(
                        outfit_id=outfit.outfit_id,
                        product_type=ptype,
                        product_name=f"{outfit_name.split()[0]} {pname_suffix}",
                        brand=brand,
                        price=pprice,
                        image=pimg,
                        size=psize,
                        color=pcolor,
                        rating=prating,
                        description=f"{pname_suffix} styled to complete the {outfit_name}.",
                        shopping_url=f"{SHOP}/{slug(outfit_name)}-{slug(ptype)}",
                    )
                    db.add(product)
                    product_count += 1
            db.commit()

    print("Seeding complete:")
    print(f"  Categories: {len(cat_lookup)}")
    print(f"  Outfits:    {outfit_count}")
    print(f"  Products:   {product_count}")


if __name__ == "__main__":
    seed()
