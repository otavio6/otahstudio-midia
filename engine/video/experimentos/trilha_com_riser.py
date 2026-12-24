import numpy as np, subprocess, wave, sys
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt
SR=48000; rng=np.random.default_rng(3)
V=sys.argv[1]; D=63.625; N=int(D*SR)
VIRADA=32.25; JOAO=27.0; RISCO=31.0; CARTA=50.0; FIM=61.05
B=60/84; BAR=4*B
hz=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'bp',fs=SR,output='sos'),x)
def piano(m,d=3.2,v=1.):
    t=np.arange(int(d*SR))/SR; f=hz(m); x=np.zeros_like(t)
    for k in range(1,8):
        fk=f*k*np.sqrt(1+.0004*k*k)
        if fk>5000: break
        x+=np.sin(2*np.pi*fk*t+k)*np.exp(-t*(.9+.55*k))/k**1.7
    x*=np.minimum(1,t/.006); x+=bp(rng.standard_normal(len(t)),200,1200)*np.exp(-t*60)*.05
    x[-2400:]*=np.linspace(1,0,2400); return x*v*.5
def pad(ms,d,v=1.,fc=900,a=1.2,r=1.6):
    t=np.arange(int(d*SR))/SR; L=np.zeros_like(t);R=L.copy()
    for m in ms:
        for det,ch in((-.06,0),(.05,1),(0,2)):
            f=hz(m+det); y=sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k**1.5 for k in range(1,7))
            if ch!=1:L+=y
            if ch!=0:R+=y
    e=np.clip(t/a,0,1)*np.clip((d-t)/r,0,1); e=e*e*(3-2*e)
    return np.stack([lp(L,fc),lp(R,fc)])*e*v*.05
def sub(m,d=1.6,v=1.):
    t=np.arange(int(d*SR))/SR; f=hz(m); x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t)
    return x*np.minimum(1,t/.02)*np.exp(-t*1.6)*np.clip((d-t)/.2,0,1)*v*.4
def impacto(v=1.):
    t=np.arange(int(1.8*SR))/SR; ph=2*np.pi*np.cumsum(48+70*np.exp(-t*18))/SR
    x=np.sin(ph)*np.exp(-t*2.6); x+=.5*np.tanh(3*np.sin(ph))*np.exp(-t*9)+bp(rng.standard_normal(len(t)),150,1800)*np.exp(-t*22)*.5
    return x*np.minimum(1,t/.004)*v*.7
def riser(d,v=1.):
    n=int(d*SR);t=np.arange(n)/SR;u=t/d; w=rng.standard_normal(n); out=np.zeros(n)
    ed=[250,500,900,1500,2400,3600]
    for i in range(5): out+=bp(w,ed[i],ed[i+1])*np.exp(-((u*4.6-i)**2)*.7)
    ton=sum(np.sin(2*np.pi*np.cumsum(hz(m)*2**(u*7/12))/SR) for m in(57,64))*.10
    trem=.75+.25*np.sin(2*np.pi*np.cumsum(3+9*u)/SR)
    x=(out*.5+ton)*trem*u**2.2; x[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR)); return x*v
mus=np.zeros((2,N+SR*4)); fx=np.zeros((2,N+SR*4))
def put(b,x,t,p=0.):
    s=int(t*SR); x=x if x.ndim==2 else np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)])*1.2
    if s<0: x=x[:,-s:]; s=0
    e=min(b.shape[1],s+x.shape[1]); b[:,s:e]+=x[:,:e-s]
# ato 1: menor, esparso (do gancho até o João)
g=VIRADA-11*BAR+.0
men=[(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62]),(40,[55,59,64])]
i=0;t=g
while t<JOAO-.3:
    ba,ch=men[i%4]; cresce=.55+.45*max(0,min(1,t/JOAO))
    put(mus,pad([ba+12]+ch,BAR+1.4,.8*cresce,700+700*cresce),max(0,t-.2))
    for k,(b,n) in enumerate([(0,ch[0]+12),(1.5,ch[2]),(3,ch[1]+12)]):
        if t+b*B>.05: put(mus,piano(n,3,.42*cresce),t+b*B,(-.4,.3,.1)[k])
    if t>12: 
        for q in range(8): put(mus,lp(piano(ba+12,.5,.20*cresce),500),t+q*B/2)  # pulso surdo entra na tensão
    i+=1;t+=BAR
# João mostra o erro: a música quase some, só um chão grave
put(mus,pad([45,52,57],VIRADA-JOAO+.0,.75,500,a=.8,r=.35),JOAO)
put(fx,impacto(.35),JOAO)
put(fx,lp(piano(33,1.6,1.1),600)+0,RISCO); put(fx,piano(56,1.2,.35),RISCO)   # nota dissonante grave quando a frase errada é riscada
# riser até a virada + piano ao contrário, silêncio de 0,14 s e a porrada
R=3.6; put(fx,riser(R,.85),VIRADA-.14-R)
rev=sum(piano(m,2.2,.5) for m in(60,64,67,72))[::-1]; put(fx,rev,VIRADA-.14-2.2)
put(fx,impacto(1.),VIRADA)
# ato 2: relativo maior, camadas entrando
mai=[(36,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
t=VIRADA;i=0
while t<FIM-1.:
    ba,ch=mai[i%4]; up=.72+.28*min(1,(t-VIRADA)/18)
    put(mus,pad([ba+12]+ch,BAR+1.4,1.05*up,1000+1100*up,a=.35 if i==0 else 1.1),t)
    put(mus,sub(ba+12 if ba<41 else ba,BAR,.75*up),t); put(mus,sub(ba+12 if ba<41 else ba,B*1.6,.45*up),t+2.5*B)
    arp=[ch[0],ch[1],ch[2],ch[1]+12,ch[2],ch[1],ch[0]+12,ch[2]]
    for q,m in enumerate(arp): put(mus,piano(m+0,2.0,(.34 if q%4==0 else .24)*up),t+q*B/2,.35*np.sin(q))
    if t>=CARTA-1.:
        for q in range(4): put(mus,lp(impacto(.16),900),t+q*B)
    i+=1;t+=BAR
put(fx,riser(1.6,.35),CARTA-1.6); put(fx,impacto(.45),CARTA)
for q,m in enumerate((72,76,79)): put(fx,piano(m,2.2,.5),CARTA+.1+q*.16,(-.3,0,.3)[q])      # 3 notas subindo: as duas opções
for q,m in enumerate((67,72)): put(fx,piano(m,2.,.42),38.0+q*.13)                              # balão certo aparece
put(mus,pad([48,60,64,67,72],2.9,1.3,1800,a=.1,r=1.8),FIM); put(fx,impacto(.4),FIM)
for q,m in enumerate((60,67,72,76)): put(fx,piano(m,3,.5),FIM+q*.05)
# mesma sala
ir=rng.standard_normal((2,int(2.2*SR)))*np.exp(-np.arange(int(2.2*SR))/SR*3.2); ir=np.stack([lp(c,3500) for c in ir]); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
room=lambda b,w:b+w*np.stack([fftconvolve(b[c],ir[c])[:b.shape[1]] for c in(0,1)])
mus=room(mus,.35)[:,:N]; fx=room(fx,.22)[:,:N]
# corta a música no silêncio antes da virada
g1=np.ones(N); a,b=int((VIRADA-.14)*SR),int(VIRADA*SR); g1[a:b]=.05; g1[a-1500:a]=np.linspace(1,.05,1500); mus*=g1
hp=butter(2,38,'hp',fs=SR,output='sos'); mus=sosfilt(hp,mus); fx=sosfilt(hp,fx)
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
vz=np.frombuffer(raw,np.float32).reshape(-1,2).T.astype(float); vz=np.pad(vz,((0,0),(0,max(0,N-vz.shape[1]))))[:,:N]
# música abaixa com a voz
e=np.sqrt(np.convolve(vz.mean(0)**2,np.ones(2400)/2400,'same')); e=np.clip(e/.06,0,1)
h=butter(1,2.2,fs=SR,output='sos'); e=np.clip(sosfiltfilt(h,e),0,1); duck=10**((-7.5*e)/20); duckfx=10**((-3.5*e)/20)
sec=np.interp(np.arange(N)/SR,[0,2.5,12,26,JOAO,VIRADA-.2,VIRADA,36,CARTA,57,FIM,D-.9,D],[1.6,1.5,1.35,1.35,1.0,.9,1.35,1.15,1.2,1.05,1.0,.8,0])
rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
mus*=10**((-24.5-rm(mus))/20); fx*=10**((-30.0-rm(fx))/20)
M=mus*sec*duck; F=fx*duckfx
trilha=M+F
fala=e>.7; print('voz %.1f | trilha sob a voz %.1f | diferença %.1f dB'%(rm(vz[:,fala]),rm(trilha[:,fala]),rm(vz[:,fala])-rm(trilha[:,fala])))
for a in range(0,63,3): print(a, '%.1f/%.1f'%(rm(vz[:,a*SR:(a+3)*SR]),rm(trilha[:,a*SR:(a+3)*SR])),end='  ')
def save(x,n):
    with wave.open(n,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x.T,-1,1)*32767).astype(np.int16).tobytes())
save(trilha/max(1,abs(trilha).max()),'trilha.wav'); mix=vz*.93+trilha; print('\npico',abs(mix).max()); save(mix/max(1,abs(mix).max()/.99),'mix.wav')
