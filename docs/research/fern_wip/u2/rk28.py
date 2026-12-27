T0=open(__import__('os').environ['S']+'/u2/rk27.py').read(); exec(T0[:T0.index("VS=[];NS=[]")])
MB='void w1() { m_12 = g.beg; } void w2() { m_12 = g.beg; g.cur = g.beg; } u32 gb() const { return g.beg; } void sr(const volatile Rf& s) { r.ass(s); } void sm(u32 v) { m_12 = v; } void a1(const volatile Rf& s) { AAA } Rf& gr() { return r; } void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; }'
D='g.beg = off; g.end = e; g.cur = off; '
SU=[D+'w1();',D+'m_12 = gb();',D+'sm(gb());','g.beg = off; g.end = e; w1(); g.cur = off;','g.beg = off; w1(); g.end = e; g.cur = off;','g.beg = off; g.end = e; m_12 = g.beg; g.cur = off;','s1(off, e); m_12 = g.beg;','s1(off, e); w1();']
A2={'sr':'sr(s);','a1':'a1(s);','gr':'gr().ass(s);','m':'r.ass(s);','i':AS['i'],'q':AS['q'],'v':AS['v']}
VS=[];NS=[]
for k,a in A2.items():
 for bi in ('i','s','p'):
  if k!='a1' and bi!='i': continue
  for i,su in enumerate(SU):
   for zz in ('s.sz()','s.p->m_12'):
     b='u32 z = '+zz+'; if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } '+a+' '+su+' }'
     cl='struct Rg { u32 cur; volatile u32 beg; u32 end; };\nstruct Bs { Rg g; u32 m_12; Rf r; '+MB.replace('AAA',AS[bi])+' void st(REF, u32 off, u32 n); Bs(REF, u32 off, u32 n); };\n'.replace('REF','const volatile Rf& s')
     VS.append((h+cl,b)); NS.append((k+bi,i))
exec(T0[T0.index("def go2("):])
