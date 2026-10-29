// ---- Gigahorse recovered facts ----
// Contract: b05_contract_069
// Public functions (10):
//   buy()  [0xa6f2ae3a]
//   buyWithAddress(address)  [0xb8f3b75d]
//   buyWithAddressAndFunction(address,bytes4)  [0xfae4a213]
//   buyWithFunction(bytes4)  [0xb622ab4a]
//   developer()  [0xca4b208b]
//   sale()  [0x6ad1fe02]
//   set_addresses(address,address)  [0x471efe66]
//   token()  [0xfc0c546a]
//   withdrawETH()  [0xe086e5ec]
//   withdrawToken(address)  [0x89476069]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x88]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x88) = CONST 
    0xa: JUMPI v7(0x88), v6

    Begin block 0xb
    prev=[0x0], succ=[0x25, 0x2c260]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x471efe66) = CONST 
    0x20: v20 = EQ v19, v1a(0x471efe66)
    0x25e60: v25e60(0x2c260) = CONST 
    0x25e80: JUMPI v25e60(0x2c260), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0x2cc60]
    =================================
    0x26: v26(0x6ad1fe02) = CONST 
    0x2b: v2b = EQ v26(0x6ad1fe02), v19
    0x26860: v26860(0x2cc60) = CONST 
    0x26880: JUMPI v26860(0x2cc60), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0x2d660]
    =================================
    0x31: v31(0x89476069) = CONST 
    0x36: v36 = EQ v31(0x89476069), v19
    0x27260: v27260(0x2d660) = CONST 
    0x27280: JUMPI v27260(0x2d660), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0x2e060]
    =================================
    0x3c: v3c(0xa6f2ae3a) = CONST 
    0x41: v41 = EQ v3c(0xa6f2ae3a), v19
    0x27c60: v27c60(0x2e060) = CONST 
    0x27c80: JUMPI v27c60(0x2e060), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x2ea60]
    =================================
    0x47: v47(0xb622ab4a) = CONST 
    0x4c: v4c = EQ v47(0xb622ab4a), v19
    0x28660: v28660(0x2ea60) = CONST 
    0x28680: JUMPI v28660(0x2ea60), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x2f460]
    =================================
    0x52: v52(0xb8f3b75d) = CONST 
    0x57: v57 = EQ v52(0xb8f3b75d), v19
    0x29060: v29060(0x2f460) = CONST 
    0x29080: JUMPI v29060(0x2f460), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x2fe60]
    =================================
    0x5d: v5d(0xca4b208b) = CONST 
    0x62: v62 = EQ v5d(0xca4b208b), v19
    0x29a60: v29a60(0x2fe60) = CONST 
    0x29a80: JUMPI v29a60(0x2fe60), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x30860]
    =================================
    0x68: v68(0xe086e5ec) = CONST 
    0x6d: v6d = EQ v68(0xe086e5ec), v19
    0x2a460: v2a460(0x30860) = CONST 
    0x2a480: JUMPI v2a460(0x30860), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x31260]
    =================================
    0x73: v73(0xfae4a213) = CONST 
    0x78: v78 = EQ v73(0xfae4a213), v19
    0x2ae60: v2ae60(0x31260) = CONST 
    0x2ae80: JUMPI v2ae60(0x31260), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x31c60]
    =================================
    0x7e: v7e(0xfc0c546a) = CONST 
    0x83: v83 = EQ v7e(0xfc0c546a), v19
    0x2b860: v2b860(0x31c60) = CONST 
    0x2b880: JUMPI v2b860(0x31c60), v83

    Begin block 0x88
    prev=[0x0, 0x7d], succ=[0xb8a0]
    =================================
    0x89: v89(0xb8a0) = CONST 
    0xc20: vc20(0x8c) = CONST 
    0xc40: CALLPRIVATE vc20(0x8c), v89(0xb8a0)

    Begin block 0xb8a0
    prev=[0x88], succ=[]
    =================================
    0xb8a1: STOP 

    Begin block 0x31c60
    prev=[0x7d], succ=[]
    =================================
    0x31c80: v31c80(0x1fc) = CONST 
    0x31ca0: CALLPRIVATE v31c80(0x1fc)

    Begin block 0x31260
    prev=[0x72], succ=[]
    =================================
    0x31280: v31280(0x1b9) = CONST 
    0x312a0: CALLPRIVATE v31280(0x1b9)

    Begin block 0x30860
    prev=[0x67], succ=[]
    =================================
    0x30880: v30880(0x1a4) = CONST 
    0x308a0: CALLPRIVATE v30880(0x1a4)

    Begin block 0x2fe60
    prev=[0x5c], succ=[]
    =================================
    0x2fe80: v2fe80(0x175) = CONST 
    0x2fea0: CALLPRIVATE v2fe80(0x175)

    Begin block 0x2f460
    prev=[0x51], succ=[]
    =================================
    0x2f480: v2f480(0x154) = CONST 
    0x2f4a0: CALLPRIVATE v2f480(0x154)

    Begin block 0x2ea60
    prev=[0x46], succ=[]
    =================================
    0x2ea80: v2ea80(0x11d) = CONST 
    0x2eaa0: CALLPRIVATE v2ea80(0x11d)

    Begin block 0x2e060
    prev=[0x3b], succ=[]
    =================================
    0x2e080: v2e080(0x108) = CONST 
    0x2e0a0: CALLPRIVATE v2e080(0x108)

    Begin block 0x2d660
    prev=[0x30], succ=[]
    =================================
    0x2d680: v2d680(0xe7) = CONST 
    0x2d6a0: CALLPRIVATE v2d680(0xe7)

    Begin block 0x2cc60
    prev=[0x25], succ=[]
    =================================
    0x2cc80: v2cc80(0xb8) = CONST 
    0x2cca0: CALLPRIVATE v2cc80(0xb8)

    Begin block 0x2c260
    prev=[0xb], succ=[]
    =================================
    0x2c280: v2c280(0x91) = CONST 
    0x2c2a0: CALLPRIVATE v2c280(0x91)

}

function buy()() public {
    Begin block 0x108
    prev=[], succ=[0x10f, 0x113]
    =================================
    0x109: v109 = CALLVALUE 
    0x10a: v10a = ISZERO v109
    0x10b: v10b(0x113) = CONST 
    0x10e: JUMPI v10b(0x113), v10a

    Begin block 0x10f
    prev=[0x108], succ=[]
    =================================
    0x10f: v10f(0x0) = CONST 
    0x112: REVERT v10f(0x0), v10f(0x0)

    Begin block 0x113
    prev=[0x108], succ=[0xb93e]
    =================================
    0x114: v114(0xb93e) = CONST 
    0x117: v117(0x3b1) = CONST 
    0x11a: CALLPRIVATE v117(0x3b1), v114(0xb93e)

    Begin block 0xb93e
    prev=[0x113], succ=[]
    =================================
    0xb93f: STOP 

}

function buyWithFunction(bytes4)() public {
    Begin block 0x11d
    prev=[], succ=[0x124, 0x128]
    =================================
    0x11e: v11e = CALLVALUE 
    0x11f: v11f = ISZERO v11e
    0x120: v120(0x128) = CONST 
    0x123: JUMPI v120(0x128), v11f

    Begin block 0x124
    prev=[0x11d], succ=[]
    =================================
    0x124: v124(0x0) = CONST 
    0x127: REVERT v124(0x0), v124(0x0)

    Begin block 0x128
    prev=[0x11d], succ=[0xb95f]
    =================================
    0x129: v129(0xb95f) = CONST 
    0x12c: v12c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x149: v149(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v12c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x14a: v14a(0x4) = CONST 
    0x14c: v14c = CALLDATALOAD v14a(0x4)
    0x14d: v14d = AND v14c, v149(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x14e: v14e(0x400) = CONST 
    0x151: CALLPRIVATE v14e(0x400), v14d, v129(0xb95f)

    Begin block 0xb95f
    prev=[0x128], succ=[]
    =================================
    0xb960: STOP 

}

function buyWithAddress(address)() public {
    Begin block 0x154
    prev=[], succ=[0x15b, 0x15f]
    =================================
    0x155: v155 = CALLVALUE 
    0x156: v156 = ISZERO v155
    0x157: v157(0x15f) = CONST 
    0x15a: JUMPI v157(0x15f), v156

    Begin block 0x15b
    prev=[0x154], succ=[]
    =================================
    0x15b: v15b(0x0) = CONST 
    0x15e: REVERT v15b(0x0), v15b(0x0)

    Begin block 0x15f
    prev=[0x154], succ=[0xb980]
    =================================
    0x160: v160(0xb980) = CONST 
    0x163: v163(0x1) = CONST 
    0x165: v165(0xa0) = CONST 
    0x167: v167(0x2) = CONST 
    0x169: v169(0x10000000000000000000000000000000000000000) = EXP v167(0x2), v165(0xa0)
    0x16a: v16a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v169(0x10000000000000000000000000000000000000000), v163(0x1)
    0x16b: v16b(0x4) = CONST 
    0x16d: v16d = CALLDATALOAD v16b(0x4)
    0x16e: v16e = AND v16d, v16a(0xffffffffffffffffffffffffffffffffffffffff)
    0x16f: v16f(0x46b) = CONST 
    0x172: CALLPRIVATE v16f(0x46b), v16e, v160(0xb980)

    Begin block 0xb980
    prev=[0x15f], succ=[]
    =================================
    0xb981: STOP 

}

function developer()() public {
    Begin block 0x175
    prev=[], succ=[0x17c, 0x180]
    =================================
    0x176: v176 = CALLVALUE 
    0x177: v177 = ISZERO v176
    0x178: v178(0x180) = CONST 
    0x17b: JUMPI v178(0x180), v177

    Begin block 0x17c
    prev=[0x175], succ=[]
    =================================
    0x17c: v17c(0x0) = CONST 
    0x17f: REVERT v17c(0x0), v17c(0x0)

    Begin block 0x180
    prev=[0x175], succ=[0x4d7]
    =================================
    0x181: v181(0xb9a1) = CONST 
    0x184: v184(0x4d7) = CONST 
    0x187: JUMP v184(0x4d7)

    Begin block 0x4d7
    prev=[0x180], succ=[0xb9a1]
    =================================
    0x4d8: v4d8(0x0) = CONST 
    0x4da: v4da = SLOAD v4d8(0x0)
    0x4db: v4db(0x1) = CONST 
    0x4dd: v4dd(0xa0) = CONST 
    0x4df: v4df(0x2) = CONST 
    0x4e1: v4e1(0x10000000000000000000000000000000000000000) = EXP v4df(0x2), v4dd(0xa0)
    0x4e2: v4e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e1(0x10000000000000000000000000000000000000000), v4db(0x1)
    0x4e3: v4e3 = AND v4e2(0xffffffffffffffffffffffffffffffffffffffff), v4da
    0x4e5: JUMP v181(0xb9a1)

    Begin block 0xb9a1
    prev=[0x4d7], succ=[]
    =================================
    0xb9a2: vb9a2(0x40) = CONST 
    0xb9a4: vb9a4 = MLOAD vb9a2(0x40)
    0xb9a5: vb9a5(0x1) = CONST 
    0xb9a7: vb9a7(0xa0) = CONST 
    0xb9a9: vb9a9(0x2) = CONST 
    0xb9ab: vb9ab(0x10000000000000000000000000000000000000000) = EXP vb9a9(0x2), vb9a7(0xa0)
    0xb9ac: vb9ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9ab(0x10000000000000000000000000000000000000000), vb9a5(0x1)
    0xb9af: vb9af = AND v4e3, vb9ac(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9b1: MSTORE vb9a4, vb9af
    0xb9b2: vb9b2(0x20) = CONST 
    0xb9b4: vb9b4 = ADD vb9b2(0x20), vb9a4
    0xb9b5: vb9b5(0x40) = CONST 
    0xb9b7: vb9b7 = MLOAD vb9b5(0x40)
    0xb9ba: vb9ba = SUB vb9b4, vb9b7
    0xb9bc: RETURN vb9b7, vb9ba

}

function withdrawETH()() public {
    Begin block 0x1a4
    prev=[], succ=[0x1ab, 0x1af]
    =================================
    0x1a5: v1a5 = CALLVALUE 
    0x1a6: v1a6 = ISZERO v1a5
    0x1a7: v1a7(0x1af) = CONST 
    0x1aa: JUMPI v1a7(0x1af), v1a6

    Begin block 0x1ab
    prev=[0x1a4], succ=[]
    =================================
    0x1ab: v1ab(0x0) = CONST 
    0x1ae: REVERT v1ab(0x0), v1ab(0x0)

    Begin block 0x1af
    prev=[0x1a4], succ=[0xb9dc]
    =================================
    0x1b0: v1b0(0xb9dc) = CONST 
    0x1b3: v1b3(0x4e6) = CONST 
    0x1b6: CALLPRIVATE v1b3(0x4e6), v1b0(0xb9dc)

    Begin block 0xb9dc
    prev=[0x1af], succ=[]
    =================================
    0xb9dd: STOP 

}

function buyWithAddressAndFunction(address,bytes4)() public {
    Begin block 0x1b9
    prev=[], succ=[0x1c0, 0x1c4]
    =================================
    0x1ba: v1ba = CALLVALUE 
    0x1bb: v1bb = ISZERO v1ba
    0x1bc: v1bc(0x1c4) = CONST 
    0x1bf: JUMPI v1bc(0x1c4), v1bb

    Begin block 0x1c0
    prev=[0x1b9], succ=[]
    =================================
    0x1c0: v1c0(0x0) = CONST 
    0x1c3: REVERT v1c0(0x0), v1c0(0x0)

    Begin block 0x1c4
    prev=[0x1b9], succ=[0xb9fd]
    =================================
    0x1c5: v1c5(0xb9fd) = CONST 
    0x1c8: v1c8(0x1) = CONST 
    0x1ca: v1ca(0xa0) = CONST 
    0x1cc: v1cc(0x2) = CONST 
    0x1ce: v1ce(0x10000000000000000000000000000000000000000) = EXP v1cc(0x2), v1ca(0xa0)
    0x1cf: v1cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ce(0x10000000000000000000000000000000000000000), v1c8(0x1)
    0x1d0: v1d0(0x4) = CONST 
    0x1d2: v1d2 = CALLDATALOAD v1d0(0x4)
    0x1d3: v1d3 = AND v1d2, v1cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d4: v1d4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f1: v1f1(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1d4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1f2: v1f2(0x24) = CONST 
    0x1f4: v1f4 = CALLDATALOAD v1f2(0x24)
    0x1f5: v1f5 = AND v1f4, v1f1(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x1f6: v1f6(0x53d) = CONST 
    0x1f9: CALLPRIVATE v1f6(0x53d), v1f5, v1d3, v1c5(0xb9fd)

    Begin block 0xb9fd
    prev=[0x1c4], succ=[]
    =================================
    0xb9fe: STOP 

}

function token()() public {
    Begin block 0x1fc
    prev=[], succ=[0x203, 0x207]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1fe: v1fe = ISZERO v1fd
    0x1ff: v1ff(0x207) = CONST 
    0x202: JUMPI v1ff(0x207), v1fe

    Begin block 0x203
    prev=[0x1fc], succ=[]
    =================================
    0x203: v203(0x0) = CONST 
    0x206: REVERT v203(0x0), v203(0x0)

    Begin block 0x207
    prev=[0x1fc], succ=[0x5c6]
    =================================
    0x208: v208(0xba1e) = CONST 
    0x20b: v20b(0x5c6) = CONST 
    0x20e: JUMP v20b(0x5c6)

    Begin block 0x5c6
    prev=[0x207], succ=[0xba1e]
    =================================
    0x5c7: v5c7(0x2) = CONST 
    0x5c9: v5c9 = SLOAD v5c7(0x2)
    0x5ca: v5ca(0x1) = CONST 
    0x5cc: v5cc(0xa0) = CONST 
    0x5ce: v5ce(0x2) = CONST 
    0x5d0: v5d0(0x10000000000000000000000000000000000000000) = EXP v5ce(0x2), v5cc(0xa0)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d0(0x10000000000000000000000000000000000000000), v5ca(0x1)
    0x5d2: v5d2 = AND v5d1(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5d4: JUMP v208(0xba1e)

    Begin block 0xba1e
    prev=[0x5c6], succ=[]
    =================================
    0xba1f: vba1f(0x40) = CONST 
    0xba21: vba21 = MLOAD vba1f(0x40)
    0xba22: vba22(0x1) = CONST 
    0xba24: vba24(0xa0) = CONST 
    0xba26: vba26(0x2) = CONST 
    0xba28: vba28(0x10000000000000000000000000000000000000000) = EXP vba26(0x2), vba24(0xa0)
    0xba29: vba29(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba28(0x10000000000000000000000000000000000000000), vba22(0x1)
    0xba2c: vba2c = AND v5d2, vba29(0xffffffffffffffffffffffffffffffffffffffff)
    0xba2e: MSTORE vba21, vba2c
    0xba2f: vba2f(0x20) = CONST 
    0xba31: vba31 = ADD vba2f(0x20), vba21
    0xba32: vba32(0x40) = CONST 
    0xba34: vba34 = MLOAD vba32(0x40)
    0xba37: vba37 = SUB vba31, vba34
    0xba39: RETURN vba34, vba37

}

function 0x22b(v22barg0, v22barg1, v22barg2) private {
    Begin block 0x22b
    prev=[], succ=[0x242, 0x246]
    =================================
    0x22c: v22c(0x0) = CONST 
    0x22e: v22e = SLOAD v22c(0x0)
    0x22f: v22f = CALLER 
    0x230: v230(0x1) = CONST 
    0x232: v232(0xa0) = CONST 
    0x234: v234(0x2) = CONST 
    0x236: v236(0x10000000000000000000000000000000000000000) = EXP v234(0x2), v232(0xa0)
    0x237: v237(0xffffffffffffffffffffffffffffffffffffffff) = SUB v236(0x10000000000000000000000000000000000000000), v230(0x1)
    0x23a: v23a = AND v237(0xffffffffffffffffffffffffffffffffffffffff), v22f
    0x23c: v23c = AND v22e, v237(0xffffffffffffffffffffffffffffffffffffffff)
    0x23d: v23d = EQ v23c, v23a
    0x23e: v23e(0x246) = CONST 
    0x241: JUMPI v23e(0x246), v23d

    Begin block 0x242
    prev=[0x22b], succ=[]
    =================================
    0x242: v242(0x0) = CONST 
    0x245: REVERT v242(0x0), v242(0x0)

    Begin block 0x246
    prev=[0x22b], succ=[0x12eb7]
    =================================
    0x247: v247(0x1) = CONST 
    0x24a: v24a = SLOAD v247(0x1)
    0x24b: v24b(0x1) = CONST 
    0x24d: v24d(0xa0) = CONST 
    0x24f: v24f(0x2) = CONST 
    0x251: v251(0x10000000000000000000000000000000000000000) = EXP v24f(0x2), v24d(0xa0)
    0x252: v252(0xffffffffffffffffffffffffffffffffffffffff) = SUB v251(0x10000000000000000000000000000000000000000), v24b(0x1)
    0x255: v255 = AND v22barg1, v252(0xffffffffffffffffffffffffffffffffffffffff)
    0x256: v256(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26b: v26b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v256(0xffffffffffffffffffffffffffffffffffffffff)
    0x26e: v26e = AND v26b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v24a
    0x26f: v26f = OR v26e, v255
    0x272: SSTORE v247(0x1), v26f
    0x273: v273(0x2) = CONST 
    0x276: v276 = SLOAD v273(0x2)
    0x279: v279 = AND v22barg0, v252(0xffffffffffffffffffffffffffffffffffffffff)
    0x27d: v27d = AND v26b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v276
    0x281: v281 = OR v27d, v279
    0x283: SSTORE v273(0x2), v281
    0x2020: v2020(0x12eb7) = CONST 
    0x2040: JUMP v2020(0x12eb7)

    Begin block 0x12eb7
    prev=[0x246], succ=[]
    =================================
    0x12eba: RETURNPRIVATE v22barg2

}

function 0x297(v297arg0, v297arg1) private {
    Begin block 0x297
    prev=[], succ=[0x2ae, 0x2b2]
    =================================
    0x298: v298(0x0) = CONST 
    0x29a: v29a = SLOAD v298(0x0)
    0x29b: v29b = CALLER 
    0x29c: v29c(0x1) = CONST 
    0x29e: v29e(0xa0) = CONST 
    0x2a0: v2a0(0x2) = CONST 
    0x2a2: v2a2(0x10000000000000000000000000000000000000000) = EXP v2a0(0x2), v29e(0xa0)
    0x2a3: v2a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a2(0x10000000000000000000000000000000000000000), v29c(0x1)
    0x2a6: v2a6 = AND v2a3(0xffffffffffffffffffffffffffffffffffffffff), v29b
    0x2a8: v2a8 = AND v29a, v2a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a9: v2a9 = EQ v2a8, v2a6
    0x2aa: v2aa(0x2b2) = CONST 
    0x2ad: JUMPI v2aa(0x2b2), v2a9

    Begin block 0x2ae
    prev=[0x297], succ=[]
    =================================
    0x2ae: v2ae(0x0) = CONST 
    0x2b1: REVERT v2ae(0x0), v2ae(0x0)

    Begin block 0x2b2
    prev=[0x297], succ=[0x31c, 0x320]
    =================================
    0x2b3: v2b3(0x2) = CONST 
    0x2b5: v2b5 = SLOAD v2b3(0x2)
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: v2b9 = SLOAD v2b6(0x0)
    0x2ba: v2ba(0x1) = CONST 
    0x2bc: v2bc(0xa0) = CONST 
    0x2be: v2be(0x2) = CONST 
    0x2c0: v2c0(0x10000000000000000000000000000000000000000) = EXP v2be(0x2), v2bc(0xa0)
    0x2c1: v2c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c0(0x10000000000000000000000000000000000000000), v2ba(0x1)
    0x2c4: v2c4 = AND v2c1(0xffffffffffffffffffffffffffffffffffffffff), v2b5
    0x2c6: v2c6(0xa9059cbb) = CONST 
    0x2ce: v2ce = AND v2c1(0xffffffffffffffffffffffffffffffffffffffff), v2b9
    0x2d2: v2d2 = AND v297arg0, v2c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d4: v2d4(0x70a08231) = CONST 
    0x2da: v2da = ADDRESS 
    0x2dc: v2dc(0x40) = CONST 
    0x2de: v2de = MLOAD v2dc(0x40)
    0x2df: v2df(0x20) = CONST 
    0x2e1: v2e1 = ADD v2df(0x20), v2de
    0x2e2: MSTORE v2e1, v2b6(0x0)
    0x2e3: v2e3(0x40) = CONST 
    0x2e5: v2e5 = MLOAD v2e3(0x40)
    0x2e6: v2e6(0xe0) = CONST 
    0x2e8: v2e8(0x2) = CONST 
    0x2ea: v2ea(0x100000000000000000000000000000000000000000000000000000000) = EXP v2e8(0x2), v2e6(0xe0)
    0x2eb: v2eb(0xffffffff) = CONST 
    0x2f1: v2f1(0x70a08231) = AND v2d4(0x70a08231), v2eb(0xffffffff)
    0x2f2: v2f2(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v2f1(0x70a08231), v2ea(0x100000000000000000000000000000000000000000000000000000000)
    0x2f4: MSTORE v2e5, v2f2(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2f5: v2f5(0x1) = CONST 
    0x2f7: v2f7(0xa0) = CONST 
    0x2f9: v2f9(0x2) = CONST 
    0x2fb: v2fb(0x10000000000000000000000000000000000000000) = EXP v2f9(0x2), v2f7(0xa0)
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fb(0x10000000000000000000000000000000000000000), v2f5(0x1)
    0x2ff: v2ff = AND v2da, v2fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x300: v300(0x4) = CONST 
    0x303: v303 = ADD v2e5, v300(0x4)
    0x304: MSTORE v303, v2ff
    0x305: v305(0x24) = CONST 
    0x307: v307 = ADD v305(0x24), v2e5
    0x308: v308(0x20) = CONST 
    0x30a: v30a(0x40) = CONST 
    0x30c: v30c = MLOAD v30a(0x40)
    0x30f: v30f = SUB v307, v30c
    0x311: v311(0x0) = CONST 
    0x315: v315 = EXTCODESIZE v2d2
    0x316: v316 = ISZERO v315
    0x317: v317 = ISZERO v316
    0x318: v318(0x320) = CONST 
    0x31b: JUMPI v318(0x320), v317

    Begin block 0x31c
    prev=[0x2b2], succ=[]
    =================================
    0x31c: v31c(0x0) = CONST 
    0x31f: REVERT v31c(0x0), v31c(0x0)

    Begin block 0x320
    prev=[0x2b2], succ=[0x32d, 0x331]
    =================================
    0x321: v321(0x2c6) = CONST 
    0x324: v324 = GAS 
    0x325: v325 = SUB v324, v321(0x2c6)
    0x326: v326 = CALL v325, v2d2, v311(0x0), v30c, v30f, v30c, v308(0x20)
    0x327: v327 = ISZERO v326
    0x328: v328 = ISZERO v327
    0x329: v329(0x331) = CONST 
    0x32c: JUMPI v329(0x331), v328

    Begin block 0x32d
    prev=[0x320], succ=[]
    =================================
    0x32d: v32d(0x0) = CONST 
    0x330: REVERT v32d(0x0), v32d(0x0)

    Begin block 0x331
    prev=[0x320], succ=[0x383, 0x387]
    =================================
    0x335: v335(0x40) = CONST 
    0x337: v337 = MLOAD v335(0x40)
    0x339: v339 = MLOAD v337
    0x33c: v33c(0x0) = CONST 
    0x33e: v33e(0x40) = CONST 
    0x340: v340 = MLOAD v33e(0x40)
    0x341: v341(0x20) = CONST 
    0x343: v343 = ADD v341(0x20), v340
    0x344: MSTORE v343, v33c(0x0)
    0x345: v345(0x40) = CONST 
    0x347: v347 = MLOAD v345(0x40)
    0x348: v348(0xe0) = CONST 
    0x34a: v34a(0x2) = CONST 
    0x34c: v34c(0x100000000000000000000000000000000000000000000000000000000) = EXP v34a(0x2), v348(0xe0)
    0x34d: v34d(0xffffffff) = CONST 
    0x353: v353 = AND v2c6(0xa9059cbb), v34d(0xffffffff)
    0x354: v354 = MUL v353, v34c(0x100000000000000000000000000000000000000000000000000000000)
    0x356: MSTORE v347, v354
    0x357: v357(0x1) = CONST 
    0x359: v359(0xa0) = CONST 
    0x35b: v35b(0x2) = CONST 
    0x35d: v35d(0x10000000000000000000000000000000000000000) = EXP v35b(0x2), v359(0xa0)
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35d(0x10000000000000000000000000000000000000000), v357(0x1)
    0x361: v361 = AND v2ce, v35e(0xffffffffffffffffffffffffffffffffffffffff)
    0x362: v362(0x4) = CONST 
    0x365: v365 = ADD v347, v362(0x4)
    0x366: MSTORE v365, v361
    0x367: v367(0x24) = CONST 
    0x36a: v36a = ADD v347, v367(0x24)
    0x36b: MSTORE v36a, v339
    0x36c: v36c(0x44) = CONST 
    0x36e: v36e = ADD v36c(0x44), v347
    0x36f: v36f(0x20) = CONST 
    0x371: v371(0x40) = CONST 
    0x373: v373 = MLOAD v371(0x40)
    0x376: v376 = SUB v36e, v373
    0x378: v378(0x0) = CONST 
    0x37c: v37c = EXTCODESIZE v2c4
    0x37d: v37d = ISZERO v37c
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x331], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x331], succ=[0x394, 0x398]
    =================================
    0x388: v388(0x2c6) = CONST 
    0x38b: v38b = GAS 
    0x38c: v38c = SUB v38b, v388(0x2c6)
    0x38d: v38d = CALL v38c, v2c4, v378(0x0), v373, v376, v373, v36f(0x20)
    0x38e: v38e = ISZERO v38d
    0x38f: v38f = ISZERO v38e
    0x390: v390(0x398) = CONST 
    0x393: JUMPI v390(0x398), v38f

    Begin block 0x394
    prev=[0x387], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x397: REVERT v394(0x0), v394(0x0)

    Begin block 0x398
    prev=[0x387], succ=[0x3a9, 0xba59]
    =================================
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a0: v3a0 = MLOAD v39e
    0x3a3: v3a3 = ISZERO v3a0
    0x3a4: v3a4 = ISZERO v3a3
    0x3a5: v3a5(0xba59) = CONST 
    0x3a8: JUMPI v3a5(0xba59), v3a4

    Begin block 0x3a9
    prev=[0x398], succ=[]
    =================================
    0x3a9: v3a9(0x0) = CONST 
    0x3ac: REVERT v3a9(0x0), v3a9(0x0)

    Begin block 0xba59
    prev=[0x398], succ=[0x12efc]
    =================================
    0xe0cc: ve0cc(0x12efc) = CONST 
    0xe0ec: JUMP ve0cc(0x12efc)

    Begin block 0x12efc
    prev=[0xba59], succ=[]
    =================================
    0x12efe: RETURNPRIVATE v297arg1

}

function 0x3b1(v3b1arg0) private {
    Begin block 0x3b1
    prev=[], succ=[0x3c4, 0x3c8]
    =================================
    0x3b2: v3b2(0x1) = CONST 
    0x3b4: v3b4 = SLOAD v3b2(0x1)
    0x3b5: v3b5(0x1) = CONST 
    0x3b7: v3b7(0xa0) = CONST 
    0x3b9: v3b9(0x2) = CONST 
    0x3bb: v3bb(0x10000000000000000000000000000000000000000) = EXP v3b9(0x2), v3b7(0xa0)
    0x3bc: v3bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3bb(0x10000000000000000000000000000000000000000), v3b5(0x1)
    0x3bd: v3bd = AND v3bc(0xffffffffffffffffffffffffffffffffffffffff), v3b4
    0x3be: v3be = ISZERO v3bd
    0x3bf: v3bf = ISZERO v3be
    0x3c0: v3c0(0x3c8) = CONST 
    0x3c3: JUMPI v3c0(0x3c8), v3bf

    Begin block 0x3c4
    prev=[0x3b1], succ=[]
    =================================
    0x3c4: v3c4(0x0) = CONST 
    0x3c7: REVERT v3c4(0x0), v3c4(0x0)

    Begin block 0x3c8
    prev=[0x3b1], succ=[0x3f9, 0x8c0x3b1]
    =================================
    0x3c9: v3c9(0x1) = CONST 
    0x3cb: v3cb = SLOAD v3c9(0x1)
    0x3cc: v3cc(0x1) = CONST 
    0x3ce: v3ce(0xa0) = CONST 
    0x3d0: v3d0(0x2) = CONST 
    0x3d2: v3d2(0x10000000000000000000000000000000000000000) = EXP v3d0(0x2), v3ce(0xa0)
    0x3d3: v3d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d2(0x10000000000000000000000000000000000000000), v3cc(0x1)
    0x3d6: v3d6 = AND v3d3(0xffffffffffffffffffffffffffffffffffffffff), v3cb
    0x3d8: v3d8 = ADDRESS 
    0x3d9: v3d9 = AND v3d8, v3d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3da: v3da = BALANCE v3d9
    0x3db: v3db(0x40) = CONST 
    0x3dd: v3dd = MLOAD v3db(0x40)
    0x3de: v3de(0x0) = CONST 
    0x3e0: v3e0(0x40) = CONST 
    0x3e2: v3e2 = MLOAD v3e0(0x40)
    0x3e5: v3e5 = SUB v3dd, v3e2
    0x3e9: v3e9(0x8796) = CONST 
    0x3ec: v3ec = GAS 
    0x3ed: v3ed = SUB v3ec, v3e9(0x8796)
    0x3ee: v3ee = CALL v3ed, v3d6, v3da, v3e2, v3e5, v3e2, v3de(0x0)
    0x3f3: v3f3 = ISZERO v3ee
    0x3f4: v3f4 = ISZERO v3f3
    0x3f5: v3f5(0x8c) = CONST 
    0x3f8: JUMPI v3f5(0x8c), v3f4

    Begin block 0x3f9
    prev=[0x3c8], succ=[]
    =================================
    0x3f9: v3f9(0x0) = CONST 
    0x3fc: REVERT v3f9(0x0), v3f9(0x0)

    Begin block 0x8c0x3b1
    prev=[0x3c8], succ=[0x8d0x3b1]
    =================================
    0x16200x3b1: v3b11620(0x8d) = CONST 
    0x16400x3b1: JUMP v3b11620(0x8d)

    Begin block 0x8d0x3b1
    prev=[0x8c0x3b1], succ=[]
    =================================
    0x8e0x3b1: RETURNPRIVATE v3b1arg0

}

function 0x400(v400arg0, v400arg1) private {
    Begin block 0x400
    prev=[], succ=[0x413, 0x417]
    =================================
    0x401: v401(0x1) = CONST 
    0x403: v403 = SLOAD v401(0x1)
    0x404: v404(0x1) = CONST 
    0x406: v406(0xa0) = CONST 
    0x408: v408(0x2) = CONST 
    0x40a: v40a(0x10000000000000000000000000000000000000000) = EXP v408(0x2), v406(0xa0)
    0x40b: v40b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40a(0x10000000000000000000000000000000000000000), v404(0x1)
    0x40c: v40c = AND v40b(0xffffffffffffffffffffffffffffffffffffffff), v403
    0x40d: v40d = ISZERO v40c
    0x40e: v40e = ISZERO v40d
    0x40f: v40f(0x417) = CONST 
    0x412: JUMPI v40f(0x417), v40e

    Begin block 0x413
    prev=[0x400], succ=[]
    =================================
    0x413: v413(0x0) = CONST 
    0x416: REVERT v413(0x0), v413(0x0)

    Begin block 0x417
    prev=[0x400], succ=[0x463, 0xe10c]
    =================================
    0x418: v418(0x1) = CONST 
    0x41a: v41a = SLOAD v418(0x1)
    0x41b: v41b(0x1) = CONST 
    0x41d: v41d(0xa0) = CONST 
    0x41f: v41f(0x2) = CONST 
    0x421: v421(0x10000000000000000000000000000000000000000) = EXP v41f(0x2), v41d(0xa0)
    0x422: v422(0xffffffffffffffffffffffffffffffffffffffff) = SUB v421(0x10000000000000000000000000000000000000000), v41b(0x1)
    0x425: v425 = AND v422(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x427: v427(0xe0) = CONST 
    0x429: v429(0x2) = CONST 
    0x42b: v42b(0x100000000000000000000000000000000000000000000000000000000) = EXP v429(0x2), v427(0xe0)
    0x42d: v42d = DIV v400arg0, v42b(0x100000000000000000000000000000000000000000000000000000000)
    0x42f: v42f = ADDRESS 
    0x430: v430 = AND v42f, v422(0xffffffffffffffffffffffffffffffffffffffff)
    0x431: v431 = BALANCE v430
    0x432: v432(0x40) = CONST 
    0x434: v434 = MLOAD v432(0x40)
    0x436: v436(0xffffffff) = CONST 
    0x43b: v43b = AND v436(0xffffffff), v42d
    0x43c: v43c(0xe0) = CONST 
    0x43e: v43e(0x2) = CONST 
    0x440: v440(0x100000000000000000000000000000000000000000000000000000000) = EXP v43e(0x2), v43c(0xe0)
    0x441: v441 = MUL v440(0x100000000000000000000000000000000000000000000000000000000), v43b
    0x443: MSTORE v434, v441
    0x444: v444(0x4) = CONST 
    0x446: v446 = ADD v444(0x4), v434
    0x447: v447(0x0) = CONST 
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44e: v44e = SUB v446, v44b
    0x452: v452(0x8796) = CONST 
    0x455: v455 = GAS 
    0x456: v456 = SUB v455, v452(0x8796)
    0x457: v457 = CALL v456, v425, v431, v44b, v44e, v44b, v447(0x0)
    0x45d: v45d = ISZERO v457
    0x45e: v45e = ISZERO v45d
    0x45f: v45f(0xe10c) = CONST 
    0x462: JUMPI v45f(0xe10c), v45e

    Begin block 0x463
    prev=[0x417], succ=[]
    =================================
    0x463: v463(0x0) = CONST 
    0x466: REVERT v463(0x0), v463(0x0)

    Begin block 0xe10c
    prev=[0x417], succ=[0x12eda]
    =================================
    0x1077f: v1077f(0x12eda) = CONST 
    0x1079f: JUMP v1077f(0x12eda)

    Begin block 0x12eda
    prev=[0xe10c], succ=[]
    =================================
    0x12edc: RETURNPRIVATE v400arg1

}

function 0x46b(v46barg0, v46barg1) private {
    Begin block 0x46b
    prev=[], succ=[0x482, 0x486]
    =================================
    0x46c: v46c(0x0) = CONST 
    0x46e: v46e = SLOAD v46c(0x0)
    0x46f: v46f = CALLER 
    0x470: v470(0x1) = CONST 
    0x472: v472(0xa0) = CONST 
    0x474: v474(0x2) = CONST 
    0x476: v476(0x10000000000000000000000000000000000000000) = EXP v474(0x2), v472(0xa0)
    0x477: v477(0xffffffffffffffffffffffffffffffffffffffff) = SUB v476(0x10000000000000000000000000000000000000000), v470(0x1)
    0x47a: v47a = AND v477(0xffffffffffffffffffffffffffffffffffffffff), v46f
    0x47c: v47c = AND v46e, v477(0xffffffffffffffffffffffffffffffffffffffff)
    0x47d: v47d = EQ v47c, v47a
    0x47e: v47e(0x486) = CONST 
    0x481: JUMPI v47e(0x486), v47d

    Begin block 0x482
    prev=[0x46b], succ=[]
    =================================
    0x482: v482(0x0) = CONST 
    0x485: REVERT v482(0x0), v482(0x0)

    Begin block 0x486
    prev=[0x46b], succ=[0x497, 0x49b]
    =================================
    0x487: v487(0x1) = CONST 
    0x489: v489(0xa0) = CONST 
    0x48b: v48b(0x2) = CONST 
    0x48d: v48d(0x10000000000000000000000000000000000000000) = EXP v48b(0x2), v489(0xa0)
    0x48e: v48e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48d(0x10000000000000000000000000000000000000000), v487(0x1)
    0x490: v490 = AND v46barg0, v48e(0xffffffffffffffffffffffffffffffffffffffff)
    0x491: v491 = ISZERO v490
    0x492: v492 = ISZERO v491
    0x493: v493(0x49b) = CONST 
    0x496: JUMPI v493(0x49b), v492

    Begin block 0x497
    prev=[0x486], succ=[]
    =================================
    0x497: v497(0x0) = CONST 
    0x49a: REVERT v497(0x0), v497(0x0)

    Begin block 0x49b
    prev=[0x486], succ=[0x4cf, 0x107bf]
    =================================
    0x49d: v49d(0x1) = CONST 
    0x49f: v49f(0xa0) = CONST 
    0x4a1: v4a1(0x2) = CONST 
    0x4a3: v4a3(0x10000000000000000000000000000000000000000) = EXP v4a1(0x2), v49f(0xa0)
    0x4a4: v4a4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4a3(0x10000000000000000000000000000000000000000), v49d(0x1)
    0x4a5: v4a5 = AND v4a4(0xffffffffffffffffffffffffffffffffffffffff), v46barg0
    0x4a6: v4a6 = ADDRESS 
    0x4a7: v4a7(0x1) = CONST 
    0x4a9: v4a9(0xa0) = CONST 
    0x4ab: v4ab(0x2) = CONST 
    0x4ad: v4ad(0x10000000000000000000000000000000000000000) = EXP v4ab(0x2), v4a9(0xa0)
    0x4ae: v4ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ad(0x10000000000000000000000000000000000000000), v4a7(0x1)
    0x4af: v4af = AND v4ae(0xffffffffffffffffffffffffffffffffffffffff), v4a6
    0x4b0: v4b0 = BALANCE v4af
    0x4b1: v4b1(0x40) = CONST 
    0x4b3: v4b3 = MLOAD v4b1(0x40)
    0x4b4: v4b4(0x0) = CONST 
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4bb: v4bb = SUB v4b3, v4b8
    0x4bf: v4bf(0x8796) = CONST 
    0x4c2: v4c2 = GAS 
    0x4c3: v4c3 = SUB v4c2, v4bf(0x8796)
    0x4c4: v4c4 = CALL v4c3, v4a5, v4b0, v4b8, v4bb, v4b8, v4b4(0x0)
    0x4c9: v4c9 = ISZERO v4c4
    0x4ca: v4ca = ISZERO v4c9
    0x4cb: v4cb(0x107bf) = CONST 
    0x4ce: JUMPI v4cb(0x107bf), v4ca

    Begin block 0x4cf
    prev=[0x49b], succ=[]
    =================================
    0x4cf: v4cf(0x0) = CONST 
    0x4d2: REVERT v4cf(0x0), v4cf(0x0)

    Begin block 0x107bf
    prev=[0x49b], succ=[0x12f1e]
    =================================
    0x12e32: v12e32(0x12f1e) = CONST 
    0x12e52: JUMP v12e32(0x12f1e)

    Begin block 0x12f1e
    prev=[0x107bf], succ=[]
    =================================
    0x12f20: RETURNPRIVATE v46barg1

}

function 0x4e6(v4e6arg0) private {
    Begin block 0x4e6
    prev=[], succ=[0x4fd, 0x501]
    =================================
    0x4e7: v4e7(0x0) = CONST 
    0x4e9: v4e9 = SLOAD v4e7(0x0)
    0x4ea: v4ea = CALLER 
    0x4eb: v4eb(0x1) = CONST 
    0x4ed: v4ed(0xa0) = CONST 
    0x4ef: v4ef(0x2) = CONST 
    0x4f1: v4f1(0x10000000000000000000000000000000000000000) = EXP v4ef(0x2), v4ed(0xa0)
    0x4f2: v4f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f1(0x10000000000000000000000000000000000000000), v4eb(0x1)
    0x4f5: v4f5 = AND v4f2(0xffffffffffffffffffffffffffffffffffffffff), v4ea
    0x4f7: v4f7 = AND v4e9, v4f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4f8: v4f8 = EQ v4f7, v4f5
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4e6], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4e6], succ=[0x536, 0x8c0x4e6]
    =================================
    0x502: v502(0x0) = CONST 
    0x504: v504 = SLOAD v502(0x0)
    0x505: v505(0x1) = CONST 
    0x507: v507(0xa0) = CONST 
    0x509: v509(0x2) = CONST 
    0x50b: v50b(0x10000000000000000000000000000000000000000) = EXP v509(0x2), v507(0xa0)
    0x50c: v50c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50b(0x10000000000000000000000000000000000000000), v505(0x1)
    0x50f: v50f = AND v50c(0xffffffffffffffffffffffffffffffffffffffff), v504
    0x511: v511 = ADDRESS 
    0x512: v512 = AND v511, v50c(0xffffffffffffffffffffffffffffffffffffffff)
    0x513: v513 = BALANCE v512
    0x515: v515 = ISZERO v513
    0x516: v516(0x8fc) = CONST 
    0x519: v519 = MUL v516(0x8fc), v515
    0x51b: v51b(0x40) = CONST 
    0x51d: v51d = MLOAD v51b(0x40)
    0x51e: v51e(0x0) = CONST 
    0x520: v520(0x40) = CONST 
    0x522: v522 = MLOAD v520(0x40)
    0x525: v525 = SUB v51d, v522
    0x52a: v52a = CALL v519, v50f, v513, v522, v525, v522, v51e(0x0)
    0x530: v530 = ISZERO v52a
    0x531: v531 = ISZERO v530
    0x532: v532(0x8c) = CONST 
    0x535: JUMPI v532(0x8c), v531

    Begin block 0x536
    prev=[0x501], succ=[]
    =================================
    0x536: v536(0x0) = CONST 
    0x539: REVERT v536(0x0), v536(0x0)

    Begin block 0x8c0x4e6
    prev=[0x501], succ=[0x8d0x4e6]
    =================================
    0x16200x4e6: v4e61620(0x8d) = CONST 
    0x16400x4e6: JUMP v4e61620(0x8d)

    Begin block 0x8d0x4e6
    prev=[0x8c0x4e6], succ=[]
    =================================
    0x8e0x4e6: RETURNPRIVATE v4e6arg0

}

function 0x53d(v53darg0, v53darg1, v53darg2) private {
    Begin block 0x53d
    prev=[], succ=[0x554, 0x558]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x540: v540 = SLOAD v53e(0x0)
    0x541: v541 = CALLER 
    0x542: v542(0x1) = CONST 
    0x544: v544(0xa0) = CONST 
    0x546: v546(0x2) = CONST 
    0x548: v548(0x10000000000000000000000000000000000000000) = EXP v546(0x2), v544(0xa0)
    0x549: v549(0xffffffffffffffffffffffffffffffffffffffff) = SUB v548(0x10000000000000000000000000000000000000000), v542(0x1)
    0x54c: v54c = AND v549(0xffffffffffffffffffffffffffffffffffffffff), v541
    0x54e: v54e = AND v540, v549(0xffffffffffffffffffffffffffffffffffffffff)
    0x54f: v54f = EQ v54e, v54c
    0x550: v550(0x558) = CONST 
    0x553: JUMPI v550(0x558), v54f

    Begin block 0x554
    prev=[0x53d], succ=[]
    =================================
    0x554: v554(0x0) = CONST 
    0x557: REVERT v554(0x0), v554(0x0)

    Begin block 0x558
    prev=[0x53d], succ=[0x569, 0x56d]
    =================================
    0x559: v559(0x1) = CONST 
    0x55b: v55b(0xa0) = CONST 
    0x55d: v55d(0x2) = CONST 
    0x55f: v55f(0x10000000000000000000000000000000000000000) = EXP v55d(0x2), v55b(0xa0)
    0x560: v560(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55f(0x10000000000000000000000000000000000000000), v559(0x1)
    0x562: v562 = AND v53darg1, v560(0xffffffffffffffffffffffffffffffffffffffff)
    0x563: v563 = ISZERO v562
    0x564: v564 = ISZERO v563
    0x565: v565(0x56d) = CONST 
    0x568: JUMPI v565(0x56d), v564

    Begin block 0x569
    prev=[0x558], succ=[]
    =================================
    0x569: v569(0x0) = CONST 
    0x56c: REVERT v569(0x0), v569(0x0)

    Begin block 0x56d
    prev=[0x558], succ=[0x5bd, 0x12e72]
    =================================
    0x56f: v56f(0x1) = CONST 
    0x571: v571(0xa0) = CONST 
    0x573: v573(0x2) = CONST 
    0x575: v575(0x10000000000000000000000000000000000000000) = EXP v573(0x2), v571(0xa0)
    0x576: v576(0xffffffffffffffffffffffffffffffffffffffff) = SUB v575(0x10000000000000000000000000000000000000000), v56f(0x1)
    0x577: v577 = AND v576(0xffffffffffffffffffffffffffffffffffffffff), v53darg1
    0x578: v578 = ADDRESS 
    0x579: v579(0x1) = CONST 
    0x57b: v57b(0xa0) = CONST 
    0x57d: v57d(0x2) = CONST 
    0x57f: v57f(0x10000000000000000000000000000000000000000) = EXP v57d(0x2), v57b(0xa0)
    0x580: v580(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57f(0x10000000000000000000000000000000000000000), v579(0x1)
    0x581: v581 = AND v580(0xffffffffffffffffffffffffffffffffffffffff), v578
    0x582: v582 = BALANCE v581
    0x584: v584(0xe0) = CONST 
    0x586: v586(0x2) = CONST 
    0x588: v588(0x100000000000000000000000000000000000000000000000000000000) = EXP v586(0x2), v584(0xe0)
    0x58a: v58a = DIV v53darg0, v588(0x100000000000000000000000000000000000000000000000000000000)
    0x58c: v58c(0x40) = CONST 
    0x58e: v58e = MLOAD v58c(0x40)
    0x590: v590(0xffffffff) = CONST 
    0x595: v595 = AND v590(0xffffffff), v58a
    0x596: v596(0xe0) = CONST 
    0x598: v598(0x2) = CONST 
    0x59a: v59a(0x100000000000000000000000000000000000000000000000000000000) = EXP v598(0x2), v596(0xe0)
    0x59b: v59b = MUL v59a(0x100000000000000000000000000000000000000000000000000000000), v595
    0x59d: MSTORE v58e, v59b
    0x59e: v59e(0x4) = CONST 
    0x5a0: v5a0 = ADD v59e(0x4), v58e
    0x5a1: v5a1(0x0) = CONST 
    0x5a3: v5a3(0x40) = CONST 
    0x5a5: v5a5 = MLOAD v5a3(0x40)
    0x5a8: v5a8 = SUB v5a0, v5a5
    0x5ac: v5ac(0x8796) = CONST 
    0x5af: v5af = GAS 
    0x5b0: v5b0 = SUB v5af, v5ac(0x8796)
    0x5b1: v5b1 = CALL v5b0, v577, v582, v5a5, v5a8, v5a5, v5a1(0x0)
    0x5b7: v5b7 = ISZERO v5b1
    0x5b8: v5b8 = ISZERO v5b7
    0x5b9: v5b9(0x12e72) = CONST 
    0x5bc: JUMPI v5b9(0x12e72), v5b8

    Begin block 0x5bd
    prev=[0x56d], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x12e72
    prev=[0x56d], succ=[]
    =================================
    0x12e75: RETURNPRIVATE v53darg2

}

function 0x8c(v8carg0) private {
    Begin block 0x8c
    prev=[], succ=[0x8d0x8c]
    =================================
    0x1620: v1620(0x8d) = CONST 
    0x1640: JUMP v1620(0x8d)

    Begin block 0x8d0x8c
    prev=[0x8c], succ=[]
    =================================
    0x8e0x8c: RETURNPRIVATE v8carg0

}

function set_addresses(address,address)() public {
    Begin block 0x91
    prev=[], succ=[0x98, 0x9c]
    =================================
    0x92: v92 = CALLVALUE 
    0x93: v93 = ISZERO v92
    0x94: v94(0x9c) = CONST 
    0x97: JUMPI v94(0x9c), v93

    Begin block 0x98
    prev=[0x91], succ=[]
    =================================
    0x98: v98(0x0) = CONST 
    0x9b: REVERT v98(0x0), v98(0x0)

    Begin block 0x9c
    prev=[0x91], succ=[0xb8c1]
    =================================
    0x9d: v9d(0xb8c1) = CONST 
    0xa0: va0(0x1) = CONST 
    0xa2: va2(0xa0) = CONST 
    0xa4: va4(0x2) = CONST 
    0xa6: va6(0x10000000000000000000000000000000000000000) = EXP va4(0x2), va2(0xa0)
    0xa7: va7(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6(0x10000000000000000000000000000000000000000), va0(0x1)
    0xa8: va8(0x4) = CONST 
    0xaa: vaa = CALLDATALOAD va8(0x4)
    0xac: vac = AND va7(0xffffffffffffffffffffffffffffffffffffffff), vaa
    0xae: vae(0x24) = CONST 
    0xb0: vb0 = CALLDATALOAD vae(0x24)
    0xb1: vb1 = AND vb0, va7(0xffffffffffffffffffffffffffffffffffffffff)
    0xb2: vb2(0x22b) = CONST 
    0xb5: CALLPRIVATE vb2(0x22b), vb1, vac, v9d(0xb8c1)

    Begin block 0xb8c1
    prev=[0x9c], succ=[]
    =================================
    0xb8c2: STOP 

}

function sale()() public {
    Begin block 0xb8
    prev=[], succ=[0xbf, 0xc3]
    =================================
    0xb9: vb9 = CALLVALUE 
    0xba: vba = ISZERO vb9
    0xbb: vbb(0xc3) = CONST 
    0xbe: JUMPI vbb(0xc3), vba

    Begin block 0xbf
    prev=[0xb8], succ=[]
    =================================
    0xbf: vbf(0x0) = CONST 
    0xc2: REVERT vbf(0x0), vbf(0x0)

    Begin block 0xc3
    prev=[0xb8], succ=[0x288]
    =================================
    0xc4: vc4(0xb8e2) = CONST 
    0xc7: vc7(0x288) = CONST 
    0xca: JUMP vc7(0x288)

    Begin block 0x288
    prev=[0xc3], succ=[0xb8e2]
    =================================
    0x289: v289(0x1) = CONST 
    0x28b: v28b = SLOAD v289(0x1)
    0x28c: v28c(0x1) = CONST 
    0x28e: v28e(0xa0) = CONST 
    0x290: v290(0x2) = CONST 
    0x292: v292(0x10000000000000000000000000000000000000000) = EXP v290(0x2), v28e(0xa0)
    0x293: v293(0xffffffffffffffffffffffffffffffffffffffff) = SUB v292(0x10000000000000000000000000000000000000000), v28c(0x1)
    0x294: v294 = AND v293(0xffffffffffffffffffffffffffffffffffffffff), v28b
    0x296: JUMP vc4(0xb8e2)

    Begin block 0xb8e2
    prev=[0x288], succ=[]
    =================================
    0xb8e3: vb8e3(0x40) = CONST 
    0xb8e5: vb8e5 = MLOAD vb8e3(0x40)
    0xb8e6: vb8e6(0x1) = CONST 
    0xb8e8: vb8e8(0xa0) = CONST 
    0xb8ea: vb8ea(0x2) = CONST 
    0xb8ec: vb8ec(0x10000000000000000000000000000000000000000) = EXP vb8ea(0x2), vb8e8(0xa0)
    0xb8ed: vb8ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb8ec(0x10000000000000000000000000000000000000000), vb8e6(0x1)
    0xb8f0: vb8f0 = AND v294, vb8ed(0xffffffffffffffffffffffffffffffffffffffff)
    0xb8f2: MSTORE vb8e5, vb8f0
    0xb8f3: vb8f3(0x20) = CONST 
    0xb8f5: vb8f5 = ADD vb8f3(0x20), vb8e5
    0xb8f6: vb8f6(0x40) = CONST 
    0xb8f8: vb8f8 = MLOAD vb8f6(0x40)
    0xb8fb: vb8fb = SUB vb8f5, vb8f8
    0xb8fd: RETURN vb8f8, vb8fb

}

function withdrawToken(address)() public {
    Begin block 0xe7
    prev=[], succ=[0xee, 0xf2]
    =================================
    0xe8: ve8 = CALLVALUE 
    0xe9: ve9 = ISZERO ve8
    0xea: vea(0xf2) = CONST 
    0xed: JUMPI vea(0xf2), ve9

    Begin block 0xee
    prev=[0xe7], succ=[]
    =================================
    0xee: vee(0x0) = CONST 
    0xf1: REVERT vee(0x0), vee(0x0)

    Begin block 0xf2
    prev=[0xe7], succ=[0xb91d]
    =================================
    0xf3: vf3(0xb91d) = CONST 
    0xf6: vf6(0x1) = CONST 
    0xf8: vf8(0xa0) = CONST 
    0xfa: vfa(0x2) = CONST 
    0xfc: vfc(0x10000000000000000000000000000000000000000) = EXP vfa(0x2), vf8(0xa0)
    0xfd: vfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc(0x10000000000000000000000000000000000000000), vf6(0x1)
    0xfe: vfe(0x4) = CONST 
    0x100: v100 = CALLDATALOAD vfe(0x4)
    0x101: v101 = AND v100, vfd(0xffffffffffffffffffffffffffffffffffffffff)
    0x102: v102(0x297) = CONST 
    0x105: CALLPRIVATE v102(0x297), v101, vf3(0xb91d)

    Begin block 0xb91d
    prev=[0xf2], succ=[]
    =================================
    0xb91e: STOP 

}

