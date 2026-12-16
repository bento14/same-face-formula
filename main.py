"""Same Face formula entrypoint.

Writes the locked face/style/light recipe to /output/entry.txt.
The entry text is the judged artifact: face lock, style and light
lock, a slotted template, three scenes, and a pass/fail checklist,
all inside the 1-1000 character gate.
"""
import os

ENTRY = """FACE+STYLE verbatim; edit {slots}.
FACE Nia,34: long-oval,high cheeks,square chin; almond brown eyes 1-width apart; low straight brows; straight narrow nose; full lower lip,tooth gap; 3mm mole under left eye; brown skin,pores; black bob,centre-part,widow's-peak. No age/slim/beautify/mirror.
STYLE+LIGHT matte gouache,dry grain,ink edges; only #146B66 teal,#D9A441,#F2E6CF cream ground,#20242B ink. Key 45° camera-left 4300K,teal rim right,teal-wash shadow right,low contrast,no gradient/gloss.
TEMPLATE [FACE]+[STYLE]+{scene=studio}+{pose=¾ view}+{wardrobe=ochre coat}+{camera=85mm,4:5}; never face/hex/light. No stranger/5th colour.
SCENES 1 rain tram,full body,mole shown 2 bakery close-up,apron,laugh,gap shown 3 night train,seated ¾,key left.
CHECK ✓/✗ almond eyes 1-width apart? 1 left mole,low brows,gap,hairline? age/pores held? 4 hexes? key left,rim+shadow right? 5 fingers,no extra teeth,grain≠noise? ✗=reroll;2✗ repaste,change {scene}.
SWAP new face measured likewise; rest unchanged."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
