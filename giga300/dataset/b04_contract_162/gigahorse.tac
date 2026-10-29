// ---- Gigahorse recovered facts ----
// Contract: b04_contract_162
// Public functions (15):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   fundsWallet()  [0x2194f3a2]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalEthInWei()  [0x933ba413]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unitsOneEthCanBuy()  [0x65f2bc2e]
//   version()  [0x54fd4d50]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2ea02]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x25402: v25402(0x2ea02) = CONST 
    0x25422: JUMPI v25402(0x2ea02), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x2f402]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6fdde03) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6fdde03)
    0x25e02: v25e02(0x2f402) = CONST 
    0x25e22: JUMPI v25e02(0x2f402), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x2fe02]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x26802: v26802(0x2fe02) = CONST 
    0x26822: JUMPI v26802(0x2fe02), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x30802]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x27202: v27202(0x30802) = CONST 
    0x27222: JUMPI v27202(0x30802), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x31202]
    =================================
    0x3e: v3e(0x2194f3a2) = CONST 
    0x43: v43 = EQ v3e(0x2194f3a2), v1b
    0x27c02: v27c02(0x31202) = CONST 
    0x27c22: JUMPI v27c02(0x31202), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x31c02]
    =================================
    0x49: v49(0x23b872dd) = CONST 
    0x4e: v4e = EQ v49(0x23b872dd), v1b
    0x28602: v28602(0x31c02) = CONST 
    0x28622: JUMPI v28602(0x31c02), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x32602]
    =================================
    0x54: v54(0x313ce567) = CONST 
    0x59: v59 = EQ v54(0x313ce567), v1b
    0x29002: v29002(0x32602) = CONST 
    0x29022: JUMPI v29002(0x32602), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x33002]
    =================================
    0x5f: v5f(0x54fd4d50) = CONST 
    0x64: v64 = EQ v5f(0x54fd4d50), v1b
    0x29a02: v29a02(0x33002) = CONST 
    0x29a22: JUMPI v29a02(0x33002), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x33a02]
    =================================
    0x6a: v6a(0x65f2bc2e) = CONST 
    0x6f: v6f = EQ v6a(0x65f2bc2e), v1b
    0x2a402: v2a402(0x33a02) = CONST 
    0x2a422: JUMPI v2a402(0x33a02), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x34402]
    =================================
    0x75: v75(0x70a08231) = CONST 
    0x7a: v7a = EQ v75(0x70a08231), v1b
    0x2ae02: v2ae02(0x34402) = CONST 
    0x2ae22: JUMPI v2ae02(0x34402), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x34e02]
    =================================
    0x80: v80(0x933ba413) = CONST 
    0x85: v85 = EQ v80(0x933ba413), v1b
    0x2b802: v2b802(0x34e02) = CONST 
    0x2b822: JUMPI v2b802(0x34e02), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x35802]
    =================================
    0x8b: v8b(0x95d89b41) = CONST 
    0x90: v90 = EQ v8b(0x95d89b41), v1b
    0x2c202: v2c202(0x35802) = CONST 
    0x2c222: JUMPI v2c202(0x35802), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x36202]
    =================================
    0x96: v96(0xa9059cbb) = CONST 
    0x9b: v9b = EQ v96(0xa9059cbb), v1b
    0x2cc02: v2cc02(0x36202) = CONST 
    0x2cc22: JUMPI v2cc02(0x36202), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x36c02]
    =================================
    0xa1: va1(0xcae9ca51) = CONST 
    0xa6: va6 = EQ va1(0xcae9ca51), v1b
    0x2d602: v2d602(0x36c02) = CONST 
    0x2d622: JUMPI v2d602(0x36c02), va6

    Begin block 0xab
    prev=[0xa0], succ=[0x2ea02, 0x37602]
    =================================
    0xac: vac(0xdd62ed3e) = CONST 
    0xb1: vb1 = EQ vac(0xdd62ed3e), v1b
    0x2e002: v2e002(0x37602) = CONST 
    0x2e022: JUMPI v2e002(0x37602), vb1

    Begin block 0x2ea02
    prev=[0x0, 0xab], succ=[]
    =================================
    0x2ea22: v2ea22(0xb6) = CONST 
    0x2ea42: CALLPRIVATE v2ea22(0xb6)

    Begin block 0x37602
    prev=[0xab], succ=[]
    =================================
    0x37622: v37622(0x3ec) = CONST 
    0x37642: CALLPRIVATE v37622(0x3ec)

    Begin block 0x36c02
    prev=[0xa0], succ=[]
    =================================
    0x36c22: v36c22(0x387) = CONST 
    0x36c42: CALLPRIVATE v36c22(0x387)

    Begin block 0x36202
    prev=[0x95], succ=[]
    =================================
    0x36222: v36222(0x365) = CONST 
    0x36242: CALLPRIVATE v36222(0x365)

    Begin block 0x35802
    prev=[0x8a], succ=[]
    =================================
    0x35822: v35822(0x352) = CONST 
    0x35842: CALLPRIVATE v35822(0x352)

    Begin block 0x34e02
    prev=[0x7f], succ=[]
    =================================
    0x34e22: v34e22(0x33f) = CONST 
    0x34e42: CALLPRIVATE v34e22(0x33f)

    Begin block 0x34402
    prev=[0x74], succ=[]
    =================================
    0x34422: v34422(0x320) = CONST 
    0x34442: CALLPRIVATE v34422(0x320)

    Begin block 0x33a02
    prev=[0x69], succ=[]
    =================================
    0x33a22: v33a22(0x30d) = CONST 
    0x33a42: CALLPRIVATE v33a22(0x30d)

    Begin block 0x33002
    prev=[0x5e], succ=[]
    =================================
    0x33022: v33022(0x2fa) = CONST 
    0x33042: CALLPRIVATE v33022(0x2fa)

    Begin block 0x32602
    prev=[0x53], succ=[]
    =================================
    0x32622: v32622(0x2d1) = CONST 
    0x32642: CALLPRIVATE v32622(0x2d1)

    Begin block 0x31c02
    prev=[0x48], succ=[]
    =================================
    0x31c22: v31c22(0x2a9) = CONST 
    0x31c42: CALLPRIVATE v31c22(0x2a9)

    Begin block 0x31202
    prev=[0x3d], succ=[]
    =================================
    0x31222: v31222(0x27a) = CONST 
    0x31242: CALLPRIVATE v31222(0x27a)

    Begin block 0x30802
    prev=[0x32], succ=[]
    =================================
    0x30822: v30822(0x255) = CONST 
    0x30842: CALLPRIVATE v30822(0x255)

    Begin block 0x2fe02
    prev=[0x27], succ=[]
    =================================
    0x2fe22: v2fe22(0x21f) = CONST 
    0x2fe42: CALLPRIVATE v2fe22(0x21f)

    Begin block 0x2f402
    prev=[0xd], succ=[]
    =================================
    0x2f422: v2f422(0x195) = CONST 
    0x2f442: CALLPRIVATE v2f422(0x195)

}

function name()() public {
    Begin block 0x195
    prev=[], succ=[0x19c, 0x1a0]
    =================================
    0x196: v196 = CALLVALUE 
    0x197: v197 = ISZERO v196
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x195], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x195], succ=[0xefb8]
    =================================
    0x1a1: v1a1(0xefb8) = CONST 
    0x1a4: v1a4(0x411) = CONST 
    0x1a7: v1a7_0, v1a7_1 = CALLPRIVATE v1a4(0x411), v1a1(0xefb8)

    Begin block 0xefb8
    prev=[0x1a0], succ=[0x1cc0x195]
    =================================
    0xefb9: vefb9(0x40) = CONST 
    0xefbb: vefbb = MLOAD vefb9(0x40)
    0xefbc: vefbc(0x20) = CONST 
    0xefc0: MSTORE vefbb, vefbc(0x20)
    0xefc4: vefc4 = ADD vefbb, vefbc(0x20)
    0xefc8: vefc8 = MLOAD v1a7_0
    0xefca: MSTORE vefc4, vefc8
    0xefcb: vefcb(0x20) = CONST 
    0xefcd: vefcd = ADD vefcb(0x20), vefc4
    0xefd1: vefd1 = MLOAD v1a7_0
    0xefd3: vefd3(0x20) = CONST 
    0xefd5: vefd5 = ADD vefd3(0x20), v1a7_0
    0xefda: vefda(0x0) = CONST 
    0x101bc: v101bc(0x1cc) = CONST 
    0x101dc: JUMP v101bc(0x1cc)

    Begin block 0x1cc0x195
    prev=[0xefb8, 0x1d50x195], succ=[0x1d50x195, 0x1e40x195]
    =================================
    0x1cc0x195_0x0: v1cc195_0 = PHI vefda(0x0), v1951df
    0x1cf0x195: v1951cf = LT v1cc195_0, vefd1
    0x1d00x195: v1951d0 = ISZERO v1951cf
    0x1d10x195: v1951d1(0x1e4) = CONST 
    0x1d40x195: JUMPI v1951d1(0x1e4), v1951d0

    Begin block 0x1d50x195
    prev=[0x1cc0x195], succ=[0x1cc0x195]
    =================================
    0x1d50x195_0x0: v1d5195_0 = PHI vefda(0x0), v1951df
    0x1d70x195: v1951d7 = ADD vefd5, v1d5195_0
    0x1d80x195: v1951d8 = MLOAD v1951d7
    0x1db0x195: v1951db = ADD v1d5195_0, vefcd
    0x1dc0x195: MSTORE v1951db, v1951d8
    0x1dd0x195: v1951dd(0x20) = CONST 
    0x1df0x195: v1951df = ADD v1951dd(0x20), v1d5195_0
    0x1e00x195: v1951e0(0x1cc) = CONST 
    0x1e30x195: JUMP v1951e0(0x1cc)

    Begin block 0x1e40x195
    prev=[0x1cc0x195], succ=[0x2110x195, 0x1f80x195]
    =================================
    0x1ed0x195: v1951ed = ADD vefd1, vefcd
    0x1ef0x195: v1951ef(0x1f) = CONST 
    0x1f10x195: v1951f1 = AND v1951ef(0x1f), vefd1
    0x1f30x195: v1951f3 = ISZERO v1951f1
    0x1f40x195: v1951f4(0x211) = CONST 
    0x1f70x195: JUMPI v1951f4(0x211), v1951f3

    Begin block 0x2110x195
    prev=[0x1f80x195, 0x1e40x195], succ=[]
    =================================
    0x2110x195_0x1: v211195_1 = PHI v19520e, v1951ed
    0x2170x195: v195217(0x40) = CONST 
    0x2190x195: v195219 = MLOAD v195217(0x40)
    0x21c0x195: v19521c = SUB v211195_1, v195219
    0x21e0x195: RETURN v195219, v19521c

    Begin block 0x1f80x195
    prev=[0x1e40x195], succ=[0x2110x195]
    =================================
    0x1fa0x195: v1951fa = SUB v1951ed, v1951f1
    0x1fc0x195: v1951fc = MLOAD v1951fa
    0x1fd0x195: v1951fd(0x1) = CONST 
    0x2000x195: v195200(0x20) = CONST 
    0x2020x195: v195202 = SUB v195200(0x20), v1951f1
    0x2030x195: v195203(0x100) = CONST 
    0x2060x195: v195206 = EXP v195203(0x100), v195202
    0x2070x195: v195207 = SUB v195206, v1951fd(0x1)
    0x2080x195: v195208 = NOT v195207
    0x2090x195: v195209 = AND v195208, v1951fc
    0x20b0x195: MSTORE v1951fa, v195209
    0x20c0x195: v19520c(0x20) = CONST 
    0x20e0x195: v19520e = ADD v19520c(0x20), v1951fa
    0x1dac0x195: v1951dac(0x211) = CONST 
    0x1dcc0x195: JUMP v1951dac(0x211)

}

function approve(address,uint256)() public {
    Begin block 0x21f
    prev=[], succ=[0x226, 0x22a]
    =================================
    0x220: v220 = CALLVALUE 
    0x221: v221 = ISZERO v220
    0x222: v222(0x22a) = CONST 
    0x225: JUMPI v222(0x22a), v221

    Begin block 0x226
    prev=[0x21f], succ=[]
    =================================
    0x226: v226(0x0) = CONST 
    0x229: REVERT v226(0x0), v226(0x0)

    Begin block 0x22a
    prev=[0x21f], succ=[0x101fc]
    =================================
    0x22b: v22b(0x101fc) = CONST 
    0x22e: v22e(0x1) = CONST 
    0x230: v230(0xa0) = CONST 
    0x232: v232(0x2) = CONST 
    0x234: v234(0x10000000000000000000000000000000000000000) = EXP v232(0x2), v230(0xa0)
    0x235: v235(0xffffffffffffffffffffffffffffffffffffffff) = SUB v234(0x10000000000000000000000000000000000000000), v22e(0x1)
    0x236: v236(0x4) = CONST 
    0x238: v238 = CALLDATALOAD v236(0x4)
    0x239: v239 = AND v238, v235(0xffffffffffffffffffffffffffffffffffffffff)
    0x23a: v23a(0x24) = CONST 
    0x23c: v23c = CALLDATALOAD v23a(0x24)
    0x23d: v23d(0x4af) = CONST 
    0x240: v240_0 = CALLPRIVATE v23d(0x4af), v23c, v239, v22b(0x101fc)

    Begin block 0x101fc
    prev=[0x22a], succ=[]
    =================================
    0x101fd: v101fd(0x40) = CONST 
    0x101ff: v101ff = MLOAD v101fd(0x40)
    0x10201: v10201 = ISZERO v240_0
    0x10202: v10202 = ISZERO v10201
    0x10204: MSTORE v101ff, v10202
    0x10205: v10205(0x20) = CONST 
    0x10207: v10207 = ADD v10205(0x20), v101ff
    0x10208: v10208(0x40) = CONST 
    0x1020a: v1020a = MLOAD v10208(0x40)
    0x1020d: v1020d = SUB v10207, v1020a
    0x1020f: RETURN v1020a, v1020d

}

function totalSupply()() public {
    Begin block 0x255
    prev=[], succ=[0x25c, 0x260]
    =================================
    0x256: v256 = CALLVALUE 
    0x257: v257 = ISZERO v256
    0x258: v258(0x260) = CONST 
    0x25b: JUMPI v258(0x260), v257

    Begin block 0x25c
    prev=[0x255], succ=[]
    =================================
    0x25c: v25c(0x0) = CONST 
    0x25f: REVERT v25c(0x0), v25c(0x0)

    Begin block 0x260
    prev=[0x255], succ=[0x51c]
    =================================
    0x261: v261(0x1022f) = CONST 
    0x264: v264(0x51c) = CONST 
    0x267: JUMP v264(0x51c)

    Begin block 0x51c
    prev=[0x260], succ=[0x1022f]
    =================================
    0x51d: v51d(0x2) = CONST 
    0x51f: v51f = SLOAD v51d(0x2)
    0x521: JUMP v261(0x1022f)

    Begin block 0x1022f
    prev=[0x51c], succ=[]
    =================================
    0x10230: v10230(0x40) = CONST 
    0x10232: v10232 = MLOAD v10230(0x40)
    0x10235: MSTORE v10232, v51f
    0x10236: v10236(0x20) = CONST 
    0x10238: v10238 = ADD v10236(0x20), v10232
    0x10239: v10239(0x40) = CONST 
    0x1023b: v1023b = MLOAD v10239(0x40)
    0x1023e: v1023e = SUB v10238, v1023b
    0x10240: RETURN v1023b, v1023e

}

function fundsWallet()() public {
    Begin block 0x27a
    prev=[], succ=[0x281, 0x285]
    =================================
    0x27b: v27b = CALLVALUE 
    0x27c: v27c = ISZERO v27b
    0x27d: v27d(0x285) = CONST 
    0x280: JUMPI v27d(0x285), v27c

    Begin block 0x281
    prev=[0x27a], succ=[]
    =================================
    0x281: v281(0x0) = CONST 
    0x284: REVERT v281(0x0), v281(0x0)

    Begin block 0x285
    prev=[0x27a], succ=[0x522]
    =================================
    0x286: v286(0x28d) = CONST 
    0x289: v289(0x522) = CONST 
    0x28c: JUMP v289(0x522)

    Begin block 0x522
    prev=[0x285], succ=[0x28d]
    =================================
    0x523: v523(0x9) = CONST 
    0x525: v525 = SLOAD v523(0x9)
    0x526: v526(0x1) = CONST 
    0x528: v528(0xa0) = CONST 
    0x52a: v52a(0x2) = CONST 
    0x52c: v52c(0x10000000000000000000000000000000000000000) = EXP v52a(0x2), v528(0xa0)
    0x52d: v52d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52c(0x10000000000000000000000000000000000000000), v526(0x1)
    0x52e: v52e = AND v52d(0xffffffffffffffffffffffffffffffffffffffff), v525
    0x530: JUMP v286(0x28d)

    Begin block 0x28d
    prev=[0x522], succ=[]
    =================================
    0x28e: v28e(0x40) = CONST 
    0x290: v290 = MLOAD v28e(0x40)
    0x291: v291(0x1) = CONST 
    0x293: v293(0xa0) = CONST 
    0x295: v295(0x2) = CONST 
    0x297: v297(0x10000000000000000000000000000000000000000) = EXP v295(0x2), v293(0xa0)
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = SUB v297(0x10000000000000000000000000000000000000000), v291(0x1)
    0x29b: v29b = AND v52e, v298(0xffffffffffffffffffffffffffffffffffffffff)
    0x29d: MSTORE v290, v29b
    0x29e: v29e(0x20) = CONST 
    0x2a0: v2a0 = ADD v29e(0x20), v290
    0x2a1: v2a1(0x40) = CONST 
    0x2a3: v2a3 = MLOAD v2a1(0x40)
    0x2a6: v2a6 = SUB v2a0, v2a3
    0x2a8: RETURN v2a3, v2a6

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2a9
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2aa: v2aa = CALLVALUE 
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a9], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a9], succ=[0x10260]
    =================================
    0x2b5: v2b5(0x10260) = CONST 
    0x2b8: v2b8(0x1) = CONST 
    0x2ba: v2ba(0xa0) = CONST 
    0x2bc: v2bc(0x2) = CONST 
    0x2be: v2be(0x10000000000000000000000000000000000000000) = EXP v2bc(0x2), v2ba(0xa0)
    0x2bf: v2bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2be(0x10000000000000000000000000000000000000000), v2b8(0x1)
    0x2c0: v2c0(0x4) = CONST 
    0x2c2: v2c2 = CALLDATALOAD v2c0(0x4)
    0x2c4: v2c4 = AND v2bf(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x2c6: v2c6(0x24) = CONST 
    0x2c8: v2c8 = CALLDATALOAD v2c6(0x24)
    0x2c9: v2c9 = AND v2c8, v2bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ca: v2ca(0x44) = CONST 
    0x2cc: v2cc = CALLDATALOAD v2ca(0x44)
    0x2cd: v2cd(0x531) = CONST 
    0x2d0: v2d0_0 = CALLPRIVATE v2cd(0x531), v2cc, v2c9, v2c4, v2b5(0x10260)

    Begin block 0x10260
    prev=[0x2b4], succ=[]
    =================================
    0x10261: v10261(0x40) = CONST 
    0x10263: v10263 = MLOAD v10261(0x40)
    0x10265: v10265 = ISZERO v2d0_0
    0x10266: v10266 = ISZERO v10265
    0x10268: MSTORE v10263, v10266
    0x10269: v10269(0x20) = CONST 
    0x1026b: v1026b = ADD v10269(0x20), v10263
    0x1026c: v1026c(0x40) = CONST 
    0x1026e: v1026e = MLOAD v1026c(0x40)
    0x10271: v10271 = SUB v1026b, v1026e
    0x10273: RETURN v1026e, v10271

}

function decimals()() public {
    Begin block 0x2d1
    prev=[], succ=[0x2d8, 0x2dc]
    =================================
    0x2d2: v2d2 = CALLVALUE 
    0x2d3: v2d3 = ISZERO v2d2
    0x2d4: v2d4(0x2dc) = CONST 
    0x2d7: JUMPI v2d4(0x2dc), v2d3

    Begin block 0x2d8
    prev=[0x2d1], succ=[]
    =================================
    0x2d8: v2d8(0x0) = CONST 
    0x2db: REVERT v2d8(0x0), v2d8(0x0)

    Begin block 0x2dc
    prev=[0x2d1], succ=[0x627]
    =================================
    0x2dd: v2dd(0x2e4) = CONST 
    0x2e0: v2e0(0x627) = CONST 
    0x2e3: JUMP v2e0(0x627)

    Begin block 0x627
    prev=[0x2dc], succ=[0x2e4]
    =================================
    0x628: v628(0x4) = CONST 
    0x62a: v62a = SLOAD v628(0x4)
    0x62b: v62b(0xff) = CONST 
    0x62d: v62d = AND v62b(0xff), v62a
    0x62f: JUMP v2dd(0x2e4)

    Begin block 0x2e4
    prev=[0x627], succ=[]
    =================================
    0x2e5: v2e5(0x40) = CONST 
    0x2e7: v2e7 = MLOAD v2e5(0x40)
    0x2e8: v2e8(0xff) = CONST 
    0x2ec: v2ec = AND v62d, v2e8(0xff)
    0x2ee: MSTORE v2e7, v2ec
    0x2ef: v2ef(0x20) = CONST 
    0x2f1: v2f1 = ADD v2ef(0x20), v2e7
    0x2f2: v2f2(0x40) = CONST 
    0x2f4: v2f4 = MLOAD v2f2(0x40)
    0x2f7: v2f7 = SUB v2f1, v2f4
    0x2f9: RETURN v2f4, v2f7

}

function version()() public {
    Begin block 0x2fa
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fb: v2fb = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fb
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2fa], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2fa], succ=[0x10293]
    =================================
    0x306: v306(0x10293) = CONST 
    0x309: v309(0x630) = CONST 
    0x30c: v30c_0, v30c_1 = CALLPRIVATE v309(0x630), v306(0x10293)

    Begin block 0x10293
    prev=[0x305], succ=[0x1cc0x2fa]
    =================================
    0x10294: v10294(0x40) = CONST 
    0x10296: v10296 = MLOAD v10294(0x40)
    0x10297: v10297(0x20) = CONST 
    0x1029b: MSTORE v10296, v10297(0x20)
    0x1029f: v1029f = ADD v10296, v10297(0x20)
    0x102a3: v102a3 = MLOAD v30c_0
    0x102a5: MSTORE v1029f, v102a3
    0x102a6: v102a6(0x20) = CONST 
    0x102a8: v102a8 = ADD v102a6(0x20), v1029f
    0x102ac: v102ac = MLOAD v30c_0
    0x102ae: v102ae(0x20) = CONST 
    0x102b0: v102b0 = ADD v102ae(0x20), v30c_0
    0x102b5: v102b5(0x0) = CONST 
    0x11497: v11497(0x1cc) = CONST 
    0x114b7: JUMP v11497(0x1cc)

    Begin block 0x1cc0x2fa
    prev=[0x10293, 0x1d50x2fa], succ=[0x1e40x2fa, 0x1d50x2fa]
    =================================
    0x1cc0x2fa_0x0: v1cc2fa_0 = PHI v102b5(0x0), v2fa1df
    0x1cf0x2fa: v2fa1cf = LT v1cc2fa_0, v102ac
    0x1d00x2fa: v2fa1d0 = ISZERO v2fa1cf
    0x1d10x2fa: v2fa1d1(0x1e4) = CONST 
    0x1d40x2fa: JUMPI v2fa1d1(0x1e4), v2fa1d0

    Begin block 0x1e40x2fa
    prev=[0x1cc0x2fa], succ=[0x1f80x2fa, 0x2110x2fa]
    =================================
    0x1ed0x2fa: v2fa1ed = ADD v102ac, v102a8
    0x1ef0x2fa: v2fa1ef(0x1f) = CONST 
    0x1f10x2fa: v2fa1f1 = AND v2fa1ef(0x1f), v102ac
    0x1f30x2fa: v2fa1f3 = ISZERO v2fa1f1
    0x1f40x2fa: v2fa1f4(0x211) = CONST 
    0x1f70x2fa: JUMPI v2fa1f4(0x211), v2fa1f3

    Begin block 0x1f80x2fa
    prev=[0x1e40x2fa], succ=[0x2110x2fa]
    =================================
    0x1fa0x2fa: v2fa1fa = SUB v2fa1ed, v2fa1f1
    0x1fc0x2fa: v2fa1fc = MLOAD v2fa1fa
    0x1fd0x2fa: v2fa1fd(0x1) = CONST 
    0x2000x2fa: v2fa200(0x20) = CONST 
    0x2020x2fa: v2fa202 = SUB v2fa200(0x20), v2fa1f1
    0x2030x2fa: v2fa203(0x100) = CONST 
    0x2060x2fa: v2fa206 = EXP v2fa203(0x100), v2fa202
    0x2070x2fa: v2fa207 = SUB v2fa206, v2fa1fd(0x1)
    0x2080x2fa: v2fa208 = NOT v2fa207
    0x2090x2fa: v2fa209 = AND v2fa208, v2fa1fc
    0x20b0x2fa: MSTORE v2fa1fa, v2fa209
    0x20c0x2fa: v2fa20c(0x20) = CONST 
    0x20e0x2fa: v2fa20e = ADD v2fa20c(0x20), v2fa1fa
    0x1dac0x2fa: v2fa1dac(0x211) = CONST 
    0x1dcc0x2fa: JUMP v2fa1dac(0x211)

    Begin block 0x2110x2fa
    prev=[0x1e40x2fa, 0x1f80x2fa], succ=[]
    =================================
    0x2110x2fa_0x1: v2112fa_1 = PHI v2fa20e, v2fa1ed
    0x2170x2fa: v2fa217(0x40) = CONST 
    0x2190x2fa: v2fa219 = MLOAD v2fa217(0x40)
    0x21c0x2fa: v2fa21c = SUB v2112fa_1, v2fa219
    0x21e0x2fa: RETURN v2fa219, v2fa21c

    Begin block 0x1d50x2fa
    prev=[0x1cc0x2fa], succ=[0x1cc0x2fa]
    =================================
    0x1d50x2fa_0x0: v1d52fa_0 = PHI v102b5(0x0), v2fa1df
    0x1d70x2fa: v2fa1d7 = ADD v102b0, v1d52fa_0
    0x1d80x2fa: v2fa1d8 = MLOAD v2fa1d7
    0x1db0x2fa: v2fa1db = ADD v1d52fa_0, v102a8
    0x1dc0x2fa: MSTORE v2fa1db, v2fa1d8
    0x1dd0x2fa: v2fa1dd(0x20) = CONST 
    0x1df0x2fa: v2fa1df = ADD v2fa1dd(0x20), v1d52fa_0
    0x1e00x2fa: v2fa1e0(0x1cc) = CONST 
    0x1e30x2fa: JUMP v2fa1e0(0x1cc)

}

function unitsOneEthCanBuy()() public {
    Begin block 0x30d
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30e: v30e = CALLVALUE 
    0x30f: v30f = ISZERO v30e
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30d], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30d], succ=[0x69b]
    =================================
    0x319: v319(0x114d7) = CONST 
    0x31c: v31c(0x69b) = CONST 
    0x31f: JUMP v31c(0x69b)

    Begin block 0x69b
    prev=[0x318], succ=[0x114d7]
    =================================
    0x69c: v69c(0x7) = CONST 
    0x69e: v69e = SLOAD v69c(0x7)
    0x6a0: JUMP v319(0x114d7)

    Begin block 0x114d7
    prev=[0x69b], succ=[]
    =================================
    0x114d8: v114d8(0x40) = CONST 
    0x114da: v114da = MLOAD v114d8(0x40)
    0x114dd: MSTORE v114da, v69e
    0x114de: v114de(0x20) = CONST 
    0x114e0: v114e0 = ADD v114de(0x20), v114da
    0x114e1: v114e1(0x40) = CONST 
    0x114e3: v114e3 = MLOAD v114e1(0x40)
    0x114e6: v114e6 = SUB v114e0, v114e3
    0x114e8: RETURN v114e3, v114e6

}

function balanceOf(address)() public {
    Begin block 0x320
    prev=[], succ=[0x327, 0x32b]
    =================================
    0x321: v321 = CALLVALUE 
    0x322: v322 = ISZERO v321
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x320], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x320], succ=[0x6a1]
    =================================
    0x32c: v32c(0x11508) = CONST 
    0x32f: v32f(0x1) = CONST 
    0x331: v331(0xa0) = CONST 
    0x333: v333(0x2) = CONST 
    0x335: v335(0x10000000000000000000000000000000000000000) = EXP v333(0x2), v331(0xa0)
    0x336: v336(0xffffffffffffffffffffffffffffffffffffffff) = SUB v335(0x10000000000000000000000000000000000000000), v32f(0x1)
    0x337: v337(0x4) = CONST 
    0x339: v339 = CALLDATALOAD v337(0x4)
    0x33a: v33a = AND v339, v336(0xffffffffffffffffffffffffffffffffffffffff)
    0x33b: v33b(0x6a1) = CONST 
    0x33e: JUMP v33b(0x6a1)

    Begin block 0x6a1
    prev=[0x32b], succ=[0x11508]
    =================================
    0x6a2: v6a2(0x1) = CONST 
    0x6a4: v6a4(0xa0) = CONST 
    0x6a6: v6a6(0x2) = CONST 
    0x6a8: v6a8(0x10000000000000000000000000000000000000000) = EXP v6a6(0x2), v6a4(0xa0)
    0x6a9: v6a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a8(0x10000000000000000000000000000000000000000), v6a2(0x1)
    0x6aa: v6aa = AND v6a9(0xffffffffffffffffffffffffffffffffffffffff), v33a
    0x6ab: v6ab(0x0) = CONST 
    0x6af: MSTORE v6ab(0x0), v6aa
    0x6b0: v6b0(0x20) = CONST 
    0x6b4: MSTORE v6b0(0x20), v6ab(0x0)
    0x6b5: v6b5(0x40) = CONST 
    0x6b8: v6b8 = SHA3 v6ab(0x0), v6b5(0x40)
    0x6b9: v6b9 = SLOAD v6b8
    0x6bb: JUMP v32c(0x11508)

    Begin block 0x11508
    prev=[0x6a1], succ=[]
    =================================
    0x11509: v11509(0x40) = CONST 
    0x1150b: v1150b = MLOAD v11509(0x40)
    0x1150e: MSTORE v1150b, v6b9
    0x1150f: v1150f(0x20) = CONST 
    0x11511: v11511 = ADD v1150f(0x20), v1150b
    0x11512: v11512(0x40) = CONST 
    0x11514: v11514 = MLOAD v11512(0x40)
    0x11517: v11517 = SUB v11511, v11514
    0x11519: RETURN v11514, v11517

}

function totalEthInWei()() public {
    Begin block 0x33f
    prev=[], succ=[0x346, 0x34a]
    =================================
    0x340: v340 = CALLVALUE 
    0x341: v341 = ISZERO v340
    0x342: v342(0x34a) = CONST 
    0x345: JUMPI v342(0x34a), v341

    Begin block 0x346
    prev=[0x33f], succ=[]
    =================================
    0x346: v346(0x0) = CONST 
    0x349: REVERT v346(0x0), v346(0x0)

    Begin block 0x34a
    prev=[0x33f], succ=[0x6bc]
    =================================
    0x34b: v34b(0x11539) = CONST 
    0x34e: v34e(0x6bc) = CONST 
    0x351: JUMP v34e(0x6bc)

    Begin block 0x6bc
    prev=[0x34a], succ=[0x11539]
    =================================
    0x6bd: v6bd(0x8) = CONST 
    0x6bf: v6bf = SLOAD v6bd(0x8)
    0x6c1: JUMP v34b(0x11539)

    Begin block 0x11539
    prev=[0x6bc], succ=[]
    =================================
    0x1153a: v1153a(0x40) = CONST 
    0x1153c: v1153c = MLOAD v1153a(0x40)
    0x1153f: MSTORE v1153c, v6bf
    0x11540: v11540(0x20) = CONST 
    0x11542: v11542 = ADD v11540(0x20), v1153c
    0x11543: v11543(0x40) = CONST 
    0x11545: v11545 = MLOAD v11543(0x40)
    0x11548: v11548 = SUB v11542, v11545
    0x1154a: RETURN v11545, v11548

}

function symbol()() public {
    Begin block 0x352
    prev=[], succ=[0x359, 0x35d]
    =================================
    0x353: v353 = CALLVALUE 
    0x354: v354 = ISZERO v353
    0x355: v355(0x35d) = CONST 
    0x358: JUMPI v355(0x35d), v354

    Begin block 0x359
    prev=[0x352], succ=[]
    =================================
    0x359: v359(0x0) = CONST 
    0x35c: REVERT v359(0x0), v359(0x0)

    Begin block 0x35d
    prev=[0x352], succ=[0x1156a]
    =================================
    0x35e: v35e(0x1156a) = CONST 
    0x361: v361(0x6c2) = CONST 
    0x364: v364_0, v364_1 = CALLPRIVATE v361(0x6c2), v35e(0x1156a)

    Begin block 0x1156a
    prev=[0x35d], succ=[0x1cc0x352]
    =================================
    0x1156b: v1156b(0x40) = CONST 
    0x1156d: v1156d = MLOAD v1156b(0x40)
    0x1156e: v1156e(0x20) = CONST 
    0x11572: MSTORE v1156d, v1156e(0x20)
    0x11576: v11576 = ADD v1156d, v1156e(0x20)
    0x1157a: v1157a = MLOAD v364_0
    0x1157c: MSTORE v11576, v1157a
    0x1157d: v1157d(0x20) = CONST 
    0x1157f: v1157f = ADD v1157d(0x20), v11576
    0x11583: v11583 = MLOAD v364_0
    0x11585: v11585(0x20) = CONST 
    0x11587: v11587 = ADD v11585(0x20), v364_0
    0x1158c: v1158c(0x0) = CONST 
    0x1276e: v1276e(0x1cc) = CONST 
    0x1278e: JUMP v1276e(0x1cc)

    Begin block 0x1cc0x352
    prev=[0x1d50x352, 0x1156a], succ=[0x1d50x352, 0x1e40x352]
    =================================
    0x1cc0x352_0x0: v1cc352_0 = PHI v1158c(0x0), v3521df
    0x1cf0x352: v3521cf = LT v1cc352_0, v11583
    0x1d00x352: v3521d0 = ISZERO v3521cf
    0x1d10x352: v3521d1(0x1e4) = CONST 
    0x1d40x352: JUMPI v3521d1(0x1e4), v3521d0

    Begin block 0x1d50x352
    prev=[0x1cc0x352], succ=[0x1cc0x352]
    =================================
    0x1d50x352_0x0: v1d5352_0 = PHI v1158c(0x0), v3521df
    0x1d70x352: v3521d7 = ADD v11587, v1d5352_0
    0x1d80x352: v3521d8 = MLOAD v3521d7
    0x1db0x352: v3521db = ADD v1d5352_0, v1157f
    0x1dc0x352: MSTORE v3521db, v3521d8
    0x1dd0x352: v3521dd(0x20) = CONST 
    0x1df0x352: v3521df = ADD v3521dd(0x20), v1d5352_0
    0x1e00x352: v3521e0(0x1cc) = CONST 
    0x1e30x352: JUMP v3521e0(0x1cc)

    Begin block 0x1e40x352
    prev=[0x1cc0x352], succ=[0x2110x352, 0x1f80x352]
    =================================
    0x1ed0x352: v3521ed = ADD v11583, v1157f
    0x1ef0x352: v3521ef(0x1f) = CONST 
    0x1f10x352: v3521f1 = AND v3521ef(0x1f), v11583
    0x1f30x352: v3521f3 = ISZERO v3521f1
    0x1f40x352: v3521f4(0x211) = CONST 
    0x1f70x352: JUMPI v3521f4(0x211), v3521f3

    Begin block 0x2110x352
    prev=[0x1e40x352, 0x1f80x352], succ=[]
    =================================
    0x2110x352_0x1: v211352_1 = PHI v35220e, v3521ed
    0x2170x352: v352217(0x40) = CONST 
    0x2190x352: v352219 = MLOAD v352217(0x40)
    0x21c0x352: v35221c = SUB v211352_1, v352219
    0x21e0x352: RETURN v352219, v35221c

    Begin block 0x1f80x352
    prev=[0x1e40x352], succ=[0x2110x352]
    =================================
    0x1fa0x352: v3521fa = SUB v3521ed, v3521f1
    0x1fc0x352: v3521fc = MLOAD v3521fa
    0x1fd0x352: v3521fd(0x1) = CONST 
    0x2000x352: v352200(0x20) = CONST 
    0x2020x352: v352202 = SUB v352200(0x20), v3521f1
    0x2030x352: v352203(0x100) = CONST 
    0x2060x352: v352206 = EXP v352203(0x100), v352202
    0x2070x352: v352207 = SUB v352206, v3521fd(0x1)
    0x2080x352: v352208 = NOT v352207
    0x2090x352: v352209 = AND v352208, v3521fc
    0x20b0x352: MSTORE v3521fa, v352209
    0x20c0x352: v35220c(0x20) = CONST 
    0x20e0x352: v35220e = ADD v35220c(0x20), v3521fa
    0x1dac0x352: v3521dac(0x211) = CONST 
    0x1dcc0x352: JUMP v3521dac(0x211)

}

function transfer(address,uint256)() public {
    Begin block 0x365
    prev=[], succ=[0x36c, 0x370]
    =================================
    0x366: v366 = CALLVALUE 
    0x367: v367 = ISZERO v366
    0x368: v368(0x370) = CONST 
    0x36b: JUMPI v368(0x370), v367

    Begin block 0x36c
    prev=[0x365], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: REVERT v36c(0x0), v36c(0x0)

    Begin block 0x370
    prev=[0x365], succ=[0x127ae]
    =================================
    0x371: v371(0x127ae) = CONST 
    0x374: v374(0x1) = CONST 
    0x376: v376(0xa0) = CONST 
    0x378: v378(0x2) = CONST 
    0x37a: v37a(0x10000000000000000000000000000000000000000) = EXP v378(0x2), v376(0xa0)
    0x37b: v37b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37a(0x10000000000000000000000000000000000000000), v374(0x1)
    0x37c: v37c(0x4) = CONST 
    0x37e: v37e = CALLDATALOAD v37c(0x4)
    0x37f: v37f = AND v37e, v37b(0xffffffffffffffffffffffffffffffffffffffff)
    0x380: v380(0x24) = CONST 
    0x382: v382 = CALLDATALOAD v380(0x24)
    0x383: v383(0x72d) = CONST 
    0x386: v386_0 = CALLPRIVATE v383(0x72d), v382, v37f, v371(0x127ae)

    Begin block 0x127ae
    prev=[0x370], succ=[]
    =================================
    0x127af: v127af(0x40) = CONST 
    0x127b1: v127b1 = MLOAD v127af(0x40)
    0x127b3: v127b3 = ISZERO v386_0
    0x127b4: v127b4 = ISZERO v127b3
    0x127b6: MSTORE v127b1, v127b4
    0x127b7: v127b7(0x20) = CONST 
    0x127b9: v127b9 = ADD v127b7(0x20), v127b1
    0x127ba: v127ba(0x40) = CONST 
    0x127bc: v127bc = MLOAD v127ba(0x40)
    0x127bf: v127bf = SUB v127b9, v127bc
    0x127c1: RETURN v127bc, v127bf

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x387
    prev=[], succ=[0x38e, 0x392]
    =================================
    0x388: v388 = CALLVALUE 
    0x389: v389 = ISZERO v388
    0x38a: v38a(0x392) = CONST 
    0x38d: JUMPI v38a(0x392), v389

    Begin block 0x38e
    prev=[0x387], succ=[]
    =================================
    0x38e: v38e(0x0) = CONST 
    0x391: REVERT v38e(0x0), v38e(0x0)

    Begin block 0x392
    prev=[0x387], succ=[0x7d0]
    =================================
    0x393: v393(0x127e1) = CONST 
    0x396: v396(0x4) = CONST 
    0x399: v399 = CALLDATALOAD v396(0x4)
    0x39a: v39a(0x1) = CONST 
    0x39c: v39c(0xa0) = CONST 
    0x39e: v39e(0x2) = CONST 
    0x3a0: v3a0(0x10000000000000000000000000000000000000000) = EXP v39e(0x2), v39c(0xa0)
    0x3a1: v3a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a0(0x10000000000000000000000000000000000000000), v39a(0x1)
    0x3a2: v3a2 = AND v3a1(0xffffffffffffffffffffffffffffffffffffffff), v399
    0x3a4: v3a4(0x24) = CONST 
    0x3a7: v3a7 = CALLDATALOAD v3a4(0x24)
    0x3aa: v3aa(0x64) = CONST 
    0x3ad: v3ad(0x44) = CONST 
    0x3af: v3af = CALLDATALOAD v3ad(0x44)
    0x3b2: v3b2 = ADD v3af, v3a4(0x24)
    0x3b5: v3b5 = ADD v396(0x4), v3af
    0x3b6: v3b6 = CALLDATALOAD v3b5
    0x3b8: v3b8(0x20) = CONST 
    0x3ba: v3ba(0x1f) = CONST 
    0x3bd: v3bd = ADD v3b6, v3ba(0x1f)
    0x3c0: v3c0 = DIV v3bd, v3b8(0x20)
    0x3c2: v3c2 = MUL v3b8(0x20), v3c0
    0x3c3: v3c3 = ADD v3c2, v3b8(0x20)
    0x3c4: v3c4(0x40) = CONST 
    0x3c6: v3c6 = MLOAD v3c4(0x40)
    0x3c9: v3c9 = ADD v3c6, v3c3
    0x3ca: v3ca(0x40) = CONST 
    0x3cc: MSTORE v3ca(0x40), v3c9
    0x3cf: MSTORE v3c6, v3b6
    0x3d3: v3d3(0x20) = CONST 
    0x3d6: v3d6 = ADD v3c6, v3d3(0x20)
    0x3dc: CALLDATACOPY v3d6, v3b2, v3b6
    0x3e1: v3e1(0x7d0) = CONST 
    0x3eb: JUMP v3e1(0x7d0)

    Begin block 0x7d0
    prev=[0x392], succ=[0x8f9]
    =================================
    0x7d1: v7d1(0x1) = CONST 
    0x7d3: v7d3(0xa0) = CONST 
    0x7d5: v7d5(0x2) = CONST 
    0x7d7: v7d7(0x10000000000000000000000000000000000000000) = EXP v7d5(0x2), v7d3(0xa0)
    0x7d8: v7d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d7(0x10000000000000000000000000000000000000000), v7d1(0x1)
    0x7d9: v7d9 = CALLER 
    0x7db: v7db = AND v7d8(0xffffffffffffffffffffffffffffffffffffffff), v7d9
    0x7dc: v7dc(0x0) = CONST 
    0x7e0: MSTORE v7dc(0x0), v7db
    0x7e1: v7e1(0x1) = CONST 
    0x7e3: v7e3(0x20) = CONST 
    0x7e7: MSTORE v7e3(0x20), v7e1(0x1)
    0x7e8: v7e8(0x40) = CONST 
    0x7ec: v7ec = SHA3 v7dc(0x0), v7e8(0x40)
    0x7ef: v7ef = AND v3a2, v7d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f2: MSTORE v7dc(0x0), v7ef
    0x7f6: MSTORE v7e3(0x20), v7ec
    0x7f9: v7f9 = SHA3 v7dc(0x0), v7e8(0x40)
    0x7fc: SSTORE v7f9, v3a7
    0x801: v801(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x825: v825 = MLOAD v7e8(0x40)
    0x828: MSTORE v825, v3a7
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v825
    0x82c: v82c(0x40) = CONST 
    0x82e: v82e = MLOAD v82c(0x40)
    0x831: v831 = SUB v82b, v82e
    0x833: LOG3 v82e, v831, v801(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v7db, v7ef
    0x835: v835(0x1) = CONST 
    0x837: v837(0xa0) = CONST 
    0x839: v839(0x2) = CONST 
    0x83b: v83b(0x10000000000000000000000000000000000000000) = EXP v839(0x2), v837(0xa0)
    0x83c: v83c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83b(0x10000000000000000000000000000000000000000), v835(0x1)
    0x83d: v83d = AND v83c(0xffffffffffffffffffffffffffffffffffffffff), v3a2
    0x83e: v83e(0x40) = CONST 
    0x840: v840 = MLOAD v83e(0x40)
    0x841: v841(0x72656365697665417070726f76616c28616464726573732c75696e743235362c) = CONST 
    0x863: MSTORE v840, v841(0x72656365697665417070726f76616c28616464726573732c75696e743235362c)
    0x864: v864(0x616464726573732c627974657329000000000000000000000000000000000000) = CONST 
    0x885: v885(0x20) = CONST 
    0x888: v888 = ADD v840, v885(0x20)
    0x889: MSTORE v888, v864(0x616464726573732c627974657329000000000000000000000000000000000000)
    0x88a: v88a(0x2e) = CONST 
    0x88c: v88c = ADD v88a(0x2e), v840
    0x88d: v88d(0x40) = CONST 
    0x88f: v88f = MLOAD v88d(0x40)
    0x892: v892 = SUB v88c, v88f
    0x894: v894 = SHA3 v88f, v892
    0x895: v895(0xe0) = CONST 
    0x897: v897(0x2) = CONST 
    0x899: v899(0x100000000000000000000000000000000000000000000000000000000) = EXP v897(0x2), v895(0xe0)
    0x89b: v89b = DIV v894, v899(0x100000000000000000000000000000000000000000000000000000000)
    0x89c: v89c = CALLER 
    0x89e: v89e = ADDRESS 
    0x8a0: v8a0(0x40) = CONST 
    0x8a2: v8a2 = MLOAD v8a0(0x40)
    0x8a4: v8a4(0xffffffff) = CONST 
    0x8a9: v8a9 = AND v8a4(0xffffffff), v89b
    0x8aa: v8aa(0xe0) = CONST 
    0x8ac: v8ac(0x2) = CONST 
    0x8ae: v8ae(0x100000000000000000000000000000000000000000000000000000000) = EXP v8ac(0x2), v8aa(0xe0)
    0x8af: v8af = MUL v8ae(0x100000000000000000000000000000000000000000000000000000000), v8a9
    0x8b1: MSTORE v8a2, v8af
    0x8b2: v8b2(0x4) = CONST 
    0x8b4: v8b4 = ADD v8b2(0x4), v8a2
    0x8b7: v8b7(0x1) = CONST 
    0x8b9: v8b9(0xa0) = CONST 
    0x8bb: v8bb(0x2) = CONST 
    0x8bd: v8bd(0x10000000000000000000000000000000000000000) = EXP v8bb(0x2), v8b9(0xa0)
    0x8be: v8be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bd(0x10000000000000000000000000000000000000000), v8b7(0x1)
    0x8bf: v8bf = AND v8be(0xffffffffffffffffffffffffffffffffffffffff), v89c
    0x8c0: v8c0(0x1) = CONST 
    0x8c2: v8c2(0xa0) = CONST 
    0x8c4: v8c4(0x2) = CONST 
    0x8c6: v8c6(0x10000000000000000000000000000000000000000) = EXP v8c4(0x2), v8c2(0xa0)
    0x8c7: v8c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c6(0x10000000000000000000000000000000000000000), v8c0(0x1)
    0x8c8: v8c8 = AND v8c7(0xffffffffffffffffffffffffffffffffffffffff), v8bf
    0x8ca: MSTORE v8b4, v8c8
    0x8cb: v8cb(0x20) = CONST 
    0x8cd: v8cd = ADD v8cb(0x20), v8b4
    0x8d0: MSTORE v8cd, v3a7
    0x8d1: v8d1(0x20) = CONST 
    0x8d3: v8d3 = ADD v8d1(0x20), v8cd
    0x8d5: v8d5(0x1) = CONST 
    0x8d7: v8d7(0xa0) = CONST 
    0x8d9: v8d9(0x2) = CONST 
    0x8db: v8db(0x10000000000000000000000000000000000000000) = EXP v8d9(0x2), v8d7(0xa0)
    0x8dc: v8dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8db(0x10000000000000000000000000000000000000000), v8d5(0x1)
    0x8dd: v8dd = AND v8dc(0xffffffffffffffffffffffffffffffffffffffff), v89e
    0x8de: v8de(0x1) = CONST 
    0x8e0: v8e0(0xa0) = CONST 
    0x8e2: v8e2(0x2) = CONST 
    0x8e4: v8e4(0x10000000000000000000000000000000000000000) = EXP v8e2(0x2), v8e0(0xa0)
    0x8e5: v8e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e4(0x10000000000000000000000000000000000000000), v8de(0x1)
    0x8e6: v8e6 = AND v8e5(0xffffffffffffffffffffffffffffffffffffffff), v8dd
    0x8e8: MSTORE v8d3, v8e6
    0x8e9: v8e9(0x20) = CONST 
    0x8eb: v8eb = ADD v8e9(0x20), v8d3
    0x8ee: v8ee = MLOAD v3c6
    0x8f0: v8f0(0x20) = CONST 
    0x8f2: v8f2 = ADD v8f0(0x20), v3c6
    0x8f7: v8f7(0x0) = CONST 
    0x6dac: v6dac(0x8f9) = CONST 
    0x6dcc: JUMP v6dac(0x8f9)

    Begin block 0x8f9
    prev=[0x7d0, 0x902], succ=[0x902, 0x911]
    =================================
    0x8f9_0x0: v8f9_0 = PHI v8f7(0x0), v90c
    0x8fc: v8fc = LT v8f9_0, v8ee
    0x8fd: v8fd = ISZERO v8fc
    0x8fe: v8fe(0x911) = CONST 
    0x901: JUMPI v8fe(0x911), v8fd

    Begin block 0x902
    prev=[0x8f9], succ=[0x8f9]
    =================================
    0x902_0x0: v902_0 = PHI v8f7(0x0), v90c
    0x904: v904 = ADD v8f2, v902_0
    0x905: v905 = MLOAD v904
    0x908: v908 = ADD v902_0, v8eb
    0x909: MSTORE v908, v905
    0x90a: v90a(0x20) = CONST 
    0x90c: v90c = ADD v90a(0x20), v902_0
    0x90d: v90d(0x8f9) = CONST 
    0x910: JUMP v90d(0x8f9)

    Begin block 0x911
    prev=[0x8f9], succ=[0x925, 0x93e]
    =================================
    0x91a: v91a = ADD v8ee, v8eb
    0x91c: v91c(0x1f) = CONST 
    0x91e: v91e = AND v91c(0x1f), v8ee
    0x920: v920 = ISZERO v91e
    0x921: v921(0x93e) = CONST 
    0x924: JUMPI v921(0x93e), v920

    Begin block 0x925
    prev=[0x911], succ=[0x93e]
    =================================
    0x927: v927 = SUB v91a, v91e
    0x929: v929 = MLOAD v927
    0x92a: v92a(0x1) = CONST 
    0x92d: v92d(0x20) = CONST 
    0x92f: v92f = SUB v92d(0x20), v91e
    0x930: v930(0x100) = CONST 
    0x933: v933 = EXP v930(0x100), v92f
    0x934: v934 = SUB v933, v92a(0x1)
    0x935: v935 = NOT v934
    0x936: v936 = AND v935, v929
    0x938: MSTORE v927, v936
    0x939: v939(0x20) = CONST 
    0x93b: v93b = ADD v939(0x20), v927
    0x77ac: v77ac(0x93e) = CONST 
    0x77cc: JUMP v77ac(0x93e)

    Begin block 0x93e
    prev=[0x911, 0x925], succ=[0x962, 0x966]
    =================================
    0x93e_0x1: v93e_1 = PHI v91a, v93b
    0x946: v946(0x0) = CONST 
    0x948: v948(0x40) = CONST 
    0x94a: v94a = MLOAD v948(0x40)
    0x94d: v94d = SUB v93e_1, v94a
    0x94f: v94f(0x0) = CONST 
    0x952: v952(0x646e) = CONST 
    0x955: v955 = GAS 
    0x956: v956 = SUB v955, v952(0x646e)
    0x957: v957 = CALL v956, v83d, v94f(0x0), v94a, v94d, v94a, v946(0x0)
    0x95c: v95c = ISZERO v957
    0x95d: v95d = ISZERO v95c
    0x95e: v95e(0x966) = CONST 
    0x961: JUMPI v95e(0x966), v95d

    Begin block 0x962
    prev=[0x93e], succ=[]
    =================================
    0x962: v962(0x0) = CONST 
    0x965: REVERT v962(0x0), v962(0x0)

    Begin block 0x966
    prev=[0x93e], succ=[0x127e1]
    =================================
    0x968: v968(0x1) = CONST 
    0x96f: JUMP v393(0x127e1)

    Begin block 0x127e1
    prev=[0x966], succ=[]
    =================================
    0x127e2: v127e2(0x40) = CONST 
    0x127e4: v127e4 = MLOAD v127e2(0x40)
    0x127e6: v127e6 = ISZERO v968(0x1)
    0x127e7: v127e7 = ISZERO v127e6
    0x127e9: MSTORE v127e4, v127e7
    0x127ea: v127ea(0x20) = CONST 
    0x127ec: v127ec = ADD v127ea(0x20), v127e4
    0x127ed: v127ed(0x40) = CONST 
    0x127ef: v127ef = MLOAD v127ed(0x40)
    0x127f2: v127f2 = SUB v127ec, v127ef
    0x127f4: RETURN v127ef, v127f2

}

function allowance(address,address)() public {
    Begin block 0x3ec
    prev=[], succ=[0x3f3, 0x3f7]
    =================================
    0x3ed: v3ed = CALLVALUE 
    0x3ee: v3ee = ISZERO v3ed
    0x3ef: v3ef(0x3f7) = CONST 
    0x3f2: JUMPI v3ef(0x3f7), v3ee

    Begin block 0x3f3
    prev=[0x3ec], succ=[]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: REVERT v3f3(0x0), v3f3(0x0)

    Begin block 0x3f7
    prev=[0x3ec], succ=[0x970]
    =================================
    0x3f8: v3f8(0x12814) = CONST 
    0x3fb: v3fb(0x1) = CONST 
    0x3fd: v3fd(0xa0) = CONST 
    0x3ff: v3ff(0x2) = CONST 
    0x401: v401(0x10000000000000000000000000000000000000000) = EXP v3ff(0x2), v3fd(0xa0)
    0x402: v402(0xffffffffffffffffffffffffffffffffffffffff) = SUB v401(0x10000000000000000000000000000000000000000), v3fb(0x1)
    0x403: v403(0x4) = CONST 
    0x405: v405 = CALLDATALOAD v403(0x4)
    0x407: v407 = AND v402(0xffffffffffffffffffffffffffffffffffffffff), v405
    0x409: v409(0x24) = CONST 
    0x40b: v40b = CALLDATALOAD v409(0x24)
    0x40c: v40c = AND v40b, v402(0xffffffffffffffffffffffffffffffffffffffff)
    0x40d: v40d(0x970) = CONST 
    0x410: JUMP v40d(0x970)

    Begin block 0x970
    prev=[0x3f7], succ=[0x12814]
    =================================
    0x971: v971(0x1) = CONST 
    0x973: v973(0xa0) = CONST 
    0x975: v975(0x2) = CONST 
    0x977: v977(0x10000000000000000000000000000000000000000) = EXP v975(0x2), v973(0xa0)
    0x978: v978(0xffffffffffffffffffffffffffffffffffffffff) = SUB v977(0x10000000000000000000000000000000000000000), v971(0x1)
    0x97b: v97b = AND v978(0xffffffffffffffffffffffffffffffffffffffff), v407
    0x97c: v97c(0x0) = CONST 
    0x980: MSTORE v97c(0x0), v97b
    0x981: v981(0x1) = CONST 
    0x983: v983(0x20) = CONST 
    0x987: MSTORE v983(0x20), v981(0x1)
    0x988: v988(0x40) = CONST 
    0x98c: v98c = SHA3 v97c(0x0), v988(0x40)
    0x990: v990 = AND v978(0xffffffffffffffffffffffffffffffffffffffff), v40c
    0x992: MSTORE v97c(0x0), v990
    0x996: MSTORE v983(0x20), v98c
    0x997: v997 = SHA3 v97c(0x0), v988(0x40)
    0x998: v998 = SLOAD v997
    0x99a: JUMP v3f8(0x12814)

    Begin block 0x12814
    prev=[0x970], succ=[]
    =================================
    0x12815: v12815(0x40) = CONST 
    0x12817: v12817 = MLOAD v12815(0x40)
    0x1281a: MSTORE v12817, v998
    0x1281b: v1281b(0x20) = CONST 
    0x1281d: v1281d = ADD v1281b(0x20), v12817
    0x1281e: v1281e(0x40) = CONST 
    0x12820: v12820 = MLOAD v1281e(0x40)
    0x12823: v12823 = SUB v1281d, v12820
    0x12825: RETURN v12820, v12823

}

function 0x411(v411arg0) private {
    Begin block 0x411
    prev=[], succ=[0x461, 0x12845]
    =================================
    0x412: v412(0x3) = CONST 
    0x415: v415 = SLOAD v412(0x3)
    0x416: v416(0x1) = CONST 
    0x419: v419(0x1) = CONST 
    0x41b: v41b = AND v419(0x1), v415
    0x41c: v41c = ISZERO v41b
    0x41d: v41d(0x100) = CONST 
    0x420: v420 = MUL v41d(0x100), v41c
    0x421: v421 = SUB v420, v416(0x1)
    0x422: v422 = AND v421, v415
    0x423: v423(0x2) = CONST 
    0x426: v426 = DIV v422, v423(0x2)
    0x428: v428(0x1f) = CONST 
    0x42a: v42a = ADD v428(0x1f), v426
    0x42b: v42b(0x20) = CONST 
    0x42f: v42f = DIV v42a, v42b(0x20)
    0x430: v430 = MUL v42f, v42b(0x20)
    0x431: v431(0x20) = CONST 
    0x433: v433 = ADD v431(0x20), v430
    0x434: v434(0x40) = CONST 
    0x436: v436 = MLOAD v434(0x40)
    0x439: v439 = ADD v436, v433
    0x43a: v43a(0x40) = CONST 
    0x43c: MSTORE v43a(0x40), v439
    0x443: MSTORE v436, v426
    0x444: v444(0x20) = CONST 
    0x446: v446 = ADD v444(0x20), v436
    0x449: v449 = SLOAD v412(0x3)
    0x44a: v44a(0x1) = CONST 
    0x44d: v44d(0x1) = CONST 
    0x44f: v44f = AND v44d(0x1), v449
    0x450: v450 = ISZERO v44f
    0x451: v451(0x100) = CONST 
    0x454: v454 = MUL v451(0x100), v450
    0x455: v455 = SUB v454, v44a(0x1)
    0x456: v456 = AND v455, v449
    0x457: v457(0x2) = CONST 
    0x45a: v45a = DIV v456, v457(0x2)
    0x45c: v45c = ISZERO v45a
    0x45d: v45d(0x12845) = CONST 
    0x460: JUMPI v45d(0x12845), v45c

    Begin block 0x461
    prev=[0x411], succ=[0x469, 0x47c0x411]
    =================================
    0x462: v462(0x1f) = CONST 
    0x464: v464 = LT v462(0x1f), v45a
    0x465: v465(0x47c) = CONST 
    0x468: JUMPI v465(0x47c), v464

    Begin block 0x469
    prev=[0x461], succ=[0x1286c]
    =================================
    0x469: v469(0x100) = CONST 
    0x46e: v46e = SLOAD v412(0x3)
    0x46f: v46f = DIV v46e, v469(0x100)
    0x470: v470 = MUL v46f, v469(0x100)
    0x472: MSTORE v446, v470
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v446
    0x478: v478(0x1286c) = CONST 
    0x47b: JUMP v478(0x1286c)

    Begin block 0x1286c
    prev=[0x469], succ=[]
    =================================
    0x12873: RETURNPRIVATE v411arg0, v436, v411arg0

    Begin block 0x47c0x411
    prev=[0x461], succ=[0x48a0x411]
    =================================
    0x47e0x411: v41147e = ADD v446, v45a
    0x4810x411: v411481(0x0) = CONST 
    0x4830x411: MSTORE v411481(0x0), v412(0x3)
    0x4840x411: v411484(0x20) = CONST 
    0x4860x411: v411486(0x0) = CONST 
    0x4880x411: v411488 = SHA3 v411486(0x0), v411484(0x20)
    0x27ac0x411: v41127ac(0x48a) = CONST 
    0x27cc0x411: JUMP v41127ac(0x48a)

    Begin block 0x48a0x411
    prev=[0x48a0x411, 0x47c0x411], succ=[0x48a0x411, 0x49e0x411]
    =================================
    0x48a0x411_0x0: v48a411_0 = PHI v446, v411496
    0x48a0x411_0x1: v48a411_1 = PHI v411492, v411488
    0x48c0x411: v41148c = SLOAD v48a411_1
    0x48e0x411: MSTORE v48a411_0, v41148c
    0x4900x411: v411490(0x1) = CONST 
    0x4920x411: v411492 = ADD v411490(0x1), v48a411_1
    0x4940x411: v411494(0x20) = CONST 
    0x4960x411: v411496 = ADD v411494(0x20), v48a411_0
    0x4990x411: v411499 = GT v41147e, v411496
    0x49a0x411: v41149a(0x48a) = CONST 
    0x49d0x411: JUMPI v41149a(0x48a), v411499

    Begin block 0x49e0x411
    prev=[0x48a0x411], succ=[0x1299f0x411]
    =================================
    0x4a00x411: v4114a0 = SUB v411496, v41147e
    0x4a10x411: v4114a1(0x1f) = CONST 
    0x4a30x411: v4114a3 = AND v4114a1(0x1f), v4114a0
    0x4a50x411: v4114a5 = ADD v41147e, v4114a3
    0x31ac0x411: v41131ac(0x1299f) = CONST 
    0x31cc0x411: JUMP v41131ac(0x1299f)

    Begin block 0x1299f0x411
    prev=[0x49e0x411], succ=[]
    =================================
    0x129a60x411: RETURNPRIVATE v411arg0, v436, v411arg0

    Begin block 0x12845
    prev=[0x411], succ=[]
    =================================
    0x1284c: RETURNPRIVATE v411arg0, v436, v411arg0

}

function 0x4af(v4afarg0, v4afarg1, v4afarg2) private {
    Begin block 0x4af
    prev=[], succ=[0x129c6]
    =================================
    0x4b0: v4b0(0x1) = CONST 
    0x4b2: v4b2(0xa0) = CONST 
    0x4b4: v4b4(0x2) = CONST 
    0x4b6: v4b6(0x10000000000000000000000000000000000000000) = EXP v4b4(0x2), v4b2(0xa0)
    0x4b7: v4b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b6(0x10000000000000000000000000000000000000000), v4b0(0x1)
    0x4b8: v4b8 = CALLER 
    0x4ba: v4ba = AND v4b7(0xffffffffffffffffffffffffffffffffffffffff), v4b8
    0x4bb: v4bb(0x0) = CONST 
    0x4bf: MSTORE v4bb(0x0), v4ba
    0x4c0: v4c0(0x1) = CONST 
    0x4c2: v4c2(0x20) = CONST 
    0x4c6: MSTORE v4c2(0x20), v4c0(0x1)
    0x4c7: v4c7(0x40) = CONST 
    0x4cb: v4cb = SHA3 v4bb(0x0), v4c7(0x40)
    0x4ce: v4ce = AND v4afarg1, v4b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d1: MSTORE v4bb(0x0), v4ce
    0x4d5: MSTORE v4c2(0x20), v4cb
    0x4d8: v4d8 = SHA3 v4bb(0x0), v4c7(0x40)
    0x4db: SSTORE v4d8, v4afarg0
    0x4e0: v4e0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x504: v504 = MLOAD v4c7(0x40)
    0x507: MSTORE v504, v4afarg0
    0x508: v508(0x20) = CONST 
    0x50a: v50a = ADD v508(0x20), v504
    0x50b: v50b(0x40) = CONST 
    0x50d: v50d = MLOAD v50b(0x40)
    0x510: v510 = SUB v50a, v50d
    0x512: LOG3 v50d, v510, v4e0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v4ba, v4ce
    0x514: v514(0x1) = CONST 
    0x3bac: v3bac(0x129c6) = CONST 
    0x3bcc: JUMP v3bac(0x129c6)

    Begin block 0x129c6
    prev=[0x4af], succ=[]
    =================================
    0x129cb: RETURNPRIVATE v4afarg2, v514(0x1)

}

function 0x531(v531arg0, v531arg1, v531arg2, v531arg3) private {
    Begin block 0x531
    prev=[], succ=[0x555, 0x581]
    =================================
    0x532: v532(0x1) = CONST 
    0x534: v534(0xa0) = CONST 
    0x536: v536(0x2) = CONST 
    0x538: v538(0x10000000000000000000000000000000000000000) = EXP v536(0x2), v534(0xa0)
    0x539: v539(0xffffffffffffffffffffffffffffffffffffffff) = SUB v538(0x10000000000000000000000000000000000000000), v532(0x1)
    0x53b: v53b = AND v531arg2, v539(0xffffffffffffffffffffffffffffffffffffffff)
    0x53c: v53c(0x0) = CONST 
    0x540: MSTORE v53c(0x0), v53b
    0x541: v541(0x20) = CONST 
    0x545: MSTORE v541(0x20), v53c(0x0)
    0x546: v546(0x40) = CONST 
    0x549: v549 = SHA3 v53c(0x0), v546(0x40)
    0x54a: v54a = SLOAD v549
    0x54d: v54d = LT v54a, v531arg0
    0x54f: v54f = ISZERO v54d
    0x551: v551(0x581) = CONST 
    0x554: JUMPI v551(0x581), v54d

    Begin block 0x555
    prev=[0x531], succ=[0x581]
    =================================
    0x556: v556(0x1) = CONST 
    0x558: v558(0xa0) = CONST 
    0x55a: v55a(0x2) = CONST 
    0x55c: v55c(0x10000000000000000000000000000000000000000) = EXP v55a(0x2), v558(0xa0)
    0x55d: v55d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55c(0x10000000000000000000000000000000000000000), v556(0x1)
    0x560: v560 = AND v531arg2, v55d(0xffffffffffffffffffffffffffffffffffffffff)
    0x561: v561(0x0) = CONST 
    0x565: MSTORE v561(0x0), v560
    0x566: v566(0x1) = CONST 
    0x568: v568(0x20) = CONST 
    0x56c: MSTORE v568(0x20), v566(0x1)
    0x56d: v56d(0x40) = CONST 
    0x571: v571 = SHA3 v561(0x0), v56d(0x40)
    0x572: v572 = CALLER 
    0x575: v575 = AND v55d(0xffffffffffffffffffffffffffffffffffffffff), v572
    0x577: MSTORE v561(0x0), v575
    0x57a: MSTORE v568(0x20), v571
    0x57b: v57b = SHA3 v561(0x0), v56d(0x40)
    0x57c: v57c = SLOAD v57b
    0x57f: v57f = LT v57c, v531arg0
    0x580: v580 = ISZERO v57f
    0x45ac: v45ac(0x581) = CONST 
    0x45cc: JUMP v45ac(0x581)

    Begin block 0x581
    prev=[0x531, 0x555], succ=[0x588, 0x58d]
    =================================
    0x581_0x0: v581_0 = PHI v54f, v580
    0x583: v583 = ISZERO v581_0
    0x584: v584(0x58d) = CONST 
    0x587: JUMPI v584(0x58d), v583

    Begin block 0x588
    prev=[0x581], succ=[0x58d]
    =================================
    0x589: v589(0x0) = CONST 
    0x58c: v58c = GT v531arg0, v589(0x0)
    0x4fac: v4fac(0x58d) = CONST 
    0x4fcc: JUMP v4fac(0x58d)

    Begin block 0x58d
    prev=[0x581, 0x588], succ=[0x593, 0x61c]
    =================================
    0x58d_0x0: v58d_0 = PHI v54f, v580, v58c
    0x58e: v58e = ISZERO v58d_0
    0x58f: v58f(0x61c) = CONST 
    0x592: JUMPI v58f(0x61c), v58e

    Begin block 0x593
    prev=[0x58d], succ=[0x12893]
    =================================
    0x593: v593(0x1) = CONST 
    0x595: v595(0xa0) = CONST 
    0x597: v597(0x2) = CONST 
    0x599: v599(0x10000000000000000000000000000000000000000) = EXP v597(0x2), v595(0xa0)
    0x59a: v59a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v599(0x10000000000000000000000000000000000000000), v593(0x1)
    0x59d: v59d = AND v531arg1, v59a(0xffffffffffffffffffffffffffffffffffffffff)
    0x59e: v59e(0x0) = CONST 
    0x5a2: MSTORE v59e(0x0), v59d
    0x5a3: v5a3(0x20) = CONST 
    0x5a7: MSTORE v5a3(0x20), v59e(0x0)
    0x5a8: v5a8(0x40) = CONST 
    0x5ac: v5ac = SHA3 v59e(0x0), v5a8(0x40)
    0x5ae: v5ae = SLOAD v5ac
    0x5b0: v5b0 = ADD v531arg0, v5ae
    0x5b2: SSTORE v5ac, v5b0
    0x5b5: v5b5 = AND v59a(0xffffffffffffffffffffffffffffffffffffffff), v531arg2
    0x5b8: MSTORE v59e(0x0), v5b5
    0x5bb: v5bb = SHA3 v59e(0x0), v5a8(0x40)
    0x5bd: v5bd = SLOAD v5bb
    0x5c0: v5c0 = SUB v5bd, v531arg0
    0x5c2: SSTORE v5bb, v5c0
    0x5c3: v5c3(0x1) = CONST 
    0x5c6: MSTORE v5a3(0x20), v5c3(0x1)
    0x5c9: v5c9 = SHA3 v59e(0x0), v5a8(0x40)
    0x5ca: v5ca = CALLER 
    0x5cd: v5cd = AND v59a(0xffffffffffffffffffffffffffffffffffffffff), v5ca
    0x5cf: MSTORE v59e(0x0), v5cd
    0x5d3: MSTORE v5a3(0x20), v5c9
    0x5d7: v5d7 = SHA3 v59e(0x0), v5a8(0x40)
    0x5d9: v5d9 = SLOAD v5d7
    0x5dc: v5dc = SUB v5d9, v531arg0
    0x5de: SSTORE v5d7, v5dc
    0x5e2: v5e2(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x606: v606 = MLOAD v5a8(0x40)
    0x609: MSTORE v606, v531arg0
    0x60a: v60a(0x20) = CONST 
    0x60c: v60c = ADD v60a(0x20), v606
    0x60d: v60d(0x40) = CONST 
    0x60f: v60f = MLOAD v60d(0x40)
    0x612: v612 = SUB v60c, v60f
    0x614: LOG3 v60f, v612, v5e2(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v5b5, v59d
    0x616: v616(0x1) = CONST 
    0x618: v618(0x12893) = CONST 
    0x61b: JUMP v618(0x12893)

    Begin block 0x12893
    prev=[0x593], succ=[]
    =================================
    0x12899: RETURNPRIVATE v531arg3, v616(0x1)

    Begin block 0x61c
    prev=[0x58d], succ=[0x129eb]
    =================================
    0x61e: v61e(0x0) = CONST 
    0x59ac: v59ac(0x129eb) = CONST 
    0x59cc: JUMP v59ac(0x129eb)

    Begin block 0x129eb
    prev=[0x61c], succ=[]
    =================================
    0x129f1: RETURNPRIVATE v531arg3, v61e(0x0)

}

function 0x630(v630arg0) private {
    Begin block 0x630
    prev=[], succ=[0x680, 0x128b9]
    =================================
    0x631: v631(0x6) = CONST 
    0x634: v634 = SLOAD v631(0x6)
    0x635: v635(0x1) = CONST 
    0x638: v638(0x1) = CONST 
    0x63a: v63a = AND v638(0x1), v634
    0x63b: v63b = ISZERO v63a
    0x63c: v63c(0x100) = CONST 
    0x63f: v63f = MUL v63c(0x100), v63b
    0x640: v640 = SUB v63f, v635(0x1)
    0x641: v641 = AND v640, v634
    0x642: v642(0x2) = CONST 
    0x645: v645 = DIV v641, v642(0x2)
    0x647: v647(0x1f) = CONST 
    0x649: v649 = ADD v647(0x1f), v645
    0x64a: v64a(0x20) = CONST 
    0x64e: v64e = DIV v649, v64a(0x20)
    0x64f: v64f = MUL v64e, v64a(0x20)
    0x650: v650(0x20) = CONST 
    0x652: v652 = ADD v650(0x20), v64f
    0x653: v653(0x40) = CONST 
    0x655: v655 = MLOAD v653(0x40)
    0x658: v658 = ADD v655, v652
    0x659: v659(0x40) = CONST 
    0x65b: MSTORE v659(0x40), v658
    0x662: MSTORE v655, v645
    0x663: v663(0x20) = CONST 
    0x665: v665 = ADD v663(0x20), v655
    0x668: v668 = SLOAD v631(0x6)
    0x669: v669(0x1) = CONST 
    0x66c: v66c(0x1) = CONST 
    0x66e: v66e = AND v66c(0x1), v668
    0x66f: v66f = ISZERO v66e
    0x670: v670(0x100) = CONST 
    0x673: v673 = MUL v670(0x100), v66f
    0x674: v674 = SUB v673, v669(0x1)
    0x675: v675 = AND v674, v668
    0x676: v676(0x2) = CONST 
    0x679: v679 = DIV v675, v676(0x2)
    0x67b: v67b = ISZERO v679
    0x67c: v67c(0x128b9) = CONST 
    0x67f: JUMPI v67c(0x128b9), v67b

    Begin block 0x680
    prev=[0x630], succ=[0x688, 0x47c0x630]
    =================================
    0x681: v681(0x1f) = CONST 
    0x683: v683 = LT v681(0x1f), v679
    0x684: v684(0x47c) = CONST 
    0x687: JUMPI v684(0x47c), v683

    Begin block 0x688
    prev=[0x680], succ=[0x128e0]
    =================================
    0x688: v688(0x100) = CONST 
    0x68d: v68d = SLOAD v631(0x6)
    0x68e: v68e = DIV v68d, v688(0x100)
    0x68f: v68f = MUL v68e, v688(0x100)
    0x691: MSTORE v665, v68f
    0x693: v693(0x20) = CONST 
    0x695: v695 = ADD v693(0x20), v665
    0x697: v697(0x128e0) = CONST 
    0x69a: JUMP v697(0x128e0)

    Begin block 0x128e0
    prev=[0x688], succ=[]
    =================================
    0x128e7: RETURNPRIVATE v630arg0, v655, v630arg0

    Begin block 0x47c0x630
    prev=[0x680], succ=[0x48a0x630]
    =================================
    0x47e0x630: v63047e = ADD v665, v679
    0x4810x630: v630481(0x0) = CONST 
    0x4830x630: MSTORE v630481(0x0), v631(0x6)
    0x4840x630: v630484(0x20) = CONST 
    0x4860x630: v630486(0x0) = CONST 
    0x4880x630: v630488 = SHA3 v630486(0x0), v630484(0x20)
    0x27ac0x630: v63027ac(0x48a) = CONST 
    0x27cc0x630: JUMP v63027ac(0x48a)

    Begin block 0x48a0x630
    prev=[0x48a0x630, 0x47c0x630], succ=[0x48a0x630, 0x49e0x630]
    =================================
    0x48a0x630_0x0: v48a630_0 = PHI v665, v630496
    0x48a0x630_0x1: v48a630_1 = PHI v630492, v630488
    0x48c0x630: v63048c = SLOAD v48a630_1
    0x48e0x630: MSTORE v48a630_0, v63048c
    0x4900x630: v630490(0x1) = CONST 
    0x4920x630: v630492 = ADD v630490(0x1), v48a630_1
    0x4940x630: v630494(0x20) = CONST 
    0x4960x630: v630496 = ADD v630494(0x20), v48a630_0
    0x4990x630: v630499 = GT v63047e, v630496
    0x49a0x630: v63049a(0x48a) = CONST 
    0x49d0x630: JUMPI v63049a(0x48a), v630499

    Begin block 0x49e0x630
    prev=[0x48a0x630], succ=[0x1299f0x630]
    =================================
    0x4a00x630: v6304a0 = SUB v630496, v63047e
    0x4a10x630: v6304a1(0x1f) = CONST 
    0x4a30x630: v6304a3 = AND v6304a1(0x1f), v6304a0
    0x4a50x630: v6304a5 = ADD v63047e, v6304a3
    0x31ac0x630: v63031ac(0x1299f) = CONST 
    0x31cc0x630: JUMP v63031ac(0x1299f)

    Begin block 0x1299f0x630
    prev=[0x49e0x630], succ=[]
    =================================
    0x129a60x630: RETURNPRIVATE v630arg0, v655, v630arg0

    Begin block 0x128b9
    prev=[0x630], succ=[]
    =================================
    0x128c0: RETURNPRIVATE v630arg0, v655, v630arg0

}

function 0x6c2(v6c2arg0) private {
    Begin block 0x6c2
    prev=[], succ=[0x712, 0x12907]
    =================================
    0x6c3: v6c3(0x5) = CONST 
    0x6c6: v6c6 = SLOAD v6c3(0x5)
    0x6c7: v6c7(0x1) = CONST 
    0x6ca: v6ca(0x1) = CONST 
    0x6cc: v6cc = AND v6ca(0x1), v6c6
    0x6cd: v6cd = ISZERO v6cc
    0x6ce: v6ce(0x100) = CONST 
    0x6d1: v6d1 = MUL v6ce(0x100), v6cd
    0x6d2: v6d2 = SUB v6d1, v6c7(0x1)
    0x6d3: v6d3 = AND v6d2, v6c6
    0x6d4: v6d4(0x2) = CONST 
    0x6d7: v6d7 = DIV v6d3, v6d4(0x2)
    0x6d9: v6d9(0x1f) = CONST 
    0x6db: v6db = ADD v6d9(0x1f), v6d7
    0x6dc: v6dc(0x20) = CONST 
    0x6e0: v6e0 = DIV v6db, v6dc(0x20)
    0x6e1: v6e1 = MUL v6e0, v6dc(0x20)
    0x6e2: v6e2(0x20) = CONST 
    0x6e4: v6e4 = ADD v6e2(0x20), v6e1
    0x6e5: v6e5(0x40) = CONST 
    0x6e7: v6e7 = MLOAD v6e5(0x40)
    0x6ea: v6ea = ADD v6e7, v6e4
    0x6eb: v6eb(0x40) = CONST 
    0x6ed: MSTORE v6eb(0x40), v6ea
    0x6f4: MSTORE v6e7, v6d7
    0x6f5: v6f5(0x20) = CONST 
    0x6f7: v6f7 = ADD v6f5(0x20), v6e7
    0x6fa: v6fa = SLOAD v6c3(0x5)
    0x6fb: v6fb(0x1) = CONST 
    0x6fe: v6fe(0x1) = CONST 
    0x700: v700 = AND v6fe(0x1), v6fa
    0x701: v701 = ISZERO v700
    0x702: v702(0x100) = CONST 
    0x705: v705 = MUL v702(0x100), v701
    0x706: v706 = SUB v705, v6fb(0x1)
    0x707: v707 = AND v706, v6fa
    0x708: v708(0x2) = CONST 
    0x70b: v70b = DIV v707, v708(0x2)
    0x70d: v70d = ISZERO v70b
    0x70e: v70e(0x12907) = CONST 
    0x711: JUMPI v70e(0x12907), v70d

    Begin block 0x712
    prev=[0x6c2], succ=[0x71a, 0x47c0x6c2]
    =================================
    0x713: v713(0x1f) = CONST 
    0x715: v715 = LT v713(0x1f), v70b
    0x716: v716(0x47c) = CONST 
    0x719: JUMPI v716(0x47c), v715

    Begin block 0x71a
    prev=[0x712], succ=[0x1292e]
    =================================
    0x71a: v71a(0x100) = CONST 
    0x71f: v71f = SLOAD v6c3(0x5)
    0x720: v720 = DIV v71f, v71a(0x100)
    0x721: v721 = MUL v720, v71a(0x100)
    0x723: MSTORE v6f7, v721
    0x725: v725(0x20) = CONST 
    0x727: v727 = ADD v725(0x20), v6f7
    0x729: v729(0x1292e) = CONST 
    0x72c: JUMP v729(0x1292e)

    Begin block 0x1292e
    prev=[0x71a], succ=[]
    =================================
    0x12935: RETURNPRIVATE v6c2arg0, v6e7, v6c2arg0

    Begin block 0x47c0x6c2
    prev=[0x712], succ=[0x48a0x6c2]
    =================================
    0x47e0x6c2: v6c247e = ADD v6f7, v70b
    0x4810x6c2: v6c2481(0x0) = CONST 
    0x4830x6c2: MSTORE v6c2481(0x0), v6c3(0x5)
    0x4840x6c2: v6c2484(0x20) = CONST 
    0x4860x6c2: v6c2486(0x0) = CONST 
    0x4880x6c2: v6c2488 = SHA3 v6c2486(0x0), v6c2484(0x20)
    0x27ac0x6c2: v6c227ac(0x48a) = CONST 
    0x27cc0x6c2: JUMP v6c227ac(0x48a)

    Begin block 0x48a0x6c2
    prev=[0x48a0x6c2, 0x47c0x6c2], succ=[0x49e0x6c2, 0x48a0x6c2]
    =================================
    0x48a0x6c2_0x0: v48a6c2_0 = PHI v6f7, v6c2496
    0x48a0x6c2_0x1: v48a6c2_1 = PHI v6c2492, v6c2488
    0x48c0x6c2: v6c248c = SLOAD v48a6c2_1
    0x48e0x6c2: MSTORE v48a6c2_0, v6c248c
    0x4900x6c2: v6c2490(0x1) = CONST 
    0x4920x6c2: v6c2492 = ADD v6c2490(0x1), v48a6c2_1
    0x4940x6c2: v6c2494(0x20) = CONST 
    0x4960x6c2: v6c2496 = ADD v6c2494(0x20), v48a6c2_0
    0x4990x6c2: v6c2499 = GT v6c247e, v6c2496
    0x49a0x6c2: v6c249a(0x48a) = CONST 
    0x49d0x6c2: JUMPI v6c249a(0x48a), v6c2499

    Begin block 0x49e0x6c2
    prev=[0x48a0x6c2], succ=[0x1299f0x6c2]
    =================================
    0x4a00x6c2: v6c24a0 = SUB v6c2496, v6c247e
    0x4a10x6c2: v6c24a1(0x1f) = CONST 
    0x4a30x6c2: v6c24a3 = AND v6c24a1(0x1f), v6c24a0
    0x4a50x6c2: v6c24a5 = ADD v6c247e, v6c24a3
    0x31ac0x6c2: v6c231ac(0x1299f) = CONST 
    0x31cc0x6c2: JUMP v6c231ac(0x1299f)

    Begin block 0x1299f0x6c2
    prev=[0x49e0x6c2], succ=[]
    =================================
    0x129a60x6c2: RETURNPRIVATE v6c2arg0, v6e7, v6c2arg0

    Begin block 0x12907
    prev=[0x6c2], succ=[]
    =================================
    0x1290e: RETURNPRIVATE v6c2arg0, v6e7, v6c2arg0

}

function 0x72d(v72darg0, v72darg1, v72darg2) private {
    Begin block 0x72d
    prev=[], succ=[0x751, 0x756]
    =================================
    0x72e: v72e(0x1) = CONST 
    0x730: v730(0xa0) = CONST 
    0x732: v732(0x2) = CONST 
    0x734: v734(0x10000000000000000000000000000000000000000) = EXP v732(0x2), v730(0xa0)
    0x735: v735(0xffffffffffffffffffffffffffffffffffffffff) = SUB v734(0x10000000000000000000000000000000000000000), v72e(0x1)
    0x736: v736 = CALLER 
    0x737: v737 = AND v736, v735(0xffffffffffffffffffffffffffffffffffffffff)
    0x738: v738(0x0) = CONST 
    0x73c: MSTORE v738(0x0), v737
    0x73d: v73d(0x20) = CONST 
    0x741: MSTORE v73d(0x20), v738(0x0)
    0x742: v742(0x40) = CONST 
    0x745: v745 = SHA3 v738(0x0), v742(0x40)
    0x746: v746 = SLOAD v745
    0x749: v749 = LT v746, v72darg0
    0x74b: v74b = ISZERO v749
    0x74d: v74d(0x756) = CONST 
    0x750: JUMPI v74d(0x756), v749

    Begin block 0x751
    prev=[0x72d], succ=[0x756]
    =================================
    0x752: v752(0x0) = CONST 
    0x755: v755 = GT v72darg0, v752(0x0)
    0x63ac: v63ac(0x756) = CONST 
    0x63cc: JUMP v63ac(0x756)

    Begin block 0x756
    prev=[0x72d, 0x751], succ=[0x75c, 0x7c8]
    =================================
    0x756_0x0: v756_0 = PHI v74b, v755
    0x757: v757 = ISZERO v756_0
    0x758: v758(0x7c8) = CONST 
    0x75b: JUMPI v758(0x7c8), v757

    Begin block 0x75c
    prev=[0x756], succ=[0x12955]
    =================================
    0x75c: v75c(0x1) = CONST 
    0x75e: v75e(0xa0) = CONST 
    0x760: v760(0x2) = CONST 
    0x762: v762(0x10000000000000000000000000000000000000000) = EXP v760(0x2), v75e(0xa0)
    0x763: v763(0xffffffffffffffffffffffffffffffffffffffff) = SUB v762(0x10000000000000000000000000000000000000000), v75c(0x1)
    0x764: v764 = CALLER 
    0x766: v766 = AND v763(0xffffffffffffffffffffffffffffffffffffffff), v764
    0x767: v767(0x0) = CONST 
    0x76b: MSTORE v767(0x0), v766
    0x76c: v76c(0x20) = CONST 
    0x770: MSTORE v76c(0x20), v767(0x0)
    0x771: v771(0x40) = CONST 
    0x775: v775 = SHA3 v767(0x0), v771(0x40)
    0x777: v777 = SLOAD v775
    0x77a: v77a = SUB v777, v72darg0
    0x77c: SSTORE v775, v77a
    0x77f: v77f = AND v72darg1, v763(0xffffffffffffffffffffffffffffffffffffffff)
    0x782: MSTORE v767(0x0), v77f
    0x786: v786 = SHA3 v767(0x0), v771(0x40)
    0x788: v788 = SLOAD v786
    0x78a: v78a = ADD v72darg0, v788
    0x78c: SSTORE v786, v78a
    0x78e: v78e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x7b2: v7b2 = MLOAD v771(0x40)
    0x7b5: MSTORE v7b2, v72darg0
    0x7b6: v7b6(0x20) = CONST 
    0x7b8: v7b8 = ADD v7b6(0x20), v7b2
    0x7b9: v7b9(0x40) = CONST 
    0x7bb: v7bb = MLOAD v7b9(0x40)
    0x7be: v7be = SUB v7b8, v7bb
    0x7c0: LOG3 v7bb, v7be, v78e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v766, v77f
    0x7c2: v7c2(0x1) = CONST 
    0x7c4: v7c4(0x12955) = CONST 
    0x7c7: JUMP v7c4(0x12955)

    Begin block 0x12955
    prev=[0x75c], succ=[]
    =================================
    0x1295a: RETURNPRIVATE v72darg2, v7c2(0x1)

    Begin block 0x7c8
    prev=[0x756], succ=[0x1297a]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7cc: v7cc(0x1297a) = CONST 
    0x7cf: JUMP v7cc(0x1297a)

    Begin block 0x1297a
    prev=[0x7c8], succ=[]
    =================================
    0x1297f: RETURNPRIVATE v72darg2, v7ca(0x0)

}

function fallback()() public {
    Begin block 0xb6
    prev=[], succ=[0xeb, 0xef]
    =================================
    0xb7: vb7(0x8) = CONST 
    0xba: vba = SLOAD vb7(0x8)
    0xbb: vbb = CALLVALUE 
    0xbe: vbe = ADD vbb, vba
    0xc1: SSTORE vb7(0x8), vbe
    0xc2: vc2(0x7) = CONST 
    0xc4: vc4 = SLOAD vc2(0x7)
    0xc5: vc5(0x9) = CONST 
    0xc7: vc7 = SLOAD vc5(0x9)
    0xc8: vc8(0x1) = CONST 
    0xca: vca(0xa0) = CONST 
    0xcc: vcc(0x2) = CONST 
    0xce: vce(0x10000000000000000000000000000000000000000) = EXP vcc(0x2), vca(0xa0)
    0xcf: vcf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce(0x10000000000000000000000000000000000000000), vc8(0x1)
    0xd0: vd0 = AND vcf(0xffffffffffffffffffffffffffffffffffffffff), vc7
    0xd1: vd1(0x0) = CONST 
    0xd5: MSTORE vd1(0x0), vd0
    0xd6: vd6(0x20) = CONST 
    0xda: MSTORE vd6(0x20), vd1(0x0)
    0xdb: vdb(0x40) = CONST 
    0xde: vde = SHA3 vd1(0x0), vdb(0x40)
    0xdf: vdf = SLOAD vde
    0xe1: ve1 = MUL vbb, vc4
    0xe5: ve5 = LT vdf, ve1
    0xe6: ve6 = ISZERO ve5
    0xe7: ve7(0xef) = CONST 
    0xea: JUMPI ve7(0xef), ve6

    Begin block 0xeb
    prev=[0xb6], succ=[0x192]
    =================================
    0xeb: veb(0x192) = CONST 
    0xee: JUMP veb(0x192)

    Begin block 0x192
    prev=[0xef, 0xeb], succ=[]
    =================================
    0x194: STOP 

    Begin block 0xef
    prev=[0xb6], succ=[0x18e, 0x192]
    =================================
    0xf0: vf0(0x9) = CONST 
    0xf3: vf3 = SLOAD vf0(0x9)
    0xf4: vf4(0x1) = CONST 
    0xf6: vf6(0xa0) = CONST 
    0xf8: vf8(0x2) = CONST 
    0xfa: vfa(0x10000000000000000000000000000000000000000) = EXP vf8(0x2), vf6(0xa0)
    0xfb: vfb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa(0x10000000000000000000000000000000000000000), vf4(0x1)
    0xfe: vfe = AND vfb(0xffffffffffffffffffffffffffffffffffffffff), vf3
    0xff: vff(0x0) = CONST 
    0x103: MSTORE vff(0x0), vfe
    0x104: v104(0x20) = CONST 
    0x108: MSTORE v104(0x20), vff(0x0)
    0x109: v109(0x40) = CONST 
    0x10d: v10d = SHA3 vff(0x0), v109(0x40)
    0x10f: v10f = SLOAD v10d
    0x112: v112 = SUB v10f, ve1
    0x114: SSTORE v10d, v112
    0x115: v115 = CALLER 
    0x117: v117 = AND vfb(0xffffffffffffffffffffffffffffffffffffffff), v115
    0x11a: MSTORE vff(0x0), v117
    0x11e: v11e = SHA3 vff(0x0), v109(0x40)
    0x120: v120 = SLOAD v11e
    0x122: v122 = ADD ve1, v120
    0x124: SSTORE v11e, v122
    0x126: v126 = SLOAD vf0(0x9)
    0x12a: v12a = AND vfb(0xffffffffffffffffffffffffffffffffffffffff), v126
    0x12c: v12c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x150: v150 = MLOAD v109(0x40)
    0x153: MSTORE v150, ve1
    0x154: v154(0x20) = CONST 
    0x156: v156 = ADD v154(0x20), v150
    0x157: v157(0x40) = CONST 
    0x159: v159 = MLOAD v157(0x40)
    0x15c: v15c = SUB v156, v159
    0x15e: LOG3 v159, v15c, v12c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v12a, v117
    0x15f: v15f(0x9) = CONST 
    0x161: v161 = SLOAD v15f(0x9)
    0x162: v162(0x1) = CONST 
    0x164: v164(0xa0) = CONST 
    0x166: v166(0x2) = CONST 
    0x168: v168(0x10000000000000000000000000000000000000000) = EXP v166(0x2), v164(0xa0)
    0x169: v169(0xffffffffffffffffffffffffffffffffffffffff) = SUB v168(0x10000000000000000000000000000000000000000), v162(0x1)
    0x16a: v16a = AND v169(0xffffffffffffffffffffffffffffffffffffffff), v161
    0x16b: v16b = CALLVALUE 
    0x16d: v16d = ISZERO v16b
    0x16e: v16e(0x8fc) = CONST 
    0x171: v171 = MUL v16e(0x8fc), v16d
    0x173: v173(0x40) = CONST 
    0x175: v175 = MLOAD v173(0x40)
    0x176: v176(0x0) = CONST 
    0x178: v178(0x40) = CONST 
    0x17a: v17a = MLOAD v178(0x40)
    0x17d: v17d = SUB v175, v17a
    0x182: v182 = CALL v171, v16a, v16b, v17a, v17d, v17a, v176(0x0)
    0x188: v188 = ISZERO v182
    0x189: v189 = ISZERO v188
    0x18a: v18a(0x192) = CONST 
    0x18d: JUMPI v18a(0x192), v189

    Begin block 0x18e
    prev=[0xef], succ=[]
    =================================
    0x18e: v18e(0x0) = CONST 
    0x191: REVERT v18e(0x0), v18e(0x0)

}

