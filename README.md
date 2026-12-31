# Steadwell Tax Partners Inc. — Public Website

This repository contains only the public-facing static marketing website for Steadwell Tax Partners Inc. / Steadwell Partenaires fiscaux Inc.

- Website source: `site/`
- Deployment: GitHub Actions and GitHub Pages
- The application, database schema, customer documents, and internal security material remain in the separate private application repository.

The root, English and French pages share the copper/charcoal stylesheet and the approved bilingual logo in `site/assets/`. The logo is stored as lossless WebP with identical RGBA pixels to the supplied PNG.

## Enable GitHub Pages once

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The workflow deploys automatically on changes to `site/` or the workflow file. You can also run it manually from **Actions → Deploy Steadwell public website → Run workflow**.

Use the live address reported under **Settings → Pages** after deployment. Canonical and alternate-language URLs are rendered from the verified GitHub Pages base URL during deployment, so the source works across a repository rename or custom domain. The public customer and administrator sign-in buttons are disabled until a protected production cutover is approved. Authorized synthetic testers use their separately provided access; private qualification endpoints must not be published here.

## Important

This is a public website. Do not add client information, credentials, secrets, private business documents, or internal application code here. The page describes planned tax preparation services and does not claim live electronic filing capability.
