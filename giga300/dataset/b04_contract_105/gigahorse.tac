// ---- Gigahorse recovered facts ----
// Contract: b04_contract_105
// Public functions (26):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   STARTING_SHRIMP()  [0xfb05594f]
//   buyEggs()  [0x4f74acfe]
//   calculateEggBuy(uint256,uint256)  [0x26fd8422]
//   calculateEggBuySimple(uint256)  [0x7e56fde5]
//   calculateEggSell(uint256)  [0x8e316327]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   ceoAddress()  [0xa0f8168]
//   ceoDevfund()  [0x93bc771a]
//   claimedEggs(address)  [0x72670361]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getEggsSinceLastHatch(address)  [0xd7c8843b]
//   getFreeShrimp()  [0x23b3c771]
//   getMyEggs()  [0x43ce7422]
//   getMyShrimp()  [0xc2127e03]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryShrimp(address)  [0x7e2cb974]
//   initialized()  [0x158ef93e]
//   lastHatch(address)  [0x467ece79]
//   marketEggs()  [0x2e9392bb]
//   payCeo()  [0x98a26497]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellEggs()  [0x3955f0fe]
// Storage (12 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x4, bytes 1-20, width 20 bytes (address-sized)   [stor0x4_1_20]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (3):
//   getFreeShrimp() guarded by 0x6
//   hatchEggs(address) guarded by 0x9
//   payCeo() guarded by stor0x4_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x22df6]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x129f6: v129f6(0x22df6) = CONST 
    0x12a16: JUMPI v129f6(0x22df6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x237f6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa0f8168) = CONST 
    0x3b: v3b = EQ v34, v35(0xa0f8168)
    0x133f6: v133f6(0x237f6) = CONST 
    0x13416: JUMPI v133f6(0x237f6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x241f6]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0x13df6: v13df6(0x241f6) = CONST 
    0x13e16: JUMPI v13df6(0x241f6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x24bf6]
    =================================
    0x4c: v4c(0x158ef93e) = CONST 
    0x51: v51 = EQ v4c(0x158ef93e), v34
    0x147f6: v147f6(0x24bf6) = CONST 
    0x14816: JUMPI v147f6(0x24bf6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x255f6]
    =================================
    0x57: v57(0x229824c4) = CONST 
    0x5c: v5c = EQ v57(0x229824c4), v34
    0x151f6: v151f6(0x255f6) = CONST 
    0x15216: JUMPI v151f6(0x255f6), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x25ff6]
    =================================
    0x62: v62(0x23b3c771) = CONST 
    0x67: v67 = EQ v62(0x23b3c771), v34
    0x15bf6: v15bf6(0x25ff6) = CONST 
    0x15c16: JUMPI v15bf6(0x25ff6), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x269f6]
    =================================
    0x6d: v6d(0x26fd8422) = CONST 
    0x72: v72 = EQ v6d(0x26fd8422), v34
    0x165f6: v165f6(0x269f6) = CONST 
    0x16616: JUMPI v165f6(0x269f6), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x273f6]
    =================================
    0x78: v78(0x2e9392bb) = CONST 
    0x7d: v7d = EQ v78(0x2e9392bb), v34
    0x16ff6: v16ff6(0x273f6) = CONST 
    0x17016: JUMPI v16ff6(0x273f6), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x27df6]
    =================================
    0x83: v83(0x3955f0fe) = CONST 
    0x88: v88 = EQ v83(0x3955f0fe), v34
    0x179f6: v179f6(0x27df6) = CONST 
    0x17a16: JUMPI v179f6(0x27df6), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x287f6]
    =================================
    0x8e: v8e(0x3b653755) = CONST 
    0x93: v93 = EQ v8e(0x3b653755), v34
    0x183f6: v183f6(0x287f6) = CONST 
    0x18416: JUMPI v183f6(0x287f6), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x291f6]
    =================================
    0x99: v99(0x3bc0461a) = CONST 
    0x9e: v9e = EQ v99(0x3bc0461a), v34
    0x18df6: v18df6(0x291f6) = CONST 
    0x18e16: JUMPI v18df6(0x291f6), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x29bf6]
    =================================
    0xa4: va4(0x3ec862a8) = CONST 
    0xa9: va9 = EQ va4(0x3ec862a8), v34
    0x197f6: v197f6(0x29bf6) = CONST 
    0x19816: JUMPI v197f6(0x29bf6), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2a5f6]
    =================================
    0xaf: vaf(0x43ce7422) = CONST 
    0xb4: vb4 = EQ vaf(0x43ce7422), v34
    0x1a1f6: v1a1f6(0x2a5f6) = CONST 
    0x1a216: JUMPI v1a1f6(0x2a5f6), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2aff6]
    =================================
    0xba: vba(0x467ece79) = CONST 
    0xbf: vbf = EQ vba(0x467ece79), v34
    0x1abf6: v1abf6(0x2aff6) = CONST 
    0x1ac16: JUMPI v1abf6(0x2aff6), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2b9f6]
    =================================
    0xc5: vc5(0x4f74acfe) = CONST 
    0xca: vca = EQ vc5(0x4f74acfe), v34
    0x1b5f6: v1b5f6(0x2b9f6) = CONST 
    0x1b616: JUMPI v1b5f6(0x2b9f6), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2c3f6]
    =================================
    0xd0: vd0(0x72670361) = CONST 
    0xd5: vd5 = EQ vd0(0x72670361), v34
    0x1bff6: v1bff6(0x2c3f6) = CONST 
    0x1c016: JUMPI v1bff6(0x2c3f6), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2cdf6]
    =================================
    0xdb: vdb(0x732e77d0) = CONST 
    0xe0: ve0 = EQ vdb(0x732e77d0), v34
    0x1c9f6: v1c9f6(0x2cdf6) = CONST 
    0x1ca16: JUMPI v1c9f6(0x2cdf6), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2d7f6]
    =================================
    0xe6: ve6(0x7e2cb974) = CONST 
    0xeb: veb = EQ ve6(0x7e2cb974), v34
    0x1d3f6: v1d3f6(0x2d7f6) = CONST 
    0x1d416: JUMPI v1d3f6(0x2d7f6), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2e1f6]
    =================================
    0xf1: vf1(0x7e56fde5) = CONST 
    0xf6: vf6 = EQ vf1(0x7e56fde5), v34
    0x1ddf6: v1ddf6(0x2e1f6) = CONST 
    0x1de16: JUMPI v1ddf6(0x2e1f6), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x2ebf6]
    =================================
    0xfc: vfc(0x8e316327) = CONST 
    0x101: v101 = EQ vfc(0x8e316327), v34
    0x1e7f6: v1e7f6(0x2ebf6) = CONST 
    0x1e816: JUMPI v1e7f6(0x2ebf6), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x2f5f6]
    =================================
    0x107: v107(0x93bc771a) = CONST 
    0x10c: v10c = EQ v107(0x93bc771a), v34
    0x1f1f6: v1f1f6(0x2f5f6) = CONST 
    0x1f216: JUMPI v1f1f6(0x2f5f6), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x2fff6]
    =================================
    0x112: v112(0x98a26497) = CONST 
    0x117: v117 = EQ v112(0x98a26497), v34
    0x1fbf6: v1fbf6(0x2fff6) = CONST 
    0x1fc16: JUMPI v1fbf6(0x2fff6), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x309f6]
    =================================
    0x11d: v11d(0x9ca423b3) = CONST 
    0x122: v122 = EQ v11d(0x9ca423b3), v34
    0x205f6: v205f6(0x309f6) = CONST 
    0x20616: JUMPI v205f6(0x309f6), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x313f6]
    =================================
    0x128: v128(0xc2127e03) = CONST 
    0x12d: v12d = EQ v128(0xc2127e03), v34
    0x20ff6: v20ff6(0x313f6) = CONST 
    0x21016: JUMPI v20ff6(0x313f6), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x31df6]
    =================================
    0x133: v133(0xd7c8843b) = CONST 
    0x138: v138 = EQ v133(0xd7c8843b), v34
    0x219f6: v219f6(0x31df6) = CONST 
    0x21a16: JUMPI v219f6(0x31df6), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x22df6, 0x327f6]
    =================================
    0x13e: v13e(0xfb05594f) = CONST 
    0x143: v143 = EQ v13e(0xfb05594f), v34
    0x223f6: v223f6(0x327f6) = CONST 
    0x22416: JUMPI v223f6(0x327f6), v143

    Begin block 0x22df6
    prev=[0x0, 0x13d], succ=[]
    =================================
    0x22e16: v22e16(0x148) = CONST 
    0x22e36: CALLPRIVATE v22e16(0x148)

    Begin block 0x327f6
    prev=[0x13d], succ=[]
    =================================
    0x32816: v32816(0x39b) = CONST 
    0x32836: CALLPRIVATE v32816(0x39b)

    Begin block 0x31df6
    prev=[0x132], succ=[]
    =================================
    0x31e16: v31e16(0x37c) = CONST 
    0x31e36: CALLPRIVATE v31e16(0x37c)

    Begin block 0x313f6
    prev=[0x127], succ=[]
    =================================
    0x31416: v31416(0x369) = CONST 
    0x31436: CALLPRIVATE v31416(0x369)

    Begin block 0x309f6
    prev=[0x11c], succ=[]
    =================================
    0x30a16: v30a16(0x34a) = CONST 
    0x30a36: CALLPRIVATE v30a16(0x34a)

    Begin block 0x2fff6
    prev=[0x111], succ=[]
    =================================
    0x30016: v30016(0x342) = CONST 
    0x30036: CALLPRIVATE v30016(0x342)

    Begin block 0x2f5f6
    prev=[0x106], succ=[]
    =================================
    0x2f616: v2f616(0x32f) = CONST 
    0x2f636: CALLPRIVATE v2f616(0x32f)

    Begin block 0x2ebf6
    prev=[0xfb], succ=[]
    =================================
    0x2ec16: v2ec16(0x319) = CONST 
    0x2ec36: CALLPRIVATE v2ec16(0x319)

    Begin block 0x2e1f6
    prev=[0xf0], succ=[]
    =================================
    0x2e216: v2e216(0x303) = CONST 
    0x2e236: CALLPRIVATE v2e216(0x303)

    Begin block 0x2d7f6
    prev=[0xe5], succ=[]
    =================================
    0x2d816: v2d816(0x2e4) = CONST 
    0x2d836: CALLPRIVATE v2d816(0x2e4)

    Begin block 0x2cdf6
    prev=[0xda], succ=[]
    =================================
    0x2ce16: v2ce16(0x2d1) = CONST 
    0x2ce36: CALLPRIVATE v2ce16(0x2d1)

    Begin block 0x2c3f6
    prev=[0xcf], succ=[]
    =================================
    0x2c416: v2c416(0x2b2) = CONST 
    0x2c436: CALLPRIVATE v2c416(0x2b2)

    Begin block 0x2b9f6
    prev=[0xc4], succ=[]
    =================================
    0x2ba16: v2ba16(0x2aa) = CONST 
    0x2ba36: CALLPRIVATE v2ba16(0x2aa)

    Begin block 0x2aff6
    prev=[0xb9], succ=[]
    =================================
    0x2b016: v2b016(0x28b) = CONST 
    0x2b036: CALLPRIVATE v2b016(0x28b)

    Begin block 0x2a5f6
    prev=[0xae], succ=[]
    =================================
    0x2a616: v2a616(0x278) = CONST 
    0x2a636: CALLPRIVATE v2a616(0x278)

    Begin block 0x29bf6
    prev=[0xa3], succ=[]
    =================================
    0x29c16: v29c16(0x259) = CONST 
    0x29c36: CALLPRIVATE v29c16(0x259)

    Begin block 0x291f6
    prev=[0x98], succ=[]
    =================================
    0x29216: v29216(0x243) = CONST 
    0x29236: CALLPRIVATE v29216(0x243)

    Begin block 0x287f6
    prev=[0x8d], succ=[]
    =================================
    0x28816: v28816(0x238) = CONST 
    0x28836: CALLPRIVATE v28816(0x238)

    Begin block 0x27df6
    prev=[0x82], succ=[]
    =================================
    0x27e16: v27e16(0x225) = CONST 
    0x27e36: CALLPRIVATE v27e16(0x225)

    Begin block 0x273f6
    prev=[0x77], succ=[]
    =================================
    0x27416: v27416(0x212) = CONST 
    0x27436: CALLPRIVATE v27416(0x212)

    Begin block 0x269f6
    prev=[0x6c], succ=[]
    =================================
    0x26a16: v26a16(0x1f9) = CONST 
    0x26a36: CALLPRIVATE v26a16(0x1f9)

    Begin block 0x25ff6
    prev=[0x61], succ=[]
    =================================
    0x26016: v26016(0x1e4) = CONST 
    0x26036: CALLPRIVATE v26016(0x1e4)

    Begin block 0x255f6
    prev=[0x56], succ=[]
    =================================
    0x25616: v25616(0x1c8) = CONST 
    0x25636: CALLPRIVATE v25616(0x1c8)

    Begin block 0x24bf6
    prev=[0x4b], succ=[]
    =================================
    0x24c16: v24c16(0x1a1) = CONST 
    0x24c36: CALLPRIVATE v24c16(0x1a1)

    Begin block 0x241f6
    prev=[0x40], succ=[]
    =================================
    0x24216: v24216(0x17c) = CONST 
    0x24236: CALLPRIVATE v24216(0x17c)

    Begin block 0x237f6
    prev=[0xd], succ=[]
    =================================
    0x23816: v23816(0x14d) = CONST 
    0x23836: CALLPRIVATE v23816(0x14d)

}

function fallback()() public {
    Begin block 0x148
    prev=[], succ=[]
    =================================
    0x149: v149(0x0) = CONST 
    0x14c: REVERT v149(0x0), v149(0x0)

}

function ceoAddress()() public {
    Begin block 0x14d
    prev=[], succ=[0x154, 0x158]
    =================================
    0x14e: v14e = CALLVALUE 
    0x14f: v14f = ISZERO v14e
    0x150: v150(0x158) = CONST 
    0x153: JUMPI v150(0x158), v14f

    Begin block 0x154
    prev=[0x14d], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

    Begin block 0x158
    prev=[0x14d], succ=[0x3ae]
    =================================
    0x159: v159(0x50d4) = CONST 
    0x15c: v15c(0x3ae) = CONST 
    0x15f: JUMP v15c(0x3ae)

    Begin block 0x3ae
    prev=[0x158], succ=[0x50d4]
    =================================
    0x3af: v3af(0x4) = CONST 
    0x3b1: v3b1 = SLOAD v3af(0x4)
    0x3b2: v3b2(0x100) = CONST 
    0x3b6: v3b6 = DIV v3b1, v3b2(0x100)
    0x3b7: v3b7(0x1) = CONST 
    0x3b9: v3b9(0xa0) = CONST 
    0x3bb: v3bb(0x2) = CONST 
    0x3bd: v3bd(0x10000000000000000000000000000000000000000) = EXP v3bb(0x2), v3b9(0xa0)
    0x3be: v3be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bd(0x10000000000000000000000000000000000000000), v3b7(0x1)
    0x3bf: v3bf = AND v3be(0xffffffffffffffffffffffffffffffffffffffff), v3b6
    0x3c1: JUMP v159(0x50d4)

    Begin block 0x50d4
    prev=[0x3ae], succ=[]
    =================================
    0x50d5: v50d5(0x40) = CONST 
    0x50d7: v50d7 = MLOAD v50d5(0x40)
    0x50d8: v50d8(0x1) = CONST 
    0x50da: v50da(0xa0) = CONST 
    0x50dc: v50dc(0x2) = CONST 
    0x50de: v50de(0x10000000000000000000000000000000000000000) = EXP v50dc(0x2), v50da(0xa0)
    0x50df: v50df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50de(0x10000000000000000000000000000000000000000), v50d8(0x1)
    0x50e2: v50e2 = AND v3bf, v50df(0xffffffffffffffffffffffffffffffffffffffff)
    0x50e4: MSTORE v50d7, v50e2
    0x50e5: v50e5(0x20) = CONST 
    0x50e7: v50e7 = ADD v50e5(0x20), v50d7
    0x50e8: v50e8(0x40) = CONST 
    0x50ea: v50ea = MLOAD v50e8(0x40)
    0x50ed: v50ed = SUB v50e7, v50ea
    0x50ef: RETURN v50ea, v50ed

}

function getBalance()() public {
    Begin block 0x17c
    prev=[], succ=[0x183, 0x187]
    =================================
    0x17d: v17d = CALLVALUE 
    0x17e: v17e = ISZERO v17d
    0x17f: v17f(0x187) = CONST 
    0x182: JUMPI v17f(0x187), v17e

    Begin block 0x183
    prev=[0x17c], succ=[]
    =================================
    0x183: v183(0x0) = CONST 
    0x186: REVERT v183(0x0), v183(0x0)

    Begin block 0x187
    prev=[0x17c], succ=[0x3c2]
    =================================
    0x188: v188(0x510f) = CONST 
    0x18b: v18b(0x3c2) = CONST 
    0x18e: JUMP v18b(0x3c2)

    Begin block 0x3c2
    prev=[0x187], succ=[0x510f]
    =================================
    0x3c3: v3c3(0x1) = CONST 
    0x3c5: v3c5(0xa0) = CONST 
    0x3c7: v3c7(0x2) = CONST 
    0x3c9: v3c9(0x10000000000000000000000000000000000000000) = EXP v3c7(0x2), v3c5(0xa0)
    0x3ca: v3ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c9(0x10000000000000000000000000000000000000000), v3c3(0x1)
    0x3cb: v3cb = ADDRESS 
    0x3cc: v3cc = AND v3cb, v3ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x3cd: v3cd = BALANCE v3cc
    0x3cf: JUMP v188(0x510f)

    Begin block 0x510f
    prev=[0x3c2], succ=[]
    =================================
    0x5110: v5110(0x40) = CONST 
    0x5112: v5112 = MLOAD v5110(0x40)
    0x5115: MSTORE v5112, v3cd
    0x5116: v5116(0x20) = CONST 
    0x5118: v5118 = ADD v5116(0x20), v5112
    0x5119: v5119(0x40) = CONST 
    0x511b: v511b = MLOAD v5119(0x40)
    0x511e: v511e = SUB v5118, v511b
    0x5120: RETURN v511b, v511e

}

function initialized()() public {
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
    prev=[0x1a1], succ=[0x3d0]
    =================================
    0x1ad: v1ad(0x1b4) = CONST 
    0x1b0: v1b0(0x3d0) = CONST 
    0x1b3: JUMP v1b0(0x3d0)

    Begin block 0x3d0
    prev=[0x1ac], succ=[0x1b4]
    =================================
    0x3d1: v3d1(0x4) = CONST 
    0x3d3: v3d3 = SLOAD v3d1(0x4)
    0x3d4: v3d4(0xff) = CONST 
    0x3d6: v3d6 = AND v3d4(0xff), v3d3
    0x3d8: JUMP v1ad(0x1b4)

    Begin block 0x1b4
    prev=[0x3d0], succ=[]
    =================================
    0x1b5: v1b5(0x40) = CONST 
    0x1b7: v1b7 = MLOAD v1b5(0x40)
    0x1b9: v1b9 = ISZERO v3d6
    0x1ba: v1ba = ISZERO v1b9
    0x1bc: MSTORE v1b7, v1ba
    0x1bd: v1bd(0x20) = CONST 
    0x1bf: v1bf = ADD v1bd(0x20), v1b7
    0x1c0: v1c0(0x40) = CONST 
    0x1c2: v1c2 = MLOAD v1c0(0x40)
    0x1c5: v1c5 = SUB v1bf, v1c2
    0x1c7: RETURN v1c2, v1c5

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x1c8
    prev=[], succ=[0x1cf, 0x1d3]
    =================================
    0x1c9: v1c9 = CALLVALUE 
    0x1ca: v1ca = ISZERO v1c9
    0x1cb: v1cb(0x1d3) = CONST 
    0x1ce: JUMPI v1cb(0x1d3), v1ca

    Begin block 0x1cf
    prev=[0x1c8], succ=[]
    =================================
    0x1cf: v1cf(0x0) = CONST 
    0x1d2: REVERT v1cf(0x0), v1cf(0x0)

    Begin block 0x1d3
    prev=[0x1c8], succ=[0x5140]
    =================================
    0x1d4: v1d4(0x5140) = CONST 
    0x1d7: v1d7(0x4) = CONST 
    0x1d9: v1d9 = CALLDATALOAD v1d7(0x4)
    0x1da: v1da(0x24) = CONST 
    0x1dc: v1dc = CALLDATALOAD v1da(0x24)
    0x1dd: v1dd(0x44) = CONST 
    0x1df: v1df = CALLDATALOAD v1dd(0x44)
    0x1e0: v1e0(0x3d9) = CONST 
    0x1e3: v1e3_0 = CALLPRIVATE v1e0(0x3d9), v1df, v1dc, v1d9, v1d4(0x5140)

    Begin block 0x5140
    prev=[0x1d3], succ=[]
    =================================
    0x5141: v5141(0x40) = CONST 
    0x5143: v5143 = MLOAD v5141(0x40)
    0x5146: MSTORE v5143, v1e3_0
    0x5147: v5147(0x20) = CONST 
    0x5149: v5149 = ADD v5147(0x20), v5143
    0x514a: v514a(0x40) = CONST 
    0x514c: v514c = MLOAD v514a(0x40)
    0x514f: v514f = SUB v5149, v514c
    0x5151: RETURN v514c, v514f

}

function getFreeShrimp()() public {
    Begin block 0x1e4
    prev=[], succ=[0x1eb, 0x1ef]
    =================================
    0x1e5: v1e5 = CALLVALUE 
    0x1e6: v1e6 = ISZERO v1e5
    0x1e7: v1e7(0x1ef) = CONST 
    0x1ea: JUMPI v1e7(0x1ef), v1e6

    Begin block 0x1eb
    prev=[0x1e4], succ=[]
    =================================
    0x1eb: v1eb(0x0) = CONST 
    0x1ee: REVERT v1eb(0x0), v1eb(0x0)

    Begin block 0x1ef
    prev=[0x1e4], succ=[0x426]
    =================================
    0x1f0: v1f0(0x5171) = CONST 
    0x1f3: v1f3(0x426) = CONST 
    0x1f6: JUMP v1f3(0x426)

    Begin block 0x426
    prev=[0x1ef], succ=[0x433, 0x437]
    =================================
    0x427: v427(0x4) = CONST 
    0x429: v429 = SLOAD v427(0x4)
    0x42a: v42a(0xff) = CONST 
    0x42c: v42c = AND v42a(0xff), v429
    0x42d: v42d = ISZERO v42c
    0x42e: v42e = ISZERO v42d
    0x42f: v42f(0x437) = CONST 
    0x432: JUMPI v42f(0x437), v42e

    Begin block 0x433
    prev=[0x426], succ=[]
    =================================
    0x433: v433(0x0) = CONST 
    0x436: REVERT v433(0x0), v433(0x0)

    Begin block 0x437
    prev=[0x426], succ=[0x456, 0x45a]
    =================================
    0x438: v438(0x1) = CONST 
    0x43a: v43a(0xa0) = CONST 
    0x43c: v43c(0x2) = CONST 
    0x43e: v43e(0x10000000000000000000000000000000000000000) = EXP v43c(0x2), v43a(0xa0)
    0x43f: v43f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43e(0x10000000000000000000000000000000000000000), v438(0x1)
    0x440: v440 = CALLER 
    0x441: v441 = AND v440, v43f(0xffffffffffffffffffffffffffffffffffffffff)
    0x442: v442(0x0) = CONST 
    0x446: MSTORE v442(0x0), v441
    0x447: v447(0x6) = CONST 
    0x449: v449(0x20) = CONST 
    0x44b: MSTORE v449(0x20), v447(0x6)
    0x44c: v44c(0x40) = CONST 
    0x44f: v44f = SHA3 v442(0x0), v44c(0x40)
    0x450: v450 = SLOAD v44f
    0x451: v451 = ISZERO v450
    0x452: v452(0x45a) = CONST 
    0x455: JUMPI v452(0x45a), v451

    Begin block 0x456
    prev=[0x437], succ=[]
    =================================
    0x456: v456(0x0) = CONST 
    0x459: REVERT v456(0x0), v456(0x0)

    Begin block 0x45a
    prev=[0x437], succ=[0x5171]
    =================================
    0x45b: v45b(0x1) = CONST 
    0x45d: v45d(0xa0) = CONST 
    0x45f: v45f(0x2) = CONST 
    0x461: v461(0x10000000000000000000000000000000000000000) = EXP v45f(0x2), v45d(0xa0)
    0x462: v462(0xffffffffffffffffffffffffffffffffffffffff) = SUB v461(0x10000000000000000000000000000000000000000), v45b(0x1)
    0x463: v463 = CALLER 
    0x464: v464 = AND v463, v462(0xffffffffffffffffffffffffffffffffffffffff)
    0x465: v465(0x0) = CONST 
    0x469: MSTORE v465(0x0), v464
    0x46a: v46a(0x8) = CONST 
    0x46c: v46c(0x20) = CONST 
    0x470: MSTORE v46c(0x20), v46a(0x8)
    0x471: v471(0x40) = CONST 
    0x475: v475 = SHA3 v465(0x0), v471(0x40)
    0x476: v476 = TIMESTAMP 
    0x478: SSTORE v475, v476
    0x479: v479(0x1) = CONST 
    0x47b: v47b = SLOAD v479(0x1)
    0x47c: v47c(0x6) = CONST 
    0x480: MSTORE v46c(0x20), v47c(0x6)
    0x483: v483 = SHA3 v465(0x0), v471(0x40)
    0x484: SSTORE v483, v47b
    0x485: JUMP v1f0(0x5171)

    Begin block 0x5171
    prev=[0x45a], succ=[]
    =================================
    0x5172: STOP 

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x1f9
    prev=[], succ=[0x200, 0x204]
    =================================
    0x1fa: v1fa = CALLVALUE 
    0x1fb: v1fb = ISZERO v1fa
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1f9], succ=[]
    =================================
    0x200: v200(0x0) = CONST 
    0x203: REVERT v200(0x0), v200(0x0)

    Begin block 0x204
    prev=[0x1f9], succ=[0x5192]
    =================================
    0x205: v205(0x5192) = CONST 
    0x208: v208(0x4) = CONST 
    0x20a: v20a = CALLDATALOAD v208(0x4)
    0x20b: v20b(0x24) = CONST 
    0x20d: v20d = CALLDATALOAD v20b(0x24)
    0x20e: v20e(0x486) = CONST 
    0x211: v211_0 = CALLPRIVATE v20e(0x486), v20d, v20a, v205(0x5192)

    Begin block 0x5192
    prev=[0x204], succ=[]
    =================================
    0x5193: v5193(0x40) = CONST 
    0x5195: v5195 = MLOAD v5193(0x40)
    0x5198: MSTORE v5195, v211_0
    0x5199: v5199(0x20) = CONST 
    0x519b: v519b = ADD v5199(0x20), v5195
    0x519c: v519c(0x40) = CONST 
    0x519e: v519e = MLOAD v519c(0x40)
    0x51a1: v51a1 = SUB v519b, v519e
    0x51a3: RETURN v519e, v51a1

}

function marketEggs()() public {
    Begin block 0x212
    prev=[], succ=[0x219, 0x21d]
    =================================
    0x213: v213 = CALLVALUE 
    0x214: v214 = ISZERO v213
    0x215: v215(0x21d) = CONST 
    0x218: JUMPI v215(0x21d), v214

    Begin block 0x219
    prev=[0x212], succ=[]
    =================================
    0x219: v219(0x0) = CONST 
    0x21c: REVERT v219(0x0), v219(0x0)

    Begin block 0x21d
    prev=[0x212], succ=[0x49c]
    =================================
    0x21e: v21e(0x51c3) = CONST 
    0x221: v221(0x49c) = CONST 
    0x224: JUMP v221(0x49c)

    Begin block 0x49c
    prev=[0x21d], succ=[0x51c3]
    =================================
    0x49d: v49d(0xa) = CONST 
    0x49f: v49f = SLOAD v49d(0xa)
    0x4a1: JUMP v21e(0x51c3)

    Begin block 0x51c3
    prev=[0x49c], succ=[]
    =================================
    0x51c4: v51c4(0x40) = CONST 
    0x51c6: v51c6 = MLOAD v51c4(0x40)
    0x51c9: MSTORE v51c6, v49f
    0x51ca: v51ca(0x20) = CONST 
    0x51cc: v51cc = ADD v51ca(0x20), v51c6
    0x51cd: v51cd(0x40) = CONST 
    0x51cf: v51cf = MLOAD v51cd(0x40)
    0x51d2: v51d2 = SUB v51cc, v51cf
    0x51d4: RETURN v51cf, v51d2

}

function sellEggs()() public {
    Begin block 0x225
    prev=[], succ=[0x22c, 0x230]
    =================================
    0x226: v226 = CALLVALUE 
    0x227: v227 = ISZERO v226
    0x228: v228(0x230) = CONST 
    0x22b: JUMPI v228(0x230), v227

    Begin block 0x22c
    prev=[0x225], succ=[]
    =================================
    0x22c: v22c(0x0) = CONST 
    0x22f: REVERT v22c(0x0), v22c(0x0)

    Begin block 0x230
    prev=[0x225], succ=[0x51f4]
    =================================
    0x231: v231(0x51f4) = CONST 
    0x234: v234(0x4a2) = CONST 
    0x237: CALLPRIVATE v234(0x4a2), v231(0x51f4)

    Begin block 0x51f4
    prev=[0x230], succ=[]
    =================================
    0x51f5: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x238
    prev=[], succ=[0x57d]
    =================================
    0x239: v239(0x5215) = CONST 
    0x23c: v23c(0x4) = CONST 
    0x23e: v23e = CALLDATALOAD v23c(0x4)
    0x23f: v23f(0x57d) = CONST 
    0x242: JUMP v23f(0x57d)

    Begin block 0x57d
    prev=[0x238], succ=[0x586, 0x58a]
    =================================
    0x57e: v57e(0xa) = CONST 
    0x580: v580 = SLOAD v57e(0xa)
    0x581: v581 = ISZERO v580
    0x582: v582(0x58a) = CONST 
    0x585: JUMPI v582(0x58a), v581

    Begin block 0x586
    prev=[0x57d], succ=[]
    =================================
    0x586: v586(0x0) = CONST 
    0x589: REVERT v586(0x0), v586(0x0)

    Begin block 0x58a
    prev=[0x57d], succ=[0x5215]
    =================================
    0x58b: v58b(0x4) = CONST 
    0x58e: v58e = SLOAD v58b(0x4)
    0x58f: v58f(0xff) = CONST 
    0x591: v591(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v58f(0xff)
    0x592: v592 = AND v591(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v58e
    0x593: v593(0x1) = CONST 
    0x595: v595 = OR v593(0x1), v592
    0x597: SSTORE v58b(0x4), v595
    0x598: v598(0xa) = CONST 
    0x59a: SSTORE v598(0xa), v23e
    0x59b: JUMP v239(0x5215)

    Begin block 0x5215
    prev=[0x58a], succ=[]
    =================================
    0x5216: STOP 

}

function devFee(uint256)() public {
    Begin block 0x243
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x244: v244 = CALLVALUE 
    0x245: v245 = ISZERO v244
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x243], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x243], succ=[0x5236]
    =================================
    0x24f: v24f(0x5236) = CONST 
    0x252: v252(0x4) = CONST 
    0x254: v254 = CALLDATALOAD v252(0x4)
    0x255: v255(0x59c) = CONST 
    0x258: v258_0 = CALLPRIVATE v255(0x59c), v254, v24f(0x5236)

    Begin block 0x5236
    prev=[0x24e], succ=[]
    =================================
    0x5237: v5237(0x40) = CONST 
    0x5239: v5239 = MLOAD v5237(0x40)
    0x523c: MSTORE v5239, v258_0
    0x523d: v523d(0x20) = CONST 
    0x523f: v523f = ADD v523d(0x20), v5239
    0x5240: v5240(0x40) = CONST 
    0x5242: v5242 = MLOAD v5240(0x40)
    0x5245: v5245 = SUB v523f, v5242
    0x5247: RETURN v5242, v5245

}

function hatchEggs(address)() public {
    Begin block 0x259
    prev=[], succ=[0x260, 0x264]
    =================================
    0x25a: v25a = CALLVALUE 
    0x25b: v25b = ISZERO v25a
    0x25c: v25c(0x264) = CONST 
    0x25f: JUMPI v25c(0x264), v25b

    Begin block 0x260
    prev=[0x259], succ=[]
    =================================
    0x260: v260(0x0) = CONST 
    0x263: REVERT v260(0x0), v260(0x0)

    Begin block 0x264
    prev=[0x259], succ=[0x5b9]
    =================================
    0x265: v265(0x5267) = CONST 
    0x268: v268(0x1) = CONST 
    0x26a: v26a(0xa0) = CONST 
    0x26c: v26c(0x2) = CONST 
    0x26e: v26e(0x10000000000000000000000000000000000000000) = EXP v26c(0x2), v26a(0xa0)
    0x26f: v26f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v26e(0x10000000000000000000000000000000000000000), v268(0x1)
    0x270: v270(0x4) = CONST 
    0x272: v272 = CALLDATALOAD v270(0x4)
    0x273: v273 = AND v272, v26f(0xffffffffffffffffffffffffffffffffffffffff)
    0x274: v274(0x5b9) = CONST 
    0x277: JUMP v274(0x5b9)

    Begin block 0x5b9
    prev=[0x264], succ=[0x5cb, 0x5cf]
    =================================
    0x5ba: v5ba(0x4) = CONST 
    0x5bc: v5bc = SLOAD v5ba(0x4)
    0x5bd: v5bd(0x0) = CONST 
    0x5c2: v5c2(0xff) = CONST 
    0x5c4: v5c4 = AND v5c2(0xff), v5bc
    0x5c5: v5c5 = ISZERO v5c4
    0x5c6: v5c6 = ISZERO v5c5
    0x5c7: v5c7(0x5cf) = CONST 
    0x5ca: JUMPI v5c7(0x5cf), v5c6

    Begin block 0x5cb
    prev=[0x5b9], succ=[]
    =================================
    0x5cb: v5cb(0x0) = CONST 
    0x5ce: REVERT v5cb(0x0), v5cb(0x0)

    Begin block 0x5cf
    prev=[0x5b9], succ=[0x5f2, 0x612]
    =================================
    0x5d0: v5d0(0x1) = CONST 
    0x5d2: v5d2(0xa0) = CONST 
    0x5d4: v5d4(0x2) = CONST 
    0x5d6: v5d6(0x10000000000000000000000000000000000000000) = EXP v5d4(0x2), v5d2(0xa0)
    0x5d7: v5d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d6(0x10000000000000000000000000000000000000000), v5d0(0x1)
    0x5d8: v5d8 = CALLER 
    0x5da: v5da = AND v5d7(0xffffffffffffffffffffffffffffffffffffffff), v5d8
    0x5db: v5db(0x0) = CONST 
    0x5df: MSTORE v5db(0x0), v5da
    0x5e0: v5e0(0x9) = CONST 
    0x5e2: v5e2(0x20) = CONST 
    0x5e4: MSTORE v5e2(0x20), v5e0(0x9)
    0x5e5: v5e5(0x40) = CONST 
    0x5e8: v5e8 = SHA3 v5db(0x0), v5e5(0x40)
    0x5e9: v5e9 = SLOAD v5e8
    0x5ea: v5ea = AND v5e9, v5d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5eb: v5eb = ISZERO v5ea
    0x5ed: v5ed = ISZERO v5eb
    0x5ee: v5ee(0x612) = CONST 
    0x5f1: JUMPI v5ee(0x612), v5ed

    Begin block 0x5f2
    prev=[0x5cf], succ=[0x612]
    =================================
    0x5f3: v5f3(0x1) = CONST 
    0x5f5: v5f5(0xa0) = CONST 
    0x5f7: v5f7(0x2) = CONST 
    0x5f9: v5f9(0x10000000000000000000000000000000000000000) = EXP v5f7(0x2), v5f5(0xa0)
    0x5fa: v5fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f9(0x10000000000000000000000000000000000000000), v5f3(0x1)
    0x5fb: v5fb = CALLER 
    0x5fd: v5fd = AND v5fa(0xffffffffffffffffffffffffffffffffffffffff), v5fb
    0x5fe: v5fe(0x0) = CONST 
    0x602: MSTORE v5fe(0x0), v5fd
    0x603: v603(0x9) = CONST 
    0x605: v605(0x20) = CONST 
    0x607: MSTORE v605(0x20), v603(0x9)
    0x608: v608(0x40) = CONST 
    0x60b: v60b = SHA3 v5fe(0x0), v608(0x40)
    0x60c: v60c = SLOAD v60b
    0x60f: v60f = AND v5fa(0xffffffffffffffffffffffffffffffffffffffff), v60c
    0x610: v610 = EQ v60f, v5fd
    0x611: v611 = ISZERO v610
    0x143a: v143a(0x612) = CONST 
    0x145a: JUMP v143a(0x612)

    Begin block 0x612
    prev=[0x5cf, 0x5f2], succ=[0x618, 0x654]
    =================================
    0x612_0x0: v612_0 = PHI v5eb, v611
    0x613: v613 = ISZERO v612_0
    0x614: v614(0x654) = CONST 
    0x617: JUMPI v614(0x654), v613

    Begin block 0x618
    prev=[0x612], succ=[0x654]
    =================================
    0x618: v618 = CALLER 
    0x619: v619(0x1) = CONST 
    0x61b: v61b(0xa0) = CONST 
    0x61d: v61d(0x2) = CONST 
    0x61f: v61f(0x10000000000000000000000000000000000000000) = EXP v61d(0x2), v61b(0xa0)
    0x620: v620(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61f(0x10000000000000000000000000000000000000000), v619(0x1)
    0x623: v623 = AND v620(0xffffffffffffffffffffffffffffffffffffffff), v618
    0x624: v624(0x0) = CONST 
    0x628: MSTORE v624(0x0), v623
    0x629: v629(0x9) = CONST 
    0x62b: v62b(0x20) = CONST 
    0x62d: MSTORE v62b(0x20), v629(0x9)
    0x62e: v62e(0x40) = CONST 
    0x631: v631 = SHA3 v624(0x0), v62e(0x40)
    0x633: v633 = SLOAD v631
    0x634: v634(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x649: v649(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v634(0xffffffffffffffffffffffffffffffffffffffff)
    0x64a: v64a = AND v649(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v633
    0x64d: v64d = AND v273, v620(0xffffffffffffffffffffffffffffffffffffffff)
    0x651: v651 = OR v64d, v64a
    0x653: SSTORE v631, v651
    0x1e3a: v1e3a(0x654) = CONST 
    0x1e5a: JUMP v1e3a(0x654)

    Begin block 0x654
    prev=[0x612, 0x618], succ=[0x65c]
    =================================
    0x655: v655(0x65c) = CONST 
    0x658: v658(0x714) = CONST 
    0x65b: v65b_0 = CALLPRIVATE v658(0x714), v655(0x65c)

    Begin block 0x65c
    prev=[0x654], succ=[0x66a]
    =================================
    0x65f: v65f(0x66a) = CONST 
    0x663: v663(0x0) = CONST 
    0x665: v665 = SLOAD v663(0x0)
    0x666: v666(0x9a3) = CONST 
    0x669: v669_0 = CALLPRIVATE v666(0x9a3), v665, v65b_0, v65f(0x66a)

    Begin block 0x66a
    prev=[0x65c], succ=[0x690]
    =================================
    0x66b: v66b(0x1) = CONST 
    0x66d: v66d(0xa0) = CONST 
    0x66f: v66f(0x2) = CONST 
    0x671: v671(0x10000000000000000000000000000000000000000) = EXP v66f(0x2), v66d(0xa0)
    0x672: v672(0xffffffffffffffffffffffffffffffffffffffff) = SUB v671(0x10000000000000000000000000000000000000000), v66b(0x1)
    0x673: v673 = CALLER 
    0x674: v674 = AND v673, v672(0xffffffffffffffffffffffffffffffffffffffff)
    0x675: v675(0x0) = CONST 
    0x679: MSTORE v675(0x0), v674
    0x67a: v67a(0x6) = CONST 
    0x67c: v67c(0x20) = CONST 
    0x67e: MSTORE v67c(0x20), v67a(0x6)
    0x67f: v67f(0x40) = CONST 
    0x682: v682 = SHA3 v675(0x0), v67f(0x40)
    0x683: v683 = SLOAD v682
    0x687: v687(0x690) = CONST 
    0x68c: v68c(0x994) = CONST 
    0x68f: v68f_0 = CALLPRIVATE v68c(0x994), v669_0, v683, v687(0x690)

    Begin block 0x690
    prev=[0x66a], succ=[0x55b3]
    =================================
    0x691: v691(0x1) = CONST 
    0x693: v693(0xa0) = CONST 
    0x695: v695(0x2) = CONST 
    0x697: v697(0x10000000000000000000000000000000000000000) = EXP v695(0x2), v693(0xa0)
    0x698: v698(0xffffffffffffffffffffffffffffffffffffffff) = SUB v697(0x10000000000000000000000000000000000000000), v691(0x1)
    0x699: v699 = CALLER 
    0x69b: v69b = AND v698(0xffffffffffffffffffffffffffffffffffffffff), v699
    0x69c: v69c(0x0) = CONST 
    0x6a0: MSTORE v69c(0x0), v69b
    0x6a1: v6a1(0x6) = CONST 
    0x6a3: v6a3(0x20) = CONST 
    0x6a7: MSTORE v6a3(0x20), v6a1(0x6)
    0x6a8: v6a8(0x40) = CONST 
    0x6ac: v6ac = SHA3 v69c(0x0), v6a8(0x40)
    0x6b0: SSTORE v6ac, v68f_0
    0x6b1: v6b1(0x7) = CONST 
    0x6b5: MSTORE v6a3(0x20), v6b1(0x7)
    0x6b8: v6b8 = SHA3 v69c(0x0), v6a8(0x40)
    0x6bb: SSTORE v6b8, v69c(0x0)
    0x6bc: v6bc(0x8) = CONST 
    0x6bf: MSTORE v6a3(0x20), v6bc(0x8)
    0x6c2: v6c2 = SHA3 v69c(0x0), v6a8(0x40)
    0x6c3: v6c3 = TIMESTAMP 
    0x6c5: SSTORE v6c2, v6c3
    0x6c6: v6c6(0x9) = CONST 
    0x6c9: MSTORE v6a3(0x20), v6c6(0x9)
    0x6cc: v6cc = SHA3 v69c(0x0), v6a8(0x40)
    0x6cd: v6cd = SLOAD v6cc
    0x6d0: v6d0 = AND v698(0xffffffffffffffffffffffffffffffffffffffff), v6cd
    0x6d2: MSTORE v69c(0x0), v6d0
    0x6d6: MSTORE v6a3(0x20), v6b1(0x7)
    0x6d7: v6d7 = SHA3 v69c(0x0), v6a8(0x40)
    0x6d8: v6d8 = SLOAD v6d7
    0x6d9: v6d9(0x6e7) = CONST 
    0x6dd: v6dd(0x55b3) = CONST 
    0x6e1: v6e1(0x5) = CONST 
    0x6e3: v6e3(0x9a3) = CONST 
    0x6e6: v6e6_0 = CALLPRIVATE v6e3(0x9a3), v6e1(0x5), v65b_0, v6dd(0x55b3)

    Begin block 0x55b3
    prev=[0x690], succ=[0x6e7]
    =================================
    0x55b4: v55b4(0x994) = CONST 
    0x55b7: v55b7_0 = CALLPRIVATE v55b4(0x994), v6e6_0, v6d8, v6d9(0x6e7)

    Begin block 0x6e7
    prev=[0x55b3], succ=[0x5267]
    =================================
    0x6e8: v6e8(0x1) = CONST 
    0x6ea: v6ea(0xa0) = CONST 
    0x6ec: v6ec(0x2) = CONST 
    0x6ee: v6ee(0x10000000000000000000000000000000000000000) = EXP v6ec(0x2), v6ea(0xa0)
    0x6ef: v6ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ee(0x10000000000000000000000000000000000000000), v6e8(0x1)
    0x6f0: v6f0 = CALLER 
    0x6f2: v6f2 = AND v6ef(0xffffffffffffffffffffffffffffffffffffffff), v6f0
    0x6f3: v6f3(0x0) = CONST 
    0x6f7: MSTORE v6f3(0x0), v6f2
    0x6f8: v6f8(0x9) = CONST 
    0x6fa: v6fa(0x20) = CONST 
    0x6fe: MSTORE v6fa(0x20), v6f8(0x9)
    0x6ff: v6ff(0x40) = CONST 
    0x703: v703 = SHA3 v6f3(0x0), v6ff(0x40)
    0x704: v704 = SLOAD v703
    0x707: v707 = AND v6ef(0xffffffffffffffffffffffffffffffffffffffff), v704
    0x709: MSTORE v6f3(0x0), v707
    0x70a: v70a(0x7) = CONST 
    0x70d: MSTORE v6fa(0x20), v70a(0x7)
    0x70e: v70e = SHA3 v6f3(0x0), v6ff(0x40)
    0x70f: SSTORE v70e, v55b7_0
    0x713: JUMP v265(0x5267)

    Begin block 0x5267
    prev=[0x6e7], succ=[]
    =================================
    0x5268: STOP 

}

function getMyEggs()() public {
    Begin block 0x278
    prev=[], succ=[0x27f, 0x283]
    =================================
    0x279: v279 = CALLVALUE 
    0x27a: v27a = ISZERO v279
    0x27b: v27b(0x283) = CONST 
    0x27e: JUMPI v27b(0x283), v27a

    Begin block 0x27f
    prev=[0x278], succ=[]
    =================================
    0x27f: v27f(0x0) = CONST 
    0x282: REVERT v27f(0x0), v27f(0x0)

    Begin block 0x283
    prev=[0x278], succ=[0x5288]
    =================================
    0x284: v284(0x5288) = CONST 
    0x287: v287(0x714) = CONST 
    0x28a: v28a_0 = CALLPRIVATE v287(0x714), v284(0x5288)

    Begin block 0x5288
    prev=[0x283], succ=[]
    =================================
    0x5289: v5289(0x40) = CONST 
    0x528b: v528b = MLOAD v5289(0x40)
    0x528e: MSTORE v528b, v28a_0
    0x528f: v528f(0x20) = CONST 
    0x5291: v5291 = ADD v528f(0x20), v528b
    0x5292: v5292(0x40) = CONST 
    0x5294: v5294 = MLOAD v5292(0x40)
    0x5297: v5297 = SUB v5291, v5294
    0x5299: RETURN v5294, v5297

}

function lastHatch(address)() public {
    Begin block 0x28b
    prev=[], succ=[0x292, 0x296]
    =================================
    0x28c: v28c = CALLVALUE 
    0x28d: v28d = ISZERO v28c
    0x28e: v28e(0x296) = CONST 
    0x291: JUMPI v28e(0x296), v28d

    Begin block 0x292
    prev=[0x28b], succ=[]
    =================================
    0x292: v292(0x0) = CONST 
    0x295: REVERT v292(0x0), v292(0x0)

    Begin block 0x296
    prev=[0x28b], succ=[0x74d]
    =================================
    0x297: v297(0x52b9) = CONST 
    0x29a: v29a(0x1) = CONST 
    0x29c: v29c(0xa0) = CONST 
    0x29e: v29e(0x2) = CONST 
    0x2a0: v2a0(0x10000000000000000000000000000000000000000) = EXP v29e(0x2), v29c(0xa0)
    0x2a1: v2a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a0(0x10000000000000000000000000000000000000000), v29a(0x1)
    0x2a2: v2a2(0x4) = CONST 
    0x2a4: v2a4 = CALLDATALOAD v2a2(0x4)
    0x2a5: v2a5 = AND v2a4, v2a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a6: v2a6(0x74d) = CONST 
    0x2a9: JUMP v2a6(0x74d)

    Begin block 0x74d
    prev=[0x296], succ=[0x52b9]
    =================================
    0x74e: v74e(0x8) = CONST 
    0x750: v750(0x20) = CONST 
    0x752: MSTORE v750(0x20), v74e(0x8)
    0x753: v753(0x0) = CONST 
    0x757: MSTORE v753(0x0), v2a5
    0x758: v758(0x40) = CONST 
    0x75b: v75b = SHA3 v753(0x0), v758(0x40)
    0x75c: v75c = SLOAD v75b
    0x75e: JUMP v297(0x52b9)

    Begin block 0x52b9
    prev=[0x74d], succ=[]
    =================================
    0x52ba: v52ba(0x40) = CONST 
    0x52bc: v52bc = MLOAD v52ba(0x40)
    0x52bf: MSTORE v52bc, v75c
    0x52c0: v52c0(0x20) = CONST 
    0x52c2: v52c2 = ADD v52c0(0x20), v52bc
    0x52c3: v52c3(0x40) = CONST 
    0x52c5: v52c5 = MLOAD v52c3(0x40)
    0x52c8: v52c8 = SUB v52c2, v52c5
    0x52ca: RETURN v52c5, v52c8

}

function buyEggs()() public {
    Begin block 0x2aa
    prev=[], succ=[0x75f]
    =================================
    0x2ab: v2ab(0x52ea) = CONST 
    0x2ae: v2ae(0x75f) = CONST 
    0x2b1: JUMP v2ae(0x75f)

    Begin block 0x75f
    prev=[0x2aa], succ=[0x76f, 0x773]
    =================================
    0x760: v760(0x4) = CONST 
    0x762: v762 = SLOAD v760(0x4)
    0x763: v763(0x0) = CONST 
    0x766: v766(0xff) = CONST 
    0x768: v768 = AND v766(0xff), v762
    0x769: v769 = ISZERO v768
    0x76a: v76a = ISZERO v769
    0x76b: v76b(0x773) = CONST 
    0x76e: JUMPI v76b(0x773), v76a

    Begin block 0x76f
    prev=[0x75f], succ=[]
    =================================
    0x76f: v76f(0x0) = CONST 
    0x772: REVERT v76f(0x0), v76f(0x0)

    Begin block 0x773
    prev=[0x75f], succ=[0x78b]
    =================================
    0x774: v774(0x790) = CONST 
    0x777: v777 = CALLVALUE 
    0x778: v778(0x78b) = CONST 
    0x77b: v77b = ADDRESS 
    0x77c: v77c(0x1) = CONST 
    0x77e: v77e(0xa0) = CONST 
    0x780: v780(0x2) = CONST 
    0x782: v782(0x10000000000000000000000000000000000000000) = EXP v780(0x2), v77e(0xa0)
    0x783: v783(0xffffffffffffffffffffffffffffffffffffffff) = SUB v782(0x10000000000000000000000000000000000000000), v77c(0x1)
    0x784: v784 = AND v783(0xffffffffffffffffffffffffffffffffffffffff), v77b
    0x785: v785 = BALANCE v784
    0x786: v786 = CALLVALUE 
    0x787: v787(0x9ba) = CONST 
    0x78a: v78a_0 = CALLPRIVATE v787(0x9ba), v786, v785, v778(0x78b)

    Begin block 0x78b
    prev=[0x773], succ=[0x790]
    =================================
    0x78c: v78c(0x486) = CONST 
    0x78f: v78f_0 = CALLPRIVATE v78c(0x486), v78a_0, v777, v774(0x790)

    Begin block 0x790
    prev=[0x78b], succ=[0x79f]
    =================================
    0x793: v793(0x7a4) = CONST 
    0x797: v797(0x79f) = CONST 
    0x79b: v79b(0x59c) = CONST 
    0x79e: v79e_0 = CALLPRIVATE v79b(0x59c), v78f_0, v797(0x79f)

    Begin block 0x79f
    prev=[0x790], succ=[0x7a4]
    =================================
    0x7a0: v7a0(0x9ba) = CONST 
    0x7a3: v7a3_0 = CALLPRIVATE v7a0(0x9ba), v79e_0, v78f_0, v793(0x7a4)

    Begin block 0x7a4
    prev=[0x79f], succ=[0x7af]
    =================================
    0x7a7: v7a7(0x7af) = CONST 
    0x7aa: v7aa = CALLVALUE 
    0x7ab: v7ab(0x59c) = CONST 
    0x7ae: v7ae_0 = CALLPRIVATE v7ab(0x59c), v7aa, v7a7(0x7af)

    Begin block 0x7af
    prev=[0x7a4], succ=[0x7db]
    =================================
    0x7b0: v7b0(0x5) = CONST 
    0x7b3: v7b3 = SLOAD v7b0(0x5)
    0x7b6: v7b6 = ADD v7ae_0, v7b3
    0x7b8: SSTORE v7b0(0x5), v7b6
    0x7b9: v7b9(0x1) = CONST 
    0x7bb: v7bb(0xa0) = CONST 
    0x7bd: v7bd(0x2) = CONST 
    0x7bf: v7bf(0x10000000000000000000000000000000000000000) = EXP v7bd(0x2), v7bb(0xa0)
    0x7c0: v7c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7bf(0x10000000000000000000000000000000000000000), v7b9(0x1)
    0x7c1: v7c1 = CALLER 
    0x7c2: v7c2 = AND v7c1, v7c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x7c3: v7c3(0x0) = CONST 
    0x7c7: MSTORE v7c3(0x0), v7c2
    0x7c8: v7c8(0x7) = CONST 
    0x7ca: v7ca(0x20) = CONST 
    0x7cc: MSTORE v7ca(0x20), v7c8(0x7)
    0x7cd: v7cd(0x40) = CONST 
    0x7d0: v7d0 = SHA3 v7c3(0x0), v7cd(0x40)
    0x7d1: v7d1 = SLOAD v7d0
    0x7d2: v7d2(0x7db) = CONST 
    0x7d7: v7d7(0x994) = CONST 
    0x7da: v7da_0 = CALLPRIVATE v7d7(0x994), v7a3_0, v7d1, v7d2(0x7db)

    Begin block 0x7db
    prev=[0x7af], succ=[0x52ea]
    =================================
    0x7dc: v7dc(0x1) = CONST 
    0x7de: v7de(0xa0) = CONST 
    0x7e0: v7e0(0x2) = CONST 
    0x7e2: v7e2(0x10000000000000000000000000000000000000000) = EXP v7e0(0x2), v7de(0xa0)
    0x7e3: v7e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e2(0x10000000000000000000000000000000000000000), v7dc(0x1)
    0x7e4: v7e4 = CALLER 
    0x7e5: v7e5 = AND v7e4, v7e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e6: v7e6(0x0) = CONST 
    0x7ea: MSTORE v7e6(0x0), v7e5
    0x7eb: v7eb(0x7) = CONST 
    0x7ed: v7ed(0x20) = CONST 
    0x7ef: MSTORE v7ed(0x20), v7eb(0x7)
    0x7f0: v7f0(0x40) = CONST 
    0x7f3: v7f3 = SHA3 v7e6(0x0), v7f0(0x40)
    0x7f4: SSTORE v7f3, v7da_0
    0x7f6: JUMP v2ab(0x52ea)

    Begin block 0x52ea
    prev=[0x7db], succ=[]
    =================================
    0x52eb: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x2b2
    prev=[], succ=[0x2b9, 0x2bd]
    =================================
    0x2b3: v2b3 = CALLVALUE 
    0x2b4: v2b4 = ISZERO v2b3
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2b2], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2b2], succ=[0x7f7]
    =================================
    0x2be: v2be(0x530b) = CONST 
    0x2c1: v2c1(0x1) = CONST 
    0x2c3: v2c3(0xa0) = CONST 
    0x2c5: v2c5(0x2) = CONST 
    0x2c7: v2c7(0x10000000000000000000000000000000000000000) = EXP v2c5(0x2), v2c3(0xa0)
    0x2c8: v2c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c7(0x10000000000000000000000000000000000000000), v2c1(0x1)
    0x2c9: v2c9(0x4) = CONST 
    0x2cb: v2cb = CALLDATALOAD v2c9(0x4)
    0x2cc: v2cc = AND v2cb, v2c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cd: v2cd(0x7f7) = CONST 
    0x2d0: JUMP v2cd(0x7f7)

    Begin block 0x7f7
    prev=[0x2bd], succ=[0x530b]
    =================================
    0x7f8: v7f8(0x7) = CONST 
    0x7fa: v7fa(0x20) = CONST 
    0x7fc: MSTORE v7fa(0x20), v7f8(0x7)
    0x7fd: v7fd(0x0) = CONST 
    0x801: MSTORE v7fd(0x0), v2cc
    0x802: v802(0x40) = CONST 
    0x805: v805 = SHA3 v7fd(0x0), v802(0x40)
    0x806: v806 = SLOAD v805
    0x808: JUMP v2be(0x530b)

    Begin block 0x530b
    prev=[0x7f7], succ=[]
    =================================
    0x530c: v530c(0x40) = CONST 
    0x530e: v530e = MLOAD v530c(0x40)
    0x5311: MSTORE v530e, v806
    0x5312: v5312(0x20) = CONST 
    0x5314: v5314 = ADD v5312(0x20), v530e
    0x5315: v5315(0x40) = CONST 
    0x5317: v5317 = MLOAD v5315(0x40)
    0x531a: v531a = SUB v5314, v5317
    0x531c: RETURN v5317, v531a

}

function EGGS_TO_HATCH_1SHRIMP()() public {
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
    prev=[0x2d1], succ=[0x809]
    =================================
    0x2dd: v2dd(0x533c) = CONST 
    0x2e0: v2e0(0x809) = CONST 
    0x2e3: JUMP v2e0(0x809)

    Begin block 0x809
    prev=[0x2dc], succ=[0x533c]
    =================================
    0x80a: v80a(0x0) = CONST 
    0x80c: v80c = SLOAD v80a(0x0)
    0x80e: JUMP v2dd(0x533c)

    Begin block 0x533c
    prev=[0x809], succ=[]
    =================================
    0x533d: v533d(0x40) = CONST 
    0x533f: v533f = MLOAD v533d(0x40)
    0x5342: MSTORE v533f, v80c
    0x5343: v5343(0x20) = CONST 
    0x5345: v5345 = ADD v5343(0x20), v533f
    0x5346: v5346(0x40) = CONST 
    0x5348: v5348 = MLOAD v5346(0x40)
    0x534b: v534b = SUB v5345, v5348
    0x534d: RETURN v5348, v534b

}

function hatcheryShrimp(address)() public {
    Begin block 0x2e4
    prev=[], succ=[0x2eb, 0x2ef]
    =================================
    0x2e5: v2e5 = CALLVALUE 
    0x2e6: v2e6 = ISZERO v2e5
    0x2e7: v2e7(0x2ef) = CONST 
    0x2ea: JUMPI v2e7(0x2ef), v2e6

    Begin block 0x2eb
    prev=[0x2e4], succ=[]
    =================================
    0x2eb: v2eb(0x0) = CONST 
    0x2ee: REVERT v2eb(0x0), v2eb(0x0)

    Begin block 0x2ef
    prev=[0x2e4], succ=[0x80f]
    =================================
    0x2f0: v2f0(0x536d) = CONST 
    0x2f3: v2f3(0x1) = CONST 
    0x2f5: v2f5(0xa0) = CONST 
    0x2f7: v2f7(0x2) = CONST 
    0x2f9: v2f9(0x10000000000000000000000000000000000000000) = EXP v2f7(0x2), v2f5(0xa0)
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f9(0x10000000000000000000000000000000000000000), v2f3(0x1)
    0x2fb: v2fb(0x4) = CONST 
    0x2fd: v2fd = CALLDATALOAD v2fb(0x4)
    0x2fe: v2fe = AND v2fd, v2fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ff: v2ff(0x80f) = CONST 
    0x302: JUMP v2ff(0x80f)

    Begin block 0x80f
    prev=[0x2ef], succ=[0x536d]
    =================================
    0x810: v810(0x6) = CONST 
    0x812: v812(0x20) = CONST 
    0x814: MSTORE v812(0x20), v810(0x6)
    0x815: v815(0x0) = CONST 
    0x819: MSTORE v815(0x0), v2fe
    0x81a: v81a(0x40) = CONST 
    0x81d: v81d = SHA3 v815(0x0), v81a(0x40)
    0x81e: v81e = SLOAD v81d
    0x820: JUMP v2f0(0x536d)

    Begin block 0x536d
    prev=[0x80f], succ=[]
    =================================
    0x536e: v536e(0x40) = CONST 
    0x5370: v5370 = MLOAD v536e(0x40)
    0x5373: MSTORE v5370, v81e
    0x5374: v5374(0x20) = CONST 
    0x5376: v5376 = ADD v5374(0x20), v5370
    0x5377: v5377(0x40) = CONST 
    0x5379: v5379 = MLOAD v5377(0x40)
    0x537c: v537c = SUB v5376, v5379
    0x537e: RETURN v5379, v537c

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x303
    prev=[], succ=[0x30a, 0x30e]
    =================================
    0x304: v304 = CALLVALUE 
    0x305: v305 = ISZERO v304
    0x306: v306(0x30e) = CONST 
    0x309: JUMPI v306(0x30e), v305

    Begin block 0x30a
    prev=[0x303], succ=[]
    =================================
    0x30a: v30a(0x0) = CONST 
    0x30d: REVERT v30a(0x0), v30a(0x0)

    Begin block 0x30e
    prev=[0x303], succ=[0x539e]
    =================================
    0x30f: v30f(0x539e) = CONST 
    0x312: v312(0x4) = CONST 
    0x314: v314 = CALLDATALOAD v312(0x4)
    0x315: v315(0x821) = CONST 
    0x318: v318_0 = CALLPRIVATE v315(0x821), v314, v30f(0x539e)

    Begin block 0x539e
    prev=[0x30e], succ=[]
    =================================
    0x539f: v539f(0x40) = CONST 
    0x53a1: v53a1 = MLOAD v539f(0x40)
    0x53a4: MSTORE v53a1, v318_0
    0x53a5: v53a5(0x20) = CONST 
    0x53a7: v53a7 = ADD v53a5(0x20), v53a1
    0x53a8: v53a8(0x40) = CONST 
    0x53aa: v53aa = MLOAD v53a8(0x40)
    0x53ad: v53ad = SUB v53a7, v53aa
    0x53af: RETURN v53aa, v53ad

}

function calculateEggSell(uint256)() public {
    Begin block 0x319
    prev=[], succ=[0x320, 0x324]
    =================================
    0x31a: v31a = CALLVALUE 
    0x31b: v31b = ISZERO v31a
    0x31c: v31c(0x324) = CONST 
    0x31f: JUMPI v31c(0x324), v31b

    Begin block 0x320
    prev=[0x319], succ=[]
    =================================
    0x320: v320(0x0) = CONST 
    0x323: REVERT v320(0x0), v320(0x0)

    Begin block 0x324
    prev=[0x319], succ=[0x53cf]
    =================================
    0x325: v325(0x53cf) = CONST 
    0x328: v328(0x4) = CONST 
    0x32a: v32a = CALLDATALOAD v328(0x4)
    0x32b: v32b(0x837) = CONST 
    0x32e: v32e_0 = CALLPRIVATE v32b(0x837), v32a, v325(0x53cf)

    Begin block 0x53cf
    prev=[0x324], succ=[]
    =================================
    0x53d0: v53d0(0x40) = CONST 
    0x53d2: v53d2 = MLOAD v53d0(0x40)
    0x53d5: MSTORE v53d2, v32e_0
    0x53d6: v53d6(0x20) = CONST 
    0x53d8: v53d8 = ADD v53d6(0x20), v53d2
    0x53d9: v53d9(0x40) = CONST 
    0x53db: v53db = MLOAD v53d9(0x40)
    0x53de: v53de = SUB v53d8, v53db
    0x53e0: RETURN v53db, v53de

}

function ceoDevfund()() public {
    Begin block 0x32f
    prev=[], succ=[0x336, 0x33a]
    =================================
    0x330: v330 = CALLVALUE 
    0x331: v331 = ISZERO v330
    0x332: v332(0x33a) = CONST 
    0x335: JUMPI v332(0x33a), v331

    Begin block 0x336
    prev=[0x32f], succ=[]
    =================================
    0x336: v336(0x0) = CONST 
    0x339: REVERT v336(0x0), v336(0x0)

    Begin block 0x33a
    prev=[0x32f], succ=[0x850]
    =================================
    0x33b: v33b(0x5400) = CONST 
    0x33e: v33e(0x850) = CONST 
    0x341: JUMP v33e(0x850)

    Begin block 0x850
    prev=[0x33a], succ=[0x5400]
    =================================
    0x851: v851(0x5) = CONST 
    0x853: v853 = SLOAD v851(0x5)
    0x855: JUMP v33b(0x5400)

    Begin block 0x5400
    prev=[0x850], succ=[]
    =================================
    0x5401: v5401(0x40) = CONST 
    0x5403: v5403 = MLOAD v5401(0x40)
    0x5406: MSTORE v5403, v853
    0x5407: v5407(0x20) = CONST 
    0x5409: v5409 = ADD v5407(0x20), v5403
    0x540a: v540a(0x40) = CONST 
    0x540c: v540c = MLOAD v540a(0x40)
    0x540f: v540f = SUB v5409, v540c
    0x5411: RETURN v540c, v540f

}

function payCeo()() public {
    Begin block 0x342
    prev=[], succ=[0x856]
    =================================
    0x343: v343(0x5431) = CONST 
    0x346: v346(0x856) = CONST 
    0x349: JUMP v346(0x856)

    Begin block 0x856
    prev=[0x342], succ=[0x872, 0x876]
    =================================
    0x857: v857(0x4) = CONST 
    0x859: v859 = SLOAD v857(0x4)
    0x85a: v85a = CALLER 
    0x85b: v85b(0x1) = CONST 
    0x85d: v85d(0xa0) = CONST 
    0x85f: v85f(0x2) = CONST 
    0x861: v861(0x10000000000000000000000000000000000000000) = EXP v85f(0x2), v85d(0xa0)
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = SUB v861(0x10000000000000000000000000000000000000000), v85b(0x1)
    0x865: v865 = AND v862(0xffffffffffffffffffffffffffffffffffffffff), v85a
    0x866: v866(0x100) = CONST 
    0x86b: v86b = DIV v859, v866(0x100)
    0x86c: v86c = AND v86b, v862(0xffffffffffffffffffffffffffffffffffffffff)
    0x86d: v86d = EQ v86c, v865
    0x86e: v86e(0x876) = CONST 
    0x871: JUMPI v86e(0x876), v86d

    Begin block 0x872
    prev=[0x856], succ=[]
    =================================
    0x872: v872(0x0) = CONST 
    0x875: REVERT v872(0x0), v872(0x0)

    Begin block 0x876
    prev=[0x856], succ=[0x882, 0x886]
    =================================
    0x877: v877(0x5) = CONST 
    0x879: v879 = SLOAD v877(0x5)
    0x87a: v87a(0x0) = CONST 
    0x87d: v87d = GT v879, v87a(0x0)
    0x87e: v87e(0x886) = CONST 
    0x881: JUMPI v87e(0x886), v87d

    Begin block 0x882
    prev=[0x876], succ=[]
    =================================
    0x882: v882(0x0) = CONST 
    0x885: REVERT v882(0x0), v882(0x0)

    Begin block 0x886
    prev=[0x876], succ=[0x8bf, 0x8c3]
    =================================
    0x887: v887(0x4) = CONST 
    0x889: v889 = SLOAD v887(0x4)
    0x88a: v88a(0x5) = CONST 
    0x88c: v88c = SLOAD v88a(0x5)
    0x88d: v88d(0x100) = CONST 
    0x892: v892 = DIV v889, v88d(0x100)
    0x893: v893(0x1) = CONST 
    0x895: v895(0xa0) = CONST 
    0x897: v897(0x2) = CONST 
    0x899: v899(0x10000000000000000000000000000000000000000) = EXP v897(0x2), v895(0xa0)
    0x89a: v89a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v899(0x10000000000000000000000000000000000000000), v893(0x1)
    0x89b: v89b = AND v89a(0xffffffffffffffffffffffffffffffffffffffff), v892
    0x89d: v89d(0x8fc) = CONST 
    0x8a1: v8a1 = ISZERO v88c
    0x8a2: v8a2 = MUL v8a1, v89d(0x8fc)
    0x8a4: v8a4(0x40) = CONST 
    0x8a6: v8a6 = MLOAD v8a4(0x40)
    0x8a7: v8a7(0x0) = CONST 
    0x8a9: v8a9(0x40) = CONST 
    0x8ab: v8ab = MLOAD v8a9(0x40)
    0x8ae: v8ae = SUB v8a6, v8ab
    0x8b3: v8b3 = CALL v8a2, v89b, v88c, v8ab, v8ae, v8ab, v8a7(0x0)
    0x8b9: v8b9 = ISZERO v8b3
    0x8ba: v8ba = ISZERO v8b9
    0x8bb: v8bb(0x8c3) = CONST 
    0x8be: JUMPI v8bb(0x8c3), v8ba

    Begin block 0x8bf
    prev=[0x886], succ=[]
    =================================
    0x8bf: v8bf(0x0) = CONST 
    0x8c2: REVERT v8bf(0x0), v8bf(0x0)

    Begin block 0x8c3
    prev=[0x886], succ=[0x5431]
    =================================
    0x8c4: v8c4(0x0) = CONST 
    0x8c6: v8c6(0x5) = CONST 
    0x8c8: SSTORE v8c6(0x5), v8c4(0x0)
    0x8c9: JUMP v343(0x5431)

    Begin block 0x5431
    prev=[0x8c3], succ=[]
    =================================
    0x5432: STOP 

}

function referrals(address)() public {
    Begin block 0x34a
    prev=[], succ=[0x351, 0x355]
    =================================
    0x34b: v34b = CALLVALUE 
    0x34c: v34c = ISZERO v34b
    0x34d: v34d(0x355) = CONST 
    0x350: JUMPI v34d(0x355), v34c

    Begin block 0x351
    prev=[0x34a], succ=[]
    =================================
    0x351: v351(0x0) = CONST 
    0x354: REVERT v351(0x0), v351(0x0)

    Begin block 0x355
    prev=[0x34a], succ=[0x8ca]
    =================================
    0x356: v356(0x5452) = CONST 
    0x359: v359(0x1) = CONST 
    0x35b: v35b(0xa0) = CONST 
    0x35d: v35d(0x2) = CONST 
    0x35f: v35f(0x10000000000000000000000000000000000000000) = EXP v35d(0x2), v35b(0xa0)
    0x360: v360(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35f(0x10000000000000000000000000000000000000000), v359(0x1)
    0x361: v361(0x4) = CONST 
    0x363: v363 = CALLDATALOAD v361(0x4)
    0x364: v364 = AND v363, v360(0xffffffffffffffffffffffffffffffffffffffff)
    0x365: v365(0x8ca) = CONST 
    0x368: JUMP v365(0x8ca)

    Begin block 0x8ca
    prev=[0x355], succ=[0x5452]
    =================================
    0x8cb: v8cb(0x9) = CONST 
    0x8cd: v8cd(0x20) = CONST 
    0x8cf: MSTORE v8cd(0x20), v8cb(0x9)
    0x8d0: v8d0(0x0) = CONST 
    0x8d4: MSTORE v8d0(0x0), v364
    0x8d5: v8d5(0x40) = CONST 
    0x8d8: v8d8 = SHA3 v8d0(0x0), v8d5(0x40)
    0x8d9: v8d9 = SLOAD v8d8
    0x8da: v8da(0x1) = CONST 
    0x8dc: v8dc(0xa0) = CONST 
    0x8de: v8de(0x2) = CONST 
    0x8e0: v8e0(0x10000000000000000000000000000000000000000) = EXP v8de(0x2), v8dc(0xa0)
    0x8e1: v8e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e0(0x10000000000000000000000000000000000000000), v8da(0x1)
    0x8e2: v8e2 = AND v8e1(0xffffffffffffffffffffffffffffffffffffffff), v8d9
    0x8e4: JUMP v356(0x5452)

    Begin block 0x5452
    prev=[0x8ca], succ=[]
    =================================
    0x5453: v5453(0x40) = CONST 
    0x5455: v5455 = MLOAD v5453(0x40)
    0x5456: v5456(0x1) = CONST 
    0x5458: v5458(0xa0) = CONST 
    0x545a: v545a(0x2) = CONST 
    0x545c: v545c(0x10000000000000000000000000000000000000000) = EXP v545a(0x2), v5458(0xa0)
    0x545d: v545d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v545c(0x10000000000000000000000000000000000000000), v5456(0x1)
    0x5460: v5460 = AND v8e2, v545d(0xffffffffffffffffffffffffffffffffffffffff)
    0x5462: MSTORE v5455, v5460
    0x5463: v5463(0x20) = CONST 
    0x5465: v5465 = ADD v5463(0x20), v5455
    0x5466: v5466(0x40) = CONST 
    0x5468: v5468 = MLOAD v5466(0x40)
    0x546b: v546b = SUB v5465, v5468
    0x546d: RETURN v5468, v546b

}

function getMyShrimp()() public {
    Begin block 0x369
    prev=[], succ=[0x370, 0x374]
    =================================
    0x36a: v36a = CALLVALUE 
    0x36b: v36b = ISZERO v36a
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x369], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x369], succ=[0x8e5]
    =================================
    0x375: v375(0x548d) = CONST 
    0x378: v378(0x8e5) = CONST 
    0x37b: JUMP v378(0x8e5)

    Begin block 0x8e5
    prev=[0x374], succ=[0x548d]
    =================================
    0x8e6: v8e6(0x1) = CONST 
    0x8e8: v8e8(0xa0) = CONST 
    0x8ea: v8ea(0x2) = CONST 
    0x8ec: v8ec(0x10000000000000000000000000000000000000000) = EXP v8ea(0x2), v8e8(0xa0)
    0x8ed: v8ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ec(0x10000000000000000000000000000000000000000), v8e6(0x1)
    0x8ee: v8ee = CALLER 
    0x8ef: v8ef = AND v8ee, v8ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f0: v8f0(0x0) = CONST 
    0x8f4: MSTORE v8f0(0x0), v8ef
    0x8f5: v8f5(0x6) = CONST 
    0x8f7: v8f7(0x20) = CONST 
    0x8f9: MSTORE v8f7(0x20), v8f5(0x6)
    0x8fa: v8fa(0x40) = CONST 
    0x8fd: v8fd = SHA3 v8f0(0x0), v8fa(0x40)
    0x8fe: v8fe = SLOAD v8fd
    0x900: JUMP v375(0x548d)

    Begin block 0x548d
    prev=[0x8e5], succ=[]
    =================================
    0x548e: v548e(0x40) = CONST 
    0x5490: v5490 = MLOAD v548e(0x40)
    0x5493: MSTORE v5490, v8fe
    0x5494: v5494(0x20) = CONST 
    0x5496: v5496 = ADD v5494(0x20), v5490
    0x5497: v5497(0x40) = CONST 
    0x5499: v5499 = MLOAD v5497(0x40)
    0x549c: v549c = SUB v5496, v5499
    0x549e: RETURN v5499, v549c

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x37c
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37d: v37d = CALLVALUE 
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37c], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37c], succ=[0x54be]
    =================================
    0x388: v388(0x54be) = CONST 
    0x38b: v38b(0x1) = CONST 
    0x38d: v38d(0xa0) = CONST 
    0x38f: v38f(0x2) = CONST 
    0x391: v391(0x10000000000000000000000000000000000000000) = EXP v38f(0x2), v38d(0xa0)
    0x392: v392(0xffffffffffffffffffffffffffffffffffffffff) = SUB v391(0x10000000000000000000000000000000000000000), v38b(0x1)
    0x393: v393(0x4) = CONST 
    0x395: v395 = CALLDATALOAD v393(0x4)
    0x396: v396 = AND v395, v392(0xffffffffffffffffffffffffffffffffffffffff)
    0x397: v397(0x901) = CONST 
    0x39a: v39a_0 = CALLPRIVATE v397(0x901), v396, v388(0x54be)

    Begin block 0x54be
    prev=[0x387], succ=[]
    =================================
    0x54bf: v54bf(0x40) = CONST 
    0x54c1: v54c1 = MLOAD v54bf(0x40)
    0x54c4: MSTORE v54c1, v39a_0
    0x54c5: v54c5(0x20) = CONST 
    0x54c7: v54c7 = ADD v54c5(0x20), v54c1
    0x54c8: v54c8(0x40) = CONST 
    0x54ca: v54ca = MLOAD v54c8(0x40)
    0x54cd: v54cd = SUB v54c7, v54ca
    0x54cf: RETURN v54ca, v54cd

}

function STARTING_SHRIMP()() public {
    Begin block 0x39b
    prev=[], succ=[0x3a2, 0x3a6]
    =================================
    0x39c: v39c = CALLVALUE 
    0x39d: v39d = ISZERO v39c
    0x39e: v39e(0x3a6) = CONST 
    0x3a1: JUMPI v39e(0x3a6), v39d

    Begin block 0x3a2
    prev=[0x39b], succ=[]
    =================================
    0x3a2: v3a2(0x0) = CONST 
    0x3a5: REVERT v3a2(0x0), v3a2(0x0)

    Begin block 0x3a6
    prev=[0x39b], succ=[0x958]
    =================================
    0x3a7: v3a7(0x54ef) = CONST 
    0x3aa: v3aa(0x958) = CONST 
    0x3ad: JUMP v3aa(0x958)

    Begin block 0x958
    prev=[0x3a6], succ=[0x54ef]
    =================================
    0x959: v959(0x1) = CONST 
    0x95b: v95b = SLOAD v959(0x1)
    0x95d: JUMP v3a7(0x54ef)

    Begin block 0x54ef
    prev=[0x958], succ=[]
    =================================
    0x54f0: v54f0(0x40) = CONST 
    0x54f2: v54f2 = MLOAD v54f0(0x40)
    0x54f5: MSTORE v54f2, v95b
    0x54f6: v54f6(0x20) = CONST 
    0x54f8: v54f8 = ADD v54f6(0x20), v54f2
    0x54f9: v54f9(0x40) = CONST 
    0x54fb: v54fb = MLOAD v54f9(0x40)
    0x54fe: v54fe = SUB v54f8, v54fb
    0x5500: RETURN v54fb, v54fe

}

function 0x3d9(v3d9arg0, v3d9arg1, v3d9arg2, v3d9arg3) private {
    Begin block 0x3d9
    prev=[], succ=[0x3ea]
    =================================
    0x3da: v3da(0x0) = CONST 
    0x3dc: v3dc(0x41e) = CONST 
    0x3df: v3df(0x3ea) = CONST 
    0x3e2: v3e2(0x2) = CONST 
    0x3e4: v3e4 = SLOAD v3e2(0x2)
    0x3e6: v3e6(0x95e) = CONST 
    0x3e9: v3e9_0 = CALLPRIVATE v3e6(0x95e), v3d9arg0, v3e4, v3df(0x3ea)

    Begin block 0x3ea
    prev=[0x3d9], succ=[0x402]
    =================================
    0x3eb: v3eb(0x419) = CONST 
    0x3ee: v3ee(0x3) = CONST 
    0x3f0: v3f0 = SLOAD v3ee(0x3)
    0x3f1: v3f1(0x5520) = CONST 
    0x3f4: v3f4(0x413) = CONST 
    0x3f7: v3f7(0x402) = CONST 
    0x3fa: v3fa(0x2) = CONST 
    0x3fc: v3fc = SLOAD v3fa(0x2)
    0x3fe: v3fe(0x95e) = CONST 
    0x401: v401_0 = CALLPRIVATE v3fe(0x95e), v3d9arg1, v3fc, v3f7(0x402)

    Begin block 0x402
    prev=[0x3ea], succ=[0x5544]
    =================================
    0x403: v403(0x5544) = CONST 
    0x406: v406(0x3) = CONST 
    0x408: v408 = SLOAD v406(0x3)
    0x40a: v40a(0x95e) = CONST 
    0x40d: v40d_0 = CALLPRIVATE v40a(0x95e), v3d9arg2, v408, v403(0x5544)

    Begin block 0x5544
    prev=[0x402], succ=[0x413]
    =================================
    0x5545: v5545(0x994) = CONST 
    0x5548: v5548_0 = CALLPRIVATE v5545(0x994), v40d_0, v401_0, v3f4(0x413)

    Begin block 0x413
    prev=[0x5544], succ=[0x5520]
    =================================
    0x415: v415(0x9a3) = CONST 
    0x418: v418_0 = CALLPRIVATE v415(0x9a3), v3d9arg2, v5548_0, v3f1(0x5520)

    Begin block 0x5520
    prev=[0x413], succ=[0x419]
    =================================
    0x5521: v5521(0x994) = CONST 
    0x5524: v5524_0 = CALLPRIVATE v5521(0x994), v418_0, v3f0, v3eb(0x419)

    Begin block 0x419
    prev=[0x5520], succ=[0x41e]
    =================================
    0x41a: v41a(0x9a3) = CONST 
    0x41d: v41d_0 = CALLPRIVATE v41a(0x9a3), v5524_0, v3e9_0, v3dc(0x41e)

    Begin block 0x41e
    prev=[0x419], succ=[]
    =================================
    0x425: RETURNPRIVATE v3d9arg3, v41d_0

}

function 0x486(v486arg0, v486arg1, v486arg2) private {
    Begin block 0x486
    prev=[], succ=[0x5568]
    =================================
    0x487: v487(0x0) = CONST 
    0x489: v489(0x5568) = CONST 
    0x48e: v48e(0xa) = CONST 
    0x490: v490 = SLOAD v48e(0xa)
    0x491: v491(0x3d9) = CONST 
    0x494: v494_0 = CALLPRIVATE v491(0x3d9), v490, v486arg0, v486arg1, v489(0x5568)

    Begin block 0x5568
    prev=[0x486], succ=[]
    =================================
    0x556e: RETURNPRIVATE v486arg2, v494_0

}

function 0x4a2(v4a2arg0) private {
    Begin block 0x4a2
    prev=[], succ=[0x4b6, 0x4ba]
    =================================
    0x4a3: v4a3(0x4) = CONST 
    0x4a5: v4a5 = SLOAD v4a3(0x4)
    0x4a6: v4a6(0x0) = CONST 
    0x4ad: v4ad(0xff) = CONST 
    0x4af: v4af = AND v4ad(0xff), v4a5
    0x4b0: v4b0 = ISZERO v4af
    0x4b1: v4b1 = ISZERO v4b0
    0x4b2: v4b2(0x4ba) = CONST 
    0x4b5: JUMPI v4b2(0x4ba), v4b1

    Begin block 0x4b6
    prev=[0x4a2], succ=[]
    =================================
    0x4b6: v4b6(0x0) = CONST 
    0x4b9: REVERT v4b6(0x0), v4b6(0x0)

    Begin block 0x4ba
    prev=[0x4a2], succ=[0x4c2]
    =================================
    0x4bb: v4bb(0x4c2) = CONST 
    0x4be: v4be(0x714) = CONST 
    0x4c1: v4c1_0 = CALLPRIVATE v4be(0x714), v4bb(0x4c2)

    Begin block 0x4c2
    prev=[0x4ba], succ=[0x4cd]
    =================================
    0x4c5: v4c5(0x4cd) = CONST 
    0x4c9: v4c9(0x837) = CONST 
    0x4cc: v4cc_0 = CALLPRIVATE v4c9(0x837), v4c1_0, v4c5(0x4cd)

    Begin block 0x4cd
    prev=[0x4c2], succ=[0x4d8]
    =================================
    0x4d0: v4d0(0x4d8) = CONST 
    0x4d4: v4d4(0x59c) = CONST 
    0x4d7: v4d7_0 = CALLPRIVATE v4d4(0x59c), v4cc_0, v4d0(0x4d8)

    Begin block 0x4d8
    prev=[0x4cd], succ=[0x503]
    =================================
    0x4d9: v4d9(0x1) = CONST 
    0x4db: v4db(0xa0) = CONST 
    0x4dd: v4dd(0x2) = CONST 
    0x4df: v4df(0x10000000000000000000000000000000000000000) = EXP v4dd(0x2), v4db(0xa0)
    0x4e0: v4e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4df(0x10000000000000000000000000000000000000000), v4d9(0x1)
    0x4e1: v4e1 = CALLER 
    0x4e2: v4e2 = AND v4e1, v4e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e3: v4e3(0x0) = CONST 
    0x4e7: MSTORE v4e3(0x0), v4e2
    0x4e8: v4e8(0x6) = CONST 
    0x4ea: v4ea(0x20) = CONST 
    0x4ec: MSTORE v4ea(0x20), v4e8(0x6)
    0x4ed: v4ed(0x40) = CONST 
    0x4f0: v4f0 = SHA3 v4e3(0x0), v4ed(0x40)
    0x4f1: v4f1 = SLOAD v4f0
    0x4f5: v4f5(0x50a) = CONST 
    0x4f9: v4f9(0x503) = CONST 
    0x4fd: v4fd(0x4) = CONST 
    0x4ff: v4ff(0x9a3) = CONST 
    0x502: v502_0 = CALLPRIVATE v4ff(0x9a3), v4fd(0x4), v4f1, v4f9(0x503)

    Begin block 0x503
    prev=[0x4d8], succ=[0x50a]
    =================================
    0x504: v504(0x3) = CONST 
    0x506: v506(0x95e) = CONST 
    0x509: v509_0 = CALLPRIVATE v506(0x95e), v504(0x3), v502_0, v4f5(0x50a)

    Begin block 0x50a
    prev=[0x503], succ=[0x553]
    =================================
    0x50b: v50b(0x1) = CONST 
    0x50d: v50d(0xa0) = CONST 
    0x50f: v50f(0x2) = CONST 
    0x511: v511(0x10000000000000000000000000000000000000000) = EXP v50f(0x2), v50d(0xa0)
    0x512: v512(0xffffffffffffffffffffffffffffffffffffffff) = SUB v511(0x10000000000000000000000000000000000000000), v50b(0x1)
    0x513: v513 = CALLER 
    0x514: v514 = AND v513, v512(0xffffffffffffffffffffffffffffffffffffffff)
    0x515: v515(0x0) = CONST 
    0x519: MSTORE v515(0x0), v514
    0x51a: v51a(0x6) = CONST 
    0x51c: v51c(0x20) = CONST 
    0x520: MSTORE v51c(0x20), v51a(0x6)
    0x521: v521(0x40) = CONST 
    0x525: v525 = SHA3 v515(0x0), v521(0x40)
    0x529: SSTORE v525, v509_0
    0x52a: v52a(0x7) = CONST 
    0x52d: MSTORE v51c(0x20), v52a(0x7)
    0x530: v530 = SHA3 v515(0x0), v521(0x40)
    0x533: SSTORE v530, v515(0x0)
    0x534: v534(0x8) = CONST 
    0x537: MSTORE v51c(0x20), v534(0x8)
    0x53b: v53b = SHA3 v515(0x0), v521(0x40)
    0x53c: v53c = TIMESTAMP 
    0x53e: SSTORE v53b, v53c
    0x53f: v53f(0x5) = CONST 
    0x542: v542 = SLOAD v53f(0x5)
    0x544: v544 = ADD v4d7_0, v542
    0x546: SSTORE v53f(0x5), v544
    0x547: v547(0x8fc) = CONST 
    0x54a: v54a(0x553) = CONST 
    0x54f: v54f(0x9ba) = CONST 
    0x552: v552_0 = CALLPRIVATE v54f(0x9ba), v4d7_0, v4cc_0, v54a(0x553)

    Begin block 0x553
    prev=[0x50a], succ=[0x574, 0x578]
    =================================
    0x556: v556 = ISZERO v552_0
    0x557: v557 = MUL v556, v547(0x8fc)
    0x559: v559(0x40) = CONST 
    0x55b: v55b = MLOAD v559(0x40)
    0x55c: v55c(0x0) = CONST 
    0x55e: v55e(0x40) = CONST 
    0x560: v560 = MLOAD v55e(0x40)
    0x563: v563 = SUB v55b, v560
    0x568: v568 = CALL v557, v514, v552_0, v560, v563, v560, v55c(0x0)
    0x56e: v56e = ISZERO v568
    0x56f: v56f = ISZERO v56e
    0x570: v570(0x578) = CONST 
    0x573: JUMPI v570(0x578), v56f

    Begin block 0x574
    prev=[0x553], succ=[]
    =================================
    0x574: v574(0x0) = CONST 
    0x577: REVERT v574(0x0), v574(0x0)

    Begin block 0x578
    prev=[0x553], succ=[]
    =================================
    0x57c: RETURNPRIVATE v4a2arg0

}

function 0x59c(v59carg0, v59carg1) private {
    Begin block 0x59c
    prev=[], succ=[0x5ac]
    =================================
    0x59d: v59d(0x0) = CONST 
    0x59f: v59f(0x558e) = CONST 
    0x5a2: v5a2(0x5ac) = CONST 
    0x5a6: v5a6(0x4) = CONST 
    0x5a8: v5a8(0x95e) = CONST 
    0x5ab: v5ab_0 = CALLPRIVATE v5a8(0x95e), v5a6(0x4), v59carg0, v5a2(0x5ac)

    Begin block 0x5ac
    prev=[0x59c], succ=[0x558e]
    =================================
    0x5ad: v5ad(0x64) = CONST 
    0x5af: v5af(0x9a3) = CONST 
    0x5b2: v5b2_0 = CALLPRIVATE v5af(0x9a3), v5ad(0x64), v5ab_0, v59f(0x558e)

    Begin block 0x558e
    prev=[0x5ac], succ=[]
    =================================
    0x5593: RETURNPRIVATE v59carg1, v5b2_0

}

function 0x714(v714arg0) private {
    Begin block 0x714
    prev=[], succ=[0x55d7]
    =================================
    0x715: v715(0x0) = CONST 
    0x717: v717(0x748) = CONST 
    0x71a: v71a(0x7) = CONST 
    0x71c: v71c(0x0) = CONST 
    0x71e: v71e = CALLER 
    0x71f: v71f(0x1) = CONST 
    0x721: v721(0xa0) = CONST 
    0x723: v723(0x2) = CONST 
    0x725: v725(0x10000000000000000000000000000000000000000) = EXP v723(0x2), v721(0xa0)
    0x726: v726(0xffffffffffffffffffffffffffffffffffffffff) = SUB v725(0x10000000000000000000000000000000000000000), v71f(0x1)
    0x727: v727 = AND v726(0xffffffffffffffffffffffffffffffffffffffff), v71e
    0x728: v728(0x1) = CONST 
    0x72a: v72a(0xa0) = CONST 
    0x72c: v72c(0x2) = CONST 
    0x72e: v72e(0x10000000000000000000000000000000000000000) = EXP v72c(0x2), v72a(0xa0)
    0x72f: v72f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72e(0x10000000000000000000000000000000000000000), v728(0x1)
    0x730: v730 = AND v72f(0xffffffffffffffffffffffffffffffffffffffff), v727
    0x732: MSTORE v71c(0x0), v730
    0x733: v733(0x20) = CONST 
    0x735: v735(0x20) = ADD v733(0x20), v71c(0x0)
    0x738: MSTORE v735(0x20), v71a(0x7)
    0x739: v739(0x20) = CONST 
    0x73b: v73b(0x40) = ADD v739(0x20), v735(0x20)
    0x73c: v73c(0x0) = CONST 
    0x73e: v73e = SHA3 v73c(0x0), v73b(0x40)
    0x73f: v73f = SLOAD v73e
    0x740: v740(0x55d7) = CONST 
    0x743: v743 = CALLER 
    0x744: v744(0x901) = CONST 
    0x747: v747_0 = CALLPRIVATE v744(0x901), v743, v740(0x55d7)

    Begin block 0x55d7
    prev=[0x714], succ=[0x748]
    =================================
    0x55d8: v55d8(0x994) = CONST 
    0x55db: v55db_0 = CALLPRIVATE v55d8(0x994), v747_0, v73f, v717(0x748)

    Begin block 0x748
    prev=[0x55d7], succ=[]
    =================================
    0x74c: RETURNPRIVATE v714arg0, v55db_0

}

function 0x821(v821arg0, v821arg1) private {
    Begin block 0x821
    prev=[], succ=[0x55fb]
    =================================
    0x822: v822(0x0) = CONST 
    0x824: v824(0x55fb) = CONST 
    0x828: v828 = ADDRESS 
    0x829: v829(0x1) = CONST 
    0x82b: v82b(0xa0) = CONST 
    0x82d: v82d(0x2) = CONST 
    0x82f: v82f(0x10000000000000000000000000000000000000000) = EXP v82d(0x2), v82b(0xa0)
    0x830: v830(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82f(0x10000000000000000000000000000000000000000), v829(0x1)
    0x831: v831 = AND v830(0xffffffffffffffffffffffffffffffffffffffff), v828
    0x832: v832 = BALANCE v831
    0x833: v833(0x486) = CONST 
    0x836: v836_0 = CALLPRIVATE v833(0x486), v832, v821arg0, v824(0x55fb)

    Begin block 0x55fb
    prev=[0x821], succ=[]
    =================================
    0x5600: RETURNPRIVATE v821arg1, v836_0

}

function 0x837(v837arg0, v837arg1) private {
    Begin block 0x837
    prev=[], succ=[0x5620]
    =================================
    0x838: v838(0x0) = CONST 
    0x83a: v83a(0x5620) = CONST 
    0x83e: v83e(0xa) = CONST 
    0x840: v840 = SLOAD v83e(0xa)
    0x841: v841 = ADDRESS 
    0x842: v842(0x1) = CONST 
    0x844: v844(0xa0) = CONST 
    0x846: v846(0x2) = CONST 
    0x848: v848(0x10000000000000000000000000000000000000000) = EXP v846(0x2), v844(0xa0)
    0x849: v849(0xffffffffffffffffffffffffffffffffffffffff) = SUB v848(0x10000000000000000000000000000000000000000), v842(0x1)
    0x84a: v84a = AND v849(0xffffffffffffffffffffffffffffffffffffffff), v841
    0x84b: v84b = BALANCE v84a
    0x84c: v84c(0x3d9) = CONST 
    0x84f: v84f_0 = CALLPRIVATE v84c(0x3d9), v84b, v840, v837arg0, v83a(0x5620)

    Begin block 0x5620
    prev=[0x837], succ=[]
    =================================
    0x5625: RETURNPRIVATE v837arg1, v84f_0

}

function 0x901(v901arg0, v901arg1) private {
    Begin block 0x901
    prev=[], succ=[0x92c]
    =================================
    0x902: v902(0x0) = CONST 
    0x905: v905 = SLOAD v902(0x0)
    0x906: v906(0x1) = CONST 
    0x908: v908(0xa0) = CONST 
    0x90a: v90a(0x2) = CONST 
    0x90c: v90c(0x10000000000000000000000000000000000000000) = EXP v90a(0x2), v908(0xa0)
    0x90d: v90d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v90c(0x10000000000000000000000000000000000000000), v906(0x1)
    0x90f: v90f = AND v901arg0, v90d(0xffffffffffffffffffffffffffffffffffffffff)
    0x911: MSTORE v902(0x0), v90f
    0x912: v912(0x8) = CONST 
    0x914: v914(0x20) = CONST 
    0x916: MSTORE v914(0x20), v912(0x8)
    0x917: v917(0x40) = CONST 
    0x91a: v91a = SHA3 v902(0x0), v917(0x40)
    0x91b: v91b = SLOAD v91a
    0x91e: v91e(0x931) = CONST 
    0x922: v922(0x92c) = CONST 
    0x926: v926 = TIMESTAMP 
    0x928: v928(0x9ba) = CONST 
    0x92b: v92b_0 = CALLPRIVATE v928(0x9ba), v91b, v926, v922(0x92c)

    Begin block 0x92c
    prev=[0x901], succ=[0x931]
    =================================
    0x92d: v92d(0x9cc) = CONST 
    0x930: v930_0 = CALLPRIVATE v92d(0x9cc), v92b_0, v905, v91e(0x931)

    Begin block 0x931
    prev=[0x92c], succ=[0x5645]
    =================================
    0x932: v932(0x1) = CONST 
    0x934: v934(0xa0) = CONST 
    0x936: v936(0x2) = CONST 
    0x938: v938(0x10000000000000000000000000000000000000000) = EXP v936(0x2), v934(0xa0)
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = SUB v938(0x10000000000000000000000000000000000000000), v932(0x1)
    0x93b: v93b = AND v901arg0, v939(0xffffffffffffffffffffffffffffffffffffffff)
    0x93c: v93c(0x0) = CONST 
    0x940: MSTORE v93c(0x0), v93b
    0x941: v941(0x6) = CONST 
    0x943: v943(0x20) = CONST 
    0x945: MSTORE v943(0x20), v941(0x6)
    0x946: v946(0x40) = CONST 
    0x949: v949 = SHA3 v93c(0x0), v946(0x40)
    0x94a: v94a = SLOAD v949
    0x94e: v94e(0x5645) = CONST 
    0x954: v954(0x95e) = CONST 
    0x957: v957_0 = CALLPRIVATE v954(0x95e), v94a, v930_0, v94e(0x5645)

    Begin block 0x5645
    prev=[0x931], succ=[]
    =================================
    0x564b: RETURNPRIVATE v901arg1, v957_0

}

function 0x95e(v95earg0, v95earg1, v95earg2) private {
    Begin block 0x95e
    prev=[], succ=[0x969, 0x971]
    =================================
    0x95f: v95f(0x0) = CONST 
    0x963: v963 = ISZERO v95earg1
    0x964: v964 = ISZERO v963
    0x965: v965(0x971) = CONST 
    0x968: JUMPI v965(0x971), v964

    Begin block 0x969
    prev=[0x95e], succ=[0x566b]
    =================================
    0x969: v969(0x0) = CONST 
    0x96d: v96d(0x566b) = CONST 
    0x970: JUMP v96d(0x566b)

    Begin block 0x566b
    prev=[0x969], succ=[]
    =================================
    0x5671: RETURNPRIVATE v95earg2, v969(0x0)

    Begin block 0x971
    prev=[0x95e], succ=[0x980, 0x981]
    =================================
    0x975: v975 = MUL v95earg0, v95earg1
    0x97a: v97a = ISZERO v95earg1
    0x97b: v97b = ISZERO v97a
    0x97c: v97c(0x981) = CONST 
    0x97f: JUMPI v97c(0x981), v97b

    Begin block 0x980
    prev=[0x971], succ=[]
    =================================
    0x980: THROW 

    Begin block 0x981
    prev=[0x971], succ=[0x988, 0x5691]
    =================================
    0x982: v982 = DIV v975, v95earg1
    0x983: v983 = EQ v982, v95earg0
    0x984: v984(0x5691) = CONST 
    0x987: JUMPI v984(0x5691), v983

    Begin block 0x988
    prev=[0x981], succ=[]
    =================================
    0x988: THROW 

    Begin block 0x5691
    prev=[0x981], succ=[0x94e5]
    =================================
    0x7542: v7542(0x94e5) = CONST 
    0x7562: JUMP v7542(0x94e5)

    Begin block 0x94e5
    prev=[0x5691], succ=[]
    =================================
    0x94eb: RETURNPRIVATE v95earg2, v975

}

function 0x994(v994arg0, v994arg1, v994arg2) private {
    Begin block 0x994
    prev=[], succ=[0x9a2, 0x7582]
    =================================
    0x995: v995(0x0) = CONST 
    0x999: v999 = ADD v994arg0, v994arg1
    0x99c: v99c = LT v999, v994arg1
    0x99d: v99d = ISZERO v99c
    0x99e: v99e(0x7582) = CONST 
    0x9a1: JUMPI v99e(0x7582), v99d

    Begin block 0x9a2
    prev=[0x994], succ=[]
    =================================
    0x9a2: THROW 

    Begin block 0x7582
    prev=[0x994], succ=[0x94bf]
    =================================
    0x9433: v9433(0x94bf) = CONST 
    0x9453: JUMP v9433(0x94bf)

    Begin block 0x94bf
    prev=[0x7582], succ=[]
    =================================
    0x94c5: RETURNPRIVATE v994arg2, v999

}

function 0x9a3(v9a3arg0, v9a3arg1, v9a3arg2) private {
    Begin block 0x9a3
    prev=[], succ=[0x9b0, 0x9b1]
    =================================
    0x9a4: v9a4(0x0) = CONST 
    0x9aa: v9aa = ISZERO v9a3arg0
    0x9ab: v9ab = ISZERO v9aa
    0x9ac: v9ac(0x9b1) = CONST 
    0x9af: JUMPI v9ac(0x9b1), v9ab

    Begin block 0x9b0
    prev=[0x9a3], succ=[]
    =================================
    0x9b0: THROW 

    Begin block 0x9b1
    prev=[0x9a3], succ=[]
    =================================
    0x9b2: v9b2 = DIV v9a3arg1, v9a3arg0
    0x9b9: RETURNPRIVATE v9a3arg2, v9b2

}

function 0x9ba(v9baarg0, v9baarg1, v9baarg2) private {
    Begin block 0x9ba
    prev=[], succ=[0x9c5, 0x9c6]
    =================================
    0x9bb: v9bb(0x0) = CONST 
    0x9bf: v9bf = GT v9baarg0, v9baarg1
    0x9c0: v9c0 = ISZERO v9bf
    0x9c1: v9c1(0x9c6) = CONST 
    0x9c4: JUMPI v9c1(0x9c6), v9c0

    Begin block 0x9c5
    prev=[0x9ba], succ=[]
    =================================
    0x9c5: THROW 

    Begin block 0x9c6
    prev=[0x9ba], succ=[]
    =================================
    0x9c9: v9c9 = SUB v9baarg1, v9baarg0
    0x9cb: RETURNPRIVATE v9baarg2, v9c9

}

function 0x9cc(v9ccarg0, v9ccarg1, v9ccarg2) private {
    Begin block 0x9cc
    prev=[], succ=[0x9d6, 0x9db]
    =================================
    0x9cd: v9cd(0x0) = CONST 
    0x9d1: v9d1 = LT v9ccarg1, v9ccarg0
    0x9d2: v9d2(0x9db) = CONST 
    0x9d5: JUMPI v9d2(0x9db), v9d1

    Begin block 0x9d6
    prev=[0x9cc], succ=[0x9473]
    =================================
    0x9d7: v9d7(0x9473) = CONST 
    0x9da: JUMP v9d7(0x9473)

    Begin block 0x9473
    prev=[0x9d6], succ=[]
    =================================
    0x9479: RETURNPRIVATE v9ccarg2, v9ccarg0

    Begin block 0x9db
    prev=[0x9cc], succ=[]
    =================================
    0x9e1: RETURNPRIVATE v9ccarg2, v9ccarg1

}

