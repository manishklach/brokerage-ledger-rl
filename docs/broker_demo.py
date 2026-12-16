"""Synthetic broker adapter example. Run from the checkout with python -m docs.broker_demo."""

from datetime import date
from decimal import Decimal

from ledger import Transaction
from option_lots import match_options


def read_fill(line, posted, traded, code, contracts, net_cash):
    return Transaction(
        source_line=line,
        posted_date=date.fromisoformat(posted),
        effective_date=date.fromisoformat(traded),
        action={"BTO": "Buy to Open", "STC": "Sell to Close"}[code],
        symbol="DEMO 2026-02-20 100 C",
        description="Synthetic example",
        quantity=Decimal(contracts),
        price=None,
        fees=None,
        amount=Decimal(net_cash),
    )


def main():
    sale = read_fill(2, "2026-01-02", "2025-12-31", "STC", "1", "150")
    purchase = read_fill(3, "2025-12-30", "2025-12-30", "BTO", "2", "-200")
    for label, rows in (("Complete", [sale, purchase]), ("Missing opening", [sale])):
        close, = match_options(rows, month="2025-12")["closes"]
        parts = [label, f"close {close['close_line']}"]
        parts.extend(f"open {match['open_line']}" for match in close["matches"])
        parts.append(close["status"])
        if close["provisional_pnl"] is None:
            parts.extend([f"unmatched {close['unmatched_quantity']}", "P&L unknown"])
        else:
            parts.append(f"P&L {close['provisional_pnl']}")
        print(" | ".join(parts))


if __name__ == "__main__":
    main()
