import os,re,sys,subprocess,sweep
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; sweep.flags(['-O3'])
m=set(open(S+'/m_now.txt').read().split())|{f[:8] for f in os.listdir(S+'/hkok')}
A=[]
for l in open('/home/user/land/build/check.log'):
    a=l[:8]
    if re.fullmatch('[0-9a-f]{8}',a) and a not in m and 0xae88ac<=int(a,16)<0xc80000: A.append(a)
from pathlib import Path
import glob
if len(A)<50:
    A=[re.search(r'([0-9a-f]{8})',l).group(1) for l in open('/home/user/land/build/check_unpruned.log') if re.match('00(ae|af|b|c[5-7])',l)]
    A=[a for a in dict.fromkeys(A) if a not in m and 0xae88ac<=int(a,16)<0xc80000]
print(len(A),flush=True)
def go(a):
    f='build/try/f_%s.cpp'%a
    if not os.path.exists(f):
        try: subprocess.run(['python3','tools/lift_try.py',a],capture_output=True,timeout=60)
        except Exception: return
    if not os.path.exists(f): return
    s=open(f).read(); r=sweep.one((a,'lift',800,s)); p=int(a,16)%16//4
    if p:
        q=sweep.one((a,'lift',801,'// the function starts at %d mod 16 in the original file\n__asm__(".text\\n'%(p*4)+'\\tnop\\n'*p+'");\n'+s))
        if q[0]<r[0]: r=q
    if r[0]<25: print('%5.1f'%r[0],a,r[2],flush=True)
with ThreadPoolExecutor(3) as p: list(p.map(go,A))
