class PaperTrading:

    def __init__(self, initial_balance=1000):
        if initial_balance <= 0:
            raise ValueError("Balance must be positive")

        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.position = None
        self.trade_history = []

    def open_position(
        self,
        side,
        entry_price,
        quantity
    ):
        if self.position is not None:
            return "A position is already open."

        if side not in ["BUY", "SELL"]:
            return "Invalid position side."

        if entry_price <= 0 or quantity <= 0:
            return "Price and quantity must be positive."

        self.position = {
            "side": side,
            "entry_price": entry_price,
            "quantity": quantity
        }

        return "Virtual position opened."

    def close_position(self, exit_price):
        if self.position is None:
            return "No open position."

        if exit_price <= 0:
            return "Exit price must be positive."

        position = self.position

        entry = position["entry_price"]
        quantity = position["quantity"]

        if position["side"] == "BUY":
            pnl = (exit_price - entry) * quantity
        else:
            pnl = (entry - exit_price) * quantity

        self.balance += pnl

        trade = {
            "Side": position["side"],
            "Entry": entry,
            "Exit": exit_price,
            "Quantity": quantity,
            "PnL": round(pnl, 2),
            "Balance": round(self.balance, 2)
        }

        self.trade_history.append(trade)
        self.position = None

        return trade

    def get_account_summary(self):
        total_pnl = self.balance - self.initial_balance

        return {
            "Initial Balance": self.initial_balance,
            "Current Balance": round(self.balance, 2),
            "Total PnL": round(total_pnl, 2),
            "Total Closed Trades": len(self.trade_history),
            "Open Position": self.position
        }

    def get_trade_history(self):
        return self.trade_history
