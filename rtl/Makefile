# REYTEMP_CTRL from SystemVerilog to layout.
#   make lint test   check the RTL
#   make layout      LibreLane, and copy the results to where they are used
NAME = REYTEMP_CTRL
RUN = librelane/runs/last

all: lint test layout gates

lint test:
	${MAKE} -C ../sim/tb_ctrl $(if $(filter lint,$@),lint,tb check)

layout:
	python3 librelane/pins.py librelane/pins.def
	librelane --pdk sky130A --pdk-root ${PDK_ROOT} --manual-pdk --run-tag last --overwrite librelane/config.yaml
	cp ${RUN}/final/pnl/${NAME}.pnl.v ${NAME}.pnl.v
	perl -pe 's#^(use sky130_\S+ +\S+) *$$#$$1 \$$PDKPATH/libs.ref/sky130_fd_sc_hd/mag#' \
		${RUN}/final/mag/${NAME}.mag > ../design/REY_TEMP_SKY130A/${NAME}.mag

gates:
	${MAKE} -C ../sim/tb_ctrl gates
