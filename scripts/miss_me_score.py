"""Miss Me Most | scored directly against the edited voice track. Run from the engine."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
from pathlib import Path
sr=48000
track=np.zeros(sr*40)
rng=np.random.default_rng(332)
tau=2*np.pi
def put(at,x):
    i=round(at*sr)
    track[i:i+len(x)] += x[:len(track)-i]
def note(at,k,g=.2,dec=.26,kind='felt'):
    t=np.arange(int(sr*dec*5))/sr
    p=tau*440*2**((k-69)/12)*t
    if kind=='glass':
        y=np.sin(p)+.36*np.sin(2.006*p)*np.exp(-6*t)+.16*np.sin(3.983*p)*np.exp(-14*t)
    elif kind=='bass':
        y=np.sin(p)+.48*np.sin(2*p)+.25*np.sin(3*p)*np.exp(-6*t)
    else:
        y=.56*np.sin(p*.998)+.46*np.sin(1.002*p)+(.44*np.sin(2.001*p)+.17*np.sin(3.012*p))*np.exp(-7*t)
    put(at,g*y*(1-np.exp(-t*260))*np.exp(-t/dec))
def air(at,d,g,lo,hi,attack=.12):
    t=np.arange(round(sr*d))/sr
    x=signal.sosfilt(signal.butter(3,[lo,hi],'bandpass',fs=sr,output='sos'),rng.normal(size=t.size))
    put(at,g*x/x.std()*np.interp(t/d,[0,attack,.73+.25*attack,1],[0,1,.24,0]))
def taps(at,g):
    t=np.arange(5500)/sr
    put(at,g*np.sin(tau*(70*t+2.9*(1-np.exp(-52*t))))*np.exp(-32*t))
    air(at+.247,.067,.019,4800,9700)
def bar(at,ch,motif,length=2,tense=False):
    step=length/8
    for j in [0,4]:
        taps(at+step*j,.22)
        note(at+step*j,ch[0]+(7 if j and not tense else 0),.31,.22,'bass')
    for j in [2,5,7]:
        for h,k in enumerate(ch[1:]):
            note(at+step*j+.009*h,k,.085,.113 if j!=7 else .068)
    for j,k in enumerate(motif):
        if k:note(at+j*step,k,.22 if j%2==0 else .17,.218 if not tense else .132,'glass')
# A five-note figure follows Leo, the last interval keeps changing.
for i,(ch,mel) in enumerate([
([38,57,61,66],[78,81,0,76,74,0,69,0]),([35,54,57,62],[73,74,0,0,78,0,76,0]),
([31,55,59,62],[71,0,74,71,0,69,0,0]),([33,55,61,64],[76,0,0,73,0,69,0,73]),
([38,57,61,66],[78,81,0,76,74,0,0,0])]):bar(i*1.98,ch,mel,1.98)
for i,ch in enumerate([[35,54,59,62],[31,54,59,62],[40,55,59,64],[35,54,59,62],[30,54,58,61]]):
    bar(10.01+2*i,ch,[ch[2]+12,0,0,ch[1]+12,0,0,ch[3]+12,0],tense=True)
track[int(sr*19.83):int(sr*20.12)]*=np.linspace(1,0,int(sr*20.12)-int(sr*19.83))
track[int(sr*20.12):]=0
for t,k in [(20.79,69),(21.03,74),(21.53,78),(22.57,59),(22.61,66),(22.68,73),(23.36,74),(24.24,76)]:
    note(t,k,.195,.55)
# The melody resolves at the kitchen reunion.
for at,ch,mel in [(25.76,[31,54,59,62],[78,81,0,76,74,0,0,71]),(27.63,[33,52,57,61],[73,0,0,76,0,0,74,0]),
                  (29.5,[35,54,59,62],[78,0,81,0,78,76,0,0]),(31.37,[33,55,61,64],[73,74,76,0,81,0,85,0]),
                  (33.24,[38,54,57,64],[86,0,81,0,78,0,74,0])]:
    bar(at,ch,mel,1.87)
for j,k in enumerate([50,57,62,66,73]):
    note(33.25+.044*j,k,.196,.71)
for j,k in enumerate([69,74,78]):
    note(35.07+.27*j,k,.21,.145)
for j,k in enumerate([57,54,50]):
    note(37.52+.185*j,k,.28,.103)
note(38.42,38,.34,.204,'bass')
note(38.44,74,.21,.16,'glass')
dry=track.copy()
for dt,g in [(.084,.126),(.143,.087),(.338,.069),(.517,.048)]:
    n=round(dt*sr);track[n:]+=dry[:-n]*g
for t in [1.16,5.75,13.69,14.76,15.88,18.91,25.45,29.62,32.91,35.75]:
    air(t-.31,.221,.058,790,2700,.78)
    air(t-.045,.198,.155,380,4700)
    air(t+.01,.156,.068,1900,6700)
for t,d in [(14.99,1.23),(25.73,7.51),(34.89,1.14)]:
    air(t,d,.034,650,6700,.19)
    for j in range(round(d*10)):
        air(t+rng.random()*d,.042,.029,1500,4800)
out=Path('bounce/clips/miss_me_most/audio/music.wav')
write(out,sr,np.int16(track/np.max(abs(track))*28000))
print(out)

