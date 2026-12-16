# Fallout: New Vegas personal mods

Small personal mods for New Vegas, built on top of the stability base (Gopher's Stable New Vegas
collection in Vortex: xNVSE, JIP LN NVSE and friends). Quality of life, not cheats.

The stability setup these are built on (mod list with Nexus links, settings, things to avoid) is in
[STABILITY.md](STABILITY.md).

Open bugs, crashes still being investigated, and known issues are kept as
[GitHub issues](https://github.com/dan-oglesby/fnv-personal-mod/issues): one per problem, closed when it is fixed and confirmed in play.

Each folder in `src/` mirrors the game's `Data` folder. `python build.py` zips each one into
`dist/` and stages a copy in Vortex's New Vegas staging folder (`%APPDATA%\Vortex\falloutnv\mods\<Mod Name>`),
so it shows up in Vortex's Mods list ready to enable and deploy (`--no-stage` for zips only).
Staged files are rewritten in place, so a mod Vortex has already deployed picks up a rebuild.

## Menu items instead of hotkeys

Wasteland Bank and Auto Smoke open their menus from an item, the way the original Bank Card did:
an apparel item with no body slot and no weight. Equip it from the Pip-Boy's Apparel tab; it takes
itself off again and the menu opens when you close the Pip-Boy. Each item is in a tiny plugin of
its own (`WastelandBank.esp`, `AutoSmoke.esp`; only master FalloutNV.esm) written by
`make_plugins.py`, which `build.py` runs. The plugins carry no scripts. The mods' xNVSE scripts
watch for the item being equipped (`OnActorEquip`), and give it to you on load if you don't have
it. The old hotkeys (K and L) are still in the `ln_` files, commented out.

| Mod | What it does | Needs | Status |
|---|---|---|---|
| Wasteland Bank | A rewrite of Bank Card (BankCard.esp, Nexus 39741, 2011) without its bugs. No card (since 2026-12-13): the bank is the **Mojave Express dropboxes** (Goodsprings, Primm, Novac, Freeside, the Vegas Boulevard) and the **casino cashiers** (Gomorrah, the Tops, the Ultra-Luxe, Vikki and Vance, the Atomic Wrangler: talk to the cashier and the bank's window is offered after; carrying to and from the vault is half price there). Mojave Express opens more dropboxes as it grows: the 188 Trading Post (day 3), outside Camp McCarran (day 7), the Mojave Outpost (day 10), all three only while its stock holds 70 percent of its start price; Boulder City once Boulder City Showdown is done; and the gate of Nellis once the Boomers idolize you or you've finished Volare! Money has weight (about 4.7 lb per 1,000 caps), so cash moves only there. Open a dropbox for everything: deposits, withdrawals, conversion and loans at a 2 percent fee, plus a **vault** for storing anything at 1 cap a pound each way, casino chips exchanged at a cap each, and **selling for you** (all junk, or whatever you put in the consignment box: half the market value, less a 10 percent cut, paid into your balance a day later). **Sell from any mailbox** (2026-12-13): mailboxes open as they always did; take what one holds, and whatever you leave in it is sold when you close it at what a merchant would pay you in person for your Barter skill (45 percent of each item's value at Barter 0 to 90 at 100, at the item's condition and with its weapon mods), less 25 percent the couriers keep for carrying and guarding it, paid into your balance a day later. Quest items and money come back. **Prices move** (2026-12-13): the cash and vault fees follow your credit grade (A half, F double); the couriers' cuts (selling, mailbox sales, catalogue deliveries) follow the danger on the nearest caravan road (its war-driven danger plus recent ambushes and lost caravans, half to double); hired guards' pay rises with your wealth (the usual at 20,000 caps, up to double); repairs follow Wasteland Market's scrap price. Buying through the bank (catalogue orders, the dropbox's ammo) raises Wasteland Market's prices as buying from a merchant does, as its selling lowers them. **Your Exchange trades move stock prices**: a trade moves a listed stock by its share of the company's market cap (1 percent of the company, about 1 percent; at most 25 percent a trade), you're filled at the end of your own move, and the move fades like news over about a week, so building or dumping a big position in a small company costs you. Each dropbox visit runs **auto-convert** then **auto-deposit** (keeps a set amount on hand) if you've switched them on in the dropbox's Settings. A counter pays out 2,500 caps of your balance a day (order a larger sum a day ahead); exchange trades are placed there; and they invest the NCR dollars you hand them in NCR War Bonds, or cash your bonds out as NCR notes delivered a day later. **Credit:** a score from repaying loans on time sets your grade (A to F), how much you can borrow (up to 25,000) and the weekly rate; loans are due in 30 days, overdue ones cost credit and let the bank take your balance, and two weeks late **debt collectors** come to take what you owe (pockets, vault caps, then your vault's best things at half value) or fight you for it. **Caravan ventures:** back a caravan run with a big stake and walk it to its destination yourself (it may be ambushed) for a high, certain return, or let it take its chances on the road. **Pay from your account** at any merchant: your balance counts as spendable caps while you barter (carried caps go first; 1 percent on what comes from the bank). Couriers run up to you and run off again, and have no dialogue: activate one for their services. Goods go through the game's **Mojave Express dropboxes** instead (bank card, at any dropbox): the vault, ammo and supplies (top the weapon in hand up to 300, sell all or the excess over 500, buy up to 500; each visit tops up your ammo and aid from the vault; loose ammo reboxed for 5 percent), selling, and the catalogue. Menus show only what your wealth stage has opened. The **catalogue** takes orders for supplies and ammo, collected at any dropbox a day later (plan and later phases: `docs/wasteland-bank-couriers.md`). Deposit and withdraw caps with daily interest, take one loan at a time with weekly interest, convert NCR, Legion and pre-war money to caps, and optional auto-deposit (keeps a set amount on hand) and auto-convert. Includes the **Wasteland Exchange**: stocks on a New Vegas and an NCR (Hub) exchange, with dividends, reinvestment, short selling and prices that react to your quests. | xNVSE 6.2.8+, JIP LN 56.95+; ShowOff xNVSE for mailbox prices at an item's condition (without it, full value). Enable `WastelandBank.esp` | Built 2026-11-11, untested in play. Don't run it alongside BankCard.esp |
| After the Dam | Play goes on after the ending. When the end slides finish, instead of fading to the credits and quitting, the game puts things back (saving, your controls, the companions who were with you) and you wake on the road by Boulder City, at the developers' own unused post-game start. Fast travel works again (the battle switched it off). The Securitron escort from the battle is a companion: activate it to have it follow you, wait, or go home to its post between Boulder City and the dam, where you can pick it up again. The world doesn't otherwise change. Pairs with Wasteland Bank's Dam papers. Don't use it with another post-ending mod. | xNVSE, JIP LN. Scripts only, no plugin; the escort's orders use the Load Order Patch | Built 2026-11-17, untested in play |
| Mojave Heat | The Wasteland has a temperature: time of day (coolest about 6 AM, hottest about 3 PM), region (the Strip, Goodsprings, the Colorado River, Jacobstown, Black Mountain, the DLC areas), weather (cloud, rain, storms, fallout) and interiors (caves, sewers, vaults hold steady and cool). In Hardcore, heat over 85F makes you thirsty faster, about double at the 104F Mojave peak; running and combat add to it, rain eases it, powered power armor cools you. Waits, sleep and fast travel are charged for the hours they skip. Shows on Needs Meters. Console settings: `_mhOn`, `_mhStr` (strength), `_mhUnit` (1 = Celsius), `_mhComfort`, `_mhSeason` (1 = follow the month), `_mhPA`. | xNVSE, JIP LN. Scripts only, no plugin | Built 2026-11-17, untested in play |
| Load Order Patch | A patch for the rest of the load order, generated from your own files at build time (`tools/gen_load_order_patch.py`): wherever a plugin loading after YUP carries an unchanged vanilla copy of a record YUP fixed, which quietly puts the original bug back, it forwards YUP's version. Only exact vanilla copies are touched. In this load order it restores YUP's perk weapon lists (Loose Cannon, Shotgun Surgeon, holdout, melee, Grunt), MS05NukaFridge and the HELLO topic. It also gives leveled spawns the script variables they lack (a flood of log errors), and holds back the Securitron escort's while After the Dam is (it takes orders). Never committed: it carries YUP's record data. Also see `tools/audit_load_order.py` (deleted references, navmeshes, masters) and `tools/crash_report.py` (crash history). | Enable `LoadOrderPatch.esp` last | Built 2026-11-18, untested in play |
| Lifetime Wear | Nothing lasts forever. Every weapon and piece of armor can take ten times its full condition in wear over its life. Repairs restore condition, never life. When its life runs out it comes off with a message and turns into scrap metal (half its weight, rounded down). Warnings come at 75% and 90%, and equipping something past half its life tells you how much is used. Quest items are exempt. Identical copies share one history (the game keeps none per copy); carry none of a type for a game day and its history is forgotten. Settings: `_lwOn`, `_lwLife` (10), `_lwWarn` (1), `_lwForget` (1 day). Worn-out items are logged to `LifetimeWear.log`. | xNVSE 6.2.8+, JIP LN. No plugin | Built 2026-12-08, untested in play |
| Monocyte Limb Regen | With the Monocyte Breeder implant (New Vegas Medical Clinic), crippled limbs heal on their own at the implant's own health rate, 0.1 a second, so a fully crippled limb heals in about 17 minutes of play. | xNVSE 6.2.8+, JIP LN 56.95+ | Built 2026-11-11, untested in play |
| Auto Smoke (in Wasteland Tweaks) | An add-on for Light Up and Smoke Those Cigarettes (edisleado, Nexus 49677). Lights your next cigarette for you, as if you'd used it from the Pip-Boy: keep one lit, light up 1 to 20 minutes after the last one goes out, or only when you have nicotine withdrawal. Opens a pack or carton when you run out of loose ones. Drops butts and empty packs and cartons where you stand. Settings: equip the **Cigarette Case (Auto Smoke)** from the Pip-Boy's Apparel tab. | Light Up and Smoke Those Cigarettes, xNVSE 6.2.8+, JIP LN 56.95+. Enable `AutoSmoke.esp` | Built 2026-11-11, untested in play |
| Scan Null Fix | Fixes a crash in xNVSE itself: scripts that scan the objects around you (`GetFirstRef`/`GetNextRef`, used by Auto Loot Enhanced, Increased Wasteland Spawns, Alternative Start and others) crash on an object whose base item is gone, such as an item just picked up. Skips those objects instead. | xNVSE **6.4.9** exactly (does nothing on any other version, and says so in `ScanNullFix.log`) | Built and tested offline against the real xNVSE DLL 2026-11-13 |
| Fission Power | Power armor runs on fission batteries. Walking drains the one in the suit; when it's spent it's ejected as a Depleted Fission Battery, tossed over your left shoulder like a spent shell, and the next goes in. Out of batteries, the suit is dead weight (Agility -2, no Strength bonus, like NCR Salvaged Power Armor, and 25% slower: the dead servos drag) until you find one. PWR meter via Needs Meters; Smart Loot keeps a few batteries. With no fission batteries left, it runs on **energy weapon ammo** (energy cells, microfusion cells and electron charge packs in every kind, Gun Runners' Arsenal's Optimized ones included, and as a last resort Mesmetron and Alien power cells): each cell worth its vanilla value against a battery (an energy cell about 267 steps), least energy-dense first, two magazines of your weapon's loaded ammo kept back; by default each cell runs on its own, with a click and a count of cells left when it's spent (or refuel a fifth of a battery at a time); drained cells go back into your pack. Smart Loot keeps energy ammo as fuel while you own power armor, up to 200 of each kind, even with no energy weapon. The suit has **food and water reservoirs** (400 points each; Needs Meters shows them after the H2O and FOD numbers, "H2O 3 +180"). In Hardcore it takes the food and drink you carry into them, an item every 3 seconds: an item that gives both fills both, and only when all of it fits, so none is wasted; irradiated items are filtered clean while it has power. Standing in water or swimming fills the water tank from the water itself, faster the deeper you are; irradiated water costs power to filter. It feeds you from them exactly as much as thirst and hunger build up, so both stay at 0 while it holds any, with or without power. It keeps only water and food (an item's healing and short buffs don't carry over) and leaves you quest items, anything addictive, and items that also ease sleep or radiation or run a script (a Sunset Sarsaparilla's cap); with Bottle That Water, a bottle it takes leaves its empty bottle. The worn suit weighs its processor (5 lb) plus what its reservoirs hold. | xNVSE 6.4+, JIP LN. Enable `FissionPower.esp` | Built 2026-11-15, untested in play |
| Perk Bank | Finish the level-up menu without taking a perk and save the perk for later. Done stays clickable on the perk page, so you're never stuck when every perk you qualify for is taken. Banked perks come back at your next perk level: after you take that level's perk, the menu opens again once per banked perk. No plugin. | xNVSE, JIP LN | Built 2026-11-15, untested in play |
| Wasteland Market | A living Mojave economy. Prices move by category with your trading (buy and they rise, sell and they fall, up to 50% either way), drift back about halfway in a week, and scarce goods (energy cells, fission batteries, medicine, pre-war goods) keep part of any rise. Traders you deal with bring in stock of whatever is selling well above normal. Now and then a scavenger's haul floods a category or a shortage drives it up. Equip the **Mojave Market Pamphlet** to see what's moving and why. | xNVSE, JIP LN. Enable `WastelandMarket.esp` | Built 2026-11-15, untested in play |
| Wasteland Tweaks | Small adjustments in one place: lasting shells (spent casings stay an hour and up to 1,500 at once, with the two numbers set separately, instead of Permanent Weapon Shells), a VATS rescue (a watchdog ends a VATS camera stuck for 15 s, and the End key ends it any time), a console log (everything the console shows, including other mods' messages, written to ConsoleLog.txt each launch), Stewie Tweaks overrides (Bloody Mess bursts only the limb the killing shot hit, `bBloodyMessGibTargetedLimbOnly`; `bWeaponDamageStagesFix` off, which turned out not to stop that fix, so the Damage Stages Guard plugin covers its crash), power armor footsteps (the vanilla sound pointed at a missing folder: silent steps and a flood of log errors), a cheat terminal storage link (with the FNV Cheat Terminal installed, its personal storage boxes count as your inventory and work as a food feed: food and drink past one of each go into storage and come back out as you use them (ammo is never moved: the automatic top-up made it unlimited), a fission battery comes out when you wear power armor with none, Smart Loot's auto-consume and Auto Smoke draw from them when you carry nothing suitable), and Auto Smoke (below). Its only plugin is `AutoSmoke.esp`, for the Cigarette Case. | xNVSE, JIP LN, JohnnyGuitar NVSE (VATS rescue); Light Up and Smoke Those Cigarettes for Auto Smoke | Built 2026-11-15, untested in play. Disable Permanent Weapon Shells, and remove the old separate Auto Smoke mod in Vortex |
| Needs Meters | Thirst, hunger, sleep (Hardcore), radiation and power armor charge (with Fission Power) as small segmented meters on the HUD, in the vanilla HUD style, with a weight line above them (carried / what you can carry, in the warning colour when over). With Fission Power's suit on, H2O and FOD also show what its food and water reservoirs hold, after a plus ("H2O 3 +180"). Replaces Primary Needs HUD without replacing the game's HUD file. No plugin. Since 2026-11-17 the needs show as their actual numbers (H2O 240 = 240 dehydration points, as the Pip-Boy counts), with a game clock above them and, with Mojave Heat, the temperature (warning colour while heat adds thirst). `_nmNum` 0 bars, 1 numbers (default), 2 both; `_nmClock` 0 off, 1 12-hour, 2 24-hour; `_nmTemp` 0 hides the temperature. | xNVSE 6.2.8+, JIP LN 56.95+, UI Organizer | Built 2026-11-14, untested in play. Disable Primary Needs HUD |
| Target Readout | A Terminator-style readout beside the reticle while your crosshair is on an NPC or creature within range (3,000 units, about 43 m): its **name**, **level** and **condition** (or DECEASED), **faction** (the most specific of 41 vanilla factions, so Crimson Caravan before NCR and Fiends before Raiders; a creature's class when it has none), **status** towards you (HOSTILE, ENGAGED, NEUTRAL, FRIENDLY, ALLY) and **weapon** with its class ("HUNTING RIFLE / RIFLE"). Updates four times a second, lingers about a second after the crosshair leaves, and hides in menus, VATS and the kill camera. Red by default, or the HUD colour. No plugin. | xNVSE 6.2.8+, JIP LN 56.95+, UI Organizer; JohnnyGuitar NVSE optional (HOSTILE as the compass shows it). Enable `TargetReadout.esp` for the passive scan | Disabled 2026-11-19: in VATS it took the focus from the target and showed the wrong text. Its loader and UI Organizer entry are in disabled/Target Readout until it's fixed |
| Smart Loot | Auto-loot that takes what is useful to you now: ammo for the weapons you carry (up to a cap), the best weapons and armor in reach that beat yours, spares for repairs, weapon mods that fit, a few of each aid item, keys, notes, anything weightless with value, and anything else worth enough caps a pound. From loose items, corpses and unowned containers (unlocked with your skill when that's no crime). Never steals. Also eats, drinks and patches you up (replaces Hardcore Helper). Settings: equip the **Scavenger's Duffel (Smart Loot)**. | xNVSE 6.4+, JIP LN, JohnnyGuitar NVSE, ITR NVSE (auto-consume). Enable `SmartLoot.esp` | Built 2026-11-14, untested in play. Disable Auto Loot Enhanced / Ultimate and Hardcore Helper |
| Ammo Boxing | Your loose ammo goes into neat boxes, by hand and slowly (about 2 rounds a second, out of combat), and boxes are opened again as your weapons need rounds, at once and in combat too. Kept loose: two magazines (at least 20 rounds) of the ammo in your hands, one magazine for each other weapon you carry, and Fission Power's fuel while you own power armor; every other round, of every calibre, gets boxed. A box is "<ammo> Box [N]" with Ammo Boxes' count (pistol 50, rifle 20, assault 100, shell 12, anti-materiel 10), weighs its rounds plus 5 percent and a little cardboard, and sells whole at the rounds' full value (Ammo Boxes values loose rounds at a quarter). Smart Loot's ammo cap and the bank's top-ups count boxed rounds. AmmoBoxing.esp (one box per ammo type) is generated from your load order at build time (`tools/gen_ammo_boxes.py`), locally, and box IDs stay fixed between builds. Settings: `_abOn`, `_abRate`, `_abHand`, `_abOther`, `_abMsg` (see the loader). | xNVSE, JIP LN; Ammo Boxes for the box sizes (optional: clip sizes without it) | Off since 2026-11-19 (settings v2, `_abOn` 0): boxes you carry are opened back into rounds and nothing new is boxed. `player.AuxVarSetFlt "_abOn" 1` turns it back on |
| Survival Start Kit | Gives Lonesome Road's Roughin' It! Bedroll Kit (sleep anywhere outdoors) at the start of a new game, or on the next load of an existing save, once, the same way the DLC does. No plugin. | Lonesome Road, xNVSE 6.1+, JIP LN 56.95+ | Built 2026-11-11, untested in play |

## How the Survival Start Kit works

New Vegas has no command to start a run with an item, and a plugin's start-up script must be
compiled by the GECK. Instead this uses JIP LN NVSE's script runner: text files in
`Data\nvse\plugins\scripts\` run on game events. `ln_` files run on a new game and on every load.
They run in the console environment, so editor IDs don't resolve; forms are built from
`LonesomeRoad.esm`'s load-order index (`BuildRef`).

The kit (ALCH `0x00CD51` in LonesomeRoad.esm) has its own scripts. Using it from the Pip-Boy opens
the sleep menu. It works outdoors only, and not in the Lucky 38, the Fort or the Big MT greenhouses.
Its OnAdd shows its intro message and sets `NVDLC04GenericPerkQUEST.bFirstPickedUp`
(`0x00A603`), which this mod checks so the kit is given only once.

Check it worked: the intro message box appears in Doc Mitchell's house on a new game, and the
console (`~`) shows "Survival Start Kit: gave the Roughin' It! Bedroll Kit".

## How Monocyte Limb Regen works

The vanilla implant's effect script (`ImplantRegenScript`) restores Health by
`ScriptEffectElapsedSeconds / 10` each frame, which is 0.1 a second. This mod's `ln_` script
registers an xNVSE `CallWhilePerSeconds` that, once a second, restores each of the six limb
conditions by 0.1, but only while the player has `ImplantRegenPerk` (FalloutNV.esm `0x14CCE1`).
Flags 4 + 16 keep it out of menus and pauses, like the implant's own effect.

It is registered again on every load and new game, and xNVSE clears all repeating calls on
those same events (`ClearDelayedCalls` in its load and new-game hooks), so it never stacks.

Check it worked: with the implant, cripple a limb (`player.DamageAV LeftMobilityCondition 100`
in the console) and watch it come back in the Pip-Boy's status page.

## How Wasteland Bank works

The 2011 Bank Card's bugs and their fixes:
- **Loan interest every few seconds instead of weekly.** It stored the day as a whole number and
  compared it with the fractional day. Here every day count is whole (`Floor GameDaysPassed`), and
  interest is 0.5% per 7 whole game days.
- **Auto-convert and auto-consolidate never ran.** Its seconds timer was a whole number and stayed
  at 0. Here they run on a 10-second tick.
- **Cash figure up to a few seconds old.** Depositing just after spending could credit caps you no
  longer had. Here every button counts your caps at the moment you click it.
- **Auto-deposit took every cap you carried.** Here it keeps a chosen amount on hand
  (100/200/500/1000, default 200).

Currency converts at each item's own value in the game, read with `GetValue`, so a mod that
reprices money is followed. Caravan money (the `CMNY` twins) converts at its matching item's value.
Deposit interest stays as in the original: 0.5% a game day plus Barter/50000, compounding. The
rates are at the top of `Tick.txt` and `Loan.txt`.

Layout: `nvse/plugins/scripts/ln_wasteland_bank.txt` gives you the bank card if you have none,
registers the card's equip handler (`OnEquip.txt`, which calls `UseCard.txt`) and a 10-second bookkeeping tick on every load. Each menu and its buttons is a user-defined
function in `nvse/user_defined_functions/WastelandBank/`, compiled by xNVSE at startup and called
with `CompileScript`. Balances are JIP auxiliary variables on the player (`_wb...`), saved in
JIP's co-save. Console: `call (CompileScript "WastelandBank/Open.txt")`.

## How Auto Smoke works

Auto Smoke has been part of Wasteland Tweaks since 2026-11-15. Its plugin is still `AutoSmoke.esp`,
so the Cigarette Case and your settings carry over. Light Up and Smoke puts butts, empty packs and
empty cartons in your inventory. Auto Smoke drops them where you stand every 5 s, whether you lit
up by hand or not. They're worth nothing, so Smart Loot leaves them. Turn it off with
`player.AuxVarSetFlt "_asNoLitter" 1`.

**Nicotine alertness (Hardcore, on by default, toggle in the case's menu).** A smoke that's just
been lit, by hand or automatically, lowers sleep deprivation by 20 (cigarette), 25 (cigarillo) or
35 (cigar). The stages are at 200/400/600/800/1000, so that's about a tenth of a stage. Each smoke
in the last 6 game hours halves the next one's effect, so chain-smoking can't replace sleep.
- **Bedtime:** a smoke within 1 game hour of sleeping takes away Well Rested. A JIP handler flags
  it when the Sleep/Wait menu opens, and Well Rested is removed when you wake.
- **Withdrawal:** while you have Nicotine Withdrawal, sleep deprivation builds 25% faster. This is
  measured from its own rise, so it follows the game's real rate.
- **"When tired" mode:** a new auto-smoke setting that lights up at Tired (200+), but only while
  another smoke would still give at least half its effect.
- **Safety:** all sleep-deprivation access goes through `NicSleep.txt`. It is optional in the load
  check, so if it ever fails to compile only this feature turns off. After each smoke the console
  shows the actual change.


Light Up and Smoke Those Cigarettes makes smokes aid items: using one from the Pip-Boy runs its
script, which wears a lit cigarette (cigarillo, cigar) in the mouth slot, applies the tobacco
effects and addiction chance, and turns it into a butt about 2 minutes later. Auto Smoke uses the
item the same way (`EquipItem` on the aid item), so all of that still applies; it only decides when.

Every 5 seconds of play (not in menus or while paused) it checks whether you are smoking, by
looking for a worn lit smoke the same way the mod does. If not, it counts the time since the last
one went out and, after the chosen break, lights the next: ordinary cigarettes first, then
cigarillos, then cigars. With no loose smokes it opens a pack, or else a carton, and lights
one from it on the next check. Lucky cigarettes come last, only when nothing else is left to
smoke or open (on you, then in the cheat terminal's storage). It never lights up while
something else is worn in the mouth slot (lighting up would take it off).

The "only when craving" setting lights up when you have Nicotine Withdrawal (its Agility effect,
`AddictRedAGTobacco`, FalloutNV.esm `0x0FAB0F`). Default: on, 5 minutes between smokes, open
packs on. Settings are per character, in JIP aux variables (`_as...`). It does nothing if the
smoking mod isn't loaded.

Check it worked: with some cigarettes, equip the Cigarette Case, close the Pip-Boy, set "keep one lit", close, and wait a few
seconds. You should hear the lighter.

## How Perk Bank works

On the level-up menu's perk page, the Continue/Done button is clickable only while the menu's
`_CurrPoints` equals its `_MaxPoints`, which means "perks chosen = perks offered" (vanilla
`levelup_menu.xml`). Clicking it finishes the menu with no other check. The decompiled click handler
(0x00785AA0, case 7) just moves to the next page, and past the last page the menu closes. You get
stuck when every perk the game lists is greyed out, because then nothing can be picked. Perk Bank
watches the menu every frame and holds `_MaxPoints` equal to `_CurrPoints`, so Done always works.

- **Done without a perk:** the perk is banked (`_pbBank`, saved with the game), with a message.
- **Spending:** the game only offers perks on a perk level, and only one per menu
  (`LevelUpMenu_Create`, 0x00784C80, fills the list only when your level divides by
  `iLevelsPerPerk`). So when you take a perk with some banked, the level-up menu opens again (JIP
  `ShowLevelUpMenuEx 0`), once per banked perk. Close one of those without picking and the bank stays
  as it was. If nothing is offered, the bank waits.
- **Check the bank:** in the console, `print player.AuxVarGetFlt "_pbBank"` shows how many are banked.

## How Wasteland Market works

**Categories.** On every load, each loaded item (ammo, aid, weapons, armor, misc; JIP
`GetLoadedTypeArray`) is sorted into a category, and its original value is noted. Worthless, quest
and unplayable items and currency are left out.

| # | Category | How an item gets there | Market depth (caps of net trade per 10%) |
|---|---|---|---|
| 0 | Ammo | any other ammo | 600 |
| 1 | Energy cells | ammo named energy cell, microfusion, electron charge or flamer fuel | 400, scarce |
| 2 | Fission batteries | the Fission Battery | 300, scarce |
| 3 | Medicine | aid flagged as medicine | 400, scarce |
| 4 | Food and drink | other aid | 300 |
| 5 | Chems | addictive aid | 400 |
| 6 | Weapons | weapons | 1500 |
| 7 | Armor | armor | 1500 |
| 8 | Pre-war goods | anything named "pre-war" | 500, scarce |
| 9 | Scrap and junk | other misc items | 400 |

**Prices.** Each category has a multiplier, 1 = normal, and every item's value is set to its
original value times that multiplier (JIP `SetBaseItemValue`). Buying and selling prices change
everywhere at once, and so does Smart Loot's "worth taking" rule.

- **Your trading:** what you carry when a barter opens and closes (menu 1053) gives your net
  purchase per category, in caps at original value. Buying pushes the price up and selling pushes it
  down, by 10% per "depth" of caps. The limit is 50% either way.
- **Scarce goods keep a premium:** a quarter of any rise also raises the level a scarce category
  settles back to (at most +25%), and that extra fades only very slowly.
- **Settling:** every game day, prices drift 10% of the way back, so about halfway in a week.
- **Supply follows price:** each merchant you've traded with is remembered, up to 30. While a category
  sells at least 10% above its settling level, each of them has a daily chance equal to the premium
  (+40% gives a 40% chance) to bring in stock: a random item of that category in their stock
  container. Each delivery eases the price 2%. So buying fission batteries gets more of your traders
  carrying them.
- **Market events:** an 8% daily chance, which can be switched off in the pamphlet. A scavenger's big
  haul floods a random category (down 20-40%), or a shortage drives it up (20-40%).

**The pamphlet.** The Mojave Market Pamphlet, in Apparel, lists every category at least 3% off normal
(up or down, by how much, and why: your buying, your selling, a haul, a shortage, or traders bringing
stock), the latest news, and how many traders you deal with.

## How Needs Meters works

Needs Meters replaces Primary Needs HUD. It shows thirst, hunger, sleep and radiation as four small
meters on the right of the HUD, above the ammo counter, drawn in the HUD colour like the vanilla HP
and AP bars:

- **H2O, FOD and SLP drain** as you get thirsty, hungry and tired, and are shown only in Hardcore
  mode. Each meter has five segments, one per Hardcore stage (200 points each).
- **RAD fills** as radiation builds, and is shown only while you have any.
- A meter switches to the HUD's alternate colour (the one the vanilla radiation meter uses) once its
  penalties start: need 400+, or rads 200+. It blinks at the critical stage (800+).

**How it gets onto the HUD:** Primary Needs HUD replaced the game's whole `hud_main_menu.xml`.
Needs Meters adds one file instead: UI Organizer reads `uio/public/NeedsMeters.txt` and injects
`menus/prefabs/NeedsMeters/NeedsMeters.xml` into the HUD. That XML is generated by
`tools/gen_needs_meters.py`, which `build.py` runs. A script updates the values once a second. There
is no plugin, so it needs no load-order slot. It needs xNVSE, JIP LN NVSE and UI Organizer.

**Settings (console):**
- `player.AuxVarSetFlt "_nmOff" 1` hides the meters, and 0 shows them again.
- `player.AuxVarSetFlt "_nmX" -40` moves them 40 left, and `"_nmY" 30` moves them 30 down.
- `player.AuxVarSetFlt "_nmGap" 16` sets the space between rows. The default is 10. Rows are spaced by
  the label's real height plus this gap, and the bars are centred on the labels.

Settings are saved with the game.

**Check it worked:** in Hardcore, the three meters show on the HUD and shorten as time passes, and
RAD appears after drinking irradiated water. If nothing shows, the console says whether the HUD file
was injected.

## How Target Readout works

Point the crosshair at an NPC or creature within range and a five-line readout appears above and to
the right of the reticle, its last line just above the reticle's level, so it stays clear of the
game's own prompt (the name and "E) Talk") under the reticle:

```
NAME: BENNY
LEVEL 12   CONDITION 85%
FACTION: THE CHAIRMEN
STATUS: NEUTRAL
WEAPON: MARIA / PISTOL
```

- **Faction** is the first of 41 vanilla factions the actor is in, checked most specific first
  (`TargetReadout/Faction.txt` lists them with their form IDs). Groups whose members are also in a
  wider faction come first: Crimson Caravan before NCR, Fiends before Raiders, Jacobstown before
  generic Nightkin. Armor, dialogue and utility factions are left out, because they would mislabel
  people. With no match an NPC reads UNAFFILIATED and a creature reads its class (ANIMAL, MUTATED
  INSECT, ROBOT and so on, from JIP's `GetCreatureType`). DLC factions are not covered.
- **Status**, in this order: TERMINATED (dead), ALLY (your companion), ENGAGED (fighting you),
  HOSTILE, ALLY or FRIENDLY (faction relation), NEUTRAL. HOSTILE is the compass's own test (red on
  the compass, from JohnnyGuitar NVSE's `IsCompassHostile`, which counts aggression, reputation and
  disguises). Without JohnnyGuitar NVSE it is the game's `GetShouldAttack` ("would attack you on
  sight"), or a faction that counts you an enemy. The faction relation alone would miss most
  hostiles: in FalloutNV.esm Raiders, Fiends, Vipers, Scorpions and the Powder Gangers have no
  reaction to the player's faction, and NCR and the Legion are neutral to it whatever your
  reputation. The combat, relation and compass checks each sit in an optional file
  (`TargetReadout/Rel.txt`, `TargetReadout/Hostile.txt`): if one fails to compile, the console says
  so and only that part of the STATUS line is lost.
- **Weapon** is the equipped weapon and its class from xNVSE's `GetWeaponType`, or UNARMED.
- Tumbleweeds are left out: the game makes them creatures ("Wind Brahmin"), in the Nightkin and Super
  Mutant factions among others.

**How it gets onto the HUD:** the same way as Needs Meters. UI Organizer reads
`uio/public/TargetReadout.txt` and injects `menus/prefabs/TargetReadout/TargetReadout.xml` into the
HUD. That XML is hand-written. A script runs four times a second and writes the readout text to it.
When the crosshair leaves, the readout stays for half a second, fades over the next half second, and
then hides. It hides at once when VATS opens and during the kill camera. The crosshair reference
comes from JIP's `GetCrosshairRefEx`, which reaches past activation distance. If that function can't
be used, the readout falls back to xNVSE's `GetCrosshairRef`, and the console says that targets are
read only within reach.

**Only in VATS (default):** the readout shows while you're targeting in VATS, beside the target VATS
has lit up (JIP's `GetEnemyHealthTarget`; placed with JohnnyGuitar NVSE's `WorldToScreen`, else by the
reticle), and follows as you switch targets, so it isn't always lighting up the HUD. A sixth line gives
the body armor and its DT. `"_trAimZ" 120` moves the point it sits beside higher up the target. `"_trVats" 0` shows it
whenever the crosshair is on someone, as before.

**Passive scan:** every 6 seconds while your weapon is out, the people and creatures around you in
sight flash a soft outline for 2 seconds, in the STATUS line's colours: enemies red, neutrals amber,
friends and allies green. The outlines are softened copies of the Spotter perk's outline, so they
shimmer gently and fade on their own. Needs `TargetReadout.esp` enabled. `"_trScan" 0` switches it
off; `_trScanT` (seconds between scans), `_trScanD` (how long they last), `_trScanR` (range, 4000),
`_trScanW` (0 also with the weapon away) and `_trScanLOS` (0 also through walls) tune it.

**Typing it out:** each new target's readout types itself out in the game's terminal font, line by line
behind a block cursor, with the terminal's character clicks, in well under a second. The same target
updates in place without retyping; look away and back and it types again.

**Settings (console):**
- `player.AuxVarSetFlt "_trOn" 0` switches the readout off, and 1 switches it on again.
- `player.AuxVarSetFlt "_trRange" 5000` reads actors up to 5000 units away. The default is 3000.
- `player.AuxVarSetFlt "_trRed" 0` shows the text in the HUD colour. 1 is red, the default, and 2 is
  the HUD's alternate colour.
- `player.AuxVarSetFlt "_trX" -40` moves it 40 left, and `"_trY" 30` moves it 30 down.
- `"_trType" 0` shows each readout at once; `"_trStep" 5` types faster (letters per frame, default 3);
  `"_trSound" 0` silences the clicks.

Settings are saved with the game.

**Check it worked:** aim at anyone in Goodsprings and the readout appears. If nothing shows, the
console says whether the HUD file was injected or a script failed to compile. If the text shows white
instead of red, set `_trRed` to 0 or 2 (the red uses plain RGB tile traits, untested in this repo).
Stand next to an NPC, close enough to talk, and check that the readout doesn't cover the game's
prompt (or the sneak indicator while crouched); move it with `_trX` / `_trY` if it does. Check STATUS
at a raider camp before they see you (HOSTILE) and, on a save where the NCR is vilified, at an NCR
patrol (HOSTILE).

## How Fission Power works

Once a second, while you wear power armor, it measures how far you have moved and turns that into
steps (52.5 game units, 0.75 m, per step). One fission battery powers a suit for 10,000 steps, about
7.5 km. That is roughly half an hour of nonstop running. Just having the suit online also draws
power, more slowly: by default 1 step's worth per second of play, so a battery lasts about 2.8 hours
standing still. Time skipped by waiting or sleeping doesn't count, since the check only runs during
play.

**Fast travel drains it too.** By default, a jump within one outdoor worldspace counts as fast travel and
uses power for the straight-line distance times 1.25, since roads wind. A long trip can use several
batteries: they're all ejected where you arrive, and one message says how many. Doors and interiors
don't count. Turn it off with `player.AuxVarSetFlt "_fpFT" 0`. Doors, fast
travel and other jumps (a change of cell, or of worldspace outside, or more than 1,000 units in one
second) don't count. Only armor the game flags as power armor needs power. NCR Salvaged Power Armor
has had its servos stripped, and the game doesn't flag it, so it runs on nothing.

- **A battery runs out:** the spent one is ejected and dropped at your feet as a Depleted Fission
  Battery (worth nothing, so Smart Loot leaves it), with the battle rifle's crisp clip-spring
  sound (This Machine's reload sound, part 3). A fresh one
  from your inventory goes in, and a message says how many spares are left.
- **No batteries left:** the suit is dead weight. Like NCR Salvaged Power Armor, the stripped-servo
  suit, you get Agility -2, and the suit's own Strength bonus is cancelled (read from its
  enchantment). On top of that, the dead servos drag against every move, so you are **25% slower**.
  Vanilla salvaged armor has no speed penalty, but its servos are gone rather than seized. Speed is
  the SpeedMult actor value. The game caches movement speed, so JIP's `SetSpeedMult` refreshes it
  and the change applies at once. All of it comes back as soon as you load a battery or take the
  suit off.
- **Low power:** a warning at 10% when you have no spares.
- **On the HUD:** Needs Meters shows a **PWR** meter (five segments, alternate colour at 20%, blinking
  at 10%) and your spare count, only while you wear power armor.
- **Smart Loot:** while you own power armor, it keeps up to 4 fission batteries (6 lb each), within
  its carry-weight reserve.

The charge belongs to you, not to each suit, so swapping suits keeps it. Your first suit comes with
a full battery.

**Settings (console):**
- `player.AuxVarSetFlt "_fpLife" 20000` sets the steps per battery.
- `player.AuxVarSetFlt "_fpPen" 0` turns off the dead-suit penalty.
- `player.AuxVarSetFlt "_fpSlow" 40` sets how much slower a dead suit makes you, in percent.
- `player.AuxVarSetFlt "_fpIdle" 2` sets the standby draw, in steps per second worn (0 = none).
- `player.AuxVarSetFlt "_fpSnd" 1` sets the eject sound to part 1, 2 or 3 of the battle rifle's
  reload (default 3). To hear them in the console: `playsound 174696`, `174697`, `174698`.
- `player.AuxVarSetFlt "_slBatt" 6` sets the batteries Smart Loot keeps.

Take power armor off before uninstalling, or a dead-suit penalty that is active at the time stays.

## How Smart Loot works

A light check every 0.25 s also runs a pass early when there's a reason. If you've moved about
1.4 m since the last pass, it runs one at most once a second. If your crosshair is on a container,
corpse or item within reach, it runs one straight away. So things are looted as they come into
reach. Standing still adds nothing.

Every 1.5 seconds of play (never in menus, and by default not in combat), Smart Loot scans
everything within reach once. It sorts what it finds into loose items and containers or corpses, and
only then picks things up, at most 10 stacks per check. Picking up in the middle of a scan is what
crashed Auto Loot Enhanced. Loose items are activated for you, as if you had pressed E, so their
scripts run and the game adds them as usual. Items from containers and corpses move whole
(JIP's `RemoveItemTarget`), keeping their condition and mods. Each pickup plays the item's own
pickup sound, unless that sound is already playing.

**What it takes**, in order:

| Rule | Default | Choices |
|---|---|---|
| Every currency (caps, NCR dollars, Legion coins, pre-war money, caravan money, casino chips, Sierra Madre chips), Sunset Sarsaparilla star caps, NCR dogtags, skill magazines and bobby pins, quest flag or not | always | |
| Keys and notes | always | |
| Aid that weighs nothing (chems, stimpaks), even if worth nothing | always | |
| No weight but some value (caps, money, magazines) | always | |
| Ammo that a weapon you carry can fire (including its special ammo) | up to 300 per calibre | 100, 200, 300, 500, no cap |
| Weapons and armor rated above yours, and only the best of those in reach (see below) | 10% better | off, any better, 10%, 25%, 50%; armor on or off |
| ...except ones whose Strength requirement you don't meet | left | take or leave |
| Spares of your equipped weapon or body armor, for repairs, two at most | when it is under 60% condition | off, 40%, 60%, 80% |
| Grenades, mines and thrown weapons | up to 10 of each | 5, 10, 20, no cap |
| Any other weapon or armor, to sell | left | left, or worth at least 20, 50 or 100 caps a pound |
| Weapon mods that fit a weapon you carry | if you don't have one | |
| Food, drink and other aid with weight | up to 5 of each | off, 3, 5, 10, 20 |
| Anything else | worth at least 10 caps a pound | off, 5, 10, 20, 50 |
| Quest items | left | take or leave |

**Weighing up weapons and armor (2026-12-15):** before anything is picked up, every weapon and piece of
armor in reach is rated, and so is everything you carry. Only the best find for each weapon skill and
armor slot is taken, and only if it beats yours. The message says why: "better weapon, Service Rifle
(13 damage, 55 DPS). Rated 19, your best 11".
- **Weapons:** 65% lasting DPS (the Pip-Boy's DPS, spread over reloads), 35% damage per hit, both after
  the armor you've been fighting takes its share. Then accuracy, range, weight, Skill or Strength you
  lack, the ammo you carry for it, that copy's condition and its fitted mods. Launchers count their
  blast, then half marks, since you can't use them up close.
- **Armor:** DT and damage resistance, plus what it's enchanted with (a SPECIAL point counts as 2 DT).
  Less for weight, for medium and heavy armor slowing you down, for poor condition, and for faction
  outfits, which are disguises. Power armor counts only once you're trained. Body, head, and eyes and
  face are compared separately.
- A weapon of a skill you don't use has to beat your best weapon overall.
- An upgrade may use the carry weight kept free, but never overloads you. If there's no room, it says so once.
- Corpses with nothing better are remembered, so they aren't rated again until your own gear changes.

`python tools/sim_gear_ratings.py` prints the ratings for your load order; add `picks` to see what
would be taken from a few sample piles. With `_slDebug` on, SmartLoot.log has a `rate:` line for each.

**Plants:** a harvestable plant in reach whose produce feeds you or quenches thirst is harvested as
you pass, as if you pressed E: banana yucca, barrel cactus, prickly pear, Nevada agave, honey
mesquite, maize, pinto, jalapeño, buffalo gourd, cave fungus, and the herbs that also count as
Hardcore food (xander root, broc flower, white horse nettle). The produce goes through the same rules
as any other food (up to 5 of each by default, and never your last 25 lb of carry weight), and
someone else's crop is left alone. The list is built from your load order at build time
(`tools/gen_food_flora.py`, local only), so modded plants scripted the vanilla way are included.
Turn it off with `player.AuxVarSetFlt "_slPlantOff" 1`.

**Learning (2026-12-05):** Smart Loot watches how you fight and loots for that. Every shot you fire
is noted: the weapon, the ammo and its rounds, and the damage threshold of whatever is under your
crosshair. The counts fade by half every 3 hours of play, so recent habits count most. Once you've
fired 20 shots lately:
- **Ammo** for each carried weapon is kept to what you'd fire in 3 hours of play at your recent
  rate. That's never less than two magazines (at least 12 rounds) and never more than the ammo cap.
- **The best kind** of that ammo gets the whole amount. Best means the most damage per hit through
  the armor you've been shooting, judged from each kind's ammo effects. So hollow point wins
  against soft targets and armor piercing against heavy armor. A worse kind only fills what the
  better ones you carry don't cover, and a kind under half the best's damage is left.
- **Ammo is no longer taken just for its caps value.**
- **Weapons** are compared by DPS against that armor. Only weapon skills you actually use keep a
  "best" of their own, so a knife you never swing doesn't make every better knife worth carrying.
- **Before learning starts,** everything works as before.

The ammo effects come from your load order at build time (`tools/gen_ammo_profiles.py`, local only).
The debug log (`SmartLoot.log`) gets a `learn:` line whenever an ammo target changes.

Settings:
- `_slLearn` 0 turns learning off.
- `_slHalf` sets the hours of play for habits to fade by half (default 3).
- `_slSupply` sets the hours of ammo to carry (default 3).
- `_slAmmoSell` 1 also takes other ammo worth the caps per pound, to sell.

See `docs/smart-loot-engine.md`.

**Carry weight:** weighted items never use your last 25 lb of carry weight (0, 10, 25 or 50).

**Containers and corpses:** corpses are always fair game. A container or loose item is taken from
only if neither it nor its cell has an owner, or if every owner is your **enemy**. An enemy is a
faction the game counts as hostile to you (`GetPCEnemyOfFaction`, the test the Lucky 38 scripts use),
or a person in such a faction. Robbing the Legion once it wants you dead costs no karma: an enemy's
loose item is made yours just before it is picked up, and items from containers arrive with the old
owner cleared, so nothing is marked stolen. This can be switched off ("Enemies' things" on page 2).
It never empties your own containers at home. A
locked container is unlocked if your Lockpick skill is at least the lock's level, or with its key.
It gives the same XP as Auto Loot Ultimate (20, plus 10 per lock level). Optionally it also uses up
a bobby pin. "Requires key" locks need the key.

**Searched containers stay slightly open.** Once Smart Loot has gone through a container, it
plays the container's own "Open" animation (JIP `PlayAnimSequence`) and freezes it part-way 0.3 s
later (`SetAnimSequenceFrequency "Open" 0`), so you can see what's been searched. All the common
vanilla containers (footlockers, ammo boxes, lockers, gun cabinets, trunks, first aid kits,
toolboxes, safes) have that animation. Plain metal boxes don't, so they can't show it. Searched
containers are remembered with the save and open again when you come back. Turn it off with
`player.AuxVarSetFlt "_slAjar" 0`.

**Other settings:** reach (150, 200, 300 or 450 units), messages (off, upgrades and unlocks, or every
pickup), pickup sounds, and looting in combat.

**Auto-consume** (settings page 3; replaces Hardcore Helper). Items are used through ITR NVSE's
`UseAidItem`, which is the game's own "use from the Pip-Boy" path. Each one plays its own eating or
drinking sound, counts toward addiction and gets your perks. Hardcore Helper applied the effect and
deleted the item instead, and only knew about 60 items by name. Smart Loot reads each item's own
effects, so modded food works too.

| Need | When | Uses |
|---|---|---|
| Stimpak | at 25% health or less, **even in combat**, one at a time | the cheapest healer (stimpak before super stimpak) |
| Everything below | **never during combat**, checked every 6 s | |
| Crippled limb | any limb crippled | the cheapest limb restorer (doctor's bag) |
| Radiation | 50 points before radiation sickness | RadAway |
| Taking radiation | while you are being irradiated | Rad-X |
| Thirst, hunger (Hardcore) | 50 points before the first penalty stage | water and food |
| Sleep items (off by default) | 50 points before the first penalty stage | coffee, Nuka-Cola... |

The thresholds are read from the game's own stage records (Water1, hunger1, sleep1, Rad1), so a mod
that moves them is followed.

**Never for less than it gives.** An item is only used when every need it restores is at least what
it restores: an apple (thirst 10, hunger 15) isn't eaten for its water until you're 15 points hungry
too, and RadAway waits until there's a whole dose of radiation to take away. Each item is counted at
the most it can give (a perk's bonus included). When nothing fits, nothing is used until something
does. With power armor on, Fission Power's suit feeds you instead, in exact amounts from its
reservoirs, so nothing is wasted there either.

**Which food or drink:** the **heaviest for what it gives** goes first. If another item gives the
same thirst for less weight carried, the heavier one is used. Weightless items go last, and among
equals the cheaper goes first. Aid (stimpaks, doctor's bags, RadAway, Rad-X) uses the cheapest that
works. It never uses quest items. It also avoids addictive items (chems, alcohol), and only uses
irradiated food or dirty water when nothing clean is left.

**Choices:** the 50-point margin (0, 25, 50 or 100), the stimpak level (never, 15, 25 or 40%), each
need on or off, and the food rule (never irradiated or addictive / irradiated only if nothing clean
/ anything).

**How it decides what you want:** every few seconds, or as soon as what you carry changes, it reads
your inventory and builds its lists. These are the ammo types your weapons fire, the mods that fit
them, your best DPS for each weapon skill, and your equipped weapon if it needs repair. The lists are
empty form lists in `SmartLoot.esp`, filled at run time.

**Check it worked:** after enabling, a Scavenger's Duffel appears in Apparel. Walk over some ammo
for a gun you carry and it is picked up with its usual sound. Ammo for guns you don't carry stays
where it is.

## How Scan Null Fix works

Three New Vegas crashes on 2026-11-12/13 were all at `nvse_1_4.dll`+0x36C03. Cobb Crash Logger's
stack was `RefMatcherFormType::Accept` < `GetCellRefEntry` < `CellScan` < `GetNextRef`, with the
base-form pointer null. In xNVSE 6.4.9 (`Commands_MiscRef.cpp`), the matchers behind every
reference scan read `refr->baseForm->typeID` without checking `baseForm`, and a scan tests every
reference in the cell. Auto Loot Enhanced picks items up in the middle of its scans, which can
leave such a reference behind; its weapon scan (type 40) is the next full pass and crashes.

`native/ScanNullFix/ScanNullFix.cpp` is a small xNVSE plugin. At load it replaces the base-form
read in `RefMatcherFormType`, `RefMatcherActor` and `RefMatcherItem` (`Accept`) with a jump to a
stub that does the same read, checks for null, and takes the function's own "no match" exit. It
checks the DLL's timestamp, the exact original bytes and each exit before changing anything, and
patches nothing otherwise. The result is written to `ScanNullFix.log` next to `FalloutNV.exe`.

Build: `python native/build_native.py` (Visual Studio Build Tools 2022, x86, static CRT). The DLL
is committed, so `build.py` needs no compiler. Test: `native/ScanNullFix/test_harness.cpp` maps the
real `nvse_1_4.dll` without running it, calls the three real functions with fake objects, and
checks that a reference with no base form crashes before the fix and is skipped after, with
normal references matching as before. When xNVSE updates, re-check the three functions
(`dumpbin /disasm` around `?Accept@RefMatcher...`) and update the offsets, bytes and timestamp,
or drop the fix if xNVSE has added the check.

## Session watcher (`tools/fnv_watch.ps1`)

A small PowerShell script for chasing crashes. It waits for `FalloutNV.exe`, records its memory
every 10 s, and when the game exits saves that session's logs (xNVSE, error, Havok, crash logger,
DXVK, Scan Null Fix, plugins.txt) into `Documents\My Games\FalloutNV\SessionLogs\<start time>\`
with a `summary.txt`: duration, whether it crashed, peak memory against the 32-bit 4 GB ceiling,
and the last save/load events. It keeps the newest 30 sessions. To run it at sign-in, put a
shortcut in the Startup folder:
`powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File tools\fnv_watch.ps1`.
`-TestStart "<date time>"` summarizes an earlier session's logs and exits.

## License

MIT (see `LICENSE`). Wasteland Bank is a fresh rewrite inspired by Bank Card (Nexus 39741) and
contains none of its files. Auto Smoke uses, but doesn't include, Light Up and Smoke Those
Cigarettes (Nexus 49677).

## Wasteland Exchange (inside Wasteland Bank)

From the bank card's menu, **Wasteland Exchange (stocks)**. Full design and rationale:
[docs/wasteland-exchange-design.md](docs/wasteland-exchange-design.md).

- **Two exchanges.** The New Vegas Exchange (Mr. House's, in caps): Gun Runners, Van Graff Energy,
  Mojave Express, The Tops, Gomorrah, Ultra-Luxe, Atomic Wrangler, RobCo Industries. The Hub
  Exchange (NCR, in NCR dollars at the game's own rate): Gun Runners, Crimson Caravan, Happy Trails,
  Water Merchants, Far Go Traders, Brahmin Barons, NCR War Bonds. Trades settle in caps through
  the bank balance.
- **Prices.** Each stock's price is its start price × e^(level + shock + wobble). The wobble moves
  every game day, mean-reverts, and is half shared within a sector. News shocks fade with a 7-day
  half-life. The level is permanent and changes only through big events. The randomness is seeded
  per character, so reloading replays the same market.
- **News.** 30 events, keyed to real quest stages and deaths (e.g. *My Kind of Town*'s sheriff,
  *How Little We Know*, *The House Always Wins*, Alice McLafferty, the Van Graffs, each faction's
  march on the Dam). Each posts a Mojave Market Wire headline. Wiping out the Van Graffs **delists**
  Van Graff Energy. When the exchange is added to an existing save, past events are priced in
  quietly.
- **Getting rich.** Calling the war right pays: RobCo bought early and held through House's whole
  path is about 5×. Holding NCR bonds when the Legion takes the Dam is not a good time.
- **Dividends** are paid weekly. Reinvestment can be switched on per stock (fractional shares).
- **Short selling.** Your equity must cover half of all short positions to open one. A weekly
  margin check covers everything if equity drops below 30%. Shorts pay the dividend plus a 0.2%
  weekly borrowing fee. A delisting settles shorts at 5% of the price.
- **Costs.** Buying pays price + 1.5%; selling gets price − 1.5%.
- **Auto-invest** (Exchange settings). Once per game day, the bank balance above a **reserve**
  (0–25,000 caps, default 1,000) is invested in 100-cap steps, up to 10,000 caps a day. Each step
  buys the eligible stock you hold least of by value, so the money spreads evenly. **Index** uses
  every listed stock; **my stocks** only tops up stocks you already own. It skips delisted stocks
  and anything you're short, costs the same as buying by hand, and has an **Invest now** button.
  It pairs with the bank's auto-deposit: caps carried above your keep amount go to the bank, then
  into stocks.
- **Reinvest all dividends** (Exchange settings): an account-wide switch. When it's on, every
  holding reinvests; when it's off, each stock's own setting applies.
- **Currencies float with faction power.** The NCR dollar and the Legion denarius are priced by
  the same engine, as a multiplier on their vanilla values. Kimball's fate, Nelson, Forlorn Hope,
  the Boomers, Caesar, Lanius, General Oliver and each faction's march on the Dam all move them.
  Merchants see the new values: every load and every 10 s, the NCR notes and Legion coins are
  revalued to vanilla × multiplier, rounded to whole caps, so a $5 note is 1–3 caps. The bank's
  currency converter and the Hub Exchange use the exact rate. In simulation the NCR's path lifts
  the dollar from 0.40 to about 0.54 caps, and the Legion's sinks it to about 0.20 while the
  denarius goes from 4 to about 6. The rates show on the exchange menu.

Built from `tools/gen_exchange.py` (listings and events as a table, generating `ExData.txt` and
`ExEvents1-3.txt`). `tools/exchange_sim.py` is a Python twin of the price maths, run by
`build.py`: it checks the random draws are uniform and independent, that prices without news stay
in range, and that the best path lands at 5–6×.

