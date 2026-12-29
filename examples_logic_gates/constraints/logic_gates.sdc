# Combinational block using a virtual clock.
# Time units follow the selected Liberty library.

create_clock -name virtual_clk -period 10.0

set_input_delay -clock virtual_clk -max 1.0 [all_inputs]
set_input_delay -clock virtual_clk -min 0.0 [all_inputs]

set_output_delay -clock virtual_clk -max 1.0 [all_outputs]
set_output_delay -clock virtual_clk -min 0.0 [all_outputs]

set_input_transition 0.05 [all_inputs]
set_load 0.01 [all_outputs]
