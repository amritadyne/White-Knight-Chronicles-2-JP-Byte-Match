import bat,os,re
S=os.environ['S']
for a,g in (('00b5c5f8','00b5dd18'),('00b5c6a8','00b5de60')):
  s=open(S+'/gm/u2_%s.cpp'%g).read(); i=s.index('u32 f(Tm*'); V=[]
  b=s[i:]; x=b[b.index('Dc* d ='):b.index(' r |= m; }')]
  for y in (x,x.replace('u16 n','u32 n')):
   if a=='00b5c6a8': Y=[y,re.sub(r'for \(u32 j.*?\)( |\{)','while (n--) {',y).replace('for (u32 j = 0; j < n; j++, a++) { bt(m, a->k); }','u32 j = n; while (j--) { bt(m, a->k); a++; }')] ; Y.append(y.replace('for (u32 j = 0; j < n; j++, a++) { bt(m, a->k); }','u32 j = n; while (j--) { bt(m, a->k); a++; }'))
   else: Y=[y]
   for z in Y:
    V.append(s[:i]+'u32 f(Ms* e) { '+z+' return m; }\n// as ._Z1fP2Ms %s\n'%a)
    V.append(s[:i]+'u32 f(Ms* e) { u32 m = 0; '+z.replace('u32 m = 0;','')+' return m; }\n// as ._Z1fP2Ms %s\n'%a)
    V.append(s[:i]+'u32 f(Ms* e) { '+z.replace('Dc* d = (Dc*)((char*)e + e->m_16 + e->m_56)','char* q = (char*)e + e->m_16; Dc* d = (Dc*)(q + e->m_56)')+' return m; }\n// as ._Z1fP2Ms %s\n'%a)
    V.append(V[-2].replace('Dc* d = (Dc*)((char*)e + e->m_16 + e->m_56)','char* q = (char*)e + e->m_16; Dc* d = (Dc*)(q + e->m_56)'))
  r,D=bat.score(a,V,fl=['-O2']); print(a,r)
  if 0 in r: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[r.index(0)])
  else: bat.show(a,D[r.index(min(r))],400)
