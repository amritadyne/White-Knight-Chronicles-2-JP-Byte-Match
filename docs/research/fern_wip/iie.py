import os; S=os.environ['S']
exec(open(S+'/iic.py').read().split("AA=lambda")[0].replace('hp/iib','hp/iid').replace("IQ='void ins_","IQ='int ins_"))
b=b.replace('void fst(const void* p) __asm__("fn_00c90708");','void fst(const void* p) __asm__("fn_00c90708"); void fr1(const void* const& p) { fst(p); } int fr2(const void* p) { fst(p); return 0; }  void fr3(const char* p) { fst(p); } void fr4(unsigned long p) { fst((const void*)p); }')
import random; random.seed(5)
toks=[m.start() for m in re.finditer(r'TM->fst\(',b)]; print(len(toks))
def sub(x,pick,w):
  o='';l=0
  for k,p in enumerate(toks):
    if pick>>k&1: o+=x[l:p]+'TM->%s('%w+('(const char*)(' if w=='fr3' else '(unsigned long)(' if w=='fr4' else ''); e=x.index(')',p) ; o+=x[p+8:e]+(')' if w in('fr3','fr4') else ''); l=e
  return o+x[l:]
J=[(b,'0')]
for w in ('fr1','fr2','fr3','fr4'):
  for k in range(len(toks)): J.append((sub(b,1<<k,w),(w,k)))
  J.append((sub(b,(1<<len(toks))-1,w),(w,'all')))
  for _ in range(12): q=random.randrange(1<<len(toks)); J.append((sub(b,q,w),(w,bin(q))))
Hs=[('d','const It8* const d = e.d; for (int i = 0; i < e.n; i++) TM->fst(d[i].n); TM->fst(d);','for (int i = 0; i < e.n; i++) TM->fst(e.d[i].n); TM->fst(e.d);'),('dl','const It8* const d = e.d;','const It8* const d = e.d; const int dn = e.n;')]
for n,o,x in Hs: J.append((b.replace(o,x),n))
for n,o in (('el4','struct En { const char* nm; It8* d; int n; int x3, x4; };'),):
  assert o in b
  for i,x in enumerate(('struct En { const char* nm; It8* d; int n; int x3; const void* x4; En(const En&); };','struct En { const char* nm; It8* d; int n; int x3, x4; const It8* ds() const { return d; } ~En(); };','struct En { const char* nm; Sa<It8> a_; int x3, x4; };')):
    J.append((b.replace(o,x),(n,i)))
ev(J,out='hp/iie',top=8)
