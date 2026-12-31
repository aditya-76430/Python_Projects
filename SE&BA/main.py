from pathlib import Path
from model import BudgetManager


def main():
    file_path = Path(__file__).resolve().parent / "data" / "stores_monthly_category_limits-v2.json"

    manager = BudgetManager(file_path)
    manager.load()

    # 1. Get a unique list of all stores (store_id -> store_name)
    stores = {}
    for item in manager.records:
        stores[item.store_id] = item.store_name

    # 2. Show all available stores
    print("Available Stores:")
    print("-" * 35)
    for store_id, store_name in sorted(stores.items()):
        print(f"  {store_id} : {store_name}")
    print("-" * 35)

    # 3. Ask the user which store they want to view
    selected_id = input("\nEnter Store ID (e.g., STR-001): ").strip().upper()

    # 4. Filter and display only that store's info
    store_items = manager.get_by_store(selected_id)

    if not store_items:
        print(f"\nNo store found with ID '{selected_id}'.")
        return

    store_name = store_items[0].store_name
    month = store_items[0].month
    total_limit = sum(item.monthly_limit for item in store_items)
    total_spend = sum(item.current_spend for item in store_items)

    print(f"\n{selected_id} - {store_name} ({month})")
    print("=" * 75)
    print(f"{'Category':<28} {'Limit':>10} {'Spend':>10} {'Left':>10} {'Status':>13}")
    print("-" * 75)

    for item in store_items:
        print(
            f"{item.category_name:<28} "
            f"{item.monthly_limit:>10,.0f} "
            f"{item.current_spend:>10,.0f} "
            f"{item.remaining_limit():>10,.0f} "
            f"{item.status:>13}"
        )

    print("-" * 75)
    print(
        f"{'TOTAL':<28} "
        f"{total_limit:>10,.0f} "
        f"{total_spend:>10,.0f} "
        f"{(total_limit - total_spend):>10,.0f}"
    )


if __name__ == "__main__":
    main()