import os

ENTRY = """FACE+STYLE verbatim; edit {slots} only.
FACE Nia,34: long-oval,high cheeks; almond brown eyes 1 eye-width apart; low straight brows; straight narrow nose; fuller lower lip,tooth gap; 3mm mole under left eye; warm-brown skin,pores; black bob,centre-part,widow's-peak. No age/slim/beautify/mirror.
STYLE+LIGHT matte gouache,dry-brush grain; only #146B66 teal,#D9A441 ochre,#F2E6CF cream ground,#20242B ink. Key 45° camera-left 4300K,teal rim right,low contrast,no hard shadow.
TEMPLATE [FACE]+[STYLE]+{scene=studio}+{pose=¾ view}+{wardrobe=ochre coat}+{camera=85mm eye-level,4:5}; no stranger,extra mole,gloss.
SCENES 1 rain tram,glance left,mole visible 2 bakery,apron,laugh,gap 3 night train,teal scarf,¾.
CHECK ✓/✗ almond eyes 1-width apart? 1 left mole,low brows,gap,hairline? age/skin held? 4 hexes only? key left/rim right/4300K? 5 fingers,no extra teeth,grain≠noise? ✗=reroll; 2✗=repaste locks,change {scene} only.
SWAP: replace Nia with face measured likewise; style/light/check unchanged."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
