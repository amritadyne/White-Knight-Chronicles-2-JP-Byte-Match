from ih3 import *; from cds import *; import sys
b=open(S+'/hp/%s.cpp'%sys.argv[1]).read()
b=re.sub(r'static inline [^\n]*void ms\([^\n]*\n','',b)
s1=re.search(r'\{ const Sa<En>& a = [^\n]*? TM->fst\(d\); \}',b).group(0)
s2=re.search(r'\{ const Sa<Mb>& a = [^\n]*?TM->fst\(m.nm\); \} TM->fst\(d\); \}',b).group(0)
s3=re.search(r'\{ void\* const z = [^\n]*? TM->fst\(z\); \}',b).group(0); s4=re.search(r'\{ const char\* const z = [^\n]*? TM->fst\(z\); \}',b).group(0)
fe=re.search(r'void fe\(const En& e\) \{.*?\n',b).group(0); print(fe,s1,s2,s3,s4,sep='\n')
X='(const Sa<En>&)Hd(c, "declaredEnums").ar(0)'
S1=['{ const Sa<En>* const a = &%s; const int n = a->n; const En* d = a->d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }'%X,'{ const Sa<En>& a = %s; const En* const d = a.d; const int n = a.n; for (int i = 0; i < n; i++) { const En& q = d[i]; fe(q); } TM->fst(d); }'%X,'{ const Sa<En> a = %s; for (int i = 0; i < a.n; i++) fe(a.d[i]); TM->fst(a.d); }'%X,'{ const Sa<En> a = %s; const int n = a.n; for (int i = 0; i < n; i++) { const En& q = a.d[i]; fe(q); } TM->fst(a.d); }'%X,'{ const Sa<En> a = %s; const En* const d = a.d; const int n = a.n; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }'%X]
Y='(const Sa<Mb>&)Hd(c, "declaredMembers").ar(0)'
q0='const En* q = m.e; if (q && em.has(q) && em.get(q, 0)) { fe(*q); TM->fst(q); em.ins(q, 0); }'; assert q0 in s2
QS=[q0,q0.replace('const En* q','const En* const q'),q0.replace('const En* q = m.e; if (q &&','if (const En* q = m.e) if ('),q0.replace('if (q && em.has(q) && em.get(q, 0)) {','if (q) if (em.has(q)) if (em.get(q, 0)) {'),q0.replace('fe(*q); TM->fst(q);','fp(q);'),q0.replace('fe(*q); TM->fst(q); em.ins(q, 0);','{ fe(*q); TM->fst(q); } em.ins(q, 0);'),q0.replace('em.','e.m.')]
S2=[]
for e0 in ('Pm& em = e.m; ',''):
 for h in ('{ const Sa<Mb>& a = %s; E const int n = a.n; const Mb* d = a.d; for (int i = 0; i < n; i++) { const Mb& m = d[i]; Q TM->fst(m.nm); } TM->fst(d); }','{ const Sa<Mb> a = %s; E for (int i = 0; i < a.n; i++) { const Mb& m = a.d[i]; Q TM->fst(m.nm); } TM->fst(a.d); }','{ const Sa<Mb> a = %s; const Mb* const d = a.d; const int n = a.n; E for (int i = 0; i < n; i++) { const Mb& m = d[i]; Q TM->fst(m.nm); } TM->fst(d); }','{ E const Sa<Mb>& a = %s; const Mb* const d = a.d; const int n = a.n; for (int i = 0; i < n; i++) { const Mb* const p_ = d + i; const Mb& m = *p_; Q TM->fst(m.nm); } TM->fst(d); }'):
  for q in QS:
   if not e0: q=q.replace('(em.','(e.m.').replace(' em.',' e.m.')
   S2.append((h%Y).replace('E ',e0).replace('Q ',q+' '))
S3=[s3.replace('{ void* const z = ','{ TM->fst(').replace('; TM->fst(z); }','); }'),s3.replace('void* const z','void* z'),s3.replace('void* const z = *','void** const z = ').replace('fst(z)','fst(*z)')]
S4=[s4.replace('{ const char* const z = ','{ TM->fst(').replace('; TM->fst(z); }','); }'),s4.replace('char* const z','char* z'),s4.replace('const char* const z = *','const char** const z = ').replace('fst(z)','fst(*z)')]
FE=['void fe(const En& e) { for (int i = 0; i < e.n; i++) TM->fst(e.d[i].n); TM->fst(e.d); TM->fst(e.nm); }\n',fe.replace('d[i].n)','(d + i)->n)'),fe.replace('void fe(const En& e) {','void fe(const En& r) { const En* const e_ = &r; const En& e = *e_;'),fe.replace('const It8* const d = e.d; for (int i = 0; i < e.n; i++) TM->fst(d[i].n);','const It8* const d = e.d; for (int i = 0; i < e.n; i++) { const It8& t = d[i]; TM->fst(t.n); }')]
b=b.replace(fe,fe+'static inline __attribute__((always_inline)) void fp(const En* q) { fe(*q); TM->fst(q); }\n',1)
s=cds('00d191a0',b,[('s1',s1,S1),('s2',s2,S2),('s3',s3,S3),('s4',s4,S4),('fe',fe,FE)],secs=95,out='hp/ii5_'+sys.argv[1]); raw(s,n=0,m=26)
