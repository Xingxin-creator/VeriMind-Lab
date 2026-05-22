class DebugAgent:
    """Bug 定位 Agent：结合代码检查结果和仿真日志生成解释。"""

    def run(self, code_analysis: str) -> str:
        return f"""
### Bug 定位与修复建议

{code_analysis}

### 解释

1. 在 `always @(posedge clk)` 这种时序逻辑中，通常应该使用非阻塞赋值 `<=`，因为它更符合触发器在时钟沿同时更新的硬件行为。
2. 题目要求 `en = 0` 时保持原值，虽然寄存器在未赋值分支下通常会保持，但显式写出 `else count <= count;` 更利于初学者理解，也便于 Agent 和测试工具检查。
3. 后续可以加入 SVA 断言，例如：当 `en = 0` 且 `rst = 0` 时，下一拍 `count` 应保持不变。
""".strip()
