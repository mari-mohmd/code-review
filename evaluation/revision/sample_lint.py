import json,random,subprocess,collections,re
S=__import__('os').environ['WORK']  # holds dl/{tool,pandapower,dronekit}, venv/ and work/; E=S+'/dl/tool/evaluation'
E=S+'/dl/tool/evaluation'
pool=collections.defaultdict(list)
for p,repo in (('dk','dronekit'),('pp','pandapower')):
    for r in json.load(open(f'{E}/validation/data/bl_fresh_{p}.json')):
        for t,v in r['tools'].items():
            for m in v['messages']:
                if m['on_added']: pool[t].append({'repo':repo,'sha':r['sha'],**m})
rng=random.Random(2028)
sel={t:(v if len(v)<=50 else rng.sample(v,50)) for t,v in sorted(pool.items())}
json.dump({'pool':{t:len(v) for t,v in pool.items()},'sel':sel},open(S+'/work/lint_sample.json','w'))
cache={}
def line(m):
    k=(m['repo'],m['sha'],m['file'])
    if k not in cache: cache[k]=subprocess.run(['git','-C',f"{S}/dl/{m['repo']}",'show',f"{m['sha']}:{m['file']}"],capture_output=True,text=True,errors='replace').stdout.split('\n')
    return cache[k][m['line']-1].strip()[:90]
for t,v in sel.items():
    print('=====',t,len(pool[t]))
    for i,m in enumerate(sorted(v,key=lambda m:(m['sha'],m['file'],m['line']))):
        print(f"{i} {m['sha'][:6]} {m['file'].split('/')[-1]}:{m['line']} {m['code'].replace('invalid-syntax:','SYN')} {m['msg'][:60]} || {line(m)}")
