RTL = ../../rtl/REYTEMP_CTRL.sv
MODEL = ../../design/REY_TEMP_SKY130A/REY_TEMP.v
SC = ${PDK_ROOT}/sky130A/libs.ref/sky130_fd_sc_hd/verilog
FLAGS = -g2012 -DANA_TYPE_REAL -s test -o design

all: lint tb check

lint:
	verilator --lint-only -Wall ${RTL}

tb:
	iverilog ${FLAGS} tb.v ${MODEL} ${RTL}
	vvp -n design

#- The same with the gates from LibreLane
gates:
	iverilog ${FLAGS} -DUSE_POWER_PINS -DFUNCTIONAL -DUNIT_DELAY='#0.1' tb.v ${MODEL} \
		../../rtl/REYTEMP_CTRL.pnl.v ${SC}/primitives.v ${SC}/sky130_fd_sc_hd.v
	vvp -n design
	python3 tb.py

check:
	python3 tb.py

clean:
	-rm -f design tb.csv
