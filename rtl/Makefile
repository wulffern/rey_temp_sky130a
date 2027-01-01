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
	python3 librelane/mag.py ${RUN}/final ${NAME} ../design/REY_TEMP_SKY130A

gates:
	${MAKE} -C ../sim/tb_ctrl gates
