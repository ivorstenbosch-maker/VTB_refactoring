"""VTB-publicatiewiring: leesprojectie van voorlopige logische bron en scenariotoetsing.

Geen modelsemantiek in de generator; de generieke AGM-viewer leest ongewijzigd
de expliciete Markdown-leesindex. Gebruik --check voor reproduceerbaarheid.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "ontwerp/logisch-ontwerp.yaml"
READ = "publicatie/logisch-ontwerp-leesweergave.md"
SCENARIOS = "toetsing/scenariobeproeving.md"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
model = json.loads(MODEL.read_text(encoding="utf-8"))
def save(path, text):
    target = ROOT / path
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != text:
            raise SystemExit("Verouderd: " + path)
    else:
        target.write_text(text, encoding="utf-8")
def ref(path, line, end=None, col=None):
    r = dict(pad="../"+path, van=line)
    if end is not None and end != line: r["tot"] = end
    if col is not None: r["kolom"] = col
    return r
def category(id_, name, records):
    return dict(id=id_, naam=name, records=records)
def record(id_, name, text, *, status=None, details=None):
    r = dict(id=id_, naam=name, tekst=text)
    if status: r["status"] = status
    if details: r["details"] = details
    return r

objects = {x["id"]: x for x in model["objecttypen"]}
externals = {x["id"]: x for x in model["externe_referenties"]}
nodes = objects | externals
names = {k: v["naam"] for k, v in nodes.items()}
dtypes = {x["id"] for x in model["datatypes"]} | {"Boolean"}
assert len(nodes) == len(model["objecttypen"]) + len(model["externe_referenties"])
assert len(set(names.values())) == len(names)
sc_lines = (ROOT / SCENARIOS).read_text(encoding="utf-8").splitlines()
questions = {}
scenario_records = []
for i,line in enumerate(sc_lines,1):
    if (m := re.match(r"### (SC-VTB-\d+) — (.+)", line)):
        block = sc_lines[i:i+4]
        assert len(block) == 4 and [b.split(":")[0] for b in block[1:]] == ["**Toets", "**Bevinding", "**Gevolg"]
        scenario_records.append(record(m[1],m[2],ref(SCENARIOS,i+1),status="Analytisch beproefd — beoordeling open",
            details={"Toets":ref(SCENARIOS,i+2),"Bevinding":ref(SCENARIOS,i+3),"Gevolg":ref(SCENARIOS,i+4)}))
    if (m := re.match(r"\| (Q-VTB-\d+) \| (.+?) \|",line)):
        questions[m[1]] = record(m[1],m[2],ref(SCENARIOS,i,col=2),status="Beoordeelde richting; uitwerking open",
            details={"Oorspronkelijk voorstel":ref(SCENARIOS,i,col=3),"Gevolg":ref(SCENARIOS,i,col=4),"Prioriteit":ref(SCENARIOS,i,col=5),"Beoordeling":ref(SCENARIOS,i,col=6)})
assert len(scenario_records)==6 and len(questions)==11

ids=set()
known_refs=set()
for source in ["kennisbasis.md","behoeften.md","registratiearchitectuur.md","conceptueel-ontwerp.md","afwijkingen-en-voorstellen.md"]:
    known_refs.update(re.findall(r"\b(?:AD-VTB-\d+|AP-VTB-\d+|B-VTB-\d+|BR-V-\d+|AV-\d+)\b",(ROOT/source).read_text(encoding="utf-8")))
def verify(entry):
    assert entry["id"] not in ids, entry["id"]
    ids.add(entry["id"])
    assert set(entry.get("vragen", [])) <= questions.keys(), entry
    assert all(r in known_refs or (r.startswith("conceptueel-ontwerp.md#") and (ROOT/r.split("#")[0]).exists()) for r in entry.get("bronnen",[])),entry
for kind in ("objecttypen","externe_referenties","relaties","operaties","datatypes"):
    for entry in model[kind]:
        verify(entry)
        for attr in entry.get("attributen",[]):
            assert attr["datatype"] in dtypes
            assert set(attr["vragen"]) <= questions.keys()
            assert set(attr["bronnen"]) <= known_refs
for r in model["relaties"]:
    assert r["bronobject"] in objects and r["doelobject"] in nodes
    for card in ("kardinaliteit_bron","kardinaliteit_doel"):
        assert r[card] is None or re.fullmatch(r"\d+(?:\.\.(?:\d+|\*))?",r[card])
for op in model["operaties"]:
    assert op["objecttype"] in objects

lines=["# VTB — logische ontwerpweergave","",
       "Afgeleide, reproduceerbare leesweergave; geen tweede gezaghebbend ontwerp. Zie [logische ontwerpbron](../ontwerp/logisch-ontwerp.yaml).",
       "Status: "+model["status"]+".",
       "Bronbestand SHA-256: "+hashlib.sha256(MODEL.read_bytes()).hexdigest()+".",
       "Bekende kardinaliteiten worden expliciet getoond. Niet ingevulde waarden zijn open; geen automatische default of technische opslagkeuze.",
       "De bestaande conceptuele definities en normen blijven leidend. De modelrepresentaties, attributen en operaties zijn voorstellen ter beoordeling.",""]
def add(text):
    lines.append(text)
    return ref(READ,len(lines))
def heading(name):
    lines.extend(["","## "+name])
def descriptions(obj):
    return " · ".join(obj.get("bronnen",[])) or "Zie de aangewezen bron."
def open_questions(obj):
    return " · ".join(obj.get("vragen",[])) or "Geen gerichte bijkomende besluitvraag in deze uitwerking."
def item(x, name, summary, details, status="Voorlopig logisch ontwerp"):
    lines.extend(["","### "+x["id"]+" — "+name])
    t=add(summary)
    d={k:add(str(v)) for k,v in details.items()}
    if x.get("bronnen"): d["Herkomst"]=add(descriptions(x))
    if x.get("vragen"): d["Beoordeelde vragen en open uitwerking"]=add(open_questions(x))
    d["Gezaghebbende bron"]=add("ontwerp/logisch-ontwerp.yaml · "+x["id"])
    return record(x["id"],name,t,status=status,details=d)

heading("Objecttypen")
object_records=[]
for x in objects.values():
    rows=[]
    for a in x["attributen"]:
        rows.append(f'{a["naam"]} — {a["datatype"]}; kardinaliteit {a["kardinaliteit"] or "open"}; {a["betekenis"]} {a["status"]}.')
    object_records.append(item(x,x["naam"],x["representatie"],{
        "Conceptuele verwijzing":x["concept"],"Classificatie":x["classificatie"],
        "Authentieke bron":x["authentieke_bron"],"Hoofdobject":x["hoofdobject"],
        "Abstractie":x["abstractie"],"Attributen":"  ·  ".join(rows) or "Nog geen attributen gespecificeerd.",
        "Open invulling":x["inhoud_open"]}))
heading("Relaties en externe referenties")
rel_records=[]
for r in model["relaties"]:
    rel_records.append(item(r,names[r["bronobject"]]+" — "+r["naam"],r["betekenis"],{
        "Bronobject":names[r["bronobject"]],"Doelobject":names[r["doelobject"]],
        "Relatiesoort":r["soort"],"Kardinaliteit aan doelzijde":r["kardinaliteit_doel"] or "Open",
        "Kardinaliteit aan bronzijde":r["kardinaliteit_bron"] or "Open",
        "Bronlocatie":"Extern" if r["doelobject"] in externals else "Intern"}))
for x in externals.values():
    rel_records.append(item(x,"Externe referentie — "+x["naam"],"Het object wordt niet lokaal door VTB als authentiek object beheerd.",{"Aangewezen bron":x["authentieke_bron"],"Bronverwijzing":x["bron"]},status="Aangewezen bron; contract niet gevalideerd"))
heading("Logische operaties")
op_records=[]
for x in model["operaties"]:
    op_records.append(item(x,x["naam"],x["resultaat"],{"Objecttype":names[x["objecttype"]],"Invoer":x["invoer"],"Voorwaarden":x["voorwaarden"],"Gegevensbewerking":x["bewerking"]}))
heading("Datatypes en ontwerpstandaard")
spec_records=[]
for x in model["datatypes"]:
    spec_records.append(item(x,x["naam"],"De waarden zijn ontleend aan de huidige functionele levenscyclus.",{"Datatype":x["soort"],"Waarden":"; ".join(x["waarden"])},status=x["status"]))
q=model["architectuurkwalificaties"]
profile={"id":"PROFIEL-VTB"}
spec_records.append(item(profile,"Toepassing ontwerpstandaard",q["beoordelingsstatus"],{
    "Versie":model["bronbasis"]["ontwerpstandaard_versie"],
    "Normtoets":" · ".join(f'{r["norm"]}: {r["bevinding"]}' for r in q["normtoets"]),
    "Patroonkandidaten":" · ".join(f'{r["id"]}: {r["vraag"]}' for r in q["patroonkandidaten"]),
    **{f"Open — {n}":v for n,v in q["open_profieleigenschappen"].items()}}))

# Exact same explicit edges, cardinalities and attributes in every view.
def diagram(selected, rels):
    selected=set(selected)
    safe={k:k.replace("-","_") for k in nodes}
    d=["classDiagram","direction LR"]
    for k in nodes:
        if k not in selected: continue
        d.append(f'class {safe[k]}["{names[k]}"]')
        if k in externals: d.append(f'<<extern>> {safe[k]}')
        for a in nodes[k].get("attributen",[]):
            card=f' [{a["kardinaliteit"]}]' if a["kardinaliteit"] else " [open]"
            d.append(f'{safe[k]} : {a["naam"]} : {a["datatype"]}{card}')
    for r in rels:
        a,b=r["bronobject"],r["doelobject"]
        left=f' "{r["kardinaliteit_bron"]}"' if r["kardinaliteit_bron"] else ""
        right=f' "{r["kardinaliteit_doel"]}"' if r["kardinaliteit_doel"] else ""
        d.append(f'{safe[a]}{left} -->{right} {safe[b]} : {r["naam"]}')
    return "\n".join(d)+"\n"

diagrams=[]
def add_diagram(id_,title,selected,rels,filename):
    code=diagram(selected,rels)
    save("ontwerp/"+filename,code)
    lines.extend(["","## "+title,"","```mermaid"])
    start=len(lines)+1
    lines.extend(code.rstrip().splitlines())
    end=len(lines);lines.append("```")
    diagrams.append(dict(id=id_,titel=title,perspectief="logisch",registraties=["VTB"],bron=ref(READ,start,end)))
add_diagram("vtb-logisch","VTB — voorlopig logisch overzicht",nodes,model["relaties"],"logisch-ontwerp.mmd")
for oid,slug in [("OT-V","verzoek"),("OT-T","taak"),("OT-B","bericht")]:
    rels=[r for r in model["relaties"] if oid in (r["bronobject"],r["doelobject"]) or (oid=="OT-T" and r["bronobject"]=="OT-TS")]
    selected={oid}|{r[k] for r in rels for k in ("bronobject","doelobject")}
    add_diagram("vtb-logisch-"+slug,"Logisch — "+names[oid],selected,rels,"logisch-"+slug+".mmd")
save(READ,"\n".join(lines)+"\n")

idx=json.loads((ROOT/"publicatie/leesindex.json").read_text())
gen_ids={"scenario-toetsing","objecttypen","logische-relaties","logische-operaties","logische-uitwerking"}
idx["categorieen"]=[c for c in idx["categorieen"] if c["id"] not in gen_ids]
open_cat=next(c for c in idx["categorieen"] if c["id"]=="open-vragen")
open_cat["records"]=[r for r in open_cat["records"] if r["id"]!="scenario-beproeving" and not r["id"].startswith("Q-VTB-")]+list(questions.values())
idx["categorieen"] += [
    category("scenario-toetsing","Scenariobeproeving",scenario_records),
    category("objecttypen","Logische objecttypen",object_records),
    category("logische-relaties","Relaties en externe referenties",rel_records),
    category("logische-operaties","Logische operaties",op_records),
    category("logische-uitwerking","Datatypes en ontwerpstandaard",spec_records),
]
idx["diagrammen"]=[d for d in idx["diagrammen"] if not d["id"].startswith("vtb-logisch")]+diagrams
save("publicatie/leesindex.json",json.dumps(idx,ensure_ascii=False,indent=2)+"\n")
print(f"Gecontroleerd: {len(objects)} objecttypen, {len(model['relaties'])} relaties, {len(model['operaties'])} operaties; {len(scenario_records)} scenario's en {len(questions)} besluitvragen.")
