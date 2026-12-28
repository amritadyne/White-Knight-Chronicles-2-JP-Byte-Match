import sys; sys.argv=['x','1']
import fg; from fg import *
s0=open(S+'/fam_00c082d8_015.cpp').read(); L0='u32 m = used.count; if (m < n) m = n; n = m; u16 old = size;'; E0='return s->grow(n); }'
assert L0 in s0 and E0 in s0
O=' u16 old = size;'
IN={'k':L0,'mr':'const u32 c = used.count; const u32& m = c < n ? n : c; n = m;'+O,'mref':'u32 c = used.count; n = maxr(c, n);'+O,'mre2':'u32 c = used.count; n = maxr2(n, c);'+O,'std':'n = maxr<u32>(used.count, n);'.replace('<u32>','')+O,
'e':'u32 m; if (used.count < n) m = n; else m = used.count; n = m;'+O,'nm':'u32 m = used.count; if (!(m >= n)) m = n; n = m;'+O,'q':'u32 m = used.count; m = m < n ? n : m; n = m;'+O,'q2':'u32 m = used.count; m = m >= n ? m : n; n = m;'+O,'nn':'n = used.count >= n ? used.count : n;'+O,
'bg':'u16 c = used.count; n = c < n ? n : c;'+O,'b2':'u16 c = used.count; n = c >= n ? c : n;'+O,'b3':'u16 c = used.count; u32 m = c; if (c < n) m = n; n = m;'+O,'i':'int m = used.count; if ((u32)m < n) m = n; n = m;'+O,'p':'u16 old = size;'}
OUT={'-':E0,'w':'u32 c = s->used.count; if (c < n) c = n; return s->grow(c); }','w1':'if (s->used.count < n) return s->grow(n); return s->grow(s->used.count); }','w2':'return s->grow(s->used.count < n ? n : s->used.count); }','w3':'return s->grow(max_(s->used.count, n)); }','w4':'return s->grow(maxr(s->used.count, n)); }','w5':'const u32 c = s->used.count; return s->grow(maxr(c, n)); }','w6':'u32 c = s->used.count; if (n > c) c = n; return s->grow(c); }'}
H='static inline const u32& maxr(const u32& a, const u32& b) { return a < b ? b : a; }\nstatic inline const u32& maxr2(const u32& a, const u32& b) { return b < a ? a : b; }\nstatic inline u32 max_(u32 a, u32 b) { return a < b ? b : a; }\nstruct cache_entry'
s0=s0.replace('static inline u32 max_(u32 a, u32 b) { return a < b ? b : a; }\n','').replace('struct cache_entry',H,1)
J=[(a,'-') for a in IN]+[('p',b) for b in OUT]+[('p',b) for b in OUT]; J=list(dict.fromkeys(J))
T=bat.target('00c082d8')
def g(k):
    r=compf('00bd4e7c',J.index(k),s0.replace(L0,IN[k[0]]).replace(E0,OUT[k[1]]),['-O2']); return (9999,0,k,famlib.ERR[-1][:200] if famlib.ERR else '') if r=='x' else (bat.sc(T,r[1]),len(r[1]),k,' ; '.join(r[1][:9]))
with ThreadPoolExecutor(4) as ex:
    for z in sorted(ex.map(g,J)): print(*z)
