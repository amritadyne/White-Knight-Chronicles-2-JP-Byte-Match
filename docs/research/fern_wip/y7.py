import y6; from y6 import *
F.clear()
R={'1':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; __builtin_memcpy((void*)((u32)p + 4), &v, sizeof(T));',
'2':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; __builtin_memcpy(p->dt(), &v, sizeof(T));',
'3':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; __builtin_memcpy(&((Pt<T>*)p)->v, &v, sizeof(T));',
'4':'Pm* p = (Pm*)al(sizeof(Pm) + sizeof(u32)); void* q = (void*)((u32)p + 4); cur->cnt++; p->sz = sizeof(T); p->ty = ty; __builtin_memcpy(q, &v, sizeof(T));',
'5':'char* p = al(8); cur->cnt++; ((u16*)p)[1] = sizeof(T); ((u16*)p)[0] = ty; __builtin_memcpy(p + 4, &v, sizeof(T));',
'6':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; __builtin_memcpy(p + 1, &v, sizeof(T));'}
b=o['am00'].replace('switch (v) { case 0: t->put','switch ((u32)v) { case 0: t->put').replace('const T& v)','T v)')
TL='St s = {0, 0}; s.b = rf; s.a = mp(fc); t->put<St>(12, s);'; assert TL in b
T3={'a':(TL,''),'b':('Sb s; s.a = 0; s.b = 0; s.b = rf; s.a = mp(fc); t->put<Sb>(12, s);',''),'c':('Sb s; *(u16*)&s = 0; s.b = rf; s.a = mp(fc); t->put<Sb>(12, s);',''),'d':('u16 s = 0; s = (s & ~0xff) | (rf & 0xff); s = (s & 0xff) | (mp(fc) << 8); t->put<u16>(12, s);','')}
b=b.replace('struct Pm { u16 ty, sz; };','struct Pm { u16 ty, sz; void* dt() { return this + 1; } }; struct Sb { u16 a : 8, b : 8; }; template <class T> struct Pt { u16 ty, sz; T v; };')
for k,q in R.items():
  for tk,(tl,_) in T3.items():
    for d in ('u16 k, x, b;','u16 k, b, x;'):
      A_('00b5f340',k+tk+d[7],b.replace(P0,q).replace(TL,tl).replace('u16 x, b, k;',d))
if __name__=='__main__': main()
