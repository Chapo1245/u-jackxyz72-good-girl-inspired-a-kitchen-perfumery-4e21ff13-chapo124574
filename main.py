import os

RECIPE = """Good Girl, Inspired: Kitchen Perfumery (30g spray)
Inspired-by, not the original. Only cosmetic-grade oils labelled with these seven notes, plus perfumer's alcohol; nothing else scented.
Weigh (0.1g scale, clean glass):
Bright floral heart: tuberose 1.2g, jasmine sambac 1.0g.
Dark middle: coffee 0.8g, cacao 0.7g.
Sweet base: almond 0.9g, tonka bean 0.8g, vanilla 0.6g.
Carrier: perfumer's alcohol 24.0g. Total 30.0g (6.0g scent, 20%).
Mix: 1) Almond, tonka bean, vanilla; stir 30s. 2) Coffee, then cacao, till no streaks. 3) Jasmine sambac, tuberose last, flowers bright. 4) Alcohol slowly down side, stir gently, funnel to amber spray bottle; label date/ingredients.
Macerate/cure sealed, cool dark cupboard, 14 days minimum (21 rounder). Shake gently daily week one, then rest: coffee softens, florals bloom over base.
Patch test first: one spray, inner elbow, wait 24 hours; skip if itching/redness/burning. Avoid eyes/broken skin, never ingest. Flammable: away from flames, children, heat."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
