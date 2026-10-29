// ---- Gigahorse recovered facts ----
// Contract: b05_contract_139
// Public functions (7):
//   count_investors()  [0x96b10cdf]
//   elapsedTime()  [0x51453f9d]
//   fallback()  [0x00000000]
//   invest(address)  [0x3f9c793]
//   payment_delay()  [0xe775ec02]
//   percentage(address)  [0xa7b7b087]
//   time_stamp(address)  [0x77a86b76]
// Storage (9 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
//   fallback() guarded by 0x2
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1e0b0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x19ab0: v19ab0(0x1e0b0) = CONST 
    0x19ad0: JUMPI v19ab0(0x1e0b0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1eab0]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3f9c793) = CONST 
    0x3c: v3c = EQ v37(0x3f9c793), v35
    0x1a4b0: v1a4b0(0x1eab0) = CONST 
    0x1a4d0: JUMPI v1a4b0(0x1eab0), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1f4b0]
    =================================
    0x42: v42(0x51453f9d) = CONST 
    0x47: v47 = EQ v42(0x51453f9d), v35
    0x1aeb0: v1aeb0(0x1f4b0) = CONST 
    0x1aed0: JUMPI v1aeb0(0x1f4b0), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1feb0]
    =================================
    0x4d: v4d(0x77a86b76) = CONST 
    0x52: v52 = EQ v4d(0x77a86b76), v35
    0x1b8b0: v1b8b0(0x1feb0) = CONST 
    0x1b8d0: JUMPI v1b8b0(0x1feb0), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x208b0]
    =================================
    0x58: v58(0x96b10cdf) = CONST 
    0x5d: v5d = EQ v58(0x96b10cdf), v35
    0x1c2b0: v1c2b0(0x208b0) = CONST 
    0x1c2d0: JUMPI v1c2b0(0x208b0), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x212b0]
    =================================
    0x63: v63(0xa7b7b087) = CONST 
    0x68: v68 = EQ v63(0xa7b7b087), v35
    0x1ccb0: v1ccb0(0x212b0) = CONST 
    0x1ccd0: JUMPI v1ccb0(0x212b0), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x1e0b0, 0x21cb0]
    =================================
    0x6e: v6e(0xe775ec02) = CONST 
    0x73: v73 = EQ v6e(0xe775ec02), v35
    0x1d6b0: v1d6b0(0x21cb0) = CONST 
    0x1d6d0: JUMPI v1d6b0(0x21cb0), v73

    Begin block 0x1e0b0
    prev=[0x0, 0x6d], succ=[]
    =================================
    0x1e0d0: v1e0d0(0x78) = CONST 
    0x1e0f0: CALLPRIVATE v1e0d0(0x78)

    Begin block 0x21cb0
    prev=[0x6d], succ=[]
    =================================
    0x21cd0: v21cd0(0x1fe) = CONST 
    0x21cf0: CALLPRIVATE v21cd0(0x1fe)

    Begin block 0x212b0
    prev=[0x62], succ=[]
    =================================
    0x212d0: v212d0(0x1a7) = CONST 
    0x212f0: CALLPRIVATE v212d0(0x1a7)

    Begin block 0x208b0
    prev=[0x57], succ=[]
    =================================
    0x208d0: v208d0(0x17c) = CONST 
    0x208f0: CALLPRIVATE v208d0(0x17c)

    Begin block 0x1feb0
    prev=[0x4c], succ=[]
    =================================
    0x1fed0: v1fed0(0x125) = CONST 
    0x1fef0: CALLPRIVATE v1fed0(0x125)

    Begin block 0x1f4b0
    prev=[0x41], succ=[]
    =================================
    0x1f4d0: v1f4d0(0xfa) = CONST 
    0x1f4f0: CALLPRIVATE v1f4d0(0xfa)

    Begin block 0x1eab0
    prev=[0xd], succ=[]
    =================================
    0x1ead0: v1ead0(0xa3) = CONST 
    0x1eaf0: CALLPRIVATE v1ead0(0xa3)

}

function time_stamp(address)() public {
    Begin block 0x125
    prev=[], succ=[0x12d, 0x131]
    =================================
    0x126: v126 = CALLVALUE 
    0x128: v128 = ISZERO v126
    0x129: v129(0x131) = CONST 
    0x12c: JUMPI v129(0x131), v128

    Begin block 0x12d
    prev=[0x125], succ=[]
    =================================
    0x12d: v12d(0x0) = CONST 
    0x130: REVERT v12d(0x0), v12d(0x0)

    Begin block 0x131
    prev=[0x125], succ=[0x8e5]
    =================================
    0x133: v133(0x166) = CONST 
    0x136: v136(0x4) = CONST 
    0x139: v139 = CALLDATASIZE 
    0x13a: v13a = SUB v139, v136(0x4)
    0x13c: v13c = ADD v136(0x4), v13a
    0x140: v140 = CALLDATALOAD v136(0x4)
    0x141: v141(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x156: v156 = AND v141(0xffffffffffffffffffffffffffffffffffffffff), v140
    0x158: v158(0x20) = CONST 
    0x15a: v15a(0x24) = ADD v158(0x20), v136(0x4)
    0x162: v162(0x8e5) = CONST 
    0x165: JUMP v162(0x8e5)

    Begin block 0x8e5
    prev=[0x131], succ=[0x166]
    =================================
    0x8e6: v8e6(0x2) = CONST 
    0x8e8: v8e8(0x20) = CONST 
    0x8ea: MSTORE v8e8(0x20), v8e6(0x2)
    0x8ec: v8ec(0x0) = CONST 
    0x8ee: MSTORE v8ec(0x0), v156
    0x8ef: v8ef(0x40) = CONST 
    0x8f1: v8f1(0x0) = CONST 
    0x8f3: v8f3 = SHA3 v8f1(0x0), v8ef(0x40)
    0x8f4: v8f4(0x0) = CONST 
    0x8fa: v8fa = SLOAD v8f3
    0x8fc: JUMP v133(0x166)

    Begin block 0x166
    prev=[0x8e5], succ=[]
    =================================
    0x167: v167(0x40) = CONST 
    0x169: v169 = MLOAD v167(0x40)
    0x16d: MSTORE v169, v8fa
    0x16e: v16e(0x20) = CONST 
    0x170: v170 = ADD v16e(0x20), v169
    0x174: v174(0x40) = CONST 
    0x176: v176 = MLOAD v174(0x40)
    0x179: v179 = SUB v170, v176
    0x17b: RETURN v176, v179

}

function count_investors()() public {
    Begin block 0x17c
    prev=[], succ=[0x184, 0x188]
    =================================
    0x17d: v17d = CALLVALUE 
    0x17f: v17f = ISZERO v17d
    0x180: v180(0x188) = CONST 
    0x183: JUMPI v180(0x188), v17f

    Begin block 0x184
    prev=[0x17c], succ=[]
    =================================
    0x184: v184(0x0) = CONST 
    0x187: REVERT v184(0x0), v184(0x0)

    Begin block 0x188
    prev=[0x17c], succ=[0x8fd]
    =================================
    0x18a: v18a(0x191) = CONST 
    0x18d: v18d(0x8fd) = CONST 
    0x190: JUMP v18d(0x8fd)

    Begin block 0x8fd
    prev=[0x188], succ=[0x191]
    =================================
    0x8fe: v8fe(0x8) = CONST 
    0x900: v900 = SLOAD v8fe(0x8)
    0x902: JUMP v18a(0x191)

    Begin block 0x191
    prev=[0x8fd], succ=[]
    =================================
    0x192: v192(0x40) = CONST 
    0x194: v194 = MLOAD v192(0x40)
    0x198: MSTORE v194, v900
    0x199: v199(0x20) = CONST 
    0x19b: v19b = ADD v199(0x20), v194
    0x19f: v19f(0x40) = CONST 
    0x1a1: v1a1 = MLOAD v19f(0x40)
    0x1a4: v1a4 = SUB v19b, v1a1
    0x1a6: RETURN v1a1, v1a4

}

function percentage(address)() public {
    Begin block 0x1a7
    prev=[], succ=[0x1af, 0x1b3]
    =================================
    0x1a8: v1a8 = CALLVALUE 
    0x1aa: v1aa = ISZERO v1a8
    0x1ab: v1ab(0x1b3) = CONST 
    0x1ae: JUMPI v1ab(0x1b3), v1aa

    Begin block 0x1af
    prev=[0x1a7], succ=[]
    =================================
    0x1af: v1af(0x0) = CONST 
    0x1b2: REVERT v1af(0x0), v1af(0x0)

    Begin block 0x1b3
    prev=[0x1a7], succ=[0x903]
    =================================
    0x1b5: v1b5(0x1e8) = CONST 
    0x1b8: v1b8(0x4) = CONST 
    0x1bb: v1bb = CALLDATASIZE 
    0x1bc: v1bc = SUB v1bb, v1b8(0x4)
    0x1be: v1be = ADD v1b8(0x4), v1bc
    0x1c2: v1c2 = CALLDATALOAD v1b8(0x4)
    0x1c3: v1c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d8: v1d8 = AND v1c3(0xffffffffffffffffffffffffffffffffffffffff), v1c2
    0x1da: v1da(0x20) = CONST 
    0x1dc: v1dc(0x24) = ADD v1da(0x20), v1b8(0x4)
    0x1e4: v1e4(0x903) = CONST 
    0x1e7: JUMP v1e4(0x903)

    Begin block 0x903
    prev=[0x1b3], succ=[0x1e8]
    =================================
    0x904: v904(0x1) = CONST 
    0x906: v906(0x20) = CONST 
    0x908: MSTORE v906(0x20), v904(0x1)
    0x90a: v90a(0x0) = CONST 
    0x90c: MSTORE v90a(0x0), v1d8
    0x90d: v90d(0x40) = CONST 
    0x90f: v90f(0x0) = CONST 
    0x911: v911 = SHA3 v90f(0x0), v90d(0x40)
    0x912: v912(0x0) = CONST 
    0x918: v918 = SLOAD v911
    0x91a: JUMP v1b5(0x1e8)

    Begin block 0x1e8
    prev=[0x903], succ=[]
    =================================
    0x1e9: v1e9(0x40) = CONST 
    0x1eb: v1eb = MLOAD v1e9(0x40)
    0x1ef: MSTORE v1eb, v918
    0x1f0: v1f0(0x20) = CONST 
    0x1f2: v1f2 = ADD v1f0(0x20), v1eb
    0x1f6: v1f6(0x40) = CONST 
    0x1f8: v1f8 = MLOAD v1f6(0x40)
    0x1fb: v1fb = SUB v1f2, v1f8
    0x1fd: RETURN v1f8, v1fb

}

function payment_delay()() public {
    Begin block 0x1fe
    prev=[], succ=[0x206, 0x20a]
    =================================
    0x1ff: v1ff = CALLVALUE 
    0x201: v201 = ISZERO v1ff
    0x202: v202(0x20a) = CONST 
    0x205: JUMPI v202(0x20a), v201

    Begin block 0x206
    prev=[0x1fe], succ=[]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: REVERT v206(0x0), v206(0x0)

    Begin block 0x20a
    prev=[0x1fe], succ=[0x91b]
    =================================
    0x20c: v20c(0x213) = CONST 
    0x20f: v20f(0x91b) = CONST 
    0x212: JUMP v20f(0x91b)

    Begin block 0x91b
    prev=[0x20a], succ=[0x213]
    =================================
    0x91c: v91c(0x7) = CONST 
    0x91e: v91e = SLOAD v91c(0x7)
    0x920: JUMP v20c(0x213)

    Begin block 0x213
    prev=[0x91b], succ=[]
    =================================
    0x214: v214(0x40) = CONST 
    0x216: v216 = MLOAD v214(0x40)
    0x21a: MSTORE v216, v91e
    0x21b: v21b(0x20) = CONST 
    0x21d: v21d = ADD v21b(0x20), v216
    0x221: v221(0x40) = CONST 
    0x223: v223 = MLOAD v221(0x40)
    0x226: v226 = SUB v21d, v223
    0x228: RETURN v223, v226

}

function 0x63a(v63aarg0) private {
    Begin block 0x63a
    prev=[], succ=[0x647]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: v63e(0x0) = CONST 
    0x640: v640(0x647) = CONST 
    0x643: v643(0x878) = CONST 
    0x646: v646_0 = CALLPRIVATE v643(0x878), v640(0x647)

    Begin block 0x647
    prev=[0x63a], succ=[0x654, 0x6e7]
    =================================
    0x64a: v64a(0x0) = CONST 
    0x64d: v64d = GT v646_0, v64a(0x0)
    0x64e: v64e = ISZERO v64d
    0x64f: v64f = ISZERO v64e
    0x650: v650(0x6e7) = CONST 
    0x653: JUMPI v650(0x6e7), v64f

    Begin block 0x654
    prev=[0x647], succ=[]
    =================================
    0x654: v654(0x40) = CONST 
    0x656: v656 = MLOAD v654(0x40)
    0x657: v657(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x679: MSTORE v656, v657(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x67a: v67a(0x4) = CONST 
    0x67c: v67c = ADD v67a(0x4), v656
    0x67f: v67f(0x20) = CONST 
    0x681: v681 = ADD v67f(0x20), v67c
    0x684: v684 = SUB v681, v67c
    0x686: MSTORE v67c, v684
    0x687: v687(0x27) = CONST 
    0x68a: MSTORE v681, v687(0x27)
    0x68b: v68b(0x20) = CONST 
    0x68d: v68d = ADD v68b(0x20), v681
    0x68f: v68f(0x596f752063616e2072656365697665207061796d656e7420312074696d652070) = CONST 
    0x6b1: MSTORE v68d, v68f(0x596f752063616e2072656365697665207061796d656e7420312074696d652070)
    0x6b2: v6b2(0x20) = CONST 
    0x6b4: v6b4 = ADD v6b2(0x20), v68d
    0x6b5: v6b5(0x657220686f757200000000000000000000000000000000000000000000000000) = CONST 
    0x6d7: MSTORE v6b4, v6b5(0x657220686f757200000000000000000000000000000000000000000000000000)
    0x6d9: v6d9(0x40) = CONST 
    0x6db: v6db = ADD v6d9(0x40), v68d
    0x6df: v6df(0x40) = CONST 
    0x6e1: v6e1 = MLOAD v6df(0x40)
    0x6e4: v6e4 = SUB v6db, v6e1
    0x6e6: REVERT v6e1, v6e4

    Begin block 0x6e7
    prev=[0x647], succ=[0x718]
    =================================
    0x6e8: v6e8 = ADDRESS 
    0x6e9: v6e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6fe: v6fe = AND v6e9(0xffffffffffffffffffffffffffffffffffffffff), v6e8
    0x6ff: v6ff = BALANCE v6fe
    0x702: v702(0x781) = CONST 
    0x706: v706(0x773) = CONST 
    0x709: v709(0xf4240) = CONST 
    0x70d: v70d(0x765) = CONST 
    0x710: v710(0x718) = CONST 
    0x714: v714(0x99a) = CONST 
    0x717: v717_0 = CALLPRIVATE v714(0x99a), v6ff, v710(0x718)

    Begin block 0x718
    prev=[0x6e7], succ=[0x765]
    =================================
    0x719: v719(0x0) = CONST 
    0x71c: v71c = CALLER 
    0x71d: v71d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x732: v732 = AND v71d(0xffffffffffffffffffffffffffffffffffffffff), v71c
    0x733: v733(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x748: v748 = AND v733(0xffffffffffffffffffffffffffffffffffffffff), v732
    0x74a: MSTORE v719(0x0), v748
    0x74b: v74b(0x20) = CONST 
    0x74d: v74d(0x20) = ADD v74b(0x20), v719(0x0)
    0x750: MSTORE v74d(0x20), v719(0x0)
    0x751: v751(0x20) = CONST 
    0x753: v753(0x40) = ADD v751(0x20), v74d(0x20)
    0x754: v754(0x0) = CONST 
    0x756: v756 = SHA3 v754(0x0), v753(0x40)
    0x757: v757 = SLOAD v756
    0x758: v758(0x932) = CONST 
    0x75e: v75e(0xffffffff) = CONST 
    0x763: v763(0x932) = AND v75e(0xffffffff), v758(0x932)
    0x764: v764_0 = CALLPRIVATE v763(0x932), v717_0, v757, v70d(0x765)

    Begin block 0x765
    prev=[0x718], succ=[0x773]
    =================================
    0x766: v766(0x970) = CONST 
    0x76c: v76c(0xffffffff) = CONST 
    0x771: v771(0x970) = AND v76c(0xffffffff), v766(0x970)
    0x772: v772_0 = CALLPRIVATE v771(0x970), v709(0xf4240), v764_0, v706(0x773)

    Begin block 0x773
    prev=[0x765], succ=[0x781]
    =================================
    0x774: v774(0x932) = CONST 
    0x77a: v77a(0xffffffff) = CONST 
    0x77f: v77f(0x932) = AND v77a(0xffffffff), v774(0x932)
    0x780: v780_0 = CALLPRIVATE v77f(0x932), v646_0, v772_0, v702(0x781)

    Begin block 0x781
    prev=[0x773], succ=[0x851, 0x85a]
    =================================
    0x785: v785(0x1) = CONST 
    0x787: v787(0x0) = CONST 
    0x789: v789 = CALLER 
    0x78a: v78a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79f: v79f = AND v78a(0xffffffffffffffffffffffffffffffffffffffff), v789
    0x7a0: v7a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b5: v7b5 = AND v7a0(0xffffffffffffffffffffffffffffffffffffffff), v79f
    0x7b7: MSTORE v787(0x0), v7b5
    0x7b8: v7b8(0x20) = CONST 
    0x7ba: v7ba(0x20) = ADD v7b8(0x20), v787(0x0)
    0x7bd: MSTORE v7ba(0x20), v785(0x1)
    0x7be: v7be(0x20) = CONST 
    0x7c0: v7c0(0x40) = ADD v7be(0x20), v7ba(0x20)
    0x7c1: v7c1(0x0) = CONST 
    0x7c3: v7c3 = SHA3 v7c1(0x0), v7c0(0x40)
    0x7c4: v7c4(0x0) = CONST 
    0x7c8: v7c8 = SLOAD v7c3
    0x7c9: v7c9 = ADD v7c8, v780_0
    0x7cf: SSTORE v7c3, v7c9
    0x7d1: v7d1 = TIMESTAMP 
    0x7d2: v7d2(0x2) = CONST 
    0x7d4: v7d4(0x0) = CONST 
    0x7d6: v7d6 = CALLER 
    0x7d7: v7d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ec: v7ec = AND v7d7(0xffffffffffffffffffffffffffffffffffffffff), v7d6
    0x7ed: v7ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x802: v802 = AND v7ed(0xffffffffffffffffffffffffffffffffffffffff), v7ec
    0x804: MSTORE v7d4(0x0), v802
    0x805: v805(0x20) = CONST 
    0x807: v807(0x20) = ADD v805(0x20), v7d4(0x0)
    0x80a: MSTORE v807(0x20), v7d2(0x2)
    0x80b: v80b(0x20) = CONST 
    0x80d: v80d(0x40) = ADD v80b(0x20), v807(0x20)
    0x80e: v80e(0x0) = CONST 
    0x810: v810 = SHA3 v80e(0x0), v80d(0x40)
    0x813: SSTORE v810, v7d1
    0x815: v815 = CALLER 
    0x816: v816(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82b: v82b = AND v816(0xffffffffffffffffffffffffffffffffffffffff), v815
    0x82c: v82c(0x8fc) = CONST 
    0x832: v832 = ISZERO v780_0
    0x833: v833 = MUL v832, v82c(0x8fc)
    0x835: v835(0x40) = CONST 
    0x837: v837 = MLOAD v835(0x40)
    0x838: v838(0x0) = CONST 
    0x83a: v83a(0x40) = CONST 
    0x83c: v83c = MLOAD v83a(0x40)
    0x83f: v83f = SUB v837, v83c
    0x844: v844 = CALL v833, v82b, v780_0, v83c, v83f, v83c, v838(0x0)
    0x84a: v84a = ISZERO v844
    0x84c: v84c = ISZERO v84a
    0x84d: v84d(0x85a) = CONST 
    0x850: JUMPI v84d(0x85a), v84c

    Begin block 0x851
    prev=[0x781], succ=[]
    =================================
    0x851: v851 = RETURNDATASIZE 
    0x852: v852(0x0) = CONST 
    0x855: RETURNDATACOPY v852(0x0), v852(0x0), v851
    0x856: v856 = RETURNDATASIZE 
    0x857: v857(0x0) = CONST 
    0x859: REVERT v857(0x0), v856

    Begin block 0x85a
    prev=[0x781], succ=[]
    =================================
    0x85f: RETURNPRIVATE v63aarg0

}

function fallback()() public {
    Begin block 0x78
    prev=[], succ=[0x82, 0x8e]
    =================================
    0x79: v79(0x0) = CONST 
    0x7b: v7b = CALLVALUE 
    0x7c: v7c = GT v7b, v79(0x0)
    0x7d: v7d = ISZERO v7c
    0x7e: v7e(0x8e) = CONST 
    0x81: JUMPI v7e(0x8e), v7d

    Begin block 0x82
    prev=[0x78], succ=[0x229]
    =================================
    0x82: v82(0x89) = CONST 
    0x85: v85(0x229) = CONST 
    0x88: JUMP v85(0x229)

    Begin block 0x229
    prev=[0x82], succ=[0x275, 0x281]
    =================================
    0x22a: v22a(0x0) = CONST 
    0x22d: v22d(0x0) = CONST 
    0x230: v230(0x0) = CONST 
    0x232: v232 = CALLER 
    0x233: v233(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x248: v248 = AND v233(0xffffffffffffffffffffffffffffffffffffffff), v232
    0x249: v249(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25e: v25e = AND v249(0xffffffffffffffffffffffffffffffffffffffff), v248
    0x260: MSTORE v230(0x0), v25e
    0x261: v261(0x20) = CONST 
    0x263: v263(0x20) = ADD v261(0x20), v230(0x0)
    0x266: MSTORE v263(0x20), v22d(0x0)
    0x267: v267(0x20) = CONST 
    0x269: v269(0x40) = ADD v267(0x20), v263(0x20)
    0x26a: v26a(0x0) = CONST 
    0x26c: v26c = SHA3 v26a(0x0), v269(0x40)
    0x26d: v26d = SLOAD v26c
    0x26e: v26e = GT v26d, v22d(0x0)
    0x270: v270 = ISZERO v26e
    0x271: v271(0x281) = CONST 
    0x274: JUMPI v271(0x281), v270

    Begin block 0x275
    prev=[0x229], succ=[0x27f]
    =================================
    0x276: v276(0x0) = CONST 
    0x278: v278(0x27f) = CONST 
    0x27b: v27b(0x878) = CONST 
    0x27e: v27e_0 = CALLPRIVATE v27b(0x878), v278(0x27f)

    Begin block 0x27f
    prev=[0x275], succ=[0x281]
    =================================
    0x280: v280 = GT v27e_0, v276(0x0)
    0x29bc: v29bc(0x281) = CONST 
    0x29dc: JUMP v29bc(0x281)

    Begin block 0x281
    prev=[0x229, 0x27f], succ=[0x287, 0x28f]
    =================================
    0x281_0x0: v281_0 = PHI v26e, v280
    0x282: v282 = ISZERO v281_0
    0x283: v283(0x28f) = CONST 
    0x286: JUMPI v283(0x28f), v282

    Begin block 0x287
    prev=[0x281], succ=[0x28e]
    =================================
    0x287: v287(0x28e) = CONST 
    0x28a: v28a(0x63a) = CONST 
    0x28d: CALLPRIVATE v28a(0x63a), v287(0x28e)

    Begin block 0x28e
    prev=[0x287], succ=[0x28f]
    =================================
    0x33bc: v33bc(0x28f) = CONST 
    0x33dc: JUMP v33bc(0x28f)

    Begin block 0x28f
    prev=[0x281, 0x28e], succ=[0x29c, 0x443]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: v293 = CALLDATASIZE 
    0x296: v296 = GT v293, v290(0x0)
    0x297: v297 = ISZERO v296
    0x298: v298(0x443) = CONST 
    0x29b: JUMPI v298(0x443), v297

    Begin block 0x29c
    prev=[0x28f], succ=[0x921]
    =================================
    0x29c: v29c(0x2d7) = CONST 
    0x29f: v29f(0x0) = CONST 
    0x2a1: v2a1 = CALLDATASIZE 
    0x2a4: v2a4(0x1f) = CONST 
    0x2a6: v2a6 = ADD v2a4(0x1f), v2a1
    0x2a7: v2a7(0x20) = CONST 
    0x2ab: v2ab = DIV v2a6, v2a7(0x20)
    0x2ac: v2ac = MUL v2ab, v2a7(0x20)
    0x2ad: v2ad(0x20) = CONST 
    0x2af: v2af = ADD v2ad(0x20), v2ac
    0x2b0: v2b0(0x40) = CONST 
    0x2b2: v2b2 = MLOAD v2b0(0x40)
    0x2b5: v2b5 = ADD v2b2, v2af
    0x2b6: v2b6(0x40) = CONST 
    0x2b8: MSTORE v2b6(0x40), v2b5
    0x2c0: MSTORE v2b2, v2a1
    0x2c1: v2c1(0x20) = CONST 
    0x2c3: v2c3 = ADD v2c1(0x20), v2b2
    0x2c9: CALLDATACOPY v2c3, v29f(0x0), v2a1
    0x2cb: v2cb = ADD v2c3, v2a1
    0x2d3: v2d3(0x921) = CONST 
    0x2d6: JUMP v2d3(0x921)

    Begin block 0x921
    prev=[0x29c], succ=[0x2d7]
    =================================
    0x922: v922(0x0) = CONST 
    0x924: v924(0x14) = CONST 
    0x927: v927 = ADD v2b2, v924(0x14)
    0x928: v928 = MLOAD v927
    0x931: JUMP v29c(0x2d7)

    Begin block 0x2d7
    prev=[0x921], succ=[0x312, 0x3c4]
    =================================
    0x2da: v2da = CALLER 
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f3: v2f3 = AND v2de(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x2f5: v2f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30a: v30a = AND v2f5(0xffffffffffffffffffffffffffffffffffffffff), v928
    0x30b: v30b = EQ v30a, v2f3
    0x30c: v30c = ISZERO v30b
    0x30d: v30d = ISZERO v30c
    0x30e: v30e(0x3c4) = CONST 
    0x311: JUMPI v30e(0x3c4), v30d

    Begin block 0x312
    prev=[0x2d7], succ=[0x33a, 0x33b]
    =================================
    0x313: v313(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x328: v328 = AND v313(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x329: v329(0x8fc) = CONST 
    0x32c: v32c(0x64) = CONST 
    0x32e: v32e(0x6) = CONST 
    0x330: v330 = SLOAD v32e(0x6)
    0x331: v331 = CALLVALUE 
    0x332: v332 = MUL v331, v330
    0x334: v334(0x0) = ISZERO v32c(0x64)
    0x335: v335(0x1) = ISZERO v334(0x0)
    0x336: v336(0x33b) = CONST 
    0x339: JUMPI v336(0x33b), v335(0x1)

    Begin block 0x33a
    prev=[0x312], succ=[]
    =================================
    0x33a: THROW 

    Begin block 0x33b
    prev=[0x312], succ=[0x35e, 0x367]
    =================================
    0x33c: v33c = DIV v332, v32c(0x64)
    0x33f: v33f = ISZERO v33c
    0x340: v340 = MUL v33f, v329(0x8fc)
    0x342: v342(0x40) = CONST 
    0x344: v344 = MLOAD v342(0x40)
    0x345: v345(0x0) = CONST 
    0x347: v347(0x40) = CONST 
    0x349: v349 = MLOAD v347(0x40)
    0x34c: v34c = SUB v344, v349
    0x351: v351 = CALL v340, v328, v33c, v349, v34c, v349, v345(0x0)
    0x357: v357 = ISZERO v351
    0x359: v359 = ISZERO v357
    0x35a: v35a(0x367) = CONST 
    0x35d: JUMPI v35a(0x367), v359

    Begin block 0x35e
    prev=[0x33b], succ=[]
    =================================
    0x35e: v35e = RETURNDATASIZE 
    0x35f: v35f(0x0) = CONST 
    0x362: RETURNDATACOPY v35f(0x0), v35f(0x0), v35e
    0x363: v363 = RETURNDATASIZE 
    0x364: v364(0x0) = CONST 
    0x366: REVERT v364(0x0), v363

    Begin block 0x367
    prev=[0x33b], succ=[0x391, 0x392]
    =================================
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37f: v37f = AND v36a(0xffffffffffffffffffffffffffffffffffffffff), v928
    0x380: v380(0x8fc) = CONST 
    0x383: v383(0x64) = CONST 
    0x385: v385(0x5) = CONST 
    0x387: v387 = SLOAD v385(0x5)
    0x388: v388 = CALLVALUE 
    0x389: v389 = MUL v388, v387
    0x38b: v38b(0x0) = ISZERO v383(0x64)
    0x38c: v38c(0x1) = ISZERO v38b(0x0)
    0x38d: v38d(0x392) = CONST 
    0x390: JUMPI v38d(0x392), v38c(0x1)

    Begin block 0x391
    prev=[0x367], succ=[]
    =================================
    0x391: THROW 

    Begin block 0x392
    prev=[0x367], succ=[0x3b5, 0x3be]
    =================================
    0x393: v393 = DIV v389, v383(0x64)
    0x396: v396 = ISZERO v393
    0x397: v397 = MUL v396, v380(0x8fc)
    0x399: v399(0x40) = CONST 
    0x39b: v39b = MLOAD v399(0x40)
    0x39c: v39c(0x0) = CONST 
    0x39e: v39e(0x40) = CONST 
    0x3a0: v3a0 = MLOAD v39e(0x40)
    0x3a3: v3a3 = SUB v39b, v3a0
    0x3a8: v3a8 = CALL v397, v37f, v393, v3a0, v3a3, v3a0, v39c(0x0)
    0x3ae: v3ae = ISZERO v3a8
    0x3b0: v3b0 = ISZERO v3ae
    0x3b1: v3b1(0x3be) = CONST 
    0x3b4: JUMPI v3b1(0x3be), v3b0

    Begin block 0x3b5
    prev=[0x392], succ=[]
    =================================
    0x3b5: v3b5 = RETURNDATASIZE 
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: RETURNDATACOPY v3b6(0x0), v3b6(0x0), v3b5
    0x3ba: v3ba = RETURNDATASIZE 
    0x3bb: v3bb(0x0) = CONST 
    0x3bd: REVERT v3bb(0x0), v3ba

    Begin block 0x3be
    prev=[0x392], succ=[0x43e]
    =================================
    0x3c0: v3c0(0x43e) = CONST 
    0x3c3: JUMP v3c0(0x43e)

    Begin block 0x43e
    prev=[0x3be, 0x43c], succ=[0x4bd]
    =================================
    0x43f: v43f(0x4bd) = CONST 
    0x442: JUMP v43f(0x4bd)

    Begin block 0x4bd
    prev=[0x43e, 0x4bb], succ=[0x505, 0x516]
    =================================
    0x4be: v4be(0x0) = CONST 
    0x4c1: v4c1(0x0) = CONST 
    0x4c3: v4c3 = CALLER 
    0x4c4: v4c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d9: v4d9 = AND v4c4(0xffffffffffffffffffffffffffffffffffffffff), v4c3
    0x4da: v4da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ef: v4ef = AND v4da(0xffffffffffffffffffffffffffffffffffffffff), v4d9
    0x4f1: MSTORE v4c1(0x0), v4ef
    0x4f2: v4f2(0x20) = CONST 
    0x4f4: v4f4(0x20) = ADD v4f2(0x20), v4c1(0x0)
    0x4f7: MSTORE v4f4(0x20), v4be(0x0)
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa(0x40) = ADD v4f8(0x20), v4f4(0x20)
    0x4fb: v4fb(0x0) = CONST 
    0x4fd: v4fd = SHA3 v4fb(0x0), v4fa(0x40)
    0x4fe: v4fe = SLOAD v4fd
    0x4ff: v4ff = EQ v4fe, v4be(0x0)
    0x500: v500 = ISZERO v4ff
    0x501: v501(0x516) = CONST 
    0x504: JUMPI v501(0x516), v500

    Begin block 0x505
    prev=[0x4bd], succ=[0x516]
    =================================
    0x505: v505(0x1) = CONST 
    0x507: v507(0x8) = CONST 
    0x509: v509(0x0) = CONST 
    0x50d: v50d = SLOAD v507(0x8)
    0x50e: v50e = ADD v50d, v505(0x1)
    0x514: SSTORE v507(0x8), v50e
    0x51bc: v51bc(0x516) = CONST 
    0x51dc: JUMP v51bc(0x516)

    Begin block 0x516
    prev=[0x4bd, 0x505], succ=[0x56c]
    =================================
    0x517: v517(0x3) = CONST 
    0x519: v519(0x0) = CONST 
    0x51c: v51c = SLOAD v517(0x3)
    0x51e: v51e(0x100) = CONST 
    0x521: v521(0x1) = EXP v51e(0x100), v519(0x0)
    0x523: v523 = DIV v51c, v521(0x1)
    0x524: v524(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x539: v539 = AND v524(0xffffffffffffffffffffffffffffffffffffffff), v523
    0x53a: v53a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54f: v54f = AND v53a(0xffffffffffffffffffffffffffffffffffffffff), v539
    0x550: v550(0x8fc) = CONST 
    0x553: v553(0x57a) = CONST 
    0x556: v556(0x64) = CONST 
    0x558: v558(0x56c) = CONST 
    0x55b: v55b(0x4) = CONST 
    0x55d: v55d = SLOAD v55b(0x4)
    0x55e: v55e = CALLVALUE 
    0x55f: v55f(0x932) = CONST 
    0x565: v565(0xffffffff) = CONST 
    0x56a: v56a(0x932) = AND v565(0xffffffff), v55f(0x932)
    0x56b: v56b_0 = CALLPRIVATE v56a(0x932), v55d, v55e, v558(0x56c)

    Begin block 0x56c
    prev=[0x516], succ=[0x57a]
    =================================
    0x56d: v56d(0x970) = CONST 
    0x573: v573(0xffffffff) = CONST 
    0x578: v578(0x970) = AND v573(0xffffffff), v56d(0x970)
    0x579: v579_0 = CALLPRIVATE v578(0x970), v556(0x64), v56b_0, v553(0x57a)

    Begin block 0x57a
    prev=[0x56c], succ=[0x59c, 0x5a5]
    =================================
    0x57d: v57d = ISZERO v579_0
    0x57e: v57e = MUL v57d, v550(0x8fc)
    0x580: v580(0x40) = CONST 
    0x582: v582 = MLOAD v580(0x40)
    0x583: v583(0x0) = CONST 
    0x585: v585(0x40) = CONST 
    0x587: v587 = MLOAD v585(0x40)
    0x58a: v58a = SUB v582, v587
    0x58f: v58f = CALL v57e, v54f, v579_0, v587, v58a, v587, v583(0x0)
    0x595: v595 = ISZERO v58f
    0x597: v597 = ISZERO v595
    0x598: v598(0x5a5) = CONST 
    0x59b: JUMPI v598(0x5a5), v597

    Begin block 0x59c
    prev=[0x57a], succ=[]
    =================================
    0x59c: v59c = RETURNDATASIZE 
    0x59d: v59d(0x0) = CONST 
    0x5a0: RETURNDATACOPY v59d(0x0), v59d(0x0), v59c
    0x5a1: v5a1 = RETURNDATASIZE 
    0x5a2: v5a2(0x0) = CONST 
    0x5a4: REVERT v5a2(0x0), v5a1

    Begin block 0x5a5
    prev=[0x57a], succ=[0x89]
    =================================
    0x5a7: v5a7 = CALLVALUE 
    0x5a8: v5a8(0x0) = CONST 
    0x5ab: v5ab = CALLER 
    0x5ac: v5ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c1: v5c1 = AND v5ac(0xffffffffffffffffffffffffffffffffffffffff), v5ab
    0x5c2: v5c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d7: v5d7 = AND v5c2(0xffffffffffffffffffffffffffffffffffffffff), v5c1
    0x5d9: MSTORE v5a8(0x0), v5d7
    0x5da: v5da(0x20) = CONST 
    0x5dc: v5dc(0x20) = ADD v5da(0x20), v5a8(0x0)
    0x5df: MSTORE v5dc(0x20), v5a8(0x0)
    0x5e0: v5e0(0x20) = CONST 
    0x5e2: v5e2(0x40) = ADD v5e0(0x20), v5dc(0x20)
    0x5e3: v5e3(0x0) = CONST 
    0x5e5: v5e5 = SHA3 v5e3(0x0), v5e2(0x40)
    0x5e6: v5e6(0x0) = CONST 
    0x5ea: v5ea = SLOAD v5e5
    0x5eb: v5eb = ADD v5ea, v5a7
    0x5f1: SSTORE v5e5, v5eb
    0x5f3: v5f3 = TIMESTAMP 
    0x5f4: v5f4(0x2) = CONST 
    0x5f6: v5f6(0x0) = CONST 
    0x5f8: v5f8 = CALLER 
    0x5f9: v5f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60e: v60e = AND v5f9(0xffffffffffffffffffffffffffffffffffffffff), v5f8
    0x60f: v60f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x624: v624 = AND v60f(0xffffffffffffffffffffffffffffffffffffffff), v60e
    0x626: MSTORE v5f6(0x0), v624
    0x627: v627(0x20) = CONST 
    0x629: v629(0x20) = ADD v627(0x20), v5f6(0x0)
    0x62c: MSTORE v629(0x20), v5f4(0x2)
    0x62d: v62d(0x20) = CONST 
    0x62f: v62f(0x40) = ADD v62d(0x20), v629(0x20)
    0x630: v630(0x0) = CONST 
    0x632: v632 = SHA3 v630(0x0), v62f(0x40)
    0x635: SSTORE v632, v5f3
    0x639: JUMP v82(0x89)

    Begin block 0x89
    prev=[0x5a5], succ=[0xa1]
    =================================
    0x8a: v8a(0xa1) = CONST 
    0x8d: JUMP v8a(0xa1)

    Begin block 0xa1
    prev=[0x89, 0xa0], succ=[]
    =================================
    0xa2: STOP 

    Begin block 0x3c4
    prev=[0x2d7], succ=[0x40f, 0x410]
    =================================
    0x3c5: v3c5(0x3) = CONST 
    0x3c7: v3c7(0x0) = CONST 
    0x3ca: v3ca = SLOAD v3c5(0x3)
    0x3cc: v3cc(0x100) = CONST 
    0x3cf: v3cf(0x1) = EXP v3cc(0x100), v3c7(0x0)
    0x3d1: v3d1 = DIV v3ca, v3cf(0x1)
    0x3d2: v3d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e7: v3e7 = AND v3d2(0xffffffffffffffffffffffffffffffffffffffff), v3d1
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fd: v3fd = AND v3e8(0xffffffffffffffffffffffffffffffffffffffff), v3e7
    0x3fe: v3fe(0x8fc) = CONST 
    0x401: v401(0x64) = CONST 
    0x403: v403(0x5) = CONST 
    0x405: v405 = SLOAD v403(0x5)
    0x406: v406 = CALLVALUE 
    0x407: v407 = MUL v406, v405
    0x409: v409(0x0) = ISZERO v401(0x64)
    0x40a: v40a(0x1) = ISZERO v409(0x0)
    0x40b: v40b(0x410) = CONST 
    0x40e: JUMPI v40b(0x410), v40a(0x1)

    Begin block 0x40f
    prev=[0x3c4], succ=[]
    =================================
    0x40f: THROW 

    Begin block 0x410
    prev=[0x3c4], succ=[0x433, 0x43c]
    =================================
    0x411: v411 = DIV v407, v401(0x64)
    0x414: v414 = ISZERO v411
    0x415: v415 = MUL v414, v3fe(0x8fc)
    0x417: v417(0x40) = CONST 
    0x419: v419 = MLOAD v417(0x40)
    0x41a: v41a(0x0) = CONST 
    0x41c: v41c(0x40) = CONST 
    0x41e: v41e = MLOAD v41c(0x40)
    0x421: v421 = SUB v419, v41e
    0x426: v426 = CALL v415, v3fd, v411, v41e, v421, v41e, v41a(0x0)
    0x42c: v42c = ISZERO v426
    0x42e: v42e = ISZERO v42c
    0x42f: v42f(0x43c) = CONST 
    0x432: JUMPI v42f(0x43c), v42e

    Begin block 0x433
    prev=[0x410], succ=[]
    =================================
    0x433: v433 = RETURNDATASIZE 
    0x434: v434(0x0) = CONST 
    0x437: RETURNDATACOPY v434(0x0), v434(0x0), v433
    0x438: v438 = RETURNDATASIZE 
    0x439: v439(0x0) = CONST 
    0x43b: REVERT v439(0x0), v438

    Begin block 0x43c
    prev=[0x410], succ=[0x43e]
    =================================
    0x3dbc: v3dbc(0x43e) = CONST 
    0x3ddc: JUMP v3dbc(0x43e)

    Begin block 0x443
    prev=[0x28f], succ=[0x48e, 0x48f]
    =================================
    0x444: v444(0x3) = CONST 
    0x446: v446(0x0) = CONST 
    0x449: v449 = SLOAD v444(0x3)
    0x44b: v44b(0x100) = CONST 
    0x44e: v44e(0x1) = EXP v44b(0x100), v446(0x0)
    0x450: v450 = DIV v449, v44e(0x1)
    0x451: v451(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x466: v466 = AND v451(0xffffffffffffffffffffffffffffffffffffffff), v450
    0x467: v467(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x47c: v47c = AND v467(0xffffffffffffffffffffffffffffffffffffffff), v466
    0x47d: v47d(0x8fc) = CONST 
    0x480: v480(0x64) = CONST 
    0x482: v482(0x5) = CONST 
    0x484: v484 = SLOAD v482(0x5)
    0x485: v485 = CALLVALUE 
    0x486: v486 = MUL v485, v484
    0x488: v488(0x0) = ISZERO v480(0x64)
    0x489: v489(0x1) = ISZERO v488(0x0)
    0x48a: v48a(0x48f) = CONST 
    0x48d: JUMPI v48a(0x48f), v489(0x1)

    Begin block 0x48e
    prev=[0x443], succ=[]
    =================================
    0x48e: THROW 

    Begin block 0x48f
    prev=[0x443], succ=[0x4b2, 0x4bb]
    =================================
    0x490: v490 = DIV v486, v480(0x64)
    0x493: v493 = ISZERO v490
    0x494: v494 = MUL v493, v47d(0x8fc)
    0x496: v496(0x40) = CONST 
    0x498: v498 = MLOAD v496(0x40)
    0x499: v499(0x0) = CONST 
    0x49b: v49b(0x40) = CONST 
    0x49d: v49d = MLOAD v49b(0x40)
    0x4a0: v4a0 = SUB v498, v49d
    0x4a5: v4a5 = CALL v494, v47c, v490, v49d, v4a0, v49d, v499(0x0)
    0x4ab: v4ab = ISZERO v4a5
    0x4ad: v4ad = ISZERO v4ab
    0x4ae: v4ae(0x4bb) = CONST 
    0x4b1: JUMPI v4ae(0x4bb), v4ad

    Begin block 0x4b2
    prev=[0x48f], succ=[]
    =================================
    0x4b2: v4b2 = RETURNDATASIZE 
    0x4b3: v4b3(0x0) = CONST 
    0x4b6: RETURNDATACOPY v4b3(0x0), v4b3(0x0), v4b2
    0x4b7: v4b7 = RETURNDATASIZE 
    0x4b8: v4b8(0x0) = CONST 
    0x4ba: REVERT v4b8(0x0), v4b7

    Begin block 0x4bb
    prev=[0x48f], succ=[0x4bd]
    =================================
    0x47bc: v47bc(0x4bd) = CONST 
    0x47dc: JUMP v47bc(0x4bd)

    Begin block 0x8e
    prev=[0x78], succ=[0x98, 0xa0]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x91: v91 = CALLVALUE 
    0x92: v92 = EQ v91, v8f(0x0)
    0x93: v93 = ISZERO v92
    0x94: v94(0xa0) = CONST 
    0x97: JUMPI v94(0xa0), v93

    Begin block 0x98
    prev=[0x8e], succ=[0x9f]
    =================================
    0x98: v98(0x9f) = CONST 
    0x9b: v9b(0x63a) = CONST 
    0x9e: CALLPRIVATE v9b(0x63a), v98(0x9f)

    Begin block 0x9f
    prev=[0x98], succ=[0xa0]
    =================================
    0x15bc: v15bc(0xa0) = CONST 
    0x15dc: JUMP v15bc(0xa0)

    Begin block 0xa0
    prev=[0x8e, 0x9f], succ=[0xa1]
    =================================
    0x1fbc: v1fbc(0xa1) = CONST 
    0x1fdc: JUMP v1fbc(0xa1)

}

function 0x878(v878arg0) private {
    Begin block 0x878
    prev=[], succ=[0xa87]
    =================================
    0x879: v879(0x0) = CONST 
    0x87b: v87b(0x8e0) = CONST 
    0x87e: v87e(0x7) = CONST 
    0x880: v880 = SLOAD v87e(0x7)
    0x881: v881(0x8d2) = CONST 
    0x884: v884(0x2) = CONST 
    0x886: v886(0x0) = CONST 
    0x888: v888 = CALLER 
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89e: v89e = AND v889(0xffffffffffffffffffffffffffffffffffffffff), v888
    0x89f: v89f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b4: v8b4 = AND v89f(0xffffffffffffffffffffffffffffffffffffffff), v89e
    0x8b6: MSTORE v886(0x0), v8b4
    0x8b7: v8b7(0x20) = CONST 
    0x8b9: v8b9(0x20) = ADD v8b7(0x20), v886(0x0)
    0x8bc: MSTORE v8b9(0x20), v884(0x2)
    0x8bd: v8bd(0x20) = CONST 
    0x8bf: v8bf(0x40) = ADD v8bd(0x20), v8b9(0x20)
    0x8c0: v8c0(0x0) = CONST 
    0x8c2: v8c2 = SHA3 v8c0(0x0), v8bf(0x40)
    0x8c3: v8c3 = SLOAD v8c2
    0x8c4: v8c4 = TIMESTAMP 
    0x8c5: v8c5(0xa87) = CONST 
    0x8cb: v8cb(0xffffffff) = CONST 
    0x8d0: v8d0(0xa87) = AND v8cb(0xffffffff), v8c5(0xa87)
    0x8d1: JUMP v8d0(0xa87)

    Begin block 0xa87
    prev=[0x878], succ=[0xa95, 0xa99]
    =================================
    0xa88: va88(0x0) = CONST 
    0xa8d: va8d = GT v8c3, v8c4
    0xa8e: va8e = ISZERO va8d
    0xa8f: va8f = ISZERO va8e
    0xa90: va90 = ISZERO va8f
    0xa91: va91(0xa99) = CONST 
    0xa94: JUMPI va91(0xa99), va90

    Begin block 0xa95
    prev=[0xa87], succ=[]
    =================================
    0xa95: va95(0x0) = CONST 
    0xa98: REVERT va95(0x0), va95(0x0)

    Begin block 0xa99
    prev=[0xa87], succ=[0x8d2]
    =================================
    0xa9c: va9c = SUB v8c4, v8c3
    0xaa7: JUMP v881(0x8d2)

    Begin block 0x8d2
    prev=[0xa99], succ=[0x8e0]
    =================================
    0x8d3: v8d3(0x970) = CONST 
    0x8d9: v8d9(0xffffffff) = CONST 
    0x8de: v8de(0x970) = AND v8d9(0xffffffff), v8d3(0x970)
    0x8df: v8df_0 = CALLPRIVATE v8de(0x970), v880, va9c, v87b(0x8e0)

    Begin block 0x8e0
    prev=[0x8d2], succ=[]
    =================================
    0x8e4: RETURNPRIVATE v878arg0, v8df_0

}

function 0x932(v932arg0, v932arg1, v932arg2) private {
    Begin block 0x932
    prev=[], succ=[0x93f, 0x947]
    =================================
    0x933: v933(0x0) = CONST 
    0x936: v936(0x0) = CONST 
    0x939: v939 = EQ v932arg1, v936(0x0)
    0x93a: v93a = ISZERO v939
    0x93b: v93b(0x947) = CONST 
    0x93e: JUMPI v93b(0x947), v93a

    Begin block 0x93f
    prev=[0x932], succ=[0xcbd8]
    =================================
    0x93f: v93f(0x0) = CONST 
    0x943: v943(0xcbd8) = CONST 
    0x946: JUMP v943(0xcbd8)

    Begin block 0xcbd8
    prev=[0x93f], succ=[]
    =================================
    0xcbde: RETURNPRIVATE v932arg2, v93f(0x0)

    Begin block 0x947
    prev=[0x932], succ=[0x957, 0x958]
    =================================
    0x94a: v94a = MUL v932arg1, v932arg0
    0x951: v951 = ISZERO v932arg1
    0x952: v952 = ISZERO v951
    0x953: v953(0x958) = CONST 
    0x956: JUMPI v953(0x958), v952

    Begin block 0x957
    prev=[0x947], succ=[]
    =================================
    0x957: THROW 

    Begin block 0x958
    prev=[0x947], succ=[0x961, 0x965]
    =================================
    0x959: v959 = DIV v94a, v932arg1
    0x95a: v95a = EQ v959, v932arg0
    0x95b: v95b = ISZERO v95a
    0x95c: v95c = ISZERO v95b
    0x95d: v95d(0x965) = CONST 
    0x960: JUMPI v95d(0x965), v95c

    Begin block 0x961
    prev=[0x958], succ=[]
    =================================
    0x961: v961(0x0) = CONST 
    0x964: REVERT v961(0x0), v961(0x0)

    Begin block 0x965
    prev=[0x958], succ=[0xcd1e]
    =================================
    0x5bbc: v5bbc(0xcd1e) = CONST 
    0x5bdc: JUMP v5bbc(0xcd1e)

    Begin block 0xcd1e
    prev=[0x965], succ=[]
    =================================
    0xcd24: RETURNPRIVATE v932arg2, v94a

}

function 0x970(v970arg0, v970arg1, v970arg2) private {
    Begin block 0x970
    prev=[], succ=[0x97e, 0x982]
    =================================
    0x971: v971(0x0) = CONST 
    0x974: v974(0x0) = CONST 
    0x977: v977 = GT v970arg0, v974(0x0)
    0x978: v978 = ISZERO v977
    0x979: v979 = ISZERO v978
    0x97a: v97a(0x982) = CONST 
    0x97d: JUMPI v97a(0x982), v979

    Begin block 0x97e
    prev=[0x970], succ=[]
    =================================
    0x97e: v97e(0x0) = CONST 
    0x981: REVERT v97e(0x0), v97e(0x0)

    Begin block 0x982
    prev=[0x970], succ=[0x98c, 0x98d]
    =================================
    0x986: v986 = ISZERO v970arg0
    0x987: v987 = ISZERO v986
    0x988: v988(0x98d) = CONST 
    0x98b: JUMPI v988(0x98d), v987

    Begin block 0x98c
    prev=[0x982], succ=[]
    =================================
    0x98c: THROW 

    Begin block 0x98d
    prev=[0x982], succ=[]
    =================================
    0x98e: v98e = DIV v970arg1, v970arg0
    0x999: RETURNPRIVATE v970arg2, v98e

}

function 0x99a(v99aarg0, v99aarg1) private {
    Begin block 0x99a
    prev=[], succ=[0x9af, 0x9b8]
    =================================
    0x99b: v99b(0x0) = CONST 
    0x99d: v99d(0xd8d726b7177a800000) = CONST 
    0x9a8: v9a8 = LT v99aarg0, v99d(0xd8d726b7177a800000)
    0x9a9: v9a9 = ISZERO v9a8
    0x9aa: v9aa = ISZERO v9a9
    0x9ab: v9ab(0x9b8) = CONST 
    0x9ae: JUMPI v9ab(0x9b8), v9aa

    Begin block 0x9af
    prev=[0x99a], succ=[0xcbfe]
    =================================
    0x9af: v9af(0x9c4) = CONST 
    0x9b4: v9b4(0xcbfe) = CONST 
    0x9b7: JUMP v9b4(0xcbfe)

    Begin block 0xcbfe
    prev=[0x9af], succ=[]
    =================================
    0xcc02: RETURNPRIVATE v99aarg1, v9af(0x9c4)

    Begin block 0x9b8
    prev=[0x99a], succ=[0x9cb, 0x9d4]
    =================================
    0x9b9: v9b9(0x6c6b935b8bbd400000) = CONST 
    0x9c4: v9c4 = LT v99aarg0, v9b9(0x6c6b935b8bbd400000)
    0x9c5: v9c5 = ISZERO v9c4
    0x9c6: v9c6 = ISZERO v9c5
    0x9c7: v9c7(0x9d4) = CONST 
    0x9ca: JUMPI v9c7(0x9d4), v9c6

    Begin block 0x9cb
    prev=[0x9b8], succ=[0xcc22]
    =================================
    0x9cb: v9cb(0x823) = CONST 
    0x9d0: v9d0(0xcc22) = CONST 
    0x9d3: JUMP v9d0(0xcc22)

    Begin block 0xcc22
    prev=[0x9cb], succ=[]
    =================================
    0xcc26: RETURNPRIVATE v99aarg1, v9cb(0x823)

    Begin block 0x9d4
    prev=[0x9b8], succ=[0x9e7, 0x9f0]
    =================================
    0x9d5: v9d5(0x3635c9adc5dea00000) = CONST 
    0x9e0: v9e0 = LT v99aarg0, v9d5(0x3635c9adc5dea00000)
    0x9e1: v9e1 = ISZERO v9e0
    0x9e2: v9e2 = ISZERO v9e1
    0x9e3: v9e3(0x9f0) = CONST 
    0x9e6: JUMPI v9e3(0x9f0), v9e2

    Begin block 0x9e7
    prev=[0x9d4], succ=[0xcc46]
    =================================
    0x9e7: v9e7(0x753) = CONST 
    0x9ec: v9ec(0xcc46) = CONST 
    0x9ef: JUMP v9ec(0xcc46)

    Begin block 0xcc46
    prev=[0x9e7], succ=[]
    =================================
    0xcc4a: RETURNPRIVATE v99aarg1, v9e7(0x753)

    Begin block 0x9f0
    prev=[0x9d4], succ=[0xa03, 0xa0c]
    =================================
    0x9f1: v9f1(0x1b1ae4d6e2ef500000) = CONST 
    0x9fc: v9fc = LT v99aarg0, v9f1(0x1b1ae4d6e2ef500000)
    0x9fd: v9fd = ISZERO v9fc
    0x9fe: v9fe = ISZERO v9fd
    0x9ff: v9ff(0xa0c) = CONST 
    0xa02: JUMPI v9ff(0xa0c), v9fe

    Begin block 0xa03
    prev=[0x9f0], succ=[0xcc6a]
    =================================
    0xa03: va03(0x682) = CONST 
    0xa08: va08(0xcc6a) = CONST 
    0xa0b: JUMP va08(0xcc6a)

    Begin block 0xcc6a
    prev=[0xa03], succ=[]
    =================================
    0xcc6e: RETURNPRIVATE v99aarg1, va03(0x682)

    Begin block 0xa0c
    prev=[0x9f0], succ=[0xa1f, 0xa28]
    =================================
    0xa0d: va0d(0x15af1d78b58c400000) = CONST 
    0xa18: va18 = LT v99aarg0, va0d(0x15af1d78b58c400000)
    0xa19: va19 = ISZERO va18
    0xa1a: va1a = ISZERO va19
    0xa1b: va1b(0xa28) = CONST 
    0xa1e: JUMPI va1b(0xa28), va1a

    Begin block 0xa1f
    prev=[0xa0c], succ=[0xcc8e]
    =================================
    0xa1f: va1f(0x62f) = CONST 
    0xa24: va24(0xcc8e) = CONST 
    0xa27: JUMP va24(0xcc8e)

    Begin block 0xcc8e
    prev=[0xa1f], succ=[]
    =================================
    0xcc92: RETURNPRIVATE v99aarg1, va1f(0x62f)

    Begin block 0xa28
    prev=[0xa0c], succ=[0xa3b, 0xa44]
    =================================
    0xa29: va29(0x1043561a8829300000) = CONST 
    0xa34: va34 = LT v99aarg0, va29(0x1043561a8829300000)
    0xa35: va35 = ISZERO va34
    0xa36: va36 = ISZERO va35
    0xa37: va37(0xa44) = CONST 
    0xa3a: JUMPI va37(0xa44), va36

    Begin block 0xa3b
    prev=[0xa28], succ=[0xccb2]
    =================================
    0xa3b: va3b(0x5dc) = CONST 
    0xa40: va40(0xccb2) = CONST 
    0xa43: JUMP va40(0xccb2)

    Begin block 0xccb2
    prev=[0xa3b], succ=[]
    =================================
    0xccb6: RETURNPRIVATE v99aarg1, va3b(0x5dc)

    Begin block 0xa44
    prev=[0xa28], succ=[0xa57, 0xa60]
    =================================
    0xa45: va45(0xad78ebc5ac6200000) = CONST 
    0xa50: va50 = LT v99aarg0, va45(0xad78ebc5ac6200000)
    0xa51: va51 = ISZERO va50
    0xa52: va52 = ISZERO va51
    0xa53: va53(0xa60) = CONST 
    0xa56: JUMPI va53(0xa60), va52

    Begin block 0xa57
    prev=[0xa44], succ=[0xccd6]
    =================================
    0xa57: va57(0x588) = CONST 
    0xa5c: va5c(0xccd6) = CONST 
    0xa5f: JUMP va5c(0xccd6)

    Begin block 0xccd6
    prev=[0xa57], succ=[]
    =================================
    0xccda: RETURNPRIVATE v99aarg1, va57(0x588)

    Begin block 0xa60
    prev=[0xa44], succ=[0xa73, 0xa7c]
    =================================
    0xa61: va61(0x56bc75e2d63100000) = CONST 
    0xa6c: va6c = LT v99aarg0, va61(0x56bc75e2d63100000)
    0xa6d: va6d = ISZERO va6c
    0xa6e: va6e = ISZERO va6d
    0xa6f: va6f(0xa7c) = CONST 
    0xa72: JUMPI va6f(0xa7c), va6e

    Begin block 0xa73
    prev=[0xa60], succ=[0xccfa]
    =================================
    0xa73: va73(0x535) = CONST 
    0xa78: va78(0xccfa) = CONST 
    0xa7b: JUMP va78(0xccfa)

    Begin block 0xccfa
    prev=[0xa73], succ=[]
    =================================
    0xccfe: RETURNPRIVATE v99aarg1, va73(0x535)

    Begin block 0xa7c
    prev=[0xa60], succ=[0xcd44]
    =================================
    0xa7d: va7d(0x4e2) = CONST 
    0x65bc: v65bc(0xcd44) = CONST 
    0x65dc: JUMP v65bc(0xcd44)

    Begin block 0xcd44
    prev=[0xa7c], succ=[]
    =================================
    0xcd48: RETURNPRIVATE v99aarg1, va7d(0x4e2)

}

function invest(address)() public {
    Begin block 0xa3
    prev=[], succ=[0xab, 0xaf]
    =================================
    0xa4: va4 = CALLVALUE 
    0xa6: va6 = ISZERO va4
    0xa7: va7(0xaf) = CONST 
    0xaa: JUMPI va7(0xaf), va6

    Begin block 0xab
    prev=[0xa3], succ=[]
    =================================
    0xab: vab(0x0) = CONST 
    0xae: REVERT vab(0x0), vab(0x0)

    Begin block 0xaf
    prev=[0xa3], succ=[0x860]
    =================================
    0xb1: vb1(0xe4) = CONST 
    0xb4: vb4(0x4) = CONST 
    0xb7: vb7 = CALLDATASIZE 
    0xb8: vb8 = SUB vb7, vb4(0x4)
    0xba: vba = ADD vb4(0x4), vb8
    0xbe: vbe = CALLDATALOAD vb4(0x4)
    0xbf: vbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4: vd4 = AND vbf(0xffffffffffffffffffffffffffffffffffffffff), vbe
    0xd6: vd6(0x20) = CONST 
    0xd8: vd8(0x24) = ADD vd6(0x20), vb4(0x4)
    0xe0: ve0(0x860) = CONST 
    0xe3: JUMP ve0(0x860)

    Begin block 0x860
    prev=[0xaf], succ=[0xe4]
    =================================
    0x861: v861(0x0) = CONST 
    0x863: v863(0x20) = CONST 
    0x865: MSTORE v863(0x20), v861(0x0)
    0x867: v867(0x0) = CONST 
    0x869: MSTORE v867(0x0), vd4
    0x86a: v86a(0x40) = CONST 
    0x86c: v86c(0x0) = CONST 
    0x86e: v86e = SHA3 v86c(0x0), v86a(0x40)
    0x86f: v86f(0x0) = CONST 
    0x875: v875 = SLOAD v86e
    0x877: JUMP vb1(0xe4)

    Begin block 0xe4
    prev=[0x860], succ=[]
    =================================
    0xe5: ve5(0x40) = CONST 
    0xe7: ve7 = MLOAD ve5(0x40)
    0xeb: MSTORE ve7, v875
    0xec: vec(0x20) = CONST 
    0xee: vee = ADD vec(0x20), ve7
    0xf2: vf2(0x40) = CONST 
    0xf4: vf4 = MLOAD vf2(0x40)
    0xf7: vf7 = SUB vee, vf4
    0xf9: RETURN vf4, vf7

}

function elapsedTime()() public {
    Begin block 0xfa
    prev=[], succ=[0x102, 0x106]
    =================================
    0xfb: vfb = CALLVALUE 
    0xfd: vfd = ISZERO vfb
    0xfe: vfe(0x106) = CONST 
    0x101: JUMPI vfe(0x106), vfd

    Begin block 0x102
    prev=[0xfa], succ=[]
    =================================
    0x102: v102(0x0) = CONST 
    0x105: REVERT v102(0x0), v102(0x0)

    Begin block 0x106
    prev=[0xfa], succ=[0x10f]
    =================================
    0x108: v108(0x10f) = CONST 
    0x10b: v10b(0x878) = CONST 
    0x10e: v10e_0 = CALLPRIVATE v10b(0x878), v108(0x10f)

    Begin block 0x10f
    prev=[0x106], succ=[]
    =================================
    0x110: v110(0x40) = CONST 
    0x112: v112 = MLOAD v110(0x40)
    0x116: MSTORE v112, v10e_0
    0x117: v117(0x20) = CONST 
    0x119: v119 = ADD v117(0x20), v112
    0x11d: v11d(0x40) = CONST 
    0x11f: v11f = MLOAD v11d(0x40)
    0x122: v122 = SUB v119, v11f
    0x124: RETURN v11f, v122

}

