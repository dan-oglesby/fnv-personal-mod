"""Smart Loot's weapon and armor ratings (RateGun.txt, RateSuit.txt), worked out over this game's load
order, to check the order they put things in without starting the game.

    python tools/sim_gear_ratings.py            rankings for three stages of play, then armor
    python tools/sim_gear_ratings.py picks      what would be taken from a pile, given what you carry

The sums must match the scripts. Not modelled: perks, critical hits from Luck beyond 5%, condition and
fitted mods (a copy's state, Rate.txt) and the ammo you carry (assumed enough). Nothing is written.
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_load_order as a                                    # noqa: E402
from gen_ammo_boxes import body_of                              # noqa: E402

DISGUISES = {1224764, 1205483, 1264495, 1264496, 1264497, 1454358}   # FalloutNV.esm outfit warning scripts


def first(ss):
    return dict(reversed(list(ss)))


def name_of(d):
    return d[b"FULL"].rstrip(b"\0").decode("latin1") if b"FULL" in d else ""


def load():
    win = {}
    for n in [n for n in a.load_order() if (a.DATA / n).exists()]:
        p = a.read_plugin(a.DATA / n)
        ms = [m.lower() for m in p["masters"]] + [n.lower()]
        for tag, fid, fl, off, size in p["recs"]:
            if tag in (b"WEAP", b"ARMO", b"ENCH", b"MGEF", b"PROJ", b"EXPL") and not fl & 0x20:
                win[ref(fid, ms)] = (tag, fl, list(a.subrecords(body_of(p, off, size, fl))), ms)
    return win


def ref(fid, ms):
    return ms[min(fid >> 24, len(ms) - 1)], fid & 0xFFFFFF


def blast(win, proj, ms):
    r = win.get(ref(proj, ms)) if proj else None
    d = first(r[2]).get(b"DATA", b"") if r else b""
    e = struct.unpack_from("<I", d, 36)[0] if len(d) >= 40 else 0
    x = win.get(ref(e, r[3])) if e else None
    d = first(x[2]).get(b"DATA", b"") if x else b""
    return struct.unpack_from("<f", d, 4)[0] if len(d) >= 8 else 0


def weapons(win):
    for k, (t, fl, ss, ms) in win.items():
        d = first(ss)
        q = d.get(b"DNAM", b"")
        if t != b"WEAP" or not name_of(d) or len(q) < 136 or q[12] & 0x80 or fl & 0x400:
            continue
        f = lambda o: struct.unpack_from("<f", q, o)[0]
        u = lambda o: struct.unpack_from("<I", q, o)[0] if len(q) >= o + 4 else 0
        val, _, wt, dmg, clip = struct.unpack_from("<iifhB", d[b"DATA"])
        cd, cm = struct.unpack_from("<Hxxf", d[b"CRDT"]) if b"CRDT" in d else (0, 0)
        yield dict(id=k, name=name_of(d), type=u(0), auto=q[12] & 2, spread=f(16), pellets=max(1, q[42]),
                   range=f(48), rate=f(88) if f(88) > 0 else 1, reload=f(92), skill=u(104), str=u(168),
                   need=u(200), value=val, wt=wt, dmg=dmg, clip=clip, use=max(1, q[14]), cd=cd, cm=cm,
                   blast=blast(win, u(36), ms))


def rate_gun(w, skills, strength, dt):
    """RateGun.txt."""
    sk = min(100, skills.get(w["skill"], 0))
    hit = w["dmg"] * (0.5 + sk / 200)
    ex = w["blast"] * (0.5 + min(100, skills[35]) / 200)
    net = max(hit - dt * w["pellets"], hit * 0.2)
    exn = max(ex - dt, ex * 0.2)
    tot = net + exn
    if tot <= 0:
        return 0, hit, 0, 0
    crit = min(1, 0.05 * w["cm"] / (w["rate"] if w["auto"] else 1)) * w["cd"]
    dps = min((hit + crit) * w["rate"], hit * w["rate"] * 2)
    sus = exn * w["rate"] + (dps * net / hit if hit > 0 else 0)
    melee = w["type"] <= 2
    if not melee:
        mag = max(1, w["clip"] / w["use"]) / w["rate"]
        rel = w["reload"] if w["reload"] > 0 else 2
        if rel < 1:
            rel = rel * w["clip"] + 1
        sus *= mag / (mag + rel)
    s = sus ** 0.65 * tot ** 0.35
    if melee:
        s *= 0.85
    else:
        if w["pellets"] <= 2:
            s /= 1 + 0.08 * w["spread"]
        s *= min(1.1, max(0.9, 0.85 + w["range"] / 10000))
        if ex > 20:
            s *= 0.5
    s *= 1 - 0.006 * min(66, max(0, w["need"] - skills.get(w["skill"], 0)))
    s *= 1 - 0.05 * min(6, max(0, w["str"] - strength))
    return s * (1 - 0.005 * min(60, w["wt"])), hit, dps, sus


def armors(win):
    for k, (t, fl, ss, ms) in win.items():
        d = first(ss)
        if t != b"ARMO" or not name_of(d) or b"DNAM" not in d or fl & 0x400:
            continue
        mask, flags = struct.unpack_from("<IB", d.get(b"BMDT", b"\0" * 8))
        if flags & 0x40:
            continue
        ar = struct.unpack_from("<h", d[b"DNAM"])[0]
        dt = struct.unpack_from("<f", d[b"DNAM"], 4)[0] if len(d[b"DNAM"]) >= 8 else 0
        effects = []
        e = win.get(ref(struct.unpack("<I", d[b"EITM"])[0], ms)) if b"EITM" in d else None
        g = None
        for tag, b in (e[2] if e else []):
            if tag == b"EFID":
                g = win.get(ref(struct.unpack("<I", b)[0], e[3]))
            elif tag == b"EFIT" and g:
                gd = first(g[2])[b"DATA"]
                effects.append((struct.unpack_from("<I", b)[0], struct.unpack_from("<i", gd, 68)[0],
                                bool(struct.unpack_from("<I", gd)[0] & 4)))
        scr = ref(struct.unpack("<I", d[b"SCRI"])[0], ms) if b"SCRI" in d else ("", 0)
        slot = 81 if mask & 4 else 82 if mask & 1539 else 83 if mask & 18432 else -1
        yield dict(id=k, name=name_of(d), slot=slot, dt=dt, ar=ar, wt=struct.unpack_from("<iif", d[b"DATA"])[2],
                   cls=3 if flags & 0x80 else 2 if flags & 8 else 1, effects=effects, power=flags & 0x20,
                   disguise=scr[0] == "falloutnv.esm" and scr[1] in DISGUISES)


def rate_suit(x, trained=True):
    """RateSuit.txt."""
    if x["power"] and not trained:
        return 0
    s = x["dt"] + x["ar"] * 0.003
    for mag, av, bad in x["effects"]:
        p = (2 if 5 <= av <= 11 else 0.15 if 32 <= av <= 45 else 1 if av in (14, 76) else 0.3 if av == 18
             else 0.1 if av == 12 else 0.05 if av in (13, 19, 20) else 0.03 if 52 <= av <= 56 else 0)
        s += -p * mag if bad else p * mag
    if s <= 0:
        return 0
    s *= {3: 0.9, 2: 0.95}.get(x["cls"], 1)
    return s * (1 - 0.005 * min(50, x["wt"])) * (0.7 if x["disguise"] else 1)


STAGES = (("early: Guns 30, Strength 5, armor DT 3", {41: 30, 34: 20, 35: 20, 38: 25, 45: 20}, 5, 3),
          ("middle: Guns 60, Strength 6, armor DT 10", {41: 60, 34: 40, 35: 30, 38: 30, 45: 25}, 6, 10),
          ("late: Guns 100, Strength 8, armor DT 18", {41: 100, 34: 60, 35: 50, 38: 50, 45: 40}, 8, 18))


def by_name(items):
    out = {}
    for x in items:
        if x["name"] not in out or x["id"][0] == "falloutnv.esm":
            out.setdefault(x["name"], x)
    return out


def rankings(win):
    W = [w for w in by_name(weapons(win)).values() if w["type"] < 10]
    for label, skills, st, dt in STAGES:
        rows = sorted(((rate_gun(w, skills, st, dt), w["name"]) for w in W), reverse=True)
        print("\n" + label + ": rating (damage a hit / DPS)")
        print("; ".join("%s %.0f (%.0f/%.0f)" % (n, r[0], r[1], r[2]) for r, n in rows[:90]))
    A = by_name(armors(win)).values()
    for slot, label in ((81, "body"), (82, "head"), (83, "eyes and face")):
        rows = sorted(((rate_suit(x), x["name"]) for x in A if x["slot"] == slot), reverse=True)
        print("\n%s armor: " % label + "; ".join("%s %.1f" % (n, r) for r, n in rows[:60]))


def picks(win, margin=10):
    """A pile of finds against a kit you carry: the one Smart Loot takes per slot, and the ones it leaves."""
    W, A = by_name(weapons(win)), by_name(armors(win))
    cases = (("early", 0, ["9mm Pistol"], ["Leather Armor"],
              ["10mm Pistol", "Varmint Rifle", "Single Shotgun", "Caravan Shotgun", "Service Rifle", "Machete", "Knife",
               "Laser Pistol", "BB Gun"], ["Raider Badlands Armor", "Merc Grunt Outfit", "Metal Armor", "Fiend Helmet",
                                          "Legion Veteran Armor", "Goggles Helmet", "Veteran Helmet", "Pre-War Hat"]),
             ("middle", 1, ["Hunting Rifle", "10mm Submachine Gun"], ["Combat Armor", "Combat Helmet"],
              ["Service Rifle", "Trail Carbine", "Brush Gun", "Sniper Rifle", "Assault Carbine", "Plasma Rifle",
               "Laser RCW", "Grenade Rifle", "Machete", "10mm Pistol"],
              ["Leather Armor", "NCR Trooper Armor", "Legion Centurion Armor", "Recon Armor", "Metal Armor",
               "Veteran Helmet", "Recruit Helmet"]),
             ("late", 2, ["Anti-Materiel Rifle", "Brush Gun"], ["Ranger Battle Armor"],
              ["Minigun", "Missile Launcher", "Fat Man", "Super Sledge", "Riot Shotgun", "Sniper Rifle", "Gauss Rifle"],
              ["Combat Armor, Reinforced Mk II", "T-51b Power Armor", "Riot Gear", "Elite Riot Gear"]))
    for label, n, guns, suits, pile, clothes in cases:
        _, skills, st, dt = STAGES[n]
        r = lambda nm: rate_gun(W[nm], skills, st, dt)[0]
        best = {0: max(r(g) for g in guns)}
        for g in guns:
            best[W[g]["skill"]] = max(best.get(W[g]["skill"], 0), r(g))
        for s in suits:
            best[A[s]["slot"]] = max(best.get(A[s]["slot"], 0), rate_suit(A[s]))
        found = [(nm, W[nm]["skill"] if W[nm]["skill"] in best else 0, r(nm), W[nm]["str"] > st) for nm in pile if nm in W]
        found += [(nm, A[nm]["slot"], rate_suit(A[nm]), False) for nm in clothes if nm in A]
        print("\n%s, carrying %s; %s. Bests: %s" % (label, ", ".join(guns), ", ".join(suits),
                                                   {k: round(v, 1) for k, v in best.items()}))
        for slot in sorted({f[1] for f in found}):
            top = max([f[2] for f in found if f[1] == slot and not f[3]], default=0)
            for nm, _, v, weak in sorted((f for f in found if f[1] == slot), key=lambda f: -f[2]):
                b = best.get(slot, 0)
                take = not weak and v > b * (100 + margin) / 100 and v >= b + 1 and v >= top
                print("  %-5s %5.1f against %5.1f  %s%s" % ("TAKE" if take else "leave", v, b, nm,
                                                           " (too weak for it)" if weak else ""))


if __name__ == "__main__":
    data = load()
    picks(data) if sys.argv[1:] == ["picks"] else rankings(data)
