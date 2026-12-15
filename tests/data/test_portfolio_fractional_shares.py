"""小数株（1株未満・投資信託の口数）を切り捨てないことの回帰テスト。"""
from src.data.portfolio_io import add_position, load_portfolio


def _write_csv(path, body: str) -> None:
    header = "symbol,shares,cost_price,cost_currency,purchase_date,memo,next_earnings,div_yield,buyback_yield,total_return,beta,role\n"
    path.write_text(header + body, encoding="utf-8")


def test_load_keeps_fractional_shares(tmp_path):
    csv_path = tmp_path / "portfolio.csv"
    _write_csv(csv_path, "2579.T,2.31481481,4320.0,JPY,2026-11-27,,,,,,,\n")
    positions = load_portfolio(str(csv_path))
    assert positions[0]["shares"] == 2.31481481


def test_load_returns_int_for_whole_shares(tmp_path):
    csv_path = tmp_path / "portfolio.csv"
    _write_csv(csv_path, "7203.T,100,2500.0,JPY,2026-01-20,,,,,,,\n")
    positions = load_portfolio(str(csv_path))
    assert positions[0]["shares"] == 100
    assert isinstance(positions[0]["shares"], int)


def test_add_position_round_trip_keeps_fraction(tmp_path):
    csv_path = tmp_path / "portfolio.csv"
    add_position(str(csv_path), "2579.T", 2.31481481, 4320.0, "JPY", "2026-11-27", "test")
    add_position(str(csv_path), "7203.T", 100, 2500.0, "JPY", "2026-11-27", "test")
    positions = {p["symbol"]: p for p in load_portfolio(str(csv_path))}
    assert positions["2579.T"]["shares"] == 2.31481481
    assert positions["7203.T"]["shares"] == 100
