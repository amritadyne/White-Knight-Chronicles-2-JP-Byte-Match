s0=open(__import__('os').environ['S']+'/u2/re3.py').read(); exec(s0[:s0.index("for A in ('00b3b30c'")])
for A in ('00b3b30c','00b3bea0'):
    s=open(S+'/keep/qz_%s.cpp'%A).read().replace('\nstatic Gv g_','\nextern Gv g_').replace('\nGv g_','\nextern Gv g_')
    import re; s=re.sub(r'(extern|static)? ?Gv g_01550c80_( = \{\{1\}\})?;','extern Gv g_01550c80_;',s); s=s.replace('METH ','')
    V=var(A,s)[:12]
    for fl in (['-O2'],['-O3','-fno-gcse'],['-O2','-finline-functions'],['-O3','-fno-exceptions'],['-O3','-fno-strict-aliasing'],['-O3','-fno-tree-pre'],['-O1'],['-O3','-funroll-loops'],['-Os'],['-O2','-fno-gcse']):
        r,D=bat.score(A,V,fl=fl); print(A,fl,r)
