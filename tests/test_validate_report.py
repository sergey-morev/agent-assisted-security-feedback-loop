import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validator', ROOT/'tools/validate_report.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def fixture(name):
    return ROOT / 'examples' / (name + '-report.json')


valid = json.loads(fixture('valid').read_text())
pending = json.loads(fixture('incomplete').read_text())
risk = dict(rationale='Pending review', risk_scope='Preview', basis='Note Q',
            review='2026-03-05', state='NEEDS_DECISION')


class Receipt(unittest.TestCase):
    def bad(self, r):
        with self.assertRaises((KeyError, ValueError)):
            v.validate(r)

    def test_fixtures(self):
        for name, expected in [('valid', 0), ('incomplete', 0), ('invalid', 1)]:
            self.assertEqual(v.main([fixture(name)]), expected)

    def test_missing(self):
        for k in valid:
            with self.subTest(key=k):
                self.bad({i: x for i, x in valid.items() if i != k})

    def test_closure(self):
        for k, x in [('target','UNKNOWN'), ('ran',1), ('ran',False), ('result','SKIP'),
                     ('coverage','PARTIAL'), ('coverage','NOT_RUN'), ('freshness','STALE'),
                     ('date','2026-02-29'), ('reason',' '), ('signal',[]), ('extra',True),
                     ('prior','R3'), ('delta','BASELINE'), ('method','NONE')]:
            with self.subTest(field=k, value=x):
                self.bad(valid | {k:x})
        self.bad(valid | dict(provenance='REPORTED_BY_EXECUTOR',method='NONE'))
        self.bad(pending | dict(verification='VERIFIED_WITHIN_SCOPE'))

    def test_exclusion(self):
        r = pending | dict(delta='GAINED',coverage='N/A',state='RESOLVED',freshness='CURRENT',
                           verification='NOT_VERIFIED',disposition='NOT_APPLICABLE',
                           origin='SOURCE_OF_RECORD',origin_check='Reviewer inspected inventory 2026-03-02', evidence='Inventory',reason='Feature absent',method='INSPECTED',
                           provenance='OBSERVED')
        v.validate(r)
        self.bad(r | dict(reason=''))
        self.bad(r | dict(delta='LOST'))
        self.bad(r | dict(verification='VERIFIED_WITHIN_SCOPE'))

    def test_exceptions(self):
        r = pending | risk | dict(exception='PROPOSED')
        v.validate(r)
        self.bad(r | dict(approval='Self'))
        r['exception'] = 'OWNER_APPROVED'
        self.bad(r)
        r['approval'] = 'Owner note'
        self.bad(r)
        r['state'] = 'OPEN'
        v.validate(r)
        self.bad(r | dict(review='2026-03-02'))
        self.bad(r | dict(exception='EXPIRED'))
        v.validate(r | dict(exception='EXPIRED',state='NEEDS_DECISION',review='2026-03-02'))
        v.validate(r | dict(exception='REOPENED',state='NEEDS_DECISION'))
        self.bad(valid | risk | dict(state='RESOLVED',exception='OWNER_APPROVED',approval='x'))

    def test_delta(self):
        self.bad(valid | dict(delta='LOST'))
        self.bad(pending | dict(delta='GAINED'))
        self.bad(pending | dict(delta='GAINED', coverage='PARTIAL'))

    def test_coverage(self):
        done = pending | dict(delta='SAME', coverage='DONE', freshness='CURRENT',
                              provenance='OBSERVED', method='INSPECTED')
        v.validate(done)
        self.bad(done | dict(target=' UNKNOWN '))
        for prov in ('INFERRED', 'REPORTED_BY_EXECUTOR'):
            self.bad(done | dict(provenance=prov, method='NONE'))
            for fresh in ('BLOCKED', 'MISSING'):
                self.bad(pending | dict(coverage='PARTIAL', provenance=prov, freshness=fresh))

    def test_origin(self):
        self.bad(valid | dict(origin='UNAUTHENTICATED'))
        self.bad(valid | dict(method='EXECUTED'))
        self.bad(pending | dict(evidence='claim'))
        self.bad(valid | dict(origin_check=' '))

    def test_approval_history(self):
        closed = valid | risk | dict(state='RESOLVED', exception='RESOLVED')
        v.validate(closed)
        v.validate(closed | dict(approval='Owner note'))

    def test_io(self):
        self.assertEqual(v.main([]), 2)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/'input'
            self.assertEqual(v.main([f]), 2)
            self.assertEqual(v.main([d]), 2)
            data = fixture('valid').read_bytes()
            for b in [b'[]', b'{', b'\xff', data + b' '*65536,
                      b'{"id":"x",'+data[1:], b'['*2000+b']'*2000]:
                f.write_bytes(b)
                self.assertEqual(v.main([f]), 1)


if __name__ == '__main__':
    unittest.main()
