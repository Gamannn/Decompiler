// ---- Gigahorse recovered facts ----
// Contract: b05_contract_192
// Public functions (3):
//   currentInvestment()  [0xb2667cd0]
//   currentInvestor()  [0x523e27d4]
//   fallback()  [0x00000000]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x21c4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3c4: v3c4(0x21c4) = CONST 
    0x3e4: JUMPI v3c4(0x21c4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2bc4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x523e27d4) = CONST 
    0x3c: v3c = EQ v37(0x523e27d4), v35
    0xdc4: vdc4(0x2bc4) = CONST 
    0xde4: JUMPI vdc4(0x2bc4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x21c4, 0x35c4]
    =================================
    0x42: v42(0xb2667cd0) = CONST 
    0x47: v47 = EQ v42(0xb2667cd0), v35
    0x17c4: v17c4(0x35c4) = CONST 
    0x17e4: JUMPI v17c4(0x35c4), v47

    Begin block 0x21c4
    prev=[0x0, 0x41], succ=[]
    =================================
    0x21e4: v21e4(0x4c) = CONST 
    0x2204: CALLPRIVATE v21e4(0x4c)

    Begin block 0x35c4
    prev=[0x41], succ=[]
    =================================
    0x35e4: v35e4(0x153) = CONST 
    0x3604: CALLPRIVATE v35e4(0x153)

    Begin block 0x2bc4
    prev=[0xd], succ=[]
    =================================
    0x2be4: v2be4(0xfe) = CONST 
    0x2c04: CALLPRIVATE v2be4(0xfe)

}

function currentInvestment()() public {
    Begin block 0x153
    prev=[], succ=[0x15a, 0x15e]
    =================================
    0x154: v154 = CALLVALUE 
    0x155: v155 = ISZERO v154
    0x156: v156(0x15e) = CONST 
    0x159: JUMPI v156(0x15e), v155

    Begin block 0x15a
    prev=[0x153], succ=[]
    =================================
    0x15a: v15a(0x0) = CONST 
    0x15d: REVERT v15a(0x0), v15a(0x0)

    Begin block 0x15e
    prev=[0x153], succ=[0x1a1]
    =================================
    0x15f: v15f(0x166) = CONST 
    0x162: v162(0x1a1) = CONST 
    0x165: JUMP v162(0x1a1)

    Begin block 0x1a1
    prev=[0x15e], succ=[0x166]
    =================================
    0x1a2: v1a2(0x1) = CONST 
    0x1a4: v1a4 = SLOAD v1a2(0x1)
    0x1a6: JUMP v15f(0x166)

    Begin block 0x166
    prev=[0x1a1], succ=[]
    =================================
    0x167: v167(0x40) = CONST 
    0x169: v169 = MLOAD v167(0x40)
    0x16d: MSTORE v169, v1a4
    0x16e: v16e(0x20) = CONST 
    0x170: v170 = ADD v16e(0x20), v169
    0x174: v174(0x40) = CONST 
    0x176: v176 = MLOAD v174(0x40)
    0x179: v179 = SUB v170, v176
    0x17b: RETURN v176, v179

}

function fallback()() public {
    Begin block 0x4c
    prev=[], succ=[0x58, 0x5c]
    =================================
    0x4d: v4d(0x1) = CONST 
    0x4f: v4f = SLOAD v4d(0x1)
    0x50: v50 = CALLVALUE 
    0x51: v51 = GT v50, v4f
    0x52: v52 = ISZERO v51
    0x53: v53 = ISZERO v52
    0x54: v54(0x5c) = CONST 
    0x57: JUMPI v54(0x5c), v53

    Begin block 0x58
    prev=[0x4c], succ=[]
    =================================
    0x58: v58(0x0) = CONST 
    0x5b: REVERT v58(0x0), v58(0x0)

    Begin block 0x5c
    prev=[0x4c], succ=[]
    =================================
    0x5d: v5d(0x0) = CONST 
    0x61: v61 = SLOAD v5d(0x0)
    0x63: v63(0x100) = CONST 
    0x66: v66(0x1) = EXP v63(0x100), v5d(0x0)
    0x68: v68 = DIV v61, v66(0x1)
    0x69: v69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e: v7e = AND v69(0xffffffffffffffffffffffffffffffffffffffff), v68
    0x7f: v7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94: v94 = AND v7f(0xffffffffffffffffffffffffffffffffffffffff), v7e
    0x95: v95(0x8fc) = CONST 
    0x98: v98(0x1) = CONST 
    0x9a: v9a = SLOAD v98(0x1)
    0x9d: v9d = ISZERO v9a
    0x9e: v9e = MUL v9d, v95(0x8fc)
    0xa0: va0(0x40) = CONST 
    0xa2: va2 = MLOAD va0(0x40)
    0xa3: va3(0x0) = CONST 
    0xa5: va5(0x40) = CONST 
    0xa7: va7 = MLOAD va5(0x40)
    0xaa: vaa = SUB va2, va7
    0xaf: vaf = CALL v9e, v94, v9a, va7, vaa, va7, va3(0x0)
    0xb6: vb6 = CALLER 
    0xb7: vb7(0x0) = CONST 
    0xba: vba(0x100) = CONST 
    0xbd: vbd(0x1) = EXP vba(0x100), vb7(0x0)
    0xbf: vbf = SLOAD vb7(0x0)
    0xc1: vc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6: vd6(0xffffffffffffffffffffffffffffffffffffffff) = MUL vc1(0xffffffffffffffffffffffffffffffffffffffff), vbd(0x1)
    0xd7: vd7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd6(0xffffffffffffffffffffffffffffffffffffffff)
    0xd8: vd8 = AND vd7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbf
    0xdb: vdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0: vf0 = AND vdb(0xffffffffffffffffffffffffffffffffffffffff), vb6
    0xf1: vf1 = MUL vf0, vbd(0x1)
    0xf2: vf2 = OR vf1, vd8
    0xf4: SSTORE vb7(0x0), vf2
    0xf6: vf6 = CALLVALUE 
    0xf7: vf7(0x1) = CONST 
    0xfb: SSTORE vf7(0x1), vf6
    0xfd: STOP 

}

function currentInvestor()() public {
    Begin block 0xfe
    prev=[], succ=[0x105, 0x109]
    =================================
    0xff: vff = CALLVALUE 
    0x100: v100 = ISZERO vff
    0x101: v101(0x109) = CONST 
    0x104: JUMPI v101(0x109), v100

    Begin block 0x105
    prev=[0xfe], succ=[]
    =================================
    0x105: v105(0x0) = CONST 
    0x108: REVERT v105(0x0), v105(0x0)

    Begin block 0x109
    prev=[0xfe], succ=[0x17c]
    =================================
    0x10a: v10a(0x111) = CONST 
    0x10d: v10d(0x17c) = CONST 
    0x110: JUMP v10d(0x17c)

    Begin block 0x17c
    prev=[0x109], succ=[0x111]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x181: v181 = SLOAD v17d(0x0)
    0x183: v183(0x100) = CONST 
    0x186: v186(0x1) = EXP v183(0x100), v17d(0x0)
    0x188: v188 = DIV v181, v186(0x1)
    0x189: v189(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e: v19e = AND v189(0xffffffffffffffffffffffffffffffffffffffff), v188
    0x1a0: JUMP v10a(0x111)

    Begin block 0x111
    prev=[0x17c], succ=[]
    =================================
    0x112: v112(0x40) = CONST 
    0x114: v114 = MLOAD v112(0x40)
    0x117: v117(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c: v12c = AND v117(0xffffffffffffffffffffffffffffffffffffffff), v19e
    0x12d: v12d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142: v142 = AND v12d(0xffffffffffffffffffffffffffffffffffffffff), v12c
    0x144: MSTORE v114, v142
    0x145: v145(0x20) = CONST 
    0x147: v147 = ADD v145(0x20), v114
    0x14b: v14b(0x40) = CONST 
    0x14d: v14d = MLOAD v14b(0x40)
    0x150: v150 = SUB v147, v14d
    0x152: RETURN v14d, v150

}

