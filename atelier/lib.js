const W=1080,H=1920,c=document.getElementById('c');let x=c.getContext('2d');
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),pr=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const oC=k=>1-Math.pow(1-k,3),iO=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,oB=k=>{const s=1.9;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
const fr=(n,d=2)=>n.toFixed(d).replace('.',',');const sp=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,' ');
let FONT='Anton',WT='';
function T(s,px,py,size,col,o={}){x.save();x.font=`${o.w??WT} ${size}px "${o.f||FONT}"`;x.textAlign=o.a||'left';x.textBaseline='alphabetic';if(o.max){const w=x.measureText(s).width;if(w>o.max)x.font=`${o.w??WT} ${size*o.max/w}px "${o.f||FONT}"`}if(o.st){x.lineJoin='round';x.lineWidth=o.sw||12;x.strokeStyle=o.st;x.strokeText(s,px,py)}x.fillStyle=col;x.fillText(s,px,py);x.restore()}
function rr(a,b,w,h,r){x.beginPath();x.roundRect(a,b,w,h,r)}
function at(px,py,rot,s,f){x.save();x.translate(px,py);x.rotate(rot);x.scale(s,s);f();x.restore()}
function run(S,SC,trans){return t=>{let i=0;while(i<S.length-1&&t>=SC[i+1])i++;const lt=t-SC[i],D=trans?.d??.34;if(i>0&&lt<D&&trans)trans.f(()=>S[i-1](SC[i]-SC[i-1]-.001),()=>S[i](lt),lt/D,i);else S[i](lt)}}
