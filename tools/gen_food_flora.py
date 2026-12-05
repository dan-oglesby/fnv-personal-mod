"""Generate Smart Loot's list of harvestable plants that give food or water (local only, never committed).

    python tools/gen_food_flora.py      (build.py runs it)

Smart Loot harvests a plant you pass (2026-12-05) when what it grows feeds you or quenches thirst:
banana yucca, barrel cactus, prickly pear, mutfruit, maize and the like, from any plugin in the load
order. In New Vegas a harvestable plant is an activator (ACTI) whose script, on activation by the
player, adds the produce and marks the plant destroyed until the cell resets (BananaYuccaScript:
"player.additem NVFreshBananaYuccaFruit 1 ... setdestroyed 1"); FLOR records are not used. The
game gives scripts no way to read that, so this reads it from the plugins: an activator counts when
its script's source has both "additem" and "setdestroyed", and one of the forms the script refers to
(SCRO) is a food or drink. Food or drink means the item's winning record has a
RestoreDehydrationLevel (FalloutNV.esm 0x161F36) or RestoreStarvationLevel (0x162BCC) effect, the
two effects Hardcore food and drink carry; a leveled list counts when any item in it does.

What this writes: src/Smart Loot/nvse/user_defined_functions/SmartLoot/Flora.txt, a script that on
first use each session puts "*_slProd" (the produce) on each such plant's base form. It names other
mods' plants, so it is not committed (.gitignore). Without FalloutNV.esm nothing is written.
"""
import datetime as dt
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_load_order as audit  # noqa: E402
from gen_ammo_boxes import body_of, text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "Smart Loot" / "nvse" / "user_defined_functions" / "SmartLoot" / "Flora.txt"
FOOD_EFFECTS = {("falloutnv.esm", 0x161F36), ("falloutnv.esm", 0x162BCC)}
SKIP = {"ammoboxing.esp", "loadorderpatch.esp"}


def main():
    if not (audit.DATA / "FalloutNV.esm").exists():
        print("gen_food_flora: no FalloutNV.esm; nothing written")
        return
    order = [n for n in audit.load_order() if (audit.DATA / n).exists() and n.lower() not in SKIP]
    plugins = {n: audit.read_plugin(audit.DATA / n) for n in order}
    names = {n.lower(): n for n in order}

    def owner_of(n, fid):
        m = plugins[n]["masters"]
        idx = fid >> 24
        return (m[idx] if idx < len(m) else n).lower()

    win = {}                                   # (owner, object id) -> (tag, plugin, off, size, flags)
    for n in order:
        for tag, fid, flags, off, size in plugins[n]["recs"]:
            if tag in (b"ACTI", b"SCPT", b"ALCH", b"INGR", b"LVLI"):
                win[(owner_of(n, fid), fid & 0xFFFFFF)] = (tag, n, off, size, flags)

    def subs(key):
        tag, n, off, size, flags = win[key]
        if flags & 0x20:                       # deleted
            return tag, n, []
        return tag, n, audit.subrecords(body_of(plugins[n], off, size, flags))

    def is_food(key, depth=0):
        if key not in win or depth > 3:
            return False
        tag, n, ss = subs(key)
        if tag in (b"ALCH", b"INGR"):
            return any(t == b"EFID" and (owner_of(n, struct.unpack_from("<I", v)[0]),
                                         struct.unpack_from("<I", v)[0] & 0xFFFFFF) in FOOD_EFFECTS
                       for t, v in ss)
        if tag == b"LVLI":
            for t, v in ss:
                if t == b"LVLO" and len(v) >= 8:
                    fid = struct.unpack_from("<I", v, 4)[0]
                    if is_food((owner_of(n, fid), fid & 0xFFFFFF), depth + 1):
                        return True
        return False

    produce_of = {}                            # script key -> its food produce, or None

    def produce(skey):
        if skey in produce_of:
            return produce_of[skey]
        produce_of[skey] = None
        if skey not in win or win[skey][0] != b"SCPT":
            return None
        _, n, ss = subs(skey)
        src = " ".join(text(v) for t, v in ss if t == b"SCTX").lower()
        if "additem" not in src or "setdestroyed" not in src:
            return None
        foods = []
        for t, v in ss:
            if t == b"SCRO" and len(v) >= 4:
                fid = struct.unpack_from("<I", v)[0]
                k = (owner_of(n, fid), fid & 0xFFFFFF)
                if is_food(k) and k not in foods:
                    foods.append(k)
        if len(foods) == 1:                    # one produce; a script handing out several is skipped
            produce_of[skey] = foods[0]
        return produce_of[skey]

    plants = []
    for key, (tag, n, off, size, flags) in win.items():
        if tag != b"ACTI":
            continue
        _, _, ss = subs(key)
        scri = [v for t, v in ss if t == b"SCRI" and len(v) >= 4]
        if not scri:
            continue
        fid = struct.unpack_from("<I", scri[0])[0]
        prod = produce((owner_of(n, fid), fid & 0xFFFFFF))
        if prod is None:
            continue
        name = next((text(v) for t, v in ss if t == b"FULL"), "") or next((text(v) for t, v in ss if t == b"EDID"), "")
        plants.append((key, prod, name))

    pos = {n.lower(): i for i, n in enumerate(order)}
    plants.sort(key=lambda p: (pos.get(p[0][0], 999), p[0][1]))
    lines = ["; Smart Loot: GENERATED by tools/gen_food_flora.py from this game's load order (%s)." % dt.date.today(),
             "; Do not edit, and do not commit: it names other mods' plants. Each harvestable plant whose produce",
             "; gives food or water gets \"*_slProd\" (the produce) on its base form; Tick.txt harvests those.",
             "int iP", "int iQ", "ref rPl", "ref rPr", "", "begin Function {}"]
    for (pkey, prod, name) in plants:
        lines.append('\tlet iP := GetModIndex "%s"' % names[pkey[0]].replace('"', ""))
        lines.append('\tlet iQ := GetModIndex "%s"' % names[prod[0]].replace('"', ""))
        lines.append("\tif iP >= 0 && iP < 255 && iQ >= 0 && iQ < 255")
        lines.append("\t\tlet rPl := BuildRef iP %d\t; %s" % (pkey[1], name.replace("\n", " ")))
        lines.append("\t\tlet rPr := BuildRef iQ %d" % prod[1])
        lines.append("\t\tif eval (IsFormValid rPl) && (IsFormValid rPr)")
        lines.append('\t\t\tAuxVarSetRef "*_slProd" rPr 0 rPl')
        lines.append("\t\tendif")
        lines.append("\tendif")
    lines += ["\tSetFunctionValue %d" % len(plants), "end", ""]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    data = "\n".join(lines)
    if not OUT.exists() or OUT.read_text(encoding="latin1") != data:
        OUT.write_text(data, encoding="latin1")
    print("gen_food_flora: %d food or water plant(s) into %s" % (len(plants), OUT.relative_to(ROOT)))
    return plants


if __name__ == "__main__":
    for (pk, pr, nm) in main() or []:
        print("  %-40s %s:%06X -> %s:%06X" % (nm, pk[0], pk[1], pr[0], pr[1]))
