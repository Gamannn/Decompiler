// ---- Gigahorse recovered facts ----
// Contract: b04_contract_138
// Public functions (4):
//   fallback()  [0x00000000]
//   hodlers(address)  [0x4a3f17e7]
//   party()  [0x354284f2]
//   withdrawForeignTokens(address)  [0xe58fc54c]
// Storage (2 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
// Access-guarded functions (2):
//   party() guarded by 0x0
//   withdrawForeignTokens(address) guarded by CONSTANT_0x239c09c910ea910994b320ebdc6bb159e71d0b30
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3cfc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x14fc: v14fc(0x3cfc) = CONST 
    0x151c: JUMPI v14fc(0x3cfc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x46fc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x354284f2) = CONST 
    0x3c: v3c = EQ v37(0x354284f2), v35
    0x1efc: v1efc(0x46fc) = CONST 
    0x1f1c: JUMPI v1efc(0x46fc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x50fc]
    =================================
    0x42: v42(0x4a3f17e7) = CONST 
    0x47: v47 = EQ v42(0x4a3f17e7), v35
    0x28fc: v28fc(0x50fc) = CONST 
    0x291c: JUMPI v28fc(0x50fc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x3cfc, 0x5afc]
    =================================
    0x4d: v4d(0xe58fc54c) = CONST 
    0x52: v52 = EQ v4d(0xe58fc54c), v35
    0x32fc: v32fc(0x5afc) = CONST 
    0x331c: JUMPI v32fc(0x5afc), v52

    Begin block 0x3cfc
    prev=[0x0, 0x4c], succ=[]
    =================================
    0x3d1c: v3d1c(0x57) = CONST 
    0x3d3c: CALLPRIVATE v3d1c(0x57)

    Begin block 0x5afc
    prev=[0x4c], succ=[]
    =================================
    0x5b1c: v5b1c(0x14b) = CONST 
    0x5b3c: CALLPRIVATE v5b1c(0x14b)

    Begin block 0x50fc
    prev=[0x41], succ=[]
    =================================
    0x511c: v511c(0xfe) = CONST 
    0x513c: CALLPRIVATE v511c(0xfe)

    Begin block 0x46fc
    prev=[0xd], succ=[]
    =================================
    0x471c: v471c(0xe9) = CONST 
    0x473c: CALLPRIVATE v471c(0xe9)

}

function withdrawForeignTokens(address)() public {
    Begin block 0x14b
    prev=[], succ=[0x152, 0x156]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14d: v14d = ISZERO v14c
    0x14e: v14e(0x156) = CONST 
    0x151: JUMPI v14e(0x156), v14d

    Begin block 0x152
    prev=[0x14b], succ=[]
    =================================
    0x152: v152(0x0) = CONST 
    0x155: REVERT v152(0x0), v152(0x0)

    Begin block 0x156
    prev=[0x14b], succ=[0x2f5]
    =================================
    0x157: v157(0x182) = CONST 
    0x15a: v15a(0x4) = CONST 
    0x15e: v15e = CALLDATALOAD v15a(0x4)
    0x15f: v15f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174: v174 = AND v15f(0xffffffffffffffffffffffffffffffffffffffff), v15e
    0x176: v176(0x20) = CONST 
    0x178: v178(0x24) = ADD v176(0x20), v15a(0x4)
    0x17e: v17e(0x2f5) = CONST 
    0x181: JUMP v17e(0x2f5)

    Begin block 0x2f5
    prev=[0x156], succ=[0x344, 0x348]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: v2f9(0x0) = CONST 
    0x2fb: v2fb(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = CONST 
    0x310: v310(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x325: v325(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v310(0xffffffffffffffffffffffffffffffffffffffff), v2fb(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x326: v326 = CALLER 
    0x327: v327(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33c: v33c = AND v327(0xffffffffffffffffffffffffffffffffffffffff), v326
    0x33d: v33d = EQ v33c, v325(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x33e: v33e = ISZERO v33d
    0x33f: v33f = ISZERO v33e
    0x340: v340(0x348) = CONST 
    0x343: JUMPI v340(0x348), v33f

    Begin block 0x344
    prev=[0x2f5], succ=[]
    =================================
    0x344: v344(0x0) = CONST 
    0x347: REVERT v344(0x0), v344(0x0)

    Begin block 0x348
    prev=[0x2f5], succ=[0x354, 0x358]
    =================================
    0x349: v349(0x1) = CONST 
    0x34b: v34b = SLOAD v349(0x1)
    0x34c: v34c = TIMESTAMP 
    0x34d: v34d = GT v34c, v34b
    0x34e: v34e = ISZERO v34d
    0x34f: v34f = ISZERO v34e
    0x350: v350(0x358) = CONST 
    0x353: JUMPI v350(0x358), v34f

    Begin block 0x354
    prev=[0x348], succ=[]
    =================================
    0x354: v354(0x0) = CONST 
    0x357: REVERT v354(0x0), v354(0x0)

    Begin block 0x358
    prev=[0x348], succ=[0x3f3, 0x3f7]
    =================================
    0x35c: v35c(0x64) = CONST 
    0x35f: v35f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x374: v374 = AND v35f(0xffffffffffffffffffffffffffffffffffffffff), v174
    0x375: v375(0x70a08231) = CONST 
    0x37a: v37a = ADDRESS 
    0x37b: v37b(0x40) = CONST 
    0x37d: v37d = MLOAD v37b(0x40)
    0x37f: v37f(0xffffffff) = CONST 
    0x384: v384(0x70a08231) = AND v37f(0xffffffff), v375(0x70a08231)
    0x385: v385(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3a3: v3a3(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v385(0x100000000000000000000000000000000000000000000000000000000), v384(0x70a08231)
    0x3a5: MSTORE v37d, v3a3(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3a6: v3a6(0x4) = CONST 
    0x3a8: v3a8 = ADD v3a6(0x4), v37d
    0x3ab: v3ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c0: v3c0 = AND v3ab(0xffffffffffffffffffffffffffffffffffffffff), v37a
    0x3c1: v3c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d6: v3d6 = AND v3c1(0xffffffffffffffffffffffffffffffffffffffff), v3c0
    0x3d8: MSTORE v3a8, v3d6
    0x3d9: v3d9(0x20) = CONST 
    0x3db: v3db = ADD v3d9(0x20), v3a8
    0x3df: v3df(0x20) = CONST 
    0x3e1: v3e1(0x40) = CONST 
    0x3e3: v3e3 = MLOAD v3e1(0x40)
    0x3e6: v3e6 = SUB v3db, v3e3
    0x3e8: v3e8(0x0) = CONST 
    0x3ec: v3ec = EXTCODESIZE v374
    0x3ed: v3ed = ISZERO v3ec
    0x3ee: v3ee = ISZERO v3ed
    0x3ef: v3ef(0x3f7) = CONST 
    0x3f2: JUMPI v3ef(0x3f7), v3ee

    Begin block 0x3f3
    prev=[0x358], succ=[]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: REVERT v3f3(0x0), v3f3(0x0)

    Begin block 0x3f7
    prev=[0x358], succ=[0x400, 0x404]
    =================================
    0x3f8: v3f8 = GAS 
    0x3f9: v3f9 = CALL v3f8, v374, v3e8(0x0), v3e3, v3e6, v3e3, v3df(0x20)
    0x3fa: v3fa = ISZERO v3f9
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f7], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f7], succ=[0x416, 0x417]
    =================================
    0x408: v408(0x40) = CONST 
    0x40a: v40a = MLOAD v408(0x40)
    0x40c: v40c = MLOAD v40a
    0x410: v410 = ISZERO v35c(0x64)
    0x411: v411 = ISZERO v410
    0x412: v412(0x417) = CONST 
    0x415: JUMPI v412(0x417), v411

    Begin block 0x416
    prev=[0x404], succ=[]
    =================================
    0x416: THROW 

    Begin block 0x417
    prev=[0x404], succ=[0x4cc, 0x4d0]
    =================================
    0x418: v418 = DIV v40c, v35c(0x64)
    0x41c: v41c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x431: v431 = AND v41c(0xffffffffffffffffffffffffffffffffffffffff), v174
    0x432: v432(0xa9059cbb) = CONST 
    0x437: v437(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = CONST 
    0x44d: v44d(0x40) = CONST 
    0x44f: v44f = MLOAD v44d(0x40)
    0x451: v451(0xffffffff) = CONST 
    0x456: v456(0xa9059cbb) = AND v451(0xffffffff), v432(0xa9059cbb)
    0x457: v457(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x475: v475(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v457(0x100000000000000000000000000000000000000000000000000000000), v456(0xa9059cbb)
    0x477: MSTORE v44f, v475(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x478: v478(0x4) = CONST 
    0x47a: v47a = ADD v478(0x4), v44f
    0x47d: v47d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x492: v492(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v47d(0xffffffffffffffffffffffffffffffffffffffff), v437(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x493: v493(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a8: v4a8(0x239c09c910ea910994b320ebdc6bb159e71d0b30) = AND v493(0xffffffffffffffffffffffffffffffffffffffff), v492(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x4aa: MSTORE v47a, v4a8(0x239c09c910ea910994b320ebdc6bb159e71d0b30)
    0x4ab: v4ab(0x20) = CONST 
    0x4ad: v4ad = ADD v4ab(0x20), v47a
    0x4b0: MSTORE v4ad, v418
    0x4b1: v4b1(0x20) = CONST 
    0x4b3: v4b3 = ADD v4b1(0x20), v4ad
    0x4b8: v4b8(0x20) = CONST 
    0x4ba: v4ba(0x40) = CONST 
    0x4bc: v4bc = MLOAD v4ba(0x40)
    0x4bf: v4bf = SUB v4b3, v4bc
    0x4c1: v4c1(0x0) = CONST 
    0x4c5: v4c5 = EXTCODESIZE v431
    0x4c6: v4c6 = ISZERO v4c5
    0x4c7: v4c7 = ISZERO v4c6
    0x4c8: v4c8(0x4d0) = CONST 
    0x4cb: JUMPI v4c8(0x4d0), v4c7

    Begin block 0x4cc
    prev=[0x417], succ=[]
    =================================
    0x4cc: v4cc(0x0) = CONST 
    0x4cf: REVERT v4cc(0x0), v4cc(0x0)

    Begin block 0x4d0
    prev=[0x417], succ=[0x4d9, 0x4dd]
    =================================
    0x4d1: v4d1 = GAS 
    0x4d2: v4d2 = CALL v4d1, v431, v4c1(0x0), v4bc, v4bf, v4bc, v4b8(0x20)
    0x4d3: v4d3 = ISZERO v4d2
    0x4d4: v4d4 = ISZERO v4d3
    0x4d5: v4d5(0x4dd) = CONST 
    0x4d8: JUMPI v4d5(0x4dd), v4d4

    Begin block 0x4d9
    prev=[0x4d0], succ=[]
    =================================
    0x4d9: v4d9(0x0) = CONST 
    0x4dc: REVERT v4d9(0x0), v4d9(0x0)

    Begin block 0x4dd
    prev=[0x4d0], succ=[0x182]
    =================================
    0x4e1: v4e1(0x40) = CONST 
    0x4e3: v4e3 = MLOAD v4e1(0x40)
    0x4e5: v4e5 = MLOAD v4e3
    0x4ef: JUMP v157(0x182)

    Begin block 0x182
    prev=[0x4dd], succ=[]
    =================================
    0x183: v183(0x40) = CONST 
    0x185: v185 = MLOAD v183(0x40)
    0x188: v188 = ISZERO v4e5
    0x189: v189 = ISZERO v188
    0x18a: v18a = ISZERO v189
    0x18b: v18b = ISZERO v18a
    0x18d: MSTORE v185, v18b
    0x18e: v18e(0x20) = CONST 
    0x190: v190 = ADD v18e(0x20), v185
    0x194: v194(0x40) = CONST 
    0x196: v196 = MLOAD v194(0x40)
    0x199: v199 = SUB v190, v196
    0x19b: RETURN v196, v199

}

function fallback()() public {
    Begin block 0x57
    prev=[], succ=[]
    =================================
    0x58: v58 = CALLVALUE 
    0x59: v59(0x0) = CONST 
    0x5c: v5c = CALLER 
    0x5d: v5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72: v72 = AND v5d(0xffffffffffffffffffffffffffffffffffffffff), v5c
    0x73: v73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88: v88 = AND v73(0xffffffffffffffffffffffffffffffffffffffff), v72
    0x8a: MSTORE v59(0x0), v88
    0x8b: v8b(0x20) = CONST 
    0x8d: v8d(0x20) = ADD v8b(0x20), v59(0x0)
    0x90: MSTORE v8d(0x20), v59(0x0)
    0x91: v91(0x20) = CONST 
    0x93: v93(0x40) = ADD v91(0x20), v8d(0x20)
    0x94: v94(0x0) = CONST 
    0x96: v96 = SHA3 v94(0x0), v93(0x40)
    0x97: v97(0x0) = CONST 
    0x9b: v9b = SLOAD v96
    0x9c: v9c = ADD v9b, v58
    0xa2: SSTORE v96, v9c
    0xa4: va4 = CALLVALUE 
    0xa5: va5 = CALLER 
    0xa6: va6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb: vbb = AND va6(0xffffffffffffffffffffffffffffffffffffffff), va5
    0xbc: vbc(0x115522125a340a348d82c36b243d9dcbb357931a24824ddbe1d13179155e3091) = CONST 
    0xdd: vdd(0x40) = CONST 
    0xdf: vdf = MLOAD vdd(0x40)
    0xe0: ve0(0x40) = CONST 
    0xe2: ve2 = MLOAD ve0(0x40)
    0xe5: ve5 = SUB vdf, ve2
    0xe7: LOG3 ve2, ve5, vbc(0x115522125a340a348d82c36b243d9dcbb357931a24824ddbe1d13179155e3091), vbb, va4
    0xe8: STOP 

}

function party()() public {
    Begin block 0xe9
    prev=[], succ=[0xf0, 0xf4]
    =================================
    0xea: vea = CALLVALUE 
    0xeb: veb = ISZERO vea
    0xec: vec(0xf4) = CONST 
    0xef: JUMPI vec(0xf4), veb

    Begin block 0xf0
    prev=[0xe9], succ=[]
    =================================
    0xf0: vf0(0x0) = CONST 
    0xf3: REVERT vf0(0x0), vf0(0x0)

    Begin block 0xf4
    prev=[0xe9], succ=[0x19c]
    =================================
    0xf5: vf5(0xfc) = CONST 
    0xf8: vf8(0x19c) = CONST 
    0xfb: JUMP vf8(0x19c)

    Begin block 0x19c
    prev=[0xf4], succ=[0x1ab, 0x1ee]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: v1a0(0x1) = CONST 
    0x1a2: v1a2 = SLOAD v1a0(0x1)
    0x1a3: v1a3 = TIMESTAMP 
    0x1a4: v1a4 = GT v1a3, v1a2
    0x1a6: v1a6 = ISZERO v1a4
    0x1a7: v1a7(0x1ee) = CONST 
    0x1aa: JUMPI v1a7(0x1ee), v1a6

    Begin block 0x1ab
    prev=[0x19c], succ=[0x1ee]
    =================================
    0x1ac: v1ac(0x0) = CONST 
    0x1af: v1af(0x0) = CONST 
    0x1b1: v1b1 = CALLER 
    0x1b2: v1b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c7: v1c7 = AND v1b2(0xffffffffffffffffffffffffffffffffffffffff), v1b1
    0x1c8: v1c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd: v1dd = AND v1c8(0xffffffffffffffffffffffffffffffffffffffff), v1c7
    0x1df: MSTORE v1af(0x0), v1dd
    0x1e0: v1e0(0x20) = CONST 
    0x1e2: v1e2(0x20) = ADD v1e0(0x20), v1af(0x0)
    0x1e5: MSTORE v1e2(0x20), v1ac(0x0)
    0x1e6: v1e6(0x20) = CONST 
    0x1e8: v1e8(0x40) = ADD v1e6(0x20), v1e2(0x20)
    0x1e9: v1e9(0x0) = CONST 
    0x1eb: v1eb = SHA3 v1e9(0x0), v1e8(0x40)
    0x1ec: v1ec = SLOAD v1eb
    0x1ed: v1ed = GT v1ec, v1ac(0x0)
    0xa4e: va4e(0x1ee) = CONST 
    0xa6e: JUMP va4e(0x1ee)

    Begin block 0x1ee
    prev=[0x19c, 0x1ab], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee_0x0: v1ee_0 = PHI v1a4, v1ed
    0x1ef: v1ef = ISZERO v1ee_0
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ee], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ee], succ=[0x245, 0x246]
    =================================
    0x1fa: v1fa(0x0) = CONST 
    0x1fd: v1fd = CALLER 
    0x1fe: v1fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x213: v213 = AND v1fe(0xffffffffffffffffffffffffffffffffffffffff), v1fd
    0x214: v214(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x229: v229 = AND v214(0xffffffffffffffffffffffffffffffffffffffff), v213
    0x22b: MSTORE v1fa(0x0), v229
    0x22c: v22c(0x20) = CONST 
    0x22e: v22e(0x20) = ADD v22c(0x20), v1fa(0x0)
    0x231: MSTORE v22e(0x20), v1fa(0x0)
    0x232: v232(0x20) = CONST 
    0x234: v234(0x40) = ADD v232(0x20), v22e(0x20)
    0x235: v235(0x0) = CONST 
    0x237: v237 = SHA3 v235(0x0), v234(0x40)
    0x238: v238 = SLOAD v237
    0x23b: v23b(0x64) = CONST 
    0x23f: v23f(0x0) = ISZERO v23b(0x64)
    0x240: v240(0x1) = ISZERO v23f(0x0)
    0x241: v241(0x246) = CONST 
    0x244: JUMPI v241(0x246), v240(0x1)

    Begin block 0x245
    prev=[0x1f9], succ=[]
    =================================
    0x245: THROW 

    Begin block 0x246
    prev=[0x1f9], succ=[0x285, 0x289]
    =================================
    0x247: v247 = DIV v238, v23b(0x64)
    0x24a: v24a = CALLER 
    0x24b: v24b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x260: v260 = AND v24b(0xffffffffffffffffffffffffffffffffffffffff), v24a
    0x261: v261(0x8fc) = CONST 
    0x267: v267 = ISZERO v247
    0x268: v268 = MUL v267, v261(0x8fc)
    0x26a: v26a(0x40) = CONST 
    0x26c: v26c = MLOAD v26a(0x40)
    0x26d: v26d(0x0) = CONST 
    0x26f: v26f(0x40) = CONST 
    0x271: v271 = MLOAD v26f(0x40)
    0x274: v274 = SUB v26c, v271
    0x279: v279 = CALL v268, v260, v247, v271, v274, v271, v26d(0x0)
    0x27f: v27f = ISZERO v279
    0x280: v280 = ISZERO v27f
    0x281: v281(0x289) = CONST 
    0x284: JUMPI v281(0x289), v280

    Begin block 0x285
    prev=[0x246], succ=[]
    =================================
    0x285: v285(0x0) = CONST 
    0x288: REVERT v285(0x0), v285(0x0)

    Begin block 0x289
    prev=[0x246], succ=[0xfc]
    =================================
    0x28b: v28b = CALLER 
    0x28c: v28c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a1: v2a1 = AND v28c(0xffffffffffffffffffffffffffffffffffffffff), v28b
    0x2a2: v2a2(0xdc8f43545dbeec87c6f54e44dac2d8889f2a4b3bf0f62683cd7e1c6346128e7) = CONST 
    0x2c3: v2c3(0x40) = CONST 
    0x2c5: v2c5 = MLOAD v2c3(0x40)
    0x2c6: v2c6(0x40) = CONST 
    0x2c8: v2c8 = MLOAD v2c6(0x40)
    0x2cb: v2cb = SUB v2c5, v2c8
    0x2cd: LOG3 v2c8, v2cb, v2a2(0xdc8f43545dbeec87c6f54e44dac2d8889f2a4b3bf0f62683cd7e1c6346128e7), v2a1, v247
    0x2ce: v2ce(0x78) = CONST 
    0x2d0: v2d0(0x1) = CONST 
    0x2d2: v2d2 = SLOAD v2d0(0x1)
    0x2d3: v2d3 = ADD v2d2, v2ce(0x78)
    0x2d4: v2d4(0x1) = CONST 
    0x2d8: SSTORE v2d4(0x1), v2d3
    0x2dc: JUMP vf5(0xfc)

    Begin block 0xfc
    prev=[0x289], succ=[]
    =================================
    0xfd: STOP 

}

function hodlers(address)() public {
    Begin block 0xfe
    prev=[], succ=[0x105, 0x109]
    =================================
    0xff: vff = CALLVALUE 
    0x100: v100 = ISZERO vff
    0x101: v101(0x109) = CONST 
    0x104: JUMPI v101(0x109), v100

    Begin block 0x105
    prev=[0xfe], succ=[]
    =================================
    0x105: v105(0x0) = CONST 
    0x108: REVERT v105(0x0), v105(0x0)

    Begin block 0x109
    prev=[0xfe], succ=[0x2dd]
    =================================
    0x10a: v10a(0x135) = CONST 
    0x10d: v10d(0x4) = CONST 
    0x111: v111 = CALLDATALOAD v10d(0x4)
    0x112: v112(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127: v127 = AND v112(0xffffffffffffffffffffffffffffffffffffffff), v111
    0x129: v129(0x20) = CONST 
    0x12b: v12b(0x24) = ADD v129(0x20), v10d(0x4)
    0x131: v131(0x2dd) = CONST 
    0x134: JUMP v131(0x2dd)

    Begin block 0x2dd
    prev=[0x109], succ=[0x135]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e0: v2e0(0x20) = CONST 
    0x2e2: MSTORE v2e0(0x20), v2de(0x0)
    0x2e4: v2e4(0x0) = CONST 
    0x2e6: MSTORE v2e4(0x0), v127
    0x2e7: v2e7(0x40) = CONST 
    0x2e9: v2e9(0x0) = CONST 
    0x2eb: v2eb = SHA3 v2e9(0x0), v2e7(0x40)
    0x2ec: v2ec(0x0) = CONST 
    0x2f2: v2f2 = SLOAD v2eb
    0x2f4: JUMP v10a(0x135)

    Begin block 0x135
    prev=[0x2dd], succ=[]
    =================================
    0x136: v136(0x40) = CONST 
    0x138: v138 = MLOAD v136(0x40)
    0x13c: MSTORE v138, v2f2
    0x13d: v13d(0x20) = CONST 
    0x13f: v13f = ADD v13d(0x20), v138
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148 = SUB v13f, v145
    0x14a: RETURN v145, v148

}

