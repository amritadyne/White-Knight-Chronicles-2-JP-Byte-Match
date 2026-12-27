import bisect
U=[]
for l in open('/home/user/land/config/units.txt'):
    if l[0]=='#': continue
    p=l.split(); U.append((int(p[1],16),int(p[2],16),p[0]))
U.sort(); K=[u[0] for u in U]
def unit(a):
    i=bisect.bisect_right(K,a)-1
    return U[i][2] if i>=0 and a<U[i][1] else '?'
if __name__=='__main__':
    import sys
    for l in open(sys.argv[1]):
        p=l.split()
        if len(p)>3 and int(p[0])<=512: print(p[1],p[2][-6:],p[0],p[3],unit(int(p[1],16)),unit(int(p[2],16)))
