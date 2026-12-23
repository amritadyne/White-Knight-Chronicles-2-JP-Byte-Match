import p7; from p7 import *
s=dict(F['00b28360'])['pansiu']; F.clear()
f0='void f(Pl** h) { Pl* p = new Pl; *h = p; p->z = 0; }'; assert f0 in s
T={'0':f0,'1':'struct Hh { Pl* p; void st() { p = new Pl; p->z = 0; } };\nvoid f(Pl** h) { ((Hh*)h)->st(); }','2':'void f(Pl** h) { Pl* p = new Pl; *(void**)h = p; p->z = 0; }','3':'void f(Pl** h) { Pl* p = new Pl; *h = p; *(bool*)&p->z = false; }',
'4':'union Hu { Pl* p; u32 w; };\nvoid f(Pl** h) { Pl* p = new Pl; ((Hu*)h)->p = p; p->z = 0; }','5':'void f(Pl** h) { Pl* p = new Pl; *h = p; ((u8*)p)[6154] = 0; }','6':'struct Hh { Pl* p; Hh() : p(new Pl) { p->z = 0; } };\nvoid f(Pl** h) { new ((void*)h) Hh; }','7':'static inline void sz(Pl* p) { p->z = 0; }\nvoid f(Pl** h) { Pl* p = new Pl; *h = p; sz(p); }','8':'static inline Pl* mk() { Pl* p = new Pl; return p; }\nvoid f(Pl** h) { Pl* p = mk(); *h = p; p->z = 0; }'}
for k,t in T.items():
    F.setdefault('00b28360',[]).append((k,s.replace(f0,t).replace('struct Pl {','inline void* operator new(unsigned int, void* p) throw() { return p; }\nstruct Pl {',1)))
    F['00b28360'].append((k+'b',F['00b28360'][-1][1].replace('u8 z;','bool z;').replace('p->z = 0','p->z = false')))
F['00b28360'].append(('L',s.replace('fl[i] = i; }','fl[i] = i; Lz }').replace('Lz','')))
if __name__=='__main__': main()
