# Simply T2 — Public Website

This repository contains only the public-facing static marketing website for Simply T2.

- Website source: `site/`
- Deployment: GitHub Actions and GitHub Pages
- The application, database schema, customer documents, and internal security material remain in the private `simply-t2` repository.

## Enable GitHub Pages once

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The workflow deploys automatically on changes to `site/` or the workflow file. You can also run it manually from **Actions → Deploy Simply T2 public website → Run workflow**.

The eventual public address will be:

`https://fazwil.github.io/simply-t2-website/`

The address becomes active after the first successful Pages deployment.

## Important

This is a public website. Do not add client information, credentials, secrets, private business documents, or internal application code here. The page describes planned tax preparation services and does not claim live electronic filing capability.
