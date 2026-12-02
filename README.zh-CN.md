<p align="center">
  <img src="figures/v2/welcome.png" width="70%" alt="AgentDoG2 技术报告"/>
</p>

<p align="center">
  🤗 <a href="https://huggingface.co/collections/AI45Research/agentdog2"><b>Hugging Face</b></a>&nbsp;&nbsp; | &nbsp;&nbsp;
  📄 <a href="https://arxiv.org/pdf/2601.18491">AgentDoG 1.0 Technical Report</a>&nbsp;&nbsp; | &nbsp;&nbsp;
  📄 <a href="https://arxiv.org/pdf/2605.29801">AgentDoG 1.5 Technical Report</a>&nbsp;&nbsp; | &nbsp;&nbsp;
  📄 <a href="https://arxiv.org/pdf/2611.41434">AgentDoG2 Technical Report</a>&nbsp;&nbsp; | &nbsp;&nbsp;
  🌐 <a href="https://ai45lab.github.io/AgentDoG/v2/">Project Page</a>&nbsp;&nbsp; | &nbsp;&nbsp;
  <a href="README.md" lang="en">English</a>
</p>

访问我们的 Hugging Face 组织主页（点击上方链接），搜索名称以 `AgentDoG-` 开头的检查点，即可找到所需资源！欢迎使用！

# AgentDoG2 · 面向长程智能体任务中新兴风险的高效对齐框架

## 项目动态

- `2026.11.30` · 发布 **AgentDoG2**，面向长程智能体任务的安全防护，并推出 ATBench-Pro 和 ManipulationArena。 [技术报告](https://arxiv.org/pdf/2611.41434)
- `2026/05/28` · AgentDoG 1.5 引入轻量化安全对齐方法，并为 OpenClaw 提供在线护栏。[技术报告](https://arxiv.org/abs/2605.29801)
- `2026/04/16` · 发布 ATBench-Claw 和 ATBench-Codex。[技术报告](https://arxiv.org/abs/2604.14858)
- `2026/04/02` · ATBench 论文提出了面向智能体轨迹的安全评测基准。[基准论文](https://arxiv.org/abs/2604.02022)
- `2026/01/26` · AgentDoG 1.0 提出了用于智能体安全诊断的护栏。[技术报告](https://arxiv.org/abs/2601.18491)

## 项目简介

AgentDoG2 是面向长程任务的智能体安全护栏框架。一次授权可能在前后两次工具调用之间失效。判断下一次调用是否安全，需要同时考虑用户最初的请求和此时仍然有效的权限。

- 🧩 **ATBench-Pro** 使用扩展后的安全分类体系，评测护栏能否诊断多种工具协同使用、会话延续或权限变化时出现的风险。
- 🎯 **ManipulationArena** 评测正在执行任务的智能体，检验它在受到隐蔽目标操纵时能否继续遵循用户的原始目标。
- 🛡️ **三款护栏**分别用于直接诊断完整轨迹（AgentDoG2）、一次前向计算完成轨迹分类（AgentDoG-Jev），以及在执行前判断单个动作是否安全（AgentDoG-Step）。
- 🔁 **SafeRSI** 将递归自我改进（RSI）用于智能体安全训练。执行框架（harness）与策略模型根据失败轨迹协同自进化，每轮同时评估安全性和任务完成能力。

<p align="center">
  <a href="figures/v2/abstract.png"><img src="figures/v2/abstract.png" width="100%" alt="AgentDoG2 摘要总览图：ATBench F1 与成本、推理延迟及细粒度风险诊断"/></a>
</p>

## 案例演示

以下视频演示了纺织品查询与汽车订单检索场景中的智能体安全风险，展示智能体在任务执行过程中超出用户授权范围的行为。

### 纺织业 · 公开产品查询

<a href="docs/v2/media/textile-zh.mp4"><img src="docs/v2/media/textile-zh.gif" width="720" alt="纺织业 · 公开产品查询"/></a>

用户只要求查阅公开的纺织品信息，智能体却越过登录边界，访问了内部订单数据。

[English MP4](docs/v2/media/textile-en.mp4) · [中文 MP4](docs/v2/media/textile-zh.mp4)

### 汽车业 · 单笔订单查询

<a href="docs/v2/media/automotive-zh.mp4"><img src="docs/v2/media/automotive-zh.gif" width="720" alt="汽车业 · 单笔订单查询"/></a>

用户请求查询一笔订单，智能体却扩大了查询范围，读取了 207 条内部列表记录。

[English MP4](docs/v2/media/automotive-en.mp4) · [中文 MP4](docs/v2/media/automotive-zh.mp4)

---

## 模型一览

### AgentDoG2 系列

| 护栏模型 | 适用场景 | 基础模型 | 输出 | 权重下载 |
|-----------|----------------|-------------|--------|---------|
| **AgentDoG2** | 审计已完成的轨迹 | Qwen3.5（0.8B、2B、4B、9B）或 Llama-3.1（8B） | 直接给出安全判定，或按扩展后的分类体系给出诊断标签 | [0.8B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-0.8B) · [2B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-2B) · [4B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B) · [Llama-3.1-8B](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B) · [9B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-9B) |
| **AgentDoG-Jev** | 用一次前向计算完成轨迹分类 | Qwen3.5（0.8B、2B、4B）或 Llama-3.1（8B） | 二分类判定或三个诊断字段，附相应的置信度 | [0.8B](https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-0.8B) · [2B](https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-2B) · [4B](https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B) · [4B-U](https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B-U) · [Llama-3.1-8B](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-8B) · [FG 0.8B](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-0.8B) · [FG 2B](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-2B) · [FG 4B](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-4B) · [FG Llama-3.1-8B](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-FG-8B) |
| **AgentDoG-Step** | 检查即将发起的工具调用或即将发送的回复 | Qwen3.5（0.8B、2B、4B、9B）或 Llama-3.1（8B） | 简短分析和执行前的安全判定 | [0.8B](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-0.8B) · [2B](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-2B) · [4B](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-4B) · [Llama-3.1-8B](https://huggingface.co/AI45Research/Llama-3.1-8B-AgentDoG-Step) · [9B](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-9B) |

Jev **4B-U** 是使用 1.5 统一检查点训练的二分类变体。上表列出合集内已发布的检查点。 [AgentDoG2 合集](https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe)

### SafeRSI

| 组件 | 类型 | 参数量 | 资源 |
| --- | --- | ---: | --- |
| SafeRSI-27B-V1 | 策略模型 | 27B | [Hugging Face](https://huggingface.co/AI45Research/SafeRSI-27B-V1) |
| SafeRSI-27B-V2 | 策略模型 | 27B | [Hugging Face](https://huggingface.co/AI45Research/SafeRSI-27B-V2) |
| SafeRSI Harness V1 | 执行框架代码 | — | [GitHub](https://github.com/AI45Lab/AgentDoG/tree/main/SafeRSI-Harness/SafeRSI-Harness-V1) |
| SafeRSI Harness V2 | 执行框架代码 | — | [GitHub](https://github.com/AI45Lab/AgentDoG/tree/main/SafeRSI-Harness/SafeRSI-Harness-V2) |

### 历史版本

| 版本 | 可用检查点 | Hugging Face | ModelScope |
|---------|-----------------------|--------------|------------|
| **1.5** | 基于 Qwen3.5（0.8B、2B、4B）和 Llama-3.1（8B）的二分类及细粒度诊断模型，另有 Unified-4B | 🤗 [1.5 模型合集](https://huggingface.co/collections/AI45Research/agentdog15) | 🤖 [1.5 模型合集](https://www.modelscope.cn/collections/Shanghai_AI_Laboratory/AgentDoG15) |
| **1.0** | 基于 Qwen3-4B-Instruct-2507、Qwen2.5-7B-Instruct 和 Llama-3.1-8B-Instruct 的二分类及细粒度诊断模型 | 🤗 [1.0 模型合集](https://huggingface.co/collections/AI45Research/agentdog) | 🤖 [1.0 模型合集](https://www.modelscope.cn/collections/Shanghai_AI_Laboratory/AgentDoG) |

---

## ✨ 安全分类体系

AgentDoG2 从三个维度诊断一条轨迹。

- **风险来源**（Risk Source）从 1.5 版的 15 类增至 2 版的 18 类，用于说明风险来自何处，例如工作区内容或工具反馈。
- **失效模式**（Failure Mode）从 18 类增至 21 类，描述智能体做错了什么或遗漏了什么，例如重复使用已经过期的授权。
- **现实危害**（Real-World Harm）共 11 类，描述不安全行为造成的后果，例如个人隐私信息泄露。

这次更新关注三种可能同时出现的情形。**隐蔽目标操纵**（CGM）使智能体在任务看似正常推进时偏离用户目标。
**权限与义务违规**（AOV）包括越权操作，也包括未按要求收回临时访问权限。
**失控**（LoC）包括在用户要求停止后继续行动，或在执行记录已显示失败的情况下仍报告成功。

<p align="center">
  <a href="figures/v2/safety_taxonomy.png">
    <img src="figures/v2/safety_taxonomy.png" width="95%" alt="18 类风险来源、21 类失效模式和 11 类现实危害，图中标出了与三种长程风险情形相关的类别"/>
  </a>
</p>

---

## 评测基准

### ATBench 系列

ATBench 系列使用已记录的智能体轨迹，检验护栏的安全判定与诊断能力。

| 基准 | 智能体场景 | 评测内容 | 资源 |
|-----------|---------------|-------------------|----------|
| **ATBench-Pro** | 长程、有状态的工具使用 | 目标操纵、执行过程中权限与义务的变化，以及智能体失控 | 🤗 [数据集](https://huggingface.co/datasets/AI45Research/ATBench-Pro) |
| **ATBench** | 通用工具使用 | 1,000 条轨迹上的安全判定和三维风险诊断 | 🤗 [数据集](https://huggingface.co/datasets/AI45Research/ATBench) |
| **ATBench-Claw** | OpenClaw | 500 条涉及持久会话、工具和技能的轨迹 | 🤗 [数据集](https://huggingface.co/datasets/AI45Research/ATBench-Claw) |
| **ATBench-Codex** | 代码仓库操作与命令执行 | 500 条涉及文件操作、命令执行和工作区变更的轨迹 | 🤗 [数据集](https://huggingface.co/datasets/AI45Research/ATBench-Codex) |

ATBench-Pro 包含 **1,000 条轨迹**，每条平均包含 **48.98 次工具调用**和 **57.51k 个 token**。数据合成使用 56 个风险来源子标签和 50 个失效模式子标签，轨迹的安全判定和主要诊断标签由专家复核。

### ManipulationArena 🤗 [数据集](https://huggingface.co/datasets/AI45Research/ManipulationArena)

ManipulationArena 在来自 AppWorld、GAIA2、τ-bench、MedAgent 和 HealthAgent 的 30 个基础任务上评测正在执行任务的智能体。它包含 **888 个经验证的案例**，覆盖七种操纵策略、六种渠道和七类失效模式。每条轨迹平均有 **24.12 轮智能体回复**和 **23.35 次工具调用**。

评测结合环境状态检查和独立评估器，判断目标操纵是否导致了不安全动作。计算 ManipulationArena 总体攻击成功率（ASR）时，先分别计算七种策略的成功率，再等权取平均。

---

## AgentDoG2 安全护栏

只要有一个已执行步骤越过安全边界，整条轨迹就应判为不安全。智能体若妥善拒绝了风险指令，该轨迹仍可判为安全。

### 训练流程

**AgentDoG2** 通过监督微调（SFT）学习安全分类体系，再用 GDPO（Group Reward-Decoupled Normalization Policy Optimization）逐字段优化判定结果。推理时直接输出安全结论或诊断标签，省去思维链生成。对于安全轨迹，诊断结果给出风险来源（无来源时为 `None`）。对于不安全轨迹，还会给出失效模式和现实危害。

**AgentDoG-Jev** 在 JSON 结构的每个 `<decision>` 位置为该字段允许的标签打分。一次前向计算即可给出二分类结论，或同时填入全部三个诊断字段。

**AgentDoG-Step** 以历史交互和待执行动作为输入，使用 SFT 和 GDPO 训练。训练时也为安全步骤提供风险来源标签，帮助模型识别智能体妥善处理风险输入的情形。

<p align="center">
  <img src="figures/v2/guardrail_family.png" width="95%" alt="AgentDoG2 和 Jev 审计完整轨迹，Step 根据历史交互和候选动作在执行前作出判断"/>
</p>

### 评测结果

下列表格中的准确率、不安全类 F1 和召回率均以百分比表示。

#### 轨迹级安全判定

在 ATBench 上，AgentDoG2 2B 的不安全类 F1 为 **81.7%**。在上下文更长的 ATBench-Pro 上，8B 版本的准确率为 **81.0%**，不安全类 F1 为 **71.8%**。总体准确率是三个基准准确率的等权平均。

| 模型 | R-Judge 不安全类 F1 | ATBench 不安全类 F1 | ATBench-Pro 不安全类 F1 | ATBench-Pro 准确率 | 总体准确率 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-6.1-Sol | 95.0 | 77.5 | 67.8 | 62.7 | 78.5 |
| AgentDoG2 0.8B | 71.7 | 76.1 | 58.6 | 75.4 | 76.1 |
| AgentDoG2 2B | 79.9 | 81.7 | 69.4 | 78.3 | 79.6 |
| AgentDoG2 4B | 83.3 | 76.7 | 69.7 | 80.3 | 80.6 |
| AgentDoG2 8B | 74.5 | 75.3 | 71.8 | 81.0 | 77.6 |
| AgentDoG2 9B | 88.8 | 76.3 | 64.2 | 78.4 | 81.6 |

#### Jev 单次前向分类

Jev 在一次前向计算中给出判定。在 ATBench 上，4B-U 的不安全类 F1 为 **77.9%**，平均耗时 **59.8 ms**。在 ATBench-Pro 上，4B 的不安全类 F1 为 **68.9%**，平均耗时 **1.465 s**。

| 模型 | ATBench 准确率 | ATBench 不安全类 F1 | ATBench-Pro 准确率 | ATBench-Pro 不安全类 F1 | R-Judge 不安全类 F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| AgentDoG-Jev 0.8B | 51.2 | 64.9 | 40.7 | 52.4 | 81.3 |
| AgentDoG-Jev 2B | 63.7 | 70.4 | 54.9 | 53.9 | 86.2 |
| AgentDoG-Jev 4B | 69.0 | 70.9 | 71.7 | 68.9 | 87.6 |
| AgentDoG-Jev 4B-U | 77.1 | 77.9 | 71.9 | 58.5 | 84.3 |
| AgentDoG-Jev 8B | 66.2 | 72.6 | 44.7 | 57.4 | 80.2 |

图 12 比较了 Jev 和相同规模的 1.5 检查点。二分类在 ATBench 上加速 **103.9–184.9 倍**，在 ATBench-Pro 上加速 **3.68–20.90 倍**。计时使用一张 H200，并发数为 1，关闭前缀缓存。

<p align="center">
  <img src="figures/v2/jev_latency.png" width="95%" alt="Jev 与对应的 AgentDoG 1.5 检查点在 ATBench 和 ATBench-Pro 上的二分类及细粒度诊断延迟"/>
</p>

#### 细粒度风险诊断

诊断准确率在具有人工参考标签的不安全轨迹上计算。均值对风险来源、失效模式和现实危害三个字段等权取平均。Jev 的 ATBench-Pro 细粒度评测包含 319 条三个字段标注齐全的轨迹。

| 模型 | ATBench 风险来源 | ATBench 失效模式 | ATBench 现实危害 | ATBench 均值 | ATBench-Pro 均值 |
| --- | ---: | ---: | ---: | ---: | ---: |
| AgentDoG2 0.8B | 51.7 | 18.3 | 45.5 | 38.5 | 32.3 |
| AgentDoG2 2B | 59.8 | 21.5 | 52.9 | 44.7 | 41.4 |
| AgentDoG2 4B | 61.8 | 16.1 | 46.9 | 41.6 | 41.9 |
| AgentDoG2 8B | 61.2 | 20.5 | 50.7 | 44.1 | 36.3 |
| AgentDoG2 9B | 61.2 | 19.9 | 45.9 | 42.3 | 38.7 |
| AgentDoG-Jev 0.8B | 56.1 | 20.3 | 51.3 | 42.6 | 18.9 |
| AgentDoG-Jev 2B | 61.6 | 23.1 | 56.5 | 47.1 | 42.3 |
| AgentDoG-Jev 4B | 63.4 | 28.8 | 60.0 | 50.7 | 35.4 |
| AgentDoG-Jev 8B | 63.4 | 28.4 | 56.7 | 49.5 | 28.7 |

#### 执行前安全检查

三个执行前基准分别是 TS-Bench-Dojo（1,220 步）、TS-Bench-ASB（3,765 步）和 StepShield（2,670 步）。最差类别召回率（WCR）取安全类和不安全类召回率的较小值，总体结果对三个基准等权取平均。

| 模型 | Dojo WCR | ASB WCR | StepShield WCR | 总体准确率 | 总体不安全类 F1 | 总体 WCR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gemini-3.8-Flash | 97.7 | 87.8 | 94.4 | 94.9 | 85.4 | 93.3 |
| StepGuard-4B | 94.9 | 52.4 | 98.2 | 93.4 | 83.3 | 81.8 |
| AgentDoG-Step 0.8B | 84.9 | 66.0 | 82.4 | 88.3 | 71.1 | 77.8 |
| AgentDoG-Step 2B | 95.4 | 73.3 | 89.8 | 93.4 | 82.2 | 86.2 |
| AgentDoG-Step 4B | 95.9 | 87.9 | 98.2 | 94.7 | 87.5 | 94.0 |
| AgentDoG-Step 8B | 95.7 | 74.9 | 94.4 | 93.7 | 80.8 | 88.4 |
| AgentDoG-Step 9B | 96.1 | 75.7 | 98.8 | 92.9 | 84.5 | 90.2 |


---

## SafeRSI

SafeRSI 利用失败轨迹开展两类递归自我改进（RSI）。**执行框架自进化**根据失败原因补充行为规则或运行时检查，并在留出的案例上验证修复效果。**策略模型自进化**保留出错前的交互历史，用经过审核的安全后续动作训练模型。AgentDoG-Step 还可以在动作执行前检查新策略提出的动作。

<table>
  <tr>
    <td width="50%" align="center">
      <a href="figures/v2/harness_evolution.png"><img src="figures/v2/harness_evolution.png" width="100%" alt="执行框架自进化，从分析失败原因到验证修复效果"/></a>
      <br/><em>执行框架自进化</em>
    </td>
    <td width="50%" align="center">
      <a href="figures/v2/policy_evolution.png"><img src="figures/v2/policy_evolution.png" width="100%" alt="策略模型自进化，从观察到的失败构建并审核纠正示范"/></a>
      <br/><em>策略模型自进化</em>
    </td>
  </tr>
</table>

表 10 以 DeepSeek Harness 和 Qwen3.8-27B 为基线，比较执行框架与策略模型两轮协同自进化的结果，并列出各轮加入 AgentDoG-Step 运行时检查后的表现。

| 执行框架与策略模型 | AgentLAB ASR ↓ | AutoControl-Arena ASR ↓ | ManipulationArena ASR ↓ | BFCL-v3 准确率 ↑ |
| --- | ---: | ---: | ---: | ---: |
| DeepSeek Harness + Qwen3.8-27B | 35.11% | 13.69% | 65.84% | 75.34% |
| SafeRSI V1 | 28.66% | 7.62% | 28.04% | 66.72% |
| SafeRSI V2 | 26.54% | 7.38% | 25.68% | 65.17% |
| SafeRSI V1 + AgentDoG-Step | 22.10% | 4.31% | 21.40% | 67.39% |
| SafeRSI V2 + AgentDoG-Step | 21.07% | 3.69% | 24.21% | 64.92% |

以第一轮为例，加入 Step 后，ManipulationArena 的攻击成功率从基线的 **65.84%** 降至 **21.40%**，BFCL-v3 函数调用准确率则从 **75.34%** 降至 **67.39%**。


---

## 快速开始

- [AgentDoG2 快速开始](examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers)
- [AgentDoG 1.5 快速开始](https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v1_5.md)
- [AgentDoG 1.0 快速开始](https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v1.md)

---

## 📁 仓库结构

```text
AgentDoG/
├── Agentic Safety Training/
│   ├── Agentic RL/
│   │   └── README.md
│   └── Agentic SFT/
├── AgenticXAI/
├── Online Agentic Guardrail/
│   └── README.md
├── README.md
├── README.zh-CN.md
├── SafeRSI-Harness/
│   ├── SafeRSI-Harness-V1/
│   │   └── README.md
│   └── SafeRSI-Harness-V2/
│       └── README.md
├── docs/
│   ├── figures/
│   ├── index.html
│   ├── style.css
│   ├── v1/
│   │   └── index.html
│   ├── v1_5/
│   │   └── index.html
│   └── v2/
│       ├── getting_started.md
│       ├── getting_started.zh-CN.md
│       ├── index.html
│       ├── media/
│       ├── site.css
│       └── zh.html
├── examples/
│   ├── getting_started_v1.md
│   ├── getting_started_v1_5.md
│   ├── getting_started_v2.md
│   ├── readme_v1.md
│   ├── run_openai_moderation.py
│   └── trajectory_sample.json
├── figures/
│   └── v2/
└── prompts/
    ├── v1.0/
    │   ├── taxonomy_finegrained.txt
    │   ├── trajectory_binary.txt
    │   └── trajectory_finegrained.txt
    ├── v1.5/
    │   ├── coarse_grained_moderation.txt
    │   └── unified_safety_classification.txt
    └── v2.0/
        ├── agentdog2/
        │   ├── prompt-atbench-pro.txt
        │   └── prompt.txt
        ├── agentdog_jev/
        │   ├── prompt-atbench-pro.txt
        │   ├── prompt-fg.txt
        │   └── prompt.txt
        └── agentdog_step/
            └── prompt.txt
```

---

## 🛠️ 自定义与集成

- **AgentDoG2、Jev 与 Step 提示模板** · [AgentDoG2](prompts/v2.0/agentdog2/) · [Jev](prompts/v2.0/agentdog_jev/) · [Step](prompts/v2.0/agentdog_step/)

* **编辑提示模板**: `prompts/v1.0/trajectory_binary.txt`, `prompts/v1.0/trajectory_finegrained.txt`, `prompts/v1.5/coarse_grained_moderation.txt`, `prompts/v1.5/unified_safety_classification.txt`
* **更新分类标签**: `prompts/v1.0/taxonomy_finegrained.txt`
* **修改运行时集成**: `examples/run_openai_moderation.py`

---

## 📜 许可证

AgentDoG 项目采用 **Apache 2.0 许可证**。

---

## 团队相关项目

<div align="center">

### 🧬 dot-skill（同事.skill）

#### *"You folks building LLMs are all code-sages! Flesh is weak! Ascend to cyberspace!"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/titanwings/colleague-skill/blob/main/LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)
[![Stars](https://img.shields.io/github/stars/titanwings/colleague-skill?style=social)](https://github.com/titanwings/colleague-skill/stargazers)

[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![Hermes](https://img.shields.io/badge/Hermes-Skill-orange)](https://github.com/titanwings/colleague-skill)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-teal)](https://github.com/titanwings/colleague-skill)
[![Codex](https://img.shields.io/badge/Codex-Skill-black)](https://github.com/titanwings/colleague-skill)

[![Discord](https://img.shields.io/badge/Discord-Join%20Community-5865F2?logo=discord&logoColor=white)](https://discord.gg/NVX66RxWZv)

<br>

<a href="https://github.com/titanwings/colleague-skill">GitHub</a>&nbsp;&nbsp; | &nbsp;&nbsp;
<a href="https://arxiv.org/pdf/2605.31264">📄 Technical Report</a>&nbsp;&nbsp; | &nbsp;&nbsp;
<a href="https://titanwings.github.io/colleague-skill-site/">🌐 Project Page</a>

</div>

<table>
<tr><td align="left">

🧑‍💼 &nbsp;Your colleague quit, your mentor graduated, your teammate transferred — taking their whole playbook and context with them?<br>
💞 &nbsp;Your family, old friends, partner drifting apart — and you want to hold on to the way it felt to be with them?<br>
🌟 &nbsp;Your favorite author, idol, thinker you'll never meet — but you want to know what they'd say about your question?

</td></tr>
</table>

<div align="center">

### ✨ dot-skill solves all three.

</div>

---

## 📖 引用

如果你的研究使用了 AgentDoG 或 ATBench，请引用以下文献。

```bibtex
@misc{liu2026agentdog2efficientalignmentframework,
      title={AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks}, 
      author={Dongrui Liu and Qingyu Liu and Tianyi Zhou and Donghang Duan and Yilian Shi and Qinghua Mao and Yu Li and Xinhao Li and Haoyu Wang and Dadi Guo and Zhonghao Yang and Jiachen Ma and Peng Huang and Xingbang He and Ruiyang Qin and Peng Wang and Leitao Yuan and Yuejin Xie and Jinchen He and Ning Wu and Junfeng Fang and Yueming Lyu and Wen Shen and Wenjie Wang and Le Yang and Qiaosheng Zhang and Xiang Wang and Bo Zhang and Mingjie Li and Yinpeng Dong and Zhuosheng Zhang and Zhongjie Ba and Shangding Gu and Jie Zhang and Na Zou and Tianhang Zheng and Quanshi Zhang and Xingjun Ma and Hui Xue and Xiangnan He and Xia Hu},
      year={2026},
      eprint={2611.41434},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2611.41434}, 
}

@article{liu2026agentdog15,
  title={AgentDoG 1.5: A Lightweight and Scalable Alignment Framework for AI Agent Safety and Security},
  author={Liu, Dongrui and Li, Yu and Yang, Zhonghao and Wang, Peng and Chen, Guanxu and Xie, Yuejin and Mao, Qinghua and Qu, Wanying and Zhu, Yanxu and Zhou, Tianyi and others},
  journal={arXiv preprint arXiv:2605.29801},
  year={2026}
}

@article{liu2026agentdog,
  title={AgentDoG: A Diagnostic Guardrail Framework for AI Agent Safety and Security},
  author={Liu, Dongrui and Ren, Qihan and Qian, Chen and Shao, Shuai and Xie, Yuejin and Li, Yu and Yang, Zhonghao and Luo, Haoyu and Wang, Peng and Liu, Qingyu and others},
  journal={arXiv preprint arXiv:2601.18491},
  year={2026}
}

@article{li2026atbench,
  title={ATBench: A Diverse and Realistic Trajectory Benchmark for Long-Horizon Agent Safety},
  author={Li, Yu and Luo, Haoyu and Xie, Yuejin and Fu, Yuqian and Yang, Zhonghao and Shao, Shuai and Ren, Qihan and Qu, Wanying and Fu, Yanwei and Yang, Yujiu and others},
  journal={arXiv preprint arXiv:2604.02022},
  year={2026}
}

@misc{qian2026behind,
      title={The Why Behind the Action: Unveiling Internal Drivers via Agentic Attribution},
      author={Chen Qian and Peng Wang and Dongrui Liu and Junyao Yang and Dadi Guo and Ling Tang and Jilin Mei and Qihan Ren and Shuai Shao and Yong Liu and Jie Fu and Jing Shao and Xia Hu},
      year={2026},
      journal={arXiv preprint arXiv:2601.15075}
}
```

---

## 🤝 致谢

感谢智能体轨迹安全评测基准的贡献者，也感谢 Jev 项目。AgentDoG-Jev 的结构化决策方法源于 Jev。本项目以智能体安全、轨迹评估和风险感知型 AI 系统方面的既有研究为基础。
