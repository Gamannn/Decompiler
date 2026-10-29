// ---- Gigahorse recovered facts ----
// Contract: b05_contract_186
// Public functions (34):
//   BuyDoubler()  [0xa82cb091]
//   BuyGold()  [0x400ff9a4]
//   CurrentDevFee()  [0x1ab12b10]
//   CurrentGoldPercentIncrease()  [0xea9c2859]
//   CurrentGoldPrice()  [0x6f253319]
//   CurrentIceDelta()  [0x5c796720]
//   CurrentIcePrice()  [0xca60f409]
//   EGGS_TO_HATCH_1SHRIMP()  [0x732e77d0]
//   GoldOwner()  [0xdda13903]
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
//   getEggsOff(address)  [0xec2c8fec]
//   getEggsSinceLastHatch(address)  [0xd7c8843b]
//   getFreeShrimp()  [0x23b3c771]
//   getMyEggs()  [0x43ce7422]
//   getMyShrimp()  [0xc2127e03]
//   hasDoubler(address)  [0x329ab23]
//   hatchEggs(address)  [0x3ec862a8]
//   hatcheryShrimp(address)  [0x7e2cb974]
//   initialized()  [0x158ef93e]
//   lastHatch(address)  [0x467ece79]
//   marketEggs()  [0x2e9392bb]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellEggs()  [0x3955f0fe]
// Storage (18 entries):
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
//   slot 0xa, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-19, width 20 bytes (address-sized)   [stor0x10_0_19]
// Access-guarded functions (2):
//   getFreeShrimp() guarded by 0x5
//   hatchEggs(address) guarded by 0x8
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x44f58]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2fb58: v2fb58(0x44f58) = CONST 
    0x2fb78: JUMPI v2fb58(0x44f58), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x45958]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x329ab23) = CONST 
    0x3b: v3b = EQ v34, v35(0x329ab23)
    0x30558: v30558(0x45958) = CONST 
    0x30578: JUMPI v30558(0x45958), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x46358]
    =================================
    0x41: v41(0xa0f8168) = CONST 
    0x46: v46 = EQ v41(0xa0f8168), v34
    0x30f58: v30f58(0x46358) = CONST 
    0x30f78: JUMPI v30f58(0x46358), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x46d58]
    =================================
    0x4c: v4c(0x12065fe0) = CONST 
    0x51: v51 = EQ v4c(0x12065fe0), v34
    0x31958: v31958(0x46d58) = CONST 
    0x31978: JUMPI v31958(0x46d58), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x47758]
    =================================
    0x57: v57(0x158ef93e) = CONST 
    0x5c: v5c = EQ v57(0x158ef93e), v34
    0x32358: v32358(0x47758) = CONST 
    0x32378: JUMPI v32358(0x47758), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x48158]
    =================================
    0x62: v62(0x1ab12b10) = CONST 
    0x67: v67 = EQ v62(0x1ab12b10), v34
    0x32d58: v32d58(0x48158) = CONST 
    0x32d78: JUMPI v32d58(0x48158), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x48b58]
    =================================
    0x6d: v6d(0x229824c4) = CONST 
    0x72: v72 = EQ v6d(0x229824c4), v34
    0x33758: v33758(0x48b58) = CONST 
    0x33778: JUMPI v33758(0x48b58), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x49558]
    =================================
    0x78: v78(0x23b3c771) = CONST 
    0x7d: v7d = EQ v78(0x23b3c771), v34
    0x34158: v34158(0x49558) = CONST 
    0x34178: JUMPI v34158(0x49558), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x49f58]
    =================================
    0x83: v83(0x26fd8422) = CONST 
    0x88: v88 = EQ v83(0x26fd8422), v34
    0x34b58: v34b58(0x49f58) = CONST 
    0x34b78: JUMPI v34b58(0x49f58), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x4a958]
    =================================
    0x8e: v8e(0x2e9392bb) = CONST 
    0x93: v93 = EQ v8e(0x2e9392bb), v34
    0x35558: v35558(0x4a958) = CONST 
    0x35578: JUMPI v35558(0x4a958), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x4b358]
    =================================
    0x99: v99(0x3955f0fe) = CONST 
    0x9e: v9e = EQ v99(0x3955f0fe), v34
    0x35f58: v35f58(0x4b358) = CONST 
    0x35f78: JUMPI v35f58(0x4b358), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x4bd58]
    =================================
    0xa4: va4(0x3b653755) = CONST 
    0xa9: va9 = EQ va4(0x3b653755), v34
    0x36958: v36958(0x4bd58) = CONST 
    0x36978: JUMPI v36958(0x4bd58), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x4c758]
    =================================
    0xaf: vaf(0x3bc0461a) = CONST 
    0xb4: vb4 = EQ vaf(0x3bc0461a), v34
    0x37358: v37358(0x4c758) = CONST 
    0x37378: JUMPI v37358(0x4c758), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x4d158]
    =================================
    0xba: vba(0x3ec862a8) = CONST 
    0xbf: vbf = EQ vba(0x3ec862a8), v34
    0x37d58: v37d58(0x4d158) = CONST 
    0x37d78: JUMPI v37d58(0x4d158), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x4db58]
    =================================
    0xc5: vc5(0x400ff9a4) = CONST 
    0xca: vca = EQ vc5(0x400ff9a4), v34
    0x38758: v38758(0x4db58) = CONST 
    0x38778: JUMPI v38758(0x4db58), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x4e558]
    =================================
    0xd0: vd0(0x43ce7422) = CONST 
    0xd5: vd5 = EQ vd0(0x43ce7422), v34
    0x39158: v39158(0x4e558) = CONST 
    0x39178: JUMPI v39158(0x4e558), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x4ef58]
    =================================
    0xdb: vdb(0x467ece79) = CONST 
    0xe0: ve0 = EQ vdb(0x467ece79), v34
    0x39b58: v39b58(0x4ef58) = CONST 
    0x39b78: JUMPI v39b58(0x4ef58), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x4f958]
    =================================
    0xe6: ve6(0x4f74acfe) = CONST 
    0xeb: veb = EQ ve6(0x4f74acfe), v34
    0x3a558: v3a558(0x4f958) = CONST 
    0x3a578: JUMPI v3a558(0x4f958), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x50358]
    =================================
    0xf1: vf1(0x5c796720) = CONST 
    0xf6: vf6 = EQ vf1(0x5c796720), v34
    0x3af58: v3af58(0x50358) = CONST 
    0x3af78: JUMPI v3af58(0x50358), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x50d58]
    =================================
    0xfc: vfc(0x6f253319) = CONST 
    0x101: v101 = EQ vfc(0x6f253319), v34
    0x3b958: v3b958(0x50d58) = CONST 
    0x3b978: JUMPI v3b958(0x50d58), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x51758]
    =================================
    0x107: v107(0x72670361) = CONST 
    0x10c: v10c = EQ v107(0x72670361), v34
    0x3c358: v3c358(0x51758) = CONST 
    0x3c378: JUMPI v3c358(0x51758), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x52158]
    =================================
    0x112: v112(0x732e77d0) = CONST 
    0x117: v117 = EQ v112(0x732e77d0), v34
    0x3cd58: v3cd58(0x52158) = CONST 
    0x3cd78: JUMPI v3cd58(0x52158), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x52b58]
    =================================
    0x11d: v11d(0x7e2cb974) = CONST 
    0x122: v122 = EQ v11d(0x7e2cb974), v34
    0x3d758: v3d758(0x52b58) = CONST 
    0x3d778: JUMPI v3d758(0x52b58), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x53558]
    =================================
    0x128: v128(0x7e56fde5) = CONST 
    0x12d: v12d = EQ v128(0x7e56fde5), v34
    0x3e158: v3e158(0x53558) = CONST 
    0x3e178: JUMPI v3e158(0x53558), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x53f58]
    =================================
    0x133: v133(0x8e316327) = CONST 
    0x138: v138 = EQ v133(0x8e316327), v34
    0x3eb58: v3eb58(0x53f58) = CONST 
    0x3eb78: JUMPI v3eb58(0x53f58), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x54958]
    =================================
    0x13e: v13e(0x9ca423b3) = CONST 
    0x143: v143 = EQ v13e(0x9ca423b3), v34
    0x3f558: v3f558(0x54958) = CONST 
    0x3f578: JUMPI v3f558(0x54958), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x55358]
    =================================
    0x149: v149(0xa82cb091) = CONST 
    0x14e: v14e = EQ v149(0xa82cb091), v34
    0x3ff58: v3ff58(0x55358) = CONST 
    0x3ff78: JUMPI v3ff58(0x55358), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x55d58]
    =================================
    0x154: v154(0xc2127e03) = CONST 
    0x159: v159 = EQ v154(0xc2127e03), v34
    0x40958: v40958(0x55d58) = CONST 
    0x40978: JUMPI v40958(0x55d58), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x56758]
    =================================
    0x15f: v15f(0xca60f409) = CONST 
    0x164: v164 = EQ v15f(0xca60f409), v34
    0x41358: v41358(0x56758) = CONST 
    0x41378: JUMPI v41358(0x56758), v164

    Begin block 0x169
    prev=[0x15e], succ=[0x174, 0x57158]
    =================================
    0x16a: v16a(0xd7c8843b) = CONST 
    0x16f: v16f = EQ v16a(0xd7c8843b), v34
    0x41d58: v41d58(0x57158) = CONST 
    0x41d78: JUMPI v41d58(0x57158), v16f

    Begin block 0x174
    prev=[0x169], succ=[0x17f, 0x57b58]
    =================================
    0x175: v175(0xdda13903) = CONST 
    0x17a: v17a = EQ v175(0xdda13903), v34
    0x42758: v42758(0x57b58) = CONST 
    0x42778: JUMPI v42758(0x57b58), v17a

    Begin block 0x17f
    prev=[0x174], succ=[0x18a, 0x58558]
    =================================
    0x180: v180(0xea9c2859) = CONST 
    0x185: v185 = EQ v180(0xea9c2859), v34
    0x43158: v43158(0x58558) = CONST 
    0x43178: JUMPI v43158(0x58558), v185

    Begin block 0x18a
    prev=[0x17f], succ=[0x195, 0x58f58]
    =================================
    0x18b: v18b(0xec2c8fec) = CONST 
    0x190: v190 = EQ v18b(0xec2c8fec), v34
    0x43b58: v43b58(0x58f58) = CONST 
    0x43b78: JUMPI v43b58(0x58f58), v190

    Begin block 0x195
    prev=[0x18a], succ=[0x44f58, 0x59958]
    =================================
    0x196: v196(0xfb05594f) = CONST 
    0x19b: v19b = EQ v196(0xfb05594f), v34
    0x44558: v44558(0x59958) = CONST 
    0x44578: JUMPI v44558(0x59958), v19b

    Begin block 0x44f58
    prev=[0x0, 0x195], succ=[]
    =================================
    0x44f78: v44f78(0x1a0) = CONST 
    0x44f98: CALLPRIVATE v44f78(0x1a0)

    Begin block 0x59958
    prev=[0x195], succ=[]
    =================================
    0x59978: v59978(0x4d0) = CONST 
    0x59998: CALLPRIVATE v59978(0x4d0)

    Begin block 0x58f58
    prev=[0x18a], succ=[]
    =================================
    0x58f78: v58f78(0x4af) = CONST 
    0x58f98: CALLPRIVATE v58f78(0x4af)

    Begin block 0x58558
    prev=[0x17f], succ=[]
    =================================
    0x58578: v58578(0x49a) = CONST 
    0x58598: CALLPRIVATE v58578(0x49a)

    Begin block 0x57b58
    prev=[0x174], succ=[]
    =================================
    0x57b78: v57b78(0x485) = CONST 
    0x57b98: CALLPRIVATE v57b78(0x485)

    Begin block 0x57158
    prev=[0x169], succ=[]
    =================================
    0x57178: v57178(0x464) = CONST 
    0x57198: CALLPRIVATE v57178(0x464)

    Begin block 0x56758
    prev=[0x15e], succ=[]
    =================================
    0x56778: v56778(0x44f) = CONST 
    0x56798: CALLPRIVATE v56778(0x44f)

    Begin block 0x55d58
    prev=[0x153], succ=[]
    =================================
    0x55d78: v55d78(0x43a) = CONST 
    0x55d98: CALLPRIVATE v55d78(0x43a)

    Begin block 0x55358
    prev=[0x148], succ=[]
    =================================
    0x55378: v55378(0x432) = CONST 
    0x55398: CALLPRIVATE v55378(0x432)

    Begin block 0x54958
    prev=[0x13d], succ=[]
    =================================
    0x54978: v54978(0x411) = CONST 
    0x54998: CALLPRIVATE v54978(0x411)

    Begin block 0x53f58
    prev=[0x132], succ=[]
    =================================
    0x53f78: v53f78(0x3f9) = CONST 
    0x53f98: CALLPRIVATE v53f78(0x3f9)

    Begin block 0x53558
    prev=[0x127], succ=[]
    =================================
    0x53578: v53578(0x3e1) = CONST 
    0x53598: CALLPRIVATE v53578(0x3e1)

    Begin block 0x52b58
    prev=[0x11c], succ=[]
    =================================
    0x52b78: v52b78(0x3c0) = CONST 
    0x52b98: CALLPRIVATE v52b78(0x3c0)

    Begin block 0x52158
    prev=[0x111], succ=[]
    =================================
    0x52178: v52178(0x3ab) = CONST 
    0x52198: CALLPRIVATE v52178(0x3ab)

    Begin block 0x51758
    prev=[0x106], succ=[]
    =================================
    0x51778: v51778(0x38a) = CONST 
    0x51798: CALLPRIVATE v51778(0x38a)

    Begin block 0x50d58
    prev=[0xfb], succ=[]
    =================================
    0x50d78: v50d78(0x375) = CONST 
    0x50d98: CALLPRIVATE v50d78(0x375)

    Begin block 0x50358
    prev=[0xf0], succ=[]
    =================================
    0x50378: v50378(0x360) = CONST 
    0x50398: CALLPRIVATE v50378(0x360)

    Begin block 0x4f958
    prev=[0xe5], succ=[]
    =================================
    0x4f978: v4f978(0x358) = CONST 
    0x4f998: CALLPRIVATE v4f978(0x358)

    Begin block 0x4ef58
    prev=[0xda], succ=[]
    =================================
    0x4ef78: v4ef78(0x337) = CONST 
    0x4ef98: CALLPRIVATE v4ef78(0x337)

    Begin block 0x4e558
    prev=[0xcf], succ=[]
    =================================
    0x4e578: v4e578(0x322) = CONST 
    0x4e598: CALLPRIVATE v4e578(0x322)

    Begin block 0x4db58
    prev=[0xc4], succ=[]
    =================================
    0x4db78: v4db78(0x31a) = CONST 
    0x4db98: CALLPRIVATE v4db78(0x31a)

    Begin block 0x4d158
    prev=[0xb9], succ=[]
    =================================
    0x4d178: v4d178(0x2f9) = CONST 
    0x4d198: CALLPRIVATE v4d178(0x2f9)

    Begin block 0x4c758
    prev=[0xae], succ=[]
    =================================
    0x4c778: v4c778(0x2e1) = CONST 
    0x4c798: CALLPRIVATE v4c778(0x2e1)

    Begin block 0x4bd58
    prev=[0xa3], succ=[]
    =================================
    0x4bd78: v4bd78(0x2d6) = CONST 
    0x4bd98: CALLPRIVATE v4bd78(0x2d6)

    Begin block 0x4b358
    prev=[0x98], succ=[]
    =================================
    0x4b378: v4b378(0x2c1) = CONST 
    0x4b398: CALLPRIVATE v4b378(0x2c1)

    Begin block 0x4a958
    prev=[0x8d], succ=[]
    =================================
    0x4a978: v4a978(0x2ac) = CONST 
    0x4a998: CALLPRIVATE v4a978(0x2ac)

    Begin block 0x49f58
    prev=[0x82], succ=[]
    =================================
    0x49f78: v49f78(0x291) = CONST 
    0x49f98: CALLPRIVATE v49f78(0x291)

    Begin block 0x49558
    prev=[0x77], succ=[]
    =================================
    0x49578: v49578(0x27a) = CONST 
    0x49598: CALLPRIVATE v49578(0x27a)

    Begin block 0x48b58
    prev=[0x6c], succ=[]
    =================================
    0x48b78: v48b78(0x25c) = CONST 
    0x48b98: CALLPRIVATE v48b78(0x25c)

    Begin block 0x48158
    prev=[0x61], succ=[]
    =================================
    0x48178: v48178(0x247) = CONST 
    0x48198: CALLPRIVATE v48178(0x247)

    Begin block 0x47758
    prev=[0x56], succ=[]
    =================================
    0x47778: v47778(0x232) = CONST 
    0x47798: CALLPRIVATE v47778(0x232)

    Begin block 0x46d58
    prev=[0x4b], succ=[]
    =================================
    0x46d78: v46d78(0x20b) = CONST 
    0x46d98: CALLPRIVATE v46d78(0x20b)

    Begin block 0x46358
    prev=[0x40], succ=[]
    =================================
    0x46378: v46378(0x1da) = CONST 
    0x46398: CALLPRIVATE v46378(0x1da)

    Begin block 0x45958
    prev=[0xd], succ=[]
    =================================
    0x45978: v45978(0x1a5) = CONST 
    0x45998: CALLPRIVATE v45978(0x1a5)

}

function fallback()() public {
    Begin block 0x1a0
    prev=[], succ=[]
    =================================
    0x1a1: v1a1(0x0) = CONST 
    0x1a4: REVERT v1a1(0x0), v1a1(0x0)

}

function hasDoubler(address)() public {
    Begin block 0x1a5
    prev=[], succ=[0x1ad, 0x1b1]
    =================================
    0x1a6: v1a6 = CALLVALUE 
    0x1a8: v1a8 = ISZERO v1a6
    0x1a9: v1a9(0x1b1) = CONST 
    0x1ac: JUMPI v1a9(0x1b1), v1a8

    Begin block 0x1ad
    prev=[0x1a5], succ=[]
    =================================
    0x1ad: v1ad(0x0) = CONST 
    0x1b0: REVERT v1ad(0x0), v1ad(0x0)

    Begin block 0x1b1
    prev=[0x1a5], succ=[0x4e5]
    =================================
    0x1b3: v1b3(0xc83c) = CONST 
    0x1b6: v1b6(0x1) = CONST 
    0x1b8: v1b8(0xa0) = CONST 
    0x1ba: v1ba(0x2) = CONST 
    0x1bc: v1bc(0x10000000000000000000000000000000000000000) = EXP v1ba(0x2), v1b8(0xa0)
    0x1bd: v1bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bc(0x10000000000000000000000000000000000000000), v1b6(0x1)
    0x1be: v1be(0x4) = CONST 
    0x1c0: v1c0 = CALLDATALOAD v1be(0x4)
    0x1c1: v1c1 = AND v1c0, v1bd(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c2: v1c2(0x4e5) = CONST 
    0x1c5: JUMP v1c2(0x4e5)

    Begin block 0x4e5
    prev=[0x1b1], succ=[0xc83c]
    =================================
    0x4e6: v4e6(0xa) = CONST 
    0x4e8: v4e8(0x20) = CONST 
    0x4ea: MSTORE v4e8(0x20), v4e6(0xa)
    0x4eb: v4eb(0x0) = CONST 
    0x4ef: MSTORE v4eb(0x0), v1c1
    0x4f0: v4f0(0x40) = CONST 
    0x4f3: v4f3 = SHA3 v4eb(0x0), v4f0(0x40)
    0x4f4: v4f4 = SLOAD v4f3
    0x4f5: v4f5(0xff) = CONST 
    0x4f7: v4f7 = AND v4f5(0xff), v4f4
    0x4f9: JUMP v1b3(0xc83c)

    Begin block 0xc83c
    prev=[0x4e5], succ=[]
    =================================
    0xc83d: vc83d(0x40) = CONST 
    0xc840: vc840 = MLOAD vc83d(0x40)
    0xc842: vc842 = ISZERO v4f7
    0xc843: vc843 = ISZERO vc842
    0xc845: MSTORE vc840, vc843
    0xc846: vc846 = MLOAD vc83d(0x40)
    0xc84a: vc84a = SUB vc840, vc846
    0xc84b: vc84b(0x20) = CONST 
    0xc84d: vc84d = ADD vc84b(0x20), vc84a
    0xc84f: RETURN vc846, vc84d

}

function ceoAddress()() public {
    Begin block 0x1da
    prev=[], succ=[0x1e2, 0x1e6]
    =================================
    0x1db: v1db = CALLVALUE 
    0x1dd: v1dd = ISZERO v1db
    0x1de: v1de(0x1e6) = CONST 
    0x1e1: JUMPI v1de(0x1e6), v1dd

    Begin block 0x1e2
    prev=[0x1da], succ=[]
    =================================
    0x1e2: v1e2(0x0) = CONST 
    0x1e5: REVERT v1e2(0x0), v1e2(0x0)

    Begin block 0x1e6
    prev=[0x1da], succ=[0x4fa]
    =================================
    0x1e8: v1e8(0xc86f) = CONST 
    0x1eb: v1eb(0x4fa) = CONST 
    0x1ee: JUMP v1eb(0x4fa)

    Begin block 0x4fa
    prev=[0x1e6], succ=[0xc86f]
    =================================
    0x4fb: v4fb(0x4) = CONST 
    0x4fd: v4fd = SLOAD v4fb(0x4)
    0x4fe: v4fe(0x100) = CONST 
    0x502: v502 = DIV v4fd, v4fe(0x100)
    0x503: v503(0x1) = CONST 
    0x505: v505(0xa0) = CONST 
    0x507: v507(0x2) = CONST 
    0x509: v509(0x10000000000000000000000000000000000000000) = EXP v507(0x2), v505(0xa0)
    0x50a: v50a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v509(0x10000000000000000000000000000000000000000), v503(0x1)
    0x50b: v50b = AND v50a(0xffffffffffffffffffffffffffffffffffffffff), v502
    0x50d: JUMP v1e8(0xc86f)

    Begin block 0xc86f
    prev=[0x4fa], succ=[]
    =================================
    0xc870: vc870(0x40) = CONST 
    0xc873: vc873 = MLOAD vc870(0x40)
    0xc874: vc874(0x1) = CONST 
    0xc876: vc876(0xa0) = CONST 
    0xc878: vc878(0x2) = CONST 
    0xc87a: vc87a(0x10000000000000000000000000000000000000000) = EXP vc878(0x2), vc876(0xa0)
    0xc87b: vc87b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc87a(0x10000000000000000000000000000000000000000), vc874(0x1)
    0xc87e: vc87e = AND v50b, vc87b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc880: MSTORE vc873, vc87e
    0xc881: vc881 = MLOAD vc870(0x40)
    0xc885: vc885 = SUB vc873, vc881
    0xc886: vc886(0x20) = CONST 
    0xc888: vc888 = ADD vc886(0x20), vc885
    0xc88a: RETURN vc881, vc888

}

function getBalance()() public {
    Begin block 0x20b
    prev=[], succ=[0x213, 0x217]
    =================================
    0x20c: v20c = CALLVALUE 
    0x20e: v20e = ISZERO v20c
    0x20f: v20f(0x217) = CONST 
    0x212: JUMPI v20f(0x217), v20e

    Begin block 0x213
    prev=[0x20b], succ=[]
    =================================
    0x213: v213(0x0) = CONST 
    0x216: REVERT v213(0x0), v213(0x0)

    Begin block 0x217
    prev=[0x20b], succ=[0x50e]
    =================================
    0x219: v219(0xc8aa) = CONST 
    0x21c: v21c(0x50e) = CONST 
    0x21f: JUMP v21c(0x50e)

    Begin block 0x50e
    prev=[0x217], succ=[0xc8aa]
    =================================
    0x50f: v50f = ADDRESS 
    0x510: v510 = BALANCE v50f
    0x512: JUMP v219(0xc8aa)

    Begin block 0xc8aa
    prev=[0x50e], succ=[]
    =================================
    0xc8ab: vc8ab(0x40) = CONST 
    0xc8ae: vc8ae = MLOAD vc8ab(0x40)
    0xc8b1: MSTORE vc8ae, v510
    0xc8b2: vc8b2 = MLOAD vc8ab(0x40)
    0xc8b6: vc8b6 = SUB vc8ae, vc8b2
    0xc8b7: vc8b7(0x20) = CONST 
    0xc8b9: vc8b9 = ADD vc8b7(0x20), vc8b6
    0xc8bb: RETURN vc8b2, vc8b9

}

function initialized()() public {
    Begin block 0x232
    prev=[], succ=[0x23a, 0x23e]
    =================================
    0x233: v233 = CALLVALUE 
    0x235: v235 = ISZERO v233
    0x236: v236(0x23e) = CONST 
    0x239: JUMPI v236(0x23e), v235

    Begin block 0x23a
    prev=[0x232], succ=[]
    =================================
    0x23a: v23a(0x0) = CONST 
    0x23d: REVERT v23a(0x0), v23a(0x0)

    Begin block 0x23e
    prev=[0x232], succ=[0x513]
    =================================
    0x240: v240(0xc8db) = CONST 
    0x243: v243(0x513) = CONST 
    0x246: JUMP v243(0x513)

    Begin block 0x513
    prev=[0x23e], succ=[0xc8db]
    =================================
    0x514: v514(0x4) = CONST 
    0x516: v516 = SLOAD v514(0x4)
    0x517: v517(0xff) = CONST 
    0x519: v519 = AND v517(0xff), v516
    0x51b: JUMP v240(0xc8db)

    Begin block 0xc8db
    prev=[0x513], succ=[]
    =================================
    0xc8dc: vc8dc(0x40) = CONST 
    0xc8df: vc8df = MLOAD vc8dc(0x40)
    0xc8e1: vc8e1 = ISZERO v519
    0xc8e2: vc8e2 = ISZERO vc8e1
    0xc8e4: MSTORE vc8df, vc8e2
    0xc8e5: vc8e5 = MLOAD vc8dc(0x40)
    0xc8e9: vc8e9 = SUB vc8df, vc8e5
    0xc8ea: vc8ea(0x20) = CONST 
    0xc8ec: vc8ec = ADD vc8ea(0x20), vc8e9
    0xc8ee: RETURN vc8e5, vc8ec

}

function CurrentDevFee()() public {
    Begin block 0x247
    prev=[], succ=[0x24f, 0x253]
    =================================
    0x248: v248 = CALLVALUE 
    0x24a: v24a = ISZERO v248
    0x24b: v24b(0x253) = CONST 
    0x24e: JUMPI v24b(0x253), v24a

    Begin block 0x24f
    prev=[0x247], succ=[]
    =================================
    0x24f: v24f(0x0) = CONST 
    0x252: REVERT v24f(0x0), v24f(0x0)

    Begin block 0x253
    prev=[0x247], succ=[0x51c]
    =================================
    0x255: v255(0xc90e) = CONST 
    0x258: v258(0x51c) = CONST 
    0x25b: JUMP v258(0x51c)

    Begin block 0x51c
    prev=[0x253], succ=[0xc90e]
    =================================
    0x51d: v51d(0xf) = CONST 
    0x51f: v51f = SLOAD v51d(0xf)
    0x521: JUMP v255(0xc90e)

    Begin block 0xc90e
    prev=[0x51c], succ=[]
    =================================
    0xc90f: vc90f(0x40) = CONST 
    0xc912: vc912 = MLOAD vc90f(0x40)
    0xc915: MSTORE vc912, v51f
    0xc916: vc916 = MLOAD vc90f(0x40)
    0xc91a: vc91a = SUB vc912, vc916
    0xc91b: vc91b(0x20) = CONST 
    0xc91d: vc91d = ADD vc91b(0x20), vc91a
    0xc91f: RETURN vc916, vc91d

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x25c
    prev=[], succ=[0x264, 0x268]
    =================================
    0x25d: v25d = CALLVALUE 
    0x25f: v25f = ISZERO v25d
    0x260: v260(0x268) = CONST 
    0x263: JUMPI v260(0x268), v25f

    Begin block 0x264
    prev=[0x25c], succ=[]
    =================================
    0x264: v264(0x0) = CONST 
    0x267: REVERT v264(0x0), v264(0x0)

    Begin block 0x268
    prev=[0x25c], succ=[0xc93f]
    =================================
    0x26a: v26a(0xc93f) = CONST 
    0x26d: v26d(0x4) = CONST 
    0x26f: v26f = CALLDATALOAD v26d(0x4)
    0x270: v270(0x24) = CONST 
    0x272: v272 = CALLDATALOAD v270(0x24)
    0x273: v273(0x44) = CONST 
    0x275: v275 = CALLDATALOAD v273(0x44)
    0x276: v276(0x522) = CONST 
    0x279: v279_0 = CALLPRIVATE v276(0x522), v275, v272, v26f, v26a(0xc93f)

    Begin block 0xc93f
    prev=[0x268], succ=[]
    =================================
    0xc940: vc940(0x40) = CONST 
    0xc943: vc943 = MLOAD vc940(0x40)
    0xc946: MSTORE vc943, v279_0
    0xc947: vc947 = MLOAD vc940(0x40)
    0xc94b: vc94b = SUB vc943, vc947
    0xc94c: vc94c(0x20) = CONST 
    0xc94e: vc94e = ADD vc94c(0x20), vc94b
    0xc950: RETURN vc947, vc94e

}

function getFreeShrimp()() public {
    Begin block 0x27a
    prev=[], succ=[0x282, 0x286]
    =================================
    0x27b: v27b = CALLVALUE 
    0x27d: v27d = ISZERO v27b
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x27a], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x27a], succ=[0x56f]
    =================================
    0x288: v288(0xc970) = CONST 
    0x28b: v28b(0x56f) = CONST 
    0x28e: JUMP v28b(0x56f)

    Begin block 0x56f
    prev=[0x286], succ=[0x57c, 0x580]
    =================================
    0x570: v570(0x4) = CONST 
    0x572: v572 = SLOAD v570(0x4)
    0x573: v573(0xff) = CONST 
    0x575: v575 = AND v573(0xff), v572
    0x576: v576 = ISZERO v575
    0x577: v577 = ISZERO v576
    0x578: v578(0x580) = CONST 
    0x57b: JUMPI v578(0x580), v577

    Begin block 0x57c
    prev=[0x56f], succ=[]
    =================================
    0x57c: v57c(0x0) = CONST 
    0x57f: REVERT v57c(0x0), v57c(0x0)

    Begin block 0x580
    prev=[0x56f], succ=[0x596, 0x59a]
    =================================
    0x581: v581 = CALLER 
    0x582: v582(0x0) = CONST 
    0x586: MSTORE v582(0x0), v581
    0x587: v587(0x5) = CONST 
    0x589: v589(0x20) = CONST 
    0x58b: MSTORE v589(0x20), v587(0x5)
    0x58c: v58c(0x40) = CONST 
    0x58f: v58f = SHA3 v582(0x0), v58c(0x40)
    0x590: v590 = SLOAD v58f
    0x591: v591 = ISZERO v590
    0x592: v592(0x59a) = CONST 
    0x595: JUMPI v592(0x59a), v591

    Begin block 0x596
    prev=[0x580], succ=[]
    =================================
    0x596: v596(0x0) = CONST 
    0x599: REVERT v596(0x0), v596(0x0)

    Begin block 0x59a
    prev=[0x580], succ=[0xc970]
    =================================
    0x59b: v59b = CALLER 
    0x59c: v59c(0x0) = CONST 
    0x5a0: MSTORE v59c(0x0), v59b
    0x5a1: v5a1(0x7) = CONST 
    0x5a3: v5a3(0x20) = CONST 
    0x5a7: MSTORE v5a3(0x20), v5a1(0x7)
    0x5a8: v5a8(0x40) = CONST 
    0x5ac: v5ac = SHA3 v59c(0x0), v5a8(0x40)
    0x5ad: v5ad = TIMESTAMP 
    0x5af: SSTORE v5ac, v5ad
    0x5b0: v5b0(0x1) = CONST 
    0x5b2: v5b2 = SLOAD v5b0(0x1)
    0x5b3: v5b3(0x5) = CONST 
    0x5b7: MSTORE v5a3(0x20), v5b3(0x5)
    0x5ba: v5ba = SHA3 v59c(0x0), v5a8(0x40)
    0x5bb: SSTORE v5ba, v5b2
    0x5bc: JUMP v288(0xc970)

    Begin block 0xc970
    prev=[0x59a], succ=[]
    =================================
    0xc971: STOP 

}

function calculateEggBuy(uint256,uint256)() public {
    Begin block 0x291
    prev=[], succ=[0x299, 0x29d]
    =================================
    0x292: v292 = CALLVALUE 
    0x294: v294 = ISZERO v292
    0x295: v295(0x29d) = CONST 
    0x298: JUMPI v295(0x29d), v294

    Begin block 0x299
    prev=[0x291], succ=[]
    =================================
    0x299: v299(0x0) = CONST 
    0x29c: REVERT v299(0x0), v299(0x0)

    Begin block 0x29d
    prev=[0x291], succ=[0xc991]
    =================================
    0x29f: v29f(0xc991) = CONST 
    0x2a2: v2a2(0x4) = CONST 
    0x2a4: v2a4 = CALLDATALOAD v2a2(0x4)
    0x2a5: v2a5(0x24) = CONST 
    0x2a7: v2a7 = CALLDATALOAD v2a5(0x24)
    0x2a8: v2a8(0x5bd) = CONST 
    0x2ab: v2ab_0 = CALLPRIVATE v2a8(0x5bd), v2a7, v2a4, v29f(0xc991)

    Begin block 0xc991
    prev=[0x29d], succ=[]
    =================================
    0xc992: vc992(0x40) = CONST 
    0xc995: vc995 = MLOAD vc992(0x40)
    0xc998: MSTORE vc995, v2ab_0
    0xc999: vc999 = MLOAD vc992(0x40)
    0xc99d: vc99d = SUB vc995, vc999
    0xc99e: vc99e(0x20) = CONST 
    0xc9a0: vc9a0 = ADD vc99e(0x20), vc99d
    0xc9a2: RETURN vc999, vc9a0

}

function marketEggs()() public {
    Begin block 0x2ac
    prev=[], succ=[0x2b4, 0x2b8]
    =================================
    0x2ad: v2ad = CALLVALUE 
    0x2af: v2af = ISZERO v2ad
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: JUMPI v2b0(0x2b8), v2af

    Begin block 0x2b4
    prev=[0x2ac], succ=[]
    =================================
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: REVERT v2b4(0x0), v2b4(0x0)

    Begin block 0x2b8
    prev=[0x2ac], succ=[0x5d3]
    =================================
    0x2ba: v2ba(0xc9c2) = CONST 
    0x2bd: v2bd(0x5d3) = CONST 
    0x2c0: JUMP v2bd(0x5d3)

    Begin block 0x5d3
    prev=[0x2b8], succ=[0xc9c2]
    =================================
    0x5d4: v5d4(0x9) = CONST 
    0x5d6: v5d6 = SLOAD v5d4(0x9)
    0x5d8: JUMP v2ba(0xc9c2)

    Begin block 0xc9c2
    prev=[0x5d3], succ=[]
    =================================
    0xc9c3: vc9c3(0x40) = CONST 
    0xc9c6: vc9c6 = MLOAD vc9c3(0x40)
    0xc9c9: MSTORE vc9c6, v5d6
    0xc9ca: vc9ca = MLOAD vc9c3(0x40)
    0xc9ce: vc9ce = SUB vc9c6, vc9ca
    0xc9cf: vc9cf(0x20) = CONST 
    0xc9d1: vc9d1 = ADD vc9cf(0x20), vc9ce
    0xc9d3: RETURN vc9ca, vc9d1

}

function sellEggs()() public {
    Begin block 0x2c1
    prev=[], succ=[0x2c9, 0x2cd]
    =================================
    0x2c2: v2c2 = CALLVALUE 
    0x2c4: v2c4 = ISZERO v2c2
    0x2c5: v2c5(0x2cd) = CONST 
    0x2c8: JUMPI v2c5(0x2cd), v2c4

    Begin block 0x2c9
    prev=[0x2c1], succ=[]
    =================================
    0x2c9: v2c9(0x0) = CONST 
    0x2cc: REVERT v2c9(0x0), v2c9(0x0)

    Begin block 0x2cd
    prev=[0x2c1], succ=[0xc9f3]
    =================================
    0x2cf: v2cf(0xc9f3) = CONST 
    0x2d2: v2d2(0x5d9) = CONST 
    0x2d5: CALLPRIVATE v2d2(0x5d9), v2cf(0xc9f3)

    Begin block 0xc9f3
    prev=[0x2cd], succ=[]
    =================================
    0xc9f4: STOP 

}

function seedMarket(uint256)() public {
    Begin block 0x2d6
    prev=[], succ=[0x6f4]
    =================================
    0x2d7: v2d7(0xca14) = CONST 
    0x2da: v2da(0x4) = CONST 
    0x2dc: v2dc = CALLDATALOAD v2da(0x4)
    0x2dd: v2dd(0x6f4) = CONST 
    0x2e0: JUMP v2dd(0x6f4)

    Begin block 0x6f4
    prev=[0x2d6], succ=[0x6fd, 0x701]
    =================================
    0x6f5: v6f5(0x9) = CONST 
    0x6f7: v6f7 = SLOAD v6f5(0x9)
    0x6f8: v6f8 = ISZERO v6f7
    0x6f9: v6f9(0x701) = CONST 
    0x6fc: JUMPI v6f9(0x701), v6f8

    Begin block 0x6fd
    prev=[0x6f4], succ=[]
    =================================
    0x6fd: v6fd(0x0) = CONST 
    0x700: REVERT v6fd(0x0), v6fd(0x0)

    Begin block 0x701
    prev=[0x6f4], succ=[0xca14]
    =================================
    0x702: v702(0x4) = CONST 
    0x705: v705 = SLOAD v702(0x4)
    0x706: v706(0xff) = CONST 
    0x708: v708(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v706(0xff)
    0x709: v709 = AND v708(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v705
    0x70a: v70a(0x1) = CONST 
    0x70c: v70c = OR v70a(0x1), v709
    0x70e: SSTORE v702(0x4), v70c
    0x70f: v70f(0x9) = CONST 
    0x711: SSTORE v70f(0x9), v2dc
    0x712: JUMP v2d7(0xca14)

    Begin block 0xca14
    prev=[0x701], succ=[]
    =================================
    0xca15: STOP 

}

function devFee(uint256)() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0xca35]
    =================================
    0x2ef: v2ef(0xca35) = CONST 
    0x2f2: v2f2(0x4) = CONST 
    0x2f4: v2f4 = CALLDATALOAD v2f2(0x4)
    0x2f5: v2f5(0x713) = CONST 
    0x2f8: v2f8_0 = CALLPRIVATE v2f5(0x713), v2f4, v2ef(0xca35)

    Begin block 0xca35
    prev=[0x2ed], succ=[]
    =================================
    0xca36: vca36(0x40) = CONST 
    0xca39: vca39 = MLOAD vca36(0x40)
    0xca3c: MSTORE vca39, v2f8_0
    0xca3d: vca3d = MLOAD vca36(0x40)
    0xca41: vca41 = SUB vca39, vca3d
    0xca42: vca42(0x20) = CONST 
    0xca44: vca44 = ADD vca42(0x20), vca41
    0xca46: RETURN vca3d, vca44

}

function hatchEggs(address)() public {
    Begin block 0x2f9
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fa: v2fa = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fa
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2f9], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2f9], succ=[0x731]
    =================================
    0x307: v307(0xca66) = CONST 
    0x30a: v30a(0x1) = CONST 
    0x30c: v30c(0xa0) = CONST 
    0x30e: v30e(0x2) = CONST 
    0x310: v310(0x10000000000000000000000000000000000000000) = EXP v30e(0x2), v30c(0xa0)
    0x311: v311(0xffffffffffffffffffffffffffffffffffffffff) = SUB v310(0x10000000000000000000000000000000000000000), v30a(0x1)
    0x312: v312(0x4) = CONST 
    0x314: v314 = CALLDATALOAD v312(0x4)
    0x315: v315 = AND v314, v311(0xffffffffffffffffffffffffffffffffffffffff)
    0x316: v316(0x731) = CONST 
    0x319: JUMP v316(0x731)

    Begin block 0x731
    prev=[0x305], succ=[0x743, 0x747]
    =================================
    0x732: v732(0x4) = CONST 
    0x734: v734 = SLOAD v732(0x4)
    0x735: v735(0x0) = CONST 
    0x73a: v73a(0xff) = CONST 
    0x73c: v73c = AND v73a(0xff), v734
    0x73d: v73d = ISZERO v73c
    0x73e: v73e = ISZERO v73d
    0x73f: v73f(0x747) = CONST 
    0x742: JUMPI v73f(0x747), v73e

    Begin block 0x743
    prev=[0x731], succ=[]
    =================================
    0x743: v743(0x0) = CONST 
    0x746: REVERT v743(0x0), v743(0x0)

    Begin block 0x747
    prev=[0x731], succ=[0x768, 0x784]
    =================================
    0x748: v748 = CALLER 
    0x749: v749(0x0) = CONST 
    0x74d: MSTORE v749(0x0), v748
    0x74e: v74e(0x8) = CONST 
    0x750: v750(0x20) = CONST 
    0x752: MSTORE v750(0x20), v74e(0x8)
    0x753: v753(0x40) = CONST 
    0x756: v756 = SHA3 v749(0x0), v753(0x40)
    0x757: v757 = SLOAD v756
    0x758: v758(0x1) = CONST 
    0x75a: v75a(0xa0) = CONST 
    0x75c: v75c(0x2) = CONST 
    0x75e: v75e(0x10000000000000000000000000000000000000000) = EXP v75c(0x2), v75a(0xa0)
    0x75f: v75f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v75e(0x10000000000000000000000000000000000000000), v758(0x1)
    0x760: v760 = AND v75f(0xffffffffffffffffffffffffffffffffffffffff), v757
    0x761: v761 = ISZERO v760
    0x763: v763 = ISZERO v761
    0x764: v764(0x784) = CONST 
    0x767: JUMPI v764(0x784), v763

    Begin block 0x768
    prev=[0x747], succ=[0x784]
    =================================
    0x769: v769 = CALLER 
    0x76a: v76a(0x0) = CONST 
    0x76e: MSTORE v76a(0x0), v769
    0x76f: v76f(0x8) = CONST 
    0x771: v771(0x20) = CONST 
    0x773: MSTORE v771(0x20), v76f(0x8)
    0x774: v774(0x40) = CONST 
    0x777: v777 = SHA3 v76a(0x0), v774(0x40)
    0x778: v778 = SLOAD v777
    0x779: v779(0x1) = CONST 
    0x77b: v77b(0xa0) = CONST 
    0x77d: v77d(0x2) = CONST 
    0x77f: v77f(0x10000000000000000000000000000000000000000) = EXP v77d(0x2), v77b(0xa0)
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77f(0x10000000000000000000000000000000000000000), v779(0x1)
    0x781: v781 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v778
    0x782: v782 = EQ v781, v769
    0x783: v783 = ISZERO v782
    0x1dee: v1dee(0x784) = CONST 
    0x1e0e: JUMP v1dee(0x784)

    Begin block 0x784
    prev=[0x747, 0x768], succ=[0x78a, 0x7bf]
    =================================
    0x784_0x0: v784_0 = PHI v761, v783
    0x785: v785 = ISZERO v784_0
    0x786: v786(0x7bf) = CONST 
    0x789: JUMPI v786(0x7bf), v785

    Begin block 0x78a
    prev=[0x784], succ=[0x7bf]
    =================================
    0x78a: v78a = CALLER 
    0x78b: v78b(0x0) = CONST 
    0x78f: MSTORE v78b(0x0), v78a
    0x790: v790(0x8) = CONST 
    0x792: v792(0x20) = CONST 
    0x794: MSTORE v792(0x20), v790(0x8)
    0x795: v795(0x40) = CONST 
    0x798: v798 = SHA3 v78b(0x0), v795(0x40)
    0x79a: v79a = SLOAD v798
    0x79b: v79b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b0: v7b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v79b(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b1: v7b1 = AND v7b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v79a
    0x7b2: v7b2(0x1) = CONST 
    0x7b4: v7b4(0xa0) = CONST 
    0x7b6: v7b6(0x2) = CONST 
    0x7b8: v7b8(0x10000000000000000000000000000000000000000) = EXP v7b6(0x2), v7b4(0xa0)
    0x7b9: v7b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b8(0x10000000000000000000000000000000000000000), v7b2(0x1)
    0x7bb: v7bb = AND v315, v7b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7bc: v7bc = OR v7bb, v7b1
    0x7be: SSTORE v798, v7bc
    0x27ee: v27ee(0x7bf) = CONST 
    0x280e: JUMP v27ee(0x7bf)

    Begin block 0x7bf
    prev=[0x784, 0x78a], succ=[0x7c7]
    =================================
    0x7c0: v7c0(0x7c7) = CONST 
    0x7c3: v7c3(0xa60) = CONST 
    0x7c6: v7c6_0 = CALLPRIVATE v7c3(0xa60), v7c0(0x7c7)

    Begin block 0x7c7
    prev=[0x7bf], succ=[0x7d5]
    =================================
    0x7ca: v7ca(0x7d5) = CONST 
    0x7ce: v7ce(0x0) = CONST 
    0x7d0: v7d0 = SLOAD v7ce(0x0)
    0x7d1: v7d1(0xe7d) = CONST 
    0x7d4: v7d4_0 = CALLPRIVATE v7d1(0xe7d), v7d0, v7c6_0, v7ca(0x7d5)

    Begin block 0x7d5
    prev=[0x7c7], succ=[0x7f2]
    =================================
    0x7d6: v7d6 = CALLER 
    0x7d7: v7d7(0x0) = CONST 
    0x7db: MSTORE v7d7(0x0), v7d6
    0x7dc: v7dc(0x5) = CONST 
    0x7de: v7de(0x20) = CONST 
    0x7e0: MSTORE v7de(0x20), v7dc(0x5)
    0x7e1: v7e1(0x40) = CONST 
    0x7e4: v7e4 = SHA3 v7d7(0x0), v7e1(0x40)
    0x7e5: v7e5 = SLOAD v7e4
    0x7e9: v7e9(0x7f2) = CONST 
    0x7ee: v7ee(0xe6e) = CONST 
    0x7f1: v7f1_0 = CALLPRIVATE v7ee(0xe6e), v7d4_0, v7e5, v7e9(0x7f2)

    Begin block 0x7f2
    prev=[0x7d5], succ=[0xcf1d]
    =================================
    0x7f3: v7f3 = CALLER 
    0x7f4: v7f4(0x0) = CONST 
    0x7f8: MSTORE v7f4(0x0), v7f3
    0x7f9: v7f9(0x5) = CONST 
    0x7fb: v7fb(0x20) = CONST 
    0x7ff: MSTORE v7fb(0x20), v7f9(0x5)
    0x800: v800(0x40) = CONST 
    0x804: v804 = SHA3 v7f4(0x0), v800(0x40)
    0x808: SSTORE v804, v7f1_0
    0x809: v809(0x6) = CONST 
    0x80d: MSTORE v7fb(0x20), v809(0x6)
    0x810: v810 = SHA3 v7f4(0x0), v800(0x40)
    0x813: SSTORE v810, v7f4(0x0)
    0x814: v814(0x7) = CONST 
    0x817: MSTORE v7fb(0x20), v814(0x7)
    0x81a: v81a = SHA3 v7f4(0x0), v800(0x40)
    0x81b: v81b = TIMESTAMP 
    0x81d: SSTORE v81a, v81b
    0x81e: v81e(0x8) = CONST 
    0x821: MSTORE v7fb(0x20), v81e(0x8)
    0x824: v824 = SHA3 v7f4(0x0), v800(0x40)
    0x825: v825 = SLOAD v824
    0x826: v826(0x1) = CONST 
    0x828: v828(0xa0) = CONST 
    0x82a: v82a(0x2) = CONST 
    0x82c: v82c(0x10000000000000000000000000000000000000000) = EXP v82a(0x2), v828(0xa0)
    0x82d: v82d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82c(0x10000000000000000000000000000000000000000), v826(0x1)
    0x82e: v82e = AND v82d(0xffffffffffffffffffffffffffffffffffffffff), v825
    0x830: MSTORE v7f4(0x0), v82e
    0x832: MSTORE v7fb(0x20), v809(0x6)
    0x835: v835 = SHA3 v7f4(0x0), v800(0x40)
    0x836: v836 = SLOAD v835
    0x837: v837(0x845) = CONST 
    0x83b: v83b(0xcf1d) = CONST 
    0x841: v841(0xe7d) = CONST 
    0x844: v844_0 = CALLPRIVATE v841(0xe7d), v7f9(0x5), v7c6_0, v83b(0xcf1d)

    Begin block 0xcf1d
    prev=[0x7f2], succ=[0x845]
    =================================
    0xcf1e: vcf1e(0xe6e) = CONST 
    0xcf21: vcf21_0 = CALLPRIVATE vcf1e(0xe6e), v844_0, v836, v837(0x845)

    Begin block 0x845
    prev=[0xcf1d], succ=[0xcf41]
    =================================
    0x846: v846 = CALLER 
    0x847: v847(0x0) = CONST 
    0x84b: MSTORE v847(0x0), v846
    0x84c: v84c(0x8) = CONST 
    0x84e: v84e(0x20) = CONST 
    0x852: MSTORE v84e(0x20), v84c(0x8)
    0x853: v853(0x40) = CONST 
    0x857: v857 = SHA3 v847(0x0), v853(0x40)
    0x858: v858 = SLOAD v857
    0x859: v859(0x1) = CONST 
    0x85b: v85b(0xa0) = CONST 
    0x85d: v85d(0x2) = CONST 
    0x85f: v85f(0x10000000000000000000000000000000000000000) = EXP v85d(0x2), v85b(0xa0)
    0x860: v860(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85f(0x10000000000000000000000000000000000000000), v859(0x1)
    0x861: v861 = AND v860(0xffffffffffffffffffffffffffffffffffffffff), v858
    0x863: MSTORE v847(0x0), v861
    0x864: v864(0x6) = CONST 
    0x868: MSTORE v84e(0x20), v864(0x6)
    0x86a: v86a = SHA3 v847(0x0), v853(0x40)
    0x86b: SSTORE v86a, vcf21_0
    0x86c: v86c(0x9) = CONST 
    0x86e: v86e = SLOAD v86c(0x9)
    0x86f: v86f(0x87d) = CONST 
    0x873: v873(0xcf41) = CONST 
    0x877: v877(0xa) = CONST 
    0x879: v879(0xe7d) = CONST 
    0x87c: v87c_0 = CALLPRIVATE v879(0xe7d), v877(0xa), v7c6_0, v873(0xcf41)

    Begin block 0xcf41
    prev=[0x845], succ=[0x87d]
    =================================
    0xcf42: vcf42(0xe6e) = CONST 
    0xcf45: vcf45_0 = CALLPRIVATE vcf42(0xe6e), v87c_0, v86e, v86f(0x87d)

    Begin block 0x87d
    prev=[0xcf41], succ=[0xca66]
    =================================
    0x87e: v87e(0x9) = CONST 
    0x880: SSTORE v87e(0x9), vcf45_0
    0x884: JUMP v307(0xca66)

    Begin block 0xca66
    prev=[0x87d], succ=[]
    =================================
    0xca67: STOP 

}

function BuyGold()() public {
    Begin block 0x31a
    prev=[], succ=[0xca87]
    =================================
    0x31b: v31b(0xca87) = CONST 
    0x31e: v31e(0x885) = CONST 
    0x321: CALLPRIVATE v31e(0x885), v31b(0xca87)

    Begin block 0xca87
    prev=[0x31a], succ=[]
    =================================
    0xca88: STOP 

}

function getMyEggs()() public {
    Begin block 0x322
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x323: v323 = CALLVALUE 
    0x325: v325 = ISZERO v323
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x322], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x322], succ=[0xcaa8]
    =================================
    0x330: v330(0xcaa8) = CONST 
    0x333: v333(0xa60) = CONST 
    0x336: v336_0 = CALLPRIVATE v333(0xa60), v330(0xcaa8)

    Begin block 0xcaa8
    prev=[0x32e], succ=[]
    =================================
    0xcaa9: vcaa9(0x40) = CONST 
    0xcaac: vcaac = MLOAD vcaa9(0x40)
    0xcaaf: MSTORE vcaac, v336_0
    0xcab0: vcab0 = MLOAD vcaa9(0x40)
    0xcab4: vcab4 = SUB vcaac, vcab0
    0xcab5: vcab5(0x20) = CONST 
    0xcab7: vcab7 = ADD vcab5(0x20), vcab4
    0xcab9: RETURN vcab0, vcab7

}

function lastHatch(address)() public {
    Begin block 0x337
    prev=[], succ=[0x33f, 0x343]
    =================================
    0x338: v338 = CALLVALUE 
    0x33a: v33a = ISZERO v338
    0x33b: v33b(0x343) = CONST 
    0x33e: JUMPI v33b(0x343), v33a

    Begin block 0x33f
    prev=[0x337], succ=[]
    =================================
    0x33f: v33f(0x0) = CONST 
    0x342: REVERT v33f(0x0), v33f(0x0)

    Begin block 0x343
    prev=[0x337], succ=[0xad0]
    =================================
    0x345: v345(0xcad9) = CONST 
    0x348: v348(0x1) = CONST 
    0x34a: v34a(0xa0) = CONST 
    0x34c: v34c(0x2) = CONST 
    0x34e: v34e(0x10000000000000000000000000000000000000000) = EXP v34c(0x2), v34a(0xa0)
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34e(0x10000000000000000000000000000000000000000), v348(0x1)
    0x350: v350(0x4) = CONST 
    0x352: v352 = CALLDATALOAD v350(0x4)
    0x353: v353 = AND v352, v34f(0xffffffffffffffffffffffffffffffffffffffff)
    0x354: v354(0xad0) = CONST 
    0x357: JUMP v354(0xad0)

    Begin block 0xad0
    prev=[0x343], succ=[0xcad9]
    =================================
    0xad1: vad1(0x7) = CONST 
    0xad3: vad3(0x20) = CONST 
    0xad5: MSTORE vad3(0x20), vad1(0x7)
    0xad6: vad6(0x0) = CONST 
    0xada: MSTORE vad6(0x0), v353
    0xadb: vadb(0x40) = CONST 
    0xade: vade = SHA3 vad6(0x0), vadb(0x40)
    0xadf: vadf = SLOAD vade
    0xae1: JUMP v345(0xcad9)

    Begin block 0xcad9
    prev=[0xad0], succ=[]
    =================================
    0xcada: vcada(0x40) = CONST 
    0xcadd: vcadd = MLOAD vcada(0x40)
    0xcae0: MSTORE vcadd, vadf
    0xcae1: vcae1 = MLOAD vcada(0x40)
    0xcae5: vcae5 = SUB vcadd, vcae1
    0xcae6: vcae6(0x20) = CONST 
    0xcae8: vcae8 = ADD vcae6(0x20), vcae5
    0xcaea: RETURN vcae1, vcae8

}

function buyEggs()() public {
    Begin block 0x358
    prev=[], succ=[0xae2]
    =================================
    0x359: v359(0xcb0a) = CONST 
    0x35c: v35c(0xae2) = CONST 
    0x35f: JUMP v35c(0xae2)

    Begin block 0xae2
    prev=[0x358], succ=[0xaf2, 0xaf6]
    =================================
    0xae3: vae3(0x4) = CONST 
    0xae5: vae5 = SLOAD vae3(0x4)
    0xae6: vae6(0x0) = CONST 
    0xae9: vae9(0xff) = CONST 
    0xaeb: vaeb = AND vae9(0xff), vae5
    0xaec: vaec = ISZERO vaeb
    0xaed: vaed = ISZERO vaec
    0xaee: vaee(0xaf6) = CONST 
    0xaf1: JUMPI vaee(0xaf6), vaed

    Begin block 0xaf2
    prev=[0xae2], succ=[]
    =================================
    0xaf2: vaf2(0x0) = CONST 
    0xaf5: REVERT vaf2(0x0), vaf2(0x0)

    Begin block 0xaf6
    prev=[0xae2], succ=[0xb05]
    =================================
    0xaf7: vaf7(0xb0a) = CONST 
    0xafa: vafa = CALLVALUE 
    0xafb: vafb(0xb05) = CONST 
    0xafe: vafe = ADDRESS 
    0xaff: vaff = BALANCE vafe
    0xb01: vb01(0xe94) = CONST 
    0xb04: vb04_0 = CALLPRIVATE vb01(0xe94), vafa, vaff, vafb(0xb05)

    Begin block 0xb05
    prev=[0xaf6], succ=[0xb0a]
    =================================
    0xb06: vb06(0x5bd) = CONST 
    0xb09: vb09_0 = CALLPRIVATE vb06(0x5bd), vb04_0, vafa, vaf7(0xb0a)

    Begin block 0xb0a
    prev=[0xb05], succ=[0xd01c]
    =================================
    0xb0d: vb0d(0xb19) = CONST 
    0xb11: vb11(0xd01c) = CONST 
    0xb15: vb15(0x713) = CONST 
    0xb18: vb18_0 = CALLPRIVATE vb15(0x713), vb09_0, vb11(0xd01c)

    Begin block 0xd01c
    prev=[0xb0a], succ=[0xb19]
    =================================
    0xd01d: vd01d(0xe94) = CONST 
    0xd020: vd020_0 = CALLPRIVATE vd01d(0xe94), vb18_0, vb09_0, vb0d(0xb19)

    Begin block 0xb19
    prev=[0xd01c], succ=[0xb39]
    =================================
    0xb1a: vb1a(0x4) = CONST 
    0xb1c: vb1c = SLOAD vb1a(0x4)
    0xb20: vb20(0x100) = CONST 
    0xb24: vb24 = DIV vb1c, vb20(0x100)
    0xb25: vb25(0x1) = CONST 
    0xb27: vb27(0xa0) = CONST 
    0xb29: vb29(0x2) = CONST 
    0xb2b: vb2b(0x10000000000000000000000000000000000000000) = EXP vb29(0x2), vb27(0xa0)
    0xb2c: vb2c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2b(0x10000000000000000000000000000000000000000), vb25(0x1)
    0xb2d: vb2d = AND vb2c(0xffffffffffffffffffffffffffffffffffffffff), vb24
    0xb2e: vb2e(0x8fc) = CONST 
    0xb31: vb31(0xb39) = CONST 
    0xb34: vb34 = CALLVALUE 
    0xb35: vb35(0x713) = CONST 
    0xb38: vb38_0 = CALLPRIVATE vb35(0x713), vb34, vb31(0xb39)

    Begin block 0xb39
    prev=[0xb19], succ=[0xb58, 0xb61]
    =================================
    0xb3a: vb3a(0x40) = CONST 
    0xb3c: vb3c = MLOAD vb3a(0x40)
    0xb3e: vb3e = ISZERO vb38_0
    0xb41: vb41 = MUL vb2e(0x8fc), vb3e
    0xb43: vb43(0x0) = CONST 
    0xb4b: vb4b = CALL vb41, vb2d, vb38_0, vb3c, vb43(0x0), vb3c, vb43(0x0)
    0xb51: vb51 = ISZERO vb4b
    0xb53: vb53 = ISZERO vb51
    0xb54: vb54(0xb61) = CONST 
    0xb57: JUMPI vb54(0xb61), vb53

    Begin block 0xb58
    prev=[0xb39], succ=[]
    =================================
    0xb58: vb58 = RETURNDATASIZE 
    0xb59: vb59(0x0) = CONST 
    0xb5c: RETURNDATACOPY vb59(0x0), vb59(0x0), vb58
    0xb5d: vb5d = RETURNDATASIZE 
    0xb5e: vb5e(0x0) = CONST 
    0xb60: REVERT vb5e(0x0), vb5d

    Begin block 0xb61
    prev=[0xb39], succ=[0xb7c]
    =================================
    0xb63: vb63 = CALLER 
    0xb64: vb64(0x0) = CONST 
    0xb68: MSTORE vb64(0x0), vb63
    0xb69: vb69(0x6) = CONST 
    0xb6b: vb6b(0x20) = CONST 
    0xb6d: MSTORE vb6b(0x20), vb69(0x6)
    0xb6e: vb6e(0x40) = CONST 
    0xb71: vb71 = SHA3 vb64(0x0), vb6e(0x40)
    0xb72: vb72 = SLOAD vb71
    0xb73: vb73(0xb7c) = CONST 
    0xb78: vb78(0xe6e) = CONST 
    0xb7b: vb7b_0 = CALLPRIVATE vb78(0xe6e), vd020_0, vb72, vb73(0xb7c)

    Begin block 0xb7c
    prev=[0xb61], succ=[0xcb0a]
    =================================
    0xb7d: vb7d = CALLER 
    0xb7e: vb7e(0x0) = CONST 
    0xb82: MSTORE vb7e(0x0), vb7d
    0xb83: vb83(0x6) = CONST 
    0xb85: vb85(0x20) = CONST 
    0xb87: MSTORE vb85(0x20), vb83(0x6)
    0xb88: vb88(0x40) = CONST 
    0xb8b: vb8b = SHA3 vb7e(0x0), vb88(0x40)
    0xb8c: SSTORE vb8b, vb7b_0
    0xb8e: JUMP v359(0xcb0a)

    Begin block 0xcb0a
    prev=[0xb7c], succ=[]
    =================================
    0xcb0b: STOP 

}

function CurrentIceDelta()() public {
    Begin block 0x360
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x361: v361 = CALLVALUE 
    0x363: v363 = ISZERO v361
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x360], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x360], succ=[0xb8f]
    =================================
    0x36e: v36e(0xcb2b) = CONST 
    0x371: v371(0xb8f) = CONST 
    0x374: JUMP v371(0xb8f)

    Begin block 0xb8f
    prev=[0x36c], succ=[0xcb2b]
    =================================
    0xb90: vb90(0xc) = CONST 
    0xb92: vb92 = SLOAD vb90(0xc)
    0xb94: JUMP v36e(0xcb2b)

    Begin block 0xcb2b
    prev=[0xb8f], succ=[]
    =================================
    0xcb2c: vcb2c(0x40) = CONST 
    0xcb2f: vcb2f = MLOAD vcb2c(0x40)
    0xcb32: MSTORE vcb2f, vb92
    0xcb33: vcb33 = MLOAD vcb2c(0x40)
    0xcb37: vcb37 = SUB vcb2f, vcb33
    0xcb38: vcb38(0x20) = CONST 
    0xcb3a: vcb3a = ADD vcb38(0x20), vcb37
    0xcb3c: RETURN vcb33, vcb3a

}

function CurrentGoldPrice()() public {
    Begin block 0x375
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x376: v376 = CALLVALUE 
    0x378: v378 = ISZERO v376
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x375], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x375], succ=[0xb95]
    =================================
    0x383: v383(0xcb5c) = CONST 
    0x386: v386(0xb95) = CONST 
    0x389: JUMP v386(0xb95)

    Begin block 0xb95
    prev=[0x381], succ=[0xcb5c]
    =================================
    0xb96: vb96(0xd) = CONST 
    0xb98: vb98 = SLOAD vb96(0xd)
    0xb9a: JUMP v383(0xcb5c)

    Begin block 0xcb5c
    prev=[0xb95], succ=[]
    =================================
    0xcb5d: vcb5d(0x40) = CONST 
    0xcb60: vcb60 = MLOAD vcb5d(0x40)
    0xcb63: MSTORE vcb60, vb98
    0xcb64: vcb64 = MLOAD vcb5d(0x40)
    0xcb68: vcb68 = SUB vcb60, vcb64
    0xcb69: vcb69(0x20) = CONST 
    0xcb6b: vcb6b = ADD vcb69(0x20), vcb68
    0xcb6d: RETURN vcb64, vcb6b

}

function claimedEggs(address)() public {
    Begin block 0x38a
    prev=[], succ=[0x392, 0x396]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38d: v38d = ISZERO v38b
    0x38e: v38e(0x396) = CONST 
    0x391: JUMPI v38e(0x396), v38d

    Begin block 0x392
    prev=[0x38a], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x395: REVERT v392(0x0), v392(0x0)

    Begin block 0x396
    prev=[0x38a], succ=[0xb9b]
    =================================
    0x398: v398(0xcb8d) = CONST 
    0x39b: v39b(0x1) = CONST 
    0x39d: v39d(0xa0) = CONST 
    0x39f: v39f(0x2) = CONST 
    0x3a1: v3a1(0x10000000000000000000000000000000000000000) = EXP v39f(0x2), v39d(0xa0)
    0x3a2: v3a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a1(0x10000000000000000000000000000000000000000), v39b(0x1)
    0x3a3: v3a3(0x4) = CONST 
    0x3a5: v3a5 = CALLDATALOAD v3a3(0x4)
    0x3a6: v3a6 = AND v3a5, v3a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a7: v3a7(0xb9b) = CONST 
    0x3aa: JUMP v3a7(0xb9b)

    Begin block 0xb9b
    prev=[0x396], succ=[0xcb8d]
    =================================
    0xb9c: vb9c(0x6) = CONST 
    0xb9e: vb9e(0x20) = CONST 
    0xba0: MSTORE vb9e(0x20), vb9c(0x6)
    0xba1: vba1(0x0) = CONST 
    0xba5: MSTORE vba1(0x0), v3a6
    0xba6: vba6(0x40) = CONST 
    0xba9: vba9 = SHA3 vba1(0x0), vba6(0x40)
    0xbaa: vbaa = SLOAD vba9
    0xbac: JUMP v398(0xcb8d)

    Begin block 0xcb8d
    prev=[0xb9b], succ=[]
    =================================
    0xcb8e: vcb8e(0x40) = CONST 
    0xcb91: vcb91 = MLOAD vcb8e(0x40)
    0xcb94: MSTORE vcb91, vbaa
    0xcb95: vcb95 = MLOAD vcb8e(0x40)
    0xcb99: vcb99 = SUB vcb91, vcb95
    0xcb9a: vcb9a(0x20) = CONST 
    0xcb9c: vcb9c = ADD vcb9a(0x20), vcb99
    0xcb9e: RETURN vcb95, vcb9c

}

function EGGS_TO_HATCH_1SHRIMP()() public {
    Begin block 0x3ab
    prev=[], succ=[0x3b3, 0x3b7]
    =================================
    0x3ac: v3ac = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ac
    0x3af: v3af(0x3b7) = CONST 
    0x3b2: JUMPI v3af(0x3b7), v3ae

    Begin block 0x3b3
    prev=[0x3ab], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b6: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b7
    prev=[0x3ab], succ=[0xbad]
    =================================
    0x3b9: v3b9(0xcbbe) = CONST 
    0x3bc: v3bc(0xbad) = CONST 
    0x3bf: JUMP v3bc(0xbad)

    Begin block 0xbad
    prev=[0x3b7], succ=[0xcbbe]
    =================================
    0xbae: vbae(0x0) = CONST 
    0xbb0: vbb0 = SLOAD vbae(0x0)
    0xbb2: JUMP v3b9(0xcbbe)

    Begin block 0xcbbe
    prev=[0xbad], succ=[]
    =================================
    0xcbbf: vcbbf(0x40) = CONST 
    0xcbc2: vcbc2 = MLOAD vcbbf(0x40)
    0xcbc5: MSTORE vcbc2, vbb0
    0xcbc6: vcbc6 = MLOAD vcbbf(0x40)
    0xcbca: vcbca = SUB vcbc2, vcbc6
    0xcbcb: vcbcb(0x20) = CONST 
    0xcbcd: vcbcd = ADD vcbcb(0x20), vcbca
    0xcbcf: RETURN vcbc6, vcbcd

}

function hatcheryShrimp(address)() public {
    Begin block 0x3c0
    prev=[], succ=[0x3c8, 0x3cc]
    =================================
    0x3c1: v3c1 = CALLVALUE 
    0x3c3: v3c3 = ISZERO v3c1
    0x3c4: v3c4(0x3cc) = CONST 
    0x3c7: JUMPI v3c4(0x3cc), v3c3

    Begin block 0x3c8
    prev=[0x3c0], succ=[]
    =================================
    0x3c8: v3c8(0x0) = CONST 
    0x3cb: REVERT v3c8(0x0), v3c8(0x0)

    Begin block 0x3cc
    prev=[0x3c0], succ=[0xbb3]
    =================================
    0x3ce: v3ce(0xcbef) = CONST 
    0x3d1: v3d1(0x1) = CONST 
    0x3d3: v3d3(0xa0) = CONST 
    0x3d5: v3d5(0x2) = CONST 
    0x3d7: v3d7(0x10000000000000000000000000000000000000000) = EXP v3d5(0x2), v3d3(0xa0)
    0x3d8: v3d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d7(0x10000000000000000000000000000000000000000), v3d1(0x1)
    0x3d9: v3d9(0x4) = CONST 
    0x3db: v3db = CALLDATALOAD v3d9(0x4)
    0x3dc: v3dc = AND v3db, v3d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3dd: v3dd(0xbb3) = CONST 
    0x3e0: JUMP v3dd(0xbb3)

    Begin block 0xbb3
    prev=[0x3cc], succ=[0xcbef]
    =================================
    0xbb4: vbb4(0x5) = CONST 
    0xbb6: vbb6(0x20) = CONST 
    0xbb8: MSTORE vbb6(0x20), vbb4(0x5)
    0xbb9: vbb9(0x0) = CONST 
    0xbbd: MSTORE vbb9(0x0), v3dc
    0xbbe: vbbe(0x40) = CONST 
    0xbc1: vbc1 = SHA3 vbb9(0x0), vbbe(0x40)
    0xbc2: vbc2 = SLOAD vbc1
    0xbc4: JUMP v3ce(0xcbef)

    Begin block 0xcbef
    prev=[0xbb3], succ=[]
    =================================
    0xcbf0: vcbf0(0x40) = CONST 
    0xcbf3: vcbf3 = MLOAD vcbf0(0x40)
    0xcbf6: MSTORE vcbf3, vbc2
    0xcbf7: vcbf7 = MLOAD vcbf0(0x40)
    0xcbfb: vcbfb = SUB vcbf3, vcbf7
    0xcbfc: vcbfc(0x20) = CONST 
    0xcbfe: vcbfe = ADD vcbfc(0x20), vcbfb
    0xcc00: RETURN vcbf7, vcbfe

}

function calculateEggBuySimple(uint256)() public {
    Begin block 0x3e1
    prev=[], succ=[0x3e9, 0x3ed]
    =================================
    0x3e2: v3e2 = CALLVALUE 
    0x3e4: v3e4 = ISZERO v3e2
    0x3e5: v3e5(0x3ed) = CONST 
    0x3e8: JUMPI v3e5(0x3ed), v3e4

    Begin block 0x3e9
    prev=[0x3e1], succ=[]
    =================================
    0x3e9: v3e9(0x0) = CONST 
    0x3ec: REVERT v3e9(0x0), v3e9(0x0)

    Begin block 0x3ed
    prev=[0x3e1], succ=[0xcc20]
    =================================
    0x3ef: v3ef(0xcc20) = CONST 
    0x3f2: v3f2(0x4) = CONST 
    0x3f4: v3f4 = CALLDATALOAD v3f2(0x4)
    0x3f5: v3f5(0xbc5) = CONST 
    0x3f8: v3f8_0 = CALLPRIVATE v3f5(0xbc5), v3f4, v3ef(0xcc20)

    Begin block 0xcc20
    prev=[0x3ed], succ=[]
    =================================
    0xcc21: vcc21(0x40) = CONST 
    0xcc24: vcc24 = MLOAD vcc21(0x40)
    0xcc27: MSTORE vcc24, v3f8_0
    0xcc28: vcc28 = MLOAD vcc21(0x40)
    0xcc2c: vcc2c = SUB vcc24, vcc28
    0xcc2d: vcc2d(0x20) = CONST 
    0xcc2f: vcc2f = ADD vcc2d(0x20), vcc2c
    0xcc31: RETURN vcc28, vcc2f

}

function calculateEggSell(uint256)() public {
    Begin block 0x3f9
    prev=[], succ=[0x401, 0x405]
    =================================
    0x3fa: v3fa = CALLVALUE 
    0x3fc: v3fc = ISZERO v3fa
    0x3fd: v3fd(0x405) = CONST 
    0x400: JUMPI v3fd(0x405), v3fc

    Begin block 0x401
    prev=[0x3f9], succ=[]
    =================================
    0x401: v401(0x0) = CONST 
    0x404: REVERT v401(0x0), v401(0x0)

    Begin block 0x405
    prev=[0x3f9], succ=[0xcc51]
    =================================
    0x407: v407(0xcc51) = CONST 
    0x40a: v40a(0x4) = CONST 
    0x40c: v40c = CALLDATALOAD v40a(0x4)
    0x40d: v40d(0xbd2) = CONST 
    0x410: v410_0 = CALLPRIVATE v40d(0xbd2), v40c, v407(0xcc51)

    Begin block 0xcc51
    prev=[0x405], succ=[]
    =================================
    0xcc52: vcc52(0x40) = CONST 
    0xcc55: vcc55 = MLOAD vcc52(0x40)
    0xcc58: MSTORE vcc55, v410_0
    0xcc59: vcc59 = MLOAD vcc52(0x40)
    0xcc5d: vcc5d = SUB vcc55, vcc59
    0xcc5e: vcc5e(0x20) = CONST 
    0xcc60: vcc60 = ADD vcc5e(0x20), vcc5d
    0xcc62: RETURN vcc59, vcc60

}

function referrals(address)() public {
    Begin block 0x411
    prev=[], succ=[0x419, 0x41d]
    =================================
    0x412: v412 = CALLVALUE 
    0x414: v414 = ISZERO v412
    0x415: v415(0x41d) = CONST 
    0x418: JUMPI v415(0x41d), v414

    Begin block 0x419
    prev=[0x411], succ=[]
    =================================
    0x419: v419(0x0) = CONST 
    0x41c: REVERT v419(0x0), v419(0x0)

    Begin block 0x41d
    prev=[0x411], succ=[0xbeb]
    =================================
    0x41f: v41f(0xcc82) = CONST 
    0x422: v422(0x1) = CONST 
    0x424: v424(0xa0) = CONST 
    0x426: v426(0x2) = CONST 
    0x428: v428(0x10000000000000000000000000000000000000000) = EXP v426(0x2), v424(0xa0)
    0x429: v429(0xffffffffffffffffffffffffffffffffffffffff) = SUB v428(0x10000000000000000000000000000000000000000), v422(0x1)
    0x42a: v42a(0x4) = CONST 
    0x42c: v42c = CALLDATALOAD v42a(0x4)
    0x42d: v42d = AND v42c, v429(0xffffffffffffffffffffffffffffffffffffffff)
    0x42e: v42e(0xbeb) = CONST 
    0x431: JUMP v42e(0xbeb)

    Begin block 0xbeb
    prev=[0x41d], succ=[0xcc82]
    =================================
    0xbec: vbec(0x8) = CONST 
    0xbee: vbee(0x20) = CONST 
    0xbf0: MSTORE vbee(0x20), vbec(0x8)
    0xbf1: vbf1(0x0) = CONST 
    0xbf5: MSTORE vbf1(0x0), v42d
    0xbf6: vbf6(0x40) = CONST 
    0xbf9: vbf9 = SHA3 vbf1(0x0), vbf6(0x40)
    0xbfa: vbfa = SLOAD vbf9
    0xbfb: vbfb(0x1) = CONST 
    0xbfd: vbfd(0xa0) = CONST 
    0xbff: vbff(0x2) = CONST 
    0xc01: vc01(0x10000000000000000000000000000000000000000) = EXP vbff(0x2), vbfd(0xa0)
    0xc02: vc02(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc01(0x10000000000000000000000000000000000000000), vbfb(0x1)
    0xc03: vc03 = AND vc02(0xffffffffffffffffffffffffffffffffffffffff), vbfa
    0xc05: JUMP v41f(0xcc82)

    Begin block 0xcc82
    prev=[0xbeb], succ=[]
    =================================
    0xcc83: vcc83(0x40) = CONST 
    0xcc86: vcc86 = MLOAD vcc83(0x40)
    0xcc87: vcc87(0x1) = CONST 
    0xcc89: vcc89(0xa0) = CONST 
    0xcc8b: vcc8b(0x2) = CONST 
    0xcc8d: vcc8d(0x10000000000000000000000000000000000000000) = EXP vcc8b(0x2), vcc89(0xa0)
    0xcc8e: vcc8e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc8d(0x10000000000000000000000000000000000000000), vcc87(0x1)
    0xcc91: vcc91 = AND vc03, vcc8e(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc93: MSTORE vcc86, vcc91
    0xcc94: vcc94 = MLOAD vcc83(0x40)
    0xcc98: vcc98 = SUB vcc86, vcc94
    0xcc99: vcc99(0x20) = CONST 
    0xcc9b: vcc9b = ADD vcc99(0x20), vcc98
    0xcc9d: RETURN vcc94, vcc9b

}

function BuyDoubler()() public {
    Begin block 0x432
    prev=[], succ=[0xccbd]
    =================================
    0x433: v433(0xccbd) = CONST 
    0x436: v436(0xc06) = CONST 
    0x439: CALLPRIVATE v436(0xc06), v433(0xccbd)

    Begin block 0xccbd
    prev=[0x432], succ=[]
    =================================
    0xccbe: STOP 

}

function getMyShrimp()() public {
    Begin block 0x43a
    prev=[], succ=[0x442, 0x446]
    =================================
    0x43b: v43b = CALLVALUE 
    0x43d: v43d = ISZERO v43b
    0x43e: v43e(0x446) = CONST 
    0x441: JUMPI v43e(0x446), v43d

    Begin block 0x442
    prev=[0x43a], succ=[]
    =================================
    0x442: v442(0x0) = CONST 
    0x445: REVERT v442(0x0), v442(0x0)

    Begin block 0x446
    prev=[0x43a], succ=[0xd32]
    =================================
    0x448: v448(0xccde) = CONST 
    0x44b: v44b(0xd32) = CONST 
    0x44e: JUMP v44b(0xd32)

    Begin block 0xd32
    prev=[0x446], succ=[0xccde]
    =================================
    0xd33: vd33 = CALLER 
    0xd34: vd34(0x0) = CONST 
    0xd38: MSTORE vd34(0x0), vd33
    0xd39: vd39(0x5) = CONST 
    0xd3b: vd3b(0x20) = CONST 
    0xd3d: MSTORE vd3b(0x20), vd39(0x5)
    0xd3e: vd3e(0x40) = CONST 
    0xd41: vd41 = SHA3 vd34(0x0), vd3e(0x40)
    0xd42: vd42 = SLOAD vd41
    0xd44: JUMP v448(0xccde)

    Begin block 0xccde
    prev=[0xd32], succ=[]
    =================================
    0xccdf: vccdf(0x40) = CONST 
    0xcce2: vcce2 = MLOAD vccdf(0x40)
    0xcce5: MSTORE vcce2, vd42
    0xcce6: vcce6 = MLOAD vccdf(0x40)
    0xccea: vccea = SUB vcce2, vcce6
    0xcceb: vcceb(0x20) = CONST 
    0xcced: vcced = ADD vcceb(0x20), vccea
    0xccef: RETURN vcce6, vcced

}

function CurrentIcePrice()() public {
    Begin block 0x44f
    prev=[], succ=[0x457, 0x45b]
    =================================
    0x450: v450 = CALLVALUE 
    0x452: v452 = ISZERO v450
    0x453: v453(0x45b) = CONST 
    0x456: JUMPI v453(0x45b), v452

    Begin block 0x457
    prev=[0x44f], succ=[]
    =================================
    0x457: v457(0x0) = CONST 
    0x45a: REVERT v457(0x0), v457(0x0)

    Begin block 0x45b
    prev=[0x44f], succ=[0xd45]
    =================================
    0x45d: v45d(0xcd0f) = CONST 
    0x460: v460(0xd45) = CONST 
    0x463: JUMP v460(0xd45)

    Begin block 0xd45
    prev=[0x45b], succ=[0xcd0f]
    =================================
    0xd46: vd46(0xb) = CONST 
    0xd48: vd48 = SLOAD vd46(0xb)
    0xd4a: JUMP v45d(0xcd0f)

    Begin block 0xcd0f
    prev=[0xd45], succ=[]
    =================================
    0xcd10: vcd10(0x40) = CONST 
    0xcd13: vcd13 = MLOAD vcd10(0x40)
    0xcd16: MSTORE vcd13, vd48
    0xcd17: vcd17 = MLOAD vcd10(0x40)
    0xcd1b: vcd1b = SUB vcd13, vcd17
    0xcd1c: vcd1c(0x20) = CONST 
    0xcd1e: vcd1e = ADD vcd1c(0x20), vcd1b
    0xcd20: RETURN vcd17, vcd1e

}

function getEggsSinceLastHatch(address)() public {
    Begin block 0x464
    prev=[], succ=[0x46c, 0x470]
    =================================
    0x465: v465 = CALLVALUE 
    0x467: v467 = ISZERO v465
    0x468: v468(0x470) = CONST 
    0x46b: JUMPI v468(0x470), v467

    Begin block 0x46c
    prev=[0x464], succ=[]
    =================================
    0x46c: v46c(0x0) = CONST 
    0x46f: REVERT v46c(0x0), v46c(0x0)

    Begin block 0x470
    prev=[0x464], succ=[0xcd40]
    =================================
    0x472: v472(0xcd40) = CONST 
    0x475: v475(0x1) = CONST 
    0x477: v477(0xa0) = CONST 
    0x479: v479(0x2) = CONST 
    0x47b: v47b(0x10000000000000000000000000000000000000000) = EXP v479(0x2), v477(0xa0)
    0x47c: v47c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v47b(0x10000000000000000000000000000000000000000), v475(0x1)
    0x47d: v47d(0x4) = CONST 
    0x47f: v47f = CALLDATALOAD v47d(0x4)
    0x480: v480 = AND v47f, v47c(0xffffffffffffffffffffffffffffffffffffffff)
    0x481: v481(0xd4b) = CONST 
    0x484: v484_0 = CALLPRIVATE v481(0xd4b), v480, v472(0xcd40)

    Begin block 0xcd40
    prev=[0x470], succ=[]
    =================================
    0xcd41: vcd41(0x40) = CONST 
    0xcd44: vcd44 = MLOAD vcd41(0x40)
    0xcd47: MSTORE vcd44, v484_0
    0xcd48: vcd48 = MLOAD vcd41(0x40)
    0xcd4c: vcd4c = SUB vcd44, vcd48
    0xcd4d: vcd4d(0x20) = CONST 
    0xcd4f: vcd4f = ADD vcd4d(0x20), vcd4c
    0xcd51: RETURN vcd48, vcd4f

}

function GoldOwner()() public {
    Begin block 0x485
    prev=[], succ=[0x48d, 0x491]
    =================================
    0x486: v486 = CALLVALUE 
    0x488: v488 = ISZERO v486
    0x489: v489(0x491) = CONST 
    0x48c: JUMPI v489(0x491), v488

    Begin block 0x48d
    prev=[0x485], succ=[]
    =================================
    0x48d: v48d(0x0) = CONST 
    0x490: REVERT v48d(0x0), v48d(0x0)

    Begin block 0x491
    prev=[0x485], succ=[0xda2]
    =================================
    0x493: v493(0xcd71) = CONST 
    0x496: v496(0xda2) = CONST 
    0x499: JUMP v496(0xda2)

    Begin block 0xda2
    prev=[0x491], succ=[0xcd71]
    =================================
    0xda3: vda3(0x10) = CONST 
    0xda5: vda5 = SLOAD vda3(0x10)
    0xda6: vda6(0x1) = CONST 
    0xda8: vda8(0xa0) = CONST 
    0xdaa: vdaa(0x2) = CONST 
    0xdac: vdac(0x10000000000000000000000000000000000000000) = EXP vdaa(0x2), vda8(0xa0)
    0xdad: vdad(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdac(0x10000000000000000000000000000000000000000), vda6(0x1)
    0xdae: vdae = AND vdad(0xffffffffffffffffffffffffffffffffffffffff), vda5
    0xdb0: JUMP v493(0xcd71)

    Begin block 0xcd71
    prev=[0xda2], succ=[]
    =================================
    0xcd72: vcd72(0x40) = CONST 
    0xcd75: vcd75 = MLOAD vcd72(0x40)
    0xcd76: vcd76(0x1) = CONST 
    0xcd78: vcd78(0xa0) = CONST 
    0xcd7a: vcd7a(0x2) = CONST 
    0xcd7c: vcd7c(0x10000000000000000000000000000000000000000) = EXP vcd7a(0x2), vcd78(0xa0)
    0xcd7d: vcd7d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcd7c(0x10000000000000000000000000000000000000000), vcd76(0x1)
    0xcd80: vcd80 = AND vdae, vcd7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd82: MSTORE vcd75, vcd80
    0xcd83: vcd83 = MLOAD vcd72(0x40)
    0xcd87: vcd87 = SUB vcd75, vcd83
    0xcd88: vcd88(0x20) = CONST 
    0xcd8a: vcd8a = ADD vcd88(0x20), vcd87
    0xcd8c: RETURN vcd83, vcd8a

}

function CurrentGoldPercentIncrease()() public {
    Begin block 0x49a
    prev=[], succ=[0x4a2, 0x4a6]
    =================================
    0x49b: v49b = CALLVALUE 
    0x49d: v49d = ISZERO v49b
    0x49e: v49e(0x4a6) = CONST 
    0x4a1: JUMPI v49e(0x4a6), v49d

    Begin block 0x4a2
    prev=[0x49a], succ=[]
    =================================
    0x4a2: v4a2(0x0) = CONST 
    0x4a5: REVERT v4a2(0x0), v4a2(0x0)

    Begin block 0x4a6
    prev=[0x49a], succ=[0xdb1]
    =================================
    0x4a8: v4a8(0xcdac) = CONST 
    0x4ab: v4ab(0xdb1) = CONST 
    0x4ae: JUMP v4ab(0xdb1)

    Begin block 0xdb1
    prev=[0x4a6], succ=[0xcdac]
    =================================
    0xdb2: vdb2(0xe) = CONST 
    0xdb4: vdb4 = SLOAD vdb2(0xe)
    0xdb6: JUMP v4a8(0xcdac)

    Begin block 0xcdac
    prev=[0xdb1], succ=[]
    =================================
    0xcdad: vcdad(0x40) = CONST 
    0xcdb0: vcdb0 = MLOAD vcdad(0x40)
    0xcdb3: MSTORE vcdb0, vdb4
    0xcdb4: vcdb4 = MLOAD vcdad(0x40)
    0xcdb8: vcdb8 = SUB vcdb0, vcdb4
    0xcdb9: vcdb9(0x20) = CONST 
    0xcdbb: vcdbb = ADD vcdb9(0x20), vcdb8
    0xcdbd: RETURN vcdb4, vcdbb

}

function getEggsOff(address)() public {
    Begin block 0x4af
    prev=[], succ=[0x4b7, 0x4bb]
    =================================
    0x4b0: v4b0 = CALLVALUE 
    0x4b2: v4b2 = ISZERO v4b0
    0x4b3: v4b3(0x4bb) = CONST 
    0x4b6: JUMPI v4b3(0x4bb), v4b2

    Begin block 0x4b7
    prev=[0x4af], succ=[]
    =================================
    0x4b7: v4b7(0x0) = CONST 
    0x4ba: REVERT v4b7(0x0), v4b7(0x0)

    Begin block 0x4bb
    prev=[0x4af], succ=[0xcddd]
    =================================
    0x4bd: v4bd(0xcddd) = CONST 
    0x4c0: v4c0(0x1) = CONST 
    0x4c2: v4c2(0xa0) = CONST 
    0x4c4: v4c4(0x2) = CONST 
    0x4c6: v4c6(0x10000000000000000000000000000000000000000) = EXP v4c4(0x2), v4c2(0xa0)
    0x4c7: v4c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c6(0x10000000000000000000000000000000000000000), v4c0(0x1)
    0x4c8: v4c8(0x4) = CONST 
    0x4ca: v4ca = CALLDATALOAD v4c8(0x4)
    0x4cb: v4cb = AND v4ca, v4c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4cc: v4cc(0xdb7) = CONST 
    0x4cf: v4cf_0 = CALLPRIVATE v4cc(0xdb7), v4cb, v4bd(0xcddd)

    Begin block 0xcddd
    prev=[0x4bb], succ=[]
    =================================
    0xcdde: vcdde(0x40) = CONST 
    0xcde1: vcde1 = MLOAD vcdde(0x40)
    0xcde4: MSTORE vcde1, v4cf_0
    0xcde5: vcde5 = MLOAD vcdde(0x40)
    0xcde9: vcde9 = SUB vcde1, vcde5
    0xcdea: vcdea(0x20) = CONST 
    0xcdec: vcdec = ADD vcdea(0x20), vcde9
    0xcdee: RETURN vcde5, vcdec

}

function STARTING_SHRIMP()() public {
    Begin block 0x4d0
    prev=[], succ=[0x4d8, 0x4dc]
    =================================
    0x4d1: v4d1 = CALLVALUE 
    0x4d3: v4d3 = ISZERO v4d1
    0x4d4: v4d4(0x4dc) = CONST 
    0x4d7: JUMPI v4d4(0x4dc), v4d3

    Begin block 0x4d8
    prev=[0x4d0], succ=[]
    =================================
    0x4d8: v4d8(0x0) = CONST 
    0x4db: REVERT v4d8(0x0), v4d8(0x0)

    Begin block 0x4dc
    prev=[0x4d0], succ=[0xe32]
    =================================
    0x4de: v4de(0xce0e) = CONST 
    0x4e1: v4e1(0xe32) = CONST 
    0x4e4: JUMP v4e1(0xe32)

    Begin block 0xe32
    prev=[0x4dc], succ=[0xce0e]
    =================================
    0xe33: ve33(0x1) = CONST 
    0xe35: ve35 = SLOAD ve33(0x1)
    0xe37: JUMP v4de(0xce0e)

    Begin block 0xce0e
    prev=[0xe32], succ=[]
    =================================
    0xce0f: vce0f(0x40) = CONST 
    0xce12: vce12 = MLOAD vce0f(0x40)
    0xce15: MSTORE vce12, ve35
    0xce16: vce16 = MLOAD vce0f(0x40)
    0xce1a: vce1a = SUB vce12, vce16
    0xce1b: vce1b(0x20) = CONST 
    0xce1d: vce1d = ADD vce1b(0x20), vce1a
    0xce1f: RETURN vce16, vce1d

}

function 0x522(v522arg0, v522arg1, v522arg2, v522arg3) private {
    Begin block 0x522
    prev=[], succ=[0x533]
    =================================
    0x523: v523(0x0) = CONST 
    0x525: v525(0x567) = CONST 
    0x528: v528(0x533) = CONST 
    0x52b: v52b(0x2) = CONST 
    0x52d: v52d = SLOAD v52b(0x2)
    0x52f: v52f(0xe38) = CONST 
    0x532: v532_0 = CALLPRIVATE v52f(0xe38), v522arg0, v52d, v528(0x533)

    Begin block 0x533
    prev=[0x522], succ=[0x54b]
    =================================
    0x534: v534(0x562) = CONST 
    0x537: v537(0x3) = CONST 
    0x539: v539 = SLOAD v537(0x3)
    0x53a: v53a(0xce3f) = CONST 
    0x53d: v53d(0x55c) = CONST 
    0x540: v540(0x54b) = CONST 
    0x543: v543(0x2) = CONST 
    0x545: v545 = SLOAD v543(0x2)
    0x547: v547(0xe38) = CONST 
    0x54a: v54a_0 = CALLPRIVATE v547(0xe38), v522arg1, v545, v540(0x54b)

    Begin block 0x54b
    prev=[0x533], succ=[0xce63]
    =================================
    0x54c: v54c(0xce63) = CONST 
    0x54f: v54f(0x3) = CONST 
    0x551: v551 = SLOAD v54f(0x3)
    0x553: v553(0xe38) = CONST 
    0x556: v556_0 = CALLPRIVATE v553(0xe38), v522arg2, v551, v54c(0xce63)

    Begin block 0xce63
    prev=[0x54b], succ=[0x55c]
    =================================
    0xce64: vce64(0xe6e) = CONST 
    0xce67: vce67_0 = CALLPRIVATE vce64(0xe6e), v556_0, v54a_0, v53d(0x55c)

    Begin block 0x55c
    prev=[0xce63], succ=[0xce3f]
    =================================
    0x55e: v55e(0xe7d) = CONST 
    0x561: v561_0 = CALLPRIVATE v55e(0xe7d), v522arg2, vce67_0, v53a(0xce3f)

    Begin block 0xce3f
    prev=[0x55c], succ=[0x562]
    =================================
    0xce40: vce40(0xe6e) = CONST 
    0xce43: vce43_0 = CALLPRIVATE vce40(0xe6e), v561_0, v539, v534(0x562)

    Begin block 0x562
    prev=[0xce3f], succ=[0x567]
    =================================
    0x563: v563(0xe7d) = CONST 
    0x566: v566_0 = CALLPRIVATE v563(0xe7d), vce43_0, v532_0, v525(0x567)

    Begin block 0x567
    prev=[0x562], succ=[]
    =================================
    0x56e: RETURNPRIVATE v522arg3, v566_0

}

function 0x5bd(v5bdarg0, v5bdarg1, v5bdarg2) private {
    Begin block 0x5bd
    prev=[], succ=[0xce87]
    =================================
    0x5be: v5be(0x0) = CONST 
    0x5c0: v5c0(0xce87) = CONST 
    0x5c5: v5c5(0x9) = CONST 
    0x5c7: v5c7 = SLOAD v5c5(0x9)
    0x5c8: v5c8(0x522) = CONST 
    0x5cb: v5cb_0 = CALLPRIVATE v5c8(0x522), v5c7, v5bdarg0, v5bdarg1, v5c0(0xce87)

    Begin block 0xce87
    prev=[0x5bd], succ=[]
    =================================
    0xce8d: RETURNPRIVATE v5bdarg2, v5cb_0

}

function 0x5d9(v5d9arg0) private {
    Begin block 0x5d9
    prev=[], succ=[0x5ed, 0x5f1]
    =================================
    0x5da: v5da(0x4) = CONST 
    0x5dc: v5dc = SLOAD v5da(0x4)
    0x5dd: v5dd(0x0) = CONST 
    0x5e4: v5e4(0xff) = CONST 
    0x5e6: v5e6 = AND v5e4(0xff), v5dc
    0x5e7: v5e7 = ISZERO v5e6
    0x5e8: v5e8 = ISZERO v5e7
    0x5e9: v5e9(0x5f1) = CONST 
    0x5ec: JUMPI v5e9(0x5f1), v5e8

    Begin block 0x5ed
    prev=[0x5d9], succ=[]
    =================================
    0x5ed: v5ed(0x0) = CONST 
    0x5f0: REVERT v5ed(0x0), v5ed(0x0)

    Begin block 0x5f1
    prev=[0x5d9], succ=[0x5f9]
    =================================
    0x5f2: v5f2(0x5f9) = CONST 
    0x5f5: v5f5(0xa60) = CONST 
    0x5f8: v5f8_0 = CALLPRIVATE v5f5(0xa60), v5f2(0x5f9)

    Begin block 0x5f9
    prev=[0x5f1], succ=[0x604]
    =================================
    0x5fc: v5fc(0x604) = CONST 
    0x600: v600(0xbd2) = CONST 
    0x603: v603_0 = CALLPRIVATE v600(0xbd2), v5f8_0, v5fc(0x604)

    Begin block 0x604
    prev=[0x5f9], succ=[0x60f]
    =================================
    0x607: v607(0x60f) = CONST 
    0x60b: v60b(0x713) = CONST 
    0x60e: v60e_0 = CALLPRIVATE v60b(0x713), v603_0, v607(0x60f)

    Begin block 0x60f
    prev=[0x604], succ=[0x63e]
    =================================
    0x610: v610 = CALLER 
    0x611: v611(0x0) = CONST 
    0x615: MSTORE v611(0x0), v610
    0x616: v616(0x6) = CONST 
    0x618: v618(0x20) = CONST 
    0x61c: MSTORE v618(0x20), v616(0x6)
    0x61d: v61d(0x40) = CONST 
    0x621: v621 = SHA3 v611(0x0), v61d(0x40)
    0x624: SSTORE v621, v611(0x0)
    0x625: v625(0x7) = CONST 
    0x629: MSTORE v618(0x20), v625(0x7)
    0x62b: v62b = SHA3 v611(0x0), v61d(0x40)
    0x62c: v62c = TIMESTAMP 
    0x62e: SSTORE v62b, v62c
    0x62f: v62f(0x9) = CONST 
    0x631: v631 = SLOAD v62f(0x9)
    0x635: v635(0x63e) = CONST 
    0x63a: v63a(0xe6e) = CONST 
    0x63d: v63d_0 = CALLPRIVATE v63a(0xe6e), v5f8_0, v631, v635(0x63e)

    Begin block 0x63e
    prev=[0x60f], succ=[0x660]
    =================================
    0x63f: v63f(0x9) = CONST 
    0x641: SSTORE v63f(0x9), v63d_0
    0x642: v642 = CALLER 
    0x643: v643(0x0) = CONST 
    0x647: MSTORE v643(0x0), v642
    0x648: v648(0x5) = CONST 
    0x64a: v64a(0x20) = CONST 
    0x64c: MSTORE v64a(0x20), v648(0x5)
    0x64d: v64d(0x40) = CONST 
    0x650: v650 = SHA3 v643(0x0), v64d(0x40)
    0x651: v651 = SLOAD v650
    0x652: v652(0x667) = CONST 
    0x656: v656(0x660) = CONST 
    0x65a: v65a(0x3) = CONST 
    0x65c: v65c(0xe38) = CONST 
    0x65f: v65f_0 = CALLPRIVATE v65c(0xe38), v65a(0x3), v651, v656(0x660)

    Begin block 0x660
    prev=[0x63e], succ=[0x667]
    =================================
    0x661: v661(0x4) = CONST 
    0x663: v663(0xe7d) = CONST 
    0x666: v666_0 = CALLPRIVATE v663(0xe7d), v661(0x4), v65f_0, v652(0x667)

    Begin block 0x667
    prev=[0x660], succ=[0x6ae, 0x6b7]
    =================================
    0x668: v668 = CALLER 
    0x669: v669(0x0) = CONST 
    0x66d: MSTORE v669(0x0), v668
    0x66e: v66e(0x5) = CONST 
    0x670: v670(0x20) = CONST 
    0x672: MSTORE v670(0x20), v66e(0x5)
    0x673: v673(0x40) = CONST 
    0x677: v677 = SHA3 v669(0x0), v673(0x40)
    0x67b: SSTORE v677, v666_0
    0x67c: v67c(0x4) = CONST 
    0x67e: v67e = SLOAD v67c(0x4)
    0x680: v680 = MLOAD v673(0x40)
    0x681: v681(0x100) = CONST 
    0x686: v686 = DIV v67e, v681(0x100)
    0x687: v687(0x1) = CONST 
    0x689: v689(0xa0) = CONST 
    0x68b: v68b(0x2) = CONST 
    0x68d: v68d(0x10000000000000000000000000000000000000000) = EXP v68b(0x2), v689(0xa0)
    0x68e: v68e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68d(0x10000000000000000000000000000000000000000), v687(0x1)
    0x68f: v68f = AND v68e(0xffffffffffffffffffffffffffffffffffffffff), v686
    0x692: v692 = ISZERO v60e_0
    0x693: v693(0x8fc) = CONST 
    0x696: v696 = MUL v693(0x8fc), v692
    0x6a1: v6a1 = CALL v696, v68f, v60e_0, v680, v669(0x0), v680, v669(0x0)
    0x6a7: v6a7 = ISZERO v6a1
    0x6a9: v6a9 = ISZERO v6a7
    0x6aa: v6aa(0x6b7) = CONST 
    0x6ad: JUMPI v6aa(0x6b7), v6a9

    Begin block 0x6ae
    prev=[0x667], succ=[]
    =================================
    0x6ae: v6ae = RETURNDATASIZE 
    0x6af: v6af(0x0) = CONST 
    0x6b2: RETURNDATACOPY v6af(0x0), v6af(0x0), v6ae
    0x6b3: v6b3 = RETURNDATASIZE 
    0x6b4: v6b4(0x0) = CONST 
    0x6b6: REVERT v6b4(0x0), v6b3

    Begin block 0x6b7
    prev=[0x667], succ=[0x6c6]
    =================================
    0x6b9: v6b9 = CALLER 
    0x6ba: v6ba(0x8fc) = CONST 
    0x6bd: v6bd(0x6c6) = CONST 
    0x6c2: v6c2(0xe94) = CONST 
    0x6c5: v6c5_0 = CALLPRIVATE v6c2(0xe94), v60e_0, v603_0, v6bd(0x6c6)

    Begin block 0x6c6
    prev=[0x6b7], succ=[0x6e5, 0xcead]
    =================================
    0x6c7: v6c7(0x40) = CONST 
    0x6c9: v6c9 = MLOAD v6c7(0x40)
    0x6cb: v6cb = ISZERO v6c5_0
    0x6ce: v6ce = MUL v6ba(0x8fc), v6cb
    0x6d0: v6d0(0x0) = CONST 
    0x6d8: v6d8 = CALL v6ce, v6b9, v6c5_0, v6c9, v6d0(0x0), v6c9, v6d0(0x0)
    0x6de: v6de = ISZERO v6d8
    0x6e0: v6e0 = ISZERO v6de
    0x6e1: v6e1(0xcead) = CONST 
    0x6e4: JUMPI v6e1(0xcead), v6e0

    Begin block 0x6e5
    prev=[0x6c6], succ=[]
    =================================
    0x6e5: v6e5 = RETURNDATASIZE 
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: RETURNDATACOPY v6e6(0x0), v6e6(0x0), v6e5
    0x6ea: v6ea = RETURNDATASIZE 
    0x6eb: v6eb(0x0) = CONST 
    0x6ed: REVERT v6eb(0x0), v6ea

    Begin block 0xcead
    prev=[0x6c6], succ=[]
    =================================
    0xceb2: RETURNPRIVATE v5d9arg0

}

function 0x713(v713arg0, v713arg1) private {
    Begin block 0x713
    prev=[], succ=[0xcef7]
    =================================
    0x714: v714(0x0) = CONST 
    0x716: v716(0xced2) = CONST 
    0x719: v719(0xcef7) = CONST 
    0x71d: v71d(0xf) = CONST 
    0x71f: v71f = SLOAD v71d(0xf)
    0x720: v720(0xe38) = CONST 
    0x723: v723_0 = CALLPRIVATE v720(0xe38), v71f, v713arg0, v719(0xcef7)

    Begin block 0xcef7
    prev=[0x713], succ=[0xced2]
    =================================
    0xcef8: vcef8(0x64) = CONST 
    0xcefa: vcefa(0xe7d) = CONST 
    0xcefd: vcefd_0 = CALLPRIVATE vcefa(0xe7d), vcef8(0x64), v723_0, v716(0xced2)

    Begin block 0xced2
    prev=[0xcef7], succ=[]
    =================================
    0xced7: RETURNPRIVATE v713arg1, vcefd_0

}

function 0x885(v885arg0) private {
    Begin block 0x885
    prev=[], succ=[0x89b, 0x89f]
    =================================
    0x886: v886(0x4) = CONST 
    0x888: v888 = SLOAD v886(0x4)
    0x889: v889(0x0) = CONST 
    0x892: v892(0xff) = CONST 
    0x894: v894 = AND v892(0xff), v888
    0x895: v895 = ISZERO v894
    0x896: v896 = ISZERO v895
    0x897: v897(0x89f) = CONST 
    0x89a: JUMPI v897(0x89f), v896

    Begin block 0x89b
    prev=[0x885], succ=[]
    =================================
    0x89b: v89b(0x0) = CONST 
    0x89e: REVERT v89b(0x0), v89b(0x0)

    Begin block 0x89f
    prev=[0x885], succ=[0x8aa, 0x8ae]
    =================================
    0x8a0: v8a0(0xd) = CONST 
    0x8a2: v8a2 = SLOAD v8a0(0xd)
    0x8a3: v8a3 = CALLVALUE 
    0x8a4: v8a4 = LT v8a3, v8a2
    0x8a5: v8a5 = ISZERO v8a4
    0x8a6: v8a6(0x8ae) = CONST 
    0x8a9: JUMPI v8a6(0x8ae), v8a5

    Begin block 0x8aa
    prev=[0x89f], succ=[]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ad: REVERT v8aa(0x0), v8aa(0x0)

    Begin block 0x8ae
    prev=[0x89f], succ=[0x8c2, 0x8c6]
    =================================
    0x8af: v8af(0x10) = CONST 
    0x8b1: v8b1 = SLOAD v8af(0x10)
    0x8b2: v8b2(0x1) = CONST 
    0x8b4: v8b4(0xa0) = CONST 
    0x8b6: v8b6(0x2) = CONST 
    0x8b8: v8b8(0x10000000000000000000000000000000000000000) = EXP v8b6(0x2), v8b4(0xa0)
    0x8b9: v8b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b8(0x10000000000000000000000000000000000000000), v8b2(0x1)
    0x8ba: v8ba = AND v8b9(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x8bb: v8bb = CALLER 
    0x8bc: v8bc = EQ v8bb, v8ba
    0x8bd: v8bd = ISZERO v8bc
    0x8be: v8be(0x8c6) = CONST 
    0x8c1: JUMPI v8be(0x8c6), v8bd

    Begin block 0x8c2
    prev=[0x8ae], succ=[]
    =================================
    0x8c2: v8c2(0x0) = CONST 
    0x8c5: REVERT v8c2(0x0), v8c2(0x0)

    Begin block 0x8c6
    prev=[0x8ae], succ=[0x8d5, 0x8e5]
    =================================
    0x8c7: v8c7(0x0) = CONST 
    0x8cb: v8cb(0xd) = CONST 
    0x8cd: v8cd = SLOAD v8cb(0xd)
    0x8ce: v8ce = CALLVALUE 
    0x8cf: v8cf = GT v8ce, v8cd
    0x8d0: v8d0 = ISZERO v8cf
    0x8d1: v8d1(0x8e5) = CONST 
    0x8d4: JUMPI v8d1(0x8e5), v8d0

    Begin block 0x8d5
    prev=[0x8c6], succ=[0x8e9]
    =================================
    0x8d5: v8d5(0xd) = CONST 
    0x8d7: v8d7 = SLOAD v8d5(0xd)
    0x8d8: v8d8 = CALLVALUE 
    0x8d9: v8d9 = SUB v8d8, v8d7
    0x8dc: v8dc(0xd) = CONST 
    0x8de: v8de = SLOAD v8dc(0xd)
    0x8e1: v8e1(0x8e9) = CONST 
    0x8e4: JUMP v8e1(0x8e9)

    Begin block 0x8e9
    prev=[0x8d5, 0x8e5], succ=[0xcf65]
    =================================
    0x8e9_0x3: v8e9_3 = PHI v8de, v8e6
    0x8ea: v8ea(0x8fb) = CONST 
    0x8ee: v8ee(0xcf65) = CONST 
    0x8f2: v8f2(0x713) = CONST 
    0x8f5: v8f5_0 = CALLPRIVATE v8f2(0x713), v8e9_3, v8ee(0xcf65)

    Begin block 0xcf65
    prev=[0x8e9], succ=[0x8fb]
    =================================
    0xcf65_0x1: vcf65_1 = PHI v8de, v8e6
    0xcf66: vcf66(0xe94) = CONST 
    0xcf69: vcf69_0 = CALLPRIVATE vcf66(0xe94), v8f5_0, vcf65_1, v8ea(0x8fb)

    Begin block 0x8fb
    prev=[0xcf65], succ=[0x905]
    =================================
    0x8fe: v8fe(0x905) = CONST 
    0x901: v901(0xa60) = CONST 
    0x904: v904_0 = CALLPRIVATE v901(0xa60), v8fe(0x905)

    Begin block 0x905
    prev=[0x8fb], succ=[0x922]
    =================================
    0x906: v906 = CALLER 
    0x907: v907(0x0) = CONST 
    0x90b: MSTORE v907(0x0), v906
    0x90c: v90c(0x6) = CONST 
    0x90e: v90e(0x20) = CONST 
    0x910: MSTORE v90e(0x20), v90c(0x6)
    0x911: v911(0x40) = CONST 
    0x914: v914 = SHA3 v907(0x0), v911(0x40)
    0x915: v915 = SLOAD v914
    0x919: v919(0x922) = CONST 
    0x91e: v91e(0xe6e) = CONST 
    0x921: v921_0 = CALLPRIVATE v91e(0xe6e), v904_0, v915, v919(0x922)

    Begin block 0x922
    prev=[0x905], succ=[0x955]
    =================================
    0x923: v923 = CALLER 
    0x924: v924(0x0) = CONST 
    0x928: MSTORE v924(0x0), v923
    0x929: v929(0x6) = CONST 
    0x92b: v92b(0x20) = CONST 
    0x92f: MSTORE v92b(0x20), v929(0x6)
    0x930: v930(0x40) = CONST 
    0x934: v934 = SHA3 v924(0x0), v930(0x40)
    0x938: SSTORE v934, v921_0
    0x939: v939(0x7) = CONST 
    0x93c: MSTORE v92b(0x20), v939(0x7)
    0x93d: v93d = SHA3 v924(0x0), v930(0x40)
    0x93e: v93e = TIMESTAMP 
    0x940: SSTORE v93d, v93e
    0x941: v941(0x10) = CONST 
    0x943: v943 = SLOAD v941(0x10)
    0x944: v944(0x955) = CONST 
    0x948: v948(0x1) = CONST 
    0x94a: v94a(0xa0) = CONST 
    0x94c: v94c(0x2) = CONST 
    0x94e: v94e(0x10000000000000000000000000000000000000000) = EXP v94c(0x2), v94a(0xa0)
    0x94f: v94f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94e(0x10000000000000000000000000000000000000000), v948(0x1)
    0x950: v950 = AND v94f(0xffffffffffffffffffffffffffffffffffffffff), v943
    0x951: v951(0xdb7) = CONST 
    0x954: v954_0 = CALLPRIVATE v951(0xdb7), v950, v944(0x955)

    Begin block 0x955
    prev=[0x922], succ=[0x97d]
    =================================
    0x956: v956(0x10) = CONST 
    0x958: v958 = SLOAD v956(0x10)
    0x959: v959(0x1) = CONST 
    0x95b: v95b(0xa0) = CONST 
    0x95d: v95d(0x2) = CONST 
    0x95f: v95f(0x10000000000000000000000000000000000000000) = EXP v95d(0x2), v95b(0xa0)
    0x960: v960(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95f(0x10000000000000000000000000000000000000000), v959(0x1)
    0x961: v961 = AND v960(0xffffffffffffffffffffffffffffffffffffffff), v958
    0x962: v962(0x0) = CONST 
    0x966: MSTORE v962(0x0), v961
    0x967: v967(0x6) = CONST 
    0x969: v969(0x20) = CONST 
    0x96b: MSTORE v969(0x20), v967(0x6)
    0x96c: v96c(0x40) = CONST 
    0x96f: v96f = SHA3 v962(0x0), v96c(0x40)
    0x970: v970 = SLOAD v96f
    0x974: v974(0x97d) = CONST 
    0x979: v979(0xe6e) = CONST 
    0x97c: v97c_0 = CALLPRIVATE v979(0xe6e), v954_0, v970, v974(0x97d)

    Begin block 0x97d
    prev=[0x955], succ=[0xcf89]
    =================================
    0x97e: v97e(0x10) = CONST 
    0x981: v981 = SLOAD v97e(0x10)
    0x982: v982(0x1) = CONST 
    0x984: v984(0xa0) = CONST 
    0x986: v986(0x2) = CONST 
    0x988: v988(0x10000000000000000000000000000000000000000) = EXP v986(0x2), v984(0xa0)
    0x989: v989(0xffffffffffffffffffffffffffffffffffffffff) = SUB v988(0x10000000000000000000000000000000000000000), v982(0x1)
    0x98c: v98c = AND v989(0xffffffffffffffffffffffffffffffffffffffff), v981
    0x98d: v98d(0x0) = CONST 
    0x991: MSTORE v98d(0x0), v98c
    0x992: v992(0x6) = CONST 
    0x994: v994(0x20) = CONST 
    0x998: MSTORE v994(0x20), v992(0x6)
    0x999: v999(0x40) = CONST 
    0x99d: v99d = SHA3 v98d(0x0), v999(0x40)
    0x9a1: SSTORE v99d, v97c_0
    0x9a3: v9a3 = SLOAD v97e(0x10)
    0x9a6: v9a6 = AND v989(0xffffffffffffffffffffffffffffffffffffffff), v9a3
    0x9a8: MSTORE v98d(0x0), v9a6
    0x9a9: v9a9(0x7) = CONST 
    0x9ad: MSTORE v994(0x20), v9a9(0x7)
    0x9ae: v9ae = SHA3 v98d(0x0), v999(0x40)
    0x9af: v9af = TIMESTAMP 
    0x9b1: SSTORE v9ae, v9af
    0x9b2: v9b2(0xd) = CONST 
    0x9b4: v9b4 = SLOAD v9b2(0xd)
    0x9b5: v9b5(0xe) = CONST 
    0x9b7: v9b7 = SLOAD v9b5(0xe)
    0x9b8: v9b8(0x9c4) = CONST 
    0x9bc: v9bc(0xcf89) = CONST 
    0x9c0: v9c0(0xe38) = CONST 
    0x9c3: v9c3_0 = CALLPRIVATE v9c0(0xe38), v9b7, v9b4, v9bc(0xcf89)

    Begin block 0xcf89
    prev=[0x97d], succ=[0x9c4]
    =================================
    0xcf8a: vcf8a(0x64) = CONST 
    0xcf8c: vcf8c(0xe7d) = CONST 
    0xcf8f: vcf8f_0 = CALLPRIVATE vcf8c(0xe7d), vcf8a(0x64), v9c3_0, v9b8(0x9c4)

    Begin block 0x9c4
    prev=[0xcf89], succ=[0xa19, 0xa22]
    =================================
    0x9c5: v9c5(0xd) = CONST 
    0x9c7: SSTORE v9c5(0xd), vcf8f_0
    0x9c9: v9c9(0x10) = CONST 
    0x9cc: v9cc = SLOAD v9c9(0x10)
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e4: v9e4 = AND v9cc, v9e2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x9e5: v9e5 = CALLER 
    0x9e6: v9e6 = OR v9e5, v9e4
    0x9e9: SSTORE v9c9(0x10), v9e6
    0x9ea: v9ea(0x40) = CONST 
    0x9ec: v9ec = MLOAD v9ea(0x40)
    0x9ed: v9ed(0x1) = CONST 
    0x9ef: v9ef(0xa0) = CONST 
    0x9f1: v9f1(0x2) = CONST 
    0x9f3: v9f3(0x10000000000000000000000000000000000000000) = EXP v9f1(0x2), v9ef(0xa0)
    0x9f4: v9f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f3(0x10000000000000000000000000000000000000000), v9ed(0x1)
    0x9f7: v9f7 = AND v9cc, v9f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9fc: v9fc = ISZERO vcf69_0
    0x9fd: v9fd(0x8fc) = CONST 
    0xa00: va00 = MUL v9fd(0x8fc), v9fc
    0xa04: va04(0x0) = CONST 
    0xa0c: va0c = CALL va00, v9f7, vcf69_0, v9ec, va04(0x0), v9ec, va04(0x0)
    0xa12: va12 = ISZERO va0c
    0xa14: va14 = ISZERO va12
    0xa15: va15(0xa22) = CONST 
    0xa18: JUMPI va15(0xa22), va14

    Begin block 0xa19
    prev=[0x9c4], succ=[]
    =================================
    0xa19: va19 = RETURNDATASIZE 
    0xa1a: va1a(0x0) = CONST 
    0xa1d: RETURNDATACOPY va1a(0x0), va1a(0x0), va19
    0xa1e: va1e = RETURNDATASIZE 
    0xa1f: va1f(0x0) = CONST 
    0xa21: REVERT va1f(0x0), va1e

    Begin block 0xa22
    prev=[0x9c4], succ=[0xa2d, 0xcfaf]
    =================================
    0xa22_0x3: va22_3 = PHI v8c7(0x0), v8d9
    0xa24: va24(0x0) = CONST 
    0xa27: va27 = GT va22_3, va24(0x0)
    0xa28: va28 = ISZERO va27
    0xa29: va29(0xcfaf) = CONST 
    0xa2c: JUMPI va29(0xcfaf), va28

    Begin block 0xa2d
    prev=[0xa22], succ=[0xa50, 0xa59]
    =================================
    0xa2d: va2d(0x40) = CONST 
    0xa2d_0x2: va2d_2 = PHI v8c7(0x0), v8d9
    0xa2f: va2f = MLOAD va2d(0x40)
    0xa30: va30 = CALLER 
    0xa33: va33 = ISZERO va2d_2
    0xa34: va34(0x8fc) = CONST 
    0xa37: va37 = MUL va34(0x8fc), va33
    0xa3b: va3b(0x0) = CONST 
    0xa43: va43 = CALL va37, va30, va2d_2, va2f, va3b(0x0), va2f, va3b(0x0)
    0xa49: va49 = ISZERO va43
    0xa4b: va4b = ISZERO va49
    0xa4c: va4c(0xa59) = CONST 
    0xa4f: JUMPI va4c(0xa59), va4b

    Begin block 0xa50
    prev=[0xa2d], succ=[]
    =================================
    0xa50: va50 = RETURNDATASIZE 
    0xa51: va51(0x0) = CONST 
    0xa54: RETURNDATACOPY va51(0x0), va51(0x0), va50
    0xa55: va55 = RETURNDATASIZE 
    0xa56: va56(0x0) = CONST 
    0xa58: REVERT va56(0x0), va55

    Begin block 0xa59
    prev=[0xa2d], succ=[]
    =================================
    0xa5f: RETURNPRIVATE v885arg0

    Begin block 0xcfaf
    prev=[0xa22], succ=[]
    =================================
    0xcfb4: RETURNPRIVATE v885arg0

    Begin block 0x8e5
    prev=[0x8c6], succ=[0x8e9]
    =================================
    0x8e6: v8e6 = CALLVALUE 
    0x31ee: v31ee(0x8e9) = CONST 
    0x320e: JUMP v31ee(0x8e9)

}

function 0xa60(va60arg0) private {
    Begin block 0xa60
    prev=[], succ=[0xcfd4]
    =================================
    0xa61: va61 = CALLER 
    0xa62: va62(0x0) = CONST 
    0xa66: MSTORE va62(0x0), va61
    0xa67: va67(0x6) = CONST 
    0xa69: va69(0x20) = CONST 
    0xa6b: MSTORE va69(0x20), va67(0x6)
    0xa6c: va6c(0x40) = CONST 
    0xa6f: va6f = SHA3 va62(0x0), va6c(0x40)
    0xa70: va70 = SLOAD va6f
    0xa75: va75(0xa81) = CONST 
    0xa79: va79(0xcfd4) = CONST 
    0xa7d: va7d(0xd4b) = CONST 
    0xa80: va80_0 = CALLPRIVATE va7d(0xd4b), va61, va79(0xcfd4)

    Begin block 0xcfd4
    prev=[0xa60], succ=[0xa81]
    =================================
    0xcfd5: vcfd5(0xe6e) = CONST 
    0xcfd8: vcfd8_0 = CALLPRIVATE vcfd5(0xe6e), va80_0, va70, va75(0xa81)

    Begin block 0xa81
    prev=[0xcfd4], succ=[0xa9d, 0xaaa]
    =================================
    0xa82: va82 = CALLER 
    0xa83: va83(0x0) = CONST 
    0xa87: MSTORE va83(0x0), va82
    0xa88: va88(0xa) = CONST 
    0xa8a: va8a(0x20) = CONST 
    0xa8c: MSTORE va8a(0x20), va88(0xa)
    0xa8d: va8d(0x40) = CONST 
    0xa90: va90 = SHA3 va83(0x0), va8d(0x40)
    0xa91: va91 = SLOAD va90
    0xa95: va95(0xff) = CONST 
    0xa97: va97 = AND va95(0xff), va91
    0xa98: va98 = ISZERO va97
    0xa99: va99(0xaaa) = CONST 
    0xa9c: JUMPI va99(0xaaa), va98

    Begin block 0xa9d
    prev=[0xa81], succ=[0xaa7]
    =================================
    0xa9d: va9d(0xaa7) = CONST 
    0xaa1: vaa1(0x2) = CONST 
    0xaa3: vaa3(0xe38) = CONST 
    0xaa6: vaa6_0 = CALLPRIVATE vaa3(0xe38), vaa1(0x2), vcfd8_0, va9d(0xaa7)

    Begin block 0xaa7
    prev=[0xa9d], succ=[0xaaa]
    =================================
    0x3bee: v3bee(0xaaa) = CONST 
    0x3c0e: JUMP v3bee(0xaaa)

    Begin block 0xaaa
    prev=[0xa81, 0xaa7], succ=[0xabe, 0xcff8]
    =================================
    0xaab: vaab(0x10) = CONST 
    0xaad: vaad = SLOAD vaab(0x10)
    0xaae: vaae(0x1) = CONST 
    0xab0: vab0(0xa0) = CONST 
    0xab2: vab2(0x2) = CONST 
    0xab4: vab4(0x10000000000000000000000000000000000000000) = EXP vab2(0x2), vab0(0xa0)
    0xab5: vab5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vab4(0x10000000000000000000000000000000000000000), vaae(0x1)
    0xab6: vab6 = AND vab5(0xffffffffffffffffffffffffffffffffffffffff), vaad
    0xab7: vab7 = CALLER 
    0xab8: vab8 = EQ vab7, vab6
    0xab9: vab9 = ISZERO vab8
    0xaba: vaba(0xcff8) = CONST 
    0xabd: JUMPI vaba(0xcff8), vab9

    Begin block 0xabe
    prev=[0xaaa], succ=[0xac8]
    =================================
    0xabe: vabe(0xac8) = CONST 
    0xabe_0x0: vabe_0 = PHI vaa6_0, vcfd8_0
    0xac2: vac2(0x4) = CONST 
    0xac4: vac4(0xe38) = CONST 
    0xac7: vac7_0 = CALLPRIVATE vac4(0xe38), vac2(0x4), vabe_0, vabe(0xac8)

    Begin block 0xac8
    prev=[0xabe], succ=[0x17d26]
    =================================
    0x45ee: v45ee(0x17d26) = CONST 
    0x460e: JUMP v45ee(0x17d26)

    Begin block 0x17d26
    prev=[0xac8], succ=[]
    =================================
    0x17d2a: RETURNPRIVATE va60arg0, vac7_0

    Begin block 0xcff8
    prev=[0xaaa], succ=[]
    =================================
    0xcff8_0x0: vcff8_0 = PHI vaa6_0, vcfd8_0
    0xcffc: RETURNPRIVATE va60arg0, vcff8_0

}

function 0xbc5(vbc5arg0, vbc5arg1) private {
    Begin block 0xbc5
    prev=[], succ=[0xd040]
    =================================
    0xbc6: vbc6(0x0) = CONST 
    0xbc8: vbc8(0xd040) = CONST 
    0xbcc: vbcc = ADDRESS 
    0xbcd: vbcd = BALANCE vbcc
    0xbce: vbce(0x5bd) = CONST 
    0xbd1: vbd1_0 = CALLPRIVATE vbce(0x5bd), vbcd, vbc5arg0, vbc8(0xd040)

    Begin block 0xd040
    prev=[0xbc5], succ=[]
    =================================
    0xd045: RETURNPRIVATE vbc5arg1, vbd1_0

}

function 0xbd2(vbd2arg0, vbd2arg1) private {
    Begin block 0xbd2
    prev=[], succ=[0xd065]
    =================================
    0xbd3: vbd3(0x0) = CONST 
    0xbd5: vbd5(0xd065) = CONST 
    0xbd9: vbd9(0x9) = CONST 
    0xbdb: vbdb = SLOAD vbd9(0x9)
    0xbdc: vbdc = ADDRESS 
    0xbdd: vbdd(0x1) = CONST 
    0xbdf: vbdf(0xa0) = CONST 
    0xbe1: vbe1(0x2) = CONST 
    0xbe3: vbe3(0x10000000000000000000000000000000000000000) = EXP vbe1(0x2), vbdf(0xa0)
    0xbe4: vbe4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe3(0x10000000000000000000000000000000000000000), vbdd(0x1)
    0xbe5: vbe5 = AND vbe4(0xffffffffffffffffffffffffffffffffffffffff), vbdc
    0xbe6: vbe6 = BALANCE vbe5
    0xbe7: vbe7(0x522) = CONST 
    0xbea: vbea_0 = CALLPRIVATE vbe7(0x522), vbe6, vbdb, vbd2arg0, vbd5(0xd065)

    Begin block 0xd065
    prev=[0xbd2], succ=[]
    =================================
    0xd06a: RETURNPRIVATE vbd2arg1, vbea_0

}

function 0xc06(vc06arg0) private {
    Begin block 0xc06
    prev=[], succ=[0xc1a, 0xc1e]
    =================================
    0xc07: vc07(0x4) = CONST 
    0xc09: vc09 = SLOAD vc07(0x4)
    0xc0a: vc0a(0x0) = CONST 
    0xc11: vc11(0xff) = CONST 
    0xc13: vc13 = AND vc11(0xff), vc09
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15 = ISZERO vc14
    0xc16: vc16(0xc1e) = CONST 
    0xc19: JUMPI vc16(0xc1e), vc15

    Begin block 0xc1a
    prev=[0xc06], succ=[]
    =================================
    0xc1a: vc1a(0x0) = CONST 
    0xc1d: REVERT vc1a(0x0), vc1a(0x0)

    Begin block 0xc1e
    prev=[0xc06], succ=[0xc29, 0xc2d]
    =================================
    0xc1f: vc1f(0xb) = CONST 
    0xc21: vc21 = SLOAD vc1f(0xb)
    0xc22: vc22 = CALLVALUE 
    0xc23: vc23 = LT vc22, vc21
    0xc24: vc24 = ISZERO vc23
    0xc25: vc25(0xc2d) = CONST 
    0xc28: JUMPI vc25(0xc2d), vc24

    Begin block 0xc29
    prev=[0xc1e], succ=[]
    =================================
    0xc29: vc29(0x0) = CONST 
    0xc2c: REVERT vc29(0x0), vc29(0x0)

    Begin block 0xc2d
    prev=[0xc1e], succ=[0xc3c, 0xc4c]
    =================================
    0xc2e: vc2e(0x0) = CONST 
    0xc32: vc32(0xb) = CONST 
    0xc34: vc34 = SLOAD vc32(0xb)
    0xc35: vc35 = CALLVALUE 
    0xc36: vc36 = GT vc35, vc34
    0xc37: vc37 = ISZERO vc36
    0xc38: vc38(0xc4c) = CONST 
    0xc3b: JUMPI vc38(0xc4c), vc37

    Begin block 0xc3c
    prev=[0xc2d], succ=[0xc50]
    =================================
    0xc3c: vc3c(0xb) = CONST 
    0xc3e: vc3e = SLOAD vc3c(0xb)
    0xc3f: vc3f = CALLVALUE 
    0xc40: vc40 = SUB vc3f, vc3e
    0xc43: vc43(0xb) = CONST 
    0xc45: vc45 = SLOAD vc43(0xb)
    0xc48: vc48(0xc50) = CONST 
    0xc4b: JUMP vc48(0xc50)

    Begin block 0xc50
    prev=[0xc3c, 0xc4c], succ=[0xc58]
    =================================
    0xc51: vc51(0xc58) = CONST 
    0xc54: vc54(0xa60) = CONST 
    0xc57: vc57_0 = CALLPRIVATE vc54(0xa60), vc51(0xc58)

    Begin block 0xc58
    prev=[0xc50], succ=[0xc75]
    =================================
    0xc59: vc59 = CALLER 
    0xc5a: vc5a(0x0) = CONST 
    0xc5e: MSTORE vc5a(0x0), vc59
    0xc5f: vc5f(0x6) = CONST 
    0xc61: vc61(0x20) = CONST 
    0xc63: MSTORE vc61(0x20), vc5f(0x6)
    0xc64: vc64(0x40) = CONST 
    0xc67: vc67 = SHA3 vc5a(0x0), vc64(0x40)
    0xc68: vc68 = SLOAD vc67
    0xc6c: vc6c(0xc75) = CONST 
    0xc71: vc71(0xe6e) = CONST 
    0xc74: vc74_0 = CALLPRIVATE vc71(0xe6e), vc57_0, vc68, vc6c(0xc75)

    Begin block 0xc75
    prev=[0xc58], succ=[0xcce]
    =================================
    0xc75_0x3: vc75_3 = PHI vc45, vc4d
    0xc76: vc76 = CALLER 
    0xc77: vc77(0x0) = CONST 
    0xc7b: MSTORE vc77(0x0), vc76
    0xc7c: vc7c(0x6) = CONST 
    0xc7e: vc7e(0x20) = CONST 
    0xc82: MSTORE vc7e(0x20), vc7c(0x6)
    0xc83: vc83(0x40) = CONST 
    0xc87: vc87 = SHA3 vc77(0x0), vc83(0x40)
    0xc8b: SSTORE vc87, vc74_0
    0xc8c: vc8c(0x7) = CONST 
    0xc8f: MSTORE vc7e(0x20), vc8c(0x7)
    0xc92: vc92 = SHA3 vc77(0x0), vc83(0x40)
    0xc93: vc93 = TIMESTAMP 
    0xc95: SSTORE vc92, vc93
    0xc96: vc96(0xa) = CONST 
    0xc99: MSTORE vc7e(0x20), vc96(0xa)
    0xc9a: vc9a = SHA3 vc77(0x0), vc83(0x40)
    0xc9c: vc9c = SLOAD vc9a
    0xc9d: vc9d(0xff) = CONST 
    0xc9f: vc9f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc9d(0xff)
    0xca0: vca0 = AND vc9f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc9c
    0xca1: vca1(0x1) = CONST 
    0xca3: vca3 = OR vca1(0x1), vca0
    0xca5: SSTORE vc9a, vca3
    0xca6: vca6(0xc) = CONST 
    0xca8: vca8 = SLOAD vca6(0xc)
    0xca9: vca9(0xb) = CONST 
    0xcac: vcac = SLOAD vca9(0xb)
    0xcaf: vcaf = ADD vca8, vcac
    0xcb1: SSTORE vca9(0xb), vcaf
    0xcb2: vcb2(0x4) = CONST 
    0xcb4: vcb4 = SLOAD vcb2(0x4)
    0xcb5: vcb5(0x100) = CONST 
    0xcb9: vcb9 = DIV vcb4, vcb5(0x100)
    0xcba: vcba(0x1) = CONST 
    0xcbc: vcbc(0xa0) = CONST 
    0xcbe: vcbe(0x2) = CONST 
    0xcc0: vcc0(0x10000000000000000000000000000000000000000) = EXP vcbe(0x2), vcbc(0xa0)
    0xcc1: vcc1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc0(0x10000000000000000000000000000000000000000), vcba(0x1)
    0xcc2: vcc2 = AND vcc1(0xffffffffffffffffffffffffffffffffffffffff), vcb9
    0xcc3: vcc3(0x8fc) = CONST 
    0xcc6: vcc6(0xcce) = CONST 
    0xcca: vcca(0x713) = CONST 
    0xccd: vccd_0 = CALLPRIVATE vcca(0x713), vc75_3, vcc6(0xcce)

    Begin block 0xcce
    prev=[0xc75], succ=[0xced, 0xcf6]
    =================================
    0xccf: vccf(0x40) = CONST 
    0xcd1: vcd1 = MLOAD vccf(0x40)
    0xcd3: vcd3 = ISZERO vccd_0
    0xcd6: vcd6 = MUL vcc3(0x8fc), vcd3
    0xcd8: vcd8(0x0) = CONST 
    0xce0: vce0 = CALL vcd6, vcc2, vccd_0, vcd1, vcd8(0x0), vcd1, vcd8(0x0)
    0xce6: vce6 = ISZERO vce0
    0xce8: vce8 = ISZERO vce6
    0xce9: vce9(0xcf6) = CONST 
    0xcec: JUMPI vce9(0xcf6), vce8

    Begin block 0xced
    prev=[0xcce], succ=[]
    =================================
    0xced: vced = RETURNDATASIZE 
    0xcee: vcee(0x0) = CONST 
    0xcf1: RETURNDATACOPY vcee(0x0), vcee(0x0), vced
    0xcf2: vcf2 = RETURNDATASIZE 
    0xcf3: vcf3(0x0) = CONST 
    0xcf5: REVERT vcf3(0x0), vcf2

    Begin block 0xcf6
    prev=[0xcce], succ=[0xd01, 0xd2d]
    =================================
    0xcf6_0x2: vcf6_2 = PHI vc2e(0x0), vc40
    0xcf8: vcf8(0x0) = CONST 
    0xcfb: vcfb = GT vcf6_2, vcf8(0x0)
    0xcfc: vcfc = ISZERO vcfb
    0xcfd: vcfd(0xd2d) = CONST 
    0xd00: JUMPI vcfd(0xd2d), vcfc

    Begin block 0xd01
    prev=[0xcf6], succ=[0xd24, 0xd08a]
    =================================
    0xd01: vd01(0x40) = CONST 
    0xd01_0x1: vd01_1 = PHI vc2e(0x0), vc40
    0xd03: vd03 = MLOAD vd01(0x40)
    0xd04: vd04 = CALLER 
    0xd07: vd07 = ISZERO vd01_1
    0xd08: vd08(0x8fc) = CONST 
    0xd0b: vd0b = MUL vd08(0x8fc), vd07
    0xd0f: vd0f(0x0) = CONST 
    0xd17: vd17 = CALL vd0b, vd04, vd01_1, vd03, vd0f(0x0), vd03, vd0f(0x0)
    0xd1d: vd1d = ISZERO vd17
    0xd1f: vd1f = ISZERO vd1d
    0xd20: vd20(0xd08a) = CONST 
    0xd23: JUMPI vd20(0xd08a), vd1f

    Begin block 0xd24
    prev=[0xd01], succ=[]
    =================================
    0xd24: vd24 = RETURNDATASIZE 
    0xd25: vd25(0x0) = CONST 
    0xd28: RETURNDATACOPY vd25(0x0), vd25(0x0), vd24
    0xd29: vd29 = RETURNDATASIZE 
    0xd2a: vd2a(0x0) = CONST 
    0xd2c: REVERT vd2a(0x0), vd29

    Begin block 0xd08a
    prev=[0xd01], succ=[]
    =================================
    0xd08f: RETURNPRIVATE vc06arg0

    Begin block 0xd2d
    prev=[0xcf6], succ=[]
    =================================
    0xd31: RETURNPRIVATE vc06arg0

    Begin block 0xc4c
    prev=[0xc2d], succ=[0xc50]
    =================================
    0xc4d: vc4d = CALLVALUE 
    0x4fee: v4fee(0xc50) = CONST 
    0x500e: JUMP v4fee(0xc50)

}

function 0xd4b(vd4barg0, vd4barg1) private {
    Begin block 0xd4b
    prev=[], succ=[0xd76]
    =================================
    0xd4c: vd4c(0x0) = CONST 
    0xd4f: vd4f = SLOAD vd4c(0x0)
    0xd50: vd50(0x1) = CONST 
    0xd52: vd52(0xa0) = CONST 
    0xd54: vd54(0x2) = CONST 
    0xd56: vd56(0x10000000000000000000000000000000000000000) = EXP vd54(0x2), vd52(0xa0)
    0xd57: vd57(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd56(0x10000000000000000000000000000000000000000), vd50(0x1)
    0xd59: vd59 = AND vd4barg0, vd57(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5b: MSTORE vd4c(0x0), vd59
    0xd5c: vd5c(0x7) = CONST 
    0xd5e: vd5e(0x20) = CONST 
    0xd60: MSTORE vd5e(0x20), vd5c(0x7)
    0xd61: vd61(0x40) = CONST 
    0xd64: vd64 = SHA3 vd4c(0x0), vd61(0x40)
    0xd65: vd65 = SLOAD vd64
    0xd68: vd68(0xd7b) = CONST 
    0xd6c: vd6c(0xd76) = CONST 
    0xd70: vd70 = TIMESTAMP 
    0xd72: vd72(0xe94) = CONST 
    0xd75: vd75_0 = CALLPRIVATE vd72(0xe94), vd65, vd70, vd6c(0xd76)

    Begin block 0xd76
    prev=[0xd4b], succ=[0xd7b]
    =================================
    0xd77: vd77(0xea6) = CONST 
    0xd7a: vd7a_0 = CALLPRIVATE vd77(0xea6), vd75_0, vd4f, vd68(0xd7b)

    Begin block 0xd7b
    prev=[0xd76], succ=[0xd0af]
    =================================
    0xd7c: vd7c(0x1) = CONST 
    0xd7e: vd7e(0xa0) = CONST 
    0xd80: vd80(0x2) = CONST 
    0xd82: vd82(0x10000000000000000000000000000000000000000) = EXP vd80(0x2), vd7e(0xa0)
    0xd83: vd83(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd82(0x10000000000000000000000000000000000000000), vd7c(0x1)
    0xd85: vd85 = AND vd4barg0, vd83(0xffffffffffffffffffffffffffffffffffffffff)
    0xd86: vd86(0x0) = CONST 
    0xd8a: MSTORE vd86(0x0), vd85
    0xd8b: vd8b(0x5) = CONST 
    0xd8d: vd8d(0x20) = CONST 
    0xd8f: MSTORE vd8d(0x20), vd8b(0x5)
    0xd90: vd90(0x40) = CONST 
    0xd93: vd93 = SHA3 vd86(0x0), vd90(0x40)
    0xd94: vd94 = SLOAD vd93
    0xd98: vd98(0xd0af) = CONST 
    0xd9e: vd9e(0xe38) = CONST 
    0xda1: vda1_0 = CALLPRIVATE vd9e(0xe38), vd94, vd7a_0, vd98(0xd0af)

    Begin block 0xd0af
    prev=[0xd7b], succ=[]
    =================================
    0xd0b5: RETURNPRIVATE vd4barg1, vda1_0

}

function 0xdb7(vdb7arg0, vdb7arg1) private {
    Begin block 0xdb7
    prev=[], succ=[0xd0d5]
    =================================
    0xdb8: vdb8(0x1) = CONST 
    0xdba: vdba(0xa0) = CONST 
    0xdbc: vdbc(0x2) = CONST 
    0xdbe: vdbe(0x10000000000000000000000000000000000000000) = EXP vdbc(0x2), vdba(0xa0)
    0xdbf: vdbf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdbe(0x10000000000000000000000000000000000000000), vdb8(0x1)
    0xdc1: vdc1 = AND vdb7arg0, vdbf(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc2: vdc2(0x0) = CONST 
    0xdc6: MSTORE vdc2(0x0), vdc1
    0xdc7: vdc7(0x6) = CONST 
    0xdc9: vdc9(0x20) = CONST 
    0xdcb: MSTORE vdc9(0x20), vdc7(0x6)
    0xdcc: vdcc(0x40) = CONST 
    0xdcf: vdcf = SHA3 vdc2(0x0), vdcc(0x40)
    0xdd0: vdd0 = SLOAD vdcf
    0xdd3: vdd3(0xddf) = CONST 
    0xdd7: vdd7(0xd0d5) = CONST 
    0xddb: vddb(0xd4b) = CONST 
    0xdde: vdde_0 = CALLPRIVATE vddb(0xd4b), vdb7arg0, vdd7(0xd0d5)

    Begin block 0xd0d5
    prev=[0xdb7], succ=[0xddf]
    =================================
    0xd0d6: vd0d6(0xe6e) = CONST 
    0xd0d9: vd0d9_0 = CALLPRIVATE vd0d6(0xe6e), vdde_0, vdd0, vdd3(0xddf)

    Begin block 0xddf
    prev=[0xd0d5], succ=[0xe04, 0xe11]
    =================================
    0xde0: vde0(0x1) = CONST 
    0xde2: vde2(0xa0) = CONST 
    0xde4: vde4(0x2) = CONST 
    0xde6: vde6(0x10000000000000000000000000000000000000000) = EXP vde4(0x2), vde2(0xa0)
    0xde7: vde7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde6(0x10000000000000000000000000000000000000000), vde0(0x1)
    0xde9: vde9 = AND vdb7arg0, vde7(0xffffffffffffffffffffffffffffffffffffffff)
    0xdea: vdea(0x0) = CONST 
    0xdee: MSTORE vdea(0x0), vde9
    0xdef: vdef(0xa) = CONST 
    0xdf1: vdf1(0x20) = CONST 
    0xdf3: MSTORE vdf1(0x20), vdef(0xa)
    0xdf4: vdf4(0x40) = CONST 
    0xdf7: vdf7 = SHA3 vdea(0x0), vdf4(0x40)
    0xdf8: vdf8 = SLOAD vdf7
    0xdfc: vdfc(0xff) = CONST 
    0xdfe: vdfe = AND vdfc(0xff), vdf8
    0xdff: vdff = ISZERO vdfe
    0xe00: ve00(0xe11) = CONST 
    0xe03: JUMPI ve00(0xe11), vdff

    Begin block 0xe04
    prev=[0xddf], succ=[0xe0e]
    =================================
    0xe04: ve04(0xe0e) = CONST 
    0xe08: ve08(0x2) = CONST 
    0xe0a: ve0a(0xe38) = CONST 
    0xe0d: ve0d_0 = CALLPRIVATE ve0a(0xe38), ve08(0x2), vd0d9_0, ve04(0xe0e)

    Begin block 0xe0e
    prev=[0xe04], succ=[0xe11]
    =================================
    0x59ee: v59ee(0xe11) = CONST 
    0x5a0e: JUMP v59ee(0xe11)

    Begin block 0xe11
    prev=[0xddf, 0xe0e], succ=[0xe28, 0xd0f9]
    =================================
    0xe12: ve12(0x10) = CONST 
    0xe14: ve14 = SLOAD ve12(0x10)
    0xe15: ve15(0x1) = CONST 
    0xe17: ve17(0xa0) = CONST 
    0xe19: ve19(0x2) = CONST 
    0xe1b: ve1b(0x10000000000000000000000000000000000000000) = EXP ve19(0x2), ve17(0xa0)
    0xe1c: ve1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1b(0x10000000000000000000000000000000000000000), ve15(0x1)
    0xe1f: ve1f = AND ve1c(0xffffffffffffffffffffffffffffffffffffffff), vdb7arg0
    0xe21: ve21 = AND ve14, ve1c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe22: ve22 = EQ ve21, ve1f
    0xe23: ve23 = ISZERO ve22
    0xe24: ve24(0xd0f9) = CONST 
    0xe27: JUMPI ve24(0xd0f9), ve23

    Begin block 0xe28
    prev=[0xe11], succ=[0xd11e]
    =================================
    0xe28: ve28(0xd11e) = CONST 
    0xe28_0x0: ve28_0 = PHI ve0d_0, vd0d9_0
    0xe2c: ve2c(0x4) = CONST 
    0xe2e: ve2e(0xe38) = CONST 
    0xe31: ve31_0 = CALLPRIVATE ve2e(0xe38), ve2c(0x4), ve28_0, ve28(0xd11e)

    Begin block 0xd11e
    prev=[0xe28], succ=[]
    =================================
    0xd124: RETURNPRIVATE vdb7arg1, ve31_0

    Begin block 0xd0f9
    prev=[0xe11], succ=[]
    =================================
    0xd0f9_0x0: vd0f9_0 = PHI ve0d_0, vd0d9_0
    0xd0fe: RETURNPRIVATE vdb7arg1, vd0f9_0

}

function 0xe38(ve38arg0, ve38arg1, ve38arg2) private {
    Begin block 0xe38
    prev=[], succ=[0xe43, 0xe4b]
    =================================
    0xe39: ve39(0x0) = CONST 
    0xe3d: ve3d = ISZERO ve38arg1
    0xe3e: ve3e = ISZERO ve3d
    0xe3f: ve3f(0xe4b) = CONST 
    0xe42: JUMPI ve3f(0xe4b), ve3e

    Begin block 0xe43
    prev=[0xe38], succ=[0xd144]
    =================================
    0xe43: ve43(0x0) = CONST 
    0xe47: ve47(0xd144) = CONST 
    0xe4a: JUMP ve47(0xd144)

    Begin block 0xd144
    prev=[0xe43], succ=[]
    =================================
    0xd14a: RETURNPRIVATE ve38arg2, ve43(0x0)

    Begin block 0xe4b
    prev=[0xe38], succ=[0xe5a, 0xe5b]
    =================================
    0xe4f: ve4f = MUL ve38arg0, ve38arg1
    0xe54: ve54 = ISZERO ve38arg1
    0xe55: ve55 = ISZERO ve54
    0xe56: ve56(0xe5b) = CONST 
    0xe59: JUMPI ve56(0xe5b), ve55

    Begin block 0xe5a
    prev=[0xe4b], succ=[]
    =================================
    0xe5a: THROW 

    Begin block 0xe5b
    prev=[0xe4b], succ=[0xe62, 0xd16a]
    =================================
    0xe5c: ve5c = DIV ve4f, ve38arg1
    0xe5d: ve5d = EQ ve5c, ve38arg0
    0xe5e: ve5e(0xd16a) = CONST 
    0xe61: JUMPI ve5e(0xd16a), ve5d

    Begin block 0xe62
    prev=[0xe5b], succ=[]
    =================================
    0xe62: THROW 

    Begin block 0xd16a
    prev=[0xe5b], succ=[0x17d70]
    =================================
    0x126f5: v126f5(0x17d70) = CONST 
    0x12715: JUMP v126f5(0x17d70)

    Begin block 0x17d70
    prev=[0xd16a], succ=[]
    =================================
    0x17d76: RETURNPRIVATE ve38arg2, ve4f

}

function 0xe6e(ve6earg0, ve6earg1, ve6earg2) private {
    Begin block 0xe6e
    prev=[], succ=[0xe7c, 0x12735]
    =================================
    0xe6f: ve6f(0x0) = CONST 
    0xe73: ve73 = ADD ve6earg0, ve6earg1
    0xe76: ve76 = LT ve73, ve6earg1
    0xe77: ve77 = ISZERO ve76
    0xe78: ve78(0x12735) = CONST 
    0xe7b: JUMPI ve78(0x12735), ve77

    Begin block 0xe7c
    prev=[0xe6e], succ=[]
    =================================
    0xe7c: THROW 

    Begin block 0x12735
    prev=[0xe6e], succ=[0x17d96]
    =================================
    0x17cc0: v17cc0(0x17d96) = CONST 
    0x17ce0: JUMP v17cc0(0x17d96)

    Begin block 0x17d96
    prev=[0x12735], succ=[]
    =================================
    0x17d9c: RETURNPRIVATE ve6earg2, ve73

}

function 0xe7d(ve7darg0, ve7darg1, ve7darg2) private {
    Begin block 0xe7d
    prev=[], succ=[0xe8a, 0xe8b]
    =================================
    0xe7e: ve7e(0x0) = CONST 
    0xe84: ve84 = ISZERO ve7darg0
    0xe85: ve85 = ISZERO ve84
    0xe86: ve86(0xe8b) = CONST 
    0xe89: JUMPI ve86(0xe8b), ve85

    Begin block 0xe8a
    prev=[0xe7d], succ=[]
    =================================
    0xe8a: THROW 

    Begin block 0xe8b
    prev=[0xe7d], succ=[]
    =================================
    0xe8c: ve8c = DIV ve7darg1, ve7darg0
    0xe93: RETURNPRIVATE ve7darg2, ve8c

}

function 0xe94(ve94arg0, ve94arg1, ve94arg2) private {
    Begin block 0xe94
    prev=[], succ=[0xe9f, 0xea0]
    =================================
    0xe95: ve95(0x0) = CONST 
    0xe99: ve99 = GT ve94arg0, ve94arg1
    0xe9a: ve9a = ISZERO ve99
    0xe9b: ve9b(0xea0) = CONST 
    0xe9e: JUMPI ve9b(0xea0), ve9a

    Begin block 0xe9f
    prev=[0xe94], succ=[]
    =================================
    0xe9f: THROW 

    Begin block 0xea0
    prev=[0xe94], succ=[]
    =================================
    0xea3: vea3 = SUB ve94arg1, ve94arg0
    0xea5: RETURNPRIVATE ve94arg2, vea3

}

function 0xea6(vea6arg0, vea6arg1, vea6arg2) private {
    Begin block 0xea6
    prev=[], succ=[0xeb0, 0xeb5]
    =================================
    0xea7: vea7(0x0) = CONST 
    0xeab: veab = LT vea6arg1, vea6arg0
    0xeac: veac(0xeb5) = CONST 
    0xeaf: JUMPI veac(0xeb5), veab

    Begin block 0xeb0
    prev=[0xea6], succ=[0x17d00]
    =================================
    0xeb1: veb1(0x17d00) = CONST 
    0xeb4: JUMP veb1(0x17d00)

    Begin block 0x17d00
    prev=[0xeb0], succ=[]
    =================================
    0x17d06: RETURNPRIVATE vea6arg2, vea6arg0

    Begin block 0xeb5
    prev=[0xea6], succ=[]
    =================================
    0xebb: RETURNPRIVATE vea6arg2, vea6arg1

}

