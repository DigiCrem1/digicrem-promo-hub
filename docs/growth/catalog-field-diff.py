"""Offline field-level diff example for customer-owned snapshots."""
def diff(before, after, fields):
    changes={}
    for name in fields:
        # Distinguish absent field from explicit null.
        old=(name in before,before.get(name))
        new=(name in after,after.get(name))
        if old!=new:
            changes[name]={"before":old,"after":new}
    return changes
if __name__=="__main__":
    assert diff({"price":"1.00"},{"price":"1.00"},["price"])=={}
    assert "price" in diff({"price":"1.00"},{"price":"2.00"},["price"])
    assert "stock" in diff({},{"stock":None},["stock"])
    assert diff({"description":"a"},{"description":"b"},["price"])=={}
    print("PASS 4")
