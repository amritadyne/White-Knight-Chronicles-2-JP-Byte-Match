import p6h; from p6h import *
PD=dict(C); C.clear()
s=PD['00e2df98'][1][1]
i=s.index('static inline void qs('); j=s.index('static inline void srt(')
def q(loop,sw,o1): return 'static inline void qs(En* p, int d, int h, Lt lt) { '+loop[0]+' int i = d; int j = h; En s = p[(d + h) >> 1]; do { while (lt(p[i], s)) i++; while (lt(s, p[j])) j--; if (i <= j) { if (i != j) { '+sw+' } '+o1+' } } while (i <= j); '+loop[1]+'\n'
L1=('for (;;) {','if (d < j) stub_00e2de28(p, d, j, lt); if (i < h) { d = i; } else break; } }')
L2=('begin:','if (d < j) stub_00e2de28(p, d, j, lt); if (i < h) { d = i; goto begin; } }')
S1='En x = p[i]; p[i] = p[j]; p[j] = x;'; S2='En& a = p[i]; En& b = p[j]; En x = b; b = a; a = x;'; S3='En x = p[j]; p[j] = p[i]; p[i] = x;'
C['00e2df98']=[(f'{a}{b}{c}',s[:i]+q(l,x,o)+s[j:]) for a,l in enumerate((L1,)) for b,x in enumerate((S1,S2,S3)) for c,o in enumerate(('i++; j--;','j--; i++;'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
