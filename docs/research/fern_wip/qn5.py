import re,itertools
from fx import *
s=re.sub(r'\n// as.*','',open(S+'/keep/x3c88.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('bool e = unl'); j=s.index('if ((at &&'); FF='return fail(t, o, o, 0x80010707);'; f=s.index('Op* f(T* t')
pre=s[:f]; b0=s[f:i]; rest=s[j:]
C='*(const u8*)p'
hs=[]
for r in ('bool','int','u32'):
  for body in ('return @P || @C || @D;','if (@P) return true; if (@C) return true; return @D;','if (@P || @C) return 1; return @D;','return @P ? 1 : @C ? 1 : @D;','if (!(@P) && !(@C) && !(@D)) return 0; return 1;','return !(p && *(const u8*)p && d);','return !p || !*(const u8*)p || !d;','bool e = @P; if (!e) e = @C; if (!e) e = @D; return e;','bool e = @P; e = e || @C; e = e || @D; return e;'):
    for P,Cc,D in (('p == 0','*(const u8*)p == 0','d == 0'),('unlikely(p == 0)','unlikely(*(const u8*)p == 0)','unlikely(d == 0)'),('(p == 0)','(*(const s8*)p == 0)','(d == 0)')):
      hs.append('static inline %s bd(const char* p, void* d) { %s }\n'%(r,body.replace('@P',P).replace('@C',Cc).replace('@D',D)))
L=[pre+h+b0+u+FF+' '+rest for h in hs for u in ('if (bd(path, d)) ','if (unlikely(bd(path, d))) ')]
h2=[]
for r in ('bool','int'):
  for body in ('return p == 0 || *(const u8*)p == 0;','return !(p != 0 && *(const u8*)p != 0);','return p ? *(const u8*)p == 0 : true;','return unlikely(p == 0) || unlikely(*(const u8*)p == 0);','if (p == 0) return true; return *(const u8*)p == 0;'):
    h2.append('static inline %s em9(const char* p) { %s }\n'%(r,body))
for h in h2:
  for u in ('if (unlikely(em9(path)) || unlikely(d == 0)) ','if (em9(path) || d == 0) ','if (unlikely(em9(path) || d == 0)) ','if (unlikely((int)em9(path) | (int)(d == 0))) ','if (unlikely(d == 0 || em9(path))) ','if (em9(path)) '+FF+' if (unlikely(d == 0)) ','if (unlikely(em9(path))) '+FF+' if (unlikely(d == 0)) '): L.append(pre+h+b0+u+FF+' '+rest)
  for u in ('if (unlikely(em9(path)) || unlikely(d == 0) || @A) ','if (em9(path) || d == 0 || @A) ','if (unlikely(em9(path) || d == 0) || @A) '):
     m=re.match(r'if \((\(at && .*?\))\) return',rest); L.append(pre+h+b0+u.replace('@A',m[1])+FF+' '+rest[rest.index('return fn_00ad2178'):])
print(len(L)); add('00ad3c88',L); run(100)
