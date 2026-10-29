// ---- Gigahorse recovered facts ----
// Contract: b05_contract_166
// Public functions (10):
//   chargingTime()  [0x6b5b625a]
//   countOfInvestments()  [0xce5f32d2]
//   fallback()  [0x00000000]
//   maxInvest()  [0x3110235a]
//   payoutAmount()  [0x6b46c8c3]
//   percentDay()  [0x9c40259b]
//   projectWallet()  [0xbeb08ab9]
//   userDeposit(address)  [0xd1260edd]
//   userTime(address)  [0xaa66bfb9]
//   userWithdraw(address)  [0x542631b]
// Storage (10 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x17a0a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1160a: v1160a(0x17a0a) = CONST 
    0x1162a: JUMPI v1160a(0x17a0a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1840a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x542631b) = CONST 
    0x3b: v3b = EQ v34, v35(0x542631b)
    0x1200a: v1200a(0x1840a) = CONST 
    0x1202a: JUMPI v1200a(0x1840a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x18e0a]
    =================================
    0x41: v41(0x3110235a) = CONST 
    0x46: v46 = EQ v41(0x3110235a), v34
    0x12a0a: v12a0a(0x18e0a) = CONST 
    0x12a2a: JUMPI v12a0a(0x18e0a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1980a]
    =================================
    0x4c: v4c(0x6b46c8c3) = CONST 
    0x51: v51 = EQ v4c(0x6b46c8c3), v34
    0x1340a: v1340a(0x1980a) = CONST 
    0x1342a: JUMPI v1340a(0x1980a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x1a20a]
    =================================
    0x57: v57(0x6b5b625a) = CONST 
    0x5c: v5c = EQ v57(0x6b5b625a), v34
    0x13e0a: v13e0a(0x1a20a) = CONST 
    0x13e2a: JUMPI v13e0a(0x1a20a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1ac0a]
    =================================
    0x62: v62(0x9c40259b) = CONST 
    0x67: v67 = EQ v62(0x9c40259b), v34
    0x1480a: v1480a(0x1ac0a) = CONST 
    0x1482a: JUMPI v1480a(0x1ac0a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1b60a]
    =================================
    0x6d: v6d(0xaa66bfb9) = CONST 
    0x72: v72 = EQ v6d(0xaa66bfb9), v34
    0x1520a: v1520a(0x1b60a) = CONST 
    0x1522a: JUMPI v1520a(0x1b60a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1c00a]
    =================================
    0x78: v78(0xbeb08ab9) = CONST 
    0x7d: v7d = EQ v78(0xbeb08ab9), v34
    0x15c0a: v15c0a(0x1c00a) = CONST 
    0x15c2a: JUMPI v15c0a(0x1c00a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1ca0a]
    =================================
    0x83: v83(0xce5f32d2) = CONST 
    0x88: v88 = EQ v83(0xce5f32d2), v34
    0x1660a: v1660a(0x1ca0a) = CONST 
    0x1662a: JUMPI v1660a(0x1ca0a), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x17a0a, 0x1d40a]
    =================================
    0x8e: v8e(0xd1260edd) = CONST 
    0x93: v93 = EQ v8e(0xd1260edd), v34
    0x1700a: v1700a(0x1d40a) = CONST 
    0x1702a: JUMPI v1700a(0x1d40a), v93

    Begin block 0x17a0a
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x17a2a: v17a2a(0x98) = CONST 
    0x17a4a: CALLPRIVATE v17a2a(0x98)

    Begin block 0x1d40a
    prev=[0x8d], succ=[]
    =================================
    0x1d42a: v1d42a(0x1d2) = CONST 
    0x1d44a: CALLPRIVATE v1d42a(0x1d2)

    Begin block 0x1ca0a
    prev=[0x82], succ=[]
    =================================
    0x1ca2a: v1ca2a(0x1bd) = CONST 
    0x1ca4a: CALLPRIVATE v1ca2a(0x1bd)

    Begin block 0x1c00a
    prev=[0x77], succ=[]
    =================================
    0x1c02a: v1c02a(0x17f) = CONST 
    0x1c04a: CALLPRIVATE v1c02a(0x17f)

    Begin block 0x1b60a
    prev=[0x6c], succ=[]
    =================================
    0x1b62a: v1b62a(0x151) = CONST 
    0x1b64a: CALLPRIVATE v1b62a(0x151)

    Begin block 0x1ac0a
    prev=[0x61], succ=[]
    =================================
    0x1ac2a: v1ac2a(0x13c) = CONST 
    0x1ac4a: CALLPRIVATE v1ac2a(0x13c)

    Begin block 0x1a20a
    prev=[0x56], succ=[]
    =================================
    0x1a22a: v1a22a(0x127) = CONST 
    0x1a24a: CALLPRIVATE v1a22a(0x127)

    Begin block 0x1980a
    prev=[0x4b], succ=[]
    =================================
    0x1982a: v1982a(0x112) = CONST 
    0x1984a: CALLPRIVATE v1982a(0x112)

    Begin block 0x18e0a
    prev=[0x40], succ=[]
    =================================
    0x18e2a: v18e2a(0xfd) = CONST 
    0x18e4a: CALLPRIVATE v18e2a(0xfd)

    Begin block 0x1840a
    prev=[0xd], succ=[]
    =================================
    0x1842a: v1842a(0xbd) = CONST 
    0x1844a: CALLPRIVATE v1842a(0xbd)

}

function payoutAmount()() public {
    Begin block 0x112
    prev=[], succ=[0x11a, 0x11e]
    =================================
    0x113: v113 = CALLVALUE 
    0x115: v115 = ISZERO v113
    0x116: v116(0x11e) = CONST 
    0x119: JUMPI v116(0x11e), v115

    Begin block 0x11a
    prev=[0x112], succ=[]
    =================================
    0x11a: v11a(0x0) = CONST 
    0x11d: REVERT v11a(0x0), v11a(0x0)

    Begin block 0x11e
    prev=[0x112], succ=[0x4a5e]
    =================================
    0x120: v120(0x4a5e) = CONST 
    0x123: v123(0x546) = CONST 
    0x126: v126_0 = CALLPRIVATE v123(0x546), v120(0x4a5e)

    Begin block 0x4a5e
    prev=[0x11e], succ=[]
    =================================
    0x4a5f: v4a5f(0x40) = CONST 
    0x4a62: v4a62 = MLOAD v4a5f(0x40)
    0x4a65: MSTORE v4a62, v126_0
    0x4a66: v4a66 = MLOAD v4a5f(0x40)
    0x4a6a: v4a6a = SUB v4a62, v4a66
    0x4a6b: v4a6b(0x20) = CONST 
    0x4a6d: v4a6d = ADD v4a6b(0x20), v4a6a
    0x4a6f: RETURN v4a66, v4a6d

}

function chargingTime()() public {
    Begin block 0x127
    prev=[], succ=[0x12f, 0x133]
    =================================
    0x128: v128 = CALLVALUE 
    0x12a: v12a = ISZERO v128
    0x12b: v12b(0x133) = CONST 
    0x12e: JUMPI v12b(0x133), v12a

    Begin block 0x12f
    prev=[0x127], succ=[]
    =================================
    0x12f: v12f(0x0) = CONST 
    0x132: REVERT v12f(0x0), v12f(0x0)

    Begin block 0x133
    prev=[0x127], succ=[0x5c1]
    =================================
    0x135: v135(0x4a8f) = CONST 
    0x138: v138(0x5c1) = CONST 
    0x13b: JUMP v138(0x5c1)

    Begin block 0x5c1
    prev=[0x133], succ=[0x4a8f]
    =================================
    0x5c2: v5c2(0x6) = CONST 
    0x5c4: v5c4 = SLOAD v5c2(0x6)
    0x5c6: JUMP v135(0x4a8f)

    Begin block 0x4a8f
    prev=[0x5c1], succ=[]
    =================================
    0x4a90: v4a90(0x40) = CONST 
    0x4a93: v4a93 = MLOAD v4a90(0x40)
    0x4a96: MSTORE v4a93, v5c4
    0x4a97: v4a97 = MLOAD v4a90(0x40)
    0x4a9b: v4a9b = SUB v4a93, v4a97
    0x4a9c: v4a9c(0x20) = CONST 
    0x4a9e: v4a9e = ADD v4a9c(0x20), v4a9b
    0x4aa0: RETURN v4a97, v4a9e

}

function percentDay()() public {
    Begin block 0x13c
    prev=[], succ=[0x144, 0x148]
    =================================
    0x13d: v13d = CALLVALUE 
    0x13f: v13f = ISZERO v13d
    0x140: v140(0x148) = CONST 
    0x143: JUMPI v140(0x148), v13f

    Begin block 0x144
    prev=[0x13c], succ=[]
    =================================
    0x144: v144(0x0) = CONST 
    0x147: REVERT v144(0x0), v144(0x0)

    Begin block 0x148
    prev=[0x13c], succ=[0x5c7]
    =================================
    0x14a: v14a(0x4ac0) = CONST 
    0x14d: v14d(0x5c7) = CONST 
    0x150: JUMP v14d(0x5c7)

    Begin block 0x5c7
    prev=[0x148], succ=[0x4ac0]
    =================================
    0x5c8: v5c8(0x7) = CONST 
    0x5ca: v5ca = SLOAD v5c8(0x7)
    0x5cc: JUMP v14a(0x4ac0)

    Begin block 0x4ac0
    prev=[0x5c7], succ=[]
    =================================
    0x4ac1: v4ac1(0x40) = CONST 
    0x4ac4: v4ac4 = MLOAD v4ac1(0x40)
    0x4ac7: MSTORE v4ac4, v5ca
    0x4ac8: v4ac8 = MLOAD v4ac1(0x40)
    0x4acc: v4acc = SUB v4ac4, v4ac8
    0x4acd: v4acd(0x20) = CONST 
    0x4acf: v4acf = ADD v4acd(0x20), v4acc
    0x4ad1: RETURN v4ac8, v4acf

}

function userTime(address)() public {
    Begin block 0x151
    prev=[], succ=[0x159, 0x15d]
    =================================
    0x152: v152 = CALLVALUE 
    0x154: v154 = ISZERO v152
    0x155: v155(0x15d) = CONST 
    0x158: JUMPI v155(0x15d), v154

    Begin block 0x159
    prev=[0x151], succ=[]
    =================================
    0x159: v159(0x0) = CONST 
    0x15c: REVERT v159(0x0), v159(0x0)

    Begin block 0x15d
    prev=[0x151], succ=[0x5cd]
    =================================
    0x15f: v15f(0x4af1) = CONST 
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177: v177(0x4) = CONST 
    0x179: v179 = CALLDATALOAD v177(0x4)
    0x17a: v17a = AND v179, v162(0xffffffffffffffffffffffffffffffffffffffff)
    0x17b: v17b(0x5cd) = CONST 
    0x17e: JUMP v17b(0x5cd)

    Begin block 0x5cd
    prev=[0x15d], succ=[0x4af1]
    =================================
    0x5ce: v5ce(0x1) = CONST 
    0x5d0: v5d0(0x20) = CONST 
    0x5d2: MSTORE v5d0(0x20), v5ce(0x1)
    0x5d3: v5d3(0x0) = CONST 
    0x5d7: MSTORE v5d3(0x0), v17a
    0x5d8: v5d8(0x40) = CONST 
    0x5db: v5db = SHA3 v5d3(0x0), v5d8(0x40)
    0x5dc: v5dc = SLOAD v5db
    0x5de: JUMP v15f(0x4af1)

    Begin block 0x4af1
    prev=[0x5cd], succ=[]
    =================================
    0x4af2: v4af2(0x40) = CONST 
    0x4af5: v4af5 = MLOAD v4af2(0x40)
    0x4af8: MSTORE v4af5, v5dc
    0x4af9: v4af9 = MLOAD v4af2(0x40)
    0x4afd: v4afd = SUB v4af5, v4af9
    0x4afe: v4afe(0x20) = CONST 
    0x4b00: v4b00 = ADD v4afe(0x20), v4afd
    0x4b02: RETURN v4af9, v4b00

}

function projectWallet()() public {
    Begin block 0x17f
    prev=[], succ=[0x187, 0x18b]
    =================================
    0x180: v180 = CALLVALUE 
    0x182: v182 = ISZERO v180
    0x183: v183(0x18b) = CONST 
    0x186: JUMPI v183(0x18b), v182

    Begin block 0x187
    prev=[0x17f], succ=[]
    =================================
    0x187: v187(0x0) = CONST 
    0x18a: REVERT v187(0x0), v187(0x0)

    Begin block 0x18b
    prev=[0x17f], succ=[0x5df]
    =================================
    0x18d: v18d(0x194) = CONST 
    0x190: v190(0x5df) = CONST 
    0x193: JUMP v190(0x5df)

    Begin block 0x5df
    prev=[0x18b], succ=[0x194]
    =================================
    0x5e0: v5e0(0x3) = CONST 
    0x5e2: v5e2 = SLOAD v5e0(0x3)
    0x5e3: v5e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f8: v5f8 = AND v5e3(0xffffffffffffffffffffffffffffffffffffffff), v5e2
    0x5fa: JUMP v18d(0x194)

    Begin block 0x194
    prev=[0x5df], succ=[]
    =================================
    0x195: v195(0x40) = CONST 
    0x198: v198 = MLOAD v195(0x40)
    0x199: v199(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b0: v1b0 = AND v5f8, v199(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b2: MSTORE v198, v1b0
    0x1b3: v1b3 = MLOAD v195(0x40)
    0x1b7: v1b7 = SUB v198, v1b3
    0x1b8: v1b8(0x20) = CONST 
    0x1ba: v1ba = ADD v1b8(0x20), v1b7
    0x1bc: RETURN v1b3, v1ba

}

function countOfInvestments()() public {
    Begin block 0x1bd
    prev=[], succ=[0x1c5, 0x1c9]
    =================================
    0x1be: v1be = CALLVALUE 
    0x1c0: v1c0 = ISZERO v1be
    0x1c1: v1c1(0x1c9) = CONST 
    0x1c4: JUMPI v1c1(0x1c9), v1c0

    Begin block 0x1c5
    prev=[0x1bd], succ=[]
    =================================
    0x1c5: v1c5(0x0) = CONST 
    0x1c8: REVERT v1c5(0x0), v1c5(0x0)

    Begin block 0x1c9
    prev=[0x1bd], succ=[0x5fb]
    =================================
    0x1cb: v1cb(0x4b22) = CONST 
    0x1ce: v1ce(0x5fb) = CONST 
    0x1d1: JUMP v1ce(0x5fb)

    Begin block 0x5fb
    prev=[0x1c9], succ=[0x4b22]
    =================================
    0x5fc: v5fc(0x8) = CONST 
    0x5fe: v5fe = SLOAD v5fc(0x8)
    0x600: JUMP v1cb(0x4b22)

    Begin block 0x4b22
    prev=[0x5fb], succ=[]
    =================================
    0x4b23: v4b23(0x40) = CONST 
    0x4b26: v4b26 = MLOAD v4b23(0x40)
    0x4b29: MSTORE v4b26, v5fe
    0x4b2a: v4b2a = MLOAD v4b23(0x40)
    0x4b2e: v4b2e = SUB v4b26, v4b2a
    0x4b2f: v4b2f(0x20) = CONST 
    0x4b31: v4b31 = ADD v4b2f(0x20), v4b2e
    0x4b33: RETURN v4b2a, v4b31

}

function userDeposit(address)() public {
    Begin block 0x1d2
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d3: v1d3 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d3
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d2], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d2], succ=[0x601]
    =================================
    0x1e0: v1e0(0x4b53) = CONST 
    0x1e3: v1e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f8: v1f8(0x4) = CONST 
    0x1fa: v1fa = CALLDATALOAD v1f8(0x4)
    0x1fb: v1fb = AND v1fa, v1e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fc: v1fc(0x601) = CONST 
    0x1ff: JUMP v1fc(0x601)

    Begin block 0x601
    prev=[0x1de], succ=[0x4b53]
    =================================
    0x602: v602(0x0) = CONST 
    0x604: v604(0x20) = CONST 
    0x608: MSTORE v604(0x20), v602(0x0)
    0x60b: MSTORE v602(0x0), v1fb
    0x60c: v60c(0x40) = CONST 
    0x60f: v60f = SHA3 v602(0x0), v60c(0x40)
    0x610: v610 = SLOAD v60f
    0x612: JUMP v1e0(0x4b53)

    Begin block 0x4b53
    prev=[0x601], succ=[]
    =================================
    0x4b54: v4b54(0x40) = CONST 
    0x4b57: v4b57 = MLOAD v4b54(0x40)
    0x4b5a: MSTORE v4b57, v610
    0x4b5b: v4b5b = MLOAD v4b54(0x40)
    0x4b5f: v4b5f = SUB v4b57, v4b5b
    0x4b60: v4b60(0x20) = CONST 
    0x4b62: v4b62 = ADD v4b60(0x20), v4b5f
    0x4b64: RETURN v4b5b, v4b62

}

function 0x200(v200arg0) private {
    Begin block 0x200
    prev=[], succ=[0x217, 0x266]
    =================================
    0x201: v201 = CALLER 
    0x202: v202(0x0) = CONST 
    0x206: MSTORE v202(0x0), v201
    0x207: v207(0x20) = CONST 
    0x20b: MSTORE v207(0x20), v202(0x0)
    0x20c: v20c(0x40) = CONST 
    0x20f: v20f = SHA3 v202(0x0), v20c(0x40)
    0x210: v210 = SLOAD v20f
    0x212: v212 = LT v202(0x0), v210
    0x213: v213(0x266) = CONST 
    0x216: JUMPI v213(0x266), v212

    Begin block 0x217
    prev=[0x200], succ=[]
    =================================
    0x217: v217(0x40) = CONST 
    0x21a: v21a = MLOAD v217(0x40)
    0x21b: v21b(0xe5) = CONST 
    0x21d: v21d(0x2) = CONST 
    0x21f: v21f(0x2000000000000000000000000000000000000000000000000000000000) = EXP v21d(0x2), v21b(0xe5)
    0x220: v220(0x461bcd) = CONST 
    0x224: v224(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v220(0x461bcd), v21f(0x2000000000000000000000000000000000000000000000000000000000)
    0x226: MSTORE v21a, v224(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x227: v227(0x20) = CONST 
    0x229: v229(0x4) = CONST 
    0x22c: v22c = ADD v21a, v229(0x4)
    0x22d: MSTORE v22c, v227(0x20)
    0x22e: v22e(0x11) = CONST 
    0x230: v230(0x24) = CONST 
    0x233: v233 = ADD v21a, v230(0x24)
    0x234: MSTORE v233, v22e(0x11)
    0x235: v235(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x256: v256(0x44) = CONST 
    0x259: v259 = ADD v21a, v256(0x44)
    0x25a: MSTORE v259, v235(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x25c: v25c = MLOAD v217(0x40)
    0x260: v260 = SUB v21a, v25c
    0x261: v261(0x64) = CONST 
    0x263: v263 = ADD v261(0x64), v260
    0x265: REVERT v25c, v263

    Begin block 0x266
    prev=[0x200], succ=[0x4b84]
    =================================
    0x267: v267(0x5) = CONST 
    0x269: v269 = SLOAD v267(0x5)
    0x26a: v26a = CALLER 
    0x26b: v26b(0x0) = CONST 
    0x26f: MSTORE v26b(0x0), v26a
    0x270: v270(0x20) = CONST 
    0x274: MSTORE v270(0x20), v26b(0x0)
    0x275: v275(0x40) = CONST 
    0x278: v278 = SHA3 v26b(0x0), v275(0x40)
    0x279: v279 = SLOAD v278
    0x27a: v27a(0x2d6) = CONST 
    0x27e: v27e(0x2a0) = CONST 
    0x282: v282(0x64) = CONST 
    0x285: v285(0x4b84) = CONST 
    0x28a: v28a(0xffffffff) = CONST 
    0x28f: v28f(0x613) = CONST 
    0x292: v292(0x613) = AND v28f(0x613), v28a(0xffffffff)
    0x293: v293_0 = CALLPRIVATE v292(0x613), v269, v279, v285(0x4b84)

    Begin block 0x4b84
    prev=[0x266], succ=[0x2a0]
    =================================
    0x4b86: v4b86(0xffffffff) = CONST 
    0x4b8b: v4b8b(0x64c) = CONST 
    0x4b8e: v4b8e(0x64c) = AND v4b8b(0x64c), v4b86(0xffffffff)
    0x4b8f: v4b8f_0 = CALLPRIVATE v4b8e(0x64c), v282(0x64), v293_0, v27e(0x2a0)

    Begin block 0x2a0
    prev=[0x4b84], succ=[0x2ca]
    =================================
    0x2a1: v2a1 = CALLER 
    0x2a2: v2a2(0x0) = CONST 
    0x2a6: MSTORE v2a2(0x0), v2a1
    0x2a7: v2a7(0x2) = CONST 
    0x2a9: v2a9(0x20) = CONST 
    0x2ad: MSTORE v2a9(0x20), v2a7(0x2)
    0x2ae: v2ae(0x40) = CONST 
    0x2b2: v2b2 = SHA3 v2a2(0x0), v2ae(0x40)
    0x2b3: v2b3 = SLOAD v2b2
    0x2b7: MSTORE v2a9(0x20), v2a2(0x0)
    0x2ba: v2ba = SHA3 v2a2(0x0), v2ae(0x40)
    0x2bb: v2bb = SLOAD v2ba
    0x2bc: v2bc(0x2ca) = CONST 
    0x2c0: v2c0(0xffffffff) = CONST 
    0x2c5: v2c5(0x66f) = CONST 
    0x2c8: v2c8(0x66f) = AND v2c5(0x66f), v2c0(0xffffffff)
    0x2c9: v2c9_0 = CALLPRIVATE v2c8(0x66f), v2b3, v2bb, v2bc(0x2ca)

    Begin block 0x2ca
    prev=[0x2a0], succ=[0x2d6]
    =================================
    0x2cc: v2cc(0xffffffff) = CONST 
    0x2d1: v2d1(0x66f) = CONST 
    0x2d4: v2d4(0x66f) = AND v2d1(0x66f), v2cc(0xffffffff)
    0x2d5: v2d5_0 = CALLPRIVATE v2d4(0x66f), v4b8f_0, v2c9_0, v27a(0x2d6)

    Begin block 0x2d6
    prev=[0x2ca], succ=[0x2f0, 0x364]
    =================================
    0x2d7: v2d7 = CALLER 
    0x2d8: v2d8(0x0) = CONST 
    0x2dc: MSTORE v2d8(0x0), v2d7
    0x2dd: v2dd(0x20) = CONST 
    0x2e1: MSTORE v2dd(0x20), v2d8(0x0)
    0x2e2: v2e2(0x40) = CONST 
    0x2e5: v2e5 = SHA3 v2d8(0x0), v2e2(0x40)
    0x2e6: v2e6 = SLOAD v2e5
    0x2eb: v2eb = LT v2d5_0, v2e6
    0x2ec: v2ec(0x364) = CONST 
    0x2ef: JUMPI v2ec(0x364), v2eb

    Begin block 0x2f0
    prev=[0x2d6], succ=[]
    =================================
    0x2f0: v2f0(0x40) = CONST 
    0x2f3: v2f3 = MLOAD v2f0(0x40)
    0x2f4: v2f4(0xe5) = CONST 
    0x2f6: v2f6(0x2) = CONST 
    0x2f8: v2f8(0x2000000000000000000000000000000000000000000000000000000000) = EXP v2f6(0x2), v2f4(0xe5)
    0x2f9: v2f9(0x461bcd) = CONST 
    0x2fd: v2fd(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v2f9(0x461bcd), v2f8(0x2000000000000000000000000000000000000000000000000000000000)
    0x2ff: MSTORE v2f3, v2fd(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x300: v300(0x20) = CONST 
    0x302: v302(0x4) = CONST 
    0x305: v305 = ADD v2f3, v302(0x4)
    0x306: MSTORE v305, v300(0x20)
    0x307: v307(0x24) = CONST 
    0x30b: v30b = ADD v2f3, v307(0x24)
    0x30c: MSTORE v30b, v307(0x24)
    0x30d: v30d(0x596f75206861766520616c72656164792072657061696420796f757220646570) = CONST 
    0x32e: v32e(0x44) = CONST 
    0x331: v331 = ADD v2f3, v32e(0x44)
    0x332: MSTORE v331, v30d(0x596f75206861766520616c72656164792072657061696420796f757220646570)
    0x333: v333(0x6f73697400000000000000000000000000000000000000000000000000000000) = CONST 
    0x354: v354(0x64) = CONST 
    0x357: v357 = ADD v2f3, v354(0x64)
    0x358: MSTORE v357, v333(0x6f73697400000000000000000000000000000000000000000000000000000000)
    0x35a: v35a = MLOAD v2f0(0x40)
    0x35e: v35e = SUB v2f3, v35a
    0x35f: v35f(0x84) = CONST 
    0x361: v361 = ADD v35f(0x84), v35e
    0x363: REVERT v35a, v361

    Begin block 0x364
    prev=[0x2d6], succ=[0x3ab, 0x4baf]
    =================================
    0x365: v365 = CALLER 
    0x366: v366(0x0) = CONST 
    0x36a: MSTORE v366(0x0), v365
    0x36b: v36b(0x20) = CONST 
    0x36f: MSTORE v36b(0x20), v366(0x0)
    0x370: v370(0x40) = CONST 
    0x374: v374 = SHA3 v366(0x0), v370(0x40)
    0x377: SSTORE v374, v366(0x0)
    0x378: v378(0x1) = CONST 
    0x37b: MSTORE v36b(0x20), v378(0x1)
    0x37e: v37e = SHA3 v366(0x0), v370(0x40)
    0x381: SSTORE v37e, v366(0x0)
    0x382: v382(0x2) = CONST 
    0x386: MSTORE v36b(0x20), v382(0x2)
    0x389: v389 = SHA3 v366(0x0), v370(0x40)
    0x38c: SSTORE v389, v366(0x0)
    0x38d: v38d = MLOAD v370(0x40)
    0x38f: v38f = ISZERO v2d5_0
    0x390: v390(0x8fc) = CONST 
    0x393: v393 = MUL v390(0x8fc), v38f
    0x39e: v39e = CALL v393, v365, v2d5_0, v38d, v366(0x0), v38d, v366(0x0)
    0x3a4: v3a4 = ISZERO v39e
    0x3a6: v3a6 = ISZERO v3a4
    0x3a7: v3a7(0x4baf) = CONST 
    0x3aa: JUMPI v3a7(0x4baf), v3a6

    Begin block 0x3ab
    prev=[0x364], succ=[]
    =================================
    0x3ab: v3ab = RETURNDATASIZE 
    0x3ac: v3ac(0x0) = CONST 
    0x3af: RETURNDATACOPY v3ac(0x0), v3ac(0x0), v3ab
    0x3b0: v3b0 = RETURNDATASIZE 
    0x3b1: v3b1(0x0) = CONST 
    0x3b3: REVERT v3b1(0x0), v3b0

    Begin block 0x4baf
    prev=[0x364], succ=[]
    =================================
    0x4bb2: RETURNPRIVATE v200arg0

}

function 0x3b8(v3b8arg0) private {
    Begin block 0x3b8
    prev=[], succ=[0x3c3, 0x412]
    =================================
    0x3b9: v3b9(0x9) = CONST 
    0x3bb: v3bb = SLOAD v3b9(0x9)
    0x3bc: v3bc = CALLVALUE 
    0x3bd: v3bd = GT v3bc, v3bb
    0x3be: v3be = ISZERO v3bd
    0x3bf: v3bf(0x412) = CONST 
    0x3c2: JUMPI v3bf(0x412), v3be

    Begin block 0x3c3
    prev=[0x3b8], succ=[]
    =================================
    0x3c3: v3c3(0x40) = CONST 
    0x3c6: v3c6 = MLOAD v3c3(0x40)
    0x3c7: v3c7(0xe5) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x2000000000000000000000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xe5)
    0x3cc: v3cc(0x461bcd) = CONST 
    0x3d0: v3d0(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v3cc(0x461bcd), v3cb(0x2000000000000000000000000000000000000000000000000000000000)
    0x3d2: MSTORE v3c6, v3d0(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3d3: v3d3(0x20) = CONST 
    0x3d5: v3d5(0x4) = CONST 
    0x3d8: v3d8 = ADD v3c6, v3d5(0x4)
    0x3d9: MSTORE v3d8, v3d3(0x20)
    0x3da: v3da(0x11) = CONST 
    0x3dc: v3dc(0x24) = CONST 
    0x3df: v3df = ADD v3c6, v3dc(0x24)
    0x3e0: MSTORE v3df, v3da(0x11)
    0x3e1: v3e1(0x457863657373206d617820696e76657374000000000000000000000000000000) = CONST 
    0x402: v402(0x44) = CONST 
    0x405: v405 = ADD v3c6, v402(0x44)
    0x406: MSTORE v405, v3e1(0x457863657373206d617820696e76657374000000000000000000000000000000)
    0x408: v408 = MLOAD v3c3(0x40)
    0x40c: v40c = SUB v3c6, v408
    0x40d: v40d(0x64) = CONST 
    0x40f: v40f = ADD v40d(0x64), v40c
    0x411: REVERT v408, v40f

    Begin block 0x412
    prev=[0x3b8], succ=[0x41c, 0x524]
    =================================
    0x413: v413(0x0) = CONST 
    0x415: v415 = CALLVALUE 
    0x416: v416 = GT v415, v413(0x0)
    0x417: v417 = ISZERO v416
    0x418: v418(0x524) = CONST 
    0x41b: JUMPI v418(0x524), v417

    Begin block 0x41c
    prev=[0x412], succ=[0x432, 0x43b]
    =================================
    0x41c: v41c = CALLER 
    0x41d: v41d(0x0) = CONST 
    0x421: MSTORE v41d(0x0), v41c
    0x422: v422(0x20) = CONST 
    0x426: MSTORE v422(0x20), v41d(0x0)
    0x427: v427(0x40) = CONST 
    0x42a: v42a = SHA3 v41d(0x0), v427(0x40)
    0x42b: v42b = SLOAD v42a
    0x42c: v42c = ISZERO v42b
    0x42d: v42d = ISZERO v42c
    0x42e: v42e(0x43b) = CONST 
    0x431: JUMPI v42e(0x43b), v42d

    Begin block 0x432
    prev=[0x41c], succ=[0x43b]
    =================================
    0x432: v432(0x8) = CONST 
    0x435: v435 = SLOAD v432(0x8)
    0x436: v436(0x1) = CONST 
    0x438: v438 = ADD v436(0x1), v435
    0x43a: SSTORE v432(0x8), v438
    0x10ce: v10ce(0x43b) = CONST 
    0x10ee: JUMP v10ce(0x43b)

    Begin block 0x43b
    prev=[0x41c, 0x432], succ=[0x453, 0x478]
    =================================
    0x43c: v43c = CALLER 
    0x43d: v43d(0x0) = CONST 
    0x441: MSTORE v43d(0x0), v43c
    0x442: v442(0x20) = CONST 
    0x446: MSTORE v442(0x20), v43d(0x0)
    0x447: v447(0x40) = CONST 
    0x44a: v44a = SHA3 v43d(0x0), v447(0x40)
    0x44b: v44b = SLOAD v44a
    0x44c: v44c = GT v44b, v43d(0x0)
    0x44e: v44e = ISZERO v44c
    0x44f: v44f(0x478) = CONST 
    0x452: JUMPI v44f(0x478), v44e

    Begin block 0x453
    prev=[0x43b], succ=[0x475]
    =================================
    0x454: v454(0x6) = CONST 
    0x456: v456 = SLOAD v454(0x6)
    0x457: v457 = CALLER 
    0x458: v458(0x0) = CONST 
    0x45c: MSTORE v458(0x0), v457
    0x45d: v45d(0x1) = CONST 
    0x45f: v45f(0x20) = CONST 
    0x461: MSTORE v45f(0x20), v45d(0x1)
    0x462: v462(0x40) = CONST 
    0x465: v465 = SHA3 v458(0x0), v462(0x40)
    0x466: v466 = SLOAD v465
    0x467: v467(0x475) = CONST 
    0x46b: v46b(0xffffffff) = CONST 
    0x470: v470(0x686) = CONST 
    0x473: v473(0x686) = AND v470(0x686), v46b(0xffffffff)
    0x474: v474_0 = CALLPRIVATE v473(0x686), v456, v466, v467(0x475)

    Begin block 0x475
    prev=[0x453], succ=[0x478]
    =================================
    0x476: v476 = TIMESTAMP 
    0x477: v477 = GT v476, v474_0
    0x1ace: v1ace(0x478) = CONST 
    0x1aee: JUMP v1ace(0x478)

    Begin block 0x478
    prev=[0x43b, 0x475], succ=[0x47e, 0x485]
    =================================
    0x478_0x0: v478_0 = PHI v44c, v477
    0x479: v479 = ISZERO v478_0
    0x47a: v47a(0x485) = CONST 
    0x47d: JUMPI v47a(0x485), v479

    Begin block 0x47e
    prev=[0x478], succ=[0x485]
    =================================
    0x47e: v47e(0x485) = CONST 
    0x481: v481(0x698) = CONST 
    0x484: CALLPRIVATE v481(0x698), v47e(0x485)

    Begin block 0x485
    prev=[0x478, 0x47e], succ=[0x4a5]
    =================================
    0x486: v486 = CALLER 
    0x487: v487(0x0) = CONST 
    0x48b: MSTORE v487(0x0), v486
    0x48c: v48c(0x20) = CONST 
    0x490: MSTORE v48c(0x20), v487(0x0)
    0x491: v491(0x40) = CONST 
    0x494: v494 = SHA3 v487(0x0), v491(0x40)
    0x495: v495 = SLOAD v494
    0x496: v496(0x4a5) = CONST 
    0x49a: v49a = CALLVALUE 
    0x49b: v49b(0xffffffff) = CONST 
    0x4a0: v4a0(0x686) = CONST 
    0x4a3: v4a3(0x686) = AND v4a0(0x686), v49b(0xffffffff)
    0x4a4: v4a4_0 = CALLPRIVATE v4a3(0x686), v49a, v495, v496(0x4a5)

    Begin block 0x4a5
    prev=[0x485], succ=[0x4bd2]
    =================================
    0x4a6: v4a6 = CALLER 
    0x4a7: v4a7(0x0) = CONST 
    0x4ab: MSTORE v4a7(0x0), v4a6
    0x4ac: v4ac(0x20) = CONST 
    0x4b0: MSTORE v4ac(0x20), v4a7(0x0)
    0x4b1: v4b1(0x40) = CONST 
    0x4b5: v4b5 = SHA3 v4a7(0x0), v4b1(0x40)
    0x4b9: SSTORE v4b5, v4a4_0
    0x4ba: v4ba(0x1) = CONST 
    0x4bd: MSTORE v4ac(0x20), v4ba(0x1)
    0x4be: v4be = SHA3 v4a7(0x0), v4b1(0x40)
    0x4bf: v4bf = TIMESTAMP 
    0x4c1: SSTORE v4be, v4bf
    0x4c2: v4c2(0x3) = CONST 
    0x4c4: v4c4 = SLOAD v4c2(0x3)
    0x4c5: v4c5(0x5) = CONST 
    0x4c7: v4c7 = SLOAD v4c5(0x5)
    0x4c8: v4c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4df: v4df = AND v4c4, v4c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e1: v4e1(0x8fc) = CONST 
    0x4e5: v4e5(0x4f6) = CONST 
    0x4e9: v4e9(0x64) = CONST 
    0x4ec: v4ec(0x4bd2) = CONST 
    0x4f0: v4f0 = CALLVALUE 
    0x4f2: v4f2(0x613) = CONST 
    0x4f5: v4f5_0 = CALLPRIVATE v4f2(0x613), v4c7, v4f0, v4ec(0x4bd2)

    Begin block 0x4bd2
    prev=[0x4a5], succ=[0x4f6]
    =================================
    0x4bd4: v4bd4(0xffffffff) = CONST 
    0x4bd9: v4bd9(0x64c) = CONST 
    0x4bdc: v4bdc(0x64c) = AND v4bd9(0x64c), v4bd4(0xffffffff)
    0x4bdd: v4bdd_0 = CALLPRIVATE v4bdc(0x64c), v4e9(0x64), v4f5_0, v4e5(0x4f6)

    Begin block 0x4f6
    prev=[0x4bd2], succ=[0x515, 0x51e]
    =================================
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fb: v4fb = ISZERO v4bdd_0
    0x4fe: v4fe = MUL v4e1(0x8fc), v4fb
    0x500: v500(0x0) = CONST 
    0x508: v508 = CALL v4fe, v4df, v4bdd_0, v4f9, v500(0x0), v4f9, v500(0x0)
    0x50e: v50e = ISZERO v508
    0x510: v510 = ISZERO v50e
    0x511: v511(0x51e) = CONST 
    0x514: JUMPI v511(0x51e), v510

    Begin block 0x515
    prev=[0x4f6], succ=[]
    =================================
    0x515: v515 = RETURNDATASIZE 
    0x516: v516(0x0) = CONST 
    0x519: RETURNDATACOPY v516(0x0), v516(0x0), v515
    0x51a: v51a = RETURNDATASIZE 
    0x51b: v51b(0x0) = CONST 
    0x51d: REVERT v51b(0x0), v51a

    Begin block 0x51e
    prev=[0x4f6], succ=[0x4bfd]
    =================================
    0x520: v520(0x4bfd) = CONST 
    0x523: JUMP v520(0x4bfd)

    Begin block 0x4bfd
    prev=[0x51e], succ=[]
    =================================
    0x4bfe: RETURNPRIVATE v3b8arg0

    Begin block 0x524
    prev=[0x412], succ=[0x4c1e]
    =================================
    0x525: v525(0x4c1e) = CONST 
    0x528: v528(0x698) = CONST 
    0x52b: CALLPRIVATE v528(0x698), v525(0x4c1e)

    Begin block 0x4c1e
    prev=[0x524], succ=[]
    =================================
    0x4c1f: RETURNPRIVATE v3b8arg0

}

function 0x546(v546arg0) private {
    Begin block 0x546
    prev=[], succ=[0x4c3f]
    =================================
    0x547: v547(0x7) = CONST 
    0x549: v549 = SLOAD v547(0x7)
    0x54a: v54a = CALLER 
    0x54b: v54b(0x0) = CONST 
    0x54f: MSTORE v54b(0x0), v54a
    0x550: v550(0x20) = CONST 
    0x554: MSTORE v550(0x20), v54b(0x0)
    0x555: v555(0x40) = CONST 
    0x558: v558 = SHA3 v54b(0x0), v555(0x40)
    0x559: v559 = SLOAD v558
    0x563: v563(0x57b) = CONST 
    0x567: v567(0x186a0) = CONST 
    0x56c: v56c(0x4c3f) = CONST 
    0x571: v571(0xffffffff) = CONST 
    0x576: v576(0x613) = CONST 
    0x579: v579(0x613) = AND v576(0x613), v571(0xffffffff)
    0x57a: v57a_0 = CALLPRIVATE v579(0x613), v549, v559, v56c(0x4c3f)

    Begin block 0x4c3f
    prev=[0x546], succ=[0x57b]
    =================================
    0x4c41: v4c41(0xffffffff) = CONST 
    0x4c46: v4c46(0x64c) = CONST 
    0x4c49: v4c49(0x64c) = AND v4c46(0x64c), v4c41(0xffffffff)
    0x4c4a: v4c4a_0 = CALLPRIVATE v4c49(0x64c), v567(0x186a0), v57a_0, v563(0x57b)

    Begin block 0x57b
    prev=[0x4c3f], succ=[0x4c6a]
    =================================
    0x57c: v57c(0x6) = CONST 
    0x57e: v57e = SLOAD v57c(0x6)
    0x57f: v57f = CALLER 
    0x580: v580(0x0) = CONST 
    0x584: MSTORE v580(0x0), v57f
    0x585: v585(0x1) = CONST 
    0x587: v587(0x20) = CONST 
    0x589: MSTORE v587(0x20), v585(0x1)
    0x58a: v58a(0x40) = CONST 
    0x58d: v58d = SHA3 v580(0x0), v58a(0x40)
    0x58e: v58e = SLOAD v58d
    0x592: v592(0x5a6) = CONST 
    0x596: v596(0x4c6a) = CONST 
    0x59a: v59a = TIMESTAMP 
    0x59c: v59c(0xffffffff) = CONST 
    0x5a1: v5a1(0x66f) = CONST 
    0x5a4: v5a4(0x66f) = AND v5a1(0x66f), v59c(0xffffffff)
    0x5a5: v5a5_0 = CALLPRIVATE v5a4(0x66f), v58e, v59a, v596(0x4c6a)

    Begin block 0x4c6a
    prev=[0x57b], succ=[0x5a6]
    =================================
    0x4c6c: v4c6c(0xffffffff) = CONST 
    0x4c71: v4c71(0x64c) = CONST 
    0x4c74: v4c74(0x64c) = AND v4c71(0x64c), v4c6c(0xffffffff)
    0x4c75: v4c75_0 = CALLPRIVATE v4c74(0x64c), v57e, v5a5_0, v592(0x5a6)

    Begin block 0x5a6
    prev=[0x4c6a], succ=[0x5b8]
    =================================
    0x5a9: v5a9(0x5b8) = CONST 
    0x5ae: v5ae(0xffffffff) = CONST 
    0x5b3: v5b3(0x613) = CONST 
    0x5b6: v5b6(0x613) = AND v5b3(0x613), v5ae(0xffffffff)
    0x5b7: v5b7_0 = CALLPRIVATE v5b6(0x613), v4c75_0, v4c4a_0, v5a9(0x5b8)

    Begin block 0x5b8
    prev=[0x5a6], succ=[]
    =================================
    0x5c0: RETURNPRIVATE v546arg0, v5b7_0

}

function 0x613(v613arg0, v613arg1, v613arg2) private {
    Begin block 0x613
    prev=[], succ=[0x61e, 0x626]
    =================================
    0x614: v614(0x0) = CONST 
    0x618: v618 = ISZERO v613arg1
    0x619: v619 = ISZERO v618
    0x61a: v61a(0x626) = CONST 
    0x61d: JUMPI v61a(0x626), v619

    Begin block 0x61e
    prev=[0x613], succ=[0x4c95]
    =================================
    0x61e: v61e(0x0) = CONST 
    0x622: v622(0x4c95) = CONST 
    0x625: JUMP v622(0x4c95)

    Begin block 0x4c95
    prev=[0x61e], succ=[]
    =================================
    0x4c9b: RETURNPRIVATE v613arg2, v61e(0x0)

    Begin block 0x626
    prev=[0x613], succ=[0x635, 0x636]
    =================================
    0x62a: v62a = MUL v613arg0, v613arg1
    0x62f: v62f = ISZERO v613arg1
    0x630: v630 = ISZERO v62f
    0x631: v631(0x636) = CONST 
    0x634: JUMPI v631(0x636), v630

    Begin block 0x635
    prev=[0x626], succ=[]
    =================================
    0x635: THROW 

    Begin block 0x636
    prev=[0x626], succ=[0x63d, 0x4cbb]
    =================================
    0x637: v637 = DIV v62a, v613arg1
    0x638: v638 = EQ v637, v613arg0
    0x639: v639(0x4cbb) = CONST 
    0x63c: JUMPI v639(0x4cbb), v638

    Begin block 0x63d
    prev=[0x636], succ=[]
    =================================
    0x63d: v63d(0x0) = CONST 
    0x640: REVERT v63d(0x0), v63d(0x0)

    Begin block 0x4cbb
    prev=[0x636], succ=[0x8aef]
    =================================
    0x6b48: v6b48(0x8aef) = CONST 
    0x6b68: JUMP v6b48(0x8aef)

    Begin block 0x8aef
    prev=[0x4cbb], succ=[]
    =================================
    0x8af5: RETURNPRIVATE v613arg2, v62a

}

function 0x64c(v64carg0, v64carg1, v64carg2) private {
    Begin block 0x64c
    prev=[], succ=[0x657, 0x65b]
    =================================
    0x64d: v64d(0x0) = CONST 
    0x652: v652 = GT v64carg0, v64d(0x0)
    0x653: v653(0x65b) = CONST 
    0x656: JUMPI v653(0x65b), v652

    Begin block 0x657
    prev=[0x64c], succ=[]
    =================================
    0x657: v657(0x0) = CONST 
    0x65a: REVERT v657(0x0), v657(0x0)

    Begin block 0x65b
    prev=[0x64c], succ=[0x665, 0x666]
    =================================
    0x65f: v65f = ISZERO v64carg0
    0x660: v660 = ISZERO v65f
    0x661: v661(0x666) = CONST 
    0x664: JUMPI v661(0x666), v660

    Begin block 0x665
    prev=[0x65b], succ=[]
    =================================
    0x665: THROW 

    Begin block 0x666
    prev=[0x65b], succ=[]
    =================================
    0x667: v667 = DIV v64carg1, v64carg0
    0x66e: RETURNPRIVATE v64carg2, v667

}

function 0x66f(v66farg0, v66farg1, v66farg2) private {
    Begin block 0x66f
    prev=[], succ=[0x67b, 0x67f]
    =================================
    0x670: v670(0x0) = CONST 
    0x675: v675 = GT v66farg0, v66farg1
    0x676: v676 = ISZERO v675
    0x677: v677(0x67f) = CONST 
    0x67a: JUMPI v677(0x67f), v676

    Begin block 0x67b
    prev=[0x66f], succ=[]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67e: REVERT v67b(0x0), v67b(0x0)

    Begin block 0x67f
    prev=[0x66f], succ=[]
    =================================
    0x683: v683 = SUB v66farg1, v66farg0
    0x685: RETURNPRIVATE v66farg2, v683

}

function 0x686(v686arg0, v686arg1, v686arg2) private {
    Begin block 0x686
    prev=[], succ=[0x694, 0x6b88]
    =================================
    0x687: v687(0x0) = CONST 
    0x68b: v68b = ADD v686arg0, v686arg1
    0x68e: v68e = LT v68b, v686arg1
    0x68f: v68f = ISZERO v68e
    0x690: v690(0x6b88) = CONST 
    0x693: JUMPI v690(0x6b88), v68f

    Begin block 0x694
    prev=[0x686], succ=[]
    =================================
    0x694: v694(0x0) = CONST 
    0x697: REVERT v694(0x0), v694(0x0)

    Begin block 0x6b88
    prev=[0x686], succ=[0x8ac9]
    =================================
    0x8a15: v8a15(0x8ac9) = CONST 
    0x8a35: JUMP v8a15(0x8ac9)

    Begin block 0x8ac9
    prev=[0x6b88], succ=[]
    =================================
    0x8acf: RETURNPRIVATE v686arg2, v68b

}

function 0x698(v698arg0) private {
    Begin block 0x698
    prev=[], succ=[0x6af, 0x6fe]
    =================================
    0x699: v699 = CALLER 
    0x69a: v69a(0x0) = CONST 
    0x69e: MSTORE v69a(0x0), v699
    0x69f: v69f(0x20) = CONST 
    0x6a3: MSTORE v69f(0x20), v69a(0x0)
    0x6a4: v6a4(0x40) = CONST 
    0x6a7: v6a7 = SHA3 v69a(0x0), v6a4(0x40)
    0x6a8: v6a8 = SLOAD v6a7
    0x6aa: v6aa = LT v69a(0x0), v6a8
    0x6ab: v6ab(0x6fe) = CONST 
    0x6ae: JUMPI v6ab(0x6fe), v6aa

    Begin block 0x6af
    prev=[0x698], succ=[]
    =================================
    0x6af: v6af(0x40) = CONST 
    0x6b2: v6b2 = MLOAD v6af(0x40)
    0x6b3: v6b3(0xe5) = CONST 
    0x6b5: v6b5(0x2) = CONST 
    0x6b7: v6b7(0x2000000000000000000000000000000000000000000000000000000000) = EXP v6b5(0x2), v6b3(0xe5)
    0x6b8: v6b8(0x461bcd) = CONST 
    0x6bc: v6bc(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v6b8(0x461bcd), v6b7(0x2000000000000000000000000000000000000000000000000000000000)
    0x6be: MSTORE v6b2, v6bc(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x6bf: v6bf(0x20) = CONST 
    0x6c1: v6c1(0x4) = CONST 
    0x6c4: v6c4 = ADD v6b2, v6c1(0x4)
    0x6c5: MSTORE v6c4, v6bf(0x20)
    0x6c6: v6c6(0x11) = CONST 
    0x6c8: v6c8(0x24) = CONST 
    0x6cb: v6cb = ADD v6b2, v6c8(0x24)
    0x6cc: MSTORE v6cb, v6c6(0x11)
    0x6cd: v6cd(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x6ee: v6ee(0x44) = CONST 
    0x6f1: v6f1 = ADD v6b2, v6ee(0x44)
    0x6f2: MSTORE v6f1, v6cd(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x6f4: v6f4 = MLOAD v6af(0x40)
    0x6f8: v6f8 = SUB v6b2, v6f4
    0x6f9: v6f9(0x64) = CONST 
    0x6fb: v6fb = ADD v6f9(0x64), v6f8
    0x6fd: REVERT v6f4, v6fb

    Begin block 0x6fe
    prev=[0x698], succ=[0x720]
    =================================
    0x6ff: v6ff(0x6) = CONST 
    0x701: v701 = SLOAD v6ff(0x6)
    0x702: v702 = CALLER 
    0x703: v703(0x0) = CONST 
    0x707: MSTORE v703(0x0), v702
    0x708: v708(0x1) = CONST 
    0x70a: v70a(0x20) = CONST 
    0x70c: MSTORE v70a(0x20), v708(0x1)
    0x70d: v70d(0x40) = CONST 
    0x710: v710 = SHA3 v703(0x0), v70d(0x40)
    0x711: v711 = SLOAD v710
    0x712: v712(0x720) = CONST 
    0x716: v716(0xffffffff) = CONST 
    0x71b: v71b(0x686) = CONST 
    0x71e: v71e(0x686) = AND v71b(0x686), v716(0xffffffff)
    0x71f: v71f_0 = CALLPRIVATE v71e(0x686), v701, v711, v712(0x720)

    Begin block 0x720
    prev=[0x6fe], succ=[0x728, 0x777]
    =================================
    0x721: v721 = TIMESTAMP 
    0x722: v722 = LT v721, v71f_0
    0x723: v723 = ISZERO v722
    0x724: v724(0x777) = CONST 
    0x727: JUMPI v724(0x777), v723

    Begin block 0x728
    prev=[0x720], succ=[]
    =================================
    0x728: v728(0x40) = CONST 
    0x72b: v72b = MLOAD v728(0x40)
    0x72c: v72c(0xe5) = CONST 
    0x72e: v72e(0x2) = CONST 
    0x730: v730(0x2000000000000000000000000000000000000000000000000000000000) = EXP v72e(0x2), v72c(0xe5)
    0x731: v731(0x461bcd) = CONST 
    0x735: v735(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v731(0x461bcd), v730(0x2000000000000000000000000000000000000000000000000000000000)
    0x737: MSTORE v72b, v735(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x738: v738(0x20) = CONST 
    0x73a: v73a(0x4) = CONST 
    0x73d: v73d = ADD v72b, v73a(0x4)
    0x73e: MSTORE v73d, v738(0x20)
    0x73f: v73f(0x11) = CONST 
    0x741: v741(0x24) = CONST 
    0x744: v744 = ADD v72b, v741(0x24)
    0x745: MSTORE v744, v73f(0x11)
    0x746: v746(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x767: v767(0x44) = CONST 
    0x76a: v76a = ADD v72b, v767(0x44)
    0x76b: MSTORE v76a, v746(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x76d: v76d = MLOAD v728(0x40)
    0x771: v771 = SUB v72b, v76d
    0x772: v772(0x64) = CONST 
    0x774: v774 = ADD v772(0x64), v771
    0x776: REVERT v76d, v774

    Begin block 0x777
    prev=[0x720], succ=[0x8a55]
    =================================
    0x778: v778 = CALLER 
    0x779: v779(0x0) = CONST 
    0x77d: MSTORE v779(0x0), v778
    0x77e: v77e(0x2) = CONST 
    0x780: v780(0x20) = CONST 
    0x784: MSTORE v780(0x20), v77e(0x2)
    0x785: v785(0x40) = CONST 
    0x789: v789 = SHA3 v779(0x0), v785(0x40)
    0x78a: v78a = SLOAD v789
    0x78b: v78b(0x4) = CONST 
    0x78d: v78d = SLOAD v78b(0x4)
    0x791: MSTORE v780(0x20), v779(0x0)
    0x793: v793 = SHA3 v779(0x0), v785(0x40)
    0x794: v794 = SLOAD v793
    0x795: v795(0x7aa) = CONST 
    0x799: v799(0x64) = CONST 
    0x79c: v79c(0x8a55) = CONST 
    0x7a0: v7a0(0xffffffff) = CONST 
    0x7a5: v7a5(0x613) = CONST 
    0x7a8: v7a8(0x613) = AND v7a5(0x613), v7a0(0xffffffff)
    0x7a9: v7a9_0 = CALLPRIVATE v7a8(0x613), v78d, v794, v79c(0x8a55)

    Begin block 0x8a55
    prev=[0x777], succ=[0x7aa]
    =================================
    0x8a57: v8a57(0xffffffff) = CONST 
    0x8a5c: v8a5c(0x64c) = CONST 
    0x8a5f: v8a5f(0x64c) = AND v8a5c(0x64c), v8a57(0xffffffff)
    0x8a60: v8a60_0 = CALLPRIVATE v8a5f(0x64c), v799(0x64), v7a9_0, v795(0x7aa)

    Begin block 0x7aa
    prev=[0x8a55], succ=[0x7b0, 0x7d9]
    =================================
    0x7ab: v7ab = GT v8a60_0, v78a
    0x7ac: v7ac(0x7d9) = CONST 
    0x7af: JUMPI v7ac(0x7d9), v7ab

    Begin block 0x7b0
    prev=[0x7aa], succ=[0x831]
    =================================
    0x7b0: v7b0 = CALLER 
    0x7b1: v7b1(0x0) = CONST 
    0x7b5: MSTORE v7b1(0x0), v7b0
    0x7b6: v7b6(0x20) = CONST 
    0x7ba: MSTORE v7b6(0x20), v7b1(0x0)
    0x7bb: v7bb(0x40) = CONST 
    0x7bf: v7bf = SHA3 v7b1(0x0), v7bb(0x40)
    0x7c2: SSTORE v7bf, v7b1(0x0)
    0x7c3: v7c3(0x1) = CONST 
    0x7c6: MSTORE v7b6(0x20), v7c3(0x1)
    0x7c9: v7c9 = SHA3 v7b1(0x0), v7bb(0x40)
    0x7cc: SSTORE v7c9, v7b1(0x0)
    0x7cd: v7cd(0x2) = CONST 
    0x7d1: MSTORE v7b6(0x20), v7cd(0x2)
    0x7d3: v7d3 = SHA3 v7b1(0x0), v7bb(0x40)
    0x7d4: SSTORE v7d3, v7b1(0x0)
    0x7d5: v7d5(0x831) = CONST 
    0x7d8: JUMP v7d5(0x831)

    Begin block 0x831
    prev=[0x7b0], succ=[]
    =================================
    0x833: RETURNPRIVATE v698arg0

    Begin block 0x7d9
    prev=[0x7aa], succ=[0x7e1]
    =================================
    0x7da: v7da(0x7e1) = CONST 
    0x7dd: v7dd(0x546) = CONST 
    0x7e0: v7e0_0 = CALLPRIVATE v7dd(0x546), v7da(0x7e1)

    Begin block 0x7e1
    prev=[0x7d9], succ=[0x828, 0x8a80]
    =================================
    0x7e2: v7e2 = CALLER 
    0x7e3: v7e3(0x0) = CONST 
    0x7e7: MSTORE v7e3(0x0), v7e2
    0x7e8: v7e8(0x1) = CONST 
    0x7ea: v7ea(0x20) = CONST 
    0x7ee: MSTORE v7ea(0x20), v7e8(0x1)
    0x7ef: v7ef(0x40) = CONST 
    0x7f3: v7f3 = SHA3 v7e3(0x0), v7ef(0x40)
    0x7f4: v7f4 = TIMESTAMP 
    0x7f6: SSTORE v7f3, v7f4
    0x7f7: v7f7(0x2) = CONST 
    0x7fb: MSTORE v7ea(0x20), v7f7(0x2)
    0x7fe: v7fe = SHA3 v7e3(0x0), v7ef(0x40)
    0x800: v800 = SLOAD v7fe
    0x802: v802 = ADD v7e0_0, v800
    0x804: SSTORE v7fe, v802
    0x805: v805 = MLOAD v7ef(0x40)
    0x80c: v80c = ISZERO v7e0_0
    0x80d: v80d(0x8fc) = CONST 
    0x810: v810 = MUL v80d(0x8fc), v80c
    0x81b: v81b = CALL v810, v7e2, v7e0_0, v805, v7e3(0x0), v805, v7e3(0x0)
    0x821: v821 = ISZERO v81b
    0x823: v823 = ISZERO v821
    0x824: v824(0x8a80) = CONST 
    0x827: JUMPI v824(0x8a80), v823

    Begin block 0x828
    prev=[0x7e1], succ=[]
    =================================
    0x828: v828 = RETURNDATASIZE 
    0x829: v829(0x0) = CONST 
    0x82c: RETURNDATACOPY v829(0x0), v829(0x0), v828
    0x82d: v82d = RETURNDATASIZE 
    0x82e: v82e(0x0) = CONST 
    0x830: REVERT v82e(0x0), v82d

    Begin block 0x8a80
    prev=[0x7e1], succ=[]
    =================================
    0x8a83: RETURNPRIVATE v698arg0

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xa7, 0xb3]
    =================================
    0x99: v99 = CALLVALUE 
    0x9a: v9a(0x64f43391f000) = CONST 
    0xa1: va1 = EQ v9a(0x64f43391f000), v99
    0xa2: va2 = ISZERO va1
    0xa3: va3(0xb3) = CONST 
    0xa6: JUMPI va3(0xb3), va2

    Begin block 0xa7
    prev=[0x98], succ=[0xae]
    =================================
    0xa7: va7(0xae) = CONST 
    0xaa: vaa(0x200) = CONST 
    0xad: CALLPRIVATE vaa(0x200), va7(0xae)

    Begin block 0xae
    prev=[0xa7], succ=[0xbb]
    =================================
    0xaf: vaf(0xbb) = CONST 
    0xb2: JUMP vaf(0xbb)

    Begin block 0xbb
    prev=[0xae, 0xb3], succ=[]
    =================================
    0xbc: STOP 

    Begin block 0xb3
    prev=[0x98], succ=[0xbb]
    =================================
    0xb4: vb4(0xbb) = CONST 
    0xb7: vb7(0x3b8) = CONST 
    0xba: CALLPRIVATE vb7(0x3b8), vb4(0xbb)

}

function userWithdraw(address)() public {
    Begin block 0xbd
    prev=[], succ=[0xc5, 0xc9]
    =================================
    0xbe: vbe = CALLVALUE 
    0xc0: vc0 = ISZERO vbe
    0xc1: vc1(0xc9) = CONST 
    0xc4: JUMPI vc1(0xc9), vc0

    Begin block 0xc5
    prev=[0xbd], succ=[]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc8: REVERT vc5(0x0), vc5(0x0)

    Begin block 0xc9
    prev=[0xbd], succ=[0x52e]
    =================================
    0xcb: vcb(0x49fc) = CONST 
    0xce: vce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3: ve3(0x4) = CONST 
    0xe5: ve5 = CALLDATALOAD ve3(0x4)
    0xe6: ve6 = AND ve5, vce(0xffffffffffffffffffffffffffffffffffffffff)
    0xe7: ve7(0x52e) = CONST 
    0xea: JUMP ve7(0x52e)

    Begin block 0x52e
    prev=[0xc9], succ=[0x49fc]
    =================================
    0x52f: v52f(0x2) = CONST 
    0x531: v531(0x20) = CONST 
    0x533: MSTORE v531(0x20), v52f(0x2)
    0x534: v534(0x0) = CONST 
    0x538: MSTORE v534(0x0), ve6
    0x539: v539(0x40) = CONST 
    0x53c: v53c = SHA3 v534(0x0), v539(0x40)
    0x53d: v53d = SLOAD v53c
    0x53f: JUMP vcb(0x49fc)

    Begin block 0x49fc
    prev=[0x52e], succ=[]
    =================================
    0x49fd: v49fd(0x40) = CONST 
    0x4a00: v4a00 = MLOAD v49fd(0x40)
    0x4a03: MSTORE v4a00, v53d
    0x4a04: v4a04 = MLOAD v49fd(0x40)
    0x4a08: v4a08 = SUB v4a00, v4a04
    0x4a09: v4a09(0x20) = CONST 
    0x4a0b: v4a0b = ADD v4a09(0x20), v4a08
    0x4a0d: RETURN v4a04, v4a0b

}

function maxInvest()() public {
    Begin block 0xfd
    prev=[], succ=[0x105, 0x109]
    =================================
    0xfe: vfe = CALLVALUE 
    0x100: v100 = ISZERO vfe
    0x101: v101(0x109) = CONST 
    0x104: JUMPI v101(0x109), v100

    Begin block 0x105
    prev=[0xfd], succ=[]
    =================================
    0x105: v105(0x0) = CONST 
    0x108: REVERT v105(0x0), v105(0x0)

    Begin block 0x109
    prev=[0xfd], succ=[0x540]
    =================================
    0x10b: v10b(0x4a2d) = CONST 
    0x10e: v10e(0x540) = CONST 
    0x111: JUMP v10e(0x540)

    Begin block 0x540
    prev=[0x109], succ=[0x4a2d]
    =================================
    0x541: v541(0x9) = CONST 
    0x543: v543 = SLOAD v541(0x9)
    0x545: JUMP v10b(0x4a2d)

    Begin block 0x4a2d
    prev=[0x540], succ=[]
    =================================
    0x4a2e: v4a2e(0x40) = CONST 
    0x4a31: v4a31 = MLOAD v4a2e(0x40)
    0x4a34: MSTORE v4a31, v543
    0x4a35: v4a35 = MLOAD v4a2e(0x40)
    0x4a39: v4a39 = SUB v4a31, v4a35
    0x4a3a: v4a3a(0x20) = CONST 
    0x4a3c: v4a3c = ADD v4a3a(0x20), v4a39
    0x4a3e: RETURN v4a35, v4a3c

}

