import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/000e0360.cpp').read()
m=re.search(r'int n = g_014a51e4\.k24;(.*?)\{ Sp a;',s,re.S)
P='int n = g_014a51e4.k24;'
H='static inline bool w0(int n) { return fn_00073810() || n == 1; } static inline bool w1(int n) { if (!fn_00073810()) if (n != 1) return false; return true; } static inline bool w2(int n) { bool r = false; if (fn_00073810() || n == 1) r = true; return r; } static inline bool bw(bool b) { return b; }\nstruct S { char p[284]'
F=['float x = 0; if (__builtin_expect(fn_00073810(), 0) || __builtin_expect(n == 1, 0)) x = -64;','float x = 0; if (__builtin_expect(fn_00073810(), 0) || n == 1) x = -64;','float x = 0; if (__builtin_expect(fn_00073810() != 0, 0) || n == 1) x = -64;']
F+=['float x = 0; if (%s) x = -64;'%c for c in ('w0(n)','w1(n)','w2(n)','bw(fn_00073810()) || n == 1','fn_00073810() || bw(n == 1)','bw(fn_00073810()) || bw(n == 1)','bw(fn_00073810() || n == 1)')]
F+=['float x = %s ? -64 : 0;'%c for c in ('w0(n)','w1(n)','w2(n)','bw(fn_00073810()) || n == 1')]
F+=['float x = %s ? 0 : -64;'%c for c in ('!w0(n)','!w1(n)','!w2(n)','bw(!fn_00073810()) && n != 1','bw(!fn_00073810() && n != 1)')]
for f in F: print(ns(s.replace('struct S { char p[284]',H).replace(m[0],P+' '+f+' { Sp a;')),f)
