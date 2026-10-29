// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1315
// Public functions (9):
//   azbitToken()  [0x9ad5ea1e]
//   contractTokenBalance()  [0x9e9aed62]
//   fallback()  [0x00000000]
//   isOwner()  [0x8f32d59b]
//   owner()  [0x8da5cb5b]
//   renounceOwnership()  [0x715018a6]
//   sendTokens(address,uint256)  [0x5ab421d]
//   sendTokensArray(address[],uint256)  [0x36ea5d40]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
// Access-guarded functions (1):
//   renounceOwnership() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x8b00]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3100: v3100(0x8b00) = CONST 
    0x3120: JUMPI v3100(0x8b00), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x9500]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x5ab421d) = CONST 
    0x3b: v3b = EQ v34, v35(0x5ab421d)
    0x3b00: v3b00(0x9500) = CONST 
    0x3b20: JUMPI v3b00(0x9500), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x9f00]
    =================================
    0x41: v41(0x36ea5d40) = CONST 
    0x46: v46 = EQ v41(0x36ea5d40), v34
    0x4500: v4500(0x9f00) = CONST 
    0x4520: JUMPI v4500(0x9f00), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xa900]
    =================================
    0x4c: v4c(0x715018a6) = CONST 
    0x51: v51 = EQ v4c(0x715018a6), v34
    0x4f00: v4f00(0xa900) = CONST 
    0x4f20: JUMPI v4f00(0xa900), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xb300]
    =================================
    0x57: v57(0x8da5cb5b) = CONST 
    0x5c: v5c = EQ v57(0x8da5cb5b), v34
    0x5900: v5900(0xb300) = CONST 
    0x5920: JUMPI v5900(0xb300), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xbd00]
    =================================
    0x62: v62(0x8f32d59b) = CONST 
    0x67: v67 = EQ v62(0x8f32d59b), v34
    0x6300: v6300(0xbd00) = CONST 
    0x6320: JUMPI v6300(0xbd00), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xc700]
    =================================
    0x6d: v6d(0x9ad5ea1e) = CONST 
    0x72: v72 = EQ v6d(0x9ad5ea1e), v34
    0x6d00: v6d00(0xc700) = CONST 
    0x6d20: JUMPI v6d00(0xc700), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xd100]
    =================================
    0x78: v78(0x9e9aed62) = CONST 
    0x7d: v7d = EQ v78(0x9e9aed62), v34
    0x7700: v7700(0xd100) = CONST 
    0x7720: JUMPI v7700(0xd100), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8b00, 0xdb00]
    =================================
    0x83: v83(0xf2fde38b) = CONST 
    0x88: v88 = EQ v83(0xf2fde38b), v34
    0x8100: v8100(0xdb00) = CONST 
    0x8120: JUMPI v8100(0xdb00), v88

    Begin block 0x8b00
    prev=[0x0, 0x82], succ=[]
    =================================
    0x8b20: v8b20(0x8d) = CONST 
    0x8b40: CALLPRIVATE v8b20(0x8d)

    Begin block 0xdb00
    prev=[0x82], succ=[]
    =================================
    0xdb20: vdb20(0x187) = CONST 
    0xdb40: CALLPRIVATE vdb20(0x187)

    Begin block 0xd100
    prev=[0x77], succ=[]
    =================================
    0xd120: vd120(0x160) = CONST 
    0xd140: CALLPRIVATE vd120(0x160)

    Begin block 0xc700
    prev=[0x6c], succ=[]
    =================================
    0xc720: vc720(0x14b) = CONST 
    0xc740: CALLPRIVATE vc720(0x14b)

    Begin block 0xbd00
    prev=[0x61], succ=[]
    =================================
    0xbd20: vbd20(0x122) = CONST 
    0xbd40: CALLPRIVATE vbd20(0x122)

    Begin block 0xb300
    prev=[0x56], succ=[]
    =================================
    0xb320: vb320(0xf1) = CONST 
    0xb340: CALLPRIVATE vb320(0xf1)

    Begin block 0xa900
    prev=[0x4b], succ=[]
    =================================
    0xa920: va920(0xdc) = CONST 
    0xa940: CALLPRIVATE va920(0xdc)

    Begin block 0x9f00
    prev=[0x40], succ=[]
    =================================
    0x9f20: v9f20(0xb8) = CONST 
    0x9f40: CALLPRIVATE v9f20(0xb8)

    Begin block 0x9500
    prev=[0xd], succ=[]
    =================================
    0x9520: v9520(0x92) = CONST 
    0x9540: CALLPRIVATE v9520(0x92)

}

function isOwner()() public {
    Begin block 0x122
    prev=[], succ=[0x12a, 0x12e]
    =================================
    0x123: v123 = CALLVALUE 
    0x125: v125 = ISZERO v123
    0x126: v126(0x12e) = CONST 
    0x129: JUMPI v126(0x12e), v125

    Begin block 0x12a
    prev=[0x122], succ=[]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12d: REVERT v12a(0x0), v12a(0x0)

    Begin block 0x12e
    prev=[0x122], succ=[0x137]
    =================================
    0x130: v130(0x137) = CONST 
    0x133: v133(0x32b) = CONST 
    0x136: v136_0 = CALLPRIVATE v133(0x32b), v130(0x137)

    Begin block 0x137
    prev=[0x12e], succ=[]
    =================================
    0x138: v138(0x40) = CONST 
    0x13b: v13b = MLOAD v138(0x40)
    0x13d: v13d = ISZERO v136_0
    0x13e: v13e = ISZERO v13d
    0x140: MSTORE v13b, v13e
    0x141: v141 = MLOAD v138(0x40)
    0x145: v145 = SUB v13b, v141
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v145
    0x14a: RETURN v141, v148

}

function azbitToken()() public {
    Begin block 0x14b
    prev=[], succ=[0x153, 0x157]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14e: v14e = ISZERO v14c
    0x14f: v14f(0x157) = CONST 
    0x152: JUMPI v14f(0x157), v14e

    Begin block 0x153
    prev=[0x14b], succ=[]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: REVERT v153(0x0), v153(0x0)

    Begin block 0x157
    prev=[0x14b], succ=[0x33c]
    =================================
    0x159: v159(0x17ee) = CONST 
    0x15c: v15c(0x33c) = CONST 
    0x15f: JUMP v15c(0x33c)

    Begin block 0x33c
    prev=[0x157], succ=[0x17ee]
    =================================
    0x33d: v33d(0x1) = CONST 
    0x33f: v33f = SLOAD v33d(0x1)
    0x340: v340(0x1) = CONST 
    0x342: v342(0xa0) = CONST 
    0x344: v344(0x2) = CONST 
    0x346: v346(0x10000000000000000000000000000000000000000) = EXP v344(0x2), v342(0xa0)
    0x347: v347(0xffffffffffffffffffffffffffffffffffffffff) = SUB v346(0x10000000000000000000000000000000000000000), v340(0x1)
    0x348: v348 = AND v347(0xffffffffffffffffffffffffffffffffffffffff), v33f
    0x34a: JUMP v159(0x17ee)

    Begin block 0x17ee
    prev=[0x33c], succ=[]
    =================================
    0x17ef: v17ef(0x40) = CONST 
    0x17f2: v17f2 = MLOAD v17ef(0x40)
    0x17f3: v17f3(0x1) = CONST 
    0x17f5: v17f5(0xa0) = CONST 
    0x17f7: v17f7(0x2) = CONST 
    0x17f9: v17f9(0x10000000000000000000000000000000000000000) = EXP v17f7(0x2), v17f5(0xa0)
    0x17fa: v17fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17f9(0x10000000000000000000000000000000000000000), v17f3(0x1)
    0x17fd: v17fd = AND v348, v17fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x17ff: MSTORE v17f2, v17fd
    0x1800: v1800 = MLOAD v17ef(0x40)
    0x1804: v1804 = SUB v17f2, v1800
    0x1805: v1805(0x20) = CONST 
    0x1807: v1807 = ADD v1805(0x20), v1804
    0x1809: RETURN v1800, v1807

}

function contractTokenBalance()() public {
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
    prev=[0x160], succ=[0x34b]
    =================================
    0x16e: v16e(0x175) = CONST 
    0x171: v171(0x34b) = CONST 
    0x174: JUMP v171(0x34b)

    Begin block 0x34b
    prev=[0x16c], succ=[0x3ac, 0x3b0]
    =================================
    0x34c: v34c(0x1) = CONST 
    0x34e: v34e = SLOAD v34c(0x1)
    0x34f: v34f(0x40) = CONST 
    0x352: v352 = MLOAD v34f(0x40)
    0x353: v353(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0x375: MSTORE v352, v353(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x376: v376 = ADDRESS 
    0x377: v377(0x4) = CONST 
    0x37a: v37a = ADD v352, v377(0x4)
    0x37b: MSTORE v37a, v376
    0x37d: v37d = MLOAD v34f(0x40)
    0x37e: v37e(0x0) = CONST 
    0x381: v381(0x1) = CONST 
    0x383: v383(0xa0) = CONST 
    0x385: v385(0x2) = CONST 
    0x387: v387(0x10000000000000000000000000000000000000000) = EXP v385(0x2), v383(0xa0)
    0x388: v388(0xffffffffffffffffffffffffffffffffffffffff) = SUB v387(0x10000000000000000000000000000000000000000), v381(0x1)
    0x389: v389 = AND v388(0xffffffffffffffffffffffffffffffffffffffff), v34e
    0x38b: v38b(0x70a08231) = CONST 
    0x391: v391(0x24) = CONST 
    0x395: v395 = ADD v352, v391(0x24)
    0x397: v397(0x20) = CONST 
    0x39e: v39e = SUB v352, v37d
    0x39f: v39f = ADD v39e, v391(0x24)
    0x3a4: v3a4 = EXTCODESIZE v389
    0x3a5: v3a5 = ISZERO v3a4
    0x3a7: v3a7 = ISZERO v3a5
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x34b], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x34b], succ=[0x3bb, 0x3c4]
    =================================
    0x3b2: v3b2 = GAS 
    0x3b3: v3b3 = CALL v3b2, v389, v37e(0x0), v37d, v39f, v37d, v397(0x20)
    0x3b4: v3b4 = ISZERO v3b3
    0x3b6: v3b6 = ISZERO v3b4
    0x3b7: v3b7(0x3c4) = CONST 
    0x3ba: JUMPI v3b7(0x3c4), v3b6

    Begin block 0x3bb
    prev=[0x3b0], succ=[]
    =================================
    0x3bb: v3bb = RETURNDATASIZE 
    0x3bc: v3bc(0x0) = CONST 
    0x3bf: RETURNDATACOPY v3bc(0x0), v3bc(0x0), v3bb
    0x3c0: v3c0 = RETURNDATASIZE 
    0x3c1: v3c1(0x0) = CONST 
    0x3c3: REVERT v3c1(0x0), v3c0

    Begin block 0x3c4
    prev=[0x3b0], succ=[0x3d6, 0x3da]
    =================================
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3cc: v3cc = RETURNDATASIZE 
    0x3cd: v3cd(0x20) = CONST 
    0x3d0: v3d0 = LT v3cc, v3cd(0x20)
    0x3d1: v3d1 = ISZERO v3d0
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3c4], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3c4], succ=[0x175]
    =================================
    0x3dc: v3dc = MLOAD v3cb
    0x3e0: JUMP v16e(0x175)

    Begin block 0x175
    prev=[0x3da], succ=[]
    =================================
    0x176: v176(0x40) = CONST 
    0x179: v179 = MLOAD v176(0x40)
    0x17c: MSTORE v179, v3dc
    0x17d: v17d = MLOAD v176(0x40)
    0x181: v181 = SUB v179, v17d
    0x182: v182(0x20) = CONST 
    0x184: v184 = ADD v182(0x20), v181
    0x186: RETURN v17d, v184

}

function transferOwnership(address)() public {
    Begin block 0x187
    prev=[], succ=[0x18f, 0x193]
    =================================
    0x188: v188 = CALLVALUE 
    0x18a: v18a = ISZERO v188
    0x18b: v18b(0x193) = CONST 
    0x18e: JUMPI v18b(0x193), v18a

    Begin block 0x18f
    prev=[0x187], succ=[]
    =================================
    0x18f: v18f(0x0) = CONST 
    0x192: REVERT v18f(0x0), v18f(0x0)

    Begin block 0x193
    prev=[0x187], succ=[0x1829]
    =================================
    0x195: v195(0x1829) = CONST 
    0x198: v198(0x1) = CONST 
    0x19a: v19a(0xa0) = CONST 
    0x19c: v19c(0x2) = CONST 
    0x19e: v19e(0x10000000000000000000000000000000000000000) = EXP v19c(0x2), v19a(0xa0)
    0x19f: v19f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19e(0x10000000000000000000000000000000000000000), v198(0x1)
    0x1a0: v1a0(0x4) = CONST 
    0x1a2: v1a2 = CALLDATALOAD v1a0(0x4)
    0x1a3: v1a3 = AND v1a2, v19f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a4: v1a4(0x3e1) = CONST 
    0x1a7: CALLPRIVATE v1a4(0x3e1), v1a3, v195(0x1829)

    Begin block 0x1829
    prev=[0x193], succ=[]
    =================================
    0x182a: STOP 

}

function 0x1a8(v1a8arg0, v1a8arg1, v1a8arg2) private {
    Begin block 0x1a8
    prev=[], succ=[0x1b0]
    =================================
    0x1a9: v1a9(0x1b0) = CONST 
    0x1ac: v1ac(0x32b) = CONST 
    0x1af: v1af_0 = CALLPRIVATE v1ac(0x32b), v1a9(0x1b0)

    Begin block 0x1b0
    prev=[0x1a8], succ=[0x1b7, 0x1bb]
    =================================
    0x1b1: v1b1 = ISZERO v1af_0
    0x1b2: v1b2 = ISZERO v1b1
    0x1b3: v1b3(0x1bb) = CONST 
    0x1b6: JUMPI v1b3(0x1bb), v1b2

    Begin block 0x1b7
    prev=[0x1b0], succ=[]
    =================================
    0x1b7: v1b7(0x0) = CONST 
    0x1ba: REVERT v1b7(0x0), v1b7(0x0)

    Begin block 0x1bb
    prev=[0x1b0], succ=[0x184a]
    =================================
    0x1bc: v1bc(0x184a) = CONST 
    0x1c1: v1c1(0x400) = CONST 
    0x1c4: CALLPRIVATE v1c1(0x400), v1a8arg0, v1a8arg1, v1bc(0x184a)

    Begin block 0x184a
    prev=[0x1bb], succ=[]
    =================================
    0x184d: RETURNPRIVATE v1a8arg2

}

function 0x1c9(v1c9arg0, v1c9arg1, v1c9arg2, v1c9arg3) private {
    Begin block 0x1c9
    prev=[], succ=[0x1d3]
    =================================
    0x1ca: v1ca(0x0) = CONST 
    0x1cc: v1cc(0x1d3) = CONST 
    0x1cf: v1cf(0x32b) = CONST 
    0x1d2: v1d2_0 = CALLPRIVATE v1cf(0x32b), v1cc(0x1d3)

    Begin block 0x1d3
    prev=[0x1c9], succ=[0x1da, 0x1de]
    =================================
    0x1d4: v1d4 = ISZERO v1d2_0
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d3], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d3], succ=[0x1e7, 0x273]
    =================================
    0x1df: v1df(0x0) = CONST 
    0x1e2: v1e2 = GT v1c9arg1, v1df(0x0)
    0x1e3: v1e3(0x273) = CONST 
    0x1e6: JUMPI v1e3(0x273), v1e2

    Begin block 0x1e7
    prev=[0x1de], succ=[]
    =================================
    0x1e7: v1e7(0x40) = CONST 
    0x1ea: v1ea = MLOAD v1e7(0x40)
    0x1eb: v1eb(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x20d: MSTORE v1ea, v1eb(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x20e: v20e(0x20) = CONST 
    0x210: v210(0x4) = CONST 
    0x213: v213 = ADD v1ea, v210(0x4)
    0x214: MSTORE v213, v20e(0x20)
    0x215: v215(0x28) = CONST 
    0x217: v217(0x24) = CONST 
    0x21a: v21a = ADD v1ea, v217(0x24)
    0x21b: MSTORE v21a, v215(0x28)
    0x21c: v21c(0x4172726179206c656e6774682068617320746f20626520677265617465722074) = CONST 
    0x23d: v23d(0x44) = CONST 
    0x240: v240 = ADD v1ea, v23d(0x44)
    0x241: MSTORE v240, v21c(0x4172726179206c656e6774682068617320746f20626520677265617465722074)
    0x242: v242(0x68616e207a65726f000000000000000000000000000000000000000000000000) = CONST 
    0x263: v263(0x64) = CONST 
    0x266: v266 = ADD v1ea, v263(0x64)
    0x267: MSTORE v266, v242(0x68616e207a65726f000000000000000000000000000000000000000000000000)
    0x269: v269 = MLOAD v1e7(0x40)
    0x26d: v26d = SUB v1ea, v269
    0x26e: v26e(0x84) = CONST 
    0x270: v270 = ADD v26e(0x84), v26d
    0x272: REVERT v269, v270

    Begin block 0x273
    prev=[0x1de], succ=[0x277]
    =================================
    0x275: v275(0x0) = CONST 
    0xb78: vb78(0x277) = CONST 
    0xb98: JUMP vb78(0x277)

    Begin block 0x277
    prev=[0x273, 0x2a4], succ=[0x280, 0x2ac]
    =================================
    0x277_0x0: v277_0 = PHI v275(0x0), v2a7
    0x27a: v27a = LT v277_0, v1c9arg1
    0x27b: v27b = ISZERO v27a
    0x27c: v27c(0x2ac) = CONST 
    0x27f: JUMPI v27c(0x2ac), v27b

    Begin block 0x280
    prev=[0x277], succ=[0x28d, 0x28e]
    =================================
    0x280: v280(0x2a4) = CONST 
    0x280_0x0: v280_0 = PHI v275(0x0), v2a7
    0x288: v288 = LT v280_0, v1c9arg1
    0x289: v289(0x28e) = CONST 
    0x28c: JUMPI v289(0x28e), v288

    Begin block 0x28d
    prev=[0x280], succ=[]
    =================================
    0x28d: THROW 

    Begin block 0x28e
    prev=[0x280], succ=[0x4000x1c9]
    =================================
    0x28e_0x0: v28e_0 = PHI v275(0x0), v2a7
    0x291: v291(0x20) = CONST 
    0x293: v293 = MUL v291(0x20), v28e_0
    0x294: v294 = ADD v293, v1c9arg2
    0x295: v295 = CALLDATALOAD v294
    0x296: v296(0x1) = CONST 
    0x298: v298(0xa0) = CONST 
    0x29a: v29a(0x2) = CONST 
    0x29c: v29c(0x10000000000000000000000000000000000000000) = EXP v29a(0x2), v298(0xa0)
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29c(0x10000000000000000000000000000000000000000), v296(0x1)
    0x29e: v29e = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v295
    0x2a0: v2a0(0x400) = CONST 
    0x2a3: JUMP v2a0(0x400)

    Begin block 0x4000x1c9
    prev=[0x28e], succ=[0x46f0x1c9, 0x46b0x1c9]
    =================================
    0x4010x1c9: v1c9401(0x1) = CONST 
    0x4030x1c9: v1c9403 = SLOAD v1c9401(0x1)
    0x4040x1c9: v1c9404(0x40) = CONST 
    0x4070x1c9: v1c9407 = MLOAD v1c9404(0x40)
    0x4080x1c9: v1c9408(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x42a0x1c9: MSTORE v1c9407, v1c9408(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x42b0x1c9: v1c942b(0x1) = CONST 
    0x42d0x1c9: v1c942d(0xa0) = CONST 
    0x42f0x1c9: v1c942f(0x2) = CONST 
    0x4310x1c9: v1c9431(0x10000000000000000000000000000000000000000) = EXP v1c942f(0x2), v1c942d(0xa0)
    0x4320x1c9: v1c9432(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c9431(0x10000000000000000000000000000000000000000), v1c942b(0x1)
    0x4350x1c9: v1c9435 = AND v1c9432(0xffffffffffffffffffffffffffffffffffffffff), v29e
    0x4360x1c9: v1c9436(0x4) = CONST 
    0x4390x1c9: v1c9439 = ADD v1c9407, v1c9436(0x4)
    0x43a0x1c9: MSTORE v1c9439, v1c9435
    0x43b0x1c9: v1c943b(0x24) = CONST 
    0x43e0x1c9: v1c943e = ADD v1c9407, v1c943b(0x24)
    0x4410x1c9: MSTORE v1c943e, v1c9arg0
    0x4430x1c9: v1c9443 = MLOAD v1c9404(0x40)
    0x4470x1c9: v1c9447 = AND v1c9403, v1c9432(0xffffffffffffffffffffffffffffffffffffffff)
    0x4490x1c9: v1c9449(0xa9059cbb) = CONST 
    0x44f0x1c9: v1c944f(0x44) = CONST 
    0x4530x1c9: v1c9453 = ADD v1c9407, v1c944f(0x44)
    0x4550x1c9: v1c9455(0x20) = CONST 
    0x45c0x1c9: v1c945c = SUB v1c9407, v1c9443
    0x45d0x1c9: v1c945d = ADD v1c945c, v1c944f(0x44)
    0x45f0x1c9: v1c945f(0x0) = CONST 
    0x4630x1c9: v1c9463 = EXTCODESIZE v1c9447
    0x4640x1c9: v1c9464 = ISZERO v1c9463
    0x4660x1c9: v1c9466 = ISZERO v1c9464
    0x4670x1c9: v1c9467(0x46f) = CONST 
    0x46a0x1c9: JUMPI v1c9467(0x46f), v1c9466

    Begin block 0x46f0x1c9
    prev=[0x4000x1c9], succ=[0x47a0x1c9, 0x4830x1c9]
    =================================
    0x4710x1c9: v1c9471 = GAS 
    0x4720x1c9: v1c9472 = CALL v1c9471, v1c9447, v1c945f(0x0), v1c9443, v1c945d, v1c9443, v1c9455(0x20)
    0x4730x1c9: v1c9473 = ISZERO v1c9472
    0x4750x1c9: v1c9475 = ISZERO v1c9473
    0x4760x1c9: v1c9476(0x483) = CONST 
    0x4790x1c9: JUMPI v1c9476(0x483), v1c9475

    Begin block 0x47a0x1c9
    prev=[0x46f0x1c9], succ=[]
    =================================
    0x47a0x1c9: v1c947a = RETURNDATASIZE 
    0x47b0x1c9: v1c947b(0x0) = CONST 
    0x47e0x1c9: RETURNDATACOPY v1c947b(0x0), v1c947b(0x0), v1c947a
    0x47f0x1c9: v1c947f = RETURNDATASIZE 
    0x4800x1c9: v1c9480(0x0) = CONST 
    0x4820x1c9: REVERT v1c9480(0x0), v1c947f

    Begin block 0x4830x1c9
    prev=[0x46f0x1c9], succ=[0x4990x1c9, 0x4950x1c9]
    =================================
    0x4880x1c9: v1c9488(0x40) = CONST 
    0x48a0x1c9: v1c948a = MLOAD v1c9488(0x40)
    0x48b0x1c9: v1c948b = RETURNDATASIZE 
    0x48c0x1c9: v1c948c(0x20) = CONST 
    0x48f0x1c9: v1c948f = LT v1c948b, v1c948c(0x20)
    0x4900x1c9: v1c9490 = ISZERO v1c948f
    0x4910x1c9: v1c9491(0x499) = CONST 
    0x4940x1c9: JUMPI v1c9491(0x499), v1c9490

    Begin block 0x4990x1c9
    prev=[0x4830x1c9], succ=[0x186d0x1c9, 0x4a20x1c9]
    =================================
    0x49b0x1c9: v1c949b = MLOAD v1c948a
    0x49c0x1c9: v1c949c = ISZERO v1c949b
    0x49d0x1c9: v1c949d = ISZERO v1c949c
    0x49e0x1c9: v1c949e(0x186d) = CONST 
    0x4a10x1c9: JUMPI v1c949e(0x186d), v1c949d

    Begin block 0x186d0x1c9
    prev=[0x4990x1c9], succ=[0x2a4]
    =================================
    0x18700x1c9: JUMP v280(0x2a4)

    Begin block 0x2a4
    prev=[0x186d0x1c9], succ=[0x277]
    =================================
    0x2a4_0x0: v2a4_0 = PHI v275(0x0), v2a7
    0x2a5: v2a5(0x1) = CONST 
    0x2a7: v2a7 = ADD v2a5(0x1), v2a4_0
    0x2a8: v2a8(0x277) = CONST 
    0x2ab: JUMP v2a8(0x277)

    Begin block 0x4a20x1c9
    prev=[0x4990x1c9], succ=[]
    =================================
    0x4a20x1c9: v1c94a2(0x40) = CONST 
    0x4a50x1c9: v1c94a5 = MLOAD v1c94a2(0x40)
    0x4a60x1c9: v1c94a6(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4c80x1c9: MSTORE v1c94a5, v1c94a6(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x4c90x1c9: v1c94c9(0x20) = CONST 
    0x4cb0x1c9: v1c94cb(0x4) = CONST 
    0x4ce0x1c9: v1c94ce = ADD v1c94a5, v1c94cb(0x4)
    0x4cf0x1c9: MSTORE v1c94ce, v1c94c9(0x20)
    0x4d00x1c9: v1c94d0(0x1b) = CONST 
    0x4d20x1c9: v1c94d2(0x24) = CONST 
    0x4d50x1c9: v1c94d5 = ADD v1c94a5, v1c94d2(0x24)
    0x4d60x1c9: MSTORE v1c94d5, v1c94d0(0x1b)
    0x4d70x1c9: v1c94d7(0x546f6b656e732077657265206e6f74207472616e736665727265640000000000) = CONST 
    0x4f80x1c9: v1c94f8(0x44) = CONST 
    0x4fb0x1c9: v1c94fb = ADD v1c94a5, v1c94f8(0x44)
    0x4fc0x1c9: MSTORE v1c94fb, v1c94d7(0x546f6b656e732077657265206e6f74207472616e736665727265640000000000)
    0x4fe0x1c9: v1c94fe = MLOAD v1c94a2(0x40)
    0x5020x1c9: v1c9502 = SUB v1c94a5, v1c94fe
    0x5030x1c9: v1c9503(0x64) = CONST 
    0x5050x1c9: v1c9505 = ADD v1c9503(0x64), v1c9502
    0x5070x1c9: REVERT v1c94fe, v1c9505

    Begin block 0x4950x1c9
    prev=[0x4830x1c9], succ=[]
    =================================
    0x4950x1c9: v1c9495(0x0) = CONST 
    0x4980x1c9: REVERT v1c9495(0x0), v1c9495(0x0)

    Begin block 0x46b0x1c9
    prev=[0x4000x1c9], succ=[]
    =================================
    0x46b0x1c9: v1c946b(0x0) = CONST 
    0x46e0x1c9: REVERT v1c946b(0x0), v1c946b(0x0)

    Begin block 0x2ac
    prev=[0x277], succ=[]
    =================================
    0x2b1: RETURNPRIVATE v1c9arg3

}

function 0x32b(v32barg0) private {
    Begin block 0x32b
    prev=[], succ=[]
    =================================
    0x32c: v32c(0x0) = CONST 
    0x32e: v32e = SLOAD v32c(0x0)
    0x32f: v32f(0x1) = CONST 
    0x331: v331(0xa0) = CONST 
    0x333: v333(0x2) = CONST 
    0x335: v335(0x10000000000000000000000000000000000000000) = EXP v333(0x2), v331(0xa0)
    0x336: v336(0xffffffffffffffffffffffffffffffffffffffff) = SUB v335(0x10000000000000000000000000000000000000000), v32f(0x1)
    0x337: v337 = AND v336(0xffffffffffffffffffffffffffffffffffffffff), v32e
    0x338: v338 = CALLER 
    0x339: v339 = EQ v338, v337
    0x33b: RETURNPRIVATE v32barg0, v339

}

function 0x3e1(v3e1arg0, v3e1arg1) private {
    Begin block 0x3e1
    prev=[], succ=[0x3e9]
    =================================
    0x3e2: v3e2(0x3e9) = CONST 
    0x3e5: v3e5(0x32b) = CONST 
    0x3e8: v3e8_0 = CALLPRIVATE v3e5(0x32b), v3e2(0x3e9)

    Begin block 0x3e9
    prev=[0x3e1], succ=[0x3f0, 0x3f4]
    =================================
    0x3ea: v3ea = ISZERO v3e8_0
    0x3eb: v3eb = ISZERO v3ea
    0x3ec: v3ec(0x3f4) = CONST 
    0x3ef: JUMPI v3ec(0x3f4), v3eb

    Begin block 0x3f0
    prev=[0x3e9], succ=[]
    =================================
    0x3f0: v3f0(0x0) = CONST 
    0x3f3: REVERT v3f0(0x0), v3f0(0x0)

    Begin block 0x3f4
    prev=[0x3e9], succ=[0x508]
    =================================
    0x3f5: v3f5(0x3fd) = CONST 
    0x3f9: v3f9(0x508) = CONST 
    0x3fc: JUMP v3f9(0x508)

    Begin block 0x508
    prev=[0x3f4], succ=[0x519, 0x51d]
    =================================
    0x509: v509(0x1) = CONST 
    0x50b: v50b(0xa0) = CONST 
    0x50d: v50d(0x2) = CONST 
    0x50f: v50f(0x10000000000000000000000000000000000000000) = EXP v50d(0x2), v50b(0xa0)
    0x510: v510(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50f(0x10000000000000000000000000000000000000000), v509(0x1)
    0x512: v512 = AND v3e1arg0, v510(0xffffffffffffffffffffffffffffffffffffffff)
    0x513: v513 = ISZERO v512
    0x514: v514 = ISZERO v513
    0x515: v515(0x51d) = CONST 
    0x518: JUMPI v515(0x51d), v514

    Begin block 0x519
    prev=[0x508], succ=[]
    =================================
    0x519: v519(0x0) = CONST 
    0x51c: REVERT v519(0x0), v519(0x0)

    Begin block 0x51d
    prev=[0x508], succ=[0x3fd]
    =================================
    0x51e: v51e(0x0) = CONST 
    0x521: v521 = SLOAD v51e(0x0)
    0x522: v522(0x40) = CONST 
    0x524: v524 = MLOAD v522(0x40)
    0x525: v525(0x1) = CONST 
    0x527: v527(0xa0) = CONST 
    0x529: v529(0x2) = CONST 
    0x52b: v52b(0x10000000000000000000000000000000000000000) = EXP v529(0x2), v527(0xa0)
    0x52c: v52c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52b(0x10000000000000000000000000000000000000000), v525(0x1)
    0x52f: v52f = AND v3e1arg0, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x532: v532 = AND v521, v52c(0xffffffffffffffffffffffffffffffffffffffff)
    0x534: v534(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x556: LOG3 v524, v51e(0x0), v534(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v532, v52f
    0x557: v557(0x0) = CONST 
    0x55a: v55a = SLOAD v557(0x0)
    0x55b: v55b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x570: v570(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v55b(0xffffffffffffffffffffffffffffffffffffffff)
    0x571: v571 = AND v570(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v55a
    0x572: v572(0x1) = CONST 
    0x574: v574(0xa0) = CONST 
    0x576: v576(0x2) = CONST 
    0x578: v578(0x10000000000000000000000000000000000000000) = EXP v576(0x2), v574(0xa0)
    0x579: v579(0xffffffffffffffffffffffffffffffffffffffff) = SUB v578(0x10000000000000000000000000000000000000000), v572(0x1)
    0x57d: v57d = AND v579(0xffffffffffffffffffffffffffffffffffffffff), v3e1arg0
    0x581: v581 = OR v57d, v571
    0x583: SSTORE v557(0x0), v581
    0x584: JUMP v3f5(0x3fd)

    Begin block 0x3fd
    prev=[0x51d], succ=[]
    =================================
    0x3ff: RETURNPRIVATE v3e1arg1

}

function 0x400(v400arg0, v400arg1, v400arg2) private {
    Begin block 0x400
    prev=[], succ=[0x46b0x400, 0x46f0x400]
    =================================
    0x401: v401(0x1) = CONST 
    0x403: v403 = SLOAD v401(0x1)
    0x404: v404(0x40) = CONST 
    0x407: v407 = MLOAD v404(0x40)
    0x408: v408(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x42a: MSTORE v407, v408(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x42b: v42b(0x1) = CONST 
    0x42d: v42d(0xa0) = CONST 
    0x42f: v42f(0x2) = CONST 
    0x431: v431(0x10000000000000000000000000000000000000000) = EXP v42f(0x2), v42d(0xa0)
    0x432: v432(0xffffffffffffffffffffffffffffffffffffffff) = SUB v431(0x10000000000000000000000000000000000000000), v42b(0x1)
    0x435: v435 = AND v432(0xffffffffffffffffffffffffffffffffffffffff), v400arg1
    0x436: v436(0x4) = CONST 
    0x439: v439 = ADD v407, v436(0x4)
    0x43a: MSTORE v439, v435
    0x43b: v43b(0x24) = CONST 
    0x43e: v43e = ADD v407, v43b(0x24)
    0x441: MSTORE v43e, v400arg0
    0x443: v443 = MLOAD v404(0x40)
    0x447: v447 = AND v403, v432(0xffffffffffffffffffffffffffffffffffffffff)
    0x449: v449(0xa9059cbb) = CONST 
    0x44f: v44f(0x44) = CONST 
    0x453: v453 = ADD v407, v44f(0x44)
    0x455: v455(0x20) = CONST 
    0x45c: v45c = SUB v407, v443
    0x45d: v45d = ADD v45c, v44f(0x44)
    0x45f: v45f(0x0) = CONST 
    0x463: v463 = EXTCODESIZE v447
    0x464: v464 = ISZERO v463
    0x466: v466 = ISZERO v464
    0x467: v467(0x46f) = CONST 
    0x46a: JUMPI v467(0x46f), v466

    Begin block 0x46b0x400
    prev=[0x400], succ=[]
    =================================
    0x46b0x400: v40046b(0x0) = CONST 
    0x46e0x400: REVERT v40046b(0x0), v40046b(0x0)

    Begin block 0x46f0x400
    prev=[0x400], succ=[0x4830x400, 0x47a0x400]
    =================================
    0x4710x400: v400471 = GAS 
    0x4720x400: v400472 = CALL v400471, v447, v45f(0x0), v443, v45d, v443, v455(0x20)
    0x4730x400: v400473 = ISZERO v400472
    0x4750x400: v400475 = ISZERO v400473
    0x4760x400: v400476(0x483) = CONST 
    0x4790x400: JUMPI v400476(0x483), v400475

    Begin block 0x4830x400
    prev=[0x46f0x400], succ=[0x4990x400, 0x4950x400]
    =================================
    0x4880x400: v400488(0x40) = CONST 
    0x48a0x400: v40048a = MLOAD v400488(0x40)
    0x48b0x400: v40048b = RETURNDATASIZE 
    0x48c0x400: v40048c(0x20) = CONST 
    0x48f0x400: v40048f = LT v40048b, v40048c(0x20)
    0x4900x400: v400490 = ISZERO v40048f
    0x4910x400: v400491(0x499) = CONST 
    0x4940x400: JUMPI v400491(0x499), v400490

    Begin block 0x4990x400
    prev=[0x4830x400], succ=[0x186d0x400, 0x4a20x400]
    =================================
    0x49b0x400: v40049b = MLOAD v40048a
    0x49c0x400: v40049c = ISZERO v40049b
    0x49d0x400: v40049d = ISZERO v40049c
    0x49e0x400: v40049e(0x186d) = CONST 
    0x4a10x400: JUMPI v40049e(0x186d), v40049d

    Begin block 0x186d0x400
    prev=[0x4990x400], succ=[]
    =================================
    0x18700x400: RETURNPRIVATE v400arg2

    Begin block 0x4a20x400
    prev=[0x4990x400], succ=[]
    =================================
    0x4a20x400: v4004a2(0x40) = CONST 
    0x4a50x400: v4004a5 = MLOAD v4004a2(0x40)
    0x4a60x400: v4004a6(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x4c80x400: MSTORE v4004a5, v4004a6(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x4c90x400: v4004c9(0x20) = CONST 
    0x4cb0x400: v4004cb(0x4) = CONST 
    0x4ce0x400: v4004ce = ADD v4004a5, v4004cb(0x4)
    0x4cf0x400: MSTORE v4004ce, v4004c9(0x20)
    0x4d00x400: v4004d0(0x1b) = CONST 
    0x4d20x400: v4004d2(0x24) = CONST 
    0x4d50x400: v4004d5 = ADD v4004a5, v4004d2(0x24)
    0x4d60x400: MSTORE v4004d5, v4004d0(0x1b)
    0x4d70x400: v4004d7(0x546f6b656e732077657265206e6f74207472616e736665727265640000000000) = CONST 
    0x4f80x400: v4004f8(0x44) = CONST 
    0x4fb0x400: v4004fb = ADD v4004a5, v4004f8(0x44)
    0x4fc0x400: MSTORE v4004fb, v4004d7(0x546f6b656e732077657265206e6f74207472616e736665727265640000000000)
    0x4fe0x400: v4004fe = MLOAD v4004a2(0x40)
    0x5020x400: v400502 = SUB v4004a5, v4004fe
    0x5030x400: v400503(0x64) = CONST 
    0x5050x400: v400505 = ADD v400503(0x64), v400502
    0x5070x400: REVERT v4004fe, v400505

    Begin block 0x4950x400
    prev=[0x4830x400], succ=[]
    =================================
    0x4950x400: v400495(0x0) = CONST 
    0x4980x400: REVERT v400495(0x0), v400495(0x0)

    Begin block 0x47a0x400
    prev=[0x46f0x400], succ=[]
    =================================
    0x47a0x400: v40047a = RETURNDATASIZE 
    0x47b0x400: v40047b(0x0) = CONST 
    0x47e0x400: RETURNDATACOPY v40047b(0x0), v40047b(0x0), v40047a
    0x47f0x400: v40047f = RETURNDATASIZE 
    0x4800x400: v400480(0x0) = CONST 
    0x4820x400: REVERT v400480(0x0), v40047f

}

function fallback()() public {
    Begin block 0x8d
    prev=[], succ=[]
    =================================
    0x8e: v8e(0x0) = CONST 
    0x91: REVERT v8e(0x0), v8e(0x0)

}

function sendTokens(address,uint256)() public {
    Begin block 0x92
    prev=[], succ=[0x9a, 0x9e]
    =================================
    0x93: v93 = CALLVALUE 
    0x95: v95 = ISZERO v93
    0x96: v96(0x9e) = CONST 
    0x99: JUMPI v96(0x9e), v95

    Begin block 0x9a
    prev=[0x92], succ=[]
    =================================
    0x9a: v9a(0x0) = CONST 
    0x9d: REVERT v9a(0x0), v9a(0x0)

    Begin block 0x9e
    prev=[0x92], succ=[0x1750]
    =================================
    0xa0: va0(0x1750) = CONST 
    0xa3: va3(0x1) = CONST 
    0xa5: va5(0xa0) = CONST 
    0xa7: va7(0x2) = CONST 
    0xa9: va9(0x10000000000000000000000000000000000000000) = EXP va7(0x2), va5(0xa0)
    0xaa: vaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9(0x10000000000000000000000000000000000000000), va3(0x1)
    0xab: vab(0x4) = CONST 
    0xad: vad = CALLDATALOAD vab(0x4)
    0xae: vae = AND vad, vaa(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf: vaf(0x24) = CONST 
    0xb1: vb1 = CALLDATALOAD vaf(0x24)
    0xb2: vb2(0x1a8) = CONST 
    0xb5: CALLPRIVATE vb2(0x1a8), vb1, vae, va0(0x1750)

    Begin block 0x1750
    prev=[0x9e], succ=[]
    =================================
    0x1751: STOP 

}

function sendTokensArray(address[],uint256)() public {
    Begin block 0xb8
    prev=[], succ=[0xc0, 0xc4]
    =================================
    0xb9: vb9 = CALLVALUE 
    0xbb: vbb = ISZERO vb9
    0xbc: vbc(0xc4) = CONST 
    0xbf: JUMPI vbc(0xc4), vbb

    Begin block 0xc0
    prev=[0xb8], succ=[]
    =================================
    0xc0: vc0(0x0) = CONST 
    0xc3: REVERT vc0(0x0), vc0(0x0)

    Begin block 0xc4
    prev=[0xb8], succ=[0x1771]
    =================================
    0xc6: vc6(0x1771) = CONST 
    0xc9: vc9(0x24) = CONST 
    0xcb: vcb(0x4) = CONST 
    0xce: vce = CALLDATALOAD vcb(0x4)
    0xd1: vd1 = ADD vce, vc9(0x24)
    0xd4: vd4 = ADD vcb(0x4), vce
    0xd5: vd5 = CALLDATALOAD vd4
    0xd7: vd7 = CALLDATALOAD vc9(0x24)
    0xd8: vd8(0x1c9) = CONST 
    0xdb: CALLPRIVATE vd8(0x1c9), vd7, vd5, vd1, vc6(0x1771)

    Begin block 0x1771
    prev=[0xc4], succ=[]
    =================================
    0x1772: STOP 

}

function renounceOwnership()() public {
    Begin block 0xdc
    prev=[], succ=[0xe4, 0xe8]
    =================================
    0xdd: vdd = CALLVALUE 
    0xdf: vdf = ISZERO vdd
    0xe0: ve0(0xe8) = CONST 
    0xe3: JUMPI ve0(0xe8), vdf

    Begin block 0xe4
    prev=[0xdc], succ=[]
    =================================
    0xe4: ve4(0x0) = CONST 
    0xe7: REVERT ve4(0x0), ve4(0x0)

    Begin block 0xe8
    prev=[0xdc], succ=[0x2b2]
    =================================
    0xea: vea(0x1792) = CONST 
    0xed: ved(0x2b2) = CONST 
    0xf0: JUMP ved(0x2b2)

    Begin block 0x2b2
    prev=[0xe8], succ=[0x2ba]
    =================================
    0x2b3: v2b3(0x2ba) = CONST 
    0x2b6: v2b6(0x32b) = CONST 
    0x2b9: v2b9_0 = CALLPRIVATE v2b6(0x32b), v2b3(0x2ba)

    Begin block 0x2ba
    prev=[0x2b2], succ=[0x2c1, 0x2c5]
    =================================
    0x2bb: v2bb = ISZERO v2b9_0
    0x2bc: v2bc = ISZERO v2bb
    0x2bd: v2bd(0x2c5) = CONST 
    0x2c0: JUMPI v2bd(0x2c5), v2bc

    Begin block 0x2c1
    prev=[0x2ba], succ=[]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: REVERT v2c1(0x0), v2c1(0x0)

    Begin block 0x2c5
    prev=[0x2ba], succ=[0x1792]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: v2c9 = SLOAD v2c6(0x0)
    0x2ca: v2ca(0x40) = CONST 
    0x2cc: v2cc = MLOAD v2ca(0x40)
    0x2cd: v2cd(0x1) = CONST 
    0x2cf: v2cf(0xa0) = CONST 
    0x2d1: v2d1(0x2) = CONST 
    0x2d3: v2d3(0x10000000000000000000000000000000000000000) = EXP v2d1(0x2), v2cf(0xa0)
    0x2d4: v2d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d3(0x10000000000000000000000000000000000000000), v2cd(0x1)
    0x2d7: v2d7 = AND v2c9, v2d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d9: v2d9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x2fd: LOG3 v2cc, v2c6(0x0), v2d9(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v2d7, v2c6(0x0)
    0x2fe: v2fe(0x0) = CONST 
    0x301: v301 = SLOAD v2fe(0x0)
    0x302: v302(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x317: v317(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v302(0xffffffffffffffffffffffffffffffffffffffff)
    0x318: v318 = AND v317(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v301
    0x31a: SSTORE v2fe(0x0), v318
    0x31b: JUMP vea(0x1792)

    Begin block 0x1792
    prev=[0x2c5], succ=[]
    =================================
    0x1793: STOP 

}

function owner()() public {
    Begin block 0xf1
    prev=[], succ=[0xf9, 0xfd]
    =================================
    0xf2: vf2 = CALLVALUE 
    0xf4: vf4 = ISZERO vf2
    0xf5: vf5(0xfd) = CONST 
    0xf8: JUMPI vf5(0xfd), vf4

    Begin block 0xf9
    prev=[0xf1], succ=[]
    =================================
    0xf9: vf9(0x0) = CONST 
    0xfc: REVERT vf9(0x0), vf9(0x0)

    Begin block 0xfd
    prev=[0xf1], succ=[0x31c]
    =================================
    0xff: vff(0x17b3) = CONST 
    0x102: v102(0x31c) = CONST 
    0x105: JUMP v102(0x31c)

    Begin block 0x31c
    prev=[0xfd], succ=[0x17b3]
    =================================
    0x31d: v31d(0x0) = CONST 
    0x31f: v31f = SLOAD v31d(0x0)
    0x320: v320(0x1) = CONST 
    0x322: v322(0xa0) = CONST 
    0x324: v324(0x2) = CONST 
    0x326: v326(0x10000000000000000000000000000000000000000) = EXP v324(0x2), v322(0xa0)
    0x327: v327(0xffffffffffffffffffffffffffffffffffffffff) = SUB v326(0x10000000000000000000000000000000000000000), v320(0x1)
    0x328: v328 = AND v327(0xffffffffffffffffffffffffffffffffffffffff), v31f
    0x32a: JUMP vff(0x17b3)

    Begin block 0x17b3
    prev=[0x31c], succ=[]
    =================================
    0x17b4: v17b4(0x40) = CONST 
    0x17b7: v17b7 = MLOAD v17b4(0x40)
    0x17b8: v17b8(0x1) = CONST 
    0x17ba: v17ba(0xa0) = CONST 
    0x17bc: v17bc(0x2) = CONST 
    0x17be: v17be(0x10000000000000000000000000000000000000000) = EXP v17bc(0x2), v17ba(0xa0)
    0x17bf: v17bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17be(0x10000000000000000000000000000000000000000), v17b8(0x1)
    0x17c2: v17c2 = AND v328, v17bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x17c4: MSTORE v17b7, v17c2
    0x17c5: v17c5 = MLOAD v17b4(0x40)
    0x17c9: v17c9 = SUB v17b7, v17c5
    0x17ca: v17ca(0x20) = CONST 
    0x17cc: v17cc = ADD v17ca(0x20), v17c9
    0x17ce: RETURN v17c5, v17cc

}

