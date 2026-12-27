import bat,os,re
os.environ['FL']='-O3 -fno-strict-aliasing -fno-exceptions'
S=os.environ['S']; p=S+'/keep/hj_00df9d50.cpp'; t=open(p).read()
i=t.index('void En::sp(const V4& p, const V4& r) {'); j=t.index('// as')
C='struct Op { u8 m_0; Op(u8 k) : m_0(k) {} Op() {} }; struct Op1 : Op { En* m_4; Op1(En* e) : Op(22), m_4(e) {} }; struct Op2 : Op { En* m_4; V4* m_8; Op2(En* e, const V4& p, const V4& r) : Op(24), m_4(e) { m_8 = (V4*)TM->allocateChunk(32, 4); m_8[0] = p; m_8[1] = r; } }; '
C2='struct Op { u8 m_0; En* m_4; V4* m_8; Op() {} Op(En* e) : m_0(22), m_4(e) {} Op(En* e, const V4& p, const V4& r) : m_0(24), m_4(e) { m_8 = (V4*)TM->allocateChunk(32, 4); m_8[0] = p; m_8[1] = r; } }; typedef Op Op1; typedef Op Op2; '
o=re.search(r'struct Op \{.*?\};',t).group(0)
rest='w->lk(); %s w->m_8->up(%s, 1, w, 7); if (m_16) fn_00e23cf8(%s, 1, w); if (!fx()) { if (w->m_210 && ((u8*)this)[232] != 5) de(); w->ac(this); } if (w->m_88) w->m_88->m_24 = true; w->ul();'
mv='((Mo*)((char*)this + 224))->sp(p, r);'
V=[];K=[]
for ci,c in enumerate([C,C2]):
  for e in [('En* e = this;','&e'),('En* e[1] = { this };','e')]:
    r=rest%(e[0],e[1],e[1])
    for q1 in ['Op2 o(this, p, r); m_8->q(o);','m_8->q(Op2(this, p, r));']:
      for q2 in ['Op1 o(this); w->q(o);','w->q(Op1(this));']:
        for st in ['if (m_8 && m_8->m_144) { %s return; } %s Wd* w = m_8; if (w) { if (w->m_144) { %s return; } %s }','if (m_8 && m_8->m_144) { %s return; } %s if (Wd* w = m_8) { if (w->m_144 == 0) { %s } else { %s } }','if (m_8 && m_8->m_144) { %s } else { %s if (Wd* w = m_8) { if (w->m_144) { %s return; } %s } }']:
          a=(q1,mv,q2,r) if '== 0' not in st else (q1,mv,r,q2)
          V.append(t[:i].replace(o,c)+'void En::sp(const V4& p, const V4& r) { '+st%a+' }\n'+t[j:]); K.append((ci,e[1],q1[:4],q2[:4],st[30:60]))
rr,D=bat.score('00df9d50',V); print(rr); k=min(range(len(V)),key=lambda x:rr[x]); print(K[k]); bat.show('00df9d50',D[k],1500)
if rr[k]<114: open(p,'w').write(V[k])
