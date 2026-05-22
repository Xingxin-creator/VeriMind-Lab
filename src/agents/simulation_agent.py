class SimulationAgent:
    """仿真 Agent：MVP 中输出模拟日志；后续可替换为调用 iverilog / verilator。"""

    def run(self) -> str:
        return """$ iverilog -o simv counter_tb.v counter.v
$ vvp simv

Simulation Time: 0 to 170 ns

Check reset behavior: PASS
Check enable counting: PASS
Check hold when en = 0: WARNING - source code lacks explicit hold branch
Check assignment style: WARNING - blocking assignment used in sequential logic

Simulation finished.""".strip()
