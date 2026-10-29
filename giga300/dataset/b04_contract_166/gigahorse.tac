// ---- Gigahorse recovered facts ----
// Contract: b04_contract_166
// Public functions (2):
//   destroy()  [0x83197ef0]
//   fallback()  [0x00000000]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (1):
//   destroy() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x16c0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2c0: v2c0(0x16c0) = CONST 
    0x2e0: JUMPI v2c0(0x16c0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x16c0, 0x20c0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x83197ef0) = CONST 
    0x3c: v3c = EQ v37(0x83197ef0), v35
    0xcc0: vcc0(0x20c0) = CONST 
    0xce0: JUMPI vcc0(0x20c0), v3c

    Begin block 0x16c0
    prev=[0x0, 0xd], succ=[]
    =================================
    0x16e0: v16e0(0x41) = CONST 
    0x1700: CALLPRIVATE v16e0(0x41)

    Begin block 0x20c0
    prev=[0xd], succ=[]
    =================================
    0x20e0: v20e0(0x8f) = CONST 
    0x2100: CALLPRIVATE v20e0(0x8f)

}

function fallback()() public {
    Begin block 0x41
    prev=[], succ=[]
    =================================
    0x42: v42(0x0) = CONST 
    0x45: v45(0x3) = CONST 
    0x49: v49(0x0) = CONST 
    0x4b: v4b(0x1e) = CONST 
    0x51: v51(0x21) = ADD v45(0x3), v4b(0x1e)
    0x54: v54(0xd7fcf6e2749eeb544ea744c050b5e2daef4cb38156e5c217a0a12afafa033bc8) = CONST 
    0x76: v76(0x40) = CONST 
    0x78: v78 = MLOAD v76(0x40)
    0x7c: MSTORE v78, v51(0x21)
    0x7d: v7d(0x20) = CONST 
    0x7f: v7f = ADD v7d(0x20), v78
    0x83: v83(0x40) = CONST 
    0x85: v85 = MLOAD v83(0x40)
    0x88: v88 = SUB v7f, v85
    0x8a: LOG1 v85, v88, v54(0xd7fcf6e2749eeb544ea744c050b5e2daef4cb38156e5c217a0a12afafa033bc8)
    0x8e: STOP 

}

function destroy()() public {
    Begin block 0x8f
    prev=[], succ=[0x97, 0x9b]
    =================================
    0x90: v90 = CALLVALUE 
    0x92: v92 = ISZERO v90
    0x93: v93(0x9b) = CONST 
    0x96: JUMPI v93(0x9b), v92

    Begin block 0x97
    prev=[0x8f], succ=[]
    =================================
    0x97: v97(0x0) = CONST 
    0x9a: REVERT v97(0x0), v97(0x0)

    Begin block 0x9b
    prev=[0x8f], succ=[0xa6]
    =================================
    0x9d: v9d(0xa4) = CONST 
    0xa0: va0(0xa6) = CONST 
    0xa3: JUMP va0(0xa6)

    Begin block 0xa6
    prev=[0x9b], succ=[0xfd, 0x101]
    =================================
    0xa7: va7(0x0) = CONST 
    0xab: vab = SLOAD va7(0x0)
    0xad: vad(0x100) = CONST 
    0xb0: vb0(0x1) = EXP vad(0x100), va7(0x0)
    0xb2: vb2 = DIV vab, vb0(0x1)
    0xb3: vb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8: vc8 = AND vb3(0xffffffffffffffffffffffffffffffffffffffff), vb2
    0xc9: vc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde: vde = AND vc9(0xffffffffffffffffffffffffffffffffffffffff), vc8
    0xdf: vdf = CALLER 
    0xe0: ve0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5: vf5 = AND ve0(0xffffffffffffffffffffffffffffffffffffffff), vdf
    0xf6: vf6 = EQ vf5, vde
    0xf7: vf7 = ISZERO vf6
    0xf8: vf8 = ISZERO vf7
    0xf9: vf9(0x101) = CONST 
    0xfc: JUMPI vf9(0x101), vf8

    Begin block 0xfd
    prev=[0xa6], succ=[]
    =================================
    0xfd: vfd(0x0) = CONST 
    0x100: REVERT vfd(0x0), vfd(0x0)

    Begin block 0x101
    prev=[0xa6], succ=[]
    =================================
    0x102: v102(0x0) = CONST 
    0x106: v106 = SLOAD v102(0x0)
    0x108: v108(0x100) = CONST 
    0x10b: v10b(0x1) = EXP v108(0x100), v102(0x0)
    0x10d: v10d = DIV v106, v10b(0x1)
    0x10e: v10e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123: v123 = AND v10e(0xffffffffffffffffffffffffffffffffffffffff), v10d
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139: v139 = AND v124(0xffffffffffffffffffffffffffffffffffffffff), v123
    0x13a: SELFDESTRUCT v139

}

