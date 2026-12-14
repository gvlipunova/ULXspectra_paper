#!/bin/sh
# Step 1 for all fits of manifest.json: corners_chi2_v1p07.py per fit, P in parallel, one thread each (each < 2 min;
# the CPU governor, cpu_governor.py SHORT_S=120, watches them). cwd: a ULXspectra tree at bc0e790.
#   sh run_all_v1p07.sh MANIFEST.json REPLOT_DIR [P]
MAN=$1; OUT=$2; P=${3:-4}; S=$(dirname $(readlink -f $0))
mkdir -p $OUT
python3 -c "import json,sys; [print(e['run']) for e in json.load(open(sys.argv[1]))]" $MAN |
  OMP_NUM_THREADS=1 xargs -P $P -I{} sh -c "/usr/bin/time -f '{} cpu %U+%S s wall %e s exit %x' python3 $S/corners_chi2_v1p07.py $MAN {} $OUT/{} > $OUT/{}.out 2>&1; tail -1 $OUT/{}.out" > $OUT/progress.txt 2>&1
echo done $(date +%H:%M:%S) >> $OUT/progress.txt
