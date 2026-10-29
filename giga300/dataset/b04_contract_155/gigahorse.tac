// ---- Gigahorse recovered facts ----
// Contract: b04_contract_155
// Public functions (6):
//   bigAward(address,uint256,uint256)  [0x6d32028d]
//   buyTicket()  [0xedca914c]
//   fallback()  [0x00000000]
//   shardAward(address,uint256,uint256)  [0x5776af28]
//   take(address,uint256)  [0x52180208]
//   withdraw(address,uint256,uint256)  [0xb5c5f672]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (3):
//   bigAward(address,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   shardAward(address,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   withdraw(address,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x51ce]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x15ce: v15ce(0x51ce) = CONST 
    0x15ee: JUMPI v15ce(0x51ce), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x5bce]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x52180208) = CONST 
    0x3b: v3b = EQ v34, v35(0x52180208)
    0x1fce: v1fce(0x5bce) = CONST 
    0x1fee: JUMPI v1fce(0x5bce), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x65ce]
    =================================
    0x41: v41(0x5776af28) = CONST 
    0x46: v46 = EQ v41(0x5776af28), v34
    0x29ce: v29ce(0x65ce) = CONST 
    0x29ee: JUMPI v29ce(0x65ce), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x6fce]
    =================================
    0x4c: v4c(0x6d32028d) = CONST 
    0x51: v51 = EQ v4c(0x6d32028d), v34
    0x33ce: v33ce(0x6fce) = CONST 
    0x33ee: JUMPI v33ce(0x6fce), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x79ce]
    =================================
    0x57: v57(0xb5c5f672) = CONST 
    0x5c: v5c = EQ v57(0xb5c5f672), v34
    0x3dce: v3dce(0x79ce) = CONST 
    0x3dee: JUMPI v3dce(0x79ce), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x51ce, 0x83ce]
    =================================
    0x62: v62(0xedca914c) = CONST 
    0x67: v67 = EQ v62(0xedca914c), v34
    0x47ce: v47ce(0x83ce) = CONST 
    0x47ee: JUMPI v47ce(0x83ce), v67

    Begin block 0x51ce
    prev=[0x0, 0x61], succ=[]
    =================================
    0x51ee: v51ee(0x6c) = CONST 
    0x520e: CALLPRIVATE v51ee(0x6c)

    Begin block 0x83ce
    prev=[0x61], succ=[]
    =================================
    0x83ee: v83ee(0x10c) = CONST 
    0x840e: CALLPRIVATE v83ee(0x10c)

    Begin block 0x79ce
    prev=[0x56], succ=[]
    =================================
    0x79ee: v79ee(0xe5) = CONST 
    0x7a0e: CALLPRIVATE v79ee(0xe5)

    Begin block 0x6fce
    prev=[0x4b], succ=[]
    =================================
    0x6fee: v6fee(0xbe) = CONST 
    0x700e: CALLPRIVATE v6fee(0xbe)

    Begin block 0x65ce
    prev=[0x40], succ=[]
    =================================
    0x65ee: v65ee(0x97) = CONST 
    0x660e: CALLPRIVATE v65ee(0x97)

    Begin block 0x5bce
    prev=[0xd], succ=[]
    =================================
    0x5bee: v5bee(0x71) = CONST 
    0x5c0e: CALLPRIVATE v5bee(0x71)

}

function buyTicket()() public {
    Begin block 0x10c
    prev=[], succ=[0x3eb]
    =================================
    0x10d: v10d(0xad6) = CONST 
    0x110: v110(0x3eb) = CONST 
    0x113: JUMP v110(0x3eb)

    Begin block 0x3eb
    prev=[0x10c], succ=[0x3f5, 0x444]
    =================================
    0x3ec: v3ec = CALLER 
    0x3ee: v3ee = EXTCODESIZE v3ec
    0x3f0: v3f0 = ISZERO v3ee
    0x3f1: v3f1(0x444) = CONST 
    0x3f4: JUMPI v3f1(0x444), v3f0

    Begin block 0x3f5
    prev=[0x3eb], succ=[]
    =================================
    0x3f5: v3f5(0x40) = CONST 
    0x3f8: v3f8 = MLOAD v3f5(0x40)
    0x3f9: v3f9(0xe5) = CONST 
    0x3fb: v3fb(0x2) = CONST 
    0x3fd: v3fd(0x2000000000000000000000000000000000000000000000000000000000) = EXP v3fb(0x2), v3f9(0xe5)
    0x3fe: v3fe(0x461bcd) = CONST 
    0x402: v402(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v3fe(0x461bcd), v3fd(0x2000000000000000000000000000000000000000000000000000000000)
    0x404: MSTORE v3f8, v402(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x405: v405(0x20) = CONST 
    0x407: v407(0x4) = CONST 
    0x40a: v40a = ADD v3f8, v407(0x4)
    0x40b: MSTORE v40a, v405(0x20)
    0x40c: v40c(0x11) = CONST 
    0x40e: v40e(0x24) = CONST 
    0x411: v411 = ADD v3f8, v40e(0x24)
    0x412: MSTORE v411, v40c(0x11)
    0x413: v413(0x736f7272792068756d616e73206f6e6c79000000000000000000000000000000) = CONST 
    0x434: v434(0x44) = CONST 
    0x437: v437 = ADD v3f8, v434(0x44)
    0x438: MSTORE v437, v413(0x736f7272792068756d616e73206f6e6c79000000000000000000000000000000)
    0x43a: v43a = MLOAD v3f5(0x40)
    0x43e: v43e = SUB v3f8, v43a
    0x43f: v43f(0x64) = CONST 
    0x441: v441 = ADD v43f(0x64), v43e
    0x443: REVERT v43a, v441

    Begin block 0x444
    prev=[0x3eb], succ=[0x454, 0x4a3]
    =================================
    0x445: v445 = CALLVALUE 
    0x446: v446(0x38d7ea4c68000) = CONST 
    0x44f: v44f = EQ v445, v446(0x38d7ea4c68000)
    0x450: v450(0x4a3) = CONST 
    0x453: JUMPI v450(0x4a3), v44f

    Begin block 0x454
    prev=[0x444], succ=[]
    =================================
    0x454: v454(0x40) = CONST 
    0x457: v457 = MLOAD v454(0x40)
    0x458: v458(0xe5) = CONST 
    0x45a: v45a(0x2) = CONST 
    0x45c: v45c(0x2000000000000000000000000000000000000000000000000000000000) = EXP v45a(0x2), v458(0xe5)
    0x45d: v45d(0x461bcd) = CONST 
    0x461: v461(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v45d(0x461bcd), v45c(0x2000000000000000000000000000000000000000000000000000000000)
    0x463: MSTORE v457, v461(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x464: v464(0x20) = CONST 
    0x466: v466(0x4) = CONST 
    0x469: v469 = ADD v457, v466(0x4)
    0x46a: MSTORE v469, v464(0x20)
    0x46b: v46b(0x1a) = CONST 
    0x46d: v46d(0x24) = CONST 
    0x470: v470 = ADD v457, v46d(0x24)
    0x471: MSTORE v470, v46b(0x1a)
    0x472: v472(0x706c6561736520757365207269676874206275792076616c7565000000000000) = CONST 
    0x493: v493(0x44) = CONST 
    0x496: v496 = ADD v457, v493(0x44)
    0x497: MSTORE v496, v472(0x706c6561736520757365207269676874206275792076616c7565000000000000)
    0x499: v499 = MLOAD v454(0x40)
    0x49d: v49d = SUB v457, v499
    0x49e: v49e(0x64) = CONST 
    0x4a0: v4a0 = ADD v49e(0x64), v49d
    0x4a2: REVERT v499, v4a0

    Begin block 0x4a3
    prev=[0x444], succ=[0xad6]
    =================================
    0x4a4: v4a4(0x40) = CONST 
    0x4a6: v4a6 = MLOAD v4a4(0x40)
    0x4a7: v4a7 = CALLER 
    0x4a9: v4a9(0x4b83618135e55b0c4ac28ec8f2bfb79253ebc684f4cd2dc84b52799f9ba116e1) = CONST 
    0x4cb: v4cb(0x0) = CONST 
    0x4ce: LOG2 v4a6, v4cb(0x0), v4a9(0x4b83618135e55b0c4ac28ec8f2bfb79253ebc684f4cd2dc84b52799f9ba116e1), v4a7
    0x4d2: JUMP v10d(0xad6)

    Begin block 0xad6
    prev=[0x4a3], succ=[]
    =================================
    0xad7: STOP 

}

function 0x114(v114arg0, v114arg1, v114arg2) private {
    Begin block 0x114
    prev=[], succ=[0x127, 0x164]
    =================================
    0x115: v115(0x0) = CONST 
    0x117: v117 = SLOAD v115(0x0)
    0x118: v118(0x1) = CONST 
    0x11a: v11a(0xa0) = CONST 
    0x11c: v11c(0x2) = CONST 
    0x11e: v11e(0x10000000000000000000000000000000000000000) = EXP v11c(0x2), v11a(0xa0)
    0x11f: v11f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11e(0x10000000000000000000000000000000000000000), v118(0x1)
    0x120: v120 = AND v11f(0xffffffffffffffffffffffffffffffffffffffff), v117
    0x121: v121 = CALLER 
    0x122: v122 = EQ v121, v120
    0x123: v123(0x164) = CONST 
    0x126: JUMPI v123(0x164), v122

    Begin block 0x127
    prev=[0x114], succ=[]
    =================================
    0x127: v127(0x40) = CONST 
    0x12a: v12a = MLOAD v127(0x40)
    0x12b: v12b(0xe5) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x2000000000000000000000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xe5)
    0x130: v130(0x461bcd) = CONST 
    0x134: v134(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v130(0x461bcd), v12f(0x2000000000000000000000000000000000000000000000000000000000)
    0x136: MSTORE v12a, v134(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x137: v137(0x20) = CONST 
    0x139: v139(0x4) = CONST 
    0x13c: v13c = ADD v12a, v139(0x4)
    0x13d: MSTORE v13c, v137(0x20)
    0x13e: v13e(0xe) = CONST 
    0x140: v140(0x24) = CONST 
    0x143: v143 = ADD v12a, v140(0x24)
    0x144: MSTORE v143, v13e(0xe)
    0x145: v145(0x0) = CONST 
    0x148: v148 = MLOAD v145(0x0)
    0x149: v149(0x20) = CONST 
    0x14b: v14b(0x4d4) = CONST 
    0x153: MSTORE v145(0x0), v148
    0x154: v154(0x44) = CONST 
    0x157: v157 = ADD v12a, v154(0x44)
    0x158: MSTORE v157, v97ee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000)
    0x15a: v15a = MLOAD v127(0x40)
    0x15e: v15e = SUB v12a, v15a
    0x15f: v15f(0x64) = CONST 
    0x161: v161 = ADD v15f(0x64), v15e
    0x163: REVERT v15a, v161
    0x97ee: v97ee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000) = CONST 

    Begin block 0x164
    prev=[0x114], succ=[0x191, 0x19a]
    =================================
    0x165: v165(0x40) = CONST 
    0x167: v167 = MLOAD v165(0x40)
    0x168: v168(0x1) = CONST 
    0x16a: v16a(0xa0) = CONST 
    0x16c: v16c(0x2) = CONST 
    0x16e: v16e(0x10000000000000000000000000000000000000000) = EXP v16c(0x2), v16a(0xa0)
    0x16f: v16f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16e(0x10000000000000000000000000000000000000000), v168(0x1)
    0x171: v171 = AND v114arg1, v16f(0xffffffffffffffffffffffffffffffffffffffff)
    0x174: v174 = ISZERO v114arg0
    0x175: v175(0x8fc) = CONST 
    0x178: v178 = MUL v175(0x8fc), v174
    0x17c: v17c(0x0) = CONST 
    0x184: v184 = CALL v178, v171, v114arg0, v167, v17c(0x0), v167, v17c(0x0)
    0x18a: v18a = ISZERO v184
    0x18c: v18c = ISZERO v18a
    0x18d: v18d(0x19a) = CONST 
    0x190: JUMPI v18d(0x19a), v18c

    Begin block 0x191
    prev=[0x164], succ=[]
    =================================
    0x191: v191 = RETURNDATASIZE 
    0x192: v192(0x0) = CONST 
    0x195: RETURNDATACOPY v192(0x0), v192(0x0), v191
    0x196: v196 = RETURNDATASIZE 
    0x197: v197(0x0) = CONST 
    0x199: REVERT v197(0x0), v196

    Begin block 0x19a
    prev=[0x164], succ=[]
    =================================
    0x19e: RETURNPRIVATE v114arg2

}

function fallback()() public {
    Begin block 0x6c
    prev=[], succ=[]
    =================================
    0x6d: v6d(0x0) = CONST 
    0x70: REVERT v6d(0x0), v6d(0x0)

}

function take(address,uint256)() public {
    Begin block 0x71
    prev=[], succ=[0x79, 0x7d]
    =================================
    0x72: v72 = CALLVALUE 
    0x74: v74 = ISZERO v72
    0x75: v75(0x7d) = CONST 
    0x78: JUMPI v75(0x7d), v74

    Begin block 0x79
    prev=[0x71], succ=[]
    =================================
    0x79: v79(0x0) = CONST 
    0x7c: REVERT v79(0x0), v79(0x0)

    Begin block 0x7d
    prev=[0x71], succ=[0xa52]
    =================================
    0x7f: v7f(0xa52) = CONST 
    0x82: v82(0x1) = CONST 
    0x84: v84(0xa0) = CONST 
    0x86: v86(0x2) = CONST 
    0x88: v88(0x10000000000000000000000000000000000000000) = EXP v86(0x2), v84(0xa0)
    0x89: v89(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88(0x10000000000000000000000000000000000000000), v82(0x1)
    0x8a: v8a(0x4) = CONST 
    0x8c: v8c = CALLDATALOAD v8a(0x4)
    0x8d: v8d = AND v8c, v89(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e: v8e(0x24) = CONST 
    0x90: v90 = CALLDATALOAD v8e(0x24)
    0x91: v91(0x114) = CONST 
    0x94: CALLPRIVATE v91(0x114), v90, v8d, v7f(0xa52)

    Begin block 0xa52
    prev=[0x7d], succ=[]
    =================================
    0xa53: STOP 

}

function shardAward(address,uint256,uint256)() public {
    Begin block 0x97
    prev=[], succ=[0x9f, 0xa3]
    =================================
    0x98: v98 = CALLVALUE 
    0x9a: v9a = ISZERO v98
    0x9b: v9b(0xa3) = CONST 
    0x9e: JUMPI v9b(0xa3), v9a

    Begin block 0x9f
    prev=[0x97], succ=[]
    =================================
    0x9f: v9f(0x0) = CONST 
    0xa2: REVERT v9f(0x0), v9f(0x0)

    Begin block 0xa3
    prev=[0x97], succ=[0x19f]
    =================================
    0xa5: va5(0xa73) = CONST 
    0xa8: va8(0x1) = CONST 
    0xaa: vaa(0xa0) = CONST 
    0xac: vac(0x2) = CONST 
    0xae: vae(0x10000000000000000000000000000000000000000) = EXP vac(0x2), vaa(0xa0)
    0xaf: vaf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae(0x10000000000000000000000000000000000000000), va8(0x1)
    0xb0: vb0(0x4) = CONST 
    0xb2: vb2 = CALLDATALOAD vb0(0x4)
    0xb3: vb3 = AND vb2, vaf(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4: vb4(0x24) = CONST 
    0xb6: vb6 = CALLDATALOAD vb4(0x24)
    0xb7: vb7(0x44) = CONST 
    0xb9: vb9 = CALLDATALOAD vb7(0x44)
    0xba: vba(0x19f) = CONST 
    0xbd: JUMP vba(0x19f)

    Begin block 0x19f
    prev=[0xa3], succ=[0x1b2, 0x1ef]
    =================================
    0x1a0: v1a0(0x0) = CONST 
    0x1a2: v1a2 = SLOAD v1a0(0x0)
    0x1a3: v1a3(0x1) = CONST 
    0x1a5: v1a5(0xa0) = CONST 
    0x1a7: v1a7(0x2) = CONST 
    0x1a9: v1a9(0x10000000000000000000000000000000000000000) = EXP v1a7(0x2), v1a5(0xa0)
    0x1aa: v1aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a9(0x10000000000000000000000000000000000000000), v1a3(0x1)
    0x1ab: v1ab = AND v1aa(0xffffffffffffffffffffffffffffffffffffffff), v1a2
    0x1ac: v1ac = CALLER 
    0x1ad: v1ad = EQ v1ac, v1ab
    0x1ae: v1ae(0x1ef) = CONST 
    0x1b1: JUMPI v1ae(0x1ef), v1ad

    Begin block 0x1b2
    prev=[0x19f], succ=[]
    =================================
    0x1b2: v1b2(0x40) = CONST 
    0x1b5: v1b5 = MLOAD v1b2(0x40)
    0x1b6: v1b6(0xe5) = CONST 
    0x1b8: v1b8(0x2) = CONST 
    0x1ba: v1ba(0x2000000000000000000000000000000000000000000000000000000000) = EXP v1b8(0x2), v1b6(0xe5)
    0x1bb: v1bb(0x461bcd) = CONST 
    0x1bf: v1bf(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v1bb(0x461bcd), v1ba(0x2000000000000000000000000000000000000000000000000000000000)
    0x1c1: MSTORE v1b5, v1bf(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1c2: v1c2(0x20) = CONST 
    0x1c4: v1c4(0x4) = CONST 
    0x1c7: v1c7 = ADD v1b5, v1c4(0x4)
    0x1c8: MSTORE v1c7, v1c2(0x20)
    0x1c9: v1c9(0xe) = CONST 
    0x1cb: v1cb(0x24) = CONST 
    0x1ce: v1ce = ADD v1b5, v1cb(0x24)
    0x1cf: MSTORE v1ce, v1c9(0xe)
    0x1d0: v1d0(0x0) = CONST 
    0x1d3: v1d3 = MLOAD v1d0(0x0)
    0x1d4: v1d4(0x20) = CONST 
    0x1d6: v1d6(0x4d4) = CONST 
    0x1de: MSTORE v1d0(0x0), v1d3
    0x1df: v1df(0x44) = CONST 
    0x1e2: v1e2 = ADD v1b5, v1df(0x44)
    0x1e3: MSTORE v1e2, vabee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000)
    0x1e5: v1e5 = MLOAD v1b2(0x40)
    0x1e9: v1e9 = SUB v1b5, v1e5
    0x1ea: v1ea(0x64) = CONST 
    0x1ec: v1ec = ADD v1ea(0x64), v1e9
    0x1ee: REVERT v1e5, v1ec
    0xabee: vabee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000) = CONST 

    Begin block 0x1ef
    prev=[0x19f], succ=[0x21c, 0x225]
    =================================
    0x1f0: v1f0(0x40) = CONST 
    0x1f2: v1f2 = MLOAD v1f0(0x40)
    0x1f3: v1f3(0x1) = CONST 
    0x1f5: v1f5(0xa0) = CONST 
    0x1f7: v1f7(0x2) = CONST 
    0x1f9: v1f9(0x10000000000000000000000000000000000000000) = EXP v1f7(0x2), v1f5(0xa0)
    0x1fa: v1fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f9(0x10000000000000000000000000000000000000000), v1f3(0x1)
    0x1fc: v1fc = AND vb3, v1fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ff: v1ff = ISZERO vb6
    0x200: v200(0x8fc) = CONST 
    0x203: v203 = MUL v200(0x8fc), v1ff
    0x207: v207(0x0) = CONST 
    0x20f: v20f = CALL v203, v1fc, vb6, v1f2, v207(0x0), v1f2, v207(0x0)
    0x215: v215 = ISZERO v20f
    0x217: v217 = ISZERO v215
    0x218: v218(0x225) = CONST 
    0x21b: JUMPI v218(0x225), v217

    Begin block 0x21c
    prev=[0x1ef], succ=[]
    =================================
    0x21c: v21c = RETURNDATASIZE 
    0x21d: v21d(0x0) = CONST 
    0x220: RETURNDATACOPY v21d(0x0), v21d(0x0), v21c
    0x221: v221 = RETURNDATASIZE 
    0x222: v222(0x0) = CONST 
    0x224: REVERT v222(0x0), v221

    Begin block 0x225
    prev=[0x1ef], succ=[0xa73]
    =================================
    0x22a: v22a(0x1) = CONST 
    0x22c: v22c(0xa0) = CONST 
    0x22e: v22e(0x2) = CONST 
    0x230: v230(0x10000000000000000000000000000000000000000) = EXP v22e(0x2), v22c(0xa0)
    0x231: v231(0xffffffffffffffffffffffffffffffffffffffff) = SUB v230(0x10000000000000000000000000000000000000000), v22a(0x1)
    0x232: v232 = AND v231(0xffffffffffffffffffffffffffffffffffffffff), vb3
    0x233: v233(0xf4546827ea54334ddb7527c7d2bf59397d3b5f07a166791fb1c27b7d2f07f2b9) = CONST 
    0x254: v254(0x40) = CONST 
    0x256: v256 = MLOAD v254(0x40)
    0x257: v257(0x40) = CONST 
    0x259: v259 = MLOAD v257(0x40)
    0x25c: v25c = SUB v256, v259
    0x25e: LOG4 v259, v25c, v233(0xf4546827ea54334ddb7527c7d2bf59397d3b5f07a166791fb1c27b7d2f07f2b9), v232, vb6, vb9
    0x262: JUMP va5(0xa73)

    Begin block 0xa73
    prev=[0x225], succ=[]
    =================================
    0xa74: STOP 

}

function bigAward(address,uint256,uint256)() public {
    Begin block 0xbe
    prev=[], succ=[0xc6, 0xca]
    =================================
    0xbf: vbf = CALLVALUE 
    0xc1: vc1 = ISZERO vbf
    0xc2: vc2(0xca) = CONST 
    0xc5: JUMPI vc2(0xca), vc1

    Begin block 0xc6
    prev=[0xbe], succ=[]
    =================================
    0xc6: vc6(0x0) = CONST 
    0xc9: REVERT vc6(0x0), vc6(0x0)

    Begin block 0xca
    prev=[0xbe], succ=[0x263]
    =================================
    0xcc: vcc(0xa94) = CONST 
    0xcf: vcf(0x1) = CONST 
    0xd1: vd1(0xa0) = CONST 
    0xd3: vd3(0x2) = CONST 
    0xd5: vd5(0x10000000000000000000000000000000000000000) = EXP vd3(0x2), vd1(0xa0)
    0xd6: vd6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd5(0x10000000000000000000000000000000000000000), vcf(0x1)
    0xd7: vd7(0x4) = CONST 
    0xd9: vd9 = CALLDATALOAD vd7(0x4)
    0xda: vda = AND vd9, vd6(0xffffffffffffffffffffffffffffffffffffffff)
    0xdb: vdb(0x24) = CONST 
    0xdd: vdd = CALLDATALOAD vdb(0x24)
    0xde: vde(0x44) = CONST 
    0xe0: ve0 = CALLDATALOAD vde(0x44)
    0xe1: ve1(0x263) = CONST 
    0xe4: JUMP ve1(0x263)

    Begin block 0x263
    prev=[0xca], succ=[0x276, 0x2b3]
    =================================
    0x264: v264(0x0) = CONST 
    0x266: v266 = SLOAD v264(0x0)
    0x267: v267(0x1) = CONST 
    0x269: v269(0xa0) = CONST 
    0x26b: v26b(0x2) = CONST 
    0x26d: v26d(0x10000000000000000000000000000000000000000) = EXP v26b(0x2), v269(0xa0)
    0x26e: v26e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v26d(0x10000000000000000000000000000000000000000), v267(0x1)
    0x26f: v26f = AND v26e(0xffffffffffffffffffffffffffffffffffffffff), v266
    0x270: v270 = CALLER 
    0x271: v271 = EQ v270, v26f
    0x272: v272(0x2b3) = CONST 
    0x275: JUMPI v272(0x2b3), v271

    Begin block 0x276
    prev=[0x263], succ=[]
    =================================
    0x276: v276(0x40) = CONST 
    0x279: v279 = MLOAD v276(0x40)
    0x27a: v27a(0xe5) = CONST 
    0x27c: v27c(0x2) = CONST 
    0x27e: v27e(0x2000000000000000000000000000000000000000000000000000000000) = EXP v27c(0x2), v27a(0xe5)
    0x27f: v27f(0x461bcd) = CONST 
    0x283: v283(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v27f(0x461bcd), v27e(0x2000000000000000000000000000000000000000000000000000000000)
    0x285: MSTORE v279, v283(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x286: v286(0x20) = CONST 
    0x288: v288(0x4) = CONST 
    0x28b: v28b = ADD v279, v288(0x4)
    0x28c: MSTORE v28b, v286(0x20)
    0x28d: v28d(0xe) = CONST 
    0x28f: v28f(0x24) = CONST 
    0x292: v292 = ADD v279, v28f(0x24)
    0x293: MSTORE v292, v28d(0xe)
    0x294: v294(0x0) = CONST 
    0x297: v297 = MLOAD v294(0x0)
    0x298: v298(0x20) = CONST 
    0x29a: v29a(0x4d4) = CONST 
    0x2a2: MSTORE v294(0x0), v297
    0x2a3: v2a3(0x44) = CONST 
    0x2a6: v2a6 = ADD v279, v2a3(0x44)
    0x2a7: MSTORE v2a6, vbfee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000)
    0x2a9: v2a9 = MLOAD v276(0x40)
    0x2ad: v2ad = SUB v279, v2a9
    0x2ae: v2ae(0x64) = CONST 
    0x2b0: v2b0 = ADD v2ae(0x64), v2ad
    0x2b2: REVERT v2a9, v2b0
    0xbfee: vbfee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000) = CONST 

    Begin block 0x2b3
    prev=[0x263], succ=[0x2e0, 0x2e9]
    =================================
    0x2b4: v2b4(0x40) = CONST 
    0x2b6: v2b6 = MLOAD v2b4(0x40)
    0x2b7: v2b7(0x1) = CONST 
    0x2b9: v2b9(0xa0) = CONST 
    0x2bb: v2bb(0x2) = CONST 
    0x2bd: v2bd(0x10000000000000000000000000000000000000000) = EXP v2bb(0x2), v2b9(0xa0)
    0x2be: v2be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bd(0x10000000000000000000000000000000000000000), v2b7(0x1)
    0x2c0: v2c0 = AND vda, v2be(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c3: v2c3 = ISZERO vdd
    0x2c4: v2c4(0x8fc) = CONST 
    0x2c7: v2c7 = MUL v2c4(0x8fc), v2c3
    0x2cb: v2cb(0x0) = CONST 
    0x2d3: v2d3 = CALL v2c7, v2c0, vdd, v2b6, v2cb(0x0), v2b6, v2cb(0x0)
    0x2d9: v2d9 = ISZERO v2d3
    0x2db: v2db = ISZERO v2d9
    0x2dc: v2dc(0x2e9) = CONST 
    0x2df: JUMPI v2dc(0x2e9), v2db

    Begin block 0x2e0
    prev=[0x2b3], succ=[]
    =================================
    0x2e0: v2e0 = RETURNDATASIZE 
    0x2e1: v2e1(0x0) = CONST 
    0x2e4: RETURNDATACOPY v2e1(0x0), v2e1(0x0), v2e0
    0x2e5: v2e5 = RETURNDATASIZE 
    0x2e6: v2e6(0x0) = CONST 
    0x2e8: REVERT v2e6(0x0), v2e5

    Begin block 0x2e9
    prev=[0x2b3], succ=[0xa94]
    =================================
    0x2ee: v2ee(0x1) = CONST 
    0x2f0: v2f0(0xa0) = CONST 
    0x2f2: v2f2(0x2) = CONST 
    0x2f4: v2f4(0x10000000000000000000000000000000000000000) = EXP v2f2(0x2), v2f0(0xa0)
    0x2f5: v2f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f4(0x10000000000000000000000000000000000000000), v2ee(0x1)
    0x2f6: v2f6 = AND v2f5(0xffffffffffffffffffffffffffffffffffffffff), vda
    0x2f7: v2f7(0x1929f42fdb50c60ed5231bc160a92e83385bab076493414f761efa4d622f5b6a) = CONST 
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31b: v31b(0x40) = CONST 
    0x31d: v31d = MLOAD v31b(0x40)
    0x320: v320 = SUB v31a, v31d
    0x322: LOG4 v31d, v320, v2f7(0x1929f42fdb50c60ed5231bc160a92e83385bab076493414f761efa4d622f5b6a), v2f6, vdd, ve0
    0x326: JUMP vcc(0xa94)

    Begin block 0xa94
    prev=[0x2e9], succ=[]
    =================================
    0xa95: STOP 

}

function withdraw(address,uint256,uint256)() public {
    Begin block 0xe5
    prev=[], succ=[0xed, 0xf1]
    =================================
    0xe6: ve6 = CALLVALUE 
    0xe8: ve8 = ISZERO ve6
    0xe9: ve9(0xf1) = CONST 
    0xec: JUMPI ve9(0xf1), ve8

    Begin block 0xed
    prev=[0xe5], succ=[]
    =================================
    0xed: ved(0x0) = CONST 
    0xf0: REVERT ved(0x0), ved(0x0)

    Begin block 0xf1
    prev=[0xe5], succ=[0x327]
    =================================
    0xf3: vf3(0xab5) = CONST 
    0xf6: vf6(0x1) = CONST 
    0xf8: vf8(0xa0) = CONST 
    0xfa: vfa(0x2) = CONST 
    0xfc: vfc(0x10000000000000000000000000000000000000000) = EXP vfa(0x2), vf8(0xa0)
    0xfd: vfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc(0x10000000000000000000000000000000000000000), vf6(0x1)
    0xfe: vfe(0x4) = CONST 
    0x100: v100 = CALLDATALOAD vfe(0x4)
    0x101: v101 = AND v100, vfd(0xffffffffffffffffffffffffffffffffffffffff)
    0x102: v102(0x24) = CONST 
    0x104: v104 = CALLDATALOAD v102(0x24)
    0x105: v105(0x44) = CONST 
    0x107: v107 = CALLDATALOAD v105(0x44)
    0x108: v108(0x327) = CONST 
    0x10b: JUMP v108(0x327)

    Begin block 0x327
    prev=[0xf1], succ=[0x33a, 0x377]
    =================================
    0x328: v328(0x0) = CONST 
    0x32a: v32a = SLOAD v328(0x0)
    0x32b: v32b(0x1) = CONST 
    0x32d: v32d(0xa0) = CONST 
    0x32f: v32f(0x2) = CONST 
    0x331: v331(0x10000000000000000000000000000000000000000) = EXP v32f(0x2), v32d(0xa0)
    0x332: v332(0xffffffffffffffffffffffffffffffffffffffff) = SUB v331(0x10000000000000000000000000000000000000000), v32b(0x1)
    0x333: v333 = AND v332(0xffffffffffffffffffffffffffffffffffffffff), v32a
    0x334: v334 = CALLER 
    0x335: v335 = EQ v334, v333
    0x336: v336(0x377) = CONST 
    0x339: JUMPI v336(0x377), v335

    Begin block 0x33a
    prev=[0x327], succ=[]
    =================================
    0x33a: v33a(0x40) = CONST 
    0x33d: v33d = MLOAD v33a(0x40)
    0x33e: v33e(0xe5) = CONST 
    0x340: v340(0x2) = CONST 
    0x342: v342(0x2000000000000000000000000000000000000000000000000000000000) = EXP v340(0x2), v33e(0xe5)
    0x343: v343(0x461bcd) = CONST 
    0x347: v347(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v343(0x461bcd), v342(0x2000000000000000000000000000000000000000000000000000000000)
    0x349: MSTORE v33d, v347(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x34a: v34a(0x20) = CONST 
    0x34c: v34c(0x4) = CONST 
    0x34f: v34f = ADD v33d, v34c(0x4)
    0x350: MSTORE v34f, v34a(0x20)
    0x351: v351(0xe) = CONST 
    0x353: v353(0x24) = CONST 
    0x356: v356 = ADD v33d, v353(0x24)
    0x357: MSTORE v356, v351(0xe)
    0x358: v358(0x0) = CONST 
    0x35b: v35b = MLOAD v358(0x0)
    0x35c: v35c(0x20) = CONST 
    0x35e: v35e(0x4d4) = CONST 
    0x366: MSTORE v358(0x0), v35b
    0x367: v367(0x44) = CONST 
    0x36a: v36a = ADD v33d, v367(0x44)
    0x36b: MSTORE v36a, vd3ee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000)
    0x36d: v36d = MLOAD v33a(0x40)
    0x371: v371 = SUB v33d, v36d
    0x372: v372(0x64) = CONST 
    0x374: v374 = ADD v372(0x64), v371
    0x376: REVERT v36d, v374
    0xd3ee: vd3ee(0x6f6e6c7920666f722061646d696e000000000000000000000000000000000000) = CONST 

    Begin block 0x377
    prev=[0x327], succ=[0x3a4, 0x3ad]
    =================================
    0x378: v378(0x40) = CONST 
    0x37a: v37a = MLOAD v378(0x40)
    0x37b: v37b(0x1) = CONST 
    0x37d: v37d(0xa0) = CONST 
    0x37f: v37f(0x2) = CONST 
    0x381: v381(0x10000000000000000000000000000000000000000) = EXP v37f(0x2), v37d(0xa0)
    0x382: v382(0xffffffffffffffffffffffffffffffffffffffff) = SUB v381(0x10000000000000000000000000000000000000000), v37b(0x1)
    0x384: v384 = AND v101, v382(0xffffffffffffffffffffffffffffffffffffffff)
    0x387: v387 = ISZERO v104
    0x388: v388(0x8fc) = CONST 
    0x38b: v38b = MUL v388(0x8fc), v387
    0x38f: v38f(0x0) = CONST 
    0x397: v397 = CALL v38b, v384, v104, v37a, v38f(0x0), v37a, v38f(0x0)
    0x39d: v39d = ISZERO v397
    0x39f: v39f = ISZERO v39d
    0x3a0: v3a0(0x3ad) = CONST 
    0x3a3: JUMPI v3a0(0x3ad), v39f

    Begin block 0x3a4
    prev=[0x377], succ=[]
    =================================
    0x3a4: v3a4 = RETURNDATASIZE 
    0x3a5: v3a5(0x0) = CONST 
    0x3a8: RETURNDATACOPY v3a5(0x0), v3a5(0x0), v3a4
    0x3a9: v3a9 = RETURNDATASIZE 
    0x3aa: v3aa(0x0) = CONST 
    0x3ac: REVERT v3aa(0x0), v3a9

    Begin block 0x3ad
    prev=[0x377], succ=[0xab5]
    =================================
    0x3b2: v3b2(0x1) = CONST 
    0x3b4: v3b4(0xa0) = CONST 
    0x3b6: v3b6(0x2) = CONST 
    0x3b8: v3b8(0x10000000000000000000000000000000000000000) = EXP v3b6(0x2), v3b4(0xa0)
    0x3b9: v3b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b8(0x10000000000000000000000000000000000000000), v3b2(0x1)
    0x3ba: v3ba = AND v3b9(0xffffffffffffffffffffffffffffffffffffffff), v101
    0x3bb: v3bb(0xf279e6a1f5e320cca91135676d9cb6e44ca8a08c0b88342bcdb1144f6511b568) = CONST 
    0x3dc: v3dc(0x40) = CONST 
    0x3de: v3de = MLOAD v3dc(0x40)
    0x3df: v3df(0x40) = CONST 
    0x3e1: v3e1 = MLOAD v3df(0x40)
    0x3e4: v3e4 = SUB v3de, v3e1
    0x3e6: LOG4 v3e1, v3e4, v3bb(0xf279e6a1f5e320cca91135676d9cb6e44ca8a08c0b88342bcdb1144f6511b568), v3ba, v104, v107
    0x3ea: JUMP vf3(0xab5)

    Begin block 0xab5
    prev=[0x3ad], succ=[]
    =================================
    0xab6: STOP 

}

