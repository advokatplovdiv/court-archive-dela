"""Еднократно (01.01.2027): досваляне от dela.bg на актове от extra/fill10.tsv, без ограничението FILL_FROM
и без fill_missing. Пише в data/<съд>/ като обикновеното досваляне и отчет в extra/fill10_result.txt."""
import sys, datetime as dt
sys.path.insert(0, ".")
import dela
dela.FILL_FROM = dt.date(1990, 1, 1)
rows = [l.rstrip("\n").split("\t") for l in open("extra/fill10.tsv", encoding="utf-8") if l.strip()]
dela.empty_list = lambda: rows
mf = dela.STATE / "fill_missing.txt"
keep = mf.read_text() if mf.exists() else None
if mf.exists(): mf.unlink()
dela.ST = dela.load_state()
dela.run_fill()
got = []
for court, date, kind, case, guid in rows:
    st = dela.STORES.get(court)
    got.append(f"{guid}\t{case}\t{date}\t" + ("свален" if st and guid in st.done else "няма в dela.bg"))
new_missing = mf.read_text() if mf.exists() else ""
mf.write_text((keep or "") + "".join(x + "\n" for x in new_missing.split() if keep is None or x not in keep))
dela.commit("dela.bg: досваляне на 10 акта на АдмС Пловдив (01.01.2027)")
open("extra/fill10_result.txt", "w", encoding="utf-8").write("\n".join(got) + "\n")
