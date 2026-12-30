#!/usr/bin/env python3
"""Validates, builds and plays every template. Needs playwright. Screenshots go to ./check/."""
import pathlib, subprocess, sys, tempfile
root = pathlib.Path(__file__).resolve().parent.parent
def run(*a): subprocess.run([sys.executable, *map(str, a)], cwd=root, check=True)
with tempfile.TemporaryDirectory() as tmp:
    for deck in sorted((root / "templates").glob("*.json")):
        run("engine/validate.py", deck)
        out = pathlib.Path(tmp) / f"{deck.stem}.html"
        run("engine/build.py", deck, out)
        r = subprocess.run([sys.executable, "engine/check.py", str(out), str(root / "check" / deck.stem)], cwd=root, capture_output=True, text=True)
        print(r.stdout, end="")
        if r.returncode or "Errors: none" not in r.stdout: print(r.stderr); sys.exit(f"{deck.name} failed")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1280, "height": 720})
    errors = []; page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((root / "engine/engine.html").as_uri())
    page.click("#load")
    page.fill("#json", (root / "templates/pitch.json").read_text(encoding="utf-8"))
    page.click("#build"); page.click("#silent"); page.wait_for_timeout(7000)
    for key in ["ArrowRight", "ArrowRight", "ArrowLeft", "End", "Home", "n", "r"]:
        page.keyboard.press(key); page.wait_for_timeout(400)
    if errors: sys.exit(f"Player errors: {errors}")
print("All templates passed")

# Exercise the real player, including endpoints and halfway geometry.
with sync_playwright() as p:
    page=p.chromium.launch().new_page(viewport={"width":1280,"height":720})
    page.goto((root/"engine/engine.html").as_uri())
    page.evaluate("""async () => {
      await document.fonts.ready;
      const check=(ok,msg)=>{if(!ok)throw Error(msg)};
      check([...document.fonts].some(f=>f.family==='KitOswald'),'Missing embedded face');
      await document.fonts.load('900 50px KitOswald');
      deck={theme:{name:'ivory'},scenes:[]};
      check(background(undefined)===theme().bg,'Missing background must follow theme');
      const layer=(kind,values,labels)=>({id:'sales',type:'chart',kind,values,labels});
      const use=(a,b)=>{deck=validate({scenes:[a,b].map(item=>({layers:[item]}))});};
      for(const kind of ['bar','hbar','line']){
        const row=kind==='hbar',line=kind==='line';
        const a=layer(kind,[-20,20],['A','B']);
        const b=layer(kind,line?[20,40]:[40,20],line?['A','B']:['B','A']);
        use(a,b);
        const m=morph(0,1);world.replaceChildren(m.root);
        const group=world.querySelector('[data-key="A"]'),mark=group.firstElementChild;
        const value=k=>Number(mark.getAttribute(k)),len=row?'width':'height',axis=row?'x':'y';
        m.set(0);
        const start=value(line?'cy':axis),other=world.querySelector('[data-key="B"]').firstElementChild;
        if(!line)check(row?start<+other.getAttribute(axis):start>+other.getAttribute(axis),'opposite sides of zero');
        m.set(.5);
        const mid=value(line?'cy':len);
        check(line||mid<.001,'sign change crosses zero');
        m.set(1);
        check(group===world.querySelector('[data-key="A"]'),'lost keyed group');
        if(line)check(start>mid&&mid>value('cy'),'line did not interpolate');
        else check(value(len)>0&&value(row?'y':'x')>+other.getAttribute(row?'y':'x'),'rank transition');
        m.set(0);check(value(line?'cy':axis)===start,'reverse failed');
      }
      use(layer('bar',[1],['A']),layer('line',[5,8],['B','C']));
      deckAPI.frame(1,0);
      check(world.querySelector('.gy').closest('.L').style.opacity==='1','old chart missing at start');
      for(const bad of [layer('donut',[-2,4],['A','B']),layer('bar',[null],['A'])]){
        let rejected=false;try{validate({scenes:[{layers:[bad]}]})}catch{rejected=true}
        check(rejected,'invalid data accepted')
      }
    }""")
print("Signed bars, rank changes, keyed lines, chart replacement and validation passed")
