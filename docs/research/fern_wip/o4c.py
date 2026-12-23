import o4b; from o4b import *
OLD=dict(C); C.clear()
for a in ('00e6cef0','00e6d028'):
  C[a]=[]
  for l,s in OLD[a]:
    t=s.replace('struct RO {','struct B0 { virtual ~B0() {} };\nstruct RO : B0 {').replace('struct T : stub_Bs {','struct M1 : stub_Bs { virtual ~M1() {} };\nstruct T : M1 {').replace('int z[83];','int z[83];')
    C[a].append((l+'z',t))
C['00de2530']=[];C['00de2778']=[]
for a in ('00de2530','00de2778'):
  for l,s in OLD[a]:
    if l not in ('00c0','00b0','00a0'): continue
    C[a]+=[(l+'d',s.replace('struct stub_Bs','struct Hk2 : Hk {};\nstruct stub_Bs').replace('T(int, const Hk& o)','T(int, const Hk2& o)').replace('T::T(int k, const Hk& o)','T::T(int k, const Hk2& o)').replace('RK2Hk','RK3Hk2')),
      (l+'e',s.replace('struct stub_Bs','struct Hk2 { float* d; int n, c; };\nstruct stub_Bs').replace('T(int, const Hk& o)','T(int, const Hk2& o)').replace('T::T(int k, const Hk& o)','T::T(int k, const Hk2& o)').replace('RK2Hk','RK3Hk2').replace('a = o;','a = (const Hk&)o;')),
      (l+'f',s.replace('T(int, const Hk& o)','T(int, const Hk* o)').replace('T::T(int k, const Hk& o)','T::T(int k, const Hk* o)').replace('RK2Hk','PK2Hk').replace('a = o;','a = *o;')),
      (l+'g',s.replace('b(0) { a = o; }','a(o), b(0) {}').replace('Hk& operator=(const Hk& o) {','Hk(const Hk& o) : d(0), n(0), cap(0x80000000) { *this = o; } Hk& operator=(const Hk& o) {'))]
C['00e80cb0']=[]
s=dict(OLD['00e80cb0'])['0n5']
for k,p in (('a',[(' switch',' S* q = s; switch'),('s->v = b;','q->v = b;')]),('b',[(' switch',' S* q = s; switch'),('s->v = b;','q->v = b;'),('s->a','q->a'),('s->c','q->c')]),('c',[(' switch',' S* q = s; switch'),('s->v = b;','q->v = b;'),('s->a','(char*)q + 32'),('s->c','(char*)q + 48')]),('d',[(' switch',' char* q = (char*)s; switch'),('s->v = b;','*(float*)(q + 24) = b;'),('s->a','q + 32'),('s->c','q + 48')]),('e',[('struct S {','struct S; struct I2 { float b2; };\nstruct S {'),('s->v = b;','((volatile S*)s)->v = b;')]),('f',[('float a, float b, Cx* c) { switch','float a, float b, Cx* c) { float* w = (float*)s; switch'),('s->v = b;','w[6] = b;'),('s->a','w + 8'),('s->c','w + 12')])):
  t=s
  for x,y in p: t=t.replace(x,y)
  C['00e80cb0'].append((k,t))
for a in ('00ca69a0','00ca6ac0'): C[a]=[(l,s) for l,s in OLD[a]]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try:
      r=go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
