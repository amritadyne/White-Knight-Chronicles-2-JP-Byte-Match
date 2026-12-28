import sys; DR9=sys.argv[1:]; sys.argv=['x','1']
import fx; from fx import *
TA='''
struct item { u32 key; char p[52]; };
struct table_ { cache c; char p[20]; item* items; u16 count; char q[6]; bool kind;%s };
extern "C" void fn_001bce00(table_* t, void* a, int b);
'''
LP={'a':'for (u32 i = 0; i < t->count; i++) { t->c.insert(e->key, (u32)e); e++; }','b':'for (u32 i = 0; i < t->count; i++, e++) t->c.insert(e->key, (u32)e);','c':'for (int i = 0; i < t->count; i++, e++) t->c.insert(e->key, (u32)e);','d':'for (u32 i = 0; i < t->count; i++) t->c.insert(e[i].key, (u32)&e[i]);','e':'for (int i = 0; i < t->count; i++) { t->c.insert(e->key, (u32)e); e++; }','f':'for (u16 i = 0; i < t->count; i++, e++) t->c.insert(e->key, (u32)e);','g':'for (u32 i = 0; i < t->count; i++) { item* x = &t->items[i]; t->c.insert(x->key, (u32)x); }'}
IT={'i':'t->c.init(12, t->count, 0, true);','m':'t->c.setup(12, t->count, 0, true);','z':'t->c.setup(12, t->count, 0);'}
OD={'a':'t->kind = d; fn_001bce00(t, a, b);','b':'fn_001bce00(t, a, b); t->kind = d;'}
RY={'t':'init(group, n, none, true)','g':'init(group, n, none, grows)','l':'0'}
def f15(k):
    l,it,od,ry,sr=k[14:]
    s=src3(k[:10],lambda s:s)
    if s is None: return None
    try: s=rp(s,*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]])
    except AssertionError: return None
    s,b=body_of(s,'fn_00bd4e7c')
    if 'grow(size + 1)' not in b: return None
    i,j=meth(s,'grow'); g=s[i:j]; m=re.search(r'if \(!(?:resize\(n\)|init\(group, n, none, grows\))\) return;',g)
    if not m: return None
    g=g.replace(m.group(0),'if (!%s) return;'%RY[ry]) if ry!='l' else g
    s=s[:i]+g.strip()+'\n    int setup(int id, u32 n, resource_ref v, bool g = true) { return init(id, n, v, g); }\n    int insert('+SR[sr]+') '+b+s[j:]
    s=s.replace('fn_00bd4e7c','fn_00bec7f8'); a='struct cache_entry'
    s=s.replace(a,'static inline void clear_all(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void clear_all2(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void free_entries(struct cache* s);\n'+a,1)
    return s+TA%''+'extern "C" void fn_001c15a0(table_* t, void* a, int b, bool d) {\n    %s\n    %s\n    item* e = t->items;\n    %s\n}\n'%(OD[od],IT[it],LP[l])
IT.update({'n':'u32 n = t->count; t->c.init(12, n, 0, true);','n2':'{ cache* c = &t->c; c->init(12, t->count, 0, true); }','n3':'u16 n = t->count; t->c.init(12, n, 0, true);','n4':'int n = t->count; t->c.setup(12, n, 0, true);','g':'t->c.setup3(12, t->count);','h':'t->c.setup4(t->count);'})
L0='for (u32 i = 0; (int)i < size - 1; i++)'
LQ={'-':L0,'i':'for (int i = 0; i < size - 1; i++)','r':'for (int i = 0; size - 1 > i; i++)','n':'for (int i = 0; i < (int)this->nsz() - 1; i++)','p':'for (int i = 0; i < size - 1; ++i)','o':'int i; for (i = 0; i < size - 1; i++)','r2':'for (u32 i = 0; size - 1 > (int)i; i++)','n2':'for (u32 i = 0; (int)i < (int)nsz() - 1; i++)','n3':'for (u32 i = 0; (int)i < nsz() - 1; i++)','l':'for (int i = 0; i < (int)(size - 1); i++)'}
def f15q(k):
    s=f15(k[:-1])
    if s is None or L0 not in s: return None
    return s.replace(L0,LQ[k[-1]]).replace('    int setup(int id','    const u16& nsz() const { return size; }\n    int setup3(int id, u32 n) { resource_ref v = 0; return init(id, n, v, true); }\n    int setup4(u32 n) { return init(12, n, 0, true); }\n    int setup(int id',1)
AX15=AXV+[LP,IT,OD,RY,SR,LQ]
if __name__=='__main__':
    ST=[p+('v',v,'gnr',sl,l,it,'a','t',y) for p in P0+[('b1','m4','eq','b',('-','ge','-'),'d','a','-','rq','u32')] for v in ('-','rr') for sl in ('-','N-') for l in 'ac' for it in 'im' for y in ('v','r','kr')][::2]
    import glob; ko=[ast.literal_eval(l) for l in open(S+'/b5_001c15a0.txt')]; ST=[k[:-2]+(k[-2],k[-1],q) if len(k)==19 else k for k in ko[:14] for q in LQ]+[k+('-',) for k in ST[::4]]
    climb5('001c15a0','001c15a0',f15q,AX15,ST,float(DR9[0]),seed=int(DR9[1]))
