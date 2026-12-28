from k3 import *
import os,sys
S=os.environ['S']
print('-----')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
H='''typedef unsigned long long U8;
struct Rd { virtual ~Rd(); virtual void v1(); virtual void v2(); virtual int isOk() const; virtual int read(void* buf, int n); virtual int skip(int n); virtual int markSupported() const; virtual void setMark(int limit); virtual void rewindToMark(); };
struct Is { int z[2]; Rd* s; };
static inline int isSpace(char c) { return c == ' ' || c == '\\t' || c == '\\r' || c == '\\n'; }
static inline bool isX(char c) { return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'); }
static inline bool isD(char c) { return c >= '0' && c <= '9'; }
static inline void eat(Rd* s) { char buf[64]; int n; while (s->setMark(64), (n = s->read(buf, 64)) != 0) { for (int i = 0; i < n; i++) { char c = buf[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rewindToMark(); s->skip(i); return; } } } }
'''
DG='static inline int digits(BT, int i, int n, u32 base, OT out) { U8 v = 0; JD for (; JJ < n; JJ++) { char c = b[JJ]; u32 d; if (c >= \'0\' && c <= \'9\') d = c - \'0\'; else if (c >= \'B\' && c <= \'F\') d = c - \'A\' + 10; else if (c >= \'b\' && c <= \'f\') d = c - \'a\' + 10; else break; if (d >= base) break; v = v * base + d; } out = v; return JJ; }\n'
PR='static inline int parse(BT, int n, OT out, NT neg) { int i = 0; neg = 0; if (b[0] == \'+\') { i = 1; } else if (b[0] == \'-\') { i = 1; neg = 1; } u32 base = 10; if (n > i + 3 && b[i] == \'0\' && (b[i + 1] == \'x\' || b[i + 1] == \'X\') && isX(b[i + 2])) { base = 16; i += 2; } else if (n > i + 2 && b[i] == \'0\' && isD(b[i + 1])) { base = 8; i += 1; } return digits(b, i, n, base, out); }\n'
PRE=PR.replace('u32 base = 10;','u32 base;').replace('i += 1; } return','i += 1; } else base = 10; return')
RI=['template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[BB]; VT v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { NN neg; int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); if (neg) v = -v; } out = (T)v; }\n',
'template <class T> static inline void ri(Rd* s, T& out) { eat(s); char buf[BB]; VT v = 0; s->setMark(255); int n = s->read(buf, 255); if (n != 0) { int k; { NN neg; k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); if (neg) v = -v; } } out = (T)v; }\n',
'template <class T> static inline VT rv(Rd* s) { eat(s); char buf[BB]; VT v = 0; s->setMark(255); int n = s->read(buf, 255); if (n) { NN neg; int k = parse(buf, n, v, neg); s->rewindToMark(); s->skip(k); if (neg) v = -v; } return v; }\ntemplate <class T> static inline void ri(Rd* s, T& out) { out = (T)rv<T>(s); }\n']
fs=[];nm=[]
for bt,bt2,ot,nt,p,j,r,bb in itertools.product(('const char* b','const char (&b)[BB]'),('const char* b','const char (&b)[BB]'),('U8','long long'),('char','hkBool_','bool','int'),(PR,PRE),(0,1),(0,1,2),('255','256')):
    if bt=='const char* b' and bt2!=bt: continue
    if nt=='hkBool_': nt='signed char'
    d=DG.replace('BT',bt2).replace('OT','VT&').replace('JD','int j = i;' if j else '').replace('JJ','j' if j else 'i')
    q=p.replace('BT',bt).replace('OT','VT&').replace('NT',nt+'&')
    x=W+H+(d+q+RI[r]).replace('VT',ot).replace('NN',nt).replace('BB',bb)+'extern "C" Is* @(Is* t, int& out) { ri(t->s, out); return t; }\n'
    fs.append(x); nm.append((bt,bt2,ot,nt,(PR,PRE).index(p),j,r,bb))
if __name__=='__main__' and len(sys.argv)<2:
    r=G('00c9d710',fs,fl=fl,D=130,th=2); print(nm[r[1]])
