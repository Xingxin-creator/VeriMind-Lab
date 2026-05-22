class TestbenchAgent:
    """Testbench Agent：根据需求生成仿真测试代码。"""

    def run(self) -> str:
        return """`timescale 1ns/1ps

module counter_tb;
    reg clk;
    reg rst;
    reg en;
    wire [3:0] count;

    counter dut (
        .clk(clk),
        .rst(rst),
        .en(en),
        .count(count)
    );

    initial begin
        clk = 0;
        forever #5 clk = ~clk;
    end

    initial begin
        $dumpfile("counter.vcd");
        $dumpvars(0, counter_tb);

        rst = 1; en = 0;
        #20;

        rst = 0; en = 1;
        #80;

        en = 0;
        #30;

        en = 1;
        #40;

        $finish;
    end
endmodule
""".strip()
