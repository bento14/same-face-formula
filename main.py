import os

ENTRY = """FACE+STYLE verbatim; edit {slots} only.
FACE Nia,34: long-oval,high cheekbones; almond brown eyes 1 eye-width apart; low straight brows; narrow nose; full lower lip,tooth gap; 3mm mole under left eye; warm-brown skin,pores; black centre-part,widow's-peak hairline. No age/slim/beautify/mirror.
STYLE+LIGHT matte gouache,dry-brush grain,flat shadows; only #146B66 teal,#D9A441 ochre,#F2E6CF cream,#20242B ink. Key 45° camera-left 4300K,cool rim right,low contrast,no hard shadow/gradient.
TEMPLATE [FACE]+[STYLE]+{scene=studio}+{pose=¾}+{wardrobe=ochre coat}+{camera=85mm eye-level}; no stranger,extra mole,3D gloss,flash.
SCENES: 1 rain tram,glance left 2 bakery,apron,laugh,gap shows 3 night train,teal scarf,¾,mole visible.
CHECK ✓/✗ eyes almond,1-width apart? 1 left mole? brows low/straight? 4 hexes only? key left/rim right/4300K? 5 fingers,no extra teeth,grain≠noise? ✗=reroll; 2+=restore locks,edit {scene} only.
SWAP: replace Nia with new measured face; style/light/checklist unchanged."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
