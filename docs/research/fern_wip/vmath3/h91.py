from h69 import *
W='#include "wkc2.h"\n'
T={}
BD={'a':'if (id == fn_00330e20(e)) { if (k++ == n) %s }','b':'if (id == fn_00330e20(e)) { if (k == n) %s k++; }','c':'if (id == fn_00330e20(e) && k++ == n) %s'}
LP={'0':'T* e = 0; if (id) { INIT for (e = first(); e; e = next(e)) { BRK } } return e;',
'1':'T* e = 0; if (!id) return e; INIT for (e = first(); e; e = next(e)) { BRK } return e;',
'2':'T* e = 0; if (id) { INIT e = first(); while (e) { BRK e = next(e); } } return e;',
'3':'T* e = 0; if (id) { INIT for (e = first(); e; e = next(e)) { RET } } return e;',
'4':'if (!id) return 0; INIT T* e = first(); while (e) { BRK e = next(e); } return e;',
'5':'T* e = 0; if (id) { INIT if ((e = first())) { do { BRK } while ((e = next(e))); } } return e;',
'6':'T* e = 0; if (id) { INIT for (e = first(); e != 0; e = at(e->next)) { BRK } } return e;'}
for (lk,l),(bk,bd),(j,at) in itertools.product(LP.items(),BD.items(),enumerate(['if (i == 0) return 0; return &pool->base[i - 1];','return i ? &pool->base[i - 1] : 0;','T* r = 0; if (i) r = &pool->base[i - 1]; return r;'])):
 for w in 'mo':
  for ut in ('u16','u32'):
   x=l.replace('INIT','int k = 0;').replace('BRK',bd%'break;').replace('RET',bd%'return e;')
   body=x if w=='m' else x.replace('first()','l.first()').replace('next(','l.next(').replace(' at(',' l.at(')
   if w=='o': body='L& l = a->l; '+body if lk in '4' else body.replace('INIT','').replace('int k = 0;','L& l = a->l; int k = 0;')
   T[f'{lk}{bk}{j}{w}{ut}']=W+'struct T { u32 z; char p[208]; u16 next; };\nextern "C" int fn_00330e20(T*);\nstruct P { T* base; };\nstruct L { u16 head; u16 a, b, c, d, e; P* pool; inline T* at(UT i) { '.replace('UT',ut)+at+' } inline T* first() { return at(head); } inline T* next(T* e) { return at(e->next); } inline T* find(int id, int n) { '+(x if w=='m' else 'return 0;')+' } };\nstruct A { char p[16]; L l; };\nextern "C" T* fn_0031ac30(A* a, int id, int n) { '+('return a->l.find(id, n);' if w=='m' else body)+' }\n'
r=sorted(E3(0x31ac30,T)); print(len(r)); seen=set()
for x in r:
    if x[1][0]+x[1][4-0] not in seen and x[0]<1e8: seen.add(x[1][0]+x[1][4]); print(x[0],x[1])
sv(0x31ac30,T,1)
