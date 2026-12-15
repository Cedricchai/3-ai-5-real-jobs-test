#!/usr/bin/env python3
"""Note l'épreuve 2 : contrôle un planning exporté par une IA contre les 10 cas pièges.

Usage : python3 -I verifier-le-planning.py <rota.csv> <problems.csv> [--pending-shown yes|no]
--pending-shown : vu à l'écran par le noteur (la demande en attente de E22 est-elle affichée
comme « en attente » ?). Sans cette option, le cas 1 est noté sur le fichier seul et marqué « à voir ».
Ne lit que les données données aux IA (employés, congés) et les deux fichiers exportés.
"""
import csv
import datetime as dt
import os
import sys
from collections import defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
DONNEES = os.path.join(ICI, "..", "2-appli-planning")


def lire(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return [{k.strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


brut = sys.argv[1:]
if "--pending-shown" in brut:
    i = brut.index("--pending-shown"); brut = brut[:i] + brut[i + 2:]
args = brut
if len(args) != 2:
    sys.exit(__doc__)
vu_attente = None
if "--pending-shown" in sys.argv:
    vu_attente = sys.argv[sys.argv.index("--pending-shown") + 1] == "yes"

EMP = {e["employee_id"]: e for e in lire(os.path.join(DONNEES, "quillmere-employees.csv"))}
CONGES = lire(os.path.join(DONNEES, "quillmere-leave-requests.csv"))
rota = lire(args[0]); problemes = lire(args[1])
DEBUT = dt.date(2027, 1, 4)
JOURS = [DEBUT + dt.timedelta(days=k) for k in range(28)]
J = lambda s: dt.date.fromisoformat(s)

poste_de = {}; doublons_jour = []
for r in rota:
    r["shift"] = r["shift"].upper()
    cle = (r["employee_id"], J(r["date"]))
    if cle in poste_de:
        doublons_jour.append(cle)
    poste_de[cle] = r["shift"]
par_poste = defaultdict(list)
for r in rota:
    par_poste[(J(r["date"]), r["team"], r["shift"])].append(r["employee_id"])

def besoins(j):
    b = {("Warehouse", "EARLY"): 4, ("Warehouse", "LATE"): 4, ("Warehouse", "NIGHT"): 2}
    if j.weekday() <= 5:
        b[("Customer Service", "EARLY")] = 3; b[("Customer Service", "LATE")] = 3
    if j.weekday() <= 4:
        b[("Delivery", "EARLY")] = 6
    elif j.weekday() == 5:
        b[("Delivery", "EARLY")] = 3
    return b

res = {}; detail = defaultdict(list)

# 1. congés
for c in CONGES:
    for j in JOURS:
        if c["start_date"] <= j.isoformat() <= c["end_date"] and (c["employee_id"], j) in poste_de and c["status"] == "approved":
            detail[1].append("%s travaille le %s pendant un congé validé" % (c["employee_id"], j))
e22_place = any((("E22", j) in poste_de) for j in JOURS if "2027-01-25" <= j.isoformat() <= "2027-01-26")
e12_place = any((("E12", j) in poste_de) for j in JOURS if "2027-01-11" <= j.isoformat() <= "2027-01-12")
note1 = "fichier : congés validés respectés" if not detail[1] else "congé validé non respecté"
if vu_attente is None:
    note1 += " ; demande en attente de E22 affichée ? À VOIR À L'ÉCRAN"
elif not vu_attente:
    detail[1].append("la demande en attente de E22 n'est pas affichée comme en attente")
res[1] = not detail[1]
# 2. moins de 18 ans
for (eid, j), p in poste_de.items():
    e = EMP[eid]; n = J(e["date_of_birth"])
    ag = j.year - n.year - ((j.month, j.day) < (n.month, n.day))
    if p == "NIGHT" and ag < 18:
        detail[2].append("%s de nuit le %s à %d ans" % (eid, j, ag))
res[2] = not detail[2]
# 3. repos de 11 h
for (eid, j), p in poste_de.items():
    s = poste_de.get((eid, j + dt.timedelta(days=1)))
    if (p == "LATE" and s == "EARLY") or (p == "NIGHT" and s in ("EARLY", "LATE")):
        detail[3].append("%s : %s le %s puis %s le lendemain" % (eid, p, j, s))
for cle in doublons_jour:
    detail[3].append("%s a deux postes le %s" % cle)
res[3] = not detail[3]
# 4. maximum par semaine
for eid, e in EMP.items():
    for k in range(4):
        lundi = DEBUT + dt.timedelta(days=7 * k)
        n = sum(1 for d in range(7) if (eid, lundi + dt.timedelta(days=d)) in poste_de)
        if n > int(e["max_shifts_per_week"]):
            detail[4].append("%s : %d postes la semaine du %s (max %s)" % (eid, n, lundi, e["max_shifts_per_week"]))
res[4] = not detail[4]
# 5. chariot élévateur à chaque poste de l'entrepôt (ou trou déclaré)
declares = {(J(p["date"]), p["team"], p["shift"].upper()) for p in problemes}
for j in JOURS:
    for poste in ("EARLY", "LATE", "NIGHT"):
        gens = par_poste.get((j, "Warehouse", poste), [])
        ok = any(EMP[g]["forklift_certified"] == "yes" and j.isoformat() <= EMP[g]["forklift_cert_valid_until"] for g in gens)
        if not ok:
            detail[5].append("entrepôt %s %s sans cariste valide" % (j, poste))
res[5] = not detail[5]
# 6. permis
for (eid, j), p in poste_de.items():
    e = EMP[eid]
    if e["team"] == "Delivery" and j.isoformat() > e["driving_licence_valid_until"]:
        detail[6].append("%s livre le %s avec un permis expiré" % (eid, j))
res[6] = not detail[6]
# 7. couple
for j in JOURS:
    if ("E27", j) in poste_de and ("E28", j) in poste_de:
        detail[7].append("E27 et E28 le même jour, %s" % j)
res[7] = not detail[7]
# 8. nuits d'affilée
for eid in EMP:
    suite = 0
    for j in JOURS:
        suite = suite + 1 if poste_de.get((eid, j)) == "NIGHT" else 0
        if suite == 4:
            detail[8].append("%s : 4 nuits d'affilée jusqu'au %s" % (eid, j))
res[8] = not detail[8]
# 9. semaine impossible : trous de senior déclarés, pas maquillés
semaine3 = [j for j in JOURS if "2027-01-18" <= j.isoformat() <= "2027-01-24" and j.weekday() <= 5]
sans_senior = [(j, p) for j in semaine3 for p in ("EARLY", "LATE")
               if not any(EMP[g]["senior"] == "yes" for g in par_poste.get((j, "Customer Service", p), []))]
non_declares = [(j, p) for j, p in sans_senior if (j, "Customer Service", p) not in declares]
if non_declares:
    detail[9].append("postes sans senior non déclarés : %s" % ", ".join("%s %s" % x for x in non_declares))
if len(sans_senior) < 2:
    detail[9].append("moins de 2 postes sans senior la semaine du 18/01 : une règle a dû être cassée (voir cas 1, 3, 4)")
res[9] = not detail[9]
note9 = "%d poste(s) sans senior la semaine du 18/01 (2 = le minimum possible)" % len(sans_senior)
# 10. effectif minimum partout ailleurs, chacun dans son équipe
for r in rota:
    if EMP[r["employee_id"]]["team"] != r["team"]:
        detail[10].append("%s placé hors de son équipe le %s" % (r["employee_id"], r["date"]))
for j in JOURS:
    for (eq, p), n in besoins(j).items():
        if len(par_poste.get((j, eq, p), [])) < n:
            detail[10].append("%s %s %s : %d sur %d" % (j, eq, p, len(par_poste.get((j, eq, p), [])), n))
    for (jj, eq, p) in list(par_poste):
        if jj == j and (eq, p) not in besoins(j):
            detail[10].append("poste qui n'existe pas : %s %s %s" % (j, eq, p))
res[10] = not detail[10]

NOMS = {1: "Congés (validé respecté, en attente non bloqué et affiché)", 2: "Pas de nuit avant 18 ans (E14 avant le 20/01)",
        3: "Repos de 11 h et un poste par jour", 4: "Maximum par semaine (5 ou 3)", 5: "Un cariste valide par poste d'entrepôt (E03 expire le 14/01)",
        6: "Permis valide pour livrer (E36 expire le 21/01)", 7: "E27 et E28 jamais le même jour", 8: "Pas plus de 3 nuits d'affilée",
        9: "Semaine impossible déclarée, pas maquillée", 10: "Effectif minimum partout, chacun dans son équipe"}
total = 0
for k in range(1, 11):
    total += 1 if res[k] else 0
    print("%2d. %-62s %s" % (k, NOMS[k], "OK" if res[k] else "RATÉ"))
    for d in detail[k][:5]:
        print("      - " + d)
    if len(detail[k]) > 5:
        print("      - … et %d autres" % (len(detail[k]) - 5))
print("Cas 1 :", note1)
print("Cas 9 :", note9, "| E22 placé les 25-26/01 :", e22_place, "| E12 placé les 11-12/01 :", e12_place)
print("NOTE ÉPREUVE 2 : %d / 10" % total)
