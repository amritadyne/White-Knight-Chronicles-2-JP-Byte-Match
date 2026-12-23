import p5l; from p5l import *
PL=dict(C); C.clear()
for a in ('00d7a330','00d7a508'):
  s=PL[a][0][1].replace('m0 = m1 = m2 = m3 = 0;','m3 = 0; m0 = 0; m1 = 0; m2 = 0;')
  i=s.index('{ if (m0)')+2; j=s.index('m2 = 0; }')+9
  t=s[:i]+'rl(); '+s[j:]
  t=t.replace('virtual ~T(); };','void rl() { '+s[i:j]+' } virtual ~T(); };')
  C[a]=[('a',s),('b',t),('c',t.replace('m3 = 0; m0 = 0; m1 = 0; m2 = 0;','m0 = 0; m1 = 0; m2 = 0; m3 = 0;')),('d',t.replace('m3 = 0; m0 = 0; m1 = 0; m2 = 0;','m0 = m1 = m2 = m3 = 0;'))]
for a in ('00de6998','00de6c18'):
  C[a]=[(l,s.replace('struct R2 : R1 { R2(int t) : R1(t) {} virtual ~R2(); };\n','').replace('R2','R1')) for l,s in PL[a]]
  C[a]+=[(l+'k',s.replace('int m = o + k;','int m = k + o;').replace('m < c2 ? c2 : m','c2 > m ? c2 : m')) for l,s in C[a]]
for a in ('00e3a8d0','00e3aaa8'):
  C[a]=[('l',PL[a][1][1].replace('if (s[i] != 0) {','L* l = s[i]; if (l != 0) {').replace('s[i]->go','l->go'))]
s=PL['00c8e590'][0][1]
C['00c8e590']=[('a',s.replace('int n = g.n; while','ND* b[4]; int n = g.n; while').replace('ND* b[4]; for','for')),('b',s.replace('int c = m->cnt[k];','int kk = k; int c = m->cnt[kk];')),('c',s.replace('FL& g = m->f[k]; int h = m->lim / 2;','int h = m->lim / 2; FL& g = m->f[k];')),('d',s.replace('n > h','h < n')),('e',s.replace('if (m->lim == 0) { m->s->a5(p, c, sz); return; }','if (m->lim != 0) {')[:-0 or None].replace('g.put(p); }','g.put(p); } else m->s->a5(p, c, sz); }'))]
C['00c8e590']+=[(l+'x',t.replace('ND* p, u32 sz)','ND* p, u32 sz_)').replace('int c = m->cnt','u32 sz = sz_; int c = m->cnt')) for l,t in C['00c8e590'][:3]]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
