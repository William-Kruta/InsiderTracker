from insidertracker import InsiderTracker


def main():
    tracker = InsiderTracker()
    print(tracker.ticker.get_insider_trades(["AAPL", "TSLA"], force_update=False))


if __name__ == "__main__":
    main()
