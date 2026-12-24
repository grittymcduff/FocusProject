"""Temporary loopback workspace. No production database access."""
import os,sys,secrets,tempfile,threading,subprocess
from pathlib import Path
from werkzeug.serving import make_server
with tempfile.TemporaryDirectory() as tmp:
 os.environ['PILOT_DB']=tmp+'/test.sqlite'
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'pilot_server'))
 import app
 app.initialize()
 password=secrets.token_urlsafe(24)
 with app.sqlite3.connect(app.DB) as db:
  for role,name in [('technician','pilot'),('reviewer','review'),('advisor','advisor')]:
   db.execute('INSERT INTO staff VALUES(?,?,?)',(name,app.generate_password_hash(password),role))
 server=make_server('127.0.0.1',0,app.APP)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 os.environ.update(EXPLORER_URL='http://127.0.0.1:%s/team/'%server.server_port,TEST_PASSWORD=password)
 subprocess.run([sys.executable,'tests/pilot-browser.py'],check=True)
 server.shutdown()
 client=app.APP.test_client()
 def post(route,data):
  return client.post('/api/'+route,json=data,headers={'X-Pilot':'1'})
 assert client.get('/api/state').status_code==401
 assert client.post('/api/login',json={}).status_code==403
 assert post('login',dict(name='review',password=password)).status_code==200
 state=client.get('/api/state').json
 assert len(state['entries'])==6
 assert post('write',{}).status_code==403
 assert post('login',dict(name='advisor',password=password)).status_code==200
 row=state['entries'][0]
 car=next(c for c in state['cars'] if c['id']==row['car'])
 assert post('write',dict(car=car,entry=row)).status_code==409
 assert post('logout',{}).status_code==200 and client.get('/api/state').status_code==401
 print('Accounts, isolation, read-only access, stale revisions and logout passed.')
