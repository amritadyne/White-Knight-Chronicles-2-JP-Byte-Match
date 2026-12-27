import os; S=os.environ['S']; exec(open(S+'/x118.py').read().split("a='00e79f70'; best")[0])
import itertools
def nm(z): return {k:'00'+v for k,v in z.items()}
C={'00e7a458':({4:'e7a0c4',0:'e7a0f0',44:'e7a1f8',24:'e7a144',28:'e7a024',32:'e79ff8',36:'e79fcc'},-1,9),
'00e741a4':({4:'e7a0c4',0:'e7a0f0',44:'e74868',24:'e740a8',28:'e74008',32:'e73fdc',36:'e73fb0'},-1,8),
'00e8750c':({0:'e87250',4:'e87b68',16:'e87050',20:'e870c8',44:'e875c8',40:'e87340',8:'e87138',12:'e871c0'},'a','b'),
'00d7cc68':({16:'d7cd84',36:'d7ce14',24:'d7cef0',28:'d7cea4',32:'d7ce5c',20:'d7cd3c',12:'d7cdcc',0:'d7cff4',44:'d7cf8c',4:'d7cf44'},-1,-1)}
ORD=[0,44,40,8,12,16,20,24,28,32,36,4,48]
def mk(a,order,bz,byt,inl,ct):
    F,x,y=C[a]; F=nm(F); h=H+''.join('extern "C" void fn_%s();\n'%q for q in sorted(set(F.values())))
    mem=' '.join('void (*m_%d)();'%o for o in range(0,48,4))+' %s m_48, m_49, m_50;'%byt
    st={o:'m_%d = %s;'%(o,'fn_'+F[o] if o in F else '0') for o in range(0,48,4)}; st[48]='m_48 = 1;'
    cz={'':'', 'z':' Fu() { m_49 = 0; m_50 = 0; }','z2':' Fu() { m_50 = 0; m_49 = 0; }','i':' Fu() : m_49(0), m_50(0) {}'}[ct]
    s=h+('struct hkBool { char b; hkBool() {} hkBool(bool x) : b(x) {} };\n' if byt=='hkBool' else '')+'struct Fu { %s%s };\nstruct Dp { int rg(Fu& f, int a, int b) __asm__("fn_00d7ad00"); };\n'%(mem,cz)
    body=' '.join('o.'+st[o] for o in order)
    if inl: s+='static inline void in(Fu& o) { %s }\n'%body; body='in(o);'
    par=', int a, int b' if x=='a' else ''
    s+='%s f(Dp* d%s) { Fu o; %s %s %sd->rg(o, %s, %s); }\n// as ._Z1fP2Dp%s %s\n'%('int' if a=='00d7cc68' else 'void',par,body,bz if not ct else '','return ' if a=='00d7cc68' else '',x,y,'ii' if par else '',a)
    return s
for a in C:
    O=[mk(a,o,bz,by,inl,ct) for o in (ORD,ORD[:-1],[48]+ORD[:-1],[0,4,8,12,16,20,24,28,32,36,40,44,48]) for ct in ('','z','z2','i') for bz in (['o.m_49 = 0; o.m_50 = 0;','o.m_50 = 0; o.m_49 = 0;'] if not ct else ['']) for by in ('u8','hkBool','bool') for inl in (0,1)]
    if 48 not in O: pass
    r=[];D={}
    for i in range(0,len(O),50): x,d=bat.score(a,O[i:i+50]); r+=x; D.update({i+k:v for k,v in d.items()})
    k=min(range(len(r)),key=lambda i:r[i]); print(a,sorted(set(r))[:6],k,getattr(bat.comp,'err','')[:200] if r[k]>900 else '')
    if r[k]==0: print(kp.keep(a,O[k]))
    elif r[k]<900: bat.show(a,D[k],700); open(S+'/keep/hj_%s.cpp'%a,'w').write(O[k])
