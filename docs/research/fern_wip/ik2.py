from ij1 import *; import itertools,random
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b); random.seed(3)
AI=re.search(r'Ai\(\) \{.*?\}',b).group(0); CO='const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); }'; assert CO in b
X={ 'ai':(AI,['Ai() { T* const q = b; this->d = q; this->n = 0; this->c = 0x80000000 | N; }','Ai() { this->d = (T*)(void*)&b; this->n = 0; this->c = 0x80000000 | N; }','Ai() { this->c = 0x80000000 | N; this->d = b; this->n = 0; }','Ai() { set(b, 0, 0x80000000 | N); } void set(T* p, int a, int e) { this->d = p; this->n = a; this->c = e; }','Ai() { this->d = b; this->n = 0; this->c = (int)(0x80000000 + N); }','Ai() { this->d = &b[0]; const int z = 0; this->n = z; this->c = 0x80000000 | N; }']),
 'rv':(CO,['if (cap() < k) { int c2 = 2 * cap(); rs(k < c2 ? c2 : k, sizeof(T)); }','const int o = c & 0x3fffffff; if (k > o) { int c2 = o * 2; rs(c2 > k ? c2 : k, sizeof(T)); }','int o = cap(); if (o < k) { o *= 2; rs(k < o ? o : k, sizeof(T)); }','const int o = cap(); if (o >= k) return; const int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T));','if (k > cap()) gw(k); } void gw(int k) { const int c2 = 2 * cap(); rs(k < c2 ? c2 : k, sizeof(T));']),
 'hd':('m_c.rv(n);',['Ar<Kp>& mc = m_c; mc.rv(n);','((Ar<Kp>*)&m_c)->rv(n);','m_c.rv(s->m_n);']),
 'ro':('RO() : m_ref(1) {}',['RO() { m_ref = 1; }','RO() : m_ref(1) { }  ']),
 'bo':('BO() {}',['BO() { }','']),
 'ca':('CA(Mg* g) : m_g(g) {}',['CA(Mg* g) : m_g(g) { } CA() {}','CA(Mg* const& g) : m_g(g) {}','CA(Mg* g) { this->m_g = g; }']),
 'sp':('const Msp* const s = (const Msp*)a.m_s;',['const Msp* s = (const Msp*)a.m_s;','const Sh* const sh = a.m_s; const Msp* const s = static_cast<const Msp*>(sh);','const Msp* const s = static_cast<const Msp*>(a.m_s);','const Cd* const ap = &a; const Msp* const s = (const Msp*)ap->m_s;','const Msp* const& s = (const Msp* const&)a.m_s;']),
 'msp':('struct Msp : Sh { int m_n; int p[3]; hkV m_s[8]; };',['struct Msp : Sh { hkV m_s8[0]; int m_n; int p[3]; hkV m_s[8]; };','struct Msp : Sh { int m_n; hkV m_s[8]; };','struct Msp : Sh { u32 m_n; int p[3]; hkV m_s[8]; };','struct Msp : Sh { int m_n; hkV m_s[8]; ~Msp(); };']),
 'cd':('struct Cd { const Sh* m_s;',['struct Cd { const RO* m_s0; };\nstruct Cd { const Sh* m_s;'][:0]),
 'kp':('struct Kp { u32 k; CA* a; };',['struct Kp { u32 k; CA* a; Kp() {} };']),
}
J=[(b,'0')]; seen=set()
for n,(o,A) in X.items():
  assert o in b,n
  for i,a in enumerate(A): J.append((b.replace(o,a),(n,i)))
for _ in range(330):
  y=b;k=[]
  for n in random.sample(list(X),random.randint(2,5)):
    o,A=X[n]
    if A: i=random.randrange(len(A)); y=y.replace(o,A[i]); k.append((n,i))
  J.append((y,k))
ev(J,out='hp/ik2',top=5)
