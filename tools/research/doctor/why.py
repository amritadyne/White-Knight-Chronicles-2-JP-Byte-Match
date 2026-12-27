"""Why does each value sit in its register?  python tools/research/doctor/why.py ADDR SOURCE.cpp
Lists the pseudos that global allocation placed: ours, the original's register, uses, live length, priority."""
import sys; sys.path[:0]=['tools/research/doctor','tools','tools/research']
import re, io, tarfile, subprocess, os, math
from collections import Counter, defaultdict
import logic as L, permute as P, check as C
from vt import *
def dumps(a, text):
    fl=[f for f in P.flags_at(a)]
    buf=io.BytesIO()
    with tarfile.open(fileobj=buf,mode='w') as tf:
        tf.add('include',arcname='include'); d=text.encode(); i=tarfile.TarInfo('x.cpp'); i.size=len(d); tf.addfile(i,io.BytesIO(d))
    cmd='tar xf - && /c/bin/ppu-lv2-g++ %s -Iinclude -da -dp -S x.cpp -o x.s 2>err.txt; tar cf - x.cpp.*greg x.cpp.*lreg x.cpp.*flow2 x.s err.txt 2>/dev/null'%' '.join(f for f in fl if f!='-c')
    r=subprocess.run(['docker','run','--rm','-i',C._image(),'sh','-c',cmd],input=buf.getvalue(),capture_output=True)
    out={}
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as tf:
        for m in tf.getmembers(): out[m.name.split('.')[-1]]=tf.extractfile(m).read().decode(errors='replace')
    return out
def part(t,a):
    """the dump of one function"""
    x=re.split(r'(?m)^;; Function ',t)
    for p in x:
        if ('%08x'%a) in p.split('\n',1)[0] and 'stub' not in p.split('\n',1)[0]: return p
    return x[-1]
def why(a,text,show=True):
    n='%08x'%a; D=dumps(a,text)
    if 'greg' not in D: print(D.get('txt','')[:400]); return
    l,g=part(D['lreg'],a),part(D['greg'],a)
    use={}
    for m in re.finditer(r'Register (\d+) used (\d+) times across (\d+) insns(.*)',l): use[int(m[1])]=(int(m[2]),int(m[3]),m[4])
    disp={int(p):int(h) for p,h in re.findall(r'(\d+) in (\d+)\b',g[g.find('Register dispositions'):].split('\n\n')[0])}
    order=[int(x) for x in re.findall(r'\b(\d+)\b',re.sub(r'\(\d+\)','',(re.search(r'regs to allocate:(.*)',g) or [0,''])[1]))]
    o=compile_texts({n:text},P.flags_at(a))[n]; p='build/doctor/%s.why.o'%n; Path(p).write_bytes(o)
    X,Y=L.original(a),L.ours(a,p); pos=defaultdict(Counter)
    ka=[re.sub(r'\b[rf]\d+\b','R',x[0]+' '+','.join(x[1]) if x[2] is None and x[3] is None else x[0]) for x in X]
    kb=[re.sub(r'\b[rf]\d+\b','R',x[0]+' '+','.join(x[1]) if x[2] is None and x[3] is None else x[0]) for x in Y]
    from difflib import SequenceMatcher
    for op,i1,i2,j1,j2 in SequenceMatcher(None,ka,kb,autojunk=False).get_opcodes():
        if op=='equal':
            for i,j in zip(range(i1,i2),range(j1,j2)):
                for u,v in zip(re.findall(r'\b[rf]\d+\b',X[i][4]),re.findall(r'\b[rf]\d+\b',Y[j][4])): pos[v][u]+=1
    body=g[g.find('(insn'):] if '(insn' in g else ''
    first={}
    for ln in re.finditer(r'\(set \(reg[^ ]* (\d+)[^\n]*',l): first.setdefault(int(ln[1]),' '.join(l[ln.start():ln.start()+190].split())[:150])
    rows=[]
    for q in order:
        if q not in disp: rows.append((q,'spilled',None)); continue
        h=disp[q]; name='r%d'%h if h<32 else 'f%d'%(h-32); rows.append((q,name,pos[name].most_common(2)))
    if show:
        print('order  value   uses  live  prio   ours  original wants   set by')
        for i,(q,name,w) in enumerate(rows):
            r,lv,ex=use.get(q,(0,0,'')); pr=int(math.log2(r))*r*10000//max(lv,1) if r else 0
            print('%4d %6d %6d %5d %6d  %5s  %-14s %s'%(i,q,r,lv,pr,name,'?' if not w else ' '.join('%s*%d'%z for z in w),first.get(q,'')[:80]))
    return rows,use,D
if __name__=='__main__': why(int(sys.argv[1],16),Path(sys.argv[2]).read_text(encoding='utf8'))
