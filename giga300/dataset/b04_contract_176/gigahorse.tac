// ---- Gigahorse recovered facts ----
// Contract: b04_contract_176
// Public functions (15):
//   bounty()  [0x943dfef1]
//   buy(address)  [0xf088d547]
//   checkBalance()  [0xc71daccb]
//   checkInvestments(address)  [0x835c1154]
//   checkReferral(address)  [0xc19f80e]
//   checkWithdrawals(address)  [0x9d9fcc72]
//   fallback()  [0x00000000]
//   getBalance(address)  [0xf8b2cb4f]
//   minimum()  [0x52d6804d]
//   owner()  [0x8da5cb5b]
//   ownerWallet()  [0x9335dcb7]
//   stakingRequirement()  [0x56d399e8]
//   step()  [0xe25fe175]
//   transferOwnership(address,address)  [0x6d435421]
//   withdraw()  [0x3ccfd60b]
// Storage (9 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (1):
//   transferOwnership(address,address) guarded by stor0x8_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x4130c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x37d0c: v37d0c(0x4130c) = CONST 
    0x37d2c: JUMPI v37d0c(0x4130c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x41d0c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xc19f80e) = CONST 
    0x3c: v3c = EQ v37(0xc19f80e), v35
    0x3870c: v3870c(0x41d0c) = CONST 
    0x3872c: JUMPI v3870c(0x41d0c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x4270c]
    =================================
    0x42: v42(0x3ccfd60b) = CONST 
    0x47: v47 = EQ v42(0x3ccfd60b), v35
    0x3910c: v3910c(0x4270c) = CONST 
    0x3912c: JUMPI v3910c(0x4270c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x4310c]
    =================================
    0x4d: v4d(0x52d6804d) = CONST 
    0x52: v52 = EQ v4d(0x52d6804d), v35
    0x39b0c: v39b0c(0x4310c) = CONST 
    0x39b2c: JUMPI v39b0c(0x4310c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x43b0c]
    =================================
    0x58: v58(0x56d399e8) = CONST 
    0x5d: v5d = EQ v58(0x56d399e8), v35
    0x3a50c: v3a50c(0x43b0c) = CONST 
    0x3a52c: JUMPI v3a50c(0x43b0c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x4450c]
    =================================
    0x63: v63(0x6d435421) = CONST 
    0x68: v68 = EQ v63(0x6d435421), v35
    0x3af0c: v3af0c(0x4450c) = CONST 
    0x3af2c: JUMPI v3af0c(0x4450c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x44f0c]
    =================================
    0x6e: v6e(0x835c1154) = CONST 
    0x73: v73 = EQ v6e(0x835c1154), v35
    0x3b90c: v3b90c(0x44f0c) = CONST 
    0x3b92c: JUMPI v3b90c(0x44f0c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x4590c]
    =================================
    0x79: v79(0x8da5cb5b) = CONST 
    0x7e: v7e = EQ v79(0x8da5cb5b), v35
    0x3c30c: v3c30c(0x4590c) = CONST 
    0x3c32c: JUMPI v3c30c(0x4590c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4630c]
    =================================
    0x84: v84(0x9335dcb7) = CONST 
    0x89: v89 = EQ v84(0x9335dcb7), v35
    0x3cd0c: v3cd0c(0x4630c) = CONST 
    0x3cd2c: JUMPI v3cd0c(0x4630c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x46d0c]
    =================================
    0x8f: v8f(0x943dfef1) = CONST 
    0x94: v94 = EQ v8f(0x943dfef1), v35
    0x3d70c: v3d70c(0x46d0c) = CONST 
    0x3d72c: JUMPI v3d70c(0x46d0c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4770c]
    =================================
    0x9a: v9a(0x9d9fcc72) = CONST 
    0x9f: v9f = EQ v9a(0x9d9fcc72), v35
    0x3e10c: v3e10c(0x4770c) = CONST 
    0x3e12c: JUMPI v3e10c(0x4770c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4810c]
    =================================
    0xa5: va5(0xc71daccb) = CONST 
    0xaa: vaa = EQ va5(0xc71daccb), v35
    0x3eb0c: v3eb0c(0x4810c) = CONST 
    0x3eb2c: JUMPI v3eb0c(0x4810c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x48b0c]
    =================================
    0xb0: vb0(0xe25fe175) = CONST 
    0xb5: vb5 = EQ vb0(0xe25fe175), v35
    0x3f50c: v3f50c(0x48b0c) = CONST 
    0x3f52c: JUMPI v3f50c(0x48b0c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4950c]
    =================================
    0xbb: vbb(0xf088d547) = CONST 
    0xc0: vc0 = EQ vbb(0xf088d547), v35
    0x3ff0c: v3ff0c(0x4950c) = CONST 
    0x3ff2c: JUMPI v3ff0c(0x4950c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x4130c, 0x49f0c]
    =================================
    0xc6: vc6(0xf8b2cb4f) = CONST 
    0xcb: vcb = EQ vc6(0xf8b2cb4f), v35
    0x4090c: v4090c(0x49f0c) = CONST 
    0x4092c: JUMPI v4090c(0x49f0c), vcb

    Begin block 0x4130c
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x4132c: v4132c(0xd0) = CONST 
    0x4134c: CALLPRIVATE v4132c(0xd0)

    Begin block 0x49f0c
    prev=[0xc5], succ=[]
    =================================
    0x49f2c: v49f2c(0x41a) = CONST 
    0x49f4c: CALLPRIVATE v49f2c(0x41a)

    Begin block 0x4950c
    prev=[0xba], succ=[]
    =================================
    0x4952c: v4952c(0x3e4) = CONST 
    0x4954c: CALLPRIVATE v4952c(0x3e4)

    Begin block 0x48b0c
    prev=[0xaf], succ=[]
    =================================
    0x48b2c: v48b2c(0x3b9) = CONST 
    0x48b4c: CALLPRIVATE v48b2c(0x3b9)

    Begin block 0x4810c
    prev=[0xa4], succ=[]
    =================================
    0x4812c: v4812c(0x38e) = CONST 
    0x4814c: CALLPRIVATE v4812c(0x38e)

    Begin block 0x4770c
    prev=[0x99], succ=[]
    =================================
    0x4772c: v4772c(0x337) = CONST 
    0x4774c: CALLPRIVATE v4772c(0x337)

    Begin block 0x46d0c
    prev=[0x8e], succ=[]
    =================================
    0x46d2c: v46d2c(0x320) = CONST 
    0x46d4c: CALLPRIVATE v46d2c(0x320)

    Begin block 0x4630c
    prev=[0x83], succ=[]
    =================================
    0x4632c: v4632c(0x2c9) = CONST 
    0x4634c: CALLPRIVATE v4632c(0x2c9)

    Begin block 0x4590c
    prev=[0x78], succ=[]
    =================================
    0x4592c: v4592c(0x272) = CONST 
    0x4594c: CALLPRIVATE v4592c(0x272)

    Begin block 0x44f0c
    prev=[0x6d], succ=[]
    =================================
    0x44f2c: v44f2c(0x21b) = CONST 
    0x44f4c: CALLPRIVATE v44f2c(0x21b)

    Begin block 0x4450c
    prev=[0x62], succ=[]
    =================================
    0x4452c: v4452c(0x1b8) = CONST 
    0x4454c: CALLPRIVATE v4452c(0x1b8)

    Begin block 0x43b0c
    prev=[0x57], succ=[]
    =================================
    0x43b2c: v43b2c(0x18d) = CONST 
    0x43b4c: CALLPRIVATE v43b2c(0x18d)

    Begin block 0x4310c
    prev=[0x4c], succ=[]
    =================================
    0x4312c: v4312c(0x162) = CONST 
    0x4314c: CALLPRIVATE v4312c(0x162)

    Begin block 0x4270c
    prev=[0x41], succ=[]
    =================================
    0x4272c: v4272c(0x133) = CONST 
    0x4274c: CALLPRIVATE v4272c(0x133)

    Begin block 0x41d0c
    prev=[0xd], succ=[]
    =================================
    0x41d2c: v41d2c(0xdc) = CONST 
    0x41d4c: CALLPRIVATE v41d2c(0xdc)

}

function 0x1016(v1016arg0, v1016arg1, v1016arg2) private {
    Begin block 0x1016
    prev=[], succ=[0x1029, 0x102a]
    =================================
    0x1017: v1017(0x0) = CONST 
    0x101c: v101c = ADD v1016arg1, v1016arg0
    0x1021: v1021 = LT v101c, v1016arg1
    0x1022: v1022 = ISZERO v1021
    0x1023: v1023 = ISZERO v1022
    0x1024: v1024 = ISZERO v1023
    0x1025: v1025(0x102a) = CONST 
    0x1028: JUMPI v1025(0x102a), v1024

    Begin block 0x1029
    prev=[0x1016], succ=[]
    =================================
    0x1029: THROW 

    Begin block 0x102a
    prev=[0x1016], succ=[]
    =================================
    0x1033: RETURNPRIVATE v1016arg2, v101c

}

function 0x1034(v1034arg0, v1034arg1, v1034arg2) private {
    Begin block 0x1034
    prev=[], succ=[0x1041, 0x1042]
    =================================
    0x1035: v1035(0x0) = CONST 
    0x1039: v1039 = GT v1034arg0, v1034arg1
    0x103a: v103a = ISZERO v1039
    0x103b: v103b = ISZERO v103a
    0x103c: v103c = ISZERO v103b
    0x103d: v103d(0x1042) = CONST 
    0x1040: JUMPI v103d(0x1042), v103c

    Begin block 0x1041
    prev=[0x1034], succ=[]
    =================================
    0x1041: THROW 

    Begin block 0x1042
    prev=[0x1034], succ=[]
    =================================
    0x1045: v1045 = SUB v1034arg1, v1034arg0
    0x104c: RETURNPRIVATE v1034arg2, v1045

}

function withdraw()() public {
    Begin block 0x133
    prev=[], succ=[0x13b, 0x13f]
    =================================
    0x134: v134 = CALLVALUE 
    0x136: v136 = ISZERO v134
    0x137: v137(0x13f) = CONST 
    0x13a: JUMPI v137(0x13f), v136

    Begin block 0x13b
    prev=[0x133], succ=[]
    =================================
    0x13b: v13b(0x0) = CONST 
    0x13e: REVERT v13b(0x0), v13b(0x0)

    Begin block 0x13f
    prev=[0x133], succ=[0x148]
    =================================
    0x141: v141(0x148) = CONST 
    0x144: v144(0x8b6) = CONST 
    0x147: v147_0 = CALLPRIVATE v144(0x8b6), v141(0x148)

    Begin block 0x148
    prev=[0x13f], succ=[]
    =================================
    0x149: v149(0x40) = CONST 
    0x14b: v14b = MLOAD v149(0x40)
    0x14e: v14e = ISZERO v147_0
    0x14f: v14f = ISZERO v14e
    0x150: v150 = ISZERO v14f
    0x151: v151 = ISZERO v150
    0x153: MSTORE v14b, v151
    0x154: v154(0x20) = CONST 
    0x156: v156 = ADD v154(0x20), v14b
    0x15a: v15a(0x40) = CONST 
    0x15c: v15c = MLOAD v15a(0x40)
    0x15f: v15f = SUB v156, v15c
    0x161: RETURN v15c, v15f

}

function minimum()() public {
    Begin block 0x162
    prev=[], succ=[0x16a, 0x16e]
    =================================
    0x163: v163 = CALLVALUE 
    0x165: v165 = ISZERO v163
    0x166: v166(0x16e) = CONST 
    0x169: JUMPI v166(0x16e), v165

    Begin block 0x16a
    prev=[0x162], succ=[]
    =================================
    0x16a: v16a(0x0) = CONST 
    0x16d: REVERT v16a(0x0), v16a(0x0)

    Begin block 0x16e
    prev=[0x162], succ=[0xa94]
    =================================
    0x170: v170(0x177) = CONST 
    0x173: v173(0xa94) = CONST 
    0x176: JUMP v173(0xa94)

    Begin block 0xa94
    prev=[0x16e], succ=[0x177]
    =================================
    0xa95: va95(0x5) = CONST 
    0xa97: va97 = SLOAD va95(0x5)
    0xa99: JUMP v170(0x177)

    Begin block 0x177
    prev=[0xa94], succ=[]
    =================================
    0x178: v178(0x40) = CONST 
    0x17a: v17a = MLOAD v178(0x40)
    0x17e: MSTORE v17a, va97
    0x17f: v17f(0x20) = CONST 
    0x181: v181 = ADD v17f(0x20), v17a
    0x185: v185(0x40) = CONST 
    0x187: v187 = MLOAD v185(0x40)
    0x18a: v18a = SUB v181, v187
    0x18c: RETURN v187, v18a

}

function stakingRequirement()() public {
    Begin block 0x18d
    prev=[], succ=[0x195, 0x199]
    =================================
    0x18e: v18e = CALLVALUE 
    0x190: v190 = ISZERO v18e
    0x191: v191(0x199) = CONST 
    0x194: JUMPI v191(0x199), v190

    Begin block 0x195
    prev=[0x18d], succ=[]
    =================================
    0x195: v195(0x0) = CONST 
    0x198: REVERT v195(0x0), v195(0x0)

    Begin block 0x199
    prev=[0x18d], succ=[0xa9a]
    =================================
    0x19b: v19b(0x1a2) = CONST 
    0x19e: v19e(0xa9a) = CONST 
    0x1a1: JUMP v19e(0xa9a)

    Begin block 0xa9a
    prev=[0x199], succ=[0x1a2]
    =================================
    0xa9b: va9b(0x6) = CONST 
    0xa9d: va9d = SLOAD va9b(0x6)
    0xa9f: JUMP v19b(0x1a2)

    Begin block 0x1a2
    prev=[0xa9a], succ=[]
    =================================
    0x1a3: v1a3(0x40) = CONST 
    0x1a5: v1a5 = MLOAD v1a3(0x40)
    0x1a9: MSTORE v1a5, va9d
    0x1aa: v1aa(0x20) = CONST 
    0x1ac: v1ac = ADD v1aa(0x20), v1a5
    0x1b0: v1b0(0x40) = CONST 
    0x1b2: v1b2 = MLOAD v1b0(0x40)
    0x1b5: v1b5 = SUB v1ac, v1b2
    0x1b7: RETURN v1b2, v1b5

}

function transferOwnership(address,address)() public {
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
    prev=[0x1b8], succ=[0xaa0]
    =================================
    0x1c6: v1c6(0x219) = CONST 
    0x1c9: v1c9(0x4) = CONST 
    0x1cc: v1cc = CALLDATASIZE 
    0x1cd: v1cd = SUB v1cc, v1c9(0x4)
    0x1cf: v1cf = ADD v1c9(0x4), v1cd
    0x1d3: v1d3 = CALLDATALOAD v1c9(0x4)
    0x1d4: v1d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e9: v1e9 = AND v1d4(0xffffffffffffffffffffffffffffffffffffffff), v1d3
    0x1eb: v1eb(0x20) = CONST 
    0x1ed: v1ed(0x24) = ADD v1eb(0x20), v1c9(0x4)
    0x1f3: v1f3 = CALLDATALOAD v1ed(0x24)
    0x1f4: v1f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x209: v209 = AND v1f4(0xffffffffffffffffffffffffffffffffffffffff), v1f3
    0x20b: v20b(0x20) = CONST 
    0x20d: v20d(0x44) = ADD v20b(0x20), v1ed(0x24)
    0x215: v215(0xaa0) = CONST 
    0x218: JUMP v215(0xaa0)

    Begin block 0xaa0
    prev=[0x1c4], succ=[0xaf8, 0xafc]
    =================================
    0xaa1: vaa1(0x8) = CONST 
    0xaa3: vaa3(0x0) = CONST 
    0xaa6: vaa6 = SLOAD vaa1(0x8)
    0xaa8: vaa8(0x100) = CONST 
    0xaab: vaab(0x1) = EXP vaa8(0x100), vaa3(0x0)
    0xaad: vaad = DIV vaa6, vaab(0x1)
    0xaae: vaae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac3: vac3 = AND vaae(0xffffffffffffffffffffffffffffffffffffffff), vaad
    0xac4: vac4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad9: vad9 = AND vac4(0xffffffffffffffffffffffffffffffffffffffff), vac3
    0xada: vada = CALLER 
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf0: vaf0 = AND vadb(0xffffffffffffffffffffffffffffffffffffffff), vada
    0xaf1: vaf1 = EQ vaf0, vad9
    0xaf2: vaf2 = ISZERO vaf1
    0xaf3: vaf3 = ISZERO vaf2
    0xaf4: vaf4(0xafc) = CONST 
    0xaf7: JUMPI vaf4(0xafc), vaf3

    Begin block 0xaf8
    prev=[0xaa0], succ=[]
    =================================
    0xaf8: vaf8(0x0) = CONST 
    0xafb: REVERT vaf8(0x0), vaf8(0x0)

    Begin block 0xafc
    prev=[0xaa0], succ=[0xb34, 0xb38]
    =================================
    0xafd: vafd(0x0) = CONST 
    0xaff: vaff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb14: vb14(0x0) = AND vaff(0xffffffffffffffffffffffffffffffffffffffff), vafd(0x0)
    0xb16: vb16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2b: vb2b = AND vb16(0xffffffffffffffffffffffffffffffffffffffff), v1e9
    0xb2c: vb2c = EQ vb2b, vb14(0x0)
    0xb2d: vb2d = ISZERO vb2c
    0xb2e: vb2e = ISZERO vb2d
    0xb2f: vb2f = ISZERO vb2e
    0xb30: vb30(0xb38) = CONST 
    0xb33: JUMPI vb30(0xb38), vb2f

    Begin block 0xb34
    prev=[0xafc], succ=[]
    =================================
    0xb34: vb34(0x0) = CONST 
    0xb37: REVERT vb34(0x0), vb34(0x0)

    Begin block 0xb38
    prev=[0xafc], succ=[0x219]
    =================================
    0xb3a: vb3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4f: vb4f = AND vb3a(0xffffffffffffffffffffffffffffffffffffffff), v1e9
    0xb50: vb50(0x8) = CONST 
    0xb52: vb52(0x0) = CONST 
    0xb55: vb55 = SLOAD vb50(0x8)
    0xb57: vb57(0x100) = CONST 
    0xb5a: vb5a(0x1) = EXP vb57(0x100), vb52(0x0)
    0xb5c: vb5c = DIV vb55, vb5a(0x1)
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb73: vb73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb88: vb88 = AND vb73(0xffffffffffffffffffffffffffffffffffffffff), vb72
    0xb89: vb89(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xbaa: vbaa(0x40) = CONST 
    0xbac: vbac = MLOAD vbaa(0x40)
    0xbad: vbad(0x40) = CONST 
    0xbaf: vbaf = MLOAD vbad(0x40)
    0xbb2: vbb2 = SUB vbac, vbaf
    0xbb4: LOG3 vbaf, vbb2, vb89(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vb88, vb4f
    0xbb6: vbb6(0x8) = CONST 
    0xbb8: vbb8(0x0) = CONST 
    0xbba: vbba(0x100) = CONST 
    0xbbd: vbbd(0x1) = EXP vbba(0x100), vbb8(0x0)
    0xbbf: vbbf = SLOAD vbb6(0x8)
    0xbc1: vbc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd6: vbd6(0xffffffffffffffffffffffffffffffffffffffff) = MUL vbc1(0xffffffffffffffffffffffffffffffffffffffff), vbbd(0x1)
    0xbd7: vbd7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbd6(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd8: vbd8 = AND vbd7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbbf
    0xbdb: vbdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf0: vbf0 = AND vbdb(0xffffffffffffffffffffffffffffffffffffffff), v1e9
    0xbf1: vbf1 = MUL vbf0, vbbd(0x1)
    0xbf2: vbf2 = OR vbf1, vbd8
    0xbf4: SSTORE vbb6(0x8), vbf2
    0xbf7: vbf7(0x7) = CONST 
    0xbf9: vbf9(0x0) = CONST 
    0xbfb: vbfb(0x100) = CONST 
    0xbfe: vbfe(0x1) = EXP vbfb(0x100), vbf9(0x0)
    0xc00: vc00 = SLOAD vbf7(0x7)
    0xc02: vc02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc17: vc17(0xffffffffffffffffffffffffffffffffffffffff) = MUL vc02(0xffffffffffffffffffffffffffffffffffffffff), vbfe(0x1)
    0xc18: vc18(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc17(0xffffffffffffffffffffffffffffffffffffffff)
    0xc19: vc19 = AND vc18(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc00
    0xc1c: vc1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc31: vc31 = AND vc1c(0xffffffffffffffffffffffffffffffffffffffff), v209
    0xc32: vc32 = MUL vc31, vbfe(0x1)
    0xc33: vc33 = OR vc32, vc19
    0xc35: SSTORE vbf7(0x7), vc33
    0xc39: JUMP v1c6(0x219)

    Begin block 0x219
    prev=[0xb38], succ=[]
    =================================
    0x21a: STOP 

}

function checkInvestments(address)() public {
    Begin block 0x21b
    prev=[], succ=[0x223, 0x227]
    =================================
    0x21c: v21c = CALLVALUE 
    0x21e: v21e = ISZERO v21c
    0x21f: v21f(0x227) = CONST 
    0x222: JUMPI v21f(0x227), v21e

    Begin block 0x223
    prev=[0x21b], succ=[]
    =================================
    0x223: v223(0x0) = CONST 
    0x226: REVERT v223(0x0), v223(0x0)

    Begin block 0x227
    prev=[0x21b], succ=[0xc3a]
    =================================
    0x229: v229(0x25c) = CONST 
    0x22c: v22c(0x4) = CONST 
    0x22f: v22f = CALLDATASIZE 
    0x230: v230 = SUB v22f, v22c(0x4)
    0x232: v232 = ADD v22c(0x4), v230
    0x236: v236 = CALLDATALOAD v22c(0x4)
    0x237: v237(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24c: v24c = AND v237(0xffffffffffffffffffffffffffffffffffffffff), v236
    0x24e: v24e(0x20) = CONST 
    0x250: v250(0x24) = ADD v24e(0x20), v22c(0x4)
    0x258: v258(0xc3a) = CONST 
    0x25b: JUMP v258(0xc3a)

    Begin block 0xc3a
    prev=[0x227], succ=[0x25c]
    =================================
    0xc3b: vc3b(0x0) = CONST 
    0xc3e: vc3e(0x0) = CONST 
    0xc41: vc41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc56: vc56 = AND vc41(0xffffffffffffffffffffffffffffffffffffffff), v24c
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6c: vc6c = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc6e: MSTORE vc3e(0x0), vc6c
    0xc6f: vc6f(0x20) = CONST 
    0xc71: vc71(0x20) = ADD vc6f(0x20), vc3e(0x0)
    0xc74: MSTORE vc71(0x20), vc3b(0x0)
    0xc75: vc75(0x20) = CONST 
    0xc77: vc77(0x40) = ADD vc75(0x20), vc71(0x20)
    0xc78: vc78(0x0) = CONST 
    0xc7a: vc7a = SHA3 vc78(0x0), vc77(0x40)
    0xc7b: vc7b = SLOAD vc7a
    0xc81: JUMP v229(0x25c)

    Begin block 0x25c
    prev=[0xc3a], succ=[]
    =================================
    0x25d: v25d(0x40) = CONST 
    0x25f: v25f = MLOAD v25d(0x40)
    0x263: MSTORE v25f, vc7b
    0x264: v264(0x20) = CONST 
    0x266: v266 = ADD v264(0x20), v25f
    0x26a: v26a(0x40) = CONST 
    0x26c: v26c = MLOAD v26a(0x40)
    0x26f: v26f = SUB v266, v26c
    0x271: RETURN v26c, v26f

}

function owner()() public {
    Begin block 0x272
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x273: v273 = CALLVALUE 
    0x275: v275 = ISZERO v273
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x272], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x272], succ=[0xc82]
    =================================
    0x280: v280(0x287) = CONST 
    0x283: v283(0xc82) = CONST 
    0x286: JUMP v283(0xc82)

    Begin block 0xc82
    prev=[0x27e], succ=[0x287]
    =================================
    0xc83: vc83(0x8) = CONST 
    0xc85: vc85(0x0) = CONST 
    0xc88: vc88 = SLOAD vc83(0x8)
    0xc8a: vc8a(0x100) = CONST 
    0xc8d: vc8d(0x1) = EXP vc8a(0x100), vc85(0x0)
    0xc8f: vc8f = DIV vc88, vc8d(0x1)
    0xc90: vc90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca5: vca5 = AND vc90(0xffffffffffffffffffffffffffffffffffffffff), vc8f
    0xca7: JUMP v280(0x287)

    Begin block 0x287
    prev=[0xc82], succ=[]
    =================================
    0x288: v288(0x40) = CONST 
    0x28a: v28a = MLOAD v288(0x40)
    0x28d: v28d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a2: v2a2 = AND v28d(0xffffffffffffffffffffffffffffffffffffffff), vca5
    0x2a3: v2a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b8: v2b8 = AND v2a3(0xffffffffffffffffffffffffffffffffffffffff), v2a2
    0x2ba: MSTORE v28a, v2b8
    0x2bb: v2bb(0x20) = CONST 
    0x2bd: v2bd = ADD v2bb(0x20), v28a
    0x2c1: v2c1(0x40) = CONST 
    0x2c3: v2c3 = MLOAD v2c1(0x40)
    0x2c6: v2c6 = SUB v2bd, v2c3
    0x2c8: RETURN v2c3, v2c6

}

function ownerWallet()() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cc: v2cc = ISZERO v2ca
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2c9], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2c9], succ=[0xca8]
    =================================
    0x2d7: v2d7(0x2de) = CONST 
    0x2da: v2da(0xca8) = CONST 
    0x2dd: JUMP v2da(0xca8)

    Begin block 0xca8
    prev=[0x2d5], succ=[0x2de]
    =================================
    0xca9: vca9(0x7) = CONST 
    0xcab: vcab(0x0) = CONST 
    0xcae: vcae = SLOAD vca9(0x7)
    0xcb0: vcb0(0x100) = CONST 
    0xcb3: vcb3(0x1) = EXP vcb0(0x100), vcab(0x0)
    0xcb5: vcb5 = DIV vcae, vcb3(0x1)
    0xcb6: vcb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccb: vccb = AND vcb6(0xffffffffffffffffffffffffffffffffffffffff), vcb5
    0xccd: JUMP v2d7(0x2de)

    Begin block 0x2de
    prev=[0xca8], succ=[]
    =================================
    0x2df: v2df(0x40) = CONST 
    0x2e1: v2e1 = MLOAD v2df(0x40)
    0x2e4: v2e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f9: v2f9 = AND v2e4(0xffffffffffffffffffffffffffffffffffffffff), vccb
    0x2fa: v2fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30f: v30f = AND v2fa(0xffffffffffffffffffffffffffffffffffffffff), v2f9
    0x311: MSTORE v2e1, v30f
    0x312: v312(0x20) = CONST 
    0x314: v314 = ADD v312(0x20), v2e1
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31d: v31d = SUB v314, v31a
    0x31f: RETURN v31a, v31d

}

function bounty()() public {
    Begin block 0x320
    prev=[], succ=[0x328, 0x32c]
    =================================
    0x321: v321 = CALLVALUE 
    0x323: v323 = ISZERO v321
    0x324: v324(0x32c) = CONST 
    0x327: JUMPI v324(0x32c), v323

    Begin block 0x328
    prev=[0x320], succ=[]
    =================================
    0x328: v328(0x0) = CONST 
    0x32b: REVERT v328(0x0), v328(0x0)

    Begin block 0x32c
    prev=[0x320], succ=[0x335]
    =================================
    0x32e: v32e(0x335) = CONST 
    0x331: v331(0xcce) = CONST 
    0x334: CALLPRIVATE v331(0xcce), v32e(0x335)

    Begin block 0x335
    prev=[0x32c], succ=[]
    =================================
    0x336: STOP 

}

function checkWithdrawals(address)() public {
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
    prev=[0x337], succ=[0xe01]
    =================================
    0x345: v345(0x378) = CONST 
    0x348: v348(0x4) = CONST 
    0x34b: v34b = CALLDATASIZE 
    0x34c: v34c = SUB v34b, v348(0x4)
    0x34e: v34e = ADD v348(0x4), v34c
    0x352: v352 = CALLDATALOAD v348(0x4)
    0x353: v353(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x368: v368 = AND v353(0xffffffffffffffffffffffffffffffffffffffff), v352
    0x36a: v36a(0x20) = CONST 
    0x36c: v36c(0x24) = ADD v36a(0x20), v348(0x4)
    0x374: v374(0xe01) = CONST 
    0x377: JUMP v374(0xe01)

    Begin block 0xe01
    prev=[0x343], succ=[0x378]
    =================================
    0xe02: ve02(0x0) = CONST 
    0xe04: ve04(0x2) = CONST 
    0xe06: ve06(0x0) = CONST 
    0xe09: ve09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1e: ve1e = AND ve09(0xffffffffffffffffffffffffffffffffffffffff), v368
    0xe1f: ve1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe34: ve34 = AND ve1f(0xffffffffffffffffffffffffffffffffffffffff), ve1e
    0xe36: MSTORE ve06(0x0), ve34
    0xe37: ve37(0x20) = CONST 
    0xe39: ve39(0x20) = ADD ve37(0x20), ve06(0x0)
    0xe3c: MSTORE ve39(0x20), ve04(0x2)
    0xe3d: ve3d(0x20) = CONST 
    0xe3f: ve3f(0x40) = ADD ve3d(0x20), ve39(0x20)
    0xe40: ve40(0x0) = CONST 
    0xe42: ve42 = SHA3 ve40(0x0), ve3f(0x40)
    0xe43: ve43 = SLOAD ve42
    0xe49: JUMP v345(0x378)

    Begin block 0x378
    prev=[0xe01], succ=[]
    =================================
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37f: MSTORE v37b, ve43
    0x380: v380(0x20) = CONST 
    0x382: v382 = ADD v380(0x20), v37b
    0x386: v386(0x40) = CONST 
    0x388: v388 = MLOAD v386(0x40)
    0x38b: v38b = SUB v382, v388
    0x38d: RETURN v388, v38b

}

function checkBalance()() public {
    Begin block 0x38e
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x38f: v38f = CALLVALUE 
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38e], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38e], succ=[0x3a3]
    =================================
    0x39c: v39c(0x3a3) = CONST 
    0x39f: v39f(0xe4a) = CONST 
    0x3a2: v3a2_0 = CALLPRIVATE v39f(0xe4a), v39c(0x3a3)

    Begin block 0x3a3
    prev=[0x39a], succ=[]
    =================================
    0x3a4: v3a4(0x40) = CONST 
    0x3a6: v3a6 = MLOAD v3a4(0x40)
    0x3aa: MSTORE v3a6, v3a2_0
    0x3ab: v3ab(0x20) = CONST 
    0x3ad: v3ad = ADD v3ab(0x20), v3a6
    0x3b1: v3b1(0x40) = CONST 
    0x3b3: v3b3 = MLOAD v3b1(0x40)
    0x3b6: v3b6 = SUB v3ad, v3b3
    0x3b8: RETURN v3b3, v3b6

}

function step()() public {
    Begin block 0x3b9
    prev=[], succ=[0x3c1, 0x3c5]
    =================================
    0x3ba: v3ba = CALLVALUE 
    0x3bc: v3bc = ISZERO v3ba
    0x3bd: v3bd(0x3c5) = CONST 
    0x3c0: JUMPI v3bd(0x3c5), v3bc

    Begin block 0x3c1
    prev=[0x3b9], succ=[]
    =================================
    0x3c1: v3c1(0x0) = CONST 
    0x3c4: REVERT v3c1(0x0), v3c1(0x0)

    Begin block 0x3c5
    prev=[0x3b9], succ=[0xe5a]
    =================================
    0x3c7: v3c7(0x3ce) = CONST 
    0x3ca: v3ca(0xe5a) = CONST 
    0x3cd: JUMP v3ca(0xe5a)

    Begin block 0xe5a
    prev=[0x3c5], succ=[0x3ce]
    =================================
    0xe5b: ve5b(0x4) = CONST 
    0xe5d: ve5d = SLOAD ve5b(0x4)
    0xe5f: JUMP v3c7(0x3ce)

    Begin block 0x3ce
    prev=[0xe5a], succ=[]
    =================================
    0x3cf: v3cf(0x40) = CONST 
    0x3d1: v3d1 = MLOAD v3cf(0x40)
    0x3d5: MSTORE v3d1, ve5d
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8 = ADD v3d6(0x20), v3d1
    0x3dc: v3dc(0x40) = CONST 
    0x3de: v3de = MLOAD v3dc(0x40)
    0x3e1: v3e1 = SUB v3d8, v3de
    0x3e3: RETURN v3de, v3e1

}

function buy(address)() public {
    Begin block 0x3e4
    prev=[], succ=[0x418]
    =================================
    0x3e5: v3e5(0x418) = CONST 
    0x3e8: v3e8(0x4) = CONST 
    0x3eb: v3eb = CALLDATASIZE 
    0x3ec: v3ec = SUB v3eb, v3e8(0x4)
    0x3ee: v3ee = ADD v3e8(0x4), v3ec
    0x3f2: v3f2 = CALLDATALOAD v3e8(0x4)
    0x3f3: v3f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x408: v408 = AND v3f3(0xffffffffffffffffffffffffffffffffffffffff), v3f2
    0x40a: v40a(0x20) = CONST 
    0x40c: v40c(0x24) = ADD v40a(0x20), v3e8(0x4)
    0x414: v414(0x471) = CONST 
    0x417: CALLPRIVATE v414(0x471), v408, v3e5(0x418)

    Begin block 0x418
    prev=[0x3e4], succ=[]
    =================================
    0x419: STOP 

}

function getBalance(address)() public {
    Begin block 0x41a
    prev=[], succ=[0x422, 0x426]
    =================================
    0x41b: v41b = CALLVALUE 
    0x41d: v41d = ISZERO v41b
    0x41e: v41e(0x426) = CONST 
    0x421: JUMPI v41e(0x426), v41d

    Begin block 0x422
    prev=[0x41a], succ=[]
    =================================
    0x422: v422(0x0) = CONST 
    0x425: REVERT v422(0x0), v422(0x0)

    Begin block 0x426
    prev=[0x41a], succ=[0x45b]
    =================================
    0x428: v428(0x45b) = CONST 
    0x42b: v42b(0x4) = CONST 
    0x42e: v42e = CALLDATASIZE 
    0x42f: v42f = SUB v42e, v42b(0x4)
    0x431: v431 = ADD v42b(0x4), v42f
    0x435: v435 = CALLDATALOAD v42b(0x4)
    0x436: v436(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x44b: v44b = AND v436(0xffffffffffffffffffffffffffffffffffffffff), v435
    0x44d: v44d(0x20) = CONST 
    0x44f: v44f(0x24) = ADD v44d(0x20), v42b(0x4)
    0x457: v457(0xe60) = CONST 
    0x45a: v45a_0 = CALLPRIVATE v457(0xe60), v44b, v428(0x45b)

    Begin block 0x45b
    prev=[0x426], succ=[]
    =================================
    0x45c: v45c(0x40) = CONST 
    0x45e: v45e = MLOAD v45c(0x40)
    0x462: MSTORE v45e, v45a_0
    0x463: v463(0x20) = CONST 
    0x465: v465 = ADD v463(0x20), v45e
    0x469: v469(0x40) = CONST 
    0x46b: v46b = MLOAD v469(0x40)
    0x46e: v46e = SUB v465, v46b
    0x470: RETURN v46b, v46e

}

function 0x471(v471arg0, v471arg1) private {
    Begin block 0x471
    prev=[], succ=[0x480, 0x484]
    =================================
    0x472: v472(0x0) = CONST 
    0x474: v474(0x5) = CONST 
    0x476: v476 = SLOAD v474(0x5)
    0x477: v477 = CALLVALUE 
    0x478: v478 = LT v477, v476
    0x479: v479 = ISZERO v478
    0x47a: v47a = ISZERO v479
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x471], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x471], succ=[0x4bf, 0x4f0]
    =================================
    0x485: v485 = CALLER 
    0x488: v488(0x0) = CONST 
    0x48a: v48a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49f: v49f(0x0) = AND v48a(0xffffffffffffffffffffffffffffffffffffffff), v488(0x0)
    0x4a1: v4a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b6: v4b6 = AND v4a1(0xffffffffffffffffffffffffffffffffffffffff), v471arg0
    0x4b7: v4b7 = EQ v4b6, v49f(0x0)
    0x4b8: v4b8 = ISZERO v4b7
    0x4ba: v4ba = ISZERO v4b8
    0x4bb: v4bb(0x4f0) = CONST 
    0x4be: JUMPI v4bb(0x4f0), v4ba

    Begin block 0x4bf
    prev=[0x484], succ=[0x4f0]
    =================================
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d6: v4d6 = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v485
    0x4d8: v4d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ed: v4ed = AND v4d8(0xffffffffffffffffffffffffffffffffffffffff), v471arg0
    0x4ee: v4ee = EQ v4ed, v4d6
    0x4ef: v4ef = ISZERO v4ee
    0x2100: v2100(0x4f0) = CONST 
    0x2120: JUMP v2100(0x4f0)

    Begin block 0x4f0
    prev=[0x484, 0x4bf], succ=[0x4f7, 0x53c]
    =================================
    0x4f0_0x0: v4f0_0 = PHI v4b8, v4ef
    0x4f2: v4f2 = ISZERO v4f0_0
    0x4f3: v4f3(0x53c) = CONST 
    0x4f6: JUMPI v4f3(0x53c), v4f2

    Begin block 0x4f7
    prev=[0x4f0], succ=[0x53c]
    =================================
    0x4f8: v4f8(0x6) = CONST 
    0x4fa: v4fa = SLOAD v4f8(0x6)
    0x4fb: v4fb(0x0) = CONST 
    0x4ff: v4ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x514: v514 = AND v4ff(0xffffffffffffffffffffffffffffffffffffffff), v471arg0
    0x515: v515(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x52a: v52a = AND v515(0xffffffffffffffffffffffffffffffffffffffff), v514
    0x52c: MSTORE v4fb(0x0), v52a
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f(0x20) = ADD v52d(0x20), v4fb(0x0)
    0x532: MSTORE v52f(0x20), v4fb(0x0)
    0x533: v533(0x20) = CONST 
    0x535: v535(0x40) = ADD v533(0x20), v52f(0x20)
    0x536: v536(0x0) = CONST 
    0x538: v538 = SHA3 v536(0x0), v535(0x40)
    0x539: v539 = SLOAD v538
    0x53a: v53a = LT v539, v4fa
    0x53b: v53b = ISZERO v53a
    0x2b00: v2b00(0x53c) = CONST 
    0x2b20: JUMP v2b00(0x53c)

    Begin block 0x53c
    prev=[0x4f0, 0x4f7], succ=[0x542, 0x5fd]
    =================================
    0x53c_0x0: v53c_0 = PHI v4b8, v4ef, v53b
    0x53d: v53d = ISZERO v53c_0
    0x53e: v53e(0x5fd) = CONST 
    0x541: JUMPI v53e(0x5fd), v53d

    Begin block 0x542
    prev=[0x53c], succ=[0x55d]
    =================================
    0x542: v542(0x5b9) = CONST 
    0x545: v545(0x56b) = CONST 
    0x548: v548(0x64) = CONST 
    0x54a: v54a(0x55d) = CONST 
    0x54d: v54d(0x5) = CONST 
    0x54f: v54f = CALLVALUE 
    0x550: v550(0xfc0) = CONST 
    0x556: v556(0xffffffff) = CONST 
    0x55b: v55b(0xfc0) = AND v556(0xffffffff), v550(0xfc0)
    0x55c: v55c_0 = CALLPRIVATE v55b(0xfc0), v54d(0x5), v54f, v54a(0x55d)

    Begin block 0x55d
    prev=[0x542], succ=[0x56b]
    =================================
    0x55e: v55e(0xffb) = CONST 
    0x564: v564(0xffffffff) = CONST 
    0x569: v569(0xffb) = AND v564(0xffffffff), v55e(0xffb)
    0x56a: v56a_0 = CALLPRIVATE v569(0xffb), v548(0x64), v55c_0, v545(0x56b)

    Begin block 0x56b
    prev=[0x55d], succ=[0x5b9]
    =================================
    0x56c: v56c(0x3) = CONST 
    0x56e: v56e(0x0) = CONST 
    0x571: v571(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x586: v586 = AND v571(0xffffffffffffffffffffffffffffffffffffffff), v471arg0
    0x587: v587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59c: v59c = AND v587(0xffffffffffffffffffffffffffffffffffffffff), v586
    0x59e: MSTORE v56e(0x0), v59c
    0x59f: v59f(0x20) = CONST 
    0x5a1: v5a1(0x20) = ADD v59f(0x20), v56e(0x0)
    0x5a4: MSTORE v5a1(0x20), v56c(0x3)
    0x5a5: v5a5(0x20) = CONST 
    0x5a7: v5a7(0x40) = ADD v5a5(0x20), v5a1(0x20)
    0x5a8: v5a8(0x0) = CONST 
    0x5aa: v5aa = SHA3 v5a8(0x0), v5a7(0x40)
    0x5ab: v5ab = SLOAD v5aa
    0x5ac: v5ac(0x1016) = CONST 
    0x5b2: v5b2(0xffffffff) = CONST 
    0x5b7: v5b7(0x1016) = AND v5b2(0xffffffff), v5ac(0x1016)
    0x5b8: v5b8_0 = CALLPRIVATE v5b7(0x1016), v56a_0, v5ab, v542(0x5b9)

    Begin block 0x5b9
    prev=[0x56b], succ=[0x5fd]
    =================================
    0x5ba: v5ba(0x3) = CONST 
    0x5bc: v5bc(0x0) = CONST 
    0x5bf: v5bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d4: v5d4 = AND v5bf(0xffffffffffffffffffffffffffffffffffffffff), v471arg0
    0x5d5: v5d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ea: v5ea = AND v5d5(0xffffffffffffffffffffffffffffffffffffffff), v5d4
    0x5ec: MSTORE v5bc(0x0), v5ea
    0x5ed: v5ed(0x20) = CONST 
    0x5ef: v5ef(0x20) = ADD v5ed(0x20), v5bc(0x0)
    0x5f2: MSTORE v5ef(0x20), v5ba(0x3)
    0x5f3: v5f3(0x20) = CONST 
    0x5f5: v5f5(0x40) = ADD v5f3(0x20), v5ef(0x20)
    0x5f6: v5f6(0x0) = CONST 
    0x5f8: v5f8 = SHA3 v5f6(0x0), v5f5(0x40)
    0x5fb: SSTORE v5f8, v5b8_0
    0x3500: v3500(0x5fd) = CONST 
    0x3520: JUMP v3500(0x5fd)

    Begin block 0x5fd
    prev=[0x53c, 0x5b9], succ=[0x645, 0x698]
    =================================
    0x5fe: v5fe(0x0) = CONST 
    0x601: v601(0x0) = CONST 
    0x603: v603 = CALLER 
    0x604: v604(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x619: v619 = AND v604(0xffffffffffffffffffffffffffffffffffffffff), v603
    0x61a: v61a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62f: v62f = AND v61a(0xffffffffffffffffffffffffffffffffffffffff), v619
    0x631: MSTORE v601(0x0), v62f
    0x632: v632(0x20) = CONST 
    0x634: v634(0x20) = ADD v632(0x20), v601(0x0)
    0x637: MSTORE v634(0x20), v5fe(0x0)
    0x638: v638(0x20) = CONST 
    0x63a: v63a(0x40) = ADD v638(0x20), v634(0x20)
    0x63b: v63b(0x0) = CONST 
    0x63d: v63d = SHA3 v63b(0x0), v63a(0x40)
    0x63e: v63e = SLOAD v63d
    0x63f: v63f = GT v63e, v5fe(0x0)
    0x640: v640 = ISZERO v63f
    0x641: v641(0x698) = CONST 
    0x644: JUMPI v641(0x698), v640

    Begin block 0x645
    prev=[0x5fd], succ=[0x64c]
    =================================
    0x645: v645(0x64c) = CONST 
    0x648: v648(0x8b6) = CONST 
    0x64b: v64b_0 = CALLPRIVATE v648(0x8b6), v645(0x64c)

    Begin block 0x64c
    prev=[0x645], succ=[0x652, 0x697]
    =================================
    0x64d: v64d = ISZERO v64b_0
    0x64e: v64e(0x697) = CONST 
    0x651: JUMPI v64e(0x697), v64d

    Begin block 0x652
    prev=[0x64c], succ=[0x697]
    =================================
    0x652: v652(0x0) = CONST 
    0x654: v654(0x2) = CONST 
    0x656: v656(0x0) = CONST 
    0x658: v658 = CALLER 
    0x659: v659(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x66e: v66e = AND v659(0xffffffffffffffffffffffffffffffffffffffff), v658
    0x66f: v66f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x684: v684 = AND v66f(0xffffffffffffffffffffffffffffffffffffffff), v66e
    0x686: MSTORE v656(0x0), v684
    0x687: v687(0x20) = CONST 
    0x689: v689(0x20) = ADD v687(0x20), v656(0x0)
    0x68c: MSTORE v689(0x20), v654(0x2)
    0x68d: v68d(0x20) = CONST 
    0x68f: v68f(0x40) = ADD v68d(0x20), v689(0x20)
    0x690: v690(0x0) = CONST 
    0x692: v692 = SHA3 v690(0x0), v68f(0x40)
    0x695: SSTORE v692, v652(0x0)
    0x3f00: v3f00(0x697) = CONST 
    0x3f20: JUMP v3f00(0x697)

    Begin block 0x697
    prev=[0x64c, 0x652], succ=[0x698]
    =================================
    0x4900: v4900(0x698) = CONST 
    0x4920: JUMP v4900(0x698)

    Begin block 0x698
    prev=[0x5fd, 0x697], succ=[0x6e9]
    =================================
    0x699: v699(0x6e9) = CONST 
    0x69c: v69c = CALLVALUE 
    0x69d: v69d(0x0) = CONST 
    0x6a0: v6a0 = CALLER 
    0x6a1: v6a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b6: v6b6 = AND v6a1(0xffffffffffffffffffffffffffffffffffffffff), v6a0
    0x6b7: v6b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cc: v6cc = AND v6b7(0xffffffffffffffffffffffffffffffffffffffff), v6b6
    0x6ce: MSTORE v69d(0x0), v6cc
    0x6cf: v6cf(0x20) = CONST 
    0x6d1: v6d1(0x20) = ADD v6cf(0x20), v69d(0x0)
    0x6d4: MSTORE v6d1(0x20), v69d(0x0)
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: v6d7(0x40) = ADD v6d5(0x20), v6d1(0x20)
    0x6d8: v6d8(0x0) = CONST 
    0x6da: v6da = SHA3 v6d8(0x0), v6d7(0x40)
    0x6db: v6db = SLOAD v6da
    0x6dc: v6dc(0x1016) = CONST 
    0x6e2: v6e2(0xffffffff) = CONST 
    0x6e7: v6e7(0x1016) = AND v6e2(0xffffffff), v6dc(0x1016)
    0x6e8: v6e8_0 = CALLPRIVATE v6e7(0x1016), v69c, v6db, v699(0x6e9)

    Begin block 0x6e9
    prev=[0x698], succ=[0x7c4]
    =================================
    0x6ea: v6ea(0x0) = CONST 
    0x6ed: v6ed = CALLER 
    0x6ee: v6ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x703: v703 = AND v6ee(0xffffffffffffffffffffffffffffffffffffffff), v6ed
    0x704: v704(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x719: v719 = AND v704(0xffffffffffffffffffffffffffffffffffffffff), v703
    0x71b: MSTORE v6ea(0x0), v719
    0x71c: v71c(0x20) = CONST 
    0x71e: v71e(0x20) = ADD v71c(0x20), v6ea(0x0)
    0x721: MSTORE v71e(0x20), v6ea(0x0)
    0x722: v722(0x20) = CONST 
    0x724: v724(0x40) = ADD v722(0x20), v71e(0x20)
    0x725: v725(0x0) = CONST 
    0x727: v727 = SHA3 v725(0x0), v724(0x40)
    0x72a: SSTORE v727, v6e8_0
    0x72c: v72c = TIMESTAMP 
    0x72d: v72d(0x1) = CONST 
    0x72f: v72f(0x0) = CONST 
    0x731: v731 = CALLER 
    0x732: v732(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x747: v747 = AND v732(0xffffffffffffffffffffffffffffffffffffffff), v731
    0x748: v748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75d: v75d = AND v748(0xffffffffffffffffffffffffffffffffffffffff), v747
    0x75f: MSTORE v72f(0x0), v75d
    0x760: v760(0x20) = CONST 
    0x762: v762(0x20) = ADD v760(0x20), v72f(0x0)
    0x765: MSTORE v762(0x20), v72d(0x1)
    0x766: v766(0x20) = CONST 
    0x768: v768(0x40) = ADD v766(0x20), v762(0x20)
    0x769: v769(0x0) = CONST 
    0x76b: v76b = SHA3 v769(0x0), v768(0x40)
    0x76e: SSTORE v76b, v72c
    0x770: v770(0x7) = CONST 
    0x772: v772(0x0) = CONST 
    0x775: v775 = SLOAD v770(0x7)
    0x777: v777(0x100) = CONST 
    0x77a: v77a(0x1) = EXP v777(0x100), v772(0x0)
    0x77c: v77c = DIV v775, v77a(0x1)
    0x77d: v77d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x792: v792 = AND v77d(0xffffffffffffffffffffffffffffffffffffffff), v77c
    0x793: v793(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a8: v7a8 = AND v793(0xffffffffffffffffffffffffffffffffffffffff), v792
    0x7a9: v7a9(0x8fc) = CONST 
    0x7ac: v7ac(0x7d2) = CONST 
    0x7af: v7af(0x64) = CONST 
    0x7b1: v7b1(0x7c4) = CONST 
    0x7b4: v7b4(0x5) = CONST 
    0x7b6: v7b6 = CALLVALUE 
    0x7b7: v7b7(0xfc0) = CONST 
    0x7bd: v7bd(0xffffffff) = CONST 
    0x7c2: v7c2(0xfc0) = AND v7bd(0xffffffff), v7b7(0xfc0)
    0x7c3: v7c3_0 = CALLPRIVATE v7c2(0xfc0), v7b4(0x5), v7b6, v7b1(0x7c4)

    Begin block 0x7c4
    prev=[0x6e9], succ=[0x7d2]
    =================================
    0x7c5: v7c5(0xffb) = CONST 
    0x7cb: v7cb(0xffffffff) = CONST 
    0x7d0: v7d0(0xffb) = AND v7cb(0xffffffff), v7c5(0xffb)
    0x7d1: v7d1_0 = CALLPRIVATE v7d0(0xffb), v7af(0x64), v7c3_0, v7ac(0x7d2)

    Begin block 0x7d2
    prev=[0x7c4], succ=[0x7f4, 0x7fd]
    =================================
    0x7d5: v7d5 = ISZERO v7d1_0
    0x7d6: v7d6 = MUL v7d5, v7a9(0x8fc)
    0x7d8: v7d8(0x40) = CONST 
    0x7da: v7da = MLOAD v7d8(0x40)
    0x7db: v7db(0x0) = CONST 
    0x7dd: v7dd(0x40) = CONST 
    0x7df: v7df = MLOAD v7dd(0x40)
    0x7e2: v7e2 = SUB v7da, v7df
    0x7e7: v7e7 = CALL v7d6, v7a8, v7d1_0, v7df, v7e2, v7df, v7db(0x0)
    0x7ed: v7ed = ISZERO v7e7
    0x7ef: v7ef = ISZERO v7ed
    0x7f0: v7f0(0x7fd) = CONST 
    0x7f3: JUMPI v7f0(0x7fd), v7ef

    Begin block 0x7f4
    prev=[0x7d2], succ=[]
    =================================
    0x7f4: v7f4 = RETURNDATASIZE 
    0x7f5: v7f5(0x0) = CONST 
    0x7f8: RETURNDATACOPY v7f5(0x0), v7f5(0x0), v7f4
    0x7f9: v7f9 = RETURNDATASIZE 
    0x7fa: v7fa(0x0) = CONST 
    0x7fc: REVERT v7fa(0x0), v7f9

    Begin block 0x7fd
    prev=[0x7d2], succ=[]
    =================================
    0x7ff: v7ff(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x820: v820 = CALLER 
    0x821: v821 = CALLVALUE 
    0x822: v822(0x40) = CONST 
    0x824: v824 = MLOAD v822(0x40)
    0x827: v827(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x83c: v83c = AND v827(0xffffffffffffffffffffffffffffffffffffffff), v820
    0x83d: v83d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x852: v852 = AND v83d(0xffffffffffffffffffffffffffffffffffffffff), v83c
    0x854: MSTORE v824, v852
    0x855: v855(0x20) = CONST 
    0x857: v857 = ADD v855(0x20), v824
    0x85a: MSTORE v857, v821
    0x85b: v85b(0x20) = CONST 
    0x85d: v85d = ADD v85b(0x20), v857
    0x862: v862(0x40) = CONST 
    0x864: v864 = MLOAD v862(0x40)
    0x867: v867 = SUB v85d, v864
    0x869: LOG1 v864, v867, v7ff(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x86c: RETURNPRIVATE v471arg1

}

function 0x86d(v86darg0, v86darg1) private {
    Begin block 0x86d
    prev=[], succ=[]
    =================================
    0x86e: v86e(0x0) = CONST 
    0x870: v870(0x3) = CONST 
    0x872: v872(0x0) = CONST 
    0x875: v875(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88a: v88a = AND v875(0xffffffffffffffffffffffffffffffffffffffff), v86darg0
    0x88b: v88b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a0: v8a0 = AND v88b(0xffffffffffffffffffffffffffffffffffffffff), v88a
    0x8a2: MSTORE v872(0x0), v8a0
    0x8a3: v8a3(0x20) = CONST 
    0x8a5: v8a5(0x20) = ADD v8a3(0x20), v872(0x0)
    0x8a8: MSTORE v8a5(0x20), v870(0x3)
    0x8a9: v8a9(0x20) = CONST 
    0x8ab: v8ab(0x40) = ADD v8a9(0x20), v8a5(0x20)
    0x8ac: v8ac(0x0) = CONST 
    0x8ae: v8ae = SHA3 v8ac(0x0), v8ab(0x40)
    0x8af: v8af = SLOAD v8ae
    0x8b5: RETURNPRIVATE v86darg1, v8af

}

function 0x8b6(v8b6arg0) private {
    Begin block 0x8b6
    prev=[], succ=[0x903, 0x907]
    =================================
    0x8b7: v8b7(0x0) = CONST 
    0x8ba: v8ba(0x0) = CONST 
    0x8bc: v8bc(0x1) = CONST 
    0x8be: v8be(0x0) = CONST 
    0x8c0: v8c0 = CALLER 
    0x8c1: v8c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d6: v8d6 = AND v8c1(0xffffffffffffffffffffffffffffffffffffffff), v8c0
    0x8d7: v8d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ec: v8ec = AND v8d7(0xffffffffffffffffffffffffffffffffffffffff), v8d6
    0x8ee: MSTORE v8be(0x0), v8ec
    0x8ef: v8ef(0x20) = CONST 
    0x8f1: v8f1(0x20) = ADD v8ef(0x20), v8be(0x0)
    0x8f4: MSTORE v8f1(0x20), v8bc(0x1)
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: v8f7(0x40) = ADD v8f5(0x20), v8f1(0x20)
    0x8f8: v8f8(0x0) = CONST 
    0x8fa: v8fa = SHA3 v8f8(0x0), v8f7(0x40)
    0x8fb: v8fb = SLOAD v8fa
    0x8fc: v8fc = GT v8fb, v8ba(0x0)
    0x8fd: v8fd = ISZERO v8fc
    0x8fe: v8fe = ISZERO v8fd
    0x8ff: v8ff(0x907) = CONST 
    0x902: JUMPI v8ff(0x907), v8fe

    Begin block 0x903
    prev=[0x8b6], succ=[]
    =================================
    0x903: v903(0x0) = CONST 
    0x906: REVERT v903(0x0), v903(0x0)

    Begin block 0x907
    prev=[0x8b6], succ=[0x910]
    =================================
    0x908: v908(0x910) = CONST 
    0x90b: v90b = CALLER 
    0x90c: v90c(0xe60) = CONST 
    0x90f: v90f_0 = CALLPRIVATE v90c(0xe60), v90b, v908(0x910)

    Begin block 0x910
    prev=[0x907], succ=[0x932, 0xa8b]
    =================================
    0x914: v914 = ADDRESS 
    0x915: v915(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92a: v92a = AND v915(0xffffffffffffffffffffffffffffffffffffffff), v914
    0x92b: v92b = BALANCE v92a
    0x92c: v92c = GT v92b, v90f_0
    0x92d: v92d = ISZERO v92c
    0x92e: v92e(0xa8b) = CONST 
    0x931: JUMPI v92e(0xa8b), v92d

    Begin block 0x932
    prev=[0x910], succ=[0x93b, 0xf660]
    =================================
    0x932: v932(0x0) = CONST 
    0x935: v935 = GT v90f_0, v932(0x0)
    0x936: v936 = ISZERO v935
    0x937: v937(0xf660) = CONST 
    0x93a: JUMPI v937(0xf660), v936

    Begin block 0x93b
    prev=[0x932], succ=[0x98c]
    =================================
    0x93b: v93b(0x98c) = CONST 
    0x93f: v93f(0x2) = CONST 
    0x941: v941(0x0) = CONST 
    0x943: v943 = CALLER 
    0x944: v944(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x959: v959 = AND v944(0xffffffffffffffffffffffffffffffffffffffff), v943
    0x95a: v95a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96f: v96f = AND v95a(0xffffffffffffffffffffffffffffffffffffffff), v959
    0x971: MSTORE v941(0x0), v96f
    0x972: v972(0x20) = CONST 
    0x974: v974(0x20) = ADD v972(0x20), v941(0x0)
    0x977: MSTORE v974(0x20), v93f(0x2)
    0x978: v978(0x20) = CONST 
    0x97a: v97a(0x40) = ADD v978(0x20), v974(0x20)
    0x97b: v97b(0x0) = CONST 
    0x97d: v97d = SHA3 v97b(0x0), v97a(0x40)
    0x97e: v97e = SLOAD v97d
    0x97f: v97f(0x1016) = CONST 
    0x985: v985(0xffffffff) = CONST 
    0x98a: v98a(0x1016) = AND v985(0xffffffff), v97f(0x1016)
    0x98b: v98b_0 = CALLPRIVATE v98a(0x1016), v90f_0, v97e, v93b(0x98c)

    Begin block 0x98c
    prev=[0x93b], succ=[0xa0c, 0xa15]
    =================================
    0x98d: v98d(0x2) = CONST 
    0x98f: v98f(0x0) = CONST 
    0x991: v991 = CALLER 
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a7: v9a7 = AND v992(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9a8: v9a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bd: v9bd = AND v9a8(0xffffffffffffffffffffffffffffffffffffffff), v9a7
    0x9bf: MSTORE v98f(0x0), v9bd
    0x9c0: v9c0(0x20) = CONST 
    0x9c2: v9c2(0x20) = ADD v9c0(0x20), v98f(0x0)
    0x9c5: MSTORE v9c2(0x20), v98d(0x2)
    0x9c6: v9c6(0x20) = CONST 
    0x9c8: v9c8(0x40) = ADD v9c6(0x20), v9c2(0x20)
    0x9c9: v9c9(0x0) = CONST 
    0x9cb: v9cb = SHA3 v9c9(0x0), v9c8(0x40)
    0x9ce: SSTORE v9cb, v98b_0
    0x9d0: v9d0 = CALLER 
    0x9d1: v9d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e6: v9e6 = AND v9d1(0xffffffffffffffffffffffffffffffffffffffff), v9d0
    0x9e7: v9e7(0x8fc) = CONST 
    0x9ed: v9ed = ISZERO v90f_0
    0x9ee: v9ee = MUL v9ed, v9e7(0x8fc)
    0x9f0: v9f0(0x40) = CONST 
    0x9f2: v9f2 = MLOAD v9f0(0x40)
    0x9f3: v9f3(0x0) = CONST 
    0x9f5: v9f5(0x40) = CONST 
    0x9f7: v9f7 = MLOAD v9f5(0x40)
    0x9fa: v9fa = SUB v9f2, v9f7
    0x9ff: v9ff = CALL v9ee, v9e6, v90f_0, v9f7, v9fa, v9f7, v9f3(0x0)
    0xa05: va05 = ISZERO v9ff
    0xa07: va07 = ISZERO va05
    0xa08: va08(0xa15) = CONST 
    0xa0b: JUMPI va08(0xa15), va07

    Begin block 0xa0c
    prev=[0x98c], succ=[]
    =================================
    0xa0c: va0c = RETURNDATASIZE 
    0xa0d: va0d(0x0) = CONST 
    0xa10: RETURNDATACOPY va0d(0x0), va0d(0x0), va0c
    0xa11: va11 = RETURNDATASIZE 
    0xa12: va12(0x0) = CONST 
    0xa14: REVERT va12(0x0), va11

    Begin block 0xa15
    prev=[0x98c], succ=[0x15a36]
    =================================
    0xa17: va17(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0xa38: va38 = CALLER 
    0xa3a: va3a(0x40) = CONST 
    0xa3c: va3c = MLOAD va3a(0x40)
    0xa3f: va3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa54: va54 = AND va3f(0xffffffffffffffffffffffffffffffffffffffff), va38
    0xa55: va55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6a: va6a = AND va55(0xffffffffffffffffffffffffffffffffffffffff), va54
    0xa6c: MSTORE va3c, va6a
    0xa6d: va6d(0x20) = CONST 
    0xa6f: va6f = ADD va6d(0x20), va3c
    0xa72: MSTORE va6f, v90f_0
    0xa73: va73(0x20) = CONST 
    0xa75: va75 = ADD va73(0x20), va6f
    0xa7a: va7a(0x40) = CONST 
    0xa7c: va7c = MLOAD va7a(0x40)
    0xa7f: va7f = SUB va75, va7c
    0xa81: LOG1 va7c, va7f, va17(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x5300: v5300(0x15a36) = CONST 
    0x5320: JUMP v5300(0x15a36)

    Begin block 0x15a36
    prev=[0xa15], succ=[0x1be73]
    =================================
    0x15a37: v15a37(0x1) = CONST 
    0x15a3b: v15a3b(0x1be73) = CONST 
    0x15a3e: JUMP v15a3b(0x1be73)

    Begin block 0x1be73
    prev=[0x15a36], succ=[]
    =================================
    0x1be76: RETURNPRIVATE v8b6arg0, v15a37(0x1)

    Begin block 0xf660
    prev=[0x932], succ=[0x1be2e]
    =================================
    0xf661: vf661(0x1) = CONST 
    0xf665: vf665(0x1be2e) = CONST 
    0xf668: JUMP vf665(0x1be2e)

    Begin block 0x1be2e
    prev=[0xf660], succ=[]
    =================================
    0x1be31: RETURNPRIVATE v8b6arg0, vf661(0x1)

    Begin block 0xa8b
    prev=[0x910], succ=[0x15a5e]
    =================================
    0xa8c: va8c(0x0) = CONST 
    0x5d00: v5d00(0x15a5e) = CONST 
    0x5d20: JUMP v5d00(0x15a5e)

    Begin block 0x15a5e
    prev=[0xa8b], succ=[]
    =================================
    0x15a61: RETURNPRIVATE v8b6arg0, va8c(0x0)

}

function 0xcce(vccearg0) private {
    Begin block 0xcce
    prev=[], succ=[0xcd9]
    =================================
    0xccf: vccf(0x0) = CONST 
    0xcd1: vcd1(0xcd9) = CONST 
    0xcd4: vcd4 = CALLER 
    0xcd5: vcd5(0x86d) = CONST 
    0xcd8: vcd8_0 = CALLPRIVATE vcd5(0x86d), vcd4, vcd1(0xcd9)

    Begin block 0xcd9
    prev=[0xcce], succ=[0xce7, 0xf6ab]
    =================================
    0xcdc: vcdc(0x5) = CONST 
    0xcde: vcde = SLOAD vcdc(0x5)
    0xce0: vce0 = LT vcd8_0, vcde
    0xce1: vce1 = ISZERO vce0
    0xce2: vce2 = ISZERO vce1
    0xce3: vce3(0xf6ab) = CONST 
    0xce6: JUMPI vce3(0xf6ab), vce2

    Begin block 0xce7
    prev=[0xcd9], succ=[0xd06, 0xf6cd]
    =================================
    0xce8: vce8 = ADDRESS 
    0xce9: vce9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfe: vcfe = AND vce9(0xffffffffffffffffffffffffffffffffffffffff), vce8
    0xcff: vcff = BALANCE vcfe
    0xd00: vd00 = GT vcff, vcd8_0
    0xd01: vd01 = ISZERO vd00
    0xd02: vd02(0xf6cd) = CONST 
    0xd05: JUMPI vd02(0xf6cd), vd01

    Begin block 0xd06
    prev=[0xce7], succ=[0xd87, 0xd90]
    =================================
    0xd06: vd06(0x0) = CONST 
    0xd08: vd08(0x3) = CONST 
    0xd0a: vd0a(0x0) = CONST 
    0xd0c: vd0c = CALLER 
    0xd0d: vd0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd22: vd22 = AND vd0d(0xffffffffffffffffffffffffffffffffffffffff), vd0c
    0xd23: vd23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd38: vd38 = AND vd23(0xffffffffffffffffffffffffffffffffffffffff), vd22
    0xd3a: MSTORE vd0a(0x0), vd38
    0xd3b: vd3b(0x20) = CONST 
    0xd3d: vd3d(0x20) = ADD vd3b(0x20), vd0a(0x0)
    0xd40: MSTORE vd3d(0x20), vd08(0x3)
    0xd41: vd41(0x20) = CONST 
    0xd43: vd43(0x40) = ADD vd41(0x20), vd3d(0x20)
    0xd44: vd44(0x0) = CONST 
    0xd46: vd46 = SHA3 vd44(0x0), vd43(0x40)
    0xd49: SSTORE vd46, vd06(0x0)
    0xd4b: vd4b = CALLER 
    0xd4c: vd4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd61: vd61 = AND vd4c(0xffffffffffffffffffffffffffffffffffffffff), vd4b
    0xd62: vd62(0x8fc) = CONST 
    0xd68: vd68 = ISZERO vcd8_0
    0xd69: vd69 = MUL vd68, vd62(0x8fc)
    0xd6b: vd6b(0x40) = CONST 
    0xd6d: vd6d = MLOAD vd6b(0x40)
    0xd6e: vd6e(0x0) = CONST 
    0xd70: vd70(0x40) = CONST 
    0xd72: vd72 = MLOAD vd70(0x40)
    0xd75: vd75 = SUB vd6d, vd72
    0xd7a: vd7a = CALL vd69, vd61, vcd8_0, vd72, vd75, vd72, vd6e(0x0)
    0xd80: vd80 = ISZERO vd7a
    0xd82: vd82 = ISZERO vd80
    0xd83: vd83(0xd90) = CONST 
    0xd86: JUMPI vd83(0xd90), vd82

    Begin block 0xd87
    prev=[0xd06], succ=[]
    =================================
    0xd87: vd87 = RETURNDATASIZE 
    0xd88: vd88(0x0) = CONST 
    0xd8b: RETURNDATACOPY vd88(0x0), vd88(0x0), vd87
    0xd8c: vd8c = RETURNDATASIZE 
    0xd8d: vd8d(0x0) = CONST 
    0xd8f: REVERT vd8d(0x0), vd8c

    Begin block 0xd90
    prev=[0xd06], succ=[0x15a81]
    =================================
    0xd92: vd92(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8) = CONST 
    0xdb3: vdb3 = CALLER 
    0xdb5: vdb5(0x40) = CONST 
    0xdb7: vdb7 = MLOAD vdb5(0x40)
    0xdba: vdba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdcf: vdcf = AND vdba(0xffffffffffffffffffffffffffffffffffffffff), vdb3
    0xdd0: vdd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde5: vde5 = AND vdd0(0xffffffffffffffffffffffffffffffffffffffff), vdcf
    0xde7: MSTORE vdb7, vde5
    0xde8: vde8(0x20) = CONST 
    0xdea: vdea = ADD vde8(0x20), vdb7
    0xded: MSTORE vdea, vcd8_0
    0xdee: vdee(0x20) = CONST 
    0xdf0: vdf0 = ADD vdee(0x20), vdea
    0xdf5: vdf5(0x40) = CONST 
    0xdf7: vdf7 = MLOAD vdf5(0x40)
    0xdfa: vdfa = SUB vdf0, vdf7
    0xdfc: LOG1 vdf7, vdfa, vd92(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8)
    0x6700: v6700(0x15a81) = CONST 
    0x6720: JUMP v6700(0x15a81)

    Begin block 0x15a81
    prev=[0xd90], succ=[0x1be0c]
    =================================
    0x1bd84: v1bd84(0x1be0c) = CONST 
    0x1bda4: JUMP v1bd84(0x1be0c)

    Begin block 0x1be0c
    prev=[0x15a81], succ=[]
    =================================
    0x1be0e: RETURNPRIVATE vccearg0

    Begin block 0xf6cd
    prev=[0xce7], succ=[0x1be51]
    =================================
    0x159d0: v159d0(0x1be51) = CONST 
    0x159f0: JUMP v159d0(0x1be51)

    Begin block 0x1be51
    prev=[0xf6cd], succ=[]
    =================================
    0x1be53: RETURNPRIVATE vccearg0

    Begin block 0xf6ab
    prev=[0xcd9], succ=[]
    =================================
    0xf6ad: RETURNPRIVATE vccearg0

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0xda]
    =================================
    0xd1: vd1(0xda) = CONST 
    0xd4: vd4(0x0) = CONST 
    0xd6: vd6(0x471) = CONST 
    0xd9: CALLPRIVATE vd6(0x471), vd4(0x0), vd1(0xda)

    Begin block 0xda
    prev=[0xd0], succ=[]
    =================================
    0xdb: STOP 

}

function checkReferral(address)() public {
    Begin block 0xdc
    prev=[], succ=[0xe4, 0xe8]
    =================================
    0xdd: vdd = CALLVALUE 
    0xdf: vdf = ISZERO vdd
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0xdc], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0xdc], succ=[0x11d]
    =================================
    0xea: vea(0x11d) = CONST 
    0xed: ved(0x4) = CONST 
    0xf0: vf0 = CALLDATASIZE 
    0xf1: vf1 = SUB vf0, ved(0x4)
    0xf3: vf3 = ADD ved(0x4), vf1
    0xf7: vf7 = CALLDATALOAD ved(0x4)
    0xf8: vf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d: v10d = AND vf8(0xffffffffffffffffffffffffffffffffffffffff), vf7
    0x10f: v10f(0x20) = CONST 
    0x111: v111(0x24) = ADD v10f(0x20), ved(0x4)
    0x119: v119(0x86d) = CONST 
    0x11c: v11c_0 = CALLPRIVATE v119(0x86d), v10d, vea(0x11d)

    Begin block 0x11d
    prev=[0xe8], succ=[]
    =================================
    0x11e: v11e(0x40) = CONST 
    0x120: v120 = MLOAD v11e(0x40)
    0x124: MSTORE v120, v11c_0
    0x125: v125(0x20) = CONST 
    0x127: v127 = ADD v125(0x20), v120
    0x12b: v12b(0x40) = CONST 
    0x12d: v12d = MLOAD v12b(0x40)
    0x130: v130 = SUB v127, v12d
    0x132: RETURN v12d, v130

}

function 0xe4a(ve4aarg0) private {
    Begin block 0xe4a
    prev=[], succ=[0xe55]
    =================================
    0xe4b: ve4b(0x0) = CONST 
    0xe4d: ve4d(0xe55) = CONST 
    0xe50: ve50 = CALLER 
    0xe51: ve51(0xe60) = CONST 
    0xe54: ve54_0 = CALLPRIVATE ve51(0xe60), ve50, ve4d(0xe55)

    Begin block 0xe55
    prev=[0xe4a], succ=[]
    =================================
    0xe59: RETURNPRIVATE ve4aarg0, ve54_0

}

function 0xe60(ve60arg0, ve60arg1) private {
    Begin block 0xe60
    prev=[], succ=[0xebf]
    =================================
    0xe61: ve61(0x0) = CONST 
    0xe64: ve64(0x0) = CONST 
    0xe67: ve67(0x0) = CONST 
    0xe69: ve69(0xecd) = CONST 
    0xe6c: ve6c(0x3c) = CONST 
    0xe6e: ve6e(0xebf) = CONST 
    0xe71: ve71(0x1) = CONST 
    0xe73: ve73(0x0) = CONST 
    0xe76: ve76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8b: ve8b = AND ve76(0xffffffffffffffffffffffffffffffffffffffff), ve60arg0
    0xe8c: ve8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea1: vea1 = AND ve8c(0xffffffffffffffffffffffffffffffffffffffff), ve8b
    0xea3: MSTORE ve73(0x0), vea1
    0xea4: vea4(0x20) = CONST 
    0xea6: vea6(0x20) = ADD vea4(0x20), ve73(0x0)
    0xea9: MSTORE vea6(0x20), ve71(0x1)
    0xeaa: veaa(0x20) = CONST 
    0xeac: veac(0x40) = ADD veaa(0x20), vea6(0x20)
    0xead: vead(0x0) = CONST 
    0xeaf: veaf = SHA3 vead(0x0), veac(0x40)
    0xeb0: veb0 = SLOAD veaf
    0xeb1: veb1 = TIMESTAMP 
    0xeb2: veb2(0x1034) = CONST 
    0xeb8: veb8(0xffffffff) = CONST 
    0xebd: vebd(0x1034) = AND veb8(0xffffffff), veb2(0x1034)
    0xebe: vebe_0 = CALLPRIVATE vebd(0x1034), veb0, veb1, ve6e(0xebf)

    Begin block 0xebf
    prev=[0xe60], succ=[0xecd]
    =================================
    0xec0: vec0(0xffb) = CONST 
    0xec6: vec6(0xffffffff) = CONST 
    0xecb: vecb(0xffb) = AND vec6(0xffffffff), vec0(0xffb)
    0xecc: vecc_0 = CALLPRIVATE vecb(0xffb), ve6c(0x3c), vebe_0, ve69(0xecd)

    Begin block 0xecd
    prev=[0xebf], succ=[0xf27]
    =================================
    0xed0: ved0(0xf35) = CONST 
    0xed3: ved3(0x64) = CONST 
    0xed5: ved5(0xf27) = CONST 
    0xed8: ved8(0x4) = CONST 
    0xeda: veda = SLOAD ved8(0x4)
    0xedb: vedb(0x0) = CONST 
    0xedf: vedf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef4: vef4 = AND vedf(0xffffffffffffffffffffffffffffffffffffffff), ve60arg0
    0xef5: vef5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0a: vf0a = AND vef5(0xffffffffffffffffffffffffffffffffffffffff), vef4
    0xf0c: MSTORE vedb(0x0), vf0a
    0xf0d: vf0d(0x20) = CONST 
    0xf0f: vf0f(0x20) = ADD vf0d(0x20), vedb(0x0)
    0xf12: MSTORE vf0f(0x20), vedb(0x0)
    0xf13: vf13(0x20) = CONST 
    0xf15: vf15(0x40) = ADD vf13(0x20), vf0f(0x20)
    0xf16: vf16(0x0) = CONST 
    0xf18: vf18 = SHA3 vf16(0x0), vf15(0x40)
    0xf19: vf19 = SLOAD vf18
    0xf1a: vf1a(0xfc0) = CONST 
    0xf20: vf20(0xffffffff) = CONST 
    0xf25: vf25(0xfc0) = AND vf20(0xffffffff), vf1a(0xfc0)
    0xf26: vf26_0 = CALLPRIVATE vf25(0xfc0), veda, vf19, ved5(0xf27)

    Begin block 0xf27
    prev=[0xecd], succ=[0xf35]
    =================================
    0xf28: vf28(0xffb) = CONST 
    0xf2e: vf2e(0xffffffff) = CONST 
    0xf33: vf33(0xffb) = AND vf2e(0xffffffff), vf28(0xffb)
    0xf34: vf34_0 = CALLPRIVATE vf33(0xffb), ved3(0x64), vf26_0, ved0(0xf35)

    Begin block 0xf35
    prev=[0xf27], succ=[0xf50]
    =================================
    0xf38: vf38(0xf5e) = CONST 
    0xf3b: vf3b(0x5a0) = CONST 
    0xf3e: vf3e(0xf50) = CONST 
    0xf43: vf43(0xfc0) = CONST 
    0xf49: vf49(0xffffffff) = CONST 
    0xf4e: vf4e(0xfc0) = AND vf49(0xffffffff), vf43(0xfc0)
    0xf4f: vf4f_0 = CALLPRIVATE vf4e(0xfc0), vecc_0, vf34_0, vf3e(0xf50)

    Begin block 0xf50
    prev=[0xf35], succ=[0xf5e]
    =================================
    0xf51: vf51(0xffb) = CONST 
    0xf57: vf57(0xffffffff) = CONST 
    0xf5c: vf5c(0xffb) = AND vf57(0xffffffff), vf51(0xffb)
    0xf5d: vf5d_0 = CALLPRIVATE vf5c(0xffb), vf3b(0x5a0), vf4f_0, vf38(0xf5e)

    Begin block 0xf5e
    prev=[0xf50], succ=[0xfb2]
    =================================
    0xf61: vf61(0xfb2) = CONST 
    0xf64: vf64(0x2) = CONST 
    0xf66: vf66(0x0) = CONST 
    0xf69: vf69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7e: vf7e = AND vf69(0xffffffffffffffffffffffffffffffffffffffff), ve60arg0
    0xf7f: vf7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf94: vf94 = AND vf7f(0xffffffffffffffffffffffffffffffffffffffff), vf7e
    0xf96: MSTORE vf66(0x0), vf94
    0xf97: vf97(0x20) = CONST 
    0xf99: vf99(0x20) = ADD vf97(0x20), vf66(0x0)
    0xf9c: MSTORE vf99(0x20), vf64(0x2)
    0xf9d: vf9d(0x20) = CONST 
    0xf9f: vf9f(0x40) = ADD vf9d(0x20), vf99(0x20)
    0xfa0: vfa0(0x0) = CONST 
    0xfa2: vfa2 = SHA3 vfa0(0x0), vf9f(0x40)
    0xfa3: vfa3 = SLOAD vfa2
    0xfa5: vfa5(0x1034) = CONST 
    0xfab: vfab(0xffffffff) = CONST 
    0xfb0: vfb0(0x1034) = AND vfab(0xffffffff), vfa5(0x1034)
    0xfb1: vfb1_0 = CALLPRIVATE vfb0(0x1034), vfa3, vf5d_0, vf61(0xfb2)

    Begin block 0xfb2
    prev=[0xf5e], succ=[]
    =================================
    0xfbf: RETURNPRIVATE ve60arg1, vfb1_0

}

function 0xfc0(vfc0arg0, vfc0arg1, vfc0arg2) private {
    Begin block 0xfc0
    prev=[], succ=[0xfcd, 0xfd5]
    =================================
    0xfc1: vfc1(0x0) = CONST 
    0xfc4: vfc4(0x0) = CONST 
    0xfc7: vfc7 = EQ vfc0arg1, vfc4(0x0)
    0xfc8: vfc8 = ISZERO vfc7
    0xfc9: vfc9(0xfd5) = CONST 
    0xfcc: JUMPI vfc9(0xfd5), vfc8

    Begin block 0xfcd
    prev=[0xfc0], succ=[0x15a10]
    =================================
    0xfcd: vfcd(0x0) = CONST 
    0xfd1: vfd1(0x15a10) = CONST 
    0xfd4: JUMP vfd1(0x15a10)

    Begin block 0x15a10
    prev=[0xfcd], succ=[]
    =================================
    0x15a16: RETURNPRIVATE vfc0arg2, vfcd(0x0)

    Begin block 0xfd5
    prev=[0xfc0], succ=[0xfe5, 0xfe6]
    =================================
    0xfd8: vfd8 = MUL vfc0arg1, vfc0arg0
    0xfdf: vfdf = ISZERO vfc0arg1
    0xfe0: vfe0 = ISZERO vfdf
    0xfe1: vfe1(0xfe6) = CONST 
    0xfe4: JUMPI vfe1(0xfe6), vfe0

    Begin block 0xfe5
    prev=[0xfd5], succ=[]
    =================================
    0xfe5: THROW 

    Begin block 0xfe6
    prev=[0xfd5], succ=[0xfef, 0xff0]
    =================================
    0xfe7: vfe7 = DIV vfd8, vfc0arg1
    0xfe8: vfe8 = EQ vfe7, vfc0arg0
    0xfe9: vfe9 = ISZERO vfe8
    0xfea: vfea = ISZERO vfe9
    0xfeb: vfeb(0xff0) = CONST 
    0xfee: JUMPI vfeb(0xff0), vfea

    Begin block 0xfef
    prev=[0xfe6], succ=[]
    =================================
    0xfef: THROW 

    Begin block 0xff0
    prev=[0xfe6], succ=[0x1bde6]
    =================================
    0x7b00: v7b00(0x1bde6) = CONST 
    0x7b20: JUMP v7b00(0x1bde6)

    Begin block 0x1bde6
    prev=[0xff0], succ=[]
    =================================
    0x1bdec: RETURNPRIVATE vfc0arg2, vfd8

}

function 0xffb(vffbarg0, vffbarg1, vffbarg2) private {
    Begin block 0xffb
    prev=[], succ=[0x1008, 0x1009]
    =================================
    0xffc: vffc(0x0) = CONST 
    0x1002: v1002 = ISZERO vffbarg0
    0x1003: v1003 = ISZERO v1002
    0x1004: v1004(0x1009) = CONST 
    0x1007: JUMPI v1004(0x1009), v1003

    Begin block 0x1008
    prev=[0xffb], succ=[]
    =================================
    0x1008: THROW 

    Begin block 0x1009
    prev=[0xffb], succ=[]
    =================================
    0x100a: v100a = DIV vffbarg1, vffbarg0
    0x1015: RETURNPRIVATE vffbarg2, v100a

}

