import ld3; from ld3 import *
D={a:dict(v) for a,v in F.items()}; F.clear()
IG={'a':'Rg* g = t->gt(id); %s','b':'Rg* g = t->gu(id); %s','c':'Rg* g = t->gc(id); ','d':'Rg* g = t->gd(id); '}
for a,v in D.items():
  for hh in 'bsu':
    k=hh+'0baaa'; s=v[k]
    if 1:
      A_(a,k+'0r',s.replace('Hn id, u32 i) { ','Hn id0, u32 i) { Hn id = id0; ').replace('g->id != id.lo','g->id != id0.lo'))
      A_(a,k+'0s',s.replace('Hn id, u32 i) { ','Hn id0, u32 i) { Hn id = id0; ').replace('h = id.hi','h = id0.hi'))
      A_(a,k+'0t',s.replace('Hn id, u32 i) { ','Hn id0, u32 i) { Hn id = id0; Hn id2 = id0; ').replace('h = id.hi','h = id2.hi'))
      T1='__asm__ volatile ("tw 31,1,1");'
      t=s.replace('Rg* get(u32 h2)','Rg* gt(Hn h) { u32 i = h.hi; Rg* g = &r[i]; if (i > 127) g = 0; return g; } Rg* gu(const Hn& h) { u32 i = h.hi; Rg* g = &r[i]; if (i > 127) g = 0; return g; } Rg* gc(Hn h) { Rg* g = gt(h); if (g->id != h.lo) %s return g; } Rg* gd(Hn h) { Rg* g = gu(h); if (g->id != h.lo) %s return g; } Rg* gf(u32 i) { Rg* g = &r[i]; if (i > 127) g = 0; return g; } Rg* ge(Hn h) { Rg* g = gf(h.hi); if (g->id != h.lo) %s return g; } Rg* get(u32 h2)'%(T1,T1,T1))
      i=t.index('i) { u32 h = id.hi;')+5; j=t.index('Ls* l =',i)
      CK='if (g->id != id.lo) '+T1+' '
      for n,x in {'a':'Rg* g = t->gt(id); '+CK,'b':'Rg* g = t->gu(id); '+CK,'c':'Rg* g = t->gc(id); ','d':'Rg* g = t->gd(id); ','e':'Rg* g = t->ge(id); ','f':'Hn id2 = id; Rg* g = t->gf(id2.hi); '+CK,'g':'Hn id2 = id; Rg* g = t->gf(id.hi); '+CK.replace('id.lo','id2.lo')}.items():
        A_(a,k+n,t[:i]+x+t[j:])
        A_(a,k+n+'r',t[:i].replace('Hn id, u32 i) { ','Hn id0, u32 i) { Hn id = id0; ')+x+t[j:])
if __name__=='__main__': main()
