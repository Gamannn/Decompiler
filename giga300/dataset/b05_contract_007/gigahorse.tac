// ---- Gigahorse recovered facts ----
// Contract: b05_contract_007
// Public functions (43):
//   GRAPE_SECS_TO_GROW_VINE()  [0x33d97457]
//   LAND_ADDRESS()  [0x78e7e5ea]
//   STARTING_VINES()  [0xf6b9fd79]
//   VINE_CAPACITY_PER_LAND()  [0xa99ce372]
//   addFreeVineyard(address)  [0xdd7db870]
//   buildWinery()  [0x3fdb372a]
//   buyGrapes()  [0x8ba8ffc6]
//   calculateGrapeBuy(uint256,uint256)  [0xc0e5f0d]
//   calculateGrapeBuySimple(uint256)  [0x868a8813]
//   calculateGrapeSell(uint256)  [0x3632803f]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   ceoAddress()  [0xa0f8168]
//   ceoWallet()  [0x389cabee]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getFreeVines()  [0xeeca6df7]
//   getGrapesSinceLastHarvest(address)  [0xc12c202c]
//   getGrapesToBuildWinery()  [0xaba47d1a]
//   getMyGrapes()  [0x49948b0]
//   getMyLandMultiplier()  [0x463c3347]
//   getMyVines()  [0xc453cdd4]
//   getMyWine()  [0xb085a5af]
//   getWineProductionRate()  [0x98e3d1d3]
//   grapesToBuildWinery()  [0x88865347]
//   grapesToProduceBottle()  [0x84691cd8]
//   harvest(address)  [0xe5c011e]
//   initialized()  [0x158ef93e]
//   landMultiplier(address)  [0xbfaabb84]
//   lastHarvest(address)  [0x486b9f88]
//   marketGrapes()  [0xb95a8327]
//   produceWine()  [0x6e4df96e]
//   purchasedGrapes(address)  [0xb86deb9]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellGrapes()  [0xeab9eb2d]
//   setLandProductionMultiplier(address)  [0x2009a059]
//   setLandProductionMultiplierCCUser(bytes32,address)  [0x8700522a]
//   totalVineCapacity(address)  [0x2011f8db]
//   transferWalletOwnership(address)  [0xbf3b1101]
//   vineyardVines(address)  [0x5f7d35a9]
//   wineInCellar(address)  [0xff727258]
//   wineProductionRate(address)  [0xd1df8b5a]
// Storage (15 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x0, bytes 1-20, width 20 bytes (address-sized)   [stor0x0_1_20]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-19, width 20 bytes (address-sized)   [stor0xd_0_19]
// Access-guarded functions (5):
//   buildWinery() guarded by 0x2
//   buildWinery() guarded by 0x3
//   buildWinery() guarded by 0x4
//   buildWinery() guarded by 0x5
//   buildWinery() guarded by 0x7
//   buildWinery() guarded by 0x9
//   buildWinery() guarded by 0xa
//   buyGrapes() guarded by 0x2
//   buyGrapes() guarded by 0x3
//   buyGrapes() guarded by 0x4
//   buyGrapes() guarded by 0x5
//   buyGrapes() guarded by 0x7
//   buyGrapes() guarded by 0x9
//   buyGrapes() guarded by 0xa
//   harvest(address) guarded by 0x2
//   harvest(address) guarded by 0x3
//   harvest(address) guarded by 0x4
//   harvest(address) guarded by 0x5
//   harvest(address) guarded by 0x7
//   harvest(address) guarded by 0x8
//   harvest(address) guarded by 0x9
//   harvest(address) guarded by 0xa
//   setLandProductionMultiplierCCUser(bytes32,address) guarded by stor0x0_1_20 [owner/access-guarded]
//   transferWalletOwnership(address) guarded by stor0x0_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x442f0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x294f0: v294f0(0x442f0) = CONST 
    0x29510: JUMPI v294f0(0x442f0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x44cf0]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x49948b0) = CONST 
    0x22: v22 = EQ v1b, v1c(0x49948b0)
    0x29ef0: v29ef0(0x44cf0) = CONST 
    0x29f10: JUMPI v29ef0(0x44cf0), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x456f0]
    =================================
    0x28: v28(0xa0f8168) = CONST 
    0x2d: v2d = EQ v28(0xa0f8168), v1b
    0x2a8f0: v2a8f0(0x456f0) = CONST 
    0x2a910: JUMPI v2a8f0(0x456f0), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x460f0]
    =================================
    0x33: v33(0xb86deb9) = CONST 
    0x38: v38 = EQ v33(0xb86deb9), v1b
    0x2b2f0: v2b2f0(0x460f0) = CONST 
    0x2b310: JUMPI v2b2f0(0x460f0), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x46af0]
    =================================
    0x3e: v3e(0xc0e5f0d) = CONST 
    0x43: v43 = EQ v3e(0xc0e5f0d), v1b
    0x2bcf0: v2bcf0(0x46af0) = CONST 
    0x2bd10: JUMPI v2bcf0(0x46af0), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x474f0]
    =================================
    0x49: v49(0xe5c011e) = CONST 
    0x4e: v4e = EQ v49(0xe5c011e), v1b
    0x2c6f0: v2c6f0(0x474f0) = CONST 
    0x2c710: JUMPI v2c6f0(0x474f0), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x47ef0]
    =================================
    0x54: v54(0x12065fe0) = CONST 
    0x59: v59 = EQ v54(0x12065fe0), v1b
    0x2d0f0: v2d0f0(0x47ef0) = CONST 
    0x2d110: JUMPI v2d0f0(0x47ef0), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x488f0]
    =================================
    0x5f: v5f(0x158ef93e) = CONST 
    0x64: v64 = EQ v5f(0x158ef93e), v1b
    0x2daf0: v2daf0(0x488f0) = CONST 
    0x2db10: JUMPI v2daf0(0x488f0), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x492f0]
    =================================
    0x6a: v6a(0x2009a059) = CONST 
    0x6f: v6f = EQ v6a(0x2009a059), v1b
    0x2e4f0: v2e4f0(0x492f0) = CONST 
    0x2e510: JUMPI v2e4f0(0x492f0), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x49cf0]
    =================================
    0x75: v75(0x2011f8db) = CONST 
    0x7a: v7a = EQ v75(0x2011f8db), v1b
    0x2eef0: v2eef0(0x49cf0) = CONST 
    0x2ef10: JUMPI v2eef0(0x49cf0), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x4a6f0]
    =================================
    0x80: v80(0x229824c4) = CONST 
    0x85: v85 = EQ v80(0x229824c4), v1b
    0x2f8f0: v2f8f0(0x4a6f0) = CONST 
    0x2f910: JUMPI v2f8f0(0x4a6f0), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x4b0f0]
    =================================
    0x8b: v8b(0x33d97457) = CONST 
    0x90: v90 = EQ v8b(0x33d97457), v1b
    0x302f0: v302f0(0x4b0f0) = CONST 
    0x30310: JUMPI v302f0(0x4b0f0), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x4baf0]
    =================================
    0x96: v96(0x3632803f) = CONST 
    0x9b: v9b = EQ v96(0x3632803f), v1b
    0x30cf0: v30cf0(0x4baf0) = CONST 
    0x30d10: JUMPI v30cf0(0x4baf0), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x4c4f0]
    =================================
    0xa1: va1(0x389cabee) = CONST 
    0xa6: va6 = EQ va1(0x389cabee), v1b
    0x316f0: v316f0(0x4c4f0) = CONST 
    0x31710: JUMPI v316f0(0x4c4f0), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x4cef0]
    =================================
    0xac: vac(0x3b653755) = CONST 
    0xb1: vb1 = EQ vac(0x3b653755), v1b
    0x320f0: v320f0(0x4cef0) = CONST 
    0x32110: JUMPI v320f0(0x4cef0), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x4d8f0]
    =================================
    0xb7: vb7(0x3bc0461a) = CONST 
    0xbc: vbc = EQ vb7(0x3bc0461a), v1b
    0x32af0: v32af0(0x4d8f0) = CONST 
    0x32b10: JUMPI v32af0(0x4d8f0), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x4e2f0]
    =================================
    0xc2: vc2(0x3fdb372a) = CONST 
    0xc7: vc7 = EQ vc2(0x3fdb372a), v1b
    0x334f0: v334f0(0x4e2f0) = CONST 
    0x33510: JUMPI v334f0(0x4e2f0), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x4ecf0]
    =================================
    0xcd: vcd(0x463c3347) = CONST 
    0xd2: vd2 = EQ vcd(0x463c3347), v1b
    0x33ef0: v33ef0(0x4ecf0) = CONST 
    0x33f10: JUMPI v33ef0(0x4ecf0), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x4f6f0]
    =================================
    0xd8: vd8(0x486b9f88) = CONST 
    0xdd: vdd = EQ vd8(0x486b9f88), v1b
    0x348f0: v348f0(0x4f6f0) = CONST 
    0x34910: JUMPI v348f0(0x4f6f0), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x500f0]
    =================================
    0xe3: ve3(0x5f7d35a9) = CONST 
    0xe8: ve8 = EQ ve3(0x5f7d35a9), v1b
    0x352f0: v352f0(0x500f0) = CONST 
    0x35310: JUMPI v352f0(0x500f0), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x50af0]
    =================================
    0xee: vee(0x6e4df96e) = CONST 
    0xf3: vf3 = EQ vee(0x6e4df96e), v1b
    0x35cf0: v35cf0(0x50af0) = CONST 
    0x35d10: JUMPI v35cf0(0x50af0), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x514f0]
    =================================
    0xf9: vf9(0x78e7e5ea) = CONST 
    0xfe: vfe = EQ vf9(0x78e7e5ea), v1b
    0x366f0: v366f0(0x514f0) = CONST 
    0x36710: JUMPI v366f0(0x514f0), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x51ef0]
    =================================
    0x104: v104(0x84691cd8) = CONST 
    0x109: v109 = EQ v104(0x84691cd8), v1b
    0x370f0: v370f0(0x51ef0) = CONST 
    0x37110: JUMPI v370f0(0x51ef0), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x528f0]
    =================================
    0x10f: v10f(0x868a8813) = CONST 
    0x114: v114 = EQ v10f(0x868a8813), v1b
    0x37af0: v37af0(0x528f0) = CONST 
    0x37b10: JUMPI v37af0(0x528f0), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x532f0]
    =================================
    0x11a: v11a(0x8700522a) = CONST 
    0x11f: v11f = EQ v11a(0x8700522a), v1b
    0x384f0: v384f0(0x532f0) = CONST 
    0x38510: JUMPI v384f0(0x532f0), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x53cf0]
    =================================
    0x125: v125(0x88865347) = CONST 
    0x12a: v12a = EQ v125(0x88865347), v1b
    0x38ef0: v38ef0(0x53cf0) = CONST 
    0x38f10: JUMPI v38ef0(0x53cf0), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x546f0]
    =================================
    0x130: v130(0x8ba8ffc6) = CONST 
    0x135: v135 = EQ v130(0x8ba8ffc6), v1b
    0x398f0: v398f0(0x546f0) = CONST 
    0x39910: JUMPI v398f0(0x546f0), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x550f0]
    =================================
    0x13b: v13b(0x98e3d1d3) = CONST 
    0x140: v140 = EQ v13b(0x98e3d1d3), v1b
    0x3a2f0: v3a2f0(0x550f0) = CONST 
    0x3a310: JUMPI v3a2f0(0x550f0), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x55af0]
    =================================
    0x146: v146(0x9ca423b3) = CONST 
    0x14b: v14b = EQ v146(0x9ca423b3), v1b
    0x3acf0: v3acf0(0x55af0) = CONST 
    0x3ad10: JUMPI v3acf0(0x55af0), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x564f0]
    =================================
    0x151: v151(0xa99ce372) = CONST 
    0x156: v156 = EQ v151(0xa99ce372), v1b
    0x3b6f0: v3b6f0(0x564f0) = CONST 
    0x3b710: JUMPI v3b6f0(0x564f0), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x56ef0]
    =================================
    0x15c: v15c(0xaba47d1a) = CONST 
    0x161: v161 = EQ v15c(0xaba47d1a), v1b
    0x3c0f0: v3c0f0(0x56ef0) = CONST 
    0x3c110: JUMPI v3c0f0(0x56ef0), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x578f0]
    =================================
    0x167: v167(0xb085a5af) = CONST 
    0x16c: v16c = EQ v167(0xb085a5af), v1b
    0x3caf0: v3caf0(0x578f0) = CONST 
    0x3cb10: JUMPI v3caf0(0x578f0), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x582f0]
    =================================
    0x172: v172(0xb95a8327) = CONST 
    0x177: v177 = EQ v172(0xb95a8327), v1b
    0x3d4f0: v3d4f0(0x582f0) = CONST 
    0x3d510: JUMPI v3d4f0(0x582f0), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x58cf0]
    =================================
    0x17d: v17d(0xbf3b1101) = CONST 
    0x182: v182 = EQ v17d(0xbf3b1101), v1b
    0x3def0: v3def0(0x58cf0) = CONST 
    0x3df10: JUMPI v3def0(0x58cf0), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x596f0]
    =================================
    0x188: v188(0xbfaabb84) = CONST 
    0x18d: v18d = EQ v188(0xbfaabb84), v1b
    0x3e8f0: v3e8f0(0x596f0) = CONST 
    0x3e910: JUMPI v3e8f0(0x596f0), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x5a0f0]
    =================================
    0x193: v193(0xc12c202c) = CONST 
    0x198: v198 = EQ v193(0xc12c202c), v1b
    0x3f2f0: v3f2f0(0x5a0f0) = CONST 
    0x3f310: JUMPI v3f2f0(0x5a0f0), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x5aaf0]
    =================================
    0x19e: v19e(0xc453cdd4) = CONST 
    0x1a3: v1a3 = EQ v19e(0xc453cdd4), v1b
    0x3fcf0: v3fcf0(0x5aaf0) = CONST 
    0x3fd10: JUMPI v3fcf0(0x5aaf0), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x5b4f0]
    =================================
    0x1a9: v1a9(0xd1df8b5a) = CONST 
    0x1ae: v1ae = EQ v1a9(0xd1df8b5a), v1b
    0x406f0: v406f0(0x5b4f0) = CONST 
    0x40710: JUMPI v406f0(0x5b4f0), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x5bef0]
    =================================
    0x1b4: v1b4(0xdd7db870) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xdd7db870), v1b
    0x410f0: v410f0(0x5bef0) = CONST 
    0x41110: JUMPI v410f0(0x5bef0), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x5c8f0]
    =================================
    0x1bf: v1bf(0xeab9eb2d) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xeab9eb2d), v1b
    0x41af0: v41af0(0x5c8f0) = CONST 
    0x41b10: JUMPI v41af0(0x5c8f0), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x5d2f0]
    =================================
    0x1ca: v1ca(0xeeca6df7) = CONST 
    0x1cf: v1cf = EQ v1ca(0xeeca6df7), v1b
    0x424f0: v424f0(0x5d2f0) = CONST 
    0x42510: JUMPI v424f0(0x5d2f0), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x5dcf0]
    =================================
    0x1d5: v1d5(0xf6b9fd79) = CONST 
    0x1da: v1da = EQ v1d5(0xf6b9fd79), v1b
    0x42ef0: v42ef0(0x5dcf0) = CONST 
    0x42f10: JUMPI v42ef0(0x5dcf0), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x442f0, 0x5e6f0]
    =================================
    0x1e0: v1e0(0xff727258) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xff727258), v1b
    0x438f0: v438f0(0x5e6f0) = CONST 
    0x43910: JUMPI v438f0(0x5e6f0), v1e5

    Begin block 0x442f0
    prev=[0x0, 0x1df], succ=[]
    =================================
    0x44310: v44310(0x1ea) = CONST 
    0x44330: CALLPRIVATE v44310(0x1ea)

    Begin block 0x5e6f0
    prev=[0x1df], succ=[]
    =================================
    0x5e710: v5e710(0x5e2) = CONST 
    0x5e730: CALLPRIVATE v5e710(0x5e2)

    Begin block 0x5dcf0
    prev=[0x1d4], succ=[]
    =================================
    0x5dd10: v5dd10(0x5cf) = CONST 
    0x5dd30: CALLPRIVATE v5dd10(0x5cf)

    Begin block 0x5d2f0
    prev=[0x1c9], succ=[]
    =================================
    0x5d310: v5d310(0x5bc) = CONST 
    0x5d330: CALLPRIVATE v5d310(0x5bc)

    Begin block 0x5c8f0
    prev=[0x1be], succ=[]
    =================================
    0x5c910: v5c910(0x5a9) = CONST 
    0x5c930: CALLPRIVATE v5c910(0x5a9)

    Begin block 0x5bef0
    prev=[0x1b3], succ=[]
    =================================
    0x5bf10: v5bf10(0x58a) = CONST 
    0x5bf30: CALLPRIVATE v5bf10(0x58a)

    Begin block 0x5b4f0
    prev=[0x1a8], succ=[]
    =================================
    0x5b510: v5b510(0x56b) = CONST 
    0x5b530: CALLPRIVATE v5b510(0x56b)

    Begin block 0x5aaf0
    prev=[0x19d], succ=[]
    =================================
    0x5ab10: v5ab10(0x558) = CONST 
    0x5ab30: CALLPRIVATE v5ab10(0x558)

    Begin block 0x5a0f0
    prev=[0x192], succ=[]
    =================================
    0x5a110: v5a110(0x539) = CONST 
    0x5a130: CALLPRIVATE v5a110(0x539)

    Begin block 0x596f0
    prev=[0x187], succ=[]
    =================================
    0x59710: v59710(0x51a) = CONST 
    0x59730: CALLPRIVATE v59710(0x51a)

    Begin block 0x58cf0
    prev=[0x17c], succ=[]
    =================================
    0x58d10: v58d10(0x4fb) = CONST 
    0x58d30: CALLPRIVATE v58d10(0x4fb)

    Begin block 0x582f0
    prev=[0x171], succ=[]
    =================================
    0x58310: v58310(0x4e8) = CONST 
    0x58330: CALLPRIVATE v58310(0x4e8)

    Begin block 0x578f0
    prev=[0x166], succ=[]
    =================================
    0x57910: v57910(0x4d5) = CONST 
    0x57930: CALLPRIVATE v57910(0x4d5)

    Begin block 0x56ef0
    prev=[0x15b], succ=[]
    =================================
    0x56f10: v56f10(0x4c2) = CONST 
    0x56f30: CALLPRIVATE v56f10(0x4c2)

    Begin block 0x564f0
    prev=[0x150], succ=[]
    =================================
    0x56510: v56510(0x4af) = CONST 
    0x56530: CALLPRIVATE v56510(0x4af)

    Begin block 0x55af0
    prev=[0x145], succ=[]
    =================================
    0x55b10: v55b10(0x490) = CONST 
    0x55b30: CALLPRIVATE v55b10(0x490)

    Begin block 0x550f0
    prev=[0x13a], succ=[]
    =================================
    0x55110: v55110(0x47d) = CONST 
    0x55130: CALLPRIVATE v55110(0x47d)

    Begin block 0x546f0
    prev=[0x12f], succ=[]
    =================================
    0x54710: v54710(0x475) = CONST 
    0x54730: CALLPRIVATE v54710(0x475)

    Begin block 0x53cf0
    prev=[0x124], succ=[]
    =================================
    0x53d10: v53d10(0x462) = CONST 
    0x53d30: CALLPRIVATE v53d10(0x462)

    Begin block 0x532f0
    prev=[0x119], succ=[]
    =================================
    0x53310: v53310(0x440) = CONST 
    0x53330: CALLPRIVATE v53310(0x440)

    Begin block 0x528f0
    prev=[0x10e], succ=[]
    =================================
    0x52910: v52910(0x42a) = CONST 
    0x52930: CALLPRIVATE v52910(0x42a)

    Begin block 0x51ef0
    prev=[0x103], succ=[]
    =================================
    0x51f10: v51f10(0x417) = CONST 
    0x51f30: CALLPRIVATE v51f10(0x417)

    Begin block 0x514f0
    prev=[0xf8], succ=[]
    =================================
    0x51510: v51510(0x404) = CONST 
    0x51530: CALLPRIVATE v51510(0x404)

    Begin block 0x50af0
    prev=[0xed], succ=[]
    =================================
    0x50b10: v50b10(0x3f1) = CONST 
    0x50b30: CALLPRIVATE v50b10(0x3f1)

    Begin block 0x500f0
    prev=[0xe2], succ=[]
    =================================
    0x50110: v50110(0x3d2) = CONST 
    0x50130: CALLPRIVATE v50110(0x3d2)

    Begin block 0x4f6f0
    prev=[0xd7], succ=[]
    =================================
    0x4f710: v4f710(0x3b3) = CONST 
    0x4f730: CALLPRIVATE v4f710(0x3b3)

    Begin block 0x4ecf0
    prev=[0xcc], succ=[]
    =================================
    0x4ed10: v4ed10(0x3a0) = CONST 
    0x4ed30: CALLPRIVATE v4ed10(0x3a0)

    Begin block 0x4e2f0
    prev=[0xc1], succ=[]
    =================================
    0x4e310: v4e310(0x38d) = CONST 
    0x4e330: CALLPRIVATE v4e310(0x38d)

    Begin block 0x4d8f0
    prev=[0xb6], succ=[]
    =================================
    0x4d910: v4d910(0x377) = CONST 
    0x4d930: CALLPRIVATE v4d910(0x377)

    Begin block 0x4cef0
    prev=[0xab], succ=[]
    =================================
    0x4cf10: v4cf10(0x36c) = CONST 
    0x4cf30: CALLPRIVATE v4cf10(0x36c)

    Begin block 0x4c4f0
    prev=[0xa0], succ=[]
    =================================
    0x4c510: v4c510(0x359) = CONST 
    0x4c530: CALLPRIVATE v4c510(0x359)

    Begin block 0x4baf0
    prev=[0x95], succ=[]
    =================================
    0x4bb10: v4bb10(0x343) = CONST 
    0x4bb30: CALLPRIVATE v4bb10(0x343)

    Begin block 0x4b0f0
    prev=[0x8a], succ=[]
    =================================
    0x4b110: v4b110(0x330) = CONST 
    0x4b130: CALLPRIVATE v4b110(0x330)

    Begin block 0x4a6f0
    prev=[0x7f], succ=[]
    =================================
    0x4a710: v4a710(0x314) = CONST 
    0x4a730: CALLPRIVATE v4a710(0x314)

    Begin block 0x49cf0
    prev=[0x74], succ=[]
    =================================
    0x49d10: v49d10(0x2f5) = CONST 
    0x49d30: CALLPRIVATE v49d10(0x2f5)

    Begin block 0x492f0
    prev=[0x69], succ=[]
    =================================
    0x49310: v49310(0x2d6) = CONST 
    0x49330: CALLPRIVATE v49310(0x2d6)

    Begin block 0x488f0
    prev=[0x5e], succ=[]
    =================================
    0x48910: v48910(0x2af) = CONST 
    0x48930: CALLPRIVATE v48910(0x2af)

    Begin block 0x47ef0
    prev=[0x53], succ=[]
    =================================
    0x47f10: v47f10(0x29c) = CONST 
    0x47f30: CALLPRIVATE v47f10(0x29c)

    Begin block 0x474f0
    prev=[0x48], succ=[]
    =================================
    0x47510: v47510(0x27b) = CONST 
    0x47530: CALLPRIVATE v47510(0x27b)

    Begin block 0x46af0
    prev=[0x3d], succ=[]
    =================================
    0x46b10: v46b10(0x262) = CONST 
    0x46b30: CALLPRIVATE v46b10(0x262)

    Begin block 0x460f0
    prev=[0x32], succ=[]
    =================================
    0x46110: v46110(0x243) = CONST 
    0x46130: CALLPRIVATE v46110(0x243)

    Begin block 0x456f0
    prev=[0x27], succ=[]
    =================================
    0x45710: v45710(0x214) = CONST 
    0x45730: CALLPRIVATE v45710(0x214)

    Begin block 0x44cf0
    prev=[0xd], succ=[]
    =================================
    0x44d10: v44d10(0x1ef) = CONST 
    0x44d30: CALLPRIVATE v44d10(0x1ef)

}

function 0x1062(v1062arg0, v1062arg1) private {
    Begin block 0x1062
    prev=[], succ=[0x1088]
    =================================
    0x1063: v1063(0x1) = CONST 
    0x1065: v1065(0xa0) = CONST 
    0x1067: v1067(0x2) = CONST 
    0x1069: v1069(0x10000000000000000000000000000000000000000) = EXP v1067(0x2), v1065(0xa0)
    0x106a: v106a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1069(0x10000000000000000000000000000000000000000), v1063(0x1)
    0x106c: v106c = AND v1062arg0, v106a(0xffffffffffffffffffffffffffffffffffffffff)
    0x106d: v106d(0x0) = CONST 
    0x1071: MSTORE v106d(0x0), v106c
    0x1072: v1072(0x4) = CONST 
    0x1074: v1074(0x20) = CONST 
    0x1076: MSTORE v1074(0x20), v1072(0x4)
    0x1077: v1077(0x40) = CONST 
    0x107a: v107a = SHA3 v106d(0x0), v1077(0x40)
    0x107b: v107b = SLOAD v107a
    0x107e: v107e(0x1088) = CONST 
    0x1082: v1082 = TIMESTAMP 
    0x1084: v1084(0x131b) = CONST 
    0x1087: v1087_0 = CALLPRIVATE v1084(0x131b), v107b, v1082, v107e(0x1088)

    Begin block 0x1088
    prev=[0x1062], succ=[0x10cd]
    =================================
    0x1089: v1089(0x1) = CONST 
    0x108b: v108b(0xa0) = CONST 
    0x108d: v108d(0x2) = CONST 
    0x108f: v108f(0x10000000000000000000000000000000000000000) = EXP v108d(0x2), v108b(0xa0)
    0x1090: v1090(0xffffffffffffffffffffffffffffffffffffffff) = SUB v108f(0x10000000000000000000000000000000000000000), v1089(0x1)
    0x1092: v1092 = AND v1062arg0, v1090(0xffffffffffffffffffffffffffffffffffffffff)
    0x1093: v1093(0x0) = CONST 
    0x1097: MSTORE v1093(0x0), v1092
    0x1098: v1098(0x2) = CONST 
    0x109a: v109a(0x20) = CONST 
    0x109e: MSTORE v109a(0x20), v1098(0x2)
    0x109f: v109f(0x40) = CONST 
    0x10a3: v10a3 = SHA3 v1093(0x0), v109f(0x40)
    0x10a4: v10a4 = SLOAD v10a3
    0x10a5: v10a5(0x7) = CONST 
    0x10a9: MSTORE v109a(0x20), v10a5(0x7)
    0x10ac: v10ac = SHA3 v1093(0x0), v109f(0x40)
    0x10ad: v10ad = SLOAD v10ac
    0x10b1: v10b1(0xbc02) = CONST 
    0x10b7: v10b7(0xbc28) = CONST 
    0x10bd: v10bd(0x1) = CONST 
    0x10c0: v10c0(0xbc4c) = CONST 
    0x10c4: v10c4(0x10cd) = CONST 
    0x10c9: v10c9(0x131b) = CONST 
    0x10cc: v10cc_0 = CALLPRIVATE v10c9(0x131b), v10bd(0x1), v10ad, v10c4(0x10cd)
    0x453c: v453c(0x149f2) = CONST 

    Begin block 0x10cd
    prev=[0x1088], succ=[0xbc4c]
    =================================
    0x10ce: v10ce(0x5) = CONST 
    0x10d0: v10d0(0x12d9) = CONST 
    0x10d3: v10d3_0 = CALLPRIVATE v10d0(0x12d9), v10ce(0x5), v10cc_0, v10c0(0xbc4c)

    Begin block 0xbc4c
    prev=[0x10cd], succ=[0x149f2]
    =================================
    0xbc4d: vbc4d(0x12bf) = CONST 
    0xbc50: vbc50_0 = CALLPRIVATE vbc4d(0x12bf), v10d3_0, v10bd(0x1), v453c(0x149f2)

    Begin block 0x149f2
    prev=[0xbc4c], succ=[0xbc28]
    =================================
    0x149f3: v149f3(0x12f0) = CONST 
    0x149f6: v149f6_0 = CALLPRIVATE v149f3(0x12f0), vbc50_0, v10a4, v10b7(0xbc28)

    Begin block 0xbc28
    prev=[0x149f2], succ=[0xbc02]
    =================================
    0xbc29: vbc29(0x12f0) = CONST 
    0xbc2c: vbc2c_0 = CALLPRIVATE vbc29(0x12f0), v149f6_0, v1087_0, v10b1(0xbc02)

    Begin block 0xbc02
    prev=[0xbc28], succ=[]
    =================================
    0xbc08: RETURNPRIVATE v1062arg1, vbc2c_0

}

function 0x1107(v1107arg0, v1107arg1) private {
    Begin block 0x1107
    prev=[], succ=[0x1114, 0x1118]
    =================================
    0x1108: v1108(0x0) = CONST 
    0x110a: v110a = SLOAD v1108(0x0)
    0x110b: v110b(0xff) = CONST 
    0x110d: v110d = AND v110b(0xff), v110a
    0x110e: v110e = ISZERO v110d
    0x110f: v110f = ISZERO v110e
    0x1110: v1110(0x1118) = CONST 
    0x1113: JUMPI v1110(0x1118), v110f

    Begin block 0x1114
    prev=[0x1107], succ=[]
    =================================
    0x1114: v1114(0x0) = CONST 
    0x1117: REVERT v1114(0x0), v1114(0x0)

    Begin block 0x1118
    prev=[0x1107], succ=[0x1134, 0x1138]
    =================================
    0x1119: v1119(0x0) = CONST 
    0x111b: v111b = SLOAD v1119(0x0)
    0x111c: v111c = CALLER 
    0x111d: v111d(0x1) = CONST 
    0x111f: v111f(0xa0) = CONST 
    0x1121: v1121(0x2) = CONST 
    0x1123: v1123(0x10000000000000000000000000000000000000000) = EXP v1121(0x2), v111f(0xa0)
    0x1124: v1124(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1123(0x10000000000000000000000000000000000000000), v111d(0x1)
    0x1127: v1127 = AND v1124(0xffffffffffffffffffffffffffffffffffffffff), v111c
    0x1128: v1128(0x100) = CONST 
    0x112d: v112d = DIV v111b, v1128(0x100)
    0x112e: v112e = AND v112d, v1124(0xffffffffffffffffffffffffffffffffffffffff)
    0x112f: v112f = EQ v112e, v1127
    0x1130: v1130(0x1138) = CONST 
    0x1133: JUMPI v1130(0x1138), v112f

    Begin block 0x1134
    prev=[0x1118], succ=[]
    =================================
    0x1134: v1134(0x0) = CONST 
    0x1137: REVERT v1134(0x0), v1134(0x0)

    Begin block 0x1138
    prev=[0x1118], succ=[0x1157, 0x115b]
    =================================
    0x1139: v1139(0x1) = CONST 
    0x113b: v113b(0xa0) = CONST 
    0x113d: v113d(0x2) = CONST 
    0x113f: v113f(0x10000000000000000000000000000000000000000) = EXP v113d(0x2), v113b(0xa0)
    0x1140: v1140(0xffffffffffffffffffffffffffffffffffffffff) = SUB v113f(0x10000000000000000000000000000000000000000), v1139(0x1)
    0x1142: v1142 = AND v1107arg0, v1140(0xffffffffffffffffffffffffffffffffffffffff)
    0x1143: v1143(0x0) = CONST 
    0x1147: MSTORE v1143(0x0), v1142
    0x1148: v1148(0x2) = CONST 
    0x114a: v114a(0x20) = CONST 
    0x114c: MSTORE v114a(0x20), v1148(0x2)
    0x114d: v114d(0x40) = CONST 
    0x1150: v1150 = SHA3 v1143(0x0), v114d(0x40)
    0x1151: v1151 = SLOAD v1150
    0x1152: v1152 = ISZERO v1151
    0x1153: v1153(0x115b) = CONST 
    0x1156: JUMPI v1153(0x115b), v1152

    Begin block 0x1157
    prev=[0x1138], succ=[]
    =================================
    0x1157: v1157(0x0) = CONST 
    0x115a: REVERT v1157(0x0), v1157(0x0)

    Begin block 0x115b
    prev=[0x1138], succ=[0x1164]
    =================================
    0x115c: v115c(0x1164) = CONST 
    0x1160: v1160(0x132d) = CONST 
    0x1163: CALLPRIVATE v1160(0x132d), v1107arg0, v115c(0x1164)

    Begin block 0x1164
    prev=[0x115b], succ=[]
    =================================
    0x1166: RETURNPRIVATE v1107arg1

}

function 0x1167(v1167arg0) private {
    Begin block 0x1167
    prev=[], succ=[0x117b, 0x117f]
    =================================
    0x1168: v1168(0x0) = CONST 
    0x116b: v116b = SLOAD v1168(0x0)
    0x1172: v1172(0xff) = CONST 
    0x1174: v1174 = AND v1172(0xff), v116b
    0x1175: v1175 = ISZERO v1174
    0x1176: v1176 = ISZERO v1175
    0x1177: v1177(0x117f) = CONST 
    0x117a: JUMPI v1177(0x117f), v1176

    Begin block 0x117b
    prev=[0x1167], succ=[]
    =================================
    0x117b: v117b(0x0) = CONST 
    0x117e: REVERT v117b(0x0), v117b(0x0)

    Begin block 0x117f
    prev=[0x1167], succ=[0x1187]
    =================================
    0x1180: v1180(0x1187) = CONST 
    0x1183: v1183(0x601) = CONST 
    0x1186: v1186_0 = CALLPRIVATE v1183(0x601), v1180(0x1187)

    Begin block 0x1187
    prev=[0x117f], succ=[0x1197, 0x119c]
    =================================
    0x118d: v118d(0x6) = CONST 
    0x118f: v118f = SLOAD v118d(0x6)
    0x1191: v1191 = GT v1186_0, v118f
    0x1192: v1192 = ISZERO v1191
    0x1193: v1193(0x119c) = CONST 
    0x1196: JUMPI v1193(0x119c), v1192

    Begin block 0x1197
    prev=[0x1187], succ=[0x119c]
    =================================
    0x1197: v1197(0x6) = CONST 
    0x1199: v1199 = SLOAD v1197(0x6)
    0x4f3c: v4f3c(0x119c) = CONST 
    0x4f5c: JUMP v4f3c(0x119c)

    Begin block 0x119c
    prev=[0x1187, 0x1197], succ=[0x11a5]
    =================================
    0x119c_0x2: v119c_2 = PHI v1199, v1186_0
    0x119d: v119d(0x11a5) = CONST 
    0x11a1: v11a1(0xa61) = CONST 
    0x11a4: v11a4_0 = CALLPRIVATE v11a1(0xa61), v119c_2, v119d(0x11a5)

    Begin block 0x11a5
    prev=[0x119c], succ=[0x11b0]
    =================================
    0x11a8: v11a8(0x11b0) = CONST 
    0x11ac: v11ac(0xaae) = CONST 
    0x11af: v11af_0 = CALLPRIVATE v11ac(0xaae), v11a4_0, v11a8(0x11b0)

    Begin block 0x11b0
    prev=[0x11a5], succ=[0x11bc]
    =================================
    0x11b0_0x3: v11b0_3 = PHI v1199, v1186_0
    0x11b3: v11b3(0x11bc) = CONST 
    0x11b8: v11b8(0x131b) = CONST 
    0x11bb: v11bb_0 = CALLPRIVATE v11b8(0x131b), v11b0_3, v1186_0, v11b3(0x11bc)

    Begin block 0x11bc
    prev=[0x11b0], succ=[0x11f0]
    =================================
    0x11bc_0x3: v11bc_3 = PHI v1199, v1186_0
    0x11bd: v11bd(0x1) = CONST 
    0x11bf: v11bf(0xa0) = CONST 
    0x11c1: v11c1(0x2) = CONST 
    0x11c3: v11c3(0x10000000000000000000000000000000000000000) = EXP v11c1(0x2), v11bf(0xa0)
    0x11c4: v11c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c3(0x10000000000000000000000000000000000000000), v11bd(0x1)
    0x11c5: v11c5 = CALLER 
    0x11c6: v11c6 = AND v11c5, v11c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x11c7: v11c7(0x0) = CONST 
    0x11cb: MSTORE v11c7(0x0), v11c6
    0x11cc: v11cc(0x3) = CONST 
    0x11ce: v11ce(0x20) = CONST 
    0x11d2: MSTORE v11ce(0x20), v11cc(0x3)
    0x11d3: v11d3(0x40) = CONST 
    0x11d7: v11d7 = SHA3 v11c7(0x0), v11d3(0x40)
    0x11db: SSTORE v11d7, v11bb_0
    0x11dc: v11dc(0x4) = CONST 
    0x11df: MSTORE v11ce(0x20), v11dc(0x4)
    0x11e0: v11e0 = SHA3 v11c7(0x0), v11d3(0x40)
    0x11e1: v11e1 = TIMESTAMP 
    0x11e3: SSTORE v11e0, v11e1
    0x11e4: v11e4(0x6) = CONST 
    0x11e6: v11e6 = SLOAD v11e4(0x6)
    0x11e7: v11e7(0x11f0) = CONST 
    0x11ec: v11ec(0x12bf) = CONST 
    0x11ef: v11ef_0 = CALLPRIVATE v11ec(0x12bf), v11bc_3, v11e6, v11e7(0x11f0)

    Begin block 0x11f0
    prev=[0x11bc], succ=[0x1222, 0x1226]
    =================================
    0x11f1: v11f1(0x6) = CONST 
    0x11f3: SSTORE v11f1(0x6), v11ef_0
    0x11f4: v11f4(0x1) = CONST 
    0x11f6: v11f6 = SLOAD v11f4(0x1)
    0x11f7: v11f7(0x1) = CONST 
    0x11f9: v11f9(0xa0) = CONST 
    0x11fb: v11fb(0x2) = CONST 
    0x11fd: v11fd(0x10000000000000000000000000000000000000000) = EXP v11fb(0x2), v11f9(0xa0)
    0x11fe: v11fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11fd(0x10000000000000000000000000000000000000000), v11f7(0x1)
    0x11ff: v11ff = AND v11fe(0xffffffffffffffffffffffffffffffffffffffff), v11f6
    0x1201: v1201 = ISZERO v11af_0
    0x1202: v1202(0x8fc) = CONST 
    0x1205: v1205 = MUL v1202(0x8fc), v1201
    0x1207: v1207(0x40) = CONST 
    0x1209: v1209 = MLOAD v1207(0x40)
    0x120a: v120a(0x0) = CONST 
    0x120c: v120c(0x40) = CONST 
    0x120e: v120e = MLOAD v120c(0x40)
    0x1211: v1211 = SUB v1209, v120e
    0x1216: v1216 = CALL v1205, v11ff, v11af_0, v120e, v1211, v120e, v120a(0x0)
    0x121c: v121c = ISZERO v1216
    0x121d: v121d = ISZERO v121c
    0x121e: v121e(0x1226) = CONST 
    0x1221: JUMPI v121e(0x1226), v121d

    Begin block 0x1222
    prev=[0x11f0], succ=[]
    =================================
    0x1222: v1222(0x0) = CONST 
    0x1225: REVERT v1222(0x0), v1222(0x0)

    Begin block 0x1226
    prev=[0x11f0], succ=[0x123d]
    =================================
    0x1227: v1227 = CALLER 
    0x1228: v1228(0x1) = CONST 
    0x122a: v122a(0xa0) = CONST 
    0x122c: v122c(0x2) = CONST 
    0x122e: v122e(0x10000000000000000000000000000000000000000) = EXP v122c(0x2), v122a(0xa0)
    0x122f: v122f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v122e(0x10000000000000000000000000000000000000000), v1228(0x1)
    0x1230: v1230 = AND v122f(0xffffffffffffffffffffffffffffffffffffffff), v1227
    0x1231: v1231(0x8fc) = CONST 
    0x1234: v1234(0x123d) = CONST 
    0x1239: v1239(0x131b) = CONST 
    0x123c: v123c_0 = CALLPRIVATE v1239(0x131b), v11af_0, v11a4_0, v1234(0x123d)

    Begin block 0x123d
    prev=[0x1226], succ=[0x125e, 0x1262]
    =================================
    0x1240: v1240 = ISZERO v123c_0
    0x1241: v1241 = MUL v1240, v1231(0x8fc)
    0x1243: v1243(0x40) = CONST 
    0x1245: v1245 = MLOAD v1243(0x40)
    0x1246: v1246(0x0) = CONST 
    0x1248: v1248(0x40) = CONST 
    0x124a: v124a = MLOAD v1248(0x40)
    0x124d: v124d = SUB v1245, v124a
    0x1252: v1252 = CALL v1241, v1230, v123c_0, v124a, v124d, v124a, v1246(0x0)
    0x1258: v1258 = ISZERO v1252
    0x1259: v1259 = ISZERO v1258
    0x125a: v125a(0x1262) = CONST 
    0x125d: JUMPI v125a(0x1262), v1259

    Begin block 0x125e
    prev=[0x123d], succ=[]
    =================================
    0x125e: v125e(0x0) = CONST 
    0x1261: REVERT v125e(0x0), v125e(0x0)

    Begin block 0x1262
    prev=[0x123d], succ=[]
    =================================
    0x1267: RETURNPRIVATE v1167arg0

}

function 0x1268(v1268arg0) private {
    Begin block 0x1268
    prev=[], succ=[0x1275, 0x1279]
    =================================
    0x1269: v1269(0x0) = CONST 
    0x126b: v126b = SLOAD v1269(0x0)
    0x126c: v126c(0xff) = CONST 
    0x126e: v126e = AND v126c(0xff), v126b
    0x126f: v126f = ISZERO v126e
    0x1270: v1270 = ISZERO v126f
    0x1271: v1271(0x1279) = CONST 
    0x1274: JUMPI v1271(0x1279), v1270

    Begin block 0x1275
    prev=[0x1268], succ=[]
    =================================
    0x1275: v1275(0x0) = CONST 
    0x1278: REVERT v1275(0x0), v1275(0x0)

    Begin block 0x1279
    prev=[0x1268], succ=[0x1298, 0x129c]
    =================================
    0x127a: v127a(0x1) = CONST 
    0x127c: v127c(0xa0) = CONST 
    0x127e: v127e(0x2) = CONST 
    0x1280: v1280(0x10000000000000000000000000000000000000000) = EXP v127e(0x2), v127c(0xa0)
    0x1281: v1281(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1280(0x10000000000000000000000000000000000000000), v127a(0x1)
    0x1282: v1282 = CALLER 
    0x1283: v1283 = AND v1282, v1281(0xffffffffffffffffffffffffffffffffffffffff)
    0x1284: v1284(0x0) = CONST 
    0x1288: MSTORE v1284(0x0), v1283
    0x1289: v1289(0x2) = CONST 
    0x128b: v128b(0x20) = CONST 
    0x128d: MSTORE v128b(0x20), v1289(0x2)
    0x128e: v128e(0x40) = CONST 
    0x1291: v1291 = SHA3 v1284(0x0), v128e(0x40)
    0x1292: v1292 = SLOAD v1291
    0x1293: v1293 = ISZERO v1292
    0x1294: v1294(0x129c) = CONST 
    0x1297: JUMPI v1294(0x129c), v1293

    Begin block 0x1298
    prev=[0x1279], succ=[]
    =================================
    0x1298: v1298(0x0) = CONST 
    0x129b: REVERT v1298(0x0), v1298(0x0)

    Begin block 0x129c
    prev=[0x1279], succ=[0x12a5]
    =================================
    0x129d: v129d(0x12a5) = CONST 
    0x12a0: v12a0 = CALLER 
    0x12a1: v12a1(0x132d) = CONST 
    0x12a4: CALLPRIVATE v12a1(0x132d), v12a0, v129d(0x12a5)

    Begin block 0x12a5
    prev=[0x129c], succ=[]
    =================================
    0x12a6: RETURNPRIVATE v1268arg0

}

function 0x12bf(v12bfarg0, v12bfarg1, v12bfarg2) private {
    Begin block 0x12bf
    prev=[], succ=[0xbc700x12bf, 0x12cd0x12bf]
    =================================
    0x12c0: v12c0(0x0) = CONST 
    0x12c4: v12c4 = ADD v12bfarg0, v12bfarg1
    0x12c7: v12c7 = LT v12c4, v12bfarg1
    0x12c8: v12c8 = ISZERO v12c7
    0x12c9: v12c9(0xbc70) = CONST 
    0x12cc: JUMPI v12c9(0xbc70), v12c8

    Begin block 0xbc700x12bf
    prev=[0x12bf], succ=[0x14a620x12bf]
    =================================
    0x102de0x12bf: v12bf102de(0x14a62) = CONST 
    0x102fe0x12bf: JUMP v12bf102de(0x14a62)

    Begin block 0x14a620x12bf
    prev=[0xbc700x12bf], succ=[]
    =================================
    0x14a680x12bf: RETURNPRIVATE v12bfarg2, v12c4

    Begin block 0x12cd0x12bf
    prev=[0x12bf], succ=[]
    =================================
    0x12cd0x12bf: THROW 

}

function 0x12d9(v12d9arg0, v12d9arg1, v12d9arg2) private {
    Begin block 0x12d9
    prev=[], succ=[0x12e6, 0x12e7]
    =================================
    0x12da: v12da(0x0) = CONST 
    0x12e0: v12e0 = ISZERO v12d9arg0
    0x12e1: v12e1 = ISZERO v12e0
    0x12e2: v12e2(0x12e7) = CONST 
    0x12e5: JUMPI v12e2(0x12e7), v12e1

    Begin block 0x12e6
    prev=[0x12d9], succ=[]
    =================================
    0x12e6: THROW 

    Begin block 0x12e7
    prev=[0x12d9], succ=[]
    =================================
    0x12e8: v12e8 = DIV v12d9arg1, v12d9arg0
    0x12ef: RETURNPRIVATE v12d9arg2, v12e8

}

function 0x12f0(v12f0arg0, v12f0arg1, v12f0arg2) private {
    Begin block 0x12f0
    prev=[], succ=[0x13030x12f0, 0x12fb0x12f0]
    =================================
    0x12f1: v12f1(0x0) = CONST 
    0x12f5: v12f5 = ISZERO v12f0arg1
    0x12f6: v12f6 = ISZERO v12f5
    0x12f7: v12f7(0x1303) = CONST 
    0x12fa: JUMPI v12f7(0x1303), v12f6

    Begin block 0x13030x12f0
    prev=[0x12f0], succ=[0x13120x12f0, 0x13130x12f0]
    =================================
    0x13070x12f0: v12f01307 = MUL v12f0arg0, v12f0arg1
    0x130c0x12f0: v12f0130c = ISZERO v12f0arg1
    0x130d0x12f0: v12f0130d = ISZERO v12f0130c
    0x130e0x12f0: v12f0130e(0x1313) = CONST 
    0x13110x12f0: JUMPI v12f0130e(0x1313), v12f0130d

    Begin block 0x13120x12f0
    prev=[0x13030x12f0], succ=[]
    =================================
    0x13120x12f0: THROW 

    Begin block 0x13130x12f0
    prev=[0x13030x12f0], succ=[0x131a0x12f0, 0x103440x12f0]
    =================================
    0x13140x12f0: v12f01314 = DIV v12f01307, v12f0arg1
    0x13150x12f0: v12f01315 = EQ v12f01314, v12f0arg0
    0x13160x12f0: v12f01316(0x10344) = CONST 
    0x13190x12f0: JUMPI v12f01316(0x10344), v12f01315

    Begin block 0x131a0x12f0
    prev=[0x13130x12f0], succ=[]
    =================================
    0x131a0x12f0: THROW 

    Begin block 0x103440x12f0
    prev=[0x13130x12f0], succ=[0x14a3c0x12f0]
    =================================
    0x149b20x12f0: v12f0149b2(0x14a3c) = CONST 
    0x149d20x12f0: JUMP v12f0149b2(0x14a3c)

    Begin block 0x14a3c0x12f0
    prev=[0x103440x12f0], succ=[]
    =================================
    0x14a420x12f0: RETURNPRIVATE v12f0arg2, v12f01307

    Begin block 0x12fb0x12f0
    prev=[0x12f0], succ=[0x1031e0x12f0]
    =================================
    0x12fb0x12f0: v12f012fb(0x0) = CONST 
    0x12ff0x12f0: v12f012ff(0x1031e) = CONST 
    0x13020x12f0: JUMP v12f012ff(0x1031e)

    Begin block 0x1031e0x12f0
    prev=[0x12fb0x12f0], succ=[]
    =================================
    0x103240x12f0: RETURNPRIVATE v12f0arg2, v12f012fb(0x0)

}

function 0x131b(v131barg0, v131barg1, v131barg2) private {
    Begin block 0x131b
    prev=[], succ=[0x1326, 0x1327]
    =================================
    0x131c: v131c(0x0) = CONST 
    0x1320: v1320 = GT v131barg0, v131barg1
    0x1321: v1321 = ISZERO v1320
    0x1322: v1322(0x1327) = CONST 
    0x1325: JUMPI v1322(0x1327), v1321

    Begin block 0x1326
    prev=[0x131b], succ=[]
    =================================
    0x1326: THROW 

    Begin block 0x1327
    prev=[0x131b], succ=[]
    =================================
    0x132a: v132a = SUB v131barg1, v131barg0
    0x132c: RETURNPRIVATE v131barg2, v132a

}

function 0x132d(v132darg0, v132darg1) private {
    Begin block 0x132d
    prev=[], succ=[]
    =================================
    0x132e: v132e(0x1) = CONST 
    0x1330: v1330(0xa0) = CONST 
    0x1332: v1332(0x2) = CONST 
    0x1334: v1334(0x10000000000000000000000000000000000000000) = EXP v1332(0x2), v1330(0xa0)
    0x1335: v1335(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1334(0x10000000000000000000000000000000000000000), v132e(0x1)
    0x1336: v1336 = AND v1335(0xffffffffffffffffffffffffffffffffffffffff), v132darg0
    0x1337: v1337(0x0) = CONST 
    0x133b: MSTORE v1337(0x0), v1336
    0x133c: v133c(0x4) = CONST 
    0x133e: v133e(0x20) = CONST 
    0x1342: MSTORE v133e(0x20), v133c(0x4)
    0x1343: v1343(0x40) = CONST 
    0x1347: v1347 = SHA3 v1337(0x0), v1343(0x40)
    0x1348: v1348 = TIMESTAMP 
    0x134a: SSTORE v1347, v1348
    0x134b: v134b(0x2) = CONST 
    0x134e: MSTORE v133e(0x20), v134b(0x2)
    0x1351: v1351 = SHA3 v1337(0x0), v1343(0x40)
    0x1352: v1352(0x12c) = CONST 
    0x1356: SSTORE v1351, v1352(0x12c)
    0x1357: v1357(0xa) = CONST 
    0x135a: MSTORE v133e(0x20), v1357(0xa)
    0x135d: v135d = SHA3 v1337(0x0), v1343(0x40)
    0x135e: v135e(0x1) = CONST 
    0x1363: SSTORE v135d, v135e(0x1)
    0x1364: v1364(0x7) = CONST 
    0x1367: MSTORE v133e(0x20), v1364(0x7)
    0x136a: v136a = SHA3 v1337(0x0), v1343(0x40)
    0x136b: SSTORE v136a, v135e(0x1)
    0x136c: v136c(0x8) = CONST 
    0x1370: MSTORE v133e(0x20), v136c(0x8)
    0x1372: v1372 = SHA3 v1337(0x0), v1343(0x40)
    0x1373: v1373(0x3e8) = CONST 
    0x1377: SSTORE v1372, v1373(0x3e8)
    0x1378: RETURNPRIVATE v132darg1

}

function fallback()() public {
    Begin block 0x1ea
    prev=[], succ=[]
    =================================
    0x1eb: v1eb(0x0) = CONST 
    0x1ee: REVERT v1eb(0x0), v1eb(0x0)

}

function getMyGrapes()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f6, 0x1fa]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f1: v1f1 = ISZERO v1f0
    0x1f2: v1f2(0x1fa) = CONST 
    0x1f5: JUMPI v1f2(0x1fa), v1f1

    Begin block 0x1f6
    prev=[0x1ef], succ=[]
    =================================
    0x1f6: v1f6(0x0) = CONST 
    0x1f9: REVERT v1f6(0x0), v1f6(0x0)

    Begin block 0x1fa
    prev=[0x1ef], succ=[0xb2d8]
    =================================
    0x1fb: v1fb(0xb2d8) = CONST 
    0x1fe: v1fe(0x601) = CONST 
    0x201: v201_0 = CALLPRIVATE v1fe(0x601), v1fb(0xb2d8)

    Begin block 0xb2d8
    prev=[0x1fa], succ=[]
    =================================
    0xb2d9: vb2d9(0x40) = CONST 
    0xb2db: vb2db = MLOAD vb2d9(0x40)
    0xb2de: MSTORE vb2db, v201_0
    0xb2df: vb2df(0x20) = CONST 
    0xb2e1: vb2e1 = ADD vb2df(0x20), vb2db
    0xb2e2: vb2e2(0x40) = CONST 
    0xb2e4: vb2e4 = MLOAD vb2e2(0x40)
    0xb2e7: vb2e7 = SUB vb2e1, vb2e4
    0xb2e9: RETURN vb2e4, vb2e7

}

function ceoAddress()() public {
    Begin block 0x214
    prev=[], succ=[0x21b, 0x21f]
    =================================
    0x215: v215 = CALLVALUE 
    0x216: v216 = ISZERO v215
    0x217: v217(0x21f) = CONST 
    0x21a: JUMPI v217(0x21f), v216

    Begin block 0x21b
    prev=[0x214], succ=[]
    =================================
    0x21b: v21b(0x0) = CONST 
    0x21e: REVERT v21b(0x0), v21b(0x0)

    Begin block 0x21f
    prev=[0x214], succ=[0x63f]
    =================================
    0x220: v220(0xb309) = CONST 
    0x223: v223(0x63f) = CONST 
    0x226: JUMP v223(0x63f)

    Begin block 0x63f
    prev=[0x21f], succ=[0xb309]
    =================================
    0x640: v640(0x0) = CONST 
    0x642: v642 = SLOAD v640(0x0)
    0x643: v643(0x100) = CONST 
    0x647: v647 = DIV v642, v643(0x100)
    0x648: v648(0x1) = CONST 
    0x64a: v64a(0xa0) = CONST 
    0x64c: v64c(0x2) = CONST 
    0x64e: v64e(0x10000000000000000000000000000000000000000) = EXP v64c(0x2), v64a(0xa0)
    0x64f: v64f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64e(0x10000000000000000000000000000000000000000), v648(0x1)
    0x650: v650 = AND v64f(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x652: JUMP v220(0xb309)

    Begin block 0xb309
    prev=[0x63f], succ=[]
    =================================
    0xb30a: vb30a(0x40) = CONST 
    0xb30c: vb30c = MLOAD vb30a(0x40)
    0xb30d: vb30d(0x1) = CONST 
    0xb30f: vb30f(0xa0) = CONST 
    0xb311: vb311(0x2) = CONST 
    0xb313: vb313(0x10000000000000000000000000000000000000000) = EXP vb311(0x2), vb30f(0xa0)
    0xb314: vb314(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb313(0x10000000000000000000000000000000000000000), vb30d(0x1)
    0xb317: vb317 = AND v650, vb314(0xffffffffffffffffffffffffffffffffffffffff)
    0xb319: MSTORE vb30c, vb317
    0xb31a: vb31a(0x20) = CONST 
    0xb31c: vb31c = ADD vb31a(0x20), vb30c
    0xb31d: vb31d(0x40) = CONST 
    0xb31f: vb31f = MLOAD vb31d(0x40)
    0xb322: vb322 = SUB vb31c, vb31f
    0xb324: RETURN vb31f, vb322

}

function purchasedGrapes(address)() public {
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
    prev=[0x243], succ=[0x653]
    =================================
    0x24f: v24f(0xb344) = CONST 
    0x252: v252(0x1) = CONST 
    0x254: v254(0xa0) = CONST 
    0x256: v256(0x2) = CONST 
    0x258: v258(0x10000000000000000000000000000000000000000) = EXP v256(0x2), v254(0xa0)
    0x259: v259(0xffffffffffffffffffffffffffffffffffffffff) = SUB v258(0x10000000000000000000000000000000000000000), v252(0x1)
    0x25a: v25a(0x4) = CONST 
    0x25c: v25c = CALLDATALOAD v25a(0x4)
    0x25d: v25d = AND v25c, v259(0xffffffffffffffffffffffffffffffffffffffff)
    0x25e: v25e(0x653) = CONST 
    0x261: JUMP v25e(0x653)

    Begin block 0x653
    prev=[0x24e], succ=[0xb344]
    =================================
    0x654: v654(0x3) = CONST 
    0x656: v656(0x20) = CONST 
    0x658: MSTORE v656(0x20), v654(0x3)
    0x659: v659(0x0) = CONST 
    0x65d: MSTORE v659(0x0), v25d
    0x65e: v65e(0x40) = CONST 
    0x661: v661 = SHA3 v659(0x0), v65e(0x40)
    0x662: v662 = SLOAD v661
    0x664: JUMP v24f(0xb344)

    Begin block 0xb344
    prev=[0x653], succ=[]
    =================================
    0xb345: vb345(0x40) = CONST 
    0xb347: vb347 = MLOAD vb345(0x40)
    0xb34a: MSTORE vb347, v662
    0xb34b: vb34b(0x20) = CONST 
    0xb34d: vb34d = ADD vb34b(0x20), vb347
    0xb34e: vb34e(0x40) = CONST 
    0xb350: vb350 = MLOAD vb34e(0x40)
    0xb353: vb353 = SUB vb34d, vb350
    0xb355: RETURN vb350, vb353

}

function calculateGrapeBuy(uint256,uint256)() public {
    Begin block 0x262
    prev=[], succ=[0x269, 0x26d]
    =================================
    0x263: v263 = CALLVALUE 
    0x264: v264 = ISZERO v263
    0x265: v265(0x26d) = CONST 
    0x268: JUMPI v265(0x26d), v264

    Begin block 0x269
    prev=[0x262], succ=[]
    =================================
    0x269: v269(0x0) = CONST 
    0x26c: REVERT v269(0x0), v269(0x0)

    Begin block 0x26d
    prev=[0x262], succ=[0xb375]
    =================================
    0x26e: v26e(0xb375) = CONST 
    0x271: v271(0x4) = CONST 
    0x273: v273 = CALLDATALOAD v271(0x4)
    0x274: v274(0x24) = CONST 
    0x276: v276 = CALLDATALOAD v274(0x24)
    0x277: v277(0x665) = CONST 
    0x27a: v27a_0 = CALLPRIVATE v277(0x665), v276, v273, v26e(0xb375)

    Begin block 0xb375
    prev=[0x26d], succ=[]
    =================================
    0xb376: vb376(0x40) = CONST 
    0xb378: vb378 = MLOAD vb376(0x40)
    0xb37b: MSTORE vb378, v27a_0
    0xb37c: vb37c(0x20) = CONST 
    0xb37e: vb37e = ADD vb37c(0x20), vb378
    0xb37f: vb37f(0x40) = CONST 
    0xb381: vb381 = MLOAD vb37f(0x40)
    0xb384: vb384 = SUB vb37e, vb381
    0xb386: RETURN vb381, vb384

}

function harvest(address)() public {
    Begin block 0x27b
    prev=[], succ=[0x282, 0x286]
    =================================
    0x27c: v27c = CALLVALUE 
    0x27d: v27d = ISZERO v27c
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x27b], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x27b], succ=[0x67b]
    =================================
    0x287: v287(0xb3a6) = CONST 
    0x28a: v28a(0x1) = CONST 
    0x28c: v28c(0xa0) = CONST 
    0x28e: v28e(0x2) = CONST 
    0x290: v290(0x10000000000000000000000000000000000000000) = EXP v28e(0x2), v28c(0xa0)
    0x291: v291(0xffffffffffffffffffffffffffffffffffffffff) = SUB v290(0x10000000000000000000000000000000000000000), v28a(0x1)
    0x292: v292(0x4) = CONST 
    0x294: v294 = CALLDATALOAD v292(0x4)
    0x295: v295 = AND v294, v291(0xffffffffffffffffffffffffffffffffffffffff)
    0x296: v296(0x67b) = CONST 
    0x299: JUMP v296(0x67b)

    Begin block 0x67b
    prev=[0x286], succ=[0x68b, 0x68f]
    =================================
    0x67c: v67c(0x0) = CONST 
    0x67f: v67f = SLOAD v67c(0x0)
    0x682: v682(0xff) = CONST 
    0x684: v684 = AND v682(0xff), v67f
    0x685: v685 = ISZERO v684
    0x686: v686 = ISZERO v685
    0x687: v687(0x68f) = CONST 
    0x68a: JUMPI v687(0x68f), v686

    Begin block 0x68b
    prev=[0x67b], succ=[]
    =================================
    0x68b: v68b(0x0) = CONST 
    0x68e: REVERT v68b(0x0), v68b(0x0)

    Begin block 0x68f
    prev=[0x67b], succ=[0x6b2, 0x6d2]
    =================================
    0x690: v690(0x1) = CONST 
    0x692: v692(0xa0) = CONST 
    0x694: v694(0x2) = CONST 
    0x696: v696(0x10000000000000000000000000000000000000000) = EXP v694(0x2), v692(0xa0)
    0x697: v697(0xffffffffffffffffffffffffffffffffffffffff) = SUB v696(0x10000000000000000000000000000000000000000), v690(0x1)
    0x698: v698 = CALLER 
    0x69a: v69a = AND v697(0xffffffffffffffffffffffffffffffffffffffff), v698
    0x69b: v69b(0x0) = CONST 
    0x69f: MSTORE v69b(0x0), v69a
    0x6a0: v6a0(0x5) = CONST 
    0x6a2: v6a2(0x20) = CONST 
    0x6a4: MSTORE v6a2(0x20), v6a0(0x5)
    0x6a5: v6a5(0x40) = CONST 
    0x6a8: v6a8 = SHA3 v69b(0x0), v6a5(0x40)
    0x6a9: v6a9 = SLOAD v6a8
    0x6aa: v6aa = AND v6a9, v697(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ab: v6ab = ISZERO v6aa
    0x6ad: v6ad = ISZERO v6ab
    0x6ae: v6ae(0x6d2) = CONST 
    0x6b1: JUMPI v6ae(0x6d2), v6ad

    Begin block 0x6b2
    prev=[0x68f], succ=[0x6d2]
    =================================
    0x6b3: v6b3(0x1) = CONST 
    0x6b5: v6b5(0xa0) = CONST 
    0x6b7: v6b7(0x2) = CONST 
    0x6b9: v6b9(0x10000000000000000000000000000000000000000) = EXP v6b7(0x2), v6b5(0xa0)
    0x6ba: v6ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b9(0x10000000000000000000000000000000000000000), v6b3(0x1)
    0x6bb: v6bb = CALLER 
    0x6bd: v6bd = AND v6ba(0xffffffffffffffffffffffffffffffffffffffff), v6bb
    0x6be: v6be(0x0) = CONST 
    0x6c2: MSTORE v6be(0x0), v6bd
    0x6c3: v6c3(0x5) = CONST 
    0x6c5: v6c5(0x20) = CONST 
    0x6c7: MSTORE v6c5(0x20), v6c3(0x5)
    0x6c8: v6c8(0x40) = CONST 
    0x6cb: v6cb = SHA3 v6be(0x0), v6c8(0x40)
    0x6cc: v6cc = SLOAD v6cb
    0x6cf: v6cf = AND v6ba(0xffffffffffffffffffffffffffffffffffffffff), v6cc
    0x6d0: v6d0 = EQ v6cf, v6bd
    0x6d1: v6d1 = ISZERO v6d0
    0x273c: v273c(0x6d2) = CONST 
    0x275c: JUMP v273c(0x6d2)

    Begin block 0x6d2
    prev=[0x68f, 0x6b2], succ=[0x6d8, 0x714]
    =================================
    0x6d2_0x0: v6d2_0 = PHI v6ab, v6d1
    0x6d3: v6d3 = ISZERO v6d2_0
    0x6d4: v6d4(0x714) = CONST 
    0x6d7: JUMPI v6d4(0x714), v6d3

    Begin block 0x6d8
    prev=[0x6d2], succ=[0x714]
    =================================
    0x6d8: v6d8 = CALLER 
    0x6d9: v6d9(0x1) = CONST 
    0x6db: v6db(0xa0) = CONST 
    0x6dd: v6dd(0x2) = CONST 
    0x6df: v6df(0x10000000000000000000000000000000000000000) = EXP v6dd(0x2), v6db(0xa0)
    0x6e0: v6e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6df(0x10000000000000000000000000000000000000000), v6d9(0x1)
    0x6e3: v6e3 = AND v6e0(0xffffffffffffffffffffffffffffffffffffffff), v6d8
    0x6e4: v6e4(0x0) = CONST 
    0x6e8: MSTORE v6e4(0x0), v6e3
    0x6e9: v6e9(0x5) = CONST 
    0x6eb: v6eb(0x20) = CONST 
    0x6ed: MSTORE v6eb(0x20), v6e9(0x5)
    0x6ee: v6ee(0x40) = CONST 
    0x6f1: v6f1 = SHA3 v6e4(0x0), v6ee(0x40)
    0x6f3: v6f3 = SLOAD v6f1
    0x6f4: v6f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x709: v709(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v6f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x70a: v70a = AND v709(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v6f3
    0x70d: v70d = AND v295, v6e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x711: v711 = OR v70d, v70a
    0x713: SSTORE v6f1, v711
    0x313c: v313c(0x714) = CONST 
    0x315c: JUMP v313c(0x714)

    Begin block 0x714
    prev=[0x6d2, 0x6d8], succ=[0x71c]
    =================================
    0x715: v715(0x71c) = CONST 
    0x718: v718(0x601) = CONST 
    0x71b: v71b_0 = CALLPRIVATE v718(0x601), v715(0x71c)

    Begin block 0x71c
    prev=[0x714], succ=[0x72b]
    =================================
    0x71f: v71f(0x72b) = CONST 
    0x723: v723(0x15180) = CONST 
    0x727: v727(0x12d9) = CONST 
    0x72a: v72a_0 = CALLPRIVATE v727(0x12d9), v723(0x15180), v71b_0, v71f(0x72b)

    Begin block 0x72b
    prev=[0x71c], succ=[0x751]
    =================================
    0x72c: v72c(0x1) = CONST 
    0x72e: v72e(0xa0) = CONST 
    0x730: v730(0x2) = CONST 
    0x732: v732(0x10000000000000000000000000000000000000000) = EXP v730(0x2), v72e(0xa0)
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = SUB v732(0x10000000000000000000000000000000000000000), v72c(0x1)
    0x734: v734 = CALLER 
    0x735: v735 = AND v734, v733(0xffffffffffffffffffffffffffffffffffffffff)
    0x736: v736(0x0) = CONST 
    0x73a: MSTORE v736(0x0), v735
    0x73b: v73b(0x2) = CONST 
    0x73d: v73d(0x20) = CONST 
    0x73f: MSTORE v73d(0x20), v73b(0x2)
    0x740: v740(0x40) = CONST 
    0x743: v743 = SHA3 v736(0x0), v740(0x40)
    0x744: v744 = SLOAD v743
    0x748: v748(0x751) = CONST 
    0x74d: v74d(0x12bf) = CONST 
    0x750: v750_0 = CALLPRIVATE v74d(0x12bf), v72a_0, v744, v748(0x751)

    Begin block 0x751
    prev=[0x72b], succ=[0x781, 0x7a6]
    =================================
    0x752: v752(0x1) = CONST 
    0x754: v754(0xa0) = CONST 
    0x756: v756(0x2) = CONST 
    0x758: v758(0x10000000000000000000000000000000000000000) = EXP v756(0x2), v754(0xa0)
    0x759: v759(0xffffffffffffffffffffffffffffffffffffffff) = SUB v758(0x10000000000000000000000000000000000000000), v752(0x1)
    0x75a: v75a = CALLER 
    0x75b: v75b = AND v75a, v759(0xffffffffffffffffffffffffffffffffffffffff)
    0x75c: v75c(0x0) = CONST 
    0x760: MSTORE v75c(0x0), v75b
    0x761: v761(0x2) = CONST 
    0x763: v763(0x20) = CONST 
    0x767: MSTORE v763(0x20), v761(0x2)
    0x768: v768(0x40) = CONST 
    0x76c: v76c = SHA3 v75c(0x0), v768(0x40)
    0x76f: SSTORE v76c, v750_0
    0x770: v770(0x8) = CONST 
    0x773: MSTORE v763(0x20), v770(0x8)
    0x776: v776 = SHA3 v75c(0x0), v768(0x40)
    0x777: v777 = SLOAD v776
    0x779: MSTORE v763(0x20), v761(0x2)
    0x77b: v77b = GT v750_0, v777
    0x77c: v77c = ISZERO v77b
    0x77d: v77d(0x7a6) = CONST 
    0x780: JUMPI v77d(0x7a6), v77c

    Begin block 0x781
    prev=[0x751], succ=[0x7a6]
    =================================
    0x781: v781(0x1) = CONST 
    0x783: v783(0xa0) = CONST 
    0x785: v785(0x2) = CONST 
    0x787: v787(0x10000000000000000000000000000000000000000) = EXP v785(0x2), v783(0xa0)
    0x788: v788(0xffffffffffffffffffffffffffffffffffffffff) = SUB v787(0x10000000000000000000000000000000000000000), v781(0x1)
    0x789: v789 = CALLER 
    0x78a: v78a = AND v789, v788(0xffffffffffffffffffffffffffffffffffffffff)
    0x78b: v78b(0x0) = CONST 
    0x78f: MSTORE v78b(0x0), v78a
    0x790: v790(0x8) = CONST 
    0x792: v792(0x20) = CONST 
    0x796: MSTORE v792(0x20), v790(0x8)
    0x797: v797(0x40) = CONST 
    0x79b: v79b = SHA3 v78b(0x0), v797(0x40)
    0x79c: v79c = SLOAD v79b
    0x79d: v79d(0x2) = CONST 
    0x7a1: MSTORE v792(0x20), v79d(0x2)
    0x7a4: v7a4 = SHA3 v78b(0x0), v797(0x40)
    0x7a5: SSTORE v7a4, v79c
    0x3b3c: v3b3c(0x7a6) = CONST 
    0x3b5c: JUMP v3b3c(0x7a6)

    Begin block 0x7a6
    prev=[0x751, 0x781], succ=[0xba73]
    =================================
    0x7a7: v7a7(0x1) = CONST 
    0x7a9: v7a9(0xa0) = CONST 
    0x7ab: v7ab(0x2) = CONST 
    0x7ad: v7ad(0x10000000000000000000000000000000000000000) = EXP v7ab(0x2), v7a9(0xa0)
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ad(0x10000000000000000000000000000000000000000), v7a7(0x1)
    0x7af: v7af = CALLER 
    0x7b1: v7b1 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7af
    0x7b2: v7b2(0x0) = CONST 
    0x7b6: MSTORE v7b2(0x0), v7b1
    0x7b7: v7b7(0x3) = CONST 
    0x7b9: v7b9(0x20) = CONST 
    0x7bd: MSTORE v7b9(0x20), v7b7(0x3)
    0x7be: v7be(0x40) = CONST 
    0x7c2: v7c2 = SHA3 v7b2(0x0), v7be(0x40)
    0x7c5: SSTORE v7c2, v7b2(0x0)
    0x7c6: v7c6(0x4) = CONST 
    0x7c9: MSTORE v7b9(0x20), v7c6(0x4)
    0x7cc: v7cc = SHA3 v7b2(0x0), v7be(0x40)
    0x7cd: v7cd = TIMESTAMP 
    0x7cf: SSTORE v7cc, v7cd
    0x7d0: v7d0(0x5) = CONST 
    0x7d4: MSTORE v7b9(0x20), v7d0(0x5)
    0x7d7: v7d7 = SHA3 v7b2(0x0), v7be(0x40)
    0x7d8: v7d8 = SLOAD v7d7
    0x7db: v7db = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7d8
    0x7dd: MSTORE v7b2(0x0), v7db
    0x7e0: MSTORE v7b9(0x20), v7b7(0x3)
    0x7e2: v7e2 = SHA3 v7b2(0x0), v7be(0x40)
    0x7e3: v7e3 = SLOAD v7e2
    0x7e4: v7e4(0x7f2) = CONST 
    0x7e8: v7e8(0xba73) = CONST 
    0x7ee: v7ee(0x12d9) = CONST 
    0x7f1: v7f1_0 = CALLPRIVATE v7ee(0x12d9), v7d0(0x5), v71b_0, v7e8(0xba73)

    Begin block 0xba73
    prev=[0x7a6], succ=[0x7f2]
    =================================
    0xba74: vba74(0x12bf) = CONST 
    0xba77: vba77_0 = CALLPRIVATE vba74(0x12bf), v7f1_0, v7e3, v7e4(0x7f2)

    Begin block 0x7f2
    prev=[0xba73], succ=[0xb3a6]
    =================================
    0x7f3: v7f3(0x1) = CONST 
    0x7f5: v7f5(0xa0) = CONST 
    0x7f7: v7f7(0x2) = CONST 
    0x7f9: v7f9(0x10000000000000000000000000000000000000000) = EXP v7f7(0x2), v7f5(0xa0)
    0x7fa: v7fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f9(0x10000000000000000000000000000000000000000), v7f3(0x1)
    0x7fb: v7fb = CALLER 
    0x7fd: v7fd = AND v7fa(0xffffffffffffffffffffffffffffffffffffffff), v7fb
    0x7fe: v7fe(0x0) = CONST 
    0x802: MSTORE v7fe(0x0), v7fd
    0x803: v803(0x5) = CONST 
    0x805: v805(0x20) = CONST 
    0x809: MSTORE v805(0x20), v803(0x5)
    0x80a: v80a(0x40) = CONST 
    0x80e: v80e = SHA3 v7fe(0x0), v80a(0x40)
    0x80f: v80f = SLOAD v80e
    0x812: v812 = AND v7fa(0xffffffffffffffffffffffffffffffffffffffff), v80f
    0x814: MSTORE v7fe(0x0), v812
    0x815: v815(0x3) = CONST 
    0x818: MSTORE v805(0x20), v815(0x3)
    0x819: v819 = SHA3 v7fe(0x0), v80a(0x40)
    0x81a: SSTORE v819, vba77_0
    0x81e: JUMP v287(0xb3a6)

    Begin block 0xb3a6
    prev=[0x7f2], succ=[]
    =================================
    0xb3a7: STOP 

}

function getBalance()() public {
    Begin block 0x29c
    prev=[], succ=[0x2a3, 0x2a7]
    =================================
    0x29d: v29d = CALLVALUE 
    0x29e: v29e = ISZERO v29d
    0x29f: v29f(0x2a7) = CONST 
    0x2a2: JUMPI v29f(0x2a7), v29e

    Begin block 0x2a3
    prev=[0x29c], succ=[]
    =================================
    0x2a3: v2a3(0x0) = CONST 
    0x2a6: REVERT v2a3(0x0), v2a3(0x0)

    Begin block 0x2a7
    prev=[0x29c], succ=[0x81f]
    =================================
    0x2a8: v2a8(0xb3c7) = CONST 
    0x2ab: v2ab(0x81f) = CONST 
    0x2ae: JUMP v2ab(0x81f)

    Begin block 0x81f
    prev=[0x2a7], succ=[0xb3c7]
    =================================
    0x820: v820(0x1) = CONST 
    0x822: v822(0xa0) = CONST 
    0x824: v824(0x2) = CONST 
    0x826: v826(0x10000000000000000000000000000000000000000) = EXP v824(0x2), v822(0xa0)
    0x827: v827(0xffffffffffffffffffffffffffffffffffffffff) = SUB v826(0x10000000000000000000000000000000000000000), v820(0x1)
    0x828: v828 = ADDRESS 
    0x829: v829 = AND v828, v827(0xffffffffffffffffffffffffffffffffffffffff)
    0x82a: v82a = BALANCE v829
    0x82c: JUMP v2a8(0xb3c7)

    Begin block 0xb3c7
    prev=[0x81f], succ=[]
    =================================
    0xb3c8: vb3c8(0x40) = CONST 
    0xb3ca: vb3ca = MLOAD vb3c8(0x40)
    0xb3cd: MSTORE vb3ca, v82a
    0xb3ce: vb3ce(0x20) = CONST 
    0xb3d0: vb3d0 = ADD vb3ce(0x20), vb3ca
    0xb3d1: vb3d1(0x40) = CONST 
    0xb3d3: vb3d3 = MLOAD vb3d1(0x40)
    0xb3d6: vb3d6 = SUB vb3d0, vb3d3
    0xb3d8: RETURN vb3d3, vb3d6

}

function initialized()() public {
    Begin block 0x2af
    prev=[], succ=[0x2b6, 0x2ba]
    =================================
    0x2b0: v2b0 = CALLVALUE 
    0x2b1: v2b1 = ISZERO v2b0
    0x2b2: v2b2(0x2ba) = CONST 
    0x2b5: JUMPI v2b2(0x2ba), v2b1

    Begin block 0x2b6
    prev=[0x2af], succ=[]
    =================================
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: REVERT v2b6(0x0), v2b6(0x0)

    Begin block 0x2ba
    prev=[0x2af], succ=[0x82d]
    =================================
    0x2bb: v2bb(0x2c2) = CONST 
    0x2be: v2be(0x82d) = CONST 
    0x2c1: JUMP v2be(0x82d)

    Begin block 0x82d
    prev=[0x2ba], succ=[0x2c2]
    =================================
    0x82e: v82e(0x0) = CONST 
    0x830: v830 = SLOAD v82e(0x0)
    0x831: v831(0xff) = CONST 
    0x833: v833 = AND v831(0xff), v830
    0x835: JUMP v2bb(0x2c2)

    Begin block 0x2c2
    prev=[0x82d], succ=[]
    =================================
    0x2c3: v2c3(0x40) = CONST 
    0x2c5: v2c5 = MLOAD v2c3(0x40)
    0x2c7: v2c7 = ISZERO v833
    0x2c8: v2c8 = ISZERO v2c7
    0x2ca: MSTORE v2c5, v2c8
    0x2cb: v2cb(0x20) = CONST 
    0x2cd: v2cd = ADD v2cb(0x20), v2c5
    0x2ce: v2ce(0x40) = CONST 
    0x2d0: v2d0 = MLOAD v2ce(0x40)
    0x2d3: v2d3 = SUB v2cd, v2d0
    0x2d5: RETURN v2d0, v2d3

}

function setLandProductionMultiplier(address)() public {
    Begin block 0x2d6
    prev=[], succ=[0x2dd, 0x2e1]
    =================================
    0x2d7: v2d7 = CALLVALUE 
    0x2d8: v2d8 = ISZERO v2d7
    0x2d9: v2d9(0x2e1) = CONST 
    0x2dc: JUMPI v2d9(0x2e1), v2d8

    Begin block 0x2dd
    prev=[0x2d6], succ=[]
    =================================
    0x2dd: v2dd(0x0) = CONST 
    0x2e0: REVERT v2dd(0x0), v2dd(0x0)

    Begin block 0x2e1
    prev=[0x2d6], succ=[0x836]
    =================================
    0x2e2: v2e2(0xb3f8) = CONST 
    0x2e5: v2e5(0x1) = CONST 
    0x2e7: v2e7(0xa0) = CONST 
    0x2e9: v2e9(0x2) = CONST 
    0x2eb: v2eb(0x10000000000000000000000000000000000000000) = EXP v2e9(0x2), v2e7(0xa0)
    0x2ec: v2ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2eb(0x10000000000000000000000000000000000000000), v2e5(0x1)
    0x2ed: v2ed(0x4) = CONST 
    0x2ef: v2ef = CALLDATALOAD v2ed(0x4)
    0x2f0: v2f0 = AND v2ef, v2ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f1: v2f1(0x836) = CONST 
    0x2f4: JUMP v2f1(0x836)

    Begin block 0x836
    prev=[0x2e1], succ=[0x896, 0x89a]
    =================================
    0x837: v837(0xd) = CONST 
    0x839: v839 = SLOAD v837(0xd)
    0x83a: v83a(0x9b8) = CONST 
    0x83e: v83e(0x1) = CONST 
    0x841: v841(0xba97) = CONST 
    0x845: v845(0x1) = CONST 
    0x847: v847(0xa0) = CONST 
    0x849: v849(0x2) = CONST 
    0x84b: v84b(0x10000000000000000000000000000000000000000) = EXP v849(0x2), v847(0xa0)
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84b(0x10000000000000000000000000000000000000000), v845(0x1)
    0x84d: v84d = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v839
    0x84e: v84e(0x73b3bf9) = CONST 
    0x854: v854(0x0) = CONST 
    0x856: v856(0x40) = CONST 
    0x858: v858 = MLOAD v856(0x40)
    0x859: v859(0x20) = CONST 
    0x85b: v85b = ADD v859(0x20), v858
    0x85c: MSTORE v85b, v854(0x0)
    0x85d: v85d(0x40) = CONST 
    0x85f: v85f = MLOAD v85d(0x40)
    0x860: v860(0xe0) = CONST 
    0x862: v862(0x2) = CONST 
    0x864: v864(0x100000000000000000000000000000000000000000000000000000000) = EXP v862(0x2), v860(0xe0)
    0x865: v865(0xffffffff) = CONST 
    0x86b: v86b(0x73b3bf9) = AND v84e(0x73b3bf9), v865(0xffffffff)
    0x86c: v86c(0x73b3bf900000000000000000000000000000000000000000000000000000000) = MUL v86b(0x73b3bf9), v864(0x100000000000000000000000000000000000000000000000000000000)
    0x86e: MSTORE v85f, v86c(0x73b3bf900000000000000000000000000000000000000000000000000000000)
    0x86f: v86f(0x1) = CONST 
    0x871: v871(0xa0) = CONST 
    0x873: v873(0x2) = CONST 
    0x875: v875(0x10000000000000000000000000000000000000000) = EXP v873(0x2), v871(0xa0)
    0x876: v876(0xffffffffffffffffffffffffffffffffffffffff) = SUB v875(0x10000000000000000000000000000000000000000), v86f(0x1)
    0x879: v879 = AND v2f0, v876(0xffffffffffffffffffffffffffffffffffffffff)
    0x87a: v87a(0x4) = CONST 
    0x87d: v87d = ADD v85f, v87a(0x4)
    0x87e: MSTORE v87d, v879
    0x87f: v87f(0x24) = CONST 
    0x881: v881 = ADD v87f(0x24), v85f
    0x882: v882(0x20) = CONST 
    0x884: v884(0x40) = CONST 
    0x886: v886 = MLOAD v884(0x40)
    0x889: v889 = SUB v881, v886
    0x88b: v88b(0x0) = CONST 
    0x88f: v88f = EXTCODESIZE v84d
    0x890: v890 = ISZERO v88f
    0x891: v891 = ISZERO v890
    0x892: v892(0x89a) = CONST 
    0x895: JUMPI v892(0x89a), v891

    Begin block 0x896
    prev=[0x836], succ=[]
    =================================
    0x896: v896(0x0) = CONST 
    0x899: REVERT v896(0x0), v896(0x0)

    Begin block 0x89a
    prev=[0x836], succ=[0x8a7, 0x8ab]
    =================================
    0x89b: v89b(0x2c6) = CONST 
    0x89e: v89e = GAS 
    0x89f: v89f = SUB v89e, v89b(0x2c6)
    0x8a0: v8a0 = CALL v89f, v84d, v88b(0x0), v886, v889, v886, v882(0x20)
    0x8a1: v8a1 = ISZERO v8a0
    0x8a2: v8a2 = ISZERO v8a1
    0x8a3: v8a3(0x8ab) = CONST 
    0x8a6: JUMPI v8a3(0x8ab), v8a2

    Begin block 0x8a7
    prev=[0x89a], succ=[]
    =================================
    0x8a7: v8a7(0x0) = CONST 
    0x8aa: REVERT v8a7(0x0), v8a7(0x0)

    Begin block 0x8ab
    prev=[0x89a], succ=[0x913, 0x9170x2d6]
    =================================
    0x8af: v8af(0x40) = CONST 
    0x8b1: v8b1 = MLOAD v8af(0x40)
    0x8b3: v8b3 = MLOAD v8b1
    0x8b4: v8b4(0xd) = CONST 
    0x8b6: v8b6 = SLOAD v8b4(0xd)
    0x8ba: v8ba(0xbabb) = CONST 
    0x8be: v8be(0x939) = CONST 
    0x8c2: v8c2(0x1) = CONST 
    0x8c4: v8c4(0xa0) = CONST 
    0x8c6: v8c6(0x2) = CONST 
    0x8c8: v8c8(0x10000000000000000000000000000000000000000) = EXP v8c6(0x2), v8c4(0xa0)
    0x8c9: v8c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c8(0x10000000000000000000000000000000000000000), v8c2(0x1)
    0x8ca: v8ca = AND v8c9(0xffffffffffffffffffffffffffffffffffffffff), v8b6
    0x8cb: v8cb(0xcaaa2045) = CONST 
    0x8d1: v8d1(0x0) = CONST 
    0x8d3: v8d3(0x40) = CONST 
    0x8d5: v8d5 = MLOAD v8d3(0x40)
    0x8d6: v8d6(0x20) = CONST 
    0x8d8: v8d8 = ADD v8d6(0x20), v8d5
    0x8d9: MSTORE v8d8, v8d1(0x0)
    0x8da: v8da(0x40) = CONST 
    0x8dc: v8dc = MLOAD v8da(0x40)
    0x8dd: v8dd(0xe0) = CONST 
    0x8df: v8df(0x2) = CONST 
    0x8e1: v8e1(0x100000000000000000000000000000000000000000000000000000000) = EXP v8df(0x2), v8dd(0xe0)
    0x8e2: v8e2(0xffffffff) = CONST 
    0x8e8: v8e8(0xcaaa2045) = AND v8cb(0xcaaa2045), v8e2(0xffffffff)
    0x8e9: v8e9(0xcaaa204500000000000000000000000000000000000000000000000000000000) = MUL v8e8(0xcaaa2045), v8e1(0x100000000000000000000000000000000000000000000000000000000)
    0x8eb: MSTORE v8dc, v8e9(0xcaaa204500000000000000000000000000000000000000000000000000000000)
    0x8ec: v8ec(0x1) = CONST 
    0x8ee: v8ee(0xa0) = CONST 
    0x8f0: v8f0(0x2) = CONST 
    0x8f2: v8f2(0x10000000000000000000000000000000000000000) = EXP v8f0(0x2), v8ee(0xa0)
    0x8f3: v8f3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f2(0x10000000000000000000000000000000000000000), v8ec(0x1)
    0x8f6: v8f6 = AND v2f0, v8f3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f7: v8f7(0x4) = CONST 
    0x8fa: v8fa = ADD v8dc, v8f7(0x4)
    0x8fb: MSTORE v8fa, v8f6
    0x8fc: v8fc(0x24) = CONST 
    0x8fe: v8fe = ADD v8fc(0x24), v8dc
    0x8ff: v8ff(0x20) = CONST 
    0x901: v901(0x40) = CONST 
    0x903: v903 = MLOAD v901(0x40)
    0x906: v906 = SUB v8fe, v903
    0x908: v908(0x0) = CONST 
    0x90c: v90c = EXTCODESIZE v8ca
    0x90d: v90d = ISZERO v90c
    0x90e: v90e = ISZERO v90d
    0x90f: v90f(0x917) = CONST 
    0x912: JUMPI v90f(0x917), v90e

    Begin block 0x913
    prev=[0x8ab], succ=[]
    =================================
    0x913: v913(0x0) = CONST 
    0x916: REVERT v913(0x0), v913(0x0)

    Begin block 0x9170x2d6
    prev=[0x8ab], succ=[0x9280x2d6, 0x9240x2d6]
    =================================
    0x9180x2d6: v2d6918(0x2c6) = CONST 
    0x91b0x2d6: v2d691b = GAS 
    0x91c0x2d6: v2d691c = SUB v2d691b, v2d6918(0x2c6)
    0x91d0x2d6: v2d691d = CALL v2d691c, v8ca, v908(0x0), v903, v906, v903, v8ff(0x20)
    0x91e0x2d6: v2d691e = ISZERO v2d691d
    0x91f0x2d6: v2d691f = ISZERO v2d691e
    0x9200x2d6: v2d6920(0x928) = CONST 
    0x9230x2d6: JUMPI v2d6920(0x928), v2d691f

    Begin block 0x9280x2d6
    prev=[0x9170x2d6], succ=[0x12f00x2d6]
    =================================
    0x92c0x2d6: v2d692c(0x40) = CONST 
    0x92e0x2d6: v2d692e = MLOAD v2d692c(0x40)
    0x9300x2d6: v2d6930 = MLOAD v2d692e
    0x9330x2d6: v2d6933(0x3) = CONST 
    0x9350x2d6: v2d6935(0x12f0) = CONST 
    0x9380x2d6: JUMP v2d6935(0x12f0)

    Begin block 0x12f00x2d6
    prev=[0x9280x2d6, 0x9a70x2d6], succ=[0x12fb0x2d6, 0x13030x2d6]
    =================================
    0x12f00x2d6_0x1: v12f02d6_1 = PHI v2d6930, v2d69af
    0x12f10x2d6: v2d612f1(0x0) = CONST 
    0x12f50x2d6: v2d612f5 = ISZERO v12f02d6_1
    0x12f60x2d6: v2d612f6 = ISZERO v2d612f5
    0x12f70x2d6: v2d612f7(0x1303) = CONST 
    0x12fa0x2d6: JUMPI v2d612f7(0x1303), v2d612f6

    Begin block 0x12fb0x2d6
    prev=[0x12f00x2d6], succ=[0x1031e0x2d6]
    =================================
    0x12fb0x2d6: v2d612fb(0x0) = CONST 
    0x12ff0x2d6: v2d612ff(0x1031e) = CONST 
    0x13020x2d6: JUMP v2d612ff(0x1031e)

    Begin block 0x1031e0x2d6
    prev=[0x12fb0x2d6], succ=[0x939, 0xbadf]
    =================================
    0x1031e0x2d6_0x4: v1031e2d6_4 = PHI v8be(0x939), v93d(0xbadf)
    0x103240x2d6: JUMP v1031e2d6_4

    Begin block 0x939
    prev=[0x14a3c0x2d6, 0x1031e0x2d6], succ=[0x992, 0x9960x2d6]
    =================================
    0x939_0x6: v939_6 = PHI v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x93a: v93a(0xd) = CONST 
    0x93c: v93c = SLOAD v93a(0xd)
    0x93d: v93d(0xbadf) = CONST 
    0x941: v941(0x1) = CONST 
    0x943: v943(0xa0) = CONST 
    0x945: v945(0x2) = CONST 
    0x947: v947(0x10000000000000000000000000000000000000000) = EXP v945(0x2), v943(0xa0)
    0x948: v948(0xffffffffffffffffffffffffffffffffffffffff) = SUB v947(0x10000000000000000000000000000000000000000), v941(0x1)
    0x949: v949 = AND v948(0xffffffffffffffffffffffffffffffffffffffff), v93c
    0x94a: v94a(0xfd56202) = CONST 
    0x950: v950(0x0) = CONST 
    0x952: v952(0x40) = CONST 
    0x954: v954 = MLOAD v952(0x40)
    0x955: v955(0x20) = CONST 
    0x957: v957 = ADD v955(0x20), v954
    0x958: MSTORE v957, v950(0x0)
    0x959: v959(0x40) = CONST 
    0x95b: v95b = MLOAD v959(0x40)
    0x95c: v95c(0xe0) = CONST 
    0x95e: v95e(0x2) = CONST 
    0x960: v960(0x100000000000000000000000000000000000000000000000000000000) = EXP v95e(0x2), v95c(0xe0)
    0x961: v961(0xffffffff) = CONST 
    0x967: v967(0xfd56202) = AND v94a(0xfd56202), v961(0xffffffff)
    0x968: v968(0xfd5620200000000000000000000000000000000000000000000000000000000) = MUL v967(0xfd56202), v960(0x100000000000000000000000000000000000000000000000000000000)
    0x96a: MSTORE v95b, v968(0xfd5620200000000000000000000000000000000000000000000000000000000)
    0x96b: v96b(0x1) = CONST 
    0x96d: v96d(0xa0) = CONST 
    0x96f: v96f(0x2) = CONST 
    0x971: v971(0x10000000000000000000000000000000000000000) = EXP v96f(0x2), v96d(0xa0)
    0x972: v972(0xffffffffffffffffffffffffffffffffffffffff) = SUB v971(0x10000000000000000000000000000000000000000), v96b(0x1)
    0x975: v975 = AND v939_6, v972(0xffffffffffffffffffffffffffffffffffffffff)
    0x976: v976(0x4) = CONST 
    0x979: v979 = ADD v95b, v976(0x4)
    0x97a: MSTORE v979, v975
    0x97b: v97b(0x24) = CONST 
    0x97d: v97d = ADD v97b(0x24), v95b
    0x97e: v97e(0x20) = CONST 
    0x980: v980(0x40) = CONST 
    0x982: v982 = MLOAD v980(0x40)
    0x985: v985 = SUB v97d, v982
    0x987: v987(0x0) = CONST 
    0x98b: v98b = EXTCODESIZE v949
    0x98c: v98c = ISZERO v98b
    0x98d: v98d = ISZERO v98c
    0x98e: v98e(0x996) = CONST 
    0x991: JUMPI v98e(0x996), v98d

    Begin block 0x992
    prev=[0x939], succ=[]
    =================================
    0x992: v992(0x0) = CONST 
    0x995: REVERT v992(0x0), v992(0x0)

    Begin block 0x9960x2d6
    prev=[0x939], succ=[0x9a30x2d6, 0x9a70x2d6]
    =================================
    0x9970x2d6: v2d6997(0x2c6) = CONST 
    0x99a0x2d6: v2d699a = GAS 
    0x99b0x2d6: v2d699b = SUB v2d699a, v2d6997(0x2c6)
    0x99c0x2d6: v2d699c = CALL v2d699b, v949, v987(0x0), v982, v985, v982, v97e(0x20)
    0x99d0x2d6: v2d699d = ISZERO v2d699c
    0x99e0x2d6: v2d699e = ISZERO v2d699d
    0x99f0x2d6: v2d699f(0x9a7) = CONST 
    0x9a20x2d6: JUMPI v2d699f(0x9a7), v2d699e

    Begin block 0x9a30x2d6
    prev=[0x9960x2d6], succ=[]
    =================================
    0x9a30x2d6: v2d69a3(0x0) = CONST 
    0x9a60x2d6: REVERT v2d69a3(0x0), v2d69a3(0x0)

    Begin block 0x9a70x2d6
    prev=[0x9960x2d6], succ=[0x12f00x2d6]
    =================================
    0x9ab0x2d6: v2d69ab(0x40) = CONST 
    0x9ad0x2d6: v2d69ad = MLOAD v2d69ab(0x40)
    0x9af0x2d6: v2d69af = MLOAD v2d69ad
    0x9b20x2d6: v2d69b2(0x9) = CONST 
    0x9b40x2d6: v2d69b4(0x12f0) = CONST 
    0x9b70x2d6: JUMP v2d69b4(0x12f0)

    Begin block 0xbadf
    prev=[0x14a3c0x2d6, 0x1031e0x2d6], succ=[0x12bf0x2d6]
    =================================
    0xbae0: vbae0(0x12bf) = CONST 
    0xbae3: JUMP vbae0(0x12bf)

    Begin block 0x12bf0x2d6
    prev=[0xba97, 0xbabb, 0xbadf], succ=[0xbc700x2d6, 0x12cd0x2d6]
    =================================
    0x12bf0x2d6_0x0: v12bf2d6_0 = PHI v2d612fb(0x0), v2d61307, v2d612c4
    0x12bf0x2d6_0x1: v12bf2d6_1 = PHI v2e2(0xb3f8), v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x12c00x2d6: v2d612c0(0x0) = CONST 
    0x12c40x2d6: v2d612c4 = ADD v12bf2d6_0, v12bf2d6_1
    0x12c70x2d6: v2d612c7 = LT v2d612c4, v12bf2d6_1
    0x12c80x2d6: v2d612c8 = ISZERO v2d612c7
    0x12c90x2d6: v2d612c9(0xbc70) = CONST 
    0x12cc0x2d6: JUMPI v2d612c9(0xbc70), v2d612c8

    Begin block 0xbc700x2d6
    prev=[0x12bf0x2d6], succ=[0x14a620x2d6]
    =================================
    0x102de0x2d6: v2d6102de(0x14a62) = CONST 
    0x102fe0x2d6: JUMP v2d6102de(0x14a62)

    Begin block 0x14a620x2d6
    prev=[0xbc700x2d6], succ=[0x9b8, 0xba97, 0xbabb]
    =================================
    0x14a620x2d6_0x4: v14a622d6_4 = PHI v2e2(0xb3f8), v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x14a680x2d6: JUMP v14a622d6_4

    Begin block 0x9b8
    prev=[0x14a620x2d6], succ=[0x9df]
    =================================
    0x9b8_0x1: v9b8_1 = PHI v2e2(0xb3f8), v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x9b9: v9b9(0x1) = CONST 
    0x9bb: v9bb(0xa0) = CONST 
    0x9bd: v9bd(0x2) = CONST 
    0x9bf: v9bf(0x10000000000000000000000000000000000000000) = EXP v9bd(0x2), v9bb(0xa0)
    0x9c0: v9c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bf(0x10000000000000000000000000000000000000000), v9b9(0x1)
    0x9c2: v9c2 = AND v9b8_1, v9c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c3: v9c3(0x0) = CONST 
    0x9c7: MSTORE v9c3(0x0), v9c2
    0x9c8: v9c8(0x7) = CONST 
    0x9ca: v9ca(0x20) = CONST 
    0x9cc: MSTORE v9ca(0x20), v9c8(0x7)
    0x9cd: v9cd(0x40) = CONST 
    0x9d0: v9d0 = SHA3 v9c3(0x0), v9cd(0x40)
    0x9d3: SSTORE v9d0, v2d612c4
    0x9d4: v9d4(0x9df) = CONST 
    0x9d8: v9d8(0x3e8) = CONST 
    0x9db: v9db(0x12f0) = CONST 
    0x9de: v9de_0 = CALLPRIVATE v9db(0x12f0), v9d8(0x3e8), v2d612c4, v9d4(0x9df)

    Begin block 0x9df
    prev=[0x9b8], succ=[0xb3f8]
    =================================
    0x9df_0x1: v9df_1 = PHI v2e2(0xb3f8), v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x9df_0x2: v9df_2 = PHI v2e2(0xb3f8), v2f0, v83a(0x9b8), v83e(0x1), v841(0xba97), v8b3, v8ba(0xbabb), v2d612fb(0x0), v2d61307
    0x9e0: v9e0(0x1) = CONST 
    0x9e2: v9e2(0xa0) = CONST 
    0x9e4: v9e4(0x2) = CONST 
    0x9e6: v9e6(0x10000000000000000000000000000000000000000) = EXP v9e4(0x2), v9e2(0xa0)
    0x9e7: v9e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9e6(0x10000000000000000000000000000000000000000), v9e0(0x1)
    0x9ea: v9ea = AND v9df_1, v9e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x9eb: v9eb(0x0) = CONST 
    0x9ef: MSTORE v9eb(0x0), v9ea
    0x9f0: v9f0(0x8) = CONST 
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: MSTORE v9f2(0x20), v9f0(0x8)
    0x9f5: v9f5(0x40) = CONST 
    0x9f8: v9f8 = SHA3 v9eb(0x0), v9f5(0x40)
    0x9f9: SSTORE v9f8, v9de_0
    0x9fa: JUMP v9df_2

    Begin block 0xb3f8
    prev=[0x9df], succ=[]
    =================================
    0xb3f9: STOP 

    Begin block 0xba97
    prev=[0x14a620x2d6], succ=[0x12bf0x2d6]
    =================================
    0xba98: vba98(0x12bf) = CONST 
    0xba9b: JUMP vba98(0x12bf)

    Begin block 0xbabb
    prev=[0x14a620x2d6], succ=[0x12bf0x2d6]
    =================================
    0xbabc: vbabc(0x12bf) = CONST 
    0xbabf: JUMP vbabc(0x12bf)

    Begin block 0x12cd0x2d6
    prev=[0x12bf0x2d6], succ=[]
    =================================
    0x12cd0x2d6: THROW 

    Begin block 0x13030x2d6
    prev=[0x12f00x2d6], succ=[0x13120x2d6, 0x13130x2d6]
    =================================
    0x13030x2d6_0x2: v13032d6_2 = PHI v2d6933(0x3), v2d69b2(0x9)
    0x13030x2d6_0x3: v13032d6_3 = PHI v2d6930, v2d69af
    0x13070x2d6: v2d61307 = MUL v13032d6_2, v13032d6_3
    0x130c0x2d6: v2d6130c = ISZERO v13032d6_3
    0x130d0x2d6: v2d6130d = ISZERO v2d6130c
    0x130e0x2d6: v2d6130e(0x1313) = CONST 
    0x13110x2d6: JUMPI v2d6130e(0x1313), v2d6130d

    Begin block 0x13120x2d6
    prev=[0x13030x2d6], succ=[]
    =================================
    0x13120x2d6: THROW 

    Begin block 0x13130x2d6
    prev=[0x13030x2d6], succ=[0x103440x2d6, 0x131a0x2d6]
    =================================
    0x13130x2d6_0x1: v13132d6_1 = PHI v2d6930, v2d69af
    0x13130x2d6_0x2: v13132d6_2 = PHI v2d6933(0x3), v2d69b2(0x9)
    0x13140x2d6: v2d61314 = DIV v2d61307, v13132d6_1
    0x13150x2d6: v2d61315 = EQ v2d61314, v13132d6_2
    0x13160x2d6: v2d61316(0x10344) = CONST 
    0x13190x2d6: JUMPI v2d61316(0x10344), v2d61315

    Begin block 0x103440x2d6
    prev=[0x13130x2d6], succ=[0x14a3c0x2d6]
    =================================
    0x149b20x2d6: v2d6149b2(0x14a3c) = CONST 
    0x149d20x2d6: JUMP v2d6149b2(0x14a3c)

    Begin block 0x14a3c0x2d6
    prev=[0x103440x2d6], succ=[0x939, 0xbadf]
    =================================
    0x14a3c0x2d6_0x4: v14a3c2d6_4 = PHI v8be(0x939), v93d(0xbadf)
    0x14a420x2d6: JUMP v14a3c2d6_4

    Begin block 0x131a0x2d6
    prev=[0x13130x2d6], succ=[]
    =================================
    0x131a0x2d6: THROW 

    Begin block 0x9240x2d6
    prev=[0x9170x2d6], succ=[]
    =================================
    0x9240x2d6: v2d6924(0x0) = CONST 
    0x9270x2d6: REVERT v2d6924(0x0), v2d6924(0x0)

}

function totalVineCapacity(address)() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fc, 0x300]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f7: v2f7 = ISZERO v2f6
    0x2f8: v2f8(0x300) = CONST 
    0x2fb: JUMPI v2f8(0x300), v2f7

    Begin block 0x2fc
    prev=[0x2f5], succ=[]
    =================================
    0x2fc: v2fc(0x0) = CONST 
    0x2ff: REVERT v2fc(0x0), v2fc(0x0)

    Begin block 0x300
    prev=[0x2f5], succ=[0x9fb]
    =================================
    0x301: v301(0xb419) = CONST 
    0x304: v304(0x1) = CONST 
    0x306: v306(0xa0) = CONST 
    0x308: v308(0x2) = CONST 
    0x30a: v30a(0x10000000000000000000000000000000000000000) = EXP v308(0x2), v306(0xa0)
    0x30b: v30b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30a(0x10000000000000000000000000000000000000000), v304(0x1)
    0x30c: v30c(0x4) = CONST 
    0x30e: v30e = CALLDATALOAD v30c(0x4)
    0x30f: v30f = AND v30e, v30b(0xffffffffffffffffffffffffffffffffffffffff)
    0x310: v310(0x9fb) = CONST 
    0x313: JUMP v310(0x9fb)

    Begin block 0x9fb
    prev=[0x300], succ=[0xb419]
    =================================
    0x9fc: v9fc(0x8) = CONST 
    0x9fe: v9fe(0x20) = CONST 
    0xa00: MSTORE v9fe(0x20), v9fc(0x8)
    0xa01: va01(0x0) = CONST 
    0xa05: MSTORE va01(0x0), v30f
    0xa06: va06(0x40) = CONST 
    0xa09: va09 = SHA3 va01(0x0), va06(0x40)
    0xa0a: va0a = SLOAD va09
    0xa0c: JUMP v301(0xb419)

    Begin block 0xb419
    prev=[0x9fb], succ=[]
    =================================
    0xb41a: vb41a(0x40) = CONST 
    0xb41c: vb41c = MLOAD vb41a(0x40)
    0xb41f: MSTORE vb41c, va0a
    0xb420: vb420(0x20) = CONST 
    0xb422: vb422 = ADD vb420(0x20), vb41c
    0xb423: vb423(0x40) = CONST 
    0xb425: vb425 = MLOAD vb423(0x40)
    0xb428: vb428 = SUB vb422, vb425
    0xb42a: RETURN vb425, vb428

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x314
    prev=[], succ=[0x31b, 0x31f]
    =================================
    0x315: v315 = CALLVALUE 
    0x316: v316 = ISZERO v315
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x314], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x314], succ=[0xb44a]
    =================================
    0x320: v320(0xb44a) = CONST 
    0x323: v323(0x4) = CONST 
    0x325: v325 = CALLDATALOAD v323(0x4)
    0x326: v326(0x24) = CONST 
    0x328: v328 = CALLDATALOAD v326(0x24)
    0x329: v329(0x44) = CONST 
    0x32b: v32b = CALLDATALOAD v329(0x44)
    0x32c: v32c(0xa0d) = CONST 
    0x32f: v32f_0 = CALLPRIVATE v32c(0xa0d), v32b, v328, v325, v320(0xb44a)

    Begin block 0xb44a
    prev=[0x31f], succ=[]
    =================================
    0xb44b: vb44b(0x40) = CONST 
    0xb44d: vb44d = MLOAD vb44b(0x40)
    0xb450: MSTORE vb44d, v32f_0
    0xb451: vb451(0x20) = CONST 
    0xb453: vb453 = ADD vb451(0x20), vb44d
    0xb454: vb454(0x40) = CONST 
    0xb456: vb456 = MLOAD vb454(0x40)
    0xb459: vb459 = SUB vb453, vb456
    0xb45b: RETURN vb456, vb459

}

function GRAPE_SECS_TO_GROW_VINE()() public {
    Begin block 0x330
    prev=[], succ=[0x337, 0x33b]
    =================================
    0x331: v331 = CALLVALUE 
    0x332: v332 = ISZERO v331
    0x333: v333(0x33b) = CONST 
    0x336: JUMPI v333(0x33b), v332

    Begin block 0x337
    prev=[0x330], succ=[]
    =================================
    0x337: v337(0x0) = CONST 
    0x33a: REVERT v337(0x0), v337(0x0)

    Begin block 0x33b
    prev=[0x330], succ=[0xa5a]
    =================================
    0x33c: v33c(0xb47b) = CONST 
    0x33f: v33f(0xa5a) = CONST 
    0x342: JUMP v33f(0xa5a)

    Begin block 0xa5a
    prev=[0x33b], succ=[0xb47b]
    =================================
    0xa5b: va5b(0x15180) = CONST 
    0xa60: JUMP v33c(0xb47b)

    Begin block 0xb47b
    prev=[0xa5a], succ=[]
    =================================
    0xb47c: vb47c(0x40) = CONST 
    0xb47e: vb47e = MLOAD vb47c(0x40)
    0xb481: MSTORE vb47e, va5b(0x15180)
    0xb482: vb482(0x20) = CONST 
    0xb484: vb484 = ADD vb482(0x20), vb47e
    0xb485: vb485(0x40) = CONST 
    0xb487: vb487 = MLOAD vb485(0x40)
    0xb48a: vb48a = SUB vb484, vb487
    0xb48c: RETURN vb487, vb48a

}

function calculateGrapeSell(uint256)() public {
    Begin block 0x343
    prev=[], succ=[0x34a, 0x34e]
    =================================
    0x344: v344 = CALLVALUE 
    0x345: v345 = ISZERO v344
    0x346: v346(0x34e) = CONST 
    0x349: JUMPI v346(0x34e), v345

    Begin block 0x34a
    prev=[0x343], succ=[]
    =================================
    0x34a: v34a(0x0) = CONST 
    0x34d: REVERT v34a(0x0), v34a(0x0)

    Begin block 0x34e
    prev=[0x343], succ=[0xb4ac]
    =================================
    0x34f: v34f(0xb4ac) = CONST 
    0x352: v352(0x4) = CONST 
    0x354: v354 = CALLDATALOAD v352(0x4)
    0x355: v355(0xa61) = CONST 
    0x358: v358_0 = CALLPRIVATE v355(0xa61), v354, v34f(0xb4ac)

    Begin block 0xb4ac
    prev=[0x34e], succ=[]
    =================================
    0xb4ad: vb4ad(0x40) = CONST 
    0xb4af: vb4af = MLOAD vb4ad(0x40)
    0xb4b2: MSTORE vb4af, v358_0
    0xb4b3: vb4b3(0x20) = CONST 
    0xb4b5: vb4b5 = ADD vb4b3(0x20), vb4af
    0xb4b6: vb4b6(0x40) = CONST 
    0xb4b8: vb4b8 = MLOAD vb4b6(0x40)
    0xb4bb: vb4bb = SUB vb4b5, vb4b8
    0xb4bd: RETURN vb4b8, vb4bb

}

function ceoWallet()() public {
    Begin block 0x359
    prev=[], succ=[0x360, 0x364]
    =================================
    0x35a: v35a = CALLVALUE 
    0x35b: v35b = ISZERO v35a
    0x35c: v35c(0x364) = CONST 
    0x35f: JUMPI v35c(0x364), v35b

    Begin block 0x360
    prev=[0x359], succ=[]
    =================================
    0x360: v360(0x0) = CONST 
    0x363: REVERT v360(0x0), v360(0x0)

    Begin block 0x364
    prev=[0x359], succ=[0xa80]
    =================================
    0x365: v365(0xb4dd) = CONST 
    0x368: v368(0xa80) = CONST 
    0x36b: JUMP v368(0xa80)

    Begin block 0xa80
    prev=[0x364], succ=[0xb4dd]
    =================================
    0xa81: va81(0x1) = CONST 
    0xa83: va83 = SLOAD va81(0x1)
    0xa84: va84(0x1) = CONST 
    0xa86: va86(0xa0) = CONST 
    0xa88: va88(0x2) = CONST 
    0xa8a: va8a(0x10000000000000000000000000000000000000000) = EXP va88(0x2), va86(0xa0)
    0xa8b: va8b(0xffffffffffffffffffffffffffffffffffffffff) = SUB va8a(0x10000000000000000000000000000000000000000), va84(0x1)
    0xa8c: va8c = AND va8b(0xffffffffffffffffffffffffffffffffffffffff), va83
    0xa8e: JUMP v365(0xb4dd)

    Begin block 0xb4dd
    prev=[0xa80], succ=[]
    =================================
    0xb4de: vb4de(0x40) = CONST 
    0xb4e0: vb4e0 = MLOAD vb4de(0x40)
    0xb4e1: vb4e1(0x1) = CONST 
    0xb4e3: vb4e3(0xa0) = CONST 
    0xb4e5: vb4e5(0x2) = CONST 
    0xb4e7: vb4e7(0x10000000000000000000000000000000000000000) = EXP vb4e5(0x2), vb4e3(0xa0)
    0xb4e8: vb4e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb4e7(0x10000000000000000000000000000000000000000), vb4e1(0x1)
    0xb4eb: vb4eb = AND va8c, vb4e8(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4ed: MSTORE vb4e0, vb4eb
    0xb4ee: vb4ee(0x20) = CONST 
    0xb4f0: vb4f0 = ADD vb4ee(0x20), vb4e0
    0xb4f1: vb4f1(0x40) = CONST 
    0xb4f3: vb4f3 = MLOAD vb4f1(0x40)
    0xb4f6: vb4f6 = SUB vb4f0, vb4f3
    0xb4f8: RETURN vb4f3, vb4f6

}

function seedMarket(uint256)() public {
    Begin block 0x36c
    prev=[], succ=[0xa8f]
    =================================
    0x36d: v36d(0xb518) = CONST 
    0x370: v370(0x4) = CONST 
    0x372: v372 = CALLDATALOAD v370(0x4)
    0x373: v373(0xa8f) = CONST 
    0x376: JUMP v373(0xa8f)

    Begin block 0xa8f
    prev=[0x36c], succ=[0xa98, 0xa9c]
    =================================
    0xa90: va90(0x6) = CONST 
    0xa92: va92 = SLOAD va90(0x6)
    0xa93: va93 = ISZERO va92
    0xa94: va94(0xa9c) = CONST 
    0xa97: JUMPI va94(0xa9c), va93

    Begin block 0xa98
    prev=[0xa8f], succ=[]
    =================================
    0xa98: va98(0x0) = CONST 
    0xa9b: REVERT va98(0x0), va98(0x0)

    Begin block 0xa9c
    prev=[0xa8f], succ=[0xb518]
    =================================
    0xa9d: va9d(0x0) = CONST 
    0xaa0: vaa0 = SLOAD va9d(0x0)
    0xaa1: vaa1(0xff) = CONST 
    0xaa3: vaa3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaa1(0xff)
    0xaa4: vaa4 = AND vaa3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaa0
    0xaa5: vaa5(0x1) = CONST 
    0xaa7: vaa7 = OR vaa5(0x1), vaa4
    0xaa9: SSTORE va9d(0x0), vaa7
    0xaaa: vaaa(0x6) = CONST 
    0xaac: SSTORE vaaa(0x6), v372
    0xaad: JUMP v36d(0xb518)

    Begin block 0xb518
    prev=[0xa9c], succ=[]
    =================================
    0xb519: STOP 

}

function devFee(uint256)() public {
    Begin block 0x377
    prev=[], succ=[0x37e, 0x382]
    =================================
    0x378: v378 = CALLVALUE 
    0x379: v379 = ISZERO v378
    0x37a: v37a(0x382) = CONST 
    0x37d: JUMPI v37a(0x382), v379

    Begin block 0x37e
    prev=[0x377], succ=[]
    =================================
    0x37e: v37e(0x0) = CONST 
    0x381: REVERT v37e(0x0), v37e(0x0)

    Begin block 0x382
    prev=[0x377], succ=[0xb539]
    =================================
    0x383: v383(0xb539) = CONST 
    0x386: v386(0x4) = CONST 
    0x388: v388 = CALLDATALOAD v386(0x4)
    0x389: v389(0xaae) = CONST 
    0x38c: v38c_0 = CALLPRIVATE v389(0xaae), v388, v383(0xb539)

    Begin block 0xb539
    prev=[0x382], succ=[]
    =================================
    0xb53a: vb53a(0x40) = CONST 
    0xb53c: vb53c = MLOAD vb53a(0x40)
    0xb53f: MSTORE vb53c, v38c_0
    0xb540: vb540(0x20) = CONST 
    0xb542: vb542 = ADD vb540(0x20), vb53c
    0xb543: vb543(0x40) = CONST 
    0xb545: vb545 = MLOAD vb543(0x40)
    0xb548: vb548 = SUB vb542, vb545
    0xb54a: RETURN vb545, vb548

}

function buildWinery()() public {
    Begin block 0x38d
    prev=[], succ=[0x394, 0x398]
    =================================
    0x38e: v38e = CALLVALUE 
    0x38f: v38f = ISZERO v38e
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x38d], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x38d], succ=[0xac5]
    =================================
    0x399: v399(0xb56a) = CONST 
    0x39c: v39c(0xac5) = CONST 
    0x39f: JUMP v39c(0xac5)

    Begin block 0xac5
    prev=[0x398], succ=[0xad5, 0xad9]
    =================================
    0xac6: vac6(0x0) = CONST 
    0xac9: vac9 = SLOAD vac6(0x0)
    0xacc: vacc(0xff) = CONST 
    0xace: vace = AND vacc(0xff), vac9
    0xacf: vacf = ISZERO vace
    0xad0: vad0 = ISZERO vacf
    0xad1: vad1(0xad9) = CONST 
    0xad4: JUMPI vad1(0xad9), vad0

    Begin block 0xad5
    prev=[0xac5], succ=[]
    =================================
    0xad5: vad5(0x0) = CONST 
    0xad8: REVERT vad5(0x0), vad5(0x0)

    Begin block 0xad9
    prev=[0xac5], succ=[0xb05, 0xb09]
    =================================
    0xada: vada(0x1) = CONST 
    0xadc: vadc(0xa0) = CONST 
    0xade: vade(0x2) = CONST 
    0xae0: vae0(0x10000000000000000000000000000000000000000) = EXP vade(0x2), vadc(0xa0)
    0xae1: vae1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae0(0x10000000000000000000000000000000000000000), vada(0x1)
    0xae2: vae2 = CALLER 
    0xae3: vae3 = AND vae2, vae1(0xffffffffffffffffffffffffffffffffffffffff)
    0xae4: vae4(0x0) = CONST 
    0xae8: MSTORE vae4(0x0), vae3
    0xae9: vae9(0x7) = CONST 
    0xaeb: vaeb(0x20) = CONST 
    0xaef: MSTORE vaeb(0x20), vae9(0x7)
    0xaf0: vaf0(0x40) = CONST 
    0xaf4: vaf4 = SHA3 vae4(0x0), vaf0(0x40)
    0xaf5: vaf5 = SLOAD vaf4
    0xaf6: vaf6(0xa) = CONST 
    0xafa: MSTORE vaeb(0x20), vaf6(0xa)
    0xafd: vafd = SHA3 vae4(0x0), vaf0(0x40)
    0xafe: vafe = SLOAD vafd
    0xaff: vaff = GT vafe, vaf5
    0xb00: vb00 = ISZERO vaff
    0xb01: vb01(0xb09) = CONST 
    0xb04: JUMPI vb01(0xb09), vb00

    Begin block 0xb05
    prev=[0xad9], succ=[]
    =================================
    0xb05: vb05(0x0) = CONST 
    0xb08: REVERT vb05(0x0), vb05(0x0)

    Begin block 0xb09
    prev=[0xad9], succ=[0xb11]
    =================================
    0xb0a: vb0a(0xb11) = CONST 
    0xb0d: vb0d(0x601) = CONST 
    0xb10: vb10_0 = CALLPRIVATE vb0d(0x601), vb0a(0xb11)

    Begin block 0xb11
    prev=[0xb09], succ=[0xb1f, 0xb23]
    =================================
    0xb12: vb12(0xb) = CONST 
    0xb14: vb14 = SLOAD vb12(0xb)
    0xb19: vb19 = LT vb10_0, vb14
    0xb1a: vb1a = ISZERO vb19
    0xb1b: vb1b(0xb23) = CONST 
    0xb1e: JUMPI vb1b(0xb23), vb1a

    Begin block 0xb1f
    prev=[0xb11], succ=[]
    =================================
    0xb1f: vb1f(0x0) = CONST 
    0xb22: REVERT vb1f(0x0), vb1f(0x0)

    Begin block 0xb23
    prev=[0xb11], succ=[0xb2f]
    =================================
    0xb24: vb24(0xb2f) = CONST 
    0xb28: vb28(0xb) = CONST 
    0xb2a: vb2a = SLOAD vb28(0xb)
    0xb2b: vb2b(0x131b) = CONST 
    0xb2e: vb2e_0 = CALLPRIVATE vb2b(0x131b), vb2a, vb10_0, vb24(0xb2f)

    Begin block 0xb2f
    prev=[0xb23], succ=[0xb7a]
    =================================
    0xb30: vb30(0x1) = CONST 
    0xb32: vb32(0xa0) = CONST 
    0xb34: vb34(0x2) = CONST 
    0xb36: vb36(0x10000000000000000000000000000000000000000) = EXP vb34(0x2), vb32(0xa0)
    0xb37: vb37(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb36(0x10000000000000000000000000000000000000000), vb30(0x1)
    0xb38: vb38 = CALLER 
    0xb39: vb39 = AND vb38, vb37(0xffffffffffffffffffffffffffffffffffffffff)
    0xb3a: vb3a(0x0) = CONST 
    0xb3e: MSTORE vb3a(0x0), vb39
    0xb3f: vb3f(0x3) = CONST 
    0xb41: vb41(0x20) = CONST 
    0xb45: MSTORE vb41(0x20), vb3f(0x3)
    0xb46: vb46(0x40) = CONST 
    0xb4a: vb4a = SHA3 vb3a(0x0), vb46(0x40)
    0xb4d: SSTORE vb4a, vb2e_0
    0xb4e: vb4e(0x4) = CONST 
    0xb51: MSTORE vb41(0x20), vb4e(0x4)
    0xb54: vb54 = SHA3 vb3a(0x0), vb46(0x40)
    0xb55: vb55 = TIMESTAMP 
    0xb57: SSTORE vb54, vb55
    0xb58: vb58(0xa) = CONST 
    0xb5c: MSTORE vb41(0x20), vb58(0xa)
    0xb5e: vb5e = SHA3 vb3a(0x0), vb46(0x40)
    0xb60: vb60 = SLOAD vb5e
    0xb61: vb61(0x1) = CONST 
    0xb63: vb63 = ADD vb61(0x1), vb60
    0xb65: SSTORE vb5e, vb63
    0xb66: vb66(0xb) = CONST 
    0xb68: vb68 = SLOAD vb66(0xb)
    0xb6c: vb6c(0xb7a) = CONST 
    0xb70: vb70(0x50775d800) = CONST 
    0xb76: vb76(0x12bf) = CONST 
    0xb79: vb79_0 = CALLPRIVATE vb76(0x12bf), vb70(0x50775d800), vb68, vb6c(0xb7a)

    Begin block 0xb7a
    prev=[0xb2f], succ=[0xba2]
    =================================
    0xb7b: vb7b(0xb) = CONST 
    0xb7d: SSTORE vb7b(0xb), vb79_0
    0xb7e: vb7e(0x1) = CONST 
    0xb80: vb80(0xa0) = CONST 
    0xb82: vb82(0x2) = CONST 
    0xb84: vb84(0x10000000000000000000000000000000000000000) = EXP vb82(0x2), vb80(0xa0)
    0xb85: vb85(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb84(0x10000000000000000000000000000000000000000), vb7e(0x1)
    0xb86: vb86 = CALLER 
    0xb87: vb87 = AND vb86, vb85(0xffffffffffffffffffffffffffffffffffffffff)
    0xb88: vb88(0x0) = CONST 
    0xb8c: MSTORE vb88(0x0), vb87
    0xb8d: vb8d(0x2) = CONST 
    0xb8f: vb8f(0x20) = CONST 
    0xb91: MSTORE vb8f(0x20), vb8d(0x2)
    0xb92: vb92(0x40) = CONST 
    0xb95: vb95 = SHA3 vb88(0x0), vb92(0x40)
    0xb96: vb96 = SLOAD vb95
    0xb97: vb97(0xba2) = CONST 
    0xb9b: vb9b(0x3e8) = CONST 
    0xb9e: vb9e(0x131b) = CONST 
    0xba1: vba1_0 = CALLPRIVATE vb9e(0x131b), vb9b(0x3e8), vb96, vb97(0xba2)

    Begin block 0xba2
    prev=[0xb7a], succ=[0xb56a]
    =================================
    0xba3: vba3(0x1) = CONST 
    0xba5: vba5(0xa0) = CONST 
    0xba7: vba7(0x2) = CONST 
    0xba9: vba9(0x10000000000000000000000000000000000000000) = EXP vba7(0x2), vba5(0xa0)
    0xbaa: vbaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba9(0x10000000000000000000000000000000000000000), vba3(0x1)
    0xbab: vbab = CALLER 
    0xbac: vbac = AND vbab, vbaa(0xffffffffffffffffffffffffffffffffffffffff)
    0xbad: vbad(0x0) = CONST 
    0xbb1: MSTORE vbad(0x0), vbac
    0xbb2: vbb2(0x2) = CONST 
    0xbb4: vbb4(0x20) = CONST 
    0xbb6: MSTORE vbb4(0x20), vbb2(0x2)
    0xbb7: vbb7(0x40) = CONST 
    0xbba: vbba = SHA3 vbad(0x0), vbb7(0x40)
    0xbbb: SSTORE vbba, vba1_0
    0xbbe: JUMP v399(0xb56a)

    Begin block 0xb56a
    prev=[0xba2], succ=[]
    =================================
    0xb56b: STOP 

}

function getMyLandMultiplier()() public {
    Begin block 0x3a0
    prev=[], succ=[0x3a7, 0x3ab]
    =================================
    0x3a1: v3a1 = CALLVALUE 
    0x3a2: v3a2 = ISZERO v3a1
    0x3a3: v3a3(0x3ab) = CONST 
    0x3a6: JUMPI v3a3(0x3ab), v3a2

    Begin block 0x3a7
    prev=[0x3a0], succ=[]
    =================================
    0x3a7: v3a7(0x0) = CONST 
    0x3aa: REVERT v3a7(0x0), v3a7(0x0)

    Begin block 0x3ab
    prev=[0x3a0], succ=[0xbbf]
    =================================
    0x3ac: v3ac(0xb58b) = CONST 
    0x3af: v3af(0xbbf) = CONST 
    0x3b2: JUMP v3af(0xbbf)

    Begin block 0xbbf
    prev=[0x3ab], succ=[0xb58b]
    =================================
    0xbc0: vbc0(0x1) = CONST 
    0xbc2: vbc2(0xa0) = CONST 
    0xbc4: vbc4(0x2) = CONST 
    0xbc6: vbc6(0x10000000000000000000000000000000000000000) = EXP vbc4(0x2), vbc2(0xa0)
    0xbc7: vbc7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc6(0x10000000000000000000000000000000000000000), vbc0(0x1)
    0xbc8: vbc8 = CALLER 
    0xbc9: vbc9 = AND vbc8, vbc7(0xffffffffffffffffffffffffffffffffffffffff)
    0xbca: vbca(0x0) = CONST 
    0xbce: MSTORE vbca(0x0), vbc9
    0xbcf: vbcf(0x7) = CONST 
    0xbd1: vbd1(0x20) = CONST 
    0xbd3: MSTORE vbd1(0x20), vbcf(0x7)
    0xbd4: vbd4(0x40) = CONST 
    0xbd7: vbd7 = SHA3 vbca(0x0), vbd4(0x40)
    0xbd8: vbd8 = SLOAD vbd7
    0xbda: JUMP v3ac(0xb58b)

    Begin block 0xb58b
    prev=[0xbbf], succ=[]
    =================================
    0xb58c: vb58c(0x40) = CONST 
    0xb58e: vb58e = MLOAD vb58c(0x40)
    0xb591: MSTORE vb58e, vbd8
    0xb592: vb592(0x20) = CONST 
    0xb594: vb594 = ADD vb592(0x20), vb58e
    0xb595: vb595(0x40) = CONST 
    0xb597: vb597 = MLOAD vb595(0x40)
    0xb59a: vb59a = SUB vb594, vb597
    0xb59c: RETURN vb597, vb59a

}

function lastHarvest(address)() public {
    Begin block 0x3b3
    prev=[], succ=[0x3ba, 0x3be]
    =================================
    0x3b4: v3b4 = CALLVALUE 
    0x3b5: v3b5 = ISZERO v3b4
    0x3b6: v3b6(0x3be) = CONST 
    0x3b9: JUMPI v3b6(0x3be), v3b5

    Begin block 0x3ba
    prev=[0x3b3], succ=[]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bd: REVERT v3ba(0x0), v3ba(0x0)

    Begin block 0x3be
    prev=[0x3b3], succ=[0xbdb]
    =================================
    0x3bf: v3bf(0xb5bc) = CONST 
    0x3c2: v3c2(0x1) = CONST 
    0x3c4: v3c4(0xa0) = CONST 
    0x3c6: v3c6(0x2) = CONST 
    0x3c8: v3c8(0x10000000000000000000000000000000000000000) = EXP v3c6(0x2), v3c4(0xa0)
    0x3c9: v3c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c8(0x10000000000000000000000000000000000000000), v3c2(0x1)
    0x3ca: v3ca(0x4) = CONST 
    0x3cc: v3cc = CALLDATALOAD v3ca(0x4)
    0x3cd: v3cd = AND v3cc, v3c9(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ce: v3ce(0xbdb) = CONST 
    0x3d1: JUMP v3ce(0xbdb)

    Begin block 0xbdb
    prev=[0x3be], succ=[0xb5bc]
    =================================
    0xbdc: vbdc(0x4) = CONST 
    0xbde: vbde(0x20) = CONST 
    0xbe0: MSTORE vbde(0x20), vbdc(0x4)
    0xbe1: vbe1(0x0) = CONST 
    0xbe5: MSTORE vbe1(0x0), v3cd
    0xbe6: vbe6(0x40) = CONST 
    0xbe9: vbe9 = SHA3 vbe1(0x0), vbe6(0x40)
    0xbea: vbea = SLOAD vbe9
    0xbec: JUMP v3bf(0xb5bc)

    Begin block 0xb5bc
    prev=[0xbdb], succ=[]
    =================================
    0xb5bd: vb5bd(0x40) = CONST 
    0xb5bf: vb5bf = MLOAD vb5bd(0x40)
    0xb5c2: MSTORE vb5bf, vbea
    0xb5c3: vb5c3(0x20) = CONST 
    0xb5c5: vb5c5 = ADD vb5c3(0x20), vb5bf
    0xb5c6: vb5c6(0x40) = CONST 
    0xb5c8: vb5c8 = MLOAD vb5c6(0x40)
    0xb5cb: vb5cb = SUB vb5c5, vb5c8
    0xb5cd: RETURN vb5c8, vb5cb

}

function vineyardVines(address)() public {
    Begin block 0x3d2
    prev=[], succ=[0x3d9, 0x3dd]
    =================================
    0x3d3: v3d3 = CALLVALUE 
    0x3d4: v3d4 = ISZERO v3d3
    0x3d5: v3d5(0x3dd) = CONST 
    0x3d8: JUMPI v3d5(0x3dd), v3d4

    Begin block 0x3d9
    prev=[0x3d2], succ=[]
    =================================
    0x3d9: v3d9(0x0) = CONST 
    0x3dc: REVERT v3d9(0x0), v3d9(0x0)

    Begin block 0x3dd
    prev=[0x3d2], succ=[0xbed]
    =================================
    0x3de: v3de(0xb5ed) = CONST 
    0x3e1: v3e1(0x1) = CONST 
    0x3e3: v3e3(0xa0) = CONST 
    0x3e5: v3e5(0x2) = CONST 
    0x3e7: v3e7(0x10000000000000000000000000000000000000000) = EXP v3e5(0x2), v3e3(0xa0)
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e7(0x10000000000000000000000000000000000000000), v3e1(0x1)
    0x3e9: v3e9(0x4) = CONST 
    0x3eb: v3eb = CALLDATALOAD v3e9(0x4)
    0x3ec: v3ec = AND v3eb, v3e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ed: v3ed(0xbed) = CONST 
    0x3f0: JUMP v3ed(0xbed)

    Begin block 0xbed
    prev=[0x3dd], succ=[0xb5ed]
    =================================
    0xbee: vbee(0x2) = CONST 
    0xbf0: vbf0(0x20) = CONST 
    0xbf2: MSTORE vbf0(0x20), vbee(0x2)
    0xbf3: vbf3(0x0) = CONST 
    0xbf7: MSTORE vbf3(0x0), v3ec
    0xbf8: vbf8(0x40) = CONST 
    0xbfb: vbfb = SHA3 vbf3(0x0), vbf8(0x40)
    0xbfc: vbfc = SLOAD vbfb
    0xbfe: JUMP v3de(0xb5ed)

    Begin block 0xb5ed
    prev=[0xbed], succ=[]
    =================================
    0xb5ee: vb5ee(0x40) = CONST 
    0xb5f0: vb5f0 = MLOAD vb5ee(0x40)
    0xb5f3: MSTORE vb5f0, vbfc
    0xb5f4: vb5f4(0x20) = CONST 
    0xb5f6: vb5f6 = ADD vb5f4(0x20), vb5f0
    0xb5f7: vb5f7(0x40) = CONST 
    0xb5f9: vb5f9 = MLOAD vb5f7(0x40)
    0xb5fc: vb5fc = SUB vb5f6, vb5f9
    0xb5fe: RETURN vb5f9, vb5fc

}

function produceWine()() public {
    Begin block 0x3f1
    prev=[], succ=[0x3f8, 0x3fc]
    =================================
    0x3f2: v3f2 = CALLVALUE 
    0x3f3: v3f3 = ISZERO v3f2
    0x3f4: v3f4(0x3fc) = CONST 
    0x3f7: JUMPI v3f4(0x3fc), v3f3

    Begin block 0x3f8
    prev=[0x3f1], succ=[]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fb: REVERT v3f8(0x0), v3f8(0x0)

    Begin block 0x3fc
    prev=[0x3f1], succ=[0xbff]
    =================================
    0x3fd: v3fd(0xb61e) = CONST 
    0x400: v400(0xbff) = CONST 
    0x403: JUMP v400(0xbff)

    Begin block 0xbff
    prev=[0x3fc], succ=[0xc0f, 0xc13]
    =================================
    0xc00: vc00(0x0) = CONST 
    0xc03: vc03 = SLOAD vc00(0x0)
    0xc06: vc06(0xff) = CONST 
    0xc08: vc08 = AND vc06(0xff), vc03
    0xc09: vc09 = ISZERO vc08
    0xc0a: vc0a = ISZERO vc09
    0xc0b: vc0b(0xc13) = CONST 
    0xc0e: JUMPI vc0b(0xc13), vc0a

    Begin block 0xc0f
    prev=[0xbff], succ=[]
    =================================
    0xc0f: vc0f(0x0) = CONST 
    0xc12: REVERT vc0f(0x0), vc0f(0x0)

    Begin block 0xc13
    prev=[0xbff], succ=[0xc1b]
    =================================
    0xc14: vc14(0xc1b) = CONST 
    0xc17: vc17(0x601) = CONST 
    0xc1a: vc1a_0 = CALLPRIVATE vc17(0x601), vc14(0xc1b)

    Begin block 0xc1b
    prev=[0xc13], succ=[0xc46]
    =================================
    0xc1c: vc1c(0x1) = CONST 
    0xc1e: vc1e(0xa0) = CONST 
    0xc20: vc20(0x2) = CONST 
    0xc22: vc22(0x10000000000000000000000000000000000000000) = EXP vc20(0x2), vc1e(0xa0)
    0xc23: vc23(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc22(0x10000000000000000000000000000000000000000), vc1c(0x1)
    0xc24: vc24 = CALLER 
    0xc25: vc25 = AND vc24, vc23(0xffffffffffffffffffffffffffffffffffffffff)
    0xc26: vc26(0x0) = CONST 
    0xc2a: MSTORE vc26(0x0), vc25
    0xc2b: vc2b(0xa) = CONST 
    0xc2d: vc2d(0x20) = CONST 
    0xc2f: MSTORE vc2d(0x20), vc2b(0xa)
    0xc30: vc30(0x40) = CONST 
    0xc33: vc33 = SHA3 vc26(0x0), vc30(0x40)
    0xc34: vc34 = SLOAD vc33
    0xc38: vc38(0xc4e) = CONST 
    0xc3c: vc3c(0xc46) = CONST 
    0xc42: vc42(0x12f0) = CONST 
    0xc45: vc45_0 = CALLPRIVATE vc42(0x12f0), vc34, vc1a_0, vc3c(0xc46)

    Begin block 0xc46
    prev=[0xc1b], succ=[0xc4e]
    =================================
    0xc47: vc47(0xc) = CONST 
    0xc49: vc49 = SLOAD vc47(0xc)
    0xc4a: vc4a(0x12d9) = CONST 
    0xc4d: vc4d_0 = CALLPRIVATE vc4a(0x12d9), vc49, vc45_0, vc38(0xc4e)

    Begin block 0xc4e
    prev=[0xc46], succ=[0xc88]
    =================================
    0xc4f: vc4f(0x1) = CONST 
    0xc51: vc51(0xa0) = CONST 
    0xc53: vc53(0x2) = CONST 
    0xc55: vc55(0x10000000000000000000000000000000000000000) = EXP vc53(0x2), vc51(0xa0)
    0xc56: vc56(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc55(0x10000000000000000000000000000000000000000), vc4f(0x1)
    0xc57: vc57 = CALLER 
    0xc58: vc58 = AND vc57, vc56(0xffffffffffffffffffffffffffffffffffffffff)
    0xc59: vc59(0x0) = CONST 
    0xc5d: MSTORE vc59(0x0), vc58
    0xc5e: vc5e(0x3) = CONST 
    0xc60: vc60(0x20) = CONST 
    0xc64: MSTORE vc60(0x20), vc5e(0x3)
    0xc65: vc65(0x40) = CONST 
    0xc69: vc69 = SHA3 vc59(0x0), vc65(0x40)
    0xc6c: SSTORE vc69, vc59(0x0)
    0xc6d: vc6d(0x4) = CONST 
    0xc71: MSTORE vc60(0x20), vc6d(0x4)
    0xc73: vc73 = SHA3 vc59(0x0), vc65(0x40)
    0xc74: vc74 = TIMESTAMP 
    0xc76: SSTORE vc73, vc74
    0xc79: vc79(0xc90) = CONST 
    0xc7c: vc7c(0xc88) = CONST 
    0xc7f: vc7f(0xd2f00) = CONST 
    0xc84: vc84(0x12f0) = CONST 
    0xc87: vc87_0 = CALLPRIVATE vc84(0x12f0), vc4d_0, vc7f(0xd2f00), vc7c(0xc88)

    Begin block 0xc88
    prev=[0xc4e], succ=[0xc90]
    =================================
    0xc89: vc89(0xc) = CONST 
    0xc8b: vc8b = SLOAD vc89(0xc)
    0xc8c: vc8c(0x12bf) = CONST 
    0xc8f: vc8f_0 = CALLPRIVATE vc8c(0x12bf), vc8b, vc87_0, vc79(0xc90)

    Begin block 0xc90
    prev=[0xc88], succ=[0xcb6]
    =================================
    0xc91: vc91(0xc) = CONST 
    0xc93: SSTORE vc91(0xc), vc8f_0
    0xc94: vc94(0x1) = CONST 
    0xc96: vc96(0xa0) = CONST 
    0xc98: vc98(0x2) = CONST 
    0xc9a: vc9a(0x10000000000000000000000000000000000000000) = EXP vc98(0x2), vc96(0xa0)
    0xc9b: vc9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9a(0x10000000000000000000000000000000000000000), vc94(0x1)
    0xc9c: vc9c = CALLER 
    0xc9d: vc9d = AND vc9c, vc9b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc9e: vc9e(0x0) = CONST 
    0xca2: MSTORE vc9e(0x0), vc9d
    0xca3: vca3(0x9) = CONST 
    0xca5: vca5(0x20) = CONST 
    0xca7: MSTORE vca5(0x20), vca3(0x9)
    0xca8: vca8(0x40) = CONST 
    0xcab: vcab = SHA3 vc9e(0x0), vca8(0x40)
    0xcac: vcac = SLOAD vcab
    0xcad: vcad(0xcb6) = CONST 
    0xcb2: vcb2(0x12bf) = CONST 
    0xcb5: vcb5_0 = CALLPRIVATE vcb2(0x12bf), vc4d_0, vcac, vcad(0xcb6)

    Begin block 0xcb6
    prev=[0xc90], succ=[0xb61e]
    =================================
    0xcb7: vcb7(0x1) = CONST 
    0xcb9: vcb9(0xa0) = CONST 
    0xcbb: vcbb(0x2) = CONST 
    0xcbd: vcbd(0x10000000000000000000000000000000000000000) = EXP vcbb(0x2), vcb9(0xa0)
    0xcbe: vcbe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcbd(0x10000000000000000000000000000000000000000), vcb7(0x1)
    0xcbf: vcbf = CALLER 
    0xcc0: vcc0 = AND vcbf, vcbe(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc1: vcc1(0x0) = CONST 
    0xcc5: MSTORE vcc1(0x0), vcc0
    0xcc6: vcc6(0x9) = CONST 
    0xcc8: vcc8(0x20) = CONST 
    0xcca: MSTORE vcc8(0x20), vcc6(0x9)
    0xccb: vccb(0x40) = CONST 
    0xcce: vcce = SHA3 vcc1(0x0), vccb(0x40)
    0xccf: SSTORE vcce, vcb5_0
    0xcd2: JUMP v3fd(0xb61e)

    Begin block 0xb61e
    prev=[0xcb6], succ=[]
    =================================
    0xb61f: STOP 

}

function LAND_ADDRESS()() public {
    Begin block 0x404
    prev=[], succ=[0x40b, 0x40f]
    =================================
    0x405: v405 = CALLVALUE 
    0x406: v406 = ISZERO v405
    0x407: v407(0x40f) = CONST 
    0x40a: JUMPI v407(0x40f), v406

    Begin block 0x40b
    prev=[0x404], succ=[]
    =================================
    0x40b: v40b(0x0) = CONST 
    0x40e: REVERT v40b(0x0), v40b(0x0)

    Begin block 0x40f
    prev=[0x404], succ=[0xcd3]
    =================================
    0x410: v410(0xb63f) = CONST 
    0x413: v413(0xcd3) = CONST 
    0x416: JUMP v413(0xcd3)

    Begin block 0xcd3
    prev=[0x40f], succ=[0xb63f]
    =================================
    0xcd4: vcd4(0x2c1e693ccc537c8c98c73fac0262cd7e18a3ad60) = CONST 
    0xcea: JUMP v410(0xb63f)

    Begin block 0xb63f
    prev=[0xcd3], succ=[]
    =================================
    0xb640: vb640(0x40) = CONST 
    0xb642: vb642 = MLOAD vb640(0x40)
    0xb643: vb643(0x1) = CONST 
    0xb645: vb645(0xa0) = CONST 
    0xb647: vb647(0x2) = CONST 
    0xb649: vb649(0x10000000000000000000000000000000000000000) = EXP vb647(0x2), vb645(0xa0)
    0xb64a: vb64a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb649(0x10000000000000000000000000000000000000000), vb643(0x1)
    0xb64d: vb64d = AND vcd4(0x2c1e693ccc537c8c98c73fac0262cd7e18a3ad60), vb64a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb64f: MSTORE vb642, vb64d
    0xb650: vb650(0x20) = CONST 
    0xb652: vb652 = ADD vb650(0x20), vb642
    0xb653: vb653(0x40) = CONST 
    0xb655: vb655 = MLOAD vb653(0x40)
    0xb658: vb658 = SUB vb652, vb655
    0xb65a: RETURN vb655, vb658

}

function grapesToProduceBottle()() public {
    Begin block 0x417
    prev=[], succ=[0x41e, 0x422]
    =================================
    0x418: v418 = CALLVALUE 
    0x419: v419 = ISZERO v418
    0x41a: v41a(0x422) = CONST 
    0x41d: JUMPI v41a(0x422), v419

    Begin block 0x41e
    prev=[0x417], succ=[]
    =================================
    0x41e: v41e(0x0) = CONST 
    0x421: REVERT v41e(0x0), v41e(0x0)

    Begin block 0x422
    prev=[0x417], succ=[0xceb]
    =================================
    0x423: v423(0xb67a) = CONST 
    0x426: v426(0xceb) = CONST 
    0x429: JUMP v426(0xceb)

    Begin block 0xceb
    prev=[0x422], succ=[0xb67a]
    =================================
    0xcec: vcec(0xc) = CONST 
    0xcee: vcee = SLOAD vcec(0xc)
    0xcf0: JUMP v423(0xb67a)

    Begin block 0xb67a
    prev=[0xceb], succ=[]
    =================================
    0xb67b: vb67b(0x40) = CONST 
    0xb67d: vb67d = MLOAD vb67b(0x40)
    0xb680: MSTORE vb67d, vcee
    0xb681: vb681(0x20) = CONST 
    0xb683: vb683 = ADD vb681(0x20), vb67d
    0xb684: vb684(0x40) = CONST 
    0xb686: vb686 = MLOAD vb684(0x40)
    0xb689: vb689 = SUB vb683, vb686
    0xb68b: RETURN vb686, vb689

}

function calculateGrapeBuySimple(uint256)() public {
    Begin block 0x42a
    prev=[], succ=[0x431, 0x435]
    =================================
    0x42b: v42b = CALLVALUE 
    0x42c: v42c = ISZERO v42b
    0x42d: v42d(0x435) = CONST 
    0x430: JUMPI v42d(0x435), v42c

    Begin block 0x431
    prev=[0x42a], succ=[]
    =================================
    0x431: v431(0x0) = CONST 
    0x434: REVERT v431(0x0), v431(0x0)

    Begin block 0x435
    prev=[0x42a], succ=[0xb6ab]
    =================================
    0x436: v436(0xb6ab) = CONST 
    0x439: v439(0x4) = CONST 
    0x43b: v43b = CALLDATALOAD v439(0x4)
    0x43c: v43c(0xcf1) = CONST 
    0x43f: v43f_0 = CALLPRIVATE v43c(0xcf1), v43b, v436(0xb6ab)

    Begin block 0xb6ab
    prev=[0x435], succ=[]
    =================================
    0xb6ac: vb6ac(0x40) = CONST 
    0xb6ae: vb6ae = MLOAD vb6ac(0x40)
    0xb6b1: MSTORE vb6ae, v43f_0
    0xb6b2: vb6b2(0x20) = CONST 
    0xb6b4: vb6b4 = ADD vb6b2(0x20), vb6ae
    0xb6b5: vb6b5(0x40) = CONST 
    0xb6b7: vb6b7 = MLOAD vb6b5(0x40)
    0xb6ba: vb6ba = SUB vb6b4, vb6b7
    0xb6bc: RETURN vb6b7, vb6ba

}

function setLandProductionMultiplierCCUser(bytes32,address)() public {
    Begin block 0x440
    prev=[], succ=[0x447, 0x44b]
    =================================
    0x441: v441 = CALLVALUE 
    0x442: v442 = ISZERO v441
    0x443: v443(0x44b) = CONST 
    0x446: JUMPI v443(0x44b), v442

    Begin block 0x447
    prev=[0x440], succ=[]
    =================================
    0x447: v447(0x0) = CONST 
    0x44a: REVERT v447(0x0), v447(0x0)

    Begin block 0x44b
    prev=[0x440], succ=[0xd07]
    =================================
    0x44c: v44c(0xb6dc) = CONST 
    0x44f: v44f(0x4) = CONST 
    0x451: v451 = CALLDATALOAD v44f(0x4)
    0x452: v452(0x1) = CONST 
    0x454: v454(0xa0) = CONST 
    0x456: v456(0x2) = CONST 
    0x458: v458(0x10000000000000000000000000000000000000000) = EXP v456(0x2), v454(0xa0)
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = SUB v458(0x10000000000000000000000000000000000000000), v452(0x1)
    0x45a: v45a(0x24) = CONST 
    0x45c: v45c = CALLDATALOAD v45a(0x24)
    0x45d: v45d = AND v45c, v459(0xffffffffffffffffffffffffffffffffffffffff)
    0x45e: v45e(0xd07) = CONST 
    0x461: JUMP v45e(0xd07)

    Begin block 0xd07
    prev=[0x44b], succ=[0xd23, 0xd27]
    =================================
    0xd08: vd08(0x0) = CONST 
    0xd0a: vd0a = SLOAD vd08(0x0)
    0xd0b: vd0b = CALLER 
    0xd0c: vd0c(0x1) = CONST 
    0xd0e: vd0e(0xa0) = CONST 
    0xd10: vd10(0x2) = CONST 
    0xd12: vd12(0x10000000000000000000000000000000000000000) = EXP vd10(0x2), vd0e(0xa0)
    0xd13: vd13(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd12(0x10000000000000000000000000000000000000000), vd0c(0x1)
    0xd16: vd16 = AND vd13(0xffffffffffffffffffffffffffffffffffffffff), vd0b
    0xd17: vd17(0x100) = CONST 
    0xd1c: vd1c = DIV vd0a, vd17(0x100)
    0xd1d: vd1d = AND vd1c, vd13(0xffffffffffffffffffffffffffffffffffffffff)
    0xd1e: vd1e = EQ vd1d, vd16
    0xd1f: vd1f(0xd27) = CONST 
    0xd22: JUMPI vd1f(0xd27), vd1e

    Begin block 0xd23
    prev=[0xd07], succ=[]
    =================================
    0xd23: vd23(0x0) = CONST 
    0xd26: REVERT vd23(0x0), vd23(0x0)

    Begin block 0xd27
    prev=[0xd07], succ=[0xd7f, 0xd83]
    =================================
    0xd28: vd28(0xd) = CONST 
    0xd2a: vd2a = SLOAD vd28(0xd)
    0xd2b: vd2b(0xe4d) = CONST 
    0xd2f: vd2f(0x1) = CONST 
    0xd32: vd32(0xbb96) = CONST 
    0xd36: vd36(0x1) = CONST 
    0xd38: vd38(0xa0) = CONST 
    0xd3a: vd3a(0x2) = CONST 
    0xd3c: vd3c(0x10000000000000000000000000000000000000000) = EXP vd3a(0x2), vd38(0xa0)
    0xd3d: vd3d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd3c(0x10000000000000000000000000000000000000000), vd36(0x1)
    0xd3e: vd3e = AND vd3d(0xffffffffffffffffffffffffffffffffffffffff), vd2a
    0xd3f: vd3f(0xaf259886) = CONST 
    0xd45: vd45(0x0) = CONST 
    0xd47: vd47(0x40) = CONST 
    0xd49: vd49 = MLOAD vd47(0x40)
    0xd4a: vd4a(0x20) = CONST 
    0xd4c: vd4c = ADD vd4a(0x20), vd49
    0xd4d: MSTORE vd4c, vd45(0x0)
    0xd4e: vd4e(0x40) = CONST 
    0xd50: vd50 = MLOAD vd4e(0x40)
    0xd51: vd51(0xe0) = CONST 
    0xd53: vd53(0x2) = CONST 
    0xd55: vd55(0x100000000000000000000000000000000000000000000000000000000) = EXP vd53(0x2), vd51(0xe0)
    0xd56: vd56(0xffffffff) = CONST 
    0xd5c: vd5c(0xaf259886) = AND vd3f(0xaf259886), vd56(0xffffffff)
    0xd5d: vd5d(0xaf25988600000000000000000000000000000000000000000000000000000000) = MUL vd5c(0xaf259886), vd55(0x100000000000000000000000000000000000000000000000000000000)
    0xd5f: MSTORE vd50, vd5d(0xaf25988600000000000000000000000000000000000000000000000000000000)
    0xd60: vd60(0x4) = CONST 
    0xd63: vd63 = ADD vd50, vd60(0x4)
    0xd67: MSTORE vd63, v451
    0xd68: vd68(0x24) = CONST 
    0xd6a: vd6a = ADD vd68(0x24), vd50
    0xd6b: vd6b(0x20) = CONST 
    0xd6d: vd6d(0x40) = CONST 
    0xd6f: vd6f = MLOAD vd6d(0x40)
    0xd72: vd72 = SUB vd6a, vd6f
    0xd74: vd74(0x0) = CONST 
    0xd78: vd78 = EXTCODESIZE vd3e
    0xd79: vd79 = ISZERO vd78
    0xd7a: vd7a = ISZERO vd79
    0xd7b: vd7b(0xd83) = CONST 
    0xd7e: JUMPI vd7b(0xd83), vd7a

    Begin block 0xd7f
    prev=[0xd27], succ=[]
    =================================
    0xd7f: vd7f(0x0) = CONST 
    0xd82: REVERT vd7f(0x0), vd7f(0x0)

    Begin block 0xd83
    prev=[0xd27], succ=[0xd90, 0xd94]
    =================================
    0xd84: vd84(0x2c6) = CONST 
    0xd87: vd87 = GAS 
    0xd88: vd88 = SUB vd87, vd84(0x2c6)
    0xd89: vd89 = CALL vd88, vd3e, vd74(0x0), vd6f, vd72, vd6f, vd6b(0x20)
    0xd8a: vd8a = ISZERO vd89
    0xd8b: vd8b = ISZERO vd8a
    0xd8c: vd8c(0xd94) = CONST 
    0xd8f: JUMPI vd8c(0xd94), vd8b

    Begin block 0xd90
    prev=[0xd83], succ=[]
    =================================
    0xd90: vd90(0x0) = CONST 
    0xd93: REVERT vd90(0x0), vd90(0x0)

    Begin block 0xd94
    prev=[0xd83], succ=[0xdf4, 0x9170x440]
    =================================
    0xd98: vd98(0x40) = CONST 
    0xd9a: vd9a = MLOAD vd98(0x40)
    0xd9c: vd9c = MLOAD vd9a
    0xd9d: vd9d(0xd) = CONST 
    0xd9f: vd9f = SLOAD vd9d(0xd)
    0xda3: vda3(0xbbba) = CONST 
    0xda7: vda7(0xdf8) = CONST 
    0xdab: vdab(0x1) = CONST 
    0xdad: vdad(0xa0) = CONST 
    0xdaf: vdaf(0x2) = CONST 
    0xdb1: vdb1(0x10000000000000000000000000000000000000000) = EXP vdaf(0x2), vdad(0xa0)
    0xdb2: vdb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb1(0x10000000000000000000000000000000000000000), vdab(0x1)
    0xdb3: vdb3 = AND vdb2(0xffffffffffffffffffffffffffffffffffffffff), vd9f
    0xdb4: vdb4(0xd73478f8) = CONST 
    0xdba: vdba(0x0) = CONST 
    0xdbc: vdbc(0x40) = CONST 
    0xdbe: vdbe = MLOAD vdbc(0x40)
    0xdbf: vdbf(0x20) = CONST 
    0xdc1: vdc1 = ADD vdbf(0x20), vdbe
    0xdc2: MSTORE vdc1, vdba(0x0)
    0xdc3: vdc3(0x40) = CONST 
    0xdc5: vdc5 = MLOAD vdc3(0x40)
    0xdc6: vdc6(0xe0) = CONST 
    0xdc8: vdc8(0x2) = CONST 
    0xdca: vdca(0x100000000000000000000000000000000000000000000000000000000) = EXP vdc8(0x2), vdc6(0xe0)
    0xdcb: vdcb(0xffffffff) = CONST 
    0xdd1: vdd1(0xd73478f8) = AND vdb4(0xd73478f8), vdcb(0xffffffff)
    0xdd2: vdd2(0xd73478f800000000000000000000000000000000000000000000000000000000) = MUL vdd1(0xd73478f8), vdca(0x100000000000000000000000000000000000000000000000000000000)
    0xdd4: MSTORE vdc5, vdd2(0xd73478f800000000000000000000000000000000000000000000000000000000)
    0xdd5: vdd5(0x4) = CONST 
    0xdd8: vdd8 = ADD vdc5, vdd5(0x4)
    0xddc: MSTORE vdd8, v451
    0xddd: vddd(0x24) = CONST 
    0xddf: vddf = ADD vddd(0x24), vdc5
    0xde0: vde0(0x20) = CONST 
    0xde2: vde2(0x40) = CONST 
    0xde4: vde4 = MLOAD vde2(0x40)
    0xde7: vde7 = SUB vddf, vde4
    0xde9: vde9(0x0) = CONST 
    0xded: vded = EXTCODESIZE vdb3
    0xdee: vdee = ISZERO vded
    0xdef: vdef = ISZERO vdee
    0xdf0: vdf0(0x917) = CONST 
    0xdf3: JUMPI vdf0(0x917), vdef

    Begin block 0xdf4
    prev=[0xd94], succ=[]
    =================================
    0xdf4: vdf4(0x0) = CONST 
    0xdf7: REVERT vdf4(0x0), vdf4(0x0)

    Begin block 0x9170x440
    prev=[0xd94], succ=[0x9280x440, 0x9240x440]
    =================================
    0x9180x440: v440918(0x2c6) = CONST 
    0x91b0x440: v44091b = GAS 
    0x91c0x440: v44091c = SUB v44091b, v440918(0x2c6)
    0x91d0x440: v44091d = CALL v44091c, vdb3, vde9(0x0), vde4, vde7, vde4, vde0(0x20)
    0x91e0x440: v44091e = ISZERO v44091d
    0x91f0x440: v44091f = ISZERO v44091e
    0x9200x440: v440920(0x928) = CONST 
    0x9230x440: JUMPI v440920(0x928), v44091f

    Begin block 0x9280x440
    prev=[0x9170x440], succ=[0x12f00x440]
    =================================
    0x92c0x440: v44092c(0x40) = CONST 
    0x92e0x440: v44092e = MLOAD v44092c(0x40)
    0x9300x440: v440930 = MLOAD v44092e
    0x9330x440: v440933(0x3) = CONST 
    0x9350x440: v440935(0x12f0) = CONST 
    0x9380x440: JUMP v440935(0x12f0)

    Begin block 0x12f00x440
    prev=[0x9280x440, 0x9a70x440], succ=[0x13030x440, 0x12fb0x440]
    =================================
    0x12f00x440_0x1: v12f0440_1 = PHI v440930, v4409af
    0x12f10x440: v44012f1(0x0) = CONST 
    0x12f50x440: v44012f5 = ISZERO v12f0440_1
    0x12f60x440: v44012f6 = ISZERO v44012f5
    0x12f70x440: v44012f7(0x1303) = CONST 
    0x12fa0x440: JUMPI v44012f7(0x1303), v44012f6

    Begin block 0x13030x440
    prev=[0x12f00x440], succ=[0x13120x440, 0x13130x440]
    =================================
    0x13030x440_0x2: v1303440_2 = PHI v440933(0x3), v4409b2(0x9)
    0x13030x440_0x3: v1303440_3 = PHI v440930, v4409af
    0x13070x440: v4401307 = MUL v1303440_2, v1303440_3
    0x130c0x440: v440130c = ISZERO v1303440_3
    0x130d0x440: v440130d = ISZERO v440130c
    0x130e0x440: v440130e(0x1313) = CONST 
    0x13110x440: JUMPI v440130e(0x1313), v440130d

    Begin block 0x13120x440
    prev=[0x13030x440], succ=[]
    =================================
    0x13120x440: THROW 

    Begin block 0x13130x440
    prev=[0x13030x440], succ=[0x103440x440, 0x131a0x440]
    =================================
    0x13130x440_0x1: v1313440_1 = PHI v440930, v4409af
    0x13130x440_0x2: v1313440_2 = PHI v440933(0x3), v4409b2(0x9)
    0x13140x440: v4401314 = DIV v4401307, v1313440_1
    0x13150x440: v4401315 = EQ v4401314, v1313440_2
    0x13160x440: v4401316(0x10344) = CONST 
    0x13190x440: JUMPI v4401316(0x10344), v4401315

    Begin block 0x103440x440
    prev=[0x13130x440], succ=[0x14a3c0x440]
    =================================
    0x149b20x440: v440149b2(0x14a3c) = CONST 
    0x149d20x440: JUMP v440149b2(0x14a3c)

    Begin block 0x14a3c0x440
    prev=[0x103440x440], succ=[0xdf8, 0xbbde]
    =================================
    0x14a3c0x440_0x4: v14a3c440_4 = PHI vda7(0xdf8), vdfc(0xbbde)
    0x14a420x440: JUMP v14a3c440_4

    Begin block 0xdf8
    prev=[0x14a3c0x440, 0x1031e0x440], succ=[0xe49, 0x9960x440]
    =================================
    0xdf8_0x7: vdf8_7 = PHI v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0xdf9: vdf9(0xd) = CONST 
    0xdfb: vdfb = SLOAD vdf9(0xd)
    0xdfc: vdfc(0xbbde) = CONST 
    0xe00: ve00(0x1) = CONST 
    0xe02: ve02(0xa0) = CONST 
    0xe04: ve04(0x2) = CONST 
    0xe06: ve06(0x10000000000000000000000000000000000000000) = EXP ve04(0x2), ve02(0xa0)
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve06(0x10000000000000000000000000000000000000000), ve00(0x1)
    0xe08: ve08 = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe09: ve09(0x476d7c13) = CONST 
    0xe0f: ve0f(0x0) = CONST 
    0xe11: ve11(0x40) = CONST 
    0xe13: ve13 = MLOAD ve11(0x40)
    0xe14: ve14(0x20) = CONST 
    0xe16: ve16 = ADD ve14(0x20), ve13
    0xe17: MSTORE ve16, ve0f(0x0)
    0xe18: ve18(0x40) = CONST 
    0xe1a: ve1a = MLOAD ve18(0x40)
    0xe1b: ve1b(0xe0) = CONST 
    0xe1d: ve1d(0x2) = CONST 
    0xe1f: ve1f(0x100000000000000000000000000000000000000000000000000000000) = EXP ve1d(0x2), ve1b(0xe0)
    0xe20: ve20(0xffffffff) = CONST 
    0xe26: ve26(0x476d7c13) = AND ve09(0x476d7c13), ve20(0xffffffff)
    0xe27: ve27(0x476d7c1300000000000000000000000000000000000000000000000000000000) = MUL ve26(0x476d7c13), ve1f(0x100000000000000000000000000000000000000000000000000000000)
    0xe29: MSTORE ve1a, ve27(0x476d7c1300000000000000000000000000000000000000000000000000000000)
    0xe2a: ve2a(0x4) = CONST 
    0xe2d: ve2d = ADD ve1a, ve2a(0x4)
    0xe31: MSTORE ve2d, vdf8_7
    0xe32: ve32(0x24) = CONST 
    0xe34: ve34 = ADD ve32(0x24), ve1a
    0xe35: ve35(0x20) = CONST 
    0xe37: ve37(0x40) = CONST 
    0xe39: ve39 = MLOAD ve37(0x40)
    0xe3c: ve3c = SUB ve34, ve39
    0xe3e: ve3e(0x0) = CONST 
    0xe42: ve42 = EXTCODESIZE ve08
    0xe43: ve43 = ISZERO ve42
    0xe44: ve44 = ISZERO ve43
    0xe45: ve45(0x996) = CONST 
    0xe48: JUMPI ve45(0x996), ve44

    Begin block 0xe49
    prev=[0xdf8], succ=[]
    =================================
    0xe49: ve49(0x0) = CONST 
    0xe4c: REVERT ve49(0x0), ve49(0x0)

    Begin block 0x9960x440
    prev=[0xdf8], succ=[0x9a30x440, 0x9a70x440]
    =================================
    0x9970x440: v440997(0x2c6) = CONST 
    0x99a0x440: v44099a = GAS 
    0x99b0x440: v44099b = SUB v44099a, v440997(0x2c6)
    0x99c0x440: v44099c = CALL v44099b, ve08, ve3e(0x0), ve39, ve3c, ve39, ve35(0x20)
    0x99d0x440: v44099d = ISZERO v44099c
    0x99e0x440: v44099e = ISZERO v44099d
    0x99f0x440: v44099f(0x9a7) = CONST 
    0x9a20x440: JUMPI v44099f(0x9a7), v44099e

    Begin block 0x9a30x440
    prev=[0x9960x440], succ=[]
    =================================
    0x9a30x440: v4409a3(0x0) = CONST 
    0x9a60x440: REVERT v4409a3(0x0), v4409a3(0x0)

    Begin block 0x9a70x440
    prev=[0x9960x440], succ=[0x12f00x440]
    =================================
    0x9ab0x440: v4409ab(0x40) = CONST 
    0x9ad0x440: v4409ad = MLOAD v4409ab(0x40)
    0x9af0x440: v4409af = MLOAD v4409ad
    0x9b20x440: v4409b2(0x9) = CONST 
    0x9b40x440: v4409b4(0x12f0) = CONST 
    0x9b70x440: JUMP v4409b4(0x12f0)

    Begin block 0xbbde
    prev=[0x14a3c0x440, 0x1031e0x440], succ=[0x12bf0x440]
    =================================
    0xbbdf: vbbdf(0x12bf) = CONST 
    0xbbe2: JUMP vbbdf(0x12bf)

    Begin block 0x12bf0x440
    prev=[0xbbde, 0xbb96, 0xbbba], succ=[0xbc700x440, 0x12cd0x440]
    =================================
    0x12bf0x440_0x0: v12bf440_0 = PHI v4401307, v44012fb(0x0), v44012c4
    0x12bf0x440_0x1: v12bf440_1 = PHI v44c(0xb6dc), v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0x12c00x440: v44012c0(0x0) = CONST 
    0x12c40x440: v44012c4 = ADD v12bf440_0, v12bf440_1
    0x12c70x440: v44012c7 = LT v44012c4, v12bf440_1
    0x12c80x440: v44012c8 = ISZERO v44012c7
    0x12c90x440: v44012c9(0xbc70) = CONST 
    0x12cc0x440: JUMPI v44012c9(0xbc70), v44012c8

    Begin block 0xbc700x440
    prev=[0x12bf0x440], succ=[0x14a620x440]
    =================================
    0x102de0x440: v440102de(0x14a62) = CONST 
    0x102fe0x440: JUMP v440102de(0x14a62)

    Begin block 0x14a620x440
    prev=[0xbc700x440], succ=[0xe4d, 0xbb96, 0xbbba]
    =================================
    0x14a620x440_0x4: v14a62440_4 = PHI v44c(0xb6dc), v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0x14a680x440: JUMP v14a62440_4

    Begin block 0xe4d
    prev=[0x14a620x440], succ=[0xe74]
    =================================
    0xe4d_0x1: ve4d_1 = PHI v44c(0xb6dc), v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0xe4e: ve4e(0x1) = CONST 
    0xe50: ve50(0xa0) = CONST 
    0xe52: ve52(0x2) = CONST 
    0xe54: ve54(0x10000000000000000000000000000000000000000) = EXP ve52(0x2), ve50(0xa0)
    0xe55: ve55(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve54(0x10000000000000000000000000000000000000000), ve4e(0x1)
    0xe57: ve57 = AND ve4d_1, ve55(0xffffffffffffffffffffffffffffffffffffffff)
    0xe58: ve58(0x0) = CONST 
    0xe5c: MSTORE ve58(0x0), ve57
    0xe5d: ve5d(0x7) = CONST 
    0xe5f: ve5f(0x20) = CONST 
    0xe61: MSTORE ve5f(0x20), ve5d(0x7)
    0xe62: ve62(0x40) = CONST 
    0xe65: ve65 = SHA3 ve58(0x0), ve62(0x40)
    0xe68: SSTORE ve65, v44012c4
    0xe69: ve69(0xe74) = CONST 
    0xe6d: ve6d(0x3e8) = CONST 
    0xe70: ve70(0x12f0) = CONST 
    0xe73: ve73_0 = CALLPRIVATE ve70(0x12f0), ve6d(0x3e8), v44012c4, ve69(0xe74)

    Begin block 0xe74
    prev=[0xe4d], succ=[0xb6dc]
    =================================
    0xe74_0x1: ve74_1 = PHI v44c(0xb6dc), v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0xe74_0x3: ve74_3 = PHI v44c(0xb6dc), v451, v45d, vd2b(0xe4d), vd2f(0x1), vd32(0xbb96), vd9c, vda3(0xbbba), v4401307, v44012fb(0x0)
    0xe75: ve75(0x1) = CONST 
    0xe77: ve77(0xa0) = CONST 
    0xe79: ve79(0x2) = CONST 
    0xe7b: ve7b(0x10000000000000000000000000000000000000000) = EXP ve79(0x2), ve77(0xa0)
    0xe7c: ve7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve7b(0x10000000000000000000000000000000000000000), ve75(0x1)
    0xe7f: ve7f = AND ve74_1, ve7c(0xffffffffffffffffffffffffffffffffffffffff)
    0xe80: ve80(0x0) = CONST 
    0xe84: MSTORE ve80(0x0), ve7f
    0xe85: ve85(0x8) = CONST 
    0xe87: ve87(0x20) = CONST 
    0xe89: MSTORE ve87(0x20), ve85(0x8)
    0xe8a: ve8a(0x40) = CONST 
    0xe8d: ve8d = SHA3 ve80(0x0), ve8a(0x40)
    0xe8e: SSTORE ve8d, ve73_0
    0xe90: JUMP ve74_3

    Begin block 0xb6dc
    prev=[0xe74], succ=[]
    =================================
    0xb6dd: STOP 

    Begin block 0xbb96
    prev=[0x14a620x440], succ=[0x12bf0x440]
    =================================
    0xbb97: vbb97(0x12bf) = CONST 
    0xbb9a: JUMP vbb97(0x12bf)

    Begin block 0xbbba
    prev=[0x14a620x440], succ=[0x12bf0x440]
    =================================
    0xbbbb: vbbbb(0x12bf) = CONST 
    0xbbbe: JUMP vbbbb(0x12bf)

    Begin block 0x12cd0x440
    prev=[0x12bf0x440], succ=[]
    =================================
    0x12cd0x440: THROW 

    Begin block 0x131a0x440
    prev=[0x13130x440], succ=[]
    =================================
    0x131a0x440: THROW 

    Begin block 0x12fb0x440
    prev=[0x12f00x440], succ=[0x1031e0x440]
    =================================
    0x12fb0x440: v44012fb(0x0) = CONST 
    0x12ff0x440: v44012ff(0x1031e) = CONST 
    0x13020x440: JUMP v44012ff(0x1031e)

    Begin block 0x1031e0x440
    prev=[0x12fb0x440], succ=[0xdf8, 0xbbde]
    =================================
    0x1031e0x440_0x4: v1031e440_4 = PHI vda7(0xdf8), vdfc(0xbbde)
    0x103240x440: JUMP v1031e440_4

    Begin block 0x9240x440
    prev=[0x9170x440], succ=[]
    =================================
    0x9240x440: v440924(0x0) = CONST 
    0x9270x440: REVERT v440924(0x0), v440924(0x0)

}

function grapesToBuildWinery()() public {
    Begin block 0x462
    prev=[], succ=[0x469, 0x46d]
    =================================
    0x463: v463 = CALLVALUE 
    0x464: v464 = ISZERO v463
    0x465: v465(0x46d) = CONST 
    0x468: JUMPI v465(0x46d), v464

    Begin block 0x469
    prev=[0x462], succ=[]
    =================================
    0x469: v469(0x0) = CONST 
    0x46c: REVERT v469(0x0), v469(0x0)

    Begin block 0x46d
    prev=[0x462], succ=[0xe91]
    =================================
    0x46e: v46e(0xb6fd) = CONST 
    0x471: v471(0xe91) = CONST 
    0x474: JUMP v471(0xe91)

    Begin block 0xe91
    prev=[0x46d], succ=[0xb6fd]
    =================================
    0xe92: ve92(0xb) = CONST 
    0xe94: ve94 = SLOAD ve92(0xb)
    0xe96: JUMP v46e(0xb6fd)

    Begin block 0xb6fd
    prev=[0xe91], succ=[]
    =================================
    0xb6fe: vb6fe(0x40) = CONST 
    0xb700: vb700 = MLOAD vb6fe(0x40)
    0xb703: MSTORE vb700, ve94
    0xb704: vb704(0x20) = CONST 
    0xb706: vb706 = ADD vb704(0x20), vb700
    0xb707: vb707(0x40) = CONST 
    0xb709: vb709 = MLOAD vb707(0x40)
    0xb70c: vb70c = SUB vb706, vb709
    0xb70e: RETURN vb709, vb70c

}

function buyGrapes()() public {
    Begin block 0x475
    prev=[], succ=[0xe97]
    =================================
    0x476: v476(0xb72e) = CONST 
    0x479: v479(0xe97) = CONST 
    0x47c: JUMP v479(0xe97)

    Begin block 0xe97
    prev=[0x475], succ=[0xea5, 0xea9]
    =================================
    0xe98: ve98(0x0) = CONST 
    0xe9b: ve9b = SLOAD ve98(0x0)
    0xe9c: ve9c(0xff) = CONST 
    0xe9e: ve9e = AND ve9c(0xff), ve9b
    0xe9f: ve9f = ISZERO ve9e
    0xea0: vea0 = ISZERO ve9f
    0xea1: vea1(0xea9) = CONST 
    0xea4: JUMPI vea1(0xea9), vea0

    Begin block 0xea5
    prev=[0xe97], succ=[]
    =================================
    0xea5: vea5(0x0) = CONST 
    0xea8: REVERT vea5(0x0), vea5(0x0)

    Begin block 0xea9
    prev=[0xe97], succ=[0xebd]
    =================================
    0xeaa: veaa(0xebd) = CONST 
    0xead: vead = ADDRESS 
    0xeae: veae(0x1) = CONST 
    0xeb0: veb0(0xa0) = CONST 
    0xeb2: veb2(0x2) = CONST 
    0xeb4: veb4(0x10000000000000000000000000000000000000000) = EXP veb2(0x2), veb0(0xa0)
    0xeb5: veb5(0xffffffffffffffffffffffffffffffffffffffff) = SUB veb4(0x10000000000000000000000000000000000000000), veae(0x1)
    0xeb6: veb6 = AND veb5(0xffffffffffffffffffffffffffffffffffffffff), vead
    0xeb7: veb7 = BALANCE veb6
    0xeb8: veb8 = CALLVALUE 
    0xeb9: veb9(0x131b) = CONST 
    0xebc: vebc_0 = CALLPRIVATE veb9(0x131b), veb8, veb7, veaa(0xebd)

    Begin block 0xebd
    prev=[0xea9], succ=[0xec5, 0xec9]
    =================================
    0xebe: vebe = CALLVALUE 
    0xebf: vebf = GT vebe, vebc_0
    0xec0: vec0 = ISZERO vebf
    0xec1: vec1(0xec9) = CONST 
    0xec4: JUMPI vec1(0xec9), vec0

    Begin block 0xec5
    prev=[0xebd], succ=[]
    =================================
    0xec5: vec5(0x0) = CONST 
    0xec8: REVERT vec5(0x0), vec5(0x0)

    Begin block 0xec9
    prev=[0xebd], succ=[0xee1]
    =================================
    0xeca: veca(0xee6) = CONST 
    0xecd: vecd = CALLVALUE 
    0xece: vece(0xee1) = CONST 
    0xed1: ved1 = ADDRESS 
    0xed2: ved2(0x1) = CONST 
    0xed4: ved4(0xa0) = CONST 
    0xed6: ved6(0x2) = CONST 
    0xed8: ved8(0x10000000000000000000000000000000000000000) = EXP ved6(0x2), ved4(0xa0)
    0xed9: ved9(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved8(0x10000000000000000000000000000000000000000), ved2(0x1)
    0xeda: veda = AND ved9(0xffffffffffffffffffffffffffffffffffffffff), ved1
    0xedb: vedb = BALANCE veda
    0xedc: vedc = CALLVALUE 
    0xedd: vedd(0x131b) = CONST 
    0xee0: vee0_0 = CALLPRIVATE vedd(0x131b), vedc, vedb, vece(0xee1)

    Begin block 0xee1
    prev=[0xec9], succ=[0xee6]
    =================================
    0xee2: vee2(0x665) = CONST 
    0xee5: vee5_0 = CALLPRIVATE vee2(0x665), vee0_0, vecd, veca(0xee6)

    Begin block 0xee6
    prev=[0xee1], succ=[0xef5]
    =================================
    0xee9: vee9(0xefa) = CONST 
    0xeed: veed(0xef5) = CONST 
    0xef1: vef1(0xaae) = CONST 
    0xef4: vef4_0 = CALLPRIVATE vef1(0xaae), vee5_0, veed(0xef5)

    Begin block 0xef5
    prev=[0xee6], succ=[0xefa]
    =================================
    0xef6: vef6(0x131b) = CONST 
    0xef9: vef9_0 = CALLPRIVATE vef6(0x131b), vef4_0, vee5_0, vee9(0xefa)

    Begin block 0xefa
    prev=[0xef5], succ=[0xf08]
    =================================
    0xefd: vefd(0xf08) = CONST 
    0xf00: vf00(0x6) = CONST 
    0xf02: vf02 = SLOAD vf00(0x6)
    0xf04: vf04(0x131b) = CONST 
    0xf07: vf07_0 = CALLPRIVATE vf04(0x131b), vef9_0, vf02, vefd(0xf08)

    Begin block 0xf08
    prev=[0xefa], succ=[0xf23]
    =================================
    0xf09: vf09(0x6) = CONST 
    0xf0b: SSTORE vf09(0x6), vf07_0
    0xf0c: vf0c(0x1) = CONST 
    0xf0e: vf0e = SLOAD vf0c(0x1)
    0xf0f: vf0f(0x1) = CONST 
    0xf11: vf11(0xa0) = CONST 
    0xf13: vf13(0x2) = CONST 
    0xf15: vf15(0x10000000000000000000000000000000000000000) = EXP vf13(0x2), vf11(0xa0)
    0xf16: vf16(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf15(0x10000000000000000000000000000000000000000), vf0f(0x1)
    0xf17: vf17 = AND vf16(0xffffffffffffffffffffffffffffffffffffffff), vf0e
    0xf18: vf18(0x8fc) = CONST 
    0xf1b: vf1b(0xf23) = CONST 
    0xf1e: vf1e = CALLVALUE 
    0xf1f: vf1f(0xaae) = CONST 
    0xf22: vf22_0 = CALLPRIVATE vf1f(0xaae), vf1e, vf1b(0xf23)

    Begin block 0xf23
    prev=[0xf08], succ=[0xf44, 0xf48]
    =================================
    0xf26: vf26 = ISZERO vf22_0
    0xf27: vf27 = MUL vf26, vf18(0x8fc)
    0xf29: vf29(0x40) = CONST 
    0xf2b: vf2b = MLOAD vf29(0x40)
    0xf2c: vf2c(0x0) = CONST 
    0xf2e: vf2e(0x40) = CONST 
    0xf30: vf30 = MLOAD vf2e(0x40)
    0xf33: vf33 = SUB vf2b, vf30
    0xf38: vf38 = CALL vf27, vf17, vf22_0, vf30, vf33, vf30, vf2c(0x0)
    0xf3e: vf3e = ISZERO vf38
    0xf3f: vf3f = ISZERO vf3e
    0xf40: vf40(0xf48) = CONST 
    0xf43: JUMPI vf40(0xf48), vf3f

    Begin block 0xf44
    prev=[0xf23], succ=[]
    =================================
    0xf44: vf44(0x0) = CONST 
    0xf47: REVERT vf44(0x0), vf44(0x0)

    Begin block 0xf48
    prev=[0xf23], succ=[0xf6b]
    =================================
    0xf49: vf49(0x1) = CONST 
    0xf4b: vf4b(0xa0) = CONST 
    0xf4d: vf4d(0x2) = CONST 
    0xf4f: vf4f(0x10000000000000000000000000000000000000000) = EXP vf4d(0x2), vf4b(0xa0)
    0xf50: vf50(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf4f(0x10000000000000000000000000000000000000000), vf49(0x1)
    0xf51: vf51 = CALLER 
    0xf52: vf52 = AND vf51, vf50(0xffffffffffffffffffffffffffffffffffffffff)
    0xf53: vf53(0x0) = CONST 
    0xf57: MSTORE vf53(0x0), vf52
    0xf58: vf58(0x3) = CONST 
    0xf5a: vf5a(0x20) = CONST 
    0xf5c: MSTORE vf5a(0x20), vf58(0x3)
    0xf5d: vf5d(0x40) = CONST 
    0xf60: vf60 = SHA3 vf53(0x0), vf5d(0x40)
    0xf61: vf61 = SLOAD vf60
    0xf62: vf62(0xf6b) = CONST 
    0xf67: vf67(0x12bf) = CONST 
    0xf6a: vf6a_0 = CALLPRIVATE vf67(0x12bf), vef9_0, vf61, vf62(0xf6b)

    Begin block 0xf6b
    prev=[0xf48], succ=[0xb72e]
    =================================
    0xf6c: vf6c(0x1) = CONST 
    0xf6e: vf6e(0xa0) = CONST 
    0xf70: vf70(0x2) = CONST 
    0xf72: vf72(0x10000000000000000000000000000000000000000) = EXP vf70(0x2), vf6e(0xa0)
    0xf73: vf73(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf72(0x10000000000000000000000000000000000000000), vf6c(0x1)
    0xf74: vf74 = CALLER 
    0xf75: vf75 = AND vf74, vf73(0xffffffffffffffffffffffffffffffffffffffff)
    0xf76: vf76(0x0) = CONST 
    0xf7a: MSTORE vf76(0x0), vf75
    0xf7b: vf7b(0x3) = CONST 
    0xf7d: vf7d(0x20) = CONST 
    0xf7f: MSTORE vf7d(0x20), vf7b(0x3)
    0xf80: vf80(0x40) = CONST 
    0xf83: vf83 = SHA3 vf76(0x0), vf80(0x40)
    0xf84: SSTORE vf83, vf6a_0
    0xf86: JUMP v476(0xb72e)

    Begin block 0xb72e
    prev=[0xf6b], succ=[]
    =================================
    0xb72f: STOP 

}

function getWineProductionRate()() public {
    Begin block 0x47d
    prev=[], succ=[0x484, 0x488]
    =================================
    0x47e: v47e = CALLVALUE 
    0x47f: v47f = ISZERO v47e
    0x480: v480(0x488) = CONST 
    0x483: JUMPI v480(0x488), v47f

    Begin block 0x484
    prev=[0x47d], succ=[]
    =================================
    0x484: v484(0x0) = CONST 
    0x487: REVERT v484(0x0), v484(0x0)

    Begin block 0x488
    prev=[0x47d], succ=[0xf87]
    =================================
    0x489: v489(0xb74f) = CONST 
    0x48c: v48c(0xf87) = CONST 
    0x48f: JUMP v48c(0xf87)

    Begin block 0xf87
    prev=[0x488], succ=[0xb74f]
    =================================
    0xf88: vf88(0x1) = CONST 
    0xf8a: vf8a(0xa0) = CONST 
    0xf8c: vf8c(0x2) = CONST 
    0xf8e: vf8e(0x10000000000000000000000000000000000000000) = EXP vf8c(0x2), vf8a(0xa0)
    0xf8f: vf8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf8e(0x10000000000000000000000000000000000000000), vf88(0x1)
    0xf90: vf90 = CALLER 
    0xf91: vf91 = AND vf90, vf8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xf92: vf92(0x0) = CONST 
    0xf96: MSTORE vf92(0x0), vf91
    0xf97: vf97(0xa) = CONST 
    0xf99: vf99(0x20) = CONST 
    0xf9b: MSTORE vf99(0x20), vf97(0xa)
    0xf9c: vf9c(0x40) = CONST 
    0xf9f: vf9f = SHA3 vf92(0x0), vf9c(0x40)
    0xfa0: vfa0 = SLOAD vf9f
    0xfa2: JUMP v489(0xb74f)

    Begin block 0xb74f
    prev=[0xf87], succ=[]
    =================================
    0xb750: vb750(0x40) = CONST 
    0xb752: vb752 = MLOAD vb750(0x40)
    0xb755: MSTORE vb752, vfa0
    0xb756: vb756(0x20) = CONST 
    0xb758: vb758 = ADD vb756(0x20), vb752
    0xb759: vb759(0x40) = CONST 
    0xb75b: vb75b = MLOAD vb759(0x40)
    0xb75e: vb75e = SUB vb758, vb75b
    0xb760: RETURN vb75b, vb75e

}

function referrals(address)() public {
    Begin block 0x490
    prev=[], succ=[0x497, 0x49b]
    =================================
    0x491: v491 = CALLVALUE 
    0x492: v492 = ISZERO v491
    0x493: v493(0x49b) = CONST 
    0x496: JUMPI v493(0x49b), v492

    Begin block 0x497
    prev=[0x490], succ=[]
    =================================
    0x497: v497(0x0) = CONST 
    0x49a: REVERT v497(0x0), v497(0x0)

    Begin block 0x49b
    prev=[0x490], succ=[0xfa3]
    =================================
    0x49c: v49c(0xb780) = CONST 
    0x49f: v49f(0x1) = CONST 
    0x4a1: v4a1(0xa0) = CONST 
    0x4a3: v4a3(0x2) = CONST 
    0x4a5: v4a5(0x10000000000000000000000000000000000000000) = EXP v4a3(0x2), v4a1(0xa0)
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a5(0x10000000000000000000000000000000000000000), v49f(0x1)
    0x4a7: v4a7(0x4) = CONST 
    0x4a9: v4a9 = CALLDATALOAD v4a7(0x4)
    0x4aa: v4aa = AND v4a9, v4a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ab: v4ab(0xfa3) = CONST 
    0x4ae: JUMP v4ab(0xfa3)

    Begin block 0xfa3
    prev=[0x49b], succ=[0xb780]
    =================================
    0xfa4: vfa4(0x5) = CONST 
    0xfa6: vfa6(0x20) = CONST 
    0xfa8: MSTORE vfa6(0x20), vfa4(0x5)
    0xfa9: vfa9(0x0) = CONST 
    0xfad: MSTORE vfa9(0x0), v4aa
    0xfae: vfae(0x40) = CONST 
    0xfb1: vfb1 = SHA3 vfa9(0x0), vfae(0x40)
    0xfb2: vfb2 = SLOAD vfb1
    0xfb3: vfb3(0x1) = CONST 
    0xfb5: vfb5(0xa0) = CONST 
    0xfb7: vfb7(0x2) = CONST 
    0xfb9: vfb9(0x10000000000000000000000000000000000000000) = EXP vfb7(0x2), vfb5(0xa0)
    0xfba: vfba(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfb9(0x10000000000000000000000000000000000000000), vfb3(0x1)
    0xfbb: vfbb = AND vfba(0xffffffffffffffffffffffffffffffffffffffff), vfb2
    0xfbd: JUMP v49c(0xb780)

    Begin block 0xb780
    prev=[0xfa3], succ=[]
    =================================
    0xb781: vb781(0x40) = CONST 
    0xb783: vb783 = MLOAD vb781(0x40)
    0xb784: vb784(0x1) = CONST 
    0xb786: vb786(0xa0) = CONST 
    0xb788: vb788(0x2) = CONST 
    0xb78a: vb78a(0x10000000000000000000000000000000000000000) = EXP vb788(0x2), vb786(0xa0)
    0xb78b: vb78b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb78a(0x10000000000000000000000000000000000000000), vb784(0x1)
    0xb78e: vb78e = AND vfbb, vb78b(0xffffffffffffffffffffffffffffffffffffffff)
    0xb790: MSTORE vb783, vb78e
    0xb791: vb791(0x20) = CONST 
    0xb793: vb793 = ADD vb791(0x20), vb783
    0xb794: vb794(0x40) = CONST 
    0xb796: vb796 = MLOAD vb794(0x40)
    0xb799: vb799 = SUB vb793, vb796
    0xb79b: RETURN vb796, vb799

}

function VINE_CAPACITY_PER_LAND()() public {
    Begin block 0x4af
    prev=[], succ=[0x4b6, 0x4ba]
    =================================
    0x4b0: v4b0 = CALLVALUE 
    0x4b1: v4b1 = ISZERO v4b0
    0x4b2: v4b2(0x4ba) = CONST 
    0x4b5: JUMPI v4b2(0x4ba), v4b1

    Begin block 0x4b6
    prev=[0x4af], succ=[]
    =================================
    0x4b6: v4b6(0x0) = CONST 
    0x4b9: REVERT v4b6(0x0), v4b6(0x0)

    Begin block 0x4ba
    prev=[0x4af], succ=[0xfbe]
    =================================
    0x4bb: v4bb(0xb7bb) = CONST 
    0x4be: v4be(0xfbe) = CONST 
    0x4c1: JUMP v4be(0xfbe)

    Begin block 0xfbe
    prev=[0x4ba], succ=[0xb7bb]
    =================================
    0xfbf: vfbf(0x3e8) = CONST 
    0xfc3: JUMP v4bb(0xb7bb)

    Begin block 0xb7bb
    prev=[0xfbe], succ=[]
    =================================
    0xb7bc: vb7bc(0x40) = CONST 
    0xb7be: vb7be = MLOAD vb7bc(0x40)
    0xb7c1: MSTORE vb7be, vfbf(0x3e8)
    0xb7c2: vb7c2(0x20) = CONST 
    0xb7c4: vb7c4 = ADD vb7c2(0x20), vb7be
    0xb7c5: vb7c5(0x40) = CONST 
    0xb7c7: vb7c7 = MLOAD vb7c5(0x40)
    0xb7ca: vb7ca = SUB vb7c4, vb7c7
    0xb7cc: RETURN vb7c7, vb7ca

}

function getGrapesToBuildWinery()() public {
    Begin block 0x4c2
    prev=[], succ=[0x4c9, 0x4cd]
    =================================
    0x4c3: v4c3 = CALLVALUE 
    0x4c4: v4c4 = ISZERO v4c3
    0x4c5: v4c5(0x4cd) = CONST 
    0x4c8: JUMPI v4c5(0x4cd), v4c4

    Begin block 0x4c9
    prev=[0x4c2], succ=[]
    =================================
    0x4c9: v4c9(0x0) = CONST 
    0x4cc: REVERT v4c9(0x0), v4c9(0x0)

    Begin block 0x4cd
    prev=[0x4c2], succ=[0xfc4]
    =================================
    0x4ce: v4ce(0xb7ec) = CONST 
    0x4d1: v4d1(0xfc4) = CONST 
    0x4d4: JUMP v4d1(0xfc4)

    Begin block 0xfc4
    prev=[0x4cd], succ=[0xb7ec]
    =================================
    0xfc5: vfc5(0xb) = CONST 
    0xfc7: vfc7 = SLOAD vfc5(0xb)
    0xfc9: JUMP v4ce(0xb7ec)

    Begin block 0xb7ec
    prev=[0xfc4], succ=[]
    =================================
    0xb7ed: vb7ed(0x40) = CONST 
    0xb7ef: vb7ef = MLOAD vb7ed(0x40)
    0xb7f2: MSTORE vb7ef, vfc7
    0xb7f3: vb7f3(0x20) = CONST 
    0xb7f5: vb7f5 = ADD vb7f3(0x20), vb7ef
    0xb7f6: vb7f6(0x40) = CONST 
    0xb7f8: vb7f8 = MLOAD vb7f6(0x40)
    0xb7fb: vb7fb = SUB vb7f5, vb7f8
    0xb7fd: RETURN vb7f8, vb7fb

}

function getMyWine()() public {
    Begin block 0x4d5
    prev=[], succ=[0x4dc, 0x4e0]
    =================================
    0x4d6: v4d6 = CALLVALUE 
    0x4d7: v4d7 = ISZERO v4d6
    0x4d8: v4d8(0x4e0) = CONST 
    0x4db: JUMPI v4d8(0x4e0), v4d7

    Begin block 0x4dc
    prev=[0x4d5], succ=[]
    =================================
    0x4dc: v4dc(0x0) = CONST 
    0x4df: REVERT v4dc(0x0), v4dc(0x0)

    Begin block 0x4e0
    prev=[0x4d5], succ=[0xfca]
    =================================
    0x4e1: v4e1(0xb81d) = CONST 
    0x4e4: v4e4(0xfca) = CONST 
    0x4e7: JUMP v4e4(0xfca)

    Begin block 0xfca
    prev=[0x4e0], succ=[0xb81d]
    =================================
    0xfcb: vfcb(0x1) = CONST 
    0xfcd: vfcd(0xa0) = CONST 
    0xfcf: vfcf(0x2) = CONST 
    0xfd1: vfd1(0x10000000000000000000000000000000000000000) = EXP vfcf(0x2), vfcd(0xa0)
    0xfd2: vfd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfd1(0x10000000000000000000000000000000000000000), vfcb(0x1)
    0xfd3: vfd3 = CALLER 
    0xfd4: vfd4 = AND vfd3, vfd2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfd5: vfd5(0x0) = CONST 
    0xfd9: MSTORE vfd5(0x0), vfd4
    0xfda: vfda(0x9) = CONST 
    0xfdc: vfdc(0x20) = CONST 
    0xfde: MSTORE vfdc(0x20), vfda(0x9)
    0xfdf: vfdf(0x40) = CONST 
    0xfe2: vfe2 = SHA3 vfd5(0x0), vfdf(0x40)
    0xfe3: vfe3 = SLOAD vfe2
    0xfe5: JUMP v4e1(0xb81d)

    Begin block 0xb81d
    prev=[0xfca], succ=[]
    =================================
    0xb81e: vb81e(0x40) = CONST 
    0xb820: vb820 = MLOAD vb81e(0x40)
    0xb823: MSTORE vb820, vfe3
    0xb824: vb824(0x20) = CONST 
    0xb826: vb826 = ADD vb824(0x20), vb820
    0xb827: vb827(0x40) = CONST 
    0xb829: vb829 = MLOAD vb827(0x40)
    0xb82c: vb82c = SUB vb826, vb829
    0xb82e: RETURN vb829, vb82c

}

function marketGrapes()() public {
    Begin block 0x4e8
    prev=[], succ=[0x4ef, 0x4f3]
    =================================
    0x4e9: v4e9 = CALLVALUE 
    0x4ea: v4ea = ISZERO v4e9
    0x4eb: v4eb(0x4f3) = CONST 
    0x4ee: JUMPI v4eb(0x4f3), v4ea

    Begin block 0x4ef
    prev=[0x4e8], succ=[]
    =================================
    0x4ef: v4ef(0x0) = CONST 
    0x4f2: REVERT v4ef(0x0), v4ef(0x0)

    Begin block 0x4f3
    prev=[0x4e8], succ=[0xfe6]
    =================================
    0x4f4: v4f4(0xb84e) = CONST 
    0x4f7: v4f7(0xfe6) = CONST 
    0x4fa: JUMP v4f7(0xfe6)

    Begin block 0xfe6
    prev=[0x4f3], succ=[0xb84e]
    =================================
    0xfe7: vfe7(0x6) = CONST 
    0xfe9: vfe9 = SLOAD vfe7(0x6)
    0xfeb: JUMP v4f4(0xb84e)

    Begin block 0xb84e
    prev=[0xfe6], succ=[]
    =================================
    0xb84f: vb84f(0x40) = CONST 
    0xb851: vb851 = MLOAD vb84f(0x40)
    0xb854: MSTORE vb851, vfe9
    0xb855: vb855(0x20) = CONST 
    0xb857: vb857 = ADD vb855(0x20), vb851
    0xb858: vb858(0x40) = CONST 
    0xb85a: vb85a = MLOAD vb858(0x40)
    0xb85d: vb85d = SUB vb857, vb85a
    0xb85f: RETURN vb85a, vb85d

}

function transferWalletOwnership(address)() public {
    Begin block 0x4fb
    prev=[], succ=[0x502, 0x506]
    =================================
    0x4fc: v4fc = CALLVALUE 
    0x4fd: v4fd = ISZERO v4fc
    0x4fe: v4fe(0x506) = CONST 
    0x501: JUMPI v4fe(0x506), v4fd

    Begin block 0x502
    prev=[0x4fb], succ=[]
    =================================
    0x502: v502(0x0) = CONST 
    0x505: REVERT v502(0x0), v502(0x0)

    Begin block 0x506
    prev=[0x4fb], succ=[0xfec]
    =================================
    0x507: v507(0xb87f) = CONST 
    0x50a: v50a(0x1) = CONST 
    0x50c: v50c(0xa0) = CONST 
    0x50e: v50e(0x2) = CONST 
    0x510: v510(0x10000000000000000000000000000000000000000) = EXP v50e(0x2), v50c(0xa0)
    0x511: v511(0xffffffffffffffffffffffffffffffffffffffff) = SUB v510(0x10000000000000000000000000000000000000000), v50a(0x1)
    0x512: v512(0x4) = CONST 
    0x514: v514 = CALLDATALOAD v512(0x4)
    0x515: v515 = AND v514, v511(0xffffffffffffffffffffffffffffffffffffffff)
    0x516: v516(0xfec) = CONST 
    0x519: JUMP v516(0xfec)

    Begin block 0xfec
    prev=[0x506], succ=[0x1008, 0x100c]
    =================================
    0xfed: vfed(0x0) = CONST 
    0xfef: vfef = SLOAD vfed(0x0)
    0xff0: vff0 = CALLER 
    0xff1: vff1(0x1) = CONST 
    0xff3: vff3(0xa0) = CONST 
    0xff5: vff5(0x2) = CONST 
    0xff7: vff7(0x10000000000000000000000000000000000000000) = EXP vff5(0x2), vff3(0xa0)
    0xff8: vff8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vff7(0x10000000000000000000000000000000000000000), vff1(0x1)
    0xffb: vffb = AND vff8(0xffffffffffffffffffffffffffffffffffffffff), vff0
    0xffc: vffc(0x100) = CONST 
    0x1001: v1001 = DIV vfef, vffc(0x100)
    0x1002: v1002 = AND v1001, vff8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1003: v1003 = EQ v1002, vffb
    0x1004: v1004(0x100c) = CONST 
    0x1007: JUMPI v1004(0x100c), v1003

    Begin block 0x1008
    prev=[0xfec], succ=[]
    =================================
    0x1008: v1008(0x0) = CONST 
    0x100b: REVERT v1008(0x0), v1008(0x0)

    Begin block 0x100c
    prev=[0xfec], succ=[0x101d, 0x1021]
    =================================
    0x100d: v100d(0x1) = CONST 
    0x100f: v100f(0xa0) = CONST 
    0x1011: v1011(0x2) = CONST 
    0x1013: v1013(0x10000000000000000000000000000000000000000) = EXP v1011(0x2), v100f(0xa0)
    0x1014: v1014(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1013(0x10000000000000000000000000000000000000000), v100d(0x1)
    0x1016: v1016 = AND v515, v1014(0xffffffffffffffffffffffffffffffffffffffff)
    0x1017: v1017 = ISZERO v1016
    0x1018: v1018 = ISZERO v1017
    0x1019: v1019(0x1021) = CONST 
    0x101c: JUMPI v1019(0x1021), v1018

    Begin block 0x101d
    prev=[0x100c], succ=[]
    =================================
    0x101d: v101d(0x0) = CONST 
    0x1020: REVERT v101d(0x0), v101d(0x0)

    Begin block 0x1021
    prev=[0x100c], succ=[0xb87f]
    =================================
    0x1022: v1022(0x1) = CONST 
    0x1025: v1025 = SLOAD v1022(0x1)
    0x1026: v1026(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103b: v103b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1026(0xffffffffffffffffffffffffffffffffffffffff)
    0x103c: v103c = AND v103b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1025
    0x103d: v103d(0x1) = CONST 
    0x103f: v103f(0xa0) = CONST 
    0x1041: v1041(0x2) = CONST 
    0x1043: v1043(0x10000000000000000000000000000000000000000) = EXP v1041(0x2), v103f(0xa0)
    0x1044: v1044(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1043(0x10000000000000000000000000000000000000000), v103d(0x1)
    0x1048: v1048 = AND v1044(0xffffffffffffffffffffffffffffffffffffffff), v515
    0x104c: v104c = OR v1048, v103c
    0x104e: SSTORE v1022(0x1), v104c
    0x104f: JUMP v507(0xb87f)

    Begin block 0xb87f
    prev=[0x1021], succ=[]
    =================================
    0xb880: STOP 

}

function landMultiplier(address)() public {
    Begin block 0x51a
    prev=[], succ=[0x521, 0x525]
    =================================
    0x51b: v51b = CALLVALUE 
    0x51c: v51c = ISZERO v51b
    0x51d: v51d(0x525) = CONST 
    0x520: JUMPI v51d(0x525), v51c

    Begin block 0x521
    prev=[0x51a], succ=[]
    =================================
    0x521: v521(0x0) = CONST 
    0x524: REVERT v521(0x0), v521(0x0)

    Begin block 0x525
    prev=[0x51a], succ=[0x1050]
    =================================
    0x526: v526(0xb8a0) = CONST 
    0x529: v529(0x1) = CONST 
    0x52b: v52b(0xa0) = CONST 
    0x52d: v52d(0x2) = CONST 
    0x52f: v52f(0x10000000000000000000000000000000000000000) = EXP v52d(0x2), v52b(0xa0)
    0x530: v530(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52f(0x10000000000000000000000000000000000000000), v529(0x1)
    0x531: v531(0x4) = CONST 
    0x533: v533 = CALLDATALOAD v531(0x4)
    0x534: v534 = AND v533, v530(0xffffffffffffffffffffffffffffffffffffffff)
    0x535: v535(0x1050) = CONST 
    0x538: JUMP v535(0x1050)

    Begin block 0x1050
    prev=[0x525], succ=[0xb8a0]
    =================================
    0x1051: v1051(0x7) = CONST 
    0x1053: v1053(0x20) = CONST 
    0x1055: MSTORE v1053(0x20), v1051(0x7)
    0x1056: v1056(0x0) = CONST 
    0x105a: MSTORE v1056(0x0), v534
    0x105b: v105b(0x40) = CONST 
    0x105e: v105e = SHA3 v1056(0x0), v105b(0x40)
    0x105f: v105f = SLOAD v105e
    0x1061: JUMP v526(0xb8a0)

    Begin block 0xb8a0
    prev=[0x1050], succ=[]
    =================================
    0xb8a1: vb8a1(0x40) = CONST 
    0xb8a3: vb8a3 = MLOAD vb8a1(0x40)
    0xb8a6: MSTORE vb8a3, v105f
    0xb8a7: vb8a7(0x20) = CONST 
    0xb8a9: vb8a9 = ADD vb8a7(0x20), vb8a3
    0xb8aa: vb8aa(0x40) = CONST 
    0xb8ac: vb8ac = MLOAD vb8aa(0x40)
    0xb8af: vb8af = SUB vb8a9, vb8ac
    0xb8b1: RETURN vb8ac, vb8af

}

function getGrapesSinceLastHarvest(address)() public {
    Begin block 0x539
    prev=[], succ=[0x540, 0x544]
    =================================
    0x53a: v53a = CALLVALUE 
    0x53b: v53b = ISZERO v53a
    0x53c: v53c(0x544) = CONST 
    0x53f: JUMPI v53c(0x544), v53b

    Begin block 0x540
    prev=[0x539], succ=[]
    =================================
    0x540: v540(0x0) = CONST 
    0x543: REVERT v540(0x0), v540(0x0)

    Begin block 0x544
    prev=[0x539], succ=[0xb8d1]
    =================================
    0x545: v545(0xb8d1) = CONST 
    0x548: v548(0x1) = CONST 
    0x54a: v54a(0xa0) = CONST 
    0x54c: v54c(0x2) = CONST 
    0x54e: v54e(0x10000000000000000000000000000000000000000) = EXP v54c(0x2), v54a(0xa0)
    0x54f: v54f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v54e(0x10000000000000000000000000000000000000000), v548(0x1)
    0x550: v550(0x4) = CONST 
    0x552: v552 = CALLDATALOAD v550(0x4)
    0x553: v553 = AND v552, v54f(0xffffffffffffffffffffffffffffffffffffffff)
    0x554: v554(0x1062) = CONST 
    0x557: v557_0 = CALLPRIVATE v554(0x1062), v553, v545(0xb8d1)

    Begin block 0xb8d1
    prev=[0x544], succ=[]
    =================================
    0xb8d2: vb8d2(0x40) = CONST 
    0xb8d4: vb8d4 = MLOAD vb8d2(0x40)
    0xb8d7: MSTORE vb8d4, v557_0
    0xb8d8: vb8d8(0x20) = CONST 
    0xb8da: vb8da = ADD vb8d8(0x20), vb8d4
    0xb8db: vb8db(0x40) = CONST 
    0xb8dd: vb8dd = MLOAD vb8db(0x40)
    0xb8e0: vb8e0 = SUB vb8da, vb8dd
    0xb8e2: RETURN vb8dd, vb8e0

}

function getMyVines()() public {
    Begin block 0x558
    prev=[], succ=[0x55f, 0x563]
    =================================
    0x559: v559 = CALLVALUE 
    0x55a: v55a = ISZERO v559
    0x55b: v55b(0x563) = CONST 
    0x55e: JUMPI v55b(0x563), v55a

    Begin block 0x55f
    prev=[0x558], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x562: REVERT v55f(0x0), v55f(0x0)

    Begin block 0x563
    prev=[0x558], succ=[0x10d9]
    =================================
    0x564: v564(0xb902) = CONST 
    0x567: v567(0x10d9) = CONST 
    0x56a: JUMP v567(0x10d9)

    Begin block 0x10d9
    prev=[0x563], succ=[0xb902]
    =================================
    0x10da: v10da(0x1) = CONST 
    0x10dc: v10dc(0xa0) = CONST 
    0x10de: v10de(0x2) = CONST 
    0x10e0: v10e0(0x10000000000000000000000000000000000000000) = EXP v10de(0x2), v10dc(0xa0)
    0x10e1: v10e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10e0(0x10000000000000000000000000000000000000000), v10da(0x1)
    0x10e2: v10e2 = CALLER 
    0x10e3: v10e3 = AND v10e2, v10e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x10e4: v10e4(0x0) = CONST 
    0x10e8: MSTORE v10e4(0x0), v10e3
    0x10e9: v10e9(0x2) = CONST 
    0x10eb: v10eb(0x20) = CONST 
    0x10ed: MSTORE v10eb(0x20), v10e9(0x2)
    0x10ee: v10ee(0x40) = CONST 
    0x10f1: v10f1 = SHA3 v10e4(0x0), v10ee(0x40)
    0x10f2: v10f2 = SLOAD v10f1
    0x10f4: JUMP v564(0xb902)

    Begin block 0xb902
    prev=[0x10d9], succ=[]
    =================================
    0xb903: vb903(0x40) = CONST 
    0xb905: vb905 = MLOAD vb903(0x40)
    0xb908: MSTORE vb905, v10f2
    0xb909: vb909(0x20) = CONST 
    0xb90b: vb90b = ADD vb909(0x20), vb905
    0xb90c: vb90c(0x40) = CONST 
    0xb90e: vb90e = MLOAD vb90c(0x40)
    0xb911: vb911 = SUB vb90b, vb90e
    0xb913: RETURN vb90e, vb911

}

function wineProductionRate(address)() public {
    Begin block 0x56b
    prev=[], succ=[0x572, 0x576]
    =================================
    0x56c: v56c = CALLVALUE 
    0x56d: v56d = ISZERO v56c
    0x56e: v56e(0x576) = CONST 
    0x571: JUMPI v56e(0x576), v56d

    Begin block 0x572
    prev=[0x56b], succ=[]
    =================================
    0x572: v572(0x0) = CONST 
    0x575: REVERT v572(0x0), v572(0x0)

    Begin block 0x576
    prev=[0x56b], succ=[0x10f5]
    =================================
    0x577: v577(0xb933) = CONST 
    0x57a: v57a(0x1) = CONST 
    0x57c: v57c(0xa0) = CONST 
    0x57e: v57e(0x2) = CONST 
    0x580: v580(0x10000000000000000000000000000000000000000) = EXP v57e(0x2), v57c(0xa0)
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = SUB v580(0x10000000000000000000000000000000000000000), v57a(0x1)
    0x582: v582(0x4) = CONST 
    0x584: v584 = CALLDATALOAD v582(0x4)
    0x585: v585 = AND v584, v581(0xffffffffffffffffffffffffffffffffffffffff)
    0x586: v586(0x10f5) = CONST 
    0x589: JUMP v586(0x10f5)

    Begin block 0x10f5
    prev=[0x576], succ=[0xb933]
    =================================
    0x10f6: v10f6(0xa) = CONST 
    0x10f8: v10f8(0x20) = CONST 
    0x10fa: MSTORE v10f8(0x20), v10f6(0xa)
    0x10fb: v10fb(0x0) = CONST 
    0x10ff: MSTORE v10fb(0x0), v585
    0x1100: v1100(0x40) = CONST 
    0x1103: v1103 = SHA3 v10fb(0x0), v1100(0x40)
    0x1104: v1104 = SLOAD v1103
    0x1106: JUMP v577(0xb933)

    Begin block 0xb933
    prev=[0x10f5], succ=[]
    =================================
    0xb934: vb934(0x40) = CONST 
    0xb936: vb936 = MLOAD vb934(0x40)
    0xb939: MSTORE vb936, v1104
    0xb93a: vb93a(0x20) = CONST 
    0xb93c: vb93c = ADD vb93a(0x20), vb936
    0xb93d: vb93d(0x40) = CONST 
    0xb93f: vb93f = MLOAD vb93d(0x40)
    0xb942: vb942 = SUB vb93c, vb93f
    0xb944: RETURN vb93f, vb942

}

function addFreeVineyard(address)() public {
    Begin block 0x58a
    prev=[], succ=[0x591, 0x595]
    =================================
    0x58b: v58b = CALLVALUE 
    0x58c: v58c = ISZERO v58b
    0x58d: v58d(0x595) = CONST 
    0x590: JUMPI v58d(0x595), v58c

    Begin block 0x591
    prev=[0x58a], succ=[]
    =================================
    0x591: v591(0x0) = CONST 
    0x594: REVERT v591(0x0), v591(0x0)

    Begin block 0x595
    prev=[0x58a], succ=[0xb964]
    =================================
    0x596: v596(0xb964) = CONST 
    0x599: v599(0x1) = CONST 
    0x59b: v59b(0xa0) = CONST 
    0x59d: v59d(0x2) = CONST 
    0x59f: v59f(0x10000000000000000000000000000000000000000) = EXP v59d(0x2), v59b(0xa0)
    0x5a0: v5a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59f(0x10000000000000000000000000000000000000000), v599(0x1)
    0x5a1: v5a1(0x4) = CONST 
    0x5a3: v5a3 = CALLDATALOAD v5a1(0x4)
    0x5a4: v5a4 = AND v5a3, v5a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a5: v5a5(0x1107) = CONST 
    0x5a8: CALLPRIVATE v5a5(0x1107), v5a4, v596(0xb964)

    Begin block 0xb964
    prev=[0x595], succ=[]
    =================================
    0xb965: STOP 

}

function sellGrapes()() public {
    Begin block 0x5a9
    prev=[], succ=[0x5b0, 0x5b4]
    =================================
    0x5aa: v5aa = CALLVALUE 
    0x5ab: v5ab = ISZERO v5aa
    0x5ac: v5ac(0x5b4) = CONST 
    0x5af: JUMPI v5ac(0x5b4), v5ab

    Begin block 0x5b0
    prev=[0x5a9], succ=[]
    =================================
    0x5b0: v5b0(0x0) = CONST 
    0x5b3: REVERT v5b0(0x0), v5b0(0x0)

    Begin block 0x5b4
    prev=[0x5a9], succ=[0xb985]
    =================================
    0x5b5: v5b5(0xb985) = CONST 
    0x5b8: v5b8(0x1167) = CONST 
    0x5bb: CALLPRIVATE v5b8(0x1167), v5b5(0xb985)

    Begin block 0xb985
    prev=[0x5b4], succ=[]
    =================================
    0xb986: STOP 

}

function getFreeVines()() public {
    Begin block 0x5bc
    prev=[], succ=[0x5c3, 0x5c7]
    =================================
    0x5bd: v5bd = CALLVALUE 
    0x5be: v5be = ISZERO v5bd
    0x5bf: v5bf(0x5c7) = CONST 
    0x5c2: JUMPI v5bf(0x5c7), v5be

    Begin block 0x5c3
    prev=[0x5bc], succ=[]
    =================================
    0x5c3: v5c3(0x0) = CONST 
    0x5c6: REVERT v5c3(0x0), v5c3(0x0)

    Begin block 0x5c7
    prev=[0x5bc], succ=[0xb9a6]
    =================================
    0x5c8: v5c8(0xb9a6) = CONST 
    0x5cb: v5cb(0x1268) = CONST 
    0x5ce: CALLPRIVATE v5cb(0x1268), v5c8(0xb9a6)

    Begin block 0xb9a6
    prev=[0x5c7], succ=[]
    =================================
    0xb9a7: STOP 

}

function STARTING_VINES()() public {
    Begin block 0x5cf
    prev=[], succ=[0x5d6, 0x5da]
    =================================
    0x5d0: v5d0 = CALLVALUE 
    0x5d1: v5d1 = ISZERO v5d0
    0x5d2: v5d2(0x5da) = CONST 
    0x5d5: JUMPI v5d2(0x5da), v5d1

    Begin block 0x5d6
    prev=[0x5cf], succ=[]
    =================================
    0x5d6: v5d6(0x0) = CONST 
    0x5d9: REVERT v5d6(0x0), v5d6(0x0)

    Begin block 0x5da
    prev=[0x5cf], succ=[0x12a7]
    =================================
    0x5db: v5db(0xb9c7) = CONST 
    0x5de: v5de(0x12a7) = CONST 
    0x5e1: JUMP v5de(0x12a7)

    Begin block 0x12a7
    prev=[0x5da], succ=[0xb9c7]
    =================================
    0x12a8: v12a8(0x12c) = CONST 
    0x12ac: JUMP v5db(0xb9c7)

    Begin block 0xb9c7
    prev=[0x12a7], succ=[]
    =================================
    0xb9c8: vb9c8(0x40) = CONST 
    0xb9ca: vb9ca = MLOAD vb9c8(0x40)
    0xb9cd: MSTORE vb9ca, v12a8(0x12c)
    0xb9ce: vb9ce(0x20) = CONST 
    0xb9d0: vb9d0 = ADD vb9ce(0x20), vb9ca
    0xb9d1: vb9d1(0x40) = CONST 
    0xb9d3: vb9d3 = MLOAD vb9d1(0x40)
    0xb9d6: vb9d6 = SUB vb9d0, vb9d3
    0xb9d8: RETURN vb9d3, vb9d6

}

function wineInCellar(address)() public {
    Begin block 0x5e2
    prev=[], succ=[0x5e9, 0x5ed]
    =================================
    0x5e3: v5e3 = CALLVALUE 
    0x5e4: v5e4 = ISZERO v5e3
    0x5e5: v5e5(0x5ed) = CONST 
    0x5e8: JUMPI v5e5(0x5ed), v5e4

    Begin block 0x5e9
    prev=[0x5e2], succ=[]
    =================================
    0x5e9: v5e9(0x0) = CONST 
    0x5ec: REVERT v5e9(0x0), v5e9(0x0)

    Begin block 0x5ed
    prev=[0x5e2], succ=[0x12ad]
    =================================
    0x5ee: v5ee(0xb9f8) = CONST 
    0x5f1: v5f1(0x1) = CONST 
    0x5f3: v5f3(0xa0) = CONST 
    0x5f5: v5f5(0x2) = CONST 
    0x5f7: v5f7(0x10000000000000000000000000000000000000000) = EXP v5f5(0x2), v5f3(0xa0)
    0x5f8: v5f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f7(0x10000000000000000000000000000000000000000), v5f1(0x1)
    0x5f9: v5f9(0x4) = CONST 
    0x5fb: v5fb = CALLDATALOAD v5f9(0x4)
    0x5fc: v5fc = AND v5fb, v5f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x5fd: v5fd(0x12ad) = CONST 
    0x600: JUMP v5fd(0x12ad)

    Begin block 0x12ad
    prev=[0x5ed], succ=[0xb9f8]
    =================================
    0x12ae: v12ae(0x9) = CONST 
    0x12b0: v12b0(0x20) = CONST 
    0x12b2: MSTORE v12b0(0x20), v12ae(0x9)
    0x12b3: v12b3(0x0) = CONST 
    0x12b7: MSTORE v12b3(0x0), v5fc
    0x12b8: v12b8(0x40) = CONST 
    0x12bb: v12bb = SHA3 v12b3(0x0), v12b8(0x40)
    0x12bc: v12bc = SLOAD v12bb
    0x12be: JUMP v5ee(0xb9f8)

    Begin block 0xb9f8
    prev=[0x12ad], succ=[]
    =================================
    0xb9f9: vb9f9(0x40) = CONST 
    0xb9fb: vb9fb = MLOAD vb9f9(0x40)
    0xb9fe: MSTORE vb9fb, v12bc
    0xb9ff: vb9ff(0x20) = CONST 
    0xba01: vba01 = ADD vb9ff(0x20), vb9fb
    0xba02: vba02(0x40) = CONST 
    0xba04: vba04 = MLOAD vba02(0x40)
    0xba07: vba07 = SUB vba01, vba04
    0xba09: RETURN vba04, vba07

}

function 0x601(v601arg0) private {
    Begin block 0x601
    prev=[], succ=[0xba29]
    =================================
    0x602: v602(0x0) = CONST 
    0x604: v604(0x63a) = CONST 
    0x607: v607(0x3) = CONST 
    0x609: v609(0x0) = CONST 
    0x60b: v60b = CALLER 
    0x60c: v60c(0x1) = CONST 
    0x60e: v60e(0xa0) = CONST 
    0x610: v610(0x2) = CONST 
    0x612: v612(0x10000000000000000000000000000000000000000) = EXP v610(0x2), v60e(0xa0)
    0x613: v613(0xffffffffffffffffffffffffffffffffffffffff) = SUB v612(0x10000000000000000000000000000000000000000), v60c(0x1)
    0x614: v614 = AND v613(0xffffffffffffffffffffffffffffffffffffffff), v60b
    0x615: v615(0x1) = CONST 
    0x617: v617(0xa0) = CONST 
    0x619: v619(0x2) = CONST 
    0x61b: v61b(0x10000000000000000000000000000000000000000) = EXP v619(0x2), v617(0xa0)
    0x61c: v61c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61b(0x10000000000000000000000000000000000000000), v615(0x1)
    0x61d: v61d = AND v61c(0xffffffffffffffffffffffffffffffffffffffff), v614
    0x61f: MSTORE v609(0x0), v61d
    0x620: v620(0x20) = CONST 
    0x622: v622(0x20) = ADD v620(0x20), v609(0x0)
    0x625: MSTORE v622(0x20), v607(0x3)
    0x626: v626(0x20) = CONST 
    0x628: v628(0x40) = ADD v626(0x20), v622(0x20)
    0x629: v629(0x0) = CONST 
    0x62b: v62b = SHA3 v629(0x0), v628(0x40)
    0x62c: v62c = SLOAD v62b
    0x62d: v62d(0xba29) = CONST 
    0x630: v630 = CALLER 
    0x631: v631(0x1062) = CONST 
    0x634: v634_0 = CALLPRIVATE v631(0x1062), v630, v62d(0xba29)

    Begin block 0xba29
    prev=[0x601], succ=[0x63a]
    =================================
    0xba2a: vba2a(0x12bf) = CONST 
    0xba2d: vba2d_0 = CALLPRIVATE vba2a(0x12bf), v634_0, v62c, v604(0x63a)

    Begin block 0x63a
    prev=[0xba29], succ=[]
    =================================
    0x63e: RETURNPRIVATE v601arg0, vba2d_0

}

function 0x665(v665arg0, v665arg1, v665arg2) private {
    Begin block 0x665
    prev=[], succ=[0xba4d]
    =================================
    0x666: v666(0x0) = CONST 
    0x668: v668(0xba4d) = CONST 
    0x66d: v66d(0x6) = CONST 
    0x66f: v66f = SLOAD v66d(0x6)
    0x670: v670(0xa0d) = CONST 
    0x673: v673_0 = CALLPRIVATE v670(0xa0d), v66f, v665arg0, v665arg1, v668(0xba4d)

    Begin block 0xba4d
    prev=[0x665], succ=[]
    =================================
    0xba53: RETURNPRIVATE v665arg2, v673_0

}

function 0xa0d(va0darg0, va0darg1, va0darg2, va0darg3) private {
    Begin block 0xa0d
    prev=[], succ=[0xa1e]
    =================================
    0xa0e: va0e(0x0) = CONST 
    0xa10: va10(0xa52) = CONST 
    0xa13: va13(0xa1e) = CONST 
    0xa17: va17(0x2710) = CONST 
    0xa1a: va1a(0x12f0) = CONST 
    0xa1d: va1d_0 = CALLPRIVATE va1a(0x12f0), va17(0x2710), va0darg0, va13(0xa1e)

    Begin block 0xa1e
    prev=[0xa0d], succ=[0xa33]
    =================================
    0xa1f: va1f(0xa4d) = CONST 
    0xa22: va22(0xa45) = CONST 
    0xa25: va25(0xa3f) = CONST 
    0xa28: va28(0xa33) = CONST 
    0xa2c: va2c(0x2710) = CONST 
    0xa2f: va2f(0x12f0) = CONST 
    0xa32: va32_0 = CALLPRIVATE va2f(0x12f0), va2c(0x2710), va0darg1, va28(0xa33)

    Begin block 0xa33
    prev=[0xa1e], succ=[0xbb03]
    =================================
    0xa34: va34(0xbb03) = CONST 
    0xa38: va38(0x1388) = CONST 
    0xa3b: va3b(0x12f0) = CONST 
    0xa3e: va3e_0 = CALLPRIVATE va3b(0x12f0), va38(0x1388), va0darg2, va34(0xbb03)

    Begin block 0xbb03
    prev=[0xa33], succ=[0xa3f]
    =================================
    0xbb04: vbb04(0x12bf) = CONST 
    0xbb07: vbb07_0 = CALLPRIVATE vbb04(0x12bf), va3e_0, va32_0, va25(0xa3f)

    Begin block 0xa3f
    prev=[0xbb03], succ=[0xa45]
    =================================
    0xa41: va41(0x12d9) = CONST 
    0xa44: va44_0 = CALLPRIVATE va41(0x12d9), va0darg2, vbb07_0, va22(0xa45)

    Begin block 0xa45
    prev=[0xa3f], succ=[0xa4d]
    =================================
    0xa46: va46(0x1388) = CONST 
    0xa49: va49(0x12bf) = CONST 
    0xa4c: va4c_0 = CALLPRIVATE va49(0x12bf), va46(0x1388), va44_0, va1f(0xa4d)

    Begin block 0xa4d
    prev=[0xa45], succ=[0xa52]
    =================================
    0xa4e: va4e(0x12d9) = CONST 
    0xa51: va51_0 = CALLPRIVATE va4e(0x12d9), va4c_0, va1d_0, va10(0xa52)

    Begin block 0xa52
    prev=[0xa4d], succ=[]
    =================================
    0xa59: RETURNPRIVATE va0darg3, va51_0

}

function 0xa61(va61arg0, va61arg1) private {
    Begin block 0xa61
    prev=[], succ=[0xbb27]
    =================================
    0xa62: va62(0x0) = CONST 
    0xa64: va64(0xbb27) = CONST 
    0xa68: va68(0x6) = CONST 
    0xa6a: va6a = SLOAD va68(0x6)
    0xa6b: va6b = ADDRESS 
    0xa6c: va6c(0x1) = CONST 
    0xa6e: va6e(0xa0) = CONST 
    0xa70: va70(0x2) = CONST 
    0xa72: va72(0x10000000000000000000000000000000000000000) = EXP va70(0x2), va6e(0xa0)
    0xa73: va73(0xffffffffffffffffffffffffffffffffffffffff) = SUB va72(0x10000000000000000000000000000000000000000), va6c(0x1)
    0xa74: va74 = AND va73(0xffffffffffffffffffffffffffffffffffffffff), va6b
    0xa75: va75 = BALANCE va74
    0xa76: va76(0xa0d) = CONST 
    0xa79: va79_0 = CALLPRIVATE va76(0xa0d), va75, va6a, va61arg0, va64(0xbb27)

    Begin block 0xbb27
    prev=[0xa61], succ=[]
    =================================
    0xbb2c: RETURNPRIVATE va61arg1, va79_0

}

function 0xaae(vaaearg0, vaaearg1) private {
    Begin block 0xaae
    prev=[], succ=[0xabe]
    =================================
    0xaaf: vaaf(0x0) = CONST 
    0xab1: vab1(0xbb4c) = CONST 
    0xab4: vab4(0xabe) = CONST 
    0xab8: vab8(0x3) = CONST 
    0xaba: vaba(0x12f0) = CONST 
    0xabd: vabd_0 = CALLPRIVATE vaba(0x12f0), vab8(0x3), vaaearg0, vab4(0xabe)

    Begin block 0xabe
    prev=[0xaae], succ=[0xbb4c]
    =================================
    0xabf: vabf(0x64) = CONST 
    0xac1: vac1(0x12d9) = CONST 
    0xac4: vac4_0 = CALLPRIVATE vac1(0x12d9), vabf(0x64), vabd_0, vab1(0xbb4c)

    Begin block 0xbb4c
    prev=[0xabe], succ=[]
    =================================
    0xbb51: RETURNPRIVATE vaaearg1, vac4_0

}

function 0xcf1(vcf1arg0, vcf1arg1) private {
    Begin block 0xcf1
    prev=[], succ=[0xbb71]
    =================================
    0xcf2: vcf2(0x0) = CONST 
    0xcf4: vcf4(0xbb71) = CONST 
    0xcf8: vcf8 = ADDRESS 
    0xcf9: vcf9(0x1) = CONST 
    0xcfb: vcfb(0xa0) = CONST 
    0xcfd: vcfd(0x2) = CONST 
    0xcff: vcff(0x10000000000000000000000000000000000000000) = EXP vcfd(0x2), vcfb(0xa0)
    0xd00: vd00(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcff(0x10000000000000000000000000000000000000000), vcf9(0x1)
    0xd01: vd01 = AND vd00(0xffffffffffffffffffffffffffffffffffffffff), vcf8
    0xd02: vd02 = BALANCE vd01
    0xd03: vd03(0x665) = CONST 
    0xd06: vd06_0 = CALLPRIVATE vd03(0x665), vd02, vcf1arg0, vcf4(0xbb71)

    Begin block 0xbb71
    prev=[0xcf1], succ=[]
    =================================
    0xbb76: RETURNPRIVATE vcf1arg1, vd06_0

}

