# upl.py OUT.lst: unmatched functions below 0xbd0000 with a peeled counted search
import sys,struct,re; sys.path.insert(0,'tools'); import lift; from common import *
F=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
L=[a for a,z in F.items() if a not in m and z<6000 and lift.unpeeled(struct.unpack(f'>{z//4}I',o.read(a,z)))]
L.sort(key=lambda a:F[a]); print(len(L),sum(a<0xbd0000 for a in L),sum(F[a]<=256 for a in L)); open(sys.argv[1],'w').write('\n'.join('%08x'%a for a in L if F[a]<1100))
