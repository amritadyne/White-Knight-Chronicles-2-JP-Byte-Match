import sys; sys.argv=['x','y']
exec(open(__import__('os').environ['S']+'/n20.py').read())
fs=[];nm=[]
UN=['union Vl { long long s; U8 u; };','struct Vl { union { long long s; U8 u; }; };','struct Vl { U8 u; };']
DG2="static inline int digits(const char* b, int i, int n, u32 base, OT out) { U8 v = 0; for (; i < n; i++) { char c = b[i]; u32 d; if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'B' && c <= 'F') d = c - 'A' + 10; else if (c >= 'b' && c <= 'f') d = c - 'a' + 10; else break; if (d >= base) break; v = v * base + d; } out OU = v; return i; }\n"
DG3=DG2.replace('U8 v = 0;','out OU = 0; U8 v = 0;')
DG4=DG2.replace('U8 v = 0;','out OU = 0;').replace('v = v * base + d','out OU = out OU * base + d').replace('out OU = v; ','')
for un,(ot,ou),d,bb,neg,ini in itertools.product(UN,(('Vl&','.u'),('U8&',''),('long long&','')),(DG2,DG3,DG4),('255','256'),('v.u = -v.u;','v.s = -v.s;','{ Vl w; w.u = -v.u; v = w; }'),('v.u = 0;','v.s = 0;')):
    if un==UN[2] and ('.s' in neg+ini or ot[0]=='l'): continue
    q=PR.replace('BT','const char (&b)[BB]').replace('NT','char&')
    rr='template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[BB]; Vl v; INI s->setMark(255); int n = s->read(buf, 255); if (n) { char neg; int k = parse(buf, n, VV, neg); s->rewindToMark(); s->skip(k); if (neg) NEG } out = (T)v.u; }\n'.replace('INI',ini).replace('NEG',neg).replace('VV','v' if ot=='Vl&' else 'v.u' if ot=='U8&' else 'v.s')
    fs.append(W+H+un+'\n'+(d+q+rr).replace('OT',ot).replace('OU',ou).replace('BB',bb)+'extern "C" Is* @(Is* t, int& out) { ri(t->s, out); return t; }\n'); nm.append((UN.index(un),ot,(DG2,DG3,DG4).index(d),bb,neg,ini))
#r=G('00c9d710',fs,fl=fl,D=110,th=2); print(nm[r[1]])
seen={}
def g(t):
    q=compf('fn_00c9d710',t[0],t[1].replace('@','fn_00c9d710'),fl); return (bat.sc(T,q[1]),t[0]) if q!='x' else (9999,t[0])
T=bat.target('00c9d710')
for s,k in sorted(ThreadPool(4).map(g,list(enumerate(fs)))):
    key=nm[k][:3]
    if key not in seen: seen[key]=1; print(s,nm[k])
