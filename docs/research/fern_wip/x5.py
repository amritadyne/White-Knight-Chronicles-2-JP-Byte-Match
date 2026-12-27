from alt2 import R
for E in ('u32','u64'):
  for B in ('u32','u64'):
    R('00e79290',[('void f(void* x, En* e, u32 b, u32 c, void* d) { if (!(e->m_11 & 32)) fn_00e7b0b0(&e->m_16, e, b, d); }',['void f(void* x, %s e, %s b, u32 c, void* d) { if (!(((En*)e)->m_11 & 32)) fn_00e7b0b0(&((En*)e)->m_16, %s, %s, d); }'%(E,B,x,y) for x in ('e','(u32)e','(En*)e') for y in ('b','(u32)b')]),('En* q, u32 b',['u32 q, u32 b','u64 q, u64 b','En* q, u64 b','u32 q, u64 b'])],sym='._Z1fPv%s%sjS_'%('j' if E=='u32' else 'y','j' if B=='u32' else 'y'))
for a in ('00e53208','00f55438','00f7c858'): pass
R('00df71d0',[('En* l = this;',['En* l; l = this;','En* l = (En*)(u32)this;']),('void f(u32 self) {',['void f(u32 self) { '])])
