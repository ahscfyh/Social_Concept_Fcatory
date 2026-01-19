# 人心距模型 (Human Psychological Distance Model)

## 项目概述

人心距模型是一个用于量化和分析人与人之间心理距离的形式化模型。该模型将心理距离分解为五个关键维度（相似度、熟悉度、亲密度、地位差异、文化差异），通过加权求和的方式计算出综合心理距离值（H值）。

本项目提供了一个完整的Trae-ready实现，包括模型配置、样本生成、H值计算、可视化分析和攻击点验证功能。

## 项目结构

```
human_distance_project/
│
├── config/
│   └── model.yaml              # 模型维度、权重、公式配置
│
├── concepts/
│   └── human_distance.md       # 理论解释、维度定义、攻击点说明
│
├── src/
│   ├── social_concept.py       # SocialConcept 类
│   ├── concept_factory.py      # ConceptFactory 类及处理逻辑
│   ├── formulated_model.py     # FormulatedModel 类
│   ├── system_evaluator.py     # SystemEvaluator 类及攻击点验证
│   ├── distance_dimension.py   # DistanceDimension 枚举
│   └── main.py                 # 主程序入口
│
├── tasks/
│   └── tasks.txt               # Trae 指令清单（自然语言指令）
│
├── simulations/
│   └── sample_inputs.yaml      # 模拟样本输入配置
│
├── outputs/
│   ├── reports/                # 模拟结果、分析报告
│   └── visualizations/         # 热力图、趋势图等可视化
│
└── README.md                   # 项目总览、使用说明
```

## 安装与依赖

### 依赖项
- Python 3.8+
- numpy
- matplotlib
- seaborn
- pyyaml

### 安装方法
```bash
# 克隆项目后，安装依赖
pip install numpy matplotlib seaborn pyyaml
```

## 使用说明

### 快速开始

```bash
# 进入项目目录
cd human_distance_project

# 运行主程序
python src/main.py
```

主程序将自动执行以下操作：
1. 加载模型配置
2. 生成50个随机样本
3. 计算每个样本的H值
4. 生成分析报告
5. 绘制可视化图表
6. 运行攻击点验证

### 配置自定义

可以通过修改 `config/model.yaml` 文件来自定义模型参数：

```yaml
concept: HumanPsychologicalDistance

dimensions:
  SIMILARITY: { type: positive, range: [0,1], weight: 0.3 }
  FAMILIARITY: { type: positive, range: [0,1], weight: 0.25 }
  INTIMACY: { type: positive, range: [0,1], weight: 0.2 }
  STATUS_DIFFERENCE: { type: negative, range: [0,1], weight: 0.15 }
  CULTURAL_DIFFERENCE: { type: negative, range: [0,1], weight: 0.1 }

aggregation: weighted_sum
```

### 生成特定样本

可以通过修改 `simulations/sample_inputs.yaml` 文件来定义特定的模拟样本：

```yaml
# 示例：亲密朋友关系
intimate_friend:
  similarity: 0.95
  familiarity: 0.90
  intimacy: 0.95
  status_difference: 0.10
  cultural_difference: 0.15
```

## 模型原理

### 维度定义

1. **相似度（SIMILARITY）**：价值观、兴趣爱好、性格特点的相似程度
2. **熟悉度（FAMILIARITY）**：认知程度和交往频率
3. **亲密度（INTIMACY）**：情感联结和信任程度
4. **地位差异（STATUS_DIFFERENCE）**：社会地位、权力、财富的差距
5. **文化差异（CULTURAL_DIFFERENCE）**：文化背景、生活方式、思维模式的差异

### 计算方式

心理距离H值采用加权求和方式计算：

```
H = (1 - SIMILARITY) * 0.3 + \
    (1 - FAMILIARITY) * 0.25 + \
    (1 - INTIMACY) * 0.2 + \
    STATUS_DIFFERENCE * 0.15 + \
    CULTURAL_DIFFERENCE * 0.1
```

H值范围为[0, 1]，值越大表示心理距离越远。

## 攻击点验证

模型实现了对以下攻击点的验证：

1. **权重偏差**：测试权重变化对结果的敏感性
2. **维度独立性**：检验维度之间的相关性
3. **情境因素缺失**：比较不同情境下的心理距离差异
4. **测量有效性**：需要额外数据验证
5. **文化偏差**：需要跨文化研究验证

## 输出结果

### 报告

在 `outputs/reports/` 目录下生成：
- 样本分析报告：包含每个样本的维度值和H值
- 统计信息：平均H值、最大值、最小值、标准差
- 攻击点验证报告：各攻击点的验证结果

### 可视化

在 `outputs/visualizations/` 目录下生成：
- 人心距分布直方图
- 各维度与人心距的散点图
- 维度相关性热力图

## 技术特点

- **模块化设计**：清晰的代码结构，便于扩展和维护
- **可配置性**：通过YAML文件轻松配置模型参数
- **可视化分析**：提供丰富的图表展示分析结果
- **攻击点验证**：系统的模型健壮性评估
- **Trae-ready**：支持Trae自动化执行和管理

## 应用场景

- 社会网络分析
- 人际关系研究
- 团队协作优化
- 跨文化交流分析
- 市场细分和用户画像

## 许可证

MIT License

## 贡献

欢迎提交问题和改进建议！

## 联系方式

如有任何问题，请随时联系项目维护者。