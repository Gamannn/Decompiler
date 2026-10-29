// ---- Gigahorse recovered facts ----
// Contract: b04_contract_150
// Public functions (24):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   STARTING_SHRIMP()  [0xfb05594f]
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
//   getFreeShrimp()  [0x23b3c771]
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
// Storage (11 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x4, bytes 1-20, width 20 bytes (address-sized)   [stor0x4_1_20]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
// Access-guarded functions (2):
//   getFreeShrimp() guarded by 0x5
//   hatchEggs(address) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2125a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1225a: v1225a(0x2125a) = CONST 
    0x1227a: JUMPI v1225a(0x2125a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x21c5a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa0f8168) = CONST 
    0x3b: v3b = EQ v34, v35(0xa0f8168)
    0x12c5a: v12c5a(0x21c5a) = CONST 
    0x12c7a: JUMPI v12c5a(0x21c5a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2265a]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0x1365a: v1365a(0x2265a) = CONST 
    0x1367a: JUMPI v1365a(0x2265a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x2305a]
    =================================
    0x4c: v4c(0x158ef93e) = CONST 
    0x51: v51 = EQ v4c(0x158ef93e), v34
    0x1405a: v1405a(0x2305a) = CONST 
    0x1407a: JUMPI v1405a(0x2305a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x23a5a]
    =================================
    0x57: v57(0x229824c4) = CONST 
    0x5c: v5c = EQ v57(0x229824c4), v34
    0x14a5a: v14a5a(0x23a5a) = CONST 
    0x14a7a: JUMPI v14a5a(0x23a5a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x2445a]
    =================================
    0x62: v62(0x23b3c771) = CONST 
    0x67: v67 = EQ v62(0x23b3c771), v34
    0x1545a: v1545a(0x2445a) = CONST 
    0x1547a: JUMPI v1545a(0x2445a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x24e5a]
    =================================
    0x6d: v6d(0x26fd8422) = CONST 
    0x72: v72 = EQ v6d(0x26fd8422), v34
    0x15e5a: v15e5a(0x24e5a) = CONST 
    0x15e7a: JUMPI v15e5a(0x24e5a), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2585a]
    =================================
    0x78: v78(0x2e9392bb) = CONST 
    0x7d: v7d = EQ v78(0x2e9392bb), v34
    0x1685a: v1685a(0x2585a) = CONST 
    0x1687a: JUMPI v1685a(0x2585a), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x2625a]
    =================================
    0x83: v83(0x3955f0fe) = CONST 
    0x88: v88 = EQ v83(0x3955f0fe), v34
    0x1725a: v1725a(0x2625a) = CONST 
    0x1727a: JUMPI v1725a(0x2625a), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x26c5a]
    =================================
    0x8e: v8e(0x3b653755) = CONST 
    0x93: v93 = EQ v8e(0x3b653755), v34
    0x17c5a: v17c5a(0x26c5a) = CONST 
    0x17c7a: JUMPI v17c5a(0x26c5a), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2765a]
    =================================
    0x99: v99(0x3bc0461a) = CONST 
    0x9e: v9e = EQ v99(0x3bc0461a), v34
    0x1865a: v1865a(0x2765a) = CONST 
    0x1867a: JUMPI v1865a(0x2765a), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2805a]
    =================================
    0xa4: va4(0x3ec862a8) = CONST 
    0xa9: va9 = EQ va4(0x3ec862a8), v34
    0x1905a: v1905a(0x2805a) = CONST 
    0x1907a: JUMPI v1905a(0x2805a), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x28a5a]
    =================================
    0xaf: vaf(0x43ce7422) = CONST 
    0xb4: vb4 = EQ vaf(0x43ce7422), v34
    0x19a5a: v19a5a(0x28a5a) = CONST 
    0x19a7a: JUMPI v19a5a(0x28a5a), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2945a]
    =================================
    0xba: vba(0x467ece79) = CONST 
    0xbf: vbf = EQ vba(0x467ece79), v34
    0x1a45a: v1a45a(0x2945a) = CONST 
    0x1a47a: JUMPI v1a45a(0x2945a), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x29e5a]
    =================================
    0xc5: vc5(0x4f74acfe) = CONST 
    0xca: vca = EQ vc5(0x4f74acfe), v34
    0x1ae5a: v1ae5a(0x29e5a) = CONST 
    0x1ae7a: JUMPI v1ae5a(0x29e5a), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2a85a]
    =================================
    0xd0: vd0(0x72670361) = CONST 
    0xd5: vd5 = EQ vd0(0x72670361), v34
    0x1b85a: v1b85a(0x2a85a) = CONST 
    0x1b87a: JUMPI v1b85a(0x2a85a), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2b25a]
    =================================
    0xdb: vdb(0x732e77d0) = CONST 
    0xe0: ve0 = EQ vdb(0x732e77d0), v34
    0x1c25a: v1c25a(0x2b25a) = CONST 
    0x1c27a: JUMPI v1c25a(0x2b25a), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2bc5a]
    =================================
    0xe6: ve6(0x7e2cb974) = CONST 
    0xeb: veb = EQ ve6(0x7e2cb974), v34
    0x1cc5a: v1cc5a(0x2bc5a) = CONST 
    0x1cc7a: JUMPI v1cc5a(0x2bc5a), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2c65a]
    =================================
    0xf1: vf1(0x7e56fde5) = CONST 
    0xf6: vf6 = EQ vf1(0x7e56fde5), v34
    0x1d65a: v1d65a(0x2c65a) = CONST 
    0x1d67a: JUMPI v1d65a(0x2c65a), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x2d05a]
    =================================
    0xfc: vfc(0x8e316327) = CONST 
    0x101: v101 = EQ vfc(0x8e316327), v34
    0x1e05a: v1e05a(0x2d05a) = CONST 
    0x1e07a: JUMPI v1e05a(0x2d05a), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x2da5a]
    =================================
    0x107: v107(0x9ca423b3) = CONST 
    0x10c: v10c = EQ v107(0x9ca423b3), v34
    0x1ea5a: v1ea5a(0x2da5a) = CONST 
    0x1ea7a: JUMPI v1ea5a(0x2da5a), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x2e45a]
    =================================
    0x112: v112(0xc2127e03) = CONST 
    0x117: v117 = EQ v112(0xc2127e03), v34
    0x1f45a: v1f45a(0x2e45a) = CONST 
    0x1f47a: JUMPI v1f45a(0x2e45a), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x2ee5a]
    =================================
    0x11d: v11d(0xd7c8843b) = CONST 
    0x122: v122 = EQ v11d(0xd7c8843b), v34
    0x1fe5a: v1fe5a(0x2ee5a) = CONST 
    0x1fe7a: JUMPI v1fe5a(0x2ee5a), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x2125a, 0x2f85a]
    =================================
    0x128: v128(0xfb05594f) = CONST 
    0x12d: v12d = EQ v128(0xfb05594f), v34
    0x2085a: v2085a(0x2f85a) = CONST 
    0x2087a: JUMPI v2085a(0x2f85a), v12d

    Begin block 0x2125a
    prev=[0x0, 0x127], succ=[]
    =================================
    0x2127a: v2127a(0x132) = CONST 
    0x2129a: CALLPRIVATE v2127a(0x132)

    Begin block 0x2f85a
    prev=[0x127], succ=[]
    =================================
    0x2f87a: v2f87a(0x392) = CONST 
    0x2f89a: CALLPRIVATE v2f87a(0x392)

    Begin block 0x2ee5a
    prev=[0x11c], succ=[]
    =================================
    0x2ee7a: v2ee7a(0x371) = CONST 
    0x2ee9a: CALLPRIVATE v2ee7a(0x371)

    Begin block 0x2e45a
    prev=[0x111], succ=[]
    =================================
    0x2e47a: v2e47a(0x35c) = CONST 
    0x2e49a: CALLPRIVATE v2e47a(0x35c)

    Begin block 0x2da5a
    prev=[0x106], succ=[]
    =================================
    0x2da7a: v2da7a(0x33b) = CONST 
    0x2da9a: CALLPRIVATE v2da7a(0x33b)

    Begin block 0x2d05a
    prev=[0xfb], succ=[]
    =================================
    0x2d07a: v2d07a(0x323) = CONST 
    0x2d09a: CALLPRIVATE v2d07a(0x323)

    Begin block 0x2c65a
    prev=[0xf0], succ=[]
    =================================
    0x2c67a: v2c67a(0x30b) = CONST 
    0x2c69a: CALLPRIVATE v2c67a(0x30b)

    Begin block 0x2bc5a
    prev=[0xe5], succ=[]
    =================================
    0x2bc7a: v2bc7a(0x2ea) = CONST 
    0x2bc9a: CALLPRIVATE v2bc7a(0x2ea)

    Begin block 0x2b25a
    prev=[0xda], succ=[]
    =================================
    0x2b27a: v2b27a(0x2d5) = CONST 
    0x2b29a: CALLPRIVATE v2b27a(0x2d5)

    Begin block 0x2a85a
    prev=[0xcf], succ=[]
    =================================
    0x2a87a: v2a87a(0x2b4) = CONST 
    0x2a89a: CALLPRIVATE v2a87a(0x2b4)

    Begin block 0x29e5a
    prev=[0xc4], succ=[]
    =================================
    0x29e7a: v29e7a(0x2ac) = CONST 
    0x29e9a: CALLPRIVATE v29e7a(0x2ac)

    Begin block 0x2945a
    prev=[0xb9], succ=[]
    =================================
    0x2947a: v2947a(0x28b) = CONST 
    0x2949a: CALLPRIVATE v2947a(0x28b)

    Begin block 0x28a5a
    prev=[0xae], succ=[]
    =================================
    0x28a7a: v28a7a(0x276) = CONST 
    0x28a9a: CALLPRIVATE v28a7a(0x276)

    Begin block 0x2805a
    prev=[0xa3], succ=[]
    =================================
    0x2807a: v2807a(0x255) = CONST 
    0x2809a: CALLPRIVATE v2807a(0x255)

    Begin block 0x2765a
    prev=[0x98], succ=[]
    =================================
    0x2767a: v2767a(0x23d) = CONST 
    0x2769a: CALLPRIVATE v2767a(0x23d)

    Begin block 0x26c5a
    prev=[0x8d], succ=[]
    =================================
    0x26c7a: v26c7a(0x232) = CONST 
    0x26c9a: CALLPRIVATE v26c7a(0x232)

    Begin block 0x2625a
    prev=[0x82], succ=[]
    =================================
    0x2627a: v2627a(0x21d) = CONST 
    0x2629a: CALLPRIVATE v2627a(0x21d)

    Begin block 0x2585a
    prev=[0x77], succ=[]
    =================================
    0x2587a: v2587a(0x208) = CONST 
    0x2589a: CALLPRIVATE v2587a(0x208)

    Begin block 0x24e5a
    prev=[0x6c], succ=[]
    =================================
    0x24e7a: v24e7a(0x1ed) = CONST 
    0x24e9a: CALLPRIVATE v24e7a(0x1ed)

    Begin block 0x2445a
    prev=[0x61], succ=[]
    =================================
    0x2447a: v2447a(0x1d6) = CONST 
    0x2449a: CALLPRIVATE v2447a(0x1d6)

    Begin block 0x23a5a
    prev=[0x56], succ=[]
    =================================
    0x23a7a: v23a7a(0x1b8) = CONST 
    0x23a9a: CALLPRIVATE v23a7a(0x1b8)

    Begin block 0x2305a
    prev=[0x4b], succ=[]
    =================================
    0x2307a: v2307a(0x18f) = CONST 
    0x2309a: CALLPRIVATE v2307a(0x18f)

    Begin block 0x2265a
    prev=[0x40], succ=[]
    =================================
    0x2267a: v2267a(0x168) = CONST 
    0x2269a: CALLPRIVATE v2267a(0x168)

    Begin block 0x21c5a
    prev=[0xd], succ=[]
    =================================
    0x21c7a: v21c7a(0x137) = CONST 
    0x21c9a: CALLPRIVATE v21c7a(0x137)

}

function fallback()() public {
    Begin block 0x132
    prev=[], succ=[]
    =================================
    0x133: v133(0x0) = CONST 
    0x136: REVERT v133(0x0), v133(0x0)

}

function ceoAddress()() public {
    Begin block 0x137
    prev=[], succ=[0x13f, 0x143]
    =================================
    0x138: v138 = CALLVALUE 
    0x13a: v13a = ISZERO v138
    0x13b: v13b(0x143) = CONST 
    0x13e: JUMPI v13b(0x143), v13a

    Begin block 0x13f
    prev=[0x137], succ=[]
    =================================
    0x13f: v13f(0x0) = CONST 
    0x142: REVERT v13f(0x0), v13f(0x0)

    Begin block 0x143
    prev=[0x137], succ=[0x3a7]
    =================================
    0x145: v145(0x4e8c) = CONST 
    0x148: v148(0x3a7) = CONST 
    0x14b: JUMP v148(0x3a7)

    Begin block 0x3a7
    prev=[0x143], succ=[0x4e8c]
    =================================
    0x3a8: v3a8(0x4) = CONST 
    0x3aa: v3aa = SLOAD v3a8(0x4)
    0x3ab: v3ab(0x100) = CONST 
    0x3af: v3af = DIV v3aa, v3ab(0x100)
    0x3b0: v3b0(0x1) = CONST 
    0x3b2: v3b2(0xa0) = CONST 
    0x3b4: v3b4(0x2) = CONST 
    0x3b6: v3b6(0x10000000000000000000000000000000000000000) = EXP v3b4(0x2), v3b2(0xa0)
    0x3b7: v3b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b6(0x10000000000000000000000000000000000000000), v3b0(0x1)
    0x3b8: v3b8 = AND v3b7(0xffffffffffffffffffffffffffffffffffffffff), v3af
    0x3ba: JUMP v145(0x4e8c)

    Begin block 0x4e8c
    prev=[0x3a7], succ=[]
    =================================
    0x4e8d: v4e8d(0x40) = CONST 
    0x4e90: v4e90 = MLOAD v4e8d(0x40)
    0x4e91: v4e91(0x1) = CONST 
    0x4e93: v4e93(0xa0) = CONST 
    0x4e95: v4e95(0x2) = CONST 
    0x4e97: v4e97(0x10000000000000000000000000000000000000000) = EXP v4e95(0x2), v4e93(0xa0)
    0x4e98: v4e98(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e97(0x10000000000000000000000000000000000000000), v4e91(0x1)
    0x4e9b: v4e9b = AND v3b8, v4e98(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e9d: MSTORE v4e90, v4e9b
    0x4e9e: v4e9e = MLOAD v4e8d(0x40)
    0x4ea2: v4ea2 = SUB v4e90, v4e9e
    0x4ea3: v4ea3(0x20) = CONST 
    0x4ea5: v4ea5 = ADD v4ea3(0x20), v4ea2
    0x4ea7: RETURN v4e9e, v4ea5

}

function getBalance()() public {
    Begin block 0x168
    prev=[], succ=[0x170, 0x174]
    =================================
    0x169: v169 = CALLVALUE 
    0x16b: v16b = ISZERO v169
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x168], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x168], succ=[0x3bb]
    =================================
    0x176: v176(0x4ec7) = CONST 
    0x179: v179(0x3bb) = CONST 
    0x17c: JUMP v179(0x3bb)

    Begin block 0x3bb
    prev=[0x174], succ=[0x4ec7]
    =================================
    0x3bc: v3bc = ADDRESS 
    0x3bd: v3bd = BALANCE v3bc
    0x3bf: JUMP v176(0x4ec7)

    Begin block 0x4ec7
    prev=[0x3bb], succ=[]
    =================================
    0x4ec8: v4ec8(0x40) = CONST 
    0x4ecb: v4ecb = MLOAD v4ec8(0x40)
    0x4ece: MSTORE v4ecb, v3bd
    0x4ecf: v4ecf = MLOAD v4ec8(0x40)
    0x4ed3: v4ed3 = SUB v4ecb, v4ecf
    0x4ed4: v4ed4(0x20) = CONST 
    0x4ed6: v4ed6 = ADD v4ed4(0x20), v4ed3
    0x4ed8: RETURN v4ecf, v4ed6

}

function initialized()() public {
    Begin block 0x18f
    prev=[], succ=[0x197, 0x19b]
    =================================
    0x190: v190 = CALLVALUE 
    0x192: v192 = ISZERO v190
    0x193: v193(0x19b) = CONST 
    0x196: JUMPI v193(0x19b), v192

    Begin block 0x197
    prev=[0x18f], succ=[]
    =================================
    0x197: v197(0x0) = CONST 
    0x19a: REVERT v197(0x0), v197(0x0)

    Begin block 0x19b
    prev=[0x18f], succ=[0x3c0]
    =================================
    0x19d: v19d(0x1a4) = CONST 
    0x1a0: v1a0(0x3c0) = CONST 
    0x1a3: JUMP v1a0(0x3c0)

    Begin block 0x3c0
    prev=[0x19b], succ=[0x1a4]
    =================================
    0x3c1: v3c1(0x4) = CONST 
    0x3c3: v3c3 = SLOAD v3c1(0x4)
    0x3c4: v3c4(0xff) = CONST 
    0x3c6: v3c6 = AND v3c4(0xff), v3c3
    0x3c8: JUMP v19d(0x1a4)

    Begin block 0x1a4
    prev=[0x3c0], succ=[]
    =================================
    0x1a5: v1a5(0x40) = CONST 
    0x1a8: v1a8 = MLOAD v1a5(0x40)
    0x1aa: v1aa = ISZERO v3c6
    0x1ab: v1ab = ISZERO v1aa
    0x1ad: MSTORE v1a8, v1ab
    0x1ae: v1ae = MLOAD v1a5(0x40)
    0x1b2: v1b2 = SUB v1a8, v1ae
    0x1b3: v1b3(0x20) = CONST 
    0x1b5: v1b5 = ADD v1b3(0x20), v1b2
    0x1b7: RETURN v1ae, v1b5

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x1b8
    prev=[], succ=[0x1c0, 0x1c4]
    =================================
    0x1b9: v1b9 = CALLVALUE 
    0x1bb: v1bb = ISZERO v1b9
    0x1bc: v1bc(0x1c4) = CONST 
    0x1bf: JUMPI v1bc(0x1c4), v1bb

    Begin block 0x1c0
    prev=[0x1b8], succ=[]
    =================================
    0x1c0: v1c0(0x0) = CONST 
    0x1c3: REVERT v1c0(0x0), v1c0(0x0)

    Begin block 0x1c4
    prev=[0x1b8], succ=[0x4ef8]
    =================================
    0x1c6: v1c6(0x4ef8) = CONST 
    0x1c9: v1c9(0x4) = CONST 
    0x1cb: v1cb = CALLDATALOAD v1c9(0x4)
    0x1cc: v1cc(0x24) = CONST 
    0x1ce: v1ce = CALLDATALOAD v1cc(0x24)
    0x1cf: v1cf(0x44) = CONST 
    0x1d1: v1d1 = CALLDATALOAD v1cf(0x44)
    0x1d2: v1d2(0x3c9) = CONST 
    0x1d5: v1d5_0 = CALLPRIVATE v1d2(0x3c9), v1d1, v1ce, v1cb, v1c6(0x4ef8)

    Begin block 0x4ef8
    prev=[0x1c4], succ=[]
    =================================
    0x4ef9: v4ef9(0x40) = CONST 
    0x4efc: v4efc = MLOAD v4ef9(0x40)
    0x4eff: MSTORE v4efc, v1d5_0
    0x4f00: v4f00 = MLOAD v4ef9(0x40)
    0x4f04: v4f04 = SUB v4efc, v4f00
    0x4f05: v4f05(0x20) = CONST 
    0x4f07: v4f07 = ADD v4f05(0x20), v4f04
    0x4f09: RETURN v4f00, v4f07

}

function getFreeShrimp()() public {
    Begin block 0x1d6
    prev=[], succ=[0x1de, 0x1e2]
    =================================
    0x1d7: v1d7 = CALLVALUE 
    0x1d9: v1d9 = ISZERO v1d7
    0x1da: v1da(0x1e2) = CONST 
    0x1dd: JUMPI v1da(0x1e2), v1d9

    Begin block 0x1de
    prev=[0x1d6], succ=[]
    =================================
    0x1de: v1de(0x0) = CONST 
    0x1e1: REVERT v1de(0x0), v1de(0x0)

    Begin block 0x1e2
    prev=[0x1d6], succ=[0x416]
    =================================
    0x1e4: v1e4(0x4f29) = CONST 
    0x1e7: v1e7(0x416) = CONST 
    0x1ea: JUMP v1e7(0x416)

    Begin block 0x416
    prev=[0x1e2], succ=[0x423, 0x427]
    =================================
    0x417: v417(0x4) = CONST 
    0x419: v419 = SLOAD v417(0x4)
    0x41a: v41a(0xff) = CONST 
    0x41c: v41c = AND v41a(0xff), v419
    0x41d: v41d = ISZERO v41c
    0x41e: v41e = ISZERO v41d
    0x41f: v41f(0x427) = CONST 
    0x422: JUMPI v41f(0x427), v41e

    Begin block 0x423
    prev=[0x416], succ=[]
    =================================
    0x423: v423(0x0) = CONST 
    0x426: REVERT v423(0x0), v423(0x0)

    Begin block 0x427
    prev=[0x416], succ=[0x43d, 0x441]
    =================================
    0x428: v428 = CALLER 
    0x429: v429(0x0) = CONST 
    0x42d: MSTORE v429(0x0), v428
    0x42e: v42e(0x5) = CONST 
    0x430: v430(0x20) = CONST 
    0x432: MSTORE v430(0x20), v42e(0x5)
    0x433: v433(0x40) = CONST 
    0x436: v436 = SHA3 v429(0x0), v433(0x40)
    0x437: v437 = SLOAD v436
    0x438: v438 = ISZERO v437
    0x439: v439(0x441) = CONST 
    0x43c: JUMPI v439(0x441), v438

    Begin block 0x43d
    prev=[0x427], succ=[]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: REVERT v43d(0x0), v43d(0x0)

    Begin block 0x441
    prev=[0x427], succ=[0x4f29]
    =================================
    0x442: v442 = CALLER 
    0x443: v443(0x0) = CONST 
    0x447: MSTORE v443(0x0), v442
    0x448: v448(0x7) = CONST 
    0x44a: v44a(0x20) = CONST 
    0x44e: MSTORE v44a(0x20), v448(0x7)
    0x44f: v44f(0x40) = CONST 
    0x453: v453 = SHA3 v443(0x0), v44f(0x40)
    0x454: v454 = TIMESTAMP 
    0x456: SSTORE v453, v454
    0x457: v457(0x1) = CONST 
    0x459: v459 = SLOAD v457(0x1)
    0x45a: v45a(0x5) = CONST 
    0x45e: MSTORE v44a(0x20), v45a(0x5)
    0x461: v461 = SHA3 v443(0x0), v44f(0x40)
    0x462: SSTORE v461, v459
    0x463: JUMP v1e4(0x4f29)

    Begin block 0x4f29
    prev=[0x441], succ=[]
    =================================
    0x4f2a: STOP 

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x1ed
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee: v1ee = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ee
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ed], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ed], succ=[0x4f4a]
    =================================
    0x1fb: v1fb(0x4f4a) = CONST 
    0x1fe: v1fe(0x4) = CONST 
    0x200: v200 = CALLDATALOAD v1fe(0x4)
    0x201: v201(0x24) = CONST 
    0x203: v203 = CALLDATALOAD v201(0x24)
    0x204: v204(0x464) = CONST 
    0x207: v207_0 = CALLPRIVATE v204(0x464), v203, v200, v1fb(0x4f4a)

    Begin block 0x4f4a
    prev=[0x1f9], succ=[]
    =================================
    0x4f4b: v4f4b(0x40) = CONST 
    0x4f4e: v4f4e = MLOAD v4f4b(0x40)
    0x4f51: MSTORE v4f4e, v207_0
    0x4f52: v4f52 = MLOAD v4f4b(0x40)
    0x4f56: v4f56 = SUB v4f4e, v4f52
    0x4f57: v4f57(0x20) = CONST 
    0x4f59: v4f59 = ADD v4f57(0x20), v4f56
    0x4f5b: RETURN v4f52, v4f59

}

function marketEggs()() public {
    Begin block 0x208
    prev=[], succ=[0x210, 0x214]
    =================================
    0x209: v209 = CALLVALUE 
    0x20b: v20b = ISZERO v209
    0x20c: v20c(0x214) = CONST 
    0x20f: JUMPI v20c(0x214), v20b

    Begin block 0x210
    prev=[0x208], succ=[]
    =================================
    0x210: v210(0x0) = CONST 
    0x213: REVERT v210(0x0), v210(0x0)

    Begin block 0x214
    prev=[0x208], succ=[0x47a]
    =================================
    0x216: v216(0x4f7b) = CONST 
    0x219: v219(0x47a) = CONST 
    0x21c: JUMP v219(0x47a)

    Begin block 0x47a
    prev=[0x214], succ=[0x4f7b]
    =================================
    0x47b: v47b(0x9) = CONST 
    0x47d: v47d = SLOAD v47b(0x9)
    0x47f: JUMP v216(0x4f7b)

    Begin block 0x4f7b
    prev=[0x47a], succ=[]
    =================================
    0x4f7c: v4f7c(0x40) = CONST 
    0x4f7f: v4f7f = MLOAD v4f7c(0x40)
    0x4f82: MSTORE v4f7f, v47d
    0x4f83: v4f83 = MLOAD v4f7c(0x40)
    0x4f87: v4f87 = SUB v4f7f, v4f83
    0x4f88: v4f88(0x20) = CONST 
    0x4f8a: v4f8a = ADD v4f88(0x20), v4f87
    0x4f8c: RETURN v4f83, v4f8a

}

function sellEggs()() public {
    Begin block 0x21d
    prev=[], succ=[0x225, 0x229]
    =================================
    0x21e: v21e = CALLVALUE 
    0x220: v220 = ISZERO v21e
    0x221: v221(0x229) = CONST 
    0x224: JUMPI v221(0x229), v220

    Begin block 0x225
    prev=[0x21d], succ=[]
    =================================
    0x225: v225(0x0) = CONST 
    0x228: REVERT v225(0x0), v225(0x0)

    Begin block 0x229
    prev=[0x21d], succ=[0x4fac]
    =================================
    0x22b: v22b(0x4fac) = CONST 
    0x22e: v22e(0x480) = CONST 
    0x231: CALLPRIVATE v22e(0x480), v22b(0x4fac)

    Begin block 0x4fac
    prev=[0x229], succ=[]
    =================================
    0x4fad: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x232
    prev=[], succ=[0x592]
    =================================
    0x233: v233(0x4fcd) = CONST 
    0x236: v236(0x4) = CONST 
    0x238: v238 = CALLDATALOAD v236(0x4)
    0x239: v239(0x592) = CONST 
    0x23c: JUMP v239(0x592)

    Begin block 0x592
    prev=[0x232], succ=[0x59b, 0x59f]
    =================================
    0x593: v593(0x9) = CONST 
    0x595: v595 = SLOAD v593(0x9)
    0x596: v596 = ISZERO v595
    0x597: v597(0x59f) = CONST 
    0x59a: JUMPI v597(0x59f), v596

    Begin block 0x59b
    prev=[0x592], succ=[]
    =================================
    0x59b: v59b(0x0) = CONST 
    0x59e: REVERT v59b(0x0), v59b(0x0)

    Begin block 0x59f
    prev=[0x592], succ=[0x4fcd]
    =================================
    0x5a0: v5a0(0x4) = CONST 
    0x5a3: v5a3 = SLOAD v5a0(0x4)
    0x5a4: v5a4(0xff) = CONST 
    0x5a6: v5a6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v5a4(0xff)
    0x5a7: v5a7 = AND v5a6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v5a3
    0x5a8: v5a8(0x1) = CONST 
    0x5aa: v5aa = OR v5a8(0x1), v5a7
    0x5ac: SSTORE v5a0(0x4), v5aa
    0x5ad: v5ad(0x9) = CONST 
    0x5af: SSTORE v5ad(0x9), v238
    0x5b0: JUMP v233(0x4fcd)

    Begin block 0x4fcd
    prev=[0x59f], succ=[]
    =================================
    0x4fce: STOP 

}

function devFee(uint256)() public {
    Begin block 0x23d
    prev=[], succ=[0x245, 0x249]
    =================================
    0x23e: v23e = CALLVALUE 
    0x240: v240 = ISZERO v23e
    0x241: v241(0x249) = CONST 
    0x244: JUMPI v241(0x249), v240

    Begin block 0x245
    prev=[0x23d], succ=[]
    =================================
    0x245: v245(0x0) = CONST 
    0x248: REVERT v245(0x0), v245(0x0)

    Begin block 0x249
    prev=[0x23d], succ=[0x4fee]
    =================================
    0x24b: v24b(0x4fee) = CONST 
    0x24e: v24e(0x4) = CONST 
    0x250: v250 = CALLDATALOAD v24e(0x4)
    0x251: v251(0x5b1) = CONST 
    0x254: v254_0 = CALLPRIVATE v251(0x5b1), v250, v24b(0x4fee)

    Begin block 0x4fee
    prev=[0x249], succ=[]
    =================================
    0x4fef: v4fef(0x40) = CONST 
    0x4ff2: v4ff2 = MLOAD v4fef(0x40)
    0x4ff5: MSTORE v4ff2, v254_0
    0x4ff6: v4ff6 = MLOAD v4fef(0x40)
    0x4ffa: v4ffa = SUB v4ff2, v4ff6
    0x4ffb: v4ffb(0x20) = CONST 
    0x4ffd: v4ffd = ADD v4ffb(0x20), v4ffa
    0x4fff: RETURN v4ff6, v4ffd

}

function hatchEggs(address)() public {
    Begin block 0x255
    prev=[], succ=[0x25d, 0x261]
    =================================
    0x256: v256 = CALLVALUE 
    0x258: v258 = ISZERO v256
    0x259: v259(0x261) = CONST 
    0x25c: JUMPI v259(0x261), v258

    Begin block 0x25d
    prev=[0x255], succ=[]
    =================================
    0x25d: v25d(0x0) = CONST 
    0x260: REVERT v25d(0x0), v25d(0x0)

    Begin block 0x261
    prev=[0x255], succ=[0x5ce]
    =================================
    0x263: v263(0x501f) = CONST 
    0x266: v266(0x1) = CONST 
    0x268: v268(0xa0) = CONST 
    0x26a: v26a(0x2) = CONST 
    0x26c: v26c(0x10000000000000000000000000000000000000000) = EXP v26a(0x2), v268(0xa0)
    0x26d: v26d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v26c(0x10000000000000000000000000000000000000000), v266(0x1)
    0x26e: v26e(0x4) = CONST 
    0x270: v270 = CALLDATALOAD v26e(0x4)
    0x271: v271 = AND v270, v26d(0xffffffffffffffffffffffffffffffffffffffff)
    0x272: v272(0x5ce) = CONST 
    0x275: JUMP v272(0x5ce)

    Begin block 0x5ce
    prev=[0x261], succ=[0x5e0, 0x5e4]
    =================================
    0x5cf: v5cf(0x4) = CONST 
    0x5d1: v5d1 = SLOAD v5cf(0x4)
    0x5d2: v5d2(0x0) = CONST 
    0x5d7: v5d7(0xff) = CONST 
    0x5d9: v5d9 = AND v5d7(0xff), v5d1
    0x5da: v5da = ISZERO v5d9
    0x5db: v5db = ISZERO v5da
    0x5dc: v5dc(0x5e4) = CONST 
    0x5df: JUMPI v5dc(0x5e4), v5db

    Begin block 0x5e0
    prev=[0x5ce], succ=[]
    =================================
    0x5e0: v5e0(0x0) = CONST 
    0x5e3: REVERT v5e0(0x0), v5e0(0x0)

    Begin block 0x5e4
    prev=[0x5ce], succ=[0x605, 0x621]
    =================================
    0x5e5: v5e5 = CALLER 
    0x5e6: v5e6(0x0) = CONST 
    0x5ea: MSTORE v5e6(0x0), v5e5
    0x5eb: v5eb(0x8) = CONST 
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: MSTORE v5ed(0x20), v5eb(0x8)
    0x5f0: v5f0(0x40) = CONST 
    0x5f3: v5f3 = SHA3 v5e6(0x0), v5f0(0x40)
    0x5f4: v5f4 = SLOAD v5f3
    0x5f5: v5f5(0x1) = CONST 
    0x5f7: v5f7(0xa0) = CONST 
    0x5f9: v5f9(0x2) = CONST 
    0x5fb: v5fb(0x10000000000000000000000000000000000000000) = EXP v5f9(0x2), v5f7(0xa0)
    0x5fc: v5fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5fb(0x10000000000000000000000000000000000000000), v5f5(0x1)
    0x5fd: v5fd = AND v5fc(0xffffffffffffffffffffffffffffffffffffffff), v5f4
    0x5fe: v5fe = ISZERO v5fd
    0x600: v600 = ISZERO v5fe
    0x601: v601(0x621) = CONST 
    0x604: JUMPI v601(0x621), v600

    Begin block 0x605
    prev=[0x5e4], succ=[0x621]
    =================================
    0x606: v606 = CALLER 
    0x607: v607(0x0) = CONST 
    0x60b: MSTORE v607(0x0), v606
    0x60c: v60c(0x8) = CONST 
    0x60e: v60e(0x20) = CONST 
    0x610: MSTORE v60e(0x20), v60c(0x8)
    0x611: v611(0x40) = CONST 
    0x614: v614 = SHA3 v607(0x0), v611(0x40)
    0x615: v615 = SLOAD v614
    0x616: v616(0x1) = CONST 
    0x618: v618(0xa0) = CONST 
    0x61a: v61a(0x2) = CONST 
    0x61c: v61c(0x10000000000000000000000000000000000000000) = EXP v61a(0x2), v618(0xa0)
    0x61d: v61d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61c(0x10000000000000000000000000000000000000000), v616(0x1)
    0x61e: v61e = AND v61d(0xffffffffffffffffffffffffffffffffffffffff), v615
    0x61f: v61f = EQ v61e, v606
    0x620: v620 = ISZERO v61f
    0x1316: v1316(0x621) = CONST 
    0x1336: JUMP v1316(0x621)

    Begin block 0x621
    prev=[0x5e4, 0x605], succ=[0x627, 0x65c]
    =================================
    0x621_0x0: v621_0 = PHI v5fe, v620
    0x622: v622 = ISZERO v621_0
    0x623: v623(0x65c) = CONST 
    0x626: JUMPI v623(0x65c), v622

    Begin block 0x627
    prev=[0x621], succ=[0x65c]
    =================================
    0x627: v627 = CALLER 
    0x628: v628(0x0) = CONST 
    0x62c: MSTORE v628(0x0), v627
    0x62d: v62d(0x8) = CONST 
    0x62f: v62f(0x20) = CONST 
    0x631: MSTORE v62f(0x20), v62d(0x8)
    0x632: v632(0x40) = CONST 
    0x635: v635 = SHA3 v628(0x0), v632(0x40)
    0x637: v637 = SLOAD v635
    0x638: v638(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64d: v64d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v638(0xffffffffffffffffffffffffffffffffffffffff)
    0x64e: v64e = AND v64d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v637
    0x64f: v64f(0x1) = CONST 
    0x651: v651(0xa0) = CONST 
    0x653: v653(0x2) = CONST 
    0x655: v655(0x10000000000000000000000000000000000000000) = EXP v653(0x2), v651(0xa0)
    0x656: v656(0xffffffffffffffffffffffffffffffffffffffff) = SUB v655(0x10000000000000000000000000000000000000000), v64f(0x1)
    0x658: v658 = AND v271, v656(0xffffffffffffffffffffffffffffffffffffffff)
    0x659: v659 = OR v658, v64e
    0x65b: SSTORE v635, v659
    0x1d16: v1d16(0x65c) = CONST 
    0x1d36: JUMP v1d16(0x65c)

    Begin block 0x65c
    prev=[0x621, 0x627], succ=[0x664]
    =================================
    0x65d: v65d(0x664) = CONST 
    0x660: v660(0x722) = CONST 
    0x663: v663_0 = CALLPRIVATE v660(0x722), v65d(0x664)

    Begin block 0x664
    prev=[0x65c], succ=[0x672]
    =================================
    0x667: v667(0x672) = CONST 
    0x66b: v66b(0x0) = CONST 
    0x66d: v66d = SLOAD v66b(0x0)
    0x66e: v66e(0x92b) = CONST 
    0x671: v671_0 = CALLPRIVATE v66e(0x92b), v66d, v663_0, v667(0x672)

    Begin block 0x672
    prev=[0x664], succ=[0x68f]
    =================================
    0x673: v673 = CALLER 
    0x674: v674(0x0) = CONST 
    0x678: MSTORE v674(0x0), v673
    0x679: v679(0x5) = CONST 
    0x67b: v67b(0x20) = CONST 
    0x67d: MSTORE v67b(0x20), v679(0x5)
    0x67e: v67e(0x40) = CONST 
    0x681: v681 = SHA3 v674(0x0), v67e(0x40)
    0x682: v682 = SLOAD v681
    0x686: v686(0x68f) = CONST 
    0x68b: v68b(0x91c) = CONST 
    0x68e: v68e_0 = CALLPRIVATE v68b(0x91c), v671_0, v682, v686(0x68f)

    Begin block 0x68f
    prev=[0x672], succ=[0x5319]
    =================================
    0x690: v690 = CALLER 
    0x691: v691(0x0) = CONST 
    0x695: MSTORE v691(0x0), v690
    0x696: v696(0x5) = CONST 
    0x698: v698(0x20) = CONST 
    0x69c: MSTORE v698(0x20), v696(0x5)
    0x69d: v69d(0x40) = CONST 
    0x6a1: v6a1 = SHA3 v691(0x0), v69d(0x40)
    0x6a5: SSTORE v6a1, v68e_0
    0x6a6: v6a6(0x6) = CONST 
    0x6aa: MSTORE v698(0x20), v6a6(0x6)
    0x6ad: v6ad = SHA3 v691(0x0), v69d(0x40)
    0x6b0: SSTORE v6ad, v691(0x0)
    0x6b1: v6b1(0x7) = CONST 
    0x6b4: MSTORE v698(0x20), v6b1(0x7)
    0x6b7: v6b7 = SHA3 v691(0x0), v69d(0x40)
    0x6b8: v6b8 = TIMESTAMP 
    0x6ba: SSTORE v6b7, v6b8
    0x6bb: v6bb(0x8) = CONST 
    0x6be: MSTORE v698(0x20), v6bb(0x8)
    0x6c1: v6c1 = SHA3 v691(0x0), v69d(0x40)
    0x6c2: v6c2 = SLOAD v6c1
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0xa0) = CONST 
    0x6c7: v6c7(0x2) = CONST 
    0x6c9: v6c9(0x10000000000000000000000000000000000000000) = EXP v6c7(0x2), v6c5(0xa0)
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c9(0x10000000000000000000000000000000000000000), v6c3(0x1)
    0x6cb: v6cb = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6c2
    0x6cd: MSTORE v691(0x0), v6cb
    0x6cf: MSTORE v698(0x20), v6a6(0x6)
    0x6d2: v6d2 = SHA3 v691(0x0), v69d(0x40)
    0x6d3: v6d3 = SLOAD v6d2
    0x6d4: v6d4(0x6e2) = CONST 
    0x6d8: v6d8(0x5319) = CONST 
    0x6de: v6de(0x92b) = CONST 
    0x6e1: v6e1_0 = CALLPRIVATE v6de(0x92b), v696(0x5), v663_0, v6d8(0x5319)

    Begin block 0x5319
    prev=[0x68f], succ=[0x6e2]
    =================================
    0x531a: v531a(0x91c) = CONST 
    0x531d: v531d_0 = CALLPRIVATE v531a(0x91c), v6e1_0, v6d3, v6d4(0x6e2)

    Begin block 0x6e2
    prev=[0x5319], succ=[0x533d]
    =================================
    0x6e3: v6e3 = CALLER 
    0x6e4: v6e4(0x0) = CONST 
    0x6e8: MSTORE v6e4(0x0), v6e3
    0x6e9: v6e9(0x8) = CONST 
    0x6eb: v6eb(0x20) = CONST 
    0x6ef: MSTORE v6eb(0x20), v6e9(0x8)
    0x6f0: v6f0(0x40) = CONST 
    0x6f4: v6f4 = SHA3 v6e4(0x0), v6f0(0x40)
    0x6f5: v6f5 = SLOAD v6f4
    0x6f6: v6f6(0x1) = CONST 
    0x6f8: v6f8(0xa0) = CONST 
    0x6fa: v6fa(0x2) = CONST 
    0x6fc: v6fc(0x10000000000000000000000000000000000000000) = EXP v6fa(0x2), v6f8(0xa0)
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fc(0x10000000000000000000000000000000000000000), v6f6(0x1)
    0x6fe: v6fe = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6f5
    0x700: MSTORE v6e4(0x0), v6fe
    0x701: v701(0x6) = CONST 
    0x705: MSTORE v6eb(0x20), v701(0x6)
    0x707: v707 = SHA3 v6e4(0x0), v6f0(0x40)
    0x708: SSTORE v707, v531d_0
    0x709: v709(0x9) = CONST 
    0x70b: v70b = SLOAD v709(0x9)
    0x70c: v70c(0x71a) = CONST 
    0x710: v710(0x533d) = CONST 
    0x714: v714(0xa) = CONST 
    0x716: v716(0x92b) = CONST 
    0x719: v719_0 = CALLPRIVATE v716(0x92b), v714(0xa), v663_0, v710(0x533d)

    Begin block 0x533d
    prev=[0x6e2], succ=[0x71a]
    =================================
    0x533e: v533e(0x91c) = CONST 
    0x5341: v5341_0 = CALLPRIVATE v533e(0x91c), v719_0, v70b, v70c(0x71a)

    Begin block 0x71a
    prev=[0x533d], succ=[0x501f]
    =================================
    0x71b: v71b(0x9) = CONST 
    0x71d: SSTORE v71b(0x9), v5341_0
    0x721: JUMP v263(0x501f)

    Begin block 0x501f
    prev=[0x71a], succ=[]
    =================================
    0x5020: STOP 

}

function getMyEggs()() public {
    Begin block 0x276
    prev=[], succ=[0x27e, 0x282]
    =================================
    0x277: v277 = CALLVALUE 
    0x279: v279 = ISZERO v277
    0x27a: v27a(0x282) = CONST 
    0x27d: JUMPI v27a(0x282), v279

    Begin block 0x27e
    prev=[0x276], succ=[]
    =================================
    0x27e: v27e(0x0) = CONST 
    0x281: REVERT v27e(0x0), v27e(0x0)

    Begin block 0x282
    prev=[0x276], succ=[0x5040]
    =================================
    0x284: v284(0x5040) = CONST 
    0x287: v287(0x722) = CONST 
    0x28a: v28a_0 = CALLPRIVATE v287(0x722), v284(0x5040)

    Begin block 0x5040
    prev=[0x282], succ=[]
    =================================
    0x5041: v5041(0x40) = CONST 
    0x5044: v5044 = MLOAD v5041(0x40)
    0x5047: MSTORE v5044, v28a_0
    0x5048: v5048 = MLOAD v5041(0x40)
    0x504c: v504c = SUB v5044, v5048
    0x504d: v504d(0x20) = CONST 
    0x504f: v504f = ADD v504d(0x20), v504c
    0x5051: RETURN v5048, v504f

}

function lastHatch(address)() public {
    Begin block 0x28b
    prev=[], succ=[0x293, 0x297]
    =================================
    0x28c: v28c = CALLVALUE 
    0x28e: v28e = ISZERO v28c
    0x28f: v28f(0x297) = CONST 
    0x292: JUMPI v28f(0x297), v28e

    Begin block 0x293
    prev=[0x28b], succ=[]
    =================================
    0x293: v293(0x0) = CONST 
    0x296: REVERT v293(0x0), v293(0x0)

    Begin block 0x297
    prev=[0x28b], succ=[0x747]
    =================================
    0x299: v299(0x5071) = CONST 
    0x29c: v29c(0x1) = CONST 
    0x29e: v29e(0xa0) = CONST 
    0x2a0: v2a0(0x2) = CONST 
    0x2a2: v2a2(0x10000000000000000000000000000000000000000) = EXP v2a0(0x2), v29e(0xa0)
    0x2a3: v2a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a2(0x10000000000000000000000000000000000000000), v29c(0x1)
    0x2a4: v2a4(0x4) = CONST 
    0x2a6: v2a6 = CALLDATALOAD v2a4(0x4)
    0x2a7: v2a7 = AND v2a6, v2a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a8: v2a8(0x747) = CONST 
    0x2ab: JUMP v2a8(0x747)

    Begin block 0x747
    prev=[0x297], succ=[0x5071]
    =================================
    0x748: v748(0x7) = CONST 
    0x74a: v74a(0x20) = CONST 
    0x74c: MSTORE v74a(0x20), v748(0x7)
    0x74d: v74d(0x0) = CONST 
    0x751: MSTORE v74d(0x0), v2a7
    0x752: v752(0x40) = CONST 
    0x755: v755 = SHA3 v74d(0x0), v752(0x40)
    0x756: v756 = SLOAD v755
    0x758: JUMP v299(0x5071)

    Begin block 0x5071
    prev=[0x747], succ=[]
    =================================
    0x5072: v5072(0x40) = CONST 
    0x5075: v5075 = MLOAD v5072(0x40)
    0x5078: MSTORE v5075, v756
    0x5079: v5079 = MLOAD v5072(0x40)
    0x507d: v507d = SUB v5075, v5079
    0x507e: v507e(0x20) = CONST 
    0x5080: v5080 = ADD v507e(0x20), v507d
    0x5082: RETURN v5079, v5080

}

function buyEggs()() public {
    Begin block 0x2ac
    prev=[], succ=[0x759]
    =================================
    0x2ad: v2ad(0x50a2) = CONST 
    0x2b0: v2b0(0x759) = CONST 
    0x2b3: JUMP v2b0(0x759)

    Begin block 0x759
    prev=[0x2ac], succ=[0x769, 0x76d]
    =================================
    0x75a: v75a(0x4) = CONST 
    0x75c: v75c = SLOAD v75a(0x4)
    0x75d: v75d(0x0) = CONST 
    0x760: v760(0xff) = CONST 
    0x762: v762 = AND v760(0xff), v75c
    0x763: v763 = ISZERO v762
    0x764: v764 = ISZERO v763
    0x765: v765(0x76d) = CONST 
    0x768: JUMPI v765(0x76d), v764

    Begin block 0x769
    prev=[0x759], succ=[]
    =================================
    0x769: v769(0x0) = CONST 
    0x76c: REVERT v769(0x0), v769(0x0)

    Begin block 0x76d
    prev=[0x759], succ=[0x77c]
    =================================
    0x76e: v76e(0x781) = CONST 
    0x771: v771 = CALLVALUE 
    0x772: v772(0x77c) = CONST 
    0x775: v775 = ADDRESS 
    0x776: v776 = BALANCE v775
    0x778: v778(0x942) = CONST 
    0x77b: v77b_0 = CALLPRIVATE v778(0x942), v771, v776, v772(0x77c)

    Begin block 0x77c
    prev=[0x76d], succ=[0x781]
    =================================
    0x77d: v77d(0x464) = CONST 
    0x780: v780_0 = CALLPRIVATE v77d(0x464), v77b_0, v771, v76e(0x781)

    Begin block 0x781
    prev=[0x77c], succ=[0x790]
    =================================
    0x784: v784(0x795) = CONST 
    0x788: v788(0x790) = CONST 
    0x78c: v78c(0x5b1) = CONST 
    0x78f: v78f_0 = CALLPRIVATE v78c(0x5b1), v780_0, v788(0x790)

    Begin block 0x790
    prev=[0x781], succ=[0x795]
    =================================
    0x791: v791(0x942) = CONST 
    0x794: v794_0 = CALLPRIVATE v791(0x942), v78f_0, v780_0, v784(0x795)

    Begin block 0x795
    prev=[0x790], succ=[0x7b5]
    =================================
    0x796: v796(0x4) = CONST 
    0x798: v798 = SLOAD v796(0x4)
    0x79c: v79c(0x100) = CONST 
    0x7a0: v7a0 = DIV v798, v79c(0x100)
    0x7a1: v7a1(0x1) = CONST 
    0x7a3: v7a3(0xa0) = CONST 
    0x7a5: v7a5(0x2) = CONST 
    0x7a7: v7a7(0x10000000000000000000000000000000000000000) = EXP v7a5(0x2), v7a3(0xa0)
    0x7a8: v7a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a7(0x10000000000000000000000000000000000000000), v7a1(0x1)
    0x7a9: v7a9 = AND v7a8(0xffffffffffffffffffffffffffffffffffffffff), v7a0
    0x7aa: v7aa(0x8fc) = CONST 
    0x7ad: v7ad(0x7b5) = CONST 
    0x7b0: v7b0 = CALLVALUE 
    0x7b1: v7b1(0x5b1) = CONST 
    0x7b4: v7b4_0 = CALLPRIVATE v7b1(0x5b1), v7b0, v7ad(0x7b5)

    Begin block 0x7b5
    prev=[0x795], succ=[0x7d4, 0x7dd]
    =================================
    0x7b6: v7b6(0x40) = CONST 
    0x7b8: v7b8 = MLOAD v7b6(0x40)
    0x7ba: v7ba = ISZERO v7b4_0
    0x7bd: v7bd = MUL v7aa(0x8fc), v7ba
    0x7bf: v7bf(0x0) = CONST 
    0x7c7: v7c7 = CALL v7bd, v7a9, v7b4_0, v7b8, v7bf(0x0), v7b8, v7bf(0x0)
    0x7cd: v7cd = ISZERO v7c7
    0x7cf: v7cf = ISZERO v7cd
    0x7d0: v7d0(0x7dd) = CONST 
    0x7d3: JUMPI v7d0(0x7dd), v7cf

    Begin block 0x7d4
    prev=[0x7b5], succ=[]
    =================================
    0x7d4: v7d4 = RETURNDATASIZE 
    0x7d5: v7d5(0x0) = CONST 
    0x7d8: RETURNDATACOPY v7d5(0x0), v7d5(0x0), v7d4
    0x7d9: v7d9 = RETURNDATASIZE 
    0x7da: v7da(0x0) = CONST 
    0x7dc: REVERT v7da(0x0), v7d9

    Begin block 0x7dd
    prev=[0x7b5], succ=[0x7f8]
    =================================
    0x7df: v7df = CALLER 
    0x7e0: v7e0(0x0) = CONST 
    0x7e4: MSTORE v7e0(0x0), v7df
    0x7e5: v7e5(0x6) = CONST 
    0x7e7: v7e7(0x20) = CONST 
    0x7e9: MSTORE v7e7(0x20), v7e5(0x6)
    0x7ea: v7ea(0x40) = CONST 
    0x7ed: v7ed = SHA3 v7e0(0x0), v7ea(0x40)
    0x7ee: v7ee = SLOAD v7ed
    0x7ef: v7ef(0x7f8) = CONST 
    0x7f4: v7f4(0x91c) = CONST 
    0x7f7: v7f7_0 = CALLPRIVATE v7f4(0x91c), v794_0, v7ee, v7ef(0x7f8)

    Begin block 0x7f8
    prev=[0x7dd], succ=[0x50a2]
    =================================
    0x7f9: v7f9 = CALLER 
    0x7fa: v7fa(0x0) = CONST 
    0x7fe: MSTORE v7fa(0x0), v7f9
    0x7ff: v7ff(0x6) = CONST 
    0x801: v801(0x20) = CONST 
    0x803: MSTORE v801(0x20), v7ff(0x6)
    0x804: v804(0x40) = CONST 
    0x807: v807 = SHA3 v7fa(0x0), v804(0x40)
    0x808: SSTORE v807, v7f7_0
    0x80a: JUMP v2ad(0x50a2)

    Begin block 0x50a2
    prev=[0x7f8], succ=[]
    =================================
    0x50a3: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x2b4
    prev=[], succ=[0x2bc, 0x2c0]
    =================================
    0x2b5: v2b5 = CALLVALUE 
    0x2b7: v2b7 = ISZERO v2b5
    0x2b8: v2b8(0x2c0) = CONST 
    0x2bb: JUMPI v2b8(0x2c0), v2b7

    Begin block 0x2bc
    prev=[0x2b4], succ=[]
    =================================
    0x2bc: v2bc(0x0) = CONST 
    0x2bf: REVERT v2bc(0x0), v2bc(0x0)

    Begin block 0x2c0
    prev=[0x2b4], succ=[0x80b]
    =================================
    0x2c2: v2c2(0x50c3) = CONST 
    0x2c5: v2c5(0x1) = CONST 
    0x2c7: v2c7(0xa0) = CONST 
    0x2c9: v2c9(0x2) = CONST 
    0x2cb: v2cb(0x10000000000000000000000000000000000000000) = EXP v2c9(0x2), v2c7(0xa0)
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cb(0x10000000000000000000000000000000000000000), v2c5(0x1)
    0x2cd: v2cd(0x4) = CONST 
    0x2cf: v2cf = CALLDATALOAD v2cd(0x4)
    0x2d0: v2d0 = AND v2cf, v2cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d1: v2d1(0x80b) = CONST 
    0x2d4: JUMP v2d1(0x80b)

    Begin block 0x80b
    prev=[0x2c0], succ=[0x50c3]
    =================================
    0x80c: v80c(0x6) = CONST 
    0x80e: v80e(0x20) = CONST 
    0x810: MSTORE v80e(0x20), v80c(0x6)
    0x811: v811(0x0) = CONST 
    0x815: MSTORE v811(0x0), v2d0
    0x816: v816(0x40) = CONST 
    0x819: v819 = SHA3 v811(0x0), v816(0x40)
    0x81a: v81a = SLOAD v819
    0x81c: JUMP v2c2(0x50c3)

    Begin block 0x50c3
    prev=[0x80b], succ=[]
    =================================
    0x50c4: v50c4(0x40) = CONST 
    0x50c7: v50c7 = MLOAD v50c4(0x40)
    0x50ca: MSTORE v50c7, v81a
    0x50cb: v50cb = MLOAD v50c4(0x40)
    0x50cf: v50cf = SUB v50c7, v50cb
    0x50d0: v50d0(0x20) = CONST 
    0x50d2: v50d2 = ADD v50d0(0x20), v50cf
    0x50d4: RETURN v50cb, v50d2

}

function EGGS_TO_HATCH_1SHRIMP()() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d6
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d5], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d5], succ=[0x81d]
    =================================
    0x2e3: v2e3(0x50f4) = CONST 
    0x2e6: v2e6(0x81d) = CONST 
    0x2e9: JUMP v2e6(0x81d)

    Begin block 0x81d
    prev=[0x2e1], succ=[0x50f4]
    =================================
    0x81e: v81e(0x0) = CONST 
    0x820: v820 = SLOAD v81e(0x0)
    0x822: JUMP v2e3(0x50f4)

    Begin block 0x50f4
    prev=[0x81d], succ=[]
    =================================
    0x50f5: v50f5(0x40) = CONST 
    0x50f8: v50f8 = MLOAD v50f5(0x40)
    0x50fb: MSTORE v50f8, v820
    0x50fc: v50fc = MLOAD v50f5(0x40)
    0x5100: v5100 = SUB v50f8, v50fc
    0x5101: v5101(0x20) = CONST 
    0x5103: v5103 = ADD v5101(0x20), v5100
    0x5105: RETURN v50fc, v5103

}

function hatcheryShrimp(address)() public {
    Begin block 0x2ea
    prev=[], succ=[0x2f2, 0x2f6]
    =================================
    0x2eb: v2eb = CALLVALUE 
    0x2ed: v2ed = ISZERO v2eb
    0x2ee: v2ee(0x2f6) = CONST 
    0x2f1: JUMPI v2ee(0x2f6), v2ed

    Begin block 0x2f2
    prev=[0x2ea], succ=[]
    =================================
    0x2f2: v2f2(0x0) = CONST 
    0x2f5: REVERT v2f2(0x0), v2f2(0x0)

    Begin block 0x2f6
    prev=[0x2ea], succ=[0x823]
    =================================
    0x2f8: v2f8(0x5125) = CONST 
    0x2fb: v2fb(0x1) = CONST 
    0x2fd: v2fd(0xa0) = CONST 
    0x2ff: v2ff(0x2) = CONST 
    0x301: v301(0x10000000000000000000000000000000000000000) = EXP v2ff(0x2), v2fd(0xa0)
    0x302: v302(0xffffffffffffffffffffffffffffffffffffffff) = SUB v301(0x10000000000000000000000000000000000000000), v2fb(0x1)
    0x303: v303(0x4) = CONST 
    0x305: v305 = CALLDATALOAD v303(0x4)
    0x306: v306 = AND v305, v302(0xffffffffffffffffffffffffffffffffffffffff)
    0x307: v307(0x823) = CONST 
    0x30a: JUMP v307(0x823)

    Begin block 0x823
    prev=[0x2f6], succ=[0x5125]
    =================================
    0x824: v824(0x5) = CONST 
    0x826: v826(0x20) = CONST 
    0x828: MSTORE v826(0x20), v824(0x5)
    0x829: v829(0x0) = CONST 
    0x82d: MSTORE v829(0x0), v306
    0x82e: v82e(0x40) = CONST 
    0x831: v831 = SHA3 v829(0x0), v82e(0x40)
    0x832: v832 = SLOAD v831
    0x834: JUMP v2f8(0x5125)

    Begin block 0x5125
    prev=[0x823], succ=[]
    =================================
    0x5126: v5126(0x40) = CONST 
    0x5129: v5129 = MLOAD v5126(0x40)
    0x512c: MSTORE v5129, v832
    0x512d: v512d = MLOAD v5126(0x40)
    0x5131: v5131 = SUB v5129, v512d
    0x5132: v5132(0x20) = CONST 
    0x5134: v5134 = ADD v5132(0x20), v5131
    0x5136: RETURN v512d, v5134

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x30b
    prev=[], succ=[0x313, 0x317]
    =================================
    0x30c: v30c = CALLVALUE 
    0x30e: v30e = ISZERO v30c
    0x30f: v30f(0x317) = CONST 
    0x312: JUMPI v30f(0x317), v30e

    Begin block 0x313
    prev=[0x30b], succ=[]
    =================================
    0x313: v313(0x0) = CONST 
    0x316: REVERT v313(0x0), v313(0x0)

    Begin block 0x317
    prev=[0x30b], succ=[0x5156]
    =================================
    0x319: v319(0x5156) = CONST 
    0x31c: v31c(0x4) = CONST 
    0x31e: v31e = CALLDATALOAD v31c(0x4)
    0x31f: v31f(0x835) = CONST 
    0x322: v322_0 = CALLPRIVATE v31f(0x835), v31e, v319(0x5156)

    Begin block 0x5156
    prev=[0x317], succ=[]
    =================================
    0x5157: v5157(0x40) = CONST 
    0x515a: v515a = MLOAD v5157(0x40)
    0x515d: MSTORE v515a, v322_0
    0x515e: v515e = MLOAD v5157(0x40)
    0x5162: v5162 = SUB v515a, v515e
    0x5163: v5163(0x20) = CONST 
    0x5165: v5165 = ADD v5163(0x20), v5162
    0x5167: RETURN v515e, v5165

}

function calculateEggSell(uint256)() public {
    Begin block 0x323
    prev=[], succ=[0x32b, 0x32f]
    =================================
    0x324: v324 = CALLVALUE 
    0x326: v326 = ISZERO v324
    0x327: v327(0x32f) = CONST 
    0x32a: JUMPI v327(0x32f), v326

    Begin block 0x32b
    prev=[0x323], succ=[]
    =================================
    0x32b: v32b(0x0) = CONST 
    0x32e: REVERT v32b(0x0), v32b(0x0)

    Begin block 0x32f
    prev=[0x323], succ=[0x5187]
    =================================
    0x331: v331(0x5187) = CONST 
    0x334: v334(0x4) = CONST 
    0x336: v336 = CALLDATALOAD v334(0x4)
    0x337: v337(0x842) = CONST 
    0x33a: v33a_0 = CALLPRIVATE v337(0x842), v336, v331(0x5187)

    Begin block 0x5187
    prev=[0x32f], succ=[]
    =================================
    0x5188: v5188(0x40) = CONST 
    0x518b: v518b = MLOAD v5188(0x40)
    0x518e: MSTORE v518b, v33a_0
    0x518f: v518f = MLOAD v5188(0x40)
    0x5193: v5193 = SUB v518b, v518f
    0x5194: v5194(0x20) = CONST 
    0x5196: v5196 = ADD v5194(0x20), v5193
    0x5198: RETURN v518f, v5196

}

function referrals(address)() public {
    Begin block 0x33b
    prev=[], succ=[0x343, 0x347]
    =================================
    0x33c: v33c = CALLVALUE 
    0x33e: v33e = ISZERO v33c
    0x33f: v33f(0x347) = CONST 
    0x342: JUMPI v33f(0x347), v33e

    Begin block 0x343
    prev=[0x33b], succ=[]
    =================================
    0x343: v343(0x0) = CONST 
    0x346: REVERT v343(0x0), v343(0x0)

    Begin block 0x347
    prev=[0x33b], succ=[0x85b]
    =================================
    0x349: v349(0x51b8) = CONST 
    0x34c: v34c(0x1) = CONST 
    0x34e: v34e(0xa0) = CONST 
    0x350: v350(0x2) = CONST 
    0x352: v352(0x10000000000000000000000000000000000000000) = EXP v350(0x2), v34e(0xa0)
    0x353: v353(0xffffffffffffffffffffffffffffffffffffffff) = SUB v352(0x10000000000000000000000000000000000000000), v34c(0x1)
    0x354: v354(0x4) = CONST 
    0x356: v356 = CALLDATALOAD v354(0x4)
    0x357: v357 = AND v356, v353(0xffffffffffffffffffffffffffffffffffffffff)
    0x358: v358(0x85b) = CONST 
    0x35b: JUMP v358(0x85b)

    Begin block 0x85b
    prev=[0x347], succ=[0x51b8]
    =================================
    0x85c: v85c(0x8) = CONST 
    0x85e: v85e(0x20) = CONST 
    0x860: MSTORE v85e(0x20), v85c(0x8)
    0x861: v861(0x0) = CONST 
    0x865: MSTORE v861(0x0), v357
    0x866: v866(0x40) = CONST 
    0x869: v869 = SHA3 v861(0x0), v866(0x40)
    0x86a: v86a = SLOAD v869
    0x86b: v86b(0x1) = CONST 
    0x86d: v86d(0xa0) = CONST 
    0x86f: v86f(0x2) = CONST 
    0x871: v871(0x10000000000000000000000000000000000000000) = EXP v86f(0x2), v86d(0xa0)
    0x872: v872(0xffffffffffffffffffffffffffffffffffffffff) = SUB v871(0x10000000000000000000000000000000000000000), v86b(0x1)
    0x873: v873 = AND v872(0xffffffffffffffffffffffffffffffffffffffff), v86a
    0x875: JUMP v349(0x51b8)

    Begin block 0x51b8
    prev=[0x85b], succ=[]
    =================================
    0x51b9: v51b9(0x40) = CONST 
    0x51bc: v51bc = MLOAD v51b9(0x40)
    0x51bd: v51bd(0x1) = CONST 
    0x51bf: v51bf(0xa0) = CONST 
    0x51c1: v51c1(0x2) = CONST 
    0x51c3: v51c3(0x10000000000000000000000000000000000000000) = EXP v51c1(0x2), v51bf(0xa0)
    0x51c4: v51c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51c3(0x10000000000000000000000000000000000000000), v51bd(0x1)
    0x51c7: v51c7 = AND v873, v51c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x51c9: MSTORE v51bc, v51c7
    0x51ca: v51ca = MLOAD v51b9(0x40)
    0x51ce: v51ce = SUB v51bc, v51ca
    0x51cf: v51cf(0x20) = CONST 
    0x51d1: v51d1 = ADD v51cf(0x20), v51ce
    0x51d3: RETURN v51ca, v51d1

}

function getMyShrimp()() public {
    Begin block 0x35c
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35d: v35d = CALLVALUE 
    0x35f: v35f = ISZERO v35d
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35c], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35c], succ=[0x876]
    =================================
    0x36a: v36a(0x51f3) = CONST 
    0x36d: v36d(0x876) = CONST 
    0x370: JUMP v36d(0x876)

    Begin block 0x876
    prev=[0x368], succ=[0x51f3]
    =================================
    0x877: v877 = CALLER 
    0x878: v878(0x0) = CONST 
    0x87c: MSTORE v878(0x0), v877
    0x87d: v87d(0x5) = CONST 
    0x87f: v87f(0x20) = CONST 
    0x881: MSTORE v87f(0x20), v87d(0x5)
    0x882: v882(0x40) = CONST 
    0x885: v885 = SHA3 v878(0x0), v882(0x40)
    0x886: v886 = SLOAD v885
    0x888: JUMP v36a(0x51f3)

    Begin block 0x51f3
    prev=[0x876], succ=[]
    =================================
    0x51f4: v51f4(0x40) = CONST 
    0x51f7: v51f7 = MLOAD v51f4(0x40)
    0x51fa: MSTORE v51f7, v886
    0x51fb: v51fb = MLOAD v51f4(0x40)
    0x51ff: v51ff = SUB v51f7, v51fb
    0x5200: v5200(0x20) = CONST 
    0x5202: v5202 = ADD v5200(0x20), v51ff
    0x5204: RETURN v51fb, v5202

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x371
    prev=[], succ=[0x379, 0x37d]
    =================================
    0x372: v372 = CALLVALUE 
    0x374: v374 = ISZERO v372
    0x375: v375(0x37d) = CONST 
    0x378: JUMPI v375(0x37d), v374

    Begin block 0x379
    prev=[0x371], succ=[]
    =================================
    0x379: v379(0x0) = CONST 
    0x37c: REVERT v379(0x0), v379(0x0)

    Begin block 0x37d
    prev=[0x371], succ=[0x5224]
    =================================
    0x37f: v37f(0x5224) = CONST 
    0x382: v382(0x1) = CONST 
    0x384: v384(0xa0) = CONST 
    0x386: v386(0x2) = CONST 
    0x388: v388(0x10000000000000000000000000000000000000000) = EXP v386(0x2), v384(0xa0)
    0x389: v389(0xffffffffffffffffffffffffffffffffffffffff) = SUB v388(0x10000000000000000000000000000000000000000), v382(0x1)
    0x38a: v38a(0x4) = CONST 
    0x38c: v38c = CALLDATALOAD v38a(0x4)
    0x38d: v38d = AND v38c, v389(0xffffffffffffffffffffffffffffffffffffffff)
    0x38e: v38e(0x889) = CONST 
    0x391: v391_0 = CALLPRIVATE v38e(0x889), v38d, v37f(0x5224)

    Begin block 0x5224
    prev=[0x37d], succ=[]
    =================================
    0x5225: v5225(0x40) = CONST 
    0x5228: v5228 = MLOAD v5225(0x40)
    0x522b: MSTORE v5228, v391_0
    0x522c: v522c = MLOAD v5225(0x40)
    0x5230: v5230 = SUB v5228, v522c
    0x5231: v5231(0x20) = CONST 
    0x5233: v5233 = ADD v5231(0x20), v5230
    0x5235: RETURN v522c, v5233

}

function STARTING_SHRIMP()() public {
    Begin block 0x392
    prev=[], succ=[0x39a, 0x39e]
    =================================
    0x393: v393 = CALLVALUE 
    0x395: v395 = ISZERO v393
    0x396: v396(0x39e) = CONST 
    0x399: JUMPI v396(0x39e), v395

    Begin block 0x39a
    prev=[0x392], succ=[]
    =================================
    0x39a: v39a(0x0) = CONST 
    0x39d: REVERT v39a(0x0), v39a(0x0)

    Begin block 0x39e
    prev=[0x392], succ=[0x8e0]
    =================================
    0x3a0: v3a0(0x5255) = CONST 
    0x3a3: v3a3(0x8e0) = CONST 
    0x3a6: JUMP v3a3(0x8e0)

    Begin block 0x8e0
    prev=[0x39e], succ=[0x5255]
    =================================
    0x8e1: v8e1(0x1) = CONST 
    0x8e3: v8e3 = SLOAD v8e1(0x1)
    0x8e5: JUMP v3a0(0x5255)

    Begin block 0x5255
    prev=[0x8e0], succ=[]
    =================================
    0x5256: v5256(0x40) = CONST 
    0x5259: v5259 = MLOAD v5256(0x40)
    0x525c: MSTORE v5259, v8e3
    0x525d: v525d = MLOAD v5256(0x40)
    0x5261: v5261 = SUB v5259, v525d
    0x5262: v5262(0x20) = CONST 
    0x5264: v5264 = ADD v5262(0x20), v5261
    0x5266: RETURN v525d, v5264

}

function 0x3c9(v3c9arg0, v3c9arg1, v3c9arg2, v3c9arg3) private {
    Begin block 0x3c9
    prev=[], succ=[0x3da]
    =================================
    0x3ca: v3ca(0x0) = CONST 
    0x3cc: v3cc(0x40e) = CONST 
    0x3cf: v3cf(0x3da) = CONST 
    0x3d2: v3d2(0x2) = CONST 
    0x3d4: v3d4 = SLOAD v3d2(0x2)
    0x3d6: v3d6(0x8e6) = CONST 
    0x3d9: v3d9_0 = CALLPRIVATE v3d6(0x8e6), v3c9arg0, v3d4, v3cf(0x3da)

    Begin block 0x3da
    prev=[0x3c9], succ=[0x3f2]
    =================================
    0x3db: v3db(0x409) = CONST 
    0x3de: v3de(0x3) = CONST 
    0x3e0: v3e0 = SLOAD v3de(0x3)
    0x3e1: v3e1(0x5286) = CONST 
    0x3e4: v3e4(0x403) = CONST 
    0x3e7: v3e7(0x3f2) = CONST 
    0x3ea: v3ea(0x2) = CONST 
    0x3ec: v3ec = SLOAD v3ea(0x2)
    0x3ee: v3ee(0x8e6) = CONST 
    0x3f1: v3f1_0 = CALLPRIVATE v3ee(0x8e6), v3c9arg1, v3ec, v3e7(0x3f2)

    Begin block 0x3f2
    prev=[0x3da], succ=[0x52aa]
    =================================
    0x3f3: v3f3(0x52aa) = CONST 
    0x3f6: v3f6(0x3) = CONST 
    0x3f8: v3f8 = SLOAD v3f6(0x3)
    0x3fa: v3fa(0x8e6) = CONST 
    0x3fd: v3fd_0 = CALLPRIVATE v3fa(0x8e6), v3c9arg2, v3f8, v3f3(0x52aa)

    Begin block 0x52aa
    prev=[0x3f2], succ=[0x403]
    =================================
    0x52ab: v52ab(0x91c) = CONST 
    0x52ae: v52ae_0 = CALLPRIVATE v52ab(0x91c), v3fd_0, v3f1_0, v3e4(0x403)

    Begin block 0x403
    prev=[0x52aa], succ=[0x5286]
    =================================
    0x405: v405(0x92b) = CONST 
    0x408: v408_0 = CALLPRIVATE v405(0x92b), v3c9arg2, v52ae_0, v3e1(0x5286)

    Begin block 0x5286
    prev=[0x403], succ=[0x409]
    =================================
    0x5287: v5287(0x91c) = CONST 
    0x528a: v528a_0 = CALLPRIVATE v5287(0x91c), v408_0, v3e0, v3db(0x409)

    Begin block 0x409
    prev=[0x5286], succ=[0x40e]
    =================================
    0x40a: v40a(0x92b) = CONST 
    0x40d: v40d_0 = CALLPRIVATE v40a(0x92b), v528a_0, v3d9_0, v3cc(0x40e)

    Begin block 0x40e
    prev=[0x409], succ=[]
    =================================
    0x415: RETURNPRIVATE v3c9arg3, v40d_0

}

function 0x464(v464arg0, v464arg1, v464arg2) private {
    Begin block 0x464
    prev=[], succ=[0x52ce]
    =================================
    0x465: v465(0x0) = CONST 
    0x467: v467(0x52ce) = CONST 
    0x46c: v46c(0x9) = CONST 
    0x46e: v46e = SLOAD v46c(0x9)
    0x46f: v46f(0x3c9) = CONST 
    0x472: v472_0 = CALLPRIVATE v46f(0x3c9), v46e, v464arg0, v464arg1, v467(0x52ce)

    Begin block 0x52ce
    prev=[0x464], succ=[]
    =================================
    0x52d4: RETURNPRIVATE v464arg2, v472_0

}

function 0x480(v480arg0) private {
    Begin block 0x480
    prev=[], succ=[0x494, 0x498]
    =================================
    0x481: v481(0x4) = CONST 
    0x483: v483 = SLOAD v481(0x4)
    0x484: v484(0x0) = CONST 
    0x48b: v48b(0xff) = CONST 
    0x48d: v48d = AND v48b(0xff), v483
    0x48e: v48e = ISZERO v48d
    0x48f: v48f = ISZERO v48e
    0x490: v490(0x498) = CONST 
    0x493: JUMPI v490(0x498), v48f

    Begin block 0x494
    prev=[0x480], succ=[]
    =================================
    0x494: v494(0x0) = CONST 
    0x497: REVERT v494(0x0), v494(0x0)

    Begin block 0x498
    prev=[0x480], succ=[0x4a0]
    =================================
    0x499: v499(0x4a0) = CONST 
    0x49c: v49c(0x722) = CONST 
    0x49f: v49f_0 = CALLPRIVATE v49c(0x722), v499(0x4a0)

    Begin block 0x4a0
    prev=[0x498], succ=[0x4ab]
    =================================
    0x4a3: v4a3(0x4ab) = CONST 
    0x4a7: v4a7(0x842) = CONST 
    0x4aa: v4aa_0 = CALLPRIVATE v4a7(0x842), v49f_0, v4a3(0x4ab)

    Begin block 0x4ab
    prev=[0x4a0], succ=[0x4b6]
    =================================
    0x4ae: v4ae(0x4b6) = CONST 
    0x4b2: v4b2(0x5b1) = CONST 
    0x4b5: v4b5_0 = CALLPRIVATE v4b2(0x5b1), v4aa_0, v4ae(0x4b6)

    Begin block 0x4b6
    prev=[0x4ab], succ=[0x4d8]
    =================================
    0x4b7: v4b7 = CALLER 
    0x4b8: v4b8(0x0) = CONST 
    0x4bc: MSTORE v4b8(0x0), v4b7
    0x4bd: v4bd(0x5) = CONST 
    0x4bf: v4bf(0x20) = CONST 
    0x4c1: MSTORE v4bf(0x20), v4bd(0x5)
    0x4c2: v4c2(0x40) = CONST 
    0x4c5: v4c5 = SHA3 v4b8(0x0), v4c2(0x40)
    0x4c6: v4c6 = SLOAD v4c5
    0x4ca: v4ca(0x4df) = CONST 
    0x4ce: v4ce(0x4d8) = CONST 
    0x4d2: v4d2(0x3) = CONST 
    0x4d4: v4d4(0x92b) = CONST 
    0x4d7: v4d7_0 = CALLPRIVATE v4d4(0x92b), v4d2(0x3), v4c6, v4ce(0x4d8)

    Begin block 0x4d8
    prev=[0x4b6], succ=[0x4df]
    =================================
    0x4d9: v4d9(0x2) = CONST 
    0x4db: v4db(0x8e6) = CONST 
    0x4de: v4de_0 = CALLPRIVATE v4db(0x8e6), v4d9(0x2), v4d7_0, v4ca(0x4df)

    Begin block 0x4df
    prev=[0x4d8], succ=[0x514]
    =================================
    0x4e0: v4e0 = CALLER 
    0x4e1: v4e1(0x0) = CONST 
    0x4e5: MSTORE v4e1(0x0), v4e0
    0x4e6: v4e6(0x5) = CONST 
    0x4e8: v4e8(0x20) = CONST 
    0x4ec: MSTORE v4e8(0x20), v4e6(0x5)
    0x4ed: v4ed(0x40) = CONST 
    0x4f1: v4f1 = SHA3 v4e1(0x0), v4ed(0x40)
    0x4f5: SSTORE v4f1, v4de_0
    0x4f6: v4f6(0x6) = CONST 
    0x4f9: MSTORE v4e8(0x20), v4f6(0x6)
    0x4fc: v4fc = SHA3 v4e1(0x0), v4ed(0x40)
    0x4ff: SSTORE v4fc, v4e1(0x0)
    0x500: v500(0x7) = CONST 
    0x503: MSTORE v4e8(0x20), v500(0x7)
    0x504: v504 = SHA3 v4e1(0x0), v4ed(0x40)
    0x505: v505 = TIMESTAMP 
    0x507: SSTORE v504, v505
    0x508: v508(0x9) = CONST 
    0x50a: v50a = SLOAD v508(0x9)
    0x50b: v50b(0x514) = CONST 
    0x510: v510(0x91c) = CONST 
    0x513: v513_0 = CALLPRIVATE v510(0x91c), v49f_0, v50a, v50b(0x514)

    Begin block 0x514
    prev=[0x4df], succ=[0x54c, 0x555]
    =================================
    0x515: v515(0x9) = CONST 
    0x517: SSTORE v515(0x9), v513_0
    0x518: v518(0x4) = CONST 
    0x51a: v51a = SLOAD v518(0x4)
    0x51b: v51b(0x40) = CONST 
    0x51d: v51d = MLOAD v51b(0x40)
    0x51e: v51e(0x100) = CONST 
    0x523: v523 = DIV v51a, v51e(0x100)
    0x524: v524(0x1) = CONST 
    0x526: v526(0xa0) = CONST 
    0x528: v528(0x2) = CONST 
    0x52a: v52a(0x10000000000000000000000000000000000000000) = EXP v528(0x2), v526(0xa0)
    0x52b: v52b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52a(0x10000000000000000000000000000000000000000), v524(0x1)
    0x52c: v52c = AND v52b(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x52e: v52e(0x8fc) = CONST 
    0x532: v532 = ISZERO v4b5_0
    0x533: v533 = MUL v532, v52e(0x8fc)
    0x537: v537(0x0) = CONST 
    0x53f: v53f = CALL v533, v52c, v4b5_0, v51d, v537(0x0), v51d, v537(0x0)
    0x545: v545 = ISZERO v53f
    0x547: v547 = ISZERO v545
    0x548: v548(0x555) = CONST 
    0x54b: JUMPI v548(0x555), v547

    Begin block 0x54c
    prev=[0x514], succ=[]
    =================================
    0x54c: v54c = RETURNDATASIZE 
    0x54d: v54d(0x0) = CONST 
    0x550: RETURNDATACOPY v54d(0x0), v54d(0x0), v54c
    0x551: v551 = RETURNDATASIZE 
    0x552: v552(0x0) = CONST 
    0x554: REVERT v552(0x0), v551

    Begin block 0x555
    prev=[0x514], succ=[0x564]
    =================================
    0x557: v557 = CALLER 
    0x558: v558(0x8fc) = CONST 
    0x55b: v55b(0x564) = CONST 
    0x560: v560(0x942) = CONST 
    0x563: v563_0 = CALLPRIVATE v560(0x942), v4b5_0, v4aa_0, v55b(0x564)

    Begin block 0x564
    prev=[0x555], succ=[0x583, 0x58c]
    =================================
    0x565: v565(0x40) = CONST 
    0x567: v567 = MLOAD v565(0x40)
    0x569: v569 = ISZERO v563_0
    0x56c: v56c = MUL v558(0x8fc), v569
    0x56e: v56e(0x0) = CONST 
    0x576: v576 = CALL v56c, v557, v563_0, v567, v56e(0x0), v567, v56e(0x0)
    0x57c: v57c = ISZERO v576
    0x57e: v57e = ISZERO v57c
    0x57f: v57f(0x58c) = CONST 
    0x582: JUMPI v57f(0x58c), v57e

    Begin block 0x583
    prev=[0x564], succ=[]
    =================================
    0x583: v583 = RETURNDATASIZE 
    0x584: v584(0x0) = CONST 
    0x587: RETURNDATACOPY v584(0x0), v584(0x0), v583
    0x588: v588 = RETURNDATASIZE 
    0x589: v589(0x0) = CONST 
    0x58b: REVERT v589(0x0), v588

    Begin block 0x58c
    prev=[0x564], succ=[]
    =================================
    0x591: RETURNPRIVATE v480arg0

}

function 0x5b1(v5b1arg0, v5b1arg1) private {
    Begin block 0x5b1
    prev=[], succ=[0x5c1]
    =================================
    0x5b2: v5b2(0x0) = CONST 
    0x5b4: v5b4(0x52f4) = CONST 
    0x5b7: v5b7(0x5c1) = CONST 
    0x5bb: v5bb(0x5) = CONST 
    0x5bd: v5bd(0x8e6) = CONST 
    0x5c0: v5c0_0 = CALLPRIVATE v5bd(0x8e6), v5bb(0x5), v5b1arg0, v5b7(0x5c1)

    Begin block 0x5c1
    prev=[0x5b1], succ=[0x52f4]
    =================================
    0x5c2: v5c2(0x64) = CONST 
    0x5c4: v5c4(0x92b) = CONST 
    0x5c7: v5c7_0 = CALLPRIVATE v5c4(0x92b), v5c2(0x64), v5c0_0, v5b4(0x52f4)

    Begin block 0x52f4
    prev=[0x5c1], succ=[]
    =================================
    0x52f9: RETURNPRIVATE v5b1arg1, v5c7_0

}

function 0x722(v722arg0) private {
    Begin block 0x722
    prev=[], succ=[0x5361]
    =================================
    0x723: v723 = CALLER 
    0x724: v724(0x0) = CONST 
    0x728: MSTORE v724(0x0), v723
    0x729: v729(0x6) = CONST 
    0x72b: v72b(0x20) = CONST 
    0x72d: MSTORE v72b(0x20), v729(0x6)
    0x72e: v72e(0x40) = CONST 
    0x731: v731 = SHA3 v724(0x0), v72e(0x40)
    0x732: v732 = SLOAD v731
    0x735: v735(0x742) = CONST 
    0x73a: v73a(0x5361) = CONST 
    0x73e: v73e(0x889) = CONST 
    0x741: v741_0 = CALLPRIVATE v73e(0x889), v723, v73a(0x5361)

    Begin block 0x5361
    prev=[0x722], succ=[0x742]
    =================================
    0x5362: v5362(0x91c) = CONST 
    0x5365: v5365_0 = CALLPRIVATE v5362(0x91c), v741_0, v732, v735(0x742)

    Begin block 0x742
    prev=[0x5361], succ=[]
    =================================
    0x746: RETURNPRIVATE v722arg0, v5365_0

}

function 0x835(v835arg0, v835arg1) private {
    Begin block 0x835
    prev=[], succ=[0x5385]
    =================================
    0x836: v836(0x0) = CONST 
    0x838: v838(0x5385) = CONST 
    0x83c: v83c = ADDRESS 
    0x83d: v83d = BALANCE v83c
    0x83e: v83e(0x464) = CONST 
    0x841: v841_0 = CALLPRIVATE v83e(0x464), v83d, v835arg0, v838(0x5385)

    Begin block 0x5385
    prev=[0x835], succ=[]
    =================================
    0x538a: RETURNPRIVATE v835arg1, v841_0

}

function 0x842(v842arg0, v842arg1) private {
    Begin block 0x842
    prev=[], succ=[0x53aa]
    =================================
    0x843: v843(0x0) = CONST 
    0x845: v845(0x53aa) = CONST 
    0x849: v849(0x9) = CONST 
    0x84b: v84b = SLOAD v849(0x9)
    0x84c: v84c = ADDRESS 
    0x84d: v84d(0x1) = CONST 
    0x84f: v84f(0xa0) = CONST 
    0x851: v851(0x2) = CONST 
    0x853: v853(0x10000000000000000000000000000000000000000) = EXP v851(0x2), v84f(0xa0)
    0x854: v854(0xffffffffffffffffffffffffffffffffffffffff) = SUB v853(0x10000000000000000000000000000000000000000), v84d(0x1)
    0x855: v855 = AND v854(0xffffffffffffffffffffffffffffffffffffffff), v84c
    0x856: v856 = BALANCE v855
    0x857: v857(0x3c9) = CONST 
    0x85a: v85a_0 = CALLPRIVATE v857(0x3c9), v856, v84b, v842arg0, v845(0x53aa)

    Begin block 0x53aa
    prev=[0x842], succ=[]
    =================================
    0x53af: RETURNPRIVATE v842arg1, v85a_0

}

function 0x889(v889arg0, v889arg1) private {
    Begin block 0x889
    prev=[], succ=[0x8b4]
    =================================
    0x88a: v88a(0x0) = CONST 
    0x88d: v88d = SLOAD v88a(0x0)
    0x88e: v88e(0x1) = CONST 
    0x890: v890(0xa0) = CONST 
    0x892: v892(0x2) = CONST 
    0x894: v894(0x10000000000000000000000000000000000000000) = EXP v892(0x2), v890(0xa0)
    0x895: v895(0xffffffffffffffffffffffffffffffffffffffff) = SUB v894(0x10000000000000000000000000000000000000000), v88e(0x1)
    0x897: v897 = AND v889arg0, v895(0xffffffffffffffffffffffffffffffffffffffff)
    0x899: MSTORE v88a(0x0), v897
    0x89a: v89a(0x7) = CONST 
    0x89c: v89c(0x20) = CONST 
    0x89e: MSTORE v89c(0x20), v89a(0x7)
    0x89f: v89f(0x40) = CONST 
    0x8a2: v8a2 = SHA3 v88a(0x0), v89f(0x40)
    0x8a3: v8a3 = SLOAD v8a2
    0x8a6: v8a6(0x8b9) = CONST 
    0x8aa: v8aa(0x8b4) = CONST 
    0x8ae: v8ae = TIMESTAMP 
    0x8b0: v8b0(0x942) = CONST 
    0x8b3: v8b3_0 = CALLPRIVATE v8b0(0x942), v8a3, v8ae, v8aa(0x8b4)

    Begin block 0x8b4
    prev=[0x889], succ=[0x8b9]
    =================================
    0x8b5: v8b5(0x954) = CONST 
    0x8b8: v8b8_0 = CALLPRIVATE v8b5(0x954), v8b3_0, v88d, v8a6(0x8b9)

    Begin block 0x8b9
    prev=[0x8b4], succ=[0x53cf]
    =================================
    0x8ba: v8ba(0x1) = CONST 
    0x8bc: v8bc(0xa0) = CONST 
    0x8be: v8be(0x2) = CONST 
    0x8c0: v8c0(0x10000000000000000000000000000000000000000) = EXP v8be(0x2), v8bc(0xa0)
    0x8c1: v8c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c0(0x10000000000000000000000000000000000000000), v8ba(0x1)
    0x8c3: v8c3 = AND v889arg0, v8c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c4: v8c4(0x0) = CONST 
    0x8c8: MSTORE v8c4(0x0), v8c3
    0x8c9: v8c9(0x5) = CONST 
    0x8cb: v8cb(0x20) = CONST 
    0x8cd: MSTORE v8cb(0x20), v8c9(0x5)
    0x8ce: v8ce(0x40) = CONST 
    0x8d1: v8d1 = SHA3 v8c4(0x0), v8ce(0x40)
    0x8d2: v8d2 = SLOAD v8d1
    0x8d6: v8d6(0x53cf) = CONST 
    0x8dc: v8dc(0x8e6) = CONST 
    0x8df: v8df_0 = CALLPRIVATE v8dc(0x8e6), v8d2, v8b8_0, v8d6(0x53cf)

    Begin block 0x53cf
    prev=[0x8b9], succ=[]
    =================================
    0x53d5: RETURNPRIVATE v889arg1, v8df_0

}

function 0x8e6(v8e6arg0, v8e6arg1, v8e6arg2) private {
    Begin block 0x8e6
    prev=[], succ=[0x8f1, 0x8f9]
    =================================
    0x8e7: v8e7(0x0) = CONST 
    0x8eb: v8eb = ISZERO v8e6arg1
    0x8ec: v8ec = ISZERO v8eb
    0x8ed: v8ed(0x8f9) = CONST 
    0x8f0: JUMPI v8ed(0x8f9), v8ec

    Begin block 0x8f1
    prev=[0x8e6], succ=[0x53f5]
    =================================
    0x8f1: v8f1(0x0) = CONST 
    0x8f5: v8f5(0x53f5) = CONST 
    0x8f8: JUMP v8f5(0x53f5)

    Begin block 0x53f5
    prev=[0x8f1], succ=[]
    =================================
    0x53fb: RETURNPRIVATE v8e6arg2, v8f1(0x0)

    Begin block 0x8f9
    prev=[0x8e6], succ=[0x908, 0x909]
    =================================
    0x8fd: v8fd = MUL v8e6arg0, v8e6arg1
    0x902: v902 = ISZERO v8e6arg1
    0x903: v903 = ISZERO v902
    0x904: v904(0x909) = CONST 
    0x907: JUMPI v904(0x909), v903

    Begin block 0x908
    prev=[0x8f9], succ=[]
    =================================
    0x908: THROW 

    Begin block 0x909
    prev=[0x8f9], succ=[0x910, 0x541b]
    =================================
    0x90a: v90a = DIV v8fd, v8e6arg1
    0x90b: v90b = EQ v90a, v8e6arg0
    0x90c: v90c(0x541b) = CONST 
    0x90f: JUMPI v90c(0x541b), v90b

    Begin block 0x910
    prev=[0x909], succ=[]
    =================================
    0x910: THROW 

    Begin block 0x541b
    prev=[0x909], succ=[0x9117]
    =================================
    0x7220: v7220(0x9117) = CONST 
    0x7240: JUMP v7220(0x9117)

    Begin block 0x9117
    prev=[0x541b], succ=[]
    =================================
    0x911d: RETURNPRIVATE v8e6arg2, v8fd

}

function 0x91c(v91carg0, v91carg1, v91carg2) private {
    Begin block 0x91c
    prev=[], succ=[0x92a, 0x7260]
    =================================
    0x91d: v91d(0x0) = CONST 
    0x921: v921 = ADD v91carg0, v91carg1
    0x924: v924 = LT v921, v91carg1
    0x925: v925 = ISZERO v924
    0x926: v926(0x7260) = CONST 
    0x929: JUMPI v926(0x7260), v925

    Begin block 0x92a
    prev=[0x91c], succ=[]
    =================================
    0x92a: THROW 

    Begin block 0x7260
    prev=[0x91c], succ=[0x90f1]
    =================================
    0x9065: v9065(0x90f1) = CONST 
    0x9085: JUMP v9065(0x90f1)

    Begin block 0x90f1
    prev=[0x7260], succ=[]
    =================================
    0x90f7: RETURNPRIVATE v91carg2, v921

}

function 0x92b(v92barg0, v92barg1, v92barg2) private {
    Begin block 0x92b
    prev=[], succ=[0x938, 0x939]
    =================================
    0x92c: v92c(0x0) = CONST 
    0x932: v932 = ISZERO v92barg0
    0x933: v933 = ISZERO v932
    0x934: v934(0x939) = CONST 
    0x937: JUMPI v934(0x939), v933

    Begin block 0x938
    prev=[0x92b], succ=[]
    =================================
    0x938: THROW 

    Begin block 0x939
    prev=[0x92b], succ=[]
    =================================
    0x93a: v93a = DIV v92barg1, v92barg0
    0x941: RETURNPRIVATE v92barg2, v93a

}

function 0x942(v942arg0, v942arg1, v942arg2) private {
    Begin block 0x942
    prev=[], succ=[0x94d, 0x94e]
    =================================
    0x943: v943(0x0) = CONST 
    0x947: v947 = GT v942arg0, v942arg1
    0x948: v948 = ISZERO v947
    0x949: v949(0x94e) = CONST 
    0x94c: JUMPI v949(0x94e), v948

    Begin block 0x94d
    prev=[0x942], succ=[]
    =================================
    0x94d: THROW 

    Begin block 0x94e
    prev=[0x942], succ=[]
    =================================
    0x951: v951 = SUB v942arg1, v942arg0
    0x953: RETURNPRIVATE v942arg2, v951

}

function 0x954(v954arg0, v954arg1, v954arg2) private {
    Begin block 0x954
    prev=[], succ=[0x95e, 0x963]
    =================================
    0x955: v955(0x0) = CONST 
    0x959: v959 = LT v954arg1, v954arg0
    0x95a: v95a(0x963) = CONST 
    0x95d: JUMPI v95a(0x963), v959

    Begin block 0x95e
    prev=[0x954], succ=[0x90a5]
    =================================
    0x95f: v95f(0x90a5) = CONST 
    0x962: JUMP v95f(0x90a5)

    Begin block 0x90a5
    prev=[0x95e], succ=[]
    =================================
    0x90ab: RETURNPRIVATE v954arg2, v954arg0

    Begin block 0x963
    prev=[0x954], succ=[]
    =================================
    0x969: RETURNPRIVATE v954arg2, v954arg1

}

