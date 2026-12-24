"""Single-shop pilot, isolated from GitHub Pages. Keep database outside web roots."""
import argparse
import getpass
import json
import os
from pathlib import Path
import re
import secrets
import sqlite3
import time
from uuid import UUID

from flask import Flask, abort, g, jsonify, redirect, request, send_from_directory
from werkzeug.security import check_password_hash, generate_password_hash

ROOT = Path(__file__).resolve().parents[1]
PROFILES = json.loads((ROOT / 'pilot-data.json').read_text())
DB = Path(os.environ.get('PILOT_DB', '~/.mechanical-explorer/pilot.sqlite')).expanduser()
APP = Flask(__name__, static_folder=None)
APP.config.update(MAX_CONTENT_LENGTH=950000, TRUSTED_HOSTS=['localhost', '127.0.0.1'])
COOKIE = 'explorer_pilot_session'
ROLES = ['technician', 'advisor', 'reviewer']
STAGES = ['Open', 'Investigating', 'Awaiting follow-up', 'Closed']
DUMMY = generate_password_hash(secrets.token_hex(16))


def initialize():
    os.umask(0o077)
    DB.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB) as conn:
        conn.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS staff(name TEXT PRIMARY KEY, password TEXT, role TEXT);
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, name TEXT, expires INTEGER);
        CREATE TABLE IF NOT EXISTS vehicles(id TEXT PRIMARY KEY, data TEXT, actor TEXT);
        CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY, car TEXT, ticket TEXT, revision INTEGER,
            reference TEXT UNIQUE, data TEXT, UNIQUE(car,ticket,revision));
        CREATE TABLE IF NOT EXISTS failures(at INTEGER);
        """)


def db():
    if 'conn' not in g:
        g.conn = sqlite3.connect(DB, timeout=5)
    return g.conn


@APP.teardown_appcontext
def close(_):
    if 'conn' in g:
        g.conn.close()


@APP.before_request
def guard():
    if request.method == 'POST' and (request.headers.get('X-Pilot') != '1' or
                                     not request.is_json or request.headers.get('Sec-Fetch-Site','same-origin') != 'same-origin'):
        abort(403)


@APP.after_request
def protect(response):
    response.headers.update({'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff',
                             'Referrer-Policy': 'no-referrer',
                             'Content-Security-Policy': "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; object-src 'none'; base-uri 'none'"})
    return response


@APP.get('/')
def home():
    return redirect('/team/')


@APP.get('/team/')
def desk():
    return send_from_directory(ROOT, 'pilot.html')


@APP.get('/team/<path:file>')
def assets(file):
    if file not in ['pilot.js','pilot-data.json','dashboard-csv.js'] and not re.fullmatch(r'service-data/[A-Za-z0-9_-]+\.json', file):
        abort(404)
    return send_from_directory(ROOT, file)


def payload():
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400)
    return data


def session():
    row = db().execute('SELECT staff.name,role FROM sessions JOIN staff USING(name) WHERE token=? AND expires>?',
                       (request.cookies.get(COOKIE), time.time())).fetchone()
    return dict(zip(['name', 'role'], row)) if row else {}


@APP.get('/api/session')
def identity():
    return jsonify(session())


@APP.post('/api/login')
def login():
    body = payload()
    now = int(time.time())
    name, password = body.get('name'), body.get('password')
    if not isinstance(name,str) or not isinstance(password,str) or len(password)>256:
        abort(400)
    with db() as conn:
        conn.execute('DELETE FROM failures WHERE at<?', (now-60,))
        if conn.execute('SELECT COUNT(*) FROM failures').fetchone()[0] >= 10:
            return jsonify(error='Sign-in paused for one minute.'), 429
        found = conn.execute('SELECT password FROM staff WHERE name=?',(name,)).fetchone()
        if not check_password_hash(found[0] if found else DUMMY,password) or not found:
            conn.execute('INSERT INTO failures VALUES(?)',(now,))
            return jsonify(error='Sign-in failed.'),401
        token = secrets.token_urlsafe(32)
        conn.execute('DELETE FROM sessions WHERE expires<=? OR token=?',(now,request.cookies.get(COOKIE)))
        conn.execute('INSERT INTO sessions VALUES(?,?,?)',(token,name,now+28800))
    response = jsonify(ok=True)
    response.set_cookie(COOKIE,token,httponly=True,secure=request.is_secure,samesite='Strict',path='/api')
    return response


@APP.post('/api/logout')
def logout():
    with db() as conn:
        conn.execute('DELETE FROM sessions WHERE token=?',(request.cookies.get(COOKIE),))
    response = jsonify(ok=True)
    response.delete_cookie(COOKIE,path='/api')
    return response


@APP.get('/api/state')
def state():
    if not session():
        return jsonify(error='Session ended. Reload to sign in.'),401
    with db() as conn:
        conn.execute('BEGIN')
        return jsonify(cars=[json.loads(r[0]) for r in conn.execute('SELECT data FROM vehicles')],
                       entries=[json.loads(r[0]) for r in conn.execute('SELECT data FROM events')])


def uid(value):
    return isinstance(value,str) and str(UUID(value))==value


def strings(data,limit):
    return isinstance(data,dict) and all(isinstance(v,str) and len(v)<=limit for v in data.values())


@APP.post('/api/write')
def write():
    actor = session()
    if not actor or actor['role']=='reviewer':
        return jsonify(error='Sign in with a staff editing account.'),403
    body = payload()
    try:
        car = body['car']
        if not uid(car['id']) or not strings({k:v for k,v in car.items() if k!='profile'},120) or not car['name'].strip():
            raise ValueError()
        if car['profile'] is not None and PROFILES[car['profile']]['name']!=car['name']:
            raise ValueError()
        with db() as conn:
            conn.execute('BEGIN IMMEDIATE')
            if 'entry' not in body:
                conn.execute('INSERT INTO vehicles VALUES(?,?,?)',(car['id'],json.dumps(car),actor['name']))
                return jsonify(ok=True)
            saved = conn.execute('SELECT data FROM vehicles WHERE id=?',(car['id'],)).fetchone()
            if not saved or json.loads(saved[0])!=car:
                raise ValueError()
            e = body['entry']
            order, data = e['workOrder'],e['pilot']
            if not uid(e['id']) or not uid(order['id']) or e['car']!=car['id'] or order['stage'] not in STAGES:
                raise ValueError()
            if set(order)!={'id','stage','rev'} or e['origin']!='manual' or not isinstance(e['text'],str) or len(e['text'])>20000:
                raise ValueError()
            if not strings({k:v for k,v in data.items() if k!='photo'},2200):
                raise ValueError()
            photo = data.get('photo','')
            if photo and (len(photo)>500000 or not re.fullmatch('data:image/jpeg;base64,[A-Za-z0-9+/=]+',photo)):
                raise ValueError()
            last = conn.execute('SELECT COALESCE(MAX(revision),0) FROM events WHERE car=? AND ticket=?',
                                (car['id'],order['id'])).fetchone()[0]
            if type(order['rev']) is not int or order['rev']!=last+1:
                return jsonify(error='Order changed. Copy notes and reload before updating.'),409
            if not last and (not data['concern'].strip() or order['stage']!='Open'):
                raise ValueError()
            ref = data.get('ro','').strip().casefold() or None
            if last and ref:
                raise ValueError()
            clean = dict(id=e['id'],car=car['id'],text=e['text'],pilot=data,origin='manual',workOrder=order,
                         actor=actor['name'],at=time.time_ns()//1000000)
            conn.execute('INSERT INTO events VALUES(?,?,?,?,?,?)',
                         (e['id'],car['id'],order['id'],order['rev'],ref,json.dumps(clean)))
        return jsonify(ok=True)
    except sqlite3.IntegrityError:
        return jsonify(error='Duplicate identifier or order reference. Refresh and review.'),409
    except (ValueError,KeyError,TypeError,AttributeError):
        return jsonify(error='Invalid vehicle or work order fields.'),400


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['serve','user','disable','backup'])
    parser.add_argument('name',nargs='?')
    parser.add_argument('--role',choices=ROLES,default='reviewer')
    args=parser.parse_args()
    initialize()
    if args.action=='serve':
        from waitress import serve
        serve(APP,host='127.0.0.1',port=8060)
    elif args.action=='backup':
        if not args.name or Path(args.name).exists():
            parser.error('Supply a new private database path.')
        with sqlite3.connect(DB) as source, sqlite3.connect(args.name) as dest:
            source.backup(dest)
    else:
        if not args.name or not re.fullmatch('[a-zA-Z0-9_.-]{2,48}',args.name):
            parser.error('Specify a staff username.')
        if args.action=='user':
            pwd=getpass.getpass('Staff password: ')
            if not 14<=len(pwd)<=100 or pwd.strip()!=pwd or pwd!=getpass.getpass('Repeat password: '):
                parser.error('Use 14–100 matching characters without edge spaces.')
        with sqlite3.connect(DB) as conn:
            conn.execute('DELETE FROM sessions WHERE name=?',(args.name,))
            if args.action=='user':
                conn.execute('INSERT OR REPLACE INTO staff VALUES(?,?,?)',(args.name,generate_password_hash(pwd),args.role))
            else:
                conn.execute('DELETE FROM staff WHERE name=?',(args.name,))
