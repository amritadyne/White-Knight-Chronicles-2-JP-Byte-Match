from hv1 import *; from pm import PM2 as A; import itertools
w=sys.argv[1]; J=[]
if w=='a':
  s=A+'''struct R3 : M3 { }; struct T2 { W z[2]; R3 r; }; struct T5 { W z[5]; }; struct T7 { W z; W y; W a; W b; W c; inline const W& cc(int i) const { return (&a)[i]; } };
hkBool f_(const T2& a, const T2& b) { RT }
// as ._Z2f_RK2T2S1_ 00da05d0
'''
  init('00da05d0',s.replace('RT',''))
  P0=['a.r.a.eq3(b.r.a, E)','((const T5&)a).z[2].eq3(((const T5&)b).z[2], E)','((const T7&)a).a.eq3(((const T7&)b).a, E)','((const T7&)a).cc(0).eq3(((const T7&)b).cc(0), E)','((const T5*)&a)->z[2].eq3(((const T5*)&b)->z[2], E)','(&a.z[0])[2].eq3((&b.z[0])[2], E)']
  P1=['x.col(#).eq3(y.col(#), E)','a.r.col(#).eq3(b.r.col(#), E)','((const T7&)a).cc(#).eq3(((const T7&)b).cc(#), E)','(&x.a)[#].eq3((&y.a)[#], E)','(&a.r.a)[#].eq3((&b.r.a)[#], E)']
  for (a,p),(b,q) in itertools.product(enumerate(P0),enumerate(P1)):
    for c,pre in enumerate(['const M3& x = a.r; const M3& y = b.r; ','const M3& y = b.r; const M3& x = a.r; ']):
      for d,e in enumerate(['0.001f','e']):
        J.append((s.replace('RT',('const float e = 0.001f; ' if d else '')+pre+'return '+' && '.join([p,q.replace('#','1'),q.replace('#','2')]).replace('E',e)+';'),(a,b,c,d)))
if w=='b':
  s=open(S+'/kv1.py').read(); i=s.index("  s=A+'''struct Rt"); j=s.index("if w=='c'")
  s=s[i:j].replace('struct Sh {','struct HF {').replace('virtual void q(const Aa& a, void* o) const; };\nstruct HF { const Sh* m_0; void g','virtual void q(const Aa& a, void* o) const; void g').replace("'Aa a; ob(a, t, h, r); m_0->q(a, o);'","'Aa a; ob(a, t, h, r); q(a, o);'").replace("'const Sh* s = m_0; Aa a; ob(a, t, h, r); s->q(a, o);'","'const HF* s = this; Aa a; ob(a, t, h, r); s->q(a, o);'")
  exec('\n'.join(l[2:] for l in s.split('\n')))
if w=='c':
  s=open(S+'/hp/kv1c.cpp').read(); init('00e58398',s)
  P=['int k = n; d[k] = t; n = k + 1;','d[n] = t; n++;','T* q = d + n; *q = t; n++;','T* q = &d[n]; int k = n + 1; *q = t; n = k;','int k = n; T* q = d + k; k++; *q = t; n = k;','T& q = d[n]; q = t; n = n + 1;','const int k = n + 1; d[n] = t; n = k;','new_(&d[n], t); n++;']
  o='void pb(const T& t) {'; assert o in s; i=s.index('void PC::ad('); e=s.index('// as',i); b=s[i:e]; print(b)
  for a,p in enumerate(P):
    for c,ck in enumerate(['if (n == cap()) rm(sizeof(T));','if (n >= cap()) rm(sizeof(T));']):
      h=s[:i].replace(o,'static void new_(T* q, const T& t) { *q = t; } void pz(const T& t) { %s %s } '%(ck,p)+o,1)
      for m in range(4):
        x=re.sub(r'm_44\.(pb|ex2?)\((\)\s*= )?',lambda k:'m_44.pz(' if k[2] is None else 'QQ',b)
        x=b
        # rewrite both pushes
        st=[k.start() for k in re.finditer(r'm_44\.(?:ex2?\(\) = |pb\()',b)]
        for idx,q in reversed(list(enumerate(st))):
          if not (m>>idx)&1 and m!=3: continue
          mm=re.match(r'm_44\.(ex2?\(\) = |pb\()(.*?)(\)?);',x[q:]); 
          val=mm[2] if mm[1].startswith('ex') else mm[2]
          if mm[1].startswith('ex') and mm[3]: val+=mm[3]
          x=x[:q]+'m_44.pz(%s);'%val+x[q+mm.end():]
        J.append((h+x+s[e:],(a,c,m)))
print(len(J)); ev(J,out='hp/kv2'+w,top=5); raw(open(S+'/hp/kv2%s.cpp'%w).read(),n=0,m=45)
