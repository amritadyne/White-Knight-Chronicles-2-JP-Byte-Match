import pk1
from pk1 import *
F.clear()
a='00ad8d6c'
C={0:'NOERROR',1793:'INPROGRESS',1794:'UNKNOWNCALLBACKEVENT',1795:'NOTREADY',1796:'TIMEOUT',1797:'BADPATH',1798:'BADHANDLE',1799:'BADPARAM',1800:'CANCELLED',1801:'EOF',1802:'NOMEM',1803:'BADOFFSET',1804:'BADCALLBACK',1805:'PLATFORM',1806:'ACCESS',1807:'DECOMPRESSION',1808:'READONLY',1809:'NOBLOCK',1810:'NOPATH',1811:'MEDIAGONE',1812:'CANTIMMED'}
sw=' '.join('case %s: return "CELL_FIOS_%s%s";'%(('(int)0x%x'%(0x80010000+k)) if k else '0','' if not k else 'ERROR_',v) for k,v in C.items())+' default: return "UNKNOWN ERROR";'
h=TB+'extern double tk __asm__("lbl_015502a8");\nextern "C" void fn_00adea8c(const char*, ...);\nstruct Op { u32 z[13]; const char* s; u32 h; u32 t; int ty; volatile int er; };\nstatic inline const char* es(int e) { switch (e) { '+sw+' } }\n@0\n'
us=['static inline s64 t2ms(s64 t) { return ((s64)(u64)((double)t / tk) + 999) / 1000; }','static inline u64 t2us(s64 t) { return (u64)((double)t / tk); }\nstatic inline s64 t2ms(s64 t) { return ((s64)t2us(t) + 999) / 1000; }']
FM='"%09.4f: %14s op $%08X, err = $%08X / %-26s       %s\\n"'
sec='(float)t2ms(@n) / 1000.0f'
bo=['s64 n = tb(); fn_00adea8c(%s, %s, "completed", o->t, o->er, es(o->er), *o->s ? o->s : "N/A");'%(FM,sec.replace('@n','n')),
 's64 n = tb(); int e = o->er; const char* s = es(o->er); fn_00adea8c(%s, %s, "completed", o->t, e, s, *o->s ? o->s : "N/A");'%(FM,sec.replace('@n','n')),
 's64 n = tb(); int e = o->er; u32 q = o->t; const char* s = es(o->er); const char* p = o->s; if (*p == 0) p = "N/A"; fn_00adea8c(%s, %s, "completed", q, e, s, p);'%(FM,sec.replace('@n','n')),
 'fn_00adea8c(%s, %s, "completed", o->t, o->er, es(o->er), *o->s ? o->s : "N/A");'%(FM,sec.replace('@n','tb()')),
 's64 n = tb(); double r = tk; int e = o->er; u32 q = o->t; const char* s = es(o->er); const char* p = o->s; if (*p == 0) p = "N/A"; fn_00adea8c(%s, (float)(((s64)(u64)((double)n / r) + 999) / 1000) / 1000.0f, "completed", q, e, s, p);'%FM,
 's64 n = tb(); double r = tk; int e = o->er; const char* s = es(o->er); u32 q = o->t; const char* p = *o->s ? o->s : "N/A"; float g = (float)(((s64)(u64)((double)n / r) + 999) / 1000) / 1000.0f; fn_00adea8c(%s, g, "completed", q, e, s, p);'%FM]
add(a,V(h+'void f(Op* o) { @1 }',us,bo))
a='00ad29c0'
h2=H.replace(re.search(r'struct V \{.*',H)[0],'struct V { u32 a, b, c; u64 d; u32 e; }; extern V nv __asm__("lbl_NV"); static inline bool veq(const V& x, const V& y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d && x.e == y.e; }')
h2=h2.replace('struct T;','struct M { u64 z[5]; }; struct T { u8 z[288]; M m; };\nstruct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };\nextern "C" bool fn_00c5f30c(Fh*); extern "C" void fn_00adfe40(M*); extern "C" void fn_00adfd88(M*);\nstatic inline const s64& mx(const s64& a, const s64& b) { return a < b ? b : a; }\n',1)
print(calls(a))
for vv in ('V v = h->v;','V v; v = h->v;','V v; v.e = h->v.e; v.a = h->v.a; v.b = h->v.b; v.c = h->v.c; v.d = h->v.d;'):
  for sz in ('if (h->fl & 2) { s64 e = off + n; h->sz = mx(h->sz, e); }','if (h->fl & 2) h->sz = mx(h->sz, off + n);'):
    for en in ('o->ty = 11; if (*h->nm.s) o->nm.s = h->nm.s; else o->nm.s = 0; o->nm.h = h->nm.h; o->st = 1; o->v = v; o->a160 = h;','o->ty = 11; Nm k = h->nm; if (*k.s == 0) k.s = 0; o->nm = k; o->v = v; o->a160 = h; o->st = 1;','o->ty = 11; o->nm.s = *h->nm.s ? h->nm.s : 0; o->nm.h = h->nm.h; o->v = v; o->a160 = h; o->st = 1;'):
      for of in ('if (off == -1) { off = h->pos; h->pos = off + n; }','if (off == -1) { off = h->pos; h->pos += n; }'):
        add(a,h2+'Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; o->a192 = d; o->a144 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (veq(h->v, nv) || !(h->fl & 2)) return fail(t, o, 0x80010710); if (unlikely(n < 0)) return fail(t, o, 0x80010707); fn_00adfe40(&t->m); '+of+' '+vv+' '+sz+' h->n++; fn_00adfd88(&t->m); '+en+' o->a184 = off; o->a112 = off; return fn_00ad2178(t, o); }')
if __name__=='__main__': run(1300)
