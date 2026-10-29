// ---- Gigahorse recovered facts ----
// Contract: pd_wormhole_arbitrum_0x0b240214
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (1 entries):
//   slot 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc, bytes 0-19, width 20 bytes (address-sized)   [stor0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xa, 0x13]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5 = CALLDATASIZE 
    0x6: v6(0x13) = CONST 
    0x9: JUMPI v6(0x13), v5

    Begin block 0xa
    prev=[0x0], succ=[0x17]
    =================================
    0xa: va(0x5b3c) = CONST 
    0xd: vd(0x17) = CONST 
    0x10: JUMP vd(0x17)

    Begin block 0x17
    prev=[0xa, 0x13], succ=[0x22]
    =================================
    0x18: v18(0x27) = CONST 
    0x1b: v1b(0x22) = CONST 
    0x1e: v1e(0x5e) = CONST 
    0x21: v21_0 = CALLPRIVATE v1e(0x5e), v1b(0x22)

    Begin block 0x22
    prev=[0x17], succ=[0x96]
    =================================
    0x23: v23(0x96) = CONST 
    0x26: JUMP v23(0x96)

    Begin block 0x96
    prev=[0x22], succ=[0xb1, 0xb5]
    =================================
    0x97: v97 = CALLDATASIZE 
    0x98: v98(0x0) = CONST 
    0x9b: CALLDATACOPY v98(0x0), v98(0x0), v97
    0x9c: v9c(0x0) = CONST 
    0x9f: v9f = CALLDATASIZE 
    0xa0: va0(0x0) = CONST 
    0xa3: va3 = GAS 
    0xa4: va4 = DELEGATECALL va3, v21_0, va0(0x0), v9f, v9c(0x0), v9c(0x0)
    0xa5: va5 = RETURNDATASIZE 
    0xa6: va6(0x0) = CONST 
    0xa9: RETURNDATACOPY va6(0x0), va6(0x0), va5
    0xac: vac = ISZERO va4
    0xad: vad(0xb5) = CONST 
    0xb0: JUMPI vad(0xb5), vac

    Begin block 0xb1
    prev=[0x96], succ=[]
    =================================
    0xb1: vb1 = RETURNDATASIZE 
    0xb2: vb2(0x0) = CONST 
    0xb4: RETURN vb2(0x0), vb1

    Begin block 0xb5
    prev=[0x96], succ=[]
    =================================
    0xb6: vb6 = RETURNDATASIZE 
    0xb7: vb7(0x0) = CONST 
    0xb9: REVERT vb7(0x0), vb6

    Begin block 0x13
    prev=[0x0], succ=[0x17]
    =================================
    0x14: v14(0x5b5d) = CONST 
    0x56e: v56e(0x17) = CONST 
    0x58e: JUMP v56e(0x17)

}

function 0x5e(v5earg0) private {
    Begin block 0x5e
    prev=[], succ=[0x91]
    =================================
    0x5f: v5f(0x0) = CONST 
    0x61: v61(0x91) = CONST 
    0x64: v64(0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc) = CONST 
    0x85: v85 = SLOAD v64(0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc)
    0x86: v86(0x1) = CONST 
    0x88: v88(0x1) = CONST 
    0x8a: v8a(0xa0) = CONST 
    0x8c: v8c(0x10000000000000000000000000000000000000000) = SHL v8a(0xa0), v88(0x1)
    0x8d: v8d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c(0x10000000000000000000000000000000000000000), v86(0x1)
    0x8e: v8e = AND v8d(0xffffffffffffffffffffffffffffffffffffffff), v85
    0x90: JUMP v61(0x91)

    Begin block 0x91
    prev=[0x5e], succ=[]
    =================================
    0x95: RETURNPRIVATE v5earg0, v8e

}

