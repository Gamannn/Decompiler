// ---- Gigahorse recovered facts ----
// Contract: b05_contract_088
// Public functions (13):
//   GetAddressByName(bytes32)  [0xba9d407a]
//   GetNameByAddr(address)  [0x68b9a64a]
//   checkUp(address,bytes32)  [0xc9af2418]
//   createInviteName(bytes32)  [0x93e7d6c6]
//   fallback()  [0x00000000]
//   isLock()  [0x9d8da2e]
//   m_addrToName(address)  [0xf6b06d75]
//   m_nameToAddr(bytes32)  [0xd9af3da0]
//   oldInviteAddr()  [0x9ca15d59]
//   owner()  [0x8da5cb5b]
//   transferOwnership(address)  [0xf2fde38b]
//   transferToOwner()  [0x2d90ae94]
//   updateLock(bool)  [0xa1f91057]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
// Access-guarded functions (2):
//   transferToOwner() guarded by stor0x0_0_19 [owner/access-guarded]
//   updateLock(bool) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x19888]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x11688: v11688(0x19888) = CONST 
    0x116a8: JUMPI v11688(0x19888), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1a288]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x9d8da2e) = CONST 
    0x3c: v3c = EQ v37(0x9d8da2e), v35
    0x12088: v12088(0x1a288) = CONST 
    0x120a8: JUMPI v12088(0x1a288), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1ac88]
    =================================
    0x42: v42(0x2d90ae94) = CONST 
    0x47: v47 = EQ v42(0x2d90ae94), v35
    0x12a88: v12a88(0x1ac88) = CONST 
    0x12aa8: JUMPI v12a88(0x1ac88), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1b688]
    =================================
    0x4d: v4d(0x68b9a64a) = CONST 
    0x52: v52 = EQ v4d(0x68b9a64a), v35
    0x13488: v13488(0x1b688) = CONST 
    0x134a8: JUMPI v13488(0x1b688), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1c088]
    =================================
    0x58: v58(0x8da5cb5b) = CONST 
    0x5d: v5d = EQ v58(0x8da5cb5b), v35
    0x13e88: v13e88(0x1c088) = CONST 
    0x13ea8: JUMPI v13e88(0x1c088), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1ca88]
    =================================
    0x63: v63(0x93e7d6c6) = CONST 
    0x68: v68 = EQ v63(0x93e7d6c6), v35
    0x14888: v14888(0x1ca88) = CONST 
    0x148a8: JUMPI v14888(0x1ca88), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1d488]
    =================================
    0x6e: v6e(0x9ca15d59) = CONST 
    0x73: v73 = EQ v6e(0x9ca15d59), v35
    0x15288: v15288(0x1d488) = CONST 
    0x152a8: JUMPI v15288(0x1d488), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1de88]
    =================================
    0x79: v79(0xa1f91057) = CONST 
    0x7e: v7e = EQ v79(0xa1f91057), v35
    0x15c88: v15c88(0x1de88) = CONST 
    0x15ca8: JUMPI v15c88(0x1de88), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1e888]
    =================================
    0x84: v84(0xba9d407a) = CONST 
    0x89: v89 = EQ v84(0xba9d407a), v35
    0x16688: v16688(0x1e888) = CONST 
    0x166a8: JUMPI v16688(0x1e888), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1f288]
    =================================
    0x8f: v8f(0xc9af2418) = CONST 
    0x94: v94 = EQ v8f(0xc9af2418), v35
    0x17088: v17088(0x1f288) = CONST 
    0x170a8: JUMPI v17088(0x1f288), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1fc88]
    =================================
    0x9a: v9a(0xd9af3da0) = CONST 
    0x9f: v9f = EQ v9a(0xd9af3da0), v35
    0x17a88: v17a88(0x1fc88) = CONST 
    0x17aa8: JUMPI v17a88(0x1fc88), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x20688]
    =================================
    0xa5: va5(0xf2fde38b) = CONST 
    0xaa: vaa = EQ va5(0xf2fde38b), v35
    0x18488: v18488(0x20688) = CONST 
    0x184a8: JUMPI v18488(0x20688), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0x19888, 0x21088]
    =================================
    0xb0: vb0(0xf6b06d75) = CONST 
    0xb5: vb5 = EQ vb0(0xf6b06d75), v35
    0x18e88: v18e88(0x21088) = CONST 
    0x18ea8: JUMPI v18e88(0x21088), vb5

    Begin block 0x19888
    prev=[0x0, 0xaf], succ=[]
    =================================
    0x198a8: v198a8(0xba) = CONST 
    0x198c8: CALLPRIVATE v198a8(0xba)

    Begin block 0x21088
    prev=[0xaf], succ=[]
    =================================
    0x210a8: v210a8(0x3f5) = CONST 
    0x210c8: CALLPRIVATE v210a8(0x3f5)

    Begin block 0x20688
    prev=[0xa4], succ=[]
    =================================
    0x206a8: v206a8(0x3b2) = CONST 
    0x206c8: CALLPRIVATE v206a8(0x3b2)

    Begin block 0x1fc88
    prev=[0x99], succ=[]
    =================================
    0x1fca8: v1fca8(0x341) = CONST 
    0x1fcc8: CALLPRIVATE v1fca8(0x341)

    Begin block 0x1f288
    prev=[0x8e], succ=[]
    =================================
    0x1f2a8: v1f2a8(0x2d6) = CONST 
    0x1f2c8: CALLPRIVATE v1f2a8(0x2d6)

    Begin block 0x1e888
    prev=[0x83], succ=[]
    =================================
    0x1e8a8: v1e8a8(0x265) = CONST 
    0x1e8c8: CALLPRIVATE v1e8a8(0x265)

    Begin block 0x1de88
    prev=[0x78], succ=[]
    =================================
    0x1dea8: v1dea8(0x236) = CONST 
    0x1dec8: CALLPRIVATE v1dea8(0x236)

    Begin block 0x1d488
    prev=[0x6d], succ=[]
    =================================
    0x1d4a8: v1d4a8(0x1df) = CONST 
    0x1d4c8: CALLPRIVATE v1d4a8(0x1df)

    Begin block 0x1ca88
    prev=[0x62], succ=[]
    =================================
    0x1caa8: v1caa8(0x1bb) = CONST 
    0x1cac8: CALLPRIVATE v1caa8(0x1bb)

    Begin block 0x1c088
    prev=[0x57], succ=[]
    =================================
    0x1c0a8: v1c0a8(0x164) = CONST 
    0x1c0c8: CALLPRIVATE v1c0a8(0x164)

    Begin block 0x1b688
    prev=[0x4c], succ=[]
    =================================
    0x1b6a8: v1b6a8(0x105) = CONST 
    0x1b6c8: CALLPRIVATE v1b6a8(0x105)

    Begin block 0x1ac88
    prev=[0x41], succ=[]
    =================================
    0x1aca8: v1aca8(0xee) = CONST 
    0x1acc8: CALLPRIVATE v1aca8(0xee)

    Begin block 0x1a288
    prev=[0xd], succ=[]
    =================================
    0x1a2a8: v1a2a8(0xbf) = CONST 
    0x1a2c8: CALLPRIVATE v1a2a8(0xbf)

}

function GetNameByAddr(address)() public {
    Begin block 0x105
    prev=[], succ=[0x10d, 0x111]
    =================================
    0x106: v106 = CALLVALUE 
    0x108: v108 = ISZERO v106
    0x109: v109(0x111) = CONST 
    0x10c: JUMPI v109(0x111), v108

    Begin block 0x10d
    prev=[0x105], succ=[]
    =================================
    0x10d: v10d(0x0) = CONST 
    0x110: REVERT v10d(0x0), v10d(0x0)

    Begin block 0x111
    prev=[0x105], succ=[0x146]
    =================================
    0x113: v113(0x146) = CONST 
    0x116: v116(0x4) = CONST 
    0x119: v119 = CALLDATASIZE 
    0x11a: v11a = SUB v119, v116(0x4)
    0x11c: v11c = ADD v116(0x4), v11a
    0x120: v120 = CALLDATALOAD v116(0x4)
    0x121: v121(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x136: v136 = AND v121(0xffffffffffffffffffffffffffffffffffffffff), v120
    0x138: v138(0x20) = CONST 
    0x13a: v13a(0x24) = ADD v138(0x20), v116(0x4)
    0x142: v142(0x737) = CONST 
    0x145: v145_0 = CALLPRIVATE v142(0x737), v136, v113(0x146)

    Begin block 0x146
    prev=[0x111], succ=[]
    =================================
    0x147: v147(0x40) = CONST 
    0x149: v149 = MLOAD v147(0x40)
    0x14c: v14c(0x0) = CONST 
    0x14e: v14e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v14c(0x0)
    0x14f: v14f = AND v14e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v145_0
    0x150: v150(0x0) = CONST 
    0x152: v152(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v150(0x0)
    0x153: v153 = AND v152(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v14f
    0x155: MSTORE v149, v153
    0x156: v156(0x20) = CONST 
    0x158: v158 = ADD v156(0x20), v149
    0x15c: v15c(0x40) = CONST 
    0x15e: v15e = MLOAD v15c(0x40)
    0x161: v161 = SUB v158, v15e
    0x163: RETURN v15e, v161

}

function 0x11ae(v11aearg0, v11aearg1) private {
    Begin block 0x11ae
    prev=[], succ=[0x1205, 0x1298]
    =================================
    0x11af: v11af(0x0) = CONST 
    0x11b3: v11b3 = SLOAD v11af(0x0)
    0x11b5: v11b5(0x100) = CONST 
    0x11b8: v11b8(0x1) = EXP v11b5(0x100), v11af(0x0)
    0x11ba: v11ba = DIV v11b3, v11b8(0x1)
    0x11bb: v11bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d0: v11d0 = AND v11bb(0xffffffffffffffffffffffffffffffffffffffff), v11ba
    0x11d1: v11d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e6: v11e6 = AND v11d1(0xffffffffffffffffffffffffffffffffffffffff), v11d0
    0x11e7: v11e7 = CALLER 
    0x11e8: v11e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fd: v11fd = AND v11e8(0xffffffffffffffffffffffffffffffffffffffff), v11e7
    0x11fe: v11fe = EQ v11fd, v11e6
    0x11ff: v11ff = ISZERO v11fe
    0x1200: v1200 = ISZERO v11ff
    0x1201: v1201(0x1298) = CONST 
    0x1204: JUMPI v1201(0x1298), v1200

    Begin block 0x1205
    prev=[0x11ae], succ=[]
    =================================
    0x1205: v1205(0x40) = CONST 
    0x1207: v1207 = MLOAD v1205(0x40)
    0x1208: v1208(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x122a: MSTORE v1207, v1208(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x122b: v122b(0x4) = CONST 
    0x122d: v122d = ADD v122b(0x4), v1207
    0x1230: v1230(0x20) = CONST 
    0x1232: v1232 = ADD v1230(0x20), v122d
    0x1235: v1235 = SUB v1232, v122d
    0x1237: MSTORE v122d, v1235
    0x1238: v1238(0x21) = CONST 
    0x123b: MSTORE v1232, v1238(0x21)
    0x123c: v123c(0x20) = CONST 
    0x123e: v123e = ADD v123c(0x20), v1232
    0x1240: v1240(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f) = CONST 
    0x1262: MSTORE v123e, v1240(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f)
    0x1263: v1263(0x20) = CONST 
    0x1265: v1265 = ADD v1263(0x20), v123e
    0x1266: v1266(0x6e00000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1288: MSTORE v1265, v1266(0x6e00000000000000000000000000000000000000000000000000000000000000)
    0x128a: v128a(0x40) = CONST 
    0x128c: v128c = ADD v128a(0x40), v123e
    0x1290: v1290(0x40) = CONST 
    0x1292: v1292 = MLOAD v1290(0x40)
    0x1295: v1295 = SUB v128c, v1292
    0x1297: REVERT v1292, v1295

    Begin block 0x1298
    prev=[0x11ae], succ=[0x12cf, 0x8aa0]
    =================================
    0x1299: v1299(0x0) = CONST 
    0x129b: v129b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b0: v12b0(0x0) = AND v129b(0xffffffffffffffffffffffffffffffffffffffff), v1299(0x0)
    0x12b2: v12b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c7: v12c7 = AND v12b2(0xffffffffffffffffffffffffffffffffffffffff), v11aearg0
    0x12c8: v12c8 = EQ v12c7, v12b0(0x0)
    0x12c9: v12c9 = ISZERO v12c8
    0x12ca: v12ca = ISZERO v12c9
    0x12cb: v12cb(0x8aa0) = CONST 
    0x12ce: JUMPI v12cb(0x8aa0), v12ca

    Begin block 0x12cf
    prev=[0x1298], succ=[0x8b32]
    =================================
    0x12d0: v12d0(0x0) = CONST 
    0x12d3: v12d3(0x100) = CONST 
    0x12d6: v12d6(0x1) = EXP v12d3(0x100), v12d0(0x0)
    0x12d8: v12d8 = SLOAD v12d0(0x0)
    0x12da: v12da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ef: v12ef(0xffffffffffffffffffffffffffffffffffffffff) = MUL v12da(0xffffffffffffffffffffffffffffffffffffffff), v12d6(0x1)
    0x12f0: v12f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v12ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x12f1: v12f1 = AND v12f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v12d8
    0x12f4: v12f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1309: v1309 = AND v12f4(0xffffffffffffffffffffffffffffffffffffffff), v11aearg0
    0x130a: v130a = MUL v1309, v12d6(0x1)
    0x130b: v130b = OR v130a, v12f1
    0x130d: SSTORE v12d0(0x0), v130b
    0x44c2: v44c2(0x8b32) = CONST 
    0x44e2: JUMP v44c2(0x8b32)

    Begin block 0x8b32
    prev=[0x12cf], succ=[]
    =================================
    0x8b34: RETURNPRIVATE v11aearg1

    Begin block 0x8aa0
    prev=[0x1298], succ=[]
    =================================
    0x8aa2: RETURNPRIVATE v11aearg1

}

function owner()() public {
    Begin block 0x164
    prev=[], succ=[0x16c, 0x170]
    =================================
    0x165: v165 = CALLVALUE 
    0x167: v167 = ISZERO v165
    0x168: v168(0x170) = CONST 
    0x16b: JUMPI v168(0x170), v167

    Begin block 0x16c
    prev=[0x164], succ=[]
    =================================
    0x16c: v16c(0x0) = CONST 
    0x16f: REVERT v16c(0x0), v16c(0x0)

    Begin block 0x170
    prev=[0x164], succ=[0x896]
    =================================
    0x172: v172(0x179) = CONST 
    0x175: v175(0x896) = CONST 
    0x178: JUMP v175(0x896)

    Begin block 0x896
    prev=[0x170], succ=[0x179]
    =================================
    0x897: v897(0x0) = CONST 
    0x89b: v89b = SLOAD v897(0x0)
    0x89d: v89d(0x100) = CONST 
    0x8a0: v8a0(0x1) = EXP v89d(0x100), v897(0x0)
    0x8a2: v8a2 = DIV v89b, v8a0(0x1)
    0x8a3: v8a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b8: v8b8 = AND v8a3(0xffffffffffffffffffffffffffffffffffffffff), v8a2
    0x8ba: JUMP v172(0x179)

    Begin block 0x179
    prev=[0x896], succ=[]
    =================================
    0x17a: v17a(0x40) = CONST 
    0x17c: v17c = MLOAD v17a(0x40)
    0x17f: v17f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x194: v194 = AND v17f(0xffffffffffffffffffffffffffffffffffffffff), v8b8
    0x195: v195(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa: v1aa = AND v195(0xffffffffffffffffffffffffffffffffffffffff), v194
    0x1ac: MSTORE v17c, v1aa
    0x1ad: v1ad(0x20) = CONST 
    0x1af: v1af = ADD v1ad(0x20), v17c
    0x1b3: v1b3(0x40) = CONST 
    0x1b5: v1b5 = MLOAD v1b3(0x40)
    0x1b8: v1b8 = SUB v1af, v1b5
    0x1ba: RETURN v1b5, v1b8

}

function createInviteName(bytes32)() public {
    Begin block 0x1bb
    prev=[], succ=[0x8bb]
    =================================
    0x1bc: v1bc(0x1dd) = CONST 
    0x1bf: v1bf(0x4) = CONST 
    0x1c2: v1c2 = CALLDATASIZE 
    0x1c3: v1c3 = SUB v1c2, v1bf(0x4)
    0x1c5: v1c5 = ADD v1bf(0x4), v1c3
    0x1c9: v1c9 = CALLDATALOAD v1bf(0x4)
    0x1ca: v1ca(0x0) = CONST 
    0x1cc: v1cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1ca(0x0)
    0x1cd: v1cd = AND v1cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1c9
    0x1cf: v1cf(0x20) = CONST 
    0x1d1: v1d1(0x24) = ADD v1cf(0x20), v1bf(0x4)
    0x1d9: v1d9(0x8bb) = CONST 
    0x1dc: JUMP v1d9(0x8bb)

    Begin block 0x8bb
    prev=[0x1bb], succ=[0x8d9, 0x946]
    =================================
    0x8bc: v8bc(0x0) = CONST 
    0x8be: v8be(0x1) = ISZERO v8bc(0x0)
    0x8bf: v8bf(0x0) = ISZERO v8be(0x1)
    0x8c0: v8c0(0x0) = CONST 
    0x8c2: v8c2(0x14) = CONST 
    0x8c5: v8c5 = SLOAD v8c0(0x0)
    0x8c7: v8c7(0x100) = CONST 
    0x8ca: v8ca(0x10000000000000000000000000000000000000000) = EXP v8c7(0x100), v8c2(0x14)
    0x8cc: v8cc = DIV v8c5, v8ca(0x10000000000000000000000000000000000000000)
    0x8cd: v8cd(0xff) = CONST 
    0x8cf: v8cf = AND v8cd(0xff), v8cc
    0x8d0: v8d0 = ISZERO v8cf
    0x8d1: v8d1 = ISZERO v8d0
    0x8d2: v8d2 = EQ v8d1, v8bf(0x0)
    0x8d3: v8d3 = ISZERO v8d2
    0x8d4: v8d4 = ISZERO v8d3
    0x8d5: v8d5(0x946) = CONST 
    0x8d8: JUMPI v8d5(0x946), v8d4

    Begin block 0x8d9
    prev=[0x8bb], succ=[]
    =================================
    0x8d9: v8d9(0x40) = CONST 
    0x8db: v8db = MLOAD v8d9(0x40)
    0x8dc: v8dc(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x8fe: MSTORE v8db, v8dc(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x8ff: v8ff(0x4) = CONST 
    0x901: v901 = ADD v8ff(0x4), v8db
    0x904: v904(0x20) = CONST 
    0x906: v906 = ADD v904(0x20), v901
    0x909: v909 = SUB v906, v901
    0x90b: MSTORE v901, v909
    0x90c: v90c(0x1f) = CONST 
    0x90f: MSTORE v906, v90c(0x1f)
    0x910: v910(0x20) = CONST 
    0x912: v912 = ADD v910(0x20), v906
    0x914: v914(0x636f6e74726163742063757272656e74206973206c6f636b2073746174757300) = CONST 
    0x936: MSTORE v912, v914(0x636f6e74726163742063757272656e74206973206c6f636b2073746174757300)
    0x938: v938(0x20) = CONST 
    0x93a: v93a = ADD v938(0x20), v912
    0x93e: v93e(0x40) = CONST 
    0x940: v940 = MLOAD v93e(0x40)
    0x943: v943 = SUB v93a, v940
    0x945: REVERT v940, v943

    Begin block 0x946
    prev=[0x8bb], succ=[0x95c, 0x9c9]
    =================================
    0x947: v947(0x0) = CONST 
    0x94a: v94a = CALLER 
    0x94e: v94e = EXTCODESIZE v94a
    0x951: v951(0x0) = CONST 
    0x954: v954 = GT v94e, v951(0x0)
    0x955: v955 = ISZERO v954
    0x956: v956 = ISZERO v955
    0x957: v957 = ISZERO v956
    0x958: v958(0x9c9) = CONST 
    0x95b: JUMPI v958(0x9c9), v957

    Begin block 0x95c
    prev=[0x946], succ=[]
    =================================
    0x95c: v95c(0x40) = CONST 
    0x95e: v95e = MLOAD v95c(0x40)
    0x95f: v95f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x981: MSTORE v95e, v95f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x982: v982(0x4) = CONST 
    0x984: v984 = ADD v982(0x4), v95e
    0x987: v987(0x20) = CONST 
    0x989: v989 = ADD v987(0x20), v984
    0x98c: v98c = SUB v989, v984
    0x98e: MSTORE v984, v98c
    0x98f: v98f(0x1c) = CONST 
    0x992: MSTORE v989, v98f(0x1c)
    0x993: v993(0x20) = CONST 
    0x995: v995 = ADD v993(0x20), v989
    0x997: v997(0x61646472657373206d757374206973206e6f7420636f6e747261637400000000) = CONST 
    0x9b9: MSTORE v995, v997(0x61646472657373206d757374206973206e6f7420636f6e747261637400000000)
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd = ADD v9bb(0x20), v995
    0x9c1: v9c1(0x40) = CONST 
    0x9c3: v9c3 = MLOAD v9c1(0x40)
    0x9c6: v9c6 = SUB v9bd, v9c3
    0x9c8: REVERT v9c3, v9c6

    Begin block 0x9c9
    prev=[0x946], succ=[0x9ff, 0xa6c]
    =================================
    0x9ca: v9ca = ORIGIN 
    0x9cb: v9cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e0: v9e0 = AND v9cb(0xffffffffffffffffffffffffffffffffffffffff), v9ca
    0x9e1: v9e1 = CALLER 
    0x9e2: v9e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f7: v9f7 = AND v9e2(0xffffffffffffffffffffffffffffffffffffffff), v9e1
    0x9f8: v9f8 = EQ v9f7, v9e0
    0x9f9: v9f9 = ISZERO v9f8
    0x9fa: v9fa = ISZERO v9f9
    0x9fb: v9fb(0xa6c) = CONST 
    0x9fe: JUMPI v9fb(0xa6c), v9fa

    Begin block 0x9ff
    prev=[0x9c9], succ=[]
    =================================
    0x9ff: v9ff(0x40) = CONST 
    0xa01: va01 = MLOAD v9ff(0x40)
    0xa02: va02(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xa24: MSTORE va01, va02(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xa25: va25(0x4) = CONST 
    0xa27: va27 = ADD va25(0x4), va01
    0xa2a: va2a(0x20) = CONST 
    0xa2c: va2c = ADD va2a(0x20), va27
    0xa2f: va2f = SUB va2c, va27
    0xa31: MSTORE va27, va2f
    0xa32: va32(0x20) = CONST 
    0xa35: MSTORE va2c, va32(0x20)
    0xa36: va36(0x20) = CONST 
    0xa38: va38 = ADD va36(0x20), va2c
    0xa3a: va3a(0x6d73672e73656e646572206d757374206571756970742074782e6f726967696e) = CONST 
    0xa5c: MSTORE va38, va3a(0x6d73672e73656e646572206d757374206571756970742074782e6f726967696e)
    0xa5e: va5e(0x20) = CONST 
    0xa60: va60 = ADD va5e(0x20), va38
    0xa64: va64(0x40) = CONST 
    0xa66: va66 = MLOAD va64(0x40)
    0xa69: va69 = SUB va60, va66
    0xa6b: REVERT va66, va69

    Begin block 0xa6c
    prev=[0x9c9], succ=[0xa78, 0xa7c]
    =================================
    0xa6d: va6d(0x2) = CONST 
    0xa6f: va6f = SLOAD va6d(0x2)
    0xa70: va70 = CALLVALUE 
    0xa71: va71 = EQ va70, va6f
    0xa72: va72 = ISZERO va71
    0xa73: va73 = ISZERO va72
    0xa74: va74(0xa7c) = CONST 
    0xa77: JUMPI va74(0xa7c), va73

    Begin block 0xa78
    prev=[0xa6c], succ=[]
    =================================
    0xa78: va78(0x0) = CONST 
    0xa7b: REVERT va78(0x0), va78(0x0)

    Begin block 0xa7c
    prev=[0xa6c], succ=[0xa88]
    =================================
    0xa7d: va7d(0x0) = CONST 
    0xa7f: va7f(0xa88) = CONST 
    0xa82: va82 = CALLER 
    0xa84: va84(0xf7a) = CONST 
    0xa87: va87_0 = CALLPRIVATE va84(0xf7a), v1cd, va82, va7f(0xa88)

    Begin block 0xa88
    prev=[0xa7c], succ=[0xa93, 0xb26]
    =================================
    0xa89: va89(0xff) = CONST 
    0xa8b: va8b = AND va89(0xff), va87_0
    0xa8c: va8c = EQ va8b, va7d(0x0)
    0xa8d: va8d = ISZERO va8c
    0xa8e: va8e = ISZERO va8d
    0xa8f: va8f(0xb26) = CONST 
    0xa92: JUMPI va8f(0xb26), va8e

    Begin block 0xa93
    prev=[0xa88], succ=[]
    =================================
    0xa93: va93(0x40) = CONST 
    0xa95: va95 = MLOAD va93(0x40)
    0xa96: va96(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xab8: MSTORE va95, va96(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xab9: vab9(0x4) = CONST 
    0xabb: vabb = ADD vab9(0x4), va95
    0xabe: vabe(0x20) = CONST 
    0xac0: vac0 = ADD vabe(0x20), vabb
    0xac3: vac3 = SUB vac0, vabb
    0xac5: MSTORE vabb, vac3
    0xac6: vac6(0x3f) = CONST 
    0xac9: MSTORE vac0, vac6(0x3f)
    0xaca: vaca(0x20) = CONST 
    0xacc: vacc = ADD vaca(0x20), vac0
    0xace: vace(0x63757272656e74206e616d6520686173206265656e2075736564206f72206375) = CONST 
    0xaf0: MSTORE vacc, vace(0x63757272656e74206e616d6520686173206265656e2075736564206f72206375)
    0xaf1: vaf1(0x20) = CONST 
    0xaf3: vaf3 = ADD vaf1(0x20), vacc
    0xaf4: vaf4(0x7272656e74206164647265737320686173206265656e206f6e65206e616d6500) = CONST 
    0xb16: MSTORE vaf3, vaf4(0x7272656e74206164647265737320686173206265656e206f6e65206e616d6500)
    0xb18: vb18(0x40) = CONST 
    0xb1a: vb1a = ADD vb18(0x40), vacc
    0xb1e: vb1e(0x40) = CONST 
    0xb20: vb20 = MLOAD vb1e(0x40)
    0xb23: vb23 = SUB vb1a, vb20
    0xb25: REVERT vb20, vb23

    Begin block 0xb26
    prev=[0xa88], succ=[0x1dd]
    =================================
    0xb27: vb27 = CALLER 
    0xb28: vb28(0x3) = CONST 
    0xb2a: vb2a(0x0) = CONST 
    0xb2d: vb2d(0x0) = CONST 
    0xb2f: vb2f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vb2d(0x0)
    0xb30: vb30 = AND vb2f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1cd
    0xb31: vb31(0x0) = CONST 
    0xb33: vb33(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vb31(0x0)
    0xb34: vb34 = AND vb33(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vb30
    0xb36: MSTORE vb2a(0x0), vb34
    0xb37: vb37(0x20) = CONST 
    0xb39: vb39(0x20) = ADD vb37(0x20), vb2a(0x0)
    0xb3c: MSTORE vb39(0x20), vb28(0x3)
    0xb3d: vb3d(0x20) = CONST 
    0xb3f: vb3f(0x40) = ADD vb3d(0x20), vb39(0x20)
    0xb40: vb40(0x0) = CONST 
    0xb42: vb42 = SHA3 vb40(0x0), vb3f(0x40)
    0xb43: vb43(0x0) = CONST 
    0xb45: vb45(0x100) = CONST 
    0xb48: vb48(0x1) = EXP vb45(0x100), vb43(0x0)
    0xb4a: vb4a = SLOAD vb42
    0xb4c: vb4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb61: vb61(0xffffffffffffffffffffffffffffffffffffffff) = MUL vb4c(0xffffffffffffffffffffffffffffffffffffffff), vb48(0x1)
    0xb62: vb62(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb61(0xffffffffffffffffffffffffffffffffffffffff)
    0xb63: vb63 = AND vb62(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb4a
    0xb66: vb66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7b: vb7b = AND vb66(0xffffffffffffffffffffffffffffffffffffffff), vb27
    0xb7c: vb7c = MUL vb7b, vb48(0x1)
    0xb7d: vb7d = OR vb7c, vb63
    0xb7f: SSTORE vb42, vb7d
    0xb82: vb82(0x4) = CONST 
    0xb84: vb84(0x0) = CONST 
    0xb86: vb86 = CALLER 
    0xb87: vb87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9c: vb9c = AND vb87(0xffffffffffffffffffffffffffffffffffffffff), vb86
    0xb9d: vb9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb2: vbb2 = AND vb9d(0xffffffffffffffffffffffffffffffffffffffff), vb9c
    0xbb4: MSTORE vb84(0x0), vbb2
    0xbb5: vbb5(0x20) = CONST 
    0xbb7: vbb7(0x20) = ADD vbb5(0x20), vb84(0x0)
    0xbba: MSTORE vbb7(0x20), vb82(0x4)
    0xbbb: vbbb(0x20) = CONST 
    0xbbd: vbbd(0x40) = ADD vbbb(0x20), vbb7(0x20)
    0xbbe: vbbe(0x0) = CONST 
    0xbc0: vbc0 = SHA3 vbbe(0x0), vbbd(0x40)
    0xbc2: vbc2(0x0) = CONST 
    0xbc4: vbc4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vbc2(0x0)
    0xbc5: vbc5 = AND vbc4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1cd
    0xbc7: SSTORE vbc0, vbc5
    0xbc9: vbc9(0xbd3410e9190ac8a6a99a57ef9a49f469133f9825e945f9d98166482be054a519) = CONST 
    0xbea: vbea = CALLER 
    0xbec: vbec(0x40) = CONST 
    0xbee: vbee = MLOAD vbec(0x40)
    0xbf1: vbf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc06: vc06 = AND vbf1(0xffffffffffffffffffffffffffffffffffffffff), vbea
    0xc07: vc07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc1c: vc1c = AND vc07(0xffffffffffffffffffffffffffffffffffffffff), vc06
    0xc1e: MSTORE vbee, vc1c
    0xc1f: vc1f(0x20) = CONST 
    0xc21: vc21 = ADD vc1f(0x20), vbee
    0xc23: vc23(0x0) = CONST 
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc23(0x0)
    0xc26: vc26 = AND vc25(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1cd
    0xc27: vc27(0x0) = CONST 
    0xc29: vc29(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc27(0x0)
    0xc2a: vc2a = AND vc29(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vc26
    0xc2c: MSTORE vc21, vc2a
    0xc2d: vc2d(0x20) = CONST 
    0xc2f: vc2f = ADD vc2d(0x20), vc21
    0xc34: vc34(0x40) = CONST 
    0xc36: vc36 = MLOAD vc34(0x40)
    0xc39: vc39 = SUB vc2f, vc36
    0xc3b: LOG1 vc36, vc39, vbc9(0xbd3410e9190ac8a6a99a57ef9a49f469133f9825e945f9d98166482be054a519)
    0xc3f: JUMP v1bc(0x1dd)

    Begin block 0x1dd
    prev=[0xb26], succ=[]
    =================================
    0x1de: STOP 

}

function oldInviteAddr()() public {
    Begin block 0x1df
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e0: v1e0 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e0
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1df], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1df], succ=[0xc40]
    =================================
    0x1ed: v1ed(0x1f4) = CONST 
    0x1f0: v1f0(0xc40) = CONST 
    0x1f3: JUMP v1f0(0xc40)

    Begin block 0xc40
    prev=[0x1eb], succ=[0x1f4]
    =================================
    0xc41: vc41(0x5) = CONST 
    0xc43: vc43(0x0) = CONST 
    0xc46: vc46 = SLOAD vc41(0x5)
    0xc48: vc48(0x100) = CONST 
    0xc4b: vc4b(0x1) = EXP vc48(0x100), vc43(0x0)
    0xc4d: vc4d = DIV vc46, vc4b(0x1)
    0xc4e: vc4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc63: vc63 = AND vc4e(0xffffffffffffffffffffffffffffffffffffffff), vc4d
    0xc65: JUMP v1ed(0x1f4)

    Begin block 0x1f4
    prev=[0xc40], succ=[]
    =================================
    0x1f5: v1f5(0x40) = CONST 
    0x1f7: v1f7 = MLOAD v1f5(0x40)
    0x1fa: v1fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20f: v20f = AND v1fa(0xffffffffffffffffffffffffffffffffffffffff), vc63
    0x210: v210(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x225: v225 = AND v210(0xffffffffffffffffffffffffffffffffffffffff), v20f
    0x227: MSTORE v1f7, v225
    0x228: v228(0x20) = CONST 
    0x22a: v22a = ADD v228(0x20), v1f7
    0x22e: v22e(0x40) = CONST 
    0x230: v230 = MLOAD v22e(0x40)
    0x233: v233 = SUB v22a, v230
    0x235: RETURN v230, v233

}

function updateLock(bool)() public {
    Begin block 0x236
    prev=[], succ=[0x23e, 0x242]
    =================================
    0x237: v237 = CALLVALUE 
    0x239: v239 = ISZERO v237
    0x23a: v23a(0x242) = CONST 
    0x23d: JUMPI v23a(0x242), v239

    Begin block 0x23e
    prev=[0x236], succ=[]
    =================================
    0x23e: v23e(0x0) = CONST 
    0x241: REVERT v23e(0x0), v23e(0x0)

    Begin block 0x242
    prev=[0x236], succ=[0xc66]
    =================================
    0x244: v244(0x263) = CONST 
    0x247: v247(0x4) = CONST 
    0x24a: v24a = CALLDATASIZE 
    0x24b: v24b = SUB v24a, v247(0x4)
    0x24d: v24d = ADD v247(0x4), v24b
    0x251: v251 = CALLDATALOAD v247(0x4)
    0x252: v252 = ISZERO v251
    0x253: v253 = ISZERO v252
    0x255: v255(0x20) = CONST 
    0x257: v257(0x24) = ADD v255(0x20), v247(0x4)
    0x25f: v25f(0xc66) = CONST 
    0x262: JUMP v25f(0xc66)

    Begin block 0xc66
    prev=[0x242], succ=[0xcbd, 0xd50]
    =================================
    0xc67: vc67(0x0) = CONST 
    0xc6b: vc6b = SLOAD vc67(0x0)
    0xc6d: vc6d(0x100) = CONST 
    0xc70: vc70(0x1) = EXP vc6d(0x100), vc67(0x0)
    0xc72: vc72 = DIV vc6b, vc70(0x1)
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc88: vc88 = AND vc73(0xffffffffffffffffffffffffffffffffffffffff), vc72
    0xc89: vc89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9e: vc9e = AND vc89(0xffffffffffffffffffffffffffffffffffffffff), vc88
    0xc9f: vc9f = CALLER 
    0xca0: vca0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb5: vcb5 = AND vca0(0xffffffffffffffffffffffffffffffffffffffff), vc9f
    0xcb6: vcb6 = EQ vcb5, vc9e
    0xcb7: vcb7 = ISZERO vcb6
    0xcb8: vcb8 = ISZERO vcb7
    0xcb9: vcb9(0xd50) = CONST 
    0xcbc: JUMPI vcb9(0xd50), vcb8

    Begin block 0xcbd
    prev=[0xc66], succ=[]
    =================================
    0xcbd: vcbd(0x40) = CONST 
    0xcbf: vcbf = MLOAD vcbd(0x40)
    0xcc0: vcc0(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xce2: MSTORE vcbf, vcc0(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xce3: vce3(0x4) = CONST 
    0xce5: vce5 = ADD vce3(0x4), vcbf
    0xce8: vce8(0x20) = CONST 
    0xcea: vcea = ADD vce8(0x20), vce5
    0xced: vced = SUB vcea, vce5
    0xcef: MSTORE vce5, vced
    0xcf0: vcf0(0x21) = CONST 
    0xcf3: MSTORE vcea, vcf0(0x21)
    0xcf4: vcf4(0x20) = CONST 
    0xcf6: vcf6 = ADD vcf4(0x20), vcea
    0xcf8: vcf8(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f) = CONST 
    0xd1a: MSTORE vcf6, vcf8(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f)
    0xd1b: vd1b(0x20) = CONST 
    0xd1d: vd1d = ADD vd1b(0x20), vcf6
    0xd1e: vd1e(0x6e00000000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd40: MSTORE vd1d, vd1e(0x6e00000000000000000000000000000000000000000000000000000000000000)
    0xd42: vd42(0x40) = CONST 
    0xd44: vd44 = ADD vd42(0x40), vcf6
    0xd48: vd48(0x40) = CONST 
    0xd4a: vd4a = MLOAD vd48(0x40)
    0xd4d: vd4d = SUB vd44, vd4a
    0xd4f: REVERT vd4a, vd4d

    Begin block 0xd50
    prev=[0xc66], succ=[0xd6e, 0xe01]
    =================================
    0xd52: vd52 = ISZERO v253
    0xd53: vd53 = ISZERO vd52
    0xd54: vd54(0x0) = CONST 
    0xd56: vd56(0x14) = CONST 
    0xd59: vd59 = SLOAD vd54(0x0)
    0xd5b: vd5b(0x100) = CONST 
    0xd5e: vd5e(0x10000000000000000000000000000000000000000) = EXP vd5b(0x100), vd56(0x14)
    0xd60: vd60 = DIV vd59, vd5e(0x10000000000000000000000000000000000000000)
    0xd61: vd61(0xff) = CONST 
    0xd63: vd63 = AND vd61(0xff), vd60
    0xd64: vd64 = ISZERO vd63
    0xd65: vd65 = ISZERO vd64
    0xd66: vd66 = EQ vd65, vd53
    0xd67: vd67 = ISZERO vd66
    0xd68: vd68 = ISZERO vd67
    0xd69: vd69 = ISZERO vd68
    0xd6a: vd6a(0xe01) = CONST 
    0xd6d: JUMPI vd6a(0xe01), vd69

    Begin block 0xd6e
    prev=[0xd50], succ=[]
    =================================
    0xd6e: vd6e(0x40) = CONST 
    0xd70: vd70 = MLOAD vd6e(0x40)
    0xd71: vd71(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xd93: MSTORE vd70, vd71(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xd94: vd94(0x4) = CONST 
    0xd96: vd96 = ADD vd94(0x4), vd70
    0xd99: vd99(0x20) = CONST 
    0xd9b: vd9b = ADD vd99(0x20), vd96
    0xd9e: vd9e = SUB vd9b, vd96
    0xda0: MSTORE vd96, vd9e
    0xda1: vda1(0x24) = CONST 
    0xda4: MSTORE vd9b, vda1(0x24)
    0xda5: vda5(0x20) = CONST 
    0xda7: vda7 = ADD vda5(0x20), vd9b
    0xda9: vda9(0x207570646174654c6f636b206e657720737461747573203d3d206f6c64207374) = CONST 
    0xdcb: MSTORE vda7, vda9(0x207570646174654c6f636b206e657720737461747573203d3d206f6c64207374)
    0xdcc: vdcc(0x20) = CONST 
    0xdce: vdce = ADD vdcc(0x20), vda7
    0xdcf: vdcf(0x6174757300000000000000000000000000000000000000000000000000000000) = CONST 
    0xdf1: MSTORE vdce, vdcf(0x6174757300000000000000000000000000000000000000000000000000000000)
    0xdf3: vdf3(0x40) = CONST 
    0xdf5: vdf5 = ADD vdf3(0x40), vda7
    0xdf9: vdf9(0x40) = CONST 
    0xdfb: vdfb = MLOAD vdf9(0x40)
    0xdfe: vdfe = SUB vdf5, vdfb
    0xe00: REVERT vdfb, vdfe

    Begin block 0xe01
    prev=[0xd50], succ=[0x263]
    =================================
    0xe03: ve03(0x0) = CONST 
    0xe05: ve05(0x14) = CONST 
    0xe07: ve07(0x100) = CONST 
    0xe0a: ve0a(0x10000000000000000000000000000000000000000) = EXP ve07(0x100), ve05(0x14)
    0xe0c: ve0c = SLOAD ve03(0x0)
    0xe0e: ve0e(0xff) = CONST 
    0xe10: ve10(0xff0000000000000000000000000000000000000000) = MUL ve0e(0xff), ve0a(0x10000000000000000000000000000000000000000)
    0xe11: ve11(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT ve10(0xff0000000000000000000000000000000000000000)
    0xe12: ve12 = AND ve11(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), ve0c
    0xe15: ve15 = ISZERO v253
    0xe16: ve16 = ISZERO ve15
    0xe17: ve17 = MUL ve16, ve0a(0x10000000000000000000000000000000000000000)
    0xe18: ve18 = OR ve17, ve12
    0xe1a: SSTORE ve03(0x0), ve18
    0xe1d: JUMP v244(0x263)

    Begin block 0x263
    prev=[0xe01], succ=[]
    =================================
    0x264: STOP 

}

function GetAddressByName(bytes32)() public {
    Begin block 0x265
    prev=[], succ=[0x26d, 0x271]
    =================================
    0x266: v266 = CALLVALUE 
    0x268: v268 = ISZERO v266
    0x269: v269(0x271) = CONST 
    0x26c: JUMPI v269(0x271), v268

    Begin block 0x26d
    prev=[0x265], succ=[]
    =================================
    0x26d: v26d(0x0) = CONST 
    0x270: REVERT v26d(0x0), v26d(0x0)

    Begin block 0x271
    prev=[0x265], succ=[0x294]
    =================================
    0x273: v273(0x294) = CONST 
    0x276: v276(0x4) = CONST 
    0x279: v279 = CALLDATASIZE 
    0x27a: v27a = SUB v279, v276(0x4)
    0x27c: v27c = ADD v276(0x4), v27a
    0x280: v280 = CALLDATALOAD v276(0x4)
    0x281: v281(0x0) = CONST 
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v281(0x0)
    0x284: v284 = AND v283(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v280
    0x286: v286(0x20) = CONST 
    0x288: v288(0x24) = ADD v286(0x20), v276(0x4)
    0x290: v290(0xe1e) = CONST 
    0x293: v293_0 = CALLPRIVATE v290(0xe1e), v284, v273(0x294)

    Begin block 0x294
    prev=[0x271], succ=[]
    =================================
    0x295: v295(0x40) = CONST 
    0x297: v297 = MLOAD v295(0x40)
    0x29a: v29a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2af: v2af = AND v29a(0xffffffffffffffffffffffffffffffffffffffff), v293_0
    0x2b0: v2b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c5: v2c5 = AND v2b0(0xffffffffffffffffffffffffffffffffffffffff), v2af
    0x2c7: MSTORE v297, v2c5
    0x2c8: v2c8(0x20) = CONST 
    0x2ca: v2ca = ADD v2c8(0x20), v297
    0x2ce: v2ce(0x40) = CONST 
    0x2d0: v2d0 = MLOAD v2ce(0x40)
    0x2d3: v2d3 = SUB v2ca, v2d0
    0x2d5: RETURN v2d0, v2d3

}

function checkUp(address,bytes32)() public {
    Begin block 0x2d6
    prev=[], succ=[0x2de, 0x2e2]
    =================================
    0x2d7: v2d7 = CALLVALUE 
    0x2d9: v2d9 = ISZERO v2d7
    0x2da: v2da(0x2e2) = CONST 
    0x2dd: JUMPI v2da(0x2e2), v2d9

    Begin block 0x2de
    prev=[0x2d6], succ=[]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e1: REVERT v2de(0x0), v2de(0x0)

    Begin block 0x2e2
    prev=[0x2d6], succ=[0x325]
    =================================
    0x2e4: v2e4(0x325) = CONST 
    0x2e7: v2e7(0x4) = CONST 
    0x2ea: v2ea = CALLDATASIZE 
    0x2eb: v2eb = SUB v2ea, v2e7(0x4)
    0x2ed: v2ed = ADD v2e7(0x4), v2eb
    0x2f1: v2f1 = CALLDATALOAD v2e7(0x4)
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x307: v307 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2f1
    0x309: v309(0x20) = CONST 
    0x30b: v30b(0x24) = ADD v309(0x20), v2e7(0x4)
    0x311: v311 = CALLDATALOAD v30b(0x24)
    0x312: v312(0x0) = CONST 
    0x314: v314(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v312(0x0)
    0x315: v315 = AND v314(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v311
    0x317: v317(0x20) = CONST 
    0x319: v319(0x44) = ADD v317(0x20), v30b(0x24)
    0x321: v321(0xf7a) = CONST 
    0x324: v324_0 = CALLPRIVATE v321(0xf7a), v315, v307, v2e4(0x325)

    Begin block 0x325
    prev=[0x2e2], succ=[]
    =================================
    0x326: v326(0x40) = CONST 
    0x328: v328 = MLOAD v326(0x40)
    0x32b: v32b(0xff) = CONST 
    0x32d: v32d = AND v32b(0xff), v324_0
    0x32e: v32e(0xff) = CONST 
    0x330: v330 = AND v32e(0xff), v32d
    0x332: MSTORE v328, v330
    0x333: v333(0x20) = CONST 
    0x335: v335 = ADD v333(0x20), v328
    0x339: v339(0x40) = CONST 
    0x33b: v33b = MLOAD v339(0x40)
    0x33e: v33e = SUB v335, v33b
    0x340: RETURN v33b, v33e

}

function m_nameToAddr(bytes32)() public {
    Begin block 0x341
    prev=[], succ=[0x349, 0x34d]
    =================================
    0x342: v342 = CALLVALUE 
    0x344: v344 = ISZERO v342
    0x345: v345(0x34d) = CONST 
    0x348: JUMPI v345(0x34d), v344

    Begin block 0x349
    prev=[0x341], succ=[]
    =================================
    0x349: v349(0x0) = CONST 
    0x34c: REVERT v349(0x0), v349(0x0)

    Begin block 0x34d
    prev=[0x341], succ=[0x117b]
    =================================
    0x34f: v34f(0x370) = CONST 
    0x352: v352(0x4) = CONST 
    0x355: v355 = CALLDATASIZE 
    0x356: v356 = SUB v355, v352(0x4)
    0x358: v358 = ADD v352(0x4), v356
    0x35c: v35c = CALLDATALOAD v352(0x4)
    0x35d: v35d(0x0) = CONST 
    0x35f: v35f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v35d(0x0)
    0x360: v360 = AND v35f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v35c
    0x362: v362(0x20) = CONST 
    0x364: v364(0x24) = ADD v362(0x20), v352(0x4)
    0x36c: v36c(0x117b) = CONST 
    0x36f: JUMP v36c(0x117b)

    Begin block 0x117b
    prev=[0x34d], succ=[0x370]
    =================================
    0x117c: v117c(0x3) = CONST 
    0x117e: v117e(0x20) = CONST 
    0x1180: MSTORE v117e(0x20), v117c(0x3)
    0x1182: v1182(0x0) = CONST 
    0x1184: MSTORE v1182(0x0), v360
    0x1185: v1185(0x40) = CONST 
    0x1187: v1187(0x0) = CONST 
    0x1189: v1189 = SHA3 v1187(0x0), v1185(0x40)
    0x118a: v118a(0x0) = CONST 
    0x118e: v118e = SLOAD v1189
    0x1190: v1190(0x100) = CONST 
    0x1193: v1193(0x1) = EXP v1190(0x100), v118a(0x0)
    0x1195: v1195 = DIV v118e, v1193(0x1)
    0x1196: v1196(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ab: v11ab = AND v1196(0xffffffffffffffffffffffffffffffffffffffff), v1195
    0x11ad: JUMP v34f(0x370)

    Begin block 0x370
    prev=[0x117b], succ=[]
    =================================
    0x371: v371(0x40) = CONST 
    0x373: v373 = MLOAD v371(0x40)
    0x376: v376(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38b: v38b = AND v376(0xffffffffffffffffffffffffffffffffffffffff), v11ab
    0x38c: v38c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a1: v3a1 = AND v38c(0xffffffffffffffffffffffffffffffffffffffff), v38b
    0x3a3: MSTORE v373, v3a1
    0x3a4: v3a4(0x20) = CONST 
    0x3a6: v3a6 = ADD v3a4(0x20), v373
    0x3aa: v3aa(0x40) = CONST 
    0x3ac: v3ac = MLOAD v3aa(0x40)
    0x3af: v3af = SUB v3a6, v3ac
    0x3b1: RETURN v3ac, v3af

}

function transferOwnership(address)() public {
    Begin block 0x3b2
    prev=[], succ=[0x3ba, 0x3be]
    =================================
    0x3b3: v3b3 = CALLVALUE 
    0x3b5: v3b5 = ISZERO v3b3
    0x3b6: v3b6(0x3be) = CONST 
    0x3b9: JUMPI v3b6(0x3be), v3b5

    Begin block 0x3ba
    prev=[0x3b2], succ=[]
    =================================
    0x3ba: v3ba(0x0) = CONST 
    0x3bd: REVERT v3ba(0x0), v3ba(0x0)

    Begin block 0x3be
    prev=[0x3b2], succ=[0x3f3]
    =================================
    0x3c0: v3c0(0x3f3) = CONST 
    0x3c3: v3c3(0x4) = CONST 
    0x3c6: v3c6 = CALLDATASIZE 
    0x3c7: v3c7 = SUB v3c6, v3c3(0x4)
    0x3c9: v3c9 = ADD v3c3(0x4), v3c7
    0x3cd: v3cd = CALLDATALOAD v3c3(0x4)
    0x3ce: v3ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e3: v3e3 = AND v3ce(0xffffffffffffffffffffffffffffffffffffffff), v3cd
    0x3e5: v3e5(0x20) = CONST 
    0x3e7: v3e7(0x24) = ADD v3e5(0x20), v3c3(0x4)
    0x3ef: v3ef(0x11ae) = CONST 
    0x3f2: CALLPRIVATE v3ef(0x11ae), v3e3, v3c0(0x3f3)

    Begin block 0x3f3
    prev=[0x3be], succ=[]
    =================================
    0x3f4: STOP 

}

function m_addrToName(address)() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fd, 0x401]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f8: v3f8 = ISZERO v3f6
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3f5], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3f5], succ=[0x1312]
    =================================
    0x403: v403(0x436) = CONST 
    0x406: v406(0x4) = CONST 
    0x409: v409 = CALLDATASIZE 
    0x40a: v40a = SUB v409, v406(0x4)
    0x40c: v40c = ADD v406(0x4), v40a
    0x410: v410 = CALLDATALOAD v406(0x4)
    0x411: v411(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x426: v426 = AND v411(0xffffffffffffffffffffffffffffffffffffffff), v410
    0x428: v428(0x20) = CONST 
    0x42a: v42a(0x24) = ADD v428(0x20), v406(0x4)
    0x432: v432(0x1312) = CONST 
    0x435: JUMP v432(0x1312)

    Begin block 0x1312
    prev=[0x401], succ=[0x436]
    =================================
    0x1313: v1313(0x4) = CONST 
    0x1315: v1315(0x20) = CONST 
    0x1317: MSTORE v1315(0x20), v1313(0x4)
    0x1319: v1319(0x0) = CONST 
    0x131b: MSTORE v1319(0x0), v426
    0x131c: v131c(0x40) = CONST 
    0x131e: v131e(0x0) = CONST 
    0x1320: v1320 = SHA3 v131e(0x0), v131c(0x40)
    0x1321: v1321(0x0) = CONST 
    0x1327: v1327 = SLOAD v1320
    0x1329: JUMP v403(0x436)

    Begin block 0x436
    prev=[0x1312], succ=[]
    =================================
    0x437: v437(0x40) = CONST 
    0x439: v439 = MLOAD v437(0x40)
    0x43c: v43c(0x0) = CONST 
    0x43e: v43e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v43c(0x0)
    0x43f: v43f = AND v43e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1327
    0x440: v440(0x0) = CONST 
    0x442: v442(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v440(0x0)
    0x443: v443 = AND v442(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v43f
    0x445: MSTORE v439, v443
    0x446: v446(0x20) = CONST 
    0x448: v448 = ADD v446(0x20), v439
    0x44c: v44c(0x40) = CONST 
    0x44e: v44e = MLOAD v44c(0x40)
    0x451: v451 = SUB v448, v44e
    0x453: RETURN v44e, v451

}

function 0x737(v737arg0, v737arg1) private {
    Begin block 0x737
    prev=[], succ=[0x7f3, 0x7f7]
    =================================
    0x738: v738(0x0) = CONST 
    0x73b: v73b(0x5) = CONST 
    0x73d: v73d(0x0) = CONST 
    0x740: v740 = SLOAD v73b(0x5)
    0x742: v742(0x100) = CONST 
    0x745: v745(0x1) = EXP v742(0x100), v73d(0x0)
    0x747: v747 = DIV v740, v745(0x1)
    0x748: v748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75d: v75d = AND v748(0xffffffffffffffffffffffffffffffffffffffff), v747
    0x75e: v75e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x773: v773 = AND v75e(0xffffffffffffffffffffffffffffffffffffffff), v75d
    0x774: v774(0xf6b06d75) = CONST 
    0x77a: v77a(0x40) = CONST 
    0x77c: v77c = MLOAD v77a(0x40)
    0x77e: v77e(0xffffffff) = CONST 
    0x783: v783(0xf6b06d75) = AND v77e(0xffffffff), v774(0xf6b06d75)
    0x784: v784(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x7a2: v7a2(0xf6b06d7500000000000000000000000000000000000000000000000000000000) = MUL v784(0x100000000000000000000000000000000000000000000000000000000), v783(0xf6b06d75)
    0x7a4: MSTORE v77c, v7a2(0xf6b06d7500000000000000000000000000000000000000000000000000000000)
    0x7a5: v7a5(0x4) = CONST 
    0x7a7: v7a7 = ADD v7a5(0x4), v77c
    0x7aa: v7aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7bf: v7bf = AND v7aa(0xffffffffffffffffffffffffffffffffffffffff), v737arg0
    0x7c0: v7c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d5: v7d5 = AND v7c0(0xffffffffffffffffffffffffffffffffffffffff), v7bf
    0x7d7: MSTORE v7a7, v7d5
    0x7d8: v7d8(0x20) = CONST 
    0x7da: v7da = ADD v7d8(0x20), v7a7
    0x7de: v7de(0x20) = CONST 
    0x7e0: v7e0(0x40) = CONST 
    0x7e2: v7e2 = MLOAD v7e0(0x40)
    0x7e5: v7e5 = SUB v7da, v7e2
    0x7e7: v7e7(0x0) = CONST 
    0x7eb: v7eb = EXTCODESIZE v773
    0x7ec: v7ec = ISZERO v7eb
    0x7ee: v7ee = ISZERO v7ec
    0x7ef: v7ef(0x7f7) = CONST 
    0x7f2: JUMPI v7ef(0x7f7), v7ee

    Begin block 0x7f3
    prev=[0x737], succ=[]
    =================================
    0x7f3: v7f3(0x0) = CONST 
    0x7f6: REVERT v7f3(0x0), v7f3(0x0)

    Begin block 0x7f7
    prev=[0x737], succ=[0x802, 0x80b]
    =================================
    0x7f9: v7f9 = GAS 
    0x7fa: v7fa = CALL v7f9, v773, v7e7(0x0), v7e2, v7e5, v7e2, v7de(0x20)
    0x7fb: v7fb = ISZERO v7fa
    0x7fd: v7fd = ISZERO v7fb
    0x7fe: v7fe(0x80b) = CONST 
    0x801: JUMPI v7fe(0x80b), v7fd

    Begin block 0x802
    prev=[0x7f7], succ=[]
    =================================
    0x802: v802 = RETURNDATASIZE 
    0x803: v803(0x0) = CONST 
    0x806: RETURNDATACOPY v803(0x0), v803(0x0), v802
    0x807: v807 = RETURNDATASIZE 
    0x808: v808(0x0) = CONST 
    0x80a: REVERT v808(0x0), v807

    Begin block 0x80b
    prev=[0x7f7], succ=[0x81d, 0x821]
    =================================
    0x810: v810(0x40) = CONST 
    0x812: v812 = MLOAD v810(0x40)
    0x813: v813 = RETURNDATASIZE 
    0x814: v814(0x20) = CONST 
    0x817: v817 = LT v813, v814(0x20)
    0x818: v818 = ISZERO v817
    0x819: v819(0x821) = CONST 
    0x81c: JUMPI v819(0x821), v818

    Begin block 0x81d
    prev=[0x80b], succ=[]
    =================================
    0x81d: v81d(0x0) = CONST 
    0x820: REVERT v81d(0x0), v81d(0x0)

    Begin block 0x821
    prev=[0x80b], succ=[0x846, 0x84d]
    =================================
    0x823: v823 = ADD v812, v813
    0x827: v827 = MLOAD v812
    0x829: v829(0x20) = CONST 
    0x82b: v82b = ADD v829(0x20), v812
    0x835: v835(0x0) = CONST 
    0x837: v837(0x1) = CONST 
    0x839: v839(0x0) = MUL v837(0x1), v835(0x0)
    0x83b: v83b(0x0) = CONST 
    0x83d: v83d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v83b(0x0)
    0x83e: v83e = AND v83d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v827
    0x83f: v83f = EQ v83e, v839(0x0)
    0x840: v840 = ISZERO v83f
    0x841: v841 = ISZERO v840
    0x842: v842(0x84d) = CONST 
    0x845: JUMPI v842(0x84d), v841

    Begin block 0x846
    prev=[0x821], succ=[0x89e4]
    =================================
    0x849: v849(0x89e4) = CONST 
    0x84c: JUMP v849(0x89e4)

    Begin block 0x89e4
    prev=[0x846], succ=[]
    =================================
    0x89e9: RETURNPRIVATE v737arg1, v827

    Begin block 0x84d
    prev=[0x821], succ=[0x8ac2]
    =================================
    0x84e: v84e(0x4) = CONST 
    0x850: v850(0x0) = CONST 
    0x853: v853(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x868: v868 = AND v853(0xffffffffffffffffffffffffffffffffffffffff), v737arg0
    0x869: v869(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x87e: v87e = AND v869(0xffffffffffffffffffffffffffffffffffffffff), v868
    0x880: MSTORE v850(0x0), v87e
    0x881: v881(0x20) = CONST 
    0x883: v883(0x20) = ADD v881(0x20), v850(0x0)
    0x886: MSTORE v883(0x20), v84e(0x4)
    0x887: v887(0x20) = CONST 
    0x889: v889(0x40) = ADD v887(0x20), v883(0x20)
    0x88a: v88a(0x0) = CONST 
    0x88c: v88c = SHA3 v88a(0x0), v889(0x40)
    0x88d: v88d = SLOAD v88c
    0x26c2: v26c2(0x8ac2) = CONST 
    0x26e2: JUMP v26c2(0x8ac2)

    Begin block 0x8ac2
    prev=[0x84d], succ=[]
    =================================
    0x8ac7: RETURNPRIVATE v737arg1, v88d

}

function fallback()() public {
    Begin block 0xba
    prev=[], succ=[]
    =================================
    0xbb: vbb(0x0) = CONST 
    0xbe: REVERT vbb(0x0), vbb(0x0)

}

function isLock()() public {
    Begin block 0xbf
    prev=[], succ=[0xc7, 0xcb]
    =================================
    0xc0: vc0 = CALLVALUE 
    0xc2: vc2 = ISZERO vc0
    0xc3: vc3(0xcb) = CONST 
    0xc6: JUMPI vc3(0xcb), vc2

    Begin block 0xc7
    prev=[0xbf], succ=[]
    =================================
    0xc7: vc7(0x0) = CONST 
    0xca: REVERT vc7(0x0), vc7(0x0)

    Begin block 0xcb
    prev=[0xbf], succ=[0x454]
    =================================
    0xcd: vcd(0xd4) = CONST 
    0xd0: vd0(0x454) = CONST 
    0xd3: JUMP vd0(0x454)

    Begin block 0x454
    prev=[0xcb], succ=[0xd4]
    =================================
    0x455: v455(0x0) = CONST 
    0x457: v457(0x14) = CONST 
    0x45a: v45a = SLOAD v455(0x0)
    0x45c: v45c(0x100) = CONST 
    0x45f: v45f(0x10000000000000000000000000000000000000000) = EXP v45c(0x100), v457(0x14)
    0x461: v461 = DIV v45a, v45f(0x10000000000000000000000000000000000000000)
    0x462: v462(0xff) = CONST 
    0x464: v464 = AND v462(0xff), v461
    0x466: JUMP vcd(0xd4)

    Begin block 0xd4
    prev=[0x454], succ=[]
    =================================
    0xd5: vd5(0x40) = CONST 
    0xd7: vd7 = MLOAD vd5(0x40)
    0xda: vda = ISZERO v464
    0xdb: vdb = ISZERO vda
    0xdc: vdc = ISZERO vdb
    0xdd: vdd = ISZERO vdc
    0xdf: MSTORE vd7, vdd
    0xe0: ve0(0x20) = CONST 
    0xe2: ve2 = ADD ve0(0x20), vd7
    0xe6: ve6(0x40) = CONST 
    0xe8: ve8 = MLOAD ve6(0x40)
    0xeb: veb = SUB ve2, ve8
    0xed: RETURN ve8, veb

}

function 0xe1e(ve1earg0, ve1earg1) private {
    Begin block 0xe1e
    prev=[], succ=[0xeb6, 0xeba]
    =================================
    0xe1f: ve1f(0x0) = CONST 
    0xe22: ve22(0x5) = CONST 
    0xe24: ve24(0x0) = CONST 
    0xe27: ve27 = SLOAD ve22(0x5)
    0xe29: ve29(0x100) = CONST 
    0xe2c: ve2c(0x1) = EXP ve29(0x100), ve24(0x0)
    0xe2e: ve2e = DIV ve27, ve2c(0x1)
    0xe2f: ve2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe44: ve44 = AND ve2f(0xffffffffffffffffffffffffffffffffffffffff), ve2e
    0xe45: ve45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5a: ve5a = AND ve45(0xffffffffffffffffffffffffffffffffffffffff), ve44
    0xe5b: ve5b(0xba9d407a) = CONST 
    0xe61: ve61(0x40) = CONST 
    0xe63: ve63 = MLOAD ve61(0x40)
    0xe65: ve65(0xffffffff) = CONST 
    0xe6a: ve6a(0xba9d407a) = AND ve65(0xffffffff), ve5b(0xba9d407a)
    0xe6b: ve6b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xe89: ve89(0xba9d407a00000000000000000000000000000000000000000000000000000000) = MUL ve6b(0x100000000000000000000000000000000000000000000000000000000), ve6a(0xba9d407a)
    0xe8b: MSTORE ve63, ve89(0xba9d407a00000000000000000000000000000000000000000000000000000000)
    0xe8c: ve8c(0x4) = CONST 
    0xe8e: ve8e = ADD ve8c(0x4), ve63
    0xe91: ve91(0x0) = CONST 
    0xe93: ve93(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve91(0x0)
    0xe94: ve94 = AND ve93(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), ve1earg0
    0xe95: ve95(0x0) = CONST 
    0xe97: ve97(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve95(0x0)
    0xe98: ve98 = AND ve97(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), ve94
    0xe9a: MSTORE ve8e, ve98
    0xe9b: ve9b(0x20) = CONST 
    0xe9d: ve9d = ADD ve9b(0x20), ve8e
    0xea1: vea1(0x20) = CONST 
    0xea3: vea3(0x40) = CONST 
    0xea5: vea5 = MLOAD vea3(0x40)
    0xea8: vea8 = SUB ve9d, vea5
    0xeaa: veaa(0x0) = CONST 
    0xeae: veae = EXTCODESIZE ve5a
    0xeaf: veaf = ISZERO veae
    0xeb1: veb1 = ISZERO veaf
    0xeb2: veb2(0xeba) = CONST 
    0xeb5: JUMPI veb2(0xeba), veb1

    Begin block 0xeb6
    prev=[0xe1e], succ=[]
    =================================
    0xeb6: veb6(0x0) = CONST 
    0xeb9: REVERT veb6(0x0), veb6(0x0)

    Begin block 0xeba
    prev=[0xe1e], succ=[0xec5, 0xece]
    =================================
    0xebc: vebc = GAS 
    0xebd: vebd = CALL vebc, ve5a, veaa(0x0), vea5, vea8, vea5, vea1(0x20)
    0xebe: vebe = ISZERO vebd
    0xec0: vec0 = ISZERO vebe
    0xec1: vec1(0xece) = CONST 
    0xec4: JUMPI vec1(0xece), vec0

    Begin block 0xec5
    prev=[0xeba], succ=[]
    =================================
    0xec5: vec5 = RETURNDATASIZE 
    0xec6: vec6(0x0) = CONST 
    0xec9: RETURNDATACOPY vec6(0x0), vec6(0x0), vec5
    0xeca: veca = RETURNDATASIZE 
    0xecb: vecb(0x0) = CONST 
    0xecd: REVERT vecb(0x0), veca

    Begin block 0xece
    prev=[0xeba], succ=[0xee0, 0xee4]
    =================================
    0xed3: ved3(0x40) = CONST 
    0xed5: ved5 = MLOAD ved3(0x40)
    0xed6: ved6 = RETURNDATASIZE 
    0xed7: ved7(0x20) = CONST 
    0xeda: veda = LT ved6, ved7(0x20)
    0xedb: vedb = ISZERO veda
    0xedc: vedc(0xee4) = CONST 
    0xedf: JUMPI vedc(0xee4), vedb

    Begin block 0xee0
    prev=[0xece], succ=[]
    =================================
    0xee0: vee0(0x0) = CONST 
    0xee3: REVERT vee0(0x0), vee0(0x0)

    Begin block 0xee4
    prev=[0xece], succ=[0xf2e, 0xf35]
    =================================
    0xee6: vee6 = ADD ved5, ved6
    0xeea: veea = MLOAD ved5
    0xeec: veec(0x20) = CONST 
    0xeee: veee = ADD veec(0x20), ved5
    0xef8: vef8(0x0) = CONST 
    0xefa: vefa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0f: vf0f(0x0) = AND vefa(0xffffffffffffffffffffffffffffffffffffffff), vef8(0x0)
    0xf11: vf11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf26: vf26 = AND vf11(0xffffffffffffffffffffffffffffffffffffffff), veea
    0xf27: vf27 = EQ vf26, vf0f(0x0)
    0xf28: vf28 = ISZERO vf27
    0xf29: vf29 = ISZERO vf28
    0xf2a: vf2a(0xf35) = CONST 
    0xf2d: JUMPI vf2a(0xf35), vf29

    Begin block 0xf2e
    prev=[0xee4], succ=[0x8a09]
    =================================
    0xf31: vf31(0x8a09) = CONST 
    0xf34: JUMP vf31(0x8a09)

    Begin block 0x8a09
    prev=[0xf2e], succ=[]
    =================================
    0x8a0e: RETURNPRIVATE ve1earg1, veea

    Begin block 0xf35
    prev=[0xee4], succ=[0x8ae7]
    =================================
    0xf36: vf36(0x3) = CONST 
    0xf38: vf38(0x0) = CONST 
    0xf3b: vf3b(0x0) = CONST 
    0xf3d: vf3d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vf3b(0x0)
    0xf3e: vf3e = AND vf3d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), ve1earg0
    0xf3f: vf3f(0x0) = CONST 
    0xf41: vf41(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vf3f(0x0)
    0xf42: vf42 = AND vf41(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vf3e
    0xf44: MSTORE vf38(0x0), vf42
    0xf45: vf45(0x20) = CONST 
    0xf47: vf47(0x20) = ADD vf45(0x20), vf38(0x0)
    0xf4a: MSTORE vf47(0x20), vf36(0x3)
    0xf4b: vf4b(0x20) = CONST 
    0xf4d: vf4d(0x40) = ADD vf4b(0x20), vf47(0x20)
    0xf4e: vf4e(0x0) = CONST 
    0xf50: vf50 = SHA3 vf4e(0x0), vf4d(0x40)
    0xf51: vf51(0x0) = CONST 
    0xf54: vf54 = SLOAD vf50
    0xf56: vf56(0x100) = CONST 
    0xf59: vf59(0x1) = EXP vf56(0x100), vf51(0x0)
    0xf5b: vf5b = DIV vf54, vf59(0x1)
    0xf5c: vf5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf71: vf71 = AND vf5c(0xffffffffffffffffffffffffffffffffffffffff), vf5b
    0x30c2: v30c2(0x8ae7) = CONST 
    0x30e2: JUMP v30c2(0x8ae7)

    Begin block 0x8ae7
    prev=[0xf35], succ=[]
    =================================
    0x8aec: RETURNPRIVATE ve1earg1, vf71

}

function transferToOwner()() public {
    Begin block 0xee
    prev=[], succ=[0xf6, 0xfa]
    =================================
    0xef: vef = CALLVALUE 
    0xf1: vf1 = ISZERO vef
    0xf2: vf2(0xfa) = CONST 
    0xf5: JUMPI vf2(0xfa), vf1

    Begin block 0xf6
    prev=[0xee], succ=[]
    =================================
    0xf6: vf6(0x0) = CONST 
    0xf9: REVERT vf6(0x0), vf6(0x0)

    Begin block 0xfa
    prev=[0xee], succ=[0x467]
    =================================
    0xfc: vfc(0x103) = CONST 
    0xff: vff(0x467) = CONST 
    0x102: JUMP vff(0x467)

    Begin block 0x467
    prev=[0xfa], succ=[0x4c0, 0x553]
    =================================
    0x468: v468(0x0) = CONST 
    0x46b: v46b(0x0) = CONST 
    0x46e: v46e = SLOAD v468(0x0)
    0x470: v470(0x100) = CONST 
    0x473: v473(0x1) = EXP v470(0x100), v46b(0x0)
    0x475: v475 = DIV v46e, v473(0x1)
    0x476: v476(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48b: v48b = AND v476(0xffffffffffffffffffffffffffffffffffffffff), v475
    0x48c: v48c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a1: v4a1 = AND v48c(0xffffffffffffffffffffffffffffffffffffffff), v48b
    0x4a2: v4a2 = CALLER 
    0x4a3: v4a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b8: v4b8 = AND v4a3(0xffffffffffffffffffffffffffffffffffffffff), v4a2
    0x4b9: v4b9 = EQ v4b8, v4a1
    0x4ba: v4ba = ISZERO v4b9
    0x4bb: v4bb = ISZERO v4ba
    0x4bc: v4bc(0x553) = CONST 
    0x4bf: JUMPI v4bc(0x553), v4bb

    Begin block 0x4c0
    prev=[0x467], succ=[]
    =================================
    0x4c0: v4c0(0x40) = CONST 
    0x4c2: v4c2 = MLOAD v4c0(0x40)
    0x4c3: v4c3(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4e5: MSTORE v4c2, v4c3(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x4e6: v4e6(0x4) = CONST 
    0x4e8: v4e8 = ADD v4e6(0x4), v4c2
    0x4eb: v4eb(0x20) = CONST 
    0x4ed: v4ed = ADD v4eb(0x20), v4e8
    0x4f0: v4f0 = SUB v4ed, v4e8
    0x4f2: MSTORE v4e8, v4f0
    0x4f3: v4f3(0x21) = CONST 
    0x4f6: MSTORE v4ed, v4f3(0x21)
    0x4f7: v4f7(0x20) = CONST 
    0x4f9: v4f9 = ADD v4f7(0x20), v4ed
    0x4fb: v4fb(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f) = CONST 
    0x51d: MSTORE v4f9, v4fb(0x6f6e6c79206f776e65722063616e2063616c6c20746869732066756e6374696f)
    0x51e: v51e(0x20) = CONST 
    0x520: v520 = ADD v51e(0x20), v4f9
    0x521: v521(0x6e00000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x543: MSTORE v520, v521(0x6e00000000000000000000000000000000000000000000000000000000000000)
    0x545: v545(0x40) = CONST 
    0x547: v547 = ADD v545(0x40), v4f9
    0x54b: v54b(0x40) = CONST 
    0x54d: v54d = MLOAD v54b(0x40)
    0x550: v550 = SUB v547, v54d
    0x552: REVERT v54d, v550

    Begin block 0x553
    prev=[0x467], succ=[0x569, 0x5d6]
    =================================
    0x554: v554(0x0) = CONST 
    0x557: v557 = CALLER 
    0x55b: v55b = EXTCODESIZE v557
    0x55e: v55e(0x0) = CONST 
    0x561: v561 = GT v55b, v55e(0x0)
    0x562: v562 = ISZERO v561
    0x563: v563 = ISZERO v562
    0x564: v564 = ISZERO v563
    0x565: v565(0x5d6) = CONST 
    0x568: JUMPI v565(0x5d6), v564

    Begin block 0x569
    prev=[0x553], succ=[]
    =================================
    0x569: v569(0x40) = CONST 
    0x56b: v56b = MLOAD v569(0x40)
    0x56c: v56c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x58e: MSTORE v56b, v56c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x58f: v58f(0x4) = CONST 
    0x591: v591 = ADD v58f(0x4), v56b
    0x594: v594(0x20) = CONST 
    0x596: v596 = ADD v594(0x20), v591
    0x599: v599 = SUB v596, v591
    0x59b: MSTORE v591, v599
    0x59c: v59c(0x1c) = CONST 
    0x59f: MSTORE v596, v59c(0x1c)
    0x5a0: v5a0(0x20) = CONST 
    0x5a2: v5a2 = ADD v5a0(0x20), v596
    0x5a4: v5a4(0x61646472657373206d757374206973206e6f7420636f6e747261637400000000) = CONST 
    0x5c6: MSTORE v5a2, v5a4(0x61646472657373206d757374206973206e6f7420636f6e747261637400000000)
    0x5c8: v5c8(0x20) = CONST 
    0x5ca: v5ca = ADD v5c8(0x20), v5a2
    0x5ce: v5ce(0x40) = CONST 
    0x5d0: v5d0 = MLOAD v5ce(0x40)
    0x5d3: v5d3 = SUB v5ca, v5d0
    0x5d5: REVERT v5d0, v5d3

    Begin block 0x5d6
    prev=[0x553], succ=[0x60c, 0x679]
    =================================
    0x5d7: v5d7 = ORIGIN 
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ee: v5ee = CALLER 
    0x5ef: v5ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x604: v604 = AND v5ef(0xffffffffffffffffffffffffffffffffffffffff), v5ee
    0x605: v605 = EQ v604, v5ed
    0x606: v606 = ISZERO v605
    0x607: v607 = ISZERO v606
    0x608: v608(0x679) = CONST 
    0x60b: JUMPI v608(0x679), v607

    Begin block 0x60c
    prev=[0x5d6], succ=[]
    =================================
    0x60c: v60c(0x40) = CONST 
    0x60e: v60e = MLOAD v60c(0x40)
    0x60f: v60f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x631: MSTORE v60e, v60f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x632: v632(0x4) = CONST 
    0x634: v634 = ADD v632(0x4), v60e
    0x637: v637(0x20) = CONST 
    0x639: v639 = ADD v637(0x20), v634
    0x63c: v63c = SUB v639, v634
    0x63e: MSTORE v634, v63c
    0x63f: v63f(0x20) = CONST 
    0x642: MSTORE v639, v63f(0x20)
    0x643: v643(0x20) = CONST 
    0x645: v645 = ADD v643(0x20), v639
    0x647: v647(0x6d73672e73656e646572206d757374206571756970742074782e6f726967696e) = CONST 
    0x669: MSTORE v645, v647(0x6d73672e73656e646572206d757374206571756970742074782e6f726967696e)
    0x66b: v66b(0x20) = CONST 
    0x66d: v66d = ADD v66b(0x20), v645
    0x671: v671(0x40) = CONST 
    0x673: v673 = MLOAD v671(0x40)
    0x676: v676 = SUB v66d, v673
    0x678: REVERT v673, v676

    Begin block 0x679
    prev=[0x5d6], succ=[0x6f1, 0x6fa]
    =================================
    0x67a: v67a = ADDRESS 
    0x67b: v67b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x690: v690 = AND v67b(0xffffffffffffffffffffffffffffffffffffffff), v67a
    0x691: v691 = BALANCE v690
    0x694: v694(0x0) = CONST 
    0x698: v698 = SLOAD v694(0x0)
    0x69a: v69a(0x100) = CONST 
    0x69d: v69d(0x1) = EXP v69a(0x100), v694(0x0)
    0x69f: v69f = DIV v698, v69d(0x1)
    0x6a0: v6a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b5: v6b5 = AND v6a0(0xffffffffffffffffffffffffffffffffffffffff), v69f
    0x6b6: v6b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cb: v6cb = AND v6b6(0xffffffffffffffffffffffffffffffffffffffff), v6b5
    0x6cc: v6cc(0x8fc) = CONST 
    0x6d2: v6d2 = ISZERO v691
    0x6d3: v6d3 = MUL v6d2, v6cc(0x8fc)
    0x6d5: v6d5(0x40) = CONST 
    0x6d7: v6d7 = MLOAD v6d5(0x40)
    0x6d8: v6d8(0x0) = CONST 
    0x6da: v6da(0x40) = CONST 
    0x6dc: v6dc = MLOAD v6da(0x40)
    0x6df: v6df = SUB v6d7, v6dc
    0x6e4: v6e4 = CALL v6d3, v6cb, v691, v6dc, v6df, v6dc, v6d8(0x0)
    0x6ea: v6ea = ISZERO v6e4
    0x6ec: v6ec = ISZERO v6ea
    0x6ed: v6ed(0x6fa) = CONST 
    0x6f0: JUMPI v6ed(0x6fa), v6ec

    Begin block 0x6f1
    prev=[0x679], succ=[]
    =================================
    0x6f1: v6f1 = RETURNDATASIZE 
    0x6f2: v6f2(0x0) = CONST 
    0x6f5: RETURNDATACOPY v6f2(0x0), v6f2(0x0), v6f1
    0x6f6: v6f6 = RETURNDATASIZE 
    0x6f7: v6f7(0x0) = CONST 
    0x6f9: REVERT v6f7(0x0), v6f6

    Begin block 0x6fa
    prev=[0x679], succ=[0x103]
    =================================
    0x6fc: v6fc(0x9ef5e075ae776f59b8ebed95037f51c8d4706c8cbb975a89d3a6c95c92c87a22) = CONST 
    0x71e: v71e(0x40) = CONST 
    0x720: v720 = MLOAD v71e(0x40)
    0x724: MSTORE v720, v691
    0x725: v725(0x20) = CONST 
    0x727: v727 = ADD v725(0x20), v720
    0x72b: v72b(0x40) = CONST 
    0x72d: v72d = MLOAD v72b(0x40)
    0x730: v730 = SUB v727, v72d
    0x732: LOG1 v72d, v730, v6fc(0x9ef5e075ae776f59b8ebed95037f51c8d4706c8cbb975a89d3a6c95c92c87a22)
    0x736: JUMP vfc(0x103)

    Begin block 0x103
    prev=[0x6fa], succ=[]
    =================================
    0x104: STOP 

}

function 0xf7a(vf7aarg0, vf7aarg1, vf7aarg2) private {
    Begin block 0xf7a
    prev=[], succ=[0xfef, 0xff7]
    =================================
    0xf7b: vf7b(0x0) = CONST 
    0xf7e: vf7e(0x0) = CONST 
    0xf80: vf80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf95: vf95(0x0) = AND vf80(0xffffffffffffffffffffffffffffffffffffffff), vf7e(0x0)
    0xf96: vf96(0x3) = CONST 
    0xf98: vf98(0x0) = CONST 
    0xf9b: vf9b(0x0) = CONST 
    0xf9d: vf9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vf9b(0x0)
    0xf9e: vf9e = AND vf9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vf7aarg0
    0xf9f: vf9f(0x0) = CONST 
    0xfa1: vfa1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vf9f(0x0)
    0xfa2: vfa2 = AND vfa1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vf9e
    0xfa4: MSTORE vf98(0x0), vfa2
    0xfa5: vfa5(0x20) = CONST 
    0xfa7: vfa7(0x20) = ADD vfa5(0x20), vf98(0x0)
    0xfaa: MSTORE vfa7(0x20), vf96(0x3)
    0xfab: vfab(0x20) = CONST 
    0xfad: vfad(0x40) = ADD vfab(0x20), vfa7(0x20)
    0xfae: vfae(0x0) = CONST 
    0xfb0: vfb0 = SHA3 vfae(0x0), vfad(0x40)
    0xfb1: vfb1(0x0) = CONST 
    0xfb4: vfb4 = SLOAD vfb0
    0xfb6: vfb6(0x100) = CONST 
    0xfb9: vfb9(0x1) = EXP vfb6(0x100), vfb1(0x0)
    0xfbb: vfbb = DIV vfb4, vfb9(0x1)
    0xfbc: vfbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd1: vfd1 = AND vfbc(0xffffffffffffffffffffffffffffffffffffffff), vfbb
    0xfd2: vfd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe7: vfe7 = AND vfd2(0xffffffffffffffffffffffffffffffffffffffff), vfd1
    0xfe8: vfe8 = EQ vfe7, vf95(0x0)
    0xfe9: vfe9 = ISZERO vfe8
    0xfea: vfea = ISZERO vfe9
    0xfeb: vfeb(0xff7) = CONST 
    0xfee: JUMPI vfeb(0xff7), vfea

    Begin block 0xfef
    prev=[0xf7a], succ=[0x8a2e]
    =================================
    0xfef: vfef(0x1) = CONST 
    0xff3: vff3(0x8a2e) = CONST 
    0xff6: JUMP vff3(0x8a2e)

    Begin block 0x8a2e
    prev=[0xfef], succ=[]
    =================================
    0x8a34: RETURNPRIVATE vf7aarg2, vfef(0x1)

    Begin block 0xff7
    prev=[0xf7a], succ=[0x1048, 0x1050]
    =================================
    0xff8: vff8(0x0) = CONST 
    0xffa: vffa(0x1) = CONST 
    0xffc: vffc(0x0) = MUL vffa(0x1), vff8(0x0)
    0xffd: vffd(0x4) = CONST 
    0xfff: vfff(0x0) = CONST 
    0x1002: v1002(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1017: v1017 = AND v1002(0xffffffffffffffffffffffffffffffffffffffff), vf7aarg1
    0x1018: v1018(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102d: v102d = AND v1018(0xffffffffffffffffffffffffffffffffffffffff), v1017
    0x102f: MSTORE vfff(0x0), v102d
    0x1030: v1030(0x20) = CONST 
    0x1032: v1032(0x20) = ADD v1030(0x20), vfff(0x0)
    0x1035: MSTORE v1032(0x20), vffd(0x4)
    0x1036: v1036(0x20) = CONST 
    0x1038: v1038(0x40) = ADD v1036(0x20), v1032(0x20)
    0x1039: v1039(0x0) = CONST 
    0x103b: v103b = SHA3 v1039(0x0), v1038(0x40)
    0x103c: v103c = SLOAD v103b
    0x103d: v103d(0x0) = CONST 
    0x103f: v103f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v103d(0x0)
    0x1040: v1040 = AND v103f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v103c
    0x1041: v1041 = EQ v1040, vffc(0x0)
    0x1042: v1042 = ISZERO v1041
    0x1043: v1043 = ISZERO v1042
    0x1044: v1044(0x1050) = CONST 
    0x1047: JUMPI v1044(0x1050), v1043

    Begin block 0x1048
    prev=[0xff7], succ=[0x8a54]
    =================================
    0x1048: v1048(0x2) = CONST 
    0x104c: v104c(0x8a54) = CONST 
    0x104f: JUMP v104c(0x8a54)

    Begin block 0x8a54
    prev=[0x1048], succ=[]
    =================================
    0x8a5a: RETURNPRIVATE vf7aarg2, v1048(0x2)

    Begin block 0x1050
    prev=[0xff7], succ=[0x1119, 0x111d]
    =================================
    0x1051: v1051(0x5) = CONST 
    0x1053: v1053(0x0) = CONST 
    0x1056: v1056 = SLOAD v1051(0x5)
    0x1058: v1058(0x100) = CONST 
    0x105b: v105b(0x1) = EXP v1058(0x100), v1053(0x0)
    0x105d: v105d = DIV v1056, v105b(0x1)
    0x105e: v105e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1073: v1073 = AND v105e(0xffffffffffffffffffffffffffffffffffffffff), v105d
    0x1074: v1074(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1089: v1089 = AND v1074(0xffffffffffffffffffffffffffffffffffffffff), v1073
    0x108a: v108a(0xc9af2418) = CONST 
    0x1091: v1091(0x40) = CONST 
    0x1093: v1093 = MLOAD v1091(0x40)
    0x1095: v1095(0xffffffff) = CONST 
    0x109a: v109a(0xc9af2418) = AND v1095(0xffffffff), v108a(0xc9af2418)
    0x109b: v109b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x10b9: v10b9(0xc9af241800000000000000000000000000000000000000000000000000000000) = MUL v109b(0x100000000000000000000000000000000000000000000000000000000), v109a(0xc9af2418)
    0x10bb: MSTORE v1093, v10b9(0xc9af241800000000000000000000000000000000000000000000000000000000)
    0x10bc: v10bc(0x4) = CONST 
    0x10be: v10be = ADD v10bc(0x4), v1093
    0x10c1: v10c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d6: v10d6 = AND v10c1(0xffffffffffffffffffffffffffffffffffffffff), vf7aarg1
    0x10d7: v10d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ec: v10ec = AND v10d7(0xffffffffffffffffffffffffffffffffffffffff), v10d6
    0x10ee: MSTORE v10be, v10ec
    0x10ef: v10ef(0x20) = CONST 
    0x10f1: v10f1 = ADD v10ef(0x20), v10be
    0x10f3: v10f3(0x0) = CONST 
    0x10f5: v10f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v10f3(0x0)
    0x10f6: v10f6 = AND v10f5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vf7aarg0
    0x10f7: v10f7(0x0) = CONST 
    0x10f9: v10f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v10f7(0x0)
    0x10fa: v10fa = AND v10f9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v10f6
    0x10fc: MSTORE v10f1, v10fa
    0x10fd: v10fd(0x20) = CONST 
    0x10ff: v10ff = ADD v10fd(0x20), v10f1
    0x1104: v1104(0x20) = CONST 
    0x1106: v1106(0x40) = CONST 
    0x1108: v1108 = MLOAD v1106(0x40)
    0x110b: v110b = SUB v10ff, v1108
    0x110d: v110d(0x0) = CONST 
    0x1111: v1111 = EXTCODESIZE v1089
    0x1112: v1112 = ISZERO v1111
    0x1114: v1114 = ISZERO v1112
    0x1115: v1115(0x111d) = CONST 
    0x1118: JUMPI v1115(0x111d), v1114

    Begin block 0x1119
    prev=[0x1050], succ=[]
    =================================
    0x1119: v1119(0x0) = CONST 
    0x111c: REVERT v1119(0x0), v1119(0x0)

    Begin block 0x111d
    prev=[0x1050], succ=[0x1128, 0x1131]
    =================================
    0x111f: v111f = GAS 
    0x1120: v1120 = CALL v111f, v1089, v110d(0x0), v1108, v110b, v1108, v1104(0x20)
    0x1121: v1121 = ISZERO v1120
    0x1123: v1123 = ISZERO v1121
    0x1124: v1124(0x1131) = CONST 
    0x1127: JUMPI v1124(0x1131), v1123

    Begin block 0x1128
    prev=[0x111d], succ=[]
    =================================
    0x1128: v1128 = RETURNDATASIZE 
    0x1129: v1129(0x0) = CONST 
    0x112c: RETURNDATACOPY v1129(0x0), v1129(0x0), v1128
    0x112d: v112d = RETURNDATASIZE 
    0x112e: v112e(0x0) = CONST 
    0x1130: REVERT v112e(0x0), v112d

    Begin block 0x1131
    prev=[0x111d], succ=[0x1143, 0x1147]
    =================================
    0x1136: v1136(0x40) = CONST 
    0x1138: v1138 = MLOAD v1136(0x40)
    0x1139: v1139 = RETURNDATASIZE 
    0x113a: v113a(0x20) = CONST 
    0x113d: v113d = LT v1139, v113a(0x20)
    0x113e: v113e = ISZERO v113d
    0x113f: v113f(0x1147) = CONST 
    0x1142: JUMPI v113f(0x1147), v113e

    Begin block 0x1143
    prev=[0x1131], succ=[]
    =================================
    0x1143: v1143(0x0) = CONST 
    0x1146: REVERT v1143(0x0), v1143(0x0)

    Begin block 0x1147
    prev=[0x1131], succ=[0x1168, 0x116f]
    =================================
    0x1149: v1149 = ADD v1138, v1139
    0x114d: v114d = MLOAD v1138
    0x114f: v114f(0x20) = CONST 
    0x1151: v1151 = ADD v114f(0x20), v1138
    0x115b: v115b(0x0) = CONST 
    0x115e: v115e(0xff) = CONST 
    0x1160: v1160 = AND v115e(0xff), v114d
    0x1161: v1161 = EQ v1160, v115b(0x0)
    0x1162: v1162 = ISZERO v1161
    0x1163: v1163 = ISZERO v1162
    0x1164: v1164(0x116f) = CONST 
    0x1167: JUMPI v1164(0x116f), v1163

    Begin block 0x1168
    prev=[0x1147], succ=[0x8a7a]
    =================================
    0x116b: v116b(0x8a7a) = CONST 
    0x116e: JUMP v116b(0x8a7a)

    Begin block 0x8a7a
    prev=[0x1168], succ=[]
    =================================
    0x8a80: RETURNPRIVATE vf7aarg2, v114d

    Begin block 0x116f
    prev=[0x1147], succ=[0x8b0c]
    =================================
    0x1170: v1170(0x0) = CONST 
    0x3ac2: v3ac2(0x8b0c) = CONST 
    0x3ae2: JUMP v3ac2(0x8b0c)

    Begin block 0x8b0c
    prev=[0x116f], succ=[]
    =================================
    0x8b12: RETURNPRIVATE vf7aarg2, v1170(0x0)

}

