python3 $S/lst.py $1 | sed 's/ # [0-9a-f]*//g;s/std r[123][0-9],[0-9]*(r1);//g;s/ld r[123][0-9],[0-9]*(r1);//g;s/addis r[0-9]*,r13,0;//g' | cut -c1-${2:-9000}
