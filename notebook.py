import csv, gzip
with open("inputs/windows.csv") as f:
    windows = list(csv.DictReader(f))
with gzip.open("inputs/pixels.bin.gz", "rb") as f:
    by_site = {r["site"]: [] for r in windows}
    for month in range(36):
        for r in windows:
            cols = round((float(r["east"])-float(r["west"]))*4000)
            rows = round((float(r["north"])-float(r["south"]))*4000)
            by_site[r["site"]].append(f.read(rows*cols))
    assert not f.read(1)
# Independent check by pixel count. The published area share also reflects latitude.
for name in ["Al Qudra","Hatta"]:
    qualifying = [p for p in zip(*by_site[name]) if 2 in p and p.count(0)<=9]
    often = sum(10*p.count(2) >= 9*(36-p.count(0)) for p in qualifying)
    print(name, often, "of", len(qualifying), f"{often/len(qualifying):.2%}")
    expected = {"Al Qudra": 24.54, "Hatta": 77.83}
    assert abs(100*often/len(qualifying) - expected[name]) < .05
