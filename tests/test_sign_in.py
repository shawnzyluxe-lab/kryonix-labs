from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.source = (ROOT / name).read_text(encoding="utf-8")
        self.tags = set()
        self.links = []
        self.sign_in_hrefs = []
        self.has_main_nav = False
        self.href = None
        self.label = []
        self.feed(self.source)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        attrs = dict(attrs)
        if tag == "nav" and attrs.get("aria-label") == "Main":
            self.has_main_nav = True
        if tag == "a":
            self.href = attrs.get("href")
            self.label = []
            if "signin" in (attrs.get("class") or "").split():
                self.sign_in_hrefs.append(self.href)

    def handle_data(self, data):
        if self.href is not None:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href is not None:
            self.links.append((" ".join("".join(self.label).split()), self.href))
            self.href = None


class LandingSignInTest(TestCase):
    def test_site_sign_in_links_all_point_to_chooser(self):
        for path in sorted(ROOT.glob("*.html")):
            with self.subTest(page=path.name):
                page = Page(path.name)
                if page.has_main_nav:
                    self.assertEqual(page.sign_in_hrefs, ["sign-in.html"])
                else:
                    self.assertTrue(all(href == "sign-in.html" for href in page.sign_in_hrefs))

    def test_homepage_has_one_sign_in_entry_and_keeps_portal_showcase(self):
        links = Page("index.html").links
        self.assertEqual([href for label, href in links if label == "Sign in"],
                         ["sign-in.html"])
        self.assertIn(("Client Portal", "client-portal.html"), links)
        self.assertFalse(any(href.rstrip("/") == "/portal" for _, href in links))

    def test_chooser_has_exactly_two_account_destinations(self):
        page = Page("sign-in.html")
        self.assertIn("nav", page.tags)
        self.assertEqual(
            [(label, href) for label, href in page.links if not href.startswith("#")
             and href != "index.html"],
            [("Kryonix team", "https://os.kryonixlabs.com"), ("Client", "/portal")],
        )

    def test_chooser_has_no_account_lookup_or_private_founder_route(self):
        page = Page("sign-in.html")
        self.assertTrue({"form", "input", "script"}.isdisjoint(page.tags))
        self.assertNotIn("app.kryonixlabs.com", page.source.lower())
        self.assertNotIn("kryonixlife", page.source.lower())

    def test_existing_portal_showcase_still_links_directly_to_portal(self):
        self.assertIn(("Already a client? Sign in", "/portal/"),
                      Page("client-portal.html").links)
