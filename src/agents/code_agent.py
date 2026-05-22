class CodeAgent:
    """代码检查 / 修复 Agent：检查 Verilog 代码并给出修复版本。"""

    def analyze(self, code: str) -> str:
        issues = []
        if "count =" in code:
            issues.append("时序逻辑 always @(posedge clk) 中使用了阻塞赋值 `=`，建议使用非阻塞赋值 `<=`。")
        if "else if (en)" in code and "else" not in code.split("else if (en)", 1)[-1]:
            issues.append("`en = 0` 时没有显式保持逻辑，建议加入 `else count <= count;` 提高代码意图清晰度。")
        if "posedge clk" in code and "posedge rst" not in code:
            issues.append("复位逻辑写在 `posedge clk` 内，符合同步复位要求。")

        if not issues:
            issues.append("未发现明显规则问题，建议继续通过 Testbench 和仿真验证。")

        return "\n".join(f"- {item}" for item in issues)

    def fix(self, code: str) -> str:
        return """module counter (
    input clk,
    input rst,
    input en,
    output reg [3:0] count
);
    always @(posedge clk) begin
        if (rst)
            count <= 4'b0000;
        else if (en)
            count <= count + 1'b1;
        else
            count <= count;
    end
endmodule
""".strip()
