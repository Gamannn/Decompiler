// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1235
// Public functions (6):
//   addNewInsurance(bytes32,uint256,uint32,uint32,bytes32)  [0xb52c64c7]
//   fallback()  [0x00000000]
//   getInsurance(bytes32,uint256)  [0x6d28e805]
//   getInsurancesCount(bytes32)  [0xbeff6dbf]
//   manualInsuranceResolution(bytes32,uint8,bytes32)  [0x4ef1a23a]
//   updateFlightStatus(bytes32,uint256)  [0xb54cd451]
// Storage (2 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => struct_317[])   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x17794]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x13b94: v13b94(0x17794) = CONST 
    0x13bb4: JUMPI v13b94(0x17794), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x18194]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x4ef1a23a) = CONST 
    0x3b: v3b = EQ v34, v35(0x4ef1a23a)
    0x14594: v14594(0x18194) = CONST 
    0x145b4: JUMPI v14594(0x18194), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x18b94]
    =================================
    0x41: v41(0x6d28e805) = CONST 
    0x46: v46 = EQ v41(0x6d28e805), v34
    0x14f94: v14f94(0x18b94) = CONST 
    0x14fb4: JUMPI v14f94(0x18b94), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x19594]
    =================================
    0x4c: v4c(0xb52c64c7) = CONST 
    0x51: v51 = EQ v4c(0xb52c64c7), v34
    0x15994: v15994(0x19594) = CONST 
    0x159b4: JUMPI v15994(0x19594), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x19f94]
    =================================
    0x57: v57(0xb54cd451) = CONST 
    0x5c: v5c = EQ v57(0xb54cd451), v34
    0x16394: v16394(0x19f94) = CONST 
    0x163b4: JUMPI v16394(0x19f94), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x1a994, 0x17794]
    =================================
    0x62: v62(0xbeff6dbf) = CONST 
    0x67: v67 = EQ v62(0xbeff6dbf), v34
    0x16d94: v16d94(0x1a994) = CONST 
    0x16db4: JUMPI v16d94(0x1a994), v67

    Begin block 0x1a994
    prev=[0x61], succ=[]
    =================================
    0x1a9b4: v1a9b4(0x12c) = CONST 
    0x1a9d4: CALLPRIVATE v1a9b4(0x12c)

    Begin block 0x17794
    prev=[0x0, 0x61], succ=[]
    =================================
    0x177b4: v177b4(0x6c) = CONST 
    0x177d4: CALLPRIVATE v177b4(0x6c)

    Begin block 0x19f94
    prev=[0x56], succ=[]
    =================================
    0x19fb4: v19fb4(0x111) = CONST 
    0x19fd4: CALLPRIVATE v19fb4(0x111)

    Begin block 0x19594
    prev=[0x4b], succ=[]
    =================================
    0x195b4: v195b4(0xe4) = CONST 
    0x195d4: CALLPRIVATE v195b4(0xe4)

    Begin block 0x18b94
    prev=[0x40], succ=[]
    =================================
    0x18bb4: v18bb4(0x94) = CONST 
    0x18bd4: CALLPRIVATE v18bb4(0x94)

    Begin block 0x18194
    prev=[0xd], succ=[]
    =================================
    0x181b4: v181b4(0x71) = CONST 
    0x181d4: CALLPRIVATE v181b4(0x71)

}

function updateFlightStatus(bytes32,uint256)() public {
    Begin block 0x111
    prev=[], succ=[0x119, 0x11d]
    =================================
    0x112: v112 = CALLVALUE 
    0x114: v114 = ISZERO v112
    0x115: v115(0x11d) = CONST 
    0x118: JUMPI v115(0x11d), v114

    Begin block 0x119
    prev=[0x111], succ=[]
    =================================
    0x119: v119(0x0) = CONST 
    0x11c: REVERT v119(0x0), v119(0x0)

    Begin block 0x11d
    prev=[0x111], succ=[0x9c16]
    =================================
    0x11f: v11f(0x9c16) = CONST 
    0x122: v122(0x4) = CONST 
    0x124: v124 = CALLDATALOAD v122(0x4)
    0x125: v125(0x24) = CONST 
    0x127: v127 = CALLDATALOAD v125(0x24)
    0x128: v128(0x5f6) = CONST 
    0x12b: CALLPRIVATE v128(0x5f6), v127, v124, v11f(0x9c16)

    Begin block 0x9c16
    prev=[0x11d], succ=[]
    =================================
    0x9c17: STOP 

}

function getInsurancesCount(bytes32)() public {
    Begin block 0x12c
    prev=[], succ=[0x134, 0x138]
    =================================
    0x12d: v12d = CALLVALUE 
    0x12f: v12f = ISZERO v12d
    0x130: v130(0x138) = CONST 
    0x133: JUMPI v130(0x138), v12f

    Begin block 0x134
    prev=[0x12c], succ=[]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: REVERT v134(0x0), v134(0x0)

    Begin block 0x138
    prev=[0x12c], succ=[0x144]
    =================================
    0x13a: v13a(0x144) = CONST 
    0x13d: v13d(0x4) = CONST 
    0x13f: v13f = CALLDATALOAD v13d(0x4)
    0x140: v140(0x815) = CONST 
    0x143: v143_0 = CALLPRIVATE v140(0x815), v13f, v13a(0x144)

    Begin block 0x144
    prev=[0x138], succ=[]
    =================================
    0x145: v145(0x40) = CONST 
    0x148: v148 = MLOAD v145(0x40)
    0x14b: MSTORE v148, v143_0
    0x14c: v14c = MLOAD v145(0x40)
    0x150: v150 = SUB v148, v14c
    0x151: v151(0x20) = CONST 
    0x153: v153 = ADD v151(0x20), v150
    0x155: RETURN v14c, v153

}

function 0x156(v156arg0, v156arg1, v156arg2, v156arg3) private {
    Begin block 0x156
    prev=[], succ=[0x17c, 0x9c37]
    =================================
    0x157: v157(0x0) = CONST 
    0x15a: v15a = SLOAD v157(0x0)
    0x15b: v15b = CALLER 
    0x15c: v15c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173: v173 = AND v15c(0xffffffffffffffffffffffffffffffffffffffff), v15b
    0x175: v175 = AND v15a, v15c(0xffffffffffffffffffffffffffffffffffffffff)
    0x176: v176 = EQ v175, v173
    0x177: v177 = ISZERO v176
    0x178: v178(0x9c37) = CONST 
    0x17b: JUMPI v178(0x9c37), v177

    Begin block 0x17c
    prev=[0x156], succ=[0x17f]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x11ba: v11ba(0x17f) = CONST 
    0x11da: JUMP v11ba(0x17f)

    Begin block 0x17f
    prev=[0x17c, 0x334], succ=[0x196, 0x9c5c]
    =================================
    0x17f_0x0: v17f_0 = PHI v17d(0x0), v337
    0x180: v180(0x0) = CONST 
    0x184: MSTORE v180(0x0), v156arg2
    0x185: v185(0x1) = CONST 
    0x187: v187(0x20) = CONST 
    0x189: MSTORE v187(0x20), v185(0x1)
    0x18a: v18a(0x40) = CONST 
    0x18d: v18d = SHA3 v180(0x0), v18a(0x40)
    0x18e: v18e = SLOAD v18d
    0x190: v190 = LT v17f_0, v18e
    0x191: v191 = ISZERO v190
    0x192: v192(0x9c5c) = CONST 
    0x195: JUMPI v192(0x9c5c), v191

    Begin block 0x196
    prev=[0x17f], succ=[0x1b3, 0x1b4]
    =================================
    0x196: v196(0x0) = CONST 
    0x196_0x0: v196_0 = PHI v17d(0x0), v337
    0x19a: MSTORE v196(0x0), v156arg2
    0x19b: v19b(0x1) = CONST 
    0x19d: v19d(0x20) = CONST 
    0x19f: MSTORE v19d(0x20), v19b(0x1)
    0x1a0: v1a0(0x40) = CONST 
    0x1a3: v1a3 = SHA3 v196(0x0), v1a0(0x40)
    0x1a5: v1a5 = SLOAD v1a3
    0x1a6: v1a6(0x1cc) = CONST 
    0x1ae: v1ae = LT v196_0, v1a5
    0x1af: v1af(0x1b4) = CONST 
    0x1b2: JUMPI v1af(0x1b4), v1ae

    Begin block 0x1b3
    prev=[0x196], succ=[]
    =================================
    0x1b3: THROW 

    Begin block 0x1b4
    prev=[0x196], succ=[0x850]
    =================================
    0x1b4_0x0: v1b4_0 = PHI v17d(0x0), v337
    0x1b6: v1b6(0x0) = CONST 
    0x1b8: MSTORE v1b6(0x0), v1a3
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb(0x0) = CONST 
    0x1bd: v1bd = SHA3 v1bb(0x0), v1b9(0x20)
    0x1bf: v1bf(0x3) = CONST 
    0x1c1: v1c1 = MUL v1bf(0x3), v1b4_0
    0x1c2: v1c2 = ADD v1c1, v1bd
    0x1c3: v1c3(0x0) = CONST 
    0x1c5: v1c5 = ADD v1c3(0x0), v1c2
    0x1c6: v1c6 = SLOAD v1c5
    0x1c8: v1c8(0x850) = CONST 
    0x1cb: JUMP v1c8(0x850)

    Begin block 0x850
    prev=[0x1b4], succ=[0x1cc]
    =================================
    0x851: v851(0x40) = CONST 
    0x854: v854 = MLOAD v851(0x40)
    0x857: MSTORE v854, v156arg0
    0x859: v859 = MLOAD v851(0x40)
    0x85d: v85d = SUB v854, v859
    0x85e: v85e(0x20) = CONST 
    0x862: v862 = ADD v85e(0x20), v85d
    0x864: v864 = SHA3 v859, v862
    0x867: MSTORE v859, v1c6
    0x869: v869 = MLOAD v851(0x40)
    0x86d: v86d = SUB v859, v869
    0x86e: v86e = ADD v86d, v85e(0x20)
    0x870: v870 = SHA3 v869, v86e
    0x871: v871 = EQ v870, v864
    0x873: JUMP v1a6(0x1cc)

    Begin block 0x1cc
    prev=[0x850], succ=[0x1d2, 0x334]
    =================================
    0x1cd: v1cd = ISZERO v871
    0x1ce: v1ce(0x334) = CONST 
    0x1d1: JUMPI v1ce(0x334), v1cd

    Begin block 0x1d2
    prev=[0x1cc], succ=[0x1ea, 0x1eb]
    =================================
    0x1d2: v1d2(0x0) = CONST 
    0x1d2_0x0: v1d2_0 = PHI v17d(0x0), v337
    0x1d6: MSTORE v1d2(0x0), v156arg2
    0x1d7: v1d7(0x1) = CONST 
    0x1d9: v1d9(0x20) = CONST 
    0x1db: MSTORE v1d9(0x20), v1d7(0x1)
    0x1dc: v1dc(0x40) = CONST 
    0x1df: v1df = SHA3 v1d2(0x0), v1dc(0x40)
    0x1e1: v1e1 = SLOAD v1df
    0x1e5: v1e5 = LT v1d2_0, v1e1
    0x1e6: v1e6(0x1eb) = CONST 
    0x1e9: JUMPI v1e6(0x1eb), v1e5

    Begin block 0x1ea
    prev=[0x1d2], succ=[]
    =================================
    0x1ea: THROW 

    Begin block 0x1eb
    prev=[0x1d2], succ=[0x215, 0x334]
    =================================
    0x1eb_0x0: v1eb_0 = PHI v17d(0x0), v337
    0x1ec: v1ec(0x0) = CONST 
    0x1f0: MSTORE v1ec(0x0), v1df
    0x1f1: v1f1(0x20) = CONST 
    0x1f5: v1f5 = SHA3 v1ec(0x0), v1f1(0x20)
    0x1f6: v1f6(0x3) = CONST 
    0x1fa: v1fa = MUL v1eb_0, v1f6(0x3)
    0x1fb: v1fb = ADD v1fa, v1f5
    0x1fc: v1fc(0x2) = CONST 
    0x1fe: v1fe = ADD v1fc(0x2), v1fb
    0x1ff: v1ff = SLOAD v1fe
    0x200: v200(0x10000000000000000) = CONST 
    0x20b: v20b = DIV v1ff, v200(0x10000000000000000)
    0x20c: v20c(0xff) = CONST 
    0x20e: v20e = AND v20c(0xff), v20b
    0x20f: v20f = ISZERO v20e
    0x210: v210 = ISZERO v20f
    0x211: v211(0x334) = CONST 
    0x214: JUMPI v211(0x334), v210

    Begin block 0x215
    prev=[0x1eb], succ=[0x230, 0x231]
    =================================
    0x215: v215(0x0) = CONST 
    0x215_0x0: v215_0 = PHI v17d(0x0), v337
    0x219: MSTORE v215(0x0), v156arg2
    0x21a: v21a(0x1) = CONST 
    0x21c: v21c(0x20) = CONST 
    0x21e: MSTORE v21c(0x20), v21a(0x1)
    0x21f: v21f(0x40) = CONST 
    0x222: v222 = SHA3 v215(0x0), v21f(0x40)
    0x224: v224 = SLOAD v222
    0x22b: v22b = LT v215_0, v224
    0x22c: v22c(0x231) = CONST 
    0x22f: JUMPI v22c(0x231), v22b

    Begin block 0x230
    prev=[0x215], succ=[]
    =================================
    0x230: THROW 

    Begin block 0x231
    prev=[0x215], succ=[0x2a4, 0x2a5]
    =================================
    0x231_0x0: v231_0 = PHI v17d(0x0), v337
    0x231_0x3: v231_3 = PHI v17d(0x0), v337
    0x233: v233(0x0) = CONST 
    0x235: MSTORE v233(0x0), v222
    0x236: v236(0x20) = CONST 
    0x238: v238(0x0) = CONST 
    0x23a: v23a = SHA3 v238(0x0), v236(0x20)
    0x23c: v23c(0x3) = CONST 
    0x23e: v23e = MUL v23c(0x3), v231_0
    0x23f: v23f = ADD v23e, v23a
    0x240: v240(0x2) = CONST 
    0x242: v242 = ADD v240(0x2), v23f
    0x243: v243(0x8) = CONST 
    0x245: v245(0x100) = CONST 
    0x248: v248(0x10000000000000000) = EXP v245(0x100), v243(0x8)
    0x24a: v24a = SLOAD v242
    0x24c: v24c(0xff) = CONST 
    0x24e: v24e(0xff0000000000000000) = MUL v24c(0xff), v248(0x10000000000000000)
    0x24f: v24f(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff) = NOT v24e(0xff0000000000000000)
    0x250: v250 = AND v24f(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff), v24a
    0x253: v253(0xff) = CONST 
    0x255: v255 = AND v253(0xff), v156arg1
    0x256: v256 = MUL v255, v248(0x10000000000000000)
    0x257: v257 = OR v256, v250
    0x259: SSTORE v242, v257
    0x25b: v25b(0x1a6e2df3135fe8e5b7327d8181b265f9d5b7c981402cd1b82faf820f0cc054bd) = CONST 
    0x27e: v27e(0x1) = CONST 
    0x280: v280(0x0) = CONST 
    0x283: v283(0x0) = CONST 
    0x285: v285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v283(0x0)
    0x286: v286 = AND v285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v156arg2
    0x287: v287(0x0) = CONST 
    0x289: v289(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v287(0x0)
    0x28a: v28a = AND v289(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v286
    0x28c: MSTORE v280(0x0), v28a
    0x28d: v28d(0x20) = CONST 
    0x28f: v28f(0x20) = ADD v28d(0x20), v280(0x0)
    0x292: MSTORE v28f(0x20), v27e(0x1)
    0x293: v293(0x20) = CONST 
    0x295: v295(0x40) = ADD v293(0x20), v28f(0x20)
    0x296: v296(0x0) = CONST 
    0x298: v298 = SHA3 v296(0x0), v295(0x40)
    0x29b: v29b = SLOAD v298
    0x29d: v29d = LT v231_3, v29b
    0x29e: v29e = ISZERO v29d
    0x29f: v29f = ISZERO v29e
    0x2a0: v2a0(0x2a5) = CONST 
    0x2a3: JUMPI v2a0(0x2a5), v29f

    Begin block 0x2a4
    prev=[0x231], succ=[]
    =================================
    0x2a4: THROW 

    Begin block 0x2a5
    prev=[0x231], succ=[0x2dd, 0x2de]
    =================================
    0x2a5_0x0: v2a5_0 = PHI v17d(0x0), v337
    0x2a5_0x5: v2a5_5 = PHI v17d(0x0), v337
    0x2a6: v2a6(0x0) = CONST 
    0x2aa: MSTORE v2a6(0x0), v298
    0x2ab: v2ab(0x20) = CONST 
    0x2af: v2af = SHA3 v2a6(0x0), v2ab(0x20)
    0x2b0: v2b0(0x2) = CONST 
    0x2b2: v2b2(0x3) = CONST 
    0x2b6: v2b6 = MUL v2a5_0, v2b2(0x3)
    0x2b7: v2b7 = ADD v2b6, v2af
    0x2bb: v2bb = ADD v2b7, v2b0(0x2)
    0x2bc: v2bc = SLOAD v2bb
    0x2bf: MSTORE v2a6(0x0), v156arg2
    0x2c0: v2c0(0x1) = CONST 
    0x2c4: MSTORE v2ab(0x20), v2c0(0x1)
    0x2c5: v2c5(0x40) = CONST 
    0x2c9: v2c9 = SHA3 v2a6(0x0), v2c5(0x40)
    0x2cb: v2cb = SLOAD v2c9
    0x2cc: v2cc(0xffffffff) = CONST 
    0x2d3: v2d3 = AND v2bc, v2cc(0xffffffff)
    0x2d8: v2d8 = LT v2a5_5, v2cb
    0x2d9: v2d9(0x2de) = CONST 
    0x2dc: JUMPI v2d9(0x2de), v2d8

    Begin block 0x2dd
    prev=[0x2a5], succ=[]
    =================================
    0x2dd: THROW 

    Begin block 0x2de
    prev=[0x2a5], succ=[0x9c81]
    =================================
    0x2de_0x0: v2de_0 = PHI v17d(0x0), v337
    0x2df: v2df(0x0) = CONST 
    0x2e3: MSTORE v2df(0x0), v2c9
    0x2e4: v2e4(0x20) = CONST 
    0x2e9: v2e9 = SHA3 v2df(0x0), v2e4(0x20)
    0x2ea: v2ea(0x2) = CONST 
    0x2ec: v2ec(0x3) = CONST 
    0x2f0: v2f0 = MUL v2de_0, v2ec(0x3)
    0x2f1: v2f1 = ADD v2f0, v2e9
    0x2f2: v2f2 = ADD v2f1, v2ea(0x2)
    0x2f3: v2f3 = SLOAD v2f2
    0x2f4: v2f4(0x40) = CONST 
    0x2f7: v2f7 = MLOAD v2f4(0x40)
    0x2fa: MSTORE v2f7, v156arg0
    0x2fd: v2fd = ADD v2f7, v2e4(0x20)
    0x301: MSTORE v2fd, v156arg2
    0x302: v302(0xffffffff) = CONST 
    0x309: v309 = AND v302(0xffffffff), v2d3
    0x30c: v30c = ADD v2f4(0x40), v2f7
    0x30d: MSTORE v30c, v309
    0x30e: v30e(0x100000000) = CONST 
    0x316: v316 = DIV v2f3, v30e(0x100000000)
    0x317: v317 = AND v316, v302(0xffffffff)
    0x318: v318(0x60) = CONST 
    0x31b: v31b = ADD v2f7, v318(0x60)
    0x31c: MSTORE v31b, v317
    0x31d: v31d(0xff) = CONST 
    0x320: v320 = AND v156arg1, v31d(0xff)
    0x321: v321(0x80) = CONST 
    0x324: v324 = ADD v2f7, v321(0x80)
    0x325: MSTORE v324, v320
    0x326: v326 = MLOAD v2f4(0x40)
    0x32a: v32a = SUB v2f7, v326
    0x32b: v32b(0xa0) = CONST 
    0x32d: v32d = ADD v32b(0xa0), v32a
    0x32f: LOG1 v326, v32d, v25b(0x1a6e2df3135fe8e5b7327d8181b265f9d5b7c981402cd1b82faf820f0cc054bd)
    0x330: v330(0x9c81) = CONST 
    0x333: JUMP v330(0x9c81)

    Begin block 0x9c81
    prev=[0x2de], succ=[]
    =================================
    0x9c86: RETURNPRIVATE v156arg3

    Begin block 0x334
    prev=[0x1cc, 0x1eb], succ=[0x17f]
    =================================
    0x334_0x0: v334_0 = PHI v17d(0x0), v337
    0x335: v335(0x1) = CONST 
    0x337: v337 = ADD v335(0x1), v334_0
    0x338: v338(0x17f) = CONST 
    0x33b: JUMP v338(0x17f)

    Begin block 0x9c5c
    prev=[0x17f], succ=[]
    =================================
    0x9c61: RETURNPRIVATE v156arg3

    Begin block 0x9c37
    prev=[0x156], succ=[]
    =================================
    0x9c3c: RETURNPRIVATE v156arg3

}

function 0x342(v342arg0, v342arg1, v342arg2) private {
    Begin block 0x342
    prev=[], succ=[0x352]
    =================================
    0x343: v343(0x0) = CONST 
    0x346: v346(0x0) = CONST 
    0x349: v349(0x0) = CONST 
    0x34b: v34b(0x352) = CONST 
    0x34e: v34e(0x874) = CONST 
    0x351: v351_0 = CALLPRIVATE v34e(0x874), v34b(0x352)

    Begin block 0x352
    prev=[0x342], succ=[0x377, 0x9ca6]
    =================================
    0x353: v353(0x0) = CONST 
    0x355: v355 = SLOAD v353(0x0)
    0x356: v356 = CALLER 
    0x357: v357(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36e: v36e = AND v357(0xffffffffffffffffffffffffffffffffffffffff), v356
    0x370: v370 = AND v355, v357(0xffffffffffffffffffffffffffffffffffffffff)
    0x371: v371 = EQ v370, v36e
    0x372: v372 = ISZERO v371
    0x373: v373(0x9ca6) = CONST 
    0x376: JUMPI v373(0x9ca6), v372

    Begin block 0x377
    prev=[0x352], succ=[0x38f, 0x390]
    =================================
    0x377: v377(0x0) = CONST 
    0x37b: MSTORE v377(0x0), v342arg1
    0x37c: v37c(0x1) = CONST 
    0x37e: v37e(0x20) = CONST 
    0x380: MSTORE v37e(0x20), v37c(0x1)
    0x381: v381(0x40) = CONST 
    0x384: v384 = SHA3 v377(0x0), v381(0x40)
    0x386: v386 = SLOAD v384
    0x38a: v38a = LT v342arg0, v386
    0x38b: v38b(0x390) = CONST 
    0x38e: JUMPI v38b(0x390), v38a

    Begin block 0x38f
    prev=[0x377], succ=[]
    =================================
    0x38f: THROW 

    Begin block 0x390
    prev=[0x377], succ=[0x9d65]
    =================================
    0x391: v391(0x0) = CONST 
    0x395: MSTORE v391(0x0), v384
    0x396: v396(0x20) = CONST 
    0x39b: v39b = SHA3 v391(0x0), v396(0x20)
    0x39c: v39c(0x40) = CONST 
    0x39f: v39f = MLOAD v39c(0x40)
    0x3a0: v3a0(0xa0) = CONST 
    0x3a3: v3a3 = ADD v39f, v3a0(0xa0)
    0x3a5: MSTORE v39c(0x40), v3a3
    0x3a6: v3a6(0x3) = CONST 
    0x3ab: v3ab = MUL v3a6(0x3), v342arg0
    0x3ae: v3ae = ADD v39b, v3ab
    0x3b0: v3b0 = SLOAD v3ae
    0x3b3: MSTORE v39f, v3b0
    0x3b4: v3b4(0x1) = CONST 
    0x3b7: v3b7 = ADD v3ae, v3b4(0x1)
    0x3b8: v3b8 = SLOAD v3b7
    0x3bb: v3bb = ADD v39f, v396(0x20)
    0x3be: MSTORE v3bb, v3b8
    0x3bf: v3bf(0x2) = CONST 
    0x3c3: v3c3 = ADD v3ae, v3bf(0x2)
    0x3c4: v3c4 = SLOAD v3c3
    0x3c5: v3c5(0xffffffff) = CONST 
    0x3cc: v3cc = AND v3c4, v3c5(0xffffffff)
    0x3cf: v3cf = ADD v39f, v39c(0x40)
    0x3d2: MSTORE v3cf, v3cc
    0x3d3: v3d3(0x100000000) = CONST 
    0x3da: v3da = DIV v3c4, v3d3(0x100000000)
    0x3db: v3db = AND v3da, v3c5(0xffffffff)
    0x3dc: v3dc(0x60) = CONST 
    0x3df: v3df = ADD v39f, v3dc(0x60)
    0x3e2: MSTORE v3df, v3db
    0x3e3: v3e3(0x10000000000000000) = CONST 
    0x3ef: v3ef = DIV v3c4, v3e3(0x10000000000000000)
    0x3f0: v3f0(0xff) = CONST 
    0x3f2: v3f2 = AND v3f0(0xff), v3ef
    0x3f3: v3f3(0x80) = CONST 
    0x3f6: v3f6 = ADD v39f, v3f3(0x80)
    0x3f9: MSTORE v3f6, v3f2
    0x1bba: v1bba(0x9d65) = CONST 
    0x1bda: JUMP v1bba(0x9d65)

    Begin block 0x9d65
    prev=[0x390], succ=[]
    =================================
    0x9d6f: RETURNPRIVATE v342arg2, v3f2, v3db, v3cc, v3b8, v3b0

    Begin block 0x9ca6
    prev=[0x352], succ=[]
    =================================
    0x9cb0: RETURNPRIVATE v342arg2, v349(0x0), v346(0x0), v346(0x0), v343(0x0), v343(0x0)

}

function 0x416(v416arg0, v416arg1, v416arg2, v416arg3, v416arg4, v416arg5) private {
    Begin block 0x416
    prev=[], succ=[0x41e]
    =================================
    0x417: v417(0x41e) = CONST 
    0x41a: v41a(0x874) = CONST 
    0x41d: v41d_0 = CALLPRIVATE v41a(0x874), v417(0x41e)

    Begin block 0x41e
    prev=[0x416], succ=[0x443, 0x9cd0]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x421: v421 = SLOAD v41f(0x0)
    0x422: v422 = CALLER 
    0x423: v423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43a: v43a = AND v423(0xffffffffffffffffffffffffffffffffffffffff), v422
    0x43c: v43c = AND v421, v423(0xffffffffffffffffffffffffffffffffffffffff)
    0x43d: v43d = EQ v43c, v43a
    0x43e: v43e = ISZERO v43d
    0x43f: v43f(0x9cd0) = CONST 
    0x442: JUMPI v43f(0x9cd0), v43e

    Begin block 0x443
    prev=[0x41e], succ=[0x9d8f]
    =================================
    0x445: v445(0x20) = CONST 
    0x447: v447 = ADD v445(0x20), v41d_0
    0x44a: MSTORE v447, v416arg3
    0x44f: v44f(0x40) = CONST 
    0x451: v451 = ADD v44f(0x40), v41d_0
    0x453: v453(0xffffffff) = CONST 
    0x458: v458 = AND v453(0xffffffff), v416arg2
    0x45b: v45b(0xffffffff) = CONST 
    0x460: v460 = AND v45b(0xffffffff), v458
    0x462: MSTORE v451, v460
    0x467: v467(0x60) = CONST 
    0x469: v469 = ADD v467(0x60), v41d_0
    0x46b: v46b(0xffffffff) = CONST 
    0x470: v470 = AND v46b(0xffffffff), v416arg1
    0x473: v473(0xffffffff) = CONST 
    0x478: v478 = AND v473(0xffffffff), v470
    0x47a: MSTORE v469, v478
    0x47f: v47f(0x0) = CONST 
    0x481: v481 = ADD v47f(0x0), v41d_0
    0x483: v483(0x0) = CONST 
    0x485: v485(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v483(0x0)
    0x486: v486 = AND v485(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v416arg0
    0x489: v489(0x0) = CONST 
    0x48b: v48b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v489(0x0)
    0x48c: v48c = AND v48b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v486
    0x48e: MSTORE v481, v48c
    0x491: v491(0x0) = CONST 
    0x494: v494(0x80) = CONST 
    0x496: v496 = ADD v494(0x80), v41d_0
    0x498: v498(0xff) = CONST 
    0x49a: v49a(0x0) = AND v498(0xff), v491(0x0)
    0x49d: v49d(0xff) = CONST 
    0x49f: v49f(0x0) = AND v49d(0xff), v49a(0x0)
    0x4a1: MSTORE v496, v49f(0x0)
    0x4a4: v4a4(0x1) = CONST 
    0x4a6: v4a6(0x0) = CONST 
    0x4a9: v4a9(0x0) = CONST 
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4a9(0x0)
    0x4ac: v4ac = AND v4ab(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v416arg4
    0x4ad: v4ad(0x0) = CONST 
    0x4af: v4af(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4ad(0x0)
    0x4b0: v4b0 = AND v4af(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v4ac
    0x4b2: MSTORE v4a6(0x0), v4b0
    0x4b3: v4b3(0x20) = CONST 
    0x4b5: v4b5(0x20) = ADD v4b3(0x20), v4a6(0x0)
    0x4b8: MSTORE v4b5(0x20), v4a4(0x1)
    0x4b9: v4b9(0x20) = CONST 
    0x4bb: v4bb(0x40) = ADD v4b9(0x20), v4b5(0x20)
    0x4bc: v4bc(0x0) = CONST 
    0x4be: v4be = SHA3 v4bc(0x0), v4bb(0x40)
    0x4c2: v4c2(0x1) = CONST 
    0x4c5: v4c5 = SLOAD v4be
    0x4c6: v4c6 = ADD v4c5, v4c2(0x1)
    0x4c9: SSTORE v4be, v4c6
    0x4cf: v4cf(0x1) = CONST 
    0x4d2: v4d2 = SUB v4c6, v4cf(0x1)
    0x4d4: v4d4(0x0) = CONST 
    0x4d6: MSTORE v4d4(0x0), v4be
    0x4d7: v4d7(0x20) = CONST 
    0x4d9: v4d9(0x0) = CONST 
    0x4db: v4db = SHA3 v4d9(0x0), v4d7(0x20)
    0x4dd: v4dd(0x3) = CONST 
    0x4df: v4df = MUL v4dd(0x3), v4d2
    0x4e0: v4e0 = ADD v4df, v4db
    0x4e1: v4e1(0x0) = CONST 
    0x4eb: v4eb(0x0) = CONST 
    0x4ee: v4ee = ADD v41d_0, v4eb(0x0)
    0x4ef: v4ef = MLOAD v4ee
    0x4f1: v4f1(0x0) = CONST 
    0x4f3: v4f3 = ADD v4f1(0x0), v4e0
    0x4f5: v4f5(0x0) = CONST 
    0x4f7: v4f7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v4f5(0x0)
    0x4f8: v4f8 = AND v4f7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v4ef
    0x4fa: SSTORE v4f3, v4f8
    0x4fb: v4fb(0x20) = CONST 
    0x4fe: v4fe = ADD v41d_0, v4fb(0x20)
    0x4ff: v4ff = MLOAD v4fe
    0x501: v501(0x1) = CONST 
    0x503: v503 = ADD v501(0x1), v4e0
    0x504: SSTORE v503, v4ff
    0x505: v505(0x40) = CONST 
    0x508: v508 = ADD v41d_0, v505(0x40)
    0x509: v509 = MLOAD v508
    0x50b: v50b(0x2) = CONST 
    0x50d: v50d = ADD v50b(0x2), v4e0
    0x50e: v50e(0x0) = CONST 
    0x510: v510(0x100) = CONST 
    0x513: v513(0x1) = EXP v510(0x100), v50e(0x0)
    0x515: v515 = SLOAD v50d
    0x517: v517(0xffffffff) = CONST 
    0x51c: v51c(0xffffffff) = MUL v517(0xffffffff), v513(0x1)
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000) = NOT v51c(0xffffffff)
    0x51e: v51e = AND v51d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000), v515
    0x521: v521(0xffffffff) = CONST 
    0x526: v526 = AND v521(0xffffffff), v509
    0x527: v527 = MUL v526, v513(0x1)
    0x528: v528 = OR v527, v51e
    0x52a: SSTORE v50d, v528
    0x52c: v52c(0x60) = CONST 
    0x52f: v52f = ADD v41d_0, v52c(0x60)
    0x530: v530 = MLOAD v52f
    0x532: v532(0x2) = CONST 
    0x534: v534 = ADD v532(0x2), v4e0
    0x535: v535(0x4) = CONST 
    0x537: v537(0x100) = CONST 
    0x53a: v53a(0x100000000) = EXP v537(0x100), v535(0x4)
    0x53c: v53c = SLOAD v534
    0x53e: v53e(0xffffffff) = CONST 
    0x543: v543(0xffffffff00000000) = MUL v53e(0xffffffff), v53a(0x100000000)
    0x544: v544(0xffffffffffffffffffffffffffffffffffffffffffffffff00000000ffffffff) = NOT v543(0xffffffff00000000)
    0x545: v545 = AND v544(0xffffffffffffffffffffffffffffffffffffffffffffffff00000000ffffffff), v53c
    0x548: v548(0xffffffff) = CONST 
    0x54d: v54d = AND v548(0xffffffff), v530
    0x54e: v54e = MUL v54d, v53a(0x100000000)
    0x54f: v54f = OR v54e, v545
    0x551: SSTORE v534, v54f
    0x553: v553(0x80) = CONST 
    0x556: v556 = ADD v41d_0, v553(0x80)
    0x557: v557 = MLOAD v556
    0x559: v559(0x2) = CONST 
    0x55b: v55b = ADD v559(0x2), v4e0
    0x55c: v55c(0x8) = CONST 
    0x55e: v55e(0x100) = CONST 
    0x561: v561(0x10000000000000000) = EXP v55e(0x100), v55c(0x8)
    0x563: v563 = SLOAD v55b
    0x565: v565(0xff) = CONST 
    0x567: v567(0xff0000000000000000) = MUL v565(0xff), v561(0x10000000000000000)
    0x568: v568(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff) = NOT v567(0xff0000000000000000)
    0x569: v569 = AND v568(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff), v563
    0x56c: v56c(0xff) = CONST 
    0x56e: v56e = AND v56c(0xff), v557
    0x56f: v56f = MUL v56e, v561(0x10000000000000000)
    0x570: v570 = OR v56f, v569
    0x572: SSTORE v55b, v570
    0x577: v577(0x740610c472095940dbb97134b5a7c4f27fb03c69bd892fea239850fa66dc5480) = CONST 
    0x59c: v59c(0x40) = CONST 
    0x59e: v59e = MLOAD v59c(0x40)
    0x5a1: v5a1(0x0) = CONST 
    0x5a3: v5a3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5a1(0x0)
    0x5a4: v5a4 = AND v5a3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v416arg4
    0x5a5: v5a5(0x0) = CONST 
    0x5a7: v5a7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5a5(0x0)
    0x5a8: v5a8 = AND v5a7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v5a4
    0x5aa: MSTORE v59e, v5a8
    0x5ab: v5ab(0x20) = CONST 
    0x5ad: v5ad = ADD v5ab(0x20), v59e
    0x5af: v5af(0xffffffff) = CONST 
    0x5b4: v5b4 = AND v5af(0xffffffff), v416arg2
    0x5b5: v5b5(0xffffffff) = CONST 
    0x5ba: v5ba = AND v5b5(0xffffffff), v5b4
    0x5bc: MSTORE v5ad, v5ba
    0x5bd: v5bd(0x20) = CONST 
    0x5bf: v5bf = ADD v5bd(0x20), v5ad
    0x5c1: v5c1(0xffffffff) = CONST 
    0x5c6: v5c6 = AND v5c1(0xffffffff), v416arg1
    0x5c7: v5c7(0xffffffff) = CONST 
    0x5cc: v5cc = AND v5c7(0xffffffff), v5c6
    0x5ce: MSTORE v5bf, v5cc
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1 = ADD v5cf(0x20), v5bf
    0x5d3: v5d3(0x0) = CONST 
    0x5d5: v5d5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5d3(0x0)
    0x5d6: v5d6 = AND v5d5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v416arg0
    0x5d7: v5d7(0x0) = CONST 
    0x5d9: v5d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5d7(0x0)
    0x5da: v5da = AND v5d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v5d6
    0x5dc: MSTORE v5d1, v5da
    0x5dd: v5dd(0x20) = CONST 
    0x5df: v5df = ADD v5dd(0x20), v5d1
    0x5e6: v5e6(0x40) = CONST 
    0x5e8: v5e8 = MLOAD v5e6(0x40)
    0x5eb: v5eb = SUB v5df, v5e8
    0x5ed: LOG1 v5e8, v5eb, v577(0x740610c472095940dbb97134b5a7c4f27fb03c69bd892fea239850fa66dc5480)
    0x25ba: v25ba(0x9d8f) = CONST 
    0x25da: JUMP v25ba(0x9d8f)

    Begin block 0x9d8f
    prev=[0x443], succ=[]
    =================================
    0x9d96: RETURNPRIVATE v416arg5

    Begin block 0x9cd0
    prev=[0x41e], succ=[]
    =================================
    0x9cd7: RETURNPRIVATE v416arg5

}

function 0x5f6(v5f6arg0, v5f6arg1, v5f6arg2) private {
    Begin block 0x5f6
    prev=[], succ=[0x61e, 0x9cf7]
    =================================
    0x5f7: v5f7(0x0) = CONST 
    0x5fa: v5fa = SLOAD v5f7(0x0)
    0x5fd: v5fd = CALLER 
    0x5fe: v5fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x615: v615 = AND v5fe(0xffffffffffffffffffffffffffffffffffffffff), v5fd
    0x617: v617 = AND v5fa, v5fe(0xffffffffffffffffffffffffffffffffffffffff)
    0x618: v618 = EQ v617, v615
    0x619: v619 = ISZERO v618
    0x61a: v61a(0x9cf7) = CONST 
    0x61d: JUMPI v61a(0x9cf7), v619

    Begin block 0x61e
    prev=[0x5f6], succ=[0x625]
    =================================
    0x61f: v61f(0x1) = CONST 
    0x623: v623(0x0) = CONST 
    0x2fba: v2fba(0x625) = CONST 
    0x2fda: JUMP v2fba(0x625)

    Begin block 0x625
    prev=[0x61e, 0x80d], succ=[0x63c, 0x9d1c]
    =================================
    0x625_0x0: v625_0 = PHI v623(0x0), v810
    0x626: v626(0x0) = CONST 
    0x62a: MSTORE v626(0x0), v5f6arg1
    0x62b: v62b(0x1) = CONST 
    0x62d: v62d(0x20) = CONST 
    0x62f: MSTORE v62d(0x20), v62b(0x1)
    0x630: v630(0x40) = CONST 
    0x633: v633 = SHA3 v626(0x0), v630(0x40)
    0x634: v634 = SLOAD v633
    0x636: v636 = LT v625_0, v634
    0x637: v637 = ISZERO v636
    0x638: v638(0x9d1c) = CONST 
    0x63b: JUMPI v638(0x9d1c), v637

    Begin block 0x63c
    prev=[0x625], succ=[0x654, 0x655]
    =================================
    0x63c: v63c(0x0) = CONST 
    0x63c_0x0: v63c_0 = PHI v623(0x0), v810
    0x640: MSTORE v63c(0x0), v5f6arg1
    0x641: v641(0x1) = CONST 
    0x643: v643(0x20) = CONST 
    0x645: MSTORE v643(0x20), v641(0x1)
    0x646: v646(0x40) = CONST 
    0x649: v649 = SHA3 v63c(0x0), v646(0x40)
    0x64b: v64b = SLOAD v649
    0x64f: v64f = LT v63c_0, v64b
    0x650: v650(0x655) = CONST 
    0x653: JUMPI v650(0x655), v64f

    Begin block 0x654
    prev=[0x63c], succ=[]
    =================================
    0x654: THROW 

    Begin block 0x655
    prev=[0x63c], succ=[0x67f, 0x80d]
    =================================
    0x655_0x0: v655_0 = PHI v623(0x0), v810
    0x656: v656(0x0) = CONST 
    0x65a: MSTORE v656(0x0), v649
    0x65b: v65b(0x20) = CONST 
    0x65f: v65f = SHA3 v656(0x0), v65b(0x20)
    0x660: v660(0x3) = CONST 
    0x664: v664 = MUL v655_0, v660(0x3)
    0x665: v665 = ADD v664, v65f
    0x666: v666(0x2) = CONST 
    0x668: v668 = ADD v666(0x2), v665
    0x669: v669 = SLOAD v668
    0x66a: v66a(0x10000000000000000) = CONST 
    0x675: v675 = DIV v669, v66a(0x10000000000000000)
    0x676: v676(0xff) = CONST 
    0x678: v678 = AND v676(0xff), v675
    0x679: v679 = ISZERO v678
    0x67a: v67a = ISZERO v679
    0x67b: v67b(0x80d) = CONST 
    0x67e: JUMPI v67b(0x80d), v67a

    Begin block 0x67f
    prev=[0x655], succ=[0x69e, 0x69f]
    =================================
    0x67f: v67f(0x0) = CONST 
    0x67f_0x0: v67f_0 = PHI v623(0x0), v810
    0x683: MSTORE v67f(0x0), v5f6arg1
    0x684: v684(0x1) = CONST 
    0x686: v686(0x20) = CONST 
    0x68a: MSTORE v686(0x20), v684(0x1)
    0x68b: v68b(0x40) = CONST 
    0x68f: v68f = SHA3 v67f(0x0), v68b(0x40)
    0x691: v691 = SLOAD v68f
    0x699: v699 = LT v67f_0, v691
    0x69a: v69a(0x69f) = CONST 
    0x69d: JUMPI v69a(0x69f), v699

    Begin block 0x69e
    prev=[0x67f], succ=[]
    =================================
    0x69e: THROW 

    Begin block 0x69f
    prev=[0x67f], succ=[0x6b9, 0x6bd]
    =================================
    0x69f_0x0: v69f_0 = PHI v623(0x0), v810
    0x6a1: v6a1(0x0) = CONST 
    0x6a3: MSTORE v6a1(0x0), v68f
    0x6a4: v6a4(0x20) = CONST 
    0x6a6: v6a6(0x0) = CONST 
    0x6a8: v6a8 = SHA3 v6a6(0x0), v6a4(0x20)
    0x6aa: v6aa(0x3) = CONST 
    0x6ac: v6ac = MUL v6aa(0x3), v69f_0
    0x6ad: v6ad = ADD v6ac, v6a8
    0x6ae: v6ae(0x1) = CONST 
    0x6b0: v6b0 = ADD v6ae(0x1), v6ad
    0x6b1: v6b1 = SLOAD v6b0
    0x6b3: v6b3 = GT v5f6arg0, v6b1
    0x6b4: v6b4 = ISZERO v6b3
    0x6b5: v6b5(0x6bd) = CONST 
    0x6b8: JUMPI v6b5(0x6bd), v6b4

    Begin block 0x6b9
    prev=[0x69f], succ=[0x6bd]
    =================================
    0x6b9: v6b9(0x2) = CONST 
    0x39ba: v39ba(0x6bd) = CONST 
    0x39da: JUMP v39ba(0x6bd)

    Begin block 0x6bd
    prev=[0x69f, 0x6b9], succ=[0x6d9, 0x6da]
    =================================
    0x6bd_0x0: v6bd_0 = PHI v623(0x0), v810
    0x6be: v6be(0x0) = CONST 
    0x6c2: MSTORE v6be(0x0), v5f6arg1
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0x20) = CONST 
    0x6c7: MSTORE v6c5(0x20), v6c3(0x1)
    0x6c8: v6c8(0x40) = CONST 
    0x6cb: v6cb = SHA3 v6be(0x0), v6c8(0x40)
    0x6cd: v6cd = SLOAD v6cb
    0x6d4: v6d4 = LT v6bd_0, v6cd
    0x6d5: v6d5(0x6da) = CONST 
    0x6d8: JUMPI v6d5(0x6da), v6d4

    Begin block 0x6d9
    prev=[0x6bd], succ=[]
    =================================
    0x6d9: THROW 

    Begin block 0x6da
    prev=[0x6bd], succ=[0x752, 0x753]
    =================================
    0x6da_0x0: v6da_0 = PHI v623(0x0), v810
    0x6da_0x2: v6da_2 = PHI v684(0x1), v6b9(0x2)
    0x6da_0x3: v6da_3 = PHI v623(0x0), v810
    0x6db: v6db(0x0) = CONST 
    0x6df: MSTORE v6db(0x0), v6cb
    0x6e0: v6e0(0x20) = CONST 
    0x6e4: v6e4 = SHA3 v6db(0x0), v6e0(0x20)
    0x6e5: v6e5(0x2) = CONST 
    0x6e7: v6e7(0x3) = CONST 
    0x6eb: v6eb = MUL v6da_0, v6e7(0x3)
    0x6ec: v6ec = ADD v6eb, v6e4
    0x6f0: v6f0 = ADD v6ec, v6e5(0x2)
    0x6f2: v6f2 = SLOAD v6f0
    0x6f3: v6f3(0xff) = CONST 
    0x6f8: v6f8 = AND v6f3(0xff), v6da_2
    0x6f9: v6f9(0x10000000000000000) = CONST 
    0x703: v703 = MUL v6f9(0x10000000000000000), v6f8
    0x704: v704(0xff0000000000000000) = CONST 
    0x70e: v70e(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff) = NOT v704(0xff0000000000000000)
    0x711: v711 = AND v6f2, v70e(0xffffffffffffffffffffffffffffffffffffffffffffff00ffffffffffffffff)
    0x715: v715 = OR v711, v703
    0x718: SSTORE v6f0, v715
    0x71b: MSTORE v6db(0x0), v5f6arg1
    0x71c: v71c(0x1) = CONST 
    0x720: MSTORE v6e0(0x20), v71c(0x1)
    0x721: v721(0x40) = CONST 
    0x724: v724 = SHA3 v6db(0x0), v721(0x40)
    0x726: v726 = SLOAD v724
    0x727: v727(0x1a6e2df3135fe8e5b7327d8181b265f9d5b7c981402cd1b82faf820f0cc054bd) = CONST 
    0x74d: v74d = LT v6da_3, v726
    0x74e: v74e(0x753) = CONST 
    0x751: JUMPI v74e(0x753), v74d

    Begin block 0x752
    prev=[0x6da], succ=[]
    =================================
    0x752: THROW 

    Begin block 0x753
    prev=[0x6da], succ=[0x781, 0x782]
    =================================
    0x753_0x0: v753_0 = PHI v623(0x0), v810
    0x753_0x3: v753_3 = PHI v623(0x0), v810
    0x754: v754(0x0) = CONST 
    0x758: MSTORE v754(0x0), v724
    0x759: v759(0x20) = CONST 
    0x75d: v75d = SHA3 v754(0x0), v759(0x20)
    0x75e: v75e(0x3) = CONST 
    0x762: v762 = MUL v753_0, v75e(0x3)
    0x765: v765 = ADD v75d, v762
    0x766: v766 = SLOAD v765
    0x769: MSTORE v754(0x0), v5f6arg1
    0x76a: v76a(0x1) = CONST 
    0x76e: MSTORE v759(0x20), v76a(0x1)
    0x76f: v76f(0x40) = CONST 
    0x773: v773 = SHA3 v754(0x0), v76f(0x40)
    0x775: v775 = SLOAD v773
    0x77c: v77c = LT v753_3, v775
    0x77d: v77d(0x782) = CONST 
    0x780: JUMPI v77d(0x782), v77c

    Begin block 0x781
    prev=[0x753], succ=[]
    =================================
    0x781: THROW 

    Begin block 0x782
    prev=[0x753], succ=[0x7ba, 0x7bb]
    =================================
    0x782_0x0: v782_0 = PHI v623(0x0), v810
    0x782_0x5: v782_5 = PHI v623(0x0), v810
    0x783: v783(0x0) = CONST 
    0x787: MSTORE v783(0x0), v773
    0x788: v788(0x20) = CONST 
    0x78c: v78c = SHA3 v783(0x0), v788(0x20)
    0x78d: v78d(0x2) = CONST 
    0x78f: v78f(0x3) = CONST 
    0x793: v793 = MUL v782_0, v78f(0x3)
    0x794: v794 = ADD v793, v78c
    0x798: v798 = ADD v794, v78d(0x2)
    0x799: v799 = SLOAD v798
    0x79c: MSTORE v783(0x0), v5f6arg1
    0x79d: v79d(0x1) = CONST 
    0x7a1: MSTORE v788(0x20), v79d(0x1)
    0x7a2: v7a2(0x40) = CONST 
    0x7a6: v7a6 = SHA3 v783(0x0), v7a2(0x40)
    0x7a8: v7a8 = SLOAD v7a6
    0x7a9: v7a9(0xffffffff) = CONST 
    0x7b0: v7b0 = AND v799, v7a9(0xffffffff)
    0x7b5: v7b5 = LT v782_5, v7a8
    0x7b6: v7b6(0x7bb) = CONST 
    0x7b9: JUMPI v7b6(0x7bb), v7b5

    Begin block 0x7ba
    prev=[0x782], succ=[]
    =================================
    0x7ba: THROW 

    Begin block 0x7bb
    prev=[0x782], succ=[0x80d]
    =================================
    0x7bb_0x0: v7bb_0 = PHI v623(0x0), v810
    0x7bb_0x7: v7bb_7 = PHI v684(0x1), v6b9(0x2)
    0x7bc: v7bc(0x0) = CONST 
    0x7c0: MSTORE v7bc(0x0), v7a6
    0x7c1: v7c1(0x20) = CONST 
    0x7c6: v7c6 = SHA3 v7bc(0x0), v7c1(0x20)
    0x7c7: v7c7(0x2) = CONST 
    0x7c9: v7c9(0x3) = CONST 
    0x7cd: v7cd = MUL v7bb_0, v7c9(0x3)
    0x7ce: v7ce = ADD v7cd, v7c6
    0x7cf: v7cf = ADD v7ce, v7c7(0x2)
    0x7d0: v7d0 = SLOAD v7cf
    0x7d1: v7d1(0x40) = CONST 
    0x7d4: v7d4 = MLOAD v7d1(0x40)
    0x7d7: MSTORE v7d4, v766
    0x7da: v7da = ADD v7d4, v7c1(0x20)
    0x7de: MSTORE v7da, v5f6arg1
    0x7df: v7df(0xffffffff) = CONST 
    0x7e6: v7e6 = AND v7df(0xffffffff), v7b0
    0x7e9: v7e9 = ADD v7d1(0x40), v7d4
    0x7ea: MSTORE v7e9, v7e6
    0x7eb: v7eb(0x100000000) = CONST 
    0x7f3: v7f3 = DIV v7d0, v7eb(0x100000000)
    0x7f4: v7f4 = AND v7f3, v7df(0xffffffff)
    0x7f5: v7f5(0x60) = CONST 
    0x7f8: v7f8 = ADD v7d4, v7f5(0x60)
    0x7f9: MSTORE v7f8, v7f4
    0x7fa: v7fa(0xff) = CONST 
    0x7fd: v7fd = AND v7bb_7, v7fa(0xff)
    0x7fe: v7fe(0x80) = CONST 
    0x801: v801 = ADD v7d4, v7fe(0x80)
    0x802: MSTORE v801, v7fd
    0x803: v803 = MLOAD v7d1(0x40)
    0x807: v807 = SUB v7d4, v803
    0x808: v808(0xa0) = CONST 
    0x80a: v80a = ADD v808(0xa0), v807
    0x80c: LOG1 v803, v80a, v727(0x1a6e2df3135fe8e5b7327d8181b265f9d5b7c981402cd1b82faf820f0cc054bd)
    0x43ba: v43ba(0x80d) = CONST 
    0x43da: JUMP v43ba(0x80d)

    Begin block 0x80d
    prev=[0x655, 0x7bb], succ=[0x625]
    =================================
    0x80d_0x0: v80d_0 = PHI v623(0x0), v810
    0x80e: v80e(0x1) = CONST 
    0x810: v810 = ADD v80e(0x1), v80d_0
    0x811: v811(0x625) = CONST 
    0x814: JUMP v811(0x625)

    Begin block 0x9d1c
    prev=[0x625], succ=[]
    =================================
    0x9d21: RETURNPRIVATE v5f6arg2

    Begin block 0x9cf7
    prev=[0x5f6], succ=[]
    =================================
    0x9cfc: RETURNPRIVATE v5f6arg2

}

function fallback()() public {
    Begin block 0x6c
    prev=[], succ=[]
    =================================
    0x6d: v6d(0x0) = CONST 
    0x70: REVERT v6d(0x0), v6d(0x0)

}

function manualInsuranceResolution(bytes32,uint8,bytes32)() public {
    Begin block 0x71
    prev=[], succ=[0x79, 0x7d]
    =================================
    0x72: v72 = CALLVALUE 
    0x74: v74 = ISZERO v72
    0x75: v75(0x7d) = CONST 
    0x78: JUMPI v75(0x7d), v74

    Begin block 0x79
    prev=[0x71], succ=[]
    =================================
    0x79: v79(0x0) = CONST 
    0x7c: REVERT v79(0x0), v79(0x0)

    Begin block 0x7d
    prev=[0x71], succ=[0x9bd4]
    =================================
    0x7f: v7f(0x9bd4) = CONST 
    0x82: v82(0x4) = CONST 
    0x84: v84 = CALLDATALOAD v82(0x4)
    0x85: v85(0xff) = CONST 
    0x87: v87(0x24) = CONST 
    0x89: v89 = CALLDATALOAD v87(0x24)
    0x8a: v8a = AND v89, v85(0xff)
    0x8b: v8b(0x44) = CONST 
    0x8d: v8d = CALLDATALOAD v8b(0x44)
    0x8e: v8e(0x156) = CONST 
    0x91: CALLPRIVATE v8e(0x156), v8d, v8a, v84, v7f(0x9bd4)

    Begin block 0x9bd4
    prev=[0x7d], succ=[]
    =================================
    0x9bd5: STOP 

}

function 0x815(v815arg0, v815arg1) private {
    Begin block 0x815
    prev=[], succ=[0x83b, 0x9d41]
    =================================
    0x816: v816(0x0) = CONST 
    0x819: v819 = SLOAD v816(0x0)
    0x81a: v81a = CALLER 
    0x81b: v81b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x832: v832 = AND v81b(0xffffffffffffffffffffffffffffffffffffffff), v81a
    0x834: v834 = AND v819, v81b(0xffffffffffffffffffffffffffffffffffffffff)
    0x835: v835 = EQ v834, v832
    0x836: v836 = ISZERO v835
    0x837: v837(0x9d41) = CONST 
    0x83a: JUMPI v837(0x9d41), v836

    Begin block 0x83b
    prev=[0x815], succ=[0x9db6]
    =================================
    0x83c: v83c(0x0) = CONST 
    0x840: MSTORE v83c(0x0), v815arg0
    0x841: v841(0x1) = CONST 
    0x843: v843(0x20) = CONST 
    0x845: MSTORE v843(0x20), v841(0x1)
    0x846: v846(0x40) = CONST 
    0x849: v849 = SHA3 v83c(0x0), v846(0x40)
    0x84a: v84a = SLOAD v849
    0x4dba: v4dba(0x9db6) = CONST 
    0x4dda: JUMP v4dba(0x9db6)

    Begin block 0x9db6
    prev=[0x83b], succ=[]
    =================================
    0x9dba: RETURNPRIVATE v815arg1, v84a

    Begin block 0x9d41
    prev=[0x815], succ=[]
    =================================
    0x9d45: RETURNPRIVATE v815arg1, v816(0x0)

}

function 0x874(v874arg0) private {
    Begin block 0x874
    prev=[], succ=[]
    =================================
    0x875: v875(0x40) = CONST 
    0x878: v878 = MLOAD v875(0x40)
    0x879: v879(0xa0) = CONST 
    0x87c: v87c = ADD v878, v879(0xa0)
    0x87e: MSTORE v875(0x40), v87c
    0x87f: v87f(0x0) = CONST 
    0x883: MSTORE v878, v87f(0x0)
    0x884: v884(0x20) = CONST 
    0x887: v887 = ADD v878, v884(0x20)
    0x88a: MSTORE v887, v87f(0x0)
    0x88d: v88d = ADD v878, v875(0x40)
    0x890: MSTORE v88d, v87f(0x0)
    0x891: v891(0x60) = CONST 
    0x894: v894 = ADD v878, v891(0x60)
    0x897: MSTORE v894, v87f(0x0)
    0x898: v898(0x80) = CONST 
    0x89b: v89b = ADD v878, v898(0x80)
    0x89f: MSTORE v89b, v87f(0x0)
    0x8a1: RETURNPRIVATE v874arg0, v878

}

function getInsurance(bytes32,uint256)() public {
    Begin block 0x94
    prev=[], succ=[0x9c, 0xa0]
    =================================
    0x95: v95 = CALLVALUE 
    0x97: v97 = ISZERO v95
    0x98: v98(0xa0) = CONST 
    0x9b: JUMPI v98(0xa0), v97

    Begin block 0x9c
    prev=[0x94], succ=[]
    =================================
    0x9c: v9c(0x0) = CONST 
    0x9f: REVERT v9c(0x0), v9c(0x0)

    Begin block 0xa0
    prev=[0x94], succ=[0xaf]
    =================================
    0xa2: va2(0xaf) = CONST 
    0xa5: va5(0x4) = CONST 
    0xa7: va7 = CALLDATALOAD va5(0x4)
    0xa8: va8(0x24) = CONST 
    0xaa: vaa = CALLDATALOAD va8(0x24)
    0xab: vab(0x342) = CONST 
    0xae: vae_0, vae_1, vae_2, vae_3, vae_4 = CALLPRIVATE vab(0x342), vaa, va7, va2(0xaf)

    Begin block 0xaf
    prev=[0xa0], succ=[]
    =================================
    0xb0: vb0(0x40) = CONST 
    0xb3: vb3 = MLOAD vb0(0x40)
    0xb6: MSTORE vb3, vae_4
    0xb7: vb7(0x20) = CONST 
    0xba: vba = ADD vb3, vb7(0x20)
    0xbe: MSTORE vba, vae_3
    0xbf: vbf(0xffffffff) = CONST 
    0xc6: vc6 = AND vbf(0xffffffff), vae_2
    0xc9: vc9 = ADD vb0(0x40), vb3
    0xca: MSTORE vc9, vc6
    0xcc: vcc = AND vbf(0xffffffff), vae_1
    0xcd: vcd(0x60) = CONST 
    0xd0: vd0 = ADD vb3, vcd(0x60)
    0xd1: MSTORE vd0, vcc
    0xd2: vd2(0xff) = CONST 
    0xd4: vd4 = AND vd2(0xff), vae_0
    0xd5: vd5(0x80) = CONST 
    0xd8: vd8 = ADD vb3, vd5(0x80)
    0xd9: MSTORE vd8, vd4
    0xda: vda = MLOAD vb0(0x40)
    0xde: vde = SUB vb3, vda
    0xdf: vdf(0xa0) = CONST 
    0xe1: ve1 = ADD vdf(0xa0), vde
    0xe3: RETURN vda, ve1

}

function addNewInsurance(bytes32,uint256,uint32,uint32,bytes32)() public {
    Begin block 0xe4
    prev=[], succ=[0xec, 0xf0]
    =================================
    0xe5: ve5 = CALLVALUE 
    0xe7: ve7 = ISZERO ve5
    0xe8: ve8(0xf0) = CONST 
    0xeb: JUMPI ve8(0xf0), ve7

    Begin block 0xec
    prev=[0xe4], succ=[]
    =================================
    0xec: vec(0x0) = CONST 
    0xef: REVERT vec(0x0), vec(0x0)

    Begin block 0xf0
    prev=[0xe4], succ=[0x9bf5]
    =================================
    0xf2: vf2(0x9bf5) = CONST 
    0xf5: vf5(0x4) = CONST 
    0xf7: vf7 = CALLDATALOAD vf5(0x4)
    0xf8: vf8(0x24) = CONST 
    0xfa: vfa = CALLDATALOAD vf8(0x24)
    0xfb: vfb(0xffffffff) = CONST 
    0x100: v100(0x44) = CONST 
    0x102: v102 = CALLDATALOAD v100(0x44)
    0x104: v104 = AND vfb(0xffffffff), v102
    0x106: v106(0x64) = CONST 
    0x108: v108 = CALLDATALOAD v106(0x64)
    0x109: v109 = AND v108, vfb(0xffffffff)
    0x10a: v10a(0x84) = CONST 
    0x10c: v10c = CALLDATALOAD v10a(0x84)
    0x10d: v10d(0x416) = CONST 
    0x110: CALLPRIVATE v10d(0x416), v10c, v109, v104, vfa, vf7, vf2(0x9bf5)

    Begin block 0x9bf5
    prev=[0xf0], succ=[]
    =================================
    0x9bf6: STOP 

}

