// ---- Gigahorse recovered facts ----
// Contract: b05_contract_104
// Public functions (9):
//   buyTokens()  [0xd0febe4c]
//   calculateTokenBuy(uint256,uint256)  [0x8ebb5aee]
//   calculateTokenBuySimple(uint256)  [0xf49e8135]
//   calculateTokenSell(uint256)  [0x93d5825e]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getTokenBalance()  [0x82b2e257]
//   receiveApproval(address,uint256,address,bytes)  [0x8f4ffcb1]
// Storage (4 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xfeb2]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x54b2: v54b2(0xfeb2) = CONST 
    0x54d2: JUMPI v54b2(0xfeb2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xaeb2]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x12065fe0) = CONST 
    0x3b: v3b = EQ v34, v35(0x12065fe0)
    0x5eb2: v5eb2(0xaeb2) = CONST 
    0x5ed2: JUMPI v5eb2(0xaeb2), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xb8b2]
    =================================
    0x41: v41(0x229824c4) = CONST 
    0x46: v46 = EQ v41(0x229824c4), v34
    0x68b2: v68b2(0xb8b2) = CONST 
    0x68d2: JUMPI v68b2(0xb8b2), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xc2b2]
    =================================
    0x4c: v4c(0x82b2e257) = CONST 
    0x51: v51 = EQ v4c(0x82b2e257), v34
    0x72b2: v72b2(0xc2b2) = CONST 
    0x72d2: JUMPI v72b2(0xc2b2), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xccb2]
    =================================
    0x57: v57(0x8ebb5aee) = CONST 
    0x5c: v5c = EQ v57(0x8ebb5aee), v34
    0x7cb2: v7cb2(0xccb2) = CONST 
    0x7cd2: JUMPI v7cb2(0xccb2), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xd6b2]
    =================================
    0x62: v62(0x8f4ffcb1) = CONST 
    0x67: v67 = EQ v62(0x8f4ffcb1), v34
    0x86b2: v86b2(0xd6b2) = CONST 
    0x86d2: JUMPI v86b2(0xd6b2), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xe0b2]
    =================================
    0x6d: v6d(0x93d5825e) = CONST 
    0x72: v72 = EQ v6d(0x93d5825e), v34
    0x90b2: v90b2(0xe0b2) = CONST 
    0x90d2: JUMPI v90b2(0xe0b2), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xeab2]
    =================================
    0x78: v78(0xd0febe4c) = CONST 
    0x7d: v7d = EQ v78(0xd0febe4c), v34
    0x9ab2: v9ab2(0xeab2) = CONST 
    0x9ad2: JUMPI v9ab2(0xeab2), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0xf4b2]
    =================================
    0x83: v83(0xf49e8135) = CONST 
    0x88: v88 = EQ v83(0xf49e8135), v34
    0xa4b2: va4b2(0xf4b2) = CONST 
    0xa4d2: JUMPI va4b2(0xf4b2), v88

    Begin block 0x8d
    prev=[0x82], succ=[]
    =================================
    0x8e: STOP 

    Begin block 0xf4b2
    prev=[0x82], succ=[]
    =================================
    0xf4d2: vf4d2(0x194) = CONST 
    0xf4f2: CALLPRIVATE vf4d2(0x194)

    Begin block 0xeab2
    prev=[0x77], succ=[]
    =================================
    0xead2: vead2(0x18c) = CONST 
    0xeaf2: CALLPRIVATE vead2(0x18c)

    Begin block 0xe0b2
    prev=[0x6c], succ=[]
    =================================
    0xe0d2: ve0d2(0x174) = CONST 
    0xe0f2: CALLPRIVATE ve0d2(0x174)

    Begin block 0xd6b2
    prev=[0x61], succ=[]
    =================================
    0xd6d2: vd6d2(0x104) = CONST 
    0xd6f2: CALLPRIVATE vd6d2(0x104)

    Begin block 0xccb2
    prev=[0x56], succ=[]
    =================================
    0xccd2: vccd2(0xe9) = CONST 
    0xccf2: CALLPRIVATE vccd2(0xe9)

    Begin block 0xc2b2
    prev=[0x4b], succ=[]
    =================================
    0xc2d2: vc2d2(0xd4) = CONST 
    0xc2f2: CALLPRIVATE vc2d2(0xd4)

    Begin block 0xb8b2
    prev=[0x40], succ=[]
    =================================
    0xb8d2: vb8d2(0xb6) = CONST 
    0xb8f2: CALLPRIVATE vb8d2(0xb6)

    Begin block 0xaeb2
    prev=[0xd], succ=[]
    =================================
    0xaed2: vaed2(0x8f) = CONST 
    0xaef2: CALLPRIVATE vaed2(0x8f)

    Begin block 0xfeb2
    prev=[0x0], succ=[]
    =================================
    0xfed2: vfed2(0x199c) = CONST 
    0xfef2: CALLPRIVATE vfed2(0x199c)

}

function receiveApproval(address,uint256,address,bytes)() public {
    Begin block 0x104
    prev=[], succ=[0x10c, 0x110]
    =================================
    0x105: v105 = CALLVALUE 
    0x107: v107 = ISZERO v105
    0x108: v108(0x110) = CONST 
    0x10b: JUMPI v108(0x110), v107

    Begin block 0x10c
    prev=[0x104], succ=[]
    =================================
    0x10c: v10c(0x0) = CONST 
    0x10f: REVERT v10c(0x0), v10c(0x0)

    Begin block 0x110
    prev=[0x104], succ=[0x1a81]
    =================================
    0x112: v112(0x40) = CONST 
    0x115: v115 = MLOAD v112(0x40)
    0x116: v116(0x20) = CONST 
    0x118: v118(0x1f) = CONST 
    0x11a: v11a(0x64) = CONST 
    0x11c: v11c = CALLDATALOAD v11a(0x64)
    0x11d: v11d(0x4) = CONST 
    0x121: v121 = ADD v11d(0x4), v11c
    0x122: v122 = CALLDATALOAD v121
    0x125: v125 = ADD v122, v118(0x1f)
    0x128: v128 = DIV v125, v116(0x20)
    0x12a: v12a = MUL v116(0x20), v128
    0x12c: v12c = ADD v115, v12a
    0x12e: v12e = ADD v116(0x20), v12c
    0x131: MSTORE v112(0x40), v12e
    0x134: MSTORE v115, v122
    0x135: v135(0x1a81) = CONST 
    0x139: v139(0x1) = CONST 
    0x13b: v13b(0xa0) = CONST 
    0x13d: v13d(0x2) = CONST 
    0x13f: v13f(0x10000000000000000000000000000000000000000) = EXP v13d(0x2), v13b(0xa0)
    0x140: v140(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13f(0x10000000000000000000000000000000000000000), v139(0x1)
    0x142: v142 = CALLDATALOAD v11d(0x4)
    0x144: v144 = AND v140(0xffffffffffffffffffffffffffffffffffffffff), v142
    0x146: v146(0x24) = CONST 
    0x149: v149 = CALLDATALOAD v146(0x24)
    0x14b: v14b(0x44) = CONST 
    0x14d: v14d = CALLDATALOAD v14b(0x44)
    0x150: v150 = AND v140(0xffffffffffffffffffffffffffffffffffffffff), v14d
    0x152: v152 = CALLDATASIZE 
    0x154: v154(0x84) = CONST 
    0x158: v158 = ADD v146(0x24), v11c
    0x15d: v15d = ADD v115, v116(0x20)
    0x163: CALLDATACOPY v15d, v158, v122
    0x168: v168(0x339) = CONST 
    0x173: CALLPRIVATE v168(0x339), v115, v150, v149, v144, v135(0x1a81)

    Begin block 0x1a81
    prev=[0x110], succ=[]
    =================================
    0x1a82: STOP 

}

function calculateTokenSell(uint256)() public {
    Begin block 0x174
    prev=[], succ=[0x17c, 0x180]
    =================================
    0x175: v175 = CALLVALUE 
    0x177: v177 = ISZERO v175
    0x178: v178(0x180) = CONST 
    0x17b: JUMPI v178(0x180), v177

    Begin block 0x17c
    prev=[0x174], succ=[]
    =================================
    0x17c: v17c(0x0) = CONST 
    0x17f: REVERT v17c(0x0), v17c(0x0)

    Begin block 0x180
    prev=[0x174], succ=[0x1aa2]
    =================================
    0x182: v182(0x1aa2) = CONST 
    0x185: v185(0x4) = CONST 
    0x187: v187 = CALLDATALOAD v185(0x4)
    0x188: v188(0x43d) = CONST 
    0x18b: v18b_0 = CALLPRIVATE v188(0x43d), v187, v182(0x1aa2)

    Begin block 0x1aa2
    prev=[0x180], succ=[]
    =================================
    0x1aa3: v1aa3(0x40) = CONST 
    0x1aa6: v1aa6 = MLOAD v1aa3(0x40)
    0x1aa9: MSTORE v1aa6, v18b_0
    0x1aaa: v1aaa = MLOAD v1aa3(0x40)
    0x1aae: v1aae = SUB v1aa6, v1aaa
    0x1aaf: v1aaf(0x20) = CONST 
    0x1ab1: v1ab1 = ADD v1aaf(0x20), v1aae
    0x1ab3: RETURN v1aaa, v1ab1

}

function buyTokens()() public {
    Begin block 0x18c
    prev=[], succ=[0x1ad3]
    =================================
    0x18d: v18d(0x1ad3) = CONST 
    0x190: v190(0x4e4) = CONST 
    0x193: CALLPRIVATE v190(0x4e4), v18d(0x1ad3)

    Begin block 0x1ad3
    prev=[0x18c], succ=[]
    =================================
    0x1ad4: STOP 

}

function calculateTokenBuySimple(uint256)() public {
    Begin block 0x194
    prev=[], succ=[0x19c, 0x1a0]
    =================================
    0x195: v195 = CALLVALUE 
    0x197: v197 = ISZERO v195
    0x198: v198(0x1a0) = CONST 
    0x19b: JUMPI v198(0x1a0), v197

    Begin block 0x19c
    prev=[0x194], succ=[]
    =================================
    0x19c: v19c(0x0) = CONST 
    0x19f: REVERT v19c(0x0), v19c(0x0)

    Begin block 0x1a0
    prev=[0x194], succ=[0x1af4]
    =================================
    0x1a2: v1a2(0x1af4) = CONST 
    0x1a5: v1a5(0x4) = CONST 
    0x1a7: v1a7 = CALLDATALOAD v1a5(0x4)
    0x1a8: v1a8(0x599) = CONST 
    0x1ab: v1ab_0 = CALLPRIVATE v1a8(0x599), v1a7, v1a2(0x1af4)

    Begin block 0x1af4
    prev=[0x1a0], succ=[]
    =================================
    0x1af5: v1af5(0x40) = CONST 
    0x1af8: v1af8 = MLOAD v1af5(0x40)
    0x1afb: MSTORE v1af8, v1ab_0
    0x1afc: v1afc = MLOAD v1af5(0x40)
    0x1b00: v1b00 = SUB v1af8, v1afc
    0x1b01: v1b01(0x20) = CONST 
    0x1b03: v1b03 = ADD v1b01(0x20), v1b00
    0x1b05: RETURN v1afc, v1b03

}

function fallback()() public {
    Begin block 0x199c
    prev=[], succ=[]
    =================================
    0x199d: STOP 

}

function 0x1b1(v1b1arg0, v1b1arg1, v1b1arg2, v1b1arg3) private {
    Begin block 0x1b1
    prev=[], succ=[0x1c20x1b1]
    =================================
    0x1b2: v1b2(0x0) = CONST 
    0x1b4: v1b4(0x1f6) = CONST 
    0x1b7: v1b7(0x1c2) = CONST 
    0x1ba: v1ba(0x0) = CONST 
    0x1bc: v1bc = SLOAD v1ba(0x0)
    0x1be: v1be(0x5a6) = CONST 
    0x1c1: v1c1_0 = CALLPRIVATE v1be(0x5a6), v1b1arg0, v1bc, v1b7(0x1c2)

    Begin block 0x1c20x1b1
    prev=[0x1b1], succ=[0x1da0x1b1]
    =================================
    0x1c30x1b1: v1b11c3(0x1f1) = CONST 
    0x1c60x1b1: v1b11c6(0x1) = CONST 
    0x1c80x1b1: v1b11c8 = SLOAD v1b11c6(0x1)
    0x1c90x1b1: v1b11c9(0x1b25) = CONST 
    0x1cc0x1b1: v1b11cc(0x1eb) = CONST 
    0x1cf0x1b1: v1b11cf(0x1da) = CONST 
    0x1d20x1b1: v1b11d2(0x0) = CONST 
    0x1d40x1b1: v1b11d4 = SLOAD v1b11d2(0x0)
    0x1d60x1b1: v1b11d6(0x5a6) = CONST 
    0x1d90x1b1: v1b11d9_0 = CALLPRIVATE v1b11d6(0x5a6), v1b1arg1, v1b11d4, v1b11cf(0x1da)

    Begin block 0x1da0x1b1
    prev=[0x1c20x1b1], succ=[0x1b490x1b1]
    =================================
    0x1db0x1b1: v1b11db(0x1b49) = CONST 
    0x1de0x1b1: v1b11de(0x1) = CONST 
    0x1e00x1b1: v1b11e0 = SLOAD v1b11de(0x1)
    0x1e20x1b1: v1b11e2(0x5a6) = CONST 
    0x1e50x1b1: v1b11e5_0 = CALLPRIVATE v1b11e2(0x5a6), v1b1arg2, v1b11e0, v1b11db(0x1b49)

    Begin block 0x1b490x1b1
    prev=[0x1da0x1b1], succ=[0x1eb0x1b1]
    =================================
    0x1b4a0x1b1: v1b11b4a(0x5dc) = CONST 
    0x1b4d0x1b1: v1b11b4d_0 = CALLPRIVATE v1b11b4a(0x5dc), v1b11e5_0, v1b11d9_0, v1b11cc(0x1eb)

    Begin block 0x1eb0x1b1
    prev=[0x1b490x1b1], succ=[0x1b250x1b1]
    =================================
    0x1ed0x1b1: v1b11ed(0x5eb) = CONST 
    0x1f00x1b1: v1b11f0_0 = CALLPRIVATE v1b11ed(0x5eb), v1b1arg2, v1b11b4d_0, v1b11c9(0x1b25)

    Begin block 0x1b250x1b1
    prev=[0x1eb0x1b1], succ=[0x1f10x1b1]
    =================================
    0x1b260x1b1: v1b11b26(0x5dc) = CONST 
    0x1b290x1b1: v1b11b29_0 = CALLPRIVATE v1b11b26(0x5dc), v1b11f0_0, v1b11c8, v1b11c3(0x1f1)

    Begin block 0x1f10x1b1
    prev=[0x1b250x1b1], succ=[0x1f60x1b1]
    =================================
    0x1f20x1b1: v1b11f2(0x5eb) = CONST 
    0x1f50x1b1: v1b11f5_0 = CALLPRIVATE v1b11f2(0x5eb), v1b11b29_0, v1c1_0, v1b4(0x1f6)

    Begin block 0x1f60x1b1
    prev=[0x1f10x1b1], succ=[]
    =================================
    0x1fd0x1b1: RETURNPRIVATE v1b1arg3, v1b11f5_0

}

function 0x294(v294arg0, v294arg1, v294arg2) private {
    Begin block 0x294
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x295: v295(0x3) = CONST 
    0x297: v297 = SLOAD v295(0x3)
    0x298: v298(0x40) = CONST 
    0x29b: v29b = MLOAD v298(0x40)
    0x29c: v29c(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2be: MSTORE v29b, v29c(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2bf: v2bf = ADDRESS 
    0x2c0: v2c0(0x4) = CONST 
    0x2c3: v2c3 = ADD v29b, v2c0(0x4)
    0x2c4: MSTORE v2c3, v2bf
    0x2c6: v2c6 = MLOAD v298(0x40)
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: v2ca(0x332) = CONST 
    0x2d2: v2d2(0x1) = CONST 
    0x2d4: v2d4(0xa0) = CONST 
    0x2d6: v2d6(0x2) = CONST 
    0x2d8: v2d8(0x10000000000000000000000000000000000000000) = EXP v2d6(0x2), v2d4(0xa0)
    0x2d9: v2d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d8(0x10000000000000000000000000000000000000000), v2d2(0x1)
    0x2da: v2da = AND v2d9(0xffffffffffffffffffffffffffffffffffffffff), v297
    0x2dc: v2dc(0x70a08231) = CONST 
    0x2e2: v2e2(0x24) = CONST 
    0x2e6: v2e6 = ADD v29b, v2e2(0x24)
    0x2e8: v2e8(0x20) = CONST 
    0x2ef: v2ef = SUB v29b, v2c6
    0x2f0: v2f0 = ADD v2ef, v2e2(0x24)
    0x2f5: v2f5 = EXTCODESIZE v2da
    0x2f6: v2f6 = ISZERO v2f5
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x294], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x294], succ=[0x30c, 0x315]
    =================================
    0x303: v303 = GAS 
    0x304: v304 = CALL v303, v2da, v2c7(0x0), v2c6, v2f0, v2c6, v2e8(0x20)
    0x305: v305 = ISZERO v304
    0x307: v307 = ISZERO v305
    0x308: v308(0x315) = CONST 
    0x30b: JUMPI v308(0x315), v307

    Begin block 0x30c
    prev=[0x301], succ=[]
    =================================
    0x30c: v30c = RETURNDATASIZE 
    0x30d: v30d(0x0) = CONST 
    0x310: RETURNDATACOPY v30d(0x0), v30d(0x0), v30c
    0x311: v311 = RETURNDATASIZE 
    0x312: v312(0x0) = CONST 
    0x314: REVERT v312(0x0), v311

    Begin block 0x315
    prev=[0x301], succ=[0x327, 0x32b]
    =================================
    0x31a: v31a(0x40) = CONST 
    0x31c: v31c = MLOAD v31a(0x40)
    0x31d: v31d = RETURNDATASIZE 
    0x31e: v31e(0x20) = CONST 
    0x321: v321 = LT v31d, v31e(0x20)
    0x322: v322 = ISZERO v321
    0x323: v323(0x32b) = CONST 
    0x326: JUMPI v323(0x32b), v322

    Begin block 0x327
    prev=[0x315], succ=[]
    =================================
    0x327: v327(0x0) = CONST 
    0x32a: REVERT v327(0x0), v327(0x0)

    Begin block 0x32b
    prev=[0x315], succ=[0x1b10x294]
    =================================
    0x32d: v32d = MLOAD v31c
    0x32e: v32e(0x1b1) = CONST 
    0x331: JUMP v32e(0x1b1)

    Begin block 0x1b10x294
    prev=[0x32b], succ=[0x1c20x294]
    =================================
    0x1b20x294: v2941b2(0x0) = CONST 
    0x1b40x294: v2941b4(0x1f6) = CONST 
    0x1b70x294: v2941b7(0x1c2) = CONST 
    0x1ba0x294: v2941ba(0x0) = CONST 
    0x1bc0x294: v2941bc = SLOAD v2941ba(0x0)
    0x1be0x294: v2941be(0x5a6) = CONST 
    0x1c10x294: v2941c1_0 = CALLPRIVATE v2941be(0x5a6), v32d, v2941bc, v2941b7(0x1c2)

    Begin block 0x1c20x294
    prev=[0x1b10x294], succ=[0x1da0x294]
    =================================
    0x1c30x294: v2941c3(0x1f1) = CONST 
    0x1c60x294: v2941c6(0x1) = CONST 
    0x1c80x294: v2941c8 = SLOAD v2941c6(0x1)
    0x1c90x294: v2941c9(0x1b25) = CONST 
    0x1cc0x294: v2941cc(0x1eb) = CONST 
    0x1cf0x294: v2941cf(0x1da) = CONST 
    0x1d20x294: v2941d2(0x0) = CONST 
    0x1d40x294: v2941d4 = SLOAD v2941d2(0x0)
    0x1d60x294: v2941d6(0x5a6) = CONST 
    0x1d90x294: v2941d9_0 = CALLPRIVATE v2941d6(0x5a6), v294arg0, v2941d4, v2941cf(0x1da)

    Begin block 0x1da0x294
    prev=[0x1c20x294], succ=[0x1b490x294]
    =================================
    0x1db0x294: v2941db(0x1b49) = CONST 
    0x1de0x294: v2941de(0x1) = CONST 
    0x1e00x294: v2941e0 = SLOAD v2941de(0x1)
    0x1e20x294: v2941e2(0x5a6) = CONST 
    0x1e50x294: v2941e5_0 = CALLPRIVATE v2941e2(0x5a6), v294arg1, v2941e0, v2941db(0x1b49)

    Begin block 0x1b490x294
    prev=[0x1da0x294], succ=[0x1eb0x294]
    =================================
    0x1b4a0x294: v2941b4a(0x5dc) = CONST 
    0x1b4d0x294: v2941b4d_0 = CALLPRIVATE v2941b4a(0x5dc), v2941e5_0, v2941d9_0, v2941cc(0x1eb)

    Begin block 0x1eb0x294
    prev=[0x1b490x294], succ=[0x1b250x294]
    =================================
    0x1ed0x294: v2941ed(0x5eb) = CONST 
    0x1f00x294: v2941f0_0 = CALLPRIVATE v2941ed(0x5eb), v294arg1, v2941b4d_0, v2941c9(0x1b25)

    Begin block 0x1b250x294
    prev=[0x1eb0x294], succ=[0x1f10x294]
    =================================
    0x1b260x294: v2941b26(0x5dc) = CONST 
    0x1b290x294: v2941b29_0 = CALLPRIVATE v2941b26(0x5dc), v2941f0_0, v2941c8, v2941c3(0x1f1)

    Begin block 0x1f10x294
    prev=[0x1b250x294], succ=[0x1f60x294]
    =================================
    0x1f20x294: v2941f2(0x5eb) = CONST 
    0x1f50x294: v2941f5_0 = CALLPRIVATE v2941f2(0x5eb), v2941b29_0, v2941c1_0, v2941b4(0x1f6)

    Begin block 0x1f60x294
    prev=[0x1f10x294], succ=[0x332]
    =================================
    0x1fd0x294: JUMP v2ca(0x332)

    Begin block 0x332
    prev=[0x1f60x294], succ=[]
    =================================
    0x338: RETURNPRIVATE v294arg2, v2941f5_0

}

function 0x339(v339arg0, v339arg1, v339arg2, v339arg3, v339arg4) private {
    Begin block 0x339
    prev=[], succ=[0x34f, 0x353]
    =================================
    0x33a: v33a(0x2) = CONST 
    0x33c: v33c = SLOAD v33a(0x2)
    0x33d: v33d(0x0) = CONST 
    0x340: v340(0x1) = CONST 
    0x342: v342(0xa0) = CONST 
    0x344: v344(0x2) = CONST 
    0x346: v346(0x10000000000000000000000000000000000000000) = EXP v344(0x2), v342(0xa0)
    0x347: v347(0xffffffffffffffffffffffffffffffffffffffff) = SUB v346(0x10000000000000000000000000000000000000000), v340(0x1)
    0x348: v348 = AND v347(0xffffffffffffffffffffffffffffffffffffffff), v33c
    0x349: v349 = CALLER 
    0x34a: v34a = EQ v349, v348
    0x34b: v34b(0x353) = CONST 
    0x34e: JUMPI v34b(0x353), v34a

    Begin block 0x34f
    prev=[0x339], succ=[]
    =================================
    0x34f: v34f(0x0) = CONST 
    0x352: REVERT v34f(0x0), v34f(0x0)

    Begin block 0x353
    prev=[0x339], succ=[0x35c]
    =================================
    0x354: v354(0x35c) = CONST 
    0x358: v358(0x43d) = CONST 
    0x35b: v35b_0 = CALLPRIVATE v358(0x43d), v339arg2, v354(0x35c)

    Begin block 0x35c
    prev=[0x353], succ=[0x3cf, 0x3d3]
    =================================
    0x35d: v35d(0x3) = CONST 
    0x35f: v35f = SLOAD v35d(0x3)
    0x360: v360(0x40) = CONST 
    0x363: v363 = MLOAD v360(0x40)
    0x364: v364(0x23b872dd00000000000000000000000000000000000000000000000000000000) = CONST 
    0x386: MSTORE v363, v364(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x387: v387(0x1) = CONST 
    0x389: v389(0xa0) = CONST 
    0x38b: v38b(0x2) = CONST 
    0x38d: v38d(0x10000000000000000000000000000000000000000) = EXP v38b(0x2), v389(0xa0)
    0x38e: v38e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38d(0x10000000000000000000000000000000000000000), v387(0x1)
    0x391: v391 = AND v38e(0xffffffffffffffffffffffffffffffffffffffff), v339arg3
    0x392: v392(0x4) = CONST 
    0x395: v395 = ADD v363, v392(0x4)
    0x396: MSTORE v395, v391
    0x397: v397 = ADDRESS 
    0x398: v398(0x24) = CONST 
    0x39b: v39b = ADD v363, v398(0x24)
    0x39c: MSTORE v39b, v397
    0x39d: v39d(0x44) = CONST 
    0x3a0: v3a0 = ADD v363, v39d(0x44)
    0x3a3: MSTORE v3a0, v339arg2
    0x3a5: v3a5 = MLOAD v360(0x40)
    0x3aa: v3aa = AND v35f, v38e(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ac: v3ac(0x23b872dd) = CONST 
    0x3b2: v3b2(0x64) = CONST 
    0x3b6: v3b6 = ADD v363, v3b2(0x64)
    0x3b8: v3b8(0x20) = CONST 
    0x3c0: v3c0 = SUB v363, v3a5
    0x3c1: v3c1 = ADD v3c0, v3b2(0x64)
    0x3c3: v3c3(0x0) = CONST 
    0x3c7: v3c7 = EXTCODESIZE v3aa
    0x3c8: v3c8 = ISZERO v3c7
    0x3ca: v3ca = ISZERO v3c8
    0x3cb: v3cb(0x3d3) = CONST 
    0x3ce: JUMPI v3cb(0x3d3), v3ca

    Begin block 0x3cf
    prev=[0x35c], succ=[]
    =================================
    0x3cf: v3cf(0x0) = CONST 
    0x3d2: REVERT v3cf(0x0), v3cf(0x0)

    Begin block 0x3d3
    prev=[0x35c], succ=[0x3de, 0x3e7]
    =================================
    0x3d5: v3d5 = GAS 
    0x3d6: v3d6 = CALL v3d5, v3aa, v3c3(0x0), v3a5, v3c1, v3a5, v3b8(0x20)
    0x3d7: v3d7 = ISZERO v3d6
    0x3d9: v3d9 = ISZERO v3d7
    0x3da: v3da(0x3e7) = CONST 
    0x3dd: JUMPI v3da(0x3e7), v3d9

    Begin block 0x3de
    prev=[0x3d3], succ=[]
    =================================
    0x3de: v3de = RETURNDATASIZE 
    0x3df: v3df(0x0) = CONST 
    0x3e2: RETURNDATACOPY v3df(0x0), v3df(0x0), v3de
    0x3e3: v3e3 = RETURNDATASIZE 
    0x3e4: v3e4(0x0) = CONST 
    0x3e6: REVERT v3e4(0x0), v3e3

    Begin block 0x3e7
    prev=[0x3d3], succ=[0x3f9, 0x3fd]
    =================================
    0x3ec: v3ec(0x40) = CONST 
    0x3ee: v3ee = MLOAD v3ec(0x40)
    0x3ef: v3ef = RETURNDATASIZE 
    0x3f0: v3f0(0x20) = CONST 
    0x3f3: v3f3 = LT v3ef, v3f0(0x20)
    0x3f4: v3f4 = ISZERO v3f3
    0x3f5: v3f5(0x3fd) = CONST 
    0x3f8: JUMPI v3f5(0x3fd), v3f4

    Begin block 0x3f9
    prev=[0x3e7], succ=[]
    =================================
    0x3f9: v3f9(0x0) = CONST 
    0x3fc: REVERT v3f9(0x0), v3f9(0x0)

    Begin block 0x3fd
    prev=[0x3e7], succ=[0x42c, 0x435]
    =================================
    0x400: v400(0x40) = CONST 
    0x402: v402 = MLOAD v400(0x40)
    0x403: v403(0x1) = CONST 
    0x405: v405(0xa0) = CONST 
    0x407: v407(0x2) = CONST 
    0x409: v409(0x10000000000000000000000000000000000000000) = EXP v407(0x2), v405(0xa0)
    0x40a: v40a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v409(0x10000000000000000000000000000000000000000), v403(0x1)
    0x40c: v40c = AND v339arg3, v40a(0xffffffffffffffffffffffffffffffffffffffff)
    0x40f: v40f = ISZERO v35b_0
    0x410: v410(0x8fc) = CONST 
    0x413: v413 = MUL v410(0x8fc), v40f
    0x417: v417(0x0) = CONST 
    0x41f: v41f = CALL v413, v40c, v35b_0, v402, v417(0x0), v402, v417(0x0)
    0x425: v425 = ISZERO v41f
    0x427: v427 = ISZERO v425
    0x428: v428(0x435) = CONST 
    0x42b: JUMPI v428(0x435), v427

    Begin block 0x42c
    prev=[0x3fd], succ=[]
    =================================
    0x42c: v42c = RETURNDATASIZE 
    0x42d: v42d(0x0) = CONST 
    0x430: RETURNDATACOPY v42d(0x0), v42d(0x0), v42c
    0x431: v431 = RETURNDATASIZE 
    0x432: v432(0x0) = CONST 
    0x434: REVERT v432(0x0), v431

    Begin block 0x435
    prev=[0x3fd], succ=[]
    =================================
    0x43c: RETURNPRIVATE v339arg4

}

function 0x43d(v43darg0, v43darg1) private {
    Begin block 0x43d
    prev=[], succ=[0x4a7, 0x4ab]
    =================================
    0x43e: v43e(0x3) = CONST 
    0x440: v440 = SLOAD v43e(0x3)
    0x441: v441(0x40) = CONST 
    0x444: v444 = MLOAD v441(0x40)
    0x445: v445(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x467: MSTORE v444, v445(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x468: v468 = ADDRESS 
    0x469: v469(0x4) = CONST 
    0x46c: v46c = ADD v444, v469(0x4)
    0x46d: MSTORE v46c, v468
    0x46f: v46f = MLOAD v441(0x40)
    0x470: v470(0x0) = CONST 
    0x473: v473(0x1b6d) = CONST 
    0x479: v479(0x1) = CONST 
    0x47b: v47b(0xa0) = CONST 
    0x47d: v47d(0x2) = CONST 
    0x47f: v47f(0x10000000000000000000000000000000000000000) = EXP v47d(0x2), v47b(0xa0)
    0x480: v480(0xffffffffffffffffffffffffffffffffffffffff) = SUB v47f(0x10000000000000000000000000000000000000000), v479(0x1)
    0x483: v483 = AND v440, v480(0xffffffffffffffffffffffffffffffffffffffff)
    0x485: v485(0x70a08231) = CONST 
    0x48b: v48b(0x24) = CONST 
    0x48f: v48f = ADD v444, v48b(0x24)
    0x491: v491(0x20) = CONST 
    0x499: v499 = SUB v444, v46f
    0x49a: v49a = ADD v499, v48b(0x24)
    0x49f: v49f = EXTCODESIZE v483
    0x4a0: v4a0 = ISZERO v49f
    0x4a2: v4a2 = ISZERO v4a0
    0x4a3: v4a3(0x4ab) = CONST 
    0x4a6: JUMPI v4a3(0x4ab), v4a2

    Begin block 0x4a7
    prev=[0x43d], succ=[]
    =================================
    0x4a7: v4a7(0x0) = CONST 
    0x4aa: REVERT v4a7(0x0), v4a7(0x0)

    Begin block 0x4ab
    prev=[0x43d], succ=[0x4b6, 0x4bf]
    =================================
    0x4ad: v4ad = GAS 
    0x4ae: v4ae = CALL v4ad, v483, v470(0x0), v46f, v49a, v46f, v491(0x20)
    0x4af: v4af = ISZERO v4ae
    0x4b1: v4b1 = ISZERO v4af
    0x4b2: v4b2(0x4bf) = CONST 
    0x4b5: JUMPI v4b2(0x4bf), v4b1

    Begin block 0x4b6
    prev=[0x4ab], succ=[]
    =================================
    0x4b6: v4b6 = RETURNDATASIZE 
    0x4b7: v4b7(0x0) = CONST 
    0x4ba: RETURNDATACOPY v4b7(0x0), v4b7(0x0), v4b6
    0x4bb: v4bb = RETURNDATASIZE 
    0x4bc: v4bc(0x0) = CONST 
    0x4be: REVERT v4bc(0x0), v4bb

    Begin block 0x4bf
    prev=[0x4ab], succ=[0x4d1, 0x4d5]
    =================================
    0x4c4: v4c4(0x40) = CONST 
    0x4c6: v4c6 = MLOAD v4c4(0x40)
    0x4c7: v4c7 = RETURNDATASIZE 
    0x4c8: v4c8(0x20) = CONST 
    0x4cb: v4cb = LT v4c7, v4c8(0x20)
    0x4cc: v4cc = ISZERO v4cb
    0x4cd: v4cd(0x4d5) = CONST 
    0x4d0: JUMPI v4cd(0x4d5), v4cc

    Begin block 0x4d1
    prev=[0x4bf], succ=[]
    =================================
    0x4d1: v4d1(0x0) = CONST 
    0x4d4: REVERT v4d1(0x0), v4d1(0x0)

    Begin block 0x4d5
    prev=[0x4bf], succ=[0x1b10x43d]
    =================================
    0x4d7: v4d7 = MLOAD v4c6
    0x4d8: v4d8 = ADDRESS 
    0x4d9: v4d9 = BALANCE v4d8
    0x4da: v4da(0x1b1) = CONST 
    0x4dd: JUMP v4da(0x1b1)

    Begin block 0x1b10x43d
    prev=[0x4d5], succ=[0x1c20x43d]
    =================================
    0x1b20x43d: v43d1b2(0x0) = CONST 
    0x1b40x43d: v43d1b4(0x1f6) = CONST 
    0x1b70x43d: v43d1b7(0x1c2) = CONST 
    0x1ba0x43d: v43d1ba(0x0) = CONST 
    0x1bc0x43d: v43d1bc = SLOAD v43d1ba(0x0)
    0x1be0x43d: v43d1be(0x5a6) = CONST 
    0x1c10x43d: v43d1c1_0 = CALLPRIVATE v43d1be(0x5a6), v4d9, v43d1bc, v43d1b7(0x1c2)

    Begin block 0x1c20x43d
    prev=[0x1b10x43d], succ=[0x1da0x43d]
    =================================
    0x1c30x43d: v43d1c3(0x1f1) = CONST 
    0x1c60x43d: v43d1c6(0x1) = CONST 
    0x1c80x43d: v43d1c8 = SLOAD v43d1c6(0x1)
    0x1c90x43d: v43d1c9(0x1b25) = CONST 
    0x1cc0x43d: v43d1cc(0x1eb) = CONST 
    0x1cf0x43d: v43d1cf(0x1da) = CONST 
    0x1d20x43d: v43d1d2(0x0) = CONST 
    0x1d40x43d: v43d1d4 = SLOAD v43d1d2(0x0)
    0x1d60x43d: v43d1d6(0x5a6) = CONST 
    0x1d90x43d: v43d1d9_0 = CALLPRIVATE v43d1d6(0x5a6), v4d7, v43d1d4, v43d1cf(0x1da)

    Begin block 0x1da0x43d
    prev=[0x1c20x43d], succ=[0x1b490x43d]
    =================================
    0x1db0x43d: v43d1db(0x1b49) = CONST 
    0x1de0x43d: v43d1de(0x1) = CONST 
    0x1e00x43d: v43d1e0 = SLOAD v43d1de(0x1)
    0x1e20x43d: v43d1e2(0x5a6) = CONST 
    0x1e50x43d: v43d1e5_0 = CALLPRIVATE v43d1e2(0x5a6), v43darg0, v43d1e0, v43d1db(0x1b49)

    Begin block 0x1b490x43d
    prev=[0x1da0x43d], succ=[0x1eb0x43d]
    =================================
    0x1b4a0x43d: v43d1b4a(0x5dc) = CONST 
    0x1b4d0x43d: v43d1b4d_0 = CALLPRIVATE v43d1b4a(0x5dc), v43d1e5_0, v43d1d9_0, v43d1cc(0x1eb)

    Begin block 0x1eb0x43d
    prev=[0x1b490x43d], succ=[0x1b250x43d]
    =================================
    0x1ed0x43d: v43d1ed(0x5eb) = CONST 
    0x1f00x43d: v43d1f0_0 = CALLPRIVATE v43d1ed(0x5eb), v43darg0, v43d1b4d_0, v43d1c9(0x1b25)

    Begin block 0x1b250x43d
    prev=[0x1eb0x43d], succ=[0x1f10x43d]
    =================================
    0x1b260x43d: v43d1b26(0x5dc) = CONST 
    0x1b290x43d: v43d1b29_0 = CALLPRIVATE v43d1b26(0x5dc), v43d1f0_0, v43d1c8, v43d1c3(0x1f1)

    Begin block 0x1f10x43d
    prev=[0x1b250x43d], succ=[0x1f60x43d]
    =================================
    0x1f20x43d: v43d1f2(0x5eb) = CONST 
    0x1f50x43d: v43d1f5_0 = CALLPRIVATE v43d1f2(0x5eb), v43d1b29_0, v43d1c1_0, v43d1b4(0x1f6)

    Begin block 0x1f60x43d
    prev=[0x1f10x43d], succ=[0x1b6d]
    =================================
    0x1fd0x43d: JUMP v473(0x1b6d)

    Begin block 0x1b6d
    prev=[0x1f60x43d], succ=[]
    =================================
    0x1b72: RETURNPRIVATE v43darg1, v43d1f5_0

}

function 0x4e4(v4e4arg0) private {
    Begin block 0x4e4
    prev=[], succ=[0x602]
    =================================
    0x4e5: v4e5(0x0) = CONST 
    0x4e7: v4e7(0x4fa) = CONST 
    0x4ea: v4ea = CALLVALUE 
    0x4eb: v4eb(0x4f5) = CONST 
    0x4ee: v4ee = ADDRESS 
    0x4ef: v4ef = BALANCE v4ee
    0x4f1: v4f1(0x602) = CONST 
    0x4f4: JUMP v4f1(0x602)

    Begin block 0x602
    prev=[0x4e4], succ=[0x60d, 0x60e]
    =================================
    0x603: v603(0x0) = CONST 
    0x607: v607 = GT v4ea, v4ef
    0x608: v608 = ISZERO v607
    0x609: v609(0x60e) = CONST 
    0x60c: JUMPI v609(0x60e), v608

    Begin block 0x60d
    prev=[0x602], succ=[]
    =================================
    0x60d: THROW 

    Begin block 0x60e
    prev=[0x602], succ=[0x4f5]
    =================================
    0x611: v611 = SUB v4ef, v4ea
    0x613: JUMP v4eb(0x4f5)

    Begin block 0x4f5
    prev=[0x60e], succ=[0x4fa]
    =================================
    0x4f6: v4f6(0x294) = CONST 
    0x4f9: v4f9_0 = CALLPRIVATE v4f6(0x294), v611, v4ea, v4e7(0x4fa)

    Begin block 0x4fa
    prev=[0x4f5], succ=[0x566, 0x56a]
    =================================
    0x4fb: v4fb(0x3) = CONST 
    0x4fd: v4fd = SLOAD v4fb(0x3)
    0x4fe: v4fe(0x40) = CONST 
    0x501: v501 = MLOAD v4fe(0x40)
    0x502: v502(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x524: MSTORE v501, v502(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x525: v525 = CALLER 
    0x526: v526(0x4) = CONST 
    0x529: v529 = ADD v501, v526(0x4)
    0x52a: MSTORE v529, v525
    0x52b: v52b(0x24) = CONST 
    0x52e: v52e = ADD v501, v52b(0x24)
    0x531: MSTORE v52e, v4f9_0
    0x533: v533 = MLOAD v4fe(0x40)
    0x537: v537(0x1) = CONST 
    0x539: v539(0xa0) = CONST 
    0x53b: v53b(0x2) = CONST 
    0x53d: v53d(0x10000000000000000000000000000000000000000) = EXP v53b(0x2), v539(0xa0)
    0x53e: v53e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53d(0x10000000000000000000000000000000000000000), v537(0x1)
    0x541: v541 = AND v4fd, v53e(0xffffffffffffffffffffffffffffffffffffffff)
    0x543: v543(0xa9059cbb) = CONST 
    0x549: v549(0x44) = CONST 
    0x54d: v54d = ADD v501, v549(0x44)
    0x54f: v54f(0x20) = CONST 
    0x557: v557 = SUB v501, v533
    0x558: v558 = ADD v557, v549(0x44)
    0x55a: v55a(0x0) = CONST 
    0x55e: v55e = EXTCODESIZE v541
    0x55f: v55f = ISZERO v55e
    0x561: v561 = ISZERO v55f
    0x562: v562(0x56a) = CONST 
    0x565: JUMPI v562(0x56a), v561

    Begin block 0x566
    prev=[0x4fa], succ=[]
    =================================
    0x566: v566(0x0) = CONST 
    0x569: REVERT v566(0x0), v566(0x0)

    Begin block 0x56a
    prev=[0x4fa], succ=[0x575, 0x57e]
    =================================
    0x56c: v56c = GAS 
    0x56d: v56d = CALL v56c, v541, v55a(0x0), v533, v558, v533, v54f(0x20)
    0x56e: v56e = ISZERO v56d
    0x570: v570 = ISZERO v56e
    0x571: v571(0x57e) = CONST 
    0x574: JUMPI v571(0x57e), v570

    Begin block 0x575
    prev=[0x56a], succ=[]
    =================================
    0x575: v575 = RETURNDATASIZE 
    0x576: v576(0x0) = CONST 
    0x579: RETURNDATACOPY v576(0x0), v576(0x0), v575
    0x57a: v57a = RETURNDATASIZE 
    0x57b: v57b(0x0) = CONST 
    0x57d: REVERT v57b(0x0), v57a

    Begin block 0x57e
    prev=[0x56a], succ=[0x590, 0x594]
    =================================
    0x583: v583(0x40) = CONST 
    0x585: v585 = MLOAD v583(0x40)
    0x586: v586 = RETURNDATASIZE 
    0x587: v587(0x20) = CONST 
    0x58a: v58a = LT v586, v587(0x20)
    0x58b: v58b = ISZERO v58a
    0x58c: v58c(0x594) = CONST 
    0x58f: JUMPI v58c(0x594), v58b

    Begin block 0x590
    prev=[0x57e], succ=[]
    =================================
    0x590: v590(0x0) = CONST 
    0x593: REVERT v590(0x0), v590(0x0)

    Begin block 0x594
    prev=[0x57e], succ=[]
    =================================
    0x598: RETURNPRIVATE v4e4arg0

}

function 0x599(v599arg0, v599arg1) private {
    Begin block 0x599
    prev=[], succ=[0x1b92]
    =================================
    0x59a: v59a(0x0) = CONST 
    0x59c: v59c(0x1b92) = CONST 
    0x5a0: v5a0 = ADDRESS 
    0x5a1: v5a1 = BALANCE v5a0
    0x5a2: v5a2(0x294) = CONST 
    0x5a5: v5a5_0 = CALLPRIVATE v5a2(0x294), v5a1, v599arg0, v59c(0x1b92)

    Begin block 0x1b92
    prev=[0x599], succ=[]
    =================================
    0x1b97: RETURNPRIVATE v599arg1, v5a5_0

}

function 0x5a6(v5a6arg0, v5a6arg1, v5a6arg2) private {
    Begin block 0x5a6
    prev=[], succ=[0x5b1, 0x5b9]
    =================================
    0x5a7: v5a7(0x0) = CONST 
    0x5ab: v5ab = ISZERO v5a6arg1
    0x5ac: v5ac = ISZERO v5ab
    0x5ad: v5ad(0x5b9) = CONST 
    0x5b0: JUMPI v5ad(0x5b9), v5ac

    Begin block 0x5b1
    prev=[0x5a6], succ=[0x1bb7]
    =================================
    0x5b1: v5b1(0x0) = CONST 
    0x5b5: v5b5(0x1bb7) = CONST 
    0x5b8: JUMP v5b5(0x1bb7)

    Begin block 0x1bb7
    prev=[0x5b1], succ=[]
    =================================
    0x1bbd: RETURNPRIVATE v5a6arg2, v5b1(0x0)

    Begin block 0x5b9
    prev=[0x5a6], succ=[0x5c8, 0x5c9]
    =================================
    0x5bd: v5bd = MUL v5a6arg0, v5a6arg1
    0x5c2: v5c2 = ISZERO v5a6arg1
    0x5c3: v5c3 = ISZERO v5c2
    0x5c4: v5c4(0x5c9) = CONST 
    0x5c7: JUMPI v5c4(0x5c9), v5c3

    Begin block 0x5c8
    prev=[0x5b9], succ=[]
    =================================
    0x5c8: THROW 

    Begin block 0x5c9
    prev=[0x5b9], succ=[0x5d0, 0x1bdd]
    =================================
    0x5ca: v5ca = DIV v5bd, v5a6arg1
    0x5cb: v5cb = EQ v5ca, v5a6arg0
    0x5cc: v5cc(0x1bdd) = CONST 
    0x5cf: JUMPI v5cc(0x1bdd), v5cb

    Begin block 0x5d0
    prev=[0x5c9], succ=[]
    =================================
    0x5d0: THROW 

    Begin block 0x1bdd
    prev=[0x5c9], succ=[0x2a1d]
    =================================
    0x22aa: v22aa(0x2a1d) = CONST 
    0x22ca: JUMP v22aa(0x2a1d)

    Begin block 0x2a1d
    prev=[0x1bdd], succ=[]
    =================================
    0x2a23: RETURNPRIVATE v5a6arg2, v5bd

}

function 0x5dc(v5dcarg0, v5dcarg1, v5dcarg2) private {
    Begin block 0x5dc
    prev=[], succ=[0x5ea, 0x22ea]
    =================================
    0x5dd: v5dd(0x0) = CONST 
    0x5e1: v5e1 = ADD v5dcarg0, v5dcarg1
    0x5e4: v5e4 = LT v5e1, v5dcarg1
    0x5e5: v5e5 = ISZERO v5e4
    0x5e6: v5e6(0x22ea) = CONST 
    0x5e9: JUMPI v5e6(0x22ea), v5e5

    Begin block 0x5ea
    prev=[0x5dc], succ=[]
    =================================
    0x5ea: THROW 

    Begin block 0x22ea
    prev=[0x5dc], succ=[0x2a43]
    =================================
    0x29b7: v29b7(0x2a43) = CONST 
    0x29d7: JUMP v29b7(0x2a43)

    Begin block 0x2a43
    prev=[0x22ea], succ=[]
    =================================
    0x2a49: RETURNPRIVATE v5dcarg2, v5e1

}

function 0x5eb(v5ebarg0, v5ebarg1, v5ebarg2) private {
    Begin block 0x5eb
    prev=[], succ=[0x5f8, 0x5f9]
    =================================
    0x5ec: v5ec(0x0) = CONST 
    0x5f2: v5f2 = ISZERO v5ebarg0
    0x5f3: v5f3 = ISZERO v5f2
    0x5f4: v5f4(0x5f9) = CONST 
    0x5f7: JUMPI v5f4(0x5f9), v5f3

    Begin block 0x5f8
    prev=[0x5eb], succ=[]
    =================================
    0x5f8: THROW 

    Begin block 0x5f9
    prev=[0x5eb], succ=[]
    =================================
    0x5fa: v5fa = DIV v5ebarg1, v5ebarg0
    0x601: RETURNPRIVATE v5ebarg2, v5fa

}

function getBalance()() public {
    Begin block 0x8f
    prev=[], succ=[0x97, 0x9b]
    =================================
    0x90: v90 = CALLVALUE 
    0x92: v92 = ISZERO v90
    0x93: v93(0x9b) = CONST 
    0x96: JUMPI v93(0x9b), v92

    Begin block 0x97
    prev=[0x8f], succ=[]
    =================================
    0x97: v97(0x0) = CONST 
    0x9a: REVERT v97(0x0), v97(0x0)

    Begin block 0x9b
    prev=[0x8f], succ=[0x1ac]
    =================================
    0x9d: v9d(0x19bd) = CONST 
    0xa0: va0(0x1ac) = CONST 
    0xa3: JUMP va0(0x1ac)

    Begin block 0x1ac
    prev=[0x9b], succ=[0x19bd]
    =================================
    0x1ad: v1ad = ADDRESS 
    0x1ae: v1ae = BALANCE v1ad
    0x1b0: JUMP v9d(0x19bd)

    Begin block 0x19bd
    prev=[0x1ac], succ=[]
    =================================
    0x19be: v19be(0x40) = CONST 
    0x19c1: v19c1 = MLOAD v19be(0x40)
    0x19c4: MSTORE v19c1, v1ae
    0x19c5: v19c5 = MLOAD v19be(0x40)
    0x19c9: v19c9 = SUB v19c1, v19c5
    0x19ca: v19ca(0x20) = CONST 
    0x19cc: v19cc = ADD v19ca(0x20), v19c9
    0x19ce: RETURN v19c5, v19cc

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0xb6
    prev=[], succ=[0xbe, 0xc2]
    =================================
    0xb7: vb7 = CALLVALUE 
    0xb9: vb9 = ISZERO vb7
    0xba: vba(0xc2) = CONST 
    0xbd: JUMPI vba(0xc2), vb9

    Begin block 0xbe
    prev=[0xb6], succ=[]
    =================================
    0xbe: vbe(0x0) = CONST 
    0xc1: REVERT vbe(0x0), vbe(0x0)

    Begin block 0xc2
    prev=[0xb6], succ=[0x19ee]
    =================================
    0xc4: vc4(0x19ee) = CONST 
    0xc7: vc7(0x4) = CONST 
    0xc9: vc9 = CALLDATALOAD vc7(0x4)
    0xca: vca(0x24) = CONST 
    0xcc: vcc = CALLDATALOAD vca(0x24)
    0xcd: vcd(0x44) = CONST 
    0xcf: vcf = CALLDATALOAD vcd(0x44)
    0xd0: vd0(0x1b1) = CONST 
    0xd3: vd3_0 = CALLPRIVATE vd0(0x1b1), vcf, vcc, vc9, vc4(0x19ee)

    Begin block 0x19ee
    prev=[0xc2], succ=[]
    =================================
    0x19ef: v19ef(0x40) = CONST 
    0x19f2: v19f2 = MLOAD v19ef(0x40)
    0x19f5: MSTORE v19f2, vd3_0
    0x19f6: v19f6 = MLOAD v19ef(0x40)
    0x19fa: v19fa = SUB v19f2, v19f6
    0x19fb: v19fb(0x20) = CONST 
    0x19fd: v19fd = ADD v19fb(0x20), v19fa
    0x19ff: RETURN v19f6, v19fd

}

function getTokenBalance()() public {
    Begin block 0xd4
    prev=[], succ=[0xe0, 0xdc]
    =================================
    0xd5: vd5 = CALLVALUE 
    0xd7: vd7 = ISZERO vd5
    0xd8: vd8(0xe0) = CONST 
    0xdb: JUMPI vd8(0xe0), vd7

    Begin block 0xe0
    prev=[0xd4], succ=[0x1fe]
    =================================
    0xe2: ve2(0x1a1f) = CONST 
    0xe5: ve5(0x1fe) = CONST 
    0xe8: JUMP ve5(0x1fe)

    Begin block 0x1fe
    prev=[0xe0], succ=[0x25f, 0x263]
    =================================
    0x1ff: v1ff(0x3) = CONST 
    0x201: v201 = SLOAD v1ff(0x3)
    0x202: v202(0x40) = CONST 
    0x205: v205 = MLOAD v202(0x40)
    0x206: v206(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x228: MSTORE v205, v206(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x229: v229 = ADDRESS 
    0x22a: v22a(0x4) = CONST 
    0x22d: v22d = ADD v205, v22a(0x4)
    0x22e: MSTORE v22d, v229
    0x230: v230 = MLOAD v202(0x40)
    0x231: v231(0x0) = CONST 
    0x234: v234(0x1) = CONST 
    0x236: v236(0xa0) = CONST 
    0x238: v238(0x2) = CONST 
    0x23a: v23a(0x10000000000000000000000000000000000000000) = EXP v238(0x2), v236(0xa0)
    0x23b: v23b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23a(0x10000000000000000000000000000000000000000), v234(0x1)
    0x23c: v23c = AND v23b(0xffffffffffffffffffffffffffffffffffffffff), v201
    0x23e: v23e(0x70a08231) = CONST 
    0x244: v244(0x24) = CONST 
    0x248: v248 = ADD v205, v244(0x24)
    0x24a: v24a(0x20) = CONST 
    0x251: v251 = SUB v205, v230
    0x252: v252 = ADD v251, v244(0x24)
    0x257: v257 = EXTCODESIZE v23c
    0x258: v258 = ISZERO v257
    0x25a: v25a = ISZERO v258
    0x25b: v25b(0x263) = CONST 
    0x25e: JUMPI v25b(0x263), v25a

    Begin block 0x25f
    prev=[0x1fe], succ=[]
    =================================
    0x25f: v25f(0x0) = CONST 
    0x262: REVERT v25f(0x0), v25f(0x0)

    Begin block 0x263
    prev=[0x1fe], succ=[0x26e, 0x277]
    =================================
    0x265: v265 = GAS 
    0x266: v266 = CALL v265, v23c, v231(0x0), v230, v252, v230, v24a(0x20)
    0x267: v267 = ISZERO v266
    0x269: v269 = ISZERO v267
    0x26a: v26a(0x277) = CONST 
    0x26d: JUMPI v26a(0x277), v269

    Begin block 0x26e
    prev=[0x263], succ=[]
    =================================
    0x26e: v26e = RETURNDATASIZE 
    0x26f: v26f(0x0) = CONST 
    0x272: RETURNDATACOPY v26f(0x0), v26f(0x0), v26e
    0x273: v273 = RETURNDATASIZE 
    0x274: v274(0x0) = CONST 
    0x276: REVERT v274(0x0), v273

    Begin block 0x277
    prev=[0x263], succ=[0x289, 0x28d]
    =================================
    0x27c: v27c(0x40) = CONST 
    0x27e: v27e = MLOAD v27c(0x40)
    0x27f: v27f = RETURNDATASIZE 
    0x280: v280(0x20) = CONST 
    0x283: v283 = LT v27f, v280(0x20)
    0x284: v284 = ISZERO v283
    0x285: v285(0x28d) = CONST 
    0x288: JUMPI v285(0x28d), v284

    Begin block 0x289
    prev=[0x277], succ=[]
    =================================
    0x289: v289(0x0) = CONST 
    0x28c: REVERT v289(0x0), v289(0x0)

    Begin block 0x28d
    prev=[0x277], succ=[0x1a1f]
    =================================
    0x28f: v28f = MLOAD v27e
    0x293: JUMP ve2(0x1a1f)

    Begin block 0x1a1f
    prev=[0x28d], succ=[]
    =================================
    0x1a20: v1a20(0x40) = CONST 
    0x1a23: v1a23 = MLOAD v1a20(0x40)
    0x1a26: MSTORE v1a23, v28f
    0x1a27: v1a27 = MLOAD v1a20(0x40)
    0x1a2b: v1a2b = SUB v1a23, v1a27
    0x1a2c: v1a2c(0x20) = CONST 
    0x1a2e: v1a2e = ADD v1a2c(0x20), v1a2b
    0x1a30: RETURN v1a27, v1a2e

    Begin block 0xdc
    prev=[0xd4], succ=[]
    =================================
    0xdc: vdc(0x0) = CONST 
    0xdf: REVERT vdc(0x0), vdc(0x0)

}

function calculateTokenBuy(uint256,uint256)() public {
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
    prev=[0xe9], succ=[0x1a50]
    =================================
    0xf7: vf7(0x1a50) = CONST 
    0xfa: vfa(0x4) = CONST 
    0xfc: vfc = CALLDATALOAD vfa(0x4)
    0xfd: vfd(0x24) = CONST 
    0xff: vff = CALLDATALOAD vfd(0x24)
    0x100: v100(0x294) = CONST 
    0x103: v103_0 = CALLPRIVATE v100(0x294), vff, vfc, vf7(0x1a50)

    Begin block 0x1a50
    prev=[0xf5], succ=[]
    =================================
    0x1a51: v1a51(0x40) = CONST 
    0x1a54: v1a54 = MLOAD v1a51(0x40)
    0x1a57: MSTORE v1a54, v103_0
    0x1a58: v1a58 = MLOAD v1a51(0x40)
    0x1a5c: v1a5c = SUB v1a54, v1a58
    0x1a5d: v1a5d(0x20) = CONST 
    0x1a5f: v1a5f = ADD v1a5d(0x20), v1a5c
    0x1a61: RETURN v1a58, v1a5f

}

