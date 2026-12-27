exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b34024.cpp').read(); V=[s]; m=re.search(r'(char\*|u32) q = [^;]*; for \([^{]*\{[^}]*\}',s)
for ty in ('u32','char*'):
 for d0 in ('(u32)((char*)mem + al(n * 12, 128))','(u32)mem + al(n * 12, 128)'):
  for st in ('q = sz + q','q += sz','q = (char*)(sz + (u32)q)'):
   if '(char*)(sz' in st and ty=='u32': continue
   if st=='q = sz + q' and ty!='u32': st='q = sz + q'
   for lp in ('u32 i = 0; i != n','int i = 0; i != n','u32 i = 0; i < n','u32 i = n; i; i--#'):
    if '#' in lp: continue
    for pos in (0,1):
     for nt in ('int n','u32 n'):
      for cn in (0,1):
       z=s.replace(m[0],'%s q = (%s)(%s); for (%s; i++%s) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; %s}'%(ty,ty,d0,lp,'' if pos else ', '+st,st+'; ' if pos else ''))
       z=z.replace('u32 sz, int n, u32 tot, bool o','u32 sz, %s, u32 tot, bool o'%nt)
       if cn: z=z.replace('ii(this, n); }\n','iu(this, n); }\n')
       V.append(z)
go('00b34024',V,'u2_00b34024.cpp')
for a in ('00b33f08','00b33dfc'):
 src=[p for p in (S+'/keep/hj_%s.cpp'%a,S+'/keep/hw_%s.cpp'%a) if os.path.exists(p)]
 for p in src:
  s=open(p).read(); V=[s]
  L=re.search(r'for \(u32 i = 0; i < n; i\+\+\) \{ (.*?) d \+= sz; \}',s) or re.search(r'for \((?:u32|int) i = 0; i (?:<|!=) n; i\+\+, q \+= sz\) \{ (.*?) \}',s)
  if not L: print(a,'?'); continue
  v='d' if 'd += sz' in L[0] else 'q'
  for lp in ('u32 i = 0; i != n','int i = 0; i != n','u32 i = 0; i < n'):
   for st in ('X = sz + X','X += sz'):
    for x in ('for (%s; i++) { %s %s; }','for (%s; i++, @) { %s }'):
     V.append(s.replace(L[0],(x%(lp,L[1],st.replace('X',v))) if '@' not in x else (x%(lp,L[1])).replace('@',st.replace('X',v))))
  go(a,V,'u2_%s.cpp'%a)
