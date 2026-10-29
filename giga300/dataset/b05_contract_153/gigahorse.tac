// ---- Gigahorse recovered facts ----
// Contract: b05_contract_153
// Public functions (2):
//   fallback()  [0x00000000]
//   investorInfo(address)  [0xdbcbaca4]
// Storage (4 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
//   fallback() guarded by 0x1
//   fallback() guarded by 0x3
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8818]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x7418: v7418(0x8818) = CONST 
    0x7438: JUMPI v7418(0x8818), v8

    Begin block 0xd
    prev=[0x0], succ=[0x9218, 0x8818]
    =================================
    0xd: vd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2b: v2b(0x0) = CONST 
    0x2d: v2d = CALLDATALOAD v2b(0x0)
    0x2e: v2e = DIV v2d, vd(0x100000000000000000000000000000000000000000000000000000000)
    0x2f: v2f(0xdbcbaca4) = CONST 
    0x35: v35 = EQ v2e, v2f(0xdbcbaca4)
    0x7e18: v7e18(0x9218) = CONST 
    0x7e38: JUMPI v7e18(0x9218), v35

    Begin block 0x9218
    prev=[0xd], succ=[]
    =================================
    0x9238: v9238(0x28a) = CONST 
    0x9258: CALLPRIVATE v9238(0x28a)

    Begin block 0x8818
    prev=[0x0, 0xd], succ=[]
    =================================
    0x8838: v8838(0x3a) = CONST 
    0x8858: CALLPRIVATE v8838(0x3a)

}

function investorInfo(address)() public {
    Begin block 0x28a
    prev=[], succ=[0x292, 0x296]
    =================================
    0x28b: v28b = CALLVALUE 
    0x28d: v28d = ISZERO v28b
    0x28e: v28e(0x296) = CONST 
    0x291: JUMPI v28e(0x296), v28d

    Begin block 0x292
    prev=[0x28a], succ=[]
    =================================
    0x292: v292(0x0) = CONST 
    0x295: REVERT v292(0x0), v292(0x0)

    Begin block 0x296
    prev=[0x28a], succ=[0x2a9, 0x2ad]
    =================================
    0x298: v298(0x2ca) = CONST 
    0x29b: v29b(0x4) = CONST 
    0x29e: v29e = CALLDATASIZE 
    0x29f: v29f = SUB v29e, v29b(0x4)
    0x2a0: v2a0(0x20) = CONST 
    0x2a3: v2a3 = LT v29f, v2a0(0x20)
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x296], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x296], succ=[0x2fc]
    =================================
    0x2af: v2af = CALLDATALOAD v29b(0x4)
    0x2b0: v2b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c5: v2c5 = AND v2b0(0xffffffffffffffffffffffffffffffffffffffff), v2af
    0x2c6: v2c6(0x2fc) = CONST 
    0x2c9: JUMP v2c6(0x2fc)

    Begin block 0x2fc
    prev=[0x2ad], succ=[0x36e, 0x375]
    =================================
    0x2fd: v2fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x313: v313 = AND v2c5, v2fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x314: v314(0x0) = CONST 
    0x318: MSTORE v314(0x0), v313
    0x319: v319(0x20) = CONST 
    0x31d: MSTORE v319(0x20), v314(0x0)
    0x31e: v31e(0x40) = CONST 
    0x322: v322 = SHA3 v314(0x0), v31e(0x40)
    0x323: v323 = SLOAD v322
    0x324: v324(0x3) = CONST 
    0x327: MSTORE v319(0x20), v324(0x3)
    0x32a: v32a = SHA3 v314(0x0), v31e(0x40)
    0x32b: v32b = SLOAD v32a
    0x32c: v32c(0x2) = CONST 
    0x330: MSTORE v319(0x20), v32c(0x2)
    0x333: v333 = SHA3 v314(0x0), v31e(0x40)
    0x334: v334 = SLOAD v333
    0x335: v335(0x1) = CONST 
    0x339: MSTORE v319(0x20), v335(0x1)
    0x33c: v33c = SHA3 v314(0x0), v31e(0x40)
    0x33d: v33d = SLOAD v33c
    0x33e: v33e(0x3b9aca00) = CONST 
    0x345: v345 = DIV v323, v33e(0x3b9aca00)
    0x34a: v34a = MUL v323, v32c(0x2)
    0x34e: v34e = SUB v34a, v32b
    0x351: v351 = DIV v34e, v33e(0x3b9aca00)
    0x356: v356 = DIV v334, v33e(0x3b9aca00)
    0x35b: v35b(0x4) = CONST 
    0x35d: v35d = NUMBER 
    0x361: v361 = SUB v35d, v33d
    0x362: v362 = DIV v361, v35b(0x4)
    0x363: v363(0x5a0) = CONST 
    0x366: v366 = SUB v363(0x5a0), v362
    0x369: v369 = LT v366, v314(0x0)
    0x36a: v36a(0x375) = CONST 
    0x36d: JUMPI v36a(0x375), v369

    Begin block 0x36e
    prev=[0x2fc], succ=[0x37a]
    =================================
    0x371: v371(0x37a) = CONST 
    0x374: JUMP v371(0x37a)

    Begin block 0x37a
    prev=[0x36e, 0x375], succ=[0x2ca]
    =================================
    0x37b: v37b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x391: v391 = AND v2c5, v37b(0xffffffffffffffffffffffffffffffffffffffff)
    0x392: v392(0x0) = CONST 
    0x396: MSTORE v392(0x0), v391
    0x397: v397(0x3) = CONST 
    0x399: v399(0x20) = CONST 
    0x39b: MSTORE v399(0x20), v397(0x3)
    0x39c: v39c(0x40) = CONST 
    0x39f: v39f = SHA3 v392(0x0), v39c(0x40)
    0x3a0: v3a0 = SLOAD v39f
    0x3a1: v3a1(0x3b9aca00) = CONST 
    0x3a7: v3a7 = DIV v3a0, v3a1(0x3b9aca00)
    0x3b2: JUMP v298(0x2ca)

    Begin block 0x2ca
    prev=[0x37a], succ=[]
    =================================
    0x2ca_0x1: v2ca_1 = PHI v366, v376(0x0)
    0x2cb: v2cb(0x40) = CONST 
    0x2ce: v2ce = MLOAD v2cb(0x40)
    0x2d1: MSTORE v2ce, v345
    0x2d2: v2d2(0x20) = CONST 
    0x2d5: v2d5 = ADD v2ce, v2d2(0x20)
    0x2d9: MSTORE v2d5, v351
    0x2dc: v2dc = ADD v2cb(0x40), v2ce
    0x2e0: MSTORE v2dc, v356
    0x2e1: v2e1(0x60) = CONST 
    0x2e4: v2e4 = ADD v2ce, v2e1(0x60)
    0x2e5: MSTORE v2e4, v2ca_1
    0x2e6: v2e6(0x80) = CONST 
    0x2e9: v2e9 = ADD v2ce, v2e6(0x80)
    0x2ea: MSTORE v2e9, v3a7
    0x2eb: v2eb = MLOAD v2cb(0x40)
    0x2ef: v2ef = SUB v2ce, v2eb
    0x2f0: v2f0(0xa0) = CONST 
    0x2f2: v2f2 = ADD v2f0(0xa0), v2ef
    0x2f4: RETURN v2eb, v2f2

    Begin block 0x375
    prev=[0x2fc], succ=[0x37a]
    =================================
    0x376: v376(0x0) = CONST 
    0x39dc: v39dc(0x37a) = CONST 
    0x39fc: JUMP v39dc(0x37a)

}

function fallback()() public {
    Begin block 0x3a
    prev=[], succ=[0x44, 0x1e4]
    =================================
    0x3b: v3b(0x3e8) = CONST 
    0x3e: v3e = CALLVALUE 
    0x3f: v3f = LT v3e, v3b(0x3e8)
    0x40: v40(0x1e4) = CONST 
    0x43: JUMPI v40(0x1e4), v3f

    Begin block 0x44
    prev=[0x3a], succ=[0x7d, 0x86]
    =================================
    0x44: v44(0x40) = CONST 
    0x46: v46 = MLOAD v44(0x40)
    0x47: v47(0x27fe767c1da8a69731c64f15d6ee98ee8af62e72) = CONST 
    0x5d: v5d(0xa) = CONST 
    0x5f: v5f = CALLVALUE 
    0x60: v60 = DIV v5f, v5d(0xa)
    0x62: v62 = ISZERO v60
    0x63: v63(0x8fc) = CONST 
    0x66: v66 = MUL v63(0x8fc), v62
    0x68: v68(0x0) = CONST 
    0x70: v70 = CALL v66, v47(0x27fe767c1da8a69731c64f15d6ee98ee8af62e72), v60, v46, v68(0x0), v46, v68(0x0)
    0x76: v76 = ISZERO v70
    0x78: v78 = ISZERO v76
    0x79: v79(0x86) = CONST 
    0x7c: JUMPI v79(0x86), v78

    Begin block 0x7d
    prev=[0x44], succ=[]
    =================================
    0x7d: v7d = RETURNDATASIZE 
    0x7e: v7e(0x0) = CONST 
    0x81: RETURNDATACOPY v7e(0x0), v7e(0x0), v7d
    0x82: v82 = RETURNDATASIZE 
    0x83: v83(0x0) = CONST 
    0x85: REVERT v83(0x0), v82

    Begin block 0x86
    prev=[0x44], succ=[0x9e, 0xb0]
    =================================
    0x88: v88 = CALLER 
    0x89: v89(0x0) = CONST 
    0x8d: MSTORE v89(0x0), v88
    0x8e: v8e(0x20) = CONST 
    0x92: MSTORE v8e(0x20), v89(0x0)
    0x93: v93(0x40) = CONST 
    0x96: v96 = SHA3 v89(0x0), v93(0x40)
    0x97: v97 = SLOAD v96
    0x98: v98 = ISZERO v97
    0x99: v99 = ISZERO v98
    0x9a: v9a(0xb0) = CONST 
    0x9d: JUMPI v9a(0xb0), v99

    Begin block 0x9e
    prev=[0x86], succ=[0xb0]
    =================================
    0x9e: v9e = CALLER 
    0x9f: v9f(0x0) = CONST 
    0xa3: MSTORE v9f(0x0), v9e
    0xa4: va4(0x1) = CONST 
    0xa6: va6(0x20) = CONST 
    0xa8: MSTORE va6(0x20), va4(0x1)
    0xa9: va9(0x40) = CONST 
    0xac: vac = SHA3 v9f(0x0), va9(0x40)
    0xad: vad = NUMBER 
    0xaf: SSTORE vac, vad
    0x7dc: v7dc(0xb0) = CONST 
    0x7fc: JUMP v7dc(0xb0)

    Begin block 0xb0
    prev=[0x86, 0x9e], succ=[0x2f5]
    =================================
    0xb1: vb1 = CALLER 
    0xb2: vb2(0x0) = CONST 
    0xb6: MSTORE vb2(0x0), vb1
    0xb7: vb7(0x20) = CONST 
    0xbb: MSTORE vb7(0x20), vb2(0x0)
    0xbc: vbc(0x40) = CONST 
    0xc0: vc0 = SHA3 vb2(0x0), vbc(0x40)
    0xc2: vc2 = SLOAD vc0
    0xc3: vc3 = CALLVALUE 
    0xc4: vc4 = ADD vc3, vc2
    0xc6: SSTORE vc0, vc4
    0xc8: vc8 = MLOAD vbc(0x40)
    0xc9: vc9 = CALLDATASIZE 
    0xca: vca(0x1f) = CONST 
    0xcd: vcd = ADD vc9, vca(0x1f)
    0xd0: vd0 = DIV vcd, vb7(0x20)
    0xd2: vd2 = MUL vb7(0x20), vd0
    0xd4: vd4 = ADD vc8, vd2
    0xd6: vd6 = ADD vb7(0x20), vd4
    0xd9: MSTORE vbc(0x40), vd6
    0xdc: MSTORE vc8, vc9
    0xdd: vdd(0x100) = CONST 
    0xe8: ve8 = ADD vc8, vb7(0x20)
    0xee: CALLDATACOPY ve8, vb2(0x0), vc9
    0xef: vef(0x0) = CONST 
    0xf2: vf2 = ADD ve8, vc9
    0xf6: MSTORE vf2, vef(0x0)
    0xf8: vf8(0x2f5) = CONST 
    0xff: JUMP vf8(0x2f5)

    Begin block 0x2f5
    prev=[0xb0], succ=[0x100]
    =================================
    0x2f6: v2f6(0x14) = CONST 
    0x2f8: v2f8 = ADD v2f6(0x14), vc8
    0x2f9: v2f9 = MLOAD v2f8
    0x2fb: JUMP vdd(0x100)

    Begin block 0x100
    prev=[0x2f5], succ=[0x132, 0x14d]
    =================================
    0x101: v101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117: v117 = AND v2f9, v101(0xffffffffffffffffffffffffffffffffffffffff)
    0x118: v118(0x0) = CONST 
    0x11c: MSTORE v118(0x0), v117
    0x11d: v11d(0x20) = CONST 
    0x121: MSTORE v11d(0x20), v118(0x0)
    0x122: v122(0x40) = CONST 
    0x125: v125 = SHA3 v118(0x0), v122(0x40)
    0x126: v126 = SLOAD v125
    0x12a: v12a = ISZERO v126
    0x12c: v12c = ISZERO v12a
    0x12e: v12e(0x14d) = CONST 
    0x131: JUMPI v12e(0x14d), v12a

    Begin block 0x132
    prev=[0x100], succ=[0x14d]
    =================================
    0x133: v133(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x149: v149 = AND v2f9, v133(0xffffffffffffffffffffffffffffffffffffffff)
    0x14a: v14a = CALLER 
    0x14b: v14b = EQ v14a, v149
    0x14c: v14c = ISZERO v14b
    0x11dc: v11dc(0x14d) = CONST 
    0x11fc: JUMP v11dc(0x14d)

    Begin block 0x14d
    prev=[0x100, 0x132], succ=[0x153, 0x1ad]
    =================================
    0x14d_0x0: v14d_0 = PHI v12c, v14c
    0x14e: v14e = ISZERO v14d_0
    0x14f: v14f(0x1ad) = CONST 
    0x152: JUMPI v14f(0x1ad), v14e

    Begin block 0x153
    prev=[0x14d], succ=[0x1ad]
    =================================
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169: v169 = AND v2f9, v153(0xffffffffffffffffffffffffffffffffffffffff)
    0x16a: v16a(0x0) = CONST 
    0x16e: MSTORE v16a(0x0), v169
    0x16f: v16f(0x20) = CONST 
    0x173: MSTORE v16f(0x20), v16a(0x0)
    0x174: v174(0x40) = CONST 
    0x178: v178 = SHA3 v16a(0x0), v174(0x40)
    0x17a: v17a = SLOAD v178
    0x17b: v17b(0x14) = CONST 
    0x17d: v17d = CALLVALUE 
    0x180: v180 = DIV v17d, v17b(0x14)
    0x183: v183 = ADD v180, v17a
    0x186: SSTORE v178, v183
    0x187: v187(0x2) = CONST 
    0x18a: MSTORE v16f(0x20), v187(0x2)
    0x18d: v18d = SHA3 v16a(0x0), v174(0x40)
    0x18f: v18f = SLOAD v18d
    0x190: v190(0x190) = CONST 
    0x195: v195 = DIV v17d, v190(0x190)
    0x198: v198 = ADD v18f, v195
    0x19b: SSTORE v18d, v198
    0x19c: v19c = CALLER 
    0x19e: MSTORE v16a(0x0), v19c
    0x1a2: MSTORE v16f(0x20), v16a(0x0)
    0x1a5: v1a5 = SHA3 v16a(0x0), v174(0x40)
    0x1a7: v1a7 = SLOAD v1a5
    0x1aa: v1aa = ADD v180, v1a7
    0x1ac: SSTORE v1a5, v1aa
    0x1bdc: v1bdc(0x1ad) = CONST 
    0x1bfc: JUMP v1bdc(0x1ad)

    Begin block 0x1ad
    prev=[0x14d, 0x153], succ=[0x288]
    =================================
    0x1af: v1af = CALLER 
    0x1b0: v1b0(0x0) = CONST 
    0x1b4: MSTORE v1b0(0x0), v1af
    0x1b5: v1b5(0x3) = CONST 
    0x1b7: v1b7(0x20) = CONST 
    0x1bb: MSTORE v1b7(0x20), v1b5(0x3)
    0x1bc: v1bc(0x40) = CONST 
    0x1c0: v1c0 = SHA3 v1b0(0x0), v1bc(0x40)
    0x1c1: v1c1 = SLOAD v1c0
    0x1c4: MSTORE v1b7(0x20), v1b0(0x0)
    0x1c7: v1c7 = SHA3 v1b0(0x0), v1bc(0x40)
    0x1c8: v1c8 = SLOAD v1c7
    0x1c9: v1c9(0x2) = CONST 
    0x1ce: MSTORE v1b7(0x20), v1c9(0x2)
    0x1d2: v1d2 = SHA3 v1b0(0x0), v1bc(0x40)
    0x1d3: v1d3(0x28) = CONST 
    0x1d8: v1d8 = MUL v1c8, v1c9(0x2)
    0x1dc: v1dc = SUB v1d8, v1c1
    0x1dd: v1dd = DIV v1dc, v1d3(0x28)
    0x1df: SSTORE v1d2, v1dd
    0x1e0: v1e0(0x288) = CONST 
    0x1e3: JUMP v1e0(0x288)

    Begin block 0x288
    prev=[0x224, 0x1ad, 0x285], succ=[]
    =================================
    0x289: STOP 

    Begin block 0x1e4
    prev=[0x3a], succ=[0x20a, 0x224]
    =================================
    0x1e5: v1e5 = CALLER 
    0x1e6: v1e6(0x0) = CONST 
    0x1ea: MSTORE v1e6(0x0), v1e5
    0x1eb: v1eb(0x3) = CONST 
    0x1ed: v1ed(0x20) = CONST 
    0x1f1: MSTORE v1ed(0x20), v1eb(0x3)
    0x1f2: v1f2(0x40) = CONST 
    0x1f6: v1f6 = SHA3 v1e6(0x0), v1f2(0x40)
    0x1f7: v1f7 = SLOAD v1f6
    0x1fb: MSTORE v1ed(0x20), v1e6(0x0)
    0x1fe: v1fe = SHA3 v1e6(0x0), v1f2(0x40)
    0x1ff: v1ff = SLOAD v1fe
    0x200: v200(0x2) = CONST 
    0x202: v202 = MUL v200(0x2), v1ff
    0x203: v203 = GT v202, v1f7
    0x205: v205 = ISZERO v203
    0x206: v206(0x224) = CONST 
    0x209: JUMPI v206(0x224), v205

    Begin block 0x20a
    prev=[0x1e4], succ=[0x224]
    =================================
    0x20b: v20b = CALLER 
    0x20c: v20c(0x0) = CONST 
    0x210: MSTORE v20c(0x0), v20b
    0x211: v211(0x1) = CONST 
    0x213: v213(0x20) = CONST 
    0x215: MSTORE v213(0x20), v211(0x1)
    0x216: v216(0x40) = CONST 
    0x219: v219 = SHA3 v20c(0x0), v216(0x40)
    0x21a: v21a = SLOAD v219
    0x21b: v21b(0x170c) = CONST 
    0x21e: v21e = NUMBER 
    0x222: v222 = SUB v21e, v21a
    0x223: v223 = GT v222, v21b(0x170c)
    0x25dc: v25dc(0x224) = CONST 
    0x25fc: JUMP v25dc(0x224)

    Begin block 0x224
    prev=[0x1e4, 0x20a], succ=[0x22a, 0x288]
    =================================
    0x224_0x0: v224_0 = PHI v203, v223
    0x225: v225 = ISZERO v224_0
    0x226: v226(0x288) = CONST 
    0x229: JUMPI v226(0x288), v225

    Begin block 0x22a
    prev=[0x224], succ=[0x27c, 0x285]
    =================================
    0x22a: v22a = CALLER 
    0x22b: v22b(0x0) = CONST 
    0x22f: MSTORE v22b(0x0), v22a
    0x230: v230(0x2) = CONST 
    0x232: v232(0x20) = CONST 
    0x236: MSTORE v232(0x20), v230(0x2)
    0x237: v237(0x40) = CONST 
    0x23b: v23b = SHA3 v22b(0x0), v237(0x40)
    0x23d: v23d = SLOAD v23b
    0x23e: v23e(0x3) = CONST 
    0x241: MSTORE v232(0x20), v23e(0x3)
    0x244: v244 = SHA3 v22b(0x0), v237(0x40)
    0x246: v246 = SLOAD v244
    0x249: v249 = ADD v23d, v246
    0x24b: SSTORE v244, v249
    0x24c: v24c(0x1) = CONST 
    0x24f: MSTORE v232(0x20), v24c(0x1)
    0x252: v252 = SHA3 v22b(0x0), v237(0x40)
    0x253: v253 = NUMBER 
    0x255: SSTORE v252, v253
    0x259: MSTORE v232(0x20), v230(0x2)
    0x25b: v25b = SLOAD v23b
    0x25d: v25d = MLOAD v237(0x40)
    0x261: v261 = ISZERO v25b
    0x262: v262(0x8fc) = CONST 
    0x265: v265 = MUL v262(0x8fc), v261
    0x26f: v26f = CALL v265, v22a, v25b, v25d, v22b(0x0), v25d, v22b(0x0)
    0x275: v275 = ISZERO v26f
    0x277: v277 = ISZERO v275
    0x278: v278(0x285) = CONST 
    0x27b: JUMPI v278(0x285), v277

    Begin block 0x27c
    prev=[0x22a], succ=[]
    =================================
    0x27c: v27c = RETURNDATASIZE 
    0x27d: v27d(0x0) = CONST 
    0x280: RETURNDATACOPY v27d(0x0), v27d(0x0), v27c
    0x281: v281 = RETURNDATASIZE 
    0x282: v282(0x0) = CONST 
    0x284: REVERT v282(0x0), v281

    Begin block 0x285
    prev=[0x22a], succ=[0x288]
    =================================
    0x2fdc: v2fdc(0x288) = CONST 
    0x2ffc: JUMP v2fdc(0x288)

}

