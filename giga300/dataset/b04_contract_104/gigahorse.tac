// ---- Gigahorse recovered facts ----
// Contract: b04_contract_104
// Public functions (36):
//   Partial8Send()  [0x3667551c]
//   Partial8Transfer()  [0xbe154a18]
//   balanceOf(address)  [0x70a08231]
//   blackFridayEndBlock()  [0x4c53adb0]
//   createHONtokens(address)  [0xeab5cd84]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   finalize()  [0x4bb278f3]
//   finalizebackup()  [0xf559417c]
//   funding()  [0xcb4c86b7]
//   fundingEndBlock()  [0x91b43d13]
//   fundingStartBlock()  [0xd648a647]
//   hon1ninja()  [0x49fa84ef]
//   hon2backup()  [0xc005dc7b]
//   migrate(uint256)  [0x454b0608]
//   migratestate()  [0xea16cee5]
//   migrationMaster()  [0x676d2e62]
//   name()  [0x6fdde03]
//   oneday()  [0x41434351]
//   onehour()  [0x483d8b77]
//   oneweek()  [0xbf5c844b]
//   preICOregulations()  [0x131be36c]
//   refundTRA()  [0x6f766f20]
//   refundstate()  [0xdcabf93f]
//   symbol()  [0x95d89b41]
//   token18KstepCAP()  [0x8026efaa]
//   tokenCreationCap()  [0x6f7920fd]
//   tokenCreationMinConversion()  [0x37d35507]
//   tokenCreationRate()  [0xcf8d652c]
//   tokenSEEDcap()  [0xd4b2931c]
//   tokenXstepCAP()  [0xa55c974f]
//   totalMigrated()  [0x95a0f5eb]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   turnmigrate()  [0x8e49a2c2]
//   turnrefund()  [0xcaecc5aa]
// Storage (14 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x3, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x3_1_1]
//   slot 0x3, bytes 2-2, width 1 byte (bool/uint8-sized)   [stor0x3_2_2]
//   slot 0x3, bytes 3-22, width 20 bytes (address-sized)   [stor0x3_3_22]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (5):
//   Partial8Send() guarded by stor0x3_3_22
//   finalize() guarded by stor0x3_3_22
//   finalize() guarded by stor0x4_0_19 [owner/access-guarded]
//   finalize() guarded by stor0x5_0_19 [owner/access-guarded]
//   migrate(uint256) guarded by 0x8
//   turnmigrate() guarded by stor0x5_0_19 [owner/access-guarded]
//   turnrefund() guarded by stor0x3_3_22
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x490f0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x328f0: v328f0(0x490f0) = CONST 
    0x32910: JUMPI v328f0(0x490f0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x49af0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x332f0: v332f0(0x49af0) = CONST 
    0x33310: JUMPI v332f0(0x49af0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x4a4f0]
    =================================
    0x42: v42(0x131be36c) = CONST 
    0x47: v47 = EQ v42(0x131be36c), v35
    0x33cf0: v33cf0(0x4a4f0) = CONST 
    0x33d10: JUMPI v33cf0(0x4a4f0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x4aef0]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x346f0: v346f0(0x4aef0) = CONST 
    0x34710: JUMPI v346f0(0x4aef0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x4b8f0]
    =================================
    0x58: v58(0x313ce567) = CONST 
    0x5d: v5d = EQ v58(0x313ce567), v35
    0x350f0: v350f0(0x4b8f0) = CONST 
    0x35110: JUMPI v350f0(0x4b8f0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x4c2f0]
    =================================
    0x63: v63(0x3667551c) = CONST 
    0x68: v68 = EQ v63(0x3667551c), v35
    0x35af0: v35af0(0x4c2f0) = CONST 
    0x35b10: JUMPI v35af0(0x4c2f0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x4ccf0]
    =================================
    0x6e: v6e(0x37d35507) = CONST 
    0x73: v73 = EQ v6e(0x37d35507), v35
    0x364f0: v364f0(0x4ccf0) = CONST 
    0x36510: JUMPI v364f0(0x4ccf0), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x4d6f0]
    =================================
    0x79: v79(0x41434351) = CONST 
    0x7e: v7e = EQ v79(0x41434351), v35
    0x36ef0: v36ef0(0x4d6f0) = CONST 
    0x36f10: JUMPI v36ef0(0x4d6f0), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4e0f0]
    =================================
    0x84: v84(0x454b0608) = CONST 
    0x89: v89 = EQ v84(0x454b0608), v35
    0x378f0: v378f0(0x4e0f0) = CONST 
    0x37910: JUMPI v378f0(0x4e0f0), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4eaf0]
    =================================
    0x8f: v8f(0x483d8b77) = CONST 
    0x94: v94 = EQ v8f(0x483d8b77), v35
    0x382f0: v382f0(0x4eaf0) = CONST 
    0x38310: JUMPI v382f0(0x4eaf0), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4f4f0]
    =================================
    0x9a: v9a(0x49fa84ef) = CONST 
    0x9f: v9f = EQ v9a(0x49fa84ef), v35
    0x38cf0: v38cf0(0x4f4f0) = CONST 
    0x38d10: JUMPI v38cf0(0x4f4f0), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4fef0]
    =================================
    0xa5: va5(0x4bb278f3) = CONST 
    0xaa: vaa = EQ va5(0x4bb278f3), v35
    0x396f0: v396f0(0x4fef0) = CONST 
    0x39710: JUMPI v396f0(0x4fef0), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x508f0]
    =================================
    0xb0: vb0(0x4c53adb0) = CONST 
    0xb5: vb5 = EQ vb0(0x4c53adb0), v35
    0x3a0f0: v3a0f0(0x508f0) = CONST 
    0x3a110: JUMPI v3a0f0(0x508f0), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x512f0]
    =================================
    0xbb: vbb(0x676d2e62) = CONST 
    0xc0: vc0 = EQ vbb(0x676d2e62), v35
    0x3aaf0: v3aaf0(0x512f0) = CONST 
    0x3ab10: JUMPI v3aaf0(0x512f0), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x51cf0]
    =================================
    0xc6: vc6(0x6f766f20) = CONST 
    0xcb: vcb = EQ vc6(0x6f766f20), v35
    0x3b4f0: v3b4f0(0x51cf0) = CONST 
    0x3b510: JUMPI v3b4f0(0x51cf0), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x526f0]
    =================================
    0xd1: vd1(0x6f7920fd) = CONST 
    0xd6: vd6 = EQ vd1(0x6f7920fd), v35
    0x3bef0: v3bef0(0x526f0) = CONST 
    0x3bf10: JUMPI v3bef0(0x526f0), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x530f0]
    =================================
    0xdc: vdc(0x70a08231) = CONST 
    0xe1: ve1 = EQ vdc(0x70a08231), v35
    0x3c8f0: v3c8f0(0x530f0) = CONST 
    0x3c910: JUMPI v3c8f0(0x530f0), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x53af0]
    =================================
    0xe7: ve7(0x8026efaa) = CONST 
    0xec: vec = EQ ve7(0x8026efaa), v35
    0x3d2f0: v3d2f0(0x53af0) = CONST 
    0x3d310: JUMPI v3d2f0(0x53af0), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x544f0]
    =================================
    0xf2: vf2(0x8e49a2c2) = CONST 
    0xf7: vf7 = EQ vf2(0x8e49a2c2), v35
    0x3dcf0: v3dcf0(0x544f0) = CONST 
    0x3dd10: JUMPI v3dcf0(0x544f0), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x54ef0]
    =================================
    0xfd: vfd(0x91b43d13) = CONST 
    0x102: v102 = EQ vfd(0x91b43d13), v35
    0x3e6f0: v3e6f0(0x54ef0) = CONST 
    0x3e710: JUMPI v3e6f0(0x54ef0), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x558f0]
    =================================
    0x108: v108(0x95a0f5eb) = CONST 
    0x10d: v10d = EQ v108(0x95a0f5eb), v35
    0x3f0f0: v3f0f0(0x558f0) = CONST 
    0x3f110: JUMPI v3f0f0(0x558f0), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x562f0]
    =================================
    0x113: v113(0x95d89b41) = CONST 
    0x118: v118 = EQ v113(0x95d89b41), v35
    0x3faf0: v3faf0(0x562f0) = CONST 
    0x3fb10: JUMPI v3faf0(0x562f0), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x56cf0]
    =================================
    0x11e: v11e(0xa55c974f) = CONST 
    0x123: v123 = EQ v11e(0xa55c974f), v35
    0x404f0: v404f0(0x56cf0) = CONST 
    0x40510: JUMPI v404f0(0x56cf0), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x576f0]
    =================================
    0x129: v129(0xa9059cbb) = CONST 
    0x12e: v12e = EQ v129(0xa9059cbb), v35
    0x40ef0: v40ef0(0x576f0) = CONST 
    0x40f10: JUMPI v40ef0(0x576f0), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x580f0]
    =================================
    0x134: v134(0xbe154a18) = CONST 
    0x139: v139 = EQ v134(0xbe154a18), v35
    0x418f0: v418f0(0x580f0) = CONST 
    0x41910: JUMPI v418f0(0x580f0), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x58af0]
    =================================
    0x13f: v13f(0xbf5c844b) = CONST 
    0x144: v144 = EQ v13f(0xbf5c844b), v35
    0x422f0: v422f0(0x58af0) = CONST 
    0x42310: JUMPI v422f0(0x58af0), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x594f0]
    =================================
    0x14a: v14a(0xc005dc7b) = CONST 
    0x14f: v14f = EQ v14a(0xc005dc7b), v35
    0x42cf0: v42cf0(0x594f0) = CONST 
    0x42d10: JUMPI v42cf0(0x594f0), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x59ef0]
    =================================
    0x155: v155(0xcaecc5aa) = CONST 
    0x15a: v15a = EQ v155(0xcaecc5aa), v35
    0x436f0: v436f0(0x59ef0) = CONST 
    0x43710: JUMPI v436f0(0x59ef0), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x5a8f0]
    =================================
    0x160: v160(0xcb4c86b7) = CONST 
    0x165: v165 = EQ v160(0xcb4c86b7), v35
    0x440f0: v440f0(0x5a8f0) = CONST 
    0x44110: JUMPI v440f0(0x5a8f0), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x5b2f0]
    =================================
    0x16b: v16b(0xcf8d652c) = CONST 
    0x170: v170 = EQ v16b(0xcf8d652c), v35
    0x44af0: v44af0(0x5b2f0) = CONST 
    0x44b10: JUMPI v44af0(0x5b2f0), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x180, 0x5bcf0]
    =================================
    0x176: v176(0xd4b2931c) = CONST 
    0x17b: v17b = EQ v176(0xd4b2931c), v35
    0x454f0: v454f0(0x5bcf0) = CONST 
    0x45510: JUMPI v454f0(0x5bcf0), v17b

    Begin block 0x180
    prev=[0x175], succ=[0x18b, 0x5c6f0]
    =================================
    0x181: v181(0xd648a647) = CONST 
    0x186: v186 = EQ v181(0xd648a647), v35
    0x45ef0: v45ef0(0x5c6f0) = CONST 
    0x45f10: JUMPI v45ef0(0x5c6f0), v186

    Begin block 0x18b
    prev=[0x180], succ=[0x196, 0x5d0f0]
    =================================
    0x18c: v18c(0xdcabf93f) = CONST 
    0x191: v191 = EQ v18c(0xdcabf93f), v35
    0x468f0: v468f0(0x5d0f0) = CONST 
    0x46910: JUMPI v468f0(0x5d0f0), v191

    Begin block 0x196
    prev=[0x18b], succ=[0x1a1, 0x5daf0]
    =================================
    0x197: v197(0xea16cee5) = CONST 
    0x19c: v19c = EQ v197(0xea16cee5), v35
    0x472f0: v472f0(0x5daf0) = CONST 
    0x47310: JUMPI v472f0(0x5daf0), v19c

    Begin block 0x1a1
    prev=[0x196], succ=[0x1ac, 0x5e4f0]
    =================================
    0x1a2: v1a2(0xeab5cd84) = CONST 
    0x1a7: v1a7 = EQ v1a2(0xeab5cd84), v35
    0x47cf0: v47cf0(0x5e4f0) = CONST 
    0x47d10: JUMPI v47cf0(0x5e4f0), v1a7

    Begin block 0x1ac
    prev=[0x1a1], succ=[0x490f0, 0x5eef0]
    =================================
    0x1ad: v1ad(0xf559417c) = CONST 
    0x1b2: v1b2 = EQ v1ad(0xf559417c), v35
    0x486f0: v486f0(0x5eef0) = CONST 
    0x48710: JUMPI v486f0(0x5eef0), v1b2

    Begin block 0x490f0
    prev=[0x0, 0x1ac], succ=[]
    =================================
    0x49110: v49110(0x1b7) = CONST 
    0x49130: CALLPRIVATE v49110(0x1b7)

    Begin block 0x5eef0
    prev=[0x1ac], succ=[]
    =================================
    0x5ef10: v5ef10(0x8eb) = CONST 
    0x5ef30: CALLPRIVATE v5ef10(0x8eb)

    Begin block 0x5e4f0
    prev=[0x1a1], succ=[]
    =================================
    0x5e510: v5e510(0x8bd) = CONST 
    0x5e530: CALLPRIVATE v5e510(0x8bd)

    Begin block 0x5daf0
    prev=[0x196], succ=[]
    =================================
    0x5db10: v5db10(0x890) = CONST 
    0x5db30: CALLPRIVATE v5db10(0x890)

    Begin block 0x5d0f0
    prev=[0x18b], succ=[]
    =================================
    0x5d110: v5d110(0x863) = CONST 
    0x5d130: CALLPRIVATE v5d110(0x863)

    Begin block 0x5c6f0
    prev=[0x180], succ=[]
    =================================
    0x5c710: v5c710(0x83a) = CONST 
    0x5c730: CALLPRIVATE v5c710(0x83a)

    Begin block 0x5bcf0
    prev=[0x175], succ=[]
    =================================
    0x5bd10: v5bd10(0x811) = CONST 
    0x5bd30: CALLPRIVATE v5bd10(0x811)

    Begin block 0x5b2f0
    prev=[0x16a], succ=[]
    =================================
    0x5b310: v5b310(0x7e8) = CONST 
    0x5b330: CALLPRIVATE v5b310(0x7e8)

    Begin block 0x5a8f0
    prev=[0x15f], succ=[]
    =================================
    0x5a910: v5a910(0x7bb) = CONST 
    0x5a930: CALLPRIVATE v5a910(0x7bb)

    Begin block 0x59ef0
    prev=[0x154], succ=[]
    =================================
    0x59f10: v59f10(0x7a6) = CONST 
    0x59f30: CALLPRIVATE v59f10(0x7a6)

    Begin block 0x594f0
    prev=[0x149], succ=[]
    =================================
    0x59510: v59510(0x751) = CONST 
    0x59530: CALLPRIVATE v59510(0x751)

    Begin block 0x58af0
    prev=[0x13e], succ=[]
    =================================
    0x58b10: v58b10(0x728) = CONST 
    0x58b30: CALLPRIVATE v58b10(0x728)

    Begin block 0x580f0
    prev=[0x133], succ=[]
    =================================
    0x58110: v58110(0x713) = CONST 
    0x58130: CALLPRIVATE v58110(0x713)

    Begin block 0x576f0
    prev=[0x128], succ=[]
    =================================
    0x57710: v57710(0x6b9) = CONST 
    0x57730: CALLPRIVATE v57710(0x6b9)

    Begin block 0x56cf0
    prev=[0x11d], succ=[]
    =================================
    0x56d10: v56d10(0x690) = CONST 
    0x56d30: CALLPRIVATE v56d10(0x690)

    Begin block 0x562f0
    prev=[0x112], succ=[]
    =================================
    0x56310: v56310(0x602) = CONST 
    0x56330: CALLPRIVATE v56310(0x602)

    Begin block 0x558f0
    prev=[0x107], succ=[]
    =================================
    0x55910: v55910(0x5d9) = CONST 
    0x55930: CALLPRIVATE v55910(0x5d9)

    Begin block 0x54ef0
    prev=[0xfc], succ=[]
    =================================
    0x54f10: v54f10(0x5b0) = CONST 
    0x54f30: CALLPRIVATE v54f10(0x5b0)

    Begin block 0x544f0
    prev=[0xf1], succ=[]
    =================================
    0x54510: v54510(0x59b) = CONST 
    0x54530: CALLPRIVATE v54510(0x59b)

    Begin block 0x53af0
    prev=[0xe6], succ=[]
    =================================
    0x53b10: v53b10(0x572) = CONST 
    0x53b30: CALLPRIVATE v53b10(0x572)

    Begin block 0x530f0
    prev=[0xdb], succ=[]
    =================================
    0x53110: v53110(0x525) = CONST 
    0x53130: CALLPRIVATE v53110(0x525)

    Begin block 0x526f0
    prev=[0xd0], succ=[]
    =================================
    0x52710: v52710(0x4fc) = CONST 
    0x52730: CALLPRIVATE v52710(0x4fc)

    Begin block 0x51cf0
    prev=[0xc5], succ=[]
    =================================
    0x51d10: v51d10(0x4e7) = CONST 
    0x51d30: CALLPRIVATE v51d10(0x4e7)

    Begin block 0x512f0
    prev=[0xba], succ=[]
    =================================
    0x51310: v51310(0x492) = CONST 
    0x51330: CALLPRIVATE v51310(0x492)

    Begin block 0x508f0
    prev=[0xaf], succ=[]
    =================================
    0x50910: v50910(0x469) = CONST 
    0x50930: CALLPRIVATE v50910(0x469)

    Begin block 0x4fef0
    prev=[0xa4], succ=[]
    =================================
    0x4ff10: v4ff10(0x454) = CONST 
    0x4ff30: CALLPRIVATE v4ff10(0x454)

    Begin block 0x4f4f0
    prev=[0x99], succ=[]
    =================================
    0x4f510: v4f510(0x3ff) = CONST 
    0x4f530: CALLPRIVATE v4f510(0x3ff)

    Begin block 0x4eaf0
    prev=[0x8e], succ=[]
    =================================
    0x4eb10: v4eb10(0x3d6) = CONST 
    0x4eb30: CALLPRIVATE v4eb10(0x3d6)

    Begin block 0x4e0f0
    prev=[0x83], succ=[]
    =================================
    0x4e110: v4e110(0x3b3) = CONST 
    0x4e130: CALLPRIVATE v4e110(0x3b3)

    Begin block 0x4d6f0
    prev=[0x78], succ=[]
    =================================
    0x4d710: v4d710(0x38a) = CONST 
    0x4d730: CALLPRIVATE v4d710(0x38a)

    Begin block 0x4ccf0
    prev=[0x6d], succ=[]
    =================================
    0x4cd10: v4cd10(0x361) = CONST 
    0x4cd30: CALLPRIVATE v4cd10(0x361)

    Begin block 0x4c2f0
    prev=[0x62], succ=[]
    =================================
    0x4c310: v4c310(0x34c) = CONST 
    0x4c330: CALLPRIVATE v4c310(0x34c)

    Begin block 0x4b8f0
    prev=[0x57], succ=[]
    =================================
    0x4b910: v4b910(0x31d) = CONST 
    0x4b930: CALLPRIVATE v4b910(0x31d)

    Begin block 0x4aef0
    prev=[0x4c], succ=[]
    =================================
    0x4af10: v4af10(0x2f4) = CONST 
    0x4af30: CALLPRIVATE v4af10(0x2f4)

    Begin block 0x4a4f0
    prev=[0x41], succ=[]
    =================================
    0x4a510: v4a510(0x266) = CONST 
    0x4a530: CALLPRIVATE v4a510(0x266)

    Begin block 0x49af0
    prev=[0xd], succ=[]
    =================================
    0x49b10: v49b10(0x1d8) = CONST 
    0x49b30: CALLPRIVATE v49b10(0x1d8)

}

function 0x11b1(v11b1arg0) private {
    Begin block 0x11b1
    prev=[], succ=[0x11cd, 0x11d1]
    =================================
    0x11b2: v11b2(0x0) = CONST 
    0x11b5: v11b5(0x0) = CONST 
    0x11b7: v11b7(0x3) = CONST 
    0x11b9: v11b9(0x1) = CONST 
    0x11bc: v11bc = SLOAD v11b7(0x3)
    0x11be: v11be(0x100) = CONST 
    0x11c1: v11c1(0x100) = EXP v11be(0x100), v11b9(0x1)
    0x11c3: v11c3 = DIV v11bc, v11c1(0x100)
    0x11c4: v11c4(0xff) = CONST 
    0x11c6: v11c6 = AND v11c4(0xff), v11c3
    0x11c7: v11c7 = ISZERO v11c6
    0x11c8: v11c8 = ISZERO v11c7
    0x11c9: v11c9(0x11d1) = CONST 
    0x11cc: JUMPI v11c9(0x11d1), v11c8

    Begin block 0x11cd
    prev=[0x11b1], succ=[]
    =================================
    0x11cd: v11cd(0x0) = CONST 
    0x11d0: REVERT v11cd(0x0), v11cd(0x0)

    Begin block 0x11d1
    prev=[0x11b1], succ=[0x125f, 0x1263]
    =================================
    0x11d2: v11d2(0x8) = CONST 
    0x11d4: v11d4(0x0) = CONST 
    0x11d6: v11d6 = CALLER 
    0x11d7: v11d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ec: v11ec = AND v11d7(0xffffffffffffffffffffffffffffffffffffffff), v11d6
    0x11ed: v11ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1202: v1202 = AND v11ed(0xffffffffffffffffffffffffffffffffffffffff), v11ec
    0x1204: MSTORE v11d4(0x0), v1202
    0x1205: v1205(0x20) = CONST 
    0x1207: v1207(0x20) = ADD v1205(0x20), v11d4(0x0)
    0x120a: MSTORE v1207(0x20), v11d2(0x8)
    0x120b: v120b(0x20) = CONST 
    0x120d: v120d(0x40) = ADD v120b(0x20), v1207(0x20)
    0x120e: v120e(0x0) = CONST 
    0x1210: v1210 = SHA3 v120e(0x0), v120d(0x40)
    0x1211: v1211 = SLOAD v1210
    0x1214: v1214(0x9) = CONST 
    0x1216: v1216(0x0) = CONST 
    0x1218: v1218 = CALLER 
    0x1219: v1219(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122e: v122e = AND v1219(0xffffffffffffffffffffffffffffffffffffffff), v1218
    0x122f: v122f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1244: v1244 = AND v122f(0xffffffffffffffffffffffffffffffffffffffff), v122e
    0x1246: MSTORE v1216(0x0), v1244
    0x1247: v1247(0x20) = CONST 
    0x1249: v1249(0x20) = ADD v1247(0x20), v1216(0x0)
    0x124c: MSTORE v1249(0x20), v1214(0x9)
    0x124d: v124d(0x20) = CONST 
    0x124f: v124f(0x40) = ADD v124d(0x20), v1249(0x20)
    0x1250: v1250(0x0) = CONST 
    0x1252: v1252 = SHA3 v1250(0x0), v124f(0x40)
    0x1253: v1253 = SLOAD v1252
    0x1256: v1256(0x0) = CONST 
    0x1259: v1259 = EQ v1253, v1256(0x0)
    0x125a: v125a = ISZERO v1259
    0x125b: v125b(0x1263) = CONST 
    0x125e: JUMPI v125b(0x1263), v125a

    Begin block 0x125f
    prev=[0x11d1], succ=[]
    =================================
    0x125f: v125f(0x0) = CONST 
    0x1262: REVERT v125f(0x0), v125f(0x0)

    Begin block 0x1263
    prev=[0x11d1], succ=[0x12c4, 0x12c5]
    =================================
    0x1264: v1264(0x0) = CONST 
    0x1266: v1266(0x9) = CONST 
    0x1268: v1268(0x0) = CONST 
    0x126a: v126a = CALLER 
    0x126b: v126b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1280: v1280 = AND v126b(0xffffffffffffffffffffffffffffffffffffffff), v126a
    0x1281: v1281(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1296: v1296 = AND v1281(0xffffffffffffffffffffffffffffffffffffffff), v1280
    0x1298: MSTORE v1268(0x0), v1296
    0x1299: v1299(0x20) = CONST 
    0x129b: v129b(0x20) = ADD v1299(0x20), v1268(0x0)
    0x129e: MSTORE v129b(0x20), v1266(0x9)
    0x129f: v129f(0x20) = CONST 
    0x12a1: v12a1(0x40) = ADD v129f(0x20), v129b(0x20)
    0x12a2: v12a2(0x0) = CONST 
    0x12a4: v12a4 = SHA3 v12a2(0x0), v12a1(0x40)
    0x12a7: SSTORE v12a4, v1264(0x0)
    0x12aa: v12aa(0x6) = CONST 
    0x12ac: v12ac(0x0) = CONST 
    0x12b0: v12b0 = SLOAD v12aa(0x6)
    0x12b1: v12b1 = SUB v12b0, v1211
    0x12b7: SSTORE v12aa(0x6), v12b1
    0x12b9: v12b9(0x3e8) = CONST 
    0x12be: v12be(0x0) = ISZERO v12b9(0x3e8)
    0x12bf: v12bf(0x1) = ISZERO v12be(0x0)
    0x12c0: v12c0(0x12c5) = CONST 
    0x12c3: JUMPI v12c0(0x12c5), v12bf(0x1)

    Begin block 0x12c4
    prev=[0x1263], succ=[]
    =================================
    0x12c4: THROW 

    Begin block 0x12c5
    prev=[0x1263], succ=[0x1352, 0x1356]
    =================================
    0x12c6: v12c6 = DIV v1253, v12b9(0x3e8)
    0x12c9: v12c9 = CALLER 
    0x12ca: v12ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12df: v12df = AND v12ca(0xffffffffffffffffffffffffffffffffffffffff), v12c9
    0x12e0: v12e0(0xbb28353e4598c3b9199101a66e0989549b659a59a54d2c27fbb183f1932c8e6d) = CONST 
    0x1302: v1302(0x40) = CONST 
    0x1304: v1304 = MLOAD v1302(0x40)
    0x1308: MSTORE v1304, v12c6
    0x1309: v1309(0x20) = CONST 
    0x130b: v130b = ADD v1309(0x20), v1304
    0x130f: v130f(0x40) = CONST 
    0x1311: v1311 = MLOAD v130f(0x40)
    0x1314: v1314 = SUB v130b, v1311
    0x1316: LOG2 v1311, v1314, v12e0(0xbb28353e4598c3b9199101a66e0989549b659a59a54d2c27fbb183f1932c8e6d), v12df
    0x1317: v1317 = CALLER 
    0x1318: v1318(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x132d: v132d = AND v1318(0xffffffffffffffffffffffffffffffffffffffff), v1317
    0x132e: v132e(0x8fc) = CONST 
    0x1334: v1334 = ISZERO v12c6
    0x1335: v1335 = MUL v1334, v132e(0x8fc)
    0x1337: v1337(0x40) = CONST 
    0x1339: v1339 = MLOAD v1337(0x40)
    0x133a: v133a(0x0) = CONST 
    0x133c: v133c(0x40) = CONST 
    0x133e: v133e = MLOAD v133c(0x40)
    0x1341: v1341 = SUB v1339, v133e
    0x1346: v1346 = CALL v1335, v132d, v12c6, v133e, v1341, v133e, v133a(0x0)
    0x134c: v134c = ISZERO v1346
    0x134d: v134d = ISZERO v134c
    0x134e: v134e(0x1356) = CONST 
    0x1351: JUMPI v134e(0x1356), v134d

    Begin block 0x1352
    prev=[0x12c5], succ=[]
    =================================
    0x1352: v1352(0x0) = CONST 
    0x1355: REVERT v1352(0x0), v1352(0x0)

    Begin block 0x1356
    prev=[0x12c5], succ=[]
    =================================
    0x135a: RETURNPRIVATE v11b1arg0

}

function 0x14d5(v14d5arg0, v14d5arg1, v14d5arg2) private {
    Begin block 0x14d5
    prev=[], succ=[0x1531, 0x153e]
    =================================
    0x14d6: v14d6(0x0) = CONST 
    0x14d9: v14d9(0x5) = CONST 
    0x14db: v14db(0x0) = CONST 
    0x14de: v14de = SLOAD v14d9(0x5)
    0x14e0: v14e0(0x100) = CONST 
    0x14e3: v14e3(0x1) = EXP v14e0(0x100), v14db(0x0)
    0x14e5: v14e5 = DIV v14de, v14e3(0x1)
    0x14e6: v14e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fb: v14fb = AND v14e6(0xffffffffffffffffffffffffffffffffffffffff), v14e5
    0x14fc: v14fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1511: v1511 = AND v14fc(0xffffffffffffffffffffffffffffffffffffffff), v14fb
    0x1512: v1512 = CALLER 
    0x1513: v1513(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1528: v1528 = AND v1513(0xffffffffffffffffffffffffffffffffffffffff), v1512
    0x1529: v1529 = EQ v1528, v1511
    0x152a: v152a = ISZERO v1529
    0x152c: v152c = ISZERO v152a
    0x152d: v152d(0x153e) = CONST 
    0x1530: JUMPI v152d(0x153e), v152c

    Begin block 0x1531
    prev=[0x14d5], succ=[0x153e]
    =================================
    0x1532: v1532(0x8cbc) = CONST 
    0x1535: v1535(0x2) = CONST 
    0x1537: v1537(0x11978) = MUL v1535(0x2), v1532(0x8cbc)
    0x1538: v1538(0x2) = CONST 
    0x153a: v153a = SLOAD v1538(0x2)
    0x153b: v153b = ADD v153a, v1537(0x11978)
    0x153c: v153c = NUMBER 
    0x153d: v153d = LT v153c, v153b
    0xb5ee: vb5ee(0x153e) = CONST 
    0xb60e: JUMP vb5ee(0x153e)

    Begin block 0x153e
    prev=[0x14d5, 0x1531], succ=[0x1544, 0x1548]
    =================================
    0x153e_0x0: v153e_0 = PHI v152a, v153d
    0x153f: v153f = ISZERO v153e_0
    0x1540: v1540(0x1548) = CONST 
    0x1543: JUMPI v1540(0x1548), v153f

    Begin block 0x1544
    prev=[0x153e], succ=[]
    =================================
    0x1544: v1544(0x0) = CONST 
    0x1547: REVERT v1544(0x0), v1544(0x0)

    Begin block 0x1548
    prev=[0x153e], succ=[0x1595, 0x159a]
    =================================
    0x1549: v1549(0x8) = CONST 
    0x154b: v154b(0x0) = CONST 
    0x154d: v154d = CALLER 
    0x154e: v154e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1563: v1563 = AND v154e(0xffffffffffffffffffffffffffffffffffffffff), v154d
    0x1564: v1564(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1579: v1579 = AND v1564(0xffffffffffffffffffffffffffffffffffffffff), v1563
    0x157b: MSTORE v154b(0x0), v1579
    0x157c: v157c(0x20) = CONST 
    0x157e: v157e(0x20) = ADD v157c(0x20), v154b(0x0)
    0x1581: MSTORE v157e(0x20), v1549(0x8)
    0x1582: v1582(0x20) = CONST 
    0x1584: v1584(0x40) = ADD v1582(0x20), v157e(0x20)
    0x1585: v1585(0x0) = CONST 
    0x1587: v1587 = SHA3 v1585(0x0), v1584(0x40)
    0x1588: v1588 = SLOAD v1587
    0x158d: v158d = LT v1588, v14d5arg0
    0x158e: v158e = ISZERO v158d
    0x1590: v1590 = ISZERO v158e
    0x1591: v1591(0x159a) = CONST 
    0x1594: JUMPI v1591(0x159a), v1590

    Begin block 0x1595
    prev=[0x1548], succ=[0x159a]
    =================================
    0x1596: v1596(0x0) = CONST 
    0x1599: v1599 = GT v14d5arg0, v1596(0x0)
    0xbfee: vbfee(0x159a) = CONST 
    0xc00e: JUMP vbfee(0x159a)

    Begin block 0x159a
    prev=[0x1548, 0x1595], succ=[0x15a0, 0x16a3]
    =================================
    0x159a_0x0: v159a_0 = PHI v158e, v1599
    0x159b: v159b = ISZERO v159a_0
    0x159c: v159c(0x16a3) = CONST 
    0x159f: JUMPI v159c(0x16a3), v159b

    Begin block 0x15a0
    prev=[0x159a], succ=[0x1943c]
    =================================
    0x15a2: v15a2 = SUB v1588, v14d5arg0
    0x15a6: v15a6(0x8) = CONST 
    0x15a8: v15a8(0x0) = CONST 
    0x15aa: v15aa = CALLER 
    0x15ab: v15ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c0: v15c0 = AND v15ab(0xffffffffffffffffffffffffffffffffffffffff), v15aa
    0x15c1: v15c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d6: v15d6 = AND v15c1(0xffffffffffffffffffffffffffffffffffffffff), v15c0
    0x15d8: MSTORE v15a8(0x0), v15d6
    0x15d9: v15d9(0x20) = CONST 
    0x15db: v15db(0x20) = ADD v15d9(0x20), v15a8(0x0)
    0x15de: MSTORE v15db(0x20), v15a6(0x8)
    0x15df: v15df(0x20) = CONST 
    0x15e1: v15e1(0x40) = ADD v15df(0x20), v15db(0x20)
    0x15e2: v15e2(0x0) = CONST 
    0x15e4: v15e4 = SHA3 v15e2(0x0), v15e1(0x40)
    0x15e7: SSTORE v15e4, v15a2
    0x15ea: v15ea(0x8) = CONST 
    0x15ec: v15ec(0x0) = CONST 
    0x15ef: v15ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1604: v1604 = AND v15ef(0xffffffffffffffffffffffffffffffffffffffff), v14d5arg1
    0x1605: v1605(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x161a: v161a = AND v1605(0xffffffffffffffffffffffffffffffffffffffff), v1604
    0x161c: MSTORE v15ec(0x0), v161a
    0x161d: v161d(0x20) = CONST 
    0x161f: v161f(0x20) = ADD v161d(0x20), v15ec(0x0)
    0x1622: MSTORE v161f(0x20), v15ea(0x8)
    0x1623: v1623(0x20) = CONST 
    0x1625: v1625(0x40) = ADD v1623(0x20), v161f(0x20)
    0x1626: v1626(0x0) = CONST 
    0x1628: v1628 = SHA3 v1626(0x0), v1625(0x40)
    0x1629: v1629(0x0) = CONST 
    0x162d: v162d = SLOAD v1628
    0x162e: v162e = ADD v162d, v14d5arg0
    0x1634: SSTORE v1628, v162e
    0x1637: v1637(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164c: v164c = AND v1637(0xffffffffffffffffffffffffffffffffffffffff), v14d5arg1
    0x164d: v164d = CALLER 
    0x164e: v164e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1663: v1663 = AND v164e(0xffffffffffffffffffffffffffffffffffffffff), v164d
    0x1664: v1664(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1686: v1686(0x40) = CONST 
    0x1688: v1688 = MLOAD v1686(0x40)
    0x168c: MSTORE v1688, v14d5arg0
    0x168d: v168d(0x20) = CONST 
    0x168f: v168f = ADD v168d(0x20), v1688
    0x1693: v1693(0x40) = CONST 
    0x1695: v1695 = MLOAD v1693(0x40)
    0x1698: v1698 = SUB v168f, v1695
    0x169a: LOG3 v1695, v1698, v1664(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1663, v164c
    0x169b: v169b(0x1) = CONST 
    0x169f: v169f(0x1943c) = CONST 
    0x16a2: JUMP v169f(0x1943c)

    Begin block 0x1943c
    prev=[0x15a0], succ=[]
    =================================
    0x19442: RETURNPRIVATE v14d5arg2, v169b(0x1)

    Begin block 0x16a3
    prev=[0x159a], succ=[0x19462]
    =================================
    0x16a4: v16a4(0x0) = CONST 
    0xc9ee: vc9ee(0x19462) = CONST 
    0xca0e: JUMP vc9ee(0x19462)

    Begin block 0x19462
    prev=[0x16a3], succ=[]
    =================================
    0x19468: RETURNPRIVATE v14d5arg2, v16a4(0x0)

}

function 0x16af(v16afarg0) private {
    Begin block 0x16af
    prev=[], succ=[0x172d, 0x1731]
    =================================
    0x16b0: v16b0(0x3) = CONST 
    0x16b4: v16b4 = SLOAD v16b0(0x3)
    0x16b6: v16b6(0x100) = CONST 
    0x16b9: v16b9(0x1000000) = EXP v16b6(0x100), v16b0(0x3)
    0x16bb: v16bb = DIV v16b4, v16b9(0x1000000)
    0x16bc: v16bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d1: v16d1 = AND v16bc(0xffffffffffffffffffffffffffffffffffffffff), v16bb
    0x16d2: v16d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e7: v16e7 = AND v16d2(0xffffffffffffffffffffffffffffffffffffffff), v16d1
    0x16e8: v16e8(0x8fc) = CONST 
    0x16eb: v16eb(0x16345785d8a0000) = CONST 
    0x16f4: v16f4 = ADDRESS 
    0x16f5: v16f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170a: v170a = AND v16f5(0xffffffffffffffffffffffffffffffffffffffff), v16f4
    0x170b: v170b = BALANCE v170a
    0x170c: v170c = SUB v170b, v16eb(0x16345785d8a0000)
    0x170f: v170f = ISZERO v170c
    0x1710: v1710 = MUL v170f, v16e8(0x8fc)
    0x1712: v1712(0x40) = CONST 
    0x1714: v1714 = MLOAD v1712(0x40)
    0x1715: v1715(0x0) = CONST 
    0x1717: v1717(0x40) = CONST 
    0x1719: v1719 = MLOAD v1717(0x40)
    0x171c: v171c = SUB v1714, v1719
    0x1721: v1721 = CALL v1710, v16e7, v170c, v1719, v171c, v1719, v1715(0x0)
    0x1727: v1727 = ISZERO v1721
    0x1728: v1728 = ISZERO v1727
    0x1729: v1729(0x1731) = CONST 
    0x172c: JUMPI v1729(0x1731), v1728

    Begin block 0x172d
    prev=[0x16af], succ=[]
    =================================
    0x172d: v172d(0x0) = CONST 
    0x1730: REVERT v172d(0x0), v172d(0x0)

    Begin block 0x1731
    prev=[0x16af], succ=[]
    =================================
    0x1732: RETURNPRIVATE v16afarg0

}

function 0x183c(v183carg0) private {
    Begin block 0x183c
    prev=[], succ=[0x184f, 0x1853]
    =================================
    0x183d: v183d(0x1412) = CONST 
    0x1840: v1840(0x2) = CONST 
    0x1842: v1842(0x2824) = MUL v1840(0x2), v183d(0x1412)
    0x1843: v1843(0x2) = CONST 
    0x1845: v1845 = SLOAD v1843(0x2)
    0x1846: v1846 = ADD v1845, v1842(0x2824)
    0x1847: v1847 = NUMBER 
    0x1848: v1848 = GT v1847, v1846
    0x1849: v1849 = ISZERO v1848
    0x184a: v184a = ISZERO v1849
    0x184b: v184b(0x1853) = CONST 
    0x184e: JUMPI v184b(0x1853), v184a

    Begin block 0x184f
    prev=[0x183c], succ=[]
    =================================
    0x184f: v184f(0x0) = CONST 
    0x1852: REVERT v184f(0x0), v184f(0x0)

    Begin block 0x1853
    prev=[0x183c], succ=[0x18e3, 0x18e7]
    =================================
    0x1854: v1854(0x0) = CONST 
    0x1856: v1856(0x3) = CONST 
    0x1858: v1858(0x0) = CONST 
    0x185a: v185a(0x100) = CONST 
    0x185d: v185d(0x1) = EXP v185a(0x100), v1858(0x0)
    0x185f: v185f = SLOAD v1856(0x3)
    0x1861: v1861(0xff) = CONST 
    0x1863: v1863(0xff) = MUL v1861(0xff), v185d(0x1)
    0x1864: v1864(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1863(0xff)
    0x1865: v1865 = AND v1864(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v185f
    0x1868: v1868(0x1) = ISZERO v1854(0x0)
    0x1869: v1869(0x0) = ISZERO v1868(0x1)
    0x186a: v186a(0x0) = MUL v1869(0x0), v185d(0x1)
    0x186b: v186b = OR v186a(0x0), v1865
    0x186d: SSTORE v1856(0x3), v186b
    0x186f: v186f(0x4) = CONST 
    0x1871: v1871(0x0) = CONST 
    0x1874: v1874 = SLOAD v186f(0x4)
    0x1876: v1876(0x100) = CONST 
    0x1879: v1879(0x1) = EXP v1876(0x100), v1871(0x0)
    0x187b: v187b = DIV v1874, v1879(0x1)
    0x187c: v187c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1891: v1891 = AND v187c(0xffffffffffffffffffffffffffffffffffffffff), v187b
    0x1892: v1892(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a7: v18a7 = AND v1892(0xffffffffffffffffffffffffffffffffffffffff), v1891
    0x18a8: v18a8(0x8fc) = CONST 
    0x18ab: v18ab = ADDRESS 
    0x18ac: v18ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c1: v18c1 = AND v18ac(0xffffffffffffffffffffffffffffffffffffffff), v18ab
    0x18c2: v18c2 = BALANCE v18c1
    0x18c5: v18c5 = ISZERO v18c2
    0x18c6: v18c6 = MUL v18c5, v18a8(0x8fc)
    0x18c8: v18c8(0x40) = CONST 
    0x18ca: v18ca = MLOAD v18c8(0x40)
    0x18cb: v18cb(0x0) = CONST 
    0x18cd: v18cd(0x40) = CONST 
    0x18cf: v18cf = MLOAD v18cd(0x40)
    0x18d2: v18d2 = SUB v18ca, v18cf
    0x18d7: v18d7 = CALL v18c6, v18a7, v18c2, v18cf, v18d2, v18cf, v18cb(0x0)
    0x18dd: v18dd = ISZERO v18d7
    0x18de: v18de = ISZERO v18dd
    0x18df: v18df(0x18e7) = CONST 
    0x18e2: JUMPI v18df(0x18e7), v18de

    Begin block 0x18e3
    prev=[0x1853], succ=[]
    =================================
    0x18e3: v18e3(0x0) = CONST 
    0x18e6: REVERT v18e3(0x0), v18e3(0x0)

    Begin block 0x18e7
    prev=[0x1853], succ=[]
    =================================
    0x18e8: RETURNPRIVATE v183carg0

}

function fallback()() public {
    Begin block 0x1b7
    prev=[], succ=[0x1cd, 0x1d6]
    =================================
    0x1b8: v1b8(0x3) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bd: v1bd = SLOAD v1b8(0x3)
    0x1bf: v1bf(0x100) = CONST 
    0x1c2: v1c2(0x1) = EXP v1bf(0x100), v1ba(0x0)
    0x1c4: v1c4 = DIV v1bd, v1c2(0x1)
    0x1c5: v1c5(0xff) = CONST 
    0x1c7: v1c7 = AND v1c5(0xff), v1c4
    0x1c8: v1c8 = ISZERO v1c7
    0x1c9: v1c9(0x1d6) = CONST 
    0x1cc: JUMPI v1c9(0x1d6), v1c8

    Begin block 0x1cd
    prev=[0x1b7], succ=[0x1d5]
    =================================
    0x1cd: v1cd(0x1d5) = CONST 
    0x1d0: v1d0 = CALLER 
    0x1d1: v1d1(0x900) = CONST 
    0x1d4: CALLPRIVATE v1d1(0x900), v1d0, v1cd(0x1d5)

    Begin block 0x1d5
    prev=[0x1cd], succ=[0x1d6]
    =================================
    0x33ee: v33ee(0x1d6) = CONST 
    0x340e: JUMP v33ee(0x1d6)

    Begin block 0x1d6
    prev=[0x1b7, 0x1d5], succ=[]
    =================================
    0x1d7: STOP 

}

function name()() public {
    Begin block 0x1d8
    prev=[], succ=[0x1df, 0x1e3]
    =================================
    0x1d9: v1d9 = CALLVALUE 
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db(0x1e3) = CONST 
    0x1de: JUMPI v1db(0x1e3), v1da

    Begin block 0x1df
    prev=[0x1d8], succ=[]
    =================================
    0x1df: v1df(0x0) = CONST 
    0x1e2: REVERT v1df(0x0), v1df(0x0)

    Begin block 0x1e3
    prev=[0x1d8], succ=[0xc4b]
    =================================
    0x1e4: v1e4(0x1eb) = CONST 
    0x1e7: v1e7(0xc4b) = CONST 
    0x1ea: JUMP v1e7(0xc4b)

    Begin block 0xc4b
    prev=[0x1e3], succ=[0x1eb]
    =================================
    0xc4c: vc4c(0x60) = CONST 
    0xc4e: vc4e(0x40) = CONST 
    0xc50: vc50 = MLOAD vc4e(0x40)
    0xc53: vc53 = ADD vc50, vc4c(0x60)
    0xc54: vc54(0x40) = CONST 
    0xc56: MSTORE vc54(0x40), vc53
    0xc58: vc58(0x24) = CONST 
    0xc5b: MSTORE vc50, vc58(0x24)
    0xc5c: vc5c(0x20) = CONST 
    0xc5e: vc5e = ADD vc5c(0x20), vc50
    0xc5f: vc5f(0x70726549434f20666f722048756d616e734f6e6c792e4e6574776f726b206f6e) = CONST 
    0xc81: MSTORE vc5e, vc5f(0x70726549434f20666f722048756d616e734f6e6c792e4e6574776f726b206f6e)
    0xc82: vc82(0x20) = CONST 
    0xc84: vc84 = ADD vc82(0x20), vc5e
    0xc85: vc85(0x2045544800000000000000000000000000000000000000000000000000000000) = CONST 
    0xca7: MSTORE vc84, vc85(0x2045544800000000000000000000000000000000000000000000000000000000)
    0xcaa: JUMP v1e4(0x1eb)

    Begin block 0x1eb
    prev=[0xc4b], succ=[0x210]
    =================================
    0x1ec: v1ec(0x40) = CONST 
    0x1ee: v1ee = MLOAD v1ec(0x40)
    0x1f1: v1f1(0x20) = CONST 
    0x1f3: v1f3 = ADD v1f1(0x20), v1ee
    0x1f6: v1f6 = SUB v1f3, v1ee
    0x1f8: MSTORE v1ee, v1f6
    0x1fc: v1fc = MLOAD vc50
    0x1fe: MSTORE v1f3, v1fc
    0x1ff: v1ff(0x20) = CONST 
    0x201: v201 = ADD v1ff(0x20), v1f3
    0x205: v205 = MLOAD vc50
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), vc50
    0x20e: v20e(0x0) = CONST 
    0x3dee: v3dee(0x210) = CONST 
    0x3e0e: JUMP v3dee(0x210)

    Begin block 0x210
    prev=[0x1eb, 0x219], succ=[0x219, 0x22b]
    =================================
    0x210_0x0: v210_0 = PHI v20e(0x0), v224
    0x213: v213 = LT v210_0, v205
    0x214: v214 = ISZERO v213
    0x215: v215(0x22b) = CONST 
    0x218: JUMPI v215(0x22b), v214

    Begin block 0x219
    prev=[0x210], succ=[0x210]
    =================================
    0x219_0x0: v219_0 = PHI v20e(0x0), v224
    0x21b: v21b = ADD v209, v219_0
    0x21c: v21c = MLOAD v21b
    0x21f: v21f = ADD v201, v219_0
    0x220: MSTORE v21f, v21c
    0x221: v221(0x20) = CONST 
    0x224: v224 = ADD v219_0, v221(0x20)
    0x227: v227(0x210) = CONST 
    0x22a: JUMP v227(0x210)

    Begin block 0x22b
    prev=[0x210], succ=[0x23f, 0x258]
    =================================
    0x234: v234 = ADD v205, v201
    0x236: v236(0x1f) = CONST 
    0x238: v238 = AND v236(0x1f), v205
    0x23a: v23a = ISZERO v238
    0x23b: v23b(0x258) = CONST 
    0x23e: JUMPI v23b(0x258), v23a

    Begin block 0x23f
    prev=[0x22b], succ=[0x258]
    =================================
    0x241: v241 = SUB v234, v238
    0x243: v243 = MLOAD v241
    0x244: v244(0x1) = CONST 
    0x247: v247(0x20) = CONST 
    0x249: v249 = SUB v247(0x20), v238
    0x24a: v24a(0x100) = CONST 
    0x24d: v24d = EXP v24a(0x100), v249
    0x24e: v24e = SUB v24d, v244(0x1)
    0x24f: v24f = NOT v24e
    0x250: v250 = AND v24f, v243
    0x252: MSTORE v241, v250
    0x253: v253(0x20) = CONST 
    0x255: v255 = ADD v253(0x20), v241
    0x47ee: v47ee(0x258) = CONST 
    0x480e: JUMP v47ee(0x258)

    Begin block 0x258
    prev=[0x22b, 0x23f], succ=[]
    =================================
    0x258_0x1: v258_1 = PHI v234, v255
    0x25e: v25e(0x40) = CONST 
    0x260: v260 = MLOAD v25e(0x40)
    0x263: v263 = SUB v258_1, v260
    0x265: RETURN v260, v263

}

function preICOregulations()() public {
    Begin block 0x266
    prev=[], succ=[0x26d, 0x271]
    =================================
    0x267: v267 = CALLVALUE 
    0x268: v268 = ISZERO v267
    0x269: v269(0x271) = CONST 
    0x26c: JUMPI v269(0x271), v268

    Begin block 0x26d
    prev=[0x266], succ=[]
    =================================
    0x26d: v26d(0x0) = CONST 
    0x270: REVERT v26d(0x0), v26d(0x0)

    Begin block 0x271
    prev=[0x266], succ=[0xcab]
    =================================
    0x272: v272(0x279) = CONST 
    0x275: v275(0xcab) = CONST 
    0x278: JUMP v275(0xcab)

    Begin block 0xcab
    prev=[0x271], succ=[0x18e9]
    =================================
    0xcac: vcac(0xcb3) = CONST 
    0xcaf: vcaf(0x18e9) = CONST 
    0xcb2: JUMP vcaf(0x18e9)

    Begin block 0x18e9
    prev=[0xcab], succ=[0xcb3]
    =================================
    0x18ea: v18ea(0x20) = CONST 
    0x18ec: v18ec(0x40) = CONST 
    0x18ee: v18ee = MLOAD v18ec(0x40)
    0x18f1: v18f1 = ADD v18ee, v18ea(0x20)
    0x18f2: v18f2(0x40) = CONST 
    0x18f4: MSTORE v18f2(0x40), v18f1
    0x18f6: v18f6(0x0) = CONST 
    0x18f9: MSTORE v18ee, v18f6(0x0)
    0x18fc: JUMP vcac(0xcb3)

    Begin block 0xcb3
    prev=[0x18e9], succ=[0x279]
    =================================
    0xcb4: vcb4(0xe0) = CONST 
    0xcb6: vcb6(0x40) = CONST 
    0xcb8: vcb8 = MLOAD vcb6(0x40)
    0xcbb: vcbb = ADD vcb8, vcb4(0xe0)
    0xcbc: vcbc(0x40) = CONST 
    0xcbe: MSTORE vcbc(0x40), vcbb
    0xcc0: vcc0(0xbf) = CONST 
    0xcc3: MSTORE vcb8, vcc0(0xbf)
    0xcc4: vcc4(0x20) = CONST 
    0xcc6: vcc6 = ADD vcc4(0x20), vcb8
    0xcc7: vcc7(0x18fe) = CONST 
    0xcca: vcca(0xbf) = CONST 
    0xccd: CODECOPY vcc6, vcc7(0x18fe), vcca(0xbf)
    0xcd1: JUMP v272(0x279)

    Begin block 0x279
    prev=[0xcb3], succ=[0x29e]
    =================================
    0x27a: v27a(0x40) = CONST 
    0x27c: v27c = MLOAD v27a(0x40)
    0x27f: v27f(0x20) = CONST 
    0x281: v281 = ADD v27f(0x20), v27c
    0x284: v284 = SUB v281, v27c
    0x286: MSTORE v27c, v284
    0x28a: v28a = MLOAD vcb8
    0x28c: MSTORE v281, v28a
    0x28d: v28d(0x20) = CONST 
    0x28f: v28f = ADD v28d(0x20), v281
    0x293: v293 = MLOAD vcb8
    0x295: v295(0x20) = CONST 
    0x297: v297 = ADD v295(0x20), vcb8
    0x29c: v29c(0x0) = CONST 
    0x51ee: v51ee(0x29e) = CONST 
    0x520e: JUMP v51ee(0x29e)

    Begin block 0x29e
    prev=[0x279, 0x2a7], succ=[0x2a7, 0x2b9]
    =================================
    0x29e_0x0: v29e_0 = PHI v29c(0x0), v2b2
    0x2a1: v2a1 = LT v29e_0, v293
    0x2a2: v2a2 = ISZERO v2a1
    0x2a3: v2a3(0x2b9) = CONST 
    0x2a6: JUMPI v2a3(0x2b9), v2a2

    Begin block 0x2a7
    prev=[0x29e], succ=[0x29e]
    =================================
    0x2a7_0x0: v2a7_0 = PHI v29c(0x0), v2b2
    0x2a9: v2a9 = ADD v297, v2a7_0
    0x2aa: v2aa = MLOAD v2a9
    0x2ad: v2ad = ADD v28f, v2a7_0
    0x2ae: MSTORE v2ad, v2aa
    0x2af: v2af(0x20) = CONST 
    0x2b2: v2b2 = ADD v2a7_0, v2af(0x20)
    0x2b5: v2b5(0x29e) = CONST 
    0x2b8: JUMP v2b5(0x29e)

    Begin block 0x2b9
    prev=[0x29e], succ=[0x2cd, 0x2e6]
    =================================
    0x2c2: v2c2 = ADD v293, v28f
    0x2c4: v2c4(0x1f) = CONST 
    0x2c6: v2c6 = AND v2c4(0x1f), v293
    0x2c8: v2c8 = ISZERO v2c6
    0x2c9: v2c9(0x2e6) = CONST 
    0x2cc: JUMPI v2c9(0x2e6), v2c8

    Begin block 0x2cd
    prev=[0x2b9], succ=[0x2e6]
    =================================
    0x2cf: v2cf = SUB v2c2, v2c6
    0x2d1: v2d1 = MLOAD v2cf
    0x2d2: v2d2(0x1) = CONST 
    0x2d5: v2d5(0x20) = CONST 
    0x2d7: v2d7 = SUB v2d5(0x20), v2c6
    0x2d8: v2d8(0x100) = CONST 
    0x2db: v2db = EXP v2d8(0x100), v2d7
    0x2dc: v2dc = SUB v2db, v2d2(0x1)
    0x2dd: v2dd = NOT v2dc
    0x2de: v2de = AND v2dd, v2d1
    0x2e0: MSTORE v2cf, v2de
    0x2e1: v2e1(0x20) = CONST 
    0x2e3: v2e3 = ADD v2e1(0x20), v2cf
    0x5bee: v5bee(0x2e6) = CONST 
    0x5c0e: JUMP v5bee(0x2e6)

    Begin block 0x2e6
    prev=[0x2b9, 0x2cd], succ=[]
    =================================
    0x2e6_0x1: v2e6_1 = PHI v2c2, v2e3
    0x2ec: v2ec(0x40) = CONST 
    0x2ee: v2ee = MLOAD v2ec(0x40)
    0x2f1: v2f1 = SUB v2e6_1, v2ee
    0x2f3: RETURN v2ee, v2f1

}

function totalSupply()() public {
    Begin block 0x2f4
    prev=[], succ=[0x2fb, 0x2ff]
    =================================
    0x2f5: v2f5 = CALLVALUE 
    0x2f6: v2f6 = ISZERO v2f5
    0x2f7: v2f7(0x2ff) = CONST 
    0x2fa: JUMPI v2f7(0x2ff), v2f6

    Begin block 0x2fb
    prev=[0x2f4], succ=[]
    =================================
    0x2fb: v2fb(0x0) = CONST 
    0x2fe: REVERT v2fb(0x0), v2fb(0x0)

    Begin block 0x2ff
    prev=[0x2f4], succ=[0xcd2]
    =================================
    0x300: v300(0x307) = CONST 
    0x303: v303(0xcd2) = CONST 
    0x306: JUMP v303(0xcd2)

    Begin block 0xcd2
    prev=[0x2ff], succ=[0x307]
    =================================
    0xcd3: vcd3(0x0) = CONST 
    0xcd5: vcd5(0x6) = CONST 
    0xcd7: vcd7 = SLOAD vcd5(0x6)
    0xcdb: JUMP v300(0x307)

    Begin block 0x307
    prev=[0xcd2], succ=[]
    =================================
    0x308: v308(0x40) = CONST 
    0x30a: v30a = MLOAD v308(0x40)
    0x30e: MSTORE v30a, vcd7
    0x30f: v30f(0x20) = CONST 
    0x311: v311 = ADD v30f(0x20), v30a
    0x315: v315(0x40) = CONST 
    0x317: v317 = MLOAD v315(0x40)
    0x31a: v31a = SUB v311, v317
    0x31c: RETURN v317, v31a

}

function decimals()() public {
    Begin block 0x31d
    prev=[], succ=[0x324, 0x328]
    =================================
    0x31e: v31e = CALLVALUE 
    0x31f: v31f = ISZERO v31e
    0x320: v320(0x328) = CONST 
    0x323: JUMPI v320(0x328), v31f

    Begin block 0x324
    prev=[0x31d], succ=[]
    =================================
    0x324: v324(0x0) = CONST 
    0x327: REVERT v324(0x0), v324(0x0)

    Begin block 0x328
    prev=[0x31d], succ=[0xcdc]
    =================================
    0x329: v329(0x330) = CONST 
    0x32c: v32c(0xcdc) = CONST 
    0x32f: JUMP v32c(0xcdc)

    Begin block 0xcdc
    prev=[0x328], succ=[0x330]
    =================================
    0xcdd: vcdd(0x12) = CONST 
    0xce0: JUMP v329(0x330)

    Begin block 0x330
    prev=[0xcdc], succ=[]
    =================================
    0x331: v331(0x40) = CONST 
    0x333: v333 = MLOAD v331(0x40)
    0x336: v336(0xff) = CONST 
    0x338: v338 = AND v336(0xff), vcdd(0x12)
    0x339: v339(0xff) = CONST 
    0x33b: v33b = AND v339(0xff), v338
    0x33d: MSTORE v333, v33b
    0x33e: v33e(0x20) = CONST 
    0x340: v340 = ADD v33e(0x20), v333
    0x344: v344(0x40) = CONST 
    0x346: v346 = MLOAD v344(0x40)
    0x349: v349 = SUB v340, v346
    0x34b: RETURN v346, v349

}

function Partial8Send()() public {
    Begin block 0x34c
    prev=[], succ=[0x353, 0x357]
    =================================
    0x34d: v34d = CALLVALUE 
    0x34e: v34e = ISZERO v34d
    0x34f: v34f(0x357) = CONST 
    0x352: JUMPI v34f(0x357), v34e

    Begin block 0x353
    prev=[0x34c], succ=[]
    =================================
    0x353: v353(0x0) = CONST 
    0x356: REVERT v353(0x0), v353(0x0)

    Begin block 0x357
    prev=[0x34c], succ=[0xce1]
    =================================
    0x358: v358(0x35f) = CONST 
    0x35b: v35b(0xce1) = CONST 
    0x35e: JUMP v35b(0xce1)

    Begin block 0xce1
    prev=[0x357], succ=[0xd38, 0xd3c]
    =================================
    0xce2: vce2(0x3) = CONST 
    0xce6: vce6 = SLOAD vce2(0x3)
    0xce8: vce8(0x100) = CONST 
    0xceb: vceb(0x1000000) = EXP vce8(0x100), vce2(0x3)
    0xced: vced = DIV vce6, vceb(0x1000000)
    0xcee: vcee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd03: vd03 = AND vcee(0xffffffffffffffffffffffffffffffffffffffff), vced
    0xd04: vd04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd19: vd19 = AND vd04(0xffffffffffffffffffffffffffffffffffffffff), vd03
    0xd1a: vd1a = CALLER 
    0xd1b: vd1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd30: vd30 = AND vd1b(0xffffffffffffffffffffffffffffffffffffffff), vd1a
    0xd31: vd31 = EQ vd30, vd19
    0xd32: vd32 = ISZERO vd31
    0xd33: vd33 = ISZERO vd32
    0xd34: vd34(0xd3c) = CONST 
    0xd37: JUMPI vd34(0xd3c), vd33

    Begin block 0xd38
    prev=[0xce1], succ=[]
    =================================
    0xd38: vd38(0x0) = CONST 
    0xd3b: REVERT vd38(0x0), vd38(0x0)

    Begin block 0xd3c
    prev=[0xce1], succ=[0x35f]
    =================================
    0xd3d: vd3d(0x3) = CONST 
    0xd41: vd41 = SLOAD vd3d(0x3)
    0xd43: vd43(0x100) = CONST 
    0xd46: vd46(0x1000000) = EXP vd43(0x100), vd3d(0x3)
    0xd48: vd48 = DIV vd41, vd46(0x1000000)
    0xd49: vd49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5e: vd5e = AND vd49(0xffffffffffffffffffffffffffffffffffffffff), vd48
    0xd5f: vd5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd74: vd74 = AND vd5f(0xffffffffffffffffffffffffffffffffffffffff), vd5e
    0xd75: vd75(0x8fc) = CONST 
    0xd78: vd78(0xde0b6b3a7640000) = CONST 
    0xd81: vd81 = ADDRESS 
    0xd82: vd82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd97: vd97 = AND vd82(0xffffffffffffffffffffffffffffffffffffffff), vd81
    0xd98: vd98 = BALANCE vd97
    0xd99: vd99 = SUB vd98, vd78(0xde0b6b3a7640000)
    0xd9c: vd9c = ISZERO vd99
    0xd9d: vd9d = MUL vd9c, vd75(0x8fc)
    0xd9f: vd9f(0x40) = CONST 
    0xda1: vda1 = MLOAD vd9f(0x40)
    0xda2: vda2(0x0) = CONST 
    0xda4: vda4(0x40) = CONST 
    0xda6: vda6 = MLOAD vda4(0x40)
    0xda9: vda9 = SUB vda1, vda6
    0xdae: vdae = CALL vd9d, vd74, vd99, vda6, vda9, vda6, vda2(0x0)
    0xdb5: JUMP v358(0x35f)

    Begin block 0x35f
    prev=[0xd3c], succ=[]
    =================================
    0x360: STOP 

}

function tokenCreationMinConversion()() public {
    Begin block 0x361
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x362: v362 = CALLVALUE 
    0x363: v363 = ISZERO v362
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x361], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x361], succ=[0xdb6]
    =================================
    0x36d: v36d(0x374) = CONST 
    0x370: v370(0xdb6) = CONST 
    0x373: JUMP v370(0xdb6)

    Begin block 0xdb6
    prev=[0x36c], succ=[0x374]
    =================================
    0xdb7: vdb7(0x3e8) = CONST 
    0xdba: vdba(0xde0b6b3a7640000) = CONST 
    0xdc3: vdc3(0x3635c9adc5dea00000) = MUL vdba(0xde0b6b3a7640000), vdb7(0x3e8)
    0xdc5: JUMP v36d(0x374)

    Begin block 0x374
    prev=[0xdb6], succ=[]
    =================================
    0x375: v375(0x40) = CONST 
    0x377: v377 = MLOAD v375(0x40)
    0x37b: MSTORE v377, vdc3(0x3635c9adc5dea00000)
    0x37c: v37c(0x20) = CONST 
    0x37e: v37e = ADD v37c(0x20), v377
    0x382: v382(0x40) = CONST 
    0x384: v384 = MLOAD v382(0x40)
    0x387: v387 = SUB v37e, v384
    0x389: RETURN v384, v387

}

function oneday()() public {
    Begin block 0x38a
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38c: v38c = ISZERO v38b
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x38a], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x38a], succ=[0xdc6]
    =================================
    0x396: v396(0x39d) = CONST 
    0x399: v399(0xdc6) = CONST 
    0x39c: JUMP v399(0xdc6)

    Begin block 0xdc6
    prev=[0x395], succ=[0x39d]
    =================================
    0xdc7: vdc7(0x1412) = CONST 
    0xdcb: JUMP v396(0x39d)

    Begin block 0x39d
    prev=[0xdc6], succ=[]
    =================================
    0x39e: v39e(0x40) = CONST 
    0x3a0: v3a0 = MLOAD v39e(0x40)
    0x3a4: MSTORE v3a0, vdc7(0x1412)
    0x3a5: v3a5(0x20) = CONST 
    0x3a7: v3a7 = ADD v3a5(0x20), v3a0
    0x3ab: v3ab(0x40) = CONST 
    0x3ad: v3ad = MLOAD v3ab(0x40)
    0x3b0: v3b0 = SUB v3a7, v3ad
    0x3b2: RETURN v3ad, v3b0

}

function migrate(uint256)() public {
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
    prev=[0x3b3], succ=[0xdcc]
    =================================
    0x3bf: v3bf(0x3d4) = CONST 
    0x3c2: v3c2(0x4) = CONST 
    0x3c6: v3c6 = CALLDATALOAD v3c2(0x4)
    0x3c8: v3c8(0x20) = CONST 
    0x3ca: v3ca(0x24) = ADD v3c8(0x20), v3c2(0x4)
    0x3d0: v3d0(0xdcc) = CONST 
    0x3d3: JUMP v3d0(0xdcc)

    Begin block 0xdcc
    prev=[0x3be], succ=[0xde2, 0xde6]
    =================================
    0xdcd: vdcd(0x3) = CONST 
    0xdcf: vdcf(0x2) = CONST 
    0xdd2: vdd2 = SLOAD vdcd(0x3)
    0xdd4: vdd4(0x100) = CONST 
    0xdd7: vdd7(0x10000) = EXP vdd4(0x100), vdcf(0x2)
    0xdd9: vdd9 = DIV vdd2, vdd7(0x10000)
    0xdda: vdda(0xff) = CONST 
    0xddc: vddc = AND vdda(0xff), vdd9
    0xddd: vddd = ISZERO vddc
    0xdde: vdde(0xde6) = CONST 
    0xde1: JUMPI vdde(0xde6), vddd

    Begin block 0xde2
    prev=[0xdcc], succ=[]
    =================================
    0xde2: vde2(0x0) = CONST 
    0xde5: REVERT vde2(0x0), vde2(0x0)

    Begin block 0xde6
    prev=[0xdcc], succ=[0xdf0, 0xdf4]
    =================================
    0xde7: vde7(0x0) = CONST 
    0xdea: vdea = EQ v3c6, vde7(0x0)
    0xdeb: vdeb = ISZERO vdea
    0xdec: vdec(0xdf4) = CONST 
    0xdef: JUMPI vdec(0xdf4), vdeb

    Begin block 0xdf0
    prev=[0xde6], succ=[]
    =================================
    0xdf0: vdf0(0x0) = CONST 
    0xdf3: REVERT vdf0(0x0), vdf0(0x0)

    Begin block 0xdf4
    prev=[0xde6], succ=[0xe3c, 0xe40]
    =================================
    0xdf5: vdf5(0x8) = CONST 
    0xdf7: vdf7(0x0) = CONST 
    0xdf9: vdf9 = CALLER 
    0xdfa: vdfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0f: ve0f = AND vdfa(0xffffffffffffffffffffffffffffffffffffffff), vdf9
    0xe10: ve10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe25: ve25 = AND ve10(0xffffffffffffffffffffffffffffffffffffffff), ve0f
    0xe27: MSTORE vdf7(0x0), ve25
    0xe28: ve28(0x20) = CONST 
    0xe2a: ve2a(0x20) = ADD ve28(0x20), vdf7(0x0)
    0xe2d: MSTORE ve2a(0x20), vdf5(0x8)
    0xe2e: ve2e(0x20) = CONST 
    0xe30: ve30(0x40) = ADD ve2e(0x20), ve2a(0x20)
    0xe31: ve31(0x0) = CONST 
    0xe33: ve33 = SHA3 ve31(0x0), ve30(0x40)
    0xe34: ve34 = SLOAD ve33
    0xe36: ve36 = GT v3c6, ve34
    0xe37: ve37 = ISZERO ve36
    0xe38: ve38(0xe40) = CONST 
    0xe3b: JUMPI ve38(0xe40), ve37

    Begin block 0xe3c
    prev=[0xdf4], succ=[]
    =================================
    0xe3c: ve3c(0x0) = CONST 
    0xe3f: REVERT ve3c(0x0), ve3c(0x0)

    Begin block 0xe40
    prev=[0xdf4], succ=[0x3d4]
    =================================
    0xe42: ve42(0x8) = CONST 
    0xe44: ve44(0x0) = CONST 
    0xe46: ve46 = CALLER 
    0xe47: ve47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5c: ve5c = AND ve47(0xffffffffffffffffffffffffffffffffffffffff), ve46
    0xe5d: ve5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe72: ve72 = AND ve5d(0xffffffffffffffffffffffffffffffffffffffff), ve5c
    0xe74: MSTORE ve44(0x0), ve72
    0xe75: ve75(0x20) = CONST 
    0xe77: ve77(0x20) = ADD ve75(0x20), ve44(0x0)
    0xe7a: MSTORE ve77(0x20), ve42(0x8)
    0xe7b: ve7b(0x20) = CONST 
    0xe7d: ve7d(0x40) = ADD ve7b(0x20), ve77(0x20)
    0xe7e: ve7e(0x0) = CONST 
    0xe80: ve80 = SHA3 ve7e(0x0), ve7d(0x40)
    0xe81: ve81(0x0) = CONST 
    0xe85: ve85 = SLOAD ve80
    0xe86: ve86 = SUB ve85, v3c6
    0xe8c: SSTORE ve80, ve86
    0xe8f: ve8f(0x6) = CONST 
    0xe91: ve91(0x0) = CONST 
    0xe95: ve95 = SLOAD ve8f(0x6)
    0xe96: ve96 = SUB ve95, v3c6
    0xe9c: SSTORE ve8f(0x6), ve96
    0xe9f: ve9f(0xa) = CONST 
    0xea1: vea1(0x0) = CONST 
    0xea5: vea5 = SLOAD ve9f(0xa)
    0xea6: vea6 = ADD vea5, v3c6
    0xeac: SSTORE ve9f(0xa), vea6
    0xeaf: JUMP v3bf(0x3d4)

    Begin block 0x3d4
    prev=[0xe40], succ=[]
    =================================
    0x3d5: STOP 

}

function onehour()() public {
    Begin block 0x3d6
    prev=[], succ=[0x3dd, 0x3e1]
    =================================
    0x3d7: v3d7 = CALLVALUE 
    0x3d8: v3d8 = ISZERO v3d7
    0x3d9: v3d9(0x3e1) = CONST 
    0x3dc: JUMPI v3d9(0x3e1), v3d8

    Begin block 0x3dd
    prev=[0x3d6], succ=[]
    =================================
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: REVERT v3dd(0x0), v3dd(0x0)

    Begin block 0x3e1
    prev=[0x3d6], succ=[0xeb0]
    =================================
    0x3e2: v3e2(0x3e9) = CONST 
    0x3e5: v3e5(0xeb0) = CONST 
    0x3e8: JUMP v3e5(0xeb0)

    Begin block 0xeb0
    prev=[0x3e1], succ=[0x3e9]
    =================================
    0xeb1: veb1(0xda) = CONST 
    0xeb4: JUMP v3e2(0x3e9)

    Begin block 0x3e9
    prev=[0xeb0], succ=[]
    =================================
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: v3ec = MLOAD v3ea(0x40)
    0x3f0: MSTORE v3ec, veb1(0xda)
    0x3f1: v3f1(0x20) = CONST 
    0x3f3: v3f3 = ADD v3f1(0x20), v3ec
    0x3f7: v3f7(0x40) = CONST 
    0x3f9: v3f9 = MLOAD v3f7(0x40)
    0x3fc: v3fc = SUB v3f3, v3f9
    0x3fe: RETURN v3f9, v3fc

}

function hon1ninja()() public {
    Begin block 0x3ff
    prev=[], succ=[0x406, 0x40a]
    =================================
    0x400: v400 = CALLVALUE 
    0x401: v401 = ISZERO v400
    0x402: v402(0x40a) = CONST 
    0x405: JUMPI v402(0x40a), v401

    Begin block 0x406
    prev=[0x3ff], succ=[]
    =================================
    0x406: v406(0x0) = CONST 
    0x409: REVERT v406(0x0), v406(0x0)

    Begin block 0x40a
    prev=[0x3ff], succ=[0xeb5]
    =================================
    0x40b: v40b(0x412) = CONST 
    0x40e: v40e(0xeb5) = CONST 
    0x411: JUMP v40e(0xeb5)

    Begin block 0xeb5
    prev=[0x40a], succ=[0x412]
    =================================
    0xeb6: veb6(0x3) = CONST 
    0xeba: veba = SLOAD veb6(0x3)
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1000000) = EXP vebc(0x100), veb6(0x3)
    0xec1: vec1 = DIV veba, vebf(0x1000000)
    0xec2: vec2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed7: ved7 = AND vec2(0xffffffffffffffffffffffffffffffffffffffff), vec1
    0xed9: JUMP v40b(0x412)

    Begin block 0x412
    prev=[0xeb5], succ=[]
    =================================
    0x413: v413(0x40) = CONST 
    0x415: v415 = MLOAD v413(0x40)
    0x418: v418(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42d: v42d = AND v418(0xffffffffffffffffffffffffffffffffffffffff), ved7
    0x42e: v42e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x443: v443 = AND v42e(0xffffffffffffffffffffffffffffffffffffffff), v42d
    0x445: MSTORE v415, v443
    0x446: v446(0x20) = CONST 
    0x448: v448 = ADD v446(0x20), v415
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x451: v451 = SUB v448, v44e
    0x453: RETURN v44e, v451

}

function finalize()() public {
    Begin block 0x454
    prev=[], succ=[0x45b, 0x45f]
    =================================
    0x455: v455 = CALLVALUE 
    0x456: v456 = ISZERO v455
    0x457: v457(0x45f) = CONST 
    0x45a: JUMPI v457(0x45f), v456

    Begin block 0x45b
    prev=[0x454], succ=[]
    =================================
    0x45b: v45b(0x0) = CONST 
    0x45e: REVERT v45b(0x0), v45b(0x0)

    Begin block 0x45f
    prev=[0x454], succ=[0xeda]
    =================================
    0x460: v460(0x467) = CONST 
    0x463: v463(0xeda) = CONST 
    0x466: JUMP v463(0xeda)

    Begin block 0xeda
    prev=[0x45f], succ=[0xf34, 0xf86]
    =================================
    0xedb: vedb(0x0) = CONST 
    0xedd: vedd(0x5) = CONST 
    0xedf: vedf(0x0) = CONST 
    0xee2: vee2 = SLOAD vedd(0x5)
    0xee4: vee4(0x100) = CONST 
    0xee7: vee7(0x1) = EXP vee4(0x100), vedf(0x0)
    0xee9: vee9 = DIV vee2, vee7(0x1)
    0xeea: veea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeff: veff = AND veea(0xffffffffffffffffffffffffffffffffffffffff), vee9
    0xf00: vf00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf15: vf15 = AND vf00(0xffffffffffffffffffffffffffffffffffffffff), veff
    0xf16: vf16 = CALLER 
    0xf17: vf17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2c: vf2c = AND vf17(0xffffffffffffffffffffffffffffffffffffffff), vf16
    0xf2d: vf2d = EQ vf2c, vf15
    0xf2e: vf2e = ISZERO vf2d
    0xf30: vf30(0xf86) = CONST 
    0xf33: JUMPI vf30(0xf86), vf2e

    Begin block 0xf34
    prev=[0xeda], succ=[0xf86]
    =================================
    0xf35: vf35(0x3) = CONST 
    0xf39: vf39 = SLOAD vf35(0x3)
    0xf3b: vf3b(0x100) = CONST 
    0xf3e: vf3e(0x1000000) = EXP vf3b(0x100), vf35(0x3)
    0xf40: vf40 = DIV vf39, vf3e(0x1000000)
    0xf41: vf41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf56: vf56 = AND vf41(0xffffffffffffffffffffffffffffffffffffffff), vf40
    0xf57: vf57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6c: vf6c = AND vf57(0xffffffffffffffffffffffffffffffffffffffff), vf56
    0xf6d: vf6d = CALLER 
    0xf6e: vf6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf83: vf83 = AND vf6e(0xffffffffffffffffffffffffffffffffffffffff), vf6d
    0xf84: vf84 = EQ vf83, vf6c
    0xf85: vf85 = ISZERO vf84
    0xa1ee: va1ee(0xf86) = CONST 
    0xa20e: JUMP va1ee(0xf86)

    Begin block 0xf86
    prev=[0xeda, 0xf34], succ=[0xf8c, 0xfdf]
    =================================
    0xf86_0x0: vf86_0 = PHI vf2e, vf85
    0xf88: vf88(0xfdf) = CONST 
    0xf8b: JUMPI vf88(0xfdf), vf86_0

    Begin block 0xf8c
    prev=[0xf86], succ=[0xfdf]
    =================================
    0xf8d: vf8d(0x4) = CONST 
    0xf8f: vf8f(0x0) = CONST 
    0xf92: vf92 = SLOAD vf8d(0x4)
    0xf94: vf94(0x100) = CONST 
    0xf97: vf97(0x1) = EXP vf94(0x100), vf8f(0x0)
    0xf99: vf99 = DIV vf92, vf97(0x1)
    0xf9a: vf9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfaf: vfaf = AND vf9a(0xffffffffffffffffffffffffffffffffffffffff), vf99
    0xfb0: vfb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc5: vfc5 = AND vfb0(0xffffffffffffffffffffffffffffffffffffffff), vfaf
    0xfc6: vfc6 = CALLER 
    0xfc7: vfc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdc: vfdc = AND vfc7(0xffffffffffffffffffffffffffffffffffffffff), vfc6
    0xfdd: vfdd = EQ vfdc, vfc5
    0xfde: vfde = ISZERO vfdd
    0xabee: vabee(0xfdf) = CONST 
    0xac0e: JUMP vabee(0xfdf)

    Begin block 0xfdf
    prev=[0xf86, 0xf8c], succ=[0xfe5, 0xfe9]
    =================================
    0xfdf_0x0: vfdf_0 = PHI vf2e, vf85, vfde
    0xfe0: vfe0 = ISZERO vfdf_0
    0xfe1: vfe1(0xfe9) = CONST 
    0xfe4: JUMPI vfe1(0xfe9), vfe0

    Begin block 0xfe5
    prev=[0xfdf], succ=[]
    =================================
    0xfe5: vfe5(0x0) = CONST 
    0xfe8: REVERT vfe5(0x0), vfe5(0x0)

    Begin block 0xfe9
    prev=[0xfdf], succ=[0x1078, 0x107c]
    =================================
    0xfea: vfea(0x0) = CONST 
    0xfec: vfec(0x3) = CONST 
    0xfee: vfee(0x0) = CONST 
    0xff0: vff0(0x100) = CONST 
    0xff3: vff3(0x1) = EXP vff0(0x100), vfee(0x0)
    0xff5: vff5 = SLOAD vfec(0x3)
    0xff7: vff7(0xff) = CONST 
    0xff9: vff9(0xff) = MUL vff7(0xff), vff3(0x1)
    0xffa: vffa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vff9(0xff)
    0xffb: vffb = AND vffa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vff5
    0xffe: vffe(0x1) = ISZERO vfea(0x0)
    0xfff: vfff(0x0) = ISZERO vffe(0x1)
    0x1000: v1000(0x0) = MUL vfff(0x0), vff3(0x1)
    0x1001: v1001 = OR v1000(0x0), vffb
    0x1003: SSTORE vfec(0x3), v1001
    0x1005: v1005(0x3) = CONST 
    0x1009: v1009 = SLOAD v1005(0x3)
    0x100b: v100b(0x100) = CONST 
    0x100e: v100e(0x1000000) = EXP v100b(0x100), v1005(0x3)
    0x1010: v1010 = DIV v1009, v100e(0x1000000)
    0x1011: v1011(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1026: v1026 = AND v1011(0xffffffffffffffffffffffffffffffffffffffff), v1010
    0x1027: v1027(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103c: v103c = AND v1027(0xffffffffffffffffffffffffffffffffffffffff), v1026
    0x103d: v103d(0x8fc) = CONST 
    0x1040: v1040 = ADDRESS 
    0x1041: v1041(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1056: v1056 = AND v1041(0xffffffffffffffffffffffffffffffffffffffff), v1040
    0x1057: v1057 = BALANCE v1056
    0x105a: v105a = ISZERO v1057
    0x105b: v105b = MUL v105a, v103d(0x8fc)
    0x105d: v105d(0x40) = CONST 
    0x105f: v105f = MLOAD v105d(0x40)
    0x1060: v1060(0x0) = CONST 
    0x1062: v1062(0x40) = CONST 
    0x1064: v1064 = MLOAD v1062(0x40)
    0x1067: v1067 = SUB v105f, v1064
    0x106c: v106c = CALL v105b, v103c, v1057, v1064, v1067, v1064, v1060(0x0)
    0x1072: v1072 = ISZERO v106c
    0x1073: v1073 = ISZERO v1072
    0x1074: v1074(0x107c) = CONST 
    0x1077: JUMPI v1074(0x107c), v1073

    Begin block 0x1078
    prev=[0xfe9], succ=[]
    =================================
    0x1078: v1078(0x0) = CONST 
    0x107b: REVERT v1078(0x0), v1078(0x0)

    Begin block 0x107c
    prev=[0xfe9], succ=[0x467]
    =================================
    0x107d: v107d(0x6) = CONST 
    0x107f: v107f = SLOAD v107d(0x6)
    0x1080: v1080(0x3e8) = CONST 
    0x1083: v1083(0x3bed75f319bd1ae00000) = CONST 
    0x108e: v108e(0xea1794bd9c8ab0fb000000) = MUL v1083(0x3bed75f319bd1ae00000), v1080(0x3e8)
    0x108f: v108f = SUB v108e(0xea1794bd9c8ab0fb000000), v107f
    0x1093: v1093(0x6) = CONST 
    0x1095: v1095(0x0) = CONST 
    0x1099: v1099 = SLOAD v1093(0x6)
    0x109a: v109a = ADD v1099, v108f
    0x10a0: SSTORE v1093(0x6), v109a
    0x10a3: v10a3(0x8) = CONST 
    0x10a5: v10a5(0x0) = CONST 
    0x10a7: v10a7(0x5) = CONST 
    0x10a9: v10a9(0x0) = CONST 
    0x10ac: v10ac = SLOAD v10a7(0x5)
    0x10ae: v10ae(0x100) = CONST 
    0x10b1: v10b1(0x1) = EXP v10ae(0x100), v10a9(0x0)
    0x10b3: v10b3 = DIV v10ac, v10b1(0x1)
    0x10b4: v10b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c9: v10c9 = AND v10b4(0xffffffffffffffffffffffffffffffffffffffff), v10b3
    0x10ca: v10ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10df: v10df = AND v10ca(0xffffffffffffffffffffffffffffffffffffffff), v10c9
    0x10e0: v10e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f5: v10f5 = AND v10e0(0xffffffffffffffffffffffffffffffffffffffff), v10df
    0x10f7: MSTORE v10a5(0x0), v10f5
    0x10f8: v10f8(0x20) = CONST 
    0x10fa: v10fa(0x20) = ADD v10f8(0x20), v10a5(0x0)
    0x10fd: MSTORE v10fa(0x20), v10a3(0x8)
    0x10fe: v10fe(0x20) = CONST 
    0x1100: v1100(0x40) = ADD v10fe(0x20), v10fa(0x20)
    0x1101: v1101(0x0) = CONST 
    0x1103: v1103 = SHA3 v1101(0x0), v1100(0x40)
    0x1104: v1104(0x0) = CONST 
    0x1108: v1108 = SLOAD v1103
    0x1109: v1109 = ADD v1108, v108f
    0x110f: SSTORE v1103, v1109
    0x1111: v1111(0x5) = CONST 
    0x1113: v1113(0x0) = CONST 
    0x1116: v1116 = SLOAD v1111(0x5)
    0x1118: v1118(0x100) = CONST 
    0x111b: v111b(0x1) = EXP v1118(0x100), v1113(0x0)
    0x111d: v111d = DIV v1116, v111b(0x1)
    0x111e: v111e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1133: v1133 = AND v111e(0xffffffffffffffffffffffffffffffffffffffff), v111d
    0x1134: v1134(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1149: v1149 = AND v1134(0xffffffffffffffffffffffffffffffffffffffff), v1133
    0x114a: v114a(0x0) = CONST 
    0x114c: v114c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x116e: v116e(0x40) = CONST 
    0x1170: v1170 = MLOAD v116e(0x40)
    0x1174: MSTORE v1170, v108f
    0x1175: v1175(0x20) = CONST 
    0x1177: v1177 = ADD v1175(0x20), v1170
    0x117b: v117b(0x40) = CONST 
    0x117d: v117d = MLOAD v117b(0x40)
    0x1180: v1180 = SUB v1177, v117d
    0x1182: LOG3 v117d, v1180, v114c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v114a(0x0), v1149
    0x1184: JUMP v460(0x467)

    Begin block 0x467
    prev=[0x107c], succ=[]
    =================================
    0x468: STOP 

}

function blackFridayEndBlock()() public {
    Begin block 0x469
    prev=[], succ=[0x470, 0x474]
    =================================
    0x46a: v46a = CALLVALUE 
    0x46b: v46b = ISZERO v46a
    0x46c: v46c(0x474) = CONST 
    0x46f: JUMPI v46c(0x474), v46b

    Begin block 0x470
    prev=[0x469], succ=[]
    =================================
    0x470: v470(0x0) = CONST 
    0x473: REVERT v470(0x0), v470(0x0)

    Begin block 0x474
    prev=[0x469], succ=[0x1185]
    =================================
    0x475: v475(0x47c) = CONST 
    0x478: v478(0x1185) = CONST 
    0x47b: JUMP v478(0x1185)

    Begin block 0x1185
    prev=[0x474], succ=[0x47c]
    =================================
    0x1186: v1186(0x1) = CONST 
    0x1188: v1188 = SLOAD v1186(0x1)
    0x118a: JUMP v475(0x47c)

    Begin block 0x47c
    prev=[0x1185], succ=[]
    =================================
    0x47d: v47d(0x40) = CONST 
    0x47f: v47f = MLOAD v47d(0x40)
    0x483: MSTORE v47f, v1188
    0x484: v484(0x20) = CONST 
    0x486: v486 = ADD v484(0x20), v47f
    0x48a: v48a(0x40) = CONST 
    0x48c: v48c = MLOAD v48a(0x40)
    0x48f: v48f = SUB v486, v48c
    0x491: RETURN v48c, v48f

}

function migrationMaster()() public {
    Begin block 0x492
    prev=[], succ=[0x499, 0x49d]
    =================================
    0x493: v493 = CALLVALUE 
    0x494: v494 = ISZERO v493
    0x495: v495(0x49d) = CONST 
    0x498: JUMPI v495(0x49d), v494

    Begin block 0x499
    prev=[0x492], succ=[]
    =================================
    0x499: v499(0x0) = CONST 
    0x49c: REVERT v499(0x0), v499(0x0)

    Begin block 0x49d
    prev=[0x492], succ=[0x118b]
    =================================
    0x49e: v49e(0x4a5) = CONST 
    0x4a1: v4a1(0x118b) = CONST 
    0x4a4: JUMP v4a1(0x118b)

    Begin block 0x118b
    prev=[0x49d], succ=[0x4a5]
    =================================
    0x118c: v118c(0x5) = CONST 
    0x118e: v118e(0x0) = CONST 
    0x1191: v1191 = SLOAD v118c(0x5)
    0x1193: v1193(0x100) = CONST 
    0x1196: v1196(0x1) = EXP v1193(0x100), v118e(0x0)
    0x1198: v1198 = DIV v1191, v1196(0x1)
    0x1199: v1199(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ae: v11ae = AND v1199(0xffffffffffffffffffffffffffffffffffffffff), v1198
    0x11b0: JUMP v49e(0x4a5)

    Begin block 0x4a5
    prev=[0x118b], succ=[]
    =================================
    0x4a6: v4a6(0x40) = CONST 
    0x4a8: v4a8 = MLOAD v4a6(0x40)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c0: v4c0 = AND v4ab(0xffffffffffffffffffffffffffffffffffffffff), v11ae
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d6: v4d6 = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0x4d8: MSTORE v4a8, v4d6
    0x4d9: v4d9(0x20) = CONST 
    0x4db: v4db = ADD v4d9(0x20), v4a8
    0x4df: v4df(0x40) = CONST 
    0x4e1: v4e1 = MLOAD v4df(0x40)
    0x4e4: v4e4 = SUB v4db, v4e1
    0x4e6: RETURN v4e1, v4e4

}

function refundTRA()() public {
    Begin block 0x4e7
    prev=[], succ=[0x4ee, 0x4f2]
    =================================
    0x4e8: v4e8 = CALLVALUE 
    0x4e9: v4e9 = ISZERO v4e8
    0x4ea: v4ea(0x4f2) = CONST 
    0x4ed: JUMPI v4ea(0x4f2), v4e9

    Begin block 0x4ee
    prev=[0x4e7], succ=[]
    =================================
    0x4ee: v4ee(0x0) = CONST 
    0x4f1: REVERT v4ee(0x0), v4ee(0x0)

    Begin block 0x4f2
    prev=[0x4e7], succ=[0x4fa]
    =================================
    0x4f3: v4f3(0x4fa) = CONST 
    0x4f6: v4f6(0x11b1) = CONST 
    0x4f9: CALLPRIVATE v4f6(0x11b1), v4f3(0x4fa)

    Begin block 0x4fa
    prev=[0x4f2], succ=[]
    =================================
    0x4fb: STOP 

}

function tokenCreationCap()() public {
    Begin block 0x4fc
    prev=[], succ=[0x503, 0x507]
    =================================
    0x4fd: v4fd = CALLVALUE 
    0x4fe: v4fe = ISZERO v4fd
    0x4ff: v4ff(0x507) = CONST 
    0x502: JUMPI v4ff(0x507), v4fe

    Begin block 0x503
    prev=[0x4fc], succ=[]
    =================================
    0x503: v503(0x0) = CONST 
    0x506: REVERT v503(0x0), v503(0x0)

    Begin block 0x507
    prev=[0x4fc], succ=[0x135b]
    =================================
    0x508: v508(0x50f) = CONST 
    0x50b: v50b(0x135b) = CONST 
    0x50e: JUMP v50b(0x135b)

    Begin block 0x135b
    prev=[0x507], succ=[0x50f]
    =================================
    0x135c: v135c(0x3e8) = CONST 
    0x135f: v135f(0x3bed75f319bd1ae00000) = CONST 
    0x136a: v136a(0xea1794bd9c8ab0fb000000) = MUL v135f(0x3bed75f319bd1ae00000), v135c(0x3e8)
    0x136c: JUMP v508(0x50f)

    Begin block 0x50f
    prev=[0x135b], succ=[]
    =================================
    0x510: v510(0x40) = CONST 
    0x512: v512 = MLOAD v510(0x40)
    0x516: MSTORE v512, v136a(0xea1794bd9c8ab0fb000000)
    0x517: v517(0x20) = CONST 
    0x519: v519 = ADD v517(0x20), v512
    0x51d: v51d(0x40) = CONST 
    0x51f: v51f = MLOAD v51d(0x40)
    0x522: v522 = SUB v519, v51f
    0x524: RETURN v51f, v522

}

function balanceOf(address)() public {
    Begin block 0x525
    prev=[], succ=[0x52c, 0x530]
    =================================
    0x526: v526 = CALLVALUE 
    0x527: v527 = ISZERO v526
    0x528: v528(0x530) = CONST 
    0x52b: JUMPI v528(0x530), v527

    Begin block 0x52c
    prev=[0x525], succ=[]
    =================================
    0x52c: v52c(0x0) = CONST 
    0x52f: REVERT v52c(0x0), v52c(0x0)

    Begin block 0x530
    prev=[0x525], succ=[0x136d]
    =================================
    0x531: v531(0x55c) = CONST 
    0x534: v534(0x4) = CONST 
    0x538: v538 = CALLDATALOAD v534(0x4)
    0x539: v539(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54e: v54e = AND v539(0xffffffffffffffffffffffffffffffffffffffff), v538
    0x550: v550(0x20) = CONST 
    0x552: v552(0x24) = ADD v550(0x20), v534(0x4)
    0x558: v558(0x136d) = CONST 
    0x55b: JUMP v558(0x136d)

    Begin block 0x136d
    prev=[0x530], succ=[0x55c]
    =================================
    0x136e: v136e(0x0) = CONST 
    0x1370: v1370(0x8) = CONST 
    0x1372: v1372(0x0) = CONST 
    0x1375: v1375(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138a: v138a = AND v1375(0xffffffffffffffffffffffffffffffffffffffff), v54e
    0x138b: v138b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a0: v13a0 = AND v138b(0xffffffffffffffffffffffffffffffffffffffff), v138a
    0x13a2: MSTORE v1372(0x0), v13a0
    0x13a3: v13a3(0x20) = CONST 
    0x13a5: v13a5(0x20) = ADD v13a3(0x20), v1372(0x0)
    0x13a8: MSTORE v13a5(0x20), v1370(0x8)
    0x13a9: v13a9(0x20) = CONST 
    0x13ab: v13ab(0x40) = ADD v13a9(0x20), v13a5(0x20)
    0x13ac: v13ac(0x0) = CONST 
    0x13ae: v13ae = SHA3 v13ac(0x0), v13ab(0x40)
    0x13af: v13af = SLOAD v13ae
    0x13b5: JUMP v531(0x55c)

    Begin block 0x55c
    prev=[0x136d], succ=[]
    =================================
    0x55d: v55d(0x40) = CONST 
    0x55f: v55f = MLOAD v55d(0x40)
    0x563: MSTORE v55f, v13af
    0x564: v564(0x20) = CONST 
    0x566: v566 = ADD v564(0x20), v55f
    0x56a: v56a(0x40) = CONST 
    0x56c: v56c = MLOAD v56a(0x40)
    0x56f: v56f = SUB v566, v56c
    0x571: RETURN v56c, v56f

}

function token18KstepCAP()() public {
    Begin block 0x572
    prev=[], succ=[0x579, 0x57d]
    =================================
    0x573: v573 = CALLVALUE 
    0x574: v574 = ISZERO v573
    0x575: v575(0x57d) = CONST 
    0x578: JUMPI v575(0x57d), v574

    Begin block 0x579
    prev=[0x572], succ=[]
    =================================
    0x579: v579(0x0) = CONST 
    0x57c: REVERT v579(0x0), v579(0x0)

    Begin block 0x57d
    prev=[0x572], succ=[0x13b6]
    =================================
    0x57e: v57e(0x585) = CONST 
    0x581: v581(0x13b6) = CONST 
    0x584: JUMP v581(0x13b6)

    Begin block 0x13b6
    prev=[0x57d], succ=[0x585]
    =================================
    0x13b7: v13b7(0x3e8) = CONST 
    0x13ba: v13ba(0x3cfc82e37e9a7400000) = CONST 
    0x13c5: v13c5(0xee3a5f48a68b552000000) = MUL v13ba(0x3cfc82e37e9a7400000), v13b7(0x3e8)
    0x13c6: v13c6(0x3e8) = CONST 
    0x13c9: v13c9(0x10f0cf064dd59200000) = CONST 
    0x13d4: v13d4(0x422ca8b0a00a425000000) = MUL v13c9(0x10f0cf064dd59200000), v13c6(0x3e8)
    0x13d5: v13d5(0x3e8) = CONST 
    0x13d8: v13d8(0x2b5e3af16b18800000) = CONST 
    0x13e2: v13e2(0xa968163f0a57b4000000) = MUL v13d8(0x2b5e3af16b18800000), v13d5(0x3e8)
    0x13e3: v13e3(0x4cc32a1490afbd9000000) = ADD v13e2(0xa968163f0a57b4000000), v13d4(0x422ca8b0a00a425000000)
    0x13e4: v13e4(0x13afd895d373b12b000000) = ADD v13e3(0x4cc32a1490afbd9000000), v13c5(0xee3a5f48a68b552000000)
    0x13e6: JUMP v57e(0x585)

    Begin block 0x585
    prev=[0x13b6], succ=[]
    =================================
    0x586: v586(0x40) = CONST 
    0x588: v588 = MLOAD v586(0x40)
    0x58c: MSTORE v588, v13e4(0x13afd895d373b12b000000)
    0x58d: v58d(0x20) = CONST 
    0x58f: v58f = ADD v58d(0x20), v588
    0x593: v593(0x40) = CONST 
    0x595: v595 = MLOAD v593(0x40)
    0x598: v598 = SUB v58f, v595
    0x59a: RETURN v595, v598

}

function turnmigrate()() public {
    Begin block 0x59b
    prev=[], succ=[0x5a2, 0x5a6]
    =================================
    0x59c: v59c = CALLVALUE 
    0x59d: v59d = ISZERO v59c
    0x59e: v59e(0x5a6) = CONST 
    0x5a1: JUMPI v59e(0x5a6), v59d

    Begin block 0x5a2
    prev=[0x59b], succ=[]
    =================================
    0x5a2: v5a2(0x0) = CONST 
    0x5a5: REVERT v5a2(0x0), v5a2(0x0)

    Begin block 0x5a6
    prev=[0x59b], succ=[0x13e7]
    =================================
    0x5a7: v5a7(0x5ae) = CONST 
    0x5aa: v5aa(0x13e7) = CONST 
    0x5ad: JUMP v5aa(0x13e7)

    Begin block 0x13e7
    prev=[0x5a6], succ=[0x143f, 0x1443]
    =================================
    0x13e8: v13e8(0x5) = CONST 
    0x13ea: v13ea(0x0) = CONST 
    0x13ed: v13ed = SLOAD v13e8(0x5)
    0x13ef: v13ef(0x100) = CONST 
    0x13f2: v13f2(0x1) = EXP v13ef(0x100), v13ea(0x0)
    0x13f4: v13f4 = DIV v13ed, v13f2(0x1)
    0x13f5: v13f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140a: v140a = AND v13f5(0xffffffffffffffffffffffffffffffffffffffff), v13f4
    0x140b: v140b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1420: v1420 = AND v140b(0xffffffffffffffffffffffffffffffffffffffff), v140a
    0x1421: v1421 = CALLER 
    0x1422: v1422(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1437: v1437 = AND v1422(0xffffffffffffffffffffffffffffffffffffffff), v1421
    0x1438: v1438 = EQ v1437, v1420
    0x1439: v1439 = ISZERO v1438
    0x143a: v143a = ISZERO v1439
    0x143b: v143b(0x1443) = CONST 
    0x143e: JUMPI v143b(0x1443), v143a

    Begin block 0x143f
    prev=[0x13e7], succ=[]
    =================================
    0x143f: v143f(0x0) = CONST 
    0x1442: REVERT v143f(0x0), v143f(0x0)

    Begin block 0x1443
    prev=[0x13e7], succ=[0x5ae]
    =================================
    0x1444: v1444(0x3) = CONST 
    0x1446: v1446(0x2) = CONST 
    0x1449: v1449 = SLOAD v1444(0x3)
    0x144b: v144b(0x100) = CONST 
    0x144e: v144e(0x10000) = EXP v144b(0x100), v1446(0x2)
    0x1450: v1450 = DIV v1449, v144e(0x10000)
    0x1451: v1451(0xff) = CONST 
    0x1453: v1453 = AND v1451(0xff), v1450
    0x1454: v1454 = ISZERO v1453
    0x1455: v1455(0x3) = CONST 
    0x1457: v1457(0x2) = CONST 
    0x1459: v1459(0x100) = CONST 
    0x145c: v145c(0x10000) = EXP v1459(0x100), v1457(0x2)
    0x145e: v145e = SLOAD v1455(0x3)
    0x1460: v1460(0xff) = CONST 
    0x1462: v1462(0xff0000) = MUL v1460(0xff), v145c(0x10000)
    0x1463: v1463(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff) = NOT v1462(0xff0000)
    0x1464: v1464 = AND v1463(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff), v145e
    0x1467: v1467 = ISZERO v1454
    0x1468: v1468 = ISZERO v1467
    0x1469: v1469 = MUL v1468, v145c(0x10000)
    0x146a: v146a = OR v1469, v1464
    0x146c: SSTORE v1455(0x3), v146a
    0x146e: JUMP v5a7(0x5ae)

    Begin block 0x5ae
    prev=[0x1443], succ=[]
    =================================
    0x5af: STOP 

}

function fundingEndBlock()() public {
    Begin block 0x5b0
    prev=[], succ=[0x5b7, 0x5bb]
    =================================
    0x5b1: v5b1 = CALLVALUE 
    0x5b2: v5b2 = ISZERO v5b1
    0x5b3: v5b3(0x5bb) = CONST 
    0x5b6: JUMPI v5b3(0x5bb), v5b2

    Begin block 0x5b7
    prev=[0x5b0], succ=[]
    =================================
    0x5b7: v5b7(0x0) = CONST 
    0x5ba: REVERT v5b7(0x0), v5b7(0x0)

    Begin block 0x5bb
    prev=[0x5b0], succ=[0x146f]
    =================================
    0x5bc: v5bc(0x5c3) = CONST 
    0x5bf: v5bf(0x146f) = CONST 
    0x5c2: JUMP v5bf(0x146f)

    Begin block 0x146f
    prev=[0x5bb], succ=[0x5c3]
    =================================
    0x1470: v1470(0x2) = CONST 
    0x1472: v1472 = SLOAD v1470(0x2)
    0x1474: JUMP v5bc(0x5c3)

    Begin block 0x5c3
    prev=[0x146f], succ=[]
    =================================
    0x5c4: v5c4(0x40) = CONST 
    0x5c6: v5c6 = MLOAD v5c4(0x40)
    0x5ca: MSTORE v5c6, v1472
    0x5cb: v5cb(0x20) = CONST 
    0x5cd: v5cd = ADD v5cb(0x20), v5c6
    0x5d1: v5d1(0x40) = CONST 
    0x5d3: v5d3 = MLOAD v5d1(0x40)
    0x5d6: v5d6 = SUB v5cd, v5d3
    0x5d8: RETURN v5d3, v5d6

}

function totalMigrated()() public {
    Begin block 0x5d9
    prev=[], succ=[0x5e0, 0x5e4]
    =================================
    0x5da: v5da = CALLVALUE 
    0x5db: v5db = ISZERO v5da
    0x5dc: v5dc(0x5e4) = CONST 
    0x5df: JUMPI v5dc(0x5e4), v5db

    Begin block 0x5e0
    prev=[0x5d9], succ=[]
    =================================
    0x5e0: v5e0(0x0) = CONST 
    0x5e3: REVERT v5e0(0x0), v5e0(0x0)

    Begin block 0x5e4
    prev=[0x5d9], succ=[0x1475]
    =================================
    0x5e5: v5e5(0x5ec) = CONST 
    0x5e8: v5e8(0x1475) = CONST 
    0x5eb: JUMP v5e8(0x1475)

    Begin block 0x1475
    prev=[0x5e4], succ=[0x5ec]
    =================================
    0x1476: v1476(0xa) = CONST 
    0x1478: v1478 = SLOAD v1476(0xa)
    0x147a: JUMP v5e5(0x5ec)

    Begin block 0x5ec
    prev=[0x1475], succ=[]
    =================================
    0x5ed: v5ed(0x40) = CONST 
    0x5ef: v5ef = MLOAD v5ed(0x40)
    0x5f3: MSTORE v5ef, v1478
    0x5f4: v5f4(0x20) = CONST 
    0x5f6: v5f6 = ADD v5f4(0x20), v5ef
    0x5fa: v5fa(0x40) = CONST 
    0x5fc: v5fc = MLOAD v5fa(0x40)
    0x5ff: v5ff = SUB v5f6, v5fc
    0x601: RETURN v5fc, v5ff

}

function symbol()() public {
    Begin block 0x602
    prev=[], succ=[0x609, 0x60d]
    =================================
    0x603: v603 = CALLVALUE 
    0x604: v604 = ISZERO v603
    0x605: v605(0x60d) = CONST 
    0x608: JUMPI v605(0x60d), v604

    Begin block 0x609
    prev=[0x602], succ=[]
    =================================
    0x609: v609(0x0) = CONST 
    0x60c: REVERT v609(0x0), v609(0x0)

    Begin block 0x60d
    prev=[0x602], succ=[0x147b]
    =================================
    0x60e: v60e(0x615) = CONST 
    0x611: v611(0x147b) = CONST 
    0x614: JUMP v611(0x147b)

    Begin block 0x147b
    prev=[0x60d], succ=[0x615]
    =================================
    0x147c: v147c(0x40) = CONST 
    0x147f: v147f = MLOAD v147c(0x40)
    0x1482: v1482 = ADD v147f, v147c(0x40)
    0x1483: v1483(0x40) = CONST 
    0x1485: MSTORE v1483(0x40), v1482
    0x1487: v1487(0x3) = CONST 
    0x148a: MSTORE v147f, v1487(0x3)
    0x148b: v148b(0x20) = CONST 
    0x148d: v148d = ADD v148b(0x20), v147f
    0x148e: v148e(0x484f4e0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x14b0: MSTORE v148d, v148e(0x484f4e0000000000000000000000000000000000000000000000000000000000)
    0x14b3: JUMP v60e(0x615)

    Begin block 0x615
    prev=[0x147b], succ=[0x63a]
    =================================
    0x616: v616(0x40) = CONST 
    0x618: v618 = MLOAD v616(0x40)
    0x61b: v61b(0x20) = CONST 
    0x61d: v61d = ADD v61b(0x20), v618
    0x620: v620 = SUB v61d, v618
    0x622: MSTORE v618, v620
    0x626: v626 = MLOAD v147f
    0x628: MSTORE v61d, v626
    0x629: v629(0x20) = CONST 
    0x62b: v62b = ADD v629(0x20), v61d
    0x62f: v62f = MLOAD v147f
    0x631: v631(0x20) = CONST 
    0x633: v633 = ADD v631(0x20), v147f
    0x638: v638(0x0) = CONST 
    0x65ee: v65ee(0x63a) = CONST 
    0x660e: JUMP v65ee(0x63a)

    Begin block 0x63a
    prev=[0x615, 0x643], succ=[0x643, 0x655]
    =================================
    0x63a_0x0: v63a_0 = PHI v638(0x0), v64e
    0x63d: v63d = LT v63a_0, v62f
    0x63e: v63e = ISZERO v63d
    0x63f: v63f(0x655) = CONST 
    0x642: JUMPI v63f(0x655), v63e

    Begin block 0x643
    prev=[0x63a], succ=[0x63a]
    =================================
    0x643_0x0: v643_0 = PHI v638(0x0), v64e
    0x645: v645 = ADD v633, v643_0
    0x646: v646 = MLOAD v645
    0x649: v649 = ADD v62b, v643_0
    0x64a: MSTORE v649, v646
    0x64b: v64b(0x20) = CONST 
    0x64e: v64e = ADD v643_0, v64b(0x20)
    0x651: v651(0x63a) = CONST 
    0x654: JUMP v651(0x63a)

    Begin block 0x655
    prev=[0x63a], succ=[0x669, 0x682]
    =================================
    0x65e: v65e = ADD v62f, v62b
    0x660: v660(0x1f) = CONST 
    0x662: v662 = AND v660(0x1f), v62f
    0x664: v664 = ISZERO v662
    0x665: v665(0x682) = CONST 
    0x668: JUMPI v665(0x682), v664

    Begin block 0x669
    prev=[0x655], succ=[0x682]
    =================================
    0x66b: v66b = SUB v65e, v662
    0x66d: v66d = MLOAD v66b
    0x66e: v66e(0x1) = CONST 
    0x671: v671(0x20) = CONST 
    0x673: v673 = SUB v671(0x20), v662
    0x674: v674(0x100) = CONST 
    0x677: v677 = EXP v674(0x100), v673
    0x678: v678 = SUB v677, v66e(0x1)
    0x679: v679 = NOT v678
    0x67a: v67a = AND v679, v66d
    0x67c: MSTORE v66b, v67a
    0x67d: v67d(0x20) = CONST 
    0x67f: v67f = ADD v67d(0x20), v66b
    0x6fee: v6fee(0x682) = CONST 
    0x700e: JUMP v6fee(0x682)

    Begin block 0x682
    prev=[0x655, 0x669], succ=[]
    =================================
    0x682_0x1: v682_1 = PHI v65e, v67f
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68d: v68d = SUB v682_1, v68a
    0x68f: RETURN v68a, v68d

}

function tokenXstepCAP()() public {
    Begin block 0x690
    prev=[], succ=[0x697, 0x69b]
    =================================
    0x691: v691 = CALLVALUE 
    0x692: v692 = ISZERO v691
    0x693: v693(0x69b) = CONST 
    0x696: JUMPI v693(0x69b), v692

    Begin block 0x697
    prev=[0x690], succ=[]
    =================================
    0x697: v697(0x0) = CONST 
    0x69a: REVERT v697(0x0), v697(0x0)

    Begin block 0x69b
    prev=[0x690], succ=[0x14b4]
    =================================
    0x69c: v69c(0x6a3) = CONST 
    0x69f: v69f(0x14b4) = CONST 
    0x6a2: JUMP v69f(0x14b4)

    Begin block 0x14b4
    prev=[0x69b], succ=[0x6a3]
    =================================
    0x14b5: v14b5(0x3e8) = CONST 
    0x14b8: v14b8(0x10f0cf064dd59200000) = CONST 
    0x14c3: v14c3(0x422ca8b0a00a425000000) = MUL v14b8(0x10f0cf064dd59200000), v14b5(0x3e8)
    0x14c4: v14c4(0x3e8) = CONST 
    0x14c7: v14c7(0x2b5e3af16b18800000) = CONST 
    0x14d1: v14d1(0xa968163f0a57b4000000) = MUL v14c7(0x2b5e3af16b18800000), v14c4(0x3e8)
    0x14d2: v14d2(0x4cc32a1490afbd9000000) = ADD v14d1(0xa968163f0a57b4000000), v14c3(0x422ca8b0a00a425000000)
    0x14d4: JUMP v69c(0x6a3)

    Begin block 0x6a3
    prev=[0x14b4], succ=[]
    =================================
    0x6a4: v6a4(0x40) = CONST 
    0x6a6: v6a6 = MLOAD v6a4(0x40)
    0x6aa: MSTORE v6a6, v14d2(0x4cc32a1490afbd9000000)
    0x6ab: v6ab(0x20) = CONST 
    0x6ad: v6ad = ADD v6ab(0x20), v6a6
    0x6b1: v6b1(0x40) = CONST 
    0x6b3: v6b3 = MLOAD v6b1(0x40)
    0x6b6: v6b6 = SUB v6ad, v6b3
    0x6b8: RETURN v6b3, v6b6

}

function transfer(address,uint256)() public {
    Begin block 0x6b9
    prev=[], succ=[0x6c0, 0x6c4]
    =================================
    0x6ba: v6ba = CALLVALUE 
    0x6bb: v6bb = ISZERO v6ba
    0x6bc: v6bc(0x6c4) = CONST 
    0x6bf: JUMPI v6bc(0x6c4), v6bb

    Begin block 0x6c0
    prev=[0x6b9], succ=[]
    =================================
    0x6c0: v6c0(0x0) = CONST 
    0x6c3: REVERT v6c0(0x0), v6c0(0x0)

    Begin block 0x6c4
    prev=[0x6b9], succ=[0x6f9]
    =================================
    0x6c5: v6c5(0x6f9) = CONST 
    0x6c8: v6c8(0x4) = CONST 
    0x6cc: v6cc = CALLDATALOAD v6c8(0x4)
    0x6cd: v6cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e2: v6e2 = AND v6cd(0xffffffffffffffffffffffffffffffffffffffff), v6cc
    0x6e4: v6e4(0x20) = CONST 
    0x6e6: v6e6(0x24) = ADD v6e4(0x20), v6c8(0x4)
    0x6eb: v6eb = CALLDATALOAD v6e6(0x24)
    0x6ed: v6ed(0x20) = CONST 
    0x6ef: v6ef(0x44) = ADD v6ed(0x20), v6e6(0x24)
    0x6f5: v6f5(0x14d5) = CONST 
    0x6f8: v6f8_0 = CALLPRIVATE v6f5(0x14d5), v6eb, v6e2, v6c5(0x6f9)

    Begin block 0x6f9
    prev=[0x6c4], succ=[]
    =================================
    0x6fa: v6fa(0x40) = CONST 
    0x6fc: v6fc = MLOAD v6fa(0x40)
    0x6ff: v6ff = ISZERO v6f8_0
    0x700: v700 = ISZERO v6ff
    0x701: v701 = ISZERO v700
    0x702: v702 = ISZERO v701
    0x704: MSTORE v6fc, v702
    0x705: v705(0x20) = CONST 
    0x707: v707 = ADD v705(0x20), v6fc
    0x70b: v70b(0x40) = CONST 
    0x70d: v70d = MLOAD v70b(0x40)
    0x710: v710 = SUB v707, v70d
    0x712: RETURN v70d, v710

}

function Partial8Transfer()() public {
    Begin block 0x713
    prev=[], succ=[0x71a, 0x71e]
    =================================
    0x714: v714 = CALLVALUE 
    0x715: v715 = ISZERO v714
    0x716: v716(0x71e) = CONST 
    0x719: JUMPI v716(0x71e), v715

    Begin block 0x71a
    prev=[0x713], succ=[]
    =================================
    0x71a: v71a(0x0) = CONST 
    0x71d: REVERT v71a(0x0), v71a(0x0)

    Begin block 0x71e
    prev=[0x713], succ=[0x726]
    =================================
    0x71f: v71f(0x726) = CONST 
    0x722: v722(0x16af) = CONST 
    0x725: CALLPRIVATE v722(0x16af), v71f(0x726)

    Begin block 0x726
    prev=[0x71e], succ=[]
    =================================
    0x727: STOP 

}

function oneweek()() public {
    Begin block 0x728
    prev=[], succ=[0x72f, 0x733]
    =================================
    0x729: v729 = CALLVALUE 
    0x72a: v72a = ISZERO v729
    0x72b: v72b(0x733) = CONST 
    0x72e: JUMPI v72b(0x733), v72a

    Begin block 0x72f
    prev=[0x728], succ=[]
    =================================
    0x72f: v72f(0x0) = CONST 
    0x732: REVERT v72f(0x0), v72f(0x0)

    Begin block 0x733
    prev=[0x728], succ=[0x1733]
    =================================
    0x734: v734(0x73b) = CONST 
    0x737: v737(0x1733) = CONST 
    0x73a: JUMP v737(0x1733)

    Begin block 0x1733
    prev=[0x733], succ=[0x73b]
    =================================
    0x1734: v1734(0x8cbc) = CONST 
    0x1738: JUMP v734(0x73b)

    Begin block 0x73b
    prev=[0x1733], succ=[]
    =================================
    0x73c: v73c(0x40) = CONST 
    0x73e: v73e = MLOAD v73c(0x40)
    0x742: MSTORE v73e, v1734(0x8cbc)
    0x743: v743(0x20) = CONST 
    0x745: v745 = ADD v743(0x20), v73e
    0x749: v749(0x40) = CONST 
    0x74b: v74b = MLOAD v749(0x40)
    0x74e: v74e = SUB v745, v74b
    0x750: RETURN v74b, v74e

}

function hon2backup()() public {
    Begin block 0x751
    prev=[], succ=[0x758, 0x75c]
    =================================
    0x752: v752 = CALLVALUE 
    0x753: v753 = ISZERO v752
    0x754: v754(0x75c) = CONST 
    0x757: JUMPI v754(0x75c), v753

    Begin block 0x758
    prev=[0x751], succ=[]
    =================================
    0x758: v758(0x0) = CONST 
    0x75b: REVERT v758(0x0), v758(0x0)

    Begin block 0x75c
    prev=[0x751], succ=[0x1739]
    =================================
    0x75d: v75d(0x764) = CONST 
    0x760: v760(0x1739) = CONST 
    0x763: JUMP v760(0x1739)

    Begin block 0x1739
    prev=[0x75c], succ=[0x764]
    =================================
    0x173a: v173a(0x4) = CONST 
    0x173c: v173c(0x0) = CONST 
    0x173f: v173f = SLOAD v173a(0x4)
    0x1741: v1741(0x100) = CONST 
    0x1744: v1744(0x1) = EXP v1741(0x100), v173c(0x0)
    0x1746: v1746 = DIV v173f, v1744(0x1)
    0x1747: v1747(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x175c: v175c = AND v1747(0xffffffffffffffffffffffffffffffffffffffff), v1746
    0x175e: JUMP v75d(0x764)

    Begin block 0x764
    prev=[0x1739], succ=[]
    =================================
    0x765: v765(0x40) = CONST 
    0x767: v767 = MLOAD v765(0x40)
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x77f: v77f = AND v76a(0xffffffffffffffffffffffffffffffffffffffff), v175c
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x795: v795 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v77f
    0x797: MSTORE v767, v795
    0x798: v798(0x20) = CONST 
    0x79a: v79a = ADD v798(0x20), v767
    0x79e: v79e(0x40) = CONST 
    0x7a0: v7a0 = MLOAD v79e(0x40)
    0x7a3: v7a3 = SUB v79a, v7a0
    0x7a5: RETURN v7a0, v7a3

}

function turnrefund()() public {
    Begin block 0x7a6
    prev=[], succ=[0x7ad, 0x7b1]
    =================================
    0x7a7: v7a7 = CALLVALUE 
    0x7a8: v7a8 = ISZERO v7a7
    0x7a9: v7a9(0x7b1) = CONST 
    0x7ac: JUMPI v7a9(0x7b1), v7a8

    Begin block 0x7ad
    prev=[0x7a6], succ=[]
    =================================
    0x7ad: v7ad(0x0) = CONST 
    0x7b0: REVERT v7ad(0x0), v7ad(0x0)

    Begin block 0x7b1
    prev=[0x7a6], succ=[0x175f]
    =================================
    0x7b2: v7b2(0x7b9) = CONST 
    0x7b5: v7b5(0x175f) = CONST 
    0x7b8: JUMP v7b5(0x175f)

    Begin block 0x175f
    prev=[0x7b1], succ=[0x17b6, 0x17ba]
    =================================
    0x1760: v1760(0x3) = CONST 
    0x1764: v1764 = SLOAD v1760(0x3)
    0x1766: v1766(0x100) = CONST 
    0x1769: v1769(0x1000000) = EXP v1766(0x100), v1760(0x3)
    0x176b: v176b = DIV v1764, v1769(0x1000000)
    0x176c: v176c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1781: v1781 = AND v176c(0xffffffffffffffffffffffffffffffffffffffff), v176b
    0x1782: v1782(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1797: v1797 = AND v1782(0xffffffffffffffffffffffffffffffffffffffff), v1781
    0x1798: v1798 = CALLER 
    0x1799: v1799(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ae: v17ae = AND v1799(0xffffffffffffffffffffffffffffffffffffffff), v1798
    0x17af: v17af = EQ v17ae, v1797
    0x17b0: v17b0 = ISZERO v17af
    0x17b1: v17b1 = ISZERO v17b0
    0x17b2: v17b2(0x17ba) = CONST 
    0x17b5: JUMPI v17b2(0x17ba), v17b1

    Begin block 0x17b6
    prev=[0x175f], succ=[]
    =================================
    0x17b6: v17b6(0x0) = CONST 
    0x17b9: REVERT v17b6(0x0), v17b6(0x0)

    Begin block 0x17ba
    prev=[0x175f], succ=[0x7b9]
    =================================
    0x17bb: v17bb(0x3) = CONST 
    0x17bd: v17bd(0x1) = CONST 
    0x17c0: v17c0 = SLOAD v17bb(0x3)
    0x17c2: v17c2(0x100) = CONST 
    0x17c5: v17c5(0x100) = EXP v17c2(0x100), v17bd(0x1)
    0x17c7: v17c7 = DIV v17c0, v17c5(0x100)
    0x17c8: v17c8(0xff) = CONST 
    0x17ca: v17ca = AND v17c8(0xff), v17c7
    0x17cb: v17cb = ISZERO v17ca
    0x17cc: v17cc(0x3) = CONST 
    0x17ce: v17ce(0x1) = CONST 
    0x17d0: v17d0(0x100) = CONST 
    0x17d3: v17d3(0x100) = EXP v17d0(0x100), v17ce(0x1)
    0x17d5: v17d5 = SLOAD v17cc(0x3)
    0x17d7: v17d7(0xff) = CONST 
    0x17d9: v17d9(0xff00) = MUL v17d7(0xff), v17d3(0x100)
    0x17da: v17da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v17d9(0xff00)
    0x17db: v17db = AND v17da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v17d5
    0x17de: v17de = ISZERO v17cb
    0x17df: v17df = ISZERO v17de
    0x17e0: v17e0 = MUL v17df, v17d3(0x100)
    0x17e1: v17e1 = OR v17e0, v17db
    0x17e3: SSTORE v17cc(0x3), v17e1
    0x17e5: JUMP v7b2(0x7b9)

    Begin block 0x7b9
    prev=[0x17ba], succ=[]
    =================================
    0x7ba: STOP 

}

function funding()() public {
    Begin block 0x7bb
    prev=[], succ=[0x7c2, 0x7c6]
    =================================
    0x7bc: v7bc = CALLVALUE 
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x7c6) = CONST 
    0x7c1: JUMPI v7be(0x7c6), v7bd

    Begin block 0x7c2
    prev=[0x7bb], succ=[]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c5: REVERT v7c2(0x0), v7c2(0x0)

    Begin block 0x7c6
    prev=[0x7bb], succ=[0x17e6]
    =================================
    0x7c7: v7c7(0x7ce) = CONST 
    0x7ca: v7ca(0x17e6) = CONST 
    0x7cd: JUMP v7ca(0x17e6)

    Begin block 0x17e6
    prev=[0x7c6], succ=[0x7ce]
    =================================
    0x17e7: v17e7(0x3) = CONST 
    0x17e9: v17e9(0x0) = CONST 
    0x17ec: v17ec = SLOAD v17e7(0x3)
    0x17ee: v17ee(0x100) = CONST 
    0x17f1: v17f1(0x1) = EXP v17ee(0x100), v17e9(0x0)
    0x17f3: v17f3 = DIV v17ec, v17f1(0x1)
    0x17f4: v17f4(0xff) = CONST 
    0x17f6: v17f6 = AND v17f4(0xff), v17f3
    0x17f8: JUMP v7c7(0x7ce)

    Begin block 0x7ce
    prev=[0x17e6], succ=[]
    =================================
    0x7cf: v7cf(0x40) = CONST 
    0x7d1: v7d1 = MLOAD v7cf(0x40)
    0x7d4: v7d4 = ISZERO v17f6
    0x7d5: v7d5 = ISZERO v7d4
    0x7d6: v7d6 = ISZERO v7d5
    0x7d7: v7d7 = ISZERO v7d6
    0x7d9: MSTORE v7d1, v7d7
    0x7da: v7da(0x20) = CONST 
    0x7dc: v7dc = ADD v7da(0x20), v7d1
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e5: v7e5 = SUB v7dc, v7e2
    0x7e7: RETURN v7e2, v7e5

}

function tokenCreationRate()() public {
    Begin block 0x7e8
    prev=[], succ=[0x7ef, 0x7f3]
    =================================
    0x7e9: v7e9 = CALLVALUE 
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x7e8], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f3
    prev=[0x7e8], succ=[0x17f9]
    =================================
    0x7f4: v7f4(0x7fb) = CONST 
    0x7f7: v7f7(0x17f9) = CONST 
    0x7fa: JUMP v7f7(0x17f9)

    Begin block 0x17f9
    prev=[0x7f3], succ=[0x7fb]
    =================================
    0x17fa: v17fa(0x3e8) = CONST 
    0x17fe: JUMP v7f4(0x7fb)

    Begin block 0x7fb
    prev=[0x17f9], succ=[]
    =================================
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x802: MSTORE v7fe, v17fa(0x3e8)
    0x803: v803(0x20) = CONST 
    0x805: v805 = ADD v803(0x20), v7fe
    0x809: v809(0x40) = CONST 
    0x80b: v80b = MLOAD v809(0x40)
    0x80e: v80e = SUB v805, v80b
    0x810: RETURN v80b, v80e

}

function tokenSEEDcap()() public {
    Begin block 0x811
    prev=[], succ=[0x818, 0x81c]
    =================================
    0x812: v812 = CALLVALUE 
    0x813: v813 = ISZERO v812
    0x814: v814(0x81c) = CONST 
    0x817: JUMPI v814(0x81c), v813

    Begin block 0x818
    prev=[0x811], succ=[]
    =================================
    0x818: v818(0x0) = CONST 
    0x81b: REVERT v818(0x0), v818(0x0)

    Begin block 0x81c
    prev=[0x811], succ=[0x17ff]
    =================================
    0x81d: v81d(0x824) = CONST 
    0x820: v820(0x17ff) = CONST 
    0x823: JUMP v820(0x17ff)

    Begin block 0x17ff
    prev=[0x81c], succ=[0x824]
    =================================
    0x1800: v1800(0x3e8) = CONST 
    0x1803: v1803(0x2b5e3af16b18800000) = CONST 
    0x180d: v180d(0xa968163f0a57b4000000) = MUL v1803(0x2b5e3af16b18800000), v1800(0x3e8)
    0x180f: JUMP v81d(0x824)

    Begin block 0x824
    prev=[0x17ff], succ=[]
    =================================
    0x825: v825(0x40) = CONST 
    0x827: v827 = MLOAD v825(0x40)
    0x82b: MSTORE v827, v180d(0xa968163f0a57b4000000)
    0x82c: v82c(0x20) = CONST 
    0x82e: v82e = ADD v82c(0x20), v827
    0x832: v832(0x40) = CONST 
    0x834: v834 = MLOAD v832(0x40)
    0x837: v837 = SUB v82e, v834
    0x839: RETURN v834, v837

}

function fundingStartBlock()() public {
    Begin block 0x83a
    prev=[], succ=[0x841, 0x845]
    =================================
    0x83b: v83b = CALLVALUE 
    0x83c: v83c = ISZERO v83b
    0x83d: v83d(0x845) = CONST 
    0x840: JUMPI v83d(0x845), v83c

    Begin block 0x841
    prev=[0x83a], succ=[]
    =================================
    0x841: v841(0x0) = CONST 
    0x844: REVERT v841(0x0), v841(0x0)

    Begin block 0x845
    prev=[0x83a], succ=[0x1810]
    =================================
    0x846: v846(0x84d) = CONST 
    0x849: v849(0x1810) = CONST 
    0x84c: JUMP v849(0x1810)

    Begin block 0x1810
    prev=[0x845], succ=[0x84d]
    =================================
    0x1811: v1811(0x0) = CONST 
    0x1813: v1813 = SLOAD v1811(0x0)
    0x1815: JUMP v846(0x84d)

    Begin block 0x84d
    prev=[0x1810], succ=[]
    =================================
    0x84e: v84e(0x40) = CONST 
    0x850: v850 = MLOAD v84e(0x40)
    0x854: MSTORE v850, v1813
    0x855: v855(0x20) = CONST 
    0x857: v857 = ADD v855(0x20), v850
    0x85b: v85b(0x40) = CONST 
    0x85d: v85d = MLOAD v85b(0x40)
    0x860: v860 = SUB v857, v85d
    0x862: RETURN v85d, v860

}

function refundstate()() public {
    Begin block 0x863
    prev=[], succ=[0x86a, 0x86e]
    =================================
    0x864: v864 = CALLVALUE 
    0x865: v865 = ISZERO v864
    0x866: v866(0x86e) = CONST 
    0x869: JUMPI v866(0x86e), v865

    Begin block 0x86a
    prev=[0x863], succ=[]
    =================================
    0x86a: v86a(0x0) = CONST 
    0x86d: REVERT v86a(0x0), v86a(0x0)

    Begin block 0x86e
    prev=[0x863], succ=[0x1816]
    =================================
    0x86f: v86f(0x876) = CONST 
    0x872: v872(0x1816) = CONST 
    0x875: JUMP v872(0x1816)

    Begin block 0x1816
    prev=[0x86e], succ=[0x876]
    =================================
    0x1817: v1817(0x3) = CONST 
    0x1819: v1819(0x1) = CONST 
    0x181c: v181c = SLOAD v1817(0x3)
    0x181e: v181e(0x100) = CONST 
    0x1821: v1821(0x100) = EXP v181e(0x100), v1819(0x1)
    0x1823: v1823 = DIV v181c, v1821(0x100)
    0x1824: v1824(0xff) = CONST 
    0x1826: v1826 = AND v1824(0xff), v1823
    0x1828: JUMP v86f(0x876)

    Begin block 0x876
    prev=[0x1816], succ=[]
    =================================
    0x877: v877(0x40) = CONST 
    0x879: v879 = MLOAD v877(0x40)
    0x87c: v87c = ISZERO v1826
    0x87d: v87d = ISZERO v87c
    0x87e: v87e = ISZERO v87d
    0x87f: v87f = ISZERO v87e
    0x881: MSTORE v879, v87f
    0x882: v882(0x20) = CONST 
    0x884: v884 = ADD v882(0x20), v879
    0x888: v888(0x40) = CONST 
    0x88a: v88a = MLOAD v888(0x40)
    0x88d: v88d = SUB v884, v88a
    0x88f: RETURN v88a, v88d

}

function migratestate()() public {
    Begin block 0x890
    prev=[], succ=[0x897, 0x89b]
    =================================
    0x891: v891 = CALLVALUE 
    0x892: v892 = ISZERO v891
    0x893: v893(0x89b) = CONST 
    0x896: JUMPI v893(0x89b), v892

    Begin block 0x897
    prev=[0x890], succ=[]
    =================================
    0x897: v897(0x0) = CONST 
    0x89a: REVERT v897(0x0), v897(0x0)

    Begin block 0x89b
    prev=[0x890], succ=[0x1829]
    =================================
    0x89c: v89c(0x8a3) = CONST 
    0x89f: v89f(0x1829) = CONST 
    0x8a2: JUMP v89f(0x1829)

    Begin block 0x1829
    prev=[0x89b], succ=[0x8a3]
    =================================
    0x182a: v182a(0x3) = CONST 
    0x182c: v182c(0x2) = CONST 
    0x182f: v182f = SLOAD v182a(0x3)
    0x1831: v1831(0x100) = CONST 
    0x1834: v1834(0x10000) = EXP v1831(0x100), v182c(0x2)
    0x1836: v1836 = DIV v182f, v1834(0x10000)
    0x1837: v1837(0xff) = CONST 
    0x1839: v1839 = AND v1837(0xff), v1836
    0x183b: JUMP v89c(0x8a3)

    Begin block 0x8a3
    prev=[0x1829], succ=[]
    =================================
    0x8a4: v8a4(0x40) = CONST 
    0x8a6: v8a6 = MLOAD v8a4(0x40)
    0x8a9: v8a9 = ISZERO v1839
    0x8aa: v8aa = ISZERO v8a9
    0x8ab: v8ab = ISZERO v8aa
    0x8ac: v8ac = ISZERO v8ab
    0x8ae: MSTORE v8a6, v8ac
    0x8af: v8af(0x20) = CONST 
    0x8b1: v8b1 = ADD v8af(0x20), v8a6
    0x8b5: v8b5(0x40) = CONST 
    0x8b7: v8b7 = MLOAD v8b5(0x40)
    0x8ba: v8ba = SUB v8b1, v8b7
    0x8bc: RETURN v8b7, v8ba

}

function createHONtokens(address)() public {
    Begin block 0x8bd
    prev=[], succ=[0x8e9]
    =================================
    0x8be: v8be(0x8e9) = CONST 
    0x8c1: v8c1(0x4) = CONST 
    0x8c5: v8c5 = CALLDATALOAD v8c1(0x4)
    0x8c6: v8c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8db: v8db = AND v8c6(0xffffffffffffffffffffffffffffffffffffffff), v8c5
    0x8dd: v8dd(0x20) = CONST 
    0x8df: v8df(0x24) = ADD v8dd(0x20), v8c1(0x4)
    0x8e5: v8e5(0x900) = CONST 
    0x8e8: CALLPRIVATE v8e5(0x900), v8db, v8be(0x8e9)

    Begin block 0x8e9
    prev=[0x8bd], succ=[]
    =================================
    0x8ea: STOP 

}

function finalizebackup()() public {
    Begin block 0x8eb
    prev=[], succ=[0x8f2, 0x8f6]
    =================================
    0x8ec: v8ec = CALLVALUE 
    0x8ed: v8ed = ISZERO v8ec
    0x8ee: v8ee(0x8f6) = CONST 
    0x8f1: JUMPI v8ee(0x8f6), v8ed

    Begin block 0x8f2
    prev=[0x8eb], succ=[]
    =================================
    0x8f2: v8f2(0x0) = CONST 
    0x8f5: REVERT v8f2(0x0), v8f2(0x0)

    Begin block 0x8f6
    prev=[0x8eb], succ=[0x8fe]
    =================================
    0x8f7: v8f7(0x8fe) = CONST 
    0x8fa: v8fa(0x183c) = CONST 
    0x8fd: CALLPRIVATE v8fa(0x183c), v8f7(0x8fe)

    Begin block 0x8fe
    prev=[0x8f6], succ=[]
    =================================
    0x8ff: STOP 

}

function 0x900(v900arg0, v900arg1) private {
    Begin block 0x900
    prev=[], succ=[0x91d, 0x921]
    =================================
    0x901: v901(0x0) = CONST 
    0x904: v904(0x0) = CONST 
    0x907: v907(0x3) = CONST 
    0x909: v909(0x0) = CONST 
    0x90c: v90c = SLOAD v907(0x3)
    0x90e: v90e(0x100) = CONST 
    0x911: v911(0x1) = EXP v90e(0x100), v909(0x0)
    0x913: v913 = DIV v90c, v911(0x1)
    0x914: v914(0xff) = CONST 
    0x916: v916 = AND v914(0xff), v913
    0x917: v917 = ISZERO v916
    0x918: v918 = ISZERO v917
    0x919: v919(0x921) = CONST 
    0x91c: JUMPI v919(0x921), v918

    Begin block 0x91d
    prev=[0x900], succ=[]
    =================================
    0x91d: v91d(0x0) = CONST 
    0x920: REVERT v91d(0x0), v91d(0x0)

    Begin block 0x921
    prev=[0x900], succ=[0x92c, 0x930]
    =================================
    0x922: v922(0x0) = CONST 
    0x924: v924 = SLOAD v922(0x0)
    0x925: v925 = NUMBER 
    0x926: v926 = LT v925, v924
    0x927: v927 = ISZERO v926
    0x928: v928(0x930) = CONST 
    0x92b: JUMPI v928(0x930), v927

    Begin block 0x92c
    prev=[0x921], succ=[]
    =================================
    0x92c: v92c(0x0) = CONST 
    0x92f: REVERT v92c(0x0), v92c(0x0)

    Begin block 0x930
    prev=[0x921], succ=[0x93b, 0x93f]
    =================================
    0x931: v931(0x2) = CONST 
    0x933: v933 = SLOAD v931(0x2)
    0x934: v934 = NUMBER 
    0x935: v935 = GT v934, v933
    0x936: v936 = ISZERO v935
    0x937: v937(0x93f) = CONST 
    0x93a: JUMPI v937(0x93f), v936

    Begin block 0x93b
    prev=[0x930], succ=[]
    =================================
    0x93b: v93b(0x0) = CONST 
    0x93e: REVERT v93b(0x0), v93b(0x0)

    Begin block 0x93f
    prev=[0x930], succ=[0x949, 0x94d]
    =================================
    0x940: v940(0x0) = CONST 
    0x942: v942 = CALLVALUE 
    0x943: v943 = EQ v942, v940(0x0)
    0x944: v944 = ISZERO v943
    0x945: v945(0x94d) = CONST 
    0x948: JUMPI v945(0x94d), v944

    Begin block 0x949
    prev=[0x93f], succ=[]
    =================================
    0x949: v949(0x0) = CONST 
    0x94c: REVERT v949(0x0), v949(0x0)

    Begin block 0x94d
    prev=[0x93f], succ=[0x96b, 0x96c]
    =================================
    0x94e: v94e(0x3e8) = CONST 
    0x951: v951(0x6) = CONST 
    0x953: v953 = SLOAD v951(0x6)
    0x954: v954(0x3e8) = CONST 
    0x957: v957(0x3bed75f319bd1ae00000) = CONST 
    0x962: v962(0xea1794bd9c8ab0fb000000) = MUL v957(0x3bed75f319bd1ae00000), v954(0x3e8)
    0x963: v963 = SUB v962(0xea1794bd9c8ab0fb000000), v953
    0x965: v965(0x0) = ISZERO v94e(0x3e8)
    0x966: v966(0x1) = ISZERO v965(0x0)
    0x967: v967(0x96c) = CONST 
    0x96a: JUMPI v967(0x96c), v966(0x1)

    Begin block 0x96b
    prev=[0x94d], succ=[]
    =================================
    0x96b: THROW 

    Begin block 0x96c
    prev=[0x94d], succ=[0x975, 0x979]
    =================================
    0x96d: v96d = DIV v963, v94e(0x3e8)
    0x96e: v96e = CALLVALUE 
    0x96f: v96f = GT v96e, v96d
    0x970: v970 = ISZERO v96f
    0x971: v971(0x979) = CONST 
    0x974: JUMPI v971(0x979), v970

    Begin block 0x975
    prev=[0x96c], succ=[]
    =================================
    0x975: v975(0x0) = CONST 
    0x978: REVERT v975(0x0), v975(0x0)

    Begin block 0x979
    prev=[0x96c], succ=[0x99a, 0x9a7]
    =================================
    0x97a: v97a(0x3e8) = CONST 
    0x97d: v97d(0x7) = CONST 
    0x981: SSTORE v97d(0x7), v97a(0x3e8)
    0x983: v983(0x3e8) = CONST 
    0x986: v986(0x2b5e3af16b18800000) = CONST 
    0x990: v990(0xa968163f0a57b4000000) = MUL v986(0x2b5e3af16b18800000), v983(0x3e8)
    0x991: v991(0x6) = CONST 
    0x993: v993 = SLOAD v991(0x6)
    0x994: v994 = LT v993, v990(0xa968163f0a57b4000000)
    0x995: v995 = ISZERO v994
    0x996: v996(0x9a7) = CONST 
    0x999: JUMPI v996(0x9a7), v995

    Begin block 0x99a
    prev=[0x979], succ=[0x9a7]
    =================================
    0x99a: v99a(0x320) = CONST 
    0x99d: v99d(0x3e8) = CONST 
    0x9a0: v9a0(0x708) = ADD v99d(0x3e8), v99a(0x320)
    0x9a1: v9a1(0x7) = CONST 
    0x9a5: SSTORE v9a1(0x7), v9a0(0x708)
    0x79ee: v79ee(0x9a7) = CONST 
    0x7a0e: JUMP v79ee(0x9a7)

    Begin block 0x9a7
    prev=[0x979, 0x99a], succ=[0x9cf, 0x9db]
    =================================
    0x9a8: v9a8(0x3e8) = CONST 
    0x9ab: v9ab(0x10f0cf064dd59200000) = CONST 
    0x9b6: v9b6(0x422ca8b0a00a425000000) = MUL v9ab(0x10f0cf064dd59200000), v9a8(0x3e8)
    0x9b7: v9b7(0x3e8) = CONST 
    0x9ba: v9ba(0x2b5e3af16b18800000) = CONST 
    0x9c4: v9c4(0xa968163f0a57b4000000) = MUL v9ba(0x2b5e3af16b18800000), v9b7(0x3e8)
    0x9c5: v9c5(0x4cc32a1490afbd9000000) = ADD v9c4(0xa968163f0a57b4000000), v9b6(0x422ca8b0a00a425000000)
    0x9c6: v9c6(0x6) = CONST 
    0x9c8: v9c8 = SLOAD v9c6(0x6)
    0x9c9: v9c9 = GT v9c8, v9c5(0x4cc32a1490afbd9000000)
    0x9ca: v9ca = ISZERO v9c9
    0x9cb: v9cb(0x9db) = CONST 
    0x9ce: JUMPI v9cb(0x9db), v9ca

    Begin block 0x9cf
    prev=[0x9a7], succ=[0x9db]
    =================================
    0x9cf: v9cf(0xfa) = CONST 
    0x9d1: v9d1(0x3e8) = CONST 
    0x9d4: v9d4(0x2ee) = SUB v9d1(0x3e8), v9cf(0xfa)
    0x9d5: v9d5(0x7) = CONST 
    0x9d9: SSTORE v9d5(0x7), v9d4(0x2ee)
    0x83ee: v83ee(0x9db) = CONST 
    0x840e: JUMP v83ee(0x9db)

    Begin block 0x9db
    prev=[0x9a7, 0x9cf], succ=[0xa13, 0xa1f]
    =================================
    0x9dc: v9dc(0x3e8) = CONST 
    0x9df: v9df(0x3cfc82e37e9a7400000) = CONST 
    0x9ea: v9ea(0xee3a5f48a68b552000000) = MUL v9df(0x3cfc82e37e9a7400000), v9dc(0x3e8)
    0x9eb: v9eb(0x3e8) = CONST 
    0x9ee: v9ee(0x10f0cf064dd59200000) = CONST 
    0x9f9: v9f9(0x422ca8b0a00a425000000) = MUL v9ee(0x10f0cf064dd59200000), v9eb(0x3e8)
    0x9fa: v9fa(0x3e8) = CONST 
    0x9fd: v9fd(0x2b5e3af16b18800000) = CONST 
    0xa07: va07(0xa968163f0a57b4000000) = MUL v9fd(0x2b5e3af16b18800000), v9fa(0x3e8)
    0xa08: va08(0x4cc32a1490afbd9000000) = ADD va07(0xa968163f0a57b4000000), v9f9(0x422ca8b0a00a425000000)
    0xa09: va09(0x13afd895d373b12b000000) = ADD va08(0x4cc32a1490afbd9000000), v9ea(0xee3a5f48a68b552000000)
    0xa0a: va0a(0x6) = CONST 
    0xa0c: va0c = SLOAD va0a(0x6)
    0xa0d: va0d = GT va0c, va09(0x13afd895d373b12b000000)
    0xa0e: va0e = ISZERO va0d
    0xa0f: va0f(0xa1f) = CONST 
    0xa12: JUMPI va0f(0xa1f), va0e

    Begin block 0xa13
    prev=[0x9db], succ=[0xa1f]
    =================================
    0xa13: va13(0xfa) = CONST 
    0xa15: va15(0x3e8) = CONST 
    0xa18: va18(0x2ee) = SUB va15(0x3e8), va13(0xfa)
    0xa19: va19(0x7) = CONST 
    0xa1d: SSTORE va19(0x7), va18(0x2ee)
    0x8dee: v8dee(0xa1f) = CONST 
    0x8e0e: JUMP v8dee(0xa1f)

    Begin block 0xa1f
    prev=[0x9db, 0xa13], succ=[0xa2a, 0xa36]
    =================================
    0xa20: va20(0x1) = CONST 
    0xa22: va22 = SLOAD va20(0x1)
    0xa23: va23 = NUMBER 
    0xa24: va24 = LT va23, va22
    0xa25: va25 = ISZERO va24
    0xa26: va26(0xa36) = CONST 
    0xa29: JUMPI va26(0xa36), va25

    Begin block 0xa2a
    prev=[0xa1f], succ=[0xa36]
    =================================
    0xa2a: va2a(0x3) = CONST 
    0xa2c: va2c(0x7) = CONST 
    0xa2e: va2e = SLOAD va2c(0x7)
    0xa2f: va2f = MUL va2e, va2a(0x3)
    0xa30: va30(0x7) = CONST 
    0xa34: SSTORE va30(0x7), va2f
    0x97ee: v97ee(0xa36) = CONST 
    0x980e: JUMP v97ee(0xa36)

    Begin block 0xa36
    prev=[0xa1f, 0xa2a], succ=[0xb4f, 0xb50]
    =================================
    0xa37: va37(0x3e8) = CONST 
    0xa3a: va3a = CALLVALUE 
    0xa3b: va3b = MUL va3a, va37(0x3e8)
    0xa3e: va3e(0x7) = CONST 
    0xa40: va40 = SLOAD va3e(0x7)
    0xa41: va41 = CALLVALUE 
    0xa42: va42 = MUL va41, va40
    0xa46: va46(0x6) = CONST 
    0xa48: va48(0x0) = CONST 
    0xa4c: va4c = SLOAD va46(0x6)
    0xa4d: va4d = ADD va4c, va42
    0xa53: SSTORE va46(0x6), va4d
    0xa56: va56(0x8) = CONST 
    0xa58: va58(0x0) = CONST 
    0xa5b: va5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa70: va70 = AND va5b(0xffffffffffffffffffffffffffffffffffffffff), v900arg0
    0xa71: va71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa86: va86 = AND va71(0xffffffffffffffffffffffffffffffffffffffff), va70
    0xa88: MSTORE va58(0x0), va86
    0xa89: va89(0x20) = CONST 
    0xa8b: va8b(0x20) = ADD va89(0x20), va58(0x0)
    0xa8e: MSTORE va8b(0x20), va56(0x8)
    0xa8f: va8f(0x20) = CONST 
    0xa91: va91(0x40) = ADD va8f(0x20), va8b(0x20)
    0xa92: va92(0x0) = CONST 
    0xa94: va94 = SHA3 va92(0x0), va91(0x40)
    0xa95: va95(0x0) = CONST 
    0xa99: va99 = SLOAD va94
    0xa9a: va9a = ADD va99, va42
    0xaa0: SSTORE va94, va9a
    0xaa3: vaa3(0x9) = CONST 
    0xaa5: vaa5(0x0) = CONST 
    0xaa8: vaa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd: vabd = AND vaa8(0xffffffffffffffffffffffffffffffffffffffff), v900arg0
    0xabe: vabe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad3: vad3 = AND vabe(0xffffffffffffffffffffffffffffffffffffffff), vabd
    0xad5: MSTORE vaa5(0x0), vad3
    0xad6: vad6(0x20) = CONST 
    0xad8: vad8(0x20) = ADD vad6(0x20), vaa5(0x0)
    0xadb: MSTORE vad8(0x20), vaa3(0x9)
    0xadc: vadc(0x20) = CONST 
    0xade: vade(0x40) = ADD vadc(0x20), vad8(0x20)
    0xadf: vadf(0x0) = CONST 
    0xae1: vae1 = SHA3 vadf(0x0), vade(0x40)
    0xae2: vae2(0x0) = CONST 
    0xae6: vae6 = SLOAD vae1
    0xae7: vae7 = ADD vae6, va3b
    0xaed: SSTORE vae1, vae7
    0xaf0: vaf0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb05: vb05 = AND vaf0(0xffffffffffffffffffffffffffffffffffffffff), v900arg0
    0xb06: vb06(0x0) = CONST 
    0xb08: vb08(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb2a: vb2a(0x40) = CONST 
    0xb2c: vb2c = MLOAD vb2a(0x40)
    0xb30: MSTORE vb2c, va42
    0xb31: vb31(0x20) = CONST 
    0xb33: vb33 = ADD vb31(0x20), vb2c
    0xb37: vb37(0x40) = CONST 
    0xb39: vb39 = MLOAD vb37(0x40)
    0xb3c: vb3c = SUB vb33, vb39
    0xb3e: LOG3 vb39, vb3c, vb08(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb06(0x0), vb05
    0xb3f: vb3f(0x12) = CONST 
    0xb43: vb43(0x64) = CONST 
    0xb47: vb47 = MUL va42, vb3f(0x12)
    0xb49: vb49(0x0) = ISZERO vb43(0x64)
    0xb4a: vb4a(0x1) = ISZERO vb49(0x0)
    0xb4b: vb4b(0xb50) = CONST 
    0xb4e: JUMPI vb4b(0xb50), vb4a(0x1)

    Begin block 0xb4f
    prev=[0xa36], succ=[]
    =================================
    0xb4f: THROW 

    Begin block 0xb50
    prev=[0xa36], succ=[]
    =================================
    0xb51: vb51 = DIV vb47, vb43(0x64)
    0xb55: vb55(0x6) = CONST 
    0xb57: vb57(0x0) = CONST 
    0xb5b: vb5b = SLOAD vb55(0x6)
    0xb5c: vb5c = ADD vb5b, vb51
    0xb62: SSTORE vb55(0x6), vb5c
    0xb65: vb65(0x8) = CONST 
    0xb67: vb67(0x0) = CONST 
    0xb69: vb69(0x5) = CONST 
    0xb6b: vb6b(0x0) = CONST 
    0xb6e: vb6e = SLOAD vb69(0x5)
    0xb70: vb70(0x100) = CONST 
    0xb73: vb73(0x1) = EXP vb70(0x100), vb6b(0x0)
    0xb75: vb75 = DIV vb6e, vb73(0x1)
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8b: vb8b = AND vb76(0xffffffffffffffffffffffffffffffffffffffff), vb75
    0xb8c: vb8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba1: vba1 = AND vb8c(0xffffffffffffffffffffffffffffffffffffffff), vb8b
    0xba2: vba2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb7: vbb7 = AND vba2(0xffffffffffffffffffffffffffffffffffffffff), vba1
    0xbb9: MSTORE vb67(0x0), vbb7
    0xbba: vbba(0x20) = CONST 
    0xbbc: vbbc(0x20) = ADD vbba(0x20), vb67(0x0)
    0xbbf: MSTORE vbbc(0x20), vb65(0x8)
    0xbc0: vbc0(0x20) = CONST 
    0xbc2: vbc2(0x40) = ADD vbc0(0x20), vbbc(0x20)
    0xbc3: vbc3(0x0) = CONST 
    0xbc5: vbc5 = SHA3 vbc3(0x0), vbc2(0x40)
    0xbc6: vbc6(0x0) = CONST 
    0xbca: vbca = SLOAD vbc5
    0xbcb: vbcb = ADD vbca, vb51
    0xbd1: SSTORE vbc5, vbcb
    0xbd3: vbd3(0x5) = CONST 
    0xbd5: vbd5(0x0) = CONST 
    0xbd8: vbd8 = SLOAD vbd3(0x5)
    0xbda: vbda(0x100) = CONST 
    0xbdd: vbdd(0x1) = EXP vbda(0x100), vbd5(0x0)
    0xbdf: vbdf = DIV vbd8, vbdd(0x1)
    0xbe0: vbe0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf5: vbf5 = AND vbe0(0xffffffffffffffffffffffffffffffffffffffff), vbdf
    0xbf6: vbf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0b: vc0b = AND vbf6(0xffffffffffffffffffffffffffffffffffffffff), vbf5
    0xc0c: vc0c(0x0) = CONST 
    0xc0e: vc0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xc30: vc30(0x40) = CONST 
    0xc32: vc32 = MLOAD vc30(0x40)
    0xc36: MSTORE vc32, vb51
    0xc37: vc37(0x20) = CONST 
    0xc39: vc39 = ADD vc37(0x20), vc32
    0xc3d: vc3d(0x40) = CONST 
    0xc3f: vc3f = MLOAD vc3d(0x40)
    0xc42: vc42 = SUB vc39, vc3f
    0xc44: LOG3 vc3f, vc42, vc0e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc0c(0x0), vc0b
    0xc4a: RETURNPRIVATE v900arg1

}

