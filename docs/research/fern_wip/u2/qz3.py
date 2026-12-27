import bat,os,re,itertools
S=os.environ['S']
def go(a,V,pre='u2_'):
  r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,sorted(r)[:8],k); bat.show(a,D[k],600) if r[k] and k in D else 0
  if not r[k]: open(S+'/gm/%s%s.cpp'%(pre,a),'w').write(V[k])
  elif k in D: open(S+'/keep/qz_%s.cpp'%a,'w').write(V[k])
s=open(S+'/best/00b5c894.cpp').read()
b=s.replace('virtual void* a72();','virtual void* a72(TY);')
V=[]
for ty in ('int','u32','void*'):
 for l in ('{ int q = (int)n->a40(); r->q = q; r->p = n->a72((TY)q); }','{ void* q = n->a40(); r->q = (int)q; r->p = n->a72((TY)q); }','{ r->q = (int)n->a40(); r->p = n->a72((TY)r->q); }'):
  V.append(b.replace('{ u8 q5 = r->q; q5 = (u32)n->a40(); r->p = n->a72(); }',l).replace('TY',ty))
go('00b5c894',V)
g=open(S+'/gm/u2_00b5de60.cpp').read(); h=g[:g.index('u32 f(')]
d=open(S+'/best/00b5dc0c.cpp').read(); print(d[:300]); V=[]
for e in ('Ms* e = s->id < t->m_54 ? (Ms*)el(t, ((Ei*)el(t, t->m_60))[s->id].o) : 0;',):
 for lp in ('for (s8 i = 0; i < l->m_4; i++, s++)','for (u8 i = 0; i < l->m_4; i++, s++)','u32 c = l->m_4; for (s8 i = 0; i < c; i++, s++)','for (u32 i = 0; i < l->m_4; i++, s++)','u32 c = l->m_4; for (u32 i = 0; i != c; i++, s++)'):
  for sd in ('Sg* s = (Sg*)f3(t, l->m_8, t->m_16);','Sg* s = (Sg*)el(t, l->m_8);'):
   for dd in ('Dc* d = (Dc*)((char*)e + e->m_16 + e->m_56); r |= *(u32*)((char*)d + 16);','r |= *(u32*)(f3(e, e->m_16, e->m_56) + 16);','Dc* d = (Dc*)((char*)e + e->m_56 + e->m_16); r |= *(u32*)((char*)d + 16);','r |= *(u32*)(f3(e, e->m_56, e->m_16) + 16);','r |= *(u32*)(el((Tm*)e, e->m_56) + 16);'):
    for o in (0,1): 
      x='u32 r = 0; '+sd if o else sd+' u32 r = 0;'
      V.append(h+'u32 f(Tm* t, Li* l) { %s %s { %s %s } return r; }\n// as ._Z1fP2TmP2Li 00b5dc0c\n'%(x,lp,e,dd))
go('00b5dc0c',V)
