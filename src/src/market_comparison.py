
import pandas as pd


def compare_market_prices(transactions, market_prices):
    """
    Compare transaction prices with matching market prices.
    """

    results = transactions.merge(
        market_prices,
        on=["date", "crop"],
        how="left",
        suffixes=("_transaction", "_market")
    )

    results["price_difference"] = (
        results["price_transaction"] -
        results["price_market"]
    )

    results["price_difference_percent"] = (
        results["price_difference"] /
        results["price_market"]
    ) * 100

    return results


if __name__ == "__main__":
    print("HarvestIQ market comparison module ready!")
  
