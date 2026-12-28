from ih3 import *; import itertools
b=open(S+'/hp/ih3.cpp').read()
H=re.search(r'(bool|hkBool) has\(.*?\} (?=~|Pm|\};)',b); H=re.search(r'(bool|hkBool) has\([^\n]*',b).group(0); print(H)
H=H[:H.rindex('};')].rstrip() if '};' in H else H
Hs=['bool has(const void* k) const { return h >= fnd(k); }','bool has(const void* k) const { const int i = fnd(k); const int z = h; return i <= z; }','bool has(const void* k) const { return ok2(fnd(k), *this); } static bool ok2(int i, const Pm& m) { return i <= m.h; }','bool has(const void* k) const { return ((const Pq*)this)->ok3(fnd(k)); }','bool has(const void* k) const { return (int)(long)fnd(k) <= h; }','bool has(const void* k) const { return ((const Pq*)this)->ok3((long)fnd(k)); }','hkBool has(const void* k) const { return ((const Pq*)this)->ok3(fnd(k)); }']
b=b.replace('struct Pm {','struct Pq { void* d; int n; int h; bool ok3(long i) const { return (int)i <= h; } }; struct Pm {')
iq='void ins(const void* k, unsigned long v) __asm__("fn_00cb92e4");'; assert iq in b
IQ=['void ins_(unsigned long k, unsigned long v) __asm__("fn_00cb92e4"); void ins(const void* k, unsigned long v) { ins_((unsigned long)k, v); }','void ins_(u64 k, u64 v) __asm__("fn_00cb92e4"); void ins(const void* k, unsigned long v) { ins_((u32)k, v); }','void ins_(u32 k, u32 v) __asm__("fn_00cb92e4"); void ins(const void* k, unsigned long v) { ins_((u32)k, v); }','void ins_(void* k, unsigned long v) __asm__("fn_00cb92e4"); void ins(const void* k, unsigned long v) { ins_((void*)k, v); }']
gq='int get(const void* k, unsigned long d) const __asm__("fn_00cb88d8");'; assert gq in b
GQ=['int get_(unsigned long k, unsigned long d) const __asm__("fn_00cb88d8"); int get(const void* k, unsigned long d) const { return get_((unsigned long)k, d); }','int get_(u32 k, u32 d) const __asm__("fn_00cb88d8"); int get(const void* k, unsigned long d) const { return get_((u32)k, d); }','int get_(const void* k, unsigned long d) const __asm__("fn_00cb88d8"); int get(const void* k, unsigned long d) const { return ((const Pm*)(const void*)this)->get_(k, d); }']
fr_=re.search(r'void fr\(El& e\) \{.*?\n',b).group(0)
FR=[]
for v in range(1,16):
  x=fr_
  if v&1: x=x.replace('{ void* const p = e.p; Ca c(p, g_cls);','{ Ca c(e.p, g_cls); void* const p = e.p;')
  if v&2: x=x.replace('const int n = a.n; const En* d = a.d;','const En* d = a.d; const int n = a.n;').replace('const int n = a.n; const Mb* d = a.d;','const Mb* d = a.d; const int n = a.n;')
  if v&4: x=x.replace('void fr(El& e) {','void fr(El& e) { Pm& em = e.m;').replace('e.m.has','em.has').replace('e.m.get','em.get').replace('e.m.ins','em.ins')
  if v&8: x=x.replace('const En* q = m.e; if (q &&','const En* const q = m.e; if (q &&').replace('Hd h4(c, "name"); {','{ Hd h4(c, "name");')
  FR.append(x)
s=cds('00d191a0',b,[('has',H,Hs),('ins',iq,IQ),('get',gq,GQ),('fr',fr_,FR)],secs=90,out='hp/ih4'); show(s,w=170); raw(s,n=0,m=40)
