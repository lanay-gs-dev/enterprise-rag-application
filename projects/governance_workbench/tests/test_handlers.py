"""Exercise actual HTTP parsing/handlers without requiring network sockets."""
import unittest,json,io,tempfile
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import server
class Socket:
    def __init__(self,request):self.input=io.BytesIO(request);self.output=bytearray()
    def makefile(self,*args):return self.input
    def sendall(self,data):self.output.extend(data)
def request(method,path,data=None,origin=None):
    body=json.dumps(data).encode() if data is not None else b''
    headers=f'{method} {path} HTTP/1.0\r\nContent-Type: application/json\r\nContent-Length: {len(body)}\r\n'
    if origin:headers+='Origin: '+origin+'\r\n'
    sock=Socket(headers.encode()+b'\r\n'+body);server.Handler(sock,('127.0.0.1',1),None)
    header,body=bytes(sock.output).split(b'\r\n\r\n',1)
    return int(header.split()[1]),body
class HandlerTests(unittest.TestCase):
    def test_workflow(self):
        with tempfile.TemporaryDirectory() as d:
            old=server.DB;server.DB=Path(d)/'test.db'
            try:
                code,body=request('GET','/');self.assertEqual(code,200);self.assertIn(b'Analyze',body)
                code,body=request('POST','/api/analyze',{'csv':'customer_id,email\n1,bad\n1,a@example.test\n'})
                self.assertEqual(code,200);report=json.loads(body)
                self.assertEqual(report['columns'][0]['rules'][1]['violations'],1)
                code,_=request('POST','/api/assets',{'name':'Synthetic','owner':'Steward','report':report});self.assertEqual(code,200)
                code,body=request('GET','/api/assets');self.assertEqual(len(json.loads(body)),1)
                self.assertEqual(request('POST','/api/analyze',{'csv':'a,a\n1,2'})[0],400)
                self.assertEqual(request('POST','/api/analyze',{'csv':'a\n1'},'https://untrusted.example')[0],400)
            finally:server.DB=old
