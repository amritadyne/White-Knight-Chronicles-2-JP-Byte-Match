import nz3; from nz3 import *
F.clear()
OT='struct Mt { u64 x, y, w; }; struct Cd { u32 a, b; }; struct Iv { Cd c; Mt m; }; IVX Iv iv __asm__("lbl_IV");\n'
for own in ('extern',''):
 for ty in ('struct Mt { u64 x, y, w; };','struct Mt { u64 x; u32 y, y2; u64 w; };'):
  for o in ('A at; at.p = 2; at.r = 16; at.n[0] = 0; fn_00ac7a50(at.n, n, 8); *p = iv.m; ','A at; at.p = 2; at.r = 16; at.n[0] = 0; fn_00ac7a50(at.n, n, 8); t->m = iv.m; ','A at; at.p = 2; at.r = 16; at.n[0] = 0; fn_00ac7a50(at.n, n, 8); Mt* p = &t->m; p->x = iv.m.x; p->y = iv.m.y; p->w = iv.m.w; ','A at; at.p = 2; at.r = 16; at.n[0] = 0; fn_00ac7a50(at.n, n, 8); Mt x = iv.m; t->m = x; '):
   if '*p =' in o: o=o.replace('*p =','Mt* p = &t->m; *p =')
   cp='p' if 'Mt* p' in o else '&t->m'
   for cast in ('','(u32)'):
    s=H(own=own).replace('struct Mt { u64 x; u32 y, y2; u64 w; };',ty)
    if cast: s=s.replace('int fn_0105afe8(void*, void*)','int fn_0105afe8(void*, A*)').replace('extern "C" { char*','struct A;\nextern "C" { char*')
    for a in ('00adf308','00adf410'):
     C(a,'P1TPKc',s+'struct A { u32 p, r; char n[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 z1; Mt m; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; %sint r = fn_0105afe8(%s, &at); %s}'%(o,cp,FAIL%cs(0x12091f0)))
 for cd in ('struct Cd { u32 a, b; };','struct Cd { u32 a; void* b; };','struct Cd { u32 a, b; Cd& operator=(const Cd& o) { u32 x = o.a, y = o.b; a = x; b = y; return *this; } };'):
  for k in ('Cd* p = &t->c; *p = iv.c; ','Cd* p = &t->c; Cd x = iv.c; *p = x; ','t->c = iv.c; '):
   for arr in ('char an[8]; an[0] = 0; ','char an[8] = ""; '):
    for a in ('00adf134','00adffac'):
     q='p' if 'Cd* p' in k else '&t->c'; v='x' if 'Cd x' in k else 'iv.c'; l='*p' if q=='p' else 't->c'
     e=FAIL.replace('fn_00adea8c(','{ fn_00adea8c(')%cs(0x1209150)+'%s = %s; } '%(l,v)
     C(a,'P1TPKcP1NP1M',H(own=own).replace('struct Cd { u32 a, b; };',cd)+'struct M { u32 z[4]; Mt m; }; struct N;\nstruct T { u32 z0, mg; const char* nm; N* o; Cd c; };\nvoid f(T* t, const char* n, N* o, M* m) { fn_00ab6c68(t); t->nm = n; t->o = o; fn_00c5f384(t); t->mg = 0x636f6e64; %sfn_00ac7a50(an, n, 8); %sint r = fn_0105b1e8(%s, &m->m, an); %s}'%(arr,k,q,e))
# aded8c: r29 this, r31 r, r30 zero
for b in ('u64 e = 0; if (likely(t->id != 0)) { int r = sc2(t->id, (u32)&e, 44); %st->id = 0; }','if (likely(t->id != 0)) { u64 e = 0; int r = sc2(t->id, (u32)&e, 44); %s} t->id = 0;','u64 e = 0; if (likely(t->id != 0)) { int r = sc2(t->id, (u32)&e, 44); %s} t->id = 0;','if (likely(t->id != 0)) { u64 e = 0; int r = sc2(t->id, (u32)&e, 44); %st->id = 0; }'):
    C('00aded8c','P1T',H()+'struct T { u32 z0, mg; const char* nm; u64 z[2]; u64 id; };\nvoid f(T* t) { %s }'%(b%(FAIL%cs(0x1208ff0))))
# 518 6c0 get prio / id
X2='extern "C" { int fn_0105b008(u64*); }\nextern const int PR[] __asm__("lbl_PR");\nstruct PT { int a[7]; int p[5]; }; extern PT pt __asm__("lbl_PR");\n'
for lp in ('for (int i = 4; i >= 0; i--) if (pt.p[i] == pr) return i; return -1;','int i; for (i = 4; i >= 0; i--) if (pt.p[i] == pr) break; return i;','int i = 4; do { if (pt.p[i] == pr) break; } while (--i >= 0); return i;'):
  for s3 in ('int r = fn_0105b008(&id); if (unlikely(r != 0)) { fn_00adea8c(M1, r, fn_00bcdd90(r)); return -1; } r = sc2(id, (u32)&pr, 48); if (unlikely(r != 0)) { fn_00adea8c(M2, r, fn_00bcdd90(r)); return -1; } ',):
    C('00adf518','v',H()+X2+'int f() { u64 id; int pr; %s%s }'%(s3.replace('M1',cs(0x1209260)).replace('M2',cs(0x1209230)),lp))
for d in ('u64 id = 0;',):
  for rt in ('return (u32)(id ^ (id >> 32));','return (u32)id ^ (u32)(id >> 32);','return (u32)((id >> 32) ^ id);'):
    C('00adf6c0','v',H()+X2+'u32 f() { %s int r = fn_0105b008(&id); if (unlikely(r != 0)) fn_00adea8c(%s, r, fn_00bcdd90(r)); %s }'%(d,cs(0x1209260),rt))
# 780
for ty in ('s64','u64'):
  for rt in ('return s * 1000000000 + n;','return n + s * 1000000000;'):
    C('00ade780','v',z+sc(2)+'%s f() { %s s, n; sc2((u32)&s, (u32)&n, 145); %s }'%(ty,ty,rt))
    C('00ade780','v',z+sc(2)+'%s f() { %s s, n; sc2((u64)&s, (u64)&n, 145); %s }'%(ty,ty,rt))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40)
