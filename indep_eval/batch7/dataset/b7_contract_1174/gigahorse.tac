// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1174
// Public functions (24):
//   accountsBalances(uint256,address)  [0xd183434d]
//   accountsUsed(uint256,uint256)  [0x562557f7]
//   bannedCycles(uint256)  [0x37cc7cc0]
//   currentCycle()  [0xbab2f552]
//   cycleLength()  [0xeac471a0]
//   cycleLimit()  [0xefad6df3]
//   getAccountInfo(uint256,uint256)  [0xfa7d68f1]
//   getAddress(bytes32)  [0x21f8a721]
//   getInterest(uint256,uint256)  [0x728af7ec]
//   getMinimalBalance(uint256,address)  [0x5af73f3f]
//   getRate(uint256)  [0x57764094]
//   getRewardsCount(uint256)  [0x7332b520]
//   kill()  [0x41c0e1b5]
//   minimalRewardedBalance()  [0xb263f638]
//   name()  [0x6fdde03]
//   remove()  [0xa7f43779]
//   sendReward(uint256,uint256)  [0x76d438b0]
//   setAmbiAddress(address,bytes32)  [0x7948f523]
//   setBannedCycles(uint256[])  [0x5c89c10d]
//   setCycleLimit(uint256)  [0x986dcd4d]
//   setMinimalRewardedBalance(uint256)  [0x35930e13]
//   setStartTime(uint256)  [0x3e0a322d]
//   startTime()  [0x78e97925]
//   transfer(address,address)  [0xba45b0b8]
// Storage (9 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: uint256[]   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => int256))   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256[])   [from StorageOffset_Type]
// Access-guarded functions (1):
//   remove() guarded by stor0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x2e5ec]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x2e5ec) = CONST 
    0xa: JUMPI v7(0x2e5ec), v6

    Begin block 0xb
    prev=[0x0], succ=[0x1f, 0x17bb74]
    =================================
    0xb: vb(0xe0) = CONST 
    0xd: vd(0x2) = CONST 
    0xf: vf(0x100000000000000000000000000000000000000000000000000000000) = EXP vd(0x2), vb(0xe0)
    0x10: v10(0x0) = CONST 
    0x12: v12 = CALLDATALOAD v10(0x0)
    0x13: v13 = DIV v12, vf(0x100000000000000000000000000000000000000000000000000000000)
    0x14: v14(0x6fdde03) = CONST 
    0x1a: v1a = EQ v13, v14(0x6fdde03)
    0x16cb74: v16cb74(0x17bb74) = CONST 
    0x16cb94: JUMPI v16cb74(0x17bb74), v1a

    Begin block 0x1f
    prev=[0xb], succ=[0x2a, 0x17c574]
    =================================
    0x20: v20(0x21f8a721) = CONST 
    0x25: v25 = EQ v20(0x21f8a721), v13
    0x16d574: v16d574(0x17c574) = CONST 
    0x16d594: JUMPI v16d574(0x17c574), v25

    Begin block 0x2a
    prev=[0x1f], succ=[0x35, 0x17d974]
    =================================
    0x2b: v2b(0x35930e13) = CONST 
    0x30: v30 = EQ v2b(0x35930e13), v13
    0x16df74: v16df74(0x17d974) = CONST 
    0x16df94: JUMPI v16df74(0x17d974), v30

    Begin block 0x35
    prev=[0x2a], succ=[0x40, 0x17ed74]
    =================================
    0x36: v36(0x37cc7cc0) = CONST 
    0x3b: v3b = EQ v36(0x37cc7cc0), v13
    0x16e974: v16e974(0x17ed74) = CONST 
    0x16e994: JUMPI v16e974(0x17ed74), v3b

    Begin block 0x40
    prev=[0x35], succ=[0x4b, 0x180174]
    =================================
    0x41: v41(0x3e0a322d) = CONST 
    0x46: v46 = EQ v41(0x3e0a322d), v13
    0x16f374: v16f374(0x180174) = CONST 
    0x16f394: JUMPI v16f374(0x180174), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x181574]
    =================================
    0x4c: v4c(0x41c0e1b5) = CONST 
    0x51: v51 = EQ v4c(0x41c0e1b5), v13
    0x16fd74: v16fd74(0x181574) = CONST 
    0x16fd94: JUMPI v16fd74(0x181574), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x182974]
    =================================
    0x57: v57(0x562557f7) = CONST 
    0x5c: v5c = EQ v57(0x562557f7), v13
    0x170774: v170774(0x182974) = CONST 
    0x170794: JUMPI v170774(0x182974), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x183d74]
    =================================
    0x62: v62(0x57764094) = CONST 
    0x67: v67 = EQ v62(0x57764094), v13
    0x171174: v171174(0x183d74) = CONST 
    0x171194: JUMPI v171174(0x183d74), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x184774]
    =================================
    0x6d: v6d(0x5af73f3f) = CONST 
    0x72: v72 = EQ v6d(0x5af73f3f), v13
    0x171b74: v171b74(0x184774) = CONST 
    0x171b94: JUMPI v171b74(0x184774), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x185174]
    =================================
    0x78: v78(0x5c89c10d) = CONST 
    0x7d: v7d = EQ v78(0x5c89c10d), v13
    0x172574: v172574(0x185174) = CONST 
    0x172594: JUMPI v172574(0x185174), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x186574]
    =================================
    0x83: v83(0x728af7ec) = CONST 
    0x88: v88 = EQ v83(0x728af7ec), v13
    0x172f74: v172f74(0x186574) = CONST 
    0x172f94: JUMPI v172f74(0x186574), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x186f74]
    =================================
    0x8e: v8e(0x7332b520) = CONST 
    0x93: v93 = EQ v8e(0x7332b520), v13
    0x173974: v173974(0x186f74) = CONST 
    0x173994: JUMPI v173974(0x186f74), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x187974]
    =================================
    0x99: v99(0x76d438b0) = CONST 
    0x9e: v9e = EQ v99(0x76d438b0), v13
    0x174374: v174374(0x187974) = CONST 
    0x174394: JUMPI v174374(0x187974), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x188374]
    =================================
    0xa4: va4(0x78e97925) = CONST 
    0xa9: va9 = EQ va4(0x78e97925), v13
    0x174d74: v174d74(0x188374) = CONST 
    0x174d94: JUMPI v174d74(0x188374), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x188d74]
    =================================
    0xaf: vaf(0x7948f523) = CONST 
    0xb4: vb4 = EQ vaf(0x7948f523), v13
    0x175774: v175774(0x188d74) = CONST 
    0x175794: JUMPI v175774(0x188d74), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x189774]
    =================================
    0xba: vba(0x986dcd4d) = CONST 
    0xbf: vbf = EQ vba(0x986dcd4d), v13
    0x176174: v176174(0x189774) = CONST 
    0x176194: JUMPI v176174(0x189774), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x18ab74]
    =================================
    0xc5: vc5(0xa7f43779) = CONST 
    0xca: vca = EQ vc5(0xa7f43779), v13
    0x176b74: v176b74(0x18ab74) = CONST 
    0x176b94: JUMPI v176b74(0x18ab74), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x18b574]
    =================================
    0xd0: vd0(0xb263f638) = CONST 
    0xd5: vd5 = EQ vd0(0xb263f638), v13
    0x177574: v177574(0x18b574) = CONST 
    0x177594: JUMPI v177574(0x18b574), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x18bf74]
    =================================
    0xdb: vdb(0xba45b0b8) = CONST 
    0xe0: ve0 = EQ vdb(0xba45b0b8), v13
    0x177f74: v177f74(0x18bf74) = CONST 
    0x177f94: JUMPI v177f74(0x18bf74), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x18d374]
    =================================
    0xe6: ve6(0xbab2f552) = CONST 
    0xeb: veb = EQ ve6(0xbab2f552), v13
    0x178974: v178974(0x18d374) = CONST 
    0x178994: JUMPI v178974(0x18d374), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x18dd74]
    =================================
    0xf1: vf1(0xd183434d) = CONST 
    0xf6: vf6 = EQ vf1(0xd183434d), v13
    0x179374: v179374(0x18dd74) = CONST 
    0x179394: JUMPI v179374(0x18dd74), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x18e774]
    =================================
    0xfc: vfc(0xeac471a0) = CONST 
    0x101: v101 = EQ vfc(0xeac471a0), v13
    0x179d74: v179d74(0x18e774) = CONST 
    0x179d94: JUMPI v179d74(0x18e774), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x18f174]
    =================================
    0x107: v107(0xefad6df3) = CONST 
    0x10c: v10c = EQ v107(0xefad6df3), v13
    0x17a774: v17a774(0x18f174) = CONST 
    0x17a794: JUMPI v17a774(0x18f174), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x18fb74]
    =================================
    0x112: v112(0xfa7d68f1) = CONST 
    0x117: v117 = EQ v112(0xfa7d68f1), v13
    0x17b174: v17b174(0x18fb74) = CONST 
    0x17b194: JUMPI v17b174(0x18fb74), v117

    Begin block 0x11c
    prev=[0x111], succ=[]
    =================================
    0x11d: STOP 

    Begin block 0x18fb74
    prev=[0x111], succ=[]
    =================================
    0x18fb94: v18fb94(0x7eb) = CONST 
    0x18fbb4: CALLPRIVATE v18fb94(0x7eb)

    Begin block 0x18f174
    prev=[0x106], succ=[]
    =================================
    0x18f194: v18f194(0x7e2) = CONST 
    0x18f1b4: CALLPRIVATE v18f194(0x7e2)

    Begin block 0x18e774
    prev=[0xfb], succ=[]
    =================================
    0x18e794: v18e794(0x7d9) = CONST 
    0x18e7b4: CALLPRIVATE v18e794(0x7d9)

    Begin block 0x18dd74
    prev=[0xf0], succ=[]
    =================================
    0x18dd94: v18dd94(0x7b4) = CONST 
    0x18ddb4: CALLPRIVATE v18dd94(0x7b4)

    Begin block 0x18d374
    prev=[0xe5], succ=[]
    =================================
    0x18d394: v18d394(0x79c) = CONST 
    0x18d3b4: CALLPRIVATE v18d394(0x79c)

    Begin block 0x18bf74
    prev=[0xda], succ=[]
    =================================
    0x18bf94: v18bf94(0x6eb) = CONST 
    0x18bfb4: CALLPRIVATE v18bf94(0x6eb)

    Begin block 0x18b574
    prev=[0xcf], succ=[]
    =================================
    0x18b594: v18b594(0x6e2) = CONST 
    0x18b5b4: CALLPRIVATE v18b594(0x6e2)

    Begin block 0x18ab74
    prev=[0xc4], succ=[]
    =================================
    0x18ab94: v18ab94(0x6bb) = CONST 
    0x18abb4: CALLPRIVATE v18ab94(0x6bb)

    Begin block 0x189774
    prev=[0xb9], succ=[]
    =================================
    0x189794: v189794(0x61c) = CONST 
    0x1897b4: CALLPRIVATE v189794(0x61c)

    Begin block 0x188d74
    prev=[0xae], succ=[]
    =================================
    0x188d94: v188d94(0x5f7) = CONST 
    0x188db4: CALLPRIVATE v188d94(0x5f7)

    Begin block 0x188374
    prev=[0xa3], succ=[]
    =================================
    0x188394: v188394(0x5ee) = CONST 
    0x1883b4: CALLPRIVATE v188394(0x5ee)

    Begin block 0x187974
    prev=[0x98], succ=[]
    =================================
    0x187994: v187994(0x5c9) = CONST 
    0x1879b4: CALLPRIVATE v187994(0x5c9)

    Begin block 0x186f74
    prev=[0x8d], succ=[]
    =================================
    0x186f94: v186f94(0x5ae) = CONST 
    0x186fb4: CALLPRIVATE v186f94(0x5ae)

    Begin block 0x186574
    prev=[0x82], succ=[]
    =================================
    0x186594: v186594(0x596) = CONST 
    0x1865b4: CALLPRIVATE v186594(0x596)

    Begin block 0x185174
    prev=[0x77], succ=[]
    =================================
    0x185194: v185194(0x460) = CONST 
    0x1851b4: CALLPRIVATE v185194(0x460)

    Begin block 0x184774
    prev=[0x6c], succ=[]
    =================================
    0x184794: v184794(0x420) = CONST 
    0x1847b4: CALLPRIVATE v184794(0x420)

    Begin block 0x183d74
    prev=[0x61], succ=[]
    =================================
    0x183d94: v183d94(0x407) = CONST 
    0x183db4: CALLPRIVATE v183d94(0x407)

    Begin block 0x182974
    prev=[0x56], succ=[]
    =================================
    0x182994: v182994(0x3c0) = CONST 
    0x1829b4: CALLPRIVATE v182994(0x3c0)

    Begin block 0x181574
    prev=[0x4b], succ=[]
    =================================
    0x181594: v181594(0x320) = CONST 
    0x1815b4: CALLPRIVATE v181594(0x320)

    Begin block 0x180174
    prev=[0x40], succ=[]
    =================================
    0x180194: v180194(0x281) = CONST 
    0x1801b4: CALLPRIVATE v180194(0x281)

    Begin block 0x17ed74
    prev=[0x35], succ=[]
    =================================
    0x17ed94: v17ed94(0x244) = CONST 
    0x17edb4: CALLPRIVATE v17ed94(0x244)

    Begin block 0x17d974
    prev=[0x2a], succ=[]
    =================================
    0x17d994: v17d994(0x1a0) = CONST 
    0x17d9b4: CALLPRIVATE v17d994(0x1a0)

    Begin block 0x17c574
    prev=[0x1f], succ=[]
    =================================
    0x17c594: v17c594(0x127) = CONST 
    0x17c5b4: CALLPRIVATE v17c594(0x127)

    Begin block 0x17bb74
    prev=[0xb], succ=[]
    =================================
    0x17bb94: v17bb94(0x11e) = CONST 
    0x17bbb4: CALLPRIVATE v17bb94(0x11e)

    Begin block 0x2e5ec
    prev=[0x0], succ=[]
    =================================
    0x2e5ed: STOP 

}

function name()() public {
    Begin block 0x11e
    prev=[], succ=[0xa229e]
    =================================
    0x11f: v11f(0x2e60d) = CONST 
    0x122: v122(0x1) = CONST 
    0x124: v124 = SLOAD v122(0x1)
    0x126: JUMP v1ec6(0xa229e)
    0x1ec6: v1ec6(0xa229e) = CONST 

    Begin block 0xa229e
    prev=[0x11e], succ=[]
    =================================
    0xa229f: va229f(0x40) = CONST 
    0xa22a2: va22a2 = MLOAD va229f(0x40)
    0xa22a5: MSTORE va22a2, v124
    0xa22a6: va22a6 = MLOAD va229f(0x40)
    0xa22aa: va22aa = SUB va22a2, va22a6
    0xa22ab: va22ab(0x20) = CONST 
    0xa22ad: va22ad = ADD va22ab(0x20), va22aa
    0xa22af: RETURN va22a6, va22ad

}

function getAddress(bytes32)() public {
    Begin block 0x127
    prev=[], succ=[0x8bb]
    =================================
    0x128: v128(0x8bb) = CONST 
    0x12b: v12b(0x4) = CONST 
    0x12d: v12d = CALLDATALOAD v12b(0x4)
    0x28c6: v28c6(0x12e) = CONST 
    0x28e6: v28e6_0 = CALLPRIVATE v28c6(0x12e), v12d, v128(0x8bb)

    Begin block 0x8bb
    prev=[0x127], succ=[]
    =================================
    0x8bc: v8bc(0x40) = CONST 
    0x8bf: v8bf = MLOAD v8bc(0x40)
    0x8c0: v8c0(0x1) = CONST 
    0x8c2: v8c2(0xa0) = CONST 
    0x8c4: v8c4(0x2) = CONST 
    0x8c6: v8c6(0x10000000000000000000000000000000000000000) = EXP v8c4(0x2), v8c2(0xa0)
    0x8c7: v8c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c6(0x10000000000000000000000000000000000000000), v8c0(0x1)
    0x8cb: v8cb = AND v8c7(0xffffffffffffffffffffffffffffffffffffffff), v28e6_0
    0x8cd: MSTORE v8bf, v8cb
    0x8ce: v8ce = MLOAD v8bc(0x40)
    0x8d2: v8d2 = SUB v8bf, v8ce
    0x8d3: v8d3(0x20) = CONST 
    0x8d5: v8d5 = ADD v8d3(0x20), v8d2
    0x8d7: RETURN v8ce, v8d5

}

function 0x12e(v12earg0, v12earg1) private {
    Begin block 0x12e
    prev=[], succ=[0x17d034, 0x17cff4]
    =================================
    0x12f: v12f(0x40) = CONST 
    0x132: v132 = MLOAD v12f(0x40)
    0x133: v133(0x0) = CONST 
    0x136: v136 = SLOAD v133(0x0)
    0x137: v137(0x2ade6c3600000000000000000000000000000000000000000000000000000000) = CONST 
    0x159: MSTORE v132, v137(0x2ade6c3600000000000000000000000000000000000000000000000000000000)
    0x15a: v15a(0x4) = CONST 
    0x15d: v15d = ADD v132, v15a(0x4)
    0x160: MSTORE v15d, v12earg0
    0x162: v162 = MLOAD v12f(0x40)
    0x165: v165(0x1) = CONST 
    0x167: v167(0xa0) = CONST 
    0x169: v169(0x2) = CONST 
    0x16b: v16b(0x10000000000000000000000000000000000000000) = EXP v169(0x2), v167(0xa0)
    0x16c: v16c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16b(0x10000000000000000000000000000000000000000), v165(0x1)
    0x16d: v16d = AND v16c(0xffffffffffffffffffffffffffffffffffffffff), v136
    0x16f: v16f(0x2ade6c36) = CONST 
    0x175: v175(0x24) = CONST 
    0x179: v179 = ADD v175(0x24), v132
    0x17b: v17b(0x20) = CONST 
    0x182: v182 = SUB v132, v162
    0x183: v183 = ADD v182, v175(0x24)
    0x187: v187(0x61da) = CONST 
    0x18a: v18a = GAS 
    0x18b: v18b = SUB v18a, v187(0x61da)
    0x18c: v18c = CALL v18b, v16d, v133(0x0), v162, v183, v162, v17b(0x20)
    0x18d: v18d = ISZERO v18c
    0x18e: v18e(0x2) = CONST 
    0x17cf94: v17cf94 = ISZERO v18d
    0x17cfb4: v17cfb4(0x17d034) = CONST 
    0x17cfd4: JUMPI v17cfb4(0x17d034), v17cf94

    Begin block 0x17d034
    prev=[0x12e], succ=[0x2e63e]
    =================================
    0x194: v194(0x40) = CONST 
    0x196: v196 = MLOAD v194(0x40)
    0x197: v197 = MLOAD v196
    0x19a: v19a(0x2e63e) = CONST 
    0x19f: JUMP v19a(0x2e63e)

    Begin block 0x2e63e
    prev=[0x17d034], succ=[]
    =================================
    0x2e642: RETURNPRIVATE v12earg1, v197

    Begin block 0x17cff4
    prev=[0x12e], succ=[]
    =================================
    0x17d014: THROW 

}

function setMinimalRewardedBalance(uint256)() public {
    Begin block 0x1a0
    prev=[], succ=[0x1cc, 0x234]
    =================================
    0x1a1: v1a1(0x2e662) = CONST 
    0x1a4: v1a4(0x4) = CONST 
    0x1a6: v1a6 = CALLDATALOAD v1a4(0x4)
    0x1a7: v1a7(0x0) = CONST 
    0x1aa: v1aa = SLOAD v1a7(0x0)
    0x1ab: v1ab(0xd9) = CONST 
    0x1ad: v1ad(0x2) = CONST 
    0x1af: v1af(0x2000000000000000000000000000000000000000000000000000000) = EXP v1ad(0x2), v1ab(0xd9)
    0x1b0: v1b0(0x37bbb732b9) = CONST 
    0x1b6: v1b6(0x6f776e6572000000000000000000000000000000000000000000000000000000) = MUL v1b0(0x37bbb732b9), v1af(0x2000000000000000000000000000000000000000000000000000000)
    0x1b8: v1b8(0x1) = CONST 
    0x1ba: v1ba(0xa0) = CONST 
    0x1bc: v1bc(0x2) = CONST 
    0x1be: v1be(0x10000000000000000000000000000000000000000) = EXP v1bc(0x2), v1ba(0xa0)
    0x1bf: v1bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1be(0x10000000000000000000000000000000000000000), v1b8(0x1)
    0x1c3: v1c3 = AND v1bf(0xffffffffffffffffffffffffffffffffffffffff), v1aa
    0x1c4: v1c4 = EQ v1c3, v1a7(0x0)
    0x1c6: v1c6 = ISZERO v1c4
    0x1c8: v1c8(0x234) = CONST 
    0x1cb: JUMPI v1c8(0x234), v1c4

    Begin block 0x1cc
    prev=[0x1a0], succ=[0x17e3f4, 0x17e434]
    =================================
    0x1cd: v1cd(0x40) = CONST 
    0x1d0: v1d0 = MLOAD v1cd(0x40)
    0x1d1: v1d1(0x0) = CONST 
    0x1d4: v1d4 = SLOAD v1d1(0x0)
    0x1d5: v1d5(0x1) = CONST 
    0x1d7: v1d7 = SLOAD v1d5(0x1)
    0x1d8: v1d8(0xe4) = CONST 
    0x1da: v1da(0x2) = CONST 
    0x1dc: v1dc(0x1000000000000000000000000000000000000000000000000000000000) = EXP v1da(0x2), v1d8(0xe4)
    0x1dd: v1dd(0xa1add51) = CONST 
    0x1e2: v1e2(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v1dd(0xa1add51), v1dc(0x1000000000000000000000000000000000000000000000000000000000)
    0x1e4: MSTORE v1d0, v1e2(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x1e5: v1e5(0x4) = CONST 
    0x1e8: v1e8 = ADD v1d0, v1e5(0x4)
    0x1e9: MSTORE v1e8, v1d7
    0x1ea: v1ea(0x24) = CONST 
    0x1ed: v1ed = ADD v1d0, v1ea(0x24)
    0x1f0: MSTORE v1ed, v1b6(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x1f1: v1f1 = CALLER 
    0x1f2: v1f2(0x1) = CONST 
    0x1f4: v1f4(0xa0) = CONST 
    0x1f6: v1f6(0x2) = CONST 
    0x1f8: v1f8(0x10000000000000000000000000000000000000000) = EXP v1f6(0x2), v1f4(0xa0)
    0x1f9: v1f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f8(0x10000000000000000000000000000000000000000), v1f2(0x1)
    0x1fc: v1fc = AND v1f9(0xffffffffffffffffffffffffffffffffffffffff), v1f1
    0x1fd: v1fd(0x44) = CONST 
    0x200: v200 = ADD v1d0, v1fd(0x44)
    0x201: MSTORE v200, v1fc
    0x203: v203 = MLOAD v1cd(0x40)
    0x205: v205 = AND v1f9(0xffffffffffffffffffffffffffffffffffffffff), v1d4
    0x207: v207(0xa1add510) = CONST 
    0x20d: v20d(0x64) = CONST 
    0x211: v211 = ADD v20d(0x64), v1d0
    0x213: v213(0x20) = CONST 
    0x219: v219 = SUB v1d0, v203
    0x21c: v21c = ADD v20d(0x64), v219
    0x221: v221(0x61da) = CONST 
    0x224: v224 = GAS 
    0x225: v225 = SUB v224, v221(0x61da)
    0x226: v226 = CALL v225, v205, v1d1(0x0), v203, v21c, v203, v213(0x20)
    0x227: v227 = ISZERO v226
    0x228: v228(0x2) = CONST 
    0x17e394: v17e394 = ISZERO v227
    0x17e3b4: v17e3b4(0x17e434) = CONST 
    0x17e3d4: JUMPI v17e3b4(0x17e434), v17e394

    Begin block 0x17e3f4
    prev=[0x1cc], succ=[]
    =================================
    0x17e414: THROW 

    Begin block 0x17e434
    prev=[0x1cc], succ=[0x234]
    =================================
    0x22e: v22e(0x40) = CONST 
    0x230: v230 = MLOAD v22e(0x40)
    0x231: v231 = MLOAD v230
    0x32c6: v32c6(0x234) = CONST 
    0x32e6: JUMP v32c6(0x234)

    Begin block 0x234
    prev=[0x1a0, 0x17e434], succ=[0x23a, 0x2e683]
    =================================
    0x234_0x0: v234_0 = PHI v1c6, v231
    0x235: v235 = ISZERO v234_0
    0x236: v236(0x2e683) = CONST 
    0x239: JUMPI v236(0x2e683), v235

    Begin block 0x23a
    prev=[0x234], succ=[0xa2326]
    =================================
    0x23a: v23a(0x5) = CONST 
    0x23e: SSTORE v23a(0x5), v1a6
    0x3cc6: v3cc6(0xa2326) = CONST 
    0x3ce6: JUMP v3cc6(0xa2326)

    Begin block 0xa2326
    prev=[0x23a], succ=[0xb657e]
    =================================
    0xa67ad: va67ad(0xb657e) = CONST 
    0xa67cd: JUMP va67ad(0xb657e)

    Begin block 0xb657e
    prev=[0xa2326], succ=[0x2e662]
    =================================
    0xb6580: JUMP v1a1(0x2e662)

    Begin block 0x2e662
    prev=[0xb657e, 0xb6432], succ=[]
    =================================
    0x2e663: STOP 

    Begin block 0x2e683
    prev=[0x234], succ=[0xb6432]
    =================================
    0x32b0a: v32b0a(0xb6432) = CONST 
    0x32b2a: JUMP v32b0a(0xb6432)

    Begin block 0xb6432
    prev=[0x2e683], succ=[0x2e662]
    =================================
    0xb6434: JUMP v1a1(0x2e662)

}

function bannedCycles(uint256)() public {
    Begin block 0x244
    prev=[], succ=[0x17f834, 0x17f7f4]
    =================================
    0x245: v245(0x32b4a) = CONST 
    0x248: v248(0x4) = CONST 
    0x24a: v24a = CALLDATALOAD v248(0x4)
    0x24b: v24b(0x6) = CONST 
    0x24e: v24e = SLOAD v24b(0x6)
    0x252: v252 = LT v24a, v24e
    0x253: v253 = ISZERO v252
    0x254: v254(0x2) = CONST 
    0x17f794: v17f794 = ISZERO v253
    0x17f7b4: v17f7b4(0x17f834) = CONST 
    0x17f7d4: JUMPI v17f7b4(0x17f834), v17f794

    Begin block 0x17f834
    prev=[0x244], succ=[0x32b4a]
    =================================
    0x259: v259(0x0) = CONST 
    0x25b: MSTORE v259(0x0), v24b(0x6)
    0x25c: v25c(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f) = CONST 
    0x27d: v27d = ADD v25c(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f), v24a
    0x27e: v27e = SLOAD v27d
    0x280: JUMP v245(0x32b4a)

    Begin block 0x32b4a
    prev=[0x17f834], succ=[]
    =================================
    0x32b4b: v32b4b(0x40) = CONST 
    0x32b4e: v32b4e = MLOAD v32b4b(0x40)
    0x32b51: MSTORE v32b4e, v27e
    0x32b52: v32b52 = MLOAD v32b4b(0x40)
    0x32b56: v32b56 = SUB v32b4e, v32b52
    0x32b57: v32b57(0x20) = CONST 
    0x32b59: v32b59 = ADD v32b57(0x20), v32b56
    0x32b5b: RETURN v32b52, v32b59

    Begin block 0x17f7f4
    prev=[0x244], succ=[]
    =================================
    0x17f814: THROW 

}

function setStartTime(uint256)() public {
    Begin block 0x281
    prev=[], succ=[0x2ad, 0x315]
    =================================
    0x282: v282(0x32b7b) = CONST 
    0x285: v285(0x4) = CONST 
    0x287: v287 = CALLDATALOAD v285(0x4)
    0x288: v288(0x0) = CONST 
    0x28b: v28b = SLOAD v288(0x0)
    0x28c: v28c(0xd9) = CONST 
    0x28e: v28e(0x2) = CONST 
    0x290: v290(0x2000000000000000000000000000000000000000000000000000000) = EXP v28e(0x2), v28c(0xd9)
    0x291: v291(0x37bbb732b9) = CONST 
    0x297: v297(0x6f776e6572000000000000000000000000000000000000000000000000000000) = MUL v291(0x37bbb732b9), v290(0x2000000000000000000000000000000000000000000000000000000)
    0x299: v299(0x1) = CONST 
    0x29b: v29b(0xa0) = CONST 
    0x29d: v29d(0x2) = CONST 
    0x29f: v29f(0x10000000000000000000000000000000000000000) = EXP v29d(0x2), v29b(0xa0)
    0x2a0: v2a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29f(0x10000000000000000000000000000000000000000), v299(0x1)
    0x2a4: v2a4 = AND v2a0(0xffffffffffffffffffffffffffffffffffffffff), v28b
    0x2a5: v2a5 = EQ v2a4, v288(0x0)
    0x2a7: v2a7 = ISZERO v2a5
    0x2a9: v2a9(0x315) = CONST 
    0x2ac: JUMPI v2a9(0x315), v2a5

    Begin block 0x2ad
    prev=[0x281], succ=[0x180bf4, 0x180c34]
    =================================
    0x2ae: v2ae(0x40) = CONST 
    0x2b1: v2b1 = MLOAD v2ae(0x40)
    0x2b2: v2b2(0x0) = CONST 
    0x2b5: v2b5 = SLOAD v2b2(0x0)
    0x2b6: v2b6(0x1) = CONST 
    0x2b8: v2b8 = SLOAD v2b6(0x1)
    0x2b9: v2b9(0xe4) = CONST 
    0x2bb: v2bb(0x2) = CONST 
    0x2bd: v2bd(0x1000000000000000000000000000000000000000000000000000000000) = EXP v2bb(0x2), v2b9(0xe4)
    0x2be: v2be(0xa1add51) = CONST 
    0x2c3: v2c3(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v2be(0xa1add51), v2bd(0x1000000000000000000000000000000000000000000000000000000000)
    0x2c5: MSTORE v2b1, v2c3(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x2c6: v2c6(0x4) = CONST 
    0x2c9: v2c9 = ADD v2b1, v2c6(0x4)
    0x2ca: MSTORE v2c9, v2b8
    0x2cb: v2cb(0x24) = CONST 
    0x2ce: v2ce = ADD v2b1, v2cb(0x24)
    0x2d1: MSTORE v2ce, v297(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x2d2: v2d2 = CALLER 
    0x2d3: v2d3(0x1) = CONST 
    0x2d5: v2d5(0xa0) = CONST 
    0x2d7: v2d7(0x2) = CONST 
    0x2d9: v2d9(0x10000000000000000000000000000000000000000) = EXP v2d7(0x2), v2d5(0xa0)
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d9(0x10000000000000000000000000000000000000000), v2d3(0x1)
    0x2dd: v2dd = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d2
    0x2de: v2de(0x44) = CONST 
    0x2e1: v2e1 = ADD v2b1, v2de(0x44)
    0x2e2: MSTORE v2e1, v2dd
    0x2e4: v2e4 = MLOAD v2ae(0x40)
    0x2e6: v2e6 = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2b5
    0x2e8: v2e8(0xa1add510) = CONST 
    0x2ee: v2ee(0x64) = CONST 
    0x2f2: v2f2 = ADD v2ee(0x64), v2b1
    0x2f4: v2f4(0x20) = CONST 
    0x2fa: v2fa = SUB v2b1, v2e4
    0x2fd: v2fd = ADD v2ee(0x64), v2fa
    0x302: v302(0x61da) = CONST 
    0x305: v305 = GAS 
    0x306: v306 = SUB v305, v302(0x61da)
    0x307: v307 = CALL v306, v2e6, v2b2(0x0), v2e4, v2fd, v2e4, v2f4(0x20)
    0x308: v308 = ISZERO v307
    0x309: v309(0x2) = CONST 
    0x180b94: v180b94 = ISZERO v308
    0x180bb4: v180bb4(0x180c34) = CONST 
    0x180bd4: JUMPI v180bb4(0x180c34), v180b94

    Begin block 0x180bf4
    prev=[0x2ad], succ=[]
    =================================
    0x180c14: THROW 

    Begin block 0x180c34
    prev=[0x2ad], succ=[0x315]
    =================================
    0x30f: v30f(0x40) = CONST 
    0x311: v311 = MLOAD v30f(0x40)
    0x312: v312 = MLOAD v311
    0x50c6: v50c6(0x315) = CONST 
    0x50e6: JUMP v50c6(0x315)

    Begin block 0x315
    prev=[0x281, 0x180c34], succ=[0x31b, 0x32b9c]
    =================================
    0x315_0x0: v315_0 = PHI v2a7, v312
    0x316: v316 = ISZERO v315_0
    0x317: v317(0x32b9c) = CONST 
    0x31a: JUMPI v317(0x32b9c), v316

    Begin block 0x31b
    prev=[0x315], succ=[0x32b7b]
    =================================
    0x31c: v31c(0x3) = CONST 
    0x31e: SSTORE v31c(0x3), v287
    0x31f: JUMP v282(0x32b7b)

    Begin block 0x32b7b
    prev=[0x31b, 0xb6410], succ=[]
    =================================
    0x32b7c: STOP 

    Begin block 0x32b9c
    prev=[0x315], succ=[0xb6410]
    =================================
    0x37023: v37023(0xb6410) = CONST 
    0x37043: JUMP v37023(0xb6410)

    Begin block 0xb6410
    prev=[0x32b9c], succ=[0x32b7b]
    =================================
    0xb6412: JUMP v282(0x32b7b)

}

function kill()() public {
    Begin block 0x320
    prev=[], succ=[0x347, 0x3af]
    =================================
    0x321: v321(0x0) = CONST 
    0x324: v324 = SLOAD v321(0x0)
    0x325: v325(0x37063) = CONST 
    0x329: v329(0xd9) = CONST 
    0x32b: v32b(0x2) = CONST 
    0x32d: v32d(0x2000000000000000000000000000000000000000000000000000000) = EXP v32b(0x2), v329(0xd9)
    0x32e: v32e(0x37bbb732b9) = CONST 
    0x334: v334(0x6f776e6572000000000000000000000000000000000000000000000000000000) = MUL v32e(0x37bbb732b9), v32d(0x2000000000000000000000000000000000000000000000000000000)
    0x336: v336(0x1) = CONST 
    0x338: v338(0xa0) = CONST 
    0x33a: v33a(0x2) = CONST 
    0x33c: v33c(0x10000000000000000000000000000000000000000) = EXP v33a(0x2), v338(0xa0)
    0x33d: v33d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33c(0x10000000000000000000000000000000000000000), v336(0x1)
    0x33e: v33e = AND v33d(0xffffffffffffffffffffffffffffffffffffffff), v324
    0x33f: v33f = EQ v33e, v321(0x0)
    0x341: v341 = ISZERO v33f
    0x343: v343(0x3af) = CONST 
    0x346: JUMPI v343(0x3af), v33f

    Begin block 0x347
    prev=[0x320], succ=[0x182034, 0x181ff4]
    =================================
    0x348: v348(0x40) = CONST 
    0x34b: v34b = MLOAD v348(0x40)
    0x34c: v34c(0x0) = CONST 
    0x34f: v34f = SLOAD v34c(0x0)
    0x350: v350(0x1) = CONST 
    0x352: v352 = SLOAD v350(0x1)
    0x353: v353(0xe4) = CONST 
    0x355: v355(0x2) = CONST 
    0x357: v357(0x1000000000000000000000000000000000000000000000000000000000) = EXP v355(0x2), v353(0xe4)
    0x358: v358(0xa1add51) = CONST 
    0x35d: v35d(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v358(0xa1add51), v357(0x1000000000000000000000000000000000000000000000000000000000)
    0x35f: MSTORE v34b, v35d(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x360: v360(0x4) = CONST 
    0x363: v363 = ADD v34b, v360(0x4)
    0x364: MSTORE v363, v352
    0x365: v365(0x24) = CONST 
    0x368: v368 = ADD v34b, v365(0x24)
    0x36b: MSTORE v368, v334(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x36c: v36c = CALLER 
    0x36d: v36d(0x1) = CONST 
    0x36f: v36f(0xa0) = CONST 
    0x371: v371(0x2) = CONST 
    0x373: v373(0x10000000000000000000000000000000000000000) = EXP v371(0x2), v36f(0xa0)
    0x374: v374(0xffffffffffffffffffffffffffffffffffffffff) = SUB v373(0x10000000000000000000000000000000000000000), v36d(0x1)
    0x377: v377 = AND v374(0xffffffffffffffffffffffffffffffffffffffff), v36c
    0x378: v378(0x44) = CONST 
    0x37b: v37b = ADD v34b, v378(0x44)
    0x37c: MSTORE v37b, v377
    0x37e: v37e = MLOAD v348(0x40)
    0x380: v380 = AND v374(0xffffffffffffffffffffffffffffffffffffffff), v34f
    0x382: v382(0xa1add510) = CONST 
    0x388: v388(0x64) = CONST 
    0x38c: v38c = ADD v388(0x64), v34b
    0x38e: v38e(0x20) = CONST 
    0x394: v394 = SUB v34b, v37e
    0x397: v397 = ADD v388(0x64), v394
    0x39c: v39c(0x61da) = CONST 
    0x39f: v39f = GAS 
    0x3a0: v3a0 = SUB v39f, v39c(0x61da)
    0x3a1: v3a1 = CALL v3a0, v380, v34c(0x0), v37e, v397, v37e, v38e(0x20)
    0x3a2: v3a2 = ISZERO v3a1
    0x3a3: v3a3(0x2) = CONST 
    0x181f94: v181f94 = ISZERO v3a2
    0x181fb4: v181fb4(0x182034) = CONST 
    0x181fd4: JUMPI v181fb4(0x182034), v181f94

    Begin block 0x182034
    prev=[0x347], succ=[0x3af]
    =================================
    0x3a9: v3a9(0x40) = CONST 
    0x3ab: v3ab = MLOAD v3a9(0x40)
    0x3ac: v3ac = MLOAD v3ab
    0x5ac6: v5ac6(0x3af) = CONST 
    0x5ae6: JUMP v5ac6(0x3af)

    Begin block 0x3af
    prev=[0x320, 0x182034], succ=[0x3b5, 0x37084]
    =================================
    0x3af_0x0: v3af_0 = PHI v341, v3ac
    0x3b0: v3b0 = ISZERO v3af_0
    0x3b1: v3b1(0x37084) = CONST 
    0x3b4: JUMPI v3b1(0x37084), v3b0

    Begin block 0x3b5
    prev=[0x3af], succ=[]
    =================================
    0x3b5: v3b5 = CALLER 
    0x3b6: v3b6(0x1) = CONST 
    0x3b8: v3b8(0xa0) = CONST 
    0x3ba: v3ba(0x2) = CONST 
    0x3bc: v3bc(0x10000000000000000000000000000000000000000) = EXP v3ba(0x2), v3b8(0xa0)
    0x3bd: v3bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bc(0x10000000000000000000000000000000000000000), v3b6(0x1)
    0x3be: v3be = AND v3bd(0xffffffffffffffffffffffffffffffffffffffff), v3b5
    0x3bf: SELFDESTRUCT v3be

    Begin block 0x37084
    prev=[0x3af], succ=[0x37063]
    =================================
    0x37086: JUMP v325(0x37063)

    Begin block 0x37063
    prev=[0x37084], succ=[]
    =================================
    0x37064: STOP 

    Begin block 0x181ff4
    prev=[0x347], succ=[]
    =================================
    0x182014: THROW 

}

function accountsUsed(uint256,uint256)() public {
    Begin block 0x3c0
    prev=[], succ=[0x1833f4, 0x183434]
    =================================
    0x3c1: v3c1(0x8d8) = CONST 
    0x3c4: v3c4(0x4) = CONST 
    0x3c6: v3c6 = CALLDATALOAD v3c4(0x4)
    0x3c7: v3c7(0x24) = CONST 
    0x3c9: v3c9 = CALLDATALOAD v3c7(0x24)
    0x3ca: v3ca(0x8) = CONST 
    0x3cc: v3cc(0x20) = CONST 
    0x3ce: MSTORE v3cc(0x20), v3ca(0x8)
    0x3cf: v3cf(0x0) = CONST 
    0x3d3: MSTORE v3cf(0x0), v3c6
    0x3d4: v3d4(0x40) = CONST 
    0x3d7: v3d7 = SHA3 v3cf(0x0), v3d4(0x40)
    0x3d9: v3d9 = SLOAD v3d7
    0x3dd: v3dd = LT v3c9, v3d9
    0x3de: v3de = ISZERO v3dd
    0x3df: v3df(0x2) = CONST 
    0x183394: v183394 = ISZERO v3de
    0x1833b4: v1833b4(0x183434) = CONST 
    0x1833d4: JUMPI v1833b4(0x183434), v183394

    Begin block 0x1833f4
    prev=[0x3c0], succ=[]
    =================================
    0x183414: THROW 

    Begin block 0x183434
    prev=[0x3c0], succ=[0x8d8]
    =================================
    0x3e4: v3e4(0x0) = CONST 
    0x3e8: MSTORE v3e4(0x0), v3d7
    0x3e9: v3e9(0x20) = CONST 
    0x3ec: v3ec = SHA3 v3e4(0x0), v3e9(0x20)
    0x3ed: v3ed = ADD v3ec, v3c9
    0x3ee: v3ee = SLOAD v3ed
    0x3ef: v3ef(0x1) = CONST 
    0x3f1: v3f1(0xa0) = CONST 
    0x3f3: v3f3(0x2) = CONST 
    0x3f5: v3f5(0x10000000000000000000000000000000000000000) = EXP v3f3(0x2), v3f1(0xa0)
    0x3f6: v3f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f5(0x10000000000000000000000000000000000000000), v3ef(0x1)
    0x3f8: v3f8 = AND v3ee, v3f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x3fb: v3fb(0xa0) = CONST 
    0x3fd: v3fd(0x2) = CONST 
    0x3ff: v3ff(0x10000000000000000000000000000000000000000) = EXP v3fd(0x2), v3fb(0xa0)
    0x401: v401 = DIV v3ee, v3ff(0x10000000000000000000000000000000000000000)
    0x402: v402(0xff) = CONST 
    0x404: v404 = AND v402(0xff), v401
    0x406: JUMP v3c1(0x8d8)

    Begin block 0x8d8
    prev=[0x183434], succ=[]
    =================================
    0x8d9: v8d9(0x40) = CONST 
    0x8db: v8db = MLOAD v8d9(0x40)
    0x8de: v8de(0x1) = CONST 
    0x8e0: v8e0(0xa0) = CONST 
    0x8e2: v8e2(0x2) = CONST 
    0x8e4: v8e4(0x10000000000000000000000000000000000000000) = EXP v8e2(0x2), v8e0(0xa0)
    0x8e5: v8e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e4(0x10000000000000000000000000000000000000000), v8de(0x1)
    0x8e6: v8e6 = AND v8e5(0xffffffffffffffffffffffffffffffffffffffff), v3f8
    0x8e8: MSTORE v8db, v8e6
    0x8e9: v8e9(0x20) = CONST 
    0x8eb: v8eb = ADD v8e9(0x20), v8db
    0x8ee: MSTORE v8eb, v404
    0x8ef: v8ef(0x20) = CONST 
    0x8f1: v8f1 = ADD v8ef(0x20), v8eb
    0x8f6: v8f6(0x40) = CONST 
    0x8f8: v8f8 = MLOAD v8f6(0x40)
    0x8fb: v8fb = SUB v8f1, v8f8
    0x8fd: RETURN v8f8, v8fb

}

function getRate(uint256)() public {
    Begin block 0x407
    prev=[], succ=[0x370a6]
    =================================
    0x408: v408(0x370a6) = CONST 
    0x40b: v40b(0x4) = CONST 
    0x40d: v40d = CALLDATALOAD v40b(0x4)
    0x64c6: v64c6(0x40e) = CONST 
    0x64e6: v64e6_0 = CALLPRIVATE v64c6(0x40e), v40d, v408(0x370a6)

    Begin block 0x370a6
    prev=[0x407], succ=[]
    =================================
    0x370a7: v370a7(0x40) = CONST 
    0x370aa: v370aa = MLOAD v370a7(0x40)
    0x370ad: MSTORE v370aa, v64e6_0
    0x370ae: v370ae = MLOAD v370a7(0x40)
    0x370b2: v370b2 = SUB v370aa, v370ae
    0x370b3: v370b3(0x20) = CONST 
    0x370b5: v370b5 = ADD v370b3(0x20), v370b2
    0x370b7: RETURN v370ae, v370b5

}

function 0x40e(v40earg0, v40earg1) private {
    Begin block 0x40e
    prev=[], succ=[0x419, 0x929]
    =================================
    0x40f: v40f(0x0) = CONST 
    0x411: v411(0x9) = CONST 
    0x414: v414 = GT v40earg0, v411(0x9)
    0x415: v415(0x929) = CONST 
    0x418: JUMPI v415(0x929), v414

    Begin block 0x419
    prev=[0x40e], succ=[0x370d7]
    =================================
    0x41a: v41a(0x32) = CONST 
    0x41c: v41c(0x370d7) = CONST 
    0x41f: JUMP v41c(0x370d7)

    Begin block 0x370d7
    prev=[0x419], succ=[]
    =================================
    0x370db: RETURNPRIVATE v40earg1, v41a(0x32)

    Begin block 0x929
    prev=[0x40e], succ=[0x932, 0x939]
    =================================
    0x92a: v92a(0x12) = CONST 
    0x92d: v92d = GT v40earg0, v92a(0x12)
    0x92e: v92e(0x939) = CONST 
    0x931: JUMPI v92e(0x939), v92d

    Begin block 0x932
    prev=[0x929], succ=[0x44282]
    =================================
    0x933: v933(0x28) = CONST 
    0x935: v935(0x44282) = CONST 
    0x938: JUMP v935(0x44282)

    Begin block 0x44282
    prev=[0x932], succ=[]
    =================================
    0x44286: RETURNPRIVATE v40earg1, v933(0x28)

    Begin block 0x939
    prev=[0x929], succ=[0x942, 0x949]
    =================================
    0x93a: v93a(0x1b) = CONST 
    0x93d: v93d = GT v40earg0, v93a(0x1b)
    0x93e: v93e(0x949) = CONST 
    0x941: JUMPI v93e(0x949), v93d

    Begin block 0x942
    prev=[0x939], succ=[0x442a6]
    =================================
    0x943: v943(0x1e) = CONST 
    0x945: v945(0x442a6) = CONST 
    0x948: JUMP v945(0x442a6)

    Begin block 0x442a6
    prev=[0x942], succ=[]
    =================================
    0x442aa: RETURNPRIVATE v40earg1, v943(0x1e)

    Begin block 0x949
    prev=[0x939], succ=[0x952, 0x959]
    =================================
    0x94a: v94a(0x23) = CONST 
    0x94d: v94d = GT v40earg0, v94a(0x23)
    0x94e: v94e(0x959) = CONST 
    0x951: JUMPI v94e(0x959), v94d

    Begin block 0x952
    prev=[0x949], succ=[0x442ca]
    =================================
    0x953: v953(0x14) = CONST 
    0x955: v955(0x442ca) = CONST 
    0x958: JUMP v955(0x442ca)

    Begin block 0x442ca
    prev=[0x952], succ=[]
    =================================
    0x442ce: RETURNPRIVATE v40earg1, v953(0x14)

    Begin block 0x959
    prev=[0x949], succ=[0x963, 0x96a]
    =================================
    0x95b: v95b(0x24) = CONST 
    0x95d: v95d = EQ v95b(0x24), v40earg0
    0x95e: v95e = ISZERO v95d
    0x95f: v95f(0x96a) = CONST 
    0x962: JUMPI v95f(0x96a), v95e

    Begin block 0x963
    prev=[0x959], succ=[0x442ee]
    =================================
    0x964: v964(0x28) = CONST 
    0x966: v966(0x442ee) = CONST 
    0x969: JUMP v966(0x442ee)

    Begin block 0x442ee
    prev=[0x963], succ=[]
    =================================
    0x442f2: RETURNPRIVATE v40earg1, v964(0x28)

    Begin block 0x96a
    prev=[0x959], succ=[0x974, 0x987]
    =================================
    0x96b: v96b(0x4) = CONST 
    0x96d: v96d = SLOAD v96b(0x4)
    0x96f: v96f = GT v40earg0, v96d
    0x970: v970(0x987) = CONST 
    0x973: JUMPI v970(0x987), v96f

    Begin block 0x974
    prev=[0x96a], succ=[0x980, 0x98f]
    =================================
    0x974: v974(0x24) = CONST 
    0x977: v977 = MOD v40earg0, v974(0x24)
    0x978: v978(0x0) = CONST 
    0x97a: v97a = EQ v978(0x0), v977
    0x97b: v97b = ISZERO v97a
    0x97c: v97c(0x98f) = CONST 
    0x97f: JUMPI v97c(0x98f), v97b

    Begin block 0x980
    prev=[0x974], succ=[0x44312]
    =================================
    0x981: v981(0x14) = CONST 
    0x983: v983(0x44312) = CONST 
    0x986: JUMP v983(0x44312)

    Begin block 0x44312
    prev=[0x980], succ=[]
    =================================
    0x44316: RETURNPRIVATE v40earg1, v981(0x14)

    Begin block 0x98f
    prev=[0x974], succ=[0x4435a]
    =================================
    0x991: v991(0xa) = CONST 
    0x993: v993(0x4435a) = CONST 
    0x996: JUMP v993(0x4435a)

    Begin block 0x4435a
    prev=[0x98f], succ=[]
    =================================
    0x4435e: RETURNPRIVATE v40earg1, v991(0xa)

    Begin block 0x987
    prev=[0x96a], succ=[0x44336]
    =================================
    0x989: v989(0x0) = CONST 
    0x98b: v98b(0x44336) = CONST 
    0x98e: JUMP v98b(0x44336)

    Begin block 0x44336
    prev=[0x987], succ=[]
    =================================
    0x4433a: RETURNPRIVATE v40earg1, v989(0x0)

}

function getMinimalBalance(uint256,address)() public {
    Begin block 0x420
    prev=[], succ=[0x457, 0x3712c]
    =================================
    0x421: v421(0x370fb) = CONST 
    0x424: v424(0x4) = CONST 
    0x426: v426 = CALLDATALOAD v424(0x4)
    0x427: v427(0x24) = CONST 
    0x429: v429 = CALLDATALOAD v427(0x24)
    0x42a: v42a(0x0) = CONST 
    0x42e: MSTORE v42a(0x0), v426
    0x42f: v42f(0x7) = CONST 
    0x431: v431(0x20) = CONST 
    0x435: MSTORE v431(0x20), v42f(0x7)
    0x436: v436(0x40) = CONST 
    0x43a: v43a = SHA3 v42a(0x0), v436(0x40)
    0x43b: v43b(0x1) = CONST 
    0x43d: v43d(0xa0) = CONST 
    0x43f: v43f(0x2) = CONST 
    0x441: v441(0x10000000000000000000000000000000000000000) = EXP v43f(0x2), v43d(0xa0)
    0x442: v442(0xffffffffffffffffffffffffffffffffffffffff) = SUB v441(0x10000000000000000000000000000000000000000), v43b(0x1)
    0x444: v444 = AND v429, v442(0xffffffffffffffffffffffffffffffffffffffff)
    0x446: MSTORE v42a(0x0), v444
    0x449: MSTORE v431(0x20), v43a
    0x44b: v44b = SHA3 v42a(0x0), v436(0x40)
    0x44c: v44c = SLOAD v44b
    0x44d: v44d(0x0) = CONST 
    0x44f: v44f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v44d(0x0)
    0x451: v451 = EQ v44c, v44f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x452: v452 = ISZERO v451
    0x453: v453(0x3712c) = CONST 
    0x456: JUMPI v453(0x3712c), v452

    Begin block 0x457
    prev=[0x420], succ=[0xa680f]
    =================================
    0x6ec6: v6ec6(0xa680f) = CONST 
    0x6ee6: JUMP v6ec6(0xa680f)

    Begin block 0xa680f
    prev=[0x457], succ=[0x370fb]
    =================================
    0xa6815: JUMP v421(0x370fb)

    Begin block 0x370fb
    prev=[0x3712c, 0xa680f], succ=[]
    =================================
    0x370fb_0x0: v370fb_0 = PHI v42a(0x0), v44c
    0x370fc: v370fc(0x40) = CONST 
    0x370ff: v370ff = MLOAD v370fc(0x40)
    0x37102: MSTORE v370ff, v370fb_0
    0x37103: v37103 = MLOAD v370fc(0x40)
    0x37107: v37107 = SUB v370ff, v37103
    0x37108: v37108(0x20) = CONST 
    0x3710a: v3710a = ADD v37108(0x20), v37107
    0x3710c: RETURN v37103, v3710a

    Begin block 0x3712c
    prev=[0x420], succ=[0x370fb]
    =================================
    0x37132: JUMP v421(0x370fb)

}

function setBannedCycles(uint256[])() public {
    Begin block 0x460
    prev=[], succ=[0x4c7, 0x52f]
    =================================
    0x461: v461(0x40) = CONST 
    0x464: v464 = MLOAD v461(0x40)
    0x465: v465(0x4) = CONST 
    0x468: v468 = CALLDATALOAD v465(0x4)
    0x46b: v46b = ADD v465(0x4), v468
    0x46c: v46c = CALLDATALOAD v46b
    0x46d: v46d(0x20) = CONST 
    0x471: v471 = MUL v46d(0x20), v46c
    0x474: v474 = ADD v464, v471
    0x476: v476 = ADD v46d(0x20), v474
    0x479: MSTORE v461(0x40), v476
    0x47c: MSTORE v464, v46c
    0x47d: v47d(0x37152) = CONST 
    0x483: v483(0x24) = CONST 
    0x489: v489 = ADD v483(0x24), v468
    0x490: v490 = ADD v464, v46d(0x20)
    0x497: CALLDATACOPY v490, v489, v471
    0x4a2: v4a2(0x0) = CONST 
    0x4a5: v4a5 = SLOAD v4a2(0x0)
    0x4a6: v4a6(0xd9) = CONST 
    0x4a8: v4a8(0x2) = CONST 
    0x4aa: v4aa(0x2000000000000000000000000000000000000000000000000000000) = EXP v4a8(0x2), v4a6(0xd9)
    0x4ab: v4ab(0x37bbb732b9) = CONST 
    0x4b1: v4b1(0x6f776e6572000000000000000000000000000000000000000000000000000000) = MUL v4ab(0x37bbb732b9), v4aa(0x2000000000000000000000000000000000000000000000000000000)
    0x4b3: v4b3(0x1) = CONST 
    0x4b5: v4b5(0xa0) = CONST 
    0x4b7: v4b7(0x2) = CONST 
    0x4b9: v4b9(0x10000000000000000000000000000000000000000) = EXP v4b7(0x2), v4b5(0xa0)
    0x4ba: v4ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b9(0x10000000000000000000000000000000000000000), v4b3(0x1)
    0x4be: v4be = AND v4ba(0xffffffffffffffffffffffffffffffffffffffff), v4a5
    0x4bf: v4bf = EQ v4be, v4a2(0x0)
    0x4c1: v4c1 = ISZERO v4bf
    0x4c3: v4c3(0x52f) = CONST 
    0x4c6: JUMPI v4c3(0x52f), v4bf

    Begin block 0x4c7
    prev=[0x460], succ=[0x185bf4, 0x185c34]
    =================================
    0x4c8: v4c8(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c8(0x40)
    0x4cc: v4cc(0x0) = CONST 
    0x4cf: v4cf = SLOAD v4cc(0x0)
    0x4d0: v4d0(0x1) = CONST 
    0x4d2: v4d2 = SLOAD v4d0(0x1)
    0x4d3: v4d3(0xe4) = CONST 
    0x4d5: v4d5(0x2) = CONST 
    0x4d7: v4d7(0x1000000000000000000000000000000000000000000000000000000000) = EXP v4d5(0x2), v4d3(0xe4)
    0x4d8: v4d8(0xa1add51) = CONST 
    0x4dd: v4dd(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v4d8(0xa1add51), v4d7(0x1000000000000000000000000000000000000000000000000000000000)
    0x4df: MSTORE v4cb, v4dd(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x4e0: v4e0(0x4) = CONST 
    0x4e3: v4e3 = ADD v4cb, v4e0(0x4)
    0x4e4: MSTORE v4e3, v4d2
    0x4e5: v4e5(0x24) = CONST 
    0x4e8: v4e8 = ADD v4cb, v4e5(0x24)
    0x4eb: MSTORE v4e8, v4b1(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x4ec: v4ec = CALLER 
    0x4ed: v4ed(0x1) = CONST 
    0x4ef: v4ef(0xa0) = CONST 
    0x4f1: v4f1(0x2) = CONST 
    0x4f3: v4f3(0x10000000000000000000000000000000000000000) = EXP v4f1(0x2), v4ef(0xa0)
    0x4f4: v4f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f3(0x10000000000000000000000000000000000000000), v4ed(0x1)
    0x4f7: v4f7 = AND v4f4(0xffffffffffffffffffffffffffffffffffffffff), v4ec
    0x4f8: v4f8(0x44) = CONST 
    0x4fb: v4fb = ADD v4cb, v4f8(0x44)
    0x4fc: MSTORE v4fb, v4f7
    0x4fe: v4fe = MLOAD v4c8(0x40)
    0x500: v500 = AND v4f4(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x502: v502(0xa1add510) = CONST 
    0x508: v508(0x64) = CONST 
    0x50c: v50c = ADD v508(0x64), v4cb
    0x50e: v50e(0x20) = CONST 
    0x514: v514 = SUB v4cb, v4fe
    0x517: v517 = ADD v508(0x64), v514
    0x51c: v51c(0x61da) = CONST 
    0x51f: v51f = GAS 
    0x520: v520 = SUB v51f, v51c(0x61da)
    0x521: v521 = CALL v520, v500, v4cc(0x0), v4fe, v517, v4fe, v50e(0x20)
    0x522: v522 = ISZERO v521
    0x523: v523(0x2) = CONST 
    0x185b94: v185b94 = ISZERO v522
    0x185bb4: v185bb4(0x185c34) = CONST 
    0x185bd4: JUMPI v185bb4(0x185c34), v185b94

    Begin block 0x185bf4
    prev=[0x4c7], succ=[]
    =================================
    0x185c14: THROW 

    Begin block 0x185c34
    prev=[0x4c7], succ=[0x52f]
    =================================
    0x529: v529(0x40) = CONST 
    0x52b: v52b = MLOAD v529(0x40)
    0x52c: v52c = MLOAD v52b
    0x78c6: v78c6(0x52f) = CONST 
    0x78e6: JUMP v78c6(0x52f)

    Begin block 0x52f
    prev=[0x460, 0x185c34], succ=[0x535, 0x37173]
    =================================
    0x52f_0x0: v52f_0 = PHI v4c1, v52c
    0x530: v530 = ISZERO v52f_0
    0x531: v531(0x37173) = CONST 
    0x534: JUMPI v531(0x37173), v530

    Begin block 0x535
    prev=[0x52f], succ=[0x572, 0x997]
    =================================
    0x535: v535(0x6) = CONST 
    0x538: v538 = SLOAD v535(0x6)
    0x53a: v53a = MLOAD v464
    0x53d: SSTORE v535(0x6), v53a
    0x53e: v53e(0x0) = CONST 
    0x542: MSTORE v53e(0x0), v535(0x6)
    0x543: v543(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f) = CONST 
    0x566: v566 = ADD v543(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f), v538
    0x568: v568(0x20) = CONST 
    0x56b: v56b = ADD v464, v568(0x20)
    0x56d: v56d = ISZERO v53a
    0x56e: v56e(0x997) = CONST 
    0x571: JUMPI v56e(0x997), v56d

    Begin block 0x572
    prev=[0x535], succ=[0x578]
    =================================
    0x573: v573(0x20) = CONST 
    0x575: v575 = MUL v573(0x20), v53a
    0x577: v577 = ADD v56b, v575
    0x82c6: v82c6(0x578) = CONST 
    0x82e6: JUMP v82c6(0x578)

    Begin block 0x578
    prev=[0x572, 0x581], succ=[0x581, 0x997]
    =================================
    0x578_0x2: v578_2 = PHI v56b, v58b
    0x57b: v57b = GT v577, v578_2
    0x57c: v57c = ISZERO v57b
    0x57d: v57d(0x997) = CONST 
    0x580: JUMPI v57d(0x997), v57c

    Begin block 0x581
    prev=[0x578], succ=[0x578]
    =================================
    0x581_0x1: v581_1 = PHI v543(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f), v590
    0x581_0x2: v581_2 = PHI v56b, v58b
    0x582: v582 = MLOAD v581_2
    0x584: v584(0x0) = CONST 
    0x587: SSTORE v581_1, v582
    0x589: v589(0x20) = CONST 
    0x58b: v58b = ADD v589(0x20), v581_2
    0x58e: v58e(0x1) = CONST 
    0x590: v590 = ADD v58e(0x1), v581_1
    0x592: v592(0x578) = CONST 
    0x595: JUMP v592(0x578)

    Begin block 0x997
    prev=[0x535, 0x578], succ=[0x9b3]
    =================================
    0x997_0x1: v997_1 = PHI v543(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f), v590
    0x999: v999(0x9b3) = CONST 
    0xf0c6: vf0c6(0x99f) = CONST 
    0xf0e6: vf0e6_0 = CALLPRIVATE vf0c6(0x99f), v997_1, v566, v999(0x9b3)

    Begin block 0x9b3
    prev=[0x997], succ=[0x37152]
    =================================
    0x9b8: JUMP v47d(0x37152)

    Begin block 0x37152
    prev=[0x9b3, 0xb64a0], succ=[]
    =================================
    0x37153: STOP 

    Begin block 0x37173
    prev=[0x52f], succ=[0xb64a0]
    =================================
    0x3b5fa: v3b5fa(0xb64a0) = CONST 
    0x3b61a: JUMP v3b5fa(0xb64a0)

    Begin block 0xb64a0
    prev=[0x37173], succ=[0x37152]
    =================================
    0xb64a2: JUMP v47d(0x37152)

}

function getInterest(uint256,uint256)() public {
    Begin block 0x596
    prev=[], succ=[0x3b63a]
    =================================
    0x597: v597(0x3b63a) = CONST 
    0x59a: v59a(0x4) = CONST 
    0x59c: v59c = CALLDATALOAD v59a(0x4)
    0x59d: v59d(0x24) = CONST 
    0x59f: v59f = CALLDATALOAD v59d(0x24)
    0x8cc6: v8cc6(0x5a0) = CONST 
    0x8ce6: v8ce6_0 = CALLPRIVATE v8cc6(0x5a0), v59f, v59c, v597(0x3b63a)

    Begin block 0x3b63a
    prev=[0x596], succ=[]
    =================================
    0x3b63b: v3b63b(0x40) = CONST 
    0x3b63e: v3b63e = MLOAD v3b63b(0x40)
    0x3b641: MSTORE v3b63e, v8ce6_0
    0x3b642: v3b642 = MLOAD v3b63b(0x40)
    0x3b646: v3b646 = SUB v3b63e, v3b642
    0x3b647: v3b647(0x20) = CONST 
    0x3b649: v3b649 = ADD v3b647(0x20), v3b646
    0x3b64b: RETURN v3b642, v3b649

}

function 0x5a0(v5a0arg0, v5a0arg1, v5a0arg2) private {
    Begin block 0x5a0
    prev=[], succ=[0x9bd]
    =================================
    0x5a1: v5a1(0x0) = CONST 
    0x5a3: v5a3(0xe42) = CONST 
    0x5a6: v5a6(0x9bd) = CONST 
    0x5aa: v5aa(0x40e) = CONST 
    0x5ad: v5ad_0 = CALLPRIVATE v5aa(0x40e), v5a0arg0, v5a6(0x9bd)

    Begin block 0x9bd
    prev=[0x5a0], succ=[]
    =================================
    0x9bf: v9bf = MUL v5a0arg1, v5ad_0
    0x9c0: v9c0 = DIV v9bf, v5a3(0xe42)
    0x9c7: RETURNPRIVATE v5a0arg2, v9c0

}

function getRewardsCount(uint256)() public {
    Begin block 0x5ae
    prev=[], succ=[0x3b66b]
    =================================
    0x5af: v5af(0x3b66b) = CONST 
    0x5b2: v5b2(0x4) = CONST 
    0x5b4: v5b4 = CALLDATALOAD v5b2(0x4)
    0x5b5: v5b5(0x0) = CONST 
    0x5b9: MSTORE v5b5(0x0), v5b4
    0x5ba: v5ba(0x8) = CONST 
    0x5bc: v5bc(0x20) = CONST 
    0x5be: MSTORE v5bc(0x20), v5ba(0x8)
    0x5bf: v5bf(0x40) = CONST 
    0x5c2: v5c2 = SHA3 v5b5(0x0), v5bf(0x40)
    0x5c3: v5c3 = SLOAD v5c2
    0x96c6: v96c6(0xa6890) = CONST 
    0x96e6: v96e6_0 = CALLPRIVATE v96c6(0xa6890), v5c3, v5b4, v5af(0x3b66b)

    Begin block 0x3b66b
    prev=[0x5ae], succ=[]
    =================================
    0x3b66c: v3b66c(0x40) = CONST 
    0x3b66f: v3b66f = MLOAD v3b66c(0x40)
    0x3b672: MSTORE v3b66f, v96e6_0
    0x3b673: v3b673 = MLOAD v3b66c(0x40)
    0x3b677: v3b677 = SUB v3b66f, v3b673
    0x3b678: v3b678(0x20) = CONST 
    0x3b67a: v3b67a = ADD v3b678(0x20), v3b677
    0x3b67c: RETURN v3b673, v3b67a

}

function sendReward(uint256,uint256)() public {
    Begin block 0x5c9
    prev=[], succ=[0xcfc]
    =================================
    0x5ca: v5ca(0x3b69c) = CONST 
    0x5cd: v5cd(0x4) = CONST 
    0x5cf: v5cf = CALLDATALOAD v5cd(0x4)
    0x5d0: v5d0(0x24) = CONST 
    0x5d2: v5d2 = CALLDATALOAD v5d0(0x24)
    0x5d3: v5d3(0x0) = CONST 
    0x5d5: v5d5(0x0) = CONST 
    0x5d7: v5d7(0x0) = CONST 
    0x5d9: v5d9(0x0) = CONST 
    0x5db: v5db(0x0) = CONST 
    0x5dd: v5dd(0x0) = CONST 
    0x5df: v5df(0xabb) = CONST 
    0x5e3: v5e3(0x0) = CONST 
    0x5e5: v5e5(0x0) = CONST 
    0x5e7: v5e7(0xcfc) = CONST 
    0x5ea: v5ea(0x7a0) = CONST 
    0x5ed: v5ed_0 = CALLPRIVATE v5ea(0x7a0), v5e7(0xcfc)

    Begin block 0xcfc
    prev=[0x5c9], succ=[0xd05, 0xd0a]
    =================================
    0xcfe: vcfe = LT v5cf, v5ed_0
    0xcff: vcff = ISZERO vcfe
    0xd01: vd01(0xd0a) = CONST 
    0xd04: JUMPI vd01(0xd0a), vcff

    Begin block 0xd05
    prev=[0xcfc], succ=[0xd0a]
    =================================
    0xd07: vd07(0x0) = CONST 
    0xd09: vd09 = EQ vd07(0x0), v5cf
    0x140c6: v140c6(0xd0a) = CONST 
    0x140e6: JUMP v140c6(0xd0a)

    Begin block 0xd0a
    prev=[0xcfc, 0xd05], succ=[0xd10, 0xd1c]
    =================================
    0xd0a_0x0: vd0a_0 = PHI vcff, vd09
    0xd0b: vd0b = ISZERO vd0a_0
    0xd0c: vd0c(0xd1c) = CONST 
    0xd0f: JUMPI vd0c(0xd1c), vd0b

    Begin block 0xd10
    prev=[0xd0a], succ=[0x7599b]
    =================================
    0xd10: vd10(0x0) = CONST 
    0xd14: vd14(0x7599b) = CONST 
    0xd17: JUMP vd14(0x7599b)

    Begin block 0x7599b
    prev=[0xd10], succ=[0xabb]
    =================================
    0x759a0: JUMP v5df(0xabb)

    Begin block 0xabb
    prev=[0x759c0, 0xb63eb, 0x7599b], succ=[0xac2, 0xad5]
    =================================
    0xabb_0x0: vabb_0 = PHI vcf2(0x1), vd10(0x0), vd66(0x0)
    0xabc: vabc = ISZERO vabb_0
    0xabe: vabe(0xad5) = CONST 
    0xac1: JUMPI vabe(0xad5), vabc

    Begin block 0xac2
    prev=[0xabb], succ=[0xad5]
    =================================
    0xac3: vac3(0x0) = CONST 
    0xac7: MSTORE vac3(0x0), v5cf
    0xac8: vac8(0x8) = CONST 
    0xaca: vaca(0x20) = CONST 
    0xacc: MSTORE vaca(0x20), vac8(0x8)
    0xacd: vacd(0x40) = CONST 
    0xad0: vad0 = SHA3 vac3(0x0), vacd(0x40)
    0xad1: vad1 = SLOAD vad0
    0xad3: vad3 = LT v5d2, vad1
    0xad4: vad4 = ISZERO vad3
    0x10ec6: v10ec6(0xad5) = CONST 
    0x10ee6: JUMP v10ec6(0xad5)

    Begin block 0xad5
    prev=[0xabb, 0xac2], succ=[0xadb, 0xae3]
    =================================
    0xad5_0x0: vad5_0 = PHI vabc, vad4
    0xad6: vad6 = ISZERO vad5_0
    0xad7: vad7(0xae3) = CONST 
    0xada: JUMPI vad7(0xae3), vad6

    Begin block 0xadb
    prev=[0xad5], succ=[0x53dfc]
    =================================
    0xadb: vadb(0x0) = CONST 
    0xadf: vadf(0x53dfc) = CONST 
    0xae2: JUMP vadf(0x53dfc)

    Begin block 0x53dfc
    prev=[0xadb], succ=[0x3b69c]
    =================================
    0x53e06: JUMP v5ca(0x3b69c)

    Begin block 0x3b69c
    prev=[0x53e26, 0x53e50, 0x53dfc, 0xb65a0, 0xb6476], succ=[]
    =================================
    0x3b69c_0x0: v3b69c_0 = PHI vadb(0x0), vb1d(0x0), vb72(0x0), v443a2(0x1), va696f(0x1)
    0x3b69d: v3b69d(0x40) = CONST 
    0x3b6a0: v3b6a0 = MLOAD v3b69d(0x40)
    0x3b6a3: MSTORE v3b6a0, v3b69c_0
    0x3b6a4: v3b6a4 = MLOAD v3b69d(0x40)
    0x3b6a8: v3b6a8 = SUB v3b6a0, v3b6a4
    0x3b6a9: v3b6a9(0x20) = CONST 
    0x3b6ab: v3b6ab = ADD v3b6a9(0x20), v3b6a8
    0x3b6ad: RETURN v3b6a4, v3b6ab

    Begin block 0xae3
    prev=[0xad5], succ=[0x192df4, 0x192e34]
    =================================
    0xae4: vae4(0x0) = CONST 
    0xae8: MSTORE vae4(0x0), v5cf
    0xae9: vae9(0x8) = CONST 
    0xaeb: vaeb(0x20) = CONST 
    0xaed: MSTORE vaeb(0x20), vae9(0x8)
    0xaee: vaee(0x40) = CONST 
    0xaf1: vaf1 = SHA3 vae4(0x0), vaee(0x40)
    0xaf3: vaf3 = SLOAD vaf1
    0xaf7: vaf7 = LT v5d2, vaf3
    0xaf8: vaf8 = ISZERO vaf7
    0xaf9: vaf9(0x2) = CONST 
    0x192d94: v192d94 = ISZERO vaf8
    0x192db4: v192db4(0x192e34) = CONST 
    0x192dd4: JUMPI v192db4(0x192e34), v192d94

    Begin block 0x192df4
    prev=[0xae3], succ=[]
    =================================
    0x192e14: THROW 

    Begin block 0x192e34
    prev=[0xae3], succ=[0xb1d, 0xb25]
    =================================
    0xafe: vafe(0x0) = CONST 
    0xb02: MSTORE vafe(0x0), vaf1
    0xb03: vb03(0x20) = CONST 
    0xb06: vb06 = SHA3 vafe(0x0), vb03(0x20)
    0xb08: vb08 = ADD v5d2, vb06
    0xb0a: vb0a = SLOAD vb08
    0xb0e: vb0e(0xa0) = CONST 
    0xb10: vb10(0x2) = CONST 
    0xb12: vb12(0x10000000000000000000000000000000000000000) = EXP vb10(0x2), vb0e(0xa0)
    0xb14: vb14 = DIV vb0a, vb12(0x10000000000000000000000000000000000000000)
    0xb15: vb15(0xff) = CONST 
    0xb17: vb17 = AND vb15(0xff), vb14
    0xb18: vb18 = EQ vb17, vafe(0x0)
    0xb19: vb19(0xb25) = CONST 
    0xb1c: JUMPI vb19(0xb25), vb18

    Begin block 0xb1d
    prev=[0x192e34], succ=[0x53e26]
    =================================
    0xb1d: vb1d(0x0) = CONST 
    0xb21: vb21(0x53e26) = CONST 
    0xb24: JUMP vb21(0x53e26)

    Begin block 0x53e26
    prev=[0xb1d], succ=[0x3b69c]
    =================================
    0x53e30: JUMP v5ca(0x3b69c)

    Begin block 0xb25
    prev=[0x192e34], succ=[0xb57, 0xb7a]
    =================================
    0xb26: vb26(0x0) = CONST 
    0xb2a: MSTORE vb26(0x0), v5cf
    0xb2b: vb2b(0x7) = CONST 
    0xb2d: vb2d(0x20) = CONST 
    0xb31: MSTORE vb2d(0x20), vb2b(0x7)
    0xb32: vb32(0x40) = CONST 
    0xb36: vb36 = SHA3 vb26(0x0), vb32(0x40)
    0xb38: vb38 = SLOAD vb08
    0xb39: vb39(0x1) = CONST 
    0xb3b: vb3b(0xa0) = CONST 
    0xb3d: vb3d(0x2) = CONST 
    0xb3f: vb3f(0x10000000000000000000000000000000000000000) = EXP vb3d(0x2), vb3b(0xa0)
    0xb40: vb40(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb3f(0x10000000000000000000000000000000000000000), vb39(0x1)
    0xb41: vb41 = AND vb40(0xffffffffffffffffffffffffffffffffffffffff), vb38
    0xb43: MSTORE vb26(0x0), vb41
    0xb46: MSTORE vb2d(0x20), vb36
    0xb48: vb48 = SHA3 vb26(0x0), vb32(0x40)
    0xb49: vb49 = SLOAD vb48
    0xb4a: vb4a(0x5) = CONST 
    0xb4c: vb4c = SLOAD vb4a(0x5)
    0xb51: vb51 = SLT vb49, vb4c
    0xb52: vb52 = ISZERO vb51
    0xb53: vb53(0xb7a) = CONST 
    0xb56: JUMPI vb53(0xb7a), vb52

    Begin block 0xb57
    prev=[0xb25], succ=[0x53e50]
    =================================
    0xb57: vb57(0x2) = CONST 
    0xb5a: vb5a(0x0) = CONST 
    0xb5c: vb5c = ADD vb5a(0x0), vb08
    0xb5d: vb5d(0x14) = CONST 
    0xb5f: vb5f(0x100) = CONST 
    0xb62: vb62(0x10000000000000000000000000000000000000000) = EXP vb5f(0x100), vb5d(0x14)
    0xb64: vb64 = SLOAD vb5c
    0xb66: vb66(0xff) = CONST 
    0xb68: vb68(0xff0000000000000000000000000000000000000000) = MUL vb66(0xff), vb62(0x10000000000000000000000000000000000000000)
    0xb69: vb69(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vb68(0xff0000000000000000000000000000000000000000)
    0xb6a: vb6a = AND vb69(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vb64
    0xb6d: vb6d(0x20000000000000000000000000000000000000000) = MUL vb57(0x2), vb62(0x10000000000000000000000000000000000000000)
    0xb6e: vb6e = OR vb6d(0x20000000000000000000000000000000000000000), vb6a
    0xb70: SSTORE vb5c, vb6e
    0xb72: vb72(0x0) = CONST 
    0xb76: vb76(0x53e50) = CONST 
    0xb79: JUMP vb76(0x53e50)

    Begin block 0x53e50
    prev=[0xb57], succ=[0x3b69c]
    =================================
    0x53e5a: JUMP v5ca(0x3b69c)

    Begin block 0xb7a
    prev=[0xb25], succ=[0xb84]
    =================================
    0xb7b: vb7b(0xb84) = CONST 
    0xb80: vb80(0x5a0) = CONST 
    0xb83: vb83_0 = CALLPRIVATE vb80(0x5a0), v5cf, vb49, vb7b(0xb84)

    Begin block 0xb84
    prev=[0xb7a], succ=[0x9c8]
    =================================
    0xb87: vb87(0x9c8) = CONST 
    0xb8a: vb8a(0xd1) = CONST 
    0xb8c: vb8c(0x2) = CONST 
    0xb8e: vb8e(0x20000000000000000000000000000000000000000000000000000) = EXP vb8c(0x2), vb8a(0xd1)
    0xb8f: vb8f(0x32b631b7b4b7) = CONST 
    0xb96: vb96(0x656c636f696e0000000000000000000000000000000000000000000000000000) = MUL vb8f(0x32b631b7b4b7), vb8e(0x20000000000000000000000000000000000000000000000000000)
    0xb97: vb97(0x12e) = CONST 
    0xb9a: vb9a_0 = CALLPRIVATE vb97(0x12e), vb96(0x656c636f696e0000000000000000000000000000000000000000000000000000), vb87(0x9c8)

    Begin block 0x9c8
    prev=[0xb84], succ=[0x192434, 0x1923f4]
    =================================
    0x9c9: v9c9(0x40) = CONST 
    0x9cc: v9cc = MLOAD v9c9(0x40)
    0x9ce: v9ce = SLOAD vb08
    0x9cf: v9cf(0xf8b71c6400000000000000000000000000000000000000000000000000000000) = CONST 
    0x9f1: MSTORE v9cc, v9cf(0xf8b71c6400000000000000000000000000000000000000000000000000000000)
    0x9f2: v9f2(0x1) = CONST 
    0x9f4: v9f4(0xa0) = CONST 
    0x9f6: v9f6(0x2) = CONST 
    0x9f8: v9f8(0x10000000000000000000000000000000000000000) = EXP v9f6(0x2), v9f4(0xa0)
    0x9f9: v9f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f8(0x10000000000000000000000000000000000000000), v9f2(0x1)
    0x9fc: v9fc = AND v9f9(0xffffffffffffffffffffffffffffffffffffffff), v9ce
    0x9fd: v9fd(0x4) = CONST 
    0xa00: va00 = ADD v9cc, v9fd(0x4)
    0xa01: MSTORE va00, v9fc
    0xa02: va02(0x24) = CONST 
    0xa05: va05 = ADD v9cc, va02(0x24)
    0xa08: MSTORE va05, vb83_0
    0xa0a: va0a = MLOAD v9c9(0x40)
    0xa10: va10 = AND vb9a_0, v9f9(0xffffffffffffffffffffffffffffffffffffffff)
    0xa12: va12(0xf8b71c64) = CONST 
    0xa18: va18(0x44) = CONST 
    0xa1c: va1c = ADD va18(0x44), v9cc
    0xa1e: va1e(0x20) = CONST 
    0xa26: va26 = SUB v9cc, va0a
    0xa27: va27 = ADD va26, va18(0x44)
    0xa29: va29(0x0) = CONST 
    0xa2c: va2c(0x61da) = CONST 
    0xa2f: va2f = GAS 
    0xa30: va30 = SUB va2f, va2c(0x61da)
    0xa31: va31 = CALL va30, va10, va29(0x0), va0a, va27, va0a, va1e(0x20)
    0xa32: va32 = ISZERO va31
    0xa33: va33(0x2) = CONST 
    0x192394: v192394 = ISZERO va32
    0x1923b4: v1923b4(0x192434) = CONST 
    0x1923d4: JUMPI v1923b4(0x192434), v192394

    Begin block 0x192434
    prev=[0x9c8], succ=[0xa46, 0x443a1]
    =================================
    0xa39: va39(0x40) = CONST 
    0xa3b: va3b = MLOAD va39(0x40)
    0xa3c: va3c = MLOAD va3b
    0xa41: va41 = ISZERO va3c
    0xa42: va42(0x443a1) = CONST 
    0xa45: JUMPI va42(0x443a1), va41

    Begin block 0xa46
    prev=[0x192434], succ=[0xa696e]
    =================================
    0xa46: va46(0x40) = CONST 
    0xa49: va49 = MLOAD va46(0x40)
    0xa4b: va4b = SLOAD vb08
    0xa4e: MSTORE va49, vb83_0
    0xa4f: va4f(0x20) = CONST 
    0xa52: va52 = ADD va49, va4f(0x20)
    0xa55: MSTORE va52, v5d2
    0xa57: va57 = MLOAD va46(0x40)
    0xa5a: va5a(0x1) = CONST 
    0xa5c: va5c(0xa0) = CONST 
    0xa5e: va5e(0x2) = CONST 
    0xa60: va60(0x10000000000000000000000000000000000000000) = EXP va5e(0x2), va5c(0xa0)
    0xa61: va61(0xffffffffffffffffffffffffffffffffffffffff) = SUB va60(0x10000000000000000000000000000000000000000), va5a(0x1)
    0xa65: va65 = AND va61(0xffffffffffffffffffffffffffffffffffffffff), va4b
    0xa67: va67(0xe417c38cb96e748006d0ef1a56fec0de428abac103b6644bc30c745f54f54345) = CONST 
    0xa8c: va8c = SUB va49, va57
    0xa8d: va8d = ADD va8c, va46(0x40)
    0xa8f: LOG3 va57, va8d, va67(0xe417c38cb96e748006d0ef1a56fec0de428abac103b6644bc30c745f54f54345), va65, v5cf
    0xa90: va90(0x1) = CONST 
    0xa93: va93(0x0) = CONST 
    0xa95: va95 = ADD va93(0x0), vb08
    0xa96: va96(0x14) = CONST 
    0xa98: va98(0x100) = CONST 
    0xa9b: va9b(0x10000000000000000000000000000000000000000) = EXP va98(0x100), va96(0x14)
    0xa9d: va9d = SLOAD va95
    0xa9f: va9f(0xff) = CONST 
    0xaa1: vaa1(0xff0000000000000000000000000000000000000000) = MUL va9f(0xff), va9b(0x10000000000000000000000000000000000000000)
    0xaa2: vaa2(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vaa1(0xff0000000000000000000000000000000000000000)
    0xaa3: vaa3 = AND vaa2(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), va9d
    0xaa6: vaa6(0x10000000000000000000000000000000000000000) = MUL va90(0x1), va9b(0x10000000000000000000000000000000000000000)
    0xaa7: vaa7 = OR vaa6(0x10000000000000000000000000000000000000000), vaa3
    0xaa9: SSTORE va95, vaa7
    0xfac6: vfac6(0xa696e) = CONST 
    0xfae6: JUMP vfac6(0xa696e)

    Begin block 0xa696e
    prev=[0xa46], succ=[0xb65a0]
    =================================
    0xa696f: va696f(0x1) = CONST 
    0xb6389: vb6389(0xb65a0) = CONST 
    0xb63a9: JUMP vb6389(0xb65a0)

    Begin block 0xb65a0
    prev=[0xa696e], succ=[0x3b69c]
    =================================
    0xb65aa: JUMP v5ca(0x3b69c)

    Begin block 0x443a1
    prev=[0x192434], succ=[0xb6476]
    =================================
    0x443a2: v443a2(0x1) = CONST 
    0x53dbc: v53dbc(0xb6476) = CONST 
    0x53ddc: JUMP v53dbc(0xb6476)

    Begin block 0xb6476
    prev=[0x443a1], succ=[0x3b69c]
    =================================
    0xb6480: JUMP v5ca(0x3b69c)

    Begin block 0x1923f4
    prev=[0x9c8], succ=[]
    =================================
    0x192414: THROW 

    Begin block 0xd1c
    prev=[0xd0a, 0xd18], succ=[0xcf1, 0xd27]
    =================================
    0xd1c_0x0: vd1c_0 = PHI v5e5(0x0), vd1b
    0xd1d: vd1d(0x6) = CONST 
    0xd1f: vd1f = SLOAD vd1d(0x6)
    0xd21: vd21 = LT vd1c_0, vd1f
    0xd22: vd22 = ISZERO vd21
    0xd23: vd23(0xcf1) = CONST 
    0xd26: JUMPI vd23(0xcf1), vd22

    Begin block 0xcf1
    prev=[0xd1c], succ=[0xb63eb]
    =================================
    0xcf2: vcf2(0x1) = CONST 
    0x136c6: v136c6(0xb63eb) = CONST 
    0x136e6: JUMP v136c6(0xb63eb)

    Begin block 0xb63eb
    prev=[0xcf1], succ=[0xabb]
    =================================
    0xb63f0: JUMP v5df(0xabb)

    Begin block 0xd27
    prev=[0xd1c], succ=[0x194bf4, 0x194c34]
    =================================
    0xd27_0x0: vd27_0 = PHI v5e5(0x0), vd1b
    0xd28: vd28(0x6) = CONST 
    0xd2a: vd2a(0x0) = CONST 
    0xd2f: vd2f = SLOAD vd28(0x6)
    0xd31: vd31 = LT vd27_0, vd2f
    0xd32: vd32 = ISZERO vd31
    0xd33: vd33(0x2) = CONST 
    0x194b94: v194b94 = ISZERO vd32
    0x194bb4: v194bb4(0x194c34) = CONST 
    0x194bd4: JUMPI v194bb4(0x194c34), v194b94

    Begin block 0x194bf4
    prev=[0xd27], succ=[]
    =================================
    0x194c14: THROW 

    Begin block 0x194c34
    prev=[0xd27], succ=[0xd18, 0xd66]
    =================================
    0xd37: vd37(0x0) = CONST 
    0xd3c: MSTORE vd37(0x0), vd28(0x6)
    0xd3d: vd3d(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f) = CONST 
    0xd5e: vd5e = ADD vd3d(0xf652222313e28459528d920b65115c16c04f3efc82aaedc97be59f3f377c0d3f), v194c34_0
    0xd5f: vd5f = SLOAD vd5e
    0xd60: vd60 = EQ vd5f, v5cf
    0xd61: vd61 = ISZERO vd60
    0xd62: vd62(0xd18) = CONST 
    0xd65: JUMPI vd62(0xd18), vd61
    0x194c34_0x0: v194c34_0 = PHI v5e5(0x0), vd1b

    Begin block 0xd18
    prev=[0x194c34], succ=[0xd1c]
    =================================
    0xd18_0x0: vd18_0 = PHI v5e5(0x0), vd1b
    0xd19: vd19(0x1) = CONST 
    0xd1b: vd1b = ADD vd19(0x1), vd18_0
    0x14ac6: v14ac6(0xd1c) = CONST 
    0x14ae6: JUMP v14ac6(0xd1c)

    Begin block 0xd66
    prev=[0x194c34], succ=[0x759c0]
    =================================
    0xd66: vd66(0x0) = CONST 
    0xd6a: vd6a(0x759c0) = CONST 
    0xd6d: JUMP vd6a(0x759c0)

    Begin block 0x759c0
    prev=[0xd66], succ=[0xabb]
    =================================
    0x759c5: JUMP v5df(0xabb)

}

function startTime()() public {
    Begin block 0x5ee
    prev=[], succ=[0xa68b4]
    =================================
    0x5ef: v5ef(0x3b6cd) = CONST 
    0x5f2: v5f2(0x3) = CONST 
    0x5f4: v5f4 = SLOAD v5f2(0x3)
    0x5f6: JUMP va0c6(0xa68b4)
    0xa0c6: va0c6(0xa68b4) = CONST 

    Begin block 0xa68b4
    prev=[0x5ee], succ=[]
    =================================
    0xa68b5: va68b5(0x40) = CONST 
    0xa68b8: va68b8 = MLOAD va68b5(0x40)
    0xa68bb: MSTORE va68b8, v5f4
    0xa68bc: va68bc = MLOAD va68b5(0x40)
    0xa68c0: va68c0 = SUB va68b8, va68bc
    0xa68c1: va68c1(0x20) = CONST 
    0xa68c3: va68c3 = ADD va68c1(0x20), va68c0
    0xa68c5: RETURN va68bc, va68c3

}

function setAmbiAddress(address,bytes32)() public {
    Begin block 0x5f7
    prev=[], succ=[0x618, 0xbca]
    =================================
    0x5f8: v5f8(0x3b6fe) = CONST 
    0x5fb: v5fb(0x4) = CONST 
    0x5fd: v5fd = CALLDATALOAD v5fb(0x4)
    0x5fe: v5fe(0x24) = CONST 
    0x600: v600 = CALLDATALOAD v5fe(0x24)
    0x601: v601(0x0) = CONST 
    0x604: v604 = SLOAD v601(0x0)
    0x609: v609(0x1) = CONST 
    0x60b: v60b(0xa0) = CONST 
    0x60d: v60d(0x2) = CONST 
    0x60f: v60f(0x10000000000000000000000000000000000000000) = EXP v60d(0x2), v60b(0xa0)
    0x610: v610(0xffffffffffffffffffffffffffffffffffffffff) = SUB v60f(0x10000000000000000000000000000000000000000), v609(0x1)
    0x611: v611 = AND v610(0xffffffffffffffffffffffffffffffffffffffff), v604
    0x613: v613 = EQ v601(0x0), v611
    0x614: v614(0xbca) = CONST 
    0x617: JUMPI v614(0xbca), v613

    Begin block 0x618
    prev=[0x5f7], succ=[0x3b72f]
    =================================
    0x618: v618(0x3b72f) = CONST 
    0x61b: JUMP v618(0x3b72f)

    Begin block 0x3b72f
    prev=[0x618], succ=[0x3b6fe]
    =================================
    0x3b736: JUMP v5f8(0x3b6fe)

    Begin block 0x3b6fe
    prev=[0x3b72f, 0x75950, 0xb650b, 0xb64c2], succ=[]
    =================================
    0x3b6fe_0x0: v3b6fe_0 = PHI v601(0x0), vc91(0x0), v53e7b(0x1), v64be6(0x1)
    0x3b6ff: v3b6ff(0x40) = CONST 
    0x3b702: v3b702 = MLOAD v3b6ff(0x40)
    0x3b705: MSTORE v3b702, v3b6fe_0
    0x3b706: v3b706 = MLOAD v3b6ff(0x40)
    0x3b70a: v3b70a = SUB v3b702, v3b706
    0x3b70b: v3b70b(0x20) = CONST 
    0x3b70d: v3b70d = ADD v3b70b(0x20), v3b70a
    0x3b70f: RETURN v3b706, v3b70d

    Begin block 0xbca
    prev=[0x5f7], succ=[0x193834, 0x1937f4]
    =================================
    0xbce: vbce = ADDRESS 
    0xbcf: vbcf(0x1) = CONST 
    0xbd1: vbd1(0xa0) = CONST 
    0xbd3: vbd3(0x2) = CONST 
    0xbd5: vbd5(0x10000000000000000000000000000000000000000) = EXP vbd3(0x2), vbd1(0xa0)
    0xbd6: vbd6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd5(0x10000000000000000000000000000000000000000), vbcf(0x1)
    0xbd7: vbd7 = AND vbd6(0xffffffffffffffffffffffffffffffffffffffff), vbce
    0xbd9: vbd9(0x1) = CONST 
    0xbdb: vbdb(0xa0) = CONST 
    0xbdd: vbdd(0x2) = CONST 
    0xbdf: vbdf(0x10000000000000000000000000000000000000000) = EXP vbdd(0x2), vbdb(0xa0)
    0xbe0: vbe0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbdf(0x10000000000000000000000000000000000000000), vbd9(0x1)
    0xbe1: vbe1 = AND vbe0(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0xbe2: vbe2(0x2ade6c36) = CONST 
    0xbe8: vbe8(0x40) = CONST 
    0xbea: vbea = MLOAD vbe8(0x40)
    0xbec: vbec(0xe0) = CONST 
    0xbee: vbee(0x2) = CONST 
    0xbf0: vbf0(0x100000000000000000000000000000000000000000000000000000000) = EXP vbee(0x2), vbec(0xe0)
    0xbf1: vbf1(0x2ade6c3600000000000000000000000000000000000000000000000000000000) = MUL vbf0(0x100000000000000000000000000000000000000000000000000000000), vbe2(0x2ade6c36)
    0xbf3: MSTORE vbea, vbf1(0x2ade6c3600000000000000000000000000000000000000000000000000000000)
    0xbf4: vbf4(0x4) = CONST 
    0xbf6: vbf6 = ADD vbf4(0x4), vbea
    0xbfa: MSTORE vbf6, v600
    0xbfb: vbfb(0x20) = CONST 
    0xbfd: vbfd = ADD vbfb(0x20), vbf6
    0xc01: vc01(0x20) = CONST 
    0xc03: vc03(0x40) = CONST 
    0xc05: vc05 = MLOAD vc03(0x40)
    0xc08: vc08 = SUB vbfd, vc05
    0xc0a: vc0a(0x0) = CONST 
    0xc0d: vc0d(0x61da) = CONST 
    0xc10: vc10 = GAS 
    0xc11: vc11 = SUB vc10, vc0d(0x61da)
    0xc12: vc12 = CALL vc11, vbe1, vc0a(0x0), vc05, vc08, vc05, vc01(0x20)
    0xc13: vc13 = ISZERO vc12
    0xc14: vc14(0x2) = CONST 
    0x193794: v193794 = ISZERO vc13
    0x1937b4: v1937b4(0x193834) = CONST 
    0x1937d4: JUMPI v1937b4(0x193834), v193794

    Begin block 0x193834
    prev=[0xbca], succ=[0xc30, 0x53e7a]
    =================================
    0xc1a: vc1a(0x40) = CONST 
    0xc1c: vc1c = MLOAD vc1a(0x40)
    0xc1d: vc1d = MLOAD vc1c
    0xc1e: vc1e(0x1) = CONST 
    0xc20: vc20(0xa0) = CONST 
    0xc22: vc22(0x2) = CONST 
    0xc24: vc24(0x10000000000000000000000000000000000000000) = EXP vc22(0x2), vc20(0xa0)
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc24(0x10000000000000000000000000000000000000000), vc1e(0x1)
    0xc26: vc26 = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vc1d
    0xc29: vc29 = EQ vbd7, vc26
    0xc2c: vc2c(0x53e7a) = CONST 
    0xc2f: JUMPI vc2c(0x53e7a), vc29

    Begin block 0xc30
    prev=[0x193834], succ=[0x1941f4, 0x194234]
    =================================
    0xc31: vc31(0x1) = CONST 
    0xc33: vc33(0xa0) = CONST 
    0xc35: vc35(0x2) = CONST 
    0xc37: vc37(0x10000000000000000000000000000000000000000) = EXP vc35(0x2), vc33(0xa0)
    0xc38: vc38(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc37(0x10000000000000000000000000000000000000000), vc31(0x1)
    0xc39: vc39 = AND vc38(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0xc3a: vc3a(0x76849376) = CONST 
    0xc40: vc40 = ADDRESS 
    0xc41: vc41(0x40) = CONST 
    0xc43: vc43 = MLOAD vc41(0x40)
    0xc45: vc45(0xe0) = CONST 
    0xc47: vc47(0x2) = CONST 
    0xc49: vc49(0x100000000000000000000000000000000000000000000000000000000) = EXP vc47(0x2), vc45(0xe0)
    0xc4a: vc4a(0x7684937600000000000000000000000000000000000000000000000000000000) = MUL vc49(0x100000000000000000000000000000000000000000000000000000000), vc3a(0x76849376)
    0xc4c: MSTORE vc43, vc4a(0x7684937600000000000000000000000000000000000000000000000000000000)
    0xc4d: vc4d(0x4) = CONST 
    0xc4f: vc4f = ADD vc4d(0x4), vc43
    0xc53: MSTORE vc4f, v600
    0xc54: vc54(0x20) = CONST 
    0xc56: vc56 = ADD vc54(0x20), vc4f
    0xc58: vc58(0x1) = CONST 
    0xc5a: vc5a(0xa0) = CONST 
    0xc5c: vc5c(0x2) = CONST 
    0xc5e: vc5e(0x10000000000000000000000000000000000000000) = EXP vc5c(0x2), vc5a(0xa0)
    0xc5f: vc5f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5e(0x10000000000000000000000000000000000000000), vc58(0x1)
    0xc60: vc60 = AND vc5f(0xffffffffffffffffffffffffffffffffffffffff), vc40
    0xc62: MSTORE vc56, vc60
    0xc63: vc63(0x20) = CONST 
    0xc65: vc65 = ADD vc63(0x20), vc56
    0xc6a: vc6a(0x20) = CONST 
    0xc6c: vc6c(0x40) = CONST 
    0xc6e: vc6e = MLOAD vc6c(0x40)
    0xc71: vc71 = SUB vc65, vc6e
    0xc73: vc73(0x0) = CONST 
    0xc76: vc76(0x61da) = CONST 
    0xc79: vc79 = GAS 
    0xc7a: vc7a = SUB vc79, vc76(0x61da)
    0xc7b: vc7b = CALL vc7a, vc39, vc73(0x0), vc6e, vc71, vc6e, vc6a(0x20)
    0xc7c: vc7c = ISZERO vc7b
    0xc7d: vc7d(0x2) = CONST 
    0x194194: v194194 = ISZERO vc7c
    0x1941b4: v1941b4(0x194234) = CONST 
    0x1941d4: JUMPI v1941b4(0x194234), v194194

    Begin block 0x1941f4
    prev=[0xc30], succ=[]
    =================================
    0x194214: THROW 

    Begin block 0x194234
    prev=[0xc30], succ=[0xc91, 0x64be5]
    =================================
    0xc83: vc83(0x40) = CONST 
    0xc85: vc85 = MLOAD vc83(0x40)
    0xc86: vc86 = MLOAD vc85
    0xc8b: vc8b = ISZERO vc86
    0xc8c: vc8c = ISZERO vc8b
    0xc8d: vc8d(0x64be5) = CONST 
    0xc90: JUMPI vc8d(0x64be5), vc8c

    Begin block 0xc91
    prev=[0x194234], succ=[0x75950]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc95: vc95(0x75950) = CONST 
    0xc98: JUMP vc95(0x75950)

    Begin block 0x75950
    prev=[0xc91], succ=[0x3b6fe]
    =================================
    0x75957: JUMP v5f8(0x3b6fe)

    Begin block 0x64be5
    prev=[0x194234], succ=[0xb650b]
    =================================
    0x64be6: v64be6(0x1) = CONST 
    0x64bea: SSTORE v64be6(0x1), v600
    0x64beb: v64beb(0x0) = CONST 
    0x64bee: v64bee = SLOAD v64beb(0x0)
    0x64bef: v64bef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64c04: v64c04(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v64bef(0xffffffffffffffffffffffffffffffffffffffff)
    0x64c05: v64c05 = AND v64c04(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v64bee
    0x64c07: v64c07 = OR v5fd, v64c05
    0x64c09: SSTORE v64beb(0x0), v64c07
    0x75910: v75910(0xb650b) = CONST 
    0x75930: JUMP v75910(0xb650b)

    Begin block 0xb650b
    prev=[0x64be5], succ=[0x3b6fe]
    =================================
    0xb6512: JUMP v5f8(0x3b6fe)

    Begin block 0x53e7a
    prev=[0x193834], succ=[0xb64c2]
    =================================
    0x53e7b: v53e7b(0x1) = CONST 
    0x53e7f: SSTORE v53e7b(0x1), v600
    0x53e80: v53e80(0x0) = CONST 
    0x53e83: v53e83 = SLOAD v53e80(0x0)
    0x53e84: v53e84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53e99: v53e99(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v53e84(0xffffffffffffffffffffffffffffffffffffffff)
    0x53e9a: v53e9a = AND v53e99(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v53e83
    0x53e9c: v53e9c = OR v5fd, v53e9a
    0x53e9e: SSTORE v53e80(0x0), v53e9c
    0x64ba5: v64ba5(0xb64c2) = CONST 
    0x64bc5: JUMP v64ba5(0xb64c2)

    Begin block 0xb64c2
    prev=[0x53e7a], succ=[0x3b6fe]
    =================================
    0xb64c9: JUMP v5f8(0x3b6fe)

    Begin block 0x1937f4
    prev=[0xbca], succ=[]
    =================================
    0x193814: THROW 

}

function setCycleLimit(uint256)() public {
    Begin block 0x61c
    prev=[], succ=[0x648, 0x6b0]
    =================================
    0x61d: v61d(0x3b756) = CONST 
    0x620: v620(0x4) = CONST 
    0x622: v622 = CALLDATALOAD v620(0x4)
    0x623: v623(0x0) = CONST 
    0x626: v626 = SLOAD v623(0x0)
    0x627: v627(0xd9) = CONST 
    0x629: v629(0x2) = CONST 
    0x62b: v62b(0x2000000000000000000000000000000000000000000000000000000) = EXP v629(0x2), v627(0xd9)
    0x62c: v62c(0x37bbb732b9) = CONST 
    0x632: v632(0x6f776e6572000000000000000000000000000000000000000000000000000000) = MUL v62c(0x37bbb732b9), v62b(0x2000000000000000000000000000000000000000000000000000000)
    0x634: v634(0x1) = CONST 
    0x636: v636(0xa0) = CONST 
    0x638: v638(0x2) = CONST 
    0x63a: v63a(0x10000000000000000000000000000000000000000) = EXP v638(0x2), v636(0xa0)
    0x63b: v63b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63a(0x10000000000000000000000000000000000000000), v634(0x1)
    0x63f: v63f = AND v63b(0xffffffffffffffffffffffffffffffffffffffff), v626
    0x640: v640 = EQ v63f, v623(0x0)
    0x642: v642 = ISZERO v640
    0x644: v644(0x6b0) = CONST 
    0x647: JUMPI v644(0x6b0), v640

    Begin block 0x648
    prev=[0x61c], succ=[0x18a234, 0x18a1f4]
    =================================
    0x649: v649(0x40) = CONST 
    0x64c: v64c = MLOAD v649(0x40)
    0x64d: v64d(0x0) = CONST 
    0x650: v650 = SLOAD v64d(0x0)
    0x651: v651(0x1) = CONST 
    0x653: v653 = SLOAD v651(0x1)
    0x654: v654(0xe4) = CONST 
    0x656: v656(0x2) = CONST 
    0x658: v658(0x1000000000000000000000000000000000000000000000000000000000) = EXP v656(0x2), v654(0xe4)
    0x659: v659(0xa1add51) = CONST 
    0x65e: v65e(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v659(0xa1add51), v658(0x1000000000000000000000000000000000000000000000000000000000)
    0x660: MSTORE v64c, v65e(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x661: v661(0x4) = CONST 
    0x664: v664 = ADD v64c, v661(0x4)
    0x665: MSTORE v664, v653
    0x666: v666(0x24) = CONST 
    0x669: v669 = ADD v64c, v666(0x24)
    0x66c: MSTORE v669, v632(0x6f776e6572000000000000000000000000000000000000000000000000000000)
    0x66d: v66d = CALLER 
    0x66e: v66e(0x1) = CONST 
    0x670: v670(0xa0) = CONST 
    0x672: v672(0x2) = CONST 
    0x674: v674(0x10000000000000000000000000000000000000000) = EXP v672(0x2), v670(0xa0)
    0x675: v675(0xffffffffffffffffffffffffffffffffffffffff) = SUB v674(0x10000000000000000000000000000000000000000), v66e(0x1)
    0x678: v678 = AND v675(0xffffffffffffffffffffffffffffffffffffffff), v66d
    0x679: v679(0x44) = CONST 
    0x67c: v67c = ADD v64c, v679(0x44)
    0x67d: MSTORE v67c, v678
    0x67f: v67f = MLOAD v649(0x40)
    0x681: v681 = AND v675(0xffffffffffffffffffffffffffffffffffffffff), v650
    0x683: v683(0xa1add510) = CONST 
    0x689: v689(0x64) = CONST 
    0x68d: v68d = ADD v689(0x64), v64c
    0x68f: v68f(0x20) = CONST 
    0x695: v695 = SUB v64c, v67f
    0x698: v698 = ADD v689(0x64), v695
    0x69d: v69d(0x61da) = CONST 
    0x6a0: v6a0 = GAS 
    0x6a1: v6a1 = SUB v6a0, v69d(0x61da)
    0x6a2: v6a2 = CALL v6a1, v681, v64d(0x0), v67f, v698, v67f, v68f(0x20)
    0x6a3: v6a3 = ISZERO v6a2
    0x6a4: v6a4(0x2) = CONST 
    0x18a194: v18a194 = ISZERO v6a3
    0x18a1b4: v18a1b4(0x18a234) = CONST 
    0x18a1d4: JUMPI v18a1b4(0x18a234), v18a194

    Begin block 0x18a234
    prev=[0x648], succ=[0x6b0]
    =================================
    0x6aa: v6aa(0x40) = CONST 
    0x6ac: v6ac = MLOAD v6aa(0x40)
    0x6ad: v6ad = MLOAD v6ac
    0xaac6: vaac6(0x6b0) = CONST 
    0xaae6: JUMP vaac6(0x6b0)

    Begin block 0x6b0
    prev=[0x61c, 0x18a234], succ=[0x6b6, 0x3b777]
    =================================
    0x6b0_0x0: v6b0_0 = PHI v642, v6ad
    0x6b1: v6b1 = ISZERO v6b0_0
    0x6b2: v6b2(0x3b777) = CONST 
    0x6b5: JUMPI v6b2(0x3b777), v6b1

    Begin block 0x6b6
    prev=[0x6b0], succ=[0x3b756]
    =================================
    0x6b7: v6b7(0x4) = CONST 
    0x6b9: SSTORE v6b7(0x4), v622
    0x6ba: JUMP v61d(0x3b756)

    Begin block 0x3b756
    prev=[0x6b6, 0xb64e9], succ=[]
    =================================
    0x3b757: STOP 

    Begin block 0x3b777
    prev=[0x6b0], succ=[0xb64e9]
    =================================
    0x3fbfe: v3fbfe(0xb64e9) = CONST 
    0x3fc1e: JUMP v3fbfe(0xb64e9)

    Begin block 0xb64e9
    prev=[0x3b777], succ=[0x3b756]
    =================================
    0xb64eb: JUMP v61d(0x3b756)

    Begin block 0x18a1f4
    prev=[0x648], succ=[]
    =================================
    0x18a214: THROW 

}

function remove()() public {
    Begin block 0x6bb
    prev=[], succ=[0x6d7, 0x927]
    =================================
    0x6bc: v6bc(0x3fc3e) = CONST 
    0x6bf: v6bf(0x0) = CONST 
    0x6c1: v6c1 = SLOAD v6bf(0x0)
    0x6c2: v6c2(0x1) = CONST 
    0x6c4: v6c4(0xa0) = CONST 
    0x6c6: v6c6(0x2) = CONST 
    0x6c8: v6c8(0x10000000000000000000000000000000000000000) = EXP v6c6(0x2), v6c4(0xa0)
    0x6c9: v6c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c8(0x10000000000000000000000000000000000000000), v6c2(0x1)
    0x6cc: v6cc = AND v6c9(0xffffffffffffffffffffffffffffffffffffffff), v6c1
    0x6cd: v6cd = CALLER 
    0x6d0: v6d0 = AND v6c9(0xffffffffffffffffffffffffffffffffffffffff), v6cd
    0x6d1: v6d1 = EQ v6d0, v6cc
    0x6d2: v6d2 = ISZERO v6d1
    0x6d3: v6d3(0x927) = CONST 
    0x6d6: JUMPI v6d3(0x927), v6d2

    Begin block 0x6d7
    prev=[0x6bb], succ=[]
    =================================
    0x6d7: v6d7 = CALLER 
    0x6d8: v6d8(0x1) = CONST 
    0x6da: v6da(0xa0) = CONST 
    0x6dc: v6dc(0x2) = CONST 
    0x6de: v6de(0x10000000000000000000000000000000000000000) = EXP v6dc(0x2), v6da(0xa0)
    0x6df: v6df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6de(0x10000000000000000000000000000000000000000), v6d8(0x1)
    0x6e0: v6e0 = AND v6df(0xffffffffffffffffffffffffffffffffffffffff), v6d7
    0x6e1: SELFDESTRUCT v6e0

    Begin block 0x927
    prev=[0x6bb], succ=[0x3fc3e]
    =================================
    0x928: JUMP v6bc(0x3fc3e)

    Begin block 0x3fc3e
    prev=[0x927], succ=[]
    =================================
    0x3fc3f: STOP 

}

function minimalRewardedBalance()() public {
    Begin block 0x6e2
    prev=[], succ=[0xa693d]
    =================================
    0x6e3: v6e3(0x3fc5f) = CONST 
    0x6e6: v6e6(0x5) = CONST 
    0x6e8: v6e8 = SLOAD v6e6(0x5)
    0x6ea: JUMP vb4c6(0xa693d)
    0xb4c6: vb4c6(0xa693d) = CONST 

    Begin block 0xa693d
    prev=[0x6e2], succ=[]
    =================================
    0xa693e: va693e(0x40) = CONST 
    0xa6941: va6941 = MLOAD va693e(0x40)
    0xa6944: MSTORE va6941, v6e8
    0xa6945: va6945 = MLOAD va693e(0x40)
    0xa6949: va6949 = SUB va6941, va6945
    0xa694a: va694a(0x20) = CONST 
    0xa694c: va694c = ADD va694a(0x20), va6949
    0xa694e: RETURN va6945, va694c

}

function transfer(address,address)() public {
    Begin block 0x6eb
    prev=[], succ=[0x71b, 0x786]
    =================================
    0x6ec: v6ec(0x3fc90) = CONST 
    0x6ef: v6ef(0x4) = CONST 
    0x6f1: v6f1 = CALLDATALOAD v6ef(0x4)
    0x6f2: v6f2(0x24) = CONST 
    0x6f4: v6f4 = CALLDATALOAD v6f2(0x24)
    0x6f5: v6f5(0x0) = CONST 
    0x6f8: v6f8 = SLOAD v6f5(0x0)
    0x6f9: v6f9(0xd1) = CONST 
    0x6fb: v6fb(0x2) = CONST 
    0x6fd: v6fd(0x20000000000000000000000000000000000000000000000000000) = EXP v6fb(0x2), v6f9(0xd1)
    0x6fe: v6fe(0x32b631b7b4b7) = CONST 
    0x705: v705(0x656c636f696e0000000000000000000000000000000000000000000000000000) = MUL v6fe(0x32b631b7b4b7), v6fd(0x20000000000000000000000000000000000000000000000000000)
    0x707: v707(0x1) = CONST 
    0x709: v709(0xa0) = CONST 
    0x70b: v70b(0x2) = CONST 
    0x70d: v70d(0x10000000000000000000000000000000000000000) = EXP v70b(0x2), v709(0xa0)
    0x70e: v70e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70d(0x10000000000000000000000000000000000000000), v707(0x1)
    0x712: v712 = AND v70e(0xffffffffffffffffffffffffffffffffffffffff), v6f8
    0x713: v713 = EQ v712, v6f5(0x0)
    0x715: v715 = ISZERO v713
    0x717: v717(0x786) = CONST 
    0x71a: JUMPI v717(0x786), v713

    Begin block 0x71b
    prev=[0x6eb], succ=[0x18c9f4, 0x18ca34]
    =================================
    0x71c: v71c(0x0) = CONST 
    0x71f: v71f = SLOAD v71c(0x0)
    0x720: v720(0x1) = CONST 
    0x722: v722 = SLOAD v720(0x1)
    0x723: v723(0x40) = CONST 
    0x726: v726 = MLOAD v723(0x40)
    0x727: v727(0xe4) = CONST 
    0x729: v729(0x2) = CONST 
    0x72b: v72b(0x1000000000000000000000000000000000000000000000000000000000) = EXP v729(0x2), v727(0xe4)
    0x72c: v72c(0xa1add51) = CONST 
    0x731: v731(0xa1add51000000000000000000000000000000000000000000000000000000000) = MUL v72c(0xa1add51), v72b(0x1000000000000000000000000000000000000000000000000000000000)
    0x733: MSTORE v726, v731(0xa1add51000000000000000000000000000000000000000000000000000000000)
    0x734: v734(0x4) = CONST 
    0x737: v737 = ADD v726, v734(0x4)
    0x73b: MSTORE v737, v722
    0x73c: v73c(0x24) = CONST 
    0x73f: v73f = ADD v726, v73c(0x24)
    0x742: MSTORE v73f, v705(0x656c636f696e0000000000000000000000000000000000000000000000000000)
    0x743: v743 = CALLER 
    0x744: v744(0x1) = CONST 
    0x746: v746(0xa0) = CONST 
    0x748: v748(0x2) = CONST 
    0x74a: v74a(0x10000000000000000000000000000000000000000) = EXP v748(0x2), v746(0xa0)
    0x74b: v74b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74a(0x10000000000000000000000000000000000000000), v744(0x1)
    0x74e: v74e = AND v74b(0xffffffffffffffffffffffffffffffffffffffff), v743
    0x74f: v74f(0x44) = CONST 
    0x752: v752 = ADD v726, v74f(0x44)
    0x753: MSTORE v752, v74e
    0x755: v755 = MLOAD v723(0x40)
    0x757: v757 = AND v71f, v74b(0xffffffffffffffffffffffffffffffffffffffff)
    0x759: v759(0xa1add510) = CONST 
    0x75f: v75f(0x64) = CONST 
    0x763: v763 = ADD v75f(0x64), v726
    0x765: v765(0x20) = CONST 
    0x76b: v76b = SUB v726, v755
    0x76e: v76e = ADD v75f(0x64), v76b
    0x773: v773(0x61da) = CONST 
    0x776: v776 = GAS 
    0x777: v777 = SUB v776, v773(0x61da)
    0x778: v778 = CALL v777, v757, v71c(0x0), v755, v76e, v755, v765(0x20)
    0x779: v779 = ISZERO v778
    0x77a: v77a(0x2) = CONST 
    0x18c994: v18c994 = ISZERO v779
    0x18c9b4: v18c9b4(0x18ca34) = CONST 
    0x18c9d4: JUMPI v18c9b4(0x18ca34), v18c994

    Begin block 0x18c9f4
    prev=[0x71b], succ=[]
    =================================
    0x18ca14: THROW 

    Begin block 0x18ca34
    prev=[0x71b], succ=[0x786]
    =================================
    0x780: v780(0x40) = CONST 
    0x782: v782 = MLOAD v780(0x40)
    0x783: v783 = MLOAD v782
    0xbec6: vbec6(0x786) = CONST 
    0xbee6: JUMP vbec6(0x786)

    Begin block 0x786
    prev=[0x6eb, 0x18ca34], succ=[0x78c, 0x3fcb1]
    =================================
    0x786_0x0: v786_0 = PHI v715, v783
    0x787: v787 = ISZERO v786_0
    0x788: v788(0x3fcb1) = CONST 
    0x78b: JUMPI v788(0x3fcb1), v787

    Begin block 0x78c
    prev=[0x786], succ=[0x797, 0xc99]
    =================================
    0x78c: v78c(0x3) = CONST 
    0x78e: v78e = SLOAD v78c(0x3)
    0x78f: v78f(0x0) = CONST 
    0x791: v791 = EQ v78f(0x0), v78e
    0x792: v792 = ISZERO v791
    0x793: v793(0xc99) = CONST 
    0x796: JUMPI v793(0xc99), v792

    Begin block 0x797
    prev=[0x78c], succ=[0x3fcd5]
    =================================
    0x798: v798(0x3fcd5) = CONST 
    0x79b: JUMP v798(0x3fcd5)

    Begin block 0x3fcd5
    prev=[0x797], succ=[0xb6454]
    =================================
    0x4415c: v4415c(0xb6454) = CONST 
    0x4417c: JUMP v4415c(0xb6454)

    Begin block 0xb6454
    prev=[0x3fcd5], succ=[0x3fc90]
    =================================
    0xb6456: JUMP v6ec(0x3fc90)

    Begin block 0x3fc90
    prev=[0x3fcb1, 0x75977, 0xb6454], succ=[]
    =================================
    0x3fc91: STOP 

    Begin block 0xc99
    prev=[0x78c], succ=[0xccf]
    =================================
    0xc9a: vc9a(0xccf) = CONST 
    0x122c6: v122c6(0xc9e) = CONST 
    0x122e6: CALLPRIVATE v122c6(0xc9e), v6f1, vc9a(0xccf)

    Begin block 0xccf
    prev=[0xc99], succ=[0x75977]
    =================================
    0xcd0: vcd0(0x75977) = CONST 
    0xcd4: vcd4(0xc9e) = CONST 
    0xcd7: CALLPRIVATE vcd4(0xc9e), v6f4, vcd0(0x75977)

    Begin block 0x75977
    prev=[0xccf], succ=[0x3fc90]
    =================================
    0x7597b: JUMP v6ec(0x3fc90)

    Begin block 0x3fcb1
    prev=[0x786], succ=[0x3fc90]
    =================================
    0x3fcb5: JUMP v6ec(0x3fc90)

}

function currentCycle()() public {
    Begin block 0x79c
    prev=[], succ=[0x4419c]
    =================================
    0x79d: v79d(0x4419c) = CONST 
    0xc8c6: vc8c6(0x7a0) = CONST 
    0xc8e6: vc8e6_0 = CALLPRIVATE vc8c6(0x7a0), v79d(0x4419c)

    Begin block 0x4419c
    prev=[0x79c], succ=[]
    =================================
    0x4419d: v4419d(0x40) = CONST 
    0x441a0: v441a0 = MLOAD v4419d(0x40)
    0x441a3: MSTORE v441a0, vc8e6_0
    0x441a4: v441a4 = MLOAD v4419d(0x40)
    0x441a8: v441a8 = SUB v441a0, v441a4
    0x441a9: v441a9(0x20) = CONST 
    0x441ab: v441ab = ADD v441a9(0x20), v441a8
    0x441ad: RETURN v441a4, v441ab

}

function 0x7a0(v7a0arg0) private {
    Begin block 0x7a0
    prev=[], succ=[0x7b0, 0xcdd]
    =================================
    0x7a1: v7a1(0x0) = CONST 
    0x7a3: v7a3 = TIMESTAMP 
    0x7a4: v7a4(0x3) = CONST 
    0x7a6: v7a6(0x0) = CONST 
    0x7a9: v7a9 = SLOAD v7a4(0x3)
    0x7aa: v7aa = GT v7a9, v7a3
    0x7ab: v7ab = ISZERO v7aa
    0x7ac: v7ac(0xcdd) = CONST 
    0x7af: JUMPI v7ac(0xcdd), v7ab

    Begin block 0x7b0
    prev=[0x7a0], succ=[0x441cd]
    =================================
    0x7b0: v7b0(0x441cd) = CONST 
    0x7b3: JUMP v7b0(0x441cd)

    Begin block 0x441cd
    prev=[0x7b0], succ=[]
    =================================
    0x441cf: RETURNPRIVATE v7a0arg0, v7a1(0x0)

    Begin block 0xcdd
    prev=[0x7a0], succ=[0xb63c9]
    =================================
    0xcdf: vcdf(0x3) = CONST 
    0xce1: vce1 = SLOAD vcdf(0x3)
    0xce2: vce2(0x2) = CONST 
    0xce4: vce4 = SLOAD vce2(0x2)
    0xce5: vce5 = TIMESTAMP 
    0xce9: vce9 = SUB vce5, vce1
    0xcea: vcea = DIV vce9, vce4
    0xceb: vceb(0x1) = CONST 
    0xced: vced = ADD vceb(0x1), vcea
    0x12cc6: v12cc6(0xb63c9) = CONST 
    0x12ce6: JUMP v12cc6(0xb63c9)

    Begin block 0xb63c9
    prev=[0xcdd], succ=[]
    =================================
    0xb63cb: RETURNPRIVATE v7a0arg0, vced

}

function accountsBalances(uint256,address)() public {
    Begin block 0x7b4
    prev=[], succ=[0xa68e5]
    =================================
    0x7b5: v7b5(0x7) = CONST 
    0x7b7: v7b7(0x20) = CONST 
    0x7bb: MSTORE v7b7(0x20), v7b5(0x7)
    0x7bc: v7bc(0x4) = CONST 
    0x7be: v7be = CALLDATALOAD v7bc(0x4)
    0x7bf: v7bf(0x0) = CONST 
    0x7c3: MSTORE v7bf(0x0), v7be
    0x7c4: v7c4(0x40) = CONST 
    0x7c8: v7c8 = SHA3 v7bf(0x0), v7c4(0x40)
    0x7cb: MSTORE v7b7(0x20), v7c8
    0x7cc: v7cc(0x24) = CONST 
    0x7ce: v7ce = CALLDATALOAD v7cc(0x24)
    0x7d0: MSTORE v7bf(0x0), v7ce
    0x7d1: v7d1 = SHA3 v7bf(0x0), v7c4(0x40)
    0x7d2: v7d2 = SLOAD v7d1
    0x7d3: v7d3(0x441ef) = CONST 
    0x7d8: JUMP vd2c6(0xa68e5)
    0xd2c6: vd2c6(0xa68e5) = CONST 

    Begin block 0xa68e5
    prev=[0x7b4], succ=[]
    =================================
    0xa68e6: va68e6(0x40) = CONST 
    0xa68e9: va68e9 = MLOAD va68e6(0x40)
    0xa68ec: MSTORE va68e9, v7d2
    0xa68ed: va68ed = MLOAD va68e6(0x40)
    0xa68f1: va68f1 = SUB va68e9, va68ed
    0xa68f2: va68f2(0x20) = CONST 
    0xa68f4: va68f4 = ADD va68f2(0x20), va68f1
    0xa68f6: RETURN va68ed, va68f4

}

function cycleLength()() public {
    Begin block 0x7d9
    prev=[], succ=[0xa6835]
    =================================
    0x7da: v7da(0x44220) = CONST 
    0x7dd: v7dd(0x2) = CONST 
    0x7df: v7df = SLOAD v7dd(0x2)
    0x7e1: JUMP vdcc6(0xa6835)
    0xdcc6: vdcc6(0xa6835) = CONST 

    Begin block 0xa6835
    prev=[0x7d9], succ=[]
    =================================
    0xa6836: va6836(0x40) = CONST 
    0xa6839: va6839 = MLOAD va6836(0x40)
    0xa683c: MSTORE va6839, v7df
    0xa683d: va683d = MLOAD va6836(0x40)
    0xa6841: va6841 = SUB va6839, va683d
    0xa6842: va6842(0x20) = CONST 
    0xa6844: va6844 = ADD va6842(0x20), va6841
    0xa6846: RETURN va683d, va6844

}

function cycleLimit()() public {
    Begin block 0x7e2
    prev=[], succ=[0xa22cf]
    =================================
    0x7e3: v7e3(0x44251) = CONST 
    0x7e6: v7e6(0x4) = CONST 
    0x7e8: v7e8 = SLOAD v7e6(0x4)
    0x7ea: JUMP ve6c6(0xa22cf)
    0xe6c6: ve6c6(0xa22cf) = CONST 

    Begin block 0xa22cf
    prev=[0x7e2], succ=[]
    =================================
    0xa22d0: va22d0(0x40) = CONST 
    0xa22d3: va22d3 = MLOAD va22d0(0x40)
    0xa22d6: MSTORE va22d3, v7e8
    0xa22d7: va22d7 = MLOAD va22d0(0x40)
    0xa22db: va22db = SUB va22d3, va22d7
    0xa22dc: va22dc(0x20) = CONST 
    0xa22de: va22de = ADD va22dc(0x20), va22db
    0xa22e0: RETURN va22d7, va22de

}

function getAccountInfo(uint256,uint256)() public {
    Begin block 0x7eb
    prev=[], succ=[0x1905f4, 0x190634]
    =================================
    0x7ec: v7ec(0x8fe) = CONST 
    0x7ef: v7ef(0x4) = CONST 
    0x7f1: v7f1 = CALLDATALOAD v7ef(0x4)
    0x7f2: v7f2(0x24) = CONST 
    0x7f4: v7f4 = CALLDATALOAD v7f2(0x24)
    0x7f5: v7f5(0x0) = CONST 
    0x7f9: MSTORE v7f5(0x0), v7f1
    0x7fa: v7fa(0x8) = CONST 
    0x7fc: v7fc(0x20) = CONST 
    0x7fe: MSTORE v7fc(0x20), v7fa(0x8)
    0x7ff: v7ff(0x40) = CONST 
    0x802: v802 = SHA3 v7f5(0x0), v7ff(0x40)
    0x804: v804 = SLOAD v802
    0x80c: v80c = LT v7f4, v804
    0x80d: v80d = ISZERO v80c
    0x80e: v80e(0x2) = CONST 
    0x190594: v190594 = ISZERO v80d
    0x1905b4: v1905b4(0x190634) = CONST 
    0x1905d4: JUMPI v1905b4(0x190634), v190594

    Begin block 0x1905f4
    prev=[0x7eb], succ=[]
    =================================
    0x190614: THROW 

    Begin block 0x190634
    prev=[0x7eb], succ=[0x191034, 0x190ff4]
    =================================
    0x814: v814 = SLOAD v802
    0x817: MSTORE v7f5(0x0), v802
    0x818: v818(0x20) = CONST 
    0x81b: v81b = SHA3 v7f5(0x0), v818(0x20)
    0x81d: v81d = ADD v7f4, v81b
    0x81e: v81e = SLOAD v81d
    0x821: MSTORE v7f5(0x0), v7f1
    0x822: v822(0x1) = CONST 
    0x824: v824(0xa0) = CONST 
    0x826: v826(0x2) = CONST 
    0x828: v828(0x10000000000000000000000000000000000000000) = EXP v826(0x2), v824(0xa0)
    0x829: v829(0xffffffffffffffffffffffffffffffffffffffff) = SUB v828(0x10000000000000000000000000000000000000000), v822(0x1)
    0x82a: v82a = AND v829(0xffffffffffffffffffffffffffffffffffffffff), v81e
    0x830: v830 = LT v7f4, v814
    0x831: v831 = ISZERO v830
    0x832: v832(0x2) = CONST 
    0x190f94: v190f94 = ISZERO v831
    0x190fb4: v190fb4(0x191034) = CONST 
    0x190fd4: JUMPI v190fb4(0x191034), v190f94

    Begin block 0x191034
    prev=[0x190634], succ=[0x191a34, 0x1919f4]
    =================================
    0x837: v837(0x0) = CONST 
    0x839: MSTORE v837(0x0), v802
    0x83a: v83a(0x20) = CONST 
    0x83c: v83c(0x0) = CONST 
    0x83e: v83e = SHA3 v83c(0x0), v83a(0x20)
    0x840: v840 = ADD v7f4, v83e
    0x841: v841(0x0) = CONST 
    0x844: v844 = SLOAD v840
    0x845: v845(0x0) = CONST 
    0x849: MSTORE v845(0x0), v7f1
    0x84a: v84a(0x7) = CONST 
    0x84c: v84c(0x20) = CONST 
    0x850: MSTORE v84c(0x20), v84a(0x7)
    0x851: v851(0x40) = CONST 
    0x855: v855 = SHA3 v845(0x0), v851(0x40)
    0x856: v856(0x8) = CONST 
    0x85a: MSTORE v84c(0x20), v856(0x8)
    0x85c: v85c = SHA3 v845(0x0), v851(0x40)
    0x85e: v85e = SLOAD v85c
    0x85f: v85f(0xa0) = CONST 
    0x861: v861(0x2) = CONST 
    0x863: v863(0x10000000000000000000000000000000000000000) = EXP v861(0x2), v85f(0xa0)
    0x866: v866 = DIV v844, v863(0x10000000000000000000000000000000000000000)
    0x867: v867(0xff) = CONST 
    0x869: v869 = AND v867(0xff), v866
    0x871: v871 = LT v7f4, v85e
    0x872: v872 = ISZERO v871
    0x873: v873(0x2) = CONST 
    0x191994: v191994 = ISZERO v872
    0x1919b4: v1919b4(0x191a34) = CONST 
    0x1919d4: JUMPI v1919b4(0x191a34), v191994

    Begin block 0x191a34
    prev=[0x191034], succ=[0x8fe]
    =================================
    0x879: MSTORE v845(0x0), v85c
    0x87a: v87a(0x20) = CONST 
    0x87d: v87d = SHA3 v845(0x0), v87a(0x20)
    0x87e: v87e = ADD v87d, v7f4
    0x881: v881 = SLOAD v87e
    0x882: v882(0x1) = CONST 
    0x884: v884(0xa0) = CONST 
    0x886: v886(0x2) = CONST 
    0x888: v888(0x10000000000000000000000000000000000000000) = EXP v886(0x2), v884(0xa0)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = SUB v888(0x10000000000000000000000000000000000000000), v882(0x1)
    0x88a: v88a = AND v889(0xffffffffffffffffffffffffffffffffffffffff), v881
    0x88c: MSTORE v845(0x0), v88a
    0x88d: v88d(0x20) = CONST 
    0x890: v890 = ADD v845(0x0), v88d(0x20)
    0x894: MSTORE v890, v855
    0x895: v895(0x40) = CONST 
    0x897: v897 = ADD v895(0x40), v845(0x0)
    0x898: v898(0x0) = CONST 
    0x89a: v89a = SHA3 v898(0x0), v897
    0x89b: v89b = SLOAD v89a
    0x8a8: JUMP v7ec(0x8fe)

    Begin block 0x8fe
    prev=[0x191a34], succ=[]
    =================================
    0x8ff: v8ff(0x40) = CONST 
    0x902: v902 = MLOAD v8ff(0x40)
    0x903: v903(0x1) = CONST 
    0x905: v905(0xa0) = CONST 
    0x907: v907(0x2) = CONST 
    0x909: v909(0x10000000000000000000000000000000000000000) = EXP v907(0x2), v905(0xa0)
    0x90a: v90a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v909(0x10000000000000000000000000000000000000000), v903(0x1)
    0x90e: v90e = AND v90a(0xffffffffffffffffffffffffffffffffffffffff), v82a
    0x910: MSTORE v902, v90e
    0x911: v911(0x20) = CONST 
    0x914: v914 = ADD v902, v911(0x20)
    0x918: MSTORE v914, v869
    0x91b: v91b = ADD v8ff(0x40), v902
    0x91c: MSTORE v91b, v89b
    0x91d: v91d = MLOAD v8ff(0x40)
    0x921: v921 = SUB v902, v91d
    0x922: v922(0x60) = CONST 
    0x924: v924 = ADD v922(0x60), v921
    0x926: RETURN v91d, v924

    Begin block 0x1919f4
    prev=[0x191034], succ=[]
    =================================
    0x191a14: THROW 

    Begin block 0x190ff4
    prev=[0x190634], succ=[]
    =================================
    0x191014: THROW 

}

function 0x99f(v99farg0, v99farg1, v99farg2) private {
    Begin block 0x99f
    prev=[0x9a8], succ=[0x9a8, 0x4437e]
    =================================
    0x99f_0x0: v99f_0 = PHI v9ae, v99farg0
    0x9a2: v9a2 = GT v99farg1, v99f_0
    0x9a3: v9a3 = ISZERO v9a2
    0x9a4: v9a4(0x4437e) = CONST 
    0x9a7: JUMPI v9a4(0x4437e), v9a3

    Begin block 0x9a8
    prev=[0x99f], succ=[0x99f]
    =================================
    0x9a8: v9a8(0x0) = CONST 
    0x9a8_0x0: v9a8_0 = PHI v9ae, v99farg0
    0x9ab: SSTORE v9a8_0, v9a8(0x0)
    0x9ac: v9ac(0x1) = CONST 
    0x9ae: v9ae = ADD v9ac(0x1), v9a8_0
    0x9af: v9af(0x99f) = CONST 
    0x9b2: JUMP v9af(0x99f)

    Begin block 0x99f
    prev=[0x9a8], succ=[0x9a8, 0x4437e]
    =================================
    0x99f_0x0: v99f_0 = PHI v9ae, v99farg0
    0x9a2: v9a2 = GT v99farg1, v99f_0
    0x9a3: v9a3 = ISZERO v9a2
    0x9a4: v9a4(0x4437e) = CONST 
    0x9a7: JUMPI v9a4(0x4437e), v9a3

    Begin block 0x4437e
    prev=[0x99f], succ=[]
    =================================
    0x44381: RETURNPRIVATE v99farg2, v99farg1

}

function 0xa6890(va6890arg0, va6890arg1, va6890arg2) private {
    Begin block 0xa6890
    prev=[], succ=[]
    =================================
    0xa6894: RETURNPRIVATE va6890arg2, va6890arg0

}

function 0xc9e(vc9earg0, vc9earg1) private {
    Begin block 0xc9e
    prev=[], succ=[0xd6e]
    =================================
    0xc9f: vc9f(0x0) = CONST 
    0xca1: vca1(0x0) = CONST 
    0xca3: vca3(0x0) = CONST 
    0xca5: vca5(0x0) = CONST 
    0xca7: vca7(0xd6e) = CONST 
    0xcaa: vcaa(0x656c636f696e4462000000000000000000000000000000000000000000000000) = CONST 
    0xccb: vccb(0x12e) = CONST 
    0xcce: vcce_0 = CALLPRIVATE vccb(0x12e), vcaa(0x656c636f696e4462000000000000000000000000000000000000000000000000), vca7(0xd6e)

    Begin block 0xd6e
    prev=[0xc9e], succ=[0xd78]
    =================================
    0xd71: vd71(0xd78) = CONST 
    0xd74: vd74(0x7a0) = CONST 
    0xd77: vd77_0 = CALLPRIVATE vd74(0x7a0), vd71(0xd78)

    Begin block 0xd78
    prev=[0xd6e], succ=[0xd86, 0xd8a]
    =================================
    0xd79: vd79(0x4) = CONST 
    0xd7b: vd7b = SLOAD vd79(0x4)
    0xd80: vd80 = GT vd77_0, vd7b
    0xd81: vd81 = ISZERO vd80
    0xd82: vd82(0xd8a) = CONST 
    0xd85: JUMPI vd82(0xd8a), vd81

    Begin block 0xd86
    prev=[0xd78], succ=[0x759e5]
    =================================
    0xd86: vd86(0x759e5) = CONST 
    0xd89: JUMP vd86(0x759e5)

    Begin block 0x759e5
    prev=[0xd86], succ=[]
    =================================
    0x759eb: RETURNPRIVATE vc9earg1

    Begin block 0xd8a
    prev=[0xd78], succ=[0x195634, 0x1955f4]
    =================================
    0xd8c: vd8c(0x1) = CONST 
    0xd8e: vd8e(0xa0) = CONST 
    0xd90: vd90(0x2) = CONST 
    0xd92: vd92(0x10000000000000000000000000000000000000000) = EXP vd90(0x2), vd8e(0xa0)
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd92(0x10000000000000000000000000000000000000000), vd8c(0x1)
    0xd94: vd94 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vcce_0
    0xd95: vd95(0xf8b2cb4f) = CONST 
    0xd9b: vd9b(0x40) = CONST 
    0xd9d: vd9d = MLOAD vd9b(0x40)
    0xd9f: vd9f(0xe0) = CONST 
    0xda1: vda1(0x2) = CONST 
    0xda3: vda3(0x100000000000000000000000000000000000000000000000000000000) = EXP vda1(0x2), vd9f(0xe0)
    0xda4: vda4(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000) = MUL vda3(0x100000000000000000000000000000000000000000000000000000000), vd95(0xf8b2cb4f)
    0xda6: MSTORE vd9d, vda4(0xf8b2cb4f00000000000000000000000000000000000000000000000000000000)
    0xda7: vda7(0x4) = CONST 
    0xda9: vda9 = ADD vda7(0x4), vd9d
    0xdac: vdac(0x1) = CONST 
    0xdae: vdae(0xa0) = CONST 
    0xdb0: vdb0(0x2) = CONST 
    0xdb2: vdb2(0x10000000000000000000000000000000000000000) = EXP vdb0(0x2), vdae(0xa0)
    0xdb3: vdb3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb2(0x10000000000000000000000000000000000000000), vdac(0x1)
    0xdb4: vdb4 = AND vdb3(0xffffffffffffffffffffffffffffffffffffffff), vc9earg0
    0xdb6: MSTORE vda9, vdb4
    0xdb7: vdb7(0x20) = CONST 
    0xdb9: vdb9 = ADD vdb7(0x20), vda9
    0xdbd: vdbd(0x20) = CONST 
    0xdbf: vdbf(0x40) = CONST 
    0xdc1: vdc1 = MLOAD vdbf(0x40)
    0xdc4: vdc4 = SUB vdb9, vdc1
    0xdc6: vdc6(0x0) = CONST 
    0xdc9: vdc9(0x61da) = CONST 
    0xdcc: vdcc = GAS 
    0xdcd: vdcd = SUB vdcc, vdc9(0x61da)
    0xdce: vdce = CALL vdcd, vd94, vdc6(0x0), vdc1, vdc4, vdc1, vdbd(0x20)
    0xdcf: vdcf = ISZERO vdce
    0xdd0: vdd0(0x2) = CONST 
    0x195594: v195594 = ISZERO vdcf
    0x1955b4: v1955b4(0x195634) = CONST 
    0x1955d4: JUMPI v1955b4(0x195634), v195594

    Begin block 0x195634
    prev=[0xd8a], succ=[0xe10, 0xe51]
    =================================
    0xdd6: vdd6(0x40) = CONST 
    0xdd9: vdd9 = MLOAD vdd6(0x40)
    0xdda: vdda = MLOAD vdd9
    0xddb: vddb(0x0) = CONST 
    0xddf: MSTORE vddb(0x0), vd77_0
    0xde0: vde0(0x7) = CONST 
    0xde2: vde2(0x20) = CONST 
    0xde6: MSTORE vde2(0x20), vde0(0x7)
    0xde9: vde9 = SHA3 vddb(0x0), vdd6(0x40)
    0xdea: vdea(0x1) = CONST 
    0xdec: vdec(0xa0) = CONST 
    0xdee: vdee(0x2) = CONST 
    0xdf0: vdf0(0x10000000000000000000000000000000000000000) = EXP vdee(0x2), vdec(0xa0)
    0xdf1: vdf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf0(0x10000000000000000000000000000000000000000), vdea(0x1)
    0xdf3: vdf3 = AND vc9earg0, vdf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf5: MSTORE vddb(0x0), vdf3
    0xdf7: MSTORE vde2(0x20), vde9
    0xdfa: vdfa = SHA3 vddb(0x0), vdd6(0x40)
    0xdfb: vdfb = SLOAD vdfa
    0xe01: ve01 = EQ vdfb, vddb(0x0)
    0xe04: ve04(0x0) = CONST 
    0xe06: ve06(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve04(0x0)
    0xe07: ve07 = EQ ve06(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe09: ve09 = ISZERO ve07
    0xe0c: ve0c(0xe51) = CONST 
    0xe0f: JUMPI ve0c(0xe51), ve07

    Begin block 0xe10
    prev=[0x195634], succ=[0xe17, 0xe51]
    =================================
    0xe13: ve13(0xe51) = CONST 
    0xe16: JUMPI ve13(0xe51), ve01

    Begin block 0xe17
    prev=[0xe10], succ=[0xe51]
    =================================
    0xe19: ve19(0x7) = CONST 
    0xe1b: ve1b(0x0) = CONST 
    0xe1e: ve1e(0x0) = CONST 
    0xe22: MSTORE ve1e(0x0), vd77_0
    0xe23: ve23(0x20) = CONST 
    0xe25: ve25(0x20) = ADD ve23(0x20), ve1e(0x0)
    0xe28: MSTORE ve25(0x20), ve19(0x7)
    0xe29: ve29(0x20) = CONST 
    0xe2b: ve2b(0x40) = ADD ve29(0x20), ve25(0x20)
    0xe2c: ve2c(0x0) = CONST 
    0xe2e: ve2e = SHA3 ve2c(0x0), ve2b(0x40)
    0xe2f: ve2f(0x0) = CONST 
    0xe32: ve32(0x0) = CONST 
    0xe35: ve35(0x1) = CONST 
    0xe37: ve37(0xa0) = CONST 
    0xe39: ve39(0x2) = CONST 
    0xe3b: ve3b(0x10000000000000000000000000000000000000000) = EXP ve39(0x2), ve37(0xa0)
    0xe3c: ve3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve3b(0x10000000000000000000000000000000000000000), ve35(0x1)
    0xe3d: ve3d = AND ve3c(0xffffffffffffffffffffffffffffffffffffffff), vc9earg0
    0xe3f: MSTORE ve32(0x0), ve3d
    0xe40: ve40(0x20) = CONST 
    0xe42: ve42(0x20) = ADD ve40(0x20), ve32(0x0)
    0xe45: MSTORE ve42(0x20), ve2e
    0xe46: ve46(0x20) = CONST 
    0xe48: ve48(0x40) = ADD ve46(0x20), ve42(0x20)
    0xe49: ve49(0x0) = CONST 
    0xe4b: ve4b = SHA3 ve49(0x0), ve48(0x40)
    0xe4c: ve4c(0x0) = CONST 
    0xe4f: ve4f = SLOAD ve4b
    0xe50: ve50 = SGT ve4f, vdda
    0x154c6: v154c6(0xe51) = CONST 
    0x154e6: JUMP v154c6(0xe51)

    Begin block 0xe51
    prev=[0x195634, 0xe10, 0xe17], succ=[0xe57, 0x75a0b]
    =================================
    0xe51_0x0: ve51_0 = PHI ve01, ve09, ve50
    0xe52: ve52 = ISZERO ve51_0
    0xe53: ve53(0x75a0b) = CONST 
    0xe56: JUMPI ve53(0x75a0b), ve52

    Begin block 0xe57
    prev=[0xe51], succ=[0xe60, 0xe65]
    =================================
    0xe58: ve58(0x0) = CONST 
    0xe5a: ve5a = EQ ve58(0x0), vdda
    0xe5b: ve5b = ISZERO ve5a
    0xe5c: ve5c(0xe65) = CONST 
    0xe5f: JUMPI ve5c(0xe65), ve5b

    Begin block 0xe60
    prev=[0xe57], succ=[0xe65]
    =================================
    0xe60: ve60(0x0) = CONST 
    0xe62: ve62(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve60(0x0)
    0x15ec6: v15ec6(0xe65) = CONST 
    0x15ee6: JUMP v15ec6(0xe65)

    Begin block 0xe65
    prev=[0xe57, 0xe60], succ=[0xe91, 0x75a31]
    =================================
    0xe65_0x1: ve65_1 = PHI vdda, ve62(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xe66: ve66(0x0) = CONST 
    0xe6a: MSTORE ve66(0x0), vd77_0
    0xe6b: ve6b(0x7) = CONST 
    0xe6d: ve6d(0x20) = CONST 
    0xe71: MSTORE ve6d(0x20), ve6b(0x7)
    0xe72: ve72(0x40) = CONST 
    0xe76: ve76 = SHA3 ve66(0x0), ve72(0x40)
    0xe77: ve77(0x1) = CONST 
    0xe79: ve79(0xa0) = CONST 
    0xe7b: ve7b(0x2) = CONST 
    0xe7d: ve7d(0x10000000000000000000000000000000000000000) = EXP ve7b(0x2), ve79(0xa0)
    0xe7e: ve7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve7d(0x10000000000000000000000000000000000000000), ve77(0x1)
    0xe80: ve80 = AND vc9earg0, ve7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xe82: MSTORE ve66(0x0), ve80
    0xe85: MSTORE ve6d(0x20), ve76
    0xe87: ve87 = SHA3 ve66(0x0), ve72(0x40)
    0xe8a: SSTORE ve87, ve65_1
    0xe8c: ve8c = ISZERO ve01
    0xe8d: ve8d(0x75a31) = CONST 
    0xe90: JUMPI ve8d(0x75a31), ve8c

    Begin block 0xe91
    prev=[0xe65], succ=[0xeb4, 0x75a57]
    =================================
    0xe91: ve91(0x0) = CONST 
    0xe95: MSTORE ve91(0x0), vd77_0
    0xe96: ve96(0x8) = CONST 
    0xe98: ve98(0x20) = CONST 
    0xe9a: MSTORE ve98(0x20), ve96(0x8)
    0xe9b: ve9b(0x40) = CONST 
    0xe9e: ve9e = SHA3 ve91(0x0), ve9b(0x40)
    0xea0: vea0 = SLOAD ve9e
    0xea1: vea1(0x1) = CONST 
    0xea4: vea4 = ADD vea0, vea1(0x1)
    0xea7: SSTORE ve9e, vea4
    0xeac: veac = ISZERO vea0
    0xeaf: veaf = GT veac, vea4
    0xeb0: veb0(0x75a57) = CONST 
    0xeb3: JUMPI veb0(0x75a57), veaf

    Begin block 0xeb4
    prev=[0xe91], succ=[0x8be69]
    =================================
    0xeb6: veb6(0x0) = CONST 
    0xeb8: MSTORE veb6(0x0), ve9e
    0xeb9: veb9(0x20) = CONST 
    0xebb: vebb(0x0) = CONST 
    0xebd: vebd = SHA3 vebb(0x0), veb9(0x20)
    0xec0: vec0 = ADD vebd, vea0
    0xec2: vec2 = ADD vebd, vea4
    0xec3: vec3(0x8be69) = CONST 
    0x168c6: v168c6(0xec8) = CONST 
    0x168e6: v168e6_0 = CALLPRIVATE v168c6(0xec8), vec2, vec0, vec3(0x8be69)

    Begin block 0x8be69
    prev=[0xeb4], succ=[0xb6532]
    =================================
    0x8be6d: v8be6d(0x0) = CONST 
    0x8be71: MSTORE v8be6d(0x0), ve9e
    0x8be73: v8be73(0x20) = CONST 
    0x8be77: v8be77 = SHA3 v8be6d(0x0), v8be73(0x20)
    0x8be78: v8be78(0x40) = CONST 
    0x8be7b: v8be7b = MLOAD v8be78(0x40)
    0x8be7e: v8be7e = ADD v8be78(0x40), v8be7b
    0x8be81: MSTORE v8be78(0x40), v8be7e
    0x8be84: MSTORE v8be7b, vc9earg0
    0x8be87: v8be87 = ADD v8be73(0x20), v8be7b
    0x8be8b: MSTORE v8be87, v8be6d(0x0)
    0x8be8c: v8be8c = ADD vea0, v8be77
    0x8be8e: v8be8e = SLOAD v8be8c
    0x8be8f: v8be8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bea4: v8bea4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8be8f(0xffffffffffffffffffffffffffffffffffffffff)
    0x8bea5: v8bea5 = AND v8bea4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v8be8e
    0x8bea7: v8bea7 = OR vc9earg0, v8bea5
    0x8bea8: v8bea8(0xff0000000000000000000000000000000000000000) = CONST 
    0x8bebe: v8bebe(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v8bea8(0xff0000000000000000000000000000000000000000)
    0x8bebf: v8bebf = AND v8bebe(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v8bea7
    0x8bec1: SSTORE v8be8c, v8bebf
    0xa223b: va223b(0xb6532) = CONST 
    0xa225b: JUMP va223b(0xb6532)

    Begin block 0xb6532
    prev=[0x8be69], succ=[]
    =================================
    0xb6538: RETURNPRIVATE vc9earg1

    Begin block 0x75a57
    prev=[0xe91], succ=[0xb6558]
    =================================
    0x75a5b: v75a5b(0x0) = CONST 
    0x75a5f: MSTORE v75a5b(0x0), ve9e
    0x75a61: v75a61(0x20) = CONST 
    0x75a65: v75a65 = SHA3 v75a5b(0x0), v75a61(0x20)
    0x75a66: v75a66(0x40) = CONST 
    0x75a69: v75a69 = MLOAD v75a66(0x40)
    0x75a6c: v75a6c = ADD v75a66(0x40), v75a69
    0x75a6f: MSTORE v75a66(0x40), v75a6c
    0x75a72: MSTORE v75a69, vc9earg0
    0x75a75: v75a75 = ADD v75a61(0x20), v75a69
    0x75a79: MSTORE v75a75, v75a5b(0x0)
    0x75a7a: v75a7a = ADD vea0, v75a65
    0x75a7c: v75a7c = SLOAD v75a7a
    0x75a7d: v75a7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75a92: v75a92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v75a7d(0xffffffffffffffffffffffffffffffffffffffff)
    0x75a93: v75a93 = AND v75a92(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v75a7c
    0x75a95: v75a95 = OR vc9earg0, v75a93
    0x75a96: v75a96(0xff0000000000000000000000000000000000000000) = CONST 
    0x75aac: v75aac(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v75a96(0xff0000000000000000000000000000000000000000)
    0x75aad: v75aad = AND v75aac(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v75a95
    0x75aaf: SSTORE v75a7a, v75aad
    0x8be29: v8be29(0xb6558) = CONST 
    0x8be49: JUMP v8be29(0xb6558)

    Begin block 0xb6558
    prev=[0x75a57], succ=[]
    =================================
    0xb655e: RETURNPRIVATE vc9earg1

    Begin block 0x75a31
    prev=[0xe65], succ=[]
    =================================
    0x75a37: RETURNPRIVATE vc9earg1

    Begin block 0x75a0b
    prev=[0xe51], succ=[]
    =================================
    0x75a11: RETURNPRIVATE vc9earg1

    Begin block 0x1955f4
    prev=[0xd8a], succ=[]
    =================================
    0x195614: THROW 

}

function 0xec8(vec8arg0, vec8arg1, vec8arg2) private {
    Begin block 0xec8
    prev=[0xed1], succ=[0xed1, 0xa227b]
    =================================
    0xec8_0x0: vec8_0 = PHI veef, vec8arg0
    0xecb: vecb = GT vec8arg1, vec8_0
    0xecc: vecc = ISZERO vecb
    0xecd: vecd(0xa227b) = CONST 
    0xed0: JUMPI vecd(0xa227b), vecc

    Begin block 0xed1
    prev=[0xec8], succ=[0xec8]
    =================================
    0xed1_0x0: ved1_0 = PHI veef, vec8arg0
    0xed2: ved2 = SLOAD ved1_0
    0xed3: ved3(0xffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee9: vee9(0xffffffffffffffffffffff000000000000000000000000000000000000000000) = NOT ved3(0xffffffffffffffffffffffffffffffffffffffffff)
    0xeea: veea = AND vee9(0xffffffffffffffffffffff000000000000000000000000000000000000000000), ved2
    0xeec: SSTORE ved1_0, veea
    0xeed: veed(0x1) = CONST 
    0xeef: veef = ADD veed(0x1), ved1_0
    0xef0: vef0(0xec8) = CONST 
    0xef3: JUMP vef0(0xec8)

    Begin block 0xec8
    prev=[0xed1], succ=[0xed1, 0xa227b]
    =================================
    0xec8_0x0: vec8_0 = PHI veef, vec8arg0
    0xecb: vecb = GT vec8arg1, vec8_0
    0xecc: vecc = ISZERO vecb
    0xecd: vecd(0xa227b) = CONST 
    0xed0: JUMPI vecd(0xa227b), vecc

    Begin block 0xa227b
    prev=[0xec8], succ=[]
    =================================
    0xa227e: RETURNPRIVATE vec8arg2, vec8arg1

}

