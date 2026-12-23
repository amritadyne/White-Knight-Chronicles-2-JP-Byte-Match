import y4; from y4 import *
F.clear()
H2='struct Pm { u16 ty, sz; }; struct St { u8 a, b; }; struct Nd { u32 f0, f4, f8; u32 cnt; void* pm; Nd* next; }; struct Hd { int f0; int cnt; Nd* head; };\n'
PB={'a':'Pm* p = (Pm*)al(8); cur->cnt++; p->ty = ty; p->sz = sizeof(T); *(T*)(p + 1) = v;','b':'Pm* p = (Pm*)al(8); cur->cnt++; p->sz = sizeof(T); p->ty = ty; *(T*)(p + 1) = v;','c':'Pm* p = (Pm*)al(8); T* q = (T*)(p + 1); cur->cnt++; p->ty = ty; p->sz = sizeof(T); *q = v;','d':'Pm* p = (Pm*)al(8); cur->cnt++; *(T*)(p + 1) = v; p->sz = sizeof(T); p->ty = ty;','e':'Pm* p = (Pm*)al(8); cur->cnt++; T* q = (T*)(p + 1); *q = v; p->ty = ty; p->sz = sizeof(T);'}
MP='static inline u32 mp(u32 v) { switch (v) { case 0: return 0; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; } return 7; }\n'
MP2='static inline u8 mp(u32 v) { u8 z = 7; switch (v) { case 0: z = 0; break; case 1: z = 1; break; case 2: z = 2; break; case 3: z = 3; break; case 4: z = 4; break; case 5: z = 5; break; case 6: z = 6; break; } return z; }\n'
SW='''switch (k) {
case 4: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { switch (v) { case 0: t->put<u8>(7, 0); break; case 1: t->put<u8>(7, 1); t->put<u8>(8, 5); break; case 2: t->put<u8>(7, 1); t->put<u8>(8, 4); break; } } break; }
case 5: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(4, v); break; }
case 6: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(1, v); break; }
case 7: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { fc = v; hs = true; } break; }
case 8: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { rf = v; hs = true; } break; }
case 9: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { %s } break; }
case 10: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(2, v); break; }
case 11: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) t->put<u8>(3, mp(v)); break; }
case 12: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(6, v); break; }
default: fn_00ae4e2c(r, b); break; }'''
FL='u32 m = 0; if (v & 1) m |= 2; if (v & 2) m |= 4; if (v & 4) m |= 1; if (v & 8) m |= 8; t->put<u8>(5, m);'
EE='extern "C" bool fn_00ae3b08(Rd*, int*, u16, u16);\n'
for pk,p in PB.items():
 for mk,m in (('m',MP),('n',MP2)):
  for tk,tl in (('0','St s = {0, 0}; s.b = rf; s.a = mp(fc); t->put<St>(12, s);'),('1','u16 s = 0; s = (s & ~0xff) | (rf & 0xff); s = (s & 0xff) | (mp(fc) << 8); t->put<u16>(12, s);')):
   for sc in (0,1):
    sw=SW%FL
    d='u16 x, b, k;'
    if sc: sw=sw.replace('{ int v; if','{ if'); d+=' int v;'
    A_('00b5f340',pk+mk+tk+str(sc),W+P4+R3+EX+EE+H2+'struct Tt { char x[40]; char* base; u32 cap; u32 used; Hd* hd; Nd* cur; %s template <class T> void put(u16 ty, const T& v) { %s } };\n'%(AL,p)+m+'void f(Tt* t, Rd* r) { t->cur->cnt = 0; t->cur->pm = t->al(0); u32 fc = 7; u32 rf = 0; bool hs = false; %s while (fn_00ae4d4c(r, &k, &x, &b)) { %s } if (hs) { %s } }\n// as ._Z1fP2TtP2Rd 00b5f340\n'%(d,sw,tl))
if __name__=='__main__': main()
