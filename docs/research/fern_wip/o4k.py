import o4j; from o4j import *
AF=dict(o4d.C).get('00af4560') or o4e.OLD['00af4560']; C.clear()
C['00af4560']=[(l+k,s.replace('extern "C" { __attribute__((noinline)) void stub_00af4030(void*, N*, int*, S*); __attribute__((noinline)) bool stub_00af3a30(N*); }',d)) for l,s in AF for k,d in (('a','static __attribute__((noinline)) void stub_00af4030(void* a, N* b, int* c, S* d) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c), "r"(d) : "memory"); }\nstatic __attribute__((noinline)) bool stub_00af3a30(N* a) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a) : "memory"); return r; }'),)]
s=open(S+'/b69cd0.cpp').read() if os.path.exists(S+'/b69cd0.cpp') else ''
F('00b69cd0',AA.replace('TY','O').replace('struct AA','struct O { '+vt(7,'void go()')+'};\nstruct AA')+'struct T { int z[56]; AA l; };\nstatic __attribute__((noinline)) void stub_00b69b78(void* a) { __asm__ volatile ("" : : "r"(a) : "memory"); }\n','void @(T* t)','AA* l = &t->l; stub_00b69b78(t); O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go();')
for a,n,f in (('00b1a174',6,'00b19e2c'),('00b1a5f4',5,'00b1a2b0')):
  F(a,'struct I { '+vt(3,'bool nx(int); virtual void b(); virtual void e(); virtual int k()')+'bool is() { return nx(0); } bool ty() { return k() == %d; } };\nstatic __attribute__((noinline)) void stub_%s(void* a, I* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); }\n'%(n,f),'void @(void* t, I* p, void* u)',*[f'p->b(); {w}' for w in (f'while (p->nx(0)) {{ if (p->k() == {n}) stub_{f}(t, p, u); }} p->e();',f'while (p->is()) {{ if (p->k() == {n}) stub_{f}(t, p, u); }} p->e();',f'while (p->nx(0)) {{ if (p->ty()) stub_{f}(t, p, u); }} p->e();',f'while (p->is()) {{ if (p->ty()) stub_{f}(t, p, u); }} p->e();',f'for (; p->nx(0);) {{ if (p->k() != {n}) continue; stub_{f}(t, p, u); }} p->e();',f'while (p->nx(0)) {{ switch (p->k()) {{ case {n}: stub_{f}(t, p, u); }} }} p->e();',f'while (p->nx(0)) {{ switch (p->k()) {{ case {n}: stub_{f}(t, p, u); break; default: break; }} }} p->e();',f'while (p->nx(0)) {{ int k = p->k(); if (k == {n}) {{ stub_{f}(t, p, u); }} else {{ }} }} p->e();')])
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,34)
    except Exception as e: print(a,'EXC',str(e)[:200])
