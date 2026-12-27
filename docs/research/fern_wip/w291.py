from gg import *
s=open(S+'/m290.body').read()
MMF="struct MM { void* al(int k, int s) { FL* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((ND*)p)->nx; } else p = sl(k, s); return p; } void* sl(int, int) __asm__(\"fn_00c8e418\"); "
i=s.index("_df="); t=s[i:].split('\n'); t[1]=t[1].replace("_en=AMB+","_en=AMB.replace('struct MM { ',%r)+"%MMF)
i=s.index("for _a,_c in (('00f2b518'"); print('\n'.join(t[:2]+s[i:].split('\n')[:2]))
x=g('00f7c428'); x=opt(x,'a',['Pt* s = p; int i = k; if (i) do { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } while (--i); s = p + k * 4;'])
x=x.replace('const int k = n / 4; @{a} @{b}','@{all}')
L='{ Pt* s = p; for (int i = %s; i != 0; i--) { n4(s[0].q, s[1].q, s[2].q, s[3].q); s += 4; } } '
E=' while (%s != 0) { n1(s->q); s++; %s--; }'
x=x[:-1]+",all=%r)"%[
 'const int m = n; n = n / 4; '+L%'n'+'Pt* s = p + n * 4; int j = m - n * 4;'+E%('j','j'),
 'const int m = n; n /= 4; '+L%'n'+'Pt* s = &p[n * 4]; for (int j = m - n * 4; j != 0; j--) { n1((s++)->q); }',
 'const int k = n / 4; '+L%'k'+'Pt* s = p + k * 4; n -= k * 4;'+E%('n','n'),
 'const int k = n / 4; '+L%'k'+'Pt* s = p + k * 4; n = n - k * 4; for (; n != 0; n--) { n1(s->q); s++; }',
 'const int k = n / 4; '+L%'k'+'Pt* s = p + k * 4; const int m = n - k * 4; for (int j = m; j != 0; j--) { n1(s->q); s++; }',
 'const int m = n; n = n / 4; '+L%'n'+'p += n * 4; int j = m - n * 4; while (j != 0) { n1(p->q); p++; j--; }',
 'const int k = n / 4; '+L%'k'+'const int m = k * 4; Pt* s = p + m; for (int j = n - m; j != 0; j--) { n1(s->q); s++; }']
print(x)
x=g('00fd1408').replace("'._ZN2Ms2trEfR2Tf'","'._Z1fRK2MsfR2Tf'").replace('void tr(float t, Tf& o) @{cn}; }','}').replace('void Ms::tr(float t, Tf& o) @{cn} {','void f(const Ms& mm, float t, Tf& oo) { @{pp}')
x=x.replace('((float*)&m_0)','((float*)&M->m_0)').replace('((float*)&G(1))','((float*)&M->m_16)').replace('G(2)','M->m_32.q').replace('G(3)','M->m_48.q').replace('G(1)','M->m_16.q').replace('m_0.q,','M->m_0.q,').replace('(m_64.q','(M->m_64.q').replace('const V4& M->m_16.q','const V4& G(1)')
x=re.sub(r",ac=\[.*\]\)$",")",x).replace(' @{ac}','').replace('o.','@{O}')
for k in ('M->M->',): x=x.replace(k,'M->')
x=x[:-1]+",O=['o->'],pp=['const Ms* M = (const Ms*)(u32)&mm; Tf* o = (Tf*)(u32)&oo;','const Ms* M = &mm; Tf* o = (Tf*)(u32)&oo;'])"
print(x.replace('((float*)&m_16)','((float*)&M->m_16)'))
x=g('00e03ef8'); x=x.replace('void Ph::rm(C* c) {','void Ph::rm(C* c) { @{z}')
x=opt(x,'a',['Ar& r = m_336; int i = r.n - 1; for (; i >= 0; i--) if (r.d[i] == c) goto fd; { Ev e(this, c, false); fr(e); } return; fd: { Ev e(this, c, true); fr(e); r.ra(i); m_348 = 1; }','int i = m_336.n - 1; for (; i >= 0; i--) if (m_336.d[i] == c) goto fd; { Ev e(this, c, false); fr(e); } return; fd: { Ev e(this, c, true); fr(e); m_336.ra(i); m_348 = 1; }','Ar& r = m_336; int i = r.n; while (--i >= 0) if (r.d[i] == c) goto fd; { Ev e(this, c, false); fr(e); } return; fd: { Ev e(this, c, true); fr(e); r.ra(i); m_348 = 1; }'])
x=opt(x,'ra',['C** e = d + i; n--; *e = d[n];','C** e = &d[i]; --n; *e = d[n];','C** e = d + i; const int k = --n; *e = d[k];'])
x=x.replace('for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->rm(e); }','@{lp}')[:-1]+",z=[''],lp=['for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->rm(e); }','for (int i = l.n - 1; i >= 0; i--) { Ln* q = l[i]; if (q) q->rm(e); }','int i = l.n; while (--i >= 0) { if (l[i]) l[i]->rm(e); }'])"
print(x)
