import ny1; from ny1 import *
import classgen
_o=classgen.Original()
def cs(a): return '"'+_o.read(a,300).split(b'\0')[0].decode('latin1').replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
F.clear()
for r in ('u64','void'):
   ps=['void*','u64','u64','u64','u32','u64','u32','u64','u64','u64','u32']
   call='fn_00ae2e00(a, b, c, d, 0, e, 0, g, h, i, j);'
   C('00ae307c','Pvyyyyyyyj',z+stf(r,'fn_00ae2e00',ps)+'%s f(void* a, u64 b, u64 c, u64 d, u64 e, u64 g, u64 h, u64 i, u32 j) { %s%s }'%(r,'return ' if r=='u64' else '',call))
for ch in ('u32 ch = t->ch; bool a = ch == 3 || ch == 1;','int ch = t->ch; bool a = ch == 3 || ch == 1;','bool a = (int)t->ch == 3 || (int)t->ch == 1;'):
 for m in ('u32 m = t->fmt;',''):
  mm='m' if m else 't->fmt'
  for bb in ('bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28;','bool b = false; if (t->a20 != 0) b = t->a20 < t->a24 * t->a28;','bool b = t->a20 == 0 ? false : t->a20 < t->a24 * t->a28;'):
   for ret in ('return %s == 0x50534152 && a && b && t->a24 >= 30 && t->a32 <= 255;'%mm,'if (%s != 0x50534152 || !a || !b || t->a24 < 30 || t->a32 > 255) return 0; return 1;'%mm):
    C('00ae19a0','P1T',z+T9+'int f(T* t) { %s %s %s %s }'%(ch,m,bb,ret))
for ty in ('int','s64'):
 for a in ('int a = t->w16 == 0;','bool a = !t->w16;','u8 a = t->w16 == 0;','bool a = iz(t);','int a = t->w16 == 0 ? 1 : 0;'):
  for r in ('return a || r == -1;','if (__builtin_expect(a, 0)) return 1; return r == -1;','return __builtin_expect(a, 0) || r == -1;','int q = 1; if (!a) q = r == -1; return q;','int q = 1; if (__builtin_expect(!a, 1)) q = r == -1; return q;'):
    C('00ae1ab4','P1T1UPKv',z+P19.replace('int fn','%s fn'%ty).replace('int r','%s r'%ty)+'struct T { u32 z[4]; int w16; }; struct U { u8 x[4]; };\nstatic inline bool iz(T* t) { return t->w16 == 0; }\nint f(T* t, U u, const void* p) { %s %s r = fn_00ae1970(p); %s }'%(a,ty,r))
M1=cs(0x01209028)
for b in ('if (likely(t->id != 0)) { int r = sc1(t->id, 121); if (__builtin_expect(r != 0, 0)) fn_00adea8c(M, t->nm, r, fn_00bcdd90(r)); } else fn_00adea8c("deleting invalid rwlock \'%s\'\\n", t->nm); fn_00ab6d6c(t);','if (likely(t->id != 0)) { int r = sc1(t->id, 121); if (__builtin_expect(r != 0, 0)) { const char* n = t->nm; fn_00adea8c(M, n, r, fn_00bcdd90(r)); } } else fn_00adea8c("deleting invalid rwlock \'%s\'\\n", t->nm); fn_00ab6d6c(t);'):
    C('00ae04ec','P1T',z+SCL+LG+'struct T { u32 z[2]; const char* nm; u32 id; };\nvoid f(T* t) { %s }'%b.replace('M,',M1+','))
# 022c
RL='''struct RA { u32 proto, shr; u64 key; u32 fl; char nm[8]; };
struct T { u32 z0, mg; const char* nm; u32 a, b, c; };
extern "C" { void fn_00ab6c68(void*); void fn_00c5f35c(void*); }
'''
for na in ('ra.nm[0] = 0; ','ra.nm[0] = 0; '):
 for o in ('ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; ra.nm[0] = 0; ','ra.key = 0; ra.fl = 0; ra.proto = 2; ra.shr = 512; ra.nm[0] = 0; '):
  for z0 in ('t->a = 0; ',''):
   for ct in ('T::T(const char* n) : nm(n), a(0), b(0), c(0) { ','X'):
    body='t->mg = 0x72776c6b; '+z0+'RA ra; '+o+'int r = sc2((u32)&t->a, (u32)&ra, 120); if (__builtin_expect(r != 0, 0)) fn_00adea8c(%s, t->nm, r, fn_00bcdd90(r)); '%cs(0x012090d8)
    if ct=='X': C('00ae022c','P1TPKc',z+sc(2)+LG+RL+'void f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; t->a = 0; t->b = 0; t->c = 0; fn_00c5f35c(t); %s}'%body)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],26); print([(x[0],x[2][-7:-4]) for x in r][:5])
