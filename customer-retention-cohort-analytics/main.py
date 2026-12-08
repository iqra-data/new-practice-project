from collections import defaultdict

def retention(rows):
    """Rows are (customer_id, month_index), where month_index is an integer."""
    visits = defaultdict(set)
    for customer, month in rows:
        visits[customer].add(month)
    cohorts = defaultdict(list)
    for months in visits.values():
        cohorts[min(months)].append(months)
    return {start: {offset: sum(start + offset in m for m in members) / len(members)
                    for offset in range(max(max(m) for m in members) - start + 1)}
            for start, members in sorted(cohorts.items())}

if __name__ == "__main__":
    print(retention([("A", 0), ("A", 1), ("B", 0), ("C", 1)]))
