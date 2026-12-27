import sys, pw1, pk8
from pw1 import *
F.clear(); a='00ac85a8'
h=H0+'''static inline bool s1(@CT c) { return @S1; }
static inline bool se(@CT c) { return @SE; }
static inline bool al(char c) { return @AL; }
@RT f(const char* s, char* d) { char* p = d; char* e = d + 256;
@T
@CC c = '/'; do { if (@SX) { @D } else *p++ = c; nx: if (unlikely(p >= e)) return false; } while ((c = *s++) != 0);
@Z
}
'''
D=['''if (se(*s)) goto nx; if (unlikely(*s == '.')) { if (se(s[1])) { s++; goto nx; } if (s[1] == '.' && se(s[2])) { s += 2; @UP goto nx; } } *p++ = '/';''',
'''@CT n = *s; if (se(n)) goto nx; if (unlikely(n == '.')) { @CT m = s[1]; if (se(m)) { s++; goto nx; } if (m == '.' && se(s[2])) { s += 2; @UP goto nx; } } *p++ = '/';''',
'''if (!se(*s)) { if (likely(*s != '.')) *p++ = '/'; else if (se(s[1])) s++; else if (s[1] == '.' && se(s[2])) { s += 2; @UP } else *p++ = '/'; }''',
'''if (se(*s)) ; else if (unlikely(*s == '.') && se(s[1])) s++; else if (unlikely(*s == '.') && s[1] == '.' && se(s[2])) { s += 2; @UP } else *p++ = '/';''']
o1=dict(CT=['char','u8'],CC=['char','int'],RT=['int','bool'],
 S1=["c == '/' || c == '\\\\'"],SX=["c == '\\\\' || c == '/'","c == '/' || c == '\\\\'"],
 SE=["(c == '/') | (c == '\\\\') | (c == 0)","c == '/' || c == '\\\\' || c == 0","s1(c) || c == 0","s1(c) | (c == 0)","(bool)((c == '/') | (c == '\\\\')) | (c == 0)"],
 AL=["(u8)((c & ~0x20) - 'A') <= 25","(c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')"],
 T=["if (s[1] == ':' && al(s[0])) return false;","if (s[1] == ':') { if (al(*s)) return false; }"],
 D=D,
 UP=["if (p == d) return false; while (--p > d && *p != '/') ;","if (p == d) return false; do { p--; } while (p > d && *p != '/');","if (p == d) return false; while (--p > d) if (*p == '/') break;","if (d == p) return false; do { --p; if (p <= d) break; } while (*p != '/');"],
 Z=["if (unlikely(p == d)) *p++ = '/'; *p = 0; return true;","if (unlikely(p == d)) { *p++ = '/'; } *p = c; return true;"])
def g1(c):
    s=h
    for k in ('RT','CC','T','D','Z','UP','SX','S1','SE','AL','CT'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__':
    desc(a,o1,g1,90)
