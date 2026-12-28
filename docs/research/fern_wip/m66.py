import re,os,random,sys
S=os.environ['S']
src=open(S+'/m63.py').read()
src=src[src.index("src="):src.index("exec(src)")]
exec(src); src=src.split('N=0;R=[]')[0]; exec(src)
random.seed(int(os.environ.get('SEED','1')))
A0='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
AF={'d':A0,'k':'{ K k(c->tag); a = (Rec*)fn_0002b9a0(k, c->n * 112 & ~15, 0); }','n':'K k(c->tag); a = (Rec*)fn_0002b9a0(k, c->n * 112 & ~15, 0);','r':'K k(c->tag); a = (Rec*)ar(k, c->n * 112 & ~15);','s':'a = (Rec*)ar(K(c->tag), c->n * 112 & ~15);','t':'a = (Rec*)av(K(c->tag), c->n * 112 & ~15);','h':'a = (Rec*)al2(c, 112);','c':'const K& k = K(c->tag); a = (Rec*)fn_0002b9a0(k, c->n * 112 & ~15, 0);'}
assert A0 in pre
HH='static void* ar(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); } static void* av(K k, u32 n) { return fn_0002b9a0(k, n, 0); } void set('
fs=[];nm=[];seen=set()
while len(fs)<2400:
    ab,f,g,l=random.choice(list(AF)),random.choice(list(F)),random.choice(list(F)),random.choice(list(F))
    wr=random.choice((0,1,2))
    if (ab,f,g,l,wr) in seen: continue
    seen.add((ab,f,g,l,wr))
    al=F[f](0)+''.join(F[g](j) for j in range(1,5))+F[l](5)
    x=pre.replace(A0,AF[ab]).replace('void set(',HH,1)+al+post
    if wr and 'q' in (f,g,l): continue
    if wr==1: x=x.replace('int chk() {','void gets(const Cfg* c) { %s } int chk() {'%al,1); i=x.rindex(al); x=x[:i]+'gets(c); '+x[i+len(al):]
    if wr==2: x=x.replace('int chk() {','void get0(const Cfg* c) { %s } void gets(const Cfg* c) { %s } int chk() {'%(F[f](0),al[len(F[f](0)):]),1); i=x.rindex(al); x=x[:i]+'get0(c); gets(c); '+x[i+len(al):]
    x=re.sub(r'K\(c->tag\)','fn_0002b48c(c->tag)',x); x=re.sub(r'K k(\d?)\(c->tag\)',r'K k\1 = fn_0002b48c(c->tag)',x); x=x.replace('K(int) __asm__("fn_0002b48c"); };','};\nextern "C" K fn_0002b48c(int);')
    fs.append(x); nm.append((ab,f,g,l,wr))
def gg(t):
    n,x=t; r=compf('fn_'+a,n,x,['-O2'])
    if r=='x': return (-1,)
    s=slots(r[1]); return (sum(p==q for p,q in zip(s,slots(T))),-bat.sc(T,r[1]),nm[n],s,n)
R=[r for r in ThreadPool(3).map(gg,list(enumerate(fs))) if r[0]>=0]
print(len(R))
R.sort(key=lambda r:(-r[0],-r[1]))
for r in R[:10]: print(r)
R.sort(key=lambda r:-r[1])
for r in R[:5]: print(r)
open(S+'/h_00bde430.cpp','w').write(fs[R[0][4]])
