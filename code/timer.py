import time
import os
from datetime import datetime

time_records = []
def record_step(label):
    time_records.append((label, time.time()))

def ensure_report_directory():
    """确保报告目录存在"""
    report_dir = "time_reports"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    return report_dir

def generate_filename():
    """生成带时间戳的文件名"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"time_analysis_{timestamp}.txt"

def calculate_time_percentage():
    total_time = time_records[-1][1] - time_records[0][1]
    # 收集所有阶段的时间数据，简化阶段名称
    stages = []
    for i in range(2, len(time_records),2):
        # 只使用结束标签作为阶段名称
        stage_name = time_records[i][0]
        duration = time_records[i][1] - time_records[i-1][1]
        percentage = (duration / total_time) * 100
        stages.append((stage_name, duration, percentage))
    
    # 确保报告目录存在并生成文件名
    report_dir = ensure_report_directory()
    filename = generate_filename()
    filepath = os.path.join(report_dir, filename)
    
    # 写入文件
    with open(filepath, "w", encoding="utf-8") as f:
        # 表头
        f.write("=" * 60 + "\n")
        f.write("程序执行时间分析\n")
        f.write("=" * 60 + "\n")
        f.write(f"{'阶段':<30}{'时间(秒)':<12}{'占比(%)':<10}\n")
        f.write("-" * 60 + "\n")
        
        # 各阶段数据
        for stage_name, duration, percentage in stages:
            f.write(f"{stage_name:<30}{duration:>10.4f}{percentage:>12.2f}\n")
        
        # 表尾
        f.write("-" * 60 + "\n")
        f.write(f"{'总执行时间':<30}{total_time:>10.4f}{100.00:>12.2f}\n")
        f.write("=" * 60 + "\n")
        
        # 添加生成时间信息
        f.write(f"\n报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # 同时在控制台输出
    print()
    print("=" * 60)
    print("程序执行时间分析")
    print("=" * 60)
    print(f"{'阶段':<30}{'时间(秒)':<12}{'占比(%)':<10}")
    print("-" * 60)
    
    for stage_name, duration, percentage in stages:
        print(f"{stage_name:<30}{duration:>10.4f}{percentage:>12.2f}")
    
    print("-" * 60)
    print(f"{'总执行时间':<30}{total_time:>10.4f}{100.00:>12.2f}")
    print("=" * 60)
    
    print(f"时间分析报告已保存至: {filepath}")
    print()
    
    return stages, filepath