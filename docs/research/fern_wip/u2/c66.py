import sys; sys.argv=['x']
import c63; from c63 import *
KA['cnt']='u16* t = indices(); u32 key = e->key; u16 count = used.count; u32 m = count; u32 pos = 0;'
KA['mr']='u16* t = indices(); u32 key = e->key; u32 mm = n(); const u32& m = mm; u32 pos = 0;'
KA['pr']='u16* t = indices(); u32 key = e->key; u32 m = n(); u32 p0 = 0; u32& pos = p0;'
H1='    static bool below(const u32& a, const u32& b) { return a < b; }\n    static bool inr(u32 a, const u32& b) { return a < b; }\n    static bool room(const u32& n, u32 p) { return n >= p; }\n    static void skip(cache_entry* base, u16* t, const u32& n, u32 key, u32& pos) { if (pos < n && entry_of(base, t[pos])->key <= key) pos++; }\n'
CQ.update({'b':'if (below(pos, m)','i':'if (inr(pos, m)','nb':'if (below(pos, n())'})
MQ.update({'b':'if (!below(m, pos)) {','r':'if (room(m, pos)) {'})
sb=s57.replace('    void insert_index(',H1+'    void insert_index(',1)
def srct(k):
    l,q,c_,y,m,u,i,o,a,z=k
    if (i=='A')!=(o=='A') or (a=='-' and z=='yy'): return None
    try: return rp(sb,(LOO,LX[l]),*KQ[q],(CQ['-']+' && '+KY['-']+') pos++;','skip(block->base, t, m, key, pos);' if c_=='s' else CQ[c_]+' && '+KY[y]+') pos++;'),(MQ['-'],MQ[m]),*UPF[u],(HD0,KA[o]),(T1,INS2[i]),(F1,A1[a]),(F2,A2[z]))
    except AssertionError: return None
CQ['s']=''
if __name__=='__main__':
    G=[('hlm',q,c_,'-',m,u,'-',o,a,z) for q in ('-','r') for c_ in ('b','i','s','l','m','nb') for m in ('-','b','r') for u in ('-','r') for o in ('-','mr','pr') for a,z in (('-','-'),)]
    def g(k):
        s=srct(k); r=compf('00bf5754',abs(hash(k))%10**9,s,['-O2']) if s else 'x'; return None if r=='x' else (bat.sc(T,r[1]),len(r[1]),k)
    with ThreadPoolExecutor(4) as ex: Z=sorted([z for z in ex.map(g,G) if z])
    print(len(Z)); [print(z) for z in Z[:6]]
    climb5('00bf5754','00bf5754',srct,[('hlm',),KQ,CQ,KY,MQ,UPF,INS2,KA,A1,A2],[z[2] for z in Z[:25]],45)
