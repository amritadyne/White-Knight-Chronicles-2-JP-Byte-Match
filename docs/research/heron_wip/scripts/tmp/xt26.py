import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00546cec.cpp').read(); m=re.search(r'for \((\w+) i = 0; i < 32; i\+\+\) \{ (.*?) \} dr\(&r, 256',s); print(ns(s),m.group(2))
B=['(u32)&d.e[i]','(u32)&d.e[i].c[0]','(u32)(d.e + i)','(char*)&d.e[i]','(char*)(d.e + i)','(char*)&d + i * 8','(int)&d.e[i]','&d.e[i].c[0]','((char*)d.e + i * 8)']
Z=['(u32)&d','(char*)&d','(int)&d','&d.e[0].c[0]','(u32)d.e','(char*)d.e']
C=['{b} - {z}']; R=[]
S=['({b} - {z}) + 7','{b} + 7 - {z}','7 + {b} - {z}','({b} + 7) - {z}','{b} - {z} + 7','- {z} + {b} + 7','{b} - ({z} - 7)']
S2=['&d.e[i].c[7] - (char*)&d','(u32)&d.e[i].c[7] - (u32)&d','&d.e[i].c[7] - &d.e[0].c[0]','((char*)&d.e[i + 1] - (char*)&d) - 1','(u32)&d.e[i + 1] - (u32)&d - 1','(u32)&d.e[i + 1] - 1 - (u32)&d']
for ty in ('u32','int','s64'):
 for b in B:
  for z in Z:
   if ('char' in b or b[0]=='&')!=('char' in z or z[0]=='&'): continue
   for q in ([x.format(b=b,z=z) for x in S if not (x[0]=='-' and 'char' in z)]+(S2 if z in ('(u32)&d','(char*)&d') else [])):
    t=s[:m.start()]+f'for ({ty} i = 0; i < 32; i++) {{ dr(&r, {b} - {z}, 1, 1, 7, &a); dr(&r, {q}, 1, 0, 1, &a); }} dr(&r, 256'+s[m.end():]
    R.append((ns(t),b,z,q,ty,t))
R.sort(key=lambda r:r[0]); print([r[:-1] for r in R[:6]]); open('/tmp/claude-0/s/546.cpp','w').write(R[0][-1])
