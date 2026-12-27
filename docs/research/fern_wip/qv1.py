import re,sys,ce
from pw1 import H0
from rj import *
H=H0+r'''
struct Nm { const char* s; u32 h; };
struct Op { u32 z[13]; @p w52; u32 w56, w60, ty; u32 w68; Nm nm; u32 z1[8]; u64 a112; u64 a120; @k a128; u32 z2[18]; u32 st; };
extern double tk __asm__("lbl_015502a8"); extern const char* const nt[] __asm__("lbl_013549b8");
extern "C" { int fn_00bcdc20(char*, u32, const char*, ...); void fn_00adea8c(const char*, ...); }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline bool isf(int t) { return @F; }
static inline const char* nmo(u32 t) { @N }
static inline @u us(s64 t) { return (@u)((double)t / tk); }
static inline s64 ml(s64 u) { return (u + 999) / 1000; }
static inline float fl_(s64 m) { return (float)m / 1000.0f; }
static inline float sec() { return (float)ml(us(tb())) / 1000.0f; }
'''
B='''void f(Op* o, const char* w) { @T char b[80]; if (isf(ty)) { if (o->a128 == 0x7fffffffffffffffLL) fn_00bcdc20(b, 80, "off=$%016llX, len=max,       ", o->a112); else fn_00bcdc20(b, 80, "off=$%016llX, len=$%08llX", o->a112, o->a128); } else if (ty == 5) fn_00bcdc20(b, 80, "off=$%016llX,                ", o->a112); else { @S } @L }'''
o=dict(p=['const char*','u32'],k=['s64','u64'],u=['u64','s64'],
 F=['t == 17 || t == 10 || t == 11','t == 10 || t == 11 || t == 17'],
 N=['return t <= 19 ? nt[t] : "UNKNOWN";','if (t < 20) return nt[t]; return "UNKNOWN";','if (t > 19) return "UNKNOWN"; return nt[t];','return t < 20 ? nt[t] : "UNKNOWN";'],
 T=['%s ty = %s ? 17 : o->ty;'%(t,c) for t in ('int','u32') for c in ('(u32)(o->st - 9) <= 2','(o->st >= 9 && o->st <= 11)','(o->st == 9 || o->st == 10 || o->st == 11)')]+['int ty = 17; if (!(o->st >= 9 && o->st <= 11)) ty = o->ty;','int ty = o->ty; if (o->st >= 9 && o->st <= 11) ty = 17;'],
 S=['b[0] = \' \'; b[1] = 0;','__builtin_strcpy(b, " ");'],
 L=['fn_00adea8c("%%09.4f: %%14s op $%%08X, %%-10s %%-39s%%s\\n", %s, w, (int)o->w60, %s, b, %s);'%(a,n,q) for a in ('sec()','(double)sec()','fl_(ml(us(tb())))') for n in ('nmo(ty)',) for q in ('*o->nn ? o->nn : ""','o->nn[0] != 0 ? o->nn : ""','ne(o->nn)')])
B=B.replace('nn','w52')
H+='static inline const char* ne(const char* s) { return *(const u8*)s ? s : ""; }\n'
o['L']=[x.replace('*o->nn','*(const u8*)o->nn').replace('o->nn[0]','(u8)o->nn[0]').replace('nn','w52') for x in o['L']]
o['p']=['const char*']
o['L']=o['L']+[('s64 t = tb(); const char* n = nmo(ty); '+x.replace('tb()','t').replace('sec()','fl_(ml(us(t)))').replace('nmo(ty)','n')) for x in o['L']]
def g(c): return re.sub(r'@([A-Zpku])\b',lambda m:c[m[1]],H+B.replace('@T','@T '))
if __name__=='__main__':
    ce.err(g({k:v[0] for k,v in o.items()}),'00ad90a8'); rand('00ad90a8',o,g,float(sys.argv[1]),[k for k in o if len(o[k])>1],seed=1)
