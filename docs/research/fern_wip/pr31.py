exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re,itertools
s=rd(0x5231fc); T={'0':s}
i=s.index('{ Quad q = Quad(p);'); j=s.index('return 0;',i); h0=s[:s.index('extern "C" {\nint fn_005231fc')]; 
H={'n':'','A':'static inline void put(Obj* o, int i, const Quad& q) { o->q[i] = q; }\n','B':'static inline void put(Obj* o, int i, Quad q) { o->q[i] = q; }\n','C':'static inline void put(Obj* o, int i, const float* p) { o->q[i] = Quad(p); }\n','D':'static inline void put(Obj* o, int i, const float* p) { Quad q = Quad(p); o->q[i] = q; }\n','E':'static inline void put(Obj* o, int i, const float* p) { Quad* d = &o->q[i]; *d = Quad(p); }\n'}
I=['261 + k * 2','262 + k * 2','281 + k * 2','282 + k * 2']; P='pcpc'
for h,k in itertools.product('ABCDE',(0,1)):
    a='p' if h in 'CDE' else None
    st=' '.join(f'put(o, {x}, '+(f'{p}' if a else f'Quad({p})')+');' for x,p in zip(I,P))
    if k: st='int m = k * 2; '+st.replace('k * 2','m')
    T[h+str(k)]=h0+H[h]+s[len(h0):i]+st+' '+s[j:]
for bits in itertools.product((0,1),repeat=4):
  for f in ('o->q[@]','*(Quad*)((char*)o + 4 + (@) * 16)','*(&o->q[@])','*(o->q + @)'):
    st=' '.join(('{ Quad q = Quad(%s); %s = q; }' if b else '%s; %s')%((p,f.replace('@',x)) if b else ('',f.replace('@',x)+f' = Quad({p});')) for b,x,p in zip(bits,I,P)).replace('; o->',' o->').replace('; *',' *') 
    st=' '.join((('{ Quad q = Quad(%s); %s = q; }'%(p,f.replace('@',x))) if b else f.replace('@',x)+f' = Quad({p});') for b,x,p in zip(bits,I,P))
    T[str(bits)+f]=s[:i]+st+' '+s[j:]
fam.sv(0x5231fc,T,4)
