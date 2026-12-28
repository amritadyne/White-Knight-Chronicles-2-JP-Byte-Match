import sys; AR9=sys.argv[1:]; sys.argv=['x','1']
import fv; from fv import *
TL='''
extern "C" { void fn_000430e4(void*); void fn_00042dd8(void*, void*, s64); void fn_00041c84(void*, void*); void fn_00042d9c(void*); extern char D_tb[]; }
struct reader { u64 p[3776 / 8]; reader() { fn_000430e4(this); } ~reader() { fn_00042d9c(this); } };
struct reader_ctx { char p[1192]; cache* target; };
extern reader_ctx D_ctx;
static inline u32 max_(u32 a, u32 b) { return a < b ? b : a; }
static inline const u32& maxr(const u32& a, const u32& b) { return a < b ? b : a; }
static inline u32 maxv(const u32& a, const u32& b) { return a < b ? b : a; }
static inline int maxi(int a, int b) { return a < b ? b : a; }
static inline u32 maxf(u32 a, u32 b) { if (a < b) a = b; return a; }
static inline u32 maxp(u32 a, const u32& b) { u32 r = b; if (a > r) r = a; return r; }
static inline int fn_res(cache* s, u32 n) { s->grow(%(max)s); return s->size; }
extern "C" int fn_0022fb8c(cache* s, void* data, int n) {
    %(b)s
    D_ctx.target = s;
    { reader p; fn_00042dd8(&p, data, n); fn_00041c84(&p, D_tb); }
    D_ctx.target = 0;
    return 1;
}
'''
MM={'rab':'maxr(90, s->used.count)','rba':'maxr(s->used.count, 90)','vab':'maxv(90, s->used.count)','vba':'maxv(s->used.count, 90)','iab':'maxi(90, s->used.count)','fab':'maxf(90, s->used.count)','fba':'maxf(s->used.count, 90)','pab':'maxp(90, s->used.count)','pba':'maxp(s->used.count, 90)','ab':'max_(90, s->used.count)','ba':'max_(s->used.count, 90)','ge':'(s->used.count > 90u ? s->used.count : 90u)'}
RQS={'g':'if (s->size < 90) { u32 n9 = 90; if (s->used.count > n9) n9 = s->used.count; s->grow(n9); if (s->size < 90) return 0; }','r3':'if (s->size < 90) { fn_res(s, 90); if (s->size < 90) return 0; }','r4':'if (s->size < 90 && fn_res(s, 90) < 90) return 0;','v':'if (s->size < 90) { s->grow(%s); if (s->size < 90) return 0; }','r':'if (s->size < 90 && !s->reserve(%s)) return 0;','r2':'if (!s->reserve2(90)) return 0;'}
CN_='if (n < used.count) n = used.count;\n'
def fsrc(k):
    s=src3(k[:10],lambda s:s)
    if s is None: return None
    try: s=rp(s,*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]])
    except AssertionError: return None
    i=s.index('extern "C" int fn_00bd4e7c('); s=s[:i]
    s=s.replace('fn_00bd4e7c','fn_00c097ec')
    if CN_ not in s: return None
    if k[16]=='o': s=s.replace(CN_,'')
    s=s.replace(CN_,GN_[k[17]]+'\n')
    b=RQS[k[14]]; b=b%MM[k[15]] if '%' in b else b
    if k[16]!='o': b=b.replace(MM[k[15]],'90')
    i,j=meth(s,'grow'); s=s[:j]+'\n    int reserve(u32 n) { grow(n); return size >= 90; }\n    int reserve2(u32 n) { if (size >= n) return 1; grow(%s); return size >= n; }'%MM[k[15]].replace('s->','').replace('90u','n').replace('90','n')+s[j:]
    s=s.replace('struct cache_entry','static inline u32 max_(u32 a, u32 b);\nstatic inline const u32& maxr(const u32& a, const u32& b);\nstatic inline u32 maxv(const u32& a, const u32& b);\nstatic inline int maxi(int a, int b);\nstatic inline u32 maxf(u32 a, u32 b);\nstatic inline u32 maxp(u32 a, const u32& b);\nstruct cache_entry',1)
    return s+TL%{'b':b,'max':MM[k[15]].replace('90u','n').replace('90','n') if k[16]=='o' else 'n'}
GN_={'-':'if (n < used.count) n = used.count;','nn':'if (n < this->n()) n = this->n();','x':'u16 c = used.count; if (n < c) n = c;','mr':'n = maxr(n, used.count);','mv':'n = maxv(n, used.count);','mw':'n = max_(n, used.count);','i':'n = maxi(n, used.count);','c':'const cache_list& u = used; if (n < u.count) n = u.count;'}
AXF=AXV+[RQS,MM,{'o':0,'i':0},GN_]
if __name__=='__main__':
    P0=[('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val'),('b5','i9','nc','-',('w','gk','k'),'-','n2','ref','kv','val')]
    c57.CFL[:]=['-O2','-fno-exceptions']
    ST=[p+('v',v,o,'-',r,m,q,'-')  for p in P0 for v in ('-','rr') for o in ('-','gnr') for r in RQS for m in ('ba','vba') for q in 'oi']
    climb5('0022fb8c','0022fb8c',fsrc,AXF,ST,float(AR9[0]))
