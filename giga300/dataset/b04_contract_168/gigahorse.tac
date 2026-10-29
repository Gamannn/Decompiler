// ---- Gigahorse recovered facts ----
// Contract: b04_contract_168
// Public functions (25):
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   MiningRigFarmer()  [0x775af9df]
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
    prev=[], succ=[0xd, 0x222d4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x128d4: v128d4(0x222d4) = CONST 
    0x128f4: JUMPI v128d4(0x222d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x22cd4]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa0f8168) = CONST 
    0x3b: v3b = EQ v34, v35(0xa0f8168)
    0x132d4: v132d4(0x22cd4) = CONST 
    0x132f4: JUMPI v132d4(0x22cd4), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x236d4]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0x13cd4: v13cd4(0x236d4) = CONST 
    0x13cf4: JUMPI v13cd4(0x236d4), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x240d4]
    =================================
    0x4c: v4c(0x158ef93e) = CONST 
    0x51: v51 = EQ v4c(0x158ef93e), v34
    0x146d4: v146d4(0x240d4) = CONST 
    0x146f4: JUMPI v146d4(0x240d4), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x24ad4]
    =================================
    0x57: v57(0x229824c4) = CONST 
    0x5c: v5c = EQ v57(0x229824c4), v34
    0x150d4: v150d4(0x24ad4) = CONST 
    0x150f4: JUMPI v150d4(0x24ad4), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x254d4]
    =================================
    0x62: v62(0x23b3c771) = CONST 
    0x67: v67 = EQ v62(0x23b3c771), v34
    0x15ad4: v15ad4(0x254d4) = CONST 
    0x15af4: JUMPI v15ad4(0x254d4), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x25ed4]
    =================================
    0x6d: v6d(0x26fd8422) = CONST 
    0x72: v72 = EQ v6d(0x26fd8422), v34
    0x164d4: v164d4(0x25ed4) = CONST 
    0x164f4: JUMPI v164d4(0x25ed4), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x268d4]
    =================================
    0x78: v78(0x2e9392bb) = CONST 
    0x7d: v7d = EQ v78(0x2e9392bb), v34
    0x16ed4: v16ed4(0x268d4) = CONST 
    0x16ef4: JUMPI v16ed4(0x268d4), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x272d4]
    =================================
    0x83: v83(0x3955f0fe) = CONST 
    0x88: v88 = EQ v83(0x3955f0fe), v34
    0x178d4: v178d4(0x272d4) = CONST 
    0x178f4: JUMPI v178d4(0x272d4), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x27cd4]
    =================================
    0x8e: v8e(0x3b653755) = CONST 
    0x93: v93 = EQ v8e(0x3b653755), v34
    0x182d4: v182d4(0x27cd4) = CONST 
    0x182f4: JUMPI v182d4(0x27cd4), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x286d4]
    =================================
    0x99: v99(0x3bc0461a) = CONST 
    0x9e: v9e = EQ v99(0x3bc0461a), v34
    0x18cd4: v18cd4(0x286d4) = CONST 
    0x18cf4: JUMPI v18cd4(0x286d4), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x290d4]
    =================================
    0xa4: va4(0x3ec862a8) = CONST 
    0xa9: va9 = EQ va4(0x3ec862a8), v34
    0x196d4: v196d4(0x290d4) = CONST 
    0x196f4: JUMPI v196d4(0x290d4), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x29ad4]
    =================================
    0xaf: vaf(0x43ce7422) = CONST 
    0xb4: vb4 = EQ vaf(0x43ce7422), v34
    0x1a0d4: v1a0d4(0x29ad4) = CONST 
    0x1a0f4: JUMPI v1a0d4(0x29ad4), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2a4d4]
    =================================
    0xba: vba(0x467ece79) = CONST 
    0xbf: vbf = EQ vba(0x467ece79), v34
    0x1aad4: v1aad4(0x2a4d4) = CONST 
    0x1aaf4: JUMPI v1aad4(0x2a4d4), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2aed4]
    =================================
    0xc5: vc5(0x4f74acfe) = CONST 
    0xca: vca = EQ vc5(0x4f74acfe), v34
    0x1b4d4: v1b4d4(0x2aed4) = CONST 
    0x1b4f4: JUMPI v1b4d4(0x2aed4), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2b8d4]
    =================================
    0xd0: vd0(0x72670361) = CONST 
    0xd5: vd5 = EQ vd0(0x72670361), v34
    0x1bed4: v1bed4(0x2b8d4) = CONST 
    0x1bef4: JUMPI v1bed4(0x2b8d4), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2c2d4]
    =================================
    0xdb: vdb(0x732e77d0) = CONST 
    0xe0: ve0 = EQ vdb(0x732e77d0), v34
    0x1c8d4: v1c8d4(0x2c2d4) = CONST 
    0x1c8f4: JUMPI v1c8d4(0x2c2d4), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2ccd4]
    =================================
    0xe6: ve6(0x775af9df) = CONST 
    0xeb: veb = EQ ve6(0x775af9df), v34
    0x1d2d4: v1d2d4(0x2ccd4) = CONST 
    0x1d2f4: JUMPI v1d2d4(0x2ccd4), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2d6d4]
    =================================
    0xf1: vf1(0x7e2cb974) = CONST 
    0xf6: vf6 = EQ vf1(0x7e2cb974), v34
    0x1dcd4: v1dcd4(0x2d6d4) = CONST 
    0x1dcf4: JUMPI v1dcd4(0x2d6d4), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x2e0d4]
    =================================
    0xfc: vfc(0x7e56fde5) = CONST 
    0x101: v101 = EQ vfc(0x7e56fde5), v34
    0x1e6d4: v1e6d4(0x2e0d4) = CONST 
    0x1e6f4: JUMPI v1e6d4(0x2e0d4), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x2ead4]
    =================================
    0x107: v107(0x8e316327) = CONST 
    0x10c: v10c = EQ v107(0x8e316327), v34
    0x1f0d4: v1f0d4(0x2ead4) = CONST 
    0x1f0f4: JUMPI v1f0d4(0x2ead4), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x2f4d4]
    =================================
    0x112: v112(0x9ca423b3) = CONST 
    0x117: v117 = EQ v112(0x9ca423b3), v34
    0x1fad4: v1fad4(0x2f4d4) = CONST 
    0x1faf4: JUMPI v1fad4(0x2f4d4), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x2fed4]
    =================================
    0x11d: v11d(0xc2127e03) = CONST 
    0x122: v122 = EQ v11d(0xc2127e03), v34
    0x204d4: v204d4(0x2fed4) = CONST 
    0x204f4: JUMPI v204d4(0x2fed4), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x308d4]
    =================================
    0x128: v128(0xd7c8843b) = CONST 
    0x12d: v12d = EQ v128(0xd7c8843b), v34
    0x20ed4: v20ed4(0x308d4) = CONST 
    0x20ef4: JUMPI v20ed4(0x308d4), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x222d4, 0x312d4]
    =================================
    0x133: v133(0xfb05594f) = CONST 
    0x138: v138 = EQ v133(0xfb05594f), v34
    0x218d4: v218d4(0x312d4) = CONST 
    0x218f4: JUMPI v218d4(0x312d4), v138

    Begin block 0x222d4
    prev=[0x0, 0x132], succ=[]
    =================================
    0x222f4: v222f4(0x13d) = CONST 
    0x22314: CALLPRIVATE v222f4(0x13d)

    Begin block 0x312d4
    prev=[0x132], succ=[]
    =================================
    0x312f4: v312f4(0x388) = CONST 
    0x31314: CALLPRIVATE v312f4(0x388)

    Begin block 0x308d4
    prev=[0x127], succ=[]
    =================================
    0x308f4: v308f4(0x369) = CONST 
    0x30914: CALLPRIVATE v308f4(0x369)

    Begin block 0x2fed4
    prev=[0x11c], succ=[]
    =================================
    0x2fef4: v2fef4(0x356) = CONST 
    0x2ff14: CALLPRIVATE v2fef4(0x356)

    Begin block 0x2f4d4
    prev=[0x111], succ=[]
    =================================
    0x2f4f4: v2f4f4(0x337) = CONST 
    0x2f514: CALLPRIVATE v2f4f4(0x337)

    Begin block 0x2ead4
    prev=[0x106], succ=[]
    =================================
    0x2eaf4: v2eaf4(0x321) = CONST 
    0x2eb14: CALLPRIVATE v2eaf4(0x321)

    Begin block 0x2e0d4
    prev=[0xfb], succ=[]
    =================================
    0x2e0f4: v2e0f4(0x30b) = CONST 
    0x2e114: CALLPRIVATE v2e0f4(0x30b)

    Begin block 0x2d6d4
    prev=[0xf0], succ=[]
    =================================
    0x2d6f4: v2d6f4(0x2ec) = CONST 
    0x2d714: CALLPRIVATE v2d6f4(0x2ec)

    Begin block 0x2ccd4
    prev=[0xe5], succ=[]
    =================================
    0x2ccf4: v2ccf4(0x2d9) = CONST 
    0x2cd14: CALLPRIVATE v2ccf4(0x2d9)

    Begin block 0x2c2d4
    prev=[0xda], succ=[]
    =================================
    0x2c2f4: v2c2f4(0x2c6) = CONST 
    0x2c314: CALLPRIVATE v2c2f4(0x2c6)

    Begin block 0x2b8d4
    prev=[0xcf], succ=[]
    =================================
    0x2b8f4: v2b8f4(0x2a7) = CONST 
    0x2b914: CALLPRIVATE v2b8f4(0x2a7)

    Begin block 0x2aed4
    prev=[0xc4], succ=[]
    =================================
    0x2aef4: v2aef4(0x29f) = CONST 
    0x2af14: CALLPRIVATE v2aef4(0x29f)

    Begin block 0x2a4d4
    prev=[0xb9], succ=[]
    =================================
    0x2a4f4: v2a4f4(0x280) = CONST 
    0x2a514: CALLPRIVATE v2a4f4(0x280)

    Begin block 0x29ad4
    prev=[0xae], succ=[]
    =================================
    0x29af4: v29af4(0x26d) = CONST 
    0x29b14: CALLPRIVATE v29af4(0x26d)

    Begin block 0x290d4
    prev=[0xa3], succ=[]
    =================================
    0x290f4: v290f4(0x24e) = CONST 
    0x29114: CALLPRIVATE v290f4(0x24e)

    Begin block 0x286d4
    prev=[0x98], succ=[]
    =================================
    0x286f4: v286f4(0x238) = CONST 
    0x28714: CALLPRIVATE v286f4(0x238)

    Begin block 0x27cd4
    prev=[0x8d], succ=[]
    =================================
    0x27cf4: v27cf4(0x22d) = CONST 
    0x27d14: CALLPRIVATE v27cf4(0x22d)

    Begin block 0x272d4
    prev=[0x82], succ=[]
    =================================
    0x272f4: v272f4(0x21a) = CONST 
    0x27314: CALLPRIVATE v272f4(0x21a)

    Begin block 0x268d4
    prev=[0x77], succ=[]
    =================================
    0x268f4: v268f4(0x207) = CONST 
    0x26914: CALLPRIVATE v268f4(0x207)

    Begin block 0x25ed4
    prev=[0x6c], succ=[]
    =================================
    0x25ef4: v25ef4(0x1ee) = CONST 
    0x25f14: CALLPRIVATE v25ef4(0x1ee)

    Begin block 0x254d4
    prev=[0x61], succ=[]
    =================================
    0x254f4: v254f4(0x1d9) = CONST 
    0x25514: CALLPRIVATE v254f4(0x1d9)

    Begin block 0x24ad4
    prev=[0x56], succ=[]
    =================================
    0x24af4: v24af4(0x1bd) = CONST 
    0x24b14: CALLPRIVATE v24af4(0x1bd)

    Begin block 0x240d4
    prev=[0x4b], succ=[]
    =================================
    0x240f4: v240f4(0x196) = CONST 
    0x24114: CALLPRIVATE v240f4(0x196)

    Begin block 0x236d4
    prev=[0x40], succ=[]
    =================================
    0x236f4: v236f4(0x171) = CONST 
    0x23714: CALLPRIVATE v236f4(0x171)

    Begin block 0x22cd4
    prev=[0xd], succ=[]
    =================================
    0x22cf4: v22cf4(0x142) = CONST 
    0x22d14: CALLPRIVATE v22cf4(0x142)

}

function fallback()() public {
    Begin block 0x13d
    prev=[], succ=[]
    =================================
    0x13e: v13e(0x0) = CONST 
    0x141: REVERT v13e(0x0), v13e(0x0)

}

function ceoAddress()() public {
    Begin block 0x142
    prev=[], succ=[0x149, 0x14d]
    =================================
    0x143: v143 = CALLVALUE 
    0x144: v144 = ISZERO v143
    0x145: v145(0x14d) = CONST 
    0x148: JUMPI v145(0x14d), v144

    Begin block 0x149
    prev=[0x142], succ=[]
    =================================
    0x149: v149(0x0) = CONST 
    0x14c: REVERT v149(0x0), v149(0x0)

    Begin block 0x14d
    prev=[0x142], succ=[0x39b]
    =================================
    0x14e: v14e(0x508c) = CONST 
    0x151: v151(0x39b) = CONST 
    0x154: JUMP v151(0x39b)

    Begin block 0x39b
    prev=[0x14d], succ=[0x508c]
    =================================
    0x39c: v39c(0x4) = CONST 
    0x39e: v39e = SLOAD v39c(0x4)
    0x39f: v39f(0x100) = CONST 
    0x3a3: v3a3 = DIV v39e, v39f(0x100)
    0x3a4: v3a4(0x1) = CONST 
    0x3a6: v3a6(0xa0) = CONST 
    0x3a8: v3a8(0x2) = CONST 
    0x3aa: v3aa(0x10000000000000000000000000000000000000000) = EXP v3a8(0x2), v3a6(0xa0)
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3aa(0x10000000000000000000000000000000000000000), v3a4(0x1)
    0x3ac: v3ac = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v3a3
    0x3ae: JUMP v14e(0x508c)

    Begin block 0x508c
    prev=[0x39b], succ=[]
    =================================
    0x508d: v508d(0x40) = CONST 
    0x508f: v508f = MLOAD v508d(0x40)
    0x5090: v5090(0x1) = CONST 
    0x5092: v5092(0xa0) = CONST 
    0x5094: v5094(0x2) = CONST 
    0x5096: v5096(0x10000000000000000000000000000000000000000) = EXP v5094(0x2), v5092(0xa0)
    0x5097: v5097(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5096(0x10000000000000000000000000000000000000000), v5090(0x1)
    0x509a: v509a = AND v3ac, v5097(0xffffffffffffffffffffffffffffffffffffffff)
    0x509c: MSTORE v508f, v509a
    0x509d: v509d(0x20) = CONST 
    0x509f: v509f = ADD v509d(0x20), v508f
    0x50a0: v50a0(0x40) = CONST 
    0x50a2: v50a2 = MLOAD v50a0(0x40)
    0x50a5: v50a5 = SUB v509f, v50a2
    0x50a7: RETURN v50a2, v50a5

}

function getBalance()() public {
    Begin block 0x171
    prev=[], succ=[0x178, 0x17c]
    =================================
    0x172: v172 = CALLVALUE 
    0x173: v173 = ISZERO v172
    0x174: v174(0x17c) = CONST 
    0x177: JUMPI v174(0x17c), v173

    Begin block 0x178
    prev=[0x171], succ=[]
    =================================
    0x178: v178(0x0) = CONST 
    0x17b: REVERT v178(0x0), v178(0x0)

    Begin block 0x17c
    prev=[0x171], succ=[0x3af]
    =================================
    0x17d: v17d(0x50c7) = CONST 
    0x180: v180(0x3af) = CONST 
    0x183: JUMP v180(0x3af)

    Begin block 0x3af
    prev=[0x17c], succ=[0x50c7]
    =================================
    0x3b0: v3b0(0x1) = CONST 
    0x3b2: v3b2(0xa0) = CONST 
    0x3b4: v3b4(0x2) = CONST 
    0x3b6: v3b6(0x10000000000000000000000000000000000000000) = EXP v3b4(0x2), v3b2(0xa0)
    0x3b7: v3b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b6(0x10000000000000000000000000000000000000000), v3b0(0x1)
    0x3b8: v3b8 = ADDRESS 
    0x3b9: v3b9 = AND v3b8, v3b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ba: v3ba = BALANCE v3b9
    0x3bc: JUMP v17d(0x50c7)

    Begin block 0x50c7
    prev=[0x3af], succ=[]
    =================================
    0x50c8: v50c8(0x40) = CONST 
    0x50ca: v50ca = MLOAD v50c8(0x40)
    0x50cd: MSTORE v50ca, v3ba
    0x50ce: v50ce(0x20) = CONST 
    0x50d0: v50d0 = ADD v50ce(0x20), v50ca
    0x50d1: v50d1(0x40) = CONST 
    0x50d3: v50d3 = MLOAD v50d1(0x40)
    0x50d6: v50d6 = SUB v50d0, v50d3
    0x50d8: RETURN v50d3, v50d6

}

function initialized()() public {
    Begin block 0x196
    prev=[], succ=[0x19d, 0x1a1]
    =================================
    0x197: v197 = CALLVALUE 
    0x198: v198 = ISZERO v197
    0x199: v199(0x1a1) = CONST 
    0x19c: JUMPI v199(0x1a1), v198

    Begin block 0x19d
    prev=[0x196], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

    Begin block 0x1a1
    prev=[0x196], succ=[0x3bd]
    =================================
    0x1a2: v1a2(0x1a9) = CONST 
    0x1a5: v1a5(0x3bd) = CONST 
    0x1a8: JUMP v1a5(0x3bd)

    Begin block 0x3bd
    prev=[0x1a1], succ=[0x1a9]
    =================================
    0x3be: v3be(0x4) = CONST 
    0x3c0: v3c0 = SLOAD v3be(0x4)
    0x3c1: v3c1(0xff) = CONST 
    0x3c3: v3c3 = AND v3c1(0xff), v3c0
    0x3c5: JUMP v1a2(0x1a9)

    Begin block 0x1a9
    prev=[0x3bd], succ=[]
    =================================
    0x1aa: v1aa(0x40) = CONST 
    0x1ac: v1ac = MLOAD v1aa(0x40)
    0x1ae: v1ae = ISZERO v3c3
    0x1af: v1af = ISZERO v1ae
    0x1b1: MSTORE v1ac, v1af
    0x1b2: v1b2(0x20) = CONST 
    0x1b4: v1b4 = ADD v1b2(0x20), v1ac
    0x1b5: v1b5(0x40) = CONST 
    0x1b7: v1b7 = MLOAD v1b5(0x40)
    0x1ba: v1ba = SUB v1b4, v1b7
    0x1bc: RETURN v1b7, v1ba

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x1bd
    prev=[], succ=[0x1c4, 0x1c8]
    =================================
    0x1be: v1be = CALLVALUE 
    0x1bf: v1bf = ISZERO v1be
    0x1c0: v1c0(0x1c8) = CONST 
    0x1c3: JUMPI v1c0(0x1c8), v1bf

    Begin block 0x1c4
    prev=[0x1bd], succ=[]
    =================================
    0x1c4: v1c4(0x0) = CONST 
    0x1c7: REVERT v1c4(0x0), v1c4(0x0)

    Begin block 0x1c8
    prev=[0x1bd], succ=[0x50f8]
    =================================
    0x1c9: v1c9(0x50f8) = CONST 
    0x1cc: v1cc(0x4) = CONST 
    0x1ce: v1ce = CALLDATALOAD v1cc(0x4)
    0x1cf: v1cf(0x24) = CONST 
    0x1d1: v1d1 = CALLDATALOAD v1cf(0x24)
    0x1d2: v1d2(0x44) = CONST 
    0x1d4: v1d4 = CALLDATALOAD v1d2(0x44)
    0x1d5: v1d5(0x3c6) = CONST 
    0x1d8: v1d8_0 = CALLPRIVATE v1d5(0x3c6), v1d4, v1d1, v1ce, v1c9(0x50f8)

    Begin block 0x50f8
    prev=[0x1c8], succ=[]
    =================================
    0x50f9: v50f9(0x40) = CONST 
    0x50fb: v50fb = MLOAD v50f9(0x40)
    0x50fe: MSTORE v50fb, v1d8_0
    0x50ff: v50ff(0x20) = CONST 
    0x5101: v5101 = ADD v50ff(0x20), v50fb
    0x5102: v5102(0x40) = CONST 
    0x5104: v5104 = MLOAD v5102(0x40)
    0x5107: v5107 = SUB v5101, v5104
    0x5109: RETURN v5104, v5107

}

function getFreeShrimp()() public {
    Begin block 0x1d9
    prev=[], succ=[0x1e0, 0x1e4]
    =================================
    0x1da: v1da = CALLVALUE 
    0x1db: v1db = ISZERO v1da
    0x1dc: v1dc(0x1e4) = CONST 
    0x1df: JUMPI v1dc(0x1e4), v1db

    Begin block 0x1e0
    prev=[0x1d9], succ=[]
    =================================
    0x1e0: v1e0(0x0) = CONST 
    0x1e3: REVERT v1e0(0x0), v1e0(0x0)

    Begin block 0x1e4
    prev=[0x1d9], succ=[0x413]
    =================================
    0x1e5: v1e5(0x5129) = CONST 
    0x1e8: v1e8(0x413) = CONST 
    0x1eb: JUMP v1e8(0x413)

    Begin block 0x413
    prev=[0x1e4], succ=[0x420, 0x424]
    =================================
    0x414: v414(0x4) = CONST 
    0x416: v416 = SLOAD v414(0x4)
    0x417: v417(0xff) = CONST 
    0x419: v419 = AND v417(0xff), v416
    0x41a: v41a = ISZERO v419
    0x41b: v41b = ISZERO v41a
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x413], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x413], succ=[0x443, 0x447]
    =================================
    0x425: v425(0x1) = CONST 
    0x427: v427(0xa0) = CONST 
    0x429: v429(0x2) = CONST 
    0x42b: v42b(0x10000000000000000000000000000000000000000) = EXP v429(0x2), v427(0xa0)
    0x42c: v42c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42b(0x10000000000000000000000000000000000000000), v425(0x1)
    0x42d: v42d = CALLER 
    0x42e: v42e = AND v42d, v42c(0xffffffffffffffffffffffffffffffffffffffff)
    0x42f: v42f(0x0) = CONST 
    0x433: MSTORE v42f(0x0), v42e
    0x434: v434(0x5) = CONST 
    0x436: v436(0x20) = CONST 
    0x438: MSTORE v436(0x20), v434(0x5)
    0x439: v439(0x40) = CONST 
    0x43c: v43c = SHA3 v42f(0x0), v439(0x40)
    0x43d: v43d = SLOAD v43c
    0x43e: v43e = ISZERO v43d
    0x43f: v43f(0x447) = CONST 
    0x442: JUMPI v43f(0x447), v43e

    Begin block 0x443
    prev=[0x424], succ=[]
    =================================
    0x443: v443(0x0) = CONST 
    0x446: REVERT v443(0x0), v443(0x0)

    Begin block 0x447
    prev=[0x424], succ=[0x5129]
    =================================
    0x448: v448(0x1) = CONST 
    0x44a: v44a(0xa0) = CONST 
    0x44c: v44c(0x2) = CONST 
    0x44e: v44e(0x10000000000000000000000000000000000000000) = EXP v44c(0x2), v44a(0xa0)
    0x44f: v44f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44e(0x10000000000000000000000000000000000000000), v448(0x1)
    0x450: v450 = CALLER 
    0x451: v451 = AND v450, v44f(0xffffffffffffffffffffffffffffffffffffffff)
    0x452: v452(0x0) = CONST 
    0x456: MSTORE v452(0x0), v451
    0x457: v457(0x7) = CONST 
    0x459: v459(0x20) = CONST 
    0x45d: MSTORE v459(0x20), v457(0x7)
    0x45e: v45e(0x40) = CONST 
    0x462: v462 = SHA3 v452(0x0), v45e(0x40)
    0x463: v463 = TIMESTAMP 
    0x465: SSTORE v462, v463
    0x466: v466(0x1) = CONST 
    0x468: v468 = SLOAD v466(0x1)
    0x469: v469(0x5) = CONST 
    0x46d: MSTORE v459(0x20), v469(0x5)
    0x470: v470 = SHA3 v452(0x0), v45e(0x40)
    0x471: SSTORE v470, v468
    0x472: JUMP v1e5(0x5129)

    Begin block 0x5129
    prev=[0x447], succ=[]
    =================================
    0x512a: STOP 

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x1ee
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ef: v1ef = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ee], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ee], succ=[0x514a]
    =================================
    0x1fa: v1fa(0x514a) = CONST 
    0x1fd: v1fd(0x4) = CONST 
    0x1ff: v1ff = CALLDATALOAD v1fd(0x4)
    0x200: v200(0x24) = CONST 
    0x202: v202 = CALLDATALOAD v200(0x24)
    0x203: v203(0x473) = CONST 
    0x206: v206_0 = CALLPRIVATE v203(0x473), v202, v1ff, v1fa(0x514a)

    Begin block 0x514a
    prev=[0x1f9], succ=[]
    =================================
    0x514b: v514b(0x40) = CONST 
    0x514d: v514d = MLOAD v514b(0x40)
    0x5150: MSTORE v514d, v206_0
    0x5151: v5151(0x20) = CONST 
    0x5153: v5153 = ADD v5151(0x20), v514d
    0x5154: v5154(0x40) = CONST 
    0x5156: v5156 = MLOAD v5154(0x40)
    0x5159: v5159 = SUB v5153, v5156
    0x515b: RETURN v5156, v5159

}

function marketEggs()() public {
    Begin block 0x207
    prev=[], succ=[0x20e, 0x212]
    =================================
    0x208: v208 = CALLVALUE 
    0x209: v209 = ISZERO v208
    0x20a: v20a(0x212) = CONST 
    0x20d: JUMPI v20a(0x212), v209

    Begin block 0x20e
    prev=[0x207], succ=[]
    =================================
    0x20e: v20e(0x0) = CONST 
    0x211: REVERT v20e(0x0), v20e(0x0)

    Begin block 0x212
    prev=[0x207], succ=[0x489]
    =================================
    0x213: v213(0x517b) = CONST 
    0x216: v216(0x489) = CONST 
    0x219: JUMP v216(0x489)

    Begin block 0x489
    prev=[0x212], succ=[0x517b]
    =================================
    0x48a: v48a(0x9) = CONST 
    0x48c: v48c = SLOAD v48a(0x9)
    0x48e: JUMP v213(0x517b)

    Begin block 0x517b
    prev=[0x489], succ=[]
    =================================
    0x517c: v517c(0x40) = CONST 
    0x517e: v517e = MLOAD v517c(0x40)
    0x5181: MSTORE v517e, v48c
    0x5182: v5182(0x20) = CONST 
    0x5184: v5184 = ADD v5182(0x20), v517e
    0x5185: v5185(0x40) = CONST 
    0x5187: v5187 = MLOAD v5185(0x40)
    0x518a: v518a = SUB v5184, v5187
    0x518c: RETURN v5187, v518a

}

function sellEggs()() public {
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
    prev=[0x21a], succ=[0x51ac]
    =================================
    0x226: v226(0x51ac) = CONST 
    0x229: v229(0x48f) = CONST 
    0x22c: CALLPRIVATE v229(0x48f), v226(0x51ac)

    Begin block 0x51ac
    prev=[0x225], succ=[]
    =================================
    0x51ad: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x22d
    prev=[], succ=[0x579]
    =================================
    0x22e: v22e(0x51cd) = CONST 
    0x231: v231(0x4) = CONST 
    0x233: v233 = CALLDATALOAD v231(0x4)
    0x234: v234(0x579) = CONST 
    0x237: JUMP v234(0x579)

    Begin block 0x579
    prev=[0x22d], succ=[0x582, 0x586]
    =================================
    0x57a: v57a(0x9) = CONST 
    0x57c: v57c = SLOAD v57a(0x9)
    0x57d: v57d = ISZERO v57c
    0x57e: v57e(0x586) = CONST 
    0x581: JUMPI v57e(0x586), v57d

    Begin block 0x582
    prev=[0x579], succ=[]
    =================================
    0x582: v582(0x0) = CONST 
    0x585: REVERT v582(0x0), v582(0x0)

    Begin block 0x586
    prev=[0x579], succ=[0x51cd]
    =================================
    0x587: v587(0x4) = CONST 
    0x58a: v58a = SLOAD v587(0x4)
    0x58b: v58b(0xff) = CONST 
    0x58d: v58d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v58b(0xff)
    0x58e: v58e = AND v58d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v58a
    0x58f: v58f(0x1) = CONST 
    0x591: v591 = OR v58f(0x1), v58e
    0x593: SSTORE v587(0x4), v591
    0x594: v594(0x9) = CONST 
    0x596: SSTORE v594(0x9), v233
    0x597: JUMP v22e(0x51cd)

    Begin block 0x51cd
    prev=[0x586], succ=[]
    =================================
    0x51ce: STOP 

}

function devFee(uint256)() public {
    Begin block 0x238
    prev=[], succ=[0x23f, 0x243]
    =================================
    0x239: v239 = CALLVALUE 
    0x23a: v23a = ISZERO v239
    0x23b: v23b(0x243) = CONST 
    0x23e: JUMPI v23b(0x243), v23a

    Begin block 0x23f
    prev=[0x238], succ=[]
    =================================
    0x23f: v23f(0x0) = CONST 
    0x242: REVERT v23f(0x0), v23f(0x0)

    Begin block 0x243
    prev=[0x238], succ=[0x51ee]
    =================================
    0x244: v244(0x51ee) = CONST 
    0x247: v247(0x4) = CONST 
    0x249: v249 = CALLDATALOAD v247(0x4)
    0x24a: v24a(0x598) = CONST 
    0x24d: v24d_0 = CALLPRIVATE v24a(0x598), v249, v244(0x51ee)

    Begin block 0x51ee
    prev=[0x243], succ=[]
    =================================
    0x51ef: v51ef(0x40) = CONST 
    0x51f1: v51f1 = MLOAD v51ef(0x40)
    0x51f4: MSTORE v51f1, v24d_0
    0x51f5: v51f5(0x20) = CONST 
    0x51f7: v51f7 = ADD v51f5(0x20), v51f1
    0x51f8: v51f8(0x40) = CONST 
    0x51fa: v51fa = MLOAD v51f8(0x40)
    0x51fd: v51fd = SUB v51f7, v51fa
    0x51ff: RETURN v51fa, v51fd

}

function hatchEggs(address)() public {
    Begin block 0x24e
    prev=[], succ=[0x255, 0x259]
    =================================
    0x24f: v24f = CALLVALUE 
    0x250: v250 = ISZERO v24f
    0x251: v251(0x259) = CONST 
    0x254: JUMPI v251(0x259), v250

    Begin block 0x255
    prev=[0x24e], succ=[]
    =================================
    0x255: v255(0x0) = CONST 
    0x258: REVERT v255(0x0), v255(0x0)

    Begin block 0x259
    prev=[0x24e], succ=[0x5b5]
    =================================
    0x25a: v25a(0x521f) = CONST 
    0x25d: v25d(0x1) = CONST 
    0x25f: v25f(0xa0) = CONST 
    0x261: v261(0x2) = CONST 
    0x263: v263(0x10000000000000000000000000000000000000000) = EXP v261(0x2), v25f(0xa0)
    0x264: v264(0xffffffffffffffffffffffffffffffffffffffff) = SUB v263(0x10000000000000000000000000000000000000000), v25d(0x1)
    0x265: v265(0x4) = CONST 
    0x267: v267 = CALLDATALOAD v265(0x4)
    0x268: v268 = AND v267, v264(0xffffffffffffffffffffffffffffffffffffffff)
    0x269: v269(0x5b5) = CONST 
    0x26c: JUMP v269(0x5b5)

    Begin block 0x5b5
    prev=[0x259], succ=[0x5c7, 0x5cb]
    =================================
    0x5b6: v5b6(0x4) = CONST 
    0x5b8: v5b8 = SLOAD v5b6(0x4)
    0x5b9: v5b9(0x0) = CONST 
    0x5be: v5be(0xff) = CONST 
    0x5c0: v5c0 = AND v5be(0xff), v5b8
    0x5c1: v5c1 = ISZERO v5c0
    0x5c2: v5c2 = ISZERO v5c1
    0x5c3: v5c3(0x5cb) = CONST 
    0x5c6: JUMPI v5c3(0x5cb), v5c2

    Begin block 0x5c7
    prev=[0x5b5], succ=[]
    =================================
    0x5c7: v5c7(0x0) = CONST 
    0x5ca: REVERT v5c7(0x0), v5c7(0x0)

    Begin block 0x5cb
    prev=[0x5b5], succ=[0x5ee, 0x60e]
    =================================
    0x5cc: v5cc(0x1) = CONST 
    0x5ce: v5ce(0xa0) = CONST 
    0x5d0: v5d0(0x2) = CONST 
    0x5d2: v5d2(0x10000000000000000000000000000000000000000) = EXP v5d0(0x2), v5ce(0xa0)
    0x5d3: v5d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d2(0x10000000000000000000000000000000000000000), v5cc(0x1)
    0x5d4: v5d4 = CALLER 
    0x5d6: v5d6 = AND v5d3(0xffffffffffffffffffffffffffffffffffffffff), v5d4
    0x5d7: v5d7(0x0) = CONST 
    0x5db: MSTORE v5d7(0x0), v5d6
    0x5dc: v5dc(0x8) = CONST 
    0x5de: v5de(0x20) = CONST 
    0x5e0: MSTORE v5de(0x20), v5dc(0x8)
    0x5e1: v5e1(0x40) = CONST 
    0x5e4: v5e4 = SHA3 v5d7(0x0), v5e1(0x40)
    0x5e5: v5e5 = SLOAD v5e4
    0x5e6: v5e6 = AND v5e5, v5d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e7: v5e7 = ISZERO v5e6
    0x5e9: v5e9 = ISZERO v5e7
    0x5ea: v5ea(0x60e) = CONST 
    0x5ed: JUMPI v5ea(0x60e), v5e9

    Begin block 0x5ee
    prev=[0x5cb], succ=[0x60e]
    =================================
    0x5ef: v5ef(0x1) = CONST 
    0x5f1: v5f1(0xa0) = CONST 
    0x5f3: v5f3(0x2) = CONST 
    0x5f5: v5f5(0x10000000000000000000000000000000000000000) = EXP v5f3(0x2), v5f1(0xa0)
    0x5f6: v5f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f5(0x10000000000000000000000000000000000000000), v5ef(0x1)
    0x5f7: v5f7 = CALLER 
    0x5f9: v5f9 = AND v5f6(0xffffffffffffffffffffffffffffffffffffffff), v5f7
    0x5fa: v5fa(0x0) = CONST 
    0x5fe: MSTORE v5fa(0x0), v5f9
    0x5ff: v5ff(0x8) = CONST 
    0x601: v601(0x20) = CONST 
    0x603: MSTORE v601(0x20), v5ff(0x8)
    0x604: v604(0x40) = CONST 
    0x607: v607 = SHA3 v5fa(0x0), v604(0x40)
    0x608: v608 = SLOAD v607
    0x60b: v60b = AND v5f6(0xffffffffffffffffffffffffffffffffffffffff), v608
    0x60c: v60c = EQ v60b, v5f9
    0x60d: v60d = ISZERO v60c
    0x1416: v1416(0x60e) = CONST 
    0x1436: JUMP v1416(0x60e)

    Begin block 0x60e
    prev=[0x5cb, 0x5ee], succ=[0x614, 0x650]
    =================================
    0x60e_0x0: v60e_0 = PHI v5e7, v60d
    0x60f: v60f = ISZERO v60e_0
    0x610: v610(0x650) = CONST 
    0x613: JUMPI v610(0x650), v60f

    Begin block 0x614
    prev=[0x60e], succ=[0x650]
    =================================
    0x614: v614 = CALLER 
    0x615: v615(0x1) = CONST 
    0x617: v617(0xa0) = CONST 
    0x619: v619(0x2) = CONST 
    0x61b: v61b(0x10000000000000000000000000000000000000000) = EXP v619(0x2), v617(0xa0)
    0x61c: v61c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61b(0x10000000000000000000000000000000000000000), v615(0x1)
    0x61f: v61f = AND v61c(0xffffffffffffffffffffffffffffffffffffffff), v614
    0x620: v620(0x0) = CONST 
    0x624: MSTORE v620(0x0), v61f
    0x625: v625(0x8) = CONST 
    0x627: v627(0x20) = CONST 
    0x629: MSTORE v627(0x20), v625(0x8)
    0x62a: v62a(0x40) = CONST 
    0x62d: v62d = SHA3 v620(0x0), v62a(0x40)
    0x62f: v62f = SLOAD v62d
    0x630: v630(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x645: v645(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v630(0xffffffffffffffffffffffffffffffffffffffff)
    0x646: v646 = AND v645(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v62f
    0x649: v649 = AND v268, v61c(0xffffffffffffffffffffffffffffffffffffffff)
    0x64d: v64d = OR v649, v646
    0x64f: SSTORE v62d, v64d
    0x1e16: v1e16(0x650) = CONST 
    0x1e36: JUMP v1e16(0x650)

    Begin block 0x650
    prev=[0x60e, 0x614], succ=[0x658]
    =================================
    0x651: v651(0x658) = CONST 
    0x654: v654(0x728) = CONST 
    0x657: v657_0 = CALLPRIVATE v654(0x728), v651(0x658)

    Begin block 0x658
    prev=[0x650], succ=[0x666]
    =================================
    0x65b: v65b(0x666) = CONST 
    0x65f: v65f(0x0) = CONST 
    0x661: v661 = SLOAD v65f(0x0)
    0x662: v662(0x99d) = CONST 
    0x665: v665_0 = CALLPRIVATE v662(0x99d), v661, v657_0, v65b(0x666)

    Begin block 0x666
    prev=[0x658], succ=[0x68c]
    =================================
    0x667: v667(0x1) = CONST 
    0x669: v669(0xa0) = CONST 
    0x66b: v66b(0x2) = CONST 
    0x66d: v66d(0x10000000000000000000000000000000000000000) = EXP v66b(0x2), v669(0xa0)
    0x66e: v66e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66d(0x10000000000000000000000000000000000000000), v667(0x1)
    0x66f: v66f = CALLER 
    0x670: v670 = AND v66f, v66e(0xffffffffffffffffffffffffffffffffffffffff)
    0x671: v671(0x0) = CONST 
    0x675: MSTORE v671(0x0), v670
    0x676: v676(0x5) = CONST 
    0x678: v678(0x20) = CONST 
    0x67a: MSTORE v678(0x20), v676(0x5)
    0x67b: v67b(0x40) = CONST 
    0x67e: v67e = SHA3 v671(0x0), v67b(0x40)
    0x67f: v67f = SLOAD v67e
    0x683: v683(0x68c) = CONST 
    0x688: v688(0x98e) = CONST 
    0x68b: v68b_0 = CALLPRIVATE v688(0x98e), v665_0, v67f, v683(0x68c)

    Begin block 0x68c
    prev=[0x666], succ=[0x553a]
    =================================
    0x68d: v68d(0x1) = CONST 
    0x68f: v68f(0xa0) = CONST 
    0x691: v691(0x2) = CONST 
    0x693: v693(0x10000000000000000000000000000000000000000) = EXP v691(0x2), v68f(0xa0)
    0x694: v694(0xffffffffffffffffffffffffffffffffffffffff) = SUB v693(0x10000000000000000000000000000000000000000), v68d(0x1)
    0x695: v695 = CALLER 
    0x697: v697 = AND v694(0xffffffffffffffffffffffffffffffffffffffff), v695
    0x698: v698(0x0) = CONST 
    0x69c: MSTORE v698(0x0), v697
    0x69d: v69d(0x5) = CONST 
    0x69f: v69f(0x20) = CONST 
    0x6a3: MSTORE v69f(0x20), v69d(0x5)
    0x6a4: v6a4(0x40) = CONST 
    0x6a8: v6a8 = SHA3 v698(0x0), v6a4(0x40)
    0x6ac: SSTORE v6a8, v68b_0
    0x6ad: v6ad(0x6) = CONST 
    0x6b1: MSTORE v69f(0x20), v6ad(0x6)
    0x6b4: v6b4 = SHA3 v698(0x0), v6a4(0x40)
    0x6b7: SSTORE v6b4, v698(0x0)
    0x6b8: v6b8(0x7) = CONST 
    0x6bb: MSTORE v69f(0x20), v6b8(0x7)
    0x6be: v6be = SHA3 v698(0x0), v6a4(0x40)
    0x6bf: v6bf = TIMESTAMP 
    0x6c1: SSTORE v6be, v6bf
    0x6c2: v6c2(0x8) = CONST 
    0x6c5: MSTORE v69f(0x20), v6c2(0x8)
    0x6c8: v6c8 = SHA3 v698(0x0), v6a4(0x40)
    0x6c9: v6c9 = SLOAD v6c8
    0x6cc: v6cc = AND v694(0xffffffffffffffffffffffffffffffffffffffff), v6c9
    0x6ce: MSTORE v698(0x0), v6cc
    0x6d2: MSTORE v69f(0x20), v6ad(0x6)
    0x6d6: v6d6 = SHA3 v698(0x0), v6a4(0x40)
    0x6d7: v6d7 = SLOAD v6d6
    0x6d8: v6d8(0x6e6) = CONST 
    0x6dc: v6dc(0x553a) = CONST 
    0x6e2: v6e2(0x99d) = CONST 
    0x6e5: v6e5_0 = CALLPRIVATE v6e2(0x99d), v69d(0x5), v657_0, v6dc(0x553a)

    Begin block 0x553a
    prev=[0x68c], succ=[0x6e6]
    =================================
    0x553b: v553b(0x98e) = CONST 
    0x553e: v553e_0 = CALLPRIVATE v553b(0x98e), v6e5_0, v6d7, v6d8(0x6e6)

    Begin block 0x6e6
    prev=[0x553a], succ=[0x555e]
    =================================
    0x6e7: v6e7(0x1) = CONST 
    0x6e9: v6e9(0xa0) = CONST 
    0x6eb: v6eb(0x2) = CONST 
    0x6ed: v6ed(0x10000000000000000000000000000000000000000) = EXP v6eb(0x2), v6e9(0xa0)
    0x6ee: v6ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ed(0x10000000000000000000000000000000000000000), v6e7(0x1)
    0x6ef: v6ef = CALLER 
    0x6f1: v6f1 = AND v6ee(0xffffffffffffffffffffffffffffffffffffffff), v6ef
    0x6f2: v6f2(0x0) = CONST 
    0x6f6: MSTORE v6f2(0x0), v6f1
    0x6f7: v6f7(0x8) = CONST 
    0x6f9: v6f9(0x20) = CONST 
    0x6fd: MSTORE v6f9(0x20), v6f7(0x8)
    0x6fe: v6fe(0x40) = CONST 
    0x702: v702 = SHA3 v6f2(0x0), v6fe(0x40)
    0x703: v703 = SLOAD v702
    0x706: v706 = AND v6ee(0xffffffffffffffffffffffffffffffffffffffff), v703
    0x708: MSTORE v6f2(0x0), v706
    0x709: v709(0x6) = CONST 
    0x70c: MSTORE v6f9(0x20), v709(0x6)
    0x70d: v70d = SHA3 v6f2(0x0), v6fe(0x40)
    0x70e: SSTORE v70d, v553e_0
    0x70f: v70f(0x9) = CONST 
    0x711: v711 = SLOAD v70f(0x9)
    0x712: v712(0x720) = CONST 
    0x716: v716(0x555e) = CONST 
    0x71a: v71a(0xa) = CONST 
    0x71c: v71c(0x99d) = CONST 
    0x71f: v71f_0 = CALLPRIVATE v71c(0x99d), v71a(0xa), v657_0, v716(0x555e)

    Begin block 0x555e
    prev=[0x6e6], succ=[0x720]
    =================================
    0x555f: v555f(0x98e) = CONST 
    0x5562: v5562_0 = CALLPRIVATE v555f(0x98e), v71f_0, v711, v712(0x720)

    Begin block 0x720
    prev=[0x555e], succ=[0x521f]
    =================================
    0x721: v721(0x9) = CONST 
    0x723: SSTORE v721(0x9), v5562_0
    0x727: JUMP v25a(0x521f)

    Begin block 0x521f
    prev=[0x720], succ=[]
    =================================
    0x5220: STOP 

}

function getMyEggs()() public {
    Begin block 0x26d
    prev=[], succ=[0x274, 0x278]
    =================================
    0x26e: v26e = CALLVALUE 
    0x26f: v26f = ISZERO v26e
    0x270: v270(0x278) = CONST 
    0x273: JUMPI v270(0x278), v26f

    Begin block 0x274
    prev=[0x26d], succ=[]
    =================================
    0x274: v274(0x0) = CONST 
    0x277: REVERT v274(0x0), v274(0x0)

    Begin block 0x278
    prev=[0x26d], succ=[0x5240]
    =================================
    0x279: v279(0x5240) = CONST 
    0x27c: v27c(0x728) = CONST 
    0x27f: v27f_0 = CALLPRIVATE v27c(0x728), v279(0x5240)

    Begin block 0x5240
    prev=[0x278], succ=[]
    =================================
    0x5241: v5241(0x40) = CONST 
    0x5243: v5243 = MLOAD v5241(0x40)
    0x5246: MSTORE v5243, v27f_0
    0x5247: v5247(0x20) = CONST 
    0x5249: v5249 = ADD v5247(0x20), v5243
    0x524a: v524a(0x40) = CONST 
    0x524c: v524c = MLOAD v524a(0x40)
    0x524f: v524f = SUB v5249, v524c
    0x5251: RETURN v524c, v524f

}

function lastHatch(address)() public {
    Begin block 0x280
    prev=[], succ=[0x287, 0x28b]
    =================================
    0x281: v281 = CALLVALUE 
    0x282: v282 = ISZERO v281
    0x283: v283(0x28b) = CONST 
    0x286: JUMPI v283(0x28b), v282

    Begin block 0x287
    prev=[0x280], succ=[]
    =================================
    0x287: v287(0x0) = CONST 
    0x28a: REVERT v287(0x0), v287(0x0)

    Begin block 0x28b
    prev=[0x280], succ=[0x761]
    =================================
    0x28c: v28c(0x5271) = CONST 
    0x28f: v28f(0x1) = CONST 
    0x291: v291(0xa0) = CONST 
    0x293: v293(0x2) = CONST 
    0x295: v295(0x10000000000000000000000000000000000000000) = EXP v293(0x2), v291(0xa0)
    0x296: v296(0xffffffffffffffffffffffffffffffffffffffff) = SUB v295(0x10000000000000000000000000000000000000000), v28f(0x1)
    0x297: v297(0x4) = CONST 
    0x299: v299 = CALLDATALOAD v297(0x4)
    0x29a: v29a = AND v299, v296(0xffffffffffffffffffffffffffffffffffffffff)
    0x29b: v29b(0x761) = CONST 
    0x29e: JUMP v29b(0x761)

    Begin block 0x761
    prev=[0x28b], succ=[0x5271]
    =================================
    0x762: v762(0x7) = CONST 
    0x764: v764(0x20) = CONST 
    0x766: MSTORE v764(0x20), v762(0x7)
    0x767: v767(0x0) = CONST 
    0x76b: MSTORE v767(0x0), v29a
    0x76c: v76c(0x40) = CONST 
    0x76f: v76f = SHA3 v767(0x0), v76c(0x40)
    0x770: v770 = SLOAD v76f
    0x772: JUMP v28c(0x5271)

    Begin block 0x5271
    prev=[0x761], succ=[]
    =================================
    0x5272: v5272(0x40) = CONST 
    0x5274: v5274 = MLOAD v5272(0x40)
    0x5277: MSTORE v5274, v770
    0x5278: v5278(0x20) = CONST 
    0x527a: v527a = ADD v5278(0x20), v5274
    0x527b: v527b(0x40) = CONST 
    0x527d: v527d = MLOAD v527b(0x40)
    0x5280: v5280 = SUB v527a, v527d
    0x5282: RETURN v527d, v5280

}

function buyEggs()() public {
    Begin block 0x29f
    prev=[], succ=[0x773]
    =================================
    0x2a0: v2a0(0x52a2) = CONST 
    0x2a3: v2a3(0x773) = CONST 
    0x2a6: JUMP v2a3(0x773)

    Begin block 0x773
    prev=[0x29f], succ=[0x783, 0x787]
    =================================
    0x774: v774(0x4) = CONST 
    0x776: v776 = SLOAD v774(0x4)
    0x777: v777(0x0) = CONST 
    0x77a: v77a(0xff) = CONST 
    0x77c: v77c = AND v77a(0xff), v776
    0x77d: v77d = ISZERO v77c
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x787) = CONST 
    0x782: JUMPI v77f(0x787), v77e

    Begin block 0x783
    prev=[0x773], succ=[]
    =================================
    0x783: v783(0x0) = CONST 
    0x786: REVERT v783(0x0), v783(0x0)

    Begin block 0x787
    prev=[0x773], succ=[0x79f]
    =================================
    0x788: v788(0x7a4) = CONST 
    0x78b: v78b = CALLVALUE 
    0x78c: v78c(0x79f) = CONST 
    0x78f: v78f = ADDRESS 
    0x790: v790(0x1) = CONST 
    0x792: v792(0xa0) = CONST 
    0x794: v794(0x2) = CONST 
    0x796: v796(0x10000000000000000000000000000000000000000) = EXP v794(0x2), v792(0xa0)
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = SUB v796(0x10000000000000000000000000000000000000000), v790(0x1)
    0x798: v798 = AND v797(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x799: v799 = BALANCE v798
    0x79a: v79a = CALLVALUE 
    0x79b: v79b(0x9b4) = CONST 
    0x79e: v79e_0 = CALLPRIVATE v79b(0x9b4), v79a, v799, v78c(0x79f)

    Begin block 0x79f
    prev=[0x787], succ=[0x7a4]
    =================================
    0x7a0: v7a0(0x473) = CONST 
    0x7a3: v7a3_0 = CALLPRIVATE v7a0(0x473), v79e_0, v78b, v788(0x7a4)

    Begin block 0x7a4
    prev=[0x79f], succ=[0x7b3]
    =================================
    0x7a7: v7a7(0x7b8) = CONST 
    0x7ab: v7ab(0x7b3) = CONST 
    0x7af: v7af(0x598) = CONST 
    0x7b2: v7b2_0 = CALLPRIVATE v7af(0x598), v7a3_0, v7ab(0x7b3)

    Begin block 0x7b3
    prev=[0x7a4], succ=[0x7b8]
    =================================
    0x7b4: v7b4(0x9b4) = CONST 
    0x7b7: v7b7_0 = CALLPRIVATE v7b4(0x9b4), v7b2_0, v7a3_0, v7a7(0x7b8)

    Begin block 0x7b8
    prev=[0x7b3], succ=[0x7d8]
    =================================
    0x7b9: v7b9(0x4) = CONST 
    0x7bb: v7bb = SLOAD v7b9(0x4)
    0x7bf: v7bf(0x100) = CONST 
    0x7c3: v7c3 = DIV v7bb, v7bf(0x100)
    0x7c4: v7c4(0x1) = CONST 
    0x7c6: v7c6(0xa0) = CONST 
    0x7c8: v7c8(0x2) = CONST 
    0x7ca: v7ca(0x10000000000000000000000000000000000000000) = EXP v7c8(0x2), v7c6(0xa0)
    0x7cb: v7cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ca(0x10000000000000000000000000000000000000000), v7c4(0x1)
    0x7cc: v7cc = AND v7cb(0xffffffffffffffffffffffffffffffffffffffff), v7c3
    0x7cd: v7cd(0x8fc) = CONST 
    0x7d0: v7d0(0x7d8) = CONST 
    0x7d3: v7d3 = CALLVALUE 
    0x7d4: v7d4(0x598) = CONST 
    0x7d7: v7d7_0 = CALLPRIVATE v7d4(0x598), v7d3, v7d0(0x7d8)

    Begin block 0x7d8
    prev=[0x7b8], succ=[0x7f9, 0x7fd]
    =================================
    0x7db: v7db = ISZERO v7d7_0
    0x7dc: v7dc = MUL v7db, v7cd(0x8fc)
    0x7de: v7de(0x40) = CONST 
    0x7e0: v7e0 = MLOAD v7de(0x40)
    0x7e1: v7e1(0x0) = CONST 
    0x7e3: v7e3(0x40) = CONST 
    0x7e5: v7e5 = MLOAD v7e3(0x40)
    0x7e8: v7e8 = SUB v7e0, v7e5
    0x7ed: v7ed = CALL v7dc, v7cc, v7d7_0, v7e5, v7e8, v7e5, v7e1(0x0)
    0x7f3: v7f3 = ISZERO v7ed
    0x7f4: v7f4 = ISZERO v7f3
    0x7f5: v7f5(0x7fd) = CONST 
    0x7f8: JUMPI v7f5(0x7fd), v7f4

    Begin block 0x7f9
    prev=[0x7d8], succ=[]
    =================================
    0x7f9: v7f9(0x0) = CONST 
    0x7fc: REVERT v7f9(0x0), v7f9(0x0)

    Begin block 0x7fd
    prev=[0x7d8], succ=[0x820]
    =================================
    0x7fe: v7fe(0x1) = CONST 
    0x800: v800(0xa0) = CONST 
    0x802: v802(0x2) = CONST 
    0x804: v804(0x10000000000000000000000000000000000000000) = EXP v802(0x2), v800(0xa0)
    0x805: v805(0xffffffffffffffffffffffffffffffffffffffff) = SUB v804(0x10000000000000000000000000000000000000000), v7fe(0x1)
    0x806: v806 = CALLER 
    0x807: v807 = AND v806, v805(0xffffffffffffffffffffffffffffffffffffffff)
    0x808: v808(0x0) = CONST 
    0x80c: MSTORE v808(0x0), v807
    0x80d: v80d(0x6) = CONST 
    0x80f: v80f(0x20) = CONST 
    0x811: MSTORE v80f(0x20), v80d(0x6)
    0x812: v812(0x40) = CONST 
    0x815: v815 = SHA3 v808(0x0), v812(0x40)
    0x816: v816 = SLOAD v815
    0x817: v817(0x820) = CONST 
    0x81c: v81c(0x98e) = CONST 
    0x81f: v81f_0 = CALLPRIVATE v81c(0x98e), v7b7_0, v816, v817(0x820)

    Begin block 0x820
    prev=[0x7fd], succ=[0x52a2]
    =================================
    0x821: v821(0x1) = CONST 
    0x823: v823(0xa0) = CONST 
    0x825: v825(0x2) = CONST 
    0x827: v827(0x10000000000000000000000000000000000000000) = EXP v825(0x2), v823(0xa0)
    0x828: v828(0xffffffffffffffffffffffffffffffffffffffff) = SUB v827(0x10000000000000000000000000000000000000000), v821(0x1)
    0x829: v829 = CALLER 
    0x82a: v82a = AND v829, v828(0xffffffffffffffffffffffffffffffffffffffff)
    0x82b: v82b(0x0) = CONST 
    0x82f: MSTORE v82b(0x0), v82a
    0x830: v830(0x6) = CONST 
    0x832: v832(0x20) = CONST 
    0x834: MSTORE v832(0x20), v830(0x6)
    0x835: v835(0x40) = CONST 
    0x838: v838 = SHA3 v82b(0x0), v835(0x40)
    0x839: SSTORE v838, v81f_0
    0x83b: JUMP v2a0(0x52a2)

    Begin block 0x52a2
    prev=[0x820], succ=[]
    =================================
    0x52a3: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x2a7
    prev=[], succ=[0x2ae, 0x2b2]
    =================================
    0x2a8: v2a8 = CALLVALUE 
    0x2a9: v2a9 = ISZERO v2a8
    0x2aa: v2aa(0x2b2) = CONST 
    0x2ad: JUMPI v2aa(0x2b2), v2a9

    Begin block 0x2ae
    prev=[0x2a7], succ=[]
    =================================
    0x2ae: v2ae(0x0) = CONST 
    0x2b1: REVERT v2ae(0x0), v2ae(0x0)

    Begin block 0x2b2
    prev=[0x2a7], succ=[0x83c]
    =================================
    0x2b3: v2b3(0x52c3) = CONST 
    0x2b6: v2b6(0x1) = CONST 
    0x2b8: v2b8(0xa0) = CONST 
    0x2ba: v2ba(0x2) = CONST 
    0x2bc: v2bc(0x10000000000000000000000000000000000000000) = EXP v2ba(0x2), v2b8(0xa0)
    0x2bd: v2bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bc(0x10000000000000000000000000000000000000000), v2b6(0x1)
    0x2be: v2be(0x4) = CONST 
    0x2c0: v2c0 = CALLDATALOAD v2be(0x4)
    0x2c1: v2c1 = AND v2c0, v2bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c2: v2c2(0x83c) = CONST 
    0x2c5: JUMP v2c2(0x83c)

    Begin block 0x83c
    prev=[0x2b2], succ=[0x52c3]
    =================================
    0x83d: v83d(0x6) = CONST 
    0x83f: v83f(0x20) = CONST 
    0x841: MSTORE v83f(0x20), v83d(0x6)
    0x842: v842(0x0) = CONST 
    0x846: MSTORE v842(0x0), v2c1
    0x847: v847(0x40) = CONST 
    0x84a: v84a = SHA3 v842(0x0), v847(0x40)
    0x84b: v84b = SLOAD v84a
    0x84d: JUMP v2b3(0x52c3)

    Begin block 0x52c3
    prev=[0x83c], succ=[]
    =================================
    0x52c4: v52c4(0x40) = CONST 
    0x52c6: v52c6 = MLOAD v52c4(0x40)
    0x52c9: MSTORE v52c6, v84b
    0x52ca: v52ca(0x20) = CONST 
    0x52cc: v52cc = ADD v52ca(0x20), v52c6
    0x52cd: v52cd(0x40) = CONST 
    0x52cf: v52cf = MLOAD v52cd(0x40)
    0x52d2: v52d2 = SUB v52cc, v52cf
    0x52d4: RETURN v52cf, v52d2

}

function EGGS_TO_HATCH_1SHRIMP()() public {
    Begin block 0x2c6
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c7: v2c7 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c7
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c6], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c6], succ=[0x84e]
    =================================
    0x2d2: v2d2(0x52f4) = CONST 
    0x2d5: v2d5(0x84e) = CONST 
    0x2d8: JUMP v2d5(0x84e)

    Begin block 0x84e
    prev=[0x2d1], succ=[0x52f4]
    =================================
    0x84f: v84f(0x0) = CONST 
    0x851: v851 = SLOAD v84f(0x0)
    0x853: JUMP v2d2(0x52f4)

    Begin block 0x52f4
    prev=[0x84e], succ=[]
    =================================
    0x52f5: v52f5(0x40) = CONST 
    0x52f7: v52f7 = MLOAD v52f5(0x40)
    0x52fa: MSTORE v52f7, v851
    0x52fb: v52fb(0x20) = CONST 
    0x52fd: v52fd = ADD v52fb(0x20), v52f7
    0x52fe: v52fe(0x40) = CONST 
    0x5300: v5300 = MLOAD v52fe(0x40)
    0x5303: v5303 = SUB v52fd, v5300
    0x5305: RETURN v5300, v5303

}

function MiningRigFarmer()() public {
    Begin block 0x2d9
    prev=[], succ=[0x2e0, 0x2e4]
    =================================
    0x2da: v2da = CALLVALUE 
    0x2db: v2db = ISZERO v2da
    0x2dc: v2dc(0x2e4) = CONST 
    0x2df: JUMPI v2dc(0x2e4), v2db

    Begin block 0x2e0
    prev=[0x2d9], succ=[]
    =================================
    0x2e0: v2e0(0x0) = CONST 
    0x2e3: REVERT v2e0(0x0), v2e0(0x0)

    Begin block 0x2e4
    prev=[0x2d9], succ=[0x854]
    =================================
    0x2e5: v2e5(0x5325) = CONST 
    0x2e8: v2e8(0x854) = CONST 
    0x2eb: JUMP v2e8(0x854)

    Begin block 0x854
    prev=[0x2e4], succ=[0x5325]
    =================================
    0x855: v855(0x4) = CONST 
    0x858: v858 = SLOAD v855(0x4)
    0x859: v859(0xffffffffffffffffffffffffffffffffffffffff00) = CONST 
    0x86f: v86f(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v859(0xffffffffffffffffffffffffffffffffffffffff00)
    0x870: v870 = AND v86f(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v858
    0x871: v871(0x100) = CONST 
    0x874: v874 = CALLER 
    0x875: v875(0x1) = CONST 
    0x877: v877(0xa0) = CONST 
    0x879: v879(0x2) = CONST 
    0x87b: v87b(0x10000000000000000000000000000000000000000) = EXP v879(0x2), v877(0xa0)
    0x87c: v87c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v87b(0x10000000000000000000000000000000000000000), v875(0x1)
    0x87d: v87d = AND v87c(0xffffffffffffffffffffffffffffffffffffffff), v874
    0x87e: v87e = MUL v87d, v871(0x100)
    0x87f: v87f = OR v87e, v870
    0x881: SSTORE v855(0x4), v87f
    0x882: JUMP v2e5(0x5325)

    Begin block 0x5325
    prev=[0x854], succ=[]
    =================================
    0x5326: STOP 

}

function hatcheryShrimp(address)() public {
    Begin block 0x2ec
    prev=[], succ=[0x2f3, 0x2f7]
    =================================
    0x2ed: v2ed = CALLVALUE 
    0x2ee: v2ee = ISZERO v2ed
    0x2ef: v2ef(0x2f7) = CONST 
    0x2f2: JUMPI v2ef(0x2f7), v2ee

    Begin block 0x2f3
    prev=[0x2ec], succ=[]
    =================================
    0x2f3: v2f3(0x0) = CONST 
    0x2f6: REVERT v2f3(0x0), v2f3(0x0)

    Begin block 0x2f7
    prev=[0x2ec], succ=[0x883]
    =================================
    0x2f8: v2f8(0x5346) = CONST 
    0x2fb: v2fb(0x1) = CONST 
    0x2fd: v2fd(0xa0) = CONST 
    0x2ff: v2ff(0x2) = CONST 
    0x301: v301(0x10000000000000000000000000000000000000000) = EXP v2ff(0x2), v2fd(0xa0)
    0x302: v302(0xffffffffffffffffffffffffffffffffffffffff) = SUB v301(0x10000000000000000000000000000000000000000), v2fb(0x1)
    0x303: v303(0x4) = CONST 
    0x305: v305 = CALLDATALOAD v303(0x4)
    0x306: v306 = AND v305, v302(0xffffffffffffffffffffffffffffffffffffffff)
    0x307: v307(0x883) = CONST 
    0x30a: JUMP v307(0x883)

    Begin block 0x883
    prev=[0x2f7], succ=[0x5346]
    =================================
    0x884: v884(0x5) = CONST 
    0x886: v886(0x20) = CONST 
    0x888: MSTORE v886(0x20), v884(0x5)
    0x889: v889(0x0) = CONST 
    0x88d: MSTORE v889(0x0), v306
    0x88e: v88e(0x40) = CONST 
    0x891: v891 = SHA3 v889(0x0), v88e(0x40)
    0x892: v892 = SLOAD v891
    0x894: JUMP v2f8(0x5346)

    Begin block 0x5346
    prev=[0x883], succ=[]
    =================================
    0x5347: v5347(0x40) = CONST 
    0x5349: v5349 = MLOAD v5347(0x40)
    0x534c: MSTORE v5349, v892
    0x534d: v534d(0x20) = CONST 
    0x534f: v534f = ADD v534d(0x20), v5349
    0x5350: v5350(0x40) = CONST 
    0x5352: v5352 = MLOAD v5350(0x40)
    0x5355: v5355 = SUB v534f, v5352
    0x5357: RETURN v5352, v5355

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x30b
    prev=[], succ=[0x312, 0x316]
    =================================
    0x30c: v30c = CALLVALUE 
    0x30d: v30d = ISZERO v30c
    0x30e: v30e(0x316) = CONST 
    0x311: JUMPI v30e(0x316), v30d

    Begin block 0x312
    prev=[0x30b], succ=[]
    =================================
    0x312: v312(0x0) = CONST 
    0x315: REVERT v312(0x0), v312(0x0)

    Begin block 0x316
    prev=[0x30b], succ=[0x5377]
    =================================
    0x317: v317(0x5377) = CONST 
    0x31a: v31a(0x4) = CONST 
    0x31c: v31c = CALLDATALOAD v31a(0x4)
    0x31d: v31d(0x895) = CONST 
    0x320: v320_0 = CALLPRIVATE v31d(0x895), v31c, v317(0x5377)

    Begin block 0x5377
    prev=[0x316], succ=[]
    =================================
    0x5378: v5378(0x40) = CONST 
    0x537a: v537a = MLOAD v5378(0x40)
    0x537d: MSTORE v537a, v320_0
    0x537e: v537e(0x20) = CONST 
    0x5380: v5380 = ADD v537e(0x20), v537a
    0x5381: v5381(0x40) = CONST 
    0x5383: v5383 = MLOAD v5381(0x40)
    0x5386: v5386 = SUB v5380, v5383
    0x5388: RETURN v5383, v5386

}

function calculateEggSell(uint256)() public {
    Begin block 0x321
    prev=[], succ=[0x328, 0x32c]
    =================================
    0x322: v322 = CALLVALUE 
    0x323: v323 = ISZERO v322
    0x324: v324(0x32c) = CONST 
    0x327: JUMPI v324(0x32c), v323

    Begin block 0x328
    prev=[0x321], succ=[]
    =================================
    0x328: v328(0x0) = CONST 
    0x32b: REVERT v328(0x0), v328(0x0)

    Begin block 0x32c
    prev=[0x321], succ=[0x53a8]
    =================================
    0x32d: v32d(0x53a8) = CONST 
    0x330: v330(0x4) = CONST 
    0x332: v332 = CALLDATALOAD v330(0x4)
    0x333: v333(0x8ab) = CONST 
    0x336: v336_0 = CALLPRIVATE v333(0x8ab), v332, v32d(0x53a8)

    Begin block 0x53a8
    prev=[0x32c], succ=[]
    =================================
    0x53a9: v53a9(0x40) = CONST 
    0x53ab: v53ab = MLOAD v53a9(0x40)
    0x53ae: MSTORE v53ab, v336_0
    0x53af: v53af(0x20) = CONST 
    0x53b1: v53b1 = ADD v53af(0x20), v53ab
    0x53b2: v53b2(0x40) = CONST 
    0x53b4: v53b4 = MLOAD v53b2(0x40)
    0x53b7: v53b7 = SUB v53b1, v53b4
    0x53b9: RETURN v53b4, v53b7

}

function referrals(address)() public {
    Begin block 0x337
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x338: v338 = CALLVALUE 
    0x339: v339 = ISZERO v338
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x337], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x337], succ=[0x8c4]
    =================================
    0x343: v343(0x53d9) = CONST 
    0x346: v346(0x1) = CONST 
    0x348: v348(0xa0) = CONST 
    0x34a: v34a(0x2) = CONST 
    0x34c: v34c(0x10000000000000000000000000000000000000000) = EXP v34a(0x2), v348(0xa0)
    0x34d: v34d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34c(0x10000000000000000000000000000000000000000), v346(0x1)
    0x34e: v34e(0x4) = CONST 
    0x350: v350 = CALLDATALOAD v34e(0x4)
    0x351: v351 = AND v350, v34d(0xffffffffffffffffffffffffffffffffffffffff)
    0x352: v352(0x8c4) = CONST 
    0x355: JUMP v352(0x8c4)

    Begin block 0x8c4
    prev=[0x342], succ=[0x53d9]
    =================================
    0x8c5: v8c5(0x8) = CONST 
    0x8c7: v8c7(0x20) = CONST 
    0x8c9: MSTORE v8c7(0x20), v8c5(0x8)
    0x8ca: v8ca(0x0) = CONST 
    0x8ce: MSTORE v8ca(0x0), v351
    0x8cf: v8cf(0x40) = CONST 
    0x8d2: v8d2 = SHA3 v8ca(0x0), v8cf(0x40)
    0x8d3: v8d3 = SLOAD v8d2
    0x8d4: v8d4(0x1) = CONST 
    0x8d6: v8d6(0xa0) = CONST 
    0x8d8: v8d8(0x2) = CONST 
    0x8da: v8da(0x10000000000000000000000000000000000000000) = EXP v8d8(0x2), v8d6(0xa0)
    0x8db: v8db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8da(0x10000000000000000000000000000000000000000), v8d4(0x1)
    0x8dc: v8dc = AND v8db(0xffffffffffffffffffffffffffffffffffffffff), v8d3
    0x8de: JUMP v343(0x53d9)

    Begin block 0x53d9
    prev=[0x8c4], succ=[]
    =================================
    0x53da: v53da(0x40) = CONST 
    0x53dc: v53dc = MLOAD v53da(0x40)
    0x53dd: v53dd(0x1) = CONST 
    0x53df: v53df(0xa0) = CONST 
    0x53e1: v53e1(0x2) = CONST 
    0x53e3: v53e3(0x10000000000000000000000000000000000000000) = EXP v53e1(0x2), v53df(0xa0)
    0x53e4: v53e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53e3(0x10000000000000000000000000000000000000000), v53dd(0x1)
    0x53e7: v53e7 = AND v8dc, v53e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x53e9: MSTORE v53dc, v53e7
    0x53ea: v53ea(0x20) = CONST 
    0x53ec: v53ec = ADD v53ea(0x20), v53dc
    0x53ed: v53ed(0x40) = CONST 
    0x53ef: v53ef = MLOAD v53ed(0x40)
    0x53f2: v53f2 = SUB v53ec, v53ef
    0x53f4: RETURN v53ef, v53f2

}

function getMyShrimp()() public {
    Begin block 0x356
    prev=[], succ=[0x35d, 0x361]
    =================================
    0x357: v357 = CALLVALUE 
    0x358: v358 = ISZERO v357
    0x359: v359(0x361) = CONST 
    0x35c: JUMPI v359(0x361), v358

    Begin block 0x35d
    prev=[0x356], succ=[]
    =================================
    0x35d: v35d(0x0) = CONST 
    0x360: REVERT v35d(0x0), v35d(0x0)

    Begin block 0x361
    prev=[0x356], succ=[0x8df]
    =================================
    0x362: v362(0x5414) = CONST 
    0x365: v365(0x8df) = CONST 
    0x368: JUMP v365(0x8df)

    Begin block 0x8df
    prev=[0x361], succ=[0x5414]
    =================================
    0x8e0: v8e0(0x1) = CONST 
    0x8e2: v8e2(0xa0) = CONST 
    0x8e4: v8e4(0x2) = CONST 
    0x8e6: v8e6(0x10000000000000000000000000000000000000000) = EXP v8e4(0x2), v8e2(0xa0)
    0x8e7: v8e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e6(0x10000000000000000000000000000000000000000), v8e0(0x1)
    0x8e8: v8e8 = CALLER 
    0x8e9: v8e9 = AND v8e8, v8e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x8ea: v8ea(0x0) = CONST 
    0x8ee: MSTORE v8ea(0x0), v8e9
    0x8ef: v8ef(0x5) = CONST 
    0x8f1: v8f1(0x20) = CONST 
    0x8f3: MSTORE v8f1(0x20), v8ef(0x5)
    0x8f4: v8f4(0x40) = CONST 
    0x8f7: v8f7 = SHA3 v8ea(0x0), v8f4(0x40)
    0x8f8: v8f8 = SLOAD v8f7
    0x8fa: JUMP v362(0x5414)

    Begin block 0x5414
    prev=[0x8df], succ=[]
    =================================
    0x5415: v5415(0x40) = CONST 
    0x5417: v5417 = MLOAD v5415(0x40)
    0x541a: MSTORE v5417, v8f8
    0x541b: v541b(0x20) = CONST 
    0x541d: v541d = ADD v541b(0x20), v5417
    0x541e: v541e(0x40) = CONST 
    0x5420: v5420 = MLOAD v541e(0x40)
    0x5423: v5423 = SUB v541d, v5420
    0x5425: RETURN v5420, v5423

}

function getEggsSinceLastHatch(address)() public {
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
    prev=[0x369], succ=[0x5445]
    =================================
    0x375: v375(0x5445) = CONST 
    0x378: v378(0x1) = CONST 
    0x37a: v37a(0xa0) = CONST 
    0x37c: v37c(0x2) = CONST 
    0x37e: v37e(0x10000000000000000000000000000000000000000) = EXP v37c(0x2), v37a(0xa0)
    0x37f: v37f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37e(0x10000000000000000000000000000000000000000), v378(0x1)
    0x380: v380(0x4) = CONST 
    0x382: v382 = CALLDATALOAD v380(0x4)
    0x383: v383 = AND v382, v37f(0xffffffffffffffffffffffffffffffffffffffff)
    0x384: v384(0x8fb) = CONST 
    0x387: v387_0 = CALLPRIVATE v384(0x8fb), v383, v375(0x5445)

    Begin block 0x5445
    prev=[0x374], succ=[]
    =================================
    0x5446: v5446(0x40) = CONST 
    0x5448: v5448 = MLOAD v5446(0x40)
    0x544b: MSTORE v5448, v387_0
    0x544c: v544c(0x20) = CONST 
    0x544e: v544e = ADD v544c(0x20), v5448
    0x544f: v544f(0x40) = CONST 
    0x5451: v5451 = MLOAD v544f(0x40)
    0x5454: v5454 = SUB v544e, v5451
    0x5456: RETURN v5451, v5454

}

function STARTING_SHRIMP()() public {
    Begin block 0x388
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x389: v389 = CALLVALUE 
    0x38a: v38a = ISZERO v389
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x388], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x388], succ=[0x952]
    =================================
    0x394: v394(0x5476) = CONST 
    0x397: v397(0x952) = CONST 
    0x39a: JUMP v397(0x952)

    Begin block 0x952
    prev=[0x393], succ=[0x5476]
    =================================
    0x953: v953(0x1) = CONST 
    0x955: v955 = SLOAD v953(0x1)
    0x957: JUMP v394(0x5476)

    Begin block 0x5476
    prev=[0x952], succ=[]
    =================================
    0x5477: v5477(0x40) = CONST 
    0x5479: v5479 = MLOAD v5477(0x40)
    0x547c: MSTORE v5479, v955
    0x547d: v547d(0x20) = CONST 
    0x547f: v547f = ADD v547d(0x20), v5479
    0x5480: v5480(0x40) = CONST 
    0x5482: v5482 = MLOAD v5480(0x40)
    0x5485: v5485 = SUB v547f, v5482
    0x5487: RETURN v5482, v5485

}

function 0x3c6(v3c6arg0, v3c6arg1, v3c6arg2, v3c6arg3) private {
    Begin block 0x3c6
    prev=[], succ=[0x3d7]
    =================================
    0x3c7: v3c7(0x0) = CONST 
    0x3c9: v3c9(0x40b) = CONST 
    0x3cc: v3cc(0x3d7) = CONST 
    0x3cf: v3cf(0x2) = CONST 
    0x3d1: v3d1 = SLOAD v3cf(0x2)
    0x3d3: v3d3(0x958) = CONST 
    0x3d6: v3d6_0 = CALLPRIVATE v3d3(0x958), v3c6arg0, v3d1, v3cc(0x3d7)

    Begin block 0x3d7
    prev=[0x3c6], succ=[0x3ef]
    =================================
    0x3d8: v3d8(0x406) = CONST 
    0x3db: v3db(0x3) = CONST 
    0x3dd: v3dd = SLOAD v3db(0x3)
    0x3de: v3de(0x54a7) = CONST 
    0x3e1: v3e1(0x400) = CONST 
    0x3e4: v3e4(0x3ef) = CONST 
    0x3e7: v3e7(0x2) = CONST 
    0x3e9: v3e9 = SLOAD v3e7(0x2)
    0x3eb: v3eb(0x958) = CONST 
    0x3ee: v3ee_0 = CALLPRIVATE v3eb(0x958), v3c6arg1, v3e9, v3e4(0x3ef)

    Begin block 0x3ef
    prev=[0x3d7], succ=[0x54cb]
    =================================
    0x3f0: v3f0(0x54cb) = CONST 
    0x3f3: v3f3(0x3) = CONST 
    0x3f5: v3f5 = SLOAD v3f3(0x3)
    0x3f7: v3f7(0x958) = CONST 
    0x3fa: v3fa_0 = CALLPRIVATE v3f7(0x958), v3c6arg2, v3f5, v3f0(0x54cb)

    Begin block 0x54cb
    prev=[0x3ef], succ=[0x400]
    =================================
    0x54cc: v54cc(0x98e) = CONST 
    0x54cf: v54cf_0 = CALLPRIVATE v54cc(0x98e), v3fa_0, v3ee_0, v3e1(0x400)

    Begin block 0x400
    prev=[0x54cb], succ=[0x54a7]
    =================================
    0x402: v402(0x99d) = CONST 
    0x405: v405_0 = CALLPRIVATE v402(0x99d), v3c6arg2, v54cf_0, v3de(0x54a7)

    Begin block 0x54a7
    prev=[0x400], succ=[0x406]
    =================================
    0x54a8: v54a8(0x98e) = CONST 
    0x54ab: v54ab_0 = CALLPRIVATE v54a8(0x98e), v405_0, v3dd, v3d8(0x406)

    Begin block 0x406
    prev=[0x54a7], succ=[0x40b]
    =================================
    0x407: v407(0x99d) = CONST 
    0x40a: v40a_0 = CALLPRIVATE v407(0x99d), v54ab_0, v3d6_0, v3c9(0x40b)

    Begin block 0x40b
    prev=[0x406], succ=[]
    =================================
    0x412: RETURNPRIVATE v3c6arg3, v40a_0

}

function 0x473(v473arg0, v473arg1, v473arg2) private {
    Begin block 0x473
    prev=[], succ=[0x54ef]
    =================================
    0x474: v474(0x0) = CONST 
    0x476: v476(0x54ef) = CONST 
    0x47b: v47b(0x9) = CONST 
    0x47d: v47d = SLOAD v47b(0x9)
    0x47e: v47e(0x3c6) = CONST 
    0x481: v481_0 = CALLPRIVATE v47e(0x3c6), v47d, v473arg0, v473arg1, v476(0x54ef)

    Begin block 0x54ef
    prev=[0x473], succ=[]
    =================================
    0x54f5: RETURNPRIVATE v473arg2, v481_0

}

function 0x48f(v48farg0) private {
    Begin block 0x48f
    prev=[], succ=[0x4a3, 0x4a7]
    =================================
    0x490: v490(0x4) = CONST 
    0x492: v492 = SLOAD v490(0x4)
    0x493: v493(0x0) = CONST 
    0x49a: v49a(0xff) = CONST 
    0x49c: v49c = AND v49a(0xff), v492
    0x49d: v49d = ISZERO v49c
    0x49e: v49e = ISZERO v49d
    0x49f: v49f(0x4a7) = CONST 
    0x4a2: JUMPI v49f(0x4a7), v49e

    Begin block 0x4a3
    prev=[0x48f], succ=[]
    =================================
    0x4a3: v4a3(0x0) = CONST 
    0x4a6: REVERT v4a3(0x0), v4a3(0x0)

    Begin block 0x4a7
    prev=[0x48f], succ=[0x4af]
    =================================
    0x4a8: v4a8(0x4af) = CONST 
    0x4ab: v4ab(0x728) = CONST 
    0x4ae: v4ae_0 = CALLPRIVATE v4ab(0x728), v4a8(0x4af)

    Begin block 0x4af
    prev=[0x4a7], succ=[0x4ba]
    =================================
    0x4b2: v4b2(0x4ba) = CONST 
    0x4b6: v4b6(0x8ab) = CONST 
    0x4b9: v4b9_0 = CALLPRIVATE v4b6(0x8ab), v4ae_0, v4b2(0x4ba)

    Begin block 0x4ba
    prev=[0x4af], succ=[0x4c5]
    =================================
    0x4bd: v4bd(0x4c5) = CONST 
    0x4c1: v4c1(0x598) = CONST 
    0x4c4: v4c4_0 = CALLPRIVATE v4c1(0x598), v4b9_0, v4bd(0x4c5)

    Begin block 0x4c5
    prev=[0x4ba], succ=[0x4fd]
    =================================
    0x4c6: v4c6(0x1) = CONST 
    0x4c8: v4c8(0xa0) = CONST 
    0x4ca: v4ca(0x2) = CONST 
    0x4cc: v4cc(0x10000000000000000000000000000000000000000) = EXP v4ca(0x2), v4c8(0xa0)
    0x4cd: v4cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4cc(0x10000000000000000000000000000000000000000), v4c6(0x1)
    0x4ce: v4ce = CALLER 
    0x4cf: v4cf = AND v4ce, v4cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d0: v4d0(0x0) = CONST 
    0x4d4: MSTORE v4d0(0x0), v4cf
    0x4d5: v4d5(0x6) = CONST 
    0x4d7: v4d7(0x20) = CONST 
    0x4db: MSTORE v4d7(0x20), v4d5(0x6)
    0x4dc: v4dc(0x40) = CONST 
    0x4e0: v4e0 = SHA3 v4d0(0x0), v4dc(0x40)
    0x4e3: SSTORE v4e0, v4d0(0x0)
    0x4e4: v4e4(0x7) = CONST 
    0x4e8: MSTORE v4d7(0x20), v4e4(0x7)
    0x4ea: v4ea = SHA3 v4d0(0x0), v4dc(0x40)
    0x4eb: v4eb = TIMESTAMP 
    0x4ed: SSTORE v4ea, v4eb
    0x4ee: v4ee(0x9) = CONST 
    0x4f0: v4f0 = SLOAD v4ee(0x9)
    0x4f4: v4f4(0x4fd) = CONST 
    0x4f9: v4f9(0x98e) = CONST 
    0x4fc: v4fc_0 = CALLPRIVATE v4f9(0x98e), v4ae_0, v4f0, v4f4(0x4fd)

    Begin block 0x4fd
    prev=[0x4c5], succ=[0x534, 0x538]
    =================================
    0x4fe: v4fe(0x9) = CONST 
    0x500: SSTORE v4fe(0x9), v4fc_0
    0x501: v501(0x4) = CONST 
    0x503: v503 = SLOAD v501(0x4)
    0x504: v504(0x100) = CONST 
    0x508: v508 = DIV v503, v504(0x100)
    0x509: v509(0x1) = CONST 
    0x50b: v50b(0xa0) = CONST 
    0x50d: v50d(0x2) = CONST 
    0x50f: v50f(0x10000000000000000000000000000000000000000) = EXP v50d(0x2), v50b(0xa0)
    0x510: v510(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50f(0x10000000000000000000000000000000000000000), v509(0x1)
    0x511: v511 = AND v510(0xffffffffffffffffffffffffffffffffffffffff), v508
    0x512: v512(0x8fc) = CONST 
    0x516: v516 = ISZERO v4c4_0
    0x517: v517 = MUL v516, v512(0x8fc)
    0x519: v519(0x40) = CONST 
    0x51b: v51b = MLOAD v519(0x40)
    0x51c: v51c(0x0) = CONST 
    0x51e: v51e(0x40) = CONST 
    0x520: v520 = MLOAD v51e(0x40)
    0x523: v523 = SUB v51b, v520
    0x528: v528 = CALL v517, v511, v4c4_0, v520, v523, v520, v51c(0x0)
    0x52e: v52e = ISZERO v528
    0x52f: v52f = ISZERO v52e
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x4fd], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x4fd], succ=[0x54f]
    =================================
    0x539: v539 = CALLER 
    0x53a: v53a(0x1) = CONST 
    0x53c: v53c(0xa0) = CONST 
    0x53e: v53e(0x2) = CONST 
    0x540: v540(0x10000000000000000000000000000000000000000) = EXP v53e(0x2), v53c(0xa0)
    0x541: v541(0xffffffffffffffffffffffffffffffffffffffff) = SUB v540(0x10000000000000000000000000000000000000000), v53a(0x1)
    0x542: v542 = AND v541(0xffffffffffffffffffffffffffffffffffffffff), v539
    0x543: v543(0x8fc) = CONST 
    0x546: v546(0x54f) = CONST 
    0x54b: v54b(0x9b4) = CONST 
    0x54e: v54e_0 = CALLPRIVATE v54b(0x9b4), v4c4_0, v4b9_0, v546(0x54f)

    Begin block 0x54f
    prev=[0x538], succ=[0x570, 0x574]
    =================================
    0x552: v552 = ISZERO v54e_0
    0x553: v553 = MUL v552, v543(0x8fc)
    0x555: v555(0x40) = CONST 
    0x557: v557 = MLOAD v555(0x40)
    0x558: v558(0x0) = CONST 
    0x55a: v55a(0x40) = CONST 
    0x55c: v55c = MLOAD v55a(0x40)
    0x55f: v55f = SUB v557, v55c
    0x564: v564 = CALL v553, v542, v54e_0, v55c, v55f, v55c, v558(0x0)
    0x56a: v56a = ISZERO v564
    0x56b: v56b = ISZERO v56a
    0x56c: v56c(0x574) = CONST 
    0x56f: JUMPI v56c(0x574), v56b

    Begin block 0x570
    prev=[0x54f], succ=[]
    =================================
    0x570: v570(0x0) = CONST 
    0x573: REVERT v570(0x0), v570(0x0)

    Begin block 0x574
    prev=[0x54f], succ=[]
    =================================
    0x578: RETURNPRIVATE v48farg0

}

function 0x598(v598arg0, v598arg1) private {
    Begin block 0x598
    prev=[], succ=[0x5a8]
    =================================
    0x599: v599(0x0) = CONST 
    0x59b: v59b(0x5515) = CONST 
    0x59e: v59e(0x5a8) = CONST 
    0x5a2: v5a2(0x4) = CONST 
    0x5a4: v5a4(0x958) = CONST 
    0x5a7: v5a7_0 = CALLPRIVATE v5a4(0x958), v5a2(0x4), v598arg0, v59e(0x5a8)

    Begin block 0x5a8
    prev=[0x598], succ=[0x5515]
    =================================
    0x5a9: v5a9(0x64) = CONST 
    0x5ab: v5ab(0x99d) = CONST 
    0x5ae: v5ae_0 = CALLPRIVATE v5ab(0x99d), v5a9(0x64), v5a7_0, v59b(0x5515)

    Begin block 0x5515
    prev=[0x5a8], succ=[]
    =================================
    0x551a: RETURNPRIVATE v598arg1, v5ae_0

}

function 0x728(v728arg0) private {
    Begin block 0x728
    prev=[], succ=[0x5582]
    =================================
    0x729: v729(0x0) = CONST 
    0x72b: v72b(0x75c) = CONST 
    0x72e: v72e(0x6) = CONST 
    0x730: v730(0x0) = CONST 
    0x732: v732 = CALLER 
    0x733: v733(0x1) = CONST 
    0x735: v735(0xa0) = CONST 
    0x737: v737(0x2) = CONST 
    0x739: v739(0x10000000000000000000000000000000000000000) = EXP v737(0x2), v735(0xa0)
    0x73a: v73a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v739(0x10000000000000000000000000000000000000000), v733(0x1)
    0x73b: v73b = AND v73a(0xffffffffffffffffffffffffffffffffffffffff), v732
    0x73c: v73c(0x1) = CONST 
    0x73e: v73e(0xa0) = CONST 
    0x740: v740(0x2) = CONST 
    0x742: v742(0x10000000000000000000000000000000000000000) = EXP v740(0x2), v73e(0xa0)
    0x743: v743(0xffffffffffffffffffffffffffffffffffffffff) = SUB v742(0x10000000000000000000000000000000000000000), v73c(0x1)
    0x744: v744 = AND v743(0xffffffffffffffffffffffffffffffffffffffff), v73b
    0x746: MSTORE v730(0x0), v744
    0x747: v747(0x20) = CONST 
    0x749: v749(0x20) = ADD v747(0x20), v730(0x0)
    0x74c: MSTORE v749(0x20), v72e(0x6)
    0x74d: v74d(0x20) = CONST 
    0x74f: v74f(0x40) = ADD v74d(0x20), v749(0x20)
    0x750: v750(0x0) = CONST 
    0x752: v752 = SHA3 v750(0x0), v74f(0x40)
    0x753: v753 = SLOAD v752
    0x754: v754(0x5582) = CONST 
    0x757: v757 = CALLER 
    0x758: v758(0x8fb) = CONST 
    0x75b: v75b_0 = CALLPRIVATE v758(0x8fb), v757, v754(0x5582)

    Begin block 0x5582
    prev=[0x728], succ=[0x75c]
    =================================
    0x5583: v5583(0x98e) = CONST 
    0x5586: v5586_0 = CALLPRIVATE v5583(0x98e), v75b_0, v753, v72b(0x75c)

    Begin block 0x75c
    prev=[0x5582], succ=[]
    =================================
    0x760: RETURNPRIVATE v728arg0, v5586_0

}

function 0x895(v895arg0, v895arg1) private {
    Begin block 0x895
    prev=[], succ=[0x55a6]
    =================================
    0x896: v896(0x0) = CONST 
    0x898: v898(0x55a6) = CONST 
    0x89c: v89c = ADDRESS 
    0x89d: v89d(0x1) = CONST 
    0x89f: v89f(0xa0) = CONST 
    0x8a1: v8a1(0x2) = CONST 
    0x8a3: v8a3(0x10000000000000000000000000000000000000000) = EXP v8a1(0x2), v89f(0xa0)
    0x8a4: v8a4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a3(0x10000000000000000000000000000000000000000), v89d(0x1)
    0x8a5: v8a5 = AND v8a4(0xffffffffffffffffffffffffffffffffffffffff), v89c
    0x8a6: v8a6 = BALANCE v8a5
    0x8a7: v8a7(0x473) = CONST 
    0x8aa: v8aa_0 = CALLPRIVATE v8a7(0x473), v8a6, v895arg0, v898(0x55a6)

    Begin block 0x55a6
    prev=[0x895], succ=[]
    =================================
    0x55ab: RETURNPRIVATE v895arg1, v8aa_0

}

function 0x8ab(v8abarg0, v8abarg1) private {
    Begin block 0x8ab
    prev=[], succ=[0x55cb]
    =================================
    0x8ac: v8ac(0x0) = CONST 
    0x8ae: v8ae(0x55cb) = CONST 
    0x8b2: v8b2(0x9) = CONST 
    0x8b4: v8b4 = SLOAD v8b2(0x9)
    0x8b5: v8b5 = ADDRESS 
    0x8b6: v8b6(0x1) = CONST 
    0x8b8: v8b8(0xa0) = CONST 
    0x8ba: v8ba(0x2) = CONST 
    0x8bc: v8bc(0x10000000000000000000000000000000000000000) = EXP v8ba(0x2), v8b8(0xa0)
    0x8bd: v8bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bc(0x10000000000000000000000000000000000000000), v8b6(0x1)
    0x8be: v8be = AND v8bd(0xffffffffffffffffffffffffffffffffffffffff), v8b5
    0x8bf: v8bf = BALANCE v8be
    0x8c0: v8c0(0x3c6) = CONST 
    0x8c3: v8c3_0 = CALLPRIVATE v8c0(0x3c6), v8bf, v8b4, v8abarg0, v8ae(0x55cb)

    Begin block 0x55cb
    prev=[0x8ab], succ=[]
    =================================
    0x55d0: RETURNPRIVATE v8abarg1, v8c3_0

}

function 0x8fb(v8fbarg0, v8fbarg1) private {
    Begin block 0x8fb
    prev=[], succ=[0x926]
    =================================
    0x8fc: v8fc(0x0) = CONST 
    0x8ff: v8ff = SLOAD v8fc(0x0)
    0x900: v900(0x1) = CONST 
    0x902: v902(0xa0) = CONST 
    0x904: v904(0x2) = CONST 
    0x906: v906(0x10000000000000000000000000000000000000000) = EXP v904(0x2), v902(0xa0)
    0x907: v907(0xffffffffffffffffffffffffffffffffffffffff) = SUB v906(0x10000000000000000000000000000000000000000), v900(0x1)
    0x909: v909 = AND v8fbarg0, v907(0xffffffffffffffffffffffffffffffffffffffff)
    0x90b: MSTORE v8fc(0x0), v909
    0x90c: v90c(0x7) = CONST 
    0x90e: v90e(0x20) = CONST 
    0x910: MSTORE v90e(0x20), v90c(0x7)
    0x911: v911(0x40) = CONST 
    0x914: v914 = SHA3 v8fc(0x0), v911(0x40)
    0x915: v915 = SLOAD v914
    0x918: v918(0x92b) = CONST 
    0x91c: v91c(0x926) = CONST 
    0x920: v920 = TIMESTAMP 
    0x922: v922(0x9b4) = CONST 
    0x925: v925_0 = CALLPRIVATE v922(0x9b4), v915, v920, v91c(0x926)

    Begin block 0x926
    prev=[0x8fb], succ=[0x92b]
    =================================
    0x927: v927(0x9c6) = CONST 
    0x92a: v92a_0 = CALLPRIVATE v927(0x9c6), v925_0, v8ff, v918(0x92b)

    Begin block 0x92b
    prev=[0x926], succ=[0x55f0]
    =================================
    0x92c: v92c(0x1) = CONST 
    0x92e: v92e(0xa0) = CONST 
    0x930: v930(0x2) = CONST 
    0x932: v932(0x10000000000000000000000000000000000000000) = EXP v930(0x2), v92e(0xa0)
    0x933: v933(0xffffffffffffffffffffffffffffffffffffffff) = SUB v932(0x10000000000000000000000000000000000000000), v92c(0x1)
    0x935: v935 = AND v8fbarg0, v933(0xffffffffffffffffffffffffffffffffffffffff)
    0x936: v936(0x0) = CONST 
    0x93a: MSTORE v936(0x0), v935
    0x93b: v93b(0x5) = CONST 
    0x93d: v93d(0x20) = CONST 
    0x93f: MSTORE v93d(0x20), v93b(0x5)
    0x940: v940(0x40) = CONST 
    0x943: v943 = SHA3 v936(0x0), v940(0x40)
    0x944: v944 = SLOAD v943
    0x948: v948(0x55f0) = CONST 
    0x94e: v94e(0x958) = CONST 
    0x951: v951_0 = CALLPRIVATE v94e(0x958), v944, v92a_0, v948(0x55f0)

    Begin block 0x55f0
    prev=[0x92b], succ=[]
    =================================
    0x55f6: RETURNPRIVATE v8fbarg1, v951_0

}

function 0x958(v958arg0, v958arg1, v958arg2) private {
    Begin block 0x958
    prev=[], succ=[0x963, 0x96b]
    =================================
    0x959: v959(0x0) = CONST 
    0x95d: v95d = ISZERO v958arg1
    0x95e: v95e = ISZERO v95d
    0x95f: v95f(0x96b) = CONST 
    0x962: JUMPI v95f(0x96b), v95e

    Begin block 0x963
    prev=[0x958], succ=[0x5616]
    =================================
    0x963: v963(0x0) = CONST 
    0x967: v967(0x5616) = CONST 
    0x96a: JUMP v967(0x5616)

    Begin block 0x5616
    prev=[0x963], succ=[]
    =================================
    0x561c: RETURNPRIVATE v958arg2, v963(0x0)

    Begin block 0x96b
    prev=[0x958], succ=[0x97a, 0x97b]
    =================================
    0x96f: v96f = MUL v958arg0, v958arg1
    0x974: v974 = ISZERO v958arg1
    0x975: v975 = ISZERO v974
    0x976: v976(0x97b) = CONST 
    0x979: JUMPI v976(0x97b), v975

    Begin block 0x97a
    prev=[0x96b], succ=[]
    =================================
    0x97a: THROW 

    Begin block 0x97b
    prev=[0x96b], succ=[0x982, 0x563c]
    =================================
    0x97c: v97c = DIV v96f, v958arg1
    0x97d: v97d = EQ v97c, v958arg0
    0x97e: v97e(0x563c) = CONST 
    0x981: JUMPI v97e(0x563c), v97d

    Begin block 0x982
    prev=[0x97b], succ=[]
    =================================
    0x982: THROW 

    Begin block 0x563c
    prev=[0x97b], succ=[0x9454]
    =================================
    0x74cf: v74cf(0x9454) = CONST 
    0x74ef: JUMP v74cf(0x9454)

    Begin block 0x9454
    prev=[0x563c], succ=[]
    =================================
    0x945a: RETURNPRIVATE v958arg2, v96f

}

function 0x98e(v98earg0, v98earg1, v98earg2) private {
    Begin block 0x98e
    prev=[], succ=[0x99c, 0x750f]
    =================================
    0x98f: v98f(0x0) = CONST 
    0x993: v993 = ADD v98earg0, v98earg1
    0x996: v996 = LT v993, v98earg1
    0x997: v997 = ISZERO v996
    0x998: v998(0x750f) = CONST 
    0x99b: JUMPI v998(0x750f), v997

    Begin block 0x99c
    prev=[0x98e], succ=[]
    =================================
    0x99c: THROW 

    Begin block 0x750f
    prev=[0x98e], succ=[0x942e]
    =================================
    0x93a2: v93a2(0x942e) = CONST 
    0x93c2: JUMP v93a2(0x942e)

    Begin block 0x942e
    prev=[0x750f], succ=[]
    =================================
    0x9434: RETURNPRIVATE v98earg2, v993

}

function 0x99d(v99darg0, v99darg1, v99darg2) private {
    Begin block 0x99d
    prev=[], succ=[0x9aa, 0x9ab]
    =================================
    0x99e: v99e(0x0) = CONST 
    0x9a4: v9a4 = ISZERO v99darg0
    0x9a5: v9a5 = ISZERO v9a4
    0x9a6: v9a6(0x9ab) = CONST 
    0x9a9: JUMPI v9a6(0x9ab), v9a5

    Begin block 0x9aa
    prev=[0x99d], succ=[]
    =================================
    0x9aa: THROW 

    Begin block 0x9ab
    prev=[0x99d], succ=[]
    =================================
    0x9ac: v9ac = DIV v99darg1, v99darg0
    0x9b3: RETURNPRIVATE v99darg2, v9ac

}

function 0x9b4(v9b4arg0, v9b4arg1, v9b4arg2) private {
    Begin block 0x9b4
    prev=[], succ=[0x9bf, 0x9c0]
    =================================
    0x9b5: v9b5(0x0) = CONST 
    0x9b9: v9b9 = GT v9b4arg0, v9b4arg1
    0x9ba: v9ba = ISZERO v9b9
    0x9bb: v9bb(0x9c0) = CONST 
    0x9be: JUMPI v9bb(0x9c0), v9ba

    Begin block 0x9bf
    prev=[0x9b4], succ=[]
    =================================
    0x9bf: THROW 

    Begin block 0x9c0
    prev=[0x9b4], succ=[]
    =================================
    0x9c3: v9c3 = SUB v9b4arg1, v9b4arg0
    0x9c5: RETURNPRIVATE v9b4arg2, v9c3

}

function 0x9c6(v9c6arg0, v9c6arg1, v9c6arg2) private {
    Begin block 0x9c6
    prev=[], succ=[0x9d0, 0x9d5]
    =================================
    0x9c7: v9c7(0x0) = CONST 
    0x9cb: v9cb = LT v9c6arg1, v9c6arg0
    0x9cc: v9cc(0x9d5) = CONST 
    0x9cf: JUMPI v9cc(0x9d5), v9cb

    Begin block 0x9d0
    prev=[0x9c6], succ=[0x93e2]
    =================================
    0x9d1: v9d1(0x93e2) = CONST 
    0x9d4: JUMP v9d1(0x93e2)

    Begin block 0x93e2
    prev=[0x9d0], succ=[]
    =================================
    0x93e8: RETURNPRIVATE v9c6arg2, v9c6arg0

    Begin block 0x9d5
    prev=[0x9c6], succ=[]
    =================================
    0x9db: RETURNPRIVATE v9c6arg2, v9c6arg1

}

