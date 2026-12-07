import unittest,json,threading,tempfile
from pathlib import Path
import sys
import urllib.request
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import server
class HttpTests(unittest.TestCase):
    def test_browser_api_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            old=server.DB;server.DB=Path(d)/'catalog.db'
            try: http=server.HTTPServer(('127.0.0.1',0),server.Handler)
            except PermissionError:
                server.DB=old
                self.skipTest('Environment prohibits binding a local HTTP port')
            thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
            base='http://127.0.0.1:'+str(http.server_port)
            try:
                with urllib.request.urlopen(base) as r:self.assertIn(b'Governance Workbench',r.read())
                def post(path,data):
                    req=urllib.request.Request(base+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
                    with urllib.request.urlopen(req) as r:return json.load(r)
                report=post('/api/analyze',{'csv':'customer_id,email\n1,a@example.test\n1,bad\n'})
                self.assertEqual(report['row_count'],2)
                self.assertTrue(post('/api/assets',{'name':'synthetic','owner':'steward','report':report})['saved'])
                with urllib.request.urlopen(base+'/api/assets') as r:self.assertEqual(len(json.load(r)),1)
            finally:http.shutdown();http.server_close();thread.join();server.DB=old
