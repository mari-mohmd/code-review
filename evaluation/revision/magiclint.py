import sys,json,os,re,subprocess,tempfile,shutil
S=__import__('os').environ['WORK']  # holds dl/{tool,pandapower,dronekit}, venv/ and work/; E=S+'/dl/tool/evaluation'
E=S+'/dl/tool/evaluation'
sys.path.insert(0,E+'/validation/scripts'); sys.path.insert(0,E+'/scripts')
import importlib.util
spec=importlib.util.spec_from_file_location('bl',E+'/validation/scripts/baseline_linters.py'); bl=importlib.util.module_from_spec(spec); spec.loader.exec_module(bl)
vb=S+'/venv/bin/'
bl.TOOLS={"ruff":[vb+"ruff","check","--no-cache","--output-format","concise","--isolated","--select","PLR2004"],
 "pylint":[vb+"python","-m","pylint","--output-format=parseable","--score=n","--persistent=n","--jobs=1",
   "--load-plugins=pylint.extensions.magic_value","--disable=all","--enable=magic-value-comparison"]}
bl.LINE_RE['pylint']=re.compile(r"^(?P<file>[^:]+):(?P<line>\d+): \[(?P<code>[A-Z]\d+)[^\]]*\] (?P<msg>.*)$")
for name,raw,repo in [('fresh_dk',E+'/validation/data/dk_raw.json','dronekit'),('fresh_pp',E+'/validation/data/pp_raw.json','pandapower'),
                      ('first_dk',E+'/data/dk_raw_v2.json','dronekit'),('first_pp',E+'/data/pp_raw_v2.json','pandapower')]:
    bl.run(raw,S+'/dl/'+repo,f'{S}/work/magic_{name}.json')
