from pathlib import Path
import sys
import unittest

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from deploy import release_links as links
from modules import node_guide as guide


class NodeGuide(unittest.TestCase):
    def test_build(self):
        for name, body in guide.targets().items():
            self.assertEqual(body.encode(), (root / name).read_bytes())
            self.assertIn(guide.DIGEST, body)
            self.assertIn(guide.COMMIT, body)
            self.assertIn(guide.RELEASE, body)
            self.assertNotIn("v2.2.0", body)
            self.assertNotIn("<script", body)

    def test_language_parity(self):
        self.assertEqual([x[-1] for x in guide.content(True)], [x[-1] for x in guide.content(False)])
        self.assertNotIn("Italiano", guide.page(portal=True))
        self.assertIn('href="it.html"', guide.page())
        self.assertEqual(links.TARGET.decode(), guide.COMMIT)

    def test_already_published(self):
        self.assertEqual(links.update_release(guide.page().encode()), guide.page().encode())
        portal = (root / "sites/blockchainapi.one/hashburst/index.php").read_bytes()
        self.assertEqual(links.portal_navigation(portal), portal)
        self.assertEqual(portal.count(links.NAV), 1)
        self.assertEqual(portal.count(links.LINK), 1)

    def test_preserve(self):
        raw = b'Node Installer v2.2.0 ' + links.OLD_RELEASE + b' ' + links.SOURCE
        for filename in links.ASSETS:
            raw += b' '+links.REPO+b'/releases/download/v2.2.0/'+filename
        raw += b' sha256sum -c SHA256SUMS-v2.2.0.txt '+links.REPO+b'/blob/v2.2.0/docs/INSTALL-v2.2.0.md /web3/'
        out = links.update_release(raw)
        self.assertTrue(out.endswith(b' /node-guide/ /web3/'))
        self.assertNotIn(links.OLD, out)
        self.assertIn(links.NEW_RELEASE, out)
        self.assertEqual(out, links.update_release(out))

    def test_hold(self):
        for data in (b'Node Installer v2.2.0', b'Node Installer '+links.OLD_RELEASE+b' /archive/v2.2.0',
                     b'Node Installer '+links.OLD_RELEASE+b' '+b'a'*64):
            with self.assertRaises(ValueError):
                links.update_release(data)
        with self.assertRaises(ValueError):
            links.portal_navigation(b"Unknown site")
