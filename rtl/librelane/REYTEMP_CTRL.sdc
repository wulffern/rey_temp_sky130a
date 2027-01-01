# 50 MHz, the most that Tiny Tapeout gives. The pins are slow.
create_clock [get_ports clk] -name clk -period 20
set_clock_uncertainty -setup 0.25 [get_clocks clk]
# The same edge for both flip-flops, so no jitter. The skew is calculated
set_clock_uncertainty -hold 0.1 [get_clocks clk]
set_clock_transition 0.15 [get_clocks clk]
set inputs [all_inputs -no_clocks]
set_input_delay -max 8 -clock clk $inputs
set_input_delay -min 2 -clock clk $inputs
# The sampler gives a new bit after the rising edge, and it is taken on the falling
set_input_delay -max 5 -clock clk [get_ports bs]
set_output_delay 5 -clock clk [all_outputs]
set_driving_cell -lib_cell sky130_fd_sc_hd__inv_2 -pin Y $inputs
set_load 0.05 [all_outputs]
# Two synchronisers
set_false_path -from [get_ports {start_i auto_i rst_n}]
