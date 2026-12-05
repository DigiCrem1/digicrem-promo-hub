"""Offline reconciliation example; no blockchain or settlement verification."""
def classify(verified, receipt_id, seen):
    if not verified:
        return "UNVERIFIED"
    if not receipt_id:
        return "MISSING_REFERENCE"
    if receipt_id in seen:
        return "DUPLICATE_REVIEW"
    return "ELIGIBLE_FOR_ACCOUNTING_REVIEW"
if __name__=="__main__":
    assert classify(False,"R1",set())=="UNVERIFIED"
    assert classify(True,"",set())=="MISSING_REFERENCE"
    assert classify(True,"R1",{"R1"})=="DUPLICATE_REVIEW"
    assert classify(True,"R2",{"R1"})=="ELIGIBLE_FOR_ACCOUNTING_REVIEW"
    print("PASS 4")
