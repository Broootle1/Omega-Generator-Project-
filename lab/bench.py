"""Generate a randomized confirmation sheet or analyze completed RMS data."""
import csv,random,sys,statistics as st,math
fields='block Hz mode piezo_ohm coil_ohm piezo_Vrms coil_Vrms base_peak_m_s2 peak_mm notes'.split()
configs={'both':[150000,430],'coil':[0,390],'piezo':[150000,0],'reference':[140000,1200]}
def plan():
    rng=random.Random(141)
    for b in range(1,6):
        for h in rng.sample(range(76,93),17):
            for name in rng.sample(list(configs),4):
                yield [b,h/4,name,*configs[name],'','','','','']
def analyze(file):
    values={};settings={}
    for row in csv.DictReader(file):
        b,h,name=int(row['block']),float(row['Hz']),row['mode']
        key=b,h,name
        if key in values: raise ValueError('Duplicate '+str(key))
        rp,re,vp,ve,a,x=[float(row[k]) for k in fields[3:9]]
        if not all(math.isfinite(z) and z>=0 for z in [rp,re,vp,ve,a,x]) or a<=0: raise ValueError(key)
        if [bool(rp),bool(re)]!=list(map(bool,configs[name])):raise ValueError('Check open branches')
        if settings.setdefault(name,(rp,re))!=(rp,re):raise ValueError('Loads changed')
        values[key]=(a,1e6*sum(v*v/r for v,r in [(vp,rp),(ve,re)] if r))
    if set(values)!={tuple(row[:3]) for row in plan()}:raise ValueError('Check missing or extra rows')
    diff=[]
    for b in range(1,6):
        d=[]
        for j in range(76,93):
            group=[values[b,j/4,n] for n in configs]
            acc=[r[0] for r in group]
            if max(acc)>1.02*min(acc):raise ValueError(('Acceleration mismatch',b,j/4))
            d.append(group[0][1]-group[1][1])
        diff.append(st.mean(d))
    m=st.mean(diff);half=2.77645*st.stdev(diff)/math.sqrt(5)
    print('Paired block differences (uW)',diff,'mean',m,'95% t interval, repeatability only',m-half,m+half)
    return m
if __name__=='__main__':
    if len(sys.argv)==1:
        w=csv.writer(sys.stdout);w.writerow(fields);w.writerows(plan())
    else:
        with open(sys.argv[1]) as file:analyze(file)
