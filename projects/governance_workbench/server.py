"""Dependency-free local demo. Run python3 server.py; open localhost:8765."""
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
from core import profile_csv,save_asset,list_assets,enrich_glossary
DB=Path(__file__).parent/'governance_catalog.sqlite'
HTML='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Governance Workbench</title><style>body{font:16px system-ui;background:#eef3f8;color:#15304b;margin:0}header{background:#15304b;color:white;padding:32px 8%}main{max-width:1100px;margin:auto;padding:24px}section{background:white;padding:24px;margin:20px 0;border-radius:12px}textarea{width:100%;height:130px}input,textarea,button{font:inherit;padding:10px}button{background:#147d78;color:white;border:0;border-radius:5px}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:12px;border-bottom:1px solid #ddd;vertical-align:top}#error{color:#a00}</style><header><p>ENTERPRISE DATA GOVERNANCE · SYNTHETIC DATA DEMO</p><h1>Governance Workbench</h1><p>Metadata discovery, accountable ownership and explainable quality recommendations.</p></header><main><section><h2>Analyze a data asset</h2><p><input id="name" aria-label="Asset name" value="Synthetic customer master"> <input id="owner" aria-label="Owner" value="Demo data steward"></p><label for="csv">Synthetic CSV</label><textarea id="csv">customer_id,email,balance
C001,alex@example.test,100
C002,invalid,-20
C002,,50</textarea><p><label><input type="checkbox" id="ai"> Enrich glossary using local Ollama (llama3.2)</label></p><button id="analyze">Analyze</button> <button id="save" disabled>Save catalog asset</button> <button id="export" disabled>Export metadata</button><p id="error" role="alert"></p></section><section><h2 id="metrics">Metadata & quality results</h2><div style="overflow:auto"><table><thead><tr><th>Column / type</th><th>Classification evidence</th><th>Draft business glossary</th><th>Quality rules & violations</th></tr></thead><tbody id="rows"></tbody></table></div><p>Steward review is required. Raw values are excluded from reports. Classification heuristics can miss sensitive data.</p></section><section><h2>Registered assets</h2><div id="assets"></div></section></main><script>
let report;const el=id=>document.getElementById(id);async function api(path,body){let r=await fetch(path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{});let d=await r.json();if(!r.ok)throw Error(d.error);return d}function cell(row,text){let c=document.createElement('td');c.textContent=text;row.appendChild(c)}async function assets(){let d=await api('/api/assets');el('assets').replaceChildren();for(let a of d){let p=document.createElement('p');p.textContent=a.name+' · '+a.owner+' · '+a.report.row_count+' records';el('assets').appendChild(p)}}el('analyze').onclick=async()=>{try{el('error').textContent='';report=await api('/api/analyze',{csv:el('csv').value,ai:el('ai').checked});el('metrics').textContent=report.row_count+' records · '+report.columns.length+' columns';el('rows').replaceChildren();for(let c of report.columns){let row=document.createElement('tr');cell(row,c.name+' / '+c.type);cell(row,c.classification+': '+c.evidence.join('; '));cell(row,c.glossary.term+': '+c.glossary.definition+' ['+c.glossary.status+']');cell(row,c.rules.map(r=>r.rule+': '+r.violations+' — '+r.reason).join('; '));el('rows').appendChild(row)}el('save').disabled=false;el('export').disabled=false}catch(e){report=null;el('save').disabled=true;el('export').disabled=true;el('error').textContent=e.message}};el('save').onclick=async()=>{try{await api('/api/assets',{name:el('name').value,owner:el('owner').value,report});await assets()}catch(e){el('error').textContent=e.message}};el('export').onclick=()=>{let u=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:'application/json'}));let a=document.createElement('a');a.href=u;a.download='governance-report.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};assets();</script></html>'''
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def respond(self,data,status=200,html=False):
        body=data.encode() if html else json.dumps(data).encode()
        self.send_response(status);self.send_header('Content-Type','text/html; charset=utf-8' if html else 'application/json');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if self.path=='/': self.respond(HTML,html=True)
        elif self.path=='/api/assets': self.respond(list_assets(DB))
        else: self.respond({'error':'Not found'},404)
    def do_POST(self):
        try:
            if self.headers.get('Origin') not in (None,'http://127.0.0.1:8765','http://localhost:8765'): raise ValueError('Origin not allowed')
            if self.headers.get('Content-Type')!='application/json': raise ValueError('JSON required')
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=1100000: raise ValueError('Invalid request size')
            data=json.loads(self.rfile.read(length))
            if self.path=='/api/analyze':
                report=profile_csv(data['csv'])
                if data.get('ai'): report=enrich_glossary(report)
                self.respond(report)
            elif self.path=='/api/assets':
                save_asset(DB,data['name'],data['owner'],data['report']);self.respond({'saved':True})
            else: self.respond({'error':'Not found'},404)
        except (ValueError,KeyError,TypeError) as exc: self.respond({'error':str(exc)},400)
        except Exception: self.respond({'error':'Local inference or storage unavailable; check local setup.'},503)
if __name__=='__main__':
    print('Governance Workbench: http://127.0.0.1:8765')
    HTTPServer(('127.0.0.1',8765),Handler).serve_forever()
