// ---- Gigahorse recovered facts ----
// Contract: b05_contract_137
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
    prev=[], succ=[0xd, 0x3381e]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2a21e: v2a21e(0x3381e) = CONST 
    0x2a23e: JUMPI v2a21e(0x3381e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3421e]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xc19f80e) = CONST 
    0x3b: v3b = EQ v34, v35(0xc19f80e)
    0x2ac1e: v2ac1e(0x3421e) = CONST 
    0x2ac3e: JUMPI v2ac1e(0x3421e), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x34c1e]
    =================================
    0x41: v41(0x3ccfd60b) = CONST 
    0x46: v46 = EQ v41(0x3ccfd60b), v34
    0x2b61e: v2b61e(0x34c1e) = CONST 
    0x2b63e: JUMPI v2b61e(0x34c1e), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x3561e]
    =================================
    0x4c: v4c(0x52d6804d) = CONST 
    0x51: v51 = EQ v4c(0x52d6804d), v34
    0x2c01e: v2c01e(0x3561e) = CONST 
    0x2c03e: JUMPI v2c01e(0x3561e), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x3601e]
    =================================
    0x57: v57(0x56d399e8) = CONST 
    0x5c: v5c = EQ v57(0x56d399e8), v34
    0x2ca1e: v2ca1e(0x3601e) = CONST 
    0x2ca3e: JUMPI v2ca1e(0x3601e), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x36a1e]
    =================================
    0x62: v62(0x6d435421) = CONST 
    0x67: v67 = EQ v62(0x6d435421), v34
    0x2d41e: v2d41e(0x36a1e) = CONST 
    0x2d43e: JUMPI v2d41e(0x36a1e), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x3741e]
    =================================
    0x6d: v6d(0x835c1154) = CONST 
    0x72: v72 = EQ v6d(0x835c1154), v34
    0x2de1e: v2de1e(0x3741e) = CONST 
    0x2de3e: JUMPI v2de1e(0x3741e), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x37e1e]
    =================================
    0x78: v78(0x8da5cb5b) = CONST 
    0x7d: v7d = EQ v78(0x8da5cb5b), v34
    0x2e81e: v2e81e(0x37e1e) = CONST 
    0x2e83e: JUMPI v2e81e(0x37e1e), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x3881e]
    =================================
    0x83: v83(0x9335dcb7) = CONST 
    0x88: v88 = EQ v83(0x9335dcb7), v34
    0x2f21e: v2f21e(0x3881e) = CONST 
    0x2f23e: JUMPI v2f21e(0x3881e), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x3921e]
    =================================
    0x8e: v8e(0x943dfef1) = CONST 
    0x93: v93 = EQ v8e(0x943dfef1), v34
    0x2fc1e: v2fc1e(0x3921e) = CONST 
    0x2fc3e: JUMPI v2fc1e(0x3921e), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x39c1e]
    =================================
    0x99: v99(0x9d9fcc72) = CONST 
    0x9e: v9e = EQ v99(0x9d9fcc72), v34
    0x3061e: v3061e(0x39c1e) = CONST 
    0x3063e: JUMPI v3061e(0x39c1e), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x3a61e]
    =================================
    0xa4: va4(0xc71daccb) = CONST 
    0xa9: va9 = EQ va4(0xc71daccb), v34
    0x3101e: v3101e(0x3a61e) = CONST 
    0x3103e: JUMPI v3101e(0x3a61e), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x3b01e]
    =================================
    0xaf: vaf(0xe25fe175) = CONST 
    0xb4: vb4 = EQ vaf(0xe25fe175), v34
    0x31a1e: v31a1e(0x3b01e) = CONST 
    0x31a3e: JUMPI v31a1e(0x3b01e), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x3ba1e]
    =================================
    0xba: vba(0xf088d547) = CONST 
    0xbf: vbf = EQ vba(0xf088d547), v34
    0x3241e: v3241e(0x3ba1e) = CONST 
    0x3243e: JUMPI v3241e(0x3ba1e), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0x3381e, 0x3c41e]
    =================================
    0xc5: vc5(0xf8b2cb4f) = CONST 
    0xca: vca = EQ vc5(0xf8b2cb4f), v34
    0x32e1e: v32e1e(0x3c41e) = CONST 
    0x32e3e: JUMPI v32e1e(0x3c41e), vca

    Begin block 0x3381e
    prev=[0x0, 0xc4], succ=[]
    =================================
    0x3383e: v3383e(0xcf) = CONST 
    0x3385e: CALLPRIVATE v3383e(0xcf)

    Begin block 0x3c41e
    prev=[0xc4], succ=[]
    =================================
    0x3c43e: v3c43e(0x263) = CONST 
    0x3c45e: CALLPRIVATE v3c43e(0x263)

    Begin block 0x3ba1e
    prev=[0xb9], succ=[]
    =================================
    0x3ba3e: v3ba3e(0x24f) = CONST 
    0x3ba5e: CALLPRIVATE v3ba3e(0x24f)

    Begin block 0x3b01e
    prev=[0xae], succ=[]
    =================================
    0x3b03e: v3b03e(0x23a) = CONST 
    0x3b05e: CALLPRIVATE v3b03e(0x23a)

    Begin block 0x3a61e
    prev=[0xa3], succ=[]
    =================================
    0x3a63e: v3a63e(0x225) = CONST 
    0x3a65e: CALLPRIVATE v3a63e(0x225)

    Begin block 0x39c1e
    prev=[0x98], succ=[]
    =================================
    0x39c3e: v39c3e(0x204) = CONST 
    0x39c5e: CALLPRIVATE v39c3e(0x204)

    Begin block 0x3921e
    prev=[0x8d], succ=[]
    =================================
    0x3923e: v3923e(0x1ef) = CONST 
    0x3925e: CALLPRIVATE v3923e(0x1ef)

    Begin block 0x3881e
    prev=[0x82], succ=[]
    =================================
    0x3883e: v3883e(0x1da) = CONST 
    0x3885e: CALLPRIVATE v3883e(0x1da)

    Begin block 0x37e1e
    prev=[0x77], succ=[]
    =================================
    0x37e3e: v37e3e(0x1a9) = CONST 
    0x37e5e: CALLPRIVATE v37e3e(0x1a9)

    Begin block 0x3741e
    prev=[0x6c], succ=[]
    =================================
    0x3743e: v3743e(0x188) = CONST 
    0x3745e: CALLPRIVATE v3743e(0x188)

    Begin block 0x36a1e
    prev=[0x61], succ=[]
    =================================
    0x36a3e: v36a3e(0x161) = CONST 
    0x36a5e: CALLPRIVATE v36a3e(0x161)

    Begin block 0x3601e
    prev=[0x56], succ=[]
    =================================
    0x3603e: v3603e(0x14c) = CONST 
    0x3605e: CALLPRIVATE v3603e(0x14c)

    Begin block 0x3561e
    prev=[0x4b], succ=[]
    =================================
    0x3563e: v3563e(0x137) = CONST 
    0x3565e: CALLPRIVATE v3563e(0x137)

    Begin block 0x34c1e
    prev=[0x40], succ=[]
    =================================
    0x34c3e: v34c3e(0x10e) = CONST 
    0x34c5e: CALLPRIVATE v34c3e(0x10e)

    Begin block 0x3421e
    prev=[0xd], succ=[]
    =================================
    0x3423e: v3423e(0xdb) = CONST 
    0x3425e: CALLPRIVATE v3423e(0xdb)

}

function withdraw()() public {
    Begin block 0x10e
    prev=[], succ=[0x116, 0x11a]
    =================================
    0x10f: v10f = CALLVALUE 
    0x111: v111 = ISZERO v10f
    0x112: v112(0x11a) = CONST 
    0x115: JUMPI v112(0x11a), v111

    Begin block 0x116
    prev=[0x10e], succ=[]
    =================================
    0x116: v116(0x0) = CONST 
    0x119: REVERT v116(0x0), v116(0x0)

    Begin block 0x11a
    prev=[0x10e], succ=[0x123]
    =================================
    0x11c: v11c(0x123) = CONST 
    0x11f: v11f(0x468) = CONST 
    0x122: v122_0 = CALLPRIVATE v11f(0x468), v11c(0x123)

    Begin block 0x123
    prev=[0x11a], succ=[]
    =================================
    0x124: v124(0x40) = CONST 
    0x127: v127 = MLOAD v124(0x40)
    0x129: v129 = ISZERO v122_0
    0x12a: v12a = ISZERO v129
    0x12c: MSTORE v127, v12a
    0x12d: v12d = MLOAD v124(0x40)
    0x131: v131 = SUB v127, v12d
    0x132: v132(0x20) = CONST 
    0x134: v134 = ADD v132(0x20), v131
    0x136: RETURN v12d, v134

}

function minimum()() public {
    Begin block 0x137
    prev=[], succ=[0x13f, 0x143]
    =================================
    0x138: v138 = CALLVALUE 
    0x13a: v13a = ISZERO v138
    0x13b: v13b(0x143) = CONST 
    0x13e: JUMPI v13b(0x143), v13a

    Begin block 0x13f
    prev=[0x137], succ=[]
    =================================
    0x13f: v13f(0x0) = CONST 
    0x142: REVERT v13f(0x0), v13f(0x0)

    Begin block 0x143
    prev=[0x137], succ=[0x54f]
    =================================
    0x145: v145(0xae22) = CONST 
    0x148: v148(0x54f) = CONST 
    0x14b: JUMP v148(0x54f)

    Begin block 0x54f
    prev=[0x143], succ=[0xae22]
    =================================
    0x550: v550(0x5) = CONST 
    0x552: v552 = SLOAD v550(0x5)
    0x554: JUMP v145(0xae22)

    Begin block 0xae22
    prev=[0x54f], succ=[]
    =================================
    0xae23: vae23(0x40) = CONST 
    0xae26: vae26 = MLOAD vae23(0x40)
    0xae29: MSTORE vae26, v552
    0xae2a: vae2a = MLOAD vae23(0x40)
    0xae2e: vae2e = SUB vae26, vae2a
    0xae2f: vae2f(0x20) = CONST 
    0xae31: vae31 = ADD vae2f(0x20), vae2e
    0xae33: RETURN vae2a, vae31

}

function stakingRequirement()() public {
    Begin block 0x14c
    prev=[], succ=[0x154, 0x158]
    =================================
    0x14d: v14d = CALLVALUE 
    0x14f: v14f = ISZERO v14d
    0x150: v150(0x158) = CONST 
    0x153: JUMPI v150(0x158), v14f

    Begin block 0x154
    prev=[0x14c], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

    Begin block 0x158
    prev=[0x14c], succ=[0x555]
    =================================
    0x15a: v15a(0xae53) = CONST 
    0x15d: v15d(0x555) = CONST 
    0x160: JUMP v15d(0x555)

    Begin block 0x555
    prev=[0x158], succ=[0xae53]
    =================================
    0x556: v556(0x6) = CONST 
    0x558: v558 = SLOAD v556(0x6)
    0x55a: JUMP v15a(0xae53)

    Begin block 0xae53
    prev=[0x555], succ=[]
    =================================
    0xae54: vae54(0x40) = CONST 
    0xae57: vae57 = MLOAD vae54(0x40)
    0xae5a: MSTORE vae57, v558
    0xae5b: vae5b = MLOAD vae54(0x40)
    0xae5f: vae5f = SUB vae57, vae5b
    0xae60: vae60(0x20) = CONST 
    0xae62: vae62 = ADD vae60(0x20), vae5f
    0xae64: RETURN vae5b, vae62

}

function transferOwnership(address,address)() public {
    Begin block 0x161
    prev=[], succ=[0x169, 0x16d]
    =================================
    0x162: v162 = CALLVALUE 
    0x164: v164 = ISZERO v162
    0x165: v165(0x16d) = CONST 
    0x168: JUMPI v165(0x16d), v164

    Begin block 0x169
    prev=[0x161], succ=[]
    =================================
    0x169: v169(0x0) = CONST 
    0x16c: REVERT v169(0x0), v169(0x0)

    Begin block 0x16d
    prev=[0x161], succ=[0x55b]
    =================================
    0x16f: v16f(0xae84) = CONST 
    0x172: v172(0x1) = CONST 
    0x174: v174(0xa0) = CONST 
    0x176: v176(0x2) = CONST 
    0x178: v178(0x10000000000000000000000000000000000000000) = EXP v176(0x2), v174(0xa0)
    0x179: v179(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178(0x10000000000000000000000000000000000000000), v172(0x1)
    0x17a: v17a(0x4) = CONST 
    0x17c: v17c = CALLDATALOAD v17a(0x4)
    0x17e: v17e = AND v179(0xffffffffffffffffffffffffffffffffffffffff), v17c
    0x180: v180(0x24) = CONST 
    0x182: v182 = CALLDATALOAD v180(0x24)
    0x183: v183 = AND v182, v179(0xffffffffffffffffffffffffffffffffffffffff)
    0x184: v184(0x55b) = CONST 
    0x187: JUMP v184(0x55b)

    Begin block 0x55b
    prev=[0x16d], succ=[0x56e, 0x572]
    =================================
    0x55c: v55c(0x8) = CONST 
    0x55e: v55e = SLOAD v55c(0x8)
    0x55f: v55f(0x1) = CONST 
    0x561: v561(0xa0) = CONST 
    0x563: v563(0x2) = CONST 
    0x565: v565(0x10000000000000000000000000000000000000000) = EXP v563(0x2), v561(0xa0)
    0x566: v566(0xffffffffffffffffffffffffffffffffffffffff) = SUB v565(0x10000000000000000000000000000000000000000), v55f(0x1)
    0x567: v567 = AND v566(0xffffffffffffffffffffffffffffffffffffffff), v55e
    0x568: v568 = CALLER 
    0x569: v569 = EQ v568, v567
    0x56a: v56a(0x572) = CONST 
    0x56d: JUMPI v56a(0x572), v569

    Begin block 0x56e
    prev=[0x55b], succ=[]
    =================================
    0x56e: v56e(0x0) = CONST 
    0x571: REVERT v56e(0x0), v56e(0x0)

    Begin block 0x572
    prev=[0x55b], succ=[0x583, 0x587]
    =================================
    0x573: v573(0x1) = CONST 
    0x575: v575(0xa0) = CONST 
    0x577: v577(0x2) = CONST 
    0x579: v579(0x10000000000000000000000000000000000000000) = EXP v577(0x2), v575(0xa0)
    0x57a: v57a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v579(0x10000000000000000000000000000000000000000), v573(0x1)
    0x57c: v57c = AND v17e, v57a(0xffffffffffffffffffffffffffffffffffffffff)
    0x57d: v57d = ISZERO v57c
    0x57e: v57e = ISZERO v57d
    0x57f: v57f(0x587) = CONST 
    0x582: JUMPI v57f(0x587), v57e

    Begin block 0x583
    prev=[0x572], succ=[]
    =================================
    0x583: v583(0x0) = CONST 
    0x586: REVERT v583(0x0), v583(0x0)

    Begin block 0x587
    prev=[0x572], succ=[0xae84]
    =================================
    0x588: v588(0x8) = CONST 
    0x58a: v58a = SLOAD v588(0x8)
    0x58b: v58b(0x40) = CONST 
    0x58d: v58d = MLOAD v58b(0x40)
    0x58e: v58e(0x1) = CONST 
    0x590: v590(0xa0) = CONST 
    0x592: v592(0x2) = CONST 
    0x594: v594(0x10000000000000000000000000000000000000000) = EXP v592(0x2), v590(0xa0)
    0x595: v595(0xffffffffffffffffffffffffffffffffffffffff) = SUB v594(0x10000000000000000000000000000000000000000), v58e(0x1)
    0x598: v598 = AND v17e, v595(0xffffffffffffffffffffffffffffffffffffffff)
    0x59a: v59a = AND v58a, v595(0xffffffffffffffffffffffffffffffffffffffff)
    0x59c: v59c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x5be: v5be(0x0) = CONST 
    0x5c1: LOG3 v58d, v5be(0x0), v59c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v59a, v598
    0x5c2: v5c2(0x8) = CONST 
    0x5c5: v5c5 = SLOAD v5c2(0x8)
    0x5c6: v5c6(0x1) = CONST 
    0x5c8: v5c8(0xa0) = CONST 
    0x5ca: v5ca(0x2) = CONST 
    0x5cc: v5cc(0x10000000000000000000000000000000000000000) = EXP v5ca(0x2), v5c8(0xa0)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cc(0x10000000000000000000000000000000000000000), v5c6(0x1)
    0x5d0: v5d0 = AND v5cd(0xffffffffffffffffffffffffffffffffffffffff), v17e
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e6: v5e6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e9: v5e9 = AND v5e6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5c5
    0x5ea: v5ea = OR v5e9, v5d0
    0x5ed: SSTORE v5c2(0x8), v5ea
    0x5ee: v5ee(0x7) = CONST 
    0x5f1: v5f1 = SLOAD v5ee(0x7)
    0x5f5: v5f5 = AND v5cd(0xffffffffffffffffffffffffffffffffffffffff), v183
    0x5f7: v5f7 = AND v5f1, v5e6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x5f8: v5f8 = OR v5f7, v5f5
    0x5fa: SSTORE v5ee(0x7), v5f8
    0x5fb: JUMP v16f(0xae84)

    Begin block 0xae84
    prev=[0x587], succ=[]
    =================================
    0xae85: STOP 

}

function checkInvestments(address)() public {
    Begin block 0x188
    prev=[], succ=[0x190, 0x194]
    =================================
    0x189: v189 = CALLVALUE 
    0x18b: v18b = ISZERO v189
    0x18c: v18c(0x194) = CONST 
    0x18f: JUMPI v18c(0x194), v18b

    Begin block 0x190
    prev=[0x188], succ=[]
    =================================
    0x190: v190(0x0) = CONST 
    0x193: REVERT v190(0x0), v190(0x0)

    Begin block 0x194
    prev=[0x188], succ=[0x5fc]
    =================================
    0x196: v196(0xaea5) = CONST 
    0x199: v199(0x1) = CONST 
    0x19b: v19b(0xa0) = CONST 
    0x19d: v19d(0x2) = CONST 
    0x19f: v19f(0x10000000000000000000000000000000000000000) = EXP v19d(0x2), v19b(0xa0)
    0x1a0: v1a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19f(0x10000000000000000000000000000000000000000), v199(0x1)
    0x1a1: v1a1(0x4) = CONST 
    0x1a3: v1a3 = CALLDATALOAD v1a1(0x4)
    0x1a4: v1a4 = AND v1a3, v1a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a5: v1a5(0x5fc) = CONST 
    0x1a8: JUMP v1a5(0x5fc)

    Begin block 0x5fc
    prev=[0x194], succ=[0xaea5]
    =================================
    0x5fd: v5fd(0x1) = CONST 
    0x5ff: v5ff(0xa0) = CONST 
    0x601: v601(0x2) = CONST 
    0x603: v603(0x10000000000000000000000000000000000000000) = EXP v601(0x2), v5ff(0xa0)
    0x604: v604(0xffffffffffffffffffffffffffffffffffffffff) = SUB v603(0x10000000000000000000000000000000000000000), v5fd(0x1)
    0x605: v605 = AND v604(0xffffffffffffffffffffffffffffffffffffffff), v1a4
    0x606: v606(0x0) = CONST 
    0x60a: MSTORE v606(0x0), v605
    0x60b: v60b(0x20) = CONST 
    0x60f: MSTORE v60b(0x20), v606(0x0)
    0x610: v610(0x40) = CONST 
    0x613: v613 = SHA3 v606(0x0), v610(0x40)
    0x614: v614 = SLOAD v613
    0x616: JUMP v196(0xaea5)

    Begin block 0xaea5
    prev=[0x5fc], succ=[]
    =================================
    0xaea6: vaea6(0x40) = CONST 
    0xaea9: vaea9 = MLOAD vaea6(0x40)
    0xaeac: MSTORE vaea9, v614
    0xaead: vaead = MLOAD vaea6(0x40)
    0xaeb1: vaeb1 = SUB vaea9, vaead
    0xaeb2: vaeb2(0x20) = CONST 
    0xaeb4: vaeb4 = ADD vaeb2(0x20), vaeb1
    0xaeb6: RETURN vaead, vaeb4

}

function owner()() public {
    Begin block 0x1a9
    prev=[], succ=[0x1b1, 0x1b5]
    =================================
    0x1aa: v1aa = CALLVALUE 
    0x1ac: v1ac = ISZERO v1aa
    0x1ad: v1ad(0x1b5) = CONST 
    0x1b0: JUMPI v1ad(0x1b5), v1ac

    Begin block 0x1b1
    prev=[0x1a9], succ=[]
    =================================
    0x1b1: v1b1(0x0) = CONST 
    0x1b4: REVERT v1b1(0x0), v1b1(0x0)

    Begin block 0x1b5
    prev=[0x1a9], succ=[0x617]
    =================================
    0x1b7: v1b7(0xaed6) = CONST 
    0x1ba: v1ba(0x617) = CONST 
    0x1bd: JUMP v1ba(0x617)

    Begin block 0x617
    prev=[0x1b5], succ=[0xaed6]
    =================================
    0x618: v618(0x8) = CONST 
    0x61a: v61a = SLOAD v618(0x8)
    0x61b: v61b(0x1) = CONST 
    0x61d: v61d(0xa0) = CONST 
    0x61f: v61f(0x2) = CONST 
    0x621: v621(0x10000000000000000000000000000000000000000) = EXP v61f(0x2), v61d(0xa0)
    0x622: v622(0xffffffffffffffffffffffffffffffffffffffff) = SUB v621(0x10000000000000000000000000000000000000000), v61b(0x1)
    0x623: v623 = AND v622(0xffffffffffffffffffffffffffffffffffffffff), v61a
    0x625: JUMP v1b7(0xaed6)

    Begin block 0xaed6
    prev=[0x617], succ=[]
    =================================
    0xaed7: vaed7(0x40) = CONST 
    0xaeda: vaeda = MLOAD vaed7(0x40)
    0xaedb: vaedb(0x1) = CONST 
    0xaedd: vaedd(0xa0) = CONST 
    0xaedf: vaedf(0x2) = CONST 
    0xaee1: vaee1(0x10000000000000000000000000000000000000000) = EXP vaedf(0x2), vaedd(0xa0)
    0xaee2: vaee2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaee1(0x10000000000000000000000000000000000000000), vaedb(0x1)
    0xaee5: vaee5 = AND v623, vaee2(0xffffffffffffffffffffffffffffffffffffffff)
    0xaee7: MSTORE vaeda, vaee5
    0xaee8: vaee8 = MLOAD vaed7(0x40)
    0xaeec: vaeec = SUB vaeda, vaee8
    0xaeed: vaeed(0x20) = CONST 
    0xaeef: vaeef = ADD vaeed(0x20), vaeec
    0xaef1: RETURN vaee8, vaeef

}

function ownerWallet()() public {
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
    prev=[0x1da], succ=[0x626]
    =================================
    0x1e8: v1e8(0xaf11) = CONST 
    0x1eb: v1eb(0x626) = CONST 
    0x1ee: JUMP v1eb(0x626)

    Begin block 0x626
    prev=[0x1e6], succ=[0xaf11]
    =================================
    0x627: v627(0x7) = CONST 
    0x629: v629 = SLOAD v627(0x7)
    0x62a: v62a(0x1) = CONST 
    0x62c: v62c(0xa0) = CONST 
    0x62e: v62e(0x2) = CONST 
    0x630: v630(0x10000000000000000000000000000000000000000) = EXP v62e(0x2), v62c(0xa0)
    0x631: v631(0xffffffffffffffffffffffffffffffffffffffff) = SUB v630(0x10000000000000000000000000000000000000000), v62a(0x1)
    0x632: v632 = AND v631(0xffffffffffffffffffffffffffffffffffffffff), v629
    0x634: JUMP v1e8(0xaf11)

    Begin block 0xaf11
    prev=[0x626], succ=[]
    =================================
    0xaf12: vaf12(0x40) = CONST 
    0xaf15: vaf15 = MLOAD vaf12(0x40)
    0xaf16: vaf16(0x1) = CONST 
    0xaf18: vaf18(0xa0) = CONST 
    0xaf1a: vaf1a(0x2) = CONST 
    0xaf1c: vaf1c(0x10000000000000000000000000000000000000000) = EXP vaf1a(0x2), vaf18(0xa0)
    0xaf1d: vaf1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf1c(0x10000000000000000000000000000000000000000), vaf16(0x1)
    0xaf20: vaf20 = AND v632, vaf1d(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf22: MSTORE vaf15, vaf20
    0xaf23: vaf23 = MLOAD vaf12(0x40)
    0xaf27: vaf27 = SUB vaf15, vaf23
    0xaf28: vaf28(0x20) = CONST 
    0xaf2a: vaf2a = ADD vaf28(0x20), vaf27
    0xaf2c: RETURN vaf23, vaf2a

}

function bounty()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f7, 0x1fb]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f2: v1f2 = ISZERO v1f0
    0x1f3: v1f3(0x1fb) = CONST 
    0x1f6: JUMPI v1f3(0x1fb), v1f2

    Begin block 0x1f7
    prev=[0x1ef], succ=[]
    =================================
    0x1f7: v1f7(0x0) = CONST 
    0x1fa: REVERT v1f7(0x0), v1f7(0x0)

    Begin block 0x1fb
    prev=[0x1ef], succ=[0xaf4c]
    =================================
    0x1fd: v1fd(0xaf4c) = CONST 
    0x200: v200(0x635) = CONST 
    0x203: CALLPRIVATE v200(0x635), v1fd(0xaf4c)

    Begin block 0xaf4c
    prev=[0x1fb], succ=[]
    =================================
    0xaf4d: STOP 

}

function checkWithdrawals(address)() public {
    Begin block 0x204
    prev=[], succ=[0x20c, 0x210]
    =================================
    0x205: v205 = CALLVALUE 
    0x207: v207 = ISZERO v205
    0x208: v208(0x210) = CONST 
    0x20b: JUMPI v208(0x210), v207

    Begin block 0x20c
    prev=[0x204], succ=[]
    =================================
    0x20c: v20c(0x0) = CONST 
    0x20f: REVERT v20c(0x0), v20c(0x0)

    Begin block 0x210
    prev=[0x204], succ=[0x6d0]
    =================================
    0x212: v212(0xaf6d) = CONST 
    0x215: v215(0x1) = CONST 
    0x217: v217(0xa0) = CONST 
    0x219: v219(0x2) = CONST 
    0x21b: v21b(0x10000000000000000000000000000000000000000) = EXP v219(0x2), v217(0xa0)
    0x21c: v21c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21b(0x10000000000000000000000000000000000000000), v215(0x1)
    0x21d: v21d(0x4) = CONST 
    0x21f: v21f = CALLDATALOAD v21d(0x4)
    0x220: v220 = AND v21f, v21c(0xffffffffffffffffffffffffffffffffffffffff)
    0x221: v221(0x6d0) = CONST 
    0x224: JUMP v221(0x6d0)

    Begin block 0x6d0
    prev=[0x210], succ=[0xaf6d]
    =================================
    0x6d1: v6d1(0x1) = CONST 
    0x6d3: v6d3(0xa0) = CONST 
    0x6d5: v6d5(0x2) = CONST 
    0x6d7: v6d7(0x10000000000000000000000000000000000000000) = EXP v6d5(0x2), v6d3(0xa0)
    0x6d8: v6d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d7(0x10000000000000000000000000000000000000000), v6d1(0x1)
    0x6d9: v6d9 = AND v6d8(0xffffffffffffffffffffffffffffffffffffffff), v220
    0x6da: v6da(0x0) = CONST 
    0x6de: MSTORE v6da(0x0), v6d9
    0x6df: v6df(0x2) = CONST 
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: MSTORE v6e1(0x20), v6df(0x2)
    0x6e4: v6e4(0x40) = CONST 
    0x6e7: v6e7 = SHA3 v6da(0x0), v6e4(0x40)
    0x6e8: v6e8 = SLOAD v6e7
    0x6ea: JUMP v212(0xaf6d)

    Begin block 0xaf6d
    prev=[0x6d0], succ=[]
    =================================
    0xaf6e: vaf6e(0x40) = CONST 
    0xaf71: vaf71 = MLOAD vaf6e(0x40)
    0xaf74: MSTORE vaf71, v6e8
    0xaf75: vaf75 = MLOAD vaf6e(0x40)
    0xaf79: vaf79 = SUB vaf71, vaf75
    0xaf7a: vaf7a(0x20) = CONST 
    0xaf7c: vaf7c = ADD vaf7a(0x20), vaf79
    0xaf7e: RETURN vaf75, vaf7c

}

function checkBalance()() public {
    Begin block 0x225
    prev=[], succ=[0x22d, 0x231]
    =================================
    0x226: v226 = CALLVALUE 
    0x228: v228 = ISZERO v226
    0x229: v229(0x231) = CONST 
    0x22c: JUMPI v229(0x231), v228

    Begin block 0x22d
    prev=[0x225], succ=[]
    =================================
    0x22d: v22d(0x0) = CONST 
    0x230: REVERT v22d(0x0), v22d(0x0)

    Begin block 0x231
    prev=[0x225], succ=[0xaf9e]
    =================================
    0x233: v233(0xaf9e) = CONST 
    0x236: v236(0x6eb) = CONST 
    0x239: v239_0 = CALLPRIVATE v236(0x6eb), v233(0xaf9e)

    Begin block 0xaf9e
    prev=[0x231], succ=[]
    =================================
    0xaf9f: vaf9f(0x40) = CONST 
    0xafa2: vafa2 = MLOAD vaf9f(0x40)
    0xafa5: MSTORE vafa2, v239_0
    0xafa6: vafa6 = MLOAD vaf9f(0x40)
    0xafaa: vafaa = SUB vafa2, vafa6
    0xafab: vafab(0x20) = CONST 
    0xafad: vafad = ADD vafab(0x20), vafaa
    0xafaf: RETURN vafa6, vafad

}

function step()() public {
    Begin block 0x23a
    prev=[], succ=[0x242, 0x246]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23d: v23d = ISZERO v23b
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x23a], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x23a], succ=[0x6fb]
    =================================
    0x248: v248(0xafcf) = CONST 
    0x24b: v24b(0x6fb) = CONST 
    0x24e: JUMP v24b(0x6fb)

    Begin block 0x6fb
    prev=[0x246], succ=[0xafcf]
    =================================
    0x6fc: v6fc(0x4) = CONST 
    0x6fe: v6fe = SLOAD v6fc(0x4)
    0x700: JUMP v248(0xafcf)

    Begin block 0xafcf
    prev=[0x6fb], succ=[]
    =================================
    0xafd0: vafd0(0x40) = CONST 
    0xafd3: vafd3 = MLOAD vafd0(0x40)
    0xafd6: MSTORE vafd3, v6fe
    0xafd7: vafd7 = MLOAD vafd0(0x40)
    0xafdb: vafdb = SUB vafd3, vafd7
    0xafdc: vafdc(0x20) = CONST 
    0xafde: vafde = ADD vafdc(0x20), vafdb
    0xafe0: RETURN vafd7, vafde

}

function buy(address)() public {
    Begin block 0x24f
    prev=[], succ=[0xb000]
    =================================
    0x250: v250(0xb000) = CONST 
    0x253: v253(0x1) = CONST 
    0x255: v255(0xa0) = CONST 
    0x257: v257(0x2) = CONST 
    0x259: v259(0x10000000000000000000000000000000000000000) = EXP v257(0x2), v255(0xa0)
    0x25a: v25a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v259(0x10000000000000000000000000000000000000000), v253(0x1)
    0x25b: v25b(0x4) = CONST 
    0x25d: v25d = CALLDATALOAD v25b(0x4)
    0x25e: v25e = AND v25d, v25a(0xffffffffffffffffffffffffffffffffffffffff)
    0x25f: v25f(0x284) = CONST 
    0x262: CALLPRIVATE v25f(0x284), v25e, v250(0xb000)

    Begin block 0xb000
    prev=[0x24f], succ=[]
    =================================
    0xb001: STOP 

}

function getBalance(address)() public {
    Begin block 0x263
    prev=[], succ=[0x26b, 0x26f]
    =================================
    0x264: v264 = CALLVALUE 
    0x266: v266 = ISZERO v264
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x263], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x263], succ=[0xb021]
    =================================
    0x271: v271(0xb021) = CONST 
    0x274: v274(0x1) = CONST 
    0x276: v276(0xa0) = CONST 
    0x278: v278(0x2) = CONST 
    0x27a: v27a(0x10000000000000000000000000000000000000000) = EXP v278(0x2), v276(0xa0)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v27a(0x10000000000000000000000000000000000000000), v274(0x1)
    0x27c: v27c(0x4) = CONST 
    0x27e: v27e = CALLDATALOAD v27c(0x4)
    0x27f: v27f = AND v27e, v27b(0xffffffffffffffffffffffffffffffffffffffff)
    0x280: v280(0x701) = CONST 
    0x283: v283_0 = CALLPRIVATE v280(0x701), v27f, v271(0xb021)

    Begin block 0xb021
    prev=[0x26f], succ=[]
    =================================
    0xb022: vb022(0x40) = CONST 
    0xb025: vb025 = MLOAD vb022(0x40)
    0xb028: MSTORE vb025, v283_0
    0xb029: vb029 = MLOAD vb022(0x40)
    0xb02d: vb02d = SUB vb025, vb029
    0xb02e: vb02e(0x20) = CONST 
    0xb030: vb030 = ADD vb02e(0x20), vb02d
    0xb032: RETURN vb029, vb030

}

function 0x284(v284arg0, v284arg1) private {
    Begin block 0x284
    prev=[], succ=[0x292, 0x296]
    =================================
    0x285: v285(0x5) = CONST 
    0x287: v287 = SLOAD v285(0x5)
    0x288: v288(0x0) = CONST 
    0x28b: v28b = CALLVALUE 
    0x28c: v28c = LT v28b, v287
    0x28d: v28d = ISZERO v28c
    0x28e: v28e(0x296) = CONST 
    0x291: JUMPI v28e(0x296), v28d

    Begin block 0x292
    prev=[0x284], succ=[]
    =================================
    0x292: v292(0x0) = CONST 
    0x295: REVERT v292(0x0), v292(0x0)

    Begin block 0x296
    prev=[0x284], succ=[0x2ab, 0x2c2]
    =================================
    0x298: v298 = CALLER 
    0x299: v299(0x1) = CONST 
    0x29b: v29b(0xa0) = CONST 
    0x29d: v29d(0x2) = CONST 
    0x29f: v29f(0x10000000000000000000000000000000000000000) = EXP v29d(0x2), v29b(0xa0)
    0x2a0: v2a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29f(0x10000000000000000000000000000000000000000), v299(0x1)
    0x2a2: v2a2 = AND v284arg0, v2a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a3: v2a3 = ISZERO v2a2
    0x2a5: v2a5 = ISZERO v2a3
    0x2a7: v2a7(0x2c2) = CONST 
    0x2aa: JUMPI v2a7(0x2c2), v2a3

    Begin block 0x2ab
    prev=[0x296], succ=[0x2c2]
    =================================
    0x2ad: v2ad(0x1) = CONST 
    0x2af: v2af(0xa0) = CONST 
    0x2b1: v2b1(0x2) = CONST 
    0x2b3: v2b3(0x10000000000000000000000000000000000000000) = EXP v2b1(0x2), v2af(0xa0)
    0x2b4: v2b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b3(0x10000000000000000000000000000000000000000), v2ad(0x1)
    0x2b5: v2b5 = AND v2b4(0xffffffffffffffffffffffffffffffffffffffff), v298
    0x2b7: v2b7(0x1) = CONST 
    0x2b9: v2b9(0xa0) = CONST 
    0x2bb: v2bb(0x2) = CONST 
    0x2bd: v2bd(0x10000000000000000000000000000000000000000) = EXP v2bb(0x2), v2b9(0xa0)
    0x2be: v2be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bd(0x10000000000000000000000000000000000000000), v2b7(0x1)
    0x2bf: v2bf = AND v2be(0xffffffffffffffffffffffffffffffffffffffff), v284arg0
    0x2c0: v2c0 = EQ v2bf, v2b5
    0x2c1: v2c1 = ISZERO v2c0
    0x10b8: v10b8(0x2c2) = CONST 
    0x10d8: JUMP v10b8(0x2c2)

    Begin block 0x2c2
    prev=[0x296, 0x2ab], succ=[0x2c9, 0x2e8]
    =================================
    0x2c2_0x0: v2c2_0 = PHI v2a5, v2c1
    0x2c4: v2c4 = ISZERO v2c2_0
    0x2c5: v2c5(0x2e8) = CONST 
    0x2c8: JUMPI v2c5(0x2e8), v2c4

    Begin block 0x2c9
    prev=[0x2c2], succ=[0x2e8]
    =================================
    0x2ca: v2ca(0x6) = CONST 
    0x2cc: v2cc = SLOAD v2ca(0x6)
    0x2cd: v2cd(0x1) = CONST 
    0x2cf: v2cf(0xa0) = CONST 
    0x2d1: v2d1(0x2) = CONST 
    0x2d3: v2d3(0x10000000000000000000000000000000000000000) = EXP v2d1(0x2), v2cf(0xa0)
    0x2d4: v2d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d3(0x10000000000000000000000000000000000000000), v2cd(0x1)
    0x2d6: v2d6 = AND v284arg0, v2d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d7: v2d7(0x0) = CONST 
    0x2db: MSTORE v2d7(0x0), v2d6
    0x2dc: v2dc(0x20) = CONST 
    0x2e0: MSTORE v2dc(0x20), v2d7(0x0)
    0x2e1: v2e1(0x40) = CONST 
    0x2e4: v2e4 = SHA3 v2d7(0x0), v2e1(0x40)
    0x2e5: v2e5 = SLOAD v2e4
    0x2e6: v2e6 = LT v2e5, v2cc
    0x2e7: v2e7 = ISZERO v2e6
    0x1ab8: v1ab8(0x2e8) = CONST 
    0x1ad8: JUMP v1ab8(0x2e8)

    Begin block 0x2e8
    prev=[0x2c2, 0x2c9], succ=[0x2ee, 0x351]
    =================================
    0x2e8_0x0: v2e8_0 = PHI v2a5, v2c1, v2e7
    0x2e9: v2e9 = ISZERO v2e8_0
    0x2ea: v2ea(0x351) = CONST 
    0x2ed: JUMPI v2ea(0x351), v2e9

    Begin block 0x2ee
    prev=[0x2e8], succ=[0xb052]
    =================================
    0x2ee: v2ee(0x337) = CONST 
    0x2f1: v2f1(0x312) = CONST 
    0x2f4: v2f4(0x64) = CONST 
    0x2f6: v2f6(0xb052) = CONST 
    0x2f9: v2f9 = CALLVALUE 
    0x2fa: v2fa(0x5) = CONST 
    0x2fc: v2fc(0xffffffff) = CONST 
    0x301: v301(0x7bf) = CONST 
    0x304: v304(0x7bf) = AND v301(0x7bf), v2fc(0xffffffff)
    0x305: v305_0 = CALLPRIVATE v304(0x7bf), v2fa(0x5), v2f9, v2f6(0xb052)

    Begin block 0xb052
    prev=[0x2ee], succ=[0x312]
    =================================
    0xb054: vb054(0xffffffff) = CONST 
    0xb059: vb059(0x7f5) = CONST 
    0xb05c: vb05c(0x7f5) = AND vb059(0x7f5), vb054(0xffffffff)
    0xb05d: vb05d_0 = CALLPRIVATE vb05c(0x7f5), v2f4(0x64), v305_0, v2f1(0x312)

    Begin block 0x312
    prev=[0xb052], succ=[0x337]
    =================================
    0x313: v313(0x1) = CONST 
    0x315: v315(0xa0) = CONST 
    0x317: v317(0x2) = CONST 
    0x319: v319(0x10000000000000000000000000000000000000000) = EXP v317(0x2), v315(0xa0)
    0x31a: v31a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v319(0x10000000000000000000000000000000000000000), v313(0x1)
    0x31c: v31c = AND v284arg0, v31a(0xffffffffffffffffffffffffffffffffffffffff)
    0x31d: v31d(0x0) = CONST 
    0x321: MSTORE v31d(0x0), v31c
    0x322: v322(0x3) = CONST 
    0x324: v324(0x20) = CONST 
    0x326: MSTORE v324(0x20), v322(0x3)
    0x327: v327(0x40) = CONST 
    0x32a: v32a = SHA3 v31d(0x0), v327(0x40)
    0x32b: v32b = SLOAD v32a
    0x32d: v32d(0xffffffff) = CONST 
    0x332: v332(0x80c) = CONST 
    0x335: v335(0x80c) = AND v332(0x80c), v32d(0xffffffff)
    0x336: v336_0 = CALLPRIVATE v335(0x80c), vb05d_0, v32b, v2ee(0x337)

    Begin block 0x337
    prev=[0x312], succ=[0x351]
    =================================
    0x338: v338(0x1) = CONST 
    0x33a: v33a(0xa0) = CONST 
    0x33c: v33c(0x2) = CONST 
    0x33e: v33e(0x10000000000000000000000000000000000000000) = EXP v33c(0x2), v33a(0xa0)
    0x33f: v33f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33e(0x10000000000000000000000000000000000000000), v338(0x1)
    0x341: v341 = AND v284arg0, v33f(0xffffffffffffffffffffffffffffffffffffffff)
    0x342: v342(0x0) = CONST 
    0x346: MSTORE v342(0x0), v341
    0x347: v347(0x3) = CONST 
    0x349: v349(0x20) = CONST 
    0x34b: MSTORE v349(0x20), v347(0x3)
    0x34c: v34c(0x40) = CONST 
    0x34f: v34f = SHA3 v342(0x0), v34c(0x40)
    0x350: SSTORE v34f, v336_0
    0x24b8: v24b8(0x351) = CONST 
    0x24d8: JUMP v24b8(0x351)

    Begin block 0x351
    prev=[0x2e8, 0x337], succ=[0x368, 0x385]
    =================================
    0x352: v352 = CALLER 
    0x353: v353(0x0) = CONST 
    0x357: MSTORE v353(0x0), v352
    0x358: v358(0x20) = CONST 
    0x35c: MSTORE v358(0x20), v353(0x0)
    0x35d: v35d(0x40) = CONST 
    0x360: v360 = SHA3 v353(0x0), v35d(0x40)
    0x361: v361 = SLOAD v360
    0x362: v362 = GT v361, v353(0x0)
    0x363: v363 = ISZERO v362
    0x364: v364(0x385) = CONST 
    0x367: JUMPI v364(0x385), v363

    Begin block 0x368
    prev=[0x351], succ=[0x36f]
    =================================
    0x368: v368(0x36f) = CONST 
    0x36b: v36b(0x468) = CONST 
    0x36e: v36e_0 = CALLPRIVATE v36b(0x468), v368(0x36f)

    Begin block 0x36f
    prev=[0x368], succ=[0x375, 0x385]
    =================================
    0x370: v370 = ISZERO v36e_0
    0x371: v371(0x385) = CONST 
    0x374: JUMPI v371(0x385), v370

    Begin block 0x375
    prev=[0x36f], succ=[0x385]
    =================================
    0x375: v375 = CALLER 
    0x376: v376(0x0) = CONST 
    0x37a: MSTORE v376(0x0), v375
    0x37b: v37b(0x2) = CONST 
    0x37d: v37d(0x20) = CONST 
    0x37f: MSTORE v37d(0x20), v37b(0x2)
    0x380: v380(0x40) = CONST 
    0x383: v383 = SHA3 v376(0x0), v380(0x40)
    0x384: SSTORE v383, v376(0x0)
    0x2eb8: v2eb8(0x385) = CONST 
    0x2ed8: JUMP v2eb8(0x385)

    Begin block 0x385
    prev=[0x351, 0x36f, 0x375], succ=[0x3a5]
    =================================
    0x386: v386 = CALLER 
    0x387: v387(0x0) = CONST 
    0x38b: MSTORE v387(0x0), v386
    0x38c: v38c(0x20) = CONST 
    0x390: MSTORE v38c(0x20), v387(0x0)
    0x391: v391(0x40) = CONST 
    0x394: v394 = SHA3 v387(0x0), v391(0x40)
    0x395: v395 = SLOAD v394
    0x396: v396(0x3a5) = CONST 
    0x39a: v39a = CALLVALUE 
    0x39b: v39b(0xffffffff) = CONST 
    0x3a0: v3a0(0x80c) = CONST 
    0x3a3: v3a3(0x80c) = AND v3a0(0x80c), v39b(0xffffffff)
    0x3a4: v3a4_0 = CALLPRIVATE v3a3(0x80c), v39a, v395, v396(0x3a5)

    Begin block 0x3a5
    prev=[0x385], succ=[0xb07d]
    =================================
    0x3a6: v3a6 = CALLER 
    0x3a7: v3a7(0x0) = CONST 
    0x3ab: MSTORE v3a7(0x0), v3a6
    0x3ac: v3ac(0x20) = CONST 
    0x3b0: MSTORE v3ac(0x20), v3a7(0x0)
    0x3b1: v3b1(0x40) = CONST 
    0x3b5: v3b5 = SHA3 v3a7(0x0), v3b1(0x40)
    0x3b9: SSTORE v3b5, v3a4_0
    0x3ba: v3ba(0x1) = CONST 
    0x3bd: MSTORE v3ac(0x20), v3ba(0x1)
    0x3be: v3be = SHA3 v3a7(0x0), v3b1(0x40)
    0x3bf: v3bf = TIMESTAMP 
    0x3c1: SSTORE v3be, v3bf
    0x3c2: v3c2(0x7) = CONST 
    0x3c4: v3c4 = SLOAD v3c2(0x7)
    0x3c5: v3c5(0x1) = CONST 
    0x3c7: v3c7(0xa0) = CONST 
    0x3c9: v3c9(0x2) = CONST 
    0x3cb: v3cb(0x10000000000000000000000000000000000000000) = EXP v3c9(0x2), v3c7(0xa0)
    0x3cc: v3cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cb(0x10000000000000000000000000000000000000000), v3c5(0x1)
    0x3cd: v3cd = AND v3cc(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0x3ce: v3ce(0x8fc) = CONST 
    0x3d1: v3d1(0x3e6) = CONST 
    0x3d4: v3d4(0x64) = CONST 
    0x3d6: v3d6(0xb07d) = CONST 
    0x3d9: v3d9 = CALLVALUE 
    0x3da: v3da(0x5) = CONST 
    0x3dc: v3dc(0xffffffff) = CONST 
    0x3e1: v3e1(0x7bf) = CONST 
    0x3e4: v3e4(0x7bf) = AND v3e1(0x7bf), v3dc(0xffffffff)
    0x3e5: v3e5_0 = CALLPRIVATE v3e4(0x7bf), v3da(0x5), v3d9, v3d6(0xb07d)

    Begin block 0xb07d
    prev=[0x3a5], succ=[0x3e6]
    =================================
    0xb07f: vb07f(0xffffffff) = CONST 
    0xb084: vb084(0x7f5) = CONST 
    0xb087: vb087(0x7f5) = AND vb084(0x7f5), vb07f(0xffffffff)
    0xb088: vb088_0 = CALLPRIVATE vb087(0x7f5), v3d4(0x64), v3e5_0, v3d1(0x3e6)

    Begin block 0x3e6
    prev=[0xb07d], succ=[0x405, 0x40e]
    =================================
    0x3e7: v3e7(0x40) = CONST 
    0x3e9: v3e9 = MLOAD v3e7(0x40)
    0x3eb: v3eb = ISZERO vb088_0
    0x3ee: v3ee = MUL v3ce(0x8fc), v3eb
    0x3f0: v3f0(0x0) = CONST 
    0x3f8: v3f8 = CALL v3ee, v3cd, vb088_0, v3e9, v3f0(0x0), v3e9, v3f0(0x0)
    0x3fe: v3fe = ISZERO v3f8
    0x400: v400 = ISZERO v3fe
    0x401: v401(0x40e) = CONST 
    0x404: JUMPI v401(0x40e), v400

    Begin block 0x405
    prev=[0x3e6], succ=[]
    =================================
    0x405: v405 = RETURNDATASIZE 
    0x406: v406(0x0) = CONST 
    0x409: RETURNDATACOPY v406(0x0), v406(0x0), v405
    0x40a: v40a = RETURNDATASIZE 
    0x40b: v40b(0x0) = CONST 
    0x40d: REVERT v40b(0x0), v40a

    Begin block 0x40e
    prev=[0x3e6], succ=[]
    =================================
    0x410: v410(0x40) = CONST 
    0x413: v413 = MLOAD v410(0x40)
    0x414: v414 = CALLER 
    0x416: MSTORE v413, v414
    0x417: v417 = CALLVALUE 
    0x418: v418(0x20) = CONST 
    0x41b: v41b = ADD v413, v418(0x20)
    0x41c: MSTORE v41b, v417
    0x41e: v41e = MLOAD v410(0x40)
    0x41f: v41f(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e) = CONST 
    0x444: v444 = SUB v413, v41e
    0x447: v447 = ADD v410(0x40), v444
    0x449: LOG1 v41e, v447, v41f(0xd90d253a9de34d2fdd5a75ae49ea17fcb43af32fc8ea08cc6d2341991dd3872e)
    0x44c: RETURNPRIVATE v284arg1

}

function 0x44d(v44darg0, v44darg1) private {
    Begin block 0x44d
    prev=[], succ=[]
    =================================
    0x44e: v44e(0x1) = CONST 
    0x450: v450(0xa0) = CONST 
    0x452: v452(0x2) = CONST 
    0x454: v454(0x10000000000000000000000000000000000000000) = EXP v452(0x2), v450(0xa0)
    0x455: v455(0xffffffffffffffffffffffffffffffffffffffff) = SUB v454(0x10000000000000000000000000000000000000000), v44e(0x1)
    0x456: v456 = AND v455(0xffffffffffffffffffffffffffffffffffffffff), v44darg0
    0x457: v457(0x0) = CONST 
    0x45b: MSTORE v457(0x0), v456
    0x45c: v45c(0x3) = CONST 
    0x45e: v45e(0x20) = CONST 
    0x460: MSTORE v45e(0x20), v45c(0x3)
    0x461: v461(0x40) = CONST 
    0x464: v464 = SHA3 v457(0x0), v461(0x40)
    0x465: v465 = SLOAD v464
    0x467: RETURNPRIVATE v44darg1, v465

}

function 0x468(v468arg0) private {
    Begin block 0x468
    prev=[], succ=[0x481, 0x485]
    =================================
    0x469: v469 = CALLER 
    0x46a: v46a(0x0) = CONST 
    0x46e: MSTORE v46a(0x0), v469
    0x46f: v46f(0x1) = CONST 
    0x471: v471(0x20) = CONST 
    0x473: MSTORE v471(0x20), v46f(0x1)
    0x474: v474(0x40) = CONST 
    0x477: v477 = SHA3 v46a(0x0), v474(0x40)
    0x478: v478 = SLOAD v477
    0x47c: v47c = LT v46a(0x0), v478
    0x47d: v47d(0x485) = CONST 
    0x480: JUMPI v47d(0x485), v47c

    Begin block 0x481
    prev=[0x468], succ=[]
    =================================
    0x481: v481(0x0) = CONST 
    0x484: REVERT v481(0x0), v481(0x0)

    Begin block 0x485
    prev=[0x468], succ=[0x48e]
    =================================
    0x486: v486(0x48e) = CONST 
    0x489: v489 = CALLER 
    0x48a: v48a(0x701) = CONST 
    0x48d: v48d_0 = CALLPRIVATE v48a(0x701), v489, v486(0x48e)

    Begin block 0x48e
    prev=[0x485], succ=[0x49a, 0x546]
    =================================
    0x491: v491 = ADDRESS 
    0x492: v492 = BALANCE v491
    0x494: v494 = LT v48d_0, v492
    0x495: v495 = ISZERO v494
    0x496: v496(0x546) = CONST 
    0x499: JUMPI v496(0x546), v495

    Begin block 0x49a
    prev=[0x48e], succ=[0x4a3, 0xb0a8]
    =================================
    0x49a: v49a(0x0) = CONST 
    0x49d: v49d = GT v48d_0, v49a(0x0)
    0x49e: v49e = ISZERO v49d
    0x49f: v49f(0xb0a8) = CONST 
    0x4a2: JUMPI v49f(0xb0a8), v49e

    Begin block 0x4a3
    prev=[0x49a], succ=[0x4c2]
    =================================
    0x4a3: v4a3 = CALLER 
    0x4a4: v4a4(0x0) = CONST 
    0x4a8: MSTORE v4a4(0x0), v4a3
    0x4a9: v4a9(0x2) = CONST 
    0x4ab: v4ab(0x20) = CONST 
    0x4ad: MSTORE v4ab(0x20), v4a9(0x2)
    0x4ae: v4ae(0x40) = CONST 
    0x4b1: v4b1 = SHA3 v4a4(0x0), v4ae(0x40)
    0x4b2: v4b2 = SLOAD v4b1
    0x4b3: v4b3(0x4c2) = CONST 
    0x4b8: v4b8(0xffffffff) = CONST 
    0x4bd: v4bd(0x80c) = CONST 
    0x4c0: v4c0(0x80c) = AND v4bd(0x80c), v4b8(0xffffffff)
    0x4c1: v4c1_0 = CALLPRIVATE v4c0(0x80c), v48d_0, v4b2, v4b3(0x4c2)

    Begin block 0x4c2
    prev=[0x4a3], succ=[0x4f7, 0x500]
    =================================
    0x4c3: v4c3 = CALLER 
    0x4c4: v4c4(0x0) = CONST 
    0x4c8: MSTORE v4c4(0x0), v4c3
    0x4c9: v4c9(0x2) = CONST 
    0x4cb: v4cb(0x20) = CONST 
    0x4cd: MSTORE v4cb(0x20), v4c9(0x2)
    0x4ce: v4ce(0x40) = CONST 
    0x4d2: v4d2 = SHA3 v4c4(0x0), v4ce(0x40)
    0x4d6: SSTORE v4d2, v4c1_0
    0x4d8: v4d8 = MLOAD v4ce(0x40)
    0x4dc: v4dc = ISZERO v48d_0
    0x4dd: v4dd(0x8fc) = CONST 
    0x4e0: v4e0 = MUL v4dd(0x8fc), v4dc
    0x4ea: v4ea = CALL v4e0, v4c3, v48d_0, v4d8, v4c4(0x0), v4d8, v4c4(0x0)
    0x4f0: v4f0 = ISZERO v4ea
    0x4f2: v4f2 = ISZERO v4f0
    0x4f3: v4f3(0x500) = CONST 
    0x4f6: JUMPI v4f3(0x500), v4f2

    Begin block 0x4f7
    prev=[0x4c2], succ=[]
    =================================
    0x4f7: v4f7 = RETURNDATASIZE 
    0x4f8: v4f8(0x0) = CONST 
    0x4fb: RETURNDATACOPY v4f8(0x0), v4f8(0x0), v4f7
    0x4fc: v4fc = RETURNDATASIZE 
    0x4fd: v4fd(0x0) = CONST 
    0x4ff: REVERT v4fd(0x0), v4fc

    Begin block 0x500
    prev=[0x4c2], succ=[0x1501d]
    =================================
    0x502: v502(0x40) = CONST 
    0x505: v505 = MLOAD v502(0x40)
    0x506: v506 = CALLER 
    0x508: MSTORE v505, v506
    0x509: v509(0x20) = CONST 
    0x50c: v50c = ADD v505, v509(0x20)
    0x50f: MSTORE v50c, v48d_0
    0x511: v511 = MLOAD v502(0x40)
    0x512: v512(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x537: v537 = SUB v505, v511
    0x53a: v53a = ADD v502(0x40), v537
    0x53c: LOG1 v511, v53a, v512(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364)
    0x38b8: v38b8(0x1501d) = CONST 
    0x38d8: JUMP v38b8(0x1501d)

    Begin block 0x1501d
    prev=[0x500], succ=[0x150b0]
    =================================
    0x1501e: v1501e(0x1) = CONST 
    0x15022: v15022(0x150b0) = CONST 
    0x15025: JUMP v15022(0x150b0)

    Begin block 0x150b0
    prev=[0x1501d], succ=[]
    =================================
    0x150b3: RETURNPRIVATE v468arg0, v1501e(0x1)

    Begin block 0xb0a8
    prev=[0x49a], succ=[0x1508d]
    =================================
    0xb0a9: vb0a9(0x1) = CONST 
    0xb0ad: vb0ad(0x1508d) = CONST 
    0xb0b0: JUMP vb0ad(0x1508d)

    Begin block 0x1508d
    prev=[0xb0a8], succ=[]
    =================================
    0x15090: RETURNPRIVATE v468arg0, vb0a9(0x1)

    Begin block 0x546
    prev=[0x48e], succ=[0x14ffa]
    =================================
    0x547: v547(0x0) = CONST 
    0x42b8: v42b8(0x14ffa) = CONST 
    0x42d8: JUMP v42b8(0x14ffa)

    Begin block 0x14ffa
    prev=[0x546], succ=[]
    =================================
    0x14ffd: RETURNPRIVATE v468arg0, v547(0x0)

}

function 0x635(v635arg0) private {
    Begin block 0x635
    prev=[], succ=[0x640]
    =================================
    0x636: v636(0x0) = CONST 
    0x638: v638(0x640) = CONST 
    0x63b: v63b = CALLER 
    0x63c: v63c(0x44d) = CONST 
    0x63f: v63f_0 = CALLPRIVATE v63c(0x44d), v63b, v638(0x640)

    Begin block 0x640
    prev=[0x635], succ=[0x64d, 0xb0f3]
    =================================
    0x641: v641(0x5) = CONST 
    0x643: v643 = SLOAD v641(0x5)
    0x648: v648 = LT v63f_0, v643
    0x649: v649(0xb0f3) = CONST 
    0x64c: JUMPI v649(0xb0f3), v648

    Begin block 0x64d
    prev=[0x640], succ=[0x656, 0xb115]
    =================================
    0x64d: v64d = ADDRESS 
    0x64e: v64e = BALANCE v64d
    0x650: v650 = LT v63f_0, v64e
    0x651: v651 = ISZERO v650
    0x652: v652(0xb115) = CONST 
    0x655: JUMPI v652(0xb115), v651

    Begin block 0x656
    prev=[0x64d], succ=[0x687, 0x690]
    =================================
    0x656: v656 = CALLER 
    0x657: v657(0x0) = CONST 
    0x65b: MSTORE v657(0x0), v656
    0x65c: v65c(0x3) = CONST 
    0x65e: v65e(0x20) = CONST 
    0x660: MSTORE v65e(0x20), v65c(0x3)
    0x661: v661(0x40) = CONST 
    0x665: v665 = SHA3 v657(0x0), v661(0x40)
    0x668: SSTORE v665, v657(0x0)
    0x669: v669 = MLOAD v661(0x40)
    0x66b: v66b = ISZERO v63f_0
    0x66c: v66c(0x8fc) = CONST 
    0x66f: v66f = MUL v66c(0x8fc), v66b
    0x67a: v67a = CALL v66f, v656, v63f_0, v669, v657(0x0), v669, v657(0x0)
    0x680: v680 = ISZERO v67a
    0x682: v682 = ISZERO v680
    0x683: v683(0x690) = CONST 
    0x686: JUMPI v683(0x690), v682

    Begin block 0x687
    prev=[0x656], succ=[]
    =================================
    0x687: v687 = RETURNDATASIZE 
    0x688: v688(0x0) = CONST 
    0x68b: RETURNDATACOPY v688(0x0), v688(0x0), v687
    0x68c: v68c = RETURNDATASIZE 
    0x68d: v68d(0x0) = CONST 
    0x68f: REVERT v68d(0x0), v68c

    Begin block 0x690
    prev=[0x656], succ=[0x15045]
    =================================
    0x692: v692(0x40) = CONST 
    0x695: v695 = MLOAD v692(0x40)
    0x696: v696 = CALLER 
    0x698: MSTORE v695, v696
    0x699: v699(0x20) = CONST 
    0x69c: v69c = ADD v695, v699(0x20)
    0x69f: MSTORE v69c, v63f_0
    0x6a1: v6a1 = MLOAD v692(0x40)
    0x6a2: v6a2(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8) = CONST 
    0x6c7: v6c7 = SUB v695, v6a1
    0x6ca: v6ca = ADD v692(0x40), v6c7
    0x6cc: LOG1 v6a1, v6ca, v6a2(0x4cc4e2a1284006914465e82a99bce908c3ad5b5d4b08fbef40faf68169cee2a8)
    0x4cb8: v4cb8(0x15045) = CONST 
    0x4cd8: JUMP v4cb8(0x15045)

    Begin block 0x15045
    prev=[0x690], succ=[]
    =================================
    0x15047: RETURNPRIVATE v635arg0

    Begin block 0xb115
    prev=[0x64d], succ=[]
    =================================
    0xb117: RETURNPRIVATE v635arg0

    Begin block 0xb0f3
    prev=[0x640], succ=[]
    =================================
    0xb0f5: RETURNPRIVATE v635arg0

}

function 0x6eb(v6ebarg0) private {
    Begin block 0x6eb
    prev=[], succ=[0x6f6]
    =================================
    0x6ec: v6ec(0x0) = CONST 
    0x6ee: v6ee(0x6f6) = CONST 
    0x6f1: v6f1 = CALLER 
    0x6f2: v6f2(0x701) = CONST 
    0x6f5: v6f5_0 = CALLPRIVATE v6f2(0x701), v6f1, v6ee(0x6f6)

    Begin block 0x6f6
    prev=[0x6eb], succ=[]
    =================================
    0x6fa: RETURNPRIVATE v6ebarg0, v6f5_0

}

function 0x701(v701arg0, v701arg1) private {
    Begin block 0x701
    prev=[], succ=[0xb137]
    =================================
    0x702: v702(0x1) = CONST 
    0x704: v704(0xa0) = CONST 
    0x706: v706(0x2) = CONST 
    0x708: v708(0x10000000000000000000000000000000000000000) = EXP v706(0x2), v704(0xa0)
    0x709: v709(0xffffffffffffffffffffffffffffffffffffffff) = SUB v708(0x10000000000000000000000000000000000000000), v702(0x1)
    0x70b: v70b = AND v701arg0, v709(0xffffffffffffffffffffffffffffffffffffffff)
    0x70c: v70c(0x0) = CONST 
    0x710: MSTORE v70c(0x0), v70b
    0x711: v711(0x1) = CONST 
    0x713: v713(0x20) = CONST 
    0x715: MSTORE v713(0x20), v711(0x1)
    0x716: v716(0x40) = CONST 
    0x719: v719 = SHA3 v70c(0x0), v716(0x40)
    0x71a: v71a = SLOAD v719
    0x723: v723(0x73a) = CONST 
    0x727: v727(0x3c) = CONST 
    0x72a: v72a(0xb137) = CONST 
    0x72e: v72e = TIMESTAMP 
    0x730: v730(0xffffffff) = CONST 
    0x735: v735(0x81b) = CONST 
    0x738: v738(0x81b) = AND v735(0x81b), v730(0xffffffff)
    0x739: v739_0 = CALLPRIVATE v738(0x81b), v71a, v72e, v72a(0xb137)

    Begin block 0xb137
    prev=[0x701], succ=[0x73a]
    =================================
    0xb139: vb139(0xffffffff) = CONST 
    0xb13e: vb13e(0x7f5) = CONST 
    0xb141: vb141(0x7f5) = AND vb13e(0x7f5), vb139(0xffffffff)
    0xb142: vb142_0 = CALLPRIVATE vb141(0x7f5), v727(0x3c), v739_0, v723(0x73a)

    Begin block 0x73a
    prev=[0xb137], succ=[0xb162]
    =================================
    0x73b: v73b(0x4) = CONST 
    0x73d: v73d = SLOAD v73b(0x4)
    0x73e: v73e(0x1) = CONST 
    0x740: v740(0xa0) = CONST 
    0x742: v742(0x2) = CONST 
    0x744: v744(0x10000000000000000000000000000000000000000) = EXP v742(0x2), v740(0xa0)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = SUB v744(0x10000000000000000000000000000000000000000), v73e(0x1)
    0x747: v747 = AND v701arg0, v745(0xffffffffffffffffffffffffffffffffffffffff)
    0x748: v748(0x0) = CONST 
    0x74c: MSTORE v748(0x0), v747
    0x74d: v74d(0x20) = CONST 
    0x751: MSTORE v74d(0x20), v748(0x0)
    0x752: v752(0x40) = CONST 
    0x755: v755 = SHA3 v748(0x0), v752(0x40)
    0x756: v756 = SLOAD v755
    0x75a: v75a(0x770) = CONST 
    0x75e: v75e(0x64) = CONST 
    0x761: v761(0xb162) = CONST 
    0x766: v766(0xffffffff) = CONST 
    0x76b: v76b(0x7bf) = CONST 
    0x76e: v76e(0x7bf) = AND v76b(0x7bf), v766(0xffffffff)
    0x76f: v76f_0 = CALLPRIVATE v76e(0x7bf), v73d, v756, v761(0xb162)

    Begin block 0xb162
    prev=[0x73a], succ=[0x770]
    =================================
    0xb164: vb164(0xffffffff) = CONST 
    0xb169: vb169(0x7f5) = CONST 
    0xb16c: vb16c(0x7f5) = AND vb169(0x7f5), vb164(0xffffffff)
    0xb16d: vb16d_0 = CALLPRIVATE vb16c(0x7f5), v75e(0x64), v76f_0, v75a(0x770)

    Begin block 0x770
    prev=[0xb162], succ=[0xb18d]
    =================================
    0x773: v773(0x788) = CONST 
    0x776: v776(0x5a0) = CONST 
    0x779: v779(0xb18d) = CONST 
    0x77e: v77e(0xffffffff) = CONST 
    0x783: v783(0x7bf) = CONST 
    0x786: v786(0x7bf) = AND v783(0x7bf), v77e(0xffffffff)
    0x787: v787_0 = CALLPRIVATE v786(0x7bf), vb142_0, vb16d_0, v779(0xb18d)

    Begin block 0xb18d
    prev=[0x770], succ=[0x788]
    =================================
    0xb18f: vb18f(0xffffffff) = CONST 
    0xb194: vb194(0x7f5) = CONST 
    0xb197: vb197(0x7f5) = AND vb194(0x7f5), vb18f(0xffffffff)
    0xb198: vb198_0 = CALLPRIVATE vb197(0x7f5), v776(0x5a0), v787_0, v773(0x788)

    Begin block 0x788
    prev=[0xb18d], succ=[0x7b5]
    =================================
    0x789: v789(0x1) = CONST 
    0x78b: v78b(0xa0) = CONST 
    0x78d: v78d(0x2) = CONST 
    0x78f: v78f(0x10000000000000000000000000000000000000000) = EXP v78d(0x2), v78b(0xa0)
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78f(0x10000000000000000000000000000000000000000), v789(0x1)
    0x792: v792 = AND v701arg0, v790(0xffffffffffffffffffffffffffffffffffffffff)
    0x793: v793(0x0) = CONST 
    0x797: MSTORE v793(0x0), v792
    0x798: v798(0x2) = CONST 
    0x79a: v79a(0x20) = CONST 
    0x79c: MSTORE v79a(0x20), v798(0x2)
    0x79d: v79d(0x40) = CONST 
    0x7a0: v7a0 = SHA3 v793(0x0), v79d(0x40)
    0x7a1: v7a1 = SLOAD v7a0
    0x7a5: v7a5(0x7b5) = CONST 
    0x7ab: v7ab(0xffffffff) = CONST 
    0x7b0: v7b0(0x81b) = CONST 
    0x7b3: v7b3(0x81b) = AND v7b0(0x81b), v7ab(0xffffffff)
    0x7b4: v7b4_0 = CALLPRIVATE v7b3(0x81b), v7a1, vb198_0, v7a5(0x7b5)

    Begin block 0x7b5
    prev=[0x788], succ=[]
    =================================
    0x7be: RETURNPRIVATE v701arg1, v7b4_0

}

function 0x7bf(v7bfarg0, v7bfarg1, v7bfarg2) private {
    Begin block 0x7bf
    prev=[], succ=[0x7ca, 0x7d2]
    =================================
    0x7c0: v7c0(0x0) = CONST 
    0x7c4: v7c4 = ISZERO v7bfarg1
    0x7c5: v7c5 = ISZERO v7c4
    0x7c6: v7c6(0x7d2) = CONST 
    0x7c9: JUMPI v7c6(0x7d2), v7c5

    Begin block 0x7ca
    prev=[0x7bf], succ=[0xb1b8]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7ce: v7ce(0xb1b8) = CONST 
    0x7d1: JUMP v7ce(0xb1b8)

    Begin block 0xb1b8
    prev=[0x7ca], succ=[]
    =================================
    0xb1be: RETURNPRIVATE v7bfarg2, v7ca(0x0)

    Begin block 0x7d2
    prev=[0x7bf], succ=[0x7e1, 0x7e2]
    =================================
    0x7d6: v7d6 = MUL v7bfarg0, v7bfarg1
    0x7db: v7db = ISZERO v7bfarg1
    0x7dc: v7dc = ISZERO v7db
    0x7dd: v7dd(0x7e2) = CONST 
    0x7e0: JUMPI v7dd(0x7e2), v7dc

    Begin block 0x7e1
    prev=[0x7d2], succ=[]
    =================================
    0x7e1: THROW 

    Begin block 0x7e2
    prev=[0x7d2], succ=[0x7e9, 0xb1de]
    =================================
    0x7e3: v7e3 = DIV v7d6, v7bfarg1
    0x7e4: v7e4 = EQ v7e3, v7bfarg0
    0x7e5: v7e5(0xb1de) = CONST 
    0x7e8: JUMPI v7e5(0xb1de), v7e4

    Begin block 0x7e9
    prev=[0x7e2], succ=[]
    =================================
    0x7e9: THROW 

    Begin block 0xb1de
    prev=[0x7e2], succ=[0x150f9]
    =================================
    0x100ac: v100ac(0x150f9) = CONST 
    0x100cc: JUMP v100ac(0x150f9)

    Begin block 0x150f9
    prev=[0xb1de], succ=[]
    =================================
    0x150ff: RETURNPRIVATE v7bfarg2, v7d6

}

function 0x7f5(v7f5arg0, v7f5arg1, v7f5arg2) private {
    Begin block 0x7f5
    prev=[], succ=[0x802, 0x803]
    =================================
    0x7f6: v7f6(0x0) = CONST 
    0x7fc: v7fc = ISZERO v7f5arg0
    0x7fd: v7fd = ISZERO v7fc
    0x7fe: v7fe(0x803) = CONST 
    0x801: JUMPI v7fe(0x803), v7fd

    Begin block 0x802
    prev=[0x7f5], succ=[]
    =================================
    0x802: THROW 

    Begin block 0x803
    prev=[0x7f5], succ=[]
    =================================
    0x804: v804 = DIV v7f5arg1, v7f5arg0
    0x80b: RETURNPRIVATE v7f5arg2, v804

}

function 0x80c(v80carg0, v80carg1, v80carg2) private {
    Begin block 0x80c
    prev=[], succ=[0x81a, 0x100ec]
    =================================
    0x80d: v80d(0x0) = CONST 
    0x811: v811 = ADD v80carg0, v80carg1
    0x814: v814 = LT v811, v80carg1
    0x815: v815 = ISZERO v814
    0x816: v816(0x100ec) = CONST 
    0x819: JUMPI v816(0x100ec), v815

    Begin block 0x81a
    prev=[0x80c], succ=[]
    =================================
    0x81a: THROW 

    Begin block 0x100ec
    prev=[0x80c], succ=[0x150d3]
    =================================
    0x14fba: v14fba(0x150d3) = CONST 
    0x14fda: JUMP v14fba(0x150d3)

    Begin block 0x150d3
    prev=[0x100ec], succ=[]
    =================================
    0x150d9: RETURNPRIVATE v80carg2, v811

}

function 0x81b(v81barg0, v81barg1, v81barg2) private {
    Begin block 0x81b
    prev=[], succ=[0x826, 0x827]
    =================================
    0x81c: v81c(0x0) = CONST 
    0x820: v820 = GT v81barg0, v81barg1
    0x821: v821 = ISZERO v820
    0x822: v822(0x827) = CONST 
    0x825: JUMPI v822(0x827), v821

    Begin block 0x826
    prev=[0x81b], succ=[]
    =================================
    0x826: THROW 

    Begin block 0x827
    prev=[0x81b], succ=[]
    =================================
    0x82a: v82a = SUB v81barg1, v81barg0
    0x82c: RETURNPRIVATE v81barg2, v82a

}

function fallback()() public {
    Begin block 0xcf
    prev=[], succ=[0xadd0]
    =================================
    0xd0: vd0(0xadd0) = CONST 
    0xd3: vd3(0x0) = CONST 
    0xd5: vd5(0x284) = CONST 
    0xd8: CALLPRIVATE vd5(0x284), vd3(0x0), vd0(0xadd0)

    Begin block 0xadd0
    prev=[0xcf], succ=[]
    =================================
    0xadd1: STOP 

}

function checkReferral(address)() public {
    Begin block 0xdb
    prev=[], succ=[0xe3, 0xe7]
    =================================
    0xdc: vdc = CALLVALUE 
    0xde: vde = ISZERO vdc
    0xdf: vdf(0xe7) = CONST 
    0xe2: JUMPI vdf(0xe7), vde

    Begin block 0xe3
    prev=[0xdb], succ=[]
    =================================
    0xe3: ve3(0x0) = CONST 
    0xe6: REVERT ve3(0x0), ve3(0x0)

    Begin block 0xe7
    prev=[0xdb], succ=[0xadf1]
    =================================
    0xe9: ve9(0xadf1) = CONST 
    0xec: vec(0x1) = CONST 
    0xee: vee(0xa0) = CONST 
    0xf0: vf0(0x2) = CONST 
    0xf2: vf2(0x10000000000000000000000000000000000000000) = EXP vf0(0x2), vee(0xa0)
    0xf3: vf3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2(0x10000000000000000000000000000000000000000), vec(0x1)
    0xf4: vf4(0x4) = CONST 
    0xf6: vf6 = CALLDATALOAD vf4(0x4)
    0xf7: vf7 = AND vf6, vf3(0xffffffffffffffffffffffffffffffffffffffff)
    0xf8: vf8(0x44d) = CONST 
    0xfb: vfb_0 = CALLPRIVATE vf8(0x44d), vf7, ve9(0xadf1)

    Begin block 0xadf1
    prev=[0xe7], succ=[]
    =================================
    0xadf2: vadf2(0x40) = CONST 
    0xadf5: vadf5 = MLOAD vadf2(0x40)
    0xadf8: MSTORE vadf5, vfb_0
    0xadf9: vadf9 = MLOAD vadf2(0x40)
    0xadfd: vadfd = SUB vadf5, vadf9
    0xadfe: vadfe(0x20) = CONST 
    0xae00: vae00 = ADD vadfe(0x20), vadfd
    0xae02: RETURN vadf9, vae00

}

