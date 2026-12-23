exec(open(__import__('os').environ['S']+'/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x1ee538); fam.sv(0x1ee538,{'0':s,'def':s.replace('extern G2_ G2;','G2_ G2;'),'st':s.replace('extern G2_ G2;','static G2_ G2;')},2)
s=rd(0x465274)
al(0x465274,'if (i + 1 <= n) c.v[i]',['if (n >= i + 1) c.v[i]','int j = i + 1; if (j <= n) c.v[j - 1]','if (i < n) c.v[i]','c.v[i]'])
al(0x465274,'for (int i = 0; i < n; i++) { if (i + 1 <= n)',['for (int i = 0; i < n; ++i) { if (n >= i + 1)','for (int i = 0; n > i; i++) { if (i + 1 <= n)'])
s=rd(0x465274); fam.sv(0x465274,{str(n):s.replace('extern M_',''.join(f'extern int zq{i};\n' for i in range(n))+'extern M_',1) for n in range(60)},1)
