// ---- Gigahorse recovered facts ----
// Contract: b05_contract_151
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
    prev=[], succ=[0xd, 0x86d4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x72d4: v72d4(0x86d4) = CONST 
    0x72f4: JUMPI v72d4(0x86d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x86d4, 0x90d4]
    =================================
    0xd: vd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2b: v2b(0x0) = CONST 
    0x2d: v2d = CALLDATALOAD v2b(0x0)
    0x2e: v2e = DIV v2d, vd(0x100000000000000000000000000000000000000000000000000000000)
    0x2f: v2f(0xdbcbaca4) = CONST 
    0x35: v35 = EQ v2e, v2f(0xdbcbaca4)
    0x7cd4: v7cd4(0x90d4) = CONST 
    0x7cf4: JUMPI v7cd4(0x90d4), v35

    Begin block 0x86d4
    prev=[0x0, 0xd], succ=[]
    =================================
    0x86f4: v86f4(0x3a) = CONST 
    0x8714: CALLPRIVATE v86f4(0x3a)

    Begin block 0x90d4
    prev=[0xd], succ=[]
    =================================
    0x90f4: v90f4(0x25a) = CONST 
    0x9114: CALLPRIVATE v90f4(0x25a)

}

function investorInfo(address)() public {
    Begin block 0x25a
    prev=[], succ=[0x262, 0x266]
    =================================
    0x25b: v25b = CALLVALUE 
    0x25d: v25d = ISZERO v25b
    0x25e: v25e(0x266) = CONST 
    0x261: JUMPI v25e(0x266), v25d

    Begin block 0x262
    prev=[0x25a], succ=[]
    =================================
    0x262: v262(0x0) = CONST 
    0x265: REVERT v262(0x0), v262(0x0)

    Begin block 0x266
    prev=[0x25a], succ=[0x279, 0x27d]
    =================================
    0x268: v268(0x29a) = CONST 
    0x26b: v26b(0x4) = CONST 
    0x26e: v26e = CALLDATASIZE 
    0x26f: v26f = SUB v26e, v26b(0x4)
    0x270: v270(0x20) = CONST 
    0x273: v273 = LT v26f, v270(0x20)
    0x274: v274 = ISZERO v273
    0x275: v275(0x27d) = CONST 
    0x278: JUMPI v275(0x27d), v274

    Begin block 0x279
    prev=[0x266], succ=[]
    =================================
    0x279: v279(0x0) = CONST 
    0x27c: REVERT v279(0x0), v279(0x0)

    Begin block 0x27d
    prev=[0x266], succ=[0x2cc]
    =================================
    0x27f: v27f = CALLDATALOAD v26b(0x4)
    0x280: v280(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x295: v295 = AND v280(0xffffffffffffffffffffffffffffffffffffffff), v27f
    0x296: v296(0x2cc) = CONST 
    0x299: JUMP v296(0x2cc)

    Begin block 0x2cc
    prev=[0x27d], succ=[0x32c, 0x333]
    =================================
    0x2cd: v2cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e3: v2e3 = AND v295, v2cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e4: v2e4(0x0) = CONST 
    0x2e8: MSTORE v2e4(0x0), v2e3
    0x2e9: v2e9(0x20) = CONST 
    0x2ed: MSTORE v2e9(0x20), v2e4(0x0)
    0x2ee: v2ee(0x40) = CONST 
    0x2f2: v2f2 = SHA3 v2e4(0x0), v2ee(0x40)
    0x2f3: v2f3 = SLOAD v2f2
    0x2f4: v2f4(0x3) = CONST 
    0x2f7: MSTORE v2e9(0x20), v2f4(0x3)
    0x2fa: v2fa = SHA3 v2e4(0x0), v2ee(0x40)
    0x2fb: v2fb = SLOAD v2fa
    0x2fc: v2fc(0x2) = CONST 
    0x300: MSTORE v2e9(0x20), v2fc(0x2)
    0x303: v303 = SHA3 v2e4(0x0), v2ee(0x40)
    0x304: v304 = SLOAD v303
    0x305: v305(0x1) = CONST 
    0x309: MSTORE v2e9(0x20), v305(0x1)
    0x30c: v30c = SHA3 v2e4(0x0), v2ee(0x40)
    0x30d: v30d = SLOAD v30c
    0x312: v312 = MUL v2f3, v2fc(0x2)
    0x313: v313 = SUB v312, v2fb
    0x319: v319(0x4) = CONST 
    0x31b: v31b = NUMBER 
    0x31f: v31f = SUB v31b, v30d
    0x320: v320 = DIV v31f, v319(0x4)
    0x321: v321(0x5a0) = CONST 
    0x324: v324 = SUB v321(0x5a0), v320
    0x327: v327 = LT v324, v2e4(0x0)
    0x328: v328(0x333) = CONST 
    0x32b: JUMPI v328(0x333), v327

    Begin block 0x32c
    prev=[0x2cc], succ=[0x338]
    =================================
    0x32f: v32f(0x338) = CONST 
    0x332: JUMP v32f(0x338)

    Begin block 0x338
    prev=[0x32c, 0x333], succ=[0x29a]
    =================================
    0x33b: v33b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x352: v352 = AND v295, v33b(0xffffffffffffffffffffffffffffffffffffffff)
    0x353: v353(0x0) = CONST 
    0x357: MSTORE v353(0x0), v352
    0x358: v358(0x3) = CONST 
    0x35a: v35a(0x20) = CONST 
    0x35c: MSTORE v35a(0x20), v358(0x3)
    0x35d: v35d(0x40) = CONST 
    0x360: v360 = SHA3 v353(0x0), v35d(0x40)
    0x361: v361 = SLOAD v360
    0x36a: JUMP v268(0x29a)

    Begin block 0x29a
    prev=[0x338], succ=[]
    =================================
    0x29a_0x1: v29a_1 = PHI v324, v334(0x0)
    0x29b: v29b(0x40) = CONST 
    0x29e: v29e = MLOAD v29b(0x40)
    0x2a1: MSTORE v29e, v2f3
    0x2a2: v2a2(0x20) = CONST 
    0x2a5: v2a5 = ADD v29e, v2a2(0x20)
    0x2a9: MSTORE v2a5, v313
    0x2ac: v2ac = ADD v29b(0x40), v29e
    0x2b0: MSTORE v2ac, v304
    0x2b1: v2b1(0x60) = CONST 
    0x2b4: v2b4 = ADD v29e, v2b1(0x60)
    0x2b5: MSTORE v2b4, v29a_1
    0x2b6: v2b6(0x80) = CONST 
    0x2b9: v2b9 = ADD v29e, v2b6(0x80)
    0x2ba: MSTORE v2b9, v361
    0x2bb: v2bb = MLOAD v29b(0x40)
    0x2bf: v2bf = SUB v29e, v2bb
    0x2c0: v2c0(0xa0) = CONST 
    0x2c2: v2c2 = ADD v2c0(0xa0), v2bf
    0x2c4: RETURN v2bb, v2c2

    Begin block 0x333
    prev=[0x2cc], succ=[0x338]
    =================================
    0x334: v334(0x0) = CONST 
    0x393a: v393a(0x338) = CONST 
    0x395a: JUMP v393a(0x338)

}

function fallback()() public {
    Begin block 0x3a
    prev=[], succ=[0x44, 0x1be]
    =================================
    0x3b: v3b(0x3e8) = CONST 
    0x3e: v3e = CALLVALUE 
    0x3f: v3f = LT v3e, v3b(0x3e8)
    0x40: v40(0x1be) = CONST 
    0x43: JUMPI v40(0x1be), v3f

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
    0x73a: v73a(0xb0) = CONST 
    0x75a: JUMP v73a(0xb0)

    Begin block 0xb0
    prev=[0x86, 0x9e], succ=[0x2c5]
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
    0xf8: vf8(0x2c5) = CONST 
    0xff: JUMP vf8(0x2c5)

    Begin block 0x2c5
    prev=[0xb0], succ=[0x100]
    =================================
    0x2c6: v2c6(0x14) = CONST 
    0x2c8: v2c8 = ADD v2c6(0x14), vc8
    0x2c9: v2c9 = MLOAD v2c8
    0x2cb: JUMP vdd(0x100)

    Begin block 0x100
    prev=[0x2c5], succ=[0x132, 0x14d]
    =================================
    0x101: v101(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117: v117 = AND v2c9, v101(0xffffffffffffffffffffffffffffffffffffffff)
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
    0x149: v149 = AND v2c9, v133(0xffffffffffffffffffffffffffffffffffffffff)
    0x14a: v14a = CALLER 
    0x14b: v14b = EQ v14a, v149
    0x14c: v14c = ISZERO v14b
    0x113a: v113a(0x14d) = CONST 
    0x115a: JUMP v113a(0x14d)

    Begin block 0x14d
    prev=[0x100, 0x132], succ=[0x153, 0x181]
    =================================
    0x14d_0x0: v14d_0 = PHI v12c, v14c
    0x14e: v14e = ISZERO v14d_0
    0x14f: v14f(0x181) = CONST 
    0x152: JUMPI v14f(0x181), v14e

    Begin block 0x153
    prev=[0x14d], succ=[0x181]
    =================================
    0x153: v153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169: v169 = AND v2c9, v153(0xffffffffffffffffffffffffffffffffffffffff)
    0x16a: v16a(0x0) = CONST 
    0x16e: MSTORE v16a(0x0), v169
    0x16f: v16f(0x20) = CONST 
    0x173: MSTORE v16f(0x20), v16a(0x0)
    0x174: v174(0x40) = CONST 
    0x177: v177 = SHA3 v16a(0x0), v174(0x40)
    0x179: v179 = SLOAD v177
    0x17a: v17a(0x14) = CONST 
    0x17c: v17c = CALLVALUE 
    0x17d: v17d = DIV v17c, v17a(0x14)
    0x17e: v17e = ADD v17d, v179
    0x180: SSTORE v177, v17e
    0x1b3a: v1b3a(0x181) = CONST 
    0x1b5a: JUMP v1b3a(0x181)

    Begin block 0x181
    prev=[0x14d, 0x153], succ=[0x258]
    =================================
    0x183: v183 = CALLER 
    0x184: v184(0x0) = CONST 
    0x188: MSTORE v184(0x0), v183
    0x189: v189(0x20) = CONST 
    0x18d: MSTORE v189(0x20), v184(0x0)
    0x18e: v18e(0x40) = CONST 
    0x192: v192 = SHA3 v184(0x0), v18e(0x40)
    0x194: v194 = SLOAD v192
    0x195: v195(0x14) = CONST 
    0x197: v197 = CALLVALUE 
    0x198: v198 = DIV v197, v195(0x14)
    0x199: v199 = ADD v198, v194
    0x19d: SSTORE v192, v199
    0x19e: v19e(0x3) = CONST 
    0x1a1: MSTORE v189(0x20), v19e(0x3)
    0x1a4: v1a4 = SHA3 v184(0x0), v18e(0x40)
    0x1a5: v1a5 = SLOAD v1a4
    0x1a6: v1a6(0x2) = CONST 
    0x1ab: MSTORE v189(0x20), v1a6(0x2)
    0x1af: v1af = SHA3 v184(0x0), v18e(0x40)
    0x1b0: v1b0(0x28) = CONST 
    0x1b5: v1b5 = MUL v199, v1a6(0x2)
    0x1b6: v1b6 = SUB v1b5, v1a5
    0x1b7: v1b7 = DIV v1b6, v1b0(0x28)
    0x1b9: SSTORE v1af, v1b7
    0x1ba: v1ba(0x258) = CONST 
    0x1bd: JUMP v1ba(0x258)

    Begin block 0x258
    prev=[0x1fe, 0x181, 0x255], succ=[]
    =================================
    0x259: STOP 

    Begin block 0x1be
    prev=[0x3a], succ=[0x1e4, 0x1fe]
    =================================
    0x1bf: v1bf = CALLER 
    0x1c0: v1c0(0x0) = CONST 
    0x1c4: MSTORE v1c0(0x0), v1bf
    0x1c5: v1c5(0x3) = CONST 
    0x1c7: v1c7(0x20) = CONST 
    0x1cb: MSTORE v1c7(0x20), v1c5(0x3)
    0x1cc: v1cc(0x40) = CONST 
    0x1d0: v1d0 = SHA3 v1c0(0x0), v1cc(0x40)
    0x1d1: v1d1 = SLOAD v1d0
    0x1d5: MSTORE v1c7(0x20), v1c0(0x0)
    0x1d8: v1d8 = SHA3 v1c0(0x0), v1cc(0x40)
    0x1d9: v1d9 = SLOAD v1d8
    0x1da: v1da(0x2) = CONST 
    0x1dc: v1dc = MUL v1da(0x2), v1d9
    0x1dd: v1dd = GT v1dc, v1d1
    0x1df: v1df = ISZERO v1dd
    0x1e0: v1e0(0x1fe) = CONST 
    0x1e3: JUMPI v1e0(0x1fe), v1df

    Begin block 0x1e4
    prev=[0x1be], succ=[0x1fe]
    =================================
    0x1e5: v1e5 = CALLER 
    0x1e6: v1e6(0x0) = CONST 
    0x1ea: MSTORE v1e6(0x0), v1e5
    0x1eb: v1eb(0x1) = CONST 
    0x1ed: v1ed(0x20) = CONST 
    0x1ef: MSTORE v1ed(0x20), v1eb(0x1)
    0x1f0: v1f0(0x40) = CONST 
    0x1f3: v1f3 = SHA3 v1e6(0x0), v1f0(0x40)
    0x1f4: v1f4 = SLOAD v1f3
    0x1f5: v1f5(0x170c) = CONST 
    0x1f8: v1f8 = NUMBER 
    0x1fc: v1fc = SUB v1f8, v1f4
    0x1fd: v1fd = GT v1fc, v1f5(0x170c)
    0x253a: v253a(0x1fe) = CONST 
    0x255a: JUMP v253a(0x1fe)

    Begin block 0x1fe
    prev=[0x1be, 0x1e4], succ=[0x204, 0x258]
    =================================
    0x1fe_0x0: v1fe_0 = PHI v1dd, v1fd
    0x1ff: v1ff = ISZERO v1fe_0
    0x200: v200(0x258) = CONST 
    0x203: JUMPI v200(0x258), v1ff

    Begin block 0x204
    prev=[0x1fe], succ=[0x24c, 0x255]
    =================================
    0x204: v204 = CALLER 
    0x205: v205(0x0) = CONST 
    0x209: MSTORE v205(0x0), v204
    0x20a: v20a(0x2) = CONST 
    0x20c: v20c(0x20) = CONST 
    0x210: MSTORE v20c(0x20), v20a(0x2)
    0x211: v211(0x40) = CONST 
    0x215: v215 = SHA3 v205(0x0), v211(0x40)
    0x217: v217 = SLOAD v215
    0x218: v218(0x3) = CONST 
    0x21b: MSTORE v20c(0x20), v218(0x3)
    0x21e: v21e = SHA3 v205(0x0), v211(0x40)
    0x220: v220 = SLOAD v21e
    0x223: v223 = ADD v217, v220
    0x225: SSTORE v21e, v223
    0x229: MSTORE v20c(0x20), v20a(0x2)
    0x22b: v22b = SLOAD v215
    0x22d: v22d = MLOAD v211(0x40)
    0x231: v231 = ISZERO v22b
    0x232: v232(0x8fc) = CONST 
    0x235: v235 = MUL v232(0x8fc), v231
    0x23f: v23f = CALL v235, v204, v22b, v22d, v205(0x0), v22d, v205(0x0)
    0x245: v245 = ISZERO v23f
    0x247: v247 = ISZERO v245
    0x248: v248(0x255) = CONST 
    0x24b: JUMPI v248(0x255), v247

    Begin block 0x24c
    prev=[0x204], succ=[]
    =================================
    0x24c: v24c = RETURNDATASIZE 
    0x24d: v24d(0x0) = CONST 
    0x250: RETURNDATACOPY v24d(0x0), v24d(0x0), v24c
    0x251: v251 = RETURNDATASIZE 
    0x252: v252(0x0) = CONST 
    0x254: REVERT v252(0x0), v251

    Begin block 0x255
    prev=[0x204], succ=[0x258]
    =================================
    0x2f3a: v2f3a(0x258) = CONST 
    0x2f5a: JUMP v2f3a(0x258)

}

