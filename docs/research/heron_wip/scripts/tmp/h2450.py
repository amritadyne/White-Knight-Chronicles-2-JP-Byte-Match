exec(open('/tmp/claude-0/mv.py').read())
import itertools,re
PW='extern "C" { extern const char g_011b3190[], g_011c3e20[], g_011c3e50[]; }\n#define PW(o,r,l) fn_00bc4a20(g_011c3e20, (u64)g_011b3190 + o, (u32)(r), g_011c3e50, l)\n'
if k=='0':
  s=open('build/heron/uk/00105de0.cpp').read(); s=s[s.index('#include "wkc2.h"')+17:]
  s=s.replace('fn_00105de0(','fn_@A(')
  a='if (!(a || b) && (u16)n == 305 && stub_000fa5b0(s)) return;'; assert a in s
  s=s.replace(a,'@@x').replace('if ((a || b','@@z if ((a || b').replace('if (!g_014a6300)','@@y if (!g_014a6300)')
  W('00105de0',s,flags='-O2 -fno-tree-dce',alts=[('@@z',['']),('@@y',['','g:']),('@@x',[a,'if (a || b || (u16)n != 305 || !stub_000fa5b0(s)) goto g; return;','if (a || b) goto g; if ((u16)n != 305) goto g; if (!stub_000fa5b0(s)) goto g; return;','if (!(a || b)) if ((u16)n == 305) if (stub_000fa5b0(s)) return;','if (!(a || b) && (u16)n == 305) { if (stub_000fa5b0(s)) return; }','if (!(a || b) && (u16)n == 305) { if (!stub_000fa5b0(s)) goto g; return; }'])],mx=99)
if k=='1':
  calls=[(1496,'fn_000e8dbc','a','u32, u32, u32'),]
  ms={}
  def C(o,f,args,ty,ret='int'): ms[f]=(ty,ret); return f'((U*)&s->p[{o}])->m{f[3:]}({args})'
  A=lambda o:f'(u32)&s->p[{o}]'
  F=lambda o,t:f'*({t}*)&s->p[{o}]'
  b=f"if ({C(1496,'fn_000e8dbc','a, '+A(1648)+', '+A(1656),'u32, u32, u32')} < 0) return 0; int r; "
  b+=C(1496,'fn_000e74f4',A(1664),'u32','void')+'; '+'int v = '+C(1496,'fn_000e7250',A(1724),'u32')+'; '+C(1496,'fn_000e71ac','','','void')+'; '
  def E(c,l): return f'r = {c}; if (r < 0) {{ PW(56, r, {l}); return 1; }} '
  b+=E(C(128,'fn_000e8bdc',f'a, {F(1648,"u64")}, {F(1656,"u64")}, (void*)fn_000e8994, {A(560)}','u32, u64, u64, void*, u32'),184)
  b+=E(C(560,'fn_000e8310','v >= 0','bool'),191)
  T='u8, u32, u32, void*, u32, void*, u32, u32'
  b+=E(C(560,'fn_000e798c',f'{F(1664,"u8")}, {A(1668)}, {A(1684)}, (void*)fn_000eb5b0, {A(624)}, (void*)fn_000eb164, {A(624)}, {A(1780)}',T),203)
  b+='if ('+F(1756,'u32')+') { '+E(C(560,'fn_000e798c',f'{F(1724,"u8")}, {A(1728)}, {A(1744)}, (void*)fn_000e4b64, {A(1168)}, (void*)fn_000e427c, {A(1168)}, {A(1784)}',T),217)+'} '
  b+=E(C(80,'fn_000e65a4','',''),228)+E(C(1032,'fn_000eaa08',A(1664),'u32'),235)+E(C(1408,'fn_000e4e6c',A(1724),'u32'),242)+E(C(688,'fn_000eb78c',A(1664),'u32'),251)+E(C(1288,'fn_000e57d0',A(1724),'u32'),258)+E(C(624,'fn_000ebfe0',F(1780,'u32'),'u32'),265)
  b+=C(1168,'fn_000e6108',f'{A(1724)}, {F(1784,"u32")}','u32, u32')+'; '+C(0,'fn_000e7014','','','void')+'; return 1;'
  D='extern "C" { void fn_000e8994(); void fn_000eb5b0(); void fn_000eb164(); void fn_000e4b64(); void fn_000e427c(); '+' '.join(f"{r} {f}(u32{', '+t if t else ''});" for f,(t,r) in ms.items())+' }\nstruct U { '
  for f,(t,r) in ms.items():
    ps=[x for x in t.split(', ') if x]; D+=f"{r} m{f[3:]}({', '.join(f'{x} a{i}' for i,x in enumerate(ps))}) {{ {'return ' if r=='int' else ''}{f}((u32)this{''.join(f', a{i}' for i in range(len(ps)))}); }} "
  D+='};\nstruct S { char p[1800]; };\n'
  b=b.replace('(u32)&s->p[1648]','(u32)&@@2')
  pr=re.findall(r'\*\((\w+)\*\)&s->p\[(\d+)\]',b)
  flds=sorted({(int(o),t) for t,o in pr})
  b=re.sub(r'\*\((\w+)\*\)&s->p\[(\d+)\]',r's->k\2',b).replace('&@@2','&s->p[1648]')
  sz={'u8':1,'u32':4,'u64':8}; pos=0; st='struct S { union { char p[1800]; struct { '
  for o,t in flds: st+=f'char q{o}[{o-pos}]; {t} k{o}; ' if o>pos else f'{t} k{o}; '; pos=o+sz[t]
  D=D.replace('struct S { char p[1800]; };',st+'}; }; };')
  W('000e2f44',P0+MO+ER+PW+D+'extern "C" int fn_@A(S* s, u32 a) { '+b+' }',alts=[('int r; ((U*)',['int r; ((U*)'])],flags='-O2',mx=9,show=60)
if k=='2':
  W('000e2284',P0+MO+stub('u64','000e1e74','u32')+stub('u64','000e1e88','u32')+'''extern "C" void fn_000e406c(u32, @@b); struct U { char q[4]; void go(@@b x) { fn_000e406c((u32)this, x); } }; struct S { char p[1408]; U u; char q[388]; bool k1800, k1801; float k1804, k1808, k1812, k1816; u64 a() { return stub_000e1e74((u32)this); } u64 b() { return stub_000e1e88((u32)this); } @@m };
extern "C" void fn_@A(S* s, bool b, float f) { s->k1800 = b; @@h float x = @@x; float y = @@y; @@d if (!b) { s->k1808 = x - s->k1804; if (s->k1812 > d) s->u.go(0); } else { s->k1804 = x; s->u.go(1); if (!s->k1801) { @@i } else { @@e } s->k1801 = 1; } }''',
  alts=[('@@d',['float d = y - f;']),('@@b',['bool','int']),('@@h',['u32 h = (u32)s;']),('@@x',['(float)stub_000e1e74(h) / 90000.0f','s->fa()','(float)s->a() / 90000.0f']),('@@y',['(float)stub_000e1e88(h) / 90000.0f','s->fb()','(float)s->b() / 90000.0f']),('@@m',['float fa() { return (float)a() / 90000.0f; } float fb() { return (float)b() / 90000.0f; }']),('@@i',['s->k1812 = d; s->k1816 = 0;','s->k1816 = 0; s->k1812 = d;']),('@@e',['s->k1816 = d - s->k1812; if (s->k1816 < 0) s->k1816 = 0;','float e = d - s->k1812; s->k1816 = e; if (e < 0) s->k1816 = 0;'])],flags='-O2',mx=99,show=60)
if k=='3':
  W('000e7250',P0+MO+'''struct T4 { u32 a, b, c, d; }; struct A { u8 k0; T4 k4; u32 k20, k24, k28, k32, k36, k40; const char* k44; u32 k48, k52; }; struct S { char p[24]; char h[4]; }; struct I2 { int a; u8 b; }; struct I3 { int a; u8 b; u16 c; };
extern "C" { bool fn_01059628(u32, int); int fn_01059548(u32, int, int); int fn_010595c8(u32, u32, u8*); int fn_01059528(u8, u8, T4*); int fn_010595a8(u32, void*, int); int fn_01059588(u32, u32); extern const char g_011c3f88[], g_011c3f98[], g_011c3fa0[]; }
extern "C" int fn_@A(S* s, A* a) { u32 h = (u32)s->h; if (!fn_01059628(h, 21)) { __builtin_memset(a, 0, 56); return -2; } int r = fn_01059548(h, 21, 0); if (r < 0) return r; u8 v; r = fn_010595c8(h, (u32)a, &v); if (r < 0) return r; T4 t; r = fn_01059528(a->k0, v, &t); if (r < 0) return r; @@t
switch (a->k0) { @@o default: return -2; } a->k36 = (a->k40 + 7999) / a->k40; fn_01059588(h, (u32)&a->k48); return 0; }''',alts=[('@@o',['@@a @@b @@c','@@c @@a @@b','@@c @@b @@a','@@a @@c @@b','@@b @@c @@a','@@b @@a @@c']),('@@a',['case 2: { I2 i; r = fn_010595a8(h, &i, 8); if (r < 0) return r; if (i.a != 1) return -2; a->k20 = 0; a->k32 = i.b; a->k40 = 2048; a->k44 = g_011c3f88; } break;']),('@@b',['case 4: { I2 i; r = fn_010595a8(h, &i, 8); if (r < 0) return r; if (i.a != 1) return -2; a->k20 = 0; a->k32 = i.b; a->k40 = 1536; a->k44 = g_011c3fa0; } break;']),('@@c',['case 3: { I3 i; r = fn_010595a8(h, &i, 8); if (r < 0) return r; if (i.a != 1) return -2; a->k20 = 48000; a->k24 = i.b; @@d a->k32 = i.b; a->k40 = 240; a->k44 = g_011c3f98; } break;']),('@@t',['a->k4 = t;','*(T4*)&a->k4 = t;','a->k4.a = t.a; a->k4.b = t.b; a->k4.c = t.c; a->k4.d = t.d;','a->k4 = *(const T4*)&t;']),('@@d',['switch (i.c) { case 3: a->k28 = 24; break; case 1: a->k28 = 16; break; default: return -2; }','if (i.c == 3) a->k28 = 24; else if (i.c == 1) a->k28 = 16; else return -2;'])],flags='-O2',mx=99,show=70)
