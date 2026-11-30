#!/bin/sh
# Reproduces Theorem 1 (n = 4..7) in exact arithmetic, then the checks.
# Python 3 with NumPy and SymPy. About one minute on 4 cores; the n = 7, k = 4 case dominates.
# Each case writes its files to ex_<tag>/ in the current directory.
set -e
JOBS=${JOBS:-4}
run() {   # n k Dmax nsub [pdepth]
  export PDEPTH=${5:-8}
  python3 exact_enum.py masks $1 $2 $3 $4 > /dev/null
  n=$(python3 exact_enum.py count $1 $2 $3 $4); q=$(( (n + JOBS - 1) / JOBS )); i=0
  while [ $i -lt $JOBS ]; do python3 exact_enum.py jobs $1 $2 $3 $4 $((i*q)) $(((i+1)*q)) & i=$((i+1)); done; wait
  python3 exact_enum.py solve $1 $2 $3 $4 | grep -E "prefix|refinement|RESULT"
}
run 4 2 21/10 16
run 5 2 131/50 16
run 6 2 171/50 16
run 6 3 171/50 16
run 7 2 583/125 16
run 7 3 583/125 24 10
run 7 4 583/125 16 10
python3 check_T9.py
python3 check_exact.py
python3 check_theorem4.py
