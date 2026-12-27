# distance of whole files through tools/try.py -d (for symbols that are not a free function f)
import subprocess,re,difflib,os
from concurrent.futures import ThreadPoolExecutor
def nrm(s):
    s=re.sub(r'<.*','',s); s=s.split('#')[0].strip(); p=s.split(None,1)[1] if ' ' in s else s
    p=p.strip()
    if re.match(r'b[a-z]*[+-]? ',p): p=re.sub(r'(0x[0-9a-f]+|[0-9a-f]+)$','',p)
    if p=='ld r2,40(r1)' or p=='ori r0,r0,0': p='nop'
    if '(r2)' in p: p=p.split(' ')[0]+' toc'
    return p
def one(a):
    i,src,addr,fl=a; fn='build/try/qx_w%d.cpp'%i; open(fn,'w').write(src)
    o=subprocess.run(['python3','tools/try.py',fn]+fl+['-d'],capture_output=True,text=True).stdout
    if '100.00% MATCH' in o: return 0,[]
    L=[];R=[]
    for l in o.split('\n'):
        if ' | ' in l:
            x,y=l[2:].split(' | ',1)
            if x.strip(): L.append(nrm(x))
            if y.strip(): R.append(nrm(y))
    R=[r for r in R if r!='ori r0,r0,0']; 
    d=[x for x in difflib.unified_diff(L,R,lineterm='',n=1) if not x.startswith(('---','+++'))]
    return (sum(1 for x in d if x[0] in '+-') if R else 999),d
def score(addr,V,fl=['-O2']):
    with ThreadPoolExecutor(4) as e: return list(e.map(one,[(i,v,addr,fl) for i,v in enumerate(V)]))
