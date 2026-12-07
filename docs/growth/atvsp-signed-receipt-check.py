"""Verify the existing ATVSP documentation fixture with independent Ed25519 library.
Public RFC 8032 test key only; NOT trusted production identity, authority or settlement.
Run: python -m pip install cryptography
     python atvsp-signed-receipt-check.py
"""
import copy,hashlib,json,re
from datetime import datetime
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature
EXPECTED_PUBLIC_KEY="d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a"
FIELDS=frozenset(("action_executed","authority_status","delegation_id","evidence_sha256","executed_at_utc","parent_agent_id","protocol_version","receipt_id","settlement_amount_dec","settlement_currency","task_contract_id","worker_agent_id"))
def verify(obj):
    try:
        if obj["scope"]!="SYNTHETIC_PUBLIC_TEST_KEY_NOT_IDENTITY_OR_PAYMENT_PROOF":return False
        p=obj["payload"]
        if set(p)!=FIELDS or not all(type(v) is str and v and v==v.strip() for v in p.values()):return False
        if p["protocol_version"]!="ATVSP-1.0" or p["authority_status"]!="AUTHORIZED_DELEGATION":return False
        if p["settlement_currency"]!="USDC" or not re.fullmatch(r"[0-9]+\.[0-9]{6}",p["settlement_amount_dec"]):return False
        if not re.fullmatch(r"[0-9a-f]{64}",p["evidence_sha256"]):return False
        if datetime.fromisoformat(p["executed_at_utc"].replace("Z","+00:00")).tzinfo is None:return False
        if hashlib.sha256(obj["evidence_utf8"].encode("utf8")).hexdigest()!=p["evidence_sha256"]:return False
        if obj["signer_public_key_hex"]!=EXPECTED_PUBLIC_KEY:return False
        if not re.fullmatch(r"[0-9a-f]{128}",obj["signature_hex"]):return False
        canonical=json.dumps(p,sort_keys=True,separators=(",",":")).encode("utf8")
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(EXPECTED_PUBLIC_KEY)).verify(bytes.fromhex(obj["signature_hex"]),canonical)
        return True
    except (InvalidSignature,KeyError,TypeError,ValueError,AttributeError):return False
def main():
    obj=json.loads(Path(__file__).with_name("atvsp-signed-receipt-example.json").read_text(encoding="utf8"))
    assert verify(obj)
    count=1
    for field in sorted(FIELDS):
        bad=copy.deepcopy(obj);bad["payload"][field]+="x"
        assert not verify(bad),field;count+=1
    for field in ("evidence_utf8","signer_public_key_hex","signature_hex","scope"):
        bad=copy.deepcopy(obj);bad[field]+="x"
        assert not verify(bad),field;count+=1
    bad=copy.deepcopy(obj);bad["signature_hex"]=("0" if obj["signature_hex"][0]!="0" else "1")+obj["signature_hex"][1:]
    assert not verify(bad);count+=1
    bad=copy.deepcopy(obj);bad["payload"]["receipt_id"]=17
    assert not verify(bad);count+=1
    bad=copy.deepcopy(obj);del bad["payload"]["task_contract_id"]
    assert not verify(bad);count+=1
    print("ATVSP_ED25519_DOCUMENTATION_PASS="+str(count))
if __name__=="__main__":main()
