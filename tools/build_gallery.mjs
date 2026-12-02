// Optional, independently prepared public gallery generator. Run with Node.js 18+ from repository root.
// All values are synthetic and match the public demo scenario; no private data is used.
import {mkdirSync,writeFileSync} from "node:fs";
import {dirname} from "node:path";
function gallery() {
  const bg="#ffffff", ink="#20303b", grid="#e3e8ec", blue="#176b91", green="#177f72", amber="#d18022";
  const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
  const header=(title,sub)=>`<svg xmlns="http://www.w3.org/2000/svg" width="840" height="400" viewBox="0 0 840 400"><rect width="840" height="400" fill="${bg}"/><g font-family="Arial, Helvetica, sans-serif" fill="${ink}"><text x="32" y="34" font-size="21" font-weight="bold">${esc(title)}</text><text x="32" y="57" font-size="13" fill="#62717b">${esc(sub)}</text>`;
  const T=(x,y,s,size=13,extra="")=>`<text x="${x}" y="${y}" font-size="${size}" ${extra}>${esc(s)}</text>`;
  const L=(x1,y1,x2,y2,c=grid,w=1,extra="")=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}" ${extra}/>`;
  const path=(p,c,w=3,extra="")=>`<polyline points="${p.map(q=>q.map(v=>v.toFixed(2)).join(",")).join(" ")}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" ${extra}/>`;
  let s=header("Coverage-aware reporting","Independent synthetic example • not a field measurement");
  const X=x=>85+(x+1)*335,Y=d=>305-d*330, pts=Array.from({length:101},(_,i)=>[-1+i*.02,Math.max(0,.6*(1-Math.abs(-1+i*.02)))]);
  for(let d=0;d<=.60001;d+=.2){s+=L(85,Y(d),755,Y(d))+T(72,Y(d)+4,d.toFixed(1),12,'text-anchor="end"');}
  for(let x=-1;x<=1.00001;x+=.5){s+=L(X(x),107,X(x),305)+T(X(x),325,x.toFixed(1),12,'text-anchor="middle"');}
  s+=`<polygon points="${[ [X(-1),Y(0)],...pts.map(([x,d])=>[X(x),Y(d)]),[X(1),Y(0)]].map(p=>p.join(",")).join(" ")}" fill="#dcecf4"/>`;
  s+=`<rect x="${X(-1)}" y="107" width="${X(-.34)-X(-1)}" height="198" fill="#f3d9b4" opacity=".65"/>`;
  s+=path(pts.map(([x,d])=>[X(x),Y(d)]),blue,3)+path(pts.filter(([x])=>x>=-.35).map(([x,d])=>[X(x),Y(d)]),green,4,'stroke-dasharray="7 5"');
  s+=L(X(-.34),107,X(-.34),305,amber,2,'stroke-dasharray="5 5"')+L(85,305,755,305,ink)+L(85,107,85,305,ink);
  s+=T(420,349,"Lateral position (m)",13,'text-anchor="middle"')+T(24,206,"Depth (m)",13,'transform="rotate(-90 24 206)" text-anchor="middle"');
  s+=T(111,93,"Missing bank-side observations",13,'fill="#a65c13"')+T(472,93,"Full profile: 0.60 m²",14,'font-weight="bold" fill="#176b91"');
  s+=T(420,379,"67% observed span: measurement withheld by the illustrative gate",14,'text-anchor="middle" font-weight="bold" fill="#177f72"')+"</g></svg>";
  const profile=s;
  const rect=(cx,cy,a)=>[[-2,-1],[2,-1],[2,1],[-2,1]].map(([x,y])=>[cx+x*Math.cos(a)-y*Math.sin(a),cy+x*Math.sin(a)+y*Math.cos(a)]);
  const edges=p=>p.map((a,i)=>[a,p[(i+1)%p.length]]);
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
  function distance(p,a,b){const v=[b[0]-a[0],b[1]-a[1]],z=[p[0]-a[0],p[1]-a[1]],t=Math.max(0,Math.min(1,dot(z,v)/dot(v,v)));return Math.hypot(z[0]-t*v[0],z[1]-t*v[1]);}
  const A=rect(0,0,0),B=a=>rect(4.5,1.6,a);
  function gap(a,b){let separate=false;for(const p of [a,b])for(const [u,v] of edges(p)){const n=[-(v[1]-u[1]),v[0]-u[0]],ap=a.map(q=>dot(q,n)),bp=b.map(q=>dot(q,n));if(Math.max(...ap)<Math.min(...bp)-1e-10||Math.max(...bp)<Math.min(...ap)-1e-10)separate=true;}if(!separate)return 0;return Math.min(...a.flatMap(p=>edges(b).map(([u,v])=>distance(p,u,v))),...b.flatMap(p=>edges(a).map(([u,v])=>distance(p,u,v))));}
  const values=Array.from({length:91},(_,i)=>[i,gap(A,B(i*Math.PI/180))]);const max=Math.ceil(Math.max(...values.map(v=>v[1]))*2)/2;
  s=header("Orientation changes physical clearance","Synthetic objects • centre separation remains 4.78 m");
  const U=d=>82+d/90*674,V=d=>307-d/max*210;
  for(let d=0;d<=max+.001;d+=.5)s+=L(82,V(d),756,V(d))+T(69,V(d)+4,d.toFixed(1),12,'text-anchor="end"');
  for(let d=0;d<=90;d+=15)s+=L(U(d),97,U(d),307)+T(U(d),327,d+"°",12,'text-anchor="middle"');
  s+=path(values.map(([a,g])=>[U(a),V(g)]),blue,3)+L(82,307,756,307,ink)+L(82,97,82,307,ink);
  for(const [a,g] of [values[0],values[90]]){s+=`<circle cx="${U(a)}" cy="${V(g)}" r="5" fill="${green}"/>`+T(U(a)+(a===0?12:-12),V(g)-10,g.toFixed(2)+" m",14,`text-anchor="${a===0?"start":"end"}" font-weight="bold"`);}
  s+=T(420,352,"Object B heading (degrees)",13,'text-anchor="middle"')+T(24,201,"Boundary gap (m)",13,'transform="rotate(-90 24 201)" text-anchor="middle"')+T(420,378,"Known dimensions and poses; no image inference or safety claim.",13,'text-anchor="middle" fill="#62717b"')+"</g></svg>";
  const sweep=s;
  s=header("Metric placement on held-out correspondences","Synthetic least-squares similarity alignment • 24 fit pairs, 56 held-out pairs");
  const lg=x=>Math.log10(x);const lx=x=>210+(lg(x)+3)/4*550;
  for(const tick of [.001,.01,.1,1,10])s+=L(lx(tick),105,lx(tick),289)+T(lx(tick),313,String(tick),12,'text-anchor="middle"');
  for(const [label,v,y,col] of [["Identity assumption",4.687491226740343,142,amber],["After alignment",.007823792472447777,227,green]]){s+=T(32,y+21,label,14,'font-weight="bold"')+`<rect x="${lx(.001)}" y="${y}" width="${lx(v)-lx(.001)}" height="35" rx="3" fill="${col}"/>`+T(lx(v)-8,y-8,v>=1?v.toFixed(3)+" m":(v*1000).toFixed(1)+" mm",15,'font-weight="bold" text-anchor="end"');}
  s+=T(485,345,"Held-out 3D RMSE (m, logarithmic scale)",13,'text-anchor="middle"')+T(420,377,"Artificial control-point experiment, not real-world reconstruction accuracy.",13,'text-anchor="middle" fill="#62717b"')+"</g></svg>";
  const alignment=s;
  // Dependency-free indexed GIF with frequent LZW clear codes; fixed-width codes.
  const W=320,H=176,bytes=[];const ascii=t=>Array.from(t,c=>c.charCodeAt(0)),u16=n=>[n&255,n>>8&255];
  bytes.push(...ascii("GIF89a"),...u16(W),...u16(H),0xF2,0,0,255,255,255,225,231,236,32,48,59,23,107,145,23,127,114,209,128,34,245,237,221,210,232,240);
  bytes.push(0x21,0xff,11,...ascii("NETSCAPE2.0"),3,1,0,0,0);
  const cx=x=>Math.round(75+x*31),cy=y=>Math.round(102-y*31);
  for(const deg of [...Array.from({length:13},(_,i)=>i*7.5),...Array.from({length:11},(_,i)=>82.5-i*7.5)]){
    const pix=new Uint8Array(W*H);
    const set=(x,y,c)=>{if(x>=0&&x<W&&y>=0&&y<H)pix[y*W+x]=c;};
    function line(x0,y0,x1,y1,c,width=1){x0=Math.round(x0);y0=Math.round(y0);x1=Math.round(x1);y1=Math.round(y1);let dx=Math.abs(x1-x0),sx=x0<x1?1:-1,dy=-Math.abs(y1-y0),sy=y0<y1?1:-1,e=dx+dy;while(true){for(let i=0;i<width;i++)for(let j=0;j<width;j++)set(x0+i,y0+j,c);if(x0===x1&&y0===y1)break;const z=2*e;if(z>=dy){e+=dy;x0+=sx;}if(z<=dx){e+=dx;y0+=sy;}}}
    for(let i=-2;i<=7;i++)line(cx(i),14,cx(i),159,1);
    for(let i=-1;i<=3;i++)line(8,cy(i),310,cy(i),1);
    const b=B(deg*Math.PI/180);for(const [p,col] of [[A,3],[b,4]])for(const [u,v] of edges(p))line(cx(u[0]),cy(u[1]),cx(v[0]),cy(v[1]),col,3);
    line(cx(0),cy(0),cx(4.5),cy(1.6),5);for(const [x,y] of [[0,0],[4.5,1.6]])for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)set(cx(x)+i,cy(y)+j,2);
    // small clearance bar, fixed scale 0–2 m
    for(let x=16;x<304;x++)for(let y=165;y<171;y++)set(x,y,1);
    for(let x=16;x<16+Math.min(288,gap(A,b)/2*288);x++)for(let y=165;y<171;y++)set(x,y,4);
    bytes.push(0x21,0xf9,4,0x04,...u16(12),0,0,0x2c,0,0,0,0,...u16(W),...u16(H),0,3);
    const codes=[];let acc=0,bits=0;const emit=c=>{acc|=c<<bits;bits+=4;if(bits>=8){codes.push(acc&255);acc>>=8;bits-=8;}};
    for(let i=0;i<pix.length;i+=5){emit(8);for(let j=i;j<Math.min(i+5,pix.length);j++)emit(pix[j]);}emit(9);if(bits)codes.push(acc&255);
    for(let i=0;i<codes.length;i+=255){const a=codes.slice(i,i+255);bytes.push(a.length,...a);}bytes.push(0);
  }
  bytes.push(0x3b);
  return {"assets/demos/profile-coverage.svg":profile,"assets/demos/clearance-sweep.svg":sweep,"assets/demos/metric-error.svg":alignment,"assets/demos/vehicle-orientation.gif":Uint8Array.from(bytes)};
}
for (const [path, content] of Object.entries(gallery())) { mkdirSync(dirname(path), {recursive:true}); writeFileSync(path, content); }
