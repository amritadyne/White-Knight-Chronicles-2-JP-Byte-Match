# map the sibling bodies found by sib.py (run in the landing tree)
C=config/symbols.txt; G=src/game
grep -q 'pair_00612ca4.cpp:' $C || sed -i 's#^\(00612ca4\|00678df8\) \(\._ZN1S2inEv\)$#\1 src/game/pair_\1.cpp:\2#' $C
ad() { grep -q "^$1 $2$" $C || echo "$1 $2" >> $C; }
cp_() { sed "s/$3/$4/g" $G/$1 > $G/$2; }
ad 000d8d54 ._ZN10D_000d8d1cC2Ev
ad 00938224 ._ZN10D_00937fc8D1Ev; ad 00938444 ._ZN10D_00937fc8D2Ev
ad 0093acd0 ._ZN10D_0093b63cD2Ev
cp_ pair_0093b63c.cpp pair_0093b4c0.cpp D_0093b63c D_0093b4c0; ad 0093b63c ._ZN10D_0093b4c0D0Ev; ad 0093b4c0 ._ZN10D_0093b4c0D2Ev
cp_ u1_00adf308.cpp u1_00adf410.cpp _00adf308 _00adf410; ad 00adf410 ._Z10f_00adf410P10T_00adf410PKc
cp_ o3_00ae94f0.cpp o3_00ae9888.cpp _00ae94f0 _00ae9888; ad 00ae9888 ._Z10f_00ae9888P10T_00ae9888
ad 00b649bc ._ZN11De_00b64940C2Ev
cp_ pair_004a0a1c.cpp pair_00c23394.cpp 004a0a1c 00c23394; cp_ pair_004a0a1c.cpp pair_00c23520.cpp 004a0a1c 00c23520
ad 00dd75b8 ._ZN11Ms_00dd7400D1Ev
ad 00dde680 ._ZN10T_00dde958D1Ev; cp_ hklock_00dde958.cpp hklock_00ddead0.cpp 00dde958 00ddead0; ad 00ddead0 ._ZN10T_00ddead0D1Ev
ad 00f3a7a8 ._ZN11BG_00f3aec0D1Ev; ad 00f3aa18 ._ZN11BG_00f3aec0D2Ev
