from __future__ import annotations

import os
from pathlib import Path
from typing import Dict

import pandas as pd

DATA_ROOT = Path(os.environ.get("DATA_ROOT", Path.cwd()))
base_dir = DATA_ROOT
original_data_dir = base_dir / "Original Data"
summary_path = base_dir / "Measurement_summary.csv"
item_info_path = original_data_dir / "Measurement_item_info.csv"
station_info_path = original_data_dir / "Measurement_station_info.csv"


def safe_read_csv(path: Path, desc: str) -> pd.DataFrame:
    """Read a CSV with friendlier diagnostics and consistent path handling."""
    path = Path(path)
    absolute_path = path if path.is_absolute() else Path.cwd() / path

    print(f"\n尝试读取 {desc}: {absolute_path}")
    print("当前工作目录：", os.getcwd())
    try:
        df_tmp = pd.read_csv(absolute_path)
        print(f"读取成功: {desc}, 形状={df_tmp.shape}")
        return df_tmp
    except FileNotFoundError:
        print(f"[错误] 找不到文件: {absolute_path}")
        print("请确认 DATA_ROOT 或相对路径是否正确，或当前目录是否包含数据文件。")
        raise
    except pd.errors.EmptyDataError:
        print(f"[错误] 文件为空: {absolute_path}")
        raise
    except pd.errors.ParserError:
        print(f"[错误] CSV 解析失败: {absolute_path}")
        raise
    except Exception as e:
        print(f"[错误] 读取 {desc} 失败，路径={absolute_path}，错误信息={e}")
        raise


def get_season(month: int) -> str:
    """Map month number to season string used by the notebook."""
    if month in [12, 1, 2]:
        return "winter"
    elif month in [3, 4, 5]:
        return "spring"
    elif month in [6, 7, 8]:
        return "summer"
    else:
        return "autumn"


def resolve_data_paths(root: Path | None = None) -> Dict[str, Path]:
    """Return the data file locations based on the provided or default root."""
    data_root = Path(root) if root is not None else DATA_ROOT
    return {
        "base_dir": data_root,
        "original_data_dir": data_root / "Original Data",
        "summary_path": data_root / "Measurement_summary.csv",
        "item_info_path": data_root / "Original Data" / "Measurement_item_info.csv",
        "station_info_path": data_root / "Original Data" / "Measurement_station_info.csv",
    }
