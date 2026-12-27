import os,re,itertools,random,bat,kp,sys
S=os.environ['S']; random.seed(11)
H='typedef unsigned int u32; typedef unsigned char u8;\n'
FN={'00e79f70':dict(zip([4,0,44,24,28,32,36],'00e7a0c4 00e7a0f0 00e7a1f8 00e7a144 00e7a024 00e79ff8 00e79fcc'.split())),
'00e75368':dict(zip([4,0,44,24,28,32,36],'00e7a0c4 00e7a0f0 00e765a0 00e754bc 00e7541c 00e753f0 00e753c4'.split())),
'00e73f0c':dict(zip([4,0,44,24,28,32,36],'00e7a0c4 00e7a0f0 00e74868 00e740a8 00e74008 00e73fdc 00e73fb0'.split()))}
def src(a,order,ctor):
    F=FN[a]; h=H+''.join('extern "C" void fn_%s();\n'%x for x in sorted(set(F.values())))
    st={o:'m_%d = fn_%s;'%(o,F[o]) for o in F}; st.update({o:'m_%d = 0;'%o for o in (8,12,16,20,40)}); st[48]='m_48 = 1;'
    mem=' '.join('void (*m_%d)();'%o for o in range(0,48,4))+' u8 m_48, m_49, m_50;'
    pre=' '.join(st[o] for o in (8,12,16,20,24,28,32,36,40,44,0,4) if o in ctor)
    body=' '.join('o.'+st[o] for o in order)
    return h+'struct Fu { %s Fu() { %s } };\n'%(mem,' '.join(st[o] for o in ctor))+'void f(Fu& o) { %s }\n// as ._Z1fR2Fu %s\n'%(body,a)
A=[0,4,24,28,32,36,44,48,8,12,16,20,40]
a='00e79f70'; best=None; cur=[0,48,44,20,24,28,32,36,4,40,8,12,16]
O=[cur,[0,4,8,12,16,20,24,28,32,36,40,44,48],[8,12,16,20,40,0,4,44,24,28,32,36,48],[0,4,44,40,8,12,16,20,24,28,32,36,48],[0,4,44,40,20,16,12,8,24,28,32,36,48],[0,4,8,12,16,40,20,24,28,32,36,44,48],[4,0,44,20,24,28,32,36,40,8,12,16,48],[0,44,20,24,28,32,36,40,8,12,16,4,48],[0,44,20,24,28,32,36,4,40,8,12,16,48],[0,44,24,28,32,36,4,20,40,8,12,16,48],[0,44,20,24,28,32,36,40,4,8,12,16,48]]
bs=999
for it in range(40):
    r,D=bat.score(a,[src(a,o,()) for o in O]); k=min(range(len(r)),key=lambda i:r[i])
    if r[k]<bs: bs=r[k]; cur=O[k]; dd=D[k]; print(it,bs,cur,flush=True)
    if bs==0: break
    O=[]
    for _ in range(40):
        o=cur[:]
        for _ in range(random.choice([1,1,2])): x=o.pop(random.randrange(13)); o.insert(random.randrange(13),x)
        O.append(o)
if bs: bat.show(a,dd,900); print(getattr(bat.comp,'err','')[:300])
else:
    for a in FN: print(kp.keep(a,src(a,cur,())))
