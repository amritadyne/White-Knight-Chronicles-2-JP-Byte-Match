import sys
from pz11 import *
import pk8
h=H[:H.index('static inline bool s1')]+'''static inline bool s1(char c) { return c == '/' || c == '\\\\'; }
static inline bool sq(@CT c) { return @SE; }
static inline bool al(char c) { return (u8)((c & ~0x20) - 'A') <= 25; }
int f(const u8* s, void* d) { const char* q = (const char*)s; char* p = (char*)d; char* e = p + 256;
if (s[1] == ':' && al(s[0])) return false;
@CC c = '/'; @LP
@Z
}
'''
SW=["if (c == '\\\\' || c == '/') { @B } else { *p++ = c; }","if (!(c == '\\\\' || c == '/')) { *p++ = c; } else { @B }","if (c != '\\\\' && c != '/') *p++ = c; else { @B }"]
o1=dict(CT=['char','u8','int'],SE=["(c == '/') | (c == '\\\\') | (c == 0)","c == '/' || c == '\\\\' || c == 0","s1(c) || c == 0","s1(c) | (c == 0)"],CC=['char','int','s8'],
 LP=['do { @SW nx: if (unlikely(p >= e)) return false; } while ((c = *q++) != 0);','for (;;) { @SW nx: if (unlikely(p >= e)) return false; c = *q; if (c == 0) break; q++; }','do { @SW nx: if (unlikely(p >= e)) return false; c = *q++; } while (c != 0);','for (;;) { @SW nx: if (unlikely(p >= e)) return false; char k = *q++; c = k; if (k == 0) break; }','for (;;) { @SW nx: if (unlikely(p >= e)) return false; char k = *q; if (k == 0) break; q++; c = k; }'],
 SW=SW,
 B=["if (likely(!sq(*q))) { if (unlikely(*q == '.')) { @A1 if (@I1) { @S1 goto nx; } if (@C1 == '.') { @A2 if (@I2) { @S2 @UP goto nx; } } } @O }",
    "if (likely(!sq(*q))) { if (likely(*q != '.')) @O else { @A1 if (@I1) @S1 else if (@C1 == '.') { @A2 if (@I2) { @S2 @UP } else @O } else @O } }",
    "if (unlikely(sq(*q))) goto nx; if (unlikely(*q == '.')) { @A1 if (@I1) { @S1 goto nx; } if (@C1 == '.') { @A2 if (@I2) { @S2 @UP goto nx; } } } @O",
    "char n = *q; if (likely(!sq(n))) { if (unlikely(n == '.')) { @A1 if (@I1) { @S1 goto nx; } if (@C1 == '.') { @A2 if (@I2) { @S2 @UP goto nx; } } } @O }"],
 O=["*p++ = '/';","{ *p = '/'; p++; }","{ *p++ = 47; }"],
 t1=[('','sq(q[1])','q[1]','q++;'),('const u8* m = (const u8*)q + 1;','sq(*m)','*m','q = (const char*)m;'),('const u8* m = (const u8*)q + 1; char w = *m;','sq(w)','w','q = (const char*)m;'),('char w = q[1];','sq(w)','w','q++;'),('const char* m = q + 1;','sq(*m)','*m','q = m;')],
 t2=[('const u8* n = (const u8*)q + 2;','sq(*n)','q = (const char*)n;'),('const u8* n = (const u8*)q + 2; char y = *n;','sq(y)','q = (const char*)n;'),('const s8* n = (const s8*)q + 2;','sq(*n)','q = (const char*)n;')],
 UP=["if (d == (void*)p) return false; while ((void*)--p > d && *p != '/') ;","if (d == (void*)p) return false; while ((void*)--p > d) if (*p == '/') break;","if (d == (void*)p) return false; do { p--; } while ((void*)p > d && *p != '/');"],
 Z=["if (unlikely(d == (void*)p)) *p++ = '/'; *p = 0; return true;","if (unlikely((void*)p == d)) *p++ = '/'; *p = 0; return true;","if (unlikely((void*)p == d)) *p++ = '/'; *p = c; return true;"])
def g(c):
    x=h
    for k in ('LP','SW','B'): x=x.replace('@'+k,c[k])
    A1,I1,C1,S1=c['t1']; A2,I2,S2=c['t2']
    for k,v in (('A1',A1),('I1',I1),('C1',C1),('S1',S1),('A2',A2),('I2',I2),('S2',S2),('UP',c['UP']),('O',c['O']),('Z',c['Z']),('CT',c['CT']),('SE',c['SE']),('CC',c['CC'])): x=x.replace('@'+k,v)
    return x
if __name__=='__main__': desc(a,o1,g,100)
