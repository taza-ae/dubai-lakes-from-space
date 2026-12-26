"""Offline calculations and figures for Taza. Python 3.9+."""
import argparse, csv, gzip, hashlib, io, json
from html import escape
from pathlib import Path
from statistics import mean, median
from collections import defaultdict
import calendar

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def save(name, text):
    path = here / name
    if args.check:
        if text.encode() != path.read_bytes():
            raise ValueError("Difference in " + name)
        print("Verified", name)
    else:
        path.write_bytes(text.encode())


def table(name, rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", stream.getvalue())
    if name == "data":
        save("records.json", json.dumps(rows, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def dot(x, y, radius, color):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def trace(points, color, width=4):
    path = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    svg.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def share(n, total):
    return round(100*n/total, 2) if total else None

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="white"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, name="chart"):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "Taza · taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    save(name + ".svg", "\n".join(svg) + "\n")

from math import sin, cos, radians, atanh, sqrt

credit = "Source: EC JRC/Google · Global Surface Water v1.5 · Landsat"
base = here / "inputs"
windows = list(csv.DictReader((base/"windows.csv").read_text().splitlines()))
tiles = list(csv.DictReader((base/"tiles.csv").read_text().splitlines()))
stream = gzip.decompress((base/"pixels.bin.gz").read_bytes())
assert len(tiles) == 36 and len(windows) == 6
# Area between parallels on the WGS84 ellipsoid, in square metres.
e2 = .0066943799901413165
def strip(lat):
    s = sin(radians(lat))
    return 6378137**2 * (1-e2) * radians(.00025) * (s/(1-e2*s*s) + atanh(s*sqrt(e2))/sqrt(e2)) / 2

sites = [w["site"] for w in windows]
shape, areas, frames = {}, {}, defaultdict(list)
pos = 0
for record in tiles:
    for w in windows:
        site = w["site"]
        west, south, east, north = (float(w[k]) for k in ("west","south","east","north"))
        width, height = round((east-west)*4000), round((north-south)*4000)
        shape[site] = (width, height)
        if site not in areas:
            areas[site] = [strip(north-r/4000)-strip(north-(r+1)/4000) for r in range(height)]
        n = width*height
        frames[site].append(stream[pos:pos+n])
        pos += n
assert len(stream) == pos and set(stream) == {0,1,2}
data, persistence, maps = [], [], {}
for site in sites:
    width, height = shape[site]
    # The candidate footprint is fixed across all 36 dates.
    candidates = [i for i, values in enumerate(zip(*frames[site])) if 2 in values]
    area = {i:areas[site][i//width] for i in candidates}
    total = sum(area.values())
    for t, frame in zip(tiles, frames[site]):
        wet = sum(area[i] for i in candidates if frame[i] == 2)
        missing = sum(area[i] for i in candidates if frame[i] == 0)
        data.append(dict(site=site, month=t["month"], footprint_ha=round(total/10000,3),
                         water_ha=round(wet/10000,3), unknown_ha=round(missing/10000,3),
                         observed_pct=share(total-missing,total), water_pct=share(wet,total),
                         upper_pct=share(wet+missing,total), water_of_seen_pct=share(wet,total-missing)))
    for period, subset in [("all",frames[site])] + [(str(2022+y),frames[site][12*y:12*y+12]) for y in range(3)]:
        counts = {i:(sum(f[i]==2 for f in subset),sum(f[i]!=0 for f in subset)) for i in candidates}
        if period == "all":
            maps[site] = counts
        for coverage in (0.5, 0.75, 0.9, 1):
            pool = [i for i, (wet, seen) in counts.items() if seen >= coverage*len(subset) and wet > 0]
            denom = sum(area[i] for i in pool)
            out = dict(site=site, period=period, coverage_min_pct=int(100*coverage),
                       qualifying_ha=round(denom/10000,3))
            for threshold in (50,75,90,100):
                amount = sum(area[i] for i in pool if counts[i][0]*100 >= threshold*counts[i][1])
                out[f"water_{threshold}_ha"] = round(amount/10000,3)
                out[f"share_{threshold}_pct"] = share(amount,denom)
            persistence.append(out)
table("data",data)
table("persistence",persistence)

base_test = {r["site"]:r for r in persistence if r["period"]=="all" and r["coverage_min_pct"]==75}
assert (base_test["Al Qudra"]["share_90_pct"],base_test["Hatta"]["share_90_pct"]) == (24.54,77.83)
tag = "DUBAI     /     MONTHLY WATER MAPS     •     2022–2024"
begin(688,tag,"How much water shows up month after month?",
      "Area with at least one water detection and 27 or more observed months, in hectares.")
for x, color, name in [(44,teal,"Water in ≥90% of observed months"),(522,"#91c2c3","Water less often")]:
    rect(x,170,22,20,color)
    text(x+33,188,name)
for j,site in enumerate(["Al Qudra","Hatta"]):
    item = base_test[site]
    y = 267+j*157
    text(44,y-18,site,27,ink,weight=700)
    text(993,y-18,f'{item["share_90_pct"]}% meet the 90% test',22,teal,"end",700)
    rect(44,y,item["qualifying_ha"]*16,48,"#91c2c3")
    rect(44,y,item["water_90_ha"]*16,48,teal)
    text(56,y+32,f'{item["water_90_ha"]:.2f} ha',21,"white",weight=700)
    text(44+item["qualifying_ha"]*16+10,y+32,f'{item["qualifying_ha"]:.3f} ha',20,ink,weight=700)
text(44,546,"Hatta has the smaller total footprint but about 10 more hectares above the 90% cutoff.",21,ink)
text(44,593,"Fixed study windows. A switch in the satellite classification can have several causes.",19,muted)
finish(688)

begin(917,tag,"Water detections across two Dubai landscapes",
      "Colour shows how often the satellite recorded water where it detected water at least once.")
for x, color, name in [(44,teal,"90–100%"),(302,"#619dc1","50 to under 90%"),(636,clay,"Under 50% of observed months")]:
    rect(x,170,21,20,color)
    text(x+30,188,name)
# Equal x and y distances on each inset represent approximately equal ground lengths.
for site,x,y,bw,bh,x0,y0,scale,bar in [
        ("Al Qudra",44,249,952,266,32,104,2.78,1000),
        ("Hatta",44,578,568,253,15,16,4.28,500)]:
    text(x,y-13,site,23,ink,weight=700)
    rect(x,y,bw,bh,"#eff4f5")
    width,_ = shape[site]
    lat = float(next(r["north"] for r in windows if r["site"]==site))
    dx = scale * cos(radians(lat))
    paths = defaultdict(list)
    for i,(wet,seen) in maps[site].items():
        assert seen >= 27
        yy,xx = divmod(i,width)
        px,py = x+(xx-x0)*dx,y+(yy-y0)*scale
        assert x<=px<=x+bw-dx and y<=py<=y+bh-scale
        color = teal if wet*10>=seen*9 else ("#619dc1" if wet*2>=seen else clay)
        paths[color].append(f"M{px:.2f} {py:.2f} h{dx+.03:.2f} v{scale+.03:.2f} h{-dx-.03:.2f} Z")
    for color, d in paths.items():
        svg.append(f'<path d="{" ".join(d)}" fill="{color}" shape-rendering="crispEdges"/>')
    rect(x+14,y+bh-19,scale*bar/27.7,4,ink)
    text(x+14,y+bh-26,"1 km" if bar==1000 else "500 m",16,ink)
text(649,624,"North is up",23,ink,weight=700)
text(649,667,"Each map enlarges the part",20)
text(649,695,"of the window with detections.",20)
text(649,752,"The scales differ. Blank areas",20)
text(649,780,"have no water detections.",20)
finish(917,"maps")

begin(688,tag,"How much of each footprint looked like water?",
      "Monthly share of the area ever classified as water. Dots mark observations, in percent.")
for x,s,c in [(44,"Al Qudra",clay),(278,"Hatta",teal)]:
    dot(x+7,180,7,c)
    text(x+26,187,s,21,c,weight=700)
for t in range(0,101,25):
    y = 550-3.25*t
    rect(106,y,890,1,pale)
    text(88,round(y)+6,f"{t}%",18,muted,"end")
for j in range(3):
    pos = 120+12*j*24.5
    text(pos,584,2022+j,21,ink,weight=700)
    text(pos+6*24.5,584,"Jul",18,muted)
    rect(pos,225,1,325,pale)
for site,color in [("Hatta",teal),("Al Qudra",clay)]:
    grp = [r for r in data if r["site"]==site]
    coords = [(120+i*24.5,550-r["water_pct"]*3.25) for i,r in enumerate(grp)]
    trace(coords,color,3)
    for pt,r in zip(coords,grp):
        dot(*pt,5,color)
        if r["observed_pct"]<90:
            dot(*pt,8,color)
            dot(*pt,5,"white")
text(44,614,"Open circles mark months with less than 90% coverage. Unknown pixels stay in the denominator.",18,muted)
finish(688,"months")
