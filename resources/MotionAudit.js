// Inject once per page. Sample after each settled quarter step in Review.py.
() => {
 const ids=new WeakMap(), samples=[];
 let serial=0;
 window.sampleMotion=()=>{
  const frame=new Map();
  for(const node of document.querySelectorAll('[data-motion-id]')){
   if(node.closest('nav,button,aside'))continue;
   let alpha=1;
   for(let p=node;p;p=p.parentElement){
    const c=getComputedStyle(p);
    alpha*=Number(c.opacity);
    if(c.display==='none'||c.visibility==='hidden')alpha=0;
   }
   if(alpha<.25)continue;
   const {left,top,right,bottom,width:w,height:h}=node.getBoundingClientRect();
   if(Math.min(w,h)<3 || right<=0 || bottom<=0 || left>=innerWidth || top>=innerHeight)continue;
   if(!ids.has(node))ids.set(node,++serial);
   frame.set(ids.get(node),{name:node.dataset.motionId,w,h,x:left+w/2,y:top+h/2});
  }
  samples.push(frame);
 };
 window.motionReport=()=>{
  const moves=[];
  for(let i=0;i+4<samples.length;i+=4){
   const tracks=[];
   for(const [key,a] of samples[i]){
    const seq=samples.slice(i,i+5).map(s=>s.get(key));
    if(seq.some(p=>!p||p.name!==a.name))continue;
    const b=seq[4], ratio=(x,y)=>Math.max(x/y,y/x);
    const dist=(p,q)=>Math.hypot((p.x-q.x)/innerWidth,(p.y-q.y)/innerHeight);
    const scale=(p,q)=>Math.max(ratio(p.w,q.w),ratio(p.h,q.h));
    // Require a real intermediate pose, so instant swaps don't count.
    if(!seq.slice(1,4).some(p=>[a,b].every(q=>dist(p,q)>.012||scale(p,q)>1.05)))continue;
    const travel=dist(a,b), resize=scale(a,b);
    if(travel<.08&&resize<1.25)continue;
    tracks.push({subject:a.name,travel:+travel.toFixed(3),resize:+resize.toFixed(2),
      zoom:Math.min(b.w/a.w,b.h/a.h)>=1.5||Math.max(b.w/a.w,b.h/a.h)<=2/3});
   }
   moves.push({from:i/4,to:i/4+1,tracks});
  }
  return {moves,zoom:moves.some(m=>m.tracks.some(t=>t.zoom)),body:moves.some(m=>m.from>0&&m.tracks.length>0)};
 };
}
