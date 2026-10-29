// ---- Gigahorse recovered facts ----
// Contract: b05_contract_019
// Public functions (5):
//   fallback()  [0x00000000]
//   receiveEther()  [0xa3912ec8]
//   selfDestruct(address)  [0x3f5a0bdd]
//   setEtheraffle(address)  [0x79cb5a2f]
//   upgrade(address)  [0x900f010]
// Storage (2 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x0, bytes 1-20, width 20 bytes (address-sized)   [stor0x0_1_20]
// Access-guarded functions (2):
//   selfDestruct(address) guarded by stor0x0_1_20 [owner/access-guarded]
//   setEtheraffle(address) guarded by stor0x0_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x66c6]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xcc6: vcc6(0x66c6) = CONST 
    0xce6: JUMPI vcc6(0x66c6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3ec6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x900f010) = CONST 
    0x3b: v3b = EQ v34, v35(0x900f010)
    0x16c6: v16c6(0x3ec6) = CONST 
    0x16e6: JUMPI v16c6(0x3ec6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x48c6]
    =================================
    0x41: v41(0x3f5a0bdd) = CONST 
    0x46: v46 = EQ v41(0x3f5a0bdd), v34
    0x20c6: v20c6(0x48c6) = CONST 
    0x20e6: JUMPI v20c6(0x48c6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x52c6]
    =================================
    0x4c: v4c(0x79cb5a2f) = CONST 
    0x51: v51 = EQ v4c(0x79cb5a2f), v34
    0x2ac6: v2ac6(0x52c6) = CONST 
    0x2ae6: JUMPI v2ac6(0x52c6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x5cc6]
    =================================
    0x57: v57(0xa3912ec8) = CONST 
    0x5c: v5c = EQ v57(0xa3912ec8), v34
    0x34c6: v34c6(0x5cc6) = CONST 
    0x34e6: JUMPI v34c6(0x5cc6), v5c

    Begin block 0x61
    prev=[0x56], succ=[]
    =================================
    0x62: STOP 

    Begin block 0x5cc6
    prev=[0x56], succ=[]
    =================================
    0x5ce6: v5ce6(0xc0) = CONST 
    0x5d06: CALLPRIVATE v5ce6(0xc0)

    Begin block 0x52c6
    prev=[0x4b], succ=[]
    =================================
    0x52e6: v52e6(0xa1) = CONST 
    0x5306: CALLPRIVATE v52e6(0xa1)

    Begin block 0x48c6
    prev=[0x40], succ=[]
    =================================
    0x48e6: v48e6(0x82) = CONST 
    0x4906: CALLPRIVATE v48e6(0x82)

    Begin block 0x3ec6
    prev=[0xd], succ=[]
    =================================
    0x3ee6: v3ee6(0x63) = CONST 
    0x3f06: CALLPRIVATE v3ee6(0x63)

    Begin block 0x66c6
    prev=[0x0], succ=[]
    =================================
    0x66e6: v66e6(0x5ce) = CONST 
    0x6706: CALLPRIVATE v66e6(0x5ce)

}

function fallback()() public {
    Begin block 0x5ce
    prev=[], succ=[]
    =================================
    0x5cf: STOP 

}

function upgrade(address)() public {
    Begin block 0x63
    prev=[], succ=[0x6a, 0x6e]
    =================================
    0x64: v64 = CALLVALUE 
    0x65: v65 = ISZERO v64
    0x66: v66(0x6e) = CONST 
    0x69: JUMPI v66(0x6e), v65

    Begin block 0x6a
    prev=[0x63], succ=[]
    =================================
    0x6a: v6a(0x0) = CONST 
    0x6d: REVERT v6a(0x0), v6a(0x0)

    Begin block 0x6e
    prev=[0x63], succ=[0x5ef]
    =================================
    0x6f: v6f(0x5ef) = CONST 
    0x72: v72(0x1) = CONST 
    0x74: v74(0xa0) = CONST 
    0x76: v76(0x2) = CONST 
    0x78: v78(0x10000000000000000000000000000000000000000) = EXP v76(0x2), v74(0xa0)
    0x79: v79(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78(0x10000000000000000000000000000000000000000), v72(0x1)
    0x7a: v7a(0x4) = CONST 
    0x7c: v7c = CALLDATALOAD v7a(0x4)
    0x7d: v7d = AND v7c, v79(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e: v7e(0xc8) = CONST 
    0x81: CALLPRIVATE v7e(0xc8), v7d, v6f(0x5ef)

    Begin block 0x5ef
    prev=[0x6e], succ=[]
    =================================
    0x5f0: STOP 

}

function selfDestruct(address)() public {
    Begin block 0x82
    prev=[], succ=[0x89, 0x8d]
    =================================
    0x83: v83 = CALLVALUE 
    0x84: v84 = ISZERO v83
    0x85: v85(0x8d) = CONST 
    0x88: JUMPI v85(0x8d), v84

    Begin block 0x89
    prev=[0x82], succ=[]
    =================================
    0x89: v89(0x0) = CONST 
    0x8c: REVERT v89(0x0), v89(0x0)

    Begin block 0x8d
    prev=[0x82], succ=[0x1cc]
    =================================
    0x8e: v8e(0x610) = CONST 
    0x91: v91(0x1) = CONST 
    0x93: v93(0xa0) = CONST 
    0x95: v95(0x2) = CONST 
    0x97: v97(0x10000000000000000000000000000000000000000) = EXP v95(0x2), v93(0xa0)
    0x98: v98(0xffffffffffffffffffffffffffffffffffffffff) = SUB v97(0x10000000000000000000000000000000000000000), v91(0x1)
    0x99: v99(0x4) = CONST 
    0x9b: v9b = CALLDATALOAD v99(0x4)
    0x9c: v9c = AND v9b, v98(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d: v9d(0x1cc) = CONST 
    0xa0: JUMP v9d(0x1cc)

    Begin block 0x1cc
    prev=[0x8d], succ=[0x1e8, 0x1ec]
    =================================
    0x1cd: v1cd(0x0) = CONST 
    0x1cf: v1cf = SLOAD v1cd(0x0)
    0x1d0: v1d0 = CALLER 
    0x1d1: v1d1(0x1) = CONST 
    0x1d3: v1d3(0xa0) = CONST 
    0x1d5: v1d5(0x2) = CONST 
    0x1d7: v1d7(0x10000000000000000000000000000000000000000) = EXP v1d5(0x2), v1d3(0xa0)
    0x1d8: v1d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d7(0x10000000000000000000000000000000000000000), v1d1(0x1)
    0x1db: v1db = AND v1d8(0xffffffffffffffffffffffffffffffffffffffff), v1d0
    0x1dc: v1dc(0x100) = CONST 
    0x1e1: v1e1 = DIV v1cf, v1dc(0x100)
    0x1e2: v1e2 = AND v1e1, v1d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e3: v1e3 = EQ v1e2, v1db
    0x1e4: v1e4(0x1ec) = CONST 
    0x1e7: JUMPI v1e4(0x1ec), v1e3

    Begin block 0x1e8
    prev=[0x1cc], succ=[]
    =================================
    0x1e8: v1e8(0x0) = CONST 
    0x1eb: REVERT v1e8(0x0), v1e8(0x0)

    Begin block 0x1ec
    prev=[0x1cc], succ=[0x1f9, 0x1fd]
    =================================
    0x1ed: v1ed(0x0) = CONST 
    0x1ef: v1ef = SLOAD v1ed(0x0)
    0x1f0: v1f0(0xff) = CONST 
    0x1f2: v1f2 = AND v1f0(0xff), v1ef
    0x1f3: v1f3 = ISZERO v1f2
    0x1f4: v1f4 = ISZERO v1f3
    0x1f5: v1f5(0x1fd) = CONST 
    0x1f8: JUMPI v1f5(0x1fd), v1f4

    Begin block 0x1f9
    prev=[0x1ec], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

    Begin block 0x1fd
    prev=[0x1ec], succ=[]
    =================================
    0x1ff: v1ff(0x1) = CONST 
    0x201: v201(0xa0) = CONST 
    0x203: v203(0x2) = CONST 
    0x205: v205(0x10000000000000000000000000000000000000000) = EXP v203(0x2), v201(0xa0)
    0x206: v206(0xffffffffffffffffffffffffffffffffffffffff) = SUB v205(0x10000000000000000000000000000000000000000), v1ff(0x1)
    0x207: v207 = AND v206(0xffffffffffffffffffffffffffffffffffffffff), v9c
    0x208: SELFDESTRUCT v207

}

function setEtheraffle(address)() public {
    Begin block 0xa1
    prev=[], succ=[0xa8, 0xac]
    =================================
    0xa2: va2 = CALLVALUE 
    0xa3: va3 = ISZERO va2
    0xa4: va4(0xac) = CONST 
    0xa7: JUMPI va4(0xac), va3

    Begin block 0xa8
    prev=[0xa1], succ=[]
    =================================
    0xa8: va8(0x0) = CONST 
    0xab: REVERT va8(0x0), va8(0x0)

    Begin block 0xac
    prev=[0xa1], succ=[0x209]
    =================================
    0xad: vad(0x631) = CONST 
    0xb0: vb0(0x1) = CONST 
    0xb2: vb2(0xa0) = CONST 
    0xb4: vb4(0x2) = CONST 
    0xb6: vb6(0x10000000000000000000000000000000000000000) = EXP vb4(0x2), vb2(0xa0)
    0xb7: vb7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb6(0x10000000000000000000000000000000000000000), vb0(0x1)
    0xb8: vb8(0x4) = CONST 
    0xba: vba = CALLDATALOAD vb8(0x4)
    0xbb: vbb = AND vba, vb7(0xffffffffffffffffffffffffffffffffffffffff)
    0xbc: vbc(0x209) = CONST 
    0xbf: JUMP vbc(0x209)

    Begin block 0x209
    prev=[0xac], succ=[0x225, 0x229]
    =================================
    0x20a: v20a(0x0) = CONST 
    0x20c: v20c = SLOAD v20a(0x0)
    0x20d: v20d = CALLER 
    0x20e: v20e(0x1) = CONST 
    0x210: v210(0xa0) = CONST 
    0x212: v212(0x2) = CONST 
    0x214: v214(0x10000000000000000000000000000000000000000) = EXP v212(0x2), v210(0xa0)
    0x215: v215(0xffffffffffffffffffffffffffffffffffffffff) = SUB v214(0x10000000000000000000000000000000000000000), v20e(0x1)
    0x218: v218 = AND v215(0xffffffffffffffffffffffffffffffffffffffff), v20d
    0x219: v219(0x100) = CONST 
    0x21e: v21e = DIV v20c, v219(0x100)
    0x21f: v21f = AND v21e, v215(0xffffffffffffffffffffffffffffffffffffffff)
    0x220: v220 = EQ v21f, v218
    0x221: v221(0x229) = CONST 
    0x224: JUMPI v221(0x229), v220

    Begin block 0x225
    prev=[0x209], succ=[]
    =================================
    0x225: v225(0x0) = CONST 
    0x228: REVERT v225(0x0), v225(0x0)

    Begin block 0x229
    prev=[0x209], succ=[0x631]
    =================================
    0x22a: v22a(0x0) = CONST 
    0x22d: v22d = SLOAD v22a(0x0)
    0x22e: v22e(0x1) = CONST 
    0x230: v230(0xa0) = CONST 
    0x232: v232(0x2) = CONST 
    0x234: v234(0x10000000000000000000000000000000000000000) = EXP v232(0x2), v230(0xa0)
    0x235: v235(0xffffffffffffffffffffffffffffffffffffffff) = SUB v234(0x10000000000000000000000000000000000000000), v22e(0x1)
    0x238: v238 = AND vbb, v235(0xffffffffffffffffffffffffffffffffffffffff)
    0x239: v239(0x100) = CONST 
    0x23c: v23c = MUL v239(0x100), v238
    0x23d: v23d(0xffffffffffffffffffffffffffffffffffffffff00) = CONST 
    0x253: v253(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v23d(0xffffffffffffffffffffffffffffffffffffffff00)
    0x256: v256 = AND v22d, v253(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff)
    0x25a: v25a = OR v256, v23c
    0x25c: SSTORE v22a(0x0), v25a
    0x25d: JUMP vad(0x631)

    Begin block 0x631
    prev=[0x229], succ=[]
    =================================
    0x632: STOP 

}

function receiveEther()() public {
    Begin block 0xc0
    prev=[], succ=[0x25e]
    =================================
    0xc1: vc1(0x652) = CONST 
    0xc4: vc4(0x25e) = CONST 
    0xc7: JUMP vc4(0x25e)

    Begin block 0x25e
    prev=[0xc0], succ=[0x652]
    =================================
    0x25f: v25f(0x606bd383d36fb6a21cc52432fedf43ae990ef5625eb266d0ddf50cc9cc114c7a) = CONST 
    0x280: v280 = CALLER 
    0x281: v281 = CALLVALUE 
    0x282: v282 = TIMESTAMP 
    0x283: v283(0x40) = CONST 
    0x285: v285 = MLOAD v283(0x40)
    0x288: v288(0x1) = CONST 
    0x28a: v28a(0xa0) = CONST 
    0x28c: v28c(0x2) = CONST 
    0x28e: v28e(0x10000000000000000000000000000000000000000) = EXP v28c(0x2), v28a(0xa0)
    0x28f: v28f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28e(0x10000000000000000000000000000000000000000), v288(0x1)
    0x290: v290 = AND v28f(0xffffffffffffffffffffffffffffffffffffffff), v280
    0x291: v291(0x1) = CONST 
    0x293: v293(0xa0) = CONST 
    0x295: v295(0x2) = CONST 
    0x297: v297(0x10000000000000000000000000000000000000000) = EXP v295(0x2), v293(0xa0)
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = SUB v297(0x10000000000000000000000000000000000000000), v291(0x1)
    0x299: v299 = AND v298(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x29b: MSTORE v285, v299
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e = ADD v29c(0x20), v285
    0x2a1: MSTORE v29e, v281
    0x2a2: v2a2(0x20) = CONST 
    0x2a4: v2a4 = ADD v2a2(0x20), v29e
    0x2a7: MSTORE v2a4, v282
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v2a4
    0x2b0: v2b0(0x40) = CONST 
    0x2b2: v2b2 = MLOAD v2b0(0x40)
    0x2b5: v2b5 = SUB v2aa, v2b2
    0x2b7: LOG1 v2b2, v2b5, v25f(0x606bd383d36fb6a21cc52432fedf43ae990ef5625eb266d0ddf50cc9cc114c7a)
    0x2b8: JUMP vc1(0x652)

    Begin block 0x652
    prev=[0x25e], succ=[]
    =================================
    0x653: STOP 

}

function 0xc8(vc8arg0, vc8arg1) private {
    Begin block 0xc8
    prev=[], succ=[0xe4, 0xe8]
    =================================
    0xc9: vc9(0x0) = CONST 
    0xcb: vcb = SLOAD vc9(0x0)
    0xcc: vcc = CALLER 
    0xcd: vcd(0x1) = CONST 
    0xcf: vcf(0xa0) = CONST 
    0xd1: vd1(0x2) = CONST 
    0xd3: vd3(0x10000000000000000000000000000000000000000) = EXP vd1(0x2), vcf(0xa0)
    0xd4: vd4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd3(0x10000000000000000000000000000000000000000), vcd(0x1)
    0xd7: vd7 = AND vd4(0xffffffffffffffffffffffffffffffffffffffff), vcc
    0xd8: vd8(0x100) = CONST 
    0xdd: vdd = DIV vcb, vd8(0x100)
    0xde: vde = AND vdd, vd4(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf: vdf = EQ vde, vd7
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0xc8], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0xc8], succ=[0x1b4, 0x1b8]
    =================================
    0xe9: ve9(0x0) = CONST 
    0xec: vec = SLOAD ve9(0x0)
    0xed: ved(0xff) = CONST 
    0xef: vef(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT ved(0xff)
    0xf0: vf0 = AND vef(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vec
    0xf1: vf1(0x1) = CONST 
    0xf3: vf3 = OR vf1(0x1), vf0
    0xf5: SSTORE ve9(0x0), vf3
    0xf6: vf6(0xaab9bba4fcd15de155f5c12ace41cb1b506009169b2ca88c26fa17282a6a2866) = CONST 
    0x118: v118(0x1) = CONST 
    0x11a: v11a(0xa0) = CONST 
    0x11c: v11c(0x2) = CONST 
    0x11e: v11e(0x10000000000000000000000000000000000000000) = EXP v11c(0x2), v11a(0xa0)
    0x11f: v11f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11e(0x10000000000000000000000000000000000000000), v118(0x1)
    0x120: v120 = ADDRESS 
    0x121: v121 = AND v120, v11f(0xffffffffffffffffffffffffffffffffffffffff)
    0x122: v122 = BALANCE v121
    0x123: v123 = TIMESTAMP 
    0x124: v124(0x40) = CONST 
    0x126: v126 = MLOAD v124(0x40)
    0x129: v129(0x1) = CONST 
    0x12b: v12b(0xa0) = CONST 
    0x12d: v12d(0x2) = CONST 
    0x12f: v12f(0x10000000000000000000000000000000000000000) = EXP v12d(0x2), v12b(0xa0)
    0x130: v130(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f(0x10000000000000000000000000000000000000000), v129(0x1)
    0x131: v131 = AND v130(0xffffffffffffffffffffffffffffffffffffffff), vc8arg0
    0x132: v132(0x1) = CONST 
    0x134: v134(0xa0) = CONST 
    0x136: v136(0x2) = CONST 
    0x138: v138(0x10000000000000000000000000000000000000000) = EXP v136(0x2), v134(0xa0)
    0x139: v139(0xffffffffffffffffffffffffffffffffffffffff) = SUB v138(0x10000000000000000000000000000000000000000), v132(0x1)
    0x13a: v13a = AND v139(0xffffffffffffffffffffffffffffffffffffffff), v131
    0x13c: MSTORE v126, v13a
    0x13d: v13d(0x20) = CONST 
    0x13f: v13f = ADD v13d(0x20), v126
    0x142: MSTORE v13f, v122
    0x143: v143(0x20) = CONST 
    0x145: v145 = ADD v143(0x20), v13f
    0x148: MSTORE v145, v123
    0x149: v149(0x20) = CONST 
    0x14b: v14b = ADD v149(0x20), v145
    0x151: v151(0x40) = CONST 
    0x153: v153 = MLOAD v151(0x40)
    0x156: v156 = SUB v14b, v153
    0x158: LOG1 v153, v156, vf6(0xaab9bba4fcd15de155f5c12ace41cb1b506009169b2ca88c26fa17282a6a2866)
    0x15a: v15a(0x1) = CONST 
    0x15c: v15c(0xa0) = CONST 
    0x15e: v15e(0x2) = CONST 
    0x160: v160(0x10000000000000000000000000000000000000000) = EXP v15e(0x2), v15c(0xa0)
    0x161: v161(0xffffffffffffffffffffffffffffffffffffffff) = SUB v160(0x10000000000000000000000000000000000000000), v15a(0x1)
    0x162: v162 = AND v161(0xffffffffffffffffffffffffffffffffffffffff), vc8arg0
    0x163: v163(0xa3912ec8) = CONST 
    0x168: v168 = ADDRESS 
    0x169: v169(0x1) = CONST 
    0x16b: v16b(0xa0) = CONST 
    0x16d: v16d(0x2) = CONST 
    0x16f: v16f(0x10000000000000000000000000000000000000000) = EXP v16d(0x2), v16b(0xa0)
    0x170: v170(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f(0x10000000000000000000000000000000000000000), v169(0x1)
    0x171: v171 = AND v170(0xffffffffffffffffffffffffffffffffffffffff), v168
    0x172: v172 = BALANCE v171
    0x173: v173(0x40) = CONST 
    0x175: v175 = MLOAD v173(0x40)
    0x177: v177(0xffffffff) = CONST 
    0x17c: v17c(0xa3912ec8) = AND v177(0xffffffff), v163(0xa3912ec8)
    0x17d: v17d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x19b: v19b(0xa3912ec800000000000000000000000000000000000000000000000000000000) = MUL v17d(0x100000000000000000000000000000000000000000000000000000000), v17c(0xa3912ec8)
    0x19d: MSTORE v175, v19b(0xa3912ec800000000000000000000000000000000000000000000000000000000)
    0x19e: v19e(0x4) = CONST 
    0x1a0: v1a0 = ADD v19e(0x4), v175
    0x1a1: v1a1(0x0) = CONST 
    0x1a3: v1a3(0x40) = CONST 
    0x1a5: v1a5 = MLOAD v1a3(0x40)
    0x1a8: v1a8 = SUB v1a0, v1a5
    0x1ad: v1ad = EXTCODESIZE v162
    0x1ae: v1ae = ISZERO v1ad
    0x1af: v1af = ISZERO v1ae
    0x1b0: v1b0(0x1b8) = CONST 
    0x1b3: JUMPI v1b0(0x1b8), v1af

    Begin block 0x1b4
    prev=[0xe8], succ=[]
    =================================
    0x1b4: v1b4(0x0) = CONST 
    0x1b7: REVERT v1b4(0x0), v1b4(0x0)

    Begin block 0x1b8
    prev=[0xe8], succ=[0x1c1, 0x1c5]
    =================================
    0x1b9: v1b9 = GAS 
    0x1ba: v1ba = CALL v1b9, v162, v172, v1a5, v1a8, v1a5, v1a1(0x0)
    0x1bb: v1bb = ISZERO v1ba
    0x1bc: v1bc = ISZERO v1bb
    0x1bd: v1bd(0x1c5) = CONST 
    0x1c0: JUMPI v1bd(0x1c5), v1bc

    Begin block 0x1c1
    prev=[0x1b8], succ=[]
    =================================
    0x1c1: v1c1(0x0) = CONST 
    0x1c4: REVERT v1c1(0x0), v1c1(0x0)

    Begin block 0x1c5
    prev=[0x1b8], succ=[]
    =================================
    0x1cb: RETURNPRIVATE vc8arg1

}

