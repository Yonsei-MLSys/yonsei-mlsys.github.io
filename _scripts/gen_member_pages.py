"""Create members/<id>.md for every entry in _data/members.yml (and delete stale ones).

Run from the repo root:  python3 _scripts/gen_member_pages.py
GitHub Pages can't run generator plugins, so member pages are committed as small stub files.
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
text = (root / "_data/members.yml").read_text()
blocks = re.split(r"^- (?=id:)", text, flags=re.M)[1:]
members = {}
for b in blocks:
    mid = re.search(r"^id:\s*(\S+)", b, re.M).group(1)
    name = re.search(r"^\s*name:\s*(.+)$", b, re.M) or re.search(r"^\s*name_ko:\s*(.+)$", b, re.M)
    members[mid] = name.group(1).strip()
ids = list(members)
out = root / "members"
out.mkdir(exist_ok=True)
for f in out.glob("*.md"):
    if f.stem not in ids:
        f.unlink()
for i in ids:
    (out / f"{i}.md").write_text(
        f"---\nlayout: member\ntitle: \"{members[i]}\"\nmember: {i}\npermalink: /members/{i}/\n---\n"
    )
print(f"{len(ids)} member pages")
