"""Download the public Service Plus media listed in sp-asset-sources.json."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.request import Request, urlopen
from time import sleep
import json, re

root = Path(__file__).resolve().parent
sources = json.loads((root / 'sp-asset-sources.json').read_text())

def download(item):
    url, name = item
    if not re.fullmatch(r'sp-a-[0-9a-f]+\.(?:jpg|jpeg|png|gif|webp|svg|pdf)', name):
        raise ValueError('Invalid asset name')
    dest = root / name
    if dest.exists() and dest.stat().st_size:
        return
    for attempt in range(4):
        try:
            req = Request(url, headers={'User-Agent': 'ServicePlusSiteMigration/1.0'})
            with urlopen(req, timeout=60) as response:
                data = response.read()
                if not data or 'text/html' in response.headers.get('Content-Type', ''):
                    raise ValueError('Empty or HTML response')
            dest.write_bytes(data)
            return
        except Exception:
            if attempt == 3:
                raise
            sleep(2 ** attempt)

failures = []
with ThreadPoolExecutor(max_workers=8) as pool:
    jobs = {pool.submit(download, item): item[1] for item in sources.items()}
    for job in as_completed(jobs):
        try:
            job.result()
        except Exception as error:
            failures.append((jobs[job], str(error)))
if failures:
    raise SystemExit(f'Failed assets: {failures}')
print(f'Available media: {len(sources)}')
