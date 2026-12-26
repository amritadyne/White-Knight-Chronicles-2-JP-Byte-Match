import bat,of1
base=[x[1] for x in of1.F['00ad7ef0']]; r,D=bat.score('00ad7ef0',base); L=[base[i] for i in range(len(r)) if r[i]==0]; print(len(L)); bat.verify('00ad7ef0','P1TP1Xyc',L[:3])
r,D=bat.score('00ad7ef0',L); print(r); open('build/try/z7.cpp','w').write(L[0])
