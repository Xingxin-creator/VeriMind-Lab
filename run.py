import textwrap
import streamlit as st

from src.agents.workflow import VeriMindWorkflow

st.set_page_config(page_title="VeriMind Lab", page_icon="🧠", layout="wide")

st.title("🧠 VeriMind Lab 智能助教平台")
st.caption("面向 FPGA / 数字电路学习的多 Agent 自动验证与智能助教 Demo")

DEFAULT_TASK = """设计一个 4 位同步计数器，具有 clk、rst、en 输入和 count[3:0] 输出。rst 为 1 时同步清零，en 为 1 时每个时钟周期加 1，en 为 0 时保持不变。"""

DEFAULT_CODE = """module counter (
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
"""

with st.sidebar:
    st.header("Agent 配置")
    st.write("当前版本使用本地规则 + 模拟 Agent 输出，方便快速演示。")
    st.checkbox("需求解析 Agent", value=True)
    st.checkbox("代码检查 Agent", value=True)
    st.checkbox("Testbench Agent", value=True)
    st.checkbox("仿真日志 Agent", value=True)
    st.checkbox("Bug 定位 Agent", value=True)
    st.checkbox("学习报告 Agent", value=True)
    st.divider()
    st.info("后续可接入 OpenAI / DeepSeek / 通义 / Claude 等模型 API。")

left, right = st.columns([1, 1])

with left:
    st.subheader("输入区域")
    task = st.text_area("实验题目", value=DEFAULT_TASK, height=140)
    code = st.text_area("Verilog 代码", value=DEFAULT_CODE, height=360)
    run_btn = st.button("开始多 Agent 分析", use_container_width=True, type="primary")

with right:
    st.subheader("分析结果")
    if run_btn:
        workflow = VeriMindWorkflow()
        result = workflow.run(task, code)

        tabs = st.tabs(["需求拆解", "问题分析", "Testbench", "修复代码", "学习报告"])

        with tabs[0]:
            st.markdown(result["requirement"])

        with tabs[1]:
            st.error("发现潜在问题")
            st.markdown(result["debug"])
            st.code(result["simulation_log"], language="text")

        with tabs[2]:
            st.code(result["testbench"], language="verilog")

        with tabs[3]:
            st.code(result["fixed_code"], language="verilog")

        with tabs[4]:
            st.success("学习报告已生成")
            st.markdown(result["report"])
    else:
        st.info("点击左侧按钮开始分析。")
        st.markdown(
            textwrap.dedent(
                """
                Demo 会展示以下流程：

                1. 解析题目中的信号、位宽和时序约束
                2. 检查 Verilog 代码中的常见问题
                3. 自动生成 Testbench
                4. 模拟仿真日志并解释错误
                5. 输出修复后的代码
                6. 生成面向初学者的学习报告
                """
            )
        )
