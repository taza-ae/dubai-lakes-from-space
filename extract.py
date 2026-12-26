"""Optional initial crop. Requires rasterio and NumPy. Files are cached by month."""
import argparse, csv, gzip, hashlib, io
from pathlib import Path
from urllib.request import urlopen
import rasterio
from rasterio.windows import Window

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('cache', type=Path, help='Directory for JRC raster tiles')
args = parser.parse_args()
args.cache.mkdir(parents=True, exist_ok=True)
folder = here / 'inputs'
bounds = [
    ('Al Qudra',55.310,24.800,55.420,24.880),
    ('Hatta',56.102,24.770,56.127,24.790),
    ('Creek',55.300,25.160,55.360,25.210),
    ('Meydan',55.270,25.130,55.320,25.170),
    ('Downtown',55.270,25.187,55.284,25.200),
    ('Jumeirah Islands',55.155,25.040,55.180,25.063)
]
sources = io.StringIO()
writer = csv.writer(sources, lineterminator='\n')
writer.writerow(['month', 'url', 'sha256'])
with (folder / 'windows.csv').open('w', encoding='utf-8') as file:
    w = csv.writer(file, lineterminator='\n')
    w.writerow(['site','west','south','east','north'])
    w.writerows(bounds)
with (folder / 'pixels.bin.gz').open('wb') as dest, gzip.GzipFile(filename='', fileobj=dest, mode='wb', mtime=0) as gz:
    for y in range(2022,2025):
        for m in range(1,13):
            ym = f"{y}_{m:02d}"
            path = args.cache / f"wat{y}{m:02d}.tif"
            url = f"https://s3.waw4-1.cloudferro.com/swift/v1/global-surface-water/download2024/monthlyhistory/VER1-5/{y}/{ym}/monthlyhistory_50E_30N_v1_5_{ym}.tif"
            if not path.exists():
                with urlopen(url, timeout=120) as resp:
                    path.write_bytes(resp.read())
            writer.writerow([ym.replace('_','-'), url, hashlib.sha256(path.read_bytes()).hexdigest()])
            with rasterio.open(path) as f:
                assert f.crs.to_epsg() == 4326 and f.shape == (40000,40000)
                assert max(abs(a-b) for a,b in zip(f.transform,(.00025,0,50,0,-.00025,30))) < 1e-9
                for site, west, south, east, north in bounds:
                    win = Window(round((west-50)*4000), round((30-north)*4000), round((east-west)*4000), round((north-south)*4000))
                    pixels = f.read(1, window=win)
                    assert pixels.max() <= 2 and pixels.dtype.name == 'uint8'
                    gz.write(pixels.tobytes())
(folder / 'tiles.csv').write_text(sources.getvalue(), encoding='utf-8')
