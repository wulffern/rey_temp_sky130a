all: tb plot

tb:
	iverilog -g2012 -DANA_TYPE_REAL -s test -o design tb.v ../../design/REY_TEMP_SKY130A/REY_TEMP.v
	vvp -n design

plot:
	python3 tb.py

clean:
	-rm -f design tb.csv
