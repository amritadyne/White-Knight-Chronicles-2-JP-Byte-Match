import sys, pw1, pk8
from pw1 import *
F.clear(); a='00ac85a8'
h=H0+'''static inline bool sl(char c) { return @SL; }
static inline bool se(char c) { return @SE; }
static inline bool al(char c) { return @AL; }
extern "C" int f(const char* s, char* d) { @V
@T
for (;;) { @CH if (c == 0) break; s++; if (c == '\\\\' || c == '/') { @D } else { @P } }
@Z
}
'''
dot='''c = *s; if (se(c)) continue; if (unlikely(c == '.')) { c = s[1]; if (se(c)) { s++; continue; } if (c == '.') { if (se(s[2])) { s += 2; @UP continue; } } } '''
dot2='''if (se(*s)) continue; if (unlikely(*s == '.')) { if (se(s[1])) { s++; continue; } if (s[1] == '.' && se(s[2])) { s += 2; @UP continue; } } '''
o1=dict(SL=['c == \'/\' || c == \'\\\\\''],SE=["c == '/' || c == '\\\\' || c == 0","c == 0 || c == '/' || c == '\\\\'","(c == '/' || c == '\\\\') || c == 0"],
 AL=["(u8)((c & ~0x20) - 'A') <= 25","(c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')"],
 V=['char* p = d; char* e = d + 256;','char* p = d; char* const e = d + 256;'],
 T=["if (s[1] == ':' && al(s[0])) return false;","if (s[1] == ':') { if (al(*s)) return false; }"],
 CH=['char c = *s;','int c = *s;'],
 D=[dot+"*p++ = '/';",dot2+"*p++ = '/';"],
 P=['*p++ = c; if (unlikely(p >= e)) return false;'],
 UP=["if (p == d) return false; for (char* q = p - 1; q >= d; q--) { p--; if (*p == '/') break; }","if (p == d) return false; while (--p > d) if (*p == '/') break;","if (p == d) return false; do { p--; } while (p > d && *p != '/');","if (p == d) return false; for (int n = p - d; n > 0; n--) { p--; if (*p == '/') break; }","if (d == p) return false; u32 n = p - d; do { if (*--p == '/') break; } while (--n);","if (p == d) return false; for (p--; p >= d; p--) if (*p == '/') break;","if (p == d) return false; do { if (*--p == '/') break; } while (p > d);"],
 Z=["if (unlikely(p == d)) *p++ = '/'; *p = 0; return true;","if (unlikely(p == d)) { *p++ = '/'; } *p = c; return true;"])
def g1(c):
    s=h.replace('int f(','bool f(').replace('extern "C" ','',1) if 'extern "C" bool' in h else h
    for k in ('V','T','CH','D','P','Z','UP','SL','SE','AL'): s=s.replace('@'+k,c[k])
    return s.replace('extern "C" int f','int f')
if __name__=='__main__':
    open('build/try/pz.cpp','w').write('#include "wkc2.h"\n'+g1({k:v[0] for k,v in o1.items()})+'\n// as ._Z1fPKcPc 00ac85a8\n')
    desc(a,o1,g1,70)
