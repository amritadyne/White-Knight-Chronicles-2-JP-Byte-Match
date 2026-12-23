import r8; from r8 import *
b=dict(F['00b149d8'])['000']; F.clear()
D='virtual void v16(void*, int);'
def add(k,t): F.setdefault('00b149d8',[]).append((k,t))
add('base',b)
hs={'A':'template <class T> void g(T& x) { v16(&x, sizeof(x)); }','B':'template <class T> void g(T* x) { v16(x, sizeof(T)); }','C':'void g(u16& x) { v16(&x, 2); } void g(u32& x) { v16(&x, 4); }','D':'u16 g2() { u16 x; v16(&x, 2); return x; } u32 g4() { u32 x; v16(&x, 4); return x; }'}
for k,h in hs.items():
  t=b.replace(D,D+' '+h)
  if k=='D': t=re.sub(r'u16 a, b; u32 c, d; .*?if \(d\)','u16 a = r->g2(); u16 b = r->g2(); u32 c = r->g4(); u32 d = r->g4(); if (d)',t)
  else: t=re.sub(r'r->v16\(&(\w), \d\)',r'r->g(%s\1)'%('&' if k=='B' else ''),t)
  add(k,t)
for k,h in (('F','template <class T> static inline void g(Rd* r, T& x) { r->v16(&x, sizeof(x)); }\n'),('G','template <class T> static inline void g(Rd* r, T* x) { r->v16(x, sizeof(T)); }\n'),('H','static inline Rd& operator>>(Rd& r, u16& x) { r.v16(&x, 2); return r; }\nstatic inline Rd& operator>>(Rd& r, u32& x) { r.v16(&x, 4); return r; }\n')):
  t=b.replace('void f(',h+'void f(')
  t=re.sub(r'r->v16\(&(\w), \d\)',{'F':r'g(r, \1)','G':r'g(r, &\1)','H':r'*r >> \1'}[k],t); add(k,t)
  if k=='H': add('I',re.sub(r'\*r >> a; \*r >> b; \*r >> c; \*r >> d','*r >> a >> b >> c >> d',t))
for p in ('u16*','u32*','char*','u8*'):
  add('q'+p,re.sub(r'r->v16\(&(\w), (\d)\)',r'r->v16((%s)&\1, \2)'%p,b.replace(D,D.replace('void*',p))))
add('J',b.replace(D,D.replace('int','u32')))
add('K',b.replace('void f(void*, Rd* r, T* o) {','void f(void*, Rd* q, T* o) { Rd* const r = q;'))
add('L',re.sub(r'r->v16\(&(\w), (\d)\)',r'r->v16((void*)(u32)&\1, \2)',b))
add('M',b.replace('u16 a, b; u32 c, d;','struct { u16 a, b; u32 c, d; } z;').replace('&a','&z.a').replace('&b,','&z.b,').replace('&c,','&z.c,').replace('&d,','&z.d,').replace('if (d) o->a.push(E3(a, c, d))','if (z.d) o->a.push(E3(z.a, z.c, z.d))'))
if __name__=='__main__': main()
