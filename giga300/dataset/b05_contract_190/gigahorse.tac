// ---- Gigahorse recovered facts ----
// Contract: b05_contract_190
// Public functions (32):
//   admins(address)  [0x429b62e5]
//   buy(uint256)  [0xd96a094a]
//   changeOwner(address)  [0xa6f9dae1]
//   collectedFees()  [0x9003adfe]
//   creator()  [0x2d05d3f]
//   depositEther()  [0x98ea5fca]
//   depositTokens(uint256)  [0xdd49756e]
//   disable()  [0x2f2770db]
//   enable()  [0xa3907d71]
//   enabled()  [0x238dafe0]
//   extractFees(uint256)  [0xb9c8464d]
//   fallback()  [0x00000000]
//   fee()  [0xddca3f43]
//   formulaContract()  [0x5cc5ca50]
//   getPurchasePrice(uint256)  [0xc59d5633]
//   getReserveBalances()  [0x77d56a04]
//   getSalePrice(uint256)  [0xf8eb5fc5]
//   grantAdmin(address)  [0x35bb3e16]
//   issuedSupplyRatio()  [0xc24e1fc1]
//   receiveApproval(address,uint256,address,bytes)  [0x8f4ffcb1]
//   revokeAdminStatus(address)  [0xfa62a1ff]
//   sell(uint256,uint256)  [0xd79875eb]
//   sellOneStep(uint256,uint256,address)  [0x63f8a211]
//   setFee(uint256)  [0x69fe0e2d]
//   setReserveWeight(uint256)  [0xeff841d1]
//   setVirtualReserveBalance(uint256)  [0xbd8caabf]
//   setissuedSupplyRatio(uint256)  [0xcee96f49]
//   tokenContract()  [0x55a373d6]
//   virtualReserveBalance()  [0x8e068b11]
//   weight()  [0xa1aab33f]
//   withdrawEther(uint256)  [0x3bed33ce]
//   withdrawTokens(uint256)  [0x315a095d]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x2, bytes 1-20, width 20 bytes (address-sized)   [stor0x2_1_20]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x3, bytes 20-23, width 4 bytes   [stor0x3_20_23]
//   slot 0x3, bytes 24-27, width 4 bytes   [stor0x3_24_27]
//   slot 0x3, bytes 28-31, width 4 bytes   [stor0x3_28_31]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// Access-guarded functions (9):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   depositTokens(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   disable() guarded by 0x1
//   disable() guarded by stor0x0_0_19 [owner/access-guarded]
//   enable() guarded by 0x1
//   enable() guarded by stor0x0_0_19 [owner/access-guarded]
//   revokeAdminStatus(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setFee(uint256) guarded by 0x1
//   setFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setReserveWeight(uint256) guarded by 0x1
//   setReserveWeight(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setVirtualReserveBalance(uint256) guarded by 0x1
//   setVirtualReserveBalance(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setissuedSupplyRatio(uint256) guarded by 0x1
//   setissuedSupplyRatio(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x454f8]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x314f8: v314f8(0x454f8) = CONST 
    0x31518: JUMPI v314f8(0x454f8), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x45ef8]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x31ef8: v31ef8(0x45ef8) = CONST 
    0x31f18: JUMPI v31ef8(0x45ef8), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x468f8]
    =================================
    0x42: v42(0x238dafe0) = CONST 
    0x47: v47 = EQ v42(0x238dafe0), v35
    0x328f8: v328f8(0x468f8) = CONST 
    0x32918: JUMPI v328f8(0x468f8), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x472f8]
    =================================
    0x4d: v4d(0x2f2770db) = CONST 
    0x52: v52 = EQ v4d(0x2f2770db), v35
    0x332f8: v332f8(0x472f8) = CONST 
    0x33318: JUMPI v332f8(0x472f8), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x47cf8]
    =================================
    0x58: v58(0x315a095d) = CONST 
    0x5d: v5d = EQ v58(0x315a095d), v35
    0x33cf8: v33cf8(0x47cf8) = CONST 
    0x33d18: JUMPI v33cf8(0x47cf8), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x486f8]
    =================================
    0x63: v63(0x35bb3e16) = CONST 
    0x68: v68 = EQ v63(0x35bb3e16), v35
    0x346f8: v346f8(0x486f8) = CONST 
    0x34718: JUMPI v346f8(0x486f8), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x490f8]
    =================================
    0x6e: v6e(0x3bed33ce) = CONST 
    0x73: v73 = EQ v6e(0x3bed33ce), v35
    0x350f8: v350f8(0x490f8) = CONST 
    0x35118: JUMPI v350f8(0x490f8), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x49af8]
    =================================
    0x79: v79(0x429b62e5) = CONST 
    0x7e: v7e = EQ v79(0x429b62e5), v35
    0x35af8: v35af8(0x49af8) = CONST 
    0x35b18: JUMPI v35af8(0x49af8), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4a4f8]
    =================================
    0x84: v84(0x55a373d6) = CONST 
    0x89: v89 = EQ v84(0x55a373d6), v35
    0x364f8: v364f8(0x4a4f8) = CONST 
    0x36518: JUMPI v364f8(0x4a4f8), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4aef8]
    =================================
    0x8f: v8f(0x5cc5ca50) = CONST 
    0x94: v94 = EQ v8f(0x5cc5ca50), v35
    0x36ef8: v36ef8(0x4aef8) = CONST 
    0x36f18: JUMPI v36ef8(0x4aef8), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4b8f8]
    =================================
    0x9a: v9a(0x63f8a211) = CONST 
    0x9f: v9f = EQ v9a(0x63f8a211), v35
    0x378f8: v378f8(0x4b8f8) = CONST 
    0x37918: JUMPI v378f8(0x4b8f8), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4c2f8]
    =================================
    0xa5: va5(0x69fe0e2d) = CONST 
    0xaa: vaa = EQ va5(0x69fe0e2d), v35
    0x382f8: v382f8(0x4c2f8) = CONST 
    0x38318: JUMPI v382f8(0x4c2f8), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4ccf8]
    =================================
    0xb0: vb0(0x77d56a04) = CONST 
    0xb5: vb5 = EQ vb0(0x77d56a04), v35
    0x38cf8: v38cf8(0x4ccf8) = CONST 
    0x38d18: JUMPI v38cf8(0x4ccf8), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4d6f8]
    =================================
    0xbb: vbb(0x8e068b11) = CONST 
    0xc0: vc0 = EQ vbb(0x8e068b11), v35
    0x396f8: v396f8(0x4d6f8) = CONST 
    0x39718: JUMPI v396f8(0x4d6f8), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4e0f8]
    =================================
    0xc6: vc6(0x8f4ffcb1) = CONST 
    0xcb: vcb = EQ vc6(0x8f4ffcb1), v35
    0x3a0f8: v3a0f8(0x4e0f8) = CONST 
    0x3a118: JUMPI v3a0f8(0x4e0f8), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4eaf8]
    =================================
    0xd1: vd1(0x9003adfe) = CONST 
    0xd6: vd6 = EQ vd1(0x9003adfe), v35
    0x3aaf8: v3aaf8(0x4eaf8) = CONST 
    0x3ab18: JUMPI v3aaf8(0x4eaf8), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4f4f8]
    =================================
    0xdc: vdc(0x98ea5fca) = CONST 
    0xe1: ve1 = EQ vdc(0x98ea5fca), v35
    0x3b4f8: v3b4f8(0x4f4f8) = CONST 
    0x3b518: JUMPI v3b4f8(0x4f4f8), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4fef8]
    =================================
    0xe7: ve7(0xa1aab33f) = CONST 
    0xec: vec = EQ ve7(0xa1aab33f), v35
    0x3bef8: v3bef8(0x4fef8) = CONST 
    0x3bf18: JUMPI v3bef8(0x4fef8), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x508f8]
    =================================
    0xf2: vf2(0xa3907d71) = CONST 
    0xf7: vf7 = EQ vf2(0xa3907d71), v35
    0x3c8f8: v3c8f8(0x508f8) = CONST 
    0x3c918: JUMPI v3c8f8(0x508f8), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x512f8]
    =================================
    0xfd: vfd(0xa6f9dae1) = CONST 
    0x102: v102 = EQ vfd(0xa6f9dae1), v35
    0x3d2f8: v3d2f8(0x512f8) = CONST 
    0x3d318: JUMPI v3d2f8(0x512f8), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x51cf8]
    =================================
    0x108: v108(0xb9c8464d) = CONST 
    0x10d: v10d = EQ v108(0xb9c8464d), v35
    0x3dcf8: v3dcf8(0x51cf8) = CONST 
    0x3dd18: JUMPI v3dcf8(0x51cf8), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x526f8]
    =================================
    0x113: v113(0xbd8caabf) = CONST 
    0x118: v118 = EQ v113(0xbd8caabf), v35
    0x3e6f8: v3e6f8(0x526f8) = CONST 
    0x3e718: JUMPI v3e6f8(0x526f8), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x530f8]
    =================================
    0x11e: v11e(0xc24e1fc1) = CONST 
    0x123: v123 = EQ v11e(0xc24e1fc1), v35
    0x3f0f8: v3f0f8(0x530f8) = CONST 
    0x3f118: JUMPI v3f0f8(0x530f8), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x53af8]
    =================================
    0x129: v129(0xc59d5633) = CONST 
    0x12e: v12e = EQ v129(0xc59d5633), v35
    0x3faf8: v3faf8(0x53af8) = CONST 
    0x3fb18: JUMPI v3faf8(0x53af8), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x544f8]
    =================================
    0x134: v134(0xcee96f49) = CONST 
    0x139: v139 = EQ v134(0xcee96f49), v35
    0x404f8: v404f8(0x544f8) = CONST 
    0x40518: JUMPI v404f8(0x544f8), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x54ef8]
    =================================
    0x13f: v13f(0xd79875eb) = CONST 
    0x144: v144 = EQ v13f(0xd79875eb), v35
    0x40ef8: v40ef8(0x54ef8) = CONST 
    0x40f18: JUMPI v40ef8(0x54ef8), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x558f8]
    =================================
    0x14a: v14a(0xd96a094a) = CONST 
    0x14f: v14f = EQ v14a(0xd96a094a), v35
    0x418f8: v418f8(0x558f8) = CONST 
    0x41918: JUMPI v418f8(0x558f8), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x562f8]
    =================================
    0x155: v155(0xdd49756e) = CONST 
    0x15a: v15a = EQ v155(0xdd49756e), v35
    0x422f8: v422f8(0x562f8) = CONST 
    0x42318: JUMPI v422f8(0x562f8), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x56cf8]
    =================================
    0x160: v160(0xddca3f43) = CONST 
    0x165: v165 = EQ v160(0xddca3f43), v35
    0x42cf8: v42cf8(0x56cf8) = CONST 
    0x42d18: JUMPI v42cf8(0x56cf8), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x576f8]
    =================================
    0x16b: v16b(0xeff841d1) = CONST 
    0x170: v170 = EQ v16b(0xeff841d1), v35
    0x436f8: v436f8(0x576f8) = CONST 
    0x43718: JUMPI v436f8(0x576f8), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x180, 0x580f8]
    =================================
    0x176: v176(0xf8eb5fc5) = CONST 
    0x17b: v17b = EQ v176(0xf8eb5fc5), v35
    0x440f8: v440f8(0x580f8) = CONST 
    0x44118: JUMPI v440f8(0x580f8), v17b

    Begin block 0x180
    prev=[0x175], succ=[0x454f8, 0x58af8]
    =================================
    0x181: v181(0xfa62a1ff) = CONST 
    0x186: v186 = EQ v181(0xfa62a1ff), v35
    0x44af8: v44af8(0x58af8) = CONST 
    0x44b18: JUMPI v44af8(0x58af8), v186

    Begin block 0x454f8
    prev=[0x0, 0x180], succ=[]
    =================================
    0x45518: v45518(0x18b) = CONST 
    0x45538: CALLPRIVATE v45518(0x18b)

    Begin block 0x58af8
    prev=[0x180], succ=[]
    =================================
    0x58b18: v58b18(0x827) = CONST 
    0x58b38: CALLPRIVATE v58b18(0x827)

    Begin block 0x580f8
    prev=[0x175], succ=[]
    =================================
    0x58118: v58118(0x7e6) = CONST 
    0x58138: CALLPRIVATE v58118(0x7e6)

    Begin block 0x576f8
    prev=[0x16a], succ=[]
    =================================
    0x57718: v57718(0x7b9) = CONST 
    0x57738: CALLPRIVATE v57718(0x7b9)

    Begin block 0x56cf8
    prev=[0x15f], succ=[]
    =================================
    0x56d18: v56d18(0x782) = CONST 
    0x56d38: CALLPRIVATE v56d18(0x782)

    Begin block 0x562f8
    prev=[0x154], succ=[]
    =================================
    0x56318: v56318(0x755) = CONST 
    0x56338: CALLPRIVATE v56318(0x755)

    Begin block 0x558f8
    prev=[0x149], succ=[]
    =================================
    0x55918: v55918(0x735) = CONST 
    0x55938: CALLPRIVATE v55918(0x735)

    Begin block 0x54ef8
    prev=[0x13e], succ=[]
    =================================
    0x54f18: v54f18(0x6fe) = CONST 
    0x54f38: CALLPRIVATE v54f18(0x6fe)

    Begin block 0x544f8
    prev=[0x133], succ=[]
    =================================
    0x54518: v54518(0x6d1) = CONST 
    0x54538: CALLPRIVATE v54518(0x6d1)

    Begin block 0x53af8
    prev=[0x128], succ=[]
    =================================
    0x53b18: v53b18(0x690) = CONST 
    0x53b38: CALLPRIVATE v53b18(0x690)

    Begin block 0x530f8
    prev=[0x11d], succ=[]
    =================================
    0x53118: v53118(0x659) = CONST 
    0x53138: CALLPRIVATE v53118(0x659)

    Begin block 0x526f8
    prev=[0x112], succ=[]
    =================================
    0x52718: v52718(0x62c) = CONST 
    0x52738: CALLPRIVATE v52718(0x62c)

    Begin block 0x51cf8
    prev=[0x107], succ=[]
    =================================
    0x51d18: v51d18(0x5ff) = CONST 
    0x51d38: CALLPRIVATE v51d18(0x5ff)

    Begin block 0x512f8
    prev=[0xfc], succ=[]
    =================================
    0x51318: v51318(0x5bc) = CONST 
    0x51338: CALLPRIVATE v51318(0x5bc)

    Begin block 0x508f8
    prev=[0xf1], succ=[]
    =================================
    0x50918: v50918(0x5a5) = CONST 
    0x50938: CALLPRIVATE v50918(0x5a5)

    Begin block 0x4fef8
    prev=[0xe6], succ=[]
    =================================
    0x4ff18: v4ff18(0x56e) = CONST 
    0x4ff38: CALLPRIVATE v4ff18(0x56e)

    Begin block 0x4f4f8
    prev=[0xdb], succ=[]
    =================================
    0x4f518: v4f518(0x564) = CONST 
    0x4f538: CALLPRIVATE v4f518(0x564)

    Begin block 0x4eaf8
    prev=[0xd0], succ=[]
    =================================
    0x4eb18: v4eb18(0x539) = CONST 
    0x4eb38: CALLPRIVATE v4eb18(0x539)

    Begin block 0x4e0f8
    prev=[0xc5], succ=[]
    =================================
    0x4e118: v4e118(0x4b4) = CONST 
    0x4e138: CALLPRIVATE v4e118(0x4b4)

    Begin block 0x4d6f8
    prev=[0xba], succ=[]
    =================================
    0x4d718: v4d718(0x489) = CONST 
    0x4d738: CALLPRIVATE v4d718(0x489)

    Begin block 0x4ccf8
    prev=[0xaf], succ=[]
    =================================
    0x4cd18: v4cd18(0x457) = CONST 
    0x4cd38: CALLPRIVATE v4cd18(0x457)

    Begin block 0x4c2f8
    prev=[0xa4], succ=[]
    =================================
    0x4c318: v4c318(0x42a) = CONST 
    0x4c338: CALLPRIVATE v4c318(0x42a)

    Begin block 0x4b8f8
    prev=[0x99], succ=[]
    =================================
    0x4b918: v4b918(0x3d3) = CONST 
    0x4b938: CALLPRIVATE v4b918(0x3d3)

    Begin block 0x4aef8
    prev=[0x8e], succ=[]
    =================================
    0x4af18: v4af18(0x37c) = CONST 
    0x4af38: CALLPRIVATE v4af18(0x37c)

    Begin block 0x4a4f8
    prev=[0x83], succ=[]
    =================================
    0x4a518: v4a518(0x325) = CONST 
    0x4a538: CALLPRIVATE v4a518(0x325)

    Begin block 0x49af8
    prev=[0x78], succ=[]
    =================================
    0x49b18: v49b18(0x2ca) = CONST 
    0x49b38: CALLPRIVATE v49b18(0x2ca)

    Begin block 0x490f8
    prev=[0x6d], succ=[]
    =================================
    0x49118: v49118(0x29d) = CONST 
    0x49138: CALLPRIVATE v49118(0x29d)

    Begin block 0x486f8
    prev=[0x62], succ=[]
    =================================
    0x48718: v48718(0x25a) = CONST 
    0x48738: CALLPRIVATE v48718(0x25a)

    Begin block 0x47cf8
    prev=[0x57], succ=[]
    =================================
    0x47d18: v47d18(0x22d) = CONST 
    0x47d38: CALLPRIVATE v47d18(0x22d)

    Begin block 0x472f8
    prev=[0x4c], succ=[]
    =================================
    0x47318: v47318(0x216) = CONST 
    0x47338: CALLPRIVATE v47318(0x216)

    Begin block 0x468f8
    prev=[0x41], succ=[]
    =================================
    0x46918: v46918(0x1e7) = CONST 
    0x46938: CALLPRIVATE v46918(0x1e7)

    Begin block 0x45ef8
    prev=[0xd], succ=[]
    =================================
    0x45f18: v45f18(0x190) = CONST 
    0x45f38: CALLPRIVATE v45f18(0x190)

}

function 0x13cc(v13ccarg0, v13ccarg1, v13ccarg2, v13ccarg3, v13ccarg4, v13ccarg5) private {
    Begin block 0x13cc
    prev=[], succ=[0x13d8]
    =================================
    0x13cd: v13cd(0x13d8) = CONST 
    0x13d1: v13d1(0x0) = CONST 
    0x13d4: v13d4(0xc21) = CONST 
    0x13d7: CALLPRIVATE v13d4(0xc21), v13ccarg4, v13d1(0x0), v13ccarg3, v13cd(0x13d8)

    Begin block 0x13d8
    prev=[0x13cc], succ=[]
    =================================
    0x13de: RETURNPRIVATE v13ccarg5

}

function 0x13e5(v13e5arg0) private {
    Begin block 0x13e5
    prev=[], succ=[0x143c, 0x1440]
    =================================
    0x13e6: v13e6 = CALLER 
    0x13e7: v13e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fc: v13fc = AND v13e7(0xffffffffffffffffffffffffffffffffffffffff), v13e6
    0x13fd: v13fd(0x0) = CONST 
    0x1401: v1401 = SLOAD v13fd(0x0)
    0x1403: v1403(0x100) = CONST 
    0x1406: v1406(0x1) = EXP v1403(0x100), v13fd(0x0)
    0x1408: v1408 = DIV v1401, v1406(0x1)
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v1408
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v141e
    0x1435: v1435 = EQ v1434, v13fc
    0x1436: v1436 = ISZERO v1435
    0x1437: v1437 = ISZERO v1436
    0x1438: v1438(0x1440) = CONST 
    0x143b: JUMPI v1438(0x1440), v1437

    Begin block 0x143c
    prev=[0x13e5], succ=[]
    =================================
    0x143c: v143c(0x0) = CONST 
    0x143f: REVERT v143c(0x0), v143c(0x0)

    Begin block 0x1440
    prev=[0x13e5], succ=[]
    =================================
    0x1441: RETURNPRIVATE v13e5arg0

}

function 0x15c2(v15c2arg0, v15c2arg1) private {
    Begin block 0x15c2
    prev=[], succ=[0x1615, 0x1666]
    =================================
    0x15c3: v15c3(0x1) = CONST 
    0x15c5: v15c5(0x0) = CONST 
    0x15c7: v15c7 = CALLER 
    0x15c8: v15c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15dd: v15dd = AND v15c8(0xffffffffffffffffffffffffffffffffffffffff), v15c7
    0x15de: v15de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f3: v15f3 = AND v15de(0xffffffffffffffffffffffffffffffffffffffff), v15dd
    0x15f5: MSTORE v15c5(0x0), v15f3
    0x15f6: v15f6(0x20) = CONST 
    0x15f8: v15f8(0x20) = ADD v15f6(0x20), v15c5(0x0)
    0x15fb: MSTORE v15f8(0x20), v15c3(0x1)
    0x15fc: v15fc(0x20) = CONST 
    0x15fe: v15fe(0x40) = ADD v15fc(0x20), v15f8(0x20)
    0x15ff: v15ff(0x0) = CONST 
    0x1601: v1601 = SHA3 v15ff(0x0), v15fe(0x40)
    0x1602: v1602(0x0) = CONST 
    0x1605: v1605 = SLOAD v1601
    0x1607: v1607(0x100) = CONST 
    0x160a: v160a(0x1) = EXP v1607(0x100), v1602(0x0)
    0x160c: v160c = DIV v1605, v160a(0x1)
    0x160d: v160d(0xff) = CONST 
    0x160f: v160f = AND v160d(0xff), v160c
    0x1611: v1611(0x1666) = CONST 
    0x1614: JUMPI v1611(0x1666), v160f

    Begin block 0x1615
    prev=[0x15c2], succ=[0x1666]
    =================================
    0x1616: v1616 = CALLER 
    0x1617: v1617(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162c: v162c = AND v1617(0xffffffffffffffffffffffffffffffffffffffff), v1616
    0x162d: v162d(0x0) = CONST 
    0x1631: v1631 = SLOAD v162d(0x0)
    0x1633: v1633(0x100) = CONST 
    0x1636: v1636(0x1) = EXP v1633(0x100), v162d(0x0)
    0x1638: v1638 = DIV v1631, v1636(0x1)
    0x1639: v1639(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164e: v164e = AND v1639(0xffffffffffffffffffffffffffffffffffffffff), v1638
    0x164f: v164f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1664: v1664 = AND v164f(0xffffffffffffffffffffffffffffffffffffffff), v164e
    0x1665: v1665 = EQ v1664, v162c
    0x88cc: v88cc(0x1666) = CONST 
    0x88ec: JUMP v88cc(0x1666)

    Begin block 0x1666
    prev=[0x15c2, 0x1615], succ=[0x166d, 0x1671]
    =================================
    0x1666_0x0: v1666_0 = PHI v160f, v1665
    0x1667: v1667 = ISZERO v1666_0
    0x1668: v1668 = ISZERO v1667
    0x1669: v1669(0x1671) = CONST 
    0x166c: JUMPI v1669(0x1671), v1668

    Begin block 0x166d
    prev=[0x1666], succ=[]
    =================================
    0x166d: v166d(0x0) = CONST 
    0x1670: REVERT v166d(0x0), v166d(0x0)

    Begin block 0x1671
    prev=[0x1666], succ=[0x167e, 0x1682]
    =================================
    0x1672: v1672(0x4) = CONST 
    0x1674: v1674 = SLOAD v1672(0x4)
    0x1676: v1676 = GT v15c2arg0, v1674
    0x1677: v1677 = ISZERO v1676
    0x1678: v1678 = ISZERO v1677
    0x1679: v1679 = ISZERO v1678
    0x167a: v167a(0x1682) = CONST 
    0x167d: JUMPI v167a(0x1682), v1679

    Begin block 0x167e
    prev=[0x1671], succ=[]
    =================================
    0x167e: v167e(0x0) = CONST 
    0x1681: REVERT v167e(0x0), v167e(0x0)

    Begin block 0x1682
    prev=[0x1671], succ=[0x16bf, 0x16c8]
    =================================
    0x1683: v1683 = CALLER 
    0x1684: v1684(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1699: v1699 = AND v1684(0xffffffffffffffffffffffffffffffffffffffff), v1683
    0x169a: v169a(0x8fc) = CONST 
    0x16a0: v16a0 = ISZERO v15c2arg0
    0x16a1: v16a1 = MUL v16a0, v169a(0x8fc)
    0x16a3: v16a3(0x40) = CONST 
    0x16a5: v16a5 = MLOAD v16a3(0x40)
    0x16a6: v16a6(0x0) = CONST 
    0x16a8: v16a8(0x40) = CONST 
    0x16aa: v16aa = MLOAD v16a8(0x40)
    0x16ad: v16ad = SUB v16a5, v16aa
    0x16b2: v16b2 = CALL v16a1, v1699, v15c2arg0, v16aa, v16ad, v16aa, v16a6(0x0)
    0x16b8: v16b8 = ISZERO v16b2
    0x16ba: v16ba = ISZERO v16b8
    0x16bb: v16bb(0x16c8) = CONST 
    0x16be: JUMPI v16bb(0x16c8), v16ba

    Begin block 0x16bf
    prev=[0x1682], succ=[]
    =================================
    0x16bf: v16bf = RETURNDATASIZE 
    0x16c0: v16c0(0x0) = CONST 
    0x16c3: RETURNDATACOPY v16c0(0x0), v16c0(0x0), v16bf
    0x16c4: v16c4 = RETURNDATASIZE 
    0x16c5: v16c5(0x0) = CONST 
    0x16c7: REVERT v16c5(0x0), v16c4

    Begin block 0x16c8
    prev=[0x1682], succ=[]
    =================================
    0x16cb: RETURNPRIVATE v15c2arg1

}

function 0x179b(v179barg0, v179barg1) private {
    Begin block 0x179b
    prev=[], succ=[0x1895, 0x1899]
    =================================
    0x179c: v179c(0x0) = CONST 
    0x179f: v179f(0x3) = CONST 
    0x17a1: v17a1(0x0) = CONST 
    0x17a4: v17a4 = SLOAD v179f(0x3)
    0x17a6: v17a6(0x100) = CONST 
    0x17a9: v17a9(0x1) = EXP v17a6(0x100), v17a1(0x0)
    0x17ab: v17ab = DIV v17a4, v17a9(0x1)
    0x17ac: v17ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c1: v17c1 = AND v17ac(0xffffffffffffffffffffffffffffffffffffffff), v17ab
    0x17c2: v17c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d7: v17d7 = AND v17c2(0xffffffffffffffffffffffffffffffffffffffff), v17c1
    0x17d8: v17d8(0x29a00e7c) = CONST 
    0x17dd: v17dd(0x2) = CONST 
    0x17df: v17df(0x1) = CONST 
    0x17e2: v17e2 = SLOAD v17dd(0x2)
    0x17e4: v17e4(0x100) = CONST 
    0x17e7: v17e7(0x100) = EXP v17e4(0x100), v17df(0x1)
    0x17e9: v17e9 = DIV v17e2, v17e7(0x100)
    0x17ea: v17ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ff: v17ff = AND v17ea(0xffffffffffffffffffffffffffffffffffffffff), v17e9
    0x1800: v1800(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1815: v1815 = AND v1800(0xffffffffffffffffffffffffffffffffffffffff), v17ff
    0x1816: v1816(0x70a08231) = CONST 
    0x181b: v181b = ADDRESS 
    0x181c: v181c(0x40) = CONST 
    0x181e: v181e = MLOAD v181c(0x40)
    0x1820: v1820(0xffffffff) = CONST 
    0x1825: v1825(0x70a08231) = AND v1820(0xffffffff), v1816(0x70a08231)
    0x1826: v1826(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1844: v1844(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1826(0x100000000000000000000000000000000000000000000000000000000), v1825(0x70a08231)
    0x1846: MSTORE v181e, v1844(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1847: v1847(0x4) = CONST 
    0x1849: v1849 = ADD v1847(0x4), v181e
    0x184c: v184c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1861: v1861 = AND v184c(0xffffffffffffffffffffffffffffffffffffffff), v181b
    0x1862: v1862(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1877: v1877 = AND v1862(0xffffffffffffffffffffffffffffffffffffffff), v1861
    0x1879: MSTORE v1849, v1877
    0x187a: v187a(0x20) = CONST 
    0x187c: v187c = ADD v187a(0x20), v1849
    0x1880: v1880(0x20) = CONST 
    0x1882: v1882(0x40) = CONST 
    0x1884: v1884 = MLOAD v1882(0x40)
    0x1887: v1887 = SUB v187c, v1884
    0x1889: v1889(0x0) = CONST 
    0x188d: v188d = EXTCODESIZE v1815
    0x188e: v188e = ISZERO v188d
    0x1890: v1890 = ISZERO v188e
    0x1891: v1891(0x1899) = CONST 
    0x1894: JUMPI v1891(0x1899), v1890

    Begin block 0x1895
    prev=[0x179b], succ=[]
    =================================
    0x1895: v1895(0x0) = CONST 
    0x1898: REVERT v1895(0x0), v1895(0x0)

    Begin block 0x1899
    prev=[0x179b], succ=[0x18a4, 0x18ad]
    =================================
    0x189b: v189b = GAS 
    0x189c: v189c = CALL v189b, v1815, v1889(0x0), v1884, v1887, v1884, v1880(0x20)
    0x189d: v189d = ISZERO v189c
    0x189f: v189f = ISZERO v189d
    0x18a0: v18a0(0x18ad) = CONST 
    0x18a3: JUMPI v18a0(0x18ad), v189f

    Begin block 0x18a4
    prev=[0x1899], succ=[]
    =================================
    0x18a4: v18a4 = RETURNDATASIZE 
    0x18a5: v18a5(0x0) = CONST 
    0x18a8: RETURNDATACOPY v18a5(0x0), v18a5(0x0), v18a4
    0x18a9: v18a9 = RETURNDATASIZE 
    0x18aa: v18aa(0x0) = CONST 
    0x18ac: REVERT v18aa(0x0), v18a9

    Begin block 0x18ad
    prev=[0x1899], succ=[0x18bf, 0x18c3]
    =================================
    0x18b2: v18b2(0x40) = CONST 
    0x18b4: v18b4 = MLOAD v18b2(0x40)
    0x18b5: v18b5 = RETURNDATASIZE 
    0x18b6: v18b6(0x20) = CONST 
    0x18b9: v18b9 = LT v18b5, v18b6(0x20)
    0x18ba: v18ba = ISZERO v18b9
    0x18bb: v18bb(0x18c3) = CONST 
    0x18be: JUMPI v18bb(0x18c3), v18ba

    Begin block 0x18bf
    prev=[0x18ad], succ=[]
    =================================
    0x18bf: v18bf(0x0) = CONST 
    0x18c2: REVERT v18bf(0x0), v18bf(0x0)

    Begin block 0x18c3
    prev=[0x18ad], succ=[0x196f, 0x1973]
    =================================
    0x18c5: v18c5 = ADD v18b4, v18b5
    0x18c9: v18c9 = MLOAD v18b4
    0x18cb: v18cb(0x20) = CONST 
    0x18cd: v18cd = ADD v18cb(0x20), v18b4
    0x18d5: v18d5(0x3) = CONST 
    0x18d7: v18d7(0x1c) = CONST 
    0x18da: v18da = SLOAD v18d5(0x3)
    0x18dc: v18dc(0x100) = CONST 
    0x18df: v18df(0x100000000000000000000000000000000000000000000000000000000) = EXP v18dc(0x100), v18d7(0x1c)
    0x18e1: v18e1 = DIV v18da, v18df(0x100000000000000000000000000000000000000000000000000000000)
    0x18e2: v18e2(0xffffffff) = CONST 
    0x18e7: v18e7 = AND v18e2(0xffffffff), v18e1
    0x18e8: v18e8(0xffffffff) = CONST 
    0x18ed: v18ed = AND v18e8(0xffffffff), v18e7
    0x18ee: v18ee(0x2) = CONST 
    0x18f0: v18f0(0x1) = CONST 
    0x18f3: v18f3 = SLOAD v18ee(0x2)
    0x18f5: v18f5(0x100) = CONST 
    0x18f8: v18f8(0x100) = EXP v18f5(0x100), v18f0(0x1)
    0x18fa: v18fa = DIV v18f3, v18f8(0x100)
    0x18fb: v18fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1910: v1910 = AND v18fb(0xffffffffffffffffffffffffffffffffffffffff), v18fa
    0x1911: v1911(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1926: v1926 = AND v1911(0xffffffffffffffffffffffffffffffffffffffff), v1910
    0x1927: v1927(0x18160ddd) = CONST 
    0x192c: v192c(0x40) = CONST 
    0x192e: v192e = MLOAD v192c(0x40)
    0x1930: v1930(0xffffffff) = CONST 
    0x1935: v1935(0x18160ddd) = AND v1930(0xffffffff), v1927(0x18160ddd)
    0x1936: v1936(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1954: v1954(0x18160ddd00000000000000000000000000000000000000000000000000000000) = MUL v1936(0x100000000000000000000000000000000000000000000000000000000), v1935(0x18160ddd)
    0x1956: MSTORE v192e, v1954(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x1957: v1957(0x4) = CONST 
    0x1959: v1959 = ADD v1957(0x4), v192e
    0x195a: v195a(0x20) = CONST 
    0x195c: v195c(0x40) = CONST 
    0x195e: v195e = MLOAD v195c(0x40)
    0x1961: v1961 = SUB v1959, v195e
    0x1963: v1963(0x0) = CONST 
    0x1967: v1967 = EXTCODESIZE v1926
    0x1968: v1968 = ISZERO v1967
    0x196a: v196a = ISZERO v1968
    0x196b: v196b(0x1973) = CONST 
    0x196e: JUMPI v196b(0x1973), v196a

    Begin block 0x196f
    prev=[0x18c3], succ=[]
    =================================
    0x196f: v196f(0x0) = CONST 
    0x1972: REVERT v196f(0x0), v196f(0x0)

    Begin block 0x1973
    prev=[0x18c3], succ=[0x197e, 0x1987]
    =================================
    0x1975: v1975 = GAS 
    0x1976: v1976 = CALL v1975, v1926, v1963(0x0), v195e, v1961, v195e, v195a(0x20)
    0x1977: v1977 = ISZERO v1976
    0x1979: v1979 = ISZERO v1977
    0x197a: v197a(0x1987) = CONST 
    0x197d: JUMPI v197a(0x1987), v1979

    Begin block 0x197e
    prev=[0x1973], succ=[]
    =================================
    0x197e: v197e = RETURNDATASIZE 
    0x197f: v197f(0x0) = CONST 
    0x1982: RETURNDATACOPY v197f(0x0), v197f(0x0), v197e
    0x1983: v1983 = RETURNDATASIZE 
    0x1984: v1984(0x0) = CONST 
    0x1986: REVERT v1984(0x0), v1983

    Begin block 0x1987
    prev=[0x1973], succ=[0x1999, 0x199d]
    =================================
    0x198c: v198c(0x40) = CONST 
    0x198e: v198e = MLOAD v198c(0x40)
    0x198f: v198f = RETURNDATASIZE 
    0x1990: v1990(0x20) = CONST 
    0x1993: v1993 = LT v198f, v1990(0x20)
    0x1994: v1994 = ISZERO v1993
    0x1995: v1995(0x199d) = CONST 
    0x1998: JUMPI v1995(0x199d), v1994

    Begin block 0x1999
    prev=[0x1987], succ=[]
    =================================
    0x1999: v1999(0x0) = CONST 
    0x199c: REVERT v1999(0x0), v1999(0x0)

    Begin block 0x199d
    prev=[0x1987], succ=[0x19b6, 0x19b7]
    =================================
    0x199f: v199f = ADD v198e, v198f
    0x19a3: v19a3 = MLOAD v198e
    0x19a5: v19a5(0x20) = CONST 
    0x19a7: v19a7 = ADD v19a5(0x20), v198e
    0x19b0: v19b0 = ISZERO v18ed
    0x19b1: v19b1 = ISZERO v19b0
    0x19b2: v19b2(0x19b7) = CONST 
    0x19b5: JUMPI v19b2(0x19b7), v19b1

    Begin block 0x19b6
    prev=[0x199d], succ=[]
    =================================
    0x19b6: THROW 

    Begin block 0x19b7
    prev=[0x199d], succ=[0x1a58, 0x1a5c]
    =================================
    0x19b8: v19b8 = DIV v19a3, v18ed
    0x19b9: v19b9 = SUB v19b8, v18c9
    0x19ba: v19ba(0x5) = CONST 
    0x19bc: v19bc = SLOAD v19ba(0x5)
    0x19bd: v19bd = ADDRESS 
    0x19be: v19be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d3: v19d3 = AND v19be(0xffffffffffffffffffffffffffffffffffffffff), v19bd
    0x19d4: v19d4 = BALANCE v19d3
    0x19d5: v19d5 = ADD v19d4, v19bc
    0x19d6: v19d6(0x3) = CONST 
    0x19d8: v19d8(0x14) = CONST 
    0x19db: v19db = SLOAD v19d6(0x3)
    0x19dd: v19dd(0x100) = CONST 
    0x19e0: v19e0(0x10000000000000000000000000000000000000000) = EXP v19dd(0x100), v19d8(0x14)
    0x19e2: v19e2 = DIV v19db, v19e0(0x10000000000000000000000000000000000000000)
    0x19e3: v19e3(0xffffffff) = CONST 
    0x19e8: v19e8 = AND v19e3(0xffffffff), v19e2
    0x19ea: v19ea(0x40) = CONST 
    0x19ec: v19ec = MLOAD v19ea(0x40)
    0x19ee: v19ee(0xffffffff) = CONST 
    0x19f3: v19f3 = AND v19ee(0xffffffff), v17d8(0x29a00e7c)
    0x19f4: v19f4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a12: v1a12 = MUL v19f4(0x100000000000000000000000000000000000000000000000000000000), v19f3
    0x1a14: MSTORE v19ec, v1a12
    0x1a15: v1a15(0x4) = CONST 
    0x1a17: v1a17 = ADD v1a15(0x4), v19ec
    0x1a1b: MSTORE v1a17, v19b9
    0x1a1c: v1a1c(0x20) = CONST 
    0x1a1e: v1a1e = ADD v1a1c(0x20), v1a17
    0x1a21: MSTORE v1a1e, v19d5
    0x1a22: v1a22(0x20) = CONST 
    0x1a24: v1a24 = ADD v1a22(0x20), v1a1e
    0x1a26: v1a26(0xffffffff) = CONST 
    0x1a2b: v1a2b = AND v1a26(0xffffffff), v19e8
    0x1a2c: v1a2c(0xffffffff) = CONST 
    0x1a31: v1a31 = AND v1a2c(0xffffffff), v1a2b
    0x1a33: MSTORE v1a24, v1a31
    0x1a34: v1a34(0x20) = CONST 
    0x1a36: v1a36 = ADD v1a34(0x20), v1a24
    0x1a39: MSTORE v1a36, v179barg0
    0x1a3a: v1a3a(0x20) = CONST 
    0x1a3c: v1a3c = ADD v1a3a(0x20), v1a36
    0x1a43: v1a43(0x20) = CONST 
    0x1a45: v1a45(0x40) = CONST 
    0x1a47: v1a47 = MLOAD v1a45(0x40)
    0x1a4a: v1a4a = SUB v1a3c, v1a47
    0x1a4c: v1a4c(0x0) = CONST 
    0x1a50: v1a50 = EXTCODESIZE v17d7
    0x1a51: v1a51 = ISZERO v1a50
    0x1a53: v1a53 = ISZERO v1a51
    0x1a54: v1a54(0x1a5c) = CONST 
    0x1a57: JUMPI v1a54(0x1a5c), v1a53

    Begin block 0x1a58
    prev=[0x19b7], succ=[]
    =================================
    0x1a58: v1a58(0x0) = CONST 
    0x1a5b: REVERT v1a58(0x0), v1a58(0x0)

    Begin block 0x1a5c
    prev=[0x19b7], succ=[0x1a67, 0x1a70]
    =================================
    0x1a5e: v1a5e = GAS 
    0x1a5f: v1a5f = CALL v1a5e, v17d7, v1a4c(0x0), v1a47, v1a4a, v1a47, v1a43(0x20)
    0x1a60: v1a60 = ISZERO v1a5f
    0x1a62: v1a62 = ISZERO v1a60
    0x1a63: v1a63(0x1a70) = CONST 
    0x1a66: JUMPI v1a63(0x1a70), v1a62

    Begin block 0x1a67
    prev=[0x1a5c], succ=[]
    =================================
    0x1a67: v1a67 = RETURNDATASIZE 
    0x1a68: v1a68(0x0) = CONST 
    0x1a6b: RETURNDATACOPY v1a68(0x0), v1a68(0x0), v1a67
    0x1a6c: v1a6c = RETURNDATASIZE 
    0x1a6d: v1a6d(0x0) = CONST 
    0x1a6f: REVERT v1a6d(0x0), v1a6c

    Begin block 0x1a70
    prev=[0x1a5c], succ=[0x1a82, 0x1a86]
    =================================
    0x1a75: v1a75(0x40) = CONST 
    0x1a77: v1a77 = MLOAD v1a75(0x40)
    0x1a78: v1a78 = RETURNDATASIZE 
    0x1a79: v1a79(0x20) = CONST 
    0x1a7c: v1a7c = LT v1a78, v1a79(0x20)
    0x1a7d: v1a7d = ISZERO v1a7c
    0x1a7e: v1a7e(0x1a86) = CONST 
    0x1a81: JUMPI v1a7e(0x1a86), v1a7d

    Begin block 0x1a82
    prev=[0x1a70], succ=[]
    =================================
    0x1a82: v1a82(0x0) = CONST 
    0x1a85: REVERT v1a82(0x0), v1a82(0x0)

    Begin block 0x1a86
    prev=[0x1a70], succ=[0x1ac0, 0x1ac1]
    =================================
    0x1a88: v1a88 = ADD v1a77, v1a78
    0x1a8c: v1a8c = MLOAD v1a77
    0x1a8e: v1a8e(0x20) = CONST 
    0x1a90: v1a90 = ADD v1a8e(0x20), v1a77
    0x1a9a: v1a9a(0xf4240) = CONST 
    0x1a9e: v1a9e(0x3) = CONST 
    0x1aa0: v1aa0(0x18) = CONST 
    0x1aa3: v1aa3 = SLOAD v1a9e(0x3)
    0x1aa5: v1aa5(0x100) = CONST 
    0x1aa8: v1aa8(0x1000000000000000000000000000000000000000000000000) = EXP v1aa5(0x100), v1aa0(0x18)
    0x1aaa: v1aaa = DIV v1aa3, v1aa8(0x1000000000000000000000000000000000000000000000000)
    0x1aab: v1aab(0xffffffff) = CONST 
    0x1ab0: v1ab0 = AND v1aab(0xffffffff), v1aaa
    0x1ab1: v1ab1(0xffffffff) = CONST 
    0x1ab6: v1ab6 = AND v1ab1(0xffffffff), v1ab0
    0x1ab8: v1ab8 = MUL v1a8c, v1ab6
    0x1aba: v1aba(0x0) = ISZERO v1a9a(0xf4240)
    0x1abb: v1abb(0x1) = ISZERO v1aba(0x0)
    0x1abc: v1abc(0x1ac1) = CONST 
    0x1abf: JUMPI v1abc(0x1ac1), v1abb(0x1)

    Begin block 0x1ac0
    prev=[0x1a86], succ=[]
    =================================
    0x1ac0: THROW 

    Begin block 0x1ac1
    prev=[0x1a86], succ=[0x1b7f, 0x1b83]
    =================================
    0x1ac2: v1ac2 = DIV v1ab8, v1a9a(0xf4240)
    0x1ac4: v1ac4 = SUB v1a8c, v1ac2
    0x1ac7: v1ac7(0x2) = CONST 
    0x1ac9: v1ac9(0x1) = CONST 
    0x1acc: v1acc = SLOAD v1ac7(0x2)
    0x1ace: v1ace(0x100) = CONST 
    0x1ad1: v1ad1(0x100) = EXP v1ace(0x100), v1ac9(0x1)
    0x1ad3: v1ad3 = DIV v1acc, v1ad1(0x100)
    0x1ad4: v1ad4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae9: v1ae9 = AND v1ad4(0xffffffffffffffffffffffffffffffffffffffff), v1ad3
    0x1aea: v1aea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aff: v1aff = AND v1aea(0xffffffffffffffffffffffffffffffffffffffff), v1ae9
    0x1b00: v1b00(0x70a08231) = CONST 
    0x1b05: v1b05 = ADDRESS 
    0x1b06: v1b06(0x40) = CONST 
    0x1b08: v1b08 = MLOAD v1b06(0x40)
    0x1b0a: v1b0a(0xffffffff) = CONST 
    0x1b0f: v1b0f(0x70a08231) = AND v1b0a(0xffffffff), v1b00(0x70a08231)
    0x1b10: v1b10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b2e: v1b2e(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1b10(0x100000000000000000000000000000000000000000000000000000000), v1b0f(0x70a08231)
    0x1b30: MSTORE v1b08, v1b2e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1b31: v1b31(0x4) = CONST 
    0x1b33: v1b33 = ADD v1b31(0x4), v1b08
    0x1b36: v1b36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b4b: v1b4b = AND v1b36(0xffffffffffffffffffffffffffffffffffffffff), v1b05
    0x1b4c: v1b4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b61: v1b61 = AND v1b4c(0xffffffffffffffffffffffffffffffffffffffff), v1b4b
    0x1b63: MSTORE v1b33, v1b61
    0x1b64: v1b64(0x20) = CONST 
    0x1b66: v1b66 = ADD v1b64(0x20), v1b33
    0x1b6a: v1b6a(0x20) = CONST 
    0x1b6c: v1b6c(0x40) = CONST 
    0x1b6e: v1b6e = MLOAD v1b6c(0x40)
    0x1b71: v1b71 = SUB v1b66, v1b6e
    0x1b73: v1b73(0x0) = CONST 
    0x1b77: v1b77 = EXTCODESIZE v1aff
    0x1b78: v1b78 = ISZERO v1b77
    0x1b7a: v1b7a = ISZERO v1b78
    0x1b7b: v1b7b(0x1b83) = CONST 
    0x1b7e: JUMPI v1b7b(0x1b83), v1b7a

    Begin block 0x1b7f
    prev=[0x1ac1], succ=[]
    =================================
    0x1b7f: v1b7f(0x0) = CONST 
    0x1b82: REVERT v1b7f(0x0), v1b7f(0x0)

    Begin block 0x1b83
    prev=[0x1ac1], succ=[0x1b8e, 0x1b97]
    =================================
    0x1b85: v1b85 = GAS 
    0x1b86: v1b86 = CALL v1b85, v1aff, v1b73(0x0), v1b6e, v1b71, v1b6e, v1b6a(0x20)
    0x1b87: v1b87 = ISZERO v1b86
    0x1b89: v1b89 = ISZERO v1b87
    0x1b8a: v1b8a(0x1b97) = CONST 
    0x1b8d: JUMPI v1b8a(0x1b97), v1b89

    Begin block 0x1b8e
    prev=[0x1b83], succ=[]
    =================================
    0x1b8e: v1b8e = RETURNDATASIZE 
    0x1b8f: v1b8f(0x0) = CONST 
    0x1b92: RETURNDATACOPY v1b8f(0x0), v1b8f(0x0), v1b8e
    0x1b93: v1b93 = RETURNDATASIZE 
    0x1b94: v1b94(0x0) = CONST 
    0x1b96: REVERT v1b94(0x0), v1b93

    Begin block 0x1b97
    prev=[0x1b83], succ=[0x1ba9, 0x1bad]
    =================================
    0x1b9c: v1b9c(0x40) = CONST 
    0x1b9e: v1b9e = MLOAD v1b9c(0x40)
    0x1b9f: v1b9f = RETURNDATASIZE 
    0x1ba0: v1ba0(0x20) = CONST 
    0x1ba3: v1ba3 = LT v1b9f, v1ba0(0x20)
    0x1ba4: v1ba4 = ISZERO v1ba3
    0x1ba5: v1ba5(0x1bad) = CONST 
    0x1ba8: JUMPI v1ba5(0x1bad), v1ba4

    Begin block 0x1ba9
    prev=[0x1b97], succ=[]
    =================================
    0x1ba9: v1ba9(0x0) = CONST 
    0x1bac: REVERT v1ba9(0x0), v1ba9(0x0)

    Begin block 0x1bad
    prev=[0x1b97], succ=[0x1bc6, 0x1cc4]
    =================================
    0x1baf: v1baf = ADD v1b9e, v1b9f
    0x1bb3: v1bb3 = MLOAD v1b9e
    0x1bb5: v1bb5(0x20) = CONST 
    0x1bb7: v1bb7 = ADD v1bb5(0x20), v1b9e
    0x1bc0: v1bc0 = GT v1ac4, v1bb3
    0x1bc1: v1bc1 = ISZERO v1bc0
    0x1bc2: v1bc2(0x1cc4) = CONST 
    0x1bc5: JUMPI v1bc2(0x1cc4), v1bc1

    Begin block 0x1bc6
    prev=[0x1bad], succ=[0x1c7e, 0x1c82]
    =================================
    0x1bc6: v1bc6(0x2) = CONST 
    0x1bc8: v1bc8(0x1) = CONST 
    0x1bcb: v1bcb = SLOAD v1bc6(0x2)
    0x1bcd: v1bcd(0x100) = CONST 
    0x1bd0: v1bd0(0x100) = EXP v1bcd(0x100), v1bc8(0x1)
    0x1bd2: v1bd2 = DIV v1bcb, v1bd0(0x100)
    0x1bd3: v1bd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1be8: v1be8 = AND v1bd3(0xffffffffffffffffffffffffffffffffffffffff), v1bd2
    0x1be9: v1be9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bfe: v1bfe = AND v1be9(0xffffffffffffffffffffffffffffffffffffffff), v1be8
    0x1bff: v1bff(0x70a08231) = CONST 
    0x1c04: v1c04 = ADDRESS 
    0x1c05: v1c05(0x40) = CONST 
    0x1c07: v1c07 = MLOAD v1c05(0x40)
    0x1c09: v1c09(0xffffffff) = CONST 
    0x1c0e: v1c0e(0x70a08231) = AND v1c09(0xffffffff), v1bff(0x70a08231)
    0x1c0f: v1c0f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1c2d: v1c2d(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1c0f(0x100000000000000000000000000000000000000000000000000000000), v1c0e(0x70a08231)
    0x1c2f: MSTORE v1c07, v1c2d(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1c30: v1c30(0x4) = CONST 
    0x1c32: v1c32 = ADD v1c30(0x4), v1c07
    0x1c35: v1c35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c4a: v1c4a = AND v1c35(0xffffffffffffffffffffffffffffffffffffffff), v1c04
    0x1c4b: v1c4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c60: v1c60 = AND v1c4b(0xffffffffffffffffffffffffffffffffffffffff), v1c4a
    0x1c62: MSTORE v1c32, v1c60
    0x1c63: v1c63(0x20) = CONST 
    0x1c65: v1c65 = ADD v1c63(0x20), v1c32
    0x1c69: v1c69(0x20) = CONST 
    0x1c6b: v1c6b(0x40) = CONST 
    0x1c6d: v1c6d = MLOAD v1c6b(0x40)
    0x1c70: v1c70 = SUB v1c65, v1c6d
    0x1c72: v1c72(0x0) = CONST 
    0x1c76: v1c76 = EXTCODESIZE v1bfe
    0x1c77: v1c77 = ISZERO v1c76
    0x1c79: v1c79 = ISZERO v1c77
    0x1c7a: v1c7a(0x1c82) = CONST 
    0x1c7d: JUMPI v1c7a(0x1c82), v1c79

    Begin block 0x1c7e
    prev=[0x1bc6], succ=[]
    =================================
    0x1c7e: v1c7e(0x0) = CONST 
    0x1c81: REVERT v1c7e(0x0), v1c7e(0x0)

    Begin block 0x1c82
    prev=[0x1bc6], succ=[0x1c8d, 0x1c96]
    =================================
    0x1c84: v1c84 = GAS 
    0x1c85: v1c85 = CALL v1c84, v1bfe, v1c72(0x0), v1c6d, v1c70, v1c6d, v1c69(0x20)
    0x1c86: v1c86 = ISZERO v1c85
    0x1c88: v1c88 = ISZERO v1c86
    0x1c89: v1c89(0x1c96) = CONST 
    0x1c8c: JUMPI v1c89(0x1c96), v1c88

    Begin block 0x1c8d
    prev=[0x1c82], succ=[]
    =================================
    0x1c8d: v1c8d = RETURNDATASIZE 
    0x1c8e: v1c8e(0x0) = CONST 
    0x1c91: RETURNDATACOPY v1c8e(0x0), v1c8e(0x0), v1c8d
    0x1c92: v1c92 = RETURNDATASIZE 
    0x1c93: v1c93(0x0) = CONST 
    0x1c95: REVERT v1c93(0x0), v1c92

    Begin block 0x1c96
    prev=[0x1c82], succ=[0x1ca8, 0x1cac]
    =================================
    0x1c9b: v1c9b(0x40) = CONST 
    0x1c9d: v1c9d = MLOAD v1c9b(0x40)
    0x1c9e: v1c9e = RETURNDATASIZE 
    0x1c9f: v1c9f(0x20) = CONST 
    0x1ca2: v1ca2 = LT v1c9e, v1c9f(0x20)
    0x1ca3: v1ca3 = ISZERO v1ca2
    0x1ca4: v1ca4(0x1cac) = CONST 
    0x1ca7: JUMPI v1ca4(0x1cac), v1ca3

    Begin block 0x1ca8
    prev=[0x1c96], succ=[]
    =================================
    0x1ca8: v1ca8(0x0) = CONST 
    0x1cab: REVERT v1ca8(0x0), v1ca8(0x0)

    Begin block 0x1cac
    prev=[0x1c96], succ=[0x189f8]
    =================================
    0x1cae: v1cae = ADD v1c9d, v1c9e
    0x1cb2: v1cb2 = MLOAD v1c9d
    0x1cb4: v1cb4(0x20) = CONST 
    0x1cb6: v1cb6 = ADD v1cb4(0x20), v1c9d
    0x1cc0: v1cc0(0x189f8) = CONST 
    0x1cc3: JUMP v1cc0(0x189f8)

    Begin block 0x189f8
    prev=[0x1cac], succ=[]
    =================================
    0x189fd: RETURNPRIVATE v179barg1, v1cb2

    Begin block 0x1cc4
    prev=[0x1bad], succ=[0x18a42]
    =================================
    0x9ccc: v9ccc(0x18a42) = CONST 
    0x9cec: JUMP v9ccc(0x18a42)

    Begin block 0x18a42
    prev=[0x1cc4], succ=[]
    =================================
    0x18a47: RETURNPRIVATE v179barg1, v1ac4

}

function fallback()() public {
    Begin block 0x18b
    prev=[], succ=[]
    =================================
    0x18c: v18c(0x0) = CONST 
    0x18f: REVERT v18c(0x0), v18c(0x0)

}

function creator()() public {
    Begin block 0x190
    prev=[], succ=[0x198, 0x19c]
    =================================
    0x191: v191 = CALLVALUE 
    0x193: v193 = ISZERO v191
    0x194: v194(0x19c) = CONST 
    0x197: JUMPI v194(0x19c), v193

    Begin block 0x198
    prev=[0x190], succ=[]
    =================================
    0x198: v198(0x0) = CONST 
    0x19b: REVERT v198(0x0), v198(0x0)

    Begin block 0x19c
    prev=[0x190], succ=[0x86a]
    =================================
    0x19e: v19e(0x1a5) = CONST 
    0x1a1: v1a1(0x86a) = CONST 
    0x1a4: JUMP v1a1(0x86a)

    Begin block 0x86a
    prev=[0x19c], succ=[0x1a5]
    =================================
    0x86b: v86b(0x0) = CONST 
    0x86f: v86f = SLOAD v86b(0x0)
    0x871: v871(0x100) = CONST 
    0x874: v874(0x1) = EXP v871(0x100), v86b(0x0)
    0x876: v876 = DIV v86f, v874(0x1)
    0x877: v877(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88c: v88c = AND v877(0xffffffffffffffffffffffffffffffffffffffff), v876
    0x88e: JUMP v19e(0x1a5)

    Begin block 0x1a5
    prev=[0x86a], succ=[]
    =================================
    0x1a6: v1a6(0x40) = CONST 
    0x1a8: v1a8 = MLOAD v1a6(0x40)
    0x1ab: v1ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c0: v1c0 = AND v1ab(0xffffffffffffffffffffffffffffffffffffffff), v88c
    0x1c1: v1c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d6: v1d6 = AND v1c1(0xffffffffffffffffffffffffffffffffffffffff), v1c0
    0x1d8: MSTORE v1a8, v1d6
    0x1d9: v1d9(0x20) = CONST 
    0x1db: v1db = ADD v1d9(0x20), v1a8
    0x1df: v1df(0x40) = CONST 
    0x1e1: v1e1 = MLOAD v1df(0x40)
    0x1e4: v1e4 = SUB v1db, v1e1
    0x1e6: RETURN v1e1, v1e4

}

function 0x1db0(v1db0arg0, v1db0arg1, v1db0arg2) private {
    Begin block 0x1db0
    prev=[], succ=[0x1ea9, 0x1ead]
    =================================
    0x1db1: v1db1(0x0) = CONST 
    0x1db3: v1db3(0x3) = CONST 
    0x1db5: v1db5(0x0) = CONST 
    0x1db8: v1db8 = SLOAD v1db3(0x3)
    0x1dba: v1dba(0x100) = CONST 
    0x1dbd: v1dbd(0x1) = EXP v1dba(0x100), v1db5(0x0)
    0x1dbf: v1dbf = DIV v1db8, v1dbd(0x1)
    0x1dc0: v1dc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd5: v1dd5 = AND v1dc0(0xffffffffffffffffffffffffffffffffffffffff), v1dbf
    0x1dd6: v1dd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1deb: v1deb = AND v1dd6(0xffffffffffffffffffffffffffffffffffffffff), v1dd5
    0x1dec: v1dec(0x49f9b0f7) = CONST 
    0x1df1: v1df1(0x2) = CONST 
    0x1df3: v1df3(0x1) = CONST 
    0x1df6: v1df6 = SLOAD v1df1(0x2)
    0x1df8: v1df8(0x100) = CONST 
    0x1dfb: v1dfb(0x100) = EXP v1df8(0x100), v1df3(0x1)
    0x1dfd: v1dfd = DIV v1df6, v1dfb(0x100)
    0x1dfe: v1dfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e13: v1e13 = AND v1dfe(0xffffffffffffffffffffffffffffffffffffffff), v1dfd
    0x1e14: v1e14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e29: v1e29 = AND v1e14(0xffffffffffffffffffffffffffffffffffffffff), v1e13
    0x1e2a: v1e2a(0x70a08231) = CONST 
    0x1e2f: v1e2f = ADDRESS 
    0x1e30: v1e30(0x40) = CONST 
    0x1e32: v1e32 = MLOAD v1e30(0x40)
    0x1e34: v1e34(0xffffffff) = CONST 
    0x1e39: v1e39(0x70a08231) = AND v1e34(0xffffffff), v1e2a(0x70a08231)
    0x1e3a: v1e3a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1e58: v1e58(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1e3a(0x100000000000000000000000000000000000000000000000000000000), v1e39(0x70a08231)
    0x1e5a: MSTORE v1e32, v1e58(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1e5b: v1e5b(0x4) = CONST 
    0x1e5d: v1e5d = ADD v1e5b(0x4), v1e32
    0x1e60: v1e60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e75: v1e75 = AND v1e60(0xffffffffffffffffffffffffffffffffffffffff), v1e2f
    0x1e76: v1e76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e8b: v1e8b = AND v1e76(0xffffffffffffffffffffffffffffffffffffffff), v1e75
    0x1e8d: MSTORE v1e5d, v1e8b
    0x1e8e: v1e8e(0x20) = CONST 
    0x1e90: v1e90 = ADD v1e8e(0x20), v1e5d
    0x1e94: v1e94(0x20) = CONST 
    0x1e96: v1e96(0x40) = CONST 
    0x1e98: v1e98 = MLOAD v1e96(0x40)
    0x1e9b: v1e9b = SUB v1e90, v1e98
    0x1e9d: v1e9d(0x0) = CONST 
    0x1ea1: v1ea1 = EXTCODESIZE v1e29
    0x1ea2: v1ea2 = ISZERO v1ea1
    0x1ea4: v1ea4 = ISZERO v1ea2
    0x1ea5: v1ea5(0x1ead) = CONST 
    0x1ea8: JUMPI v1ea5(0x1ead), v1ea4

    Begin block 0x1ea9
    prev=[0x1db0], succ=[]
    =================================
    0x1ea9: v1ea9(0x0) = CONST 
    0x1eac: REVERT v1ea9(0x0), v1ea9(0x0)

    Begin block 0x1ead
    prev=[0x1db0], succ=[0x1eb8, 0x1ec1]
    =================================
    0x1eaf: v1eaf = GAS 
    0x1eb0: v1eb0 = CALL v1eaf, v1e29, v1e9d(0x0), v1e98, v1e9b, v1e98, v1e94(0x20)
    0x1eb1: v1eb1 = ISZERO v1eb0
    0x1eb3: v1eb3 = ISZERO v1eb1
    0x1eb4: v1eb4(0x1ec1) = CONST 
    0x1eb7: JUMPI v1eb4(0x1ec1), v1eb3

    Begin block 0x1eb8
    prev=[0x1ead], succ=[]
    =================================
    0x1eb8: v1eb8 = RETURNDATASIZE 
    0x1eb9: v1eb9(0x0) = CONST 
    0x1ebc: RETURNDATACOPY v1eb9(0x0), v1eb9(0x0), v1eb8
    0x1ebd: v1ebd = RETURNDATASIZE 
    0x1ebe: v1ebe(0x0) = CONST 
    0x1ec0: REVERT v1ebe(0x0), v1ebd

    Begin block 0x1ec1
    prev=[0x1ead], succ=[0x1ed3, 0x1ed7]
    =================================
    0x1ec6: v1ec6(0x40) = CONST 
    0x1ec8: v1ec8 = MLOAD v1ec6(0x40)
    0x1ec9: v1ec9 = RETURNDATASIZE 
    0x1eca: v1eca(0x20) = CONST 
    0x1ecd: v1ecd = LT v1ec9, v1eca(0x20)
    0x1ece: v1ece = ISZERO v1ecd
    0x1ecf: v1ecf(0x1ed7) = CONST 
    0x1ed2: JUMPI v1ecf(0x1ed7), v1ece

    Begin block 0x1ed3
    prev=[0x1ec1], succ=[]
    =================================
    0x1ed3: v1ed3(0x0) = CONST 
    0x1ed6: REVERT v1ed3(0x0), v1ed3(0x0)

    Begin block 0x1ed7
    prev=[0x1ec1], succ=[0x1f83, 0x1f87]
    =================================
    0x1ed9: v1ed9 = ADD v1ec8, v1ec9
    0x1edd: v1edd = MLOAD v1ec8
    0x1edf: v1edf(0x20) = CONST 
    0x1ee1: v1ee1 = ADD v1edf(0x20), v1ec8
    0x1ee9: v1ee9(0x3) = CONST 
    0x1eeb: v1eeb(0x1c) = CONST 
    0x1eee: v1eee = SLOAD v1ee9(0x3)
    0x1ef0: v1ef0(0x100) = CONST 
    0x1ef3: v1ef3(0x100000000000000000000000000000000000000000000000000000000) = EXP v1ef0(0x100), v1eeb(0x1c)
    0x1ef5: v1ef5 = DIV v1eee, v1ef3(0x100000000000000000000000000000000000000000000000000000000)
    0x1ef6: v1ef6(0xffffffff) = CONST 
    0x1efb: v1efb = AND v1ef6(0xffffffff), v1ef5
    0x1efc: v1efc(0xffffffff) = CONST 
    0x1f01: v1f01 = AND v1efc(0xffffffff), v1efb
    0x1f02: v1f02(0x2) = CONST 
    0x1f04: v1f04(0x1) = CONST 
    0x1f07: v1f07 = SLOAD v1f02(0x2)
    0x1f09: v1f09(0x100) = CONST 
    0x1f0c: v1f0c(0x100) = EXP v1f09(0x100), v1f04(0x1)
    0x1f0e: v1f0e = DIV v1f07, v1f0c(0x100)
    0x1f0f: v1f0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f24: v1f24 = AND v1f0f(0xffffffffffffffffffffffffffffffffffffffff), v1f0e
    0x1f25: v1f25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f3a: v1f3a = AND v1f25(0xffffffffffffffffffffffffffffffffffffffff), v1f24
    0x1f3b: v1f3b(0x18160ddd) = CONST 
    0x1f40: v1f40(0x40) = CONST 
    0x1f42: v1f42 = MLOAD v1f40(0x40)
    0x1f44: v1f44(0xffffffff) = CONST 
    0x1f49: v1f49(0x18160ddd) = AND v1f44(0xffffffff), v1f3b(0x18160ddd)
    0x1f4a: v1f4a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1f68: v1f68(0x18160ddd00000000000000000000000000000000000000000000000000000000) = MUL v1f4a(0x100000000000000000000000000000000000000000000000000000000), v1f49(0x18160ddd)
    0x1f6a: MSTORE v1f42, v1f68(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x1f6b: v1f6b(0x4) = CONST 
    0x1f6d: v1f6d = ADD v1f6b(0x4), v1f42
    0x1f6e: v1f6e(0x20) = CONST 
    0x1f70: v1f70(0x40) = CONST 
    0x1f72: v1f72 = MLOAD v1f70(0x40)
    0x1f75: v1f75 = SUB v1f6d, v1f72
    0x1f77: v1f77(0x0) = CONST 
    0x1f7b: v1f7b = EXTCODESIZE v1f3a
    0x1f7c: v1f7c = ISZERO v1f7b
    0x1f7e: v1f7e = ISZERO v1f7c
    0x1f7f: v1f7f(0x1f87) = CONST 
    0x1f82: JUMPI v1f7f(0x1f87), v1f7e

    Begin block 0x1f83
    prev=[0x1ed7], succ=[]
    =================================
    0x1f83: v1f83(0x0) = CONST 
    0x1f86: REVERT v1f83(0x0), v1f83(0x0)

    Begin block 0x1f87
    prev=[0x1ed7], succ=[0x1f92, 0x1f9b]
    =================================
    0x1f89: v1f89 = GAS 
    0x1f8a: v1f8a = CALL v1f89, v1f3a, v1f77(0x0), v1f72, v1f75, v1f72, v1f6e(0x20)
    0x1f8b: v1f8b = ISZERO v1f8a
    0x1f8d: v1f8d = ISZERO v1f8b
    0x1f8e: v1f8e(0x1f9b) = CONST 
    0x1f91: JUMPI v1f8e(0x1f9b), v1f8d

    Begin block 0x1f92
    prev=[0x1f87], succ=[]
    =================================
    0x1f92: v1f92 = RETURNDATASIZE 
    0x1f93: v1f93(0x0) = CONST 
    0x1f96: RETURNDATACOPY v1f93(0x0), v1f93(0x0), v1f92
    0x1f97: v1f97 = RETURNDATASIZE 
    0x1f98: v1f98(0x0) = CONST 
    0x1f9a: REVERT v1f98(0x0), v1f97

    Begin block 0x1f9b
    prev=[0x1f87], succ=[0x1fad, 0x1fb1]
    =================================
    0x1fa0: v1fa0(0x40) = CONST 
    0x1fa2: v1fa2 = MLOAD v1fa0(0x40)
    0x1fa3: v1fa3 = RETURNDATASIZE 
    0x1fa4: v1fa4(0x20) = CONST 
    0x1fa7: v1fa7 = LT v1fa3, v1fa4(0x20)
    0x1fa8: v1fa8 = ISZERO v1fa7
    0x1fa9: v1fa9(0x1fb1) = CONST 
    0x1fac: JUMPI v1fa9(0x1fb1), v1fa8

    Begin block 0x1fad
    prev=[0x1f9b], succ=[]
    =================================
    0x1fad: v1fad(0x0) = CONST 
    0x1fb0: REVERT v1fad(0x0), v1fad(0x0)

    Begin block 0x1fb1
    prev=[0x1f9b], succ=[0x1fca, 0x1fcb]
    =================================
    0x1fb3: v1fb3 = ADD v1fa2, v1fa3
    0x1fb7: v1fb7 = MLOAD v1fa2
    0x1fb9: v1fb9(0x20) = CONST 
    0x1fbb: v1fbb = ADD v1fb9(0x20), v1fa2
    0x1fc4: v1fc4 = ISZERO v1f01
    0x1fc5: v1fc5 = ISZERO v1fc4
    0x1fc6: v1fc6(0x1fcb) = CONST 
    0x1fc9: JUMPI v1fc6(0x1fcb), v1fc5

    Begin block 0x1fca
    prev=[0x1fb1], succ=[]
    =================================
    0x1fca: THROW 

    Begin block 0x1fcb
    prev=[0x1fb1], succ=[0x206c, 0x2070]
    =================================
    0x1fcc: v1fcc = DIV v1fb7, v1f01
    0x1fcd: v1fcd = SUB v1fcc, v1edd
    0x1fce: v1fce(0x5) = CONST 
    0x1fd0: v1fd0 = SLOAD v1fce(0x5)
    0x1fd1: v1fd1 = ADDRESS 
    0x1fd2: v1fd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fe7: v1fe7 = AND v1fd2(0xffffffffffffffffffffffffffffffffffffffff), v1fd1
    0x1fe8: v1fe8 = BALANCE v1fe7
    0x1fe9: v1fe9 = ADD v1fe8, v1fd0
    0x1fea: v1fea(0x3) = CONST 
    0x1fec: v1fec(0x14) = CONST 
    0x1fef: v1fef = SLOAD v1fea(0x3)
    0x1ff1: v1ff1(0x100) = CONST 
    0x1ff4: v1ff4(0x10000000000000000000000000000000000000000) = EXP v1ff1(0x100), v1fec(0x14)
    0x1ff6: v1ff6 = DIV v1fef, v1ff4(0x10000000000000000000000000000000000000000)
    0x1ff7: v1ff7(0xffffffff) = CONST 
    0x1ffc: v1ffc = AND v1ff7(0xffffffff), v1ff6
    0x1ffe: v1ffe(0x40) = CONST 
    0x2000: v2000 = MLOAD v1ffe(0x40)
    0x2002: v2002(0xffffffff) = CONST 
    0x2007: v2007 = AND v2002(0xffffffff), v1dec(0x49f9b0f7)
    0x2008: v2008(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2026: v2026 = MUL v2008(0x100000000000000000000000000000000000000000000000000000000), v2007
    0x2028: MSTORE v2000, v2026
    0x2029: v2029(0x4) = CONST 
    0x202b: v202b = ADD v2029(0x4), v2000
    0x202f: MSTORE v202b, v1fcd
    0x2030: v2030(0x20) = CONST 
    0x2032: v2032 = ADD v2030(0x20), v202b
    0x2035: MSTORE v2032, v1fe9
    0x2036: v2036(0x20) = CONST 
    0x2038: v2038 = ADD v2036(0x20), v2032
    0x203a: v203a(0xffffffff) = CONST 
    0x203f: v203f = AND v203a(0xffffffff), v1ffc
    0x2040: v2040(0xffffffff) = CONST 
    0x2045: v2045 = AND v2040(0xffffffff), v203f
    0x2047: MSTORE v2038, v2045
    0x2048: v2048(0x20) = CONST 
    0x204a: v204a = ADD v2048(0x20), v2038
    0x204d: MSTORE v204a, v1db0arg1
    0x204e: v204e(0x20) = CONST 
    0x2050: v2050 = ADD v204e(0x20), v204a
    0x2057: v2057(0x20) = CONST 
    0x2059: v2059(0x40) = CONST 
    0x205b: v205b = MLOAD v2059(0x40)
    0x205e: v205e = SUB v2050, v205b
    0x2060: v2060(0x0) = CONST 
    0x2064: v2064 = EXTCODESIZE v1deb
    0x2065: v2065 = ISZERO v2064
    0x2067: v2067 = ISZERO v2065
    0x2068: v2068(0x2070) = CONST 
    0x206b: JUMPI v2068(0x2070), v2067

    Begin block 0x206c
    prev=[0x1fcb], succ=[]
    =================================
    0x206c: v206c(0x0) = CONST 
    0x206f: REVERT v206c(0x0), v206c(0x0)

    Begin block 0x2070
    prev=[0x1fcb], succ=[0x207b, 0x2084]
    =================================
    0x2072: v2072 = GAS 
    0x2073: v2073 = CALL v2072, v1deb, v2060(0x0), v205b, v205e, v205b, v2057(0x20)
    0x2074: v2074 = ISZERO v2073
    0x2076: v2076 = ISZERO v2074
    0x2077: v2077(0x2084) = CONST 
    0x207a: JUMPI v2077(0x2084), v2076

    Begin block 0x207b
    prev=[0x2070], succ=[]
    =================================
    0x207b: v207b = RETURNDATASIZE 
    0x207c: v207c(0x0) = CONST 
    0x207f: RETURNDATACOPY v207c(0x0), v207c(0x0), v207b
    0x2080: v2080 = RETURNDATASIZE 
    0x2081: v2081(0x0) = CONST 
    0x2083: REVERT v2081(0x0), v2080

    Begin block 0x2084
    prev=[0x2070], succ=[0x2096, 0x209a]
    =================================
    0x2089: v2089(0x40) = CONST 
    0x208b: v208b = MLOAD v2089(0x40)
    0x208c: v208c = RETURNDATASIZE 
    0x208d: v208d(0x20) = CONST 
    0x2090: v2090 = LT v208c, v208d(0x20)
    0x2091: v2091 = ISZERO v2090
    0x2092: v2092(0x209a) = CONST 
    0x2095: JUMPI v2092(0x209a), v2091

    Begin block 0x2096
    prev=[0x2084], succ=[]
    =================================
    0x2096: v2096(0x0) = CONST 
    0x2099: REVERT v2096(0x0), v2096(0x0)

    Begin block 0x209a
    prev=[0x2084], succ=[0x20d4, 0x20d5]
    =================================
    0x209c: v209c = ADD v208b, v208c
    0x20a0: v20a0 = MLOAD v208b
    0x20a2: v20a2(0x20) = CONST 
    0x20a4: v20a4 = ADD v20a2(0x20), v208b
    0x20ae: v20ae(0xf4240) = CONST 
    0x20b2: v20b2(0x3) = CONST 
    0x20b4: v20b4(0x18) = CONST 
    0x20b7: v20b7 = SLOAD v20b2(0x3)
    0x20b9: v20b9(0x100) = CONST 
    0x20bc: v20bc(0x1000000000000000000000000000000000000000000000000) = EXP v20b9(0x100), v20b4(0x18)
    0x20be: v20be = DIV v20b7, v20bc(0x1000000000000000000000000000000000000000000000000)
    0x20bf: v20bf(0xffffffff) = CONST 
    0x20c4: v20c4 = AND v20bf(0xffffffff), v20be
    0x20c5: v20c5(0xffffffff) = CONST 
    0x20ca: v20ca = AND v20c5(0xffffffff), v20c4
    0x20cc: v20cc = MUL v20a0, v20ca
    0x20ce: v20ce(0x0) = ISZERO v20ae(0xf4240)
    0x20cf: v20cf(0x1) = ISZERO v20ce(0x0)
    0x20d0: v20d0(0x20d5) = CONST 
    0x20d3: JUMPI v20d0(0x20d5), v20cf(0x1)

    Begin block 0x20d4
    prev=[0x209a], succ=[]
    =================================
    0x20d4: THROW 

    Begin block 0x20d5
    prev=[0x209a], succ=[0x20f1, 0x20f5]
    =================================
    0x20d6: v20d6 = DIV v20cc, v20ae(0xf4240)
    0x20d8: v20d8 = SUB v20a0, v20d6
    0x20db: v20db(0x2) = CONST 
    0x20dd: v20dd(0x0) = CONST 
    0x20e0: v20e0 = SLOAD v20db(0x2)
    0x20e2: v20e2(0x100) = CONST 
    0x20e5: v20e5(0x1) = EXP v20e2(0x100), v20dd(0x0)
    0x20e7: v20e7 = DIV v20e0, v20e5(0x1)
    0x20e8: v20e8(0xff) = CONST 
    0x20ea: v20ea = AND v20e8(0xff), v20e7
    0x20eb: v20eb = ISZERO v20ea
    0x20ec: v20ec = ISZERO v20eb
    0x20ed: v20ed(0x20f5) = CONST 
    0x20f0: JUMPI v20ed(0x20f5), v20ec

    Begin block 0x20f1
    prev=[0x20d5], succ=[]
    =================================
    0x20f1: v20f1(0x0) = CONST 
    0x20f4: REVERT v20f1(0x0), v20f1(0x0)

    Begin block 0x20f5
    prev=[0x20d5], succ=[0x2100, 0x2104]
    =================================
    0x20f8: v20f8 = LT v20d8, v1db0arg0
    0x20f9: v20f9 = ISZERO v20f8
    0x20fa: v20fa = ISZERO v20f9
    0x20fb: v20fb = ISZERO v20fa
    0x20fc: v20fc(0x2104) = CONST 
    0x20ff: JUMPI v20fc(0x2104), v20fb

    Begin block 0x2100
    prev=[0x20f5], succ=[]
    =================================
    0x2100: v2100(0x0) = CONST 
    0x2103: REVERT v2100(0x0), v2100(0x0)

    Begin block 0x2104
    prev=[0x20f5], succ=[0x2126, 0x212a]
    =================================
    0x2105: v2105 = ADDRESS 
    0x2106: v2106(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211b: v211b = AND v2106(0xffffffffffffffffffffffffffffffffffffffff), v2105
    0x211c: v211c = BALANCE v211b
    0x211e: v211e = GT v20d8, v211c
    0x211f: v211f = ISZERO v211e
    0x2120: v2120 = ISZERO v211f
    0x2121: v2121 = ISZERO v2120
    0x2122: v2122(0x212a) = CONST 
    0x2125: JUMPI v2122(0x212a), v2121

    Begin block 0x2126
    prev=[0x2104], succ=[]
    =================================
    0x2126: v2126(0x0) = CONST 
    0x2129: REVERT v2126(0x0), v2126(0x0)

    Begin block 0x212a
    prev=[0x2104], succ=[0x221f, 0x2223]
    =================================
    0x212b: v212b(0x2) = CONST 
    0x212d: v212d(0x1) = CONST 
    0x2130: v2130 = SLOAD v212b(0x2)
    0x2132: v2132(0x100) = CONST 
    0x2135: v2135(0x100) = EXP v2132(0x100), v212d(0x1)
    0x2137: v2137 = DIV v2130, v2135(0x100)
    0x2138: v2138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x214d: v214d = AND v2138(0xffffffffffffffffffffffffffffffffffffffff), v2137
    0x214e: v214e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2163: v2163 = AND v214e(0xffffffffffffffffffffffffffffffffffffffff), v214d
    0x2164: v2164(0x23b872dd) = CONST 
    0x2169: v2169 = CALLER 
    0x216a: v216a = ADDRESS 
    0x216c: v216c(0x40) = CONST 
    0x216e: v216e = MLOAD v216c(0x40)
    0x2170: v2170(0xffffffff) = CONST 
    0x2175: v2175(0x23b872dd) = AND v2170(0xffffffff), v2164(0x23b872dd)
    0x2176: v2176(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2194: v2194(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v2176(0x100000000000000000000000000000000000000000000000000000000), v2175(0x23b872dd)
    0x2196: MSTORE v216e, v2194(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x2197: v2197(0x4) = CONST 
    0x2199: v2199 = ADD v2197(0x4), v216e
    0x219c: v219c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21b1: v21b1 = AND v219c(0xffffffffffffffffffffffffffffffffffffffff), v2169
    0x21b2: v21b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21c7: v21c7 = AND v21b2(0xffffffffffffffffffffffffffffffffffffffff), v21b1
    0x21c9: MSTORE v2199, v21c7
    0x21ca: v21ca(0x20) = CONST 
    0x21cc: v21cc = ADD v21ca(0x20), v2199
    0x21ce: v21ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21e3: v21e3 = AND v21ce(0xffffffffffffffffffffffffffffffffffffffff), v216a
    0x21e4: v21e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f9: v21f9 = AND v21e4(0xffffffffffffffffffffffffffffffffffffffff), v21e3
    0x21fb: MSTORE v21cc, v21f9
    0x21fc: v21fc(0x20) = CONST 
    0x21fe: v21fe = ADD v21fc(0x20), v21cc
    0x2201: MSTORE v21fe, v1db0arg1
    0x2202: v2202(0x20) = CONST 
    0x2204: v2204 = ADD v2202(0x20), v21fe
    0x220a: v220a(0x20) = CONST 
    0x220c: v220c(0x40) = CONST 
    0x220e: v220e = MLOAD v220c(0x40)
    0x2211: v2211 = SUB v2204, v220e
    0x2213: v2213(0x0) = CONST 
    0x2217: v2217 = EXTCODESIZE v2163
    0x2218: v2218 = ISZERO v2217
    0x221a: v221a = ISZERO v2218
    0x221b: v221b(0x2223) = CONST 
    0x221e: JUMPI v221b(0x2223), v221a

    Begin block 0x221f
    prev=[0x212a], succ=[]
    =================================
    0x221f: v221f(0x0) = CONST 
    0x2222: REVERT v221f(0x0), v221f(0x0)

    Begin block 0x2223
    prev=[0x212a], succ=[0x222e, 0x2237]
    =================================
    0x2225: v2225 = GAS 
    0x2226: v2226 = CALL v2225, v2163, v2213(0x0), v220e, v2211, v220e, v220a(0x20)
    0x2227: v2227 = ISZERO v2226
    0x2229: v2229 = ISZERO v2227
    0x222a: v222a(0x2237) = CONST 
    0x222d: JUMPI v222a(0x2237), v2229

    Begin block 0x222e
    prev=[0x2223], succ=[]
    =================================
    0x222e: v222e = RETURNDATASIZE 
    0x222f: v222f(0x0) = CONST 
    0x2232: RETURNDATACOPY v222f(0x0), v222f(0x0), v222e
    0x2233: v2233 = RETURNDATASIZE 
    0x2234: v2234(0x0) = CONST 
    0x2236: REVERT v2234(0x0), v2233

    Begin block 0x2237
    prev=[0x2223], succ=[0x2249, 0x224d]
    =================================
    0x223c: v223c(0x40) = CONST 
    0x223e: v223e = MLOAD v223c(0x40)
    0x223f: v223f = RETURNDATASIZE 
    0x2240: v2240(0x20) = CONST 
    0x2243: v2243 = LT v223f, v2240(0x20)
    0x2244: v2244 = ISZERO v2243
    0x2245: v2245(0x224d) = CONST 
    0x2248: JUMPI v2245(0x224d), v2244

    Begin block 0x2249
    prev=[0x2237], succ=[]
    =================================
    0x2249: v2249(0x0) = CONST 
    0x224c: REVERT v2249(0x0), v2249(0x0)

    Begin block 0x224d
    prev=[0x2237], succ=[0x2265, 0x2269]
    =================================
    0x224f: v224f = ADD v223e, v223f
    0x2253: v2253 = MLOAD v223e
    0x2255: v2255(0x20) = CONST 
    0x2257: v2257 = ADD v2255(0x20), v223e
    0x225f: v225f = ISZERO v2253
    0x2260: v2260 = ISZERO v225f
    0x2261: v2261(0x2269) = CONST 
    0x2264: JUMPI v2261(0x2269), v2260

    Begin block 0x2265
    prev=[0x224d], succ=[]
    =================================
    0x2265: v2265(0x0) = CONST 
    0x2268: REVERT v2265(0x0), v2265(0x0)

    Begin block 0x2269
    prev=[0x224d], succ=[0x2290, 0x2291]
    =================================
    0x226a: v226a(0xf4240) = CONST 
    0x226e: v226e(0x3) = CONST 
    0x2270: v2270(0x18) = CONST 
    0x2273: v2273 = SLOAD v226e(0x3)
    0x2275: v2275(0x100) = CONST 
    0x2278: v2278(0x1000000000000000000000000000000000000000000000000) = EXP v2275(0x100), v2270(0x18)
    0x227a: v227a = DIV v2273, v2278(0x1000000000000000000000000000000000000000000000000)
    0x227b: v227b(0xffffffff) = CONST 
    0x2280: v2280 = AND v227b(0xffffffff), v227a
    0x2281: v2281(0xffffffff) = CONST 
    0x2286: v2286 = AND v2281(0xffffffff), v2280
    0x2288: v2288 = MUL v20d8, v2286
    0x228a: v228a(0x0) = ISZERO v226a(0xf4240)
    0x228b: v228b(0x1) = ISZERO v228a(0x0)
    0x228c: v228c(0x2291) = CONST 
    0x228f: JUMPI v228c(0x2291), v228b(0x1)

    Begin block 0x2290
    prev=[0x2269], succ=[]
    =================================
    0x2290: THROW 

    Begin block 0x2291
    prev=[0x2269], succ=[0x2334, 0x233d]
    =================================
    0x2292: v2292 = DIV v2288, v226a(0xf4240)
    0x2293: v2293(0x4) = CONST 
    0x2295: v2295(0x0) = CONST 
    0x2299: v2299 = SLOAD v2293(0x4)
    0x229a: v229a = ADD v2299, v2292
    0x22a0: SSTORE v2293(0x4), v229a
    0x22a2: v22a2 = CALLER 
    0x22a3: v22a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b8: v22b8 = AND v22a3(0xffffffffffffffffffffffffffffffffffffffff), v22a2
    0x22b9: v22b9(0xed7a144fad14804d5c249145e3e0e2b63a9eb455b76aee5bc92d711e9bba3e4a) = CONST 
    0x22dc: v22dc(0x40) = CONST 
    0x22de: v22de = MLOAD v22dc(0x40)
    0x22e2: MSTORE v22de, v1db0arg1
    0x22e3: v22e3(0x20) = CONST 
    0x22e5: v22e5 = ADD v22e3(0x20), v22de
    0x22e8: MSTORE v22e5, v20d8
    0x22e9: v22e9(0x20) = CONST 
    0x22eb: v22eb = ADD v22e9(0x20), v22e5
    0x22f0: v22f0(0x40) = CONST 
    0x22f2: v22f2 = MLOAD v22f0(0x40)
    0x22f5: v22f5 = SUB v22eb, v22f2
    0x22f7: LOG2 v22f2, v22f5, v22b9(0xed7a144fad14804d5c249145e3e0e2b63a9eb455b76aee5bc92d711e9bba3e4a), v22b8
    0x22f8: v22f8 = CALLER 
    0x22f9: v22f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x230e: v230e = AND v22f9(0xffffffffffffffffffffffffffffffffffffffff), v22f8
    0x230f: v230f(0x8fc) = CONST 
    0x2315: v2315 = ISZERO v20d8
    0x2316: v2316 = MUL v2315, v230f(0x8fc)
    0x2318: v2318(0x40) = CONST 
    0x231a: v231a = MLOAD v2318(0x40)
    0x231b: v231b(0x0) = CONST 
    0x231d: v231d(0x40) = CONST 
    0x231f: v231f = MLOAD v231d(0x40)
    0x2322: v2322 = SUB v231a, v231f
    0x2327: v2327 = CALL v2316, v230e, v20d8, v231f, v2322, v231f, v231b(0x0)
    0x232d: v232d = ISZERO v2327
    0x232f: v232f = ISZERO v232d
    0x2330: v2330(0x233d) = CONST 
    0x2333: JUMPI v2330(0x233d), v232f

    Begin block 0x2334
    prev=[0x2291], succ=[]
    =================================
    0x2334: v2334 = RETURNDATASIZE 
    0x2335: v2335(0x0) = CONST 
    0x2338: RETURNDATACOPY v2335(0x0), v2335(0x0), v2334
    0x2339: v2339 = RETURNDATASIZE 
    0x233a: v233a(0x0) = CONST 
    0x233c: REVERT v233a(0x0), v2339

    Begin block 0x233d
    prev=[0x2291], succ=[]
    =================================
    0x2342: RETURNPRIVATE v1db0arg2

}

function enabled()() public {
    Begin block 0x1e7
    prev=[], succ=[0x1ef, 0x1f3]
    =================================
    0x1e8: v1e8 = CALLVALUE 
    0x1ea: v1ea = ISZERO v1e8
    0x1eb: v1eb(0x1f3) = CONST 
    0x1ee: JUMPI v1eb(0x1f3), v1ea

    Begin block 0x1ef
    prev=[0x1e7], succ=[]
    =================================
    0x1ef: v1ef(0x0) = CONST 
    0x1f2: REVERT v1ef(0x0), v1ef(0x0)

    Begin block 0x1f3
    prev=[0x1e7], succ=[0x88f]
    =================================
    0x1f5: v1f5(0x1fc) = CONST 
    0x1f8: v1f8(0x88f) = CONST 
    0x1fb: JUMP v1f8(0x88f)

    Begin block 0x88f
    prev=[0x1f3], succ=[0x1fc]
    =================================
    0x890: v890(0x2) = CONST 
    0x892: v892(0x0) = CONST 
    0x895: v895 = SLOAD v890(0x2)
    0x897: v897(0x100) = CONST 
    0x89a: v89a(0x1) = EXP v897(0x100), v892(0x0)
    0x89c: v89c = DIV v895, v89a(0x1)
    0x89d: v89d(0xff) = CONST 
    0x89f: v89f = AND v89d(0xff), v89c
    0x8a1: JUMP v1f5(0x1fc)

    Begin block 0x1fc
    prev=[0x88f], succ=[]
    =================================
    0x1fd: v1fd(0x40) = CONST 
    0x1ff: v1ff = MLOAD v1fd(0x40)
    0x202: v202 = ISZERO v89f
    0x203: v203 = ISZERO v202
    0x204: v204 = ISZERO v203
    0x205: v205 = ISZERO v204
    0x207: MSTORE v1ff, v205
    0x208: v208(0x20) = CONST 
    0x20a: v20a = ADD v208(0x20), v1ff
    0x20e: v20e(0x40) = CONST 
    0x210: v210 = MLOAD v20e(0x40)
    0x213: v213 = SUB v20a, v210
    0x215: RETURN v210, v213

}

function disable()() public {
    Begin block 0x216
    prev=[], succ=[0x21e, 0x222]
    =================================
    0x217: v217 = CALLVALUE 
    0x219: v219 = ISZERO v217
    0x21a: v21a(0x222) = CONST 
    0x21d: JUMPI v21a(0x222), v219

    Begin block 0x21e
    prev=[0x216], succ=[]
    =================================
    0x21e: v21e(0x0) = CONST 
    0x221: REVERT v21e(0x0), v21e(0x0)

    Begin block 0x222
    prev=[0x216], succ=[0x8a2]
    =================================
    0x224: v224(0x22b) = CONST 
    0x227: v227(0x8a2) = CONST 
    0x22a: JUMP v227(0x8a2)

    Begin block 0x8a2
    prev=[0x222], succ=[0x8f5, 0x946]
    =================================
    0x8a3: v8a3(0x1) = CONST 
    0x8a5: v8a5(0x0) = CONST 
    0x8a7: v8a7 = CALLER 
    0x8a8: v8a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bd: v8bd = AND v8a8(0xffffffffffffffffffffffffffffffffffffffff), v8a7
    0x8be: v8be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d3: v8d3 = AND v8be(0xffffffffffffffffffffffffffffffffffffffff), v8bd
    0x8d5: MSTORE v8a5(0x0), v8d3
    0x8d6: v8d6(0x20) = CONST 
    0x8d8: v8d8(0x20) = ADD v8d6(0x20), v8a5(0x0)
    0x8db: MSTORE v8d8(0x20), v8a3(0x1)
    0x8dc: v8dc(0x20) = CONST 
    0x8de: v8de(0x40) = ADD v8dc(0x20), v8d8(0x20)
    0x8df: v8df(0x0) = CONST 
    0x8e1: v8e1 = SHA3 v8df(0x0), v8de(0x40)
    0x8e2: v8e2(0x0) = CONST 
    0x8e5: v8e5 = SLOAD v8e1
    0x8e7: v8e7(0x100) = CONST 
    0x8ea: v8ea(0x1) = EXP v8e7(0x100), v8e2(0x0)
    0x8ec: v8ec = DIV v8e5, v8ea(0x1)
    0x8ed: v8ed(0xff) = CONST 
    0x8ef: v8ef = AND v8ed(0xff), v8ec
    0x8f1: v8f1(0x946) = CONST 
    0x8f4: JUMPI v8f1(0x946), v8ef

    Begin block 0x8f5
    prev=[0x8a2], succ=[0x946]
    =================================
    0x8f6: v8f6 = CALLER 
    0x8f7: v8f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90c: v90c = AND v8f7(0xffffffffffffffffffffffffffffffffffffffff), v8f6
    0x90d: v90d(0x0) = CONST 
    0x911: v911 = SLOAD v90d(0x0)
    0x913: v913(0x100) = CONST 
    0x916: v916(0x1) = EXP v913(0x100), v90d(0x0)
    0x918: v918 = DIV v911, v916(0x1)
    0x919: v919(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92e: v92e = AND v919(0xffffffffffffffffffffffffffffffffffffffff), v918
    0x92f: v92f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x944: v944 = AND v92f(0xffffffffffffffffffffffffffffffffffffffff), v92e
    0x945: v945 = EQ v944, v90c
    0x60cc: v60cc(0x946) = CONST 
    0x60ec: JUMP v60cc(0x946)

    Begin block 0x946
    prev=[0x8a2, 0x8f5], succ=[0x94d, 0x951]
    =================================
    0x946_0x0: v946_0 = PHI v8ef, v945
    0x947: v947 = ISZERO v946_0
    0x948: v948 = ISZERO v947
    0x949: v949(0x951) = CONST 
    0x94c: JUMPI v949(0x951), v948

    Begin block 0x94d
    prev=[0x946], succ=[]
    =================================
    0x94d: v94d(0x0) = CONST 
    0x950: REVERT v94d(0x0), v94d(0x0)

    Begin block 0x951
    prev=[0x946], succ=[0x22b]
    =================================
    0x952: v952(0x0) = CONST 
    0x954: v954(0x2) = CONST 
    0x956: v956(0x0) = CONST 
    0x958: v958(0x100) = CONST 
    0x95b: v95b(0x1) = EXP v958(0x100), v956(0x0)
    0x95d: v95d = SLOAD v954(0x2)
    0x95f: v95f(0xff) = CONST 
    0x961: v961(0xff) = MUL v95f(0xff), v95b(0x1)
    0x962: v962(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v961(0xff)
    0x963: v963 = AND v962(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v95d
    0x966: v966(0x1) = ISZERO v952(0x0)
    0x967: v967(0x0) = ISZERO v966(0x1)
    0x968: v968(0x0) = MUL v967(0x0), v95b(0x1)
    0x969: v969 = OR v968(0x0), v963
    0x96b: SSTORE v954(0x2), v969
    0x96d: JUMP v224(0x22b)

    Begin block 0x22b
    prev=[0x951], succ=[]
    =================================
    0x22c: STOP 

}

function withdrawTokens(uint256)() public {
    Begin block 0x22d
    prev=[], succ=[0x235, 0x239]
    =================================
    0x22e: v22e = CALLVALUE 
    0x230: v230 = ISZERO v22e
    0x231: v231(0x239) = CONST 
    0x234: JUMPI v231(0x239), v230

    Begin block 0x235
    prev=[0x22d], succ=[]
    =================================
    0x235: v235(0x0) = CONST 
    0x238: REVERT v235(0x0), v235(0x0)

    Begin block 0x239
    prev=[0x22d], succ=[0x258]
    =================================
    0x23b: v23b(0x258) = CONST 
    0x23e: v23e(0x4) = CONST 
    0x241: v241 = CALLDATASIZE 
    0x242: v242 = SUB v241, v23e(0x4)
    0x244: v244 = ADD v23e(0x4), v242
    0x248: v248 = CALLDATALOAD v23e(0x4)
    0x24a: v24a(0x20) = CONST 
    0x24c: v24c(0x24) = ADD v24a(0x20), v23e(0x4)
    0x254: v254(0x96e) = CONST 
    0x257: CALLPRIVATE v254(0x96e), v248, v23b(0x258)

    Begin block 0x258
    prev=[0x239], succ=[]
    =================================
    0x259: STOP 

}

function 0x2343(v2343arg0, v2343arg1) private {
    Begin block 0x2343
    prev=[], succ=[0x243c, 0x2440]
    =================================
    0x2344: v2344(0x0) = CONST 
    0x2346: v2346(0x3) = CONST 
    0x2348: v2348(0x0) = CONST 
    0x234b: v234b = SLOAD v2346(0x3)
    0x234d: v234d(0x100) = CONST 
    0x2350: v2350(0x1) = EXP v234d(0x100), v2348(0x0)
    0x2352: v2352 = DIV v234b, v2350(0x1)
    0x2353: v2353(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2368: v2368 = AND v2353(0xffffffffffffffffffffffffffffffffffffffff), v2352
    0x2369: v2369(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x237e: v237e = AND v2369(0xffffffffffffffffffffffffffffffffffffffff), v2368
    0x237f: v237f(0x29a00e7c) = CONST 
    0x2384: v2384(0x2) = CONST 
    0x2386: v2386(0x1) = CONST 
    0x2389: v2389 = SLOAD v2384(0x2)
    0x238b: v238b(0x100) = CONST 
    0x238e: v238e(0x100) = EXP v238b(0x100), v2386(0x1)
    0x2390: v2390 = DIV v2389, v238e(0x100)
    0x2391: v2391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23a6: v23a6 = AND v2391(0xffffffffffffffffffffffffffffffffffffffff), v2390
    0x23a7: v23a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23bc: v23bc = AND v23a7(0xffffffffffffffffffffffffffffffffffffffff), v23a6
    0x23bd: v23bd(0x70a08231) = CONST 
    0x23c2: v23c2 = ADDRESS 
    0x23c3: v23c3(0x40) = CONST 
    0x23c5: v23c5 = MLOAD v23c3(0x40)
    0x23c7: v23c7(0xffffffff) = CONST 
    0x23cc: v23cc(0x70a08231) = AND v23c7(0xffffffff), v23bd(0x70a08231)
    0x23cd: v23cd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x23eb: v23eb(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v23cd(0x100000000000000000000000000000000000000000000000000000000), v23cc(0x70a08231)
    0x23ed: MSTORE v23c5, v23eb(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x23ee: v23ee(0x4) = CONST 
    0x23f0: v23f0 = ADD v23ee(0x4), v23c5
    0x23f3: v23f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2408: v2408 = AND v23f3(0xffffffffffffffffffffffffffffffffffffffff), v23c2
    0x2409: v2409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x241e: v241e = AND v2409(0xffffffffffffffffffffffffffffffffffffffff), v2408
    0x2420: MSTORE v23f0, v241e
    0x2421: v2421(0x20) = CONST 
    0x2423: v2423 = ADD v2421(0x20), v23f0
    0x2427: v2427(0x20) = CONST 
    0x2429: v2429(0x40) = CONST 
    0x242b: v242b = MLOAD v2429(0x40)
    0x242e: v242e = SUB v2423, v242b
    0x2430: v2430(0x0) = CONST 
    0x2434: v2434 = EXTCODESIZE v23bc
    0x2435: v2435 = ISZERO v2434
    0x2437: v2437 = ISZERO v2435
    0x2438: v2438(0x2440) = CONST 
    0x243b: JUMPI v2438(0x2440), v2437

    Begin block 0x243c
    prev=[0x2343], succ=[]
    =================================
    0x243c: v243c(0x0) = CONST 
    0x243f: REVERT v243c(0x0), v243c(0x0)

    Begin block 0x2440
    prev=[0x2343], succ=[0x244b, 0x2454]
    =================================
    0x2442: v2442 = GAS 
    0x2443: v2443 = CALL v2442, v23bc, v2430(0x0), v242b, v242e, v242b, v2427(0x20)
    0x2444: v2444 = ISZERO v2443
    0x2446: v2446 = ISZERO v2444
    0x2447: v2447(0x2454) = CONST 
    0x244a: JUMPI v2447(0x2454), v2446

    Begin block 0x244b
    prev=[0x2440], succ=[]
    =================================
    0x244b: v244b = RETURNDATASIZE 
    0x244c: v244c(0x0) = CONST 
    0x244f: RETURNDATACOPY v244c(0x0), v244c(0x0), v244b
    0x2450: v2450 = RETURNDATASIZE 
    0x2451: v2451(0x0) = CONST 
    0x2453: REVERT v2451(0x0), v2450

    Begin block 0x2454
    prev=[0x2440], succ=[0x2466, 0x246a]
    =================================
    0x2459: v2459(0x40) = CONST 
    0x245b: v245b = MLOAD v2459(0x40)
    0x245c: v245c = RETURNDATASIZE 
    0x245d: v245d(0x20) = CONST 
    0x2460: v2460 = LT v245c, v245d(0x20)
    0x2461: v2461 = ISZERO v2460
    0x2462: v2462(0x246a) = CONST 
    0x2465: JUMPI v2462(0x246a), v2461

    Begin block 0x2466
    prev=[0x2454], succ=[]
    =================================
    0x2466: v2466(0x0) = CONST 
    0x2469: REVERT v2466(0x0), v2466(0x0)

    Begin block 0x246a
    prev=[0x2454], succ=[0x2516, 0x251a]
    =================================
    0x246c: v246c = ADD v245b, v245c
    0x2470: v2470 = MLOAD v245b
    0x2472: v2472(0x20) = CONST 
    0x2474: v2474 = ADD v2472(0x20), v245b
    0x247c: v247c(0x3) = CONST 
    0x247e: v247e(0x1c) = CONST 
    0x2481: v2481 = SLOAD v247c(0x3)
    0x2483: v2483(0x100) = CONST 
    0x2486: v2486(0x100000000000000000000000000000000000000000000000000000000) = EXP v2483(0x100), v247e(0x1c)
    0x2488: v2488 = DIV v2481, v2486(0x100000000000000000000000000000000000000000000000000000000)
    0x2489: v2489(0xffffffff) = CONST 
    0x248e: v248e = AND v2489(0xffffffff), v2488
    0x248f: v248f(0xffffffff) = CONST 
    0x2494: v2494 = AND v248f(0xffffffff), v248e
    0x2495: v2495(0x2) = CONST 
    0x2497: v2497(0x1) = CONST 
    0x249a: v249a = SLOAD v2495(0x2)
    0x249c: v249c(0x100) = CONST 
    0x249f: v249f(0x100) = EXP v249c(0x100), v2497(0x1)
    0x24a1: v24a1 = DIV v249a, v249f(0x100)
    0x24a2: v24a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24b7: v24b7 = AND v24a2(0xffffffffffffffffffffffffffffffffffffffff), v24a1
    0x24b8: v24b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24cd: v24cd = AND v24b8(0xffffffffffffffffffffffffffffffffffffffff), v24b7
    0x24ce: v24ce(0x18160ddd) = CONST 
    0x24d3: v24d3(0x40) = CONST 
    0x24d5: v24d5 = MLOAD v24d3(0x40)
    0x24d7: v24d7(0xffffffff) = CONST 
    0x24dc: v24dc(0x18160ddd) = AND v24d7(0xffffffff), v24ce(0x18160ddd)
    0x24dd: v24dd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x24fb: v24fb(0x18160ddd00000000000000000000000000000000000000000000000000000000) = MUL v24dd(0x100000000000000000000000000000000000000000000000000000000), v24dc(0x18160ddd)
    0x24fd: MSTORE v24d5, v24fb(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x24fe: v24fe(0x4) = CONST 
    0x2500: v2500 = ADD v24fe(0x4), v24d5
    0x2501: v2501(0x20) = CONST 
    0x2503: v2503(0x40) = CONST 
    0x2505: v2505 = MLOAD v2503(0x40)
    0x2508: v2508 = SUB v2500, v2505
    0x250a: v250a(0x0) = CONST 
    0x250e: v250e = EXTCODESIZE v24cd
    0x250f: v250f = ISZERO v250e
    0x2511: v2511 = ISZERO v250f
    0x2512: v2512(0x251a) = CONST 
    0x2515: JUMPI v2512(0x251a), v2511

    Begin block 0x2516
    prev=[0x246a], succ=[]
    =================================
    0x2516: v2516(0x0) = CONST 
    0x2519: REVERT v2516(0x0), v2516(0x0)

    Begin block 0x251a
    prev=[0x246a], succ=[0x2525, 0x252e]
    =================================
    0x251c: v251c = GAS 
    0x251d: v251d = CALL v251c, v24cd, v250a(0x0), v2505, v2508, v2505, v2501(0x20)
    0x251e: v251e = ISZERO v251d
    0x2520: v2520 = ISZERO v251e
    0x2521: v2521(0x252e) = CONST 
    0x2524: JUMPI v2521(0x252e), v2520

    Begin block 0x2525
    prev=[0x251a], succ=[]
    =================================
    0x2525: v2525 = RETURNDATASIZE 
    0x2526: v2526(0x0) = CONST 
    0x2529: RETURNDATACOPY v2526(0x0), v2526(0x0), v2525
    0x252a: v252a = RETURNDATASIZE 
    0x252b: v252b(0x0) = CONST 
    0x252d: REVERT v252b(0x0), v252a

    Begin block 0x252e
    prev=[0x251a], succ=[0x2540, 0x2544]
    =================================
    0x2533: v2533(0x40) = CONST 
    0x2535: v2535 = MLOAD v2533(0x40)
    0x2536: v2536 = RETURNDATASIZE 
    0x2537: v2537(0x20) = CONST 
    0x253a: v253a = LT v2536, v2537(0x20)
    0x253b: v253b = ISZERO v253a
    0x253c: v253c(0x2544) = CONST 
    0x253f: JUMPI v253c(0x2544), v253b

    Begin block 0x2540
    prev=[0x252e], succ=[]
    =================================
    0x2540: v2540(0x0) = CONST 
    0x2543: REVERT v2540(0x0), v2540(0x0)

    Begin block 0x2544
    prev=[0x252e], succ=[0x255d, 0x255e]
    =================================
    0x2546: v2546 = ADD v2535, v2536
    0x254a: v254a = MLOAD v2535
    0x254c: v254c(0x20) = CONST 
    0x254e: v254e = ADD v254c(0x20), v2535
    0x2557: v2557 = ISZERO v2494
    0x2558: v2558 = ISZERO v2557
    0x2559: v2559(0x255e) = CONST 
    0x255c: JUMPI v2559(0x255e), v2558

    Begin block 0x255d
    prev=[0x2544], succ=[]
    =================================
    0x255d: THROW 

    Begin block 0x255e
    prev=[0x2544], succ=[0x2601, 0x2605]
    =================================
    0x255f: v255f = DIV v254a, v2494
    0x2560: v2560 = SUB v255f, v2470
    0x2561: v2561 = CALLVALUE 
    0x2562: v2562(0x5) = CONST 
    0x2564: v2564 = SLOAD v2562(0x5)
    0x2565: v2565 = ADDRESS 
    0x2566: v2566(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x257b: v257b = AND v2566(0xffffffffffffffffffffffffffffffffffffffff), v2565
    0x257c: v257c = BALANCE v257b
    0x257d: v257d = ADD v257c, v2564
    0x257e: v257e = SUB v257d, v2561
    0x257f: v257f(0x3) = CONST 
    0x2581: v2581(0x14) = CONST 
    0x2584: v2584 = SLOAD v257f(0x3)
    0x2586: v2586(0x100) = CONST 
    0x2589: v2589(0x10000000000000000000000000000000000000000) = EXP v2586(0x100), v2581(0x14)
    0x258b: v258b = DIV v2584, v2589(0x10000000000000000000000000000000000000000)
    0x258c: v258c(0xffffffff) = CONST 
    0x2591: v2591 = AND v258c(0xffffffff), v258b
    0x2592: v2592 = CALLVALUE 
    0x2593: v2593(0x40) = CONST 
    0x2595: v2595 = MLOAD v2593(0x40)
    0x2597: v2597(0xffffffff) = CONST 
    0x259c: v259c = AND v2597(0xffffffff), v237f(0x29a00e7c)
    0x259d: v259d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x25bb: v25bb = MUL v259d(0x100000000000000000000000000000000000000000000000000000000), v259c
    0x25bd: MSTORE v2595, v25bb
    0x25be: v25be(0x4) = CONST 
    0x25c0: v25c0 = ADD v25be(0x4), v2595
    0x25c4: MSTORE v25c0, v2560
    0x25c5: v25c5(0x20) = CONST 
    0x25c7: v25c7 = ADD v25c5(0x20), v25c0
    0x25ca: MSTORE v25c7, v257e
    0x25cb: v25cb(0x20) = CONST 
    0x25cd: v25cd = ADD v25cb(0x20), v25c7
    0x25cf: v25cf(0xffffffff) = CONST 
    0x25d4: v25d4 = AND v25cf(0xffffffff), v2591
    0x25d5: v25d5(0xffffffff) = CONST 
    0x25da: v25da = AND v25d5(0xffffffff), v25d4
    0x25dc: MSTORE v25cd, v25da
    0x25dd: v25dd(0x20) = CONST 
    0x25df: v25df = ADD v25dd(0x20), v25cd
    0x25e2: MSTORE v25df, v2592
    0x25e3: v25e3(0x20) = CONST 
    0x25e5: v25e5 = ADD v25e3(0x20), v25df
    0x25ec: v25ec(0x20) = CONST 
    0x25ee: v25ee(0x40) = CONST 
    0x25f0: v25f0 = MLOAD v25ee(0x40)
    0x25f3: v25f3 = SUB v25e5, v25f0
    0x25f5: v25f5(0x0) = CONST 
    0x25f9: v25f9 = EXTCODESIZE v237e
    0x25fa: v25fa = ISZERO v25f9
    0x25fc: v25fc = ISZERO v25fa
    0x25fd: v25fd(0x2605) = CONST 
    0x2600: JUMPI v25fd(0x2605), v25fc

    Begin block 0x2601
    prev=[0x255e], succ=[]
    =================================
    0x2601: v2601(0x0) = CONST 
    0x2604: REVERT v2601(0x0), v2601(0x0)

    Begin block 0x2605
    prev=[0x255e], succ=[0x2610, 0x2619]
    =================================
    0x2607: v2607 = GAS 
    0x2608: v2608 = CALL v2607, v237e, v25f5(0x0), v25f0, v25f3, v25f0, v25ec(0x20)
    0x2609: v2609 = ISZERO v2608
    0x260b: v260b = ISZERO v2609
    0x260c: v260c(0x2619) = CONST 
    0x260f: JUMPI v260c(0x2619), v260b

    Begin block 0x2610
    prev=[0x2605], succ=[]
    =================================
    0x2610: v2610 = RETURNDATASIZE 
    0x2611: v2611(0x0) = CONST 
    0x2614: RETURNDATACOPY v2611(0x0), v2611(0x0), v2610
    0x2615: v2615 = RETURNDATASIZE 
    0x2616: v2616(0x0) = CONST 
    0x2618: REVERT v2616(0x0), v2615

    Begin block 0x2619
    prev=[0x2605], succ=[0x262b, 0x262f]
    =================================
    0x261e: v261e(0x40) = CONST 
    0x2620: v2620 = MLOAD v261e(0x40)
    0x2621: v2621 = RETURNDATASIZE 
    0x2622: v2622(0x20) = CONST 
    0x2625: v2625 = LT v2621, v2622(0x20)
    0x2626: v2626 = ISZERO v2625
    0x2627: v2627(0x262f) = CONST 
    0x262a: JUMPI v2627(0x262f), v2626

    Begin block 0x262b
    prev=[0x2619], succ=[]
    =================================
    0x262b: v262b(0x0) = CONST 
    0x262e: REVERT v262b(0x0), v262b(0x0)

    Begin block 0x262f
    prev=[0x2619], succ=[0x2669, 0x266a]
    =================================
    0x2631: v2631 = ADD v2620, v2621
    0x2635: v2635 = MLOAD v2620
    0x2637: v2637(0x20) = CONST 
    0x2639: v2639 = ADD v2637(0x20), v2620
    0x2643: v2643(0xf4240) = CONST 
    0x2647: v2647(0x3) = CONST 
    0x2649: v2649(0x18) = CONST 
    0x264c: v264c = SLOAD v2647(0x3)
    0x264e: v264e(0x100) = CONST 
    0x2651: v2651(0x1000000000000000000000000000000000000000000000000) = EXP v264e(0x100), v2649(0x18)
    0x2653: v2653 = DIV v264c, v2651(0x1000000000000000000000000000000000000000000000000)
    0x2654: v2654(0xffffffff) = CONST 
    0x2659: v2659 = AND v2654(0xffffffff), v2653
    0x265a: v265a(0xffffffff) = CONST 
    0x265f: v265f = AND v265a(0xffffffff), v2659
    0x2661: v2661 = MUL v2635, v265f
    0x2663: v2663(0x0) = ISZERO v2643(0xf4240)
    0x2664: v2664(0x1) = ISZERO v2663(0x0)
    0x2665: v2665(0x266a) = CONST 
    0x2668: JUMPI v2665(0x266a), v2664(0x1)

    Begin block 0x2669
    prev=[0x262f], succ=[]
    =================================
    0x2669: THROW 

    Begin block 0x266a
    prev=[0x262f], succ=[0x2686, 0x268a]
    =================================
    0x266b: v266b = DIV v2661, v2643(0xf4240)
    0x266d: v266d = SUB v2635, v266b
    0x2670: v2670(0x2) = CONST 
    0x2672: v2672(0x0) = CONST 
    0x2675: v2675 = SLOAD v2670(0x2)
    0x2677: v2677(0x100) = CONST 
    0x267a: v267a(0x1) = EXP v2677(0x100), v2672(0x0)
    0x267c: v267c = DIV v2675, v267a(0x1)
    0x267d: v267d(0xff) = CONST 
    0x267f: v267f = AND v267d(0xff), v267c
    0x2680: v2680 = ISZERO v267f
    0x2681: v2681 = ISZERO v2680
    0x2682: v2682(0x268a) = CONST 
    0x2685: JUMPI v2682(0x268a), v2681

    Begin block 0x2686
    prev=[0x266a], succ=[]
    =================================
    0x2686: v2686(0x0) = CONST 
    0x2689: REVERT v2686(0x0), v2686(0x0)

    Begin block 0x268a
    prev=[0x266a], succ=[0x2695, 0x2699]
    =================================
    0x268d: v268d = LT v266d, v2343arg0
    0x268e: v268e = ISZERO v268d
    0x268f: v268f = ISZERO v268e
    0x2690: v2690 = ISZERO v268f
    0x2691: v2691(0x2699) = CONST 
    0x2694: JUMPI v2691(0x2699), v2690

    Begin block 0x2695
    prev=[0x268a], succ=[]
    =================================
    0x2695: v2695(0x0) = CONST 
    0x2698: REVERT v2695(0x0), v2695(0x0)

    Begin block 0x2699
    prev=[0x268a], succ=[0x2753, 0x2757]
    =================================
    0x269b: v269b(0x2) = CONST 
    0x269d: v269d(0x1) = CONST 
    0x26a0: v26a0 = SLOAD v269b(0x2)
    0x26a2: v26a2(0x100) = CONST 
    0x26a5: v26a5(0x100) = EXP v26a2(0x100), v269d(0x1)
    0x26a7: v26a7 = DIV v26a0, v26a5(0x100)
    0x26a8: v26a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26bd: v26bd = AND v26a8(0xffffffffffffffffffffffffffffffffffffffff), v26a7
    0x26be: v26be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26d3: v26d3 = AND v26be(0xffffffffffffffffffffffffffffffffffffffff), v26bd
    0x26d4: v26d4(0x70a08231) = CONST 
    0x26d9: v26d9 = ADDRESS 
    0x26da: v26da(0x40) = CONST 
    0x26dc: v26dc = MLOAD v26da(0x40)
    0x26de: v26de(0xffffffff) = CONST 
    0x26e3: v26e3(0x70a08231) = AND v26de(0xffffffff), v26d4(0x70a08231)
    0x26e4: v26e4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2702: v2702(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v26e4(0x100000000000000000000000000000000000000000000000000000000), v26e3(0x70a08231)
    0x2704: MSTORE v26dc, v2702(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2705: v2705(0x4) = CONST 
    0x2707: v2707 = ADD v2705(0x4), v26dc
    0x270a: v270a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x271f: v271f = AND v270a(0xffffffffffffffffffffffffffffffffffffffff), v26d9
    0x2720: v2720(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2735: v2735 = AND v2720(0xffffffffffffffffffffffffffffffffffffffff), v271f
    0x2737: MSTORE v2707, v2735
    0x2738: v2738(0x20) = CONST 
    0x273a: v273a = ADD v2738(0x20), v2707
    0x273e: v273e(0x20) = CONST 
    0x2740: v2740(0x40) = CONST 
    0x2742: v2742 = MLOAD v2740(0x40)
    0x2745: v2745 = SUB v273a, v2742
    0x2747: v2747(0x0) = CONST 
    0x274b: v274b = EXTCODESIZE v26d3
    0x274c: v274c = ISZERO v274b
    0x274e: v274e = ISZERO v274c
    0x274f: v274f(0x2757) = CONST 
    0x2752: JUMPI v274f(0x2757), v274e

    Begin block 0x2753
    prev=[0x2699], succ=[]
    =================================
    0x2753: v2753(0x0) = CONST 
    0x2756: REVERT v2753(0x0), v2753(0x0)

    Begin block 0x2757
    prev=[0x2699], succ=[0x2762, 0x276b]
    =================================
    0x2759: v2759 = GAS 
    0x275a: v275a = CALL v2759, v26d3, v2747(0x0), v2742, v2745, v2742, v273e(0x20)
    0x275b: v275b = ISZERO v275a
    0x275d: v275d = ISZERO v275b
    0x275e: v275e(0x276b) = CONST 
    0x2761: JUMPI v275e(0x276b), v275d

    Begin block 0x2762
    prev=[0x2757], succ=[]
    =================================
    0x2762: v2762 = RETURNDATASIZE 
    0x2763: v2763(0x0) = CONST 
    0x2766: RETURNDATACOPY v2763(0x0), v2763(0x0), v2762
    0x2767: v2767 = RETURNDATASIZE 
    0x2768: v2768(0x0) = CONST 
    0x276a: REVERT v2768(0x0), v2767

    Begin block 0x276b
    prev=[0x2757], succ=[0x277d, 0x2781]
    =================================
    0x2770: v2770(0x40) = CONST 
    0x2772: v2772 = MLOAD v2770(0x40)
    0x2773: v2773 = RETURNDATASIZE 
    0x2774: v2774(0x20) = CONST 
    0x2777: v2777 = LT v2773, v2774(0x20)
    0x2778: v2778 = ISZERO v2777
    0x2779: v2779(0x2781) = CONST 
    0x277c: JUMPI v2779(0x2781), v2778

    Begin block 0x277d
    prev=[0x276b], succ=[]
    =================================
    0x277d: v277d(0x0) = CONST 
    0x2780: REVERT v277d(0x0), v277d(0x0)

    Begin block 0x2781
    prev=[0x276b], succ=[0x279b, 0x279f]
    =================================
    0x2783: v2783 = ADD v2772, v2773
    0x2787: v2787 = MLOAD v2772
    0x2789: v2789(0x20) = CONST 
    0x278b: v278b = ADD v2789(0x20), v2772
    0x2793: v2793 = LT v2787, v266d
    0x2794: v2794 = ISZERO v2793
    0x2795: v2795 = ISZERO v2794
    0x2796: v2796 = ISZERO v2795
    0x2797: v2797(0x279f) = CONST 
    0x279a: JUMPI v2797(0x279f), v2796

    Begin block 0x279b
    prev=[0x2781], succ=[]
    =================================
    0x279b: v279b(0x0) = CONST 
    0x279e: REVERT v279b(0x0), v279b(0x0)

    Begin block 0x279f
    prev=[0x2781], succ=[0x27c6, 0x27c7]
    =================================
    0x27a0: v27a0(0xf4240) = CONST 
    0x27a4: v27a4(0x3) = CONST 
    0x27a6: v27a6(0x18) = CONST 
    0x27a9: v27a9 = SLOAD v27a4(0x3)
    0x27ab: v27ab(0x100) = CONST 
    0x27ae: v27ae(0x1000000000000000000000000000000000000000000000000) = EXP v27ab(0x100), v27a6(0x18)
    0x27b0: v27b0 = DIV v27a9, v27ae(0x1000000000000000000000000000000000000000000000000)
    0x27b1: v27b1(0xffffffff) = CONST 
    0x27b6: v27b6 = AND v27b1(0xffffffff), v27b0
    0x27b7: v27b7(0xffffffff) = CONST 
    0x27bc: v27bc = AND v27b7(0xffffffff), v27b6
    0x27bd: v27bd = CALLVALUE 
    0x27be: v27be = MUL v27bd, v27bc
    0x27c0: v27c0(0x0) = ISZERO v27a0(0xf4240)
    0x27c1: v27c1(0x1) = ISZERO v27c0(0x0)
    0x27c2: v27c2(0x27c7) = CONST 
    0x27c5: JUMPI v27c2(0x27c7), v27c1(0x1)

    Begin block 0x27c6
    prev=[0x279f], succ=[]
    =================================
    0x27c6: THROW 

    Begin block 0x27c7
    prev=[0x279f], succ=[0x28ee, 0x28f2]
    =================================
    0x27c8: v27c8 = DIV v27be, v27a0(0xf4240)
    0x27c9: v27c9(0x4) = CONST 
    0x27cb: v27cb(0x0) = CONST 
    0x27cf: v27cf = SLOAD v27c9(0x4)
    0x27d0: v27d0 = ADD v27cf, v27c8
    0x27d6: SSTORE v27c9(0x4), v27d0
    0x27d8: v27d8 = CALLER 
    0x27d9: v27d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27ee: v27ee = AND v27d9(0xffffffffffffffffffffffffffffffffffffffff), v27d8
    0x27ef: v27ef(0x1cbc5ab135991bd2b6a4b034a04aa2aa086dac1371cb9b16b8b5e2ed6b036bed) = CONST 
    0x2810: v2810 = CALLVALUE 
    0x2812: v2812(0x40) = CONST 
    0x2814: v2814 = MLOAD v2812(0x40)
    0x2818: MSTORE v2814, v2810
    0x2819: v2819(0x20) = CONST 
    0x281b: v281b = ADD v2819(0x20), v2814
    0x281e: MSTORE v281b, v266d
    0x281f: v281f(0x20) = CONST 
    0x2821: v2821 = ADD v281f(0x20), v281b
    0x2826: v2826(0x40) = CONST 
    0x2828: v2828 = MLOAD v2826(0x40)
    0x282b: v282b = SUB v2821, v2828
    0x282d: LOG2 v2828, v282b, v27ef(0x1cbc5ab135991bd2b6a4b034a04aa2aa086dac1371cb9b16b8b5e2ed6b036bed), v27ee
    0x282e: v282e(0x2) = CONST 
    0x2830: v2830(0x1) = CONST 
    0x2833: v2833 = SLOAD v282e(0x2)
    0x2835: v2835(0x100) = CONST 
    0x2838: v2838(0x100) = EXP v2835(0x100), v2830(0x1)
    0x283a: v283a = DIV v2833, v2838(0x100)
    0x283b: v283b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2850: v2850 = AND v283b(0xffffffffffffffffffffffffffffffffffffffff), v283a
    0x2851: v2851(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2866: v2866 = AND v2851(0xffffffffffffffffffffffffffffffffffffffff), v2850
    0x2867: v2867(0xa9059cbb) = CONST 
    0x286c: v286c = CALLER 
    0x286e: v286e(0x40) = CONST 
    0x2870: v2870 = MLOAD v286e(0x40)
    0x2872: v2872(0xffffffff) = CONST 
    0x2877: v2877(0xa9059cbb) = AND v2872(0xffffffff), v2867(0xa9059cbb)
    0x2878: v2878(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2896: v2896(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v2878(0x100000000000000000000000000000000000000000000000000000000), v2877(0xa9059cbb)
    0x2898: MSTORE v2870, v2896(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x2899: v2899(0x4) = CONST 
    0x289b: v289b = ADD v2899(0x4), v2870
    0x289e: v289e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28b3: v28b3 = AND v289e(0xffffffffffffffffffffffffffffffffffffffff), v286c
    0x28b4: v28b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28c9: v28c9 = AND v28b4(0xffffffffffffffffffffffffffffffffffffffff), v28b3
    0x28cb: MSTORE v289b, v28c9
    0x28cc: v28cc(0x20) = CONST 
    0x28ce: v28ce = ADD v28cc(0x20), v289b
    0x28d1: MSTORE v28ce, v266d
    0x28d2: v28d2(0x20) = CONST 
    0x28d4: v28d4 = ADD v28d2(0x20), v28ce
    0x28d9: v28d9(0x0) = CONST 
    0x28db: v28db(0x40) = CONST 
    0x28dd: v28dd = MLOAD v28db(0x40)
    0x28e0: v28e0 = SUB v28d4, v28dd
    0x28e2: v28e2(0x0) = CONST 
    0x28e6: v28e6 = EXTCODESIZE v2866
    0x28e7: v28e7 = ISZERO v28e6
    0x28e9: v28e9 = ISZERO v28e7
    0x28ea: v28ea(0x28f2) = CONST 
    0x28ed: JUMPI v28ea(0x28f2), v28e9

    Begin block 0x28ee
    prev=[0x27c7], succ=[]
    =================================
    0x28ee: v28ee(0x0) = CONST 
    0x28f1: REVERT v28ee(0x0), v28ee(0x0)

    Begin block 0x28f2
    prev=[0x27c7], succ=[0x28fd, 0x2906]
    =================================
    0x28f4: v28f4 = GAS 
    0x28f5: v28f5 = CALL v28f4, v2866, v28e2(0x0), v28dd, v28e0, v28dd, v28d9(0x0)
    0x28f6: v28f6 = ISZERO v28f5
    0x28f8: v28f8 = ISZERO v28f6
    0x28f9: v28f9(0x2906) = CONST 
    0x28fc: JUMPI v28f9(0x2906), v28f8

    Begin block 0x28fd
    prev=[0x28f2], succ=[]
    =================================
    0x28fd: v28fd = RETURNDATASIZE 
    0x28fe: v28fe(0x0) = CONST 
    0x2901: RETURNDATACOPY v28fe(0x0), v28fe(0x0), v28fd
    0x2902: v2902 = RETURNDATASIZE 
    0x2903: v2903(0x0) = CONST 
    0x2905: REVERT v2903(0x0), v2902

    Begin block 0x2906
    prev=[0x28f2], succ=[]
    =================================
    0x290d: RETURNPRIVATE v2343arg1

}

function grantAdmin(address)() public {
    Begin block 0x25a
    prev=[], succ=[0x262, 0x266]
    =================================
    0x25b: v25b = CALLVALUE 
    0x25d: v25d = ISZERO v25b
    0x25e: v25e(0x266) = CONST 
    0x261: JUMPI v25e(0x266), v25d

    Begin block 0x262
    prev=[0x25a], succ=[]
    =================================
    0x262: v262(0x0) = CONST 
    0x265: REVERT v262(0x0), v262(0x0)

    Begin block 0x266
    prev=[0x25a], succ=[0x29b]
    =================================
    0x268: v268(0x29b) = CONST 
    0x26b: v26b(0x4) = CONST 
    0x26e: v26e = CALLDATASIZE 
    0x26f: v26f = SUB v26e, v26b(0x4)
    0x271: v271 = ADD v26b(0x4), v26f
    0x275: v275 = CALLDATALOAD v26b(0x4)
    0x276: v276(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28b: v28b = AND v276(0xffffffffffffffffffffffffffffffffffffffff), v275
    0x28d: v28d(0x20) = CONST 
    0x28f: v28f(0x24) = ADD v28d(0x20), v26b(0x4)
    0x297: v297(0xaa9) = CONST 
    0x29a: CALLPRIVATE v297(0xaa9), v28b, v268(0x29b)

    Begin block 0x29b
    prev=[0x266], succ=[]
    =================================
    0x29c: STOP 

}

function withdrawEther(uint256)() public {
    Begin block 0x29d
    prev=[], succ=[0x2a5, 0x2a9]
    =================================
    0x29e: v29e = CALLVALUE 
    0x2a0: v2a0 = ISZERO v29e
    0x2a1: v2a1(0x2a9) = CONST 
    0x2a4: JUMPI v2a1(0x2a9), v2a0

    Begin block 0x2a5
    prev=[0x29d], succ=[]
    =================================
    0x2a5: v2a5(0x0) = CONST 
    0x2a8: REVERT v2a5(0x0), v2a5(0x0)

    Begin block 0x2a9
    prev=[0x29d], succ=[0x2c8]
    =================================
    0x2ab: v2ab(0x2c8) = CONST 
    0x2ae: v2ae(0x4) = CONST 
    0x2b1: v2b1 = CALLDATASIZE 
    0x2b2: v2b2 = SUB v2b1, v2ae(0x4)
    0x2b4: v2b4 = ADD v2ae(0x4), v2b2
    0x2b8: v2b8 = CALLDATALOAD v2ae(0x4)
    0x2ba: v2ba(0x20) = CONST 
    0x2bc: v2bc(0x24) = ADD v2ba(0x20), v2ae(0x4)
    0x2c4: v2c4(0xb10) = CONST 
    0x2c7: CALLPRIVATE v2c4(0xb10), v2b8, v2ab(0x2c8)

    Begin block 0x2c8
    prev=[0x2a9], succ=[]
    =================================
    0x2c9: STOP 

}

function 0x2ba8(v2ba8arg0, v2ba8arg1) private {
    Begin block 0x2ba8
    prev=[], succ=[0x2ca2, 0x2ca6]
    =================================
    0x2ba9: v2ba9(0x0) = CONST 
    0x2bac: v2bac(0x3) = CONST 
    0x2bae: v2bae(0x0) = CONST 
    0x2bb1: v2bb1 = SLOAD v2bac(0x3)
    0x2bb3: v2bb3(0x100) = CONST 
    0x2bb6: v2bb6(0x1) = EXP v2bb3(0x100), v2bae(0x0)
    0x2bb8: v2bb8 = DIV v2bb1, v2bb6(0x1)
    0x2bb9: v2bb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bce: v2bce = AND v2bb9(0xffffffffffffffffffffffffffffffffffffffff), v2bb8
    0x2bcf: v2bcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2be4: v2be4 = AND v2bcf(0xffffffffffffffffffffffffffffffffffffffff), v2bce
    0x2be5: v2be5(0x49f9b0f7) = CONST 
    0x2bea: v2bea(0x2) = CONST 
    0x2bec: v2bec(0x1) = CONST 
    0x2bef: v2bef = SLOAD v2bea(0x2)
    0x2bf1: v2bf1(0x100) = CONST 
    0x2bf4: v2bf4(0x100) = EXP v2bf1(0x100), v2bec(0x1)
    0x2bf6: v2bf6 = DIV v2bef, v2bf4(0x100)
    0x2bf7: v2bf7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c0c: v2c0c = AND v2bf7(0xffffffffffffffffffffffffffffffffffffffff), v2bf6
    0x2c0d: v2c0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c22: v2c22 = AND v2c0d(0xffffffffffffffffffffffffffffffffffffffff), v2c0c
    0x2c23: v2c23(0x70a08231) = CONST 
    0x2c28: v2c28 = ADDRESS 
    0x2c29: v2c29(0x40) = CONST 
    0x2c2b: v2c2b = MLOAD v2c29(0x40)
    0x2c2d: v2c2d(0xffffffff) = CONST 
    0x2c32: v2c32(0x70a08231) = AND v2c2d(0xffffffff), v2c23(0x70a08231)
    0x2c33: v2c33(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2c51: v2c51(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v2c33(0x100000000000000000000000000000000000000000000000000000000), v2c32(0x70a08231)
    0x2c53: MSTORE v2c2b, v2c51(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2c54: v2c54(0x4) = CONST 
    0x2c56: v2c56 = ADD v2c54(0x4), v2c2b
    0x2c59: v2c59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c6e: v2c6e = AND v2c59(0xffffffffffffffffffffffffffffffffffffffff), v2c28
    0x2c6f: v2c6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c84: v2c84 = AND v2c6f(0xffffffffffffffffffffffffffffffffffffffff), v2c6e
    0x2c86: MSTORE v2c56, v2c84
    0x2c87: v2c87(0x20) = CONST 
    0x2c89: v2c89 = ADD v2c87(0x20), v2c56
    0x2c8d: v2c8d(0x20) = CONST 
    0x2c8f: v2c8f(0x40) = CONST 
    0x2c91: v2c91 = MLOAD v2c8f(0x40)
    0x2c94: v2c94 = SUB v2c89, v2c91
    0x2c96: v2c96(0x0) = CONST 
    0x2c9a: v2c9a = EXTCODESIZE v2c22
    0x2c9b: v2c9b = ISZERO v2c9a
    0x2c9d: v2c9d = ISZERO v2c9b
    0x2c9e: v2c9e(0x2ca6) = CONST 
    0x2ca1: JUMPI v2c9e(0x2ca6), v2c9d

    Begin block 0x2ca2
    prev=[0x2ba8], succ=[]
    =================================
    0x2ca2: v2ca2(0x0) = CONST 
    0x2ca5: REVERT v2ca2(0x0), v2ca2(0x0)

    Begin block 0x2ca6
    prev=[0x2ba8], succ=[0x2cb1, 0x2cba]
    =================================
    0x2ca8: v2ca8 = GAS 
    0x2ca9: v2ca9 = CALL v2ca8, v2c22, v2c96(0x0), v2c91, v2c94, v2c91, v2c8d(0x20)
    0x2caa: v2caa = ISZERO v2ca9
    0x2cac: v2cac = ISZERO v2caa
    0x2cad: v2cad(0x2cba) = CONST 
    0x2cb0: JUMPI v2cad(0x2cba), v2cac

    Begin block 0x2cb1
    prev=[0x2ca6], succ=[]
    =================================
    0x2cb1: v2cb1 = RETURNDATASIZE 
    0x2cb2: v2cb2(0x0) = CONST 
    0x2cb5: RETURNDATACOPY v2cb2(0x0), v2cb2(0x0), v2cb1
    0x2cb6: v2cb6 = RETURNDATASIZE 
    0x2cb7: v2cb7(0x0) = CONST 
    0x2cb9: REVERT v2cb7(0x0), v2cb6

    Begin block 0x2cba
    prev=[0x2ca6], succ=[0x2ccc, 0x2cd0]
    =================================
    0x2cbf: v2cbf(0x40) = CONST 
    0x2cc1: v2cc1 = MLOAD v2cbf(0x40)
    0x2cc2: v2cc2 = RETURNDATASIZE 
    0x2cc3: v2cc3(0x20) = CONST 
    0x2cc6: v2cc6 = LT v2cc2, v2cc3(0x20)
    0x2cc7: v2cc7 = ISZERO v2cc6
    0x2cc8: v2cc8(0x2cd0) = CONST 
    0x2ccb: JUMPI v2cc8(0x2cd0), v2cc7

    Begin block 0x2ccc
    prev=[0x2cba], succ=[]
    =================================
    0x2ccc: v2ccc(0x0) = CONST 
    0x2ccf: REVERT v2ccc(0x0), v2ccc(0x0)

    Begin block 0x2cd0
    prev=[0x2cba], succ=[0x2d7c, 0x2d80]
    =================================
    0x2cd2: v2cd2 = ADD v2cc1, v2cc2
    0x2cd6: v2cd6 = MLOAD v2cc1
    0x2cd8: v2cd8(0x20) = CONST 
    0x2cda: v2cda = ADD v2cd8(0x20), v2cc1
    0x2ce2: v2ce2(0x3) = CONST 
    0x2ce4: v2ce4(0x1c) = CONST 
    0x2ce7: v2ce7 = SLOAD v2ce2(0x3)
    0x2ce9: v2ce9(0x100) = CONST 
    0x2cec: v2cec(0x100000000000000000000000000000000000000000000000000000000) = EXP v2ce9(0x100), v2ce4(0x1c)
    0x2cee: v2cee = DIV v2ce7, v2cec(0x100000000000000000000000000000000000000000000000000000000)
    0x2cef: v2cef(0xffffffff) = CONST 
    0x2cf4: v2cf4 = AND v2cef(0xffffffff), v2cee
    0x2cf5: v2cf5(0xffffffff) = CONST 
    0x2cfa: v2cfa = AND v2cf5(0xffffffff), v2cf4
    0x2cfb: v2cfb(0x2) = CONST 
    0x2cfd: v2cfd(0x1) = CONST 
    0x2d00: v2d00 = SLOAD v2cfb(0x2)
    0x2d02: v2d02(0x100) = CONST 
    0x2d05: v2d05(0x100) = EXP v2d02(0x100), v2cfd(0x1)
    0x2d07: v2d07 = DIV v2d00, v2d05(0x100)
    0x2d08: v2d08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d1d: v2d1d = AND v2d08(0xffffffffffffffffffffffffffffffffffffffff), v2d07
    0x2d1e: v2d1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d33: v2d33 = AND v2d1e(0xffffffffffffffffffffffffffffffffffffffff), v2d1d
    0x2d34: v2d34(0x18160ddd) = CONST 
    0x2d39: v2d39(0x40) = CONST 
    0x2d3b: v2d3b = MLOAD v2d39(0x40)
    0x2d3d: v2d3d(0xffffffff) = CONST 
    0x2d42: v2d42(0x18160ddd) = AND v2d3d(0xffffffff), v2d34(0x18160ddd)
    0x2d43: v2d43(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d61: v2d61(0x18160ddd00000000000000000000000000000000000000000000000000000000) = MUL v2d43(0x100000000000000000000000000000000000000000000000000000000), v2d42(0x18160ddd)
    0x2d63: MSTORE v2d3b, v2d61(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x2d64: v2d64(0x4) = CONST 
    0x2d66: v2d66 = ADD v2d64(0x4), v2d3b
    0x2d67: v2d67(0x20) = CONST 
    0x2d69: v2d69(0x40) = CONST 
    0x2d6b: v2d6b = MLOAD v2d69(0x40)
    0x2d6e: v2d6e = SUB v2d66, v2d6b
    0x2d70: v2d70(0x0) = CONST 
    0x2d74: v2d74 = EXTCODESIZE v2d33
    0x2d75: v2d75 = ISZERO v2d74
    0x2d77: v2d77 = ISZERO v2d75
    0x2d78: v2d78(0x2d80) = CONST 
    0x2d7b: JUMPI v2d78(0x2d80), v2d77

    Begin block 0x2d7c
    prev=[0x2cd0], succ=[]
    =================================
    0x2d7c: v2d7c(0x0) = CONST 
    0x2d7f: REVERT v2d7c(0x0), v2d7c(0x0)

    Begin block 0x2d80
    prev=[0x2cd0], succ=[0x2d8b, 0x2d94]
    =================================
    0x2d82: v2d82 = GAS 
    0x2d83: v2d83 = CALL v2d82, v2d33, v2d70(0x0), v2d6b, v2d6e, v2d6b, v2d67(0x20)
    0x2d84: v2d84 = ISZERO v2d83
    0x2d86: v2d86 = ISZERO v2d84
    0x2d87: v2d87(0x2d94) = CONST 
    0x2d8a: JUMPI v2d87(0x2d94), v2d86

    Begin block 0x2d8b
    prev=[0x2d80], succ=[]
    =================================
    0x2d8b: v2d8b = RETURNDATASIZE 
    0x2d8c: v2d8c(0x0) = CONST 
    0x2d8f: RETURNDATACOPY v2d8c(0x0), v2d8c(0x0), v2d8b
    0x2d90: v2d90 = RETURNDATASIZE 
    0x2d91: v2d91(0x0) = CONST 
    0x2d93: REVERT v2d91(0x0), v2d90

    Begin block 0x2d94
    prev=[0x2d80], succ=[0x2da6, 0x2daa]
    =================================
    0x2d99: v2d99(0x40) = CONST 
    0x2d9b: v2d9b = MLOAD v2d99(0x40)
    0x2d9c: v2d9c = RETURNDATASIZE 
    0x2d9d: v2d9d(0x20) = CONST 
    0x2da0: v2da0 = LT v2d9c, v2d9d(0x20)
    0x2da1: v2da1 = ISZERO v2da0
    0x2da2: v2da2(0x2daa) = CONST 
    0x2da5: JUMPI v2da2(0x2daa), v2da1

    Begin block 0x2da6
    prev=[0x2d94], succ=[]
    =================================
    0x2da6: v2da6(0x0) = CONST 
    0x2da9: REVERT v2da6(0x0), v2da6(0x0)

    Begin block 0x2daa
    prev=[0x2d94], succ=[0x2dc3, 0x2dc4]
    =================================
    0x2dac: v2dac = ADD v2d9b, v2d9c
    0x2db0: v2db0 = MLOAD v2d9b
    0x2db2: v2db2(0x20) = CONST 
    0x2db4: v2db4 = ADD v2db2(0x20), v2d9b
    0x2dbd: v2dbd = ISZERO v2cfa
    0x2dbe: v2dbe = ISZERO v2dbd
    0x2dbf: v2dbf(0x2dc4) = CONST 
    0x2dc2: JUMPI v2dbf(0x2dc4), v2dbe

    Begin block 0x2dc3
    prev=[0x2daa], succ=[]
    =================================
    0x2dc3: THROW 

    Begin block 0x2dc4
    prev=[0x2daa], succ=[0x2e65, 0x2e69]
    =================================
    0x2dc5: v2dc5 = DIV v2db0, v2cfa
    0x2dc6: v2dc6 = SUB v2dc5, v2cd6
    0x2dc7: v2dc7(0x5) = CONST 
    0x2dc9: v2dc9 = SLOAD v2dc7(0x5)
    0x2dca: v2dca = ADDRESS 
    0x2dcb: v2dcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2de0: v2de0 = AND v2dcb(0xffffffffffffffffffffffffffffffffffffffff), v2dca
    0x2de1: v2de1 = BALANCE v2de0
    0x2de2: v2de2 = ADD v2de1, v2dc9
    0x2de3: v2de3(0x3) = CONST 
    0x2de5: v2de5(0x14) = CONST 
    0x2de8: v2de8 = SLOAD v2de3(0x3)
    0x2dea: v2dea(0x100) = CONST 
    0x2ded: v2ded(0x10000000000000000000000000000000000000000) = EXP v2dea(0x100), v2de5(0x14)
    0x2def: v2def = DIV v2de8, v2ded(0x10000000000000000000000000000000000000000)
    0x2df0: v2df0(0xffffffff) = CONST 
    0x2df5: v2df5 = AND v2df0(0xffffffff), v2def
    0x2df7: v2df7(0x40) = CONST 
    0x2df9: v2df9 = MLOAD v2df7(0x40)
    0x2dfb: v2dfb(0xffffffff) = CONST 
    0x2e00: v2e00 = AND v2dfb(0xffffffff), v2be5(0x49f9b0f7)
    0x2e01: v2e01(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e1f: v2e1f = MUL v2e01(0x100000000000000000000000000000000000000000000000000000000), v2e00
    0x2e21: MSTORE v2df9, v2e1f
    0x2e22: v2e22(0x4) = CONST 
    0x2e24: v2e24 = ADD v2e22(0x4), v2df9
    0x2e28: MSTORE v2e24, v2dc6
    0x2e29: v2e29(0x20) = CONST 
    0x2e2b: v2e2b = ADD v2e29(0x20), v2e24
    0x2e2e: MSTORE v2e2b, v2de2
    0x2e2f: v2e2f(0x20) = CONST 
    0x2e31: v2e31 = ADD v2e2f(0x20), v2e2b
    0x2e33: v2e33(0xffffffff) = CONST 
    0x2e38: v2e38 = AND v2e33(0xffffffff), v2df5
    0x2e39: v2e39(0xffffffff) = CONST 
    0x2e3e: v2e3e = AND v2e39(0xffffffff), v2e38
    0x2e40: MSTORE v2e31, v2e3e
    0x2e41: v2e41(0x20) = CONST 
    0x2e43: v2e43 = ADD v2e41(0x20), v2e31
    0x2e46: MSTORE v2e43, v2ba8arg0
    0x2e47: v2e47(0x20) = CONST 
    0x2e49: v2e49 = ADD v2e47(0x20), v2e43
    0x2e50: v2e50(0x20) = CONST 
    0x2e52: v2e52(0x40) = CONST 
    0x2e54: v2e54 = MLOAD v2e52(0x40)
    0x2e57: v2e57 = SUB v2e49, v2e54
    0x2e59: v2e59(0x0) = CONST 
    0x2e5d: v2e5d = EXTCODESIZE v2be4
    0x2e5e: v2e5e = ISZERO v2e5d
    0x2e60: v2e60 = ISZERO v2e5e
    0x2e61: v2e61(0x2e69) = CONST 
    0x2e64: JUMPI v2e61(0x2e69), v2e60

    Begin block 0x2e65
    prev=[0x2dc4], succ=[]
    =================================
    0x2e65: v2e65(0x0) = CONST 
    0x2e68: REVERT v2e65(0x0), v2e65(0x0)

    Begin block 0x2e69
    prev=[0x2dc4], succ=[0x2e74, 0x2e7d]
    =================================
    0x2e6b: v2e6b = GAS 
    0x2e6c: v2e6c = CALL v2e6b, v2be4, v2e59(0x0), v2e54, v2e57, v2e54, v2e50(0x20)
    0x2e6d: v2e6d = ISZERO v2e6c
    0x2e6f: v2e6f = ISZERO v2e6d
    0x2e70: v2e70(0x2e7d) = CONST 
    0x2e73: JUMPI v2e70(0x2e7d), v2e6f

    Begin block 0x2e74
    prev=[0x2e69], succ=[]
    =================================
    0x2e74: v2e74 = RETURNDATASIZE 
    0x2e75: v2e75(0x0) = CONST 
    0x2e78: RETURNDATACOPY v2e75(0x0), v2e75(0x0), v2e74
    0x2e79: v2e79 = RETURNDATASIZE 
    0x2e7a: v2e7a(0x0) = CONST 
    0x2e7c: REVERT v2e7a(0x0), v2e79

    Begin block 0x2e7d
    prev=[0x2e69], succ=[0x2e8f, 0x2e93]
    =================================
    0x2e82: v2e82(0x40) = CONST 
    0x2e84: v2e84 = MLOAD v2e82(0x40)
    0x2e85: v2e85 = RETURNDATASIZE 
    0x2e86: v2e86(0x20) = CONST 
    0x2e89: v2e89 = LT v2e85, v2e86(0x20)
    0x2e8a: v2e8a = ISZERO v2e89
    0x2e8b: v2e8b(0x2e93) = CONST 
    0x2e8e: JUMPI v2e8b(0x2e93), v2e8a

    Begin block 0x2e8f
    prev=[0x2e7d], succ=[]
    =================================
    0x2e8f: v2e8f(0x0) = CONST 
    0x2e92: REVERT v2e8f(0x0), v2e8f(0x0)

    Begin block 0x2e93
    prev=[0x2e7d], succ=[0x2ecd, 0x2ece]
    =================================
    0x2e95: v2e95 = ADD v2e84, v2e85
    0x2e99: v2e99 = MLOAD v2e84
    0x2e9b: v2e9b(0x20) = CONST 
    0x2e9d: v2e9d = ADD v2e9b(0x20), v2e84
    0x2ea7: v2ea7(0xf4240) = CONST 
    0x2eab: v2eab(0x3) = CONST 
    0x2ead: v2ead(0x18) = CONST 
    0x2eb0: v2eb0 = SLOAD v2eab(0x3)
    0x2eb2: v2eb2(0x100) = CONST 
    0x2eb5: v2eb5(0x1000000000000000000000000000000000000000000000000) = EXP v2eb2(0x100), v2ead(0x18)
    0x2eb7: v2eb7 = DIV v2eb0, v2eb5(0x1000000000000000000000000000000000000000000000000)
    0x2eb8: v2eb8(0xffffffff) = CONST 
    0x2ebd: v2ebd = AND v2eb8(0xffffffff), v2eb7
    0x2ebe: v2ebe(0xffffffff) = CONST 
    0x2ec3: v2ec3 = AND v2ebe(0xffffffff), v2ebd
    0x2ec5: v2ec5 = MUL v2e99, v2ec3
    0x2ec7: v2ec7(0x0) = ISZERO v2ea7(0xf4240)
    0x2ec8: v2ec8(0x1) = ISZERO v2ec7(0x0)
    0x2ec9: v2ec9(0x2ece) = CONST 
    0x2ecc: JUMPI v2ec9(0x2ece), v2ec8(0x1)

    Begin block 0x2ecd
    prev=[0x2e93], succ=[]
    =================================
    0x2ecd: THROW 

    Begin block 0x2ece
    prev=[0x2e93], succ=[0x2ef3, 0x2f11]
    =================================
    0x2ecf: v2ecf = DIV v2ec5, v2ea7(0xf4240)
    0x2ed1: v2ed1 = SUB v2e99, v2ecf
    0x2ed4: v2ed4 = ADDRESS 
    0x2ed5: v2ed5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eea: v2eea = AND v2ed5(0xffffffffffffffffffffffffffffffffffffffff), v2ed4
    0x2eeb: v2eeb = BALANCE v2eea
    0x2eed: v2eed = GT v2ed1, v2eeb
    0x2eee: v2eee = ISZERO v2eed
    0x2eef: v2eef(0x2f11) = CONST 
    0x2ef2: JUMPI v2eef(0x2f11), v2eee

    Begin block 0x2ef3
    prev=[0x2ece], succ=[0x18a1d]
    =================================
    0x2ef3: v2ef3 = ADDRESS 
    0x2ef4: v2ef4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f09: v2f09 = AND v2ef4(0xffffffffffffffffffffffffffffffffffffffff), v2ef3
    0x2f0a: v2f0a = BALANCE v2f09
    0x2f0d: v2f0d(0x18a1d) = CONST 
    0x2f10: JUMP v2f0d(0x18a1d)

    Begin block 0x18a1d
    prev=[0x2ef3], succ=[]
    =================================
    0x18a22: RETURNPRIVATE v2ba8arg1, v2f0a

    Begin block 0x2f11
    prev=[0x2ece], succ=[0x18a67]
    =================================
    0xc4cc: vc4cc(0x18a67) = CONST 
    0xc4ec: JUMP vc4cc(0x18a67)

    Begin block 0x18a67
    prev=[0x2f11], succ=[]
    =================================
    0x18a6c: RETURNPRIVATE v2ba8arg1, v2ed1

}

function admins(address)() public {
    Begin block 0x2ca
    prev=[], succ=[0x2d2, 0x2d6]
    =================================
    0x2cb: v2cb = CALLVALUE 
    0x2cd: v2cd = ISZERO v2cb
    0x2ce: v2ce(0x2d6) = CONST 
    0x2d1: JUMPI v2ce(0x2d6), v2cd

    Begin block 0x2d2
    prev=[0x2ca], succ=[]
    =================================
    0x2d2: v2d2(0x0) = CONST 
    0x2d5: REVERT v2d2(0x0), v2d2(0x0)

    Begin block 0x2d6
    prev=[0x2ca], succ=[0xbb5]
    =================================
    0x2d8: v2d8(0x30b) = CONST 
    0x2db: v2db(0x4) = CONST 
    0x2de: v2de = CALLDATASIZE 
    0x2df: v2df = SUB v2de, v2db(0x4)
    0x2e1: v2e1 = ADD v2db(0x4), v2df
    0x2e5: v2e5 = CALLDATALOAD v2db(0x4)
    0x2e6: v2e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fb: v2fb = AND v2e6(0xffffffffffffffffffffffffffffffffffffffff), v2e5
    0x2fd: v2fd(0x20) = CONST 
    0x2ff: v2ff(0x24) = ADD v2fd(0x20), v2db(0x4)
    0x307: v307(0xbb5) = CONST 
    0x30a: JUMP v307(0xbb5)

    Begin block 0xbb5
    prev=[0x2d6], succ=[0x30b]
    =================================
    0xbb6: vbb6(0x1) = CONST 
    0xbb8: vbb8(0x20) = CONST 
    0xbba: MSTORE vbb8(0x20), vbb6(0x1)
    0xbbc: vbbc(0x0) = CONST 
    0xbbe: MSTORE vbbc(0x0), v2fb
    0xbbf: vbbf(0x40) = CONST 
    0xbc1: vbc1(0x0) = CONST 
    0xbc3: vbc3 = SHA3 vbc1(0x0), vbbf(0x40)
    0xbc4: vbc4(0x0) = CONST 
    0xbc8: vbc8 = SLOAD vbc3
    0xbca: vbca(0x100) = CONST 
    0xbcd: vbcd(0x1) = EXP vbca(0x100), vbc4(0x0)
    0xbcf: vbcf = DIV vbc8, vbcd(0x1)
    0xbd0: vbd0(0xff) = CONST 
    0xbd2: vbd2 = AND vbd0(0xff), vbcf
    0xbd4: JUMP v2d8(0x30b)

    Begin block 0x30b
    prev=[0xbb5], succ=[]
    =================================
    0x30c: v30c(0x40) = CONST 
    0x30e: v30e = MLOAD v30c(0x40)
    0x311: v311 = ISZERO vbd2
    0x312: v312 = ISZERO v311
    0x313: v313 = ISZERO v312
    0x314: v314 = ISZERO v313
    0x316: MSTORE v30e, v314
    0x317: v317(0x20) = CONST 
    0x319: v319 = ADD v317(0x20), v30e
    0x31d: v31d(0x40) = CONST 
    0x31f: v31f = MLOAD v31d(0x40)
    0x322: v322 = SUB v319, v31f
    0x324: RETURN v31f, v322

}

function tokenContract()() public {
    Begin block 0x325
    prev=[], succ=[0x32d, 0x331]
    =================================
    0x326: v326 = CALLVALUE 
    0x328: v328 = ISZERO v326
    0x329: v329(0x331) = CONST 
    0x32c: JUMPI v329(0x331), v328

    Begin block 0x32d
    prev=[0x325], succ=[]
    =================================
    0x32d: v32d(0x0) = CONST 
    0x330: REVERT v32d(0x0), v32d(0x0)

    Begin block 0x331
    prev=[0x325], succ=[0xbd5]
    =================================
    0x333: v333(0x33a) = CONST 
    0x336: v336(0xbd5) = CONST 
    0x339: JUMP v336(0xbd5)

    Begin block 0xbd5
    prev=[0x331], succ=[0x33a]
    =================================
    0xbd6: vbd6(0x2) = CONST 
    0xbd8: vbd8(0x1) = CONST 
    0xbdb: vbdb = SLOAD vbd6(0x2)
    0xbdd: vbdd(0x100) = CONST 
    0xbe0: vbe0(0x100) = EXP vbdd(0x100), vbd8(0x1)
    0xbe2: vbe2 = DIV vbdb, vbe0(0x100)
    0xbe3: vbe3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf8: vbf8 = AND vbe3(0xffffffffffffffffffffffffffffffffffffffff), vbe2
    0xbfa: JUMP v333(0x33a)

    Begin block 0x33a
    prev=[0xbd5], succ=[]
    =================================
    0x33b: v33b(0x40) = CONST 
    0x33d: v33d = MLOAD v33b(0x40)
    0x340: v340(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x355: v355 = AND v340(0xffffffffffffffffffffffffffffffffffffffff), vbf8
    0x356: v356(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36b: v36b = AND v356(0xffffffffffffffffffffffffffffffffffffffff), v355
    0x36d: MSTORE v33d, v36b
    0x36e: v36e(0x20) = CONST 
    0x370: v370 = ADD v36e(0x20), v33d
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = SUB v370, v376
    0x37b: RETURN v376, v379

}

function formulaContract()() public {
    Begin block 0x37c
    prev=[], succ=[0x384, 0x388]
    =================================
    0x37d: v37d = CALLVALUE 
    0x37f: v37f = ISZERO v37d
    0x380: v380(0x388) = CONST 
    0x383: JUMPI v380(0x388), v37f

    Begin block 0x384
    prev=[0x37c], succ=[]
    =================================
    0x384: v384(0x0) = CONST 
    0x387: REVERT v384(0x0), v384(0x0)

    Begin block 0x388
    prev=[0x37c], succ=[0xbfb]
    =================================
    0x38a: v38a(0x391) = CONST 
    0x38d: v38d(0xbfb) = CONST 
    0x390: JUMP v38d(0xbfb)

    Begin block 0xbfb
    prev=[0x388], succ=[0x391]
    =================================
    0xbfc: vbfc(0x3) = CONST 
    0xbfe: vbfe(0x0) = CONST 
    0xc01: vc01 = SLOAD vbfc(0x3)
    0xc03: vc03(0x100) = CONST 
    0xc06: vc06(0x1) = EXP vc03(0x100), vbfe(0x0)
    0xc08: vc08 = DIV vc01, vc06(0x1)
    0xc09: vc09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1e: vc1e = AND vc09(0xffffffffffffffffffffffffffffffffffffffff), vc08
    0xc20: JUMP v38a(0x391)

    Begin block 0x391
    prev=[0xbfb], succ=[]
    =================================
    0x392: v392(0x40) = CONST 
    0x394: v394 = MLOAD v392(0x40)
    0x397: v397(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ac: v3ac = AND v397(0xffffffffffffffffffffffffffffffffffffffff), vc1e
    0x3ad: v3ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c2: v3c2 = AND v3ad(0xffffffffffffffffffffffffffffffffffffffff), v3ac
    0x3c4: MSTORE v394, v3c2
    0x3c5: v3c5(0x20) = CONST 
    0x3c7: v3c7 = ADD v3c5(0x20), v394
    0x3cb: v3cb(0x40) = CONST 
    0x3cd: v3cd = MLOAD v3cb(0x40)
    0x3d0: v3d0 = SUB v3c7, v3cd
    0x3d2: RETURN v3cd, v3d0

}

function sellOneStep(uint256,uint256,address)() public {
    Begin block 0x3d3
    prev=[], succ=[0x3db, 0x3df]
    =================================
    0x3d4: v3d4 = CALLVALUE 
    0x3d6: v3d6 = ISZERO v3d4
    0x3d7: v3d7(0x3df) = CONST 
    0x3da: JUMPI v3d7(0x3df), v3d6

    Begin block 0x3db
    prev=[0x3d3], succ=[]
    =================================
    0x3db: v3db(0x0) = CONST 
    0x3de: REVERT v3db(0x0), v3db(0x0)

    Begin block 0x3df
    prev=[0x3d3], succ=[0x428]
    =================================
    0x3e1: v3e1(0x428) = CONST 
    0x3e4: v3e4(0x4) = CONST 
    0x3e7: v3e7 = CALLDATASIZE 
    0x3e8: v3e8 = SUB v3e7, v3e4(0x4)
    0x3ea: v3ea = ADD v3e4(0x4), v3e8
    0x3ee: v3ee = CALLDATALOAD v3e4(0x4)
    0x3f0: v3f0(0x20) = CONST 
    0x3f2: v3f2(0x24) = ADD v3f0(0x20), v3e4(0x4)
    0x3f8: v3f8 = CALLDATALOAD v3f2(0x24)
    0x3fa: v3fa(0x20) = CONST 
    0x3fc: v3fc(0x44) = ADD v3fa(0x20), v3f2(0x24)
    0x402: v402 = CALLDATALOAD v3fc(0x44)
    0x403: v403(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x418: v418 = AND v403(0xffffffffffffffffffffffffffffffffffffffff), v402
    0x41a: v41a(0x20) = CONST 
    0x41c: v41c(0x64) = ADD v41a(0x20), v3fc(0x44)
    0x424: v424(0xc21) = CONST 
    0x427: CALLPRIVATE v424(0xc21), v418, v3f8, v3ee, v3e1(0x428)

    Begin block 0x428
    prev=[0x3df], succ=[]
    =================================
    0x429: STOP 

}

function setFee(uint256)() public {
    Begin block 0x42a
    prev=[], succ=[0x432, 0x436]
    =================================
    0x42b: v42b = CALLVALUE 
    0x42d: v42d = ISZERO v42b
    0x42e: v42e(0x436) = CONST 
    0x431: JUMPI v42e(0x436), v42d

    Begin block 0x432
    prev=[0x42a], succ=[]
    =================================
    0x432: v432(0x0) = CONST 
    0x435: REVERT v432(0x0), v432(0x0)

    Begin block 0x436
    prev=[0x42a], succ=[0x11b5]
    =================================
    0x438: v438(0x455) = CONST 
    0x43b: v43b(0x4) = CONST 
    0x43e: v43e = CALLDATASIZE 
    0x43f: v43f = SUB v43e, v43b(0x4)
    0x441: v441 = ADD v43b(0x4), v43f
    0x445: v445 = CALLDATALOAD v43b(0x4)
    0x447: v447(0x20) = CONST 
    0x449: v449(0x24) = ADD v447(0x20), v43b(0x4)
    0x451: v451(0x11b5) = CONST 
    0x454: JUMP v451(0x11b5)

    Begin block 0x11b5
    prev=[0x436], succ=[0x1208, 0x1259]
    =================================
    0x11b6: v11b6(0x1) = CONST 
    0x11b8: v11b8(0x0) = CONST 
    0x11ba: v11ba = CALLER 
    0x11bb: v11bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d0: v11d0 = AND v11bb(0xffffffffffffffffffffffffffffffffffffffff), v11ba
    0x11d1: v11d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e6: v11e6 = AND v11d1(0xffffffffffffffffffffffffffffffffffffffff), v11d0
    0x11e8: MSTORE v11b8(0x0), v11e6
    0x11e9: v11e9(0x20) = CONST 
    0x11eb: v11eb(0x20) = ADD v11e9(0x20), v11b8(0x0)
    0x11ee: MSTORE v11eb(0x20), v11b6(0x1)
    0x11ef: v11ef(0x20) = CONST 
    0x11f1: v11f1(0x40) = ADD v11ef(0x20), v11eb(0x20)
    0x11f2: v11f2(0x0) = CONST 
    0x11f4: v11f4 = SHA3 v11f2(0x0), v11f1(0x40)
    0x11f5: v11f5(0x0) = CONST 
    0x11f8: v11f8 = SLOAD v11f4
    0x11fa: v11fa(0x100) = CONST 
    0x11fd: v11fd(0x1) = EXP v11fa(0x100), v11f5(0x0)
    0x11ff: v11ff = DIV v11f8, v11fd(0x1)
    0x1200: v1200(0xff) = CONST 
    0x1202: v1202 = AND v1200(0xff), v11ff
    0x1204: v1204(0x1259) = CONST 
    0x1207: JUMPI v1204(0x1259), v1202

    Begin block 0x1208
    prev=[0x11b5], succ=[0x1259]
    =================================
    0x1209: v1209 = CALLER 
    0x120a: v120a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121f: v121f = AND v120a(0xffffffffffffffffffffffffffffffffffffffff), v1209
    0x1220: v1220(0x0) = CONST 
    0x1224: v1224 = SLOAD v1220(0x0)
    0x1226: v1226(0x100) = CONST 
    0x1229: v1229(0x1) = EXP v1226(0x100), v1220(0x0)
    0x122b: v122b = DIV v1224, v1229(0x1)
    0x122c: v122c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1241: v1241 = AND v122c(0xffffffffffffffffffffffffffffffffffffffff), v122b
    0x1242: v1242(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1257: v1257 = AND v1242(0xffffffffffffffffffffffffffffffffffffffff), v1241
    0x1258: v1258 = EQ v1257, v121f
    0x6acc: v6acc(0x1259) = CONST 
    0x6aec: JUMP v6acc(0x1259)

    Begin block 0x1259
    prev=[0x11b5, 0x1208], succ=[0x1260, 0x1264]
    =================================
    0x1259_0x0: v1259_0 = PHI v1202, v1258
    0x125a: v125a = ISZERO v1259_0
    0x125b: v125b = ISZERO v125a
    0x125c: v125c(0x1264) = CONST 
    0x125f: JUMPI v125c(0x1264), v125b

    Begin block 0x1260
    prev=[0x1259], succ=[]
    =================================
    0x1260: v1260(0x0) = CONST 
    0x1263: REVERT v1260(0x0), v1260(0x0)

    Begin block 0x1264
    prev=[0x1259], succ=[0x1270, 0x1278]
    =================================
    0x1265: v1265(0x0) = CONST 
    0x1268: v1268 = LT v445, v1265(0x0)
    0x1269: v1269 = ISZERO v1268
    0x126b: v126b = ISZERO v1269
    0x126c: v126c(0x1278) = CONST 
    0x126f: JUMPI v126c(0x1278), v126b

    Begin block 0x1270
    prev=[0x1264], succ=[0x1278]
    =================================
    0x1271: v1271(0xf4240) = CONST 
    0x1276: v1276 = GT v445, v1271(0xf4240)
    0x1277: v1277 = ISZERO v1276
    0x74cc: v74cc(0x1278) = CONST 
    0x74ec: JUMP v74cc(0x1278)

    Begin block 0x1278
    prev=[0x1264, 0x1270], succ=[0x127f, 0x1283]
    =================================
    0x1278_0x0: v1278_0 = PHI v1269, v1277
    0x1279: v1279 = ISZERO v1278_0
    0x127a: v127a = ISZERO v1279
    0x127b: v127b(0x1283) = CONST 
    0x127e: JUMPI v127b(0x1283), v127a

    Begin block 0x127f
    prev=[0x1278], succ=[]
    =================================
    0x127f: v127f(0x0) = CONST 
    0x1282: REVERT v127f(0x0), v127f(0x0)

    Begin block 0x1283
    prev=[0x1278], succ=[0x455]
    =================================
    0x1285: v1285(0x3) = CONST 
    0x1287: v1287(0x18) = CONST 
    0x1289: v1289(0x100) = CONST 
    0x128c: v128c(0x1000000000000000000000000000000000000000000000000) = EXP v1289(0x100), v1287(0x18)
    0x128e: v128e = SLOAD v1285(0x3)
    0x1290: v1290(0xffffffff) = CONST 
    0x1295: v1295(0xffffffff000000000000000000000000000000000000000000000000) = MUL v1290(0xffffffff), v128c(0x1000000000000000000000000000000000000000000000000)
    0x1296: v1296(0xffffffff00000000ffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1295(0xffffffff000000000000000000000000000000000000000000000000)
    0x1297: v1297 = AND v1296(0xffffffff00000000ffffffffffffffffffffffffffffffffffffffffffffffff), v128e
    0x129a: v129a(0xffffffff) = CONST 
    0x129f: v129f = AND v129a(0xffffffff), v445
    0x12a0: v12a0 = MUL v129f, v128c(0x1000000000000000000000000000000000000000000000000)
    0x12a1: v12a1 = OR v12a0, v1297
    0x12a3: SSTORE v1285(0x3), v12a1
    0x12a6: JUMP v438(0x455)

    Begin block 0x455
    prev=[0x1283], succ=[]
    =================================
    0x456: STOP 

}

function getReserveBalances()() public {
    Begin block 0x457
    prev=[], succ=[0x45f, 0x463]
    =================================
    0x458: v458 = CALLVALUE 
    0x45a: v45a = ISZERO v458
    0x45b: v45b(0x463) = CONST 
    0x45e: JUMPI v45b(0x463), v45a

    Begin block 0x45f
    prev=[0x457], succ=[]
    =================================
    0x45f: v45f(0x0) = CONST 
    0x462: REVERT v45f(0x0), v45f(0x0)

    Begin block 0x463
    prev=[0x457], succ=[0x12a7]
    =================================
    0x465: v465(0x46c) = CONST 
    0x468: v468(0x12a7) = CONST 
    0x46b: JUMP v468(0x12a7)

    Begin block 0x12a7
    prev=[0x463], succ=[0x1363, 0x1367]
    =================================
    0x12a8: v12a8(0x0) = CONST 
    0x12ab: v12ab(0x2) = CONST 
    0x12ad: v12ad(0x1) = CONST 
    0x12b0: v12b0 = SLOAD v12ab(0x2)
    0x12b2: v12b2(0x100) = CONST 
    0x12b5: v12b5(0x100) = EXP v12b2(0x100), v12ad(0x1)
    0x12b7: v12b7 = DIV v12b0, v12b5(0x100)
    0x12b8: v12b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12cd: v12cd = AND v12b8(0xffffffffffffffffffffffffffffffffffffffff), v12b7
    0x12ce: v12ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e3: v12e3 = AND v12ce(0xffffffffffffffffffffffffffffffffffffffff), v12cd
    0x12e4: v12e4(0x70a08231) = CONST 
    0x12e9: v12e9 = ADDRESS 
    0x12ea: v12ea(0x40) = CONST 
    0x12ec: v12ec = MLOAD v12ea(0x40)
    0x12ee: v12ee(0xffffffff) = CONST 
    0x12f3: v12f3(0x70a08231) = AND v12ee(0xffffffff), v12e4(0x70a08231)
    0x12f4: v12f4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1312: v1312(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v12f4(0x100000000000000000000000000000000000000000000000000000000), v12f3(0x70a08231)
    0x1314: MSTORE v12ec, v1312(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1315: v1315(0x4) = CONST 
    0x1317: v1317 = ADD v1315(0x4), v12ec
    0x131a: v131a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x132f: v132f = AND v131a(0xffffffffffffffffffffffffffffffffffffffff), v12e9
    0x1330: v1330(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1345: v1345 = AND v1330(0xffffffffffffffffffffffffffffffffffffffff), v132f
    0x1347: MSTORE v1317, v1345
    0x1348: v1348(0x20) = CONST 
    0x134a: v134a = ADD v1348(0x20), v1317
    0x134e: v134e(0x20) = CONST 
    0x1350: v1350(0x40) = CONST 
    0x1352: v1352 = MLOAD v1350(0x40)
    0x1355: v1355 = SUB v134a, v1352
    0x1357: v1357(0x0) = CONST 
    0x135b: v135b = EXTCODESIZE v12e3
    0x135c: v135c = ISZERO v135b
    0x135e: v135e = ISZERO v135c
    0x135f: v135f(0x1367) = CONST 
    0x1362: JUMPI v135f(0x1367), v135e

    Begin block 0x1363
    prev=[0x12a7], succ=[]
    =================================
    0x1363: v1363(0x0) = CONST 
    0x1366: REVERT v1363(0x0), v1363(0x0)

    Begin block 0x1367
    prev=[0x12a7], succ=[0x1372, 0x137b]
    =================================
    0x1369: v1369 = GAS 
    0x136a: v136a = CALL v1369, v12e3, v1357(0x0), v1352, v1355, v1352, v134e(0x20)
    0x136b: v136b = ISZERO v136a
    0x136d: v136d = ISZERO v136b
    0x136e: v136e(0x137b) = CONST 
    0x1371: JUMPI v136e(0x137b), v136d

    Begin block 0x1372
    prev=[0x1367], succ=[]
    =================================
    0x1372: v1372 = RETURNDATASIZE 
    0x1373: v1373(0x0) = CONST 
    0x1376: RETURNDATACOPY v1373(0x0), v1373(0x0), v1372
    0x1377: v1377 = RETURNDATASIZE 
    0x1378: v1378(0x0) = CONST 
    0x137a: REVERT v1378(0x0), v1377

    Begin block 0x137b
    prev=[0x1367], succ=[0x138d, 0x1391]
    =================================
    0x1380: v1380(0x40) = CONST 
    0x1382: v1382 = MLOAD v1380(0x40)
    0x1383: v1383 = RETURNDATASIZE 
    0x1384: v1384(0x20) = CONST 
    0x1387: v1387 = LT v1383, v1384(0x20)
    0x1388: v1388 = ISZERO v1387
    0x1389: v1389(0x1391) = CONST 
    0x138c: JUMPI v1389(0x1391), v1388

    Begin block 0x138d
    prev=[0x137b], succ=[]
    =================================
    0x138d: v138d(0x0) = CONST 
    0x1390: REVERT v138d(0x0), v138d(0x0)

    Begin block 0x1391
    prev=[0x137b], succ=[0x46c]
    =================================
    0x1393: v1393 = ADD v1382, v1383
    0x1397: v1397 = MLOAD v1382
    0x1399: v1399(0x20) = CONST 
    0x139b: v139b = ADD v1399(0x20), v1382
    0x13a3: v13a3(0x5) = CONST 
    0x13a5: v13a5 = SLOAD v13a3(0x5)
    0x13a6: v13a6 = ADDRESS 
    0x13a7: v13a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13bc: v13bc = AND v13a7(0xffffffffffffffffffffffffffffffffffffffff), v13a6
    0x13bd: v13bd = BALANCE v13bc
    0x13be: v13be = ADD v13bd, v13a5
    0x13c5: JUMP v465(0x46c)

    Begin block 0x46c
    prev=[0x1391], succ=[]
    =================================
    0x46d: v46d(0x40) = CONST 
    0x46f: v46f = MLOAD v46d(0x40)
    0x473: MSTORE v46f, v1397
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v46f
    0x479: MSTORE v476, v13be
    0x47a: v47a(0x20) = CONST 
    0x47c: v47c = ADD v47a(0x20), v476
    0x481: v481(0x40) = CONST 
    0x483: v483 = MLOAD v481(0x40)
    0x486: v486 = SUB v47c, v483
    0x488: RETURN v483, v486

}

function virtualReserveBalance()() public {
    Begin block 0x489
    prev=[], succ=[0x491, 0x495]
    =================================
    0x48a: v48a = CALLVALUE 
    0x48c: v48c = ISZERO v48a
    0x48d: v48d(0x495) = CONST 
    0x490: JUMPI v48d(0x495), v48c

    Begin block 0x491
    prev=[0x489], succ=[]
    =================================
    0x491: v491(0x0) = CONST 
    0x494: REVERT v491(0x0), v491(0x0)

    Begin block 0x495
    prev=[0x489], succ=[0x13c6]
    =================================
    0x497: v497(0x49e) = CONST 
    0x49a: v49a(0x13c6) = CONST 
    0x49d: JUMP v49a(0x13c6)

    Begin block 0x13c6
    prev=[0x495], succ=[0x49e]
    =================================
    0x13c7: v13c7(0x5) = CONST 
    0x13c9: v13c9 = SLOAD v13c7(0x5)
    0x13cb: JUMP v497(0x49e)

    Begin block 0x49e
    prev=[0x13c6], succ=[]
    =================================
    0x49f: v49f(0x40) = CONST 
    0x4a1: v4a1 = MLOAD v49f(0x40)
    0x4a5: MSTORE v4a1, v13c9
    0x4a6: v4a6(0x20) = CONST 
    0x4a8: v4a8 = ADD v4a6(0x20), v4a1
    0x4ac: v4ac(0x40) = CONST 
    0x4ae: v4ae = MLOAD v4ac(0x40)
    0x4b1: v4b1 = SUB v4a8, v4ae
    0x4b3: RETURN v4ae, v4b1

}

function receiveApproval(address,uint256,address,bytes)() public {
    Begin block 0x4b4
    prev=[], succ=[0x4bc, 0x4c0]
    =================================
    0x4b5: v4b5 = CALLVALUE 
    0x4b7: v4b7 = ISZERO v4b5
    0x4b8: v4b8(0x4c0) = CONST 
    0x4bb: JUMPI v4b8(0x4c0), v4b7

    Begin block 0x4bc
    prev=[0x4b4], succ=[]
    =================================
    0x4bc: v4bc(0x0) = CONST 
    0x4bf: REVERT v4bc(0x0), v4bc(0x0)

    Begin block 0x4c0
    prev=[0x4b4], succ=[0x537]
    =================================
    0x4c2: v4c2(0x537) = CONST 
    0x4c5: v4c5(0x4) = CONST 
    0x4c8: v4c8 = CALLDATASIZE 
    0x4c9: v4c9 = SUB v4c8, v4c5(0x4)
    0x4cb: v4cb = ADD v4c5(0x4), v4c9
    0x4cf: v4cf = CALLDATALOAD v4c5(0x4)
    0x4d0: v4d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e5: v4e5 = AND v4d0(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x4e7: v4e7(0x20) = CONST 
    0x4e9: v4e9(0x24) = ADD v4e7(0x20), v4c5(0x4)
    0x4ef: v4ef = CALLDATALOAD v4e9(0x24)
    0x4f1: v4f1(0x20) = CONST 
    0x4f3: v4f3(0x44) = ADD v4f1(0x20), v4e9(0x24)
    0x4f9: v4f9 = CALLDATALOAD v4f3(0x44)
    0x4fa: v4fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50f: v50f = AND v4fa(0xffffffffffffffffffffffffffffffffffffffff), v4f9
    0x511: v511(0x20) = CONST 
    0x513: v513(0x64) = ADD v511(0x20), v4f3(0x44)
    0x519: v519 = CALLDATALOAD v513(0x64)
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x84) = ADD v51b(0x20), v513(0x64)
    0x520: v520 = ADD v4c5(0x4), v519
    0x522: v522 = CALLDATALOAD v520
    0x524: v524(0x20) = CONST 
    0x526: v526 = ADD v524(0x20), v520
    0x533: v533(0x13cc) = CONST 
    0x536: CALLPRIVATE v533(0x13cc), v522, v526, v50f, v4ef, v4e5, v4c2(0x537)

    Begin block 0x537
    prev=[0x4c0], succ=[]
    =================================
    0x538: STOP 

}

function collectedFees()() public {
    Begin block 0x539
    prev=[], succ=[0x541, 0x545]
    =================================
    0x53a: v53a = CALLVALUE 
    0x53c: v53c = ISZERO v53a
    0x53d: v53d(0x545) = CONST 
    0x540: JUMPI v53d(0x545), v53c

    Begin block 0x541
    prev=[0x539], succ=[]
    =================================
    0x541: v541(0x0) = CONST 
    0x544: REVERT v541(0x0), v541(0x0)

    Begin block 0x545
    prev=[0x539], succ=[0x13df]
    =================================
    0x547: v547(0x54e) = CONST 
    0x54a: v54a(0x13df) = CONST 
    0x54d: JUMP v54a(0x13df)

    Begin block 0x13df
    prev=[0x545], succ=[0x54e]
    =================================
    0x13e0: v13e0(0x4) = CONST 
    0x13e2: v13e2 = SLOAD v13e0(0x4)
    0x13e4: JUMP v547(0x54e)

    Begin block 0x54e
    prev=[0x13df], succ=[]
    =================================
    0x54f: v54f(0x40) = CONST 
    0x551: v551 = MLOAD v54f(0x40)
    0x555: MSTORE v551, v13e2
    0x556: v556(0x20) = CONST 
    0x558: v558 = ADD v556(0x20), v551
    0x55c: v55c(0x40) = CONST 
    0x55e: v55e = MLOAD v55c(0x40)
    0x561: v561 = SUB v558, v55e
    0x563: RETURN v55e, v561

}

function depositEther()() public {
    Begin block 0x564
    prev=[], succ=[0x56c]
    =================================
    0x565: v565(0x56c) = CONST 
    0x568: v568(0x13e5) = CONST 
    0x56b: CALLPRIVATE v568(0x13e5), v565(0x56c)

    Begin block 0x56c
    prev=[0x564], succ=[]
    =================================
    0x56d: STOP 

}

function weight()() public {
    Begin block 0x56e
    prev=[], succ=[0x576, 0x57a]
    =================================
    0x56f: v56f = CALLVALUE 
    0x571: v571 = ISZERO v56f
    0x572: v572(0x57a) = CONST 
    0x575: JUMPI v572(0x57a), v571

    Begin block 0x576
    prev=[0x56e], succ=[]
    =================================
    0x576: v576(0x0) = CONST 
    0x579: REVERT v576(0x0), v576(0x0)

    Begin block 0x57a
    prev=[0x56e], succ=[0x1442]
    =================================
    0x57c: v57c(0x583) = CONST 
    0x57f: v57f(0x1442) = CONST 
    0x582: JUMP v57f(0x1442)

    Begin block 0x1442
    prev=[0x57a], succ=[0x583]
    =================================
    0x1443: v1443(0x3) = CONST 
    0x1445: v1445(0x14) = CONST 
    0x1448: v1448 = SLOAD v1443(0x3)
    0x144a: v144a(0x100) = CONST 
    0x144d: v144d(0x10000000000000000000000000000000000000000) = EXP v144a(0x100), v1445(0x14)
    0x144f: v144f = DIV v1448, v144d(0x10000000000000000000000000000000000000000)
    0x1450: v1450(0xffffffff) = CONST 
    0x1455: v1455 = AND v1450(0xffffffff), v144f
    0x1457: JUMP v57c(0x583)

    Begin block 0x583
    prev=[0x1442], succ=[]
    =================================
    0x584: v584(0x40) = CONST 
    0x586: v586 = MLOAD v584(0x40)
    0x589: v589(0xffffffff) = CONST 
    0x58e: v58e = AND v589(0xffffffff), v1455
    0x58f: v58f(0xffffffff) = CONST 
    0x594: v594 = AND v58f(0xffffffff), v58e
    0x596: MSTORE v586, v594
    0x597: v597(0x20) = CONST 
    0x599: v599 = ADD v597(0x20), v586
    0x59d: v59d(0x40) = CONST 
    0x59f: v59f = MLOAD v59d(0x40)
    0x5a2: v5a2 = SUB v599, v59f
    0x5a4: RETURN v59f, v5a2

}

function enable()() public {
    Begin block 0x5a5
    prev=[], succ=[0x5ad, 0x5b1]
    =================================
    0x5a6: v5a6 = CALLVALUE 
    0x5a8: v5a8 = ISZERO v5a6
    0x5a9: v5a9(0x5b1) = CONST 
    0x5ac: JUMPI v5a9(0x5b1), v5a8

    Begin block 0x5ad
    prev=[0x5a5], succ=[]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5b0: REVERT v5ad(0x0), v5ad(0x0)

    Begin block 0x5b1
    prev=[0x5a5], succ=[0x1458]
    =================================
    0x5b3: v5b3(0x5ba) = CONST 
    0x5b6: v5b6(0x1458) = CONST 
    0x5b9: JUMP v5b6(0x1458)

    Begin block 0x1458
    prev=[0x5b1], succ=[0x14ab, 0x14fc]
    =================================
    0x1459: v1459(0x1) = CONST 
    0x145b: v145b(0x0) = CONST 
    0x145d: v145d = CALLER 
    0x145e: v145e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1473: v1473 = AND v145e(0xffffffffffffffffffffffffffffffffffffffff), v145d
    0x1474: v1474(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1489: v1489 = AND v1474(0xffffffffffffffffffffffffffffffffffffffff), v1473
    0x148b: MSTORE v145b(0x0), v1489
    0x148c: v148c(0x20) = CONST 
    0x148e: v148e(0x20) = ADD v148c(0x20), v145b(0x0)
    0x1491: MSTORE v148e(0x20), v1459(0x1)
    0x1492: v1492(0x20) = CONST 
    0x1494: v1494(0x40) = ADD v1492(0x20), v148e(0x20)
    0x1495: v1495(0x0) = CONST 
    0x1497: v1497 = SHA3 v1495(0x0), v1494(0x40)
    0x1498: v1498(0x0) = CONST 
    0x149b: v149b = SLOAD v1497
    0x149d: v149d(0x100) = CONST 
    0x14a0: v14a0(0x1) = EXP v149d(0x100), v1498(0x0)
    0x14a2: v14a2 = DIV v149b, v14a0(0x1)
    0x14a3: v14a3(0xff) = CONST 
    0x14a5: v14a5 = AND v14a3(0xff), v14a2
    0x14a7: v14a7(0x14fc) = CONST 
    0x14aa: JUMPI v14a7(0x14fc), v14a5

    Begin block 0x14ab
    prev=[0x1458], succ=[0x14fc]
    =================================
    0x14ac: v14ac = CALLER 
    0x14ad: v14ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c2: v14c2 = AND v14ad(0xffffffffffffffffffffffffffffffffffffffff), v14ac
    0x14c3: v14c3(0x0) = CONST 
    0x14c7: v14c7 = SLOAD v14c3(0x0)
    0x14c9: v14c9(0x100) = CONST 
    0x14cc: v14cc(0x1) = EXP v14c9(0x100), v14c3(0x0)
    0x14ce: v14ce = DIV v14c7, v14cc(0x1)
    0x14cf: v14cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e4: v14e4 = AND v14cf(0xffffffffffffffffffffffffffffffffffffffff), v14ce
    0x14e5: v14e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fa: v14fa = AND v14e5(0xffffffffffffffffffffffffffffffffffffffff), v14e4
    0x14fb: v14fb = EQ v14fa, v14c2
    0x7ecc: v7ecc(0x14fc) = CONST 
    0x7eec: JUMP v7ecc(0x14fc)

    Begin block 0x14fc
    prev=[0x1458, 0x14ab], succ=[0x1503, 0x1507]
    =================================
    0x14fc_0x0: v14fc_0 = PHI v14a5, v14fb
    0x14fd: v14fd = ISZERO v14fc_0
    0x14fe: v14fe = ISZERO v14fd
    0x14ff: v14ff(0x1507) = CONST 
    0x1502: JUMPI v14ff(0x1507), v14fe

    Begin block 0x1503
    prev=[0x14fc], succ=[]
    =================================
    0x1503: v1503(0x0) = CONST 
    0x1506: REVERT v1503(0x0), v1503(0x0)

    Begin block 0x1507
    prev=[0x14fc], succ=[0x5ba]
    =================================
    0x1508: v1508(0x1) = CONST 
    0x150a: v150a(0x2) = CONST 
    0x150c: v150c(0x0) = CONST 
    0x150e: v150e(0x100) = CONST 
    0x1511: v1511(0x1) = EXP v150e(0x100), v150c(0x0)
    0x1513: v1513 = SLOAD v150a(0x2)
    0x1515: v1515(0xff) = CONST 
    0x1517: v1517(0xff) = MUL v1515(0xff), v1511(0x1)
    0x1518: v1518(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1517(0xff)
    0x1519: v1519 = AND v1518(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1513
    0x151c: v151c(0x0) = ISZERO v1508(0x1)
    0x151d: v151d(0x1) = ISZERO v151c(0x0)
    0x151e: v151e(0x1) = MUL v151d(0x1), v1511(0x1)
    0x151f: v151f = OR v151e(0x1), v1519
    0x1521: SSTORE v150a(0x2), v151f
    0x1523: JUMP v5b3(0x5ba)

    Begin block 0x5ba
    prev=[0x1507], succ=[]
    =================================
    0x5bb: STOP 

}

function changeOwner(address)() public {
    Begin block 0x5bc
    prev=[], succ=[0x5c4, 0x5c8]
    =================================
    0x5bd: v5bd = CALLVALUE 
    0x5bf: v5bf = ISZERO v5bd
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5bc], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5bc], succ=[0x1524]
    =================================
    0x5ca: v5ca(0x5fd) = CONST 
    0x5cd: v5cd(0x4) = CONST 
    0x5d0: v5d0 = CALLDATASIZE 
    0x5d1: v5d1 = SUB v5d0, v5cd(0x4)
    0x5d3: v5d3 = ADD v5cd(0x4), v5d1
    0x5d7: v5d7 = CALLDATALOAD v5cd(0x4)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ef: v5ef(0x20) = CONST 
    0x5f1: v5f1(0x24) = ADD v5ef(0x20), v5cd(0x4)
    0x5f9: v5f9(0x1524) = CONST 
    0x5fc: JUMP v5f9(0x1524)

    Begin block 0x1524
    prev=[0x5c8], succ=[0x157b, 0x157f]
    =================================
    0x1525: v1525 = CALLER 
    0x1526: v1526(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x153b: v153b = AND v1526(0xffffffffffffffffffffffffffffffffffffffff), v1525
    0x153c: v153c(0x0) = CONST 
    0x1540: v1540 = SLOAD v153c(0x0)
    0x1542: v1542(0x100) = CONST 
    0x1545: v1545(0x1) = EXP v1542(0x100), v153c(0x0)
    0x1547: v1547 = DIV v1540, v1545(0x1)
    0x1548: v1548(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155d: v155d = AND v1548(0xffffffffffffffffffffffffffffffffffffffff), v1547
    0x155e: v155e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1573: v1573 = AND v155e(0xffffffffffffffffffffffffffffffffffffffff), v155d
    0x1574: v1574 = EQ v1573, v153b
    0x1575: v1575 = ISZERO v1574
    0x1576: v1576 = ISZERO v1575
    0x1577: v1577(0x157f) = CONST 
    0x157a: JUMPI v1577(0x157f), v1576

    Begin block 0x157b
    prev=[0x1524], succ=[]
    =================================
    0x157b: v157b(0x0) = CONST 
    0x157e: REVERT v157b(0x0), v157b(0x0)

    Begin block 0x157f
    prev=[0x1524], succ=[0x5fd]
    =================================
    0x1581: v1581(0x0) = CONST 
    0x1584: v1584(0x100) = CONST 
    0x1587: v1587(0x1) = EXP v1584(0x100), v1581(0x0)
    0x1589: v1589 = SLOAD v1581(0x0)
    0x158b: v158b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a0: v15a0(0xffffffffffffffffffffffffffffffffffffffff) = MUL v158b(0xffffffffffffffffffffffffffffffffffffffff), v1587(0x1)
    0x15a1: v15a1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v15a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x15a2: v15a2 = AND v15a1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1589
    0x15a5: v15a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ba: v15ba = AND v15a5(0xffffffffffffffffffffffffffffffffffffffff), v5ed
    0x15bb: v15bb = MUL v15ba, v1587(0x1)
    0x15bc: v15bc = OR v15bb, v15a2
    0x15be: SSTORE v1581(0x0), v15bc
    0x15c1: JUMP v5ca(0x5fd)

    Begin block 0x5fd
    prev=[0x157f], succ=[]
    =================================
    0x5fe: STOP 

}

function extractFees(uint256)() public {
    Begin block 0x5ff
    prev=[], succ=[0x607, 0x60b]
    =================================
    0x600: v600 = CALLVALUE 
    0x602: v602 = ISZERO v600
    0x603: v603(0x60b) = CONST 
    0x606: JUMPI v603(0x60b), v602

    Begin block 0x607
    prev=[0x5ff], succ=[]
    =================================
    0x607: v607(0x0) = CONST 
    0x60a: REVERT v607(0x0), v607(0x0)

    Begin block 0x60b
    prev=[0x5ff], succ=[0x62a]
    =================================
    0x60d: v60d(0x62a) = CONST 
    0x610: v610(0x4) = CONST 
    0x613: v613 = CALLDATASIZE 
    0x614: v614 = SUB v613, v610(0x4)
    0x616: v616 = ADD v610(0x4), v614
    0x61a: v61a = CALLDATALOAD v610(0x4)
    0x61c: v61c(0x20) = CONST 
    0x61e: v61e(0x24) = ADD v61c(0x20), v610(0x4)
    0x626: v626(0x15c2) = CONST 
    0x629: CALLPRIVATE v626(0x15c2), v61a, v60d(0x62a)

    Begin block 0x62a
    prev=[0x60b], succ=[]
    =================================
    0x62b: STOP 

}

function setVirtualReserveBalance(uint256)() public {
    Begin block 0x62c
    prev=[], succ=[0x634, 0x638]
    =================================
    0x62d: v62d = CALLVALUE 
    0x62f: v62f = ISZERO v62d
    0x630: v630(0x638) = CONST 
    0x633: JUMPI v630(0x638), v62f

    Begin block 0x634
    prev=[0x62c], succ=[]
    =================================
    0x634: v634(0x0) = CONST 
    0x637: REVERT v634(0x0), v634(0x0)

    Begin block 0x638
    prev=[0x62c], succ=[0x16cc]
    =================================
    0x63a: v63a(0x657) = CONST 
    0x63d: v63d(0x4) = CONST 
    0x640: v640 = CALLDATASIZE 
    0x641: v641 = SUB v640, v63d(0x4)
    0x643: v643 = ADD v63d(0x4), v641
    0x647: v647 = CALLDATALOAD v63d(0x4)
    0x649: v649(0x20) = CONST 
    0x64b: v64b(0x24) = ADD v649(0x20), v63d(0x4)
    0x653: v653(0x16cc) = CONST 
    0x656: JUMP v653(0x16cc)

    Begin block 0x16cc
    prev=[0x638], succ=[0x171f, 0x1770]
    =================================
    0x16cd: v16cd(0x1) = CONST 
    0x16cf: v16cf(0x0) = CONST 
    0x16d1: v16d1 = CALLER 
    0x16d2: v16d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e7: v16e7 = AND v16d2(0xffffffffffffffffffffffffffffffffffffffff), v16d1
    0x16e8: v16e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16fd: v16fd = AND v16e8(0xffffffffffffffffffffffffffffffffffffffff), v16e7
    0x16ff: MSTORE v16cf(0x0), v16fd
    0x1700: v1700(0x20) = CONST 
    0x1702: v1702(0x20) = ADD v1700(0x20), v16cf(0x0)
    0x1705: MSTORE v1702(0x20), v16cd(0x1)
    0x1706: v1706(0x20) = CONST 
    0x1708: v1708(0x40) = ADD v1706(0x20), v1702(0x20)
    0x1709: v1709(0x0) = CONST 
    0x170b: v170b = SHA3 v1709(0x0), v1708(0x40)
    0x170c: v170c(0x0) = CONST 
    0x170f: v170f = SLOAD v170b
    0x1711: v1711(0x100) = CONST 
    0x1714: v1714(0x1) = EXP v1711(0x100), v170c(0x0)
    0x1716: v1716 = DIV v170f, v1714(0x1)
    0x1717: v1717(0xff) = CONST 
    0x1719: v1719 = AND v1717(0xff), v1716
    0x171b: v171b(0x1770) = CONST 
    0x171e: JUMPI v171b(0x1770), v1719

    Begin block 0x171f
    prev=[0x16cc], succ=[0x1770]
    =================================
    0x1720: v1720 = CALLER 
    0x1721: v1721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1736: v1736 = AND v1721(0xffffffffffffffffffffffffffffffffffffffff), v1720
    0x1737: v1737(0x0) = CONST 
    0x173b: v173b = SLOAD v1737(0x0)
    0x173d: v173d(0x100) = CONST 
    0x1740: v1740(0x1) = EXP v173d(0x100), v1737(0x0)
    0x1742: v1742 = DIV v173b, v1740(0x1)
    0x1743: v1743(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1758: v1758 = AND v1743(0xffffffffffffffffffffffffffffffffffffffff), v1742
    0x1759: v1759(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176e: v176e = AND v1759(0xffffffffffffffffffffffffffffffffffffffff), v1758
    0x176f: v176f = EQ v176e, v1736
    0x92cc: v92cc(0x1770) = CONST 
    0x92ec: JUMP v92cc(0x1770)

    Begin block 0x1770
    prev=[0x16cc, 0x171f], succ=[0x1777, 0x177b]
    =================================
    0x1770_0x0: v1770_0 = PHI v1719, v176f
    0x1771: v1771 = ISZERO v1770_0
    0x1772: v1772 = ISZERO v1771
    0x1773: v1773(0x177b) = CONST 
    0x1776: JUMPI v1773(0x177b), v1772

    Begin block 0x1777
    prev=[0x1770], succ=[]
    =================================
    0x1777: v1777(0x0) = CONST 
    0x177a: REVERT v1777(0x0), v1777(0x0)

    Begin block 0x177b
    prev=[0x1770], succ=[0x657]
    =================================
    0x177d: v177d(0x5) = CONST 
    0x1781: SSTORE v177d(0x5), v647
    0x1784: JUMP v63a(0x657)

    Begin block 0x657
    prev=[0x177b], succ=[]
    =================================
    0x658: STOP 

}

function issuedSupplyRatio()() public {
    Begin block 0x659
    prev=[], succ=[0x661, 0x665]
    =================================
    0x65a: v65a = CALLVALUE 
    0x65c: v65c = ISZERO v65a
    0x65d: v65d(0x665) = CONST 
    0x660: JUMPI v65d(0x665), v65c

    Begin block 0x661
    prev=[0x659], succ=[]
    =================================
    0x661: v661(0x0) = CONST 
    0x664: REVERT v661(0x0), v661(0x0)

    Begin block 0x665
    prev=[0x659], succ=[0x1785]
    =================================
    0x667: v667(0x66e) = CONST 
    0x66a: v66a(0x1785) = CONST 
    0x66d: JUMP v66a(0x1785)

    Begin block 0x1785
    prev=[0x665], succ=[0x66e]
    =================================
    0x1786: v1786(0x3) = CONST 
    0x1788: v1788(0x1c) = CONST 
    0x178b: v178b = SLOAD v1786(0x3)
    0x178d: v178d(0x100) = CONST 
    0x1790: v1790(0x100000000000000000000000000000000000000000000000000000000) = EXP v178d(0x100), v1788(0x1c)
    0x1792: v1792 = DIV v178b, v1790(0x100000000000000000000000000000000000000000000000000000000)
    0x1793: v1793(0xffffffff) = CONST 
    0x1798: v1798 = AND v1793(0xffffffff), v1792
    0x179a: JUMP v667(0x66e)

    Begin block 0x66e
    prev=[0x1785], succ=[]
    =================================
    0x66f: v66f(0x40) = CONST 
    0x671: v671 = MLOAD v66f(0x40)
    0x674: v674(0xffffffff) = CONST 
    0x679: v679 = AND v674(0xffffffff), v1798
    0x67a: v67a(0xffffffff) = CONST 
    0x67f: v67f = AND v67a(0xffffffff), v679
    0x681: MSTORE v671, v67f
    0x682: v682(0x20) = CONST 
    0x684: v684 = ADD v682(0x20), v671
    0x688: v688(0x40) = CONST 
    0x68a: v68a = MLOAD v688(0x40)
    0x68d: v68d = SUB v684, v68a
    0x68f: RETURN v68a, v68d

}

function getPurchasePrice(uint256)() public {
    Begin block 0x690
    prev=[], succ=[0x698, 0x69c]
    =================================
    0x691: v691 = CALLVALUE 
    0x693: v693 = ISZERO v691
    0x694: v694(0x69c) = CONST 
    0x697: JUMPI v694(0x69c), v693

    Begin block 0x698
    prev=[0x690], succ=[]
    =================================
    0x698: v698(0x0) = CONST 
    0x69b: REVERT v698(0x0), v698(0x0)

    Begin block 0x69c
    prev=[0x690], succ=[0x6bb]
    =================================
    0x69e: v69e(0x6bb) = CONST 
    0x6a1: v6a1(0x4) = CONST 
    0x6a4: v6a4 = CALLDATASIZE 
    0x6a5: v6a5 = SUB v6a4, v6a1(0x4)
    0x6a7: v6a7 = ADD v6a1(0x4), v6a5
    0x6ab: v6ab = CALLDATALOAD v6a1(0x4)
    0x6ad: v6ad(0x20) = CONST 
    0x6af: v6af(0x24) = ADD v6ad(0x20), v6a1(0x4)
    0x6b7: v6b7(0x179b) = CONST 
    0x6ba: v6ba_0 = CALLPRIVATE v6b7(0x179b), v6ab, v69e(0x6bb)

    Begin block 0x6bb
    prev=[0x69c], succ=[]
    =================================
    0x6bc: v6bc(0x40) = CONST 
    0x6be: v6be = MLOAD v6bc(0x40)
    0x6c2: MSTORE v6be, v6ba_0
    0x6c3: v6c3(0x20) = CONST 
    0x6c5: v6c5 = ADD v6c3(0x20), v6be
    0x6c9: v6c9(0x40) = CONST 
    0x6cb: v6cb = MLOAD v6c9(0x40)
    0x6ce: v6ce = SUB v6c5, v6cb
    0x6d0: RETURN v6cb, v6ce

}

function setissuedSupplyRatio(uint256)() public {
    Begin block 0x6d1
    prev=[], succ=[0x6d9, 0x6dd]
    =================================
    0x6d2: v6d2 = CALLVALUE 
    0x6d4: v6d4 = ISZERO v6d2
    0x6d5: v6d5(0x6dd) = CONST 
    0x6d8: JUMPI v6d5(0x6dd), v6d4

    Begin block 0x6d9
    prev=[0x6d1], succ=[]
    =================================
    0x6d9: v6d9(0x0) = CONST 
    0x6dc: REVERT v6d9(0x0), v6d9(0x0)

    Begin block 0x6dd
    prev=[0x6d1], succ=[0x1cce]
    =================================
    0x6df: v6df(0x6fc) = CONST 
    0x6e2: v6e2(0x4) = CONST 
    0x6e5: v6e5 = CALLDATASIZE 
    0x6e6: v6e6 = SUB v6e5, v6e2(0x4)
    0x6e8: v6e8 = ADD v6e2(0x4), v6e6
    0x6ec: v6ec = CALLDATALOAD v6e2(0x4)
    0x6ee: v6ee(0x20) = CONST 
    0x6f0: v6f0(0x24) = ADD v6ee(0x20), v6e2(0x4)
    0x6f8: v6f8(0x1cce) = CONST 
    0x6fb: JUMP v6f8(0x1cce)

    Begin block 0x1cce
    prev=[0x6dd], succ=[0x1d21, 0x1d72]
    =================================
    0x1ccf: v1ccf(0x1) = CONST 
    0x1cd1: v1cd1(0x0) = CONST 
    0x1cd3: v1cd3 = CALLER 
    0x1cd4: v1cd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce9: v1ce9 = AND v1cd4(0xffffffffffffffffffffffffffffffffffffffff), v1cd3
    0x1cea: v1cea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cff: v1cff = AND v1cea(0xffffffffffffffffffffffffffffffffffffffff), v1ce9
    0x1d01: MSTORE v1cd1(0x0), v1cff
    0x1d02: v1d02(0x20) = CONST 
    0x1d04: v1d04(0x20) = ADD v1d02(0x20), v1cd1(0x0)
    0x1d07: MSTORE v1d04(0x20), v1ccf(0x1)
    0x1d08: v1d08(0x20) = CONST 
    0x1d0a: v1d0a(0x40) = ADD v1d08(0x20), v1d04(0x20)
    0x1d0b: v1d0b(0x0) = CONST 
    0x1d0d: v1d0d = SHA3 v1d0b(0x0), v1d0a(0x40)
    0x1d0e: v1d0e(0x0) = CONST 
    0x1d11: v1d11 = SLOAD v1d0d
    0x1d13: v1d13(0x100) = CONST 
    0x1d16: v1d16(0x1) = EXP v1d13(0x100), v1d0e(0x0)
    0x1d18: v1d18 = DIV v1d11, v1d16(0x1)
    0x1d19: v1d19(0xff) = CONST 
    0x1d1b: v1d1b = AND v1d19(0xff), v1d18
    0x1d1d: v1d1d(0x1d72) = CONST 
    0x1d20: JUMPI v1d1d(0x1d72), v1d1b

    Begin block 0x1d21
    prev=[0x1cce], succ=[0x1d72]
    =================================
    0x1d22: v1d22 = CALLER 
    0x1d23: v1d23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d38: v1d38 = AND v1d23(0xffffffffffffffffffffffffffffffffffffffff), v1d22
    0x1d39: v1d39(0x0) = CONST 
    0x1d3d: v1d3d = SLOAD v1d39(0x0)
    0x1d3f: v1d3f(0x100) = CONST 
    0x1d42: v1d42(0x1) = EXP v1d3f(0x100), v1d39(0x0)
    0x1d44: v1d44 = DIV v1d3d, v1d42(0x1)
    0x1d45: v1d45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d5a: v1d5a = AND v1d45(0xffffffffffffffffffffffffffffffffffffffff), v1d44
    0x1d5b: v1d5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d70: v1d70 = AND v1d5b(0xffffffffffffffffffffffffffffffffffffffff), v1d5a
    0x1d71: v1d71 = EQ v1d70, v1d38
    0xa6cc: va6cc(0x1d72) = CONST 
    0xa6ec: JUMP va6cc(0x1d72)

    Begin block 0x1d72
    prev=[0x1cce, 0x1d21], succ=[0x1d79, 0x1d7d]
    =================================
    0x1d72_0x0: v1d72_0 = PHI v1d1b, v1d71
    0x1d73: v1d73 = ISZERO v1d72_0
    0x1d74: v1d74 = ISZERO v1d73
    0x1d75: v1d75(0x1d7d) = CONST 
    0x1d78: JUMPI v1d75(0x1d7d), v1d74

    Begin block 0x1d79
    prev=[0x1d72], succ=[]
    =================================
    0x1d79: v1d79(0x0) = CONST 
    0x1d7c: REVERT v1d79(0x0), v1d79(0x0)

    Begin block 0x1d7d
    prev=[0x1d72], succ=[0x1d88, 0x1d8c]
    =================================
    0x1d7e: v1d7e(0x0) = CONST 
    0x1d81: v1d81 = GT v6ec, v1d7e(0x0)
    0x1d82: v1d82 = ISZERO v1d81
    0x1d83: v1d83 = ISZERO v1d82
    0x1d84: v1d84(0x1d8c) = CONST 
    0x1d87: JUMPI v1d84(0x1d8c), v1d83

    Begin block 0x1d88
    prev=[0x1d7d], succ=[]
    =================================
    0x1d88: v1d88(0x0) = CONST 
    0x1d8b: REVERT v1d88(0x0), v1d88(0x0)

    Begin block 0x1d8c
    prev=[0x1d7d], succ=[0x6fc]
    =================================
    0x1d8e: v1d8e(0x3) = CONST 
    0x1d90: v1d90(0x1c) = CONST 
    0x1d92: v1d92(0x100) = CONST 
    0x1d95: v1d95(0x100000000000000000000000000000000000000000000000000000000) = EXP v1d92(0x100), v1d90(0x1c)
    0x1d97: v1d97 = SLOAD v1d8e(0x3)
    0x1d99: v1d99(0xffffffff) = CONST 
    0x1d9e: v1d9e(0xffffffff00000000000000000000000000000000000000000000000000000000) = MUL v1d99(0xffffffff), v1d95(0x100000000000000000000000000000000000000000000000000000000)
    0x1d9f: v1d9f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1d9e(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x1da0: v1da0 = AND v1d9f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1d97
    0x1da3: v1da3(0xffffffff) = CONST 
    0x1da8: v1da8 = AND v1da3(0xffffffff), v6ec
    0x1da9: v1da9 = MUL v1da8, v1d95(0x100000000000000000000000000000000000000000000000000000000)
    0x1daa: v1daa = OR v1da9, v1da0
    0x1dac: SSTORE v1d8e(0x3), v1daa
    0x1daf: JUMP v6df(0x6fc)

    Begin block 0x6fc
    prev=[0x1d8c], succ=[]
    =================================
    0x6fd: STOP 

}

function sell(uint256,uint256)() public {
    Begin block 0x6fe
    prev=[], succ=[0x706, 0x70a]
    =================================
    0x6ff: v6ff = CALLVALUE 
    0x701: v701 = ISZERO v6ff
    0x702: v702(0x70a) = CONST 
    0x705: JUMPI v702(0x70a), v701

    Begin block 0x706
    prev=[0x6fe], succ=[]
    =================================
    0x706: v706(0x0) = CONST 
    0x709: REVERT v706(0x0), v706(0x0)

    Begin block 0x70a
    prev=[0x6fe], succ=[0x733]
    =================================
    0x70c: v70c(0x733) = CONST 
    0x70f: v70f(0x4) = CONST 
    0x712: v712 = CALLDATASIZE 
    0x713: v713 = SUB v712, v70f(0x4)
    0x715: v715 = ADD v70f(0x4), v713
    0x719: v719 = CALLDATALOAD v70f(0x4)
    0x71b: v71b(0x20) = CONST 
    0x71d: v71d(0x24) = ADD v71b(0x20), v70f(0x4)
    0x723: v723 = CALLDATALOAD v71d(0x24)
    0x725: v725(0x20) = CONST 
    0x727: v727(0x44) = ADD v725(0x20), v71d(0x24)
    0x72f: v72f(0x1db0) = CONST 
    0x732: CALLPRIVATE v72f(0x1db0), v723, v719, v70c(0x733)

    Begin block 0x733
    prev=[0x70a], succ=[]
    =================================
    0x734: STOP 

}

function buy(uint256)() public {
    Begin block 0x735
    prev=[], succ=[0x753]
    =================================
    0x736: v736(0x753) = CONST 
    0x739: v739(0x4) = CONST 
    0x73c: v73c = CALLDATASIZE 
    0x73d: v73d = SUB v73c, v739(0x4)
    0x73f: v73f = ADD v739(0x4), v73d
    0x743: v743 = CALLDATALOAD v739(0x4)
    0x745: v745(0x20) = CONST 
    0x747: v747(0x24) = ADD v745(0x20), v739(0x4)
    0x74f: v74f(0x2343) = CONST 
    0x752: CALLPRIVATE v74f(0x2343), v743, v736(0x753)

    Begin block 0x753
    prev=[0x735], succ=[]
    =================================
    0x754: STOP 

}

function depositTokens(uint256)() public {
    Begin block 0x755
    prev=[], succ=[0x75d, 0x761]
    =================================
    0x756: v756 = CALLVALUE 
    0x758: v758 = ISZERO v756
    0x759: v759(0x761) = CONST 
    0x75c: JUMPI v759(0x761), v758

    Begin block 0x75d
    prev=[0x755], succ=[]
    =================================
    0x75d: v75d(0x0) = CONST 
    0x760: REVERT v75d(0x0), v75d(0x0)

    Begin block 0x761
    prev=[0x755], succ=[0x290e]
    =================================
    0x763: v763(0x780) = CONST 
    0x766: v766(0x4) = CONST 
    0x769: v769 = CALLDATASIZE 
    0x76a: v76a = SUB v769, v766(0x4)
    0x76c: v76c = ADD v766(0x4), v76a
    0x770: v770 = CALLDATALOAD v766(0x4)
    0x772: v772(0x20) = CONST 
    0x774: v774(0x24) = ADD v772(0x20), v766(0x4)
    0x77c: v77c(0x290e) = CONST 
    0x77f: JUMP v77c(0x290e)

    Begin block 0x290e
    prev=[0x761], succ=[0x2965, 0x2969]
    =================================
    0x290f: v290f = CALLER 
    0x2910: v2910(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2925: v2925 = AND v2910(0xffffffffffffffffffffffffffffffffffffffff), v290f
    0x2926: v2926(0x0) = CONST 
    0x292a: v292a = SLOAD v2926(0x0)
    0x292c: v292c(0x100) = CONST 
    0x292f: v292f(0x1) = EXP v292c(0x100), v2926(0x0)
    0x2931: v2931 = DIV v292a, v292f(0x1)
    0x2932: v2932(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2947: v2947 = AND v2932(0xffffffffffffffffffffffffffffffffffffffff), v2931
    0x2948: v2948(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x295d: v295d = AND v2948(0xffffffffffffffffffffffffffffffffffffffff), v2947
    0x295e: v295e = EQ v295d, v2925
    0x295f: v295f = ISZERO v295e
    0x2960: v2960 = ISZERO v295f
    0x2961: v2961(0x2969) = CONST 
    0x2964: JUMPI v2961(0x2969), v2960

    Begin block 0x2965
    prev=[0x290e], succ=[]
    =================================
    0x2965: v2965(0x0) = CONST 
    0x2968: REVERT v2965(0x0), v2965(0x0)

    Begin block 0x2969
    prev=[0x290e], succ=[0x2a5e, 0x2a62]
    =================================
    0x296a: v296a(0x2) = CONST 
    0x296c: v296c(0x1) = CONST 
    0x296f: v296f = SLOAD v296a(0x2)
    0x2971: v2971(0x100) = CONST 
    0x2974: v2974(0x100) = EXP v2971(0x100), v296c(0x1)
    0x2976: v2976 = DIV v296f, v2974(0x100)
    0x2977: v2977(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298c: v298c = AND v2977(0xffffffffffffffffffffffffffffffffffffffff), v2976
    0x298d: v298d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29a2: v29a2 = AND v298d(0xffffffffffffffffffffffffffffffffffffffff), v298c
    0x29a3: v29a3(0x23b872dd) = CONST 
    0x29a8: v29a8 = CALLER 
    0x29a9: v29a9 = ADDRESS 
    0x29ab: v29ab(0x40) = CONST 
    0x29ad: v29ad = MLOAD v29ab(0x40)
    0x29af: v29af(0xffffffff) = CONST 
    0x29b4: v29b4(0x23b872dd) = AND v29af(0xffffffff), v29a3(0x23b872dd)
    0x29b5: v29b5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x29d3: v29d3(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v29b5(0x100000000000000000000000000000000000000000000000000000000), v29b4(0x23b872dd)
    0x29d5: MSTORE v29ad, v29d3(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x29d6: v29d6(0x4) = CONST 
    0x29d8: v29d8 = ADD v29d6(0x4), v29ad
    0x29db: v29db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29f0: v29f0 = AND v29db(0xffffffffffffffffffffffffffffffffffffffff), v29a8
    0x29f1: v29f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a06: v2a06 = AND v29f1(0xffffffffffffffffffffffffffffffffffffffff), v29f0
    0x2a08: MSTORE v29d8, v2a06
    0x2a09: v2a09(0x20) = CONST 
    0x2a0b: v2a0b = ADD v2a09(0x20), v29d8
    0x2a0d: v2a0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a22: v2a22 = AND v2a0d(0xffffffffffffffffffffffffffffffffffffffff), v29a9
    0x2a23: v2a23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a38: v2a38 = AND v2a23(0xffffffffffffffffffffffffffffffffffffffff), v2a22
    0x2a3a: MSTORE v2a0b, v2a38
    0x2a3b: v2a3b(0x20) = CONST 
    0x2a3d: v2a3d = ADD v2a3b(0x20), v2a0b
    0x2a40: MSTORE v2a3d, v770
    0x2a41: v2a41(0x20) = CONST 
    0x2a43: v2a43 = ADD v2a41(0x20), v2a3d
    0x2a49: v2a49(0x20) = CONST 
    0x2a4b: v2a4b(0x40) = CONST 
    0x2a4d: v2a4d = MLOAD v2a4b(0x40)
    0x2a50: v2a50 = SUB v2a43, v2a4d
    0x2a52: v2a52(0x0) = CONST 
    0x2a56: v2a56 = EXTCODESIZE v29a2
    0x2a57: v2a57 = ISZERO v2a56
    0x2a59: v2a59 = ISZERO v2a57
    0x2a5a: v2a5a(0x2a62) = CONST 
    0x2a5d: JUMPI v2a5a(0x2a62), v2a59

    Begin block 0x2a5e
    prev=[0x2969], succ=[]
    =================================
    0x2a5e: v2a5e(0x0) = CONST 
    0x2a61: REVERT v2a5e(0x0), v2a5e(0x0)

    Begin block 0x2a62
    prev=[0x2969], succ=[0x2a6d, 0x2a76]
    =================================
    0x2a64: v2a64 = GAS 
    0x2a65: v2a65 = CALL v2a64, v29a2, v2a52(0x0), v2a4d, v2a50, v2a4d, v2a49(0x20)
    0x2a66: v2a66 = ISZERO v2a65
    0x2a68: v2a68 = ISZERO v2a66
    0x2a69: v2a69(0x2a76) = CONST 
    0x2a6c: JUMPI v2a69(0x2a76), v2a68

    Begin block 0x2a6d
    prev=[0x2a62], succ=[]
    =================================
    0x2a6d: v2a6d = RETURNDATASIZE 
    0x2a6e: v2a6e(0x0) = CONST 
    0x2a71: RETURNDATACOPY v2a6e(0x0), v2a6e(0x0), v2a6d
    0x2a72: v2a72 = RETURNDATASIZE 
    0x2a73: v2a73(0x0) = CONST 
    0x2a75: REVERT v2a73(0x0), v2a72

    Begin block 0x2a76
    prev=[0x2a62], succ=[0x2a88, 0x2a8c]
    =================================
    0x2a7b: v2a7b(0x40) = CONST 
    0x2a7d: v2a7d = MLOAD v2a7b(0x40)
    0x2a7e: v2a7e = RETURNDATASIZE 
    0x2a7f: v2a7f(0x20) = CONST 
    0x2a82: v2a82 = LT v2a7e, v2a7f(0x20)
    0x2a83: v2a83 = ISZERO v2a82
    0x2a84: v2a84(0x2a8c) = CONST 
    0x2a87: JUMPI v2a84(0x2a8c), v2a83

    Begin block 0x2a88
    prev=[0x2a76], succ=[]
    =================================
    0x2a88: v2a88(0x0) = CONST 
    0x2a8b: REVERT v2a88(0x0), v2a88(0x0)

    Begin block 0x2a8c
    prev=[0x2a76], succ=[0x780]
    =================================
    0x2a8e: v2a8e = ADD v2a7d, v2a7e
    0x2a92: v2a92 = MLOAD v2a7d
    0x2a94: v2a94(0x20) = CONST 
    0x2a96: v2a96 = ADD v2a94(0x20), v2a7d
    0x2aa0: JUMP v763(0x780)

    Begin block 0x780
    prev=[0x2a8c], succ=[]
    =================================
    0x781: STOP 

}

function fee()() public {
    Begin block 0x782
    prev=[], succ=[0x78a, 0x78e]
    =================================
    0x783: v783 = CALLVALUE 
    0x785: v785 = ISZERO v783
    0x786: v786(0x78e) = CONST 
    0x789: JUMPI v786(0x78e), v785

    Begin block 0x78a
    prev=[0x782], succ=[]
    =================================
    0x78a: v78a(0x0) = CONST 
    0x78d: REVERT v78a(0x0), v78a(0x0)

    Begin block 0x78e
    prev=[0x782], succ=[0x2aa1]
    =================================
    0x790: v790(0x797) = CONST 
    0x793: v793(0x2aa1) = CONST 
    0x796: JUMP v793(0x2aa1)

    Begin block 0x2aa1
    prev=[0x78e], succ=[0x797]
    =================================
    0x2aa2: v2aa2(0x3) = CONST 
    0x2aa4: v2aa4(0x18) = CONST 
    0x2aa7: v2aa7 = SLOAD v2aa2(0x3)
    0x2aa9: v2aa9(0x100) = CONST 
    0x2aac: v2aac(0x1000000000000000000000000000000000000000000000000) = EXP v2aa9(0x100), v2aa4(0x18)
    0x2aae: v2aae = DIV v2aa7, v2aac(0x1000000000000000000000000000000000000000000000000)
    0x2aaf: v2aaf(0xffffffff) = CONST 
    0x2ab4: v2ab4 = AND v2aaf(0xffffffff), v2aae
    0x2ab6: JUMP v790(0x797)

    Begin block 0x797
    prev=[0x2aa1], succ=[]
    =================================
    0x798: v798(0x40) = CONST 
    0x79a: v79a = MLOAD v798(0x40)
    0x79d: v79d(0xffffffff) = CONST 
    0x7a2: v7a2 = AND v79d(0xffffffff), v2ab4
    0x7a3: v7a3(0xffffffff) = CONST 
    0x7a8: v7a8 = AND v7a3(0xffffffff), v7a2
    0x7aa: MSTORE v79a, v7a8
    0x7ab: v7ab(0x20) = CONST 
    0x7ad: v7ad = ADD v7ab(0x20), v79a
    0x7b1: v7b1(0x40) = CONST 
    0x7b3: v7b3 = MLOAD v7b1(0x40)
    0x7b6: v7b6 = SUB v7ad, v7b3
    0x7b8: RETURN v7b3, v7b6

}

function setReserveWeight(uint256)() public {
    Begin block 0x7b9
    prev=[], succ=[0x7c1, 0x7c5]
    =================================
    0x7ba: v7ba = CALLVALUE 
    0x7bc: v7bc = ISZERO v7ba
    0x7bd: v7bd(0x7c5) = CONST 
    0x7c0: JUMPI v7bd(0x7c5), v7bc

    Begin block 0x7c1
    prev=[0x7b9], succ=[]
    =================================
    0x7c1: v7c1(0x0) = CONST 
    0x7c4: REVERT v7c1(0x0), v7c1(0x0)

    Begin block 0x7c5
    prev=[0x7b9], succ=[0x2ab7]
    =================================
    0x7c7: v7c7(0x7e4) = CONST 
    0x7ca: v7ca(0x4) = CONST 
    0x7cd: v7cd = CALLDATASIZE 
    0x7ce: v7ce = SUB v7cd, v7ca(0x4)
    0x7d0: v7d0 = ADD v7ca(0x4), v7ce
    0x7d4: v7d4 = CALLDATALOAD v7ca(0x4)
    0x7d6: v7d6(0x20) = CONST 
    0x7d8: v7d8(0x24) = ADD v7d6(0x20), v7ca(0x4)
    0x7e0: v7e0(0x2ab7) = CONST 
    0x7e3: JUMP v7e0(0x2ab7)

    Begin block 0x2ab7
    prev=[0x7c5], succ=[0x2b0a, 0x2b5b]
    =================================
    0x2ab8: v2ab8(0x1) = CONST 
    0x2aba: v2aba(0x0) = CONST 
    0x2abc: v2abc = CALLER 
    0x2abd: v2abd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ad2: v2ad2 = AND v2abd(0xffffffffffffffffffffffffffffffffffffffff), v2abc
    0x2ad3: v2ad3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ae8: v2ae8 = AND v2ad3(0xffffffffffffffffffffffffffffffffffffffff), v2ad2
    0x2aea: MSTORE v2aba(0x0), v2ae8
    0x2aeb: v2aeb(0x20) = CONST 
    0x2aed: v2aed(0x20) = ADD v2aeb(0x20), v2aba(0x0)
    0x2af0: MSTORE v2aed(0x20), v2ab8(0x1)
    0x2af1: v2af1(0x20) = CONST 
    0x2af3: v2af3(0x40) = ADD v2af1(0x20), v2aed(0x20)
    0x2af4: v2af4(0x0) = CONST 
    0x2af6: v2af6 = SHA3 v2af4(0x0), v2af3(0x40)
    0x2af7: v2af7(0x0) = CONST 
    0x2afa: v2afa = SLOAD v2af6
    0x2afc: v2afc(0x100) = CONST 
    0x2aff: v2aff(0x1) = EXP v2afc(0x100), v2af7(0x0)
    0x2b01: v2b01 = DIV v2afa, v2aff(0x1)
    0x2b02: v2b02(0xff) = CONST 
    0x2b04: v2b04 = AND v2b02(0xff), v2b01
    0x2b06: v2b06(0x2b5b) = CONST 
    0x2b09: JUMPI v2b06(0x2b5b), v2b04

    Begin block 0x2b0a
    prev=[0x2ab7], succ=[0x2b5b]
    =================================
    0x2b0b: v2b0b = CALLER 
    0x2b0c: v2b0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b21: v2b21 = AND v2b0c(0xffffffffffffffffffffffffffffffffffffffff), v2b0b
    0x2b22: v2b22(0x0) = CONST 
    0x2b26: v2b26 = SLOAD v2b22(0x0)
    0x2b28: v2b28(0x100) = CONST 
    0x2b2b: v2b2b(0x1) = EXP v2b28(0x100), v2b22(0x0)
    0x2b2d: v2b2d = DIV v2b26, v2b2b(0x1)
    0x2b2e: v2b2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b43: v2b43 = AND v2b2e(0xffffffffffffffffffffffffffffffffffffffff), v2b2d
    0x2b44: v2b44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b59: v2b59 = AND v2b44(0xffffffffffffffffffffffffffffffffffffffff), v2b43
    0x2b5a: v2b5a = EQ v2b59, v2b21
    0xb0cc: vb0cc(0x2b5b) = CONST 
    0xb0ec: JUMP vb0cc(0x2b5b)

    Begin block 0x2b5b
    prev=[0x2ab7, 0x2b0a], succ=[0x2b62, 0x2b66]
    =================================
    0x2b5b_0x0: v2b5b_0 = PHI v2b04, v2b5a
    0x2b5c: v2b5c = ISZERO v2b5b_0
    0x2b5d: v2b5d = ISZERO v2b5c
    0x2b5e: v2b5e(0x2b66) = CONST 
    0x2b61: JUMPI v2b5e(0x2b66), v2b5d

    Begin block 0x2b62
    prev=[0x2b5b], succ=[]
    =================================
    0x2b62: v2b62(0x0) = CONST 
    0x2b65: REVERT v2b62(0x0), v2b62(0x0)

    Begin block 0x2b66
    prev=[0x2b5b], succ=[0x2b71, 0x2b79]
    =================================
    0x2b67: v2b67(0x0) = CONST 
    0x2b6a: v2b6a = GT v7d4, v2b67(0x0)
    0x2b6c: v2b6c = ISZERO v2b6a
    0x2b6d: v2b6d(0x2b79) = CONST 
    0x2b70: JUMPI v2b6d(0x2b79), v2b6c

    Begin block 0x2b71
    prev=[0x2b66], succ=[0x2b79]
    =================================
    0x2b72: v2b72(0xf4240) = CONST 
    0x2b77: v2b77 = GT v7d4, v2b72(0xf4240)
    0x2b78: v2b78 = ISZERO v2b77
    0xbacc: vbacc(0x2b79) = CONST 
    0xbaec: JUMP vbacc(0x2b79)

    Begin block 0x2b79
    prev=[0x2b66, 0x2b71], succ=[0x2b80, 0x2b84]
    =================================
    0x2b79_0x0: v2b79_0 = PHI v2b6a, v2b78
    0x2b7a: v2b7a = ISZERO v2b79_0
    0x2b7b: v2b7b = ISZERO v2b7a
    0x2b7c: v2b7c(0x2b84) = CONST 
    0x2b7f: JUMPI v2b7c(0x2b84), v2b7b

    Begin block 0x2b80
    prev=[0x2b79], succ=[]
    =================================
    0x2b80: v2b80(0x0) = CONST 
    0x2b83: REVERT v2b80(0x0), v2b80(0x0)

    Begin block 0x2b84
    prev=[0x2b79], succ=[0x7e4]
    =================================
    0x2b86: v2b86(0x3) = CONST 
    0x2b88: v2b88(0x14) = CONST 
    0x2b8a: v2b8a(0x100) = CONST 
    0x2b8d: v2b8d(0x10000000000000000000000000000000000000000) = EXP v2b8a(0x100), v2b88(0x14)
    0x2b8f: v2b8f = SLOAD v2b86(0x3)
    0x2b91: v2b91(0xffffffff) = CONST 
    0x2b96: v2b96(0xffffffff0000000000000000000000000000000000000000) = MUL v2b91(0xffffffff), v2b8d(0x10000000000000000000000000000000000000000)
    0x2b97: v2b97(0xffffffffffffffff00000000ffffffffffffffffffffffffffffffffffffffff) = NOT v2b96(0xffffffff0000000000000000000000000000000000000000)
    0x2b98: v2b98 = AND v2b97(0xffffffffffffffff00000000ffffffffffffffffffffffffffffffffffffffff), v2b8f
    0x2b9b: v2b9b(0xffffffff) = CONST 
    0x2ba0: v2ba0 = AND v2b9b(0xffffffff), v7d4
    0x2ba1: v2ba1 = MUL v2ba0, v2b8d(0x10000000000000000000000000000000000000000)
    0x2ba2: v2ba2 = OR v2ba1, v2b98
    0x2ba4: SSTORE v2b86(0x3), v2ba2
    0x2ba7: JUMP v7c7(0x7e4)

    Begin block 0x7e4
    prev=[0x2b84], succ=[]
    =================================
    0x7e5: STOP 

}

function getSalePrice(uint256)() public {
    Begin block 0x7e6
    prev=[], succ=[0x7ee, 0x7f2]
    =================================
    0x7e7: v7e7 = CALLVALUE 
    0x7e9: v7e9 = ISZERO v7e7
    0x7ea: v7ea(0x7f2) = CONST 
    0x7ed: JUMPI v7ea(0x7f2), v7e9

    Begin block 0x7ee
    prev=[0x7e6], succ=[]
    =================================
    0x7ee: v7ee(0x0) = CONST 
    0x7f1: REVERT v7ee(0x0), v7ee(0x0)

    Begin block 0x7f2
    prev=[0x7e6], succ=[0x811]
    =================================
    0x7f4: v7f4(0x811) = CONST 
    0x7f7: v7f7(0x4) = CONST 
    0x7fa: v7fa = CALLDATASIZE 
    0x7fb: v7fb = SUB v7fa, v7f7(0x4)
    0x7fd: v7fd = ADD v7f7(0x4), v7fb
    0x801: v801 = CALLDATALOAD v7f7(0x4)
    0x803: v803(0x20) = CONST 
    0x805: v805(0x24) = ADD v803(0x20), v7f7(0x4)
    0x80d: v80d(0x2ba8) = CONST 
    0x810: v810_0 = CALLPRIVATE v80d(0x2ba8), v801, v7f4(0x811)

    Begin block 0x811
    prev=[0x7f2], succ=[]
    =================================
    0x812: v812(0x40) = CONST 
    0x814: v814 = MLOAD v812(0x40)
    0x818: MSTORE v814, v810_0
    0x819: v819(0x20) = CONST 
    0x81b: v81b = ADD v819(0x20), v814
    0x81f: v81f(0x40) = CONST 
    0x821: v821 = MLOAD v81f(0x40)
    0x824: v824 = SUB v81b, v821
    0x826: RETURN v821, v824

}

function revokeAdminStatus(address)() public {
    Begin block 0x827
    prev=[], succ=[0x82f, 0x833]
    =================================
    0x828: v828 = CALLVALUE 
    0x82a: v82a = ISZERO v828
    0x82b: v82b(0x833) = CONST 
    0x82e: JUMPI v82b(0x833), v82a

    Begin block 0x82f
    prev=[0x827], succ=[]
    =================================
    0x82f: v82f(0x0) = CONST 
    0x832: REVERT v82f(0x0), v82f(0x0)

    Begin block 0x833
    prev=[0x827], succ=[0x2f1b]
    =================================
    0x835: v835(0x868) = CONST 
    0x838: v838(0x4) = CONST 
    0x83b: v83b = CALLDATASIZE 
    0x83c: v83c = SUB v83b, v838(0x4)
    0x83e: v83e = ADD v838(0x4), v83c
    0x842: v842 = CALLDATALOAD v838(0x4)
    0x843: v843(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x858: v858 = AND v843(0xffffffffffffffffffffffffffffffffffffffff), v842
    0x85a: v85a(0x20) = CONST 
    0x85c: v85c(0x24) = ADD v85a(0x20), v838(0x4)
    0x864: v864(0x2f1b) = CONST 
    0x867: JUMP v864(0x2f1b)

    Begin block 0x2f1b
    prev=[0x833], succ=[0x2f72, 0x2f76]
    =================================
    0x2f1c: v2f1c = CALLER 
    0x2f1d: v2f1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f32: v2f32 = AND v2f1d(0xffffffffffffffffffffffffffffffffffffffff), v2f1c
    0x2f33: v2f33(0x0) = CONST 
    0x2f37: v2f37 = SLOAD v2f33(0x0)
    0x2f39: v2f39(0x100) = CONST 
    0x2f3c: v2f3c(0x1) = EXP v2f39(0x100), v2f33(0x0)
    0x2f3e: v2f3e = DIV v2f37, v2f3c(0x1)
    0x2f3f: v2f3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f54: v2f54 = AND v2f3f(0xffffffffffffffffffffffffffffffffffffffff), v2f3e
    0x2f55: v2f55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f6a: v2f6a = AND v2f55(0xffffffffffffffffffffffffffffffffffffffff), v2f54
    0x2f6b: v2f6b = EQ v2f6a, v2f32
    0x2f6c: v2f6c = ISZERO v2f6b
    0x2f6d: v2f6d = ISZERO v2f6c
    0x2f6e: v2f6e(0x2f76) = CONST 
    0x2f71: JUMPI v2f6e(0x2f76), v2f6d

    Begin block 0x2f72
    prev=[0x2f1b], succ=[]
    =================================
    0x2f72: v2f72(0x0) = CONST 
    0x2f75: REVERT v2f72(0x0), v2f72(0x0)

    Begin block 0x2f76
    prev=[0x2f1b], succ=[0x868]
    =================================
    0x2f77: v2f77(0x0) = CONST 
    0x2f79: v2f79(0x1) = CONST 
    0x2f7b: v2f7b(0x0) = CONST 
    0x2f7e: v2f7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f93: v2f93 = AND v2f7e(0xffffffffffffffffffffffffffffffffffffffff), v858
    0x2f94: v2f94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fa9: v2fa9 = AND v2f94(0xffffffffffffffffffffffffffffffffffffffff), v2f93
    0x2fab: MSTORE v2f7b(0x0), v2fa9
    0x2fac: v2fac(0x20) = CONST 
    0x2fae: v2fae(0x20) = ADD v2fac(0x20), v2f7b(0x0)
    0x2fb1: MSTORE v2fae(0x20), v2f79(0x1)
    0x2fb2: v2fb2(0x20) = CONST 
    0x2fb4: v2fb4(0x40) = ADD v2fb2(0x20), v2fae(0x20)
    0x2fb5: v2fb5(0x0) = CONST 
    0x2fb7: v2fb7 = SHA3 v2fb5(0x0), v2fb4(0x40)
    0x2fb8: v2fb8(0x0) = CONST 
    0x2fba: v2fba(0x100) = CONST 
    0x2fbd: v2fbd(0x1) = EXP v2fba(0x100), v2fb8(0x0)
    0x2fbf: v2fbf = SLOAD v2fb7
    0x2fc1: v2fc1(0xff) = CONST 
    0x2fc3: v2fc3(0xff) = MUL v2fc1(0xff), v2fbd(0x1)
    0x2fc4: v2fc4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2fc3(0xff)
    0x2fc5: v2fc5 = AND v2fc4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2fbf
    0x2fc8: v2fc8(0x1) = ISZERO v2f77(0x0)
    0x2fc9: v2fc9(0x0) = ISZERO v2fc8(0x1)
    0x2fca: v2fca(0x0) = MUL v2fc9(0x0), v2fbd(0x1)
    0x2fcb: v2fcb = OR v2fca(0x0), v2fc5
    0x2fcd: SSTORE v2fb7, v2fcb
    0x2fd0: JUMP v835(0x868)

    Begin block 0x868
    prev=[0x2f76], succ=[]
    =================================
    0x869: STOP 

}

function 0x96e(v96earg0, v96earg1) private {
    Begin block 0x96e
    prev=[], succ=[0x9c5, 0x9c9]
    =================================
    0x96f: v96f = CALLER 
    0x970: v970(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x985: v985 = AND v970(0xffffffffffffffffffffffffffffffffffffffff), v96f
    0x986: v986(0x0) = CONST 
    0x98a: v98a = SLOAD v986(0x0)
    0x98c: v98c(0x100) = CONST 
    0x98f: v98f(0x1) = EXP v98c(0x100), v986(0x0)
    0x991: v991 = DIV v98a, v98f(0x1)
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a7: v9a7 = AND v992(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9a8: v9a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bd: v9bd = AND v9a8(0xffffffffffffffffffffffffffffffffffffffff), v9a7
    0x9be: v9be = EQ v9bd, v985
    0x9bf: v9bf = ISZERO v9be
    0x9c0: v9c0 = ISZERO v9bf
    0x9c1: v9c1(0x9c9) = CONST 
    0x9c4: JUMPI v9c1(0x9c9), v9c0

    Begin block 0x9c5
    prev=[0x96e], succ=[]
    =================================
    0x9c5: v9c5(0x0) = CONST 
    0x9c8: REVERT v9c5(0x0), v9c5(0x0)

    Begin block 0x9c9
    prev=[0x96e], succ=[0xa8a, 0xa8e]
    =================================
    0x9ca: v9ca(0x2) = CONST 
    0x9cc: v9cc(0x1) = CONST 
    0x9cf: v9cf = SLOAD v9ca(0x2)
    0x9d1: v9d1(0x100) = CONST 
    0x9d4: v9d4(0x100) = EXP v9d1(0x100), v9cc(0x1)
    0x9d6: v9d6 = DIV v9cf, v9d4(0x100)
    0x9d7: v9d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ec: v9ec = AND v9d7(0xffffffffffffffffffffffffffffffffffffffff), v9d6
    0x9ed: v9ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa02: va02 = AND v9ed(0xffffffffffffffffffffffffffffffffffffffff), v9ec
    0xa03: va03(0xa9059cbb) = CONST 
    0xa08: va08 = CALLER 
    0xa0a: va0a(0x40) = CONST 
    0xa0c: va0c = MLOAD va0a(0x40)
    0xa0e: va0e(0xffffffff) = CONST 
    0xa13: va13(0xa9059cbb) = AND va0e(0xffffffff), va03(0xa9059cbb)
    0xa14: va14(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa32: va32(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL va14(0x100000000000000000000000000000000000000000000000000000000), va13(0xa9059cbb)
    0xa34: MSTORE va0c, va32(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xa35: va35(0x4) = CONST 
    0xa37: va37 = ADD va35(0x4), va0c
    0xa3a: va3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4f: va4f = AND va3a(0xffffffffffffffffffffffffffffffffffffffff), va08
    0xa50: va50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa65: va65 = AND va50(0xffffffffffffffffffffffffffffffffffffffff), va4f
    0xa67: MSTORE va37, va65
    0xa68: va68(0x20) = CONST 
    0xa6a: va6a = ADD va68(0x20), va37
    0xa6d: MSTORE va6a, v96earg0
    0xa6e: va6e(0x20) = CONST 
    0xa70: va70 = ADD va6e(0x20), va6a
    0xa75: va75(0x0) = CONST 
    0xa77: va77(0x40) = CONST 
    0xa79: va79 = MLOAD va77(0x40)
    0xa7c: va7c = SUB va70, va79
    0xa7e: va7e(0x0) = CONST 
    0xa82: va82 = EXTCODESIZE va02
    0xa83: va83 = ISZERO va82
    0xa85: va85 = ISZERO va83
    0xa86: va86(0xa8e) = CONST 
    0xa89: JUMPI va86(0xa8e), va85

    Begin block 0xa8a
    prev=[0x9c9], succ=[]
    =================================
    0xa8a: va8a(0x0) = CONST 
    0xa8d: REVERT va8a(0x0), va8a(0x0)

    Begin block 0xa8e
    prev=[0x9c9], succ=[0xa99, 0xaa2]
    =================================
    0xa90: va90 = GAS 
    0xa91: va91 = CALL va90, va02, va7e(0x0), va79, va7c, va79, va75(0x0)
    0xa92: va92 = ISZERO va91
    0xa94: va94 = ISZERO va92
    0xa95: va95(0xaa2) = CONST 
    0xa98: JUMPI va95(0xaa2), va94

    Begin block 0xa99
    prev=[0xa8e], succ=[]
    =================================
    0xa99: va99 = RETURNDATASIZE 
    0xa9a: va9a(0x0) = CONST 
    0xa9d: RETURNDATACOPY va9a(0x0), va9a(0x0), va99
    0xa9e: va9e = RETURNDATASIZE 
    0xa9f: va9f(0x0) = CONST 
    0xaa1: REVERT va9f(0x0), va9e

    Begin block 0xaa2
    prev=[0xa8e], succ=[]
    =================================
    0xaa8: RETURNPRIVATE v96earg1

}

function 0xaa9(vaa9arg0, vaa9arg1) private {
    Begin block 0xaa9
    prev=[], succ=[0xb00, 0xb04]
    =================================
    0xaaa: vaaa = CALLER 
    0xaab: vaab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac0: vac0 = AND vaab(0xffffffffffffffffffffffffffffffffffffffff), vaaa
    0xac1: vac1(0x0) = CONST 
    0xac5: vac5 = SLOAD vac1(0x0)
    0xac7: vac7(0x100) = CONST 
    0xaca: vaca(0x1) = EXP vac7(0x100), vac1(0x0)
    0xacc: vacc = DIV vac5, vaca(0x1)
    0xacd: vacd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae2: vae2 = AND vacd(0xffffffffffffffffffffffffffffffffffffffff), vacc
    0xae3: vae3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf8: vaf8 = AND vae3(0xffffffffffffffffffffffffffffffffffffffff), vae2
    0xaf9: vaf9 = EQ vaf8, vac0
    0xafa: vafa = ISZERO vaf9
    0xafb: vafb = ISZERO vafa
    0xafc: vafc(0xb04) = CONST 
    0xaff: JUMPI vafc(0xb04), vafb

    Begin block 0xb00
    prev=[0xaa9], succ=[]
    =================================
    0xb00: vb00(0x0) = CONST 
    0xb03: REVERT vb00(0x0), vb00(0x0)

    Begin block 0xb04
    prev=[0xaa9], succ=[0x2fd1]
    =================================
    0xb05: vb05(0xb0d) = CONST 
    0xb09: vb09(0x2fd1) = CONST 
    0xb0c: JUMP vb09(0x2fd1)

    Begin block 0x2fd1
    prev=[0xb04], succ=[0xb0d]
    =================================
    0x2fd2: v2fd2(0x1) = CONST 
    0x2fd5: v2fd5(0x0) = CONST 
    0x2fd8: v2fd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fed: v2fed = AND v2fd8(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0x2fee: v2fee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3003: v3003 = AND v2fee(0xffffffffffffffffffffffffffffffffffffffff), v2fed
    0x3005: MSTORE v2fd5(0x0), v3003
    0x3006: v3006(0x20) = CONST 
    0x3008: v3008(0x20) = ADD v3006(0x20), v2fd5(0x0)
    0x300b: MSTORE v3008(0x20), v2fd2(0x1)
    0x300c: v300c(0x20) = CONST 
    0x300e: v300e(0x40) = ADD v300c(0x20), v3008(0x20)
    0x300f: v300f(0x0) = CONST 
    0x3011: v3011 = SHA3 v300f(0x0), v300e(0x40)
    0x3012: v3012(0x0) = CONST 
    0x3014: v3014(0x100) = CONST 
    0x3017: v3017(0x1) = EXP v3014(0x100), v3012(0x0)
    0x3019: v3019 = SLOAD v3011
    0x301b: v301b(0xff) = CONST 
    0x301d: v301d(0xff) = MUL v301b(0xff), v3017(0x1)
    0x301e: v301e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v301d(0xff)
    0x301f: v301f = AND v301e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3019
    0x3022: v3022(0x0) = ISZERO v2fd2(0x1)
    0x3023: v3023(0x1) = ISZERO v3022(0x0)
    0x3024: v3024(0x1) = MUL v3023(0x1), v3017(0x1)
    0x3025: v3025 = OR v3024(0x1), v301f
    0x3027: SSTORE v3011, v3025
    0x302a: JUMP vb05(0xb0d)

    Begin block 0xb0d
    prev=[0x2fd1], succ=[]
    =================================
    0xb0f: RETURNPRIVATE vaa9arg1

}

function 0xb10(vb10arg0, vb10arg1) private {
    Begin block 0xb10
    prev=[], succ=[0xb67, 0xb6b]
    =================================
    0xb11: vb11 = CALLER 
    0xb12: vb12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb27: vb27 = AND vb12(0xffffffffffffffffffffffffffffffffffffffff), vb11
    0xb28: vb28(0x0) = CONST 
    0xb2c: vb2c = SLOAD vb28(0x0)
    0xb2e: vb2e(0x100) = CONST 
    0xb31: vb31(0x1) = EXP vb2e(0x100), vb28(0x0)
    0xb33: vb33 = DIV vb2c, vb31(0x1)
    0xb34: vb34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb49: vb49 = AND vb34(0xffffffffffffffffffffffffffffffffffffffff), vb33
    0xb4a: vb4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5f: vb5f = AND vb4a(0xffffffffffffffffffffffffffffffffffffffff), vb49
    0xb60: vb60 = EQ vb5f, vb27
    0xb61: vb61 = ISZERO vb60
    0xb62: vb62 = ISZERO vb61
    0xb63: vb63(0xb6b) = CONST 
    0xb66: JUMPI vb63(0xb6b), vb62

    Begin block 0xb67
    prev=[0xb10], succ=[]
    =================================
    0xb67: vb67(0x0) = CONST 
    0xb6a: REVERT vb67(0x0), vb67(0x0)

    Begin block 0xb6b
    prev=[0xb10], succ=[0xba8, 0xbb1]
    =================================
    0xb6c: vb6c = CALLER 
    0xb6d: vb6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb82: vb82 = AND vb6d(0xffffffffffffffffffffffffffffffffffffffff), vb6c
    0xb83: vb83(0x8fc) = CONST 
    0xb89: vb89 = ISZERO vb10arg0
    0xb8a: vb8a = MUL vb89, vb83(0x8fc)
    0xb8c: vb8c(0x40) = CONST 
    0xb8e: vb8e = MLOAD vb8c(0x40)
    0xb8f: vb8f(0x0) = CONST 
    0xb91: vb91(0x40) = CONST 
    0xb93: vb93 = MLOAD vb91(0x40)
    0xb96: vb96 = SUB vb8e, vb93
    0xb9b: vb9b = CALL vb8a, vb82, vb10arg0, vb93, vb96, vb93, vb8f(0x0)
    0xba1: vba1 = ISZERO vb9b
    0xba3: vba3 = ISZERO vba1
    0xba4: vba4(0xbb1) = CONST 
    0xba7: JUMPI vba4(0xbb1), vba3

    Begin block 0xba8
    prev=[0xb6b], succ=[]
    =================================
    0xba8: vba8 = RETURNDATASIZE 
    0xba9: vba9(0x0) = CONST 
    0xbac: RETURNDATACOPY vba9(0x0), vba9(0x0), vba8
    0xbad: vbad = RETURNDATASIZE 
    0xbae: vbae(0x0) = CONST 
    0xbb0: REVERT vbae(0x0), vbad

    Begin block 0xbb1
    prev=[0xb6b], succ=[]
    =================================
    0xbb4: RETURNPRIVATE vb10arg1

}

function 0xc21(vc21arg0, vc21arg1, vc21arg2, vc21arg3) private {
    Begin block 0xc21
    prev=[], succ=[0xd1a, 0xd1e]
    =================================
    0xc22: vc22(0x0) = CONST 
    0xc24: vc24(0x3) = CONST 
    0xc26: vc26(0x0) = CONST 
    0xc29: vc29 = SLOAD vc24(0x3)
    0xc2b: vc2b(0x100) = CONST 
    0xc2e: vc2e(0x1) = EXP vc2b(0x100), vc26(0x0)
    0xc30: vc30 = DIV vc29, vc2e(0x1)
    0xc31: vc31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc46: vc46 = AND vc31(0xffffffffffffffffffffffffffffffffffffffff), vc30
    0xc47: vc47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5c: vc5c = AND vc47(0xffffffffffffffffffffffffffffffffffffffff), vc46
    0xc5d: vc5d(0x49f9b0f7) = CONST 
    0xc62: vc62(0x2) = CONST 
    0xc64: vc64(0x1) = CONST 
    0xc67: vc67 = SLOAD vc62(0x2)
    0xc69: vc69(0x100) = CONST 
    0xc6c: vc6c(0x100) = EXP vc69(0x100), vc64(0x1)
    0xc6e: vc6e = DIV vc67, vc6c(0x100)
    0xc6f: vc6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc84: vc84 = AND vc6f(0xffffffffffffffffffffffffffffffffffffffff), vc6e
    0xc85: vc85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9a: vc9a = AND vc85(0xffffffffffffffffffffffffffffffffffffffff), vc84
    0xc9b: vc9b(0x70a08231) = CONST 
    0xca0: vca0 = ADDRESS 
    0xca1: vca1(0x40) = CONST 
    0xca3: vca3 = MLOAD vca1(0x40)
    0xca5: vca5(0xffffffff) = CONST 
    0xcaa: vcaa(0x70a08231) = AND vca5(0xffffffff), vc9b(0x70a08231)
    0xcab: vcab(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcc9: vcc9(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vcab(0x100000000000000000000000000000000000000000000000000000000), vcaa(0x70a08231)
    0xccb: MSTORE vca3, vcc9(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xccc: vccc(0x4) = CONST 
    0xcce: vcce = ADD vccc(0x4), vca3
    0xcd1: vcd1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce6: vce6 = AND vcd1(0xffffffffffffffffffffffffffffffffffffffff), vca0
    0xce7: vce7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfc: vcfc = AND vce7(0xffffffffffffffffffffffffffffffffffffffff), vce6
    0xcfe: MSTORE vcce, vcfc
    0xcff: vcff(0x20) = CONST 
    0xd01: vd01 = ADD vcff(0x20), vcce
    0xd05: vd05(0x20) = CONST 
    0xd07: vd07(0x40) = CONST 
    0xd09: vd09 = MLOAD vd07(0x40)
    0xd0c: vd0c = SUB vd01, vd09
    0xd0e: vd0e(0x0) = CONST 
    0xd12: vd12 = EXTCODESIZE vc9a
    0xd13: vd13 = ISZERO vd12
    0xd15: vd15 = ISZERO vd13
    0xd16: vd16(0xd1e) = CONST 
    0xd19: JUMPI vd16(0xd1e), vd15

    Begin block 0xd1a
    prev=[0xc21], succ=[]
    =================================
    0xd1a: vd1a(0x0) = CONST 
    0xd1d: REVERT vd1a(0x0), vd1a(0x0)

    Begin block 0xd1e
    prev=[0xc21], succ=[0xd29, 0xd32]
    =================================
    0xd20: vd20 = GAS 
    0xd21: vd21 = CALL vd20, vc9a, vd0e(0x0), vd09, vd0c, vd09, vd05(0x20)
    0xd22: vd22 = ISZERO vd21
    0xd24: vd24 = ISZERO vd22
    0xd25: vd25(0xd32) = CONST 
    0xd28: JUMPI vd25(0xd32), vd24

    Begin block 0xd29
    prev=[0xd1e], succ=[]
    =================================
    0xd29: vd29 = RETURNDATASIZE 
    0xd2a: vd2a(0x0) = CONST 
    0xd2d: RETURNDATACOPY vd2a(0x0), vd2a(0x0), vd29
    0xd2e: vd2e = RETURNDATASIZE 
    0xd2f: vd2f(0x0) = CONST 
    0xd31: REVERT vd2f(0x0), vd2e

    Begin block 0xd32
    prev=[0xd1e], succ=[0xd44, 0xd48]
    =================================
    0xd37: vd37(0x40) = CONST 
    0xd39: vd39 = MLOAD vd37(0x40)
    0xd3a: vd3a = RETURNDATASIZE 
    0xd3b: vd3b(0x20) = CONST 
    0xd3e: vd3e = LT vd3a, vd3b(0x20)
    0xd3f: vd3f = ISZERO vd3e
    0xd40: vd40(0xd48) = CONST 
    0xd43: JUMPI vd40(0xd48), vd3f

    Begin block 0xd44
    prev=[0xd32], succ=[]
    =================================
    0xd44: vd44(0x0) = CONST 
    0xd47: REVERT vd44(0x0), vd44(0x0)

    Begin block 0xd48
    prev=[0xd32], succ=[0xdf4, 0xdf8]
    =================================
    0xd4a: vd4a = ADD vd39, vd3a
    0xd4e: vd4e = MLOAD vd39
    0xd50: vd50(0x20) = CONST 
    0xd52: vd52 = ADD vd50(0x20), vd39
    0xd5a: vd5a(0x3) = CONST 
    0xd5c: vd5c(0x1c) = CONST 
    0xd5f: vd5f = SLOAD vd5a(0x3)
    0xd61: vd61(0x100) = CONST 
    0xd64: vd64(0x100000000000000000000000000000000000000000000000000000000) = EXP vd61(0x100), vd5c(0x1c)
    0xd66: vd66 = DIV vd5f, vd64(0x100000000000000000000000000000000000000000000000000000000)
    0xd67: vd67(0xffffffff) = CONST 
    0xd6c: vd6c = AND vd67(0xffffffff), vd66
    0xd6d: vd6d(0xffffffff) = CONST 
    0xd72: vd72 = AND vd6d(0xffffffff), vd6c
    0xd73: vd73(0x2) = CONST 
    0xd75: vd75(0x1) = CONST 
    0xd78: vd78 = SLOAD vd73(0x2)
    0xd7a: vd7a(0x100) = CONST 
    0xd7d: vd7d(0x100) = EXP vd7a(0x100), vd75(0x1)
    0xd7f: vd7f = DIV vd78, vd7d(0x100)
    0xd80: vd80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd95: vd95 = AND vd80(0xffffffffffffffffffffffffffffffffffffffff), vd7f
    0xd96: vd96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdab: vdab = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd95
    0xdac: vdac(0x18160ddd) = CONST 
    0xdb1: vdb1(0x40) = CONST 
    0xdb3: vdb3 = MLOAD vdb1(0x40)
    0xdb5: vdb5(0xffffffff) = CONST 
    0xdba: vdba(0x18160ddd) = AND vdb5(0xffffffff), vdac(0x18160ddd)
    0xdbb: vdbb(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xdd9: vdd9(0x18160ddd00000000000000000000000000000000000000000000000000000000) = MUL vdbb(0x100000000000000000000000000000000000000000000000000000000), vdba(0x18160ddd)
    0xddb: MSTORE vdb3, vdd9(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0xddc: vddc(0x4) = CONST 
    0xdde: vdde = ADD vddc(0x4), vdb3
    0xddf: vddf(0x20) = CONST 
    0xde1: vde1(0x40) = CONST 
    0xde3: vde3 = MLOAD vde1(0x40)
    0xde6: vde6 = SUB vdde, vde3
    0xde8: vde8(0x0) = CONST 
    0xdec: vdec = EXTCODESIZE vdab
    0xded: vded = ISZERO vdec
    0xdef: vdef = ISZERO vded
    0xdf0: vdf0(0xdf8) = CONST 
    0xdf3: JUMPI vdf0(0xdf8), vdef

    Begin block 0xdf4
    prev=[0xd48], succ=[]
    =================================
    0xdf4: vdf4(0x0) = CONST 
    0xdf7: REVERT vdf4(0x0), vdf4(0x0)

    Begin block 0xdf8
    prev=[0xd48], succ=[0xe03, 0xe0c]
    =================================
    0xdfa: vdfa = GAS 
    0xdfb: vdfb = CALL vdfa, vdab, vde8(0x0), vde3, vde6, vde3, vddf(0x20)
    0xdfc: vdfc = ISZERO vdfb
    0xdfe: vdfe = ISZERO vdfc
    0xdff: vdff(0xe0c) = CONST 
    0xe02: JUMPI vdff(0xe0c), vdfe

    Begin block 0xe03
    prev=[0xdf8], succ=[]
    =================================
    0xe03: ve03 = RETURNDATASIZE 
    0xe04: ve04(0x0) = CONST 
    0xe07: RETURNDATACOPY ve04(0x0), ve04(0x0), ve03
    0xe08: ve08 = RETURNDATASIZE 
    0xe09: ve09(0x0) = CONST 
    0xe0b: REVERT ve09(0x0), ve08

    Begin block 0xe0c
    prev=[0xdf8], succ=[0xe1e, 0xe22]
    =================================
    0xe11: ve11(0x40) = CONST 
    0xe13: ve13 = MLOAD ve11(0x40)
    0xe14: ve14 = RETURNDATASIZE 
    0xe15: ve15(0x20) = CONST 
    0xe18: ve18 = LT ve14, ve15(0x20)
    0xe19: ve19 = ISZERO ve18
    0xe1a: ve1a(0xe22) = CONST 
    0xe1d: JUMPI ve1a(0xe22), ve19

    Begin block 0xe1e
    prev=[0xe0c], succ=[]
    =================================
    0xe1e: ve1e(0x0) = CONST 
    0xe21: REVERT ve1e(0x0), ve1e(0x0)

    Begin block 0xe22
    prev=[0xe0c], succ=[0xe3b, 0xe3c]
    =================================
    0xe24: ve24 = ADD ve13, ve14
    0xe28: ve28 = MLOAD ve13
    0xe2a: ve2a(0x20) = CONST 
    0xe2c: ve2c = ADD ve2a(0x20), ve13
    0xe35: ve35 = ISZERO vd72
    0xe36: ve36 = ISZERO ve35
    0xe37: ve37(0xe3c) = CONST 
    0xe3a: JUMPI ve37(0xe3c), ve36

    Begin block 0xe3b
    prev=[0xe22], succ=[]
    =================================
    0xe3b: THROW 

    Begin block 0xe3c
    prev=[0xe22], succ=[0xedd, 0xee1]
    =================================
    0xe3d: ve3d = DIV ve28, vd72
    0xe3e: ve3e = SUB ve3d, vd4e
    0xe3f: ve3f(0x5) = CONST 
    0xe41: ve41 = SLOAD ve3f(0x5)
    0xe42: ve42 = ADDRESS 
    0xe43: ve43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe58: ve58 = AND ve43(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe59: ve59 = BALANCE ve58
    0xe5a: ve5a = ADD ve59, ve41
    0xe5b: ve5b(0x3) = CONST 
    0xe5d: ve5d(0x14) = CONST 
    0xe60: ve60 = SLOAD ve5b(0x3)
    0xe62: ve62(0x100) = CONST 
    0xe65: ve65(0x10000000000000000000000000000000000000000) = EXP ve62(0x100), ve5d(0x14)
    0xe67: ve67 = DIV ve60, ve65(0x10000000000000000000000000000000000000000)
    0xe68: ve68(0xffffffff) = CONST 
    0xe6d: ve6d = AND ve68(0xffffffff), ve67
    0xe6f: ve6f(0x40) = CONST 
    0xe71: ve71 = MLOAD ve6f(0x40)
    0xe73: ve73(0xffffffff) = CONST 
    0xe78: ve78 = AND ve73(0xffffffff), vc5d(0x49f9b0f7)
    0xe79: ve79(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xe97: ve97 = MUL ve79(0x100000000000000000000000000000000000000000000000000000000), ve78
    0xe99: MSTORE ve71, ve97
    0xe9a: ve9a(0x4) = CONST 
    0xe9c: ve9c = ADD ve9a(0x4), ve71
    0xea0: MSTORE ve9c, ve3e
    0xea1: vea1(0x20) = CONST 
    0xea3: vea3 = ADD vea1(0x20), ve9c
    0xea6: MSTORE vea3, ve5a
    0xea7: vea7(0x20) = CONST 
    0xea9: vea9 = ADD vea7(0x20), vea3
    0xeab: veab(0xffffffff) = CONST 
    0xeb0: veb0 = AND veab(0xffffffff), ve6d
    0xeb1: veb1(0xffffffff) = CONST 
    0xeb6: veb6 = AND veb1(0xffffffff), veb0
    0xeb8: MSTORE vea9, veb6
    0xeb9: veb9(0x20) = CONST 
    0xebb: vebb = ADD veb9(0x20), vea9
    0xebe: MSTORE vebb, vc21arg2
    0xebf: vebf(0x20) = CONST 
    0xec1: vec1 = ADD vebf(0x20), vebb
    0xec8: vec8(0x20) = CONST 
    0xeca: veca(0x40) = CONST 
    0xecc: vecc = MLOAD veca(0x40)
    0xecf: vecf = SUB vec1, vecc
    0xed1: ved1(0x0) = CONST 
    0xed5: ved5 = EXTCODESIZE vc5c
    0xed6: ved6 = ISZERO ved5
    0xed8: ved8 = ISZERO ved6
    0xed9: ved9(0xee1) = CONST 
    0xedc: JUMPI ved9(0xee1), ved8

    Begin block 0xedd
    prev=[0xe3c], succ=[]
    =================================
    0xedd: vedd(0x0) = CONST 
    0xee0: REVERT vedd(0x0), vedd(0x0)

    Begin block 0xee1
    prev=[0xe3c], succ=[0xeec, 0xef5]
    =================================
    0xee3: vee3 = GAS 
    0xee4: vee4 = CALL vee3, vc5c, ved1(0x0), vecc, vecf, vecc, vec8(0x20)
    0xee5: vee5 = ISZERO vee4
    0xee7: vee7 = ISZERO vee5
    0xee8: vee8(0xef5) = CONST 
    0xeeb: JUMPI vee8(0xef5), vee7

    Begin block 0xeec
    prev=[0xee1], succ=[]
    =================================
    0xeec: veec = RETURNDATASIZE 
    0xeed: veed(0x0) = CONST 
    0xef0: RETURNDATACOPY veed(0x0), veed(0x0), veec
    0xef1: vef1 = RETURNDATASIZE 
    0xef2: vef2(0x0) = CONST 
    0xef4: REVERT vef2(0x0), vef1

    Begin block 0xef5
    prev=[0xee1], succ=[0xf07, 0xf0b]
    =================================
    0xefa: vefa(0x40) = CONST 
    0xefc: vefc = MLOAD vefa(0x40)
    0xefd: vefd = RETURNDATASIZE 
    0xefe: vefe(0x20) = CONST 
    0xf01: vf01 = LT vefd, vefe(0x20)
    0xf02: vf02 = ISZERO vf01
    0xf03: vf03(0xf0b) = CONST 
    0xf06: JUMPI vf03(0xf0b), vf02

    Begin block 0xf07
    prev=[0xef5], succ=[]
    =================================
    0xf07: vf07(0x0) = CONST 
    0xf0a: REVERT vf07(0x0), vf07(0x0)

    Begin block 0xf0b
    prev=[0xef5], succ=[0xf45, 0xf46]
    =================================
    0xf0d: vf0d = ADD vefc, vefd
    0xf11: vf11 = MLOAD vefc
    0xf13: vf13(0x20) = CONST 
    0xf15: vf15 = ADD vf13(0x20), vefc
    0xf1f: vf1f(0xf4240) = CONST 
    0xf23: vf23(0x3) = CONST 
    0xf25: vf25(0x18) = CONST 
    0xf28: vf28 = SLOAD vf23(0x3)
    0xf2a: vf2a(0x100) = CONST 
    0xf2d: vf2d(0x1000000000000000000000000000000000000000000000000) = EXP vf2a(0x100), vf25(0x18)
    0xf2f: vf2f = DIV vf28, vf2d(0x1000000000000000000000000000000000000000000000000)
    0xf30: vf30(0xffffffff) = CONST 
    0xf35: vf35 = AND vf30(0xffffffff), vf2f
    0xf36: vf36(0xffffffff) = CONST 
    0xf3b: vf3b = AND vf36(0xffffffff), vf35
    0xf3d: vf3d = MUL vf11, vf3b
    0xf3f: vf3f(0x0) = ISZERO vf1f(0xf4240)
    0xf40: vf40(0x1) = ISZERO vf3f(0x0)
    0xf41: vf41(0xf46) = CONST 
    0xf44: JUMPI vf41(0xf46), vf40(0x1)

    Begin block 0xf45
    prev=[0xf0b], succ=[]
    =================================
    0xf45: THROW 

    Begin block 0xf46
    prev=[0xf0b], succ=[0xf62, 0xf66]
    =================================
    0xf47: vf47 = DIV vf3d, vf1f(0xf4240)
    0xf49: vf49 = SUB vf11, vf47
    0xf4c: vf4c(0x2) = CONST 
    0xf4e: vf4e(0x0) = CONST 
    0xf51: vf51 = SLOAD vf4c(0x2)
    0xf53: vf53(0x100) = CONST 
    0xf56: vf56(0x1) = EXP vf53(0x100), vf4e(0x0)
    0xf58: vf58 = DIV vf51, vf56(0x1)
    0xf59: vf59(0xff) = CONST 
    0xf5b: vf5b = AND vf59(0xff), vf58
    0xf5c: vf5c = ISZERO vf5b
    0xf5d: vf5d = ISZERO vf5c
    0xf5e: vf5e(0xf66) = CONST 
    0xf61: JUMPI vf5e(0xf66), vf5d

    Begin block 0xf62
    prev=[0xf46], succ=[]
    =================================
    0xf62: vf62(0x0) = CONST 
    0xf65: REVERT vf62(0x0), vf62(0x0)

    Begin block 0xf66
    prev=[0xf46], succ=[0xf71, 0xf75]
    =================================
    0xf69: vf69 = LT vf49, vc21arg1
    0xf6a: vf6a = ISZERO vf69
    0xf6b: vf6b = ISZERO vf6a
    0xf6c: vf6c = ISZERO vf6b
    0xf6d: vf6d(0xf75) = CONST 
    0xf70: JUMPI vf6d(0xf75), vf6c

    Begin block 0xf71
    prev=[0xf66], succ=[]
    =================================
    0xf71: vf71(0x0) = CONST 
    0xf74: REVERT vf71(0x0), vf71(0x0)

    Begin block 0xf75
    prev=[0xf66], succ=[0xf97, 0xf9b]
    =================================
    0xf76: vf76 = ADDRESS 
    0xf77: vf77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8c: vf8c = AND vf77(0xffffffffffffffffffffffffffffffffffffffff), vf76
    0xf8d: vf8d = BALANCE vf8c
    0xf8f: vf8f = GT vf49, vf8d
    0xf90: vf90 = ISZERO vf8f
    0xf91: vf91 = ISZERO vf90
    0xf92: vf92 = ISZERO vf91
    0xf93: vf93(0xf9b) = CONST 
    0xf96: JUMPI vf93(0xf9b), vf92

    Begin block 0xf97
    prev=[0xf75], succ=[]
    =================================
    0xf97: vf97(0x0) = CONST 
    0xf9a: REVERT vf97(0x0), vf97(0x0)

    Begin block 0xf9b
    prev=[0xf75], succ=[0x1090, 0x1094]
    =================================
    0xf9c: vf9c(0x2) = CONST 
    0xf9e: vf9e(0x1) = CONST 
    0xfa1: vfa1 = SLOAD vf9c(0x2)
    0xfa3: vfa3(0x100) = CONST 
    0xfa6: vfa6(0x100) = EXP vfa3(0x100), vf9e(0x1)
    0xfa8: vfa8 = DIV vfa1, vfa6(0x100)
    0xfa9: vfa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbe: vfbe = AND vfa9(0xffffffffffffffffffffffffffffffffffffffff), vfa8
    0xfbf: vfbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd4: vfd4 = AND vfbf(0xffffffffffffffffffffffffffffffffffffffff), vfbe
    0xfd5: vfd5(0x23b872dd) = CONST 
    0xfdb: vfdb = ADDRESS 
    0xfdd: vfdd(0x40) = CONST 
    0xfdf: vfdf = MLOAD vfdd(0x40)
    0xfe1: vfe1(0xffffffff) = CONST 
    0xfe6: vfe6(0x23b872dd) = AND vfe1(0xffffffff), vfd5(0x23b872dd)
    0xfe7: vfe7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1005: v1005(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL vfe7(0x100000000000000000000000000000000000000000000000000000000), vfe6(0x23b872dd)
    0x1007: MSTORE vfdf, v1005(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x1008: v1008(0x4) = CONST 
    0x100a: v100a = ADD v1008(0x4), vfdf
    0x100d: v100d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1022: v1022 = AND v100d(0xffffffffffffffffffffffffffffffffffffffff), vc21arg0
    0x1023: v1023(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1038: v1038 = AND v1023(0xffffffffffffffffffffffffffffffffffffffff), v1022
    0x103a: MSTORE v100a, v1038
    0x103b: v103b(0x20) = CONST 
    0x103d: v103d = ADD v103b(0x20), v100a
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1054: v1054 = AND v103f(0xffffffffffffffffffffffffffffffffffffffff), vfdb
    0x1055: v1055(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106a: v106a = AND v1055(0xffffffffffffffffffffffffffffffffffffffff), v1054
    0x106c: MSTORE v103d, v106a
    0x106d: v106d(0x20) = CONST 
    0x106f: v106f = ADD v106d(0x20), v103d
    0x1072: MSTORE v106f, vc21arg2
    0x1073: v1073(0x20) = CONST 
    0x1075: v1075 = ADD v1073(0x20), v106f
    0x107b: v107b(0x20) = CONST 
    0x107d: v107d(0x40) = CONST 
    0x107f: v107f = MLOAD v107d(0x40)
    0x1082: v1082 = SUB v1075, v107f
    0x1084: v1084(0x0) = CONST 
    0x1088: v1088 = EXTCODESIZE vfd4
    0x1089: v1089 = ISZERO v1088
    0x108b: v108b = ISZERO v1089
    0x108c: v108c(0x1094) = CONST 
    0x108f: JUMPI v108c(0x1094), v108b

    Begin block 0x1090
    prev=[0xf9b], succ=[]
    =================================
    0x1090: v1090(0x0) = CONST 
    0x1093: REVERT v1090(0x0), v1090(0x0)

    Begin block 0x1094
    prev=[0xf9b], succ=[0x109f, 0x10a8]
    =================================
    0x1096: v1096 = GAS 
    0x1097: v1097 = CALL v1096, vfd4, v1084(0x0), v107f, v1082, v107f, v107b(0x20)
    0x1098: v1098 = ISZERO v1097
    0x109a: v109a = ISZERO v1098
    0x109b: v109b(0x10a8) = CONST 
    0x109e: JUMPI v109b(0x10a8), v109a

    Begin block 0x109f
    prev=[0x1094], succ=[]
    =================================
    0x109f: v109f = RETURNDATASIZE 
    0x10a0: v10a0(0x0) = CONST 
    0x10a3: RETURNDATACOPY v10a0(0x0), v10a0(0x0), v109f
    0x10a4: v10a4 = RETURNDATASIZE 
    0x10a5: v10a5(0x0) = CONST 
    0x10a7: REVERT v10a5(0x0), v10a4

    Begin block 0x10a8
    prev=[0x1094], succ=[0x10ba, 0x10be]
    =================================
    0x10ad: v10ad(0x40) = CONST 
    0x10af: v10af = MLOAD v10ad(0x40)
    0x10b0: v10b0 = RETURNDATASIZE 
    0x10b1: v10b1(0x20) = CONST 
    0x10b4: v10b4 = LT v10b0, v10b1(0x20)
    0x10b5: v10b5 = ISZERO v10b4
    0x10b6: v10b6(0x10be) = CONST 
    0x10b9: JUMPI v10b6(0x10be), v10b5

    Begin block 0x10ba
    prev=[0x10a8], succ=[]
    =================================
    0x10ba: v10ba(0x0) = CONST 
    0x10bd: REVERT v10ba(0x0), v10ba(0x0)

    Begin block 0x10be
    prev=[0x10a8], succ=[0x10d6, 0x10da]
    =================================
    0x10c0: v10c0 = ADD v10af, v10b0
    0x10c4: v10c4 = MLOAD v10af
    0x10c6: v10c6(0x20) = CONST 
    0x10c8: v10c8 = ADD v10c6(0x20), v10af
    0x10d0: v10d0 = ISZERO v10c4
    0x10d1: v10d1 = ISZERO v10d0
    0x10d2: v10d2(0x10da) = CONST 
    0x10d5: JUMPI v10d2(0x10da), v10d1

    Begin block 0x10d6
    prev=[0x10be], succ=[]
    =================================
    0x10d6: v10d6(0x0) = CONST 
    0x10d9: REVERT v10d6(0x0), v10d6(0x0)

    Begin block 0x10da
    prev=[0x10be], succ=[0x1101, 0x1102]
    =================================
    0x10db: v10db(0xf4240) = CONST 
    0x10df: v10df(0x3) = CONST 
    0x10e1: v10e1(0x18) = CONST 
    0x10e4: v10e4 = SLOAD v10df(0x3)
    0x10e6: v10e6(0x100) = CONST 
    0x10e9: v10e9(0x1000000000000000000000000000000000000000000000000) = EXP v10e6(0x100), v10e1(0x18)
    0x10eb: v10eb = DIV v10e4, v10e9(0x1000000000000000000000000000000000000000000000000)
    0x10ec: v10ec(0xffffffff) = CONST 
    0x10f1: v10f1 = AND v10ec(0xffffffff), v10eb
    0x10f2: v10f2(0xffffffff) = CONST 
    0x10f7: v10f7 = AND v10f2(0xffffffff), v10f1
    0x10f9: v10f9 = MUL vf49, v10f7
    0x10fb: v10fb(0x0) = ISZERO v10db(0xf4240)
    0x10fc: v10fc(0x1) = ISZERO v10fb(0x0)
    0x10fd: v10fd(0x1102) = CONST 
    0x1100: JUMPI v10fd(0x1102), v10fc(0x1)

    Begin block 0x1101
    prev=[0x10da], succ=[]
    =================================
    0x1101: THROW 

    Begin block 0x1102
    prev=[0x10da], succ=[0x11a5, 0x11ae]
    =================================
    0x1103: v1103 = DIV v10f9, v10db(0xf4240)
    0x1104: v1104(0x4) = CONST 
    0x1106: v1106(0x0) = CONST 
    0x110a: v110a = SLOAD v1104(0x4)
    0x110b: v110b = ADD v110a, v1103
    0x1111: SSTORE v1104(0x4), v110b
    0x1114: v1114(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1129: v1129 = AND v1114(0xffffffffffffffffffffffffffffffffffffffff), vc21arg0
    0x112a: v112a(0xed7a144fad14804d5c249145e3e0e2b63a9eb455b76aee5bc92d711e9bba3e4a) = CONST 
    0x114d: v114d(0x40) = CONST 
    0x114f: v114f = MLOAD v114d(0x40)
    0x1153: MSTORE v114f, vc21arg2
    0x1154: v1154(0x20) = CONST 
    0x1156: v1156 = ADD v1154(0x20), v114f
    0x1159: MSTORE v1156, vf49
    0x115a: v115a(0x20) = CONST 
    0x115c: v115c = ADD v115a(0x20), v1156
    0x1161: v1161(0x40) = CONST 
    0x1163: v1163 = MLOAD v1161(0x40)
    0x1166: v1166 = SUB v115c, v1163
    0x1168: LOG2 v1163, v1166, v112a(0xed7a144fad14804d5c249145e3e0e2b63a9eb455b76aee5bc92d711e9bba3e4a), v1129
    0x116a: v116a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117f: v117f = AND v116a(0xffffffffffffffffffffffffffffffffffffffff), vc21arg0
    0x1180: v1180(0x8fc) = CONST 
    0x1186: v1186 = ISZERO vf49
    0x1187: v1187 = MUL v1186, v1180(0x8fc)
    0x1189: v1189(0x40) = CONST 
    0x118b: v118b = MLOAD v1189(0x40)
    0x118c: v118c(0x0) = CONST 
    0x118e: v118e(0x40) = CONST 
    0x1190: v1190 = MLOAD v118e(0x40)
    0x1193: v1193 = SUB v118b, v1190
    0x1198: v1198 = CALL v1187, v117f, vf49, v1190, v1193, v1190, v118c(0x0)
    0x119e: v119e = ISZERO v1198
    0x11a0: v11a0 = ISZERO v119e
    0x11a1: v11a1(0x11ae) = CONST 
    0x11a4: JUMPI v11a1(0x11ae), v11a0

    Begin block 0x11a5
    prev=[0x1102], succ=[]
    =================================
    0x11a5: v11a5 = RETURNDATASIZE 
    0x11a6: v11a6(0x0) = CONST 
    0x11a9: RETURNDATACOPY v11a6(0x0), v11a6(0x0), v11a5
    0x11aa: v11aa = RETURNDATASIZE 
    0x11ab: v11ab(0x0) = CONST 
    0x11ad: REVERT v11ab(0x0), v11aa

    Begin block 0x11ae
    prev=[0x1102], succ=[]
    =================================
    0x11b4: RETURNPRIVATE vc21arg3

}

