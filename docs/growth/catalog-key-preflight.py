"""Offline input preflight for illustrative catalog JSON, not an Actor input schema."""
def check(rows):
    if not isinstance(rows,list):
        raise ValueError("Expected list")
    ids=set()
    for row in rows:
        if not isinstance(row,dict) or not isinstance(row.get("sku"),str) or not row["sku"].strip():
            raise ValueError("Missing stable key")
        if row["sku"] in ids:
            raise ValueError("Duplicate key")
        ids.add(row["sku"])
    return len(ids)
if __name__=="__main__":
    assert check([{"sku":"A"},{"sku":"B"}])==2
    for rows in ([{"sku":"A"},{"sku":"A"}],[{}],[{"sku":""}]):
        try:check(rows)
        except ValueError:pass
        else:raise AssertionError("Invalid key accepted")
    print("PASS 4")
