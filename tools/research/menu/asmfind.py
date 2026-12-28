#!/usr/bin/env python3
"""Find matched functions whose code contains a sequence of instructions, and where their source is.

    asmfind.py --build            disassemble build/obj into build/asmfind.txt (after check.py)
    asmfind.py REGEX [REGEX ...]  functions with consecutive instructions matching the regexes
                                  ('...' between two: anything within 8 instructions)

An instruction is written 'rldicl r9,r0,57,7'. Use it when a near miss differs in one odd
instruction: a function that already matches shows the source that gives it.
"""
import os,re,subprocess,sys
T='build/asmfind.txt'
def build():
    od='tools/ppu-gcc/bin/ppu-lv2-objdump'; F=[]
    for d,_,n in os.walk('build/obj/src'): F+=[os.path.join(d,x) for x in n if x.endswith('.o')]
    with open(T,'w') as o:
        for i in range(0,len(F),60):
            for l in subprocess.run([od,'-d']+F[i:i+60],capture_output=True,text=True).stdout.split('\n'):
                m=re.match(r'(\S+\.o):',l)
                if m: src=m[1][10:-2]; continue
                m=re.match(r'[0-9a-f]+ <\.?(.*)>:',l)
                if m: o.write('== %s %s\n'%(m[1],src)); continue
                m=re.match(r'\s+[0-9a-f]+:\t[0-9a-f ]+\t(\S+)\s*(.*)',l)
                if m: o.write('%s %s\n'%(m[1],re.sub(r'\s*<.*','',m[2])))
def find(P):
    R=[re.compile(p) for p in P]; good=set(re.findall(r'^([0-9a-f]{8}) .*MATCH',open('build/check.log').read(),re.M))
    n=0
    for f in open(T).read().split('== ')[1:]:
        h,*L=f.split('\n'); a=re.search(r'[0-9a-f]{8}',h)
        if good and (not a or a[0] not in good): continue
        def at(i,k):
            if k==len(R): return True
            if P[k]=='...': return any(at(j,k+1) for j in range(i,min(i+8,len(L))))
            return i<len(L) and bool(R[k].search(L[i])) and at(i+1,k+1)
        if any(at(i,0) for i in range(len(L))): print(h); n+=1
        if n>=int(os.environ.get('N',15)): break
if sys.argv[1:]==['--build']: build()
else: find(sys.argv[1:])
