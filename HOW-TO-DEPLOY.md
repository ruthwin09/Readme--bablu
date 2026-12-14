# BABLU deployment and profile integration

## What is published
- `README.md` — professional project showcase with verified repository links.
- `assets/bablu.svg` — original BABLU mascot art suitable for GitHub Markdown.
- `viewer/index.html` — actual interactive procedural 3D pug rendered with Three.js; drag to rotate, zoom, pause and reset.
- `scripts/update.py` — retrieves real GitHub contribution totals and a language breakdown.
- `.github/workflows/bablu.yml` — scheduled daily updates at 03:23 UTC, plus manual triggers.
- `assets/stats.svg` and `assets/stats.json` — deliberately marked pending until a real successful data refresh.

## Enable the 3D viewer
1. Open this repository's **Settings → Pages**.
2. Under **Build and deployment**, select **Deploy from a branch**.
3. Select branch **main** and folder **/(root)**, then save.
4. Once deployed, browse to https://ruthwin09.github.io/Readme--bablu/viewer/.

This viewer is procedural Three.js geometry. A separate downloadable `.glb` prototype may be incorporated later; the repository does not yet contain that binary model.

## Enable BABLU's live stats
1. Go to **Actions → Update BABLU evolution → Run workflow**.
2. In **Settings → Actions → General → Workflow permissions**, select **Read and write permissions** if GitHub restricts workflow pushes.
3. The action queries the GitHub GraphQL API using `GITHUB_TOKEN` and commits verified values to the stats card.
4. If GraphQL returns authorization errors, configure a fine-grained or classic PAT with access to public profile contribution information as repository secret `BABLU_STATS_TOKEN`. Do **not** commit tokens in source.
5. Until the first successful run, the card says **Awaiting first GitHub stats refresh**, not a fictional count.

## Make this show on your personal GitHub profile
GitHub automatically displays the root README of the special repository **ruthwin09/ruthwin09**, *not* the root README from this repository. Either copy the finished README into the profile repository and adjust relative paths to absolute `https://raw.githubusercontent.com/ruthwin09/Readme--bablu/main/assets/...` URLs, or link to BABLU from your current profile README.

Recommended insertion into your existing profile README:

```md
[![Meet BABLU](https://raw.githubusercontent.com/ruthwin09/Readme--bablu/main/assets/bablu.svg)](https://ruthwin09.github.io/Readme--bablu/viewer/)
```

This repository's README is not automatically your GitHub profile landing page.

## Security and accuracy
Some repositories are in prototype or pre-alpha stages; their descriptions reflect their own README files. Annual contributions and language proportions are requested from GitHub rather than hard-coded. GitHub READMEs cannot execute custom 3D scripts; use GitHub Pages for the interactive model.
