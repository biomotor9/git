import argparse

from src.analysis.summary import format_run_summary
from src.data.io import load_config


def main() -> None:
    parser = argparse.ArgumentParser(description="预处理实验数据。")
    parser.add_argument("--config", required=True, help="YAML 配置文件路径。")
    args = parser.parse_args()

    config = load_config(args.config)
    print(format_run_summary(config))
    print("预处理流程占位：在此添加项目专属步骤。")


if __name__ == "__main__":
    main()
