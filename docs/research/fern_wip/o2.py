import o1; from o1 import *
s=dict(F['00b27f08'])['a0i']; F.clear()
a='Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i];'
assert a in s
S1=['Pl* p = *h;','Nd* r = 0;','u16 i = k->i;']
AS=['if (i <= 127) r = &p->e[i];','if (i <= 127) r = p->e + i;','r = i <= 127 ? &p->e[i] : 0;','if (i > 127) r = 0; else r = &p->e[i];','if (i < 128u) r = &p->e[(int)i];','if (!(i > 127)) r = (Nd*)((char*)p + 776) + i;','if ((int)i < 128 && (int)i >= 0) r = &p->e[i];']
n=0
for q in itertools.permutations(S1):
    for j,x in enumerate(AS):
        F.setdefault('00b27f08',[]).append(('%d%d'%(n,j),s.replace(a,' '.join(q)+' '+x)))
    n+=1
i0=s.index('void f(Pl** h'); hd=s[:i0]; bd=s[i0:]
IN={'A':('static inline Nd* at(Pl* p, u16 i) { Nd* r = 0; if (i <= 127) r = &p->e[i]; return r; }\n','u16 i = k->i; Pl* p = *h; Nd* r = at(p, i);'),
'B':('static inline Nd* at(Pl* p, u32 i) { Nd* r = 0; if (i <= 127) r = &p->e[i]; return r; }\n','u16 i = k->i; Pl* p = *h; Nd* r = at(p, i);'),
'C':('static inline Nd* at(Pl* p, int i) { return i > 127 ? 0 : &p->e[i]; }\n','u16 i = k->i; Pl* p = *h; Nd* r = at(p, i);'),
'D':('static inline Nd* at(Pl* const* h, const u16& i) { Nd* r = 0; if (i <= 127) r = &(*h)->e[i]; return r; }\n','u16 i = k->i; Pl* p = *h; Nd* r = at(h, i);'),
'E':('','const u16 i = k->i; Pl* const p = *h; Nd* r; { r = 0; if (i <= 127) r = &p->e[i]; }'),
'G':('struct Hp { Pl* p; Nd* at(u16 i) const { Nd* r = 0; if (i <= 127) r = &p->e[i]; return r; } };\n','u16 i = k->i; Hp hp; hp.p = *h; Pl* p = hp.p; Nd* r = hp.at(i);')}
for k,(x,y) in IN.items(): F['00b27f08'].append((k,hd+x+bd.replace(a,y)))
# whole body in an inline with i by value
F['00b27f08'].append(('W',hd+bd.replace('void f(Pl** h, Ky* k) { '+a,'static inline void rl(Pl* p, Ky* k, u16 i) { Nd* r = 0; if (i <= 127) r = &p->e[i];').replace('\n// as','\nvoid f(Pl** h, Ky* k) { rl(*h, k, k->i); }\n// as')))
F['00b27f08'].append(('X',hd+bd.replace('void f(Pl** h, Ky* k) { '+a,'static inline void rl(Pl* p, const Ky& k_) { const Ky* k = &k_; u16 i = k->i; Nd* r = 0; if (i <= 127) r = &p->e[i];').replace('\n// as','\nvoid f(Pl** h, Ky* k) { rl(*h, *k); }\n// as')))
F['00b27f08'].append(('Y',s.replace('void f(Pl** h, Ky* k) {','void f(Pl** h, const Ky& k_) { const Ky* k = &k_;').replace('P2Ky','RK2Ky')))
if __name__=='__main__': main()
