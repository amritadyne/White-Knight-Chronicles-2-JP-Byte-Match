# od.sh ADDR SYM [FILE]: op-sequence diff, registers ignored
python3 $S/sbx.py $1 $2 ${3:--} > $S/t2; head -1 $S/t2; python3 $S/sbo.py | cut -c1-420
