import ob7; from ob7 import *
F.clear()
HV=HD.replace('struct V { u32 a, b, c; u64 d; u32 e; };','struct V { u32 a, b, c; u64 d; u32 e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };').replace('extern const V nv','extern V nv')
HV2=HV.replace('a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;','a = o.a; e = o.e; b = o.b; c = o.c; d = o.d;')
def Y(a,sig,ps,bodies,h=None):
    for b in bodies: C(a,sig,(h or HD)+'Op* f(T* t, At* at, %s) { %s%s }'%(ps,OPN,b))
Y('00ad24e8','P1TP2AtPKcjyjPv','const char* path, u32 a, u64 b, u32 c, void* d',[CKS[0]+fl('707')+'if (path == 0 || d == 0) '+fl('707')+'sn(&o->nm, path); '+''.join(q)+OK for q in itertools.permutations(('o->ty = 19; ','o->st = 1; ','o->a128 = b; ','o->a144 = d; ','o->a112 = a; ','o->a136 = c; '))][::1][:360])
Y('00ad2f1c','P1TP2AtPKcxPv','const char* path, s64 a, void* d',[p+'if (%s) '%EP('path')+fl('705')+'if (unlikely(a < 0)) '+fl('70b')+CKS[0]+fl('707')+OK for p in [''.join(q) for q in itertools.permutations(('o->a192 = d; o->a144 = d; ','o->a168 = 288; ','o->a128 = 288; ','o->st = 1; ','o->ty = 5; '))] for p in (p+'o->a112 = a; o->a184 = a; sn(&o->nm, path); ',)])
R=['if (at) { if (%s) { if (fn_00acf180(%s) > 1) goto bad; if ((at->fl & 0x1000) && at->cb == 0) goto bad; %s} } '%(A3,A3,'%s'),
 'if (at && %s) { if (fn_00acf180(%s) > 1 || ((at->fl & 0x1000) && !at->cb)) goto bad; %s} '%(A3,A3,'%s')]
for h in (HV,HV2):
 for q0 in T2(10):
  for q in S1:
   for g in R:
    for n3 in ('if (%s) goto bad; if (unlikely(b < 0)) goto bad; if (unlikely(a < 0)) goto bad; '%EP('path'),'if (%s || unlikely(b < 0) || unlikely(a < 0)) goto bad; '%EP('path')):
     Y('00ad3a70','P1TP2AtPKcPvxx','const char* path, void* d, s64 a, s64 b',[q0+q+'sn(&o->nm, path); o->v = nv; '+n3+g%'o->fl |= 14; '+OK+'bad: '+fl('707')],h)
 for q0 in T2(11):
  for q in S1:
   for k in ('at && (at->fl & 0x3000)','at && unlikely((at->fl & 0x3000) != 0)'):
    for w in range(2):
     Y('00ad3880','P1TP2AtPKcPvxx','const char* path, void* d, s64 a, s64 b',[q0+q+'sn(&o->nm, path); o->v = nv; '+['if (unlikely(b < 0)) %sif (unlikely(a < 0)) %sif (%s) %s'%(fl('707'),fl('707'),k,fl('707')),'if (unlikely(b < 0) || unlikely(a < 0) || (%s)) %s'%(k,fl('707'))][w]+OK],h)
for g in ('if (at && %s) { if (fn_00acf180(%s) > 1) goto bad; if (at->fl & 0x1000) { if (at->cb == 0) goto bad; } } '%(A3,A3),'if (at && %s) { if (fn_00acf180(%s) > 1 || ((at->fl & 0x1000) != 0 && at->cb == 0)) goto bad; } '%(A3,A3),'if (at && !okk(at)) goto bad; ','if (at) { if (!okk(at)) goto bad; } '):
 for c in ('if (n == 1) { o->a144 = d; o->a128 = 88; o->a168 = 88; o->a192 = d; } else { o->a192 = d; o->a168 = (n == 3) ? 8 : 1; } ','if (n == 1) { o->a128 = 88; o->a144 = d; o->a168 = 88; o->a192 = d; } else { o->a192 = d; o->a168 = (n == 3) ? 8 : 1; } ','if (n == 1) { o->a144 = d; o->a168 = o->a128 = 88; o->a192 = d; } else { o->a192 = d; o->a168 = (n == 3) ? 8 : 1; } '):
  for b0 in (0,1):
   for pc in ('path','((const char*)path)'):
    ok2='static inline bool okk(At* at) { if ((at->fl & 0x3000) == 0) return true; if (fn_00acf180(at->fl & 0x3000) > 1) return false; if ((at->fl & 0x1000) && at->cb == 0) return false; return true; }\n'
    tail=g+OK+'bad: '+fl('707')
    Y('00ad3c88','P1TP2AtPKcPvi','const char* path, void* d, int n',['o->st = n; o->ty = 8; sn(&o->nm, path); '+c+('if (%s) goto bad; if (unlikely(d == 0)) goto bad; ' if b0 else 'if (%s || unlikely(d == 0)) goto bad; ')%EP(pc)+tail],HD+ok2)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
