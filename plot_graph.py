# plot_graph.py

import json
from collections import Counter
from datetime import datetime
import matplotlib.pyplot as plt

STORAGE_FILE = "storage.json"

# Load items from file
def load_items():
    try:
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Prepare daily counts from timestamps
def prepare_data(items):
    # Extract and group timestamps by date (YYYY-MM-DD)
    dates = [item["timestamp"][:10] for item in items if "timestamp" in item]
    return Counter(dates)

# Plot and save the graph
def plot_counts(daily_counts):
    sorted_dates = sorted(daily_counts)
    counts = [daily_counts[date] for date in sorted_dates]

    plt.figure(figsize=(10, 6))
    plt.plot(sorted_dates, counts, marker='o')
    plt.xlabel("Date")
    plt.ylabel("Number of Items")
    plt.title("Item Count Over Time")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save to file
    plt.savefig("item_counts.png")
    plt.show()

# Entry point
if __name__ == "__main__":
    items = load_items()
    if not items:
        print("No items found in storage.")
    else:
        daily_counts = prepare_data(items)
        plot_counts(daily_counts) 