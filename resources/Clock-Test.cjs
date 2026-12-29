// Run with node resources/Clock-Test.cjs from the extracted kit.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const env={performance:{now:()=>0},requestAnimationFrame:f=>env.next=f,cancelAnimationFrame(){},matchMedia:()=>({matches:false})};
vm.runInNewContext(fs.readFileSync(__dirname+'/Motion.js','utf8'),env);
let p,reduce=false;
const c=env.filmClock({draw:x=>p=x,seconds:[1,2,1],reduce:()=>reduce});
assert.equal(p,0);c.go(3);env.next(2000);assert.equal(p,1.5);
const stale=env.next;c.go(0);stale(4000);assert.equal(p,1.5);
env.next(1000);assert.equal(p,1);env.next(2000);assert.equal(p,0);
c.seek(2.5);assert.equal(p,2.5);c.go(3);env.next(550);assert.equal(p,3);
reduce=true;c.go(0);assert.equal(p,0);c.go(99);assert.equal(p,3);
console.log('Forward, reverse, interrupted, fractional and reduced motion checks passed.');
