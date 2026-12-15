"""Exercise system overlays in assembled coordinates for both longitudinal Fords."""
import os
from playwright.sync_api import sync_playwright

url = os.getenv('EXPLORER_URL', 'http://127.0.0.1:8123/')
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=os.getenv('CHROMIUM', '/usr/bin/chromium'),
                                      args=['--enable-unsafe-swiftshader'])
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    for profile in ['model-t', 'f150', 'f150-2020']:
        page.goto(url + '?vehicle=' + profile + '&view=showroom', timeout=90000)
        assert page.input_value('#variant') == profile
        result = page.evaluate("""() => {
          const selector=document.getElementById('gfxFlow'), missing=[];
          const paths=escapeFlowPaths(vehicleProfile());
          for(const [key,path] of Object.entries(paths)){
            selector.value=key;
            selector.dispatchEvent(new Event('change'));
            if(gfx.flow!==key || scope!=='vehicle')missing.push(key);
            for(const name of new Set(path.edges.flat())){
              const part=parts.find(p=>p.name===name)||parts.find(p=>p.name.includes(name));
              if(!part||!inScope(part)||!presentationBodyAllowed(part))missing.push(name);
            }
          }
          selector.value='off';
          selector.dispatchEvent(new Event('change'));
          return missing;
        }""")
        assert not result, (profile, result)
        page.wait_for_function('!raf && !!gfxActive()', timeout=90000)
        assert not errors, errors
        print(profile, 'flow endpoints visible', flush=True)
    browser.close()
