
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["positive"] = sum(1 for x in sales if x > 0)
    result["negative"] = sum(1 for x in sales if x < 0)
    result["zero"] = sum(1 for x in sales if x == 0)
    result["first"] = sales[0] if sales else 0
    result["last"] = sales[-1] if sales else 0
    result["sorted"] = sorted(sales)
    result["unique"] = list(set(sales))
    result["range"] = result["maximum"] - result["minimum"]
    result["double_total"] = result["total"] * 2
    result["description"] = "Sales summary"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["positive"] = sum(1 for x in purchases if x > 0)
    result["negative"] = sum(1 for x in purchases if x < 0)
    result["zero"] = sum(1 for x in purchases if x == 0)
    result["first"] = purchases[0] if purchases else 0
    result["last"] = purchases[-1] if purchases else 0
    result["sorted"] = sorted(purchases)
    result["unique"] = list(set(purchases))
    result["range"] = result["maximum"] - result["minimum"]
    result["double_total"] = result["total"] * 2
    result["description"] = "Purchases summary"
    return result
