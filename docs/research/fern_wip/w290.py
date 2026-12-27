from gg import *
s=open(S+'/m289.body').read()
def two(a):
    i=s.index("for _a,_c in (('%s'"%a); return s[i:].split('\n')[:2]
A=['m_176 = 1; m_180 = 1; m_184 = 3.0f; m_172 = 4; m_188 = 3.0f;','m_176 = 1; m_180 = 1; m_172 = 4; m_184 = 3.0f; m_188 = 3.0f;','m_176 = 1; m_180 = 1; m_188 = 3.0f; m_184 = 3.0f; m_172 = 4;','m_172 = 4; m_176 = 1; m_180 = 1; m_188 = 3.0f; m_184 = 3.0f;','m_176 = 1; m_180 = 1; m_188 = 3.0f; m_172 = 4; m_184 = 3.0f;']
i=s.index('WC="'); w=s[i:].split('\n')[0]
w=w.replace('m_176 = 1; m_184 = 3.0f; m_172 = 4; m_188 = 3.0f; m_180 = 1;','@{ka}').replace('m_212 = 0.0001f; m_201 = 2;','@{kb}').replace('m_84 = 0.1f; m_40 = 0; m_80 = 0; m_81 = 1; m_168 = 0.2f;','@{kc}')
print(w); y=two('00e1f200'); y[1]=y[1].rstrip()[:-1]+",ka=%r,kb=['m_201 = 2; m_212 = 0.0001f;','m_212 = 0.0001f; m_201 = 2;'],kc=['m_84 = 0.1f; m_40 = 0; m_80 = 0; m_81 = 1; m_168 = 0.2f;','m_40 = 0; m_80 = 0; m_81 = 1; m_84 = 0.1f; m_168 = 0.2f;'])"%A
y[1]=re.sub(r"sv=\[('[^']*'),.*?\]",r"sv=[\1]",y[1]); print('\n'.join(y))
y=two('00f2b518'); y[1]=y[1].replace('_df+_en+','_df+_en.replace("return tls_m->al(1, 4);","@{al}")+')[:-1]+",al=['return tls_m->al(1, 4);'])"
j=s.index('_df='); print('\n'.join(l.replace('AMB+','AMB+') for l in s[j:].split('\n')[:2])); print('\n'.join(y))
x=g('00f7c428').replace("HV+ZV+'","HV+ZV.replace('vec_add(s, vec_sld(m, m, 4))','vec_add(s, vec_sld(s, s, 4))')+'",1)
x=opt(x,'a',['Pt* s = p; if (k) { int i = k; do { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } while (--i); } s = p + k * 4;','Pt* s = p; for (u32 i = k; i != 0; i--) { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } s = p + k * 4;','Pt* s = p; for (int i = k; i != 0; i--) { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } s = p + k * 4;','Pt* s = p; for (int i = 0; i != k; i++) { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } s = p + k * 4;']); print(x)
x=g('00fd1408').replace("HV+ZV+","HV+ZV.replace('vec_add(s, vec_sld(m, m, 4))','vec_add(s, vec_sld(s, s, 4))')+",1)
x=x.replace('struct Ms { hkV m_0, m_16, m_32, m_48, m_64;','struct Ms { hkV m_0, m_16, m_32, m_48, m_64; @{ac}').replace('m_32.q','G(2)').replace('m_48.q','G(3)').replace('m_16.q','G(1)')
x=opt(x,'t',['const float u = (t - ((float*)&m_0)[3]) * ((float*)&m_16)[3];'])
x=x[:-1]+",ac=['const V4& G(int i) const { return (&m_0)[i].q; }','V4 G(int i) const { return (&m_0)[i].q; }','const V4& G(int i) const { return ((const hkV*)this)[i].q; }','const V4& G(int i) const { return *(const V4*)((u32)this + i * 16); }','const V4& G(int i) const { return *(const V4*)((const char*)this + i * 16); }'])"; print(x)
x=g('00fe5134').replace('struct Vt { float v[6]; }; extern Vt g_v[31]','@{st} g_v[31]').replace('v.v[0]','@{v0}').replace('v.v[1]','@{v1}').replace('v.v[2]','@{v2}').replace('v.v[3]','@{v3}').replace('v.v[4]','@{v4}').replace('v.v[5]','@{v5}')
x=opt(x,'r',['','float* v = &g_v[i].a;'] ) if 0 else opt(x,'r',[''])
x=x[:-1].replace(' g_v[31]',' g_v@{sz}')+")"
Q=lambda k:['g_v[i][%d]'%k,'(&g_v[i][0])[%d]'%k,'*(g_v[0] + i * 6 + %d)'%k]
x=x[:-1].replace('@{st} g_v@{sz}','extern float g_v[31][6]')+","+",".join("v%d=%r"%(k,Q(k)) for k in range(6))+")"; print(x)
x=g('00e03ef8'); x=opt(x,'a',['Ar& r = m_336; for (int i = r.n - 1; i >= 0; i--) { if (r.d[i] == c) { Ev e(this, c, true); fr(e); r.ra(i); m_348 = 1; return; } } Ev e(this, c, false); fr(e);','Ar& r = m_336; int i = r.n - 1; for (; i >= 0; i--) if (r.d[i] == c) goto fd; { Ev e(this, c, false); fr(e); } return; fd: { Ev e(this, c, true); fr(e); r.ra(i); m_348 = 1; }'])
x=opt(x,'ra',['n--; d[i] = d[n];','C** e = d + i; n--; *e = d[n];']); print(x)
