const HEAD = __HEAD__;
const FX = __FX__;
function headAt(t){
  let a=HEAD[0], b=HEAD[HEAD.length-1];
  for(let i=0;i<HEAD.length-1;i++){ if(HEAD[i][0]<=t && HEAD[i+1][0]>=t){a=HEAD[i];b=HEAD[i+1];break;} }
  const k = b[0]>a[0] ? (t-a[0])/(b[0]-a[0]) : 0;
  const L=(i)=>a[i]+(b[i]-a[i])*k;
  const w=Math.max(120,L(4)-L(3));
  return {x:L(1), top:L(2), w:w, cy:L(2)+0.55*w};
}
const tl = gsap.timeline({paused:true});
const follow=(sel,s,d,fn)=>{ tl.to({p:0},{p:1,duration:d,ease:'none',onUpdate(){ const h=headAt(tl.time()); gsap.set(sel,fn(h)); }},s); };
const pad=n=>String(n).padStart(2,'0');

// initial states
gsap.set('#bladeline',{rotation:-22.6,scaleX:0,transformOrigin:'0% 50%'});
gsap.set('#panel',{x:420});
gsap.set(['#t1','#t2'],{x:-1000});

// ---- chrome
tl.to('#panel',{x:0,duration:0.45,ease:'expo.out'},0.05);
tl.to('#t1',{x:0,duration:0.35,ease:'expo.out'},0.0);
tl.to('#t2',{x:0,duration:0.35,ease:'expo.out'},0.1);
tl.to(['#t1','#t2'],{opacity:0,y:-30,duration:0.2,ease:'power2.in'},2.35);
FX.forEach((f,i)=>{
  const s=f[1];
  tl.to('#phl',{y:i*30,duration:0.2,ease:'power3.out'},s);
  tl.to('#it'+i,{opacity:1,color:'#111111',duration:0.12},s);
  if(i>0) tl.to('#it'+(i-1),{color:'#f2efe6',duration:0.12},s);
  tl.set('#pc',{textContent:pad(i+1)},s);
  if(f[3] && i<16){ tl.to('#panel',{autoAlpha:0,duration:0.04},s); tl.to('#panel',{autoAlpha:1,duration:0.08},f[2]); }
});
// panel stays hidden through press+tear+code (back-to-back)
tl.to('#panel',{autoAlpha:0,duration:0.04},19.2); tl.to('#panel',{autoAlpha:1,duration:0.1},21.95);

// ---- E1 live cursor
const box={x:330,y:330,w:40,h:40};
const drawBox=()=>{
  const {x,y,w,h}=box;
  gsap.set('#selbox',{attr:{x:x,y:y,width:w,height:h}});
  const pts=[[x,y],[x+w/2,y],[x+w,y],[x+w,y+h/2],[x+w,y+h],[x+w/2,y+h],[x,y+h],[x,y+h/2]];
  pts.forEach((p,i)=>gsap.set('#h'+i,{attr:{x:p[0]-8,y:p[1]-8}}));
  gsap.set('#dim',{x:x+w/2-85,y:y-56});
  gsap.set('#dimbg',{attr:{x:0,y:0}}); gsap.set('#dimt',{attr:{x:85,y:29}});
  document.getElementById('dimt').textContent=Math.round(w*0.6)+' × '+Math.round(h*0.6);
  gsap.set('#cur',{x:x+w-4,y:y+h-4});
};
gsap.set('#fxCursor svg',{opacity:0});
tl.to('#fxCursor svg',{opacity:1,duration:0.1},0.15);
tl.fromTo(box,{x:330,y:330,w:40,h:40},{x:250,y:120,w:560,h:1620,duration:0.75,ease:'power3.inOut',onUpdate:drawBox},0.25);
tl.to('#fxCursor svg',{opacity:0,duration:0.12},1.22);

// ---- E2 clone row
document.querySelectorAll('.cl').forEach((el,i)=>{
  const side=+el.dataset.side, k=+el.dataset.k;
  gsap.set(el,{x:side*k*210,y:-k*40,scale:1-0.14*k});
  tl.to(el,{opacity:1.0-0.12*k,duration:0.12},1.4+i*0.05);
  tl.to(el,{opacity:0,duration:0.12},2.38);
});

// ---- E3 day dial
const R=700;
const wedge=(a0,a1)=>{ if(a1-a0<=0.01) return 'M0 0Z'; const p=(a)=>[R*Math.sin(a*Math.PI/180),-R*Math.cos(a*Math.PI/180)];
  if(a1-a0>=359.9) return `M0 ${-R} A${R} ${R} 0 1 1 0 ${R} A${R} ${R} 0 1 1 0 ${-R}Z`;
  const [x0,y0]=p(a0),[x1,y1]=p(a1); return `M0 0 L${x0} ${y0} A${R} ${R} 0 ${a1-a0>180?1:0} 1 ${x1} ${y1}Z`; };
const dial={a0:0,a1:0};
const upd=()=>{ document.getElementById('dialwedge').setAttribute('d',wedge(dial.a0,dial.a1)); gsap.set('#dialhand',{rotation:dial.a1>=359.9?dial.a0:dial.a1,svgOrigin:'0 0'}); };
tl.fromTo(dial,{a0:0,a1:0},{a1:360,duration:0.4,ease:'power2.inOut',onUpdate:upd},2.6);
tl.fromTo('#dialface',{rotation:-40,svgOrigin:'0 0'},{rotation:0,svgOrigin:'0 0',duration:1.0,ease:'power2.out'},2.6);
tl.to(dial,{a0:360,duration:0.32,ease:'power2.in',onUpdate:upd},3.38);

// ---- E4 predict keys
gsap.set('#kb',{y:820});
tl.to('#kb',{y:0,duration:0.25,ease:'expo.out'},3.78);
const tys=[3.85,3.98,4.18,4.38,4.58];
tys.forEach((t,i)=>{ tl.set('#ty'+i,{opacity:1},t); if(i>0) tl.set('#ty'+(i-1),{opacity:0},t); });
tl.set('#ch0',{opacity:1},3.98); tl.set('#ch0',{opacity:0},4.38); tl.set('#ch1',{opacity:1},4.38);
const kp=[['k',412,20+78],['e',120,20],['y',279,20],['s',94,20+78]];
kp.forEach((k,i)=>{ const t=tys[i+1]; tl.set('#kpop',{textContent:k[0],x:k[1]-21,y:k[2]-60,opacity:1},t); tl.set('#kpop',{opacity:0},t+0.1); });
tl.to('#kb',{y:820,duration:0.2,ease:'power2.in'},4.68);

// ---- E5 orbit ring
const h5=headAt(4.9); gsap.set('.ringpos',{'--R':Math.round(Math.max(260,h5.w*1.45))+'px'});
follow(['#rbpos','#rfpos'],4.85,1.1,h=>({x:h.x,y:h.cy}));
gsap.set(['#rbpos','#rfpos'],{opacity:0});
tl.to(['#rbpos','#rfpos'],{opacity:1,duration:0.15},4.9);
tl.fromTo(['#rbspin','#rfspin'],{rotationY:60},{rotationY:-330,duration:1.1,ease:'power1.inOut'},4.85);
tl.to(['#rbpos','#rfpos'],{opacity:0,duration:0.12},5.8);

// ---- E6 post wall
tl.to('.tile',{opacity:1,duration:0.05,stagger:0.0011},6.02);
const wc={d:327,c:823};
tl.fromTo(wc,{d:327,c:823},{d:564,c:1711,duration:0.9,ease:'power1.in',onUpdate(){document.getElementById('wd').textContent=Math.round(wc.d);document.getElementById('wc').textContent=Math.round(wc.c).toLocaleString('en-US');}},6.05);
tl.to(['#wall','#wallday','#wallcnt'],{opacity:0,duration:0.1},6.98);

// ---- E7 letter dive
gsap.set('#divewrap',{transformOrigin:'415px 728px'});
tl.fromTo('#cream',{opacity:0},{opacity:1,duration:0.06},7.1);
tl.fromTo('#divewrap',{scale:0.55},{scale:1,duration:0.25,ease:'expo.out'},7.1);
tl.to('#divewrap',{scale:16,duration:0.4,ease:'expo.in'},7.5);
tl.to('#cream',{opacity:0,duration:0.12,ease:'power2.in'},7.8);

// ---- E8 comment drop
gsap.set('#cbox',{y:-400});
tl.to('#cbox',{y:0,duration:0.25,ease:'expo.out'},7.98);
tl.fromTo('#cdrop',{opacity:0,y:-300,scale:1.4},{opacity:1,y:-40,scale:1,duration:0.22,ease:'power2.in'},8.2);
tl.to('#cdrop',{y:215,x:-60,scale:0.24,transformOrigin:'0% 50%',duration:0.2,ease:'power2.in'},8.45);
tl.set('#cdrop',{opacity:0},8.65); tl.set('#cin',{opacity:0},8.65); tl.set('#cedit',{opacity:1},8.65);
tl.to('#cpost',{scale:0.85,duration:0.07,yoyo:true,repeat:1},8.9);
tl.to('#cbox',{y:-400,duration:0.2,ease:'power2.in'},9.0);
tl.fromTo('#cm1',{opacity:0,y:-40},{opacity:1,y:0,duration:0.22,ease:'back.out(2)'},9.1);
tl.fromTo('#cm2',{opacity:0,y:-40},{opacity:1,y:0,duration:0.22,ease:'back.out(2)'},9.35);
[['#cta1',9.0],['#cta2',9.6],['#cta3',10.15]].forEach(([s,t])=>tl.fromTo(s,{opacity:0,scale:0.4},{opacity:1,scale:1,duration:0.22,ease:'back.out(2.2)'},t));
tl.to(['#cm1','#cm2','#cta1','#cta2','#cta3'],{opacity:0,y:-20,duration:0.15,stagger:0.02},10.65);

// ---- E9 layer explode
const LZ={'#lyPlate':-260,'#lyBehind':-130,'#lyCut':0,'#lyFront':110,'#lyPanel':230,'#lyWave':350};
tl.to('#world',{rotationY:-34,rotationX:10,scale:0.74,duration:0.38,ease:'power3.out'},10.97);
Object.entries(LZ).forEach(([s,z])=>{ tl.to(s,{z:z,duration:0.38,ease:'power3.out'},10.97); tl.to(s,{z:0,duration:0.3,ease:'power3.in'},11.7); });
tl.set(['#lyPlate','#lyCut','#lyPanel'],{outline:'3px solid rgba(255,255,255,.7)'},10.97);
tl.set(['#lyPlate','#lyCut','#lyPanel'],{outline:'0px solid rgba(255,255,255,0)'},12.0);
tl.to(['#lxlabels','#lxtitle','#lxwave'],{opacity:1,duration:0.12},11.0);
tl.to(['#lxlabels','#lxtitle','#lxwave'],{opacity:0,duration:0.12},11.7);
tl.to('#world',{rotationY:0,rotationX:0,scale:1,duration:0.3,ease:'power3.in'},11.7);

// ---- E10 sketch words
gsap.set(['#paper','#fxSketch svg'],{x:-1080});
tl.to(['#paper','#fxSketch svg'],{x:0,duration:0.18,ease:'expo.out'},12.06);
tl.fromTo('#skA',{strokeDasharray:900,strokeDashoffset:900},{strokeDashoffset:0,duration:0.3,ease:'none'},12.12);
tl.fromTo('#skB',{strokeDasharray:2600,strokeDashoffset:2600},{strokeDashoffset:0,duration:0.38,ease:'power1.inOut'},12.2);
tl.to('#skB',{attr:{'fill-opacity':1},duration:0.2},12.55);
tl.fromTo('#skU',{strokeDasharray:1000,strokeDashoffset:1000},{strokeDashoffset:0,duration:0.2,ease:'power2.out'},12.6);
tl.to(['#paper','#fxSketch svg'],{x:1080,duration:0.16,ease:'power2.in'},12.8);

// ---- E11 blade slice
tl.to('#bladeline',{scaleX:1,duration:0.1,ease:'power4.out'},12.97);
tl.to('#bladecopy',{x:-22,y:-9,duration:0.06},13.03);
tl.to('#bladeline',{opacity:0,duration:0.12},13.15);
tl.to('#bladecopy',{x:0,y:0,duration:0.14,ease:'back.out(3)'},13.32);
tl.set('#bladecopy',{opacity:0},13.5);

// ---- E12 head stack
follow('#stackpos',13.75,1.1,h=>({x:Math.min(h.x-230,700),y:h.top+330}));
document.querySelectorAll('.tag').forEach((el,i)=>{
  const r=((i*37)%13)-6;
  tl.fromTo(el,{opacity:0,y:-700,rotation:r*3},{opacity:1,y:-(i+1)*46,rotation:r,duration:0.28,ease:'bounce.out'},13.8+i*0.06);
  const dir=i%2?1:-1;
  tl.to(el,{x:dir*(500+i*60),y:-500-i*40,rotation:dir*120,opacity:0,duration:0.3,ease:'power2.in'},14.5+i*0.015);
});

// ---- E13 rack focus
tl.to('#pblur',{opacity:1,duration:0.3,ease:'power2.inOut'},14.9);
tl.to('#lyPlate',{scale:1.04,duration:0.5,ease:'power2.inOut'},14.9);
tl.to('#pblur',{opacity:0,duration:0.3,ease:'power2.inOut'},15.6);
tl.to('#lyPlate',{scale:1,duration:0.3,ease:'power2.inOut'},15.6);

// ---- E14 banknote
tl.fromTo('#note',{opacity:0,scale:1.25},{opacity:1,scale:1,duration:0.16,ease:'expo.out'},16.0);
tl.to('#note',{scale:1.05,duration:0.85,ease:'none'},16.16);
const nn={v:1};
tl.fromTo(nn,{v:1},{v:174953,duration:0.65,ease:'expo.out',onUpdate(){document.getElementById('nn').textContent=Math.round(nn.v).toLocaleString('en-US');}},16.15);
tl.to('#note',{opacity:0,duration:0.06},16.99);

// ---- E15 voice note
tl.fromTo(['#vn','#vav'],{opacity:0,scale:0.6,transformOrigin:'90% 50%'},{opacity:1,scale:1,duration:0.2,ease:'back.out(2)'},17.08);
tl.fromTo('#vfill',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:0.85,ease:'none'},17.2);
tl.set('#vt',{textContent:'1'},17.5); tl.set('#vt',{textContent:'2'},17.8);
tl.fromTo('#vdel',{opacity:0,y:10},{opacity:1,y:0,duration:0.12},17.7);
tl.fromTo('#vtag',{opacity:0,scale:0.5},{opacity:1,scale:1,duration:0.15,ease:'back.out(2)'},17.8);
tl.to(['#vn','#vav','#vdel','#vtag'],{opacity:0,duration:0.1},18.08);

// ---- E16 impact frame
tl.fromTo('#impflash',{opacity:1},{opacity:0,duration:0.1},18.2);
tl.fromTo('#spokes',{scale:1.15,transformOrigin:'540px 820px'},{scale:1,duration:0.9,ease:'none'},18.2);
tl.fromTo('#imptxt',{scale:1.9,opacity:0},{scale:1,opacity:1,duration:0.09,ease:'power4.in'},18.3);
tl.to('#impwrap',{keyframes:[{x:-18,y:8,duration:0.03},{x:14,y:-10,duration:0.03},{x:-8,y:6,duration:0.03},{x:0,y:0,duration:0.03}]},18.39);

// ---- E17 press front + E18 paper tear
tl.fromTo('#press',{rotation:540,scale:0.05},{rotation:0,scale:1,duration:0.42,ease:'power3.out'},19.2);
tl.set('#press',{backgroundColor:'rgba(0,0,0,0)'},20.5);
tl.to('#hL',{x:-780,rotation:-14,y:120,duration:0.42,ease:'power2.in'},20.5);
tl.to('#hR',{x:780,rotation:14,y:120,duration:0.42,ease:'power2.in'},20.5);

// ---- E19 code body
tl.fromTo('#fxCode video',{opacity:0},{opacity:1,duration:0.05},21.0);
tl.to('#fxCode video',{opacity:0,duration:0.08},21.86);

// ---- ending
tl.to('#phl',{opacity:0,duration:0.15},22.3);
tl.to('.it',{opacity:1,color:'#f2efe6',duration:0.2,stagger:0.02},22.3);
tl.to('#pbtn',{scale:1.12,duration:0.18,yoyo:true,repeat:5,ease:'power1.inOut',transformOrigin:'0% 50%'},22.8);
tl.fromTo('#e1',{opacity:0,scale:0.4},{opacity:1,scale:1,duration:0.22,ease:'back.out(2.2)'},22.4);
tl.fromTo('#e2',{opacity:0,scale:0.4},{opacity:1,scale:1,duration:0.22,ease:'back.out(2.2)'},22.75);
[['#fxClone',1.35,2.55],['#fxDive',7.1,7.95],['#fxBlade',12.95,13.75],['#fxPress',19.2,20.95],['#fxCode',21.0,21.95]].forEach(([s,a,b])=>{tl.set(s,{opacity:1},a);tl.set(s,{opacity:0},b);});
window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
