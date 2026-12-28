exec(open(__import__('os').environ['S']+'/n37.py').read().split('J=[(a,ty,H')[0])
A=(('00c9d710','int'),('00c9dd10','short'),('00c9e108','u16'),('00c9ecd8','u32'))
X=H.replace('int i, int n, u32 base,','int i, int n, const u32& base,').replace('if (__builtin_expect(neg, 1)) v = -v; out = (T)v;','out = (T)(__builtin_expect(neg, 1) ? -v : v);').replace('const char* p = b + i;','const char* p = b + i;')
U=X.replace('long long w;','U8 w;').replace('long long& out','U8& out').replace('long long v = 0; char neg','U8 v = 0; char neg').replace('const char* p = b + i; ','')
for a,t in A+(('00c9e8e0','long long'),): print(g((a,t,X,'X')))
print(g(('00c9e500','U8',U,'U'))); print(g(('00c9e500','U8',U.replace('U8 v = 0; for','U8 v = 0; const char* p = b + i; for'),'Up')))
C='// Numbers read from a stream: skips white space, then sign, prefix 0x or 0, digits.\n'
C2='// The reader looks ahead (setMark), parses, rewinds and skips what it used.\n'
def nice(x): return C+C2+x.replace('U8','Uint64').replace('Rd','StreamReader').replace('Is*','Istream*').replace('struct Is ','struct Istream ').replace('isX(','isHexDigit(').replace('isD(','isDigit(').replace('eat(','eatWhite(').replace('ri(','readNumber(')
b=''.join(f(a,t) for a,t in A)
F1=nice(H)+b.replace('Is*','Istream*').replace('ri(','readNumber(')
F2=nice(X)+f('00c9e8e0','long long').replace('Is*','Istream*').replace('ri(','readNumber(')
F3=nice(U)+f('00c9e500','U8').replace('U8','Uint64').replace('Is*','Istream*').replace('ri(','readNumber(')
for n,F,L in (('00c9d710',F1,[a for a,t in A]),('00c9e8e0',F2,['00c9e8e0']),('00c9e500',F3,['00c9e500'])):
    print([bat.sc(bat.target(a),swd.compf('fn_'+a,77,F,fl)[1]) for a in L]); open(S+'/q3/hk3_%s.cpp'%n,'w').write(F)
