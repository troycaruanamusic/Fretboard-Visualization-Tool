import math, itertools, json
# Neck widths
def colpx(frets=21): return [64]+[round(60*(34/60)**(i/(frets-1))) for i in range(frets)]
NECK={'XS':(22,.72),'S':(26,.85),'M':(30,1),'L':(34,1.15)}
cols=colpx()
def width(size,lo,hi):
    lab,k=NECK[size]; return lab+sum((n if k==1 else round(n*k)) for n in cols[lo:hi+1])
print("neck min widths px (label col + columns)")
for s in NECK:
    print(s, "full 0-21:",width(s,0,21),"| 0-15:",width(s,0,15),"| 7-fret (3-9):",width(s,3,9),"| 5-fret (3-7):",width(s,3,7))
# CVD simulation: Machado, Oliveira & Fernandes 2009, severity 1.0 (applied in linear RGB)
M={'protan':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
   'deutan':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]]}
def h2rgb(h): h=h.lstrip('#'); return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def unlin(c): c=max(0,min(1,c)); return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def sim(h,kind):
    r=[lin(c) for c in h2rgb(h)]
    if kind=='normal': return r
    m=M[kind]; return [max(0,min(1,sum(m[i][j]*r[j] for j in range(3)))) for i in range(3)]
def tohex(l): return '#'+''.join('%02X'%round(unlin(c)*255) for c in l)
def lab(l):
    X=0.4124564*l[0]+0.3575761*l[1]+0.1804375*l[2]; Y=0.2126729*l[0]+0.7151522*l[1]+0.0721750*l[2]; Z=0.0193339*l[0]+0.1191920*l[1]+0.9503041*l[2]
    f=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    fx,fy,fz=f(X/0.95047),f(Y),f(Z/1.08883); return (116*fy-16,500*(fx-fy),200*(fy-fz))
def de2000(a,b):
    L1,a1,b1=a; L2,a2,b2=b
    C1=math.hypot(a1,b1); C2=math.hypot(a2,b2); Cb=(C1+C2)/2
    G=0.5*(1-math.sqrt(Cb**7/(Cb**7+25**7)))
    a1p=(1+G)*a1; a2p=(1+G)*a2; C1p=math.hypot(a1p,b1); C2p=math.hypot(a2p,b2)
    h=lambda x,y: 0 if (x==0 and y==0) else math.degrees(math.atan2(y,x))%360
    h1=h(a1p,b1); h2=h(a2p,b2); dL=L2-L1; dC=C2p-C1p
    dh=0 if C1p*C2p==0 else (h2-h1 if abs(h2-h1)<=180 else (h2-h1-360 if h2-h1>180 else h2-h1+360))
    dH=2*math.sqrt(C1p*C2p)*math.sin(math.radians(dh/2))
    Lb=(L1+L2)/2; Cbp=(C1p+C2p)/2
    hb=h1+h2 if C1p*C2p==0 else ((h1+h2)/2 if abs(h1-h2)<=180 else ((h1+h2+360)/2 if h1+h2<360 else (h1+h2-360)/2))
    T=1-0.17*math.cos(math.radians(hb-30))+0.24*math.cos(math.radians(2*hb))+0.32*math.cos(math.radians(3*hb+6))-0.20*math.cos(math.radians(4*hb-63))
    dth=30*math.exp(-((hb-275)/25)**2); Rc=2*math.sqrt(Cbp**7/(Cbp**7+25**7))
    Sl=1+0.015*(Lb-50)**2/math.sqrt(20+(Lb-50)**2); Sc=1+0.045*Cbp; Sh=1+0.015*Cbp*T
    Rt=-math.sin(math.radians(2*dth))*Rc
    return math.sqrt((dL/Sl)**2+(dC/Sc)**2+(dH/Sh)**2+Rt*(dC/Sc)*(dH/Sh))
def relY(l): return 0.2126729*l[0]+0.7151522*l[1]+0.0721750*l[2]
def cr(a,b):
    A,B=relY(a)+.05,relY(b)+.05; return max(A,B)/min(A,B)
PAL={'dark':{'C':'#E5766B','A':'#E9A15C','G':'#DDD05A','E':'#7FA8E6','D':'#7CC68D','n-ct':'#E3E9F0','n-other':'#A9B6C4','ink':'#16232F','board':'#141C25'},
     'light':{'C':'#DC6A5F','A':'#D98A3A','G':'#BFA91E','E':'#6690D8','D':'#4FA864','n-ct':'#8FA0B3','n-other':'#C2CCD7','ink':'#16232F','board':'#E9EFF5'},
     'contrast':{'C':'#E5483A','A':'#F08A00','G':'#E2C400','E':'#4A86E8','D':'#2FAE4E','n-ct':'#9AA6B2','n-other':'#D0D6DC','ink':'#000000','board':'#FFFFFF'}}
out={}
for th,p in PAL.items():
    print("\n==",th)
    for kind in ('normal','deutan','protan'):
        s={k:sim(v,kind) for k,v in p.items()}
        print(kind, {k:tohex(s[k]) for k in 'CAGED'})
        rows=[]
        for x,y in itertools.combinations('CAGED',2):
            d=de2000(lab(s[x]),lab(s[y])); rows.append((x+'–'+y,round(d,1)))
        rows.sort(key=lambda r:r[1]); out[(th,kind)]=rows
        print("   ΔE2000 pairs (low→high):", rows)
        print("   ink-on-fill contrast:", {k:round(cr(s[k],s['ink']),1) for k in 'CAGED'}, "| fill-vs-board:", {k:round(cr(s[k],s['board']),1) for k in 'CAGED'})
    # adjacent windows on the neck: C-A, A-G, G-E, E-D, D-C
json.dump({f"{k[0]}|{k[1]}":v for k,v in out.items()},open('cvd.json','w'))
