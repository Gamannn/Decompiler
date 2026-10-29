// ---- Gigahorse recovered facts ----
// Contract: b04_contract_146
// Public functions (8):
//   atBlock(address)  [0x8aac1362]
//   currentPercentage()  [0xcab68138]
//   fallback()  [0x00000000]
//   invested(address)  [0x66b3f6bf]
//   investors()  [0x8ac27f5f]
//   percentages(address)  [0x9d592c66]
//   raised()  [0xf0ea4bfc]
//   richCriterion()  [0xe6193cb9]
// Storage (7 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (1):
//   fallback() guarded by 0x4
//   fallback() guarded by 0x5
//   fallback() guarded by 0x6
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xe6c6]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x96c6: v96c6(0xe6c6) = CONST 
    0x96e6: JUMPI v96c6(0xe6c6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xf0c6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x66b3f6bf) = CONST 
    0x3b: v3b = EQ v34, v35(0x66b3f6bf)
    0xa0c6: va0c6(0xf0c6) = CONST 
    0xa0e6: JUMPI va0c6(0xf0c6), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xfac6]
    =================================
    0x41: v41(0x8aac1362) = CONST 
    0x46: v46 = EQ v41(0x8aac1362), v34
    0xaac6: vaac6(0xfac6) = CONST 
    0xaae6: JUMPI vaac6(0xfac6), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x104c6]
    =================================
    0x4c: v4c(0x8ac27f5f) = CONST 
    0x51: v51 = EQ v4c(0x8ac27f5f), v34
    0xb4c6: vb4c6(0x104c6) = CONST 
    0xb4e6: JUMPI vb4c6(0x104c6), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x10ec6]
    =================================
    0x57: v57(0x9d592c66) = CONST 
    0x5c: v5c = EQ v57(0x9d592c66), v34
    0xbec6: vbec6(0x10ec6) = CONST 
    0xbee6: JUMPI vbec6(0x10ec6), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x118c6]
    =================================
    0x62: v62(0xcab68138) = CONST 
    0x67: v67 = EQ v62(0xcab68138), v34
    0xc8c6: vc8c6(0x118c6) = CONST 
    0xc8e6: JUMPI vc8c6(0x118c6), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x122c6]
    =================================
    0x6d: v6d(0xe6193cb9) = CONST 
    0x72: v72 = EQ v6d(0xe6193cb9), v34
    0xd2c6: vd2c6(0x122c6) = CONST 
    0xd2e6: JUMPI vd2c6(0x122c6), v72

    Begin block 0x77
    prev=[0x6c], succ=[0xe6c6, 0x12cc6]
    =================================
    0x78: v78(0xf0ea4bfc) = CONST 
    0x7d: v7d = EQ v78(0xf0ea4bfc), v34
    0xdcc6: vdcc6(0x12cc6) = CONST 
    0xdce6: JUMPI vdcc6(0x12cc6), v7d

    Begin block 0xe6c6
    prev=[0x0, 0x77], succ=[]
    =================================
    0xe6e6: ve6e6(0x82) = CONST 
    0xe706: CALLPRIVATE ve6e6(0x82)

    Begin block 0x12cc6
    prev=[0x77], succ=[]
    =================================
    0x12ce6: v12ce6(0x2e1) = CONST 
    0x12d06: CALLPRIVATE v12ce6(0x2e1)

    Begin block 0x122c6
    prev=[0x6c], succ=[]
    =================================
    0x122e6: v122e6(0x2cc) = CONST 
    0x12306: CALLPRIVATE v122e6(0x2cc)

    Begin block 0x118c6
    prev=[0x61], succ=[]
    =================================
    0x118e6: v118e6(0x2b7) = CONST 
    0x11906: CALLPRIVATE v118e6(0x2b7)

    Begin block 0x10ec6
    prev=[0x56], succ=[]
    =================================
    0x10ee6: v10ee6(0x289) = CONST 
    0x10f06: CALLPRIVATE v10ee6(0x289)

    Begin block 0x104c6
    prev=[0x4b], succ=[]
    =================================
    0x104e6: v104e6(0x274) = CONST 
    0x10506: CALLPRIVATE v104e6(0x274)

    Begin block 0xfac6
    prev=[0x40], succ=[]
    =================================
    0xfae6: vfae6(0x246) = CONST 
    0xfb06: CALLPRIVATE vfae6(0x246)

    Begin block 0xf0c6
    prev=[0xd], succ=[]
    =================================
    0xf0e6: vf0e6(0x206) = CONST 
    0xf106: CALLPRIVATE vf0e6(0x206)

}

function invested(address)() public {
    Begin block 0x206
    prev=[], succ=[0x20e, 0x212]
    =================================
    0x207: v207 = CALLVALUE 
    0x209: v209 = ISZERO v207
    0x20a: v20a(0x212) = CONST 
    0x20d: JUMPI v20a(0x212), v209

    Begin block 0x20e
    prev=[0x206], succ=[]
    =================================
    0x20e: v20e(0x0) = CONST 
    0x211: REVERT v20e(0x0), v20e(0x0)

    Begin block 0x212
    prev=[0x206], succ=[0x2f6]
    =================================
    0x214: v214(0x4a1c) = CONST 
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22c: v22c(0x4) = CONST 
    0x22e: v22e = CALLDATALOAD v22c(0x4)
    0x22f: v22f = AND v22e, v217(0xffffffffffffffffffffffffffffffffffffffff)
    0x230: v230(0x2f6) = CONST 
    0x233: JUMP v230(0x2f6)

    Begin block 0x2f6
    prev=[0x212], succ=[0x4a1c]
    =================================
    0x2f7: v2f7(0x4) = CONST 
    0x2f9: v2f9(0x20) = CONST 
    0x2fb: MSTORE v2f9(0x20), v2f7(0x4)
    0x2fc: v2fc(0x0) = CONST 
    0x300: MSTORE v2fc(0x0), v22f
    0x301: v301(0x40) = CONST 
    0x304: v304 = SHA3 v2fc(0x0), v301(0x40)
    0x305: v305 = SLOAD v304
    0x307: JUMP v214(0x4a1c)

    Begin block 0x4a1c
    prev=[0x2f6], succ=[]
    =================================
    0x4a1d: v4a1d(0x40) = CONST 
    0x4a20: v4a20 = MLOAD v4a1d(0x40)
    0x4a23: MSTORE v4a20, v305
    0x4a24: v4a24 = MLOAD v4a1d(0x40)
    0x4a28: v4a28 = SUB v4a20, v4a24
    0x4a29: v4a29(0x20) = CONST 
    0x4a2b: v4a2b = ADD v4a29(0x20), v4a28
    0x4a2d: RETURN v4a24, v4a2b

}

function atBlock(address)() public {
    Begin block 0x246
    prev=[], succ=[0x24e, 0x252]
    =================================
    0x247: v247 = CALLVALUE 
    0x249: v249 = ISZERO v247
    0x24a: v24a(0x252) = CONST 
    0x24d: JUMPI v24a(0x252), v249

    Begin block 0x24e
    prev=[0x246], succ=[]
    =================================
    0x24e: v24e(0x0) = CONST 
    0x251: REVERT v24e(0x0), v24e(0x0)

    Begin block 0x252
    prev=[0x246], succ=[0x308]
    =================================
    0x254: v254(0x4a4d) = CONST 
    0x257: v257(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26c: v26c(0x4) = CONST 
    0x26e: v26e = CALLDATALOAD v26c(0x4)
    0x26f: v26f = AND v26e, v257(0xffffffffffffffffffffffffffffffffffffffff)
    0x270: v270(0x308) = CONST 
    0x273: JUMP v270(0x308)

    Begin block 0x308
    prev=[0x252], succ=[0x4a4d]
    =================================
    0x309: v309(0x5) = CONST 
    0x30b: v30b(0x20) = CONST 
    0x30d: MSTORE v30b(0x20), v309(0x5)
    0x30e: v30e(0x0) = CONST 
    0x312: MSTORE v30e(0x0), v26f
    0x313: v313(0x40) = CONST 
    0x316: v316 = SHA3 v30e(0x0), v313(0x40)
    0x317: v317 = SLOAD v316
    0x319: JUMP v254(0x4a4d)

    Begin block 0x4a4d
    prev=[0x308], succ=[]
    =================================
    0x4a4e: v4a4e(0x40) = CONST 
    0x4a51: v4a51 = MLOAD v4a4e(0x40)
    0x4a54: MSTORE v4a51, v317
    0x4a55: v4a55 = MLOAD v4a4e(0x40)
    0x4a59: v4a59 = SUB v4a51, v4a55
    0x4a5a: v4a5a(0x20) = CONST 
    0x4a5c: v4a5c = ADD v4a5a(0x20), v4a59
    0x4a5e: RETURN v4a55, v4a5c

}

function investors()() public {
    Begin block 0x274
    prev=[], succ=[0x27c, 0x280]
    =================================
    0x275: v275 = CALLVALUE 
    0x277: v277 = ISZERO v275
    0x278: v278(0x280) = CONST 
    0x27b: JUMPI v278(0x280), v277

    Begin block 0x27c
    prev=[0x274], succ=[]
    =================================
    0x27c: v27c(0x0) = CONST 
    0x27f: REVERT v27c(0x0), v27c(0x0)

    Begin block 0x280
    prev=[0x274], succ=[0x31a]
    =================================
    0x282: v282(0x4a7e) = CONST 
    0x285: v285(0x31a) = CONST 
    0x288: JUMP v285(0x31a)

    Begin block 0x31a
    prev=[0x280], succ=[0x4a7e]
    =================================
    0x31b: v31b(0x2) = CONST 
    0x31d: v31d = SLOAD v31b(0x2)
    0x31f: JUMP v282(0x4a7e)

    Begin block 0x4a7e
    prev=[0x31a], succ=[]
    =================================
    0x4a7f: v4a7f(0x40) = CONST 
    0x4a82: v4a82 = MLOAD v4a7f(0x40)
    0x4a85: MSTORE v4a82, v31d
    0x4a86: v4a86 = MLOAD v4a7f(0x40)
    0x4a8a: v4a8a = SUB v4a82, v4a86
    0x4a8b: v4a8b(0x20) = CONST 
    0x4a8d: v4a8d = ADD v4a8b(0x20), v4a8a
    0x4a8f: RETURN v4a86, v4a8d

}

function percentages(address)() public {
    Begin block 0x289
    prev=[], succ=[0x291, 0x295]
    =================================
    0x28a: v28a = CALLVALUE 
    0x28c: v28c = ISZERO v28a
    0x28d: v28d(0x295) = CONST 
    0x290: JUMPI v28d(0x295), v28c

    Begin block 0x291
    prev=[0x289], succ=[]
    =================================
    0x291: v291(0x0) = CONST 
    0x294: REVERT v291(0x0), v291(0x0)

    Begin block 0x295
    prev=[0x289], succ=[0x320]
    =================================
    0x297: v297(0x4aaf) = CONST 
    0x29a: v29a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2af: v2af(0x4) = CONST 
    0x2b1: v2b1 = CALLDATALOAD v2af(0x4)
    0x2b2: v2b2 = AND v2b1, v29a(0xffffffffffffffffffffffffffffffffffffffff)
    0x2b3: v2b3(0x320) = CONST 
    0x2b6: JUMP v2b3(0x320)

    Begin block 0x320
    prev=[0x295], succ=[0x4aaf]
    =================================
    0x321: v321(0x6) = CONST 
    0x323: v323(0x20) = CONST 
    0x325: MSTORE v323(0x20), v321(0x6)
    0x326: v326(0x0) = CONST 
    0x32a: MSTORE v326(0x0), v2b2
    0x32b: v32b(0x40) = CONST 
    0x32e: v32e = SHA3 v326(0x0), v32b(0x40)
    0x32f: v32f = SLOAD v32e
    0x331: JUMP v297(0x4aaf)

    Begin block 0x4aaf
    prev=[0x320], succ=[]
    =================================
    0x4ab0: v4ab0(0x40) = CONST 
    0x4ab3: v4ab3 = MLOAD v4ab0(0x40)
    0x4ab6: MSTORE v4ab3, v32f
    0x4ab7: v4ab7 = MLOAD v4ab0(0x40)
    0x4abb: v4abb = SUB v4ab3, v4ab7
    0x4abc: v4abc(0x20) = CONST 
    0x4abe: v4abe = ADD v4abc(0x20), v4abb
    0x4ac0: RETURN v4ab7, v4abe

}

function currentPercentage()() public {
    Begin block 0x2b7
    prev=[], succ=[0x2bf, 0x2c3]
    =================================
    0x2b8: v2b8 = CALLVALUE 
    0x2ba: v2ba = ISZERO v2b8
    0x2bb: v2bb(0x2c3) = CONST 
    0x2be: JUMPI v2bb(0x2c3), v2ba

    Begin block 0x2bf
    prev=[0x2b7], succ=[]
    =================================
    0x2bf: v2bf(0x0) = CONST 
    0x2c2: REVERT v2bf(0x0), v2bf(0x0)

    Begin block 0x2c3
    prev=[0x2b7], succ=[0x332]
    =================================
    0x2c5: v2c5(0x4ae0) = CONST 
    0x2c8: v2c8(0x332) = CONST 
    0x2cb: JUMP v2c8(0x332)

    Begin block 0x332
    prev=[0x2c3], succ=[0x4ae0]
    =================================
    0x333: v333(0x3) = CONST 
    0x335: v335 = SLOAD v333(0x3)
    0x337: JUMP v2c5(0x4ae0)

    Begin block 0x4ae0
    prev=[0x332], succ=[]
    =================================
    0x4ae1: v4ae1(0x40) = CONST 
    0x4ae4: v4ae4 = MLOAD v4ae1(0x40)
    0x4ae7: MSTORE v4ae4, v335
    0x4ae8: v4ae8 = MLOAD v4ae1(0x40)
    0x4aec: v4aec = SUB v4ae4, v4ae8
    0x4aed: v4aed(0x20) = CONST 
    0x4aef: v4aef = ADD v4aed(0x20), v4aec
    0x4af1: RETURN v4ae8, v4aef

}

function richCriterion()() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cc], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cc], succ=[0x338]
    =================================
    0x2da: v2da(0x4b11) = CONST 
    0x2dd: v2dd(0x338) = CONST 
    0x2e0: JUMP v2dd(0x338)

    Begin block 0x338
    prev=[0x2d8], succ=[0x4b11]
    =================================
    0x339: v339(0x0) = CONST 
    0x33b: v33b = SLOAD v339(0x0)
    0x33d: JUMP v2da(0x4b11)

    Begin block 0x4b11
    prev=[0x338], succ=[]
    =================================
    0x4b12: v4b12(0x40) = CONST 
    0x4b15: v4b15 = MLOAD v4b12(0x40)
    0x4b18: MSTORE v4b15, v33b
    0x4b19: v4b19 = MLOAD v4b12(0x40)
    0x4b1d: v4b1d = SUB v4b15, v4b19
    0x4b1e: v4b1e(0x20) = CONST 
    0x4b20: v4b20 = ADD v4b1e(0x20), v4b1d
    0x4b22: RETURN v4b19, v4b20

}

function raised()() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0x33e]
    =================================
    0x2ef: v2ef(0x4b42) = CONST 
    0x2f2: v2f2(0x33e) = CONST 
    0x2f5: JUMP v2f2(0x33e)

    Begin block 0x33e
    prev=[0x2ed], succ=[0x4b42]
    =================================
    0x33f: v33f(0x1) = CONST 
    0x341: v341 = SLOAD v33f(0x1)
    0x343: JUMP v2ef(0x4b42)

    Begin block 0x4b42
    prev=[0x33e], succ=[]
    =================================
    0x4b43: v4b43(0x40) = CONST 
    0x4b46: v4b46 = MLOAD v4b43(0x40)
    0x4b49: MSTORE v4b46, v341
    0x4b4a: v4b4a = MLOAD v4b43(0x40)
    0x4b4e: v4b4e = SUB v4b46, v4b4a
    0x4b4f: v4b4f(0x20) = CONST 
    0x4b51: v4b51 = ADD v4b4f(0x20), v4b4e
    0x4b53: RETURN v4b4a, v4b51

}

function fallback()() public {
    Begin block 0x82
    prev=[], succ=[0x9d, 0xef]
    =================================
    0x83: v83 = CALLER 
    0x84: v84(0x0) = CONST 
    0x88: MSTORE v84(0x0), v83
    0x89: v89(0x6) = CONST 
    0x8b: v8b(0x20) = CONST 
    0x8d: MSTORE v8b(0x20), v89(0x6)
    0x8e: v8e(0x40) = CONST 
    0x91: v91 = SHA3 v84(0x0), v8e(0x40)
    0x92: v92 = SLOAD v91
    0x97: v97 = ISZERO v92
    0x98: v98 = ISZERO v97
    0x99: v99(0xef) = CONST 
    0x9c: JUMPI v99(0xef), v98

    Begin block 0x9d
    prev=[0x82], succ=[0xaf, 0xdb]
    =================================
    0x9d: v9d(0x2) = CONST 
    0xa0: va0 = SLOAD v9d(0x2)
    0xa1: va1(0x1) = CONST 
    0xa3: va3 = ADD va1(0x1), va0
    0xa5: SSTORE v9d(0x2), va3
    0xa6: va6(0x0) = CONST 
    0xa8: va8 = SLOAD va6(0x0)
    0xa9: va9 = CALLVALUE 
    0xaa: vaa = LT va9, va8
    0xab: vab(0xdb) = CONST 
    0xae: JUMPI vab(0xdb), vaa

    Begin block 0xaf
    prev=[0x9d], succ=[0xcc, 0xd6]
    =================================
    0xaf: vaf(0x3) = CONST 
    0xb1: vb1 = SLOAD vaf(0x3)
    0xb2: vb2 = CALLER 
    0xb3: vb3(0x0) = CONST 
    0xb7: MSTORE vb3(0x0), vb2
    0xb8: vb8(0x6) = CONST 
    0xba: vba(0x20) = CONST 
    0xbc: MSTORE vba(0x20), vb8(0x6)
    0xbd: vbd(0x40) = CONST 
    0xc0: vc0 = SHA3 vb3(0x0), vbd(0x40)
    0xc3: SSTORE vc0, vb1
    0xc4: vc4(0xa) = CONST 
    0xc6: vc6 = LT vc4(0xa), vb1
    0xc7: vc7 = ISZERO vc6
    0xc8: vc8(0xd6) = CONST 
    0xcb: JUMPI vc8(0xd6), vc7

    Begin block 0xcc
    prev=[0xaf], succ=[0xd6]
    =================================
    0xcc: vcc(0x3) = CONST 
    0xcf: vcf = SLOAD vcc(0x3)
    0xd0: vd0(0x0) = CONST 
    0xd2: vd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vd0(0x0)
    0xd3: vd3 = ADD vd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vcf
    0xd5: SSTORE vcc(0x3), vd3
    0x6de: v6de(0xd6) = CONST 
    0x6fe: JUMP v6de(0xd6)

    Begin block 0xd6
    prev=[0xaf, 0xcc], succ=[0xef]
    =================================
    0xd7: vd7(0xef) = CONST 
    0xda: JUMP vd7(0xef)

    Begin block 0xef
    prev=[0x82, 0xd6, 0xdb], succ=[0x105, 0x18c]
    =================================
    0xf0: vf0 = CALLER 
    0xf1: vf1(0x0) = CONST 
    0xf5: MSTORE vf1(0x0), vf0
    0xf6: vf6(0x4) = CONST 
    0xf8: vf8(0x20) = CONST 
    0xfa: MSTORE vf8(0x20), vf6(0x4)
    0xfb: vfb(0x40) = CONST 
    0xfe: vfe = SHA3 vf1(0x0), vfb(0x40)
    0xff: vff = SLOAD vfe
    0x100: v100 = ISZERO vff
    0x101: v101(0x18c) = CONST 
    0x104: JUMPI v101(0x18c), v100

    Begin block 0x105
    prev=[0xef], succ=[0x144, 0x145]
    =================================
    0x105: v105 = CALLER 
    0x106: v106(0x0) = CONST 
    0x10a: MSTORE v106(0x0), v105
    0x10b: v10b(0x5) = CONST 
    0x10d: v10d(0x20) = CONST 
    0x111: MSTORE v10d(0x20), v10b(0x5)
    0x112: v112(0x40) = CONST 
    0x116: v116 = SHA3 v106(0x0), v112(0x40)
    0x117: v117 = SLOAD v116
    0x118: v118(0x6) = CONST 
    0x11b: MSTORE v10d(0x20), v118(0x6)
    0x11e: v11e = SHA3 v106(0x0), v112(0x40)
    0x11f: v11f = SLOAD v11e
    0x120: v120(0x4) = CONST 
    0x124: MSTORE v10d(0x20), v120(0x4)
    0x126: v126 = SHA3 v106(0x0), v112(0x40)
    0x127: v127 = SLOAD v126
    0x128: v128(0x5a06e0) = CONST 
    0x12d: v12d = NUMBER 
    0x12e: v12e = SUB v12d, v117
    0x130: v130 = MUL v11f, v127
    0x131: v131 = MUL v130, v12e
    0x132: v132 = DIV v131, v128(0x5a06e0)
    0x135: v135(0xa) = CONST 
    0x137: v137(0x1) = CONST 
    0x139: v139 = SLOAD v137(0x1)
    0x13a: v13a(0x9) = CONST 
    0x13c: v13c = MUL v13a(0x9), v139
    0x13e: v13e(0x0) = ISZERO v135(0xa)
    0x13f: v13f(0x1) = ISZERO v13e(0x0)
    0x140: v140(0x145) = CONST 
    0x143: JUMPI v140(0x145), v13f(0x1)

    Begin block 0x144
    prev=[0x105], succ=[]
    =================================
    0x144: THROW 

    Begin block 0x145
    prev=[0x105], succ=[0x151, 0x154]
    =================================
    0x146: v146 = DIV v13c, v135(0xa)
    0x14b: v14b = GT v132, v146
    0x14c: v14c = ISZERO v14b
    0x14d: v14d(0x154) = CONST 
    0x150: JUMPI v14d(0x154), v14c

    Begin block 0x151
    prev=[0x145], succ=[0x154]
    =================================
    0x1ade: v1ade(0x154) = CONST 
    0x1afe: JUMP v1ade(0x154)

    Begin block 0x154
    prev=[0x145, 0x151], succ=[0x178, 0x181]
    =================================
    0x154_0x2: v154_2 = PHI v132, v146
    0x155: v155(0x40) = CONST 
    0x157: v157 = MLOAD v155(0x40)
    0x158: v158 = CALLER 
    0x15b: v15b = ISZERO v154_2
    0x15c: v15c(0x8fc) = CONST 
    0x15f: v15f = MUL v15c(0x8fc), v15b
    0x163: v163(0x0) = CONST 
    0x16b: v16b = CALL v15f, v158, v154_2, v157, v163(0x0), v157, v163(0x0)
    0x171: v171 = ISZERO v16b
    0x173: v173 = ISZERO v171
    0x174: v174(0x181) = CONST 
    0x177: JUMPI v174(0x181), v173

    Begin block 0x178
    prev=[0x154], succ=[]
    =================================
    0x178: v178 = RETURNDATASIZE 
    0x179: v179(0x0) = CONST 
    0x17c: RETURNDATACOPY v179(0x0), v179(0x0), v178
    0x17d: v17d = RETURNDATASIZE 
    0x17e: v17e(0x0) = CONST 
    0x180: REVERT v17e(0x0), v17d

    Begin block 0x181
    prev=[0x154], succ=[0x18c]
    =================================
    0x181_0x3: v181_3 = PHI v132, v146
    0x183: v183(0x1) = CONST 
    0x186: v186 = SLOAD v183(0x1)
    0x189: v189 = SUB v186, v181_3
    0x18b: SSTORE v183(0x1), v189
    0x24de: v24de(0x18c) = CONST 
    0x24fe: JUMP v24de(0x18c)

    Begin block 0x18c
    prev=[0xef, 0x181], succ=[0x1ca, 0x1d3]
    =================================
    0x18e: v18e(0x40) = CONST 
    0x190: v190 = MLOAD v18e(0x40)
    0x191: v191(0xa) = CONST 
    0x193: v193 = CALLVALUE 
    0x194: v194 = DIV v193, v191(0xa)
    0x196: v196(0x479faaad7cb3af66956d00299cae1f95bc1213a1) = CONST 
    0x1ac: v1ac(0x8fc) = CONST 
    0x1b0: v1b0 = ISZERO v194
    0x1b1: v1b1 = MUL v1b0, v1ac(0x8fc)
    0x1b5: v1b5(0x0) = CONST 
    0x1bd: v1bd = CALL v1b1, v196(0x479faaad7cb3af66956d00299cae1f95bc1213a1), v194, v190, v1b5(0x0), v190, v1b5(0x0)
    0x1c3: v1c3 = ISZERO v1bd
    0x1c5: v1c5 = ISZERO v1c3
    0x1c6: v1c6(0x1d3) = CONST 
    0x1c9: JUMPI v1c6(0x1d3), v1c5

    Begin block 0x1ca
    prev=[0x18c], succ=[]
    =================================
    0x1ca: v1ca = RETURNDATASIZE 
    0x1cb: v1cb(0x0) = CONST 
    0x1ce: RETURNDATACOPY v1cb(0x0), v1cb(0x0), v1ca
    0x1cf: v1cf = RETURNDATASIZE 
    0x1d0: v1d0(0x0) = CONST 
    0x1d2: REVERT v1d0(0x0), v1cf

    Begin block 0x1d3
    prev=[0x18c], succ=[]
    =================================
    0x1d5: v1d5(0x1) = CONST 
    0x1d8: v1d8 = SLOAD v1d5(0x1)
    0x1d9: v1d9 = CALLVALUE 
    0x1dc: v1dc = SUB v1d9, v194
    0x1dd: v1dd = ADD v1dc, v1d8
    0x1df: SSTORE v1d5(0x1), v1dd
    0x1e0: v1e0 = CALLER 
    0x1e1: v1e1(0x0) = CONST 
    0x1e5: MSTORE v1e1(0x0), v1e0
    0x1e6: v1e6(0x5) = CONST 
    0x1e8: v1e8(0x20) = CONST 
    0x1ec: MSTORE v1e8(0x20), v1e6(0x5)
    0x1ed: v1ed(0x40) = CONST 
    0x1f1: v1f1 = SHA3 v1e1(0x0), v1ed(0x40)
    0x1f2: v1f2 = NUMBER 
    0x1f4: SSTORE v1f1, v1f2
    0x1f5: v1f5(0x4) = CONST 
    0x1f9: MSTORE v1e8(0x20), v1f5(0x4)
    0x1fb: v1fb = SHA3 v1e1(0x0), v1ed(0x40)
    0x1fd: v1fd = SLOAD v1fb
    0x200: v200 = ADD v1d9, v1fd
    0x202: SSTORE v1fb, v200
    0x205: STOP 

    Begin block 0xdb
    prev=[0x9d], succ=[0xef]
    =================================
    0xdc: vdc = CALLER 
    0xdd: vdd(0x0) = CONST 
    0xe1: MSTORE vdd(0x0), vdc
    0xe2: ve2(0x6) = CONST 
    0xe4: ve4(0x20) = CONST 
    0xe6: MSTORE ve4(0x20), ve2(0x6)
    0xe7: ve7(0x40) = CONST 
    0xea: vea = SHA3 vdd(0x0), ve7(0x40)
    0xeb: veb(0xa) = CONST 
    0xee: SSTORE vea, veb(0xa)
    0x10de: v10de(0xef) = CONST 
    0x10fe: JUMP v10de(0xef)

}

