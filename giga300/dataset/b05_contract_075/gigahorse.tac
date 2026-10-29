// ---- Gigahorse recovered facts ----
// Contract: b05_contract_075
// Public functions (24):
//   Supplies()  [0x1ad48bce]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   currentSupply()  [0x771282f6]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freezeAccount(address)  [0xf26c159f]
//   frozenAccount(address)  [0xb414d4b6]
//   mintToken(address,uint256)  [0x79c65068]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unfreezeAccount(address)  [0x788649ea]
//   unpause()  [0x3f4ba83a]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (9):
//   burn(uint256) guarded by 0x6
//   burnFrom(address,uint256) guarded by 0x7
//   freezeAccount(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   mintToken(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   pause() guarded by stor0x0_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0x7
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   unfreezeAccount(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   unpause() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x35b78]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x26b78: v26b78(0x35b78) = CONST 
    0x26b98: JUMPI v26b78(0x35b78), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x36578]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x27578: v27578(0x36578) = CONST 
    0x27598: JUMPI v27578(0x36578), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x36f78]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x27f78: v27f78(0x36f78) = CONST 
    0x27f98: JUMPI v27f78(0x36f78), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x37978]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x28978: v28978(0x37978) = CONST 
    0x28998: JUMPI v28978(0x37978), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x38378]
    =================================
    0x58: v58(0x1ad48bce) = CONST 
    0x5d: v5d = EQ v58(0x1ad48bce), v35
    0x29378: v29378(0x38378) = CONST 
    0x29398: JUMPI v29378(0x38378), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x38d78]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x29d78: v29d78(0x38d78) = CONST 
    0x29d98: JUMPI v29d78(0x38d78), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x39778]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x2a778: v2a778(0x39778) = CONST 
    0x2a798: JUMPI v2a778(0x39778), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x3a178]
    =================================
    0x79: v79(0x3f4ba83a) = CONST 
    0x7e: v7e = EQ v79(0x3f4ba83a), v35
    0x2b178: v2b178(0x3a178) = CONST 
    0x2b198: JUMPI v2b178(0x3a178), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x3ab78]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x2bb78: v2bb78(0x3ab78) = CONST 
    0x2bb98: JUMPI v2bb78(0x3ab78), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x3b578]
    =================================
    0x8f: v8f(0x5c975abb) = CONST 
    0x94: v94 = EQ v8f(0x5c975abb), v35
    0x2c578: v2c578(0x3b578) = CONST 
    0x2c598: JUMPI v2c578(0x3b578), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x3bf78]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x2cf78: v2cf78(0x3bf78) = CONST 
    0x2cf98: JUMPI v2cf78(0x3bf78), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x3c978]
    =================================
    0xa5: va5(0x771282f6) = CONST 
    0xaa: vaa = EQ va5(0x771282f6), v35
    0x2d978: v2d978(0x3c978) = CONST 
    0x2d998: JUMPI v2d978(0x3c978), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x3d378]
    =================================
    0xb0: vb0(0x788649ea) = CONST 
    0xb5: vb5 = EQ vb0(0x788649ea), v35
    0x2e378: v2e378(0x3d378) = CONST 
    0x2e398: JUMPI v2e378(0x3d378), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x3dd78]
    =================================
    0xbb: vbb(0x79c65068) = CONST 
    0xc0: vc0 = EQ vbb(0x79c65068), v35
    0x2ed78: v2ed78(0x3dd78) = CONST 
    0x2ed98: JUMPI v2ed78(0x3dd78), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3e778]
    =================================
    0xc6: vc6(0x79cc6790) = CONST 
    0xcb: vcb = EQ vc6(0x79cc6790), v35
    0x2f778: v2f778(0x3e778) = CONST 
    0x2f798: JUMPI v2f778(0x3e778), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3f178]
    =================================
    0xd1: vd1(0x8456cb59) = CONST 
    0xd6: vd6 = EQ vd1(0x8456cb59), v35
    0x30178: v30178(0x3f178) = CONST 
    0x30198: JUMPI v30178(0x3f178), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x3fb78]
    =================================
    0xdc: vdc(0x8da5cb5b) = CONST 
    0xe1: ve1 = EQ vdc(0x8da5cb5b), v35
    0x30b78: v30b78(0x3fb78) = CONST 
    0x30b98: JUMPI v30b78(0x3fb78), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x40578]
    =================================
    0xe7: ve7(0x95d89b41) = CONST 
    0xec: vec = EQ ve7(0x95d89b41), v35
    0x31578: v31578(0x40578) = CONST 
    0x31598: JUMPI v31578(0x40578), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x40f78]
    =================================
    0xf2: vf2(0xa9059cbb) = CONST 
    0xf7: vf7 = EQ vf2(0xa9059cbb), v35
    0x31f78: v31f78(0x40f78) = CONST 
    0x31f98: JUMPI v31f78(0x40f78), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x41978]
    =================================
    0xfd: vfd(0xb414d4b6) = CONST 
    0x102: v102 = EQ vfd(0xb414d4b6), v35
    0x32978: v32978(0x41978) = CONST 
    0x32998: JUMPI v32978(0x41978), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x42378]
    =================================
    0x108: v108(0xcae9ca51) = CONST 
    0x10d: v10d = EQ v108(0xcae9ca51), v35
    0x33378: v33378(0x42378) = CONST 
    0x33398: JUMPI v33378(0x42378), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x42d78]
    =================================
    0x113: v113(0xdd62ed3e) = CONST 
    0x118: v118 = EQ v113(0xdd62ed3e), v35
    0x33d78: v33d78(0x42d78) = CONST 
    0x33d98: JUMPI v33d78(0x42d78), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x43778]
    =================================
    0x11e: v11e(0xf26c159f) = CONST 
    0x123: v123 = EQ v11e(0xf26c159f), v35
    0x34778: v34778(0x43778) = CONST 
    0x34798: JUMPI v34778(0x43778), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x35b78, 0x44178]
    =================================
    0x129: v129(0xf2fde38b) = CONST 
    0x12e: v12e = EQ v129(0xf2fde38b), v35
    0x35178: v35178(0x44178) = CONST 
    0x35198: JUMPI v35178(0x44178), v12e

    Begin block 0x35b78
    prev=[0x0, 0x128], succ=[]
    =================================
    0x35b98: v35b98(0x133) = CONST 
    0x35bb8: CALLPRIVATE v35b98(0x133)

    Begin block 0x44178
    prev=[0x128], succ=[]
    =================================
    0x44198: v44198(0x892) = CONST 
    0x441b8: CALLPRIVATE v44198(0x892)

    Begin block 0x43778
    prev=[0x11d], succ=[]
    =================================
    0x43798: v43798(0x84f) = CONST 
    0x437b8: CALLPRIVATE v43798(0x84f)

    Begin block 0x42d78
    prev=[0x112], succ=[]
    =================================
    0x42d98: v42d98(0x7d8) = CONST 
    0x42db8: CALLPRIVATE v42d98(0x7d8)

    Begin block 0x42378
    prev=[0x107], succ=[]
    =================================
    0x42398: v42398(0x72d) = CONST 
    0x423b8: CALLPRIVATE v42398(0x72d)

    Begin block 0x41978
    prev=[0xfc], succ=[]
    =================================
    0x41998: v41998(0x6d2) = CONST 
    0x419b8: CALLPRIVATE v41998(0x6d2)

    Begin block 0x40f78
    prev=[0xf1], succ=[]
    =================================
    0x40f98: v40f98(0x66d) = CONST 
    0x40fb8: CALLPRIVATE v40f98(0x66d)

    Begin block 0x40578
    prev=[0xe6], succ=[]
    =================================
    0x40598: v40598(0x5dd) = CONST 
    0x405b8: CALLPRIVATE v40598(0x5dd)

    Begin block 0x3fb78
    prev=[0xdb], succ=[]
    =================================
    0x3fb98: v3fb98(0x586) = CONST 
    0x3fbb8: CALLPRIVATE v3fb98(0x586)

    Begin block 0x3f178
    prev=[0xd0], succ=[]
    =================================
    0x3f198: v3f198(0x557) = CONST 
    0x3f1b8: CALLPRIVATE v3f198(0x557)

    Begin block 0x3e778
    prev=[0xc5], succ=[]
    =================================
    0x3e798: v3e798(0x4f2) = CONST 
    0x3e7b8: CALLPRIVATE v3e798(0x4f2)

    Begin block 0x3dd78
    prev=[0xba], succ=[]
    =================================
    0x3dd98: v3dd98(0x4a5) = CONST 
    0x3ddb8: CALLPRIVATE v3dd98(0x4a5)

    Begin block 0x3d378
    prev=[0xaf], succ=[]
    =================================
    0x3d398: v3d398(0x462) = CONST 
    0x3d3b8: CALLPRIVATE v3d398(0x462)

    Begin block 0x3c978
    prev=[0xa4], succ=[]
    =================================
    0x3c998: v3c998(0x437) = CONST 
    0x3c9b8: CALLPRIVATE v3c998(0x437)

    Begin block 0x3bf78
    prev=[0x99], succ=[]
    =================================
    0x3bf98: v3bf98(0x3e0) = CONST 
    0x3bfb8: CALLPRIVATE v3bf98(0x3e0)

    Begin block 0x3b578
    prev=[0x8e], succ=[]
    =================================
    0x3b598: v3b598(0x3b1) = CONST 
    0x3b5b8: CALLPRIVATE v3b598(0x3b1)

    Begin block 0x3ab78
    prev=[0x83], succ=[]
    =================================
    0x3ab98: v3ab98(0x36c) = CONST 
    0x3abb8: CALLPRIVATE v3ab98(0x36c)

    Begin block 0x3a178
    prev=[0x78], succ=[]
    =================================
    0x3a198: v3a198(0x33d) = CONST 
    0x3a1b8: CALLPRIVATE v3a198(0x33d)

    Begin block 0x39778
    prev=[0x6d], succ=[]
    =================================
    0x39798: v39798(0x30c) = CONST 
    0x397b8: CALLPRIVATE v39798(0x30c)

    Begin block 0x38d78
    prev=[0x62], succ=[]
    =================================
    0x38d98: v38d98(0x287) = CONST 
    0x38db8: CALLPRIVATE v38d98(0x287)

    Begin block 0x38378
    prev=[0x57], succ=[]
    =================================
    0x38398: v38398(0x255) = CONST 
    0x383b8: CALLPRIVATE v38398(0x255)

    Begin block 0x37978
    prev=[0x4c], succ=[]
    =================================
    0x37998: v37998(0x22a) = CONST 
    0x379b8: CALLPRIVATE v37998(0x22a)

    Begin block 0x36f78
    prev=[0x41], succ=[]
    =================================
    0x36f98: v36f98(0x1c5) = CONST 
    0x36fb8: CALLPRIVATE v36f98(0x1c5)

    Begin block 0x36578
    prev=[0xd], succ=[]
    =================================
    0x36598: v36598(0x135) = CONST 
    0x365b8: CALLPRIVATE v36598(0x135)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[]
    =================================
    0x134: STOP 

}

function name()() public {
    Begin block 0x135
    prev=[], succ=[0x13d, 0x141]
    =================================
    0x136: v136 = CALLVALUE 
    0x138: v138 = ISZERO v136
    0x139: v139(0x141) = CONST 
    0x13c: JUMPI v139(0x141), v138

    Begin block 0x13d
    prev=[0x135], succ=[]
    =================================
    0x13d: v13d(0x0) = CONST 
    0x140: REVERT v13d(0x0), v13d(0x0)

    Begin block 0x141
    prev=[0x135], succ=[0x14a]
    =================================
    0x143: v143(0x14a) = CONST 
    0x146: v146(0x8d5) = CONST 
    0x149: v149_0, v149_1 = CALLPRIVATE v146(0x8d5), v143(0x14a)

    Begin block 0x14a
    prev=[0x141], succ=[0x16f]
    =================================
    0x14b: v14b(0x40) = CONST 
    0x14d: v14d = MLOAD v14b(0x40)
    0x150: v150(0x20) = CONST 
    0x152: v152 = ADD v150(0x20), v14d
    0x155: v155 = SUB v152, v14d
    0x157: MSTORE v14d, v155
    0x15b: v15b = MLOAD v149_0
    0x15d: MSTORE v152, v15b
    0x15e: v15e(0x20) = CONST 
    0x160: v160 = ADD v15e(0x20), v152
    0x164: v164 = MLOAD v149_0
    0x166: v166(0x20) = CONST 
    0x168: v168 = ADD v166(0x20), v149_0
    0x16d: v16d(0x0) = CONST 
    0x361a: v361a(0x16f) = CONST 
    0x363a: JUMP v361a(0x16f)

    Begin block 0x16f
    prev=[0x14a, 0x178], succ=[0x178, 0x18a]
    =================================
    0x16f_0x0: v16f_0 = PHI v16d(0x0), v183
    0x172: v172 = LT v16f_0, v164
    0x173: v173 = ISZERO v172
    0x174: v174(0x18a) = CONST 
    0x177: JUMPI v174(0x18a), v173

    Begin block 0x178
    prev=[0x16f], succ=[0x16f]
    =================================
    0x178_0x0: v178_0 = PHI v16d(0x0), v183
    0x17a: v17a = ADD v168, v178_0
    0x17b: v17b = MLOAD v17a
    0x17e: v17e = ADD v160, v178_0
    0x17f: MSTORE v17e, v17b
    0x180: v180(0x20) = CONST 
    0x183: v183 = ADD v178_0, v180(0x20)
    0x186: v186(0x16f) = CONST 
    0x189: JUMP v186(0x16f)

    Begin block 0x18a
    prev=[0x16f], succ=[0x19e, 0x1b7]
    =================================
    0x193: v193 = ADD v164, v160
    0x195: v195(0x1f) = CONST 
    0x197: v197 = AND v195(0x1f), v164
    0x199: v199 = ISZERO v197
    0x19a: v19a(0x1b7) = CONST 
    0x19d: JUMPI v19a(0x1b7), v199

    Begin block 0x19e
    prev=[0x18a], succ=[0x1b7]
    =================================
    0x1a0: v1a0 = SUB v193, v197
    0x1a2: v1a2 = MLOAD v1a0
    0x1a3: v1a3(0x1) = CONST 
    0x1a6: v1a6(0x20) = CONST 
    0x1a8: v1a8 = SUB v1a6(0x20), v197
    0x1a9: v1a9(0x100) = CONST 
    0x1ac: v1ac = EXP v1a9(0x100), v1a8
    0x1ad: v1ad = SUB v1ac, v1a3(0x1)
    0x1ae: v1ae = NOT v1ad
    0x1af: v1af = AND v1ae, v1a2
    0x1b1: MSTORE v1a0, v1af
    0x1b2: v1b2(0x20) = CONST 
    0x1b4: v1b4 = ADD v1b2(0x20), v1a0
    0x401a: v401a(0x1b7) = CONST 
    0x403a: JUMP v401a(0x1b7)

    Begin block 0x1b7
    prev=[0x18a, 0x19e], succ=[]
    =================================
    0x1b7_0x1: v1b7_1 = PHI v193, v1b4
    0x1bd: v1bd(0x40) = CONST 
    0x1bf: v1bf = MLOAD v1bd(0x40)
    0x1c2: v1c2 = SUB v1b7_1, v1bf
    0x1c4: RETURN v1bf, v1c2

}

function 0x13b7(v13b7arg0) private {
    Begin block 0x13b7
    prev=[], succ=[0x1407, 0x134e2]
    =================================
    0x13b8: v13b8(0x2) = CONST 
    0x13bb: v13bb = SLOAD v13b8(0x2)
    0x13bc: v13bc(0x1) = CONST 
    0x13bf: v13bf(0x1) = CONST 
    0x13c1: v13c1 = AND v13bf(0x1), v13bb
    0x13c2: v13c2 = ISZERO v13c1
    0x13c3: v13c3(0x100) = CONST 
    0x13c6: v13c6 = MUL v13c3(0x100), v13c2
    0x13c7: v13c7 = SUB v13c6, v13bc(0x1)
    0x13c8: v13c8 = AND v13c7, v13bb
    0x13c9: v13c9(0x2) = CONST 
    0x13cc: v13cc = DIV v13c8, v13c9(0x2)
    0x13ce: v13ce(0x1f) = CONST 
    0x13d0: v13d0 = ADD v13ce(0x1f), v13cc
    0x13d1: v13d1(0x20) = CONST 
    0x13d5: v13d5 = DIV v13d0, v13d1(0x20)
    0x13d6: v13d6 = MUL v13d5, v13d1(0x20)
    0x13d7: v13d7(0x20) = CONST 
    0x13d9: v13d9 = ADD v13d7(0x20), v13d6
    0x13da: v13da(0x40) = CONST 
    0x13dc: v13dc = MLOAD v13da(0x40)
    0x13df: v13df = ADD v13dc, v13d9
    0x13e0: v13e0(0x40) = CONST 
    0x13e2: MSTORE v13e0(0x40), v13df
    0x13e9: MSTORE v13dc, v13cc
    0x13ea: v13ea(0x20) = CONST 
    0x13ec: v13ec = ADD v13ea(0x20), v13dc
    0x13ef: v13ef = SLOAD v13b8(0x2)
    0x13f0: v13f0(0x1) = CONST 
    0x13f3: v13f3(0x1) = CONST 
    0x13f5: v13f5 = AND v13f3(0x1), v13ef
    0x13f6: v13f6 = ISZERO v13f5
    0x13f7: v13f7(0x100) = CONST 
    0x13fa: v13fa = MUL v13f7(0x100), v13f6
    0x13fb: v13fb = SUB v13fa, v13f0(0x1)
    0x13fc: v13fc = AND v13fb, v13ef
    0x13fd: v13fd(0x2) = CONST 
    0x1400: v1400 = DIV v13fc, v13fd(0x2)
    0x1402: v1402 = ISZERO v1400
    0x1403: v1403(0x134e2) = CONST 
    0x1406: JUMPI v1403(0x134e2), v1402

    Begin block 0x1407
    prev=[0x13b7], succ=[0x140f, 0x1422]
    =================================
    0x1408: v1408(0x1f) = CONST 
    0x140a: v140a = LT v1408(0x1f), v1400
    0x140b: v140b(0x1422) = CONST 
    0x140e: JUMPI v140b(0x1422), v140a

    Begin block 0x140f
    prev=[0x1407], succ=[0x13509]
    =================================
    0x140f: v140f(0x100) = CONST 
    0x1414: v1414 = SLOAD v13b8(0x2)
    0x1415: v1415 = DIV v1414, v140f(0x100)
    0x1416: v1416 = MUL v1415, v140f(0x100)
    0x1418: MSTORE v13ec, v1416
    0x141a: v141a(0x20) = CONST 
    0x141c: v141c = ADD v141a(0x20), v13ec
    0x141e: v141e(0x13509) = CONST 
    0x1421: JUMP v141e(0x13509)

    Begin block 0x13509
    prev=[0x140f], succ=[]
    =================================
    0x13510: RETURNPRIVATE v13b7arg0, v13dc, v13b7arg0

    Begin block 0x1422
    prev=[0x1407], succ=[0x1430]
    =================================
    0x1424: v1424 = ADD v13ec, v1400
    0x1427: v1427(0x0) = CONST 
    0x1429: MSTORE v1427(0x0), v13b8(0x2)
    0x142a: v142a(0x20) = CONST 
    0x142c: v142c(0x0) = CONST 
    0x142e: v142e = SHA3 v142c(0x0), v142a(0x20)
    0x721a: v721a(0x1430) = CONST 
    0x723a: JUMP v721a(0x1430)

    Begin block 0x1430
    prev=[0x1422, 0x1430], succ=[0x1430, 0x1444]
    =================================
    0x1430_0x0: v1430_0 = PHI v13ec, v143c
    0x1430_0x1: v1430_1 = PHI v142e, v1438
    0x1432: v1432 = SLOAD v1430_1
    0x1434: MSTORE v1430_0, v1432
    0x1436: v1436(0x1) = CONST 
    0x1438: v1438 = ADD v1436(0x1), v1430_1
    0x143a: v143a(0x20) = CONST 
    0x143c: v143c = ADD v143a(0x20), v1430_0
    0x143f: v143f = GT v1424, v143c
    0x1440: v1440(0x1430) = CONST 
    0x1443: JUMPI v1440(0x1430), v143f

    Begin block 0x1444
    prev=[0x1430], succ=[0x1357e]
    =================================
    0x1446: v1446 = SUB v143c, v1424
    0x1447: v1447(0x1f) = CONST 
    0x1449: v1449 = AND v1447(0x1f), v1446
    0x144b: v144b = ADD v1424, v1449
    0x7c1a: v7c1a(0x1357e) = CONST 
    0x7c3a: JUMP v7c1a(0x1357e)

    Begin block 0x1357e
    prev=[0x1444], succ=[]
    =================================
    0x13585: RETURNPRIVATE v13b7arg0, v13dc, v13b7arg0

    Begin block 0x134e2
    prev=[0x13b7], succ=[]
    =================================
    0x134e9: RETURNPRIVATE v13b7arg0, v13dc, v13b7arg0

}

function 0x14ad(v14adarg0, v14adarg1, v14adarg2, v14adarg3) private {
    Begin block 0x14ad
    prev=[], succ=[0x14bd]
    =================================
    0x14ae: v14ae(0x0) = CONST 
    0x14b4: v14b4(0x14bd) = CONST 
    0x14b9: v14b9(0x973) = CONST 
    0x14bc: v14bc_0 = CALLPRIVATE v14b9(0x973), v14adarg1, v14adarg2, v14b4(0x14bd)

    Begin block 0x14bd
    prev=[0x14ad], succ=[0x14c3, 0x1627]
    =================================
    0x14be: v14be = ISZERO v14bc_0
    0x14bf: v14bf(0x1627) = CONST 
    0x14c2: JUMPI v14bf(0x1627), v14be

    Begin block 0x14c3
    prev=[0x14bd], succ=[0x159c]
    =================================
    0x14c4: v14c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d9: v14d9 = AND v14c4(0xffffffffffffffffffffffffffffffffffffffff), v14adarg2
    0x14da: v14da(0x8f4ffcb1) = CONST 
    0x14df: v14df = CALLER 
    0x14e1: v14e1 = ADDRESS 
    0x14e3: v14e3(0x40) = CONST 
    0x14e5: v14e5 = MLOAD v14e3(0x40)
    0x14e7: v14e7(0xffffffff) = CONST 
    0x14ec: v14ec(0x8f4ffcb1) = AND v14e7(0xffffffff), v14da(0x8f4ffcb1)
    0x14ed: v14ed(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x150b: v150b(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v14ed(0x100000000000000000000000000000000000000000000000000000000), v14ec(0x8f4ffcb1)
    0x150d: MSTORE v14e5, v150b(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x150e: v150e(0x4) = CONST 
    0x1510: v1510 = ADD v150e(0x4), v14e5
    0x1513: v1513(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1528: v1528 = AND v1513(0xffffffffffffffffffffffffffffffffffffffff), v14df
    0x1529: v1529(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x153e: v153e = AND v1529(0xffffffffffffffffffffffffffffffffffffffff), v1528
    0x1540: MSTORE v1510, v153e
    0x1541: v1541(0x20) = CONST 
    0x1543: v1543 = ADD v1541(0x20), v1510
    0x1546: MSTORE v1543, v14adarg1
    0x1547: v1547(0x20) = CONST 
    0x1549: v1549 = ADD v1547(0x20), v1543
    0x154b: v154b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1560: v1560 = AND v154b(0xffffffffffffffffffffffffffffffffffffffff), v14e1
    0x1561: v1561(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1576: v1576 = AND v1561(0xffffffffffffffffffffffffffffffffffffffff), v1560
    0x1578: MSTORE v1549, v1576
    0x1579: v1579(0x20) = CONST 
    0x157b: v157b = ADD v1579(0x20), v1549
    0x157d: v157d(0x20) = CONST 
    0x157f: v157f = ADD v157d(0x20), v157b
    0x1582: v1582 = SUB v157f, v1510
    0x1584: MSTORE v157b, v1582
    0x1588: v1588 = MLOAD v14adarg0
    0x158a: MSTORE v157f, v1588
    0x158b: v158b(0x20) = CONST 
    0x158d: v158d = ADD v158b(0x20), v157f
    0x1591: v1591 = MLOAD v14adarg0
    0x1593: v1593(0x20) = CONST 
    0x1595: v1595 = ADD v1593(0x20), v14adarg0
    0x159a: v159a(0x0) = CONST 
    0x861a: v861a(0x159c) = CONST 
    0x863a: JUMP v861a(0x159c)

    Begin block 0x159c
    prev=[0x14c3, 0x15a5], succ=[0x15a5, 0x15b7]
    =================================
    0x159c_0x0: v159c_0 = PHI v159a(0x0), v15b0
    0x159f: v159f = LT v159c_0, v1591
    0x15a0: v15a0 = ISZERO v159f
    0x15a1: v15a1(0x15b7) = CONST 
    0x15a4: JUMPI v15a1(0x15b7), v15a0

    Begin block 0x15a5
    prev=[0x159c], succ=[0x159c]
    =================================
    0x15a5_0x0: v15a5_0 = PHI v159a(0x0), v15b0
    0x15a7: v15a7 = ADD v1595, v15a5_0
    0x15a8: v15a8 = MLOAD v15a7
    0x15ab: v15ab = ADD v158d, v15a5_0
    0x15ac: MSTORE v15ab, v15a8
    0x15ad: v15ad(0x20) = CONST 
    0x15b0: v15b0 = ADD v15a5_0, v15ad(0x20)
    0x15b3: v15b3(0x159c) = CONST 
    0x15b6: JUMP v15b3(0x159c)

    Begin block 0x15b7
    prev=[0x159c], succ=[0x15cb, 0x15e4]
    =================================
    0x15c0: v15c0 = ADD v1591, v158d
    0x15c2: v15c2(0x1f) = CONST 
    0x15c4: v15c4 = AND v15c2(0x1f), v1591
    0x15c6: v15c6 = ISZERO v15c4
    0x15c7: v15c7(0x15e4) = CONST 
    0x15ca: JUMPI v15c7(0x15e4), v15c6

    Begin block 0x15cb
    prev=[0x15b7], succ=[0x15e4]
    =================================
    0x15cd: v15cd = SUB v15c0, v15c4
    0x15cf: v15cf = MLOAD v15cd
    0x15d0: v15d0(0x1) = CONST 
    0x15d3: v15d3(0x20) = CONST 
    0x15d5: v15d5 = SUB v15d3(0x20), v15c4
    0x15d6: v15d6(0x100) = CONST 
    0x15d9: v15d9 = EXP v15d6(0x100), v15d5
    0x15da: v15da = SUB v15d9, v15d0(0x1)
    0x15db: v15db = NOT v15da
    0x15dc: v15dc = AND v15db, v15cf
    0x15de: MSTORE v15cd, v15dc
    0x15df: v15df(0x20) = CONST 
    0x15e1: v15e1 = ADD v15df(0x20), v15cd
    0x901a: v901a(0x15e4) = CONST 
    0x903a: JUMP v901a(0x15e4)

    Begin block 0x15e4
    prev=[0x15b7, 0x15cb], succ=[0x1602, 0x1606]
    =================================
    0x15e4_0x1: v15e4_1 = PHI v15c0, v15e1
    0x15ed: v15ed(0x0) = CONST 
    0x15ef: v15ef(0x40) = CONST 
    0x15f1: v15f1 = MLOAD v15ef(0x40)
    0x15f4: v15f4 = SUB v15e4_1, v15f1
    0x15f6: v15f6(0x0) = CONST 
    0x15fa: v15fa = EXTCODESIZE v14d9
    0x15fb: v15fb = ISZERO v15fa
    0x15fd: v15fd = ISZERO v15fb
    0x15fe: v15fe(0x1606) = CONST 
    0x1601: JUMPI v15fe(0x1606), v15fd

    Begin block 0x1602
    prev=[0x15e4], succ=[]
    =================================
    0x1602: v1602(0x0) = CONST 
    0x1605: REVERT v1602(0x0), v1602(0x0)

    Begin block 0x1606
    prev=[0x15e4], succ=[0x1611, 0x161a]
    =================================
    0x1608: v1608 = GAS 
    0x1609: v1609 = CALL v1608, v14d9, v15f6(0x0), v15f1, v15f4, v15f1, v15ed(0x0)
    0x160a: v160a = ISZERO v1609
    0x160c: v160c = ISZERO v160a
    0x160d: v160d(0x161a) = CONST 
    0x1610: JUMPI v160d(0x161a), v160c

    Begin block 0x1611
    prev=[0x1606], succ=[]
    =================================
    0x1611: v1611 = RETURNDATASIZE 
    0x1612: v1612(0x0) = CONST 
    0x1615: RETURNDATACOPY v1612(0x0), v1612(0x0), v1611
    0x1616: v1616 = RETURNDATASIZE 
    0x1617: v1617(0x0) = CONST 
    0x1619: REVERT v1617(0x0), v1616

    Begin block 0x161a
    prev=[0x1606], succ=[0x13530]
    =================================
    0x161f: v161f(0x1) = CONST 
    0x1623: v1623(0x13530) = CONST 
    0x1626: JUMP v1623(0x13530)

    Begin block 0x13530
    prev=[0x161a], succ=[]
    =================================
    0x13537: RETURNPRIVATE v14adarg3, v161f(0x1)

    Begin block 0x1627
    prev=[0x14bd], succ=[0x135a5]
    =================================
    0x9a1a: v9a1a(0x135a5) = CONST 
    0x9a3a: JUMP v9a1a(0x135a5)

    Begin block 0x135a5
    prev=[0x1627], succ=[]
    =================================
    0x135ac: RETURNPRIVATE v14adarg3, v14ae(0x0)

}

function 0x1819(v1819arg0, v1819arg1, v1819arg2, v1819arg3) private {
    Begin block 0x1819
    prev=[], succ=[0x183b, 0x183f]
    =================================
    0x181a: v181a(0x0) = CONST 
    0x181d: v181d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1832: v1832 = AND v181d(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x1833: v1833 = EQ v1832, v181a(0x0)
    0x1834: v1834 = ISZERO v1833
    0x1835: v1835 = ISZERO v1834
    0x1836: v1836 = ISZERO v1835
    0x1837: v1837(0x183f) = CONST 
    0x183a: JUMPI v1837(0x183f), v1836

    Begin block 0x183b
    prev=[0x1819], succ=[]
    =================================
    0x183b: v183b(0x0) = CONST 
    0x183e: REVERT v183b(0x0), v183b(0x0)

    Begin block 0x183f
    prev=[0x1819], succ=[0x1889, 0x188d]
    =================================
    0x1841: v1841(0x6) = CONST 
    0x1843: v1843(0x0) = CONST 
    0x1846: v1846(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x185b: v185b = AND v1846(0xffffffffffffffffffffffffffffffffffffffff), v1819arg2
    0x185c: v185c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1871: v1871 = AND v185c(0xffffffffffffffffffffffffffffffffffffffff), v185b
    0x1873: MSTORE v1843(0x0), v1871
    0x1874: v1874(0x20) = CONST 
    0x1876: v1876(0x20) = ADD v1874(0x20), v1843(0x0)
    0x1879: MSTORE v1876(0x20), v1841(0x6)
    0x187a: v187a(0x20) = CONST 
    0x187c: v187c(0x40) = ADD v187a(0x20), v1876(0x20)
    0x187d: v187d(0x0) = CONST 
    0x187f: v187f = SHA3 v187d(0x0), v187c(0x40)
    0x1880: v1880 = SLOAD v187f
    0x1881: v1881 = LT v1880, v1819arg0
    0x1882: v1882 = ISZERO v1881
    0x1883: v1883 = ISZERO v1882
    0x1884: v1884 = ISZERO v1883
    0x1885: v1885(0x188d) = CONST 
    0x1888: JUMPI v1885(0x188d), v1884

    Begin block 0x1889
    prev=[0x183f], succ=[]
    =================================
    0x1889: v1889(0x0) = CONST 
    0x188c: REVERT v1889(0x0), v1889(0x0)

    Begin block 0x188d
    prev=[0x183f], succ=[0x1918, 0x191c]
    =================================
    0x188e: v188e(0x6) = CONST 
    0x1890: v1890(0x0) = CONST 
    0x1893: v1893(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a8: v18a8 = AND v1893(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x18a9: v18a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18be: v18be = AND v18a9(0xffffffffffffffffffffffffffffffffffffffff), v18a8
    0x18c0: MSTORE v1890(0x0), v18be
    0x18c1: v18c1(0x20) = CONST 
    0x18c3: v18c3(0x20) = ADD v18c1(0x20), v1890(0x0)
    0x18c6: MSTORE v18c3(0x20), v188e(0x6)
    0x18c7: v18c7(0x20) = CONST 
    0x18c9: v18c9(0x40) = ADD v18c7(0x20), v18c3(0x20)
    0x18ca: v18ca(0x0) = CONST 
    0x18cc: v18cc = SHA3 v18ca(0x0), v18c9(0x40)
    0x18cd: v18cd = SLOAD v18cc
    0x18cf: v18cf(0x6) = CONST 
    0x18d1: v18d1(0x0) = CONST 
    0x18d4: v18d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e9: v18e9 = AND v18d4(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x18ea: v18ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ff: v18ff = AND v18ea(0xffffffffffffffffffffffffffffffffffffffff), v18e9
    0x1901: MSTORE v18d1(0x0), v18ff
    0x1902: v1902(0x20) = CONST 
    0x1904: v1904(0x20) = ADD v1902(0x20), v18d1(0x0)
    0x1907: MSTORE v1904(0x20), v18cf(0x6)
    0x1908: v1908(0x20) = CONST 
    0x190a: v190a(0x40) = ADD v1908(0x20), v1904(0x20)
    0x190b: v190b(0x0) = CONST 
    0x190d: v190d = SHA3 v190b(0x0), v190a(0x40)
    0x190e: v190e = SLOAD v190d
    0x190f: v190f = ADD v190e, v1819arg0
    0x1910: v1910 = LT v190f, v18cd
    0x1911: v1911 = ISZERO v1910
    0x1912: v1912 = ISZERO v1911
    0x1913: v1913 = ISZERO v1912
    0x1914: v1914(0x191c) = CONST 
    0x1917: JUMPI v1914(0x191c), v1913

    Begin block 0x1918
    prev=[0x188d], succ=[]
    =================================
    0x1918: v1918(0x0) = CONST 
    0x191b: REVERT v1918(0x0), v1918(0x0)

    Begin block 0x191c
    prev=[0x188d], succ=[0x1971, 0x1975]
    =================================
    0x191d: v191d(0x8) = CONST 
    0x191f: v191f(0x0) = CONST 
    0x1922: v1922(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1937: v1937 = AND v1922(0xffffffffffffffffffffffffffffffffffffffff), v1819arg2
    0x1938: v1938(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x194d: v194d = AND v1938(0xffffffffffffffffffffffffffffffffffffffff), v1937
    0x194f: MSTORE v191f(0x0), v194d
    0x1950: v1950(0x20) = CONST 
    0x1952: v1952(0x20) = ADD v1950(0x20), v191f(0x0)
    0x1955: MSTORE v1952(0x20), v191d(0x8)
    0x1956: v1956(0x20) = CONST 
    0x1958: v1958(0x40) = ADD v1956(0x20), v1952(0x20)
    0x1959: v1959(0x0) = CONST 
    0x195b: v195b = SHA3 v1959(0x0), v1958(0x40)
    0x195c: v195c(0x0) = CONST 
    0x195f: v195f = SLOAD v195b
    0x1961: v1961(0x100) = CONST 
    0x1964: v1964(0x1) = EXP v1961(0x100), v195c(0x0)
    0x1966: v1966 = DIV v195f, v1964(0x1)
    0x1967: v1967(0xff) = CONST 
    0x1969: v1969 = AND v1967(0xff), v1966
    0x196a: v196a = ISZERO v1969
    0x196b: v196b = ISZERO v196a
    0x196c: v196c = ISZERO v196b
    0x196d: v196d(0x1975) = CONST 
    0x1970: JUMPI v196d(0x1975), v196c

    Begin block 0x1971
    prev=[0x191c], succ=[]
    =================================
    0x1971: v1971(0x0) = CONST 
    0x1974: REVERT v1971(0x0), v1971(0x0)

    Begin block 0x1975
    prev=[0x191c], succ=[0x19ca, 0x19ce]
    =================================
    0x1976: v1976(0x8) = CONST 
    0x1978: v1978(0x0) = CONST 
    0x197b: v197b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1990: v1990 = AND v197b(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x1991: v1991(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a6: v19a6 = AND v1991(0xffffffffffffffffffffffffffffffffffffffff), v1990
    0x19a8: MSTORE v1978(0x0), v19a6
    0x19a9: v19a9(0x20) = CONST 
    0x19ab: v19ab(0x20) = ADD v19a9(0x20), v1978(0x0)
    0x19ae: MSTORE v19ab(0x20), v1976(0x8)
    0x19af: v19af(0x20) = CONST 
    0x19b1: v19b1(0x40) = ADD v19af(0x20), v19ab(0x20)
    0x19b2: v19b2(0x0) = CONST 
    0x19b4: v19b4 = SHA3 v19b2(0x0), v19b1(0x40)
    0x19b5: v19b5(0x0) = CONST 
    0x19b8: v19b8 = SLOAD v19b4
    0x19ba: v19ba(0x100) = CONST 
    0x19bd: v19bd(0x1) = EXP v19ba(0x100), v19b5(0x0)
    0x19bf: v19bf = DIV v19b8, v19bd(0x1)
    0x19c0: v19c0(0xff) = CONST 
    0x19c2: v19c2 = AND v19c0(0xff), v19bf
    0x19c3: v19c3 = ISZERO v19c2
    0x19c4: v19c4 = ISZERO v19c3
    0x19c5: v19c5 = ISZERO v19c4
    0x19c6: v19c6(0x19ce) = CONST 
    0x19c9: JUMPI v19c6(0x19ce), v19c5

    Begin block 0x19ca
    prev=[0x1975], succ=[]
    =================================
    0x19ca: v19ca(0x0) = CONST 
    0x19cd: REVERT v19ca(0x0), v19ca(0x0)

    Begin block 0x19ce
    prev=[0x1975], succ=[]
    =================================
    0x19d0: v19d0(0x6) = CONST 
    0x19d2: v19d2(0x0) = CONST 
    0x19d5: v19d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ea: v19ea = AND v19d5(0xffffffffffffffffffffffffffffffffffffffff), v1819arg2
    0x19eb: v19eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a00: v1a00 = AND v19eb(0xffffffffffffffffffffffffffffffffffffffff), v19ea
    0x1a02: MSTORE v19d2(0x0), v1a00
    0x1a03: v1a03(0x20) = CONST 
    0x1a05: v1a05(0x20) = ADD v1a03(0x20), v19d2(0x0)
    0x1a08: MSTORE v1a05(0x20), v19d0(0x6)
    0x1a09: v1a09(0x20) = CONST 
    0x1a0b: v1a0b(0x40) = ADD v1a09(0x20), v1a05(0x20)
    0x1a0c: v1a0c(0x0) = CONST 
    0x1a0e: v1a0e = SHA3 v1a0c(0x0), v1a0b(0x40)
    0x1a0f: v1a0f(0x0) = CONST 
    0x1a13: v1a13 = SLOAD v1a0e
    0x1a14: v1a14 = SUB v1a13, v1819arg0
    0x1a1a: SSTORE v1a0e, v1a14
    0x1a1d: v1a1d(0x6) = CONST 
    0x1a1f: v1a1f(0x0) = CONST 
    0x1a22: v1a22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a37: v1a37 = AND v1a22(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x1a38: v1a38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4d: v1a4d = AND v1a38(0xffffffffffffffffffffffffffffffffffffffff), v1a37
    0x1a4f: MSTORE v1a1f(0x0), v1a4d
    0x1a50: v1a50(0x20) = CONST 
    0x1a52: v1a52(0x20) = ADD v1a50(0x20), v1a1f(0x0)
    0x1a55: MSTORE v1a52(0x20), v1a1d(0x6)
    0x1a56: v1a56(0x20) = CONST 
    0x1a58: v1a58(0x40) = ADD v1a56(0x20), v1a52(0x20)
    0x1a59: v1a59(0x0) = CONST 
    0x1a5b: v1a5b = SHA3 v1a59(0x0), v1a58(0x40)
    0x1a5c: v1a5c(0x0) = CONST 
    0x1a60: v1a60 = SLOAD v1a5b
    0x1a61: v1a61 = ADD v1a60, v1819arg0
    0x1a67: SSTORE v1a5b, v1a61
    0x1a6a: v1a6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a7f: v1a7f = AND v1a6a(0xffffffffffffffffffffffffffffffffffffffff), v1819arg1
    0x1a81: v1a81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a96: v1a96 = AND v1a81(0xffffffffffffffffffffffffffffffffffffffff), v1819arg2
    0x1a97: v1a97(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1ab9: v1ab9(0x40) = CONST 
    0x1abb: v1abb = MLOAD v1ab9(0x40)
    0x1abf: MSTORE v1abb, v1819arg0
    0x1ac0: v1ac0(0x20) = CONST 
    0x1ac2: v1ac2 = ADD v1ac0(0x20), v1abb
    0x1ac6: v1ac6(0x40) = CONST 
    0x1ac8: v1ac8 = MLOAD v1ac6(0x40)
    0x1acb: v1acb = SUB v1ac2, v1ac8
    0x1acd: LOG3 v1ac8, v1acb, v1a97(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1a96, v1a7f
    0x1ad1: RETURNPRIVATE v1819arg3

}

function approve(address,uint256)() public {
    Begin block 0x1c5
    prev=[], succ=[0x1cd, 0x1d1]
    =================================
    0x1c6: v1c6 = CALLVALUE 
    0x1c8: v1c8 = ISZERO v1c6
    0x1c9: v1c9(0x1d1) = CONST 
    0x1cc: JUMPI v1c9(0x1d1), v1c8

    Begin block 0x1cd
    prev=[0x1c5], succ=[]
    =================================
    0x1cd: v1cd(0x0) = CONST 
    0x1d0: REVERT v1cd(0x0), v1cd(0x0)

    Begin block 0x1d1
    prev=[0x1c5], succ=[0x210]
    =================================
    0x1d3: v1d3(0x210) = CONST 
    0x1d6: v1d6(0x4) = CONST 
    0x1d9: v1d9 = CALLDATASIZE 
    0x1da: v1da = SUB v1d9, v1d6(0x4)
    0x1dc: v1dc = ADD v1d6(0x4), v1da
    0x1e0: v1e0 = CALLDATALOAD v1d6(0x4)
    0x1e1: v1e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f6: v1f6 = AND v1e1(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x1f8: v1f8(0x20) = CONST 
    0x1fa: v1fa(0x24) = ADD v1f8(0x20), v1d6(0x4)
    0x200: v200 = CALLDATALOAD v1fa(0x24)
    0x202: v202(0x20) = CONST 
    0x204: v204(0x44) = ADD v202(0x20), v1fa(0x24)
    0x20c: v20c(0x973) = CONST 
    0x20f: v20f_0 = CALLPRIVATE v20c(0x973), v200, v1f6, v1d3(0x210)

    Begin block 0x210
    prev=[0x1d1], succ=[]
    =================================
    0x211: v211(0x40) = CONST 
    0x213: v213 = MLOAD v211(0x40)
    0x216: v216 = ISZERO v20f_0
    0x217: v217 = ISZERO v216
    0x218: v218 = ISZERO v217
    0x219: v219 = ISZERO v218
    0x21b: MSTORE v213, v219
    0x21c: v21c(0x20) = CONST 
    0x21e: v21e = ADD v21c(0x20), v213
    0x222: v222(0x40) = CONST 
    0x224: v224 = MLOAD v222(0x40)
    0x227: v227 = SUB v21e, v224
    0x229: RETURN v224, v227

}

function totalSupply()() public {
    Begin block 0x22a
    prev=[], succ=[0x232, 0x236]
    =================================
    0x22b: v22b = CALLVALUE 
    0x22d: v22d = ISZERO v22b
    0x22e: v22e(0x236) = CONST 
    0x231: JUMPI v22e(0x236), v22d

    Begin block 0x232
    prev=[0x22a], succ=[]
    =================================
    0x232: v232(0x0) = CONST 
    0x235: REVERT v232(0x0), v232(0x0)

    Begin block 0x236
    prev=[0x22a], succ=[0xa86]
    =================================
    0x238: v238(0x23f) = CONST 
    0x23b: v23b(0xa86) = CONST 
    0x23e: JUMP v23b(0xa86)

    Begin block 0xa86
    prev=[0x236], succ=[0x23f]
    =================================
    0xa87: va87(0x4) = CONST 
    0xa89: va89 = SLOAD va87(0x4)
    0xa8b: JUMP v238(0x23f)

    Begin block 0x23f
    prev=[0xa86], succ=[]
    =================================
    0x240: v240(0x40) = CONST 
    0x242: v242 = MLOAD v240(0x40)
    0x246: MSTORE v242, va89
    0x247: v247(0x20) = CONST 
    0x249: v249 = ADD v247(0x20), v242
    0x24d: v24d(0x40) = CONST 
    0x24f: v24f = MLOAD v24d(0x40)
    0x252: v252 = SUB v249, v24f
    0x254: RETURN v24f, v252

}

function Supplies()() public {
    Begin block 0x255
    prev=[], succ=[0x25d, 0x261]
    =================================
    0x256: v256 = CALLVALUE 
    0x258: v258 = ISZERO v256
    0x259: v259(0x261) = CONST 
    0x25c: JUMPI v259(0x261), v258

    Begin block 0x25d
    prev=[0x255], succ=[]
    =================================
    0x25d: v25d(0x0) = CONST 
    0x260: REVERT v25d(0x0), v25d(0x0)

    Begin block 0x261
    prev=[0x255], succ=[0xa8c]
    =================================
    0x263: v263(0x26a) = CONST 
    0x266: v266(0xa8c) = CONST 
    0x269: JUMP v266(0xa8c)

    Begin block 0xa8c
    prev=[0x261], succ=[0x26a]
    =================================
    0xa8d: va8d(0x0) = CONST 
    0xa90: va90(0x4) = CONST 
    0xa92: va92 = SLOAD va90(0x4)
    0xa93: va93(0x5) = CONST 
    0xa95: va95 = SLOAD va93(0x5)
    0xa9c: JUMP v263(0x26a)

    Begin block 0x26a
    prev=[0xa8c], succ=[]
    =================================
    0x26b: v26b(0x40) = CONST 
    0x26d: v26d = MLOAD v26b(0x40)
    0x271: MSTORE v26d, va92
    0x272: v272(0x20) = CONST 
    0x274: v274 = ADD v272(0x20), v26d
    0x277: MSTORE v274, va95
    0x278: v278(0x20) = CONST 
    0x27a: v27a = ADD v278(0x20), v274
    0x27f: v27f(0x40) = CONST 
    0x281: v281 = MLOAD v27f(0x40)
    0x284: v284 = SUB v27a, v281
    0x286: RETURN v281, v284

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x287
    prev=[], succ=[0x28f, 0x293]
    =================================
    0x288: v288 = CALLVALUE 
    0x28a: v28a = ISZERO v288
    0x28b: v28b(0x293) = CONST 
    0x28e: JUMPI v28b(0x293), v28a

    Begin block 0x28f
    prev=[0x287], succ=[]
    =================================
    0x28f: v28f(0x0) = CONST 
    0x292: REVERT v28f(0x0), v28f(0x0)

    Begin block 0x293
    prev=[0x287], succ=[0xa9d]
    =================================
    0x295: v295(0x2f2) = CONST 
    0x298: v298(0x4) = CONST 
    0x29b: v29b = CALLDATASIZE 
    0x29c: v29c = SUB v29b, v298(0x4)
    0x29e: v29e = ADD v298(0x4), v29c
    0x2a2: v2a2 = CALLDATALOAD v298(0x4)
    0x2a3: v2a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b8: v2b8 = AND v2a3(0xffffffffffffffffffffffffffffffffffffffff), v2a2
    0x2ba: v2ba(0x20) = CONST 
    0x2bc: v2bc(0x24) = ADD v2ba(0x20), v298(0x4)
    0x2c2: v2c2 = CALLDATALOAD v2bc(0x24)
    0x2c3: v2c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d8: v2d8 = AND v2c3(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x2da: v2da(0x20) = CONST 
    0x2dc: v2dc(0x44) = ADD v2da(0x20), v2bc(0x24)
    0x2e2: v2e2 = CALLDATALOAD v2dc(0x44)
    0x2e4: v2e4(0x20) = CONST 
    0x2e6: v2e6(0x64) = ADD v2e4(0x20), v2dc(0x44)
    0x2ee: v2ee(0xa9d) = CONST 
    0x2f1: JUMP v2ee(0xa9d)

    Begin block 0xa9d
    prev=[0x293], succ=[0xabc, 0xac0]
    =================================
    0xa9e: va9e(0x0) = CONST 
    0xaa1: vaa1(0x1) = ISZERO va9e(0x0)
    0xaa2: vaa2(0x0) = ISZERO vaa1(0x1)
    0xaa3: vaa3(0x0) = CONST 
    0xaa5: vaa5(0x14) = CONST 
    0xaa8: vaa8 = SLOAD vaa3(0x0)
    0xaaa: vaaa(0x100) = CONST 
    0xaad: vaad(0x10000000000000000000000000000000000000000) = EXP vaaa(0x100), vaa5(0x14)
    0xaaf: vaaf = DIV vaa8, vaad(0x10000000000000000000000000000000000000000)
    0xab0: vab0(0xff) = CONST 
    0xab2: vab2 = AND vab0(0xff), vaaf
    0xab3: vab3 = ISZERO vab2
    0xab4: vab4 = ISZERO vab3
    0xab5: vab5 = EQ vab4, vaa2(0x0)
    0xab6: vab6 = ISZERO vab5
    0xab7: vab7 = ISZERO vab6
    0xab8: vab8(0xac0) = CONST 
    0xabb: JUMPI vab8(0xac0), vab7

    Begin block 0xabc
    prev=[0xa9d], succ=[]
    =================================
    0xabc: vabc(0x0) = CONST 
    0xabf: REVERT vabc(0x0), vabc(0x0)

    Begin block 0xac0
    prev=[0xa9d], succ=[0xb47, 0xb4b]
    =================================
    0xac1: vac1(0x7) = CONST 
    0xac3: vac3(0x0) = CONST 
    0xac6: vac6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadb: vadb = AND vac6(0xffffffffffffffffffffffffffffffffffffffff), v2b8
    0xadc: vadc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf1: vaf1 = AND vadc(0xffffffffffffffffffffffffffffffffffffffff), vadb
    0xaf3: MSTORE vac3(0x0), vaf1
    0xaf4: vaf4(0x20) = CONST 
    0xaf6: vaf6(0x20) = ADD vaf4(0x20), vac3(0x0)
    0xaf9: MSTORE vaf6(0x20), vac1(0x7)
    0xafa: vafa(0x20) = CONST 
    0xafc: vafc(0x40) = ADD vafa(0x20), vaf6(0x20)
    0xafd: vafd(0x0) = CONST 
    0xaff: vaff = SHA3 vafd(0x0), vafc(0x40)
    0xb00: vb00(0x0) = CONST 
    0xb02: vb02 = CALLER 
    0xb03: vb03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb18: vb18 = AND vb03(0xffffffffffffffffffffffffffffffffffffffff), vb02
    0xb19: vb19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2e: vb2e = AND vb19(0xffffffffffffffffffffffffffffffffffffffff), vb18
    0xb30: MSTORE vb00(0x0), vb2e
    0xb31: vb31(0x20) = CONST 
    0xb33: vb33(0x20) = ADD vb31(0x20), vb00(0x0)
    0xb36: MSTORE vb33(0x20), vaff
    0xb37: vb37(0x20) = CONST 
    0xb39: vb39(0x40) = ADD vb37(0x20), vb33(0x20)
    0xb3a: vb3a(0x0) = CONST 
    0xb3c: vb3c = SHA3 vb3a(0x0), vb39(0x40)
    0xb3d: vb3d = SLOAD vb3c
    0xb3f: vb3f = GT v2e2, vb3d
    0xb40: vb40 = ISZERO vb3f
    0xb41: vb41 = ISZERO vb40
    0xb42: vb42 = ISZERO vb41
    0xb43: vb43(0xb4b) = CONST 
    0xb46: JUMPI vb43(0xb4b), vb42

    Begin block 0xb47
    prev=[0xac0], succ=[]
    =================================
    0xb47: vb47(0x0) = CONST 
    0xb4a: REVERT vb47(0x0), vb47(0x0)

    Begin block 0xb4b
    prev=[0xac0], succ=[0xbe0]
    =================================
    0xb4d: vb4d(0x7) = CONST 
    0xb4f: vb4f(0x0) = CONST 
    0xb52: vb52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb67: vb67 = AND vb52(0xffffffffffffffffffffffffffffffffffffffff), v2b8
    0xb68: vb68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7d: vb7d = AND vb68(0xffffffffffffffffffffffffffffffffffffffff), vb67
    0xb7f: MSTORE vb4f(0x0), vb7d
    0xb80: vb80(0x20) = CONST 
    0xb82: vb82(0x20) = ADD vb80(0x20), vb4f(0x0)
    0xb85: MSTORE vb82(0x20), vb4d(0x7)
    0xb86: vb86(0x20) = CONST 
    0xb88: vb88(0x40) = ADD vb86(0x20), vb82(0x20)
    0xb89: vb89(0x0) = CONST 
    0xb8b: vb8b = SHA3 vb89(0x0), vb88(0x40)
    0xb8c: vb8c(0x0) = CONST 
    0xb8e: vb8e = CALLER 
    0xb8f: vb8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba4: vba4 = AND vb8f(0xffffffffffffffffffffffffffffffffffffffff), vb8e
    0xba5: vba5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbba: vbba = AND vba5(0xffffffffffffffffffffffffffffffffffffffff), vba4
    0xbbc: MSTORE vb8c(0x0), vbba
    0xbbd: vbbd(0x20) = CONST 
    0xbbf: vbbf(0x20) = ADD vbbd(0x20), vb8c(0x0)
    0xbc2: MSTORE vbbf(0x20), vb8b
    0xbc3: vbc3(0x20) = CONST 
    0xbc5: vbc5(0x40) = ADD vbc3(0x20), vbbf(0x20)
    0xbc6: vbc6(0x0) = CONST 
    0xbc8: vbc8 = SHA3 vbc6(0x0), vbc5(0x40)
    0xbc9: vbc9(0x0) = CONST 
    0xbcd: vbcd = SLOAD vbc8
    0xbce: vbce = SUB vbcd, v2e2
    0xbd4: SSTORE vbc8, vbce
    0xbd6: vbd6(0xbe0) = CONST 
    0xbdc: vbdc(0x1819) = CONST 
    0xbdf: CALLPRIVATE vbdc(0x1819), v2e2, v2d8, v2b8, vbd6(0xbe0)

    Begin block 0xbe0
    prev=[0xb4b], succ=[0x2f2]
    =================================
    0xbe1: vbe1(0x1) = CONST 
    0xbea: JUMP v295(0x2f2)

    Begin block 0x2f2
    prev=[0xbe0], succ=[]
    =================================
    0x2f3: v2f3(0x40) = CONST 
    0x2f5: v2f5 = MLOAD v2f3(0x40)
    0x2f8: v2f8 = ISZERO vbe1(0x1)
    0x2f9: v2f9 = ISZERO v2f8
    0x2fa: v2fa = ISZERO v2f9
    0x2fb: v2fb = ISZERO v2fa
    0x2fd: MSTORE v2f5, v2fb
    0x2fe: v2fe(0x20) = CONST 
    0x300: v300 = ADD v2fe(0x20), v2f5
    0x304: v304(0x40) = CONST 
    0x306: v306 = MLOAD v304(0x40)
    0x309: v309 = SUB v300, v306
    0x30b: RETURN v306, v309

}

function decimals()() public {
    Begin block 0x30c
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30d: v30d = CALLVALUE 
    0x30f: v30f = ISZERO v30d
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30c], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30c], succ=[0xbeb]
    =================================
    0x31a: v31a(0x321) = CONST 
    0x31d: v31d(0xbeb) = CONST 
    0x320: JUMP v31d(0xbeb)

    Begin block 0xbeb
    prev=[0x318], succ=[0x321]
    =================================
    0xbec: vbec(0x3) = CONST 
    0xbee: vbee(0x0) = CONST 
    0xbf1: vbf1 = SLOAD vbec(0x3)
    0xbf3: vbf3(0x100) = CONST 
    0xbf6: vbf6(0x1) = EXP vbf3(0x100), vbee(0x0)
    0xbf8: vbf8 = DIV vbf1, vbf6(0x1)
    0xbf9: vbf9(0xff) = CONST 
    0xbfb: vbfb = AND vbf9(0xff), vbf8
    0xbfd: JUMP v31a(0x321)

    Begin block 0x321
    prev=[0xbeb], succ=[]
    =================================
    0x322: v322(0x40) = CONST 
    0x324: v324 = MLOAD v322(0x40)
    0x327: v327(0xff) = CONST 
    0x329: v329 = AND v327(0xff), vbfb
    0x32a: v32a(0xff) = CONST 
    0x32c: v32c = AND v32a(0xff), v329
    0x32e: MSTORE v324, v32c
    0x32f: v32f(0x20) = CONST 
    0x331: v331 = ADD v32f(0x20), v324
    0x335: v335(0x40) = CONST 
    0x337: v337 = MLOAD v335(0x40)
    0x33a: v33a = SUB v331, v337
    0x33c: RETURN v337, v33a

}

function unpause()() public {
    Begin block 0x33d
    prev=[], succ=[0x345, 0x349]
    =================================
    0x33e: v33e = CALLVALUE 
    0x340: v340 = ISZERO v33e
    0x341: v341(0x349) = CONST 
    0x344: JUMPI v341(0x349), v340

    Begin block 0x345
    prev=[0x33d], succ=[]
    =================================
    0x345: v345(0x0) = CONST 
    0x348: REVERT v345(0x0), v345(0x0)

    Begin block 0x349
    prev=[0x33d], succ=[0xbfe]
    =================================
    0x34b: v34b(0x352) = CONST 
    0x34e: v34e(0xbfe) = CONST 
    0x351: JUMP v34e(0xbfe)

    Begin block 0xbfe
    prev=[0x349], succ=[0xc57, 0xc5b]
    =================================
    0xbff: vbff(0x0) = CONST 
    0xc02: vc02(0x0) = CONST 
    0xc05: vc05 = SLOAD vbff(0x0)
    0xc07: vc07(0x100) = CONST 
    0xc0a: vc0a(0x1) = EXP vc07(0x100), vc02(0x0)
    0xc0c: vc0c = DIV vc05, vc0a(0x1)
    0xc0d: vc0d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc22: vc22 = AND vc0d(0xffffffffffffffffffffffffffffffffffffffff), vc0c
    0xc23: vc23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc38: vc38 = AND vc23(0xffffffffffffffffffffffffffffffffffffffff), vc22
    0xc39: vc39 = CALLER 
    0xc3a: vc3a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4f: vc4f = AND vc3a(0xffffffffffffffffffffffffffffffffffffffff), vc39
    0xc50: vc50 = EQ vc4f, vc38
    0xc51: vc51 = ISZERO vc50
    0xc52: vc52 = ISZERO vc51
    0xc53: vc53(0xc5b) = CONST 
    0xc56: JUMPI vc53(0xc5b), vc52

    Begin block 0xc57
    prev=[0xbfe], succ=[]
    =================================
    0xc57: vc57(0x0) = CONST 
    0xc5a: REVERT vc57(0x0), vc57(0x0)

    Begin block 0xc5b
    prev=[0xbfe], succ=[0xc79, 0xc7d]
    =================================
    0xc5c: vc5c(0x1) = CONST 
    0xc5e: vc5e(0x0) = ISZERO vc5c(0x1)
    0xc5f: vc5f(0x1) = ISZERO vc5e(0x0)
    0xc60: vc60(0x0) = CONST 
    0xc62: vc62(0x14) = CONST 
    0xc65: vc65 = SLOAD vc60(0x0)
    0xc67: vc67(0x100) = CONST 
    0xc6a: vc6a(0x10000000000000000000000000000000000000000) = EXP vc67(0x100), vc62(0x14)
    0xc6c: vc6c = DIV vc65, vc6a(0x10000000000000000000000000000000000000000)
    0xc6d: vc6d(0xff) = CONST 
    0xc6f: vc6f = AND vc6d(0xff), vc6c
    0xc70: vc70 = ISZERO vc6f
    0xc71: vc71 = ISZERO vc70
    0xc72: vc72 = EQ vc71, vc5f(0x1)
    0xc73: vc73 = ISZERO vc72
    0xc74: vc74 = ISZERO vc73
    0xc75: vc75(0xc7d) = CONST 
    0xc78: JUMPI vc75(0xc7d), vc74

    Begin block 0xc79
    prev=[0xc5b], succ=[]
    =================================
    0xc79: vc79(0x0) = CONST 
    0xc7c: REVERT vc79(0x0), vc79(0x0)

    Begin block 0xc7d
    prev=[0xc5b], succ=[0x352]
    =================================
    0xc7e: vc7e(0x0) = CONST 
    0xc81: vc81(0x14) = CONST 
    0xc83: vc83(0x100) = CONST 
    0xc86: vc86(0x10000000000000000000000000000000000000000) = EXP vc83(0x100), vc81(0x14)
    0xc88: vc88 = SLOAD vc7e(0x0)
    0xc8a: vc8a(0xff) = CONST 
    0xc8c: vc8c(0xff0000000000000000000000000000000000000000) = MUL vc8a(0xff), vc86(0x10000000000000000000000000000000000000000)
    0xc8d: vc8d(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vc8c(0xff0000000000000000000000000000000000000000)
    0xc8e: vc8e = AND vc8d(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vc88
    0xc91: vc91(0x1) = ISZERO vc7e(0x0)
    0xc92: vc92(0x0) = ISZERO vc91(0x1)
    0xc93: vc93(0x0) = MUL vc92(0x0), vc86(0x10000000000000000000000000000000000000000)
    0xc94: vc94 = OR vc93(0x0), vc8e
    0xc96: SSTORE vc7e(0x0), vc94
    0xc98: vc98(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33) = CONST 
    0xcb9: vcb9(0x40) = CONST 
    0xcbb: vcbb = MLOAD vcb9(0x40)
    0xcbc: vcbc(0x40) = CONST 
    0xcbe: vcbe = MLOAD vcbc(0x40)
    0xcc1: vcc1 = SUB vcbb, vcbe
    0xcc3: LOG1 vcbe, vcc1, vc98(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33)
    0xcc4: vcc4(0x1) = CONST 
    0xcc9: JUMP v34b(0x352)

    Begin block 0x352
    prev=[0xc7d], succ=[]
    =================================
    0x353: v353(0x40) = CONST 
    0x355: v355 = MLOAD v353(0x40)
    0x358: v358 = ISZERO vcc4(0x1)
    0x359: v359 = ISZERO v358
    0x35a: v35a = ISZERO v359
    0x35b: v35b = ISZERO v35a
    0x35d: MSTORE v355, v35b
    0x35e: v35e(0x20) = CONST 
    0x360: v360 = ADD v35e(0x20), v355
    0x364: v364(0x40) = CONST 
    0x366: v366 = MLOAD v364(0x40)
    0x369: v369 = SUB v360, v366
    0x36b: RETURN v366, v369

}

function burn(uint256)() public {
    Begin block 0x36c
    prev=[], succ=[0x374, 0x378]
    =================================
    0x36d: v36d = CALLVALUE 
    0x36f: v36f = ISZERO v36d
    0x370: v370(0x378) = CONST 
    0x373: JUMPI v370(0x378), v36f

    Begin block 0x374
    prev=[0x36c], succ=[]
    =================================
    0x374: v374(0x0) = CONST 
    0x377: REVERT v374(0x0), v374(0x0)

    Begin block 0x378
    prev=[0x36c], succ=[0xcca]
    =================================
    0x37a: v37a(0x397) = CONST 
    0x37d: v37d(0x4) = CONST 
    0x380: v380 = CALLDATASIZE 
    0x381: v381 = SUB v380, v37d(0x4)
    0x383: v383 = ADD v37d(0x4), v381
    0x387: v387 = CALLDATALOAD v37d(0x4)
    0x389: v389(0x20) = CONST 
    0x38b: v38b(0x24) = ADD v389(0x20), v37d(0x4)
    0x393: v393(0xcca) = CONST 
    0x396: JUMP v393(0xcca)

    Begin block 0xcca
    prev=[0x378], succ=[0xd16, 0xd1a]
    =================================
    0xccb: vccb(0x0) = CONST 
    0xcce: vcce(0x6) = CONST 
    0xcd0: vcd0(0x0) = CONST 
    0xcd2: vcd2 = CALLER 
    0xcd3: vcd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce8: vce8 = AND vcd3(0xffffffffffffffffffffffffffffffffffffffff), vcd2
    0xce9: vce9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfe: vcfe = AND vce9(0xffffffffffffffffffffffffffffffffffffffff), vce8
    0xd00: MSTORE vcd0(0x0), vcfe
    0xd01: vd01(0x20) = CONST 
    0xd03: vd03(0x20) = ADD vd01(0x20), vcd0(0x0)
    0xd06: MSTORE vd03(0x20), vcce(0x6)
    0xd07: vd07(0x20) = CONST 
    0xd09: vd09(0x40) = ADD vd07(0x20), vd03(0x20)
    0xd0a: vd0a(0x0) = CONST 
    0xd0c: vd0c = SHA3 vd0a(0x0), vd09(0x40)
    0xd0d: vd0d = SLOAD vd0c
    0xd0e: vd0e = LT vd0d, v387
    0xd0f: vd0f = ISZERO vd0e
    0xd10: vd10 = ISZERO vd0f
    0xd11: vd11 = ISZERO vd10
    0xd12: vd12(0xd1a) = CONST 
    0xd15: JUMPI vd12(0xd1a), vd11

    Begin block 0xd16
    prev=[0xcca], succ=[]
    =================================
    0xd16: vd16(0x0) = CONST 
    0xd19: REVERT vd16(0x0), vd16(0x0)

    Begin block 0xd1a
    prev=[0xcca], succ=[0x397]
    =================================
    0xd1c: vd1c(0x6) = CONST 
    0xd1e: vd1e(0x0) = CONST 
    0xd20: vd20 = CALLER 
    0xd21: vd21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd36: vd36 = AND vd21(0xffffffffffffffffffffffffffffffffffffffff), vd20
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4c: vd4c = AND vd37(0xffffffffffffffffffffffffffffffffffffffff), vd36
    0xd4e: MSTORE vd1e(0x0), vd4c
    0xd4f: vd4f(0x20) = CONST 
    0xd51: vd51(0x20) = ADD vd4f(0x20), vd1e(0x0)
    0xd54: MSTORE vd51(0x20), vd1c(0x6)
    0xd55: vd55(0x20) = CONST 
    0xd57: vd57(0x40) = ADD vd55(0x20), vd51(0x20)
    0xd58: vd58(0x0) = CONST 
    0xd5a: vd5a = SHA3 vd58(0x0), vd57(0x40)
    0xd5b: vd5b(0x0) = CONST 
    0xd5f: vd5f = SLOAD vd5a
    0xd60: vd60 = SUB vd5f, v387
    0xd66: SSTORE vd5a, vd60
    0xd69: vd69(0x5) = CONST 
    0xd6b: vd6b(0x0) = CONST 
    0xd6f: vd6f = SLOAD vd69(0x5)
    0xd70: vd70 = SUB vd6f, v387
    0xd76: SSTORE vd69(0x5), vd70
    0xd78: vd78 = CALLER 
    0xd79: vd79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8e: vd8e = AND vd79(0xffffffffffffffffffffffffffffffffffffffff), vd78
    0xd8f: vd8f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xdb1: vdb1(0x40) = CONST 
    0xdb3: vdb3 = MLOAD vdb1(0x40)
    0xdb7: MSTORE vdb3, v387
    0xdb8: vdb8(0x20) = CONST 
    0xdba: vdba = ADD vdb8(0x20), vdb3
    0xdbe: vdbe(0x40) = CONST 
    0xdc0: vdc0 = MLOAD vdbe(0x40)
    0xdc3: vdc3 = SUB vdba, vdc0
    0xdc5: LOG2 vdc0, vdc3, vd8f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vd8e
    0xdc6: vdc6(0x1) = CONST 
    0xdcd: JUMP v37a(0x397)

    Begin block 0x397
    prev=[0xd1a], succ=[]
    =================================
    0x398: v398(0x40) = CONST 
    0x39a: v39a = MLOAD v398(0x40)
    0x39d: v39d = ISZERO vdc6(0x1)
    0x39e: v39e = ISZERO v39d
    0x39f: v39f = ISZERO v39e
    0x3a0: v3a0 = ISZERO v39f
    0x3a2: MSTORE v39a, v3a0
    0x3a3: v3a3(0x20) = CONST 
    0x3a5: v3a5 = ADD v3a3(0x20), v39a
    0x3a9: v3a9(0x40) = CONST 
    0x3ab: v3ab = MLOAD v3a9(0x40)
    0x3ae: v3ae = SUB v3a5, v3ab
    0x3b0: RETURN v3ab, v3ae

}

function paused()() public {
    Begin block 0x3b1
    prev=[], succ=[0x3b9, 0x3bd]
    =================================
    0x3b2: v3b2 = CALLVALUE 
    0x3b4: v3b4 = ISZERO v3b2
    0x3b5: v3b5(0x3bd) = CONST 
    0x3b8: JUMPI v3b5(0x3bd), v3b4

    Begin block 0x3b9
    prev=[0x3b1], succ=[]
    =================================
    0x3b9: v3b9(0x0) = CONST 
    0x3bc: REVERT v3b9(0x0), v3b9(0x0)

    Begin block 0x3bd
    prev=[0x3b1], succ=[0xdce]
    =================================
    0x3bf: v3bf(0x3c6) = CONST 
    0x3c2: v3c2(0xdce) = CONST 
    0x3c5: JUMP v3c2(0xdce)

    Begin block 0xdce
    prev=[0x3bd], succ=[0x3c6]
    =================================
    0xdcf: vdcf(0x0) = CONST 
    0xdd1: vdd1(0x14) = CONST 
    0xdd4: vdd4 = SLOAD vdcf(0x0)
    0xdd6: vdd6(0x100) = CONST 
    0xdd9: vdd9(0x10000000000000000000000000000000000000000) = EXP vdd6(0x100), vdd1(0x14)
    0xddb: vddb = DIV vdd4, vdd9(0x10000000000000000000000000000000000000000)
    0xddc: vddc(0xff) = CONST 
    0xdde: vdde = AND vddc(0xff), vddb
    0xde0: JUMP v3bf(0x3c6)

    Begin block 0x3c6
    prev=[0xdce], succ=[]
    =================================
    0x3c7: v3c7(0x40) = CONST 
    0x3c9: v3c9 = MLOAD v3c7(0x40)
    0x3cc: v3cc = ISZERO vdde
    0x3cd: v3cd = ISZERO v3cc
    0x3ce: v3ce = ISZERO v3cd
    0x3cf: v3cf = ISZERO v3ce
    0x3d1: MSTORE v3c9, v3cf
    0x3d2: v3d2(0x20) = CONST 
    0x3d4: v3d4 = ADD v3d2(0x20), v3c9
    0x3d8: v3d8(0x40) = CONST 
    0x3da: v3da = MLOAD v3d8(0x40)
    0x3dd: v3dd = SUB v3d4, v3da
    0x3df: RETURN v3da, v3dd

}

function balanceOf(address)() public {
    Begin block 0x3e0
    prev=[], succ=[0x3e8, 0x3ec]
    =================================
    0x3e1: v3e1 = CALLVALUE 
    0x3e3: v3e3 = ISZERO v3e1
    0x3e4: v3e4(0x3ec) = CONST 
    0x3e7: JUMPI v3e4(0x3ec), v3e3

    Begin block 0x3e8
    prev=[0x3e0], succ=[]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: REVERT v3e8(0x0), v3e8(0x0)

    Begin block 0x3ec
    prev=[0x3e0], succ=[0xde1]
    =================================
    0x3ee: v3ee(0x421) = CONST 
    0x3f1: v3f1(0x4) = CONST 
    0x3f4: v3f4 = CALLDATASIZE 
    0x3f5: v3f5 = SUB v3f4, v3f1(0x4)
    0x3f7: v3f7 = ADD v3f1(0x4), v3f5
    0x3fb: v3fb = CALLDATALOAD v3f1(0x4)
    0x3fc: v3fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x411: v411 = AND v3fc(0xffffffffffffffffffffffffffffffffffffffff), v3fb
    0x413: v413(0x20) = CONST 
    0x415: v415(0x24) = ADD v413(0x20), v3f1(0x4)
    0x41d: v41d(0xde1) = CONST 
    0x420: JUMP v41d(0xde1)

    Begin block 0xde1
    prev=[0x3ec], succ=[0x421]
    =================================
    0xde2: vde2(0x6) = CONST 
    0xde4: vde4(0x20) = CONST 
    0xde6: MSTORE vde4(0x20), vde2(0x6)
    0xde8: vde8(0x0) = CONST 
    0xdea: MSTORE vde8(0x0), v411
    0xdeb: vdeb(0x40) = CONST 
    0xded: vded(0x0) = CONST 
    0xdef: vdef = SHA3 vded(0x0), vdeb(0x40)
    0xdf0: vdf0(0x0) = CONST 
    0xdf6: vdf6 = SLOAD vdef
    0xdf8: JUMP v3ee(0x421)

    Begin block 0x421
    prev=[0xde1], succ=[]
    =================================
    0x422: v422(0x40) = CONST 
    0x424: v424 = MLOAD v422(0x40)
    0x428: MSTORE v424, vdf6
    0x429: v429(0x20) = CONST 
    0x42b: v42b = ADD v429(0x20), v424
    0x42f: v42f(0x40) = CONST 
    0x431: v431 = MLOAD v42f(0x40)
    0x434: v434 = SUB v42b, v431
    0x436: RETURN v431, v434

}

function currentSupply()() public {
    Begin block 0x437
    prev=[], succ=[0x43f, 0x443]
    =================================
    0x438: v438 = CALLVALUE 
    0x43a: v43a = ISZERO v438
    0x43b: v43b(0x443) = CONST 
    0x43e: JUMPI v43b(0x443), v43a

    Begin block 0x43f
    prev=[0x437], succ=[]
    =================================
    0x43f: v43f(0x0) = CONST 
    0x442: REVERT v43f(0x0), v43f(0x0)

    Begin block 0x443
    prev=[0x437], succ=[0xdf9]
    =================================
    0x445: v445(0x44c) = CONST 
    0x448: v448(0xdf9) = CONST 
    0x44b: JUMP v448(0xdf9)

    Begin block 0xdf9
    prev=[0x443], succ=[0x44c]
    =================================
    0xdfa: vdfa(0x5) = CONST 
    0xdfc: vdfc = SLOAD vdfa(0x5)
    0xdfe: JUMP v445(0x44c)

    Begin block 0x44c
    prev=[0xdf9], succ=[]
    =================================
    0x44d: v44d(0x40) = CONST 
    0x44f: v44f = MLOAD v44d(0x40)
    0x453: MSTORE v44f, vdfc
    0x454: v454(0x20) = CONST 
    0x456: v456 = ADD v454(0x20), v44f
    0x45a: v45a(0x40) = CONST 
    0x45c: v45c = MLOAD v45a(0x40)
    0x45f: v45f = SUB v456, v45c
    0x461: RETURN v45c, v45f

}

function unfreezeAccount(address)() public {
    Begin block 0x462
    prev=[], succ=[0x46a, 0x46e]
    =================================
    0x463: v463 = CALLVALUE 
    0x465: v465 = ISZERO v463
    0x466: v466(0x46e) = CONST 
    0x469: JUMPI v466(0x46e), v465

    Begin block 0x46a
    prev=[0x462], succ=[]
    =================================
    0x46a: v46a(0x0) = CONST 
    0x46d: REVERT v46a(0x0), v46a(0x0)

    Begin block 0x46e
    prev=[0x462], succ=[0xdff]
    =================================
    0x470: v470(0x4a3) = CONST 
    0x473: v473(0x4) = CONST 
    0x476: v476 = CALLDATASIZE 
    0x477: v477 = SUB v476, v473(0x4)
    0x479: v479 = ADD v473(0x4), v477
    0x47d: v47d = CALLDATALOAD v473(0x4)
    0x47e: v47e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x493: v493 = AND v47e(0xffffffffffffffffffffffffffffffffffffffff), v47d
    0x495: v495(0x20) = CONST 
    0x497: v497(0x24) = ADD v495(0x20), v473(0x4)
    0x49f: v49f(0xdff) = CONST 
    0x4a2: JUMP v49f(0xdff)

    Begin block 0xdff
    prev=[0x46e], succ=[0xe56, 0xe5a]
    =================================
    0xe00: ve00(0x0) = CONST 
    0xe04: ve04 = SLOAD ve00(0x0)
    0xe06: ve06(0x100) = CONST 
    0xe09: ve09(0x1) = EXP ve06(0x100), ve00(0x0)
    0xe0b: ve0b = DIV ve04, ve09(0x1)
    0xe0c: ve0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe21: ve21 = AND ve0c(0xffffffffffffffffffffffffffffffffffffffff), ve0b
    0xe22: ve22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe37: ve37 = AND ve22(0xffffffffffffffffffffffffffffffffffffffff), ve21
    0xe38: ve38 = CALLER 
    0xe39: ve39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4e: ve4e = AND ve39(0xffffffffffffffffffffffffffffffffffffffff), ve38
    0xe4f: ve4f = EQ ve4e, ve37
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51 = ISZERO ve50
    0xe52: ve52(0xe5a) = CONST 
    0xe55: JUMPI ve52(0xe5a), ve51

    Begin block 0xe56
    prev=[0xdff], succ=[]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe59: REVERT ve56(0x0), ve56(0x0)

    Begin block 0xe5a
    prev=[0xdff], succ=[0x4a3]
    =================================
    0xe5b: ve5b(0x0) = CONST 
    0xe5d: ve5d(0x8) = CONST 
    0xe5f: ve5f(0x0) = CONST 
    0xe62: ve62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe77: ve77 = AND ve62(0xffffffffffffffffffffffffffffffffffffffff), v493
    0xe78: ve78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8d: ve8d = AND ve78(0xffffffffffffffffffffffffffffffffffffffff), ve77
    0xe8f: MSTORE ve5f(0x0), ve8d
    0xe90: ve90(0x20) = CONST 
    0xe92: ve92(0x20) = ADD ve90(0x20), ve5f(0x0)
    0xe95: MSTORE ve92(0x20), ve5d(0x8)
    0xe96: ve96(0x20) = CONST 
    0xe98: ve98(0x40) = ADD ve96(0x20), ve92(0x20)
    0xe99: ve99(0x0) = CONST 
    0xe9b: ve9b = SHA3 ve99(0x0), ve98(0x40)
    0xe9c: ve9c(0x0) = CONST 
    0xe9e: ve9e(0x100) = CONST 
    0xea1: vea1(0x1) = EXP ve9e(0x100), ve9c(0x0)
    0xea3: vea3 = SLOAD ve9b
    0xea5: vea5(0xff) = CONST 
    0xea7: vea7(0xff) = MUL vea5(0xff), vea1(0x1)
    0xea8: vea8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vea7(0xff)
    0xea9: vea9 = AND vea8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vea3
    0xeac: veac(0x1) = ISZERO ve5b(0x0)
    0xead: vead(0x0) = ISZERO veac(0x1)
    0xeae: veae(0x0) = MUL vead(0x0), vea1(0x1)
    0xeaf: veaf = OR veae(0x0), vea9
    0xeb1: SSTORE ve9b, veaf
    0xeb3: veb3(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0xed5: ved5(0x0) = CONST 
    0xed7: ved7(0x40) = CONST 
    0xed9: ved9 = MLOAD ved7(0x40)
    0xedc: vedc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef1: vef1 = AND vedc(0xffffffffffffffffffffffffffffffffffffffff), v493
    0xef2: vef2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf07: vf07 = AND vef2(0xffffffffffffffffffffffffffffffffffffffff), vef1
    0xf09: MSTORE ved9, vf07
    0xf0a: vf0a(0x20) = CONST 
    0xf0c: vf0c = ADD vf0a(0x20), ved9
    0xf0e: vf0e(0x1) = ISZERO ved5(0x0)
    0xf0f: vf0f(0x0) = ISZERO vf0e(0x1)
    0xf10: vf10(0x1) = ISZERO vf0f(0x0)
    0xf11: vf11(0x0) = ISZERO vf10(0x1)
    0xf13: MSTORE vf0c, vf11(0x0)
    0xf14: vf14(0x20) = CONST 
    0xf16: vf16 = ADD vf14(0x20), vf0c
    0xf1b: vf1b(0x40) = CONST 
    0xf1d: vf1d = MLOAD vf1b(0x40)
    0xf20: vf20 = SUB vf16, vf1d
    0xf22: LOG1 vf1d, vf20, veb3(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0xf24: JUMP v470(0x4a3)

    Begin block 0x4a3
    prev=[0xe5a], succ=[]
    =================================
    0x4a4: STOP 

}

function mintToken(address,uint256)() public {
    Begin block 0x4a5
    prev=[], succ=[0x4ad, 0x4b1]
    =================================
    0x4a6: v4a6 = CALLVALUE 
    0x4a8: v4a8 = ISZERO v4a6
    0x4a9: v4a9(0x4b1) = CONST 
    0x4ac: JUMPI v4a9(0x4b1), v4a8

    Begin block 0x4ad
    prev=[0x4a5], succ=[]
    =================================
    0x4ad: v4ad(0x0) = CONST 
    0x4b0: REVERT v4ad(0x0), v4ad(0x0)

    Begin block 0x4b1
    prev=[0x4a5], succ=[0xf25]
    =================================
    0x4b3: v4b3(0x4f0) = CONST 
    0x4b6: v4b6(0x4) = CONST 
    0x4b9: v4b9 = CALLDATASIZE 
    0x4ba: v4ba = SUB v4b9, v4b6(0x4)
    0x4bc: v4bc = ADD v4b6(0x4), v4ba
    0x4c0: v4c0 = CALLDATALOAD v4b6(0x4)
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d6: v4d6 = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0x4d8: v4d8(0x20) = CONST 
    0x4da: v4da(0x24) = ADD v4d8(0x20), v4b6(0x4)
    0x4e0: v4e0 = CALLDATALOAD v4da(0x24)
    0x4e2: v4e2(0x20) = CONST 
    0x4e4: v4e4(0x44) = ADD v4e2(0x20), v4da(0x24)
    0x4ec: v4ec(0xf25) = CONST 
    0x4ef: JUMP v4ec(0xf25)

    Begin block 0xf25
    prev=[0x4b1], succ=[0xf7c, 0xf80]
    =================================
    0xf26: vf26(0x0) = CONST 
    0xf2a: vf2a = SLOAD vf26(0x0)
    0xf2c: vf2c(0x100) = CONST 
    0xf2f: vf2f(0x1) = EXP vf2c(0x100), vf26(0x0)
    0xf31: vf31 = DIV vf2a, vf2f(0x1)
    0xf32: vf32(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf47: vf47 = AND vf32(0xffffffffffffffffffffffffffffffffffffffff), vf31
    0xf48: vf48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf5d: vf5d = AND vf48(0xffffffffffffffffffffffffffffffffffffffff), vf47
    0xf5e: vf5e = CALLER 
    0xf5f: vf5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf74: vf74 = AND vf5f(0xffffffffffffffffffffffffffffffffffffffff), vf5e
    0xf75: vf75 = EQ vf74, vf5d
    0xf76: vf76 = ISZERO vf75
    0xf77: vf77 = ISZERO vf76
    0xf78: vf78(0xf80) = CONST 
    0xf7b: JUMPI vf78(0xf80), vf77

    Begin block 0xf7c
    prev=[0xf25], succ=[]
    =================================
    0xf7c: vf7c(0x0) = CONST 
    0xf7f: REVERT vf7c(0x0), vf7c(0x0)

    Begin block 0xf80
    prev=[0xf25], succ=[0xf91, 0xf95]
    =================================
    0xf82: vf82(0x5) = CONST 
    0xf84: vf84 = SLOAD vf82(0x5)
    0xf85: vf85 = ADD vf84, v4e0
    0xf86: vf86(0x4) = CONST 
    0xf88: vf88 = SLOAD vf86(0x4)
    0xf89: vf89 = LT vf88, vf85
    0xf8a: vf8a = ISZERO vf89
    0xf8b: vf8b = ISZERO vf8a
    0xf8c: vf8c = ISZERO vf8b
    0xf8d: vf8d(0xf95) = CONST 
    0xf90: JUMPI vf8d(0xf95), vf8c

    Begin block 0xf91
    prev=[0xf80], succ=[]
    =================================
    0xf91: vf91(0x0) = CONST 
    0xf94: REVERT vf91(0x0), vf91(0x0)

    Begin block 0xf95
    prev=[0xf80], succ=[0x4f0]
    =================================
    0xf97: vf97(0x6) = CONST 
    0xf99: vf99(0x0) = CONST 
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb1: vfb1 = AND vf9c(0xffffffffffffffffffffffffffffffffffffffff), v4d6
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), vfb1
    0xfc9: MSTORE vf99(0x0), vfc7
    0xfca: vfca(0x20) = CONST 
    0xfcc: vfcc(0x20) = ADD vfca(0x20), vf99(0x0)
    0xfcf: MSTORE vfcc(0x20), vf97(0x6)
    0xfd0: vfd0(0x20) = CONST 
    0xfd2: vfd2(0x40) = ADD vfd0(0x20), vfcc(0x20)
    0xfd3: vfd3(0x0) = CONST 
    0xfd5: vfd5 = SHA3 vfd3(0x0), vfd2(0x40)
    0xfd6: vfd6(0x0) = CONST 
    0xfda: vfda = SLOAD vfd5
    0xfdb: vfdb = ADD vfda, v4e0
    0xfe1: SSTORE vfd5, vfdb
    0xfe4: vfe4(0x5) = CONST 
    0xfe6: vfe6(0x0) = CONST 
    0xfea: vfea = SLOAD vfe4(0x5)
    0xfeb: vfeb = ADD vfea, v4e0
    0xff1: SSTORE vfe4(0x5), vfeb
    0xff3: vff3 = ADDRESS 
    0xff4: vff4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1009: v1009 = AND vff4(0xffffffffffffffffffffffffffffffffffffffff), vff3
    0x100a: v100a(0x0) = CONST 
    0x100c: v100c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x102e: v102e(0x40) = CONST 
    0x1030: v1030 = MLOAD v102e(0x40)
    0x1034: MSTORE v1030, v4e0
    0x1035: v1035(0x20) = CONST 
    0x1037: v1037 = ADD v1035(0x20), v1030
    0x103b: v103b(0x40) = CONST 
    0x103d: v103d = MLOAD v103b(0x40)
    0x1040: v1040 = SUB v1037, v103d
    0x1042: LOG3 v103d, v1040, v100c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v100a(0x0), v1009
    0x1044: v1044(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1059: v1059 = AND v1044(0xffffffffffffffffffffffffffffffffffffffff), v4d6
    0x105a: v105a = ADDRESS 
    0x105b: v105b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1070: v1070 = AND v105b(0xffffffffffffffffffffffffffffffffffffffff), v105a
    0x1071: v1071(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1093: v1093(0x40) = CONST 
    0x1095: v1095 = MLOAD v1093(0x40)
    0x1099: MSTORE v1095, v4e0
    0x109a: v109a(0x20) = CONST 
    0x109c: v109c = ADD v109a(0x20), v1095
    0x10a0: v10a0(0x40) = CONST 
    0x10a2: v10a2 = MLOAD v10a0(0x40)
    0x10a5: v10a5 = SUB v109c, v10a2
    0x10a7: LOG3 v10a2, v10a5, v1071(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1070, v1059
    0x10aa: JUMP v4b3(0x4f0)

    Begin block 0x4f0
    prev=[0xf95], succ=[]
    =================================
    0x4f1: STOP 

}

function burnFrom(address,uint256)() public {
    Begin block 0x4f2
    prev=[], succ=[0x4fa, 0x4fe]
    =================================
    0x4f3: v4f3 = CALLVALUE 
    0x4f5: v4f5 = ISZERO v4f3
    0x4f6: v4f6(0x4fe) = CONST 
    0x4f9: JUMPI v4f6(0x4fe), v4f5

    Begin block 0x4fa
    prev=[0x4f2], succ=[]
    =================================
    0x4fa: v4fa(0x0) = CONST 
    0x4fd: REVERT v4fa(0x0), v4fa(0x0)

    Begin block 0x4fe
    prev=[0x4f2], succ=[0x10ab]
    =================================
    0x500: v500(0x53d) = CONST 
    0x503: v503(0x4) = CONST 
    0x506: v506 = CALLDATASIZE 
    0x507: v507 = SUB v506, v503(0x4)
    0x509: v509 = ADD v503(0x4), v507
    0x50d: v50d = CALLDATALOAD v503(0x4)
    0x50e: v50e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x523: v523 = AND v50e(0xffffffffffffffffffffffffffffffffffffffff), v50d
    0x525: v525(0x20) = CONST 
    0x527: v527(0x24) = ADD v525(0x20), v503(0x4)
    0x52d: v52d = CALLDATALOAD v527(0x24)
    0x52f: v52f(0x20) = CONST 
    0x531: v531(0x44) = ADD v52f(0x20), v527(0x24)
    0x539: v539(0x10ab) = CONST 
    0x53c: JUMP v539(0x10ab)

    Begin block 0x10ab
    prev=[0x4fe], succ=[0x10f7, 0x10fb]
    =================================
    0x10ac: v10ac(0x0) = CONST 
    0x10af: v10af(0x6) = CONST 
    0x10b1: v10b1(0x0) = CONST 
    0x10b4: v10b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c9: v10c9 = AND v10b4(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x10ca: v10ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10df: v10df = AND v10ca(0xffffffffffffffffffffffffffffffffffffffff), v10c9
    0x10e1: MSTORE v10b1(0x0), v10df
    0x10e2: v10e2(0x20) = CONST 
    0x10e4: v10e4(0x20) = ADD v10e2(0x20), v10b1(0x0)
    0x10e7: MSTORE v10e4(0x20), v10af(0x6)
    0x10e8: v10e8(0x20) = CONST 
    0x10ea: v10ea(0x40) = ADD v10e8(0x20), v10e4(0x20)
    0x10eb: v10eb(0x0) = CONST 
    0x10ed: v10ed = SHA3 v10eb(0x0), v10ea(0x40)
    0x10ee: v10ee = SLOAD v10ed
    0x10ef: v10ef = LT v10ee, v52d
    0x10f0: v10f0 = ISZERO v10ef
    0x10f1: v10f1 = ISZERO v10f0
    0x10f2: v10f2 = ISZERO v10f1
    0x10f3: v10f3(0x10fb) = CONST 
    0x10f6: JUMPI v10f3(0x10fb), v10f2

    Begin block 0x10f7
    prev=[0x10ab], succ=[]
    =================================
    0x10f7: v10f7(0x0) = CONST 
    0x10fa: REVERT v10f7(0x0), v10f7(0x0)

    Begin block 0x10fb
    prev=[0x10ab], succ=[0x1182, 0x1186]
    =================================
    0x10fc: v10fc(0x7) = CONST 
    0x10fe: v10fe(0x0) = CONST 
    0x1101: v1101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1116: v1116 = AND v1101(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x1117: v1117(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x112c: v112c = AND v1117(0xffffffffffffffffffffffffffffffffffffffff), v1116
    0x112e: MSTORE v10fe(0x0), v112c
    0x112f: v112f(0x20) = CONST 
    0x1131: v1131(0x20) = ADD v112f(0x20), v10fe(0x0)
    0x1134: MSTORE v1131(0x20), v10fc(0x7)
    0x1135: v1135(0x20) = CONST 
    0x1137: v1137(0x40) = ADD v1135(0x20), v1131(0x20)
    0x1138: v1138(0x0) = CONST 
    0x113a: v113a = SHA3 v1138(0x0), v1137(0x40)
    0x113b: v113b(0x0) = CONST 
    0x113d: v113d = CALLER 
    0x113e: v113e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1153: v1153 = AND v113e(0xffffffffffffffffffffffffffffffffffffffff), v113d
    0x1154: v1154(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1169: v1169 = AND v1154(0xffffffffffffffffffffffffffffffffffffffff), v1153
    0x116b: MSTORE v113b(0x0), v1169
    0x116c: v116c(0x20) = CONST 
    0x116e: v116e(0x20) = ADD v116c(0x20), v113b(0x0)
    0x1171: MSTORE v116e(0x20), v113a
    0x1172: v1172(0x20) = CONST 
    0x1174: v1174(0x40) = ADD v1172(0x20), v116e(0x20)
    0x1175: v1175(0x0) = CONST 
    0x1177: v1177 = SHA3 v1175(0x0), v1174(0x40)
    0x1178: v1178 = SLOAD v1177
    0x117a: v117a = GT v52d, v1178
    0x117b: v117b = ISZERO v117a
    0x117c: v117c = ISZERO v117b
    0x117d: v117d = ISZERO v117c
    0x117e: v117e(0x1186) = CONST 
    0x1181: JUMPI v117e(0x1186), v117d

    Begin block 0x1182
    prev=[0x10fb], succ=[]
    =================================
    0x1182: v1182(0x0) = CONST 
    0x1185: REVERT v1182(0x0), v1182(0x0)

    Begin block 0x1186
    prev=[0x10fb], succ=[0x53d]
    =================================
    0x1188: v1188(0x6) = CONST 
    0x118a: v118a(0x0) = CONST 
    0x118d: v118d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a2: v11a2 = AND v118d(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x11a3: v11a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b8: v11b8 = AND v11a3(0xffffffffffffffffffffffffffffffffffffffff), v11a2
    0x11ba: MSTORE v118a(0x0), v11b8
    0x11bb: v11bb(0x20) = CONST 
    0x11bd: v11bd(0x20) = ADD v11bb(0x20), v118a(0x0)
    0x11c0: MSTORE v11bd(0x20), v1188(0x6)
    0x11c1: v11c1(0x20) = CONST 
    0x11c3: v11c3(0x40) = ADD v11c1(0x20), v11bd(0x20)
    0x11c4: v11c4(0x0) = CONST 
    0x11c6: v11c6 = SHA3 v11c4(0x0), v11c3(0x40)
    0x11c7: v11c7(0x0) = CONST 
    0x11cb: v11cb = SLOAD v11c6
    0x11cc: v11cc = SUB v11cb, v52d
    0x11d2: SSTORE v11c6, v11cc
    0x11d5: v11d5(0x7) = CONST 
    0x11d7: v11d7(0x0) = CONST 
    0x11da: v11da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ef: v11ef = AND v11da(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1207: MSTORE v11d7(0x0), v1205
    0x1208: v1208(0x20) = CONST 
    0x120a: v120a(0x20) = ADD v1208(0x20), v11d7(0x0)
    0x120d: MSTORE v120a(0x20), v11d5(0x7)
    0x120e: v120e(0x20) = CONST 
    0x1210: v1210(0x40) = ADD v120e(0x20), v120a(0x20)
    0x1211: v1211(0x0) = CONST 
    0x1213: v1213 = SHA3 v1211(0x0), v1210(0x40)
    0x1214: v1214(0x0) = CONST 
    0x1216: v1216 = CALLER 
    0x1217: v1217(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122c: v122c = AND v1217(0xffffffffffffffffffffffffffffffffffffffff), v1216
    0x122d: v122d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1242: v1242 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v122c
    0x1244: MSTORE v1214(0x0), v1242
    0x1245: v1245(0x20) = CONST 
    0x1247: v1247(0x20) = ADD v1245(0x20), v1214(0x0)
    0x124a: MSTORE v1247(0x20), v1213
    0x124b: v124b(0x20) = CONST 
    0x124d: v124d(0x40) = ADD v124b(0x20), v1247(0x20)
    0x124e: v124e(0x0) = CONST 
    0x1250: v1250 = SHA3 v124e(0x0), v124d(0x40)
    0x1251: v1251(0x0) = CONST 
    0x1255: v1255 = SLOAD v1250
    0x1256: v1256 = SUB v1255, v52d
    0x125c: SSTORE v1250, v1256
    0x125f: v125f(0x5) = CONST 
    0x1261: v1261(0x0) = CONST 
    0x1265: v1265 = SLOAD v125f(0x5)
    0x1266: v1266 = SUB v1265, v52d
    0x126c: SSTORE v125f(0x5), v1266
    0x126f: v126f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1284: v1284 = AND v126f(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x1285: v1285(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x12a7: v12a7(0x40) = CONST 
    0x12a9: v12a9 = MLOAD v12a7(0x40)
    0x12ad: MSTORE v12a9, v52d
    0x12ae: v12ae(0x20) = CONST 
    0x12b0: v12b0 = ADD v12ae(0x20), v12a9
    0x12b4: v12b4(0x40) = CONST 
    0x12b6: v12b6 = MLOAD v12b4(0x40)
    0x12b9: v12b9 = SUB v12b0, v12b6
    0x12bb: LOG2 v12b6, v12b9, v1285(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1284
    0x12bc: v12bc(0x1) = CONST 
    0x12c4: JUMP v500(0x53d)

    Begin block 0x53d
    prev=[0x1186], succ=[]
    =================================
    0x53e: v53e(0x40) = CONST 
    0x540: v540 = MLOAD v53e(0x40)
    0x543: v543 = ISZERO v12bc(0x1)
    0x544: v544 = ISZERO v543
    0x545: v545 = ISZERO v544
    0x546: v546 = ISZERO v545
    0x548: MSTORE v540, v546
    0x549: v549(0x20) = CONST 
    0x54b: v54b = ADD v549(0x20), v540
    0x54f: v54f(0x40) = CONST 
    0x551: v551 = MLOAD v54f(0x40)
    0x554: v554 = SUB v54b, v551
    0x556: RETURN v551, v554

}

function pause()() public {
    Begin block 0x557
    prev=[], succ=[0x55f, 0x563]
    =================================
    0x558: v558 = CALLVALUE 
    0x55a: v55a = ISZERO v558
    0x55b: v55b(0x563) = CONST 
    0x55e: JUMPI v55b(0x563), v55a

    Begin block 0x55f
    prev=[0x557], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x562: REVERT v55f(0x0), v55f(0x0)

    Begin block 0x563
    prev=[0x557], succ=[0x12c5]
    =================================
    0x565: v565(0x56c) = CONST 
    0x568: v568(0x12c5) = CONST 
    0x56b: JUMP v568(0x12c5)

    Begin block 0x12c5
    prev=[0x563], succ=[0x131e, 0x1322]
    =================================
    0x12c6: v12c6(0x0) = CONST 
    0x12c9: v12c9(0x0) = CONST 
    0x12cc: v12cc = SLOAD v12c6(0x0)
    0x12ce: v12ce(0x100) = CONST 
    0x12d1: v12d1(0x1) = EXP v12ce(0x100), v12c9(0x0)
    0x12d3: v12d3 = DIV v12cc, v12d1(0x1)
    0x12d4: v12d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e9: v12e9 = AND v12d4(0xffffffffffffffffffffffffffffffffffffffff), v12d3
    0x12ea: v12ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ff: v12ff = AND v12ea(0xffffffffffffffffffffffffffffffffffffffff), v12e9
    0x1300: v1300 = CALLER 
    0x1301: v1301(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1316: v1316 = AND v1301(0xffffffffffffffffffffffffffffffffffffffff), v1300
    0x1317: v1317 = EQ v1316, v12ff
    0x1318: v1318 = ISZERO v1317
    0x1319: v1319 = ISZERO v1318
    0x131a: v131a(0x1322) = CONST 
    0x131d: JUMPI v131a(0x1322), v1319

    Begin block 0x131e
    prev=[0x12c5], succ=[]
    =================================
    0x131e: v131e(0x0) = CONST 
    0x1321: REVERT v131e(0x0), v131e(0x0)

    Begin block 0x1322
    prev=[0x12c5], succ=[0x1340, 0x1344]
    =================================
    0x1323: v1323(0x0) = CONST 
    0x1325: v1325(0x1) = ISZERO v1323(0x0)
    0x1326: v1326(0x0) = ISZERO v1325(0x1)
    0x1327: v1327(0x0) = CONST 
    0x1329: v1329(0x14) = CONST 
    0x132c: v132c = SLOAD v1327(0x0)
    0x132e: v132e(0x100) = CONST 
    0x1331: v1331(0x10000000000000000000000000000000000000000) = EXP v132e(0x100), v1329(0x14)
    0x1333: v1333 = DIV v132c, v1331(0x10000000000000000000000000000000000000000)
    0x1334: v1334(0xff) = CONST 
    0x1336: v1336 = AND v1334(0xff), v1333
    0x1337: v1337 = ISZERO v1336
    0x1338: v1338 = ISZERO v1337
    0x1339: v1339 = EQ v1338, v1326(0x0)
    0x133a: v133a = ISZERO v1339
    0x133b: v133b = ISZERO v133a
    0x133c: v133c(0x1344) = CONST 
    0x133f: JUMPI v133c(0x1344), v133b

    Begin block 0x1340
    prev=[0x1322], succ=[]
    =================================
    0x1340: v1340(0x0) = CONST 
    0x1343: REVERT v1340(0x0), v1340(0x0)

    Begin block 0x1344
    prev=[0x1322], succ=[0x56c]
    =================================
    0x1345: v1345(0x1) = CONST 
    0x1347: v1347(0x0) = CONST 
    0x1349: v1349(0x14) = CONST 
    0x134b: v134b(0x100) = CONST 
    0x134e: v134e(0x10000000000000000000000000000000000000000) = EXP v134b(0x100), v1349(0x14)
    0x1350: v1350 = SLOAD v1347(0x0)
    0x1352: v1352(0xff) = CONST 
    0x1354: v1354(0xff0000000000000000000000000000000000000000) = MUL v1352(0xff), v134e(0x10000000000000000000000000000000000000000)
    0x1355: v1355(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1354(0xff0000000000000000000000000000000000000000)
    0x1356: v1356 = AND v1355(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1350
    0x1359: v1359(0x0) = ISZERO v1345(0x1)
    0x135a: v135a(0x1) = ISZERO v1359(0x0)
    0x135b: v135b(0x10000000000000000000000000000000000000000) = MUL v135a(0x1), v134e(0x10000000000000000000000000000000000000000)
    0x135c: v135c = OR v135b(0x10000000000000000000000000000000000000000), v1356
    0x135e: SSTORE v1347(0x0), v135c
    0x1360: v1360(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625) = CONST 
    0x1381: v1381(0x40) = CONST 
    0x1383: v1383 = MLOAD v1381(0x40)
    0x1384: v1384(0x40) = CONST 
    0x1386: v1386 = MLOAD v1384(0x40)
    0x1389: v1389 = SUB v1383, v1386
    0x138b: LOG1 v1386, v1389, v1360(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625)
    0x138c: v138c(0x1) = CONST 
    0x1391: JUMP v565(0x56c)

    Begin block 0x56c
    prev=[0x1344], succ=[]
    =================================
    0x56d: v56d(0x40) = CONST 
    0x56f: v56f = MLOAD v56d(0x40)
    0x572: v572 = ISZERO v138c(0x1)
    0x573: v573 = ISZERO v572
    0x574: v574 = ISZERO v573
    0x575: v575 = ISZERO v574
    0x577: MSTORE v56f, v575
    0x578: v578(0x20) = CONST 
    0x57a: v57a = ADD v578(0x20), v56f
    0x57e: v57e(0x40) = CONST 
    0x580: v580 = MLOAD v57e(0x40)
    0x583: v583 = SUB v57a, v580
    0x585: RETURN v580, v583

}

function owner()() public {
    Begin block 0x586
    prev=[], succ=[0x58e, 0x592]
    =================================
    0x587: v587 = CALLVALUE 
    0x589: v589 = ISZERO v587
    0x58a: v58a(0x592) = CONST 
    0x58d: JUMPI v58a(0x592), v589

    Begin block 0x58e
    prev=[0x586], succ=[]
    =================================
    0x58e: v58e(0x0) = CONST 
    0x591: REVERT v58e(0x0), v58e(0x0)

    Begin block 0x592
    prev=[0x586], succ=[0x1392]
    =================================
    0x594: v594(0x59b) = CONST 
    0x597: v597(0x1392) = CONST 
    0x59a: JUMP v597(0x1392)

    Begin block 0x1392
    prev=[0x592], succ=[0x59b]
    =================================
    0x1393: v1393(0x0) = CONST 
    0x1397: v1397 = SLOAD v1393(0x0)
    0x1399: v1399(0x100) = CONST 
    0x139c: v139c(0x1) = EXP v1399(0x100), v1393(0x0)
    0x139e: v139e = DIV v1397, v139c(0x1)
    0x139f: v139f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b4: v13b4 = AND v139f(0xffffffffffffffffffffffffffffffffffffffff), v139e
    0x13b6: JUMP v594(0x59b)

    Begin block 0x59b
    prev=[0x1392], succ=[]
    =================================
    0x59c: v59c(0x40) = CONST 
    0x59e: v59e = MLOAD v59c(0x40)
    0x5a1: v5a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b6: v5b6 = AND v5a1(0xffffffffffffffffffffffffffffffffffffffff), v13b4
    0x5b7: v5b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5cc: v5cc = AND v5b7(0xffffffffffffffffffffffffffffffffffffffff), v5b6
    0x5ce: MSTORE v59e, v5cc
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1 = ADD v5cf(0x20), v59e
    0x5d5: v5d5(0x40) = CONST 
    0x5d7: v5d7 = MLOAD v5d5(0x40)
    0x5da: v5da = SUB v5d1, v5d7
    0x5dc: RETURN v5d7, v5da

}

function symbol()() public {
    Begin block 0x5dd
    prev=[], succ=[0x5e5, 0x5e9]
    =================================
    0x5de: v5de = CALLVALUE 
    0x5e0: v5e0 = ISZERO v5de
    0x5e1: v5e1(0x5e9) = CONST 
    0x5e4: JUMPI v5e1(0x5e9), v5e0

    Begin block 0x5e5
    prev=[0x5dd], succ=[]
    =================================
    0x5e5: v5e5(0x0) = CONST 
    0x5e8: REVERT v5e5(0x0), v5e5(0x0)

    Begin block 0x5e9
    prev=[0x5dd], succ=[0x5f2]
    =================================
    0x5eb: v5eb(0x5f2) = CONST 
    0x5ee: v5ee(0x13b7) = CONST 
    0x5f1: v5f1_0, v5f1_1 = CALLPRIVATE v5ee(0x13b7), v5eb(0x5f2)

    Begin block 0x5f2
    prev=[0x5e9], succ=[0x617]
    =================================
    0x5f3: v5f3(0x40) = CONST 
    0x5f5: v5f5 = MLOAD v5f3(0x40)
    0x5f8: v5f8(0x20) = CONST 
    0x5fa: v5fa = ADD v5f8(0x20), v5f5
    0x5fd: v5fd = SUB v5fa, v5f5
    0x5ff: MSTORE v5f5, v5fd
    0x603: v603 = MLOAD v5f1_0
    0x605: MSTORE v5fa, v603
    0x606: v606(0x20) = CONST 
    0x608: v608 = ADD v606(0x20), v5fa
    0x60c: v60c = MLOAD v5f1_0
    0x60e: v60e(0x20) = CONST 
    0x610: v610 = ADD v60e(0x20), v5f1_0
    0x615: v615(0x0) = CONST 
    0x4a1a: v4a1a(0x617) = CONST 
    0x4a3a: JUMP v4a1a(0x617)

    Begin block 0x617
    prev=[0x5f2, 0x620], succ=[0x620, 0x632]
    =================================
    0x617_0x0: v617_0 = PHI v615(0x0), v62b
    0x61a: v61a = LT v617_0, v60c
    0x61b: v61b = ISZERO v61a
    0x61c: v61c(0x632) = CONST 
    0x61f: JUMPI v61c(0x632), v61b

    Begin block 0x620
    prev=[0x617], succ=[0x617]
    =================================
    0x620_0x0: v620_0 = PHI v615(0x0), v62b
    0x622: v622 = ADD v610, v620_0
    0x623: v623 = MLOAD v622
    0x626: v626 = ADD v608, v620_0
    0x627: MSTORE v626, v623
    0x628: v628(0x20) = CONST 
    0x62b: v62b = ADD v620_0, v628(0x20)
    0x62e: v62e(0x617) = CONST 
    0x631: JUMP v62e(0x617)

    Begin block 0x632
    prev=[0x617], succ=[0x646, 0x65f]
    =================================
    0x63b: v63b = ADD v60c, v608
    0x63d: v63d(0x1f) = CONST 
    0x63f: v63f = AND v63d(0x1f), v60c
    0x641: v641 = ISZERO v63f
    0x642: v642(0x65f) = CONST 
    0x645: JUMPI v642(0x65f), v641

    Begin block 0x646
    prev=[0x632], succ=[0x65f]
    =================================
    0x648: v648 = SUB v63b, v63f
    0x64a: v64a = MLOAD v648
    0x64b: v64b(0x1) = CONST 
    0x64e: v64e(0x20) = CONST 
    0x650: v650 = SUB v64e(0x20), v63f
    0x651: v651(0x100) = CONST 
    0x654: v654 = EXP v651(0x100), v650
    0x655: v655 = SUB v654, v64b(0x1)
    0x656: v656 = NOT v655
    0x657: v657 = AND v656, v64a
    0x659: MSTORE v648, v657
    0x65a: v65a(0x20) = CONST 
    0x65c: v65c = ADD v65a(0x20), v648
    0x541a: v541a(0x65f) = CONST 
    0x543a: JUMP v541a(0x65f)

    Begin block 0x65f
    prev=[0x632, 0x646], succ=[]
    =================================
    0x65f_0x1: v65f_1 = PHI v63b, v65c
    0x665: v665(0x40) = CONST 
    0x667: v667 = MLOAD v665(0x40)
    0x66a: v66a = SUB v65f_1, v667
    0x66c: RETURN v667, v66a

}

function transfer(address,uint256)() public {
    Begin block 0x66d
    prev=[], succ=[0x675, 0x679]
    =================================
    0x66e: v66e = CALLVALUE 
    0x670: v670 = ISZERO v66e
    0x671: v671(0x679) = CONST 
    0x674: JUMPI v671(0x679), v670

    Begin block 0x675
    prev=[0x66d], succ=[]
    =================================
    0x675: v675(0x0) = CONST 
    0x678: REVERT v675(0x0), v675(0x0)

    Begin block 0x679
    prev=[0x66d], succ=[0x1455]
    =================================
    0x67b: v67b(0x6b8) = CONST 
    0x67e: v67e(0x4) = CONST 
    0x681: v681 = CALLDATASIZE 
    0x682: v682 = SUB v681, v67e(0x4)
    0x684: v684 = ADD v67e(0x4), v682
    0x688: v688 = CALLDATALOAD v67e(0x4)
    0x689: v689(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69e: v69e = AND v689(0xffffffffffffffffffffffffffffffffffffffff), v688
    0x6a0: v6a0(0x20) = CONST 
    0x6a2: v6a2(0x24) = ADD v6a0(0x20), v67e(0x4)
    0x6a8: v6a8 = CALLDATALOAD v6a2(0x24)
    0x6aa: v6aa(0x20) = CONST 
    0x6ac: v6ac(0x44) = ADD v6aa(0x20), v6a2(0x24)
    0x6b4: v6b4(0x1455) = CONST 
    0x6b7: JUMP v6b4(0x1455)

    Begin block 0x1455
    prev=[0x679], succ=[0x1474, 0x1478]
    =================================
    0x1456: v1456(0x0) = CONST 
    0x1459: v1459(0x1) = ISZERO v1456(0x0)
    0x145a: v145a(0x0) = ISZERO v1459(0x1)
    0x145b: v145b(0x0) = CONST 
    0x145d: v145d(0x14) = CONST 
    0x1460: v1460 = SLOAD v145b(0x0)
    0x1462: v1462(0x100) = CONST 
    0x1465: v1465(0x10000000000000000000000000000000000000000) = EXP v1462(0x100), v145d(0x14)
    0x1467: v1467 = DIV v1460, v1465(0x10000000000000000000000000000000000000000)
    0x1468: v1468(0xff) = CONST 
    0x146a: v146a = AND v1468(0xff), v1467
    0x146b: v146b = ISZERO v146a
    0x146c: v146c = ISZERO v146b
    0x146d: v146d = EQ v146c, v145a(0x0)
    0x146e: v146e = ISZERO v146d
    0x146f: v146f = ISZERO v146e
    0x1470: v1470(0x1478) = CONST 
    0x1473: JUMPI v1470(0x1478), v146f

    Begin block 0x1474
    prev=[0x1455], succ=[]
    =================================
    0x1474: v1474(0x0) = CONST 
    0x1477: REVERT v1474(0x0), v1474(0x0)

    Begin block 0x1478
    prev=[0x1455], succ=[0x1483]
    =================================
    0x1479: v1479(0x1483) = CONST 
    0x147c: v147c = CALLER 
    0x147f: v147f(0x1819) = CONST 
    0x1482: CALLPRIVATE v147f(0x1819), v6a8, v69e, v147c, v1479(0x1483)

    Begin block 0x1483
    prev=[0x1478], succ=[0x6b8]
    =================================
    0x1484: v1484(0x1) = CONST 
    0x148c: JUMP v67b(0x6b8)

    Begin block 0x6b8
    prev=[0x1483], succ=[]
    =================================
    0x6b9: v6b9(0x40) = CONST 
    0x6bb: v6bb = MLOAD v6b9(0x40)
    0x6be: v6be = ISZERO v1484(0x1)
    0x6bf: v6bf = ISZERO v6be
    0x6c0: v6c0 = ISZERO v6bf
    0x6c1: v6c1 = ISZERO v6c0
    0x6c3: MSTORE v6bb, v6c1
    0x6c4: v6c4(0x20) = CONST 
    0x6c6: v6c6 = ADD v6c4(0x20), v6bb
    0x6ca: v6ca(0x40) = CONST 
    0x6cc: v6cc = MLOAD v6ca(0x40)
    0x6cf: v6cf = SUB v6c6, v6cc
    0x6d1: RETURN v6cc, v6cf

}

function frozenAccount(address)() public {
    Begin block 0x6d2
    prev=[], succ=[0x6da, 0x6de]
    =================================
    0x6d3: v6d3 = CALLVALUE 
    0x6d5: v6d5 = ISZERO v6d3
    0x6d6: v6d6(0x6de) = CONST 
    0x6d9: JUMPI v6d6(0x6de), v6d5

    Begin block 0x6da
    prev=[0x6d2], succ=[]
    =================================
    0x6da: v6da(0x0) = CONST 
    0x6dd: REVERT v6da(0x0), v6da(0x0)

    Begin block 0x6de
    prev=[0x6d2], succ=[0x148d]
    =================================
    0x6e0: v6e0(0x713) = CONST 
    0x6e3: v6e3(0x4) = CONST 
    0x6e6: v6e6 = CALLDATASIZE 
    0x6e7: v6e7 = SUB v6e6, v6e3(0x4)
    0x6e9: v6e9 = ADD v6e3(0x4), v6e7
    0x6ed: v6ed = CALLDATALOAD v6e3(0x4)
    0x6ee: v6ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x703: v703 = AND v6ee(0xffffffffffffffffffffffffffffffffffffffff), v6ed
    0x705: v705(0x20) = CONST 
    0x707: v707(0x24) = ADD v705(0x20), v6e3(0x4)
    0x70f: v70f(0x148d) = CONST 
    0x712: JUMP v70f(0x148d)

    Begin block 0x148d
    prev=[0x6de], succ=[0x713]
    =================================
    0x148e: v148e(0x8) = CONST 
    0x1490: v1490(0x20) = CONST 
    0x1492: MSTORE v1490(0x20), v148e(0x8)
    0x1494: v1494(0x0) = CONST 
    0x1496: MSTORE v1494(0x0), v703
    0x1497: v1497(0x40) = CONST 
    0x1499: v1499(0x0) = CONST 
    0x149b: v149b = SHA3 v1499(0x0), v1497(0x40)
    0x149c: v149c(0x0) = CONST 
    0x14a0: v14a0 = SLOAD v149b
    0x14a2: v14a2(0x100) = CONST 
    0x14a5: v14a5(0x1) = EXP v14a2(0x100), v149c(0x0)
    0x14a7: v14a7 = DIV v14a0, v14a5(0x1)
    0x14a8: v14a8(0xff) = CONST 
    0x14aa: v14aa = AND v14a8(0xff), v14a7
    0x14ac: JUMP v6e0(0x713)

    Begin block 0x713
    prev=[0x148d], succ=[]
    =================================
    0x714: v714(0x40) = CONST 
    0x716: v716 = MLOAD v714(0x40)
    0x719: v719 = ISZERO v14aa
    0x71a: v71a = ISZERO v719
    0x71b: v71b = ISZERO v71a
    0x71c: v71c = ISZERO v71b
    0x71e: MSTORE v716, v71c
    0x71f: v71f(0x20) = CONST 
    0x721: v721 = ADD v71f(0x20), v716
    0x725: v725(0x40) = CONST 
    0x727: v727 = MLOAD v725(0x40)
    0x72a: v72a = SUB v721, v727
    0x72c: RETURN v727, v72a

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x72d
    prev=[], succ=[0x735, 0x739]
    =================================
    0x72e: v72e = CALLVALUE 
    0x730: v730 = ISZERO v72e
    0x731: v731(0x739) = CONST 
    0x734: JUMPI v731(0x739), v730

    Begin block 0x735
    prev=[0x72d], succ=[]
    =================================
    0x735: v735(0x0) = CONST 
    0x738: REVERT v735(0x0), v735(0x0)

    Begin block 0x739
    prev=[0x72d], succ=[0x7be]
    =================================
    0x73b: v73b(0x7be) = CONST 
    0x73e: v73e(0x4) = CONST 
    0x741: v741 = CALLDATASIZE 
    0x742: v742 = SUB v741, v73e(0x4)
    0x744: v744 = ADD v73e(0x4), v742
    0x748: v748 = CALLDATALOAD v73e(0x4)
    0x749: v749(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75e: v75e = AND v749(0xffffffffffffffffffffffffffffffffffffffff), v748
    0x760: v760(0x20) = CONST 
    0x762: v762(0x24) = ADD v760(0x20), v73e(0x4)
    0x768: v768 = CALLDATALOAD v762(0x24)
    0x76a: v76a(0x20) = CONST 
    0x76c: v76c(0x44) = ADD v76a(0x20), v762(0x24)
    0x772: v772 = CALLDATALOAD v76c(0x44)
    0x774: v774(0x20) = CONST 
    0x776: v776(0x64) = ADD v774(0x20), v76c(0x44)
    0x779: v779 = ADD v73e(0x4), v772
    0x77b: v77b = CALLDATALOAD v779
    0x77d: v77d(0x20) = CONST 
    0x77f: v77f = ADD v77d(0x20), v779
    0x783: v783(0x1f) = CONST 
    0x785: v785 = ADD v783(0x1f), v77b
    0x786: v786(0x20) = CONST 
    0x78a: v78a = DIV v785, v786(0x20)
    0x78b: v78b = MUL v78a, v786(0x20)
    0x78c: v78c(0x20) = CONST 
    0x78e: v78e = ADD v78c(0x20), v78b
    0x78f: v78f(0x40) = CONST 
    0x791: v791 = MLOAD v78f(0x40)
    0x794: v794 = ADD v791, v78e
    0x795: v795(0x40) = CONST 
    0x797: MSTORE v795(0x40), v794
    0x79f: MSTORE v791, v77b
    0x7a0: v7a0(0x20) = CONST 
    0x7a2: v7a2 = ADD v7a0(0x20), v791
    0x7a8: CALLDATACOPY v7a2, v77f, v77b
    0x7aa: v7aa = ADD v7a2, v77b
    0x7ba: v7ba(0x14ad) = CONST 
    0x7bd: v7bd_0 = CALLPRIVATE v7ba(0x14ad), v791, v768, v75e, v73b(0x7be)

    Begin block 0x7be
    prev=[0x739], succ=[]
    =================================
    0x7bf: v7bf(0x40) = CONST 
    0x7c1: v7c1 = MLOAD v7bf(0x40)
    0x7c4: v7c4 = ISZERO v7bd_0
    0x7c5: v7c5 = ISZERO v7c4
    0x7c6: v7c6 = ISZERO v7c5
    0x7c7: v7c7 = ISZERO v7c6
    0x7c9: MSTORE v7c1, v7c7
    0x7ca: v7ca(0x20) = CONST 
    0x7cc: v7cc = ADD v7ca(0x20), v7c1
    0x7d0: v7d0(0x40) = CONST 
    0x7d2: v7d2 = MLOAD v7d0(0x40)
    0x7d5: v7d5 = SUB v7cc, v7d2
    0x7d7: RETURN v7d2, v7d5

}

function allowance(address,address)() public {
    Begin block 0x7d8
    prev=[], succ=[0x7e0, 0x7e4]
    =================================
    0x7d9: v7d9 = CALLVALUE 
    0x7db: v7db = ISZERO v7d9
    0x7dc: v7dc(0x7e4) = CONST 
    0x7df: JUMPI v7dc(0x7e4), v7db

    Begin block 0x7e0
    prev=[0x7d8], succ=[]
    =================================
    0x7e0: v7e0(0x0) = CONST 
    0x7e3: REVERT v7e0(0x0), v7e0(0x0)

    Begin block 0x7e4
    prev=[0x7d8], succ=[0x1630]
    =================================
    0x7e6: v7e6(0x839) = CONST 
    0x7e9: v7e9(0x4) = CONST 
    0x7ec: v7ec = CALLDATASIZE 
    0x7ed: v7ed = SUB v7ec, v7e9(0x4)
    0x7ef: v7ef = ADD v7e9(0x4), v7ed
    0x7f3: v7f3 = CALLDATALOAD v7e9(0x4)
    0x7f4: v7f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x809: v809 = AND v7f4(0xffffffffffffffffffffffffffffffffffffffff), v7f3
    0x80b: v80b(0x20) = CONST 
    0x80d: v80d(0x24) = ADD v80b(0x20), v7e9(0x4)
    0x813: v813 = CALLDATALOAD v80d(0x24)
    0x814: v814(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x829: v829 = AND v814(0xffffffffffffffffffffffffffffffffffffffff), v813
    0x82b: v82b(0x20) = CONST 
    0x82d: v82d(0x44) = ADD v82b(0x20), v80d(0x24)
    0x835: v835(0x1630) = CONST 
    0x838: JUMP v835(0x1630)

    Begin block 0x1630
    prev=[0x7e4], succ=[0x839]
    =================================
    0x1631: v1631(0x7) = CONST 
    0x1633: v1633(0x20) = CONST 
    0x1635: MSTORE v1633(0x20), v1631(0x7)
    0x1637: v1637(0x0) = CONST 
    0x1639: MSTORE v1637(0x0), v809
    0x163a: v163a(0x40) = CONST 
    0x163c: v163c(0x0) = CONST 
    0x163e: v163e = SHA3 v163c(0x0), v163a(0x40)
    0x163f: v163f(0x20) = CONST 
    0x1641: MSTORE v163f(0x20), v163e
    0x1643: v1643(0x0) = CONST 
    0x1645: MSTORE v1643(0x0), v829
    0x1646: v1646(0x40) = CONST 
    0x1648: v1648(0x0) = CONST 
    0x164a: v164a = SHA3 v1648(0x0), v1646(0x40)
    0x164b: v164b(0x0) = CONST 
    0x1652: v1652 = SLOAD v164a
    0x1654: JUMP v7e6(0x839)

    Begin block 0x839
    prev=[0x1630], succ=[]
    =================================
    0x83a: v83a(0x40) = CONST 
    0x83c: v83c = MLOAD v83a(0x40)
    0x840: MSTORE v83c, v1652
    0x841: v841(0x20) = CONST 
    0x843: v843 = ADD v841(0x20), v83c
    0x847: v847(0x40) = CONST 
    0x849: v849 = MLOAD v847(0x40)
    0x84c: v84c = SUB v843, v849
    0x84e: RETURN v849, v84c

}

function freezeAccount(address)() public {
    Begin block 0x84f
    prev=[], succ=[0x857, 0x85b]
    =================================
    0x850: v850 = CALLVALUE 
    0x852: v852 = ISZERO v850
    0x853: v853(0x85b) = CONST 
    0x856: JUMPI v853(0x85b), v852

    Begin block 0x857
    prev=[0x84f], succ=[]
    =================================
    0x857: v857(0x0) = CONST 
    0x85a: REVERT v857(0x0), v857(0x0)

    Begin block 0x85b
    prev=[0x84f], succ=[0x1655]
    =================================
    0x85d: v85d(0x890) = CONST 
    0x860: v860(0x4) = CONST 
    0x863: v863 = CALLDATASIZE 
    0x864: v864 = SUB v863, v860(0x4)
    0x866: v866 = ADD v860(0x4), v864
    0x86a: v86a = CALLDATALOAD v860(0x4)
    0x86b: v86b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x880: v880 = AND v86b(0xffffffffffffffffffffffffffffffffffffffff), v86a
    0x882: v882(0x20) = CONST 
    0x884: v884(0x24) = ADD v882(0x20), v860(0x4)
    0x88c: v88c(0x1655) = CONST 
    0x88f: JUMP v88c(0x1655)

    Begin block 0x1655
    prev=[0x85b], succ=[0x16ac, 0x16b0]
    =================================
    0x1656: v1656(0x0) = CONST 
    0x165a: v165a = SLOAD v1656(0x0)
    0x165c: v165c(0x100) = CONST 
    0x165f: v165f(0x1) = EXP v165c(0x100), v1656(0x0)
    0x1661: v1661 = DIV v165a, v165f(0x1)
    0x1662: v1662(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1677: v1677 = AND v1662(0xffffffffffffffffffffffffffffffffffffffff), v1661
    0x1678: v1678(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x168d: v168d = AND v1678(0xffffffffffffffffffffffffffffffffffffffff), v1677
    0x168e: v168e = CALLER 
    0x168f: v168f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a4: v16a4 = AND v168f(0xffffffffffffffffffffffffffffffffffffffff), v168e
    0x16a5: v16a5 = EQ v16a4, v168d
    0x16a6: v16a6 = ISZERO v16a5
    0x16a7: v16a7 = ISZERO v16a6
    0x16a8: v16a8(0x16b0) = CONST 
    0x16ab: JUMPI v16a8(0x16b0), v16a7

    Begin block 0x16ac
    prev=[0x1655], succ=[]
    =================================
    0x16ac: v16ac(0x0) = CONST 
    0x16af: REVERT v16ac(0x0), v16ac(0x0)

    Begin block 0x16b0
    prev=[0x1655], succ=[0x890]
    =================================
    0x16b1: v16b1(0x1) = CONST 
    0x16b3: v16b3(0x8) = CONST 
    0x16b5: v16b5(0x0) = CONST 
    0x16b8: v16b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16cd: v16cd = AND v16b8(0xffffffffffffffffffffffffffffffffffffffff), v880
    0x16ce: v16ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e3: v16e3 = AND v16ce(0xffffffffffffffffffffffffffffffffffffffff), v16cd
    0x16e5: MSTORE v16b5(0x0), v16e3
    0x16e6: v16e6(0x20) = CONST 
    0x16e8: v16e8(0x20) = ADD v16e6(0x20), v16b5(0x0)
    0x16eb: MSTORE v16e8(0x20), v16b3(0x8)
    0x16ec: v16ec(0x20) = CONST 
    0x16ee: v16ee(0x40) = ADD v16ec(0x20), v16e8(0x20)
    0x16ef: v16ef(0x0) = CONST 
    0x16f1: v16f1 = SHA3 v16ef(0x0), v16ee(0x40)
    0x16f2: v16f2(0x0) = CONST 
    0x16f4: v16f4(0x100) = CONST 
    0x16f7: v16f7(0x1) = EXP v16f4(0x100), v16f2(0x0)
    0x16f9: v16f9 = SLOAD v16f1
    0x16fb: v16fb(0xff) = CONST 
    0x16fd: v16fd(0xff) = MUL v16fb(0xff), v16f7(0x1)
    0x16fe: v16fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v16fd(0xff)
    0x16ff: v16ff = AND v16fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v16f9
    0x1702: v1702(0x0) = ISZERO v16b1(0x1)
    0x1703: v1703(0x1) = ISZERO v1702(0x0)
    0x1704: v1704(0x1) = MUL v1703(0x1), v16f7(0x1)
    0x1705: v1705 = OR v1704(0x1), v16ff
    0x1707: SSTORE v16f1, v1705
    0x1709: v1709(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5) = CONST 
    0x172b: v172b(0x1) = CONST 
    0x172d: v172d(0x40) = CONST 
    0x172f: v172f = MLOAD v172d(0x40)
    0x1732: v1732(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1747: v1747 = AND v1732(0xffffffffffffffffffffffffffffffffffffffff), v880
    0x1748: v1748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x175d: v175d = AND v1748(0xffffffffffffffffffffffffffffffffffffffff), v1747
    0x175f: MSTORE v172f, v175d
    0x1760: v1760(0x20) = CONST 
    0x1762: v1762 = ADD v1760(0x20), v172f
    0x1764: v1764(0x0) = ISZERO v172b(0x1)
    0x1765: v1765(0x1) = ISZERO v1764(0x0)
    0x1766: v1766(0x0) = ISZERO v1765(0x1)
    0x1767: v1767(0x1) = ISZERO v1766(0x0)
    0x1769: MSTORE v1762, v1767(0x1)
    0x176a: v176a(0x20) = CONST 
    0x176c: v176c = ADD v176a(0x20), v1762
    0x1771: v1771(0x40) = CONST 
    0x1773: v1773 = MLOAD v1771(0x40)
    0x1776: v1776 = SUB v176c, v1773
    0x1778: LOG1 v1773, v1776, v1709(0x48335238b4855f35377ed80f164e8c6f3c366e54ac00b96a6402d4a9814a03a5)
    0x177a: JUMP v85d(0x890)

    Begin block 0x890
    prev=[0x16b0], succ=[]
    =================================
    0x891: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x892
    prev=[], succ=[0x89a, 0x89e]
    =================================
    0x893: v893 = CALLVALUE 
    0x895: v895 = ISZERO v893
    0x896: v896(0x89e) = CONST 
    0x899: JUMPI v896(0x89e), v895

    Begin block 0x89a
    prev=[0x892], succ=[]
    =================================
    0x89a: v89a(0x0) = CONST 
    0x89d: REVERT v89a(0x0), v89a(0x0)

    Begin block 0x89e
    prev=[0x892], succ=[0x177b]
    =================================
    0x8a0: v8a0(0x8d3) = CONST 
    0x8a3: v8a3(0x4) = CONST 
    0x8a6: v8a6 = CALLDATASIZE 
    0x8a7: v8a7 = SUB v8a6, v8a3(0x4)
    0x8a9: v8a9 = ADD v8a3(0x4), v8a7
    0x8ad: v8ad = CALLDATALOAD v8a3(0x4)
    0x8ae: v8ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c3: v8c3 = AND v8ae(0xffffffffffffffffffffffffffffffffffffffff), v8ad
    0x8c5: v8c5(0x20) = CONST 
    0x8c7: v8c7(0x24) = ADD v8c5(0x20), v8a3(0x4)
    0x8cf: v8cf(0x177b) = CONST 
    0x8d2: JUMP v8cf(0x177b)

    Begin block 0x177b
    prev=[0x89e], succ=[0x17d2, 0x17d6]
    =================================
    0x177c: v177c(0x0) = CONST 
    0x1780: v1780 = SLOAD v177c(0x0)
    0x1782: v1782(0x100) = CONST 
    0x1785: v1785(0x1) = EXP v1782(0x100), v177c(0x0)
    0x1787: v1787 = DIV v1780, v1785(0x1)
    0x1788: v1788(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179d: v179d = AND v1788(0xffffffffffffffffffffffffffffffffffffffff), v1787
    0x179e: v179e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b3: v17b3 = AND v179e(0xffffffffffffffffffffffffffffffffffffffff), v179d
    0x17b4: v17b4 = CALLER 
    0x17b5: v17b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ca: v17ca = AND v17b5(0xffffffffffffffffffffffffffffffffffffffff), v17b4
    0x17cb: v17cb = EQ v17ca, v17b3
    0x17cc: v17cc = ISZERO v17cb
    0x17cd: v17cd = ISZERO v17cc
    0x17ce: v17ce(0x17d6) = CONST 
    0x17d1: JUMPI v17ce(0x17d6), v17cd

    Begin block 0x17d2
    prev=[0x177b], succ=[]
    =================================
    0x17d2: v17d2(0x0) = CONST 
    0x17d5: REVERT v17d2(0x0), v17d2(0x0)

    Begin block 0x17d6
    prev=[0x177b], succ=[0x8d3]
    =================================
    0x17d8: v17d8(0x0) = CONST 
    0x17db: v17db(0x100) = CONST 
    0x17de: v17de(0x1) = EXP v17db(0x100), v17d8(0x0)
    0x17e0: v17e0 = SLOAD v17d8(0x0)
    0x17e2: v17e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17f7: v17f7(0xffffffffffffffffffffffffffffffffffffffff) = MUL v17e2(0xffffffffffffffffffffffffffffffffffffffff), v17de(0x1)
    0x17f8: v17f8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v17f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x17f9: v17f9 = AND v17f8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v17e0
    0x17fc: v17fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1811: v1811 = AND v17fc(0xffffffffffffffffffffffffffffffffffffffff), v8c3
    0x1812: v1812 = MUL v1811, v17de(0x1)
    0x1813: v1813 = OR v1812, v17f9
    0x1815: SSTORE v17d8(0x0), v1813
    0x1818: JUMP v8a0(0x8d3)

    Begin block 0x8d3
    prev=[0x17d6], succ=[]
    =================================
    0x8d4: STOP 

}

function 0x8d5(v8d5arg0) private {
    Begin block 0x8d5
    prev=[], succ=[0x925, 0x13494]
    =================================
    0x8d6: v8d6(0x1) = CONST 
    0x8d9: v8d9 = SLOAD v8d6(0x1)
    0x8da: v8da(0x1) = CONST 
    0x8dd: v8dd(0x1) = CONST 
    0x8df: v8df = AND v8dd(0x1), v8d9
    0x8e0: v8e0 = ISZERO v8df
    0x8e1: v8e1(0x100) = CONST 
    0x8e4: v8e4 = MUL v8e1(0x100), v8e0
    0x8e5: v8e5 = SUB v8e4, v8da(0x1)
    0x8e6: v8e6 = AND v8e5, v8d9
    0x8e7: v8e7(0x2) = CONST 
    0x8ea: v8ea = DIV v8e6, v8e7(0x2)
    0x8ec: v8ec(0x1f) = CONST 
    0x8ee: v8ee = ADD v8ec(0x1f), v8ea
    0x8ef: v8ef(0x20) = CONST 
    0x8f3: v8f3 = DIV v8ee, v8ef(0x20)
    0x8f4: v8f4 = MUL v8f3, v8ef(0x20)
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: v8f7 = ADD v8f5(0x20), v8f4
    0x8f8: v8f8(0x40) = CONST 
    0x8fa: v8fa = MLOAD v8f8(0x40)
    0x8fd: v8fd = ADD v8fa, v8f7
    0x8fe: v8fe(0x40) = CONST 
    0x900: MSTORE v8fe(0x40), v8fd
    0x907: MSTORE v8fa, v8ea
    0x908: v908(0x20) = CONST 
    0x90a: v90a = ADD v908(0x20), v8fa
    0x90d: v90d = SLOAD v8d6(0x1)
    0x90e: v90e(0x1) = CONST 
    0x911: v911(0x1) = CONST 
    0x913: v913 = AND v911(0x1), v90d
    0x914: v914 = ISZERO v913
    0x915: v915(0x100) = CONST 
    0x918: v918 = MUL v915(0x100), v914
    0x919: v919 = SUB v918, v90e(0x1)
    0x91a: v91a = AND v919, v90d
    0x91b: v91b(0x2) = CONST 
    0x91e: v91e = DIV v91a, v91b(0x2)
    0x920: v920 = ISZERO v91e
    0x921: v921(0x13494) = CONST 
    0x924: JUMPI v921(0x13494), v920

    Begin block 0x925
    prev=[0x8d5], succ=[0x92d, 0x940]
    =================================
    0x926: v926(0x1f) = CONST 
    0x928: v928 = LT v926(0x1f), v91e
    0x929: v929(0x940) = CONST 
    0x92c: JUMPI v929(0x940), v928

    Begin block 0x92d
    prev=[0x925], succ=[0x134bb]
    =================================
    0x92d: v92d(0x100) = CONST 
    0x932: v932 = SLOAD v8d6(0x1)
    0x933: v933 = DIV v932, v92d(0x100)
    0x934: v934 = MUL v933, v92d(0x100)
    0x936: MSTORE v90a, v934
    0x938: v938(0x20) = CONST 
    0x93a: v93a = ADD v938(0x20), v90a
    0x93c: v93c(0x134bb) = CONST 
    0x93f: JUMP v93c(0x134bb)

    Begin block 0x134bb
    prev=[0x92d], succ=[]
    =================================
    0x134c2: RETURNPRIVATE v8d5arg0, v8fa, v8d5arg0

    Begin block 0x940
    prev=[0x925], succ=[0x94e]
    =================================
    0x942: v942 = ADD v90a, v91e
    0x945: v945(0x0) = CONST 
    0x947: MSTORE v945(0x0), v8d6(0x1)
    0x948: v948(0x20) = CONST 
    0x94a: v94a(0x0) = CONST 
    0x94c: v94c = SHA3 v94a(0x0), v948(0x20)
    0x5e1a: v5e1a(0x94e) = CONST 
    0x5e3a: JUMP v5e1a(0x94e)

    Begin block 0x94e
    prev=[0x940, 0x94e], succ=[0x94e, 0x962]
    =================================
    0x94e_0x0: v94e_0 = PHI v90a, v95a
    0x94e_0x1: v94e_1 = PHI v94c, v956
    0x950: v950 = SLOAD v94e_1
    0x952: MSTORE v94e_0, v950
    0x954: v954(0x1) = CONST 
    0x956: v956 = ADD v954(0x1), v94e_1
    0x958: v958(0x20) = CONST 
    0x95a: v95a = ADD v958(0x20), v94e_0
    0x95d: v95d = GT v942, v95a
    0x95e: v95e(0x94e) = CONST 
    0x961: JUMPI v95e(0x94e), v95d

    Begin block 0x962
    prev=[0x94e], succ=[0x13557]
    =================================
    0x964: v964 = SUB v95a, v942
    0x965: v965(0x1f) = CONST 
    0x967: v967 = AND v965(0x1f), v964
    0x969: v969 = ADD v942, v967
    0x681a: v681a(0x13557) = CONST 
    0x683a: JUMP v681a(0x13557)

    Begin block 0x13557
    prev=[0x962], succ=[]
    =================================
    0x1355e: RETURNPRIVATE v8d5arg0, v8fa, v8d5arg0

    Begin block 0x13494
    prev=[0x8d5], succ=[]
    =================================
    0x1349b: RETURNPRIVATE v8d5arg0, v8fa, v8d5arg0

}

function 0x973(v973arg0, v973arg1, v973arg2) private {
    Begin block 0x973
    prev=[], succ=[0x992, 0x996]
    =================================
    0x974: v974(0x0) = CONST 
    0x977: v977(0x1) = ISZERO v974(0x0)
    0x978: v978(0x0) = ISZERO v977(0x1)
    0x979: v979(0x0) = CONST 
    0x97b: v97b(0x14) = CONST 
    0x97e: v97e = SLOAD v979(0x0)
    0x980: v980(0x100) = CONST 
    0x983: v983(0x10000000000000000000000000000000000000000) = EXP v980(0x100), v97b(0x14)
    0x985: v985 = DIV v97e, v983(0x10000000000000000000000000000000000000000)
    0x986: v986(0xff) = CONST 
    0x988: v988 = AND v986(0xff), v985
    0x989: v989 = ISZERO v988
    0x98a: v98a = ISZERO v989
    0x98b: v98b = EQ v98a, v978(0x0)
    0x98c: v98c = ISZERO v98b
    0x98d: v98d = ISZERO v98c
    0x98e: v98e(0x996) = CONST 
    0x991: JUMPI v98e(0x996), v98d

    Begin block 0x992
    prev=[0x973], succ=[]
    =================================
    0x992: v992(0x0) = CONST 
    0x995: REVERT v992(0x0), v992(0x0)

    Begin block 0x996
    prev=[0x973], succ=[]
    =================================
    0x998: v998(0x7) = CONST 
    0x99a: v99a(0x0) = CONST 
    0x99c: v99c = CALLER 
    0x99d: v99d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b2: v9b2 = AND v99d(0xffffffffffffffffffffffffffffffffffffffff), v99c
    0x9b3: v9b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c8: v9c8 = AND v9b3(0xffffffffffffffffffffffffffffffffffffffff), v9b2
    0x9ca: MSTORE v99a(0x0), v9c8
    0x9cb: v9cb(0x20) = CONST 
    0x9cd: v9cd(0x20) = ADD v9cb(0x20), v99a(0x0)
    0x9d0: MSTORE v9cd(0x20), v998(0x7)
    0x9d1: v9d1(0x20) = CONST 
    0x9d3: v9d3(0x40) = ADD v9d1(0x20), v9cd(0x20)
    0x9d4: v9d4(0x0) = CONST 
    0x9d6: v9d6 = SHA3 v9d4(0x0), v9d3(0x40)
    0x9d7: v9d7(0x0) = CONST 
    0x9da: v9da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ef: v9ef = AND v9da(0xffffffffffffffffffffffffffffffffffffffff), v973arg1
    0x9f0: v9f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa05: va05 = AND v9f0(0xffffffffffffffffffffffffffffffffffffffff), v9ef
    0xa07: MSTORE v9d7(0x0), va05
    0xa08: va08(0x20) = CONST 
    0xa0a: va0a(0x20) = ADD va08(0x20), v9d7(0x0)
    0xa0d: MSTORE va0a(0x20), v9d6
    0xa0e: va0e(0x20) = CONST 
    0xa10: va10(0x40) = ADD va0e(0x20), va0a(0x20)
    0xa11: va11(0x0) = CONST 
    0xa13: va13 = SHA3 va11(0x0), va10(0x40)
    0xa16: SSTORE va13, v973arg0
    0xa19: va19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2e: va2e = AND va19(0xffffffffffffffffffffffffffffffffffffffff), v973arg1
    0xa2f: va2f = CALLER 
    0xa30: va30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa45: va45 = AND va30(0xffffffffffffffffffffffffffffffffffffffff), va2f
    0xa46: va46(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa68: va68(0x40) = CONST 
    0xa6a: va6a = MLOAD va68(0x40)
    0xa6e: MSTORE va6a, v973arg0
    0xa6f: va6f(0x20) = CONST 
    0xa71: va71 = ADD va6f(0x20), va6a
    0xa75: va75(0x40) = CONST 
    0xa77: va77 = MLOAD va75(0x40)
    0xa7a: va7a = SUB va71, va77
    0xa7c: LOG3 va77, va7a, va46(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va45, va2e
    0xa7d: va7d(0x1) = CONST 
    0xa85: RETURNPRIVATE v973arg2, va7d(0x1)

}

