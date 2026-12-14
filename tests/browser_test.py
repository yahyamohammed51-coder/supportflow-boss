"""Local UI integration test with a clearly simulated API, never deployed."""
import http.server, threading, json, pathlib, os
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1];os.chdir(ROOT)
roles=['Project Manager','Inbox Intake','Ticket Triage','Knowledge Base Specialist','Response Writer','Escalation Specialist','Quality Auditor','Performance Analyst']; tasks=[];chats=[]
class H(http.server.SimpleHTTPRequestHandler):
 def do_POST(self):
  d=json.loads(self.rfile.read(int(self.headers['Content-Length'])));a=d['action'];r={'ok':True}
  if a=='assign':
   t={'Task ID':'MOCK-001','Title':d['title'],'Task Description':d['description'],'Agent Name':d['employee'],'Priority':d['priority'],'Status':'Queued','Timestamp':'2026-12-14T10:00:00Z','Deadline':d['deadline'],'Assigned By':'Boss'};tasks.append(t);r['dispatch']=['MOCK-001'];r['launch']=[{'id':'MOCK-001','ok':True}]
  if a=='chat': chats.append({'Employee':d['employee'],'Question':d['message'],'Answer':'Mock UI only: '+str(len(tasks))+' task(s) queued.','Timestamp':'2026-12-14T10:00:00Z'})
  if a=='snapshot':
   k=dict(queued=len(tasks),running=0,blocked=0,completed=0,received=0,resolved=0,escalated=0);r.update(tasks=tasks,events=[],chat=chats,email=[],proof=[],sheet='https://docs.google.com/spreadsheets/d/mock/edit',summary=dict(all=k,daily=k,weekly=k,employees=[dict(name=n,current=[],completed=0,pending=0,blocked=0,avg=None,today=0,week=0) for n in roles]))
  v=json.dumps(r).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(v)
 def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(f'http://127.0.0.1:{server.server_port}');page.locator('input[name=password]').fill('mock-only');page.get_by_role('button',name='Sign in').click();page.get_by_text('Ledger connected').wait_for();page.screenshot(path='/mnt/data/SupportFlow_V5_UI_Preview.png');page.locator('nav [data-page=assign]').click();page.locator('input[name=title]').fill('UI test: draft reply');page.locator('textarea[name=description]').fill('Fictional test only');page.locator('select[name=employee]').select_option('Response Writer');page.get_by_role('button',name='Assign & execute in cloud').click();page.get_by_text('UI test: draft reply',exact=True).wait_for();page.get_by_role('button',name='Details',exact=True).click();page.get_by_text('Fictional test only',exact=True).wait_for();page.get_by_role('button',name='Close',exact=True).click();page.locator('nav [data-page=chat]').click();page.locator('#chatInput').fill('How many tasks are queued?');page.get_by_role('button',name='Send message').click();page.get_by_text('Mock UI only: 1 task(s) queued.').wait_for();page.locator('nav [data-page=reports]').click();page.get_by_role('heading',name='Reports & KPIs').wait_for();page.locator('nav [data-page=employees]').click();assert page.locator('.employee').count()==8;page.get_by_role('button',name='Sign out').click();assert page.locator('#login').is_visible();assert not errors,errors;browser.close()
server.shutdown();print('PASS: actual Chromium UI login, sidebar, assignment, task details, chat, reports, eight cards, logout (mock API)')
