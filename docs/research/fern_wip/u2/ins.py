import bat,sys
s=open('docs/research/fern_wip/insert_00bd4e7c.cpp').read()
for fl in (None,):
    r,D=bat.score('00bd4e7c',[s],n=1); print(r)
    bat.show('00bd4e7c',D[0],99999)
