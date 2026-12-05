# Build labeled contact sheets from /home/claude/audit/shots into shots/sheets/.
import os
from PIL import Image, ImageDraw, ImageFont
OUT='/home/claude/audit/shots'; SH=f'{OUT}/sheets'; os.makedirs(SH,exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
VIEWS=['scale-default','scale-allpos','scale-run','scale-filter','scale-positions','chord-voicing-cards','chord-voicing-rows','chord-allpos','chord-inkey','identify-empty','identify-shape','modes','settings-open','saved','help']
PAD=12; LH=34; TITLE=50
def grid(cells,cols,title,fn,maxw=2400,maxh=3000,rowlabels=None,rlw=0):
    # cells: list of (label, path or None); rowlabels: list per row
    tw=(maxw-rlw-PAD*(cols+1))//cols
    ims=[]
    for lab,p in cells:
        im=Image.open(p).convert('RGB') if p and os.path.exists(p) else None
        if im: im=im.resize((tw,round(im.height*tw/im.width)),Image.LANCZOS)
        ims.append((lab,im))
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
    rh=[max((im.height if im else 100) for _,im in r)+LH+PAD for r in rows]
    # split
    chunks=[];cur=[];h=TITLE
    for i,r in enumerate(rows):
        if cur and h+rh[i]>maxh: chunks.append(cur);cur=[];h=TITLE
        cur.append(i);h+=rh[i]
    chunks.append(cur); outs=[]
    for k,ch in enumerate(chunks):
        H=TITLE+sum(rh[i] for i in ch)+PAD; W=rlw+PAD+cols*(tw+PAD)
        s=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(s)
        d.text((PAD,10),title+(f'  ({k+1}/{len(chunks)})' if len(chunks)>1 else ''),fill='#111',font=FT); y=TITLE
        for i in ch:
            if rowlabels: d.text((PAD,y+LH+10),rowlabels[i],fill='#111',font=F)
            for j,(lab,im) in enumerate(rows[i]):
                x=rlw+PAD+j*(tw+PAD); d.text((x,y+4),lab,fill='#111',font=F)
                if im: s.paste(im,(x,y+LH)); d.rectangle([x-1,y+LH-1,x+im.width,y+LH+im.height],outline='#888')
                else: d.text((x,y+LH+10),'(missing)',fill='#c00',font=F)
            y+=rh[i]
        name=fn if len(chunks)==1 else fn.replace('.png',f'_{k+1}.png')
        s.save(f'{SH}/{name}',optimize=True); outs.append((name,s.size))
    print(outs)
COLS={'phone-portrait':5,'phone-landscape':3,'ipad-portrait':4,'ipad-landscape':3,'laptop':3,'projector':3}
for sz,c in COLS.items():
    grid([(v,f'{OUT}/{sz}/dark_right_std_{v}.png') for v in VIEWS],c,f'(a) {sz} · dark · right · standard',f'a_{sz}.png')
B=[2,6,8,9,11,12,13]
for sz,tag in (('phone-portrait','phone'),('laptop','laptop')):
    cells=[(VIEWS[v-1],f'{OUT}/{sz}/{th}_right_std_{VIEWS[v-1]}.png') for th in ('dark','light','stage','contrast') for v in B]
    grid(cells,7,f'(b) themes · {sz}',f'b_themes_{tag}.png',maxw=2600,maxh=99999,rowlabels=['dark','light','stage','contrast'],rlw=120)
C=[2,3,6,8,9,11]
for sz,c in (('phone-portrait',6),('laptop',3),('projector',3)):
    grid([(VIEWS[v-1],f'{OUT}/{sz}/dark_left_std_{VIEWS[v-1]}.png') for v in C],c,f'(c) left-handed · dark · {sz}',f'c_left_{sz}.png')
for sz,tag in (('phone-portrait','phone'),('laptop','laptop')):
    cells=[(f'{pal} {VIEWS[v-1]}',f'{OUT}/{sz}/{th}_right_{pal}_{VIEWS[v-1]}.png') for th in ('dark','light','stage','contrast') for v in (2,6) for pal in ('std','cb')]
    grid(cells,4,f'(d) color-safe · {sz}',f'd_colorsafe_{tag}.png',maxh=99999,rowlabels=['dark','light','stage','contrast'],rlw=120)
