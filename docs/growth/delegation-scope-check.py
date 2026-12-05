"""Offline example of action-set narrowing. Not a complete authorization system."""
def delegated_actions(parent, requested):
    allowed=set(parent)
    child=set(requested)
    if not child <= allowed:
        raise ValueError("Requested authority exceeds parent scope")
    return sorted(child)
if __name__=="__main__":
    assert delegated_actions(["read","validate"],["read"])==["read"]
    assert delegated_actions(["read"],[])==[]
    try:
        delegated_actions(["read"],["write"])
    except ValueError:
        pass
    else:
        raise AssertionError("Scope expansion accepted")
    print("PASS 3")
