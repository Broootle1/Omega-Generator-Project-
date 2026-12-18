"""Omega OCLEM 0.14 | CC0 | Python 3 + NumPy. Run in this directory."""
import numpy as np, csv
from itertools import product
def model(r,s,f,q=37,k=1586,m=.092,t=.00073,g=13.158,a=1):
    w=2*np.pi*f
    y=(0 if r==0 else 1/r)+1j*w*52.1e-9
    h=0 if s==0 else 1/(145+s+1j*w*.0316)
    b=np.sqrt(k*m)/q
    v=m*a/(b+1j*(w*m-k/w)+t*t/y+g*g*h)
    p=0*abs(v) if not r else abs(t*v/y)**2/(2*r)
    i=g*v*h
    e=s*abs(i)**2/2
    power=m*a*v.real/2
    residual=power-p-e-(b*abs(v)**2+145*abs(i)**2)/2
    assert np.max(abs(residual))<1e-13
    return p+e,p,e,power,abs(v)/w
def scenarios(seed):
    u=np.random.default_rng(seed).uniform
    return (u(19,23,10000),37*u(.8,1.2,10000),1586*u(.95,1.05,10000),.092*u(.98,1.02,10000),.00073*u(.9,1.1,10000),13.158*u(.9,1.1,10000))
if __name__=='__main__':
    R=[47000,68000,100000,120000,130000,150000,180000,220000,330000,470000]
    S=[100,150,220,270,330,390,430,470,510,560,620,680,750,820,1000,1200,1800,2200]
    train=scenarios(14)
    test=scenarios(1401)
    def choose(rs,ss):
        return max(product(rs,ss),key=lambda x:model(*x,*train)[0].mean())
    configs={'reference':(140000,1200),'coil':choose([0],S),'piezo':choose(R,[0]),'both':choose(R,S)}
    with open('results.csv','w') as fh,open('response.csv','w') as gh:
        table=csv.writer(fh);curve=csv.writer(gh)
        table.writerow('mode Rp_ohm_zero_open Re_ohm_zero_open mean_mW p05_mW median_mW p95_mW input_mean_mW fraction_over_1mm'.split())
        curve.writerow('mode Hz total_mW piezo_mW coil_mW input_mW peak_mm'.split())
        for name,pair in configs.items():
            o,p,e,pin,x=model(*pair,*test)
            row=[name,*pair,o.mean()*1000,*np.percentile(o*1000,[5,50,95]),pin.mean()*1000,np.mean(x>.001)]
            table.writerow(row);print(row)
            for f in np.linspace(15,27,241):
                curve.writerow([name,f,*np.multiply(model(*pair,f),1000)])
    for key in ['coil','reference']:
        z=model(*configs['both'],*test)[0];ref=model(*configs[key],*test)[0]
        print(key,'ratio of means',z.mean()/ref.mean(),'win fraction',np.mean(z>ref))
    assert model(0,0,21)[0]==0 and model(130000,430,21,a=0)[0]==0
    print('21 Hz',model(*configs['both'],21))
