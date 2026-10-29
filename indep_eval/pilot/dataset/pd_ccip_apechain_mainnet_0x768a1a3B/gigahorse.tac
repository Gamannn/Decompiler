// ---- Gigahorse recovered facts ----
// Contract: pd_ccip_apechain_mainnet_0x768a1a3B
// Public functions (7):
//   acceptOwnership()  [0x79ba5097]
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   setARM(address)  [0x458fec3b]
//   transferOwnership(address)  [0xf2fde38b]
//   typeAndVersion()  [0x181f5a77]
//   unknown_0x2e90aa21()  [0x2e90aa21]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// Access-guarded functions (1):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xc, 0x10]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5 = CALLVALUE 
    0x7: v7 = ISZERO v5
    0x8: v8(0x10) = CONST 
    0xb: JUMPI v8(0x10), v7

    Begin block 0xc
    prev=[0x0], succ=[]
    =================================
    0xc: vc(0x0) = CONST 
    0xf: REVERT vc(0x0), vc(0x0)

    Begin block 0x10
    prev=[0x0], succ=[0x1a, 0x11d26]
    =================================
    0x12: v12(0x4) = CONST 
    0x14: v14 = CALLDATASIZE 
    0x15: v15 = LT v14, v12(0x4)
    0xd726: vd726(0x11d26) = CONST 
    0xd746: JUMPI vd726(0x11d26), v15

    Begin block 0x1a
    prev=[0x10], succ=[0x2b, 0x50]
    =================================
    0x1a: v1a(0x0) = CONST 
    0x1c: v1c = CALLDATALOAD v1a(0x0)
    0x1d: v1d(0xe0) = CONST 
    0x1f: v1f = SHR v1d(0xe0), v1c
    0x21: v21(0x79ba5097) = CONST 
    0x26: v26 = GT v21(0x79ba5097), v1f
    0x27: v27(0x50) = CONST 
    0x2a: JUMPI v27(0x50), v26

    Begin block 0x2b
    prev=[0x1a], succ=[0x36, 0x14526]
    =================================
    0x2c: v2c(0x79ba5097) = CONST 
    0x31: v31 = EQ v2c(0x79ba5097), v1f
    0xe126: ve126(0x14526) = CONST 
    0xe146: JUMPI ve126(0x14526), v31

    Begin block 0x36
    prev=[0x2b], succ=[0x41, 0x14f26]
    =================================
    0x37: v37(0x8da5cb5b) = CONST 
    0x3c: v3c = EQ v37(0x8da5cb5b), v1f
    0xeb26: veb26(0x14f26) = CONST 
    0xeb46: JUMPI veb26(0x14f26), v3c

    Begin block 0x41
    prev=[0x36], succ=[0x4c, 0x15926]
    =================================
    0x42: v42(0xf2fde38b) = CONST 
    0x47: v47 = EQ v42(0xf2fde38b), v1f
    0xf526: vf526(0x15926) = CONST 
    0xf546: JUMPI vf526(0x15926), v47

    Begin block 0x4c
    prev=[0x41], succ=[]
    =================================
    0x4c: v4c(0x72) = CONST 
    0x4f: JUMP v4c(0x72)

    Begin block 0x15926
    prev=[0x41], succ=[]
    =================================
    0x15946: v15946(0x187) = CONST 
    0x15966: CALLPRIVATE v15946(0x187)

    Begin block 0x14f26
    prev=[0x36], succ=[]
    =================================
    0x14f46: v14f46(0x169) = CONST 
    0x14f66: CALLPRIVATE v14f46(0x169)

    Begin block 0x14526
    prev=[0x2b], succ=[]
    =================================
    0x14546: v14546(0x161) = CONST 
    0x14566: CALLPRIVATE v14546(0x161)

    Begin block 0x50
    prev=[0x1a], succ=[0x5c, 0x12726]
    =================================
    0x52: v52(0x181f5a77) = CONST 
    0x57: v57 = EQ v52(0x181f5a77), v1f
    0xff26: vff26(0x12726) = CONST 
    0xff46: JUMPI vff26(0x12726), v57

    Begin block 0x5c
    prev=[0x50], succ=[0x67, 0x13126]
    =================================
    0x5d: v5d(0x2e90aa21) = CONST 
    0x62: v62 = EQ v5d(0x2e90aa21), v1f
    0x10926: v10926(0x13126) = CONST 
    0x10946: JUMPI v10926(0x13126), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x11d26, 0x13b26]
    =================================
    0x68: v68(0x458fec3b) = CONST 
    0x6d: v6d = EQ v68(0x458fec3b), v1f
    0x11326: v11326(0x13b26) = CONST 
    0x11346: JUMPI v11326(0x13b26), v6d

    Begin block 0x11d26
    prev=[0x10, 0x67], succ=[]
    =================================
    0x11d46: v11d46(0x72) = CONST 
    0x11d66: CALLPRIVATE v11d46(0x72)

    Begin block 0x13b26
    prev=[0x67], succ=[]
    =================================
    0x13b46: v13b46(0x14c) = CONST 
    0x13b66: CALLPRIVATE v13b46(0x14c)

    Begin block 0x13126
    prev=[0x5c], succ=[]
    =================================
    0x13146: v13146(0x10d) = CONST 
    0x13166: CALLPRIVATE v13146(0x10d)

    Begin block 0x12726
    prev=[0x50], succ=[]
    =================================
    0x12746: v12746(0xbb) = CONST 
    0x12766: CALLPRIVATE v12746(0xbb)

}

function 0x2e90aa21() public {
    Begin block 0x10d
    prev=[], succ=[0x1270x10d]
    =================================
    0x10e: v10e(0x2) = CONST 
    0x110: v110 = SLOAD v10e(0x2)
    0x111: v111(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126: v126 = AND v111(0xffffffffffffffffffffffffffffffffffffffff), v110
    0x2170: v2170(0x127) = CONST 
    0x2190: JUMP v2170(0x127)

    Begin block 0x1270x10d
    prev=[0x10d], succ=[0x1040x10d]
    =================================
    0x1280x10d: v10d128(0x40) = CONST 
    0x12a0x10d: v10d12a = MLOAD v10d128(0x40)
    0x12b0x10d: v10d12b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1420x10d: v10d142 = AND v126, v10d12b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1440x10d: MSTORE v10d12a, v10d142
    0x1450x10d: v10d145(0x20) = CONST 
    0x1470x10d: v10d147 = ADD v10d145(0x20), v10d12a
    0x1480x10d: v10d148(0x104) = CONST 
    0x14b0x10d: JUMP v10d148(0x104)

    Begin block 0x1040x10d
    prev=[0x1270x10d], succ=[]
    =================================
    0x1050x10d: v10d105(0x40) = CONST 
    0x1070x10d: v10d107 = MLOAD v10d105(0x40)
    0x10a0x10d: v10d10a = SUB v10d147, v10d107
    0x10c0x10d: RETURN v10d107, v10d10a

}

function setARM(address)() public {
    Begin block 0x14c
    prev=[], succ=[0x15a]
    =================================
    0x14d: v14d(0x6b40) = CONST 
    0x150: v150(0x15a) = CONST 
    0x153: v153 = CALLDATASIZE 
    0x154: v154(0x4) = CONST 
    0x156: v156(0x563) = CONST 
    0x159: v159_0 = CALLPRIVATE v156(0x563), v154(0x4), v153, v150(0x15a)

    Begin block 0x15a
    prev=[0x14c], succ=[0x19a]
    =================================
    0x15b: v15b(0x19a) = CONST 
    0x15e: JUMP v15b(0x19a)

    Begin block 0x19a
    prev=[0x15a], succ=[0x1a2]
    =================================
    0x19b: v19b(0x1a2) = CONST 
    0x19e: v19e(0x37e) = CONST 
    0x1a1: CALLPRIVATE v19e(0x37e), v19b(0x1a2)

    Begin block 0x1a2
    prev=[0x19a], succ=[0x1be, 0x1ef]
    =================================
    0x1a3: v1a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b9: v1b9 = AND v159_0, v1a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ba: v1ba(0x1ef) = CONST 
    0x1bd: JUMPI v1ba(0x1ef), v1b9

    Begin block 0x1be
    prev=[0x1a2], succ=[]
    =================================
    0x1be: v1be(0x40) = CONST 
    0x1c0: v1c0 = MLOAD v1be(0x40)
    0x1c1: v1c1(0x8579befe00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1e3: MSTORE v1c0, v1c1(0x8579befe00000000000000000000000000000000000000000000000000000000)
    0x1e4: v1e4(0x4) = CONST 
    0x1e6: v1e6 = ADD v1e4(0x4), v1c0
    0x1e7: v1e7(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e7(0x40)
    0x1ec: v1ec = SUB v1e6, v1e9
    0x1ee: REVERT v1e9, v1ec

    Begin block 0x1ef
    prev=[0x1a2], succ=[0x6b40]
    =================================
    0x1f0: v1f0(0x2) = CONST 
    0x1f3: v1f3 = SLOAD v1f0(0x2)
    0x1f4: v1f4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x215: v215 = AND v1f4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1f3
    0x216: v216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22c: v22c = AND v159_0, v216(0xffffffffffffffffffffffffffffffffffffffff)
    0x22f: v22f = OR v22c, v215
    0x232: SSTORE v1f0(0x2), v22f
    0x233: v233(0x40) = CONST 
    0x235: v235 = MLOAD v233(0x40)
    0x238: MSTORE v235, v22c
    0x239: v239(0xef31f568d741a833c6a9dc85a6e1c65e06fa772740d5dc94d1da21827a4e0cab) = CONST 
    0x25b: v25b(0x20) = CONST 
    0x25d: v25d = ADD v25b(0x20), v235
    0x25e: v25e(0x40) = CONST 
    0x260: v260 = MLOAD v25e(0x40)
    0x263: v263 = SUB v25d, v260
    0x265: LOG1 v260, v263, v239(0xef31f568d741a833c6a9dc85a6e1c65e06fa772740d5dc94d1da21827a4e0cab)
    0x267: JUMP v14d(0x6b40)

    Begin block 0x6b40
    prev=[0x1ef], succ=[]
    =================================
    0x6b41: STOP 

}

function acceptOwnership()() public {
    Begin block 0x161
    prev=[], succ=[0x268]
    =================================
    0x162: v162(0x6b61) = CONST 
    0x165: v165(0x268) = CONST 
    0x168: JUMP v165(0x268)

    Begin block 0x268
    prev=[0x161], succ=[0x288, 0x2ee]
    =================================
    0x269: v269(0x1) = CONST 
    0x26b: v26b = SLOAD v269(0x1)
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x281: v281 = AND v26c(0xffffffffffffffffffffffffffffffffffffffff), v26b
    0x282: v282 = CALLER 
    0x283: v283 = EQ v282, v281
    0x284: v284(0x2ee) = CONST 
    0x287: JUMPI v284(0x2ee), v283

    Begin block 0x288
    prev=[0x268], succ=[0x2e5]
    =================================
    0x288: v288(0x40) = CONST 
    0x28a: v28a = MLOAD v288(0x40)
    0x28b: v28b(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2ad: MSTORE v28a, v28b(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2ae: v2ae(0x20) = CONST 
    0x2b0: v2b0(0x4) = CONST 
    0x2b3: v2b3 = ADD v28a, v2b0(0x4)
    0x2b4: MSTORE v2b3, v2ae(0x20)
    0x2b5: v2b5(0x16) = CONST 
    0x2b7: v2b7(0x24) = CONST 
    0x2ba: v2ba = ADD v28a, v2b7(0x24)
    0x2bb: MSTORE v2ba, v2b5(0x16)
    0x2bc: v2bc(0x4d7573742062652070726f706f736564206f776e657200000000000000000000) = CONST 
    0x2dd: v2dd(0x44) = CONST 
    0x2e0: v2e0 = ADD v28a, v2dd(0x44)
    0x2e1: MSTORE v2e0, v2bc(0x4d7573742062652070726f706f736564206f776e657200000000000000000000)
    0x2e2: v2e2(0x64) = CONST 
    0x2e4: v2e4 = ADD v2e2(0x64), v28a
    0x2b70: v2b70(0x2e5) = CONST 
    0x2b90: JUMP v2b70(0x2e5)

    Begin block 0x2e5
    prev=[0x288], succ=[]
    =================================
    0x2e6: v2e6(0x40) = CONST 
    0x2e8: v2e8 = MLOAD v2e6(0x40)
    0x2eb: v2eb = SUB v2e4, v2e8
    0x2ed: REVERT v2e8, v2eb

    Begin block 0x2ee
    prev=[0x268], succ=[0x6b61]
    =================================
    0x2ef: v2ef(0x0) = CONST 
    0x2f2: v2f2 = SLOAD v2ef(0x0)
    0x2f3: v2f3 = CALLER 
    0x2f4: v2f4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x317: v317 = AND v2f2, v2f4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x319: v319 = OR v2f3, v317
    0x31b: SSTORE v2ef(0x0), v319
    0x31c: v31c(0x1) = CONST 
    0x31f: v31f = SLOAD v31c(0x1)
    0x322: v322 = AND v2f4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v31f
    0x324: SSTORE v31c(0x1), v322
    0x325: v325(0x40) = CONST 
    0x327: v327 = MLOAD v325(0x40)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33f: v33f = AND v2f2, v328(0xffffffffffffffffffffffffffffffffffffffff)
    0x345: v345(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x367: LOG3 v327, v2ef(0x0), v345(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v33f, v2f3
    0x369: JUMP v162(0x6b61)

    Begin block 0x6b61
    prev=[0x2ee], succ=[]
    =================================
    0x6b62: STOP 

}

function owner()() public {
    Begin block 0x169
    prev=[], succ=[0x1270x169]
    =================================
    0x16a: v16a(0x0) = CONST 
    0x16c: v16c = SLOAD v16a(0x0)
    0x16d: v16d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182: v182 = AND v16d(0xffffffffffffffffffffffffffffffffffffffff), v16c
    0x183: v183(0x127) = CONST 
    0x186: JUMP v183(0x127)

    Begin block 0x1270x169
    prev=[0x169], succ=[0x1040x169]
    =================================
    0x1280x169: v169128(0x40) = CONST 
    0x12a0x169: v16912a = MLOAD v169128(0x40)
    0x12b0x169: v16912b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1420x169: v169142 = AND v182, v16912b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1440x169: MSTORE v16912a, v169142
    0x1450x169: v169145(0x20) = CONST 
    0x1470x169: v169147 = ADD v169145(0x20), v16912a
    0x1480x169: v169148(0x104) = CONST 
    0x14b0x169: JUMP v169148(0x104)

    Begin block 0x1040x169
    prev=[0x1270x169], succ=[]
    =================================
    0x1050x169: v169105(0x40) = CONST 
    0x1070x169: v169107 = MLOAD v169105(0x40)
    0x10a0x169: v16910a = SUB v169147, v169107
    0x10c0x169: RETURN v169107, v16910a

}

function transferOwnership(address)() public {
    Begin block 0x187
    prev=[], succ=[0x195]
    =================================
    0x188: v188(0x6b82) = CONST 
    0x18b: v18b(0x195) = CONST 
    0x18e: v18e = CALLDATASIZE 
    0x18f: v18f(0x4) = CONST 
    0x191: v191(0x563) = CONST 
    0x194: v194_0 = CALLPRIVATE v191(0x563), v18f(0x4), v18e, v18b(0x195)

    Begin block 0x195
    prev=[0x187], succ=[0x6b82]
    =================================
    0x196: v196(0x36a) = CONST 
    0x199: CALLPRIVATE v196(0x36a), v194_0, v188(0x6b82)

    Begin block 0x6b82
    prev=[0x195], succ=[]
    =================================
    0x6b83: STOP 

}

function 0x36a(v36aarg0, v36aarg1) private {
    Begin block 0x36a
    prev=[], succ=[0x372]
    =================================
    0x36b: v36b(0x372) = CONST 
    0x36e: v36e(0x37e) = CONST 
    0x371: CALLPRIVATE v36e(0x37e), v36b(0x372)

    Begin block 0x372
    prev=[0x36a], succ=[0x401]
    =================================
    0x373: v373(0x37b) = CONST 
    0x377: v377(0x401) = CONST 
    0x37a: JUMP v377(0x401)

    Begin block 0x401
    prev=[0x372], succ=[0x41f, 0x480]
    =================================
    0x402: v402 = CALLER 
    0x403: v403(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x419: v419 = AND v36aarg0, v403(0xffffffffffffffffffffffffffffffffffffffff)
    0x41a: v41a = SUB v419, v402
    0x41b: v41b(0x480) = CONST 
    0x41e: JUMPI v41b(0x480), v41a

    Begin block 0x41f
    prev=[0x401], succ=[0xba0]
    =================================
    0x41f: v41f(0x40) = CONST 
    0x421: v421 = MLOAD v41f(0x40)
    0x422: v422(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x444: MSTORE v421, v422(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x445: v445(0x20) = CONST 
    0x447: v447(0x4) = CONST 
    0x44a: v44a = ADD v421, v447(0x4)
    0x44b: MSTORE v44a, v445(0x20)
    0x44c: v44c(0x17) = CONST 
    0x44e: v44e(0x24) = CONST 
    0x451: v451 = ADD v421, v44e(0x24)
    0x452: MSTORE v451, v44c(0x17)
    0x453: v453(0x43616e6e6f74207472616e7366657220746f2073656c66000000000000000000) = CONST 
    0x474: v474(0x44) = CONST 
    0x477: v477 = ADD v421, v474(0x44)
    0x478: MSTORE v477, v453(0x43616e6e6f74207472616e7366657220746f2073656c66000000000000000000)
    0x479: v479(0x64) = CONST 
    0x47b: v47b = ADD v479(0x64), v421
    0x47c: v47c(0xba0) = CONST 
    0x47f: JUMP v47c(0xba0)

    Begin block 0xba0
    prev=[0x41f], succ=[]
    =================================
    0xba1: vba1(0x40) = CONST 
    0xba3: vba3 = MLOAD vba1(0x40)
    0xba6: vba6 = SUB v47b, vba3
    0xba8: REVERT vba3, vba6

    Begin block 0x480
    prev=[0x401], succ=[0x37b]
    =================================
    0x481: v481(0x1) = CONST 
    0x484: v484 = SLOAD v481(0x1)
    0x485: v485(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = CONST 
    0x4a6: v4a6 = AND v485(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v484
    0x4a7: v4a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4be: v4be = AND v4a7(0xffffffffffffffffffffffffffffffffffffffff), v36aarg0
    0x4c1: v4c1 = OR v4be, v4a6
    0x4c4: SSTORE v481(0x1), v4c1
    0x4c5: v4c5(0x0) = CONST 
    0x4c8: v4c8 = SLOAD v4c5(0x0)
    0x4c9: v4c9(0x40) = CONST 
    0x4cb: v4cb = MLOAD v4c9(0x40)
    0x4ce: v4ce = AND v4a7(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x4d0: v4d0(0xed8889f560326eb138920d842192f0eb3dd22b4f139c87a2c57538e05bae1278) = CONST 
    0x4f3: LOG3 v4cb, v4c5(0x0), v4d0(0xed8889f560326eb138920d842192f0eb3dd22b4f139c87a2c57538e05bae1278), v4ce, v4be
    0x4f5: JUMP v373(0x37b)

    Begin block 0x37b
    prev=[0x480], succ=[]
    =================================
    0x37d: RETURNPRIVATE v36aarg1

}

function 0x37e(v37earg0) private {
    Begin block 0x37e
    prev=[], succ=[0x39e, 0x3ff]
    =================================
    0x37f: v37f(0x0) = CONST 
    0x381: v381 = SLOAD v37f(0x0)
    0x382: v382(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x397: v397 = AND v382(0xffffffffffffffffffffffffffffffffffffffff), v381
    0x398: v398 = CALLER 
    0x399: v399 = EQ v398, v397
    0x39a: v39a(0x3ff) = CONST 
    0x39d: JUMPI v39a(0x3ff), v399

    Begin block 0x39e
    prev=[0x37e], succ=[0xb78]
    =================================
    0x39e: v39e(0x40) = CONST 
    0x3a0: v3a0 = MLOAD v39e(0x40)
    0x3a1: v3a1(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3c3: MSTORE v3a0, v3a1(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3c4: v3c4(0x20) = CONST 
    0x3c6: v3c6(0x4) = CONST 
    0x3c9: v3c9 = ADD v3a0, v3c6(0x4)
    0x3ca: MSTORE v3c9, v3c4(0x20)
    0x3cb: v3cb(0x16) = CONST 
    0x3cd: v3cd(0x24) = CONST 
    0x3d0: v3d0 = ADD v3a0, v3cd(0x24)
    0x3d1: MSTORE v3d0, v3cb(0x16)
    0x3d2: v3d2(0x4f6e6c792063616c6c61626c65206279206f776e657200000000000000000000) = CONST 
    0x3f3: v3f3(0x44) = CONST 
    0x3f6: v3f6 = ADD v3a0, v3f3(0x44)
    0x3f7: MSTORE v3f6, v3d2(0x4f6e6c792063616c6c61626c65206279206f776e657200000000000000000000)
    0x3f8: v3f8(0x64) = CONST 
    0x3fa: v3fa = ADD v3f8(0x64), v3a0
    0x3fb: v3fb(0xb78) = CONST 
    0x3fe: JUMP v3fb(0xb78)

    Begin block 0xb78
    prev=[0x39e], succ=[]
    =================================
    0xb79: vb79(0x40) = CONST 
    0xb7b: vb7b = MLOAD vb79(0x40)
    0xb7e: vb7e = SUB v3fa, vb7b
    0xb80: REVERT vb7b, vb7e

    Begin block 0x3ff
    prev=[0x37e], succ=[]
    =================================
    0x400: RETURNPRIVATE v37earg0

}

function 0x563(v563arg0, v563arg1, v563arg2) private {
    Begin block 0x563
    prev=[], succ=[0x571, 0x575]
    =================================
    0x564: v564(0x0) = CONST 
    0x566: v566(0x20) = CONST 
    0x56a: v56a = SUB v563arg1, v563arg0
    0x56b: v56b = SLT v56a, v566(0x20)
    0x56c: v56c = ISZERO v56b
    0x56d: v56d(0x575) = CONST 
    0x570: JUMPI v56d(0x575), v56c

    Begin block 0x571
    prev=[0x563], succ=[]
    =================================
    0x571: v571(0x0) = CONST 
    0x574: REVERT v571(0x0), v571(0x0)

    Begin block 0x575
    prev=[0x563], succ=[0x595, 0x599]
    =================================
    0x577: v577 = CALLDATALOAD v563arg0
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58e: v58e = AND v577, v578(0xffffffffffffffffffffffffffffffffffffffff)
    0x590: v590 = EQ v577, v58e
    0x591: v591(0x599) = CONST 
    0x594: JUMPI v591(0x599), v590

    Begin block 0x595
    prev=[0x575], succ=[]
    =================================
    0x595: v595(0x0) = CONST 
    0x598: REVERT v595(0x0), v595(0x0)

    Begin block 0x599
    prev=[0x575], succ=[]
    =================================
    0x59f: RETURNPRIVATE v563arg2, v577

}

function fallback()() public {
    Begin block 0x72
    prev=[], succ=[0x92, 0x96]
    =================================
    0x73: v73(0x2) = CONST 
    0x75: v75 = SLOAD v73(0x2)
    0x76: v76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b: v8b = AND v76(0xffffffffffffffffffffffffffffffffffffffff), v75
    0x8d: v8d = EXTCODESIZE v8b
    0x8e: v8e(0x96) = CONST 
    0x91: JUMPI v8e(0x96), v8d

    Begin block 0x92
    prev=[0x72], succ=[]
    =================================
    0x92: v92(0x0) = CONST 
    0x95: REVERT v92(0x0), v92(0x0)

    Begin block 0x96
    prev=[0x72], succ=[0xb1, 0xb5]
    =================================
    0x97: v97 = CALLDATASIZE 
    0x98: v98(0x0) = CONST 
    0x9b: CALLDATACOPY v98(0x0), v98(0x0), v97
    0x9c: v9c(0x0) = CONST 
    0x9f: v9f = CALLDATASIZE 
    0xa0: va0(0x0) = CONST 
    0xa4: va4 = GAS 
    0xa5: va5 = CALL va4, v8b, va0(0x0), va0(0x0), v9f, v9c(0x0), v9c(0x0)
    0xa6: va6 = RETURNDATASIZE 
    0xa7: va7(0x0) = CONST 
    0xaa: RETURNDATACOPY va7(0x0), va7(0x0), va6
    0xac: vac = ISZERO va5
    0xad: vad(0xb5) = CONST 
    0xb0: JUMPI vad(0xb5), vac

    Begin block 0xb1
    prev=[0x96], succ=[]
    =================================
    0xb1: vb1 = RETURNDATASIZE 
    0xb2: vb2(0x0) = CONST 
    0xb4: RETURN vb2(0x0), vb1

    Begin block 0xb5
    prev=[0x96], succ=[]
    =================================
    0xb7: vb7 = RETURNDATASIZE 
    0xb8: vb8(0x0) = CONST 
    0xba: REVERT vb8(0x0), vb7

}

function typeAndVersion()() public {
    Begin block 0xbb
    prev=[], succ=[0xf7]
    =================================
    0xbc: vbc(0xf7) = CONST 
    0xbf: vbf(0x40) = CONST 
    0xc1: vc1 = MLOAD vbf(0x40)
    0xc3: vc3(0x40) = CONST 
    0xc5: vc5 = ADD vc3(0x40), vc1
    0xc6: vc6(0x40) = CONST 
    0xc8: MSTORE vc6(0x40), vc5
    0xca: vca(0xe) = CONST 
    0xcd: MSTORE vc1, vca(0xe)
    0xce: vce(0x20) = CONST 
    0xd0: vd0 = ADD vce(0x20), vc1
    0xd1: vd1(0x41524d50726f787920312e302e30000000000000000000000000000000000000) = CONST 
    0xf3: MSTORE vd0, vd1(0x41524d50726f787920312e302e30000000000000000000000000000000000000)
    0xf6: JUMP v1770(0xf7)
    0x1770: v1770(0xf7) = CONST 

    Begin block 0xf7
    prev=[0xbb], succ=[0x4f6]
    =================================
    0xf8: vf8(0x40) = CONST 
    0xfa: vfa = MLOAD vf8(0x40)
    0xfb: vfb(0x104) = CONST 
    0x100: v100(0x4f6) = CONST 
    0x103: JUMP v100(0x4f6)

    Begin block 0x4f6
    prev=[0xf7], succ=[0x508]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4f9: v4f9(0x20) = CONST 
    0x4fd: MSTORE vfa, v4f9(0x20)
    0x4ff: v4ff = MLOAD vc1
    0x501: v501(0x20) = CONST 
    0x504: v504 = ADD vfa, v501(0x20)
    0x505: MSTORE v504, v4ff
    0x506: v506(0x0) = CONST 
    0x3570: v3570(0x508) = CONST 
    0x3590: JUMP v3570(0x508)

    Begin block 0x508
    prev=[0x4f6, 0x511], succ=[0x511, 0x524]
    =================================
    0x508_0x0: v508_0 = PHI v506(0x0), v51f
    0x50b: v50b = LT v508_0, v4ff
    0x50c: v50c = ISZERO v50b
    0x50d: v50d(0x524) = CONST 
    0x510: JUMPI v50d(0x524), v50c

    Begin block 0x511
    prev=[0x508], succ=[0x508]
    =================================
    0x511_0x0: v511_0 = PHI v506(0x0), v51f
    0x513: v513 = ADD v511_0, vc1
    0x515: v515 = ADD v4f9(0x20), v513
    0x516: v516 = MLOAD v515
    0x519: v519 = ADD v511_0, vfa
    0x51a: v51a(0x40) = CONST 
    0x51c: v51c = ADD v51a(0x40), v519
    0x51d: MSTORE v51c, v516
    0x51f: v51f = ADD v4f9(0x20), v511_0
    0x520: v520(0x508) = CONST 
    0x523: JUMP v520(0x508)

    Begin block 0x524
    prev=[0x508], succ=[0x1040xbb]
    =================================
    0x526: v526(0x0) = CONST 
    0x528: v528(0x40) = CONST 
    0x52c: v52c = ADD vfa, v4ff
    0x52d: v52d = ADD v52c, v528(0x40)
    0x52e: MSTORE v52d, v526(0x0)
    0x52f: v52f(0x40) = CONST 
    0x531: v531(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0x552: v552(0x1f) = CONST 
    0x555: v555 = ADD v4ff, v552(0x1f)
    0x556: v556 = AND v555, v531(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x558: v558 = ADD vfa, v556
    0x559: v559 = ADD v558, v52f(0x40)
    0x562: JUMP vfb(0x104)

    Begin block 0x1040xbb
    prev=[0x524], succ=[]
    =================================
    0x1050xbb: vbb105(0x40) = CONST 
    0x1070xbb: vbb107 = MLOAD vbb105(0x40)
    0x10a0xbb: vbb10a = SUB v559, vbb107
    0x10c0xbb: RETURN vbb107, vbb10a

}

