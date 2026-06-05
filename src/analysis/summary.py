from collections.abc import Mapping


def format_run_summary(config: Mapping[str, object]) -> str:
    """生成当前运行的简短摘要。"""
    project = config.get("project", {})
    experiment = config.get("experiment", {})

    project_name = project.get("name", "未知") if isinstance(project, Mapping) else "未知"
    experiment_id = experiment.get("id", "未知") if isinstance(experiment, Mapping) else "未知"

    return f"项目：{project_name}\n实验：{experiment_id}"
