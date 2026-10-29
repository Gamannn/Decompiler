// ---- Gigahorse recovered facts ----
// Contract: b05_contract_163
// Public functions (4):
//   PinCode()  [0x8ee3f72f]
//   Take(uint256)  [0xb4e1e06e]
//   Withdraw()  [0x57ea89b6]
//   fallback()  [0x00000000]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x7fca]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39ca: v39ca(0x7fca) = CONST 
    0x39ea: JUMPI v39ca(0x7fca), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x61ca]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x57ea89b6) = CONST 
    0x3b: v3b = EQ v34, v35(0x57ea89b6)
    0x43ca: v43ca(0x61ca) = CONST 
    0x43ea: JUMPI v43ca(0x61ca), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x6bca]
    =================================
    0x41: v41(0x8ee3f72f) = CONST 
    0x46: v46 = EQ v41(0x8ee3f72f), v34
    0x4dca: v4dca(0x6bca) = CONST 
    0x4dea: JUMPI v4dca(0x6bca), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x75ca]
    =================================
    0x4c: v4c(0xb4e1e06e) = CONST 
    0x51: v51 = EQ v4c(0xb4e1e06e), v34
    0x57ca: v57ca(0x75ca) = CONST 
    0x57ea: JUMPI v57ca(0x75ca), v51

    Begin block 0x56
    prev=[0x4b], succ=[]
    =================================
    0x57: STOP 

    Begin block 0x75ca
    prev=[0x4b], succ=[]
    =================================
    0x75ea: v75ea(0x90) = CONST 
    0x760a: CALLPRIVATE v75ea(0x90)

    Begin block 0x6bca
    prev=[0x40], succ=[]
    =================================
    0x6bea: v6bea(0x6b) = CONST 
    0x6c0a: CALLPRIVATE v6bea(0x6b)

    Begin block 0x61ca
    prev=[0xd], succ=[]
    =================================
    0x61ea: v61ea(0x58) = CONST 
    0x620a: CALLPRIVATE v61ea(0x58)

    Begin block 0x7fca
    prev=[0x0], succ=[]
    =================================
    0x7fea: v7fea(0x1c2c) = CONST 
    0x800a: CALLPRIVATE v7fea(0x1c2c)

}

function 0x111(v111arg0, v111arg1) private {
    Begin block 0x111
    prev=[], succ=[0x133, 0x13f]
    =================================
    0x112: v112 = ADDRESS 
    0x113: v113(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128: v128 = AND v113(0xffffffffffffffffffffffffffffffffffffffff), v112
    0x129: v129 = BALANCE v128
    0x12a: v12a = CALLVALUE 
    0x12b: v12b = LT v12a, v129
    0x12c: v12c = ISZERO v12b
    0x12e: v12e = ISZERO v12c
    0x12f: v12f(0x13f) = CONST 
    0x132: JUMPI v12f(0x13f), v12e

    Begin block 0x133
    prev=[0x111], succ=[0x13f]
    =================================
    0x134: v134(0x16345785d8a0000) = CONST 
    0x13d: v13d = CALLVALUE 
    0x13e: v13e = GT v13d, v134(0x16345785d8a0000)
    0x3e6: v3e6(0x13f) = CONST 
    0x406: JUMP v3e6(0x13f)

    Begin block 0x13f
    prev=[0x111, 0x133], succ=[0x145, 0x1c8f]
    =================================
    0x13f_0x0: v13f_0 = PHI v12c, v13e
    0x140: v140 = ISZERO v13f_0
    0x141: v141(0x1c8f) = CONST 
    0x144: JUMPI v141(0x1c8f), v140

    Begin block 0x145
    prev=[0x13f], succ=[0x151, 0x157]
    =================================
    0x145: v145(0x270f) = CONST 
    0x149: v149 = GT v111arg0, v145(0x270f)
    0x14a: v14a = ISZERO v149
    0x14c: v14c = ISZERO v14a
    0x14d: v14d(0x157) = CONST 
    0x150: JUMPI v14d(0x157), v14c

    Begin block 0x151
    prev=[0x145], succ=[0x157]
    =================================
    0x152: v152(0x1) = CONST 
    0x154: v154 = SLOAD v152(0x1)
    0x156: v156 = EQ v111arg0, v154
    0xde6: vde6(0x157) = CONST 
    0xe06: JUMP vde6(0x157)

    Begin block 0x157
    prev=[0x145, 0x151], succ=[0x15d, 0x1cb1]
    =================================
    0x157_0x0: v157_0 = PHI v14a, v156
    0x158: v158 = ISZERO v157_0
    0x159: v159(0x1cb1) = CONST 
    0x15c: JUMPI v159(0x1cb1), v158

    Begin block 0x15d
    prev=[0x157], succ=[0x1b1, 0x1cd3]
    =================================
    0x15d: v15d = CALLER 
    0x15e: v15e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173: v173 = AND v15e(0xffffffffffffffffffffffffffffffffffffffff), v15d
    0x174: v174(0x8fc) = CONST 
    0x177: v177 = CALLVALUE 
    0x178: v178 = ADDRESS 
    0x179: v179(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e: v18e = AND v179(0xffffffffffffffffffffffffffffffffffffffff), v178
    0x18f: v18f = BALANCE v18e
    0x190: v190 = ADD v18f, v177
    0x193: v193 = ISZERO v190
    0x194: v194 = MUL v193, v174(0x8fc)
    0x196: v196(0x40) = CONST 
    0x198: v198 = MLOAD v196(0x40)
    0x199: v199(0x0) = CONST 
    0x19b: v19b(0x40) = CONST 
    0x19d: v19d = MLOAD v19b(0x40)
    0x1a0: v1a0 = SUB v198, v19d
    0x1a5: v1a5 = CALL v194, v173, v190, v19d, v1a0, v19d, v199(0x0)
    0x1ab: v1ab = ISZERO v1a5
    0x1ac: v1ac = ISZERO v1ab
    0x1ad: v1ad(0x1cd3) = CONST 
    0x1b0: JUMPI v1ad(0x1cd3), v1ac

    Begin block 0x1b1
    prev=[0x15d], succ=[]
    =================================
    0x1b1: v1b1(0x0) = CONST 
    0x1b4: REVERT v1b1(0x0), v1b1(0x0)

    Begin block 0x1cd3
    prev=[0x15d], succ=[]
    =================================
    0x1cd5: RETURNPRIVATE v111arg1

    Begin block 0x1cb1
    prev=[0x157], succ=[]
    =================================
    0x1cb3: RETURNPRIVATE v111arg1

    Begin block 0x1c8f
    prev=[0x13f], succ=[]
    =================================
    0x1c91: RETURNPRIVATE v111arg1

}

function fallback()() public {
    Begin block 0x1c2c
    prev=[], succ=[]
    =================================
    0x1c2d: STOP 

}

function Withdraw()() public {
    Begin block 0x58
    prev=[], succ=[0x5f, 0x63]
    =================================
    0x59: v59 = CALLVALUE 
    0x5a: v5a = ISZERO v59
    0x5b: v5b(0x63) = CONST 
    0x5e: JUMPI v5b(0x63), v5a

    Begin block 0x5f
    prev=[0x58], succ=[]
    =================================
    0x5f: v5f(0x0) = CONST 
    0x62: REVERT v5f(0x0), v5f(0x0)

    Begin block 0x63
    prev=[0x58], succ=[0x1c4d]
    =================================
    0x64: v64(0x1c4d) = CONST 
    0x67: v67(0x9b) = CONST 
    0x6a: CALLPRIVATE v67(0x9b), v64(0x1c4d)

    Begin block 0x1c4d
    prev=[0x63], succ=[]
    =================================
    0x1c4e: STOP 

}

function PinCode()() public {
    Begin block 0x6b
    prev=[], succ=[0x72, 0x76]
    =================================
    0x6c: v6c = CALLVALUE 
    0x6d: v6d = ISZERO v6c
    0x6e: v6e(0x76) = CONST 
    0x71: JUMPI v6e(0x76), v6d

    Begin block 0x72
    prev=[0x6b], succ=[]
    =================================
    0x72: v72(0x0) = CONST 
    0x75: REVERT v72(0x0), v72(0x0)

    Begin block 0x76
    prev=[0x6b], succ=[0x10b]
    =================================
    0x77: v77(0x7e) = CONST 
    0x7a: v7a(0x10b) = CONST 
    0x7d: JUMP v7a(0x10b)

    Begin block 0x10b
    prev=[0x76], succ=[0x7e]
    =================================
    0x10c: v10c(0x1) = CONST 
    0x10e: v10e = SLOAD v10c(0x1)
    0x110: JUMP v77(0x7e)

    Begin block 0x7e
    prev=[0x10b], succ=[]
    =================================
    0x7f: v7f(0x40) = CONST 
    0x81: v81 = MLOAD v7f(0x40)
    0x84: MSTORE v81, v10e
    0x85: v85(0x20) = CONST 
    0x87: v87 = ADD v85(0x20), v81
    0x88: v88(0x40) = CONST 
    0x8a: v8a = MLOAD v88(0x40)
    0x8d: v8d = SUB v87, v8a
    0x8f: RETURN v8a, v8d

}

function Take(uint256)() public {
    Begin block 0x90
    prev=[], succ=[0x1c6e]
    =================================
    0x91: v91(0x1c6e) = CONST 
    0x94: v94(0x4) = CONST 
    0x96: v96 = CALLDATALOAD v94(0x4)
    0x97: v97(0x111) = CONST 
    0x9a: CALLPRIVATE v97(0x111), v96, v91(0x1c6e)

    Begin block 0x1c6e
    prev=[0x90], succ=[]
    =================================
    0x1c6f: STOP 

}

function 0x9b(v9barg0) private {
    Begin block 0x9b
    prev=[], succ=[0xbf, 0xc3]
    =================================
    0x9c: v9c(0x0) = CONST 
    0x9e: v9e = SLOAD v9c(0x0)
    0x9f: v9f = CALLER 
    0xa0: va0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7: vb7 = AND va0(0xffffffffffffffffffffffffffffffffffffffff), v9f
    0xb9: vb9 = AND v9e, va0(0xffffffffffffffffffffffffffffffffffffffff)
    0xba: vba = EQ vb9, vb7
    0xbb: vbb(0xc3) = CONST 
    0xbe: JUMPI vbb(0xc3), vba

    Begin block 0xbf
    prev=[0x9b], succ=[]
    =================================
    0xbf: vbf(0x0) = CONST 
    0xc2: REVERT vbf(0x0), vbf(0x0)

    Begin block 0xc3
    prev=[0x9b], succ=[0x105, 0x109]
    =================================
    0xc4: vc4(0x0) = CONST 
    0xc6: vc6 = SLOAD vc4(0x0)
    0xc7: vc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde: vde = AND vc7(0xffffffffffffffffffffffffffffffffffffffff), vc6
    0xe0: ve0 = ADDRESS 
    0xe1: ve1 = AND ve0, vc7(0xffffffffffffffffffffffffffffffffffffffff)
    0xe2: ve2 = BALANCE ve1
    0xe4: ve4 = ISZERO ve2
    0xe5: ve5(0x8fc) = CONST 
    0xe8: ve8 = MUL ve5(0x8fc), ve4
    0xea: vea(0x40) = CONST 
    0xec: vec = MLOAD vea(0x40)
    0xed: ved(0x0) = CONST 
    0xef: vef(0x40) = CONST 
    0xf1: vf1 = MLOAD vef(0x40)
    0xf4: vf4 = SUB vec, vf1
    0xf9: vf9 = CALL ve8, vde, ve2, vf1, vf4, vf1, ved(0x0)
    0xff: vff = ISZERO vf9
    0x100: v100 = ISZERO vff
    0x101: v101(0x109) = CONST 
    0x104: JUMPI v101(0x109), v100

    Begin block 0x105
    prev=[0xc3], succ=[]
    =================================
    0x105: v105(0x0) = CONST 
    0x108: REVERT v105(0x0), v105(0x0)

    Begin block 0x109
    prev=[0xc3], succ=[]
    =================================
    0x10a: RETURNPRIVATE v9barg0

}

