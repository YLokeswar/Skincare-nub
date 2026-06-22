"""
Skincare Hub - Recommendation Engine
Provides routines, product suggestions, and ingredient guidance.
"""

# ════════════════════════════════════════════════════════════
#  SKINCARE ROUTINES  (AM / PM by skin type)
# ════════════════════════════════════════════════════════════
ROUTINES = {
    "Normal": {
        "morning": [
            ("🧴 Gentle Cleanser", "Wash with a mild, sulfate-free cleanser"),
            ("💧 Hydrating Toner", "Apply alcohol-free toner with hyaluronic acid"),
            ("✨ Vitamin C Serum", "Antioxidant protection for radiant skin"),
            ("🧊 Lightweight Moisturizer", "Gel-cream with niacinamide"),
            ("☀️ SPF 30+ Sunscreen", "Broad-spectrum, non-greasy formula"),
        ],
        "evening": [
            ("🧴 Gentle Cleanser", "Remove makeup and impurities"),
            ("💧 Hydrating Toner", "Prep skin for treatments"),
            ("🌙 Retinol Serum (2-3x/week)", "Promote cell turnover"),
            ("🧊 Night Moisturizer", "Rich cream to repair overnight"),
        ],
    },
    "Oily": {
        "morning": [
            ("🫧 Foaming Gel Cleanser", "Salicylic acid or tea tree based"),
            ("💧 BHA Toner", "2% salicylic acid to control oil"),
            ("✨ Niacinamide Serum", "Minimize pores and regulate sebum"),
            ("🧊 Oil-Free Gel Moisturizer", "Lightweight, non-comedogenic"),
            ("☀️ Matte SPF 50", "Oil-control sunscreen"),
        ],
        "evening": [
            ("🫧 Double Cleanse", "Oil cleanser → foaming cleanser"),
            ("💧 BHA Toner", "Deep pore cleansing"),
            ("🌙 Retinoid Treatment", "Prevent breakouts, smooth texture"),
            ("🧊 Lightweight Night Gel", "Hydrate without clogging pores"),
        ],
    },
    "Dry": {
        "morning": [
            ("🧴 Cream Cleanser", "Hydrating, non-stripping formula"),
            ("💧 Hydrating Essence", "Multiple layers of hydration"),
            ("✨ Hyaluronic Acid Serum", "Attract and lock in moisture"),
            ("🧊 Rich Moisturizer", "Ceramide-based barrier cream"),
            ("☀️ Hydrating SPF 50", "Moisturizing sunscreen"),
        ],
        "evening": [
            ("🧴 Cream Cleanser", "Gentle removal of impurities"),
            ("💧 Hydrating Toner", "Layer hydration"),
            ("✨ Facial Oil", "Rosehip or squalane oil"),
            ("🧊 Overnight Sleeping Mask", "Intense hydration repair"),
        ],
    },
    "Combination": {
        "morning": [
            ("🧴 Balanced Gel Cleanser", "pH-balanced, gentle formula"),
            ("💧 Balancing Toner", "Niacinamide + hyaluronic acid"),
            ("✨ Niacinamide Serum", "Balance oil and hydration"),
            ("🧊 Lightweight Moisturizer", "Gel-cream for T-zone balance"),
            ("☀️ Light SPF 50", "Non-comedogenic sunscreen"),
        ],
        "evening": [
            ("🧴 Gel Cleanser", "Thorough yet gentle cleansing"),
            ("💧 Balancing Toner", "Even out skin"),
            ("🌙 AHA/BHA Treatment (2x/week)", "Gentle exfoliation"),
            ("🧊 Moisturizer", "Medium-weight night cream"),
        ],
    },
    "Sensitive": {
        "morning": [
            ("🧴 Micellar Water", "No-rinse gentle cleansing"),
            ("💧 Centella Toner", "Soothe and calm irritation"),
            ("✨ Centella Serum", "Anti-inflammatory, barrier repair"),
            ("🧊 Barrier Cream", "Ceramides + panthenol"),
            ("☀️ Mineral SPF 50", "Zinc oxide, fragrance-free"),
        ],
        "evening": [
            ("🧴 Gentle Milk Cleanser", "Fragrance-free, minimal ingredients"),
            ("💧 Calming Toner", "Aloe vera + chamomile"),
            ("✨ Azelaic Acid (mild)", "Reduce redness gently"),
            ("🧊 Soothing Night Cream", "Oat-based, hypoallergenic"),
        ],
    },
}

# ════════════════════════════════════════════════════════════
#  PRODUCTS  (by concern)
# ════════════════════════════════════════════════════════════
PRODUCTS = {
    "Acne": [
        {"name": "CeraVe Acne Foaming Cleanser", "type": "Cleanser", "key": "4% Benzoyl Peroxide", "price": "$$"},
        {"name": "Paula's Choice 2% BHA Exfoliant", "type": "Exfoliant", "key": "Salicylic Acid", "price": "$$"},
        {"name": "The Ordinary Niacinamide 10%", "type": "Serum", "key": "Niacinamide + Zinc", "price": "$"},
        {"name": "La Roche-Posay Effaclar Duo+", "type": "Treatment", "key": "Niacinamide + LHA", "price": "$$$"},
        {"name": "Neutrogena Oil-Free Moisturizer", "type": "Moisturizer", "key": "Non-comedogenic", "price": "$"},
    ],
    "Pigmentation": [
        {"name": "Skinceuticals CE Ferulic", "type": "Serum", "key": "15% Vitamin C", "price": "$$$$"},
        {"name": "The Ordinary Alpha Arbutin 2%", "type": "Serum", "key": "Alpha Arbutin", "price": "$"},
        {"name": "Good Molecules Discoloration Serum", "type": "Serum", "key": "Tranexamic Acid", "price": "$"},
        {"name": "Murad Rapid Dark Spot Corrector", "type": "Treatment", "key": "Hydroquinone-free", "price": "$$$"},
        {"name": "EltaMD UV Clear SPF 46", "type": "Sunscreen", "key": "Niacinamide + Zinc", "price": "$$"},
    ],
    "Dryness": [
        {"name": "CeraVe Hydrating Cleanser", "type": "Cleanser", "key": "Ceramides + HA", "price": "$"},
        {"name": "Laneige Water Sleeping Mask", "type": "Mask", "key": "Squalane + HA", "price": "$$"},
        {"name": "The Ordinary HA 2% + B5", "type": "Serum", "key": "Hyaluronic Acid", "price": "$"},
        {"name": "First Aid Beauty Ultra Repair Cream", "type": "Moisturizer", "key": "Colloidal Oatmeal", "price": "$$"},
        {"name": "Weleda Skin Food", "type": "Balm", "key": "Plant Extracts", "price": "$"},
    ],
    "Aging": [
        {"name": "Neutrogena Retinol Pro+ 0.3%", "type": "Treatment", "key": "Retinol", "price": "$$"},
        {"name": "The Ordinary Buffet", "type": "Serum", "key": "Multi-peptide", "price": "$"},
        {"name": "Olay Regenerist Micro-Sculpting", "type": "Moisturizer", "key": "Niacinamide + Peptides", "price": "$$"},
        {"name": "Drunk Elephant Protini Cream", "type": "Moisturizer", "key": "Peptide Complex", "price": "$$$$"},
        {"name": "La Roche-Posay Anthelios SPF 60", "type": "Sunscreen", "key": "UVA/UVB Protection", "price": "$$"},
    ],
    "Redness": [
        {"name": "Dr. Jart+ Cicapair Cream", "type": "Moisturizer", "key": "Centella Asiatica", "price": "$$$"},
        {"name": "The Ordinary Azelaic Acid 10%", "type": "Treatment", "key": "Azelaic Acid", "price": "$"},
        {"name": "Avene Antirougeurs Fort Cream", "type": "Treatment", "key": "Ruscus Extract", "price": "$$"},
        {"name": "Bioderma Sensibio Micellar Water", "type": "Cleanser", "key": "Cucumber Extract", "price": "$"},
        {"name": "Eucerin Anti-Redness Cream", "type": "Moisturizer", "key": "Licochalcone A", "price": "$$"},
    ],
}

# ════════════════════════════════════════════════════════════
#  INGREDIENT GUIDE  (by concern)
# ════════════════════════════════════════════════════════════
INGREDIENTS = {
    "Acne": {
        "look_for": ["Salicylic Acid (BHA)", "Benzoyl Peroxide", "Niacinamide", "Tea Tree Oil", "Retinoids", "Zinc"],
        "avoid": ["Coconut Oil", "Heavy Silicones", "Alcohol Denat", "Fragrance", "Sodium Lauryl Sulfate"],
    },
    "Pigmentation": {
        "look_for": ["Vitamin C (L-Ascorbic)", "Alpha Arbutin", "Tranexamic Acid", "Kojic Acid", "Niacinamide", "AHAs"],
        "avoid": ["Fragrance", "Essential Oils", "Harsh Scrubs", "Alcohol"],
    },
    "Dryness": {
        "look_for": ["Hyaluronic Acid", "Ceramides", "Squalane", "Glycerin", "Shea Butter", "Panthenol"],
        "avoid": ["Alcohol Denat", "Sulfates", "Retinoids (initially)", "Strong AHAs"],
    },
    "Aging": {
        "look_for": ["Retinol/Retinoids", "Peptides", "Vitamin C", "Hyaluronic Acid", "Niacinamide", "SPF"],
        "avoid": ["Fragrance", "Harsh Exfoliants", "Drying Alcohols"],
    },
    "Redness": {
        "look_for": ["Centella Asiatica", "Azelaic Acid", "Aloe Vera", "Chamomile", "Green Tea", "Panthenol"],
        "avoid": ["Fragrance", "Essential Oils", "Alcohol", "Witch Hazel", "Strong AHAs/BHAs"],
    },
}

# ════════════════════════════════════════════════════════════
#  PUBLIC API
# ════════════════════════════════════════════════════════════
def get_routine(skin_type: str) -> dict:
    return ROUTINES.get(skin_type, ROUTINES["Normal"])

def get_products(concern: str) -> list[dict]:
    return PRODUCTS.get(concern, [])

def get_ingredients(concern: str) -> dict:
    return INGREDIENTS.get(concern, {"look_for": [], "avoid": []})

def get_full_recommendation(skin_type: str, concern: str) -> dict:
    return {
        "skin_type": skin_type,
        "concern": concern,
        "routine": get_routine(skin_type),
        "products": get_products(concern),
        "ingredients": get_ingredients(concern),
    }
