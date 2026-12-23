import pickle,collections,sys; sys.path.insert(0,'tools'); from common import *
S='/tmp/claude-0/s/551377546439/scratchpad/'; out,ext=pickle.load(open(S+'sqm.pkl','rb')); T,R,_=pickle.load(open(S+'sqc.pkl','rb')); F=load_functions()
for n,r in R.items():
    if isinstance(r,str) or n.startswith('sqstd'): continue
    ob=Object(r); l=sorted(ob.functions(),key=lambda x:(x[1],x[2])); p='?'
    for f,sec,st,sz in l:
        if f in out: p='%x'%out[f][0]
        else: print(n,ob.sections[sec]['name'][:40],f[:50],sz,'after',p)
