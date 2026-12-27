import qv1
from qv1 import *
H=qv1.H.replace('static inline bool isf(int t) { return @F; }','static inline bool isf(@G t) { return @F; }').replace('u32 w56, w60, ty; u32 w68;','u32 w56, w60; @Y ty; u32 w68;')
H+='''static inline const char* nn1(const char* const& p) { u32 s = (u32)p; const char* r = ""; if (*(const u8*)s != 0) r = (const char*)s; return r; }
static inline const char* nn2(const char* p) { u32 s = (u32)p; if (*(const u8*)s != 0) return p; return ""; }
static inline const char* nn3(const char* p) { return *(const u8*)(u32)p != 0 ? p : ""; }
static inline const char* nn4(const char* p) { return (p && *p) ? p : ""; }
static inline const char* nn5(u32 s) { u32 r = (u32)""; if (*(const u8*)s != 0) r = s; return (const char*)r; }
static inline const char* nn6(u32 s) { return *(const u8*)s != 0 ? (const char*)s : ""; }
static inline const char* nn7(u32 s) { u32 k = s; if (*(const u8*)s == 0) k = (u32)""; return (const char*)k; }
'''
o['G']=['int','const int&','u32','const u32&']; o['Y']=['int','u32']
o['F']+=['(u32)(t - 10) <= 1 || t == 17','t == 17 || (u32)(t - 10) <= 1']
q=['nn1(o->w52)','nn2(o->w52)','nn3(o->w52)','nn4(o->w52)','nn5((u32)o->w52)','nn6((u32)o->w52)','nn7((u32)o->w52)','ne(o->w52)']
o['L']=[]
for pre,a,n in (('','sec()','nmo(ty)'),('s64 t = tb(); const char* n = nmo(ty); ','fl_(ml(us(t)))','n'),('float t = sec(); ','t','nmo(ty)'),('s64 t = tb(); ','fl_(ml(us(t)))','nmo(ty)')):
    for x in q: o['L'].append(pre+'fn_00adea8c("%%09.4f: %%14s op $%%08X, %%-10s %%-39s%%s\\n", %s, w, (int)o->w60, %s, b, %s);'%(a,n,x))
o['T']+=['int ty = tyo(o);','int ty = o->st >= 9 && o->st <= 11 ? 17 : o->ty; const int& ty2 = ty;','u32 ty = 17; if ((u32)(o->st - 9) > 2) ty = o->ty;','const int& ty = o->ty; int k = 17; const int& ty_ = k;']
o['T'].pop()
H+='static inline int tyo(const Op* o) { if (o->st >= 9 && o->st <= 11) return 17; return o->ty; }\n'
o['C']=['if (isf(ty)) {','if (ty == 17 || ty == 10 || ty == 11) {','bool r = isf(ty); if (r) {']
B=qv1.B.replace('if (isf(ty)) {','@C')
def g(c): return re.sub(r'@([A-Zpku])\b',lambda m:c[m[1]],H+B)
if __name__=='__main__':
    ce.err(g({k:v[0] for k,v in o.items()}),'00ad90a8'); rand('00ad90a8',o,g,float(sys.argv[1]),[k for k in o if len(o[k])>1],seed=1)
    
