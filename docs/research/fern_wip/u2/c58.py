import c57; from c57 import *
n5=open(S+'/n5754.cpp').read().replace('    void insert_index(','    '+R0+'\n    void insert_index(',1)
FQ='u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;'
FD={'hlm':FQ,'lhm':'u32 lo = 0; u32 hi = count - 1; int mid = 0;','hml':'u32 hi = count - 1; int mid = 0; u32 lo = 0;'}
FE={'-':'mid = lo + ((hi - lo) >> 1);','h':'{ u32 half = (hi - lo) >> 1; mid = lo + half; }'}
FC={'-':'if (key == e->key) {','e':'if (e->key == key) {','k':'u32 k = e->key; if (k == key) {'}
SIGU='static void upper(cache_entry* base, u32 key, u16* t, u32 count, u32& out)'
i,j=meth(n5,'upper'); UOLD=n5[i:j]; i,j=meth(n5,'insert_index'); IOLD=n5[i:j]
TAIL=' u32 m = count; if (!(m >= pos)) return; t = t + pos;'; assert TAIL in IOLD
TT_={'-':TAIL,'n':TAIL.replace('!(m >= pos)','m < pos'),'p':TAIL.replace('!(m >= pos)','pos > m'),'c':' if (count < pos) return; u32 m = count; t = t + pos;','r':TAIL.replace('!(m >= pos)','n() < pos'),'b':TAIL.replace('t = t + pos','t = (u16*)((u32)t + pos * 2)')}
CNT={'-':'u16 count = used.count;','n':'u16 count = n();','u':'u32 count = used.count;','un':'u32 count = n();'}
# the upper bound rewritten several ways
UB_={'-':UOLD}
L2='if (r.pos < count) { cache_entry* x = entry_of(base, t[r.pos]); if (x->key <= key) r.pos++; }'
assert L2 in UOLD
UB_['l1']=UOLD.replace(L2,'if (r.pos < count && entry_of(base, t[r.pos])->key <= key) r.pos++;')
UB_['l2']=UOLD.replace(L2,'if (count > r.pos) { cache_entry* x = entry_of(base, t[r.pos]); if (x->key <= key) r.pos++; }')
UB_['l3']=UOLD.replace(L2,'if (!(r.pos >= count)) { cache_entry* x = entry_of(base, t[r.pos]); if (key >= x->key) r.pos++; }')
UB_['w1']=UOLD.replace('for (;;) { if (!(count > r.pos) || entry_of(base, t[r.pos])->key != key) break; r.at++; r.pos++; }','while (r.pos < count && entry_of(base, t[r.pos])->key == key) { r.at++; r.pos++; }')
UB_['w2']=UOLD.replace('!(count > r.pos)','!(r.pos < count)')
UB_['w3']=UOLD.replace('for (;;) { if (!(count > r.pos) || entry_of(base, t[r.pos])->key != key) break; r.at++; r.pos++; }','for (; r.pos < count; r.pos++) { if (entry_of(base, t[r.pos])->key != key) break; }')
UB_['s']=SIGU+' { u32 pos = 0; if (count != 0) { u32 at = find(base, t, count, key, pos); if (at < count) { pos = at + 1; while (count > pos) { if (entry_of(base, t[pos])->key != key) break; pos++; } } if (pos < count) { if (entry_of(base, t[pos])->key <= key) pos++; } } out = pos; }'
UB_['s2']=UB_['s'].replace('u32 pos = 0; if','out = 0; if').replace('find(base, t, count, key, pos)','find(base, t, count, key, out)').replace('; out = pos; }',' }').replace(' pos',' out').replace('[pos]','[out]').replace('(pos','(out')
SG={'v':'u32 count, u32&','r':'const u32& count, u32&','r16':'const u16& count, u32&'}
GF={'v':'u32 count, u32 key, u32& at','r':'const u32& count, u32 key, u32& at'}
AX8=[FD,FE,FC,UB_,SG,TT_,CNT,GF,A1,A2]
def src8(k):
    d,e,q,u,sg_,t,c_,gf,a,z=k
    s=n5
    try:
        s=rp(s,(FQ,FD[d]),(FE['-'],FE[e]),(FC['-'],FC[q]),('u32 count, u32 key, u32& at',GF[gf]))
        s=s.replace(UOLD,UB_[u].replace('u32 count, u32&',SG[sg_]),1)
        s=rp(s,(IOLD,IOLD.replace(TAIL,TT_[t]).replace('u16 count = used.count;',CNT[c_])))
        F1b='cache_entry* e = entry_of(base, t[mid]);'
        s=s.replace(F1b,A1[a]).replace(F2,A2[z]) if (a,z)!=('-','yy') else None
        return s
    except AssertionError: return None
if __name__=='__main__':
    climb5('00bf5754','00bf5754',src8,AX8,[('hlm','-','-','-','v','-','-','v','-','-')],70)
