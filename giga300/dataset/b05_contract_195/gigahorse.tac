// ---- Gigahorse recovered facts ----
// Contract: b05_contract_195
// Public functions (13):
//   affiliateCommision(address)  [0x5c5f0265]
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
    prev=[], succ=[0xd, 0x15dac]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xdbac: vdbac(0x15dac) = CONST 
    0xdbcc: JUMPI vdbac(0x15dac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x167ac]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x12065fe0) = CONST 
    0x3b: v3b = EQ v34, v35(0x12065fe0)
    0xe5ac: ve5ac(0x167ac) = CONST 
    0xe5cc: JUMPI ve5ac(0x167ac), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x171ac]
    =================================
    0x41: v41(0x3ccfd60b) = CONST 
    0x46: v46 = EQ v41(0x3ccfd60b), v34
    0xefac: vefac(0x171ac) = CONST 
    0xefcc: JUMPI vefac(0x171ac), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x17bac]
    =================================
    0x4c: v4c(0x43c6e10d) = CONST 
    0x51: v51 = EQ v4c(0x43c6e10d), v34
    0xf9ac: vf9ac(0x17bac) = CONST 
    0xf9cc: JUMPI vf9ac(0x17bac), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x185ac]
    =================================
    0x57: v57(0x5c5f0265) = CONST 
    0x5c: v5c = EQ v57(0x5c5f0265), v34
    0x103ac: v103ac(0x185ac) = CONST 
    0x103cc: JUMPI v103ac(0x185ac), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x18fac]
    =================================
    0x62: v62(0x5f3619b1) = CONST 
    0x67: v67 = EQ v62(0x5f3619b1), v34
    0x10dac: v10dac(0x18fac) = CONST 
    0x10dcc: JUMPI v10dac(0x18fac), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x199ac]
    =================================
    0x6d: v6d(0x7a99ba4f) = CONST 
    0x72: v72 = EQ v6d(0x7a99ba4f), v34
    0x117ac: v117ac(0x199ac) = CONST 
    0x117cc: JUMPI v117ac(0x199ac), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1a3ac]
    =================================
    0x78: v78(0x7be00510) = CONST 
    0x7d: v7d = EQ v78(0x7be00510), v34
    0x121ac: v121ac(0x1a3ac) = CONST 
    0x121cc: JUMPI v121ac(0x1a3ac), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1adac]
    =================================
    0x83: v83(0xbefc3e2b) = CONST 
    0x88: v88 = EQ v83(0xbefc3e2b), v34
    0x12bac: v12bac(0x1adac) = CONST 
    0x12bcc: JUMPI v12bac(0x1adac), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x1b7ac]
    =================================
    0x8e: v8e(0xc600e1dc) = CONST 
    0x93: v93 = EQ v8e(0xc600e1dc), v34
    0x135ac: v135ac(0x1b7ac) = CONST 
    0x135cc: JUMPI v135ac(0x1b7ac), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1c1ac]
    =================================
    0x99: v99(0xd86479df) = CONST 
    0x9e: v9e = EQ v99(0xd86479df), v34
    0x13fac: v13fac(0x1c1ac) = CONST 
    0x13fcc: JUMPI v13fac(0x1c1ac), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x1cbac]
    =================================
    0xa4: va4(0xe3b61135) = CONST 
    0xa9: va9 = EQ va4(0xe3b61135), v34
    0x149ac: v149ac(0x1cbac) = CONST 
    0x149cc: JUMPI v149ac(0x1cbac), va9

    Begin block 0xae
    prev=[0xa3], succ=[0x15dac, 0x1d5ac]
    =================================
    0xaf: vaf(0xf09dd7c6) = CONST 
    0xb4: vb4 = EQ vaf(0xf09dd7c6), v34
    0x153ac: v153ac(0x1d5ac) = CONST 
    0x153cc: JUMPI v153ac(0x1d5ac), vb4

    Begin block 0x15dac
    prev=[0x0, 0xae], succ=[]
    =================================
    0x15dcc: v15dcc(0xb9) = CONST 
    0x15dec: CALLPRIVATE v15dcc(0xb9)

    Begin block 0x1d5ac
    prev=[0xae], succ=[]
    =================================
    0x1d5cc: v1d5cc(0x1d4) = CONST 
    0x1d5ec: CALLPRIVATE v1d5cc(0x1d4)

    Begin block 0x1cbac
    prev=[0xa3], succ=[]
    =================================
    0x1cbcc: v1cbcc(0x1c1) = CONST 
    0x1cbec: CALLPRIVATE v1cbcc(0x1c1)

    Begin block 0x1c1ac
    prev=[0x98], succ=[]
    =================================
    0x1c1cc: v1c1cc(0x1a2) = CONST 
    0x1c1ec: CALLPRIVATE v1c1cc(0x1a2)

    Begin block 0x1b7ac
    prev=[0x8d], succ=[]
    =================================
    0x1b7cc: v1b7cc(0x183) = CONST 
    0x1b7ec: CALLPRIVATE v1b7cc(0x183)

    Begin block 0x1adac
    prev=[0x82], succ=[]
    =================================
    0x1adcc: v1adcc(0x170) = CONST 
    0x1adec: CALLPRIVATE v1adcc(0x170)

    Begin block 0x1a3ac
    prev=[0x77], succ=[]
    =================================
    0x1a3cc: v1a3cc(0x151) = CONST 
    0x1a3ec: CALLPRIVATE v1a3cc(0x151)

    Begin block 0x199ac
    prev=[0x6c], succ=[]
    =================================
    0x199cc: v199cc(0x13d) = CONST 
    0x199ec: CALLPRIVATE v199cc(0x13d)

    Begin block 0x18fac
    prev=[0x61], succ=[]
    =================================
    0x18fcc: v18fcc(0x12a) = CONST 
    0x18fec: CALLPRIVATE v18fcc(0x12a)

    Begin block 0x185ac
    prev=[0x56], succ=[]
    =================================
    0x185cc: v185cc(0x10b) = CONST 
    0x185ec: CALLPRIVATE v185cc(0x10b)

    Begin block 0x17bac
    prev=[0x4b], succ=[]
    =================================
    0x17bcc: v17bcc(0xf8) = CONST 
    0x17bec: CALLPRIVATE v17bcc(0xf8)

    Begin block 0x171ac
    prev=[0x40], succ=[]
    =================================
    0x171cc: v171cc(0xe3) = CONST 
    0x171ec: CALLPRIVATE v171cc(0xe3)

    Begin block 0x167ac
    prev=[0xd], succ=[]
    =================================
    0x167cc: v167cc(0xbe) = CONST 
    0x167ec: CALLPRIVATE v167cc(0xbe)

}

function affiliateCommision(address)() public {
    Begin block 0x10b
    prev=[], succ=[0x112, 0x116]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10d: v10d = ISZERO v10c
    0x10e: v10e(0x116) = CONST 
    0x111: JUMPI v10e(0x116), v10d

    Begin block 0x112
    prev=[0x10b], succ=[]
    =================================
    0x112: v112(0x0) = CONST 
    0x115: REVERT v112(0x0), v112(0x0)

    Begin block 0x116
    prev=[0x10b], succ=[0x272]
    =================================
    0x117: v117(0x6b5b) = CONST 
    0x11a: v11a(0x1) = CONST 
    0x11c: v11c(0xa0) = CONST 
    0x11e: v11e(0x2) = CONST 
    0x120: v120(0x10000000000000000000000000000000000000000) = EXP v11e(0x2), v11c(0xa0)
    0x121: v121(0xffffffffffffffffffffffffffffffffffffffff) = SUB v120(0x10000000000000000000000000000000000000000), v11a(0x1)
    0x122: v122(0x4) = CONST 
    0x124: v124 = CALLDATALOAD v122(0x4)
    0x125: v125 = AND v124, v121(0xffffffffffffffffffffffffffffffffffffffff)
    0x126: v126(0x272) = CONST 
    0x129: JUMP v126(0x272)

    Begin block 0x272
    prev=[0x116], succ=[0x6b5b]
    =================================
    0x273: v273(0x2) = CONST 
    0x275: v275(0x20) = CONST 
    0x277: MSTORE v275(0x20), v273(0x2)
    0x278: v278(0x0) = CONST 
    0x27c: MSTORE v278(0x0), v125
    0x27d: v27d(0x40) = CONST 
    0x280: v280 = SHA3 v278(0x0), v27d(0x40)
    0x281: v281 = SLOAD v280
    0x283: JUMP v117(0x6b5b)

    Begin block 0x6b5b
    prev=[0x272], succ=[]
    =================================
    0x6b5c: v6b5c(0x40) = CONST 
    0x6b5e: v6b5e = MLOAD v6b5c(0x40)
    0x6b61: MSTORE v6b5e, v281
    0x6b62: v6b62(0x20) = CONST 
    0x6b64: v6b64 = ADD v6b62(0x20), v6b5e
    0x6b65: v6b65(0x40) = CONST 
    0x6b67: v6b67 = MLOAD v6b65(0x40)
    0x6b6a: v6b6a = SUB v6b64, v6b67
    0x6b6c: RETURN v6b67, v6b6a

}

function getProfitFromSender()() public {
    Begin block 0x12a
    prev=[], succ=[0x131, 0x135]
    =================================
    0x12b: v12b = CALLVALUE 
    0x12c: v12c = ISZERO v12b
    0x12d: v12d(0x135) = CONST 
    0x130: JUMPI v12d(0x135), v12c

    Begin block 0x131
    prev=[0x12a], succ=[]
    =================================
    0x131: v131(0x0) = CONST 
    0x134: REVERT v131(0x0), v131(0x0)

    Begin block 0x135
    prev=[0x12a], succ=[0x6b8c]
    =================================
    0x136: v136(0x6b8c) = CONST 
    0x139: v139(0x284) = CONST 
    0x13c: v13c_0 = CALLPRIVATE v139(0x284), v136(0x6b8c)

    Begin block 0x6b8c
    prev=[0x135], succ=[]
    =================================
    0x6b8d: v6b8d(0x40) = CONST 
    0x6b8f: v6b8f = MLOAD v6b8d(0x40)
    0x6b92: MSTORE v6b8f, v13c_0
    0x6b93: v6b93(0x20) = CONST 
    0x6b95: v6b95 = ADD v6b93(0x20), v6b8f
    0x6b96: v6b96(0x40) = CONST 
    0x6b98: v6b98 = MLOAD v6b96(0x40)
    0x6b9b: v6b9b = SUB v6b95, v6b98
    0x6b9d: RETURN v6b98, v6b9b

}

function investETH(address)() public {
    Begin block 0x13d
    prev=[], succ=[0x294]
    =================================
    0x13e: v13e(0x6bbd) = CONST 
    0x141: v141(0x1) = CONST 
    0x143: v143(0xa0) = CONST 
    0x145: v145(0x2) = CONST 
    0x147: v147(0x10000000000000000000000000000000000000000) = EXP v145(0x2), v143(0xa0)
    0x148: v148(0xffffffffffffffffffffffffffffffffffffffff) = SUB v147(0x10000000000000000000000000000000000000000), v141(0x1)
    0x149: v149(0x4) = CONST 
    0x14b: v14b = CALLDATALOAD v149(0x4)
    0x14c: v14c = AND v14b, v148(0xffffffffffffffffffffffffffffffffffffffff)
    0x14d: v14d(0x294) = CONST 
    0x150: JUMP v14d(0x294)

    Begin block 0x294
    prev=[0x13d], succ=[0x2a9, 0x2ad]
    =================================
    0x295: v295(0x0) = CONST 
    0x299: v299(0x6f05b59d3b20000) = CONST 
    0x2a2: v2a2 = CALLVALUE 
    0x2a3: v2a3 = LT v2a2, v299(0x6f05b59d3b20000)
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x294], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x294], succ=[0x2b8]
    =================================
    0x2ae: v2ae(0x0) = CONST 
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: v2b3 = CALLER 
    0x2b4: v2b4(0x4ad) = CONST 
    0x2b7: v2b7_0 = CALLPRIVATE v2b4(0x4ad), v2b3, v2b0(0x2b8)

    Begin block 0x2b8
    prev=[0x2ad], succ=[0x2bf, 0x30f]
    =================================
    0x2b9: v2b9 = GT v2b7_0, v2ae(0x0)
    0x2ba: v2ba = ISZERO v2b9
    0x2bb: v2bb(0x30f) = CONST 
    0x2be: JUMPI v2bb(0x30f), v2ba

    Begin block 0x2bf
    prev=[0x2b8], succ=[0x2c7]
    =================================
    0x2bf: v2bf(0x2c7) = CONST 
    0x2c2: v2c2 = CALLER 
    0x2c3: v2c3(0x4ad) = CONST 
    0x2c6: v2c6_0 = CALLPRIVATE v2c3(0x4ad), v2c2, v2bf(0x2c7)

    Begin block 0x2c7
    prev=[0x2bf], succ=[0x30b, 0x30f]
    =================================
    0x2c8: v2c8(0x1) = CONST 
    0x2ca: v2ca(0xa0) = CONST 
    0x2cc: v2cc(0x2) = CONST 
    0x2ce: v2ce(0x10000000000000000000000000000000000000000) = EXP v2cc(0x2), v2ca(0xa0)
    0x2cf: v2cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ce(0x10000000000000000000000000000000000000000), v2c8(0x1)
    0x2d0: v2d0 = CALLER 
    0x2d1: v2d1 = AND v2d0, v2cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d2: v2d2(0x0) = CONST 
    0x2d6: MSTORE v2d2(0x0), v2d1
    0x2d7: v2d7(0x1) = CONST 
    0x2d9: v2d9(0x20) = CONST 
    0x2db: MSTORE v2d9(0x20), v2d7(0x1)
    0x2dc: v2dc(0x40) = CONST 
    0x2e1: v2e1 = SHA3 v2d2(0x0), v2dc(0x40)
    0x2e2: v2e2 = TIMESTAMP 
    0x2e4: SSTORE v2e1, v2e2
    0x2ea: v2ea = ISZERO v2c6_0
    0x2eb: v2eb(0x8fc) = CONST 
    0x2ee: v2ee = MUL v2eb(0x8fc), v2ea
    0x2f2: v2f2 = MLOAD v2dc(0x40)
    0x2f3: v2f3(0x0) = CONST 
    0x2f5: v2f5(0x40) = CONST 
    0x2f7: v2f7 = MLOAD v2f5(0x40)
    0x2fa: v2fa = SUB v2f2, v2f7
    0x2ff: v2ff = CALL v2ee, v2d1, v2c6_0, v2f7, v2fa, v2f7, v2f3(0x0)
    0x305: v305 = ISZERO v2ff
    0x306: v306 = ISZERO v305
    0x307: v307(0x30f) = CONST 
    0x30a: JUMPI v307(0x30f), v306

    Begin block 0x30b
    prev=[0x2c7], succ=[]
    =================================
    0x30b: v30b(0x0) = CONST 
    0x30e: REVERT v30b(0x0), v30b(0x0)

    Begin block 0x30f
    prev=[0x2b8, 0x2c7], succ=[0x31d]
    =================================
    0x310: v310 = CALLVALUE 
    0x313: v313(0x31d) = CONST 
    0x317: v317(0x14) = CONST 
    0x319: v319(0x5fb) = CONST 
    0x31c: v31c_0 = CALLPRIVATE v319(0x5fb), v317(0x14), v310, v313(0x31d)

    Begin block 0x31d
    prev=[0x30f], succ=[0x33c, 0x34b]
    =================================
    0x320: v320 = CALLER 
    0x321: v321(0x1) = CONST 
    0x323: v323(0xa0) = CONST 
    0x325: v325(0x2) = CONST 
    0x327: v327(0x10000000000000000000000000000000000000000) = EXP v325(0x2), v323(0xa0)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = SUB v327(0x10000000000000000000000000000000000000000), v321(0x1)
    0x329: v329 = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x32b: v32b(0x1) = CONST 
    0x32d: v32d(0xa0) = CONST 
    0x32f: v32f(0x2) = CONST 
    0x331: v331(0x10000000000000000000000000000000000000000) = EXP v32f(0x2), v32d(0xa0)
    0x332: v332(0xffffffffffffffffffffffffffffffffffffffff) = SUB v331(0x10000000000000000000000000000000000000000), v32b(0x1)
    0x333: v333 = AND v332(0xffffffffffffffffffffffffffffffffffffffff), v14c
    0x334: v334 = EQ v333, v329
    0x335: v335 = ISZERO v334
    0x337: v337 = ISZERO v335
    0x338: v338(0x34b) = CONST 
    0x33b: JUMPI v338(0x34b), v337

    Begin block 0x33c
    prev=[0x31d], succ=[0x34b]
    =================================
    0x33e: v33e(0x1) = CONST 
    0x340: v340(0xa0) = CONST 
    0x342: v342(0x2) = CONST 
    0x344: v344(0x10000000000000000000000000000000000000000) = EXP v342(0x2), v340(0xa0)
    0x345: v345(0xffffffffffffffffffffffffffffffffffffffff) = SUB v344(0x10000000000000000000000000000000000000000), v33e(0x1)
    0x346: v346 = AND v345(0xffffffffffffffffffffffffffffffffffffffff), v14c
    0x347: v347(0x1) = CONST 
    0x349: v349 = EQ v347(0x1), v346
    0x34a: v34a = ISZERO v349
    0xd3c: vd3c(0x34b) = CONST 
    0xd5c: JUMP vd3c(0x34b)

    Begin block 0x34b
    prev=[0x31d, 0x33c], succ=[0x352, 0x365]
    =================================
    0x34b_0x0: v34b_0 = PHI v335, v34a
    0x34d: v34d = ISZERO v34b_0
    0x34e: v34e(0x365) = CONST 
    0x351: JUMPI v34e(0x365), v34d

    Begin block 0x352
    prev=[0x34b], succ=[0x365]
    =================================
    0x353: v353(0x3) = CONST 
    0x355: v355 = SLOAD v353(0x3)
    0x356: v356(0x1) = CONST 
    0x358: v358(0xa0) = CONST 
    0x35a: v35a(0x2) = CONST 
    0x35c: v35c(0x10000000000000000000000000000000000000000) = EXP v35a(0x2), v358(0xa0)
    0x35d: v35d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35c(0x10000000000000000000000000000000000000000), v356(0x1)
    0x360: v360 = AND v35d(0xffffffffffffffffffffffffffffffffffffffff), v14c
    0x362: v362 = AND v355, v35d(0xffffffffffffffffffffffffffffffffffffffff)
    0x363: v363 = EQ v362, v360
    0x364: v364 = ISZERO v363
    0x173c: v173c(0x365) = CONST 
    0x175c: JUMP v173c(0x365)

    Begin block 0x365
    prev=[0x34b, 0x352], succ=[0x36c, 0x37f]
    =================================
    0x365_0x0: v365_0 = PHI v335, v34a, v364
    0x367: v367 = ISZERO v365_0
    0x368: v368(0x37f) = CONST 
    0x36b: JUMPI v368(0x37f), v367

    Begin block 0x36c
    prev=[0x365], succ=[0x37f]
    =================================
    0x36d: v36d(0x4) = CONST 
    0x36f: v36f = SLOAD v36d(0x4)
    0x370: v370(0x1) = CONST 
    0x372: v372(0xa0) = CONST 
    0x374: v374(0x2) = CONST 
    0x376: v376(0x10000000000000000000000000000000000000000) = EXP v374(0x2), v372(0xa0)
    0x377: v377(0xffffffffffffffffffffffffffffffffffffffff) = SUB v376(0x10000000000000000000000000000000000000000), v370(0x1)
    0x37a: v37a = AND v377(0xffffffffffffffffffffffffffffffffffffffff), v14c
    0x37c: v37c = AND v36f, v377(0xffffffffffffffffffffffffffffffffffffffff)
    0x37d: v37d = EQ v37c, v37a
    0x37e: v37e = ISZERO v37d
    0x213c: v213c(0x37f) = CONST 
    0x215c: JUMP v213c(0x37f)

    Begin block 0x37f
    prev=[0x365, 0x36c], succ=[0x385, 0x3c1]
    =================================
    0x37f_0x0: v37f_0 = PHI v335, v34a, v364, v37e
    0x380: v380 = ISZERO v37f_0
    0x381: v381(0x3c1) = CONST 
    0x384: JUMPI v381(0x3c1), v380

    Begin block 0x385
    prev=[0x37f], succ=[0x3a7]
    =================================
    0x385: v385(0x1) = CONST 
    0x387: v387(0xa0) = CONST 
    0x389: v389(0x2) = CONST 
    0x38b: v38b(0x10000000000000000000000000000000000000000) = EXP v389(0x2), v387(0xa0)
    0x38c: v38c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38b(0x10000000000000000000000000000000000000000), v385(0x1)
    0x38e: v38e = AND v14c, v38c(0xffffffffffffffffffffffffffffffffffffffff)
    0x38f: v38f(0x0) = CONST 
    0x393: MSTORE v38f(0x0), v38e
    0x394: v394(0x2) = CONST 
    0x396: v396(0x20) = CONST 
    0x398: MSTORE v396(0x20), v394(0x2)
    0x399: v399(0x40) = CONST 
    0x39c: v39c = SHA3 v38f(0x0), v399(0x40)
    0x39d: v39d = SLOAD v39c
    0x39e: v39e(0x3a7) = CONST 
    0x3a3: v3a3(0x617) = CONST 
    0x3a6: v3a6_0 = CALLPRIVATE v3a3(0x617), v31c_0, v39d, v39e(0x3a7)

    Begin block 0x3a7
    prev=[0x385], succ=[0x3c1]
    =================================
    0x3a8: v3a8(0x1) = CONST 
    0x3aa: v3aa(0xa0) = CONST 
    0x3ac: v3ac(0x2) = CONST 
    0x3ae: v3ae(0x10000000000000000000000000000000000000000) = EXP v3ac(0x2), v3aa(0xa0)
    0x3af: v3af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ae(0x10000000000000000000000000000000000000000), v3a8(0x1)
    0x3b1: v3b1 = AND v14c, v3af(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b2: v3b2(0x0) = CONST 
    0x3b6: MSTORE v3b2(0x0), v3b1
    0x3b7: v3b7(0x2) = CONST 
    0x3b9: v3b9(0x20) = CONST 
    0x3bb: MSTORE v3b9(0x20), v3b7(0x2)
    0x3bc: v3bc(0x40) = CONST 
    0x3bf: v3bf = SHA3 v3b2(0x0), v3bc(0x40)
    0x3c0: SSTORE v3bf, v3a6_0
    0x2b3c: v2b3c(0x3c1) = CONST 
    0x2b5c: JUMP v2b3c(0x3c1)

    Begin block 0x3c1
    prev=[0x37f, 0x3a7], succ=[0x3e6]
    =================================
    0x3c2: v3c2(0x3) = CONST 
    0x3c4: v3c4 = SLOAD v3c2(0x3)
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd = AND v3cc(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0x3ce: v3ce(0x0) = CONST 
    0x3d2: MSTORE v3ce(0x0), v3cd
    0x3d3: v3d3(0x2) = CONST 
    0x3d5: v3d5(0x20) = CONST 
    0x3d7: MSTORE v3d5(0x20), v3d3(0x2)
    0x3d8: v3d8(0x40) = CONST 
    0x3db: v3db = SHA3 v3ce(0x0), v3d8(0x40)
    0x3dc: v3dc = SLOAD v3db
    0x3dd: v3dd(0x3e6) = CONST 
    0x3e2: v3e2(0x617) = CONST 
    0x3e5: v3e5_0 = CALLPRIVATE v3e2(0x617), v31c_0, v3dc, v3dd(0x3e6)

    Begin block 0x3e6
    prev=[0x3c1], succ=[0x41b]
    =================================
    0x3e7: v3e7(0x3) = CONST 
    0x3e9: v3e9 = SLOAD v3e7(0x3)
    0x3ea: v3ea(0x1) = CONST 
    0x3ec: v3ec(0xa0) = CONST 
    0x3ee: v3ee(0x2) = CONST 
    0x3f0: v3f0(0x10000000000000000000000000000000000000000) = EXP v3ee(0x2), v3ec(0xa0)
    0x3f1: v3f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f0(0x10000000000000000000000000000000000000000), v3ea(0x1)
    0x3f4: v3f4 = AND v3f1(0xffffffffffffffffffffffffffffffffffffffff), v3e9
    0x3f5: v3f5(0x0) = CONST 
    0x3f9: MSTORE v3f5(0x0), v3f4
    0x3fa: v3fa(0x2) = CONST 
    0x3fc: v3fc(0x20) = CONST 
    0x3fe: MSTORE v3fc(0x20), v3fa(0x2)
    0x3ff: v3ff(0x40) = CONST 
    0x403: v403 = SHA3 v3f5(0x0), v3ff(0x40)
    0x407: SSTORE v403, v3e5_0
    0x408: v408(0x4) = CONST 
    0x40a: v40a = SLOAD v408(0x4)
    0x40d: v40d = AND v3f1(0xffffffffffffffffffffffffffffffffffffffff), v40a
    0x40f: MSTORE v3f5(0x0), v40d
    0x410: v410 = SHA3 v3f5(0x0), v3ff(0x40)
    0x411: v411 = SLOAD v410
    0x412: v412(0x41b) = CONST 
    0x417: v417(0x617) = CONST 
    0x41a: v41a_0 = CALLPRIVATE v417(0x617), v31c_0, v411, v412(0x41b)

    Begin block 0x41b
    prev=[0x3e6], succ=[0x454]
    =================================
    0x41c: v41c(0x4) = CONST 
    0x41e: v41e = SLOAD v41c(0x4)
    0x41f: v41f(0x1) = CONST 
    0x421: v421(0xa0) = CONST 
    0x423: v423(0x2) = CONST 
    0x425: v425(0x10000000000000000000000000000000000000000) = EXP v423(0x2), v421(0xa0)
    0x426: v426(0xffffffffffffffffffffffffffffffffffffffff) = SUB v425(0x10000000000000000000000000000000000000000), v41f(0x1)
    0x429: v429 = AND v426(0xffffffffffffffffffffffffffffffffffffffff), v41e
    0x42a: v42a(0x0) = CONST 
    0x42e: MSTORE v42a(0x0), v429
    0x42f: v42f(0x2) = CONST 
    0x431: v431(0x20) = CONST 
    0x435: MSTORE v431(0x20), v42f(0x2)
    0x436: v436(0x40) = CONST 
    0x43a: v43a = SHA3 v42a(0x0), v436(0x40)
    0x43e: SSTORE v43a, v41a_0
    0x43f: v43f = CALLER 
    0x442: v442 = AND v426(0xffffffffffffffffffffffffffffffffffffffff), v43f
    0x444: MSTORE v42a(0x0), v442
    0x448: MSTORE v431(0x20), v42a(0x0)
    0x449: v449 = SHA3 v42a(0x0), v436(0x40)
    0x44a: v44a = SLOAD v449
    0x44b: v44b(0x454) = CONST 
    0x450: v450(0x617) = CONST 
    0x453: v453_0 = CALLPRIVATE v450(0x617), v310, v44a, v44b(0x454)

    Begin block 0x454
    prev=[0x41b], succ=[0x6bbd]
    =================================
    0x455: v455(0x1) = CONST 
    0x457: v457(0xa0) = CONST 
    0x459: v459(0x2) = CONST 
    0x45b: v45b(0x10000000000000000000000000000000000000000) = EXP v459(0x2), v457(0xa0)
    0x45c: v45c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45b(0x10000000000000000000000000000000000000000), v455(0x1)
    0x45d: v45d = CALLER 
    0x45e: v45e = AND v45d, v45c(0xffffffffffffffffffffffffffffffffffffffff)
    0x45f: v45f(0x0) = CONST 
    0x463: MSTORE v45f(0x0), v45e
    0x464: v464(0x20) = CONST 
    0x468: MSTORE v464(0x20), v45f(0x0)
    0x469: v469(0x40) = CONST 
    0x46d: v46d = SHA3 v45f(0x0), v469(0x40)
    0x471: SSTORE v46d, v453_0
    0x472: v472(0x1) = CONST 
    0x475: MSTORE v464(0x20), v472(0x1)
    0x476: v476 = SHA3 v45f(0x0), v469(0x40)
    0x477: v477 = TIMESTAMP 
    0x479: SSTORE v476, v477
    0x47e: JUMP v13e(0x6bbd)

    Begin block 0x6bbd
    prev=[0x454], succ=[]
    =================================
    0x6bbe: STOP 

}

function lastInvest(address)() public {
    Begin block 0x151
    prev=[], succ=[0x158, 0x15c]
    =================================
    0x152: v152 = CALLVALUE 
    0x153: v153 = ISZERO v152
    0x154: v154(0x15c) = CONST 
    0x157: JUMPI v154(0x15c), v153

    Begin block 0x158
    prev=[0x151], succ=[]
    =================================
    0x158: v158(0x0) = CONST 
    0x15b: REVERT v158(0x0), v158(0x0)

    Begin block 0x15c
    prev=[0x151], succ=[0x47f]
    =================================
    0x15d: v15d(0x6bde) = CONST 
    0x160: v160(0x1) = CONST 
    0x162: v162(0xa0) = CONST 
    0x164: v164(0x2) = CONST 
    0x166: v166(0x10000000000000000000000000000000000000000) = EXP v164(0x2), v162(0xa0)
    0x167: v167(0xffffffffffffffffffffffffffffffffffffffff) = SUB v166(0x10000000000000000000000000000000000000000), v160(0x1)
    0x168: v168(0x4) = CONST 
    0x16a: v16a = CALLDATALOAD v168(0x4)
    0x16b: v16b = AND v16a, v167(0xffffffffffffffffffffffffffffffffffffffff)
    0x16c: v16c(0x47f) = CONST 
    0x16f: JUMP v16c(0x47f)

    Begin block 0x47f
    prev=[0x15c], succ=[0x6bde]
    =================================
    0x480: v480(0x1) = CONST 
    0x482: v482(0x20) = CONST 
    0x484: MSTORE v482(0x20), v480(0x1)
    0x485: v485(0x0) = CONST 
    0x489: MSTORE v485(0x0), v16b
    0x48a: v48a(0x40) = CONST 
    0x48d: v48d = SHA3 v485(0x0), v48a(0x40)
    0x48e: v48e = SLOAD v48d
    0x490: JUMP v15d(0x6bde)

    Begin block 0x6bde
    prev=[0x47f], succ=[]
    =================================
    0x6bdf: v6bdf(0x40) = CONST 
    0x6be1: v6be1 = MLOAD v6bdf(0x40)
    0x6be4: MSTORE v6be1, v48e
    0x6be5: v6be5(0x20) = CONST 
    0x6be7: v6be7 = ADD v6be5(0x20), v6be1
    0x6be8: v6be8(0x40) = CONST 
    0x6bea: v6bea = MLOAD v6be8(0x40)
    0x6bed: v6bed = SUB v6be7, v6bea
    0x6bef: RETURN v6bea, v6bed

}

function getInvested()() public {
    Begin block 0x170
    prev=[], succ=[0x177, 0x17b]
    =================================
    0x171: v171 = CALLVALUE 
    0x172: v172 = ISZERO v171
    0x173: v173(0x17b) = CONST 
    0x176: JUMPI v173(0x17b), v172

    Begin block 0x177
    prev=[0x170], succ=[]
    =================================
    0x177: v177(0x0) = CONST 
    0x17a: REVERT v177(0x0), v177(0x0)

    Begin block 0x17b
    prev=[0x170], succ=[0x491]
    =================================
    0x17c: v17c(0x6c0f) = CONST 
    0x17f: v17f(0x491) = CONST 
    0x182: JUMP v17f(0x491)

    Begin block 0x491
    prev=[0x17b], succ=[0x6c0f]
    =================================
    0x492: v492(0x1) = CONST 
    0x494: v494(0xa0) = CONST 
    0x496: v496(0x2) = CONST 
    0x498: v498(0x10000000000000000000000000000000000000000) = EXP v496(0x2), v494(0xa0)
    0x499: v499(0xffffffffffffffffffffffffffffffffffffffff) = SUB v498(0x10000000000000000000000000000000000000000), v492(0x1)
    0x49a: v49a = CALLER 
    0x49b: v49b = AND v49a, v499(0xffffffffffffffffffffffffffffffffffffffff)
    0x49c: v49c(0x0) = CONST 
    0x4a0: MSTORE v49c(0x0), v49b
    0x4a1: v4a1(0x20) = CONST 
    0x4a5: MSTORE v4a1(0x20), v49c(0x0)
    0x4a6: v4a6(0x40) = CONST 
    0x4a9: v4a9 = SHA3 v49c(0x0), v4a6(0x40)
    0x4aa: v4aa = SLOAD v4a9
    0x4ac: JUMP v17c(0x6c0f)

    Begin block 0x6c0f
    prev=[0x491], succ=[]
    =================================
    0x6c10: v6c10(0x40) = CONST 
    0x6c12: v6c12 = MLOAD v6c10(0x40)
    0x6c15: MSTORE v6c12, v4aa
    0x6c16: v6c16(0x20) = CONST 
    0x6c18: v6c18 = ADD v6c16(0x20), v6c12
    0x6c19: v6c19(0x40) = CONST 
    0x6c1b: v6c1b = MLOAD v6c19(0x40)
    0x6c1e: v6c1e = SUB v6c18, v6c1b
    0x6c20: RETURN v6c1b, v6c1e

}

function getProfit(address)() public {
    Begin block 0x183
    prev=[], succ=[0x18a, 0x18e]
    =================================
    0x184: v184 = CALLVALUE 
    0x185: v185 = ISZERO v184
    0x186: v186(0x18e) = CONST 
    0x189: JUMPI v186(0x18e), v185

    Begin block 0x18a
    prev=[0x183], succ=[]
    =================================
    0x18a: v18a(0x0) = CONST 
    0x18d: REVERT v18a(0x0), v18a(0x0)

    Begin block 0x18e
    prev=[0x183], succ=[0x6c40]
    =================================
    0x18f: v18f(0x6c40) = CONST 
    0x192: v192(0x1) = CONST 
    0x194: v194(0xa0) = CONST 
    0x196: v196(0x2) = CONST 
    0x198: v198(0x10000000000000000000000000000000000000000) = EXP v196(0x2), v194(0xa0)
    0x199: v199(0xffffffffffffffffffffffffffffffffffffffff) = SUB v198(0x10000000000000000000000000000000000000000), v192(0x1)
    0x19a: v19a(0x4) = CONST 
    0x19c: v19c = CALLDATALOAD v19a(0x4)
    0x19d: v19d = AND v19c, v199(0xffffffffffffffffffffffffffffffffffffffff)
    0x19e: v19e(0x4ad) = CONST 
    0x1a1: v1a1_0 = CALLPRIVATE v19e(0x4ad), v19d, v18f(0x6c40)

    Begin block 0x6c40
    prev=[0x18e], succ=[]
    =================================
    0x6c41: v6c41(0x40) = CONST 
    0x6c43: v6c43 = MLOAD v6c41(0x40)
    0x6c46: MSTORE v6c43, v1a1_0
    0x6c47: v6c47(0x20) = CONST 
    0x6c49: v6c49 = ADD v6c47(0x20), v6c43
    0x6c4a: v6c4a(0x40) = CONST 
    0x6c4c: v6c4c = MLOAD v6c4a(0x40)
    0x6c4f: v6c4f = SUB v6c49, v6c4c
    0x6c51: RETURN v6c4c, v6c4f

}

function investedETH(address)() public {
    Begin block 0x1a2
    prev=[], succ=[0x1a9, 0x1ad]
    =================================
    0x1a3: v1a3 = CALLVALUE 
    0x1a4: v1a4 = ISZERO v1a3
    0x1a5: v1a5(0x1ad) = CONST 
    0x1a8: JUMPI v1a5(0x1ad), v1a4

    Begin block 0x1a9
    prev=[0x1a2], succ=[]
    =================================
    0x1a9: v1a9(0x0) = CONST 
    0x1ac: REVERT v1a9(0x0), v1a9(0x0)

    Begin block 0x1ad
    prev=[0x1a2], succ=[0x516]
    =================================
    0x1ae: v1ae(0x6c71) = CONST 
    0x1b1: v1b1(0x1) = CONST 
    0x1b3: v1b3(0xa0) = CONST 
    0x1b5: v1b5(0x2) = CONST 
    0x1b7: v1b7(0x10000000000000000000000000000000000000000) = EXP v1b5(0x2), v1b3(0xa0)
    0x1b8: v1b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b7(0x10000000000000000000000000000000000000000), v1b1(0x1)
    0x1b9: v1b9(0x4) = CONST 
    0x1bb: v1bb = CALLDATALOAD v1b9(0x4)
    0x1bc: v1bc = AND v1bb, v1b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bd: v1bd(0x516) = CONST 
    0x1c0: JUMP v1bd(0x516)

    Begin block 0x516
    prev=[0x1ad], succ=[0x6c71]
    =================================
    0x517: v517(0x0) = CONST 
    0x519: v519(0x20) = CONST 
    0x51d: MSTORE v519(0x20), v517(0x0)
    0x520: MSTORE v517(0x0), v1bc
    0x521: v521(0x40) = CONST 
    0x524: v524 = SHA3 v517(0x0), v521(0x40)
    0x525: v525 = SLOAD v524
    0x527: JUMP v1ae(0x6c71)

    Begin block 0x6c71
    prev=[0x516], succ=[]
    =================================
    0x6c72: v6c72(0x40) = CONST 
    0x6c74: v6c74 = MLOAD v6c72(0x40)
    0x6c77: MSTORE v6c74, v525
    0x6c78: v6c78(0x20) = CONST 
    0x6c7a: v6c7a = ADD v6c78(0x20), v6c74
    0x6c7b: v6c7b(0x40) = CONST 
    0x6c7d: v6c7d = MLOAD v6c7b(0x40)
    0x6c80: v6c80 = SUB v6c7a, v6c7d
    0x6c82: RETURN v6c7d, v6c80

}

function reinvestProfit()() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c8, 0x1cc]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1c1], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1c1], succ=[0x528]
    =================================
    0x1cd: v1cd(0x6ca2) = CONST 
    0x1d0: v1d0(0x528) = CONST 
    0x1d3: JUMP v1d0(0x528)

    Begin block 0x528
    prev=[0x1cc], succ=[0x533]
    =================================
    0x529: v529(0x0) = CONST 
    0x52b: v52b(0x533) = CONST 
    0x52e: v52e = CALLER 
    0x52f: v52f(0x4ad) = CONST 
    0x532: v532_0 = CALLPRIVATE v52f(0x4ad), v52e, v52b(0x533)

    Begin block 0x533
    prev=[0x528], succ=[0x53e, 0x542]
    =================================
    0x536: v536(0x0) = CONST 
    0x539: v539 = GT v532_0, v536(0x0)
    0x53a: v53a(0x542) = CONST 
    0x53d: JUMPI v53a(0x542), v539

    Begin block 0x53e
    prev=[0x533], succ=[]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x541: REVERT v53e(0x0), v53e(0x0)

    Begin block 0x542
    prev=[0x533], succ=[0x571]
    =================================
    0x543: v543(0x1) = CONST 
    0x545: v545(0xa0) = CONST 
    0x547: v547(0x2) = CONST 
    0x549: v549(0x10000000000000000000000000000000000000000) = EXP v547(0x2), v545(0xa0)
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v549(0x10000000000000000000000000000000000000000), v543(0x1)
    0x54b: v54b = CALLER 
    0x54c: v54c = AND v54b, v54a(0xffffffffffffffffffffffffffffffffffffffff)
    0x54d: v54d(0x0) = CONST 
    0x551: MSTORE v54d(0x0), v54c
    0x552: v552(0x1) = CONST 
    0x554: v554(0x20) = CONST 
    0x558: MSTORE v554(0x20), v552(0x1)
    0x559: v559(0x40) = CONST 
    0x55d: v55d = SHA3 v54d(0x0), v559(0x40)
    0x55e: v55e = TIMESTAMP 
    0x560: SSTORE v55d, v55e
    0x564: MSTORE v554(0x20), v54d(0x0)
    0x566: v566 = SHA3 v54d(0x0), v559(0x40)
    0x567: v567 = SLOAD v566
    0x568: v568(0x571) = CONST 
    0x56d: v56d(0x617) = CONST 
    0x570: v570_0 = CALLPRIVATE v56d(0x617), v532_0, v567, v568(0x571)

    Begin block 0x571
    prev=[0x542], succ=[0x6ca2]
    =================================
    0x572: v572(0x1) = CONST 
    0x574: v574(0xa0) = CONST 
    0x576: v576(0x2) = CONST 
    0x578: v578(0x10000000000000000000000000000000000000000) = EXP v576(0x2), v574(0xa0)
    0x579: v579(0xffffffffffffffffffffffffffffffffffffffff) = SUB v578(0x10000000000000000000000000000000000000000), v572(0x1)
    0x57a: v57a = CALLER 
    0x57b: v57b = AND v57a, v579(0xffffffffffffffffffffffffffffffffffffffff)
    0x57c: v57c(0x0) = CONST 
    0x580: MSTORE v57c(0x0), v57b
    0x581: v581(0x20) = CONST 
    0x585: MSTORE v581(0x20), v57c(0x0)
    0x586: v586(0x40) = CONST 
    0x589: v589 = SHA3 v57c(0x0), v586(0x40)
    0x58a: SSTORE v589, v570_0
    0x58c: JUMP v1cd(0x6ca2)

    Begin block 0x6ca2
    prev=[0x571], succ=[]
    =================================
    0x6ca3: STOP 

}

function withdrawAffiliateCommision()() public {
    Begin block 0x1d4
    prev=[], succ=[0x1db, 0x1df]
    =================================
    0x1d5: v1d5 = CALLVALUE 
    0x1d6: v1d6 = ISZERO v1d5
    0x1d7: v1d7(0x1df) = CONST 
    0x1da: JUMPI v1d7(0x1df), v1d6

    Begin block 0x1db
    prev=[0x1d4], succ=[]
    =================================
    0x1db: v1db(0x0) = CONST 
    0x1de: REVERT v1db(0x0), v1db(0x0)

    Begin block 0x1df
    prev=[0x1d4], succ=[0x6cc3]
    =================================
    0x1e0: v1e0(0x6cc3) = CONST 
    0x1e3: v1e3(0x58d) = CONST 
    0x1e6: CALLPRIVATE v1e3(0x58d), v1e0(0x6cc3)

    Begin block 0x6cc3
    prev=[0x1df], succ=[]
    =================================
    0x6cc4: STOP 

}

function 0x1f5(v1f5arg0) private {
    Begin block 0x1f5
    prev=[], succ=[0x200]
    =================================
    0x1f6: v1f6(0x0) = CONST 
    0x1f8: v1f8(0x200) = CONST 
    0x1fb: v1fb = CALLER 
    0x1fc: v1fc(0x4ad) = CONST 
    0x1ff: v1ff_0 = CALLPRIVATE v1fc(0x4ad), v1fb, v1f8(0x200)

    Begin block 0x200
    prev=[0x1f5], succ=[0x20b, 0x20f]
    =================================
    0x203: v203(0x0) = CONST 
    0x206: v206 = GT v1ff_0, v203(0x0)
    0x207: v207(0x20f) = CONST 
    0x20a: JUMPI v207(0x20f), v206

    Begin block 0x20b
    prev=[0x200], succ=[]
    =================================
    0x20b: v20b(0x0) = CONST 
    0x20e: REVERT v20b(0x0), v20b(0x0)

    Begin block 0x20f
    prev=[0x200], succ=[0x24f, 0x6ce4]
    =================================
    0x210: v210(0x1) = CONST 
    0x212: v212(0xa0) = CONST 
    0x214: v214(0x2) = CONST 
    0x216: v216(0x10000000000000000000000000000000000000000) = EXP v214(0x2), v212(0xa0)
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffff) = SUB v216(0x10000000000000000000000000000000000000000), v210(0x1)
    0x218: v218 = CALLER 
    0x219: v219 = AND v218, v217(0xffffffffffffffffffffffffffffffffffffffff)
    0x21a: v21a(0x0) = CONST 
    0x21e: MSTORE v21a(0x0), v219
    0x21f: v21f(0x1) = CONST 
    0x221: v221(0x20) = CONST 
    0x223: MSTORE v221(0x20), v21f(0x1)
    0x224: v224(0x40) = CONST 
    0x229: v229 = SHA3 v21a(0x0), v224(0x40)
    0x22a: v22a = TIMESTAMP 
    0x22c: SSTORE v229, v22a
    0x22e: v22e = ISZERO v1ff_0
    0x22f: v22f(0x8fc) = CONST 
    0x232: v232 = MUL v22f(0x8fc), v22e
    0x236: v236 = MLOAD v224(0x40)
    0x237: v237(0x0) = CONST 
    0x239: v239(0x40) = CONST 
    0x23b: v23b = MLOAD v239(0x40)
    0x23e: v23e = SUB v236, v23b
    0x243: v243 = CALL v232, v219, v1ff_0, v23b, v23e, v23b, v237(0x0)
    0x249: v249 = ISZERO v243
    0x24a: v24a = ISZERO v249
    0x24b: v24b(0x6ce4) = CONST 
    0x24e: JUMPI v24b(0x6ce4), v24a

    Begin block 0x24f
    prev=[0x20f], succ=[]
    =================================
    0x24f: v24f(0x0) = CONST 
    0x252: REVERT v24f(0x0), v24f(0x0)

    Begin block 0x6ce4
    prev=[0x20f], succ=[]
    =================================
    0x6ce6: RETURNPRIVATE v1f5arg0

}

function 0x284(v284arg0) private {
    Begin block 0x284
    prev=[], succ=[0x28f]
    =================================
    0x285: v285(0x0) = CONST 
    0x287: v287(0x28f) = CONST 
    0x28a: v28a = CALLER 
    0x28b: v28b(0x4ad) = CONST 
    0x28e: v28e_0 = CALLPRIVATE v28b(0x4ad), v28a, v287(0x28f)

    Begin block 0x28f
    prev=[0x284], succ=[]
    =================================
    0x293: RETURNPRIVATE v284arg0, v28e_0

}

function 0x4ad(v4adarg0, v4adarg1) private {
    Begin block 0x4ad
    prev=[], succ=[0x626]
    =================================
    0x4ae: v4ae(0x1) = CONST 
    0x4b0: v4b0(0xa0) = CONST 
    0x4b2: v4b2(0x2) = CONST 
    0x4b4: v4b4(0x10000000000000000000000000000000000000000) = EXP v4b2(0x2), v4b0(0xa0)
    0x4b5: v4b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b4(0x10000000000000000000000000000000000000000), v4ae(0x1)
    0x4b7: v4b7 = AND v4adarg0, v4b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b8: v4b8(0x0) = CONST 
    0x4bc: MSTORE v4b8(0x0), v4b7
    0x4bd: v4bd(0x1) = CONST 
    0x4bf: v4bf(0x20) = CONST 
    0x4c1: MSTORE v4bf(0x20), v4bd(0x1)
    0x4c2: v4c2(0x40) = CONST 
    0x4c5: v4c5 = SHA3 v4b8(0x0), v4c2(0x40)
    0x4c6: v4c6 = SLOAD v4c5
    0x4c9: v4c9(0x4d3) = CONST 
    0x4cd: v4cd = TIMESTAMP 
    0x4cf: v4cf(0x626) = CONST 
    0x4d2: JUMP v4cf(0x626)

    Begin block 0x626
    prev=[0x4ad], succ=[0x631, 0x632]
    =================================
    0x627: v627(0x0) = CONST 
    0x62b: v62b = GT v4c6, v4cd
    0x62c: v62c = ISZERO v62b
    0x62d: v62d(0x632) = CONST 
    0x630: JUMPI v62d(0x632), v62c

    Begin block 0x631
    prev=[0x626], succ=[]
    =================================
    0x631: THROW 

    Begin block 0x632
    prev=[0x626], succ=[0x4d3]
    =================================
    0x635: v635 = SUB v4cd, v4c6
    0x637: JUMP v4c9(0x4d3)

    Begin block 0x4d3
    prev=[0x632], succ=[0x506]
    =================================
    0x4d6: v4d6(0x6d06) = CONST 
    0x4d9: v4d9(0x506) = CONST 
    0x4dd: v4dd(0x0) = CONST 
    0x4e1: v4e1(0x1) = CONST 
    0x4e3: v4e3(0xa0) = CONST 
    0x4e5: v4e5(0x2) = CONST 
    0x4e7: v4e7(0x10000000000000000000000000000000000000000) = EXP v4e5(0x2), v4e3(0xa0)
    0x4e8: v4e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e7(0x10000000000000000000000000000000000000000), v4e1(0x1)
    0x4e9: v4e9 = AND v4e8(0xffffffffffffffffffffffffffffffffffffffff), v4adarg0
    0x4ea: v4ea(0x1) = CONST 
    0x4ec: v4ec(0xa0) = CONST 
    0x4ee: v4ee(0x2) = CONST 
    0x4f0: v4f0(0x10000000000000000000000000000000000000000) = EXP v4ee(0x2), v4ec(0xa0)
    0x4f1: v4f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f0(0x10000000000000000000000000000000000000000), v4ea(0x1)
    0x4f2: v4f2 = AND v4f1(0xffffffffffffffffffffffffffffffffffffffff), v4e9
    0x4f4: MSTORE v4dd(0x0), v4f2
    0x4f5: v4f5(0x20) = CONST 
    0x4f7: v4f7(0x20) = ADD v4f5(0x20), v4dd(0x0)
    0x4fa: MSTORE v4f7(0x20), v4dd(0x0)
    0x4fb: v4fb(0x20) = CONST 
    0x4fd: v4fd(0x40) = ADD v4fb(0x20), v4f7(0x20)
    0x4fe: v4fe(0x0) = CONST 
    0x500: v500 = SHA3 v4fe(0x0), v4fd(0x40)
    0x501: v501 = SLOAD v500
    0x502: v502(0x638) = CONST 
    0x505: v505_0 = CALLPRIVATE v502(0x638), v501, v635, v4d9(0x506)

    Begin block 0x506
    prev=[0x4d3], succ=[0x6d06]
    =================================
    0x507: v507(0x54600) = CONST 
    0x50b: v50b(0x5fb) = CONST 
    0x50e: v50e_0 = CALLPRIVATE v50b(0x5fb), v507(0x54600), v505_0, v4d6(0x6d06)

    Begin block 0x6d06
    prev=[0x506], succ=[]
    =================================
    0x6d0c: RETURNPRIVATE v4adarg1, v50e_0

}

function 0x58d(v58darg0) private {
    Begin block 0x58d
    prev=[], succ=[0x5ae, 0x5b2]
    =================================
    0x58e: v58e(0x1) = CONST 
    0x590: v590(0xa0) = CONST 
    0x592: v592(0x2) = CONST 
    0x594: v594(0x10000000000000000000000000000000000000000) = EXP v592(0x2), v590(0xa0)
    0x595: v595(0xffffffffffffffffffffffffffffffffffffffff) = SUB v594(0x10000000000000000000000000000000000000000), v58e(0x1)
    0x596: v596 = CALLER 
    0x597: v597 = AND v596, v595(0xffffffffffffffffffffffffffffffffffffffff)
    0x598: v598(0x0) = CONST 
    0x59c: MSTORE v598(0x0), v597
    0x59d: v59d(0x2) = CONST 
    0x59f: v59f(0x20) = CONST 
    0x5a1: MSTORE v59f(0x20), v59d(0x2)
    0x5a2: v5a2(0x40) = CONST 
    0x5a5: v5a5 = SHA3 v598(0x0), v5a2(0x40)
    0x5a6: v5a6 = SLOAD v5a5
    0x5a9: v5a9 = GT v5a6, v598(0x0)
    0x5aa: v5aa(0x5b2) = CONST 
    0x5ad: JUMPI v5aa(0x5b2), v5a9

    Begin block 0x5ae
    prev=[0x58d], succ=[]
    =================================
    0x5ae: v5ae(0x0) = CONST 
    0x5b1: REVERT v5ae(0x0), v5ae(0x0)

    Begin block 0x5b2
    prev=[0x58d], succ=[0x5f7, 0x6d2c]
    =================================
    0x5b4: v5b4(0x1) = CONST 
    0x5b6: v5b6(0xa0) = CONST 
    0x5b8: v5b8(0x2) = CONST 
    0x5ba: v5ba(0x10000000000000000000000000000000000000000) = EXP v5b8(0x2), v5b6(0xa0)
    0x5bb: v5bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ba(0x10000000000000000000000000000000000000000), v5b4(0x1)
    0x5bc: v5bc = CALLER 
    0x5bd: v5bd = AND v5bc, v5bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x5be: v5be(0x0) = CONST 
    0x5c2: MSTORE v5be(0x0), v5bd
    0x5c3: v5c3(0x2) = CONST 
    0x5c5: v5c5(0x20) = CONST 
    0x5c7: MSTORE v5c5(0x20), v5c3(0x2)
    0x5c8: v5c8(0x40) = CONST 
    0x5cc: v5cc = SHA3 v5be(0x0), v5c8(0x40)
    0x5ce: v5ce = SLOAD v5cc
    0x5d1: SSTORE v5cc, v5be(0x0)
    0x5d6: v5d6 = ISZERO v5ce
    0x5d7: v5d7(0x8fc) = CONST 
    0x5da: v5da = MUL v5d7(0x8fc), v5d6
    0x5de: v5de = MLOAD v5c8(0x40)
    0x5df: v5df(0x0) = CONST 
    0x5e1: v5e1(0x40) = CONST 
    0x5e3: v5e3 = MLOAD v5e1(0x40)
    0x5e6: v5e6 = SUB v5de, v5e3
    0x5eb: v5eb = CALL v5da, v5bd, v5ce, v5e3, v5e6, v5e3, v5df(0x0)
    0x5f1: v5f1 = ISZERO v5eb
    0x5f2: v5f2 = ISZERO v5f1
    0x5f3: v5f3(0x6d2c) = CONST 
    0x5f6: JUMPI v5f3(0x6d2c), v5f2

    Begin block 0x5f7
    prev=[0x5b2], succ=[]
    =================================
    0x5f7: v5f7(0x0) = CONST 
    0x5fa: REVERT v5f7(0x0), v5f7(0x0)

    Begin block 0x6d2c
    prev=[0x5b2], succ=[]
    =================================
    0x6d2e: RETURNPRIVATE v58darg0

}

function 0x5fb(v5fbarg0, v5fbarg1, v5fbarg2) private {
    Begin block 0x5fb
    prev=[], succ=[0x608, 0x609]
    =================================
    0x5fc: v5fc(0x0) = CONST 
    0x602: v602 = ISZERO v5fbarg0
    0x603: v603 = ISZERO v602
    0x604: v604(0x609) = CONST 
    0x607: JUMPI v604(0x609), v603

    Begin block 0x608
    prev=[0x5fb], succ=[]
    =================================
    0x608: THROW 

    Begin block 0x609
    prev=[0x5fb], succ=[0x6dc0]
    =================================
    0x60a: v60a = DIV v5fbarg1, v5fbarg0
    0x353c: v353c(0x6dc0) = CONST 
    0x355c: JUMP v353c(0x6dc0)

    Begin block 0x6dc0
    prev=[0x609], succ=[]
    =================================
    0x6dc6: RETURNPRIVATE v5fbarg2, v60a

}

function 0x617(v617arg0, v617arg1, v617arg2) private {
    Begin block 0x617
    prev=[], succ=[0x625, 0x6d4e]
    =================================
    0x618: v618(0x0) = CONST 
    0x61c: v61c = ADD v617arg0, v617arg1
    0x61f: v61f = LT v61c, v617arg1
    0x620: v620 = ISZERO v61f
    0x621: v621(0x6d4e) = CONST 
    0x624: JUMPI v621(0x6d4e), v620

    Begin block 0x625
    prev=[0x617], succ=[]
    =================================
    0x625: THROW 

    Begin block 0x6d4e
    prev=[0x617], succ=[]
    =================================
    0x6d54: RETURNPRIVATE v617arg2, v61c

}

function 0x638(v638arg0, v638arg1, v638arg2) private {
    Begin block 0x638
    prev=[], succ=[0x643, 0x64b]
    =================================
    0x639: v639(0x0) = CONST 
    0x63d: v63d = ISZERO v638arg1
    0x63e: v63e = ISZERO v63d
    0x63f: v63f(0x64b) = CONST 
    0x642: JUMPI v63f(0x64b), v63e

    Begin block 0x643
    prev=[0x638], succ=[0x6d74]
    =================================
    0x643: v643(0x0) = CONST 
    0x647: v647(0x6d74) = CONST 
    0x64a: JUMP v647(0x6d74)

    Begin block 0x6d74
    prev=[0x643], succ=[]
    =================================
    0x6d7a: RETURNPRIVATE v638arg2, v643(0x0)

    Begin block 0x64b
    prev=[0x638], succ=[0x65a, 0x65b]
    =================================
    0x64f: v64f = MUL v638arg0, v638arg1
    0x654: v654 = ISZERO v638arg1
    0x655: v655 = ISZERO v654
    0x656: v656(0x65b) = CONST 
    0x659: JUMPI v656(0x65b), v655

    Begin block 0x65a
    prev=[0x64b], succ=[]
    =================================
    0x65a: THROW 

    Begin block 0x65b
    prev=[0x64b], succ=[0x662, 0x6d9a]
    =================================
    0x65c: v65c = DIV v64f, v638arg1
    0x65d: v65d = EQ v65c, v638arg0
    0x65e: v65e(0x6d9a) = CONST 
    0x661: JUMPI v65e(0x6d9a), v65d

    Begin block 0x662
    prev=[0x65b], succ=[]
    =================================
    0x662: THROW 

    Begin block 0x6d9a
    prev=[0x65b], succ=[]
    =================================
    0x6da0: RETURNPRIVATE v638arg2, v64f

}

function fallback()() public {
    Begin block 0xb9
    prev=[], succ=[]
    =================================
    0xba: vba(0x0) = CONST 
    0xbd: REVERT vba(0x0), vba(0x0)

}

function getBalance()() public {
    Begin block 0xbe
    prev=[], succ=[0xc5, 0xc9]
    =================================
    0xbf: vbf = CALLVALUE 
    0xc0: vc0 = ISZERO vbf
    0xc1: vc1(0xc9) = CONST 
    0xc4: JUMPI vc1(0xc9), vc0

    Begin block 0xc5
    prev=[0xbe], succ=[]
    =================================
    0xc5: vc5(0x0) = CONST 
    0xc8: REVERT vc5(0x0), vc5(0x0)

    Begin block 0xc9
    prev=[0xbe], succ=[0x1e7]
    =================================
    0xca: vca(0x6ad8) = CONST 
    0xcd: vcd(0x1e7) = CONST 
    0xd0: JUMP vcd(0x1e7)

    Begin block 0x1e7
    prev=[0xc9], succ=[0x6ad8]
    =================================
    0x1e8: v1e8(0x1) = CONST 
    0x1ea: v1ea(0xa0) = CONST 
    0x1ec: v1ec(0x2) = CONST 
    0x1ee: v1ee(0x10000000000000000000000000000000000000000) = EXP v1ec(0x2), v1ea(0xa0)
    0x1ef: v1ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ee(0x10000000000000000000000000000000000000000), v1e8(0x1)
    0x1f0: v1f0 = ADDRESS 
    0x1f1: v1f1 = AND v1f0, v1ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f2: v1f2 = BALANCE v1f1
    0x1f4: JUMP vca(0x6ad8)

    Begin block 0x6ad8
    prev=[0x1e7], succ=[]
    =================================
    0x6ad9: v6ad9(0x40) = CONST 
    0x6adb: v6adb = MLOAD v6ad9(0x40)
    0x6ade: MSTORE v6adb, v1f2
    0x6adf: v6adf(0x20) = CONST 
    0x6ae1: v6ae1 = ADD v6adf(0x20), v6adb
    0x6ae2: v6ae2(0x40) = CONST 
    0x6ae4: v6ae4 = MLOAD v6ae2(0x40)
    0x6ae7: v6ae7 = SUB v6ae1, v6ae4
    0x6ae9: RETURN v6ae4, v6ae7

}

function withdraw()() public {
    Begin block 0xe3
    prev=[], succ=[0xea, 0xee]
    =================================
    0xe4: ve4 = CALLVALUE 
    0xe5: ve5 = ISZERO ve4
    0xe6: ve6(0xee) = CONST 
    0xe9: JUMPI ve6(0xee), ve5

    Begin block 0xea
    prev=[0xe3], succ=[]
    =================================
    0xea: vea(0x0) = CONST 
    0xed: REVERT vea(0x0), vea(0x0)

    Begin block 0xee
    prev=[0xe3], succ=[0x6b09]
    =================================
    0xef: vef(0x6b09) = CONST 
    0xf2: vf2(0x1f5) = CONST 
    0xf5: CALLPRIVATE vf2(0x1f5), vef(0x6b09)

    Begin block 0x6b09
    prev=[0xee], succ=[]
    =================================
    0x6b0a: STOP 

}

function getAffiliateCommision()() public {
    Begin block 0xf8
    prev=[], succ=[0xff, 0x103]
    =================================
    0xf9: vf9 = CALLVALUE 
    0xfa: vfa = ISZERO vf9
    0xfb: vfb(0x103) = CONST 
    0xfe: JUMPI vfb(0x103), vfa

    Begin block 0xff
    prev=[0xf8], succ=[]
    =================================
    0xff: vff(0x0) = CONST 
    0x102: REVERT vff(0x0), vff(0x0)

    Begin block 0x103
    prev=[0xf8], succ=[0x256]
    =================================
    0x104: v104(0x6b2a) = CONST 
    0x107: v107(0x256) = CONST 
    0x10a: JUMP v107(0x256)

    Begin block 0x256
    prev=[0x103], succ=[0x6b2a]
    =================================
    0x257: v257(0x1) = CONST 
    0x259: v259(0xa0) = CONST 
    0x25b: v25b(0x2) = CONST 
    0x25d: v25d(0x10000000000000000000000000000000000000000) = EXP v25b(0x2), v259(0xa0)
    0x25e: v25e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25d(0x10000000000000000000000000000000000000000), v257(0x1)
    0x25f: v25f = CALLER 
    0x260: v260 = AND v25f, v25e(0xffffffffffffffffffffffffffffffffffffffff)
    0x261: v261(0x0) = CONST 
    0x265: MSTORE v261(0x0), v260
    0x266: v266(0x2) = CONST 
    0x268: v268(0x20) = CONST 
    0x26a: MSTORE v268(0x20), v266(0x2)
    0x26b: v26b(0x40) = CONST 
    0x26e: v26e = SHA3 v261(0x0), v26b(0x40)
    0x26f: v26f = SLOAD v26e
    0x271: JUMP v104(0x6b2a)

    Begin block 0x6b2a
    prev=[0x256], succ=[]
    =================================
    0x6b2b: v6b2b(0x40) = CONST 
    0x6b2d: v6b2d = MLOAD v6b2b(0x40)
    0x6b30: MSTORE v6b2d, v26f
    0x6b31: v6b31(0x20) = CONST 
    0x6b33: v6b33 = ADD v6b31(0x20), v6b2d
    0x6b34: v6b34(0x40) = CONST 
    0x6b36: v6b36 = MLOAD v6b34(0x40)
    0x6b39: v6b39 = SUB v6b33, v6b36
    0x6b3b: RETURN v6b36, v6b39

}

