set -eo pipefail
cd /OpenROAD-flow-scripts
source ./env.sh
openroad -version > /work/openroad-version.txt
yosys -V > /work/yosys-version.txt
cd flow
make DESIGN_CONFIG=./designs/asap7/ibex/config.mk WORK_HOME=/work FLOW_VARIANT=holdout NUM_CORES=4 SKIP_CTS_REPAIR_TIMING=1 /work/results/asap7/ibex/holdout/4_1_cts.odb
d=/work/results/asap7/ibex/holdout
test -s "$d/4_1_cts.odb"
test -s "$d/4_cts.sdc"
mkdir /work/export
cp "$d/4_1_cts.odb" /work/export/ibex.odb
cp "$d/4_cts.sdc" /work/export/ibex.sdc
openroad -no_init -exit /work/export.tcl | tee /work/export.log
test -s /work/export/ibex.def
test -s /work/export/ibex.v
