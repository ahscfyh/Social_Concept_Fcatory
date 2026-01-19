import os
import yaml
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from formulated_model import FormulatedModel
from system_evaluator import SystemEvaluator
from distance_dimension import DistanceDimension

# 配置路径
CONFIG_PATH = os.path.join('..', 'config', 'model.yaml')
OUTPUT_REPORTS_PATH = os.path.join('..', 'outputs', 'reports')
OUTPUT_VISUALIZATIONS_PATH = os.path.join('..', 'outputs', 'visualizations')

# 确保输出目录存在
os.makedirs(OUTPUT_REPORTS_PATH, exist_ok=True)
os.makedirs(OUTPUT_VISUALIZATIONS_PATH, exist_ok=True)

def generate_samples(model, sample_size=50):
    """生成随机样本并计算H值"""
    samples = []
    for i in range(sample_size):
        dimensions = model.generate_random_dimensions()
        result = model.evaluate_model(dimensions)
        sample = {
            'sample_id': i+1,
            'dimensions': {
                'similarity': dimensions[DistanceDimension.SIMILARITY],
                'familiarity': dimensions[DistanceDimension.FAMILIARITY],
                'intimacy': dimensions[DistanceDimension.INTIMACY],
                'status_difference': dimensions[DistanceDimension.STATUS_DIFFERENCE],
                'cultural_difference': dimensions[DistanceDimension.CULTURAL_DIFFERENCE]
            },
            'distance': result['distance'],
            'vulnerability': result['vulnerability']
        }
        samples.append(sample)
    return samples

def save_reports(samples):
    """保存分析报告"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_file = os.path.join(OUTPUT_REPORTS_PATH, f'human_distance_report_{timestamp}.txt')
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("人心距模型模拟报告\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"样本数量: {len(samples)}\n\n")
        
        # 写入样本详情
        f.write("样本详情:\n")
        f.write("-" * 50 + "\n")
        for sample in samples:
            f.write(f"样本{sample['sample_id']}: H = {sample['distance']:.4f}\n")
            for dim_name, value in sample['dimensions'].items():
                f.write(f"  {dim_name}: {value:.4f}\n")
            f.write("\n")
        
        # 写入统计信息
        distances = [sample['distance'] for sample in samples]
        f.write("统计信息:\n")
        f.write("-" * 50 + "\n")
        f.write(f"平均人心距: {np.mean(distances):.4f}\n")
        f.write(f"人心距最大值: {np.max(distances):.4f}\n")
        f.write(f"人心距最小值: {np.min(distances):.4f}\n")
        f.write(f"人心距标准差: {np.std(distances):.4f}\n")
    
    print(f"报告已保存至: {report_file}")
    return report_file

def visualize_results(samples):
    """生成可视化图表"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # 提取数据
    distances = [sample['distance'] for sample in samples]
    similarities = [sample['dimensions']['similarity'] for sample in samples]
    familiarities = [sample['dimensions']['familiarity'] for sample in samples]
    intimacies = [sample['dimensions']['intimacy'] for sample in samples]
    status_diffs = [sample['dimensions']['status_difference'] for sample in samples]
    cultural_diffs = [sample['dimensions']['cultural_difference'] for sample in samples]
    
    # 1. 人心距分布直方图
    plt.figure(figsize=(10, 6))
    plt.hist(distances, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title('人心距分布直方图')
    plt.xlabel('人心距 (H)')
    plt.ylabel('样本数量')
    plt.grid(True, alpha=0.3)
    hist_file = os.path.join(OUTPUT_VISUALIZATIONS_PATH, f'distance_distribution_{timestamp}.png')
    plt.savefig(hist_file)
    plt.close()
    
    # 2. 各维度与人心距的散点图
    dimensions = [
        ('similarity', similarities, '相似度'),
        ('familiarity', familiarities, '熟悉度'),
        ('intimacy', intimacies, '亲密度'),
        ('status_difference', status_diffs, '地位差异'),
        ('cultural_difference', cultural_diffs, '文化差异')
    ]
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    axes = axes.flatten()
    
    for i, (dim_key, dim_values, dim_name) in enumerate(dimensions):
        axes[i].scatter(dim_values, distances, alpha=0.5, color='coral')
        axes[i].set_title(f'{dim_name} vs 人心距')
        axes[i].set_xlabel(dim_name)
        axes[i].set_ylabel('人心距 (H)')
        axes[i].grid(True, alpha=0.3)
    
    # 移除多余的子图
    for i in range(len(dimensions), len(axes)):
        fig.delaxes(axes[i])
    
    plt.tight_layout()
    scatter_file = os.path.join(OUTPUT_VISUALIZATIONS_PATH, f'dimension_scatter_{timestamp}.png')
    plt.savefig(scatter_file)
    plt.close()
    
    # 3. 相关性热力图
    data = np.array([
        similarities, familiarities, intimacies, status_diffs, cultural_diffs, distances
    ]).T
    columns = ['相似度', '熟悉度', '亲密度', '地位差异', '文化差异', '人心距']
    
    plt.figure(figsize=(10, 8))
    correlation_matrix = np.corrcoef(data, rowvar=False)
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', xticklabels=columns, yticklabels=columns)
    plt.title('维度相关性热力图')
    heatmap_file = os.path.join(OUTPUT_VISUALIZATIONS_PATH, f'correlation_heatmap_{timestamp}.png')
    plt.savefig(heatmap_file)
    plt.close()
    
    print(f"可视化图表已保存至: {OUTPUT_VISUALIZATIONS_PATH}")
    return [hist_file, scatter_file, heatmap_file]

def run_verification(evaluator):
    """运行攻击点验证"""
    report = evaluator.generate_verification_report()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    verification_file = os.path.join(OUTPUT_REPORTS_PATH, f'verification_report_{timestamp}.txt')
    
    with open(verification_file, 'w', encoding='utf-8') as f:
        f.write("人心距模型攻击点验证报告\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"验证时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for result in report['attack_point_verifications']:
            f.write(f"攻击点: {result['attack_point']}\n")
            f.write("-" * 30 + "\n")
            for key, value in result.items():
                if key != 'attack_point':
                    if isinstance(value, float):
                        f.write(f"{key}: {value:.6f}\n")
                    else:
                        f.write(f"{key}: {value}\n")
            f.write("\n")
    
    print(f"验证报告已保存至: {verification_file}")
    return verification_file

def main():
    """主程序入口"""
    print("人心距模型模拟与分析系统")
    print("=" * 50)
    
    # 初始化模型和评估器
    model = FormulatedModel(CONFIG_PATH)
    evaluator = SystemEvaluator(model)
    
    # 生成样本
    print("\n1. 生成随机样本...")
    samples = generate_samples(model, sample_size=50)
    print(f"   已生成 {len(samples)} 个样本")
    
    # 保存报告
    print("\n2. 保存分析报告...")
    save_reports(samples)
    
    # 生成可视化
    print("\n3. 生成可视化图表...")
    visualize_results(samples)
    
    # 运行攻击点验证
    print("\n4. 运行攻击点验证...")
    run_verification(evaluator)
    
    print("\n" + "=" * 50)
    print("模拟与分析完成！")
    print(f"报告路径: {OUTPUT_REPORTS_PATH}")
    print(f"可视化路径: {OUTPUT_VISUALIZATIONS_PATH}")

if __name__ == "__main__":
    main()