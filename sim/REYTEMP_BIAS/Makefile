TB=lstb
VIEW=Sch
CELL=REYTEMP_BIAS
LIB =REY_TEMP_SKY130A
OPT=
THREADS=8

all: typical etc noise summary

include ../../tech/make/sim.make

typical: netlist
	cicsim run --threads ${THREADS} --name ${VIEW}_typical ${TB} ${OPT} ${VIEW} "Ma,Mb" Gt Ktt "Tt,Tl,Th" Vt

etc: netlist
	cicsim run --threads ${THREADS} --name ${VIEW}_etc ${TB} ${OPT} ${VIEW} "Ma,Mb" Gt "Kss,Kff" "Tl,Th" "Vl,Vh"

#- Flicker noise per group of transistors, and what is left after averaging
noise:
	cd ../../work && make xsch CELL=REY_TEMP
	python3 noise.py

summary:
	cicsim summary --output "README.md"

clean:
	-rm -rf output_* __pycache__ *.run
