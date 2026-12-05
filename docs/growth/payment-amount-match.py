"""Offline integer-unit matching; input proof must come from a trusted verifier."""
def match(order, verified_receipt):
    if verified_receipt.get("verified") is not True:
        return False
    if type(order.get("units")) is not int or order["units"]<=0:
        return False
    if type(verified_receipt.get("units")) is not int:
        return False
    return all(order.get(k)==verified_receipt.get(k) for k in
               ("request_id","network","asset","recipient","units"))
if __name__=="__main__":
    o={"request_id":"Q1","network":"example-network","asset":"example-asset",
       "recipient":"example-recipient","units":100}
    r=dict(o,verified=True)
    assert match(o,r)
    assert not match(o,dict(r,units=99))
    assert not match(o,dict(r,network="wrong"))
    assert not match(o,dict(r,verified=False))
    assert not match(o,dict(r,request_id="Q2"))
    print("PASS 5")
