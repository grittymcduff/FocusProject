"""Exercise the worker upgrade from a prior release in a disposable browser context."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import os
import shutil
import subprocess
from playwright.sync_api import sync_playwright

repo = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as folder, sync_playwright() as runtime:
    root = Path(folder)
    baseline = os.getenv('UPGRADE_FROM','v8.0')
    assert baseline in ('v8.0','v7.7','v9.2','v10.20')
    revision = '78e74fc' if baseline=='v10.20' else 'e841787' if baseline=='v9.2' else 'c639e1c' if baseline == 'v7.7' else 'fcfc106'
    files = ('index.html','sw.js')
    for name in files:
        (root/name).write_bytes(subprocess.check_output(['git','show',revision+':'+name],cwd=repo))
    server = ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=folder))
    Thread(target=server.serve_forever,daemon=True).start()
    browser = runtime.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),
                                      args=['--enable-unsafe-swiftshader'])
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(90000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{server.server_port}/?vehicle=rs')
    page.wait_for_function('!!navigator.serviceWorker.controller')
    assert baseline in page.inner_text('#activeVehicle')
    page.click('#serviceLaunch')
    page.fill('#serviceTitle','Synthetic upgrade check')
    page.fill('#serviceMileage','15500')
    page.fill('#serviceNotes','Test record only')
    page.click('#serviceSave')
    assert 'Synthetic upgrade check' in page.inner_text('#serviceRows')
    storage = "localStorage.getItem(serviceStorageKey('rs'))"
    original = page.evaluate(storage)
    assert original and '15500' in original
    for name in files + ('dashboard.html','dashboard-csv.js','dashboard.webmanifest','dial-180.png','dial-192.png','dial-512.png'):
        shutil.copyfile(repo/name,root/name)
    page.evaluate("""async () => {
      const reg=await navigator.serviceWorker.ready;
      const changed=new Promise(resolve=>navigator.serviceWorker.addEventListener('controllerchange',()=>resolve(true),{once:true}));
      await reg.update();
      return changed;
    }""")
    context.set_offline(True)
    response = page.reload()
    assert response.from_service_worker
    assert (repo/'README.md').read_text().splitlines()[0].split()[-1] in page.inner_text('#activeVehicle')
    assert page.evaluate(storage)==original
    page.click('#serviceLaunch')
    assert 'Synthetic upgrade check' in page.inner_text('#serviceRows')
    assert not errors, errors
    print(baseline,'to current release offline upgrade and populated journal passed')
    browser.close()
    server.shutdown()
