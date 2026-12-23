from hdr import *
E_='static inline float x(vf4 v) { return vec_extract(v, 0); }\n'
Z='VF4(0.0f)'
q=lambda i: f'vec_all_eq(vec_splat(v, {i}), {Z})'
g='static inline bool eq(vf4 a, vf4 b) { return vec_all_eq(a, b); }\n'
g2='static inline int eq(vf4 a, vf4 b) { return vec_all_eq(a, b); }\n'
L=[f'bool fn_0097fa44(vf4 v) {{ return {q(0)} && {q(1)} && {q(2)} && {q(3)}; }}',
f'bool fn_0097fa44(vf4 v) {{ if ({q(0)} && {q(1)} && {q(2)} && {q(3)}) return true; return false; }}',
f'int fn_0097fa44(vf4 v) {{ return {q(0)} && {q(1)} && {q(2)} && {q(3)}; }}',
f'bool fn_0097fa44(vf4 v) {{ if (!({q(0)})) return false; if (!({q(1)})) return false; if (!({q(2)})) return false; if (!({q(3)})) return false; return true; }}',
f'int fn_0097fa44(vf4 v) {{ bool r = {q(0)} && {q(1)} && {q(2)} && {q(3)}; return r; }}']
e=lambda i:f'eq(vec_splat(v, {i}), {Z})'
for gg in (g,g2):
  for ty in ('bool','int'):
    L.append(gg+f'{ty} fn_0097fa44(vf4 v) {{ return {e(0)} && {e(1)} && {e(2)} && {e(3)}; }}')
    L.append(gg+f'{ty} fn_0097fa44(vf4 v) {{ bool r = {e(0)} && {e(1)} && {e(2)} && {e(3)}; return r; }}')
for i,b in enumerate(L): print(i,end=' ');run({'':[]},{0x97fa44:b})
s='struct T { vf4 a[8]; vf4 p[%d]; };\n'
M=['struct A { char p[15216]; vm_vec4 v; };\nstatic inline void z(vm_vec4& v) { v = vm_vec4(VF4(0.0f)); }\nvoid fn_006accb4(A* a) { z(a->v); }',
'struct A { char p[15216]; vm_vec4 v; };\nstatic inline void z(vf4* v) { *v = VF4(0.0f); }\nvoid fn_006accb4(A* a) { z(&a->v.m); }',
'struct B { vf4 a[4]; }; struct A { char p[15216]; B v; };\nvoid fn_006accb4(A* a) { a->v.a[0] = VF4(0.0f); }',
'void* fn_006accb4(char* a) { *(vf4*)(a + 15216) = VF4(0.0f); return a + 15216; }','struct A { char p[15216]; vm_vec4 v; };\nvm_vec4& fn_006accb4(A* a) { a->v = vm_vec4(VF4(0.0f)); return a->v; }']
for i,b in enumerate(M): print(i,end=' ');run({'':[]},{0x6accb4:b})
