// ---- Gigahorse recovered facts ----
// Contract: b04_contract_112
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage: none recovered
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x2a, 0x2b]
    =================================
    0x0: v0 = CALLDATASIZE 
    0x1: v1 = RETURNDATASIZE 
    0x2: v2 = RETURNDATASIZE 
    0x3: CALLDATACOPY v2, v1, v0
    0x4: v4 = RETURNDATASIZE 
    0x5: v5 = RETURNDATASIZE 
    0x6: v6 = RETURNDATASIZE 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = RETURNDATASIZE 
    0x9: v9(0x7a061bd541aa542656c8d0f7ca6dce68a72acc1e) = CONST 
    0x1e: v1e = GAS 
    0x1f: v1f = DELEGATECALL v1e, v9(0x7a061bd541aa542656c8d0f7ca6dce68a72acc1e), v8, v7, v6, v5
    0x20: v20 = RETURNDATASIZE 
    0x23: RETURNDATACOPY v4, v4, v20
    0x25: v25 = RETURNDATASIZE 
    0x27: v27(0x2b) = CONST 
    0x29: JUMPI v27(0x2b), v1f

    Begin block 0x2a
    prev=[0x0], succ=[]
    =================================
    0x2a: REVERT v4, v25

    Begin block 0x2b
    prev=[0x0], succ=[]
    =================================
    0x2c: RETURN v4, v25

}

