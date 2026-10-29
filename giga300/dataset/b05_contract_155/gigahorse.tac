// ---- Gigahorse recovered facts ----
// Contract: b05_contract_155
// Public functions (9):
//   auctionEnd()  [0x2a24f46c]
//   auctionEndTime()  [0x4b449cba]
//   auctionStart()  [0x4f245ef7]
//   beneficiary()  [0x38af3eed]
//   bid()  [0x1998aeef]
//   biddingTime()  [0xd074a38d]
//   highestBid()  [0xd57bde79]
//   highestBidder()  [0x91f90157]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x97]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x97) = CONST 
    0xa: JUMPI v7(0x97), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3f, 0x26cd6]
    =================================
    0xb: vb(0x0) = CONST 
    0xd: vd = CALLDATALOAD vb(0x0)
    0xe: ve(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d: v2d = DIV vd, ve(0x100000000000000000000000000000000000000000000000000000000)
    0x2e: v2e(0xffffffff) = CONST 
    0x33: v33 = AND v2e(0xffffffff), v2d
    0x35: v35(0x1998aeef) = CONST 
    0x3a: v3a = EQ v35(0x1998aeef), v33
    0x212d6: v212d6(0x26cd6) = CONST 
    0x212f6: JUMPI v212d6(0x26cd6), v3a

    Begin block 0x3f
    prev=[0xb], succ=[0x4a, 0x276d6]
    =================================
    0x40: v40(0x2a24f46c) = CONST 
    0x45: v45 = EQ v40(0x2a24f46c), v33
    0x21cd6: v21cd6(0x276d6) = CONST 
    0x21cf6: JUMPI v21cd6(0x276d6), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x280d6]
    =================================
    0x4b: v4b(0x38af3eed) = CONST 
    0x50: v50 = EQ v4b(0x38af3eed), v33
    0x226d6: v226d6(0x280d6) = CONST 
    0x226f6: JUMPI v226d6(0x280d6), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x28ad6]
    =================================
    0x56: v56(0x3ccfd60b) = CONST 
    0x5b: v5b = EQ v56(0x3ccfd60b), v33
    0x230d6: v230d6(0x28ad6) = CONST 
    0x230f6: JUMPI v230d6(0x28ad6), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x294d6]
    =================================
    0x61: v61(0x4b449cba) = CONST 
    0x66: v66 = EQ v61(0x4b449cba), v33
    0x23ad6: v23ad6(0x294d6) = CONST 
    0x23af6: JUMPI v23ad6(0x294d6), v66

    Begin block 0x6b
    prev=[0x60], succ=[0x76, 0x29ed6]
    =================================
    0x6c: v6c(0x4f245ef7) = CONST 
    0x71: v71 = EQ v6c(0x4f245ef7), v33
    0x244d6: v244d6(0x29ed6) = CONST 
    0x244f6: JUMPI v244d6(0x29ed6), v71

    Begin block 0x76
    prev=[0x6b], succ=[0x81, 0x2a8d6]
    =================================
    0x77: v77(0x91f90157) = CONST 
    0x7c: v7c = EQ v77(0x91f90157), v33
    0x24ed6: v24ed6(0x2a8d6) = CONST 
    0x24ef6: JUMPI v24ed6(0x2a8d6), v7c

    Begin block 0x81
    prev=[0x76], succ=[0x8c, 0x2b2d6]
    =================================
    0x82: v82(0xd074a38d) = CONST 
    0x87: v87 = EQ v82(0xd074a38d), v33
    0x258d6: v258d6(0x2b2d6) = CONST 
    0x258f6: JUMPI v258d6(0x2b2d6), v87

    Begin block 0x8c
    prev=[0x81], succ=[0x97, 0x2bcd6]
    =================================
    0x8d: v8d(0xd57bde79) = CONST 
    0x92: v92 = EQ v8d(0xd57bde79), v33
    0x262d6: v262d6(0x2bcd6) = CONST 
    0x262f6: JUMPI v262d6(0x2bcd6), v92

    Begin block 0x97
    prev=[0x0, 0x8c], succ=[]
    =================================
    0x98: v98(0x0) = CONST 
    0x9b: REVERT v98(0x0), v98(0x0)

    Begin block 0x2bcd6
    prev=[0x8c], succ=[]
    =================================
    0x2bcf6: v2bcf6(0x20d) = CONST 
    0x2bd16: CALLPRIVATE v2bcf6(0x20d)

    Begin block 0x2b2d6
    prev=[0x81], succ=[]
    =================================
    0x2b2f6: v2b2f6(0x1e4) = CONST 
    0x2b316: CALLPRIVATE v2b2f6(0x1e4)

    Begin block 0x2a8d6
    prev=[0x76], succ=[]
    =================================
    0x2a8f6: v2a8f6(0x18f) = CONST 
    0x2a916: CALLPRIVATE v2a8f6(0x18f)

    Begin block 0x29ed6
    prev=[0x6b], succ=[]
    =================================
    0x29ef6: v29ef6(0x166) = CONST 
    0x29f16: CALLPRIVATE v29ef6(0x166)

    Begin block 0x294d6
    prev=[0x60], succ=[]
    =================================
    0x294f6: v294f6(0x13d) = CONST 
    0x29516: CALLPRIVATE v294f6(0x13d)

    Begin block 0x28ad6
    prev=[0x55], succ=[]
    =================================
    0x28af6: v28af6(0x110) = CONST 
    0x28b16: CALLPRIVATE v28af6(0x110)

    Begin block 0x280d6
    prev=[0x4a], succ=[]
    =================================
    0x280f6: v280f6(0xbb) = CONST 
    0x28116: CALLPRIVATE v280f6(0xbb)

    Begin block 0x276d6
    prev=[0x3f], succ=[]
    =================================
    0x276f6: v276f6(0xa6) = CONST 
    0x27716: CALLPRIVATE v276f6(0xa6)

    Begin block 0x26cd6
    prev=[0xb], succ=[]
    =================================
    0x26cf6: v26cf6(0x9c) = CONST 
    0x26d16: CALLPRIVATE v26cf6(0x9c)

}

function withdraw()() public {
    Begin block 0x110
    prev=[], succ=[0x117, 0x11b]
    =================================
    0x111: v111 = CALLVALUE 
    0x112: v112 = ISZERO v111
    0x113: v113(0x11b) = CONST 
    0x116: JUMPI v113(0x11b), v112

    Begin block 0x117
    prev=[0x110], succ=[]
    =================================
    0x117: v117(0x0) = CONST 
    0x11a: REVERT v117(0x0), v117(0x0)

    Begin block 0x11b
    prev=[0x110], succ=[0x123]
    =================================
    0x11c: v11c(0x123) = CONST 
    0x11f: v11f(0x52b) = CONST 
    0x122: v122_0 = CALLPRIVATE v11f(0x52b), v11c(0x123)

    Begin block 0x123
    prev=[0x11b], succ=[]
    =================================
    0x124: v124(0x40) = CONST 
    0x126: v126 = MLOAD v124(0x40)
    0x129: v129 = ISZERO v122_0
    0x12a: v12a = ISZERO v129
    0x12b: v12b = ISZERO v12a
    0x12c: v12c = ISZERO v12b
    0x12e: MSTORE v126, v12c
    0x12f: v12f(0x20) = CONST 
    0x131: v131 = ADD v12f(0x20), v126
    0x135: v135(0x40) = CONST 
    0x137: v137 = MLOAD v135(0x40)
    0x13a: v13a = SUB v131, v137
    0x13c: RETURN v137, v13a

}

function auctionEndTime()() public {
    Begin block 0x13d
    prev=[], succ=[0x144, 0x148]
    =================================
    0x13e: v13e = CALLVALUE 
    0x13f: v13f = ISZERO v13e
    0x140: v140(0x148) = CONST 
    0x143: JUMPI v140(0x148), v13f

    Begin block 0x144
    prev=[0x13d], succ=[]
    =================================
    0x144: v144(0x0) = CONST 
    0x147: REVERT v144(0x0), v144(0x0)

    Begin block 0x148
    prev=[0x13d], succ=[0x150]
    =================================
    0x149: v149(0x150) = CONST 
    0x14c: v14c(0x650) = CONST 
    0x14f: v14f_0 = CALLPRIVATE v14c(0x650), v149(0x150)

    Begin block 0x150
    prev=[0x148], succ=[]
    =================================
    0x151: v151(0x40) = CONST 
    0x153: v153 = MLOAD v151(0x40)
    0x157: MSTORE v153, v14f_0
    0x158: v158(0x20) = CONST 
    0x15a: v15a = ADD v158(0x20), v153
    0x15e: v15e(0x40) = CONST 
    0x160: v160 = MLOAD v15e(0x40)
    0x163: v163 = SUB v15a, v160
    0x165: RETURN v160, v163

}

function auctionStart()() public {
    Begin block 0x166
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x167: v167 = CALLVALUE 
    0x168: v168 = ISZERO v167
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x166], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x166], succ=[0x65f]
    =================================
    0x172: v172(0x179) = CONST 
    0x175: v175(0x65f) = CONST 
    0x178: JUMP v175(0x65f)

    Begin block 0x65f
    prev=[0x171], succ=[0x179]
    =================================
    0x660: v660(0x1) = CONST 
    0x662: v662 = SLOAD v660(0x1)
    0x664: JUMP v172(0x179)

    Begin block 0x179
    prev=[0x65f], succ=[]
    =================================
    0x17a: v17a(0x40) = CONST 
    0x17c: v17c = MLOAD v17a(0x40)
    0x180: MSTORE v17c, v662
    0x181: v181(0x20) = CONST 
    0x183: v183 = ADD v181(0x20), v17c
    0x187: v187(0x40) = CONST 
    0x189: v189 = MLOAD v187(0x40)
    0x18c: v18c = SUB v183, v189
    0x18e: RETURN v189, v18c

}

function highestBidder()() public {
    Begin block 0x18f
    prev=[], succ=[0x196, 0x19a]
    =================================
    0x190: v190 = CALLVALUE 
    0x191: v191 = ISZERO v190
    0x192: v192(0x19a) = CONST 
    0x195: JUMPI v192(0x19a), v191

    Begin block 0x196
    prev=[0x18f], succ=[]
    =================================
    0x196: v196(0x0) = CONST 
    0x199: REVERT v196(0x0), v196(0x0)

    Begin block 0x19a
    prev=[0x18f], succ=[0x665]
    =================================
    0x19b: v19b(0x1a2) = CONST 
    0x19e: v19e(0x665) = CONST 
    0x1a1: JUMP v19e(0x665)

    Begin block 0x665
    prev=[0x19a], succ=[0x1a2]
    =================================
    0x666: v666(0x3) = CONST 
    0x668: v668(0x0) = CONST 
    0x66b: v66b = SLOAD v666(0x3)
    0x66d: v66d(0x100) = CONST 
    0x670: v670(0x1) = EXP v66d(0x100), v668(0x0)
    0x672: v672 = DIV v66b, v670(0x1)
    0x673: v673(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x688: v688 = AND v673(0xffffffffffffffffffffffffffffffffffffffff), v672
    0x68a: JUMP v19b(0x1a2)

    Begin block 0x1a2
    prev=[0x665], succ=[]
    =================================
    0x1a3: v1a3(0x40) = CONST 
    0x1a5: v1a5 = MLOAD v1a3(0x40)
    0x1a8: v1a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd: v1bd = AND v1a8(0xffffffffffffffffffffffffffffffffffffffff), v688
    0x1be: v1be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d3: v1d3 = AND v1be(0xffffffffffffffffffffffffffffffffffffffff), v1bd
    0x1d5: MSTORE v1a5, v1d3
    0x1d6: v1d6(0x20) = CONST 
    0x1d8: v1d8 = ADD v1d6(0x20), v1a5
    0x1dc: v1dc(0x40) = CONST 
    0x1de: v1de = MLOAD v1dc(0x40)
    0x1e1: v1e1 = SUB v1d8, v1de
    0x1e3: RETURN v1de, v1e1

}

function biddingTime()() public {
    Begin block 0x1e4
    prev=[], succ=[0x1eb, 0x1ef]
    =================================
    0x1e5: v1e5 = CALLVALUE 
    0x1e6: v1e6 = ISZERO v1e5
    0x1e7: v1e7(0x1ef) = CONST 
    0x1ea: JUMPI v1e7(0x1ef), v1e6

    Begin block 0x1eb
    prev=[0x1e4], succ=[]
    =================================
    0x1eb: v1eb(0x0) = CONST 
    0x1ee: REVERT v1eb(0x0), v1eb(0x0)

    Begin block 0x1ef
    prev=[0x1e4], succ=[0x68b]
    =================================
    0x1f0: v1f0(0x1f7) = CONST 
    0x1f3: v1f3(0x68b) = CONST 
    0x1f6: JUMP v1f3(0x68b)

    Begin block 0x68b
    prev=[0x1ef], succ=[0x1f7]
    =================================
    0x68c: v68c(0x2) = CONST 
    0x68e: v68e = SLOAD v68c(0x2)
    0x690: JUMP v1f0(0x1f7)

    Begin block 0x1f7
    prev=[0x68b], succ=[]
    =================================
    0x1f8: v1f8(0x40) = CONST 
    0x1fa: v1fa = MLOAD v1f8(0x40)
    0x1fe: MSTORE v1fa, v68e
    0x1ff: v1ff(0x20) = CONST 
    0x201: v201 = ADD v1ff(0x20), v1fa
    0x205: v205(0x40) = CONST 
    0x207: v207 = MLOAD v205(0x40)
    0x20a: v20a = SUB v201, v207
    0x20c: RETURN v207, v20a

}

function highestBid()() public {
    Begin block 0x20d
    prev=[], succ=[0x214, 0x218]
    =================================
    0x20e: v20e = CALLVALUE 
    0x20f: v20f = ISZERO v20e
    0x210: v210(0x218) = CONST 
    0x213: JUMPI v210(0x218), v20f

    Begin block 0x214
    prev=[0x20d], succ=[]
    =================================
    0x214: v214(0x0) = CONST 
    0x217: REVERT v214(0x0), v214(0x0)

    Begin block 0x218
    prev=[0x20d], succ=[0x691]
    =================================
    0x219: v219(0x220) = CONST 
    0x21c: v21c(0x691) = CONST 
    0x21f: JUMP v21c(0x691)

    Begin block 0x691
    prev=[0x218], succ=[0x220]
    =================================
    0x692: v692(0x4) = CONST 
    0x694: v694 = SLOAD v692(0x4)
    0x696: JUMP v219(0x220)

    Begin block 0x220
    prev=[0x691], succ=[]
    =================================
    0x221: v221(0x40) = CONST 
    0x223: v223 = MLOAD v221(0x40)
    0x227: MSTORE v223, v694
    0x228: v228(0x20) = CONST 
    0x22a: v22a = ADD v228(0x20), v223
    0x22e: v22e(0x40) = CONST 
    0x230: v230 = MLOAD v22e(0x40)
    0x233: v233 = SUB v22a, v230
    0x235: RETURN v230, v233

}

function 0x236(v236arg0) private {
    Begin block 0x236
    prev=[], succ=[0x247, 0x24b]
    =================================
    0x237: v237(0x2) = CONST 
    0x239: v239 = SLOAD v237(0x2)
    0x23a: v23a(0x1) = CONST 
    0x23c: v23c = SLOAD v23a(0x1)
    0x23d: v23d = ADD v23c, v239
    0x23e: v23e = TIMESTAMP 
    0x23f: v23f = GT v23e, v23d
    0x240: v240 = ISZERO v23f
    0x241: v241 = ISZERO v240
    0x242: v242 = ISZERO v241
    0x243: v243(0x24b) = CONST 
    0x246: JUMPI v243(0x24b), v242

    Begin block 0x247
    prev=[0x236], succ=[]
    =================================
    0x247: v247(0x0) = CONST 
    0x24a: REVERT v247(0x0), v247(0x0)

    Begin block 0x24b
    prev=[0x236], succ=[0x257, 0x25b]
    =================================
    0x24c: v24c(0x4) = CONST 
    0x24e: v24e = SLOAD v24c(0x4)
    0x24f: v24f = CALLVALUE 
    0x250: v250 = GT v24f, v24e
    0x251: v251 = ISZERO v250
    0x252: v252 = ISZERO v251
    0x253: v253(0x25b) = CONST 
    0x256: JUMPI v253(0x25b), v252

    Begin block 0x257
    prev=[0x24b], succ=[]
    =================================
    0x257: v257(0x0) = CONST 
    0x25a: REVERT v257(0x0), v257(0x0)

    Begin block 0x25b
    prev=[0x24b], succ=[0x29e, 0x7fa8]
    =================================
    0x25c: v25c(0x0) = CONST 
    0x25e: v25e(0x3) = CONST 
    0x260: v260(0x0) = CONST 
    0x263: v263 = SLOAD v25e(0x3)
    0x265: v265(0x100) = CONST 
    0x268: v268(0x1) = EXP v265(0x100), v260(0x0)
    0x26a: v26a = DIV v263, v268(0x1)
    0x26b: v26b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x280: v280 = AND v26b(0xffffffffffffffffffffffffffffffffffffffff), v26a
    0x281: v281(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x296: v296 = AND v281(0xffffffffffffffffffffffffffffffffffffffff), v280
    0x297: v297 = EQ v296, v25c(0x0)
    0x298: v298 = ISZERO v297
    0x299: v299 = ISZERO v298
    0x29a: v29a(0x7fa8) = CONST 
    0x29d: JUMPI v29a(0x7fa8), v299

    Begin block 0x29e
    prev=[0x25b], succ=[0xc43d]
    =================================
    0x29e: v29e(0x4) = CONST 
    0x2a0: v2a0 = SLOAD v29e(0x4)
    0x2a1: v2a1(0x5) = CONST 
    0x2a3: v2a3(0x0) = CONST 
    0x2a5: v2a5(0x3) = CONST 
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: v2aa = SLOAD v2a5(0x3)
    0x2ac: v2ac(0x100) = CONST 
    0x2af: v2af(0x1) = EXP v2ac(0x100), v2a7(0x0)
    0x2b1: v2b1 = DIV v2aa, v2af(0x1)
    0x2b2: v2b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c7: v2c7 = AND v2b2(0xffffffffffffffffffffffffffffffffffffffff), v2b1
    0x2c8: v2c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dd: v2dd = AND v2c8(0xffffffffffffffffffffffffffffffffffffffff), v2c7
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f3: v2f3 = AND v2de(0xffffffffffffffffffffffffffffffffffffffff), v2dd
    0x2f5: MSTORE v2a3(0x0), v2f3
    0x2f6: v2f6(0x20) = CONST 
    0x2f8: v2f8(0x20) = ADD v2f6(0x20), v2a3(0x0)
    0x2fb: MSTORE v2f8(0x20), v2a1(0x5)
    0x2fc: v2fc(0x20) = CONST 
    0x2fe: v2fe(0x40) = ADD v2fc(0x20), v2f8(0x20)
    0x2ff: v2ff(0x0) = CONST 
    0x301: v301 = SHA3 v2ff(0x0), v2fe(0x40)
    0x302: v302(0x0) = CONST 
    0x306: v306 = SLOAD v301
    0x307: v307 = ADD v306, v2a0
    0x30d: SSTORE v301, v307
    0xda4: vda4(0xc43d) = CONST 
    0xdc4: JUMP vda4(0xc43d)

    Begin block 0xc43d
    prev=[0x29e], succ=[0x108f3]
    =================================
    0xc43e: vc43e = CALLER 
    0xc43f: vc43f(0x3) = CONST 
    0xc441: vc441(0x0) = CONST 
    0xc443: vc443(0x100) = CONST 
    0xc446: vc446(0x1) = EXP vc443(0x100), vc441(0x0)
    0xc448: vc448 = SLOAD vc43f(0x3)
    0xc44a: vc44a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc45f: vc45f(0xffffffffffffffffffffffffffffffffffffffff) = MUL vc44a(0xffffffffffffffffffffffffffffffffffffffff), vc446(0x1)
    0xc460: vc460(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc45f(0xffffffffffffffffffffffffffffffffffffffff)
    0xc461: vc461 = AND vc460(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc448
    0xc464: vc464(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc479: vc479 = AND vc464(0xffffffffffffffffffffffffffffffffffffffff), vc43e
    0xc47a: vc47a = MUL vc479, vc446(0x1)
    0xc47b: vc47b = OR vc47a, vc461
    0xc47d: SSTORE vc43f(0x3), vc47b
    0xc47f: vc47f = CALLVALUE 
    0xc480: vc480(0x4) = CONST 
    0xc484: SSTORE vc480(0x4), vc47f
    0xc486: vc486(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300) = CONST 
    0xc4a7: vc4a7 = CALLER 
    0xc4a8: vc4a8 = CALLVALUE 
    0xc4a9: vc4a9(0x40) = CONST 
    0xc4ab: vc4ab = MLOAD vc4a9(0x40)
    0xc4ae: vc4ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4c3: vc4c3 = AND vc4ae(0xffffffffffffffffffffffffffffffffffffffff), vc4a7
    0xc4c4: vc4c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4d9: vc4d9 = AND vc4c4(0xffffffffffffffffffffffffffffffffffffffff), vc4c3
    0xc4db: MSTORE vc4ab, vc4d9
    0xc4dc: vc4dc(0x20) = CONST 
    0xc4de: vc4de = ADD vc4dc(0x20), vc4ab
    0xc4e1: MSTORE vc4de, vc4a8
    0xc4e2: vc4e2(0x20) = CONST 
    0xc4e4: vc4e4 = ADD vc4e2(0x20), vc4de
    0xc4e9: vc4e9(0x40) = CONST 
    0xc4eb: vc4eb = MLOAD vc4e9(0x40)
    0xc4ee: vc4ee = SUB vc4e4, vc4eb
    0xc4f0: LOG1 vc4eb, vc4ee, vc486(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300)
    0xd8d2: vd8d2(0x108f3) = CONST 
    0xd8f2: JUMP vd8d2(0x108f3)

    Begin block 0x108f3
    prev=[0xc43d], succ=[]
    =================================
    0x108f4: RETURNPRIVATE v236arg0

    Begin block 0x7fa8
    prev=[0x25b], succ=[0x10914]
    =================================
    0x7fa9: v7fa9 = CALLER 
    0x7faa: v7faa(0x3) = CONST 
    0x7fac: v7fac(0x0) = CONST 
    0x7fae: v7fae(0x100) = CONST 
    0x7fb1: v7fb1(0x1) = EXP v7fae(0x100), v7fac(0x0)
    0x7fb3: v7fb3 = SLOAD v7faa(0x3)
    0x7fb5: v7fb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fca: v7fca(0xffffffffffffffffffffffffffffffffffffffff) = MUL v7fb5(0xffffffffffffffffffffffffffffffffffffffff), v7fb1(0x1)
    0x7fcb: v7fcb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7fca(0xffffffffffffffffffffffffffffffffffffffff)
    0x7fcc: v7fcc = AND v7fcb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7fb3
    0x7fcf: v7fcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fe4: v7fe4 = AND v7fcf(0xffffffffffffffffffffffffffffffffffffffff), v7fa9
    0x7fe5: v7fe5 = MUL v7fe4, v7fb1(0x1)
    0x7fe6: v7fe6 = OR v7fe5, v7fcc
    0x7fe8: SSTORE v7faa(0x3), v7fe6
    0x7fea: v7fea = CALLVALUE 
    0x7feb: v7feb(0x4) = CONST 
    0x7fef: SSTORE v7feb(0x4), v7fea
    0x7ff1: v7ff1(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300) = CONST 
    0x8012: v8012 = CALLER 
    0x8013: v8013 = CALLVALUE 
    0x8014: v8014(0x40) = CONST 
    0x8016: v8016 = MLOAD v8014(0x40)
    0x8019: v8019(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x802e: v802e = AND v8019(0xffffffffffffffffffffffffffffffffffffffff), v8012
    0x802f: v802f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8044: v8044 = AND v802f(0xffffffffffffffffffffffffffffffffffffffff), v802e
    0x8046: MSTORE v8016, v8044
    0x8047: v8047(0x20) = CONST 
    0x8049: v8049 = ADD v8047(0x20), v8016
    0x804c: MSTORE v8049, v8013
    0x804d: v804d(0x20) = CONST 
    0x804f: v804f = ADD v804d(0x20), v8049
    0x8054: v8054(0x40) = CONST 
    0x8056: v8056 = MLOAD v8054(0x40)
    0x8059: v8059 = SUB v804f, v8056
    0x805b: LOG1 v8056, v8059, v7ff1(0xf4757a49b326036464bec6fe419a4ae38c8a02ce3e68bf0809674f6aab8ad300)
    0x943d: v943d(0x10914) = CONST 
    0x945d: JUMP v943d(0x10914)

    Begin block 0x10914
    prev=[0x7fa8], succ=[]
    =================================
    0x10915: RETURNPRIVATE v236arg0

}

function 0x3c5(v3c5arg0) private {
    Begin block 0x3c5
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3c6: v3c6(0x2) = CONST 
    0x3c8: v3c8 = SLOAD v3c6(0x2)
    0x3c9: v3c9(0x1) = CONST 
    0x3cb: v3cb = SLOAD v3c9(0x1)
    0x3cc: v3cc = ADD v3cb, v3c8
    0x3cd: v3cd = TIMESTAMP 
    0x3ce: v3ce = LT v3cd, v3cc
    0x3cf: v3cf = ISZERO v3ce
    0x3d0: v3d0 = ISZERO v3cf
    0x3d1: v3d1 = ISZERO v3d0
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3c5], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3c5], succ=[0x3f2, 0x3f6]
    =================================
    0x3db: v3db(0x6) = CONST 
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: v3e0 = SLOAD v3db(0x6)
    0x3e2: v3e2(0x100) = CONST 
    0x3e5: v3e5(0x1) = EXP v3e2(0x100), v3dd(0x0)
    0x3e7: v3e7 = DIV v3e0, v3e5(0x1)
    0x3e8: v3e8(0xff) = CONST 
    0x3ea: v3ea = AND v3e8(0xff), v3e7
    0x3eb: v3eb = ISZERO v3ea
    0x3ec: v3ec = ISZERO v3eb
    0x3ed: v3ed = ISZERO v3ec
    0x3ee: v3ee(0x3f6) = CONST 
    0x3f1: JUMPI v3ee(0x3f6), v3ed

    Begin block 0x3f2
    prev=[0x3da], succ=[]
    =================================
    0x3f2: v3f2(0x0) = CONST 
    0x3f5: REVERT v3f2(0x0), v3f2(0x0)

    Begin block 0x3f6
    prev=[0x3da], succ=[0x4ff, 0x503]
    =================================
    0x3f7: v3f7(0x1) = CONST 
    0x3f9: v3f9(0x6) = CONST 
    0x3fb: v3fb(0x0) = CONST 
    0x3fd: v3fd(0x100) = CONST 
    0x400: v400(0x1) = EXP v3fd(0x100), v3fb(0x0)
    0x402: v402 = SLOAD v3f9(0x6)
    0x404: v404(0xff) = CONST 
    0x406: v406(0xff) = MUL v404(0xff), v400(0x1)
    0x407: v407(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v406(0xff)
    0x408: v408 = AND v407(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v402
    0x40b: v40b(0x0) = ISZERO v3f7(0x1)
    0x40c: v40c(0x1) = ISZERO v40b(0x0)
    0x40d: v40d(0x1) = MUL v40c(0x1), v400(0x1)
    0x40e: v40e = OR v40d(0x1), v408
    0x410: SSTORE v3f9(0x6), v40e
    0x412: v412(0xdaec4582d5d9595688c8c98545fdd1c696d41c6aeaeb636737e84ed2f5c00eda) = CONST 
    0x433: v433(0x3) = CONST 
    0x435: v435(0x0) = CONST 
    0x438: v438 = SLOAD v433(0x3)
    0x43a: v43a(0x100) = CONST 
    0x43d: v43d(0x1) = EXP v43a(0x100), v435(0x0)
    0x43f: v43f = DIV v438, v43d(0x1)
    0x440: v440(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x455: v455 = AND v440(0xffffffffffffffffffffffffffffffffffffffff), v43f
    0x456: v456(0x4) = CONST 
    0x458: v458 = SLOAD v456(0x4)
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45e: v45e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x473: v473 = AND v45e(0xffffffffffffffffffffffffffffffffffffffff), v455
    0x474: v474(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x489: v489 = AND v474(0xffffffffffffffffffffffffffffffffffffffff), v473
    0x48b: MSTORE v45b, v489
    0x48c: v48c(0x20) = CONST 
    0x48e: v48e = ADD v48c(0x20), v45b
    0x491: MSTORE v48e, v458
    0x492: v492(0x20) = CONST 
    0x494: v494 = ADD v492(0x20), v48e
    0x499: v499(0x40) = CONST 
    0x49b: v49b = MLOAD v499(0x40)
    0x49e: v49e = SUB v494, v49b
    0x4a0: LOG1 v49b, v49e, v412(0xdaec4582d5d9595688c8c98545fdd1c696d41c6aeaeb636737e84ed2f5c00eda)
    0x4a1: v4a1(0x0) = CONST 
    0x4a5: v4a5 = SLOAD v4a1(0x0)
    0x4a7: v4a7(0x100) = CONST 
    0x4aa: v4aa(0x1) = EXP v4a7(0x100), v4a1(0x0)
    0x4ac: v4ac = DIV v4a5, v4aa(0x1)
    0x4ad: v4ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c2: v4c2 = AND v4ad(0xffffffffffffffffffffffffffffffffffffffff), v4ac
    0x4c3: v4c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d8: v4d8 = AND v4c3(0xffffffffffffffffffffffffffffffffffffffff), v4c2
    0x4d9: v4d9(0x8fc) = CONST 
    0x4dc: v4dc(0x4) = CONST 
    0x4de: v4de = SLOAD v4dc(0x4)
    0x4e1: v4e1 = ISZERO v4de
    0x4e2: v4e2 = MUL v4e1, v4d9(0x8fc)
    0x4e4: v4e4(0x40) = CONST 
    0x4e6: v4e6 = MLOAD v4e4(0x40)
    0x4e7: v4e7(0x0) = CONST 
    0x4e9: v4e9(0x40) = CONST 
    0x4eb: v4eb = MLOAD v4e9(0x40)
    0x4ee: v4ee = SUB v4e6, v4eb
    0x4f3: v4f3 = CALL v4e2, v4d8, v4de, v4eb, v4ee, v4eb, v4e7(0x0)
    0x4f9: v4f9 = ISZERO v4f3
    0x4fa: v4fa = ISZERO v4f9
    0x4fb: v4fb(0x503) = CONST 
    0x4fe: JUMPI v4fb(0x503), v4fa

    Begin block 0x4ff
    prev=[0x3f6], succ=[]
    =================================
    0x4ff: v4ff(0x0) = CONST 
    0x502: REVERT v4ff(0x0), v4ff(0x0)

    Begin block 0x503
    prev=[0x3f6], succ=[0x504]
    =================================
    0x21a4: v21a4(0x504) = CONST 
    0x21c4: JUMP v21a4(0x504)

    Begin block 0x504
    prev=[0x503], succ=[]
    =================================
    0x505: RETURNPRIVATE v3c5arg0

}

function 0x52b(v52barg0) private {
    Begin block 0x52b
    prev=[], succ=[0x57a, 0x947d]
    =================================
    0x52c: v52c(0x0) = CONST 
    0x52f: v52f(0x5) = CONST 
    0x531: v531(0x0) = CONST 
    0x533: v533 = CALLER 
    0x534: v534(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x549: v549 = AND v534(0xffffffffffffffffffffffffffffffffffffffff), v533
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55f: v55f = AND v54a(0xffffffffffffffffffffffffffffffffffffffff), v549
    0x561: MSTORE v531(0x0), v55f
    0x562: v562(0x20) = CONST 
    0x564: v564(0x20) = ADD v562(0x20), v531(0x0)
    0x567: MSTORE v564(0x20), v52f(0x5)
    0x568: v568(0x20) = CONST 
    0x56a: v56a(0x40) = ADD v568(0x20), v564(0x20)
    0x56b: v56b(0x0) = CONST 
    0x56d: v56d = SHA3 v56b(0x0), v56a(0x40)
    0x56e: v56e = SLOAD v56d
    0x571: v571(0x0) = CONST 
    0x574: v574 = GT v56e, v571(0x0)
    0x575: v575 = ISZERO v574
    0x576: v576(0x947d) = CONST 
    0x579: JUMPI v576(0x947d), v575

    Begin block 0x57a
    prev=[0x52b], succ=[0x5fa, 0x646]
    =================================
    0x57a: v57a(0x0) = CONST 
    0x57c: v57c(0x5) = CONST 
    0x57e: v57e(0x0) = CONST 
    0x580: v580 = CALLER 
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x596: v596 = AND v581(0xffffffffffffffffffffffffffffffffffffffff), v580
    0x597: v597(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ac: v5ac = AND v597(0xffffffffffffffffffffffffffffffffffffffff), v596
    0x5ae: MSTORE v57e(0x0), v5ac
    0x5af: v5af(0x20) = CONST 
    0x5b1: v5b1(0x20) = ADD v5af(0x20), v57e(0x0)
    0x5b4: MSTORE v5b1(0x20), v57c(0x5)
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: v5b7(0x40) = ADD v5b5(0x20), v5b1(0x20)
    0x5b8: v5b8(0x0) = CONST 
    0x5ba: v5ba = SHA3 v5b8(0x0), v5b7(0x40)
    0x5bd: SSTORE v5ba, v57a(0x0)
    0x5bf: v5bf = CALLER 
    0x5c0: v5c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d5: v5d5 = AND v5c0(0xffffffffffffffffffffffffffffffffffffffff), v5bf
    0x5d6: v5d6(0x8fc) = CONST 
    0x5dc: v5dc = ISZERO v56e
    0x5dd: v5dd = MUL v5dc, v5d6(0x8fc)
    0x5df: v5df(0x40) = CONST 
    0x5e1: v5e1 = MLOAD v5df(0x40)
    0x5e2: v5e2(0x0) = CONST 
    0x5e4: v5e4(0x40) = CONST 
    0x5e6: v5e6 = MLOAD v5e4(0x40)
    0x5e9: v5e9 = SUB v5e1, v5e6
    0x5ee: v5ee = CALL v5dd, v5d5, v56e, v5e6, v5e9, v5e6, v5e2(0x0)
    0x5f4: v5f4 = ISZERO v5ee
    0x5f5: v5f5 = ISZERO v5f4
    0x5f6: v5f6(0x646) = CONST 
    0x5f9: JUMPI v5f6(0x646), v5f5

    Begin block 0x5fa
    prev=[0x57a], succ=[0xc41a]
    =================================
    0x5fb: v5fb(0x5) = CONST 
    0x5fd: v5fd(0x0) = CONST 
    0x5ff: v5ff = CALLER 
    0x600: v600(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x615: v615 = AND v600(0xffffffffffffffffffffffffffffffffffffffff), v5ff
    0x616: v616(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62b: v62b = AND v616(0xffffffffffffffffffffffffffffffffffffffff), v615
    0x62d: MSTORE v5fd(0x0), v62b
    0x62e: v62e(0x20) = CONST 
    0x630: v630(0x20) = ADD v62e(0x20), v5fd(0x0)
    0x633: MSTORE v630(0x20), v5fb(0x5)
    0x634: v634(0x20) = CONST 
    0x636: v636(0x40) = ADD v634(0x20), v630(0x20)
    0x637: v637(0x0) = CONST 
    0x639: v639 = SHA3 v637(0x0), v636(0x40)
    0x63c: SSTORE v639, v56e
    0x63e: v63e(0x0) = CONST 
    0x642: v642(0xc41a) = CONST 
    0x645: JUMP v642(0xc41a)

    Begin block 0xc41a
    prev=[0x5fa], succ=[]
    =================================
    0xc41d: RETURNPRIVATE v52barg0, v63e(0x0)

    Begin block 0x646
    prev=[0x57a], succ=[0xd933]
    =================================
    0x2ba4: v2ba4(0xd933) = CONST 
    0x2bc4: JUMP v2ba4(0xd933)

    Begin block 0xd933
    prev=[0x646], succ=[0x10958]
    =================================
    0xd934: vd934(0x1) = CONST 
    0x10890: v10890(0x10958) = CONST 
    0x108b0: JUMP v10890(0x10958)

    Begin block 0x10958
    prev=[0xd933], succ=[]
    =================================
    0x1095b: RETURNPRIVATE v52barg0, vd934(0x1)

    Begin block 0x947d
    prev=[0x52b], succ=[0x10935]
    =================================
    0x947e: v947e(0x1) = CONST 
    0xc3da: vc3da(0x10935) = CONST 
    0xc3fa: JUMP vc3da(0x10935)

    Begin block 0x10935
    prev=[0x947d], succ=[]
    =================================
    0x10938: RETURNPRIVATE v52barg0, v947e(0x1)

}

function 0x650(v650arg0) private {
    Begin block 0x650
    prev=[], succ=[0x65c]
    =================================
    0x651: v651(0x0) = CONST 
    0x653: v653(0x2) = CONST 
    0x655: v655 = SLOAD v653(0x2)
    0x656: v656(0x1) = CONST 
    0x658: v658 = SLOAD v656(0x1)
    0x659: v659 = ADD v658, v655
    0x3fa4: v3fa4(0x65c) = CONST 
    0x3fc4: JUMP v3fa4(0x65c)

    Begin block 0x65c
    prev=[0x650], succ=[]
    =================================
    0x65e: RETURNPRIVATE v650arg0, v659

}

function bid()() public {
    Begin block 0x9c
    prev=[], succ=[0xa4]
    =================================
    0x9d: v9d(0xa4) = CONST 
    0xa0: va0(0x236) = CONST 
    0xa3: CALLPRIVATE va0(0x236), v9d(0xa4)

    Begin block 0xa4
    prev=[0x9c], succ=[]
    =================================
    0xa5: STOP 

}

function auctionEnd()() public {
    Begin block 0xa6
    prev=[], succ=[0xad, 0xb1]
    =================================
    0xa7: va7 = CALLVALUE 
    0xa8: va8 = ISZERO va7
    0xa9: va9(0xb1) = CONST 
    0xac: JUMPI va9(0xb1), va8

    Begin block 0xad
    prev=[0xa6], succ=[]
    =================================
    0xad: vad(0x0) = CONST 
    0xb0: REVERT vad(0x0), vad(0x0)

    Begin block 0xb1
    prev=[0xa6], succ=[0xb9]
    =================================
    0xb2: vb2(0xb9) = CONST 
    0xb5: vb5(0x3c5) = CONST 
    0xb8: CALLPRIVATE vb5(0x3c5), vb2(0xb9)

    Begin block 0xb9
    prev=[0xb1], succ=[]
    =================================
    0xba: STOP 

}

function beneficiary()() public {
    Begin block 0xbb
    prev=[], succ=[0xc2, 0xc6]
    =================================
    0xbc: vbc = CALLVALUE 
    0xbd: vbd = ISZERO vbc
    0xbe: vbe(0xc6) = CONST 
    0xc1: JUMPI vbe(0xc6), vbd

    Begin block 0xc2
    prev=[0xbb], succ=[]
    =================================
    0xc2: vc2(0x0) = CONST 
    0xc5: REVERT vc2(0x0), vc2(0x0)

    Begin block 0xc6
    prev=[0xbb], succ=[0x506]
    =================================
    0xc7: vc7(0xce) = CONST 
    0xca: vca(0x506) = CONST 
    0xcd: JUMP vca(0x506)

    Begin block 0x506
    prev=[0xc6], succ=[0xce]
    =================================
    0x507: v507(0x0) = CONST 
    0x50b: v50b = SLOAD v507(0x0)
    0x50d: v50d(0x100) = CONST 
    0x510: v510(0x1) = EXP v50d(0x100), v507(0x0)
    0x512: v512 = DIV v50b, v510(0x1)
    0x513: v513(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x528: v528 = AND v513(0xffffffffffffffffffffffffffffffffffffffff), v512
    0x52a: JUMP vc7(0xce)

    Begin block 0xce
    prev=[0x506], succ=[]
    =================================
    0xcf: vcf(0x40) = CONST 
    0xd1: vd1 = MLOAD vcf(0x40)
    0xd4: vd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9: ve9 = AND vd4(0xffffffffffffffffffffffffffffffffffffffff), v528
    0xea: vea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff: vff = AND vea(0xffffffffffffffffffffffffffffffffffffffff), ve9
    0x101: MSTORE vd1, vff
    0x102: v102(0x20) = CONST 
    0x104: v104 = ADD v102(0x20), vd1
    0x108: v108(0x40) = CONST 
    0x10a: v10a = MLOAD v108(0x40)
    0x10d: v10d = SUB v104, v10a
    0x10f: RETURN v10a, v10d

}

