# dg.py ADDR...: words that vary in each address's loose group (index: values), TOC and branch targets shown
import sys,pickle,struct; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); T=pickle.load(open('/tmp/claude-0/s/551377546439/scratchpad/gT.pkl','rb'))
for x in sys.argv[1:]:
    g=next(t[3] for t in T if int(x,16) in t[3]); W={a:struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])) for a in g}
    print('==',x,len(g),'words',F[g[0]]//4)
    for k in range(F[g[0]]//4):
        if (W[g[0]][k]>>26)==18:
            def t(a):
                d=W[a][k]&0x3fffffc; d-=(d&0x2000000)<<1; return a+4*k+d
            v=['%x'%t(a) for a in g]
            if len(set(v))==1: v=v[:1]
            elif all(g[0]<=t(a)<g[0]+F[g[0]] for a in g[:1]): continue
        else:
            v=[W[a][k]&0xffff for a in g]
            if len(set(v))==1: continue
            v=[('r2:' if (W[g[0]][k]>>16)&31==2 and (W[g[0]][k]>>26)>=32 else '')+str((q^0x8000)-0x8000) for q in v]
        print(k,W[g[0]][k]>>26,' '.join(v[:8]))
