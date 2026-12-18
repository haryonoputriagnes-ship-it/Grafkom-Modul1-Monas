import urllib.request, os, json, urllib.parse

os.makedirs("foto_monas", exist_ok=True)
cats = ["Category:National_Monument_(Indonesia)", "Category:Monas", "Category:Monumen_Nasional"]
found = {}
for cat in cats:
    api = ("https://commons.wikimedia.org/w/api.php?action=query"
           f"&generator=categorymembers&gcmtitle={urllib.parse.quote(cat)}"
           "&gcmtype=file&gcmlimit=50&prop=imageinfo"
           "&iiprop=url|size&iiurlwidth=800&format=json")
    req = urllib.request.Request(api, headers={"User-Agent": "Modul1-Tugas/1.0 (contact: you@example.com)"})
    try:
        data = json.loads(urllib.request.urlopen(req, timeout=30).read())
    except Exception as e:
        print("gagal query", cat, e)
        continue
    pages = data.get("query", {}).get("pages", {})
    print(cat, "->", len(pages), "file")
    for p in pages.values():
        ii = p.get("imageinfo", [{}])[0]
        url = ii.get("thumburl") or ii.get("url")
        if url:
            found[p.get("title", url)] = url

print("total kandidat:", len(found))
n = 0
for title, url in found.items():
    path = url.split("?")[0].lower()
    if not path.endswith((".jpg", ".jpeg", ".png")):
        continue
    n += 1
    out = f"foto_monas/{n:02d}.jpg"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Modul1-Tugas/1.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(out, "wb") as f:
            f.write(r.read())
        print("unduh", out, title)
    except Exception as e:
        print("gagal unduh", url, e)
        n -= 1
    if n >= 16:
        break
print("selesai:", n, "foto")