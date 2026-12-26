import ob6; from ob6 import *
F.clear()
def EP(p): return 'unlikely(unlikely(%s == 0) || unlikely(*%s == 0))'%(p,p)
OP2_='''struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf { char s[256]; u64 a, b; };
struct V { u32 a, b, c; u64 d; u32 e; }; extern const V nv __asm__("lbl_NV");
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
'''
P7=stf('int','fn_00acf180',['u32'])
HD=z+OP2_+STB+P7+HS[0]+FS[0]+'static inline bool badat(At* at, u32 m) { return at != 0 && (at->fl & m) != 0; }\nstatic inline bool bada(At* at) { return at && unlikely((at->fl & ~0x880) != 0); }\n'
OPN='Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; '
def X(a,sig,ps,bodies):
    for b in bodies: C(a,sig,HD+'Op* f(T* t, At* at, %s) { %s%s }'%(ps,OPN,b))
OK='return fn_00ad2178(t, o); '
def fl(e): return 'return fail(t, o, 0x80010%s); '%e
CKS=['if (%s) '%c for c in (AA,AB,'unlikely(%s)'%AB,'unlikely(bada(at))')]
X('00ad30cc','P1TP2AtP2Bfj','Bf* b, u32 x',[i0+c+n+st_+OK
  for i0 in ('o->ty = 16; o->st = 1; o->a168 = 272; o->a144 = b; ','o->st = 1; o->ty = 16; o->a168 = 272; o->a144 = b; ','o->a144 = b; o->ty = 16; o->st = 1; o->a168 = 272; ')
  for c in ['if (unlikely(b == 0)) '+fl('707')+k+fl('707') for k in ('bool bad = badat(at, ~0x880); if (unlikely(bad)) ','if (unlikely(badat(at, ~0x880))) ',CKS[0])]
  for n in ('sn(&o->nm, b->s); ',)
  for st_ in [''.join(p) for p in itertools.permutations(('o->a112 = b->a; ','o->a128 = b->b; ','((Oq*)o)->w80 = 0; ((Oq*)o)->w84 = x; '))]+['o->a112 = b->a; o->a128 = b->b; ((Oq*)o)->w84 = x; ((Oq*)o)->w80 = 0; ']])
X('00ad24e8','P1TP2AtPKcjyjPv','const char* path, u32 a, u64 b, u32 c, void* d',[k+fl('707')+j+fl('707')+'sn(&o->nm, path); '+q+OK for k in CKS for j in ('if (path == 0 || d == 0) ','if (!(path && d)) ') for q in ('o->ty = 19; o->st = 1; o->a128 = b; o->a144 = d; o->a112 = a; o->a136 = c; ','o->ty = 19; o->a112 = a; o->a128 = b; o->a136 = c; o->a144 = d; o->st = 1; ','o->st = 1; o->ty = 19; o->a112 = a; o->a136 = c; o->a128 = b; o->a144 = d; ','o->ty = 19; o->a144 = d; o->a112 = a; o->a128 = b; o->a136 = c; o->st = 1; ')])
X('00ad268c','P1TP2AtPKcPv','const char* path, void* d',[k+fl('707')+j+fl('707')+q+OK for k in CKS for j in ('if (path == 0 || d == 0) ',) for q in ('o->a144 = d; sn(&o->nm, path); o->ty = 18; o->st = 1; ','sn(&o->nm, path); o->ty = 18; o->a144 = d; o->st = 1; ','sn(&o->nm, path); o->a144 = d; o->st = 1; o->ty = 18; ','o->a144 = d; sn(&o->nm, path); o->st = 1; o->ty = 18; ')])
X('00ad2f1c','P1TP2AtPKcxPv','const char* path, s64 a, void* d',[q+'if (%s) '%EP('path')+fl('705')+'if (%s) '%n+fl('70b')+k+fl('707')+OK for k in CKS[:2] for n in ('unlikely(a < 0)','a < 0') for q in ['o->ty = 5; '.join(['',''])+'%so->a192 = o->a144 = d; o->a168 = o->a128 = 288; o->a184 = o->a112 = a; sn(&o->nm, path); '%x for x in ('o->ty = 5; o->st = 1; ','o->st = 1; o->ty = 5; ')]+['%so->a192 = d; o->a144 = d; o->a128 = 288; o->a168 = 288; o->a112 = a; o->a184 = a; sn(&o->nm, path); '%x for x in ('o->ty = 5; o->st = 1; ','o->st = 1; o->ty = 5; ')]])
S1=['o->a192 = o->a144 = d; o->a168 = o->a128 = b; o->a184 = o->a112 = a; ','o->a192 = d; o->a144 = d; o->a168 = b; o->a128 = b; o->a184 = a; o->a112 = a; ']
T2=lambda n:('o->ty = %d; o->st = 1; '%n,'o->st = 1; o->ty = %d; '%n)
A3='(at->fl & 0x3000)'
G3=['if (at) { if (%s) { if (fn_00acf180(%s) > 1) goto bad; if ((at->fl & 0x1000) && at->cb == 0) goto bad; %s} } '%(A3,A3,'%s')]
X('00ad3a70','P1TP2AtPKcPvxx','const char* path, void* d, s64 a, s64 b',[q0+q+'sn(&o->nm, path); o->v = nv; '+'if (%s) goto bad; if (%s) goto bad; if (%s) goto bad; '%(EP('path'),n%'b < 0',n%'a < 0')+g%'o->fl |= 14; '+'goto ok; bad: '.replace('goto ok; ',OK)+fl('707') for n in ('unlikely(%s)',) for q0 in T2(10) for q in S1 for g in G3])
X('00ad3880','P1TP2AtPKcPvxx','const char* path, void* d, s64 a, s64 b',[q0+q+'sn(&o->nm, path); o->v = nv; '+'if (%s) %sif (%s) %sif (%s) %s'%(n%'b < 0',fl('707'),n%'a < 0',fl('707'),k,fl('707'))+OK for n in ('unlikely(%s)',) for k in ('at && (at->fl & 0x3000)','at && unlikely((at->fl & 0x3000) != 0)') for q0 in T2(11) for q in S1])
X('00ad3c88','P1TP2AtPKcPvi','const char* path, void* d, int n',[q0+'sn(&o->nm, path); '+c+'if (%s || unlikely(d == 0)) goto bad; '%EP('path')+g%''+OK+'bad: '+fl('707') for q0 in ('o->st = n; o->ty = 8; ','o->ty = 8; o->st = n; ') for g in G3 for c in ('if (n == 1) { o->a192 = o->a144 = d; o->a168 = o->a128 = 88; } else { o->a192 = d; o->a168 = n == 3 ? 8 : 1; } ','if (n == 1) { o->a144 = d; o->a128 = 88; o->a168 = 88; o->a192 = d; } else { o->a192 = d; o->a168 = (n == 3) ? 8 : 1; } ')])
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],70); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
