import re,sys
from pk8 import desc
from pw1 import S
from itertools import permutations,product
a=sys.argv[1]; f=sys.argv[2]
s=re.sub(r'\n// as.*','',open(f).read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('struct V {'); j=s.index('};',s.index('bool eq(',i))+2
P=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')]
q=re.search(r'void set\(const V\* p\) ?\{ ?([^}]*)\}',s[i:j])[1].strip(); w=re.search(r'void se2\(const V\* p\) ?\{ ?([^}]*)\}',s[i:j]); w=w[1].strip() if w else q
s=s[:i]+'@V'+s[j:]; b=s.rindex('Op* f(T* t'); H,B=s[:b],s[b:]
m=re.search(r'V v; v\.(set|se2)\(&(h2?->v)\);',B); assert m; B=B.replace(m[0],'@I',1); src=m[2]
eq={x:'%s == o.%s'%(x,x) for x in 'abcde'}
E0=['return '+' && '.join(eq[x] for x in p)+';' for p in permutations('abcde')]
E0+=[e.replace('return ','return !(').replace('&&','||').replace('==','!=').replace(';',');') for e in E0[:1]]
o=dict(P=[q]+P,Q=[w]+P,E=E0,T=['void* a; void* b; void* c;']+['%s a; %s b; %s c;'%p for p in product(['void*','u32','int'],repeat=3)],X=['u32 e;','int e;','void* e;'],
 I=['V v; v.se2(&%s);'%src,'V v(%s);'%src,'V v = %s;'%src,'V v; v = %s;'%src,'const V& q = %s; V v; v.se2(&q);'%src,'V v; { u32 A = (u32)@.a, B1 = (u32)@.b, C = (u32)@.c, E1 = (u32)@.e; u64 D = @.d; v.st(A, B1, C, D, E1); }'.replace('@',src)],D=['u64 d;','s64 d;'])
bd=[x for x in re.findall(r'(o2?->[\w]+ = [^;]*;|cp\([^;]*\);|o2?->v\.set\([^;]*\);) ?(?=(?:o2?->|cp\(|return fn_00ad2178))',B)]
def g(c):
    V='struct V { %s %s %s V() {} void set(const V* p) {%s} void se2(const V* p) {%s} V(const V& o) { const V* p = &o; %s } V& operator=(const V& o) { const V* p = &o; %s return *this; } void st(u32 A, u32 B, u32 C, u64 D, u32 E) { *(u32*)&a = A; *(u32*)&b = B; *(u32*)&c = C; d = D; *(u32*)&e = E; } bool eq(const V& o) const { %s } };'%(c['T'],c['D'],c['X'],c['P'],c['Q'],c['Q'],c['P'],c['E'])
    return H.replace('@V',V)+B.replace('@I',c['I'])
if __name__=='__main__': desc(a,o,g,float(sys.argv[3]))
