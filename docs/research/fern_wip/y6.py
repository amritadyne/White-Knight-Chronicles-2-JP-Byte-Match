import y5; from y5 import *
o=dict(F['00b5f340']); F.clear()
P0=PB['a']; MC='__builtin_memcpy(p + 1, &v, sizeof(T));'
Q={'a':'Pm* p = (Pm*)al(8); cur->cnt++; p->ty = ty; p->sz = sizeof(T); '+MC,'b':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; '+MC,'c':'Pm* p = (Pm*)al(8); T* q = (T*)(p + 1); cur->cnt++; p->ty = ty; p->sz = sizeof(T); __builtin_memcpy(q, &v, sizeof(T));','d':'Pm* p = (Pm*)al(8); T* q = (T*)(p + 1); cur->cnt++; p->ty = ty; p->sz = sizeof(T); { union { T a; T b; } z; } *(volatile T*)q = *(volatile T*)&v;','e':'raw(ty, &v, sizeof(T));'}
RAW='inline void raw(u16 ty, const void* v, u32 n) { Pm* p = (Pm*)al(((n + 3) & ~3) + 4); cur->cnt++; p->ty = ty; p->sz = n; __builtin_memcpy(p + 1, v, n); } '
for n in ('am00','am01','am10','am11','an01','an11'):
  for k,q in Q.items():
    for vv in (0,1):
      for dc in (0,1):
        t=o[n].replace(P0,q).replace('template <class T> void put',RAW+'template <class T> void put')
        if vv: t=t.replace('const T& v)','T v)')
        if dc: t=t.replace('u16 x, b, k;','u16 k, x, b;')
        if n in('am01','an11','an01') and (vv or k=='d'): continue
        A_('00b5f340',n+k+str(vv)+str(dc),t)
if __name__=='__main__': main()
