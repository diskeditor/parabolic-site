# parabolicny.com

The website is in `docs/` (served by GitHub Pages from main). Don't edit `docs/` by hand: change `build.py`, `tools/` or `capture/pages.json`, then run `python3 build.py`.

- `build.py`: page text, team, room specs
- `tools/style.css`, `tools/site.js`: look and menu
- `tools/titles.txt`: poster titles (file name = title)
- `images-original/`: pictures from the old site, plus `face-NAME-drawing.png` and `face-NAME-photo.png` for the Team page
- `tools/faces/NAME.json`: lines up a person's drawing with their photo; adding one turns on the morph for that person
- `capture/`: old Squarespace content, captured 2026-12-26; `pages.json` also sets the poster lists

Domain: `docs/CNAME` holds www.parabolicny.com. DNS is at GoDaddy (www -> diskeditor.github.io; root -> GitHub Pages addresses).
