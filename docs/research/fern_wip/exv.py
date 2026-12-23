# variants of sqvm/sqcompiler: sizes and scores
import sys,subprocess,itertools,pickle; sys.path.insert(0,'tools'); from beam import *
S='/tmp/claude-0/s/551377546439/scratchpad/'; T,R_,_=pickle.load(open(S+'sqc.pkl','rb')); F=load_functions(); o=Original()
def run(n,f,a,V):
    r=compile_texts(V,{k:['-O2'] for k in V})
    for k,x in r.items():
        if isinstance(x,str): print(k,x[:200]); continue
        ob=Object(x); sec,st,sz=next(y[1:] for y in ob.functions() if y[0]==f); b=ob.section_bytes(sec)[st:st+sz]; t=o.read(a,F[a]); m=reloc_masks(ob,sec,st,sz)
        import check; print(k,sz,F[a],check.compare(b,t,m))
