import tempfile
import unittest
from pathlib import Path
from render_pages import render, normalized_base

SOURCE = Path(__file__).resolve().parents[1] / "site"


class PagesTests(unittest.TestCase):
    def test_repository_and_custom_domain_urls(self):
        for base in ("https://example.github.io/steadwelltax-website", "https://www.steadwelltax.ca"):
            with self.subTest(base=base), tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / "rendered"
                render(SOURCE, output, base)
                for page in ("index.html", "en/index.html", "fr/index.html"):
                    before = (SOURCE / page).read_text(encoding="utf-8")
                    after = (output / page).read_text(encoding="utf-8")
                    canonical = base + "/" + page.removesuffix("index.html")
                    self.assertIn(f'rel="canonical" href="{canonical}"', after)
                    self.assertIn(f'hreflang="en-CA" href="{base}/en/"', after)
                    self.assertIn(f'hreflang="fr-CA" href="{base}/fr/"', after)
                    self.assertIn(f'hreflang="x-default" href="{base}/"', after)
                    for html in (before, after):
                        for retired_host in ("workers.dev", "cloudflareaccess.com", "canner.app"):
                            self.assertNotIn(retired_host, html)
                        for role in ("customer_login", "admin_login"):
                            # Both nav and footer controls remain disabled until production.
                            self.assertEqual(
                                html.count(f'disabled data-i18n="{role}"'), 2
                            )
                            self.assertNotRegex(html, rf'<a[^>]+data-i18n="{role}"')
                for asset in ("assets/brand.css", "assets/steadwell-logo.webp"):
                    self.assertEqual((SOURCE / asset).read_bytes(), (output / asset).read_bytes())

    def test_insecure_or_unexpected_base_rejected(self):
        for base in ("http://example.com", "https://user@example.com", "https://example.com/?q=x",
                     "https://example.com/#test", "https://example.com/../other", "https://example.com:8443"):
            with self.subTest(base=base), self.assertRaises(ValueError):
                normalized_base(base)


if __name__ == "__main__":
    unittest.main()
