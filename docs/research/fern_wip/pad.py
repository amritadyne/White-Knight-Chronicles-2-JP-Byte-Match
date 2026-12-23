# pad.py ADDR FILE OUT [MAX]: sweep the number of declarations before the code (they shift DECL_UIDs, which order operands). Writes OUT on an exact match.
import sys; sys.path.insert(0,'tools'); from beam import *
def padded(s,n):
    i=s.index('#include "wkc2.h"')+18
    return s[:i]+f'// Stands in for the declarations of the original\'s headers: their number decides the order of some operands.\ntemplate <int N> struct header_decls : header_decls<N - 1> {{}};\ntemplate <> struct header_decls<0> {{}};\ntemplate struct header_decls<{n}>;\n'+s[i:]
def sweep(jobs,ns,o=Original(),F=load_functions()):
    """jobs: {key:(addr,text)} -> {key:(n,text)}, and the best score of the rest"""
    D={};B={}
    ns=list(ns)
    for c in range(0,len(ns),24):
        T={(k,n):padded(t,n) for k,(a,t) in jobs.items() if k not in D for n in ns[c:c+24]}
        if not T: break
        ks=list(T); r=compile_texts({str(i):T[k] for i,k in enumerate(ks)},{str(i):P.flags_at(jobs[k[0]][0]) for i,k in enumerate(ks)})
        for i,x in r.items():
            k,n=ks[int(i)]; A=jobs[k][0]
            if isinstance(x,str): B.setdefault(k,9e8); continue
            ob=Object(x)
            for nm,sec,st,sz in ob.functions():
                if nm==f'.fn_{A:08x}':
                    v=R.score(ob.section_bytes(sec)[st:st+sz],o.read(A,F[A]),reloc_masks(ob,sec,st,sz))
                    if v[2]: D.setdefault(k,(n,T[(k,n)]))
                    else: B[k]=min(B.get(k,9e9),v[0])
    return D,B
if __name__=='__main__':
    A=int(sys.argv[1],16); t=open(sys.argv[2]).read()
    D,B=sweep({'x':(A,t)},range(1,int(sys.argv[4]) if len(sys.argv)>4 else 400))
    if D: open(sys.argv[3],'w').write(D['x'][1]); print(sys.argv[1],'MATCH pad',D['x'][0])
    else: print(sys.argv[1],'best',B)
