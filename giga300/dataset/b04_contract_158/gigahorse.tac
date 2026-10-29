// ---- Gigahorse recovered facts ----
// Contract: b04_contract_158
// Public functions (9):
//   balance(address)  [0xe3d670d7]
//   countOfInvestors()  [0xf3f7d633]
//   fallback()  [0x00000000]
//   ownerAddress()  [0x8f84aa09]
//   payoutAmount()  [0x6b46c8c3]
//   percentRate()  [0x8090114f]
//   percentWithdraw(address)  [0x7960eff8]
//   stepTime()  [0xf488fdd0]
//   time(address)  [0x7c67a3e2]
// Storage (7 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x27bba]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x221ba: v221ba(0x27bba) = CONST 
    0x221da: JUMPI v221ba(0x27bba), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x285ba]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6b46c8c3) = CONST 
    0x3b: v3b = EQ v34, v35(0x6b46c8c3)
    0x22bba: v22bba(0x285ba) = CONST 
    0x22bda: JUMPI v22bba(0x285ba), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x28fba]
    =================================
    0x41: v41(0x7960eff8) = CONST 
    0x46: v46 = EQ v41(0x7960eff8), v34
    0x235ba: v235ba(0x28fba) = CONST 
    0x235da: JUMPI v235ba(0x28fba), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x299ba]
    =================================
    0x4c: v4c(0x7c67a3e2) = CONST 
    0x51: v51 = EQ v4c(0x7c67a3e2), v34
    0x23fba: v23fba(0x299ba) = CONST 
    0x23fda: JUMPI v23fba(0x299ba), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2a3ba]
    =================================
    0x57: v57(0x8090114f) = CONST 
    0x5c: v5c = EQ v57(0x8090114f), v34
    0x249ba: v249ba(0x2a3ba) = CONST 
    0x249da: JUMPI v249ba(0x2a3ba), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2adba]
    =================================
    0x62: v62(0x8f84aa09) = CONST 
    0x67: v67 = EQ v62(0x8f84aa09), v34
    0x253ba: v253ba(0x2adba) = CONST 
    0x253da: JUMPI v253ba(0x2adba), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2b7ba]
    =================================
    0x6d: v6d(0xe3d670d7) = CONST 
    0x72: v72 = EQ v6d(0xe3d670d7), v34
    0x25dba: v25dba(0x2b7ba) = CONST 
    0x25dda: JUMPI v25dba(0x2b7ba), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2c1ba]
    =================================
    0x78: v78(0xf3f7d633) = CONST 
    0x7d: v7d = EQ v78(0xf3f7d633), v34
    0x267ba: v267ba(0x2c1ba) = CONST 
    0x267da: JUMPI v267ba(0x2c1ba), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x27bba, 0x2cbba]
    =================================
    0x83: v83(0xf488fdd0) = CONST 
    0x88: v88 = EQ v83(0xf488fdd0), v34
    0x271ba: v271ba(0x2cbba) = CONST 
    0x271da: JUMPI v271ba(0x2cbba), v88

    Begin block 0x27bba
    prev=[0x0, 0x82], succ=[]
    =================================
    0x27bda: v27bda(0x8d) = CONST 
    0x27bfa: CALLPRIVATE v27bda(0x8d)

    Begin block 0x2cbba
    prev=[0x82], succ=[]
    =================================
    0x2cbda: v2cbda(0x1b0) = CONST 
    0x2cbfa: CALLPRIVATE v2cbda(0x1b0)

    Begin block 0x2c1ba
    prev=[0x77], succ=[]
    =================================
    0x2c1da: v2c1da(0x19b) = CONST 
    0x2c1fa: CALLPRIVATE v2c1da(0x19b)

    Begin block 0x2b7ba
    prev=[0x6c], succ=[]
    =================================
    0x2b7da: v2b7da(0x16d) = CONST 
    0x2b7fa: CALLPRIVATE v2b7da(0x16d)

    Begin block 0x2adba
    prev=[0x61], succ=[]
    =================================
    0x2adda: v2adda(0x12f) = CONST 
    0x2adfa: CALLPRIVATE v2adda(0x12f)

    Begin block 0x2a3ba
    prev=[0x56], succ=[]
    =================================
    0x2a3da: v2a3da(0x11a) = CONST 
    0x2a3fa: CALLPRIVATE v2a3da(0x11a)

    Begin block 0x299ba
    prev=[0x4b], succ=[]
    =================================
    0x299da: v299da(0xec) = CONST 
    0x299fa: CALLPRIVATE v299da(0xec)

    Begin block 0x28fba
    prev=[0x40], succ=[]
    =================================
    0x28fda: v28fda(0xbe) = CONST 
    0x28ffa: CALLPRIVATE v28fda(0xbe)

    Begin block 0x285ba
    prev=[0xd], succ=[]
    =================================
    0x285da: v285da(0x97) = CONST 
    0x285fa: CALLPRIVATE v285da(0x97)

}

function percentRate()() public {
    Begin block 0x11a
    prev=[], succ=[0x122, 0x126]
    =================================
    0x11b: v11b = CALLVALUE 
    0x11d: v11d = ISZERO v11b
    0x11e: v11e(0x126) = CONST 
    0x121: JUMPI v11e(0x126), v11d

    Begin block 0x122
    prev=[0x11a], succ=[]
    =================================
    0x122: v122(0x0) = CONST 
    0x125: REVERT v122(0x0), v122(0x0)

    Begin block 0x126
    prev=[0x11a], succ=[0x95d7]
    =================================
    0x128: v128(0x95d7) = CONST 
    0x12b: v12b(0x3cd) = CONST 
    0x12e: v12e_0 = CALLPRIVATE v12b(0x3cd), v128(0x95d7)

    Begin block 0x95d7
    prev=[0x126], succ=[]
    =================================
    0x95d8: v95d8(0x40) = CONST 
    0x95db: v95db = MLOAD v95d8(0x40)
    0x95de: MSTORE v95db, v12e_0
    0x95df: v95df = MLOAD v95d8(0x40)
    0x95e3: v95e3 = SUB v95db, v95df
    0x95e4: v95e4(0x20) = CONST 
    0x95e6: v95e6 = ADD v95e4(0x20), v95e3
    0x95e8: RETURN v95df, v95e6

}

function ownerAddress()() public {
    Begin block 0x12f
    prev=[], succ=[0x137, 0x13b]
    =================================
    0x130: v130 = CALLVALUE 
    0x132: v132 = ISZERO v130
    0x133: v133(0x13b) = CONST 
    0x136: JUMPI v133(0x13b), v132

    Begin block 0x137
    prev=[0x12f], succ=[]
    =================================
    0x137: v137(0x0) = CONST 
    0x13a: REVERT v137(0x0), v137(0x0)

    Begin block 0x13b
    prev=[0x12f], succ=[0x467]
    =================================
    0x13d: v13d(0x144) = CONST 
    0x140: v140(0x467) = CONST 
    0x143: JUMP v140(0x467)

    Begin block 0x467
    prev=[0x13b], succ=[0x144]
    =================================
    0x468: v468(0x5) = CONST 
    0x46a: v46a = SLOAD v468(0x5)
    0x46b: v46b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x480: v480 = AND v46b(0xffffffffffffffffffffffffffffffffffffffff), v46a
    0x482: JUMP v13d(0x144)

    Begin block 0x144
    prev=[0x467], succ=[]
    =================================
    0x145: v145(0x40) = CONST 
    0x148: v148 = MLOAD v145(0x40)
    0x149: v149(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160: v160 = AND v480, v149(0xffffffffffffffffffffffffffffffffffffffff)
    0x162: MSTORE v148, v160
    0x163: v163 = MLOAD v145(0x40)
    0x167: v167 = SUB v148, v163
    0x168: v168(0x20) = CONST 
    0x16a: v16a = ADD v168(0x20), v167
    0x16c: RETURN v163, v16a

}

function balance(address)() public {
    Begin block 0x16d
    prev=[], succ=[0x175, 0x179]
    =================================
    0x16e: v16e = CALLVALUE 
    0x170: v170 = ISZERO v16e
    0x171: v171(0x179) = CONST 
    0x174: JUMPI v171(0x179), v170

    Begin block 0x175
    prev=[0x16d], succ=[]
    =================================
    0x175: v175(0x0) = CONST 
    0x178: REVERT v175(0x0), v175(0x0)

    Begin block 0x179
    prev=[0x16d], succ=[0x483]
    =================================
    0x17b: v17b(0x9608) = CONST 
    0x17e: v17e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x193: v193(0x4) = CONST 
    0x195: v195 = CALLDATALOAD v193(0x4)
    0x196: v196 = AND v195, v17e(0xffffffffffffffffffffffffffffffffffffffff)
    0x197: v197(0x483) = CONST 
    0x19a: JUMP v197(0x483)

    Begin block 0x483
    prev=[0x179], succ=[0x9608]
    =================================
    0x484: v484(0x0) = CONST 
    0x486: v486(0x20) = CONST 
    0x48a: MSTORE v486(0x20), v484(0x0)
    0x48d: MSTORE v484(0x0), v196
    0x48e: v48e(0x40) = CONST 
    0x491: v491 = SHA3 v484(0x0), v48e(0x40)
    0x492: v492 = SLOAD v491
    0x494: JUMP v17b(0x9608)

    Begin block 0x9608
    prev=[0x483], succ=[]
    =================================
    0x9609: v9609(0x40) = CONST 
    0x960c: v960c = MLOAD v9609(0x40)
    0x960f: MSTORE v960c, v492
    0x9610: v9610 = MLOAD v9609(0x40)
    0x9614: v9614 = SUB v960c, v9610
    0x9615: v9615(0x20) = CONST 
    0x9617: v9617 = ADD v9615(0x20), v9614
    0x9619: RETURN v9610, v9617

}

function countOfInvestors()() public {
    Begin block 0x19b
    prev=[], succ=[0x1a3, 0x1a7]
    =================================
    0x19c: v19c = CALLVALUE 
    0x19e: v19e = ISZERO v19c
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19e

    Begin block 0x1a3
    prev=[0x19b], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a7
    prev=[0x19b], succ=[0x495]
    =================================
    0x1a9: v1a9(0x9639) = CONST 
    0x1ac: v1ac(0x495) = CONST 
    0x1af: JUMP v1ac(0x495)

    Begin block 0x495
    prev=[0x1a7], succ=[0x9639]
    =================================
    0x496: v496(0x4) = CONST 
    0x498: v498 = SLOAD v496(0x4)
    0x49a: JUMP v1a9(0x9639)

    Begin block 0x9639
    prev=[0x495], succ=[]
    =================================
    0x963a: v963a(0x40) = CONST 
    0x963d: v963d = MLOAD v963a(0x40)
    0x9640: MSTORE v963d, v498
    0x9641: v9641 = MLOAD v963a(0x40)
    0x9645: v9645 = SUB v963d, v9641
    0x9646: v9646(0x20) = CONST 
    0x9648: v9648 = ADD v9646(0x20), v9645
    0x964a: RETURN v9641, v9648

}

function stepTime()() public {
    Begin block 0x1b0
    prev=[], succ=[0x1b8, 0x1bc]
    =================================
    0x1b1: v1b1 = CALLVALUE 
    0x1b3: v1b3 = ISZERO v1b1
    0x1b4: v1b4(0x1bc) = CONST 
    0x1b7: JUMPI v1b4(0x1bc), v1b3

    Begin block 0x1b8
    prev=[0x1b0], succ=[]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1bb: REVERT v1b8(0x0), v1b8(0x0)

    Begin block 0x1bc
    prev=[0x1b0], succ=[0x49b]
    =================================
    0x1be: v1be(0x966a) = CONST 
    0x1c1: v1c1(0x49b) = CONST 
    0x1c4: JUMP v1c1(0x49b)

    Begin block 0x49b
    prev=[0x1bc], succ=[0x966a]
    =================================
    0x49c: v49c(0x3) = CONST 
    0x49e: v49e = SLOAD v49c(0x3)
    0x4a0: JUMP v1be(0x966a)

    Begin block 0x966a
    prev=[0x49b], succ=[]
    =================================
    0x966b: v966b(0x40) = CONST 
    0x966e: v966e = MLOAD v966b(0x40)
    0x9671: MSTORE v966e, v49e
    0x9672: v9672 = MLOAD v966b(0x40)
    0x9676: v9676 = SUB v966e, v9672
    0x9677: v9677(0x20) = CONST 
    0x9679: v9679 = ADD v9677(0x20), v9676
    0x967b: RETURN v9672, v9679

}

function 0x1c5(v1c5arg0) private {
    Begin block 0x1c5
    prev=[], succ=[0x1cf, 0x31d]
    =================================
    0x1c6: v1c6(0x0) = CONST 
    0x1c8: v1c8 = CALLVALUE 
    0x1c9: v1c9 = GT v1c8, v1c6(0x0)
    0x1ca: v1ca = ISZERO v1c9
    0x1cb: v1cb(0x31d) = CONST 
    0x1ce: JUMPI v1cb(0x31d), v1ca

    Begin block 0x1cf
    prev=[0x1c5], succ=[0x1e5, 0x1ee]
    =================================
    0x1cf: v1cf = CALLER 
    0x1d0: v1d0(0x0) = CONST 
    0x1d4: MSTORE v1d0(0x0), v1cf
    0x1d5: v1d5(0x20) = CONST 
    0x1d9: MSTORE v1d5(0x20), v1d0(0x0)
    0x1da: v1da(0x40) = CONST 
    0x1dd: v1dd = SHA3 v1d0(0x0), v1da(0x40)
    0x1de: v1de = SLOAD v1dd
    0x1df: v1df = ISZERO v1de
    0x1e0: v1e0 = ISZERO v1df
    0x1e1: v1e1(0x1ee) = CONST 
    0x1e4: JUMPI v1e1(0x1ee), v1e0

    Begin block 0x1e5
    prev=[0x1cf], succ=[0x1ee]
    =================================
    0x1e5: v1e5(0x4) = CONST 
    0x1e8: v1e8 = SLOAD v1e5(0x4)
    0x1e9: v1e9(0x1) = CONST 
    0x1eb: v1eb = ADD v1e9(0x1), v1e8
    0x1ed: SSTORE v1e5(0x4), v1eb
    0xe72: ve72(0x1ee) = CONST 
    0xe92: JUMP ve72(0x1ee)

    Begin block 0x1ee
    prev=[0x1cf, 0x1e5], succ=[0x206, 0x22b]
    =================================
    0x1ef: v1ef = CALLER 
    0x1f0: v1f0(0x0) = CONST 
    0x1f4: MSTORE v1f0(0x0), v1ef
    0x1f5: v1f5(0x20) = CONST 
    0x1f9: MSTORE v1f5(0x20), v1f0(0x0)
    0x1fa: v1fa(0x40) = CONST 
    0x1fd: v1fd = SHA3 v1f0(0x0), v1fa(0x40)
    0x1fe: v1fe = SLOAD v1fd
    0x1ff: v1ff = GT v1fe, v1f0(0x0)
    0x201: v201 = ISZERO v1ff
    0x202: v202(0x22b) = CONST 
    0x205: JUMPI v202(0x22b), v201

    Begin block 0x206
    prev=[0x1ee], succ=[0x228]
    =================================
    0x207: v207(0x3) = CONST 
    0x209: v209 = SLOAD v207(0x3)
    0x20a: v20a = CALLER 
    0x20b: v20b(0x0) = CONST 
    0x20f: MSTORE v20b(0x0), v20a
    0x210: v210(0x1) = CONST 
    0x212: v212(0x20) = CONST 
    0x214: MSTORE v212(0x20), v210(0x1)
    0x215: v215(0x40) = CONST 
    0x218: v218 = SHA3 v20b(0x0), v215(0x40)
    0x219: v219 = SLOAD v218
    0x21a: v21a(0x228) = CONST 
    0x21e: v21e(0xffffffff) = CONST 
    0x223: v223(0x4a1) = CONST 
    0x226: v226(0x4a1) = AND v223(0x4a1), v21e(0xffffffff)
    0x227: v227_0 = CALLPRIVATE v226(0x4a1), v209, v219, v21a(0x228)

    Begin block 0x228
    prev=[0x206], succ=[0x22b]
    =================================
    0x229: v229 = TIMESTAMP 
    0x22a: v22a = GT v229, v227_0
    0x1872: v1872(0x22b) = CONST 
    0x1892: JUMP v1872(0x22b)

    Begin block 0x22b
    prev=[0x1ee, 0x228], succ=[0x231, 0x238]
    =================================
    0x22b_0x0: v22b_0 = PHI v1ff, v22a
    0x22c: v22c = ISZERO v22b_0
    0x22d: v22d(0x238) = CONST 
    0x230: JUMPI v22d(0x238), v22c

    Begin block 0x231
    prev=[0x22b], succ=[0x238]
    =================================
    0x231: v231(0x238) = CONST 
    0x234: v234(0x4bb) = CONST 
    0x237: CALLPRIVATE v234(0x4bb), v231(0x238)

    Begin block 0x238
    prev=[0x22b, 0x231], succ=[0x258]
    =================================
    0x239: v239 = CALLER 
    0x23a: v23a(0x0) = CONST 
    0x23e: MSTORE v23a(0x0), v239
    0x23f: v23f(0x20) = CONST 
    0x243: MSTORE v23f(0x20), v23a(0x0)
    0x244: v244(0x40) = CONST 
    0x247: v247 = SHA3 v23a(0x0), v244(0x40)
    0x248: v248 = SLOAD v247
    0x249: v249(0x258) = CONST 
    0x24d: v24d = CALLVALUE 
    0x24e: v24e(0xffffffff) = CONST 
    0x253: v253(0x4a1) = CONST 
    0x256: v256(0x4a1) = AND v253(0x4a1), v24e(0xffffffff)
    0x257: v257_0 = CALLPRIVATE v256(0x4a1), v24d, v248, v249(0x258)

    Begin block 0x258
    prev=[0x238], succ=[0x969b]
    =================================
    0x259: v259 = CALLER 
    0x25a: v25a(0x0) = CONST 
    0x25e: MSTORE v25a(0x0), v259
    0x25f: v25f(0x20) = CONST 
    0x263: MSTORE v25f(0x20), v25a(0x0)
    0x264: v264(0x40) = CONST 
    0x268: v268 = SHA3 v25a(0x0), v264(0x40)
    0x26c: SSTORE v268, v257_0
    0x26d: v26d(0x1) = CONST 
    0x270: MSTORE v25f(0x20), v26d(0x1)
    0x271: v271 = SHA3 v25a(0x0), v264(0x40)
    0x272: v272 = TIMESTAMP 
    0x274: SSTORE v271, v272
    0x275: v275(0x5) = CONST 
    0x277: v277 = SLOAD v275(0x5)
    0x278: v278(0x6) = CONST 
    0x27a: v27a = SLOAD v278(0x6)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x292: v292 = AND v277, v27b(0xffffffffffffffffffffffffffffffffffffffff)
    0x294: v294(0x8fc) = CONST 
    0x298: v298(0x2b5) = CONST 
    0x29c: v29c(0x64) = CONST 
    0x29f: v29f(0x969b) = CONST 
    0x2a3: v2a3 = CALLVALUE 
    0x2a5: v2a5(0x6b9) = CONST 
    0x2a8: v2a8_0 = CALLPRIVATE v2a5(0x6b9), v27a, v2a3, v29f(0x969b)

    Begin block 0x969b
    prev=[0x258], succ=[0x2b5]
    =================================
    0x969d: v969d(0xffffffff) = CONST 
    0x96a2: v96a2(0x6e4) = CONST 
    0x96a5: v96a5(0x6e4) = AND v96a2(0x6e4), v969d(0xffffffff)
    0x96a6: v96a6_0 = CALLPRIVATE v96a5(0x6e4), v29c(0x64), v2a8_0, v298(0x2b5)

    Begin block 0x2b5
    prev=[0x969b], succ=[0x2d4, 0x2dd]
    =================================
    0x2b6: v2b6(0x40) = CONST 
    0x2b8: v2b8 = MLOAD v2b6(0x40)
    0x2ba: v2ba = ISZERO v96a6_0
    0x2bd: v2bd = MUL v294(0x8fc), v2ba
    0x2bf: v2bf(0x0) = CONST 
    0x2c7: v2c7 = CALL v2bd, v292, v96a6_0, v2b8, v2bf(0x0), v2b8, v2bf(0x0)
    0x2cd: v2cd = ISZERO v2c7
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2dd) = CONST 
    0x2d3: JUMPI v2d0(0x2dd), v2cf

    Begin block 0x2d4
    prev=[0x2b5], succ=[]
    =================================
    0x2d4: v2d4 = RETURNDATASIZE 
    0x2d5: v2d5(0x0) = CONST 
    0x2d8: RETURNDATACOPY v2d5(0x0), v2d5(0x0), v2d4
    0x2d9: v2d9 = RETURNDATASIZE 
    0x2da: v2da(0x0) = CONST 
    0x2dc: REVERT v2da(0x0), v2d9

    Begin block 0x2dd
    prev=[0x2b5], succ=[0x96c6]
    =================================
    0x2df: v2df(0x40) = CONST 
    0x2e2: v2e2 = MLOAD v2df(0x40)
    0x2e3: v2e3 = CALLER 
    0x2e5: MSTORE v2e2, v2e3
    0x2e6: v2e6 = CALLVALUE 
    0x2e7: v2e7(0x20) = CONST 
    0x2ea: v2ea = ADD v2e2, v2e7(0x20)
    0x2eb: MSTORE v2ea, v2e6
    0x2ed: v2ed = MLOAD v2df(0x40)
    0x2ee: v2ee(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x313: v313 = SUB v2e2, v2ed
    0x316: v316 = ADD v2df(0x40), v313
    0x318: LOG1 v2ed, v316, v2ee(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x319: v319(0x96c6) = CONST 
    0x31c: JUMP v319(0x96c6)

    Begin block 0x96c6
    prev=[0x2dd], succ=[]
    =================================
    0x96c7: RETURNPRIVATE v1c5arg0

    Begin block 0x31d
    prev=[0x1c5], succ=[0x96e7]
    =================================
    0x31e: v31e(0x96e7) = CONST 
    0x321: v321(0x4bb) = CONST 
    0x324: CALLPRIVATE v321(0x4bb), v31e(0x96e7)

    Begin block 0x96e7
    prev=[0x31d], succ=[]
    =================================
    0x96e8: RETURNPRIVATE v1c5arg0

}

function 0x327(v327arg0) private {
    Begin block 0x327
    prev=[], succ=[0x337]
    =================================
    0x328: v328(0x0) = CONST 
    0x32b: v32b(0x0) = CONST 
    0x32e: v32e(0x0) = CONST 
    0x330: v330(0x337) = CONST 
    0x333: v333(0x3cd) = CONST 
    0x336: v336_0 = CALLPRIVATE v333(0x3cd), v330(0x337)

    Begin block 0x337
    prev=[0x327], succ=[0x9708]
    =================================
    0x338: v338 = CALLER 
    0x339: v339(0x0) = CONST 
    0x33d: MSTORE v339(0x0), v338
    0x33e: v33e(0x20) = CONST 
    0x342: MSTORE v33e(0x20), v339(0x0)
    0x343: v343(0x40) = CONST 
    0x346: v346 = SHA3 v339(0x0), v343(0x40)
    0x347: v347 = SLOAD v346
    0x34b: v34b(0x363) = CONST 
    0x34f: v34f(0x186a0) = CONST 
    0x354: v354(0x9708) = CONST 
    0x359: v359(0xffffffff) = CONST 
    0x35e: v35e(0x6b9) = CONST 
    0x361: v361(0x6b9) = AND v35e(0x6b9), v359(0xffffffff)
    0x362: v362_0 = CALLPRIVATE v361(0x6b9), v336_0, v347, v354(0x9708)

    Begin block 0x9708
    prev=[0x337], succ=[0x363]
    =================================
    0x970a: v970a(0xffffffff) = CONST 
    0x970f: v970f(0x6e4) = CONST 
    0x9712: v9712(0x6e4) = AND v970f(0x6e4), v970a(0xffffffff)
    0x9713: v9713_0 = CALLPRIVATE v9712(0x6e4), v34f(0x186a0), v362_0, v34b(0x363)

    Begin block 0x363
    prev=[0x9708], succ=[0x6fb]
    =================================
    0x364: v364(0x3) = CONST 
    0x366: v366 = SLOAD v364(0x3)
    0x367: v367 = CALLER 
    0x368: v368(0x0) = CONST 
    0x36c: MSTORE v368(0x0), v367
    0x36d: v36d(0x1) = CONST 
    0x36f: v36f(0x20) = CONST 
    0x371: MSTORE v36f(0x20), v36d(0x1)
    0x372: v372(0x40) = CONST 
    0x375: v375 = SHA3 v368(0x0), v372(0x40)
    0x376: v376 = SLOAD v375
    0x37a: v37a(0x38e) = CONST 
    0x37e: v37e(0x9733) = CONST 
    0x382: v382 = TIMESTAMP 
    0x384: v384(0xffffffff) = CONST 
    0x389: v389(0x6fb) = CONST 
    0x38c: v38c(0x6fb) = AND v389(0x6fb), v384(0xffffffff)
    0x38d: JUMP v38c(0x6fb)

    Begin block 0x6fb
    prev=[0x363], succ=[0x706, 0x707]
    =================================
    0x6fc: v6fc(0x0) = CONST 
    0x700: v700 = GT v376, v382
    0x701: v701 = ISZERO v700
    0x702: v702(0x707) = CONST 
    0x705: JUMPI v702(0x707), v701

    Begin block 0x706
    prev=[0x6fb], succ=[]
    =================================
    0x706: THROW 

    Begin block 0x707
    prev=[0x6fb], succ=[0x9733]
    =================================
    0x70a: v70a = SUB v382, v376
    0x70c: JUMP v37e(0x9733)

    Begin block 0x9733
    prev=[0x707], succ=[0x38e]
    =================================
    0x9735: v9735(0xffffffff) = CONST 
    0x973a: v973a(0x6e4) = CONST 
    0x973d: v973d(0x6e4) = AND v973a(0x6e4), v9735(0xffffffff)
    0x973e: v973e_0 = CALLPRIVATE v973d(0x6e4), v366, v70a, v37a(0x38e)

    Begin block 0x38e
    prev=[0x9733], succ=[0x3a0]
    =================================
    0x391: v391(0x3a0) = CONST 
    0x396: v396(0xffffffff) = CONST 
    0x39b: v39b(0x6b9) = CONST 
    0x39e: v39e(0x6b9) = AND v39b(0x6b9), v396(0xffffffff)
    0x39f: v39f_0 = CALLPRIVATE v39e(0x6b9), v973e_0, v9713_0, v391(0x3a0)

    Begin block 0x3a0
    prev=[0x38e], succ=[]
    =================================
    0x3a8: RETURNPRIVATE v327arg0, v39f_0

}

function 0x3cd(v3cdarg0) private {
    Begin block 0x3cd
    prev=[], succ=[0x3e3, 0x3eb]
    =================================
    0x3ce: v3ce(0x0) = CONST 
    0x3d0: v3d0 = ADDRESS 
    0x3d1: v3d1 = BALANCE v3d0
    0x3d2: v3d2(0x3635c9adc5dea00000) = CONST 
    0x3dd: v3dd = LT v3d1, v3d2(0x3635c9adc5dea00000)
    0x3de: v3de = ISZERO v3dd
    0x3df: v3df(0x3eb) = CONST 
    0x3e2: JUMPI v3df(0x3eb), v3de

    Begin block 0x3e3
    prev=[0x3cd], succ=[0x975e]
    =================================
    0x3e3: v3e3(0xfa) = CONST 
    0x3e7: v3e7(0x975e) = CONST 
    0x3ea: JUMP v3e7(0x975e)

    Begin block 0x975e
    prev=[0x3e3], succ=[]
    =================================
    0x9761: RETURNPRIVATE v3cdarg0, v3e3(0xfa)

    Begin block 0x3eb
    prev=[0x3cd], succ=[0x3ff, 0x40c]
    =================================
    0x3ec: v3ec(0x3635c9adc5dea00000) = CONST 
    0x3f7: v3f7 = LT v3d1, v3ec(0x3635c9adc5dea00000)
    0x3f8: v3f8 = ISZERO v3f7
    0x3fa: v3fa = ISZERO v3f8
    0x3fb: v3fb(0x40c) = CONST 
    0x3fe: JUMPI v3fb(0x40c), v3fa

    Begin block 0x3ff
    prev=[0x3eb], succ=[0x40c]
    =================================
    0x400: v400(0x878678326eac900000) = CONST 
    0x40b: v40b = LT v3d1, v400(0x878678326eac900000)
    0x2272: v2272(0x40c) = CONST 
    0x2292: JUMP v2272(0x40c)

    Begin block 0x40c
    prev=[0x3eb, 0x3ff], succ=[0x412, 0x41b]
    =================================
    0x40c_0x0: v40c_0 = PHI v3f8, v40b
    0x40d: v40d = ISZERO v40c_0
    0x40e: v40e(0x41b) = CONST 
    0x411: JUMPI v40e(0x41b), v40d

    Begin block 0x412
    prev=[0x40c], succ=[0x9781]
    =================================
    0x412: v412(0x12c) = CONST 
    0x417: v417(0x9781) = CONST 
    0x41a: JUMP v417(0x9781)

    Begin block 0x9781
    prev=[0x412], succ=[]
    =================================
    0x9784: RETURNPRIVATE v3cdarg0, v412(0x12c)

    Begin block 0x41b
    prev=[0x40c], succ=[0x42f, 0x43d]
    =================================
    0x41c: v41c(0x878678326eac900000) = CONST 
    0x427: v427 = LT v3d1, v41c(0x878678326eac900000)
    0x428: v428 = ISZERO v427
    0x42a: v42a = ISZERO v428
    0x42b: v42b(0x43d) = CONST 
    0x42e: JUMPI v42b(0x43d), v42a

    Begin block 0x42f
    prev=[0x41b], succ=[0x43d]
    =================================
    0x430: v430(0x10f0cf064dd59200000) = CONST 
    0x43c: v43c = LT v3d1, v430(0x10f0cf064dd59200000)
    0x2c72: v2c72(0x43d) = CONST 
    0x2c92: JUMP v2c72(0x43d)

    Begin block 0x43d
    prev=[0x41b, 0x42f], succ=[0x443, 0x44c]
    =================================
    0x43d_0x0: v43d_0 = PHI v428, v43c
    0x43e: v43e = ISZERO v43d_0
    0x43f: v43f(0x44c) = CONST 
    0x442: JUMPI v43f(0x44c), v43e

    Begin block 0x443
    prev=[0x43d], succ=[0x97a4]
    =================================
    0x443: v443(0x15e) = CONST 
    0x448: v448(0x97a4) = CONST 
    0x44b: JUMP v448(0x97a4)

    Begin block 0x97a4
    prev=[0x443], succ=[]
    =================================
    0x97a7: RETURNPRIVATE v3cdarg0, v443(0x15e)

    Begin block 0x44c
    prev=[0x43d], succ=[0x45e, 0x97c7]
    =================================
    0x44d: v44d(0x10f0cf064dd59200000) = CONST 
    0x459: v459 = LT v3d1, v44d(0x10f0cf064dd59200000)
    0x45a: v45a(0x97c7) = CONST 
    0x45d: JUMPI v45a(0x97c7), v459

    Begin block 0x45e
    prev=[0x44c], succ=[0x11036]
    =================================
    0x45e: v45e(0x177) = CONST 
    0x3672: v3672(0x11036) = CONST 
    0x3692: JUMP v3672(0x11036)

    Begin block 0x11036
    prev=[0x45e], succ=[]
    =================================
    0x11039: RETURNPRIVATE v3cdarg0, v45e(0x177)

    Begin block 0x97c7
    prev=[0x44c], succ=[]
    =================================
    0x97ca: RETURNPRIVATE v3cdarg0, v3ce(0x0)

}

function 0x4a1(v4a1arg0, v4a1arg1, v4a1arg2) private {
    Begin block 0x4a1
    prev=[], succ=[0x4af, 0x97ea]
    =================================
    0x4a2: v4a2(0x0) = CONST 
    0x4a6: v4a6 = ADD v4a1arg0, v4a1arg1
    0x4a9: v4a9 = LT v4a6, v4a1arg1
    0x4aa: v4aa = ISZERO v4a9
    0x4ab: v4ab(0x97ea) = CONST 
    0x4ae: JUMPI v4ab(0x97ea), v4aa

    Begin block 0x4af
    prev=[0x4a1], succ=[]
    =================================
    0x4af: THROW 

    Begin block 0x97ea
    prev=[0x4a1], succ=[0x110c7]
    =================================
    0xd3ac: vd3ac(0x110c7) = CONST 
    0xd3cc: JUMP vd3ac(0x110c7)

    Begin block 0x110c7
    prev=[0x97ea], succ=[]
    =================================
    0x110cd: RETURNPRIVATE v4a1arg2, v4a6

}

function 0x4bb(v4bbarg0) private {
    Begin block 0x4bb
    prev=[], succ=[0x4d2, 0x538]
    =================================
    0x4bc: v4bc = CALLER 
    0x4bd: v4bd(0x0) = CONST 
    0x4c1: MSTORE v4bd(0x0), v4bc
    0x4c2: v4c2(0x20) = CONST 
    0x4c6: MSTORE v4c2(0x20), v4bd(0x0)
    0x4c7: v4c7(0x40) = CONST 
    0x4ca: v4ca = SHA3 v4bd(0x0), v4c7(0x40)
    0x4cb: v4cb = SLOAD v4ca
    0x4cd: v4cd = LT v4bd(0x0), v4cb
    0x4ce: v4ce(0x538) = CONST 
    0x4d1: JUMPI v4ce(0x538), v4cd

    Begin block 0x4d2
    prev=[0x4bb], succ=[]
    =================================
    0x4d2: v4d2(0x40) = CONST 
    0x4d5: v4d5 = MLOAD v4d2(0x40)
    0x4d6: v4d6(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4f8: MSTORE v4d5, v4d6(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x4f9: v4f9(0x20) = CONST 
    0x4fb: v4fb(0x4) = CONST 
    0x4fe: v4fe = ADD v4d5, v4fb(0x4)
    0x4ff: MSTORE v4fe, v4f9(0x20)
    0x500: v500(0x11) = CONST 
    0x502: v502(0x24) = CONST 
    0x505: v505 = ADD v4d5, v502(0x24)
    0x506: MSTORE v505, v500(0x11)
    0x507: v507(0x41646472657373206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x528: v528(0x44) = CONST 
    0x52b: v52b = ADD v4d5, v528(0x44)
    0x52c: MSTORE v52b, v507(0x41646472657373206e6f7420666f756e64000000000000000000000000000000)
    0x52e: v52e = MLOAD v4d2(0x40)
    0x532: v532 = SUB v4d5, v52e
    0x533: v533(0x64) = CONST 
    0x535: v535 = ADD v533(0x64), v532
    0x537: REVERT v52e, v535

    Begin block 0x538
    prev=[0x4bb], succ=[0x55a]
    =================================
    0x539: v539(0x3) = CONST 
    0x53b: v53b = SLOAD v539(0x3)
    0x53c: v53c = CALLER 
    0x53d: v53d(0x0) = CONST 
    0x541: MSTORE v53d(0x0), v53c
    0x542: v542(0x1) = CONST 
    0x544: v544(0x20) = CONST 
    0x546: MSTORE v544(0x20), v542(0x1)
    0x547: v547(0x40) = CONST 
    0x54a: v54a = SHA3 v53d(0x0), v547(0x40)
    0x54b: v54b = SLOAD v54a
    0x54c: v54c(0x55a) = CONST 
    0x550: v550(0xffffffff) = CONST 
    0x555: v555(0x4a1) = CONST 
    0x558: v558(0x4a1) = AND v555(0x4a1), v550(0xffffffff)
    0x559: v559_0 = CALLPRIVATE v558(0x4a1), v53b, v54b, v54c(0x55a)

    Begin block 0x55a
    prev=[0x538], succ=[0x562, 0x5c8]
    =================================
    0x55b: v55b = TIMESTAMP 
    0x55c: v55c = LT v55b, v559_0
    0x55d: v55d = ISZERO v55c
    0x55e: v55e(0x5c8) = CONST 
    0x561: JUMPI v55e(0x5c8), v55d

    Begin block 0x562
    prev=[0x55a], succ=[]
    =================================
    0x562: v562(0x40) = CONST 
    0x565: v565 = MLOAD v562(0x40)
    0x566: v566(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x588: MSTORE v565, v566(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x589: v589(0x20) = CONST 
    0x58b: v58b(0x4) = CONST 
    0x58e: v58e = ADD v565, v58b(0x4)
    0x58f: MSTORE v58e, v589(0x20)
    0x590: v590(0x17) = CONST 
    0x592: v592(0x24) = CONST 
    0x595: v595 = ADD v565, v592(0x24)
    0x596: MSTORE v595, v590(0x17)
    0x597: v597(0x546f6f2066617374207061796f75742072657175657374000000000000000000) = CONST 
    0x5b8: v5b8(0x44) = CONST 
    0x5bb: v5bb = ADD v565, v5b8(0x44)
    0x5bc: MSTORE v5bb, v597(0x546f6f2066617374207061796f75742072657175657374000000000000000000)
    0x5be: v5be = MLOAD v562(0x40)
    0x5c2: v5c2 = SUB v565, v5be
    0x5c3: v5c3(0x64) = CONST 
    0x5c5: v5c5 = ADD v5c3(0x64), v5c2
    0x5c7: REVERT v5be, v5c5

    Begin block 0x5c8
    prev=[0x55a], succ=[0x5f2]
    =================================
    0x5c9: v5c9 = CALLER 
    0x5ca: v5ca(0x0) = CONST 
    0x5ce: MSTORE v5ca(0x0), v5c9
    0x5cf: v5cf(0x2) = CONST 
    0x5d1: v5d1(0x20) = CONST 
    0x5d5: MSTORE v5d1(0x20), v5cf(0x2)
    0x5d6: v5d6(0x40) = CONST 
    0x5da: v5da = SHA3 v5ca(0x0), v5d6(0x40)
    0x5db: v5db = SLOAD v5da
    0x5df: MSTORE v5d1(0x20), v5ca(0x0)
    0x5e2: v5e2 = SHA3 v5ca(0x0), v5d6(0x40)
    0x5e3: v5e3 = SLOAD v5e2
    0x5e4: v5e4(0x5f2) = CONST 
    0x5e8: v5e8(0xffffffff) = CONST 
    0x5ed: v5ed(0x6b9) = CONST 
    0x5f0: v5f0(0x6b9) = AND v5ed(0x6b9), v5e8(0xffffffff)
    0x5f1: v5f1_0 = CALLPRIVATE v5f0(0x6b9), v5cf(0x2), v5e3, v5e4(0x5f2)

    Begin block 0x5f2
    prev=[0x5c8], succ=[0x5f8, 0x621]
    =================================
    0x5f3: v5f3 = GT v5f1_0, v5db
    0x5f4: v5f4(0x621) = CONST 
    0x5f7: JUMPI v5f4(0x621), v5f3

    Begin block 0x5f8
    prev=[0x5f2], succ=[0xd3ec]
    =================================
    0x5f8: v5f8 = CALLER 
    0x5f9: v5f9(0x0) = CONST 
    0x5fd: MSTORE v5f9(0x0), v5f8
    0x5fe: v5fe(0x20) = CONST 
    0x602: MSTORE v5fe(0x20), v5f9(0x0)
    0x603: v603(0x40) = CONST 
    0x607: v607 = SHA3 v5f9(0x0), v603(0x40)
    0x60a: SSTORE v607, v5f9(0x0)
    0x60b: v60b(0x1) = CONST 
    0x60e: MSTORE v5fe(0x20), v60b(0x1)
    0x611: v611 = SHA3 v5f9(0x0), v603(0x40)
    0x614: SSTORE v611, v5f9(0x0)
    0x615: v615(0x2) = CONST 
    0x619: MSTORE v5fe(0x20), v615(0x2)
    0x61b: v61b = SHA3 v5f9(0x0), v603(0x40)
    0x61c: SSTORE v61b, v5f9(0x0)
    0x61d: v61d(0xd3ec) = CONST 
    0x620: JUMP v61d(0xd3ec)

    Begin block 0xd3ec
    prev=[0x5f8], succ=[]
    =================================
    0xd3ee: RETURNPRIVATE v4bbarg0

    Begin block 0x621
    prev=[0x5f2], succ=[0x629]
    =================================
    0x622: v622(0x629) = CONST 
    0x625: v625(0x327) = CONST 
    0x628: v628_0 = CALLPRIVATE v625(0x327), v622(0x629)

    Begin block 0x629
    prev=[0x621], succ=[0x670, 0x679]
    =================================
    0x62a: v62a = CALLER 
    0x62b: v62b(0x0) = CONST 
    0x62f: MSTORE v62b(0x0), v62a
    0x630: v630(0x1) = CONST 
    0x632: v632(0x20) = CONST 
    0x636: MSTORE v632(0x20), v630(0x1)
    0x637: v637(0x40) = CONST 
    0x63b: v63b = SHA3 v62b(0x0), v637(0x40)
    0x63c: v63c = TIMESTAMP 
    0x63e: SSTORE v63b, v63c
    0x63f: v63f(0x2) = CONST 
    0x643: MSTORE v632(0x20), v63f(0x2)
    0x646: v646 = SHA3 v62b(0x0), v637(0x40)
    0x648: v648 = SLOAD v646
    0x64a: v64a = ADD v628_0, v648
    0x64c: SSTORE v646, v64a
    0x64d: v64d = MLOAD v637(0x40)
    0x654: v654 = ISZERO v628_0
    0x655: v655(0x8fc) = CONST 
    0x658: v658 = MUL v655(0x8fc), v654
    0x663: v663 = CALL v658, v62a, v628_0, v64d, v62b(0x0), v64d, v62b(0x0)
    0x669: v669 = ISZERO v663
    0x66b: v66b = ISZERO v669
    0x66c: v66c(0x679) = CONST 
    0x66f: JUMPI v66c(0x679), v66b

    Begin block 0x670
    prev=[0x629], succ=[]
    =================================
    0x670: v670 = RETURNDATASIZE 
    0x671: v671(0x0) = CONST 
    0x674: RETURNDATACOPY v671(0x0), v671(0x0), v670
    0x675: v675 = RETURNDATASIZE 
    0x676: v676(0x0) = CONST 
    0x678: REVERT v676(0x0), v675

    Begin block 0x679
    prev=[0x629], succ=[0x1107f]
    =================================
    0x67b: v67b(0x40) = CONST 
    0x67e: v67e = MLOAD v67b(0x40)
    0x67f: v67f = CALLER 
    0x681: MSTORE v67e, v67f
    0x682: v682(0x20) = CONST 
    0x685: v685 = ADD v67e, v682(0x20)
    0x688: MSTORE v685, v628_0
    0x68a: v68a = MLOAD v67b(0x40)
    0x68b: v68b(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x6b0: v6b0 = SUB v67e, v68a
    0x6b3: v6b3 = ADD v67b(0x40), v6b0
    0x6b5: LOG1 v68a, v6b3, v68b(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x4a72: v4a72(0x1107f) = CONST 
    0x4a92: JUMP v4a72(0x1107f)

    Begin block 0x1107f
    prev=[0x679], succ=[]
    =================================
    0x11081: RETURNPRIVATE v4bbarg0

}

function 0x6b9(v6b9arg0, v6b9arg1, v6b9arg2) private {
    Begin block 0x6b9
    prev=[], succ=[0x6c4, 0x6cc]
    =================================
    0x6ba: v6ba(0x0) = CONST 
    0x6be: v6be = ISZERO v6b9arg1
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0(0x6cc) = CONST 
    0x6c3: JUMPI v6c0(0x6cc), v6bf

    Begin block 0x6c4
    prev=[0x6b9], succ=[0xd40e]
    =================================
    0x6c4: v6c4(0x0) = CONST 
    0x6c8: v6c8(0xd40e) = CONST 
    0x6cb: JUMP v6c8(0xd40e)

    Begin block 0xd40e
    prev=[0x6c4], succ=[]
    =================================
    0xd414: RETURNPRIVATE v6b9arg2, v6c4(0x0)

    Begin block 0x6cc
    prev=[0x6b9], succ=[0x6db, 0x6dc]
    =================================
    0x6d0: v6d0 = MUL v6b9arg0, v6b9arg1
    0x6d5: v6d5 = ISZERO v6b9arg1
    0x6d6: v6d6 = ISZERO v6d5
    0x6d7: v6d7(0x6dc) = CONST 
    0x6da: JUMPI v6d7(0x6dc), v6d6

    Begin block 0x6db
    prev=[0x6cc], succ=[]
    =================================
    0x6db: THROW 

    Begin block 0x6dc
    prev=[0x6cc], succ=[0x6e3, 0xd434]
    =================================
    0x6dd: v6dd = DIV v6d0, v6b9arg1
    0x6de: v6de = EQ v6dd, v6b9arg0
    0x6df: v6df(0xd434) = CONST 
    0x6e2: JUMPI v6df(0xd434), v6de

    Begin block 0x6e3
    prev=[0x6dc], succ=[]
    =================================
    0x6e3: THROW 

    Begin block 0xd434
    prev=[0x6dc], succ=[0x110a1]
    =================================
    0x10ff6: v10ff6(0x110a1) = CONST 
    0x11016: JUMP v10ff6(0x110a1)

    Begin block 0x110a1
    prev=[0xd434], succ=[]
    =================================
    0x110a7: RETURNPRIVATE v6b9arg2, v6d0

}

function 0x6e4(v6e4arg0, v6e4arg1, v6e4arg2) private {
    Begin block 0x6e4
    prev=[], succ=[0x6f1, 0x6f2]
    =================================
    0x6e5: v6e5(0x0) = CONST 
    0x6eb: v6eb = ISZERO v6e4arg0
    0x6ec: v6ec = ISZERO v6eb
    0x6ed: v6ed(0x6f2) = CONST 
    0x6f0: JUMPI v6ed(0x6f2), v6ec

    Begin block 0x6f1
    prev=[0x6e4], succ=[]
    =================================
    0x6f1: THROW 

    Begin block 0x6f2
    prev=[0x6e4], succ=[]
    =================================
    0x6f3: v6f3 = DIV v6e4arg1, v6e4arg0
    0x6fa: RETURNPRIVATE v6e4arg2, v6f3

}

function fallback()() public {
    Begin block 0x8d
    prev=[], succ=[0x95]
    =================================
    0x8e: v8e(0x95) = CONST 
    0x91: v91(0x1c5) = CONST 
    0x94: CALLPRIVATE v91(0x1c5), v8e(0x95)

    Begin block 0x95
    prev=[0x8d], succ=[]
    =================================
    0x96: STOP 

}

function payoutAmount()() public {
    Begin block 0x97
    prev=[], succ=[0x9f, 0xa3]
    =================================
    0x98: v98 = CALLVALUE 
    0x9a: v9a = ISZERO v98
    0x9b: v9b(0xa3) = CONST 
    0x9e: JUMPI v9b(0xa3), v9a

    Begin block 0x9f
    prev=[0x97], succ=[]
    =================================
    0x9f: v9f(0x0) = CONST 
    0xa2: REVERT v9f(0x0), v9f(0x0)

    Begin block 0xa3
    prev=[0x97], succ=[0x9544]
    =================================
    0xa5: va5(0x9544) = CONST 
    0xa8: va8(0x327) = CONST 
    0xab: vab_0 = CALLPRIVATE va8(0x327), va5(0x9544)

    Begin block 0x9544
    prev=[0xa3], succ=[]
    =================================
    0x9545: v9545(0x40) = CONST 
    0x9548: v9548 = MLOAD v9545(0x40)
    0x954b: MSTORE v9548, vab_0
    0x954c: v954c = MLOAD v9545(0x40)
    0x9550: v9550 = SUB v9548, v954c
    0x9551: v9551(0x20) = CONST 
    0x9553: v9553 = ADD v9551(0x20), v9550
    0x9555: RETURN v954c, v9553

}

function percentWithdraw(address)() public {
    Begin block 0xbe
    prev=[], succ=[0xc6, 0xca]
    =================================
    0xbf: vbf = CALLVALUE 
    0xc1: vc1 = ISZERO vbf
    0xc2: vc2(0xca) = CONST 
    0xc5: JUMPI vc2(0xca), vc1

    Begin block 0xc6
    prev=[0xbe], succ=[]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: REVERT vc6(0x0), vc6(0x0)

    Begin block 0xca
    prev=[0xbe], succ=[0x3a9]
    =================================
    0xcc: vcc(0x9575) = CONST 
    0xcf: vcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4: ve4(0x4) = CONST 
    0xe6: ve6 = CALLDATALOAD ve4(0x4)
    0xe7: ve7 = AND ve6, vcf(0xffffffffffffffffffffffffffffffffffffffff)
    0xe8: ve8(0x3a9) = CONST 
    0xeb: JUMP ve8(0x3a9)

    Begin block 0x3a9
    prev=[0xca], succ=[0x9575]
    =================================
    0x3aa: v3aa(0x2) = CONST 
    0x3ac: v3ac(0x20) = CONST 
    0x3ae: MSTORE v3ac(0x20), v3aa(0x2)
    0x3af: v3af(0x0) = CONST 
    0x3b3: MSTORE v3af(0x0), ve7
    0x3b4: v3b4(0x40) = CONST 
    0x3b7: v3b7 = SHA3 v3af(0x0), v3b4(0x40)
    0x3b8: v3b8 = SLOAD v3b7
    0x3ba: JUMP vcc(0x9575)

    Begin block 0x9575
    prev=[0x3a9], succ=[]
    =================================
    0x9576: v9576(0x40) = CONST 
    0x9579: v9579 = MLOAD v9576(0x40)
    0x957c: MSTORE v9579, v3b8
    0x957d: v957d = MLOAD v9576(0x40)
    0x9581: v9581 = SUB v9579, v957d
    0x9582: v9582(0x20) = CONST 
    0x9584: v9584 = ADD v9582(0x20), v9581
    0x9586: RETURN v957d, v9584

}

function time(address)() public {
    Begin block 0xec
    prev=[], succ=[0xf4, 0xf8]
    =================================
    0xed: ved = CALLVALUE 
    0xef: vef = ISZERO ved
    0xf0: vf0(0xf8) = CONST 
    0xf3: JUMPI vf0(0xf8), vef

    Begin block 0xf4
    prev=[0xec], succ=[]
    =================================
    0xf4: vf4(0x0) = CONST 
    0xf7: REVERT vf4(0x0), vf4(0x0)

    Begin block 0xf8
    prev=[0xec], succ=[0x3bb]
    =================================
    0xfa: vfa(0x95a6) = CONST 
    0xfd: vfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112: v112(0x4) = CONST 
    0x114: v114 = CALLDATALOAD v112(0x4)
    0x115: v115 = AND v114, vfd(0xffffffffffffffffffffffffffffffffffffffff)
    0x116: v116(0x3bb) = CONST 
    0x119: JUMP v116(0x3bb)

    Begin block 0x3bb
    prev=[0xf8], succ=[0x95a6]
    =================================
    0x3bc: v3bc(0x1) = CONST 
    0x3be: v3be(0x20) = CONST 
    0x3c0: MSTORE v3be(0x20), v3bc(0x1)
    0x3c1: v3c1(0x0) = CONST 
    0x3c5: MSTORE v3c1(0x0), v115
    0x3c6: v3c6(0x40) = CONST 
    0x3c9: v3c9 = SHA3 v3c1(0x0), v3c6(0x40)
    0x3ca: v3ca = SLOAD v3c9
    0x3cc: JUMP vfa(0x95a6)

    Begin block 0x95a6
    prev=[0x3bb], succ=[]
    =================================
    0x95a7: v95a7(0x40) = CONST 
    0x95aa: v95aa = MLOAD v95a7(0x40)
    0x95ad: MSTORE v95aa, v3ca
    0x95ae: v95ae = MLOAD v95a7(0x40)
    0x95b2: v95b2 = SUB v95aa, v95ae
    0x95b3: v95b3(0x20) = CONST 
    0x95b5: v95b5 = ADD v95b3(0x20), v95b2
    0x95b7: RETURN v95ae, v95b5

}

