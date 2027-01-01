`timescale 1 ns / 1 fs

//- Plays the MCU with the state machine: for each temperature, one fa and one fb,
//- short and with LONG. Writes them to tb.csv, and checks the rest itself.
module test;
   parameter real FS = 16e6;

   real      temperature = -40;
   real      offset = 5e-3;
   real      mismatch = 0.04;
   logic     ck = 0, rst_n = 0, auto = 0, start = 0, lng = 0;
   logic     pwrup = 0, sel = 0, chop = 0, swap = 0, sd = 0;
   wire      osc, bs, busy, done, s_pwrup, s_chop, s_swap, s_sd;
   wire [7:0] data, oe;
   logic [23:0] fa, fb;
   supply1   vdd;
   supply0   vss;
   integer   file, errors = 0, toggles = 0, states = 0;
   real      t0;

   always #(0.5e9/FS) ck = ~ck;

   REYTEMP_CTRL ctrl(
`ifdef USE_POWER_PINS
                .VPWR(vdd), .VGND(vss),
`endif
                .clk(ck), .rst_n(rst_n), .auto_i(auto), .start_i(start),
                .long_i(lng), .pwrup_i(pwrup), .chop_i(chop), .swap_i(swap),
                .sd_i(sd), .bs(bs), .pwrup(s_pwrup), .chop(s_chop),
                .swap(s_swap), .sd(s_sd), .busy(busy), .done(done),
                .data(data), .oe(oe));

   REY_TEMP dut(.PWRUP_1V8(s_pwrup), .SEL_REF_1V8(sel), .CHOP_1V8(s_chop),
                .SWAP_1V8(s_swap), .SD_1V8(s_sd), .CK_1V8(ck), .VDD_1V8(1'b1),
                .VSS(1'b0), .OSC_TEMP_1V8(osc), .BS_1V8(bs),
                .temperature(temperature), .offset(offset), .mismatch(mismatch));

   task check(input ok, input [8*48-1:0] what);
      if(ok !== 1'b1) begin
         errors = errors + 1;
         $display("FAIL %0t %0s", $time, what);
      end
   endtask

   //- the pins of the result shall not move during a measurement
   always @(data) if(busy === 1'b1) toggles = toggles + 1;
   always @(s_chop or s_swap) if(busy === 1'b1) states = states + 1;

   task measure(input s, output [23:0] r);
      begin
         sel = s; chop = 0; swap = 0;
         #200 start = 1;
         t0 = $realtime;
         @(posedge done);
         t0 = $realtime - t0;
         #20 check(!s_pwrup, "the sensor is off after a measurement");
         #100 {chop, swap} = 2'b00; #100 r[7:0] = data;
         {chop, swap} = 2'b01; #100 r[15:8] = data;
         {chop, swap} = 2'b10; #100 r[23:16] = data;
         start = 0;
         #400 check(!done && data == 0, "DONE goes low with START");
      end
   endtask

   integer i;
   initial begin
      file = $fopen("tb.csv", "w");
      #300 check(!busy && !done && !s_pwrup, "idle in reset");
      rst_n = 1;
      //- AUTO low: the pins go straight through
      for(i = 0; i < 16; i = i + 1) begin
         {pwrup, chop, swap, sd} = i[3:0];
         #20 check({s_pwrup, s_chop, s_swap, s_sd} == i[3:0], "direct control");
      end
      start = 1;
      #500 check(!busy && oe == 0, "no START and no outputs without AUTO");
      start = 0;
      {pwrup, chop, swap, sd} = 0;
      auto = 1;
      #500 check(!busy && oe == 8'hff, "AUTO turns on the outputs");

      //- AUTO low stops a measurement
      start = 1;
      #5000 check(busy && s_pwrup && s_sd, "START starts");
      auto = 0;
      #500 check(!busy && !done && !s_pwrup, "AUTO low stops");
      start = 0;
      #500 auto = 1;

      //- and so does a reset
      #500 start = 1;
      #5000 check(busy, "START starts again");
      rst_n = 0;
      #10 check(!busy && !s_pwrup, "reset stops");
      start = 0;
      #500 rst_n = 1;
      #500 states = 0;

      while(temperature < 126) begin
         for(i = 0; i < 2; i = i + 1) begin
            lng = i[0];
            measure(1'b0, fa);
            measure(1'b1, fb);
            $fwrite(file, "%f,%0d,%0d,%0d,%f\n", temperature, lng, fa, fb, t0);
         end
         temperature = temperature + 15;
      end
      check(toggles == 0, "the result stands still during a measurement");
      $fclose(file);
      $display("%0d errors, %0d changes of CHOP and SWAP", errors, states);
      $finish;
   end
endmodule
