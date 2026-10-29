// ---- Gigahorse recovered facts ----
// Contract: b05_contract_070
// Public functions (5):
//   fallback()  [0x00000000]
//   owner()  [0x8da5cb5b]
//   sendToMe()  [0xa501ab39]
//   sendTokensToMe(address,uint256)  [0xbaac4316]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (1 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
// Access-guarded functions (2):
//   sendTokensToMe(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3b7a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x97a: v97a(0x3b7a) = CONST 
    0x99a: JUMPI v97a(0x3b7a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x457a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x8da5cb5b) = CONST 
    0x3c: v3c = EQ v37(0x8da5cb5b), v35
    0x137a: v137a(0x457a) = CONST 
    0x139a: JUMPI v137a(0x457a), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x4f7a]
    =================================
    0x42: v42(0xa501ab39) = CONST 
    0x47: v47 = EQ v42(0xa501ab39), v35
    0x1d7a: v1d7a(0x4f7a) = CONST 
    0x1d9a: JUMPI v1d7a(0x4f7a), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x597a]
    =================================
    0x4d: v4d(0xbaac4316) = CONST 
    0x52: v52 = EQ v4d(0xbaac4316), v35
    0x277a: v277a(0x597a) = CONST 
    0x279a: JUMPI v277a(0x597a), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x637a, 0x3b7a]
    =================================
    0x58: v58(0xf2fde38b) = CONST 
    0x5d: v5d = EQ v58(0xf2fde38b), v35
    0x317a: v317a(0x637a) = CONST 
    0x319a: JUMPI v317a(0x637a), v5d

    Begin block 0x637a
    prev=[0x57], succ=[]
    =================================
    0x639a: v639a(0x110) = CONST 
    0x63ba: CALLPRIVATE v639a(0x110)

    Begin block 0x3b7a
    prev=[0x0, 0x57], succ=[]
    =================================
    0x3b9a: v3b9a(0x62) = CONST 
    0x3bba: CALLPRIVATE v3b9a(0x62)

    Begin block 0x597a
    prev=[0x4c], succ=[]
    =================================
    0x599a: v599a(0xce) = CONST 
    0x59ba: CALLPRIVATE v599a(0xce)

    Begin block 0x4f7a
    prev=[0x41], succ=[]
    =================================
    0x4f9a: v4f9a(0xb9) = CONST 
    0x4fba: CALLPRIVATE v4f9a(0xb9)

    Begin block 0x457a
    prev=[0xd], succ=[]
    =================================
    0x459a: v459a(0x64) = CONST 
    0x45ba: CALLPRIVATE v459a(0x64)

}

function transferOwnership(address)() public {
    Begin block 0x110
    prev=[], succ=[0x117, 0x11b]
    =================================
    0x111: v111 = CALLVALUE 
    0x112: v112 = ISZERO v111
    0x113: v113(0x11b) = CONST 
    0x116: JUMPI v113(0x11b), v112

    Begin block 0x117
    prev=[0x110], succ=[]
    =================================
    0x117: v117(0x0) = CONST 
    0x11a: REVERT v117(0x0), v117(0x0)

    Begin block 0x11b
    prev=[0x110], succ=[0x33b]
    =================================
    0x11c: v11c(0x147) = CONST 
    0x11f: v11f(0x4) = CONST 
    0x123: v123 = CALLDATALOAD v11f(0x4)
    0x124: v124(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139: v139 = AND v124(0xffffffffffffffffffffffffffffffffffffffff), v123
    0x13b: v13b(0x20) = CONST 
    0x13d: v13d(0x24) = ADD v13b(0x20), v11f(0x4)
    0x143: v143(0x33b) = CONST 
    0x146: JUMP v143(0x33b)

    Begin block 0x33b
    prev=[0x11b], succ=[0x392, 0x396]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x340: v340 = SLOAD v33c(0x0)
    0x342: v342(0x100) = CONST 
    0x345: v345(0x1) = EXP v342(0x100), v33c(0x0)
    0x347: v347 = DIV v340, v345(0x1)
    0x348: v348(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35d: v35d = AND v348(0xffffffffffffffffffffffffffffffffffffffff), v347
    0x35e: v35e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x373: v373 = AND v35e(0xffffffffffffffffffffffffffffffffffffffff), v35d
    0x374: v374 = CALLER 
    0x375: v375(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38a: v38a = AND v375(0xffffffffffffffffffffffffffffffffffffffff), v374
    0x38b: v38b = EQ v38a, v373
    0x38c: v38c = ISZERO v38b
    0x38d: v38d = ISZERO v38c
    0x38e: v38e(0x396) = CONST 
    0x391: JUMPI v38e(0x396), v38d

    Begin block 0x392
    prev=[0x33b], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x395: REVERT v392(0x0), v392(0x0)

    Begin block 0x396
    prev=[0x33b], succ=[0x3ce, 0x3d2]
    =================================
    0x397: v397(0x0) = CONST 
    0x399: v399(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ae: v3ae(0x0) = AND v399(0xffffffffffffffffffffffffffffffffffffffff), v397(0x0)
    0x3b0: v3b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c5: v3c5 = AND v3b0(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x3c6: v3c6 = EQ v3c5, v3ae(0x0)
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9 = ISZERO v3c8
    0x3ca: v3ca(0x3d2) = CONST 
    0x3cd: JUMPI v3ca(0x3d2), v3c9

    Begin block 0x3ce
    prev=[0x396], succ=[]
    =================================
    0x3ce: v3ce(0x0) = CONST 
    0x3d1: REVERT v3ce(0x0), v3ce(0x0)

    Begin block 0x3d2
    prev=[0x396], succ=[0x147]
    =================================
    0x3d4: v3d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e9: v3e9 = AND v3d4(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x3ea: v3ea(0x0) = CONST 
    0x3ee: v3ee = SLOAD v3ea(0x0)
    0x3f0: v3f0(0x100) = CONST 
    0x3f3: v3f3(0x1) = EXP v3f0(0x100), v3ea(0x0)
    0x3f5: v3f5 = DIV v3ee, v3f3(0x1)
    0x3f6: v3f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40b: v40b = AND v3f6(0xffffffffffffffffffffffffffffffffffffffff), v3f5
    0x40c: v40c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x421: v421 = AND v40c(0xffffffffffffffffffffffffffffffffffffffff), v40b
    0x422: v422(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x443: v443(0x40) = CONST 
    0x445: v445 = MLOAD v443(0x40)
    0x446: v446(0x40) = CONST 
    0x448: v448 = MLOAD v446(0x40)
    0x44b: v44b = SUB v445, v448
    0x44d: LOG3 v448, v44b, v422(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v421, v3e9
    0x44f: v44f(0x0) = CONST 
    0x452: v452(0x100) = CONST 
    0x455: v455(0x1) = EXP v452(0x100), v44f(0x0)
    0x457: v457 = SLOAD v44f(0x0)
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x46e: v46e(0xffffffffffffffffffffffffffffffffffffffff) = MUL v459(0xffffffffffffffffffffffffffffffffffffffff), v455(0x1)
    0x46f: v46f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v46e(0xffffffffffffffffffffffffffffffffffffffff)
    0x470: v470 = AND v46f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v457
    0x473: v473(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x488: v488 = AND v473(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x489: v489 = MUL v488, v455(0x1)
    0x48a: v48a = OR v489, v470
    0x48c: SSTORE v44f(0x0), v48a
    0x48f: JUMP v11c(0x147)

    Begin block 0x147
    prev=[0x3d2], succ=[]
    =================================
    0x148: STOP 

}

function 0x16e(v16earg0) private {
    Begin block 0x16e
    prev=[], succ=[0x1c5, 0x1c9]
    =================================
    0x16f: v16f(0x0) = CONST 
    0x173: v173 = SLOAD v16f(0x0)
    0x175: v175(0x100) = CONST 
    0x178: v178(0x1) = EXP v175(0x100), v16f(0x0)
    0x17a: v17a = DIV v173, v178(0x1)
    0x17b: v17b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x190: v190 = AND v17b(0xffffffffffffffffffffffffffffffffffffffff), v17a
    0x191: v191(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a6: v1a6 = AND v191(0xffffffffffffffffffffffffffffffffffffffff), v190
    0x1a7: v1a7 = CALLER 
    0x1a8: v1a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bd: v1bd = AND v1a8(0xffffffffffffffffffffffffffffffffffffffff), v1a7
    0x1be: v1be = EQ v1bd, v1a6
    0x1bf: v1bf = ISZERO v1be
    0x1c0: v1c0 = ISZERO v1bf
    0x1c1: v1c1(0x1c9) = CONST 
    0x1c4: JUMPI v1c1(0x1c9), v1c0

    Begin block 0x1c5
    prev=[0x16e], succ=[]
    =================================
    0x1c5: v1c5(0x0) = CONST 
    0x1c8: REVERT v1c5(0x0), v1c5(0x0)

    Begin block 0x1c9
    prev=[0x16e], succ=[0x21c, 0x220]
    =================================
    0x1ca: v1ca = CALLER 
    0x1cb: v1cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e0: v1e0 = AND v1cb(0xffffffffffffffffffffffffffffffffffffffff), v1ca
    0x1e1: v1e1(0x8fc) = CONST 
    0x1e4: v1e4 = ADDRESS 
    0x1e5: v1e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fa: v1fa = AND v1e5(0xffffffffffffffffffffffffffffffffffffffff), v1e4
    0x1fb: v1fb = BALANCE v1fa
    0x1fe: v1fe = ISZERO v1fb
    0x1ff: v1ff = MUL v1fe, v1e1(0x8fc)
    0x201: v201(0x40) = CONST 
    0x203: v203 = MLOAD v201(0x40)
    0x204: v204(0x0) = CONST 
    0x206: v206(0x40) = CONST 
    0x208: v208 = MLOAD v206(0x40)
    0x20b: v20b = SUB v203, v208
    0x210: v210 = CALL v1ff, v1e0, v1fb, v208, v20b, v208, v204(0x0)
    0x216: v216 = ISZERO v210
    0x217: v217 = ISZERO v216
    0x218: v218(0x220) = CONST 
    0x21b: JUMPI v218(0x220), v217

    Begin block 0x21c
    prev=[0x1c9], succ=[]
    =================================
    0x21c: v21c(0x0) = CONST 
    0x21f: REVERT v21c(0x0), v21c(0x0)

    Begin block 0x220
    prev=[0x1c9], succ=[]
    =================================
    0x221: RETURNPRIVATE v16earg0

}

function fallback()() public {
    Begin block 0x62
    prev=[], succ=[]
    =================================
    0x63: STOP 

}

function owner()() public {
    Begin block 0x64
    prev=[], succ=[0x6b, 0x6f]
    =================================
    0x65: v65 = CALLVALUE 
    0x66: v66 = ISZERO v65
    0x67: v67(0x6f) = CONST 
    0x6a: JUMPI v67(0x6f), v66

    Begin block 0x6b
    prev=[0x64], succ=[]
    =================================
    0x6b: v6b(0x0) = CONST 
    0x6e: REVERT v6b(0x0), v6b(0x0)

    Begin block 0x6f
    prev=[0x64], succ=[0x149]
    =================================
    0x70: v70(0x77) = CONST 
    0x73: v73(0x149) = CONST 
    0x76: JUMP v73(0x149)

    Begin block 0x149
    prev=[0x6f], succ=[0x77]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14e: v14e = SLOAD v14a(0x0)
    0x150: v150(0x100) = CONST 
    0x153: v153(0x1) = EXP v150(0x100), v14a(0x0)
    0x155: v155 = DIV v14e, v153(0x1)
    0x156: v156(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b: v16b = AND v156(0xffffffffffffffffffffffffffffffffffffffff), v155
    0x16d: JUMP v70(0x77)

    Begin block 0x77
    prev=[0x149], succ=[]
    =================================
    0x78: v78(0x40) = CONST 
    0x7a: v7a = MLOAD v78(0x40)
    0x7d: v7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92: v92 = AND v7d(0xffffffffffffffffffffffffffffffffffffffff), v16b
    0x93: v93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8: va8 = AND v93(0xffffffffffffffffffffffffffffffffffffffff), v92
    0xaa: MSTORE v7a, va8
    0xab: vab(0x20) = CONST 
    0xad: vad = ADD vab(0x20), v7a
    0xb1: vb1(0x40) = CONST 
    0xb3: vb3 = MLOAD vb1(0x40)
    0xb6: vb6 = SUB vad, vb3
    0xb8: RETURN vb3, vb6

}

function sendToMe()() public {
    Begin block 0xb9
    prev=[], succ=[0xc0, 0xc4]
    =================================
    0xba: vba = CALLVALUE 
    0xbb: vbb = ISZERO vba
    0xbc: vbc(0xc4) = CONST 
    0xbf: JUMPI vbc(0xc4), vbb

    Begin block 0xc0
    prev=[0xb9], succ=[]
    =================================
    0xc0: vc0(0x0) = CONST 
    0xc3: REVERT vc0(0x0), vc0(0x0)

    Begin block 0xc4
    prev=[0xb9], succ=[0xcc]
    =================================
    0xc5: vc5(0xcc) = CONST 
    0xc8: vc8(0x16e) = CONST 
    0xcb: CALLPRIVATE vc8(0x16e), vc5(0xcc)

    Begin block 0xcc
    prev=[0xc4], succ=[]
    =================================
    0xcd: STOP 

}

function sendTokensToMe(address,uint256)() public {
    Begin block 0xce
    prev=[], succ=[0xd5, 0xd9]
    =================================
    0xcf: vcf = CALLVALUE 
    0xd0: vd0 = ISZERO vcf
    0xd1: vd1(0xd9) = CONST 
    0xd4: JUMPI vd1(0xd9), vd0

    Begin block 0xd5
    prev=[0xce], succ=[]
    =================================
    0xd5: vd5(0x0) = CONST 
    0xd8: REVERT vd5(0x0), vd5(0x0)

    Begin block 0xd9
    prev=[0xce], succ=[0x222]
    =================================
    0xda: vda(0x10e) = CONST 
    0xdd: vdd(0x4) = CONST 
    0xe1: ve1 = CALLDATALOAD vdd(0x4)
    0xe2: ve2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7: vf7 = AND ve2(0xffffffffffffffffffffffffffffffffffffffff), ve1
    0xf9: vf9(0x20) = CONST 
    0xfb: vfb(0x24) = ADD vf9(0x20), vdd(0x4)
    0x100: v100 = CALLDATALOAD vfb(0x24)
    0x102: v102(0x20) = CONST 
    0x104: v104(0x44) = ADD v102(0x20), vfb(0x24)
    0x10a: v10a(0x222) = CONST 
    0x10d: JUMP v10a(0x222)

    Begin block 0x222
    prev=[0xd9], succ=[0x279, 0x27d]
    =================================
    0x223: v223(0x0) = CONST 
    0x227: v227 = SLOAD v223(0x0)
    0x229: v229(0x100) = CONST 
    0x22c: v22c(0x1) = EXP v229(0x100), v223(0x0)
    0x22e: v22e = DIV v227, v22c(0x1)
    0x22f: v22f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x244: v244 = AND v22f(0xffffffffffffffffffffffffffffffffffffffff), v22e
    0x245: v245(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25a: v25a = AND v245(0xffffffffffffffffffffffffffffffffffffffff), v244
    0x25b: v25b = CALLER 
    0x25c: v25c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x271: v271 = AND v25c(0xffffffffffffffffffffffffffffffffffffffff), v25b
    0x272: v272 = EQ v271, v25a
    0x273: v273 = ISZERO v272
    0x274: v274 = ISZERO v273
    0x275: v275(0x27d) = CONST 
    0x278: JUMPI v275(0x27d), v274

    Begin block 0x279
    prev=[0x222], succ=[]
    =================================
    0x279: v279(0x0) = CONST 
    0x27c: REVERT v279(0x0), v279(0x0)

    Begin block 0x27d
    prev=[0x222], succ=[0x31b, 0x31f]
    =================================
    0x27f: v27f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x294: v294 = AND v27f(0xffffffffffffffffffffffffffffffffffffffff), vf7
    0x295: v295(0xa9059cbb) = CONST 
    0x29a: v29a = CALLER 
    0x29c: v29c(0x40) = CONST 
    0x29e: v29e = MLOAD v29c(0x40)
    0x2a0: v2a0(0xffffffff) = CONST 
    0x2a5: v2a5(0xa9059cbb) = AND v2a0(0xffffffff), v295(0xa9059cbb)
    0x2a6: v2a6(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2c4: v2c4(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v2a6(0x100000000000000000000000000000000000000000000000000000000), v2a5(0xa9059cbb)
    0x2c6: MSTORE v29e, v2c4(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x2c7: v2c7(0x4) = CONST 
    0x2c9: v2c9 = ADD v2c7(0x4), v29e
    0x2cc: v2cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e1: v2e1 = AND v2cc(0xffffffffffffffffffffffffffffffffffffffff), v29a
    0x2e2: v2e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f7: v2f7 = AND v2e2(0xffffffffffffffffffffffffffffffffffffffff), v2e1
    0x2f9: MSTORE v2c9, v2f7
    0x2fa: v2fa(0x20) = CONST 
    0x2fc: v2fc = ADD v2fa(0x20), v2c9
    0x2ff: MSTORE v2fc, v100
    0x300: v300(0x20) = CONST 
    0x302: v302 = ADD v300(0x20), v2fc
    0x307: v307(0x20) = CONST 
    0x309: v309(0x40) = CONST 
    0x30b: v30b = MLOAD v309(0x40)
    0x30e: v30e = SUB v302, v30b
    0x310: v310(0x0) = CONST 
    0x314: v314 = EXTCODESIZE v294
    0x315: v315 = ISZERO v314
    0x316: v316 = ISZERO v315
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x27d], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x27d], succ=[0x328, 0x32c]
    =================================
    0x320: v320 = GAS 
    0x321: v321 = CALL v320, v294, v310(0x0), v30b, v30e, v30b, v307(0x20)
    0x322: v322 = ISZERO v321
    0x323: v323 = ISZERO v322
    0x324: v324(0x32c) = CONST 
    0x327: JUMPI v324(0x32c), v323

    Begin block 0x328
    prev=[0x31f], succ=[]
    =================================
    0x328: v328(0x0) = CONST 
    0x32b: REVERT v328(0x0), v328(0x0)

    Begin block 0x32c
    prev=[0x31f], succ=[0x10e]
    =================================
    0x330: v330(0x40) = CONST 
    0x332: v332 = MLOAD v330(0x40)
    0x334: v334 = MLOAD v332
    0x33a: JUMP vda(0x10e)

    Begin block 0x10e
    prev=[0x32c], succ=[]
    =================================
    0x10f: STOP 

}

