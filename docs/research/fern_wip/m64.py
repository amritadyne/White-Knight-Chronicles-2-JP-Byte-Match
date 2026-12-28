from m60 import *
f0=set()
R=[]
def t(k,x,n):
    r=compf('fn_'+a,n,x,['-O2'])
    if r=='x': print(k,ERR[-1][-300:]); return
    R.append((bat.sc(T,r[1]),k,slots(r[1])))
b=base0
end='extern "C" int fn_00bde430(P* p, const Cfg* c) { return p->in(c); }'
assert end in b
b1=b.replace('int in(const Cfg* c) {','int in(const Cfg* c) __asm__("fn_00bde430"); int inq(const Cfg* c);\n};\nint P::in(const Cfg* c) {',1)
i=b1.index(end); j=b1.rindex('};',0,i); b1=b1[:j]+b1[j+2:].replace(end,'')
t('meth',b1,1)
bv=b1.replace('int in(','virtual int in(',1); t('virt',bv,2)
b2=b1.replace('if (!Pb::init(c)) return 0; ','if (!init(c)) return 0; '); t('unq',b2,3)
vi=b1.replace('int init(const Cfg* c) {','virtual int init(const Cfg* c) {',1); t('vinit',vi,4)
# init declared inside, defined after in()
m=re.search(r'int init\(const Cfg\* c\) (\{.*?set\(c\); return 1; \})',b1)
t('later',b1.replace(m[0],'int init(const Cfg* c);',1)+'\ninline int Pb::init(const Cfg* c) '+m[1]+'\n',5)
# alloc helpers defined after
m=re.search(r'static void\* AL\(const Cfg\* c, u32 z\) (\{.*?\})',b1)
t('allater',b1.replace(m[0],'static void* AL(const Cfg* c, u32 z);',1)+'\ninline void* Pb::AL(const Cfg* c, u32 z) '+m[1]+'\n',6)
for w in ('int r; r = Pb::init(c); if (r == 0) return 0; ','bool r = Pb::init(c); if (!r) return 0; ','switch (Pb::init(c)) { case 0: return 0; } ','while (!Pb::init(c)) return 0; ','if (!((Pb*)this)->init(c)) return 0; '):
    t(w,b1.replace('if (!Pb::init(c)) return 0; ',w),7)
for r in R: print(r)
open(S+'/meth.cpp','w').write(b1)
