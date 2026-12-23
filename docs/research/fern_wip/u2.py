import t8; from t8 import *
c=dict(F['00b19ab0'])['a0']; b=dict(F['00b16784'])['00']; F.clear()
PD='void stub_pad() { __asm__ volatile ("nop"); }\n'; EN='void stub_end() {}\n'
i=c.index('// as')
for n in range(1,5): add('p%d'%n,c.replace('void f(void* t',''.join(PD.replace('stub_pad','stub_pad%d'%k) for k in range(n))+'void f(void* t'))
add('e',c[:i]+EN+c[i:]); add('pe',(c[:i]+EN+c[i:]).replace('void f(void* t',PD+'void f(void* t'))
b=b.replace('Q0 : stub_C { Q0() {} virtual ~Q0(); };','Q0 : stub_C { Q0() {} virtual ~Q0(); };')
CA='fn_00b0bc8c(q, k, ty, n, off); off += m * n;'; assert CA in b
J=b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); off += n ? m * n : 0;')
q1=dict()
def two(t): return t.replace('struct Q : stub_C','struct Q0 : stub_C { Q0() {} virtual ~Q0(); };\nstruct Q : Q0')
ad2('0',b); ad2('2',two(b)); ad2('J',J); ad2('J2',two(J))
D='u32 a = r->g4(); u32 b; r->v16(&b, 4);'; assert D in b
ad2('a',J.replace(D,'u32 h[4]; u32 a = r->g4(); u32 b; r->v16(&b, 4);'))
ad2('b',J.replace(D,'u32 a; { u32 v; r->v16(&v, 4); a = v; } u32 b; r->v16(&b, 4);'))
ad2('c',J.replace(D,'u32 a = r->g4(), b = r->g4();'))
ad2('d',b.replace(CA,'{ Kf w(q, k, ty, n, off); off += m * n; }').replace('void f(T* t','struct Kf { Kf(void* q, u16 k, u8 y, u8 n, u16 o) { fn_00b0bc8c(q, k, y, n, o); } ~Kf() {} };\nvoid f(T* t'))
ad2('e',b.replace(CA,'q->ad(k, ty, n, off); off += m * n;').replace('Q() : f8','void ad(u16 a, u8 b, u8 c, u16 d) { fn_00b0bc8c(this, a, b, c, d); } Q() : f8').replace('u8 n = r->g1();','u8 n; { u8 v; r->v16(&v, 1); n = v; }'))
ad2('g',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); if (n != 0) off += m * n;'))
ad2('h',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); if (m) off += m * n;'))
if __name__=='__main__': main()
