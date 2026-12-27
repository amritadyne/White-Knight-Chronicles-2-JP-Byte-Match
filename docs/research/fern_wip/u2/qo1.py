exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
for a in ('00b24f4c','00b25138'):
 s=open(S+'/bs/%s.cpp'%a).read(); V=[]
 m=re.search(r'template <class T> struct Ar \{.*\n',s)[0]
 use=re.search(r'Ar<\w+> a',s)[0]
 for ty in ('u32 cap; u32 n; Op* d;','u32 cap; u32 n; T* d;'):
  for lp in ('for (u32 i = 0; i < n; i++) d[i].~Op();','for (u32 i = 0; n > i; i++) d[i].~Op();','for (u32 i = 0; i < n; ++i) (d + i)->~Op();','for (u32 i = 0; i < n; i++) (i + d)->~Op();','for (int i = 0; i < (int)n; i++) d[i].~Op();','u32 i = 0; while (i < n) { d[i].~Op(); i++; }','for (u32 i = 0; i < n; i++) { Op& o = d[i]; o.~Op(); }','for (u32 i = 0; i < n; i++) at(i).~Op();'):
   for tl in ('d = 0; cap = 0; n = 0;','n = 0; d = 0; cap = 0;','cap = 0; n = 0; d = 0;'):
    for fr in ('fn_00b2e380(d, 4 * cap);','fn_00b2e380(d, cap * 4);'):
     z='template <class T> struct Ar { %s Op& at(u32 i) { return d[i]; } void rv(u32 m) { Op* q = (Op*)fn_00b2e4dc(m * 4, 16); fn_00bc8580(q, d, n * 4); if (d) fn_00b2e380(d, cap * 4); d = q; cap = m; } Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { %s %s %s } } };\n'%(ty,lp,fr,tl)
     V.append(s.replace(m,z).replace(use,'Ar<Op> a'))
 go(a,V,'u2_%s.cpp'%a)
