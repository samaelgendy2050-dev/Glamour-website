import os, django, sys
sys.path.insert(0, '.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'glamour_shop.settings')
django.setup()
from shop.models import Category, Product

Product.objects.all().delete()
Category.objects.all().delete()

cats = [
    {'name':'Skincare',  'slug':'skincare',  'icon':'🌸','description':'Nourishing skincare for radiant, healthy skin.'},
    {'name':'Makeup',    'slug':'makeup',    'icon':'💄','description':'Bold, beautiful makeup for every occasion.'},
    {'name':'Fragrance', 'slug':'fragrance', 'icon':'🌹','description':'Luxurious scents that leave a lasting impression.'},
    {'name':'Haircare',  'slug':'haircare',  'icon':'💇','description':'Professional-grade hair treatments at home.'},
    {'name':'Body Care', 'slug':'body-care', 'icon':'✨','description':'Indulgent body care for silky-smooth skin.'},
]
C = {}
for c in cats:
    C[c['slug']] = Category.objects.create(**c)

def img(name):
    return f'/static/images/products/{name}.jpg'

products = [
  # ── SKINCARE ──
  dict(name='Rose Glow Vitamin C Serum', category=C['skincare'],
       description='A luxurious vitamin C serum with pure rose extract. Brightens skin, fades dark spots, and delivers a radiant youthful glow in just 2 weeks.',
       price=349, image_url=img('vitamin_c_serum'),
       is_featured=True, is_new=True, is_bestseller=True, rating=4.8, reviews_count=1243),

  dict(name='Hydra-Boost Moisturizer', category=C['skincare'],
       description='Deep-hydrating formula with hyaluronic acid and ceramides. Provides 72-hour moisture for plump, dewy skin all day long.',
       price=289, image_url=img('moisturizer'),
       is_featured=True, is_bestseller=True, rating=4.7, reviews_count=987),

  dict(name='Retinol Anti-Age Night Cream', category=C['skincare'],
       description='Anti-aging night cream with encapsulated retinol and peptides. Wake up to smoother, firmer skin every morning.',
       price=425, image_url=img('night_cream'),
       is_featured=True, rating=4.6, reviews_count=654),

  dict(name='SPF 50+ Daily Sunscreen', category=C['skincare'],
       description='Lightweight, non-greasy broad-spectrum SPF 50+ that protects against UVA/UVB. Perfect daily use under makeup.',
       price=199, image_url=img('sunscreen'),
       is_new=True, rating=4.9, reviews_count=2100),

  dict(name='Micellar Cleansing Water', category=C['skincare'],
       description='Gentle micellar water that removes all makeup, dirt and impurities without stripping or irritating skin.',
       price=159, image_url=img('micellar_water'),
       rating=4.5, reviews_count=876),

  dict(name='Vitamin C Brightening Eye Cream', category=C['skincare'],
       description='Brightening eye cream targeting dark circles, puffiness and fine lines for a refreshed, wide-awake look.',
       price=265, image_url=img('eye_cream'),
       is_new=True, rating=4.7, reviews_count=543),

  dict(name='24K Gold Luxury Face Mask', category=C['skincare'],
       description='24K gold-infused sheet mask that tightens pores, boosts collagen and leaves skin glowing like never before.',
       price=185, image_url=img('face_mask'),
       is_new=True, is_bestseller=True, rating=4.8, reviews_count=765),

  dict(name='Niacinamide Pore Serum', category=C['skincare'],
       description='10% niacinamide serum that minimizes pores, controls oil, reduces blemishes and evens skin tone.',
       price=229, image_url=img('pore_serum'),
       is_featured=True, rating=4.6, reviews_count=1100),

  dict(name='Rose Water Toner', category=C['skincare'],
       description='Pure Bulgarian rose water toner that hydrates, balances pH and preps skin for your skincare routine.',
       price=139, image_url=img('toner'),
       rating=4.5, reviews_count=432),

  dict(name='Snail Mucin Repair Cream', category=C['skincare'],
       description='96% snail secretion filtrate cream that repairs damaged skin barrier, reduces scars and deeply moisturizes.',
       price=319, image_url=img('repair_cream'),
       is_bestseller=True, rating=4.9, reviews_count=2300),

  # ── MAKEUP ──
  dict(name='Velvet Matte Lipstick', category=C['makeup'],
       description='Long-lasting velvet matte lipstick enriched with vitamin E and argan oil. Comfortable all-day wear without drying.',
       price=185, image_url=img('lipstick'),
       is_featured=True, is_bestseller=True, rating=4.8, reviews_count=2543),

  dict(name='HD Full Coverage Foundation', category=C['makeup'],
       description='Full-coverage foundation with natural finish. Buildable formula that blurs pores and evens skin tone for 24 hours.',
       price=310, image_url=img('foundation'),
       is_featured=True, rating=4.6, reviews_count=1876),

  dict(name='Volumizing Lash Mascara', category=C['makeup'],
       description='Dramatic volume mascara creating bold lash-by-lash definition. Water-resistant formula lasts 16+ hours.',
       price=165, image_url=img('mascara'),
       is_new=True, is_bestseller=True, rating=4.7, reviews_count=1432),

  dict(name='Sculpt & Glow Contour Palette', category=C['makeup'],
       description='5-shade contour and highlight palette with matte and shimmer shades for a sculpted, glowing look.',
       price=245, image_url=img('contour_palette'),
       is_featured=True, rating=4.9, reviews_count=987),

  dict(name='Precision Liquid Eyeliner', category=C['makeup'],
       description='Ultra-fine tip liquid eyeliner for perfect cat-eye every time. Smudge-proof, waterproof and long-lasting 24h.',
       price=135, image_url=img('eyeliner'),
       is_new=True, rating=4.5, reviews_count=765),

  dict(name='Smoky Eye 12-Shade Palette', category=C['makeup'],
       description='12 richly pigmented eyeshadow shades from everyday neutrals to bold evening looks. Blendable long-wearing formula.',
       price=355, image_url=img('eyeshadow_palette'),
       is_bestseller=True, rating=4.8, reviews_count=2210),

  dict(name='Glossy Plumping Lip Gloss', category=C['makeup'],
       description='High-shine plumping lip gloss with hyaluronic acid for a fuller, juicier pout. Non-sticky formula.',
       price=120, image_url=img('lip_gloss'),
       is_new=True, rating=4.6, reviews_count=543),

  dict(name='Flawless Setting Powder', category=C['makeup'],
       description='Ultra-fine translucent setting powder that locks makeup in place for 12 hours. Blurs imperfections and controls shine.',
       price=195, image_url=img('setting_powder'),
       is_bestseller=True, rating=4.7, reviews_count=876),

  dict(name='Rose Blush Duo Palette', category=C['makeup'],
       description='Silky smooth blush duo in complementary shades. Buildable pigment for a natural flush or bold dramatic color.',
       price=210, image_url=img('blush_palette'),
       is_featured=True, is_new=True, rating=4.8, reviews_count=654),

  # ── FRAGRANCE ──
  dict(name='Rose Oud Eau de Parfum 100ml', category=C['fragrance'],
       description='Captivating blend of fresh rose petals and warm oud. An oriental floral masterpiece that lingers for 12+ hours.',
       price=890, image_url=img('rose_perfume'),
       is_featured=True, is_bestseller=True, rating=4.9, reviews_count=1543),

  dict(name='Jasmine Nights EDP 75ml', category=C['fragrance'],
       description='Intoxicating night-blooming jasmine with warm vanilla and white musk. Sensual and unforgettable.',
       price=750, image_url=img('jasmine_perfume'),
       is_new=True, rating=4.7, reviews_count=876),

  dict(name='Citrus Fresh EDT 100ml', category=C['fragrance'],
       description='Crisp energizing blend of bergamot, lemon and neroli. Perfect fresh daytime fragrance for active lifestyles.',
       price=520, image_url=img('citrus_perfume'),
       is_featured=True, rating=4.6, reviews_count=654),

  dict(name='Luxury Soy Candle Trio', category=C['fragrance'],
       description='Set of 3 hand-poured soy wax candles in rose, vanilla and sandalwood. 40+ hours burn time each.',
       price=380, image_url=img('candles'),
       is_new=True, rating=4.8, reviews_count=432),

  dict(name='Velvet Oud Body Mist', category=C['fragrance'],
       description='Long-lasting body mist with rich oud and sandalwood. Spray for an all-day luxurious scent experience.',
       price=280, image_url=img('body_mist'),
       is_bestseller=True, rating=4.7, reviews_count=765),

  # ── HAIRCARE ──
  dict(name='Moroccan Argan Oil Hair Mask', category=C['haircare'],
       description='Intensive repair mask with pure Moroccan argan oil. Transforms dry damaged hair into silky luminous locks in 20 minutes.',
       price=275, image_url=img('hair_mask'),
       is_featured=True, is_bestseller=True, rating=4.8, reviews_count=1234),

  dict(name='Keratin Smooth Shampoo', category=C['haircare'],
       description='Sulfate-free keratin shampoo that smooths frizz, adds brilliant shine and strengthens hair from root to tip.',
       price=215, image_url=img('shampoo'),
       is_new=True, rating=4.6, reviews_count=876),

  dict(name='Biotin Hair Growth Serum', category=C['haircare'],
       description='Clinically proven formula with biotin and caffeine to stimulate follicles, reduce hair fall and boost growth.',
       price=340, image_url=img('hair_serum'),
       is_featured=True, rating=4.5, reviews_count=654),

  dict(name='Argan Repair Conditioner', category=C['haircare'],
       description='Rich conditioning treatment that detangles, moisturizes and adds incredible shine to all hair types.',
       price=185, image_url=img('conditioner'),
       is_bestseller=True, rating=4.7, reviews_count=543),

  dict(name='Heat Protect Spray 230C', category=C['haircare'],
       description='Advanced heat protection spray that shields hair up to 230C. Reduces breakage, adds shine and prevents damage.',
       price=155, image_url=img('heat_spray'),
       is_new=True, rating=4.6, reviews_count=432),

  dict(name='Deep Repair Hair Oil', category=C['haircare'],
       description='Luxurious blend of argan, jojoba and rosehip oils. Tames frizz, adds brilliant shine and repairs split ends instantly.',
       price=245, image_url=img('hair_oil'),
       is_new=True, is_featured=True, rating=4.8, reviews_count=321),

  # ── BODY CARE ──
  dict(name='Shea & Cocoa Body Butter', category=C['body-care'],
       description='Rich whipped body butter with pure shea and cocoa butter. Melts into skin for long-lasting hydration and glow.',
       price=195, image_url=img('body_butter'),
       is_featured=True, is_bestseller=True, rating=4.9, reviews_count=2100),

  dict(name='Rose Petal Sugar Scrub', category=C['body-care'],
       description='Luxurious sugar scrub with real rose petals and rosehip oil. Gently exfoliates and softens skin for a spa experience.',
       price=165, image_url=img('sugar_scrub'),
       is_new=True, rating=4.7, reviews_count=987),

  dict(name='Lavender Himalayan Bath Salts', category=C['body-care'],
       description='Pure himalayan bath salts infused with lavender essential oil. Soothes tired muscles and calms the mind.',
       price=145, image_url=img('bath_salts'),
       is_bestseller=True, rating=4.8, reviews_count=765),

  dict(name='Vitamin E Glow Body Lotion', category=C['body-care'],
       description='Lightweight fast-absorbing body lotion with vitamin E and aloe vera. Leaves skin silky smooth all day.',
       price=135, image_url=img('body_lotion'),
       is_new=True, rating=4.6, reviews_count=543),

  dict(name='Coffee Cellulite Body Scrub', category=C['body-care'],
       description='Energizing coffee and coconut oil body scrub. Reduces cellulite appearance, tones skin and boosts circulation.',
       price=175, image_url=img('coffee_scrub'),
       is_featured=True, is_new=True, rating=4.7, reviews_count=876),

  dict(name='Luxury Bubble Bath Soak', category=C['body-care'],
       description='Indulgent bubble bath with jasmine and rose extracts. Rich long-lasting bubbles for the ultimate relaxation ritual.',
       price=155, image_url=img('bubble_bath'),
       is_bestseller=True, rating=4.8, reviews_count=654),
]

for p in products:
    Product.objects.create(**p)
    print(f'  + {p["name"]}')

print(f'\nDone! {Product.objects.count()} products loaded.')
