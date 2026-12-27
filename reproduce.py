"""Run with Python 3.9+ from any folder. Regenerates results from frozen distances."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,gzip,hashlib
root=Path(__file__).resolve().parent
src=root/'inputs'
out=root/'results'
out.mkdir(exist_ok=True)
if not __debug__: raise SystemExit('Run without -O so that all checks execute.')
def rows(name):
    op=gzip.open if name.endswith('.gz') else open
    with op(src/name,'rt',encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)
def write(name,columns,values):
    with (out/name).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(columns.split())
        w.writerows(values)
if (root/'inputs.sha256').exists():
    for line in (root/'inputs.sha256').read_text().splitlines():
        digest,name=line.split(maxsplit=1)
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
def pair(r):
    return float(r['first']),float(r['osm'])
def short(r):
    return max(float(r[k]) for k in ['snap','osm_snap','tiger_end','osm_end'])<=0.5
t={r['tract']:r for r in rows('centers.csv.gz')}
assert len(t)==984
county=defaultdict(Counter)
tracts=defaultdict(set)
pops=Counter()
cuts=[10,15,20,30]
stats={k:Counter() for k in cuts}
sj={a:(*pair(r),0) for a,r in t.items() if r['county']=='San Joaquin'}
seen=set()
for b in rows('blocks.csv.gz'):
    i=b['GEOID20']
    tr=b['tract']
    assert i not in seen and tr==i[:11]
    seen.add(i)
    c=t[tr]
    n=c['county']
    pop=int(b['POP20'])
    assert pop>0
    pops[tr]+=pop
    h=pop-int(b['group_quarters'])
    x,y=pair(b)
    u,v=pair(c)
    if n=='San Joaquin': sj[i]=(x,y,pop)
    for d in cuts:
        a=stats[d]
        far=min(x,y)>=d
        miss=far and max(u,v)<d
        rev=max(x,y)<d and min(u,v)>=d
        for z in ([a,county[n]] if d==15 else [a]):
            z.update(dict(population=pop,far=pop*far,missed=pop*miss,reverse=pop*rev,missed_blocks=int(miss),
                          conflict=pop*((x>=d)!=(y>=d)),tiger=x*pop,osm=y*pop))
        if d==15:
            if miss: tracts[n].add(tr)
            a.update(dict(hh=h,hhmiss=h*miss))
            if short(c) and short(b): a.update(dict(short=pop,shortmiss=pop*miss))
assert len(seen)==57466 and len(county)==9 and all(pops[i]==int(r['pop20']) for i,r in t.items())
a=stats[15]
assert (a['population'],a['far'],a['missed'],a['reverse'],a['missed_blocks'])==(4330191,317182,20968,17589,922)
for d,z in stats.items(): print(d,dict(z))
fields='population far missed reverse missed_blocks conflict'.split()
def pack(z): return [z[k] for k in fields]
write('counties.csv','county '+' '.join(fields)+' missed_tracts mean_tiger mean_osm',
      [[n,*pack(z),len(tracts[n]),round(z['tiger']/z['population'],5),round(z['osm']/z['population'],5)] for n,z in sorted(county.items())])
write('regional.csv','miles '+' '.join(fields),[[d,*pack(z)] for d,z in stats.items()])
write('restrictions.csv','subset population missed',[['household',a['hh'],a['hhmiss']],['short_connectors',a['short'],a['shortmiss']]])
# Independent calculation of all roster results. For each cutoff, a point
# is still far if no included address reaches it in less than that distance.
loc=['A','B','C','D','198','209','886','H']
linden={'06077004704','06077004800'}
pts=list(rows('sj_distances.csv.gz'))
assert len(pts)==len(sj)==8600 and {r['origin'] for r in pts}==set(sj)
masks=defaultdict(set)
wt={}; li=set(); blocks=set(); reduced=0
for r in pts:
    i=r['origin']
    if len(i)==15: blocks.add(i)
    wt[i]=int(r['weight'])
    if i[:11] in linden: li.add(i)
    assert wt[i]==sj[i][2]
    deltas=[]
    for j,m in enumerate('to'):
        ds=[float(r[m+'_'+k]) for k in ['fixed']+loc]
        base=float(r[m+'_base'])
        assert max(abs(base-sj[i][j]),abs(base-min(ds[0],*ds[5:8])))<1e-6
        deltas.append(base-min(ds))
        for d in cuts:
            for k,dist in enumerate(ds):
                if dist<d: masks[m,d,k].add(i)
    if min(deltas)>=1: reduced+=wt[i]
def metrics(g):
    return [sum(map(wt.get,g)),len(g&blocks),len(g-blocks)]
assert len(blocks)==8426 and metrics(li)==[10522,len(li&blocks),2] and reduced==5592
ref=list(rows('scenarios.csv'))
assert len(ref)==len({(r['scenario'],r['cut_miles']) for r in ref})==1024
results={}
for row in ref:
    key=row['scenario']; d=int(row['cut_miles'])
    assert len(key)==8 and set(key)<=set('01') and d in cuts
    sets=[]
    for m in 'to':
        g=set(sj)-masks[m,d,0]
        for k,bit in enumerate(key,1):
            if bit=='1': g-=masks[m,d,k]
        sets.append(g)
    sets.append(sets[0]&sets[1])
    obs=[]
    for group in sets: obs.extend(metrics(group)+metrics(group&li))
    assert obs==list(map(int,list(row.values())[3:])),(key,d)
    if d==15: results[key]=sets[-1]
assert results['00001110']==results['11111111']
assert all(max(sj[i][:2])<15 for i in sj if len(i)==11)
names={'11111111':'Both','11111110':'Hospital only','11111101':'West H Street only','11111100':'Neither'}
oak=[[s,n,*metrics(results[s]),*metrics(results[s]&li)] for s,n in names.items()]
write('oakdale.csv','scenario sites residents blocks centers linden_residents linden_blocks linden_centers',oak)
delta=results['11111100']-results['11111111']
assert metrics(delta)==[183,7,0] and metrics(delta&li)==[125,5,0]
assert all(i[:11]=='06077004800' for i in delta&li)
assert all(results['11111111']<=r for r in results.values())
print('Oakdale',oak)
print('Residents at or above 15 miles, across 256 lists:',sorted(set(metrics(r)[0] for r in results.values())))
print('Passed all 1,024 comparisons of 18 measures each. Both distances fell at least one mile for',reduced,'residents.')
# Additional two-network sensitivity. Both scales must use the same list.
other=Counter()
for b in rows('blocks.csv.gz'):
    tr=t[b['tract']]
    x,y=float(b['tiger_omit635']),float(b['omit635'])
    u,v=float(tr['tiger_omit635']),float(tr['omit635'])
    w=int(b['POP20'])
    far=min(x,y)>=15
    miss=far and max(u,v)<15
    rev=max(x,y)<15 and min(u,v)>=15
    other.update(dict(population=w,far=far*w,missed=miss*w,reverse=rev*w,missed_blocks=int(miss),conflict=w*((x>=15)!=(y>=15))))
write('coalinga.csv','model '+' '.join(fields),[['original',*pack(a)],['omit_635',*pack(other)]])
print('Omit 635 on both scales:',dict(other))
for mask,group in results.items():
    assert metrics(group)[0]==2666+72*(mask[4]=='0')+183*(mask[6:]=='00')
print('Checked the four possible 15-mile totals across 256 lists.')
assert all(group<=results['00000000'] for group in results.values())
assert metrics(results['00000000'])==[2921,117,0]
assert all(metrics(g)[1]==107+3*(s[4]=='0')+7*(s[6:]=='00') for s,g in results.items())
assert sum(map(len,tracts.values()))==57
assert (other['far'],other['missed'])==(351449,19863)
assert (a['hh'],a['hhmiss'],a['short'],a['shortmiss'])==(4225268,20487,4247144,15737)
print('All checks passed. Frozen-distance analysis only.')
