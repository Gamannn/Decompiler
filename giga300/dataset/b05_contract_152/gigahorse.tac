// ---- Gigahorse recovered facts ----
// Contract: b05_contract_152
// Public functions (7):
//   TechnicalRise()  [0x1be22528]
//   fallback()  [0x00000000]
//   fallback()  [0xb60d4288]
//   feeRate()  [0x978bbdb9]
//   kBalance()  [0xbfbfa8e4]
//   lastBidder()  [0x8547af30]
//   timeOut()  [0x614d85e1]
// Storage (5 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x87c2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x41c2: v41c2(0x87c2) = CONST 
    0x41e2: JUMPI v41c2(0x87c2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x91c2]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x1be22528) = CONST 
    0x3b: v3b = EQ v34, v35(0x1be22528)
    0x4bc2: v4bc2(0x91c2) = CONST 
    0x4be2: JUMPI v4bc2(0x91c2), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x9bc2]
    =================================
    0x41: v41(0x614d85e1) = CONST 
    0x46: v46 = EQ v41(0x614d85e1), v34
    0x55c2: v55c2(0x9bc2) = CONST 
    0x55e2: JUMPI v55c2(0x9bc2), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xa5c2]
    =================================
    0x4c: v4c(0x8547af30) = CONST 
    0x51: v51 = EQ v4c(0x8547af30), v34
    0x5fc2: v5fc2(0xa5c2) = CONST 
    0x5fe2: JUMPI v5fc2(0xa5c2), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xafc2]
    =================================
    0x57: v57(0x978bbdb9) = CONST 
    0x5c: v5c = EQ v57(0x978bbdb9), v34
    0x69c2: v69c2(0xafc2) = CONST 
    0x69e2: JUMPI v69c2(0xafc2), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x87c2]
    =================================
    0x62: v62(0xb60d4288) = CONST 
    0x67: v67 = EQ v62(0xb60d4288), v34
    0x73c2: v73c2(0x87c2) = CONST 
    0x73e2: JUMPI v73c2(0x87c2), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x87c2, 0xb9c2]
    =================================
    0x6d: v6d(0xbfbfa8e4) = CONST 
    0x72: v72 = EQ v6d(0xbfbfa8e4), v34
    0x7dc2: v7dc2(0xb9c2) = CONST 
    0x7de2: JUMPI v7dc2(0xb9c2), v72

    Begin block 0x87c2
    prev=[0x0, 0x61, 0x6c], succ=[]
    =================================
    0x87e2: v87e2(0x77) = CONST 
    0x8802: CALLPRIVATE v87e2(0x77)

    Begin block 0xb9c2
    prev=[0x6c], succ=[]
    =================================
    0xb9e2: vb9e2(0x108) = CONST 
    0xba02: CALLPRIVATE vb9e2(0x108)

    Begin block 0xafc2
    prev=[0x56], succ=[]
    =================================
    0xafe2: vafe2(0xf5) = CONST 
    0xb002: CALLPRIVATE vafe2(0xf5)

    Begin block 0xa5c2
    prev=[0x4b], succ=[]
    =================================
    0xa5e2: va5e2(0xe2) = CONST 
    0xa602: CALLPRIVATE va5e2(0xe2)

    Begin block 0x9bc2
    prev=[0x40], succ=[]
    =================================
    0x9be2: v9be2(0xbd) = CONST 
    0x9c02: CALLPRIVATE v9be2(0xbd)

    Begin block 0x91c2
    prev=[0xd], succ=[]
    =================================
    0x91e2: v91e2(0x81) = CONST 
    0x9202: CALLPRIVATE v91e2(0x81)

}

function kBalance()() public {
    Begin block 0x108
    prev=[], succ=[0x10f, 0x113]
    =================================
    0x109: v109 = CALLVALUE 
    0x10a: v10a = ISZERO v109
    0x10b: v10b(0x113) = CONST 
    0x10e: JUMPI v10b(0x113), v10a

    Begin block 0x10f
    prev=[0x108], succ=[]
    =================================
    0x10f: v10f(0x0) = CONST 
    0x112: REVERT v10f(0x0), v10f(0x0)

    Begin block 0x113
    prev=[0x108], succ=[0x29b]
    =================================
    0x114: v114(0x207a) = CONST 
    0x117: v117(0x29b) = CONST 
    0x11a: JUMP v117(0x29b)

    Begin block 0x29b
    prev=[0x113], succ=[0x207a]
    =================================
    0x29c: v29c(0x1) = CONST 
    0x29e: v29e = SLOAD v29c(0x1)
    0x2a0: JUMP v114(0x207a)

    Begin block 0x207a
    prev=[0x29b], succ=[]
    =================================
    0x207b: v207b(0x40) = CONST 
    0x207d: v207d = MLOAD v207b(0x40)
    0x2080: MSTORE v207d, v29e
    0x2081: v2081(0x20) = CONST 
    0x2083: v2083 = ADD v2081(0x20), v207d
    0x2084: v2084(0x40) = CONST 
    0x2086: v2086 = MLOAD v2084(0x40)
    0x2089: v2089 = SUB v2083, v2086
    0x208b: RETURN v2086, v2089

}

function 0x11b(v11barg0) private {
    Begin block 0x11b
    prev=[], succ=[0x12a, 0x12b]
    =================================
    0x11c: v11c(0x0) = CONST 
    0x11f: v11f(0x2) = CONST 
    0x121: v121 = SLOAD v11f(0x2)
    0x122: v122 = CALLVALUE 
    0x124: v124 = ISZERO v121
    0x125: v125 = ISZERO v124
    0x126: v126(0x12b) = CONST 
    0x129: JUMPI v126(0x12b), v125

    Begin block 0x12a
    prev=[0x11b], succ=[]
    =================================
    0x12a: THROW 

    Begin block 0x12b
    prev=[0x11b], succ=[0x17f, 0x183]
    =================================
    0x12c: v12c(0x1) = CONST 
    0x12f: v12f = SLOAD v12c(0x1)
    0x133: v133 = DIV v122, v121
    0x134: v134 = CALLVALUE 
    0x137: v137 = SUB v134, v133
    0x13a: v13a = ADD v137, v12f
    0x13d: SSTORE v12c(0x1), v13a
    0x13e: v13e(0x3) = CONST 
    0x140: v140 = SLOAD v13e(0x3)
    0x147: v147(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c: v15c = AND v147(0xffffffffffffffffffffffffffffffffffffffff), v140
    0x15e: v15e = ISZERO v133
    0x15f: v15f(0x8fc) = CONST 
    0x162: v162 = MUL v15f(0x8fc), v15e
    0x164: v164(0x40) = CONST 
    0x166: v166 = MLOAD v164(0x40)
    0x167: v167(0x0) = CONST 
    0x169: v169(0x40) = CONST 
    0x16b: v16b = MLOAD v169(0x40)
    0x16e: v16e = SUB v166, v16b
    0x173: v173 = CALL v162, v15c, v133, v16b, v16e, v16b, v167(0x0)
    0x179: v179 = ISZERO v173
    0x17a: v17a = ISZERO v179
    0x17b: v17b(0x183) = CONST 
    0x17e: JUMPI v17b(0x183), v17a

    Begin block 0x17f
    prev=[0x12b], succ=[]
    =================================
    0x17f: v17f(0x0) = CONST 
    0x182: REVERT v17f(0x0), v17f(0x0)

    Begin block 0x183
    prev=[0x12b], succ=[0x193, 0x1a0]
    =================================
    0x184: v184(0x1ff973cafa8000) = CONST 
    0x18d: v18d = LT v137, v184(0x1ff973cafa8000)
    0x18e: v18e = ISZERO v18d
    0x18f: v18f(0x1a0) = CONST 
    0x192: JUMPI v18f(0x1a0), v18e

    Begin block 0x193
    prev=[0x183], succ=[0x20ab]
    =================================
    0x193: v193(0x0) = CONST 
    0x196: v196 = SLOAD v193(0x0)
    0x197: v197(0x78) = CONST 
    0x199: v199 = ADD v197(0x78), v196
    0x19b: SSTORE v193(0x0), v199
    0x19c: v19c(0x20ab) = CONST 
    0x19f: JUMP v19c(0x20ab)

    Begin block 0x20ab
    prev=[0x193], succ=[]
    =================================
    0x20ae: RETURNPRIVATE v11barg0

    Begin block 0x1a0
    prev=[0x183], succ=[0x1ab, 0x1fd]
    =================================
    0x1a1: v1a1(0x0) = CONST 
    0x1a3: v1a3 = SLOAD v1a1(0x0)
    0x1a4: v1a4 = TIMESTAMP 
    0x1a6: v1a6 = GT v1a3, v1a4
    0x1a7: v1a7(0x1fd) = CONST 
    0x1aa: JUMPI v1a7(0x1fd), v1a6

    Begin block 0x1ab
    prev=[0x1a0], succ=[0x1ef, 0x1f3]
    =================================
    0x1ab: v1ab(0x4) = CONST 
    0x1ad: v1ad = SLOAD v1ab(0x4)
    0x1ae: v1ae(0x1) = CONST 
    0x1b0: v1b0 = SLOAD v1ae(0x1)
    0x1b1: v1b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c8: v1c8 = AND v1ad, v1b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cc: v1cc = SUB v1b0, v137
    0x1ce: v1ce = ISZERO v1cc
    0x1cf: v1cf(0x8fc) = CONST 
    0x1d2: v1d2 = MUL v1cf(0x8fc), v1ce
    0x1d4: v1d4(0x40) = CONST 
    0x1d6: v1d6 = MLOAD v1d4(0x40)
    0x1d7: v1d7(0x0) = CONST 
    0x1d9: v1d9(0x40) = CONST 
    0x1db: v1db = MLOAD v1d9(0x40)
    0x1de: v1de = SUB v1d6, v1db
    0x1e3: v1e3 = CALL v1d2, v1c8, v1cc, v1db, v1de, v1db, v1d7(0x0)
    0x1e9: v1e9 = ISZERO v1e3
    0x1ea: v1ea = ISZERO v1e9
    0x1eb: v1eb(0x1f3) = CONST 
    0x1ee: JUMPI v1eb(0x1f3), v1ea

    Begin block 0x1ef
    prev=[0x1ab], succ=[]
    =================================
    0x1ef: v1ef(0x0) = CONST 
    0x1f2: REVERT v1ef(0x0), v1ef(0x0)

    Begin block 0x1f3
    prev=[0x1ab], succ=[0x1fd]
    =================================
    0x1f4: v1f4(0x1) = CONST 
    0x1f8: SSTORE v1f4(0x1), v137
    0x1f9: v1f9 = TIMESTAMP 
    0x1fa: v1fa(0x0) = CONST 
    0x1fc: SSTORE v1fa(0x0), v1f9
    0x594: v594(0x1fd) = CONST 
    0x5b4: JUMP v594(0x1fd)

    Begin block 0x1fd
    prev=[0x1a0, 0x1f3], succ=[0x20f, 0x210]
    =================================
    0x1ff: v1ff(0x4af0a763bb1c0000) = CONST 
    0x209: v209 = ISZERO v137
    0x20a: v20a = ISZERO v209
    0x20b: v20b(0x210) = CONST 
    0x20e: JUMPI v20b(0x210), v20a

    Begin block 0x20f
    prev=[0x1fd], succ=[]
    =================================
    0x20f: THROW 

    Begin block 0x210
    prev=[0x1fd], succ=[0x20ce]
    =================================
    0x211: v211(0x0) = CONST 
    0x214: v214 = SLOAD v211(0x0)
    0x218: v218 = DIV v1ff(0x4af0a763bb1c0000), v137
    0x21b: v21b = ADD v214, v218
    0x21d: SSTORE v211(0x0), v21b
    0x21e: v21e(0x4) = CONST 
    0x221: v221 = SLOAD v21e(0x4)
    0x222: v222(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x237: v237(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v222(0xffffffffffffffffffffffffffffffffffffffff)
    0x238: v238 = AND v237(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v221
    0x239: v239 = CALLER 
    0x23a: v23a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24f: v24f = AND v23a(0xffffffffffffffffffffffffffffffffffffffff), v239
    0x250: v250 = OR v24f, v238
    0x252: SSTORE v21e(0x4), v250
    0xf94: vf94(0x20ce) = CONST 
    0xfb4: JUMP vf94(0x20ce)

    Begin block 0x20ce
    prev=[0x210], succ=[]
    =================================
    0x20d1: RETURNPRIVATE v11barg0

}

function fund()() public {
    Begin block 0x77
    prev=[], succ=[0x7f]
    =================================
    0x78: v78(0x7f) = CONST 
    0x7b: v7b(0x11b) = CONST 
    0x7e: CALLPRIVATE v7b(0x11b), v78(0x7f)

    Begin block 0x7f
    prev=[0x77], succ=[]
    =================================
    0x80: STOP 

}

function TechnicalRise()() public {
    Begin block 0x81
    prev=[], succ=[0x88, 0x8c]
    =================================
    0x82: v82 = CALLVALUE 
    0x83: v83 = ISZERO v82
    0x84: v84(0x8c) = CONST 
    0x87: JUMPI v84(0x8c), v83

    Begin block 0x88
    prev=[0x81], succ=[]
    =================================
    0x88: v88(0x0) = CONST 
    0x8b: REVERT v88(0x0), v88(0x0)

    Begin block 0x8c
    prev=[0x81], succ=[0x257]
    =================================
    0x8d: v8d(0x1f88) = CONST 
    0x90: v90(0x257) = CONST 
    0x93: JUMP v90(0x257)

    Begin block 0x257
    prev=[0x8c], succ=[0x1f88]
    =================================
    0x258: v258(0x3) = CONST 
    0x25a: v25a = SLOAD v258(0x3)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x270: v270 = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x272: JUMP v8d(0x1f88)

    Begin block 0x1f88
    prev=[0x257], succ=[]
    =================================
    0x1f89: v1f89(0x40) = CONST 
    0x1f8b: v1f8b = MLOAD v1f89(0x40)
    0x1f8c: v1f8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fa3: v1fa3 = AND v270, v1f8c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fa5: MSTORE v1f8b, v1fa3
    0x1fa6: v1fa6(0x20) = CONST 
    0x1fa8: v1fa8 = ADD v1fa6(0x20), v1f8b
    0x1fa9: v1fa9(0x40) = CONST 
    0x1fab: v1fab = MLOAD v1fa9(0x40)
    0x1fae: v1fae = SUB v1fa8, v1fab
    0x1fb0: RETURN v1fab, v1fae

}

function timeOut()() public {
    Begin block 0xbd
    prev=[], succ=[0xc4, 0xc8]
    =================================
    0xbe: vbe = CALLVALUE 
    0xbf: vbf = ISZERO vbe
    0xc0: vc0(0xc8) = CONST 
    0xc3: JUMPI vc0(0xc8), vbf

    Begin block 0xc4
    prev=[0xbd], succ=[]
    =================================
    0xc4: vc4(0x0) = CONST 
    0xc7: REVERT vc4(0x0), vc4(0x0)

    Begin block 0xc8
    prev=[0xbd], succ=[0x273]
    =================================
    0xc9: vc9(0x1fd0) = CONST 
    0xcc: vcc(0x273) = CONST 
    0xcf: JUMP vcc(0x273)

    Begin block 0x273
    prev=[0xc8], succ=[0x1fd0]
    =================================
    0x274: v274(0x0) = CONST 
    0x276: v276 = SLOAD v274(0x0)
    0x278: JUMP vc9(0x1fd0)

    Begin block 0x1fd0
    prev=[0x273], succ=[]
    =================================
    0x1fd1: v1fd1(0x40) = CONST 
    0x1fd3: v1fd3 = MLOAD v1fd1(0x40)
    0x1fd6: MSTORE v1fd3, v276
    0x1fd7: v1fd7(0x20) = CONST 
    0x1fd9: v1fd9 = ADD v1fd7(0x20), v1fd3
    0x1fda: v1fda(0x40) = CONST 
    0x1fdc: v1fdc = MLOAD v1fda(0x40)
    0x1fdf: v1fdf = SUB v1fd9, v1fdc
    0x1fe1: RETURN v1fdc, v1fdf

}

function lastBidder()() public {
    Begin block 0xe2
    prev=[], succ=[0xe9, 0xed]
    =================================
    0xe3: ve3 = CALLVALUE 
    0xe4: ve4 = ISZERO ve3
    0xe5: ve5(0xed) = CONST 
    0xe8: JUMPI ve5(0xed), ve4

    Begin block 0xe9
    prev=[0xe2], succ=[]
    =================================
    0xe9: ve9(0x0) = CONST 
    0xec: REVERT ve9(0x0), ve9(0x0)

    Begin block 0xed
    prev=[0xe2], succ=[0x279]
    =================================
    0xee: vee(0x2001) = CONST 
    0xf1: vf1(0x279) = CONST 
    0xf4: JUMP vf1(0x279)

    Begin block 0x279
    prev=[0xed], succ=[0x2001]
    =================================
    0x27a: v27a(0x4) = CONST 
    0x27c: v27c = SLOAD v27a(0x4)
    0x27d: v27d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x292: v292 = AND v27d(0xffffffffffffffffffffffffffffffffffffffff), v27c
    0x294: JUMP vee(0x2001)

    Begin block 0x2001
    prev=[0x279], succ=[]
    =================================
    0x2002: v2002(0x40) = CONST 
    0x2004: v2004 = MLOAD v2002(0x40)
    0x2005: v2005(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x201c: v201c = AND v292, v2005(0xffffffffffffffffffffffffffffffffffffffff)
    0x201e: MSTORE v2004, v201c
    0x201f: v201f(0x20) = CONST 
    0x2021: v2021 = ADD v201f(0x20), v2004
    0x2022: v2022(0x40) = CONST 
    0x2024: v2024 = MLOAD v2022(0x40)
    0x2027: v2027 = SUB v2021, v2024
    0x2029: RETURN v2024, v2027

}

function feeRate()() public {
    Begin block 0xf5
    prev=[], succ=[0xfc, 0x100]
    =================================
    0xf6: vf6 = CALLVALUE 
    0xf7: vf7 = ISZERO vf6
    0xf8: vf8(0x100) = CONST 
    0xfb: JUMPI vf8(0x100), vf7

    Begin block 0xfc
    prev=[0xf5], succ=[]
    =================================
    0xfc: vfc(0x0) = CONST 
    0xff: REVERT vfc(0x0), vfc(0x0)

    Begin block 0x100
    prev=[0xf5], succ=[0x295]
    =================================
    0x101: v101(0x2049) = CONST 
    0x104: v104(0x295) = CONST 
    0x107: JUMP v104(0x295)

    Begin block 0x295
    prev=[0x100], succ=[0x2049]
    =================================
    0x296: v296(0x2) = CONST 
    0x298: v298 = SLOAD v296(0x2)
    0x29a: JUMP v101(0x2049)

    Begin block 0x2049
    prev=[0x295], succ=[]
    =================================
    0x204a: v204a(0x40) = CONST 
    0x204c: v204c = MLOAD v204a(0x40)
    0x204f: MSTORE v204c, v298
    0x2050: v2050(0x20) = CONST 
    0x2052: v2052 = ADD v2050(0x20), v204c
    0x2053: v2053(0x40) = CONST 
    0x2055: v2055 = MLOAD v2053(0x40)
    0x2058: v2058 = SUB v2052, v2055
    0x205a: RETURN v2055, v2058

}

