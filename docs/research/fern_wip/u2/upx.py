# upx.py FN ADDR FILE [pyfile-flags]: forms of upper() with separate out variable x count passing x insert_index caller
import sys; NR9=sys.argv[1:]; sys.argv=['x','1']
import itertools; from swd import *
fn,a,fl=NR9[:3]; s=open(fl).read(); T=bat.target(a)
i=s.index('    static u32 upper('); j=s.index('\n',i); m=re.search(r'(find\w*)\(base, t, count, key, (&?\w+)\)',s[i:j]); fd=m[1]; amp='&' if m[2][0]=='&' else ''
HD=['u32 count','const u32& count','u32& count']
SG=['static u32 upper(cache_entry* base, u16* t, %s, u32 key) { ']
ELT=['u16 n = t[pos]; if (entry_of(base, n)->key != key) break;','if (entry_of(base, t[pos])->key != key) break;']
AT='u32 at = %s(base, t, count, key, %sX);'%(fd,amp)
BD=['u32 miss = 0; '+AT.replace('X','miss')+' u32 pos = miss; if (at < count) { pos = at + 1; LOOP } return pos;',
'u32 miss = 0; '+AT.replace('X','miss')+' if (at < count) { u32 pos = at + 1; LOOP return pos; } return miss;',
'u32 miss = 0; '+AT.replace('X','miss')+' if (at >= count) return miss; u32 pos = at + 1; LOOP return pos;',
'u32 miss = 0; u32 pos; '+AT.replace('X','miss')+' if (at < count) { pos = at + 1; LOOP } else pos = miss; return pos;',
'u32 pos = 0; '+AT.replace('X','pos')+' if (at < count) { u32 i = at + 1; LOOPI pos = i; } return pos;',
'u32 pos = 0; '+AT.replace('X','pos')+' if (at < count) { at++; LOOPA return at; } return pos;',
'u32 pos = 0; '+AT.replace('X','pos')+' if (at < count) { at++; LOOPA pos = at; } return pos;',
'u32 miss = 0; '+AT.replace('X','miss')+' u32 pos = at; if (at < count) { pos++; LOOP } else pos = miss; return pos;',
'u32 miss = 0; '+AT.replace('X','miss')+' if (at < count) return next(base, t, count, key, at + 1); return miss;']
LP=['while (count > pos) { E pos++; }','for (; pos < count; ++pos) { E }','for (; pos < count; pos++) if (entry_of(base, t[pos])->key != key) return pos;','do { E pos++; } while (pos < count);']
II=[(),('(block->base, t, m, key)','(block->base, t, used.count, key)'),('(block->base, t, m, key)','(block->base, t, n(), key)')]
J=[]
for h,b,l,e,c in itertools.product(HD,BD,LP,ELT,II):
    if 'const' not in h and '&' in h and c: continue
    L=l.replace('E',e)
    body=b.replace('LOOPI',re.sub(r'\bpos\b','i',L)).replace('LOOPA',re.sub(r'\bpos\b','at',L)).replace('LOOP',L)
    x=SG[0]%h+body+' }'
    if 'next(' in b: x='    static u32 next(cache_entry* base, u16* t, %s, u32 key, u32 pos) { %s return pos; }\n    '%(h,L)+x
    else: x='    '+x
    t=s[:i]+x+s[j:]
    if c: 
        if c[0] not in t: continue
        t=t.replace(*c)
    J.append((t,(h,body,c)))
def g(k):
    r=compf(fn,k,J[k][0],['-O2'])
    if r=='x': return 9999,0,k
    d=bat.sc(T,r[1])
    if d==0: open(S+'/fam_%su_000.cpp'%a,'w').write(J[k][0])
    return d,len(r[1]),k
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,range(len(J))))
print(a,len(T),len(J),sum(r[0]==9999 for r in R)); [print(r[0],r[1],*J[r[2]][1]) for r in R[:5]]
open(S+'/up_%s.cpp'%a,'w').write(J[R[0][2]][0])
