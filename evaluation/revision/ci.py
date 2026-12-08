import json,random,math
S=__import__('os').environ['WORK']  # holds dl/{tool,pandapower,dronekit}, venv/ and work/; E=S+'/dl/tool/evaluation'
E=S+'/dl/tool/evaluation'
L=json.load(open(E+'/validation/data/labels.json'))
shas={p:[c['sha'] for c in json.load(open(f'{E}/validation/data/{p}_raw.json'))] for p in ('dk','pp')}
cov={r['id']:r for r in json.load(open(E+'/validation/data/compare.json'))['cov'] if r['sample']=='fresh'}
default_hit={'dk3-19-004','dk3-19-005','dk3-21-003','pp3-48-000'}
M={}
for p in ('dk','pp'):
    for r in json.load(open(f'{S}/work/magic_fresh_{p}.json')): M[r['sha']]=r
ml={(s,m['file'],m['line']) for s,r in M.items() for t in r['tools'].values() for m in t['messages'] if m['on_added'] and m['code'] in('PLR2004','R2004')}
A=[x for x in L if x['label']=='A']
mh={x['id'] for x in A if (x['sha'],x['file'],x['line']) in ml}
print('magic hit ids',mh,'unique default',len(A)-len(default_hit),'with magic',len(A)-len(default_hit|mh))
info=lambda x: x['category'] in('parse','formatting','skipped') or (x['category']=='linkage' and x['reason'].startswith('forward'))
by={}
for x in L: by.setdefault(x['sha'],[]).append(x)
def stats(items):
    a=[x for x in items if x['label']=='A']; f=[x for x in items if not info(x)]
    return (len(a)/len(items), sum(x['label']=='A' for x in f)/len(f) if f else None,
            sum(x['id'] not in default_hit for x in a)/len(a) if a else None,
            sum(x['id'] not in default_hit|mh for x in a)/len(a) if a else None)
print('point',stats(L))
rng=random.Random(1); res=[[],[],[],[]]
for _ in range(10000):
    it=[]
    for p in shas:
        for s in rng.choices(shas[p],k=50): it+=by.get(s,[])
    for i,v in enumerate(stats(it)):
        if v is not None: res[i].append(v)
for r in res: r.sort(); print(round(100*r[int(.025*len(r))],1), round(100*r[int(.975*len(r))],1))
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return (round(100*(c-h)),round(100*(c+h)))
for k,n in [(16,47),(16,38),(12,50),(12,35),(2,50),(13,41)]: print(k,n,round(100*k/n,1),wil(k,n))
