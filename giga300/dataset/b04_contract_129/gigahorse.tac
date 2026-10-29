// ---- Gigahorse recovered facts ----
// Contract: b04_contract_129
// Public functions (3):
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   send(address,uint256)  [0xd0679d34]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (1):
//   send(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x22e0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4e0: v4e0(0x22e0) = CONST 
    0x500: JUMPI v4e0(0x22e0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3b, 0x2ce0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x31: v31(0x12065fe0) = CONST 
    0x36: v36 = EQ v31(0x12065fe0), v2f
    0xee0: vee0(0x2ce0) = CONST 
    0xf00: JUMPI vee0(0x2ce0), v36

    Begin block 0x3b
    prev=[0xd], succ=[0x22e0, 0x36e0]
    =================================
    0x3c: v3c(0xd0679d34) = CONST 
    0x41: v41 = EQ v3c(0xd0679d34), v2f
    0x18e0: v18e0(0x36e0) = CONST 
    0x1900: JUMPI v18e0(0x36e0), v41

    Begin block 0x22e0
    prev=[0x0, 0x3b], succ=[]
    =================================
    0x2300: v2300(0x46) = CONST 
    0x2320: CALLPRIVATE v2300(0x46)

    Begin block 0x36e0
    prev=[0x3b], succ=[]
    =================================
    0x3700: v3700(0xaa) = CONST 
    0x3720: CALLPRIVATE v3700(0xaa)

    Begin block 0x2ce0
    prev=[0xd], succ=[]
    =================================
    0x2d00: v2d00(0x7f) = CONST 
    0x2d20: CALLPRIVATE v2d00(0x7f)

}

function fallback()() public {
    Begin block 0x46
    prev=[], succ=[]
    =================================
    0x47: v47(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426) = CONST 
    0x68: v68 = CALLVALUE 
    0x69: v69(0x40) = CONST 
    0x6b: v6b = MLOAD v69(0x40)
    0x6f: MSTORE v6b, v68
    0x70: v70(0x20) = CONST 
    0x72: v72 = ADD v70(0x20), v6b
    0x76: v76(0x40) = CONST 
    0x78: v78 = MLOAD v76(0x40)
    0x7b: v7b = SUB v72, v78
    0x7d: LOG1 v78, v7b, v47(0x4d6ce1e535dbade1c23defba91e23b8f791ce5edc0cc320257a2b364e4e38426)
    0x7e: STOP 

}

function getBalance()() public {
    Begin block 0x7f
    prev=[], succ=[0x87, 0x8b]
    =================================
    0x80: v80 = CALLVALUE 
    0x82: v82 = ISZERO v80
    0x83: v83(0x8b) = CONST 
    0x86: JUMPI v83(0x8b), v82

    Begin block 0x87
    prev=[0x7f], succ=[]
    =================================
    0x87: v87(0x0) = CONST 
    0x8a: REVERT v87(0x0), v87(0x0)

    Begin block 0x8b
    prev=[0x7f], succ=[0x105]
    =================================
    0x8d: v8d(0x94) = CONST 
    0x90: v90(0x105) = CONST 
    0x93: JUMP v90(0x105)

    Begin block 0x105
    prev=[0x8b], succ=[0x94]
    =================================
    0x106: v106(0x0) = CONST 
    0x108: v108 = ADDRESS 
    0x109: v109(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e: v11e = AND v109(0xffffffffffffffffffffffffffffffffffffffff), v108
    0x11f: v11f = BALANCE v11e
    0x123: JUMP v8d(0x94)

    Begin block 0x94
    prev=[0x105], succ=[]
    =================================
    0x95: v95(0x40) = CONST 
    0x97: v97 = MLOAD v95(0x40)
    0x9b: MSTORE v97, v11f
    0x9c: v9c(0x20) = CONST 
    0x9e: v9e = ADD v9c(0x20), v97
    0xa2: va2(0x40) = CONST 
    0xa4: va4 = MLOAD va2(0x40)
    0xa7: va7 = SUB v9e, va4
    0xa9: RETURN va4, va7

}

function send(address,uint256)() public {
    Begin block 0xaa
    prev=[], succ=[0xb2, 0xb6]
    =================================
    0xab: vab = CALLVALUE 
    0xad: vad = ISZERO vab
    0xae: vae(0xb6) = CONST 
    0xb1: JUMPI vae(0xb6), vad

    Begin block 0xb2
    prev=[0xaa], succ=[]
    =================================
    0xb2: vb2(0x0) = CONST 
    0xb5: REVERT vb2(0x0), vb2(0x0)

    Begin block 0xb6
    prev=[0xaa], succ=[0xc9, 0xcd]
    =================================
    0xb8: vb8(0x103) = CONST 
    0xbb: vbb(0x4) = CONST 
    0xbe: vbe = CALLDATASIZE 
    0xbf: vbf = SUB vbe, vbb(0x4)
    0xc0: vc0(0x40) = CONST 
    0xc3: vc3 = LT vbf, vc0(0x40)
    0xc4: vc4 = ISZERO vc3
    0xc5: vc5(0xcd) = CONST 
    0xc8: JUMPI vc5(0xcd), vc4

    Begin block 0xc9
    prev=[0xb6], succ=[]
    =================================
    0xc9: vc9(0x0) = CONST 
    0xcc: REVERT vc9(0x0), vc9(0x0)

    Begin block 0xcd
    prev=[0xb6], succ=[0x124]
    =================================
    0xcf: vcf = ADD vbb(0x4), vbf
    0xd3: vd3 = CALLDATALOAD vbb(0x4)
    0xd4: vd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9: ve9 = AND vd4(0xffffffffffffffffffffffffffffffffffffffff), vd3
    0xeb: veb(0x20) = CONST 
    0xed: ved = ADD veb(0x20), vbb(0x4)
    0xf3: vf3 = CALLDATALOAD ved
    0xf5: vf5(0x20) = CONST 
    0xf7: vf7 = ADD vf5(0x20), ved
    0xff: vff(0x124) = CONST 
    0x102: JUMP vff(0x124)

    Begin block 0x124
    prev=[0xcd], succ=[0x17b, 0x17f]
    =================================
    0x125: v125(0x0) = CONST 
    0x129: v129 = SLOAD v125(0x0)
    0x12b: v12b(0x100) = CONST 
    0x12e: v12e(0x1) = EXP v12b(0x100), v125(0x0)
    0x130: v130 = DIV v129, v12e(0x1)
    0x131: v131(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146: v146 = AND v131(0xffffffffffffffffffffffffffffffffffffffff), v130
    0x147: v147(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c: v15c = AND v147(0xffffffffffffffffffffffffffffffffffffffff), v146
    0x15d: v15d = CALLER 
    0x15e: v15e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173: v173 = AND v15e(0xffffffffffffffffffffffffffffffffffffffff), v15d
    0x174: v174 = EQ v173, v15c
    0x175: v175 = ISZERO v174
    0x176: v176 = ISZERO v175
    0x177: v177(0x17f) = CONST 
    0x17a: JUMPI v177(0x17f), v176

    Begin block 0x17b
    prev=[0x124], succ=[]
    =================================
    0x17b: v17b(0x0) = CONST 
    0x17e: REVERT v17b(0x0), v17b(0x0)

    Begin block 0x17f
    prev=[0x124], succ=[0x1bc, 0x1c5]
    =================================
    0x181: v181(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x196: v196 = AND v181(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x197: v197(0x8fc) = CONST 
    0x19d: v19d = ISZERO vf3
    0x19e: v19e = MUL v19d, v197(0x8fc)
    0x1a0: v1a0(0x40) = CONST 
    0x1a2: v1a2 = MLOAD v1a0(0x40)
    0x1a3: v1a3(0x0) = CONST 
    0x1a5: v1a5(0x40) = CONST 
    0x1a7: v1a7 = MLOAD v1a5(0x40)
    0x1aa: v1aa = SUB v1a2, v1a7
    0x1af: v1af = CALL v19e, v196, vf3, v1a7, v1aa, v1a7, v1a3(0x0)
    0x1b5: v1b5 = ISZERO v1af
    0x1b7: v1b7 = ISZERO v1b5
    0x1b8: v1b8(0x1c5) = CONST 
    0x1bb: JUMPI v1b8(0x1c5), v1b7

    Begin block 0x1bc
    prev=[0x17f], succ=[]
    =================================
    0x1bc: v1bc = RETURNDATASIZE 
    0x1bd: v1bd(0x0) = CONST 
    0x1c0: RETURNDATACOPY v1bd(0x0), v1bd(0x0), v1bc
    0x1c1: v1c1 = RETURNDATASIZE 
    0x1c2: v1c2(0x0) = CONST 
    0x1c4: REVERT v1c2(0x0), v1c1

    Begin block 0x1c5
    prev=[0x17f], succ=[0x103]
    =================================
    0x1c7: v1c7(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2) = CONST 
    0x1ea: v1ea(0x40) = CONST 
    0x1ec: v1ec = MLOAD v1ea(0x40)
    0x1ef: v1ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x204: v204 = AND v1ef(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x205: v205(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21a: v21a = AND v205(0xffffffffffffffffffffffffffffffffffffffff), v204
    0x21c: MSTORE v1ec, v21a
    0x21d: v21d(0x20) = CONST 
    0x21f: v21f = ADD v21d(0x20), v1ec
    0x222: MSTORE v21f, vf3
    0x223: v223(0x20) = CONST 
    0x225: v225 = ADD v223(0x20), v21f
    0x22a: v22a(0x40) = CONST 
    0x22c: v22c = MLOAD v22a(0x40)
    0x22f: v22f = SUB v225, v22c
    0x231: LOG1 v22c, v22f, v1c7(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2)
    0x234: JUMP vb8(0x103)

    Begin block 0x103
    prev=[0x1c5], succ=[]
    =================================
    0x104: STOP 

}

