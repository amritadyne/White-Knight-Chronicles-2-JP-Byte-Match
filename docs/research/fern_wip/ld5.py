import ld4; from ld4 import *
D={a:dict(v) for a,v in F.items()}; F.clear()
for a,v in D.items():
    s=v['b0baaa0r']; q='Hn id = id0; '; assert q in s
    pw=s.replace('Hn id0, u32 i','u32 id0, u32 i').replace('Vl* f(Hn id, u32 i)','Vl* f(u32 id, u32 i)').replace('E2Hnj','Ejj')
    U={'0':pw.replace(q,'Hn id = *(Hn*)&id0; '),'1':pw.replace(q,'Hn& id = *(Hn*)&id0; '),'2':pw.replace(q,'union { u32 v; Hn h; } uu; uu.v = id0; Hn id = uu.h; '),'3':pw.replace(q,'union { u32 v; Hn h; } uu; uu.v = id0; Hn& id = uu.h; '),
       '4':s.replace(q,'const Hn& id = id0; '),'5':s.replace(q,'Hn id; id.hi = id0.hi; id.lo = id0.lo; ')}
    for x,t in U.items():
      t=t.replace('g->id != id0.lo','g->id != id.lo')
      for y,(c,d) in enumerate((('g->id != id.lo','g->id != id.lo'),('g->id != id.lo','g->id != (u16)id.lo'),('g->id != id.lo','(int)g->id != (int)id.lo'),('g->id != id.lo','!eq(g, id)'),('g->id != id.lo','!ew(g, id)'),('g->id != id.lo','!ex(g, id.lo)'),('g->id != id.lo','id.lo != g->id'))):
        A_(a,x+str(y),t.replace(c,d).replace('struct Hd {','static inline bool eq(Rg* g, Hn h) { return g->id == h.lo; }\nstatic inline bool ew(Rg* g, const Hn& h) { return g->id == h.lo; }\nstatic inline bool ex(Rg* g, u16 h) { return g->id == h; }\nstruct Hd {'))
if __name__=='__main__': main()
