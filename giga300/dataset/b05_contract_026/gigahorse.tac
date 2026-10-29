// ---- Gigahorse recovered facts ----
// Contract: b05_contract_026
// Public functions (18):
//   balanceOf(address)  [0x70a08231]
//   fallback()  [0x00000000]
//   get1(uint256)  [0x9c117f0f]
//   get2(uint256)  [0x31184dc3]
//   get3(uint256)  [0xed09d19a]
//   hodlFor1y()  [0x46205ac3]
//   hodlFor2y()  [0x3618b290]
//   hodlFor3y()  [0x35c05ab0]
//   hodlers(uint256)  [0x7a3b1e86]
//   hodlersCount()  [0x1efdebb2]
//   indexOfHodler(address)  [0x5246b3ee]
//   lockedFor(address)  [0xf9255c64]
//   lockedUntil(address)  [0x9bc289f1]
//   owner()  [0x8da5cb5b]
//   party()  [0x354284f2]
//   partyTo(address)  [0x63b1566]
//   reclaimToken(address)  [0x17ffc320]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: address[]   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (3):
//   fallback() guarded by 0x3
//   reclaimToken(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1f120]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x13d20: v13d20(0x1f120) = CONST 
    0x13d40: JUMPI v13d20(0x1f120), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x1fb20]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x63b1566) = CONST 
    0x22: v22 = EQ v1b, v1c(0x63b1566)
    0x14720: v14720(0x1fb20) = CONST 
    0x14740: JUMPI v14720(0x1fb20), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x20520]
    =================================
    0x28: v28(0x17ffc320) = CONST 
    0x2d: v2d = EQ v28(0x17ffc320), v1b
    0x15120: v15120(0x20520) = CONST 
    0x15140: JUMPI v15120(0x20520), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x20f20]
    =================================
    0x33: v33(0x1efdebb2) = CONST 
    0x38: v38 = EQ v33(0x1efdebb2), v1b
    0x15b20: v15b20(0x20f20) = CONST 
    0x15b40: JUMPI v15b20(0x20f20), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x21920]
    =================================
    0x3e: v3e(0x31184dc3) = CONST 
    0x43: v43 = EQ v3e(0x31184dc3), v1b
    0x16520: v16520(0x21920) = CONST 
    0x16540: JUMPI v16520(0x21920), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x22320]
    =================================
    0x49: v49(0x354284f2) = CONST 
    0x4e: v4e = EQ v49(0x354284f2), v1b
    0x16f20: v16f20(0x22320) = CONST 
    0x16f40: JUMPI v16f20(0x22320), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x22d20]
    =================================
    0x54: v54(0x35c05ab0) = CONST 
    0x59: v59 = EQ v54(0x35c05ab0), v1b
    0x17920: v17920(0x22d20) = CONST 
    0x17940: JUMPI v17920(0x22d20), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x23720]
    =================================
    0x5f: v5f(0x3618b290) = CONST 
    0x64: v64 = EQ v5f(0x3618b290), v1b
    0x18320: v18320(0x23720) = CONST 
    0x18340: JUMPI v18320(0x23720), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x24120]
    =================================
    0x6a: v6a(0x46205ac3) = CONST 
    0x6f: v6f = EQ v6a(0x46205ac3), v1b
    0x18d20: v18d20(0x24120) = CONST 
    0x18d40: JUMPI v18d20(0x24120), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x24b20]
    =================================
    0x75: v75(0x5246b3ee) = CONST 
    0x7a: v7a = EQ v75(0x5246b3ee), v1b
    0x19720: v19720(0x24b20) = CONST 
    0x19740: JUMPI v19720(0x24b20), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x25520]
    =================================
    0x80: v80(0x70a08231) = CONST 
    0x85: v85 = EQ v80(0x70a08231), v1b
    0x1a120: v1a120(0x25520) = CONST 
    0x1a140: JUMPI v1a120(0x25520), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x25f20]
    =================================
    0x8b: v8b(0x7a3b1e86) = CONST 
    0x90: v90 = EQ v8b(0x7a3b1e86), v1b
    0x1ab20: v1ab20(0x25f20) = CONST 
    0x1ab40: JUMPI v1ab20(0x25f20), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x26920]
    =================================
    0x96: v96(0x8da5cb5b) = CONST 
    0x9b: v9b = EQ v96(0x8da5cb5b), v1b
    0x1b520: v1b520(0x26920) = CONST 
    0x1b540: JUMPI v1b520(0x26920), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x27320]
    =================================
    0xa1: va1(0x9bc289f1) = CONST 
    0xa6: va6 = EQ va1(0x9bc289f1), v1b
    0x1bf20: v1bf20(0x27320) = CONST 
    0x1bf40: JUMPI v1bf20(0x27320), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x27d20]
    =================================
    0xac: vac(0x9c117f0f) = CONST 
    0xb1: vb1 = EQ vac(0x9c117f0f), v1b
    0x1c920: v1c920(0x27d20) = CONST 
    0x1c940: JUMPI v1c920(0x27d20), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x28720]
    =================================
    0xb7: vb7(0xed09d19a) = CONST 
    0xbc: vbc = EQ vb7(0xed09d19a), v1b
    0x1d320: v1d320(0x28720) = CONST 
    0x1d340: JUMPI v1d320(0x28720), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x29120]
    =================================
    0xc2: vc2(0xf2fde38b) = CONST 
    0xc7: vc7 = EQ vc2(0xf2fde38b), v1b
    0x1dd20: v1dd20(0x29120) = CONST 
    0x1dd40: JUMPI v1dd20(0x29120), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0x1f120, 0x29b20]
    =================================
    0xcd: vcd(0xf9255c64) = CONST 
    0xd2: vd2 = EQ vcd(0xf9255c64), v1b
    0x1e720: v1e720(0x29b20) = CONST 
    0x1e740: JUMPI v1e720(0x29b20), vd2

    Begin block 0x1f120
    prev=[0x0, 0xcc], succ=[]
    =================================
    0x1f140: v1f140(0xd7) = CONST 
    0x1f160: CALLPRIVATE v1f140(0xd7)

    Begin block 0x29b20
    prev=[0xcc], succ=[]
    =================================
    0x29b40: v29b40(0x3c3) = CONST 
    0x29b60: CALLPRIVATE v29b40(0x3c3)

    Begin block 0x29120
    prev=[0xc1], succ=[]
    =================================
    0x29140: v29140(0x3a4) = CONST 
    0x29160: CALLPRIVATE v29140(0x3a4)

    Begin block 0x28720
    prev=[0xb6], succ=[]
    =================================
    0x28740: v28740(0x318) = CONST 
    0x28760: CALLPRIVATE v28740(0x318)

    Begin block 0x27d20
    prev=[0xab], succ=[]
    =================================
    0x27d40: v27d40(0x2c5) = CONST 
    0x27d60: CALLPRIVATE v27d40(0x2c5)

    Begin block 0x27320
    prev=[0xa0], succ=[]
    =================================
    0x27340: v27340(0x2a6) = CONST 
    0x27360: CALLPRIVATE v27340(0x2a6)

    Begin block 0x26920
    prev=[0x95], succ=[]
    =================================
    0x26940: v26940(0x293) = CONST 
    0x26960: CALLPRIVATE v26940(0x293)

    Begin block 0x25f20
    prev=[0x8a], succ=[]
    =================================
    0x25f40: v25f40(0x261) = CONST 
    0x25f60: CALLPRIVATE v25f40(0x261)

    Begin block 0x25520
    prev=[0x7f], succ=[]
    =================================
    0x25540: v25540(0x242) = CONST 
    0x25560: CALLPRIVATE v25540(0x242)

    Begin block 0x24b20
    prev=[0x74], succ=[]
    =================================
    0x24b40: v24b40(0x223) = CONST 
    0x24b60: CALLPRIVATE v24b40(0x223)

    Begin block 0x24120
    prev=[0x69], succ=[]
    =================================
    0x24140: v24140(0x21b) = CONST 
    0x24160: CALLPRIVATE v24140(0x21b)

    Begin block 0x23720
    prev=[0x5e], succ=[]
    =================================
    0x23740: v23740(0x213) = CONST 
    0x23760: CALLPRIVATE v23740(0x213)

    Begin block 0x22d20
    prev=[0x53], succ=[]
    =================================
    0x22d40: v22d40(0x20b) = CONST 
    0x22d60: CALLPRIVATE v22d40(0x20b)

    Begin block 0x22320
    prev=[0x48], succ=[]
    =================================
    0x22340: v22340(0x1f8) = CONST 
    0x22360: CALLPRIVATE v22340(0x1f8)

    Begin block 0x21920
    prev=[0x3d], succ=[]
    =================================
    0x21940: v21940(0x177) = CONST 
    0x21960: CALLPRIVATE v21940(0x177)

    Begin block 0x20f20
    prev=[0x32], succ=[]
    =================================
    0x20f40: v20f40(0x152) = CONST 
    0x20f60: CALLPRIVATE v20f40(0x152)

    Begin block 0x20520
    prev=[0x27], succ=[]
    =================================
    0x20540: v20540(0x133) = CONST 
    0x20560: CALLPRIVATE v20540(0x133)

    Begin block 0x1fb20
    prev=[0xd], succ=[]
    =================================
    0x1fb40: v1fb40(0x114) = CONST 
    0x1fb60: CALLPRIVATE v1fb40(0x114)

}

function partyTo(address)() public {
    Begin block 0x114
    prev=[], succ=[0x11b, 0x11f]
    =================================
    0x115: v115 = CALLVALUE 
    0x116: v116 = ISZERO v115
    0x117: v117(0x11f) = CONST 
    0x11a: JUMPI v117(0x11f), v116

    Begin block 0x11b
    prev=[0x114], succ=[]
    =================================
    0x11b: v11b(0x0) = CONST 
    0x11e: REVERT v11b(0x0), v11b(0x0)

    Begin block 0x11f
    prev=[0x114], succ=[0x9b3e]
    =================================
    0x120: v120(0x9b3e) = CONST 
    0x123: v123(0x1) = CONST 
    0x125: v125(0xa0) = CONST 
    0x127: v127(0x2) = CONST 
    0x129: v129(0x10000000000000000000000000000000000000000) = EXP v127(0x2), v125(0xa0)
    0x12a: v12a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v129(0x10000000000000000000000000000000000000000), v123(0x1)
    0x12b: v12b(0x4) = CONST 
    0x12d: v12d = CALLDATALOAD v12b(0x4)
    0x12e: v12e = AND v12d, v12a(0xffffffffffffffffffffffffffffffffffffffff)
    0x12f: v12f(0x538) = CONST 
    0x132: CALLPRIVATE v12f(0x538), v12e, v120(0x9b3e)

    Begin block 0x9b3e
    prev=[0x11f], succ=[]
    =================================
    0x9b3f: STOP 

}

function reclaimToken(address)() public {
    Begin block 0x133
    prev=[], succ=[0x13a, 0x13e]
    =================================
    0x134: v134 = CALLVALUE 
    0x135: v135 = ISZERO v134
    0x136: v136(0x13e) = CONST 
    0x139: JUMPI v136(0x13e), v135

    Begin block 0x13a
    prev=[0x133], succ=[]
    =================================
    0x13a: v13a(0x0) = CONST 
    0x13d: REVERT v13a(0x0), v13a(0x0)

    Begin block 0x13e
    prev=[0x133], succ=[0x7ee]
    =================================
    0x13f: v13f(0x9b5f) = CONST 
    0x142: v142(0x1) = CONST 
    0x144: v144(0xa0) = CONST 
    0x146: v146(0x2) = CONST 
    0x148: v148(0x10000000000000000000000000000000000000000) = EXP v146(0x2), v144(0xa0)
    0x149: v149(0xffffffffffffffffffffffffffffffffffffffff) = SUB v148(0x10000000000000000000000000000000000000000), v142(0x1)
    0x14a: v14a(0x4) = CONST 
    0x14c: v14c = CALLDATALOAD v14a(0x4)
    0x14d: v14d = AND v14c, v149(0xffffffffffffffffffffffffffffffffffffffff)
    0x14e: v14e(0x7ee) = CONST 
    0x151: JUMP v14e(0x7ee)

    Begin block 0x7ee
    prev=[0x13e], succ=[0x806, 0x80a]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: v7f2 = SLOAD v7ef(0x0)
    0x7f3: v7f3 = CALLER 
    0x7f4: v7f4(0x1) = CONST 
    0x7f6: v7f6(0xa0) = CONST 
    0x7f8: v7f8(0x2) = CONST 
    0x7fa: v7fa(0x10000000000000000000000000000000000000000) = EXP v7f8(0x2), v7f6(0xa0)
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fa(0x10000000000000000000000000000000000000000), v7f4(0x1)
    0x7fe: v7fe = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v7f3
    0x800: v800 = AND v7f2, v7fb(0xffffffffffffffffffffffffffffffffffffffff)
    0x801: v801 = EQ v800, v7fe
    0x802: v802(0x80a) = CONST 
    0x805: JUMPI v802(0x80a), v801

    Begin block 0x806
    prev=[0x7ee], succ=[]
    =================================
    0x806: v806(0x0) = CONST 
    0x809: REVERT v806(0x0), v806(0x0)

    Begin block 0x80a
    prev=[0x7ee], succ=[0x85d, 0x861]
    =================================
    0x80c: v80c(0x1) = CONST 
    0x80e: v80e(0xa0) = CONST 
    0x810: v810(0x2) = CONST 
    0x812: v812(0x10000000000000000000000000000000000000000) = EXP v810(0x2), v80e(0xa0)
    0x813: v813(0xffffffffffffffffffffffffffffffffffffffff) = SUB v812(0x10000000000000000000000000000000000000000), v80c(0x1)
    0x814: v814 = AND v813(0xffffffffffffffffffffffffffffffffffffffff), v14d
    0x815: v815(0x70a08231) = CONST 
    0x81a: v81a = ADDRESS 
    0x81b: v81b(0x0) = CONST 
    0x81d: v81d(0x40) = CONST 
    0x81f: v81f = MLOAD v81d(0x40)
    0x820: v820(0x20) = CONST 
    0x822: v822 = ADD v820(0x20), v81f
    0x823: MSTORE v822, v81b(0x0)
    0x824: v824(0x40) = CONST 
    0x826: v826 = MLOAD v824(0x40)
    0x827: v827(0xe0) = CONST 
    0x829: v829(0x2) = CONST 
    0x82b: v82b(0x100000000000000000000000000000000000000000000000000000000) = EXP v829(0x2), v827(0xe0)
    0x82c: v82c(0xffffffff) = CONST 
    0x832: v832(0x70a08231) = AND v815(0x70a08231), v82c(0xffffffff)
    0x833: v833(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v832(0x70a08231), v82b(0x100000000000000000000000000000000000000000000000000000000)
    0x835: MSTORE v826, v833(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x836: v836(0x1) = CONST 
    0x838: v838(0xa0) = CONST 
    0x83a: v83a(0x2) = CONST 
    0x83c: v83c(0x10000000000000000000000000000000000000000) = EXP v83a(0x2), v838(0xa0)
    0x83d: v83d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83c(0x10000000000000000000000000000000000000000), v836(0x1)
    0x840: v840 = AND v81a, v83d(0xffffffffffffffffffffffffffffffffffffffff)
    0x841: v841(0x4) = CONST 
    0x844: v844 = ADD v826, v841(0x4)
    0x845: MSTORE v844, v840
    0x846: v846(0x24) = CONST 
    0x848: v848 = ADD v846(0x24), v826
    0x849: v849(0x20) = CONST 
    0x84b: v84b(0x40) = CONST 
    0x84d: v84d = MLOAD v84b(0x40)
    0x850: v850 = SUB v848, v84d
    0x852: v852(0x0) = CONST 
    0x856: v856 = EXTCODESIZE v814
    0x857: v857 = ISZERO v856
    0x858: v858 = ISZERO v857
    0x859: v859(0x861) = CONST 
    0x85c: JUMPI v859(0x861), v858

    Begin block 0x85d
    prev=[0x80a], succ=[]
    =================================
    0x85d: v85d(0x0) = CONST 
    0x860: REVERT v85d(0x0), v85d(0x0)

    Begin block 0x861
    prev=[0x80a], succ=[0x86e, 0x872]
    =================================
    0x862: v862(0x2c6) = CONST 
    0x865: v865 = GAS 
    0x866: v866 = SUB v865, v862(0x2c6)
    0x867: v867 = CALL v866, v814, v852(0x0), v84d, v850, v84d, v849(0x20)
    0x868: v868 = ISZERO v867
    0x869: v869 = ISZERO v868
    0x86a: v86a(0x872) = CONST 
    0x86d: JUMPI v86a(0x872), v869

    Begin block 0x86e
    prev=[0x861], succ=[]
    =================================
    0x86e: v86e(0x0) = CONST 
    0x871: REVERT v86e(0x0), v86e(0x0)

    Begin block 0x872
    prev=[0x861], succ=[0x8de, 0x8e2]
    =================================
    0x876: v876(0x40) = CONST 
    0x878: v878 = MLOAD v876(0x40)
    0x87a: v87a = MLOAD v878
    0x87b: v87b(0x0) = CONST 
    0x87e: v87e = SLOAD v87b(0x0)
    0x882: v882(0x1) = CONST 
    0x884: v884(0xa0) = CONST 
    0x886: v886(0x2) = CONST 
    0x888: v888(0x10000000000000000000000000000000000000000) = EXP v886(0x2), v884(0xa0)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = SUB v888(0x10000000000000000000000000000000000000000), v882(0x1)
    0x88c: v88c = AND v14d, v889(0xffffffffffffffffffffffffffffffffffffffff)
    0x88f: v88f(0xa9059cbb) = CONST 
    0x895: v895 = AND v87e, v889(0xffffffffffffffffffffffffffffffffffffffff)
    0x899: v899(0x40) = CONST 
    0x89b: v89b = MLOAD v899(0x40)
    0x89c: v89c(0x20) = CONST 
    0x89e: v89e = ADD v89c(0x20), v89b
    0x89f: MSTORE v89e, v87b(0x0)
    0x8a0: v8a0(0x40) = CONST 
    0x8a2: v8a2 = MLOAD v8a0(0x40)
    0x8a3: v8a3(0xe0) = CONST 
    0x8a5: v8a5(0x2) = CONST 
    0x8a7: v8a7(0x100000000000000000000000000000000000000000000000000000000) = EXP v8a5(0x2), v8a3(0xe0)
    0x8a8: v8a8(0xffffffff) = CONST 
    0x8ae: v8ae(0xa9059cbb) = AND v88f(0xa9059cbb), v8a8(0xffffffff)
    0x8af: v8af(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v8ae(0xa9059cbb), v8a7(0x100000000000000000000000000000000000000000000000000000000)
    0x8b1: MSTORE v8a2, v8af(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x8b2: v8b2(0x1) = CONST 
    0x8b4: v8b4(0xa0) = CONST 
    0x8b6: v8b6(0x2) = CONST 
    0x8b8: v8b8(0x10000000000000000000000000000000000000000) = EXP v8b6(0x2), v8b4(0xa0)
    0x8b9: v8b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b8(0x10000000000000000000000000000000000000000), v8b2(0x1)
    0x8bc: v8bc = AND v895, v8b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x8bd: v8bd(0x4) = CONST 
    0x8c0: v8c0 = ADD v8a2, v8bd(0x4)
    0x8c1: MSTORE v8c0, v8bc
    0x8c2: v8c2(0x24) = CONST 
    0x8c5: v8c5 = ADD v8a2, v8c2(0x24)
    0x8c6: MSTORE v8c5, v87a
    0x8c7: v8c7(0x44) = CONST 
    0x8c9: v8c9 = ADD v8c7(0x44), v8a2
    0x8ca: v8ca(0x20) = CONST 
    0x8cc: v8cc(0x40) = CONST 
    0x8ce: v8ce = MLOAD v8cc(0x40)
    0x8d1: v8d1 = SUB v8c9, v8ce
    0x8d3: v8d3(0x0) = CONST 
    0x8d7: v8d7 = EXTCODESIZE v88c
    0x8d8: v8d8 = ISZERO v8d7
    0x8d9: v8d9 = ISZERO v8d8
    0x8da: v8da(0x8e2) = CONST 
    0x8dd: JUMPI v8da(0x8e2), v8d9

    Begin block 0x8de
    prev=[0x872], succ=[]
    =================================
    0x8de: v8de(0x0) = CONST 
    0x8e1: REVERT v8de(0x0), v8de(0x0)

    Begin block 0x8e2
    prev=[0x872], succ=[0x8ef, 0x8f3]
    =================================
    0x8e3: v8e3(0x2c6) = CONST 
    0x8e6: v8e6 = GAS 
    0x8e7: v8e7 = SUB v8e6, v8e3(0x2c6)
    0x8e8: v8e8 = CALL v8e7, v88c, v8d3(0x0), v8ce, v8d1, v8ce, v8ca(0x20)
    0x8e9: v8e9 = ISZERO v8e8
    0x8ea: v8ea = ISZERO v8e9
    0x8eb: v8eb(0x8f3) = CONST 
    0x8ee: JUMPI v8eb(0x8f3), v8ea

    Begin block 0x8ef
    prev=[0x8e2], succ=[]
    =================================
    0x8ef: v8ef(0x0) = CONST 
    0x8f2: REVERT v8ef(0x0), v8ef(0x0)

    Begin block 0x8f3
    prev=[0x8e2], succ=[0x9b5f]
    =================================
    0x8f7: v8f7(0x40) = CONST 
    0x8f9: v8f9 = MLOAD v8f7(0x40)
    0x8fb: v8fb = MLOAD v8f9
    0x900: JUMP v13f(0x9b5f)

    Begin block 0x9b5f
    prev=[0x8f3], succ=[]
    =================================
    0x9b60: STOP 

}

function hodlersCount()() public {
    Begin block 0x152
    prev=[], succ=[0x159, 0x15d]
    =================================
    0x153: v153 = CALLVALUE 
    0x154: v154 = ISZERO v153
    0x155: v155(0x15d) = CONST 
    0x158: JUMPI v155(0x15d), v154

    Begin block 0x159
    prev=[0x152], succ=[]
    =================================
    0x159: v159(0x0) = CONST 
    0x15c: REVERT v159(0x0), v159(0x0)

    Begin block 0x15d
    prev=[0x152], succ=[0x9b80]
    =================================
    0x15e: v15e(0x9b80) = CONST 
    0x161: v161(0x901) = CONST 
    0x164: v164_0 = CALLPRIVATE v161(0x901), v15e(0x9b80)

    Begin block 0x9b80
    prev=[0x15d], succ=[]
    =================================
    0x9b81: v9b81(0x40) = CONST 
    0x9b83: v9b83 = MLOAD v9b81(0x40)
    0x9b86: MSTORE v9b83, v164_0
    0x9b87: v9b87(0x20) = CONST 
    0x9b89: v9b89 = ADD v9b87(0x20), v9b83
    0x9b8a: v9b8a(0x40) = CONST 
    0x9b8c: v9b8c = MLOAD v9b8a(0x40)
    0x9b8f: v9b8f = SUB v9b89, v9b8c
    0x9b91: RETURN v9b8c, v9b8f

}

function get2(uint256)() public {
    Begin block 0x177
    prev=[], succ=[0x17e, 0x182]
    =================================
    0x178: v178 = CALLVALUE 
    0x179: v179 = ISZERO v178
    0x17a: v17a(0x182) = CONST 
    0x17d: JUMPI v17a(0x182), v179

    Begin block 0x17e
    prev=[0x177], succ=[]
    =================================
    0x17e: v17e(0x0) = CONST 
    0x181: REVERT v17e(0x0), v17e(0x0)

    Begin block 0x182
    prev=[0x177], succ=[0x908]
    =================================
    0x183: v183(0x18d) = CONST 
    0x186: v186(0x4) = CONST 
    0x188: v188 = CALLDATALOAD v186(0x4)
    0x189: v189(0x908) = CONST 
    0x18c: JUMP v189(0x908)

    Begin block 0x908
    prev=[0x182], succ=[0x922, 0x923]
    =================================
    0x909: v909(0x0) = CONST 
    0x90c: v90c(0x0) = CONST 
    0x90f: v90f(0x0) = CONST 
    0x912: v912(0x0) = CONST 
    0x915: v915(0x1) = CONST 
    0x919: v919 = SLOAD v915(0x1)
    0x91b: v91b = LT v188, v919
    0x91c: v91c = ISZERO v91b
    0x91d: v91d = ISZERO v91c
    0x91e: v91e(0x923) = CONST 
    0x921: JUMPI v91e(0x923), v91d

    Begin block 0x922
    prev=[0x908], succ=[]
    =================================
    0x922: THROW 

    Begin block 0x923
    prev=[0x908], succ=[0x972, 0x973]
    =================================
    0x924: v924(0x0) = CONST 
    0x928: MSTORE v924(0x0), v915(0x1)
    0x929: v929(0x20) = CONST 
    0x92d: v92d = SHA3 v924(0x0), v929(0x20)
    0x930: v930 = ADD v188, v92d
    0x931: v931 = SLOAD v930
    0x932: v932(0x1) = CONST 
    0x934: v934(0xa0) = CONST 
    0x936: v936(0x2) = CONST 
    0x938: v938(0x10000000000000000000000000000000000000000) = EXP v936(0x2), v934(0xa0)
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = SUB v938(0x10000000000000000000000000000000000000000), v932(0x1)
    0x93a: v93a = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v931
    0x93d: MSTORE v924(0x0), v93a
    0x93e: v93e(0x3) = CONST 
    0x941: MSTORE v929(0x20), v93e(0x3)
    0x942: v942(0x40) = CONST 
    0x946: v946 = SHA3 v924(0x0), v942(0x40)
    0x947: v947 = SLOAD v946
    0x948: v948(0x4) = CONST 
    0x94b: MSTORE v929(0x20), v948(0x4)
    0x94e: v94e = SHA3 v924(0x0), v942(0x40)
    0x94f: v94f = SLOAD v94e
    0x950: v950(0x5) = CONST 
    0x954: MSTORE v929(0x20), v950(0x5)
    0x956: v956 = SHA3 v924(0x0), v942(0x40)
    0x957: v957 = SLOAD v956
    0x958: v958(0x1) = CONST 
    0x95b: v95b = SLOAD v958(0x1)
    0x96a: v96a = ADD v958(0x1), v188
    0x96d: v96d = LT v96a, v95b
    0x96e: v96e(0x973) = CONST 
    0x971: JUMPI v96e(0x973), v96d

    Begin block 0x972
    prev=[0x923], succ=[]
    =================================
    0x972: THROW 

    Begin block 0x973
    prev=[0x923], succ=[0x18d]
    =================================
    0x974: v974(0x0) = CONST 
    0x978: MSTORE v974(0x0), v958(0x1)
    0x979: v979(0x20) = CONST 
    0x97d: v97d = SHA3 v974(0x0), v979(0x20)
    0x980: v980 = ADD v96a, v97d
    0x981: v981 = SLOAD v980
    0x982: v982(0x1) = CONST 
    0x984: v984(0xa0) = CONST 
    0x986: v986(0x2) = CONST 
    0x988: v988(0x10000000000000000000000000000000000000000) = EXP v986(0x2), v984(0xa0)
    0x989: v989(0xffffffffffffffffffffffffffffffffffffffff) = SUB v988(0x10000000000000000000000000000000000000000), v982(0x1)
    0x98a: v98a = AND v989(0xffffffffffffffffffffffffffffffffffffffff), v981
    0x98d: MSTORE v974(0x0), v98a
    0x98e: v98e(0x3) = CONST 
    0x991: MSTORE v979(0x20), v98e(0x3)
    0x992: v992(0x40) = CONST 
    0x996: v996 = SHA3 v974(0x0), v992(0x40)
    0x997: v997 = SLOAD v996
    0x998: v998(0x4) = CONST 
    0x99b: MSTORE v979(0x20), v998(0x4)
    0x99e: v99e = SHA3 v974(0x0), v992(0x40)
    0x99f: v99f = SLOAD v99e
    0x9a0: v9a0(0x5) = CONST 
    0x9a4: MSTORE v979(0x20), v9a0(0x5)
    0x9a6: v9a6 = SHA3 v974(0x0), v992(0x40)
    0x9a7: v9a7 = SLOAD v9a6
    0x9bb: JUMP v183(0x18d)

    Begin block 0x18d
    prev=[0x973], succ=[]
    =================================
    0x18e: v18e(0x40) = CONST 
    0x190: v190 = MLOAD v18e(0x40)
    0x193: v193(0x1) = CONST 
    0x195: v195(0xa0) = CONST 
    0x197: v197(0x2) = CONST 
    0x199: v199(0x10000000000000000000000000000000000000000) = EXP v197(0x2), v195(0xa0)
    0x19a: v19a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v199(0x10000000000000000000000000000000000000000), v193(0x1)
    0x19b: v19b = AND v19a(0xffffffffffffffffffffffffffffffffffffffff), v93a
    0x19c: v19c(0x1) = CONST 
    0x19e: v19e(0xa0) = CONST 
    0x1a0: v1a0(0x2) = CONST 
    0x1a2: v1a2(0x10000000000000000000000000000000000000000) = EXP v1a0(0x2), v19e(0xa0)
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a2(0x10000000000000000000000000000000000000000), v19c(0x1)
    0x1a4: v1a4 = AND v1a3(0xffffffffffffffffffffffffffffffffffffffff), v19b
    0x1a6: MSTORE v190, v1a4
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9 = ADD v1a7(0x20), v190
    0x1ac: MSTORE v1a9, v947
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af = ADD v1ad(0x20), v1a9
    0x1b2: MSTORE v1af, v94f
    0x1b3: v1b3(0x20) = CONST 
    0x1b5: v1b5 = ADD v1b3(0x20), v1af
    0x1b8: MSTORE v1b5, v957
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb = ADD v1b9(0x20), v1b5
    0x1bd: v1bd(0x1) = CONST 
    0x1bf: v1bf(0xa0) = CONST 
    0x1c1: v1c1(0x2) = CONST 
    0x1c3: v1c3(0x10000000000000000000000000000000000000000) = EXP v1c1(0x2), v1bf(0xa0)
    0x1c4: v1c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c3(0x10000000000000000000000000000000000000000), v1bd(0x1)
    0x1c5: v1c5 = AND v1c4(0xffffffffffffffffffffffffffffffffffffffff), v98a
    0x1c6: v1c6(0x1) = CONST 
    0x1c8: v1c8(0xa0) = CONST 
    0x1ca: v1ca(0x2) = CONST 
    0x1cc: v1cc(0x10000000000000000000000000000000000000000) = EXP v1ca(0x2), v1c8(0xa0)
    0x1cd: v1cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cc(0x10000000000000000000000000000000000000000), v1c6(0x1)
    0x1ce: v1ce = AND v1cd(0xffffffffffffffffffffffffffffffffffffffff), v1c5
    0x1d0: MSTORE v1bb, v1ce
    0x1d1: v1d1(0x20) = CONST 
    0x1d3: v1d3 = ADD v1d1(0x20), v1bb
    0x1d6: MSTORE v1d3, v997
    0x1d7: v1d7(0x20) = CONST 
    0x1d9: v1d9 = ADD v1d7(0x20), v1d3
    0x1dc: MSTORE v1d9, v99f
    0x1dd: v1dd(0x20) = CONST 
    0x1df: v1df = ADD v1dd(0x20), v1d9
    0x1e2: MSTORE v1df, v9a7
    0x1e3: v1e3(0x20) = CONST 
    0x1e5: v1e5 = ADD v1e3(0x20), v1df
    0x1f0: v1f0(0x40) = CONST 
    0x1f2: v1f2 = MLOAD v1f0(0x40)
    0x1f5: v1f5 = SUB v1e5, v1f2
    0x1f7: RETURN v1f2, v1f5

}

function party()() public {
    Begin block 0x1f8
    prev=[], succ=[0x1ff, 0x203]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fa: v1fa = ISZERO v1f9
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1f8], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1f8], succ=[0x9bb1]
    =================================
    0x204: v204(0x9bb1) = CONST 
    0x207: v207(0x9bc) = CONST 
    0x20a: CALLPRIVATE v207(0x9bc), v204(0x9bb1)

    Begin block 0x9bb1
    prev=[0x203], succ=[]
    =================================
    0x9bb2: STOP 

}

function hodlFor3y()() public {
    Begin block 0x20b
    prev=[], succ=[0x9bd2]
    =================================
    0x20c: v20c(0x9bd2) = CONST 
    0x20f: v20f(0x9c7) = CONST 
    0x212: CALLPRIVATE v20f(0x9c7), v20c(0x9bd2)

    Begin block 0x9bd2
    prev=[0x20b], succ=[]
    =================================
    0x9bd3: STOP 

}

function hodlFor2y()() public {
    Begin block 0x213
    prev=[], succ=[0x9bf3]
    =================================
    0x214: v214(0x9bf3) = CONST 
    0x217: v217(0x9d4) = CONST 
    0x21a: CALLPRIVATE v217(0x9d4), v214(0x9bf3)

    Begin block 0x9bf3
    prev=[0x213], succ=[]
    =================================
    0x9bf4: STOP 

}

function hodlFor1y()() public {
    Begin block 0x21b
    prev=[], succ=[0x9c14]
    =================================
    0x21c: v21c(0x9c14) = CONST 
    0x21f: v21f(0x9e1) = CONST 
    0x222: CALLPRIVATE v21f(0x9e1), v21c(0x9c14)

    Begin block 0x9c14
    prev=[0x21b], succ=[]
    =================================
    0x9c15: STOP 

}

function indexOfHodler(address)() public {
    Begin block 0x223
    prev=[], succ=[0x22a, 0x22e]
    =================================
    0x224: v224 = CALLVALUE 
    0x225: v225 = ISZERO v224
    0x226: v226(0x22e) = CONST 
    0x229: JUMPI v226(0x22e), v225

    Begin block 0x22a
    prev=[0x223], succ=[]
    =================================
    0x22a: v22a(0x0) = CONST 
    0x22d: REVERT v22a(0x0), v22a(0x0)

    Begin block 0x22e
    prev=[0x223], succ=[0x9ee]
    =================================
    0x22f: v22f(0x9c35) = CONST 
    0x232: v232(0x1) = CONST 
    0x234: v234(0xa0) = CONST 
    0x236: v236(0x2) = CONST 
    0x238: v238(0x10000000000000000000000000000000000000000) = EXP v236(0x2), v234(0xa0)
    0x239: v239(0xffffffffffffffffffffffffffffffffffffffff) = SUB v238(0x10000000000000000000000000000000000000000), v232(0x1)
    0x23a: v23a(0x4) = CONST 
    0x23c: v23c = CALLDATALOAD v23a(0x4)
    0x23d: v23d = AND v23c, v239(0xffffffffffffffffffffffffffffffffffffffff)
    0x23e: v23e(0x9ee) = CONST 
    0x241: JUMP v23e(0x9ee)

    Begin block 0x9ee
    prev=[0x22e], succ=[0x9c35]
    =================================
    0x9ef: v9ef(0x2) = CONST 
    0x9f1: v9f1(0x20) = CONST 
    0x9f3: MSTORE v9f1(0x20), v9ef(0x2)
    0x9f4: v9f4(0x0) = CONST 
    0x9f8: MSTORE v9f4(0x0), v23d
    0x9f9: v9f9(0x40) = CONST 
    0x9fc: v9fc = SHA3 v9f4(0x0), v9f9(0x40)
    0x9fd: v9fd = SLOAD v9fc
    0x9ff: JUMP v22f(0x9c35)

    Begin block 0x9c35
    prev=[0x9ee], succ=[]
    =================================
    0x9c36: v9c36(0x40) = CONST 
    0x9c38: v9c38 = MLOAD v9c36(0x40)
    0x9c3b: MSTORE v9c38, v9fd
    0x9c3c: v9c3c(0x20) = CONST 
    0x9c3e: v9c3e = ADD v9c3c(0x20), v9c38
    0x9c3f: v9c3f(0x40) = CONST 
    0x9c41: v9c41 = MLOAD v9c3f(0x40)
    0x9c44: v9c44 = SUB v9c3e, v9c41
    0x9c46: RETURN v9c41, v9c44

}

function balanceOf(address)() public {
    Begin block 0x242
    prev=[], succ=[0x249, 0x24d]
    =================================
    0x243: v243 = CALLVALUE 
    0x244: v244 = ISZERO v243
    0x245: v245(0x24d) = CONST 
    0x248: JUMPI v245(0x24d), v244

    Begin block 0x249
    prev=[0x242], succ=[]
    =================================
    0x249: v249(0x0) = CONST 
    0x24c: REVERT v249(0x0), v249(0x0)

    Begin block 0x24d
    prev=[0x242], succ=[0xa00]
    =================================
    0x24e: v24e(0x9c66) = CONST 
    0x251: v251(0x1) = CONST 
    0x253: v253(0xa0) = CONST 
    0x255: v255(0x2) = CONST 
    0x257: v257(0x10000000000000000000000000000000000000000) = EXP v255(0x2), v253(0xa0)
    0x258: v258(0xffffffffffffffffffffffffffffffffffffffff) = SUB v257(0x10000000000000000000000000000000000000000), v251(0x1)
    0x259: v259(0x4) = CONST 
    0x25b: v25b = CALLDATALOAD v259(0x4)
    0x25c: v25c = AND v25b, v258(0xffffffffffffffffffffffffffffffffffffffff)
    0x25d: v25d(0xa00) = CONST 
    0x260: JUMP v25d(0xa00)

    Begin block 0xa00
    prev=[0x24d], succ=[0x9c66]
    =================================
    0xa01: va01(0x3) = CONST 
    0xa03: va03(0x20) = CONST 
    0xa05: MSTORE va03(0x20), va01(0x3)
    0xa06: va06(0x0) = CONST 
    0xa0a: MSTORE va06(0x0), v25c
    0xa0b: va0b(0x40) = CONST 
    0xa0e: va0e = SHA3 va06(0x0), va0b(0x40)
    0xa0f: va0f = SLOAD va0e
    0xa11: JUMP v24e(0x9c66)

    Begin block 0x9c66
    prev=[0xa00], succ=[]
    =================================
    0x9c67: v9c67(0x40) = CONST 
    0x9c69: v9c69 = MLOAD v9c67(0x40)
    0x9c6c: MSTORE v9c69, va0f
    0x9c6d: v9c6d(0x20) = CONST 
    0x9c6f: v9c6f = ADD v9c6d(0x20), v9c69
    0x9c70: v9c70(0x40) = CONST 
    0x9c72: v9c72 = MLOAD v9c70(0x40)
    0x9c75: v9c75 = SUB v9c6f, v9c72
    0x9c77: RETURN v9c72, v9c75

}

function hodlers(uint256)() public {
    Begin block 0x261
    prev=[], succ=[0x268, 0x26c]
    =================================
    0x262: v262 = CALLVALUE 
    0x263: v263 = ISZERO v262
    0x264: v264(0x26c) = CONST 
    0x267: JUMPI v264(0x26c), v263

    Begin block 0x268
    prev=[0x261], succ=[]
    =================================
    0x268: v268(0x0) = CONST 
    0x26b: REVERT v268(0x0), v268(0x0)

    Begin block 0x26c
    prev=[0x261], succ=[0xa12]
    =================================
    0x26d: v26d(0x9c97) = CONST 
    0x270: v270(0x4) = CONST 
    0x272: v272 = CALLDATALOAD v270(0x4)
    0x273: v273(0xa12) = CONST 
    0x276: JUMP v273(0xa12)

    Begin block 0xa12
    prev=[0x26c], succ=[0xa1f, 0xa20]
    =================================
    0xa13: va13(0x1) = CONST 
    0xa16: va16 = SLOAD va13(0x1)
    0xa1a: va1a = LT v272, va16
    0xa1b: va1b(0xa20) = CONST 
    0xa1e: JUMPI va1b(0xa20), va1a

    Begin block 0xa1f
    prev=[0xa12], succ=[]
    =================================
    0xa1f: THROW 

    Begin block 0xa20
    prev=[0xa12], succ=[0x9c97]
    =================================
    0xa21: va21(0x0) = CONST 
    0xa25: MSTORE va21(0x0), va13(0x1)
    0xa26: va26(0x20) = CONST 
    0xa2a: va2a = SHA3 va21(0x0), va26(0x20)
    0xa2b: va2b = ADD va2a, v272
    0xa2c: va2c = SLOAD va2b
    0xa2d: va2d(0x1) = CONST 
    0xa2f: va2f(0xa0) = CONST 
    0xa31: va31(0x2) = CONST 
    0xa33: va33(0x10000000000000000000000000000000000000000) = EXP va31(0x2), va2f(0xa0)
    0xa34: va34(0xffffffffffffffffffffffffffffffffffffffff) = SUB va33(0x10000000000000000000000000000000000000000), va2d(0x1)
    0xa35: va35 = AND va34(0xffffffffffffffffffffffffffffffffffffffff), va2c
    0xa39: JUMP v26d(0x9c97)

    Begin block 0x9c97
    prev=[0xa20], succ=[]
    =================================
    0x9c98: v9c98(0x40) = CONST 
    0x9c9a: v9c9a = MLOAD v9c98(0x40)
    0x9c9b: v9c9b(0x1) = CONST 
    0x9c9d: v9c9d(0xa0) = CONST 
    0x9c9f: v9c9f(0x2) = CONST 
    0x9ca1: v9ca1(0x10000000000000000000000000000000000000000) = EXP v9c9f(0x2), v9c9d(0xa0)
    0x9ca2: v9ca2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ca1(0x10000000000000000000000000000000000000000), v9c9b(0x1)
    0x9ca5: v9ca5 = AND va35, v9ca2(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ca7: MSTORE v9c9a, v9ca5
    0x9ca8: v9ca8(0x20) = CONST 
    0x9caa: v9caa = ADD v9ca8(0x20), v9c9a
    0x9cab: v9cab(0x40) = CONST 
    0x9cad: v9cad = MLOAD v9cab(0x40)
    0x9cb0: v9cb0 = SUB v9caa, v9cad
    0x9cb2: RETURN v9cad, v9cb0

}

function owner()() public {
    Begin block 0x293
    prev=[], succ=[0x29a, 0x29e]
    =================================
    0x294: v294 = CALLVALUE 
    0x295: v295 = ISZERO v294
    0x296: v296(0x29e) = CONST 
    0x299: JUMPI v296(0x29e), v295

    Begin block 0x29a
    prev=[0x293], succ=[]
    =================================
    0x29a: v29a(0x0) = CONST 
    0x29d: REVERT v29a(0x0), v29a(0x0)

    Begin block 0x29e
    prev=[0x293], succ=[0xa3a]
    =================================
    0x29f: v29f(0x9cd2) = CONST 
    0x2a2: v2a2(0xa3a) = CONST 
    0x2a5: JUMP v2a2(0xa3a)

    Begin block 0xa3a
    prev=[0x29e], succ=[0x9cd2]
    =================================
    0xa3b: va3b(0x0) = CONST 
    0xa3d: va3d = SLOAD va3b(0x0)
    0xa3e: va3e(0x1) = CONST 
    0xa40: va40(0xa0) = CONST 
    0xa42: va42(0x2) = CONST 
    0xa44: va44(0x10000000000000000000000000000000000000000) = EXP va42(0x2), va40(0xa0)
    0xa45: va45(0xffffffffffffffffffffffffffffffffffffffff) = SUB va44(0x10000000000000000000000000000000000000000), va3e(0x1)
    0xa46: va46 = AND va45(0xffffffffffffffffffffffffffffffffffffffff), va3d
    0xa48: JUMP v29f(0x9cd2)

    Begin block 0x9cd2
    prev=[0xa3a], succ=[]
    =================================
    0x9cd3: v9cd3(0x40) = CONST 
    0x9cd5: v9cd5 = MLOAD v9cd3(0x40)
    0x9cd6: v9cd6(0x1) = CONST 
    0x9cd8: v9cd8(0xa0) = CONST 
    0x9cda: v9cda(0x2) = CONST 
    0x9cdc: v9cdc(0x10000000000000000000000000000000000000000) = EXP v9cda(0x2), v9cd8(0xa0)
    0x9cdd: v9cdd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9cdc(0x10000000000000000000000000000000000000000), v9cd6(0x1)
    0x9ce0: v9ce0 = AND va46, v9cdd(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ce2: MSTORE v9cd5, v9ce0
    0x9ce3: v9ce3(0x20) = CONST 
    0x9ce5: v9ce5 = ADD v9ce3(0x20), v9cd5
    0x9ce6: v9ce6(0x40) = CONST 
    0x9ce8: v9ce8 = MLOAD v9ce6(0x40)
    0x9ceb: v9ceb = SUB v9ce5, v9ce8
    0x9ced: RETURN v9ce8, v9ceb

}

function lockedUntil(address)() public {
    Begin block 0x2a6
    prev=[], succ=[0x2ad, 0x2b1]
    =================================
    0x2a7: v2a7 = CALLVALUE 
    0x2a8: v2a8 = ISZERO v2a7
    0x2a9: v2a9(0x2b1) = CONST 
    0x2ac: JUMPI v2a9(0x2b1), v2a8

    Begin block 0x2ad
    prev=[0x2a6], succ=[]
    =================================
    0x2ad: v2ad(0x0) = CONST 
    0x2b0: REVERT v2ad(0x0), v2ad(0x0)

    Begin block 0x2b1
    prev=[0x2a6], succ=[0xa49]
    =================================
    0x2b2: v2b2(0x9d0d) = CONST 
    0x2b5: v2b5(0x1) = CONST 
    0x2b7: v2b7(0xa0) = CONST 
    0x2b9: v2b9(0x2) = CONST 
    0x2bb: v2bb(0x10000000000000000000000000000000000000000) = EXP v2b9(0x2), v2b7(0xa0)
    0x2bc: v2bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bb(0x10000000000000000000000000000000000000000), v2b5(0x1)
    0x2bd: v2bd(0x4) = CONST 
    0x2bf: v2bf = CALLDATALOAD v2bd(0x4)
    0x2c0: v2c0 = AND v2bf, v2bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c1: v2c1(0xa49) = CONST 
    0x2c4: JUMP v2c1(0xa49)

    Begin block 0xa49
    prev=[0x2b1], succ=[0x9d0d]
    =================================
    0xa4a: va4a(0x4) = CONST 
    0xa4c: va4c(0x20) = CONST 
    0xa4e: MSTORE va4c(0x20), va4a(0x4)
    0xa4f: va4f(0x0) = CONST 
    0xa53: MSTORE va4f(0x0), v2c0
    0xa54: va54(0x40) = CONST 
    0xa57: va57 = SHA3 va4f(0x0), va54(0x40)
    0xa58: va58 = SLOAD va57
    0xa5a: JUMP v2b2(0x9d0d)

    Begin block 0x9d0d
    prev=[0xa49], succ=[]
    =================================
    0x9d0e: v9d0e(0x40) = CONST 
    0x9d10: v9d10 = MLOAD v9d0e(0x40)
    0x9d13: MSTORE v9d10, va58
    0x9d14: v9d14(0x20) = CONST 
    0x9d16: v9d16 = ADD v9d14(0x20), v9d10
    0x9d17: v9d17(0x40) = CONST 
    0x9d19: v9d19 = MLOAD v9d17(0x40)
    0x9d1c: v9d1c = SUB v9d16, v9d19
    0x9d1e: RETURN v9d19, v9d1c

}

function get1(uint256)() public {
    Begin block 0x2c5
    prev=[], succ=[0x2cc, 0x2d0]
    =================================
    0x2c6: v2c6 = CALLVALUE 
    0x2c7: v2c7 = ISZERO v2c6
    0x2c8: v2c8(0x2d0) = CONST 
    0x2cb: JUMPI v2c8(0x2d0), v2c7

    Begin block 0x2cc
    prev=[0x2c5], succ=[]
    =================================
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: REVERT v2cc(0x0), v2cc(0x0)

    Begin block 0x2d0
    prev=[0x2c5], succ=[0xa5b]
    =================================
    0x2d1: v2d1(0x2db) = CONST 
    0x2d4: v2d4(0x4) = CONST 
    0x2d6: v2d6 = CALLDATALOAD v2d4(0x4)
    0x2d7: v2d7(0xa5b) = CONST 
    0x2da: JUMP v2d7(0xa5b)

    Begin block 0xa5b
    prev=[0x2d0], succ=[0xa6f, 0xa70]
    =================================
    0xa5c: va5c(0x0) = CONST 
    0xa5f: va5f(0x0) = CONST 
    0xa62: va62(0x1) = CONST 
    0xa66: va66 = SLOAD va62(0x1)
    0xa68: va68 = LT v2d6, va66
    0xa69: va69 = ISZERO va68
    0xa6a: va6a = ISZERO va69
    0xa6b: va6b(0xa70) = CONST 
    0xa6e: JUMPI va6b(0xa70), va6a

    Begin block 0xa6f
    prev=[0xa5b], succ=[]
    =================================
    0xa6f: THROW 

    Begin block 0xa70
    prev=[0xa5b], succ=[0x2db]
    =================================
    0xa71: va71(0x0) = CONST 
    0xa75: MSTORE va71(0x0), va62(0x1)
    0xa76: va76(0x20) = CONST 
    0xa7a: va7a = SHA3 va71(0x0), va76(0x20)
    0xa7d: va7d = ADD v2d6, va7a
    0xa7e: va7e = SLOAD va7d
    0xa7f: va7f(0x1) = CONST 
    0xa81: va81(0xa0) = CONST 
    0xa83: va83(0x2) = CONST 
    0xa85: va85(0x10000000000000000000000000000000000000000) = EXP va83(0x2), va81(0xa0)
    0xa86: va86(0xffffffffffffffffffffffffffffffffffffffff) = SUB va85(0x10000000000000000000000000000000000000000), va7f(0x1)
    0xa87: va87 = AND va86(0xffffffffffffffffffffffffffffffffffffffff), va7e
    0xa8a: MSTORE va71(0x0), va87
    0xa8b: va8b(0x3) = CONST 
    0xa8e: MSTORE va76(0x20), va8b(0x3)
    0xa8f: va8f(0x40) = CONST 
    0xa93: va93 = SHA3 va71(0x0), va8f(0x40)
    0xa94: va94 = SLOAD va93
    0xa95: va95(0x4) = CONST 
    0xa98: MSTORE va76(0x20), va95(0x4)
    0xa9b: va9b = SHA3 va71(0x0), va8f(0x40)
    0xa9c: va9c = SLOAD va9b
    0xa9d: va9d(0x5) = CONST 
    0xaa1: MSTORE va76(0x20), va9d(0x5)
    0xaa3: vaa3 = SHA3 va71(0x0), va8f(0x40)
    0xaa4: vaa4 = SLOAD vaa3
    0xab2: JUMP v2d1(0x2db)

    Begin block 0x2db
    prev=[0xa70], succ=[]
    =================================
    0x2dc: v2dc(0x40) = CONST 
    0x2de: v2de = MLOAD v2dc(0x40)
    0x2e1: v2e1(0x1) = CONST 
    0x2e3: v2e3(0xa0) = CONST 
    0x2e5: v2e5(0x2) = CONST 
    0x2e7: v2e7(0x10000000000000000000000000000000000000000) = EXP v2e5(0x2), v2e3(0xa0)
    0x2e8: v2e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e7(0x10000000000000000000000000000000000000000), v2e1(0x1)
    0x2e9: v2e9 = AND v2e8(0xffffffffffffffffffffffffffffffffffffffff), va87
    0x2ea: v2ea(0x1) = CONST 
    0x2ec: v2ec(0xa0) = CONST 
    0x2ee: v2ee(0x2) = CONST 
    0x2f0: v2f0(0x10000000000000000000000000000000000000000) = EXP v2ee(0x2), v2ec(0xa0)
    0x2f1: v2f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f0(0x10000000000000000000000000000000000000000), v2ea(0x1)
    0x2f2: v2f2 = AND v2f1(0xffffffffffffffffffffffffffffffffffffffff), v2e9
    0x2f4: MSTORE v2de, v2f2
    0x2f5: v2f5(0x20) = CONST 
    0x2f7: v2f7 = ADD v2f5(0x20), v2de
    0x2fa: MSTORE v2f7, va94
    0x2fb: v2fb(0x20) = CONST 
    0x2fd: v2fd = ADD v2fb(0x20), v2f7
    0x300: MSTORE v2fd, va9c
    0x301: v301(0x20) = CONST 
    0x303: v303 = ADD v301(0x20), v2fd
    0x306: MSTORE v303, vaa4
    0x307: v307(0x20) = CONST 
    0x309: v309 = ADD v307(0x20), v303
    0x310: v310(0x40) = CONST 
    0x312: v312 = MLOAD v310(0x40)
    0x315: v315 = SUB v309, v312
    0x317: RETURN v312, v315

}

function get3(uint256)() public {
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
    prev=[0x318], succ=[0xab3]
    =================================
    0x324: v324(0x32e) = CONST 
    0x327: v327(0x4) = CONST 
    0x329: v329 = CALLDATALOAD v327(0x4)
    0x32a: v32a(0xab3) = CONST 
    0x32d: JUMP v32a(0xab3)

    Begin block 0xab3
    prev=[0x323], succ=[0xad3, 0xad4]
    =================================
    0xab4: vab4(0x0) = CONST 
    0xab7: vab7(0x0) = CONST 
    0xaba: vaba(0x0) = CONST 
    0xabd: vabd(0x0) = CONST 
    0xac0: vac0(0x0) = CONST 
    0xac3: vac3(0x0) = CONST 
    0xac6: vac6(0x1) = CONST 
    0xaca: vaca = SLOAD vac6(0x1)
    0xacc: vacc = LT v329, vaca
    0xacd: vacd = ISZERO vacc
    0xace: vace = ISZERO vacd
    0xacf: vacf(0xad4) = CONST 
    0xad2: JUMPI vacf(0xad4), vace

    Begin block 0xad3
    prev=[0xab3], succ=[]
    =================================
    0xad3: THROW 

    Begin block 0xad4
    prev=[0xab3], succ=[0xb7e, 0xb7f]
    =================================
    0xad6: vad6(0x0) = CONST 
    0xad8: MSTORE vad6(0x0), vac6(0x1)
    0xad9: vad9(0x20) = CONST 
    0xadb: vadb(0x0) = CONST 
    0xadd: vadd = SHA3 vadb(0x0), vad9(0x20)
    0xadf: vadf = ADD v329, vadd
    0xae0: vae0(0x0) = CONST 
    0xae3: vae3 = SLOAD vadf
    0xae5: vae5(0x100) = CONST 
    0xae8: vae8(0x1) = EXP vae5(0x100), vae0(0x0)
    0xaea: vaea = DIV vae3, vae8(0x1)
    0xaeb: vaeb(0x1) = CONST 
    0xaed: vaed(0xa0) = CONST 
    0xaef: vaef(0x2) = CONST 
    0xaf1: vaf1(0x10000000000000000000000000000000000000000) = EXP vaef(0x2), vaed(0xa0)
    0xaf2: vaf2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf1(0x10000000000000000000000000000000000000000), vaeb(0x1)
    0xaf3: vaf3 = AND vaf2(0xffffffffffffffffffffffffffffffffffffffff), vaea
    0xaf6: vaf6(0x3) = CONST 
    0xaf8: vaf8(0x0) = CONST 
    0xafb: vafb(0x1) = CONST 
    0xafd: vafd(0xa0) = CONST 
    0xaff: vaff(0x2) = CONST 
    0xb01: vb01(0x10000000000000000000000000000000000000000) = EXP vaff(0x2), vafd(0xa0)
    0xb02: vb02(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb01(0x10000000000000000000000000000000000000000), vafb(0x1)
    0xb03: vb03 = AND vb02(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0xb04: vb04(0x1) = CONST 
    0xb06: vb06(0xa0) = CONST 
    0xb08: vb08(0x2) = CONST 
    0xb0a: vb0a(0x10000000000000000000000000000000000000000) = EXP vb08(0x2), vb06(0xa0)
    0xb0b: vb0b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb0a(0x10000000000000000000000000000000000000000), vb04(0x1)
    0xb0c: vb0c = AND vb0b(0xffffffffffffffffffffffffffffffffffffffff), vb03
    0xb0e: MSTORE vaf8(0x0), vb0c
    0xb0f: vb0f(0x20) = CONST 
    0xb11: vb11(0x20) = ADD vb0f(0x20), vaf8(0x0)
    0xb14: MSTORE vb11(0x20), vaf6(0x3)
    0xb15: vb15(0x20) = CONST 
    0xb17: vb17(0x40) = ADD vb15(0x20), vb11(0x20)
    0xb18: vb18(0x0) = CONST 
    0xb1a: vb1a = SHA3 vb18(0x0), vb17(0x40)
    0xb1b: vb1b = SLOAD vb1a
    0xb1e: vb1e(0x4) = CONST 
    0xb20: vb20(0x0) = CONST 
    0xb23: vb23(0x1) = CONST 
    0xb25: vb25(0xa0) = CONST 
    0xb27: vb27(0x2) = CONST 
    0xb29: vb29(0x10000000000000000000000000000000000000000) = EXP vb27(0x2), vb25(0xa0)
    0xb2a: vb2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb29(0x10000000000000000000000000000000000000000), vb23(0x1)
    0xb2b: vb2b = AND vb2a(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0xb2c: vb2c(0x1) = CONST 
    0xb2e: vb2e(0xa0) = CONST 
    0xb30: vb30(0x2) = CONST 
    0xb32: vb32(0x10000000000000000000000000000000000000000) = EXP vb30(0x2), vb2e(0xa0)
    0xb33: vb33(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb32(0x10000000000000000000000000000000000000000), vb2c(0x1)
    0xb34: vb34 = AND vb33(0xffffffffffffffffffffffffffffffffffffffff), vb2b
    0xb36: MSTORE vb20(0x0), vb34
    0xb37: vb37(0x20) = CONST 
    0xb39: vb39(0x20) = ADD vb37(0x20), vb20(0x0)
    0xb3c: MSTORE vb39(0x20), vb1e(0x4)
    0xb3d: vb3d(0x20) = CONST 
    0xb3f: vb3f(0x40) = ADD vb3d(0x20), vb39(0x20)
    0xb40: vb40(0x0) = CONST 
    0xb42: vb42 = SHA3 vb40(0x0), vb3f(0x40)
    0xb43: vb43 = SLOAD vb42
    0xb46: vb46(0x5) = CONST 
    0xb48: vb48(0x0) = CONST 
    0xb4b: vb4b(0x1) = CONST 
    0xb4d: vb4d(0xa0) = CONST 
    0xb4f: vb4f(0x2) = CONST 
    0xb51: vb51(0x10000000000000000000000000000000000000000) = EXP vb4f(0x2), vb4d(0xa0)
    0xb52: vb52(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb51(0x10000000000000000000000000000000000000000), vb4b(0x1)
    0xb53: vb53 = AND vb52(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0xb54: vb54(0x1) = CONST 
    0xb56: vb56(0xa0) = CONST 
    0xb58: vb58(0x2) = CONST 
    0xb5a: vb5a(0x10000000000000000000000000000000000000000) = EXP vb58(0x2), vb56(0xa0)
    0xb5b: vb5b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5a(0x10000000000000000000000000000000000000000), vb54(0x1)
    0xb5c: vb5c = AND vb5b(0xffffffffffffffffffffffffffffffffffffffff), vb53
    0xb5e: MSTORE vb48(0x0), vb5c
    0xb5f: vb5f(0x20) = CONST 
    0xb61: vb61(0x20) = ADD vb5f(0x20), vb48(0x0)
    0xb64: MSTORE vb61(0x20), vb46(0x5)
    0xb65: vb65(0x20) = CONST 
    0xb67: vb67(0x40) = ADD vb65(0x20), vb61(0x20)
    0xb68: vb68(0x0) = CONST 
    0xb6a: vb6a = SHA3 vb68(0x0), vb67(0x40)
    0xb6b: vb6b = SLOAD vb6a
    0xb6e: vb6e(0x1) = CONST 
    0xb71: vb71(0x1) = CONST 
    0xb73: vb73 = ADD vb71(0x1), v329
    0xb75: vb75 = SLOAD vb6e(0x1)
    0xb77: vb77 = LT vb73, vb75
    0xb78: vb78 = ISZERO vb77
    0xb79: vb79 = ISZERO vb78
    0xb7a: vb7a(0xb7f) = CONST 
    0xb7d: JUMPI vb7a(0xb7f), vb79

    Begin block 0xb7e
    prev=[0xad4], succ=[]
    =================================
    0xb7e: THROW 

    Begin block 0xb7f
    prev=[0xad4], succ=[0xbcf, 0xbd0]
    =================================
    0xb80: vb80(0x0) = CONST 
    0xb84: MSTORE vb80(0x0), vb6e(0x1)
    0xb85: vb85(0x20) = CONST 
    0xb89: vb89 = SHA3 vb80(0x0), vb85(0x20)
    0xb8c: vb8c = ADD vb73, vb89
    0xb8d: vb8d = SLOAD vb8c
    0xb8e: vb8e(0x1) = CONST 
    0xb90: vb90(0xa0) = CONST 
    0xb92: vb92(0x2) = CONST 
    0xb94: vb94(0x10000000000000000000000000000000000000000) = EXP vb92(0x2), vb90(0xa0)
    0xb95: vb95(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb94(0x10000000000000000000000000000000000000000), vb8e(0x1)
    0xb96: vb96 = AND vb95(0xffffffffffffffffffffffffffffffffffffffff), vb8d
    0xb99: MSTORE vb80(0x0), vb96
    0xb9a: vb9a(0x3) = CONST 
    0xb9d: MSTORE vb85(0x20), vb9a(0x3)
    0xb9e: vb9e(0x40) = CONST 
    0xba2: vba2 = SHA3 vb80(0x0), vb9e(0x40)
    0xba3: vba3 = SLOAD vba2
    0xba4: vba4(0x4) = CONST 
    0xba7: MSTORE vb85(0x20), vba4(0x4)
    0xbaa: vbaa = SHA3 vb80(0x0), vb9e(0x40)
    0xbab: vbab = SLOAD vbaa
    0xbac: vbac(0x5) = CONST 
    0xbb0: MSTORE vb85(0x20), vbac(0x5)
    0xbb2: vbb2 = SHA3 vb80(0x0), vb9e(0x40)
    0xbb3: vbb3 = SLOAD vbb2
    0xbb4: vbb4(0x1) = CONST 
    0xbb7: vbb7 = SLOAD vbb4(0x1)
    0xbc4: vbc4(0x2) = CONST 
    0xbc7: vbc7 = ADD v329, vbc4(0x2)
    0xbca: vbca = LT vbc7, vbb7
    0xbcb: vbcb(0xbd0) = CONST 
    0xbce: JUMPI vbcb(0xbd0), vbca

    Begin block 0xbcf
    prev=[0xb7f], succ=[]
    =================================
    0xbcf: THROW 

    Begin block 0xbd0
    prev=[0xb7f], succ=[0x32e]
    =================================
    0xbd2: vbd2(0x0) = CONST 
    0xbd4: MSTORE vbd2(0x0), vbb4(0x1)
    0xbd5: vbd5(0x20) = CONST 
    0xbd7: vbd7(0x0) = CONST 
    0xbd9: vbd9 = SHA3 vbd7(0x0), vbd5(0x20)
    0xbdb: vbdb = ADD vbc7, vbd9
    0xbdc: vbdc(0x0) = CONST 
    0xbdf: vbdf = SLOAD vbdb
    0xbe1: vbe1(0x100) = CONST 
    0xbe4: vbe4(0x1) = EXP vbe1(0x100), vbdc(0x0)
    0xbe6: vbe6 = DIV vbdf, vbe4(0x1)
    0xbe7: vbe7(0x1) = CONST 
    0xbe9: vbe9(0xa0) = CONST 
    0xbeb: vbeb(0x2) = CONST 
    0xbed: vbed(0x10000000000000000000000000000000000000000) = EXP vbeb(0x2), vbe9(0xa0)
    0xbee: vbee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbed(0x10000000000000000000000000000000000000000), vbe7(0x1)
    0xbef: vbef = AND vbee(0xffffffffffffffffffffffffffffffffffffffff), vbe6
    0xbf2: vbf2(0x3) = CONST 
    0xbf4: vbf4(0x0) = CONST 
    0xbf7: vbf7(0x1) = CONST 
    0xbf9: vbf9(0xa0) = CONST 
    0xbfb: vbfb(0x2) = CONST 
    0xbfd: vbfd(0x10000000000000000000000000000000000000000) = EXP vbfb(0x2), vbf9(0xa0)
    0xbfe: vbfe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfd(0x10000000000000000000000000000000000000000), vbf7(0x1)
    0xbff: vbff = AND vbfe(0xffffffffffffffffffffffffffffffffffffffff), vbef
    0xc00: vc00(0x1) = CONST 
    0xc02: vc02(0xa0) = CONST 
    0xc04: vc04(0x2) = CONST 
    0xc06: vc06(0x10000000000000000000000000000000000000000) = EXP vc04(0x2), vc02(0xa0)
    0xc07: vc07(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc06(0x10000000000000000000000000000000000000000), vc00(0x1)
    0xc08: vc08 = AND vc07(0xffffffffffffffffffffffffffffffffffffffff), vbff
    0xc0a: MSTORE vbf4(0x0), vc08
    0xc0b: vc0b(0x20) = CONST 
    0xc0d: vc0d(0x20) = ADD vc0b(0x20), vbf4(0x0)
    0xc10: MSTORE vc0d(0x20), vbf2(0x3)
    0xc11: vc11(0x20) = CONST 
    0xc13: vc13(0x40) = ADD vc11(0x20), vc0d(0x20)
    0xc14: vc14(0x0) = CONST 
    0xc16: vc16 = SHA3 vc14(0x0), vc13(0x40)
    0xc17: vc17 = SLOAD vc16
    0xc1a: vc1a(0x4) = CONST 
    0xc1c: vc1c(0x0) = CONST 
    0xc1f: vc1f(0x1) = CONST 
    0xc21: vc21(0xa0) = CONST 
    0xc23: vc23(0x2) = CONST 
    0xc25: vc25(0x10000000000000000000000000000000000000000) = EXP vc23(0x2), vc21(0xa0)
    0xc26: vc26(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc25(0x10000000000000000000000000000000000000000), vc1f(0x1)
    0xc27: vc27 = AND vc26(0xffffffffffffffffffffffffffffffffffffffff), vbef
    0xc28: vc28(0x1) = CONST 
    0xc2a: vc2a(0xa0) = CONST 
    0xc2c: vc2c(0x2) = CONST 
    0xc2e: vc2e(0x10000000000000000000000000000000000000000) = EXP vc2c(0x2), vc2a(0xa0)
    0xc2f: vc2f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc2e(0x10000000000000000000000000000000000000000), vc28(0x1)
    0xc30: vc30 = AND vc2f(0xffffffffffffffffffffffffffffffffffffffff), vc27
    0xc32: MSTORE vc1c(0x0), vc30
    0xc33: vc33(0x20) = CONST 
    0xc35: vc35(0x20) = ADD vc33(0x20), vc1c(0x0)
    0xc38: MSTORE vc35(0x20), vc1a(0x4)
    0xc39: vc39(0x20) = CONST 
    0xc3b: vc3b(0x40) = ADD vc39(0x20), vc35(0x20)
    0xc3c: vc3c(0x0) = CONST 
    0xc3e: vc3e = SHA3 vc3c(0x0), vc3b(0x40)
    0xc3f: vc3f = SLOAD vc3e
    0xc42: vc42(0x5) = CONST 
    0xc44: vc44(0x0) = CONST 
    0xc47: vc47(0x1) = CONST 
    0xc49: vc49(0xa0) = CONST 
    0xc4b: vc4b(0x2) = CONST 
    0xc4d: vc4d(0x10000000000000000000000000000000000000000) = EXP vc4b(0x2), vc49(0xa0)
    0xc4e: vc4e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc4d(0x10000000000000000000000000000000000000000), vc47(0x1)
    0xc4f: vc4f = AND vc4e(0xffffffffffffffffffffffffffffffffffffffff), vbef
    0xc50: vc50(0x1) = CONST 
    0xc52: vc52(0xa0) = CONST 
    0xc54: vc54(0x2) = CONST 
    0xc56: vc56(0x10000000000000000000000000000000000000000) = EXP vc54(0x2), vc52(0xa0)
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc56(0x10000000000000000000000000000000000000000), vc50(0x1)
    0xc58: vc58 = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc4f
    0xc5a: MSTORE vc44(0x0), vc58
    0xc5b: vc5b(0x20) = CONST 
    0xc5d: vc5d(0x20) = ADD vc5b(0x20), vc44(0x0)
    0xc60: MSTORE vc5d(0x20), vc42(0x5)
    0xc61: vc61(0x20) = CONST 
    0xc63: vc63(0x40) = ADD vc61(0x20), vc5d(0x20)
    0xc64: vc64(0x0) = CONST 
    0xc66: vc66 = SHA3 vc64(0x0), vc63(0x40)
    0xc67: vc67 = SLOAD vc66
    0xc77: JUMP v324(0x32e)

    Begin block 0x32e
    prev=[0xbd0], succ=[]
    =================================
    0x32f: v32f(0x40) = CONST 
    0x331: v331 = MLOAD v32f(0x40)
    0x332: v332(0x1) = CONST 
    0x334: v334(0xa0) = CONST 
    0x336: v336(0x2) = CONST 
    0x338: v338(0x10000000000000000000000000000000000000000) = EXP v336(0x2), v334(0xa0)
    0x339: v339(0xffffffffffffffffffffffffffffffffffffffff) = SUB v338(0x10000000000000000000000000000000000000000), v332(0x1)
    0x33c: v33c = AND v339(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0x33e: MSTORE v331, v33c
    0x33f: v33f(0x20) = CONST 
    0x342: v342 = ADD v331, v33f(0x20)
    0x346: MSTORE v342, vb1b
    0x347: v347(0x40) = CONST 
    0x34b: v34b = ADD v331, v347(0x40)
    0x34f: MSTORE v34b, vb43
    0x350: v350(0x60) = CONST 
    0x353: v353 = ADD v331, v350(0x60)
    0x357: MSTORE v353, vb6b
    0x35a: v35a = AND v339(0xffffffffffffffffffffffffffffffffffffffff), vb96
    0x35b: v35b(0x80) = CONST 
    0x35e: v35e = ADD v331, v35b(0x80)
    0x35f: MSTORE v35e, v35a
    0x360: v360(0xa0) = CONST 
    0x363: v363 = ADD v331, v360(0xa0)
    0x367: MSTORE v363, vba3
    0x368: v368(0xc0) = CONST 
    0x36b: v36b = ADD v331, v368(0xc0)
    0x36f: MSTORE v36b, vbab
    0x370: v370(0xe0) = CONST 
    0x373: v373 = ADD v331, v370(0xe0)
    0x374: MSTORE v373, vbb3
    0x377: v377 = AND v339(0xffffffffffffffffffffffffffffffffffffffff), vbef
    0x378: v378(0x100) = CONST 
    0x37c: v37c = ADD v331, v378(0x100)
    0x37d: MSTORE v37c, v377
    0x37e: v37e(0x120) = CONST 
    0x382: v382 = ADD v331, v37e(0x120)
    0x386: MSTORE v382, vc17
    0x387: v387(0x140) = CONST 
    0x38b: v38b = ADD v331, v387(0x140)
    0x38f: MSTORE v38b, vc3f
    0x390: v390(0x160) = CONST 
    0x394: v394 = ADD v331, v390(0x160)
    0x398: MSTORE v394, vc67
    0x399: v399(0x180) = CONST 
    0x39c: v39c = ADD v399(0x180), v331
    0x39e: v39e = MLOAD v347(0x40)
    0x3a1: v3a1 = SUB v39c, v39e
    0x3a3: RETURN v39e, v3a1

}

function transferOwnership(address)() public {
    Begin block 0x3a4
    prev=[], succ=[0x3ab, 0x3af]
    =================================
    0x3a5: v3a5 = CALLVALUE 
    0x3a6: v3a6 = ISZERO v3a5
    0x3a7: v3a7(0x3af) = CONST 
    0x3aa: JUMPI v3a7(0x3af), v3a6

    Begin block 0x3ab
    prev=[0x3a4], succ=[]
    =================================
    0x3ab: v3ab(0x0) = CONST 
    0x3ae: REVERT v3ab(0x0), v3ab(0x0)

    Begin block 0x3af
    prev=[0x3a4], succ=[0xc78]
    =================================
    0x3b0: v3b0(0x9d3e) = CONST 
    0x3b3: v3b3(0x1) = CONST 
    0x3b5: v3b5(0xa0) = CONST 
    0x3b7: v3b7(0x2) = CONST 
    0x3b9: v3b9(0x10000000000000000000000000000000000000000) = EXP v3b7(0x2), v3b5(0xa0)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b9(0x10000000000000000000000000000000000000000), v3b3(0x1)
    0x3bb: v3bb(0x4) = CONST 
    0x3bd: v3bd = CALLDATALOAD v3bb(0x4)
    0x3be: v3be = AND v3bd, v3ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x3bf: v3bf(0xc78) = CONST 
    0x3c2: JUMP v3bf(0xc78)

    Begin block 0xc78
    prev=[0x3af], succ=[0xc8f, 0xc93]
    =================================
    0xc79: vc79(0x0) = CONST 
    0xc7b: vc7b = SLOAD vc79(0x0)
    0xc7c: vc7c = CALLER 
    0xc7d: vc7d(0x1) = CONST 
    0xc7f: vc7f(0xa0) = CONST 
    0xc81: vc81(0x2) = CONST 
    0xc83: vc83(0x10000000000000000000000000000000000000000) = EXP vc81(0x2), vc7f(0xa0)
    0xc84: vc84(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc83(0x10000000000000000000000000000000000000000), vc7d(0x1)
    0xc87: vc87 = AND vc84(0xffffffffffffffffffffffffffffffffffffffff), vc7c
    0xc89: vc89 = AND vc7b, vc84(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8a: vc8a = EQ vc89, vc87
    0xc8b: vc8b(0xc93) = CONST 
    0xc8e: JUMPI vc8b(0xc93), vc8a

    Begin block 0xc8f
    prev=[0xc78], succ=[]
    =================================
    0xc8f: vc8f(0x0) = CONST 
    0xc92: REVERT vc8f(0x0), vc8f(0x0)

    Begin block 0xc93
    prev=[0xc78], succ=[0xca4, 0xca8]
    =================================
    0xc94: vc94(0x1) = CONST 
    0xc96: vc96(0xa0) = CONST 
    0xc98: vc98(0x2) = CONST 
    0xc9a: vc9a(0x10000000000000000000000000000000000000000) = EXP vc98(0x2), vc96(0xa0)
    0xc9b: vc9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9a(0x10000000000000000000000000000000000000000), vc94(0x1)
    0xc9d: vc9d = AND v3be, vc9b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc9e: vc9e = ISZERO vc9d
    0xc9f: vc9f = ISZERO vc9e
    0xca0: vca0(0xca8) = CONST 
    0xca3: JUMPI vca0(0xca8), vc9f

    Begin block 0xca4
    prev=[0xc93], succ=[]
    =================================
    0xca4: vca4(0x0) = CONST 
    0xca7: REVERT vca4(0x0), vca4(0x0)

    Begin block 0xca8
    prev=[0xc93], succ=[0x9d3e]
    =================================
    0xca9: vca9(0x0) = CONST 
    0xcab: vcab = SLOAD vca9(0x0)
    0xcac: vcac(0x1) = CONST 
    0xcae: vcae(0xa0) = CONST 
    0xcb0: vcb0(0x2) = CONST 
    0xcb2: vcb2(0x10000000000000000000000000000000000000000) = EXP vcb0(0x2), vcae(0xa0)
    0xcb3: vcb3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb2(0x10000000000000000000000000000000000000000), vcac(0x1)
    0xcb6: vcb6 = AND v3be, vcb3(0xffffffffffffffffffffffffffffffffffffffff)
    0xcb8: vcb8 = AND vcab, vcb3(0xffffffffffffffffffffffffffffffffffffffff)
    0xcb9: vcb9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xcda: vcda(0x40) = CONST 
    0xcdc: vcdc = MLOAD vcda(0x40)
    0xcdd: vcdd(0x40) = CONST 
    0xcdf: vcdf = MLOAD vcdd(0x40)
    0xce2: vce2 = SUB vcdc, vcdf
    0xce4: LOG3 vcdf, vce2, vcb9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vcb8, vcb6
    0xce5: vce5(0x0) = CONST 
    0xce8: vce8 = SLOAD vce5(0x0)
    0xce9: vce9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfe: vcfe(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vce9(0xffffffffffffffffffffffffffffffffffffffff)
    0xcff: vcff = AND vcfe(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vce8
    0xd00: vd00(0x1) = CONST 
    0xd02: vd02(0xa0) = CONST 
    0xd04: vd04(0x2) = CONST 
    0xd06: vd06(0x10000000000000000000000000000000000000000) = EXP vd04(0x2), vd02(0xa0)
    0xd07: vd07(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd06(0x10000000000000000000000000000000000000000), vd00(0x1)
    0xd0b: vd0b = AND vd07(0xffffffffffffffffffffffffffffffffffffffff), v3be
    0xd0f: vd0f = OR vd0b, vcff
    0xd11: SSTORE vce5(0x0), vd0f
    0xd12: JUMP v3b0(0x9d3e)

    Begin block 0x9d3e
    prev=[0xca8], succ=[]
    =================================
    0x9d3f: STOP 

}

function lockedFor(address)() public {
    Begin block 0x3c3
    prev=[], succ=[0x3ca, 0x3ce]
    =================================
    0x3c4: v3c4 = CALLVALUE 
    0x3c5: v3c5 = ISZERO v3c4
    0x3c6: v3c6(0x3ce) = CONST 
    0x3c9: JUMPI v3c6(0x3ce), v3c5

    Begin block 0x3ca
    prev=[0x3c3], succ=[]
    =================================
    0x3ca: v3ca(0x0) = CONST 
    0x3cd: REVERT v3ca(0x0), v3ca(0x0)

    Begin block 0x3ce
    prev=[0x3c3], succ=[0xd13]
    =================================
    0x3cf: v3cf(0x9d5f) = CONST 
    0x3d2: v3d2(0x1) = CONST 
    0x3d4: v3d4(0xa0) = CONST 
    0x3d6: v3d6(0x2) = CONST 
    0x3d8: v3d8(0x10000000000000000000000000000000000000000) = EXP v3d6(0x2), v3d4(0xa0)
    0x3d9: v3d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d8(0x10000000000000000000000000000000000000000), v3d2(0x1)
    0x3da: v3da(0x4) = CONST 
    0x3dc: v3dc = CALLDATALOAD v3da(0x4)
    0x3dd: v3dd = AND v3dc, v3d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x3de: v3de(0xd13) = CONST 
    0x3e1: JUMP v3de(0xd13)

    Begin block 0xd13
    prev=[0x3ce], succ=[0x9d5f]
    =================================
    0xd14: vd14(0x5) = CONST 
    0xd16: vd16(0x20) = CONST 
    0xd18: MSTORE vd16(0x20), vd14(0x5)
    0xd19: vd19(0x0) = CONST 
    0xd1d: MSTORE vd19(0x0), v3dd
    0xd1e: vd1e(0x40) = CONST 
    0xd21: vd21 = SHA3 vd19(0x0), vd1e(0x40)
    0xd22: vd22 = SLOAD vd21
    0xd24: JUMP v3cf(0x9d5f)

    Begin block 0x9d5f
    prev=[0xd13], succ=[]
    =================================
    0x9d60: v9d60(0x40) = CONST 
    0x9d62: v9d62 = MLOAD v9d60(0x40)
    0x9d65: MSTORE v9d62, vd22
    0x9d66: v9d66(0x20) = CONST 
    0x9d68: v9d68 = ADD v9d66(0x20), v9d62
    0x9d69: v9d69(0x40) = CONST 
    0x9d6b: v9d6b = MLOAD v9d69(0x40)
    0x9d6e: v9d6e = SUB v9d68, v9d6b
    0x9d70: RETURN v9d6b, v9d6e

}

function 0x3e2(v3e2arg0, v3e2arg1) private {
    Begin block 0x3e2
    prev=[], succ=[0x402, 0x45c]
    =================================
    0x3e3: v3e3(0x1) = CONST 
    0x3e5: v3e5(0xa0) = CONST 
    0x3e7: v3e7(0x2) = CONST 
    0x3e9: v3e9(0x10000000000000000000000000000000000000000) = EXP v3e7(0x2), v3e5(0xa0)
    0x3ea: v3ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e9(0x10000000000000000000000000000000000000000), v3e3(0x1)
    0x3eb: v3eb = CALLER 
    0x3ec: v3ec = AND v3eb, v3ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ed: v3ed(0x0) = CONST 
    0x3f1: MSTORE v3ed(0x0), v3ec
    0x3f2: v3f2(0x2) = CONST 
    0x3f4: v3f4(0x20) = CONST 
    0x3f6: MSTORE v3f4(0x20), v3f2(0x2)
    0x3f7: v3f7(0x40) = CONST 
    0x3fa: v3fa = SHA3 v3ed(0x0), v3f7(0x40)
    0x3fb: v3fb = SLOAD v3fa
    0x3fc: v3fc = ISZERO v3fb
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe(0x45c) = CONST 
    0x401: JUMPI v3fe(0x45c), v3fd

    Begin block 0x402
    prev=[0x3e2], succ=[0x412]
    =================================
    0x402: v402(0x1) = CONST 
    0x405: v405 = SLOAD v402(0x1)
    0x408: v408 = ADD v402(0x1), v405
    0x409: v409(0x412) = CONST 
    0x40e: v40e(0xd25) = CONST 
    0x411: CALLPRIVATE v40e(0xd25), v408, v402(0x1), v409(0x412)

    Begin block 0x412
    prev=[0x402], succ=[0x45c]
    =================================
    0x414: v414(0x0) = CONST 
    0x418: MSTORE v414(0x0), v402(0x1)
    0x419: v419(0x20) = CONST 
    0x41d: v41d = SHA3 v414(0x0), v419(0x20)
    0x421: v421 = ADD v41d, v405
    0x423: v423 = SLOAD v421
    0x424: v424(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x439: v439(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v424(0xffffffffffffffffffffffffffffffffffffffff)
    0x43a: v43a = AND v439(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v423
    0x43b: v43b = CALLER 
    0x43c: v43c(0x1) = CONST 
    0x43e: v43e(0xa0) = CONST 
    0x440: v440(0x2) = CONST 
    0x442: v442(0x10000000000000000000000000000000000000000) = EXP v440(0x2), v43e(0xa0)
    0x443: v443(0xffffffffffffffffffffffffffffffffffffffff) = SUB v442(0x10000000000000000000000000000000000000000), v43c(0x1)
    0x444: v444 = AND v443(0xffffffffffffffffffffffffffffffffffffffff), v43b
    0x447: v447 = OR v444, v43a
    0x44a: SSTORE v421, v447
    0x44b: v44b(0x1) = CONST 
    0x44d: v44d = SLOAD v44b(0x1)
    0x450: MSTORE v414(0x0), v444
    0x451: v451(0x2) = CONST 
    0x455: MSTORE v419(0x20), v451(0x2)
    0x456: v456(0x40) = CONST 
    0x45a: v45a = SHA3 v414(0x0), v456(0x40)
    0x45b: SSTORE v45a, v44d
    0x1b4e: v1b4e(0x45c) = CONST 
    0x1b6e: JUMP v1b4e(0x45c)

    Begin block 0x45c
    prev=[0x3e2, 0x412], succ=[0x482, 0x4d3]
    =================================
    0x45d: v45d(0x1) = CONST 
    0x45f: v45f(0xa0) = CONST 
    0x461: v461(0x2) = CONST 
    0x463: v463(0x10000000000000000000000000000000000000000) = EXP v461(0x2), v45f(0xa0)
    0x464: v464(0xffffffffffffffffffffffffffffffffffffffff) = SUB v463(0x10000000000000000000000000000000000000000), v45d(0x1)
    0x465: v465 = CALLER 
    0x466: v466 = AND v465, v464(0xffffffffffffffffffffffffffffffffffffffff)
    0x467: v467(0x0) = CONST 
    0x46b: MSTORE v467(0x0), v466
    0x46c: v46c(0x3) = CONST 
    0x46e: v46e(0x20) = CONST 
    0x470: MSTORE v46e(0x20), v46c(0x3)
    0x471: v471(0x40) = CONST 
    0x474: v474 = SHA3 v467(0x0), v471(0x40)
    0x476: v476 = SLOAD v474
    0x477: v477 = CALLVALUE 
    0x478: v478 = ADD v477, v476
    0x47a: SSTORE v474, v478
    0x47c: v47c = GT v3e2arg0, v467(0x0)
    0x47d: v47d = ISZERO v47c
    0x47e: v47e(0x4d3) = CONST 
    0x481: JUMPI v47e(0x4d3), v47d

    Begin block 0x482
    prev=[0x45c], succ=[0x4a4, 0x4a8]
    =================================
    0x482: v482(0x1) = CONST 
    0x484: v484(0xa0) = CONST 
    0x486: v486(0x2) = CONST 
    0x488: v488(0x10000000000000000000000000000000000000000) = EXP v486(0x2), v484(0xa0)
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffff) = SUB v488(0x10000000000000000000000000000000000000000), v482(0x1)
    0x48a: v48a = CALLER 
    0x48b: v48b = AND v48a, v489(0xffffffffffffffffffffffffffffffffffffffff)
    0x48c: v48c(0x0) = CONST 
    0x490: MSTORE v48c(0x0), v48b
    0x491: v491(0x4) = CONST 
    0x493: v493(0x20) = CONST 
    0x495: MSTORE v493(0x20), v491(0x4)
    0x496: v496(0x40) = CONST 
    0x499: v499 = SHA3 v48c(0x0), v496(0x40)
    0x49a: v49a = SLOAD v499
    0x49b: v49b = TIMESTAMP 
    0x49d: v49d = ADD v3e2arg0, v49b
    0x49f: v49f = LT v49a, v49d
    0x4a0: v4a0(0x4a8) = CONST 
    0x4a3: JUMPI v4a0(0x4a8), v49f

    Begin block 0x4a4
    prev=[0x482], succ=[]
    =================================
    0x4a4: v4a4(0x0) = CONST 
    0x4a7: REVERT v4a4(0x0), v4a4(0x0)

    Begin block 0x4a8
    prev=[0x482], succ=[0x4d3]
    =================================
    0x4a9: v4a9(0x1) = CONST 
    0x4ab: v4ab(0xa0) = CONST 
    0x4ad: v4ad(0x2) = CONST 
    0x4af: v4af(0x10000000000000000000000000000000000000000) = EXP v4ad(0x2), v4ab(0xa0)
    0x4b0: v4b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4af(0x10000000000000000000000000000000000000000), v4a9(0x1)
    0x4b1: v4b1 = CALLER 
    0x4b2: v4b2 = AND v4b1, v4b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b3: v4b3(0x0) = CONST 
    0x4b7: MSTORE v4b3(0x0), v4b2
    0x4b8: v4b8(0x4) = CONST 
    0x4ba: v4ba(0x20) = CONST 
    0x4be: MSTORE v4ba(0x20), v4b8(0x4)
    0x4bf: v4bf(0x40) = CONST 
    0x4c3: v4c3 = SHA3 v4b3(0x0), v4bf(0x40)
    0x4c4: v4c4 = TIMESTAMP 
    0x4c6: v4c6 = ADD v3e2arg0, v4c4
    0x4c8: SSTORE v4c3, v4c6
    0x4c9: v4c9(0x5) = CONST 
    0x4cd: MSTORE v4ba(0x20), v4c9(0x5)
    0x4cf: v4cf = SHA3 v4b3(0x0), v4bf(0x40)
    0x4d2: SSTORE v4cf, v3e2arg0
    0x254e: v254e(0x4d3) = CONST 
    0x256e: JUMP v254e(0x4d3)

    Begin block 0x4d3
    prev=[0x45c, 0x4a8], succ=[]
    =================================
    0x4d4: v4d4(0x1) = CONST 
    0x4d6: v4d6(0xa0) = CONST 
    0x4d8: v4d8(0x2) = CONST 
    0x4da: v4da(0x10000000000000000000000000000000000000000) = EXP v4d8(0x2), v4d6(0xa0)
    0x4db: v4db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4da(0x10000000000000000000000000000000000000000), v4d4(0x1)
    0x4dc: v4dc = CALLER 
    0x4dd: v4dd = AND v4dc, v4db(0xffffffffffffffffffffffffffffffffffffffff)
    0x4de: v4de(0x0) = CONST 
    0x4e2: MSTORE v4de(0x0), v4dd
    0x4e3: v4e3(0x4) = CONST 
    0x4e5: v4e5(0x20) = CONST 
    0x4e9: MSTORE v4e5(0x20), v4e3(0x4)
    0x4ea: v4ea(0x40) = CONST 
    0x4ee: v4ee = SHA3 v4de(0x0), v4ea(0x40)
    0x4ef: v4ef = SLOAD v4ee
    0x4f0: v4f0(0x5) = CONST 
    0x4f4: MSTORE v4e5(0x20), v4f0(0x5)
    0x4f8: v4f8 = SHA3 v4de(0x0), v4ea(0x40)
    0x4f9: v4f9 = SLOAD v4f8
    0x4fa: v4fa = CALLVALUE 
    0x4fd: v4fd(0x546e28dd511591f394bb0248c3e45a03fbf554ebb1f92c550f61b1fdd502b62e) = CONST 
    0x521: v521 = MLOAD v4ea(0x40)
    0x524: MSTORE v521, v4ef
    0x525: v525(0x20) = CONST 
    0x528: v528 = ADD v521, v525(0x20)
    0x529: MSTORE v528, v4f9
    0x52a: v52a(0x40) = CONST 
    0x52e: v52e = ADD v52a(0x40), v521
    0x530: v530 = MLOAD v52a(0x40)
    0x533: v533 = SUB v52e, v530
    0x535: LOG3 v530, v533, v4fd(0x546e28dd511591f394bb0248c3e45a03fbf554ebb1f92c550f61b1fdd502b62e), v4dd, v4fa
    0x537: RETURNPRIVATE v3e2arg1

}

function 0x538(v538arg0, v538arg1) private {
    Begin block 0x538
    prev=[], succ=[0x55b, 0x55f]
    =================================
    0x539: v539(0x1) = CONST 
    0x53b: v53b(0xa0) = CONST 
    0x53d: v53d(0x2) = CONST 
    0x53f: v53f(0x10000000000000000000000000000000000000000) = EXP v53d(0x2), v53b(0xa0)
    0x540: v540(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53f(0x10000000000000000000000000000000000000000), v539(0x1)
    0x542: v542 = AND v538arg0, v540(0xffffffffffffffffffffffffffffffffffffffff)
    0x543: v543(0x0) = CONST 
    0x547: MSTORE v543(0x0), v542
    0x548: v548(0x3) = CONST 
    0x54a: v54a(0x20) = CONST 
    0x54c: MSTORE v54a(0x20), v548(0x3)
    0x54d: v54d(0x40) = CONST 
    0x550: v550 = SHA3 v543(0x0), v54d(0x40)
    0x551: v551 = SLOAD v550
    0x556: v556 = GT v551, v543(0x0)
    0x557: v557(0x55f) = CONST 
    0x55a: JUMPI v557(0x55f), v556

    Begin block 0x55b
    prev=[0x538], succ=[]
    =================================
    0x55b: v55b(0x0) = CONST 
    0x55e: REVERT v55b(0x0), v55b(0x0)

    Begin block 0x55f
    prev=[0x538], succ=[0x58d, 0x641]
    =================================
    0x560: v560(0x1) = CONST 
    0x562: v562(0xa0) = CONST 
    0x564: v564(0x2) = CONST 
    0x566: v566(0x10000000000000000000000000000000000000000) = EXP v564(0x2), v562(0xa0)
    0x567: v567(0xffffffffffffffffffffffffffffffffffffffff) = SUB v566(0x10000000000000000000000000000000000000000), v560(0x1)
    0x569: v569 = AND v538arg0, v567(0xffffffffffffffffffffffffffffffffffffffff)
    0x56a: v56a(0x0) = CONST 
    0x56e: MSTORE v56a(0x0), v569
    0x56f: v56f(0x3) = CONST 
    0x571: v571(0x20) = CONST 
    0x575: MSTORE v571(0x20), v56f(0x3)
    0x576: v576(0x40) = CONST 
    0x57a: v57a = SHA3 v56a(0x0), v576(0x40)
    0x57d: SSTORE v57a, v56a(0x0)
    0x57e: v57e(0x4) = CONST 
    0x582: MSTORE v571(0x20), v57e(0x4)
    0x584: v584 = SHA3 v56a(0x0), v576(0x40)
    0x585: v585 = SLOAD v584
    0x586: v586 = TIMESTAMP 
    0x587: v587 = LT v586, v585
    0x588: v588 = ISZERO v587
    0x589: v589(0x641) = CONST 
    0x58c: JUMPI v589(0x641), v588

    Begin block 0x58d
    prev=[0x55f], succ=[0x5a8, 0x5ac]
    =================================
    0x58e: v58e(0x1) = CONST 
    0x590: v590(0xa0) = CONST 
    0x592: v592(0x2) = CONST 
    0x594: v594(0x10000000000000000000000000000000000000000) = EXP v592(0x2), v590(0xa0)
    0x595: v595(0xffffffffffffffffffffffffffffffffffffffff) = SUB v594(0x10000000000000000000000000000000000000000), v58e(0x1)
    0x596: v596 = AND v595(0xffffffffffffffffffffffffffffffffffffffff), v538arg0
    0x597: v597 = CALLER 
    0x598: v598(0x1) = CONST 
    0x59a: v59a(0xa0) = CONST 
    0x59c: v59c(0x2) = CONST 
    0x59e: v59e(0x10000000000000000000000000000000000000000) = EXP v59c(0x2), v59a(0xa0)
    0x59f: v59f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59e(0x10000000000000000000000000000000000000000), v598(0x1)
    0x5a0: v5a0 = AND v59f(0xffffffffffffffffffffffffffffffffffffffff), v597
    0x5a1: v5a1 = EQ v5a0, v596
    0x5a2: v5a2 = ISZERO v5a1
    0x5a3: v5a3 = ISZERO v5a2
    0x5a4: v5a4(0x5ac) = CONST 
    0x5a7: JUMPI v5a4(0x5ac), v5a3

    Begin block 0x5a8
    prev=[0x58d], succ=[]
    =================================
    0x5a8: v5a8(0x0) = CONST 
    0x5ab: REVERT v5a8(0x0), v5a8(0x0)

    Begin block 0x5ac
    prev=[0x58d], succ=[0x5e4, 0x5e8]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5af: v5af = SLOAD v5ad(0x0)
    0x5b0: v5b0(0x64) = CONST 
    0x5b2: v5b2(0xa) = CONST 
    0x5b5: v5b5 = MUL v551, v5b2(0xa)
    0x5b6: v5b6 = DIV v5b5, v5b0(0x64)
    0x5b9: v5b9(0x1) = CONST 
    0x5bb: v5bb(0xa0) = CONST 
    0x5bd: v5bd(0x2) = CONST 
    0x5bf: v5bf(0x10000000000000000000000000000000000000000) = EXP v5bd(0x2), v5bb(0xa0)
    0x5c0: v5c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5bf(0x10000000000000000000000000000000000000000), v5b9(0x1)
    0x5c1: v5c1 = AND v5c0(0xffffffffffffffffffffffffffffffffffffffff), v5af
    0x5c2: v5c2(0x8fc) = CONST 
    0x5c6: v5c6 = ISZERO v5b6
    0x5c7: v5c7 = MUL v5c6, v5c2(0x8fc)
    0x5c9: v5c9(0x40) = CONST 
    0x5cb: v5cb = MLOAD v5c9(0x40)
    0x5cc: v5cc(0x0) = CONST 
    0x5ce: v5ce(0x40) = CONST 
    0x5d0: v5d0 = MLOAD v5ce(0x40)
    0x5d3: v5d3 = SUB v5cb, v5d0
    0x5d8: v5d8 = CALL v5c7, v5c1, v5b6, v5d0, v5d3, v5d0, v5cc(0x0)
    0x5de: v5de = ISZERO v5d8
    0x5df: v5df = ISZERO v5de
    0x5e0: v5e0(0x5e8) = CONST 
    0x5e3: JUMPI v5e0(0x5e8), v5df

    Begin block 0x5e4
    prev=[0x5ac], succ=[]
    =================================
    0x5e4: v5e4(0x0) = CONST 
    0x5e7: REVERT v5e4(0x0), v5e4(0x0)

    Begin block 0x5e8
    prev=[0x5ac], succ=[0x641]
    =================================
    0x5e9: v5e9(0x1) = CONST 
    0x5eb: v5eb(0xa0) = CONST 
    0x5ed: v5ed(0x2) = CONST 
    0x5ef: v5ef(0x10000000000000000000000000000000000000000) = EXP v5ed(0x2), v5eb(0xa0)
    0x5f0: v5f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ef(0x10000000000000000000000000000000000000000), v5e9(0x1)
    0x5f2: v5f2 = AND v538arg0, v5f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f3: v5f3(0x0) = CONST 
    0x5f7: MSTORE v5f3(0x0), v5f2
    0x5f8: v5f8(0x4) = CONST 
    0x5fa: v5fa(0x20) = CONST 
    0x5fc: MSTORE v5fa(0x20), v5f8(0x4)
    0x5fd: v5fd(0x40) = CONST 
    0x602: v602 = SHA3 v5f3(0x0), v5fd(0x40)
    0x603: v603 = SLOAD v602
    0x607: v607 = SUB v551, v5b6
    0x60c: v60c(0xc1e1261fb62788fd4036ae7b01d7139f3523dac26e0c98f808154bfa20289fb1) = CONST 
    0x62e: v62e = TIMESTAMP 
    0x630: v630 = SUB v603, v62e
    0x632: v632 = MLOAD v5fd(0x40)
    0x635: MSTORE v632, v630
    0x636: v636(0x20) = CONST 
    0x638: v638 = ADD v636(0x20), v632
    0x639: v639(0x40) = CONST 
    0x63b: v63b = MLOAD v639(0x40)
    0x63e: v63e = SUB v638, v63b
    0x640: LOG3 v63b, v63e, v60c(0xc1e1261fb62788fd4036ae7b01d7139f3523dac26e0c98f808154bfa20289fb1), v5f2, v5b6
    0x2f4e: v2f4e(0x641) = CONST 
    0x2f6e: JUMP v2f4e(0x641)

    Begin block 0x641
    prev=[0x55f, 0x5e8], succ=[0x66e, 0x672]
    =================================
    0x641_0x2: v641_2 = PHI v551, v607
    0x642: v642(0x1) = CONST 
    0x644: v644(0xa0) = CONST 
    0x646: v646(0x2) = CONST 
    0x648: v648(0x10000000000000000000000000000000000000000) = EXP v646(0x2), v644(0xa0)
    0x649: v649(0xffffffffffffffffffffffffffffffffffffffff) = SUB v648(0x10000000000000000000000000000000000000000), v642(0x1)
    0x64b: v64b = AND v538arg0, v649(0xffffffffffffffffffffffffffffffffffffffff)
    0x64d: v64d = ISZERO v641_2
    0x64e: v64e(0x8fc) = CONST 
    0x651: v651 = MUL v64e(0x8fc), v64d
    0x653: v653(0x40) = CONST 
    0x655: v655 = MLOAD v653(0x40)
    0x656: v656(0x0) = CONST 
    0x658: v658(0x40) = CONST 
    0x65a: v65a = MLOAD v658(0x40)
    0x65d: v65d = SUB v655, v65a
    0x662: v662 = CALL v651, v64b, v641_2, v65a, v65d, v65a, v656(0x0)
    0x668: v668 = ISZERO v662
    0x669: v669 = ISZERO v668
    0x66a: v66a(0x672) = CONST 
    0x66d: JUMPI v66a(0x672), v669

    Begin block 0x66e
    prev=[0x641], succ=[]
    =================================
    0x66e: v66e(0x0) = CONST 
    0x671: REVERT v66e(0x0), v66e(0x0)

    Begin block 0x672
    prev=[0x641], succ=[0x6e4, 0x6e8]
    =================================
    0x672_0x2: v672_2 = PHI v551, v607
    0x673: v673(0x1) = CONST 
    0x675: v675(0xa0) = CONST 
    0x677: v677(0x2) = CONST 
    0x679: v679(0x10000000000000000000000000000000000000000) = EXP v677(0x2), v675(0xa0)
    0x67a: v67a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v679(0x10000000000000000000000000000000000000000), v673(0x1)
    0x67c: v67c = AND v538arg0, v67a(0xffffffffffffffffffffffffffffffffffffffff)
    0x67d: v67d(0x0) = CONST 
    0x681: MSTORE v67d(0x0), v67c
    0x682: v682(0x5) = CONST 
    0x684: v684(0x20) = CONST 
    0x686: MSTORE v684(0x20), v682(0x5)
    0x687: v687(0x40) = CONST 
    0x68c: v68c = SHA3 v67d(0x0), v687(0x40)
    0x68d: v68d = SLOAD v68c
    0x691: v691(0xc41da1859b2b5cb2da142b9f7a09e5e4d5c22939f9886610d9dbae046f6355eb) = CONST 
    0x6b4: v6b4 = MLOAD v687(0x40)
    0x6b7: MSTORE v6b4, v68d
    0x6b8: v6b8(0x20) = CONST 
    0x6ba: v6ba = ADD v6b8(0x20), v6b4
    0x6bb: v6bb(0x40) = CONST 
    0x6bd: v6bd = MLOAD v6bb(0x40)
    0x6c0: v6c0 = SUB v6ba, v6bd
    0x6c2: LOG3 v6bd, v6c0, v691(0xc41da1859b2b5cb2da142b9f7a09e5e4d5c22939f9886610d9dbae046f6355eb), v67c, v672_2
    0x6c4: v6c4(0x1) = CONST 
    0x6c6: v6c6(0xa0) = CONST 
    0x6c8: v6c8(0x2) = CONST 
    0x6ca: v6ca(0x10000000000000000000000000000000000000000) = EXP v6c8(0x2), v6c6(0xa0)
    0x6cb: v6cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ca(0x10000000000000000000000000000000000000000), v6c4(0x1)
    0x6cd: v6cd = AND v538arg0, v6cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0x2) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: MSTORE v6d5(0x20), v6d3(0x2)
    0x6d8: v6d8(0x40) = CONST 
    0x6db: v6db = SHA3 v6ce(0x0), v6d8(0x40)
    0x6dc: v6dc = SLOAD v6db
    0x6df: v6df = GT v6dc, v6ce(0x0)
    0x6e0: v6e0(0x6e8) = CONST 
    0x6e3: JUMPI v6e0(0x6e8), v6df

    Begin block 0x6e4
    prev=[0x672], succ=[]
    =================================
    0x6e4: v6e4(0x0) = CONST 
    0x6e7: REVERT v6e4(0x0), v6e4(0x0)

    Begin block 0x6e8
    prev=[0x672], succ=[0x6f6, 0x79c]
    =================================
    0x6e9: v6e9(0x1) = CONST 
    0x6ec: v6ec = SLOAD v6e9(0x1)
    0x6ef: v6ef = ADD v6dc, v6e9(0x1)
    0x6f0: v6f0 = LT v6ef, v6ec
    0x6f1: v6f1 = ISZERO v6f0
    0x6f2: v6f2(0x79c) = CONST 
    0x6f5: JUMPI v6f2(0x79c), v6f1

    Begin block 0x6f6
    prev=[0x6e8], succ=[0x706, 0x707]
    =================================
    0x6f6: v6f6(0x1) = CONST 
    0x6f9: v6f9 = SLOAD v6f6(0x1)
    0x6fa: v6fa(0x0) = CONST 
    0x6fc: v6fc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v6fa(0x0)
    0x6fe: v6fe = ADD v6f9, v6fc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x701: v701 = LT v6fe, v6f9
    0x702: v702(0x707) = CONST 
    0x705: JUMPI v702(0x707), v701

    Begin block 0x706
    prev=[0x6f6], succ=[]
    =================================
    0x706: THROW 

    Begin block 0x707
    prev=[0x6f6], succ=[0x730, 0x731]
    =================================
    0x708: v708(0x0) = CONST 
    0x70c: MSTORE v708(0x0), v6f6(0x1)
    0x70d: v70d(0x20) = CONST 
    0x711: v711 = SHA3 v708(0x0), v70d(0x20)
    0x712: v712 = ADD v711, v6fe
    0x713: v713 = SLOAD v712
    0x714: v714(0x1) = CONST 
    0x717: v717 = SLOAD v714(0x1)
    0x718: v718(0x1) = CONST 
    0x71a: v71a(0xa0) = CONST 
    0x71c: v71c(0x2) = CONST 
    0x71e: v71e(0x10000000000000000000000000000000000000000) = EXP v71c(0x2), v71a(0xa0)
    0x71f: v71f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71e(0x10000000000000000000000000000000000000000), v718(0x1)
    0x722: v722 = AND v713, v71f(0xffffffffffffffffffffffffffffffffffffffff)
    0x724: v724(0x0) = CONST 
    0x726: v726(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v724(0x0)
    0x728: v728 = ADD v6dc, v726(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x72b: v72b = LT v728, v717
    0x72c: v72c(0x731) = CONST 
    0x72f: JUMPI v72c(0x731), v72b

    Begin block 0x730
    prev=[0x707], succ=[]
    =================================
    0x730: THROW 

    Begin block 0x731
    prev=[0x707], succ=[0x775, 0x776]
    =================================
    0x733: v733(0x0) = CONST 
    0x735: MSTORE v733(0x0), v714(0x1)
    0x736: v736(0x20) = CONST 
    0x738: v738(0x0) = CONST 
    0x73a: v73a = SHA3 v738(0x0), v736(0x20)
    0x73c: v73c = ADD v728, v73a
    0x73d: v73d(0x0) = CONST 
    0x73f: v73f(0x100) = CONST 
    0x742: v742(0x1) = EXP v73f(0x100), v73d(0x0)
    0x744: v744 = SLOAD v73c
    0x746: v746(0x1) = CONST 
    0x748: v748(0xa0) = CONST 
    0x74a: v74a(0x2) = CONST 
    0x74c: v74c(0x10000000000000000000000000000000000000000) = EXP v74a(0x2), v748(0xa0)
    0x74d: v74d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74c(0x10000000000000000000000000000000000000000), v746(0x1)
    0x74e: v74e(0xffffffffffffffffffffffffffffffffffffffff) = MUL v74d(0xffffffffffffffffffffffffffffffffffffffff), v742(0x1)
    0x74f: v74f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v74e(0xffffffffffffffffffffffffffffffffffffffff)
    0x750: v750 = AND v74f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v744
    0x753: v753(0x1) = CONST 
    0x755: v755(0xa0) = CONST 
    0x757: v757(0x2) = CONST 
    0x759: v759(0x10000000000000000000000000000000000000000) = EXP v757(0x2), v755(0xa0)
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v759(0x10000000000000000000000000000000000000000), v753(0x1)
    0x75b: v75b = AND v75a(0xffffffffffffffffffffffffffffffffffffffff), v722
    0x75c: v75c = MUL v75b, v742(0x1)
    0x75d: v75d = OR v75c, v750
    0x75f: SSTORE v73c, v75d
    0x762: v762(0x2) = CONST 
    0x764: v764(0x0) = CONST 
    0x766: v766(0x1) = CONST 
    0x76a: v76a = SUB v6dc, v766(0x1)
    0x76c: v76c = SLOAD v766(0x1)
    0x76e: v76e = LT v76a, v76c
    0x76f: v76f = ISZERO v76e
    0x770: v770 = ISZERO v76f
    0x771: v771(0x776) = CONST 
    0x774: JUMPI v771(0x776), v770

    Begin block 0x775
    prev=[0x731], succ=[]
    =================================
    0x775: THROW 

    Begin block 0x776
    prev=[0x731], succ=[0x79c]
    =================================
    0x777: v777(0x0) = CONST 
    0x77b: MSTORE v777(0x0), v766(0x1)
    0x77c: v77c(0x20) = CONST 
    0x780: v780 = SHA3 v777(0x0), v77c(0x20)
    0x783: v783 = ADD v76a, v780
    0x784: v784 = SLOAD v783
    0x785: v785(0x1) = CONST 
    0x787: v787(0xa0) = CONST 
    0x789: v789(0x2) = CONST 
    0x78b: v78b(0x10000000000000000000000000000000000000000) = EXP v789(0x2), v787(0xa0)
    0x78c: v78c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78b(0x10000000000000000000000000000000000000000), v785(0x1)
    0x78d: v78d = AND v78c(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x78f: MSTORE v764(0x0), v78d
    0x791: v791 = ADD v764(0x0), v77c(0x20)
    0x795: MSTORE v791, v762(0x2)
    0x796: v796(0x40) = CONST 
    0x798: v798 = ADD v796(0x40), v764(0x0)
    0x79a: v79a = SHA3 v777(0x0), v798
    0x79b: SSTORE v79a, v6dc
    0x394e: v394e(0x79c) = CONST 
    0x396e: JUMP v394e(0x79c)

    Begin block 0x79c
    prev=[0x6e8, 0x776], succ=[0x7af]
    =================================
    0x79d: v79d(0x1) = CONST 
    0x7a0: v7a0 = SLOAD v79d(0x1)
    0x7a2: v7a2(0x7af) = CONST 
    0x7a6: v7a6(0x0) = CONST 
    0x7a8: v7a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v7a6(0x0)
    0x7aa: v7aa = ADD v7a0, v7a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x7ab: v7ab(0xd25) = CONST 
    0x7ae: CALLPRIVATE v7ab(0xd25), v7aa, v79d(0x1), v7a2(0x7af)

    Begin block 0x7af
    prev=[0x79c], succ=[]
    =================================
    0x7b4: v7b4(0x1) = CONST 
    0x7b6: v7b6(0xa0) = CONST 
    0x7b8: v7b8(0x2) = CONST 
    0x7ba: v7ba(0x10000000000000000000000000000000000000000) = EXP v7b8(0x2), v7b6(0xa0)
    0x7bb: v7bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ba(0x10000000000000000000000000000000000000000), v7b4(0x1)
    0x7bc: v7bc = AND v7bb(0xffffffffffffffffffffffffffffffffffffffff), v538arg0
    0x7bd: v7bd(0x0) = CONST 
    0x7c1: MSTORE v7bd(0x0), v7bc
    0x7c2: v7c2(0x3) = CONST 
    0x7c4: v7c4(0x20) = CONST 
    0x7c8: MSTORE v7c4(0x20), v7c2(0x3)
    0x7c9: v7c9(0x40) = CONST 
    0x7cd: v7cd = SHA3 v7bd(0x0), v7c9(0x40)
    0x7d0: SSTORE v7cd, v7bd(0x0)
    0x7d1: v7d1(0x4) = CONST 
    0x7d4: MSTORE v7c4(0x20), v7d1(0x4)
    0x7d7: v7d7 = SHA3 v7bd(0x0), v7c9(0x40)
    0x7da: SSTORE v7d7, v7bd(0x0)
    0x7db: v7db(0x5) = CONST 
    0x7de: MSTORE v7c4(0x20), v7db(0x5)
    0x7e1: v7e1 = SHA3 v7bd(0x0), v7c9(0x40)
    0x7e4: SSTORE v7e1, v7bd(0x0)
    0x7e5: v7e5(0x2) = CONST 
    0x7e9: MSTORE v7c4(0x20), v7e5(0x2)
    0x7eb: v7eb = SHA3 v7bd(0x0), v7c9(0x40)
    0x7ec: SSTORE v7eb, v7bd(0x0)
    0x7ed: RETURNPRIVATE v538arg1

}

function 0x901(v901arg0) private {
    Begin block 0x901
    prev=[], succ=[0x9e7e]
    =================================
    0x902: v902(0x1) = CONST 
    0x904: v904 = SLOAD v902(0x1)
    0x434e: v434e(0x9e7e) = CONST 
    0x436e: JUMP v434e(0x9e7e)

    Begin block 0x9e7e
    prev=[0x901], succ=[]
    =================================
    0x9e80: RETURNPRIVATE v901arg0, v904

}

function 0x9bc(v9bcarg0) private {
    Begin block 0x9bc
    prev=[], succ=[0x9d90]
    =================================
    0x9bd: v9bd(0x9d90) = CONST 
    0x9c0: v9c0 = CALLER 
    0x9c1: v9c1(0x538) = CONST 
    0x9c4: CALLPRIVATE v9c1(0x538), v9c0, v9bd(0x9d90)

    Begin block 0x9d90
    prev=[0x9bc], succ=[]
    =================================
    0x9d91: RETURNPRIVATE v9bcarg0

}

function 0x9c7(v9c7arg0) private {
    Begin block 0x9c7
    prev=[], succ=[0x9db1]
    =================================
    0x9c8: v9c8(0x9db1) = CONST 
    0x9cb: v9cb(0x5a39a80) = CONST 
    0x9d0: v9d0(0x3e2) = CONST 
    0x9d3: CALLPRIVATE v9d0(0x3e2), v9cb(0x5a39a80), v9c8(0x9db1)

    Begin block 0x9db1
    prev=[0x9c7], succ=[]
    =================================
    0x9db2: RETURNPRIVATE v9c7arg0

}

function 0x9d4(v9d4arg0) private {
    Begin block 0x9d4
    prev=[], succ=[0x9dd2]
    =================================
    0x9d5: v9d5(0x9dd2) = CONST 
    0x9d8: v9d8(0x3c26700) = CONST 
    0x9dd: v9dd(0x3e2) = CONST 
    0x9e0: CALLPRIVATE v9dd(0x3e2), v9d8(0x3c26700), v9d5(0x9dd2)

    Begin block 0x9dd2
    prev=[0x9d4], succ=[]
    =================================
    0x9dd3: RETURNPRIVATE v9d4arg0

}

function 0x9e1(v9e1arg0) private {
    Begin block 0x9e1
    prev=[], succ=[0x9df3]
    =================================
    0x9e2: v9e2(0x9df3) = CONST 
    0x9e5: v9e5(0x1e13380) = CONST 
    0x9ea: v9ea(0x3e2) = CONST 
    0x9ed: CALLPRIVATE v9ea(0x3e2), v9e5(0x1e13380), v9e2(0x9df3)

    Begin block 0x9df3
    prev=[0x9e1], succ=[]
    =================================
    0x9df4: RETURNPRIVATE v9e1arg0

}

function 0xd25(vd25arg0, vd25arg1, vd25arg2) private {
    Begin block 0xd25
    prev=[], succ=[0xd33, 0x9e14]
    =================================
    0xd27: vd27 = SLOAD vd25arg1
    0xd2a: SSTORE vd25arg1, vd25arg0
    0xd2d: vd2d = ISZERO vd27
    0xd2e: vd2e = GT vd2d, vd25arg0
    0xd2f: vd2f(0x9e14) = CONST 
    0xd32: JUMPI vd2f(0x9e14), vd2e

    Begin block 0xd33
    prev=[0xd25], succ=[0x9e38]
    =================================
    0xd33: vd33(0x0) = CONST 
    0xd37: MSTORE vd33(0x0), vd25arg1
    0xd38: vd38(0x20) = CONST 
    0xd3b: vd3b = SHA3 vd33(0x0), vd38(0x20)
    0xd3c: vd3c(0x9e38) = CONST 
    0xd41: vd41 = ADD vd3b, vd27
    0xd44: vd44 = ADD vd25arg0, vd3b
    0xd45: vd45(0xd4e) = CONST 
    0xd48: vd48_0 = CALLPRIVATE vd45(0xd4e), vd44, vd41, vd3c(0x9e38)

    Begin block 0x9e38
    prev=[0xd33], succ=[]
    =================================
    0x9e3c: RETURNPRIVATE vd25arg2

    Begin block 0x9e14
    prev=[0xd25], succ=[]
    =================================
    0x9e18: RETURNPRIVATE vd25arg2

}

function 0xd4e(vd4earg0, vd4earg1, vd4earg2) private {
    Begin block 0xd4e
    prev=[], succ=[0x9e5c]
    =================================
    0xd4f: vd4f(0x9e5c) = CONST 
    0x4d4e: v4d4e(0xd54) = CONST 
    0x4d6e: v4d6e_0 = CALLPRIVATE v4d4e(0xd54), vd4earg0, vd4earg1, vd4f(0x9e5c)

    Begin block 0x9e5c
    prev=[0xd4e], succ=[]
    =================================
    0x9e5e: RETURNPRIVATE vd4earg2, v4d6e_0

}

function 0xd54(vd54arg0, vd54arg1, vd54arg2) private {
    Begin block 0xd54
    prev=[0xd5d], succ=[0xd5d, 0xd68]
    =================================
    0xd54_0x0: vd54_0 = PHI vd63, vd54arg0
    0xd57: vd57 = GT vd54arg1, vd54_0
    0xd58: vd58 = ISZERO vd57
    0xd59: vd59(0xd68) = CONST 
    0xd5c: JUMPI vd59(0xd68), vd58

    Begin block 0xd5d
    prev=[0xd54], succ=[0xd54]
    =================================
    0xd5d: vd5d(0x0) = CONST 
    0xd5d_0x0: vd5d_0 = PHI vd63, vd54arg0
    0xd60: SSTORE vd5d_0, vd5d(0x0)
    0xd61: vd61(0x1) = CONST 
    0xd63: vd63 = ADD vd61(0x1), vd5d_0
    0xd64: vd64(0xd54) = CONST 
    0xd67: JUMP vd64(0xd54)

    Begin block 0xd54
    prev=[0xd5d], succ=[0xd5d, 0xd68]
    =================================
    0xd54_0x0: vd54_0 = PHI vd63, vd54arg0
    0xd57: vd57 = GT vd54arg1, vd54_0
    0xd58: vd58 = ISZERO vd57
    0xd59: vd59(0xd68) = CONST 
    0xd5c: JUMPI vd59(0xd68), vd58

    Begin block 0xd68
    prev=[0xd54], succ=[]
    =================================
    0xd6b: RETURNPRIVATE vd54arg2, vd54arg1

}

function fallback()() public {
    Begin block 0xd7
    prev=[], succ=[0xf7, 0x105]
    =================================
    0xd8: vd8(0x1) = CONST 
    0xda: vda(0xa0) = CONST 
    0xdc: vdc(0x2) = CONST 
    0xde: vde(0x10000000000000000000000000000000000000000) = EXP vdc(0x2), vda(0xa0)
    0xdf: vdf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde(0x10000000000000000000000000000000000000000), vd8(0x1)
    0xe0: ve0 = CALLER 
    0xe1: ve1 = AND ve0, vdf(0xffffffffffffffffffffffffffffffffffffffff)
    0xe2: ve2(0x0) = CONST 
    0xe6: MSTORE ve2(0x0), ve1
    0xe7: ve7(0x3) = CONST 
    0xe9: ve9(0x20) = CONST 
    0xeb: MSTORE ve9(0x20), ve7(0x3)
    0xec: vec(0x40) = CONST 
    0xef: vef = SHA3 ve2(0x0), vec(0x40)
    0xf0: vf0 = SLOAD vef
    0xf1: vf1 = GT vf0, ve2(0x0)
    0xf2: vf2 = ISZERO vf1
    0xf3: vf3(0x105) = CONST 
    0xf6: JUMPI vf3(0x105), vf2

    Begin block 0xf7
    prev=[0xd7], succ=[0x100]
    =================================
    0xf7: vf7(0x100) = CONST 
    0xfa: vfa(0x0) = CONST 
    0xfc: vfc(0x3e2) = CONST 
    0xff: CALLPRIVATE vfc(0x3e2), vfa(0x0), vf7(0x100)

    Begin block 0x100
    prev=[0xf7], succ=[0x9afc]
    =================================
    0x101: v101(0x9afc) = CONST 
    0x104: JUMP v101(0x9afc)

    Begin block 0x9afc
    prev=[0x100], succ=[]
    =================================
    0x9afd: STOP 

    Begin block 0x105
    prev=[0xd7], succ=[0x9b1d]
    =================================
    0x106: v106(0x9b1d) = CONST 
    0x109: v109(0x1e13380) = CONST 
    0x10e: v10e(0x3e2) = CONST 
    0x111: CALLPRIVATE v10e(0x3e2), v109(0x1e13380), v106(0x9b1d)

    Begin block 0x9b1d
    prev=[0x105], succ=[]
    =================================
    0x9b1e: STOP 

}

