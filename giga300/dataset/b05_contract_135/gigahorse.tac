// ---- Gigahorse recovered facts ----
// Contract: b05_contract_135
// Public functions (25):
//   EGGS_TO_HATCH_1ALIEN()  [0x989c1855]
//   STARTING_ALIEN()  [0xdde976b8]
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
//   getFreeAlien()  [0xde742c2d]
//   getMyAlien()  [0xc843c0c8]
//   getMyEggs()  [0x43ce7422]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryAlien(address)  [0x7848515d]
//   initialized()  [0x158ef93e]
//   lastHatch(address)  [0x467ece79]
//   marketEggs()  [0x2e9392bb]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellEggs()  [0x3955f0fe]
//   setFreeAlien(uint16)  [0x48887c8b]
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
// Access-guarded functions (3):
//   getFreeAlien() guarded by 0x5
//   hatchEggs(address) guarded by 0x8
//   setFreeAlien(uint16) guarded by stor0x4_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x22e20]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x13420: v13420(0x22e20) = CONST 
    0x13440: JUMPI v13420(0x22e20), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x23820]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa0f8168) = CONST 
    0x3b: v3b = EQ v34, v35(0xa0f8168)
    0x13e20: v13e20(0x23820) = CONST 
    0x13e40: JUMPI v13e20(0x23820), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x24220]
    =================================
    0x41: v41(0x12065fe0) = CONST 
    0x46: v46 = EQ v41(0x12065fe0), v34
    0x14820: v14820(0x24220) = CONST 
    0x14840: JUMPI v14820(0x24220), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x24c20]
    =================================
    0x4c: v4c(0x158ef93e) = CONST 
    0x51: v51 = EQ v4c(0x158ef93e), v34
    0x15220: v15220(0x24c20) = CONST 
    0x15240: JUMPI v15220(0x24c20), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x25620]
    =================================
    0x57: v57(0x229824c4) = CONST 
    0x5c: v5c = EQ v57(0x229824c4), v34
    0x15c20: v15c20(0x25620) = CONST 
    0x15c40: JUMPI v15c20(0x25620), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x26020]
    =================================
    0x62: v62(0x26fd8422) = CONST 
    0x67: v67 = EQ v62(0x26fd8422), v34
    0x16620: v16620(0x26020) = CONST 
    0x16640: JUMPI v16620(0x26020), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x26a20]
    =================================
    0x6d: v6d(0x2e9392bb) = CONST 
    0x72: v72 = EQ v6d(0x2e9392bb), v34
    0x17020: v17020(0x26a20) = CONST 
    0x17040: JUMPI v17020(0x26a20), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x27420]
    =================================
    0x78: v78(0x3955f0fe) = CONST 
    0x7d: v7d = EQ v78(0x3955f0fe), v34
    0x17a20: v17a20(0x27420) = CONST 
    0x17a40: JUMPI v17a20(0x27420), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x27e20]
    =================================
    0x83: v83(0x3b653755) = CONST 
    0x88: v88 = EQ v83(0x3b653755), v34
    0x18420: v18420(0x27e20) = CONST 
    0x18440: JUMPI v18420(0x27e20), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x28820]
    =================================
    0x8e: v8e(0x3bc0461a) = CONST 
    0x93: v93 = EQ v8e(0x3bc0461a), v34
    0x18e20: v18e20(0x28820) = CONST 
    0x18e40: JUMPI v18e20(0x28820), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x29220]
    =================================
    0x99: v99(0x3ec862a8) = CONST 
    0x9e: v9e = EQ v99(0x3ec862a8), v34
    0x19820: v19820(0x29220) = CONST 
    0x19840: JUMPI v19820(0x29220), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x29c20]
    =================================
    0xa4: va4(0x43ce7422) = CONST 
    0xa9: va9 = EQ va4(0x43ce7422), v34
    0x1a220: v1a220(0x29c20) = CONST 
    0x1a240: JUMPI v1a220(0x29c20), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2a620]
    =================================
    0xaf: vaf(0x467ece79) = CONST 
    0xb4: vb4 = EQ vaf(0x467ece79), v34
    0x1ac20: v1ac20(0x2a620) = CONST 
    0x1ac40: JUMPI v1ac20(0x2a620), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2b020]
    =================================
    0xba: vba(0x48887c8b) = CONST 
    0xbf: vbf = EQ vba(0x48887c8b), v34
    0x1b620: v1b620(0x2b020) = CONST 
    0x1b640: JUMPI v1b620(0x2b020), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2ba20]
    =================================
    0xc5: vc5(0x4f74acfe) = CONST 
    0xca: vca = EQ vc5(0x4f74acfe), v34
    0x1c020: v1c020(0x2ba20) = CONST 
    0x1c040: JUMPI v1c020(0x2ba20), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2c420]
    =================================
    0xd0: vd0(0x72670361) = CONST 
    0xd5: vd5 = EQ vd0(0x72670361), v34
    0x1ca20: v1ca20(0x2c420) = CONST 
    0x1ca40: JUMPI v1ca20(0x2c420), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2ce20]
    =================================
    0xdb: vdb(0x7848515d) = CONST 
    0xe0: ve0 = EQ vdb(0x7848515d), v34
    0x1d420: v1d420(0x2ce20) = CONST 
    0x1d440: JUMPI v1d420(0x2ce20), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x2d820]
    =================================
    0xe6: ve6(0x7e56fde5) = CONST 
    0xeb: veb = EQ ve6(0x7e56fde5), v34
    0x1de20: v1de20(0x2d820) = CONST 
    0x1de40: JUMPI v1de20(0x2d820), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x2e220]
    =================================
    0xf1: vf1(0x8e316327) = CONST 
    0xf6: vf6 = EQ vf1(0x8e316327), v34
    0x1e820: v1e820(0x2e220) = CONST 
    0x1e840: JUMPI v1e820(0x2e220), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x2ec20]
    =================================
    0xfc: vfc(0x989c1855) = CONST 
    0x101: v101 = EQ vfc(0x989c1855), v34
    0x1f220: v1f220(0x2ec20) = CONST 
    0x1f240: JUMPI v1f220(0x2ec20), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x2f620]
    =================================
    0x107: v107(0x9ca423b3) = CONST 
    0x10c: v10c = EQ v107(0x9ca423b3), v34
    0x1fc20: v1fc20(0x2f620) = CONST 
    0x1fc40: JUMPI v1fc20(0x2f620), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x30020]
    =================================
    0x112: v112(0xc843c0c8) = CONST 
    0x117: v117 = EQ v112(0xc843c0c8), v34
    0x20620: v20620(0x30020) = CONST 
    0x20640: JUMPI v20620(0x30020), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x30a20]
    =================================
    0x11d: v11d(0xd7c8843b) = CONST 
    0x122: v122 = EQ v11d(0xd7c8843b), v34
    0x21020: v21020(0x30a20) = CONST 
    0x21040: JUMPI v21020(0x30a20), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x31420]
    =================================
    0x128: v128(0xdde976b8) = CONST 
    0x12d: v12d = EQ v128(0xdde976b8), v34
    0x21a20: v21a20(0x31420) = CONST 
    0x21a40: JUMPI v21a20(0x31420), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x22e20, 0x31e20]
    =================================
    0x133: v133(0xde742c2d) = CONST 
    0x138: v138 = EQ v133(0xde742c2d), v34
    0x22420: v22420(0x31e20) = CONST 
    0x22440: JUMPI v22420(0x31e20), v138

    Begin block 0x22e20
    prev=[0x0, 0x132], succ=[]
    =================================
    0x22e40: v22e40(0x13d) = CONST 
    0x22e60: CALLPRIVATE v22e40(0x13d)

    Begin block 0x31e20
    prev=[0x132], succ=[]
    =================================
    0x31e40: v31e40(0x38f) = CONST 
    0x31e60: CALLPRIVATE v31e40(0x38f)

    Begin block 0x31420
    prev=[0x127], succ=[]
    =================================
    0x31440: v31440(0x37c) = CONST 
    0x31460: CALLPRIVATE v31440(0x37c)

    Begin block 0x30a20
    prev=[0x11c], succ=[]
    =================================
    0x30a40: v30a40(0x35d) = CONST 
    0x30a60: CALLPRIVATE v30a40(0x35d)

    Begin block 0x30020
    prev=[0x111], succ=[]
    =================================
    0x30040: v30040(0x34a) = CONST 
    0x30060: CALLPRIVATE v30040(0x34a)

    Begin block 0x2f620
    prev=[0x106], succ=[]
    =================================
    0x2f640: v2f640(0x32b) = CONST 
    0x2f660: CALLPRIVATE v2f640(0x32b)

    Begin block 0x2ec20
    prev=[0xfb], succ=[]
    =================================
    0x2ec40: v2ec40(0x318) = CONST 
    0x2ec60: CALLPRIVATE v2ec40(0x318)

    Begin block 0x2e220
    prev=[0xf0], succ=[]
    =================================
    0x2e240: v2e240(0x302) = CONST 
    0x2e260: CALLPRIVATE v2e240(0x302)

    Begin block 0x2d820
    prev=[0xe5], succ=[]
    =================================
    0x2d840: v2d840(0x2ec) = CONST 
    0x2d860: CALLPRIVATE v2d840(0x2ec)

    Begin block 0x2ce20
    prev=[0xda], succ=[]
    =================================
    0x2ce40: v2ce40(0x2cd) = CONST 
    0x2ce60: CALLPRIVATE v2ce40(0x2cd)

    Begin block 0x2c420
    prev=[0xcf], succ=[]
    =================================
    0x2c440: v2c440(0x2ae) = CONST 
    0x2c460: CALLPRIVATE v2c440(0x2ae)

    Begin block 0x2ba20
    prev=[0xc4], succ=[]
    =================================
    0x2ba40: v2ba40(0x2a6) = CONST 
    0x2ba60: CALLPRIVATE v2ba40(0x2a6)

    Begin block 0x2b020
    prev=[0xb9], succ=[]
    =================================
    0x2b040: v2b040(0x28c) = CONST 
    0x2b060: CALLPRIVATE v2b040(0x28c)

    Begin block 0x2a620
    prev=[0xae], succ=[]
    =================================
    0x2a640: v2a640(0x26d) = CONST 
    0x2a660: CALLPRIVATE v2a640(0x26d)

    Begin block 0x29c20
    prev=[0xa3], succ=[]
    =================================
    0x29c40: v29c40(0x25a) = CONST 
    0x29c60: CALLPRIVATE v29c40(0x25a)

    Begin block 0x29220
    prev=[0x98], succ=[]
    =================================
    0x29240: v29240(0x23b) = CONST 
    0x29260: CALLPRIVATE v29240(0x23b)

    Begin block 0x28820
    prev=[0x8d], succ=[]
    =================================
    0x28840: v28840(0x225) = CONST 
    0x28860: CALLPRIVATE v28840(0x225)

    Begin block 0x27e20
    prev=[0x82], succ=[]
    =================================
    0x27e40: v27e40(0x21a) = CONST 
    0x27e60: CALLPRIVATE v27e40(0x21a)

    Begin block 0x27420
    prev=[0x77], succ=[]
    =================================
    0x27440: v27440(0x205) = CONST 
    0x27460: CALLPRIVATE v27440(0x205)

    Begin block 0x26a20
    prev=[0x6c], succ=[]
    =================================
    0x26a40: v26a40(0x1f2) = CONST 
    0x26a60: CALLPRIVATE v26a40(0x1f2)

    Begin block 0x26020
    prev=[0x61], succ=[]
    =================================
    0x26040: v26040(0x1d9) = CONST 
    0x26060: CALLPRIVATE v26040(0x1d9)

    Begin block 0x25620
    prev=[0x56], succ=[]
    =================================
    0x25640: v25640(0x1bd) = CONST 
    0x25660: CALLPRIVATE v25640(0x1bd)

    Begin block 0x24c20
    prev=[0x4b], succ=[]
    =================================
    0x24c40: v24c40(0x196) = CONST 
    0x24c60: CALLPRIVATE v24c40(0x196)

    Begin block 0x24220
    prev=[0x40], succ=[]
    =================================
    0x24240: v24240(0x171) = CONST 
    0x24260: CALLPRIVATE v24240(0x171)

    Begin block 0x23820
    prev=[0xd], succ=[]
    =================================
    0x23840: v23840(0x142) = CONST 
    0x23860: CALLPRIVATE v23840(0x142)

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
    prev=[0x142], succ=[0x3a2]
    =================================
    0x14e: v14e(0x5440) = CONST 
    0x151: v151(0x3a2) = CONST 
    0x154: JUMP v151(0x3a2)

    Begin block 0x3a2
    prev=[0x14d], succ=[0x5440]
    =================================
    0x3a3: v3a3(0x4) = CONST 
    0x3a5: v3a5 = SLOAD v3a3(0x4)
    0x3a6: v3a6(0x100) = CONST 
    0x3aa: v3aa = DIV v3a5, v3a6(0x100)
    0x3ab: v3ab(0x1) = CONST 
    0x3ad: v3ad(0xa0) = CONST 
    0x3af: v3af(0x2) = CONST 
    0x3b1: v3b1(0x10000000000000000000000000000000000000000) = EXP v3af(0x2), v3ad(0xa0)
    0x3b2: v3b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b1(0x10000000000000000000000000000000000000000), v3ab(0x1)
    0x3b3: v3b3 = AND v3b2(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0x3b5: JUMP v14e(0x5440)

    Begin block 0x5440
    prev=[0x3a2], succ=[]
    =================================
    0x5441: v5441(0x40) = CONST 
    0x5443: v5443 = MLOAD v5441(0x40)
    0x5444: v5444(0x1) = CONST 
    0x5446: v5446(0xa0) = CONST 
    0x5448: v5448(0x2) = CONST 
    0x544a: v544a(0x10000000000000000000000000000000000000000) = EXP v5448(0x2), v5446(0xa0)
    0x544b: v544b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v544a(0x10000000000000000000000000000000000000000), v5444(0x1)
    0x544e: v544e = AND v3b3, v544b(0xffffffffffffffffffffffffffffffffffffffff)
    0x5450: MSTORE v5443, v544e
    0x5451: v5451(0x20) = CONST 
    0x5453: v5453 = ADD v5451(0x20), v5443
    0x5454: v5454(0x40) = CONST 
    0x5456: v5456 = MLOAD v5454(0x40)
    0x5459: v5459 = SUB v5453, v5456
    0x545b: RETURN v5456, v5459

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
    prev=[0x171], succ=[0x3b6]
    =================================
    0x17d: v17d(0x547b) = CONST 
    0x180: v180(0x3b6) = CONST 
    0x183: JUMP v180(0x3b6)

    Begin block 0x3b6
    prev=[0x17c], succ=[0x547b]
    =================================
    0x3b7: v3b7(0x1) = CONST 
    0x3b9: v3b9(0xa0) = CONST 
    0x3bb: v3bb(0x2) = CONST 
    0x3bd: v3bd(0x10000000000000000000000000000000000000000) = EXP v3bb(0x2), v3b9(0xa0)
    0x3be: v3be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bd(0x10000000000000000000000000000000000000000), v3b7(0x1)
    0x3bf: v3bf = ADDRESS 
    0x3c0: v3c0 = AND v3bf, v3be(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c1: v3c1 = BALANCE v3c0
    0x3c3: JUMP v17d(0x547b)

    Begin block 0x547b
    prev=[0x3b6], succ=[]
    =================================
    0x547c: v547c(0x40) = CONST 
    0x547e: v547e = MLOAD v547c(0x40)
    0x5481: MSTORE v547e, v3c1
    0x5482: v5482(0x20) = CONST 
    0x5484: v5484 = ADD v5482(0x20), v547e
    0x5485: v5485(0x40) = CONST 
    0x5487: v5487 = MLOAD v5485(0x40)
    0x548a: v548a = SUB v5484, v5487
    0x548c: RETURN v5487, v548a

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
    prev=[0x196], succ=[0x3c4]
    =================================
    0x1a2: v1a2(0x1a9) = CONST 
    0x1a5: v1a5(0x3c4) = CONST 
    0x1a8: JUMP v1a5(0x3c4)

    Begin block 0x3c4
    prev=[0x1a1], succ=[0x1a9]
    =================================
    0x3c5: v3c5(0x4) = CONST 
    0x3c7: v3c7 = SLOAD v3c5(0x4)
    0x3c8: v3c8(0xff) = CONST 
    0x3ca: v3ca = AND v3c8(0xff), v3c7
    0x3cc: JUMP v1a2(0x1a9)

    Begin block 0x1a9
    prev=[0x3c4], succ=[]
    =================================
    0x1aa: v1aa(0x40) = CONST 
    0x1ac: v1ac = MLOAD v1aa(0x40)
    0x1ae: v1ae = ISZERO v3ca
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
    prev=[0x1bd], succ=[0x54ac]
    =================================
    0x1c9: v1c9(0x54ac) = CONST 
    0x1cc: v1cc(0x4) = CONST 
    0x1ce: v1ce = CALLDATALOAD v1cc(0x4)
    0x1cf: v1cf(0x24) = CONST 
    0x1d1: v1d1 = CALLDATALOAD v1cf(0x24)
    0x1d2: v1d2(0x44) = CONST 
    0x1d4: v1d4 = CALLDATALOAD v1d2(0x44)
    0x1d5: v1d5(0x3cd) = CONST 
    0x1d8: v1d8_0 = CALLPRIVATE v1d5(0x3cd), v1d4, v1d1, v1ce, v1c9(0x54ac)

    Begin block 0x54ac
    prev=[0x1c8], succ=[]
    =================================
    0x54ad: v54ad(0x40) = CONST 
    0x54af: v54af = MLOAD v54ad(0x40)
    0x54b2: MSTORE v54af, v1d8_0
    0x54b3: v54b3(0x20) = CONST 
    0x54b5: v54b5 = ADD v54b3(0x20), v54af
    0x54b6: v54b6(0x40) = CONST 
    0x54b8: v54b8 = MLOAD v54b6(0x40)
    0x54bb: v54bb = SUB v54b5, v54b8
    0x54bd: RETURN v54b8, v54bb

}

function calculateEggBuy(uint256,uint256)() public {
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
    prev=[0x1d9], succ=[0x54dd]
    =================================
    0x1e5: v1e5(0x54dd) = CONST 
    0x1e8: v1e8(0x4) = CONST 
    0x1ea: v1ea = CALLDATALOAD v1e8(0x4)
    0x1eb: v1eb(0x24) = CONST 
    0x1ed: v1ed = CALLDATALOAD v1eb(0x24)
    0x1ee: v1ee(0x41a) = CONST 
    0x1f1: v1f1_0 = CALLPRIVATE v1ee(0x41a), v1ed, v1ea, v1e5(0x54dd)

    Begin block 0x54dd
    prev=[0x1e4], succ=[]
    =================================
    0x54de: v54de(0x40) = CONST 
    0x54e0: v54e0 = MLOAD v54de(0x40)
    0x54e3: MSTORE v54e0, v1f1_0
    0x54e4: v54e4(0x20) = CONST 
    0x54e6: v54e6 = ADD v54e4(0x20), v54e0
    0x54e7: v54e7(0x40) = CONST 
    0x54e9: v54e9 = MLOAD v54e7(0x40)
    0x54ec: v54ec = SUB v54e6, v54e9
    0x54ee: RETURN v54e9, v54ec

}

function marketEggs()() public {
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
    prev=[0x1f2], succ=[0x430]
    =================================
    0x1fe: v1fe(0x550e) = CONST 
    0x201: v201(0x430) = CONST 
    0x204: JUMP v201(0x430)

    Begin block 0x430
    prev=[0x1fd], succ=[0x550e]
    =================================
    0x431: v431(0x9) = CONST 
    0x433: v433 = SLOAD v431(0x9)
    0x435: JUMP v1fe(0x550e)

    Begin block 0x550e
    prev=[0x430], succ=[]
    =================================
    0x550f: v550f(0x40) = CONST 
    0x5511: v5511 = MLOAD v550f(0x40)
    0x5514: MSTORE v5511, v433
    0x5515: v5515(0x20) = CONST 
    0x5517: v5517 = ADD v5515(0x20), v5511
    0x5518: v5518(0x40) = CONST 
    0x551a: v551a = MLOAD v5518(0x40)
    0x551d: v551d = SUB v5517, v551a
    0x551f: RETURN v551a, v551d

}

function sellEggs()() public {
    Begin block 0x205
    prev=[], succ=[0x20c, 0x210]
    =================================
    0x206: v206 = CALLVALUE 
    0x207: v207 = ISZERO v206
    0x208: v208(0x210) = CONST 
    0x20b: JUMPI v208(0x210), v207

    Begin block 0x20c
    prev=[0x205], succ=[]
    =================================
    0x20c: v20c(0x0) = CONST 
    0x20f: REVERT v20c(0x0), v20c(0x0)

    Begin block 0x210
    prev=[0x205], succ=[0x436]
    =================================
    0x211: v211(0x553f) = CONST 
    0x214: v214(0x436) = CONST 
    0x217: JUMP v214(0x436)

    Begin block 0x436
    prev=[0x210], succ=[0x44c, 0x450]
    =================================
    0x437: v437(0x4) = CONST 
    0x439: v439 = SLOAD v437(0x4)
    0x43a: v43a(0x0) = CONST 
    0x443: v443(0xff) = CONST 
    0x445: v445 = AND v443(0xff), v439
    0x446: v446 = ISZERO v445
    0x447: v447 = ISZERO v446
    0x448: v448(0x450) = CONST 
    0x44b: JUMPI v448(0x450), v447

    Begin block 0x44c
    prev=[0x436], succ=[]
    =================================
    0x44c: v44c(0x0) = CONST 
    0x44f: REVERT v44c(0x0), v44c(0x0)

    Begin block 0x450
    prev=[0x436], succ=[0x458]
    =================================
    0x451: v451(0x458) = CONST 
    0x454: v454(0x758) = CONST 
    0x457: v457_0 = CALLPRIVATE v454(0x758), v451(0x458)

    Begin block 0x458
    prev=[0x450], succ=[0x463]
    =================================
    0x45b: v45b(0x463) = CONST 
    0x45f: v45f(0x926) = CONST 
    0x462: v462_0 = CALLPRIVATE v45f(0x926), v457_0, v45b(0x463)

    Begin block 0x463
    prev=[0x458], succ=[0x46e]
    =================================
    0x466: v466(0x46e) = CONST 
    0x46a: v46a(0x587) = CONST 
    0x46d: v46d_0 = CALLPRIVATE v46a(0x587), v462_0, v466(0x46e)

    Begin block 0x46e
    prev=[0x463], succ=[0x47a]
    =================================
    0x471: v471(0x47a) = CONST 
    0x476: v476(0xa95) = CONST 
    0x479: v479_0 = CALLPRIVATE v476(0xa95), v46d_0, v462_0, v471(0x47a)

    Begin block 0x47a
    prev=[0x46e], succ=[0x4b2]
    =================================
    0x47b: v47b(0x1) = CONST 
    0x47d: v47d(0xa0) = CONST 
    0x47f: v47f(0x2) = CONST 
    0x481: v481(0x10000000000000000000000000000000000000000) = EXP v47f(0x2), v47d(0xa0)
    0x482: v482(0xffffffffffffffffffffffffffffffffffffffff) = SUB v481(0x10000000000000000000000000000000000000000), v47b(0x1)
    0x483: v483 = CALLER 
    0x484: v484 = AND v483, v482(0xffffffffffffffffffffffffffffffffffffffff)
    0x485: v485(0x0) = CONST 
    0x489: MSTORE v485(0x0), v484
    0x48a: v48a(0x6) = CONST 
    0x48c: v48c(0x20) = CONST 
    0x490: MSTORE v48c(0x20), v48a(0x6)
    0x491: v491(0x40) = CONST 
    0x495: v495 = SHA3 v485(0x0), v491(0x40)
    0x498: SSTORE v495, v485(0x0)
    0x499: v499(0x7) = CONST 
    0x49d: MSTORE v48c(0x20), v499(0x7)
    0x49f: v49f = SHA3 v485(0x0), v491(0x40)
    0x4a0: v4a0 = TIMESTAMP 
    0x4a2: SSTORE v49f, v4a0
    0x4a3: v4a3(0x9) = CONST 
    0x4a5: v4a5 = SLOAD v4a3(0x9)
    0x4a9: v4a9(0x4b2) = CONST 
    0x4ae: v4ae(0xa6f) = CONST 
    0x4b1: v4b1_0 = CALLPRIVATE v4ae(0xa6f), v457_0, v4a5, v4a9(0x4b2)

    Begin block 0x4b2
    prev=[0x47a], succ=[0x4e9, 0x4ed]
    =================================
    0x4b3: v4b3(0x9) = CONST 
    0x4b5: SSTORE v4b3(0x9), v4b1_0
    0x4b6: v4b6(0x4) = CONST 
    0x4b8: v4b8 = SLOAD v4b6(0x4)
    0x4b9: v4b9(0x100) = CONST 
    0x4bd: v4bd = DIV v4b8, v4b9(0x100)
    0x4be: v4be(0x1) = CONST 
    0x4c0: v4c0(0xa0) = CONST 
    0x4c2: v4c2(0x2) = CONST 
    0x4c4: v4c4(0x10000000000000000000000000000000000000000) = EXP v4c2(0x2), v4c0(0xa0)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c4(0x10000000000000000000000000000000000000000), v4be(0x1)
    0x4c6: v4c6 = AND v4c5(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4c7: v4c7(0x8fc) = CONST 
    0x4cb: v4cb = ISZERO v46d_0
    0x4cc: v4cc = MUL v4cb, v4c7(0x8fc)
    0x4ce: v4ce(0x40) = CONST 
    0x4d0: v4d0 = MLOAD v4ce(0x40)
    0x4d1: v4d1(0x0) = CONST 
    0x4d3: v4d3(0x40) = CONST 
    0x4d5: v4d5 = MLOAD v4d3(0x40)
    0x4d8: v4d8 = SUB v4d0, v4d5
    0x4dd: v4dd = CALL v4cc, v4c6, v46d_0, v4d5, v4d8, v4d5, v4d1(0x0)
    0x4e3: v4e3 = ISZERO v4dd
    0x4e4: v4e4 = ISZERO v4e3
    0x4e5: v4e5(0x4ed) = CONST 
    0x4e8: JUMPI v4e5(0x4ed), v4e4

    Begin block 0x4e9
    prev=[0x4b2], succ=[]
    =================================
    0x4e9: v4e9(0x0) = CONST 
    0x4ec: REVERT v4e9(0x0), v4e9(0x0)

    Begin block 0x4ed
    prev=[0x4b2], succ=[0x51a, 0x51e]
    =================================
    0x4ee: v4ee(0x1) = CONST 
    0x4f0: v4f0(0xa0) = CONST 
    0x4f2: v4f2(0x2) = CONST 
    0x4f4: v4f4(0x10000000000000000000000000000000000000000) = EXP v4f2(0x2), v4f0(0xa0)
    0x4f5: v4f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f4(0x10000000000000000000000000000000000000000), v4ee(0x1)
    0x4f6: v4f6 = CALLER 
    0x4f7: v4f7 = AND v4f6, v4f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f9: v4f9 = ISZERO v479_0
    0x4fa: v4fa(0x8fc) = CONST 
    0x4fd: v4fd = MUL v4fa(0x8fc), v4f9
    0x4ff: v4ff(0x40) = CONST 
    0x501: v501 = MLOAD v4ff(0x40)
    0x502: v502(0x0) = CONST 
    0x504: v504(0x40) = CONST 
    0x506: v506 = MLOAD v504(0x40)
    0x509: v509 = SUB v501, v506
    0x50e: v50e = CALL v4fd, v4f7, v479_0, v506, v509, v506, v502(0x0)
    0x514: v514 = ISZERO v50e
    0x515: v515 = ISZERO v514
    0x516: v516(0x51e) = CONST 
    0x519: JUMPI v516(0x51e), v515

    Begin block 0x51a
    prev=[0x4ed], succ=[]
    =================================
    0x51a: v51a(0x0) = CONST 
    0x51d: REVERT v51a(0x0), v51a(0x0)

    Begin block 0x51e
    prev=[0x4ed], succ=[0x553f]
    =================================
    0x51f: v51f = CALLER 
    0x520: v520(0x1) = CONST 
    0x522: v522(0xa0) = CONST 
    0x524: v524(0x2) = CONST 
    0x526: v526(0x10000000000000000000000000000000000000000) = EXP v524(0x2), v522(0xa0)
    0x527: v527(0xffffffffffffffffffffffffffffffffffffffff) = SUB v526(0x10000000000000000000000000000000000000000), v520(0x1)
    0x528: v528 = AND v527(0xffffffffffffffffffffffffffffffffffffffff), v51f
    0x529: v529(0x5105d1d486c1fbe3b88388650f235c06cac5e57dc734a1a11e48383734f563d3) = CONST 
    0x54c: v54c(0x40) = CONST 
    0x54e: v54e = MLOAD v54c(0x40)
    0x551: MSTORE v54e, v457_0
    0x552: v552(0x20) = CONST 
    0x555: v555 = ADD v54e, v552(0x20)
    0x556: MSTORE v555, v479_0
    0x557: v557(0x40) = CONST 
    0x55b: v55b = ADD v557(0x40), v54e
    0x55d: v55d = MLOAD v557(0x40)
    0x560: v560 = SUB v55b, v55d
    0x562: LOG2 v55d, v560, v529(0x5105d1d486c1fbe3b88388650f235c06cac5e57dc734a1a11e48383734f563d3), v528
    0x567: JUMP v211(0x553f)

    Begin block 0x553f
    prev=[0x51e], succ=[]
    =================================
    0x5540: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x21a
    prev=[], succ=[0x568]
    =================================
    0x21b: v21b(0x5560) = CONST 
    0x21e: v21e(0x4) = CONST 
    0x220: v220 = CALLDATALOAD v21e(0x4)
    0x221: v221(0x568) = CONST 
    0x224: JUMP v221(0x568)

    Begin block 0x568
    prev=[0x21a], succ=[0x571, 0x575]
    =================================
    0x569: v569(0x9) = CONST 
    0x56b: v56b = SLOAD v569(0x9)
    0x56c: v56c = ISZERO v56b
    0x56d: v56d(0x575) = CONST 
    0x570: JUMPI v56d(0x575), v56c

    Begin block 0x571
    prev=[0x568], succ=[]
    =================================
    0x571: v571(0x0) = CONST 
    0x574: REVERT v571(0x0), v571(0x0)

    Begin block 0x575
    prev=[0x568], succ=[0x5560]
    =================================
    0x576: v576(0x4) = CONST 
    0x579: v579 = SLOAD v576(0x4)
    0x57a: v57a(0xff) = CONST 
    0x57c: v57c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v57a(0xff)
    0x57d: v57d = AND v57c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v579
    0x57e: v57e(0x1) = CONST 
    0x580: v580 = OR v57e(0x1), v57d
    0x582: SSTORE v576(0x4), v580
    0x583: v583(0x9) = CONST 
    0x585: SSTORE v583(0x9), v220
    0x586: JUMP v21b(0x5560)

    Begin block 0x5560
    prev=[0x575], succ=[]
    =================================
    0x5561: STOP 

}

function devFee(uint256)() public {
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
    prev=[0x225], succ=[0x5581]
    =================================
    0x231: v231(0x5581) = CONST 
    0x234: v234(0x4) = CONST 
    0x236: v236 = CALLDATALOAD v234(0x4)
    0x237: v237(0x587) = CONST 
    0x23a: v23a_0 = CALLPRIVATE v237(0x587), v236, v231(0x5581)

    Begin block 0x5581
    prev=[0x230], succ=[]
    =================================
    0x5582: v5582(0x40) = CONST 
    0x5584: v5584 = MLOAD v5582(0x40)
    0x5587: MSTORE v5584, v23a_0
    0x5588: v5588(0x20) = CONST 
    0x558a: v558a = ADD v5588(0x20), v5584
    0x558b: v558b(0x40) = CONST 
    0x558d: v558d = MLOAD v558b(0x40)
    0x5590: v5590 = SUB v558a, v558d
    0x5592: RETURN v558d, v5590

}

function hatchEggs(address)() public {
    Begin block 0x23b
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23c: v23c = CALLVALUE 
    0x23d: v23d = ISZERO v23c
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23b], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23b], succ=[0x5a4]
    =================================
    0x247: v247(0x55b2) = CONST 
    0x24a: v24a(0x1) = CONST 
    0x24c: v24c(0xa0) = CONST 
    0x24e: v24e(0x2) = CONST 
    0x250: v250(0x10000000000000000000000000000000000000000) = EXP v24e(0x2), v24c(0xa0)
    0x251: v251(0xffffffffffffffffffffffffffffffffffffffff) = SUB v250(0x10000000000000000000000000000000000000000), v24a(0x1)
    0x252: v252(0x4) = CONST 
    0x254: v254 = CALLDATALOAD v252(0x4)
    0x255: v255 = AND v254, v251(0xffffffffffffffffffffffffffffffffffffffff)
    0x256: v256(0x5a4) = CONST 
    0x259: JUMP v256(0x5a4)

    Begin block 0x5a4
    prev=[0x246], succ=[0x5b6, 0x5ba]
    =================================
    0x5a5: v5a5(0x4) = CONST 
    0x5a7: v5a7 = SLOAD v5a5(0x4)
    0x5a8: v5a8(0x0) = CONST 
    0x5ad: v5ad(0xff) = CONST 
    0x5af: v5af = AND v5ad(0xff), v5a7
    0x5b0: v5b0 = ISZERO v5af
    0x5b1: v5b1 = ISZERO v5b0
    0x5b2: v5b2(0x5ba) = CONST 
    0x5b5: JUMPI v5b2(0x5ba), v5b1

    Begin block 0x5b6
    prev=[0x5a4], succ=[]
    =================================
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: REVERT v5b6(0x0), v5b6(0x0)

    Begin block 0x5ba
    prev=[0x5a4], succ=[0x5dd, 0x5fd]
    =================================
    0x5bb: v5bb(0x1) = CONST 
    0x5bd: v5bd(0xa0) = CONST 
    0x5bf: v5bf(0x2) = CONST 
    0x5c1: v5c1(0x10000000000000000000000000000000000000000) = EXP v5bf(0x2), v5bd(0xa0)
    0x5c2: v5c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c1(0x10000000000000000000000000000000000000000), v5bb(0x1)
    0x5c3: v5c3 = CALLER 
    0x5c5: v5c5 = AND v5c2(0xffffffffffffffffffffffffffffffffffffffff), v5c3
    0x5c6: v5c6(0x0) = CONST 
    0x5ca: MSTORE v5c6(0x0), v5c5
    0x5cb: v5cb(0x8) = CONST 
    0x5cd: v5cd(0x20) = CONST 
    0x5cf: MSTORE v5cd(0x20), v5cb(0x8)
    0x5d0: v5d0(0x40) = CONST 
    0x5d3: v5d3 = SHA3 v5c6(0x0), v5d0(0x40)
    0x5d4: v5d4 = SLOAD v5d3
    0x5d5: v5d5 = AND v5d4, v5c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d6: v5d6 = ISZERO v5d5
    0x5d8: v5d8 = ISZERO v5d6
    0x5d9: v5d9(0x5fd) = CONST 
    0x5dc: JUMPI v5d9(0x5fd), v5d8

    Begin block 0x5dd
    prev=[0x5ba], succ=[0x5fd]
    =================================
    0x5de: v5de(0x1) = CONST 
    0x5e0: v5e0(0xa0) = CONST 
    0x5e2: v5e2(0x2) = CONST 
    0x5e4: v5e4(0x10000000000000000000000000000000000000000) = EXP v5e2(0x2), v5e0(0xa0)
    0x5e5: v5e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e4(0x10000000000000000000000000000000000000000), v5de(0x1)
    0x5e6: v5e6 = CALLER 
    0x5e8: v5e8 = AND v5e5(0xffffffffffffffffffffffffffffffffffffffff), v5e6
    0x5e9: v5e9(0x0) = CONST 
    0x5ed: MSTORE v5e9(0x0), v5e8
    0x5ee: v5ee(0x8) = CONST 
    0x5f0: v5f0(0x20) = CONST 
    0x5f2: MSTORE v5f0(0x20), v5ee(0x8)
    0x5f3: v5f3(0x40) = CONST 
    0x5f6: v5f6 = SHA3 v5e9(0x0), v5f3(0x40)
    0x5f7: v5f7 = SLOAD v5f6
    0x5fa: v5fa = AND v5e5(0xffffffffffffffffffffffffffffffffffffffff), v5f7
    0x5fb: v5fb = EQ v5fa, v5e8
    0x5fc: v5fc = ISZERO v5fb
    0x15f0: v15f0(0x5fd) = CONST 
    0x1610: JUMP v15f0(0x5fd)

    Begin block 0x5fd
    prev=[0x5ba, 0x5dd], succ=[0x603, 0x63f]
    =================================
    0x5fd_0x0: v5fd_0 = PHI v5d6, v5fc
    0x5fe: v5fe = ISZERO v5fd_0
    0x5ff: v5ff(0x63f) = CONST 
    0x602: JUMPI v5ff(0x63f), v5fe

    Begin block 0x603
    prev=[0x5fd], succ=[0x63f]
    =================================
    0x603: v603 = CALLER 
    0x604: v604(0x1) = CONST 
    0x606: v606(0xa0) = CONST 
    0x608: v608(0x2) = CONST 
    0x60a: v60a(0x10000000000000000000000000000000000000000) = EXP v608(0x2), v606(0xa0)
    0x60b: v60b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60a(0x10000000000000000000000000000000000000000), v604(0x1)
    0x60e: v60e = AND v60b(0xffffffffffffffffffffffffffffffffffffffff), v603
    0x60f: v60f(0x0) = CONST 
    0x613: MSTORE v60f(0x0), v60e
    0x614: v614(0x8) = CONST 
    0x616: v616(0x20) = CONST 
    0x618: MSTORE v616(0x20), v614(0x8)
    0x619: v619(0x40) = CONST 
    0x61c: v61c = SHA3 v60f(0x0), v619(0x40)
    0x61e: v61e = SLOAD v61c
    0x61f: v61f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x634: v634(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v61f(0xffffffffffffffffffffffffffffffffffffffff)
    0x635: v635 = AND v634(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v61e
    0x638: v638 = AND v255, v60b(0xffffffffffffffffffffffffffffffffffffffff)
    0x63c: v63c = OR v638, v635
    0x63e: SSTORE v61c, v63c
    0x1ff0: v1ff0(0x63f) = CONST 
    0x2010: JUMP v1ff0(0x63f)

    Begin block 0x63f
    prev=[0x5fd, 0x603], succ=[0x647]
    =================================
    0x640: v640(0x647) = CONST 
    0x643: v643(0x758) = CONST 
    0x646: v646_0 = CALLPRIVATE v643(0x758), v640(0x647)

    Begin block 0x647
    prev=[0x63f], succ=[0x655]
    =================================
    0x64a: v64a(0x655) = CONST 
    0x64e: v64e(0x0) = CONST 
    0x650: v650 = SLOAD v64e(0x0)
    0x651: v651(0xa7e) = CONST 
    0x654: v654_0 = CALLPRIVATE v651(0xa7e), v650, v646_0, v64a(0x655)

    Begin block 0x655
    prev=[0x647], succ=[0x67b]
    =================================
    0x656: v656(0x1) = CONST 
    0x658: v658(0xa0) = CONST 
    0x65a: v65a(0x2) = CONST 
    0x65c: v65c(0x10000000000000000000000000000000000000000) = EXP v65a(0x2), v658(0xa0)
    0x65d: v65d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65c(0x10000000000000000000000000000000000000000), v656(0x1)
    0x65e: v65e = CALLER 
    0x65f: v65f = AND v65e, v65d(0xffffffffffffffffffffffffffffffffffffffff)
    0x660: v660(0x0) = CONST 
    0x664: MSTORE v660(0x0), v65f
    0x665: v665(0x5) = CONST 
    0x667: v667(0x20) = CONST 
    0x669: MSTORE v667(0x20), v665(0x5)
    0x66a: v66a(0x40) = CONST 
    0x66d: v66d = SHA3 v660(0x0), v66a(0x40)
    0x66e: v66e = SLOAD v66d
    0x672: v672(0x67b) = CONST 
    0x677: v677(0xa6f) = CONST 
    0x67a: v67a_0 = CALLPRIVATE v677(0xa6f), v654_0, v66e, v672(0x67b)

    Begin block 0x67b
    prev=[0x655], succ=[0x58ee]
    =================================
    0x67c: v67c(0x1) = CONST 
    0x67e: v67e(0xa0) = CONST 
    0x680: v680(0x2) = CONST 
    0x682: v682(0x10000000000000000000000000000000000000000) = EXP v680(0x2), v67e(0xa0)
    0x683: v683(0xffffffffffffffffffffffffffffffffffffffff) = SUB v682(0x10000000000000000000000000000000000000000), v67c(0x1)
    0x684: v684 = CALLER 
    0x686: v686 = AND v683(0xffffffffffffffffffffffffffffffffffffffff), v684
    0x687: v687(0x0) = CONST 
    0x68b: MSTORE v687(0x0), v686
    0x68c: v68c(0x5) = CONST 
    0x68e: v68e(0x20) = CONST 
    0x692: MSTORE v68e(0x20), v68c(0x5)
    0x693: v693(0x40) = CONST 
    0x697: v697 = SHA3 v687(0x0), v693(0x40)
    0x69b: SSTORE v697, v67a_0
    0x69c: v69c(0x6) = CONST 
    0x6a0: MSTORE v68e(0x20), v69c(0x6)
    0x6a3: v6a3 = SHA3 v687(0x0), v693(0x40)
    0x6a6: SSTORE v6a3, v687(0x0)
    0x6a7: v6a7(0x7) = CONST 
    0x6aa: MSTORE v68e(0x20), v6a7(0x7)
    0x6ad: v6ad = SHA3 v687(0x0), v693(0x40)
    0x6ae: v6ae = TIMESTAMP 
    0x6b0: SSTORE v6ad, v6ae
    0x6b1: v6b1(0x8) = CONST 
    0x6b4: MSTORE v68e(0x20), v6b1(0x8)
    0x6b7: v6b7 = SHA3 v687(0x0), v693(0x40)
    0x6b8: v6b8 = SLOAD v6b7
    0x6bb: v6bb = AND v683(0xffffffffffffffffffffffffffffffffffffffff), v6b8
    0x6bd: MSTORE v687(0x0), v6bb
    0x6c1: MSTORE v68e(0x20), v69c(0x6)
    0x6c5: v6c5 = SHA3 v687(0x0), v693(0x40)
    0x6c6: v6c6 = SLOAD v6c5
    0x6c7: v6c7(0x6d5) = CONST 
    0x6cb: v6cb(0x58ee) = CONST 
    0x6d1: v6d1(0xa7e) = CONST 
    0x6d4: v6d4_0 = CALLPRIVATE v6d1(0xa7e), v68c(0x5), v646_0, v6cb(0x58ee)

    Begin block 0x58ee
    prev=[0x67b], succ=[0x6d5]
    =================================
    0x58ef: v58ef(0xa6f) = CONST 
    0x58f2: v58f2_0 = CALLPRIVATE v58ef(0xa6f), v6d4_0, v6c6, v6c7(0x6d5)

    Begin block 0x6d5
    prev=[0x58ee], succ=[0x5912]
    =================================
    0x6d6: v6d6(0x1) = CONST 
    0x6d8: v6d8(0xa0) = CONST 
    0x6da: v6da(0x2) = CONST 
    0x6dc: v6dc(0x10000000000000000000000000000000000000000) = EXP v6da(0x2), v6d8(0xa0)
    0x6dd: v6dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6dc(0x10000000000000000000000000000000000000000), v6d6(0x1)
    0x6de: v6de = CALLER 
    0x6e0: v6e0 = AND v6dd(0xffffffffffffffffffffffffffffffffffffffff), v6de
    0x6e1: v6e1(0x0) = CONST 
    0x6e5: MSTORE v6e1(0x0), v6e0
    0x6e6: v6e6(0x8) = CONST 
    0x6e8: v6e8(0x20) = CONST 
    0x6ec: MSTORE v6e8(0x20), v6e6(0x8)
    0x6ed: v6ed(0x40) = CONST 
    0x6f1: v6f1 = SHA3 v6e1(0x0), v6ed(0x40)
    0x6f2: v6f2 = SLOAD v6f1
    0x6f5: v6f5 = AND v6dd(0xffffffffffffffffffffffffffffffffffffffff), v6f2
    0x6f7: MSTORE v6e1(0x0), v6f5
    0x6f8: v6f8(0x6) = CONST 
    0x6fb: MSTORE v6e8(0x20), v6f8(0x6)
    0x6fc: v6fc = SHA3 v6e1(0x0), v6ed(0x40)
    0x6fd: SSTORE v6fc, v58f2_0
    0x6fe: v6fe(0x9) = CONST 
    0x700: v700 = SLOAD v6fe(0x9)
    0x701: v701(0x70f) = CONST 
    0x705: v705(0x5912) = CONST 
    0x709: v709(0xa) = CONST 
    0x70b: v70b(0xa7e) = CONST 
    0x70e: v70e_0 = CALLPRIVATE v70b(0xa7e), v709(0xa), v646_0, v705(0x5912)

    Begin block 0x5912
    prev=[0x6d5], succ=[0x70f]
    =================================
    0x5913: v5913(0xa6f) = CONST 
    0x5916: v5916_0 = CALLPRIVATE v5913(0xa6f), v70e_0, v700, v701(0x70f)

    Begin block 0x70f
    prev=[0x5912], succ=[0x55b2]
    =================================
    0x710: v710(0x9) = CONST 
    0x712: SSTORE v710(0x9), v5916_0
    0x713: v713(0x1) = CONST 
    0x715: v715(0xa0) = CONST 
    0x717: v717(0x2) = CONST 
    0x719: v719(0x10000000000000000000000000000000000000000) = EXP v717(0x2), v715(0xa0)
    0x71a: v71a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v719(0x10000000000000000000000000000000000000000), v713(0x1)
    0x71d: v71d = AND v255, v71a(0xffffffffffffffffffffffffffffffffffffffff)
    0x71f: v71f = CALLER 
    0x720: v720 = AND v71f, v71a(0xffffffffffffffffffffffffffffffffffffffff)
    0x721: v721(0x496192b07562340afee67764647e94b51eee7a54ea2fdcea8073da0c0fd315d9) = CONST 
    0x743: v743(0x40) = CONST 
    0x745: v745 = MLOAD v743(0x40)
    0x748: MSTORE v745, v654_0
    0x749: v749(0x20) = CONST 
    0x74b: v74b = ADD v749(0x20), v745
    0x74c: v74c(0x40) = CONST 
    0x74e: v74e = MLOAD v74c(0x40)
    0x751: v751 = SUB v74b, v74e
    0x753: LOG3 v74e, v751, v721(0x496192b07562340afee67764647e94b51eee7a54ea2fdcea8073da0c0fd315d9), v720, v71d
    0x757: JUMP v247(0x55b2)

    Begin block 0x55b2
    prev=[0x70f], succ=[]
    =================================
    0x55b3: STOP 

}

function getMyEggs()() public {
    Begin block 0x25a
    prev=[], succ=[0x261, 0x265]
    =================================
    0x25b: v25b = CALLVALUE 
    0x25c: v25c = ISZERO v25b
    0x25d: v25d(0x265) = CONST 
    0x260: JUMPI v25d(0x265), v25c

    Begin block 0x261
    prev=[0x25a], succ=[]
    =================================
    0x261: v261(0x0) = CONST 
    0x264: REVERT v261(0x0), v261(0x0)

    Begin block 0x265
    prev=[0x25a], succ=[0x55d3]
    =================================
    0x266: v266(0x55d3) = CONST 
    0x269: v269(0x758) = CONST 
    0x26c: v26c_0 = CALLPRIVATE v269(0x758), v266(0x55d3)

    Begin block 0x55d3
    prev=[0x265], succ=[]
    =================================
    0x55d4: v55d4(0x40) = CONST 
    0x55d6: v55d6 = MLOAD v55d4(0x40)
    0x55d9: MSTORE v55d6, v26c_0
    0x55da: v55da(0x20) = CONST 
    0x55dc: v55dc = ADD v55da(0x20), v55d6
    0x55dd: v55dd(0x40) = CONST 
    0x55df: v55df = MLOAD v55dd(0x40)
    0x55e2: v55e2 = SUB v55dc, v55df
    0x55e4: RETURN v55df, v55e2

}

function lastHatch(address)() public {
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
    prev=[0x26d], succ=[0x791]
    =================================
    0x279: v279(0x5604) = CONST 
    0x27c: v27c(0x1) = CONST 
    0x27e: v27e(0xa0) = CONST 
    0x280: v280(0x2) = CONST 
    0x282: v282(0x10000000000000000000000000000000000000000) = EXP v280(0x2), v27e(0xa0)
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = SUB v282(0x10000000000000000000000000000000000000000), v27c(0x1)
    0x284: v284(0x4) = CONST 
    0x286: v286 = CALLDATALOAD v284(0x4)
    0x287: v287 = AND v286, v283(0xffffffffffffffffffffffffffffffffffffffff)
    0x288: v288(0x791) = CONST 
    0x28b: JUMP v288(0x791)

    Begin block 0x791
    prev=[0x278], succ=[0x5604]
    =================================
    0x792: v792(0x7) = CONST 
    0x794: v794(0x20) = CONST 
    0x796: MSTORE v794(0x20), v792(0x7)
    0x797: v797(0x0) = CONST 
    0x79b: MSTORE v797(0x0), v287
    0x79c: v79c(0x40) = CONST 
    0x79f: v79f = SHA3 v797(0x0), v79c(0x40)
    0x7a0: v7a0 = SLOAD v79f
    0x7a2: JUMP v279(0x5604)

    Begin block 0x5604
    prev=[0x791], succ=[]
    =================================
    0x5605: v5605(0x40) = CONST 
    0x5607: v5607 = MLOAD v5605(0x40)
    0x560a: MSTORE v5607, v7a0
    0x560b: v560b(0x20) = CONST 
    0x560d: v560d = ADD v560b(0x20), v5607
    0x560e: v560e(0x40) = CONST 
    0x5610: v5610 = MLOAD v560e(0x40)
    0x5613: v5613 = SUB v560d, v5610
    0x5615: RETURN v5610, v5613

}

function setFreeAlien(uint16)() public {
    Begin block 0x28c
    prev=[], succ=[0x293, 0x297]
    =================================
    0x28d: v28d = CALLVALUE 
    0x28e: v28e = ISZERO v28d
    0x28f: v28f(0x297) = CONST 
    0x292: JUMPI v28f(0x297), v28e

    Begin block 0x293
    prev=[0x28c], succ=[]
    =================================
    0x293: v293(0x0) = CONST 
    0x296: REVERT v293(0x0), v293(0x0)

    Begin block 0x297
    prev=[0x28c], succ=[0x7a3]
    =================================
    0x298: v298(0x5635) = CONST 
    0x29b: v29b(0xffff) = CONST 
    0x29e: v29e(0x4) = CONST 
    0x2a0: v2a0 = CALLDATALOAD v29e(0x4)
    0x2a1: v2a1 = AND v2a0, v29b(0xffff)
    0x2a2: v2a2(0x7a3) = CONST 
    0x2a5: JUMP v2a2(0x7a3)

    Begin block 0x7a3
    prev=[0x297], succ=[0x7bf, 0x7c3]
    =================================
    0x7a4: v7a4(0x4) = CONST 
    0x7a6: v7a6 = SLOAD v7a4(0x4)
    0x7a7: v7a7 = CALLER 
    0x7a8: v7a8(0x1) = CONST 
    0x7aa: v7aa(0xa0) = CONST 
    0x7ac: v7ac(0x2) = CONST 
    0x7ae: v7ae(0x10000000000000000000000000000000000000000) = EXP v7ac(0x2), v7aa(0xa0)
    0x7af: v7af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ae(0x10000000000000000000000000000000000000000), v7a8(0x1)
    0x7b2: v7b2 = AND v7af(0xffffffffffffffffffffffffffffffffffffffff), v7a7
    0x7b3: v7b3(0x100) = CONST 
    0x7b8: v7b8 = DIV v7a6, v7b3(0x100)
    0x7b9: v7b9 = AND v7b8, v7af(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ba: v7ba = EQ v7b9, v7b2
    0x7bb: v7bb(0x7c3) = CONST 
    0x7be: JUMPI v7bb(0x7c3), v7ba

    Begin block 0x7bf
    prev=[0x7a3], succ=[]
    =================================
    0x7bf: v7bf(0x0) = CONST 
    0x7c2: REVERT v7bf(0x0), v7bf(0x0)

    Begin block 0x7c3
    prev=[0x7a3], succ=[0x7d1, 0x7d5]
    =================================
    0x7c4: v7c4(0xa) = CONST 
    0x7c6: v7c6(0xffff) = CONST 
    0x7ca: v7ca = AND v2a1, v7c6(0xffff)
    0x7cb: v7cb = LT v7ca, v7c4(0xa)
    0x7cc: v7cc = ISZERO v7cb
    0x7cd: v7cd(0x7d5) = CONST 
    0x7d0: JUMPI v7cd(0x7d5), v7cc

    Begin block 0x7d1
    prev=[0x7c3], succ=[]
    =================================
    0x7d1: v7d1(0x0) = CONST 
    0x7d4: REVERT v7d1(0x0), v7d1(0x0)

    Begin block 0x7d5
    prev=[0x7c3], succ=[0x5635]
    =================================
    0x7d6: v7d6(0xffff) = CONST 
    0x7d9: v7d9 = AND v7d6(0xffff), v2a1
    0x7da: v7da(0x1) = CONST 
    0x7dc: SSTORE v7da(0x1), v7d9
    0x7dd: JUMP v298(0x5635)

    Begin block 0x5635
    prev=[0x7d5], succ=[]
    =================================
    0x5636: STOP 

}

function buyEggs()() public {
    Begin block 0x2a6
    prev=[], succ=[0x7de]
    =================================
    0x2a7: v2a7(0x5656) = CONST 
    0x2aa: v2aa(0x7de) = CONST 
    0x2ad: JUMP v2aa(0x7de)

    Begin block 0x7de
    prev=[0x2a6], succ=[0x7f0, 0x7f4]
    =================================
    0x7df: v7df(0x4) = CONST 
    0x7e1: v7e1 = SLOAD v7df(0x4)
    0x7e2: v7e2(0x0) = CONST 
    0x7e7: v7e7(0xff) = CONST 
    0x7e9: v7e9 = AND v7e7(0xff), v7e1
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb = ISZERO v7ea
    0x7ec: v7ec(0x7f4) = CONST 
    0x7ef: JUMPI v7ec(0x7f4), v7eb

    Begin block 0x7f0
    prev=[0x7de], succ=[]
    =================================
    0x7f0: v7f0(0x0) = CONST 
    0x7f3: REVERT v7f0(0x0), v7f0(0x0)

    Begin block 0x7f4
    prev=[0x7de], succ=[0x80c]
    =================================
    0x7f5: v7f5(0x811) = CONST 
    0x7f8: v7f8 = CALLVALUE 
    0x7f9: v7f9(0x80c) = CONST 
    0x7fc: v7fc = ADDRESS 
    0x7fd: v7fd(0x1) = CONST 
    0x7ff: v7ff(0xa0) = CONST 
    0x801: v801(0x2) = CONST 
    0x803: v803(0x10000000000000000000000000000000000000000) = EXP v801(0x2), v7ff(0xa0)
    0x804: v804(0xffffffffffffffffffffffffffffffffffffffff) = SUB v803(0x10000000000000000000000000000000000000000), v7fd(0x1)
    0x805: v805 = AND v804(0xffffffffffffffffffffffffffffffffffffffff), v7fc
    0x806: v806 = BALANCE v805
    0x807: v807 = CALLVALUE 
    0x808: v808(0xa95) = CONST 
    0x80b: v80b_0 = CALLPRIVATE v808(0xa95), v807, v806, v7f9(0x80c)

    Begin block 0x80c
    prev=[0x7f4], succ=[0x811]
    =================================
    0x80d: v80d(0x41a) = CONST 
    0x810: v810_0 = CALLPRIVATE v80d(0x41a), v80b_0, v7f8, v7f5(0x811)

    Begin block 0x811
    prev=[0x80c], succ=[0x81c]
    =================================
    0x814: v814(0x81c) = CONST 
    0x817: v817 = CALLVALUE 
    0x818: v818(0x587) = CONST 
    0x81b: v81b_0 = CALLPRIVATE v818(0x587), v817, v814(0x81c)

    Begin block 0x81c
    prev=[0x811], succ=[0x82b]
    =================================
    0x81f: v81f(0x830) = CONST 
    0x823: v823(0x82b) = CONST 
    0x827: v827(0x587) = CONST 
    0x82a: v82a_0 = CALLPRIVATE v827(0x587), v810_0, v823(0x82b)

    Begin block 0x82b
    prev=[0x81c], succ=[0x830]
    =================================
    0x82c: v82c(0xa95) = CONST 
    0x82f: v82f_0 = CALLPRIVATE v82c(0xa95), v82a_0, v810_0, v81f(0x830)

    Begin block 0x830
    prev=[0x82b], succ=[0x867, 0x86b]
    =================================
    0x831: v831(0x4) = CONST 
    0x833: v833 = SLOAD v831(0x4)
    0x837: v837(0x100) = CONST 
    0x83b: v83b = DIV v833, v837(0x100)
    0x83c: v83c(0x1) = CONST 
    0x83e: v83e(0xa0) = CONST 
    0x840: v840(0x2) = CONST 
    0x842: v842(0x10000000000000000000000000000000000000000) = EXP v840(0x2), v83e(0xa0)
    0x843: v843(0xffffffffffffffffffffffffffffffffffffffff) = SUB v842(0x10000000000000000000000000000000000000000), v83c(0x1)
    0x844: v844 = AND v843(0xffffffffffffffffffffffffffffffffffffffff), v83b
    0x845: v845(0x8fc) = CONST 
    0x849: v849 = ISZERO v81b_0
    0x84a: v84a = MUL v849, v845(0x8fc)
    0x84c: v84c(0x40) = CONST 
    0x84e: v84e = MLOAD v84c(0x40)
    0x84f: v84f(0x0) = CONST 
    0x851: v851(0x40) = CONST 
    0x853: v853 = MLOAD v851(0x40)
    0x856: v856 = SUB v84e, v853
    0x85b: v85b = CALL v84a, v844, v81b_0, v853, v856, v853, v84f(0x0)
    0x861: v861 = ISZERO v85b
    0x862: v862 = ISZERO v861
    0x863: v863(0x86b) = CONST 
    0x866: JUMPI v863(0x86b), v862

    Begin block 0x867
    prev=[0x830], succ=[]
    =================================
    0x867: v867(0x0) = CONST 
    0x86a: REVERT v867(0x0), v867(0x0)

    Begin block 0x86b
    prev=[0x830], succ=[0x88e]
    =================================
    0x86c: v86c(0x1) = CONST 
    0x86e: v86e(0xa0) = CONST 
    0x870: v870(0x2) = CONST 
    0x872: v872(0x10000000000000000000000000000000000000000) = EXP v870(0x2), v86e(0xa0)
    0x873: v873(0xffffffffffffffffffffffffffffffffffffffff) = SUB v872(0x10000000000000000000000000000000000000000), v86c(0x1)
    0x874: v874 = CALLER 
    0x875: v875 = AND v874, v873(0xffffffffffffffffffffffffffffffffffffffff)
    0x876: v876(0x0) = CONST 
    0x87a: MSTORE v876(0x0), v875
    0x87b: v87b(0x6) = CONST 
    0x87d: v87d(0x20) = CONST 
    0x87f: MSTORE v87d(0x20), v87b(0x6)
    0x880: v880(0x40) = CONST 
    0x883: v883 = SHA3 v876(0x0), v880(0x40)
    0x884: v884 = SLOAD v883
    0x885: v885(0x88e) = CONST 
    0x88a: v88a(0xa6f) = CONST 
    0x88d: v88d_0 = CALLPRIVATE v88a(0xa6f), v82f_0, v884, v885(0x88e)

    Begin block 0x88e
    prev=[0x86b], succ=[0x5656]
    =================================
    0x88f: v88f(0x1) = CONST 
    0x891: v891(0xa0) = CONST 
    0x893: v893(0x2) = CONST 
    0x895: v895(0x10000000000000000000000000000000000000000) = EXP v893(0x2), v891(0xa0)
    0x896: v896(0xffffffffffffffffffffffffffffffffffffffff) = SUB v895(0x10000000000000000000000000000000000000000), v88f(0x1)
    0x897: v897 = CALLER 
    0x898: v898 = AND v897, v896(0xffffffffffffffffffffffffffffffffffffffff)
    0x899: v899(0x0) = CONST 
    0x89d: MSTORE v899(0x0), v898
    0x89e: v89e(0x6) = CONST 
    0x8a0: v8a0(0x20) = CONST 
    0x8a2: MSTORE v8a0(0x20), v89e(0x6)
    0x8a3: v8a3(0x40) = CONST 
    0x8a8: v8a8 = SHA3 v899(0x0), v8a3(0x40)
    0x8ac: SSTORE v8a8, v88d_0
    0x8ae: v8ae(0x7b6331640beaea5e54363de30ce55f1f6e4e8d2ed499e96a1308353fecd01edf) = CONST 
    0x8d2: v8d2 = CALLVALUE 
    0x8d4: v8d4 = MLOAD v8a3(0x40)
    0x8d7: MSTORE v8d4, v82f_0
    0x8d8: v8d8(0x20) = CONST 
    0x8db: v8db = ADD v8d4, v8d8(0x20)
    0x8dc: MSTORE v8db, v8d2
    0x8dd: v8dd(0x40) = CONST 
    0x8e1: v8e1 = ADD v8dd(0x40), v8d4
    0x8e3: v8e3 = MLOAD v8dd(0x40)
    0x8e6: v8e6 = SUB v8e1, v8e3
    0x8e8: LOG2 v8e3, v8e6, v8ae(0x7b6331640beaea5e54363de30ce55f1f6e4e8d2ed499e96a1308353fecd01edf), v898
    0x8eb: JUMP v2a7(0x5656)

    Begin block 0x5656
    prev=[0x88e], succ=[]
    =================================
    0x5657: STOP 

}

function claimedEggs(address)() public {
    Begin block 0x2ae
    prev=[], succ=[0x2b5, 0x2b9]
    =================================
    0x2af: v2af = CALLVALUE 
    0x2b0: v2b0 = ISZERO v2af
    0x2b1: v2b1(0x2b9) = CONST 
    0x2b4: JUMPI v2b1(0x2b9), v2b0

    Begin block 0x2b5
    prev=[0x2ae], succ=[]
    =================================
    0x2b5: v2b5(0x0) = CONST 
    0x2b8: REVERT v2b5(0x0), v2b5(0x0)

    Begin block 0x2b9
    prev=[0x2ae], succ=[0x8ec]
    =================================
    0x2ba: v2ba(0x5677) = CONST 
    0x2bd: v2bd(0x1) = CONST 
    0x2bf: v2bf(0xa0) = CONST 
    0x2c1: v2c1(0x2) = CONST 
    0x2c3: v2c3(0x10000000000000000000000000000000000000000) = EXP v2c1(0x2), v2bf(0xa0)
    0x2c4: v2c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c3(0x10000000000000000000000000000000000000000), v2bd(0x1)
    0x2c5: v2c5(0x4) = CONST 
    0x2c7: v2c7 = CALLDATALOAD v2c5(0x4)
    0x2c8: v2c8 = AND v2c7, v2c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c9: v2c9(0x8ec) = CONST 
    0x2cc: JUMP v2c9(0x8ec)

    Begin block 0x8ec
    prev=[0x2b9], succ=[0x5677]
    =================================
    0x8ed: v8ed(0x6) = CONST 
    0x8ef: v8ef(0x20) = CONST 
    0x8f1: MSTORE v8ef(0x20), v8ed(0x6)
    0x8f2: v8f2(0x0) = CONST 
    0x8f6: MSTORE v8f2(0x0), v2c8
    0x8f7: v8f7(0x40) = CONST 
    0x8fa: v8fa = SHA3 v8f2(0x0), v8f7(0x40)
    0x8fb: v8fb = SLOAD v8fa
    0x8fd: JUMP v2ba(0x5677)

    Begin block 0x5677
    prev=[0x8ec], succ=[]
    =================================
    0x5678: v5678(0x40) = CONST 
    0x567a: v567a = MLOAD v5678(0x40)
    0x567d: MSTORE v567a, v8fb
    0x567e: v567e(0x20) = CONST 
    0x5680: v5680 = ADD v567e(0x20), v567a
    0x5681: v5681(0x40) = CONST 
    0x5683: v5683 = MLOAD v5681(0x40)
    0x5686: v5686 = SUB v5680, v5683
    0x5688: RETURN v5683, v5686

}

function hatcheryAlien(address)() public {
    Begin block 0x2cd
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2ce: v2ce = CALLVALUE 
    0x2cf: v2cf = ISZERO v2ce
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cd], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cd], succ=[0x8fe]
    =================================
    0x2d9: v2d9(0x56a8) = CONST 
    0x2dc: v2dc(0x1) = CONST 
    0x2de: v2de(0xa0) = CONST 
    0x2e0: v2e0(0x2) = CONST 
    0x2e2: v2e2(0x10000000000000000000000000000000000000000) = EXP v2e0(0x2), v2de(0xa0)
    0x2e3: v2e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e2(0x10000000000000000000000000000000000000000), v2dc(0x1)
    0x2e4: v2e4(0x4) = CONST 
    0x2e6: v2e6 = CALLDATALOAD v2e4(0x4)
    0x2e7: v2e7 = AND v2e6, v2e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e8: v2e8(0x8fe) = CONST 
    0x2eb: JUMP v2e8(0x8fe)

    Begin block 0x8fe
    prev=[0x2d8], succ=[0x56a8]
    =================================
    0x8ff: v8ff(0x5) = CONST 
    0x901: v901(0x20) = CONST 
    0x903: MSTORE v901(0x20), v8ff(0x5)
    0x904: v904(0x0) = CONST 
    0x908: MSTORE v904(0x0), v2e7
    0x909: v909(0x40) = CONST 
    0x90c: v90c = SHA3 v904(0x0), v909(0x40)
    0x90d: v90d = SLOAD v90c
    0x90f: JUMP v2d9(0x56a8)

    Begin block 0x56a8
    prev=[0x8fe], succ=[]
    =================================
    0x56a9: v56a9(0x40) = CONST 
    0x56ab: v56ab = MLOAD v56a9(0x40)
    0x56ae: MSTORE v56ab, v90d
    0x56af: v56af(0x20) = CONST 
    0x56b1: v56b1 = ADD v56af(0x20), v56ab
    0x56b2: v56b2(0x40) = CONST 
    0x56b4: v56b4 = MLOAD v56b2(0x40)
    0x56b7: v56b7 = SUB v56b1, v56b4
    0x56b9: RETURN v56b4, v56b7

}

function calculateEggBuySimple(uint256)() public {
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
    prev=[0x2ec], succ=[0x56d9]
    =================================
    0x2f8: v2f8(0x56d9) = CONST 
    0x2fb: v2fb(0x4) = CONST 
    0x2fd: v2fd = CALLDATALOAD v2fb(0x4)
    0x2fe: v2fe(0x910) = CONST 
    0x301: v301_0 = CALLPRIVATE v2fe(0x910), v2fd, v2f8(0x56d9)

    Begin block 0x56d9
    prev=[0x2f7], succ=[]
    =================================
    0x56da: v56da(0x40) = CONST 
    0x56dc: v56dc = MLOAD v56da(0x40)
    0x56df: MSTORE v56dc, v301_0
    0x56e0: v56e0(0x20) = CONST 
    0x56e2: v56e2 = ADD v56e0(0x20), v56dc
    0x56e3: v56e3(0x40) = CONST 
    0x56e5: v56e5 = MLOAD v56e3(0x40)
    0x56e8: v56e8 = SUB v56e2, v56e5
    0x56ea: RETURN v56e5, v56e8

}

function calculateEggSell(uint256)() public {
    Begin block 0x302
    prev=[], succ=[0x309, 0x30d]
    =================================
    0x303: v303 = CALLVALUE 
    0x304: v304 = ISZERO v303
    0x305: v305(0x30d) = CONST 
    0x308: JUMPI v305(0x30d), v304

    Begin block 0x309
    prev=[0x302], succ=[]
    =================================
    0x309: v309(0x0) = CONST 
    0x30c: REVERT v309(0x0), v309(0x0)

    Begin block 0x30d
    prev=[0x302], succ=[0x570a]
    =================================
    0x30e: v30e(0x570a) = CONST 
    0x311: v311(0x4) = CONST 
    0x313: v313 = CALLDATALOAD v311(0x4)
    0x314: v314(0x926) = CONST 
    0x317: v317_0 = CALLPRIVATE v314(0x926), v313, v30e(0x570a)

    Begin block 0x570a
    prev=[0x30d], succ=[]
    =================================
    0x570b: v570b(0x40) = CONST 
    0x570d: v570d = MLOAD v570b(0x40)
    0x5710: MSTORE v570d, v317_0
    0x5711: v5711(0x20) = CONST 
    0x5713: v5713 = ADD v5711(0x20), v570d
    0x5714: v5714(0x40) = CONST 
    0x5716: v5716 = MLOAD v5714(0x40)
    0x5719: v5719 = SUB v5713, v5716
    0x571b: RETURN v5716, v5719

}

function EGGS_TO_HATCH_1ALIEN()() public {
    Begin block 0x318
    prev=[], succ=[0x31f, 0x323]
    =================================
    0x319: v319 = CALLVALUE 
    0x31a: v31a = ISZERO v319
    0x31b: v31b(0x323) = CONST 
    0x31e: JUMPI v31b(0x323), v31a

    Begin block 0x31f
    prev=[0x318], succ=[]
    =================================
    0x31f: v31f(0x0) = CONST 
    0x322: REVERT v31f(0x0), v31f(0x0)

    Begin block 0x323
    prev=[0x318], succ=[0x93f]
    =================================
    0x324: v324(0x573b) = CONST 
    0x327: v327(0x93f) = CONST 
    0x32a: JUMP v327(0x93f)

    Begin block 0x93f
    prev=[0x323], succ=[0x573b]
    =================================
    0x940: v940(0x0) = CONST 
    0x942: v942 = SLOAD v940(0x0)
    0x944: JUMP v324(0x573b)

    Begin block 0x573b
    prev=[0x93f], succ=[]
    =================================
    0x573c: v573c(0x40) = CONST 
    0x573e: v573e = MLOAD v573c(0x40)
    0x5741: MSTORE v573e, v942
    0x5742: v5742(0x20) = CONST 
    0x5744: v5744 = ADD v5742(0x20), v573e
    0x5745: v5745(0x40) = CONST 
    0x5747: v5747 = MLOAD v5745(0x40)
    0x574a: v574a = SUB v5744, v5747
    0x574c: RETURN v5747, v574a

}

function referrals(address)() public {
    Begin block 0x32b
    prev=[], succ=[0x332, 0x336]
    =================================
    0x32c: v32c = CALLVALUE 
    0x32d: v32d = ISZERO v32c
    0x32e: v32e(0x336) = CONST 
    0x331: JUMPI v32e(0x336), v32d

    Begin block 0x332
    prev=[0x32b], succ=[]
    =================================
    0x332: v332(0x0) = CONST 
    0x335: REVERT v332(0x0), v332(0x0)

    Begin block 0x336
    prev=[0x32b], succ=[0x945]
    =================================
    0x337: v337(0x576c) = CONST 
    0x33a: v33a(0x1) = CONST 
    0x33c: v33c(0xa0) = CONST 
    0x33e: v33e(0x2) = CONST 
    0x340: v340(0x10000000000000000000000000000000000000000) = EXP v33e(0x2), v33c(0xa0)
    0x341: v341(0xffffffffffffffffffffffffffffffffffffffff) = SUB v340(0x10000000000000000000000000000000000000000), v33a(0x1)
    0x342: v342(0x4) = CONST 
    0x344: v344 = CALLDATALOAD v342(0x4)
    0x345: v345 = AND v344, v341(0xffffffffffffffffffffffffffffffffffffffff)
    0x346: v346(0x945) = CONST 
    0x349: JUMP v346(0x945)

    Begin block 0x945
    prev=[0x336], succ=[0x576c]
    =================================
    0x946: v946(0x8) = CONST 
    0x948: v948(0x20) = CONST 
    0x94a: MSTORE v948(0x20), v946(0x8)
    0x94b: v94b(0x0) = CONST 
    0x94f: MSTORE v94b(0x0), v345
    0x950: v950(0x40) = CONST 
    0x953: v953 = SHA3 v94b(0x0), v950(0x40)
    0x954: v954 = SLOAD v953
    0x955: v955(0x1) = CONST 
    0x957: v957(0xa0) = CONST 
    0x959: v959(0x2) = CONST 
    0x95b: v95b(0x10000000000000000000000000000000000000000) = EXP v959(0x2), v957(0xa0)
    0x95c: v95c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95b(0x10000000000000000000000000000000000000000), v955(0x1)
    0x95d: v95d = AND v95c(0xffffffffffffffffffffffffffffffffffffffff), v954
    0x95f: JUMP v337(0x576c)

    Begin block 0x576c
    prev=[0x945], succ=[]
    =================================
    0x576d: v576d(0x40) = CONST 
    0x576f: v576f = MLOAD v576d(0x40)
    0x5770: v5770(0x1) = CONST 
    0x5772: v5772(0xa0) = CONST 
    0x5774: v5774(0x2) = CONST 
    0x5776: v5776(0x10000000000000000000000000000000000000000) = EXP v5774(0x2), v5772(0xa0)
    0x5777: v5777(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5776(0x10000000000000000000000000000000000000000), v5770(0x1)
    0x577a: v577a = AND v95d, v5777(0xffffffffffffffffffffffffffffffffffffffff)
    0x577c: MSTORE v576f, v577a
    0x577d: v577d(0x20) = CONST 
    0x577f: v577f = ADD v577d(0x20), v576f
    0x5780: v5780(0x40) = CONST 
    0x5782: v5782 = MLOAD v5780(0x40)
    0x5785: v5785 = SUB v577f, v5782
    0x5787: RETURN v5782, v5785

}

function getMyAlien()() public {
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
    prev=[0x34a], succ=[0x960]
    =================================
    0x356: v356(0x57a7) = CONST 
    0x359: v359(0x960) = CONST 
    0x35c: JUMP v359(0x960)

    Begin block 0x960
    prev=[0x355], succ=[0x57a7]
    =================================
    0x961: v961(0x1) = CONST 
    0x963: v963(0xa0) = CONST 
    0x965: v965(0x2) = CONST 
    0x967: v967(0x10000000000000000000000000000000000000000) = EXP v965(0x2), v963(0xa0)
    0x968: v968(0xffffffffffffffffffffffffffffffffffffffff) = SUB v967(0x10000000000000000000000000000000000000000), v961(0x1)
    0x969: v969 = CALLER 
    0x96a: v96a = AND v969, v968(0xffffffffffffffffffffffffffffffffffffffff)
    0x96b: v96b(0x0) = CONST 
    0x96f: MSTORE v96b(0x0), v96a
    0x970: v970(0x5) = CONST 
    0x972: v972(0x20) = CONST 
    0x974: MSTORE v972(0x20), v970(0x5)
    0x975: v975(0x40) = CONST 
    0x978: v978 = SHA3 v96b(0x0), v975(0x40)
    0x979: v979 = SLOAD v978
    0x97b: JUMP v356(0x57a7)

    Begin block 0x57a7
    prev=[0x960], succ=[]
    =================================
    0x57a8: v57a8(0x40) = CONST 
    0x57aa: v57aa = MLOAD v57a8(0x40)
    0x57ad: MSTORE v57aa, v979
    0x57ae: v57ae(0x20) = CONST 
    0x57b0: v57b0 = ADD v57ae(0x20), v57aa
    0x57b1: v57b1(0x40) = CONST 
    0x57b3: v57b3 = MLOAD v57b1(0x40)
    0x57b6: v57b6 = SUB v57b0, v57b3
    0x57b8: RETURN v57b3, v57b6

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x35d
    prev=[], succ=[0x364, 0x368]
    =================================
    0x35e: v35e = CALLVALUE 
    0x35f: v35f = ISZERO v35e
    0x360: v360(0x368) = CONST 
    0x363: JUMPI v360(0x368), v35f

    Begin block 0x364
    prev=[0x35d], succ=[]
    =================================
    0x364: v364(0x0) = CONST 
    0x367: REVERT v364(0x0), v364(0x0)

    Begin block 0x368
    prev=[0x35d], succ=[0x57d8]
    =================================
    0x369: v369(0x57d8) = CONST 
    0x36c: v36c(0x1) = CONST 
    0x36e: v36e(0xa0) = CONST 
    0x370: v370(0x2) = CONST 
    0x372: v372(0x10000000000000000000000000000000000000000) = EXP v370(0x2), v36e(0xa0)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = SUB v372(0x10000000000000000000000000000000000000000), v36c(0x1)
    0x374: v374(0x4) = CONST 
    0x376: v376 = CALLDATALOAD v374(0x4)
    0x377: v377 = AND v376, v373(0xffffffffffffffffffffffffffffffffffffffff)
    0x378: v378(0x97c) = CONST 
    0x37b: v37b_0 = CALLPRIVATE v378(0x97c), v377, v369(0x57d8)

    Begin block 0x57d8
    prev=[0x368], succ=[]
    =================================
    0x57d9: v57d9(0x40) = CONST 
    0x57db: v57db = MLOAD v57d9(0x40)
    0x57de: MSTORE v57db, v37b_0
    0x57df: v57df(0x20) = CONST 
    0x57e1: v57e1 = ADD v57df(0x20), v57db
    0x57e2: v57e2(0x40) = CONST 
    0x57e4: v57e4 = MLOAD v57e2(0x40)
    0x57e7: v57e7 = SUB v57e1, v57e4
    0x57e9: RETURN v57e4, v57e7

}

function STARTING_ALIEN()() public {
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
    prev=[0x37c], succ=[0x9d3]
    =================================
    0x388: v388(0x5809) = CONST 
    0x38b: v38b(0x9d3) = CONST 
    0x38e: JUMP v38b(0x9d3)

    Begin block 0x9d3
    prev=[0x387], succ=[0x5809]
    =================================
    0x9d4: v9d4(0x1) = CONST 
    0x9d6: v9d6 = SLOAD v9d4(0x1)
    0x9d8: JUMP v388(0x5809)

    Begin block 0x5809
    prev=[0x9d3], succ=[]
    =================================
    0x580a: v580a(0x40) = CONST 
    0x580c: v580c = MLOAD v580a(0x40)
    0x580f: MSTORE v580c, v9d6
    0x5810: v5810(0x20) = CONST 
    0x5812: v5812 = ADD v5810(0x20), v580c
    0x5813: v5813(0x40) = CONST 
    0x5815: v5815 = MLOAD v5813(0x40)
    0x5818: v5818 = SUB v5812, v5815
    0x581a: RETURN v5815, v5818

}

function getFreeAlien()() public {
    Begin block 0x38f
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x390: v390 = CALLVALUE 
    0x391: v391 = ISZERO v390
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38f], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38f], succ=[0x9d9]
    =================================
    0x39b: v39b(0x583a) = CONST 
    0x39e: v39e(0x9d9) = CONST 
    0x3a1: JUMP v39e(0x9d9)

    Begin block 0x9d9
    prev=[0x39a], succ=[0x9e6, 0x9ea]
    =================================
    0x9da: v9da(0x4) = CONST 
    0x9dc: v9dc = SLOAD v9da(0x4)
    0x9dd: v9dd(0xff) = CONST 
    0x9df: v9df = AND v9dd(0xff), v9dc
    0x9e0: v9e0 = ISZERO v9df
    0x9e1: v9e1 = ISZERO v9e0
    0x9e2: v9e2(0x9ea) = CONST 
    0x9e5: JUMPI v9e2(0x9ea), v9e1

    Begin block 0x9e6
    prev=[0x9d9], succ=[]
    =================================
    0x9e6: v9e6(0x0) = CONST 
    0x9e9: REVERT v9e6(0x0), v9e6(0x0)

    Begin block 0x9ea
    prev=[0x9d9], succ=[0xa09, 0xa0d]
    =================================
    0x9eb: v9eb(0x1) = CONST 
    0x9ed: v9ed(0xa0) = CONST 
    0x9ef: v9ef(0x2) = CONST 
    0x9f1: v9f1(0x10000000000000000000000000000000000000000) = EXP v9ef(0x2), v9ed(0xa0)
    0x9f2: v9f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f1(0x10000000000000000000000000000000000000000), v9eb(0x1)
    0x9f3: v9f3 = CALLER 
    0x9f4: v9f4 = AND v9f3, v9f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f5: v9f5(0x0) = CONST 
    0x9f9: MSTORE v9f5(0x0), v9f4
    0x9fa: v9fa(0x5) = CONST 
    0x9fc: v9fc(0x20) = CONST 
    0x9fe: MSTORE v9fc(0x20), v9fa(0x5)
    0x9ff: v9ff(0x40) = CONST 
    0xa02: va02 = SHA3 v9f5(0x0), v9ff(0x40)
    0xa03: va03 = SLOAD va02
    0xa04: va04 = ISZERO va03
    0xa05: va05(0xa0d) = CONST 
    0xa08: JUMPI va05(0xa0d), va04

    Begin block 0xa09
    prev=[0x9ea], succ=[]
    =================================
    0xa09: va09(0x0) = CONST 
    0xa0c: REVERT va09(0x0), va09(0x0)

    Begin block 0xa0d
    prev=[0x9ea], succ=[0x583a]
    =================================
    0xa0e: va0e(0x1) = CONST 
    0xa10: va10(0xa0) = CONST 
    0xa12: va12(0x2) = CONST 
    0xa14: va14(0x10000000000000000000000000000000000000000) = EXP va12(0x2), va10(0xa0)
    0xa15: va15(0xffffffffffffffffffffffffffffffffffffffff) = SUB va14(0x10000000000000000000000000000000000000000), va0e(0x1)
    0xa16: va16 = CALLER 
    0xa17: va17 = AND va16, va15(0xffffffffffffffffffffffffffffffffffffffff)
    0xa18: va18(0x0) = CONST 
    0xa1c: MSTORE va18(0x0), va17
    0xa1d: va1d(0x7) = CONST 
    0xa1f: va1f(0x20) = CONST 
    0xa23: MSTORE va1f(0x20), va1d(0x7)
    0xa24: va24(0x40) = CONST 
    0xa28: va28 = SHA3 va18(0x0), va24(0x40)
    0xa29: va29 = TIMESTAMP 
    0xa2b: SSTORE va28, va29
    0xa2c: va2c(0x1) = CONST 
    0xa2e: va2e = SLOAD va2c(0x1)
    0xa2f: va2f(0x5) = CONST 
    0xa33: MSTORE va1f(0x20), va2f(0x5)
    0xa36: va36 = SHA3 va18(0x0), va24(0x40)
    0xa37: SSTORE va36, va2e
    0xa38: JUMP v39b(0x583a)

    Begin block 0x583a
    prev=[0xa0d], succ=[]
    =================================
    0x583b: STOP 

}

function 0x3cd(v3cdarg0, v3cdarg1, v3cdarg2, v3cdarg3) private {
    Begin block 0x3cd
    prev=[], succ=[0x3de]
    =================================
    0x3ce: v3ce(0x0) = CONST 
    0x3d0: v3d0(0x412) = CONST 
    0x3d3: v3d3(0x3de) = CONST 
    0x3d6: v3d6(0x2) = CONST 
    0x3d8: v3d8 = SLOAD v3d6(0x2)
    0x3da: v3da(0xa39) = CONST 
    0x3dd: v3dd_0 = CALLPRIVATE v3da(0xa39), v3cdarg0, v3d8, v3d3(0x3de)

    Begin block 0x3de
    prev=[0x3cd], succ=[0x3f6]
    =================================
    0x3df: v3df(0x40d) = CONST 
    0x3e2: v3e2(0x3) = CONST 
    0x3e4: v3e4 = SLOAD v3e2(0x3)
    0x3e5: v3e5(0x585b) = CONST 
    0x3e8: v3e8(0x407) = CONST 
    0x3eb: v3eb(0x3f6) = CONST 
    0x3ee: v3ee(0x2) = CONST 
    0x3f0: v3f0 = SLOAD v3ee(0x2)
    0x3f2: v3f2(0xa39) = CONST 
    0x3f5: v3f5_0 = CALLPRIVATE v3f2(0xa39), v3cdarg1, v3f0, v3eb(0x3f6)

    Begin block 0x3f6
    prev=[0x3de], succ=[0x587f]
    =================================
    0x3f7: v3f7(0x587f) = CONST 
    0x3fa: v3fa(0x3) = CONST 
    0x3fc: v3fc = SLOAD v3fa(0x3)
    0x3fe: v3fe(0xa39) = CONST 
    0x401: v401_0 = CALLPRIVATE v3fe(0xa39), v3cdarg2, v3fc, v3f7(0x587f)

    Begin block 0x587f
    prev=[0x3f6], succ=[0x407]
    =================================
    0x5880: v5880(0xa6f) = CONST 
    0x5883: v5883_0 = CALLPRIVATE v5880(0xa6f), v401_0, v3f5_0, v3e8(0x407)

    Begin block 0x407
    prev=[0x587f], succ=[0x585b]
    =================================
    0x409: v409(0xa7e) = CONST 
    0x40c: v40c_0 = CALLPRIVATE v409(0xa7e), v3cdarg2, v5883_0, v3e5(0x585b)

    Begin block 0x585b
    prev=[0x407], succ=[0x40d]
    =================================
    0x585c: v585c(0xa6f) = CONST 
    0x585f: v585f_0 = CALLPRIVATE v585c(0xa6f), v40c_0, v3e4, v3df(0x40d)

    Begin block 0x40d
    prev=[0x585b], succ=[0x412]
    =================================
    0x40e: v40e(0xa7e) = CONST 
    0x411: v411_0 = CALLPRIVATE v40e(0xa7e), v585f_0, v3dd_0, v3d0(0x412)

    Begin block 0x412
    prev=[0x40d], succ=[]
    =================================
    0x419: RETURNPRIVATE v3cdarg3, v411_0

}

function 0x41a(v41aarg0, v41aarg1, v41aarg2) private {
    Begin block 0x41a
    prev=[], succ=[0x58a3]
    =================================
    0x41b: v41b(0x0) = CONST 
    0x41d: v41d(0x58a3) = CONST 
    0x422: v422(0x9) = CONST 
    0x424: v424 = SLOAD v422(0x9)
    0x425: v425(0x3cd) = CONST 
    0x428: v428_0 = CALLPRIVATE v425(0x3cd), v424, v41aarg0, v41aarg1, v41d(0x58a3)

    Begin block 0x58a3
    prev=[0x41a], succ=[]
    =================================
    0x58a9: RETURNPRIVATE v41aarg2, v428_0

}

function 0x587(v587arg0, v587arg1) private {
    Begin block 0x587
    prev=[], succ=[0x597]
    =================================
    0x588: v588(0x0) = CONST 
    0x58a: v58a(0x58c9) = CONST 
    0x58d: v58d(0x597) = CONST 
    0x591: v591(0x4) = CONST 
    0x593: v593(0xa39) = CONST 
    0x596: v596_0 = CALLPRIVATE v593(0xa39), v591(0x4), v587arg0, v58d(0x597)

    Begin block 0x597
    prev=[0x587], succ=[0x58c9]
    =================================
    0x598: v598(0x64) = CONST 
    0x59a: v59a(0xa7e) = CONST 
    0x59d: v59d_0 = CALLPRIVATE v59a(0xa7e), v598(0x64), v596_0, v58a(0x58c9)

    Begin block 0x58c9
    prev=[0x597], succ=[]
    =================================
    0x58ce: RETURNPRIVATE v587arg1, v59d_0

}

function 0x758(v758arg0) private {
    Begin block 0x758
    prev=[], succ=[0x5936]
    =================================
    0x759: v759(0x0) = CONST 
    0x75b: v75b(0x78c) = CONST 
    0x75e: v75e(0x6) = CONST 
    0x760: v760(0x0) = CONST 
    0x762: v762 = CALLER 
    0x763: v763(0x1) = CONST 
    0x765: v765(0xa0) = CONST 
    0x767: v767(0x2) = CONST 
    0x769: v769(0x10000000000000000000000000000000000000000) = EXP v767(0x2), v765(0xa0)
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v769(0x10000000000000000000000000000000000000000), v763(0x1)
    0x76b: v76b = AND v76a(0xffffffffffffffffffffffffffffffffffffffff), v762
    0x76c: v76c(0x1) = CONST 
    0x76e: v76e(0xa0) = CONST 
    0x770: v770(0x2) = CONST 
    0x772: v772(0x10000000000000000000000000000000000000000) = EXP v770(0x2), v76e(0xa0)
    0x773: v773(0xffffffffffffffffffffffffffffffffffffffff) = SUB v772(0x10000000000000000000000000000000000000000), v76c(0x1)
    0x774: v774 = AND v773(0xffffffffffffffffffffffffffffffffffffffff), v76b
    0x776: MSTORE v760(0x0), v774
    0x777: v777(0x20) = CONST 
    0x779: v779(0x20) = ADD v777(0x20), v760(0x0)
    0x77c: MSTORE v779(0x20), v75e(0x6)
    0x77d: v77d(0x20) = CONST 
    0x77f: v77f(0x40) = ADD v77d(0x20), v779(0x20)
    0x780: v780(0x0) = CONST 
    0x782: v782 = SHA3 v780(0x0), v77f(0x40)
    0x783: v783 = SLOAD v782
    0x784: v784(0x5936) = CONST 
    0x787: v787 = CALLER 
    0x788: v788(0x97c) = CONST 
    0x78b: v78b_0 = CALLPRIVATE v788(0x97c), v787, v784(0x5936)

    Begin block 0x5936
    prev=[0x758], succ=[0x78c]
    =================================
    0x5937: v5937(0xa6f) = CONST 
    0x593a: v593a_0 = CALLPRIVATE v5937(0xa6f), v78b_0, v783, v75b(0x78c)

    Begin block 0x78c
    prev=[0x5936], succ=[]
    =================================
    0x790: RETURNPRIVATE v758arg0, v593a_0

}

function 0x910(v910arg0, v910arg1) private {
    Begin block 0x910
    prev=[], succ=[0x595a]
    =================================
    0x911: v911(0x0) = CONST 
    0x913: v913(0x595a) = CONST 
    0x917: v917 = ADDRESS 
    0x918: v918(0x1) = CONST 
    0x91a: v91a(0xa0) = CONST 
    0x91c: v91c(0x2) = CONST 
    0x91e: v91e(0x10000000000000000000000000000000000000000) = EXP v91c(0x2), v91a(0xa0)
    0x91f: v91f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91e(0x10000000000000000000000000000000000000000), v918(0x1)
    0x920: v920 = AND v91f(0xffffffffffffffffffffffffffffffffffffffff), v917
    0x921: v921 = BALANCE v920
    0x922: v922(0x41a) = CONST 
    0x925: v925_0 = CALLPRIVATE v922(0x41a), v921, v910arg0, v913(0x595a)

    Begin block 0x595a
    prev=[0x910], succ=[]
    =================================
    0x595f: RETURNPRIVATE v910arg1, v925_0

}

function 0x926(v926arg0, v926arg1) private {
    Begin block 0x926
    prev=[], succ=[0x597f]
    =================================
    0x927: v927(0x0) = CONST 
    0x929: v929(0x597f) = CONST 
    0x92d: v92d(0x9) = CONST 
    0x92f: v92f = SLOAD v92d(0x9)
    0x930: v930 = ADDRESS 
    0x931: v931(0x1) = CONST 
    0x933: v933(0xa0) = CONST 
    0x935: v935(0x2) = CONST 
    0x937: v937(0x10000000000000000000000000000000000000000) = EXP v935(0x2), v933(0xa0)
    0x938: v938(0xffffffffffffffffffffffffffffffffffffffff) = SUB v937(0x10000000000000000000000000000000000000000), v931(0x1)
    0x939: v939 = AND v938(0xffffffffffffffffffffffffffffffffffffffff), v930
    0x93a: v93a = BALANCE v939
    0x93b: v93b(0x3cd) = CONST 
    0x93e: v93e_0 = CALLPRIVATE v93b(0x3cd), v93a, v92f, v926arg0, v929(0x597f)

    Begin block 0x597f
    prev=[0x926], succ=[]
    =================================
    0x5984: RETURNPRIVATE v926arg1, v93e_0

}

function 0x97c(v97carg0, v97carg1) private {
    Begin block 0x97c
    prev=[], succ=[0x9a7]
    =================================
    0x97d: v97d(0x0) = CONST 
    0x980: v980 = SLOAD v97d(0x0)
    0x981: v981(0x1) = CONST 
    0x983: v983(0xa0) = CONST 
    0x985: v985(0x2) = CONST 
    0x987: v987(0x10000000000000000000000000000000000000000) = EXP v985(0x2), v983(0xa0)
    0x988: v988(0xffffffffffffffffffffffffffffffffffffffff) = SUB v987(0x10000000000000000000000000000000000000000), v981(0x1)
    0x98a: v98a = AND v97carg0, v988(0xffffffffffffffffffffffffffffffffffffffff)
    0x98c: MSTORE v97d(0x0), v98a
    0x98d: v98d(0x7) = CONST 
    0x98f: v98f(0x20) = CONST 
    0x991: MSTORE v98f(0x20), v98d(0x7)
    0x992: v992(0x40) = CONST 
    0x995: v995 = SHA3 v97d(0x0), v992(0x40)
    0x996: v996 = SLOAD v995
    0x999: v999(0x9ac) = CONST 
    0x99d: v99d(0x9a7) = CONST 
    0x9a1: v9a1 = TIMESTAMP 
    0x9a3: v9a3(0xa95) = CONST 
    0x9a6: v9a6_0 = CALLPRIVATE v9a3(0xa95), v996, v9a1, v99d(0x9a7)

    Begin block 0x9a7
    prev=[0x97c], succ=[0x9ac]
    =================================
    0x9a8: v9a8(0xaa7) = CONST 
    0x9ab: v9ab_0 = CALLPRIVATE v9a8(0xaa7), v9a6_0, v980, v999(0x9ac)

    Begin block 0x9ac
    prev=[0x9a7], succ=[0x59a4]
    =================================
    0x9ad: v9ad(0x1) = CONST 
    0x9af: v9af(0xa0) = CONST 
    0x9b1: v9b1(0x2) = CONST 
    0x9b3: v9b3(0x10000000000000000000000000000000000000000) = EXP v9b1(0x2), v9af(0xa0)
    0x9b4: v9b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b3(0x10000000000000000000000000000000000000000), v9ad(0x1)
    0x9b6: v9b6 = AND v97carg0, v9b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b7: v9b7(0x0) = CONST 
    0x9bb: MSTORE v9b7(0x0), v9b6
    0x9bc: v9bc(0x5) = CONST 
    0x9be: v9be(0x20) = CONST 
    0x9c0: MSTORE v9be(0x20), v9bc(0x5)
    0x9c1: v9c1(0x40) = CONST 
    0x9c4: v9c4 = SHA3 v9b7(0x0), v9c1(0x40)
    0x9c5: v9c5 = SLOAD v9c4
    0x9c9: v9c9(0x59a4) = CONST 
    0x9cf: v9cf(0xa39) = CONST 
    0x9d2: v9d2_0 = CALLPRIVATE v9cf(0xa39), v9c5, v9ab_0, v9c9(0x59a4)

    Begin block 0x59a4
    prev=[0x9ac], succ=[]
    =================================
    0x59aa: RETURNPRIVATE v97carg1, v9d2_0

}

function 0xa39(va39arg0, va39arg1, va39arg2) private {
    Begin block 0xa39
    prev=[], succ=[0xa44, 0xa4c]
    =================================
    0xa3a: va3a(0x0) = CONST 
    0xa3e: va3e = ISZERO va39arg1
    0xa3f: va3f = ISZERO va3e
    0xa40: va40(0xa4c) = CONST 
    0xa43: JUMPI va40(0xa4c), va3f

    Begin block 0xa44
    prev=[0xa39], succ=[0x59ca]
    =================================
    0xa44: va44(0x0) = CONST 
    0xa48: va48(0x59ca) = CONST 
    0xa4b: JUMP va48(0x59ca)

    Begin block 0x59ca
    prev=[0xa44], succ=[]
    =================================
    0x59d0: RETURNPRIVATE va39arg2, va44(0x0)

    Begin block 0xa4c
    prev=[0xa39], succ=[0xa5b, 0xa5c]
    =================================
    0xa50: va50 = MUL va39arg0, va39arg1
    0xa55: va55 = ISZERO va39arg1
    0xa56: va56 = ISZERO va55
    0xa57: va57(0xa5c) = CONST 
    0xa5a: JUMPI va57(0xa5c), va56

    Begin block 0xa5b
    prev=[0xa4c], succ=[]
    =================================
    0xa5b: THROW 

    Begin block 0xa5c
    prev=[0xa4c], succ=[0xa63, 0x59f0]
    =================================
    0xa5d: va5d = DIV va50, va39arg1
    0xa5e: va5e = EQ va5d, va39arg0
    0xa5f: va5f(0x59f0) = CONST 
    0xa62: JUMPI va5f(0x59f0), va5e

    Begin block 0xa63
    prev=[0xa5c], succ=[]
    =================================
    0xa63: THROW 

    Begin block 0x59f0
    prev=[0xa5c], succ=[0x99fa]
    =================================
    0x797c: v797c(0x99fa) = CONST 
    0x799c: JUMP v797c(0x99fa)

    Begin block 0x99fa
    prev=[0x59f0], succ=[]
    =================================
    0x9a00: RETURNPRIVATE va39arg2, va50

}

function 0xa6f(va6farg0, va6farg1, va6farg2) private {
    Begin block 0xa6f
    prev=[], succ=[0xa7d, 0x79bc]
    =================================
    0xa70: va70(0x0) = CONST 
    0xa74: va74 = ADD va6farg0, va6farg1
    0xa77: va77 = LT va74, va6farg1
    0xa78: va78 = ISZERO va77
    0xa79: va79(0x79bc) = CONST 
    0xa7c: JUMPI va79(0x79bc), va78

    Begin block 0xa7d
    prev=[0xa6f], succ=[]
    =================================
    0xa7d: THROW 

    Begin block 0x79bc
    prev=[0xa6f], succ=[0x99d4]
    =================================
    0x9948: v9948(0x99d4) = CONST 
    0x9968: JUMP v9948(0x99d4)

    Begin block 0x99d4
    prev=[0x79bc], succ=[]
    =================================
    0x99da: RETURNPRIVATE va6farg2, va74

}

function 0xa7e(va7earg0, va7earg1, va7earg2) private {
    Begin block 0xa7e
    prev=[], succ=[0xa8b, 0xa8c]
    =================================
    0xa7f: va7f(0x0) = CONST 
    0xa85: va85 = ISZERO va7earg0
    0xa86: va86 = ISZERO va85
    0xa87: va87(0xa8c) = CONST 
    0xa8a: JUMPI va87(0xa8c), va86

    Begin block 0xa8b
    prev=[0xa7e], succ=[]
    =================================
    0xa8b: THROW 

    Begin block 0xa8c
    prev=[0xa7e], succ=[]
    =================================
    0xa8d: va8d = DIV va7earg1, va7earg0
    0xa94: RETURNPRIVATE va7earg2, va8d

}

function 0xa95(va95arg0, va95arg1, va95arg2) private {
    Begin block 0xa95
    prev=[], succ=[0xaa0, 0xaa1]
    =================================
    0xa96: va96(0x0) = CONST 
    0xa9a: va9a = GT va95arg0, va95arg1
    0xa9b: va9b = ISZERO va9a
    0xa9c: va9c(0xaa1) = CONST 
    0xa9f: JUMPI va9c(0xaa1), va9b

    Begin block 0xaa0
    prev=[0xa95], succ=[]
    =================================
    0xaa0: THROW 

    Begin block 0xaa1
    prev=[0xa95], succ=[]
    =================================
    0xaa4: vaa4 = SUB va95arg1, va95arg0
    0xaa6: RETURNPRIVATE va95arg2, vaa4

}

function 0xaa7(vaa7arg0, vaa7arg1, vaa7arg2) private {
    Begin block 0xaa7
    prev=[], succ=[0xab1, 0xab6]
    =================================
    0xaa8: vaa8(0x0) = CONST 
    0xaac: vaac = LT vaa7arg1, vaa7arg0
    0xaad: vaad(0xab6) = CONST 
    0xab0: JUMPI vaad(0xab6), vaac

    Begin block 0xab1
    prev=[0xaa7], succ=[0x9988]
    =================================
    0xab2: vab2(0x9988) = CONST 
    0xab5: JUMP vab2(0x9988)

    Begin block 0x9988
    prev=[0xab1], succ=[]
    =================================
    0x998e: RETURNPRIVATE vaa7arg2, vaa7arg0

    Begin block 0xab6
    prev=[0xaa7], succ=[]
    =================================
    0xabc: RETURNPRIVATE vaa7arg2, vaa7arg1

}

