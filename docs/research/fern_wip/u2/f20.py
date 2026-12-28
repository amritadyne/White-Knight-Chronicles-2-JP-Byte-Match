import sys; AR9=sys.argv[1:]; sys.argv=['x','1']
import fv; from fv import *
CN_='if (n < used.count) n = used.count;\n'
HD='extern "C" { bool fn_00c0661c(cache* s, int id, u32 n, resource_ref value, bool grow); int fn_00c07110(cache* s, u32 n); }\n'
TL={'a':'''
struct q_ { char p[44]; u32 id; }; struct p_ { q_* q; }; struct o_ { p_* p; };
struct h_ { char p[12]; cache c; };
extern "C" u32 fn_00203b00(h_* h, o_* o) { if (o == 0) return 0; u32 id = o->p->q->id; h->c.insert(id, (u32)o); return o->p->q->id; }
''','b':'''
struct q_ { char p[44]; u32 id; u32 get() const { return id; } }; struct p_ { q_* q; }; struct o_ { p_* p; u32 get() const { return p->q->get(); } };
struct h_ { char p[12]; cache c; };
extern "C" u32 fn_00203b00(h_* h, o_* o) { if (o != 0) { h->c.insert(o->get(), (u32)o); return o->get(); } return 0; }
''','c':'''
struct q_ { char p[44]; u32 id; u32 get() const { return id; } }; struct p_ { q_* q; }; struct o_ { p_* p; u32 get() const { return p->q->get(); } };
struct h_ { char p[12]; cache c; };
extern "C" u32 fn_00203b00(h_* h, o_* o) { u32 r = 0; if (o != 0) { u32 k = o->get(); u32 v = (u32)o; h->c.insert(k, v); r = o->get(); } return r; }
''','d':'''
struct q_ { char p[44]; u32 id; }; struct p_ { q_* q; }; struct o_ { p_* p; };
struct h_ { char p[12]; cache c; };
extern "C" u32 fn_00203b00(h_* h, o_* o) { if (!o) return 0; h->c.insert(o->p->q->id, (u32)o); return o->p->q->id; }
'''}
SR={'v':'u32 key, resource_ref v','r':'u32 key, const resource_ref& v','kr':'const u32& key, const resource_ref& v'}
RZ={'f':'if (!fn_00c0661c(this, group, n, none, true)) return;','u':'if (!fn_00c0661c((cache*)&used, group, n, none, true)) return;','l':'resource_ref v = none; if (!fn_00c0661c(this, group, n, v, true)) return;'}
def body_of(s,name):
    i=s.index('extern "C" int '+name+'('); b=s[i:]; b=b[b.index('{'):].rstrip()
    return s[:i],b.replace('s->','').replace('*v','v').replace('(s)','(this)')
def ins2x(k,outer=None):
    s=src3(k[:10],lambda s:s)
    if s is None: return None
    try: s=rp(s,*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]])
    except AssertionError: return None
    s,b=body_of(s,'fn_00bd4e7c')
    if 'grow(size + 1)' not in b: return None
    i,j=meth(s,'grow'); g=s[i:j]; m=re.search(r'if \(!(?:resize\(n\)|init\(group, n, none, grows\))\) return;',g)
    if not m: return None
    g=g.replace(m.group(0),RZ[k[15]]); g=re.sub(r'fn_00bd4e7c\(this, e->key, &e->value\)','insert_i(e->key, e->value)',g)
    s=s[:i]+'int insert_i('+SR[k[14]]+') '+b.replace('grow(size + 1)','fn_00c07110(this, size + 1)')+'\n    '+g.strip()+'\n    int insert('+SR[k[16]]+') '+b+s[j:]
    a='struct cache_entry'
    s=s.replace(a,'static inline void clear_all(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void clear_all2(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void free_entries(struct cache* s);\n'+a,1)
    s=s.replace('struct mem_group',HD.split('\n')[0]+'\nstruct mem_group',1) if 0 else s
    i=s.index('extern "C" {',0); s=s[:i]+HD+s[i:]
    return s+TL[k[17]]
AX2=AXV+[SR,RZ,SR,TL]
P0=[('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val'),('b5','i9','nc','-',('w','gk','k'),'-','n2','ref','kv','val'),('A','m2','nc','A',('y','g','-'),'-','a','-','rq','val'),('b2','m4','-','c',('zi','-','-'),'-','n2','ref','rq','u32')]
CFG={'00203b00':(12,44,'00c0661c','00c07110'),'00204d10':(40,48,'00c069b4','00c079f4'),'002063b8':(68,48,None,'00c082d8')}
def mk(a):
    o,f,ini,gr=CFG[a]
    def h(k):
        s=ins2x(k)
        if s is None: return None
        s=s.replace('char p[44]; u32 id;','char p[%d]; u32 id;'%f).replace('char p[12]; cache c;','char p[%d]; cache c;'%o).replace('fn_00203b00',"fn_"+a).replace('fn_00c07110','fn_'+gr)
        if ini: s=s.replace('fn_00c0661c','fn_'+ini)
        else: s=re.sub(r'!fn_00c0661c\((?:this|\(cache\*\)&used), group, n, (\w+), true\)',r'!init(group, n, \1, true)',s)
        return s
    return h
if __name__=='__main__':
    import glob,ast
    ST=[p+('v',v,'gnr','-',x,'f',y,t) for p in P0 for v in ('-','rr') for x in ('v','r') for y in ('v','r') for t in TL]
    ST+=[('q','i9','nc','-',('w','-','-'),'-','a','-','-','val','r','-','-','-','r','f','r','a')]*1
    if AR9[2]=='002063b8': ST=[(*k[:13],sl,*k[14:]) for k in ST[::3] for sl in ('N-','NQi')]+[('b3','m4','nc','-',('z','-','-'),'-','nx','-','rq','u32','v','-','gnr',sl,'r','f','kr','b') for sl in SL]
    B=climb5(AR9[2],AR9[2],mk(AR9[2]),AX2,ST,float(AR9[0]),seed=int(AR9[1]))
