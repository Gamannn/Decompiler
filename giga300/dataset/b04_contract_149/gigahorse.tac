// ---- Gigahorse recovered facts ----
// Contract: b04_contract_149
// Public functions (7):
//   Donate(string)  [0x2af37ba0]
//   Donated()  [0x12285576]
//   DonatedBanner()  [0xe43a8897]
//   DonatorInteract(string)  [0xb39ad6e0]
//   DonatorSetBanner(string)  [0x3716b8b4]
//   Withdraw()  [0x57ea89b6]
//   fallback()  [0x00000000]
// Storage (1 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
// Access-guarded functions (3):
//   Donate(string) guarded by CONSTANT_0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110
//   DonatorInteract(string) guarded by CONSTANT_0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110
//   fallback() guarded by CONSTANT_0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x244d2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1fed2: v1fed2(0x244d2) = CONST 
    0x1fef2: JUMPI v1fed2(0x244d2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x24ed2]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x12285576) = CONST 
    0x3c: v3c = EQ v37(0x12285576), v35
    0x208d2: v208d2(0x24ed2) = CONST 
    0x208f2: JUMPI v208d2(0x24ed2), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x258d2]
    =================================
    0x42: v42(0x2af37ba0) = CONST 
    0x47: v47 = EQ v42(0x2af37ba0), v35
    0x212d2: v212d2(0x258d2) = CONST 
    0x212f2: JUMPI v212d2(0x258d2), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x262d2]
    =================================
    0x4d: v4d(0x3716b8b4) = CONST 
    0x52: v52 = EQ v4d(0x3716b8b4), v35
    0x21cd2: v21cd2(0x262d2) = CONST 
    0x21cf2: JUMPI v21cd2(0x262d2), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x26cd2]
    =================================
    0x58: v58(0x57ea89b6) = CONST 
    0x5d: v5d = EQ v58(0x57ea89b6), v35
    0x226d2: v226d2(0x26cd2) = CONST 
    0x226f2: JUMPI v226d2(0x26cd2), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x276d2]
    =================================
    0x63: v63(0xb39ad6e0) = CONST 
    0x68: v68 = EQ v63(0xb39ad6e0), v35
    0x230d2: v230d2(0x276d2) = CONST 
    0x230f2: JUMPI v230d2(0x276d2), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x244d2, 0x280d2]
    =================================
    0x6e: v6e(0xe43a8897) = CONST 
    0x73: v73 = EQ v6e(0xe43a8897), v35
    0x23ad2: v23ad2(0x280d2) = CONST 
    0x23af2: JUMPI v23ad2(0x280d2), v73

    Begin block 0x244d2
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x244f2: v244f2(0x78) = CONST 
    0x24512: CALLPRIVATE v244f2(0x78)

    Begin block 0x280d2
    prev=[0x6d], succ=[]
    =================================
    0x280f2: v280f2(0x23f) = CONST 
    0x28112: CALLPRIVATE v280f2(0x23f)

    Begin block 0x276d2
    prev=[0x62], succ=[]
    =================================
    0x276f2: v276f2(0x1e2) = CONST 
    0x27712: CALLPRIVATE v276f2(0x1e2)

    Begin block 0x26cd2
    prev=[0x57], succ=[]
    =================================
    0x26cf2: v26cf2(0x1cd) = CONST 
    0x26d12: CALLPRIVATE v26cf2(0x1cd)

    Begin block 0x262d2
    prev=[0x4c], succ=[]
    =================================
    0x262f2: v262f2(0x170) = CONST 
    0x26312: CALLPRIVATE v262f2(0x170)

    Begin block 0x258d2
    prev=[0x41], succ=[]
    =================================
    0x258f2: v258f2(0x11e) = CONST 
    0x25912: CALLPRIVATE v258f2(0x11e)

    Begin block 0x24ed2
    prev=[0xd], succ=[]
    =================================
    0x24ef2: v24ef2(0xc9) = CONST 
    0x24f12: CALLPRIVATE v24ef2(0xc9)

}

function Donate(string)() public {
    Begin block 0x11e
    prev=[], succ=[0x2e5]
    =================================
    0x11f: v11f(0x16e) = CONST 
    0x122: v122(0x4) = CONST 
    0x126: v126 = CALLDATALOAD v122(0x4)
    0x128: v128(0x20) = CONST 
    0x12a: v12a(0x24) = ADD v128(0x20), v122(0x4)
    0x12d: v12d = ADD v122(0x4), v126
    0x12f: v12f = CALLDATALOAD v12d
    0x131: v131(0x20) = CONST 
    0x133: v133 = ADD v131(0x20), v12d
    0x137: v137(0x1f) = CONST 
    0x139: v139 = ADD v137(0x1f), v12f
    0x13a: v13a(0x20) = CONST 
    0x13e: v13e = DIV v139, v13a(0x20)
    0x13f: v13f = MUL v13e, v13a(0x20)
    0x140: v140(0x20) = CONST 
    0x142: v142 = ADD v140(0x20), v13f
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148 = ADD v145, v142
    0x149: v149(0x40) = CONST 
    0x14b: MSTORE v149(0x40), v148
    0x153: MSTORE v145, v12f
    0x154: v154(0x20) = CONST 
    0x156: v156 = ADD v154(0x20), v145
    0x15c: CALLDATACOPY v156, v133, v12f
    0x15e: v15e = ADD v156, v12f
    0x16a: v16a(0x2e5) = CONST 
    0x16d: JUMP v16a(0x2e5)

    Begin block 0x2e5
    prev=[0x11e], succ=[0x330, 0x334]
    =================================
    0x2e6: v2e6(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x2fb: v2fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x310: v310(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = AND v2fb(0xffffffffffffffffffffffffffffffffffffffff), v2e6(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x311: v311 = CALLER 
    0x312: v312(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x327: v327 = AND v312(0xffffffffffffffffffffffffffffffffffffffff), v311
    0x328: v328 = EQ v327, v310(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x329: v329 = ISZERO v328
    0x32a: v32a = ISZERO v329
    0x32b: v32b = ISZERO v32a
    0x32c: v32c(0x334) = CONST 
    0x32f: JUMPI v32c(0x334), v32b

    Begin block 0x330
    prev=[0x2e5], succ=[]
    =================================
    0x330: v330(0x0) = CONST 
    0x333: REVERT v330(0x0), v330(0x0)

    Begin block 0x334
    prev=[0x2e5], succ=[0x3b5]
    =================================
    0x335: v335(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907) = CONST 
    0x356: v356 = CALLER 
    0x358: v358 = CALLVALUE 
    0x359: v359(0x40) = CONST 
    0x35b: v35b = MLOAD v359(0x40)
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x373: v373 = AND v35e(0xffffffffffffffffffffffffffffffffffffffff), v356
    0x374: v374(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x389: v389 = AND v374(0xffffffffffffffffffffffffffffffffffffffff), v373
    0x38b: MSTORE v35b, v389
    0x38c: v38c(0x20) = CONST 
    0x38e: v38e = ADD v38c(0x20), v35b
    0x390: v390(0x20) = CONST 
    0x392: v392 = ADD v390(0x20), v38e
    0x395: MSTORE v392, v358
    0x396: v396(0x20) = CONST 
    0x398: v398 = ADD v396(0x20), v392
    0x39b: v39b = SUB v398, v35b
    0x39d: MSTORE v38e, v39b
    0x3a1: v3a1 = MLOAD v145
    0x3a3: MSTORE v398, v3a1
    0x3a4: v3a4(0x20) = CONST 
    0x3a6: v3a6 = ADD v3a4(0x20), v398
    0x3aa: v3aa = MLOAD v145
    0x3ac: v3ac(0x20) = CONST 
    0x3ae: v3ae = ADD v3ac(0x20), v145
    0x3b3: v3b3(0x0) = CONST 
    0x2530: v2530(0x3b5) = CONST 
    0x2550: JUMP v2530(0x3b5)

    Begin block 0x3b5
    prev=[0x334, 0x3be], succ=[0x3be, 0x3d0]
    =================================
    0x3b5_0x0: v3b5_0 = PHI v3b3(0x0), v3c9
    0x3b8: v3b8 = LT v3b5_0, v3aa
    0x3b9: v3b9 = ISZERO v3b8
    0x3ba: v3ba(0x3d0) = CONST 
    0x3bd: JUMPI v3ba(0x3d0), v3b9

    Begin block 0x3be
    prev=[0x3b5], succ=[0x3b5]
    =================================
    0x3be_0x0: v3be_0 = PHI v3b3(0x0), v3c9
    0x3c0: v3c0 = ADD v3ae, v3be_0
    0x3c1: v3c1 = MLOAD v3c0
    0x3c4: v3c4 = ADD v3a6, v3be_0
    0x3c5: MSTORE v3c4, v3c1
    0x3c6: v3c6(0x20) = CONST 
    0x3c9: v3c9 = ADD v3be_0, v3c6(0x20)
    0x3cc: v3cc(0x3b5) = CONST 
    0x3cf: JUMP v3cc(0x3b5)

    Begin block 0x3d0
    prev=[0x3b5], succ=[0x3e4, 0x3fd]
    =================================
    0x3d9: v3d9 = ADD v3aa, v3a6
    0x3db: v3db(0x1f) = CONST 
    0x3dd: v3dd = AND v3db(0x1f), v3aa
    0x3df: v3df = ISZERO v3dd
    0x3e0: v3e0(0x3fd) = CONST 
    0x3e3: JUMPI v3e0(0x3fd), v3df

    Begin block 0x3e4
    prev=[0x3d0], succ=[0x3fd]
    =================================
    0x3e6: v3e6 = SUB v3d9, v3dd
    0x3e8: v3e8 = MLOAD v3e6
    0x3e9: v3e9(0x1) = CONST 
    0x3ec: v3ec(0x20) = CONST 
    0x3ee: v3ee = SUB v3ec(0x20), v3dd
    0x3ef: v3ef(0x100) = CONST 
    0x3f2: v3f2 = EXP v3ef(0x100), v3ee
    0x3f3: v3f3 = SUB v3f2, v3e9(0x1)
    0x3f4: v3f4 = NOT v3f3
    0x3f5: v3f5 = AND v3f4, v3e8
    0x3f7: MSTORE v3e6, v3f5
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: v3fa = ADD v3f8(0x20), v3e6
    0x2f30: v2f30(0x3fd) = CONST 
    0x2f50: JUMP v2f30(0x3fd)

    Begin block 0x3fd
    prev=[0x3d0, 0x3e4], succ=[0x16e]
    =================================
    0x3fd_0x1: v3fd_1 = PHI v3d9, v3fa
    0x405: v405(0x40) = CONST 
    0x407: v407 = MLOAD v405(0x40)
    0x40a: v40a = SUB v3fd_1, v407
    0x40c: LOG1 v407, v40a, v335(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907)
    0x40e: JUMP v11f(0x16e)

    Begin block 0x16e
    prev=[0x3fd], succ=[]
    =================================
    0x16f: STOP 

}

function DonatorSetBanner(string)() public {
    Begin block 0x170
    prev=[], succ=[0x177, 0x17b]
    =================================
    0x171: v171 = CALLVALUE 
    0x172: v172 = ISZERO v171
    0x173: v173(0x17b) = CONST 
    0x176: JUMPI v173(0x17b), v172

    Begin block 0x177
    prev=[0x170], succ=[]
    =================================
    0x177: v177(0x0) = CONST 
    0x17a: REVERT v177(0x0), v177(0x0)

    Begin block 0x17b
    prev=[0x170], succ=[0x1cb]
    =================================
    0x17c: v17c(0x1cb) = CONST 
    0x17f: v17f(0x4) = CONST 
    0x183: v183 = CALLDATALOAD v17f(0x4)
    0x185: v185(0x20) = CONST 
    0x187: v187(0x24) = ADD v185(0x20), v17f(0x4)
    0x18a: v18a = ADD v17f(0x4), v183
    0x18c: v18c = CALLDATALOAD v18a
    0x18e: v18e(0x20) = CONST 
    0x190: v190 = ADD v18e(0x20), v18a
    0x194: v194(0x1f) = CONST 
    0x196: v196 = ADD v194(0x1f), v18c
    0x197: v197(0x20) = CONST 
    0x19b: v19b = DIV v196, v197(0x20)
    0x19c: v19c = MUL v19b, v197(0x20)
    0x19d: v19d(0x20) = CONST 
    0x19f: v19f = ADD v19d(0x20), v19c
    0x1a0: v1a0(0x40) = CONST 
    0x1a2: v1a2 = MLOAD v1a0(0x40)
    0x1a5: v1a5 = ADD v1a2, v19f
    0x1a6: v1a6(0x40) = CONST 
    0x1a8: MSTORE v1a6(0x40), v1a5
    0x1b0: MSTORE v1a2, v18c
    0x1b1: v1b1(0x20) = CONST 
    0x1b3: v1b3 = ADD v1b1(0x20), v1a2
    0x1b9: CALLDATACOPY v1b3, v190, v18c
    0x1bb: v1bb = ADD v1b3, v18c
    0x1c7: v1c7(0x40f) = CONST 
    0x1ca: CALLPRIVATE v1c7(0x40f), v1a2, v17c(0x1cb)

    Begin block 0x1cb
    prev=[0x17b], succ=[]
    =================================
    0x1cc: STOP 

}

function Withdraw()() public {
    Begin block 0x1cd
    prev=[], succ=[0x1d4, 0x1d8]
    =================================
    0x1ce: v1ce = CALLVALUE 
    0x1cf: v1cf = ISZERO v1ce
    0x1d0: v1d0(0x1d8) = CONST 
    0x1d3: JUMPI v1d0(0x1d8), v1cf

    Begin block 0x1d4
    prev=[0x1cd], succ=[]
    =================================
    0x1d4: v1d4(0x0) = CONST 
    0x1d7: REVERT v1d4(0x0), v1d4(0x0)

    Begin block 0x1d8
    prev=[0x1cd], succ=[0x1e0]
    =================================
    0x1d9: v1d9(0x1e0) = CONST 
    0x1dc: v1dc(0x477) = CONST 
    0x1df: CALLPRIVATE v1dc(0x477), v1d9(0x1e0)

    Begin block 0x1e0
    prev=[0x1d8], succ=[]
    =================================
    0x1e1: STOP 

}

function DonatorInteract(string)() public {
    Begin block 0x1e2
    prev=[], succ=[0x1e9, 0x1ed]
    =================================
    0x1e3: v1e3 = CALLVALUE 
    0x1e4: v1e4 = ISZERO v1e3
    0x1e5: v1e5(0x1ed) = CONST 
    0x1e8: JUMPI v1e5(0x1ed), v1e4

    Begin block 0x1e9
    prev=[0x1e2], succ=[]
    =================================
    0x1e9: v1e9(0x0) = CONST 
    0x1ec: REVERT v1e9(0x0), v1e9(0x0)

    Begin block 0x1ed
    prev=[0x1e2], succ=[0x5f0]
    =================================
    0x1ee: v1ee(0x23d) = CONST 
    0x1f1: v1f1(0x4) = CONST 
    0x1f5: v1f5 = CALLDATALOAD v1f1(0x4)
    0x1f7: v1f7(0x20) = CONST 
    0x1f9: v1f9(0x24) = ADD v1f7(0x20), v1f1(0x4)
    0x1fc: v1fc = ADD v1f1(0x4), v1f5
    0x1fe: v1fe = CALLDATALOAD v1fc
    0x200: v200(0x20) = CONST 
    0x202: v202 = ADD v200(0x20), v1fc
    0x206: v206(0x1f) = CONST 
    0x208: v208 = ADD v206(0x1f), v1fe
    0x209: v209(0x20) = CONST 
    0x20d: v20d = DIV v208, v209(0x20)
    0x20e: v20e = MUL v20d, v209(0x20)
    0x20f: v20f(0x20) = CONST 
    0x211: v211 = ADD v20f(0x20), v20e
    0x212: v212(0x40) = CONST 
    0x214: v214 = MLOAD v212(0x40)
    0x217: v217 = ADD v214, v211
    0x218: v218(0x40) = CONST 
    0x21a: MSTORE v218(0x40), v217
    0x222: MSTORE v214, v1fe
    0x223: v223(0x20) = CONST 
    0x225: v225 = ADD v223(0x20), v214
    0x22b: CALLDATACOPY v225, v202, v1fe
    0x22d: v22d = ADD v225, v1fe
    0x239: v239(0x5f0) = CONST 
    0x23c: JUMP v239(0x5f0)

    Begin block 0x5f0
    prev=[0x1ed], succ=[0x63a, 0x63e]
    =================================
    0x5f1: v5f1(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61b: v61b(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v5f1(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x61c: v61c = CALLER 
    0x61d: v61d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x632: v632 = AND v61d(0xffffffffffffffffffffffffffffffffffffffff), v61c
    0x633: v633 = EQ v632, v61b(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x634: v634 = ISZERO v633
    0x635: v635 = ISZERO v634
    0x636: v636(0x63e) = CONST 
    0x639: JUMPI v636(0x63e), v635

    Begin block 0x63a
    prev=[0x5f0], succ=[]
    =================================
    0x63a: v63a(0x0) = CONST 
    0x63d: REVERT v63a(0x0), v63a(0x0)

    Begin block 0x63e
    prev=[0x5f0], succ=[0x6c0]
    =================================
    0x63f: v63f(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907) = CONST 
    0x660: v660 = CALLER 
    0x662: v662(0x0) = CONST 
    0x664: v664(0x40) = CONST 
    0x666: v666 = MLOAD v664(0x40)
    0x669: v669(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x67e: v67e = AND v669(0xffffffffffffffffffffffffffffffffffffffff), v660
    0x67f: v67f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x694: v694 = AND v67f(0xffffffffffffffffffffffffffffffffffffffff), v67e
    0x696: MSTORE v666, v694
    0x697: v697(0x20) = CONST 
    0x699: v699 = ADD v697(0x20), v666
    0x69b: v69b(0x20) = CONST 
    0x69d: v69d = ADD v69b(0x20), v699
    0x6a0: MSTORE v69d, v662(0x0)
    0x6a1: v6a1(0x20) = CONST 
    0x6a3: v6a3 = ADD v6a1(0x20), v69d
    0x6a6: v6a6 = SUB v6a3, v666
    0x6a8: MSTORE v699, v6a6
    0x6ac: v6ac = MLOAD v214
    0x6ae: MSTORE v6a3, v6ac
    0x6af: v6af(0x20) = CONST 
    0x6b1: v6b1 = ADD v6af(0x20), v6a3
    0x6b5: v6b5 = MLOAD v214
    0x6b7: v6b7(0x20) = CONST 
    0x6b9: v6b9 = ADD v6b7(0x20), v214
    0x6be: v6be(0x0) = CONST 
    0x4330: v4330(0x6c0) = CONST 
    0x4350: JUMP v4330(0x6c0)

    Begin block 0x6c0
    prev=[0x63e, 0x6c9], succ=[0x6c9, 0x6db]
    =================================
    0x6c0_0x0: v6c0_0 = PHI v6be(0x0), v6d4
    0x6c3: v6c3 = LT v6c0_0, v6b5
    0x6c4: v6c4 = ISZERO v6c3
    0x6c5: v6c5(0x6db) = CONST 
    0x6c8: JUMPI v6c5(0x6db), v6c4

    Begin block 0x6c9
    prev=[0x6c0], succ=[0x6c0]
    =================================
    0x6c9_0x0: v6c9_0 = PHI v6be(0x0), v6d4
    0x6cb: v6cb = ADD v6b9, v6c9_0
    0x6cc: v6cc = MLOAD v6cb
    0x6cf: v6cf = ADD v6b1, v6c9_0
    0x6d0: MSTORE v6cf, v6cc
    0x6d1: v6d1(0x20) = CONST 
    0x6d4: v6d4 = ADD v6c9_0, v6d1(0x20)
    0x6d7: v6d7(0x6c0) = CONST 
    0x6da: JUMP v6d7(0x6c0)

    Begin block 0x6db
    prev=[0x6c0], succ=[0x6ef, 0x708]
    =================================
    0x6e4: v6e4 = ADD v6b5, v6b1
    0x6e6: v6e6(0x1f) = CONST 
    0x6e8: v6e8 = AND v6e6(0x1f), v6b5
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x708) = CONST 
    0x6ee: JUMPI v6eb(0x708), v6ea

    Begin block 0x6ef
    prev=[0x6db], succ=[0x708]
    =================================
    0x6f1: v6f1 = SUB v6e4, v6e8
    0x6f3: v6f3 = MLOAD v6f1
    0x6f4: v6f4(0x1) = CONST 
    0x6f7: v6f7(0x20) = CONST 
    0x6f9: v6f9 = SUB v6f7(0x20), v6e8
    0x6fa: v6fa(0x100) = CONST 
    0x6fd: v6fd = EXP v6fa(0x100), v6f9
    0x6fe: v6fe = SUB v6fd, v6f4(0x1)
    0x6ff: v6ff = NOT v6fe
    0x700: v700 = AND v6ff, v6f3
    0x702: MSTORE v6f1, v700
    0x703: v703(0x20) = CONST 
    0x705: v705 = ADD v703(0x20), v6f1
    0x4d30: v4d30(0x708) = CONST 
    0x4d50: JUMP v4d30(0x708)

    Begin block 0x708
    prev=[0x6db, 0x6ef], succ=[0x23d]
    =================================
    0x708_0x1: v708_1 = PHI v6e4, v705
    0x710: v710(0x40) = CONST 
    0x712: v712 = MLOAD v710(0x40)
    0x715: v715 = SUB v708_1, v712
    0x717: LOG1 v712, v715, v63f(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907)
    0x719: JUMP v1ee(0x23d)

    Begin block 0x23d
    prev=[0x708], succ=[]
    =================================
    0x23e: STOP 

}

function DonatedBanner()() public {
    Begin block 0x23f
    prev=[], succ=[0x246, 0x24a]
    =================================
    0x240: v240 = CALLVALUE 
    0x241: v241 = ISZERO v240
    0x242: v242(0x24a) = CONST 
    0x245: JUMPI v242(0x24a), v241

    Begin block 0x246
    prev=[0x23f], succ=[]
    =================================
    0x246: v246(0x0) = CONST 
    0x249: REVERT v246(0x0), v246(0x0)

    Begin block 0x24a
    prev=[0x23f], succ=[0x252]
    =================================
    0x24b: v24b(0x252) = CONST 
    0x24e: v24e(0x71a) = CONST 
    0x251: v251_0, v251_1 = CALLPRIVATE v24e(0x71a), v24b(0x252)

    Begin block 0x252
    prev=[0x24a], succ=[0x277]
    =================================
    0x253: v253(0x40) = CONST 
    0x255: v255 = MLOAD v253(0x40)
    0x258: v258(0x20) = CONST 
    0x25a: v25a = ADD v258(0x20), v255
    0x25d: v25d = SUB v25a, v255
    0x25f: MSTORE v255, v25d
    0x263: v263 = MLOAD v251_0
    0x265: MSTORE v25a, v263
    0x266: v266(0x20) = CONST 
    0x268: v268 = ADD v266(0x20), v25a
    0x26c: v26c = MLOAD v251_0
    0x26e: v26e(0x20) = CONST 
    0x270: v270 = ADD v26e(0x20), v251_0
    0x275: v275(0x0) = CONST 
    0x1130: v1130(0x277) = CONST 
    0x1150: JUMP v1130(0x277)

    Begin block 0x277
    prev=[0x252, 0x280], succ=[0x280, 0x292]
    =================================
    0x277_0x0: v277_0 = PHI v275(0x0), v28b
    0x27a: v27a = LT v277_0, v26c
    0x27b: v27b = ISZERO v27a
    0x27c: v27c(0x292) = CONST 
    0x27f: JUMPI v27c(0x292), v27b

    Begin block 0x280
    prev=[0x277], succ=[0x277]
    =================================
    0x280_0x0: v280_0 = PHI v275(0x0), v28b
    0x282: v282 = ADD v270, v280_0
    0x283: v283 = MLOAD v282
    0x286: v286 = ADD v268, v280_0
    0x287: MSTORE v286, v283
    0x288: v288(0x20) = CONST 
    0x28b: v28b = ADD v280_0, v288(0x20)
    0x28e: v28e(0x277) = CONST 
    0x291: JUMP v28e(0x277)

    Begin block 0x292
    prev=[0x277], succ=[0x2a6, 0x2bf]
    =================================
    0x29b: v29b = ADD v26c, v268
    0x29d: v29d(0x1f) = CONST 
    0x29f: v29f = AND v29d(0x1f), v26c
    0x2a1: v2a1 = ISZERO v29f
    0x2a2: v2a2(0x2bf) = CONST 
    0x2a5: JUMPI v2a2(0x2bf), v2a1

    Begin block 0x2a6
    prev=[0x292], succ=[0x2bf]
    =================================
    0x2a8: v2a8 = SUB v29b, v29f
    0x2aa: v2aa = MLOAD v2a8
    0x2ab: v2ab(0x1) = CONST 
    0x2ae: v2ae(0x20) = CONST 
    0x2b0: v2b0 = SUB v2ae(0x20), v29f
    0x2b1: v2b1(0x100) = CONST 
    0x2b4: v2b4 = EXP v2b1(0x100), v2b0
    0x2b5: v2b5 = SUB v2b4, v2ab(0x1)
    0x2b6: v2b6 = NOT v2b5
    0x2b7: v2b7 = AND v2b6, v2aa
    0x2b9: MSTORE v2a8, v2b7
    0x2ba: v2ba(0x20) = CONST 
    0x2bc: v2bc = ADD v2ba(0x20), v2a8
    0x1b30: v1b30(0x2bf) = CONST 
    0x1b50: JUMP v1b30(0x2bf)

    Begin block 0x2bf
    prev=[0x292, 0x2a6], succ=[]
    =================================
    0x2bf_0x1: v2bf_1 = PHI v29b, v2bc
    0x2c5: v2c5(0x40) = CONST 
    0x2c7: v2c7 = MLOAD v2c5(0x40)
    0x2ca: v2ca = SUB v2bf_1, v2c7
    0x2cc: RETURN v2c7, v2ca

}

function 0x40f(v40farg0, v40farg1) private {
    Begin block 0x40f
    prev=[], succ=[0x459, 0x45d]
    =================================
    0x410: v410(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x425: v425(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43a: v43a(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = AND v425(0xffffffffffffffffffffffffffffffffffffffff), v410(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x43b: v43b = CALLER 
    0x43c: v43c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x451: v451 = AND v43c(0xffffffffffffffffffffffffffffffffffffffff), v43b
    0x452: v452 = EQ v451, v43a(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x453: v453 = ISZERO v452
    0x454: v454 = ISZERO v453
    0x455: v455(0x45d) = CONST 
    0x458: JUMPI v455(0x45d), v454

    Begin block 0x459
    prev=[0x40f], succ=[]
    =================================
    0x459: v459(0x0) = CONST 
    0x45c: REVERT v459(0x0), v459(0x0)

    Begin block 0x45d
    prev=[0x40f], succ=[0x473]
    =================================
    0x45f: v45f(0x0) = CONST 
    0x463: v463 = MLOAD v40farg0
    0x465: v465(0x20) = CONST 
    0x467: v467 = ADD v465(0x20), v40farg0
    0x469: v469(0x473) = CONST 
    0x46f: v46f(0x7b8) = CONST 
    0x472: v472_0 = CALLPRIVATE v46f(0x7b8), v463, v467, v45f(0x0), v469(0x473)

    Begin block 0x473
    prev=[0x45d], succ=[]
    =================================
    0x476: RETURNPRIVATE v40farg1

}

function 0x477(v477arg0) private {
    Begin block 0x477
    prev=[], succ=[0x4c3, 0x592]
    =================================
    0x478: v478(0x0) = CONST 
    0x47a: v47a(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x48f: v48f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a4: v4a4(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = AND v48f(0xffffffffffffffffffffffffffffffffffffffff), v47a(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x4a5: v4a5 = CALLER 
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bb: v4bb = AND v4a6(0xffffffffffffffffffffffffffffffffffffffff), v4a5
    0x4bc: v4bc = EQ v4bb, v4a4(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0x4bd: v4bd = ISZERO v4bc
    0x4be: v4be = ISZERO v4bd
    0x4bf: v4bf(0x592) = CONST 
    0x4c2: JUMPI v4bf(0x592), v4be

    Begin block 0x4c3
    prev=[0x477], succ=[0xfec0]
    =================================
    0x4c3: v4c3(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907) = CONST 
    0x4e4: v4e4 = CALLER 
    0x4e5: v4e5(0x0) = CONST 
    0x4e7: v4e7(0x40) = CONST 
    0x4e9: v4e9 = MLOAD v4e7(0x40)
    0x4ec: v4ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x501: v501 = AND v4ec(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x502: v502(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x517: v517 = AND v502(0xffffffffffffffffffffffffffffffffffffffff), v501
    0x519: MSTORE v4e9, v517
    0x51a: v51a(0x20) = CONST 
    0x51c: v51c = ADD v51a(0x20), v4e9
    0x51e: v51e(0x20) = CONST 
    0x520: v520 = ADD v51e(0x20), v51c
    0x523: MSTORE v520, v4e5(0x0)
    0x524: v524(0x20) = CONST 
    0x526: v526 = ADD v524(0x20), v520
    0x529: v529 = SUB v526, v4e9
    0x52b: MSTORE v51c, v529
    0x52c: v52c(0x22) = CONST 
    0x52f: MSTORE v526, v52c(0x22)
    0x530: v530(0x20) = CONST 
    0x532: v532 = ADD v530(0x20), v526
    0x534: v534(0x4f4d47204348454154455220415454454d5054494e4720544f20574954484452) = CONST 
    0x556: MSTORE v532, v534(0x4f4d47204348454154455220415454454d5054494e4720544f20574954484452)
    0x557: v557(0x20) = CONST 
    0x559: v559 = ADD v557(0x20), v532
    0x55a: v55a(0x4157000000000000000000000000000000000000000000000000000000000000) = CONST 
    0x57c: MSTORE v559, v55a(0x4157000000000000000000000000000000000000000000000000000000000000)
    0x57e: v57e(0x40) = CONST 
    0x580: v580 = ADD v57e(0x40), v532
    0x586: v586(0x40) = CONST 
    0x588: v588 = MLOAD v586(0x40)
    0x58b: v58b = SUB v580, v588
    0x58d: LOG1 v588, v58b, v4c3(0xede7a637bb130caf34f8b4ea7d9d91871c63875e5f4fcb491620f8c401a39907)
    0x58e: v58e(0xfec0) = CONST 
    0x591: JUMP v58e(0xfec0)

    Begin block 0xfec0
    prev=[0x4c3], succ=[]
    =================================
    0xfec2: RETURNPRIVATE v477arg0

    Begin block 0x592
    prev=[0x477], succ=[0x5e8, 0x5ec]
    =================================
    0x593: v593 = ADDRESS 
    0x596: v596 = CALLER 
    0x597: v597(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ac: v5ac = AND v597(0xffffffffffffffffffffffffffffffffffffffff), v596
    0x5ad: v5ad(0x8fc) = CONST 
    0x5b1: v5b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c6: v5c6 = AND v5b1(0xffffffffffffffffffffffffffffffffffffffff), v593
    0x5c7: v5c7 = BALANCE v5c6
    0x5ca: v5ca = ISZERO v5c7
    0x5cb: v5cb = MUL v5ca, v5ad(0x8fc)
    0x5cd: v5cd(0x40) = CONST 
    0x5cf: v5cf = MLOAD v5cd(0x40)
    0x5d0: v5d0(0x0) = CONST 
    0x5d2: v5d2(0x40) = CONST 
    0x5d4: v5d4 = MLOAD v5d2(0x40)
    0x5d7: v5d7 = SUB v5cf, v5d4
    0x5dc: v5dc = CALL v5cb, v5ac, v5c7, v5d4, v5d7, v5d4, v5d0(0x0)
    0x5e2: v5e2 = ISZERO v5dc
    0x5e3: v5e3 = ISZERO v5e2
    0x5e4: v5e4(0x5ec) = CONST 
    0x5e7: JUMPI v5e4(0x5ec), v5e3

    Begin block 0x5e8
    prev=[0x592], succ=[]
    =================================
    0x5e8: v5e8(0x0) = CONST 
    0x5eb: REVERT v5e8(0x0), v5e8(0x0)

    Begin block 0x5ec
    prev=[0x592], succ=[0xff30]
    =================================
    0x3930: v3930(0xff30) = CONST 
    0x3950: JUMP v3930(0xff30)

    Begin block 0xff30
    prev=[0x5ec], succ=[]
    =================================
    0xff32: RETURNPRIVATE v477arg0

}

function 0x71a(v71aarg0) private {
    Begin block 0x71a
    prev=[], succ=[0x76a, 0xfee2]
    =================================
    0x71b: v71b(0x0) = CONST 
    0x71e: v71e = SLOAD v71b(0x0)
    0x71f: v71f(0x1) = CONST 
    0x722: v722(0x1) = CONST 
    0x724: v724 = AND v722(0x1), v71e
    0x725: v725 = ISZERO v724
    0x726: v726(0x100) = CONST 
    0x729: v729 = MUL v726(0x100), v725
    0x72a: v72a = SUB v729, v71f(0x1)
    0x72b: v72b = AND v72a, v71e
    0x72c: v72c(0x2) = CONST 
    0x72f: v72f = DIV v72b, v72c(0x2)
    0x731: v731(0x1f) = CONST 
    0x733: v733 = ADD v731(0x1f), v72f
    0x734: v734(0x20) = CONST 
    0x738: v738 = DIV v733, v734(0x20)
    0x739: v739 = MUL v738, v734(0x20)
    0x73a: v73a(0x20) = CONST 
    0x73c: v73c = ADD v73a(0x20), v739
    0x73d: v73d(0x40) = CONST 
    0x73f: v73f = MLOAD v73d(0x40)
    0x742: v742 = ADD v73f, v73c
    0x743: v743(0x40) = CONST 
    0x745: MSTORE v743(0x40), v742
    0x74c: MSTORE v73f, v72f
    0x74d: v74d(0x20) = CONST 
    0x74f: v74f = ADD v74d(0x20), v73f
    0x752: v752 = SLOAD v71b(0x0)
    0x753: v753(0x1) = CONST 
    0x756: v756(0x1) = CONST 
    0x758: v758 = AND v756(0x1), v752
    0x759: v759 = ISZERO v758
    0x75a: v75a(0x100) = CONST 
    0x75d: v75d = MUL v75a(0x100), v759
    0x75e: v75e = SUB v75d, v753(0x1)
    0x75f: v75f = AND v75e, v752
    0x760: v760(0x2) = CONST 
    0x763: v763 = DIV v75f, v760(0x2)
    0x765: v765 = ISZERO v763
    0x766: v766(0xfee2) = CONST 
    0x769: JUMPI v766(0xfee2), v765

    Begin block 0x76a
    prev=[0x71a], succ=[0x772, 0x785]
    =================================
    0x76b: v76b(0x1f) = CONST 
    0x76d: v76d = LT v76b(0x1f), v763
    0x76e: v76e(0x785) = CONST 
    0x771: JUMPI v76e(0x785), v76d

    Begin block 0x772
    prev=[0x76a], succ=[0xff09]
    =================================
    0x772: v772(0x100) = CONST 
    0x777: v777 = SLOAD v71b(0x0)
    0x778: v778 = DIV v777, v772(0x100)
    0x779: v779 = MUL v778, v772(0x100)
    0x77b: MSTORE v74f, v779
    0x77d: v77d(0x20) = CONST 
    0x77f: v77f = ADD v77d(0x20), v74f
    0x781: v781(0xff09) = CONST 
    0x784: JUMP v781(0xff09)

    Begin block 0xff09
    prev=[0x772], succ=[]
    =================================
    0xff10: RETURNPRIVATE v71aarg0, v73f, v71aarg0

    Begin block 0x785
    prev=[0x76a], succ=[0x793]
    =================================
    0x787: v787 = ADD v74f, v763
    0x78a: v78a(0x0) = CONST 
    0x78c: MSTORE v78a(0x0), v71b(0x0)
    0x78d: v78d(0x20) = CONST 
    0x78f: v78f(0x0) = CONST 
    0x791: v791 = SHA3 v78f(0x0), v78d(0x20)
    0x5730: v5730(0x793) = CONST 
    0x5750: JUMP v5730(0x793)

    Begin block 0x793
    prev=[0x785, 0x793], succ=[0x793, 0x7a7]
    =================================
    0x793_0x0: v793_0 = PHI v74f, v79f
    0x793_0x1: v793_1 = PHI v791, v79b
    0x795: v795 = SLOAD v793_1
    0x797: MSTORE v793_0, v795
    0x799: v799(0x1) = CONST 
    0x79b: v79b = ADD v799(0x1), v793_1
    0x79d: v79d(0x20) = CONST 
    0x79f: v79f = ADD v79d(0x20), v793_0
    0x7a2: v7a2 = GT v787, v79f
    0x7a3: v7a3(0x793) = CONST 
    0x7a6: JUMPI v7a3(0x793), v7a2

    Begin block 0x7a7
    prev=[0x793], succ=[0xff52]
    =================================
    0x7a9: v7a9 = SUB v79f, v787
    0x7aa: v7aa(0x1f) = CONST 
    0x7ac: v7ac = AND v7aa(0x1f), v7a9
    0x7ae: v7ae = ADD v787, v7ac
    0x6130: v6130(0xff52) = CONST 
    0x6150: JUMP v6130(0xff52)

    Begin block 0xff52
    prev=[0x7a7], succ=[]
    =================================
    0xff59: RETURNPRIVATE v71aarg0, v73f, v71aarg0

    Begin block 0xfee2
    prev=[0x71a], succ=[]
    =================================
    0xfee9: RETURNPRIVATE v71aarg0, v73f, v71aarg0

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[0xc3, 0xc7]
    =================================
    0x79: v79(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x8e: v8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3: va3(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = AND v8e(0xffffffffffffffffffffffffffffffffffffffff), v79(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0xa4: va4 = CALLER 
    0xa5: va5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba: vba = AND va5(0xffffffffffffffffffffffffffffffffffffffff), va4
    0xbb: vbb = EQ vba, va3(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0xbc: vbc = ISZERO vbb
    0xbd: vbd = ISZERO vbc
    0xbe: vbe = ISZERO vbd
    0xbf: vbf(0xc7) = CONST 
    0xc2: JUMPI vbf(0xc7), vbe

    Begin block 0xc3
    prev=[0x78], succ=[]
    =================================
    0xc3: vc3(0x0) = CONST 
    0xc6: REVERT vc3(0x0), vc3(0x0)

    Begin block 0xc7
    prev=[0x78], succ=[]
    =================================
    0xc8: STOP 

}

function 0x7b8(v7b8arg0, v7b8arg1, v7b8arg2, v7b8arg3) private {
    Begin block 0x7b8
    prev=[], succ=[0x7e9, 0x7f9]
    =================================
    0x7bb: v7bb = SLOAD v7b8arg2
    0x7bc: v7bc(0x1) = CONST 
    0x7bf: v7bf(0x1) = CONST 
    0x7c1: v7c1 = AND v7bf(0x1), v7bb
    0x7c2: v7c2 = ISZERO v7c1
    0x7c3: v7c3(0x100) = CONST 
    0x7c6: v7c6 = MUL v7c3(0x100), v7c2
    0x7c7: v7c7 = SUB v7c6, v7bc(0x1)
    0x7c8: v7c8 = AND v7c7, v7bb
    0x7c9: v7c9(0x2) = CONST 
    0x7cc: v7cc = DIV v7c8, v7c9(0x2)
    0x7ce: v7ce(0x0) = CONST 
    0x7d0: MSTORE v7ce(0x0), v7b8arg2
    0x7d1: v7d1(0x20) = CONST 
    0x7d3: v7d3(0x0) = CONST 
    0x7d5: v7d5 = SHA3 v7d3(0x0), v7d1(0x20)
    0x7d7: v7d7(0x1f) = CONST 
    0x7d9: v7d9 = ADD v7d7(0x1f), v7cc
    0x7da: v7da(0x20) = CONST 
    0x7dd: v7dd = DIV v7d9, v7da(0x20)
    0x7df: v7df = ADD v7d5, v7dd
    0x7e2: v7e2(0x1f) = CONST 
    0x7e4: v7e4 = LT v7e2(0x1f), v7b8arg0
    0x7e5: v7e5(0x7f9) = CONST 
    0x7e8: JUMPI v7e5(0x7f9), v7e4

    Begin block 0x7e9
    prev=[0x7b8], succ=[0x827]
    =================================
    0x7ea: v7ea = MLOAD v7b8arg1
    0x7eb: v7eb(0xff) = CONST 
    0x7ed: v7ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v7eb(0xff)
    0x7ee: v7ee = AND v7ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v7ea
    0x7f1: v7f1 = ADD v7b8arg0, v7b8arg0
    0x7f2: v7f2 = OR v7f1, v7ee
    0x7f4: SSTORE v7b8arg2, v7f2
    0x7f5: v7f5(0x827) = CONST 
    0x7f8: JUMP v7f5(0x827)

    Begin block 0x827
    prev=[0x7f9, 0x7e9, 0x826], succ=[0x834]
    =================================
    0x827_0x1: v827_1 = PHI v7d5, v820
    0x82b: v82b(0x834) = CONST 
    0x830: v830(0x838) = CONST 
    0x833: v833_0 = CALLPRIVATE v830(0x838), v827_1, v7df, v82b(0x834)

    Begin block 0x834
    prev=[0x827], succ=[]
    =================================
    0x837: RETURNPRIVATE v7b8arg3, v7b8arg2

    Begin block 0x7f9
    prev=[0x7b8], succ=[0x808, 0x827]
    =================================
    0x7fc: v7fc = ADD v7b8arg0, v7b8arg0
    0x7fd: v7fd(0x1) = CONST 
    0x7ff: v7ff = ADD v7fd(0x1), v7fc
    0x801: SSTORE v7b8arg2, v7ff
    0x803: v803 = ISZERO v7b8arg0
    0x804: v804(0x827) = CONST 
    0x807: JUMPI v804(0x827), v803

    Begin block 0x808
    prev=[0x7f9], succ=[0x80b]
    =================================
    0x80a: v80a = ADD v7b8arg1, v7b8arg0
    0x6b30: v6b30(0x80b) = CONST 
    0x6b50: JUMP v6b30(0x80b)

    Begin block 0x80b
    prev=[0x808, 0x814], succ=[0x814, 0x826]
    =================================
    0x80b_0x2: v80b_2 = PHI v81b, v7b8arg1
    0x80e: v80e = GT v80a, v80b_2
    0x80f: v80f = ISZERO v80e
    0x810: v810(0x826) = CONST 
    0x813: JUMPI v810(0x826), v80f

    Begin block 0x814
    prev=[0x80b], succ=[0x80b]
    =================================
    0x814_0x1: v814_1 = PHI v7d5, v820
    0x814_0x2: v814_2 = PHI v81b, v7b8arg1
    0x815: v815 = MLOAD v814_2
    0x817: SSTORE v814_1, v815
    0x819: v819(0x20) = CONST 
    0x81b: v81b = ADD v819(0x20), v814_2
    0x81e: v81e(0x1) = CONST 
    0x820: v820 = ADD v81e(0x1), v814_1
    0x822: v822(0x80b) = CONST 
    0x825: JUMP v822(0x80b)

    Begin block 0x826
    prev=[0x80b], succ=[0x827]
    =================================
    0x7530: v7530(0x827) = CONST 
    0x7550: JUMP v7530(0x827)

}

function 0x838(v838arg0, v838arg1, v838arg2) private {
    Begin block 0x838
    prev=[], succ=[0x85a]
    =================================
    0x839: v839(0x85a) = CONST 
    0x7f30: v7f30(0x83e) = CONST 
    0x7f50: v7f50_0 = CALLPRIVATE v7f30(0x83e), v838arg0, v838arg1, v839(0x85a)

    Begin block 0x85a
    prev=[0x838], succ=[]
    =================================
    0x85c: RETURNPRIVATE v838arg2, v7f50_0

}

function 0x83e(v83earg0, v83earg1, v83earg2) private {
    Begin block 0x83e
    prev=[0x847], succ=[0x847, 0x856]
    =================================
    0x83e_0x0: v83e_0 = PHI v851, v83earg0
    0x841: v841 = GT v83earg1, v83e_0
    0x842: v842 = ISZERO v841
    0x843: v843(0x856) = CONST 
    0x846: JUMPI v843(0x856), v842

    Begin block 0x847
    prev=[0x83e], succ=[0x83e]
    =================================
    0x847: v847(0x0) = CONST 
    0x847_0x0: v847_0 = PHI v851, v83earg0
    0x84a: v84a(0x0) = CONST 
    0x84d: SSTORE v847_0, v84a(0x0)
    0x84f: v84f(0x1) = CONST 
    0x851: v851 = ADD v84f(0x1), v847_0
    0x852: v852(0x83e) = CONST 
    0x855: JUMP v852(0x83e)

    Begin block 0x83e
    prev=[0x847], succ=[0x847, 0x856]
    =================================
    0x83e_0x0: v83e_0 = PHI v851, v83earg0
    0x841: v841 = GT v83earg1, v83e_0
    0x842: v842 = ISZERO v841
    0x843: v843(0x856) = CONST 
    0x846: JUMPI v843(0x856), v842

    Begin block 0x856
    prev=[0x83e], succ=[]
    =================================
    0x859: RETURNPRIVATE v83earg2, v83earg1

}

function Donated()() public {
    Begin block 0xc9
    prev=[], succ=[0xd0, 0xd4]
    =================================
    0xca: vca = CALLVALUE 
    0xcb: vcb = ISZERO vca
    0xcc: vcc(0xd4) = CONST 
    0xcf: JUMPI vcc(0xd4), vcb

    Begin block 0xd0
    prev=[0xc9], succ=[]
    =================================
    0xd0: vd0(0x0) = CONST 
    0xd3: REVERT vd0(0x0), vd0(0x0)

    Begin block 0xd4
    prev=[0xc9], succ=[0x2cd]
    =================================
    0xd5: vd5(0xdc) = CONST 
    0xd8: vd8(0x2cd) = CONST 
    0xdb: JUMP vd8(0x2cd)

    Begin block 0x2cd
    prev=[0xd4], succ=[0xdc]
    =================================
    0x2ce: v2ce(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110) = CONST 
    0x2e4: JUMP vd5(0xdc)

    Begin block 0xdc
    prev=[0x2cd], succ=[]
    =================================
    0xdd: vdd(0x40) = CONST 
    0xdf: vdf = MLOAD vdd(0x40)
    0xe2: ve2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7: vf7 = AND ve2(0xffffffffffffffffffffffffffffffffffffffff), v2ce(0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110)
    0xf8: vf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d: v10d = AND vf8(0xffffffffffffffffffffffffffffffffffffffff), vf7
    0x10f: MSTORE vdf, v10d
    0x110: v110(0x20) = CONST 
    0x112: v112 = ADD v110(0x20), vdf
    0x116: v116(0x40) = CONST 
    0x118: v118 = MLOAD v116(0x40)
    0x11b: v11b = SUB v112, v118
    0x11d: RETURN v118, v11b

}

