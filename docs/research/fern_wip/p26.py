# D with real dynamic_casts, written to bodies.json; H2 header
import re,sys
exec(open('/tmp/claude-0/s/551377546439/scratchpad/p25.py').read().split("\nif __name__")[0])
H2=open(S+'cc_head2.txt').read()
def dyn(b):
    b=re.sub(r'as_effect\(named_object\* o\) \{[^}]*\}','as_effect(named_object* o) { return dynamic_cast<effect*>((any_object*)o); }',b)
    b=re.sub(r'static inline void\* as_actor\(named_object\* o\) \{[^}]*\}','static inline void* as_actor(named_object* o) { return dynamic_cast<actor*>((any_object*)o); }',b)
    b=b.replace('fn_00bc3e60(o, &g_type_a, &g_type_b, 0)','dynamic_cast<effect*>((any_object*)o)').replace('fn_00bc3e60(o, &g_type_a, &g_type_c, 0)','dynamic_cast<actor*>((any_object*)o)')
    b=re.sub(r'struct eff \{ char pad_0\[(\d+)\]',lambda m:'struct eff : any_object { char pad_0[%d]'%(int(m[1])-4),b).replace('(eff*)as_effect(o)','dynamic_cast<eff*>((any_object*)o)')
    return b
def typed(b):
    ds=set()
    def r(m):
        ds.add((m[1],m[2])); return f'{m[1]}_{m[2][-4:]}('
    b=re.sub(r'\((\w+)\*\)fn_(0051387c|0016820c)\(',r,b)
    i=b.rfind('extern "C" int F(')
    if i<0 or not ds: return b
    pr={'0051387c':'void*','0016820c':'world*, u32','00525adc':'void*, u32'}
    return b[:i]+'extern "C" {\n'+''.join(f'{x}* {x}_{f[-4:]}({pr[f]}) asm(".fn_{f}");\n' for x,f in sorted(ds))+'}\n'+b[i:]
import os
U={a:[y for b in l for y in dict.fromkeys((typed(dyn(b)),dyn(b)))] for a,l in D.items() if not os.path.exists(S+f'ok/{a}.cpp')}
def wr2(A):
  for a in A:
    for i,b in enumerate(U[a]): open(f'build/try/ca/{a}_{i}.cpp','w').write(H2+('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b.replace(' F(',f' fn_{a}(')+'\n')
  json.dump(U,open(S+'bodies.json','w'))
if __name__=='__main__': wr2(U); print(' '.join(U))
