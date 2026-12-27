from alt2 import R
import re,os
S=os.environ['S']
R('00e2df98',[('while (lt(p[j], s)) j++; while (lt(s, p[i])) i--;',['while (lt(*(p + j), s)) j++; while (lt(s, *(p + i))) i--;','Pr *x = 0, *y = 0; for (;;) { x = &p[j]; if (!lt(*x, s)) break; j++; } for (;;) { y = &p[i]; if (!lt(s, *y)) break; i--; }','while (lt(p[j], s)) ++j; while (lt(s, p[i])) --i;']),
('Pr x = p[i]; p[i] = p[j]; p[j] = x;',['Pr& a = p[i]; Pr& b = p[j]; Pr x = a; a = b; b = x;','Pr x = p[j]; p[j] = p[i]; p[i] = x;']),
('if (i >= j) { if (i != j)',['if (j <= i) { if (j != i)','if (j > i) break; { if (i != j)']),('while (j <= i);',['while (i >= j);']),('Pr s = p[(d + h) >> 1];',['Pr s = p[(h + d) >> 1];','Pr s = p[(d + h) / 2];'])],show=600)
g='((Mo*)((char*)this + 224))->sp(p, r);'
t=open(S+'/keep/hj_00df9d50.cpp').read()
o1=re.search(r'Op o; o\.m_0 = 24;.*?m_8->q\(o\);',t).group(0)
R('00df9d50',[(' V4* m_8; u32 m_12; };',[' V4* m_8; };']),(o1,['Op o(this, p, r); m_8->q(o);']),('Op o; o.m_0 = 22; o.m_4 = this; w->q(o);',['w->q(Op(this));','Op o(this); w->q(o);']),
(' V4* m_8; }',[' V4* m_8; Op(En* e) : m_0(22), m_4(e) {} Op(En* e, const V4& p, const V4& r) : m_0(24), m_4(e) { m_8 = (V4*)TM->allocateChunk(32, 4); m_8[0] = p; m_8[1] = r; } }']) if 0 else ('struct Op { u8 m_0; En* m_4;',['struct Op { u8 m_0; En* m_4; Op() {} Op(En* e) : m_0(22), m_4(e) {} Op(En* e, const V4& p, const V4& r) : m_0(24), m_4(e) { m_8 = (V4*)TM->allocateChunk(32, 4); m_8[0] = p; m_8[1] = r; }']),
('Wd* w = m_8; if (w)',['if (Wd* w = m_8)'])],show=1400)
