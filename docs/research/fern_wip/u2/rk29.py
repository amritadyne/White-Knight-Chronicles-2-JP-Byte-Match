T1=open(__import__('os').environ['S']+'/u2/rk28.py').read(); exec(T1[:T1.index("VS=[];NS=[]\nfor")])
MB+=' void w3() { m_12 = gb(); } void w4() { u32 v = gb(); m_12 = v; } Bs* me() { return this; }'
CM=['this != &o','(u32)this != (u32)&o','(const volatile Rf*)this != &o','this != (const Rf*)&o','(void*)this != (void*)&o','!(this == &o)','(int)this != (int)&o','this - (const Rf*)&o != 0','&p != &o.p','(char*)this != (char*)&o']
SU=[D+'sm(gb());',D+'w3();',D+'w4();',D+'me()->m_12 = gb();',D+'me()->m_12 = me()->g.beg;',D+'Bs* k = me(); k->m_12 = k->g.beg;']
VS=[];NS=[]
for ci,c in enumerate(CM):
 for zi,z in enumerate(('u32 z = s.sz(); if (z > off) {','u32 z = s.p->m_12; if (z > off) {')):
  for i,su in enumerate(SU):
     if ci and i>1: continue
     b=z+' if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } r.ass(s); '+su+' }'
     cl='struct Rg { u32 cur; volatile u32 beg; u32 end; };\nstruct Bs { Rg g; u32 m_12; Rf r; '+MB.replace('AAA','')+' void st(REF, u32 off, u32 n); Bs(REF, u32 off, u32 n); };\n'.replace('REF','const volatile Rf& s')
     VS.append((h.replace('void ass(const volatile Rf& o) { if (this != &o)','void ass(const volatile Rf& o) { if (%s)'%c)+cl,b)); NS.append((c,zi,i))
T2=T0[T0.index("def go2("):].replace("n[0]+str(n[1])","n[0]+str(n[1:])").replace('x[0]<60','x[0]<8 or n[0]=="this != &o"')
exec(T2)
