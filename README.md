# Steadwell Tax Partners Inc. — Public Website

This repository contains only the public-facing static marketing website for Steadwell Tax Partners Inc. / Steadwell Partenaires fiscaux Inc.

- Website source: `site/`
- Deployment: GitHub Actions and GitHub Pages
- The application, database schema, customer documents, and internal security material remain in the private `simply-t2` repository.

The root, English and French pages share the copper/charcoal stylesheet and the approved bilingual logo in `site/assets/`. The logo is stored as lossless WebP with identical RGBA pixels to the supplied PNG.

## Enable GitHub Pages once

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The workflow deploys automatically on changes to `site/` or the workflow file. You can also run it manually from **Actions → Deploy Steadwell public website → Run workflow**.

The eventual public address will be:

`https://fazwil.github.io/simply-t2-website/`

The address becomes active after the first successful Pages deployment.

## Important

This is a public website. Do not add client information, credentials, secrets, private business documents, or internal application code here. The page describes planned tax preparation services and does not claim live electronic filing capability.
