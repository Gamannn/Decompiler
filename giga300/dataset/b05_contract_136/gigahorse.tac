// ---- Gigahorse recovered facts ----
// Contract: b05_contract_136
// Public functions (3):
//   atBlock(address)  [0x8aac1362]
//   fallback()  [0x00000000]
//   invested(address)  [0x66b3f6bf]
// Storage (7 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xbf7c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xa17c: va17c(0xbf7c) = CONST 
    0xa19c: JUMPI va17c(0xbf7c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xc97c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x66b3f6bf) = CONST 
    0x3b: v3b = EQ v34, v35(0x66b3f6bf)
    0xab7c: vab7c(0xc97c) = CONST 
    0xab9c: JUMPI vab7c(0xc97c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0xbf7c, 0xd37c]
    =================================
    0x41: v41(0x8aac1362) = CONST 
    0x46: v46 = EQ v41(0x8aac1362), v34
    0xb57c: vb57c(0xd37c) = CONST 
    0xb59c: JUMPI vb57c(0xd37c), v46

    Begin block 0xbf7c
    prev=[0x0, 0x40], succ=[]
    =================================
    0xbf9c: vbf9c(0x4b) = CONST 
    0xbfbc: CALLPRIVATE vbf9c(0x4b)

    Begin block 0xd37c
    prev=[0x40], succ=[]
    =================================
    0xd39c: vd39c(0x15b) = CONST 
    0xd3bc: CALLPRIVATE vd39c(0x15b)

    Begin block 0xc97c
    prev=[0xd], succ=[]
    =================================
    0xc99c: vc99c(0x128) = CONST 
    0xc9bc: CALLPRIVATE vc99c(0x128)

}

function invested(address)() public {
    Begin block 0x128
    prev=[], succ=[0x130, 0x134]
    =================================
    0x129: v129 = CALLVALUE 
    0x12b: v12b = ISZERO v129
    0x12c: v12c(0x134) = CONST 
    0x12f: JUMPI v12c(0x134), v12b

    Begin block 0x130
    prev=[0x128], succ=[]
    =================================
    0x130: v130(0x0) = CONST 
    0x133: REVERT v130(0x0), v130(0x0)

    Begin block 0x134
    prev=[0x128], succ=[0x418]
    =================================
    0x136: v136(0x4e50) = CONST 
    0x139: v139(0x1) = CONST 
    0x13b: v13b(0xa0) = CONST 
    0x13d: v13d(0x2) = CONST 
    0x13f: v13f(0x10000000000000000000000000000000000000000) = EXP v13d(0x2), v13b(0xa0)
    0x140: v140(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13f(0x10000000000000000000000000000000000000000), v139(0x1)
    0x141: v141(0x4) = CONST 
    0x143: v143 = CALLDATALOAD v141(0x4)
    0x144: v144 = AND v143, v140(0xffffffffffffffffffffffffffffffffffffffff)
    0x145: v145(0x418) = CONST 
    0x148: JUMP v145(0x418)

    Begin block 0x418
    prev=[0x134], succ=[0x4e50]
    =================================
    0x419: v419(0x0) = CONST 
    0x41b: v41b(0x20) = CONST 
    0x41f: MSTORE v41b(0x20), v419(0x0)
    0x422: MSTORE v419(0x0), v144
    0x423: v423(0x40) = CONST 
    0x426: v426 = SHA3 v419(0x0), v423(0x40)
    0x427: v427 = SLOAD v426
    0x429: JUMP v136(0x4e50)

    Begin block 0x4e50
    prev=[0x418], succ=[]
    =================================
    0x4e51: v4e51(0x40) = CONST 
    0x4e54: v4e54 = MLOAD v4e51(0x40)
    0x4e57: MSTORE v4e54, v427
    0x4e58: v4e58 = MLOAD v4e51(0x40)
    0x4e5c: v4e5c = SUB v4e54, v4e58
    0x4e5d: v4e5d(0x20) = CONST 
    0x4e5f: v4e5f = ADD v4e5d(0x20), v4e5c
    0x4e61: RETURN v4e58, v4e5f

}

function atBlock(address)() public {
    Begin block 0x15b
    prev=[], succ=[0x163, 0x167]
    =================================
    0x15c: v15c = CALLVALUE 
    0x15e: v15e = ISZERO v15c
    0x15f: v15f(0x167) = CONST 
    0x162: JUMPI v15f(0x167), v15e

    Begin block 0x163
    prev=[0x15b], succ=[]
    =================================
    0x163: v163(0x0) = CONST 
    0x166: REVERT v163(0x0), v163(0x0)

    Begin block 0x167
    prev=[0x15b], succ=[0x42a]
    =================================
    0x169: v169(0x4e81) = CONST 
    0x16c: v16c(0x1) = CONST 
    0x16e: v16e(0xa0) = CONST 
    0x170: v170(0x2) = CONST 
    0x172: v172(0x10000000000000000000000000000000000000000) = EXP v170(0x2), v16e(0xa0)
    0x173: v173(0xffffffffffffffffffffffffffffffffffffffff) = SUB v172(0x10000000000000000000000000000000000000000), v16c(0x1)
    0x174: v174(0x4) = CONST 
    0x176: v176 = CALLDATALOAD v174(0x4)
    0x177: v177 = AND v176, v173(0xffffffffffffffffffffffffffffffffffffffff)
    0x178: v178(0x42a) = CONST 
    0x17b: JUMP v178(0x42a)

    Begin block 0x42a
    prev=[0x167], succ=[0x4e81]
    =================================
    0x42b: v42b(0x1) = CONST 
    0x42d: v42d(0x20) = CONST 
    0x42f: MSTORE v42d(0x20), v42b(0x1)
    0x430: v430(0x0) = CONST 
    0x434: MSTORE v430(0x0), v177
    0x435: v435(0x40) = CONST 
    0x438: v438 = SHA3 v430(0x0), v435(0x40)
    0x439: v439 = SLOAD v438
    0x43b: JUMP v169(0x4e81)

    Begin block 0x4e81
    prev=[0x42a], succ=[]
    =================================
    0x4e82: v4e82(0x40) = CONST 
    0x4e85: v4e85 = MLOAD v4e82(0x40)
    0x4e88: MSTORE v4e85, v439
    0x4e89: v4e89 = MLOAD v4e82(0x40)
    0x4e8d: v4e8d = SUB v4e85, v4e89
    0x4e8e: v4e8e(0x20) = CONST 
    0x4e90: v4e90 = ADD v4e8e(0x20), v4e8d
    0x4e92: RETURN v4e89, v4e90

}

function 0x17c(v17carg0, v17carg1) private {
    Begin block 0x17c
    prev=[], succ=[0x190, 0x197]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x17f: v17f(0x21e19e0c9bab2400000) = CONST 
    0x18b: v18b = LT v17carg0, v17f(0x21e19e0c9bab2400000)
    0x18c: v18c(0x197) = CONST 
    0x18f: JUMPI v18c(0x197), v18b

    Begin block 0x190
    prev=[0x17c], succ=[0x4eb2]
    =================================
    0x191: v191(0x32) = CONST 
    0x193: v193(0x4eb2) = CONST 
    0x196: JUMP v193(0x4eb2)

    Begin block 0x4eb2
    prev=[0x190], succ=[]
    =================================
    0x4eb6: RETURNPRIVATE v17carg1, v191(0x32)

    Begin block 0x197
    prev=[0x17c], succ=[0x1a9, 0x1b0]
    =================================
    0x198: v198(0x17b7883c06916600000) = CONST 
    0x1a4: v1a4 = LT v17carg0, v198(0x17b7883c06916600000)
    0x1a5: v1a5(0x1b0) = CONST 
    0x1a8: JUMPI v1a5(0x1b0), v1a4

    Begin block 0x1a9
    prev=[0x197], succ=[0x4ed6]
    =================================
    0x1aa: v1aa(0x2f) = CONST 
    0x1ac: v1ac(0x4ed6) = CONST 
    0x1af: JUMP v1ac(0x4ed6)

    Begin block 0x4ed6
    prev=[0x1a9], succ=[]
    =================================
    0x4eda: RETURNPRIVATE v17carg1, v1aa(0x2f)

    Begin block 0x1b0
    prev=[0x197], succ=[0x1c2, 0x1c9]
    =================================
    0x1b1: v1b1(0x10f0cf064dd59200000) = CONST 
    0x1bd: v1bd = LT v17carg0, v1b1(0x10f0cf064dd59200000)
    0x1be: v1be(0x1c9) = CONST 
    0x1c1: JUMPI v1be(0x1c9), v1bd

    Begin block 0x1c2
    prev=[0x1b0], succ=[0x4efa]
    =================================
    0x1c3: v1c3(0x2d) = CONST 
    0x1c5: v1c5(0x4efa) = CONST 
    0x1c8: JUMP v1c5(0x4efa)

    Begin block 0x4efa
    prev=[0x1c2], succ=[]
    =================================
    0x4efe: RETURNPRIVATE v17carg1, v1c3(0x2d)

    Begin block 0x1c9
    prev=[0x1b0], succ=[0x1da, 0x1e1]
    =================================
    0x1ca: v1ca(0xa2a15d09519be00000) = CONST 
    0x1d5: v1d5 = LT v17carg0, v1ca(0xa2a15d09519be00000)
    0x1d6: v1d6(0x1e1) = CONST 
    0x1d9: JUMPI v1d6(0x1e1), v1d5

    Begin block 0x1da
    prev=[0x1c9], succ=[0x4f1e]
    =================================
    0x1db: v1db(0x2a) = CONST 
    0x1dd: v1dd(0x4f1e) = CONST 
    0x1e0: JUMP v1dd(0x4f1e)

    Begin block 0x4f1e
    prev=[0x1da], succ=[]
    =================================
    0x4f22: RETURNPRIVATE v17carg1, v1db(0x2a)

    Begin block 0x1e1
    prev=[0x1c9], succ=[0x1f2, 0x1f9]
    =================================
    0x1e2: v1e2(0x3635c9adc5dea00000) = CONST 
    0x1ed: v1ed = LT v17carg0, v1e2(0x3635c9adc5dea00000)
    0x1ee: v1ee(0x1f9) = CONST 
    0x1f1: JUMPI v1ee(0x1f9), v1ed

    Begin block 0x1f2
    prev=[0x1e1], succ=[0x4f42]
    =================================
    0x1f3: v1f3(0x28) = CONST 
    0x1f5: v1f5(0x4f42) = CONST 
    0x1f8: JUMP v1f5(0x4f42)

    Begin block 0x4f42
    prev=[0x1f2], succ=[]
    =================================
    0x4f46: RETURNPRIVATE v17carg1, v1f3(0x28)

    Begin block 0x1f9
    prev=[0x1e1], succ=[0x20a, 0x211]
    =================================
    0x1fa: v1fa(0x1b1ae4d6e2ef500000) = CONST 
    0x205: v205 = LT v17carg0, v1fa(0x1b1ae4d6e2ef500000)
    0x206: v206(0x211) = CONST 
    0x209: JUMPI v206(0x211), v205

    Begin block 0x20a
    prev=[0x1f9], succ=[0x4f66]
    =================================
    0x20b: v20b(0x23) = CONST 
    0x20d: v20d(0x4f66) = CONST 
    0x210: JUMP v20d(0x4f66)

    Begin block 0x4f66
    prev=[0x20a], succ=[]
    =================================
    0x4f6a: RETURNPRIVATE v17carg1, v20b(0x23)

    Begin block 0x211
    prev=[0x1f9], succ=[0x222, 0x229]
    =================================
    0x212: v212(0xad78ebc5ac6200000) = CONST 
    0x21d: v21d = LT v17carg0, v212(0xad78ebc5ac6200000)
    0x21e: v21e(0x229) = CONST 
    0x221: JUMPI v21e(0x229), v21d

    Begin block 0x222
    prev=[0x211], succ=[0x4f8a]
    =================================
    0x223: v223(0x1e) = CONST 
    0x225: v225(0x4f8a) = CONST 
    0x228: JUMP v225(0x4f8a)

    Begin block 0x4f8a
    prev=[0x222], succ=[]
    =================================
    0x4f8e: RETURNPRIVATE v17carg1, v223(0x1e)

    Begin block 0x229
    prev=[0x211], succ=[0x23a, 0x241]
    =================================
    0x22a: v22a(0x56bc75e2d63100000) = CONST 
    0x235: v235 = LT v17carg0, v22a(0x56bc75e2d63100000)
    0x236: v236(0x241) = CONST 
    0x239: JUMPI v236(0x241), v235

    Begin block 0x23a
    prev=[0x229], succ=[0x4fae]
    =================================
    0x23b: v23b(0x1b) = CONST 
    0x23d: v23d(0x4fae) = CONST 
    0x240: JUMP v23d(0x4fae)

    Begin block 0x4fae
    prev=[0x23a], succ=[]
    =================================
    0x4fb2: RETURNPRIVATE v17carg1, v23b(0x1b)

    Begin block 0x241
    prev=[0x229], succ=[0x501a]
    =================================
    0x243: v243(0x19) = CONST 
    0x12f8: v12f8(0x501a) = CONST 
    0x1318: JUMP v12f8(0x501a)

    Begin block 0x501a
    prev=[0x241], succ=[]
    =================================
    0x501e: RETURNPRIVATE v17carg1, v243(0x19)

}

function 0x24a(v24aarg0, v24aarg1) private {
    Begin block 0x24a
    prev=[], succ=[0x285, 0x28e]
    =================================
    0x24b: v24b(0x2) = CONST 
    0x24d: v24d = SLOAD v24b(0x2)
    0x24e: v24e(0x3) = CONST 
    0x250: v250 = SLOAD v24e(0x3)
    0x251: v251(0x40) = CONST 
    0x253: v253 = MLOAD v251(0x40)
    0x254: v254(0x1) = CONST 
    0x256: v256(0xa0) = CONST 
    0x258: v258(0x2) = CONST 
    0x25a: v25a(0x10000000000000000000000000000000000000000) = EXP v258(0x2), v256(0xa0)
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25a(0x10000000000000000000000000000000000000000), v254(0x1)
    0x25e: v25e = AND v24d, v25b(0xffffffffffffffffffffffffffffffffffffffff)
    0x260: v260(0x64) = CONST 
    0x264: v264 = MUL v24aarg0, v250
    0x268: v268 = DIV v264, v260(0x64)
    0x26a: v26a = ISZERO v268
    0x26b: v26b(0x8fc) = CONST 
    0x26e: v26e = MUL v26b(0x8fc), v26a
    0x270: v270(0x0) = CONST 
    0x278: v278 = CALL v26e, v25e, v268, v253, v270(0x0), v253, v270(0x0)
    0x27e: v27e = ISZERO v278
    0x280: v280 = ISZERO v27e
    0x281: v281(0x28e) = CONST 
    0x284: JUMPI v281(0x28e), v280

    Begin block 0x285
    prev=[0x24a], succ=[]
    =================================
    0x285: v285 = RETURNDATASIZE 
    0x286: v286(0x0) = CONST 
    0x289: RETURNDATACOPY v286(0x0), v286(0x0), v285
    0x28a: v28a = RETURNDATASIZE 
    0x28b: v28b(0x0) = CONST 
    0x28d: REVERT v28b(0x0), v28a

    Begin block 0x28e
    prev=[0x24a], succ=[]
    =================================
    0x291: RETURNPRIVATE v24aarg1

}

function 0x292(v292arg0, v292arg1, v292arg2) private {
    Begin block 0x292
    prev=[], succ=[0x29b, 0x3cd]
    =================================
    0x293: v293(0x0) = CONST 
    0x295: v295 = CALLDATASIZE 
    0x296: v296 = ISZERO v295
    0x297: v297(0x3cd) = CONST 
    0x29a: JUMPI v297(0x3cd), v296

    Begin block 0x29b
    prev=[0x292], succ=[0x43c]
    =================================
    0x29b: v29b(0x2d4) = CONST 
    0x29e: v29e(0x0) = CONST 
    0x2a0: v2a0 = CALLDATASIZE 
    0x2a3: v2a3(0x1f) = CONST 
    0x2a5: v2a5 = ADD v2a3(0x1f), v2a0
    0x2a6: v2a6(0x20) = CONST 
    0x2aa: v2aa = DIV v2a5, v2a6(0x20)
    0x2ab: v2ab = MUL v2aa, v2a6(0x20)
    0x2ac: v2ac(0x20) = CONST 
    0x2ae: v2ae = ADD v2ac(0x20), v2ab
    0x2af: v2af(0x40) = CONST 
    0x2b1: v2b1 = MLOAD v2af(0x40)
    0x2b4: v2b4 = ADD v2b1, v2ae
    0x2b5: v2b5(0x40) = CONST 
    0x2b7: MSTORE v2b5(0x40), v2b4
    0x2bf: MSTORE v2b1, v2a0
    0x2c0: v2c0(0x20) = CONST 
    0x2c2: v2c2 = ADD v2c0(0x20), v2b1
    0x2c8: CALLDATACOPY v2c2, v29e(0x0), v2a0
    0x2ca: v2ca(0x43c) = CONST 
    0x2d3: JUMP v2ca(0x43c)

    Begin block 0x43c
    prev=[0x29b], succ=[0x2d4]
    =================================
    0x43d: v43d(0x14) = CONST 
    0x43f: v43f = ADD v43d(0x14), v2b1
    0x440: v440 = MLOAD v43f
    0x442: JUMP v29b(0x2d4)

    Begin block 0x2d4
    prev=[0x43c], succ=[0x2ea, 0x382]
    =================================
    0x2d7: v2d7(0x1) = CONST 
    0x2d9: v2d9(0xa0) = CONST 
    0x2db: v2db(0x2) = CONST 
    0x2dd: v2dd(0x10000000000000000000000000000000000000000) = EXP v2db(0x2), v2d9(0xa0)
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2dd(0x10000000000000000000000000000000000000000), v2d7(0x1)
    0x2e1: v2e1 = AND v440, v2de(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e4: v2e4 = AND v292arg0, v2de(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e5: v2e5 = EQ v2e4, v2e1
    0x2e6: v2e6(0x382) = CONST 
    0x2e9: JUMPI v2e6(0x382), v2e5

    Begin block 0x2ea
    prev=[0x2d4], succ=[0x305, 0x306]
    =================================
    0x2eb: v2eb(0x1) = CONST 
    0x2ed: v2ed(0xa0) = CONST 
    0x2ef: v2ef(0x2) = CONST 
    0x2f1: v2f1(0x10000000000000000000000000000000000000000) = EXP v2ef(0x2), v2ed(0xa0)
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f1(0x10000000000000000000000000000000000000000), v2eb(0x1)
    0x2f3: v2f3 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v292arg0
    0x2f4: v2f4(0x8fc) = CONST 
    0x2f7: v2f7(0x64) = CONST 
    0x2f9: v2f9(0x6) = CONST 
    0x2fb: v2fb = SLOAD v2f9(0x6)
    0x2fd: v2fd = MUL v292arg1, v2fb
    0x2ff: v2ff(0x0) = ISZERO v2f7(0x64)
    0x300: v300(0x1) = ISZERO v2ff(0x0)
    0x301: v301(0x306) = CONST 
    0x304: JUMPI v301(0x306), v300(0x1)

    Begin block 0x305
    prev=[0x2ea], succ=[]
    =================================
    0x305: THROW 

    Begin block 0x306
    prev=[0x2ea], succ=[0x329, 0x332]
    =================================
    0x307: v307 = DIV v2fd, v2f7(0x64)
    0x30a: v30a = ISZERO v307
    0x30b: v30b = MUL v30a, v2f4(0x8fc)
    0x30d: v30d(0x40) = CONST 
    0x30f: v30f = MLOAD v30d(0x40)
    0x310: v310(0x0) = CONST 
    0x312: v312(0x40) = CONST 
    0x314: v314 = MLOAD v312(0x40)
    0x317: v317 = SUB v30f, v314
    0x31c: v31c = CALL v30b, v2f3, v307, v314, v317, v314, v310(0x0)
    0x322: v322 = ISZERO v31c
    0x324: v324 = ISZERO v322
    0x325: v325(0x332) = CONST 
    0x328: JUMPI v325(0x332), v324

    Begin block 0x329
    prev=[0x306], succ=[]
    =================================
    0x329: v329 = RETURNDATASIZE 
    0x32a: v32a(0x0) = CONST 
    0x32d: RETURNDATACOPY v32a(0x0), v32a(0x0), v329
    0x32e: v32e = RETURNDATASIZE 
    0x32f: v32f(0x0) = CONST 
    0x331: REVERT v32f(0x0), v32e

    Begin block 0x332
    prev=[0x306], succ=[0x34f, 0x350]
    =================================
    0x335: v335(0x1) = CONST 
    0x337: v337(0xa0) = CONST 
    0x339: v339(0x2) = CONST 
    0x33b: v33b(0x10000000000000000000000000000000000000000) = EXP v339(0x2), v337(0xa0)
    0x33c: v33c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33b(0x10000000000000000000000000000000000000000), v335(0x1)
    0x33d: v33d = AND v33c(0xffffffffffffffffffffffffffffffffffffffff), v440
    0x33e: v33e(0x8fc) = CONST 
    0x341: v341(0x64) = CONST 
    0x343: v343(0x5) = CONST 
    0x345: v345 = SLOAD v343(0x5)
    0x347: v347 = MUL v292arg1, v345
    0x349: v349(0x0) = ISZERO v341(0x64)
    0x34a: v34a(0x1) = ISZERO v349(0x0)
    0x34b: v34b(0x350) = CONST 
    0x34e: JUMPI v34b(0x350), v34a(0x1)

    Begin block 0x34f
    prev=[0x332], succ=[]
    =================================
    0x34f: THROW 

    Begin block 0x350
    prev=[0x332], succ=[0x373, 0x37c]
    =================================
    0x351: v351 = DIV v347, v341(0x64)
    0x354: v354 = ISZERO v351
    0x355: v355 = MUL v354, v33e(0x8fc)
    0x357: v357(0x40) = CONST 
    0x359: v359 = MLOAD v357(0x40)
    0x35a: v35a(0x0) = CONST 
    0x35c: v35c(0x40) = CONST 
    0x35e: v35e = MLOAD v35c(0x40)
    0x361: v361 = SUB v359, v35e
    0x366: v366 = CALL v355, v33d, v351, v35e, v361, v35e, v35a(0x0)
    0x36c: v36c = ISZERO v366
    0x36e: v36e = ISZERO v36c
    0x36f: v36f(0x37c) = CONST 
    0x372: JUMPI v36f(0x37c), v36e

    Begin block 0x373
    prev=[0x350], succ=[]
    =================================
    0x373: v373 = RETURNDATASIZE 
    0x374: v374(0x0) = CONST 
    0x377: RETURNDATACOPY v374(0x0), v374(0x0), v373
    0x378: v378 = RETURNDATASIZE 
    0x379: v379(0x0) = CONST 
    0x37b: REVERT v379(0x0), v378

    Begin block 0x37c
    prev=[0x350], succ=[0x4fd2]
    =================================
    0x37e: v37e(0x4fd2) = CONST 
    0x381: JUMP v37e(0x4fd2)

    Begin block 0x4fd2
    prev=[0x37c], succ=[0x5086]
    =================================
    0x4fd3: v4fd3(0x5086) = CONST 
    0x4fd6: JUMP v4fd3(0x5086)

    Begin block 0x5086
    prev=[0x4fd2], succ=[]
    =================================
    0x508a: RETURNPRIVATE v292arg2

    Begin block 0x382
    prev=[0x2d4], succ=[0x3bd, 0x3c6]
    =================================
    0x383: v383(0x4) = CONST 
    0x385: v385 = SLOAD v383(0x4)
    0x386: v386(0x5) = CONST 
    0x388: v388 = SLOAD v386(0x5)
    0x389: v389(0x40) = CONST 
    0x38b: v38b = MLOAD v389(0x40)
    0x38c: v38c(0x1) = CONST 
    0x38e: v38e(0xa0) = CONST 
    0x390: v390(0x2) = CONST 
    0x392: v392(0x10000000000000000000000000000000000000000) = EXP v390(0x2), v38e(0xa0)
    0x393: v393(0xffffffffffffffffffffffffffffffffffffffff) = SUB v392(0x10000000000000000000000000000000000000000), v38c(0x1)
    0x396: v396 = AND v385, v393(0xffffffffffffffffffffffffffffffffffffffff)
    0x398: v398(0x64) = CONST 
    0x39c: v39c = MUL v292arg1, v388
    0x3a0: v3a0 = DIV v39c, v398(0x64)
    0x3a2: v3a2 = ISZERO v3a0
    0x3a3: v3a3(0x8fc) = CONST 
    0x3a6: v3a6 = MUL v3a3(0x8fc), v3a2
    0x3a8: v3a8(0x0) = CONST 
    0x3b0: v3b0 = CALL v3a6, v396, v3a0, v38b, v3a8(0x0), v38b, v3a8(0x0)
    0x3b6: v3b6 = ISZERO v3b0
    0x3b8: v3b8 = ISZERO v3b6
    0x3b9: v3b9(0x3c6) = CONST 
    0x3bc: JUMPI v3b9(0x3c6), v3b8

    Begin block 0x3bd
    prev=[0x382], succ=[]
    =================================
    0x3bd: v3bd = RETURNDATASIZE 
    0x3be: v3be(0x0) = CONST 
    0x3c1: RETURNDATACOPY v3be(0x0), v3be(0x0), v3bd
    0x3c2: v3c2 = RETURNDATASIZE 
    0x3c3: v3c3(0x0) = CONST 
    0x3c5: REVERT v3c3(0x0), v3c2

    Begin block 0x3c6
    prev=[0x382], succ=[0x503e]
    =================================
    0x1cf8: v1cf8(0x503e) = CONST 
    0x1d18: JUMP v1cf8(0x503e)

    Begin block 0x503e
    prev=[0x3c6], succ=[0x50aa]
    =================================
    0x503f: v503f(0x50aa) = CONST 
    0x5042: JUMP v503f(0x50aa)

    Begin block 0x50aa
    prev=[0x503e], succ=[]
    =================================
    0x50ae: RETURNPRIVATE v292arg2

    Begin block 0x3cd
    prev=[0x292], succ=[0x408, 0x411]
    =================================
    0x3ce: v3ce(0x4) = CONST 
    0x3d0: v3d0 = SLOAD v3ce(0x4)
    0x3d1: v3d1(0x5) = CONST 
    0x3d3: v3d3 = SLOAD v3d1(0x5)
    0x3d4: v3d4(0x40) = CONST 
    0x3d6: v3d6 = MLOAD v3d4(0x40)
    0x3d7: v3d7(0x1) = CONST 
    0x3d9: v3d9(0xa0) = CONST 
    0x3db: v3db(0x2) = CONST 
    0x3dd: v3dd(0x10000000000000000000000000000000000000000) = EXP v3db(0x2), v3d9(0xa0)
    0x3de: v3de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3dd(0x10000000000000000000000000000000000000000), v3d7(0x1)
    0x3e1: v3e1 = AND v3d0, v3de(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e3: v3e3(0x64) = CONST 
    0x3e7: v3e7 = MUL v292arg1, v3d3
    0x3eb: v3eb = DIV v3e7, v3e3(0x64)
    0x3ed: v3ed = ISZERO v3eb
    0x3ee: v3ee(0x8fc) = CONST 
    0x3f1: v3f1 = MUL v3ee(0x8fc), v3ed
    0x3f3: v3f3(0x0) = CONST 
    0x3fb: v3fb = CALL v3f1, v3e1, v3eb, v3d6, v3f3(0x0), v3d6, v3f3(0x0)
    0x401: v401 = ISZERO v3fb
    0x403: v403 = ISZERO v401
    0x404: v404(0x411) = CONST 
    0x407: JUMPI v404(0x411), v403

    Begin block 0x408
    prev=[0x3cd], succ=[]
    =================================
    0x408: v408 = RETURNDATASIZE 
    0x409: v409(0x0) = CONST 
    0x40c: RETURNDATACOPY v409(0x0), v409(0x0), v408
    0x40d: v40d = RETURNDATASIZE 
    0x40e: v40e(0x0) = CONST 
    0x410: REVERT v40e(0x0), v40d

    Begin block 0x411
    prev=[0x3cd], succ=[0x5062]
    =================================
    0x26f8: v26f8(0x5062) = CONST 
    0x2718: JUMP v26f8(0x5062)

    Begin block 0x5062
    prev=[0x411], succ=[]
    =================================
    0x5066: RETURNPRIVATE v292arg2

}

function fallback()() public {
    Begin block 0x4b
    prev=[], succ=[0x65, 0xe6]
    =================================
    0x4c: v4c = CALLER 
    0x4d: v4d(0x0) = CONST 
    0x51: MSTORE v4d(0x0), v4c
    0x52: v52(0x20) = CONST 
    0x56: MSTORE v52(0x20), v4d(0x0)
    0x57: v57(0x40) = CONST 
    0x5a: v5a = SHA3 v4d(0x0), v57(0x40)
    0x5b: v5b = SLOAD v5a
    0x60: v60 = ISZERO v5b
    0x61: v61(0xe6) = CONST 
    0x64: JUMPI v61(0xe6), v60

    Begin block 0x65
    prev=[0x4b], succ=[0x8a]
    =================================
    0x65: v65 = CALLER 
    0x66: v66(0x0) = CONST 
    0x6a: MSTORE v66(0x0), v65
    0x6b: v6b(0x1) = CONST 
    0x6d: v6d(0x20) = CONST 
    0x6f: MSTORE v6d(0x20), v6b(0x1)
    0x70: v70(0x40) = CONST 
    0x73: v73 = SHA3 v66(0x0), v70(0x40)
    0x74: v74 = SLOAD v73
    0x75: v75 = ADDRESS 
    0x76: v76 = BALANCE v75
    0x79: v79(0x17d4) = CONST 
    0x7d: v7d = NUMBER 
    0x7e: v7e = SUB v7d, v74
    0x7f: v7f(0x3e8) = CONST 
    0x82: v82(0x8a) = CONST 
    0x86: v86(0x17c) = CONST 
    0x89: v89_0 = CALLPRIVATE v86(0x17c), v76, v82(0x8a)

    Begin block 0x8a
    prev=[0x65], succ=[0xa3, 0xa4]
    =================================
    0x8b: v8b = CALLER 
    0x8c: v8c(0x0) = CONST 
    0x90: MSTORE v8c(0x0), v8b
    0x91: v91(0x20) = CONST 
    0x95: MSTORE v91(0x20), v8c(0x0)
    0x96: v96(0x40) = CONST 
    0x99: v99 = SHA3 v8c(0x0), v96(0x40)
    0x9a: v9a = SLOAD v99
    0x9b: v9b = MUL v9a, v89_0
    0x9d: v9d = ISZERO v7f(0x3e8)
    0x9e: v9e = ISZERO v9d
    0x9f: v9f(0xa4) = CONST 
    0xa2: JUMPI v9f(0xa4), v9e

    Begin block 0xa3
    prev=[0x8a], succ=[]
    =================================
    0xa3: THROW 

    Begin block 0xa4
    prev=[0x8a], succ=[0xae, 0xaf]
    =================================
    0xa5: va5 = DIV v9b, v7f(0x3e8)
    0xa6: va6 = MUL va5, v7e
    0xa8: va8 = ISZERO v79(0x17d4)
    0xa9: va9 = ISZERO va8
    0xaa: vaa(0xaf) = CONST 
    0xad: JUMPI vaa(0xaf), va9

    Begin block 0xae
    prev=[0xa4], succ=[]
    =================================
    0xae: THROW 

    Begin block 0xaf
    prev=[0xa4], succ=[0xdb, 0xe4]
    =================================
    0xb0: vb0(0x40) = CONST 
    0xb2: vb2 = MLOAD vb0(0x40)
    0xb5: vb5 = DIV va6, v79(0x17d4)
    0xb8: vb8 = CALLER 
    0xbe: vbe = ISZERO vb5
    0xbf: vbf(0x8fc) = CONST 
    0xc2: vc2 = MUL vbf(0x8fc), vbe
    0xc6: vc6(0x0) = CONST 
    0xce: vce = CALL vc2, vb8, vb5, vb2, vc6(0x0), vb2, vc6(0x0)
    0xd4: vd4 = ISZERO vce
    0xd6: vd6 = ISZERO vd4
    0xd7: vd7(0xe4) = CONST 
    0xda: JUMPI vd7(0xe4), vd6

    Begin block 0xdb
    prev=[0xaf], succ=[]
    =================================
    0xdb: vdb = RETURNDATASIZE 
    0xdc: vdc(0x0) = CONST 
    0xdf: RETURNDATACOPY vdc(0x0), vdc(0x0), vdb
    0xe0: ve0 = RETURNDATASIZE 
    0xe1: ve1(0x0) = CONST 
    0xe3: REVERT ve1(0x0), ve0

    Begin block 0xe4
    prev=[0xaf], succ=[0xe6]
    =================================
    0x8f8: v8f8(0xe6) = CONST 
    0x918: JUMP v8f8(0xe6)

    Begin block 0xe6
    prev=[0x4b, 0xe4], succ=[0xf0, 0x102]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xe9: ve9 = CALLVALUE 
    0xea: vea = GT ve9, ve7(0x0)
    0xeb: veb = ISZERO vea
    0xec: vec(0x102) = CONST 
    0xef: JUMPI vec(0x102), veb

    Begin block 0xf0
    prev=[0xe6], succ=[0xf8]
    =================================
    0xf0: vf0(0xf8) = CONST 
    0xf3: vf3 = CALLVALUE 
    0xf4: vf4(0x24a) = CONST 
    0xf7: CALLPRIVATE vf4(0x24a), vf3, vf0(0xf8)

    Begin block 0xf8
    prev=[0xf0], succ=[0x102]
    =================================
    0xf9: vf9(0x102) = CONST 
    0xfc: vfc = CALLVALUE 
    0xfd: vfd = CALLER 
    0xfe: vfe(0x292) = CONST 
    0x101: CALLPRIVATE vfe(0x292), vfd, vfc, vf9(0x102)

    Begin block 0x102
    prev=[0xe6, 0xf8], succ=[]
    =================================
    0x105: v105 = CALLER 
    0x106: v106(0x0) = CONST 
    0x10a: MSTORE v106(0x0), v105
    0x10b: v10b(0x1) = CONST 
    0x10d: v10d(0x20) = CONST 
    0x111: MSTORE v10d(0x20), v10b(0x1)
    0x112: v112(0x40) = CONST 
    0x116: v116 = SHA3 v106(0x0), v112(0x40)
    0x117: v117 = NUMBER 
    0x119: SSTORE v116, v117
    0x11d: MSTORE v10d(0x20), v106(0x0)
    0x11f: v11f = SHA3 v106(0x0), v112(0x40)
    0x121: v121 = SLOAD v11f
    0x122: v122 = CALLVALUE 
    0x123: v123 = ADD v122, v121
    0x125: SSTORE v11f, v123
    0x127: STOP 

}

