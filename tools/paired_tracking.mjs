// Independently authored AI-assisted synthetic visualization. No external data or private code.
import {writeFileSync,mkdirSync} from "node:fs";
import {join} from "node:path";
function renderDemo() {
  const W=520,H=232,N=64,FPS=8,SW=248,SH=172, ox=[8,264],oy=35;
  const palette=["#101c2a","#233648","#d9e8ef","#71869a","#667e66","#899582","#485361","#d6d3bc","#c3cfd5","#b6c4c9","#304454","#c78b4b","#5e9fbd","#d2bd86","#22333d","#385776","#14233c","#222b52","#352d68","#695078","#b67a79","#ebaa76","#fff1ad","#75e2ac","#64d7fb","#ffcf70","#e3edf2","#7d9bb2","#365564","#a9b8c2","#293e50","#151d35"];
  const font={
    A:"01110 10001 10001 11111 10001 10001 10001",B:"11110 10001 10001 11110 10001 10001 11110",C:"01111 10000 10000 10000 10000 10000 01111",D:"11110 10001 10001 10001 10001 10001 11110",E:"11111 10000 10000 11110 10000 10000 11111",F:"11111 10000 10000 11110 10000 10000 10000",G:"01111 10000 10000 10111 10001 10001 01111",H:"10001 10001 10001 11111 10001 10001 10001",I:"11111 00100 00100 00100 00100 00100 11111",J:"00111 00010 00010 00010 10010 10010 01100",K:"10001 10010 10100 11000 10100 10010 10001",L:"10000 10000 10000 10000 10000 10000 11111",M:"10001 11011 10101 10101 10001 10001 10001",N:"10001 11001 10101 10011 10001 10001 10001",O:"01110 10001 10001 10001 10001 10001 01110",P:"11110 10001 10001 11110 10000 10000 10000",Q:"01110 10001 10001 10001 10101 10010 01101",R:"11110 10001 10001 11110 10100 10010 10001",S:"01111 10000 10000 01110 00001 00001 11110",T:"11111 00100 00100 00100 00100 00100 00100",U:"10001 10001 10001 10001 10001 10001 01110",V:"10001 10001 10001 10001 10001 01010 00100",W:"10001 10001 10001 10101 10101 11011 10001",X:"10001 10001 01010 00100 01010 10001 10001",Y:"10001 10001 01010 00100 00100 00100 00100",Z:"11111 00001 00010 00100 01000 10000 11111",
    "0":"01110 10001 10011 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110","2":"01110 10001 00001 00010 00100 01000 11111","3":"11110 00001 00001 01110 00001 00001 11110","4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 10000 11110 00001 00001 11110","6":"01110 10000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000","8":"01110 10001 10001 01110 10001 10001 01110","9":"01110 10001 10001 01111 00001 00001 01110","-":"00000 00000 00000 11111 00000 00000 00000",".":"00000 00000 00000 00000 00000 00110 00110",":":"00000 00110 00110 00000 00110 00110 00000","/":"00001 00010 00010 00100 01000 01000 10000"};
  const surface=(w,h,c=0)=>({w,h,p:new Uint8Array(w*h).fill(c)});
  const set=(s,x,y,c)=>{x=Math.round(x);y=Math.round(y);if(x>=0&&x<s.w&&y>=0&&y<s.h)s.p[y*s.w+x]=c};
  function rect(s,x,y,w,h,c){x=Math.round(x);y=Math.round(y);w=Math.round(w);h=Math.round(h);for(let j=Math.max(0,y);j<Math.min(s.h,y+h);j++){const a=Math.max(0,x),b=Math.min(s.w,x+w);if(b>a)s.p.fill(c,j*s.w+a,j*s.w+b)}}
  function line(s,x0,y0,x1,y1,c,width=1){x0=Math.round(x0);y0=Math.round(y0);x1=Math.round(x1);y1=Math.round(y1);let dx=Math.abs(x1-x0),sx=x0<x1?1:-1,dy=-Math.abs(y1-y0),sy=y0<y1?1:-1,err=dx+dy;for(;;){rect(s,x0-Math.floor(width/2),y0-Math.floor(width/2),width,width,c);if(x0===x1&&y0===y1)break;const e=2*err;if(e>=dy){err+=dy;x0+=sx}if(e<=dx){err+=dx;y0+=sy}}}
  function outline(s,x,y,w,h,c){line(s,x,y,x+w,y,c);line(s,x+w,y,x+w,y+h,c);line(s,x+w,y+h,x,y+h,c);line(s,x,y+h,x,y,c)}
  function label(s,x,y,t,c=2,scale=1){for(const ch of t.toUpperCase()){const glyph=font[ch];if(glyph){glyph.split(" ").forEach((row,j)=>[...row].forEach((v,i)=>{if(v==="1")rect(s,x+i*scale,y+j*scale,scale,scale,c)}))}x+=6*scale}}
  function background(thermal){const s=surface(SW,SH,thermal?17:4);
    rect(s,0,23,SW,126,thermal?18:5);rect(s,0,30,SW,112,thermal?16:6);
    line(s,0,31,SW-1,31,thermal?19:8,2);line(s,0,141,SW-1,141,thermal?19:8,2);
    for(let x=0;x<SW;x+=25){rect(s,x,84,14,2,thermal?19:7)}
    for(let x=8;x<SW;x+=43){rect(s,x,2,31,17,thermal?31:10);rect(s,x+2,3,27,11,thermal?18:3)}
    for(let x=13;x<SW;x+=39){rect(s,x,154,23,15,thermal?31:10);rect(s,x+3,156,17,9,thermal?18:15)}
    for(let y=39;y<140;y+=8)rect(s,224,y,14,4,thermal?19:9);
    return s}
  function vehicles(f){return [
    {key:"a",x:20+2.55*f,y:58+Math.round(3*Math.sin(f/12)),w:28,h:14,c:11,dir:1},
    {key:"b",x:80+1.85*f,y:111,w:25,h:13,c:12,dir:1},
    {key:"c",x:214-2.85*f,y:80-Math.round(3*Math.sin(f/15)),w:32,h:15,c:13,dir:-1}
  ]}
  function car(s,v,thermal){const x=Math.round(v.x-v.w/2),y=Math.round(v.y-v.h/2);
    if(!thermal){rect(s,x+2,y+2,v.w,v.h,14);rect(s,x,y,v.w,v.h,v.c);rect(s,x+3,y+1,v.w-6,v.h-2,v.c);rect(s,x+8,y+2,v.w-16,v.h-4,15);rect(s,x+9,y+3,v.w-18,v.h-6,9);rect(s,x+3,y+1,3,v.h-2,14);rect(s,x+v.w-6,y+1,3,v.h-2,14)}
    else{rect(s,x+2,y,v.w-4,v.h,20);rect(s,x,y+2,v.w,v.h-4,21);rect(s,x+5,y+2,v.w-10,v.h-4,20);rect(s,v.dir===1?x+v.w-7:x+2,y+3,5,v.h-6,22)}
  }
  // Connected components on the rendered thermal image, not simulator bounding boxes.
  function detect(s){const visited=new Uint8Array(s.p.length),out=[];for(let i=0;i<s.p.length;i++){
    if(visited[i]||s.p[i]<20||s.p[i]>22)continue;
    let q=[i],n=0,minX=s.w,minY=s.h,maxX=-1,maxY=-1;visited[i]=1;
    for(let k=0;k<q.length;k++){const a=q[k],x=a%s.w,y=Math.floor(a/s.w);n++;minX=Math.min(minX,x);maxX=Math.max(maxX,x);minY=Math.min(minY,y);maxY=Math.max(maxY,y);
      for(const [xx,yy] of [[x-1,y],[x+1,y],[x,y-1],[x,y+1]])if(xx>=0&&xx<s.w&&yy>=0&&yy<s.h){const z=yy*s.w+xx;if(!visited[z]&&s.p[z]>=20&&s.p[z]<=22){visited[z]=1;q.push(z)}}}
    if(n>=40)out.push({x:(minX+maxX)/2,y:(minY+maxY)/2,box:[minX,minY,maxX-minX+1,maxY-minY+1]});
  }return out}
  const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
  let tracks=[],nextId=1,frames=[],matches=0,expected=0,idSwitches=0,previous=new Map(),detected=0;
  function update(dets){const edges=[];tracks.forEach((t,i)=>dets.forEach((d,j)=>{const p={x:t.x+t.vx,y:t.y+t.vy};const d0=dist(p,d);if(d0<=16)edges.push({i,j,d:d0})}));edges.sort((a,b)=>a.d-b.d||a.i-b.i||a.j-b.j);
    const usedT=new Set(),usedD=new Set(),out=[];
    for(const e of edges){if(usedT.has(e.i)||usedD.has(e.j))continue;const t=tracks[e.i],d=dets[e.j];out.push({...d,id:t.id,vx:d.x-t.x,vy:d.y-t.y,trail:[...t.trail,[d.x,d.y]].slice(-16)});usedT.add(e.i);usedD.add(e.j)}
    dets.forEach((d,j)=>{if(!usedD.has(j))out.push({...d,id:nextId++,vx:0,vy:0,trail:[[d.x,d.y]]})});tracks=out;return out
  }
  function overlay(s,t){const c=23+(t.id-1)%3;for(let i=1;i<t.trail.length;i++)line(s,...t.trail[i-1],...t.trail[i],c,1);const [x,y,w,h]=t.box;outline(s,x-2,y-2,w+3,h+3,c);rect(s,x-2,y-12,32,9,0);label(s,x,y-11,"ID "+String(t.id).padStart(2,"0"),c)}
  function blit(dst,src,x,y){for(let j=0;j<src.h;j++)dst.p.set(src.p.subarray(j*src.w,(j+1)*src.w),(j+y)*dst.w+x)}
  for(let f=0;f<N;f++){const rgb=background(false),thermal=background(true),truth=vehicles(f);truth.forEach(v=>{car(rgb,v,false);car(thermal,v,true)});
    const dets=detect(thermal),ts=update(dets);detected+=dets.length;expected+=truth.length;
    const matched=new Set();for(const v of truth){const t=ts.filter(t=>!matched.has(t.id)).sort((a,b)=>dist(a,v)-dist(b,v))[0];if(t&&dist(t,v)<=4){matched.add(t.id);matches++;if(previous.has(v.key)&&previous.get(v.key)!==t.id)idSwitches++;previous.set(v.key,t.id)}}
    ts.forEach(t=>{overlay(rgb,t);overlay(thermal,t)});const out=surface(W,H,0);
    label(out,8,7,"AUTODETECT / PAIRED TRACKING",2,2);label(out,8,24,"SIMULATED RGB",27);label(out,264,24,"SIMULATED THERMAL",27);blit(out,rgb,ox[0],oy);blit(out,thermal,ox[1],oy);
    label(out,8,215,"SYNTHETIC SCENE - NOT REAL FOOTAGE",25);label(out,326,215,"FRAME "+String(f+1).padStart(2,"0")+"/"+N+"  "+ts.length+" TRACKS",2);
    frames.push(out.p);
  }
  // GIF89a writer, fixed nine-bit LZW with early clears before width changes.
  const bytes=[];const u16=n=>{bytes.push(n&255,n>>8&255)};const ascii=s=>{for(const c of s)bytes.push(c.charCodeAt(0))};
  ascii("GIF89a");u16(W);u16(H);bytes.push(0xf7,0,0);
  for(let i=0;i<256;i++){const c=(palette[i]||"#000000").slice(1);bytes.push(parseInt(c.slice(0,2),16),parseInt(c.slice(2,4),16),parseInt(c.slice(4,6),16))}
  bytes.push(0x21,0xff,11);ascii("NETSCAPE2.0");bytes.push(3,1,0,0,0);
  function compress(p){const data=[];let acc=0,bits=0;const emit=c=>{acc|=c<<bits;bits+=9;while(bits>=8){data.push(acc&255);acc>>>=8;bits-=8}};
    let dict=new Map(),next=258;emit(256);let prefix=p[0];for(let i=1;i<p.length;i++){const v=p[i],key=prefix*256+v;const code=dict.get(key);if(code!==undefined){prefix=code;continue}emit(prefix);if(next<505)dict.set(key,next++);else{emit(256);dict=new Map();next=258}prefix=v}emit(prefix);emit(257);if(bits)data.push(acc&255);return data}
  for(let f=0;f<frames.length;f++){bytes.push(0x21,0xf9,4,0);u16(f%2===0?12:13);bytes.push(0,0,0x2c);u16(0);u16(0);u16(W);u16(H);bytes.push(0,8);const c=compress(frames[f]);for(let i=0;i<c.length;i+=255){const a=c.slice(i,i+255);bytes.push(a.length,...a)}bytes.push(0)}
  bytes.push(0x3b);
  return {gif:Uint8Array.from(bytes),metrics:{frames:N,fps:FPS,expected_detections:expected,detected,matched_detections:matches,id_switches:idSwitches,track_ids_created:nextId-1,scope:"Clean synthetic, perfectly registered image pair; thermal intensity segmentation and greedy motion association"}};
}
const out=process.argv[2]||"tracking-output";
mkdirSync(out,{recursive:true});
const {gif,metrics}=renderDemo();
writeFileSync(join(out,"paired-tracking.gif"),gif);
writeFileSync(join(out,"metrics.json"),JSON.stringify(metrics,null,2)+"\n");
console.log(JSON.stringify(metrics,null,2));
if(metrics.detected!==metrics.expected_detections||metrics.matched_detections!==metrics.expected_detections||metrics.id_switches!==0)process.exitCode=1;
