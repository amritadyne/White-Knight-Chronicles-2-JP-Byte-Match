exec(open(S+'/iic.py').read().split("s=cds(")[0]) if 0 else None
import os; S=os.environ['S']
exec(open(S+'/iic.py').read().split("AA=lambda")[0].replace('hp/iib','hp/iic').replace("IQ='void ins_","IQ='int ins_"))
J=[(b,'0')]
X='(const Sa<En>&)Hd(c, "declaredEnums").ar(0)'
F=['{ const Sa<En>& a = %s; const int n = a.n; const En* d = a.d; FOR TM->fst(d); }','{ const Sa<En>* a = &%s; const En* d = a->d; const int n = a->n; FOR TM->fst(d); }','{ const Sa<En>& a = %s; const int n = a.n; const En* d = a.d; { const En* const f_ = d; FOR } TM->fst(d); }','fa_(%s);','{ const Sa<En>& a = %s; fb_(a.d, a.n); }','{ const Sa<En>& a = %s; const int n = a.n; const void* v = a.d; const En* d = (const En*)v; FOR TM->fst(v); }','{ const Sa<En>& a = %s; const int n = a.n; void* const v = (void*)a.d; const En* d = (const En*)v; FOR TM->fst(d); }','{ const Sa<En>& a = %s; const int n = a.n; const unsigned long v = (unsigned long)a.d; const En* d = (const En*)v; FOR TM->fst(d); }','{ const Sa<En> a = %s; const int n = a.n; const En* d = a.d; FOR TM->fst(a.d); }']
G=['for (int i = 0; i < n; i++) fe(d[i]);','for (int i = 0; i < n; i++) { const En& q_ = *(const En*)((const char*)d + i * 20); fe(q_); }','for (int i = 0; i < n; i++) { const En& q_ = *(const En*)(i * 20 + (const char*)d); fe(q_); }','for (int i = 0; i < n; i++) { const En& q_ = *(const En*)(i * 20 + (int)d); fe(q_); }','for (int i = 0; i < n; i++) { const En& q_ = *(const En*)((int)d + i * 20); fe(q_); }','for (long i = 0; (int)i < n; i++) fe(d[i]);','for (u32 i = 0; (int)i < n; i++) fe(d[i]);','for (int i = 0; i < n; i++) { const En* const q_ = d + i; TM_(q_); }']
AI='static inline __attribute__((always_inline)) '
hp=AI+'void TM_(const En* q) { fe(*q); }\n'+AI+'void fa_(const Sa<En>& a) { const int n = a.n; const En* d = a.d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }\n'+AI+'void fb_(const En* d, int n) { for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }\n'
b0=b.replace(fe,fe+hp,1)
K=[(b0.replace(s1,(f%X).replace('FOR',g)),(i,j)) for i,f in enumerate(F) for j,g in enumerate(G) if j==0 or 'FOR' in f]
J=[(re.sub(r'extern "C" void stub_lcp.*?\n','',x) and pad(re.sub(r'extern "C" void stub_lcp.*?\n','',x),p),n+(p,)) for x,n in K for p in (1,2,3,4,10,35)]
ev(J,out='hp/iid',top=8)
