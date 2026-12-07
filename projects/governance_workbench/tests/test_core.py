import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from core import profile_csv,save_asset,list_assets,enrich_glossary

class GovernanceTests(unittest.TestCase):
    def test_classification_and_rules(self):
        r=profile_csv('customer_id,email,ssn,balance\n1,a@example.test,123-45-6789,1\n1,bad,,-2\n')
        self.assertEqual(r['columns'][2]['classification'],'Restricted')
        self.assertEqual(r['columns'][0]['rules'][1]['violations'],1)
        self.assertEqual(r['columns'][1]['rules'][1]['violations'],1)
        self.assertEqual(r['columns'][3]['rules'][1]['violations'],1)
        self.assertNotIn('123-45-6789',json.dumps(r))
    def test_invalid_csv(self):
        for text in ('','a,a\n1,2','a,b\n1','a\n1,2','a\n'):
            with self.subTest(text=text),self.assertRaises(ValueError): profile_csv(text)
    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/'catalog.db')
            save_asset(path,'customers','steward',profile_csv('id\n1\n'))
            save_asset(path,'customers','new owner',profile_csv('id\n2\n'))
            self.assertEqual(len(list_assets(path)),1)
            self.assertEqual(list_assets(path)[0]['owner'],'new owner')
    def test_local_model_metadata_only(self):
        class Response:
            def __enter__(self): return self
            def __exit__(self,*args): pass
            def read(self,n): return json.dumps({'response':json.dumps({'email':'Customer email'})}).encode()
        with patch('urllib.request.urlopen',return_value=Response()) as call:
            result=enrich_glossary(profile_csv('email\nsecret@example.test\n'))
            self.assertNotIn('secret@example.test',call.call_args[0][0].data.decode())
            self.assertEqual(result['columns'][0]['glossary']['definition'],'Customer email')
if __name__=='__main__': unittest.main()
