import sys,re
import my7; from my7 import *
F.clear()
from mam import main
from hc import hc
def ref(ca,z='d->'):
    ca=ca.replace('(f1 ','(d->f ').replace(' n1)',' d->n)'); return re.sub(r'\b(?<!->)([xywh])\b(?! =)',z+r'\1',ca)
P=[];Q=[]
CB=[ref(c) for c in CA]
hd0=['p->u.i.v = 0; '+N(48)+' '+T(31),'p->u.i.v = 0; '+T(31)+' '+N(48),T(31)+' '+N(48)+' p->u.i.v = 0;']
for ty in ('u32','u16','int','short'):
 for ca in CB:
  for hd in hd0:
   for hh in ('d->x = x; d->y = y; d->w = w; d->h = h; d->n = n1; d->f = f1;','d->n = n1; d->f = f1; d->x = x; d->y = y; d->w = w; d->h = h;'):
    a=', '.join(ty+' '+v for v in 'xywh')
    P.append(SA+HD+DV+'void f(C* c, %s, float n1, float f1) { if (!c->b->fit(64)) c->grow(); Bf* q = c->b; %s %s Dv* d = (Dv*)(p + 1); %s %s %s }'%(a,APS[0],hd,hh,ca,E(64)[0]))
    Q.append(SA+HD+DV+'void f(C* c, %s, float n1, float f1, const F4* a, const F4* b) { if (!c->b->fit(64)) c->grow(); %s %s Dv* d = (Dv*)(p + 1); %s if (a && b) { for (int i = 0; i < 4; i++) { d->s[i] = a->v[i]; d->o[i] = b->v[i]; } } else { %s } Bf* q = c->b; %s }'%(a,'Pk* p = (Pk*)c->b->get(64);',hd,hh,ca,E(64)[0]))
sg={'u32':'jjjj','u16':'tttt','int':'iiii','short':'ssss'}
def CC(a,L,tail):
  import mab
  k=len(L)//4
  for j,ty in enumerate(('u32','u16','int','short')):
    C(a,'P1C'+sg[ty]+tail,*L[j*k:(j+1)*k]); 
    X.setdefault(a,[]).extend([(str(j)+'_'+str(l),s) for l,s in F.pop(a)])
X={}
CC('00b06ad0',P,'ff'); CC('00b05b00',Q,'ffPK2F4S3_')
F.update(X)
if __name__=='__main__':
  w=sys.argv[1:]
  if not w or w[0][0]=='0': main()
  s2='void f(C* c, void* o, u32 x, u32 m) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); Pk* p = (Pk*)fn_00c62684(c, e->n * 32); u32 k = 0; for (u32 i = 0; i < e->n; i++, t++) { u32 id = t->a; if (!((1 << id) & m)) { k++; void* v = fn_00b5b3b0(o, t->b); @@ p += 2; } } Bf* q = c->b; q->set = false; q->cur = q->last + k * 32; }'
  s3='void f(C* c, void* o, u32 x) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); u32 z = e->n * 32; if (!c->b->fit(z)) c->grow(); Pk* p = (Pk*)c->b->get(z); for (u32 i = 0; i < e->n; i++, t++) { u32 id = t->a; void* v = fn_00b5b3b0(o, t->b); @@ p += 2; } Bf* q = c->b; q->set = false; q->cur = q->last + z; }'
  st=['*(vf*)(p + 1) = *(vf*)v;','p->u.i.e = id + 9;','p->u.s.d = 0;','p->u.s.c = 0;','p->n = 16;','p->t = 25;']
  if 'a' in w: hc('00b02894','._Z1fP1CPvjj',SA+HV+X3+s2,st,8)
  if 'b' in w: hc('00b06cfc','._Z1fP1CPvj',SA+HV+X3+s3,st,8)
