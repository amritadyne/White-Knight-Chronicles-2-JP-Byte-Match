import os,re
S=os.environ['S']
def stat(z,vol=False,ring=True):
    n=0; r=[]
    for l in z.split('\n'):
        if 'g_015526d0_;' in l or (ring and 'g_0157f5c8_;' in l):
            l=re.sub(r'extern (struct malloc_params|struct trace_head\*)',r'static \1',l); l=re.sub(r'(struct malloc_params \{[^{}]*\}) ?;? ?extern',r'\1; static',l)
            if ring: l=l.replace('extern u32 g_0157f5cc_','static u32 g_0157f5cc_')
        r.append(l)
    z='\n'.join(r); return z if vol else z.replace('mstate volatile gm','mstate gm')
