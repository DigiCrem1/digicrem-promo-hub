"""Illustrative task receipt verifier; not the ATVSP production protocol."""
def verify(contract, receipt, actual_digest):
    return (receipt.get("task_id")==contract["task_id"]
        and receipt.get("action")==contract["action"]
        and receipt.get("status")=="completed"
        and receipt.get("output_digest")==actual_digest
        and actual_digest==contract["expected_digest"])
if __name__=="__main__":
    import hashlib
    digest=hashlib.sha256(b"sample result").hexdigest()
    contract={"task_id":"T1","action":"validate","expected_digest":digest}
    good={"task_id":"T1","action":"validate","status":"completed","output_digest":digest}
    assert verify(contract,good,digest)
    assert not verify(contract,dict(good,task_id="T2"),digest)
    assert not verify(contract,dict(good,status="timeout"),digest)
    assert not verify(contract,good,"wrong")
    print("PASS 4")
