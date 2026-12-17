import copy,unittest
from notebook import validate,render

def example():
    return {'edition':'2026-01-01','mode':'practice','observations':[{'attempt':1,'stated':'A & B','inferred':'<script>alert(1)</script>','unresolved':'Line1\nLine2'}],'reflection':'"Unknown" is not a negative fact.'}

class NotebookChecks(unittest.TestCase):
    def test_html_is_inert_and_preserves_observations(self):
        out=render(example());self.assertIn('A &amp; B',out);self.assertIn('&lt;script&gt;',out)
        self.assertNotIn('<script>',out);self.assertIn('Line1<br>Line2',out);self.assertNotIn('href=',out)
    def test_no_network_elements(self):
        out=render(example())
        for tag in ['<script','<iframe','<img','<link','<form']:self.assertNotIn(tag,out)
    def test_boundaries_and_invalid_shapes(self):
        mutations=[lambda d:d.update(extra='x'),lambda d:d.update(mode='unknown'),lambda d:d.update(edition='2026-02-30'),lambda d:d.update(edition='20260101'),lambda d:d.update(reflection='x'*801),lambda d:d.update(reflection=None),lambda d:d['observations'][0].update(attempt=True),lambda d:d['observations'][0].update(attempt=0),lambda d:d['observations'][0].update(attempt=7),lambda d:d['observations'][0].update(stated='x'*301),lambda d:d['observations'][0].update(stated='\x00'),lambda d:d['observations'][0].pop('unresolved'),lambda d:d['observations'].append(copy.deepcopy(d['observations'][0]))]
        for change in mutations:
            with self.subTest(change=change):
                data=example();change(data)
                with self.assertRaises(ValueError):validate(data)
    def test_sparse_rows_empty_rows_and_leap_day(self):
        data=example();data['edition']='2028-02-29';data['observations'].append({**data['observations'][0],'attempt':6});validate(data)
        out=render(data);self.assertEqual(out.count('<th scope="row">'),2)
        data['observations']=[];self.assertIn('No observations recorded.',render(data))
    def test_length_limits_are_inclusive(self):
        data=example();data['reflection']='x'*800;data['observations'][0]['stated']='x'*300;validate(data)
    def test_unicode_text_is_preserved(self):
        data=example();data['reflection']='Offen bleibt: Größe, später prüfen.';self.assertIn('Größe',render(data))

if __name__=='__main__':unittest.main()
