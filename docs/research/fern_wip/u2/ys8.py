import os
S0=os.environ['S']; s=open(S0+'/u2/ys7.py').read()
s=s.replace('extern Gg g_0153d208_; ','').replace("void* fn_00ab6da8(u32, u32, u32); }\\n'","void* fn_00ab6da8(u32, u32, u32); }\\nextern \"C\" { Gg g_0153d208_ = {0}; }\\n'")
i=s.index("AL='struct Al"); s=s[:i]
s=s.replace("Md* m_40; };","Md* m_40; int zz; };")
exec(s)
