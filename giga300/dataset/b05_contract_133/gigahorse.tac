// ---- Gigahorse recovered facts ----
// Contract: b05_contract_133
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
    prev=[], succ=[0xd, 0x16c46]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xe046: ve046(0x16c46) = CONST 
    0xe066: JUMPI ve046(0x16c46), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x17646]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x1054d657) = CONST 
    0x3b: v3b = EQ v34, v35(0x1054d657)
    0xea46: vea46(0x17646) = CONST 
    0xea66: JUMPI vea46(0x17646), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x18046]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0xf446: vf446(0x18046) = CONST 
    0xf466: JUMPI vf446(0x18046), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x18a46]
    =================================
    0x4c: v4c(0x3ccfd60b) = CONST 
    0x51: v51 = EQ v4c(0x3ccfd60b), v34
    0xfe46: vfe46(0x18a46) = CONST 
    0xfe66: JUMPI vfe46(0x18a46), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x19446]
    =================================
    0x57: v57(0x43c6e10d) = CONST 
    0x5c: v5c = EQ v57(0x43c6e10d), v34
    0x10846: v10846(0x19446) = CONST 
    0x10866: JUMPI v10846(0x19446), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x19e46]
    =================================
    0x62: v62(0x5c5f0265) = CONST 
    0x67: v67 = EQ v62(0x5c5f0265), v34
    0x11246: v11246(0x19e46) = CONST 
    0x11266: JUMPI v11246(0x19e46), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1a846]
    =================================
    0x6d: v6d(0x5f3619b1) = CONST 
    0x72: v72 = EQ v6d(0x5f3619b1), v34
    0x11c46: v11c46(0x1a846) = CONST 
    0x11c66: JUMPI v11c46(0x1a846), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1b246]
    =================================
    0x78: v78(0x7a99ba4f) = CONST 
    0x7d: v7d = EQ v78(0x7a99ba4f), v34
    0x12646: v12646(0x1b246) = CONST 
    0x12666: JUMPI v12646(0x1b246), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1bc46]
    =================================
    0x83: v83(0x7be00510) = CONST 
    0x88: v88 = EQ v83(0x7be00510), v34
    0x13046: v13046(0x1bc46) = CONST 
    0x13066: JUMPI v13046(0x1bc46), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1c646]
    =================================
    0x8e: v8e(0xbefc3e2b) = CONST 
    0x93: v93 = EQ v8e(0xbefc3e2b), v34
    0x13a46: v13a46(0x1c646) = CONST 
    0x13a66: JUMPI v13a46(0x1c646), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1d046]
    =================================
    0x99: v99(0xc600e1dc) = CONST 
    0x9e: v9e = EQ v99(0xc600e1dc), v34
    0x14446: v14446(0x1d046) = CONST 
    0x14466: JUMPI v14446(0x1d046), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x1da46]
    =================================
    0xa4: va4(0xd86479df) = CONST 
    0xa9: va9 = EQ va4(0xd86479df), v34
    0x14e46: v14e46(0x1da46) = CONST 
    0x14e66: JUMPI v14e46(0x1da46), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x1e446]
    =================================
    0xaf: vaf(0xe3b61135) = CONST 
    0xb4: vb4 = EQ vaf(0xe3b61135), v34
    0x15846: v15846(0x1e446) = CONST 
    0x15866: JUMPI v15846(0x1e446), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0x16c46, 0x1ee46]
    =================================
    0xba: vba(0xf09dd7c6) = CONST 
    0xbf: vbf = EQ vba(0xf09dd7c6), v34
    0x16246: v16246(0x1ee46) = CONST 
    0x16266: JUMPI v16246(0x1ee46), vbf

    Begin block 0x16c46
    prev=[0x0, 0xb9], succ=[]
    =================================
    0x16c66: v16c66(0xc4) = CONST 
    0x16c86: CALLPRIVATE v16c66(0xc4)

    Begin block 0x1ee46
    prev=[0xb9], succ=[]
    =================================
    0x1ee66: v1ee66(0x1f2) = CONST 
    0x1ee86: CALLPRIVATE v1ee66(0x1f2)

    Begin block 0x1e446
    prev=[0xae], succ=[]
    =================================
    0x1e466: v1e466(0x1df) = CONST 
    0x1e486: CALLPRIVATE v1e466(0x1df)

    Begin block 0x1da46
    prev=[0xa3], succ=[]
    =================================
    0x1da66: v1da66(0x1c0) = CONST 
    0x1da86: CALLPRIVATE v1da66(0x1c0)

    Begin block 0x1d046
    prev=[0x98], succ=[]
    =================================
    0x1d066: v1d066(0x1a1) = CONST 
    0x1d086: CALLPRIVATE v1d066(0x1a1)

    Begin block 0x1c646
    prev=[0x8d], succ=[]
    =================================
    0x1c666: v1c666(0x18e) = CONST 
    0x1c686: CALLPRIVATE v1c666(0x18e)

    Begin block 0x1bc46
    prev=[0x82], succ=[]
    =================================
    0x1bc66: v1bc66(0x16f) = CONST 
    0x1bc86: CALLPRIVATE v1bc66(0x16f)

    Begin block 0x1b246
    prev=[0x77], succ=[]
    =================================
    0x1b266: v1b266(0x15b) = CONST 
    0x1b286: CALLPRIVATE v1b266(0x15b)

    Begin block 0x1a846
    prev=[0x6c], succ=[]
    =================================
    0x1a866: v1a866(0x148) = CONST 
    0x1a886: CALLPRIVATE v1a866(0x148)

    Begin block 0x19e46
    prev=[0x61], succ=[]
    =================================
    0x19e66: v19e66(0x129) = CONST 
    0x19e86: CALLPRIVATE v19e66(0x129)

    Begin block 0x19446
    prev=[0x56], succ=[]
    =================================
    0x19466: v19466(0x116) = CONST 
    0x19486: CALLPRIVATE v19466(0x116)

    Begin block 0x18a46
    prev=[0x4b], succ=[]
    =================================
    0x18a66: v18a66(0x103) = CONST 
    0x18a86: CALLPRIVATE v18a66(0x103)

    Begin block 0x18046
    prev=[0x40], succ=[]
    =================================
    0x18066: v18066(0xde) = CONST 
    0x18086: CALLPRIVATE v18066(0xde)

    Begin block 0x17646
    prev=[0xd], succ=[]
    =================================
    0x17666: v17666(0xc9) = CONST 
    0x17686: CALLPRIVATE v17666(0xc9)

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
    prev=[0x103], succ=[0x6d56]
    =================================
    0x10f: v10f(0x6d56) = CONST 
    0x112: v112(0x2c8) = CONST 
    0x115: CALLPRIVATE v112(0x2c8), v10f(0x6d56)

    Begin block 0x6d56
    prev=[0x10e], succ=[]
    =================================
    0x6d57: STOP 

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
    0x122: v122(0x6d77) = CONST 
    0x125: v125(0x329) = CONST 
    0x128: JUMP v125(0x329)

    Begin block 0x329
    prev=[0x121], succ=[0x6d77]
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
    0x344: JUMP v122(0x6d77)

    Begin block 0x6d77
    prev=[0x329], succ=[]
    =================================
    0x6d78: v6d78(0x40) = CONST 
    0x6d7a: v6d7a = MLOAD v6d78(0x40)
    0x6d7d: MSTORE v6d7a, v342
    0x6d7e: v6d7e(0x20) = CONST 
    0x6d80: v6d80 = ADD v6d7e(0x20), v6d7a
    0x6d81: v6d81(0x40) = CONST 
    0x6d83: v6d83 = MLOAD v6d81(0x40)
    0x6d86: v6d86 = SUB v6d80, v6d83
    0x6d88: RETURN v6d83, v6d86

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
    0x135: v135(0x6da8) = CONST 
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
    prev=[0x134], succ=[0x6da8]
    =================================
    0x346: v346(0x2) = CONST 
    0x348: v348(0x20) = CONST 
    0x34a: MSTORE v348(0x20), v346(0x2)
    0x34b: v34b(0x0) = CONST 
    0x34f: MSTORE v34b(0x0), v143
    0x350: v350(0x40) = CONST 
    0x353: v353 = SHA3 v34b(0x0), v350(0x40)
    0x354: v354 = SLOAD v353
    0x356: JUMP v135(0x6da8)

    Begin block 0x6da8
    prev=[0x345], succ=[]
    =================================
    0x6da9: v6da9(0x40) = CONST 
    0x6dab: v6dab = MLOAD v6da9(0x40)
    0x6dae: MSTORE v6dab, v354
    0x6daf: v6daf(0x20) = CONST 
    0x6db1: v6db1 = ADD v6daf(0x20), v6dab
    0x6db2: v6db2(0x40) = CONST 
    0x6db4: v6db4 = MLOAD v6db2(0x40)
    0x6db7: v6db7 = SUB v6db1, v6db4
    0x6db9: RETURN v6db4, v6db7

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
    prev=[0x148], succ=[0x6dd9]
    =================================
    0x154: v154(0x6dd9) = CONST 
    0x157: v157(0x357) = CONST 
    0x15a: v15a_0 = CALLPRIVATE v157(0x357), v154(0x6dd9)

    Begin block 0x6dd9
    prev=[0x153], succ=[]
    =================================
    0x6dda: v6dda(0x40) = CONST 
    0x6ddc: v6ddc = MLOAD v6dda(0x40)
    0x6ddf: MSTORE v6ddc, v15a_0
    0x6de0: v6de0(0x20) = CONST 
    0x6de2: v6de2 = ADD v6de0(0x20), v6ddc
    0x6de3: v6de3(0x40) = CONST 
    0x6de5: v6de5 = MLOAD v6de3(0x40)
    0x6de8: v6de8 = SUB v6de2, v6de5
    0x6dea: RETURN v6de5, v6de8

}

function investETH(address)() public {
    Begin block 0x15b
    prev=[], succ=[0x367]
    =================================
    0x15c: v15c(0x6e0a) = CONST 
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
    0x386: v386(0x556) = CONST 
    0x389: v389_0 = CALLPRIVATE v386(0x556), v385, v382(0x38a)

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
    0x395: v395(0x556) = CONST 
    0x398: v398_0 = CALLPRIVATE v395(0x556), v394, v391(0x399)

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
    0x3e9: v3e9(0xa) = CONST 
    0x3eb: v3eb(0x6a4) = CONST 
    0x3ee: v3ee_0 = CALLPRIVATE v3eb(0x6a4), v3e9(0xa), v3e2, v3e5(0x3ef)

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
    0xe52: ve52(0x41d) = CONST 
    0xe72: JUMP ve52(0x41d)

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
    0x1852: v1852(0x437) = CONST 
    0x1872: JUMP v1852(0x437)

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
    0x2252: v2252(0x451) = CONST 
    0x2272: JUMP v2252(0x451)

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
    0x475: v475(0x6d2) = CONST 
    0x478: v478_0 = CALLPRIVATE v475(0x6d2), v3ee_0, v46f, v470(0x479)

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
    0x2c52: v2c52(0x493) = CONST 
    0x2c72: JUMP v2c52(0x493)

    Begin block 0x493
    prev=[0x451, 0x479], succ=[0x49e]
    =================================
    0x494: v494(0x49e) = CONST 
    0x498: v498(0x28) = CONST 
    0x49a: v49a(0x6a4) = CONST 
    0x49d: v49d_0 = CALLPRIVATE v49a(0x6a4), v498(0x28), v3e2, v494(0x49e)

    Begin block 0x49e
    prev=[0x493], succ=[0x4c4]
    =================================
    0x49f: v49f(0x3) = CONST 
    0x4a1: v4a1 = SLOAD v49f(0x3)
    0x4a2: v4a2(0x1) = CONST 
    0x4a4: v4a4(0xa0) = CONST 
    0x4a6: v4a6(0x2) = CONST 
    0x4a8: v4a8(0x10000000000000000000000000000000000000000) = EXP v4a6(0x2), v4a4(0xa0)
    0x4a9: v4a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a8(0x10000000000000000000000000000000000000000), v4a2(0x1)
    0x4aa: v4aa = AND v4a9(0xffffffffffffffffffffffffffffffffffffffff), v4a1
    0x4ab: v4ab(0x0) = CONST 
    0x4af: MSTORE v4ab(0x0), v4aa
    0x4b0: v4b0(0x2) = CONST 
    0x4b2: v4b2(0x20) = CONST 
    0x4b4: MSTORE v4b2(0x20), v4b0(0x2)
    0x4b5: v4b5(0x40) = CONST 
    0x4b8: v4b8 = SHA3 v4ab(0x0), v4b5(0x40)
    0x4b9: SSTORE v4b8, v49d_0
    0x4ba: v4ba(0x4c4) = CONST 
    0x4be: v4be(0x28) = CONST 
    0x4c0: v4c0(0x6a4) = CONST 
    0x4c3: v4c3_0 = CALLPRIVATE v4c0(0x6a4), v4be(0x28), v3e2, v4ba(0x4c4)

    Begin block 0x4c4
    prev=[0x49e], succ=[0x4fd]
    =================================
    0x4c5: v4c5(0x4) = CONST 
    0x4c7: v4c7 = SLOAD v4c5(0x4)
    0x4c8: v4c8(0x1) = CONST 
    0x4ca: v4ca(0xa0) = CONST 
    0x4cc: v4cc(0x2) = CONST 
    0x4ce: v4ce(0x10000000000000000000000000000000000000000) = EXP v4cc(0x2), v4ca(0xa0)
    0x4cf: v4cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ce(0x10000000000000000000000000000000000000000), v4c8(0x1)
    0x4d2: v4d2 = AND v4cf(0xffffffffffffffffffffffffffffffffffffffff), v4c7
    0x4d3: v4d3(0x0) = CONST 
    0x4d7: MSTORE v4d3(0x0), v4d2
    0x4d8: v4d8(0x2) = CONST 
    0x4da: v4da(0x20) = CONST 
    0x4de: MSTORE v4da(0x20), v4d8(0x2)
    0x4df: v4df(0x40) = CONST 
    0x4e3: v4e3 = SHA3 v4d3(0x0), v4df(0x40)
    0x4e7: SSTORE v4e3, v4c3_0
    0x4e8: v4e8 = CALLER 
    0x4eb: v4eb = AND v4cf(0xffffffffffffffffffffffffffffffffffffffff), v4e8
    0x4ed: MSTORE v4d3(0x0), v4eb
    0x4f1: MSTORE v4da(0x20), v4d3(0x0)
    0x4f2: v4f2 = SHA3 v4d3(0x0), v4df(0x40)
    0x4f3: v4f3 = SLOAD v4f2
    0x4f4: v4f4(0x4fd) = CONST 
    0x4f9: v4f9(0x6d2) = CONST 
    0x4fc: v4fc_0 = CALLPRIVATE v4f9(0x6d2), v3e2, v4f3, v4f4(0x4fd)

    Begin block 0x4fd
    prev=[0x4c4], succ=[0x6e0a]
    =================================
    0x4fe: v4fe(0x1) = CONST 
    0x500: v500(0xa0) = CONST 
    0x502: v502(0x2) = CONST 
    0x504: v504(0x10000000000000000000000000000000000000000) = EXP v502(0x2), v500(0xa0)
    0x505: v505(0xffffffffffffffffffffffffffffffffffffffff) = SUB v504(0x10000000000000000000000000000000000000000), v4fe(0x1)
    0x506: v506 = CALLER 
    0x507: v507 = AND v506, v505(0xffffffffffffffffffffffffffffffffffffffff)
    0x508: v508(0x0) = CONST 
    0x50c: MSTORE v508(0x0), v507
    0x50d: v50d(0x20) = CONST 
    0x511: MSTORE v50d(0x20), v508(0x0)
    0x512: v512(0x40) = CONST 
    0x516: v516 = SHA3 v508(0x0), v512(0x40)
    0x51a: SSTORE v516, v4fc_0
    0x51b: v51b(0x1) = CONST 
    0x51e: MSTORE v50d(0x20), v51b(0x1)
    0x51f: v51f = SHA3 v508(0x0), v512(0x40)
    0x520: v520 = TIMESTAMP 
    0x522: SSTORE v51f, v520
    0x527: JUMP v15c(0x6e0a)

    Begin block 0x6e0a
    prev=[0x4fd], succ=[]
    =================================
    0x6e0b: STOP 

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
    prev=[0x16f], succ=[0x528]
    =================================
    0x17b: v17b(0x6e2b) = CONST 
    0x17e: v17e(0x1) = CONST 
    0x180: v180(0xa0) = CONST 
    0x182: v182(0x2) = CONST 
    0x184: v184(0x10000000000000000000000000000000000000000) = EXP v182(0x2), v180(0xa0)
    0x185: v185(0xffffffffffffffffffffffffffffffffffffffff) = SUB v184(0x10000000000000000000000000000000000000000), v17e(0x1)
    0x186: v186(0x4) = CONST 
    0x188: v188 = CALLDATALOAD v186(0x4)
    0x189: v189 = AND v188, v185(0xffffffffffffffffffffffffffffffffffffffff)
    0x18a: v18a(0x528) = CONST 
    0x18d: JUMP v18a(0x528)

    Begin block 0x528
    prev=[0x17a], succ=[0x6e2b]
    =================================
    0x529: v529(0x1) = CONST 
    0x52b: v52b(0x20) = CONST 
    0x52d: MSTORE v52b(0x20), v529(0x1)
    0x52e: v52e(0x0) = CONST 
    0x532: MSTORE v52e(0x0), v189
    0x533: v533(0x40) = CONST 
    0x536: v536 = SHA3 v52e(0x0), v533(0x40)
    0x537: v537 = SLOAD v536
    0x539: JUMP v17b(0x6e2b)

    Begin block 0x6e2b
    prev=[0x528], succ=[]
    =================================
    0x6e2c: v6e2c(0x40) = CONST 
    0x6e2e: v6e2e = MLOAD v6e2c(0x40)
    0x6e31: MSTORE v6e2e, v537
    0x6e32: v6e32(0x20) = CONST 
    0x6e34: v6e34 = ADD v6e32(0x20), v6e2e
    0x6e35: v6e35(0x40) = CONST 
    0x6e37: v6e37 = MLOAD v6e35(0x40)
    0x6e3a: v6e3a = SUB v6e34, v6e37
    0x6e3c: RETURN v6e37, v6e3a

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
    prev=[0x18e], succ=[0x53a]
    =================================
    0x19a: v19a(0x6e5c) = CONST 
    0x19d: v19d(0x53a) = CONST 
    0x1a0: JUMP v19d(0x53a)

    Begin block 0x53a
    prev=[0x199], succ=[0x6e5c]
    =================================
    0x53b: v53b(0x1) = CONST 
    0x53d: v53d(0xa0) = CONST 
    0x53f: v53f(0x2) = CONST 
    0x541: v541(0x10000000000000000000000000000000000000000) = EXP v53f(0x2), v53d(0xa0)
    0x542: v542(0xffffffffffffffffffffffffffffffffffffffff) = SUB v541(0x10000000000000000000000000000000000000000), v53b(0x1)
    0x543: v543 = CALLER 
    0x544: v544 = AND v543, v542(0xffffffffffffffffffffffffffffffffffffffff)
    0x545: v545(0x0) = CONST 
    0x549: MSTORE v545(0x0), v544
    0x54a: v54a(0x20) = CONST 
    0x54e: MSTORE v54a(0x20), v545(0x0)
    0x54f: v54f(0x40) = CONST 
    0x552: v552 = SHA3 v545(0x0), v54f(0x40)
    0x553: v553 = SLOAD v552
    0x555: JUMP v19a(0x6e5c)

    Begin block 0x6e5c
    prev=[0x53a], succ=[]
    =================================
    0x6e5d: v6e5d(0x40) = CONST 
    0x6e5f: v6e5f = MLOAD v6e5d(0x40)
    0x6e62: MSTORE v6e5f, v553
    0x6e63: v6e63(0x20) = CONST 
    0x6e65: v6e65 = ADD v6e63(0x20), v6e5f
    0x6e66: v6e66(0x40) = CONST 
    0x6e68: v6e68 = MLOAD v6e66(0x40)
    0x6e6b: v6e6b = SUB v6e65, v6e68
    0x6e6d: RETURN v6e68, v6e6b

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
    prev=[0x1a1], succ=[0x6e8d]
    =================================
    0x1ad: v1ad(0x6e8d) = CONST 
    0x1b0: v1b0(0x1) = CONST 
    0x1b2: v1b2(0xa0) = CONST 
    0x1b4: v1b4(0x2) = CONST 
    0x1b6: v1b6(0x10000000000000000000000000000000000000000) = EXP v1b4(0x2), v1b2(0xa0)
    0x1b7: v1b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b6(0x10000000000000000000000000000000000000000), v1b0(0x1)
    0x1b8: v1b8(0x4) = CONST 
    0x1ba: v1ba = CALLDATALOAD v1b8(0x4)
    0x1bb: v1bb = AND v1ba, v1b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bc: v1bc(0x556) = CONST 
    0x1bf: v1bf_0 = CALLPRIVATE v1bc(0x556), v1bb, v1ad(0x6e8d)

    Begin block 0x6e8d
    prev=[0x1ac], succ=[]
    =================================
    0x6e8e: v6e8e(0x40) = CONST 
    0x6e90: v6e90 = MLOAD v6e8e(0x40)
    0x6e93: MSTORE v6e90, v1bf_0
    0x6e94: v6e94(0x20) = CONST 
    0x6e96: v6e96 = ADD v6e94(0x20), v6e90
    0x6e97: v6e97(0x40) = CONST 
    0x6e99: v6e99 = MLOAD v6e97(0x40)
    0x6e9c: v6e9c = SUB v6e96, v6e99
    0x6e9e: RETURN v6e99, v6e9c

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
    prev=[0x1c0], succ=[0x5bf]
    =================================
    0x1cc: v1cc(0x6ebe) = CONST 
    0x1cf: v1cf(0x1) = CONST 
    0x1d1: v1d1(0xa0) = CONST 
    0x1d3: v1d3(0x2) = CONST 
    0x1d5: v1d5(0x10000000000000000000000000000000000000000) = EXP v1d3(0x2), v1d1(0xa0)
    0x1d6: v1d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d5(0x10000000000000000000000000000000000000000), v1cf(0x1)
    0x1d7: v1d7(0x4) = CONST 
    0x1d9: v1d9 = CALLDATALOAD v1d7(0x4)
    0x1da: v1da = AND v1d9, v1d6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1db: v1db(0x5bf) = CONST 
    0x1de: JUMP v1db(0x5bf)

    Begin block 0x5bf
    prev=[0x1cb], succ=[0x6ebe]
    =================================
    0x5c0: v5c0(0x0) = CONST 
    0x5c2: v5c2(0x20) = CONST 
    0x5c6: MSTORE v5c2(0x20), v5c0(0x0)
    0x5c9: MSTORE v5c0(0x0), v1da
    0x5ca: v5ca(0x40) = CONST 
    0x5cd: v5cd = SHA3 v5c0(0x0), v5ca(0x40)
    0x5ce: v5ce = SLOAD v5cd
    0x5d0: JUMP v1cc(0x6ebe)

    Begin block 0x6ebe
    prev=[0x5bf], succ=[]
    =================================
    0x6ebf: v6ebf(0x40) = CONST 
    0x6ec1: v6ec1 = MLOAD v6ebf(0x40)
    0x6ec4: MSTORE v6ec1, v5ce
    0x6ec5: v6ec5(0x20) = CONST 
    0x6ec7: v6ec7 = ADD v6ec5(0x20), v6ec1
    0x6ec8: v6ec8(0x40) = CONST 
    0x6eca: v6eca = MLOAD v6ec8(0x40)
    0x6ecd: v6ecd = SUB v6ec7, v6eca
    0x6ecf: RETURN v6eca, v6ecd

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
    prev=[0x1df], succ=[0x5d1]
    =================================
    0x1eb: v1eb(0x6eef) = CONST 
    0x1ee: v1ee(0x5d1) = CONST 
    0x1f1: JUMP v1ee(0x5d1)

    Begin block 0x5d1
    prev=[0x1ea], succ=[0x5dc]
    =================================
    0x5d2: v5d2(0x0) = CONST 
    0x5d4: v5d4(0x5dc) = CONST 
    0x5d7: v5d7 = CALLER 
    0x5d8: v5d8(0x556) = CONST 
    0x5db: v5db_0 = CALLPRIVATE v5d8(0x556), v5d7, v5d4(0x5dc)

    Begin block 0x5dc
    prev=[0x5d1], succ=[0x5e7, 0x5eb]
    =================================
    0x5df: v5df(0x0) = CONST 
    0x5e2: v5e2 = GT v5db_0, v5df(0x0)
    0x5e3: v5e3(0x5eb) = CONST 
    0x5e6: JUMPI v5e3(0x5eb), v5e2

    Begin block 0x5e7
    prev=[0x5dc], succ=[]
    =================================
    0x5e7: v5e7(0x0) = CONST 
    0x5ea: REVERT v5e7(0x0), v5e7(0x0)

    Begin block 0x5eb
    prev=[0x5dc], succ=[0x61a]
    =================================
    0x5ec: v5ec(0x1) = CONST 
    0x5ee: v5ee(0xa0) = CONST 
    0x5f0: v5f0(0x2) = CONST 
    0x5f2: v5f2(0x10000000000000000000000000000000000000000) = EXP v5f0(0x2), v5ee(0xa0)
    0x5f3: v5f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f2(0x10000000000000000000000000000000000000000), v5ec(0x1)
    0x5f4: v5f4 = CALLER 
    0x5f5: v5f5 = AND v5f4, v5f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f6: v5f6(0x0) = CONST 
    0x5fa: MSTORE v5f6(0x0), v5f5
    0x5fb: v5fb(0x1) = CONST 
    0x5fd: v5fd(0x20) = CONST 
    0x601: MSTORE v5fd(0x20), v5fb(0x1)
    0x602: v602(0x40) = CONST 
    0x606: v606 = SHA3 v5f6(0x0), v602(0x40)
    0x607: v607 = TIMESTAMP 
    0x609: SSTORE v606, v607
    0x60d: MSTORE v5fd(0x20), v5f6(0x0)
    0x60f: v60f = SHA3 v5f6(0x0), v602(0x40)
    0x610: v610 = SLOAD v60f
    0x611: v611(0x61a) = CONST 
    0x616: v616(0x6d2) = CONST 
    0x619: v619_0 = CALLPRIVATE v616(0x6d2), v5db_0, v610, v611(0x61a)

    Begin block 0x61a
    prev=[0x5eb], succ=[0x6eef]
    =================================
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0xa0) = CONST 
    0x61f: v61f(0x2) = CONST 
    0x621: v621(0x10000000000000000000000000000000000000000) = EXP v61f(0x2), v61d(0xa0)
    0x622: v622(0xffffffffffffffffffffffffffffffffffffffff) = SUB v621(0x10000000000000000000000000000000000000000), v61b(0x1)
    0x623: v623 = CALLER 
    0x624: v624 = AND v623, v622(0xffffffffffffffffffffffffffffffffffffffff)
    0x625: v625(0x0) = CONST 
    0x629: MSTORE v625(0x0), v624
    0x62a: v62a(0x20) = CONST 
    0x62e: MSTORE v62a(0x20), v625(0x0)
    0x62f: v62f(0x40) = CONST 
    0x632: v632 = SHA3 v625(0x0), v62f(0x40)
    0x633: SSTORE v632, v619_0
    0x635: JUMP v1eb(0x6eef)

    Begin block 0x6eef
    prev=[0x61a], succ=[]
    =================================
    0x6ef0: STOP 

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
    prev=[0x1f2], succ=[0x6f10]
    =================================
    0x1fe: v1fe(0x6f10) = CONST 
    0x201: v201(0x636) = CONST 
    0x204: CALLPRIVATE v201(0x636), v1fe(0x6f10)

    Begin block 0x6f10
    prev=[0x1fd], succ=[]
    =================================
    0x6f11: STOP 

}

function 0x205(v205arg0) private {
    Begin block 0x205
    prev=[], succ=[0x214]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: v209(0x0) = CONST 
    0x20c: v20c(0x214) = CONST 
    0x20f: v20f = CALLER 
    0x210: v210(0x556) = CONST 
    0x213: v213_0 = CALLPRIVATE v210(0x556), v20f, v20c(0x214)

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
    0x243: v243(0x2) = CONST 
    0x245: v245(0x6a4) = CONST 
    0x248: v248_0 = CALLPRIVATE v245(0x6a4), v243(0x2), v239, v23f(0x249)

    Begin block 0x249
    prev=[0x214], succ=[0x255]
    =================================
    0x24c: v24c(0x255) = CONST 
    0x251: v251(0x6c0) = CONST 
    0x254: v254_0 = CALLPRIVATE v251(0x6c0), v248_0, v239, v24c(0x255)

    Begin block 0x255
    prev=[0x249], succ=[0x261]
    =================================
    0x258: v258(0x261) = CONST 
    0x25d: v25d(0x6d2) = CONST 
    0x260: v260_0 = CALLPRIVATE v25d(0x6d2), v213_0, v254_0, v258(0x261)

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
    0x2cf: v2cf(0x556) = CONST 
    0x2d2: v2d2_0 = CALLPRIVATE v2cf(0x556), v2ce, v2cb(0x2d3)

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
    prev=[0x2d3], succ=[0x322, 0x6f31]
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
    0x31e: v31e(0x6f31) = CONST 
    0x321: JUMPI v31e(0x6f31), v31d

    Begin block 0x322
    prev=[0x2e2], succ=[]
    =================================
    0x322: v322(0x0) = CONST 
    0x325: REVERT v322(0x0), v322(0x0)

    Begin block 0x6f31
    prev=[0x2e2], succ=[]
    =================================
    0x6f33: RETURNPRIVATE v2c8arg0

}

function 0x357(v357arg0) private {
    Begin block 0x357
    prev=[], succ=[0x362]
    =================================
    0x358: v358(0x0) = CONST 
    0x35a: v35a(0x362) = CONST 
    0x35d: v35d = CALLER 
    0x35e: v35e(0x556) = CONST 
    0x361: v361_0 = CALLPRIVATE v35e(0x556), v35d, v35a(0x362)

    Begin block 0x362
    prev=[0x357], succ=[]
    =================================
    0x366: RETURNPRIVATE v357arg0, v361_0

}

function 0x556(v556arg0, v556arg1) private {
    Begin block 0x556
    prev=[], succ=[0x57c]
    =================================
    0x557: v557(0x1) = CONST 
    0x559: v559(0xa0) = CONST 
    0x55b: v55b(0x2) = CONST 
    0x55d: v55d(0x10000000000000000000000000000000000000000) = EXP v55b(0x2), v559(0xa0)
    0x55e: v55e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55d(0x10000000000000000000000000000000000000000), v557(0x1)
    0x560: v560 = AND v556arg0, v55e(0xffffffffffffffffffffffffffffffffffffffff)
    0x561: v561(0x0) = CONST 
    0x565: MSTORE v561(0x0), v560
    0x566: v566(0x1) = CONST 
    0x568: v568(0x20) = CONST 
    0x56a: MSTORE v568(0x20), v566(0x1)
    0x56b: v56b(0x40) = CONST 
    0x56e: v56e = SHA3 v561(0x0), v56b(0x40)
    0x56f: v56f = SLOAD v56e
    0x572: v572(0x57c) = CONST 
    0x576: v576 = TIMESTAMP 
    0x578: v578(0x6c0) = CONST 
    0x57b: v57b_0 = CALLPRIVATE v578(0x6c0), v56f, v576, v572(0x57c)

    Begin block 0x57c
    prev=[0x556], succ=[0x5af]
    =================================
    0x57f: v57f(0x6f53) = CONST 
    0x582: v582(0x5af) = CONST 
    0x586: v586(0x0) = CONST 
    0x58a: v58a(0x1) = CONST 
    0x58c: v58c(0xa0) = CONST 
    0x58e: v58e(0x2) = CONST 
    0x590: v590(0x10000000000000000000000000000000000000000) = EXP v58e(0x2), v58c(0xa0)
    0x591: v591(0xffffffffffffffffffffffffffffffffffffffff) = SUB v590(0x10000000000000000000000000000000000000000), v58a(0x1)
    0x592: v592 = AND v591(0xffffffffffffffffffffffffffffffffffffffff), v556arg0
    0x593: v593(0x1) = CONST 
    0x595: v595(0xa0) = CONST 
    0x597: v597(0x2) = CONST 
    0x599: v599(0x10000000000000000000000000000000000000000) = EXP v597(0x2), v595(0xa0)
    0x59a: v59a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v599(0x10000000000000000000000000000000000000000), v593(0x1)
    0x59b: v59b = AND v59a(0xffffffffffffffffffffffffffffffffffffffff), v592
    0x59d: MSTORE v586(0x0), v59b
    0x59e: v59e(0x20) = CONST 
    0x5a0: v5a0(0x20) = ADD v59e(0x20), v586(0x0)
    0x5a3: MSTORE v5a0(0x20), v586(0x0)
    0x5a4: v5a4(0x20) = CONST 
    0x5a6: v5a6(0x40) = ADD v5a4(0x20), v5a0(0x20)
    0x5a7: v5a7(0x0) = CONST 
    0x5a9: v5a9 = SHA3 v5a7(0x0), v5a6(0x40)
    0x5aa: v5aa = SLOAD v5a9
    0x5ab: v5ab(0x6e1) = CONST 
    0x5ae: v5ae_0 = CALLPRIVATE v5ab(0x6e1), v5aa, v57b_0, v582(0x5af)

    Begin block 0x5af
    prev=[0x57c], succ=[0x6f53]
    =================================
    0x5b0: v5b0(0x278d00) = CONST 
    0x5b4: v5b4(0x6a4) = CONST 
    0x5b7: v5b7_0 = CALLPRIVATE v5b4(0x6a4), v5b0(0x278d00), v5ae_0, v57f(0x6f53)

    Begin block 0x6f53
    prev=[0x5af], succ=[]
    =================================
    0x6f59: RETURNPRIVATE v556arg1, v5b7_0

}

function 0x636(v636arg0) private {
    Begin block 0x636
    prev=[], succ=[0x657, 0x65b]
    =================================
    0x637: v637(0x1) = CONST 
    0x639: v639(0xa0) = CONST 
    0x63b: v63b(0x2) = CONST 
    0x63d: v63d(0x10000000000000000000000000000000000000000) = EXP v63b(0x2), v639(0xa0)
    0x63e: v63e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63d(0x10000000000000000000000000000000000000000), v637(0x1)
    0x63f: v63f = CALLER 
    0x640: v640 = AND v63f, v63e(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0x0) = CONST 
    0x645: MSTORE v641(0x0), v640
    0x646: v646(0x2) = CONST 
    0x648: v648(0x20) = CONST 
    0x64a: MSTORE v648(0x20), v646(0x2)
    0x64b: v64b(0x40) = CONST 
    0x64e: v64e = SHA3 v641(0x0), v64b(0x40)
    0x64f: v64f = SLOAD v64e
    0x652: v652 = GT v64f, v641(0x0)
    0x653: v653(0x65b) = CONST 
    0x656: JUMPI v653(0x65b), v652

    Begin block 0x657
    prev=[0x636], succ=[]
    =================================
    0x657: v657(0x0) = CONST 
    0x65a: REVERT v657(0x0), v657(0x0)

    Begin block 0x65b
    prev=[0x636], succ=[0x6a0, 0x6f79]
    =================================
    0x65d: v65d(0x1) = CONST 
    0x65f: v65f(0xa0) = CONST 
    0x661: v661(0x2) = CONST 
    0x663: v663(0x10000000000000000000000000000000000000000) = EXP v661(0x2), v65f(0xa0)
    0x664: v664(0xffffffffffffffffffffffffffffffffffffffff) = SUB v663(0x10000000000000000000000000000000000000000), v65d(0x1)
    0x665: v665 = CALLER 
    0x666: v666 = AND v665, v664(0xffffffffffffffffffffffffffffffffffffffff)
    0x667: v667(0x0) = CONST 
    0x66b: MSTORE v667(0x0), v666
    0x66c: v66c(0x2) = CONST 
    0x66e: v66e(0x20) = CONST 
    0x670: MSTORE v66e(0x20), v66c(0x2)
    0x671: v671(0x40) = CONST 
    0x675: v675 = SHA3 v667(0x0), v671(0x40)
    0x677: v677 = SLOAD v675
    0x67a: SSTORE v675, v667(0x0)
    0x67f: v67f = ISZERO v677
    0x680: v680(0x8fc) = CONST 
    0x683: v683 = MUL v680(0x8fc), v67f
    0x687: v687 = MLOAD v671(0x40)
    0x688: v688(0x0) = CONST 
    0x68a: v68a(0x40) = CONST 
    0x68c: v68c = MLOAD v68a(0x40)
    0x68f: v68f = SUB v687, v68c
    0x694: v694 = CALL v683, v666, v677, v68c, v68f, v68c, v688(0x0)
    0x69a: v69a = ISZERO v694
    0x69b: v69b = ISZERO v69a
    0x69c: v69c(0x6f79) = CONST 
    0x69f: JUMPI v69c(0x6f79), v69b

    Begin block 0x6a0
    prev=[0x65b], succ=[]
    =================================
    0x6a0: v6a0(0x0) = CONST 
    0x6a3: REVERT v6a0(0x0), v6a0(0x0)

    Begin block 0x6f79
    prev=[0x65b], succ=[]
    =================================
    0x6f7b: RETURNPRIVATE v636arg0

}

function 0x6a4(v6a4arg0, v6a4arg1, v6a4arg2) private {
    Begin block 0x6a4
    prev=[], succ=[0x6b1, 0x6b2]
    =================================
    0x6a5: v6a5(0x0) = CONST 
    0x6ab: v6ab = ISZERO v6a4arg0
    0x6ac: v6ac = ISZERO v6ab
    0x6ad: v6ad(0x6b2) = CONST 
    0x6b0: JUMPI v6ad(0x6b2), v6ac

    Begin block 0x6b1
    prev=[0x6a4], succ=[]
    =================================
    0x6b1: THROW 

    Begin block 0x6b2
    prev=[0x6a4], succ=[0x700d]
    =================================
    0x6b3: v6b3 = DIV v6a4arg1, v6a4arg0
    0x3652: v3652(0x700d) = CONST 
    0x3672: JUMP v3652(0x700d)

    Begin block 0x700d
    prev=[0x6b2], succ=[]
    =================================
    0x7013: RETURNPRIVATE v6a4arg2, v6b3

}

function 0x6c0(v6c0arg0, v6c0arg1, v6c0arg2) private {
    Begin block 0x6c0
    prev=[], succ=[0x6cb, 0x6cc]
    =================================
    0x6c1: v6c1(0x0) = CONST 
    0x6c5: v6c5 = GT v6c0arg0, v6c0arg1
    0x6c6: v6c6 = ISZERO v6c5
    0x6c7: v6c7(0x6cc) = CONST 
    0x6ca: JUMPI v6c7(0x6cc), v6c6

    Begin block 0x6cb
    prev=[0x6c0], succ=[]
    =================================
    0x6cb: THROW 

    Begin block 0x6cc
    prev=[0x6c0], succ=[]
    =================================
    0x6cf: v6cf = SUB v6c0arg1, v6c0arg0
    0x6d1: RETURNPRIVATE v6c0arg2, v6cf

}

function 0x6d2(v6d2arg0, v6d2arg1, v6d2arg2) private {
    Begin block 0x6d2
    prev=[], succ=[0x6e0, 0x6f9b]
    =================================
    0x6d3: v6d3(0x0) = CONST 
    0x6d7: v6d7 = ADD v6d2arg0, v6d2arg1
    0x6da: v6da = LT v6d7, v6d2arg1
    0x6db: v6db = ISZERO v6da
    0x6dc: v6dc(0x6f9b) = CONST 
    0x6df: JUMPI v6dc(0x6f9b), v6db

    Begin block 0x6e0
    prev=[0x6d2], succ=[]
    =================================
    0x6e0: THROW 

    Begin block 0x6f9b
    prev=[0x6d2], succ=[]
    =================================
    0x6fa1: RETURNPRIVATE v6d2arg2, v6d7

}

function 0x6e1(v6e1arg0, v6e1arg1, v6e1arg2) private {
    Begin block 0x6e1
    prev=[], succ=[0x6ec, 0x6f4]
    =================================
    0x6e2: v6e2(0x0) = CONST 
    0x6e6: v6e6 = ISZERO v6e1arg1
    0x6e7: v6e7 = ISZERO v6e6
    0x6e8: v6e8(0x6f4) = CONST 
    0x6eb: JUMPI v6e8(0x6f4), v6e7

    Begin block 0x6ec
    prev=[0x6e1], succ=[0x6fc1]
    =================================
    0x6ec: v6ec(0x0) = CONST 
    0x6f0: v6f0(0x6fc1) = CONST 
    0x6f3: JUMP v6f0(0x6fc1)

    Begin block 0x6fc1
    prev=[0x6ec], succ=[]
    =================================
    0x6fc7: RETURNPRIVATE v6e1arg2, v6ec(0x0)

    Begin block 0x6f4
    prev=[0x6e1], succ=[0x703, 0x704]
    =================================
    0x6f8: v6f8 = MUL v6e1arg0, v6e1arg1
    0x6fd: v6fd = ISZERO v6e1arg1
    0x6fe: v6fe = ISZERO v6fd
    0x6ff: v6ff(0x704) = CONST 
    0x702: JUMPI v6ff(0x704), v6fe

    Begin block 0x703
    prev=[0x6f4], succ=[]
    =================================
    0x703: THROW 

    Begin block 0x704
    prev=[0x6f4], succ=[0x70b, 0x6fe7]
    =================================
    0x705: v705 = DIV v6f8, v6e1arg1
    0x706: v706 = EQ v705, v6e1arg0
    0x707: v707(0x6fe7) = CONST 
    0x70a: JUMPI v707(0x6fe7), v706

    Begin block 0x70b
    prev=[0x704], succ=[]
    =================================
    0x70b: THROW 

    Begin block 0x6fe7
    prev=[0x704], succ=[]
    =================================
    0x6fed: RETURNPRIVATE v6e1arg2, v6f8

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
    prev=[0xc9], succ=[0x6d04]
    =================================
    0xd5: vd5(0x6d04) = CONST 
    0xd8: vd8(0x205) = CONST 
    0xdb: CALLPRIVATE vd8(0x205), vd5(0x6d04)

    Begin block 0x6d04
    prev=[0xd4], succ=[]
    =================================
    0x6d05: STOP 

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
    0xea: vea(0x6d25) = CONST 
    0xed: ved(0x2ba) = CONST 
    0xf0: JUMP ved(0x2ba)

    Begin block 0x2ba
    prev=[0xe9], succ=[0x6d25]
    =================================
    0x2bb: v2bb(0x1) = CONST 
    0x2bd: v2bd(0xa0) = CONST 
    0x2bf: v2bf(0x2) = CONST 
    0x2c1: v2c1(0x10000000000000000000000000000000000000000) = EXP v2bf(0x2), v2bd(0xa0)
    0x2c2: v2c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c1(0x10000000000000000000000000000000000000000), v2bb(0x1)
    0x2c3: v2c3 = ADDRESS 
    0x2c4: v2c4 = AND v2c3, v2c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c5: v2c5 = BALANCE v2c4
    0x2c7: JUMP vea(0x6d25)

    Begin block 0x6d25
    prev=[0x2ba], succ=[]
    =================================
    0x6d26: v6d26(0x40) = CONST 
    0x6d28: v6d28 = MLOAD v6d26(0x40)
    0x6d2b: MSTORE v6d28, v2c5
    0x6d2c: v6d2c(0x20) = CONST 
    0x6d2e: v6d2e = ADD v6d2c(0x20), v6d28
    0x6d2f: v6d2f(0x40) = CONST 
    0x6d31: v6d31 = MLOAD v6d2f(0x40)
    0x6d34: v6d34 = SUB v6d2e, v6d31
    0x6d36: RETURN v6d31, v6d34

}

