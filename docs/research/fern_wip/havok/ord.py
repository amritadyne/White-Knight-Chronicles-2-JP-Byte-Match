import os,re,itertools,sys,subprocess
S=os.environ['S']; from concurrent.futures import ThreadPoolExecutor
src=open(S+'/hp/so_00ff1914.cpp').read(); m=re.search(r'(o->m_\d+ = d\d+; ){5}o->m_\d+ = d\d+;',src); assert m
F="-O3 -fno-strict-aliasing -fno-exceptions".split()
def run(p):
    s=src.replace(m[0],' '.join('o->m_%d = d%d;'%(x,x) for x in p)); f='build/try/zo_%s.cpp'%('_'.join(map(str,p))); open(f,'w').write(s)
    r=subprocess.run(['python3','tools/try.py',f]+F+['-d'],capture_output=True,text=True).stdout; os.remove(f)
    o=[re.search(r'stfs f\d+,(\d+)\(r5\)',l.split('|')[1]) for l in r.split('\n') if '|' in l]; o=[int(x[1]) for x in o if x][:6]; return p,o,r.split('\n')[0]
print(m[0]); import random; random.seed(1)
P=[(80,16,0,32,48,64),(64,48,32,0,16,80)]+random.sample(list(itertools.permutations((80,16,0,32,48,64))),10)
with ThreadPoolExecutor(4) as e:
  for r in e.map(run,P): print(*r)
