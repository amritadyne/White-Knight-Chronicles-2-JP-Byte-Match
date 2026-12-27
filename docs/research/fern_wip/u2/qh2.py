exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
b0='char* q = (char*)mem + al(n * 12, 128); for (int i = 0; i != n; i++, q += sz) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; }'
for a in ('00b34024','00b33f08'):
 p=S+'/gm/u2_%s.cpp'%a
 if not os.path.exists(p): p=S+'/keep/hj_%s.cpp'%a
 s=open(p).read(); V=[s]; m=re.search(r'(char\*|u32) q = [^;]*; for \([^{]*\{[^}]*\}',s)
 if not m: print(a,'no',s[:1500]); continue
 for ty in ('u32','char*'):
  for d0 in ('(u32)((char*)mem + al(n * 12, 128))','al(n * 12, 128) + (u32)mem','(u32)mem + al(n * 12, 128)'):
   for st in ('q += sz','q = sz + q','q = q + sz','q = (char*)(sz + (u32)q)'):
    for lp in ('u32 i = 0; i < n','int i = 0; i != n','u32 i = 0; i != n','int i = 0; i < n'):
      if '(char*)(sz' in st and ty=='u32': continue
      V.append(s.replace(m[0],'%s q = (%s)(%s); for (%s; i++, %s) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; }'%(ty,ty,d0,lp,st)))
 go(a,V,'u2_%s.cpp'%a)
