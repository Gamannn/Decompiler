// ---- Gigahorse recovered facts ----
// Contract: b05_contract_033
// Public functions (3):
//   atBlock(address)  [0x8aac1362]
//   fallback()  [0x00000000]
//   invested(address)  [0x66b3f6bf]
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2d8c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xf8c: vf8c(0x2d8c) = CONST 
    0xfac: JUMPI vf8c(0x2d8c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x378c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x66b3f6bf) = CONST 
    0x3b: v3b = EQ v34, v35(0x66b3f6bf)
    0x198c: v198c(0x378c) = CONST 
    0x19ac: JUMPI v198c(0x378c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x2d8c, 0x418c]
    =================================
    0x41: v41(0x8aac1362) = CONST 
    0x46: v46 = EQ v41(0x8aac1362), v34
    0x238c: v238c(0x418c) = CONST 
    0x23ac: JUMPI v238c(0x418c), v46

    Begin block 0x2d8c
    prev=[0x0, 0x40], succ=[]
    =================================
    0x2dac: v2dac(0x4b) = CONST 
    0x2dcc: CALLPRIVATE v2dac(0x4b)

    Begin block 0x418c
    prev=[0x40], succ=[]
    =================================
    0x41ac: v41ac(0x138) = CONST 
    0x41cc: CALLPRIVATE v41ac(0x138)

    Begin block 0x378c
    prev=[0xd], succ=[]
    =================================
    0x37ac: v37ac(0xf8) = CONST 
    0x37cc: CALLPRIVATE v37ac(0xf8)

}

function atBlock(address)() public {
    Begin block 0x138
    prev=[], succ=[0x140, 0x144]
    =================================
    0x139: v139 = CALLVALUE 
    0x13b: v13b = ISZERO v139
    0x13c: v13c(0x144) = CONST 
    0x13f: JUMPI v13c(0x144), v13b

    Begin block 0x140
    prev=[0x138], succ=[]
    =================================
    0x140: v140(0x0) = CONST 
    0x143: REVERT v140(0x0), v140(0x0)

    Begin block 0x144
    prev=[0x138], succ=[0x178]
    =================================
    0x146: v146(0x7a5) = CONST 
    0x149: v149(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e: v15e(0x4) = CONST 
    0x160: v160 = CALLDATALOAD v15e(0x4)
    0x161: v161 = AND v160, v149(0xffffffffffffffffffffffffffffffffffffffff)
    0x162: v162(0x178) = CONST 
    0x165: JUMP v162(0x178)

    Begin block 0x178
    prev=[0x144], succ=[0x7a5]
    =================================
    0x179: v179(0x1) = CONST 
    0x17b: v17b(0x20) = CONST 
    0x17d: MSTORE v17b(0x20), v179(0x1)
    0x17e: v17e(0x0) = CONST 
    0x182: MSTORE v17e(0x0), v161
    0x183: v183(0x40) = CONST 
    0x186: v186 = SHA3 v17e(0x0), v183(0x40)
    0x187: v187 = SLOAD v186
    0x189: JUMP v146(0x7a5)

    Begin block 0x7a5
    prev=[0x178], succ=[]
    =================================
    0x7a6: v7a6(0x40) = CONST 
    0x7a9: v7a9 = MLOAD v7a6(0x40)
    0x7ac: MSTORE v7a9, v187
    0x7ad: v7ad = MLOAD v7a6(0x40)
    0x7b1: v7b1 = SUB v7a9, v7ad
    0x7b2: v7b2(0x20) = CONST 
    0x7b4: v7b4 = ADD v7b2(0x20), v7b1
    0x7b6: RETURN v7ad, v7b4

}

function fallback()() public {
    Begin block 0x4b
    prev=[], succ=[0x61, 0xd4]
    =================================
    0x4c: v4c = CALLER 
    0x4d: v4d(0x0) = CONST 
    0x51: MSTORE v4d(0x0), v4c
    0x52: v52(0x20) = CONST 
    0x56: MSTORE v52(0x20), v4d(0x0)
    0x57: v57(0x40) = CONST 
    0x5a: v5a = SHA3 v4d(0x0), v57(0x40)
    0x5b: v5b = SLOAD v5a
    0x5c: v5c = ISZERO v5b
    0x5d: v5d(0xd4) = CONST 
    0x60: JUMPI v5d(0xd4), v5c

    Begin block 0x61
    prev=[0x4b], succ=[0x9f, 0xa0]
    =================================
    0x61: v61 = CALLER 
    0x62: v62(0x0) = CONST 
    0x66: MSTORE v62(0x0), v61
    0x67: v67(0x1) = CONST 
    0x69: v69(0x20) = CONST 
    0x6d: MSTORE v69(0x20), v67(0x1)
    0x6e: v6e(0x40) = CONST 
    0x72: v72 = SHA3 v62(0x0), v6e(0x40)
    0x73: v73 = SLOAD v72
    0x77: MSTORE v69(0x20), v62(0x0)
    0x7a: v7a = SHA3 v62(0x0), v6e(0x40)
    0x7b: v7b = SLOAD v7a
    0x7c: v7c(0x1770) = CONST 
    0x80: v80 = NUMBER 
    0x81: v81 = SUB v80, v73
    0x83: v83(0x64) = CONST 
    0x86: v86(0x2) = CONST 
    0x88: v88(0x5dc) = CONST 
    0x8b: v8b = ADDRESS 
    0x8c: v8c = BALANCE v8b
    0x8d: v8d = DIV v8c, v88(0x5dc)
    0x8e: v8e(0x190) = CONST 
    0x92: v92 = DIV v7b, v8e(0x190)
    0x93: v93 = ADD v92, v8d
    0x94: v94 = ADD v93, v86(0x2)
    0x95: v95 = MUL v94, v7b
    0x96: v96 = DIV v95, v83(0x64)
    0x97: v97 = MUL v96, v81
    0x99: v99(0x0) = ISZERO v7c(0x1770)
    0x9a: v9a(0x1) = ISZERO v99(0x0)
    0x9b: v9b(0xa0) = CONST 
    0x9e: JUMPI v9b(0xa0), v9a(0x1)

    Begin block 0x9f
    prev=[0x61], succ=[]
    =================================
    0x9f: THROW 

    Begin block 0xa0
    prev=[0x61], succ=[0xc9, 0xd2]
    =================================
    0xa1: va1(0x40) = CONST 
    0xa3: va3 = MLOAD va1(0x40)
    0xa6: va6 = DIV v97, v7c(0x1770)
    0xa9: va9 = CALLER 
    0xac: vac = ISZERO va6
    0xad: vad(0x8fc) = CONST 
    0xb0: vb0 = MUL vad(0x8fc), vac
    0xb4: vb4(0x0) = CONST 
    0xbc: vbc = CALL vb0, va9, va6, va3, vb4(0x0), va3, vb4(0x0)
    0xc2: vc2 = ISZERO vbc
    0xc4: vc4 = ISZERO vc2
    0xc5: vc5(0xd2) = CONST 
    0xc8: JUMPI vc5(0xd2), vc4

    Begin block 0xc9
    prev=[0xa0], succ=[]
    =================================
    0xc9: vc9 = RETURNDATASIZE 
    0xca: vca(0x0) = CONST 
    0xcd: RETURNDATACOPY vca(0x0), vca(0x0), vc9
    0xce: vce = RETURNDATASIZE 
    0xcf: vcf(0x0) = CONST 
    0xd1: REVERT vcf(0x0), vce

    Begin block 0xd2
    prev=[0xa0], succ=[0xd4]
    =================================
    0x38a: v38a(0xd4) = CONST 
    0x3aa: JUMP v38a(0xd4)

    Begin block 0xd4
    prev=[0x4b, 0xd2], succ=[]
    =================================
    0xd6: vd6 = CALLER 
    0xd7: vd7(0x0) = CONST 
    0xdb: MSTORE vd7(0x0), vd6
    0xdc: vdc(0x1) = CONST 
    0xde: vde(0x20) = CONST 
    0xe2: MSTORE vde(0x20), vdc(0x1)
    0xe3: ve3(0x40) = CONST 
    0xe7: ve7 = SHA3 vd7(0x0), ve3(0x40)
    0xe8: ve8 = NUMBER 
    0xea: SSTORE ve7, ve8
    0xee: MSTORE vde(0x20), vd7(0x0)
    0xf0: vf0 = SHA3 vd7(0x0), ve3(0x40)
    0xf2: vf2 = SLOAD vf0
    0xf3: vf3 = CALLVALUE 
    0xf4: vf4 = ADD vf3, vf2
    0xf6: SSTORE vf0, vf4
    0xf7: STOP 

}

function invested(address)() public {
    Begin block 0xf8
    prev=[], succ=[0x100, 0x104]
    =================================
    0xf9: vf9 = CALLVALUE 
    0xfb: vfb = ISZERO vf9
    0xfc: vfc(0x104) = CONST 
    0xff: JUMPI vfc(0x104), vfb

    Begin block 0x100
    prev=[0xf8], succ=[]
    =================================
    0x100: v100(0x0) = CONST 
    0x103: REVERT v100(0x0), v100(0x0)

    Begin block 0x104
    prev=[0xf8], succ=[0x166]
    =================================
    0x106: v106(0x774) = CONST 
    0x109: v109(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e: v11e(0x4) = CONST 
    0x120: v120 = CALLDATALOAD v11e(0x4)
    0x121: v121 = AND v120, v109(0xffffffffffffffffffffffffffffffffffffffff)
    0x122: v122(0x166) = CONST 
    0x125: JUMP v122(0x166)

    Begin block 0x166
    prev=[0x104], succ=[0x774]
    =================================
    0x167: v167(0x0) = CONST 
    0x169: v169(0x20) = CONST 
    0x16d: MSTORE v169(0x20), v167(0x0)
    0x170: MSTORE v167(0x0), v121
    0x171: v171(0x40) = CONST 
    0x174: v174 = SHA3 v167(0x0), v171(0x40)
    0x175: v175 = SLOAD v174
    0x177: JUMP v106(0x774)

    Begin block 0x774
    prev=[0x166], succ=[]
    =================================
    0x775: v775(0x40) = CONST 
    0x778: v778 = MLOAD v775(0x40)
    0x77b: MSTORE v778, v175
    0x77c: v77c = MLOAD v775(0x40)
    0x780: v780 = SUB v778, v77c
    0x781: v781(0x20) = CONST 
    0x783: v783 = ADD v781(0x20), v780
    0x785: RETURN v77c, v783

}

