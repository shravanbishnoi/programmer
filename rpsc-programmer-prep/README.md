# RPSC Programmer prep

A static study site for the RPSC Programmer exam: syllabus map, notes for 53 topics,
1,905 MCQs, PYQ-style 100-question sets, timed mocks with OMR option E, full forms and a study plan.

No server code, no database, no build step needed to host it.

## Host it on GitHub Pages (free)
1. Create a new repository on GitHub (it can be public or private with Pages enabled on your plan).
2. Upload everything in this folder (keep the folder structure: `index.html`, `data/`, `lib/`, `.nojekyll`).
3. Repository → Settings → Pages → Source: "Deploy from a branch" → Branch: `main`, folder `/ (root)` → Save.
4. After a minute the site is live at `https://<your-username>.github.io/<repo-name>/`.
   Open that link on the phone and use "Add to Home screen" for an app-like icon.

Netlify / Vercel / Cloudflare Pages also work: drag and drop this folder.

## Open it locally
Double-clicking `index.html` will NOT work (browsers block loading `data/content.json` from `file://`).
Run a tiny local server instead:

    cd rpsc-programmer-prep
    python3 -m http.server 8000

then open http://localhost:8000

## Where progress is saved
In the browser's localStorage on each device. Clearing browser data or switching phones starts fresh.

## Editing content
Notes and questions live in `source/content/*.py`. After editing, rebuild the data file:

    cd source
    python3 build.py      # writes ../data/content.json

Then upload the new `data/content.json`. Keep the order of existing questions the same
(only append new ones) so saved progress keeps pointing at the right questions.
