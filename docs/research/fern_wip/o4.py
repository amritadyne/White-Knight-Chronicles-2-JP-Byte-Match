import o1; from o1 import *
s=dict(F['00b27f08'])['a0i']; F.clear()
a='Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i];'
MA='typedef u16 __attribute__((may_alias)) u16a; typedef Pl* __attribute__((may_alias)) Pla;\n'
Z={'u':('union Ku { Ky k; u32 w; };\n','Ku kk; kk.w = *(u32*)k; Pl* p = *h; Nd* r = 0; u16 i = kk.k.i; if (i <= 127) r = &p->e[i];'),
'v':('union Ku { struct { u16 i, g; }; u32 w; };\n',a.replace('k->i','((Ku*)k)->i')),
'm':(MA,a.replace('k->i','*(u16a*)&k->i')),'n':(MA,a.replace('*h','*(Pla*)h')),'o':(MA,a.replace('*h','*(Pla*)h').replace('k->i','*(u16a*)&k->i'))}
for q,(x,y) in Z.items():
    j=s.index('void f(Pl** h'); F.setdefault('00b27f08',[]).append((q,s[:j]+x+s[j:].replace(a,y)))
F['00b27f08'].append(('U',s.replace('struct Ky { u16 i; u16 g; };','union Ky { struct { u16 i; u16 g; }; u32 w; };')))
F['00b27f08'].append(('0',s))
if __name__=='__main__': main()
