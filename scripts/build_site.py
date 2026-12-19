"""把 issues/issue-N.md（模術師週刊專欄）、posts/*.md（一般網誌文章）和 images/ 轉成 Hexo 的文章，放進 site/source/。"""
import pathlib, re, shutil, sys

repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
src = repo / "site" / "source"
posts = src / "_posts"
shutil.rmtree(posts, ignore_errors=True)
posts.mkdir(parents=True)
shutil.rmtree(src / "images", ignore_errors=True)
shutil.copytree(repo / "images", src / "images")
root = "/"

for f in sorted(repo.glob("issues/issue-*.md")):
    n = int(re.search(r"issue-(\d+)", f.name).group(1))
    text = f.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0].lstrip("# ").strip()
    m = re.search(r"（(\d{4}-\d{2}-\d{2})）", text)
    date = m.group(1) if m else "2026-01-01"
    body = "\n".join(lines[1:]).lstrip("\n")
    body = body.replace("](../images/", "](/images/")
    cover = f"/images/issue-{n}.jpg"
    has_cover = (repo / "images" / f"issue-{n}.jpg").exists()
    fm = ["---", f'title: "{title}"', f"date: {date} 06:00:00", f"abbrlink: issue-{n}", "categories: [模術師週刊]"]
    if has_cover:
        fm += [f"index_img: {cover}", f"banner_img: {cover}"]
    fm += ["---", ""]
    (posts / f"issue-{n}.md").write_text("\n".join(fm) + body + "\n", encoding="utf-8")
    print("built", f.name, date)

# 一般網誌文章：posts/*.md 自己寫 front matter（title、date，可加 categories、tags），原樣複製
for f in sorted(repo.glob("posts/*.md")):
    text = f.read_text(encoding="utf-8").replace("](../images/", "](/images/")
    (posts / f.name).write_text(text, encoding="utf-8")
    print("built", f.name)
