import re; from clm import *
s=open(S+'/bs/00b6bb54.cpp').read()
ini='f12 = 0; f8 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f4 = 0; f24 = 0;'
for t in ('u32 f0;','N* f0;'):
  b,z=climb('00b6bb54',s.replace('u8 f0;',t).replace(ini,'@@'),[x+';' for x in ini.split('; ') if x] if 0 else ['f%d = 0;'%k for k in (12,8,0,16,20,28,4,24)],8)
  if b==0: open(S+'/gm/u2_00b6bb54.cpp','w').write(z); break
