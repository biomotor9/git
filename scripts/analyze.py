import argparse

from src.analysis.summary import format_run_summary
from src.data.io import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="分析实验数据和结果。")
    parser.add_argument("--config", required=True, help="YAML 配置文件路径。")
    args = parser.parse_args()

    config = load_config(args.config)
    print(format_run_summary(config))
    print("分析流程占位：在此添加统计分析或可视化步骤。")


if __name__ == "__main__":
    main()
