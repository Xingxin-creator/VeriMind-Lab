# VeriMind Lab

面向 FPGA / 数字电路学习的多 Agent 自动验证与智能助教平台。

> 目标：把 Verilog / 数字电路实验中的“题目理解 → 代码检查 → Testbench 生成 → 仿真验证 → Bug 定位 → 自动修复 → 学习报告”做成闭环，而不是一次性的 AI 问答。

---

## 项目痛点

数字电路和 FPGA 初学者在完成计数器、状态机、RAM / ROM、FIFO、UART、SPI 等实验时，常见问题包括：

- Verilog 语法错误和编译日志看不懂
- Testbench 不会写，无法验证自己的模块是否正确
- 仿真波形和预期不一致，但不知道从哪里定位
- 阻塞赋值、非阻塞赋值、同步复位、异步复位等概念容易混淆
- 反复手动调试耗时，缺少针对性的学习反馈

VeriMind Lab 希望通过多 Agent 协作，把上述过程自动化。

---

## 多 Agent 工作流

```text
用户输入实验题目 / Verilog 代码 / 报错日志 / 仿真结果
        ↓
需求解析 Agent
        ↓
数字电路知识检索 Agent
        ↓
模块架构设计 Agent
        ↓
Verilog 代码生成 / 修复 Agent
        ↓
Testbench 自动生成 Agent
        ↓
SVA 断言生成 Agent
        ↓
仿真执行 Agent
        ↓
波形 / 日志分析 Agent
        ↓
Bug 定位 Agent
        ↓
自动修复 Agent
        ↓
多模型交叉评审 Agent
        ↓
学习报告生成 Agent
```

当前 MVP 版本已实现：

- 需求解析
- Verilog 代码规则检查
- Testbench 生成
- 仿真日志样例分析
- Bug 定位
- 修复建议
- 学习报告生成
- Streamlit Demo 界面

---

## 为什么需要较高 Token 额度

本项目不是单轮问答，而是多 Agent、多轮验证、长上下文代码分析系统。单次任务可能包含：

- 实验题目
- 用户 Verilog 源码
- Testbench
- 编译日志
- 仿真日志
- 波形文本化结果
- 历史修改记录
- Agent 之间的中间分析结果

单次完整调试预计需要 3 到 8 轮 Agent 协作。后续计划构建 500 到 1000 个数字电路实验样例，覆盖组合逻辑、时序逻辑、状态机、存储器和通信接口等模块，因此需要较高 Token 额度支持。

---

## 快速运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动 Demo

```bash
streamlit run run.py
```

### 3. 示例输入

实验题目：

```text
设计一个 4 位同步计数器，具有 clk、rst、en 输入和 count[3:0] 输出。rst 为 1 时同步清零，en 为 1 时每个时钟周期加 1，en 为 0 时保持不变。
```

Verilog 代码：

```verilog
module counter (
    input clk,
    input rst,
    input en,
    output reg [3:0] count
);
    always @(posedge clk) begin
        if (rst)
            count = 4'b0000;
        else if (en)
            count = count + 1;
    end
endmodule
```

---

## 目录结构

```text
VeriMind-Lab/
├── README.md
├── requirements.txt
├── run.py
├── src/
│   └── agents/
│       ├── requirement_agent.py
│       ├── code_agent.py
│       ├── testbench_agent.py
│       ├── simulation_agent.py
│       ├── debug_agent.py
│       ├── report_agent.py
│       └── workflow.py
├── examples/
│   ├── counter_buggy.v
│   ├── counter_fixed.v
│   ├── counter_tb.v
│   └── simulation_log.txt
└── docs/
    ├── architecture.md
    ├── demo_evidence.md
    └── assets/
        └── agent_workflow.svg
```

---

## 申请材料说明

可用于 Mimo 计划申请的材料包括：

1. GitHub 仓库：展示项目代码、README、示例文件和 Agent 工作流。
2. Demo 截图：展示 Streamlit 页面中的输入区、分析结果、修复建议和学习报告。
3. 工作流图：展示多个 Agent 的职责和协作关系。
4. AI 平台账单截图：请使用自己的真实平台账单或调用记录截图，不要伪造账单。
5. 项目录屏：录制从输入 Verilog 到输出分析报告的完整流程。

---

## Roadmap

- [x] MVP Agent 工作流
- [x] Streamlit Demo 页面
- [x] Counter 示例实验
- [ ] 接入真实大模型 API
- [ ] 接入 Icarus Verilog / Verilator 自动仿真
- [ ] 支持 VCD 波形解析
- [ ] 增加 SVA 断言生成
- [ ] 构建 500+ 数字电路题库
- [ ] 支持用户学习画像和薄弱点分析

---

## License

MIT License
