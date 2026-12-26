"""Run from the Sky1 folder. No real API writes."""
import os,threading,datetime,functools,http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(__file__).resolve().parents[2])))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/Sky1/'
rows=[]
errors=[]
posts=[]
lost_ack=[True]
uid='12345678-1234-4234-8234-123456789123'
def mock(r):
 q=r.request
 if q.url.startswith(base):return r.continue_()
 if q.method=="POST": posts.append(q.url)
 data=[]
 if 'geocoding-api' in q.url:data={'results':[dict(name='Patna',country='India',admin1='Bihar',latitude=25.6,longitude=85.1)]}
 if 'archive-api' in q.url:
  days=[str(datetime.date(2002,1,1)+datetime.timedelta(days=i)) for i in range(8766)]
  data={'daily':dict(time=days,temperature_2m_max=[28+i%11 for i in range(len(days))],precipitation_sum=[2]*len(days))}
 if '/world_patches' in q.url:
  if q.method=='POST':
   rows.append(dict(q.post_data_json,created_at='2026-01-01T00:00:00Z'))
   if lost_ack[0]:
    lost_ack[0]=False
    return r.fulfill(status=503,json={'message':'Simulated missing acknowledgement'},headers={'Access-Control-Allow-Origin':'*'})
  data=rows+[dict(rows[0],id=uid[:-1]+"4",city="Delhi")] if rows else []
 r.fulfill(json=data,headers={'Access-Control-Allow-Origin':'*'})
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN') or None)
 for width,height in [(1440,900),(390,844)]:
  rows.clear()
  p=b.new_page(viewport=dict(width=width,height=height))
  p.set_default_timeout(30000)
  p.on('pageerror',lambda e:(print(e.stack[:250]),errors.append(e.stack)))
  p.on('dialog',lambda d:d.accept())
  p.on('console',lambda m:print(m.text[:150]) if m.type=='error' else None)
  p.route('**/*',mock)
  def click(selector):p.locator(selector).first.evaluate('e=>e.click()')
  p.goto(base)
  p.click('#startBtn')
  p.fill('#city','Patna')
  p.fill('#year','2002')
  click('#witnessBtn')
  p.wait_for_function('!!lastWitness')
  click('#toActII')
  p.wait_for_url('**/your-world/?*')
  print(width,p.url)
  click('#skipPreludeBtn')
  click('[data-preset]')
  p.wait_for_timeout(850)
  click('#sealTopBtn')
  if width==1440:
   p.wait_for_function("document.querySelector('#sealStatus').textContent.includes('Save not confirmed')")
   assert len(rows)==1
   click('#retrySealBtn')
  p.wait_for_url('**/commons/?id=*')
  assert len(rows)==1 and rows[0]['piece_count']>0 and 'Patna' in rows[0]['city'] and str(rows[0]['birth_year'])=='2002',rows[0].keys()
  p.wait_for_selector('.patch-node',state='attached')
  if width==1440:
   click('.patch-node:not(.current)')
   click('[data-gift="light"]')
   p.set_input_files('#fragmentUpload',Path(__file__).resolve().parents[1]/'assets/1.png')
   p.wait_for_function("document.querySelector('#fragmentPreviewImg').src.startsWith('data:')")
   click('#saveFragmentBtn')
   p.wait_for_function("!document.querySelector('#saveFragmentBtn').disabled")
   assert all(any(x in url for url in posts) for x in ['patch_gifts','world_fragments','storage/v1/object/world-fragments']),posts
  click('.patch-node.current')
  click('#editDraftBtn')
  p.wait_for_url('**/your-world/?edit=1')
  click('#skipPreludeBtn')
  click('#sealTopBtn')
  p.wait_for_url('**/commons/?id=*')
  assert rows[1]['piece_count']==rows[0]['piece_count']
  click('#startAct1Btn')
  p.wait_for_url(base)
  print(width,'passed',errors)
  p.close()
 assert not errors, errors
