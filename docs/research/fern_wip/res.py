# res.py MAX NEAR...: best near state per function with only the differing lines (batched)
import sys,pickle,re,os; sys.path.insert(0,'tools'); from beam import *; import beam
from diff import instructions, objdump
from pathlib import Path
from multiprocessing import Pool
P._worker_init(); beam._W.update(P._W); C={}; Fn=load_functions()
m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
try: m|=set(pickle.load(open('/tmp/claude-0/s/551377546439/scratchpad/w6.pkl','rb')))
except Exception: pass
for f in sys.argv[2:]:
    for a,x in pickle.load(open(f,'rb')).items():
        if a not in m and (a not in C or x[0]<C[a][0]): C[a]=x
L=sorted((x[0],a) for a,x in C.items() if x[0]<=int(sys.argv[1]))
def text(ls): return [re.sub(r'<[.]?(?:fn|stub)_.*?>','',re.sub(r'f{12}(?=[0-9a-f]{4}\b)','',x[1].split('#')[0])).strip() for x in ls]
def key(x):
    x=re.sub(r'(?<=\(r2\)).*','',re.sub(r'^(lwz|lfs|lfd|addi)( \w+,)-?\w+\(r2\)',r'\1\2TOC(r2)',x))
    return re.sub(r'(^b\w*[+-]? (?:cr\d,)?)(?:0x)?[0-9a-f]+(?: .*)?$',r'\1',x)
def job(ch):
    T={};out=[]
    for s,a in ch:
        v=C[a][1]; d,c,k=v[-3:]; T[a]=file_text([],k,[(a,d,c)])
    try: R_=compile_texts(T,{a:P.flags_at(a) for a in T})
    except Exception as e: return ['# '+repr(e)[:100]]
    for s,a in ch:
        t=R_[a]
        if isinstance(t,str): continue
        o='/tmp/res_%d.o'%os.getpid(); open(o,'wb').write(t)
        b=re.search(rf'^[0-9a-f]+ <\.fn_{a:08x}>:\n(.*?)(?:\n\n|\Z)',objdump(['-dr',o]),re.S|re.M)
        if not b: continue
        A=text(instructions(objdump(['-D',f'--start-address={a:#x}',f'--stop-address={a+Fn[a]:#x}','orig/EBOOT.elf']))); B=text(instructions(b.group(1))); d=[]
        for op,i1,i2,j1,j2 in SequenceMatcher(None,[key(x) for x in A],[key(x) for x in B],autojunk=False).get_opcodes():
            if op=='equal': continue
            for i in range(max(i2-i1,j2-j1)): d.append(re.sub(r'\s+',' ',(A[i1+i] if i1+i<i2 else '')+' | '+(B[j1+i] if j1+i<j2 else '')).strip())
        out.append('%08x %d %d %s'%(a,s,Fn[a],' ; '.join(d)[:260]))
    return out
with Pool(int(os.environ.get('N','3'))) as p:
    for r in p.imap(job,[L[i:i+24] for i in range(0,len(L),24)]):
        for x in r: print(x,flush=True)
