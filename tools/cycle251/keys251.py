"""Cycle 251 (PREREG251, new family; I-375 + I-387 widened): named-sequence LETTER running keys.
Writes keys251.bin (uint8 [W][97]) and keys251.tsv (family, variant, offset, conv). Windows already present in the key files given
as argv (keys217/218/221/221a/222b/233/234/236/237/239) are dropped, as are duplicates within this list.
Families (all `[speculation]`: no source says Sanborn used any of them):
  Compass recital, foreign / separator forms (I-375; case 222 did the English names without separators):
    DE32 / DE32U / DE16 / DE8  German rose: word map NORTH->NORD, EAST->OST, SOUTH->SUED (DE32U: SUD), WEST->WEST, BY->ZU
                               (Nord zu Ost, Nordnordost, Nordost zu Nord, ...; mirrors the English structure)
    DEA32                      German abbreviations (N, NzO, NNO, NOzN, ...): E->O, B->Z
    FR32 / FR16 / FR8          French rose: NORD, EST, SUD, OUEST; by-points as 'base QUART neighbour' (Nord quart nord-est,
                               Nord-est quart nord, Nord-est quart est, Est quart nord-est, ...), hyphens dropped
    EN32B / EN32O              English 32 names with BY spelled B (NORTHBEAST) / BY omitted (NORTHEAST for N by E)
    EN32X / DE32X / FR32X      32 names joined with X as separator (K2 uses X between sentences), one X after every name
  Chemical elements (I-387; case 225 used Conway's atomic numbers, never the names / symbols as letters):
    ELN / ELNX                 names Z 1..103 (names in use in 1990; 104+ were disputed then), US spelling (ALUMINUM, CESIUM, SULFUR); X-joined
    ELNUK / ELNUKX             same with ALUMINIUM, CAESIUM, SULPHUR
    ELS                        symbols Z 1..103 concatenated (HHELIBEBCNOF...)
    ELL                        letters per name (US), numeric, k = len + c, c in {0,1}
Readings: cw (fwd / increasing Z), acw (order of items reversed; compass keeps NORTH first as case 222), rev (whole letter string
reversed); cyclic, every character offset. Letter -> value conv: AZ0, AZ1, KA0, KA1 (as case 222).
Tiers (compute budget, PREREG251): all windows direct (alpha.bin^2); tier B = DE32, DE16, DE8, DEA32, EN32X also behind bank.bin
and all.bin (themed144^2). keys251b.bin is the tier-B prefix of keys251.bin (same window ids)."""
import sys
from collections import Counter
P32 = ['NORTH', 'NORTHBYEAST', 'NORTHNORTHEAST', 'NORTHEASTBYNORTH', 'NORTHEAST', 'NORTHEASTBYEAST', 'EASTNORTHEAST', 'EASTBYNORTH',
       'EAST', 'EASTBYSOUTH', 'EASTSOUTHEAST', 'SOUTHEASTBYEAST', 'SOUTHEAST', 'SOUTHEASTBYSOUTH', 'SOUTHSOUTHEAST', 'SOUTHBYEAST',
       'SOUTH', 'SOUTHBYWEST', 'SOUTHSOUTHWEST', 'SOUTHWESTBYSOUTH', 'SOUTHWEST', 'SOUTHWESTBYWEST', 'WESTSOUTHWEST', 'WESTBYSOUTH',
       'WEST', 'WESTBYNORTH', 'WESTNORTHWEST', 'NORTHWESTBYWEST', 'NORTHWEST', 'NORTHWESTBYNORTH', 'NORTHNORTHWEST', 'NORTHBYWEST']
A32 = ['N', 'NBE', 'NNE', 'NEBN', 'NE', 'NEBE', 'ENE', 'EBN', 'E', 'EBS', 'ESE', 'SEBE', 'SE', 'SEBS', 'SSE', 'SBE',
       'S', 'SBW', 'SSW', 'SWBS', 'SW', 'SWBW', 'WSW', 'WBS', 'W', 'WBN', 'WNW', 'NWBW', 'NW', 'NWBN', 'NNW', 'NBW']
import re
def tok(name): return re.findall(r'NORTH|SOUTH|EAST|WEST|BY', name)
assert all(''.join(tok(n)) == n for n in P32)
def wmap(name, m): return ''.join(m[t] for t in tok(name))
DE = {'NORTH': 'NORD', 'EAST': 'OST', 'SOUTH': 'SUED', 'WEST': 'WEST', 'BY': 'ZU'}
DEU = dict(DE, SOUTH='SUD')
FRW = {'NORTH': 'NORD', 'EAST': 'EST', 'SOUTH': 'SUD', 'WEST': 'OUEST'}
def fr(i):
    if i % 2 == 0: return wmap(P32[i], FRW)
    base, nb = (i - 1, i + 3) if i % 4 == 1 else (i + 1, i - 3)
    return fr(base % 32) + 'QUART' + fr(nb % 32)
DE32 = [wmap(n, DE) for n in P32]; DE32U = [wmap(n, DEU) for n in P32]
FR32 = [fr(i) for i in range(32)]
DEA32 = [a.replace('E', 'O').replace('B', 'Z') for a in A32]
EN32B = [n.replace('BY', 'B') for n in P32]; EN32O = [n.replace('BY', '') for n in P32]
assert DE32[1] == 'NORDZUOST' and DE32[2] == 'NORDNORDOST' and DE32[3] == 'NORDOSTZUNORD' and DE32[6] == 'OSTNORDOST'
assert FR32[1] == 'NORDQUARTNORDEST' and FR32[3] == 'NORDESTQUARTNORD' and FR32[5] == 'NORDESTQUARTEST' and FR32[7] == 'ESTQUARTNORDEST'
assert FR32[6] == 'ESTNORDEST' and FR32[25] == 'OUESTQUARTNORDOUEST' and FR32[31] == 'NORDQUARTNORDOUEST' and FR32[28] == 'NORDOUEST'
EL = ('HYDROGEN HELIUM LITHIUM BERYLLIUM BORON CARBON NITROGEN OXYGEN FLUORINE NEON SODIUM MAGNESIUM ALUMINUM SILICON PHOSPHORUS SULFUR '
      'CHLORINE ARGON POTASSIUM CALCIUM SCANDIUM TITANIUM VANADIUM CHROMIUM MANGANESE IRON COBALT NICKEL COPPER ZINC GALLIUM GERMANIUM '
      'ARSENIC SELENIUM BROMINE KRYPTON RUBIDIUM STRONTIUM YTTRIUM ZIRCONIUM NIOBIUM MOLYBDENUM TECHNETIUM RUTHENIUM RHODIUM PALLADIUM '
      'SILVER CADMIUM INDIUM TIN ANTIMONY TELLURIUM IODINE XENON CESIUM BARIUM LANTHANUM CERIUM PRASEODYMIUM NEODYMIUM PROMETHIUM '
      'SAMARIUM EUROPIUM GADOLINIUM TERBIUM DYSPROSIUM HOLMIUM ERBIUM THULIUM YTTERBIUM LUTETIUM HAFNIUM TANTALUM TUNGSTEN RHENIUM '
      'OSMIUM IRIDIUM PLATINUM GOLD MERCURY THALLIUM LEAD BISMUTH POLONIUM ASTATINE RADON FRANCIUM RADIUM ACTINIUM THORIUM '
      'PROTACTINIUM URANIUM NEPTUNIUM PLUTONIUM AMERICIUM CURIUM BERKELIUM CALIFORNIUM EINSTEINIUM FERMIUM MENDELEVIUM NOBELIUM LAWRENCIUM').split()
SY = ('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd '
      'Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac '
      'Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr').split()
assert len(EL) == 103 and len(SY) == 103 and len(set(SY)) == 103 and EL[35] == 'KRYPTON' and SY[35] == 'Kr'
# independent check of symbols 1..92 against Conway's table (case 225 support file, Wikipedia `[secondary]`)
from conway_table import load
CT = {z: s for (z, s, _) in load().values()}
assert all(CT[z] == SY[z - 1] for z in range(1, 93)), 'symbol mismatch vs Conway table'
UK = {'ALUMINUM': 'ALUMINIUM', 'CESIUM': 'CAESIUM', 'SULFUR': 'SULPHUR'}
ELUK = [UK.get(e, e) for e in EL]
KA = 'KRYPTOSABCDEFGHIJLMNQUVWXZ'
CONV = {'AZ0': lambda ch: ord(ch) - 65, 'AZ1': lambda ch: ord(ch) - 64, 'KA0': lambda ch: KA.index(ch), 'KA1': lambda ch: KA.index(ch) + 1}
seen = set()
for fn in sys.argv[1:]:
    b = open(fn, 'rb').read(); assert len(b) % 97 == 0, fn
    for i in range(0, len(b), 97): seen.add(b[i:i + 97])
nseen = len(seen); rows = []; dropped = Counter()
def add(fam, var, o, conv, vec):
    t = bytes(v % 26 for v in vec); assert len(t) == 97
    if t in seen: dropped[fam] += 1; return
    seen.add(t); rows.append((fam, var, o, conv, t))
TIERB = ('DE32', 'DE16', 'DE8', 'DEA32', 'EN32X')   # also searched behind bank / all.bin (keys251b.bin = prefix of keys251.bin)
COMPASS = {'DE32': DE32, 'DE16': DE32[0::2], 'DE8': DE32[0::4], 'DEA32': DEA32, 'EN32X': [n + 'X' for n in P32], 'DE32U': DE32U, 'FR32': FR32, 'FR16': FR32[0::2],
           'FR8': FR32[0::4], 'EN32B': EN32B, 'EN32O': EN32O, 'DE32X': [n + 'X' for n in DE32],
           'FR32X': [n + 'X' for n in FR32]}
ELEM = {'ELN': EL, 'ELNX': [e + 'X' for e in EL], 'ELNUK': ELUK, 'ELNUKX': [e + 'X' for e in ELUK], 'ELS': [s.upper() for s in SY]}
for fam, pts in list(COMPASS.items()) + list(ELEM.items()):
    comp = fam in COMPASS
    for var in ('cw', 'acw', 'rev'):
        if var == 'cw': s = ''.join(pts)
        elif var == 'acw': s = ''.join([pts[0]] + pts[:0:-1]) if comp else ''.join(pts[::-1])
        else: s = ''.join(pts)[::-1]
        L = len(s)
        for cv, f in CONV.items():
            for o in range(L): add(fam, var, o, cv, [f(s[(o + i) % L]) for i in range(97)])
q0 = [len(e) for e in EL]
for var, q in (('cw', q0), ('acw', q0[::-1])):
    for o in range(len(q)):
        for c in (0, 1): add('ELL', var, o, f'c{c}', [q[(o + i) % len(q)] + c for i in range(97)])
nb = sum(1 for r in rows if r[0] in TIERB)
assert all(r[0] in TIERB for r in rows[:nb]) and not any(r[0] in TIERB for r in rows[nb:])
open('keys251.bin', 'wb').write(b''.join(r[4] for r in rows))
open('keys251b.bin', 'wb').write(b''.join(r[4] for r in rows[:nb]))
print('tier B (bank / all.bin) windows 0 ..', nb - 1, '=', nb)
with open('keys251.tsv', 'w') as fh:
    for r in rows: fh.write(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\n')
print('earlier-list windows', nseen, '| new windows', len(rows), dict(Counter(r[0] for r in rows)), '| dropped', dict(dropped))
print('lengths', {k: len(''.join(v)) for k, v in list(COMPASS.items()) + list(ELEM.items())})
print('DE32', ' '.join(DE32[:8]), '| FR32', ' '.join(FR32[:8]), '| DEA32', ' '.join(DEA32[:8]))
