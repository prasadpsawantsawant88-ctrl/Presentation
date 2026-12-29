/* Inline this file before your scene code. Each integer is a shot.
   draw(position) must be deterministic including backwards and fractional seeks. */
function filmClock({draw,seconds,first=0,report=()=>{},reduce=()=>matchMedia('(prefers-reduced-motion: reduce)').matches}){
 const times=[0];
 for(const s of seconds){
  if(!(s>0&&Number.isFinite(s)))throw Error('Supply a positive duration per transition');
  times.push(times.at(-1)+s*1000)
 }
 const clamp=x=>Math.max(0,Math.min(seconds.length,x));
 let pos=first,target=first,id=0,token=0;
 function time(x){const k=Math.floor(x);return times[k]+(x-k)*(seconds[k]||0)*1000}
 function paint(x){pos=x;draw(x);report(x,target)}
 function seek(x){token++;cancelAnimationFrame(id);target=clamp(x);paint(target)}
 function go(x){
  target=clamp(x);
  if(reduce()||Math.abs(pos-target)<.00001)return seek(target);
  const run=++token,base=performance.now(),a=time(pos),b=time(target);
  cancelAnimationFrame(id);
  function frame(now){
   if(run!==token)return;
   const delta=Math.max(0,now-base);
   if(delta>=Math.abs(b-a)){paint(target);return}
   const t=a+Math.sign(b-a)*delta;
   let k=0;while(k<seconds.length-1&&times[k+1]<=t)k++;
   paint(k+(t-times[k])/(seconds[k]*1000));
   if(run===token)id=requestAnimationFrame(frame)
  }
  frame(base)
 }
 seek(first);
 return {seek,go,get position(){return pos},get target(){return target},last:seconds.length}
}
function phase(x,a,b){const p=Math.min(1,Math.max(0,(x-a)/(b-a)));return p*p*(3-2*p)}
function mix(a,b,t){return a+(b-a)*t}
