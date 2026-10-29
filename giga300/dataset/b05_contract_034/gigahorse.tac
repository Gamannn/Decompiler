// ---- Gigahorse recovered facts ----
// Contract: b05_contract_034
// Public functions (22):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   buyEggs()  [0x4f74acfe]
//   calculateEggBuy(uint256,uint256)  [0x26fd8422]
//   calculateEggBuySimple(uint256)  [0x7e56fde5]
//   calculateEggSell(uint256)  [0x8e316327]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   ceoAddress()  [0xa0f8168]
//   claimedEggs(address)  [0x72670361]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getEggsSinceLastHatch(address)  [0xd7c8843b]
//   getMyEggs()  [0x43ce7422]
//   getMyShrimp()  [0xc2127e03]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryShrimp(address)  [0x7e2cb974]
//   initialized()  [0x158ef93e]
//   lastHatch(address)  [0x467ece79]
//   marketEggs()  [0x2e9392bb]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellEggs()  [0x3955f0fe]
// Storage (10 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x3, bytes 1-20, width 20 bytes (address-sized)   [stor0x3_1_20]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (1):
//   hatchEggs(address) guarded by 0x7
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2491e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x16d1e: v16d1e(0x2491e) = CONST 
    0x16d3e: JUMPI v16d1e(0x2491e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2531e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa0f8168) = CONST 
    0x3b: v3b = EQ v34, v35(0xa0f8168)
    0x1771e: v1771e(0x2531e) = CONST 
    0x1773e: JUMPI v1771e(0x2531e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x25d1e]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0x1811e: v1811e(0x25d1e) = CONST 
    0x1813e: JUMPI v1811e(0x25d1e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2671e]
    =================================
    0x4c: v4c(0x158ef93e) = CONST 
    0x51: v51 = EQ v4c(0x158ef93e), v34
    0x18b1e: v18b1e(0x2671e) = CONST 
    0x18b3e: JUMPI v18b1e(0x2671e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2711e]
    =================================
    0x57: v57(0x229824c4) = CONST 
    0x5c: v5c = EQ v57(0x229824c4), v34
    0x1951e: v1951e(0x2711e) = CONST 
    0x1953e: JUMPI v1951e(0x2711e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x27b1e]
    =================================
    0x62: v62(0x26fd8422) = CONST 
    0x67: v67 = EQ v62(0x26fd8422), v34
    0x19f1e: v19f1e(0x27b1e) = CONST 
    0x19f3e: JUMPI v19f1e(0x27b1e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2851e]
    =================================
    0x6d: v6d(0x2e9392bb) = CONST 
    0x72: v72 = EQ v6d(0x2e9392bb), v34
    0x1a91e: v1a91e(0x2851e) = CONST 
    0x1a93e: JUMPI v1a91e(0x2851e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x28f1e]
    =================================
    0x78: v78(0x3955f0fe) = CONST 
    0x7d: v7d = EQ v78(0x3955f0fe), v34
    0x1b31e: v1b31e(0x28f1e) = CONST 
    0x1b33e: JUMPI v1b31e(0x28f1e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2991e]
    =================================
    0x83: v83(0x3b653755) = CONST 
    0x88: v88 = EQ v83(0x3b653755), v34
    0x1bd1e: v1bd1e(0x2991e) = CONST 
    0x1bd3e: JUMPI v1bd1e(0x2991e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2a31e]
    =================================
    0x8e: v8e(0x3bc0461a) = CONST 
    0x93: v93 = EQ v8e(0x3bc0461a), v34
    0x1c71e: v1c71e(0x2a31e) = CONST 
    0x1c73e: JUMPI v1c71e(0x2a31e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2ad1e]
    =================================
    0x99: v99(0x3ec862a8) = CONST 
    0x9e: v9e = EQ v99(0x3ec862a8), v34
    0x1d11e: v1d11e(0x2ad1e) = CONST 
    0x1d13e: JUMPI v1d11e(0x2ad1e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2b71e]
    =================================
    0xa4: va4(0x43ce7422) = CONST 
    0xa9: va9 = EQ va4(0x43ce7422), v34
    0x1db1e: v1db1e(0x2b71e) = CONST 
    0x1db3e: JUMPI v1db1e(0x2b71e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2c11e]
    =================================
    0xaf: vaf(0x467ece79) = CONST 
    0xb4: vb4 = EQ vaf(0x467ece79), v34
    0x1e51e: v1e51e(0x2c11e) = CONST 
    0x1e53e: JUMPI v1e51e(0x2c11e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2cb1e]
    =================================
    0xba: vba(0x4f74acfe) = CONST 
    0xbf: vbf = EQ vba(0x4f74acfe), v34
    0x1ef1e: v1ef1e(0x2cb1e) = CONST 
    0x1ef3e: JUMPI v1ef1e(0x2cb1e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2d51e]
    =================================
    0xc5: vc5(0x72670361) = CONST 
    0xca: vca = EQ vc5(0x72670361), v34
    0x1f91e: v1f91e(0x2d51e) = CONST 
    0x1f93e: JUMPI v1f91e(0x2d51e), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2df1e]
    =================================
    0xd0: vd0(0x732e77d0) = CONST 
    0xd5: vd5 = EQ vd0(0x732e77d0), v34
    0x2031e: v2031e(0x2df1e) = CONST 
    0x2033e: JUMPI v2031e(0x2df1e), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2e91e]
    =================================
    0xdb: vdb(0x7e2cb974) = CONST 
    0xe0: ve0 = EQ vdb(0x7e2cb974), v34
    0x20d1e: v20d1e(0x2e91e) = CONST 
    0x20d3e: JUMPI v20d1e(0x2e91e), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2f31e]
    =================================
    0xe6: ve6(0x7e56fde5) = CONST 
    0xeb: veb = EQ ve6(0x7e56fde5), v34
    0x2171e: v2171e(0x2f31e) = CONST 
    0x2173e: JUMPI v2171e(0x2f31e), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2fd1e]
    =================================
    0xf1: vf1(0x8e316327) = CONST 
    0xf6: vf6 = EQ vf1(0x8e316327), v34
    0x2211e: v2211e(0x2fd1e) = CONST 
    0x2213e: JUMPI v2211e(0x2fd1e), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x3071e]
    =================================
    0xfc: vfc(0x9ca423b3) = CONST 
    0x101: v101 = EQ vfc(0x9ca423b3), v34
    0x22b1e: v22b1e(0x3071e) = CONST 
    0x22b3e: JUMPI v22b1e(0x3071e), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x3111e]
    =================================
    0x107: v107(0xc2127e03) = CONST 
    0x10c: v10c = EQ v107(0xc2127e03), v34
    0x2351e: v2351e(0x3111e) = CONST 
    0x2353e: JUMPI v2351e(0x3111e), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x2491e, 0x31b1e]
    =================================
    0x112: v112(0xd7c8843b) = CONST 
    0x117: v117 = EQ v112(0xd7c8843b), v34
    0x23f1e: v23f1e(0x31b1e) = CONST 
    0x23f3e: JUMPI v23f1e(0x31b1e), v117

    Begin block 0x2491e
    prev=[0x0, 0x111], succ=[]
    =================================
    0x2493e: v2493e(0x11c) = CONST 
    0x2495e: CALLPRIVATE v2493e(0x11c)

    Begin block 0x31b1e
    prev=[0x111], succ=[]
    =================================
    0x31b3e: v31b3e(0x322) = CONST 
    0x31b5e: CALLPRIVATE v31b3e(0x322)

    Begin block 0x3111e
    prev=[0x106], succ=[]
    =================================
    0x3113e: v3113e(0x30f) = CONST 
    0x3115e: CALLPRIVATE v3113e(0x30f)

    Begin block 0x3071e
    prev=[0xfb], succ=[]
    =================================
    0x3073e: v3073e(0x2f0) = CONST 
    0x3075e: CALLPRIVATE v3073e(0x2f0)

    Begin block 0x2fd1e
    prev=[0xf0], succ=[]
    =================================
    0x2fd3e: v2fd3e(0x2da) = CONST 
    0x2fd5e: CALLPRIVATE v2fd3e(0x2da)

    Begin block 0x2f31e
    prev=[0xe5], succ=[]
    =================================
    0x2f33e: v2f33e(0x2c4) = CONST 
    0x2f35e: CALLPRIVATE v2f33e(0x2c4)

    Begin block 0x2e91e
    prev=[0xda], succ=[]
    =================================
    0x2e93e: v2e93e(0x2a5) = CONST 
    0x2e95e: CALLPRIVATE v2e93e(0x2a5)

    Begin block 0x2df1e
    prev=[0xcf], succ=[]
    =================================
    0x2df3e: v2df3e(0x292) = CONST 
    0x2df5e: CALLPRIVATE v2df3e(0x292)

    Begin block 0x2d51e
    prev=[0xc4], succ=[]
    =================================
    0x2d53e: v2d53e(0x273) = CONST 
    0x2d55e: CALLPRIVATE v2d53e(0x273)

    Begin block 0x2cb1e
    prev=[0xb9], succ=[]
    =================================
    0x2cb3e: v2cb3e(0x26b) = CONST 
    0x2cb5e: CALLPRIVATE v2cb3e(0x26b)

    Begin block 0x2c11e
    prev=[0xae], succ=[]
    =================================
    0x2c13e: v2c13e(0x24c) = CONST 
    0x2c15e: CALLPRIVATE v2c13e(0x24c)

    Begin block 0x2b71e
    prev=[0xa3], succ=[]
    =================================
    0x2b73e: v2b73e(0x239) = CONST 
    0x2b75e: CALLPRIVATE v2b73e(0x239)

    Begin block 0x2ad1e
    prev=[0x98], succ=[]
    =================================
    0x2ad3e: v2ad3e(0x21a) = CONST 
    0x2ad5e: CALLPRIVATE v2ad3e(0x21a)

    Begin block 0x2a31e
    prev=[0x8d], succ=[]
    =================================
    0x2a33e: v2a33e(0x204) = CONST 
    0x2a35e: CALLPRIVATE v2a33e(0x204)

    Begin block 0x2991e
    prev=[0x82], succ=[]
    =================================
    0x2993e: v2993e(0x1f9) = CONST 
    0x2995e: CALLPRIVATE v2993e(0x1f9)

    Begin block 0x28f1e
    prev=[0x77], succ=[]
    =================================
    0x28f3e: v28f3e(0x1e4) = CONST 
    0x28f5e: CALLPRIVATE v28f3e(0x1e4)

    Begin block 0x2851e
    prev=[0x6c], succ=[]
    =================================
    0x2853e: v2853e(0x1d1) = CONST 
    0x2855e: CALLPRIVATE v2853e(0x1d1)

    Begin block 0x27b1e
    prev=[0x61], succ=[]
    =================================
    0x27b3e: v27b3e(0x1b8) = CONST 
    0x27b5e: CALLPRIVATE v27b3e(0x1b8)

    Begin block 0x2711e
    prev=[0x56], succ=[]
    =================================
    0x2713e: v2713e(0x19c) = CONST 
    0x2715e: CALLPRIVATE v2713e(0x19c)

    Begin block 0x2671e
    prev=[0x4b], succ=[]
    =================================
    0x2673e: v2673e(0x175) = CONST 
    0x2675e: CALLPRIVATE v2673e(0x175)

    Begin block 0x25d1e
    prev=[0x40], succ=[]
    =================================
    0x25d3e: v25d3e(0x150) = CONST 
    0x25d5e: CALLPRIVATE v25d3e(0x150)

    Begin block 0x2531e
    prev=[0xd], succ=[]
    =================================
    0x2533e: v2533e(0x121) = CONST 
    0x2535e: CALLPRIVATE v2533e(0x121)

}

function fallback()() public {
    Begin block 0x11c
    prev=[], succ=[]
    =================================
    0x11d: v11d(0x0) = CONST 
    0x120: REVERT v11d(0x0), v11d(0x0)

}

function ceoAddress()() public {
    Begin block 0x121
    prev=[], succ=[0x128, 0x12c]
    =================================
    0x122: v122 = CALLVALUE 
    0x123: v123 = ISZERO v122
    0x124: v124(0x12c) = CONST 
    0x127: JUMPI v124(0x12c), v123

    Begin block 0x128
    prev=[0x121], succ=[]
    =================================
    0x128: v128(0x0) = CONST 
    0x12b: REVERT v128(0x0), v128(0x0)

    Begin block 0x12c
    prev=[0x121], succ=[0x341]
    =================================
    0x12d: v12d(0x60e4) = CONST 
    0x130: v130(0x341) = CONST 
    0x133: JUMP v130(0x341)

    Begin block 0x341
    prev=[0x12c], succ=[0x60e4]
    =================================
    0x342: v342(0x3) = CONST 
    0x344: v344 = SLOAD v342(0x3)
    0x345: v345(0x100) = CONST 
    0x349: v349 = DIV v344, v345(0x100)
    0x34a: v34a(0x1) = CONST 
    0x34c: v34c(0xa0) = CONST 
    0x34e: v34e(0x2) = CONST 
    0x350: v350(0x10000000000000000000000000000000000000000) = EXP v34e(0x2), v34c(0xa0)
    0x351: v351(0xffffffffffffffffffffffffffffffffffffffff) = SUB v350(0x10000000000000000000000000000000000000000), v34a(0x1)
    0x352: v352 = AND v351(0xffffffffffffffffffffffffffffffffffffffff), v349
    0x354: JUMP v12d(0x60e4)

    Begin block 0x60e4
    prev=[0x341], succ=[]
    =================================
    0x60e5: v60e5(0x40) = CONST 
    0x60e7: v60e7 = MLOAD v60e5(0x40)
    0x60e8: v60e8(0x1) = CONST 
    0x60ea: v60ea(0xa0) = CONST 
    0x60ec: v60ec(0x2) = CONST 
    0x60ee: v60ee(0x10000000000000000000000000000000000000000) = EXP v60ec(0x2), v60ea(0xa0)
    0x60ef: v60ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60ee(0x10000000000000000000000000000000000000000), v60e8(0x1)
    0x60f2: v60f2 = AND v352, v60ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x60f4: MSTORE v60e7, v60f2
    0x60f5: v60f5(0x20) = CONST 
    0x60f7: v60f7 = ADD v60f5(0x20), v60e7
    0x60f8: v60f8(0x40) = CONST 
    0x60fa: v60fa = MLOAD v60f8(0x40)
    0x60fd: v60fd = SUB v60f7, v60fa
    0x60ff: RETURN v60fa, v60fd

}

function getBalance()() public {
    Begin block 0x150
    prev=[], succ=[0x157, 0x15b]
    =================================
    0x151: v151 = CALLVALUE 
    0x152: v152 = ISZERO v151
    0x153: v153(0x15b) = CONST 
    0x156: JUMPI v153(0x15b), v152

    Begin block 0x157
    prev=[0x150], succ=[]
    =================================
    0x157: v157(0x0) = CONST 
    0x15a: REVERT v157(0x0), v157(0x0)

    Begin block 0x15b
    prev=[0x150], succ=[0x355]
    =================================
    0x15c: v15c(0x611f) = CONST 
    0x15f: v15f(0x355) = CONST 
    0x162: JUMP v15f(0x355)

    Begin block 0x355
    prev=[0x15b], succ=[0x611f]
    =================================
    0x356: v356(0x1) = CONST 
    0x358: v358(0xa0) = CONST 
    0x35a: v35a(0x2) = CONST 
    0x35c: v35c(0x10000000000000000000000000000000000000000) = EXP v35a(0x2), v358(0xa0)
    0x35d: v35d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35c(0x10000000000000000000000000000000000000000), v356(0x1)
    0x35e: v35e = ADDRESS 
    0x35f: v35f = AND v35e, v35d(0xffffffffffffffffffffffffffffffffffffffff)
    0x360: v360 = BALANCE v35f
    0x362: JUMP v15c(0x611f)

    Begin block 0x611f
    prev=[0x355], succ=[]
    =================================
    0x6120: v6120(0x40) = CONST 
    0x6122: v6122 = MLOAD v6120(0x40)
    0x6125: MSTORE v6122, v360
    0x6126: v6126(0x20) = CONST 
    0x6128: v6128 = ADD v6126(0x20), v6122
    0x6129: v6129(0x40) = CONST 
    0x612b: v612b = MLOAD v6129(0x40)
    0x612e: v612e = SUB v6128, v612b
    0x6130: RETURN v612b, v612e

}

function initialized()() public {
    Begin block 0x175
    prev=[], succ=[0x17c, 0x180]
    =================================
    0x176: v176 = CALLVALUE 
    0x177: v177 = ISZERO v176
    0x178: v178(0x180) = CONST 
    0x17b: JUMPI v178(0x180), v177

    Begin block 0x17c
    prev=[0x175], succ=[]
    =================================
    0x17c: v17c(0x0) = CONST 
    0x17f: REVERT v17c(0x0), v17c(0x0)

    Begin block 0x180
    prev=[0x175], succ=[0x363]
    =================================
    0x181: v181(0x188) = CONST 
    0x184: v184(0x363) = CONST 
    0x187: JUMP v184(0x363)

    Begin block 0x363
    prev=[0x180], succ=[0x188]
    =================================
    0x364: v364(0x3) = CONST 
    0x366: v366 = SLOAD v364(0x3)
    0x367: v367(0xff) = CONST 
    0x369: v369 = AND v367(0xff), v366
    0x36b: JUMP v181(0x188)

    Begin block 0x188
    prev=[0x363], succ=[]
    =================================
    0x189: v189(0x40) = CONST 
    0x18b: v18b = MLOAD v189(0x40)
    0x18d: v18d = ISZERO v369
    0x18e: v18e = ISZERO v18d
    0x190: MSTORE v18b, v18e
    0x191: v191(0x20) = CONST 
    0x193: v193 = ADD v191(0x20), v18b
    0x194: v194(0x40) = CONST 
    0x196: v196 = MLOAD v194(0x40)
    0x199: v199 = SUB v193, v196
    0x19b: RETURN v196, v199

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x19c
    prev=[], succ=[0x1a3, 0x1a7]
    =================================
    0x19d: v19d = CALLVALUE 
    0x19e: v19e = ISZERO v19d
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19e

    Begin block 0x1a3
    prev=[0x19c], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a7
    prev=[0x19c], succ=[0x6150]
    =================================
    0x1a8: v1a8(0x6150) = CONST 
    0x1ab: v1ab(0x4) = CONST 
    0x1ad: v1ad = CALLDATALOAD v1ab(0x4)
    0x1ae: v1ae(0x24) = CONST 
    0x1b0: v1b0 = CALLDATALOAD v1ae(0x24)
    0x1b1: v1b1(0x44) = CONST 
    0x1b3: v1b3 = CALLDATALOAD v1b1(0x44)
    0x1b4: v1b4(0x36c) = CONST 
    0x1b7: v1b7_0 = CALLPRIVATE v1b4(0x36c), v1b3, v1b0, v1ad, v1a8(0x6150)

    Begin block 0x6150
    prev=[0x1a7], succ=[]
    =================================
    0x6151: v6151(0x40) = CONST 
    0x6153: v6153 = MLOAD v6151(0x40)
    0x6156: MSTORE v6153, v1b7_0
    0x6157: v6157(0x20) = CONST 
    0x6159: v6159 = ADD v6157(0x20), v6153
    0x615a: v615a(0x40) = CONST 
    0x615c: v615c = MLOAD v615a(0x40)
    0x615f: v615f = SUB v6159, v615c
    0x6161: RETURN v615c, v615f

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x1b8
    prev=[], succ=[0x1bf, 0x1c3]
    =================================
    0x1b9: v1b9 = CALLVALUE 
    0x1ba: v1ba = ISZERO v1b9
    0x1bb: v1bb(0x1c3) = CONST 
    0x1be: JUMPI v1bb(0x1c3), v1ba

    Begin block 0x1bf
    prev=[0x1b8], succ=[]
    =================================
    0x1bf: v1bf(0x0) = CONST 
    0x1c2: REVERT v1bf(0x0), v1bf(0x0)

    Begin block 0x1c3
    prev=[0x1b8], succ=[0x6181]
    =================================
    0x1c4: v1c4(0x6181) = CONST 
    0x1c7: v1c7(0x4) = CONST 
    0x1c9: v1c9 = CALLDATALOAD v1c7(0x4)
    0x1ca: v1ca(0x24) = CONST 
    0x1cc: v1cc = CALLDATALOAD v1ca(0x24)
    0x1cd: v1cd(0x3b9) = CONST 
    0x1d0: v1d0_0 = CALLPRIVATE v1cd(0x3b9), v1cc, v1c9, v1c4(0x6181)

    Begin block 0x6181
    prev=[0x1c3], succ=[]
    =================================
    0x6182: v6182(0x40) = CONST 
    0x6184: v6184 = MLOAD v6182(0x40)
    0x6187: MSTORE v6184, v1d0_0
    0x6188: v6188(0x20) = CONST 
    0x618a: v618a = ADD v6188(0x20), v6184
    0x618b: v618b(0x40) = CONST 
    0x618d: v618d = MLOAD v618b(0x40)
    0x6190: v6190 = SUB v618a, v618d
    0x6192: RETURN v618d, v6190

}

function marketEggs()() public {
    Begin block 0x1d1
    prev=[], succ=[0x1d8, 0x1dc]
    =================================
    0x1d2: v1d2 = CALLVALUE 
    0x1d3: v1d3 = ISZERO v1d2
    0x1d4: v1d4(0x1dc) = CONST 
    0x1d7: JUMPI v1d4(0x1dc), v1d3

    Begin block 0x1d8
    prev=[0x1d1], succ=[]
    =================================
    0x1d8: v1d8(0x0) = CONST 
    0x1db: REVERT v1d8(0x0), v1d8(0x0)

    Begin block 0x1dc
    prev=[0x1d1], succ=[0x3cf]
    =================================
    0x1dd: v1dd(0x61b2) = CONST 
    0x1e0: v1e0(0x3cf) = CONST 
    0x1e3: JUMP v1e0(0x3cf)

    Begin block 0x3cf
    prev=[0x1dc], succ=[0x61b2]
    =================================
    0x3d0: v3d0(0x8) = CONST 
    0x3d2: v3d2 = SLOAD v3d0(0x8)
    0x3d4: JUMP v1dd(0x61b2)

    Begin block 0x61b2
    prev=[0x3cf], succ=[]
    =================================
    0x61b3: v61b3(0x40) = CONST 
    0x61b5: v61b5 = MLOAD v61b3(0x40)
    0x61b8: MSTORE v61b5, v3d2
    0x61b9: v61b9(0x20) = CONST 
    0x61bb: v61bb = ADD v61b9(0x20), v61b5
    0x61bc: v61bc(0x40) = CONST 
    0x61be: v61be = MLOAD v61bc(0x40)
    0x61c1: v61c1 = SUB v61bb, v61be
    0x61c3: RETURN v61be, v61c1

}

function sellEggs()() public {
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
    prev=[0x1e4], succ=[0x61e3]
    =================================
    0x1f0: v1f0(0x61e3) = CONST 
    0x1f3: v1f3(0x3d5) = CONST 
    0x1f6: CALLPRIVATE v1f3(0x3d5), v1f0(0x61e3)

    Begin block 0x61e3
    prev=[0x1ef], succ=[]
    =================================
    0x61e4: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x1f9
    prev=[], succ=[0x4bf]
    =================================
    0x1fa: v1fa(0x6204) = CONST 
    0x1fd: v1fd(0x4) = CONST 
    0x1ff: v1ff = CALLDATALOAD v1fd(0x4)
    0x200: v200(0x4bf) = CONST 
    0x203: JUMP v200(0x4bf)

    Begin block 0x4bf
    prev=[0x1f9], succ=[0x4c8, 0x4cc]
    =================================
    0x4c0: v4c0(0x8) = CONST 
    0x4c2: v4c2 = SLOAD v4c0(0x8)
    0x4c3: v4c3 = ISZERO v4c2
    0x4c4: v4c4(0x4cc) = CONST 
    0x4c7: JUMPI v4c4(0x4cc), v4c3

    Begin block 0x4c8
    prev=[0x4bf], succ=[]
    =================================
    0x4c8: v4c8(0x0) = CONST 
    0x4cb: REVERT v4c8(0x0), v4c8(0x0)

    Begin block 0x4cc
    prev=[0x4bf], succ=[0x6204]
    =================================
    0x4cd: v4cd(0x3) = CONST 
    0x4d0: v4d0 = SLOAD v4cd(0x3)
    0x4d1: v4d1(0xff) = CONST 
    0x4d3: v4d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v4d1(0xff)
    0x4d4: v4d4 = AND v4d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v4d0
    0x4d5: v4d5(0x1) = CONST 
    0x4d7: v4d7 = OR v4d5(0x1), v4d4
    0x4d9: SSTORE v4cd(0x3), v4d7
    0x4da: v4da(0x8) = CONST 
    0x4dc: SSTORE v4da(0x8), v1ff
    0x4dd: JUMP v1fa(0x6204)

    Begin block 0x6204
    prev=[0x4cc], succ=[]
    =================================
    0x6205: STOP 

}

function devFee(uint256)() public {
    Begin block 0x204
    prev=[], succ=[0x20b, 0x20f]
    =================================
    0x205: v205 = CALLVALUE 
    0x206: v206 = ISZERO v205
    0x207: v207(0x20f) = CONST 
    0x20a: JUMPI v207(0x20f), v206

    Begin block 0x20b
    prev=[0x204], succ=[]
    =================================
    0x20b: v20b(0x0) = CONST 
    0x20e: REVERT v20b(0x0), v20b(0x0)

    Begin block 0x20f
    prev=[0x204], succ=[0x6225]
    =================================
    0x210: v210(0x6225) = CONST 
    0x213: v213(0x4) = CONST 
    0x215: v215 = CALLDATALOAD v213(0x4)
    0x216: v216(0x4de) = CONST 
    0x219: v219_0 = CALLPRIVATE v216(0x4de), v215, v210(0x6225)

    Begin block 0x6225
    prev=[0x20f], succ=[]
    =================================
    0x6226: v6226(0x40) = CONST 
    0x6228: v6228 = MLOAD v6226(0x40)
    0x622b: MSTORE v6228, v219_0
    0x622c: v622c(0x20) = CONST 
    0x622e: v622e = ADD v622c(0x20), v6228
    0x622f: v622f(0x40) = CONST 
    0x6231: v6231 = MLOAD v622f(0x40)
    0x6234: v6234 = SUB v622e, v6231
    0x6236: RETURN v6231, v6234

}

function hatchEggs(address)() public {
    Begin block 0x21a
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21b: v21b = CALLVALUE 
    0x21c: v21c = ISZERO v21b
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x21a], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x21a], succ=[0x4fb]
    =================================
    0x226: v226(0x6256) = CONST 
    0x229: v229(0x1) = CONST 
    0x22b: v22b(0xa0) = CONST 
    0x22d: v22d(0x2) = CONST 
    0x22f: v22f(0x10000000000000000000000000000000000000000) = EXP v22d(0x2), v22b(0xa0)
    0x230: v230(0xffffffffffffffffffffffffffffffffffffffff) = SUB v22f(0x10000000000000000000000000000000000000000), v229(0x1)
    0x231: v231(0x4) = CONST 
    0x233: v233 = CALLDATALOAD v231(0x4)
    0x234: v234 = AND v233, v230(0xffffffffffffffffffffffffffffffffffffffff)
    0x235: v235(0x4fb) = CONST 
    0x238: JUMP v235(0x4fb)

    Begin block 0x4fb
    prev=[0x225], succ=[0x50d, 0x511]
    =================================
    0x4fc: v4fc(0x3) = CONST 
    0x4fe: v4fe = SLOAD v4fc(0x3)
    0x4ff: v4ff(0x0) = CONST 
    0x504: v504(0xff) = CONST 
    0x506: v506 = AND v504(0xff), v4fe
    0x507: v507 = ISZERO v506
    0x508: v508 = ISZERO v507
    0x509: v509(0x511) = CONST 
    0x50c: JUMPI v509(0x511), v508

    Begin block 0x50d
    prev=[0x4fb], succ=[]
    =================================
    0x50d: v50d(0x0) = CONST 
    0x510: REVERT v50d(0x0), v50d(0x0)

    Begin block 0x511
    prev=[0x4fb], succ=[0x534, 0x554]
    =================================
    0x512: v512(0x1) = CONST 
    0x514: v514(0xa0) = CONST 
    0x516: v516(0x2) = CONST 
    0x518: v518(0x10000000000000000000000000000000000000000) = EXP v516(0x2), v514(0xa0)
    0x519: v519(0xffffffffffffffffffffffffffffffffffffffff) = SUB v518(0x10000000000000000000000000000000000000000), v512(0x1)
    0x51a: v51a = CALLER 
    0x51c: v51c = AND v519(0xffffffffffffffffffffffffffffffffffffffff), v51a
    0x51d: v51d(0x0) = CONST 
    0x521: MSTORE v51d(0x0), v51c
    0x522: v522(0x7) = CONST 
    0x524: v524(0x20) = CONST 
    0x526: MSTORE v524(0x20), v522(0x7)
    0x527: v527(0x40) = CONST 
    0x52a: v52a = SHA3 v51d(0x0), v527(0x40)
    0x52b: v52b = SLOAD v52a
    0x52c: v52c = AND v52b, v519(0xffffffffffffffffffffffffffffffffffffffff)
    0x52d: v52d = ISZERO v52c
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x554) = CONST 
    0x533: JUMPI v530(0x554), v52f

    Begin block 0x534
    prev=[0x511], succ=[0x554]
    =================================
    0x535: v535(0x1) = CONST 
    0x537: v537(0xa0) = CONST 
    0x539: v539(0x2) = CONST 
    0x53b: v53b(0x10000000000000000000000000000000000000000) = EXP v539(0x2), v537(0xa0)
    0x53c: v53c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53b(0x10000000000000000000000000000000000000000), v535(0x1)
    0x53d: v53d = CALLER 
    0x53f: v53f = AND v53c(0xffffffffffffffffffffffffffffffffffffffff), v53d
    0x540: v540(0x0) = CONST 
    0x544: MSTORE v540(0x0), v53f
    0x545: v545(0x7) = CONST 
    0x547: v547(0x20) = CONST 
    0x549: MSTORE v547(0x20), v545(0x7)
    0x54a: v54a(0x40) = CONST 
    0x54d: v54d = SHA3 v540(0x0), v54a(0x40)
    0x54e: v54e = SLOAD v54d
    0x551: v551 = AND v53c(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x552: v552 = EQ v551, v53f
    0x553: v553 = ISZERO v552
    0x1242: v1242(0x554) = CONST 
    0x1262: JUMP v1242(0x554)

    Begin block 0x554
    prev=[0x511, 0x534], succ=[0x55a, 0x596]
    =================================
    0x554_0x0: v554_0 = PHI v52d, v553
    0x555: v555 = ISZERO v554_0
    0x556: v556(0x596) = CONST 
    0x559: JUMPI v556(0x596), v555

    Begin block 0x55a
    prev=[0x554], succ=[0x596]
    =================================
    0x55a: v55a = CALLER 
    0x55b: v55b(0x1) = CONST 
    0x55d: v55d(0xa0) = CONST 
    0x55f: v55f(0x2) = CONST 
    0x561: v561(0x10000000000000000000000000000000000000000) = EXP v55f(0x2), v55d(0xa0)
    0x562: v562(0xffffffffffffffffffffffffffffffffffffffff) = SUB v561(0x10000000000000000000000000000000000000000), v55b(0x1)
    0x565: v565 = AND v562(0xffffffffffffffffffffffffffffffffffffffff), v55a
    0x566: v566(0x0) = CONST 
    0x56a: MSTORE v566(0x0), v565
    0x56b: v56b(0x7) = CONST 
    0x56d: v56d(0x20) = CONST 
    0x56f: MSTORE v56d(0x20), v56b(0x7)
    0x570: v570(0x40) = CONST 
    0x573: v573 = SHA3 v566(0x0), v570(0x40)
    0x575: v575 = SLOAD v573
    0x576: v576(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58b: v58b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v576(0xffffffffffffffffffffffffffffffffffffffff)
    0x58c: v58c = AND v58b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v575
    0x58f: v58f = AND v234, v562(0xffffffffffffffffffffffffffffffffffffffff)
    0x593: v593 = OR v58f, v58c
    0x595: SSTORE v573, v593
    0x1c42: v1c42(0x596) = CONST 
    0x1c62: JUMP v1c42(0x596)

    Begin block 0x596
    prev=[0x554, 0x55a], succ=[0x59e]
    =================================
    0x597: v597(0x59e) = CONST 
    0x59a: v59a(0x66d) = CONST 
    0x59d: v59d_0 = CALLPRIVATE v59a(0x66d), v597(0x59e)

    Begin block 0x59e
    prev=[0x596], succ=[0x5ac]
    =================================
    0x5a1: v5a1(0x5ac) = CONST 
    0x5a5: v5a5(0x0) = CONST 
    0x5a7: v5a7 = SLOAD v5a5(0x0)
    0x5a8: v5a8(0x8a9) = CONST 
    0x5ab: v5ab_0 = CALLPRIVATE v5a8(0x8a9), v5a7, v59d_0, v5a1(0x5ac)

    Begin block 0x5ac
    prev=[0x59e], succ=[0x5d2]
    =================================
    0x5ad: v5ad(0x1) = CONST 
    0x5af: v5af(0xa0) = CONST 
    0x5b1: v5b1(0x2) = CONST 
    0x5b3: v5b3(0x10000000000000000000000000000000000000000) = EXP v5b1(0x2), v5af(0xa0)
    0x5b4: v5b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b3(0x10000000000000000000000000000000000000000), v5ad(0x1)
    0x5b5: v5b5 = CALLER 
    0x5b6: v5b6 = AND v5b5, v5b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b7: v5b7(0x0) = CONST 
    0x5bb: MSTORE v5b7(0x0), v5b6
    0x5bc: v5bc(0x4) = CONST 
    0x5be: v5be(0x20) = CONST 
    0x5c0: MSTORE v5be(0x20), v5bc(0x4)
    0x5c1: v5c1(0x40) = CONST 
    0x5c4: v5c4 = SHA3 v5b7(0x0), v5c1(0x40)
    0x5c5: v5c5 = SLOAD v5c4
    0x5c9: v5c9(0x5d2) = CONST 
    0x5ce: v5ce(0x89a) = CONST 
    0x5d1: v5d1_0 = CALLPRIVATE v5ce(0x89a), v5ab_0, v5c5, v5c9(0x5d2)

    Begin block 0x5d2
    prev=[0x5ac], succ=[0x651f]
    =================================
    0x5d3: v5d3(0x1) = CONST 
    0x5d5: v5d5(0xa0) = CONST 
    0x5d7: v5d7(0x2) = CONST 
    0x5d9: v5d9(0x10000000000000000000000000000000000000000) = EXP v5d7(0x2), v5d5(0xa0)
    0x5da: v5da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d9(0x10000000000000000000000000000000000000000), v5d3(0x1)
    0x5db: v5db = CALLER 
    0x5dd: v5dd = AND v5da(0xffffffffffffffffffffffffffffffffffffffff), v5db
    0x5de: v5de(0x0) = CONST 
    0x5e2: MSTORE v5de(0x0), v5dd
    0x5e3: v5e3(0x4) = CONST 
    0x5e5: v5e5(0x20) = CONST 
    0x5e9: MSTORE v5e5(0x20), v5e3(0x4)
    0x5ea: v5ea(0x40) = CONST 
    0x5ee: v5ee = SHA3 v5de(0x0), v5ea(0x40)
    0x5f2: SSTORE v5ee, v5d1_0
    0x5f3: v5f3(0x5) = CONST 
    0x5f7: MSTORE v5e5(0x20), v5f3(0x5)
    0x5fa: v5fa = SHA3 v5de(0x0), v5ea(0x40)
    0x5fd: SSTORE v5fa, v5de(0x0)
    0x5fe: v5fe(0x6) = CONST 
    0x601: MSTORE v5e5(0x20), v5fe(0x6)
    0x604: v604 = SHA3 v5de(0x0), v5ea(0x40)
    0x605: v605 = TIMESTAMP 
    0x607: SSTORE v604, v605
    0x608: v608(0x7) = CONST 
    0x60b: MSTORE v5e5(0x20), v608(0x7)
    0x60e: v60e = SHA3 v5de(0x0), v5ea(0x40)
    0x60f: v60f = SLOAD v60e
    0x612: v612 = AND v5da(0xffffffffffffffffffffffffffffffffffffffff), v60f
    0x614: MSTORE v5de(0x0), v612
    0x617: MSTORE v5e5(0x20), v5f3(0x5)
    0x61b: v61b = SHA3 v5de(0x0), v5ea(0x40)
    0x61c: v61c = SLOAD v61b
    0x61d: v61d(0x62b) = CONST 
    0x621: v621(0x651f) = CONST 
    0x627: v627(0x8a9) = CONST 
    0x62a: v62a_0 = CALLPRIVATE v627(0x8a9), v5f3(0x5), v59d_0, v621(0x651f)

    Begin block 0x651f
    prev=[0x5d2], succ=[0x62b]
    =================================
    0x6520: v6520(0x89a) = CONST 
    0x6523: v6523_0 = CALLPRIVATE v6520(0x89a), v62a_0, v61c, v61d(0x62b)

    Begin block 0x62b
    prev=[0x651f], succ=[0x6543]
    =================================
    0x62c: v62c(0x1) = CONST 
    0x62e: v62e(0xa0) = CONST 
    0x630: v630(0x2) = CONST 
    0x632: v632(0x10000000000000000000000000000000000000000) = EXP v630(0x2), v62e(0xa0)
    0x633: v633(0xffffffffffffffffffffffffffffffffffffffff) = SUB v632(0x10000000000000000000000000000000000000000), v62c(0x1)
    0x634: v634 = CALLER 
    0x636: v636 = AND v633(0xffffffffffffffffffffffffffffffffffffffff), v634
    0x637: v637(0x0) = CONST 
    0x63b: MSTORE v637(0x0), v636
    0x63c: v63c(0x7) = CONST 
    0x63e: v63e(0x20) = CONST 
    0x642: MSTORE v63e(0x20), v63c(0x7)
    0x643: v643(0x40) = CONST 
    0x647: v647 = SHA3 v637(0x0), v643(0x40)
    0x648: v648 = SLOAD v647
    0x64b: v64b = AND v633(0xffffffffffffffffffffffffffffffffffffffff), v648
    0x64d: MSTORE v637(0x0), v64b
    0x64e: v64e(0x5) = CONST 
    0x651: MSTORE v63e(0x20), v64e(0x5)
    0x652: v652 = SHA3 v637(0x0), v643(0x40)
    0x653: SSTORE v652, v6523_0
    0x654: v654(0x8) = CONST 
    0x656: v656 = SLOAD v654(0x8)
    0x657: v657(0x665) = CONST 
    0x65b: v65b(0x6543) = CONST 
    0x65f: v65f(0xa) = CONST 
    0x661: v661(0x8a9) = CONST 
    0x664: v664_0 = CALLPRIVATE v661(0x8a9), v65f(0xa), v59d_0, v65b(0x6543)

    Begin block 0x6543
    prev=[0x62b], succ=[0x665]
    =================================
    0x6544: v6544(0x89a) = CONST 
    0x6547: v6547_0 = CALLPRIVATE v6544(0x89a), v664_0, v656, v657(0x665)

    Begin block 0x665
    prev=[0x6543], succ=[0x6256]
    =================================
    0x666: v666(0x8) = CONST 
    0x668: SSTORE v666(0x8), v6547_0
    0x66c: JUMP v226(0x6256)

    Begin block 0x6256
    prev=[0x665], succ=[]
    =================================
    0x6257: STOP 

}

function getMyEggs()() public {
    Begin block 0x239
    prev=[], succ=[0x240, 0x244]
    =================================
    0x23a: v23a = CALLVALUE 
    0x23b: v23b = ISZERO v23a
    0x23c: v23c(0x244) = CONST 
    0x23f: JUMPI v23c(0x244), v23b

    Begin block 0x240
    prev=[0x239], succ=[]
    =================================
    0x240: v240(0x0) = CONST 
    0x243: REVERT v240(0x0), v240(0x0)

    Begin block 0x244
    prev=[0x239], succ=[0x6277]
    =================================
    0x245: v245(0x6277) = CONST 
    0x248: v248(0x66d) = CONST 
    0x24b: v24b_0 = CALLPRIVATE v248(0x66d), v245(0x6277)

    Begin block 0x6277
    prev=[0x244], succ=[]
    =================================
    0x6278: v6278(0x40) = CONST 
    0x627a: v627a = MLOAD v6278(0x40)
    0x627d: MSTORE v627a, v24b_0
    0x627e: v627e(0x20) = CONST 
    0x6280: v6280 = ADD v627e(0x20), v627a
    0x6281: v6281(0x40) = CONST 
    0x6283: v6283 = MLOAD v6281(0x40)
    0x6286: v6286 = SUB v6280, v6283
    0x6288: RETURN v6283, v6286

}

function lastHatch(address)() public {
    Begin block 0x24c
    prev=[], succ=[0x253, 0x257]
    =================================
    0x24d: v24d = CALLVALUE 
    0x24e: v24e = ISZERO v24d
    0x24f: v24f(0x257) = CONST 
    0x252: JUMPI v24f(0x257), v24e

    Begin block 0x253
    prev=[0x24c], succ=[]
    =================================
    0x253: v253(0x0) = CONST 
    0x256: REVERT v253(0x0), v253(0x0)

    Begin block 0x257
    prev=[0x24c], succ=[0x6a6]
    =================================
    0x258: v258(0x62a8) = CONST 
    0x25b: v25b(0x1) = CONST 
    0x25d: v25d(0xa0) = CONST 
    0x25f: v25f(0x2) = CONST 
    0x261: v261(0x10000000000000000000000000000000000000000) = EXP v25f(0x2), v25d(0xa0)
    0x262: v262(0xffffffffffffffffffffffffffffffffffffffff) = SUB v261(0x10000000000000000000000000000000000000000), v25b(0x1)
    0x263: v263(0x4) = CONST 
    0x265: v265 = CALLDATALOAD v263(0x4)
    0x266: v266 = AND v265, v262(0xffffffffffffffffffffffffffffffffffffffff)
    0x267: v267(0x6a6) = CONST 
    0x26a: JUMP v267(0x6a6)

    Begin block 0x6a6
    prev=[0x257], succ=[0x62a8]
    =================================
    0x6a7: v6a7(0x6) = CONST 
    0x6a9: v6a9(0x20) = CONST 
    0x6ab: MSTORE v6a9(0x20), v6a7(0x6)
    0x6ac: v6ac(0x0) = CONST 
    0x6b0: MSTORE v6ac(0x0), v266
    0x6b1: v6b1(0x40) = CONST 
    0x6b4: v6b4 = SHA3 v6ac(0x0), v6b1(0x40)
    0x6b5: v6b5 = SLOAD v6b4
    0x6b7: JUMP v258(0x62a8)

    Begin block 0x62a8
    prev=[0x6a6], succ=[]
    =================================
    0x62a9: v62a9(0x40) = CONST 
    0x62ab: v62ab = MLOAD v62a9(0x40)
    0x62ae: MSTORE v62ab, v6b5
    0x62af: v62af(0x20) = CONST 
    0x62b1: v62b1 = ADD v62af(0x20), v62ab
    0x62b2: v62b2(0x40) = CONST 
    0x62b4: v62b4 = MLOAD v62b2(0x40)
    0x62b7: v62b7 = SUB v62b1, v62b4
    0x62b9: RETURN v62b4, v62b7

}

function buyEggs()() public {
    Begin block 0x26b
    prev=[], succ=[0x6b8]
    =================================
    0x26c: v26c(0x62d9) = CONST 
    0x26f: v26f(0x6b8) = CONST 
    0x272: JUMP v26f(0x6b8)

    Begin block 0x6b8
    prev=[0x26b], succ=[0x6c8, 0x6cc]
    =================================
    0x6b9: v6b9(0x3) = CONST 
    0x6bb: v6bb = SLOAD v6b9(0x3)
    0x6bc: v6bc(0x0) = CONST 
    0x6bf: v6bf(0xff) = CONST 
    0x6c1: v6c1 = AND v6bf(0xff), v6bb
    0x6c2: v6c2 = ISZERO v6c1
    0x6c3: v6c3 = ISZERO v6c2
    0x6c4: v6c4(0x6cc) = CONST 
    0x6c7: JUMPI v6c4(0x6cc), v6c3

    Begin block 0x6c8
    prev=[0x6b8], succ=[]
    =================================
    0x6c8: v6c8(0x0) = CONST 
    0x6cb: REVERT v6c8(0x0), v6c8(0x0)

    Begin block 0x6cc
    prev=[0x6b8], succ=[0x6e4]
    =================================
    0x6cd: v6cd(0x6e9) = CONST 
    0x6d0: v6d0 = CALLVALUE 
    0x6d1: v6d1(0x6e4) = CONST 
    0x6d4: v6d4 = ADDRESS 
    0x6d5: v6d5(0x1) = CONST 
    0x6d7: v6d7(0xa0) = CONST 
    0x6d9: v6d9(0x2) = CONST 
    0x6db: v6db(0x10000000000000000000000000000000000000000) = EXP v6d9(0x2), v6d7(0xa0)
    0x6dc: v6dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6db(0x10000000000000000000000000000000000000000), v6d5(0x1)
    0x6dd: v6dd = AND v6dc(0xffffffffffffffffffffffffffffffffffffffff), v6d4
    0x6de: v6de = BALANCE v6dd
    0x6df: v6df = CALLVALUE 
    0x6e0: v6e0(0x8c0) = CONST 
    0x6e3: v6e3_0 = CALLPRIVATE v6e0(0x8c0), v6df, v6de, v6d1(0x6e4)

    Begin block 0x6e4
    prev=[0x6cc], succ=[0x6e9]
    =================================
    0x6e5: v6e5(0x3b9) = CONST 
    0x6e8: v6e8_0 = CALLPRIVATE v6e5(0x3b9), v6e3_0, v6d0, v6cd(0x6e9)

    Begin block 0x6e9
    prev=[0x6e4], succ=[0x6f8]
    =================================
    0x6ec: v6ec(0x6fd) = CONST 
    0x6f0: v6f0(0x6f8) = CONST 
    0x6f4: v6f4(0x4de) = CONST 
    0x6f7: v6f7_0 = CALLPRIVATE v6f4(0x4de), v6e8_0, v6f0(0x6f8)

    Begin block 0x6f8
    prev=[0x6e9], succ=[0x6fd]
    =================================
    0x6f9: v6f9(0x8c0) = CONST 
    0x6fc: v6fc_0 = CALLPRIVATE v6f9(0x8c0), v6f7_0, v6e8_0, v6ec(0x6fd)

    Begin block 0x6fd
    prev=[0x6f8], succ=[0x71d]
    =================================
    0x6fe: v6fe(0x3) = CONST 
    0x700: v700 = SLOAD v6fe(0x3)
    0x704: v704(0x100) = CONST 
    0x708: v708 = DIV v700, v704(0x100)
    0x709: v709(0x1) = CONST 
    0x70b: v70b(0xa0) = CONST 
    0x70d: v70d(0x2) = CONST 
    0x70f: v70f(0x10000000000000000000000000000000000000000) = EXP v70d(0x2), v70b(0xa0)
    0x710: v710(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70f(0x10000000000000000000000000000000000000000), v709(0x1)
    0x711: v711 = AND v710(0xffffffffffffffffffffffffffffffffffffffff), v708
    0x712: v712(0x8fc) = CONST 
    0x715: v715(0x71d) = CONST 
    0x718: v718 = CALLVALUE 
    0x719: v719(0x4de) = CONST 
    0x71c: v71c_0 = CALLPRIVATE v719(0x4de), v718, v715(0x71d)

    Begin block 0x71d
    prev=[0x6fd], succ=[0x73e, 0x742]
    =================================
    0x720: v720 = ISZERO v71c_0
    0x721: v721 = MUL v720, v712(0x8fc)
    0x723: v723(0x40) = CONST 
    0x725: v725 = MLOAD v723(0x40)
    0x726: v726(0x0) = CONST 
    0x728: v728(0x40) = CONST 
    0x72a: v72a = MLOAD v728(0x40)
    0x72d: v72d = SUB v725, v72a
    0x732: v732 = CALL v721, v711, v71c_0, v72a, v72d, v72a, v726(0x0)
    0x738: v738 = ISZERO v732
    0x739: v739 = ISZERO v738
    0x73a: v73a(0x742) = CONST 
    0x73d: JUMPI v73a(0x742), v739

    Begin block 0x73e
    prev=[0x71d], succ=[]
    =================================
    0x73e: v73e(0x0) = CONST 
    0x741: REVERT v73e(0x0), v73e(0x0)

    Begin block 0x742
    prev=[0x71d], succ=[0x765]
    =================================
    0x743: v743(0x1) = CONST 
    0x745: v745(0xa0) = CONST 
    0x747: v747(0x2) = CONST 
    0x749: v749(0x10000000000000000000000000000000000000000) = EXP v747(0x2), v745(0xa0)
    0x74a: v74a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v749(0x10000000000000000000000000000000000000000), v743(0x1)
    0x74b: v74b = CALLER 
    0x74c: v74c = AND v74b, v74a(0xffffffffffffffffffffffffffffffffffffffff)
    0x74d: v74d(0x0) = CONST 
    0x751: MSTORE v74d(0x0), v74c
    0x752: v752(0x5) = CONST 
    0x754: v754(0x20) = CONST 
    0x756: MSTORE v754(0x20), v752(0x5)
    0x757: v757(0x40) = CONST 
    0x75a: v75a = SHA3 v74d(0x0), v757(0x40)
    0x75b: v75b = SLOAD v75a
    0x75c: v75c(0x765) = CONST 
    0x761: v761(0x89a) = CONST 
    0x764: v764_0 = CALLPRIVATE v761(0x89a), v6fc_0, v75b, v75c(0x765)

    Begin block 0x765
    prev=[0x742], succ=[0x62d9]
    =================================
    0x766: v766(0x1) = CONST 
    0x768: v768(0xa0) = CONST 
    0x76a: v76a(0x2) = CONST 
    0x76c: v76c(0x10000000000000000000000000000000000000000) = EXP v76a(0x2), v768(0xa0)
    0x76d: v76d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v76c(0x10000000000000000000000000000000000000000), v766(0x1)
    0x76e: v76e = CALLER 
    0x76f: v76f = AND v76e, v76d(0xffffffffffffffffffffffffffffffffffffffff)
    0x770: v770(0x0) = CONST 
    0x774: MSTORE v770(0x0), v76f
    0x775: v775(0x5) = CONST 
    0x777: v777(0x20) = CONST 
    0x779: MSTORE v777(0x20), v775(0x5)
    0x77a: v77a(0x40) = CONST 
    0x77d: v77d = SHA3 v770(0x0), v77a(0x40)
    0x77e: SSTORE v77d, v764_0
    0x780: JUMP v26c(0x62d9)

    Begin block 0x62d9
    prev=[0x765], succ=[]
    =================================
    0x62da: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x273
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x274: v274 = CALLVALUE 
    0x275: v275 = ISZERO v274
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x273], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x273], succ=[0x781]
    =================================
    0x27f: v27f(0x62fa) = CONST 
    0x282: v282(0x1) = CONST 
    0x284: v284(0xa0) = CONST 
    0x286: v286(0x2) = CONST 
    0x288: v288(0x10000000000000000000000000000000000000000) = EXP v286(0x2), v284(0xa0)
    0x289: v289(0xffffffffffffffffffffffffffffffffffffffff) = SUB v288(0x10000000000000000000000000000000000000000), v282(0x1)
    0x28a: v28a(0x4) = CONST 
    0x28c: v28c = CALLDATALOAD v28a(0x4)
    0x28d: v28d = AND v28c, v289(0xffffffffffffffffffffffffffffffffffffffff)
    0x28e: v28e(0x781) = CONST 
    0x291: JUMP v28e(0x781)

    Begin block 0x781
    prev=[0x27e], succ=[0x62fa]
    =================================
    0x782: v782(0x5) = CONST 
    0x784: v784(0x20) = CONST 
    0x786: MSTORE v784(0x20), v782(0x5)
    0x787: v787(0x0) = CONST 
    0x78b: MSTORE v787(0x0), v28d
    0x78c: v78c(0x40) = CONST 
    0x78f: v78f = SHA3 v787(0x0), v78c(0x40)
    0x790: v790 = SLOAD v78f
    0x792: JUMP v27f(0x62fa)

    Begin block 0x62fa
    prev=[0x781], succ=[]
    =================================
    0x62fb: v62fb(0x40) = CONST 
    0x62fd: v62fd = MLOAD v62fb(0x40)
    0x6300: MSTORE v62fd, v790
    0x6301: v6301(0x20) = CONST 
    0x6303: v6303 = ADD v6301(0x20), v62fd
    0x6304: v6304(0x40) = CONST 
    0x6306: v6306 = MLOAD v6304(0x40)
    0x6309: v6309 = SUB v6303, v6306
    0x630b: RETURN v6306, v6309

}

function EGGS_TO_HATCH_1SHRIMP()() public {
    Begin block 0x292
    prev=[], succ=[0x299, 0x29d]
    =================================
    0x293: v293 = CALLVALUE 
    0x294: v294 = ISZERO v293
    0x295: v295(0x29d) = CONST 
    0x298: JUMPI v295(0x29d), v294

    Begin block 0x299
    prev=[0x292], succ=[]
    =================================
    0x299: v299(0x0) = CONST 
    0x29c: REVERT v299(0x0), v299(0x0)

    Begin block 0x29d
    prev=[0x292], succ=[0x793]
    =================================
    0x29e: v29e(0x632b) = CONST 
    0x2a1: v2a1(0x793) = CONST 
    0x2a4: JUMP v2a1(0x793)

    Begin block 0x793
    prev=[0x29d], succ=[0x632b]
    =================================
    0x794: v794(0x0) = CONST 
    0x796: v796 = SLOAD v794(0x0)
    0x798: JUMP v29e(0x632b)

    Begin block 0x632b
    prev=[0x793], succ=[]
    =================================
    0x632c: v632c(0x40) = CONST 
    0x632e: v632e = MLOAD v632c(0x40)
    0x6331: MSTORE v632e, v796
    0x6332: v6332(0x20) = CONST 
    0x6334: v6334 = ADD v6332(0x20), v632e
    0x6335: v6335(0x40) = CONST 
    0x6337: v6337 = MLOAD v6335(0x40)
    0x633a: v633a = SUB v6334, v6337
    0x633c: RETURN v6337, v633a

}

function hatcheryShrimp(address)() public {
    Begin block 0x2a5
    prev=[], succ=[0x2ac, 0x2b0]
    =================================
    0x2a6: v2a6 = CALLVALUE 
    0x2a7: v2a7 = ISZERO v2a6
    0x2a8: v2a8(0x2b0) = CONST 
    0x2ab: JUMPI v2a8(0x2b0), v2a7

    Begin block 0x2ac
    prev=[0x2a5], succ=[]
    =================================
    0x2ac: v2ac(0x0) = CONST 
    0x2af: REVERT v2ac(0x0), v2ac(0x0)

    Begin block 0x2b0
    prev=[0x2a5], succ=[0x799]
    =================================
    0x2b1: v2b1(0x635c) = CONST 
    0x2b4: v2b4(0x1) = CONST 
    0x2b6: v2b6(0xa0) = CONST 
    0x2b8: v2b8(0x2) = CONST 
    0x2ba: v2ba(0x10000000000000000000000000000000000000000) = EXP v2b8(0x2), v2b6(0xa0)
    0x2bb: v2bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ba(0x10000000000000000000000000000000000000000), v2b4(0x1)
    0x2bc: v2bc(0x4) = CONST 
    0x2be: v2be = CALLDATALOAD v2bc(0x4)
    0x2bf: v2bf = AND v2be, v2bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c0: v2c0(0x799) = CONST 
    0x2c3: JUMP v2c0(0x799)

    Begin block 0x799
    prev=[0x2b0], succ=[0x635c]
    =================================
    0x79a: v79a(0x4) = CONST 
    0x79c: v79c(0x20) = CONST 
    0x79e: MSTORE v79c(0x20), v79a(0x4)
    0x79f: v79f(0x0) = CONST 
    0x7a3: MSTORE v79f(0x0), v2bf
    0x7a4: v7a4(0x40) = CONST 
    0x7a7: v7a7 = SHA3 v79f(0x0), v7a4(0x40)
    0x7a8: v7a8 = SLOAD v7a7
    0x7aa: JUMP v2b1(0x635c)

    Begin block 0x635c
    prev=[0x799], succ=[]
    =================================
    0x635d: v635d(0x40) = CONST 
    0x635f: v635f = MLOAD v635d(0x40)
    0x6362: MSTORE v635f, v7a8
    0x6363: v6363(0x20) = CONST 
    0x6365: v6365 = ADD v6363(0x20), v635f
    0x6366: v6366(0x40) = CONST 
    0x6368: v6368 = MLOAD v6366(0x40)
    0x636b: v636b = SUB v6365, v6368
    0x636d: RETURN v6368, v636b

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x2c4
    prev=[], succ=[0x2cb, 0x2cf]
    =================================
    0x2c5: v2c5 = CALLVALUE 
    0x2c6: v2c6 = ISZERO v2c5
    0x2c7: v2c7(0x2cf) = CONST 
    0x2ca: JUMPI v2c7(0x2cf), v2c6

    Begin block 0x2cb
    prev=[0x2c4], succ=[]
    =================================
    0x2cb: v2cb(0x0) = CONST 
    0x2ce: REVERT v2cb(0x0), v2cb(0x0)

    Begin block 0x2cf
    prev=[0x2c4], succ=[0x638d]
    =================================
    0x2d0: v2d0(0x638d) = CONST 
    0x2d3: v2d3(0x4) = CONST 
    0x2d5: v2d5 = CALLDATALOAD v2d3(0x4)
    0x2d6: v2d6(0x7ab) = CONST 
    0x2d9: v2d9_0 = CALLPRIVATE v2d6(0x7ab), v2d5, v2d0(0x638d)

    Begin block 0x638d
    prev=[0x2cf], succ=[]
    =================================
    0x638e: v638e(0x40) = CONST 
    0x6390: v6390 = MLOAD v638e(0x40)
    0x6393: MSTORE v6390, v2d9_0
    0x6394: v6394(0x20) = CONST 
    0x6396: v6396 = ADD v6394(0x20), v6390
    0x6397: v6397(0x40) = CONST 
    0x6399: v6399 = MLOAD v6397(0x40)
    0x639c: v639c = SUB v6396, v6399
    0x639e: RETURN v6399, v639c

}

function calculateEggSell(uint256)() public {
    Begin block 0x2da
    prev=[], succ=[0x2e1, 0x2e5]
    =================================
    0x2db: v2db = CALLVALUE 
    0x2dc: v2dc = ISZERO v2db
    0x2dd: v2dd(0x2e5) = CONST 
    0x2e0: JUMPI v2dd(0x2e5), v2dc

    Begin block 0x2e1
    prev=[0x2da], succ=[]
    =================================
    0x2e1: v2e1(0x0) = CONST 
    0x2e4: REVERT v2e1(0x0), v2e1(0x0)

    Begin block 0x2e5
    prev=[0x2da], succ=[0x63be]
    =================================
    0x2e6: v2e6(0x63be) = CONST 
    0x2e9: v2e9(0x4) = CONST 
    0x2eb: v2eb = CALLDATALOAD v2e9(0x4)
    0x2ec: v2ec(0x7c1) = CONST 
    0x2ef: v2ef_0 = CALLPRIVATE v2ec(0x7c1), v2eb, v2e6(0x63be)

    Begin block 0x63be
    prev=[0x2e5], succ=[]
    =================================
    0x63bf: v63bf(0x40) = CONST 
    0x63c1: v63c1 = MLOAD v63bf(0x40)
    0x63c4: MSTORE v63c1, v2ef_0
    0x63c5: v63c5(0x20) = CONST 
    0x63c7: v63c7 = ADD v63c5(0x20), v63c1
    0x63c8: v63c8(0x40) = CONST 
    0x63ca: v63ca = MLOAD v63c8(0x40)
    0x63cd: v63cd = SUB v63c7, v63ca
    0x63cf: RETURN v63ca, v63cd

}

function referrals(address)() public {
    Begin block 0x2f0
    prev=[], succ=[0x2f7, 0x2fb]
    =================================
    0x2f1: v2f1 = CALLVALUE 
    0x2f2: v2f2 = ISZERO v2f1
    0x2f3: v2f3(0x2fb) = CONST 
    0x2f6: JUMPI v2f3(0x2fb), v2f2

    Begin block 0x2f7
    prev=[0x2f0], succ=[]
    =================================
    0x2f7: v2f7(0x0) = CONST 
    0x2fa: REVERT v2f7(0x0), v2f7(0x0)

    Begin block 0x2fb
    prev=[0x2f0], succ=[0x7da]
    =================================
    0x2fc: v2fc(0x63ef) = CONST 
    0x2ff: v2ff(0x1) = CONST 
    0x301: v301(0xa0) = CONST 
    0x303: v303(0x2) = CONST 
    0x305: v305(0x10000000000000000000000000000000000000000) = EXP v303(0x2), v301(0xa0)
    0x306: v306(0xffffffffffffffffffffffffffffffffffffffff) = SUB v305(0x10000000000000000000000000000000000000000), v2ff(0x1)
    0x307: v307(0x4) = CONST 
    0x309: v309 = CALLDATALOAD v307(0x4)
    0x30a: v30a = AND v309, v306(0xffffffffffffffffffffffffffffffffffffffff)
    0x30b: v30b(0x7da) = CONST 
    0x30e: JUMP v30b(0x7da)

    Begin block 0x7da
    prev=[0x2fb], succ=[0x63ef]
    =================================
    0x7db: v7db(0x7) = CONST 
    0x7dd: v7dd(0x20) = CONST 
    0x7df: MSTORE v7dd(0x20), v7db(0x7)
    0x7e0: v7e0(0x0) = CONST 
    0x7e4: MSTORE v7e0(0x0), v30a
    0x7e5: v7e5(0x40) = CONST 
    0x7e8: v7e8 = SHA3 v7e0(0x0), v7e5(0x40)
    0x7e9: v7e9 = SLOAD v7e8
    0x7ea: v7ea(0x1) = CONST 
    0x7ec: v7ec(0xa0) = CONST 
    0x7ee: v7ee(0x2) = CONST 
    0x7f0: v7f0(0x10000000000000000000000000000000000000000) = EXP v7ee(0x2), v7ec(0xa0)
    0x7f1: v7f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f0(0x10000000000000000000000000000000000000000), v7ea(0x1)
    0x7f2: v7f2 = AND v7f1(0xffffffffffffffffffffffffffffffffffffffff), v7e9
    0x7f4: JUMP v2fc(0x63ef)

    Begin block 0x63ef
    prev=[0x7da], succ=[]
    =================================
    0x63f0: v63f0(0x40) = CONST 
    0x63f2: v63f2 = MLOAD v63f0(0x40)
    0x63f3: v63f3(0x1) = CONST 
    0x63f5: v63f5(0xa0) = CONST 
    0x63f7: v63f7(0x2) = CONST 
    0x63f9: v63f9(0x10000000000000000000000000000000000000000) = EXP v63f7(0x2), v63f5(0xa0)
    0x63fa: v63fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63f9(0x10000000000000000000000000000000000000000), v63f3(0x1)
    0x63fd: v63fd = AND v7f2, v63fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x63ff: MSTORE v63f2, v63fd
    0x6400: v6400(0x20) = CONST 
    0x6402: v6402 = ADD v6400(0x20), v63f2
    0x6403: v6403(0x40) = CONST 
    0x6405: v6405 = MLOAD v6403(0x40)
    0x6408: v6408 = SUB v6402, v6405
    0x640a: RETURN v6405, v6408

}

function getMyShrimp()() public {
    Begin block 0x30f
    prev=[], succ=[0x316, 0x31a]
    =================================
    0x310: v310 = CALLVALUE 
    0x311: v311 = ISZERO v310
    0x312: v312(0x31a) = CONST 
    0x315: JUMPI v312(0x31a), v311

    Begin block 0x316
    prev=[0x30f], succ=[]
    =================================
    0x316: v316(0x0) = CONST 
    0x319: REVERT v316(0x0), v316(0x0)

    Begin block 0x31a
    prev=[0x30f], succ=[0x7f5]
    =================================
    0x31b: v31b(0x642a) = CONST 
    0x31e: v31e(0x7f5) = CONST 
    0x321: JUMP v31e(0x7f5)

    Begin block 0x7f5
    prev=[0x31a], succ=[0x642a]
    =================================
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8(0xa0) = CONST 
    0x7fa: v7fa(0x2) = CONST 
    0x7fc: v7fc(0x10000000000000000000000000000000000000000) = EXP v7fa(0x2), v7f8(0xa0)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fc(0x10000000000000000000000000000000000000000), v7f6(0x1)
    0x7fe: v7fe = CALLER 
    0x7ff: v7ff = AND v7fe, v7fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x800: v800(0x0) = CONST 
    0x804: MSTORE v800(0x0), v7ff
    0x805: v805(0x4) = CONST 
    0x807: v807(0x20) = CONST 
    0x809: MSTORE v807(0x20), v805(0x4)
    0x80a: v80a(0x40) = CONST 
    0x80d: v80d = SHA3 v800(0x0), v80a(0x40)
    0x80e: v80e = SLOAD v80d
    0x810: JUMP v31b(0x642a)

    Begin block 0x642a
    prev=[0x7f5], succ=[]
    =================================
    0x642b: v642b(0x40) = CONST 
    0x642d: v642d = MLOAD v642b(0x40)
    0x6430: MSTORE v642d, v80e
    0x6431: v6431(0x20) = CONST 
    0x6433: v6433 = ADD v6431(0x20), v642d
    0x6434: v6434(0x40) = CONST 
    0x6436: v6436 = MLOAD v6434(0x40)
    0x6439: v6439 = SUB v6433, v6436
    0x643b: RETURN v6436, v6439

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x322
    prev=[], succ=[0x329, 0x32d]
    =================================
    0x323: v323 = CALLVALUE 
    0x324: v324 = ISZERO v323
    0x325: v325(0x32d) = CONST 
    0x328: JUMPI v325(0x32d), v324

    Begin block 0x329
    prev=[0x322], succ=[]
    =================================
    0x329: v329(0x0) = CONST 
    0x32c: REVERT v329(0x0), v329(0x0)

    Begin block 0x32d
    prev=[0x322], succ=[0x645b]
    =================================
    0x32e: v32e(0x645b) = CONST 
    0x331: v331(0x1) = CONST 
    0x333: v333(0xa0) = CONST 
    0x335: v335(0x2) = CONST 
    0x337: v337(0x10000000000000000000000000000000000000000) = EXP v335(0x2), v333(0xa0)
    0x338: v338(0xffffffffffffffffffffffffffffffffffffffff) = SUB v337(0x10000000000000000000000000000000000000000), v331(0x1)
    0x339: v339(0x4) = CONST 
    0x33b: v33b = CALLDATALOAD v339(0x4)
    0x33c: v33c = AND v33b, v338(0xffffffffffffffffffffffffffffffffffffffff)
    0x33d: v33d(0x811) = CONST 
    0x340: v340_0 = CALLPRIVATE v33d(0x811), v33c, v32e(0x645b)

    Begin block 0x645b
    prev=[0x32d], succ=[]
    =================================
    0x645c: v645c(0x40) = CONST 
    0x645e: v645e = MLOAD v645c(0x40)
    0x6461: MSTORE v645e, v340_0
    0x6462: v6462(0x20) = CONST 
    0x6464: v6464 = ADD v6462(0x20), v645e
    0x6465: v6465(0x40) = CONST 
    0x6467: v6467 = MLOAD v6465(0x40)
    0x646a: v646a = SUB v6464, v6467
    0x646c: RETURN v6467, v646a

}

function 0x36c(v36carg0, v36carg1, v36carg2, v36carg3) private {
    Begin block 0x36c
    prev=[], succ=[0x37d]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x36f: v36f(0x3b1) = CONST 
    0x372: v372(0x37d) = CONST 
    0x375: v375(0x1) = CONST 
    0x377: v377 = SLOAD v375(0x1)
    0x379: v379(0x864) = CONST 
    0x37c: v37c_0 = CALLPRIVATE v379(0x864), v36carg0, v377, v372(0x37d)

    Begin block 0x37d
    prev=[0x36c], succ=[0x395]
    =================================
    0x37e: v37e(0x3ac) = CONST 
    0x381: v381(0x2) = CONST 
    0x383: v383 = SLOAD v381(0x2)
    0x384: v384(0x648c) = CONST 
    0x387: v387(0x3a6) = CONST 
    0x38a: v38a(0x395) = CONST 
    0x38d: v38d(0x1) = CONST 
    0x38f: v38f = SLOAD v38d(0x1)
    0x391: v391(0x864) = CONST 
    0x394: v394_0 = CALLPRIVATE v391(0x864), v36carg1, v38f, v38a(0x395)

    Begin block 0x395
    prev=[0x37d], succ=[0x64b0]
    =================================
    0x396: v396(0x64b0) = CONST 
    0x399: v399(0x2) = CONST 
    0x39b: v39b = SLOAD v399(0x2)
    0x39d: v39d(0x864) = CONST 
    0x3a0: v3a0_0 = CALLPRIVATE v39d(0x864), v36carg2, v39b, v396(0x64b0)

    Begin block 0x64b0
    prev=[0x395], succ=[0x3a6]
    =================================
    0x64b1: v64b1(0x89a) = CONST 
    0x64b4: v64b4_0 = CALLPRIVATE v64b1(0x89a), v3a0_0, v394_0, v387(0x3a6)

    Begin block 0x3a6
    prev=[0x64b0], succ=[0x648c]
    =================================
    0x3a8: v3a8(0x8a9) = CONST 
    0x3ab: v3ab_0 = CALLPRIVATE v3a8(0x8a9), v36carg2, v64b4_0, v384(0x648c)

    Begin block 0x648c
    prev=[0x3a6], succ=[0x3ac]
    =================================
    0x648d: v648d(0x89a) = CONST 
    0x6490: v6490_0 = CALLPRIVATE v648d(0x89a), v3ab_0, v383, v37e(0x3ac)

    Begin block 0x3ac
    prev=[0x648c], succ=[0x3b1]
    =================================
    0x3ad: v3ad(0x8a9) = CONST 
    0x3b0: v3b0_0 = CALLPRIVATE v3ad(0x8a9), v6490_0, v37c_0, v36f(0x3b1)

    Begin block 0x3b1
    prev=[0x3ac], succ=[]
    =================================
    0x3b8: RETURNPRIVATE v36carg3, v3b0_0

}

function 0x3b9(v3b9arg0, v3b9arg1, v3b9arg2) private {
    Begin block 0x3b9
    prev=[], succ=[0x64d4]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bc: v3bc(0x64d4) = CONST 
    0x3c1: v3c1(0x8) = CONST 
    0x3c3: v3c3 = SLOAD v3c1(0x8)
    0x3c4: v3c4(0x36c) = CONST 
    0x3c7: v3c7_0 = CALLPRIVATE v3c4(0x36c), v3c3, v3b9arg0, v3b9arg1, v3bc(0x64d4)

    Begin block 0x64d4
    prev=[0x3b9], succ=[]
    =================================
    0x64da: RETURNPRIVATE v3b9arg2, v3c7_0

}

function 0x3d5(v3d5arg0) private {
    Begin block 0x3d5
    prev=[], succ=[0x3e9, 0x3ed]
    =================================
    0x3d6: v3d6(0x3) = CONST 
    0x3d8: v3d8 = SLOAD v3d6(0x3)
    0x3d9: v3d9(0x0) = CONST 
    0x3e0: v3e0(0xff) = CONST 
    0x3e2: v3e2 = AND v3e0(0xff), v3d8
    0x3e3: v3e3 = ISZERO v3e2
    0x3e4: v3e4 = ISZERO v3e3
    0x3e5: v3e5(0x3ed) = CONST 
    0x3e8: JUMPI v3e5(0x3ed), v3e4

    Begin block 0x3e9
    prev=[0x3d5], succ=[]
    =================================
    0x3e9: v3e9(0x0) = CONST 
    0x3ec: REVERT v3e9(0x0), v3e9(0x0)

    Begin block 0x3ed
    prev=[0x3d5], succ=[0x3f5]
    =================================
    0x3ee: v3ee(0x3f5) = CONST 
    0x3f1: v3f1(0x66d) = CONST 
    0x3f4: v3f4_0 = CALLPRIVATE v3f1(0x66d), v3ee(0x3f5)

    Begin block 0x3f5
    prev=[0x3ed], succ=[0x400]
    =================================
    0x3f8: v3f8(0x400) = CONST 
    0x3fc: v3fc(0x7c1) = CONST 
    0x3ff: v3ff_0 = CALLPRIVATE v3fc(0x7c1), v3f4_0, v3f8(0x400)

    Begin block 0x400
    prev=[0x3f5], succ=[0x40b]
    =================================
    0x403: v403(0x40b) = CONST 
    0x407: v407(0x4de) = CONST 
    0x40a: v40a_0 = CALLPRIVATE v407(0x4de), v3ff_0, v403(0x40b)

    Begin block 0x40b
    prev=[0x400], succ=[0x443]
    =================================
    0x40c: v40c(0x1) = CONST 
    0x40e: v40e(0xa0) = CONST 
    0x410: v410(0x2) = CONST 
    0x412: v412(0x10000000000000000000000000000000000000000) = EXP v410(0x2), v40e(0xa0)
    0x413: v413(0xffffffffffffffffffffffffffffffffffffffff) = SUB v412(0x10000000000000000000000000000000000000000), v40c(0x1)
    0x414: v414 = CALLER 
    0x415: v415 = AND v414, v413(0xffffffffffffffffffffffffffffffffffffffff)
    0x416: v416(0x0) = CONST 
    0x41a: MSTORE v416(0x0), v415
    0x41b: v41b(0x5) = CONST 
    0x41d: v41d(0x20) = CONST 
    0x421: MSTORE v41d(0x20), v41b(0x5)
    0x422: v422(0x40) = CONST 
    0x426: v426 = SHA3 v416(0x0), v422(0x40)
    0x429: SSTORE v426, v416(0x0)
    0x42a: v42a(0x6) = CONST 
    0x42e: MSTORE v41d(0x20), v42a(0x6)
    0x430: v430 = SHA3 v416(0x0), v422(0x40)
    0x431: v431 = TIMESTAMP 
    0x433: SSTORE v430, v431
    0x434: v434(0x8) = CONST 
    0x436: v436 = SLOAD v434(0x8)
    0x43a: v43a(0x443) = CONST 
    0x43f: v43f(0x89a) = CONST 
    0x442: v442_0 = CALLPRIVATE v43f(0x89a), v3f4_0, v436, v43a(0x443)

    Begin block 0x443
    prev=[0x40b], succ=[0x47a, 0x47e]
    =================================
    0x444: v444(0x8) = CONST 
    0x446: SSTORE v444(0x8), v442_0
    0x447: v447(0x3) = CONST 
    0x449: v449 = SLOAD v447(0x3)
    0x44a: v44a(0x100) = CONST 
    0x44e: v44e = DIV v449, v44a(0x100)
    0x44f: v44f(0x1) = CONST 
    0x451: v451(0xa0) = CONST 
    0x453: v453(0x2) = CONST 
    0x455: v455(0x10000000000000000000000000000000000000000) = EXP v453(0x2), v451(0xa0)
    0x456: v456(0xffffffffffffffffffffffffffffffffffffffff) = SUB v455(0x10000000000000000000000000000000000000000), v44f(0x1)
    0x457: v457 = AND v456(0xffffffffffffffffffffffffffffffffffffffff), v44e
    0x458: v458(0x8fc) = CONST 
    0x45c: v45c = ISZERO v40a_0
    0x45d: v45d = MUL v45c, v458(0x8fc)
    0x45f: v45f(0x40) = CONST 
    0x461: v461 = MLOAD v45f(0x40)
    0x462: v462(0x0) = CONST 
    0x464: v464(0x40) = CONST 
    0x466: v466 = MLOAD v464(0x40)
    0x469: v469 = SUB v461, v466
    0x46e: v46e = CALL v45d, v457, v40a_0, v466, v469, v466, v462(0x0)
    0x474: v474 = ISZERO v46e
    0x475: v475 = ISZERO v474
    0x476: v476(0x47e) = CONST 
    0x479: JUMPI v476(0x47e), v475

    Begin block 0x47a
    prev=[0x443], succ=[]
    =================================
    0x47a: v47a(0x0) = CONST 
    0x47d: REVERT v47a(0x0), v47a(0x0)

    Begin block 0x47e
    prev=[0x443], succ=[0x495]
    =================================
    0x47f: v47f = CALLER 
    0x480: v480(0x1) = CONST 
    0x482: v482(0xa0) = CONST 
    0x484: v484(0x2) = CONST 
    0x486: v486(0x10000000000000000000000000000000000000000) = EXP v484(0x2), v482(0xa0)
    0x487: v487(0xffffffffffffffffffffffffffffffffffffffff) = SUB v486(0x10000000000000000000000000000000000000000), v480(0x1)
    0x488: v488 = AND v487(0xffffffffffffffffffffffffffffffffffffffff), v47f
    0x489: v489(0x8fc) = CONST 
    0x48c: v48c(0x495) = CONST 
    0x491: v491(0x8c0) = CONST 
    0x494: v494_0 = CALLPRIVATE v491(0x8c0), v40a_0, v3ff_0, v48c(0x495)

    Begin block 0x495
    prev=[0x47e], succ=[0x4b6, 0x4ba]
    =================================
    0x498: v498 = ISZERO v494_0
    0x499: v499 = MUL v498, v489(0x8fc)
    0x49b: v49b(0x40) = CONST 
    0x49d: v49d = MLOAD v49b(0x40)
    0x49e: v49e(0x0) = CONST 
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5 = SUB v49d, v4a2
    0x4aa: v4aa = CALL v499, v488, v494_0, v4a2, v4a5, v4a2, v49e(0x0)
    0x4b0: v4b0 = ISZERO v4aa
    0x4b1: v4b1 = ISZERO v4b0
    0x4b2: v4b2(0x4ba) = CONST 
    0x4b5: JUMPI v4b2(0x4ba), v4b1

    Begin block 0x4b6
    prev=[0x495], succ=[]
    =================================
    0x4b6: v4b6(0x0) = CONST 
    0x4b9: REVERT v4b6(0x0), v4b6(0x0)

    Begin block 0x4ba
    prev=[0x495], succ=[]
    =================================
    0x4be: RETURNPRIVATE v3d5arg0

}

function 0x4de(v4dearg0, v4dearg1) private {
    Begin block 0x4de
    prev=[], succ=[0x4ee]
    =================================
    0x4df: v4df(0x0) = CONST 
    0x4e1: v4e1(0x64fa) = CONST 
    0x4e4: v4e4(0x4ee) = CONST 
    0x4e8: v4e8(0x4) = CONST 
    0x4ea: v4ea(0x864) = CONST 
    0x4ed: v4ed_0 = CALLPRIVATE v4ea(0x864), v4e8(0x4), v4dearg0, v4e4(0x4ee)

    Begin block 0x4ee
    prev=[0x4de], succ=[0x64fa]
    =================================
    0x4ef: v4ef(0x64) = CONST 
    0x4f1: v4f1(0x8a9) = CONST 
    0x4f4: v4f4_0 = CALLPRIVATE v4f1(0x8a9), v4ef(0x64), v4ed_0, v4e1(0x64fa)

    Begin block 0x64fa
    prev=[0x4ee], succ=[]
    =================================
    0x64ff: RETURNPRIVATE v4dearg1, v4f4_0

}

function 0x66d(v66darg0) private {
    Begin block 0x66d
    prev=[], succ=[0x6567]
    =================================
    0x66e: v66e(0x0) = CONST 
    0x670: v670(0x6a1) = CONST 
    0x673: v673(0x5) = CONST 
    0x675: v675(0x0) = CONST 
    0x677: v677 = CALLER 
    0x678: v678(0x1) = CONST 
    0x67a: v67a(0xa0) = CONST 
    0x67c: v67c(0x2) = CONST 
    0x67e: v67e(0x10000000000000000000000000000000000000000) = EXP v67c(0x2), v67a(0xa0)
    0x67f: v67f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67e(0x10000000000000000000000000000000000000000), v678(0x1)
    0x680: v680 = AND v67f(0xffffffffffffffffffffffffffffffffffffffff), v677
    0x681: v681(0x1) = CONST 
    0x683: v683(0xa0) = CONST 
    0x685: v685(0x2) = CONST 
    0x687: v687(0x10000000000000000000000000000000000000000) = EXP v685(0x2), v683(0xa0)
    0x688: v688(0xffffffffffffffffffffffffffffffffffffffff) = SUB v687(0x10000000000000000000000000000000000000000), v681(0x1)
    0x689: v689 = AND v688(0xffffffffffffffffffffffffffffffffffffffff), v680
    0x68b: MSTORE v675(0x0), v689
    0x68c: v68c(0x20) = CONST 
    0x68e: v68e(0x20) = ADD v68c(0x20), v675(0x0)
    0x691: MSTORE v68e(0x20), v673(0x5)
    0x692: v692(0x20) = CONST 
    0x694: v694(0x40) = ADD v692(0x20), v68e(0x20)
    0x695: v695(0x0) = CONST 
    0x697: v697 = SHA3 v695(0x0), v694(0x40)
    0x698: v698 = SLOAD v697
    0x699: v699(0x6567) = CONST 
    0x69c: v69c = CALLER 
    0x69d: v69d(0x811) = CONST 
    0x6a0: v6a0_0 = CALLPRIVATE v69d(0x811), v69c, v699(0x6567)

    Begin block 0x6567
    prev=[0x66d], succ=[0x6a1]
    =================================
    0x6568: v6568(0x89a) = CONST 
    0x656b: v656b_0 = CALLPRIVATE v6568(0x89a), v6a0_0, v698, v670(0x6a1)

    Begin block 0x6a1
    prev=[0x6567], succ=[]
    =================================
    0x6a5: RETURNPRIVATE v66darg0, v656b_0

}

function 0x7ab(v7abarg0, v7abarg1) private {
    Begin block 0x7ab
    prev=[], succ=[0x658b]
    =================================
    0x7ac: v7ac(0x0) = CONST 
    0x7ae: v7ae(0x658b) = CONST 
    0x7b2: v7b2 = ADDRESS 
    0x7b3: v7b3(0x1) = CONST 
    0x7b5: v7b5(0xa0) = CONST 
    0x7b7: v7b7(0x2) = CONST 
    0x7b9: v7b9(0x10000000000000000000000000000000000000000) = EXP v7b7(0x2), v7b5(0xa0)
    0x7ba: v7ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b9(0x10000000000000000000000000000000000000000), v7b3(0x1)
    0x7bb: v7bb = AND v7ba(0xffffffffffffffffffffffffffffffffffffffff), v7b2
    0x7bc: v7bc = BALANCE v7bb
    0x7bd: v7bd(0x3b9) = CONST 
    0x7c0: v7c0_0 = CALLPRIVATE v7bd(0x3b9), v7bc, v7abarg0, v7ae(0x658b)

    Begin block 0x658b
    prev=[0x7ab], succ=[]
    =================================
    0x6590: RETURNPRIVATE v7abarg1, v7c0_0

}

function 0x7c1(v7c1arg0, v7c1arg1) private {
    Begin block 0x7c1
    prev=[], succ=[0x65b0]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c4: v7c4(0x65b0) = CONST 
    0x7c8: v7c8(0x8) = CONST 
    0x7ca: v7ca = SLOAD v7c8(0x8)
    0x7cb: v7cb = ADDRESS 
    0x7cc: v7cc(0x1) = CONST 
    0x7ce: v7ce(0xa0) = CONST 
    0x7d0: v7d0(0x2) = CONST 
    0x7d2: v7d2(0x10000000000000000000000000000000000000000) = EXP v7d0(0x2), v7ce(0xa0)
    0x7d3: v7d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d2(0x10000000000000000000000000000000000000000), v7cc(0x1)
    0x7d4: v7d4 = AND v7d3(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x7d5: v7d5 = BALANCE v7d4
    0x7d6: v7d6(0x36c) = CONST 
    0x7d9: v7d9_0 = CALLPRIVATE v7d6(0x36c), v7d5, v7ca, v7c1arg0, v7c4(0x65b0)

    Begin block 0x65b0
    prev=[0x7c1], succ=[]
    =================================
    0x65b5: RETURNPRIVATE v7c1arg1, v7d9_0

}

function 0x811(v811arg0, v811arg1) private {
    Begin block 0x811
    prev=[], succ=[0x83c]
    =================================
    0x812: v812(0x0) = CONST 
    0x815: v815 = SLOAD v812(0x0)
    0x816: v816(0x1) = CONST 
    0x818: v818(0xa0) = CONST 
    0x81a: v81a(0x2) = CONST 
    0x81c: v81c(0x10000000000000000000000000000000000000000) = EXP v81a(0x2), v818(0xa0)
    0x81d: v81d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v81c(0x10000000000000000000000000000000000000000), v816(0x1)
    0x81f: v81f = AND v811arg0, v81d(0xffffffffffffffffffffffffffffffffffffffff)
    0x821: MSTORE v812(0x0), v81f
    0x822: v822(0x6) = CONST 
    0x824: v824(0x20) = CONST 
    0x826: MSTORE v824(0x20), v822(0x6)
    0x827: v827(0x40) = CONST 
    0x82a: v82a = SHA3 v812(0x0), v827(0x40)
    0x82b: v82b = SLOAD v82a
    0x82e: v82e(0x841) = CONST 
    0x832: v832(0x83c) = CONST 
    0x836: v836 = TIMESTAMP 
    0x838: v838(0x8c0) = CONST 
    0x83b: v83b_0 = CALLPRIVATE v838(0x8c0), v82b, v836, v832(0x83c)

    Begin block 0x83c
    prev=[0x811], succ=[0x841]
    =================================
    0x83d: v83d(0x8d2) = CONST 
    0x840: v840_0 = CALLPRIVATE v83d(0x8d2), v83b_0, v815, v82e(0x841)

    Begin block 0x841
    prev=[0x83c], succ=[0x65d5]
    =================================
    0x842: v842(0x1) = CONST 
    0x844: v844(0xa0) = CONST 
    0x846: v846(0x2) = CONST 
    0x848: v848(0x10000000000000000000000000000000000000000) = EXP v846(0x2), v844(0xa0)
    0x849: v849(0xffffffffffffffffffffffffffffffffffffffff) = SUB v848(0x10000000000000000000000000000000000000000), v842(0x1)
    0x84b: v84b = AND v811arg0, v849(0xffffffffffffffffffffffffffffffffffffffff)
    0x84c: v84c(0x0) = CONST 
    0x850: MSTORE v84c(0x0), v84b
    0x851: v851(0x4) = CONST 
    0x853: v853(0x20) = CONST 
    0x855: MSTORE v853(0x20), v851(0x4)
    0x856: v856(0x40) = CONST 
    0x859: v859 = SHA3 v84c(0x0), v856(0x40)
    0x85a: v85a = SLOAD v859
    0x85e: v85e(0x65d5) = CONST 
    0x2642: v2642(0x864) = CONST 
    0x2662: v2662_0 = CALLPRIVATE v2642(0x864), v85a, v840_0, v85e(0x65d5)

    Begin block 0x65d5
    prev=[0x841], succ=[]
    =================================
    0x65db: RETURNPRIVATE v811arg1, v2662_0

}

function 0x864(v864arg0, v864arg1, v864arg2) private {
    Begin block 0x864
    prev=[], succ=[0x86f, 0x877]
    =================================
    0x865: v865(0x0) = CONST 
    0x869: v869 = ISZERO v864arg1
    0x86a: v86a = ISZERO v869
    0x86b: v86b(0x877) = CONST 
    0x86e: JUMPI v86b(0x877), v86a

    Begin block 0x86f
    prev=[0x864], succ=[0x65fb]
    =================================
    0x86f: v86f(0x0) = CONST 
    0x873: v873(0x65fb) = CONST 
    0x876: JUMP v873(0x65fb)

    Begin block 0x65fb
    prev=[0x86f], succ=[]
    =================================
    0x6601: RETURNPRIVATE v864arg2, v86f(0x0)

    Begin block 0x877
    prev=[0x864], succ=[0x886, 0x887]
    =================================
    0x87b: v87b = MUL v864arg0, v864arg1
    0x880: v880 = ISZERO v864arg1
    0x881: v881 = ISZERO v880
    0x882: v882(0x887) = CONST 
    0x885: JUMPI v882(0x887), v881

    Begin block 0x886
    prev=[0x877], succ=[]
    =================================
    0x886: THROW 

    Begin block 0x887
    prev=[0x877], succ=[0x88e, 0x6621]
    =================================
    0x888: v888 = DIV v87b, v864arg1
    0x889: v889 = EQ v888, v864arg0
    0x88a: v88a(0x6621) = CONST 
    0x88d: JUMPI v88a(0x6621), v889

    Begin block 0x88e
    prev=[0x887], succ=[]
    =================================
    0x88e: THROW 

    Begin block 0x6621
    prev=[0x887], succ=[0xb653]
    =================================
    0x8dd4: v8dd4(0xb653) = CONST 
    0x8df4: JUMP v8dd4(0xb653)

    Begin block 0xb653
    prev=[0x6621], succ=[]
    =================================
    0xb659: RETURNPRIVATE v864arg2, v87b

}

function 0x89a(v89aarg0, v89aarg1, v89aarg2) private {
    Begin block 0x89a
    prev=[], succ=[0x8a8, 0x8e14]
    =================================
    0x89b: v89b(0x0) = CONST 
    0x89f: v89f = ADD v89aarg0, v89aarg1
    0x8a2: v8a2 = LT v89f, v89aarg1
    0x8a3: v8a3 = ISZERO v8a2
    0x8a4: v8a4(0x8e14) = CONST 
    0x8a7: JUMPI v8a4(0x8e14), v8a3

    Begin block 0x8a8
    prev=[0x89a], succ=[]
    =================================
    0x8a8: THROW 

    Begin block 0x8e14
    prev=[0x89a], succ=[0xb679]
    =================================
    0xb5c7: vb5c7(0xb679) = CONST 
    0xb5e7: JUMP vb5c7(0xb679)

    Begin block 0xb679
    prev=[0x8e14], succ=[]
    =================================
    0xb67f: RETURNPRIVATE v89aarg2, v89f

}

function 0x8a9(v8a9arg0, v8a9arg1, v8a9arg2) private {
    Begin block 0x8a9
    prev=[], succ=[0x8b6, 0x8b7]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8b0: v8b0 = ISZERO v8a9arg0
    0x8b1: v8b1 = ISZERO v8b0
    0x8b2: v8b2(0x8b7) = CONST 
    0x8b5: JUMPI v8b2(0x8b7), v8b1

    Begin block 0x8b6
    prev=[0x8a9], succ=[]
    =================================
    0x8b6: THROW 

    Begin block 0x8b7
    prev=[0x8a9], succ=[]
    =================================
    0x8b8: v8b8 = DIV v8a9arg1, v8a9arg0
    0x8bf: RETURNPRIVATE v8a9arg2, v8b8

}

function 0x8c0(v8c0arg0, v8c0arg1, v8c0arg2) private {
    Begin block 0x8c0
    prev=[], succ=[0x8cb, 0x8cc]
    =================================
    0x8c1: v8c1(0x0) = CONST 
    0x8c5: v8c5 = GT v8c0arg0, v8c0arg1
    0x8c6: v8c6 = ISZERO v8c5
    0x8c7: v8c7(0x8cc) = CONST 
    0x8ca: JUMPI v8c7(0x8cc), v8c6

    Begin block 0x8cb
    prev=[0x8c0], succ=[]
    =================================
    0x8cb: THROW 

    Begin block 0x8cc
    prev=[0x8c0], succ=[]
    =================================
    0x8cf: v8cf = SUB v8c0arg1, v8c0arg0
    0x8d1: RETURNPRIVATE v8c0arg2, v8cf

}

function 0x8d2(v8d2arg0, v8d2arg1, v8d2arg2) private {
    Begin block 0x8d2
    prev=[], succ=[0x8dc, 0x8e1]
    =================================
    0x8d3: v8d3(0x0) = CONST 
    0x8d7: v8d7 = LT v8d2arg1, v8d2arg0
    0x8d8: v8d8(0x8e1) = CONST 
    0x8db: JUMPI v8d8(0x8e1), v8d7

    Begin block 0x8dc
    prev=[0x8d2], succ=[0xb607]
    =================================
    0x8dd: v8dd(0xb607) = CONST 
    0x8e0: JUMP v8dd(0xb607)

    Begin block 0xb607
    prev=[0x8dc], succ=[]
    =================================
    0xb60d: RETURNPRIVATE v8d2arg2, v8d2arg0

    Begin block 0x8e1
    prev=[0x8d2], succ=[]
    =================================
    0x8e7: RETURNPRIVATE v8d2arg2, v8d2arg1

}

