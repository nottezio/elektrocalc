"""Independent checks against the rendered calculator."""
from pathlib import Path
import os
from itertools import product
from math import floor
from playwright.sync_api import sync_playwright
import re
from collections import Counter
checks=Counter()
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome')
 page=b.new_page()
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(os.getenv('ELEKTROCALC_URL',Path(__file__).resolve().with_name('index.html').as_uri()))
 def run(**values):
  out=page.evaluate("""values=>{
    for(const [id,val] of Object.entries(values)){
      const el=document.getElementById(id)
      if(typeof val==='boolean')el.checked=val
      else el.value=val
      el.dispatchEvent(new Event('input',{bubbles:true}))
    }
    const text=s=>document.querySelector(s)?.innerText||''
    return [text('#plan'),text('#plan .order'),text('#rx'),text('#plan .trajectory'),text('#plan .hero')]
  }""",values)
  assert not re.search('NaN|undefined|Infinity',' '.join(out)),(values,out)
  return [v.replace(",","") for v in out]
 def close(a,b,tol=.005001):
  assert abs(float(a)-b)<tol,(a,b)
 def blocked(**values):
  out=run(**values)
  assert 'mL/h' not in out[0],(values,out[1])
  checks['holds']+=1
 for na,kg,f,rise in product([106,111,119,123,124,125,129],[30,48,70,100,150,250],[.5,.6],[1,2.5,4,6,8]):
  out,line,rx,tr,hero=run(current=na,weight=kg,factor=f,goal=135,lowRisk=rise>6,rise=rise,baseline=True)
  v=float(hero.splitlines()[1].split()[0])
  water=f*kg
  final=(na*water+513*v/1000)/(water+v/1000)
  assert final<=min(135,na+(8 if rise>6 else 6))+1e-8 and final-na<=rise+.100001
  close(re.search(r'([\d.]+) mL/h',hero)[1],v/24)
  close(re.search(r'\(([\d.]+) mEq',line)[1],.513*v)
  close(tr.split('24 h forecast')[1].strip().splitlines()[0],final)
  close(re.search(r'≈ ([\d.]+) mL',out)[1],1000*(water*135-na*water)/(513-135),.051)
  checks['Na model']+=1
 for x in ['','bad','0','79','105','130','135']:
  blocked(current=x,baseline=True)
 for glucose,corrected in [(200,119.6),(400,122.8),(401,125.224),(600,130)]:
  out,_,rx,_,_=run(current=118,glucose=glucose,baseline=True)
  assert 'mL/h' not in out and str(corrected) in rx,(glucose,rx)
  checks['Na glucose']+=1
 for w in [50,74,100]:
  out,line,_,_,_=run(current=113,glucose='',mode='bolus',weight=w,baseline=True)
  assert '150 mL' in line and '450 mL/h' in out and '76.95' in out
  checks['Na bolus']+=1
 page.click('#tab-k')
 for target,weight in [('',48),(2,48),(5.1,48),(4,''),(4,29),(4,251),(4,240),(3.5,30)]:
  blocked(current=2.5 if weight==30 else 2,goal=target,weight=weight,pivHours=8)
 for x,kg in [(2,48),(2.9,48.6),(2.6,90),(2.6,120),(3,31.25),(3,93.75)]:
  deficit=(4-x)*.4*kg
  v=floor(deficit/25+.5+1e-12)
  for bag in ['add','final']:
   out,line,*_=run(current=x,weight=kg,goal=4,kBag=bag,pivLimit=50,pivHours=8,kMix='split')
   assert str(v)+' cycle' in line,(x,kg,line)
   volume=525 if bag=='add' else 500
   for h in [2.5,4,7.5,8,12,24]:
    out,line,*_=run(kTime=h)
    close(re.search(r'([\d.]+) mL/h',line)[1],volume/h)
    close(re.search(r'([\d.]+) mEq/h',out)[1],25/h,.000501)
    assert str(volume*v)+' mL' in out
    checks['K split']+=1
 for x,kg in [(2,48),(2.6,90)]:
  run(current=x,weight=kg,kBag='add',pivLimit='')
  for h in [5,8,12,23.5,24]:
   out,line,*_=run(kTime=h)
   assert '1 cycle' in line and '550 mL' in line
   close(re.search(r'([\d.]+) mL/h',line)[1],550/h)
   close(re.search(r'([\d.]+) mEq/h',out)[1],50/h,.000501)
   checks['K combined']+=1
 blocked(current=2,weight=48,urgentRisk='unstable')
 blocked(current='2.1')
 blocked(current='')
 blocked(current='2.8')
 page.click('#tab-mg')
 for event in ['arrest','pvt','other']:
  blocked(mgContext='urgent',mgEvent=event,unit='mmol/L',current=.3,mgStock=40)
  assert page.input_value('#mgEvent')==event
 for unit,mult in [('mmol/L',1),('mg/dL',2.4305),('mEq/L',2)]:
  for (level,context,dose,bag,lo,hi),strength,convention in product([(.399,'iv',5,250,12,24),(.4,'iv',2,100,4,12),(.599,'iv',2,100,4,12),(.6,'iv',2,100,2,2),(.699,'iv',2,100,2,2),(.39,'sym',5,250,12,24),(.41,'sym',5,250,12,24)],[20,40],['add','final']):
   run(unit=unit,current=round(mult*level,8),mgContext=context,mgStock=strength,mgBag=convention)
   stock=dose/(strength/100)
   volume=bag+stock if convention=='add' else bag
   for h in sorted({lo,(lo+hi)/2,hi}):
    out=run(**({'kTime':h} if hi>lo else {}))[0]
    line=page.locator('#mgLine').inner_text()
    assert f'{dose} g' in line
    close(re.search(r'\(([\d.]+) mL final',line)[1],volume)
    close(re.search(r'([\d.]+) mL/h',line)[1],volume/h)
    close(re.search(r'([\d.]+)% w/v',out)[1],dose*100/volume,.000501)
    checks['Mg routine and stable']+=1
  blocked(current=round(.7*mult,8),mgContext='iv')
 for (event,dose,lo,hi),strength,bag,fluid in product([('rhythm',1,7,10),('shock',2,14,15),('tdp',2,14,60)],[20,40],[50,100],['ns','d5']):
  run(unit='mmol/L',current=.3,mgContext='urgent',mgEvent=event,mgStock=strength,mgVolume=bag,mgFluid=fluid)
  for minutes in range(lo,hi+1):
   out,line,*_=run(kTime=minutes)
   volume=bag+dose/(strength/100)
   close(re.search(r'([\d.]+) mL/h',line)[1],volume*60/minutes)
   assert f'{minutes} min' in line and dose*60/minutes<=9
   checks['Mg emergency']+=1
 assert not errors,errors
 print(checks,'total',sum(checks.values()))
 b.close()
