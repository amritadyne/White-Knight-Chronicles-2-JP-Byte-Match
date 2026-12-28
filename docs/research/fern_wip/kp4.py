from hv1 import *; import itertools
s=open(S+'/hp/kp3.cpp').read(); init('00cc0904',s); J=[]
b0=s.index('SR R3::det() const {'); e0=s.index('// as'); r0=re.search(r'inline void M3::row\(W& o, int i\) const \{.*?\}\n',s)[0]
RW=[r0.strip(),r0.strip().replace('UF u; ','').replace('const { ','const { UF u; '),'inline void M3::row(W& o, int i) const { o.setf(a.at(i), col(1).at(i), col(2).at(i), 0.0f); }','inline void M3::row(W& o, int i) const { const W& c1 = col(1); const W& c2 = col(2); o.setf(a.at(i), c1.at(i), c2.at(i), 0.0f); }','inline void M3::row(W& o, int i) const { const W& c1 = col(1); const W& c2 = col(2); o.setf(a.at(i), c1.at(i), c2.at(i)); }']
SF=['UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; q = u.q;','UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; q = u.q;']
SRs=['struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {}','struct SR { V4 v; SR() {} SR(V4 q) { v = q; } SR(const SR& o) { v = o.v; }','struct SR { V4 v; SR() {} SR(const V4& q) : v(q) {} SR(const SR& o) : v(o.v) {}','struct SR { V4 v; SR() {} SR(const V4& q) { v = q; } SR(const SR& o) : v(o.v) {}']; assert SRs[0] in s
G=['W u, v, w; row(u, 0); row(v, 1); row(w, 2); ','W w, v, u; row(u, 0); row(v, 1); row(w, 2); ','W u; row(u, 0); W v; row(v, 1); W w; row(w, 2); ','W u, v, w; row(v, 1); row(w, 2); row(u, 0); ','W u, v, w; row(w, 2); row(v, 1); row(u, 0); ']
E=['W x; x.crs(v, w); return SR(hd(u, x));','W x; x.crs(v, w); return hd(u, x);','W x; x.crs(v, w); SR r; r.v = hd(u, x); return r;','W x; x.crs(v, w); const SR r = hd(u, x); return r;','W x; x.crs(v, w); return u.dS(x);','W x; x.crs(v, w); const V4 p = vec_madd(u.q, x.q, ZERO()); return SR(hsum(p));','W x; x.crs(v, w); return x.dS(u);','return trip(u, v, w);']
for (a,r),(b,f),(c,q),(d,g),(e,t) in itertools.product(enumerate(RW),enumerate(SF),enumerate(SRs),enumerate(G),enumerate(E)):
  if a<2 and b: continue
  x=s.replace(r0,r+'\n'+('inline SR W::dS(const W& b) const { return SR(hsum(vec_madd(q, b.q, ZERO()))); }\nstatic inline SR trip(const W& a, const W& b, const W& c) { W x; x.crs(b, c); return a.dS(x); }\n')).replace(SRs[0],q)
  x=x.replace('struct W { V4 q; W() {}','struct SR; struct W { V4 q; W() {} inline SR dS(const W& b) const; inline void setf(float x, float y, float z, float w = 0.0f) { %s }'%f)
  x=x[:x.index('SR R3::det() const {')]+'SR R3::det() const { '+g+t+' }\n'+s[e0:]
  J.append((x,(a,b,c,d,e)))
print(len(J)); ev(J,out='hp/kp4',top=6); raw(open(S+'/hp/kp4.cpp').read(),n=0,m=60)
