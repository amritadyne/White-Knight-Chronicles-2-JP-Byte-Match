from pw1 import *
import bat
a='00ac85a8'
s=open(S+'/keep/f85a8.cpp').read().replace('if (unlikely((void*)p == d))','if (unlikely(d == (void*)p))')
X="else if (q[1] == '.' && se(q[2])) { q += 2; if ((void*)p == d) return false; while ((void*)--p > d && *p != '/') ; } else *p++ = '/';"
assert X in s
s0=s.replace(X,'@X'); W="if (d == (void*)p) return false; while ((void*)--p > d && *p != '/') ;"
alts=[]
for ty,ex in (('const u8*','(const u8*)q + 2'),('const u8*','(const u8*)(q + 2)'),('const void*','q + 2'),('const s8*','(const s8*)q + 2'),('const char*','q + 2')):
  R='*n' if 'void' not in ty else '*(const char*)n'
  for w in (W,W.replace("while ((void*)--p > d && *p != '/') ;","do { p--; } while ((void*)p > d && *p != '/');"),W.replace("while ((void*)--p > d && *p != '/') ;","while (d < (void*)--p) if (*p == '/') break;")):
    alts+=['else if (q[1] == \'.\' && se(q[2])) { %s n = %s; q = (const char*)n; %s } else *p++ = \'/\';'%(ty,ex,w),
     'else if (q[1] == \'.\' && se(q[2])) { %s n = %s; %s q = (const char*)n; %s } else *p++ = \'/\';'%(ty,ex,w.split(';',1)[0]+';',w.split(';',1)[1]),
     'else { %s n = %s; if (q[1] == \'.\' && se(%s)) { q = (const char*)n; %s } else *p++ = \'/\'; }'%(ty,ex,R,w),
     '%s'%'else { %s n; if (q[1] == \'.\' && (n = %s, se(%s))) { q = (const char*)n; %s } else *p++ = \'/\'; }'%(ty,ex,R,w),
     'else { %s n; if (q[1] == \'.\' && se(*(const char*)(n = %s))) { q = (const char*)n; %s } else *p++ = \'/\'; }'%(ty,ex,w),
     'else if (q[1] == \'.\' && se(q[2])) { q = (const char*)(%s); %s } else *p++ = \'/\';'%(ex,w),
     'else if (q[1] == \'.\' && se(*(const char*)(%s))) { q += 2; %s } else *p++ = \'/\';'%(ex,w),
     'else if (q[1] == \'.\' && se(*(const char*)(%s))) { q = (const char*)(%s); %s } else *p++ = \'/\';'%(ex,ex,w)]
L=[s0.replace('@X',x) for x in alts]
L+=[x.replace("unlikely(se(q[1]))","se(q[1])") for x in L]
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print('RR',[(r[i],i) for i in o][:20]); print(alts[o[0]%len(alts)]); bat.show(a,O[o[0]],2000)
