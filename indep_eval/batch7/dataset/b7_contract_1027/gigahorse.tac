// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1027
// Public functions (22):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeFundsWallet(address)  [0x7d6f0d5f]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   fundsWallet()  [0x2194f3a2]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   lockBalance(uint256,uint256)  [0x191723ed]
//   lockedBalanceOf(address)  [0x59355736]
//   lockedSupply()  [0xca5c7b91]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   releaseLockedBalance()  [0x323661f6]
//   releaseTimeOf(address)  [0x286c241a]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferMultiple(address[],uint256[],uint256)  [0xa201ed8b]
//   transferdata(address,uint256,bytes)  [0x8f5ab3ab]
// Storage (11 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => struct_605)   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (9):
//   approve(address,uint256) guarded by 0xa
//   changeFundsWallet(address) guarded by stor0x7_0_19 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0xa
//   fallback() guarded by CONSTANT_0x0
//   lockBalance(uint256,uint256) guarded by 0x2
//   lockBalance(uint256,uint256) guarded by 0x9
//   lockBalance(uint256,uint256) guarded by CONSTANT_0x0
//   releaseLockedBalance() guarded by 0x2
//   releaseLockedBalance() guarded by CONSTANT_0x0
//   transfer(address,uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by 0xa
//   transferMultiple(address[],uint256[],uint256) guarded by 0x9
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x7df9c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7039c: v7039c(0x7df9c) = CONST 
    0x703bc: JUMPI v7039c(0x7df9c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x7e99c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x70d9c: v70d9c(0x7e99c) = CONST 
    0x70dbc: JUMPI v70d9c(0x7e99c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x7f39c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x7179c: v7179c(0x7f39c) = CONST 
    0x717bc: JUMPI v7179c(0x7f39c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x7fd9c]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x7219c: v7219c(0x7fd9c) = CONST 
    0x721bc: JUMPI v7219c(0x7fd9c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x8079c]
    =================================
    0x58: v58(0x191723ed) = CONST 
    0x5d: v5d = EQ v58(0x191723ed), v35
    0x72b9c: v72b9c(0x8079c) = CONST 
    0x72bbc: JUMPI v72b9c(0x8079c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x8119c]
    =================================
    0x63: v63(0x2194f3a2) = CONST 
    0x68: v68 = EQ v63(0x2194f3a2), v35
    0x7359c: v7359c(0x8119c) = CONST 
    0x735bc: JUMPI v7359c(0x8119c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x81b9c]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x73f9c: v73f9c(0x81b9c) = CONST 
    0x73fbc: JUMPI v73f9c(0x81b9c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x8259c]
    =================================
    0x79: v79(0x286c241a) = CONST 
    0x7e: v7e = EQ v79(0x286c241a), v35
    0x7499c: v7499c(0x8259c) = CONST 
    0x749bc: JUMPI v7499c(0x8259c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x82f9c]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0x7539c: v7539c(0x82f9c) = CONST 
    0x753bc: JUMPI v7539c(0x82f9c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x8399c]
    =================================
    0x8f: v8f(0x323661f6) = CONST 
    0x94: v94 = EQ v8f(0x323661f6), v35
    0x75d9c: v75d9c(0x8399c) = CONST 
    0x75dbc: JUMPI v75d9c(0x8399c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x8439c]
    =================================
    0x9a: v9a(0x59355736) = CONST 
    0x9f: v9f = EQ v9a(0x59355736), v35
    0x7679c: v7679c(0x8439c) = CONST 
    0x767bc: JUMPI v7679c(0x8439c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x84d9c]
    =================================
    0xa5: va5(0x66188463) = CONST 
    0xaa: vaa = EQ va5(0x66188463), v35
    0x7719c: v7719c(0x84d9c) = CONST 
    0x771bc: JUMPI v7719c(0x84d9c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x8579c]
    =================================
    0xb0: vb0(0x70a08231) = CONST 
    0xb5: vb5 = EQ vb0(0x70a08231), v35
    0x77b9c: v77b9c(0x8579c) = CONST 
    0x77bbc: JUMPI v77b9c(0x8579c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x8619c]
    =================================
    0xbb: vbb(0x7d6f0d5f) = CONST 
    0xc0: vc0 = EQ vbb(0x7d6f0d5f), v35
    0x7859c: v7859c(0x8619c) = CONST 
    0x785bc: JUMPI v7859c(0x8619c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x86b9c]
    =================================
    0xc6: vc6(0x8da5cb5b) = CONST 
    0xcb: vcb = EQ vc6(0x8da5cb5b), v35
    0x78f9c: v78f9c(0x86b9c) = CONST 
    0x78fbc: JUMPI v78f9c(0x86b9c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x8759c]
    =================================
    0xd1: vd1(0x8f5ab3ab) = CONST 
    0xd6: vd6 = EQ vd1(0x8f5ab3ab), v35
    0x7999c: v7999c(0x8759c) = CONST 
    0x799bc: JUMPI v7999c(0x8759c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x87f9c]
    =================================
    0xdc: vdc(0x95d89b41) = CONST 
    0xe1: ve1 = EQ vdc(0x95d89b41), v35
    0x7a39c: v7a39c(0x87f9c) = CONST 
    0x7a3bc: JUMPI v7a39c(0x87f9c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x8899c]
    =================================
    0xe7: ve7(0xa201ed8b) = CONST 
    0xec: vec = EQ ve7(0xa201ed8b), v35
    0x7ad9c: v7ad9c(0x8899c) = CONST 
    0x7adbc: JUMPI v7ad9c(0x8899c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x8939c]
    =================================
    0xf2: vf2(0xa9059cbb) = CONST 
    0xf7: vf7 = EQ vf2(0xa9059cbb), v35
    0x7b79c: v7b79c(0x8939c) = CONST 
    0x7b7bc: JUMPI v7b79c(0x8939c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x89d9c]
    =================================
    0xfd: vfd(0xca5c7b91) = CONST 
    0x102: v102 = EQ vfd(0xca5c7b91), v35
    0x7c19c: v7c19c(0x89d9c) = CONST 
    0x7c1bc: JUMPI v7c19c(0x89d9c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x8a79c]
    =================================
    0x108: v108(0xd73dd623) = CONST 
    0x10d: v10d = EQ v108(0xd73dd623), v35
    0x7cb9c: v7cb9c(0x8a79c) = CONST 
    0x7cbbc: JUMPI v7cb9c(0x8a79c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x7df9c, 0x8b19c]
    =================================
    0x113: v113(0xdd62ed3e) = CONST 
    0x118: v118 = EQ v113(0xdd62ed3e), v35
    0x7d59c: v7d59c(0x8b19c) = CONST 
    0x7d5bc: JUMPI v7d59c(0x8b19c), v118

    Begin block 0x7df9c
    prev=[0x0, 0x112], succ=[]
    =================================
    0x7dfbc: v7dfbc(0x11d) = CONST 
    0x7dfdc: CALLPRIVATE v7dfbc(0x11d)

    Begin block 0x8b19c
    prev=[0x112], succ=[]
    =================================
    0x8b1bc: v8b1bc(0x8a2) = CONST 
    0x8b1dc: CALLPRIVATE v8b1bc(0x8a2)

    Begin block 0x8a79c
    prev=[0x107], succ=[]
    =================================
    0x8a7bc: v8a7bc(0x83d) = CONST 
    0x8a7dc: CALLPRIVATE v8a7bc(0x83d)

    Begin block 0x89d9c
    prev=[0xfc], succ=[]
    =================================
    0x89dbc: v89dbc(0x812) = CONST 
    0x89ddc: CALLPRIVATE v89dbc(0x812)

    Begin block 0x8939c
    prev=[0xf1], succ=[]
    =================================
    0x893bc: v893bc(0x7ad) = CONST 
    0x893dc: CALLPRIVATE v893bc(0x7ad)

    Begin block 0x8899c
    prev=[0xe6], succ=[]
    =================================
    0x889bc: v889bc(0x6ef) = CONST 
    0x889dc: CALLPRIVATE v889bc(0x6ef)

    Begin block 0x87f9c
    prev=[0xdb], succ=[]
    =================================
    0x87fbc: v87fbc(0x65f) = CONST 
    0x87fdc: CALLPRIVATE v87fbc(0x65f)

    Begin block 0x8759c
    prev=[0xd0], succ=[]
    =================================
    0x875bc: v875bc(0x5d9) = CONST 
    0x875dc: CALLPRIVATE v875bc(0x5d9)

    Begin block 0x86b9c
    prev=[0xc5], succ=[]
    =================================
    0x86bbc: v86bbc(0x582) = CONST 
    0x86bdc: CALLPRIVATE v86bbc(0x582)

    Begin block 0x8619c
    prev=[0xba], succ=[]
    =================================
    0x861bc: v861bc(0x53f) = CONST 
    0x861dc: CALLPRIVATE v861bc(0x53f)

    Begin block 0x8579c
    prev=[0xaf], succ=[]
    =================================
    0x857bc: v857bc(0x4e8) = CONST 
    0x857dc: CALLPRIVATE v857bc(0x4e8)

    Begin block 0x84d9c
    prev=[0xa4], succ=[]
    =================================
    0x84dbc: v84dbc(0x483) = CONST 
    0x84ddc: CALLPRIVATE v84dbc(0x483)

    Begin block 0x8439c
    prev=[0x99], succ=[]
    =================================
    0x843bc: v843bc(0x42c) = CONST 
    0x843dc: CALLPRIVATE v843bc(0x42c)

    Begin block 0x8399c
    prev=[0x8e], succ=[]
    =================================
    0x839bc: v839bc(0x415) = CONST 
    0x839dc: CALLPRIVATE v839bc(0x415)

    Begin block 0x82f9c
    prev=[0x83], succ=[]
    =================================
    0x82fbc: v82fbc(0x3e4) = CONST 
    0x82fdc: CALLPRIVATE v82fbc(0x3e4)

    Begin block 0x8259c
    prev=[0x78], succ=[]
    =================================
    0x825bc: v825bc(0x38d) = CONST 
    0x825dc: CALLPRIVATE v825bc(0x38d)

    Begin block 0x81b9c
    prev=[0x6d], succ=[]
    =================================
    0x81bbc: v81bbc(0x308) = CONST 
    0x81bdc: CALLPRIVATE v81bbc(0x308)

    Begin block 0x8119c
    prev=[0x62], succ=[]
    =================================
    0x811bc: v811bc(0x2b1) = CONST 
    0x811dc: CALLPRIVATE v811bc(0x2b1)

    Begin block 0x8079c
    prev=[0x57], succ=[]
    =================================
    0x807bc: v807bc(0x27a) = CONST 
    0x807dc: CALLPRIVATE v807bc(0x27a)

    Begin block 0x7fd9c
    prev=[0x4c], succ=[]
    =================================
    0x7fdbc: v7fdbc(0x24f) = CONST 
    0x7fddc: CALLPRIVATE v7fdbc(0x24f)

    Begin block 0x7f39c
    prev=[0x41], succ=[]
    =================================
    0x7f3bc: v7f3bc(0x1ea) = CONST 
    0x7f3dc: CALLPRIVATE v7f3bc(0x1ea)

    Begin block 0x7e99c
    prev=[0xd], succ=[]
    =================================
    0x7e9bc: v7e9bc(0x15a) = CONST 
    0x7e9dc: CALLPRIVATE v7e9bc(0x15a)

}

function fallback()() public {
    Begin block 0x11d
    prev=[], succ=[0x154, 0x158]
    =================================
    0x11e: v11e(0x0) = CONST 
    0x120: v120(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135: v135(0x0) = AND v120(0xffffffffffffffffffffffffffffffffffffffff), v11e(0x0)
    0x136: v136 = CALLER 
    0x137: v137(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c: v14c = AND v137(0xffffffffffffffffffffffffffffffffffffffff), v136
    0x14d: v14d = EQ v14c, v135(0x0)
    0x14e: v14e = ISZERO v14d
    0x14f: v14f = ISZERO v14e
    0x150: v150(0x158) = CONST 
    0x153: JUMPI v150(0x158), v14f

    Begin block 0x154
    prev=[0x11d], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

    Begin block 0x158
    prev=[0x11d], succ=[]
    =================================
    0x159: STOP 

}

function 0x1466(v1466arg0, v1466arg1) private {
    Begin block 0x1466
    prev=[], succ=[]
    =================================
    0x1467: v1467(0x0) = CONST 
    0x1469: v1469(0x2) = CONST 
    0x146b: v146b(0x0) = CONST 
    0x146e: v146e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1483: v1483 = AND v146e(0xffffffffffffffffffffffffffffffffffffffff), v1466arg0
    0x1484: v1484(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1499: v1499 = AND v1484(0xffffffffffffffffffffffffffffffffffffffff), v1483
    0x149b: MSTORE v146b(0x0), v1499
    0x149c: v149c(0x20) = CONST 
    0x149e: v149e(0x20) = ADD v149c(0x20), v146b(0x0)
    0x14a1: MSTORE v149e(0x20), v1469(0x2)
    0x14a2: v14a2(0x20) = CONST 
    0x14a4: v14a4(0x40) = ADD v14a2(0x20), v149e(0x20)
    0x14a5: v14a5(0x0) = CONST 
    0x14a7: v14a7 = SHA3 v14a5(0x0), v14a4(0x40)
    0x14a8: v14a8(0x4) = CONST 
    0x14aa: v14aa = ADD v14a8(0x4), v14a7
    0x14ab: v14ab = SLOAD v14aa
    0x14b1: RETURNPRIVATE v1466arg1, v14ab

}

function name()() public {
    Begin block 0x15a
    prev=[], succ=[0x162, 0x166]
    =================================
    0x15b: v15b = CALLVALUE 
    0x15d: v15d = ISZERO v15b
    0x15e: v15e(0x166) = CONST 
    0x161: JUMPI v15e(0x166), v15d

    Begin block 0x162
    prev=[0x15a], succ=[]
    =================================
    0x162: v162(0x0) = CONST 
    0x165: REVERT v162(0x0), v162(0x0)

    Begin block 0x166
    prev=[0x15a], succ=[0x16f]
    =================================
    0x168: v168(0x16f) = CONST 
    0x16b: v16b(0x919) = CONST 
    0x16e: v16e_0 = CALLPRIVATE v16b(0x919), v168(0x16f)

    Begin block 0x16f
    prev=[0x166], succ=[0x194]
    =================================
    0x170: v170(0x40) = CONST 
    0x172: v172 = MLOAD v170(0x40)
    0x175: v175(0x20) = CONST 
    0x177: v177 = ADD v175(0x20), v172
    0x17a: v17a = SUB v177, v172
    0x17c: MSTORE v172, v17a
    0x180: v180 = MLOAD v16e_0
    0x182: MSTORE v177, v180
    0x183: v183(0x20) = CONST 
    0x185: v185 = ADD v183(0x20), v177
    0x189: v189 = MLOAD v16e_0
    0x18b: v18b(0x20) = CONST 
    0x18d: v18d = ADD v18b(0x20), v16e_0
    0x192: v192(0x0) = CONST 
    0x5844: v5844(0x194) = CONST 
    0x5864: JUMP v5844(0x194)

    Begin block 0x194
    prev=[0x16f, 0x19d], succ=[0x19d, 0x1af]
    =================================
    0x194_0x0: v194_0 = PHI v192(0x0), v1a8
    0x197: v197 = LT v194_0, v189
    0x198: v198 = ISZERO v197
    0x199: v199(0x1af) = CONST 
    0x19c: JUMPI v199(0x1af), v198

    Begin block 0x19d
    prev=[0x194], succ=[0x194]
    =================================
    0x19d_0x0: v19d_0 = PHI v192(0x0), v1a8
    0x19f: v19f = ADD v18d, v19d_0
    0x1a0: v1a0 = MLOAD v19f
    0x1a3: v1a3 = ADD v185, v19d_0
    0x1a4: MSTORE v1a3, v1a0
    0x1a5: v1a5(0x20) = CONST 
    0x1a8: v1a8 = ADD v19d_0, v1a5(0x20)
    0x1ab: v1ab(0x194) = CONST 
    0x1ae: JUMP v1ab(0x194)

    Begin block 0x1af
    prev=[0x194], succ=[0x1c3, 0x1dc]
    =================================
    0x1b8: v1b8 = ADD v189, v185
    0x1ba: v1ba(0x1f) = CONST 
    0x1bc: v1bc = AND v1ba(0x1f), v189
    0x1be: v1be = ISZERO v1bc
    0x1bf: v1bf(0x1dc) = CONST 
    0x1c2: JUMPI v1bf(0x1dc), v1be

    Begin block 0x1c3
    prev=[0x1af], succ=[0x1dc]
    =================================
    0x1c5: v1c5 = SUB v1b8, v1bc
    0x1c7: v1c7 = MLOAD v1c5
    0x1c8: v1c8(0x1) = CONST 
    0x1cb: v1cb(0x20) = CONST 
    0x1cd: v1cd = SUB v1cb(0x20), v1bc
    0x1ce: v1ce(0x100) = CONST 
    0x1d1: v1d1 = EXP v1ce(0x100), v1cd
    0x1d2: v1d2 = SUB v1d1, v1c8(0x1)
    0x1d3: v1d3 = NOT v1d2
    0x1d4: v1d4 = AND v1d3, v1c7
    0x1d6: MSTORE v1c5, v1d4
    0x1d7: v1d7(0x20) = CONST 
    0x1d9: v1d9 = ADD v1d7(0x20), v1c5
    0x6244: v6244(0x1dc) = CONST 
    0x6264: JUMP v6244(0x1dc)

    Begin block 0x1dc
    prev=[0x1af, 0x1c3], succ=[]
    =================================
    0x1dc_0x1: v1dc_1 = PHI v1b8, v1d9
    0x1e2: v1e2(0x40) = CONST 
    0x1e4: v1e4 = MLOAD v1e2(0x40)
    0x1e7: v1e7 = SUB v1dc_1, v1e4
    0x1e9: RETURN v1e4, v1e7

}

function 0x168a(v168aarg0, v168aarg1) private {
    Begin block 0x168a
    prev=[], succ=[]
    =================================
    0x168b: v168b(0x0) = CONST 
    0x168d: v168d(0x2) = CONST 
    0x168f: v168f(0x0) = CONST 
    0x1692: v1692(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a7: v16a7 = AND v1692(0xffffffffffffffffffffffffffffffffffffffff), v168aarg0
    0x16a8: v16a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16bd: v16bd = AND v16a8(0xffffffffffffffffffffffffffffffffffffffff), v16a7
    0x16bf: MSTORE v168f(0x0), v16bd
    0x16c0: v16c0(0x20) = CONST 
    0x16c2: v16c2(0x20) = ADD v16c0(0x20), v168f(0x0)
    0x16c5: MSTORE v16c2(0x20), v168d(0x2)
    0x16c6: v16c6(0x20) = CONST 
    0x16c8: v16c8(0x40) = ADD v16c6(0x20), v16c2(0x20)
    0x16c9: v16c9(0x0) = CONST 
    0x16cb: v16cb = SHA3 v16c9(0x0), v16c8(0x40)
    0x16cc: v16cc(0x1) = CONST 
    0x16ce: v16ce = ADD v16cc(0x1), v16cb
    0x16cf: v16cf = SLOAD v16ce
    0x16d5: RETURNPRIVATE v168aarg1, v16cf

}

function 0x195e(v195earg0, v195earg1) private {
    Begin block 0x195e
    prev=[], succ=[]
    =================================
    0x195f: v195f(0x0) = CONST 
    0x1961: v1961(0x9) = CONST 
    0x1963: v1963(0x0) = CONST 
    0x1966: v1966(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197b: v197b = AND v1966(0xffffffffffffffffffffffffffffffffffffffff), v195earg0
    0x197c: v197c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1991: v1991 = AND v197c(0xffffffffffffffffffffffffffffffffffffffff), v197b
    0x1993: MSTORE v1963(0x0), v1991
    0x1994: v1994(0x20) = CONST 
    0x1996: v1996(0x20) = ADD v1994(0x20), v1963(0x0)
    0x1999: MSTORE v1996(0x20), v1961(0x9)
    0x199a: v199a(0x20) = CONST 
    0x199c: v199c(0x40) = ADD v199a(0x20), v1996(0x20)
    0x199d: v199d(0x0) = CONST 
    0x199f: v199f = SHA3 v199d(0x0), v199c(0x40)
    0x19a0: v19a0 = SLOAD v199f
    0x19a6: RETURNPRIVATE v195earg1, v19a0

}

function approve(address,uint256)() public {
    Begin block 0x1ea
    prev=[], succ=[0x1f2, 0x1f6]
    =================================
    0x1eb: v1eb = CALLVALUE 
    0x1ed: v1ed = ISZERO v1eb
    0x1ee: v1ee(0x1f6) = CONST 
    0x1f1: JUMPI v1ee(0x1f6), v1ed

    Begin block 0x1f2
    prev=[0x1ea], succ=[]
    =================================
    0x1f2: v1f2(0x0) = CONST 
    0x1f5: REVERT v1f2(0x0), v1f2(0x0)

    Begin block 0x1f6
    prev=[0x1ea], succ=[0x9bb]
    =================================
    0x1f8: v1f8(0x235) = CONST 
    0x1fb: v1fb(0x4) = CONST 
    0x1fe: v1fe = CALLDATASIZE 
    0x1ff: v1ff = SUB v1fe, v1fb(0x4)
    0x201: v201 = ADD v1fb(0x4), v1ff
    0x205: v205 = CALLDATALOAD v1fb(0x4)
    0x206: v206(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21b: v21b = AND v206(0xffffffffffffffffffffffffffffffffffffffff), v205
    0x21d: v21d(0x20) = CONST 
    0x21f: v21f(0x24) = ADD v21d(0x20), v1fb(0x4)
    0x225: v225 = CALLDATALOAD v21f(0x24)
    0x227: v227(0x20) = CONST 
    0x229: v229(0x44) = ADD v227(0x20), v21f(0x24)
    0x231: v231(0x9bb) = CONST 
    0x234: JUMP v231(0x9bb)

    Begin block 0x9bb
    prev=[0x1f6], succ=[0x9c6, 0xa47]
    =================================
    0x9bc: v9bc(0x0) = CONST 
    0x9c0: v9c0 = EQ v225, v9bc(0x0)
    0x9c2: v9c2(0xa47) = CONST 
    0x9c5: JUMPI v9c2(0xa47), v9c0

    Begin block 0x9c6
    prev=[0x9bb], succ=[0xa47]
    =================================
    0x9c7: v9c7(0x0) = CONST 
    0x9c9: v9c9(0xa) = CONST 
    0x9cb: v9cb(0x0) = CONST 
    0x9cd: v9cd = CALLER 
    0x9ce: v9ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e3: v9e3 = AND v9ce(0xffffffffffffffffffffffffffffffffffffffff), v9cd
    0x9e4: v9e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f9: v9f9 = AND v9e4(0xffffffffffffffffffffffffffffffffffffffff), v9e3
    0x9fb: MSTORE v9cb(0x0), v9f9
    0x9fc: v9fc(0x20) = CONST 
    0x9fe: v9fe(0x20) = ADD v9fc(0x20), v9cb(0x0)
    0xa01: MSTORE v9fe(0x20), v9c9(0xa)
    0xa02: va02(0x20) = CONST 
    0xa04: va04(0x40) = ADD va02(0x20), v9fe(0x20)
    0xa05: va05(0x0) = CONST 
    0xa07: va07 = SHA3 va05(0x0), va04(0x40)
    0xa08: va08(0x0) = CONST 
    0xa0b: va0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa20: va20 = AND va0b(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0xa21: va21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa36: va36 = AND va21(0xffffffffffffffffffffffffffffffffffffffff), va20
    0xa38: MSTORE va08(0x0), va36
    0xa39: va39(0x20) = CONST 
    0xa3b: va3b(0x20) = ADD va39(0x20), va08(0x0)
    0xa3e: MSTORE va3b(0x20), va07
    0xa3f: va3f(0x20) = CONST 
    0xa41: va41(0x40) = ADD va3f(0x20), va3b(0x20)
    0xa42: va42(0x0) = CONST 
    0xa44: va44 = SHA3 va42(0x0), va41(0x40)
    0xa45: va45 = SLOAD va44
    0xa46: va46 = EQ va45, v9c7(0x0)
    0x9444: v9444(0xa47) = CONST 
    0x9464: JUMP v9444(0xa47)

    Begin block 0xa47
    prev=[0x9bb, 0x9c6], succ=[0xa4e, 0xa52]
    =================================
    0xa47_0x0: va47_0 = PHI v9c0, va46
    0xa48: va48 = ISZERO va47_0
    0xa49: va49 = ISZERO va48
    0xa4a: va4a(0xa52) = CONST 
    0xa4d: JUMPI va4a(0xa52), va49

    Begin block 0xa4e
    prev=[0xa47], succ=[]
    =================================
    0xa4e: va4e(0x0) = CONST 
    0xa51: REVERT va4e(0x0), va4e(0x0)

    Begin block 0xa52
    prev=[0xa47], succ=[0x235]
    =================================
    0xa54: va54(0xa) = CONST 
    0xa56: va56(0x0) = CONST 
    0xa58: va58 = CALLER 
    0xa59: va59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6e: va6e = AND va59(0xffffffffffffffffffffffffffffffffffffffff), va58
    0xa6f: va6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa84: va84 = AND va6f(0xffffffffffffffffffffffffffffffffffffffff), va6e
    0xa86: MSTORE va56(0x0), va84
    0xa87: va87(0x20) = CONST 
    0xa89: va89(0x20) = ADD va87(0x20), va56(0x0)
    0xa8c: MSTORE va89(0x20), va54(0xa)
    0xa8d: va8d(0x20) = CONST 
    0xa8f: va8f(0x40) = ADD va8d(0x20), va89(0x20)
    0xa90: va90(0x0) = CONST 
    0xa92: va92 = SHA3 va90(0x0), va8f(0x40)
    0xa93: va93(0x0) = CONST 
    0xa96: va96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaab: vaab = AND va96(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0xaac: vaac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac1: vac1 = AND vaac(0xffffffffffffffffffffffffffffffffffffffff), vaab
    0xac3: MSTORE va93(0x0), vac1
    0xac4: vac4(0x20) = CONST 
    0xac6: vac6(0x20) = ADD vac4(0x20), va93(0x0)
    0xac9: MSTORE vac6(0x20), va92
    0xaca: vaca(0x20) = CONST 
    0xacc: vacc(0x40) = ADD vaca(0x20), vac6(0x20)
    0xacd: vacd(0x0) = CONST 
    0xacf: vacf = SHA3 vacd(0x0), vacc(0x40)
    0xad2: SSTORE vacf, v225
    0xad5: vad5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaea: vaea = AND vad5(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0xaeb: vaeb = CALLER 
    0xaec: vaec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb01: vb01 = AND vaec(0xffffffffffffffffffffffffffffffffffffffff), vaeb
    0xb02: vb02(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xb24: vb24(0x40) = CONST 
    0xb26: vb26 = MLOAD vb24(0x40)
    0xb2a: MSTORE vb26, v225
    0xb2b: vb2b(0x20) = CONST 
    0xb2d: vb2d = ADD vb2b(0x20), vb26
    0xb31: vb31(0x40) = CONST 
    0xb33: vb33 = MLOAD vb31(0x40)
    0xb36: vb36 = SUB vb2d, vb33
    0xb38: LOG3 vb33, vb36, vb02(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb01, vaea
    0xb39: vb39(0x1) = CONST 
    0xb41: JUMP v1f8(0x235)

    Begin block 0x235
    prev=[0xa52], succ=[]
    =================================
    0x236: v236(0x40) = CONST 
    0x238: v238 = MLOAD v236(0x40)
    0x23b: v23b = ISZERO vb39(0x1)
    0x23c: v23c = ISZERO v23b
    0x23d: v23d = ISZERO v23c
    0x23e: v23e = ISZERO v23d
    0x240: MSTORE v238, v23e
    0x241: v241(0x20) = CONST 
    0x243: v243 = ADD v241(0x20), v238
    0x247: v247(0x40) = CONST 
    0x249: v249 = MLOAD v247(0x40)
    0x24c: v24c = SUB v243, v249
    0x24e: RETURN v249, v24c

}

function 0x1ed0(v1ed0arg0) private {
    Begin block 0x1ed0
    prev=[], succ=[0x1f22, 0x3813a]
    =================================
    0x1ed1: v1ed1(0x60) = CONST 
    0x1ed3: v1ed3(0x4) = CONST 
    0x1ed6: v1ed6 = SLOAD v1ed3(0x4)
    0x1ed7: v1ed7(0x1) = CONST 
    0x1eda: v1eda(0x1) = CONST 
    0x1edc: v1edc = AND v1eda(0x1), v1ed6
    0x1edd: v1edd = ISZERO v1edc
    0x1ede: v1ede(0x100) = CONST 
    0x1ee1: v1ee1 = MUL v1ede(0x100), v1edd
    0x1ee2: v1ee2 = SUB v1ee1, v1ed7(0x1)
    0x1ee3: v1ee3 = AND v1ee2, v1ed6
    0x1ee4: v1ee4(0x2) = CONST 
    0x1ee7: v1ee7 = DIV v1ee3, v1ee4(0x2)
    0x1ee9: v1ee9(0x1f) = CONST 
    0x1eeb: v1eeb = ADD v1ee9(0x1f), v1ee7
    0x1eec: v1eec(0x20) = CONST 
    0x1ef0: v1ef0 = DIV v1eeb, v1eec(0x20)
    0x1ef1: v1ef1 = MUL v1ef0, v1eec(0x20)
    0x1ef2: v1ef2(0x20) = CONST 
    0x1ef4: v1ef4 = ADD v1ef2(0x20), v1ef1
    0x1ef5: v1ef5(0x40) = CONST 
    0x1ef7: v1ef7 = MLOAD v1ef5(0x40)
    0x1efa: v1efa = ADD v1ef7, v1ef4
    0x1efb: v1efb(0x40) = CONST 
    0x1efd: MSTORE v1efb(0x40), v1efa
    0x1f04: MSTORE v1ef7, v1ee7
    0x1f05: v1f05(0x20) = CONST 
    0x1f07: v1f07 = ADD v1f05(0x20), v1ef7
    0x1f0a: v1f0a = SLOAD v1ed3(0x4)
    0x1f0b: v1f0b(0x1) = CONST 
    0x1f0e: v1f0e(0x1) = CONST 
    0x1f10: v1f10 = AND v1f0e(0x1), v1f0a
    0x1f11: v1f11 = ISZERO v1f10
    0x1f12: v1f12(0x100) = CONST 
    0x1f15: v1f15 = MUL v1f12(0x100), v1f11
    0x1f16: v1f16 = SUB v1f15, v1f0b(0x1)
    0x1f17: v1f17 = AND v1f16, v1f0a
    0x1f18: v1f18(0x2) = CONST 
    0x1f1b: v1f1b = DIV v1f17, v1f18(0x2)
    0x1f1d: v1f1d = ISZERO v1f1b
    0x1f1e: v1f1e(0x3813a) = CONST 
    0x1f21: JUMPI v1f1e(0x3813a), v1f1d

    Begin block 0x1f22
    prev=[0x1ed0], succ=[0x1f2a, 0x1f3d]
    =================================
    0x1f23: v1f23(0x1f) = CONST 
    0x1f25: v1f25 = LT v1f23(0x1f), v1f1b
    0x1f26: v1f26(0x1f3d) = CONST 
    0x1f29: JUMPI v1f26(0x1f3d), v1f25

    Begin block 0x1f2a
    prev=[0x1f22], succ=[0x38163]
    =================================
    0x1f2a: v1f2a(0x100) = CONST 
    0x1f2f: v1f2f = SLOAD v1ed3(0x4)
    0x1f30: v1f30 = DIV v1f2f, v1f2a(0x100)
    0x1f31: v1f31 = MUL v1f30, v1f2a(0x100)
    0x1f33: MSTORE v1f07, v1f31
    0x1f35: v1f35(0x20) = CONST 
    0x1f37: v1f37 = ADD v1f35(0x20), v1f07
    0x1f39: v1f39(0x38163) = CONST 
    0x1f3c: JUMP v1f39(0x38163)

    Begin block 0x38163
    prev=[0x1f2a], succ=[]
    =================================
    0x3816c: RETURNPRIVATE v1ed0arg0, v1ef7

    Begin block 0x1f3d
    prev=[0x1f22], succ=[0x1f4b]
    =================================
    0x1f3f: v1f3f = ADD v1f07, v1f1b
    0x1f42: v1f42(0x0) = CONST 
    0x1f44: MSTORE v1f42(0x0), v1ed3(0x4)
    0x1f45: v1f45(0x20) = CONST 
    0x1f47: v1f47(0x0) = CONST 
    0x1f49: v1f49 = SHA3 v1f47(0x0), v1f45(0x20)
    0x14844: v14844(0x1f4b) = CONST 
    0x14864: JUMP v14844(0x1f4b)

    Begin block 0x1f4b
    prev=[0x1f3d, 0x1f4b], succ=[0x1f4b, 0x1f5f]
    =================================
    0x1f4b_0x0: v1f4b_0 = PHI v1f07, v1f57
    0x1f4b_0x1: v1f4b_1 = PHI v1f49, v1f53
    0x1f4d: v1f4d = SLOAD v1f4b_1
    0x1f4f: MSTORE v1f4b_0, v1f4d
    0x1f51: v1f51(0x1) = CONST 
    0x1f53: v1f53 = ADD v1f51(0x1), v1f4b_1
    0x1f55: v1f55(0x20) = CONST 
    0x1f57: v1f57 = ADD v1f55(0x20), v1f4b_0
    0x1f5a: v1f5a = GT v1f3f, v1f57
    0x1f5b: v1f5b(0x1f4b) = CONST 
    0x1f5e: JUMPI v1f5b(0x1f4b), v1f5a

    Begin block 0x1f5f
    prev=[0x1f4b], succ=[0x381b5]
    =================================
    0x1f61: v1f61 = SUB v1f57, v1f3f
    0x1f62: v1f62(0x1f) = CONST 
    0x1f64: v1f64 = AND v1f62(0x1f), v1f61
    0x1f66: v1f66 = ADD v1f3f, v1f64
    0x15244: v15244(0x381b5) = CONST 
    0x15264: JUMP v15244(0x381b5)

    Begin block 0x381b5
    prev=[0x1f5f], succ=[]
    =================================
    0x381be: RETURNPRIVATE v1ed0arg0, v1ef7

    Begin block 0x3813a
    prev=[0x1ed0], succ=[]
    =================================
    0x38143: RETURNPRIVATE v1ed0arg0, v1ef7

}

function totalSupply()() public {
    Begin block 0x24f
    prev=[], succ=[0x257, 0x25b]
    =================================
    0x250: v250 = CALLVALUE 
    0x252: v252 = ISZERO v250
    0x253: v253(0x25b) = CONST 
    0x256: JUMPI v253(0x25b), v252

    Begin block 0x257
    prev=[0x24f], succ=[]
    =================================
    0x257: v257(0x0) = CONST 
    0x25a: REVERT v257(0x0), v257(0x0)

    Begin block 0x25b
    prev=[0x24f], succ=[0xb42]
    =================================
    0x25d: v25d(0x264) = CONST 
    0x260: v260(0xb42) = CONST 
    0x263: JUMP v260(0xb42)

    Begin block 0xb42
    prev=[0x25b], succ=[0x264]
    =================================
    0xb43: vb43(0x0) = CONST 
    0xb45: vb45(0x6) = CONST 
    0xb47: vb47 = SLOAD vb45(0x6)
    0xb4b: JUMP v25d(0x264)

    Begin block 0x264
    prev=[0xb42], succ=[]
    =================================
    0x265: v265(0x40) = CONST 
    0x267: v267 = MLOAD v265(0x40)
    0x26b: MSTORE v267, vb47
    0x26c: v26c(0x20) = CONST 
    0x26e: v26e = ADD v26c(0x20), v267
    0x272: v272(0x40) = CONST 
    0x274: v274 = MLOAD v272(0x40)
    0x277: v277 = SUB v26e, v274
    0x279: RETURN v274, v277

}

function lockBalance(uint256,uint256)() public {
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
    prev=[0x27a], succ=[0xb4c]
    =================================
    0x288: v288(0x2af) = CONST 
    0x28b: v28b(0x4) = CONST 
    0x28e: v28e = CALLDATASIZE 
    0x28f: v28f = SUB v28e, v28b(0x4)
    0x291: v291 = ADD v28b(0x4), v28f
    0x295: v295 = CALLDATALOAD v28b(0x4)
    0x297: v297(0x20) = CONST 
    0x299: v299(0x24) = ADD v297(0x20), v28b(0x4)
    0x29f: v29f = CALLDATALOAD v299(0x24)
    0x2a1: v2a1(0x20) = CONST 
    0x2a3: v2a3(0x44) = ADD v2a1(0x20), v299(0x24)
    0x2ab: v2ab(0xb4c) = CONST 
    0x2ae: JUMP v2ab(0xb4c)

    Begin block 0xb4c
    prev=[0x286], succ=[0xb89, 0xb8e]
    =================================
    0xb4d: vb4d(0x0) = CONST 
    0xb4f: vb4f = CALLER 
    0xb53: vb53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb68: vb68 = AND vb53(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xb69: vb69(0x0) = CONST 
    0xb6b: vb6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb80: vb80(0x0) = AND vb6b(0xffffffffffffffffffffffffffffffffffffffff), vb69(0x0)
    0xb81: vb81 = EQ vb80(0x0), vb68
    0xb82: vb82 = ISZERO vb81
    0xb84: vb84 = ISZERO vb82
    0xb85: vb85(0xb8e) = CONST 
    0xb88: JUMPI vb85(0xb8e), vb84

    Begin block 0xb89
    prev=[0xb4c], succ=[0xb8e]
    =================================
    0xb8a: vb8a(0x0) = CONST 
    0xb8d: vb8d = GT v29f, vb8a(0x0)
    0x9e44: v9e44(0xb8e) = CONST 
    0x9e64: JUMP v9e44(0xb8e)

    Begin block 0xb8e
    prev=[0xb4c, 0xb89], succ=[0xb95, 0xb9a]
    =================================
    0xb8e_0x0: vb8e_0 = PHI vb82, vb8d
    0xb90: vb90 = ISZERO vb8e_0
    0xb91: vb91(0xb9a) = CONST 
    0xb94: JUMPI vb91(0xb9a), vb90

    Begin block 0xb95
    prev=[0xb8e], succ=[0xb9a]
    =================================
    0xb96: vb96(0x0) = CONST 
    0xb99: vb99 = GT v295, vb96(0x0)
    0xa844: va844(0xb9a) = CONST 
    0xa864: JUMP va844(0xb9a)

    Begin block 0xb9a
    prev=[0xb8e, 0xb95], succ=[0xba1, 0xbae]
    =================================
    0xb9a_0x0: vb9a_0 = PHI vb82, vb8d, vb99
    0xb9c: vb9c = ISZERO vb9a_0
    0xb9d: vb9d(0xbae) = CONST 
    0xba0: JUMPI vb9d(0xbae), vb9c

    Begin block 0xba1
    prev=[0xb9a], succ=[0xbab]
    =================================
    0xba3: vba3(0xbab) = CONST 
    0xba7: vba7(0x195e) = CONST 
    0xbaa: vbaa_0 = CALLPRIVATE vba7(0x195e), vb4f, vba3(0xbab)

    Begin block 0xbab
    prev=[0xba1], succ=[0xbae]
    =================================
    0xbac: vbac = LT vbaa_0, v29f
    0xbad: vbad = ISZERO vbac
    0xb244: vb244(0xbae) = CONST 
    0xb264: JUMP vb244(0xbae)

    Begin block 0xbae
    prev=[0xb9a, 0xbab], succ=[0xbb5, 0xbb9]
    =================================
    0xbae_0x0: vbae_0 = PHI vb82, vb8d, vb99, vbad
    0xbaf: vbaf = ISZERO vbae_0
    0xbb0: vbb0 = ISZERO vbaf
    0xbb1: vbb1(0xbb9) = CONST 
    0xbb4: JUMPI vbb1(0xbb9), vbb0

    Begin block 0xbb5
    prev=[0xbae], succ=[]
    =================================
    0xbb5: vbb5(0x0) = CONST 
    0xbb8: REVERT vbb5(0x0), vbb5(0x0)

    Begin block 0xbb9
    prev=[0xbae], succ=[0xc06, 0xc4d]
    =================================
    0xbba: vbba = TIMESTAMP 
    0xbbb: vbbb(0x2) = CONST 
    0xbbd: vbbd(0x0) = CONST 
    0xbc0: vbc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd5: vbd5 = AND vbc0(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xbd6: vbd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbeb: vbeb = AND vbd6(0xffffffffffffffffffffffffffffffffffffffff), vbd5
    0xbed: MSTORE vbbd(0x0), vbeb
    0xbee: vbee(0x20) = CONST 
    0xbf0: vbf0(0x20) = ADD vbee(0x20), vbbd(0x0)
    0xbf3: MSTORE vbf0(0x20), vbbb(0x2)
    0xbf4: vbf4(0x20) = CONST 
    0xbf6: vbf6(0x40) = ADD vbf4(0x20), vbf0(0x20)
    0xbf7: vbf7(0x0) = CONST 
    0xbf9: vbf9 = SHA3 vbf7(0x0), vbf6(0x40)
    0xbfa: vbfa(0x4) = CONST 
    0xbfc: vbfc = ADD vbfa(0x4), vbf9
    0xbfd: vbfd = SLOAD vbfc
    0xbfe: vbfe = GT vbfd, vbba
    0xbff: vbff = ISZERO vbfe
    0xc01: vc01 = ISZERO vbff
    0xc02: vc02(0xc4d) = CONST 
    0xc05: JUMPI vc02(0xc4d), vc01

    Begin block 0xc06
    prev=[0xbb9], succ=[0xc4d]
    =================================
    0xc07: vc07(0x0) = CONST 
    0xc09: vc09(0x2) = CONST 
    0xc0b: vc0b(0x0) = CONST 
    0xc0e: vc0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc23: vc23 = AND vc0e(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xc24: vc24(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc39: vc39 = AND vc24(0xffffffffffffffffffffffffffffffffffffffff), vc23
    0xc3b: MSTORE vc0b(0x0), vc39
    0xc3c: vc3c(0x20) = CONST 
    0xc3e: vc3e(0x20) = ADD vc3c(0x20), vc0b(0x0)
    0xc41: MSTORE vc3e(0x20), vc09(0x2)
    0xc42: vc42(0x20) = CONST 
    0xc44: vc44(0x40) = ADD vc42(0x20), vc3e(0x20)
    0xc45: vc45(0x0) = CONST 
    0xc47: vc47 = SHA3 vc45(0x0), vc44(0x40)
    0xc48: vc48(0x1) = CONST 
    0xc4a: vc4a = ADD vc48(0x1), vc47
    0xc4b: vc4b = SLOAD vc4a
    0xc4c: vc4c = EQ vc4b, vc07(0x0)
    0xbc44: vbc44(0xc4d) = CONST 
    0xbc64: JUMP vbc44(0xc4d)

    Begin block 0xc4d
    prev=[0xbb9, 0xc06], succ=[0xc54, 0xc58]
    =================================
    0xc4d_0x0: vc4d_0 = PHI vbff, vc4c
    0xc4e: vc4e = ISZERO vc4d_0
    0xc4f: vc4f = ISZERO vc4e
    0xc50: vc50(0xc58) = CONST 
    0xc53: JUMPI vc50(0xc58), vc4f

    Begin block 0xc54
    prev=[0xc4d], succ=[]
    =================================
    0xc54: vc54(0x0) = CONST 
    0xc57: REVERT vc54(0x0), vc54(0x0)

    Begin block 0xc58
    prev=[0xc4d], succ=[0xd32]
    =================================
    0xc59: vc59 = TIMESTAMP 
    0xc5a: vc5a(0x2) = CONST 
    0xc5c: vc5c(0x0) = CONST 
    0xc5f: vc5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc74: vc74 = AND vc5f(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8a: vc8a = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), vc74
    0xc8c: MSTORE vc5c(0x0), vc8a
    0xc8d: vc8d(0x20) = CONST 
    0xc8f: vc8f(0x20) = ADD vc8d(0x20), vc5c(0x0)
    0xc92: MSTORE vc8f(0x20), vc5a(0x2)
    0xc93: vc93(0x20) = CONST 
    0xc95: vc95(0x40) = ADD vc93(0x20), vc8f(0x20)
    0xc96: vc96(0x0) = CONST 
    0xc98: vc98 = SHA3 vc96(0x0), vc95(0x40)
    0xc99: vc99(0x2) = CONST 
    0xc9b: vc9b = ADD vc99(0x2), vc98
    0xc9e: SSTORE vc9b, vc59
    0xca1: vca1(0x2) = CONST 
    0xca3: vca3(0x0) = CONST 
    0xca6: vca6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbb: vcbb = AND vca6(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd1: vcd1 = AND vcbc(0xffffffffffffffffffffffffffffffffffffffff), vcbb
    0xcd3: MSTORE vca3(0x0), vcd1
    0xcd4: vcd4(0x20) = CONST 
    0xcd6: vcd6(0x20) = ADD vcd4(0x20), vca3(0x0)
    0xcd9: MSTORE vcd6(0x20), vca1(0x2)
    0xcda: vcda(0x20) = CONST 
    0xcdc: vcdc(0x40) = ADD vcda(0x20), vcd6(0x20)
    0xcdd: vcdd(0x0) = CONST 
    0xcdf: vcdf = SHA3 vcdd(0x0), vcdc(0x40)
    0xce0: vce0(0x3) = CONST 
    0xce2: vce2 = ADD vce0(0x3), vcdf
    0xce5: SSTORE vce2, v295
    0xce7: vce7(0xd32) = CONST 
    0xcea: vcea(0x2) = CONST 
    0xcec: vcec(0x0) = CONST 
    0xcef: vcef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd04: vd04 = AND vcef(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xd05: vd05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd1a: vd1a = AND vd05(0xffffffffffffffffffffffffffffffffffffffff), vd04
    0xd1c: MSTORE vcec(0x0), vd1a
    0xd1d: vd1d(0x20) = CONST 
    0xd1f: vd1f(0x20) = ADD vd1d(0x20), vcec(0x0)
    0xd22: MSTORE vd1f(0x20), vcea(0x2)
    0xd23: vd23(0x20) = CONST 
    0xd25: vd25(0x40) = ADD vd23(0x20), vd1f(0x20)
    0xd26: vd26(0x0) = CONST 
    0xd28: vd28 = SHA3 vd26(0x0), vd25(0x40)
    0xd29: vd29(0x2) = CONST 
    0xd2b: vd2b = ADD vd29(0x2), vd28
    0xd2c: vd2c = SLOAD vd2b
    0xd2e: vd2e(0x2a95) = CONST 
    0xd31: vd31_0 = CALLPRIVATE vd2e(0x2a95), v295, vd2c, vce7(0xd32)

    Begin block 0xd32
    prev=[0xc58], succ=[0x2ab3]
    =================================
    0xd33: vd33(0x2) = CONST 
    0xd35: vd35(0x0) = CONST 
    0xd38: vd38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4d: vd4d = AND vd38(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xd4e: vd4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd63: vd63 = AND vd4e(0xffffffffffffffffffffffffffffffffffffffff), vd4d
    0xd65: MSTORE vd35(0x0), vd63
    0xd66: vd66(0x20) = CONST 
    0xd68: vd68(0x20) = ADD vd66(0x20), vd35(0x0)
    0xd6b: MSTORE vd68(0x20), vd33(0x2)
    0xd6c: vd6c(0x20) = CONST 
    0xd6e: vd6e(0x40) = ADD vd6c(0x20), vd68(0x20)
    0xd6f: vd6f(0x0) = CONST 
    0xd71: vd71 = SHA3 vd6f(0x0), vd6e(0x40)
    0xd72: vd72(0x4) = CONST 
    0xd74: vd74 = ADD vd72(0x4), vd71
    0xd77: SSTORE vd74, vd31_0
    0xd7a: vd7a(0x2) = CONST 
    0xd7c: vd7c(0x0) = CONST 
    0xd7f: vd7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd94: vd94 = AND vd7f(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xd95: vd95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaa: vdaa = AND vd95(0xffffffffffffffffffffffffffffffffffffffff), vd94
    0xdac: MSTORE vd7c(0x0), vdaa
    0xdad: vdad(0x20) = CONST 
    0xdaf: vdaf(0x20) = ADD vdad(0x20), vd7c(0x0)
    0xdb2: MSTORE vdaf(0x20), vd7a(0x2)
    0xdb3: vdb3(0x20) = CONST 
    0xdb5: vdb5(0x40) = ADD vdb3(0x20), vdaf(0x20)
    0xdb6: vdb6(0x0) = CONST 
    0xdb8: vdb8 = SHA3 vdb6(0x0), vdb5(0x40)
    0xdb9: vdb9(0x1) = CONST 
    0xdbb: vdbb = ADD vdb9(0x1), vdb8
    0xdbe: SSTORE vdbb, v29f
    0xdc0: vdc0(0xdc9) = CONST 
    0xdc5: vdc5(0x2ab3) = CONST 
    0xdc8: JUMP vdc5(0x2ab3)

    Begin block 0x2ab3
    prev=[0xd32], succ=[0x2afc]
    =================================
    0x2ab4: v2ab4(0x2afc) = CONST 
    0x2ab7: v2ab7(0x9) = CONST 
    0x2ab9: v2ab9(0x0) = CONST 
    0x2abc: v2abc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ad1: v2ad1 = AND v2abc(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0x2ad2: v2ad2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ae7: v2ae7 = AND v2ad2(0xffffffffffffffffffffffffffffffffffffffff), v2ad1
    0x2ae9: MSTORE v2ab9(0x0), v2ae7
    0x2aea: v2aea(0x20) = CONST 
    0x2aec: v2aec(0x20) = ADD v2aea(0x20), v2ab9(0x0)
    0x2aef: MSTORE v2aec(0x20), v2ab7(0x9)
    0x2af0: v2af0(0x20) = CONST 
    0x2af2: v2af2(0x40) = ADD v2af0(0x20), v2aec(0x20)
    0x2af3: v2af3(0x0) = CONST 
    0x2af5: v2af5 = SHA3 v2af3(0x0), v2af2(0x40)
    0x2af6: v2af6 = SLOAD v2af5
    0x2af8: v2af8(0x2b56) = CONST 
    0x2afb: v2afb_0 = CALLPRIVATE v2af8(0x2b56), v29f, v2af6, v2ab4(0x2afc)

    Begin block 0x2afc
    prev=[0x2ab3], succ=[0xdc9]
    =================================
    0x2afd: v2afd(0x9) = CONST 
    0x2aff: v2aff(0x0) = CONST 
    0x2b02: v2b02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b17: v2b17 = AND v2b02(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0x2b18: v2b18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b2d: v2b2d = AND v2b18(0xffffffffffffffffffffffffffffffffffffffff), v2b17
    0x2b2f: MSTORE v2aff(0x0), v2b2d
    0x2b30: v2b30(0x20) = CONST 
    0x2b32: v2b32(0x20) = ADD v2b30(0x20), v2aff(0x0)
    0x2b35: MSTORE v2b32(0x20), v2afd(0x9)
    0x2b36: v2b36(0x20) = CONST 
    0x2b38: v2b38(0x40) = ADD v2b36(0x20), v2b32(0x20)
    0x2b39: v2b39(0x0) = CONST 
    0x2b3b: v2b3b = SHA3 v2b39(0x0), v2b38(0x40)
    0x2b3e: SSTORE v2b3b, v2afb_0
    0x2b42: JUMP vdc0(0xdc9)

    Begin block 0xdc9
    prev=[0x2afc], succ=[0xdd8]
    =================================
    0xdca: vdca(0xddd) = CONST 
    0xdcd: vdcd(0x1) = CONST 
    0xdcf: vdcf = SLOAD vdcd(0x1)
    0xdd0: vdd0(0xdd8) = CONST 
    0xdd4: vdd4(0x168a) = CONST 
    0xdd7: vdd7_0 = CALLPRIVATE vdd4(0x168a), vb4f, vdd0(0xdd8)

    Begin block 0xdd8
    prev=[0xdc9], succ=[0xddd]
    =================================
    0xdd9: vdd9(0x2a95) = CONST 
    0xddc: vddc_0 = CALLPRIVATE vdd9(0x2a95), vdd7_0, vdcf, vdca(0xddd)

    Begin block 0xddd
    prev=[0xdd8], succ=[0x2af]
    =================================
    0xdde: vdde(0x1) = CONST 
    0xde2: SSTORE vdde(0x1), vddc_0
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfa: vdfa = AND vde5(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xdfb: vdfb(0x4a5ed3c7d7f33c8c80b3444f04527e6d3bee954c19dac37176e4aa1a86ce8728) = CONST 
    0xe1c: ve1c(0x2) = CONST 
    0xe1e: ve1e(0x0) = CONST 
    0xe21: ve21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe36: ve36 = AND ve21(0xffffffffffffffffffffffffffffffffffffffff), vb4f
    0xe37: ve37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4c: ve4c = AND ve37(0xffffffffffffffffffffffffffffffffffffffff), ve36
    0xe4e: MSTORE ve1e(0x0), ve4c
    0xe4f: ve4f(0x20) = CONST 
    0xe51: ve51(0x20) = ADD ve4f(0x20), ve1e(0x0)
    0xe54: MSTORE ve51(0x20), ve1c(0x2)
    0xe55: ve55(0x20) = CONST 
    0xe57: ve57(0x40) = ADD ve55(0x20), ve51(0x20)
    0xe58: ve58(0x0) = CONST 
    0xe5a: ve5a = SHA3 ve58(0x0), ve57(0x40)
    0xe5b: ve5b(0x4) = CONST 
    0xe5d: ve5d = ADD ve5b(0x4), ve5a
    0xe5e: ve5e = SLOAD ve5d
    0xe60: ve60(0x40) = CONST 
    0xe62: ve62 = MLOAD ve60(0x40)
    0xe66: MSTORE ve62, ve5e
    0xe67: ve67(0x20) = CONST 
    0xe69: ve69 = ADD ve67(0x20), ve62
    0xe6c: MSTORE ve69, v29f
    0xe6d: ve6d(0x20) = CONST 
    0xe6f: ve6f = ADD ve6d(0x20), ve69
    0xe74: ve74(0x40) = CONST 
    0xe76: ve76 = MLOAD ve74(0x40)
    0xe79: ve79 = SUB ve6f, ve76
    0xe7b: LOG2 ve76, ve79, vdfb(0x4a5ed3c7d7f33c8c80b3444f04527e6d3bee954c19dac37176e4aa1a86ce8728), vdfa
    0xe7f: JUMP v288(0x2af)

    Begin block 0x2af
    prev=[0xddd], succ=[]
    =================================
    0x2b0: STOP 

}

function 0x2a95(v2a95arg0, v2a95arg1, v2a95arg2) private {
    Begin block 0x2a95
    prev=[], succ=[0x2aa90x2a95, 0x2aa80x2a95]
    =================================
    0x2a96: v2a96(0x0) = CONST 
    0x2a9b: v2a9b = ADD v2a95arg1, v2a95arg0
    0x2aa0: v2aa0 = LT v2a9b, v2a95arg1
    0x2aa1: v2aa1 = ISZERO v2aa0
    0x2aa2: v2aa2 = ISZERO v2aa1
    0x2aa3: v2aa3 = ISZERO v2aa2
    0x2aa4: v2aa4(0x2aa9) = CONST 
    0x2aa7: JUMPI v2aa4(0x2aa9), v2aa3

    Begin block 0x2aa90x2a95
    prev=[0x2a95], succ=[]
    =================================
    0x2ab20x2a95: RETURNPRIVATE v2a95arg2, v2a9b

    Begin block 0x2aa80x2a95
    prev=[0x2a95], succ=[]
    =================================
    0x2aa80x2a95: THROW 

}

function fundsWallet()() public {
    Begin block 0x2b1
    prev=[], succ=[0x2b9, 0x2bd]
    =================================
    0x2b2: v2b2 = CALLVALUE 
    0x2b4: v2b4 = ISZERO v2b2
    0x2b5: v2b5(0x2bd) = CONST 
    0x2b8: JUMPI v2b5(0x2bd), v2b4

    Begin block 0x2b9
    prev=[0x2b1], succ=[]
    =================================
    0x2b9: v2b9(0x0) = CONST 
    0x2bc: REVERT v2b9(0x0), v2b9(0x0)

    Begin block 0x2bd
    prev=[0x2b1], succ=[0xe80]
    =================================
    0x2bf: v2bf(0x2c6) = CONST 
    0x2c2: v2c2(0xe80) = CONST 
    0x2c5: JUMP v2c2(0xe80)

    Begin block 0xe80
    prev=[0x2bd], succ=[0x2c6]
    =================================
    0xe81: ve81(0x7) = CONST 
    0xe83: ve83(0x0) = CONST 
    0xe86: ve86 = SLOAD ve81(0x7)
    0xe88: ve88(0x100) = CONST 
    0xe8b: ve8b(0x1) = EXP ve88(0x100), ve83(0x0)
    0xe8d: ve8d = DIV ve86, ve8b(0x1)
    0xe8e: ve8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea3: vea3 = AND ve8e(0xffffffffffffffffffffffffffffffffffffffff), ve8d
    0xea5: JUMP v2bf(0x2c6)

    Begin block 0x2c6
    prev=[0xe80], succ=[]
    =================================
    0x2c7: v2c7(0x40) = CONST 
    0x2c9: v2c9 = MLOAD v2c7(0x40)
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e1: v2e1 = AND v2cc(0xffffffffffffffffffffffffffffffffffffffff), vea3
    0x2e2: v2e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f7: v2f7 = AND v2e2(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0x2f9: MSTORE v2c9, v2f7
    0x2fa: v2fa(0x20) = CONST 
    0x2fc: v2fc = ADD v2fa(0x20), v2c9
    0x300: v300(0x40) = CONST 
    0x302: v302 = MLOAD v300(0x40)
    0x305: v305 = SUB v2fc, v302
    0x307: RETURN v302, v305

}

function 0x2b43(v2b43arg0, v2b43arg1) private {
    Begin block 0x2b43
    prev=[], succ=[]
    =================================
    0x2b44: v2b44(0x0) = CONST 
    0x2b48: v2b48 = EXTCODESIZE v2b43arg0
    0x2b4b: v2b4b(0x0) = CONST 
    0x2b4e: v2b4e = GT v2b48, v2b4b(0x0)
    0x2b55: RETURNPRIVATE v2b43arg1, v2b4e

}

function 0x2b56(v2b56arg0, v2b56arg1, v2b56arg2) private {
    Begin block 0x2b56
    prev=[], succ=[0x2b640x2b56, 0x2b630x2b56]
    =================================
    0x2b57: v2b57(0x0) = CONST 
    0x2b5b: v2b5b = GT v2b56arg0, v2b56arg1
    0x2b5c: v2b5c = ISZERO v2b5b
    0x2b5d: v2b5d = ISZERO v2b5c
    0x2b5e: v2b5e = ISZERO v2b5d
    0x2b5f: v2b5f(0x2b64) = CONST 
    0x2b62: JUMPI v2b5f(0x2b64), v2b5e

    Begin block 0x2b640x2b56
    prev=[0x2b56], succ=[]
    =================================
    0x2b670x2b56: v2b562b67 = SUB v2b56arg1, v2b56arg0
    0x2b6e0x2b56: RETURNPRIVATE v2b56arg2, v2b562b67

    Begin block 0x2b630x2b56
    prev=[0x2b56], succ=[]
    =================================
    0x2b630x2b56: THROW 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x308
    prev=[], succ=[0x310, 0x314]
    =================================
    0x309: v309 = CALLVALUE 
    0x30b: v30b = ISZERO v309
    0x30c: v30c(0x314) = CONST 
    0x30f: JUMPI v30c(0x314), v30b

    Begin block 0x310
    prev=[0x308], succ=[]
    =================================
    0x310: v310(0x0) = CONST 
    0x313: REVERT v310(0x0), v310(0x0)

    Begin block 0x314
    prev=[0x308], succ=[0xea6]
    =================================
    0x316: v316(0x373) = CONST 
    0x319: v319(0x4) = CONST 
    0x31c: v31c = CALLDATASIZE 
    0x31d: v31d = SUB v31c, v319(0x4)
    0x31f: v31f = ADD v319(0x4), v31d
    0x323: v323 = CALLDATALOAD v319(0x4)
    0x324: v324(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x339: v339 = AND v324(0xffffffffffffffffffffffffffffffffffffffff), v323
    0x33b: v33b(0x20) = CONST 
    0x33d: v33d(0x24) = ADD v33b(0x20), v319(0x4)
    0x343: v343 = CALLDATALOAD v33d(0x24)
    0x344: v344(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x359: v359 = AND v344(0xffffffffffffffffffffffffffffffffffffffff), v343
    0x35b: v35b(0x20) = CONST 
    0x35d: v35d(0x44) = ADD v35b(0x20), v33d(0x24)
    0x363: v363 = CALLDATALOAD v35d(0x44)
    0x365: v365(0x20) = CONST 
    0x367: v367(0x64) = ADD v365(0x20), v35d(0x44)
    0x36f: v36f(0xea6) = CONST 
    0x372: JUMP v36f(0xea6)

    Begin block 0xea6
    prev=[0x314], succ=[0xee3, 0xee7]
    =================================
    0xea7: vea7(0x0) = CONST 
    0xeaa: veaa(0x60) = CONST 
    0xeac: veac(0x0) = CONST 
    0xeae: veae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec3: vec3(0x0) = AND veae(0xffffffffffffffffffffffffffffffffffffffff), veac(0x0)
    0xec5: vec5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeda: veda = AND vec5(0xffffffffffffffffffffffffffffffffffffffff), v359
    0xedb: vedb = EQ veda, vec3(0x0)
    0xedc: vedc = ISZERO vedb
    0xedd: vedd = ISZERO vedc
    0xede: vede = ISZERO vedd
    0xedf: vedf(0xee7) = CONST 
    0xee2: JUMPI vedf(0xee7), vede

    Begin block 0xee3
    prev=[0xea6], succ=[]
    =================================
    0xee3: vee3(0x0) = CONST 
    0xee6: REVERT vee3(0x0), vee3(0x0)

    Begin block 0xee7
    prev=[0xea6], succ=[0xf31, 0xf35]
    =================================
    0xee8: vee8(0x9) = CONST 
    0xeea: veea(0x0) = CONST 
    0xeed: veed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf02: vf02 = AND veed(0xffffffffffffffffffffffffffffffffffffffff), v339
    0xf03: vf03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf18: vf18 = AND vf03(0xffffffffffffffffffffffffffffffffffffffff), vf02
    0xf1a: MSTORE veea(0x0), vf18
    0xf1b: vf1b(0x20) = CONST 
    0xf1d: vf1d(0x20) = ADD vf1b(0x20), veea(0x0)
    0xf20: MSTORE vf1d(0x20), vee8(0x9)
    0xf21: vf21(0x20) = CONST 
    0xf23: vf23(0x40) = ADD vf21(0x20), vf1d(0x20)
    0xf24: vf24(0x0) = CONST 
    0xf26: vf26 = SHA3 vf24(0x0), vf23(0x40)
    0xf27: vf27 = SLOAD vf26
    0xf29: vf29 = GT v363, vf27
    0xf2a: vf2a = ISZERO vf29
    0xf2b: vf2b = ISZERO vf2a
    0xf2c: vf2c = ISZERO vf2b
    0xf2d: vf2d(0xf35) = CONST 
    0xf30: JUMPI vf2d(0xf35), vf2c

    Begin block 0xf31
    prev=[0xee7], succ=[]
    =================================
    0xf31: vf31(0x0) = CONST 
    0xf34: REVERT vf31(0x0), vf31(0x0)

    Begin block 0xf35
    prev=[0xee7], succ=[0xfbc, 0xfc0]
    =================================
    0xf36: vf36(0xa) = CONST 
    0xf38: vf38(0x0) = CONST 
    0xf3b: vf3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf50: vf50 = AND vf3b(0xffffffffffffffffffffffffffffffffffffffff), v339
    0xf51: vf51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf66: vf66 = AND vf51(0xffffffffffffffffffffffffffffffffffffffff), vf50
    0xf68: MSTORE vf38(0x0), vf66
    0xf69: vf69(0x20) = CONST 
    0xf6b: vf6b(0x20) = ADD vf69(0x20), vf38(0x0)
    0xf6e: MSTORE vf6b(0x20), vf36(0xa)
    0xf6f: vf6f(0x20) = CONST 
    0xf71: vf71(0x40) = ADD vf6f(0x20), vf6b(0x20)
    0xf72: vf72(0x0) = CONST 
    0xf74: vf74 = SHA3 vf72(0x0), vf71(0x40)
    0xf75: vf75(0x0) = CONST 
    0xf77: vf77 = CALLER 
    0xf78: vf78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8d: vf8d = AND vf78(0xffffffffffffffffffffffffffffffffffffffff), vf77
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa3: vfa3 = AND vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf8d
    0xfa5: MSTORE vf75(0x0), vfa3
    0xfa6: vfa6(0x20) = CONST 
    0xfa8: vfa8(0x20) = ADD vfa6(0x20), vf75(0x0)
    0xfab: MSTORE vfa8(0x20), vf74
    0xfac: vfac(0x20) = CONST 
    0xfae: vfae(0x40) = ADD vfac(0x20), vfa8(0x20)
    0xfaf: vfaf(0x0) = CONST 
    0xfb1: vfb1 = SHA3 vfaf(0x0), vfae(0x40)
    0xfb2: vfb2 = SLOAD vfb1
    0xfb4: vfb4 = GT v363, vfb2
    0xfb5: vfb5 = ISZERO vfb4
    0xfb6: vfb6 = ISZERO vfb5
    0xfb7: vfb7 = ISZERO vfb6
    0xfb8: vfb8(0xfc0) = CONST 
    0xfbb: JUMPI vfb8(0xfc0), vfb7

    Begin block 0xfbc
    prev=[0xf35], succ=[]
    =================================
    0xfbc: vfbc(0x0) = CONST 
    0xfbf: REVERT vfbc(0x0), vfbc(0x0)

    Begin block 0xfc0
    prev=[0xf35], succ=[0x1017, 0x1065]
    =================================
    0xfc1: vfc1(0x7) = CONST 
    0xfc3: vfc3(0x0) = CONST 
    0xfc6: vfc6 = SLOAD vfc1(0x7)
    0xfc8: vfc8(0x100) = CONST 
    0xfcb: vfcb(0x1) = EXP vfc8(0x100), vfc3(0x0)
    0xfcd: vfcd = DIV vfc6, vfcb(0x1)
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe3: vfe3 = AND vfce(0xffffffffffffffffffffffffffffffffffffffff), vfcd
    0xfe4: vfe4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff9: vff9 = AND vfe4(0xffffffffffffffffffffffffffffffffffffffff), vfe3
    0xffb: vffb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1010: v1010 = AND vffb(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x1011: v1011 = EQ v1010, vff9
    0x1012: v1012 = ISZERO v1011
    0x1013: v1013(0x1065) = CONST 
    0x1016: JUMPI v1013(0x1065), v1012

    Begin block 0x1017
    prev=[0xfc0], succ=[0x1060, 0x1064]
    =================================
    0x1017: v1017(0x9) = CONST 
    0x1019: v1019(0x0) = CONST 
    0x101c: v101c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1031: v1031 = AND v101c(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x1032: v1032(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1047: v1047 = AND v1032(0xffffffffffffffffffffffffffffffffffffffff), v1031
    0x1049: MSTORE v1019(0x0), v1047
    0x104a: v104a(0x20) = CONST 
    0x104c: v104c(0x20) = ADD v104a(0x20), v1019(0x0)
    0x104f: MSTORE v104c(0x20), v1017(0x9)
    0x1050: v1050(0x20) = CONST 
    0x1052: v1052(0x40) = ADD v1050(0x20), v104c(0x20)
    0x1053: v1053(0x0) = CONST 
    0x1055: v1055 = SHA3 v1053(0x0), v1052(0x40)
    0x1056: v1056 = SLOAD v1055
    0x1058: v1058 = GT v363, v1056
    0x1059: v1059 = ISZERO v1058
    0x105a: v105a = ISZERO v1059
    0x105b: v105b = ISZERO v105a
    0x105c: v105c(0x1064) = CONST 
    0x105f: JUMPI v105c(0x1064), v105b

    Begin block 0x1060
    prev=[0x1017], succ=[]
    =================================
    0x1060: v1060(0x0) = CONST 
    0x1063: REVERT v1060(0x0), v1060(0x0)

    Begin block 0x1064
    prev=[0x1017], succ=[0x1065]
    =================================
    0xc644: vc644(0x1065) = CONST 
    0xc664: JUMP vc644(0x1065)

    Begin block 0x1065
    prev=[0xfc0, 0x1064], succ=[0x106e]
    =================================
    0x1066: v1066(0x106e) = CONST 
    0x106a: v106a(0x2b43) = CONST 
    0x106d: v106d_0 = CALLPRIVATE v106a(0x2b43), v359, v1066(0x106e)

    Begin block 0x106e
    prev=[0x1065], succ=[0x1074, 0x11d6]
    =================================
    0x106f: v106f = ISZERO v106d_0
    0x1070: v1070(0x11d6) = CONST 
    0x1073: JUMPI v1070(0x11d6), v106f

    Begin block 0x1074
    prev=[0x106e], succ=[0x1096, 0x10aa]
    =================================
    0x1077: v1077(0x1) = CONST 
    0x1079: v1079(0x40) = CONST 
    0x107b: v107b = MLOAD v1079(0x40)
    0x107f: MSTORE v107b, v1077(0x1)
    0x1081: v1081(0x1f) = CONST 
    0x1083: v1083(0x20) = ADD v1081(0x1f), v1077(0x1)
    0x1084: v1084(0x1f) = CONST 
    0x1086: v1086(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1084(0x1f)
    0x1087: v1087(0x20) = AND v1086(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v1083(0x20)
    0x1088: v1088(0x20) = CONST 
    0x108a: v108a(0x40) = ADD v1088(0x20), v1087(0x20)
    0x108c: v108c = ADD v107b, v108a(0x40)
    0x108d: v108d(0x40) = CONST 
    0x108f: MSTORE v108d(0x40), v108c
    0x1091: v1091(0x0) = ISZERO v1077(0x1)
    0x1092: v1092(0x10aa) = CONST 
    0x1095: JUMPI v1092(0x10aa), v1091(0x0)

    Begin block 0x1096
    prev=[0x1074], succ=[0x10aa]
    =================================
    0x1097: v1097(0x20) = CONST 
    0x1099: v1099 = ADD v1097(0x20), v107b
    0x109a: v109a(0x20) = CONST 
    0x109d: v109d = MUL v1077(0x1), v109a(0x20)
    0x109f: v109f = CODESIZE 
    0x10a1: CODECOPY v1099, v109f, v109d
    0x10a4: v10a4 = ADD v1099, v109d
    0xd044: vd044(0x10aa) = CONST 
    0xd064: JUMP vd044(0x10aa)

    Begin block 0x10aa
    prev=[0x1074, 0x1096], succ=[0x1154]
    =================================
    0x10af: v10af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c4: v10c4 = AND v10af(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x10c5: v10c5(0xc0ee0b8a) = CONST 
    0x10ca: v10ca = CALLER 
    0x10cd: v10cd(0x40) = CONST 
    0x10cf: v10cf = MLOAD v10cd(0x40)
    0x10d1: v10d1(0xffffffff) = CONST 
    0x10d6: v10d6(0xc0ee0b8a) = AND v10d1(0xffffffff), v10c5(0xc0ee0b8a)
    0x10d7: v10d7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x10f5: v10f5(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v10d7(0x100000000000000000000000000000000000000000000000000000000), v10d6(0xc0ee0b8a)
    0x10f7: MSTORE v10cf, v10f5(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x10f8: v10f8(0x4) = CONST 
    0x10fa: v10fa = ADD v10f8(0x4), v10cf
    0x10fd: v10fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1112: v1112 = AND v10fd(0xffffffffffffffffffffffffffffffffffffffff), v10ca
    0x1113: v1113(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1128: v1128 = AND v1113(0xffffffffffffffffffffffffffffffffffffffff), v1112
    0x112a: MSTORE v10fa, v1128
    0x112b: v112b(0x20) = CONST 
    0x112d: v112d = ADD v112b(0x20), v10fa
    0x1130: MSTORE v112d, v363
    0x1131: v1131(0x20) = CONST 
    0x1133: v1133 = ADD v1131(0x20), v112d
    0x1135: v1135(0x20) = CONST 
    0x1137: v1137 = ADD v1135(0x20), v1133
    0x113a: v113a = SUB v1137, v10fa
    0x113c: MSTORE v1133, v113a
    0x1140: v1140 = MLOAD v107b
    0x1142: MSTORE v1137, v1140
    0x1143: v1143(0x20) = CONST 
    0x1145: v1145 = ADD v1143(0x20), v1137
    0x1149: v1149 = MLOAD v107b
    0x114b: v114b(0x20) = CONST 
    0x114d: v114d = ADD v114b(0x20), v107b
    0x1152: v1152(0x0) = CONST 
    0xda44: vda44(0x1154) = CONST 
    0xda64: JUMP vda44(0x1154)

    Begin block 0x1154
    prev=[0x10aa, 0x115d], succ=[0x115d, 0x116f]
    =================================
    0x1154_0x0: v1154_0 = PHI v1152(0x0), v1168
    0x1157: v1157 = LT v1154_0, v1149
    0x1158: v1158 = ISZERO v1157
    0x1159: v1159(0x116f) = CONST 
    0x115c: JUMPI v1159(0x116f), v1158

    Begin block 0x115d
    prev=[0x1154], succ=[0x1154]
    =================================
    0x115d_0x0: v115d_0 = PHI v1152(0x0), v1168
    0x115f: v115f = ADD v114d, v115d_0
    0x1160: v1160 = MLOAD v115f
    0x1163: v1163 = ADD v1145, v115d_0
    0x1164: MSTORE v1163, v1160
    0x1165: v1165(0x20) = CONST 
    0x1168: v1168 = ADD v115d_0, v1165(0x20)
    0x116b: v116b(0x1154) = CONST 
    0x116e: JUMP v116b(0x1154)

    Begin block 0x116f
    prev=[0x1154], succ=[0x1183, 0x119c]
    =================================
    0x1178: v1178 = ADD v1149, v1145
    0x117a: v117a(0x1f) = CONST 
    0x117c: v117c = AND v117a(0x1f), v1149
    0x117e: v117e = ISZERO v117c
    0x117f: v117f(0x119c) = CONST 
    0x1182: JUMPI v117f(0x119c), v117e

    Begin block 0x1183
    prev=[0x116f], succ=[0x119c]
    =================================
    0x1185: v1185 = SUB v1178, v117c
    0x1187: v1187 = MLOAD v1185
    0x1188: v1188(0x1) = CONST 
    0x118b: v118b(0x20) = CONST 
    0x118d: v118d = SUB v118b(0x20), v117c
    0x118e: v118e(0x100) = CONST 
    0x1191: v1191 = EXP v118e(0x100), v118d
    0x1192: v1192 = SUB v1191, v1188(0x1)
    0x1193: v1193 = NOT v1192
    0x1194: v1194 = AND v1193, v1187
    0x1196: MSTORE v1185, v1194
    0x1197: v1197(0x20) = CONST 
    0x1199: v1199 = ADD v1197(0x20), v1185
    0xe444: ve444(0x119c) = CONST 
    0xe464: JUMP ve444(0x119c)

    Begin block 0x119c
    prev=[0x116f, 0x1183], succ=[0x11b9, 0x11bd]
    =================================
    0x119c_0x1: v119c_1 = PHI v1178, v1199
    0x11a4: v11a4(0x0) = CONST 
    0x11a6: v11a6(0x40) = CONST 
    0x11a8: v11a8 = MLOAD v11a6(0x40)
    0x11ab: v11ab = SUB v119c_1, v11a8
    0x11ad: v11ad(0x0) = CONST 
    0x11b1: v11b1 = EXTCODESIZE v10c4
    0x11b2: v11b2 = ISZERO v11b1
    0x11b4: v11b4 = ISZERO v11b2
    0x11b5: v11b5(0x11bd) = CONST 
    0x11b8: JUMPI v11b5(0x11bd), v11b4

    Begin block 0x11b9
    prev=[0x119c], succ=[]
    =================================
    0x11b9: v11b9(0x0) = CONST 
    0x11bc: REVERT v11b9(0x0), v11b9(0x0)

    Begin block 0x11bd
    prev=[0x119c], succ=[0x11c8, 0x11d1]
    =================================
    0x11bf: v11bf = GAS 
    0x11c0: v11c0 = CALL v11bf, v10c4, v11ad(0x0), v11a8, v11ab, v11a8, v11a4(0x0)
    0x11c1: v11c1 = ISZERO v11c0
    0x11c3: v11c3 = ISZERO v11c1
    0x11c4: v11c4(0x11d1) = CONST 
    0x11c7: JUMPI v11c4(0x11d1), v11c3

    Begin block 0x11c8
    prev=[0x11bd], succ=[]
    =================================
    0x11c8: v11c8 = RETURNDATASIZE 
    0x11c9: v11c9(0x0) = CONST 
    0x11cc: RETURNDATACOPY v11c9(0x0), v11c9(0x0), v11c8
    0x11cd: v11cd = RETURNDATASIZE 
    0x11ce: v11ce(0x0) = CONST 
    0x11d0: REVERT v11ce(0x0), v11cd

    Begin block 0x11d1
    prev=[0x11bd], succ=[0x11d6]
    =================================
    0xee44: vee44(0x11d6) = CONST 
    0xee64: JUMP vee44(0x11d6)

    Begin block 0x11d6
    prev=[0x106e, 0x11d1], succ=[0x121f]
    =================================
    0x11d7: v11d7(0x121f) = CONST 
    0x11da: v11da(0x9) = CONST 
    0x11dc: v11dc(0x0) = CONST 
    0x11df: v11df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f4: v11f4 = AND v11df(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x11f5: v11f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120a: v120a = AND v11f5(0xffffffffffffffffffffffffffffffffffffffff), v11f4
    0x120c: MSTORE v11dc(0x0), v120a
    0x120d: v120d(0x20) = CONST 
    0x120f: v120f(0x20) = ADD v120d(0x20), v11dc(0x0)
    0x1212: MSTORE v120f(0x20), v11da(0x9)
    0x1213: v1213(0x20) = CONST 
    0x1215: v1215(0x40) = ADD v1213(0x20), v120f(0x20)
    0x1216: v1216(0x0) = CONST 
    0x1218: v1218 = SHA3 v1216(0x0), v1215(0x40)
    0x1219: v1219 = SLOAD v1218
    0x121b: v121b(0x2b56) = CONST 
    0x121e: v121e_0 = CALLPRIVATE v121b(0x2b56), v363, v1219, v11d7(0x121f)

    Begin block 0x121f
    prev=[0x11d6], succ=[0x12ab]
    =================================
    0x1220: v1220(0x9) = CONST 
    0x1222: v1222(0x0) = CONST 
    0x1225: v1225(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x123a: v123a = AND v1225(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x123b: v123b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1250: v1250 = AND v123b(0xffffffffffffffffffffffffffffffffffffffff), v123a
    0x1252: MSTORE v1222(0x0), v1250
    0x1253: v1253(0x20) = CONST 
    0x1255: v1255(0x20) = ADD v1253(0x20), v1222(0x0)
    0x1258: MSTORE v1255(0x20), v1220(0x9)
    0x1259: v1259(0x20) = CONST 
    0x125b: v125b(0x40) = ADD v1259(0x20), v1255(0x20)
    0x125c: v125c(0x0) = CONST 
    0x125e: v125e = SHA3 v125c(0x0), v125b(0x40)
    0x1261: SSTORE v125e, v121e_0
    0x1263: v1263(0x12ab) = CONST 
    0x1266: v1266(0x9) = CONST 
    0x1268: v1268(0x0) = CONST 
    0x126b: v126b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1280: v1280 = AND v126b(0xffffffffffffffffffffffffffffffffffffffff), v359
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
    0x12a5: v12a5 = SLOAD v12a4
    0x12a7: v12a7(0x2a95) = CONST 
    0x12aa: v12aa_0 = CALLPRIVATE v12a7(0x2a95), v363, v12a5, v1263(0x12ab)

    Begin block 0x12ab
    prev=[0x121f], succ=[0x1374]
    =================================
    0x12ac: v12ac(0x9) = CONST 
    0x12ae: v12ae(0x0) = CONST 
    0x12b1: v12b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c6: v12c6 = AND v12b1(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x12c7: v12c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12dc: v12dc = AND v12c7(0xffffffffffffffffffffffffffffffffffffffff), v12c6
    0x12de: MSTORE v12ae(0x0), v12dc
    0x12df: v12df(0x20) = CONST 
    0x12e1: v12e1(0x20) = ADD v12df(0x20), v12ae(0x0)
    0x12e4: MSTORE v12e1(0x20), v12ac(0x9)
    0x12e5: v12e5(0x20) = CONST 
    0x12e7: v12e7(0x40) = ADD v12e5(0x20), v12e1(0x20)
    0x12e8: v12e8(0x0) = CONST 
    0x12ea: v12ea = SHA3 v12e8(0x0), v12e7(0x40)
    0x12ed: SSTORE v12ea, v12aa_0
    0x12ef: v12ef(0x1374) = CONST 
    0x12f2: v12f2(0xa) = CONST 
    0x12f4: v12f4(0x0) = CONST 
    0x12f7: v12f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130c: v130c = AND v12f7(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x130d: v130d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1322: v1322 = AND v130d(0xffffffffffffffffffffffffffffffffffffffff), v130c
    0x1324: MSTORE v12f4(0x0), v1322
    0x1325: v1325(0x20) = CONST 
    0x1327: v1327(0x20) = ADD v1325(0x20), v12f4(0x0)
    0x132a: MSTORE v1327(0x20), v12f2(0xa)
    0x132b: v132b(0x20) = CONST 
    0x132d: v132d(0x40) = ADD v132b(0x20), v1327(0x20)
    0x132e: v132e(0x0) = CONST 
    0x1330: v1330 = SHA3 v132e(0x0), v132d(0x40)
    0x1331: v1331(0x0) = CONST 
    0x1333: v1333 = CALLER 
    0x1334: v1334(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1349: v1349 = AND v1334(0xffffffffffffffffffffffffffffffffffffffff), v1333
    0x134a: v134a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135f: v135f = AND v134a(0xffffffffffffffffffffffffffffffffffffffff), v1349
    0x1361: MSTORE v1331(0x0), v135f
    0x1362: v1362(0x20) = CONST 
    0x1364: v1364(0x20) = ADD v1362(0x20), v1331(0x0)
    0x1367: MSTORE v1364(0x20), v1330
    0x1368: v1368(0x20) = CONST 
    0x136a: v136a(0x40) = ADD v1368(0x20), v1364(0x20)
    0x136b: v136b(0x0) = CONST 
    0x136d: v136d = SHA3 v136b(0x0), v136a(0x40)
    0x136e: v136e = SLOAD v136d
    0x1370: v1370(0x2b56) = CONST 
    0x1373: v1373_0 = CALLPRIVATE v1370(0x2b56), v363, v136e, v12ef(0x1374)

    Begin block 0x1374
    prev=[0x12ab], succ=[0x373]
    =================================
    0x1375: v1375(0xa) = CONST 
    0x1377: v1377(0x0) = CONST 
    0x137a: v137a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138f: v138f = AND v137a(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x1390: v1390(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a5: v13a5 = AND v1390(0xffffffffffffffffffffffffffffffffffffffff), v138f
    0x13a7: MSTORE v1377(0x0), v13a5
    0x13a8: v13a8(0x20) = CONST 
    0x13aa: v13aa(0x20) = ADD v13a8(0x20), v1377(0x0)
    0x13ad: MSTORE v13aa(0x20), v1375(0xa)
    0x13ae: v13ae(0x20) = CONST 
    0x13b0: v13b0(0x40) = ADD v13ae(0x20), v13aa(0x20)
    0x13b1: v13b1(0x0) = CONST 
    0x13b3: v13b3 = SHA3 v13b1(0x0), v13b0(0x40)
    0x13b4: v13b4(0x0) = CONST 
    0x13b6: v13b6 = CALLER 
    0x13b7: v13b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13cc: v13cc = AND v13b7(0xffffffffffffffffffffffffffffffffffffffff), v13b6
    0x13cd: v13cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13e2: v13e2 = AND v13cd(0xffffffffffffffffffffffffffffffffffffffff), v13cc
    0x13e4: MSTORE v13b4(0x0), v13e2
    0x13e5: v13e5(0x20) = CONST 
    0x13e7: v13e7(0x20) = ADD v13e5(0x20), v13b4(0x0)
    0x13ea: MSTORE v13e7(0x20), v13b3
    0x13eb: v13eb(0x20) = CONST 
    0x13ed: v13ed(0x40) = ADD v13eb(0x20), v13e7(0x20)
    0x13ee: v13ee(0x0) = CONST 
    0x13f0: v13f0 = SHA3 v13ee(0x0), v13ed(0x40)
    0x13f3: SSTORE v13f0, v1373_0
    0x13f6: v13f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140b: v140b = AND v13f6(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x140d: v140d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1422: v1422 = AND v140d(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x1423: v1423(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1445: v1445(0x40) = CONST 
    0x1447: v1447 = MLOAD v1445(0x40)
    0x144b: MSTORE v1447, v363
    0x144c: v144c(0x20) = CONST 
    0x144e: v144e = ADD v144c(0x20), v1447
    0x1452: v1452(0x40) = CONST 
    0x1454: v1454 = MLOAD v1452(0x40)
    0x1457: v1457 = SUB v144e, v1454
    0x1459: LOG3 v1454, v1457, v1423(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1422, v140b
    0x145a: v145a(0x1) = CONST 
    0x1465: JUMP v316(0x373)

    Begin block 0x373
    prev=[0x1374], succ=[]
    =================================
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = ISZERO v145a(0x1)
    0x37a: v37a = ISZERO v379
    0x37b: v37b = ISZERO v37a
    0x37c: v37c = ISZERO v37b
    0x37e: MSTORE v376, v37c
    0x37f: v37f(0x20) = CONST 
    0x381: v381 = ADD v37f(0x20), v376
    0x385: v385(0x40) = CONST 
    0x387: v387 = MLOAD v385(0x40)
    0x38a: v38a = SUB v381, v387
    0x38c: RETURN v387, v38a

}

function releaseTimeOf(address)() public {
    Begin block 0x38d
    prev=[], succ=[0x395, 0x399]
    =================================
    0x38e: v38e = CALLVALUE 
    0x390: v390 = ISZERO v38e
    0x391: v391(0x399) = CONST 
    0x394: JUMPI v391(0x399), v390

    Begin block 0x395
    prev=[0x38d], succ=[]
    =================================
    0x395: v395(0x0) = CONST 
    0x398: REVERT v395(0x0), v395(0x0)

    Begin block 0x399
    prev=[0x38d], succ=[0x3ce]
    =================================
    0x39b: v39b(0x3ce) = CONST 
    0x39e: v39e(0x4) = CONST 
    0x3a1: v3a1 = CALLDATASIZE 
    0x3a2: v3a2 = SUB v3a1, v39e(0x4)
    0x3a4: v3a4 = ADD v39e(0x4), v3a2
    0x3a8: v3a8 = CALLDATALOAD v39e(0x4)
    0x3a9: v3a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3be: v3be = AND v3a9(0xffffffffffffffffffffffffffffffffffffffff), v3a8
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2(0x24) = ADD v3c0(0x20), v39e(0x4)
    0x3ca: v3ca(0x1466) = CONST 
    0x3cd: v3cd_0 = CALLPRIVATE v3ca(0x1466), v3be, v39b(0x3ce)

    Begin block 0x3ce
    prev=[0x399], succ=[]
    =================================
    0x3cf: v3cf(0x40) = CONST 
    0x3d1: v3d1 = MLOAD v3cf(0x40)
    0x3d5: MSTORE v3d1, v3cd_0
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8 = ADD v3d6(0x20), v3d1
    0x3dc: v3dc(0x40) = CONST 
    0x3de: v3de = MLOAD v3dc(0x40)
    0x3e1: v3e1 = SUB v3d8, v3de
    0x3e3: RETURN v3de, v3e1

}

function decimals()() public {
    Begin block 0x3e4
    prev=[], succ=[0x3ec, 0x3f0]
    =================================
    0x3e5: v3e5 = CALLVALUE 
    0x3e7: v3e7 = ISZERO v3e5
    0x3e8: v3e8(0x3f0) = CONST 
    0x3eb: JUMPI v3e8(0x3f0), v3e7

    Begin block 0x3ec
    prev=[0x3e4], succ=[]
    =================================
    0x3ec: v3ec(0x0) = CONST 
    0x3ef: REVERT v3ec(0x0), v3ec(0x0)

    Begin block 0x3f0
    prev=[0x3e4], succ=[0x14b2]
    =================================
    0x3f2: v3f2(0x3f9) = CONST 
    0x3f5: v3f5(0x14b2) = CONST 
    0x3f8: JUMP v3f5(0x14b2)

    Begin block 0x14b2
    prev=[0x3f0], succ=[0x3f9]
    =================================
    0x14b3: v14b3(0x0) = CONST 
    0x14b5: v14b5(0x5) = CONST 
    0x14b7: v14b7(0x0) = CONST 
    0x14ba: v14ba = SLOAD v14b5(0x5)
    0x14bc: v14bc(0x100) = CONST 
    0x14bf: v14bf(0x1) = EXP v14bc(0x100), v14b7(0x0)
    0x14c1: v14c1 = DIV v14ba, v14bf(0x1)
    0x14c2: v14c2(0xff) = CONST 
    0x14c4: v14c4 = AND v14c2(0xff), v14c1
    0x14c8: JUMP v3f2(0x3f9)

    Begin block 0x3f9
    prev=[0x14b2], succ=[]
    =================================
    0x3fa: v3fa(0x40) = CONST 
    0x3fc: v3fc = MLOAD v3fa(0x40)
    0x3ff: v3ff(0xff) = CONST 
    0x401: v401 = AND v3ff(0xff), v14c4
    0x402: v402(0xff) = CONST 
    0x404: v404 = AND v402(0xff), v401
    0x406: MSTORE v3fc, v404
    0x407: v407(0x20) = CONST 
    0x409: v409 = ADD v407(0x20), v3fc
    0x40d: v40d(0x40) = CONST 
    0x40f: v40f = MLOAD v40d(0x40)
    0x412: v412 = SUB v409, v40f
    0x414: RETURN v40f, v412

}

function releaseLockedBalance()() public {
    Begin block 0x415
    prev=[], succ=[0x41d, 0x421]
    =================================
    0x416: v416 = CALLVALUE 
    0x418: v418 = ISZERO v416
    0x419: v419(0x421) = CONST 
    0x41c: JUMPI v419(0x421), v418

    Begin block 0x41d
    prev=[0x415], succ=[]
    =================================
    0x41d: v41d(0x0) = CONST 
    0x420: REVERT v41d(0x0), v41d(0x0)

    Begin block 0x421
    prev=[0x415], succ=[0x14c9]
    =================================
    0x423: v423(0x42a) = CONST 
    0x426: v426(0x14c9) = CONST 
    0x429: JUMP v426(0x14c9)

    Begin block 0x14c9
    prev=[0x421], succ=[0x1506, 0x1513]
    =================================
    0x14ca: v14ca(0x0) = CONST 
    0x14cc: v14cc = CALLER 
    0x14d0: v14d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e5: v14e5 = AND v14d0(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x14e6: v14e6(0x0) = CONST 
    0x14e8: v14e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fd: v14fd(0x0) = AND v14e8(0xffffffffffffffffffffffffffffffffffffffff), v14e6(0x0)
    0x14fe: v14fe = EQ v14fd(0x0), v14e5
    0x14ff: v14ff = ISZERO v14fe
    0x1501: v1501 = ISZERO v14ff
    0x1502: v1502(0x1513) = CONST 
    0x1505: JUMPI v1502(0x1513), v1501

    Begin block 0x1506
    prev=[0x14c9], succ=[0x1511]
    =================================
    0x1507: v1507(0x0) = CONST 
    0x1509: v1509(0x1511) = CONST 
    0x150d: v150d(0x168a) = CONST 
    0x1510: v1510_0 = CALLPRIVATE v150d(0x168a), v14cc, v1509(0x1511)

    Begin block 0x1511
    prev=[0x1506], succ=[0x1513]
    =================================
    0x1512: v1512 = GT v1510_0, v1507(0x0)
    0xf844: vf844(0x1513) = CONST 
    0xf864: JUMP vf844(0x1513)

    Begin block 0x1513
    prev=[0x14c9, 0x1511], succ=[0x151a, 0x1527]
    =================================
    0x1513_0x0: v1513_0 = PHI v14ff, v1512
    0x1515: v1515 = ISZERO v1513_0
    0x1516: v1516(0x1527) = CONST 
    0x1519: JUMPI v1516(0x1527), v1515

    Begin block 0x151a
    prev=[0x1513], succ=[0x1524]
    =================================
    0x151b: v151b = TIMESTAMP 
    0x151c: v151c(0x1524) = CONST 
    0x1520: v1520(0x1466) = CONST 
    0x1523: v1523_0 = CALLPRIVATE v1520(0x1466), v14cc, v151c(0x1524)

    Begin block 0x1524
    prev=[0x151a], succ=[0x1527]
    =================================
    0x1525: v1525 = GT v1523_0, v151b
    0x1526: v1526 = ISZERO v1525
    0x10244: v10244(0x1527) = CONST 
    0x10264: JUMP v10244(0x1527)

    Begin block 0x1527
    prev=[0x1513, 0x1524], succ=[0x152e, 0x1532]
    =================================
    0x1527_0x0: v1527_0 = PHI v14ff, v1512, v1526
    0x1528: v1528 = ISZERO v1527_0
    0x1529: v1529 = ISZERO v1528
    0x152a: v152a(0x1532) = CONST 
    0x152d: JUMPI v152a(0x1532), v1529

    Begin block 0x152e
    prev=[0x1527], succ=[]
    =================================
    0x152e: v152e(0x0) = CONST 
    0x1531: REVERT v152e(0x0), v152e(0x0)

    Begin block 0x1532
    prev=[0x1527], succ=[0x153f]
    =================================
    0x1533: v1533(0x1544) = CONST 
    0x1537: v1537(0x153f) = CONST 
    0x153b: v153b(0x168a) = CONST 
    0x153e: v153e_0 = CALLPRIVATE v153b(0x168a), v14cc, v1537(0x153f)

    Begin block 0x153f
    prev=[0x1532], succ=[0x2b6f]
    =================================
    0x1540: v1540(0x2b6f) = CONST 
    0x1543: JUMP v1540(0x2b6f)

    Begin block 0x2b6f
    prev=[0x153f], succ=[0x2bb8]
    =================================
    0x2b70: v2b70(0x2bb8) = CONST 
    0x2b73: v2b73(0x9) = CONST 
    0x2b75: v2b75(0x0) = CONST 
    0x2b78: v2b78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b8d: v2b8d = AND v2b78(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x2b8e: v2b8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ba3: v2ba3 = AND v2b8e(0xffffffffffffffffffffffffffffffffffffffff), v2b8d
    0x2ba5: MSTORE v2b75(0x0), v2ba3
    0x2ba6: v2ba6(0x20) = CONST 
    0x2ba8: v2ba8(0x20) = ADD v2ba6(0x20), v2b75(0x0)
    0x2bab: MSTORE v2ba8(0x20), v2b73(0x9)
    0x2bac: v2bac(0x20) = CONST 
    0x2bae: v2bae(0x40) = ADD v2bac(0x20), v2ba8(0x20)
    0x2baf: v2baf(0x0) = CONST 
    0x2bb1: v2bb1 = SHA3 v2baf(0x0), v2bae(0x40)
    0x2bb2: v2bb2 = SLOAD v2bb1
    0x2bb4: v2bb4(0x2a95) = CONST 
    0x2bb7: v2bb7_0 = CALLPRIVATE v2bb4(0x2a95), v153e_0, v2bb2, v2b70(0x2bb8)

    Begin block 0x2bb8
    prev=[0x2b6f], succ=[0x1544]
    =================================
    0x2bb9: v2bb9(0x9) = CONST 
    0x2bbb: v2bbb(0x0) = CONST 
    0x2bbe: v2bbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bd3: v2bd3 = AND v2bbe(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x2bd4: v2bd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2be9: v2be9 = AND v2bd4(0xffffffffffffffffffffffffffffffffffffffff), v2bd3
    0x2beb: MSTORE v2bbb(0x0), v2be9
    0x2bec: v2bec(0x20) = CONST 
    0x2bee: v2bee(0x20) = ADD v2bec(0x20), v2bbb(0x0)
    0x2bf1: MSTORE v2bee(0x20), v2bb9(0x9)
    0x2bf2: v2bf2(0x20) = CONST 
    0x2bf4: v2bf4(0x40) = ADD v2bf2(0x20), v2bee(0x20)
    0x2bf5: v2bf5(0x0) = CONST 
    0x2bf7: v2bf7 = SHA3 v2bf5(0x0), v2bf4(0x40)
    0x2bfa: SSTORE v2bf7, v2bb7_0
    0x2bfe: JUMP v1533(0x1544)

    Begin block 0x1544
    prev=[0x2bb8], succ=[0x1553]
    =================================
    0x1545: v1545(0x1558) = CONST 
    0x1548: v1548(0x1) = CONST 
    0x154a: v154a = SLOAD v1548(0x1)
    0x154b: v154b(0x1553) = CONST 
    0x154f: v154f(0x168a) = CONST 
    0x1552: v1552_0 = CALLPRIVATE v154f(0x168a), v14cc, v154b(0x1553)

    Begin block 0x1553
    prev=[0x1544], succ=[0x1558]
    =================================
    0x1554: v1554(0x2b56) = CONST 
    0x1557: v1557_0 = CALLPRIVATE v1554(0x2b56), v1552_0, v154a, v1545(0x1558)

    Begin block 0x1558
    prev=[0x1553], succ=[0x15e2]
    =================================
    0x1559: v1559(0x1) = CONST 
    0x155d: SSTORE v1559(0x1), v1557_0
    0x1560: v1560(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1575: v1575 = AND v1560(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x1576: v1576(0xf2a470701c29165d36d10c35e36dac1dc397594484071f35785a55c8589be0fa) = CONST 
    0x1597: v1597(0x2) = CONST 
    0x1599: v1599(0x0) = CONST 
    0x159c: v159c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b1: v15b1 = AND v159c(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x15b2: v15b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c7: v15c7 = AND v15b2(0xffffffffffffffffffffffffffffffffffffffff), v15b1
    0x15c9: MSTORE v1599(0x0), v15c7
    0x15ca: v15ca(0x20) = CONST 
    0x15cc: v15cc(0x20) = ADD v15ca(0x20), v1599(0x0)
    0x15cf: MSTORE v15cc(0x20), v1597(0x2)
    0x15d0: v15d0(0x20) = CONST 
    0x15d2: v15d2(0x40) = ADD v15d0(0x20), v15cc(0x20)
    0x15d3: v15d3(0x0) = CONST 
    0x15d5: v15d5 = SHA3 v15d3(0x0), v15d2(0x40)
    0x15d6: v15d6(0x4) = CONST 
    0x15d8: v15d8 = ADD v15d6(0x4), v15d5
    0x15d9: v15d9 = SLOAD v15d8
    0x15da: v15da(0x15e2) = CONST 
    0x15de: v15de(0x168a) = CONST 
    0x15e1: v15e1_0 = CALLPRIVATE v15de(0x168a), v14cc, v15da(0x15e2)

    Begin block 0x15e2
    prev=[0x1558], succ=[0x42a]
    =================================
    0x15e3: v15e3(0x40) = CONST 
    0x15e5: v15e5 = MLOAD v15e3(0x40)
    0x15e9: MSTORE v15e5, v15d9
    0x15ea: v15ea(0x20) = CONST 
    0x15ec: v15ec = ADD v15ea(0x20), v15e5
    0x15ef: MSTORE v15ec, v15e1_0
    0x15f0: v15f0(0x20) = CONST 
    0x15f2: v15f2 = ADD v15f0(0x20), v15ec
    0x15f7: v15f7(0x40) = CONST 
    0x15f9: v15f9 = MLOAD v15f7(0x40)
    0x15fc: v15fc = SUB v15f2, v15f9
    0x15fe: LOG2 v15f9, v15fc, v1576(0xf2a470701c29165d36d10c35e36dac1dc397594484071f35785a55c8589be0fa), v1575
    0x15ff: v15ff(0x2) = CONST 
    0x1601: v1601(0x0) = CONST 
    0x1604: v1604(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1619: v1619 = AND v1604(0xffffffffffffffffffffffffffffffffffffffff), v14cc
    0x161a: v161a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162f: v162f = AND v161a(0xffffffffffffffffffffffffffffffffffffffff), v1619
    0x1631: MSTORE v1601(0x0), v162f
    0x1632: v1632(0x20) = CONST 
    0x1634: v1634(0x20) = ADD v1632(0x20), v1601(0x0)
    0x1637: MSTORE v1634(0x20), v15ff(0x2)
    0x1638: v1638(0x20) = CONST 
    0x163a: v163a(0x40) = ADD v1638(0x20), v1634(0x20)
    0x163b: v163b(0x0) = CONST 
    0x163d: v163d = SHA3 v163b(0x0), v163a(0x40)
    0x163e: v163e(0x0) = CONST 
    0x1642: v1642 = ADD v163d, v163e(0x0)
    0x1643: v1643(0x0) = CONST 
    0x1645: v1645(0x100) = CONST 
    0x1648: v1648(0x1) = EXP v1645(0x100), v1643(0x0)
    0x164a: v164a = SLOAD v1642
    0x164c: v164c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1661: v1661(0xffffffffffffffffffffffffffffffffffffffff) = MUL v164c(0xffffffffffffffffffffffffffffffffffffffff), v1648(0x1)
    0x1662: v1662(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1661(0xffffffffffffffffffffffffffffffffffffffff)
    0x1663: v1663 = AND v1662(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v164a
    0x1665: SSTORE v1642, v1663
    0x1666: v1666(0x1) = CONST 
    0x1669: v1669 = ADD v163d, v1666(0x1)
    0x166a: v166a(0x0) = CONST 
    0x166d: SSTORE v1669, v166a(0x0)
    0x166e: v166e(0x2) = CONST 
    0x1671: v1671 = ADD v163d, v166e(0x2)
    0x1672: v1672(0x0) = CONST 
    0x1675: SSTORE v1671, v1672(0x0)
    0x1676: v1676(0x3) = CONST 
    0x1679: v1679 = ADD v163d, v1676(0x3)
    0x167a: v167a(0x0) = CONST 
    0x167d: SSTORE v1679, v167a(0x0)
    0x167e: v167e(0x4) = CONST 
    0x1681: v1681 = ADD v163d, v167e(0x4)
    0x1682: v1682(0x0) = CONST 
    0x1685: SSTORE v1681, v1682(0x0)
    0x1689: JUMP v423(0x42a)

    Begin block 0x42a
    prev=[0x15e2], succ=[]
    =================================
    0x42b: STOP 

}

function lockedBalanceOf(address)() public {
    Begin block 0x42c
    prev=[], succ=[0x434, 0x438]
    =================================
    0x42d: v42d = CALLVALUE 
    0x42f: v42f = ISZERO v42d
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x42c], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x42c], succ=[0x46d]
    =================================
    0x43a: v43a(0x46d) = CONST 
    0x43d: v43d(0x4) = CONST 
    0x440: v440 = CALLDATASIZE 
    0x441: v441 = SUB v440, v43d(0x4)
    0x443: v443 = ADD v43d(0x4), v441
    0x447: v447 = CALLDATALOAD v43d(0x4)
    0x448: v448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x45d: v45d = AND v448(0xffffffffffffffffffffffffffffffffffffffff), v447
    0x45f: v45f(0x20) = CONST 
    0x461: v461(0x24) = ADD v45f(0x20), v43d(0x4)
    0x469: v469(0x168a) = CONST 
    0x46c: v46c_0 = CALLPRIVATE v469(0x168a), v45d, v43a(0x46d)

    Begin block 0x46d
    prev=[0x438], succ=[]
    =================================
    0x46e: v46e(0x40) = CONST 
    0x470: v470 = MLOAD v46e(0x40)
    0x474: MSTORE v470, v46c_0
    0x475: v475(0x20) = CONST 
    0x477: v477 = ADD v475(0x20), v470
    0x47b: v47b(0x40) = CONST 
    0x47d: v47d = MLOAD v47b(0x40)
    0x480: v480 = SUB v477, v47d
    0x482: RETURN v47d, v480

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x483
    prev=[], succ=[0x48b, 0x48f]
    =================================
    0x484: v484 = CALLVALUE 
    0x486: v486 = ISZERO v484
    0x487: v487(0x48f) = CONST 
    0x48a: JUMPI v487(0x48f), v486

    Begin block 0x48b
    prev=[0x483], succ=[]
    =================================
    0x48b: v48b(0x0) = CONST 
    0x48e: REVERT v48b(0x0), v48b(0x0)

    Begin block 0x48f
    prev=[0x483], succ=[0x16d6]
    =================================
    0x491: v491(0x4ce) = CONST 
    0x494: v494(0x4) = CONST 
    0x497: v497 = CALLDATASIZE 
    0x498: v498 = SUB v497, v494(0x4)
    0x49a: v49a = ADD v494(0x4), v498
    0x49e: v49e = CALLDATALOAD v494(0x4)
    0x49f: v49f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4b4: v4b4 = AND v49f(0xffffffffffffffffffffffffffffffffffffffff), v49e
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: v4b8(0x24) = ADD v4b6(0x20), v494(0x4)
    0x4be: v4be = CALLDATALOAD v4b8(0x24)
    0x4c0: v4c0(0x20) = CONST 
    0x4c2: v4c2(0x44) = ADD v4c0(0x20), v4b8(0x24)
    0x4ca: v4ca(0x16d6) = CONST 
    0x4cd: JUMP v4ca(0x16d6)

    Begin block 0x16d6
    prev=[0x48f], succ=[0x1761, 0x17e7]
    =================================
    0x16d7: v16d7(0x0) = CONST 
    0x16da: v16da(0xa) = CONST 
    0x16dc: v16dc(0x0) = CONST 
    0x16de: v16de = CALLER 
    0x16df: v16df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f4: v16f4 = AND v16df(0xffffffffffffffffffffffffffffffffffffffff), v16de
    0x16f5: v16f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170a: v170a = AND v16f5(0xffffffffffffffffffffffffffffffffffffffff), v16f4
    0x170c: MSTORE v16dc(0x0), v170a
    0x170d: v170d(0x20) = CONST 
    0x170f: v170f(0x20) = ADD v170d(0x20), v16dc(0x0)
    0x1712: MSTORE v170f(0x20), v16da(0xa)
    0x1713: v1713(0x20) = CONST 
    0x1715: v1715(0x40) = ADD v1713(0x20), v170f(0x20)
    0x1716: v1716(0x0) = CONST 
    0x1718: v1718 = SHA3 v1716(0x0), v1715(0x40)
    0x1719: v1719(0x0) = CONST 
    0x171c: v171c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1731: v1731 = AND v171c(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x1732: v1732(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1747: v1747 = AND v1732(0xffffffffffffffffffffffffffffffffffffffff), v1731
    0x1749: MSTORE v1719(0x0), v1747
    0x174a: v174a(0x20) = CONST 
    0x174c: v174c(0x20) = ADD v174a(0x20), v1719(0x0)
    0x174f: MSTORE v174c(0x20), v1718
    0x1750: v1750(0x20) = CONST 
    0x1752: v1752(0x40) = ADD v1750(0x20), v174c(0x20)
    0x1753: v1753(0x0) = CONST 
    0x1755: v1755 = SHA3 v1753(0x0), v1752(0x40)
    0x1756: v1756 = SLOAD v1755
    0x175b: v175b = GT v4be, v1756
    0x175c: v175c = ISZERO v175b
    0x175d: v175d(0x17e7) = CONST 
    0x1760: JUMPI v175d(0x17e7), v175c

    Begin block 0x1761
    prev=[0x16d6], succ=[0x1872]
    =================================
    0x1761: v1761(0x0) = CONST 
    0x1763: v1763(0xa) = CONST 
    0x1765: v1765(0x0) = CONST 
    0x1767: v1767 = CALLER 
    0x1768: v1768(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177d: v177d = AND v1768(0xffffffffffffffffffffffffffffffffffffffff), v1767
    0x177e: v177e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1793: v1793 = AND v177e(0xffffffffffffffffffffffffffffffffffffffff), v177d
    0x1795: MSTORE v1765(0x0), v1793
    0x1796: v1796(0x20) = CONST 
    0x1798: v1798(0x20) = ADD v1796(0x20), v1765(0x0)
    0x179b: MSTORE v1798(0x20), v1763(0xa)
    0x179c: v179c(0x20) = CONST 
    0x179e: v179e(0x40) = ADD v179c(0x20), v1798(0x20)
    0x179f: v179f(0x0) = CONST 
    0x17a1: v17a1 = SHA3 v179f(0x0), v179e(0x40)
    0x17a2: v17a2(0x0) = CONST 
    0x17a5: v17a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ba: v17ba = AND v17a5(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x17bb: v17bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d0: v17d0 = AND v17bb(0xffffffffffffffffffffffffffffffffffffffff), v17ba
    0x17d2: MSTORE v17a2(0x0), v17d0
    0x17d3: v17d3(0x20) = CONST 
    0x17d5: v17d5(0x20) = ADD v17d3(0x20), v17a2(0x0)
    0x17d8: MSTORE v17d5(0x20), v17a1
    0x17d9: v17d9(0x20) = CONST 
    0x17db: v17db(0x40) = ADD v17d9(0x20), v17d5(0x20)
    0x17dc: v17dc(0x0) = CONST 
    0x17de: v17de = SHA3 v17dc(0x0), v17db(0x40)
    0x17e1: SSTORE v17de, v1761(0x0)
    0x17e3: v17e3(0x1872) = CONST 
    0x17e6: JUMP v17e3(0x1872)

    Begin block 0x1872
    prev=[0x1761, 0x17f1], succ=[0x4ce]
    =================================
    0x1874: v1874(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1889: v1889 = AND v1874(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x188a: v188a = CALLER 
    0x188b: v188b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a0: v18a0 = AND v188b(0xffffffffffffffffffffffffffffffffffffffff), v188a
    0x18a1: v18a1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x18c2: v18c2(0xa) = CONST 
    0x18c4: v18c4(0x0) = CONST 
    0x18c6: v18c6 = CALLER 
    0x18c7: v18c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18dc: v18dc = AND v18c7(0xffffffffffffffffffffffffffffffffffffffff), v18c6
    0x18dd: v18dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f2: v18f2 = AND v18dd(0xffffffffffffffffffffffffffffffffffffffff), v18dc
    0x18f4: MSTORE v18c4(0x0), v18f2
    0x18f5: v18f5(0x20) = CONST 
    0x18f7: v18f7(0x20) = ADD v18f5(0x20), v18c4(0x0)
    0x18fa: MSTORE v18f7(0x20), v18c2(0xa)
    0x18fb: v18fb(0x20) = CONST 
    0x18fd: v18fd(0x40) = ADD v18fb(0x20), v18f7(0x20)
    0x18fe: v18fe(0x0) = CONST 
    0x1900: v1900 = SHA3 v18fe(0x0), v18fd(0x40)
    0x1901: v1901(0x0) = CONST 
    0x1904: v1904(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1919: v1919 = AND v1904(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x191a: v191a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x192f: v192f = AND v191a(0xffffffffffffffffffffffffffffffffffffffff), v1919
    0x1931: MSTORE v1901(0x0), v192f
    0x1932: v1932(0x20) = CONST 
    0x1934: v1934(0x20) = ADD v1932(0x20), v1901(0x0)
    0x1937: MSTORE v1934(0x20), v1900
    0x1938: v1938(0x20) = CONST 
    0x193a: v193a(0x40) = ADD v1938(0x20), v1934(0x20)
    0x193b: v193b(0x0) = CONST 
    0x193d: v193d = SHA3 v193b(0x0), v193a(0x40)
    0x193e: v193e = SLOAD v193d
    0x193f: v193f(0x40) = CONST 
    0x1941: v1941 = MLOAD v193f(0x40)
    0x1945: MSTORE v1941, v193e
    0x1946: v1946(0x20) = CONST 
    0x1948: v1948 = ADD v1946(0x20), v1941
    0x194c: v194c(0x40) = CONST 
    0x194e: v194e = MLOAD v194c(0x40)
    0x1951: v1951 = SUB v1948, v194e
    0x1953: LOG3 v194e, v1951, v18a1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v18a0, v1889
    0x1954: v1954(0x1) = CONST 
    0x195d: JUMP v491(0x4ce)

    Begin block 0x4ce
    prev=[0x1872], succ=[]
    =================================
    0x4cf: v4cf(0x40) = CONST 
    0x4d1: v4d1 = MLOAD v4cf(0x40)
    0x4d4: v4d4 = ISZERO v1954(0x1)
    0x4d5: v4d5 = ISZERO v4d4
    0x4d6: v4d6 = ISZERO v4d5
    0x4d7: v4d7 = ISZERO v4d6
    0x4d9: MSTORE v4d1, v4d7
    0x4da: v4da(0x20) = CONST 
    0x4dc: v4dc = ADD v4da(0x20), v4d1
    0x4e0: v4e0(0x40) = CONST 
    0x4e2: v4e2 = MLOAD v4e0(0x40)
    0x4e5: v4e5 = SUB v4dc, v4e2
    0x4e7: RETURN v4e2, v4e5

    Begin block 0x17e7
    prev=[0x16d6], succ=[0x17f1]
    =================================
    0x17e8: v17e8(0x17f1) = CONST 
    0x17ed: v17ed(0x2b56) = CONST 
    0x17f0: v17f0_0 = CALLPRIVATE v17ed(0x2b56), v4be, v1756, v17e8(0x17f1)

    Begin block 0x17f1
    prev=[0x17e7], succ=[0x1872]
    =================================
    0x17f2: v17f2(0xa) = CONST 
    0x17f4: v17f4(0x0) = CONST 
    0x17f6: v17f6 = CALLER 
    0x17f7: v17f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180c: v180c = AND v17f7(0xffffffffffffffffffffffffffffffffffffffff), v17f6
    0x180d: v180d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1822: v1822 = AND v180d(0xffffffffffffffffffffffffffffffffffffffff), v180c
    0x1824: MSTORE v17f4(0x0), v1822
    0x1825: v1825(0x20) = CONST 
    0x1827: v1827(0x20) = ADD v1825(0x20), v17f4(0x0)
    0x182a: MSTORE v1827(0x20), v17f2(0xa)
    0x182b: v182b(0x20) = CONST 
    0x182d: v182d(0x40) = ADD v182b(0x20), v1827(0x20)
    0x182e: v182e(0x0) = CONST 
    0x1830: v1830 = SHA3 v182e(0x0), v182d(0x40)
    0x1831: v1831(0x0) = CONST 
    0x1834: v1834(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1849: v1849 = AND v1834(0xffffffffffffffffffffffffffffffffffffffff), v4b4
    0x184a: v184a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x185f: v185f = AND v184a(0xffffffffffffffffffffffffffffffffffffffff), v1849
    0x1861: MSTORE v1831(0x0), v185f
    0x1862: v1862(0x20) = CONST 
    0x1864: v1864(0x20) = ADD v1862(0x20), v1831(0x0)
    0x1867: MSTORE v1864(0x20), v1830
    0x1868: v1868(0x20) = CONST 
    0x186a: v186a(0x40) = ADD v1868(0x20), v1864(0x20)
    0x186b: v186b(0x0) = CONST 
    0x186d: v186d = SHA3 v186b(0x0), v186a(0x40)
    0x1870: SSTORE v186d, v17f0_0
    0x10c44: v10c44(0x1872) = CONST 
    0x10c64: JUMP v10c44(0x1872)

}

function balanceOf(address)() public {
    Begin block 0x4e8
    prev=[], succ=[0x4f0, 0x4f4]
    =================================
    0x4e9: v4e9 = CALLVALUE 
    0x4eb: v4eb = ISZERO v4e9
    0x4ec: v4ec(0x4f4) = CONST 
    0x4ef: JUMPI v4ec(0x4f4), v4eb

    Begin block 0x4f0
    prev=[0x4e8], succ=[]
    =================================
    0x4f0: v4f0(0x0) = CONST 
    0x4f3: REVERT v4f0(0x0), v4f0(0x0)

    Begin block 0x4f4
    prev=[0x4e8], succ=[0x529]
    =================================
    0x4f6: v4f6(0x529) = CONST 
    0x4f9: v4f9(0x4) = CONST 
    0x4fc: v4fc = CALLDATASIZE 
    0x4fd: v4fd = SUB v4fc, v4f9(0x4)
    0x4ff: v4ff = ADD v4f9(0x4), v4fd
    0x503: v503 = CALLDATALOAD v4f9(0x4)
    0x504: v504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x519: v519 = AND v504(0xffffffffffffffffffffffffffffffffffffffff), v503
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x24) = ADD v51b(0x20), v4f9(0x4)
    0x525: v525(0x195e) = CONST 
    0x528: v528_0 = CALLPRIVATE v525(0x195e), v519, v4f6(0x529)

    Begin block 0x529
    prev=[0x4f4], succ=[]
    =================================
    0x52a: v52a(0x40) = CONST 
    0x52c: v52c = MLOAD v52a(0x40)
    0x530: MSTORE v52c, v528_0
    0x531: v531(0x20) = CONST 
    0x533: v533 = ADD v531(0x20), v52c
    0x537: v537(0x40) = CONST 
    0x539: v539 = MLOAD v537(0x40)
    0x53c: v53c = SUB v533, v539
    0x53e: RETURN v539, v53c

}

function changeFundsWallet(address)() public {
    Begin block 0x53f
    prev=[], succ=[0x547, 0x54b]
    =================================
    0x540: v540 = CALLVALUE 
    0x542: v542 = ISZERO v540
    0x543: v543(0x54b) = CONST 
    0x546: JUMPI v543(0x54b), v542

    Begin block 0x547
    prev=[0x53f], succ=[]
    =================================
    0x547: v547(0x0) = CONST 
    0x54a: REVERT v547(0x0), v547(0x0)

    Begin block 0x54b
    prev=[0x53f], succ=[0x19a7]
    =================================
    0x54d: v54d(0x580) = CONST 
    0x550: v550(0x4) = CONST 
    0x553: v553 = CALLDATASIZE 
    0x554: v554 = SUB v553, v550(0x4)
    0x556: v556 = ADD v550(0x4), v554
    0x55a: v55a = CALLDATALOAD v550(0x4)
    0x55b: v55b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x570: v570 = AND v55b(0xffffffffffffffffffffffffffffffffffffffff), v55a
    0x572: v572(0x20) = CONST 
    0x574: v574(0x24) = ADD v572(0x20), v550(0x4)
    0x57c: v57c(0x19a7) = CONST 
    0x57f: JUMP v57c(0x19a7)

    Begin block 0x19a7
    prev=[0x54b], succ=[0x19ff, 0x1a06]
    =================================
    0x19a8: v19a8(0x7) = CONST 
    0x19aa: v19aa(0x0) = CONST 
    0x19ad: v19ad = SLOAD v19a8(0x7)
    0x19af: v19af(0x100) = CONST 
    0x19b2: v19b2(0x1) = EXP v19af(0x100), v19aa(0x0)
    0x19b4: v19b4 = DIV v19ad, v19b2(0x1)
    0x19b5: v19b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ca: v19ca = AND v19b5(0xffffffffffffffffffffffffffffffffffffffff), v19b4
    0x19cb: v19cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e0: v19e0 = AND v19cb(0xffffffffffffffffffffffffffffffffffffffff), v19ca
    0x19e1: v19e1 = CALLER 
    0x19e2: v19e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19f7: v19f7 = AND v19e2(0xffffffffffffffffffffffffffffffffffffffff), v19e1
    0x19f8: v19f8 = EQ v19f7, v19e0
    0x19fa: v19fa = ISZERO v19f8
    0x19fb: v19fb(0x1a06) = CONST 
    0x19fe: JUMPI v19fb(0x1a06), v19fa

    Begin block 0x19ff
    prev=[0x19a7], succ=[0x1a06]
    =================================
    0x1a00: v1a00(0x0) = CONST 
    0x1a02: v1a02(0x8) = CONST 
    0x1a04: v1a04 = SLOAD v1a02(0x8)
    0x1a05: v1a05 = EQ v1a04, v1a00(0x0)
    0x11644: v11644(0x1a06) = CONST 
    0x11664: JUMP v11644(0x1a06)

    Begin block 0x1a06
    prev=[0x19a7, 0x19ff], succ=[0x1a0d, 0x1a11]
    =================================
    0x1a06_0x0: v1a06_0 = PHI v19f8, v1a05
    0x1a07: v1a07 = ISZERO v1a06_0
    0x1a08: v1a08 = ISZERO v1a07
    0x1a09: v1a09(0x1a11) = CONST 
    0x1a0c: JUMPI v1a09(0x1a11), v1a08

    Begin block 0x1a0d
    prev=[0x1a06], succ=[]
    =================================
    0x1a0d: v1a0d(0x0) = CONST 
    0x1a10: REVERT v1a0d(0x0), v1a0d(0x0)

    Begin block 0x1a11
    prev=[0x1a06], succ=[0x580]
    =================================
    0x1a12: v1a12(0x9) = CONST 
    0x1a14: v1a14(0x0) = CONST 
    0x1a16: v1a16(0x7) = CONST 
    0x1a18: v1a18(0x0) = CONST 
    0x1a1b: v1a1b = SLOAD v1a16(0x7)
    0x1a1d: v1a1d(0x100) = CONST 
    0x1a20: v1a20(0x1) = EXP v1a1d(0x100), v1a18(0x0)
    0x1a22: v1a22 = DIV v1a1b, v1a20(0x1)
    0x1a23: v1a23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a38: v1a38 = AND v1a23(0xffffffffffffffffffffffffffffffffffffffff), v1a22
    0x1a39: v1a39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4e: v1a4e = AND v1a39(0xffffffffffffffffffffffffffffffffffffffff), v1a38
    0x1a4f: v1a4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a64: v1a64 = AND v1a4f(0xffffffffffffffffffffffffffffffffffffffff), v1a4e
    0x1a66: MSTORE v1a14(0x0), v1a64
    0x1a67: v1a67(0x20) = CONST 
    0x1a69: v1a69(0x20) = ADD v1a67(0x20), v1a14(0x0)
    0x1a6c: MSTORE v1a69(0x20), v1a12(0x9)
    0x1a6d: v1a6d(0x20) = CONST 
    0x1a6f: v1a6f(0x40) = ADD v1a6d(0x20), v1a69(0x20)
    0x1a70: v1a70(0x0) = CONST 
    0x1a72: v1a72 = SHA3 v1a70(0x0), v1a6f(0x40)
    0x1a73: v1a73 = SLOAD v1a72
    0x1a74: v1a74(0x9) = CONST 
    0x1a76: v1a76(0x0) = CONST 
    0x1a79: v1a79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a8e: v1a8e = AND v1a79(0xffffffffffffffffffffffffffffffffffffffff), v570
    0x1a8f: v1a8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa4: v1aa4 = AND v1a8f(0xffffffffffffffffffffffffffffffffffffffff), v1a8e
    0x1aa6: MSTORE v1a76(0x0), v1aa4
    0x1aa7: v1aa7(0x20) = CONST 
    0x1aa9: v1aa9(0x20) = ADD v1aa7(0x20), v1a76(0x0)
    0x1aac: MSTORE v1aa9(0x20), v1a74(0x9)
    0x1aad: v1aad(0x20) = CONST 
    0x1aaf: v1aaf(0x40) = ADD v1aad(0x20), v1aa9(0x20)
    0x1ab0: v1ab0(0x0) = CONST 
    0x1ab2: v1ab2 = SHA3 v1ab0(0x0), v1aaf(0x40)
    0x1ab5: SSTORE v1ab2, v1a73
    0x1ab7: v1ab7(0x0) = CONST 
    0x1ab9: v1ab9(0x9) = CONST 
    0x1abb: v1abb(0x0) = CONST 
    0x1abd: v1abd(0x7) = CONST 
    0x1abf: v1abf(0x0) = CONST 
    0x1ac2: v1ac2 = SLOAD v1abd(0x7)
    0x1ac4: v1ac4(0x100) = CONST 
    0x1ac7: v1ac7(0x1) = EXP v1ac4(0x100), v1abf(0x0)
    0x1ac9: v1ac9 = DIV v1ac2, v1ac7(0x1)
    0x1aca: v1aca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1adf: v1adf = AND v1aca(0xffffffffffffffffffffffffffffffffffffffff), v1ac9
    0x1ae0: v1ae0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1af5: v1af5 = AND v1ae0(0xffffffffffffffffffffffffffffffffffffffff), v1adf
    0x1af6: v1af6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b0b: v1b0b = AND v1af6(0xffffffffffffffffffffffffffffffffffffffff), v1af5
    0x1b0d: MSTORE v1abb(0x0), v1b0b
    0x1b0e: v1b0e(0x20) = CONST 
    0x1b10: v1b10(0x20) = ADD v1b0e(0x20), v1abb(0x0)
    0x1b13: MSTORE v1b10(0x20), v1ab9(0x9)
    0x1b14: v1b14(0x20) = CONST 
    0x1b16: v1b16(0x40) = ADD v1b14(0x20), v1b10(0x20)
    0x1b17: v1b17(0x0) = CONST 
    0x1b19: v1b19 = SHA3 v1b17(0x0), v1b16(0x40)
    0x1b1c: SSTORE v1b19, v1ab7(0x0)
    0x1b1f: v1b1f(0x7) = CONST 
    0x1b21: v1b21(0x0) = CONST 
    0x1b23: v1b23(0x100) = CONST 
    0x1b26: v1b26(0x1) = EXP v1b23(0x100), v1b21(0x0)
    0x1b28: v1b28 = SLOAD v1b1f(0x7)
    0x1b2a: v1b2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b3f: v1b3f(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1b2a(0xffffffffffffffffffffffffffffffffffffffff), v1b26(0x1)
    0x1b40: v1b40(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b3f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b41: v1b41 = AND v1b40(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1b28
    0x1b44: v1b44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b59: v1b59 = AND v1b44(0xffffffffffffffffffffffffffffffffffffffff), v570
    0x1b5a: v1b5a = MUL v1b59, v1b26(0x1)
    0x1b5b: v1b5b = OR v1b5a, v1b41
    0x1b5d: SSTORE v1b1f(0x7), v1b5b
    0x1b5f: v1b5f(0x1) = CONST 
    0x1b61: v1b61(0x8) = CONST 
    0x1b65: SSTORE v1b61(0x8), v1b5f(0x1)
    0x1b68: JUMP v54d(0x580)

    Begin block 0x580
    prev=[0x1a11], succ=[]
    =================================
    0x581: STOP 

}

function owner()() public {
    Begin block 0x582
    prev=[], succ=[0x58a, 0x58e]
    =================================
    0x583: v583 = CALLVALUE 
    0x585: v585 = ISZERO v583
    0x586: v586(0x58e) = CONST 
    0x589: JUMPI v586(0x58e), v585

    Begin block 0x58a
    prev=[0x582], succ=[]
    =================================
    0x58a: v58a(0x0) = CONST 
    0x58d: REVERT v58a(0x0), v58a(0x0)

    Begin block 0x58e
    prev=[0x582], succ=[0x1b69]
    =================================
    0x590: v590(0x597) = CONST 
    0x593: v593(0x1b69) = CONST 
    0x596: JUMP v593(0x1b69)

    Begin block 0x1b69
    prev=[0x58e], succ=[0x597]
    =================================
    0x1b6a: v1b6a(0x0) = CONST 
    0x1b6e: v1b6e = SLOAD v1b6a(0x0)
    0x1b70: v1b70(0x100) = CONST 
    0x1b73: v1b73(0x1) = EXP v1b70(0x100), v1b6a(0x0)
    0x1b75: v1b75 = DIV v1b6e, v1b73(0x1)
    0x1b76: v1b76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b8b: v1b8b = AND v1b76(0xffffffffffffffffffffffffffffffffffffffff), v1b75
    0x1b8d: JUMP v590(0x597)

    Begin block 0x597
    prev=[0x1b69], succ=[]
    =================================
    0x598: v598(0x40) = CONST 
    0x59a: v59a = MLOAD v598(0x40)
    0x59d: v59d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b2: v5b2 = AND v59d(0xffffffffffffffffffffffffffffffffffffffff), v1b8b
    0x5b3: v5b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c8: v5c8 = AND v5b3(0xffffffffffffffffffffffffffffffffffffffff), v5b2
    0x5ca: MSTORE v59a, v5c8
    0x5cb: v5cb(0x20) = CONST 
    0x5cd: v5cd = ADD v5cb(0x20), v59a
    0x5d1: v5d1(0x40) = CONST 
    0x5d3: v5d3 = MLOAD v5d1(0x40)
    0x5d6: v5d6 = SUB v5cd, v5d3
    0x5d8: RETURN v5d3, v5d6

}

function transferdata(address,uint256,bytes)() public {
    Begin block 0x5d9
    prev=[], succ=[0x1b8e]
    =================================
    0x5da: v5da(0x65d) = CONST 
    0x5dd: v5dd(0x4) = CONST 
    0x5e0: v5e0 = CALLDATASIZE 
    0x5e1: v5e1 = SUB v5e0, v5dd(0x4)
    0x5e3: v5e3 = ADD v5dd(0x4), v5e1
    0x5e7: v5e7 = CALLDATALOAD v5dd(0x4)
    0x5e8: v5e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5fd: v5fd = AND v5e8(0xffffffffffffffffffffffffffffffffffffffff), v5e7
    0x5ff: v5ff(0x20) = CONST 
    0x601: v601(0x24) = ADD v5ff(0x20), v5dd(0x4)
    0x607: v607 = CALLDATALOAD v601(0x24)
    0x609: v609(0x20) = CONST 
    0x60b: v60b(0x44) = ADD v609(0x20), v601(0x24)
    0x611: v611 = CALLDATALOAD v60b(0x44)
    0x613: v613(0x20) = CONST 
    0x615: v615(0x64) = ADD v613(0x20), v60b(0x44)
    0x618: v618 = ADD v5dd(0x4), v611
    0x61a: v61a = CALLDATALOAD v618
    0x61c: v61c(0x20) = CONST 
    0x61e: v61e = ADD v61c(0x20), v618
    0x622: v622(0x1f) = CONST 
    0x624: v624 = ADD v622(0x1f), v61a
    0x625: v625(0x20) = CONST 
    0x629: v629 = DIV v624, v625(0x20)
    0x62a: v62a = MUL v629, v625(0x20)
    0x62b: v62b(0x20) = CONST 
    0x62d: v62d = ADD v62b(0x20), v62a
    0x62e: v62e(0x40) = CONST 
    0x630: v630 = MLOAD v62e(0x40)
    0x633: v633 = ADD v630, v62d
    0x634: v634(0x40) = CONST 
    0x636: MSTORE v634(0x40), v633
    0x63e: MSTORE v630, v61a
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = ADD v63f(0x20), v630
    0x647: CALLDATACOPY v641, v61e, v61a
    0x649: v649 = ADD v641, v61a
    0x659: v659(0x1b8e) = CONST 
    0x65c: JUMP v659(0x1b8e)

    Begin block 0x1b8e
    prev=[0x5d9], succ=[0x1b9a, 0x1b9e]
    =================================
    0x1b8f: v1b8f(0x0) = CONST 
    0x1b93: v1b93 = GT v607, v1b8f(0x0)
    0x1b94: v1b94 = ISZERO v1b93
    0x1b95: v1b95 = ISZERO v1b94
    0x1b96: v1b96(0x1b9e) = CONST 
    0x1b99: JUMPI v1b96(0x1b9e), v1b95

    Begin block 0x1b9a
    prev=[0x1b8e], succ=[]
    =================================
    0x1b9a: v1b9a(0x0) = CONST 
    0x1b9d: REVERT v1b9a(0x0), v1b9a(0x0)

    Begin block 0x1b9e
    prev=[0x1b8e], succ=[0x1ba7]
    =================================
    0x1b9f: v1b9f(0x1ba7) = CONST 
    0x1ba3: v1ba3(0x2b43) = CONST 
    0x1ba6: v1ba6_0 = CALLPRIVATE v1ba3(0x2b43), v5fd, v1b9f(0x1ba7)

    Begin block 0x1ba7
    prev=[0x1b9e], succ=[0x1bad, 0x1cd8]
    =================================
    0x1ba8: v1ba8 = ISZERO v1ba6_0
    0x1ba9: v1ba9(0x1cd8) = CONST 
    0x1bac: JUMPI v1ba9(0x1cd8), v1ba8

    Begin block 0x1bad
    prev=[0x1ba7], succ=[0x1c56]
    =================================
    0x1bb1: v1bb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bc6: v1bc6 = AND v1bb1(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0x1bc7: v1bc7(0xc0ee0b8a) = CONST 
    0x1bcc: v1bcc = CALLER 
    0x1bcf: v1bcf(0x40) = CONST 
    0x1bd1: v1bd1 = MLOAD v1bcf(0x40)
    0x1bd3: v1bd3(0xffffffff) = CONST 
    0x1bd8: v1bd8(0xc0ee0b8a) = AND v1bd3(0xffffffff), v1bc7(0xc0ee0b8a)
    0x1bd9: v1bd9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1bf7: v1bf7(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v1bd9(0x100000000000000000000000000000000000000000000000000000000), v1bd8(0xc0ee0b8a)
    0x1bf9: MSTORE v1bd1, v1bf7(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1bfa: v1bfa(0x4) = CONST 
    0x1bfc: v1bfc = ADD v1bfa(0x4), v1bd1
    0x1bff: v1bff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c14: v1c14 = AND v1bff(0xffffffffffffffffffffffffffffffffffffffff), v1bcc
    0x1c15: v1c15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c2a: v1c2a = AND v1c15(0xffffffffffffffffffffffffffffffffffffffff), v1c14
    0x1c2c: MSTORE v1bfc, v1c2a
    0x1c2d: v1c2d(0x20) = CONST 
    0x1c2f: v1c2f = ADD v1c2d(0x20), v1bfc
    0x1c32: MSTORE v1c2f, v607
    0x1c33: v1c33(0x20) = CONST 
    0x1c35: v1c35 = ADD v1c33(0x20), v1c2f
    0x1c37: v1c37(0x20) = CONST 
    0x1c39: v1c39 = ADD v1c37(0x20), v1c35
    0x1c3c: v1c3c = SUB v1c39, v1bfc
    0x1c3e: MSTORE v1c35, v1c3c
    0x1c42: v1c42 = MLOAD v630
    0x1c44: MSTORE v1c39, v1c42
    0x1c45: v1c45(0x20) = CONST 
    0x1c47: v1c47 = ADD v1c45(0x20), v1c39
    0x1c4b: v1c4b = MLOAD v630
    0x1c4d: v1c4d(0x20) = CONST 
    0x1c4f: v1c4f = ADD v1c4d(0x20), v630
    0x1c54: v1c54(0x0) = CONST 
    0x12044: v12044(0x1c56) = CONST 
    0x12064: JUMP v12044(0x1c56)

    Begin block 0x1c56
    prev=[0x1bad, 0x1c5f], succ=[0x1c5f, 0x1c71]
    =================================
    0x1c56_0x0: v1c56_0 = PHI v1c54(0x0), v1c6a
    0x1c59: v1c59 = LT v1c56_0, v1c4b
    0x1c5a: v1c5a = ISZERO v1c59
    0x1c5b: v1c5b(0x1c71) = CONST 
    0x1c5e: JUMPI v1c5b(0x1c71), v1c5a

    Begin block 0x1c5f
    prev=[0x1c56], succ=[0x1c56]
    =================================
    0x1c5f_0x0: v1c5f_0 = PHI v1c54(0x0), v1c6a
    0x1c61: v1c61 = ADD v1c4f, v1c5f_0
    0x1c62: v1c62 = MLOAD v1c61
    0x1c65: v1c65 = ADD v1c47, v1c5f_0
    0x1c66: MSTORE v1c65, v1c62
    0x1c67: v1c67(0x20) = CONST 
    0x1c6a: v1c6a = ADD v1c5f_0, v1c67(0x20)
    0x1c6d: v1c6d(0x1c56) = CONST 
    0x1c70: JUMP v1c6d(0x1c56)

    Begin block 0x1c71
    prev=[0x1c56], succ=[0x1c85, 0x1c9e]
    =================================
    0x1c7a: v1c7a = ADD v1c4b, v1c47
    0x1c7c: v1c7c(0x1f) = CONST 
    0x1c7e: v1c7e = AND v1c7c(0x1f), v1c4b
    0x1c80: v1c80 = ISZERO v1c7e
    0x1c81: v1c81(0x1c9e) = CONST 
    0x1c84: JUMPI v1c81(0x1c9e), v1c80

    Begin block 0x1c85
    prev=[0x1c71], succ=[0x1c9e]
    =================================
    0x1c87: v1c87 = SUB v1c7a, v1c7e
    0x1c89: v1c89 = MLOAD v1c87
    0x1c8a: v1c8a(0x1) = CONST 
    0x1c8d: v1c8d(0x20) = CONST 
    0x1c8f: v1c8f = SUB v1c8d(0x20), v1c7e
    0x1c90: v1c90(0x100) = CONST 
    0x1c93: v1c93 = EXP v1c90(0x100), v1c8f
    0x1c94: v1c94 = SUB v1c93, v1c8a(0x1)
    0x1c95: v1c95 = NOT v1c94
    0x1c96: v1c96 = AND v1c95, v1c89
    0x1c98: MSTORE v1c87, v1c96
    0x1c99: v1c99(0x20) = CONST 
    0x1c9b: v1c9b = ADD v1c99(0x20), v1c87
    0x12a44: v12a44(0x1c9e) = CONST 
    0x12a64: JUMP v12a44(0x1c9e)

    Begin block 0x1c9e
    prev=[0x1c71, 0x1c85], succ=[0x1cbb, 0x1cbf]
    =================================
    0x1c9e_0x1: v1c9e_1 = PHI v1c7a, v1c9b
    0x1ca6: v1ca6(0x0) = CONST 
    0x1ca8: v1ca8(0x40) = CONST 
    0x1caa: v1caa = MLOAD v1ca8(0x40)
    0x1cad: v1cad = SUB v1c9e_1, v1caa
    0x1caf: v1caf(0x0) = CONST 
    0x1cb3: v1cb3 = EXTCODESIZE v1bc6
    0x1cb4: v1cb4 = ISZERO v1cb3
    0x1cb6: v1cb6 = ISZERO v1cb4
    0x1cb7: v1cb7(0x1cbf) = CONST 
    0x1cba: JUMPI v1cb7(0x1cbf), v1cb6

    Begin block 0x1cbb
    prev=[0x1c9e], succ=[]
    =================================
    0x1cbb: v1cbb(0x0) = CONST 
    0x1cbe: REVERT v1cbb(0x0), v1cbb(0x0)

    Begin block 0x1cbf
    prev=[0x1c9e], succ=[0x1cca, 0x1cd3]
    =================================
    0x1cc1: v1cc1 = GAS 
    0x1cc2: v1cc2 = CALL v1cc1, v1bc6, v1caf(0x0), v1caa, v1cad, v1caa, v1ca6(0x0)
    0x1cc3: v1cc3 = ISZERO v1cc2
    0x1cc5: v1cc5 = ISZERO v1cc3
    0x1cc6: v1cc6(0x1cd3) = CONST 
    0x1cc9: JUMPI v1cc6(0x1cd3), v1cc5

    Begin block 0x1cca
    prev=[0x1cbf], succ=[]
    =================================
    0x1cca: v1cca = RETURNDATASIZE 
    0x1ccb: v1ccb(0x0) = CONST 
    0x1cce: RETURNDATACOPY v1ccb(0x0), v1ccb(0x0), v1cca
    0x1ccf: v1ccf = RETURNDATASIZE 
    0x1cd0: v1cd0(0x0) = CONST 
    0x1cd2: REVERT v1cd0(0x0), v1ccf

    Begin block 0x1cd3
    prev=[0x1cbf], succ=[0x1cd8]
    =================================
    0x13444: v13444(0x1cd8) = CONST 
    0x13464: JUMP v13444(0x1cd8)

    Begin block 0x1cd8
    prev=[0x1ba7, 0x1cd3], succ=[0x1d2a]
    =================================
    0x1cd9: v1cd9(0x1d2a) = CONST 
    0x1cdd: v1cdd(0x9) = CONST 
    0x1cdf: v1cdf(0x0) = CONST 
    0x1ce1: v1ce1 = CALLER 
    0x1ce2: v1ce2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cf7: v1cf7 = AND v1ce2(0xffffffffffffffffffffffffffffffffffffffff), v1ce1
    0x1cf8: v1cf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0d: v1d0d = AND v1cf8(0xffffffffffffffffffffffffffffffffffffffff), v1cf7
    0x1d0f: MSTORE v1cdf(0x0), v1d0d
    0x1d10: v1d10(0x20) = CONST 
    0x1d12: v1d12(0x20) = ADD v1d10(0x20), v1cdf(0x0)
    0x1d15: MSTORE v1d12(0x20), v1cdd(0x9)
    0x1d16: v1d16(0x20) = CONST 
    0x1d18: v1d18(0x40) = ADD v1d16(0x20), v1d12(0x20)
    0x1d19: v1d19(0x0) = CONST 
    0x1d1b: v1d1b = SHA3 v1d19(0x0), v1d18(0x40)
    0x1d1c: v1d1c = SLOAD v1d1b
    0x1d1d: v1d1d(0x2b56) = CONST 
    0x1d23: v1d23(0xffffffff) = CONST 
    0x1d28: v1d28(0x2b56) = AND v1d23(0xffffffff), v1d1d(0x2b56)
    0x1d29: v1d29_0 = CALLPRIVATE v1d28(0x2b56), v607, v1d1c, v1cd9(0x1d2a)

    Begin block 0x1d2a
    prev=[0x1cd8], succ=[0x1dbf]
    =================================
    0x1d2b: v1d2b(0x9) = CONST 
    0x1d2d: v1d2d(0x0) = CONST 
    0x1d2f: v1d2f = CALLER 
    0x1d30: v1d30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d45: v1d45 = AND v1d30(0xffffffffffffffffffffffffffffffffffffffff), v1d2f
    0x1d46: v1d46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d5b: v1d5b = AND v1d46(0xffffffffffffffffffffffffffffffffffffffff), v1d45
    0x1d5d: MSTORE v1d2d(0x0), v1d5b
    0x1d5e: v1d5e(0x20) = CONST 
    0x1d60: v1d60(0x20) = ADD v1d5e(0x20), v1d2d(0x0)
    0x1d63: MSTORE v1d60(0x20), v1d2b(0x9)
    0x1d64: v1d64(0x20) = CONST 
    0x1d66: v1d66(0x40) = ADD v1d64(0x20), v1d60(0x20)
    0x1d67: v1d67(0x0) = CONST 
    0x1d69: v1d69 = SHA3 v1d67(0x0), v1d66(0x40)
    0x1d6c: SSTORE v1d69, v1d29_0
    0x1d6e: v1d6e(0x1dbf) = CONST 
    0x1d72: v1d72(0x9) = CONST 
    0x1d74: v1d74(0x0) = CONST 
    0x1d77: v1d77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d8c: v1d8c = AND v1d77(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0x1d8d: v1d8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da2: v1da2 = AND v1d8d(0xffffffffffffffffffffffffffffffffffffffff), v1d8c
    0x1da4: MSTORE v1d74(0x0), v1da2
    0x1da5: v1da5(0x20) = CONST 
    0x1da7: v1da7(0x20) = ADD v1da5(0x20), v1d74(0x0)
    0x1daa: MSTORE v1da7(0x20), v1d72(0x9)
    0x1dab: v1dab(0x20) = CONST 
    0x1dad: v1dad(0x40) = ADD v1dab(0x20), v1da7(0x20)
    0x1dae: v1dae(0x0) = CONST 
    0x1db0: v1db0 = SHA3 v1dae(0x0), v1dad(0x40)
    0x1db1: v1db1 = SLOAD v1db0
    0x1db2: v1db2(0x2a95) = CONST 
    0x1db8: v1db8(0xffffffff) = CONST 
    0x1dbd: v1dbd(0x2a95) = AND v1db8(0xffffffff), v1db2(0x2a95)
    0x1dbe: v1dbe_0 = CALLPRIVATE v1dbd(0x2a95), v607, v1db1, v1d6e(0x1dbf)

    Begin block 0x1dbf
    prev=[0x1d2a], succ=[0x1e13]
    =================================
    0x1dc0: v1dc0(0x9) = CONST 
    0x1dc2: v1dc2(0x0) = CONST 
    0x1dc5: v1dc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dda: v1dda = AND v1dc5(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0x1ddb: v1ddb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1df0: v1df0 = AND v1ddb(0xffffffffffffffffffffffffffffffffffffffff), v1dda
    0x1df2: MSTORE v1dc2(0x0), v1df0
    0x1df3: v1df3(0x20) = CONST 
    0x1df5: v1df5(0x20) = ADD v1df3(0x20), v1dc2(0x0)
    0x1df8: MSTORE v1df5(0x20), v1dc0(0x9)
    0x1df9: v1df9(0x20) = CONST 
    0x1dfb: v1dfb(0x40) = ADD v1df9(0x20), v1df5(0x20)
    0x1dfc: v1dfc(0x0) = CONST 
    0x1dfe: v1dfe = SHA3 v1dfc(0x0), v1dfb(0x40)
    0x1e01: SSTORE v1dfe, v1dbe_0
    0x1e04: v1e04(0x40) = CONST 
    0x1e06: v1e06 = MLOAD v1e04(0x40)
    0x1e0a: v1e0a = MLOAD v630
    0x1e0c: v1e0c(0x20) = CONST 
    0x1e0e: v1e0e = ADD v1e0c(0x20), v630
    0x13e44: v13e44(0x1e13) = CONST 
    0x13e64: JUMP v13e44(0x1e13)

    Begin block 0x1e13
    prev=[0x1dbf, 0x1e1e], succ=[0x1e1e, 0x1e38]
    =================================
    0x1e13_0x2: v1e13_2 = PHI v1e0a, v1e31
    0x1e14: v1e14(0x20) = CONST 
    0x1e17: v1e17 = LT v1e13_2, v1e14(0x20)
    0x1e18: v1e18 = ISZERO v1e17
    0x1e19: v1e19 = ISZERO v1e18
    0x1e1a: v1e1a(0x1e38) = CONST 
    0x1e1d: JUMPI v1e1a(0x1e38), v1e19

    Begin block 0x1e1e
    prev=[0x1e13], succ=[0x1e13]
    =================================
    0x1e1e_0x0: v1e1e_0 = PHI v1e0e, v1e2b
    0x1e1e_0x1: v1e1e_1 = PHI v1e06, v1e25
    0x1e1e_0x2: v1e1e_2 = PHI v1e0a, v1e31
    0x1e1f: v1e1f = MLOAD v1e1e_0
    0x1e21: MSTORE v1e1e_1, v1e1f
    0x1e22: v1e22(0x20) = CONST 
    0x1e25: v1e25 = ADD v1e1e_1, v1e22(0x20)
    0x1e28: v1e28(0x20) = CONST 
    0x1e2b: v1e2b = ADD v1e1e_0, v1e28(0x20)
    0x1e2e: v1e2e(0x20) = CONST 
    0x1e31: v1e31 = SUB v1e1e_2, v1e2e(0x20)
    0x1e34: v1e34(0x1e13) = CONST 
    0x1e37: JUMP v1e34(0x1e13)

    Begin block 0x1e38
    prev=[0x1e13], succ=[0x65d]
    =================================
    0x1e38_0x0: v1e38_0 = PHI v1e0e, v1e2b
    0x1e38_0x1: v1e38_1 = PHI v1e06, v1e25
    0x1e38_0x2: v1e38_2 = PHI v1e0a, v1e31
    0x1e39: v1e39(0x1) = CONST 
    0x1e3c: v1e3c(0x20) = CONST 
    0x1e3e: v1e3e = SUB v1e3c(0x20), v1e38_2
    0x1e3f: v1e3f(0x100) = CONST 
    0x1e42: v1e42 = EXP v1e3f(0x100), v1e3e
    0x1e43: v1e43 = SUB v1e42, v1e39(0x1)
    0x1e45: v1e45 = NOT v1e43
    0x1e47: v1e47 = MLOAD v1e38_0
    0x1e48: v1e48 = AND v1e47, v1e45
    0x1e4b: v1e4b = MLOAD v1e38_1
    0x1e4c: v1e4c = AND v1e4b, v1e43
    0x1e4f: v1e4f = OR v1e48, v1e4c
    0x1e51: MSTORE v1e38_1, v1e4f
    0x1e5a: v1e5a = ADD v1e0a, v1e06
    0x1e5e: v1e5e(0x40) = CONST 
    0x1e60: v1e60 = MLOAD v1e5e(0x40)
    0x1e63: v1e63 = SUB v1e5a, v1e60
    0x1e65: v1e65 = SHA3 v1e60, v1e63
    0x1e67: v1e67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7c: v1e7c = AND v1e67(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0x1e7d: v1e7d = CALLER 
    0x1e7e: v1e7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e93: v1e93 = AND v1e7e(0xffffffffffffffffffffffffffffffffffffffff), v1e7d
    0x1e94: v1e94(0x480cafb52588f1f935953a2921bf5b59fb3eb22fbb6bb8b3ed12739f8ed40c33) = CONST 
    0x1eb6: v1eb6(0x40) = CONST 
    0x1eb8: v1eb8 = MLOAD v1eb6(0x40)
    0x1ebc: MSTORE v1eb8, v607
    0x1ebd: v1ebd(0x20) = CONST 
    0x1ebf: v1ebf = ADD v1ebd(0x20), v1eb8
    0x1ec3: v1ec3(0x40) = CONST 
    0x1ec5: v1ec5 = MLOAD v1ec3(0x40)
    0x1ec8: v1ec8 = SUB v1ebf, v1ec5
    0x1eca: LOG4 v1ec5, v1ec8, v1e94(0x480cafb52588f1f935953a2921bf5b59fb3eb22fbb6bb8b3ed12739f8ed40c33), v1e93, v1e7c, v1e65
    0x1ecf: JUMP v5da(0x65d)

    Begin block 0x65d
    prev=[0x1e38], succ=[]
    =================================
    0x65e: STOP 

}

function symbol()() public {
    Begin block 0x65f
    prev=[], succ=[0x667, 0x66b]
    =================================
    0x660: v660 = CALLVALUE 
    0x662: v662 = ISZERO v660
    0x663: v663(0x66b) = CONST 
    0x666: JUMPI v663(0x66b), v662

    Begin block 0x667
    prev=[0x65f], succ=[]
    =================================
    0x667: v667(0x0) = CONST 
    0x66a: REVERT v667(0x0), v667(0x0)

    Begin block 0x66b
    prev=[0x65f], succ=[0x674]
    =================================
    0x66d: v66d(0x674) = CONST 
    0x670: v670(0x1ed0) = CONST 
    0x673: v673_0 = CALLPRIVATE v670(0x1ed0), v66d(0x674)

    Begin block 0x674
    prev=[0x66b], succ=[0x699]
    =================================
    0x675: v675(0x40) = CONST 
    0x677: v677 = MLOAD v675(0x40)
    0x67a: v67a(0x20) = CONST 
    0x67c: v67c = ADD v67a(0x20), v677
    0x67f: v67f = SUB v67c, v677
    0x681: MSTORE v677, v67f
    0x685: v685 = MLOAD v673_0
    0x687: MSTORE v67c, v685
    0x688: v688(0x20) = CONST 
    0x68a: v68a = ADD v688(0x20), v67c
    0x68e: v68e = MLOAD v673_0
    0x690: v690(0x20) = CONST 
    0x692: v692 = ADD v690(0x20), v673_0
    0x697: v697(0x0) = CONST 
    0x6c44: v6c44(0x699) = CONST 
    0x6c64: JUMP v6c44(0x699)

    Begin block 0x699
    prev=[0x674, 0x6a2], succ=[0x6a2, 0x6b4]
    =================================
    0x699_0x0: v699_0 = PHI v697(0x0), v6ad
    0x69c: v69c = LT v699_0, v68e
    0x69d: v69d = ISZERO v69c
    0x69e: v69e(0x6b4) = CONST 
    0x6a1: JUMPI v69e(0x6b4), v69d

    Begin block 0x6a2
    prev=[0x699], succ=[0x699]
    =================================
    0x6a2_0x0: v6a2_0 = PHI v697(0x0), v6ad
    0x6a4: v6a4 = ADD v692, v6a2_0
    0x6a5: v6a5 = MLOAD v6a4
    0x6a8: v6a8 = ADD v68a, v6a2_0
    0x6a9: MSTORE v6a8, v6a5
    0x6aa: v6aa(0x20) = CONST 
    0x6ad: v6ad = ADD v6a2_0, v6aa(0x20)
    0x6b0: v6b0(0x699) = CONST 
    0x6b3: JUMP v6b0(0x699)

    Begin block 0x6b4
    prev=[0x699], succ=[0x6c8, 0x6e1]
    =================================
    0x6bd: v6bd = ADD v68e, v68a
    0x6bf: v6bf(0x1f) = CONST 
    0x6c1: v6c1 = AND v6bf(0x1f), v68e
    0x6c3: v6c3 = ISZERO v6c1
    0x6c4: v6c4(0x6e1) = CONST 
    0x6c7: JUMPI v6c4(0x6e1), v6c3

    Begin block 0x6c8
    prev=[0x6b4], succ=[0x6e1]
    =================================
    0x6ca: v6ca = SUB v6bd, v6c1
    0x6cc: v6cc = MLOAD v6ca
    0x6cd: v6cd(0x1) = CONST 
    0x6d0: v6d0(0x20) = CONST 
    0x6d2: v6d2 = SUB v6d0(0x20), v6c1
    0x6d3: v6d3(0x100) = CONST 
    0x6d6: v6d6 = EXP v6d3(0x100), v6d2
    0x6d7: v6d7 = SUB v6d6, v6cd(0x1)
    0x6d8: v6d8 = NOT v6d7
    0x6d9: v6d9 = AND v6d8, v6cc
    0x6db: MSTORE v6ca, v6d9
    0x6dc: v6dc(0x20) = CONST 
    0x6de: v6de = ADD v6dc(0x20), v6ca
    0x7644: v7644(0x6e1) = CONST 
    0x7664: JUMP v7644(0x6e1)

    Begin block 0x6e1
    prev=[0x6b4, 0x6c8], succ=[]
    =================================
    0x6e1_0x1: v6e1_1 = PHI v6bd, v6de
    0x6e7: v6e7(0x40) = CONST 
    0x6e9: v6e9 = MLOAD v6e7(0x40)
    0x6ec: v6ec = SUB v6e1_1, v6e9
    0x6ee: RETURN v6e9, v6ec

}

function transferMultiple(address[],uint256[],uint256)() public {
    Begin block 0x6ef
    prev=[], succ=[0x1f72]
    =================================
    0x6f0: v6f0(0x793) = CONST 
    0x6f3: v6f3(0x4) = CONST 
    0x6f6: v6f6 = CALLDATASIZE 
    0x6f7: v6f7 = SUB v6f6, v6f3(0x4)
    0x6f9: v6f9 = ADD v6f3(0x4), v6f7
    0x6fd: v6fd = CALLDATALOAD v6f3(0x4)
    0x6ff: v6ff(0x20) = CONST 
    0x701: v701(0x24) = ADD v6ff(0x20), v6f3(0x4)
    0x704: v704 = ADD v6f3(0x4), v6fd
    0x706: v706 = CALLDATALOAD v704
    0x708: v708(0x20) = CONST 
    0x70a: v70a = ADD v708(0x20), v704
    0x70e: v70e(0x20) = CONST 
    0x710: v710 = MUL v70e(0x20), v706
    0x711: v711(0x20) = CONST 
    0x713: v713 = ADD v711(0x20), v710
    0x714: v714(0x40) = CONST 
    0x716: v716 = MLOAD v714(0x40)
    0x719: v719 = ADD v716, v713
    0x71a: v71a(0x40) = CONST 
    0x71c: MSTORE v71a(0x40), v719
    0x724: MSTORE v716, v706
    0x725: v725(0x20) = CONST 
    0x727: v727 = ADD v725(0x20), v716
    0x72a: v72a(0x20) = CONST 
    0x72c: v72c = MUL v72a(0x20), v706
    0x730: CALLDATACOPY v727, v70a, v72c
    0x732: v732 = ADD v727, v72c
    0x740: v740 = CALLDATALOAD v701(0x24)
    0x742: v742(0x20) = CONST 
    0x744: v744(0x44) = ADD v742(0x20), v701(0x24)
    0x747: v747 = ADD v6f3(0x4), v740
    0x749: v749 = CALLDATALOAD v747
    0x74b: v74b(0x20) = CONST 
    0x74d: v74d = ADD v74b(0x20), v747
    0x751: v751(0x20) = CONST 
    0x753: v753 = MUL v751(0x20), v749
    0x754: v754(0x20) = CONST 
    0x756: v756 = ADD v754(0x20), v753
    0x757: v757(0x40) = CONST 
    0x759: v759 = MLOAD v757(0x40)
    0x75c: v75c = ADD v759, v756
    0x75d: v75d(0x40) = CONST 
    0x75f: MSTORE v75d(0x40), v75c
    0x767: MSTORE v759, v749
    0x768: v768(0x20) = CONST 
    0x76a: v76a = ADD v768(0x20), v759
    0x76d: v76d(0x20) = CONST 
    0x76f: v76f = MUL v76d(0x20), v749
    0x773: CALLDATACOPY v76a, v74d, v76f
    0x775: v775 = ADD v76a, v76f
    0x783: v783 = CALLDATALOAD v744(0x44)
    0x785: v785(0x20) = CONST 
    0x787: v787(0x64) = ADD v785(0x20), v744(0x44)
    0x78f: v78f(0x1f72) = CONST 
    0x792: JUMP v78f(0x1f72)

    Begin block 0x1f72
    prev=[0x6ef], succ=[0x1f8d]
    =================================
    0x1f73: v1f73(0x0) = CONST 
    0x1f76: v1f76(0x0) = CONST 
    0x1f79: v1f79(0x0) = CONST 
    0x1f7b: v1f7b(0x60) = CONST 
    0x1f7d: v1f7d(0x0) = CONST 
    0x1f81: v1f81(0x0) = CONST 
    0x1f85: v1f85(0x0) = CONST 
    0x1f89: v1f89(0x0) = CONST 
    0x15c44: v15c44(0x1f8d) = CONST 
    0x15c64: JUMP v15c44(0x1f8d)

    Begin block 0x1f8d
    prev=[0x1f72, 0x21fc], succ=[0x1f96, 0x2209]
    =================================
    0x1f8d_0x2: v1f8d_2 = PHI v1f89(0x0), v2201
    0x1f90: v1f90 = LT v1f8d_2, v783
    0x1f91: v1f91 = ISZERO v1f90
    0x1f92: v1f92(0x2209) = CONST 
    0x1f95: JUMPI v1f92(0x2209), v1f91

    Begin block 0x1f96
    prev=[0x1f8d], succ=[0x1fba, 0x1fbb]
    =================================
    0x1f96: v1f96(0x0) = CONST 
    0x1f96_0x2: v1f96_2 = PHI v1f89(0x0), v2201
    0x1f98: v1f98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fad: v1fad(0x0) = AND v1f98(0xffffffffffffffffffffffffffffffffffffffff), v1f96(0x0)
    0x1fb1: v1fb1 = MLOAD v716
    0x1fb3: v1fb3 = LT v1f96_2, v1fb1
    0x1fb4: v1fb4 = ISZERO v1fb3
    0x1fb5: v1fb5 = ISZERO v1fb4
    0x1fb6: v1fb6(0x1fbb) = CONST 
    0x1fb9: JUMPI v1fb6(0x1fbb), v1fb5

    Begin block 0x1fba
    prev=[0x1f96], succ=[]
    =================================
    0x1fba: THROW 

    Begin block 0x1fbb
    prev=[0x1f96], succ=[0x1fe4, 0x2006]
    =================================
    0x1fbb_0x0: v1fbb_0 = PHI v1f89(0x0), v2201
    0x1fbd: v1fbd(0x20) = CONST 
    0x1fbf: v1fbf = ADD v1fbd(0x20), v716
    0x1fc1: v1fc1(0x20) = CONST 
    0x1fc3: v1fc3 = MUL v1fc1(0x20), v1fbb_0
    0x1fc4: v1fc4 = ADD v1fc3, v1fbf
    0x1fc5: v1fc5 = MLOAD v1fc4
    0x1fc6: v1fc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fdb: v1fdb = AND v1fc6(0xffffffffffffffffffffffffffffffffffffffff), v1fc5
    0x1fdc: v1fdc = EQ v1fdb, v1fad(0x0)
    0x1fdd: v1fdd = ISZERO v1fdc
    0x1fdf: v1fdf = ISZERO v1fdd
    0x1fe0: v1fe0(0x2006) = CONST 
    0x1fe3: JUMPI v1fe0(0x2006), v1fdf

    Begin block 0x1fe4
    prev=[0x1fbb], succ=[0x1ff4, 0x1ff5]
    =================================
    0x1fe4_0x3: v1fe4_3 = PHI v1f89(0x0), v2201
    0x1fe5: v1fe5(0x2004) = CONST 
    0x1feb: v1feb = MLOAD v716
    0x1fed: v1fed = LT v1fe4_3, v1feb
    0x1fee: v1fee = ISZERO v1fed
    0x1fef: v1fef = ISZERO v1fee
    0x1ff0: v1ff0(0x1ff5) = CONST 
    0x1ff3: JUMPI v1ff0(0x1ff5), v1fef

    Begin block 0x1ff4
    prev=[0x1fe4], succ=[]
    =================================
    0x1ff4: THROW 

    Begin block 0x1ff5
    prev=[0x1fe4], succ=[0x2b430x6ef]
    =================================
    0x1ff5_0x0: v1ff5_0 = PHI v1f89(0x0), v2201
    0x1ff7: v1ff7(0x20) = CONST 
    0x1ff9: v1ff9 = ADD v1ff7(0x20), v716
    0x1ffb: v1ffb(0x20) = CONST 
    0x1ffd: v1ffd = MUL v1ffb(0x20), v1ff5_0
    0x1ffe: v1ffe = ADD v1ffd, v1ff9
    0x1fff: v1fff = MLOAD v1ffe
    0x2000: v2000(0x2b43) = CONST 
    0x2003: JUMP v2000(0x2b43)

    Begin block 0x2b430x6ef
    prev=[0x1ff5, 0x2022], succ=[0x2004, 0x2031]
    =================================
    0x2b430x6ef_0x0: v2b436ef_0 = PHI v1fff, v202c
    0x2b430x6ef_0x1: v2b436ef_1 = PHI v1fe5(0x2004), v2012(0x2031)
    0x2b440x6ef: v6ef2b44(0x0) = CONST 
    0x2b480x6ef: v6ef2b48 = EXTCODESIZE v2b436ef_0
    0x2b4b0x6ef: v6ef2b4b(0x0) = CONST 
    0x2b4e0x6ef: v6ef2b4e = GT v6ef2b48, v6ef2b4b(0x0)
    0x2b550x6ef: JUMP v2b436ef_1

    Begin block 0x2004
    prev=[0x2b430x6ef], succ=[0x2006]
    =================================
    0x2005: v2005 = ISZERO v6ef2b4e
    0x16644: v16644(0x2006) = CONST 
    0x16664: JUMP v16644(0x2006)

    Begin block 0x2006
    prev=[0x1fbb, 0x2004], succ=[0x200d, 0x2011]
    =================================
    0x2006_0x0: v2006_0 = PHI v1fdd, v2005
    0x2007: v2007 = ISZERO v2006_0
    0x2008: v2008 = ISZERO v2007
    0x2009: v2009(0x2011) = CONST 
    0x200c: JUMPI v2009(0x2011), v2008

    Begin block 0x200d
    prev=[0x2006], succ=[]
    =================================
    0x200d: v200d(0x0) = CONST 
    0x2010: REVERT v200d(0x0), v200d(0x0)

    Begin block 0x2011
    prev=[0x2006], succ=[0x2021, 0x2022]
    =================================
    0x2011_0x2: v2011_2 = PHI v1f89(0x0), v2201
    0x2012: v2012(0x2031) = CONST 
    0x2018: v2018 = MLOAD v716
    0x201a: v201a = LT v2011_2, v2018
    0x201b: v201b = ISZERO v201a
    0x201c: v201c = ISZERO v201b
    0x201d: v201d(0x2022) = CONST 
    0x2020: JUMPI v201d(0x2022), v201c

    Begin block 0x2021
    prev=[0x2011], succ=[]
    =================================
    0x2021: THROW 

    Begin block 0x2022
    prev=[0x2011], succ=[0x2b430x6ef]
    =================================
    0x2022_0x0: v2022_0 = PHI v1f89(0x0), v2201
    0x2024: v2024(0x20) = CONST 
    0x2026: v2026 = ADD v2024(0x20), v716
    0x2028: v2028(0x20) = CONST 
    0x202a: v202a = MUL v2028(0x20), v2022_0
    0x202b: v202b = ADD v202a, v2026
    0x202c: v202c = MLOAD v202b
    0x202d: v202d(0x2b43) = CONST 
    0x2030: JUMP v202d(0x2b43)

    Begin block 0x2031
    prev=[0x2b430x6ef], succ=[0x2037, 0x21c7]
    =================================
    0x2032: v2032 = ISZERO v6ef2b4e
    0x2033: v2033(0x21c7) = CONST 
    0x2036: JUMPI v2033(0x21c7), v2032

    Begin block 0x2037
    prev=[0x2031], succ=[0x2043, 0x2044]
    =================================
    0x2037_0x2: v2037_2 = PHI v1f89(0x0), v2201
    0x203a: v203a = MLOAD v716
    0x203c: v203c = LT v2037_2, v203a
    0x203d: v203d = ISZERO v203c
    0x203e: v203e = ISZERO v203d
    0x203f: v203f(0x2044) = CONST 
    0x2042: JUMPI v203f(0x2044), v203e

    Begin block 0x2043
    prev=[0x2037], succ=[]
    =================================
    0x2043: THROW 

    Begin block 0x2044
    prev=[0x2037], succ=[0x2070, 0x2084]
    =================================
    0x2044_0x0: v2044_0 = PHI v1f89(0x0), v2201
    0x2046: v2046(0x20) = CONST 
    0x2048: v2048 = ADD v2046(0x20), v716
    0x204a: v204a(0x20) = CONST 
    0x204c: v204c = MUL v204a(0x20), v2044_0
    0x204d: v204d = ADD v204c, v2048
    0x204e: v204e = MLOAD v204d
    0x2051: v2051(0x1) = CONST 
    0x2053: v2053(0x40) = CONST 
    0x2055: v2055 = MLOAD v2053(0x40)
    0x2059: MSTORE v2055, v2051(0x1)
    0x205b: v205b(0x1f) = CONST 
    0x205d: v205d(0x20) = ADD v205b(0x1f), v2051(0x1)
    0x205e: v205e(0x1f) = CONST 
    0x2060: v2060(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v205e(0x1f)
    0x2061: v2061(0x20) = AND v2060(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v205d(0x20)
    0x2062: v2062(0x20) = CONST 
    0x2064: v2064(0x40) = ADD v2062(0x20), v2061(0x20)
    0x2066: v2066 = ADD v2055, v2064(0x40)
    0x2067: v2067(0x40) = CONST 
    0x2069: MSTORE v2067(0x40), v2066
    0x206b: v206b(0x0) = ISZERO v2051(0x1)
    0x206c: v206c(0x2084) = CONST 
    0x206f: JUMPI v206c(0x2084), v206b(0x0)

    Begin block 0x2070
    prev=[0x2044], succ=[0x2084]
    =================================
    0x2071: v2071(0x20) = CONST 
    0x2073: v2073 = ADD v2071(0x20), v2055
    0x2074: v2074(0x20) = CONST 
    0x2077: v2077 = MUL v2051(0x1), v2074(0x20)
    0x2079: v2079 = CODESIZE 
    0x207b: CODECOPY v2073, v2079, v2077
    0x207e: v207e = ADD v2073, v2077
    0x17044: v17044(0x2084) = CONST 
    0x17064: JUMP v17044(0x2084)

    Begin block 0x2084
    prev=[0x2044, 0x2070], succ=[0x20b1, 0x20b2]
    =================================
    0x2084_0x4: v2084_4 = PHI v1f89(0x0), v2201
    0x2089: v2089(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x209e: v209e = AND v2089(0xffffffffffffffffffffffffffffffffffffffff), v204e
    0x209f: v209f(0xc0ee0b8a) = CONST 
    0x20a4: v20a4 = CALLER 
    0x20a8: v20a8 = MLOAD v759
    0x20aa: v20aa = LT v2084_4, v20a8
    0x20ab: v20ab = ISZERO v20aa
    0x20ac: v20ac = ISZERO v20ab
    0x20ad: v20ad(0x20b2) = CONST 
    0x20b0: JUMPI v20ad(0x20b2), v20ac

    Begin block 0x20b1
    prev=[0x2084], succ=[]
    =================================
    0x20b1: THROW 

    Begin block 0x20b2
    prev=[0x2084], succ=[0x2145]
    =================================
    0x20b2_0x0: v20b2_0 = PHI v1f89(0x0), v2201
    0x20b4: v20b4(0x20) = CONST 
    0x20b6: v20b6 = ADD v20b4(0x20), v759
    0x20b8: v20b8(0x20) = CONST 
    0x20ba: v20ba = MUL v20b8(0x20), v20b2_0
    0x20bb: v20bb = ADD v20ba, v20b6
    0x20bc: v20bc = MLOAD v20bb
    0x20be: v20be(0x40) = CONST 
    0x20c0: v20c0 = MLOAD v20be(0x40)
    0x20c2: v20c2(0xffffffff) = CONST 
    0x20c7: v20c7 = AND v20c2(0xffffffff), v209f(0xc0ee0b8a)
    0x20c8: v20c8(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x20e6: v20e6 = MUL v20c8(0x100000000000000000000000000000000000000000000000000000000), v20c7
    0x20e8: MSTORE v20c0, v20e6
    0x20e9: v20e9(0x4) = CONST 
    0x20eb: v20eb = ADD v20e9(0x4), v20c0
    0x20ee: v20ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2103: v2103 = AND v20ee(0xffffffffffffffffffffffffffffffffffffffff), v20a4
    0x2104: v2104(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2119: v2119 = AND v2104(0xffffffffffffffffffffffffffffffffffffffff), v2103
    0x211b: MSTORE v20eb, v2119
    0x211c: v211c(0x20) = CONST 
    0x211e: v211e = ADD v211c(0x20), v20eb
    0x2121: MSTORE v211e, v20bc
    0x2122: v2122(0x20) = CONST 
    0x2124: v2124 = ADD v2122(0x20), v211e
    0x2126: v2126(0x20) = CONST 
    0x2128: v2128 = ADD v2126(0x20), v2124
    0x212b: v212b = SUB v2128, v20eb
    0x212d: MSTORE v2124, v212b
    0x2131: v2131 = MLOAD v2055
    0x2133: MSTORE v2128, v2131
    0x2134: v2134(0x20) = CONST 
    0x2136: v2136 = ADD v2134(0x20), v2128
    0x213a: v213a = MLOAD v2055
    0x213c: v213c(0x20) = CONST 
    0x213e: v213e = ADD v213c(0x20), v2055
    0x2143: v2143(0x0) = CONST 
    0x17a44: v17a44(0x2145) = CONST 
    0x17a64: JUMP v17a44(0x2145)

    Begin block 0x2145
    prev=[0x20b2, 0x214e], succ=[0x214e, 0x2160]
    =================================
    0x2145_0x0: v2145_0 = PHI v2143(0x0), v2159
    0x2148: v2148 = LT v2145_0, v213a
    0x2149: v2149 = ISZERO v2148
    0x214a: v214a(0x2160) = CONST 
    0x214d: JUMPI v214a(0x2160), v2149

    Begin block 0x214e
    prev=[0x2145], succ=[0x2145]
    =================================
    0x214e_0x0: v214e_0 = PHI v2143(0x0), v2159
    0x2150: v2150 = ADD v213e, v214e_0
    0x2151: v2151 = MLOAD v2150
    0x2154: v2154 = ADD v2136, v214e_0
    0x2155: MSTORE v2154, v2151
    0x2156: v2156(0x20) = CONST 
    0x2159: v2159 = ADD v214e_0, v2156(0x20)
    0x215c: v215c(0x2145) = CONST 
    0x215f: JUMP v215c(0x2145)

    Begin block 0x2160
    prev=[0x2145], succ=[0x2174, 0x218d]
    =================================
    0x2169: v2169 = ADD v213a, v2136
    0x216b: v216b(0x1f) = CONST 
    0x216d: v216d = AND v216b(0x1f), v213a
    0x216f: v216f = ISZERO v216d
    0x2170: v2170(0x218d) = CONST 
    0x2173: JUMPI v2170(0x218d), v216f

    Begin block 0x2174
    prev=[0x2160], succ=[0x218d]
    =================================
    0x2176: v2176 = SUB v2169, v216d
    0x2178: v2178 = MLOAD v2176
    0x2179: v2179(0x1) = CONST 
    0x217c: v217c(0x20) = CONST 
    0x217e: v217e = SUB v217c(0x20), v216d
    0x217f: v217f(0x100) = CONST 
    0x2182: v2182 = EXP v217f(0x100), v217e
    0x2183: v2183 = SUB v2182, v2179(0x1)
    0x2184: v2184 = NOT v2183
    0x2185: v2185 = AND v2184, v2178
    0x2187: MSTORE v2176, v2185
    0x2188: v2188(0x20) = CONST 
    0x218a: v218a = ADD v2188(0x20), v2176
    0x18444: v18444(0x218d) = CONST 
    0x18464: JUMP v18444(0x218d)

    Begin block 0x218d
    prev=[0x2160, 0x2174], succ=[0x21aa, 0x21ae]
    =================================
    0x218d_0x1: v218d_1 = PHI v2169, v218a
    0x2195: v2195(0x0) = CONST 
    0x2197: v2197(0x40) = CONST 
    0x2199: v2199 = MLOAD v2197(0x40)
    0x219c: v219c = SUB v218d_1, v2199
    0x219e: v219e(0x0) = CONST 
    0x21a2: v21a2 = EXTCODESIZE v209e
    0x21a3: v21a3 = ISZERO v21a2
    0x21a5: v21a5 = ISZERO v21a3
    0x21a6: v21a6(0x21ae) = CONST 
    0x21a9: JUMPI v21a6(0x21ae), v21a5

    Begin block 0x21aa
    prev=[0x218d], succ=[]
    =================================
    0x21aa: v21aa(0x0) = CONST 
    0x21ad: REVERT v21aa(0x0), v21aa(0x0)

    Begin block 0x21ae
    prev=[0x218d], succ=[0x21b9, 0x21c2]
    =================================
    0x21b0: v21b0 = GAS 
    0x21b1: v21b1 = CALL v21b0, v209e, v219e(0x0), v2199, v219c, v2199, v2195(0x0)
    0x21b2: v21b2 = ISZERO v21b1
    0x21b4: v21b4 = ISZERO v21b2
    0x21b5: v21b5(0x21c2) = CONST 
    0x21b8: JUMPI v21b5(0x21c2), v21b4

    Begin block 0x21b9
    prev=[0x21ae], succ=[]
    =================================
    0x21b9: v21b9 = RETURNDATASIZE 
    0x21ba: v21ba(0x0) = CONST 
    0x21bd: RETURNDATACOPY v21ba(0x0), v21ba(0x0), v21b9
    0x21be: v21be = RETURNDATASIZE 
    0x21bf: v21bf(0x0) = CONST 
    0x21c1: REVERT v21bf(0x0), v21be

    Begin block 0x21c2
    prev=[0x21ae], succ=[0x21c7]
    =================================
    0x18e44: v18e44(0x21c7) = CONST 
    0x18e64: JUMP v18e44(0x21c7)

    Begin block 0x21c7
    prev=[0x2031, 0x21c2], succ=[0x21db, 0x21dc]
    =================================
    0x21c7_0x2: v21c7_2 = PHI v1f89(0x0), v2201
    0x21cb: v21cb(0x21eb) = CONST 
    0x21d2: v21d2 = MLOAD v759
    0x21d4: v21d4 = LT v21c7_2, v21d2
    0x21d5: v21d5 = ISZERO v21d4
    0x21d6: v21d6 = ISZERO v21d5
    0x21d7: v21d7(0x21dc) = CONST 
    0x21da: JUMPI v21d7(0x21dc), v21d6

    Begin block 0x21db
    prev=[0x21c7], succ=[]
    =================================
    0x21db: THROW 

    Begin block 0x21dc
    prev=[0x21c7], succ=[0x2a950x6ef]
    =================================
    0x21dc_0x0: v21dc_0 = PHI v1f89(0x0), v2201
    0x21de: v21de(0x20) = CONST 
    0x21e0: v21e0 = ADD v21de(0x20), v759
    0x21e2: v21e2(0x20) = CONST 
    0x21e4: v21e4 = MUL v21e2(0x20), v21dc_0
    0x21e5: v21e5 = ADD v21e4, v21e0
    0x21e6: v21e6 = MLOAD v21e5
    0x21e7: v21e7(0x2a95) = CONST 
    0x21ea: JUMP v21e7(0x2a95)

    Begin block 0x2a950x6ef
    prev=[0x21dc, 0x236f], succ=[0x2aa90x6ef, 0x2aa80x6ef]
    =================================
    0x2a950x6ef_0x0: v2a956ef_0 = PHI v21e6, v2379
    0x2a950x6ef_0x1: v2a956ef_1 = PHI v1f7d(0x0), v2361, v6ef2a9b
    0x2a960x6ef: v6ef2a96(0x0) = CONST 
    0x2a9b0x6ef: v6ef2a9b = ADD v2a956ef_1, v2a956ef_0
    0x2aa00x6ef: v6ef2aa0 = LT v6ef2a9b, v2a956ef_1
    0x2aa10x6ef: v6ef2aa1 = ISZERO v6ef2aa0
    0x2aa20x6ef: v6ef2aa2 = ISZERO v6ef2aa1
    0x2aa30x6ef: v6ef2aa3 = ISZERO v6ef2aa2
    0x2aa40x6ef: v6ef2aa4(0x2aa9) = CONST 
    0x2aa70x6ef: JUMPI v6ef2aa4(0x2aa9), v6ef2aa3

    Begin block 0x2aa90x6ef
    prev=[0x2a950x6ef], succ=[0x21eb, 0x237e]
    =================================
    0x2aa90x6ef_0x4: v2aa96ef_4 = PHI v21cb(0x21eb), v2308(0x237e)
    0x2ab20x6ef: JUMP v2aa96ef_4

    Begin block 0x21eb
    prev=[0x2aa90x6ef], succ=[0x21f8, 0x21fc]
    =================================
    0x21eb_0x4: v21eb_4 = PHI v1f7d(0x0), v1f81(0x0), v6ef2a9b
    0x21f0: v21f0 = LT v6ef2a9b, v21eb_4
    0x21f1: v21f1 = ISZERO v21f0
    0x21f2: v21f2 = ISZERO v21f1
    0x21f3: v21f3 = ISZERO v21f2
    0x21f4: v21f4(0x21fc) = CONST 
    0x21f7: JUMPI v21f4(0x21fc), v21f3

    Begin block 0x21f8
    prev=[0x21eb], succ=[]
    =================================
    0x21f8: v21f8(0x0) = CONST 
    0x21fb: REVERT v21f8(0x0), v21f8(0x0)

    Begin block 0x21fc
    prev=[0x21eb], succ=[0x1f8d]
    =================================
    0x21fc_0x2: v21fc_2 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x21ff: v21ff(0x1) = CONST 
    0x2201: v2201 = ADD v21ff(0x1), v21fc_2
    0x2205: v2205(0x1f8d) = CONST 
    0x2208: JUMP v2205(0x1f8d)

    Begin block 0x237e
    prev=[0x2aa90x6ef], succ=[0x238f, 0x2390]
    =================================
    0x237e_0x3: v237e_3 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x237f: v237f(0x9) = CONST 
    0x2381: v2381(0x0) = CONST 
    0x2386: v2386 = MLOAD v716
    0x2388: v2388 = LT v237e_3, v2386
    0x2389: v2389 = ISZERO v2388
    0x238a: v238a = ISZERO v2389
    0x238b: v238b(0x2390) = CONST 
    0x238e: JUMPI v238b(0x2390), v238a

    Begin block 0x238f
    prev=[0x237e], succ=[]
    =================================
    0x238f: THROW 

    Begin block 0x2390
    prev=[0x237e], succ=[0x23e5, 0x23e6]
    =================================
    0x2390_0x0: v2390_0 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x2390_0x7: v2390_7 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x2392: v2392(0x20) = CONST 
    0x2394: v2394 = ADD v2392(0x20), v716
    0x2396: v2396(0x20) = CONST 
    0x2398: v2398 = MUL v2396(0x20), v2390_0
    0x2399: v2399 = ADD v2398, v2394
    0x239a: v239a = MLOAD v2399
    0x239b: v239b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23b0: v23b0 = AND v239b(0xffffffffffffffffffffffffffffffffffffffff), v239a
    0x23b1: v23b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23c6: v23c6 = AND v23b1(0xffffffffffffffffffffffffffffffffffffffff), v23b0
    0x23c8: MSTORE v2381(0x0), v23c6
    0x23c9: v23c9(0x20) = CONST 
    0x23cb: v23cb = ADD v23c9(0x20), v2381(0x0)
    0x23ce: MSTORE v23cb, v237f(0x9)
    0x23cf: v23cf(0x20) = CONST 
    0x23d1: v23d1 = ADD v23cf(0x20), v23cb
    0x23d2: v23d2(0x0) = CONST 
    0x23d4: v23d4 = SHA3 v23d2(0x0), v23d1
    0x23d7: SSTORE v23d4, v6ef2a9b
    0x23dc: v23dc = MLOAD v716
    0x23de: v23de = LT v2390_7, v23dc
    0x23df: v23df = ISZERO v23de
    0x23e0: v23e0 = ISZERO v23df
    0x23e1: v23e1(0x23e6) = CONST 
    0x23e4: JUMPI v23e1(0x23e6), v23e0

    Begin block 0x23e5
    prev=[0x2390], succ=[]
    =================================
    0x23e5: THROW 

    Begin block 0x23e6
    prev=[0x2390], succ=[0x244b, 0x244c]
    =================================
    0x23e6_0x0: v23e6_0 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x23e6_0x4: v23e6_4 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x23e8: v23e8(0x20) = CONST 
    0x23ea: v23ea = ADD v23e8(0x20), v716
    0x23ec: v23ec(0x20) = CONST 
    0x23ee: v23ee = MUL v23ec(0x20), v23e6_0
    0x23ef: v23ef = ADD v23ee, v23ea
    0x23f0: v23f0 = MLOAD v23ef
    0x23f1: v23f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2406: v2406 = AND v23f1(0xffffffffffffffffffffffffffffffffffffffff), v23f0
    0x2407: v2407 = CALLER 
    0x2408: v2408(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x241d: v241d = AND v2408(0xffffffffffffffffffffffffffffffffffffffff), v2407
    0x241e: v241e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2442: v2442 = MLOAD v759
    0x2444: v2444 = LT v23e6_4, v2442
    0x2445: v2445 = ISZERO v2444
    0x2446: v2446 = ISZERO v2445
    0x2447: v2447(0x244c) = CONST 
    0x244a: JUMPI v2447(0x244c), v2446

    Begin block 0x244b
    prev=[0x23e6], succ=[]
    =================================
    0x244b: THROW 

    Begin block 0x244c
    prev=[0x23e6], succ=[0x225c]
    =================================
    0x244c_0x0: v244c_0 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x244c_0x7: v244c_7 = PHI v1f89(0x0), v2201, v2258(0x0), v2470
    0x244e: v244e(0x20) = CONST 
    0x2450: v2450 = ADD v244e(0x20), v759
    0x2452: v2452(0x20) = CONST 
    0x2454: v2454 = MUL v2452(0x20), v244c_0
    0x2455: v2455 = ADD v2454, v2450
    0x2456: v2456 = MLOAD v2455
    0x2457: v2457(0x40) = CONST 
    0x2459: v2459 = MLOAD v2457(0x40)
    0x245d: MSTORE v2459, v2456
    0x245e: v245e(0x20) = CONST 
    0x2460: v2460 = ADD v245e(0x20), v2459
    0x2464: v2464(0x40) = CONST 
    0x2466: v2466 = MLOAD v2464(0x40)
    0x2469: v2469 = SUB v2460, v2466
    0x246b: LOG3 v2466, v2469, v241e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v241d, v2406
    0x246e: v246e(0x1) = CONST 
    0x2470: v2470 = ADD v246e(0x1), v244c_7
    0x2474: v2474(0x225c) = CONST 
    0x2477: JUMP v2474(0x225c)

    Begin block 0x225c
    prev=[0x2257, 0x244c], succ=[0x2265, 0x2478]
    =================================
    0x225c_0x2: v225c_2 = PHI v2258(0x0), v2470
    0x225f: v225f = LT v225c_2, v783
    0x2260: v2260 = ISZERO v225f
    0x2261: v2261(0x2478) = CONST 
    0x2264: JUMPI v2261(0x2478), v2260

    Begin block 0x2265
    prev=[0x225c], succ=[0x22b4, 0x22b5]
    =================================
    0x2265: v2265(0x22c4) = CONST 
    0x2265_0x2: v2265_2 = PHI v2258(0x0), v2470
    0x2268: v2268(0x9) = CONST 
    0x226a: v226a(0x0) = CONST 
    0x226c: v226c = CALLER 
    0x226d: v226d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2282: v2282 = AND v226d(0xffffffffffffffffffffffffffffffffffffffff), v226c
    0x2283: v2283(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2298: v2298 = AND v2283(0xffffffffffffffffffffffffffffffffffffffff), v2282
    0x229a: MSTORE v226a(0x0), v2298
    0x229b: v229b(0x20) = CONST 
    0x229d: v229d(0x20) = ADD v229b(0x20), v226a(0x0)
    0x22a0: MSTORE v229d(0x20), v2268(0x9)
    0x22a1: v22a1(0x20) = CONST 
    0x22a3: v22a3(0x40) = ADD v22a1(0x20), v229d(0x20)
    0x22a4: v22a4(0x0) = CONST 
    0x22a6: v22a6 = SHA3 v22a4(0x0), v22a3(0x40)
    0x22a7: v22a7 = SLOAD v22a6
    0x22ab: v22ab = MLOAD v759
    0x22ad: v22ad = LT v2265_2, v22ab
    0x22ae: v22ae = ISZERO v22ad
    0x22af: v22af = ISZERO v22ae
    0x22b0: v22b0(0x22b5) = CONST 
    0x22b3: JUMPI v22b0(0x22b5), v22af

    Begin block 0x22b4
    prev=[0x2265], succ=[]
    =================================
    0x22b4: THROW 

    Begin block 0x22b5
    prev=[0x2265], succ=[0x2b560x6ef]
    =================================
    0x22b5_0x0: v22b5_0 = PHI v2258(0x0), v2470
    0x22b7: v22b7(0x20) = CONST 
    0x22b9: v22b9 = ADD v22b7(0x20), v759
    0x22bb: v22bb(0x20) = CONST 
    0x22bd: v22bd = MUL v22bb(0x20), v22b5_0
    0x22be: v22be = ADD v22bd, v22b9
    0x22bf: v22bf = MLOAD v22be
    0x22c0: v22c0(0x2b56) = CONST 
    0x22c3: JUMP v22c0(0x2b56)

    Begin block 0x2b560x6ef
    prev=[0x22b5], succ=[0x2b640x6ef, 0x2b630x6ef]
    =================================
    0x2b570x6ef: v6ef2b57(0x0) = CONST 
    0x2b5b0x6ef: v6ef2b5b = GT v22bf, v22a7
    0x2b5c0x6ef: v6ef2b5c = ISZERO v6ef2b5b
    0x2b5d0x6ef: v6ef2b5d = ISZERO v6ef2b5c
    0x2b5e0x6ef: v6ef2b5e = ISZERO v6ef2b5d
    0x2b5f0x6ef: v6ef2b5f(0x2b64) = CONST 
    0x2b620x6ef: JUMPI v6ef2b5f(0x2b64), v6ef2b5e

    Begin block 0x2b640x6ef
    prev=[0x2b560x6ef], succ=[0x22c4]
    =================================
    0x2b670x6ef: v6ef2b67 = SUB v22a7, v22bf
    0x2b6e0x6ef: JUMP v2265(0x22c4)

    Begin block 0x22c4
    prev=[0x2b640x6ef], succ=[0x231b, 0x231c]
    =================================
    0x22c4_0x3: v22c4_3 = PHI v2258(0x0), v2470
    0x22c5: v22c5(0x9) = CONST 
    0x22c7: v22c7(0x0) = CONST 
    0x22c9: v22c9 = CALLER 
    0x22ca: v22ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22df: v22df = AND v22ca(0xffffffffffffffffffffffffffffffffffffffff), v22c9
    0x22e0: v22e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22f5: v22f5 = AND v22e0(0xffffffffffffffffffffffffffffffffffffffff), v22df
    0x22f7: MSTORE v22c7(0x0), v22f5
    0x22f8: v22f8(0x20) = CONST 
    0x22fa: v22fa(0x20) = ADD v22f8(0x20), v22c7(0x0)
    0x22fd: MSTORE v22fa(0x20), v22c5(0x9)
    0x22fe: v22fe(0x20) = CONST 
    0x2300: v2300(0x40) = ADD v22fe(0x20), v22fa(0x20)
    0x2301: v2301(0x0) = CONST 
    0x2303: v2303 = SHA3 v2301(0x0), v2300(0x40)
    0x2306: SSTORE v2303, v6ef2b67
    0x2308: v2308(0x237e) = CONST 
    0x230b: v230b(0x9) = CONST 
    0x230d: v230d(0x0) = CONST 
    0x2312: v2312 = MLOAD v716
    0x2314: v2314 = LT v22c4_3, v2312
    0x2315: v2315 = ISZERO v2314
    0x2316: v2316 = ISZERO v2315
    0x2317: v2317(0x231c) = CONST 
    0x231a: JUMPI v2317(0x231c), v2316

    Begin block 0x231b
    prev=[0x22c4], succ=[]
    =================================
    0x231b: THROW 

    Begin block 0x231c
    prev=[0x22c4], succ=[0x236e, 0x236f]
    =================================
    0x231c_0x0: v231c_0 = PHI v2258(0x0), v2470
    0x231c_0x7: v231c_7 = PHI v2258(0x0), v2470
    0x231e: v231e(0x20) = CONST 
    0x2320: v2320 = ADD v231e(0x20), v716
    0x2322: v2322(0x20) = CONST 
    0x2324: v2324 = MUL v2322(0x20), v231c_0
    0x2325: v2325 = ADD v2324, v2320
    0x2326: v2326 = MLOAD v2325
    0x2327: v2327(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x233c: v233c = AND v2327(0xffffffffffffffffffffffffffffffffffffffff), v2326
    0x233d: v233d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2352: v2352 = AND v233d(0xffffffffffffffffffffffffffffffffffffffff), v233c
    0x2354: MSTORE v230d(0x0), v2352
    0x2355: v2355(0x20) = CONST 
    0x2357: v2357 = ADD v2355(0x20), v230d(0x0)
    0x235a: MSTORE v2357, v230b(0x9)
    0x235b: v235b(0x20) = CONST 
    0x235d: v235d = ADD v235b(0x20), v2357
    0x235e: v235e(0x0) = CONST 
    0x2360: v2360 = SHA3 v235e(0x0), v235d
    0x2361: v2361 = SLOAD v2360
    0x2365: v2365 = MLOAD v759
    0x2367: v2367 = LT v231c_7, v2365
    0x2368: v2368 = ISZERO v2367
    0x2369: v2369 = ISZERO v2368
    0x236a: v236a(0x236f) = CONST 
    0x236d: JUMPI v236a(0x236f), v2369

    Begin block 0x236e
    prev=[0x231c], succ=[]
    =================================
    0x236e: THROW 

    Begin block 0x236f
    prev=[0x231c], succ=[0x2a950x6ef]
    =================================
    0x236f_0x0: v236f_0 = PHI v2258(0x0), v2470
    0x2371: v2371(0x20) = CONST 
    0x2373: v2373 = ADD v2371(0x20), v759
    0x2375: v2375(0x20) = CONST 
    0x2377: v2377 = MUL v2375(0x20), v236f_0
    0x2378: v2378 = ADD v2377, v2373
    0x2379: v2379 = MLOAD v2378
    0x237a: v237a(0x2a95) = CONST 
    0x237d: JUMP v237a(0x2a95)

    Begin block 0x2b630x6ef
    prev=[0x2b560x6ef], succ=[]
    =================================
    0x2b630x6ef: THROW 

    Begin block 0x2478
    prev=[0x225c], succ=[0x793]
    =================================
    0x2479: v2479(0x1) = CONST 
    0x2487: JUMP v6f0(0x793)

    Begin block 0x793
    prev=[0x2478], succ=[]
    =================================
    0x794: v794(0x40) = CONST 
    0x796: v796 = MLOAD v794(0x40)
    0x799: v799 = ISZERO v2479(0x1)
    0x79a: v79a = ISZERO v799
    0x79b: v79b = ISZERO v79a
    0x79c: v79c = ISZERO v79b
    0x79e: MSTORE v796, v79c
    0x79f: v79f(0x20) = CONST 
    0x7a1: v7a1 = ADD v79f(0x20), v796
    0x7a5: v7a5(0x40) = CONST 
    0x7a7: v7a7 = MLOAD v7a5(0x40)
    0x7aa: v7aa = SUB v7a1, v7a7
    0x7ac: RETURN v7a7, v7aa

    Begin block 0x2aa80x6ef
    prev=[0x2a950x6ef], succ=[]
    =================================
    0x2aa80x6ef: THROW 

    Begin block 0x2209
    prev=[0x1f8d], succ=[0x2253, 0x2257]
    =================================
    0x2209_0x4: v2209_4 = PHI v1f7d(0x0), v6ef2a9b
    0x220a: v220a(0x9) = CONST 
    0x220c: v220c(0x0) = CONST 
    0x220e: v220e = CALLER 
    0x220f: v220f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2224: v2224 = AND v220f(0xffffffffffffffffffffffffffffffffffffffff), v220e
    0x2225: v2225(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x223a: v223a = AND v2225(0xffffffffffffffffffffffffffffffffffffffff), v2224
    0x223c: MSTORE v220c(0x0), v223a
    0x223d: v223d(0x20) = CONST 
    0x223f: v223f(0x20) = ADD v223d(0x20), v220c(0x0)
    0x2242: MSTORE v223f(0x20), v220a(0x9)
    0x2243: v2243(0x20) = CONST 
    0x2245: v2245(0x40) = ADD v2243(0x20), v223f(0x20)
    0x2246: v2246(0x0) = CONST 
    0x2248: v2248 = SHA3 v2246(0x0), v2245(0x40)
    0x2249: v2249 = SLOAD v2248
    0x224b: v224b = GT v2209_4, v2249
    0x224c: v224c = ISZERO v224b
    0x224d: v224d = ISZERO v224c
    0x224e: v224e = ISZERO v224d
    0x224f: v224f(0x2257) = CONST 
    0x2252: JUMPI v224f(0x2257), v224e

    Begin block 0x2253
    prev=[0x2209], succ=[]
    =================================
    0x2253: v2253(0x0) = CONST 
    0x2256: REVERT v2253(0x0), v2253(0x0)

    Begin block 0x2257
    prev=[0x2209], succ=[0x225c]
    =================================
    0x2258: v2258(0x0) = CONST 
    0x19844: v19844(0x225c) = CONST 
    0x19864: JUMP v19844(0x225c)

}

function transfer(address,uint256)() public {
    Begin block 0x7ad
    prev=[], succ=[0x7b5, 0x7b9]
    =================================
    0x7ae: v7ae = CALLVALUE 
    0x7b0: v7b0 = ISZERO v7ae
    0x7b1: v7b1(0x7b9) = CONST 
    0x7b4: JUMPI v7b1(0x7b9), v7b0

    Begin block 0x7b5
    prev=[0x7ad], succ=[]
    =================================
    0x7b5: v7b5(0x0) = CONST 
    0x7b8: REVERT v7b5(0x0), v7b5(0x0)

    Begin block 0x7b9
    prev=[0x7ad], succ=[0x2488]
    =================================
    0x7bb: v7bb(0x7f8) = CONST 
    0x7be: v7be(0x4) = CONST 
    0x7c1: v7c1 = CALLDATASIZE 
    0x7c2: v7c2 = SUB v7c1, v7be(0x4)
    0x7c4: v7c4 = ADD v7be(0x4), v7c2
    0x7c8: v7c8 = CALLDATALOAD v7be(0x4)
    0x7c9: v7c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7de: v7de = AND v7c9(0xffffffffffffffffffffffffffffffffffffffff), v7c8
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2(0x24) = ADD v7e0(0x20), v7be(0x4)
    0x7e8: v7e8 = CALLDATALOAD v7e2(0x24)
    0x7ea: v7ea(0x20) = CONST 
    0x7ec: v7ec(0x44) = ADD v7ea(0x20), v7e2(0x24)
    0x7f4: v7f4(0x2488) = CONST 
    0x7f7: JUMP v7f4(0x2488)

    Begin block 0x2488
    prev=[0x7b9], succ=[0x24c5, 0x24c9]
    =================================
    0x2489: v2489(0x0) = CONST 
    0x248c: v248c(0x60) = CONST 
    0x248e: v248e(0x0) = CONST 
    0x2490: v2490(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24a5: v24a5(0x0) = AND v2490(0xffffffffffffffffffffffffffffffffffffffff), v248e(0x0)
    0x24a7: v24a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24bc: v24bc = AND v24a7(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x24bd: v24bd = EQ v24bc, v24a5(0x0)
    0x24be: v24be = ISZERO v24bd
    0x24bf: v24bf = ISZERO v24be
    0x24c0: v24c0 = ISZERO v24bf
    0x24c1: v24c1(0x24c9) = CONST 
    0x24c4: JUMPI v24c1(0x24c9), v24c0

    Begin block 0x24c5
    prev=[0x2488], succ=[]
    =================================
    0x24c5: v24c5(0x0) = CONST 
    0x24c8: REVERT v24c5(0x0), v24c5(0x0)

    Begin block 0x24c9
    prev=[0x2488], succ=[0x2513, 0x2517]
    =================================
    0x24ca: v24ca(0x9) = CONST 
    0x24cc: v24cc(0x0) = CONST 
    0x24ce: v24ce = CALLER 
    0x24cf: v24cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24e4: v24e4 = AND v24cf(0xffffffffffffffffffffffffffffffffffffffff), v24ce
    0x24e5: v24e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24fa: v24fa = AND v24e5(0xffffffffffffffffffffffffffffffffffffffff), v24e4
    0x24fc: MSTORE v24cc(0x0), v24fa
    0x24fd: v24fd(0x20) = CONST 
    0x24ff: v24ff(0x20) = ADD v24fd(0x20), v24cc(0x0)
    0x2502: MSTORE v24ff(0x20), v24ca(0x9)
    0x2503: v2503(0x20) = CONST 
    0x2505: v2505(0x40) = ADD v2503(0x20), v24ff(0x20)
    0x2506: v2506(0x0) = CONST 
    0x2508: v2508 = SHA3 v2506(0x0), v2505(0x40)
    0x2509: v2509 = SLOAD v2508
    0x250b: v250b = GT v7e8, v2509
    0x250c: v250c = ISZERO v250b
    0x250d: v250d = ISZERO v250c
    0x250e: v250e = ISZERO v250d
    0x250f: v250f(0x2517) = CONST 
    0x2512: JUMPI v250f(0x2517), v250e

    Begin block 0x2513
    prev=[0x24c9], succ=[]
    =================================
    0x2513: v2513(0x0) = CONST 
    0x2516: REVERT v2513(0x0), v2513(0x0)

    Begin block 0x2517
    prev=[0x24c9], succ=[0x2520]
    =================================
    0x2518: v2518(0x2520) = CONST 
    0x251c: v251c(0x2b43) = CONST 
    0x251f: v251f_0 = CALLPRIVATE v251c(0x2b43), v7de, v2518(0x2520)

    Begin block 0x2520
    prev=[0x2517], succ=[0x2526, 0x2688]
    =================================
    0x2521: v2521 = ISZERO v251f_0
    0x2522: v2522(0x2688) = CONST 
    0x2525: JUMPI v2522(0x2688), v2521

    Begin block 0x2526
    prev=[0x2520], succ=[0x2548, 0x255c]
    =================================
    0x2529: v2529(0x1) = CONST 
    0x252b: v252b(0x40) = CONST 
    0x252d: v252d = MLOAD v252b(0x40)
    0x2531: MSTORE v252d, v2529(0x1)
    0x2533: v2533(0x1f) = CONST 
    0x2535: v2535(0x20) = ADD v2533(0x1f), v2529(0x1)
    0x2536: v2536(0x1f) = CONST 
    0x2538: v2538(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v2536(0x1f)
    0x2539: v2539(0x20) = AND v2538(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v2535(0x20)
    0x253a: v253a(0x20) = CONST 
    0x253c: v253c(0x40) = ADD v253a(0x20), v2539(0x20)
    0x253e: v253e = ADD v252d, v253c(0x40)
    0x253f: v253f(0x40) = CONST 
    0x2541: MSTORE v253f(0x40), v253e
    0x2543: v2543(0x0) = ISZERO v2529(0x1)
    0x2544: v2544(0x255c) = CONST 
    0x2547: JUMPI v2544(0x255c), v2543(0x0)

    Begin block 0x2548
    prev=[0x2526], succ=[0x255c]
    =================================
    0x2549: v2549(0x20) = CONST 
    0x254b: v254b = ADD v2549(0x20), v252d
    0x254c: v254c(0x20) = CONST 
    0x254f: v254f = MUL v2529(0x1), v254c(0x20)
    0x2551: v2551 = CODESIZE 
    0x2553: CODECOPY v254b, v2551, v254f
    0x2556: v2556 = ADD v254b, v254f
    0x1a244: v1a244(0x255c) = CONST 
    0x1a264: JUMP v1a244(0x255c)

    Begin block 0x255c
    prev=[0x2526, 0x2548], succ=[0x2606]
    =================================
    0x2561: v2561(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2576: v2576 = AND v2561(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x2577: v2577(0xc0ee0b8a) = CONST 
    0x257c: v257c = CALLER 
    0x257f: v257f(0x40) = CONST 
    0x2581: v2581 = MLOAD v257f(0x40)
    0x2583: v2583(0xffffffff) = CONST 
    0x2588: v2588(0xc0ee0b8a) = AND v2583(0xffffffff), v2577(0xc0ee0b8a)
    0x2589: v2589(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x25a7: v25a7(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v2589(0x100000000000000000000000000000000000000000000000000000000), v2588(0xc0ee0b8a)
    0x25a9: MSTORE v2581, v25a7(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x25aa: v25aa(0x4) = CONST 
    0x25ac: v25ac = ADD v25aa(0x4), v2581
    0x25af: v25af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25c4: v25c4 = AND v25af(0xffffffffffffffffffffffffffffffffffffffff), v257c
    0x25c5: v25c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25da: v25da = AND v25c5(0xffffffffffffffffffffffffffffffffffffffff), v25c4
    0x25dc: MSTORE v25ac, v25da
    0x25dd: v25dd(0x20) = CONST 
    0x25df: v25df = ADD v25dd(0x20), v25ac
    0x25e2: MSTORE v25df, v7e8
    0x25e3: v25e3(0x20) = CONST 
    0x25e5: v25e5 = ADD v25e3(0x20), v25df
    0x25e7: v25e7(0x20) = CONST 
    0x25e9: v25e9 = ADD v25e7(0x20), v25e5
    0x25ec: v25ec = SUB v25e9, v25ac
    0x25ee: MSTORE v25e5, v25ec
    0x25f2: v25f2 = MLOAD v252d
    0x25f4: MSTORE v25e9, v25f2
    0x25f5: v25f5(0x20) = CONST 
    0x25f7: v25f7 = ADD v25f5(0x20), v25e9
    0x25fb: v25fb = MLOAD v252d
    0x25fd: v25fd(0x20) = CONST 
    0x25ff: v25ff = ADD v25fd(0x20), v252d
    0x2604: v2604(0x0) = CONST 
    0x1ac44: v1ac44(0x2606) = CONST 
    0x1ac64: JUMP v1ac44(0x2606)

    Begin block 0x2606
    prev=[0x255c, 0x260f], succ=[0x260f, 0x2621]
    =================================
    0x2606_0x0: v2606_0 = PHI v2604(0x0), v261a
    0x2609: v2609 = LT v2606_0, v25fb
    0x260a: v260a = ISZERO v2609
    0x260b: v260b(0x2621) = CONST 
    0x260e: JUMPI v260b(0x2621), v260a

    Begin block 0x260f
    prev=[0x2606], succ=[0x2606]
    =================================
    0x260f_0x0: v260f_0 = PHI v2604(0x0), v261a
    0x2611: v2611 = ADD v25ff, v260f_0
    0x2612: v2612 = MLOAD v2611
    0x2615: v2615 = ADD v25f7, v260f_0
    0x2616: MSTORE v2615, v2612
    0x2617: v2617(0x20) = CONST 
    0x261a: v261a = ADD v260f_0, v2617(0x20)
    0x261d: v261d(0x2606) = CONST 
    0x2620: JUMP v261d(0x2606)

    Begin block 0x2621
    prev=[0x2606], succ=[0x2635, 0x264e]
    =================================
    0x262a: v262a = ADD v25fb, v25f7
    0x262c: v262c(0x1f) = CONST 
    0x262e: v262e = AND v262c(0x1f), v25fb
    0x2630: v2630 = ISZERO v262e
    0x2631: v2631(0x264e) = CONST 
    0x2634: JUMPI v2631(0x264e), v2630

    Begin block 0x2635
    prev=[0x2621], succ=[0x264e]
    =================================
    0x2637: v2637 = SUB v262a, v262e
    0x2639: v2639 = MLOAD v2637
    0x263a: v263a(0x1) = CONST 
    0x263d: v263d(0x20) = CONST 
    0x263f: v263f = SUB v263d(0x20), v262e
    0x2640: v2640(0x100) = CONST 
    0x2643: v2643 = EXP v2640(0x100), v263f
    0x2644: v2644 = SUB v2643, v263a(0x1)
    0x2645: v2645 = NOT v2644
    0x2646: v2646 = AND v2645, v2639
    0x2648: MSTORE v2637, v2646
    0x2649: v2649(0x20) = CONST 
    0x264b: v264b = ADD v2649(0x20), v2637
    0x1b644: v1b644(0x264e) = CONST 
    0x1b664: JUMP v1b644(0x264e)

    Begin block 0x264e
    prev=[0x2621, 0x2635], succ=[0x266b, 0x266f]
    =================================
    0x264e_0x1: v264e_1 = PHI v262a, v264b
    0x2656: v2656(0x0) = CONST 
    0x2658: v2658(0x40) = CONST 
    0x265a: v265a = MLOAD v2658(0x40)
    0x265d: v265d = SUB v264e_1, v265a
    0x265f: v265f(0x0) = CONST 
    0x2663: v2663 = EXTCODESIZE v2576
    0x2664: v2664 = ISZERO v2663
    0x2666: v2666 = ISZERO v2664
    0x2667: v2667(0x266f) = CONST 
    0x266a: JUMPI v2667(0x266f), v2666

    Begin block 0x266b
    prev=[0x264e], succ=[]
    =================================
    0x266b: v266b(0x0) = CONST 
    0x266e: REVERT v266b(0x0), v266b(0x0)

    Begin block 0x266f
    prev=[0x264e], succ=[0x267a, 0x2683]
    =================================
    0x2671: v2671 = GAS 
    0x2672: v2672 = CALL v2671, v2576, v265f(0x0), v265a, v265d, v265a, v2656(0x0)
    0x2673: v2673 = ISZERO v2672
    0x2675: v2675 = ISZERO v2673
    0x2676: v2676(0x2683) = CONST 
    0x2679: JUMPI v2676(0x2683), v2675

    Begin block 0x267a
    prev=[0x266f], succ=[]
    =================================
    0x267a: v267a = RETURNDATASIZE 
    0x267b: v267b(0x0) = CONST 
    0x267e: RETURNDATACOPY v267b(0x0), v267b(0x0), v267a
    0x267f: v267f = RETURNDATASIZE 
    0x2680: v2680(0x0) = CONST 
    0x2682: REVERT v2680(0x0), v267f

    Begin block 0x2683
    prev=[0x266f], succ=[0x2688]
    =================================
    0x1c044: v1c044(0x2688) = CONST 
    0x1c064: JUMP v1c044(0x2688)

    Begin block 0x2688
    prev=[0x2520, 0x2683], succ=[0x26d1]
    =================================
    0x2689: v2689(0x26d1) = CONST 
    0x268c: v268c(0x9) = CONST 
    0x268e: v268e(0x0) = CONST 
    0x2690: v2690 = CALLER 
    0x2691: v2691(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a6: v26a6 = AND v2691(0xffffffffffffffffffffffffffffffffffffffff), v2690
    0x26a7: v26a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26bc: v26bc = AND v26a7(0xffffffffffffffffffffffffffffffffffffffff), v26a6
    0x26be: MSTORE v268e(0x0), v26bc
    0x26bf: v26bf(0x20) = CONST 
    0x26c1: v26c1(0x20) = ADD v26bf(0x20), v268e(0x0)
    0x26c4: MSTORE v26c1(0x20), v268c(0x9)
    0x26c5: v26c5(0x20) = CONST 
    0x26c7: v26c7(0x40) = ADD v26c5(0x20), v26c1(0x20)
    0x26c8: v26c8(0x0) = CONST 
    0x26ca: v26ca = SHA3 v26c8(0x0), v26c7(0x40)
    0x26cb: v26cb = SLOAD v26ca
    0x26cd: v26cd(0x2b56) = CONST 
    0x26d0: v26d0_0 = CALLPRIVATE v26cd(0x2b56), v7e8, v26cb, v2689(0x26d1)

    Begin block 0x26d1
    prev=[0x2688], succ=[0x275d]
    =================================
    0x26d2: v26d2(0x9) = CONST 
    0x26d4: v26d4(0x0) = CONST 
    0x26d6: v26d6 = CALLER 
    0x26d7: v26d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26ec: v26ec = AND v26d7(0xffffffffffffffffffffffffffffffffffffffff), v26d6
    0x26ed: v26ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2702: v2702 = AND v26ed(0xffffffffffffffffffffffffffffffffffffffff), v26ec
    0x2704: MSTORE v26d4(0x0), v2702
    0x2705: v2705(0x20) = CONST 
    0x2707: v2707(0x20) = ADD v2705(0x20), v26d4(0x0)
    0x270a: MSTORE v2707(0x20), v26d2(0x9)
    0x270b: v270b(0x20) = CONST 
    0x270d: v270d(0x40) = ADD v270b(0x20), v2707(0x20)
    0x270e: v270e(0x0) = CONST 
    0x2710: v2710 = SHA3 v270e(0x0), v270d(0x40)
    0x2713: SSTORE v2710, v26d0_0
    0x2715: v2715(0x275d) = CONST 
    0x2718: v2718(0x9) = CONST 
    0x271a: v271a(0x0) = CONST 
    0x271d: v271d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2732: v2732 = AND v271d(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x2733: v2733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2748: v2748 = AND v2733(0xffffffffffffffffffffffffffffffffffffffff), v2732
    0x274a: MSTORE v271a(0x0), v2748
    0x274b: v274b(0x20) = CONST 
    0x274d: v274d(0x20) = ADD v274b(0x20), v271a(0x0)
    0x2750: MSTORE v274d(0x20), v2718(0x9)
    0x2751: v2751(0x20) = CONST 
    0x2753: v2753(0x40) = ADD v2751(0x20), v274d(0x20)
    0x2754: v2754(0x0) = CONST 
    0x2756: v2756 = SHA3 v2754(0x0), v2753(0x40)
    0x2757: v2757 = SLOAD v2756
    0x2759: v2759(0x2a95) = CONST 
    0x275c: v275c_0 = CALLPRIVATE v2759(0x2a95), v7e8, v2757, v2715(0x275d)

    Begin block 0x275d
    prev=[0x26d1], succ=[0x7f8]
    =================================
    0x275e: v275e(0x9) = CONST 
    0x2760: v2760(0x0) = CONST 
    0x2763: v2763(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2778: v2778 = AND v2763(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x2779: v2779(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x278e: v278e = AND v2779(0xffffffffffffffffffffffffffffffffffffffff), v2778
    0x2790: MSTORE v2760(0x0), v278e
    0x2791: v2791(0x20) = CONST 
    0x2793: v2793(0x20) = ADD v2791(0x20), v2760(0x0)
    0x2796: MSTORE v2793(0x20), v275e(0x9)
    0x2797: v2797(0x20) = CONST 
    0x2799: v2799(0x40) = ADD v2797(0x20), v2793(0x20)
    0x279a: v279a(0x0) = CONST 
    0x279c: v279c = SHA3 v279a(0x0), v2799(0x40)
    0x279f: SSTORE v279c, v275c_0
    0x27a2: v27a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27b7: v27b7 = AND v27a2(0xffffffffffffffffffffffffffffffffffffffff), v7de
    0x27b8: v27b8 = CALLER 
    0x27b9: v27b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27ce: v27ce = AND v27b9(0xffffffffffffffffffffffffffffffffffffffff), v27b8
    0x27cf: v27cf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x27f1: v27f1(0x40) = CONST 
    0x27f3: v27f3 = MLOAD v27f1(0x40)
    0x27f7: MSTORE v27f3, v7e8
    0x27f8: v27f8(0x20) = CONST 
    0x27fa: v27fa = ADD v27f8(0x20), v27f3
    0x27fe: v27fe(0x40) = CONST 
    0x2800: v2800 = MLOAD v27fe(0x40)
    0x2803: v2803 = SUB v27fa, v2800
    0x2805: LOG3 v2800, v2803, v27cf(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v27ce, v27b7
    0x2806: v2806(0x1) = CONST 
    0x2810: JUMP v7bb(0x7f8)

    Begin block 0x7f8
    prev=[0x275d], succ=[]
    =================================
    0x7f9: v7f9(0x40) = CONST 
    0x7fb: v7fb = MLOAD v7f9(0x40)
    0x7fe: v7fe = ISZERO v2806(0x1)
    0x7ff: v7ff = ISZERO v7fe
    0x800: v800 = ISZERO v7ff
    0x801: v801 = ISZERO v800
    0x803: MSTORE v7fb, v801
    0x804: v804(0x20) = CONST 
    0x806: v806 = ADD v804(0x20), v7fb
    0x80a: v80a(0x40) = CONST 
    0x80c: v80c = MLOAD v80a(0x40)
    0x80f: v80f = SUB v806, v80c
    0x811: RETURN v80c, v80f

}

function lockedSupply()() public {
    Begin block 0x812
    prev=[], succ=[0x81a, 0x81e]
    =================================
    0x813: v813 = CALLVALUE 
    0x815: v815 = ISZERO v813
    0x816: v816(0x81e) = CONST 
    0x819: JUMPI v816(0x81e), v815

    Begin block 0x81a
    prev=[0x812], succ=[]
    =================================
    0x81a: v81a(0x0) = CONST 
    0x81d: REVERT v81a(0x0), v81a(0x0)

    Begin block 0x81e
    prev=[0x812], succ=[0x2811]
    =================================
    0x820: v820(0x827) = CONST 
    0x823: v823(0x2811) = CONST 
    0x826: JUMP v823(0x2811)

    Begin block 0x2811
    prev=[0x81e], succ=[0x827]
    =================================
    0x2812: v2812(0x0) = CONST 
    0x2814: v2814(0x1) = CONST 
    0x2816: v2816 = SLOAD v2814(0x1)
    0x281a: JUMP v820(0x827)

    Begin block 0x827
    prev=[0x2811], succ=[]
    =================================
    0x828: v828(0x40) = CONST 
    0x82a: v82a = MLOAD v828(0x40)
    0x82e: MSTORE v82a, v2816
    0x82f: v82f(0x20) = CONST 
    0x831: v831 = ADD v82f(0x20), v82a
    0x835: v835(0x40) = CONST 
    0x837: v837 = MLOAD v835(0x40)
    0x83a: v83a = SUB v831, v837
    0x83c: RETURN v837, v83a

}

function increaseApproval(address,uint256)() public {
    Begin block 0x83d
    prev=[], succ=[0x845, 0x849]
    =================================
    0x83e: v83e = CALLVALUE 
    0x840: v840 = ISZERO v83e
    0x841: v841(0x849) = CONST 
    0x844: JUMPI v841(0x849), v840

    Begin block 0x845
    prev=[0x83d], succ=[]
    =================================
    0x845: v845(0x0) = CONST 
    0x848: REVERT v845(0x0), v845(0x0)

    Begin block 0x849
    prev=[0x83d], succ=[0x281b]
    =================================
    0x84b: v84b(0x888) = CONST 
    0x84e: v84e(0x4) = CONST 
    0x851: v851 = CALLDATASIZE 
    0x852: v852 = SUB v851, v84e(0x4)
    0x854: v854 = ADD v84e(0x4), v852
    0x858: v858 = CALLDATALOAD v84e(0x4)
    0x859: v859(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86e: v86e = AND v859(0xffffffffffffffffffffffffffffffffffffffff), v858
    0x870: v870(0x20) = CONST 
    0x872: v872(0x24) = ADD v870(0x20), v84e(0x4)
    0x878: v878 = CALLDATALOAD v872(0x24)
    0x87a: v87a(0x20) = CONST 
    0x87c: v87c(0x44) = ADD v87a(0x20), v872(0x24)
    0x884: v884(0x281b) = CONST 
    0x887: JUMP v884(0x281b)

    Begin block 0x281b
    prev=[0x849], succ=[0x28a3]
    =================================
    0x281c: v281c(0x0) = CONST 
    0x281e: v281e(0x28a3) = CONST 
    0x2821: v2821(0xa) = CONST 
    0x2823: v2823(0x0) = CONST 
    0x2825: v2825 = CALLER 
    0x2826: v2826(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x283b: v283b = AND v2826(0xffffffffffffffffffffffffffffffffffffffff), v2825
    0x283c: v283c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2851: v2851 = AND v283c(0xffffffffffffffffffffffffffffffffffffffff), v283b
    0x2853: MSTORE v2823(0x0), v2851
    0x2854: v2854(0x20) = CONST 
    0x2856: v2856(0x20) = ADD v2854(0x20), v2823(0x0)
    0x2859: MSTORE v2856(0x20), v2821(0xa)
    0x285a: v285a(0x20) = CONST 
    0x285c: v285c(0x40) = ADD v285a(0x20), v2856(0x20)
    0x285d: v285d(0x0) = CONST 
    0x285f: v285f = SHA3 v285d(0x0), v285c(0x40)
    0x2860: v2860(0x0) = CONST 
    0x2863: v2863(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2878: v2878 = AND v2863(0xffffffffffffffffffffffffffffffffffffffff), v86e
    0x2879: v2879(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x288e: v288e = AND v2879(0xffffffffffffffffffffffffffffffffffffffff), v2878
    0x2890: MSTORE v2860(0x0), v288e
    0x2891: v2891(0x20) = CONST 
    0x2893: v2893(0x20) = ADD v2891(0x20), v2860(0x0)
    0x2896: MSTORE v2893(0x20), v285f
    0x2897: v2897(0x20) = CONST 
    0x2899: v2899(0x40) = ADD v2897(0x20), v2893(0x20)
    0x289a: v289a(0x0) = CONST 
    0x289c: v289c = SHA3 v289a(0x0), v2899(0x40)
    0x289d: v289d = SLOAD v289c
    0x289f: v289f(0x2a95) = CONST 
    0x28a2: v28a2_0 = CALLPRIVATE v289f(0x2a95), v878, v289d, v281e(0x28a3)

    Begin block 0x28a3
    prev=[0x281b], succ=[0x888]
    =================================
    0x28a4: v28a4(0xa) = CONST 
    0x28a6: v28a6(0x0) = CONST 
    0x28a8: v28a8 = CALLER 
    0x28a9: v28a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28be: v28be = AND v28a9(0xffffffffffffffffffffffffffffffffffffffff), v28a8
    0x28bf: v28bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28d4: v28d4 = AND v28bf(0xffffffffffffffffffffffffffffffffffffffff), v28be
    0x28d6: MSTORE v28a6(0x0), v28d4
    0x28d7: v28d7(0x20) = CONST 
    0x28d9: v28d9(0x20) = ADD v28d7(0x20), v28a6(0x0)
    0x28dc: MSTORE v28d9(0x20), v28a4(0xa)
    0x28dd: v28dd(0x20) = CONST 
    0x28df: v28df(0x40) = ADD v28dd(0x20), v28d9(0x20)
    0x28e0: v28e0(0x0) = CONST 
    0x28e2: v28e2 = SHA3 v28e0(0x0), v28df(0x40)
    0x28e3: v28e3(0x0) = CONST 
    0x28e6: v28e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28fb: v28fb = AND v28e6(0xffffffffffffffffffffffffffffffffffffffff), v86e
    0x28fc: v28fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2911: v2911 = AND v28fc(0xffffffffffffffffffffffffffffffffffffffff), v28fb
    0x2913: MSTORE v28e3(0x0), v2911
    0x2914: v2914(0x20) = CONST 
    0x2916: v2916(0x20) = ADD v2914(0x20), v28e3(0x0)
    0x2919: MSTORE v2916(0x20), v28e2
    0x291a: v291a(0x20) = CONST 
    0x291c: v291c(0x40) = ADD v291a(0x20), v2916(0x20)
    0x291d: v291d(0x0) = CONST 
    0x291f: v291f = SHA3 v291d(0x0), v291c(0x40)
    0x2922: SSTORE v291f, v28a2_0
    0x2925: v2925(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x293a: v293a = AND v2925(0xffffffffffffffffffffffffffffffffffffffff), v86e
    0x293b: v293b = CALLER 
    0x293c: v293c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2951: v2951 = AND v293c(0xffffffffffffffffffffffffffffffffffffffff), v293b
    0x2952: v2952(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x2973: v2973(0xa) = CONST 
    0x2975: v2975(0x0) = CONST 
    0x2977: v2977 = CALLER 
    0x2978: v2978(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298d: v298d = AND v2978(0xffffffffffffffffffffffffffffffffffffffff), v2977
    0x298e: v298e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29a3: v29a3 = AND v298e(0xffffffffffffffffffffffffffffffffffffffff), v298d
    0x29a5: MSTORE v2975(0x0), v29a3
    0x29a6: v29a6(0x20) = CONST 
    0x29a8: v29a8(0x20) = ADD v29a6(0x20), v2975(0x0)
    0x29ab: MSTORE v29a8(0x20), v2973(0xa)
    0x29ac: v29ac(0x20) = CONST 
    0x29ae: v29ae(0x40) = ADD v29ac(0x20), v29a8(0x20)
    0x29af: v29af(0x0) = CONST 
    0x29b1: v29b1 = SHA3 v29af(0x0), v29ae(0x40)
    0x29b2: v29b2(0x0) = CONST 
    0x29b5: v29b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29ca: v29ca = AND v29b5(0xffffffffffffffffffffffffffffffffffffffff), v86e
    0x29cb: v29cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29e0: v29e0 = AND v29cb(0xffffffffffffffffffffffffffffffffffffffff), v29ca
    0x29e2: MSTORE v29b2(0x0), v29e0
    0x29e3: v29e3(0x20) = CONST 
    0x29e5: v29e5(0x20) = ADD v29e3(0x20), v29b2(0x0)
    0x29e8: MSTORE v29e5(0x20), v29b1
    0x29e9: v29e9(0x20) = CONST 
    0x29eb: v29eb(0x40) = ADD v29e9(0x20), v29e5(0x20)
    0x29ec: v29ec(0x0) = CONST 
    0x29ee: v29ee = SHA3 v29ec(0x0), v29eb(0x40)
    0x29ef: v29ef = SLOAD v29ee
    0x29f0: v29f0(0x40) = CONST 
    0x29f2: v29f2 = MLOAD v29f0(0x40)
    0x29f6: MSTORE v29f2, v29ef
    0x29f7: v29f7(0x20) = CONST 
    0x29f9: v29f9 = ADD v29f7(0x20), v29f2
    0x29fd: v29fd(0x40) = CONST 
    0x29ff: v29ff = MLOAD v29fd(0x40)
    0x2a02: v2a02 = SUB v29f9, v29ff
    0x2a04: LOG3 v29ff, v2a02, v2952(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v2951, v293a
    0x2a05: v2a05(0x1) = CONST 
    0x2a0d: JUMP v84b(0x888)

    Begin block 0x888
    prev=[0x28a3], succ=[]
    =================================
    0x889: v889(0x40) = CONST 
    0x88b: v88b = MLOAD v889(0x40)
    0x88e: v88e = ISZERO v2a05(0x1)
    0x88f: v88f = ISZERO v88e
    0x890: v890 = ISZERO v88f
    0x891: v891 = ISZERO v890
    0x893: MSTORE v88b, v891
    0x894: v894(0x20) = CONST 
    0x896: v896 = ADD v894(0x20), v88b
    0x89a: v89a(0x40) = CONST 
    0x89c: v89c = MLOAD v89a(0x40)
    0x89f: v89f = SUB v896, v89c
    0x8a1: RETURN v89c, v89f

}

function allowance(address,address)() public {
    Begin block 0x8a2
    prev=[], succ=[0x8aa, 0x8ae]
    =================================
    0x8a3: v8a3 = CALLVALUE 
    0x8a5: v8a5 = ISZERO v8a3
    0x8a6: v8a6(0x8ae) = CONST 
    0x8a9: JUMPI v8a6(0x8ae), v8a5

    Begin block 0x8aa
    prev=[0x8a2], succ=[]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ad: REVERT v8aa(0x0), v8aa(0x0)

    Begin block 0x8ae
    prev=[0x8a2], succ=[0x2a0e]
    =================================
    0x8b0: v8b0(0x903) = CONST 
    0x8b3: v8b3(0x4) = CONST 
    0x8b6: v8b6 = CALLDATASIZE 
    0x8b7: v8b7 = SUB v8b6, v8b3(0x4)
    0x8b9: v8b9 = ADD v8b3(0x4), v8b7
    0x8bd: v8bd = CALLDATALOAD v8b3(0x4)
    0x8be: v8be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d3: v8d3 = AND v8be(0xffffffffffffffffffffffffffffffffffffffff), v8bd
    0x8d5: v8d5(0x20) = CONST 
    0x8d7: v8d7(0x24) = ADD v8d5(0x20), v8b3(0x4)
    0x8dd: v8dd = CALLDATALOAD v8d7(0x24)
    0x8de: v8de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f3: v8f3 = AND v8de(0xffffffffffffffffffffffffffffffffffffffff), v8dd
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: v8f7(0x44) = ADD v8f5(0x20), v8d7(0x24)
    0x8ff: v8ff(0x2a0e) = CONST 
    0x902: JUMP v8ff(0x2a0e)

    Begin block 0x2a0e
    prev=[0x8ae], succ=[0x903]
    =================================
    0x2a0f: v2a0f(0x0) = CONST 
    0x2a11: v2a11(0xa) = CONST 
    0x2a13: v2a13(0x0) = CONST 
    0x2a16: v2a16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a2b: v2a2b = AND v2a16(0xffffffffffffffffffffffffffffffffffffffff), v8d3
    0x2a2c: v2a2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a41: v2a41 = AND v2a2c(0xffffffffffffffffffffffffffffffffffffffff), v2a2b
    0x2a43: MSTORE v2a13(0x0), v2a41
    0x2a44: v2a44(0x20) = CONST 
    0x2a46: v2a46(0x20) = ADD v2a44(0x20), v2a13(0x0)
    0x2a49: MSTORE v2a46(0x20), v2a11(0xa)
    0x2a4a: v2a4a(0x20) = CONST 
    0x2a4c: v2a4c(0x40) = ADD v2a4a(0x20), v2a46(0x20)
    0x2a4d: v2a4d(0x0) = CONST 
    0x2a4f: v2a4f = SHA3 v2a4d(0x0), v2a4c(0x40)
    0x2a50: v2a50(0x0) = CONST 
    0x2a53: v2a53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a68: v2a68 = AND v2a53(0xffffffffffffffffffffffffffffffffffffffff), v8f3
    0x2a69: v2a69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a7e: v2a7e = AND v2a69(0xffffffffffffffffffffffffffffffffffffffff), v2a68
    0x2a80: MSTORE v2a50(0x0), v2a7e
    0x2a81: v2a81(0x20) = CONST 
    0x2a83: v2a83(0x20) = ADD v2a81(0x20), v2a50(0x0)
    0x2a86: MSTORE v2a83(0x20), v2a4f
    0x2a87: v2a87(0x20) = CONST 
    0x2a89: v2a89(0x40) = ADD v2a87(0x20), v2a83(0x20)
    0x2a8a: v2a8a(0x0) = CONST 
    0x2a8c: v2a8c = SHA3 v2a8a(0x0), v2a89(0x40)
    0x2a8d: v2a8d = SLOAD v2a8c
    0x2a94: JUMP v8b0(0x903)

    Begin block 0x903
    prev=[0x2a0e], succ=[]
    =================================
    0x904: v904(0x40) = CONST 
    0x906: v906 = MLOAD v904(0x40)
    0x90a: MSTORE v906, v2a8d
    0x90b: v90b(0x20) = CONST 
    0x90d: v90d = ADD v90b(0x20), v906
    0x911: v911(0x40) = CONST 
    0x913: v913 = MLOAD v911(0x40)
    0x916: v916 = SUB v90d, v913
    0x918: RETURN v913, v916

}

function 0x919(v919arg0) private {
    Begin block 0x919
    prev=[], succ=[0x96b, 0x380e8]
    =================================
    0x91a: v91a(0x60) = CONST 
    0x91c: v91c(0x3) = CONST 
    0x91f: v91f = SLOAD v91c(0x3)
    0x920: v920(0x1) = CONST 
    0x923: v923(0x1) = CONST 
    0x925: v925 = AND v923(0x1), v91f
    0x926: v926 = ISZERO v925
    0x927: v927(0x100) = CONST 
    0x92a: v92a = MUL v927(0x100), v926
    0x92b: v92b = SUB v92a, v920(0x1)
    0x92c: v92c = AND v92b, v91f
    0x92d: v92d(0x2) = CONST 
    0x930: v930 = DIV v92c, v92d(0x2)
    0x932: v932(0x1f) = CONST 
    0x934: v934 = ADD v932(0x1f), v930
    0x935: v935(0x20) = CONST 
    0x939: v939 = DIV v934, v935(0x20)
    0x93a: v93a = MUL v939, v935(0x20)
    0x93b: v93b(0x20) = CONST 
    0x93d: v93d = ADD v93b(0x20), v93a
    0x93e: v93e(0x40) = CONST 
    0x940: v940 = MLOAD v93e(0x40)
    0x943: v943 = ADD v940, v93d
    0x944: v944(0x40) = CONST 
    0x946: MSTORE v944(0x40), v943
    0x94d: MSTORE v940, v930
    0x94e: v94e(0x20) = CONST 
    0x950: v950 = ADD v94e(0x20), v940
    0x953: v953 = SLOAD v91c(0x3)
    0x954: v954(0x1) = CONST 
    0x957: v957(0x1) = CONST 
    0x959: v959 = AND v957(0x1), v953
    0x95a: v95a = ISZERO v959
    0x95b: v95b(0x100) = CONST 
    0x95e: v95e = MUL v95b(0x100), v95a
    0x95f: v95f = SUB v95e, v954(0x1)
    0x960: v960 = AND v95f, v953
    0x961: v961(0x2) = CONST 
    0x964: v964 = DIV v960, v961(0x2)
    0x966: v966 = ISZERO v964
    0x967: v967(0x380e8) = CONST 
    0x96a: JUMPI v967(0x380e8), v966

    Begin block 0x96b
    prev=[0x919], succ=[0x973, 0x986]
    =================================
    0x96c: v96c(0x1f) = CONST 
    0x96e: v96e = LT v96c(0x1f), v964
    0x96f: v96f(0x986) = CONST 
    0x972: JUMPI v96f(0x986), v96e

    Begin block 0x973
    prev=[0x96b], succ=[0x38111]
    =================================
    0x973: v973(0x100) = CONST 
    0x978: v978 = SLOAD v91c(0x3)
    0x979: v979 = DIV v978, v973(0x100)
    0x97a: v97a = MUL v979, v973(0x100)
    0x97c: MSTORE v950, v97a
    0x97e: v97e(0x20) = CONST 
    0x980: v980 = ADD v97e(0x20), v950
    0x982: v982(0x38111) = CONST 
    0x985: JUMP v982(0x38111)

    Begin block 0x38111
    prev=[0x973], succ=[]
    =================================
    0x3811a: RETURNPRIVATE v919arg0, v940

    Begin block 0x986
    prev=[0x96b], succ=[0x994]
    =================================
    0x988: v988 = ADD v950, v964
    0x98b: v98b(0x0) = CONST 
    0x98d: MSTORE v98b(0x0), v91c(0x3)
    0x98e: v98e(0x20) = CONST 
    0x990: v990(0x0) = CONST 
    0x992: v992 = SHA3 v990(0x0), v98e(0x20)
    0x8044: v8044(0x994) = CONST 
    0x8064: JUMP v8044(0x994)

    Begin block 0x994
    prev=[0x986, 0x994], succ=[0x994, 0x9a8]
    =================================
    0x994_0x0: v994_0 = PHI v950, v9a0
    0x994_0x1: v994_1 = PHI v992, v99c
    0x996: v996 = SLOAD v994_1
    0x998: MSTORE v994_0, v996
    0x99a: v99a(0x1) = CONST 
    0x99c: v99c = ADD v99a(0x1), v994_1
    0x99e: v99e(0x20) = CONST 
    0x9a0: v9a0 = ADD v99e(0x20), v994_0
    0x9a3: v9a3 = GT v988, v9a0
    0x9a4: v9a4(0x994) = CONST 
    0x9a7: JUMPI v9a4(0x994), v9a3

    Begin block 0x9a8
    prev=[0x994], succ=[0x3818c]
    =================================
    0x9aa: v9aa = SUB v9a0, v988
    0x9ab: v9ab(0x1f) = CONST 
    0x9ad: v9ad = AND v9ab(0x1f), v9aa
    0x9af: v9af = ADD v988, v9ad
    0x8a44: v8a44(0x3818c) = CONST 
    0x8a64: JUMP v8a44(0x3818c)

    Begin block 0x3818c
    prev=[0x9a8], succ=[]
    =================================
    0x38195: RETURNPRIVATE v919arg0, v940

    Begin block 0x380e8
    prev=[0x919], succ=[]
    =================================
    0x380f1: RETURNPRIVATE v919arg0, v940

}

