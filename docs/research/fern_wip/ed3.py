p='tools/forms.py'; s=open(p).read()
new=r'''def narrow_results(decls, code, calls):
    """[(decls, code, calls)]: a call whose result is only used as (u32)(t) &
    0xff declared to return a u8, held in a u8 (fn_00558b3c: narrowed once,
    for both uses); bool as well."""
    from lift import callee_name
    out = []
    for key, (rtype, types, *more) in calls.items():
        name = callee_name(key, more[0])
        for m in re.finditer(rf'(?m)^ +(t\d+) = (?:\(\w+\*?\)\()?{name}\(', code):
            t = m.group(1)
            n = len(re.findall(rf'\b{t}\b', code))
            for mask, kinds in (('0xff', ('u8', 'bool')), ('0xffff', ('u16',))):
                if n - 2 != len(re.findall(rf'\(\(u32\)\({t}\) & {mask}\)', code)) or n < 3 or code.count(name + '(') != 1:
                    continue
                for kind in kinds:
                    y = re.sub(rf'\(\(u32\)\({t}\) & {mask}\)', f'({t})', code)
                    y = re.sub(rf'(?m)^    (?:int|u32) {t};$', f'    {kind} {t};', y)
                    k = dict(calls)
                    k[key] = (kind, types, *more)
                    out.append((decls, y, k))
    return out[:12]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'narrow_results',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals narrow_results",1); open(p,'w').write(s)
H='#include "wkc2.h"\n'
n=0
def w(k,t): open(f'build/try/h9/{k}.cpp','w').write(H+t+'\n')
G='struct S { char p[288]; %s; char q[12]; u32 o[4]; }; extern S g_00410714_0; extern "C" void fn_004106b4(void*, void*);\n'
A='extern "C" void* fn_00410714(void* a0) { %s }'
for f in ('u8 once','u32 once : 8, z : 24','volatile u8 once'):
  for b in ('u8* k = (u8*)&g_00410714_0 + 288; void* o = (char*)&g_00410714_0 + 304; if (!*k) *k = 1; stub_004106b4(a0, o); return o;',
            'if (!g_00410714_0.once) g_00410714_0.once = 1; stub_004106b4(a0, g_00410714_0.o); return g_00410714_0.o;'):
    w(f'a{n:02d}',G%f+'static int __attribute__((noinline)) stub_004106b4(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }\n'+A%b); n+=1
E='struct G { char p[288]; u8 k; }; struct O { u32 v[4]; }; extern char g_00410714_0[];\n'
w('b0','static int __attribute__((noinline)) stub_004106b4(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }\nstruct O { u32 v[4]; O() {} };\nextern "C" O& fn_00410714(void* a0) { static O o; stub_004106b4(a0, &o); return o; }')
w('b1','static int __attribute__((noinline)) stub_004106b4(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }\nstruct O { u32 v[4]; O() {} };\nstatic O& get() { static O o; return o; }\nextern "C" O& fn_00410714(void* a0) { O& o = get(); stub_004106b4(a0, &o); return o; }')
D='static int __attribute__((noinline)) stub_0004e8d0(void) { int r; __asm__ volatile ("" : "=r"(r) : ); return r; }\n'
S2='struct T { char p[22]; u16 v; char q[20]; %s };\n'
n=0
for f in ('u16 k;','u16 a : 13, k : 3;'):
  for rt in ('void',):
    for b in ('T* t = (T*)stub_0004e8d0(); if (!t) return; if (K) return; t->v = a4;','T* t = (T*)stub_0004e8d0(); if (t) { if (K) return; t->v = a4; }','T* t = (T*)stub_0004e8d0(); if (t && !K) t->v = a4;','T* t = (T*)stub_0004e8d0(); if (t) { switch (K) { case 0: t->v = a4; break; } }','T* t = (T*)stub_0004e8d0(); if (t) { switch (K) { case 0: t->v = a4; break; default: break; } }','T* t = (T*)stub_0004e8d0(); if (t) { if (K == 0) { t->v = a4; } }','T* t = (T*)stub_0004e8d0(); if (!t) return; switch (K) { case 0: t->v = a4; return; case 1: return; }'):
      w(f'f{n:02d}',D+S2%f+f'extern "C" {rt} fn_0004f430(int a0, int a1, int a2, int a3, int a4) {{ {b.replace("K","(t->k & 7)" if "a :" not in f else "t->k")} }}'); n+=1
