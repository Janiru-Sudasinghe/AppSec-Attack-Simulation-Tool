# Run from the repository root: python scripts/smoke_test.py (needs playwright and Chromium)
import json,re,sys,http.server,threading,functools,urllib.parse
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='.')
H.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8765),H);threading.Thread(target=s.serve_forever,daemon=True).start()
# clicks that move each page into a representative mid-attack state
acts={'AiTM Phishing Attack':['nextStep()','submitCredentials()'],
'Credential Stuffing':['loadBreachData()','nextStep()','nextStep()','enableProxyRotation()','launchAttack()'],
'Cross Site Scripting (XSS)':['changeStep(1)','changeStep(1)'],
'DOS and DDOS':['nextStep()',"executeCommand('botnet')",'nextStep()',"executeAttack('syn')"],
'Man in the Middle':[],
'SQL Injection':['##search-btn'],
'Trojan Horse':['executeStep1()','executeStep2()','executeStep3()']}
slug={'AiTM Phishing Attack':'aitm-phishing','Credential Stuffing':'credential-stuffing','Cross Site Scripting (XSS)':'xss','DOS and DDOS':'dos-ddos','Man in the Middle':'mitm','SQL Injection':'sql-injection','Trojan Horse':'trojan-horse'}
out={}
import os;os.makedirs('tests/shots',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();print(b.version)
    for n,a in acts.items():
        r={'ext':[],'err':[],'clicks':[]}
        for w,h in ((1366,850),(390,844)):
            pg=b.new_page(viewport={'width':w,'height':h})
            pg.on('request',lambda q:r['ext'].append(q.url) if not q.url.startswith(('http://127.0.0.1','data:')) else None)
            pg.on('pageerror',lambda e:r['err'].append(str(e)[:120]))
            pg.on('dialog',lambda d:d.dismiss())
            pg.goto('http://127.0.0.1:8765/Simulations/'+urllib.parse.quote(n)+'/index.html');pg.wait_for_timeout(800)
            if w==390:
                r['mobile_overflow']=pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            else:
                for c in a:
                    try: pg.locator(c[1:] if c[0]=='#' else f'[onclick="{c}"]:visible').first.click(timeout=4000);r['clicks'].append(c+' ok')
                    except Exception as e: r['clicks'].append(c+' FAIL '+str(e)[:80])
                    pg.wait_for_timeout(2500)
                pg.screenshot(path=f'tests/shots/{slug[n]}.png')
            pg.close()
        r['ext']=sorted(set(r['ext']));r['err']=sorted(set(r['err']));out[n]=r
    b.close()
json.dump(out,open('tests/results.json','w'),indent=1);print(json.dumps(out,indent=1))
