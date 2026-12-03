def summary(orders):
    total = sum(o["total"] for o in orders)
    print("summary built")
    return {"count": len(orders), "total": total}


def show(report):
    print("count:", report["count"])
    print("done")
