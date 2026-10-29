// ---- Gigahorse recovered facts ----
// Contract: b05_contract_150
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x1b, 0x73]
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
    0x18: v18(0x73) = CONST 
    0x1a: JUMPI v18(0x73), v17

    Begin block 0x1b
    prev=[0x0], succ=[0x4d, 0x4e]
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
    0x3d: v3d(0x2710) = CONST 
    0x41: v41(0x13a) = CONST 
    0x44: v44 = MUL v41(0x13a), v35
    0x45: v45 = DIV v44, v3d(0x2710)
    0x46: v46 = MUL v45, v3b
    0x48: v48(0x0) = ISZERO v36(0x170c)
    0x49: v49(0x1) = ISZERO v48(0x0)
    0x4a: v4a(0x4e) = CONST 
    0x4c: JUMPI v4a(0x4e), v49(0x1)

    Begin block 0x4d
    prev=[0x1b], succ=[]
    =================================
    0x4d: THROW 

    Begin block 0x4e
    prev=[0x1b], succ=[0x73]
    =================================
    0x4f: v4f(0x40) = CONST 
    0x51: v51 = MLOAD v4f(0x40)
    0x54: v54 = DIV v46, v36(0x170c)
    0x57: v57 = CALLER 
    0x5d: v5d = ISZERO v54
    0x5e: v5e(0x8fc) = CONST 
    0x61: v61 = MUL v5e(0x8fc), v5d
    0x65: v65(0x0) = CONST 
    0x6d: v6d = CALL v61, v57, v54, v51, v65(0x0), v51, v65(0x0)
    0x228: v228(0x73) = CONST 
    0x248: JUMP v228(0x73)

    Begin block 0x73
    prev=[0x0, 0x4e], succ=[0xac, 0xb5]
    =================================
    0x74: v74(0x40) = CONST 
    0x76: v76 = MLOAD v74(0x40)
    0x77: v77(0x64508a1d8b2ce732ed6b28881398c13995b63d67) = CONST 
    0x8d: v8d(0xa) = CONST 
    0x8f: v8f = CALLVALUE 
    0x90: v90 = DIV v8f, v8d(0xa)
    0x92: v92 = ISZERO v90
    0x93: v93(0x8fc) = CONST 
    0x96: v96 = MUL v93(0x8fc), v92
    0x98: v98(0x0) = CONST 
    0xa0: va0 = CALL v96, v77(0x64508a1d8b2ce732ed6b28881398c13995b63d67), v90, v76, v98(0x0), v76, v98(0x0)
    0xa6: va6 = ISZERO va0
    0xa8: va8 = ISZERO va6
    0xa9: va9(0xb5) = CONST 
    0xab: JUMPI va9(0xb5), va8

    Begin block 0xac
    prev=[0x73], succ=[]
    =================================
    0xac: vac = RETURNDATASIZE 
    0xad: vad(0x0) = CONST 
    0xb0: RETURNDATACOPY vad(0x0), vad(0x0), vac
    0xb1: vb1 = RETURNDATASIZE 
    0xb2: vb2(0x0) = CONST 
    0xb4: REVERT vb2(0x0), vb1

    Begin block 0xb5
    prev=[0x73], succ=[]
    =================================
    0xb8: vb8 = CALLER 
    0xb9: vb9(0x0) = CONST 
    0xbd: MSTORE vb9(0x0), vb8
    0xbe: vbe(0x1) = CONST 
    0xc0: vc0(0x20) = CONST 
    0xc4: MSTORE vc0(0x20), vbe(0x1)
    0xc5: vc5(0x40) = CONST 
    0xc9: vc9 = SHA3 vb9(0x0), vc5(0x40)
    0xca: vca = NUMBER 
    0xcc: SSTORE vc9, vca
    0xd0: MSTORE vc0(0x20), vb9(0x0)
    0xd2: vd2 = SHA3 vb9(0x0), vc5(0x40)
    0xd4: vd4 = SLOAD vd2
    0xd5: vd5 = CALLVALUE 
    0xd6: vd6 = ADD vd5, vd4
    0xd8: SSTORE vd2, vd6
    0xda: STOP 

}

