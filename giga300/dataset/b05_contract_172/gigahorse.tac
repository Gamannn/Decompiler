// ---- Gigahorse recovered facts ----
// Contract: b05_contract_172
// Public functions (15):
//   MAX_SUPPLY()  [0x32cb6b0c]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   etherProceeds()  [0x801aba56]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   version()  [0x54fd4d50]
// Storage (5 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (1):
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x22fd2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x199d2: v199d2(0x22fd2) = CONST 
    0x199f2: JUMPI v199d2(0x22fd2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x239d2]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1a3d2: v1a3d2(0x239d2) = CONST 
    0x1a3f2: JUMPI v1a3d2(0x239d2), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x243d2]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1add2: v1add2(0x243d2) = CONST 
    0x1adf2: JUMPI v1add2(0x243d2), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x24dd2]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1b7d2: v1b7d2(0x24dd2) = CONST 
    0x1b7f2: JUMPI v1b7d2(0x24dd2), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x257d2]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1c1d2: v1c1d2(0x257d2) = CONST 
    0x1c1f2: JUMPI v1c1d2(0x257d2), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x261d2]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x1cbd2: v1cbd2(0x261d2) = CONST 
    0x1cbf2: JUMPI v1cbd2(0x261d2), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x26bd2]
    =================================
    0x6e: v6e(0x32cb6b0c) = CONST 
    0x73: v73 = EQ v6e(0x32cb6b0c), v35
    0x1d5d2: v1d5d2(0x26bd2) = CONST 
    0x1d5f2: JUMPI v1d5d2(0x26bd2), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x275d2]
    =================================
    0x79: v79(0x54fd4d50) = CONST 
    0x7e: v7e = EQ v79(0x54fd4d50), v35
    0x1dfd2: v1dfd2(0x275d2) = CONST 
    0x1dff2: JUMPI v1dfd2(0x275d2), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x27fd2]
    =================================
    0x84: v84(0x70a08231) = CONST 
    0x89: v89 = EQ v84(0x70a08231), v35
    0x1e9d2: v1e9d2(0x27fd2) = CONST 
    0x1e9f2: JUMPI v1e9d2(0x27fd2), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x289d2]
    =================================
    0x8f: v8f(0x801aba56) = CONST 
    0x94: v94 = EQ v8f(0x801aba56), v35
    0x1f3d2: v1f3d2(0x289d2) = CONST 
    0x1f3f2: JUMPI v1f3d2(0x289d2), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x293d2]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x1fdd2: v1fdd2(0x293d2) = CONST 
    0x1fdf2: JUMPI v1fdd2(0x293d2), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x29dd2]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x207d2: v207d2(0x29dd2) = CONST 
    0x207f2: JUMPI v207d2(0x29dd2), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2a7d2]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x211d2: v211d2(0x2a7d2) = CONST 
    0x211f2: JUMPI v211d2(0x2a7d2), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2b1d2]
    =================================
    0xbb: vbb(0xdd62ed3e) = CONST 
    0xc0: vc0 = EQ vbb(0xdd62ed3e), v35
    0x21bd2: v21bd2(0x2b1d2) = CONST 
    0x21bf2: JUMPI v21bd2(0x2b1d2), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x22fd2, 0x2bbd2]
    =================================
    0xc6: vc6(0xf2fde38b) = CONST 
    0xcb: vcb = EQ vc6(0xf2fde38b), v35
    0x225d2: v225d2(0x2bbd2) = CONST 
    0x225f2: JUMPI v225d2(0x2bbd2), vcb

    Begin block 0x22fd2
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x22ff2: v22ff2(0xd0) = CONST 
    0x23012: CALLPRIVATE v22ff2(0xd0)

    Begin block 0x2bbd2
    prev=[0xc5], succ=[]
    =================================
    0x2bbf2: v2bbf2(0x595) = CONST 
    0x2bc12: CALLPRIVATE v2bbf2(0x595)

    Begin block 0x2b1d2
    prev=[0xba], succ=[]
    =================================
    0x2b1f2: v2b1f2(0x529) = CONST 
    0x2b212: CALLPRIVATE v2b1f2(0x529)

    Begin block 0x2a7d2
    prev=[0xaf], succ=[]
    =================================
    0x2a7f2: v2a7f2(0x4cf) = CONST 
    0x2a812: CALLPRIVATE v2a7f2(0x4cf)

    Begin block 0x29dd2
    prev=[0xa4], succ=[]
    =================================
    0x29df2: v29df2(0x441) = CONST 
    0x29e12: CALLPRIVATE v29df2(0x441)

    Begin block 0x293d2
    prev=[0x99], succ=[]
    =================================
    0x293f2: v293f2(0x3ec) = CONST 
    0x29412: CALLPRIVATE v293f2(0x3ec)

    Begin block 0x289d2
    prev=[0x8e], succ=[]
    =================================
    0x289f2: v289f2(0x3d7) = CONST 
    0x28a12: CALLPRIVATE v289f2(0x3d7)

    Begin block 0x27fd2
    prev=[0x83], succ=[]
    =================================
    0x27ff2: v27ff2(0x38a) = CONST 
    0x28012: CALLPRIVATE v27ff2(0x38a)

    Begin block 0x275d2
    prev=[0x78], succ=[]
    =================================
    0x275f2: v275f2(0x2fc) = CONST 
    0x27612: CALLPRIVATE v275f2(0x2fc)

    Begin block 0x26bd2
    prev=[0x6d], succ=[]
    =================================
    0x26bf2: v26bf2(0x2d3) = CONST 
    0x26c12: CALLPRIVATE v26bf2(0x2d3)

    Begin block 0x261d2
    prev=[0x62], succ=[]
    =================================
    0x261f2: v261f2(0x2aa) = CONST 
    0x26212: CALLPRIVATE v261f2(0x2aa)

    Begin block 0x257d2
    prev=[0x57], succ=[]
    =================================
    0x257f2: v257f2(0x231) = CONST 
    0x25812: CALLPRIVATE v257f2(0x231)

    Begin block 0x24dd2
    prev=[0x4c], succ=[]
    =================================
    0x24df2: v24df2(0x208) = CONST 
    0x24e12: CALLPRIVATE v24df2(0x208)

    Begin block 0x243d2
    prev=[0x41], succ=[]
    =================================
    0x243f2: v243f2(0x1ae) = CONST 
    0x24412: CALLPRIVATE v243f2(0x1ae)

    Begin block 0x239d2
    prev=[0xd], succ=[]
    =================================
    0x239f2: v239f2(0x120) = CONST 
    0x23a12: CALLPRIVATE v239f2(0x120)

}

function name()() public {
    Begin block 0x120
    prev=[], succ=[0x127, 0x12b]
    =================================
    0x121: v121 = CALLVALUE 
    0x122: v122 = ISZERO v121
    0x123: v123(0x12b) = CONST 
    0x126: JUMPI v123(0x12b), v122

    Begin block 0x127
    prev=[0x120], succ=[]
    =================================
    0x127: v127(0x0) = CONST 
    0x12a: REVERT v127(0x0), v127(0x0)

    Begin block 0x12b
    prev=[0x120], succ=[0x5ce]
    =================================
    0x12c: v12c(0x133) = CONST 
    0x12f: v12f(0x5ce) = CONST 
    0x132: JUMP v12f(0x5ce)

    Begin block 0x5ce
    prev=[0x12b], succ=[0x133]
    =================================
    0x5cf: v5cf(0x40) = CONST 
    0x5d2: v5d2 = MLOAD v5cf(0x40)
    0x5d5: v5d5 = ADD v5d2, v5cf(0x40)
    0x5d6: v5d6(0x40) = CONST 
    0x5d8: MSTORE v5d6(0x40), v5d5
    0x5da: v5da(0x7) = CONST 
    0x5dd: MSTORE v5d2, v5da(0x7)
    0x5de: v5de(0x20) = CONST 
    0x5e0: v5e0 = ADD v5de(0x20), v5d2
    0x5e1: v5e1(0x415553434f494e00000000000000000000000000000000000000000000000000) = CONST 
    0x603: MSTORE v5e0, v5e1(0x415553434f494e00000000000000000000000000000000000000000000000000)
    0x606: JUMP v12c(0x133)

    Begin block 0x133
    prev=[0x5ce], succ=[0x158]
    =================================
    0x134: v134(0x40) = CONST 
    0x136: v136 = MLOAD v134(0x40)
    0x139: v139(0x20) = CONST 
    0x13b: v13b = ADD v139(0x20), v136
    0x13e: v13e = SUB v13b, v136
    0x140: MSTORE v136, v13e
    0x144: v144 = MLOAD v5d2
    0x146: MSTORE v13b, v144
    0x147: v147(0x20) = CONST 
    0x149: v149 = ADD v147(0x20), v13b
    0x14d: v14d = MLOAD v5d2
    0x14f: v14f(0x20) = CONST 
    0x151: v151 = ADD v14f(0x20), v5d2
    0x156: v156(0x0) = CONST 
    0x2012: v2012(0x158) = CONST 
    0x2032: JUMP v2012(0x158)

    Begin block 0x158
    prev=[0x133, 0x161], succ=[0x161, 0x173]
    =================================
    0x158_0x0: v158_0 = PHI v156(0x0), v16c
    0x15b: v15b = LT v158_0, v14d
    0x15c: v15c = ISZERO v15b
    0x15d: v15d(0x173) = CONST 
    0x160: JUMPI v15d(0x173), v15c

    Begin block 0x161
    prev=[0x158], succ=[0x158]
    =================================
    0x161_0x0: v161_0 = PHI v156(0x0), v16c
    0x163: v163 = ADD v151, v161_0
    0x164: v164 = MLOAD v163
    0x167: v167 = ADD v149, v161_0
    0x168: MSTORE v167, v164
    0x169: v169(0x20) = CONST 
    0x16c: v16c = ADD v161_0, v169(0x20)
    0x16f: v16f(0x158) = CONST 
    0x172: JUMP v16f(0x158)

    Begin block 0x173
    prev=[0x158], succ=[0x187, 0x1a0]
    =================================
    0x17c: v17c = ADD v14d, v149
    0x17e: v17e(0x1f) = CONST 
    0x180: v180 = AND v17e(0x1f), v14d
    0x182: v182 = ISZERO v180
    0x183: v183(0x1a0) = CONST 
    0x186: JUMPI v183(0x1a0), v182

    Begin block 0x187
    prev=[0x173], succ=[0x1a0]
    =================================
    0x189: v189 = SUB v17c, v180
    0x18b: v18b = MLOAD v189
    0x18c: v18c(0x1) = CONST 
    0x18f: v18f(0x20) = CONST 
    0x191: v191 = SUB v18f(0x20), v180
    0x192: v192(0x100) = CONST 
    0x195: v195 = EXP v192(0x100), v191
    0x196: v196 = SUB v195, v18c(0x1)
    0x197: v197 = NOT v196
    0x198: v198 = AND v197, v18b
    0x19a: MSTORE v189, v198
    0x19b: v19b(0x20) = CONST 
    0x19d: v19d = ADD v19b(0x20), v189
    0x2a12: v2a12(0x1a0) = CONST 
    0x2a32: JUMP v2a12(0x1a0)

    Begin block 0x1a0
    prev=[0x173, 0x187], succ=[]
    =================================
    0x1a0_0x1: v1a0_1 = PHI v17c, v19d
    0x1a6: v1a6(0x40) = CONST 
    0x1a8: v1a8 = MLOAD v1a6(0x40)
    0x1ab: v1ab = SUB v1a0_1, v1a8
    0x1ad: RETURN v1a8, v1ab

}

function approve(address,uint256)() public {
    Begin block 0x1ae
    prev=[], succ=[0x1b5, 0x1b9]
    =================================
    0x1af: v1af = CALLVALUE 
    0x1b0: v1b0 = ISZERO v1af
    0x1b1: v1b1(0x1b9) = CONST 
    0x1b4: JUMPI v1b1(0x1b9), v1b0

    Begin block 0x1b5
    prev=[0x1ae], succ=[]
    =================================
    0x1b5: v1b5(0x0) = CONST 
    0x1b8: REVERT v1b5(0x0), v1b5(0x0)

    Begin block 0x1b9
    prev=[0x1ae], succ=[0x607]
    =================================
    0x1ba: v1ba(0x1ee) = CONST 
    0x1bd: v1bd(0x4) = CONST 
    0x1c1: v1c1 = CALLDATALOAD v1bd(0x4)
    0x1c2: v1c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d7: v1d7 = AND v1c2(0xffffffffffffffffffffffffffffffffffffffff), v1c1
    0x1d9: v1d9(0x20) = CONST 
    0x1db: v1db(0x24) = ADD v1d9(0x20), v1bd(0x4)
    0x1e0: v1e0 = CALLDATALOAD v1db(0x24)
    0x1e2: v1e2(0x20) = CONST 
    0x1e4: v1e4(0x44) = ADD v1e2(0x20), v1db(0x24)
    0x1ea: v1ea(0x607) = CONST 
    0x1ed: JUMP v1ea(0x607)

    Begin block 0x607
    prev=[0x1b9], succ=[0x1ee]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: v60b(0x5) = CONST 
    0x60d: v60d(0x0) = CONST 
    0x60f: v60f = CALLER 
    0x610: v610(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x625: v625 = AND v610(0xffffffffffffffffffffffffffffffffffffffff), v60f
    0x626: v626(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63b: v63b = AND v626(0xffffffffffffffffffffffffffffffffffffffff), v625
    0x63d: MSTORE v60d(0x0), v63b
    0x63e: v63e(0x20) = CONST 
    0x640: v640(0x20) = ADD v63e(0x20), v60d(0x0)
    0x643: MSTORE v640(0x20), v60b(0x5)
    0x644: v644(0x20) = CONST 
    0x646: v646(0x40) = ADD v644(0x20), v640(0x20)
    0x647: v647(0x0) = CONST 
    0x649: v649 = SHA3 v647(0x0), v646(0x40)
    0x64a: v64a(0x0) = CONST 
    0x64d: v64d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x662: v662 = AND v64d(0xffffffffffffffffffffffffffffffffffffffff), v1d7
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x678: v678 = AND v663(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x67a: MSTORE v64a(0x0), v678
    0x67b: v67b(0x20) = CONST 
    0x67d: v67d(0x20) = ADD v67b(0x20), v64a(0x0)
    0x680: MSTORE v67d(0x20), v649
    0x681: v681(0x20) = CONST 
    0x683: v683(0x40) = ADD v681(0x20), v67d(0x20)
    0x684: v684(0x0) = CONST 
    0x686: v686 = SHA3 v684(0x0), v683(0x40)
    0x689: SSTORE v686, v1e0
    0x68c: v68c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a1: v6a1 = AND v68c(0xffffffffffffffffffffffffffffffffffffffff), v1d7
    0x6a2: v6a2 = CALLER 
    0x6a3: v6a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b8: v6b8 = AND v6a3(0xffffffffffffffffffffffffffffffffffffffff), v6a2
    0x6b9: v6b9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x6db: v6db(0x40) = CONST 
    0x6dd: v6dd = MLOAD v6db(0x40)
    0x6e1: MSTORE v6dd, v1e0
    0x6e2: v6e2(0x20) = CONST 
    0x6e4: v6e4 = ADD v6e2(0x20), v6dd
    0x6e8: v6e8(0x40) = CONST 
    0x6ea: v6ea = MLOAD v6e8(0x40)
    0x6ed: v6ed = SUB v6e4, v6ea
    0x6ef: LOG3 v6ea, v6ed, v6b9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v6b8, v6a1
    0x6f0: v6f0(0x1) = CONST 
    0x6f8: JUMP v1ba(0x1ee)

    Begin block 0x1ee
    prev=[0x607], succ=[]
    =================================
    0x1ef: v1ef(0x40) = CONST 
    0x1f1: v1f1 = MLOAD v1ef(0x40)
    0x1f4: v1f4 = ISZERO v6f0(0x1)
    0x1f5: v1f5 = ISZERO v1f4
    0x1f6: v1f6 = ISZERO v1f5
    0x1f7: v1f7 = ISZERO v1f6
    0x1f9: MSTORE v1f1, v1f7
    0x1fa: v1fa(0x20) = CONST 
    0x1fc: v1fc = ADD v1fa(0x20), v1f1
    0x200: v200(0x40) = CONST 
    0x202: v202 = MLOAD v200(0x40)
    0x205: v205 = SUB v1fc, v202
    0x207: RETURN v202, v205

}

function totalSupply()() public {
    Begin block 0x208
    prev=[], succ=[0x20f, 0x213]
    =================================
    0x209: v209 = CALLVALUE 
    0x20a: v20a = ISZERO v209
    0x20b: v20b(0x213) = CONST 
    0x20e: JUMPI v20b(0x213), v20a

    Begin block 0x20f
    prev=[0x208], succ=[]
    =================================
    0x20f: v20f(0x0) = CONST 
    0x212: REVERT v20f(0x0), v20f(0x0)

    Begin block 0x213
    prev=[0x208], succ=[0x6f9]
    =================================
    0x214: v214(0x21b) = CONST 
    0x217: v217(0x6f9) = CONST 
    0x21a: JUMP v217(0x6f9)

    Begin block 0x6f9
    prev=[0x213], succ=[0x21b]
    =================================
    0x6fa: v6fa(0x3) = CONST 
    0x6fc: v6fc = SLOAD v6fa(0x3)
    0x6fe: JUMP v214(0x21b)

    Begin block 0x21b
    prev=[0x6f9], succ=[]
    =================================
    0x21c: v21c(0x40) = CONST 
    0x21e: v21e = MLOAD v21c(0x40)
    0x222: MSTORE v21e, v6fc
    0x223: v223(0x20) = CONST 
    0x225: v225 = ADD v223(0x20), v21e
    0x229: v229(0x40) = CONST 
    0x22b: v22b = MLOAD v229(0x40)
    0x22e: v22e = SUB v225, v22b
    0x230: RETURN v22b, v22e

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x231
    prev=[], succ=[0x238, 0x23c]
    =================================
    0x232: v232 = CALLVALUE 
    0x233: v233 = ISZERO v232
    0x234: v234(0x23c) = CONST 
    0x237: JUMPI v234(0x23c), v233

    Begin block 0x238
    prev=[0x231], succ=[]
    =================================
    0x238: v238(0x0) = CONST 
    0x23b: REVERT v238(0x0), v238(0x0)

    Begin block 0x23c
    prev=[0x231], succ=[0x6ff]
    =================================
    0x23d: v23d(0x290) = CONST 
    0x240: v240(0x4) = CONST 
    0x244: v244 = CALLDATALOAD v240(0x4)
    0x245: v245(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25a: v25a = AND v245(0xffffffffffffffffffffffffffffffffffffffff), v244
    0x25c: v25c(0x20) = CONST 
    0x25e: v25e(0x24) = ADD v25c(0x20), v240(0x4)
    0x263: v263 = CALLDATALOAD v25e(0x24)
    0x264: v264(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x279: v279 = AND v264(0xffffffffffffffffffffffffffffffffffffffff), v263
    0x27b: v27b(0x20) = CONST 
    0x27d: v27d(0x44) = ADD v27b(0x20), v25e(0x24)
    0x282: v282 = CALLDATALOAD v27d(0x44)
    0x284: v284(0x20) = CONST 
    0x286: v286(0x64) = ADD v284(0x20), v27d(0x44)
    0x28c: v28c(0x6ff) = CONST 
    0x28f: JUMP v28c(0x6ff)

    Begin block 0x6ff
    prev=[0x23c], succ=[0x73a, 0x73e]
    =================================
    0x700: v700(0x0) = CONST 
    0x703: v703(0x0) = CONST 
    0x705: v705(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x71a: v71a(0x0) = AND v705(0xffffffffffffffffffffffffffffffffffffffff), v703(0x0)
    0x71c: v71c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x731: v731 = AND v71c(0xffffffffffffffffffffffffffffffffffffffff), v279
    0x732: v732 = EQ v731, v71a(0x0)
    0x733: v733 = ISZERO v732
    0x734: v734 = ISZERO v733
    0x735: v735 = ISZERO v734
    0x736: v736(0x73e) = CONST 
    0x739: JUMPI v736(0x73e), v735

    Begin block 0x73a
    prev=[0x6ff], succ=[]
    =================================
    0x73a: v73a(0x0) = CONST 
    0x73d: REVERT v73a(0x0), v73a(0x0)

    Begin block 0x73e
    prev=[0x6ff], succ=[0x80f]
    =================================
    0x73f: v73f(0x5) = CONST 
    0x741: v741(0x0) = CONST 
    0x744: v744(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x759: v759 = AND v744(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76f: v76f = AND v75a(0xffffffffffffffffffffffffffffffffffffffff), v759
    0x771: MSTORE v741(0x0), v76f
    0x772: v772(0x20) = CONST 
    0x774: v774(0x20) = ADD v772(0x20), v741(0x0)
    0x777: MSTORE v774(0x20), v73f(0x5)
    0x778: v778(0x20) = CONST 
    0x77a: v77a(0x40) = ADD v778(0x20), v774(0x20)
    0x77b: v77b(0x0) = CONST 
    0x77d: v77d = SHA3 v77b(0x0), v77a(0x40)
    0x77e: v77e(0x0) = CONST 
    0x780: v780 = CALLER 
    0x781: v781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x796: v796 = AND v781(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ac: v7ac = AND v797(0xffffffffffffffffffffffffffffffffffffffff), v796
    0x7ae: MSTORE v77e(0x0), v7ac
    0x7af: v7af(0x20) = CONST 
    0x7b1: v7b1(0x20) = ADD v7af(0x20), v77e(0x0)
    0x7b4: MSTORE v7b1(0x20), v77d
    0x7b5: v7b5(0x20) = CONST 
    0x7b7: v7b7(0x40) = ADD v7b5(0x20), v7b1(0x20)
    0x7b8: v7b8(0x0) = CONST 
    0x7ba: v7ba = SHA3 v7b8(0x0), v7b7(0x40)
    0x7bb: v7bb = SLOAD v7ba
    0x7be: v7be(0x80f) = CONST 
    0x7c2: v7c2(0x4) = CONST 
    0x7c4: v7c4(0x0) = CONST 
    0x7c7: v7c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7dc: v7dc = AND v7c7(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x7dd: v7dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f2: v7f2 = AND v7dd(0xffffffffffffffffffffffffffffffffffffffff), v7dc
    0x7f4: MSTORE v7c4(0x0), v7f2
    0x7f5: v7f5(0x20) = CONST 
    0x7f7: v7f7(0x20) = ADD v7f5(0x20), v7c4(0x0)
    0x7fa: MSTORE v7f7(0x20), v7c2(0x4)
    0x7fb: v7fb(0x20) = CONST 
    0x7fd: v7fd(0x40) = ADD v7fb(0x20), v7f7(0x20)
    0x7fe: v7fe(0x0) = CONST 
    0x800: v800 = SHA3 v7fe(0x0), v7fd(0x40)
    0x801: v801 = SLOAD v800
    0x802: v802(0xfae) = CONST 
    0x808: v808(0xffffffff) = CONST 
    0x80d: v80d(0xfae) = AND v808(0xffffffff), v802(0xfae)
    0x80e: v80e_0 = CALLPRIVATE v80d(0xfae), v282, v801, v7be(0x80f)

    Begin block 0x80f
    prev=[0x73e], succ=[0x8a4]
    =================================
    0x810: v810(0x4) = CONST 
    0x812: v812(0x0) = CONST 
    0x815: v815(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82a: v82a = AND v815(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x82b: v82b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x840: v840 = AND v82b(0xffffffffffffffffffffffffffffffffffffffff), v82a
    0x842: MSTORE v812(0x0), v840
    0x843: v843(0x20) = CONST 
    0x845: v845(0x20) = ADD v843(0x20), v812(0x0)
    0x848: MSTORE v845(0x20), v810(0x4)
    0x849: v849(0x20) = CONST 
    0x84b: v84b(0x40) = ADD v849(0x20), v845(0x20)
    0x84c: v84c(0x0) = CONST 
    0x84e: v84e = SHA3 v84c(0x0), v84b(0x40)
    0x851: SSTORE v84e, v80e_0
    0x853: v853(0x8a4) = CONST 
    0x857: v857(0x4) = CONST 
    0x859: v859(0x0) = CONST 
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v279
    0x872: v872(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x887: v887 = AND v872(0xffffffffffffffffffffffffffffffffffffffff), v871
    0x889: MSTORE v859(0x0), v887
    0x88a: v88a(0x20) = CONST 
    0x88c: v88c(0x20) = ADD v88a(0x20), v859(0x0)
    0x88f: MSTORE v88c(0x20), v857(0x4)
    0x890: v890(0x20) = CONST 
    0x892: v892(0x40) = ADD v890(0x20), v88c(0x20)
    0x893: v893(0x0) = CONST 
    0x895: v895 = SHA3 v893(0x0), v892(0x40)
    0x896: v896 = SLOAD v895
    0x897: v897(0xfc7) = CONST 
    0x89d: v89d(0xffffffff) = CONST 
    0x8a2: v8a2(0xfc7) = AND v89d(0xffffffff), v897(0xfc7)
    0x8a3: v8a3_0 = CALLPRIVATE v8a2(0xfc7), v282, v896, v853(0x8a4)

    Begin block 0x8a4
    prev=[0x80f], succ=[0x8fa]
    =================================
    0x8a5: v8a5(0x4) = CONST 
    0x8a7: v8a7(0x0) = CONST 
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bf: v8bf = AND v8aa(0xffffffffffffffffffffffffffffffffffffffff), v279
    0x8c0: v8c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d5: v8d5 = AND v8c0(0xffffffffffffffffffffffffffffffffffffffff), v8bf
    0x8d7: MSTORE v8a7(0x0), v8d5
    0x8d8: v8d8(0x20) = CONST 
    0x8da: v8da(0x20) = ADD v8d8(0x20), v8a7(0x0)
    0x8dd: MSTORE v8da(0x20), v8a5(0x4)
    0x8de: v8de(0x20) = CONST 
    0x8e0: v8e0(0x40) = ADD v8de(0x20), v8da(0x20)
    0x8e1: v8e1(0x0) = CONST 
    0x8e3: v8e3 = SHA3 v8e1(0x0), v8e0(0x40)
    0x8e6: SSTORE v8e3, v8a3_0
    0x8e8: v8e8(0x8fa) = CONST 
    0x8ed: v8ed(0xfae) = CONST 
    0x8f3: v8f3(0xffffffff) = CONST 
    0x8f8: v8f8(0xfae) = AND v8f3(0xffffffff), v8ed(0xfae)
    0x8f9: v8f9_0 = CALLPRIVATE v8f8(0xfae), v282, v7bb, v8e8(0x8fa)

    Begin block 0x8fa
    prev=[0x8a4], succ=[0x290]
    =================================
    0x8fb: v8fb(0x5) = CONST 
    0x8fd: v8fd(0x0) = CONST 
    0x900: v900(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x915: v915 = AND v900(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x916: v916(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92b: v92b = AND v916(0xffffffffffffffffffffffffffffffffffffffff), v915
    0x92d: MSTORE v8fd(0x0), v92b
    0x92e: v92e(0x20) = CONST 
    0x930: v930(0x20) = ADD v92e(0x20), v8fd(0x0)
    0x933: MSTORE v930(0x20), v8fb(0x5)
    0x934: v934(0x20) = CONST 
    0x936: v936(0x40) = ADD v934(0x20), v930(0x20)
    0x937: v937(0x0) = CONST 
    0x939: v939 = SHA3 v937(0x0), v936(0x40)
    0x93a: v93a(0x0) = CONST 
    0x93c: v93c = CALLER 
    0x93d: v93d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x952: v952 = AND v93d(0xffffffffffffffffffffffffffffffffffffffff), v93c
    0x953: v953(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x968: v968 = AND v953(0xffffffffffffffffffffffffffffffffffffffff), v952
    0x96a: MSTORE v93a(0x0), v968
    0x96b: v96b(0x20) = CONST 
    0x96d: v96d(0x20) = ADD v96b(0x20), v93a(0x0)
    0x970: MSTORE v96d(0x20), v939
    0x971: v971(0x20) = CONST 
    0x973: v973(0x40) = ADD v971(0x20), v96d(0x20)
    0x974: v974(0x0) = CONST 
    0x976: v976 = SHA3 v974(0x0), v973(0x40)
    0x979: SSTORE v976, v8f9_0
    0x97c: v97c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x991: v991 = AND v97c(0xffffffffffffffffffffffffffffffffffffffff), v279
    0x993: v993(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a8: v9a8 = AND v993(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x9a9: v9a9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x9cb: v9cb(0x40) = CONST 
    0x9cd: v9cd = MLOAD v9cb(0x40)
    0x9d1: MSTORE v9cd, v282
    0x9d2: v9d2(0x20) = CONST 
    0x9d4: v9d4 = ADD v9d2(0x20), v9cd
    0x9d8: v9d8(0x40) = CONST 
    0x9da: v9da = MLOAD v9d8(0x40)
    0x9dd: v9dd = SUB v9d4, v9da
    0x9df: LOG3 v9da, v9dd, v9a9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9a8, v991
    0x9e0: v9e0(0x1) = CONST 
    0x9ea: JUMP v23d(0x290)

    Begin block 0x290
    prev=[0x8fa], succ=[]
    =================================
    0x291: v291(0x40) = CONST 
    0x293: v293 = MLOAD v291(0x40)
    0x296: v296 = ISZERO v9e0(0x1)
    0x297: v297 = ISZERO v296
    0x298: v298 = ISZERO v297
    0x299: v299 = ISZERO v298
    0x29b: MSTORE v293, v299
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e = ADD v29c(0x20), v293
    0x2a2: v2a2(0x40) = CONST 
    0x2a4: v2a4 = MLOAD v2a2(0x40)
    0x2a7: v2a7 = SUB v29e, v2a4
    0x2a9: RETURN v2a4, v2a7

}

function decimals()() public {
    Begin block 0x2aa
    prev=[], succ=[0x2b1, 0x2b5]
    =================================
    0x2ab: v2ab = CALLVALUE 
    0x2ac: v2ac = ISZERO v2ab
    0x2ad: v2ad(0x2b5) = CONST 
    0x2b0: JUMPI v2ad(0x2b5), v2ac

    Begin block 0x2b1
    prev=[0x2aa], succ=[]
    =================================
    0x2b1: v2b1(0x0) = CONST 
    0x2b4: REVERT v2b1(0x0), v2b1(0x0)

    Begin block 0x2b5
    prev=[0x2aa], succ=[0x9eb]
    =================================
    0x2b6: v2b6(0x2bd) = CONST 
    0x2b9: v2b9(0x9eb) = CONST 
    0x2bc: JUMP v2b9(0x9eb)

    Begin block 0x9eb
    prev=[0x2b5], succ=[0x2bd]
    =================================
    0x9ec: v9ec(0x12) = CONST 
    0x9ef: JUMP v2b6(0x2bd)

    Begin block 0x2bd
    prev=[0x9eb], succ=[]
    =================================
    0x2be: v2be(0x40) = CONST 
    0x2c0: v2c0 = MLOAD v2be(0x40)
    0x2c4: MSTORE v2c0, v9ec(0x12)
    0x2c5: v2c5(0x20) = CONST 
    0x2c7: v2c7 = ADD v2c5(0x20), v2c0
    0x2cb: v2cb(0x40) = CONST 
    0x2cd: v2cd = MLOAD v2cb(0x40)
    0x2d0: v2d0 = SUB v2c7, v2cd
    0x2d2: RETURN v2cd, v2d0

}

function MAX_SUPPLY()() public {
    Begin block 0x2d3
    prev=[], succ=[0x2da, 0x2de]
    =================================
    0x2d4: v2d4 = CALLVALUE 
    0x2d5: v2d5 = ISZERO v2d4
    0x2d6: v2d6(0x2de) = CONST 
    0x2d9: JUMPI v2d6(0x2de), v2d5

    Begin block 0x2da
    prev=[0x2d3], succ=[]
    =================================
    0x2da: v2da(0x0) = CONST 
    0x2dd: REVERT v2da(0x0), v2da(0x0)

    Begin block 0x2de
    prev=[0x2d3], succ=[0x9f0]
    =================================
    0x2df: v2df(0x2e6) = CONST 
    0x2e2: v2e2(0x9f0) = CONST 
    0x2e5: JUMP v2e2(0x9f0)

    Begin block 0x9f0
    prev=[0x2de], succ=[0x2e6]
    =================================
    0x9f1: v9f1(0x12) = CONST 
    0x9f3: v9f3(0xa) = CONST 
    0x9f5: v9f5(0xde0b6b3a7640000) = EXP v9f3(0xa), v9f1(0x12)
    0x9f6: v9f6(0x3c14dc0) = CONST 
    0x9fb: v9fb(0x341cc4d7e46e7a9f000000) = MUL v9f6(0x3c14dc0), v9f5(0xde0b6b3a7640000)
    0x9fd: JUMP v2df(0x2e6)

    Begin block 0x2e6
    prev=[0x9f0], succ=[]
    =================================
    0x2e7: v2e7(0x40) = CONST 
    0x2e9: v2e9 = MLOAD v2e7(0x40)
    0x2ed: MSTORE v2e9, v9fb(0x341cc4d7e46e7a9f000000)
    0x2ee: v2ee(0x20) = CONST 
    0x2f0: v2f0 = ADD v2ee(0x20), v2e9
    0x2f4: v2f4(0x40) = CONST 
    0x2f6: v2f6 = MLOAD v2f4(0x40)
    0x2f9: v2f9 = SUB v2f0, v2f6
    0x2fb: RETURN v2f6, v2f9

}

function version()() public {
    Begin block 0x2fc
    prev=[], succ=[0x303, 0x307]
    =================================
    0x2fd: v2fd = CALLVALUE 
    0x2fe: v2fe = ISZERO v2fd
    0x2ff: v2ff(0x307) = CONST 
    0x302: JUMPI v2ff(0x307), v2fe

    Begin block 0x303
    prev=[0x2fc], succ=[]
    =================================
    0x303: v303(0x0) = CONST 
    0x306: REVERT v303(0x0), v303(0x0)

    Begin block 0x307
    prev=[0x2fc], succ=[0x9fe]
    =================================
    0x308: v308(0x30f) = CONST 
    0x30b: v30b(0x9fe) = CONST 
    0x30e: JUMP v30b(0x9fe)

    Begin block 0x9fe
    prev=[0x307], succ=[0x30f]
    =================================
    0x9ff: v9ff(0x40) = CONST 
    0xa02: va02 = MLOAD v9ff(0x40)
    0xa05: va05 = ADD va02, v9ff(0x40)
    0xa06: va06(0x40) = CONST 
    0xa08: MSTORE va06(0x40), va05
    0xa0a: va0a(0x3) = CONST 
    0xa0d: MSTORE va02, va0a(0x3)
    0xa0e: va0e(0x20) = CONST 
    0xa10: va10 = ADD va0e(0x20), va02
    0xa11: va11(0x312e300000000000000000000000000000000000000000000000000000000000) = CONST 
    0xa33: MSTORE va10, va11(0x312e300000000000000000000000000000000000000000000000000000000000)
    0xa36: JUMP v308(0x30f)

    Begin block 0x30f
    prev=[0x9fe], succ=[0x334]
    =================================
    0x310: v310(0x40) = CONST 
    0x312: v312 = MLOAD v310(0x40)
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v312
    0x31a: v31a = SUB v317, v312
    0x31c: MSTORE v312, v31a
    0x320: v320 = MLOAD va02
    0x322: MSTORE v317, v320
    0x323: v323(0x20) = CONST 
    0x325: v325 = ADD v323(0x20), v317
    0x329: v329 = MLOAD va02
    0x32b: v32b(0x20) = CONST 
    0x32d: v32d = ADD v32b(0x20), va02
    0x332: v332(0x0) = CONST 
    0x3412: v3412(0x334) = CONST 
    0x3432: JUMP v3412(0x334)

    Begin block 0x334
    prev=[0x30f, 0x33d], succ=[0x33d, 0x34f]
    =================================
    0x334_0x0: v334_0 = PHI v332(0x0), v348
    0x337: v337 = LT v334_0, v329
    0x338: v338 = ISZERO v337
    0x339: v339(0x34f) = CONST 
    0x33c: JUMPI v339(0x34f), v338

    Begin block 0x33d
    prev=[0x334], succ=[0x334]
    =================================
    0x33d_0x0: v33d_0 = PHI v332(0x0), v348
    0x33f: v33f = ADD v32d, v33d_0
    0x340: v340 = MLOAD v33f
    0x343: v343 = ADD v325, v33d_0
    0x344: MSTORE v343, v340
    0x345: v345(0x20) = CONST 
    0x348: v348 = ADD v33d_0, v345(0x20)
    0x34b: v34b(0x334) = CONST 
    0x34e: JUMP v34b(0x334)

    Begin block 0x34f
    prev=[0x334], succ=[0x363, 0x37c]
    =================================
    0x358: v358 = ADD v329, v325
    0x35a: v35a(0x1f) = CONST 
    0x35c: v35c = AND v35a(0x1f), v329
    0x35e: v35e = ISZERO v35c
    0x35f: v35f(0x37c) = CONST 
    0x362: JUMPI v35f(0x37c), v35e

    Begin block 0x363
    prev=[0x34f], succ=[0x37c]
    =================================
    0x365: v365 = SUB v358, v35c
    0x367: v367 = MLOAD v365
    0x368: v368(0x1) = CONST 
    0x36b: v36b(0x20) = CONST 
    0x36d: v36d = SUB v36b(0x20), v35c
    0x36e: v36e(0x100) = CONST 
    0x371: v371 = EXP v36e(0x100), v36d
    0x372: v372 = SUB v371, v368(0x1)
    0x373: v373 = NOT v372
    0x374: v374 = AND v373, v367
    0x376: MSTORE v365, v374
    0x377: v377(0x20) = CONST 
    0x379: v379 = ADD v377(0x20), v365
    0x3e12: v3e12(0x37c) = CONST 
    0x3e32: JUMP v3e12(0x37c)

    Begin block 0x37c
    prev=[0x34f, 0x363], succ=[]
    =================================
    0x37c_0x1: v37c_1 = PHI v358, v379
    0x382: v382(0x40) = CONST 
    0x384: v384 = MLOAD v382(0x40)
    0x387: v387 = SUB v37c_1, v384
    0x389: RETURN v384, v387

}

function balanceOf(address)() public {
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
    prev=[0x38a], succ=[0xa37]
    =================================
    0x396: v396(0x3c1) = CONST 
    0x399: v399(0x4) = CONST 
    0x39d: v39d = CALLDATALOAD v399(0x4)
    0x39e: v39e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b3: v3b3 = AND v39e(0xffffffffffffffffffffffffffffffffffffffff), v39d
    0x3b5: v3b5(0x20) = CONST 
    0x3b7: v3b7(0x24) = ADD v3b5(0x20), v399(0x4)
    0x3bd: v3bd(0xa37) = CONST 
    0x3c0: JUMP v3bd(0xa37)

    Begin block 0xa37
    prev=[0x395], succ=[0x3c1]
    =================================
    0xa38: va38(0x0) = CONST 
    0xa3a: va3a(0x4) = CONST 
    0xa3c: va3c(0x0) = CONST 
    0xa3f: va3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa54: va54 = AND va3f(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0xa55: va55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6a: va6a = AND va55(0xffffffffffffffffffffffffffffffffffffffff), va54
    0xa6c: MSTORE va3c(0x0), va6a
    0xa6d: va6d(0x20) = CONST 
    0xa6f: va6f(0x20) = ADD va6d(0x20), va3c(0x0)
    0xa72: MSTORE va6f(0x20), va3a(0x4)
    0xa73: va73(0x20) = CONST 
    0xa75: va75(0x40) = ADD va73(0x20), va6f(0x20)
    0xa76: va76(0x0) = CONST 
    0xa78: va78 = SHA3 va76(0x0), va75(0x40)
    0xa79: va79 = SLOAD va78
    0xa7f: JUMP v396(0x3c1)

    Begin block 0x3c1
    prev=[0xa37], succ=[]
    =================================
    0x3c2: v3c2(0x40) = CONST 
    0x3c4: v3c4 = MLOAD v3c2(0x40)
    0x3c8: MSTORE v3c4, va79
    0x3c9: v3c9(0x20) = CONST 
    0x3cb: v3cb = ADD v3c9(0x20), v3c4
    0x3cf: v3cf(0x40) = CONST 
    0x3d1: v3d1 = MLOAD v3cf(0x40)
    0x3d4: v3d4 = SUB v3cb, v3d1
    0x3d6: RETURN v3d1, v3d4

}

function etherProceeds()() public {
    Begin block 0x3d7
    prev=[], succ=[0x3de, 0x3e2]
    =================================
    0x3d8: v3d8 = CALLVALUE 
    0x3d9: v3d9 = ISZERO v3d8
    0x3da: v3da(0x3e2) = CONST 
    0x3dd: JUMPI v3da(0x3e2), v3d9

    Begin block 0x3de
    prev=[0x3d7], succ=[]
    =================================
    0x3de: v3de(0x0) = CONST 
    0x3e1: REVERT v3de(0x0), v3de(0x0)

    Begin block 0x3e2
    prev=[0x3d7], succ=[0x3ea]
    =================================
    0x3e3: v3e3(0x3ea) = CONST 
    0x3e6: v3e6(0xa80) = CONST 
    0x3e9: CALLPRIVATE v3e6(0xa80), v3e3(0x3ea)

    Begin block 0x3ea
    prev=[0x3e2], succ=[]
    =================================
    0x3eb: STOP 

}

function owner()() public {
    Begin block 0x3ec
    prev=[], succ=[0x3f3, 0x3f7]
    =================================
    0x3ed: v3ed = CALLVALUE 
    0x3ee: v3ee = ISZERO v3ed
    0x3ef: v3ef(0x3f7) = CONST 
    0x3f2: JUMPI v3ef(0x3f7), v3ee

    Begin block 0x3f3
    prev=[0x3ec], succ=[]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: REVERT v3f3(0x0), v3f3(0x0)

    Begin block 0x3f7
    prev=[0x3ec], succ=[0xb35]
    =================================
    0x3f8: v3f8(0x3ff) = CONST 
    0x3fb: v3fb(0xb35) = CONST 
    0x3fe: JUMP v3fb(0xb35)

    Begin block 0xb35
    prev=[0x3f7], succ=[0x3ff]
    =================================
    0xb36: vb36(0x1) = CONST 
    0xb38: vb38(0x0) = CONST 
    0xb3b: vb3b = SLOAD vb36(0x1)
    0xb3d: vb3d(0x100) = CONST 
    0xb40: vb40(0x1) = EXP vb3d(0x100), vb38(0x0)
    0xb42: vb42 = DIV vb3b, vb40(0x1)
    0xb43: vb43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb58: vb58 = AND vb43(0xffffffffffffffffffffffffffffffffffffffff), vb42
    0xb5a: JUMP v3f8(0x3ff)

    Begin block 0x3ff
    prev=[0xb35], succ=[]
    =================================
    0x400: v400(0x40) = CONST 
    0x402: v402 = MLOAD v400(0x40)
    0x405: v405(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41a: v41a = AND v405(0xffffffffffffffffffffffffffffffffffffffff), vb58
    0x41b: v41b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x430: v430 = AND v41b(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x432: MSTORE v402, v430
    0x433: v433(0x20) = CONST 
    0x435: v435 = ADD v433(0x20), v402
    0x439: v439(0x40) = CONST 
    0x43b: v43b = MLOAD v439(0x40)
    0x43e: v43e = SUB v435, v43b
    0x440: RETURN v43b, v43e

}

function symbol()() public {
    Begin block 0x441
    prev=[], succ=[0x448, 0x44c]
    =================================
    0x442: v442 = CALLVALUE 
    0x443: v443 = ISZERO v442
    0x444: v444(0x44c) = CONST 
    0x447: JUMPI v444(0x44c), v443

    Begin block 0x448
    prev=[0x441], succ=[]
    =================================
    0x448: v448(0x0) = CONST 
    0x44b: REVERT v448(0x0), v448(0x0)

    Begin block 0x44c
    prev=[0x441], succ=[0x454]
    =================================
    0x44d: v44d(0x454) = CONST 
    0x450: v450(0xb5b) = CONST 
    0x453: v453_0, v453_1 = CALLPRIVATE v450(0xb5b), v44d(0x454)

    Begin block 0x454
    prev=[0x44c], succ=[0x479]
    =================================
    0x455: v455(0x40) = CONST 
    0x457: v457 = MLOAD v455(0x40)
    0x45a: v45a(0x20) = CONST 
    0x45c: v45c = ADD v45a(0x20), v457
    0x45f: v45f = SUB v45c, v457
    0x461: MSTORE v457, v45f
    0x465: v465 = MLOAD v453_0
    0x467: MSTORE v45c, v465
    0x468: v468(0x20) = CONST 
    0x46a: v46a = ADD v468(0x20), v45c
    0x46e: v46e = MLOAD v453_0
    0x470: v470(0x20) = CONST 
    0x472: v472 = ADD v470(0x20), v453_0
    0x477: v477(0x0) = CONST 
    0x4812: v4812(0x479) = CONST 
    0x4832: JUMP v4812(0x479)

    Begin block 0x479
    prev=[0x454, 0x482], succ=[0x482, 0x494]
    =================================
    0x479_0x0: v479_0 = PHI v477(0x0), v48d
    0x47c: v47c = LT v479_0, v46e
    0x47d: v47d = ISZERO v47c
    0x47e: v47e(0x494) = CONST 
    0x481: JUMPI v47e(0x494), v47d

    Begin block 0x482
    prev=[0x479], succ=[0x479]
    =================================
    0x482_0x0: v482_0 = PHI v477(0x0), v48d
    0x484: v484 = ADD v472, v482_0
    0x485: v485 = MLOAD v484
    0x488: v488 = ADD v46a, v482_0
    0x489: MSTORE v488, v485
    0x48a: v48a(0x20) = CONST 
    0x48d: v48d = ADD v482_0, v48a(0x20)
    0x490: v490(0x479) = CONST 
    0x493: JUMP v490(0x479)

    Begin block 0x494
    prev=[0x479], succ=[0x4a8, 0x4c1]
    =================================
    0x49d: v49d = ADD v46e, v46a
    0x49f: v49f(0x1f) = CONST 
    0x4a1: v4a1 = AND v49f(0x1f), v46e
    0x4a3: v4a3 = ISZERO v4a1
    0x4a4: v4a4(0x4c1) = CONST 
    0x4a7: JUMPI v4a4(0x4c1), v4a3

    Begin block 0x4a8
    prev=[0x494], succ=[0x4c1]
    =================================
    0x4aa: v4aa = SUB v49d, v4a1
    0x4ac: v4ac = MLOAD v4aa
    0x4ad: v4ad(0x1) = CONST 
    0x4b0: v4b0(0x20) = CONST 
    0x4b2: v4b2 = SUB v4b0(0x20), v4a1
    0x4b3: v4b3(0x100) = CONST 
    0x4b6: v4b6 = EXP v4b3(0x100), v4b2
    0x4b7: v4b7 = SUB v4b6, v4ad(0x1)
    0x4b8: v4b8 = NOT v4b7
    0x4b9: v4b9 = AND v4b8, v4ac
    0x4bb: MSTORE v4aa, v4b9
    0x4bc: v4bc(0x20) = CONST 
    0x4be: v4be = ADD v4bc(0x20), v4aa
    0x5212: v5212(0x4c1) = CONST 
    0x5232: JUMP v5212(0x4c1)

    Begin block 0x4c1
    prev=[0x494, 0x4a8], succ=[]
    =================================
    0x4c1_0x1: v4c1_1 = PHI v49d, v4be
    0x4c7: v4c7(0x40) = CONST 
    0x4c9: v4c9 = MLOAD v4c7(0x40)
    0x4cc: v4cc = SUB v4c1_1, v4c9
    0x4ce: RETURN v4c9, v4cc

}

function transfer(address,uint256)() public {
    Begin block 0x4cf
    prev=[], succ=[0x4d6, 0x4da]
    =================================
    0x4d0: v4d0 = CALLVALUE 
    0x4d1: v4d1 = ISZERO v4d0
    0x4d2: v4d2(0x4da) = CONST 
    0x4d5: JUMPI v4d2(0x4da), v4d1

    Begin block 0x4d6
    prev=[0x4cf], succ=[]
    =================================
    0x4d6: v4d6(0x0) = CONST 
    0x4d9: REVERT v4d6(0x0), v4d6(0x0)

    Begin block 0x4da
    prev=[0x4cf], succ=[0xbf9]
    =================================
    0x4db: v4db(0x50f) = CONST 
    0x4de: v4de(0x4) = CONST 
    0x4e2: v4e2 = CALLDATALOAD v4de(0x4)
    0x4e3: v4e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f8: v4f8 = AND v4e3(0xffffffffffffffffffffffffffffffffffffffff), v4e2
    0x4fa: v4fa(0x20) = CONST 
    0x4fc: v4fc(0x24) = ADD v4fa(0x20), v4de(0x4)
    0x501: v501 = CALLDATALOAD v4fc(0x24)
    0x503: v503(0x20) = CONST 
    0x505: v505(0x44) = ADD v503(0x20), v4fc(0x24)
    0x50b: v50b(0xbf9) = CONST 
    0x50e: JUMP v50b(0xbf9)

    Begin block 0xbf9
    prev=[0x4da], succ=[0xc32, 0xc36]
    =================================
    0xbfa: vbfa(0x0) = CONST 
    0xbfd: vbfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc12: vc12(0x0) = AND vbfd(0xffffffffffffffffffffffffffffffffffffffff), vbfa(0x0)
    0xc14: vc14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc29: vc29 = AND vc14(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0xc2a: vc2a = EQ vc29, vc12(0x0)
    0xc2b: vc2b = ISZERO vc2a
    0xc2c: vc2c = ISZERO vc2b
    0xc2d: vc2d = ISZERO vc2c
    0xc2e: vc2e(0xc36) = CONST 
    0xc31: JUMPI vc2e(0xc36), vc2d

    Begin block 0xc32
    prev=[0xbf9], succ=[]
    =================================
    0xc32: vc32(0x0) = CONST 
    0xc35: REVERT vc32(0x0), vc32(0x0)

    Begin block 0xc36
    prev=[0xbf9], succ=[0xc88]
    =================================
    0xc37: vc37(0xc88) = CONST 
    0xc3b: vc3b(0x4) = CONST 
    0xc3d: vc3d(0x0) = CONST 
    0xc3f: vc3f = CALLER 
    0xc40: vc40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc55: vc55 = AND vc40(0xffffffffffffffffffffffffffffffffffffffff), vc3f
    0xc56: vc56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6b: vc6b = AND vc56(0xffffffffffffffffffffffffffffffffffffffff), vc55
    0xc6d: MSTORE vc3d(0x0), vc6b
    0xc6e: vc6e(0x20) = CONST 
    0xc70: vc70(0x20) = ADD vc6e(0x20), vc3d(0x0)
    0xc73: MSTORE vc70(0x20), vc3b(0x4)
    0xc74: vc74(0x20) = CONST 
    0xc76: vc76(0x40) = ADD vc74(0x20), vc70(0x20)
    0xc77: vc77(0x0) = CONST 
    0xc79: vc79 = SHA3 vc77(0x0), vc76(0x40)
    0xc7a: vc7a = SLOAD vc79
    0xc7b: vc7b(0xfae) = CONST 
    0xc81: vc81(0xffffffff) = CONST 
    0xc86: vc86(0xfae) = AND vc81(0xffffffff), vc7b(0xfae)
    0xc87: vc87_0 = CALLPRIVATE vc86(0xfae), v501, vc7a, vc37(0xc88)

    Begin block 0xc88
    prev=[0xc36], succ=[0xd1d]
    =================================
    0xc89: vc89(0x4) = CONST 
    0xc8b: vc8b(0x0) = CONST 
    0xc8d: vc8d = CALLER 
    0xc8e: vc8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca3: vca3 = AND vc8e(0xffffffffffffffffffffffffffffffffffffffff), vc8d
    0xca4: vca4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb9: vcb9 = AND vca4(0xffffffffffffffffffffffffffffffffffffffff), vca3
    0xcbb: MSTORE vc8b(0x0), vcb9
    0xcbc: vcbc(0x20) = CONST 
    0xcbe: vcbe(0x20) = ADD vcbc(0x20), vc8b(0x0)
    0xcc1: MSTORE vcbe(0x20), vc89(0x4)
    0xcc2: vcc2(0x20) = CONST 
    0xcc4: vcc4(0x40) = ADD vcc2(0x20), vcbe(0x20)
    0xcc5: vcc5(0x0) = CONST 
    0xcc7: vcc7 = SHA3 vcc5(0x0), vcc4(0x40)
    0xcca: SSTORE vcc7, vc87_0
    0xccc: vccc(0xd1d) = CONST 
    0xcd0: vcd0(0x4) = CONST 
    0xcd2: vcd2(0x0) = CONST 
    0xcd5: vcd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcea: vcea = AND vcd5(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0xceb: vceb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd00: vd00 = AND vceb(0xffffffffffffffffffffffffffffffffffffffff), vcea
    0xd02: MSTORE vcd2(0x0), vd00
    0xd03: vd03(0x20) = CONST 
    0xd05: vd05(0x20) = ADD vd03(0x20), vcd2(0x0)
    0xd08: MSTORE vd05(0x20), vcd0(0x4)
    0xd09: vd09(0x20) = CONST 
    0xd0b: vd0b(0x40) = ADD vd09(0x20), vd05(0x20)
    0xd0c: vd0c(0x0) = CONST 
    0xd0e: vd0e = SHA3 vd0c(0x0), vd0b(0x40)
    0xd0f: vd0f = SLOAD vd0e
    0xd10: vd10(0xfc7) = CONST 
    0xd16: vd16(0xffffffff) = CONST 
    0xd1b: vd1b(0xfc7) = AND vd16(0xffffffff), vd10(0xfc7)
    0xd1c: vd1c_0 = CALLPRIVATE vd1b(0xfc7), v501, vd0f, vccc(0xd1d)

    Begin block 0xd1d
    prev=[0xc88], succ=[0x50f]
    =================================
    0xd1e: vd1e(0x4) = CONST 
    0xd20: vd20(0x0) = CONST 
    0xd23: vd23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd38: vd38 = AND vd23(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0xd39: vd39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4e: vd4e = AND vd39(0xffffffffffffffffffffffffffffffffffffffff), vd38
    0xd50: MSTORE vd20(0x0), vd4e
    0xd51: vd51(0x20) = CONST 
    0xd53: vd53(0x20) = ADD vd51(0x20), vd20(0x0)
    0xd56: MSTORE vd53(0x20), vd1e(0x4)
    0xd57: vd57(0x20) = CONST 
    0xd59: vd59(0x40) = ADD vd57(0x20), vd53(0x20)
    0xd5a: vd5a(0x0) = CONST 
    0xd5c: vd5c = SHA3 vd5a(0x0), vd59(0x40)
    0xd5f: SSTORE vd5c, vd1c_0
    0xd62: vd62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd77: vd77 = AND vd62(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0xd78: vd78 = CALLER 
    0xd79: vd79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8e: vd8e = AND vd79(0xffffffffffffffffffffffffffffffffffffffff), vd78
    0xd8f: vd8f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xdb1: vdb1(0x40) = CONST 
    0xdb3: vdb3 = MLOAD vdb1(0x40)
    0xdb7: MSTORE vdb3, v501
    0xdb8: vdb8(0x20) = CONST 
    0xdba: vdba = ADD vdb8(0x20), vdb3
    0xdbe: vdbe(0x40) = CONST 
    0xdc0: vdc0 = MLOAD vdbe(0x40)
    0xdc3: vdc3 = SUB vdba, vdc0
    0xdc5: LOG3 vdc0, vdc3, vd8f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd8e, vd77
    0xdc6: vdc6(0x1) = CONST 
    0xdce: JUMP v4db(0x50f)

    Begin block 0x50f
    prev=[0xd1d], succ=[]
    =================================
    0x510: v510(0x40) = CONST 
    0x512: v512 = MLOAD v510(0x40)
    0x515: v515 = ISZERO vdc6(0x1)
    0x516: v516 = ISZERO v515
    0x517: v517 = ISZERO v516
    0x518: v518 = ISZERO v517
    0x51a: MSTORE v512, v518
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d = ADD v51b(0x20), v512
    0x521: v521(0x40) = CONST 
    0x523: v523 = MLOAD v521(0x40)
    0x526: v526 = SUB v51d, v523
    0x528: RETURN v523, v526

}

function allowance(address,address)() public {
    Begin block 0x529
    prev=[], succ=[0x530, 0x534]
    =================================
    0x52a: v52a = CALLVALUE 
    0x52b: v52b = ISZERO v52a
    0x52c: v52c(0x534) = CONST 
    0x52f: JUMPI v52c(0x534), v52b

    Begin block 0x530
    prev=[0x529], succ=[]
    =================================
    0x530: v530(0x0) = CONST 
    0x533: REVERT v530(0x0), v530(0x0)

    Begin block 0x534
    prev=[0x529], succ=[0xdcf]
    =================================
    0x535: v535(0x57f) = CONST 
    0x538: v538(0x4) = CONST 
    0x53c: v53c = CALLDATALOAD v538(0x4)
    0x53d: v53d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x552: v552 = AND v53d(0xffffffffffffffffffffffffffffffffffffffff), v53c
    0x554: v554(0x20) = CONST 
    0x556: v556(0x24) = ADD v554(0x20), v538(0x4)
    0x55b: v55b = CALLDATALOAD v556(0x24)
    0x55c: v55c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x571: v571 = AND v55c(0xffffffffffffffffffffffffffffffffffffffff), v55b
    0x573: v573(0x20) = CONST 
    0x575: v575(0x44) = ADD v573(0x20), v556(0x24)
    0x57b: v57b(0xdcf) = CONST 
    0x57e: JUMP v57b(0xdcf)

    Begin block 0xdcf
    prev=[0x534], succ=[0x57f]
    =================================
    0xdd0: vdd0(0x0) = CONST 
    0xdd2: vdd2(0x5) = CONST 
    0xdd4: vdd4(0x0) = CONST 
    0xdd7: vdd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdec: vdec = AND vdd7(0xffffffffffffffffffffffffffffffffffffffff), v552
    0xded: vded(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe02: ve02 = AND vded(0xffffffffffffffffffffffffffffffffffffffff), vdec
    0xe04: MSTORE vdd4(0x0), ve02
    0xe05: ve05(0x20) = CONST 
    0xe07: ve07(0x20) = ADD ve05(0x20), vdd4(0x0)
    0xe0a: MSTORE ve07(0x20), vdd2(0x5)
    0xe0b: ve0b(0x20) = CONST 
    0xe0d: ve0d(0x40) = ADD ve0b(0x20), ve07(0x20)
    0xe0e: ve0e(0x0) = CONST 
    0xe10: ve10 = SHA3 ve0e(0x0), ve0d(0x40)
    0xe11: ve11(0x0) = CONST 
    0xe14: ve14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe29: ve29 = AND ve14(0xffffffffffffffffffffffffffffffffffffffff), v571
    0xe2a: ve2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3f: ve3f = AND ve2a(0xffffffffffffffffffffffffffffffffffffffff), ve29
    0xe41: MSTORE ve11(0x0), ve3f
    0xe42: ve42(0x20) = CONST 
    0xe44: ve44(0x20) = ADD ve42(0x20), ve11(0x0)
    0xe47: MSTORE ve44(0x20), ve10
    0xe48: ve48(0x20) = CONST 
    0xe4a: ve4a(0x40) = ADD ve48(0x20), ve44(0x20)
    0xe4b: ve4b(0x0) = CONST 
    0xe4d: ve4d = SHA3 ve4b(0x0), ve4a(0x40)
    0xe4e: ve4e = SLOAD ve4d
    0xe55: JUMP v535(0x57f)

    Begin block 0x57f
    prev=[0xdcf], succ=[]
    =================================
    0x580: v580(0x40) = CONST 
    0x582: v582 = MLOAD v580(0x40)
    0x586: MSTORE v582, ve4e
    0x587: v587(0x20) = CONST 
    0x589: v589 = ADD v587(0x20), v582
    0x58d: v58d(0x40) = CONST 
    0x58f: v58f = MLOAD v58d(0x40)
    0x592: v592 = SUB v589, v58f
    0x594: RETURN v58f, v592

}

function transferOwnership(address)() public {
    Begin block 0x595
    prev=[], succ=[0x59c, 0x5a0]
    =================================
    0x596: v596 = CALLVALUE 
    0x597: v597 = ISZERO v596
    0x598: v598(0x5a0) = CONST 
    0x59b: JUMPI v598(0x5a0), v597

    Begin block 0x59c
    prev=[0x595], succ=[]
    =================================
    0x59c: v59c(0x0) = CONST 
    0x59f: REVERT v59c(0x0), v59c(0x0)

    Begin block 0x5a0
    prev=[0x595], succ=[0xe56]
    =================================
    0x5a1: v5a1(0x5cc) = CONST 
    0x5a4: v5a4(0x4) = CONST 
    0x5a8: v5a8 = CALLDATALOAD v5a4(0x4)
    0x5a9: v5a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5be: v5be = AND v5a9(0xffffffffffffffffffffffffffffffffffffffff), v5a8
    0x5c0: v5c0(0x20) = CONST 
    0x5c2: v5c2(0x24) = ADD v5c0(0x20), v5a4(0x4)
    0x5c8: v5c8(0xe56) = CONST 
    0x5cb: JUMP v5c8(0xe56)

    Begin block 0xe56
    prev=[0x5a0], succ=[0xeae, 0xeb2]
    =================================
    0xe57: ve57(0x1) = CONST 
    0xe59: ve59(0x0) = CONST 
    0xe5c: ve5c = SLOAD ve57(0x1)
    0xe5e: ve5e(0x100) = CONST 
    0xe61: ve61(0x1) = EXP ve5e(0x100), ve59(0x0)
    0xe63: ve63 = DIV ve5c, ve61(0x1)
    0xe64: ve64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe79: ve79 = AND ve64(0xffffffffffffffffffffffffffffffffffffffff), ve63
    0xe7a: ve7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8f: ve8f = AND ve7a(0xffffffffffffffffffffffffffffffffffffffff), ve79
    0xe90: ve90 = CALLER 
    0xe91: ve91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea6: vea6 = AND ve91(0xffffffffffffffffffffffffffffffffffffffff), ve90
    0xea7: vea7 = EQ vea6, ve8f
    0xea8: vea8 = ISZERO vea7
    0xea9: vea9 = ISZERO vea8
    0xeaa: veaa(0xeb2) = CONST 
    0xead: JUMPI veaa(0xeb2), vea9

    Begin block 0xeae
    prev=[0xe56], succ=[]
    =================================
    0xeae: veae(0x0) = CONST 
    0xeb1: REVERT veae(0x0), veae(0x0)

    Begin block 0xeb2
    prev=[0xe56], succ=[0xeea, 0xeee]
    =================================
    0xeb3: veb3(0x0) = CONST 
    0xeb5: veb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeca: veca(0x0) = AND veb5(0xffffffffffffffffffffffffffffffffffffffff), veb3(0x0)
    0xecc: vecc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee1: vee1 = AND vecc(0xffffffffffffffffffffffffffffffffffffffff), v5be
    0xee2: vee2 = EQ vee1, veca(0x0)
    0xee3: vee3 = ISZERO vee2
    0xee4: vee4 = ISZERO vee3
    0xee5: vee5 = ISZERO vee4
    0xee6: vee6(0xeee) = CONST 
    0xee9: JUMPI vee6(0xeee), vee5

    Begin block 0xeea
    prev=[0xeb2], succ=[]
    =================================
    0xeea: veea(0x0) = CONST 
    0xeed: REVERT veea(0x0), veea(0x0)

    Begin block 0xeee
    prev=[0xeb2], succ=[0x5cc]
    =================================
    0xef0: vef0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf05: vf05 = AND vef0(0xffffffffffffffffffffffffffffffffffffffff), v5be
    0xf06: vf06(0x1) = CONST 
    0xf08: vf08(0x0) = CONST 
    0xf0b: vf0b = SLOAD vf06(0x1)
    0xf0d: vf0d(0x100) = CONST 
    0xf10: vf10(0x1) = EXP vf0d(0x100), vf08(0x0)
    0xf12: vf12 = DIV vf0b, vf10(0x1)
    0xf13: vf13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf28: vf28 = AND vf13(0xffffffffffffffffffffffffffffffffffffffff), vf12
    0xf29: vf29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3e: vf3e = AND vf29(0xffffffffffffffffffffffffffffffffffffffff), vf28
    0xf3f: vf3f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xf60: vf60(0x40) = CONST 
    0xf62: vf62 = MLOAD vf60(0x40)
    0xf63: vf63(0x40) = CONST 
    0xf65: vf65 = MLOAD vf63(0x40)
    0xf68: vf68 = SUB vf62, vf65
    0xf6a: LOG3 vf65, vf68, vf3f(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vf3e, vf05
    0xf6c: vf6c(0x1) = CONST 
    0xf6e: vf6e(0x0) = CONST 
    0xf70: vf70(0x100) = CONST 
    0xf73: vf73(0x1) = EXP vf70(0x100), vf6e(0x0)
    0xf75: vf75 = SLOAD vf6c(0x1)
    0xf77: vf77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8c: vf8c(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf77(0xffffffffffffffffffffffffffffffffffffffff), vf73(0x1)
    0xf8d: vf8d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf8c(0xffffffffffffffffffffffffffffffffffffffff)
    0xf8e: vf8e = AND vf8d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf75
    0xf91: vf91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa6: vfa6 = AND vf91(0xffffffffffffffffffffffffffffffffffffffff), v5be
    0xfa7: vfa7 = MUL vfa6, vf73(0x1)
    0xfa8: vfa8 = OR vfa7, vf8e
    0xfaa: SSTORE vf6c(0x1), vfa8
    0xfad: JUMP v5a1(0x5cc)

    Begin block 0x5cc
    prev=[0xeee], succ=[]
    =================================
    0x5cd: STOP 

}

function 0xa80(va80arg0) private {
    Begin block 0xa80
    prev=[], succ=[0xad8, 0xadc]
    =================================
    0xa81: va81(0x1) = CONST 
    0xa83: va83(0x0) = CONST 
    0xa86: va86 = SLOAD va81(0x1)
    0xa88: va88(0x100) = CONST 
    0xa8b: va8b(0x1) = EXP va88(0x100), va83(0x0)
    0xa8d: va8d = DIV va86, va8b(0x1)
    0xa8e: va8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa3: vaa3 = AND va8e(0xffffffffffffffffffffffffffffffffffffffff), va8d
    0xaa4: vaa4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab9: vab9 = AND vaa4(0xffffffffffffffffffffffffffffffffffffffff), vaa3
    0xaba: vaba = CALLER 
    0xabb: vabb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad0: vad0 = AND vabb(0xffffffffffffffffffffffffffffffffffffffff), vaba
    0xad1: vad1 = EQ vad0, vab9
    0xad2: vad2 = ISZERO vad1
    0xad3: vad3 = ISZERO vad2
    0xad4: vad4(0xadc) = CONST 
    0xad7: JUMPI vad4(0xadc), vad3

    Begin block 0xad8
    prev=[0xa80], succ=[]
    =================================
    0xad8: vad8(0x0) = CONST 
    0xadb: REVERT vad8(0x0), vad8(0x0)

    Begin block 0xadc
    prev=[0xa80], succ=[0xb2f, 0xb33]
    =================================
    0xadd: vadd = CALLER 
    0xade: vade(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf3: vaf3 = AND vade(0xffffffffffffffffffffffffffffffffffffffff), vadd
    0xaf4: vaf4(0x8fc) = CONST 
    0xaf7: vaf7 = ADDRESS 
    0xaf8: vaf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0d: vb0d = AND vaf8(0xffffffffffffffffffffffffffffffffffffffff), vaf7
    0xb0e: vb0e = BALANCE vb0d
    0xb11: vb11 = ISZERO vb0e
    0xb12: vb12 = MUL vb11, vaf4(0x8fc)
    0xb14: vb14(0x40) = CONST 
    0xb16: vb16 = MLOAD vb14(0x40)
    0xb17: vb17(0x0) = CONST 
    0xb19: vb19(0x40) = CONST 
    0xb1b: vb1b = MLOAD vb19(0x40)
    0xb1e: vb1e = SUB vb16, vb1b
    0xb23: vb23 = CALL vb12, vaf3, vb0e, vb1b, vb1e, vb1b, vb17(0x0)
    0xb29: vb29 = ISZERO vb23
    0xb2a: vb2a = ISZERO vb29
    0xb2b: vb2b(0xb33) = CONST 
    0xb2e: JUMPI vb2b(0xb33), vb2a

    Begin block 0xb2f
    prev=[0xadc], succ=[]
    =================================
    0xb2f: vb2f(0x0) = CONST 
    0xb32: REVERT vb2f(0x0), vb2f(0x0)

    Begin block 0xb33
    prev=[0xadc], succ=[]
    =================================
    0xb34: RETURNPRIVATE va80arg0

}

function 0xb5b(vb5barg0) private {
    Begin block 0xb5b
    prev=[], succ=[0xbab, 0xcc84]
    =================================
    0xb5c: vb5c(0x2) = CONST 
    0xb5f: vb5f = SLOAD vb5c(0x2)
    0xb60: vb60(0x1) = CONST 
    0xb63: vb63(0x1) = CONST 
    0xb65: vb65 = AND vb63(0x1), vb5f
    0xb66: vb66 = ISZERO vb65
    0xb67: vb67(0x100) = CONST 
    0xb6a: vb6a = MUL vb67(0x100), vb66
    0xb6b: vb6b = SUB vb6a, vb60(0x1)
    0xb6c: vb6c = AND vb6b, vb5f
    0xb6d: vb6d(0x2) = CONST 
    0xb70: vb70 = DIV vb6c, vb6d(0x2)
    0xb72: vb72(0x1f) = CONST 
    0xb74: vb74 = ADD vb72(0x1f), vb70
    0xb75: vb75(0x20) = CONST 
    0xb79: vb79 = DIV vb74, vb75(0x20)
    0xb7a: vb7a = MUL vb79, vb75(0x20)
    0xb7b: vb7b(0x20) = CONST 
    0xb7d: vb7d = ADD vb7b(0x20), vb7a
    0xb7e: vb7e(0x40) = CONST 
    0xb80: vb80 = MLOAD vb7e(0x40)
    0xb83: vb83 = ADD vb80, vb7d
    0xb84: vb84(0x40) = CONST 
    0xb86: MSTORE vb84(0x40), vb83
    0xb8d: MSTORE vb80, vb70
    0xb8e: vb8e(0x20) = CONST 
    0xb90: vb90 = ADD vb8e(0x20), vb80
    0xb93: vb93 = SLOAD vb5c(0x2)
    0xb94: vb94(0x1) = CONST 
    0xb97: vb97(0x1) = CONST 
    0xb99: vb99 = AND vb97(0x1), vb93
    0xb9a: vb9a = ISZERO vb99
    0xb9b: vb9b(0x100) = CONST 
    0xb9e: vb9e = MUL vb9b(0x100), vb9a
    0xb9f: vb9f = SUB vb9e, vb94(0x1)
    0xba0: vba0 = AND vb9f, vb93
    0xba1: vba1(0x2) = CONST 
    0xba4: vba4 = DIV vba0, vba1(0x2)
    0xba6: vba6 = ISZERO vba4
    0xba7: vba7(0xcc84) = CONST 
    0xbaa: JUMPI vba7(0xcc84), vba6

    Begin block 0xbab
    prev=[0xb5b], succ=[0xbb3, 0xbc6]
    =================================
    0xbac: vbac(0x1f) = CONST 
    0xbae: vbae = LT vbac(0x1f), vba4
    0xbaf: vbaf(0xbc6) = CONST 
    0xbb2: JUMPI vbaf(0xbc6), vbae

    Begin block 0xbb3
    prev=[0xbab], succ=[0xccab]
    =================================
    0xbb3: vbb3(0x100) = CONST 
    0xbb8: vbb8 = SLOAD vb5c(0x2)
    0xbb9: vbb9 = DIV vbb8, vbb3(0x100)
    0xbba: vbba = MUL vbb9, vbb3(0x100)
    0xbbc: MSTORE vb90, vbba
    0xbbe: vbbe(0x20) = CONST 
    0xbc0: vbc0 = ADD vbbe(0x20), vb90
    0xbc2: vbc2(0xccab) = CONST 
    0xbc5: JUMP vbc2(0xccab)

    Begin block 0xccab
    prev=[0xbb3], succ=[]
    =================================
    0xccb2: RETURNPRIVATE vb5barg0, vb80, vb5barg0

    Begin block 0xbc6
    prev=[0xbab], succ=[0xbd4]
    =================================
    0xbc8: vbc8 = ADD vb90, vba4
    0xbcb: vbcb(0x0) = CONST 
    0xbcd: MSTORE vbcb(0x0), vb5c(0x2)
    0xbce: vbce(0x20) = CONST 
    0xbd0: vbd0(0x0) = CONST 
    0xbd2: vbd2 = SHA3 vbd0(0x0), vbce(0x20)
    0x5c12: v5c12(0xbd4) = CONST 
    0x5c32: JUMP v5c12(0xbd4)

    Begin block 0xbd4
    prev=[0xbc6, 0xbd4], succ=[0xbd4, 0xbe8]
    =================================
    0xbd4_0x0: vbd4_0 = PHI vb90, vbe0
    0xbd4_0x1: vbd4_1 = PHI vbd2, vbdc
    0xbd6: vbd6 = SLOAD vbd4_1
    0xbd8: MSTORE vbd4_0, vbd6
    0xbda: vbda(0x1) = CONST 
    0xbdc: vbdc = ADD vbda(0x1), vbd4_1
    0xbde: vbde(0x20) = CONST 
    0xbe0: vbe0 = ADD vbde(0x20), vbd4_0
    0xbe3: vbe3 = GT vbc8, vbe0
    0xbe4: vbe4(0xbd4) = CONST 
    0xbe7: JUMPI vbe4(0xbd4), vbe3

    Begin block 0xbe8
    prev=[0xbd4], succ=[0xccd2]
    =================================
    0xbea: vbea = SUB vbe0, vbc8
    0xbeb: vbeb(0x1f) = CONST 
    0xbed: vbed = AND vbeb(0x1f), vbea
    0xbef: vbef = ADD vbc8, vbed
    0x6612: v6612(0xccd2) = CONST 
    0x6632: JUMP v6612(0xccd2)

    Begin block 0xccd2
    prev=[0xbe8], succ=[]
    =================================
    0xccd9: RETURNPRIVATE vb5barg0, vb80, vb5barg0

    Begin block 0xcc84
    prev=[0xb5b], succ=[]
    =================================
    0xcc8b: RETURNPRIVATE vb5barg0, vb80, vb5barg0

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[]
    =================================
    0xd1: vd1 = CALLER 
    0xd2: vd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7: ve7 = AND vd2(0xffffffffffffffffffffffffffffffffffffffff), vd1
    0xe8: ve8(0x59cbf1251d8592510b5a3df66c42ab0664604d319dcd3202a097a04a1cfbda08) = CONST 
    0x109: v109 = CALLVALUE 
    0x10a: v10a(0x40) = CONST 
    0x10c: v10c = MLOAD v10a(0x40)
    0x110: MSTORE v10c, v109
    0x111: v111(0x20) = CONST 
    0x113: v113 = ADD v111(0x20), v10c
    0x117: v117(0x40) = CONST 
    0x119: v119 = MLOAD v117(0x40)
    0x11c: v11c = SUB v113, v119
    0x11e: LOG2 v119, v11c, ve8(0x59cbf1251d8592510b5a3df66c42ab0664604d319dcd3202a097a04a1cfbda08), ve7
    0x11f: STOP 

}

function 0xfae(vfaearg0, vfaearg1, vfaearg2) private {
    Begin block 0xfae
    prev=[], succ=[0xfbb, 0xfbc]
    =================================
    0xfaf: vfaf(0x0) = CONST 
    0xfb3: vfb3 = GT vfaearg0, vfaearg1
    0xfb4: vfb4 = ISZERO vfb3
    0xfb5: vfb5 = ISZERO vfb4
    0xfb6: vfb6 = ISZERO vfb5
    0xfb7: vfb7(0xfbc) = CONST 
    0xfba: JUMPI vfb7(0xfbc), vfb6

    Begin block 0xfbb
    prev=[0xfae], succ=[]
    =================================
    0xfbb: THROW 

    Begin block 0xfbc
    prev=[0xfae], succ=[]
    =================================
    0xfbf: vfbf = SUB vfaearg1, vfaearg0
    0xfc6: RETURNPRIVATE vfaearg2, vfbf

}

function 0xfc7(vfc7arg0, vfc7arg1, vfc7arg2) private {
    Begin block 0xfc7
    prev=[], succ=[0xfda, 0xfdb]
    =================================
    0xfc8: vfc8(0x0) = CONST 
    0xfcd: vfcd = ADD vfc7arg1, vfc7arg0
    0xfd2: vfd2 = LT vfcd, vfc7arg1
    0xfd3: vfd3 = ISZERO vfd2
    0xfd4: vfd4 = ISZERO vfd3
    0xfd5: vfd5 = ISZERO vfd4
    0xfd6: vfd6(0xfdb) = CONST 
    0xfd9: JUMPI vfd6(0xfdb), vfd5

    Begin block 0xfda
    prev=[0xfc7], succ=[]
    =================================
    0xfda: THROW 

    Begin block 0xfdb
    prev=[0xfc7], succ=[]
    =================================
    0xfe4: RETURNPRIVATE vfc7arg2, vfcd

}

