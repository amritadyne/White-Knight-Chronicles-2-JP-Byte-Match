from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00e64ac0').read()
ty='T ty() const { return (T)m_0_; }'
SW='switch (x->ty())'
g=['int gi() const { return m_0_; } T ty() const { return (T)gi(); }','int gi() const { return m_0_; } T ty() const { return (T)gi(); } static T id(T t) { return t; }','int gi() const { return m_0_; } T ty() const { const int g = gi(); return (T)g; }','T ty() const { return (T)m_0_; } int gi() const { return ty(); }','T ty() const { return (T)m_0_; } int gi() const { const T t = ty(); return (int)t; } ']
w=[SW,'switch (x->gi())','int y = x->gi(); switch (y)','const At::T& y = x->ty(); switch (y)','const int& y = x->ty(); switch (y)']
out=[]
for a in g:
    for b in w: out.append(s.replace(ty,a).replace(SW,b))
    out.append(s.replace(ty,a).replace(SW,w[1]).replace('x->ty() > 22','x->gi() > 22'))
cs=re.search(r'switch \(x->ty\(\)\) \{(.*?)\} \} \} \}',s).group(1)
for t in ('x->ty()','(int)x->ty()'):
    p='static inline void ds(%s y, const At* x, const B& b, float t, const C& c, D& d, E& e, F& g) { switch (y) {%s} }\n'%('At::T' if t[0]=='x' else 'int',cs)
    u=s.replace(SW+' {'+cs+'}','ds(%s, x, b, t, c, d, e, g);'%t).replace('\nvoid f(','\n'+p+'void f(')
    out.append(u)
a=out; 
for i in range(0,len(a),12): R('00e64ac0',[(s,a[i:i+12])])
s=open(K%'00fc6928').read()
m=re.search(r'c = [^;]*0x4[^;]*;',s).group(0); print(m)
R('00fc6928',[(m,['c = a.n | (c & 0x40000000);','const int q = a.n; c = q | (c & 0x40000000);','const int q = c & 0x40000000; c = a.n | q;','int q = c & 0x40000000; q |= a.n; c = q;','c = int(a.n | (c & 0x40000000));','c &= 0x40000000; c |= a.n;','c = (c & 0x40000000) + a.n;','c = a.n + (c & 0x40000000);','const int f_ = c & 0x40000000; const int q = a.n; c = q | f_;','c = or_(a.n, c & 0x40000000);']),('template <class T> struct Aq {',['static inline int or_(int a, int b) { return a | b; }\ntemplate <class T> struct Aq {'])])
