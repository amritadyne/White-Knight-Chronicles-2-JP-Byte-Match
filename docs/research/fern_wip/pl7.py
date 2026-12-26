import pl6
from pl6 import *
o3['R']=['if (likely(out != 0)) *out = 0;','if (unlikely(out != 0)) *out = 0;']
o3['K']=['if ((m & 0x1c) && unlikely(!(((u64)m >> 1) & 1))) return %s;'%f_,'if ((m & 0x1c) != 0) { bool w = (m >> 1) & 1; if (unlikely(!w)) return %s; }'%f_,'if ((m & 0x1c) && unlikely(!(((s64)m >> 1) & 1))) return %s;'%f_,'if ((m & 0x1c) && !likely((m & 2) != 0)) return %s;'%f_,'if ((m & 0x1c) && !__builtin_expect((m >> 1) & 1, 1)) return %s;'%f_,'if ((m & 0x1c) && __builtin_expect(!(m & 2), 0)) return %s;'%f_]
o3['L']=[x+' @Q o->a160 = h;' for x in perms(['o->a168 = 4;','o->a192 = out;','o->ty = 9;','o->a148 = m;','o->st = 7;'],24)]
o3['Q']=['sn(&o->nm, path);']
pl6.B3=pl6.B3.replace('@L @Q','@L')
B2=pl6.B2
o2['O']=['if (off == -1) { off = h->pos; h->pos = mn(h->sz, off + n); }','if (off == -1) { off = h->pos; s64 e = off + n; h->pos = mn(h->sz, e); }','s64 p = off; if (p == -1) { p = h->pos; h->pos = mn(h->sz, p + n); }','s64 p; if (off == -1) { p = h->pos; h->pos = mn(h->sz, p + n); } else p = off;','off = ps(h, off, n);']
B2=B2.replace(o2['O'][0],'@O').replace('Op* f(T* t','static inline s64 ps(Fh* h, s64 off, s64 n) { if (off == -1) { off = h->pos; h->pos = mn(h->sz, off + n); } return off; }\nOp* f(T* t')
def gen2(c):
    s=B2
    L=c['L']
    if 's64 p' in c['O']: L=L.replace('= off','= p')
    s=s.replace('@O',c['O']).replace('@L',L)
    for k in ('Z','V','W','D','G','N','A','X','M','C','Y'): s=s.replace('@'+k,c[k])
    return s
B2=B2.replace('if (unlikely(off < -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (at && @X) return fail(t, o, 0x80010707);','@Y')
f7='return fail(t, o, 0x80010707);'
o2['Y']=['if (unlikely(off < -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (at && unlikely((at->fl & 0x3000) != 0)) '+f7,'if (unlikely(off < 0) && unlikely(off != -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) '+f7+' if (at && unlikely((at->fl & 0x3000) != 0)) '+f7]
o2['G']=opt['G']+['V v; v.set(&h->v); ']
if __name__=='__main__':
    desc(a3,o3,pl6.gen3,45); desc(a2,o2,gen2,50)
