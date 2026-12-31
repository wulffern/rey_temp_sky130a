

all: typical etc mc summary



TB=tran
VIEW=Sch
#VIEW=Lay
CELL=REY_TEMP
LIB =REY_TEMP_SKY130A
OPT=
THREADS=8
RUN=cicsim run --threads ${THREADS} --replace replace.yaml

include ../../tech/make/sim.make

test:
	${MAKE} typical OPT="Debug"

typical: netlist
	${RUN} --name ${VIEW}_typical ${TB} ${OPT} ${VIEW} Gt Ktt Tt Vt

etc: netlist
	${RUN} --name ${VIEW}_etc ${TB} ${OPT} ${VIEW} Gt "Kss,Kff,Ksf,Kfs,Khh,Kll" "Tt" "Vl,Vh"

#- The bitstream at transistor level, 25 C
sd: netlist
	${RUN} --name ${VIEW}_typical sd ${OPT} ${VIEW} Gt Ktt Tt Vt

mc: netlist
	${RUN} --name ${VIEW}_mc --count 16 ${TB} ${OPT} ${VIEW} Gt "Kttmm" "Tt" "Vt"

summary:
	cicsim summary --output "README.md"


clean:
	-rm -rf output_*
	-rm -rf __pycache__
	-rm *.run
	-rm *.pdf
	-rm *.csv
