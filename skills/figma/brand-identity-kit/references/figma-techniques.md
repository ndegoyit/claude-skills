# Figma techniques and traps (use_figma)

Read this before writing Plugin API code for this workflow. Every item below cost time on the Luren build.

## Contents
1. Session and calls
2. Traps
3. Images and AI generation
4. Shared preamble (copy, then adapt)
5. Pattern helpers

## 1. Session and calls

- **Before any read or write:** call `create_session` once and reuse its `sessionId` on every call that accepts it.
- **use_figma arguments:**
  - Always pass `description`; the call fails validation without it.
  - Set `skillNames` to `"figma-use,figma-generate-design"`, and add `figma-generate-library` when you build the variable or component foundations.
- **One `setCurrentPageAsync` per call.** If work spans several pages, make one call per page and send them in parallel.
- **Reading nodes on another page:** call `(await figma.getNodeByIdAsync(pageId)).loadAsync()` first.
- **Return values:** return every created or mutated node ID, and keep IDs in your notes, because no state carries over between calls.
- **Keeping code across calls:** save the shared preamble as a local file (e.g. `scratchpad/pre.js`) and inline it into each call.

## 2. Traps

- **`setPluginData` isn't supported.** Keep per-node state in an in-memory `Map` within the call, or in your notes.
- **Bound colour variables:**
  - Use `figma.variables.setBoundVariableForPaint(paint,'color',variable)`. It returns a **new** paint, so assign that.
  - Paint-level opacity is lost on bound paints. Set transparency with `node.opacity`.
- **Fill overrides on nested instances.** A fill override on a vector inside a nested instance doesn't persist. Use `swapComponent` to change the colour variant instead. A fill override on a direct Mark instance's vector does work, which is how you make tone-on-tone marks.
- **Fonts:**
  - Load every style you'll use before touching text.
  - Confirm style names with `listAvailableFontsAsync`; for example "SemiBold" and "Semi Bold" are different names.
  - Set letter spacing and line height as `{unit, value}`.
- **Layer names containing "/"** create folders on export. Use that for the logo kit's export structure.
- **Stray nodes at (0,0).** Nodes appended straight to the page land at (0,0). Position them right away, and remove stray LINE or frame nodes left by failed calls.
- **Layout checks.** After every build, read back the bounds of the text nodes in each frame to catch overflow. Use fixed-width text (`textAutoResize='HEIGHT'` and `resize(w, h)`) for paragraphs.
- **Screenshots:** `get_screenshot` never upscales; see `drive-export.md` for 2× renders. Screenshot URLs need `www.figma.com` reachable, and `upload_assets` needs `mcp.figma.com`. If either is blocked, ask to add the host to the environment.

## 3. Images and AI generation

- **`generate_image` costs Figma AI credits.** Tell the user once.
  - Write the prompt for realism: "editorial photo, natural light, candid, Black [person/team] in [real setting], 35mm, no text".
- **Where the image lands.** With a `nodeId`, `generate_image` may create a new "Generated Image" frame on another page instead of filling your rectangle. Copy its image fill onto the target, then delete the stray frame.
- **Image hashes are per call.** A `figma.createImage(bytes).hash` must be applied in the same call that creates it. Hashes reused from an earlier call can render blank.
- **Moving an existing image to a new frame:**
  1. Call `exportAsync` on it.
  2. Call `createImage` in the same call.
  3. Apply the new hash.
- **Cropping:** use `scaleMode:'CROP'` with `imageTransform:[[sx,0,tx],[0,sy,ty]]`.
- **Product cutouts:**
  1. Generate or obtain the photo on a plain background.
  2. Run `python3 -I scripts/remove_background.py in.png out.png 35`, adding `holes` for handles or loops.
  3. Upload the result with `upload_assets`: pass the node IDs, then `curl -X POST -H "Content-Type: image/png" --data-binary @file <submitUrl>`.
  4. Place it on a solid tile.

## 4. Shared preamble (copy, then adapt)

Replace `PAGE_ID`, `LOGO_SET_ID`, `FONT` and the theme colours with the brand's own.

```js
const page=await figma.getNodeByIdAsync('PAGE_ID');await figma.setCurrentPageAsync(page);
const FONT='Figtree';for(const s of ['Regular','Medium','SemiBold','Bold','Light'])await figma.loadFontAsync({family:FONT,style:s});
const V={};for(const v of await figma.variables.getLocalVariablesAsync('COLOR'))V[v.name]=v;
// Short aliases -> variable names
const AL={P:'Brands/Primary/500',D:'Brands/Primary/900',W:'Brands/Secondary/50',K:'Base/Black',M:'Brands/Secondary/600',LL:'Brands/Primary/50',L:'Brands/Primary/100',P2:'Brands/Primary/200',P3:'Brands/Primary/300',P7:'Brands/Primary/700'};
const fill=k=>{if(k&&typeof k==='object')return [{type:'SOLID',color:k}];const v=V[AL[k]||k];return [figma.variables.setBoundVariableForPaint({type:'SOLID',color:{r:0,g:0,b:0}},'color',v)];};
const cs=await figma.getNodeByIdAsync('LOGO_SET_ID');
const logo=(par,type,colour,h,x,y)=>{const c=cs.children.find(q=>q.name===`Type=${type}, Colour=${colour}`);const i=c.createInstance();par.appendChild(i);i.rescale(h/i.height);i.x=x;i.y=y;return i;};
const R=(par,x,y,w,h,f,r=0)=>{const n=figma.createRectangle();par.appendChild(n);n.x=x;n.y=y;n.resize(w,h);n.fills=f?fill(f):[];n.cornerRadius=r;return n;};
const Fr=(par,name,x,y,w,h,f,r=0)=>{const n=figma.createFrame();par.appendChild(n);n.name=name;n.x=x;n.y=y;n.resize(w,h);n.fills=f?fill(f):[];n.cornerRadius=r;n.clipsContent=true;return n;};
const Tx=(par,str,x,y,size,style='Regular',c='K',o={})=>{const t=figma.createText();par.appendChild(t);t.fontName={family:FONT,style};t.characters=str;t.fontSize=size;t.fills=fill(c);
  t.letterSpacing={unit:'PERCENT',value:o.ls??(size>=40?-2.5:size>=24?-1:0)};t.lineHeight=o.lh?{unit:'PERCENT',value:o.lh}:{unit:'AUTO'};
  if(o.upper){t.textCase='UPPER';t.letterSpacing={unit:'PERCENT',value:10};}if(o.w){t.textAutoResize='HEIGHT';t.resize(o.w,t.height);}if(o.align)t.textAlignHorizontal=o.align;if(o.op!=null)t.opacity=o.op;t.x=x;t.y=y;return t;};
const Img=(par,x,y,w,h,hash,r=0,mode='FILL',tf)=>{const n=figma.createRectangle();par.appendChild(n);n.x=x;n.y=y;n.resize(w,h);const p={type:'IMAGE',imageHash:hash,scaleMode:mode};if(tf){p.scaleMode='CROP';p.imageTransform=tf;}n.fills=[p];n.cornerRadius=r;return n;};
const Ln=(par,x,y,w,c,op=1,h=1)=>{const r=R(par,x,y,w,h,c);r.opacity=op;return r;};
// Deck slide with chrome (see guidelines-deck.md)
const THEMES={light:{bg:'W',fg:'K',sub:'M',logo:'Primary',line:'K'},primary:{bg:'P',fg:'W',sub:'P2',logo:'White',line:'W'},dark:{bg:'D',fg:'W',sub:'P3',logo:'White',line:'W'},tint:{bg:'LL',fg:'K',sub:'M',logo:'Primary',line:'K'}};
const TH=new Map();
const slide=(sec,i,name,section,theme='light',chrome=true)=>{const th=THEMES[theme];const nn=String(i).padStart(2,'0');
  const old=sec.children.find(n=>n.name.startsWith(nn+' — '));if(old)old.remove();
  const s=Fr(sec,nn+' — '+name,80+((i-1)%4)*2040,80+Math.floor((i-1)/4)*1200,1920,1080,th.bg);
  if(chrome){logo(s,'Horizontal',th.logo,40,96,70);Tx(s,'Brand Guidelines',760,80,18,'Regular',th.sub);Tx(s,section,1160,80,18,'Medium',th.fg);
    Tx(s,nn,1624,80,18,'Medium',th.fg,{w:200,align:'RIGHT'});Ln(s,96,140,1728,th.line,0.14);Ln(s,96,980,1728,th.line,0.14);}
  TH.set(s.id,theme);return s;};
```

## 5. Pattern helpers

First extract the motif path. Take one fragment of the mark (one blade, petal or stroke) as an SVG path string `BL`, and measure its bounding box: `X0`, `BW` (width) and `BH` (height). Get these from the mark's `vectorPaths` or an exported SVG, splitting the path into its subpaths. Then:

```js
const tf=(d,f)=>{const t=d.split(' ');const o=[];for(let i=0;i<t.length;){if(/[A-Za-z]/.test(t[i])){o.push(t[i]);i++;continue;}const [x,y]=f(+t[i],+t[i+1]);o.push(x.toFixed(2),y.toFixed(2));i+=2;}return o.join(' ');};
const rot=(q,r)=>(x,y)=>r===0?[x,y]:r===1?[q-y,x]:r===2?[q-x,q-y]:[y,q-x];
const bladeP=(q,r,ox,oy,mirror)=>{const k=q/BH;return {windingRule:'NONZERO',data:tf(BL,(x,y)=>{let X=(x-X0)*k,Y=y*k;if(mirror)X=q-X;[X,Y]=rot(q,r)(X,Y);return [X+ox,Y+oy];})};};
const vec=(par,paths,c,name='Motif')=>{const v=figma.createVector();par.appendChild(v);v.vectorPaths=paths;v.fills=fill(c);v.strokes=[];v.name=name;return v;};
const placeAtMin=(v,paths)=>{let mx=1e9,my=1e9;for(const p of paths){const n=p.data.split(' ').filter(t=>!/[A-Za-z]/.test(t)).map(Number);for(let i=0;i<n.length;i+=2){mx=Math.min(mx,n[i]);my=Math.min(my,n[i+1]);}}v.x=mx;v.y=my;};
const pattern=(par,type,x,y,w,h,bg,fg,q=120)=>{const f=Fr(par,'Pattern · '+type,x,y,w,h,bg);const ps=[];
  if(type==='Rotate'){const R4=[0,1,3,2];for(let j=-1;j*q<h+q;j++)for(let i=-1;i*q<w+q;i++){const rr=R4[((j+2)%2)*2+((i+2)%2)];ps.push(bladeP(q,rr,i*q,j*q,false),bladeP(q,rr,i*q,j*q,true));}}
  if(type==='Wave'){for(let j=-1;j*q<h+q;j++)for(let i=-1;i*q<w+q;i++){const rr=((j+2)%2)?2:0;ps.push(bladeP(q,rr,i*q,j*q,false),bladeP(q,rr,i*q,j*q,true));}}
  if(type==='Sails'){const P=1.25*q,st=1.14*q;for(let j=-1;j*st<h+st;j++)for(let i=-1;i*P<w+P;i++){ps.push(bladeP(q,0,i*P,j*st,false),bladeP(q,2,i*P+q*0.5,j*st,false));}}
  const v=vec(f,ps,fg);placeAtMin(v,ps);return f;};
const bands=(par,x,y,w,h,N=4,pairs=[['P','W'],['D','P'],['W','P'],['P7','P3']])=>{const root=Fr(par,'Pattern · Bands',x,y,w,h,null);const Hb=h/N;
  for(let b=0;b<N;b++){const [bg,fg]=pairs[b%pairs.length];const f=Fr(root,'Band '+(b+1),0,Math.round(b*Hb),w,Math.ceil(Hb)+1,bg);
    const s=Hb*0.66,k=s/BH,bw=BW*k,step=bw+Hb*0.09,oy=(Hb-s)/2,off=(b%2)*step*0.5-step;const ps=[];
    for(let i=0;i*step+off<w+step;i++){const ox=off+i*step,flip=i%2===1;ps.push({windingRule:'NONZERO',data:tf(BL,(X0_,Y0)=>{let X=(X0_-X0)*k,Y=Y0*k;if(flip){X=bw-X;Y=s-Y;}return [X+ox,Y+oy];})});}
    const v=vec(f,ps,fg);placeAtMin(v,ps);}
  return root;};
```

Check each pattern with a screenshot. Pieces should never collide, the rhythm should read clearly at thumbnail size, and the repeat should be visibly organised. If a pattern looks messy, increase the spacing or pair the motifs (that's how Sails was fixed).
