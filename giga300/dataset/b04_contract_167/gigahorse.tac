// ---- Gigahorse recovered facts ----
// Contract: b04_contract_167
// Public functions (13):
//   AdjustBetAmounts(uint256)  [0xd191b336]
//   AdjustDifficulty(uint256)  [0x38503f55]
//   OpenToThePublic()  [0x4a376c97]
//   currentBetLimit()  [0xc9e3af7e]
//   currentDifficulty()  [0x5c062d6c]
//   donate()  [0xed88c68e]
//   ethBalance()  [0x4e6630b0]
//   fallback()  [0x00000000]
//   hasPlayerWagered(address)  [0xeb605e9f]
//   play()  [0x93e84cd9]
//   transferAnyERC20Token(address,address,uint256)  [0xd493b9ac]
//   wager()  [0x667d5d22]
//   winnersPot()  [0x755a11dc]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (4):
//   AdjustBetAmounts(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   AdjustDifficulty(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   OpenToThePublic() guarded by stor0x4_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,address,uint256) guarded by stor0x4_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x14ae2]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xc8e2: vc8e2(0x14ae2) = CONST 
    0xc902: JUMPI vc8e2(0x14ae2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x154e2]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x38503f55) = CONST 
    0x3c: v3c = EQ v37(0x38503f55), v35
    0xd2e2: vd2e2(0x154e2) = CONST 
    0xd302: JUMPI vd2e2(0x154e2), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x15ee2]
    =================================
    0x42: v42(0x4a376c97) = CONST 
    0x47: v47 = EQ v42(0x4a376c97), v35
    0xdce2: vdce2(0x15ee2) = CONST 
    0xdd02: JUMPI vdce2(0x15ee2), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x168e2]
    =================================
    0x4d: v4d(0x4e6630b0) = CONST 
    0x52: v52 = EQ v4d(0x4e6630b0), v35
    0xe6e2: ve6e2(0x168e2) = CONST 
    0xe702: JUMPI ve6e2(0x168e2), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x172e2]
    =================================
    0x58: v58(0x5c062d6c) = CONST 
    0x5d: v5d = EQ v58(0x5c062d6c), v35
    0xf0e2: vf0e2(0x172e2) = CONST 
    0xf102: JUMPI vf0e2(0x172e2), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x17ce2]
    =================================
    0x63: v63(0x667d5d22) = CONST 
    0x68: v68 = EQ v63(0x667d5d22), v35
    0xfae2: vfae2(0x17ce2) = CONST 
    0xfb02: JUMPI vfae2(0x17ce2), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x186e2]
    =================================
    0x6e: v6e(0x755a11dc) = CONST 
    0x73: v73 = EQ v6e(0x755a11dc), v35
    0x104e2: v104e2(0x186e2) = CONST 
    0x10502: JUMPI v104e2(0x186e2), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x190e2]
    =================================
    0x79: v79(0x93e84cd9) = CONST 
    0x7e: v7e = EQ v79(0x93e84cd9), v35
    0x10ee2: v10ee2(0x190e2) = CONST 
    0x10f02: JUMPI v10ee2(0x190e2), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x19ae2]
    =================================
    0x84: v84(0xc9e3af7e) = CONST 
    0x89: v89 = EQ v84(0xc9e3af7e), v35
    0x118e2: v118e2(0x19ae2) = CONST 
    0x11902: JUMPI v118e2(0x19ae2), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1a4e2]
    =================================
    0x8f: v8f(0xd191b336) = CONST 
    0x94: v94 = EQ v8f(0xd191b336), v35
    0x122e2: v122e2(0x1a4e2) = CONST 
    0x12302: JUMPI v122e2(0x1a4e2), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1aee2]
    =================================
    0x9a: v9a(0xd493b9ac) = CONST 
    0x9f: v9f = EQ v9a(0xd493b9ac), v35
    0x12ce2: v12ce2(0x1aee2) = CONST 
    0x12d02: JUMPI v12ce2(0x1aee2), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1b8e2]
    =================================
    0xa5: va5(0xeb605e9f) = CONST 
    0xaa: vaa = EQ va5(0xeb605e9f), v35
    0x136e2: v136e2(0x1b8e2) = CONST 
    0x13702: JUMPI v136e2(0x1b8e2), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0x14ae2, 0x1c2e2]
    =================================
    0xb0: vb0(0xed88c68e) = CONST 
    0xb5: vb5 = EQ vb0(0xed88c68e), v35
    0x140e2: v140e2(0x1c2e2) = CONST 
    0x14102: JUMPI v140e2(0x1c2e2), vb5

    Begin block 0x14ae2
    prev=[0x0, 0xaf], succ=[]
    =================================
    0x14b02: v14b02(0xba) = CONST 
    0x14b22: CALLPRIVATE v14b02(0xba)

    Begin block 0x1c2e2
    prev=[0xaf], succ=[]
    =================================
    0x1c302: v1c302(0x2da) = CONST 
    0x1c322: CALLPRIVATE v1c302(0x2da)

    Begin block 0x1b8e2
    prev=[0xa4], succ=[]
    =================================
    0x1b902: v1b902(0x27f) = CONST 
    0x1b922: CALLPRIVATE v1b902(0x27f)

    Begin block 0x1aee2
    prev=[0x99], succ=[]
    =================================
    0x1af02: v1af02(0x1fa) = CONST 
    0x1af22: CALLPRIVATE v1af02(0x1fa)

    Begin block 0x1a4e2
    prev=[0x8e], succ=[]
    =================================
    0x1a502: v1a502(0x1cd) = CONST 
    0x1a522: CALLPRIVATE v1a502(0x1cd)

    Begin block 0x19ae2
    prev=[0x83], succ=[]
    =================================
    0x19b02: v19b02(0x1a2) = CONST 
    0x19b22: CALLPRIVATE v19b02(0x1a2)

    Begin block 0x190e2
    prev=[0x78], succ=[]
    =================================
    0x19102: v19102(0x18b) = CONST 
    0x19122: CALLPRIVATE v19102(0x18b)

    Begin block 0x186e2
    prev=[0x6d], succ=[]
    =================================
    0x18702: v18702(0x160) = CONST 
    0x18722: CALLPRIVATE v18702(0x160)

    Begin block 0x17ce2
    prev=[0x62], succ=[]
    =================================
    0x17d02: v17d02(0x156) = CONST 
    0x17d22: CALLPRIVATE v17d02(0x156)

    Begin block 0x172e2
    prev=[0x57], succ=[]
    =================================
    0x17302: v17302(0x12b) = CONST 
    0x17322: CALLPRIVATE v17302(0x12b)

    Begin block 0x168e2
    prev=[0x4c], succ=[]
    =================================
    0x16902: v16902(0x100) = CONST 
    0x16922: CALLPRIVATE v16902(0x100)

    Begin block 0x15ee2
    prev=[0x41], succ=[]
    =================================
    0x15f02: v15f02(0xe9) = CONST 
    0x15f22: CALLPRIVATE v15f02(0xe9)

    Begin block 0x154e2
    prev=[0xd], succ=[]
    =================================
    0x15502: v15502(0xbc) = CONST 
    0x15522: CALLPRIVATE v15502(0xbc)

}

function ethBalance()() public {
    Begin block 0x100
    prev=[], succ=[0x108, 0x10c]
    =================================
    0x101: v101 = CALLVALUE 
    0x103: v103 = ISZERO v101
    0x104: v104(0x10c) = CONST 
    0x107: JUMPI v104(0x10c), v103

    Begin block 0x108
    prev=[0x100], succ=[]
    =================================
    0x108: v108(0x0) = CONST 
    0x10b: REVERT v108(0x0), v108(0x0)

    Begin block 0x10c
    prev=[0x100], succ=[0x3fc]
    =================================
    0x10e: v10e(0x115) = CONST 
    0x111: v111(0x3fc) = CONST 
    0x114: JUMP v111(0x3fc)

    Begin block 0x3fc
    prev=[0x10c], succ=[0x115]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x3ff: v3ff = ADDRESS 
    0x400: v400(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x415: v415 = AND v400(0xffffffffffffffffffffffffffffffffffffffff), v3ff
    0x416: v416 = BALANCE v415
    0x41a: JUMP v10e(0x115)

    Begin block 0x115
    prev=[0x3fc], succ=[]
    =================================
    0x116: v116(0x40) = CONST 
    0x118: v118 = MLOAD v116(0x40)
    0x11c: MSTORE v118, v416
    0x11d: v11d(0x20) = CONST 
    0x11f: v11f = ADD v11d(0x20), v118
    0x123: v123(0x40) = CONST 
    0x125: v125 = MLOAD v123(0x40)
    0x128: v128 = SUB v11f, v125
    0x12a: RETURN v125, v128

}

function currentDifficulty()() public {
    Begin block 0x12b
    prev=[], succ=[0x133, 0x137]
    =================================
    0x12c: v12c = CALLVALUE 
    0x12e: v12e = ISZERO v12c
    0x12f: v12f(0x137) = CONST 
    0x132: JUMPI v12f(0x137), v12e

    Begin block 0x133
    prev=[0x12b], succ=[]
    =================================
    0x133: v133(0x0) = CONST 
    0x136: REVERT v133(0x0), v133(0x0)

    Begin block 0x137
    prev=[0x12b], succ=[0x41b]
    =================================
    0x139: v139(0x140) = CONST 
    0x13c: v13c(0x41b) = CONST 
    0x13f: JUMP v13c(0x41b)

    Begin block 0x41b
    prev=[0x137], succ=[0x140]
    =================================
    0x41c: v41c(0x0) = CONST 
    0x41e: v41e(0x2) = CONST 
    0x420: v420 = SLOAD v41e(0x2)
    0x424: JUMP v139(0x140)

    Begin block 0x140
    prev=[0x41b], succ=[]
    =================================
    0x141: v141(0x40) = CONST 
    0x143: v143 = MLOAD v141(0x40)
    0x147: MSTORE v143, v420
    0x148: v148(0x20) = CONST 
    0x14a: v14a = ADD v148(0x20), v143
    0x14e: v14e(0x40) = CONST 
    0x150: v150 = MLOAD v14e(0x40)
    0x153: v153 = SUB v14a, v150
    0x155: RETURN v150, v153

}

function wager()() public {
    Begin block 0x156
    prev=[], succ=[0x425]
    =================================
    0x157: v157(0x15e) = CONST 
    0x15a: v15a(0x425) = CONST 
    0x15d: JUMP v15a(0x425)

    Begin block 0x425
    prev=[0x156], succ=[0x43c, 0x440]
    =================================
    0x426: v426(0x7) = CONST 
    0x428: v428(0x0) = CONST 
    0x42b: v42b = SLOAD v426(0x7)
    0x42d: v42d(0x100) = CONST 
    0x430: v430(0x1) = EXP v42d(0x100), v428(0x0)
    0x432: v432 = DIV v42b, v430(0x1)
    0x433: v433(0xff) = CONST 
    0x435: v435 = AND v433(0xff), v432
    0x436: v436 = ISZERO v435
    0x437: v437 = ISZERO v436
    0x438: v438(0x440) = CONST 
    0x43b: JUMPI v438(0x440), v437

    Begin block 0x43c
    prev=[0x425], succ=[]
    =================================
    0x43c: v43c(0x0) = CONST 
    0x43f: REVERT v43c(0x0), v43c(0x0)

    Begin block 0x440
    prev=[0x425], succ=[0x476, 0x47a]
    =================================
    0x441: v441 = ORIGIN 
    0x442: v442(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x457: v457 = AND v442(0xffffffffffffffffffffffffffffffffffffffff), v441
    0x458: v458 = CALLER 
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x46e: v46e = AND v459(0xffffffffffffffffffffffffffffffffffffffff), v458
    0x46f: v46f = EQ v46e, v457
    0x470: v470 = ISZERO v46f
    0x471: v471 = ISZERO v470
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x440], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x440], succ=[0x486, 0x48a]
    =================================
    0x47b: v47b(0x1) = CONST 
    0x47d: v47d = SLOAD v47b(0x1)
    0x47e: v47e = CALLVALUE 
    0x47f: v47f = EQ v47e, v47d
    0x480: v480 = ISZERO v47f
    0x481: v481 = ISZERO v480
    0x482: v482(0x48a) = CONST 
    0x485: JUMPI v482(0x48a), v481

    Begin block 0x486
    prev=[0x47a], succ=[]
    =================================
    0x486: v486(0x0) = CONST 
    0x489: REVERT v486(0x0), v486(0x0)

    Begin block 0x48a
    prev=[0x47a], succ=[0x15e]
    =================================
    0x48b: v48b = NUMBER 
    0x48c: v48c(0x5) = CONST 
    0x48e: v48e(0x0) = CONST 
    0x490: v490 = CALLER 
    0x491: v491(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a6: v4a6 = AND v491(0xffffffffffffffffffffffffffffffffffffffff), v490
    0x4a7: v4a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bc: v4bc = AND v4a7(0xffffffffffffffffffffffffffffffffffffffff), v4a6
    0x4be: MSTORE v48e(0x0), v4bc
    0x4bf: v4bf(0x20) = CONST 
    0x4c1: v4c1(0x20) = ADD v4bf(0x20), v48e(0x0)
    0x4c4: MSTORE v4c1(0x20), v48c(0x5)
    0x4c5: v4c5(0x20) = CONST 
    0x4c7: v4c7(0x40) = ADD v4c5(0x20), v4c1(0x20)
    0x4c8: v4c8(0x0) = CONST 
    0x4ca: v4ca = SHA3 v4c8(0x0), v4c7(0x40)
    0x4cd: SSTORE v4ca, v48b
    0x4cf: v4cf = CALLVALUE 
    0x4d0: v4d0(0x6) = CONST 
    0x4d2: v4d2(0x0) = CONST 
    0x4d4: v4d4 = CALLER 
    0x4d5: v4d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ea: v4ea = AND v4d5(0xffffffffffffffffffffffffffffffffffffffff), v4d4
    0x4eb: v4eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x500: v500 = AND v4eb(0xffffffffffffffffffffffffffffffffffffffff), v4ea
    0x502: MSTORE v4d2(0x0), v500
    0x503: v503(0x20) = CONST 
    0x505: v505(0x20) = ADD v503(0x20), v4d2(0x0)
    0x508: MSTORE v505(0x20), v4d0(0x6)
    0x509: v509(0x20) = CONST 
    0x50b: v50b(0x40) = ADD v509(0x20), v505(0x20)
    0x50c: v50c(0x0) = CONST 
    0x50e: v50e = SHA3 v50c(0x0), v50b(0x40)
    0x511: SSTORE v50e, v4cf
    0x513: v513(0xa80b24550b104ae22c17d862f4c5be9ac103302030b6e01d4af785df4c22dc57) = CONST 
    0x534: v534 = CALLVALUE 
    0x535: v535 = CALLER 
    0x536: v536(0x40) = CONST 
    0x538: v538 = MLOAD v536(0x40)
    0x53c: MSTORE v538, v534
    0x53d: v53d(0x20) = CONST 
    0x53f: v53f = ADD v53d(0x20), v538
    0x541: v541(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x556: v556 = AND v541(0xffffffffffffffffffffffffffffffffffffffff), v535
    0x557: v557(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x56c: v56c = AND v557(0xffffffffffffffffffffffffffffffffffffffff), v556
    0x56e: MSTORE v53f, v56c
    0x56f: v56f(0x20) = CONST 
    0x571: v571 = ADD v56f(0x20), v53f
    0x576: v576(0x40) = CONST 
    0x578: v578 = MLOAD v576(0x40)
    0x57b: v57b = SUB v571, v578
    0x57d: LOG1 v578, v57b, v513(0xa80b24550b104ae22c17d862f4c5be9ac103302030b6e01d4af785df4c22dc57)
    0x57e: JUMP v157(0x15e)

    Begin block 0x15e
    prev=[0x48a], succ=[]
    =================================
    0x15f: STOP 

}

function winnersPot()() public {
    Begin block 0x160
    prev=[], succ=[0x168, 0x16c]
    =================================
    0x161: v161 = CALLVALUE 
    0x163: v163 = ISZERO v161
    0x164: v164(0x16c) = CONST 
    0x167: JUMPI v164(0x16c), v163

    Begin block 0x168
    prev=[0x160], succ=[]
    =================================
    0x168: v168(0x0) = CONST 
    0x16b: REVERT v168(0x0), v168(0x0)

    Begin block 0x16c
    prev=[0x160], succ=[0x57f]
    =================================
    0x16e: v16e(0x175) = CONST 
    0x171: v171(0x57f) = CONST 
    0x174: JUMP v171(0x57f)

    Begin block 0x57f
    prev=[0x16c], succ=[0x5a3, 0x5a4]
    =================================
    0x580: v580(0x0) = CONST 
    0x582: v582(0x2) = CONST 
    0x584: v584 = ADDRESS 
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59a: v59a = AND v585(0xffffffffffffffffffffffffffffffffffffffff), v584
    0x59b: v59b = BALANCE v59a
    0x59d: v59d(0x0) = ISZERO v582(0x2)
    0x59e: v59e(0x1) = ISZERO v59d(0x0)
    0x59f: v59f(0x5a4) = CONST 
    0x5a2: JUMPI v59f(0x5a4), v59e(0x1)

    Begin block 0x5a3
    prev=[0x57f], succ=[]
    =================================
    0x5a3: THROW 

    Begin block 0x5a4
    prev=[0x57f], succ=[0x175]
    =================================
    0x5a5: v5a5 = DIV v59b, v582(0x2)
    0x5a9: JUMP v16e(0x175)

    Begin block 0x175
    prev=[0x5a4], succ=[]
    =================================
    0x176: v176(0x40) = CONST 
    0x178: v178 = MLOAD v176(0x40)
    0x17c: MSTORE v178, v5a5
    0x17d: v17d(0x20) = CONST 
    0x17f: v17f = ADD v17d(0x20), v178
    0x183: v183(0x40) = CONST 
    0x185: v185 = MLOAD v183(0x40)
    0x188: v188 = SUB v17f, v185
    0x18a: RETURN v185, v188

}

function play()() public {
    Begin block 0x18b
    prev=[], succ=[0x193, 0x197]
    =================================
    0x18c: v18c = CALLVALUE 
    0x18e: v18e = ISZERO v18c
    0x18f: v18f(0x197) = CONST 
    0x192: JUMPI v18f(0x197), v18e

    Begin block 0x193
    prev=[0x18b], succ=[]
    =================================
    0x193: v193(0x0) = CONST 
    0x196: REVERT v193(0x0), v193(0x0)

    Begin block 0x197
    prev=[0x18b], succ=[0x1a0]
    =================================
    0x199: v199(0x1a0) = CONST 
    0x19c: v19c(0x5aa) = CONST 
    0x19f: CALLPRIVATE v19c(0x5aa), v199(0x1a0)

    Begin block 0x1a0
    prev=[0x197], succ=[]
    =================================
    0x1a1: STOP 

}

function currentBetLimit()() public {
    Begin block 0x1a2
    prev=[], succ=[0x1aa, 0x1ae]
    =================================
    0x1a3: v1a3 = CALLVALUE 
    0x1a5: v1a5 = ISZERO v1a3
    0x1a6: v1a6(0x1ae) = CONST 
    0x1a9: JUMPI v1a6(0x1ae), v1a5

    Begin block 0x1aa
    prev=[0x1a2], succ=[]
    =================================
    0x1aa: v1aa(0x0) = CONST 
    0x1ad: REVERT v1aa(0x0), v1aa(0x0)

    Begin block 0x1ae
    prev=[0x1a2], succ=[0x851]
    =================================
    0x1b0: v1b0(0x1b7) = CONST 
    0x1b3: v1b3(0x851) = CONST 
    0x1b6: JUMP v1b3(0x851)

    Begin block 0x851
    prev=[0x1ae], succ=[0x1b7]
    =================================
    0x852: v852(0x0) = CONST 
    0x854: v854(0x1) = CONST 
    0x856: v856 = SLOAD v854(0x1)
    0x85a: JUMP v1b0(0x1b7)

    Begin block 0x1b7
    prev=[0x851], succ=[]
    =================================
    0x1b8: v1b8(0x40) = CONST 
    0x1ba: v1ba = MLOAD v1b8(0x40)
    0x1be: MSTORE v1ba, v856
    0x1bf: v1bf(0x20) = CONST 
    0x1c1: v1c1 = ADD v1bf(0x20), v1ba
    0x1c5: v1c5(0x40) = CONST 
    0x1c7: v1c7 = MLOAD v1c5(0x40)
    0x1ca: v1ca = SUB v1c1, v1c7
    0x1cc: RETURN v1c7, v1ca

}

function AdjustBetAmounts(uint256)() public {
    Begin block 0x1cd
    prev=[], succ=[0x1d5, 0x1d9]
    =================================
    0x1ce: v1ce = CALLVALUE 
    0x1d0: v1d0 = ISZERO v1ce
    0x1d1: v1d1(0x1d9) = CONST 
    0x1d4: JUMPI v1d1(0x1d9), v1d0

    Begin block 0x1d5
    prev=[0x1cd], succ=[]
    =================================
    0x1d5: v1d5(0x0) = CONST 
    0x1d8: REVERT v1d5(0x0), v1d5(0x0)

    Begin block 0x1d9
    prev=[0x1cd], succ=[0x85b]
    =================================
    0x1db: v1db(0x1f8) = CONST 
    0x1de: v1de(0x4) = CONST 
    0x1e1: v1e1 = CALLDATASIZE 
    0x1e2: v1e2 = SUB v1e1, v1de(0x4)
    0x1e4: v1e4 = ADD v1de(0x4), v1e2
    0x1e8: v1e8 = CALLDATALOAD v1de(0x4)
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec(0x24) = ADD v1ea(0x20), v1de(0x4)
    0x1f4: v1f4(0x85b) = CONST 
    0x1f7: JUMP v1f4(0x85b)

    Begin block 0x85b
    prev=[0x1d9], succ=[0x8b3, 0x8b7]
    =================================
    0x85c: v85c(0x4) = CONST 
    0x85e: v85e(0x0) = CONST 
    0x861: v861 = SLOAD v85c(0x4)
    0x863: v863(0x100) = CONST 
    0x866: v866(0x1) = EXP v863(0x100), v85e(0x0)
    0x868: v868 = DIV v861, v866(0x1)
    0x869: v869(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x87e: v87e = AND v869(0xffffffffffffffffffffffffffffffffffffffff), v868
    0x87f: v87f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x894: v894 = AND v87f(0xffffffffffffffffffffffffffffffffffffffff), v87e
    0x895: v895 = CALLER 
    0x896: v896(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ab: v8ab = AND v896(0xffffffffffffffffffffffffffffffffffffffff), v895
    0x8ac: v8ac = EQ v8ab, v894
    0x8ad: v8ad = ISZERO v8ac
    0x8ae: v8ae = ISZERO v8ad
    0x8af: v8af(0x8b7) = CONST 
    0x8b2: JUMPI v8af(0x8b7), v8ae

    Begin block 0x8b3
    prev=[0x85b], succ=[]
    =================================
    0x8b3: v8b3(0x0) = CONST 
    0x8b6: REVERT v8b3(0x0), v8b3(0x0)

    Begin block 0x8b7
    prev=[0x85b], succ=[0x1f8]
    =================================
    0x8b9: v8b9(0x1) = CONST 
    0x8bd: SSTORE v8b9(0x1), v1e8
    0x8bf: v8bf(0xef48e66fb88206878d57ed4cdb4b0a5e9428962ea5b7b5b17950f0837249a944) = CONST 
    0x8e0: v8e0(0x1) = CONST 
    0x8e2: v8e2 = SLOAD v8e0(0x1)
    0x8e3: v8e3(0x40) = CONST 
    0x8e5: v8e5 = MLOAD v8e3(0x40)
    0x8e9: MSTORE v8e5, v8e2
    0x8ea: v8ea(0x20) = CONST 
    0x8ec: v8ec = ADD v8ea(0x20), v8e5
    0x8f0: v8f0(0x40) = CONST 
    0x8f2: v8f2 = MLOAD v8f0(0x40)
    0x8f5: v8f5 = SUB v8ec, v8f2
    0x8f7: LOG1 v8f2, v8f5, v8bf(0xef48e66fb88206878d57ed4cdb4b0a5e9428962ea5b7b5b17950f0837249a944)
    0x8f9: JUMP v1db(0x1f8)

    Begin block 0x1f8
    prev=[0x8b7], succ=[]
    =================================
    0x1f9: STOP 

}

function transferAnyERC20Token(address,address,uint256)() public {
    Begin block 0x1fa
    prev=[], succ=[0x202, 0x206]
    =================================
    0x1fb: v1fb = CALLVALUE 
    0x1fd: v1fd = ISZERO v1fb
    0x1fe: v1fe(0x206) = CONST 
    0x201: JUMPI v1fe(0x206), v1fd

    Begin block 0x202
    prev=[0x1fa], succ=[]
    =================================
    0x202: v202(0x0) = CONST 
    0x205: REVERT v202(0x0), v202(0x0)

    Begin block 0x206
    prev=[0x1fa], succ=[0x8fa]
    =================================
    0x208: v208(0x265) = CONST 
    0x20b: v20b(0x4) = CONST 
    0x20e: v20e = CALLDATASIZE 
    0x20f: v20f = SUB v20e, v20b(0x4)
    0x211: v211 = ADD v20b(0x4), v20f
    0x215: v215 = CALLDATALOAD v20b(0x4)
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b: v22b = AND v216(0xffffffffffffffffffffffffffffffffffffffff), v215
    0x22d: v22d(0x20) = CONST 
    0x22f: v22f(0x24) = ADD v22d(0x20), v20b(0x4)
    0x235: v235 = CALLDATALOAD v22f(0x24)
    0x236: v236(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24b: v24b = AND v236(0xffffffffffffffffffffffffffffffffffffffff), v235
    0x24d: v24d(0x20) = CONST 
    0x24f: v24f(0x44) = ADD v24d(0x20), v22f(0x24)
    0x255: v255 = CALLDATALOAD v24f(0x44)
    0x257: v257(0x20) = CONST 
    0x259: v259(0x64) = ADD v257(0x20), v24f(0x44)
    0x261: v261(0x8fa) = CONST 
    0x264: JUMP v261(0x8fa)

    Begin block 0x8fa
    prev=[0x206], succ=[0x954, 0x958]
    =================================
    0x8fb: v8fb(0x0) = CONST 
    0x8fd: v8fd(0x4) = CONST 
    0x8ff: v8ff(0x0) = CONST 
    0x902: v902 = SLOAD v8fd(0x4)
    0x904: v904(0x100) = CONST 
    0x907: v907(0x1) = EXP v904(0x100), v8ff(0x0)
    0x909: v909 = DIV v902, v907(0x1)
    0x90a: v90a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91f: v91f = AND v90a(0xffffffffffffffffffffffffffffffffffffffff), v909
    0x920: v920(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x935: v935 = AND v920(0xffffffffffffffffffffffffffffffffffffffff), v91f
    0x936: v936 = CALLER 
    0x937: v937(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94c: v94c = AND v937(0xffffffffffffffffffffffffffffffffffffffff), v936
    0x94d: v94d = EQ v94c, v935
    0x94e: v94e = ISZERO v94d
    0x94f: v94f = ISZERO v94e
    0x950: v950(0x958) = CONST 
    0x953: JUMPI v950(0x958), v94f

    Begin block 0x954
    prev=[0x8fa], succ=[]
    =================================
    0x954: v954(0x0) = CONST 
    0x957: REVERT v954(0x0), v954(0x0)

    Begin block 0x958
    prev=[0x8fa], succ=[0x9f7, 0x9fb]
    =================================
    0x95a: v95a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96f: v96f = AND v95a(0xffffffffffffffffffffffffffffffffffffffff), v22b
    0x970: v970(0xa9059cbb) = CONST 
    0x977: v977(0x40) = CONST 
    0x979: v979 = MLOAD v977(0x40)
    0x97b: v97b(0xffffffff) = CONST 
    0x980: v980(0xa9059cbb) = AND v97b(0xffffffff), v970(0xa9059cbb)
    0x981: v981(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x99f: v99f(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v981(0x100000000000000000000000000000000000000000000000000000000), v980(0xa9059cbb)
    0x9a1: MSTORE v979, v99f(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x9a2: v9a2(0x4) = CONST 
    0x9a4: v9a4 = ADD v9a2(0x4), v979
    0x9a7: v9a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9bc: v9bc = AND v9a7(0xffffffffffffffffffffffffffffffffffffffff), v24b
    0x9bd: v9bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d2: v9d2 = AND v9bd(0xffffffffffffffffffffffffffffffffffffffff), v9bc
    0x9d4: MSTORE v9a4, v9d2
    0x9d5: v9d5(0x20) = CONST 
    0x9d7: v9d7 = ADD v9d5(0x20), v9a4
    0x9da: MSTORE v9d7, v255
    0x9db: v9db(0x20) = CONST 
    0x9dd: v9dd = ADD v9db(0x20), v9d7
    0x9e2: v9e2(0x20) = CONST 
    0x9e4: v9e4(0x40) = CONST 
    0x9e6: v9e6 = MLOAD v9e4(0x40)
    0x9e9: v9e9 = SUB v9dd, v9e6
    0x9eb: v9eb(0x0) = CONST 
    0x9ef: v9ef = EXTCODESIZE v96f
    0x9f0: v9f0 = ISZERO v9ef
    0x9f2: v9f2 = ISZERO v9f0
    0x9f3: v9f3(0x9fb) = CONST 
    0x9f6: JUMPI v9f3(0x9fb), v9f2

    Begin block 0x9f7
    prev=[0x958], succ=[]
    =================================
    0x9f7: v9f7(0x0) = CONST 
    0x9fa: REVERT v9f7(0x0), v9f7(0x0)

    Begin block 0x9fb
    prev=[0x958], succ=[0xa06, 0xa0f]
    =================================
    0x9fd: v9fd = GAS 
    0x9fe: v9fe = CALL v9fd, v96f, v9eb(0x0), v9e6, v9e9, v9e6, v9e2(0x20)
    0x9ff: v9ff = ISZERO v9fe
    0xa01: va01 = ISZERO v9ff
    0xa02: va02(0xa0f) = CONST 
    0xa05: JUMPI va02(0xa0f), va01

    Begin block 0xa06
    prev=[0x9fb], succ=[]
    =================================
    0xa06: va06 = RETURNDATASIZE 
    0xa07: va07(0x0) = CONST 
    0xa0a: RETURNDATACOPY va07(0x0), va07(0x0), va06
    0xa0b: va0b = RETURNDATASIZE 
    0xa0c: va0c(0x0) = CONST 
    0xa0e: REVERT va0c(0x0), va0b

    Begin block 0xa0f
    prev=[0x9fb], succ=[0xa21, 0xa25]
    =================================
    0xa14: va14(0x40) = CONST 
    0xa16: va16 = MLOAD va14(0x40)
    0xa17: va17 = RETURNDATASIZE 
    0xa18: va18(0x20) = CONST 
    0xa1b: va1b = LT va17, va18(0x20)
    0xa1c: va1c = ISZERO va1b
    0xa1d: va1d(0xa25) = CONST 
    0xa20: JUMPI va1d(0xa25), va1c

    Begin block 0xa21
    prev=[0xa0f], succ=[]
    =================================
    0xa21: va21(0x0) = CONST 
    0xa24: REVERT va21(0x0), va21(0x0)

    Begin block 0xa25
    prev=[0xa0f], succ=[0x265]
    =================================
    0xa27: va27 = ADD va16, va17
    0xa2b: va2b = MLOAD va16
    0xa2d: va2d(0x20) = CONST 
    0xa2f: va2f = ADD va2d(0x20), va16
    0xa3e: JUMP v208(0x265)

    Begin block 0x265
    prev=[0xa25], succ=[]
    =================================
    0x266: v266(0x40) = CONST 
    0x268: v268 = MLOAD v266(0x40)
    0x26b: v26b = ISZERO va2b
    0x26c: v26c = ISZERO v26b
    0x26d: v26d = ISZERO v26c
    0x26e: v26e = ISZERO v26d
    0x270: MSTORE v268, v26e
    0x271: v271(0x20) = CONST 
    0x273: v273 = ADD v271(0x20), v268
    0x277: v277(0x40) = CONST 
    0x279: v279 = MLOAD v277(0x40)
    0x27c: v27c = SUB v273, v279
    0x27e: RETURN v279, v27c

}

function hasPlayerWagered(address)() public {
    Begin block 0x27f
    prev=[], succ=[0x287, 0x28b]
    =================================
    0x280: v280 = CALLVALUE 
    0x282: v282 = ISZERO v280
    0x283: v283(0x28b) = CONST 
    0x286: JUMPI v283(0x28b), v282

    Begin block 0x287
    prev=[0x27f], succ=[]
    =================================
    0x287: v287(0x0) = CONST 
    0x28a: REVERT v287(0x0), v287(0x0)

    Begin block 0x28b
    prev=[0x27f], succ=[0x2c0]
    =================================
    0x28d: v28d(0x2c0) = CONST 
    0x290: v290(0x4) = CONST 
    0x293: v293 = CALLDATASIZE 
    0x294: v294 = SUB v293, v290(0x4)
    0x296: v296 = ADD v290(0x4), v294
    0x29a: v29a = CALLDATALOAD v290(0x4)
    0x29b: v29b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b0: v2b0 = AND v29b(0xffffffffffffffffffffffffffffffffffffffff), v29a
    0x2b2: v2b2(0x20) = CONST 
    0x2b4: v2b4(0x24) = ADD v2b2(0x20), v290(0x4)
    0x2bc: v2bc(0xa3f) = CONST 
    0x2bf: v2bf_0 = CALLPRIVATE v2bc(0xa3f), v2b0, v28d(0x2c0)

    Begin block 0x2c0
    prev=[0x28b], succ=[]
    =================================
    0x2c1: v2c1(0x40) = CONST 
    0x2c3: v2c3 = MLOAD v2c1(0x40)
    0x2c6: v2c6 = ISZERO v2bf_0
    0x2c7: v2c7 = ISZERO v2c6
    0x2c8: v2c8 = ISZERO v2c7
    0x2c9: v2c9 = ISZERO v2c8
    0x2cb: MSTORE v2c3, v2c9
    0x2cc: v2cc(0x20) = CONST 
    0x2ce: v2ce = ADD v2cc(0x20), v2c3
    0x2d2: v2d2(0x40) = CONST 
    0x2d4: v2d4 = MLOAD v2d2(0x40)
    0x2d7: v2d7 = SUB v2ce, v2d4
    0x2d9: RETURN v2d4, v2d7

}

function donate()() public {
    Begin block 0x2da
    prev=[], succ=[0x2e2]
    =================================
    0x2db: v2db(0x2e2) = CONST 
    0x2de: v2de(0xa9b) = CONST 
    0x2e1: CALLPRIVATE v2de(0xa9b), v2db(0x2e2)

    Begin block 0x2e2
    prev=[0x2da], succ=[]
    =================================
    0x2e3: STOP 

}

function 0x5aa(v5aaarg0) private {
    Begin block 0x5aa
    prev=[], succ=[0x5c4, 0x5c8]
    =================================
    0x5ab: v5ab(0x0) = CONST 
    0x5ae: v5ae(0x7) = CONST 
    0x5b0: v5b0(0x0) = CONST 
    0x5b3: v5b3 = SLOAD v5ae(0x7)
    0x5b5: v5b5(0x100) = CONST 
    0x5b8: v5b8(0x1) = EXP v5b5(0x100), v5b0(0x0)
    0x5ba: v5ba = DIV v5b3, v5b8(0x1)
    0x5bb: v5bb(0xff) = CONST 
    0x5bd: v5bd = AND v5bb(0xff), v5ba
    0x5be: v5be = ISZERO v5bd
    0x5bf: v5bf = ISZERO v5be
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5aa], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5aa], succ=[0x5fe, 0x602]
    =================================
    0x5c9: v5c9 = ORIGIN 
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e0: v5e0 = CALLER 
    0x5e1: v5e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f6: v5f6 = AND v5e1(0xffffffffffffffffffffffffffffffffffffffff), v5e0
    0x5f7: v5f7 = EQ v5f6, v5df
    0x5f8: v5f8 = ISZERO v5f7
    0x5f9: v5f9 = ISZERO v5f8
    0x5fa: v5fa(0x602) = CONST 
    0x5fd: JUMPI v5fa(0x602), v5f9

    Begin block 0x5fe
    prev=[0x5c8], succ=[]
    =================================
    0x5fe: v5fe(0x0) = CONST 
    0x601: REVERT v5fe(0x0), v5fe(0x0)

    Begin block 0x602
    prev=[0x5c8], succ=[0x64c, 0x650]
    =================================
    0x603: v603(0x0) = CONST 
    0x605: v605(0x6) = CONST 
    0x607: v607(0x0) = CONST 
    0x609: v609 = CALLER 
    0x60a: v60a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61f: v61f = AND v60a(0xffffffffffffffffffffffffffffffffffffffff), v609
    0x620: v620(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x635: v635 = AND v620(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x637: MSTORE v607(0x0), v635
    0x638: v638(0x20) = CONST 
    0x63a: v63a(0x20) = ADD v638(0x20), v607(0x0)
    0x63d: MSTORE v63a(0x20), v605(0x6)
    0x63e: v63e(0x20) = CONST 
    0x640: v640(0x40) = ADD v63e(0x20), v63a(0x20)
    0x641: v641(0x0) = CONST 
    0x643: v643 = SHA3 v641(0x0), v640(0x40)
    0x644: v644 = SLOAD v643
    0x645: v645 = GT v644, v603(0x0)
    0x646: v646 = ISZERO v645
    0x647: v647 = ISZERO v646
    0x648: v648(0x650) = CONST 
    0x64b: JUMPI v648(0x650), v647

    Begin block 0x64c
    prev=[0x602], succ=[]
    =================================
    0x64c: v64c(0x0) = CONST 
    0x64f: REVERT v64c(0x0), v64c(0x0)

    Begin block 0x650
    prev=[0x602], succ=[0x69b, 0x848]
    =================================
    0x651: v651(0x5) = CONST 
    0x653: v653(0x0) = CONST 
    0x655: v655 = CALLER 
    0x656: v656(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x66b: v66b = AND v656(0xffffffffffffffffffffffffffffffffffffffff), v655
    0x66c: v66c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x681: v681 = AND v66c(0xffffffffffffffffffffffffffffffffffffffff), v66b
    0x683: MSTORE v653(0x0), v681
    0x684: v684(0x20) = CONST 
    0x686: v686(0x20) = ADD v684(0x20), v653(0x0)
    0x689: MSTORE v686(0x20), v651(0x5)
    0x68a: v68a(0x20) = CONST 
    0x68c: v68c(0x40) = ADD v68a(0x20), v686(0x20)
    0x68d: v68d(0x0) = CONST 
    0x68f: v68f = SHA3 v68d(0x0), v68c(0x40)
    0x690: v690 = SLOAD v68f
    0x693: v693 = NUMBER 
    0x695: v695 = LT v690, v693
    0x696: v696 = ISZERO v695
    0x697: v697(0x848) = CONST 
    0x69a: JUMPI v697(0x848), v696

    Begin block 0x69b
    prev=[0x650], succ=[0x7a5]
    =================================
    0x69b: v69b(0x0) = CONST 
    0x69d: v69d(0x5) = CONST 
    0x69f: v69f(0x0) = CONST 
    0x6a1: v6a1 = CALLER 
    0x6a2: v6a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b7: v6b7 = AND v6a2(0xffffffffffffffffffffffffffffffffffffffff), v6a1
    0x6b8: v6b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cd: v6cd = AND v6b8(0xffffffffffffffffffffffffffffffffffffffff), v6b7
    0x6cf: MSTORE v69f(0x0), v6cd
    0x6d0: v6d0(0x20) = CONST 
    0x6d2: v6d2(0x20) = ADD v6d0(0x20), v69f(0x0)
    0x6d5: MSTORE v6d2(0x20), v69d(0x5)
    0x6d6: v6d6(0x20) = CONST 
    0x6d8: v6d8(0x40) = ADD v6d6(0x20), v6d2(0x20)
    0x6d9: v6d9(0x0) = CONST 
    0x6db: v6db = SHA3 v6d9(0x0), v6d8(0x40)
    0x6de: SSTORE v6db, v69b(0x0)
    0x6e0: v6e0(0x0) = CONST 
    0x6e2: v6e2(0x6) = CONST 
    0x6e4: v6e4(0x0) = CONST 
    0x6e6: v6e6 = CALLER 
    0x6e7: v6e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fc: v6fc = AND v6e7(0xffffffffffffffffffffffffffffffffffffffff), v6e6
    0x6fd: v6fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x712: v712 = AND v6fd(0xffffffffffffffffffffffffffffffffffffffff), v6fc
    0x714: MSTORE v6e4(0x0), v712
    0x715: v715(0x20) = CONST 
    0x717: v717(0x20) = ADD v715(0x20), v6e4(0x0)
    0x71a: MSTORE v717(0x20), v6e2(0x6)
    0x71b: v71b(0x20) = CONST 
    0x71d: v71d(0x40) = ADD v71b(0x20), v717(0x20)
    0x71e: v71e(0x0) = CONST 
    0x720: v720 = SHA3 v71e(0x0), v71d(0x40)
    0x723: SSTORE v720, v6e0(0x0)
    0x725: v725(0x1) = CONST 
    0x727: v727(0x2) = CONST 
    0x729: v729 = SLOAD v727(0x2)
    0x72b: v72b = BLOCKHASH v690
    0x72c: v72c = CALLER 
    0x72d: v72d(0x40) = CONST 
    0x72f: v72f = MLOAD v72d(0x40)
    0x730: v730(0x20) = CONST 
    0x732: v732 = ADD v730(0x20), v72f
    0x735: v735(0x0) = CONST 
    0x737: v737(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v735(0x0)
    0x738: v738 = AND v737(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v72b
    0x739: v739(0x0) = CONST 
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v739(0x0)
    0x73c: v73c = AND v73b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v738
    0x73e: MSTORE v732, v73c
    0x73f: v73f(0x20) = CONST 
    0x741: v741 = ADD v73f(0x20), v732
    0x743: v743(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x758: v758 = AND v743(0xffffffffffffffffffffffffffffffffffffffff), v72c
    0x759: v759(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76e: v76e = AND v759(0xffffffffffffffffffffffffffffffffffffffff), v758
    0x76f: v76f(0x1000000000000000000000000) = CONST 
    0x77d: v77d = MUL v76f(0x1000000000000000000000000), v76e
    0x77f: MSTORE v741, v77d
    0x780: v780(0x14) = CONST 
    0x782: v782 = ADD v780(0x14), v741
    0x787: v787(0x40) = CONST 
    0x789: v789 = MLOAD v787(0x40)
    0x78a: v78a(0x20) = CONST 
    0x78e: v78e = SUB v782, v789
    0x78f: v78f = SUB v78e, v78a(0x20)
    0x791: MSTORE v789, v78f
    0x793: v793(0x40) = CONST 
    0x795: MSTORE v793(0x40), v782
    0x796: v796(0x40) = CONST 
    0x798: v798 = MLOAD v796(0x40)
    0x79c: v79c = MLOAD v789
    0x79e: v79e(0x20) = CONST 
    0x7a0: v7a0 = ADD v79e(0x20), v789
    0x1d94: v1d94(0x7a5) = CONST 
    0x1db4: JUMP v1d94(0x7a5)

    Begin block 0x7a5
    prev=[0x69b, 0x7b0], succ=[0x7b0, 0x7ca]
    =================================
    0x7a5_0x2: v7a5_2 = PHI v79c, v7c3
    0x7a6: v7a6(0x20) = CONST 
    0x7a9: v7a9 = LT v7a5_2, v7a6(0x20)
    0x7aa: v7aa = ISZERO v7a9
    0x7ab: v7ab = ISZERO v7aa
    0x7ac: v7ac(0x7ca) = CONST 
    0x7af: JUMPI v7ac(0x7ca), v7ab

    Begin block 0x7b0
    prev=[0x7a5], succ=[0x7a5]
    =================================
    0x7b0_0x0: v7b0_0 = PHI v7a0, v7bd
    0x7b0_0x1: v7b0_1 = PHI v798, v7b7
    0x7b0_0x2: v7b0_2 = PHI v79c, v7c3
    0x7b1: v7b1 = MLOAD v7b0_0
    0x7b3: MSTORE v7b0_1, v7b1
    0x7b4: v7b4(0x20) = CONST 
    0x7b7: v7b7 = ADD v7b0_1, v7b4(0x20)
    0x7ba: v7ba(0x20) = CONST 
    0x7bd: v7bd = ADD v7b0_0, v7ba(0x20)
    0x7c0: v7c0(0x20) = CONST 
    0x7c3: v7c3 = SUB v7b0_2, v7c0(0x20)
    0x7c6: v7c6(0x7a5) = CONST 
    0x7c9: JUMP v7c6(0x7a5)

    Begin block 0x7ca
    prev=[0x7a5], succ=[0x803, 0x804]
    =================================
    0x7ca_0x0: v7ca_0 = PHI v7a0, v7bd
    0x7ca_0x1: v7ca_1 = PHI v798, v7b7
    0x7ca_0x2: v7ca_2 = PHI v79c, v7c3
    0x7cb: v7cb(0x1) = CONST 
    0x7ce: v7ce(0x20) = CONST 
    0x7d0: v7d0 = SUB v7ce(0x20), v7ca_2
    0x7d1: v7d1(0x100) = CONST 
    0x7d4: v7d4 = EXP v7d1(0x100), v7d0
    0x7d5: v7d5 = SUB v7d4, v7cb(0x1)
    0x7d7: v7d7 = NOT v7d5
    0x7d9: v7d9 = MLOAD v7ca_0
    0x7da: v7da = AND v7d9, v7d7
    0x7dd: v7dd = MLOAD v7ca_1
    0x7de: v7de = AND v7dd, v7d5
    0x7e1: v7e1 = OR v7da, v7de
    0x7e3: MSTORE v7ca_1, v7e1
    0x7ec: v7ec = ADD v79c, v798
    0x7f0: v7f0(0x40) = CONST 
    0x7f2: v7f2 = MLOAD v7f0(0x40)
    0x7f5: v7f5 = SUB v7ec, v7f2
    0x7f7: v7f7 = SHA3 v7f2, v7f5
    0x7f8: v7f8(0x1) = CONST 
    0x7fb: v7fb = DIV v7f7, v7f8(0x1)
    0x7fd: v7fd = ISZERO v729
    0x7fe: v7fe = ISZERO v7fd
    0x7ff: v7ff(0x804) = CONST 
    0x802: JUMPI v7ff(0x804), v7fe

    Begin block 0x803
    prev=[0x7ca], succ=[]
    =================================
    0x803: THROW 

    Begin block 0x804
    prev=[0x7ca], succ=[0x814, 0x815]
    =================================
    0x805: v805 = MOD v7fb, v729
    0x806: v806 = ADD v805, v725(0x1)
    0x809: v809(0x2) = CONST 
    0x80c: v80c = SLOAD v809(0x2)
    0x80e: v80e(0x0) = ISZERO v809(0x2)
    0x80f: v80f(0x1) = ISZERO v80e(0x0)
    0x810: v810(0x815) = CONST 
    0x813: JUMPI v810(0x815), v80f(0x1)

    Begin block 0x814
    prev=[0x804], succ=[]
    =================================
    0x814: THROW 

    Begin block 0x815
    prev=[0x804], succ=[0x81e, 0x82b]
    =================================
    0x816: v816 = DIV v80c, v809(0x2)
    0x818: v818 = EQ v806, v816
    0x819: v819 = ISZERO v818
    0x81a: v81a(0x82b) = CONST 
    0x81d: JUMPI v81a(0x82b), v819

    Begin block 0x81e
    prev=[0x815], succ=[0xac1]
    =================================
    0x81e: v81e(0x826) = CONST 
    0x821: v821 = CALLER 
    0x822: v822(0xac1) = CONST 
    0x825: JUMP v822(0xac1)

    Begin block 0xac1
    prev=[0x81e], succ=[0xae5, 0xae6]
    =================================
    0xac2: vac2(0x0) = CONST 
    0xac4: vac4(0x2) = CONST 
    0xac6: vac6 = ADDRESS 
    0xac7: vac7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadc: vadc = AND vac7(0xffffffffffffffffffffffffffffffffffffffff), vac6
    0xadd: vadd = BALANCE vadc
    0xadf: vadf(0x0) = ISZERO vac4(0x2)
    0xae0: vae0(0x1) = ISZERO vadf(0x0)
    0xae1: vae1(0xae6) = CONST 
    0xae4: JUMPI vae1(0xae6), vae0(0x1)

    Begin block 0xae5
    prev=[0xac1], succ=[]
    =================================
    0xae5: THROW 

    Begin block 0xae6
    prev=[0xac1], succ=[0xb26, 0xb2f]
    =================================
    0xae7: vae7 = DIV vadd, vac4(0x2)
    0xaeb: vaeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb00: vb00 = AND vaeb(0xffffffffffffffffffffffffffffffffffffffff), v821
    0xb01: vb01(0x8fc) = CONST 
    0xb07: vb07 = ISZERO vae7
    0xb08: vb08 = MUL vb07, vb01(0x8fc)
    0xb0a: vb0a(0x40) = CONST 
    0xb0c: vb0c = MLOAD vb0a(0x40)
    0xb0d: vb0d(0x0) = CONST 
    0xb0f: vb0f(0x40) = CONST 
    0xb11: vb11 = MLOAD vb0f(0x40)
    0xb14: vb14 = SUB vb0c, vb11
    0xb19: vb19 = CALL vb08, vb00, vae7, vb11, vb14, vb11, vb0d(0x0)
    0xb1f: vb1f = ISZERO vb19
    0xb21: vb21 = ISZERO vb1f
    0xb22: vb22(0xb2f) = CONST 
    0xb25: JUMPI vb22(0xb2f), vb21

    Begin block 0xb26
    prev=[0xae6], succ=[]
    =================================
    0xb26: vb26 = RETURNDATASIZE 
    0xb27: vb27(0x0) = CONST 
    0xb2a: RETURNDATACOPY vb27(0x0), vb27(0x0), vb26
    0xb2b: vb2b = RETURNDATASIZE 
    0xb2c: vb2c(0x0) = CONST 
    0xb2e: REVERT vb2c(0x0), vb2b

    Begin block 0xb2f
    prev=[0xae6], succ=[0x826]
    =================================
    0xb31: vb31(0x5099dd6dac0a84e5cc1d9629b2e349cc5123e62fff80006667b71ca663638fc8) = CONST 
    0xb54: vb54(0x40) = CONST 
    0xb56: vb56 = MLOAD vb54(0x40)
    0xb5a: MSTORE vb56, vae7
    0xb5b: vb5b(0x20) = CONST 
    0xb5d: vb5d = ADD vb5b(0x20), vb56
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb74: vb74 = AND vb5f(0xffffffffffffffffffffffffffffffffffffffff), v821
    0xb75: vb75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8a: vb8a = AND vb75(0xffffffffffffffffffffffffffffffffffffffff), vb74
    0xb8c: MSTORE vb5d, vb8a
    0xb8d: vb8d(0x20) = CONST 
    0xb8f: vb8f = ADD vb8d(0x20), vb5d
    0xb94: vb94(0x40) = CONST 
    0xb96: vb96 = MLOAD vb94(0x40)
    0xb99: vb99 = SUB vb8f, vb96
    0xb9b: LOG1 vb96, vb99, vb31(0x5099dd6dac0a84e5cc1d9629b2e349cc5123e62fff80006667b71ca663638fc8)
    0xb9e: JUMP v81e(0x826)

    Begin block 0x826
    prev=[0xb2f], succ=[0x6388]
    =================================
    0x827: v827(0x6388) = CONST 
    0x82a: JUMP v827(0x6388)

    Begin block 0x6388
    prev=[0x826], succ=[0x643b]
    =================================
    0x6389: v6389(0x643b) = CONST 
    0x638c: JUMP v6389(0x643b)

    Begin block 0x643b
    prev=[0x6388], succ=[]
    =================================
    0x643e: RETURNPRIVATE v5aaarg0

    Begin block 0x82b
    prev=[0x815], succ=[0x83b, 0x83c]
    =================================
    0x82c: v82c(0x842) = CONST 
    0x82f: v82f(0x2) = CONST 
    0x831: v831(0x1) = CONST 
    0x833: v833 = SLOAD v831(0x1)
    0x835: v835(0x0) = ISZERO v82f(0x2)
    0x836: v836(0x1) = ISZERO v835(0x0)
    0x837: v837(0x83c) = CONST 
    0x83a: JUMPI v837(0x83c), v836(0x1)

    Begin block 0x83b
    prev=[0x82b], succ=[]
    =================================
    0x83b: THROW 

    Begin block 0x83c
    prev=[0x82b], succ=[0xb9f]
    =================================
    0x83d: v83d = DIV v833, v82f(0x2)
    0x83e: v83e(0xb9f) = CONST 
    0x841: JUMP v83e(0xb9f)

    Begin block 0xb9f
    prev=[0x83c], succ=[0x842]
    =================================
    0xba0: vba0(0x0) = CONST 
    0xba4: vba4 = SLOAD vba0(0x0)
    0xba6: vba6(0x100) = CONST 
    0xba9: vba9(0x1) = EXP vba6(0x100), vba0(0x0)
    0xbab: vbab = DIV vba4, vba9(0x1)
    0xbac: vbac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc1: vbc1 = AND vbac(0xffffffffffffffffffffffffffffffffffffffff), vbab
    0xbc2: vbc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd7: vbd7 = AND vbc2(0xffffffffffffffffffffffffffffffffffffffff), vbc1
    0xbd9: vbd9(0x40) = CONST 
    0xbdb: vbdb = MLOAD vbd9(0x40)
    0xbde: vbde(0x646f6e6174652829000000000000000000000000000000000000000000000000) = CONST 
    0xc00: MSTORE vbdb, vbde(0x646f6e6174652829000000000000000000000000000000000000000000000000)
    0xc02: vc02(0x8) = CONST 
    0xc04: vc04 = ADD vc02(0x8), vbdb
    0xc07: vc07(0x40) = CONST 
    0xc09: vc09 = MLOAD vc07(0x40)
    0xc0c: vc0c = SUB vc04, vc09
    0xc0e: vc0e = SHA3 vc09, vc0c
    0xc0f: vc0f(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xc2e: vc2e = DIV vc0e, vc0f(0x100000000000000000000000000000000000000000000000000000000)
    0xc30: vc30(0x40) = CONST 
    0xc32: vc32 = MLOAD vc30(0x40)
    0xc34: vc34(0xffffffff) = CONST 
    0xc39: vc39 = AND vc34(0xffffffff), vc2e
    0xc3a: vc3a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xc58: vc58 = MUL vc3a(0x100000000000000000000000000000000000000000000000000000000), vc39
    0xc5a: MSTORE vc32, vc58
    0xc5b: vc5b(0x4) = CONST 
    0xc5d: vc5d = ADD vc5b(0x4), vc32
    0xc5e: vc5e(0x0) = CONST 
    0xc60: vc60(0x40) = CONST 
    0xc62: vc62 = MLOAD vc60(0x40)
    0xc65: vc65 = SUB vc5d, vc62
    0xc69: vc69 = GAS 
    0xc6a: vc6a = CALL vc69, vbd7, v83d, vc62, vc65, vc62, vc5e(0x0)
    0xc72: vc72(0x8) = CONST 
    0xc74: vc74(0x0) = CONST 
    0xc78: vc78 = SLOAD vc72(0x8)
    0xc79: vc79 = ADD vc78, v83d
    0xc7f: SSTORE vc72(0x8), vc79
    0xc81: vc81(0xab82b3e5e38e6ec2d1f614aee68998a46f6c67b0ddda5ae9a5fee7360cd63f33) = CONST 
    0xca3: vca3 = CALLER 
    0xca4: vca4(0x40) = CONST 
    0xca6: vca6 = MLOAD vca4(0x40)
    0xcaa: MSTORE vca6, v83d
    0xcab: vcab(0x20) = CONST 
    0xcad: vcad = ADD vcab(0x20), vca6
    0xcaf: vcaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc4: vcc4 = AND vcaf(0xffffffffffffffffffffffffffffffffffffffff), vca3
    0xcc5: vcc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcda: vcda = AND vcc5(0xffffffffffffffffffffffffffffffffffffffff), vcc4
    0xcdc: MSTORE vcad, vcda
    0xcdd: vcdd(0x20) = CONST 
    0xcdf: vcdf = ADD vcdd(0x20), vcad
    0xce4: vce4(0x40) = CONST 
    0xce6: vce6 = MLOAD vce4(0x40)
    0xce9: vce9 = SUB vcdf, vce6
    0xceb: LOG1 vce6, vce9, vc81(0xab82b3e5e38e6ec2d1f614aee68998a46f6c67b0ddda5ae9a5fee7360cd63f33)
    0xced: JUMP v82c(0x842)

    Begin block 0x842
    prev=[0xb9f], succ=[0x6417]
    =================================
    0x2794: v2794(0x6417) = CONST 
    0x27b4: JUMP v2794(0x6417)

    Begin block 0x6417
    prev=[0x842], succ=[0x645e]
    =================================
    0x6418: v6418(0x645e) = CONST 
    0x641b: JUMP v6418(0x645e)

    Begin block 0x645e
    prev=[0x6417], succ=[]
    =================================
    0x6461: RETURNPRIVATE v5aaarg0

    Begin block 0x848
    prev=[0x650], succ=[]
    =================================
    0x849: v849(0x0) = CONST 
    0x84c: REVERT v849(0x0), v849(0x0)

}

function 0xa3f(va3farg0, va3farg1) private {
    Begin block 0xa3f
    prev=[], succ=[0xa89, 0xa91]
    =================================
    0xa40: va40(0x0) = CONST 
    0xa43: va43(0x6) = CONST 
    0xa45: va45(0x0) = CONST 
    0xa48: va48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5d: va5d = AND va48(0xffffffffffffffffffffffffffffffffffffffff), va3farg0
    0xa5e: va5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa73: va73 = AND va5e(0xffffffffffffffffffffffffffffffffffffffff), va5d
    0xa75: MSTORE va45(0x0), va73
    0xa76: va76(0x20) = CONST 
    0xa78: va78(0x20) = ADD va76(0x20), va45(0x0)
    0xa7b: MSTORE va78(0x20), va43(0x6)
    0xa7c: va7c(0x20) = CONST 
    0xa7e: va7e(0x40) = ADD va7c(0x20), va78(0x20)
    0xa7f: va7f(0x0) = CONST 
    0xa81: va81 = SHA3 va7f(0x0), va7e(0x40)
    0xa82: va82 = SLOAD va81
    0xa83: va83 = GT va82, va40(0x0)
    0xa84: va84 = ISZERO va83
    0xa85: va85(0xa91) = CONST 
    0xa88: JUMPI va85(0xa91), va84

    Begin block 0xa89
    prev=[0xa3f], succ=[0x63cf]
    =================================
    0xa89: va89(0x1) = CONST 
    0xa8d: va8d(0x63cf) = CONST 
    0xa90: JUMP va8d(0x63cf)

    Begin block 0x63cf
    prev=[0xa89], succ=[]
    =================================
    0x63d3: RETURNPRIVATE va3farg1, va89(0x1)

    Begin block 0xa91
    prev=[0xa3f], succ=[0x63f3]
    =================================
    0xa92: va92(0x0) = CONST 
    0x3194: v3194(0x63f3) = CONST 
    0x31b4: JUMP v3194(0x63f3)

    Begin block 0x63f3
    prev=[0xa91], succ=[]
    =================================
    0x63f7: RETURNPRIVATE va3farg1, va92(0x0)

}

function 0xa9b(va9barg0) private {
    Begin block 0xa9b
    prev=[], succ=[0xab2, 0xab6]
    =================================
    0xa9c: va9c(0x7) = CONST 
    0xa9e: va9e(0x0) = CONST 
    0xaa1: vaa1 = SLOAD va9c(0x7)
    0xaa3: vaa3(0x100) = CONST 
    0xaa6: vaa6(0x1) = EXP vaa3(0x100), va9e(0x0)
    0xaa8: vaa8 = DIV vaa1, vaa6(0x1)
    0xaa9: vaa9(0xff) = CONST 
    0xaab: vaab = AND vaa9(0xff), vaa8
    0xaac: vaac = ISZERO vaab
    0xaad: vaad = ISZERO vaac
    0xaae: vaae(0xab6) = CONST 
    0xab1: JUMPI vaae(0xab6), vaad

    Begin block 0xab2
    prev=[0xa9b], succ=[]
    =================================
    0xab2: vab2(0x0) = CONST 
    0xab5: REVERT vab2(0x0), vab2(0x0)

    Begin block 0xab6
    prev=[0xa9b], succ=[0xcee]
    =================================
    0xab7: vab7(0xabf) = CONST 
    0xaba: vaba = CALLVALUE 
    0xabb: vabb(0xcee) = CONST 
    0xabe: JUMP vabb(0xcee)

    Begin block 0xcee
    prev=[0xab6], succ=[0xabf]
    =================================
    0xcef: vcef(0x0) = CONST 
    0xcf3: vcf3 = SLOAD vcef(0x0)
    0xcf5: vcf5(0x100) = CONST 
    0xcf8: vcf8(0x1) = EXP vcf5(0x100), vcef(0x0)
    0xcfa: vcfa = DIV vcf3, vcf8(0x1)
    0xcfb: vcfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd10: vd10 = AND vcfb(0xffffffffffffffffffffffffffffffffffffffff), vcfa
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd26: vd26 = AND vd11(0xffffffffffffffffffffffffffffffffffffffff), vd10
    0xd28: vd28(0x40) = CONST 
    0xd2a: vd2a = MLOAD vd28(0x40)
    0xd2d: vd2d(0x646f6e6174652829000000000000000000000000000000000000000000000000) = CONST 
    0xd4f: MSTORE vd2a, vd2d(0x646f6e6174652829000000000000000000000000000000000000000000000000)
    0xd51: vd51(0x8) = CONST 
    0xd53: vd53 = ADD vd51(0x8), vd2a
    0xd56: vd56(0x40) = CONST 
    0xd58: vd58 = MLOAD vd56(0x40)
    0xd5b: vd5b = SUB vd53, vd58
    0xd5d: vd5d = SHA3 vd58, vd5b
    0xd5e: vd5e(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd7d: vd7d = DIV vd5d, vd5e(0x100000000000000000000000000000000000000000000000000000000)
    0xd7f: vd7f(0x40) = CONST 
    0xd81: vd81 = MLOAD vd7f(0x40)
    0xd83: vd83(0xffffffff) = CONST 
    0xd88: vd88 = AND vd83(0xffffffff), vd7d
    0xd89: vd89(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xda7: vda7 = MUL vd89(0x100000000000000000000000000000000000000000000000000000000), vd88
    0xda9: MSTORE vd81, vda7
    0xdaa: vdaa(0x4) = CONST 
    0xdac: vdac = ADD vdaa(0x4), vd81
    0xdad: vdad(0x0) = CONST 
    0xdaf: vdaf(0x40) = CONST 
    0xdb1: vdb1 = MLOAD vdaf(0x40)
    0xdb4: vdb4 = SUB vdac, vdb1
    0xdb8: vdb8 = GAS 
    0xdb9: vdb9 = CALL vdb8, vd26, vaba, vdb1, vdb4, vdb1, vdad(0x0)
    0xdc1: vdc1(0x8) = CONST 
    0xdc3: vdc3(0x0) = CONST 
    0xdc7: vdc7 = SLOAD vdc1(0x8)
    0xdc8: vdc8 = ADD vdc7, vaba
    0xdce: SSTORE vdc1(0x8), vdc8
    0xdd0: vdd0(0xef951dbafd6ab7a61ec6988b7249e8e0358d44852634a009714c598988f3d34e) = CONST 
    0xdf2: vdf2(0x0) = CONST 
    0xdf6: vdf6 = SLOAD vdf2(0x0)
    0xdf8: vdf8(0x100) = CONST 
    0xdfb: vdfb(0x1) = EXP vdf8(0x100), vdf2(0x0)
    0xdfd: vdfd = DIV vdf6, vdfb(0x1)
    0xdfe: vdfe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe13: ve13 = AND vdfe(0xffffffffffffffffffffffffffffffffffffffff), vdfd
    0xe14: ve14 = CALLER 
    0xe15: ve15(0x40) = CONST 
    0xe17: ve17 = MLOAD ve15(0x40)
    0xe1b: MSTORE ve17, vaba
    0xe1c: ve1c(0x20) = CONST 
    0xe1e: ve1e = ADD ve1c(0x20), ve17
    0xe20: ve20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe35: ve35 = AND ve20(0xffffffffffffffffffffffffffffffffffffffff), ve13
    0xe36: ve36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4b: ve4b = AND ve36(0xffffffffffffffffffffffffffffffffffffffff), ve35
    0xe4d: MSTORE ve1e, ve4b
    0xe4e: ve4e(0x20) = CONST 
    0xe50: ve50 = ADD ve4e(0x20), ve1e
    0xe52: ve52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe67: ve67 = AND ve52(0xffffffffffffffffffffffffffffffffffffffff), ve14
    0xe68: ve68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7d: ve7d = AND ve68(0xffffffffffffffffffffffffffffffffffffffff), ve67
    0xe7f: MSTORE ve50, ve7d
    0xe80: ve80(0x20) = CONST 
    0xe82: ve82 = ADD ve80(0x20), ve50
    0xe88: ve88(0x40) = CONST 
    0xe8a: ve8a = MLOAD ve88(0x40)
    0xe8d: ve8d = SUB ve82, ve8a
    0xe8f: LOG1 ve8a, ve8d, vdd0(0xef951dbafd6ab7a61ec6988b7249e8e0358d44852634a009714c598988f3d34e)
    0xe91: JUMP vab7(0xabf)

    Begin block 0xabf
    prev=[0xcee], succ=[]
    =================================
    0xac0: RETURNPRIVATE va9barg0

}

function fallback()() public {
    Begin block 0xba
    prev=[], succ=[]
    =================================
    0xbb: STOP 

}

function AdjustDifficulty(uint256)() public {
    Begin block 0xbc
    prev=[], succ=[0xc4, 0xc8]
    =================================
    0xbd: vbd = CALLVALUE 
    0xbf: vbf = ISZERO vbd
    0xc0: vc0(0xc8) = CONST 
    0xc3: JUMPI vc0(0xc8), vbf

    Begin block 0xc4
    prev=[0xbc], succ=[]
    =================================
    0xc4: vc4(0x0) = CONST 
    0xc7: REVERT vc4(0x0), vc4(0x0)

    Begin block 0xc8
    prev=[0xbc], succ=[0x2e4]
    =================================
    0xca: vca(0xe7) = CONST 
    0xcd: vcd(0x4) = CONST 
    0xd0: vd0 = CALLDATASIZE 
    0xd1: vd1 = SUB vd0, vcd(0x4)
    0xd3: vd3 = ADD vcd(0x4), vd1
    0xd7: vd7 = CALLDATALOAD vcd(0x4)
    0xd9: vd9(0x20) = CONST 
    0xdb: vdb(0x24) = ADD vd9(0x20), vcd(0x4)
    0xe3: ve3(0x2e4) = CONST 
    0xe6: JUMP ve3(0x2e4)

    Begin block 0x2e4
    prev=[0xc8], succ=[0x33c, 0x340]
    =================================
    0x2e5: v2e5(0x4) = CONST 
    0x2e7: v2e7(0x0) = CONST 
    0x2ea: v2ea = SLOAD v2e5(0x4)
    0x2ec: v2ec(0x100) = CONST 
    0x2ef: v2ef(0x1) = EXP v2ec(0x100), v2e7(0x0)
    0x2f1: v2f1 = DIV v2ea, v2ef(0x1)
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x307: v307 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2f1
    0x308: v308(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31d: v31d = AND v308(0xffffffffffffffffffffffffffffffffffffffff), v307
    0x31e: v31e = CALLER 
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x334: v334 = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v31e
    0x335: v335 = EQ v334, v31d
    0x336: v336 = ISZERO v335
    0x337: v337 = ISZERO v336
    0x338: v338(0x340) = CONST 
    0x33b: JUMPI v338(0x340), v337

    Begin block 0x33c
    prev=[0x2e4], succ=[]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x33f: REVERT v33c(0x0), v33c(0x0)

    Begin block 0x340
    prev=[0x2e4], succ=[0xe7]
    =================================
    0x342: v342(0x2) = CONST 
    0x346: SSTORE v342(0x2), vd7
    0x348: v348(0xe527bcc8fda8cdc4a8cebd20b385f40f928d4228f207e6b415176a613b908a4e) = CONST 
    0x369: v369(0x2) = CONST 
    0x36b: v36b = SLOAD v369(0x2)
    0x36c: v36c(0x40) = CONST 
    0x36e: v36e = MLOAD v36c(0x40)
    0x372: MSTORE v36e, v36b
    0x373: v373(0x20) = CONST 
    0x375: v375 = ADD v373(0x20), v36e
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37e: v37e = SUB v375, v37b
    0x380: LOG1 v37b, v37e, v348(0xe527bcc8fda8cdc4a8cebd20b385f40f928d4228f207e6b415176a613b908a4e)
    0x382: JUMP vca(0xe7)

    Begin block 0xe7
    prev=[0x340], succ=[]
    =================================
    0xe8: STOP 

}

function OpenToThePublic()() public {
    Begin block 0xe9
    prev=[], succ=[0xf1, 0xf5]
    =================================
    0xea: vea = CALLVALUE 
    0xec: vec = ISZERO vea
    0xed: ved(0xf5) = CONST 
    0xf0: JUMPI ved(0xf5), vec

    Begin block 0xf1
    prev=[0xe9], succ=[]
    =================================
    0xf1: vf1(0x0) = CONST 
    0xf4: REVERT vf1(0x0), vf1(0x0)

    Begin block 0xf5
    prev=[0xe9], succ=[0x383]
    =================================
    0xf7: vf7(0xfe) = CONST 
    0xfa: vfa(0x383) = CONST 
    0xfd: JUMP vfa(0x383)

    Begin block 0x383
    prev=[0xf5], succ=[0x3db, 0x3df]
    =================================
    0x384: v384(0x4) = CONST 
    0x386: v386(0x0) = CONST 
    0x389: v389 = SLOAD v384(0x4)
    0x38b: v38b(0x100) = CONST 
    0x38e: v38e(0x1) = EXP v38b(0x100), v386(0x0)
    0x390: v390 = DIV v389, v38e(0x1)
    0x391: v391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a6: v3a6 = AND v391(0xffffffffffffffffffffffffffffffffffffffff), v390
    0x3a7: v3a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3bc: v3bc = AND v3a7(0xffffffffffffffffffffffffffffffffffffffff), v3a6
    0x3bd: v3bd = CALLER 
    0x3be: v3be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d3: v3d3 = AND v3be(0xffffffffffffffffffffffffffffffffffffffff), v3bd
    0x3d4: v3d4 = EQ v3d3, v3bc
    0x3d5: v3d5 = ISZERO v3d4
    0x3d6: v3d6 = ISZERO v3d5
    0x3d7: v3d7(0x3df) = CONST 
    0x3da: JUMPI v3d7(0x3df), v3d6

    Begin block 0x3db
    prev=[0x383], succ=[]
    =================================
    0x3db: v3db(0x0) = CONST 
    0x3de: REVERT v3db(0x0), v3db(0x0)

    Begin block 0x3df
    prev=[0x383], succ=[0xfe]
    =================================
    0x3e0: v3e0(0x1) = CONST 
    0x3e2: v3e2(0x7) = CONST 
    0x3e4: v3e4(0x0) = CONST 
    0x3e6: v3e6(0x100) = CONST 
    0x3e9: v3e9(0x1) = EXP v3e6(0x100), v3e4(0x0)
    0x3eb: v3eb = SLOAD v3e2(0x7)
    0x3ed: v3ed(0xff) = CONST 
    0x3ef: v3ef(0xff) = MUL v3ed(0xff), v3e9(0x1)
    0x3f0: v3f0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3ef(0xff)
    0x3f1: v3f1 = AND v3f0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3eb
    0x3f4: v3f4(0x0) = ISZERO v3e0(0x1)
    0x3f5: v3f5(0x1) = ISZERO v3f4(0x0)
    0x3f6: v3f6(0x1) = MUL v3f5(0x1), v3e9(0x1)
    0x3f7: v3f7 = OR v3f6(0x1), v3f1
    0x3f9: SSTORE v3e2(0x7), v3f7
    0x3fb: JUMP vf7(0xfe)

    Begin block 0xfe
    prev=[0x3df], succ=[]
    =================================
    0xff: STOP 

}

