import sys; LR9=sys.argv[1:]; sys.argv=['x','1']
import itertools,random; from swd import *
fn,a,fl=LR9[:3]; s=open(fl).read(); T=bat.target(a); rnd=random.Random(int(LR9[3])); N=int(LR9[4])
i=s.index('    void insert_index(cache_entry* e) {'); j=s.index('\n',i)
DEC=['u16* t = indices();','u32 key = e->key;','u32 m = n();','u32 pos = 0;']
TA=['','u32 ta = (u32)t;']
UP=['pos = upper(block->base, t, m, key);','pos = upper(block->base, t, used.count, key);','pos = upper(block->base, t, m, e->key);']
CND=['m != 0','used.count != 0','n() != 0','m > 0']
C2=['if (n() > pos && key >= entry(t[pos])->key) pos++;','if (m > pos && key >= entry(t[pos])->key) pos++;','if (pos < m) { if (entry(t[pos])->key <= key) pos++; }','if (pos < n() && entry(t[pos])->key <= key) ++pos;','{ u32 c = n(); if (pos < c && key >= entry(t[pos])->key) pos++; }']
SH=['t = (u16*)(BASE + pos * 2);','t = (u16*)(pos * 2 + BASE);','t += pos;','t = &t[pos];']
C2+=[c.replace('t[pos]','t[(int)pos]') for c in C2]+[c.replace('t[pos]','*(t + pos)') for c in C2]+['if (above(t, pos, key)) pos++;','if (pos < m && !(key < entry(t[pos])->key)) pos++;','pos = skip(t, pos, m, key);']
SH+=['t += (int)pos;','t = &t[(int)pos];','t = at_(t, pos);']
WR=['if (m >= pos) { @ }','if (pos <= m) { @ }','@']
MV=['fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16));','{ u32 sz = (m - pos) * sizeof(u16); fn_00bc2ef0(t + 1, t, sz); }','fn_00bc2ef0(t + 1, t, (m - pos) * 2);']
LP=['for (u16 i = pos; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; }','for (u16 i = (u16)pos; i <= m; i++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; t++; }','for (u32 i = pos; (u16)i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; }','{ u16 i = pos; while (i <= m) { cache_entry* x = entry(*t); if (x != 0) x->at = i; i++; t++; } }','for (u16 i = pos; i <= m; ++i, ++t) if (entry(*t) != 0) entry(*t)->at = i;','for (u16 i = pos; i < m + 1; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; }','for (u16 i = pos; i <= m; i++, t++) { cache_entry* x = entry(*t); if (!x) continue; x->at = i; }','fix(t, pos, m);','fix(t, (u16)pos, m);']
FX=['','    void fix(u16* t, u16 i, u32 m) { for (; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } }\n','    void fix(u16* t, u32 p, const u32& m) { for (u16 i = p; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } }\n','    void fix(u16* t, const u32& p, const u32& m) { for (u16 i = p; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } }\n']
IDX=['*t = index(e);','*t = (u16)index(e);','{ u16 x = index(e); *t = x; }','t[0] = index(e);']
J=set()
while len(J)<N:
    p=DEC[:]; rnd.shuffle(p); ta=rnd.choice(TA); sh=rnd.choice(SH); 
    if ta and 'BASE' in sh: p.insert(rnd.randrange(p.index(DEC[0])+1,len(p)+1),ta); sh=sh.replace('BASE','ta')
    sh=sh.replace('BASE','(u32)t'); lp=rnd.choice(LP); fx=rnd.choice(FX[1:]) if 'fix(' in lp else ''
    body=' '.join([sh,rnd.choice(MV),rnd.choice(IDX),lp])
    J.add('    bool above(u16* t, u32 p, u32 key) { return p < n() && key >= entry(t[p])->key; }\n    u16* at_(u16* t, u32 p) { return t + p; }\n    u32 skip(u16* t, u32 p, u32 m, u32 key) { if (p < m && key >= entry(t[p])->key) return p + 1; return p; }\n'+fx+'    void insert_index(cache_entry* e) { '+' '.join(p)+' if (%s) { %s %s } '%(rnd.choice(CND),rnd.choice(UP),rnd.choice(C2))+rnd.choice(WR).replace('@',body)+' }')
J=sorted(J)
def g(k):
    r=compf(fn,k%200,s[:i]+J[k]+s[j:],['-O2'])
    if r=='x': return 9999,0,J[k]
    d=bat.sc(T,r[1])
    if d==0: open(S+'/fam_%si_000.cpp'%a,'w').write(s[:i]+J[k]+s[j:])
    return d,len(r[1]),J[k]
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,range(N)))
print(a,len(T),sum(x[0]==9999 for x in R)); [print(x[0],x[1],x[2][:420]) for x in R[:4]]
