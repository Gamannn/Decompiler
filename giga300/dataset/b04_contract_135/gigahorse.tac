// ---- Gigahorse recovered facts ----
// Contract: b04_contract_135
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x1b, 0x71]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5 = CALLER 
    0x6: v6(0x0) = CONST 
    0xa: MSTORE v6(0x0), v5
    0xb: vb(0x20) = CONST 
    0xf: MSTORE vb(0x20), v6(0x0)
    0x10: v10(0x40) = CONST 
    0x13: v13 = SHA3 v6(0x0), v10(0x40)
    0x14: v14 = SLOAD v13
    0x17: v17 = ISZERO v14
    0x18: v18(0x71) = CONST 
    0x1a: JUMPI v18(0x71), v17

    Begin block 0x1b
    prev=[0x0], succ=[0x4b, 0x4c]
    =================================
    0x1b: v1b = CALLER 
    0x1c: v1c(0x0) = CONST 
    0x20: MSTORE v1c(0x0), v1b
    0x21: v21(0x1) = CONST 
    0x23: v23(0x20) = CONST 
    0x27: MSTORE v23(0x20), v21(0x1)
    0x28: v28(0x40) = CONST 
    0x2c: v2c = SHA3 v1c(0x0), v28(0x40)
    0x2d: v2d = SLOAD v2c
    0x31: MSTORE v23(0x20), v1c(0x0)
    0x34: v34 = SHA3 v1c(0x0), v28(0x40)
    0x35: v35 = SLOAD v34
    0x36: v36(0x170c) = CONST 
    0x3a: v3a = NUMBER 
    0x3b: v3b = SUB v3a, v2d
    0x3d: v3d(0x64) = CONST 
    0x40: v40(0x3) = CONST 
    0x42: v42 = MUL v40(0x3), v35
    0x43: v43 = DIV v42, v3d(0x64)
    0x44: v44 = MUL v43, v3b
    0x46: v46(0x0) = ISZERO v36(0x170c)
    0x47: v47(0x1) = ISZERO v46(0x0)
    0x48: v48(0x4c) = CONST 
    0x4a: JUMPI v48(0x4c), v47(0x1)

    Begin block 0x4b
    prev=[0x1b], succ=[]
    =================================
    0x4b: THROW 

    Begin block 0x4c
    prev=[0x1b], succ=[0x71]
    =================================
    0x4d: v4d(0x40) = CONST 
    0x4f: v4f = MLOAD v4d(0x40)
    0x52: v52 = DIV v44, v36(0x170c)
    0x55: v55 = CALLER 
    0x5b: v5b = ISZERO v52
    0x5c: v5c(0x8fc) = CONST 
    0x5f: v5f = MUL v5c(0x8fc), v5b
    0x63: v63(0x0) = CONST 
    0x6b: v6b = CALL v5f, v55, v52, v4f, v63(0x0), v4f, v63(0x0)
    0x18e: v18e(0x71) = CONST 
    0x1ae: JUMP v18e(0x71)

    Begin block 0x71
    prev=[0x0, 0x4c], succ=[]
    =================================
    0x74: v74 = CALLER 
    0x75: v75(0x0) = CONST 
    0x79: MSTORE v75(0x0), v74
    0x7a: v7a(0x1) = CONST 
    0x7c: v7c(0x20) = CONST 
    0x80: MSTORE v7c(0x20), v7a(0x1)
    0x81: v81(0x40) = CONST 
    0x85: v85 = SHA3 v75(0x0), v81(0x40)
    0x86: v86 = NUMBER 
    0x88: SSTORE v85, v86
    0x8c: MSTORE v7c(0x20), v75(0x0)
    0x8e: v8e = SHA3 v75(0x0), v81(0x40)
    0x90: v90 = SLOAD v8e
    0x91: v91 = CALLVALUE 
    0x92: v92 = ADD v91, v90
    0x94: SSTORE v8e, v92
    0x95: STOP 

}

