"""OCLEM 0.15. Frequency-only load selection on independent steady-state draws."""
import csv
import numpy as np
from screen import model,scenarios

def run():
    train,test=scenarios(14),scenarios(1401)
    candidates=[0,100,150,220,270,330,390,430,470,510,560,620,680,750,820,1000,1200,1800,2200]
    def evaluate(data):
        return np.array([model(150000,s,*data)[0] for s in candidates])*1e6
    fit,hold=evaluate(train),evaluate(test)
    base=np.argmax(fit.mean(axis=1))
    assert candidates[base]==430
    bins=np.arange(19,23.01,.5)
    chosen=np.full(len(test[0]),-1)
    with open('policy.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['low_Hz','high_exclusive_Hz','coil_ohm_zero_open','test_count','fixed_uW','selected_uW'])
        for lo,hi in zip(bins,bins[1:]):
            a,b=[(s[0]>=lo)&(s[0]<hi) for s in (train,test)]
            idx=np.argmax(fit[:,a].mean(axis=1))
            chosen[b]=idx
            writer.writerow([lo,hi,candidates[idx],sum(b),hold[base,b].mean(),hold[idx,b].mean()])
    assert np.all(chosen>=0)
    baseline=hold[base].mean()
    selected=hold[chosen,np.arange(len(chosen))].mean()
    ceiling=hold.max(axis=0).mean()
    assert selected<=ceiling and baseline<=ceiling
    print('fixed, selected, ideal per-draw upper bound (uW)',baseline,selected,ceiling)
    print('gross difference (uW)',selected-baseline,'percent',100*(selected/baseline-1))
if __name__=='__main__':run()
