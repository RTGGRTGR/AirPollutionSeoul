from pathlib import Path

import pytest

pd = pytest.importorskip("pandas")

from analysis_utils import (
    DATA_ROOT,
    get_season,
    resolve_data_paths,
    safe_read_csv,
)


def test_resolve_data_paths_respects_custom_root(tmp_path: Path):
    paths = resolve_data_paths(tmp_path)

    assert paths["base_dir"] == tmp_path
    assert paths["summary_path"] == tmp_path / "Measurement_summary.csv"
    assert paths["item_info_path"].parent == tmp_path / "Original Data"


def test_safe_read_csv_reads_relative_path(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    csv_path = tmp_path / "demo.csv"
    df_expected = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})
    df_expected.to_csv(csv_path, index=False)

    df = safe_read_csv(csv_path.relative_to(Path.cwd()), "demo")
    captured = capsys.readouterr().out

    assert "demo" in captured
    assert str(csv_path) in captured
    pd.testing.assert_frame_equal(df, df_expected)


def test_safe_read_csv_missing_file_raises(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    missing = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        safe_read_csv(missing, "missing")

    captured = capsys.readouterr().out
    assert str(missing) in captured
    assert "找不到文件" in captured


def test_get_season_mapping():
    assert get_season(1) == "winter"
    assert get_season(4) == "spring"
    assert get_season(7) == "summer"
    assert get_season(10) == "autumn"


@pytest.mark.parametrize("env_value", [None, str(Path.cwd())])
def test_data_root_default(env_value, monkeypatch: pytest.MonkeyPatch):
    if env_value is None:
        monkeypatch.delenv("DATA_ROOT", raising=False)
    else:
        monkeypatch.setenv("DATA_ROOT", env_value)

    from importlib import reload

    import analysis_utils

    reload(analysis_utils)
    assert analysis_utils.DATA_ROOT == Path(env_value) if env_value else Path.cwd()
