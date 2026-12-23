import y7; from y7 import *
b0=dict(F['00b5f340'])['3bb']; F.clear()
q0=R['3']; assert q0 in b0
b0=b0.replace('template <class T> struct Pt { u16 ty, sz; T v; };','template <class T> struct Pt { u16 ty, sz; T v; Pt() {} Pt(u16 t, const T& x) : ty(t), sz(sizeof(T)) { __builtin_memcpy(&v, &x, sizeof(T)); } }; inline void* operator new(unsigned int, void* p) throw() { return p; }')
MV='__builtin_memcpy(&p->v, &v, sizeof(T));'; PT='Pt<T>* p = (Pt<T>*)al(sizeof(Pt<u32>)); '
Z={'a':PT+'cur->cnt++; p->sz = sizeof(T); p->ty = ty; '+MV,'b':PT+'cur->cnt++; p->ty = ty; p->sz = sizeof(T); '+MV,'c':PT+'cur->cnt++; '+MV+' p->sz = sizeof(T); p->ty = ty;','d':PT+'p->ty = ty; p->sz = sizeof(T); '+MV+' cur->cnt++;','e':PT+'p->sz = sizeof(T); p->ty = ty; '+MV+' cur->cnt++;','f':PT+'cur->cnt++; p->sz = sizeof(T); p->ty = ty; p->v = v;','g':'cur->cnt++; '+PT+'p->ty = ty; p->sz = sizeof(T); '+MV,'h':PT+'cur->cnt++; void* q = &p->v; p->ty = ty; p->sz = sizeof(T); __builtin_memcpy(q, &v, sizeof(T));','i':PT+'++cur->cnt; { u16 z = sizeof(T); p->sz = z; } p->ty = ty; '+MV,
'j':'Pm* p = (Pm*)al(8); cur->cnt++; p->ty = ty; p->sz = sizeof(T); __builtin_memcpy(p + 1, &v, sizeof(T));'}
G={'0':'','1':'raw'}
RW='template <class T> Pt<T>* get(u16 ty) { Pt<T>* p = (Pt<T>*)al(8); cur->cnt++; p->ty = ty; p->sz = sizeof(T); return p; } '
Z['k']='Pt<T>* p = get<T>(ty); '+MV
A2='char* al(u32 n) { char* p = 0; u32 u = used; if (cap > u + n) { used = u + n; p = base + u; } return p; }'
A3='void* al(u32 n) { u32 u = used; if (u + n < cap) { used = u + n; return base + u; } return 0; }'
import re
for k,z in Z.items():
  for ak,a in (('0',AL),('1',A2),('2',A3)):
    for dk in ('T v)','const T& v)'):
      A_('00b5f340',k+ak+dk[0],b0.replace(q0,z).replace('T v) {',dk+' {').replace('template <class T> void put',RW+'template <class T> void put').replace(AL,a))
if __name__=='__main__': main()
