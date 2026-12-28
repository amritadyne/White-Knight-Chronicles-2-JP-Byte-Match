from m60 import *
i0=base0.index('if (!Pb::init(c)) return 0; '); j0=base0.rindex('return 1;'); body=base0[i0+len('if (!Pb::init(c)) return 0; '):j0+9] if 'return chk();' not in base0[i0:] else None
print(base0[i0:][:900])
W2={}
k=base0[i0:]; e=k.index(' }'); 
rest=k[len('if (!Pb::init(c)) return 0; '):]
# find end of function in() by brace matching
d=1;p=0
while d:
    d+={'{':1,'}':-1}.get(rest[p],0); p+=1
bd=rest[:p-1]; tail=rest[p-1:]
for n,(nm,w) in enumerate({'while':'while (Pb::init(c)) { %s } return 0; ','for':'for (;Pb::init(c);) { %s } return 0; ','dow':'do { if (!Pb::init(c)) break; %s } while (0); return 0; ','sw':'switch (Pb::init(c)) { default: %s case 0: return 0; } ','goto':'goto l1; l2: %s l1: if (Pb::init(c)) goto l2; return 0; '}.items()):
    x=base0[:i0]+w%bd+tail
    r=compf('fn_'+a,n,x,['-O2'])
    print(nm,(bat.sc(T,r[1]),slots(r[1])) if r!='x' else ERR[-1][-200:])
g0=base0.rindex('if (a_ ||',0,i0) if 'if (a_ ||' in base0[:i0] else base0.rindex('if (a_',0,i0)
G=base0[g0:i0]; print(G)
al=bd[:bd.index('if (!a_)')]
sep=' '.join('if (!%s) { destroy(); return 0; }'%x for x in X)
br=' '.join('if (!%s) { destroy(); break; }'%x for x in X)
fs=[];nm=[]
SET=O[0]
for lp,ck,fl,rt,st,dz in itertools.product(range(4),range(5),range(3),('int','bool'),range(2),range(2)):
    c1={0:sep+' return 1;',1:br+' return 1;',2:'if (%s) return 1; destroy(); break;'%' && '.join(X),3:'if (%s) { destroy(); break; } return 1;'%' || '.join('!'+x for x in X),4:'if (%s) { destroy(); return 0; } return 1;'%' || '.join('!'+x for x in X)}[ck]
    b={0:'while (Pb::init(c)) { %s } return 0;',1:'for (int i = Pb::init(c); i; ) { %s } return 0;',2:'while (Pb::init(c)) { al; %s } return 0;',3:'if (any) { return 0; } while (Pb::init(c)) { %s } return 0;'}[lp]
    x=base0[:i0]+(b.replace('if (any) { return 0; } ','')%(al+c1)).replace('al;','')+tail
    if fl==1: x=x.replace(G,' '.join('if (%s) return 0;'%y for y in X)+' ')
    if fl==2: x=x.replace(G,'if (%s) return 0; '%' || '.join(y+' != 0' for y in X))
    x=x.replace('int init(','%s init('%rt)
    if st: x=x.replace('set(c); return 1;','%s return 1;'%SET)
    if dz: x=x.replace('a_ = (void*)','a_ = ')
    fs.append(x); nm.append((lp,ck,fl,rt,st,dz))
R=rk(fs,nm); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]])
