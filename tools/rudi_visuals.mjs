// Original conceptual RUDI illustrations for the public portfolio.
// All scene geometry, points and measurements are synthetic.
export function rudiVisuals() {
  const ink="#183047", muted="#52677a", blue="#1876a0", teal="#168b86", orange="#db8737";
  const xml=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  const start=(w,h,title,desc)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img"><title>${xml(title)}</title><desc>${xml(desc)}</desc><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#f8fbfd"/><stop offset="1" stop-color="#eaf2f7"/></linearGradient><linearGradient id="bank" x2="0" y2="1"><stop stop-color="#a6b897"/><stop offset="1" stop-color="#6f8e71"/></linearGradient><linearGradient id="wall" x2="0" y2="1"><stop stop-color="#829c83"/><stop offset="1" stop-color="#526f61"/></linearGradient><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto-start-reverse"><path d="M0 0 L6 3 L0 6Z" fill="#62788a"/></marker></defs><rect width="${w}" height="${h}" rx="16" fill="url(#sky)"/><g font-family="Arial, Helvetica, sans-serif" fill="${ink}">`;
  const end="</g></svg>\n";
  const T=(x,y,s,size=16,extra="")=>`<text x="${x}" y="${y}" font-size="${size}" ${extra}>${xml(s)}</text>`;
  const L=(a,b,c="#a1b1bf",w=1,extra="")=>`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${c}" stroke-width="${w}" ${extra}/>`;
  const poly=(pts,fill,stroke="none",w=1,extra="")=>`<polygon points="${pts.map(p=>p.map(v=>+v.toFixed(2)).join(",")).join(" ")}" fill="${fill}" stroke="${stroke}" stroke-width="${w}" stroke-linejoin="round" ${extra}/>`;
  const line=(pts,c,w=2,extra="")=>`<polyline points="${pts.map(p=>p.map(v=>+v.toFixed(2)).join(",")).join(" ")}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;
  const rect=(x,y,w,h,fill,stroke="none",rx=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}"/>`;
  const dot=(x,y,r,c,opacity=1)=>`<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="${r}" fill="${c}" opacity="${opacity}"/>`;
  const title=(a,b)=>T(35,42,a,26,'font-weight="700"')+T(36,67,b,15,`fill="${muted}"`);
  const P=(x,y,z)=>[430+53*x+91*y,411-25*x-12*y-118*z];
  const Q=p=>P(...p);
  const surface=(a,b,za,zb,fill)=>poly([[0,a,za],[7,a,za],[7,b,zb],[0,b,zb]].map(Q),fill,"#647e72",.9);
  let hero=start(1100,520,"RUDI | Robotic roadside drainage inspection","Original conceptual illustration: a mobile robot travels along a recessed roadside ditch, with LiDAR rays sampling banks and floor. Not a real survey image or a measured point cloud.");
  hero+=title("RUDI  /  Robotic roadside drainage inspection","Conceptual illustration · Mobile multisensor acquisition and local geometric measurement");
  // Road, verge, and the actual concave open channel, with floor lower than both banks.
  hero+=surface(-3.85,-1.85,.64,.64,"#566575")+surface(-1.85,-1.35,.64,.60,"#b2c19e");
  hero+=surface(-1.35,-.48,.60,0,"url(#wall)")+surface(-.48,.48,0,0,"#b2ad91")+surface(.48,1.35,0,.60,"url(#bank)")+surface(1.35,1.9,.60,.63,"#b9c9a7");
  // End face makes the depression unambiguous.
  hero+=poly([[0,-1.85,.64],[0,-1.35,.60],[0,-.48,0],[0,.48,0],[0,1.35,.60],[0,1.9,.63],[0,1.9,-.22],[0,-1.85,-.22]].map(Q),"#7e7565","#647064",1);
  hero+=line([[0,-1.35,.60],[0,-.48,0],[0,.48,0],[0,1.35,.60]].map(Q),"#f4fafc",3);
  for(let x=.2;x<7;x+=1.15){hero+=L(P(x,-2.8,.65),P(Math.min(7,x+.58),-2.8,.65),"#e6e9eb",2.5);}
  hero+=line([P(0,-1.96,.65),P(7,-1.96,.65)],"#f5f7f8",2);
  // Light, deterministic surface texture.
  for(let i=0;i<80;i++){let x=.13+(i*1.713%6.7), y=1.39+(i*.173%.47);const a=P(x,y,.635);hero+=L(a,[a[0]+2+(i%3),a[1]-3-(i%4)],"#79926c",1.3,'opacity=".65"');}
  // A selected section plane: bank-to-bank chord above the lower floor.
  const secx=4.95, outline=[[-1.35,.60],[-.48,0],[.48,0],[1.35,.60]].map(([y,z])=>P(secx,y,z));
  hero+=poly(outline,"#46b8d2","#137d9d",1.6,'fill-opacity=".28"');
  hero+=L(outline[0],outline[3],"#0a6f92",2,'stroke-dasharray="6 5"')+line(outline,"#0a6f92",3);
  for(let i=0;i<=30;i++){const y=-1.35+2.7*i/30,z=.60*Math.max(0,(Math.abs(y)-.48)/.87);const a=P(secx,y,z);hero+=dot(a[0],a[1],2.7,"#defbff");}
  // Robot (generic stylized four-wheel UGV), positioned on the floor.
  const cx=2.05, hw=.32, xl=cx-.45,xh=cx+.45;
  for(const yy of [-.35,.35])for(const xx of [xl+.09,xh-.09]){const a=P(xx,yy,.12);hero+=`<ellipse cx="${a[0]}" cy="${a[1]}" rx="14" ry="17" fill="#263443" stroke="#101c29" stroke-width="2"/><ellipse cx="${a[0]}" cy="${a[1]}" rx="7" ry="9" fill="#677581"/>`;}
  const face=(pts,fill,stroke="#263443")=>poly(pts.map(Q),fill,stroke,1.2);
  hero+=face([[xl,-hw,.13],[xl,hw,.13],[xl,hw,.35],[xl,-hw,.35]],"#313f4a");
  hero+=face([[xl,hw,.13],[xh,hw,.13],[xh,hw,.35],[xl,hw,.35]],"#344b58");
  hero+=face([[xl,-hw,.35],[xh,-hw,.35],[xh,hw,.35],[xl,hw,.35]],"#e6b747");
  hero+=face([[cx-.25,-.20,.35],[cx+.25,-.20,.35],[cx+.25,.20,.35],[cx-.25,.20,.35]],"#4c5c65");
  const mast=P(cx+.08,0,.68),base=P(cx+.08,0,.38);
  hero+=L(base,mast,"#253744",9);
  const cam=P(cx+.10,0,.55);hero+=rect(cam[0]-15,cam[1]-7,30,13,"#243745","#121e28",3)+dot(cam[0]+7,cam[1]-.5,3.8,"#99d6ed");
  hero+=rect(mast[0]-12,mast[1]-6,24,13,"#3d6372","#193c50",4)+rect(mast[0]-9,mast[1]-8,18,4,"#9ae2e8","none",2);
  // Laser fan; the beam terminates on the bank or floor, not the top closure.
  hero+=poly([mast,outline[0],outline[3]],"#59bed5","none",1,'opacity=".15"');
  for(let i=0;i<=10;i++){let y=-1.35+2.7*i/10,z=.60*Math.max(0,(Math.abs(y)-.48)/.87);hero+=L(mast,P(secx,y,z),"#087eaa",1.15,'opacity=".6"');}
  // A small obstruction outside the selected scan section.
  const cone=P(5.85,.19,0),tip=P(5.85,.19,.39);hero+=`<ellipse cx="${cone[0]}" cy="${cone[1]}" rx="16" ry="7" fill="#855730" opacity=".32"/>`;
  hero+=poly([[cone[0]-10,cone[1]],[tip[0],tip[1]],[cone[0]+10,cone[1]]],"#e79a45","#a9642c",1);
  // Callouts, laid out clear of the scene.
  hero+=T(39,112,"Roadside environment",17,'font-weight="bold"')+T(39,132,"Road, verge and recessed ditch",13,`fill="${muted}"`);
  hero+=line([[178,137],[178,173],P(2,-2.8,.65)],"#637d8b",1.4);
  hero+=T(741,112,"LiDAR cross-section",17,'font-weight="bold"')+T(741,132,"Observed bank and floor geometry",13,`fill="${muted}"`);
  hero+=line([[741,140],[741,160],outline[3]],"#267e9b",1.5);
  hero+=T(44,349,"Mobile robot",17,'font-weight="bold"')+T(44,369,"LiDAR · RGB · GNSS / IMU",13,`fill="${muted}"`);
  hero+=line([[205,354],[260,354],[mast[0]-8,mast[1]]],"#637d8b",1.4);
  hero+=T(786,334,"Potential obstruction",17,'font-weight="bold"')+line([[783,339],[754,339],[tip[0],tip[1]]],"#b87a38",1.4);
  hero+=rect(32,454,1036,45,"#ffffff","#d8e2e8",9);
  for(const [x,a,b] of [[48,"01  ACQUIRE","Camera + point clouds"],[393,"02  INTERPRET","Spatial observations + labels"],[738,"03  MEASURE","Section geometry + quality flag"]]){
    hero+=T(x,473,a,12,'font-weight="bold" fill="#1876a0"')+T(x,490,b,13);
  }
  hero+=end;
  // Same exact triangular numerical scenario as the Python public demo; depth grows down.
  let profile=start(1100,480,"Coverage-aware ditch cross-section reporting","Two cross-sections with depth increasing downward. Complete triangular section area 0.60 square metres; an incomplete left bank leaves 67 percent span, so area is withheld.");
  profile+=title("Coverage-aware cross-section reporting","Synthetic numerical example · Depth increases downward from the bank-top datum");
  const cards=[{x:32,w:508,label:"A  /  Complete observation",ok:true},{x:560,w:508,label:"B  /  Missing left bank",ok:false}];
  for(const card of cards){
    const {x,w,label,ok}=card;const X=v=>x+76+(v+1)*194,Y=d=>168+d*235;const left=X(-1),right=X(1),y0=Y(0),yb=Y(.6),cut=X(-.34),yc=Y(.6*(1-.34));
    profile+=rect(x,91,w,356,"#ffffff","#d7e3eb",12)+T(x+20,121,label,18,'font-weight="bold"');
    profile+=T(x+20,143,ok?"Both banks and ditch floor observed":"33% of the reference span unobserved",13,`fill="${muted}"`);
    if(!ok){profile+=rect(left,y0,cut-left,yb-y0,"#fff0dc");}
    for(const d of [0,.2,.4,.6]){profile+=L([left,Y(d)],[right,Y(d)],"#e5edf2")+T(left-12,Y(d)+4,d.toFixed(1),12,'text-anchor="end"');}
    for(const v of [-1,-.5,0,.5,1]){profile+=L([X(v),y0],[X(v),yb],"#edf2f5")+T(X(v),yb+19,v.toFixed(1),12,'text-anchor="middle"');}
    if(ok){profile+=poly([[left,y0],[X(0),yb],[right,y0]],"#d8edf4","none");}
    else{profile+=poly([[cut,y0],[cut,yc],[X(0),yb],[right,y0]],"#d8edf4","none",1,'opacity=".72"');}
    profile+=L([left,y0],[right,y0],"#64798b",1.7,'stroke-dasharray="6 5"');
    if(ok)profile+=line([[left,y0],[X(0),yb],[right,y0]],blue,3.6);
    else{profile+=line([[left,y0],[cut,yc]],orange,2.4,'stroke-dasharray="6 5"');profile+=line([[cut,yc],[X(0),yb],[right,y0]],blue,3.6);profile+=L([cut,y0],[cut,yb],orange,1.3,'stroke-dasharray="4 5"');}
    for(let i=0;i<=30;i++){const v=-1+2*i/30;if(!ok&&v<-.34)continue;profile+=dot(X(v),Y(.6*(1-Math.abs(v))),2.8,blue);}
    if(!ok)profile+=dot(cut,yc,3.6,blue);
    profile+=T(x+19,244,"Depth (m)",12,`transform="rotate(-90 ${x+19} 244)" text-anchor="middle"`);
    profile+=T(x+w/2,350,"Lateral position (m)",13,'text-anchor="middle"');
    profile+=T(left+10,y0-7,"Bank-top datum",11,`fill="${muted}"`);
    profile+=T(X(0),yb-15,"Floor",12,'text-anchor="middle" font-weight="bold"');
    profile+=rect(x+19,371,w-38,58,ok?"#e6f4f0":"#fff2e3","none",8);
    profile+=T(x+33,395,ok?"REPORT  ·  0.60 m²":"WITHHOLD  ·  no area reported",18,`font-weight="bold" fill="${ok?"#13756b":"#a65c19"}"`);
    profile+=T(x+33,416,ok?"100% observed span":"67% observed span · illustrative 90% gate",13,`fill="${muted}"`);
  }
  profile+=T(550,469,"Dashed amber = unobserved synthetic reference; not reconstructed observations.",12,`text-anchor="middle" fill="${muted}"`)+end;
  // A distinct, clearly schematic perception-to-measurement gallery.
  let pipe=start(1100,440,"From spatial observations to a ditch measurement","Synthetic illustrative point clouds show a recessed trapezoidal ditch and a generic obstruction; semantic labels separate ditch, object and background, followed by a bank-to-bank measurement.");
  pipe+=title("From 3D observations to engineering quantities","Original schematic · Simulated point samples and labels, not recorded survey data");
  const bx=[31,391,751], bw=318;
  const labels=[["01  /  LiDAR observations","Unlabelled spatial samples"],["02  /  Spatial labels","Ditch, object and surroundings"],["03  /  Local cross-section","Opening and obstruction geometry"]];
  for(let i=0;i<3;i++){pipe+=rect(bx[i],92,bw,303,"#ffffff","#d5e0e8",11)+T(bx[i]+17,120,labels[i][0],17,'font-weight="bold"')+T(bx[i]+17,141,labels[i][1],12,`fill="${muted}"`);}
  const p2=(off,x,y,z)=>[off+142+23*x+52*y,305-13*x-6*y-75*z];
  for(let panel=0;panel<2;panel++){
    const o=bx[panel],project=(x,y,z)=>p2(o,x,y,z);
    pipe+=rect(o+10,156,bw-20,172,"#102d40","none",7);
    for(let i=0;i<=16;i++)for(let j=0;j<=32;j++){
      const x=i*.19+(j%3)*.008,y=-1.47+j*2.94/32;
      const z=.62*Math.max(0,Math.min(1,(Math.abs(y)-.43)/.82))+.014*Math.sin(i*3+j*5);
      const a=project(x,y,z), c=panel===0?"#b5dce7":(Math.abs(y)>1.25?"#778b9c":"#4cc0db");
      pipe+=dot(a[0],a[1],1.6,c,.61+(i%4)*.08);
    }
    for(let i=0;i<8;i++)for(let j=0;j<7;j++){
      const x=1.62+i*.052,y=.05+j*.07,z=.42;
      const a=project(x,y,z);pipe+=dot(a[0],a[1],1.85,panel===0?"#e7e9e9":"#f5a85a",.95);
    }
    for(let i=0;i<8;i++)for(let j=0;j<7;j++){
      const a=project(1.62+i*.052,.47,j*.07);pipe+=dot(a[0],a[1],1.7,panel===0?"#d4e5e9":"#ed9245",.87);
    }
    if(panel===0)pipe+=T(o+17,350,"Point positions in 3D",13,'font-weight="bold"')+T(o+17,370,"Banks, lower floor and an object",12,`fill="${muted}"`);
    else{
      for(const [x,c,t] of [[o+18,"#4cc0db","Ditch"],[o+107,"#ed9245","Object"],[o+203,"#778b9c","Background"]])pipe+=dot(x,351,5,c)+T(x+10,355,t,12);
      pipe+=T(o+17,374,"Illustrative semantic assignment",12,`fill="${muted}"`);
    }
  }
  const o=bx[2],f=[[o+37,186],[o+102,291],[o+209,291],[o+279,186]];
  pipe+=poly(f,"#d9eef4","none")+line(f,blue,3)+L(f[0],f[3],"#63798a",1.8,'stroke-dasharray="6 5"');
  pipe+=rect(o+144,246,52,45,"#f1ae72","#ba6e32",2);
  pipe+=T(o+158,177,"Bank-top closure",12,'text-anchor="middle"')+T(o+158,312,"Ditch floor",12,'text-anchor="middle"');
  pipe+=dot(o+24,350,5,blue)+T(o+35,354,"Channel opening",12);
  pipe+=dot(o+24,374,5,orange)+T(o+35,378,"Clipped obstruction",12);
  for(const x of [365,725])pipe+=L([x-8,238],[x+10,238],"#62788a",2,'marker-end="url(#arrow)"');
  pipe+=T(550,424,"Concept only: a geometrically plausible profile still requires sufficient observation coverage.",13,`text-anchor="middle" fill="${muted}"`)+end;
  return {"assets/demos/rudi-inspection.svg":hero,"assets/demos/profile-coverage.svg":profile,"assets/demos/rudi-perception.svg":pipe};
}
