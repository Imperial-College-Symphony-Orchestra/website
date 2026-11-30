"""
Add a version tag to the stylesheet and script links in every page, e.g. /css/style.css?v=3f9a1c2e.

GitHub Pages lets browsers keep css/js files for 10 minutes. Without a version tag, a visitor who came
shortly before a deploy can get the new HTML with the old CSS, and the page looks broken until the
cache runs out. The tag is taken from the file's contents, so it only changes when the file changes,
and browsers fetch the new file straight away.

Run from the site folder after changing css/style.css or js/main.js, before committing:
    python scripts/version_assets.py
Safe to run any time; pages are only rewritten if a tag actually changes.
"""
import hashlib
import os
import re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index', 'about', 'concerts', 'gallery', 'join', 'committee', 'contact', 'support']
FILES = ['/css/style.css', '/js/main.js']


def tag(path):
    with open(os.path.join(SITE, path.lstrip('/')), 'rb') as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def main():
    tags = {p: tag(p) for p in FILES}
    for page in PAGES:
        path = os.path.join(SITE, page + '.html')
        with open(path, encoding='utf-8', newline='') as f:
            html = f.read()
        new = html
        for asset, v in tags.items():
            new = re.sub(r'(["\'])' + re.escape(asset) + r'(\?v=[0-9a-f]*)?\1', rf'\g<1>{asset}?v={v}\g<1>', new)
        if new != html:
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(new)
            print(f'updated {page}.html')
    for asset, v in tags.items():
        print(f'{asset}?v={v}')


if __name__ == '__main__':
    main()
