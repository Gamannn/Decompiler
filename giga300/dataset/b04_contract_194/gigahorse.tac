// ---- Gigahorse recovered facts ----
// Contract: b04_contract_194
// Public functions (9):
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   mint(uint256)  [0xa0712d68]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
// Storage (3 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// Access-guarded functions (2):
//   burn(uint256) guarded by 0x0
//   transfer(address,uint256) guarded by 0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xb1d4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x57d4: v57d4(0xb1d4) = CONST 
    0x57f4: JUMPI v57d4(0xb1d4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xbbd4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x61d4: v61d4(0xbbd4) = CONST 
    0x61f4: JUMPI v61d4(0xbbd4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xc5d4]
    =================================
    0x42: v42(0x18160ddd) = CONST 
    0x47: v47 = EQ v42(0x18160ddd), v35
    0x6bd4: v6bd4(0xc5d4) = CONST 
    0x6bf4: JUMPI v6bd4(0xc5d4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xcfd4]
    =================================
    0x4d: v4d(0x313ce567) = CONST 
    0x52: v52 = EQ v4d(0x313ce567), v35
    0x75d4: v75d4(0xcfd4) = CONST 
    0x75f4: JUMPI v75d4(0xcfd4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xd9d4]
    =================================
    0x58: v58(0x42966c68) = CONST 
    0x5d: v5d = EQ v58(0x42966c68), v35
    0x7fd4: v7fd4(0xd9d4) = CONST 
    0x7ff4: JUMPI v7fd4(0xd9d4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xe3d4]
    =================================
    0x63: v63(0x70a08231) = CONST 
    0x68: v68 = EQ v63(0x70a08231), v35
    0x89d4: v89d4(0xe3d4) = CONST 
    0x89f4: JUMPI v89d4(0xe3d4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xedd4]
    =================================
    0x6e: v6e(0x95d89b41) = CONST 
    0x73: v73 = EQ v6e(0x95d89b41), v35
    0x93d4: v93d4(0xedd4) = CONST 
    0x93f4: JUMPI v93d4(0xedd4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xf7d4]
    =================================
    0x79: v79(0xa0712d68) = CONST 
    0x7e: v7e = EQ v79(0xa0712d68), v35
    0x9dd4: v9dd4(0xf7d4) = CONST 
    0x9df4: JUMPI v9dd4(0xf7d4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0xb1d4, 0x101d4]
    =================================
    0x84: v84(0xa9059cbb) = CONST 
    0x89: v89 = EQ v84(0xa9059cbb), v35
    0xa7d4: va7d4(0x101d4) = CONST 
    0xa7f4: JUMPI va7d4(0x101d4), v89

    Begin block 0xb1d4
    prev=[0x0, 0x83], succ=[]
    =================================
    0xb1f4: vb1f4(0x8e) = CONST 
    0xb214: CALLPRIVATE vb1f4(0x8e)

    Begin block 0x101d4
    prev=[0x83], succ=[]
    =================================
    0x101f4: v101f4(0x2f5) = CONST 
    0x10214: CALLPRIVATE v101f4(0x2f5)

    Begin block 0xf7d4
    prev=[0x78], succ=[]
    =================================
    0xf7f4: vf7f4(0x2c7) = CONST 
    0xf814: CALLPRIVATE vf7f4(0x2c7)

    Begin block 0xedd4
    prev=[0x6d], succ=[]
    =================================
    0xedf4: vedf4(0x237) = CONST 
    0xee14: CALLPRIVATE vedf4(0x237)

    Begin block 0xe3d4
    prev=[0x62], succ=[]
    =================================
    0xe3f4: ve3f4(0x1d2) = CONST 
    0xe414: CALLPRIVATE ve3f4(0x1d2)

    Begin block 0xd9d4
    prev=[0x57], succ=[]
    =================================
    0xd9f4: vd9f4(0x17f) = CONST 
    0xda14: CALLPRIVATE vd9f4(0x17f)

    Begin block 0xcfd4
    prev=[0x4c], succ=[]
    =================================
    0xcff4: vcff4(0x14e) = CONST 
    0xd014: CALLPRIVATE vcff4(0x14e)

    Begin block 0xc5d4
    prev=[0x41], succ=[]
    =================================
    0xc5f4: vc5f4(0x123) = CONST 
    0xc614: CALLPRIVATE vc5f4(0x123)

    Begin block 0xbbd4
    prev=[0xd], succ=[]
    =================================
    0xbbf4: vbbf4(0x93) = CONST 
    0xbc14: CALLPRIVATE vbbf4(0x93)

}

function totalSupply()() public {
    Begin block 0x123
    prev=[], succ=[0x12b, 0x12f]
    =================================
    0x124: v124 = CALLVALUE 
    0x126: v126 = ISZERO v124
    0x127: v127(0x12f) = CONST 
    0x12a: JUMPI v127(0x12f), v126

    Begin block 0x12b
    prev=[0x123], succ=[]
    =================================
    0x12b: v12b(0x0) = CONST 
    0x12e: REVERT v12b(0x0), v12b(0x0)

    Begin block 0x12f
    prev=[0x123], succ=[0x3a5]
    =================================
    0x131: v131(0x138) = CONST 
    0x134: v134(0x3a5) = CONST 
    0x137: JUMP v134(0x3a5)

    Begin block 0x3a5
    prev=[0x12f], succ=[0x138]
    =================================
    0x3a6: v3a6(0x0) = CONST 
    0x3a8: v3a8(0x1) = CONST 
    0x3aa: v3aa = SLOAD v3a8(0x1)
    0x3ae: JUMP v131(0x138)

    Begin block 0x138
    prev=[0x3a5], succ=[]
    =================================
    0x139: v139(0x40) = CONST 
    0x13b: v13b = MLOAD v139(0x40)
    0x13f: MSTORE v13b, v3aa
    0x140: v140(0x20) = CONST 
    0x142: v142 = ADD v140(0x20), v13b
    0x146: v146(0x40) = CONST 
    0x148: v148 = MLOAD v146(0x40)
    0x14b: v14b = SUB v142, v148
    0x14d: RETURN v148, v14b

}

function decimals()() public {
    Begin block 0x14e
    prev=[], succ=[0x156, 0x15a]
    =================================
    0x14f: v14f = CALLVALUE 
    0x151: v151 = ISZERO v14f
    0x152: v152(0x15a) = CONST 
    0x155: JUMPI v152(0x15a), v151

    Begin block 0x156
    prev=[0x14e], succ=[]
    =================================
    0x156: v156(0x0) = CONST 
    0x159: REVERT v156(0x0), v156(0x0)

    Begin block 0x15a
    prev=[0x14e], succ=[0x3af]
    =================================
    0x15c: v15c(0x163) = CONST 
    0x15f: v15f(0x3af) = CONST 
    0x162: JUMP v15f(0x3af)

    Begin block 0x3af
    prev=[0x15a], succ=[0x163]
    =================================
    0x3b0: v3b0(0x0) = CONST 
    0x3b2: v3b2(0x12) = CONST 
    0x3b7: JUMP v15c(0x163)

    Begin block 0x163
    prev=[0x3af], succ=[]
    =================================
    0x164: v164(0x40) = CONST 
    0x166: v166 = MLOAD v164(0x40)
    0x169: v169(0xff) = CONST 
    0x16b: v16b = AND v169(0xff), v3b2(0x12)
    0x16c: v16c(0xff) = CONST 
    0x16e: v16e = AND v16c(0xff), v16b
    0x170: MSTORE v166, v16e
    0x171: v171(0x20) = CONST 
    0x173: v173 = ADD v171(0x20), v166
    0x177: v177(0x40) = CONST 
    0x179: v179 = MLOAD v177(0x40)
    0x17c: v17c = SUB v173, v179
    0x17e: RETURN v179, v17c

}

function burn(uint256)() public {
    Begin block 0x17f
    prev=[], succ=[0x187, 0x18b]
    =================================
    0x180: v180 = CALLVALUE 
    0x182: v182 = ISZERO v180
    0x183: v183(0x18b) = CONST 
    0x186: JUMPI v183(0x18b), v182

    Begin block 0x187
    prev=[0x17f], succ=[]
    =================================
    0x187: v187(0x0) = CONST 
    0x18a: REVERT v187(0x0), v187(0x0)

    Begin block 0x18b
    prev=[0x17f], succ=[0x19e, 0x1a2]
    =================================
    0x18d: v18d(0x1b8) = CONST 
    0x190: v190(0x4) = CONST 
    0x193: v193 = CALLDATASIZE 
    0x194: v194 = SUB v193, v190(0x4)
    0x195: v195(0x20) = CONST 
    0x198: v198 = LT v194, v195(0x20)
    0x199: v199 = ISZERO v198
    0x19a: v19a(0x1a2) = CONST 
    0x19d: JUMPI v19a(0x1a2), v199

    Begin block 0x19e
    prev=[0x18b], succ=[]
    =================================
    0x19e: v19e(0x0) = CONST 
    0x1a1: REVERT v19e(0x0), v19e(0x0)

    Begin block 0x1a2
    prev=[0x18b], succ=[0x3b8]
    =================================
    0x1a4: v1a4 = ADD v190(0x4), v194
    0x1a8: v1a8 = CALLDATALOAD v190(0x4)
    0x1aa: v1aa(0x20) = CONST 
    0x1ac: v1ac = ADD v1aa(0x20), v190(0x4)
    0x1b4: v1b4(0x3b8) = CONST 
    0x1b7: JUMP v1b4(0x3b8)

    Begin block 0x3b8
    prev=[0x1a2], succ=[0x403, 0x407]
    =================================
    0x3b9: v3b9(0x0) = CONST 
    0x3bc: v3bc(0x0) = CONST 
    0x3bf: v3bf = CALLER 
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d5: v3d5 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0x3d6: v3d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3eb: v3eb = AND v3d6(0xffffffffffffffffffffffffffffffffffffffff), v3d5
    0x3ed: MSTORE v3bc(0x0), v3eb
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0(0x20) = ADD v3ee(0x20), v3bc(0x0)
    0x3f3: MSTORE v3f0(0x20), v3bc(0x0)
    0x3f4: v3f4(0x20) = CONST 
    0x3f6: v3f6(0x40) = ADD v3f4(0x20), v3f0(0x20)
    0x3f7: v3f7(0x0) = CONST 
    0x3f9: v3f9 = SHA3 v3f7(0x0), v3f6(0x40)
    0x3fa: v3fa = SLOAD v3f9
    0x3fb: v3fb = LT v3fa, v1a8
    0x3fc: v3fc = ISZERO v3fb
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe = ISZERO v3fd
    0x3ff: v3ff(0x407) = CONST 
    0x402: JUMPI v3ff(0x407), v3fe

    Begin block 0x403
    prev=[0x3b8], succ=[]
    =================================
    0x403: v403(0x0) = CONST 
    0x406: REVERT v403(0x0), v403(0x0)

    Begin block 0x407
    prev=[0x3b8], succ=[0x1b8]
    =================================
    0x409: v409(0x0) = CONST 
    0x40c: v40c = CALLER 
    0x40d: v40d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x422: v422 = AND v40d(0xffffffffffffffffffffffffffffffffffffffff), v40c
    0x423: v423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x438: v438 = AND v423(0xffffffffffffffffffffffffffffffffffffffff), v422
    0x43a: MSTORE v409(0x0), v438
    0x43b: v43b(0x20) = CONST 
    0x43d: v43d(0x20) = ADD v43b(0x20), v409(0x0)
    0x440: MSTORE v43d(0x20), v409(0x0)
    0x441: v441(0x20) = CONST 
    0x443: v443(0x40) = ADD v441(0x20), v43d(0x20)
    0x444: v444(0x0) = CONST 
    0x446: v446 = SHA3 v444(0x0), v443(0x40)
    0x447: v447(0x0) = CONST 
    0x44b: v44b = SLOAD v446
    0x44c: v44c = SUB v44b, v1a8
    0x452: SSTORE v446, v44c
    0x455: v455(0x1) = CONST 
    0x457: v457(0x0) = CONST 
    0x45b: v45b = SLOAD v455(0x1)
    0x45c: v45c = SUB v45b, v1a8
    0x462: SSTORE v455(0x1), v45c
    0x464: v464(0x1) = CONST 
    0x46b: JUMP v18d(0x1b8)

    Begin block 0x1b8
    prev=[0x407], succ=[]
    =================================
    0x1b9: v1b9(0x40) = CONST 
    0x1bb: v1bb = MLOAD v1b9(0x40)
    0x1be: v1be = ISZERO v464(0x1)
    0x1bf: v1bf = ISZERO v1be
    0x1c0: v1c0 = ISZERO v1bf
    0x1c1: v1c1 = ISZERO v1c0
    0x1c3: MSTORE v1bb, v1c1
    0x1c4: v1c4(0x20) = CONST 
    0x1c6: v1c6 = ADD v1c4(0x20), v1bb
    0x1ca: v1ca(0x40) = CONST 
    0x1cc: v1cc = MLOAD v1ca(0x40)
    0x1cf: v1cf = SUB v1c6, v1cc
    0x1d1: RETURN v1cc, v1cf

}

function balanceOf(address)() public {
    Begin block 0x1d2
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d3: v1d3 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d3
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d2], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d2], succ=[0x1f1, 0x1f5]
    =================================
    0x1e0: v1e0(0x221) = CONST 
    0x1e3: v1e3(0x4) = CONST 
    0x1e6: v1e6 = CALLDATASIZE 
    0x1e7: v1e7 = SUB v1e6, v1e3(0x4)
    0x1e8: v1e8(0x20) = CONST 
    0x1eb: v1eb = LT v1e7, v1e8(0x20)
    0x1ec: v1ec = ISZERO v1eb
    0x1ed: v1ed(0x1f5) = CONST 
    0x1f0: JUMPI v1ed(0x1f5), v1ec

    Begin block 0x1f1
    prev=[0x1de], succ=[]
    =================================
    0x1f1: v1f1(0x0) = CONST 
    0x1f4: REVERT v1f1(0x0), v1f1(0x0)

    Begin block 0x1f5
    prev=[0x1de], succ=[0x46c]
    =================================
    0x1f7: v1f7 = ADD v1e3(0x4), v1e7
    0x1fb: v1fb = CALLDATALOAD v1e3(0x4)
    0x1fc: v1fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211: v211 = AND v1fc(0xffffffffffffffffffffffffffffffffffffffff), v1fb
    0x213: v213(0x20) = CONST 
    0x215: v215 = ADD v213(0x20), v1e3(0x4)
    0x21d: v21d(0x46c) = CONST 
    0x220: JUMP v21d(0x46c)

    Begin block 0x46c
    prev=[0x1f5], succ=[0x221]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: v470(0x0) = CONST 
    0x473: v473(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x488: v488 = AND v473(0xffffffffffffffffffffffffffffffffffffffff), v211
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x49e: v49e = AND v489(0xffffffffffffffffffffffffffffffffffffffff), v488
    0x4a0: MSTORE v470(0x0), v49e
    0x4a1: v4a1(0x20) = CONST 
    0x4a3: v4a3(0x20) = ADD v4a1(0x20), v470(0x0)
    0x4a6: MSTORE v4a3(0x20), v46d(0x0)
    0x4a7: v4a7(0x20) = CONST 
    0x4a9: v4a9(0x40) = ADD v4a7(0x20), v4a3(0x20)
    0x4aa: v4aa(0x0) = CONST 
    0x4ac: v4ac = SHA3 v4aa(0x0), v4a9(0x40)
    0x4ad: v4ad = SLOAD v4ac
    0x4b3: JUMP v1e0(0x221)

    Begin block 0x221
    prev=[0x46c], succ=[]
    =================================
    0x222: v222(0x40) = CONST 
    0x224: v224 = MLOAD v222(0x40)
    0x228: MSTORE v224, v4ad
    0x229: v229(0x20) = CONST 
    0x22b: v22b = ADD v229(0x20), v224
    0x22f: v22f(0x40) = CONST 
    0x231: v231 = MLOAD v22f(0x40)
    0x234: v234 = SUB v22b, v231
    0x236: RETURN v231, v234

}

function symbol()() public {
    Begin block 0x237
    prev=[], succ=[0x23f, 0x243]
    =================================
    0x238: v238 = CALLVALUE 
    0x23a: v23a = ISZERO v238
    0x23b: v23b(0x243) = CONST 
    0x23e: JUMPI v23b(0x243), v23a

    Begin block 0x23f
    prev=[0x237], succ=[]
    =================================
    0x23f: v23f(0x0) = CONST 
    0x242: REVERT v23f(0x0), v23f(0x0)

    Begin block 0x243
    prev=[0x237], succ=[0x4b4]
    =================================
    0x245: v245(0x24c) = CONST 
    0x248: v248(0x4b4) = CONST 
    0x24b: JUMP v248(0x4b4)

    Begin block 0x4b4
    prev=[0x243], succ=[0x24c]
    =================================
    0x4b5: v4b5(0x60) = CONST 
    0x4b7: v4b7(0x40) = CONST 
    0x4ba: v4ba = MLOAD v4b7(0x40)
    0x4bd: v4bd = ADD v4ba, v4b7(0x40)
    0x4be: v4be(0x40) = CONST 
    0x4c0: MSTORE v4be(0x40), v4bd
    0x4c2: v4c2(0x3) = CONST 
    0x4c5: MSTORE v4ba, v4c2(0x3)
    0x4c6: v4c6(0x20) = CONST 
    0x4c8: v4c8 = ADD v4c6(0x20), v4ba
    0x4c9: v4c9(0x53544b0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4eb: MSTORE v4c8, v4c9(0x53544b0000000000000000000000000000000000000000000000000000000000)
    0x4f0: JUMP v245(0x24c)

    Begin block 0x24c
    prev=[0x4b4], succ=[0x271]
    =================================
    0x24d: v24d(0x40) = CONST 
    0x24f: v24f = MLOAD v24d(0x40)
    0x252: v252(0x20) = CONST 
    0x254: v254 = ADD v252(0x20), v24f
    0x257: v257 = SUB v254, v24f
    0x259: MSTORE v24f, v257
    0x25d: v25d = MLOAD v4ba
    0x25f: MSTORE v254, v25d
    0x260: v260(0x20) = CONST 
    0x262: v262 = ADD v260(0x20), v254
    0x266: v266 = MLOAD v4ba
    0x268: v268(0x20) = CONST 
    0x26a: v26a = ADD v268(0x20), v4ba
    0x26f: v26f(0x0) = CONST 
    0x21ba: v21ba(0x271) = CONST 
    0x21da: JUMP v21ba(0x271)

    Begin block 0x271
    prev=[0x24c, 0x27a], succ=[0x27a, 0x28c]
    =================================
    0x271_0x0: v271_0 = PHI v26f(0x0), v285
    0x274: v274 = LT v271_0, v266
    0x275: v275 = ISZERO v274
    0x276: v276(0x28c) = CONST 
    0x279: JUMPI v276(0x28c), v275

    Begin block 0x27a
    prev=[0x271], succ=[0x271]
    =================================
    0x27a_0x0: v27a_0 = PHI v26f(0x0), v285
    0x27c: v27c = ADD v26a, v27a_0
    0x27d: v27d = MLOAD v27c
    0x280: v280 = ADD v262, v27a_0
    0x281: MSTORE v280, v27d
    0x282: v282(0x20) = CONST 
    0x285: v285 = ADD v27a_0, v282(0x20)
    0x288: v288(0x271) = CONST 
    0x28b: JUMP v288(0x271)

    Begin block 0x28c
    prev=[0x271], succ=[0x2a0, 0x2b9]
    =================================
    0x295: v295 = ADD v266, v262
    0x297: v297(0x1f) = CONST 
    0x299: v299 = AND v297(0x1f), v266
    0x29b: v29b = ISZERO v299
    0x29c: v29c(0x2b9) = CONST 
    0x29f: JUMPI v29c(0x2b9), v29b

    Begin block 0x2a0
    prev=[0x28c], succ=[0x2b9]
    =================================
    0x2a2: v2a2 = SUB v295, v299
    0x2a4: v2a4 = MLOAD v2a2
    0x2a5: v2a5(0x1) = CONST 
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = SUB v2a8(0x20), v299
    0x2ab: v2ab(0x100) = CONST 
    0x2ae: v2ae = EXP v2ab(0x100), v2aa
    0x2af: v2af = SUB v2ae, v2a5(0x1)
    0x2b0: v2b0 = NOT v2af
    0x2b1: v2b1 = AND v2b0, v2a4
    0x2b3: MSTORE v2a2, v2b1
    0x2b4: v2b4(0x20) = CONST 
    0x2b6: v2b6 = ADD v2b4(0x20), v2a2
    0x2bba: v2bba(0x2b9) = CONST 
    0x2bda: JUMP v2bba(0x2b9)

    Begin block 0x2b9
    prev=[0x28c, 0x2a0], succ=[]
    =================================
    0x2b9_0x1: v2b9_1 = PHI v295, v2b6
    0x2bf: v2bf(0x40) = CONST 
    0x2c1: v2c1 = MLOAD v2bf(0x40)
    0x2c4: v2c4 = SUB v2b9_1, v2c1
    0x2c6: RETURN v2c1, v2c4

}

function mint(uint256)() public {
    Begin block 0x2c7
    prev=[], succ=[0x2d9, 0x2dd]
    =================================
    0x2c8: v2c8(0x2f3) = CONST 
    0x2cb: v2cb(0x4) = CONST 
    0x2ce: v2ce = CALLDATASIZE 
    0x2cf: v2cf = SUB v2ce, v2cb(0x4)
    0x2d0: v2d0(0x20) = CONST 
    0x2d3: v2d3 = LT v2cf, v2d0(0x20)
    0x2d4: v2d4 = ISZERO v2d3
    0x2d5: v2d5(0x2dd) = CONST 
    0x2d8: JUMPI v2d5(0x2dd), v2d4

    Begin block 0x2d9
    prev=[0x2c7], succ=[]
    =================================
    0x2d9: v2d9(0x0) = CONST 
    0x2dc: REVERT v2d9(0x0), v2d9(0x0)

    Begin block 0x2dd
    prev=[0x2c7], succ=[0x4f1]
    =================================
    0x2df: v2df = ADD v2cb(0x4), v2cf
    0x2e3: v2e3 = CALLDATALOAD v2cb(0x4)
    0x2e5: v2e5(0x20) = CONST 
    0x2e7: v2e7 = ADD v2e5(0x20), v2cb(0x4)
    0x2ef: v2ef(0x4f1) = CONST 
    0x2f2: JUMP v2ef(0x4f1)

    Begin block 0x4f1
    prev=[0x2dd], succ=[0x500, 0x504]
    =================================
    0x4f3: v4f3(0x2) = CONST 
    0x4f5: v4f5 = SLOAD v4f3(0x2)
    0x4f6: v4f6 = MUL v4f5, v2e3
    0x4f7: v4f7 = CALLVALUE 
    0x4f8: v4f8 = LT v4f7, v4f6
    0x4f9: v4f9 = ISZERO v4f8
    0x4fa: v4fa = ISZERO v4f9
    0x4fb: v4fb = ISZERO v4fa
    0x4fc: v4fc(0x504) = CONST 
    0x4ff: JUMPI v4fc(0x504), v4fb

    Begin block 0x500
    prev=[0x4f1], succ=[]
    =================================
    0x500: v500(0x0) = CONST 
    0x503: REVERT v500(0x0), v500(0x0)

    Begin block 0x504
    prev=[0x4f1], succ=[0x2f3]
    =================================
    0x506: v506(0x1) = CONST 
    0x508: v508(0x0) = CONST 
    0x50c: v50c = SLOAD v506(0x1)
    0x50d: v50d = ADD v50c, v2e3
    0x513: SSTORE v506(0x1), v50d
    0x516: v516(0x0) = CONST 
    0x519: v519 = CALLER 
    0x51a: v51a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x52f: v52f = AND v51a(0xffffffffffffffffffffffffffffffffffffffff), v519
    0x530: v530(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x545: v545 = AND v530(0xffffffffffffffffffffffffffffffffffffffff), v52f
    0x547: MSTORE v516(0x0), v545
    0x548: v548(0x20) = CONST 
    0x54a: v54a(0x20) = ADD v548(0x20), v516(0x0)
    0x54d: MSTORE v54a(0x20), v516(0x0)
    0x54e: v54e(0x20) = CONST 
    0x550: v550(0x40) = ADD v54e(0x20), v54a(0x20)
    0x551: v551(0x0) = CONST 
    0x553: v553 = SHA3 v551(0x0), v550(0x40)
    0x554: v554(0x0) = CONST 
    0x558: v558 = SLOAD v553
    0x559: v559 = ADD v558, v2e3
    0x55f: SSTORE v553, v559
    0x562: JUMP v2c8(0x2f3)

    Begin block 0x2f3
    prev=[0x504], succ=[]
    =================================
    0x2f4: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f5], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f5], succ=[0x314, 0x318]
    =================================
    0x303: v303(0x34e) = CONST 
    0x306: v306(0x4) = CONST 
    0x309: v309 = CALLDATASIZE 
    0x30a: v30a = SUB v309, v306(0x4)
    0x30b: v30b(0x40) = CONST 
    0x30e: v30e = LT v30a, v30b(0x40)
    0x30f: v30f = ISZERO v30e
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x301], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x301], succ=[0x563]
    =================================
    0x31a: v31a = ADD v306(0x4), v30a
    0x31e: v31e = CALLDATALOAD v306(0x4)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x334: v334 = AND v31f(0xffffffffffffffffffffffffffffffffffffffff), v31e
    0x336: v336(0x20) = CONST 
    0x338: v338 = ADD v336(0x20), v306(0x4)
    0x33e: v33e = CALLDATALOAD v338
    0x340: v340(0x20) = CONST 
    0x342: v342 = ADD v340(0x20), v338
    0x34a: v34a(0x563) = CONST 
    0x34d: JUMP v34a(0x563)

    Begin block 0x563
    prev=[0x318], succ=[0x5ae, 0x5b2]
    =================================
    0x564: v564(0x0) = CONST 
    0x567: v567(0x0) = CONST 
    0x56a: v56a = CALLER 
    0x56b: v56b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x580: v580 = AND v56b(0xffffffffffffffffffffffffffffffffffffffff), v56a
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x596: v596 = AND v581(0xffffffffffffffffffffffffffffffffffffffff), v580
    0x598: MSTORE v567(0x0), v596
    0x599: v599(0x20) = CONST 
    0x59b: v59b(0x20) = ADD v599(0x20), v567(0x0)
    0x59e: MSTORE v59b(0x20), v567(0x0)
    0x59f: v59f(0x20) = CONST 
    0x5a1: v5a1(0x40) = ADD v59f(0x20), v59b(0x20)
    0x5a2: v5a2(0x0) = CONST 
    0x5a4: v5a4 = SHA3 v5a2(0x0), v5a1(0x40)
    0x5a5: v5a5 = SLOAD v5a4
    0x5a6: v5a6 = LT v5a5, v33e
    0x5a7: v5a7 = ISZERO v5a6
    0x5a8: v5a8 = ISZERO v5a7
    0x5a9: v5a9 = ISZERO v5a8
    0x5aa: v5aa(0x5b2) = CONST 
    0x5ad: JUMPI v5aa(0x5b2), v5a9

    Begin block 0x5ae
    prev=[0x563], succ=[]
    =================================
    0x5ae: v5ae(0x0) = CONST 
    0x5b1: REVERT v5ae(0x0), v5ae(0x0)

    Begin block 0x5b2
    prev=[0x563], succ=[0x34e]
    =================================
    0x5b4: v5b4(0x0) = CONST 
    0x5b7: v5b7 = CALLER 
    0x5b8: v5b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5cd: v5cd = AND v5b8(0xffffffffffffffffffffffffffffffffffffffff), v5b7
    0x5ce: v5ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e3: v5e3 = AND v5ce(0xffffffffffffffffffffffffffffffffffffffff), v5cd
    0x5e5: MSTORE v5b4(0x0), v5e3
    0x5e6: v5e6(0x20) = CONST 
    0x5e8: v5e8(0x20) = ADD v5e6(0x20), v5b4(0x0)
    0x5eb: MSTORE v5e8(0x20), v5b4(0x0)
    0x5ec: v5ec(0x20) = CONST 
    0x5ee: v5ee(0x40) = ADD v5ec(0x20), v5e8(0x20)
    0x5ef: v5ef(0x0) = CONST 
    0x5f1: v5f1 = SHA3 v5ef(0x0), v5ee(0x40)
    0x5f2: v5f2(0x0) = CONST 
    0x5f6: v5f6 = SLOAD v5f1
    0x5f7: v5f7 = SUB v5f6, v33e
    0x5fd: SSTORE v5f1, v5f7
    0x600: v600(0x0) = CONST 
    0x604: v604(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x619: v619 = AND v604(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x61a: v61a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62f: v62f = AND v61a(0xffffffffffffffffffffffffffffffffffffffff), v619
    0x631: MSTORE v600(0x0), v62f
    0x632: v632(0x20) = CONST 
    0x634: v634(0x20) = ADD v632(0x20), v600(0x0)
    0x637: MSTORE v634(0x20), v600(0x0)
    0x638: v638(0x20) = CONST 
    0x63a: v63a(0x40) = ADD v638(0x20), v634(0x20)
    0x63b: v63b(0x0) = CONST 
    0x63d: v63d = SHA3 v63b(0x0), v63a(0x40)
    0x63e: v63e(0x0) = CONST 
    0x642: v642 = SLOAD v63d
    0x643: v643 = ADD v642, v33e
    0x649: SSTORE v63d, v643
    0x64c: v64c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x661: v661 = AND v64c(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x662: v662 = CALLER 
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x678: v678 = AND v663(0xffffffffffffffffffffffffffffffffffffffff), v662
    0x679: v679(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x69b: v69b(0x40) = CONST 
    0x69d: v69d = MLOAD v69b(0x40)
    0x6a1: MSTORE v69d, v33e
    0x6a2: v6a2(0x20) = CONST 
    0x6a4: v6a4 = ADD v6a2(0x20), v69d
    0x6a8: v6a8(0x40) = CONST 
    0x6aa: v6aa = MLOAD v6a8(0x40)
    0x6ad: v6ad = SUB v6a4, v6aa
    0x6af: LOG3 v6aa, v6ad, v679(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v678, v661
    0x6b0: v6b0(0x1) = CONST 
    0x6b8: JUMP v303(0x34e)

    Begin block 0x34e
    prev=[0x5b2], succ=[]
    =================================
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = ISZERO v6b0(0x1)
    0x355: v355 = ISZERO v354
    0x356: v356 = ISZERO v355
    0x357: v357 = ISZERO v356
    0x359: MSTORE v351, v357
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c = ADD v35a(0x20), v351
    0x360: v360(0x40) = CONST 
    0x362: v362 = MLOAD v360(0x40)
    0x365: v365 = SUB v35c, v362
    0x367: RETURN v362, v365

}

function fallback()() public {
    Begin block 0x8e
    prev=[], succ=[]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x92: REVERT v8f(0x0), v8f(0x0)

}

function name()() public {
    Begin block 0x93
    prev=[], succ=[0x9b, 0x9f]
    =================================
    0x94: v94 = CALLVALUE 
    0x96: v96 = ISZERO v94
    0x97: v97(0x9f) = CONST 
    0x9a: JUMPI v97(0x9f), v96

    Begin block 0x9b
    prev=[0x93], succ=[]
    =================================
    0x9b: v9b(0x0) = CONST 
    0x9e: REVERT v9b(0x0), v9b(0x0)

    Begin block 0x9f
    prev=[0x93], succ=[0x368]
    =================================
    0xa1: va1(0xa8) = CONST 
    0xa4: va4(0x368) = CONST 
    0xa7: JUMP va4(0x368)

    Begin block 0x368
    prev=[0x9f], succ=[0xa8]
    =================================
    0x369: v369(0x60) = CONST 
    0x36b: v36b(0x40) = CONST 
    0x36e: v36e = MLOAD v36b(0x40)
    0x371: v371 = ADD v36e, v36b(0x40)
    0x372: v372(0x40) = CONST 
    0x374: MSTORE v372(0x40), v371
    0x376: v376(0xa) = CONST 
    0x379: MSTORE v36e, v376(0xa)
    0x37a: v37a(0x20) = CONST 
    0x37c: v37c = ADD v37a(0x20), v36e
    0x37d: v37d(0x5375706572546f6b656e00000000000000000000000000000000000000000000) = CONST 
    0x39f: MSTORE v37c, v37d(0x5375706572546f6b656e00000000000000000000000000000000000000000000)
    0x3a4: JUMP va1(0xa8)

    Begin block 0xa8
    prev=[0x368], succ=[0xcd]
    =================================
    0xa9: va9(0x40) = CONST 
    0xab: vab = MLOAD va9(0x40)
    0xae: vae(0x20) = CONST 
    0xb0: vb0 = ADD vae(0x20), vab
    0xb3: vb3 = SUB vb0, vab
    0xb5: MSTORE vab, vb3
    0xb9: vb9 = MLOAD v36e
    0xbb: MSTORE vb0, vb9
    0xbc: vbc(0x20) = CONST 
    0xbe: vbe = ADD vbc(0x20), vb0
    0xc2: vc2 = MLOAD v36e
    0xc4: vc4(0x20) = CONST 
    0xc6: vc6 = ADD vc4(0x20), v36e
    0xcb: vcb(0x0) = CONST 
    0xdba: vdba(0xcd) = CONST 
    0xdda: JUMP vdba(0xcd)

    Begin block 0xcd
    prev=[0xa8, 0xd6], succ=[0xd6, 0xe8]
    =================================
    0xcd_0x0: vcd_0 = PHI vcb(0x0), ve1
    0xd0: vd0 = LT vcd_0, vc2
    0xd1: vd1 = ISZERO vd0
    0xd2: vd2(0xe8) = CONST 
    0xd5: JUMPI vd2(0xe8), vd1

    Begin block 0xd6
    prev=[0xcd], succ=[0xcd]
    =================================
    0xd6_0x0: vd6_0 = PHI vcb(0x0), ve1
    0xd8: vd8 = ADD vc6, vd6_0
    0xd9: vd9 = MLOAD vd8
    0xdc: vdc = ADD vbe, vd6_0
    0xdd: MSTORE vdc, vd9
    0xde: vde(0x20) = CONST 
    0xe1: ve1 = ADD vd6_0, vde(0x20)
    0xe4: ve4(0xcd) = CONST 
    0xe7: JUMP ve4(0xcd)

    Begin block 0xe8
    prev=[0xcd], succ=[0xfc, 0x115]
    =================================
    0xf1: vf1 = ADD vc2, vbe
    0xf3: vf3(0x1f) = CONST 
    0xf5: vf5 = AND vf3(0x1f), vc2
    0xf7: vf7 = ISZERO vf5
    0xf8: vf8(0x115) = CONST 
    0xfb: JUMPI vf8(0x115), vf7

    Begin block 0xfc
    prev=[0xe8], succ=[0x115]
    =================================
    0xfe: vfe = SUB vf1, vf5
    0x100: v100 = MLOAD vfe
    0x101: v101(0x1) = CONST 
    0x104: v104(0x20) = CONST 
    0x106: v106 = SUB v104(0x20), vf5
    0x107: v107(0x100) = CONST 
    0x10a: v10a = EXP v107(0x100), v106
    0x10b: v10b = SUB v10a, v101(0x1)
    0x10c: v10c = NOT v10b
    0x10d: v10d = AND v10c, v100
    0x10f: MSTORE vfe, v10d
    0x110: v110(0x20) = CONST 
    0x112: v112 = ADD v110(0x20), vfe
    0x17ba: v17ba(0x115) = CONST 
    0x17da: JUMP v17ba(0x115)

    Begin block 0x115
    prev=[0xe8, 0xfc], succ=[]
    =================================
    0x115_0x1: v115_1 = PHI vf1, v112
    0x11b: v11b(0x40) = CONST 
    0x11d: v11d = MLOAD v11b(0x40)
    0x120: v120 = SUB v115_1, v11d
    0x122: RETURN v11d, v120

}

