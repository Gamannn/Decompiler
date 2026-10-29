// ---- Gigahorse recovered facts ----
// Contract: b05_contract_002
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage: none recovered
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x96]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x0) = CONST 
    0x7: v7 = CALLVALUE 
    0x8: v8 = ISZERO v7
    0x9: v9 = ISZERO v8
    0xa: va(0x96) = CONST 
    0xc: JUMPI va(0x96), v9

    Begin block 0xd
    prev=[0x0], succ=[0x4a, 0x53]
    =================================
    0xe: ve(0x40) = CONST 
    0x10: v10 = MLOAD ve(0x40)
    0x11: v11(0x2) = CONST 
    0x13: v13 = ADDRESS 
    0x14: v14 = BALANCE v13
    0x15: v15 = DIV v14, v11(0x2)
    0x17: v17(0x6b6e4b338b4d5f7d847dab5492106751c57b7ff0) = CONST 
    0x2d: v2d(0x8fc) = CONST 
    0x31: v31 = ISZERO v15
    0x32: v32 = MUL v31, v2d(0x8fc)
    0x36: v36(0x0) = CONST 
    0x3e: v3e = CALL v32, v17(0x6b6e4b338b4d5f7d847dab5492106751c57b7ff0), v15, v10, v36(0x0), v10, v36(0x0)
    0x44: v44 = ISZERO v3e
    0x46: v46 = ISZERO v44
    0x47: v47(0x53) = CONST 
    0x49: JUMPI v47(0x53), v46

    Begin block 0x4a
    prev=[0xd], succ=[]
    =================================
    0x4a: v4a = RETURNDATASIZE 
    0x4b: v4b(0x0) = CONST 
    0x4e: RETURNDATACOPY v4b(0x0), v4b(0x0), v4a
    0x4f: v4f = RETURNDATASIZE 
    0x50: v50(0x0) = CONST 
    0x52: REVERT v50(0x0), v4f

    Begin block 0x53
    prev=[0xd], succ=[0x8b, 0x94]
    =================================
    0x55: v55(0x40) = CONST 
    0x57: v57 = MLOAD v55(0x40)
    0x58: v58(0xe09f3630663b6b86e82d750b00206f8f8c6f8ad4) = CONST 
    0x6f: v6f = ISZERO v15
    0x70: v70(0x8fc) = CONST 
    0x73: v73 = MUL v70(0x8fc), v6f
    0x77: v77(0x0) = CONST 
    0x7f: v7f = CALL v73, v58(0xe09f3630663b6b86e82d750b00206f8f8c6f8ad4), v15, v57, v77(0x0), v57, v77(0x0)
    0x85: v85 = ISZERO v7f
    0x87: v87 = ISZERO v85
    0x88: v88(0x94) = CONST 
    0x8a: JUMPI v88(0x94), v87

    Begin block 0x8b
    prev=[0x53], succ=[]
    =================================
    0x8b: v8b = RETURNDATASIZE 
    0x8c: v8c(0x0) = CONST 
    0x8f: RETURNDATACOPY v8c(0x0), v8c(0x0), v8b
    0x90: v90 = RETURNDATASIZE 
    0x91: v91(0x0) = CONST 
    0x93: REVERT v91(0x0), v90

    Begin block 0x94
    prev=[0x53], succ=[0x96]
    =================================
    0x1a8: v1a8(0x96) = CONST 
    0x1c8: JUMP v1a8(0x96)

    Begin block 0x96
    prev=[0x0, 0x94], succ=[]
    =================================
    0x98: STOP 

}

