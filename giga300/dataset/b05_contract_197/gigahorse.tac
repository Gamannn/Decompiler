// ---- Gigahorse recovered facts ----
// Contract: b05_contract_197
// Public functions (14):
//   affiliateCommision(address)  [0x5c5f0265]
//   divestETH()  [0x1054d657]
//   fallback()  [0x00000000]
//   getAffiliateCommision()  [0x43c6e10d]
//   getBalance()  [0x12065fe0]
//   getInvested()  [0xbefc3e2b]
//   getProfit(address)  [0xc600e1dc]
//   getProfitFromSender()  [0x5f3619b1]
//   investETH(address)  [0x7a99ba4f]
//   investedETH(address)  [0xd86479df]
//   lastInvest(address)  [0x7be00510]
//   reinvestProfit()  [0xe3b61135]
//   withdraw()  [0x3ccfd60b]
//   withdrawAffiliateCommision()  [0xf09dd7c6]
// Storage (5 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
// Access-guarded functions (2):
//   investETH(address) guarded by 0x0
//   investETH(address) guarded by 0x1
//   reinvestProfit() guarded by 0x0
//   reinvestProfit() guarded by 0x1
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x16dde]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xe1de: ve1de(0x16dde) = CONST 
    0xe1fe: JUMPI ve1de(0x16dde), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x177de]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x1054d657) = CONST 
    0x3b: v3b = EQ v34, v35(0x1054d657)
    0xebde: vebde(0x177de) = CONST 
    0xebfe: JUMPI vebde(0x177de), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x181de]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0xf5de: vf5de(0x181de) = CONST 
    0xf5fe: JUMPI vf5de(0x181de), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x18bde]
    =================================
    0x4c: v4c(0x3ccfd60b) = CONST 
    0x51: v51 = EQ v4c(0x3ccfd60b), v34
    0xffde: vffde(0x18bde) = CONST 
    0xfffe: JUMPI vffde(0x18bde), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x195de]
    =================================
    0x57: v57(0x43c6e10d) = CONST 
    0x5c: v5c = EQ v57(0x43c6e10d), v34
    0x109de: v109de(0x195de) = CONST 
    0x109fe: JUMPI v109de(0x195de), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x19fde]
    =================================
    0x62: v62(0x5c5f0265) = CONST 
    0x67: v67 = EQ v62(0x5c5f0265), v34
    0x113de: v113de(0x19fde) = CONST 
    0x113fe: JUMPI v113de(0x19fde), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1a9de]
    =================================
    0x6d: v6d(0x5f3619b1) = CONST 
    0x72: v72 = EQ v6d(0x5f3619b1), v34
    0x11dde: v11dde(0x1a9de) = CONST 
    0x11dfe: JUMPI v11dde(0x1a9de), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1b3de]
    =================================
    0x78: v78(0x7a99ba4f) = CONST 
    0x7d: v7d = EQ v78(0x7a99ba4f), v34
    0x127de: v127de(0x1b3de) = CONST 
    0x127fe: JUMPI v127de(0x1b3de), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1bdde]
    =================================
    0x83: v83(0x7be00510) = CONST 
    0x88: v88 = EQ v83(0x7be00510), v34
    0x131de: v131de(0x1bdde) = CONST 
    0x131fe: JUMPI v131de(0x1bdde), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1c7de]
    =================================
    0x8e: v8e(0xbefc3e2b) = CONST 
    0x93: v93 = EQ v8e(0xbefc3e2b), v34
    0x13bde: v13bde(0x1c7de) = CONST 
    0x13bfe: JUMPI v13bde(0x1c7de), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1d1de]
    =================================
    0x99: v99(0xc600e1dc) = CONST 
    0x9e: v9e = EQ v99(0xc600e1dc), v34
    0x145de: v145de(0x1d1de) = CONST 
    0x145fe: JUMPI v145de(0x1d1de), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x1dbde]
    =================================
    0xa4: va4(0xd86479df) = CONST 
    0xa9: va9 = EQ va4(0xd86479df), v34
    0x14fde: v14fde(0x1dbde) = CONST 
    0x14ffe: JUMPI v14fde(0x1dbde), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x1e5de]
    =================================
    0xaf: vaf(0xe3b61135) = CONST 
    0xb4: vb4 = EQ vaf(0xe3b61135), v34
    0x159de: v159de(0x1e5de) = CONST 
    0x159fe: JUMPI v159de(0x1e5de), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0x16dde, 0x1efde]
    =================================
    0xba: vba(0xf09dd7c6) = CONST 
    0xbf: vbf = EQ vba(0xf09dd7c6), v34
    0x163de: v163de(0x1efde) = CONST 
    0x163fe: JUMPI v163de(0x1efde), vbf

    Begin block 0x16dde
    prev=[0x0, 0xb9], succ=[]
    =================================
    0x16dfe: v16dfe(0xc4) = CONST 
    0x16e1e: CALLPRIVATE v16dfe(0xc4)

    Begin block 0x1efde
    prev=[0xb9], succ=[]
    =================================
    0x1effe: v1effe(0x1f2) = CONST 
    0x1f01e: CALLPRIVATE v1effe(0x1f2)

    Begin block 0x1e5de
    prev=[0xae], succ=[]
    =================================
    0x1e5fe: v1e5fe(0x1df) = CONST 
    0x1e61e: CALLPRIVATE v1e5fe(0x1df)

    Begin block 0x1dbde
    prev=[0xa3], succ=[]
    =================================
    0x1dbfe: v1dbfe(0x1c0) = CONST 
    0x1dc1e: CALLPRIVATE v1dbfe(0x1c0)

    Begin block 0x1d1de
    prev=[0x98], succ=[]
    =================================
    0x1d1fe: v1d1fe(0x1a1) = CONST 
    0x1d21e: CALLPRIVATE v1d1fe(0x1a1)

    Begin block 0x1c7de
    prev=[0x8d], succ=[]
    =================================
    0x1c7fe: v1c7fe(0x18e) = CONST 
    0x1c81e: CALLPRIVATE v1c7fe(0x18e)

    Begin block 0x1bdde
    prev=[0x82], succ=[]
    =================================
    0x1bdfe: v1bdfe(0x16f) = CONST 
    0x1be1e: CALLPRIVATE v1bdfe(0x16f)

    Begin block 0x1b3de
    prev=[0x77], succ=[]
    =================================
    0x1b3fe: v1b3fe(0x15b) = CONST 
    0x1b41e: CALLPRIVATE v1b3fe(0x15b)

    Begin block 0x1a9de
    prev=[0x6c], succ=[]
    =================================
    0x1a9fe: v1a9fe(0x148) = CONST 
    0x1aa1e: CALLPRIVATE v1a9fe(0x148)

    Begin block 0x19fde
    prev=[0x61], succ=[]
    =================================
    0x19ffe: v19ffe(0x129) = CONST 
    0x1a01e: CALLPRIVATE v19ffe(0x129)

    Begin block 0x195de
    prev=[0x56], succ=[]
    =================================
    0x195fe: v195fe(0x116) = CONST 
    0x1961e: CALLPRIVATE v195fe(0x116)

    Begin block 0x18bde
    prev=[0x4b], succ=[]
    =================================
    0x18bfe: v18bfe(0x103) = CONST 
    0x18c1e: CALLPRIVATE v18bfe(0x103)

    Begin block 0x181de
    prev=[0x40], succ=[]
    =================================
    0x181fe: v181fe(0xde) = CONST 
    0x1821e: CALLPRIVATE v181fe(0xde)

    Begin block 0x177de
    prev=[0xd], succ=[]
    =================================
    0x177fe: v177fe(0xc9) = CONST 
    0x1781e: CALLPRIVATE v177fe(0xc9)

}

function withdraw()() public {
    Begin block 0x103
    prev=[], succ=[0x10a, 0x10e]
    =================================
    0x104: v104 = CALLVALUE 
    0x105: v105 = ISZERO v104
    0x106: v106(0x10e) = CONST 
    0x109: JUMPI v106(0x10e), v105

    Begin block 0x10a
    prev=[0x103], succ=[]
    =================================
    0x10a: v10a(0x0) = CONST 
    0x10d: REVERT v10a(0x0), v10a(0x0)

    Begin block 0x10e
    prev=[0x103], succ=[0x6e22]
    =================================
    0x10f: v10f(0x6e22) = CONST 
    0x112: v112(0x2c8) = CONST 
    0x115: CALLPRIVATE v112(0x2c8), v10f(0x6e22)

    Begin block 0x6e22
    prev=[0x10e], succ=[]
    =================================
    0x6e23: STOP 

}

function getAffiliateCommision()() public {
    Begin block 0x116
    prev=[], succ=[0x11d, 0x121]
    =================================
    0x117: v117 = CALLVALUE 
    0x118: v118 = ISZERO v117
    0x119: v119(0x121) = CONST 
    0x11c: JUMPI v119(0x121), v118

    Begin block 0x11d
    prev=[0x116], succ=[]
    =================================
    0x11d: v11d(0x0) = CONST 
    0x120: REVERT v11d(0x0), v11d(0x0)

    Begin block 0x121
    prev=[0x116], succ=[0x329]
    =================================
    0x122: v122(0x6e43) = CONST 
    0x125: v125(0x329) = CONST 
    0x128: JUMP v125(0x329)

    Begin block 0x329
    prev=[0x121], succ=[0x6e43]
    =================================
    0x32a: v32a(0x1) = CONST 
    0x32c: v32c(0xa0) = CONST 
    0x32e: v32e(0x2) = CONST 
    0x330: v330(0x10000000000000000000000000000000000000000) = EXP v32e(0x2), v32c(0xa0)
    0x331: v331(0xffffffffffffffffffffffffffffffffffffffff) = SUB v330(0x10000000000000000000000000000000000000000), v32a(0x1)
    0x332: v332 = CALLER 
    0x333: v333 = AND v332, v331(0xffffffffffffffffffffffffffffffffffffffff)
    0x334: v334(0x0) = CONST 
    0x338: MSTORE v334(0x0), v333
    0x339: v339(0x2) = CONST 
    0x33b: v33b(0x20) = CONST 
    0x33d: MSTORE v33b(0x20), v339(0x2)
    0x33e: v33e(0x40) = CONST 
    0x341: v341 = SHA3 v334(0x0), v33e(0x40)
    0x342: v342 = SLOAD v341
    0x344: JUMP v122(0x6e43)

    Begin block 0x6e43
    prev=[0x329], succ=[]
    =================================
    0x6e44: v6e44(0x40) = CONST 
    0x6e46: v6e46 = MLOAD v6e44(0x40)
    0x6e49: MSTORE v6e46, v342
    0x6e4a: v6e4a(0x20) = CONST 
    0x6e4c: v6e4c = ADD v6e4a(0x20), v6e46
    0x6e4d: v6e4d(0x40) = CONST 
    0x6e4f: v6e4f = MLOAD v6e4d(0x40)
    0x6e52: v6e52 = SUB v6e4c, v6e4f
    0x6e54: RETURN v6e4f, v6e52

}

function affiliateCommision(address)() public {
    Begin block 0x129
    prev=[], succ=[0x130, 0x134]
    =================================
    0x12a: v12a = CALLVALUE 
    0x12b: v12b = ISZERO v12a
    0x12c: v12c(0x134) = CONST 
    0x12f: JUMPI v12c(0x134), v12b

    Begin block 0x130
    prev=[0x129], succ=[]
    =================================
    0x130: v130(0x0) = CONST 
    0x133: REVERT v130(0x0), v130(0x0)

    Begin block 0x134
    prev=[0x129], succ=[0x345]
    =================================
    0x135: v135(0x6e74) = CONST 
    0x138: v138(0x1) = CONST 
    0x13a: v13a(0xa0) = CONST 
    0x13c: v13c(0x2) = CONST 
    0x13e: v13e(0x10000000000000000000000000000000000000000) = EXP v13c(0x2), v13a(0xa0)
    0x13f: v13f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13e(0x10000000000000000000000000000000000000000), v138(0x1)
    0x140: v140(0x4) = CONST 
    0x142: v142 = CALLDATALOAD v140(0x4)
    0x143: v143 = AND v142, v13f(0xffffffffffffffffffffffffffffffffffffffff)
    0x144: v144(0x345) = CONST 
    0x147: JUMP v144(0x345)

    Begin block 0x345
    prev=[0x134], succ=[0x6e74]
    =================================
    0x346: v346(0x2) = CONST 
    0x348: v348(0x20) = CONST 
    0x34a: MSTORE v348(0x20), v346(0x2)
    0x34b: v34b(0x0) = CONST 
    0x34f: MSTORE v34b(0x0), v143
    0x350: v350(0x40) = CONST 
    0x353: v353 = SHA3 v34b(0x0), v350(0x40)
    0x354: v354 = SLOAD v353
    0x356: JUMP v135(0x6e74)

    Begin block 0x6e74
    prev=[0x345], succ=[]
    =================================
    0x6e75: v6e75(0x40) = CONST 
    0x6e77: v6e77 = MLOAD v6e75(0x40)
    0x6e7a: MSTORE v6e77, v354
    0x6e7b: v6e7b(0x20) = CONST 
    0x6e7d: v6e7d = ADD v6e7b(0x20), v6e77
    0x6e7e: v6e7e(0x40) = CONST 
    0x6e80: v6e80 = MLOAD v6e7e(0x40)
    0x6e83: v6e83 = SUB v6e7d, v6e80
    0x6e85: RETURN v6e80, v6e83

}

function getProfitFromSender()() public {
    Begin block 0x148
    prev=[], succ=[0x14f, 0x153]
    =================================
    0x149: v149 = CALLVALUE 
    0x14a: v14a = ISZERO v149
    0x14b: v14b(0x153) = CONST 
    0x14e: JUMPI v14b(0x153), v14a

    Begin block 0x14f
    prev=[0x148], succ=[]
    =================================
    0x14f: v14f(0x0) = CONST 
    0x152: REVERT v14f(0x0), v14f(0x0)

    Begin block 0x153
    prev=[0x148], succ=[0x6ea5]
    =================================
    0x154: v154(0x6ea5) = CONST 
    0x157: v157(0x357) = CONST 
    0x15a: v15a_0 = CALLPRIVATE v157(0x357), v154(0x6ea5)

    Begin block 0x6ea5
    prev=[0x153], succ=[]
    =================================
    0x6ea6: v6ea6(0x40) = CONST 
    0x6ea8: v6ea8 = MLOAD v6ea6(0x40)
    0x6eab: MSTORE v6ea8, v15a_0
    0x6eac: v6eac(0x20) = CONST 
    0x6eae: v6eae = ADD v6eac(0x20), v6ea8
    0x6eaf: v6eaf(0x40) = CONST 
    0x6eb1: v6eb1 = MLOAD v6eaf(0x40)
    0x6eb4: v6eb4 = SUB v6eae, v6eb1
    0x6eb6: RETURN v6eb1, v6eb4

}

function investETH(address)() public {
    Begin block 0x15b
    prev=[], succ=[0x367]
    =================================
    0x15c: v15c(0x6ed6) = CONST 
    0x15f: v15f(0x1) = CONST 
    0x161: v161(0xa0) = CONST 
    0x163: v163(0x2) = CONST 
    0x165: v165(0x10000000000000000000000000000000000000000) = EXP v163(0x2), v161(0xa0)
    0x166: v166(0xffffffffffffffffffffffffffffffffffffffff) = SUB v165(0x10000000000000000000000000000000000000000), v15f(0x1)
    0x167: v167(0x4) = CONST 
    0x169: v169 = CALLDATALOAD v167(0x4)
    0x16a: v16a = AND v169, v166(0xffffffffffffffffffffffffffffffffffffffff)
    0x16b: v16b(0x367) = CONST 
    0x16e: JUMP v16b(0x367)

    Begin block 0x367
    prev=[0x15b], succ=[0x37b, 0x37f]
    =================================
    0x368: v368(0x0) = CONST 
    0x36c: v36c(0x2386f26fc10000) = CONST 
    0x374: v374 = CALLVALUE 
    0x375: v375 = LT v374, v36c(0x2386f26fc10000)
    0x376: v376 = ISZERO v375
    0x377: v377(0x37f) = CONST 
    0x37a: JUMPI v377(0x37f), v376

    Begin block 0x37b
    prev=[0x367], succ=[]
    =================================
    0x37b: v37b(0x0) = CONST 
    0x37e: REVERT v37b(0x0), v37b(0x0)

    Begin block 0x37f
    prev=[0x367], succ=[0x38a]
    =================================
    0x380: v380(0x0) = CONST 
    0x382: v382(0x38a) = CONST 
    0x385: v385 = CALLER 
    0x386: v386(0x57f) = CONST 
    0x389: v389_0 = CALLPRIVATE v386(0x57f), v385, v382(0x38a)

    Begin block 0x38a
    prev=[0x37f], succ=[0x391, 0x3e1]
    =================================
    0x38b: v38b = GT v389_0, v380(0x0)
    0x38c: v38c = ISZERO v38b
    0x38d: v38d(0x3e1) = CONST 
    0x390: JUMPI v38d(0x3e1), v38c

    Begin block 0x391
    prev=[0x38a], succ=[0x399]
    =================================
    0x391: v391(0x399) = CONST 
    0x394: v394 = CALLER 
    0x395: v395(0x57f) = CONST 
    0x398: v398_0 = CALLPRIVATE v395(0x57f), v394, v391(0x399)

    Begin block 0x399
    prev=[0x391], succ=[0x3dd, 0x3e1]
    =================================
    0x39a: v39a(0x1) = CONST 
    0x39c: v39c(0xa0) = CONST 
    0x39e: v39e(0x2) = CONST 
    0x3a0: v3a0(0x10000000000000000000000000000000000000000) = EXP v39e(0x2), v39c(0xa0)
    0x3a1: v3a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a0(0x10000000000000000000000000000000000000000), v39a(0x1)
    0x3a2: v3a2 = CALLER 
    0x3a3: v3a3 = AND v3a2, v3a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a4: v3a4(0x0) = CONST 
    0x3a8: MSTORE v3a4(0x0), v3a3
    0x3a9: v3a9(0x1) = CONST 
    0x3ab: v3ab(0x20) = CONST 
    0x3ad: MSTORE v3ab(0x20), v3a9(0x1)
    0x3ae: v3ae(0x40) = CONST 
    0x3b3: v3b3 = SHA3 v3a4(0x0), v3ae(0x40)
    0x3b4: v3b4 = TIMESTAMP 
    0x3b6: SSTORE v3b3, v3b4
    0x3bc: v3bc = ISZERO v398_0
    0x3bd: v3bd(0x8fc) = CONST 
    0x3c0: v3c0 = MUL v3bd(0x8fc), v3bc
    0x3c4: v3c4 = MLOAD v3ae(0x40)
    0x3c5: v3c5(0x0) = CONST 
    0x3c7: v3c7(0x40) = CONST 
    0x3c9: v3c9 = MLOAD v3c7(0x40)
    0x3cc: v3cc = SUB v3c4, v3c9
    0x3d1: v3d1 = CALL v3c0, v3a3, v398_0, v3c9, v3cc, v3c9, v3c5(0x0)
    0x3d7: v3d7 = ISZERO v3d1
    0x3d8: v3d8 = ISZERO v3d7
    0x3d9: v3d9(0x3e1) = CONST 
    0x3dc: JUMPI v3d9(0x3e1), v3d8

    Begin block 0x3dd
    prev=[0x399], succ=[]
    =================================
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: REVERT v3dd(0x0), v3dd(0x0)

    Begin block 0x3e1
    prev=[0x38a, 0x399], succ=[0x3ef]
    =================================
    0x3e2: v3e2 = CALLVALUE 
    0x3e5: v3e5(0x3ef) = CONST 
    0x3e9: v3e9(0x14) = CONST 
    0x3eb: v3eb(0x6cd) = CONST 
    0x3ee: v3ee_0 = CALLPRIVATE v3eb(0x6cd), v3e9(0x14), v3e2, v3e5(0x3ef)

    Begin block 0x3ef
    prev=[0x3e1], succ=[0x40e, 0x41d]
    =================================
    0x3f2: v3f2 = CALLER 
    0x3f3: v3f3(0x1) = CONST 
    0x3f5: v3f5(0xa0) = CONST 
    0x3f7: v3f7(0x2) = CONST 
    0x3f9: v3f9(0x10000000000000000000000000000000000000000) = EXP v3f7(0x2), v3f5(0xa0)
    0x3fa: v3fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f9(0x10000000000000000000000000000000000000000), v3f3(0x1)
    0x3fb: v3fb = AND v3fa(0xffffffffffffffffffffffffffffffffffffffff), v3f2
    0x3fd: v3fd(0x1) = CONST 
    0x3ff: v3ff(0xa0) = CONST 
    0x401: v401(0x2) = CONST 
    0x403: v403(0x10000000000000000000000000000000000000000) = EXP v401(0x2), v3ff(0xa0)
    0x404: v404(0xffffffffffffffffffffffffffffffffffffffff) = SUB v403(0x10000000000000000000000000000000000000000), v3fd(0x1)
    0x405: v405 = AND v404(0xffffffffffffffffffffffffffffffffffffffff), v16a
    0x406: v406 = EQ v405, v3fb
    0x407: v407 = ISZERO v406
    0x409: v409 = ISZERO v407
    0x40a: v40a(0x41d) = CONST 
    0x40d: JUMPI v40a(0x41d), v409

    Begin block 0x40e
    prev=[0x3ef], succ=[0x41d]
    =================================
    0x410: v410(0x1) = CONST 
    0x412: v412(0xa0) = CONST 
    0x414: v414(0x2) = CONST 
    0x416: v416(0x10000000000000000000000000000000000000000) = EXP v414(0x2), v412(0xa0)
    0x417: v417(0xffffffffffffffffffffffffffffffffffffffff) = SUB v416(0x10000000000000000000000000000000000000000), v410(0x1)
    0x418: v418 = AND v417(0xffffffffffffffffffffffffffffffffffffffff), v16a
    0x419: v419(0x1) = CONST 
    0x41b: v41b = EQ v419(0x1), v418
    0x41c: v41c = ISZERO v41b
    0xeb8: veb8(0x41d) = CONST 
    0xed8: JUMP veb8(0x41d)

    Begin block 0x41d
    prev=[0x3ef, 0x40e], succ=[0x424, 0x437]
    =================================
    0x41d_0x0: v41d_0 = PHI v407, v41c
    0x41f: v41f = ISZERO v41d_0
    0x420: v420(0x437) = CONST 
    0x423: JUMPI v420(0x437), v41f

    Begin block 0x424
    prev=[0x41d], succ=[0x437]
    =================================
    0x425: v425(0x3) = CONST 
    0x427: v427 = SLOAD v425(0x3)
    0x428: v428(0x1) = CONST 
    0x42a: v42a(0xa0) = CONST 
    0x42c: v42c(0x2) = CONST 
    0x42e: v42e(0x10000000000000000000000000000000000000000) = EXP v42c(0x2), v42a(0xa0)
    0x42f: v42f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42e(0x10000000000000000000000000000000000000000), v428(0x1)
    0x432: v432 = AND v42f(0xffffffffffffffffffffffffffffffffffffffff), v16a
    0x434: v434 = AND v427, v42f(0xffffffffffffffffffffffffffffffffffffffff)
    0x435: v435 = EQ v434, v432
    0x436: v436 = ISZERO v435
    0x18b8: v18b8(0x437) = CONST 
    0x18d8: JUMP v18b8(0x437)

    Begin block 0x437
    prev=[0x41d, 0x424], succ=[0x43e, 0x451]
    =================================
    0x437_0x0: v437_0 = PHI v407, v41c, v436
    0x439: v439 = ISZERO v437_0
    0x43a: v43a(0x451) = CONST 
    0x43d: JUMPI v43a(0x451), v439

    Begin block 0x43e
    prev=[0x437], succ=[0x451]
    =================================
    0x43f: v43f(0x4) = CONST 
    0x441: v441 = SLOAD v43f(0x4)
    0x442: v442(0x1) = CONST 
    0x444: v444(0xa0) = CONST 
    0x446: v446(0x2) = CONST 
    0x448: v448(0x10000000000000000000000000000000000000000) = EXP v446(0x2), v444(0xa0)
    0x449: v449(0xffffffffffffffffffffffffffffffffffffffff) = SUB v448(0x10000000000000000000000000000000000000000), v442(0x1)
    0x44c: v44c = AND v449(0xffffffffffffffffffffffffffffffffffffffff), v16a
    0x44e: v44e = AND v441, v449(0xffffffffffffffffffffffffffffffffffffffff)
    0x44f: v44f = EQ v44e, v44c
    0x450: v450 = ISZERO v44f
    0x22b8: v22b8(0x451) = CONST 
    0x22d8: JUMP v22b8(0x451)

    Begin block 0x451
    prev=[0x437, 0x43e], succ=[0x457, 0x493]
    =================================
    0x451_0x0: v451_0 = PHI v407, v41c, v436, v450
    0x452: v452 = ISZERO v451_0
    0x453: v453(0x493) = CONST 
    0x456: JUMPI v453(0x493), v452

    Begin block 0x457
    prev=[0x451], succ=[0x479]
    =================================
    0x457: v457(0x1) = CONST 
    0x459: v459(0xa0) = CONST 
    0x45b: v45b(0x2) = CONST 
    0x45d: v45d(0x10000000000000000000000000000000000000000) = EXP v45b(0x2), v459(0xa0)
    0x45e: v45e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45d(0x10000000000000000000000000000000000000000), v457(0x1)
    0x460: v460 = AND v16a, v45e(0xffffffffffffffffffffffffffffffffffffffff)
    0x461: v461(0x0) = CONST 
    0x465: MSTORE v461(0x0), v460
    0x466: v466(0x2) = CONST 
    0x468: v468(0x20) = CONST 
    0x46a: MSTORE v468(0x20), v466(0x2)
    0x46b: v46b(0x40) = CONST 
    0x46e: v46e = SHA3 v461(0x0), v46b(0x40)
    0x46f: v46f = SLOAD v46e
    0x470: v470(0x479) = CONST 
    0x475: v475(0x6fb) = CONST 
    0x478: v478_0 = CALLPRIVATE v475(0x6fb), v3ee_0, v46f, v470(0x479)

    Begin block 0x479
    prev=[0x457], succ=[0x493]
    =================================
    0x47a: v47a(0x1) = CONST 
    0x47c: v47c(0xa0) = CONST 
    0x47e: v47e(0x2) = CONST 
    0x480: v480(0x10000000000000000000000000000000000000000) = EXP v47e(0x2), v47c(0xa0)
    0x481: v481(0xffffffffffffffffffffffffffffffffffffffff) = SUB v480(0x10000000000000000000000000000000000000000), v47a(0x1)
    0x483: v483 = AND v16a, v481(0xffffffffffffffffffffffffffffffffffffffff)
    0x484: v484(0x0) = CONST 
    0x488: MSTORE v484(0x0), v483
    0x489: v489(0x2) = CONST 
    0x48b: v48b(0x20) = CONST 
    0x48d: MSTORE v48b(0x20), v489(0x2)
    0x48e: v48e(0x40) = CONST 
    0x491: v491 = SHA3 v484(0x0), v48e(0x40)
    0x492: SSTORE v491, v478_0
    0x2cb8: v2cb8(0x493) = CONST 
    0x2cd8: JUMP v2cb8(0x493)

    Begin block 0x493
    prev=[0x451, 0x479], succ=[0x4b8]
    =================================
    0x494: v494(0x3) = CONST 
    0x496: v496 = SLOAD v494(0x3)
    0x497: v497(0x1) = CONST 
    0x499: v499(0xa0) = CONST 
    0x49b: v49b(0x2) = CONST 
    0x49d: v49d(0x10000000000000000000000000000000000000000) = EXP v49b(0x2), v499(0xa0)
    0x49e: v49e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49d(0x10000000000000000000000000000000000000000), v497(0x1)
    0x49f: v49f = AND v49e(0xffffffffffffffffffffffffffffffffffffffff), v496
    0x4a0: v4a0(0x0) = CONST 
    0x4a4: MSTORE v4a0(0x0), v49f
    0x4a5: v4a5(0x2) = CONST 
    0x4a7: v4a7(0x20) = CONST 
    0x4a9: MSTORE v4a7(0x20), v4a5(0x2)
    0x4aa: v4aa(0x40) = CONST 
    0x4ad: v4ad = SHA3 v4a0(0x0), v4aa(0x40)
    0x4ae: v4ae = SLOAD v4ad
    0x4af: v4af(0x4b8) = CONST 
    0x4b4: v4b4(0x6fb) = CONST 
    0x4b7: v4b7_0 = CALLPRIVATE v4b4(0x6fb), v3ee_0, v4ae, v4af(0x4b8)

    Begin block 0x4b8
    prev=[0x493], succ=[0x4ed]
    =================================
    0x4b9: v4b9(0x3) = CONST 
    0x4bb: v4bb = SLOAD v4b9(0x3)
    0x4bc: v4bc(0x1) = CONST 
    0x4be: v4be(0xa0) = CONST 
    0x4c0: v4c0(0x2) = CONST 
    0x4c2: v4c2(0x10000000000000000000000000000000000000000) = EXP v4c0(0x2), v4be(0xa0)
    0x4c3: v4c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c2(0x10000000000000000000000000000000000000000), v4bc(0x1)
    0x4c6: v4c6 = AND v4c3(0xffffffffffffffffffffffffffffffffffffffff), v4bb
    0x4c7: v4c7(0x0) = CONST 
    0x4cb: MSTORE v4c7(0x0), v4c6
    0x4cc: v4cc(0x2) = CONST 
    0x4ce: v4ce(0x20) = CONST 
    0x4d0: MSTORE v4ce(0x20), v4cc(0x2)
    0x4d1: v4d1(0x40) = CONST 
    0x4d5: v4d5 = SHA3 v4c7(0x0), v4d1(0x40)
    0x4d9: SSTORE v4d5, v4b7_0
    0x4da: v4da(0x4) = CONST 
    0x4dc: v4dc = SLOAD v4da(0x4)
    0x4df: v4df = AND v4c3(0xffffffffffffffffffffffffffffffffffffffff), v4dc
    0x4e1: MSTORE v4c7(0x0), v4df
    0x4e2: v4e2 = SHA3 v4c7(0x0), v4d1(0x40)
    0x4e3: v4e3 = SLOAD v4e2
    0x4e4: v4e4(0x4ed) = CONST 
    0x4e9: v4e9(0x6fb) = CONST 
    0x4ec: v4ec_0 = CALLPRIVATE v4e9(0x6fb), v3ee_0, v4e3, v4e4(0x4ed)

    Begin block 0x4ed
    prev=[0x4b8], succ=[0x526]
    =================================
    0x4ee: v4ee(0x4) = CONST 
    0x4f0: v4f0 = SLOAD v4ee(0x4)
    0x4f1: v4f1(0x1) = CONST 
    0x4f3: v4f3(0xa0) = CONST 
    0x4f5: v4f5(0x2) = CONST 
    0x4f7: v4f7(0x10000000000000000000000000000000000000000) = EXP v4f5(0x2), v4f3(0xa0)
    0x4f8: v4f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f7(0x10000000000000000000000000000000000000000), v4f1(0x1)
    0x4fb: v4fb = AND v4f8(0xffffffffffffffffffffffffffffffffffffffff), v4f0
    0x4fc: v4fc(0x0) = CONST 
    0x500: MSTORE v4fc(0x0), v4fb
    0x501: v501(0x2) = CONST 
    0x503: v503(0x20) = CONST 
    0x507: MSTORE v503(0x20), v501(0x2)
    0x508: v508(0x40) = CONST 
    0x50c: v50c = SHA3 v4fc(0x0), v508(0x40)
    0x510: SSTORE v50c, v4ec_0
    0x511: v511 = CALLER 
    0x514: v514 = AND v4f8(0xffffffffffffffffffffffffffffffffffffffff), v511
    0x516: MSTORE v4fc(0x0), v514
    0x51a: MSTORE v503(0x20), v4fc(0x0)
    0x51b: v51b = SHA3 v4fc(0x0), v508(0x40)
    0x51c: v51c = SLOAD v51b
    0x51d: v51d(0x526) = CONST 
    0x522: v522(0x6fb) = CONST 
    0x525: v525_0 = CALLPRIVATE v522(0x6fb), v3e2, v51c, v51d(0x526)

    Begin block 0x526
    prev=[0x4ed], succ=[0x6ed6]
    =================================
    0x527: v527(0x1) = CONST 
    0x529: v529(0xa0) = CONST 
    0x52b: v52b(0x2) = CONST 
    0x52d: v52d(0x10000000000000000000000000000000000000000) = EXP v52b(0x2), v529(0xa0)
    0x52e: v52e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52d(0x10000000000000000000000000000000000000000), v527(0x1)
    0x52f: v52f = CALLER 
    0x530: v530 = AND v52f, v52e(0xffffffffffffffffffffffffffffffffffffffff)
    0x531: v531(0x0) = CONST 
    0x535: MSTORE v531(0x0), v530
    0x536: v536(0x20) = CONST 
    0x53a: MSTORE v536(0x20), v531(0x0)
    0x53b: v53b(0x40) = CONST 
    0x53f: v53f = SHA3 v531(0x0), v53b(0x40)
    0x543: SSTORE v53f, v525_0
    0x544: v544(0x1) = CONST 
    0x547: MSTORE v536(0x20), v544(0x1)
    0x548: v548 = SHA3 v531(0x0), v53b(0x40)
    0x549: v549 = TIMESTAMP 
    0x54b: SSTORE v548, v549
    0x550: JUMP v15c(0x6ed6)

    Begin block 0x6ed6
    prev=[0x526], succ=[]
    =================================
    0x6ed7: STOP 

}

function lastInvest(address)() public {
    Begin block 0x16f
    prev=[], succ=[0x176, 0x17a]
    =================================
    0x170: v170 = CALLVALUE 
    0x171: v171 = ISZERO v170
    0x172: v172(0x17a) = CONST 
    0x175: JUMPI v172(0x17a), v171

    Begin block 0x176
    prev=[0x16f], succ=[]
    =================================
    0x176: v176(0x0) = CONST 
    0x179: REVERT v176(0x0), v176(0x0)

    Begin block 0x17a
    prev=[0x16f], succ=[0x551]
    =================================
    0x17b: v17b(0x6ef7) = CONST 
    0x17e: v17e(0x1) = CONST 
    0x180: v180(0xa0) = CONST 
    0x182: v182(0x2) = CONST 
    0x184: v184(0x10000000000000000000000000000000000000000) = EXP v182(0x2), v180(0xa0)
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = SUB v184(0x10000000000000000000000000000000000000000), v17e(0x1)
    0x186: v186(0x4) = CONST 
    0x188: v188 = CALLDATALOAD v186(0x4)
    0x189: v189 = AND v188, v185(0xffffffffffffffffffffffffffffffffffffffff)
    0x18a: v18a(0x551) = CONST 
    0x18d: JUMP v18a(0x551)

    Begin block 0x551
    prev=[0x17a], succ=[0x6ef7]
    =================================
    0x552: v552(0x1) = CONST 
    0x554: v554(0x20) = CONST 
    0x556: MSTORE v554(0x20), v552(0x1)
    0x557: v557(0x0) = CONST 
    0x55b: MSTORE v557(0x0), v189
    0x55c: v55c(0x40) = CONST 
    0x55f: v55f = SHA3 v557(0x0), v55c(0x40)
    0x560: v560 = SLOAD v55f
    0x562: JUMP v17b(0x6ef7)

    Begin block 0x6ef7
    prev=[0x551], succ=[]
    =================================
    0x6ef8: v6ef8(0x40) = CONST 
    0x6efa: v6efa = MLOAD v6ef8(0x40)
    0x6efd: MSTORE v6efa, v560
    0x6efe: v6efe(0x20) = CONST 
    0x6f00: v6f00 = ADD v6efe(0x20), v6efa
    0x6f01: v6f01(0x40) = CONST 
    0x6f03: v6f03 = MLOAD v6f01(0x40)
    0x6f06: v6f06 = SUB v6f00, v6f03
    0x6f08: RETURN v6f03, v6f06

}

function getInvested()() public {
    Begin block 0x18e
    prev=[], succ=[0x195, 0x199]
    =================================
    0x18f: v18f = CALLVALUE 
    0x190: v190 = ISZERO v18f
    0x191: v191(0x199) = CONST 
    0x194: JUMPI v191(0x199), v190

    Begin block 0x195
    prev=[0x18e], succ=[]
    =================================
    0x195: v195(0x0) = CONST 
    0x198: REVERT v195(0x0), v195(0x0)

    Begin block 0x199
    prev=[0x18e], succ=[0x563]
    =================================
    0x19a: v19a(0x6f28) = CONST 
    0x19d: v19d(0x563) = CONST 
    0x1a0: JUMP v19d(0x563)

    Begin block 0x563
    prev=[0x199], succ=[0x6f28]
    =================================
    0x564: v564(0x1) = CONST 
    0x566: v566(0xa0) = CONST 
    0x568: v568(0x2) = CONST 
    0x56a: v56a(0x10000000000000000000000000000000000000000) = EXP v568(0x2), v566(0xa0)
    0x56b: v56b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56a(0x10000000000000000000000000000000000000000), v564(0x1)
    0x56c: v56c = CALLER 
    0x56d: v56d = AND v56c, v56b(0xffffffffffffffffffffffffffffffffffffffff)
    0x56e: v56e(0x0) = CONST 
    0x572: MSTORE v56e(0x0), v56d
    0x573: v573(0x20) = CONST 
    0x577: MSTORE v573(0x20), v56e(0x0)
    0x578: v578(0x40) = CONST 
    0x57b: v57b = SHA3 v56e(0x0), v578(0x40)
    0x57c: v57c = SLOAD v57b
    0x57e: JUMP v19a(0x6f28)

    Begin block 0x6f28
    prev=[0x563], succ=[]
    =================================
    0x6f29: v6f29(0x40) = CONST 
    0x6f2b: v6f2b = MLOAD v6f29(0x40)
    0x6f2e: MSTORE v6f2b, v57c
    0x6f2f: v6f2f(0x20) = CONST 
    0x6f31: v6f31 = ADD v6f2f(0x20), v6f2b
    0x6f32: v6f32(0x40) = CONST 
    0x6f34: v6f34 = MLOAD v6f32(0x40)
    0x6f37: v6f37 = SUB v6f31, v6f34
    0x6f39: RETURN v6f34, v6f37

}

function getProfit(address)() public {
    Begin block 0x1a1
    prev=[], succ=[0x1a8, 0x1ac]
    =================================
    0x1a2: v1a2 = CALLVALUE 
    0x1a3: v1a3 = ISZERO v1a2
    0x1a4: v1a4(0x1ac) = CONST 
    0x1a7: JUMPI v1a4(0x1ac), v1a3

    Begin block 0x1a8
    prev=[0x1a1], succ=[]
    =================================
    0x1a8: v1a8(0x0) = CONST 
    0x1ab: REVERT v1a8(0x0), v1a8(0x0)

    Begin block 0x1ac
    prev=[0x1a1], succ=[0x6f59]
    =================================
    0x1ad: v1ad(0x6f59) = CONST 
    0x1b0: v1b0(0x1) = CONST 
    0x1b2: v1b2(0xa0) = CONST 
    0x1b4: v1b4(0x2) = CONST 
    0x1b6: v1b6(0x10000000000000000000000000000000000000000) = EXP v1b4(0x2), v1b2(0xa0)
    0x1b7: v1b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b6(0x10000000000000000000000000000000000000000), v1b0(0x1)
    0x1b8: v1b8(0x4) = CONST 
    0x1ba: v1ba = CALLDATALOAD v1b8(0x4)
    0x1bb: v1bb = AND v1ba, v1b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bc: v1bc(0x57f) = CONST 
    0x1bf: v1bf_0 = CALLPRIVATE v1bc(0x57f), v1bb, v1ad(0x6f59)

    Begin block 0x6f59
    prev=[0x1ac], succ=[]
    =================================
    0x6f5a: v6f5a(0x40) = CONST 
    0x6f5c: v6f5c = MLOAD v6f5a(0x40)
    0x6f5f: MSTORE v6f5c, v1bf_0
    0x6f60: v6f60(0x20) = CONST 
    0x6f62: v6f62 = ADD v6f60(0x20), v6f5c
    0x6f63: v6f63(0x40) = CONST 
    0x6f65: v6f65 = MLOAD v6f63(0x40)
    0x6f68: v6f68 = SUB v6f62, v6f65
    0x6f6a: RETURN v6f65, v6f68

}

function investedETH(address)() public {
    Begin block 0x1c0
    prev=[], succ=[0x1c7, 0x1cb]
    =================================
    0x1c1: v1c1 = CALLVALUE 
    0x1c2: v1c2 = ISZERO v1c1
    0x1c3: v1c3(0x1cb) = CONST 
    0x1c6: JUMPI v1c3(0x1cb), v1c2

    Begin block 0x1c7
    prev=[0x1c0], succ=[]
    =================================
    0x1c7: v1c7(0x0) = CONST 
    0x1ca: REVERT v1c7(0x0), v1c7(0x0)

    Begin block 0x1cb
    prev=[0x1c0], succ=[0x5e8]
    =================================
    0x1cc: v1cc(0x6f8a) = CONST 
    0x1cf: v1cf(0x1) = CONST 
    0x1d1: v1d1(0xa0) = CONST 
    0x1d3: v1d3(0x2) = CONST 
    0x1d5: v1d5(0x10000000000000000000000000000000000000000) = EXP v1d3(0x2), v1d1(0xa0)
    0x1d6: v1d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d5(0x10000000000000000000000000000000000000000), v1cf(0x1)
    0x1d7: v1d7(0x4) = CONST 
    0x1d9: v1d9 = CALLDATALOAD v1d7(0x4)
    0x1da: v1da = AND v1d9, v1d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1db: v1db(0x5e8) = CONST 
    0x1de: JUMP v1db(0x5e8)

    Begin block 0x5e8
    prev=[0x1cb], succ=[0x6f8a]
    =================================
    0x5e9: v5e9(0x0) = CONST 
    0x5eb: v5eb(0x20) = CONST 
    0x5ef: MSTORE v5eb(0x20), v5e9(0x0)
    0x5f2: MSTORE v5e9(0x0), v1da
    0x5f3: v5f3(0x40) = CONST 
    0x5f6: v5f6 = SHA3 v5e9(0x0), v5f3(0x40)
    0x5f7: v5f7 = SLOAD v5f6
    0x5f9: JUMP v1cc(0x6f8a)

    Begin block 0x6f8a
    prev=[0x5e8], succ=[]
    =================================
    0x6f8b: v6f8b(0x40) = CONST 
    0x6f8d: v6f8d = MLOAD v6f8b(0x40)
    0x6f90: MSTORE v6f8d, v5f7
    0x6f91: v6f91(0x20) = CONST 
    0x6f93: v6f93 = ADD v6f91(0x20), v6f8d
    0x6f94: v6f94(0x40) = CONST 
    0x6f96: v6f96 = MLOAD v6f94(0x40)
    0x6f99: v6f99 = SUB v6f93, v6f96
    0x6f9b: RETURN v6f96, v6f99

}

function reinvestProfit()() public {
    Begin block 0x1df
    prev=[], succ=[0x1e6, 0x1ea]
    =================================
    0x1e0: v1e0 = CALLVALUE 
    0x1e1: v1e1 = ISZERO v1e0
    0x1e2: v1e2(0x1ea) = CONST 
    0x1e5: JUMPI v1e2(0x1ea), v1e1

    Begin block 0x1e6
    prev=[0x1df], succ=[]
    =================================
    0x1e6: v1e6(0x0) = CONST 
    0x1e9: REVERT v1e6(0x0), v1e6(0x0)

    Begin block 0x1ea
    prev=[0x1df], succ=[0x5fa]
    =================================
    0x1eb: v1eb(0x6fbb) = CONST 
    0x1ee: v1ee(0x5fa) = CONST 
    0x1f1: JUMP v1ee(0x5fa)

    Begin block 0x5fa
    prev=[0x1ea], succ=[0x605]
    =================================
    0x5fb: v5fb(0x0) = CONST 
    0x5fd: v5fd(0x605) = CONST 
    0x600: v600 = CALLER 
    0x601: v601(0x57f) = CONST 
    0x604: v604_0 = CALLPRIVATE v601(0x57f), v600, v5fd(0x605)

    Begin block 0x605
    prev=[0x5fa], succ=[0x610, 0x614]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: v60b = GT v604_0, v608(0x0)
    0x60c: v60c(0x614) = CONST 
    0x60f: JUMPI v60c(0x614), v60b

    Begin block 0x610
    prev=[0x605], succ=[]
    =================================
    0x610: v610(0x0) = CONST 
    0x613: REVERT v610(0x0), v610(0x0)

    Begin block 0x614
    prev=[0x605], succ=[0x643]
    =================================
    0x615: v615(0x1) = CONST 
    0x617: v617(0xa0) = CONST 
    0x619: v619(0x2) = CONST 
    0x61b: v61b(0x10000000000000000000000000000000000000000) = EXP v619(0x2), v617(0xa0)
    0x61c: v61c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61b(0x10000000000000000000000000000000000000000), v615(0x1)
    0x61d: v61d = CALLER 
    0x61e: v61e = AND v61d, v61c(0xffffffffffffffffffffffffffffffffffffffff)
    0x61f: v61f(0x0) = CONST 
    0x623: MSTORE v61f(0x0), v61e
    0x624: v624(0x1) = CONST 
    0x626: v626(0x20) = CONST 
    0x62a: MSTORE v626(0x20), v624(0x1)
    0x62b: v62b(0x40) = CONST 
    0x62f: v62f = SHA3 v61f(0x0), v62b(0x40)
    0x630: v630 = TIMESTAMP 
    0x632: SSTORE v62f, v630
    0x636: MSTORE v626(0x20), v61f(0x0)
    0x638: v638 = SHA3 v61f(0x0), v62b(0x40)
    0x639: v639 = SLOAD v638
    0x63a: v63a(0x643) = CONST 
    0x63f: v63f(0x6fb) = CONST 
    0x642: v642_0 = CALLPRIVATE v63f(0x6fb), v604_0, v639, v63a(0x643)

    Begin block 0x643
    prev=[0x614], succ=[0x6fbb]
    =================================
    0x644: v644(0x1) = CONST 
    0x646: v646(0xa0) = CONST 
    0x648: v648(0x2) = CONST 
    0x64a: v64a(0x10000000000000000000000000000000000000000) = EXP v648(0x2), v646(0xa0)
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64a(0x10000000000000000000000000000000000000000), v644(0x1)
    0x64c: v64c = CALLER 
    0x64d: v64d = AND v64c, v64b(0xffffffffffffffffffffffffffffffffffffffff)
    0x64e: v64e(0x0) = CONST 
    0x652: MSTORE v64e(0x0), v64d
    0x653: v653(0x20) = CONST 
    0x657: MSTORE v653(0x20), v64e(0x0)
    0x658: v658(0x40) = CONST 
    0x65b: v65b = SHA3 v64e(0x0), v658(0x40)
    0x65c: SSTORE v65b, v642_0
    0x65e: JUMP v1eb(0x6fbb)

    Begin block 0x6fbb
    prev=[0x643], succ=[]
    =================================
    0x6fbc: STOP 

}

function withdrawAffiliateCommision()() public {
    Begin block 0x1f2
    prev=[], succ=[0x1f9, 0x1fd]
    =================================
    0x1f3: v1f3 = CALLVALUE 
    0x1f4: v1f4 = ISZERO v1f3
    0x1f5: v1f5(0x1fd) = CONST 
    0x1f8: JUMPI v1f5(0x1fd), v1f4

    Begin block 0x1f9
    prev=[0x1f2], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

    Begin block 0x1fd
    prev=[0x1f2], succ=[0x6fdc]
    =================================
    0x1fe: v1fe(0x6fdc) = CONST 
    0x201: v201(0x65f) = CONST 
    0x204: CALLPRIVATE v201(0x65f), v1fe(0x6fdc)

    Begin block 0x6fdc
    prev=[0x1fd], succ=[]
    =================================
    0x6fdd: STOP 

}

function 0x205(v205arg0) private {
    Begin block 0x205
    prev=[], succ=[0x214]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: v209(0x0) = CONST 
    0x20c: v20c(0x214) = CONST 
    0x20f: v20f = CALLER 
    0x210: v210(0x57f) = CONST 
    0x213: v213_0 = CALLPRIVATE v210(0x57f), v20f, v20c(0x214)

    Begin block 0x214
    prev=[0x205], succ=[0x249]
    =================================
    0x215: v215(0x1) = CONST 
    0x217: v217(0xa0) = CONST 
    0x219: v219(0x2) = CONST 
    0x21b: v21b(0x10000000000000000000000000000000000000000) = EXP v219(0x2), v217(0xa0)
    0x21c: v21c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21b(0x10000000000000000000000000000000000000000), v215(0x1)
    0x21d: v21d = CALLER 
    0x21e: v21e = AND v21d, v21c(0xffffffffffffffffffffffffffffffffffffffff)
    0x21f: v21f(0x0) = CONST 
    0x223: MSTORE v21f(0x0), v21e
    0x224: v224(0x1) = CONST 
    0x226: v226(0x20) = CONST 
    0x22a: MSTORE v226(0x20), v224(0x1)
    0x22b: v22b(0x40) = CONST 
    0x22f: v22f = SHA3 v21f(0x0), v22b(0x40)
    0x230: v230 = TIMESTAMP 
    0x232: SSTORE v22f, v230
    0x236: MSTORE v226(0x20), v21f(0x0)
    0x238: v238 = SHA3 v21f(0x0), v22b(0x40)
    0x239: v239 = SLOAD v238
    0x23f: v23f(0x249) = CONST 
    0x243: v243(0x5) = CONST 
    0x245: v245(0x6cd) = CONST 
    0x248: v248_0 = CALLPRIVATE v245(0x6cd), v243(0x5), v239, v23f(0x249)

    Begin block 0x249
    prev=[0x214], succ=[0x255]
    =================================
    0x24c: v24c(0x255) = CONST 
    0x251: v251(0x6e9) = CONST 
    0x254: v254_0 = CALLPRIVATE v251(0x6e9), v248_0, v239, v24c(0x255)

    Begin block 0x255
    prev=[0x249], succ=[0x261]
    =================================
    0x258: v258(0x261) = CONST 
    0x25d: v25d(0x6fb) = CONST 
    0x260: v260_0 = CALLPRIVATE v25d(0x6fb), v213_0, v254_0, v258(0x261)

    Begin block 0x261
    prev=[0x255], succ=[0x26c, 0x270]
    =================================
    0x264: v264(0x0) = CONST 
    0x267: v267 = GT v260_0, v264(0x0)
    0x268: v268(0x270) = CONST 
    0x26b: JUMPI v268(0x270), v267

    Begin block 0x26c
    prev=[0x261], succ=[]
    =================================
    0x26c: v26c(0x0) = CONST 
    0x26f: REVERT v26c(0x0), v26c(0x0)

    Begin block 0x270
    prev=[0x261], succ=[0x2b0, 0x2b4]
    =================================
    0x271: v271(0x1) = CONST 
    0x273: v273(0xa0) = CONST 
    0x275: v275(0x2) = CONST 
    0x277: v277(0x10000000000000000000000000000000000000000) = EXP v275(0x2), v273(0xa0)
    0x278: v278(0xffffffffffffffffffffffffffffffffffffffff) = SUB v277(0x10000000000000000000000000000000000000000), v271(0x1)
    0x279: v279 = CALLER 
    0x27a: v27a = AND v279, v278(0xffffffffffffffffffffffffffffffffffffffff)
    0x27b: v27b(0x0) = CONST 
    0x27f: MSTORE v27b(0x0), v27a
    0x280: v280(0x20) = CONST 
    0x284: MSTORE v280(0x20), v27b(0x0)
    0x285: v285(0x40) = CONST 
    0x289: v289 = SHA3 v27b(0x0), v285(0x40)
    0x28d: SSTORE v289, v27b(0x0)
    0x28f: v28f = ISZERO v260_0
    0x290: v290(0x8fc) = CONST 
    0x293: v293 = MUL v290(0x8fc), v28f
    0x297: v297 = MLOAD v285(0x40)
    0x298: v298(0x0) = CONST 
    0x29a: v29a(0x40) = CONST 
    0x29c: v29c = MLOAD v29a(0x40)
    0x29f: v29f = SUB v297, v29c
    0x2a4: v2a4 = CALL v293, v27a, v260_0, v29c, v29f, v29c, v298(0x0)
    0x2aa: v2aa = ISZERO v2a4
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x270], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x270], succ=[]
    =================================
    0x2b9: RETURNPRIVATE v205arg0

}

function 0x2c8(v2c8arg0) private {
    Begin block 0x2c8
    prev=[], succ=[0x2d3]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cb: v2cb(0x2d3) = CONST 
    0x2ce: v2ce = CALLER 
    0x2cf: v2cf(0x57f) = CONST 
    0x2d2: v2d2_0 = CALLPRIVATE v2cf(0x57f), v2ce, v2cb(0x2d3)

    Begin block 0x2d3
    prev=[0x2c8], succ=[0x2de, 0x2e2]
    =================================
    0x2d6: v2d6(0x0) = CONST 
    0x2d9: v2d9 = GT v2d2_0, v2d6(0x0)
    0x2da: v2da(0x2e2) = CONST 
    0x2dd: JUMPI v2da(0x2e2), v2d9

    Begin block 0x2de
    prev=[0x2d3], succ=[]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e1: REVERT v2de(0x0), v2de(0x0)

    Begin block 0x2e2
    prev=[0x2d3], succ=[0x322, 0x6ffd]
    =================================
    0x2e3: v2e3(0x1) = CONST 
    0x2e5: v2e5(0xa0) = CONST 
    0x2e7: v2e7(0x2) = CONST 
    0x2e9: v2e9(0x10000000000000000000000000000000000000000) = EXP v2e7(0x2), v2e5(0xa0)
    0x2ea: v2ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e9(0x10000000000000000000000000000000000000000), v2e3(0x1)
    0x2eb: v2eb = CALLER 
    0x2ec: v2ec = AND v2eb, v2ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ed: v2ed(0x0) = CONST 
    0x2f1: MSTORE v2ed(0x0), v2ec
    0x2f2: v2f2(0x1) = CONST 
    0x2f4: v2f4(0x20) = CONST 
    0x2f6: MSTORE v2f4(0x20), v2f2(0x1)
    0x2f7: v2f7(0x40) = CONST 
    0x2fc: v2fc = SHA3 v2ed(0x0), v2f7(0x40)
    0x2fd: v2fd = TIMESTAMP 
    0x2ff: SSTORE v2fc, v2fd
    0x301: v301 = ISZERO v2d2_0
    0x302: v302(0x8fc) = CONST 
    0x305: v305 = MUL v302(0x8fc), v301
    0x309: v309 = MLOAD v2f7(0x40)
    0x30a: v30a(0x0) = CONST 
    0x30c: v30c(0x40) = CONST 
    0x30e: v30e = MLOAD v30c(0x40)
    0x311: v311 = SUB v309, v30e
    0x316: v316 = CALL v305, v2ec, v2d2_0, v30e, v311, v30e, v30a(0x0)
    0x31c: v31c = ISZERO v316
    0x31d: v31d = ISZERO v31c
    0x31e: v31e(0x6ffd) = CONST 
    0x321: JUMPI v31e(0x6ffd), v31d

    Begin block 0x322
    prev=[0x2e2], succ=[]
    =================================
    0x322: v322(0x0) = CONST 
    0x325: REVERT v322(0x0), v322(0x0)

    Begin block 0x6ffd
    prev=[0x2e2], succ=[]
    =================================
    0x6fff: RETURNPRIVATE v2c8arg0

}

function 0x357(v357arg0) private {
    Begin block 0x357
    prev=[], succ=[0x362]
    =================================
    0x358: v358(0x0) = CONST 
    0x35a: v35a(0x362) = CONST 
    0x35d: v35d = CALLER 
    0x35e: v35e(0x57f) = CONST 
    0x361: v361_0 = CALLPRIVATE v35e(0x57f), v35d, v35a(0x362)

    Begin block 0x362
    prev=[0x357], succ=[]
    =================================
    0x366: RETURNPRIVATE v357arg0, v361_0

}

function 0x57f(v57farg0, v57farg1) private {
    Begin block 0x57f
    prev=[], succ=[0x5a5]
    =================================
    0x580: v580(0x1) = CONST 
    0x582: v582(0xa0) = CONST 
    0x584: v584(0x2) = CONST 
    0x586: v586(0x10000000000000000000000000000000000000000) = EXP v584(0x2), v582(0xa0)
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = SUB v586(0x10000000000000000000000000000000000000000), v580(0x1)
    0x589: v589 = AND v57farg0, v587(0xffffffffffffffffffffffffffffffffffffffff)
    0x58a: v58a(0x0) = CONST 
    0x58e: MSTORE v58a(0x0), v589
    0x58f: v58f(0x1) = CONST 
    0x591: v591(0x20) = CONST 
    0x593: MSTORE v591(0x20), v58f(0x1)
    0x594: v594(0x40) = CONST 
    0x597: v597 = SHA3 v58a(0x0), v594(0x40)
    0x598: v598 = SLOAD v597
    0x59b: v59b(0x5a5) = CONST 
    0x59f: v59f = TIMESTAMP 
    0x5a1: v5a1(0x6e9) = CONST 
    0x5a4: v5a4_0 = CALLPRIVATE v5a1(0x6e9), v598, v59f, v59b(0x5a5)

    Begin block 0x5a5
    prev=[0x57f], succ=[0x5d8]
    =================================
    0x5a8: v5a8(0x701f) = CONST 
    0x5ab: v5ab(0x5d8) = CONST 
    0x5af: v5af(0x0) = CONST 
    0x5b3: v5b3(0x1) = CONST 
    0x5b5: v5b5(0xa0) = CONST 
    0x5b7: v5b7(0x2) = CONST 
    0x5b9: v5b9(0x10000000000000000000000000000000000000000) = EXP v5b7(0x2), v5b5(0xa0)
    0x5ba: v5ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b9(0x10000000000000000000000000000000000000000), v5b3(0x1)
    0x5bb: v5bb = AND v5ba(0xffffffffffffffffffffffffffffffffffffffff), v57farg0
    0x5bc: v5bc(0x1) = CONST 
    0x5be: v5be(0xa0) = CONST 
    0x5c0: v5c0(0x2) = CONST 
    0x5c2: v5c2(0x10000000000000000000000000000000000000000) = EXP v5c0(0x2), v5be(0xa0)
    0x5c3: v5c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c2(0x10000000000000000000000000000000000000000), v5bc(0x1)
    0x5c4: v5c4 = AND v5c3(0xffffffffffffffffffffffffffffffffffffffff), v5bb
    0x5c6: MSTORE v5af(0x0), v5c4
    0x5c7: v5c7(0x20) = CONST 
    0x5c9: v5c9(0x20) = ADD v5c7(0x20), v5af(0x0)
    0x5cc: MSTORE v5c9(0x20), v5af(0x0)
    0x5cd: v5cd(0x20) = CONST 
    0x5cf: v5cf(0x40) = ADD v5cd(0x20), v5c9(0x20)
    0x5d0: v5d0(0x0) = CONST 
    0x5d2: v5d2 = SHA3 v5d0(0x0), v5cf(0x40)
    0x5d3: v5d3 = SLOAD v5d2
    0x5d4: v5d4(0x70a) = CONST 
    0x5d7: v5d7_0 = CALLPRIVATE v5d4(0x70a), v5d3, v5a4_0, v5ab(0x5d8)

    Begin block 0x5d8
    prev=[0x5a5], succ=[0x701f]
    =================================
    0x5d9: v5d9(0x41eb00) = CONST 
    0x5dd: v5dd(0x6cd) = CONST 
    0x5e0: v5e0_0 = CALLPRIVATE v5dd(0x6cd), v5d9(0x41eb00), v5d7_0, v5a8(0x701f)

    Begin block 0x701f
    prev=[0x5d8], succ=[]
    =================================
    0x7025: RETURNPRIVATE v57farg1, v5e0_0

}

function 0x65f(v65farg0) private {
    Begin block 0x65f
    prev=[], succ=[0x680, 0x684]
    =================================
    0x660: v660(0x1) = CONST 
    0x662: v662(0xa0) = CONST 
    0x664: v664(0x2) = CONST 
    0x666: v666(0x10000000000000000000000000000000000000000) = EXP v664(0x2), v662(0xa0)
    0x667: v667(0xffffffffffffffffffffffffffffffffffffffff) = SUB v666(0x10000000000000000000000000000000000000000), v660(0x1)
    0x668: v668 = CALLER 
    0x669: v669 = AND v668, v667(0xffffffffffffffffffffffffffffffffffffffff)
    0x66a: v66a(0x0) = CONST 
    0x66e: MSTORE v66a(0x0), v669
    0x66f: v66f(0x2) = CONST 
    0x671: v671(0x20) = CONST 
    0x673: MSTORE v671(0x20), v66f(0x2)
    0x674: v674(0x40) = CONST 
    0x677: v677 = SHA3 v66a(0x0), v674(0x40)
    0x678: v678 = SLOAD v677
    0x67b: v67b = GT v678, v66a(0x0)
    0x67c: v67c(0x684) = CONST 
    0x67f: JUMPI v67c(0x684), v67b

    Begin block 0x680
    prev=[0x65f], succ=[]
    =================================
    0x680: v680(0x0) = CONST 
    0x683: REVERT v680(0x0), v680(0x0)

    Begin block 0x684
    prev=[0x65f], succ=[0x6c9, 0x7045]
    =================================
    0x686: v686(0x1) = CONST 
    0x688: v688(0xa0) = CONST 
    0x68a: v68a(0x2) = CONST 
    0x68c: v68c(0x10000000000000000000000000000000000000000) = EXP v68a(0x2), v688(0xa0)
    0x68d: v68d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68c(0x10000000000000000000000000000000000000000), v686(0x1)
    0x68e: v68e = CALLER 
    0x68f: v68f = AND v68e, v68d(0xffffffffffffffffffffffffffffffffffffffff)
    0x690: v690(0x0) = CONST 
    0x694: MSTORE v690(0x0), v68f
    0x695: v695(0x2) = CONST 
    0x697: v697(0x20) = CONST 
    0x699: MSTORE v697(0x20), v695(0x2)
    0x69a: v69a(0x40) = CONST 
    0x69e: v69e = SHA3 v690(0x0), v69a(0x40)
    0x6a0: v6a0 = SLOAD v69e
    0x6a3: SSTORE v69e, v690(0x0)
    0x6a8: v6a8 = ISZERO v6a0
    0x6a9: v6a9(0x8fc) = CONST 
    0x6ac: v6ac = MUL v6a9(0x8fc), v6a8
    0x6b0: v6b0 = MLOAD v69a(0x40)
    0x6b1: v6b1(0x0) = CONST 
    0x6b3: v6b3(0x40) = CONST 
    0x6b5: v6b5 = MLOAD v6b3(0x40)
    0x6b8: v6b8 = SUB v6b0, v6b5
    0x6bd: v6bd = CALL v6ac, v68f, v6a0, v6b5, v6b8, v6b5, v6b1(0x0)
    0x6c3: v6c3 = ISZERO v6bd
    0x6c4: v6c4 = ISZERO v6c3
    0x6c5: v6c5(0x7045) = CONST 
    0x6c8: JUMPI v6c5(0x7045), v6c4

    Begin block 0x6c9
    prev=[0x684], succ=[]
    =================================
    0x6c9: v6c9(0x0) = CONST 
    0x6cc: REVERT v6c9(0x0), v6c9(0x0)

    Begin block 0x7045
    prev=[0x684], succ=[]
    =================================
    0x7047: RETURNPRIVATE v65farg0

}

function 0x6cd(v6cdarg0, v6cdarg1, v6cdarg2) private {
    Begin block 0x6cd
    prev=[], succ=[0x6da, 0x6db]
    =================================
    0x6ce: v6ce(0x0) = CONST 
    0x6d4: v6d4 = ISZERO v6cdarg0
    0x6d5: v6d5 = ISZERO v6d4
    0x6d6: v6d6(0x6db) = CONST 
    0x6d9: JUMPI v6d6(0x6db), v6d5

    Begin block 0x6da
    prev=[0x6cd], succ=[]
    =================================
    0x6da: THROW 

    Begin block 0x6db
    prev=[0x6cd], succ=[0x70d9]
    =================================
    0x6dc: v6dc = DIV v6cdarg1, v6cdarg0
    0x36b8: v36b8(0x70d9) = CONST 
    0x36d8: JUMP v36b8(0x70d9)

    Begin block 0x70d9
    prev=[0x6db], succ=[]
    =================================
    0x70df: RETURNPRIVATE v6cdarg2, v6dc

}

function 0x6e9(v6e9arg0, v6e9arg1, v6e9arg2) private {
    Begin block 0x6e9
    prev=[], succ=[0x6f4, 0x6f5]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ee: v6ee = GT v6e9arg0, v6e9arg1
    0x6ef: v6ef = ISZERO v6ee
    0x6f0: v6f0(0x6f5) = CONST 
    0x6f3: JUMPI v6f0(0x6f5), v6ef

    Begin block 0x6f4
    prev=[0x6e9], succ=[]
    =================================
    0x6f4: THROW 

    Begin block 0x6f5
    prev=[0x6e9], succ=[]
    =================================
    0x6f8: v6f8 = SUB v6e9arg1, v6e9arg0
    0x6fa: RETURNPRIVATE v6e9arg2, v6f8

}

function 0x6fb(v6fbarg0, v6fbarg1, v6fbarg2) private {
    Begin block 0x6fb
    prev=[], succ=[0x709, 0x7067]
    =================================
    0x6fc: v6fc(0x0) = CONST 
    0x700: v700 = ADD v6fbarg0, v6fbarg1
    0x703: v703 = LT v700, v6fbarg1
    0x704: v704 = ISZERO v703
    0x705: v705(0x7067) = CONST 
    0x708: JUMPI v705(0x7067), v704

    Begin block 0x709
    prev=[0x6fb], succ=[]
    =================================
    0x709: THROW 

    Begin block 0x7067
    prev=[0x6fb], succ=[]
    =================================
    0x706d: RETURNPRIVATE v6fbarg2, v700

}

function 0x70a(v70aarg0, v70aarg1, v70aarg2) private {
    Begin block 0x70a
    prev=[], succ=[0x715, 0x71d]
    =================================
    0x70b: v70b(0x0) = CONST 
    0x70f: v70f = ISZERO v70aarg1
    0x710: v710 = ISZERO v70f
    0x711: v711(0x71d) = CONST 
    0x714: JUMPI v711(0x71d), v710

    Begin block 0x715
    prev=[0x70a], succ=[0x708d]
    =================================
    0x715: v715(0x0) = CONST 
    0x719: v719(0x708d) = CONST 
    0x71c: JUMP v719(0x708d)

    Begin block 0x708d
    prev=[0x715], succ=[]
    =================================
    0x7093: RETURNPRIVATE v70aarg2, v715(0x0)

    Begin block 0x71d
    prev=[0x70a], succ=[0x72c, 0x72d]
    =================================
    0x721: v721 = MUL v70aarg0, v70aarg1
    0x726: v726 = ISZERO v70aarg1
    0x727: v727 = ISZERO v726
    0x728: v728(0x72d) = CONST 
    0x72b: JUMPI v728(0x72d), v727

    Begin block 0x72c
    prev=[0x71d], succ=[]
    =================================
    0x72c: THROW 

    Begin block 0x72d
    prev=[0x71d], succ=[0x734, 0x70b3]
    =================================
    0x72e: v72e = DIV v721, v70aarg1
    0x72f: v72f = EQ v72e, v70aarg0
    0x730: v730(0x70b3) = CONST 
    0x733: JUMPI v730(0x70b3), v72f

    Begin block 0x734
    prev=[0x72d], succ=[]
    =================================
    0x734: THROW 

    Begin block 0x70b3
    prev=[0x72d], succ=[]
    =================================
    0x70b9: RETURNPRIVATE v70aarg2, v721

}

function fallback()() public {
    Begin block 0xc4
    prev=[], succ=[]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc8: REVERT vc5(0x0), vc5(0x0)

}

function divestETH()() public {
    Begin block 0xc9
    prev=[], succ=[0xd0, 0xd4]
    =================================
    0xca: vca = CALLVALUE 
    0xcb: vcb = ISZERO vca
    0xcc: vcc(0xd4) = CONST 
    0xcf: JUMPI vcc(0xd4), vcb

    Begin block 0xd0
    prev=[0xc9], succ=[]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd3: REVERT vd0(0x0), vd0(0x0)

    Begin block 0xd4
    prev=[0xc9], succ=[0x6dd0]
    =================================
    0xd5: vd5(0x6dd0) = CONST 
    0xd8: vd8(0x205) = CONST 
    0xdb: CALLPRIVATE vd8(0x205), vd5(0x6dd0)

    Begin block 0x6dd0
    prev=[0xd4], succ=[]
    =================================
    0x6dd1: STOP 

}

function getBalance()() public {
    Begin block 0xde
    prev=[], succ=[0xe5, 0xe9]
    =================================
    0xdf: vdf = CALLVALUE 
    0xe0: ve0 = ISZERO vdf
    0xe1: ve1(0xe9) = CONST 
    0xe4: JUMPI ve1(0xe9), ve0

    Begin block 0xe5
    prev=[0xde], succ=[]
    =================================
    0xe5: ve5(0x0) = CONST 
    0xe8: REVERT ve5(0x0), ve5(0x0)

    Begin block 0xe9
    prev=[0xde], succ=[0x2ba]
    =================================
    0xea: vea(0x6df1) = CONST 
    0xed: ved(0x2ba) = CONST 
    0xf0: JUMP ved(0x2ba)

    Begin block 0x2ba
    prev=[0xe9], succ=[0x6df1]
    =================================
    0x2bb: v2bb(0x1) = CONST 
    0x2bd: v2bd(0xa0) = CONST 
    0x2bf: v2bf(0x2) = CONST 
    0x2c1: v2c1(0x10000000000000000000000000000000000000000) = EXP v2bf(0x2), v2bd(0xa0)
    0x2c2: v2c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c1(0x10000000000000000000000000000000000000000), v2bb(0x1)
    0x2c3: v2c3 = ADDRESS 
    0x2c4: v2c4 = AND v2c3, v2c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c5: v2c5 = BALANCE v2c4
    0x2c7: JUMP vea(0x6df1)

    Begin block 0x6df1
    prev=[0x2ba], succ=[]
    =================================
    0x6df2: v6df2(0x40) = CONST 
    0x6df4: v6df4 = MLOAD v6df2(0x40)
    0x6df7: MSTORE v6df4, v2c5
    0x6df8: v6df8(0x20) = CONST 
    0x6dfa: v6dfa = ADD v6df8(0x20), v6df4
    0x6dfb: v6dfb(0x40) = CONST 
    0x6dfd: v6dfd = MLOAD v6dfb(0x40)
    0x6e00: v6e00 = SUB v6dfa, v6dfd
    0x6e02: RETURN v6dfd, v6e00

}

