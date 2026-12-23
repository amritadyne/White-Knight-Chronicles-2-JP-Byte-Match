import p6g; from p6g import *
PC=dict(C); C.clear()
s=PC['00e2df98'][2][1]
i=s.index('extern "C" { static'); j=s.index('template <class T> struct Hk'); k=s.index('static inline void qs('); m=s.index('static inline void srt(')
LT='''typedef bool (*Lt)(const En&, const En&);
extern "C" { static __attribute__((noinline)) bool stub_00e2b5c8(const En& a, const En& b) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(&a), "r"(&b)); return r; } }
extern "C" { static __attribute__((noinline)) void stub_00e2de28(En* p, int l, int r, Lt x) { __asm__ volatile ("" : : "r"(p), "r"(l), "r"(r), "r"(x) : "memory"); } }
'''
QS='static inline void qs(En* p, int d, int h, Lt lt) { for (;;) { int i = h; int j = d; En s = p[(d + h) >> 1]; do { while (lt(p[j], s)) j++; while (lt(s, p[i])) i--; if (i >= j) { if (i != j) { En x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) stub_00e2de28(p, d, i, lt); if (j < h) { d = j; } else break; } }\nstatic inline void srt(En* p, int n, Lt lt) { if (n > 1) qs(p, 0, n - 1, lt); }\n'
t=s[:i]+LT+s[j:k]+QS+s[s.index('\n',m)+1:].replace('srt(t->d, t->n)','srt(t->d, t->n, stub_00e2b5c8)')
C['00e2df98']=[('a',t)]
a2=t.replace('q->b->b()->p > q->a->b()->p','q->a->b()->p > q->b->b()->p')
C['00e2df98']+=[('b',a2),('c',a2.replace('i >= j','j <= i')),('e',a2.replace('d + h','h + d'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
