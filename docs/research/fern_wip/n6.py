from nb import *
R0='int ret = fn_01059368(q, &e, 3); if (ret != 0) fn_00bcddd0("edgezlib_inflate_queue.cpp:425 (0 == ret)", 0); }'
f,s=src('00ae2e00'); print(R0 in s, re.findall(r'int ret = .*',s)[0][:200])
A=re.search(r'int ret = .*\}',s)[0]
def ln(k): return '"edgezlib_inflate_queue.cpp:%d (0 == ret)"'%k
E=[]
for t in ['if (ret == (int)0x80410901) return false; if (ret != 0) fn_00bcddd0(X, 0); return true; }','if (ret == (int)0x80410901) return 0; if (ret != 0) fn_00bcddd0(X, 0); return 1; }']:
  for ty in ['bool f','int f']:
    E.append([(A,'int ret = '+re.search(r'fn_01059368\(q, &e, 3\)|fn_01059368[^;]*',A)[0].replace('3)','0)')+'; '+t.replace('X','"edgezlib_inflate_queue.cpp:500 (0 == ret)"')),('void f',ty)])
N('00ae2b18','00ae2e00',E,fl='-O2',show=1800)
