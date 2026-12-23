from h69 import *
T={}
HD='#include "wkc2.h"\nstruct R { u32 a; u32 key; char c[84]; };\nstruct G { char p0[244]; R* list; char pf8[4]; int n; inline R* at(int i) { return &list[i]; } };\nextern G* M;\nextern "C" { static __attribute__((noinline)) bool stub_0045e48c(G* m) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(m)); return r; } }\n'
SW=lambda t,a,b:f'__builtin_memcpy(&{t}, {a}, sizeof(R)); __builtin_memcpy({a}, {b}, sizeof(R)); __builtin_memcpy({b}, &{t}, sizeof(R)); sw = true;'
swf='static inline void swp(R* a, R* b) { R t; __builtin_memcpy(&t, a, sizeof(R)); __builtin_memcpy(a, b, sizeof(R)); __builtin_memcpy(b, &t, sizeof(R)); }\n'
LS=['&M->list[X]','&list[X]','M->at(X)']
UPL=['for (int i = lo + 1; i <= hi; i++)','for (int i = lo + 1; hi >= i; i++)','for (int i = lo; ++i <= hi; )']
DNL=['for (int j = hi - 1; j >= lo; j--)','for (int j = hi - 1; lo <= j; j--)','for (int j = hi; --j >= lo; )']
CALL=['for (;;) { if (!up(A)) break; hi--; if (!down(A)) break; lo++; }','u8 sw; do { sw = up(A); if (!sw) break; hi--; sw = down(A); lo++; } while (sw);','for (;;) { u8 sw = up(A); if (!sw) break; hi--; sw = down(A); lo++; if (!sw) break; }','while (up(A)) { hi--; if (!down(A)) break; lo++; }']
for (l,ls),(u,ul),(d,dl),(c,ca),sf,ref,wr,rt in itertools.product(enumerate(LS),enumerate(UPL),enumerate(DNL),enumerate(CALL),(0,1),(0,1,2),(0,1),('bool','u8')):
    s1='swp(p, q); sw = true;' if sf else SW('t','p','q'); s2='swp(q, p); sw = true;' if sf else SW('t','q','p'); dt='' if sf else 'R t; '
    par=['int lo, int hi','const int& lo, const int& hi','int hi, int lo'][ref]; ar='hi, lo' if ref==2 else 'lo, hi'
    g=lambda x:('R* list = M->list; ' if '&list' in ls else '')
    fu=f'static inline {rt} up({par}) {{ {dt}u8 sw = false; {g(0)}R* p = {ls.replace("X","lo")}; R* q = p + 1; {ul} {{ if (p->key >= q->key) {{ {s1} }} p = q; q++; }} return sw; }}\n'
    fd=f'static inline {rt} down({par}) {{ {dt}u8 sw = false; {g(0)}R* p = {ls.replace("X","hi")}; R* q = p - 1; {dl} {{ if (q->key >= p->key) {{ {s2} }} p = q; q--; }} return sw; }}\n'
    core='G* m = M; if (!stub_0045e48c(m)) return 0; int lo = 0; int hi = m->n - 1; '+ca.replace('A',ar)+' return 1;'
    e=f'extern "C" int fn_00462968() {{ {core} }}\n' if not wr else f'static inline bool sort_it() {{ {core} }}\nextern "C" int fn_00462968() {{ return sort_it(); }}\n'
    T[f'{l}{u}{d}{c}{sf}{ref}{wr}{rt[0]}']=HD+(swf if sf else '')+fu+fd+e
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/s_fn.cpp','w').write(T[r[0][1]])
