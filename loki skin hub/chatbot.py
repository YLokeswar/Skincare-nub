"""
Skincare Hub - Rule-based Chatbot
No external API required. Uses keyword matching + knowledge base.
"""
import re

KNOWLEDGE = {
    "oily": "Oily skin overproduces sebum. Use gel cleansers, BHA exfoliants, oil-free moisturizers, and matte SPF. Look for niacinamide and salicylic acid.",
    "dry": "Dry skin lacks moisture. Use cream cleansers, hyaluronic acid serums, rich moisturizers with ceramides, and hydrating SPF. Avoid harsh sulfates.",
    "sensitive": "Sensitive skin reacts easily. Use fragrance-free, minimal-ingredient products. Centella asiatica and aloe vera are great. Patch test everything!",
    "combination": "Combination skin is oily in the T-zone and dry on cheeks. Use balanced gel cleansers, niacinamide serums, and lightweight moisturizers.",
    "normal": "Lucky you! Normal skin is well-balanced. Maintain with gentle cleansing, vitamin C serum, moisturizer, and daily SPF.",
    "acne": "For acne, use salicylic acid (BHA) or benzoyl peroxide treatments. Don't over-wash — twice daily is enough. Niacinamide helps reduce inflammation. Avoid picking!",
    "retinol": "Retinol boosts cell turnover and fights aging + acne. Start with 0.25-0.3%, apply at night, and ALWAYS use SPF the next day. Expect some purging initially.",
    "sunscreen": "Sunscreen is the #1 anti-aging product! Use SPF 30+ daily, even indoors. Reapply every 2 hours when outdoors. Choose mineral (zinc) for sensitive skin.",
    "spf": "SPF 30 blocks ~97% of UVB rays. SPF 50 blocks ~98%. The difference is small, but reapplication matters more than the number. Use a quarter-teaspoon for your face.",
    "vitamin c": "Vitamin C (L-Ascorbic Acid) is a potent antioxidant. Use in the AM before sunscreen. It brightens skin, fades dark spots, and protects against UV damage.",
    "niacinamide": "Niacinamide (Vitamin B3) is a multitasker: reduces pores, controls oil, fights acne, brightens skin, and strengthens the barrier. Works at 2-10% concentration.",
    "hyaluronic": "Hyaluronic acid holds 1000x its weight in water. Apply to damp skin, then seal with moisturizer. Great for all skin types. Look for multi-weight HA formulas.",
    "exfoliat": "Exfoliation removes dead cells. Chemical (AHA/BHA) is gentler than physical scrubs. AHAs (glycolic) for dry skin, BHAs (salicylic) for oily/acne-prone skin. 2-3x/week max.",
    "moisturiz": "Everyone needs moisturizer, even oily skin! It prevents dehydration and strengthens the skin barrier. Look for ceramides, glycerin, or squalane.",
    "cleanser": "Cleanse twice daily — AM and PM. Double cleanse at night (oil + water-based) to remove sunscreen/makeup. Never use bar soap on your face!",
    "dark spot": "Dark spots (hyperpigmentation) fade with vitamin C, alpha arbutin, tranexamic acid, or niacinamide. Sun protection is critical to prevent them from darkening.",
    "pigmentation": "Hyperpigmentation can be treated with vitamin C, alpha arbutin, azelaic acid, or chemical peels. Always wear SPF — UV makes it worse!",
    "aging": "Anti-aging essentials: retinol (night), vitamin C (morning), peptides, SPF (always). Hydration is key — hyaluronic acid and ceramides keep skin plump.",
    "wrinkle": "Wrinkles are reduced by retinoids, peptides, and consistent SPF use. Tretinoin (prescription) is the gold standard. Start retinol early for prevention.",
    "pore": "You can't shrink pores, but you can minimize their appearance! Niacinamide, BHA, and retinoids help. Clay masks weekly can draw out impurities.",
    "redness": "Redness is soothed by centella asiatica, azelaic acid, green tea, and aloe vera. Avoid triggers like alcohol, fragrance, and hot water. Consider a dermatologist for rosacea.",
    "routine": "A basic routine: 1) Cleanser 2) Toner (optional) 3) Serum/Treatment 4) Moisturizer 5) SPF (AM only). Introduce new products one at a time, every 2 weeks.",
    "ingredient": "Key ingredients by goal: Acne→BHA/Niacinamide, Aging→Retinol/Peptides, Brightening→Vitamin C/Arbutin, Hydration→HA/Ceramides, Redness→Centella/Azelaic Acid.",
    "purging": "Purging happens when actives (retinol, AHA, BHA) speed up cell turnover, bringing hidden breakouts to the surface. It's temporary (4-6 weeks). If it lasts longer, stop the product.",
    "dermatologist": "See a dermatologist if: acne doesn't improve after 3 months of OTC treatment, you have painful cystic acne, persistent redness/rosacea, or unusual skin changes.",
    "diet": "Diet impacts skin! Sugar and dairy may worsen acne for some people. Omega-3 fatty acids, antioxidant-rich fruits/vegetables, and water all support healthy skin.",
    "sleep": "Sleep is crucial for skin repair. During deep sleep, skin produces collagen, increases blood flow, and repairs UV damage. Aim for 7-9 hours. Use a silk pillowcase!",
    "water": "Staying hydrated helps skin look plump and healthy. Aim for 8 glasses/day. However, topical hydration (HA, moisturizer) is more impactful than water alone.",
}

GREETINGS = ["hello", "hi", "hey", "howdy", "greetings", "good morning", "good evening"]
THANKS = ["thank", "thanks", "thx", "appreciate"]
BYES = ["bye", "goodbye", "see you", "take care"]

def get_response(user_input: str) -> str:
    text = user_input.lower().strip()
    if not text:
        return "Please type a question about skincare and I'll do my best to help! 💬"

    # Greetings
    if any(g in text for g in GREETINGS):
        return "Hello! 👋 I'm your skincare assistant. Ask me about skin types, ingredients, routines, or any skincare concern!"

    if any(t in text for t in THANKS):
        return "You're welcome! 😊 Happy to help with your skincare journey. Any other questions?"

    if any(b in text for b in BYES):
        return "Goodbye! 👋 Remember: cleanse, treat, moisturize, and always wear SPF! ☀️"

    # Search knowledge base
    matches = []
    for keyword, answer in KNOWLEDGE.items():
        if keyword in text:
            matches.append(answer)

    if matches:
        response = "\n\n".join(matches[:2])  # max 2 topics
        return response + "\n\n💡 *Ask me about specific ingredients, skin types, or concerns for more details!*"

    # Fallback suggestions
    return (
        "I'm not sure about that specific topic, but here are things I can help with:\n\n"
        "• **Skin types**: oily, dry, sensitive, combination, normal\n"
        "• **Concerns**: acne, aging, pigmentation, redness, wrinkles, pores\n"
        "• **Ingredients**: retinol, vitamin C, niacinamide, hyaluronic acid, SPF\n"
        "• **Topics**: routine, exfoliation, moisturizer, diet, sleep\n\n"
        "Try asking something like: *'What should I use for acne?'* or *'Tell me about retinol'* 💬"
    )
