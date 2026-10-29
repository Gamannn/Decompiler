// ---- Gigahorse recovered facts ----
// Contract: b05_contract_176
// Public functions (10):
//   allPercentWithdraw(address)  [0x4883c329]
//   balance(address)  [0xe3d670d7]
//   countOfInvestors()  [0xf3f7d633]
//   fallback()  [0x00000000]
//   ownerAddress()  [0x8f84aa09]
//   payoutAmount()  [0x6b46c8c3]
//   percentRate()  [0x8090114f]
//   percentWithdraw(address)  [0x7960eff8]
//   stepTime()  [0xf488fdd0]
//   time(address)  [0x7c67a3e2]
// Storage (8 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x23560]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1d160: v1d160(0x23560) = CONST 
    0x1d180: JUMPI v1d160(0x23560), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x23f60]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x4883c329) = CONST 
    0x3b: v3b = EQ v34, v35(0x4883c329)
    0x1db60: v1db60(0x23f60) = CONST 
    0x1db80: JUMPI v1db60(0x23f60), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x24960]
    =================================
    0x41: v41(0x6b46c8c3) = CONST 
    0x46: v46 = EQ v41(0x6b46c8c3), v34
    0x1e560: v1e560(0x24960) = CONST 
    0x1e580: JUMPI v1e560(0x24960), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x25360]
    =================================
    0x4c: v4c(0x7960eff8) = CONST 
    0x51: v51 = EQ v4c(0x7960eff8), v34
    0x1ef60: v1ef60(0x25360) = CONST 
    0x1ef80: JUMPI v1ef60(0x25360), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x25d60]
    =================================
    0x57: v57(0x7c67a3e2) = CONST 
    0x5c: v5c = EQ v57(0x7c67a3e2), v34
    0x1f960: v1f960(0x25d60) = CONST 
    0x1f980: JUMPI v1f960(0x25d60), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x26760]
    =================================
    0x62: v62(0x8090114f) = CONST 
    0x67: v67 = EQ v62(0x8090114f), v34
    0x20360: v20360(0x26760) = CONST 
    0x20380: JUMPI v20360(0x26760), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x27160]
    =================================
    0x6d: v6d(0x8f84aa09) = CONST 
    0x72: v72 = EQ v6d(0x8f84aa09), v34
    0x20d60: v20d60(0x27160) = CONST 
    0x20d80: JUMPI v20d60(0x27160), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x27b60]
    =================================
    0x78: v78(0xe3d670d7) = CONST 
    0x7d: v7d = EQ v78(0xe3d670d7), v34
    0x21760: v21760(0x27b60) = CONST 
    0x21780: JUMPI v21760(0x27b60), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x28560]
    =================================
    0x83: v83(0xf3f7d633) = CONST 
    0x88: v88 = EQ v83(0xf3f7d633), v34
    0x22160: v22160(0x28560) = CONST 
    0x22180: JUMPI v22160(0x28560), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x23560, 0x28f60]
    =================================
    0x8e: v8e(0xf488fdd0) = CONST 
    0x93: v93 = EQ v8e(0xf488fdd0), v34
    0x22b60: v22b60(0x28f60) = CONST 
    0x22b80: JUMPI v22b60(0x28f60), v93

    Begin block 0x23560
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x23580: v23580(0x98) = CONST 
    0x235a0: CALLPRIVATE v23580(0x98)

    Begin block 0x28f60
    prev=[0x8d], succ=[]
    =================================
    0x28f80: v28f80(0x1a8) = CONST 
    0x28fa0: CALLPRIVATE v28f80(0x1a8)

    Begin block 0x28560
    prev=[0x82], succ=[]
    =================================
    0x28580: v28580(0x193) = CONST 
    0x285a0: CALLPRIVATE v28580(0x193)

    Begin block 0x27b60
    prev=[0x77], succ=[]
    =================================
    0x27b80: v27b80(0x172) = CONST 
    0x27ba0: CALLPRIVATE v27b80(0x172)

    Begin block 0x27160
    prev=[0x6c], succ=[]
    =================================
    0x27180: v27180(0x141) = CONST 
    0x271a0: CALLPRIVATE v27180(0x141)

    Begin block 0x26760
    prev=[0x61], succ=[]
    =================================
    0x26780: v26780(0x12c) = CONST 
    0x267a0: CALLPRIVATE v26780(0x12c)

    Begin block 0x25d60
    prev=[0x56], succ=[]
    =================================
    0x25d80: v25d80(0x10b) = CONST 
    0x25da0: CALLPRIVATE v25d80(0x10b)

    Begin block 0x25360
    prev=[0x4b], succ=[]
    =================================
    0x25380: v25380(0xea) = CONST 
    0x253a0: CALLPRIVATE v25380(0xea)

    Begin block 0x24960
    prev=[0x40], succ=[]
    =================================
    0x24980: v24980(0xd5) = CONST 
    0x249a0: CALLPRIVATE v24980(0xd5)

    Begin block 0x23f60
    prev=[0xd], succ=[]
    =================================
    0x23f80: v23f80(0xa2) = CONST 
    0x23fa0: CALLPRIVATE v23f80(0xa2)

}

function time(address)() public {
    Begin block 0x10b
    prev=[], succ=[0x113, 0x117]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10e: v10e = ISZERO v10c
    0x10f: v10f(0x117) = CONST 
    0x112: JUMPI v10f(0x117), v10e

    Begin block 0x113
    prev=[0x10b], succ=[]
    =================================
    0x113: v113(0x0) = CONST 
    0x116: REVERT v113(0x0), v113(0x0)

    Begin block 0x117
    prev=[0x10b], succ=[0x3ee]
    =================================
    0x119: v119(0x8167) = CONST 
    0x11c: v11c(0x1) = CONST 
    0x11e: v11e(0xa0) = CONST 
    0x120: v120(0x2) = CONST 
    0x122: v122(0x10000000000000000000000000000000000000000) = EXP v120(0x2), v11e(0xa0)
    0x123: v123(0xffffffffffffffffffffffffffffffffffffffff) = SUB v122(0x10000000000000000000000000000000000000000), v11c(0x1)
    0x124: v124(0x4) = CONST 
    0x126: v126 = CALLDATALOAD v124(0x4)
    0x127: v127 = AND v126, v123(0xffffffffffffffffffffffffffffffffffffffff)
    0x128: v128(0x3ee) = CONST 
    0x12b: JUMP v128(0x3ee)

    Begin block 0x3ee
    prev=[0x117], succ=[0x8167]
    =================================
    0x3ef: v3ef(0x1) = CONST 
    0x3f1: v3f1(0x20) = CONST 
    0x3f3: MSTORE v3f1(0x20), v3ef(0x1)
    0x3f4: v3f4(0x0) = CONST 
    0x3f8: MSTORE v3f4(0x0), v127
    0x3f9: v3f9(0x40) = CONST 
    0x3fc: v3fc = SHA3 v3f4(0x0), v3f9(0x40)
    0x3fd: v3fd = SLOAD v3fc
    0x3ff: JUMP v119(0x8167)

    Begin block 0x8167
    prev=[0x3ee], succ=[]
    =================================
    0x8168: v8168(0x40) = CONST 
    0x816b: v816b = MLOAD v8168(0x40)
    0x816e: MSTORE v816b, v3fd
    0x816f: v816f = MLOAD v8168(0x40)
    0x8173: v8173 = SUB v816b, v816f
    0x8174: v8174(0x20) = CONST 
    0x8176: v8176 = ADD v8174(0x20), v8173
    0x8178: RETURN v816f, v8176

}

function percentRate()() public {
    Begin block 0x12c
    prev=[], succ=[0x134, 0x138]
    =================================
    0x12d: v12d = CALLVALUE 
    0x12f: v12f = ISZERO v12d
    0x130: v130(0x138) = CONST 
    0x133: JUMPI v130(0x138), v12f

    Begin block 0x134
    prev=[0x12c], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

    Begin block 0x138
    prev=[0x12c], succ=[0x8198]
    =================================
    0x13a: v13a(0x8198) = CONST 
    0x13d: v13d(0x400) = CONST 
    0x140: v140_0 = CALLPRIVATE v13d(0x400), v13a(0x8198)

    Begin block 0x8198
    prev=[0x138], succ=[]
    =================================
    0x8199: v8199(0x40) = CONST 
    0x819c: v819c = MLOAD v8199(0x40)
    0x819f: MSTORE v819c, v140_0
    0x81a0: v81a0 = MLOAD v8199(0x40)
    0x81a4: v81a4 = SUB v819c, v81a0
    0x81a5: v81a5(0x20) = CONST 
    0x81a7: v81a7 = ADD v81a5(0x20), v81a4
    0x81a9: RETURN v81a0, v81a7

}

function ownerAddress()() public {
    Begin block 0x141
    prev=[], succ=[0x149, 0x14d]
    =================================
    0x142: v142 = CALLVALUE 
    0x144: v144 = ISZERO v142
    0x145: v145(0x14d) = CONST 
    0x148: JUMPI v145(0x14d), v144

    Begin block 0x149
    prev=[0x141], succ=[]
    =================================
    0x149: v149(0x0) = CONST 
    0x14c: REVERT v149(0x0), v149(0x0)

    Begin block 0x14d
    prev=[0x141], succ=[0x414]
    =================================
    0x14f: v14f(0x156) = CONST 
    0x152: v152(0x414) = CONST 
    0x155: JUMP v152(0x414)

    Begin block 0x414
    prev=[0x14d], succ=[0x156]
    =================================
    0x415: v415(0x6) = CONST 
    0x417: v417 = SLOAD v415(0x6)
    0x418: v418(0x1) = CONST 
    0x41a: v41a(0xa0) = CONST 
    0x41c: v41c(0x2) = CONST 
    0x41e: v41e(0x10000000000000000000000000000000000000000) = EXP v41c(0x2), v41a(0xa0)
    0x41f: v41f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v41e(0x10000000000000000000000000000000000000000), v418(0x1)
    0x420: v420 = AND v41f(0xffffffffffffffffffffffffffffffffffffffff), v417
    0x422: JUMP v14f(0x156)

    Begin block 0x156
    prev=[0x414], succ=[]
    =================================
    0x157: v157(0x40) = CONST 
    0x15a: v15a = MLOAD v157(0x40)
    0x15b: v15b(0x1) = CONST 
    0x15d: v15d(0xa0) = CONST 
    0x15f: v15f(0x2) = CONST 
    0x161: v161(0x10000000000000000000000000000000000000000) = EXP v15f(0x2), v15d(0xa0)
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = SUB v161(0x10000000000000000000000000000000000000000), v15b(0x1)
    0x165: v165 = AND v420, v162(0xffffffffffffffffffffffffffffffffffffffff)
    0x167: MSTORE v15a, v165
    0x168: v168 = MLOAD v157(0x40)
    0x16c: v16c = SUB v15a, v168
    0x16d: v16d(0x20) = CONST 
    0x16f: v16f = ADD v16d(0x20), v16c
    0x171: RETURN v168, v16f

}

function balance(address)() public {
    Begin block 0x172
    prev=[], succ=[0x17a, 0x17e]
    =================================
    0x173: v173 = CALLVALUE 
    0x175: v175 = ISZERO v173
    0x176: v176(0x17e) = CONST 
    0x179: JUMPI v176(0x17e), v175

    Begin block 0x17a
    prev=[0x172], succ=[]
    =================================
    0x17a: v17a(0x0) = CONST 
    0x17d: REVERT v17a(0x0), v17a(0x0)

    Begin block 0x17e
    prev=[0x172], succ=[0x423]
    =================================
    0x180: v180(0x81c9) = CONST 
    0x183: v183(0x1) = CONST 
    0x185: v185(0xa0) = CONST 
    0x187: v187(0x2) = CONST 
    0x189: v189(0x10000000000000000000000000000000000000000) = EXP v187(0x2), v185(0xa0)
    0x18a: v18a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v189(0x10000000000000000000000000000000000000000), v183(0x1)
    0x18b: v18b(0x4) = CONST 
    0x18d: v18d = CALLDATALOAD v18b(0x4)
    0x18e: v18e = AND v18d, v18a(0xffffffffffffffffffffffffffffffffffffffff)
    0x18f: v18f(0x423) = CONST 
    0x192: JUMP v18f(0x423)

    Begin block 0x423
    prev=[0x17e], succ=[0x81c9]
    =================================
    0x424: v424(0x0) = CONST 
    0x426: v426(0x20) = CONST 
    0x42a: MSTORE v426(0x20), v424(0x0)
    0x42d: MSTORE v424(0x0), v18e
    0x42e: v42e(0x40) = CONST 
    0x431: v431 = SHA3 v424(0x0), v42e(0x40)
    0x432: v432 = SLOAD v431
    0x434: JUMP v180(0x81c9)

    Begin block 0x81c9
    prev=[0x423], succ=[]
    =================================
    0x81ca: v81ca(0x40) = CONST 
    0x81cd: v81cd = MLOAD v81ca(0x40)
    0x81d0: MSTORE v81cd, v432
    0x81d1: v81d1 = MLOAD v81ca(0x40)
    0x81d5: v81d5 = SUB v81cd, v81d1
    0x81d6: v81d6(0x20) = CONST 
    0x81d8: v81d8 = ADD v81d6(0x20), v81d5
    0x81da: RETURN v81d1, v81d8

}

function countOfInvestors()() public {
    Begin block 0x193
    prev=[], succ=[0x19b, 0x19f]
    =================================
    0x194: v194 = CALLVALUE 
    0x196: v196 = ISZERO v194
    0x197: v197(0x19f) = CONST 
    0x19a: JUMPI v197(0x19f), v196

    Begin block 0x19b
    prev=[0x193], succ=[]
    =================================
    0x19b: v19b(0x0) = CONST 
    0x19e: REVERT v19b(0x0), v19b(0x0)

    Begin block 0x19f
    prev=[0x193], succ=[0x435]
    =================================
    0x1a1: v1a1(0x81fa) = CONST 
    0x1a4: v1a4(0x435) = CONST 
    0x1a7: JUMP v1a4(0x435)

    Begin block 0x435
    prev=[0x19f], succ=[0x81fa]
    =================================
    0x436: v436(0x5) = CONST 
    0x438: v438 = SLOAD v436(0x5)
    0x43a: JUMP v1a1(0x81fa)

    Begin block 0x81fa
    prev=[0x435], succ=[]
    =================================
    0x81fb: v81fb(0x40) = CONST 
    0x81fe: v81fe = MLOAD v81fb(0x40)
    0x8201: MSTORE v81fe, v438
    0x8202: v8202 = MLOAD v81fb(0x40)
    0x8206: v8206 = SUB v81fe, v8202
    0x8207: v8207(0x20) = CONST 
    0x8209: v8209 = ADD v8207(0x20), v8206
    0x820b: RETURN v8202, v8209

}

function stepTime()() public {
    Begin block 0x1a8
    prev=[], succ=[0x1b0, 0x1b4]
    =================================
    0x1a9: v1a9 = CALLVALUE 
    0x1ab: v1ab = ISZERO v1a9
    0x1ac: v1ac(0x1b4) = CONST 
    0x1af: JUMPI v1ac(0x1b4), v1ab

    Begin block 0x1b0
    prev=[0x1a8], succ=[]
    =================================
    0x1b0: v1b0(0x0) = CONST 
    0x1b3: REVERT v1b0(0x0), v1b0(0x0)

    Begin block 0x1b4
    prev=[0x1a8], succ=[0x43b]
    =================================
    0x1b6: v1b6(0x822b) = CONST 
    0x1b9: v1b9(0x43b) = CONST 
    0x1bc: JUMP v1b9(0x43b)

    Begin block 0x43b
    prev=[0x1b4], succ=[0x822b]
    =================================
    0x43c: v43c(0x4) = CONST 
    0x43e: v43e = SLOAD v43c(0x4)
    0x440: JUMP v1b6(0x822b)

    Begin block 0x822b
    prev=[0x43b], succ=[]
    =================================
    0x822c: v822c(0x40) = CONST 
    0x822f: v822f = MLOAD v822c(0x40)
    0x8232: MSTORE v822f, v43e
    0x8233: v8233 = MLOAD v822c(0x40)
    0x8237: v8237 = SUB v822f, v8233
    0x8238: v8238(0x20) = CONST 
    0x823a: v823a = ADD v8238(0x20), v8237
    0x823c: RETURN v8233, v823a

}

function 0x1bd(v1bdarg0) private {
    Begin block 0x1bd
    prev=[], succ=[0x1c7, 0x319]
    =================================
    0x1be: v1be(0x0) = CONST 
    0x1c0: v1c0 = CALLVALUE 
    0x1c1: v1c1 = GT v1c0, v1be(0x0)
    0x1c2: v1c2 = ISZERO v1c1
    0x1c3: v1c3(0x319) = CONST 
    0x1c6: JUMPI v1c3(0x319), v1c2

    Begin block 0x1c7
    prev=[0x1bd], succ=[0x1dd, 0x1e6]
    =================================
    0x1c7: v1c7 = CALLER 
    0x1c8: v1c8(0x0) = CONST 
    0x1cc: MSTORE v1c8(0x0), v1c7
    0x1cd: v1cd(0x20) = CONST 
    0x1d1: MSTORE v1cd(0x20), v1c8(0x0)
    0x1d2: v1d2(0x40) = CONST 
    0x1d5: v1d5 = SHA3 v1c8(0x0), v1d2(0x40)
    0x1d6: v1d6 = SLOAD v1d5
    0x1d7: v1d7 = ISZERO v1d6
    0x1d8: v1d8 = ISZERO v1d7
    0x1d9: v1d9(0x1e6) = CONST 
    0x1dc: JUMPI v1d9(0x1e6), v1d8

    Begin block 0x1dd
    prev=[0x1c7], succ=[0x1e6]
    =================================
    0x1dd: v1dd(0x5) = CONST 
    0x1e0: v1e0 = SLOAD v1dd(0x5)
    0x1e1: v1e1(0x1) = CONST 
    0x1e3: v1e3 = ADD v1e1(0x1), v1e0
    0x1e5: SSTORE v1dd(0x5), v1e3
    0xe3a: ve3a(0x1e6) = CONST 
    0xe5a: JUMP ve3a(0x1e6)

    Begin block 0x1e6
    prev=[0x1c7, 0x1dd], succ=[0x1fe, 0x223]
    =================================
    0x1e7: v1e7 = CALLER 
    0x1e8: v1e8(0x0) = CONST 
    0x1ec: MSTORE v1e8(0x0), v1e7
    0x1ed: v1ed(0x20) = CONST 
    0x1f1: MSTORE v1ed(0x20), v1e8(0x0)
    0x1f2: v1f2(0x40) = CONST 
    0x1f5: v1f5 = SHA3 v1e8(0x0), v1f2(0x40)
    0x1f6: v1f6 = SLOAD v1f5
    0x1f7: v1f7 = GT v1f6, v1e8(0x0)
    0x1f9: v1f9 = ISZERO v1f7
    0x1fa: v1fa(0x223) = CONST 
    0x1fd: JUMPI v1fa(0x223), v1f9

    Begin block 0x1fe
    prev=[0x1e6], succ=[0x220]
    =================================
    0x1ff: v1ff(0x4) = CONST 
    0x201: v201 = SLOAD v1ff(0x4)
    0x202: v202 = CALLER 
    0x203: v203(0x0) = CONST 
    0x207: MSTORE v203(0x0), v202
    0x208: v208(0x1) = CONST 
    0x20a: v20a(0x20) = CONST 
    0x20c: MSTORE v20a(0x20), v208(0x1)
    0x20d: v20d(0x40) = CONST 
    0x210: v210 = SHA3 v203(0x0), v20d(0x40)
    0x211: v211 = SLOAD v210
    0x212: v212(0x220) = CONST 
    0x216: v216(0xffffffff) = CONST 
    0x21b: v21b(0x441) = CONST 
    0x21e: v21e(0x441) = AND v21b(0x441), v216(0xffffffff)
    0x21f: v21f_0 = CALLPRIVATE v21e(0x441), v201, v211, v212(0x220)

    Begin block 0x220
    prev=[0x1fe], succ=[0x223]
    =================================
    0x221: v221 = TIMESTAMP 
    0x222: v222 = GT v221, v21f_0
    0x183a: v183a(0x223) = CONST 
    0x185a: JUMP v183a(0x223)

    Begin block 0x223
    prev=[0x1e6, 0x220], succ=[0x229, 0x241]
    =================================
    0x223_0x0: v223_0 = PHI v1f7, v222
    0x224: v224 = ISZERO v223_0
    0x225: v225(0x241) = CONST 
    0x228: JUMPI v225(0x241), v224

    Begin block 0x229
    prev=[0x223], succ=[0x230]
    =================================
    0x229: v229(0x230) = CONST 
    0x22c: v22c(0x45b) = CONST 
    0x22f: CALLPRIVATE v22c(0x45b), v229(0x230)

    Begin block 0x230
    prev=[0x229], succ=[0x241]
    =================================
    0x231: v231 = CALLER 
    0x232: v232(0x0) = CONST 
    0x236: MSTORE v232(0x0), v231
    0x237: v237(0x2) = CONST 
    0x239: v239(0x20) = CONST 
    0x23b: MSTORE v239(0x20), v237(0x2)
    0x23c: v23c(0x40) = CONST 
    0x23f: v23f = SHA3 v232(0x0), v23c(0x40)
    0x240: SSTORE v23f, v232(0x0)
    0x223a: v223a(0x241) = CONST 
    0x225a: JUMP v223a(0x241)

    Begin block 0x241
    prev=[0x223, 0x230], succ=[0x261]
    =================================
    0x242: v242 = CALLER 
    0x243: v243(0x0) = CONST 
    0x247: MSTORE v243(0x0), v242
    0x248: v248(0x20) = CONST 
    0x24c: MSTORE v248(0x20), v243(0x0)
    0x24d: v24d(0x40) = CONST 
    0x250: v250 = SHA3 v243(0x0), v24d(0x40)
    0x251: v251 = SLOAD v250
    0x252: v252(0x261) = CONST 
    0x256: v256 = CALLVALUE 
    0x257: v257(0xffffffff) = CONST 
    0x25c: v25c(0x441) = CONST 
    0x25f: v25f(0x441) = AND v25c(0x441), v257(0xffffffff)
    0x260: v260_0 = CALLPRIVATE v25f(0x441), v256, v251, v252(0x261)

    Begin block 0x261
    prev=[0x241], succ=[0x825c]
    =================================
    0x262: v262 = CALLER 
    0x263: v263(0x0) = CONST 
    0x267: MSTORE v263(0x0), v262
    0x268: v268(0x20) = CONST 
    0x26c: MSTORE v268(0x20), v263(0x0)
    0x26d: v26d(0x40) = CONST 
    0x271: v271 = SHA3 v263(0x0), v26d(0x40)
    0x275: SSTORE v271, v260_0
    0x276: v276(0x1) = CONST 
    0x279: MSTORE v268(0x20), v276(0x1)
    0x27a: v27a = SHA3 v263(0x0), v26d(0x40)
    0x27b: v27b = TIMESTAMP 
    0x27d: SSTORE v27a, v27b
    0x27e: v27e(0x6) = CONST 
    0x280: v280 = SLOAD v27e(0x6)
    0x281: v281(0x7) = CONST 
    0x283: v283 = SLOAD v281(0x7)
    0x284: v284(0x1) = CONST 
    0x286: v286(0xa0) = CONST 
    0x288: v288(0x2) = CONST 
    0x28a: v28a(0x10000000000000000000000000000000000000000) = EXP v288(0x2), v286(0xa0)
    0x28b: v28b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28a(0x10000000000000000000000000000000000000000), v284(0x1)
    0x28e: v28e = AND v280, v28b(0xffffffffffffffffffffffffffffffffffffffff)
    0x290: v290(0x8fc) = CONST 
    0x294: v294(0x2b1) = CONST 
    0x298: v298(0x64) = CONST 
    0x29b: v29b(0x825c) = CONST 
    0x29f: v29f = CALLVALUE 
    0x2a1: v2a1(0x698) = CONST 
    0x2a4: v2a4_0 = CALLPRIVATE v2a1(0x698), v283, v29f, v29b(0x825c)

    Begin block 0x825c
    prev=[0x261], succ=[0x2b1]
    =================================
    0x825e: v825e(0xffffffff) = CONST 
    0x8263: v8263(0x6c3) = CONST 
    0x8266: v8266(0x6c3) = AND v8263(0x6c3), v825e(0xffffffff)
    0x8267: v8267_0 = CALLPRIVATE v8266(0x6c3), v298(0x64), v2a4_0, v294(0x2b1)

    Begin block 0x2b1
    prev=[0x825c], succ=[0x2d0, 0x2d9]
    =================================
    0x2b2: v2b2(0x40) = CONST 
    0x2b4: v2b4 = MLOAD v2b2(0x40)
    0x2b6: v2b6 = ISZERO v8267_0
    0x2b9: v2b9 = MUL v290(0x8fc), v2b6
    0x2bb: v2bb(0x0) = CONST 
    0x2c3: v2c3 = CALL v2b9, v28e, v8267_0, v2b4, v2bb(0x0), v2b4, v2bb(0x0)
    0x2c9: v2c9 = ISZERO v2c3
    0x2cb: v2cb = ISZERO v2c9
    0x2cc: v2cc(0x2d9) = CONST 
    0x2cf: JUMPI v2cc(0x2d9), v2cb

    Begin block 0x2d0
    prev=[0x2b1], succ=[]
    =================================
    0x2d0: v2d0 = RETURNDATASIZE 
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: RETURNDATACOPY v2d1(0x0), v2d1(0x0), v2d0
    0x2d5: v2d5 = RETURNDATASIZE 
    0x2d6: v2d6(0x0) = CONST 
    0x2d8: REVERT v2d6(0x0), v2d5

    Begin block 0x2d9
    prev=[0x2b1], succ=[0x8287]
    =================================
    0x2db: v2db(0x40) = CONST 
    0x2de: v2de = MLOAD v2db(0x40)
    0x2df: v2df = CALLER 
    0x2e1: MSTORE v2de, v2df
    0x2e2: v2e2 = CALLVALUE 
    0x2e3: v2e3(0x20) = CONST 
    0x2e6: v2e6 = ADD v2de, v2e3(0x20)
    0x2e7: MSTORE v2e6, v2e2
    0x2e9: v2e9 = MLOAD v2db(0x40)
    0x2ea: v2ea(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x30f: v30f = SUB v2de, v2e9
    0x312: v312 = ADD v2db(0x40), v30f
    0x314: LOG1 v2e9, v312, v2ea(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x315: v315(0x8287) = CONST 
    0x318: JUMP v315(0x8287)

    Begin block 0x8287
    prev=[0x2d9], succ=[]
    =================================
    0x8288: RETURNPRIVATE v1bdarg0

    Begin block 0x319
    prev=[0x1bd], succ=[0x82a8]
    =================================
    0x31a: v31a(0x82a8) = CONST 
    0x31d: v31d(0x45b) = CONST 
    0x320: CALLPRIVATE v31d(0x45b), v31a(0x82a8)

    Begin block 0x82a8
    prev=[0x319], succ=[]
    =================================
    0x82a9: RETURNPRIVATE v1bdarg0

}

function 0x335(v335arg0) private {
    Begin block 0x335
    prev=[], succ=[0x345]
    =================================
    0x336: v336(0x0) = CONST 
    0x339: v339(0x0) = CONST 
    0x33c: v33c(0x0) = CONST 
    0x33e: v33e(0x345) = CONST 
    0x341: v341(0x400) = CONST 
    0x344: v344_0 = CALLPRIVATE v341(0x400), v33e(0x345)

    Begin block 0x345
    prev=[0x335], succ=[0x82c9]
    =================================
    0x346: v346(0x4) = CONST 
    0x348: v348 = SLOAD v346(0x4)
    0x349: v349 = CALLER 
    0x34a: v34a(0x0) = CONST 
    0x34e: MSTORE v34a(0x0), v349
    0x34f: v34f(0x1) = CONST 
    0x351: v351(0x20) = CONST 
    0x353: MSTORE v351(0x20), v34f(0x1)
    0x354: v354(0x40) = CONST 
    0x357: v357 = SHA3 v34a(0x0), v354(0x40)
    0x358: v358 = SLOAD v357
    0x35c: v35c(0x370) = CONST 
    0x360: v360(0x82c9) = CONST 
    0x364: v364 = TIMESTAMP 
    0x366: v366(0xffffffff) = CONST 
    0x36b: v36b(0x6da) = CONST 
    0x36e: v36e(0x6da) = AND v36b(0x6da), v366(0xffffffff)
    0x36f: v36f_0 = CALLPRIVATE v36e(0x6da), v358, v364, v360(0x82c9)

    Begin block 0x82c9
    prev=[0x345], succ=[0x370]
    =================================
    0x82cb: v82cb(0xffffffff) = CONST 
    0x82d0: v82d0(0x6c3) = CONST 
    0x82d3: v82d3(0x6c3) = AND v82d0(0x6c3), v82cb(0xffffffff)
    0x82d4: v82d4_0 = CALLPRIVATE v82d3(0x6c3), v348, v36f_0, v35c(0x370)

    Begin block 0x370
    prev=[0x82c9], succ=[0x82f4]
    =================================
    0x371: v371 = CALLER 
    0x372: v372(0x0) = CONST 
    0x376: MSTORE v372(0x0), v371
    0x377: v377(0x20) = CONST 
    0x37b: MSTORE v377(0x20), v372(0x0)
    0x37c: v37c(0x40) = CONST 
    0x37f: v37f = SHA3 v372(0x0), v37c(0x40)
    0x380: v380 = SLOAD v37f
    0x384: v384(0x39b) = CONST 
    0x388: v388(0x3e8) = CONST 
    0x38c: v38c(0x82f4) = CONST 
    0x391: v391(0xffffffff) = CONST 
    0x396: v396(0x698) = CONST 
    0x399: v399(0x698) = AND v396(0x698), v391(0xffffffff)
    0x39a: v39a_0 = CALLPRIVATE v399(0x698), v344_0, v380, v38c(0x82f4)

    Begin block 0x82f4
    prev=[0x370], succ=[0x39b]
    =================================
    0x82f6: v82f6(0xffffffff) = CONST 
    0x82fb: v82fb(0x6c3) = CONST 
    0x82fe: v82fe(0x6c3) = AND v82fb(0x6c3), v82f6(0xffffffff)
    0x82ff: v82ff_0 = CALLPRIVATE v82fe(0x6c3), v388(0x3e8), v39a_0, v384(0x39b)

    Begin block 0x39b
    prev=[0x82f4], succ=[0x831f]
    =================================
    0x39c: v39c = CALLER 
    0x39d: v39d(0x0) = CONST 
    0x3a1: MSTORE v39d(0x0), v39c
    0x3a2: v3a2(0x2) = CONST 
    0x3a4: v3a4(0x20) = CONST 
    0x3a6: MSTORE v3a4(0x20), v3a2(0x2)
    0x3a7: v3a7(0x40) = CONST 
    0x3aa: v3aa = SHA3 v39d(0x0), v3a7(0x40)
    0x3ab: v3ab = SLOAD v3aa
    0x3af: v3af(0x3d3) = CONST 
    0x3b3: v3b3(0x3c7) = CONST 
    0x3b6: v3b6(0x18) = CONST 
    0x3b8: v3b8(0x831f) = CONST 
    0x3bd: v3bd(0xffffffff) = CONST 
    0x3c2: v3c2(0x698) = CONST 
    0x3c5: v3c5(0x698) = AND v3c2(0x698), v3bd(0xffffffff)
    0x3c6: v3c6_0 = CALLPRIVATE v3c5(0x698), v82d4_0, v82ff_0, v3b8(0x831f)

    Begin block 0x831f
    prev=[0x39b], succ=[0x3c7]
    =================================
    0x8321: v8321(0xffffffff) = CONST 
    0x8326: v8326(0x6c3) = CONST 
    0x8329: v8329(0x6c3) = AND v8326(0x6c3), v8321(0xffffffff)
    0x832a: v832a_0 = CALLPRIVATE v8329(0x6c3), v3b6(0x18), v3c6_0, v3b3(0x3c7)

    Begin block 0x3c7
    prev=[0x831f], succ=[0x3d3]
    =================================
    0x3c9: v3c9(0xffffffff) = CONST 
    0x3ce: v3ce(0x6da) = CONST 
    0x3d1: v3d1(0x6da) = AND v3ce(0x6da), v3c9(0xffffffff)
    0x3d2: v3d2_0 = CALLPRIVATE v3d1(0x6da), v3ab, v832a_0, v3af(0x3d3)

    Begin block 0x3d3
    prev=[0x3c7], succ=[]
    =================================
    0x3db: RETURNPRIVATE v335arg0, v3d2_0

}

function 0x400(v400arg0) private {
    Begin block 0x400
    prev=[], succ=[0x40c, 0x834a]
    =================================
    0x401: v401(0x0) = CONST 
    0x403: v403 = ADDRESS 
    0x404: v404 = BALANCE v403
    0x407: v407 = LT v404, v401(0x0)
    0x408: v408(0x834a) = CONST 
    0x40b: JUMPI v408(0x834a), v407

    Begin block 0x40c
    prev=[0x400], succ=[0xe82b]
    =================================
    0x40c: v40c(0x18) = CONST 
    0x2c3a: v2c3a(0xe82b) = CONST 
    0x2c5a: JUMP v2c3a(0xe82b)

    Begin block 0xe82b
    prev=[0x40c], succ=[]
    =================================
    0xe82e: RETURNPRIVATE v400arg0, v40c(0x18)

    Begin block 0x834a
    prev=[0x400], succ=[]
    =================================
    0x834d: RETURNPRIVATE v400arg0, v401(0x0)

}

function 0x441(v441arg0, v441arg1, v441arg2) private {
    Begin block 0x441
    prev=[], succ=[0x44f, 0x836d]
    =================================
    0x442: v442(0x0) = CONST 
    0x446: v446 = ADD v441arg0, v441arg1
    0x449: v449 = LT v446, v441arg1
    0x44a: v44a = ISZERO v449
    0x44b: v44b(0x836d) = CONST 
    0x44e: JUMPI v44b(0x836d), v44a

    Begin block 0x44f
    prev=[0x441], succ=[]
    =================================
    0x44f: THROW 

    Begin block 0x836d
    prev=[0x441], succ=[0xe89a]
    =================================
    0xb557: vb557(0xe89a) = CONST 
    0xb577: JUMP vb557(0xe89a)

    Begin block 0xe89a
    prev=[0x836d], succ=[]
    =================================
    0xe8a0: RETURNPRIVATE v441arg2, v446

}

function 0x45b(v45barg0) private {
    Begin block 0x45b
    prev=[], succ=[0x472, 0x4d8]
    =================================
    0x45c: v45c = CALLER 
    0x45d: v45d(0x0) = CONST 
    0x461: MSTORE v45d(0x0), v45c
    0x462: v462(0x20) = CONST 
    0x466: MSTORE v462(0x20), v45d(0x0)
    0x467: v467(0x40) = CONST 
    0x46a: v46a = SHA3 v45d(0x0), v467(0x40)
    0x46b: v46b = SLOAD v46a
    0x46d: v46d = LT v45d(0x0), v46b
    0x46e: v46e(0x4d8) = CONST 
    0x471: JUMPI v46e(0x4d8), v46d

    Begin block 0x472
    prev=[0x45b], succ=[]
    =================================
    0x472: v472(0x40) = CONST 
    0x475: v475 = MLOAD v472(0x40)
    0x476: v476(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x498: MSTORE v475, v476(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x499: v499(0x20) = CONST 
    0x49b: v49b(0x4) = CONST 
    0x49e: v49e = ADD v475, v49b(0x4)
    0x49f: MSTORE v49e, v499(0x20)
    0x4a0: v4a0(0x11) = CONST 
    0x4a2: v4a2(0x24) = CONST 
    0x4a5: v4a5 = ADD v475, v4a2(0x24)
    0x4a6: MSTORE v4a5, v4a0(0x11)
    0x4a7: v4a7(0x41646472657373206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x4c8: v4c8(0x44) = CONST 
    0x4cb: v4cb = ADD v475, v4c8(0x44)
    0x4cc: MSTORE v4cb, v4a7(0x41646472657373206e6f7420666f756e64000000000000000000000000000000)
    0x4ce: v4ce = MLOAD v472(0x40)
    0x4d2: v4d2 = SUB v475, v4ce
    0x4d3: v4d3(0x64) = CONST 
    0x4d5: v4d5 = ADD v4d3(0x64), v4d2
    0x4d7: REVERT v4ce, v4d5

    Begin block 0x4d8
    prev=[0x45b], succ=[0x4fa]
    =================================
    0x4d9: v4d9(0x4) = CONST 
    0x4db: v4db = SLOAD v4d9(0x4)
    0x4dc: v4dc = CALLER 
    0x4dd: v4dd(0x0) = CONST 
    0x4e1: MSTORE v4dd(0x0), v4dc
    0x4e2: v4e2(0x1) = CONST 
    0x4e4: v4e4(0x20) = CONST 
    0x4e6: MSTORE v4e4(0x20), v4e2(0x1)
    0x4e7: v4e7(0x40) = CONST 
    0x4ea: v4ea = SHA3 v4dd(0x0), v4e7(0x40)
    0x4eb: v4eb = SLOAD v4ea
    0x4ec: v4ec(0x4fa) = CONST 
    0x4f0: v4f0(0xffffffff) = CONST 
    0x4f5: v4f5(0x441) = CONST 
    0x4f8: v4f8(0x441) = AND v4f5(0x441), v4f0(0xffffffff)
    0x4f9: v4f9_0 = CALLPRIVATE v4f8(0x441), v4db, v4eb, v4ec(0x4fa)

    Begin block 0x4fa
    prev=[0x4d8], succ=[0x502, 0x568]
    =================================
    0x4fb: v4fb = TIMESTAMP 
    0x4fc: v4fc = LT v4fb, v4f9_0
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe(0x568) = CONST 
    0x501: JUMPI v4fe(0x568), v4fd

    Begin block 0x502
    prev=[0x4fa], succ=[]
    =================================
    0x502: v502(0x40) = CONST 
    0x505: v505 = MLOAD v502(0x40)
    0x506: v506(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x528: MSTORE v505, v506(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x529: v529(0x20) = CONST 
    0x52b: v52b(0x4) = CONST 
    0x52e: v52e = ADD v505, v52b(0x4)
    0x52f: MSTORE v52e, v529(0x20)
    0x530: v530(0x17) = CONST 
    0x532: v532(0x24) = CONST 
    0x535: v535 = ADD v505, v532(0x24)
    0x536: MSTORE v535, v530(0x17)
    0x537: v537(0x546f6f2066617374207061796f75742072657175657374000000000000000000) = CONST 
    0x558: v558(0x44) = CONST 
    0x55b: v55b = ADD v505, v558(0x44)
    0x55c: MSTORE v55b, v537(0x546f6f2066617374207061796f75742072657175657374000000000000000000)
    0x55e: v55e = MLOAD v502(0x40)
    0x562: v562 = SUB v505, v55e
    0x563: v563(0x64) = CONST 
    0x565: v565 = ADD v563(0x64), v562
    0x567: REVERT v55e, v565

    Begin block 0x568
    prev=[0x4fa], succ=[0x594]
    =================================
    0x569: v569 = CALLER 
    0x56a: v56a(0x0) = CONST 
    0x56e: MSTORE v56a(0x0), v569
    0x56f: v56f(0x3) = CONST 
    0x571: v571(0x20) = CONST 
    0x575: MSTORE v571(0x20), v56f(0x3)
    0x576: v576(0x40) = CONST 
    0x57a: v57a = SHA3 v56a(0x0), v576(0x40)
    0x57b: v57b = SLOAD v57a
    0x57f: MSTORE v571(0x20), v56a(0x0)
    0x582: v582 = SHA3 v56a(0x0), v576(0x40)
    0x583: v583 = SLOAD v582
    0x584: v584(0x594) = CONST 
    0x588: v588(0x2) = CONST 
    0x58a: v58a(0xffffffff) = CONST 
    0x58f: v58f(0x698) = CONST 
    0x592: v592(0x698) = AND v58f(0x698), v58a(0xffffffff)
    0x593: v593_0 = CALLPRIVATE v592(0x698), v588(0x2), v583, v584(0x594)

    Begin block 0x594
    prev=[0x568], succ=[0x59a, 0x5c3]
    =================================
    0x595: v595 = GT v593_0, v57b
    0x596: v596(0x5c3) = CONST 
    0x599: JUMPI v596(0x5c3), v595

    Begin block 0x59a
    prev=[0x594], succ=[0xb597]
    =================================
    0x59a: v59a = CALLER 
    0x59b: v59b(0x0) = CONST 
    0x59f: MSTORE v59b(0x0), v59a
    0x5a0: v5a0(0x20) = CONST 
    0x5a4: MSTORE v5a0(0x20), v59b(0x0)
    0x5a5: v5a5(0x40) = CONST 
    0x5a9: v5a9 = SHA3 v59b(0x0), v5a5(0x40)
    0x5ac: SSTORE v5a9, v59b(0x0)
    0x5ad: v5ad(0x1) = CONST 
    0x5b0: MSTORE v5a0(0x20), v5ad(0x1)
    0x5b3: v5b3 = SHA3 v59b(0x0), v5a5(0x40)
    0x5b6: SSTORE v5b3, v59b(0x0)
    0x5b7: v5b7(0x2) = CONST 
    0x5bb: MSTORE v5a0(0x20), v5b7(0x2)
    0x5bd: v5bd = SHA3 v59b(0x0), v5a5(0x40)
    0x5be: SSTORE v5bd, v59b(0x0)
    0x5bf: v5bf(0xb597) = CONST 
    0x5c2: JUMP v5bf(0xb597)

    Begin block 0xb597
    prev=[0x59a], succ=[]
    =================================
    0xb599: RETURNPRIVATE v45barg0

    Begin block 0x5c3
    prev=[0x594], succ=[0x5cb]
    =================================
    0x5c4: v5c4(0x5cb) = CONST 
    0x5c7: v5c7(0x335) = CONST 
    0x5ca: v5ca_0 = CALLPRIVATE v5c7(0x335), v5c4(0x5cb)

    Begin block 0x5cb
    prev=[0x5c3], succ=[0x5ee]
    =================================
    0x5cc: v5cc = CALLER 
    0x5cd: v5cd(0x0) = CONST 
    0x5d1: MSTORE v5cd(0x0), v5cc
    0x5d2: v5d2(0x2) = CONST 
    0x5d4: v5d4(0x20) = CONST 
    0x5d6: MSTORE v5d4(0x20), v5d2(0x2)
    0x5d7: v5d7(0x40) = CONST 
    0x5da: v5da = SHA3 v5cd(0x0), v5d7(0x40)
    0x5db: v5db = SLOAD v5da
    0x5df: v5df(0x5ee) = CONST 
    0x5e4: v5e4(0xffffffff) = CONST 
    0x5e9: v5e9(0x441) = CONST 
    0x5ec: v5ec(0x441) = AND v5e9(0x441), v5e4(0xffffffff)
    0x5ed: v5ed_0 = CALLPRIVATE v5ec(0x441), v5ca_0, v5db, v5df(0x5ee)

    Begin block 0x5ee
    prev=[0x5cb], succ=[0x61a]
    =================================
    0x5ef: v5ef = CALLER 
    0x5f0: v5f0(0x0) = CONST 
    0x5f4: MSTORE v5f0(0x0), v5ef
    0x5f5: v5f5(0x2) = CONST 
    0x5f7: v5f7(0x20) = CONST 
    0x5fb: MSTORE v5f7(0x20), v5f5(0x2)
    0x5fc: v5fc(0x40) = CONST 
    0x600: v600 = SHA3 v5f0(0x0), v5fc(0x40)
    0x604: SSTORE v600, v5ed_0
    0x605: v605(0x3) = CONST 
    0x608: MSTORE v5f7(0x20), v605(0x3)
    0x609: v609 = SHA3 v5f0(0x0), v5fc(0x40)
    0x60a: v60a = SLOAD v609
    0x60b: v60b(0x61a) = CONST 
    0x610: v610(0xffffffff) = CONST 
    0x615: v615(0x441) = CONST 
    0x618: v618(0x441) = AND v615(0x441), v610(0xffffffff)
    0x619: v619_0 = CALLPRIVATE v618(0x441), v5ca_0, v60a, v60b(0x61a)

    Begin block 0x61a
    prev=[0x5ee], succ=[0x64f, 0x658]
    =================================
    0x61b: v61b = CALLER 
    0x61c: v61c(0x0) = CONST 
    0x620: MSTORE v61c(0x0), v61b
    0x621: v621(0x3) = CONST 
    0x623: v623(0x20) = CONST 
    0x625: MSTORE v623(0x20), v621(0x3)
    0x626: v626(0x40) = CONST 
    0x62a: v62a = SHA3 v61c(0x0), v626(0x40)
    0x62e: SSTORE v62a, v619_0
    0x630: v630 = MLOAD v626(0x40)
    0x634: v634 = ISZERO v5ca_0
    0x635: v635(0x8fc) = CONST 
    0x638: v638 = MUL v635(0x8fc), v634
    0x642: v642 = CALL v638, v61b, v5ca_0, v630, v61c(0x0), v630, v61c(0x0)
    0x648: v648 = ISZERO v642
    0x64a: v64a = ISZERO v648
    0x64b: v64b(0x658) = CONST 
    0x64e: JUMPI v64b(0x658), v64a

    Begin block 0x64f
    prev=[0x61a], succ=[]
    =================================
    0x64f: v64f = RETURNDATASIZE 
    0x650: v650(0x0) = CONST 
    0x653: RETURNDATACOPY v650(0x0), v650(0x0), v64f
    0x654: v654 = RETURNDATASIZE 
    0x655: v655(0x0) = CONST 
    0x657: REVERT v655(0x0), v654

    Begin block 0x658
    prev=[0x61a], succ=[0xe809]
    =================================
    0x65a: v65a(0x40) = CONST 
    0x65d: v65d = MLOAD v65a(0x40)
    0x65e: v65e = CALLER 
    0x660: MSTORE v65d, v65e
    0x661: v661(0x20) = CONST 
    0x664: v664 = ADD v65d, v661(0x20)
    0x667: MSTORE v664, v5ca_0
    0x669: v669 = MLOAD v65a(0x40)
    0x66a: v66a(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x68f: v68f = SUB v65d, v669
    0x692: v692 = ADD v65a(0x40), v68f
    0x694: LOG1 v669, v692, v66a(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x403a: v403a(0xe809) = CONST 
    0x405a: JUMP v403a(0xe809)

    Begin block 0xe809
    prev=[0x658], succ=[]
    =================================
    0xe80b: RETURNPRIVATE v45barg0

}

function 0x698(v698arg0, v698arg1, v698arg2) private {
    Begin block 0x698
    prev=[], succ=[0x6a3, 0x6ab]
    =================================
    0x699: v699(0x0) = CONST 
    0x69d: v69d = ISZERO v698arg1
    0x69e: v69e = ISZERO v69d
    0x69f: v69f(0x6ab) = CONST 
    0x6a2: JUMPI v69f(0x6ab), v69e

    Begin block 0x6a3
    prev=[0x698], succ=[0xb5b9]
    =================================
    0x6a3: v6a3(0x0) = CONST 
    0x6a7: v6a7(0xb5b9) = CONST 
    0x6aa: JUMP v6a7(0xb5b9)

    Begin block 0xb5b9
    prev=[0x6a3], succ=[]
    =================================
    0xb5bf: RETURNPRIVATE v698arg2, v6a3(0x0)

    Begin block 0x6ab
    prev=[0x698], succ=[0x6ba, 0x6bb]
    =================================
    0x6af: v6af = MUL v698arg0, v698arg1
    0x6b4: v6b4 = ISZERO v698arg1
    0x6b5: v6b5 = ISZERO v6b4
    0x6b6: v6b6(0x6bb) = CONST 
    0x6b9: JUMPI v6b6(0x6bb), v6b5

    Begin block 0x6ba
    prev=[0x6ab], succ=[]
    =================================
    0x6ba: THROW 

    Begin block 0x6bb
    prev=[0x6ab], succ=[0x6c2, 0xb5df]
    =================================
    0x6bc: v6bc = DIV v6af, v698arg1
    0x6bd: v6bd = EQ v6bc, v698arg0
    0x6be: v6be(0xb5df) = CONST 
    0x6c1: JUMPI v6be(0xb5df), v6bd

    Begin block 0x6c2
    prev=[0x6bb], succ=[]
    =================================
    0x6c2: THROW 

    Begin block 0xb5df
    prev=[0x6bb], succ=[0xe874]
    =================================
    0xe7c9: ve7c9(0xe874) = CONST 
    0xe7e9: JUMP ve7c9(0xe874)

    Begin block 0xe874
    prev=[0xb5df], succ=[]
    =================================
    0xe87a: RETURNPRIVATE v698arg2, v6af

}

function 0x6c3(v6c3arg0, v6c3arg1, v6c3arg2) private {
    Begin block 0x6c3
    prev=[], succ=[0x6d0, 0x6d1]
    =================================
    0x6c4: v6c4(0x0) = CONST 
    0x6ca: v6ca = ISZERO v6c3arg0
    0x6cb: v6cb = ISZERO v6ca
    0x6cc: v6cc(0x6d1) = CONST 
    0x6cf: JUMPI v6cc(0x6d1), v6cb

    Begin block 0x6d0
    prev=[0x6c3], succ=[]
    =================================
    0x6d0: THROW 

    Begin block 0x6d1
    prev=[0x6c3], succ=[]
    =================================
    0x6d2: v6d2 = DIV v6c3arg1, v6c3arg0
    0x6d9: RETURNPRIVATE v6c3arg2, v6d2

}

function 0x6da(v6daarg0, v6daarg1, v6daarg2) private {
    Begin block 0x6da
    prev=[], succ=[0x6e5, 0x6e6]
    =================================
    0x6db: v6db(0x0) = CONST 
    0x6df: v6df = GT v6daarg0, v6daarg1
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1(0x6e6) = CONST 
    0x6e4: JUMPI v6e1(0x6e6), v6e0

    Begin block 0x6e5
    prev=[0x6da], succ=[]
    =================================
    0x6e5: THROW 

    Begin block 0x6e6
    prev=[0x6da], succ=[]
    =================================
    0x6e9: v6e9 = SUB v6daarg1, v6daarg0
    0x6eb: RETURNPRIVATE v6daarg2, v6e9

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xa0]
    =================================
    0x99: v99(0xa0) = CONST 
    0x9c: v9c(0x1bd) = CONST 
    0x9f: CALLPRIVATE v9c(0x1bd), v99(0xa0)

    Begin block 0xa0
    prev=[0x98], succ=[]
    =================================
    0xa1: STOP 

}

function allPercentWithdraw(address)() public {
    Begin block 0xa2
    prev=[], succ=[0xaa, 0xae]
    =================================
    0xa3: va3 = CALLVALUE 
    0xa5: va5 = ISZERO va3
    0xa6: va6(0xae) = CONST 
    0xa9: JUMPI va6(0xae), va5

    Begin block 0xaa
    prev=[0xa2], succ=[]
    =================================
    0xaa: vaa(0x0) = CONST 
    0xad: REVERT vaa(0x0), vaa(0x0)

    Begin block 0xae
    prev=[0xa2], succ=[0x323]
    =================================
    0xb0: vb0(0x80d4) = CONST 
    0xb3: vb3(0x1) = CONST 
    0xb5: vb5(0xa0) = CONST 
    0xb7: vb7(0x2) = CONST 
    0xb9: vb9(0x10000000000000000000000000000000000000000) = EXP vb7(0x2), vb5(0xa0)
    0xba: vba(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9(0x10000000000000000000000000000000000000000), vb3(0x1)
    0xbb: vbb(0x4) = CONST 
    0xbd: vbd = CALLDATALOAD vbb(0x4)
    0xbe: vbe = AND vbd, vba(0xffffffffffffffffffffffffffffffffffffffff)
    0xbf: vbf(0x323) = CONST 
    0xc2: JUMP vbf(0x323)

    Begin block 0x323
    prev=[0xae], succ=[0x80d4]
    =================================
    0x324: v324(0x3) = CONST 
    0x326: v326(0x20) = CONST 
    0x328: MSTORE v326(0x20), v324(0x3)
    0x329: v329(0x0) = CONST 
    0x32d: MSTORE v329(0x0), vbe
    0x32e: v32e(0x40) = CONST 
    0x331: v331 = SHA3 v329(0x0), v32e(0x40)
    0x332: v332 = SLOAD v331
    0x334: JUMP vb0(0x80d4)

    Begin block 0x80d4
    prev=[0x323], succ=[]
    =================================
    0x80d5: v80d5(0x40) = CONST 
    0x80d8: v80d8 = MLOAD v80d5(0x40)
    0x80db: MSTORE v80d8, v332
    0x80dc: v80dc = MLOAD v80d5(0x40)
    0x80e0: v80e0 = SUB v80d8, v80dc
    0x80e1: v80e1(0x20) = CONST 
    0x80e3: v80e3 = ADD v80e1(0x20), v80e0
    0x80e5: RETURN v80dc, v80e3

}

function payoutAmount()() public {
    Begin block 0xd5
    prev=[], succ=[0xdd, 0xe1]
    =================================
    0xd6: vd6 = CALLVALUE 
    0xd8: vd8 = ISZERO vd6
    0xd9: vd9(0xe1) = CONST 
    0xdc: JUMPI vd9(0xe1), vd8

    Begin block 0xdd
    prev=[0xd5], succ=[]
    =================================
    0xdd: vdd(0x0) = CONST 
    0xe0: REVERT vdd(0x0), vdd(0x0)

    Begin block 0xe1
    prev=[0xd5], succ=[0x8105]
    =================================
    0xe3: ve3(0x8105) = CONST 
    0xe6: ve6(0x335) = CONST 
    0xe9: ve9_0 = CALLPRIVATE ve6(0x335), ve3(0x8105)

    Begin block 0x8105
    prev=[0xe1], succ=[]
    =================================
    0x8106: v8106(0x40) = CONST 
    0x8109: v8109 = MLOAD v8106(0x40)
    0x810c: MSTORE v8109, ve9_0
    0x810d: v810d = MLOAD v8106(0x40)
    0x8111: v8111 = SUB v8109, v810d
    0x8112: v8112(0x20) = CONST 
    0x8114: v8114 = ADD v8112(0x20), v8111
    0x8116: RETURN v810d, v8114

}

function percentWithdraw(address)() public {
    Begin block 0xea
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xeb: veb = CALLVALUE 
    0xed: ved = ISZERO veb
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xea], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xea], succ=[0x3dc]
    =================================
    0xf8: vf8(0x8136) = CONST 
    0xfb: vfb(0x1) = CONST 
    0xfd: vfd(0xa0) = CONST 
    0xff: vff(0x2) = CONST 
    0x101: v101(0x10000000000000000000000000000000000000000) = EXP vff(0x2), vfd(0xa0)
    0x102: v102(0xffffffffffffffffffffffffffffffffffffffff) = SUB v101(0x10000000000000000000000000000000000000000), vfb(0x1)
    0x103: v103(0x4) = CONST 
    0x105: v105 = CALLDATALOAD v103(0x4)
    0x106: v106 = AND v105, v102(0xffffffffffffffffffffffffffffffffffffffff)
    0x107: v107(0x3dc) = CONST 
    0x10a: JUMP v107(0x3dc)

    Begin block 0x3dc
    prev=[0xf6], succ=[0x8136]
    =================================
    0x3dd: v3dd(0x2) = CONST 
    0x3df: v3df(0x20) = CONST 
    0x3e1: MSTORE v3df(0x20), v3dd(0x2)
    0x3e2: v3e2(0x0) = CONST 
    0x3e6: MSTORE v3e2(0x0), v106
    0x3e7: v3e7(0x40) = CONST 
    0x3ea: v3ea = SHA3 v3e2(0x0), v3e7(0x40)
    0x3eb: v3eb = SLOAD v3ea
    0x3ed: JUMP vf8(0x8136)

    Begin block 0x8136
    prev=[0x3dc], succ=[]
    =================================
    0x8137: v8137(0x40) = CONST 
    0x813a: v813a = MLOAD v8137(0x40)
    0x813d: MSTORE v813a, v3eb
    0x813e: v813e = MLOAD v8137(0x40)
    0x8142: v8142 = SUB v813a, v813e
    0x8143: v8143(0x20) = CONST 
    0x8145: v8145 = ADD v8143(0x20), v8142
    0x8147: RETURN v813e, v8145

}

