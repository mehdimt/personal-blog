from pathlib import Path
import shutil
import html
import re
import markdown
import yaml

src = Path("src")
out = Path("dist")
out.mkdir(exist_ok=True)
shutil.copytree(src, out, dirs_exist_ok=True)
articles = []
for path in sorted((src / "blog").glob("*.md")):
    parts = path.read_text(encoding="utf-8").split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"Missing front matter: {path}")
    meta = yaml.safe_load(parts[1])
    title = html.escape(str(meta["title"]))
    slug = path.stem
    folder = out / "blog" / slug
    folder.mkdir(parents=True, exist_ok=True)
    body = markdown.markdown(parts[2])
    (folder / "index.html").write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="../../style.css"><body><a class="skip-link" href="#content">Skip to content</a><main id="content" class="container flow"><nav><a href="../../index.html">Home</a> · <a href="../../blog.html">Articles</a></nav><article class="main-article flow"><h1>{title}</h1>{body}</article><footer>Original educational content: Kevin Powell.</footer></main></body></html>', encoding="utf-8")
    articles.append(f'<li><a href="blog/{slug}/">{title}</a></li>')
assert articles, "No Markdown articles found"
(out / "blog.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Articles</title><link rel="stylesheet" href="style.css"><main class="container flow"><a href="index.html">Home</a><h1>Articles</h1><ul>' + "".join(articles) + '</ul></main></html>', encoding="utf-8")
home = out / "index.html"
home.write_text(home.read_text().replace('href="/blog/', 'href="blog/'), encoding="utf-8")
print(f"Generated {len(articles)} articles")
