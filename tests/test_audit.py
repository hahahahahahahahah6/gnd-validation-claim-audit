import json
from pathlib import Path
import tempfile
import unittest
from gnd_validation_claim_audit.audit import audit, claims, evidence, main, prose
from gnd_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate gnd\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_gnd(x)', 'import idutils as iu\niu.is_gnd(x)', 'from idutils import is_gnd as check\ncheck(x)', 'from idutils import is_gnd\nis_gnd(x)', 'result = factory()\nresult.validate_gnd(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'from idutils import *\nis_gnd(x)', 'import idutils.is_gnd\nidutils.is_gnd(x)', 'is_gnd(x)', 'obj.is_gnd(x)', 'validate_gnd(x)', 'import idutils\nidutils.normalize_pid(x, "gnd")', 'import idutils\nidutils.normalize_gnd(x)', 'import idutils\nidutils.to_url(x, "gnd")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.gnd_regexp.match(x)', 'import gnd\ngnd.client(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("gnd:", x)', 'import re\nre.search("gnd:", x)', 'import re\nre.fullmatch("gnd:", x)', 'import subprocess\nsubprocess.run(["checker", x])', 'gnd', 'to_url(x)', 'detect_identifier_schemes(x)', 'normalize_pid(x)', 'normalize_gnd(x)', 'gnd_regexp(x)', 'obj.gnd(x)', 'obj.to_url(x)', 'obj.detect_identifier_schemes(x)', 'obj.normalize_pid(x)', 'obj.normalize_gnd(x)', 'obj.gnd_regexp(x)', 'obj.validate_gnd', '# validate gnd', 'x.isdigit()', 'x.startswith("gnd:")', 'len(x)', '"validate gnd"', 'from idutils import is_gnd\nis_gnd = x\nis_gnd(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_gnd(x)', 'def validate_gnd(x): pass\nobj.validate_gnd(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr wikidata openalex viaf isbn hal swh rrid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate gnd')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_gnd(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_gnd(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no gnd validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(['audit', d, '--json']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 0)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('gnd-validation-claim-audit', 'documented-gnd-validation-claim-false', 'documented-no-gnd-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)
