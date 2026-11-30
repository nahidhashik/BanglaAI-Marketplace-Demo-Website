import numpy as np, soundfile as sf
SR=48000; DUR=30.0; N=int(SR*DUR); t=np.arange(N)/SR
out=np.zeros((N,2))
def add(sig, st, gain=1.0, pan=0.0):
    i=int(st*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    out[i:j,0]+=s*(1-pan)*0.5+s*0.5; out[i:j,1]+=s*(1+pan)*0.5+s*0.5
mid=lambda m:440*2**((m-69)/12)
bar=2.0
prog=[[48,55,60,64,67],[43,50,59,62,67],[45,52,57,60,64],[41,48,57,60,65]]  # C G Am F
def lp(x,a): 
    y=np.zeros_like(x); acc=0.0
    for k in range(0,len(x),64):
        seg=x[k:k+64]; 
        for q in range(len(seg)): acc+=a*(seg[q]-acc); y[k+q]=acc
    return y
for b in range(15):
    ch=prog[b%4]; st=b*bar; L=int(bar*SR)+SR//4; tt=np.arange(L)/SR
    pad=sum(sum(np.sin(2*np.pi*mid(m)*h*tt+ h)/h for h in (1,2,3))*(0.9 if m<50 else 0.5) for m in ch)
    env=np.minimum(1,tt/0.35)*np.minimum(1,(L/SR-tt)/0.3)
    add(pad*env*0.035, st, 1.0)
    # bass
    bt=np.arange(int(bar*SR))/SR; bass=np.sin(2*np.pi*mid(ch[0]-12)*bt)*np.exp(-bt*1.2)
    add(bass*0.16, st)
    # pluck arpeggio 8ths
    notes=[ch[2]+12,ch[3]+12,ch[4]+12,ch[3]+12]*2
    for k,m in enumerate(notes):
        pt=np.arange(int(0.45*SR))/SR; f=mid(m)
        pl=(np.sin(2*np.pi*f*pt)+0.35*np.sin(4*np.pi*f*pt)+0.12*np.sin(6*np.pi*f*pt))*np.exp(-pt*7)
        g=0.07 if st<22.8 else 0.05
        add(pl, st+k*0.25, g, pan=(-0.3 if k%2 else 0.3))
def kick():
    kt=np.arange(int(.3*SR))/SR; f=45+80*np.exp(-kt*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-kt*9)
def noise(d,dec,hp=True):
    n=np.random.default_rng(1).standard_normal(int(d*SR)); e=np.exp(-np.arange(len(n))/SR*dec)
    if hp: n=np.diff(n,prepend=0)
    return n*e
K=kick(); SN=noise(.25,18); HH=noise(.06,60)
x=3.2
while x<22.8:
    add(K,x,0.5); x+=0.5
for k in range(int((22.8-8)/1.0)):
    add(SN,8.5+k*1.0,0.09)
for k in range(int((22.8-13)/0.5)):
    add(HH,13.25+k*0.5,0.05,pan=0.2)
# riser + impact
rt=np.arange(int(1.5*SR))/SR; rn=np.random.default_rng(2).standard_normal(len(rt)); rn=np.diff(rn,prepend=0)*(rt/1.5)**2
add(rn*0.18,21.3)
imp=np.sin(2*np.pi*np.cumsum(40+60*np.exp(-np.arange(int(1.2*SR))/SR*6))/SR)*np.exp(-np.arange(int(1.2*SR))/SR*3)
add(imp,22.8,0.55); add(noise(1.4,3)*0.25,22.8)
# hook whoosh at 3.0
add(noise(.5,8)*0.12,2.75)
fade=np.ones(N); fade[-int(1.6*SR):]=np.linspace(1,0,int(1.6*SR)); out*=fade[:,None]
out=np.tanh(out*1.6)/1.2
sf.write("music.wav",out.astype(np.float32),SR)
print("music ok")
