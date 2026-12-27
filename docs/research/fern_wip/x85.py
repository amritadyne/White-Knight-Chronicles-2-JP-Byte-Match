from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00cb6708').read(); 
m=re.search(r'const u32 x = v \+ n; .*?w = x - \(k << 16\);',s).group(0); print(m)
L=[]
for x in ('const u32 x = v + n;','const u32 x = v + (u32)n;','u32 x = v; x += n;','const int n2 = n; const u32 x = v + n2;'):
  for y in ('k = (int)k > n ? n : k;','const int q = n; k = (int)k > q ? q : k;','k = (int)k > n ? (u32)n : k;','k = (int)k <= n ? k : n;','if ((int)k > n) k = (u32)n;','if (n < (int)k) k = n;'):
    L.append(x+' k = (v >> 16) & 0xff; '+y+' w = x - (k << 16);'); L.append('k = (v >> 16) & 0xff; '+x+' '+y+' w = x - (k << 16);')
R('00cb6708',[(m,L),('void Sb::rl(int n) {',['void Sb::rl(int n0) { const int n = n0;','void Sb::rl(int n0) { int n = n0;'])],show=300)
s=open(K%'00ca6bf0').read()
m=re.search(r'while \(l > 0\) (\{.*?o = 0;( b\+\+;)? \})',s); print(m.group(0)[:60])
L=['do '+m.group(1)+' while (l > 0);','for (;;) '+m.group(1)[:-1]+' if (l <= 0) break; }','for (; l > 0; ) '+m.group(1)]
R('00ca6bf0',[(m.group(0),L),('const char* s = ar[b] + o; if (l <= k) { fn_00c86d2c(d, s, l); break; }',['const char* s = ar[b] + o; b++; if (l <= k) { fn_00c86d2c(d, s, l); break; }','const char* s = ar[b++] + o; if (l <= k) { fn_00c86d2c(d, s, l); break; }'])],show=900)
