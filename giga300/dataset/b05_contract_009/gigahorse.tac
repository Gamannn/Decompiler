// ---- Gigahorse recovered facts ----
// Contract: b05_contract_009
// Public functions (8):
//   enter()  [0xe97dcb62]
//   fallback()  [0x00000000]
//   getContractBalance()  [0x6f9fb98a]
//   getPlayers()  [0x8b5b9ccc]
//   manager()  [0x481c6a75]
//   pickWinner()  [0x5d495aea]
//   players(uint256)  [0xf71d96cb]
//   winner()  [0xdfbf53ae]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: address[]   [from StorageOffset_Type]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1bf38]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x16f38: v16f38(0x1bf38) = CONST 
    0x16f58: JUMPI v16f38(0x1bf38), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x1c938]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x481c6a75) = CONST 
    0x3b: v3b = EQ v34, v35(0x481c6a75)
    0x17938: v17938(0x1c938) = CONST 
    0x17958: JUMPI v17938(0x1c938), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1d338]
    =================================
    0x41: v41(0x5d495aea) = CONST 
    0x46: v46 = EQ v41(0x5d495aea), v34
    0x18338: v18338(0x1d338) = CONST 
    0x18358: JUMPI v18338(0x1d338), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1dd38]
    =================================
    0x4c: v4c(0x6f9fb98a) = CONST 
    0x51: v51 = EQ v4c(0x6f9fb98a), v34
    0x18d38: v18d38(0x1dd38) = CONST 
    0x18d58: JUMPI v18d38(0x1dd38), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x1e738]
    =================================
    0x57: v57(0x8b5b9ccc) = CONST 
    0x5c: v5c = EQ v57(0x8b5b9ccc), v34
    0x19738: v19738(0x1e738) = CONST 
    0x19758: JUMPI v19738(0x1e738), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1f138]
    =================================
    0x62: v62(0xdfbf53ae) = CONST 
    0x67: v67 = EQ v62(0xdfbf53ae), v34
    0x1a138: v1a138(0x1f138) = CONST 
    0x1a158: JUMPI v1a138(0x1f138), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1fb38]
    =================================
    0x6d: v6d(0xe97dcb62) = CONST 
    0x72: v72 = EQ v6d(0xe97dcb62), v34
    0x1ab38: v1ab38(0x1fb38) = CONST 
    0x1ab58: JUMPI v1ab38(0x1fb38), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x1bf38, 0x20538]
    =================================
    0x78: v78(0xf71d96cb) = CONST 
    0x7d: v7d = EQ v78(0xf71d96cb), v34
    0x1b538: v1b538(0x20538) = CONST 
    0x1b558: JUMPI v1b538(0x20538), v7d

    Begin block 0x1bf38
    prev=[0x0, 0x77], succ=[]
    =================================
    0x1bf58: v1bf58(0x82) = CONST 
    0x1bf78: CALLPRIVATE v1bf58(0x82)

    Begin block 0x20538
    prev=[0x77], succ=[]
    =================================
    0x20558: v20558(0x178) = CONST 
    0x20578: CALLPRIVATE v20558(0x178)

    Begin block 0x1fb38
    prev=[0x6c], succ=[]
    =================================
    0x1fb58: v1fb58(0x16e) = CONST 
    0x1fb78: CALLPRIVATE v1fb58(0x16e)

    Begin block 0x1f138
    prev=[0x61], succ=[]
    =================================
    0x1f158: v1f158(0x159) = CONST 
    0x1f178: CALLPRIVATE v1f158(0x159)

    Begin block 0x1e738
    prev=[0x56], succ=[]
    =================================
    0x1e758: v1e758(0x144) = CONST 
    0x1e778: CALLPRIVATE v1e758(0x144)

    Begin block 0x1dd38
    prev=[0x4b], succ=[]
    =================================
    0x1dd58: v1dd58(0x11d) = CONST 
    0x1dd78: CALLPRIVATE v1dd58(0x11d)

    Begin block 0x1d338
    prev=[0x40], succ=[]
    =================================
    0x1d358: v1d358(0xb8) = CONST 
    0x1d378: CALLPRIVATE v1d358(0xb8)

    Begin block 0x1c938
    prev=[0xd], succ=[]
    =================================
    0x1c958: v1c958(0x87) = CONST 
    0x1c978: CALLPRIVATE v1c958(0x87)

}

function getContractBalance()() public {
    Begin block 0x11d
    prev=[], succ=[0x125, 0x129]
    =================================
    0x11e: v11e = CALLVALUE 
    0x120: v120 = ISZERO v11e
    0x121: v121(0x129) = CONST 
    0x124: JUMPI v121(0x129), v120

    Begin block 0x125
    prev=[0x11d], succ=[]
    =================================
    0x125: v125(0x0) = CONST 
    0x128: REVERT v125(0x0), v125(0x0)

    Begin block 0x129
    prev=[0x11d], succ=[0x132]
    =================================
    0x12b: v12b(0x132) = CONST 
    0x12e: v12e(0x317) = CONST 
    0x131: v131_0 = CALLPRIVATE v12e(0x317), v12b(0x132)

    Begin block 0x132
    prev=[0x129], succ=[]
    =================================
    0x133: v133(0x40) = CONST 
    0x136: v136 = MLOAD v133(0x40)
    0x139: MSTORE v136, v131_0
    0x13a: v13a = MLOAD v133(0x40)
    0x13e: v13e = SUB v136, v13a
    0x13f: v13f(0x20) = CONST 
    0x141: v141 = ADD v13f(0x20), v13e
    0x143: RETURN v13a, v141

}

function getPlayers()() public {
    Begin block 0x144
    prev=[], succ=[0x14c, 0x150]
    =================================
    0x145: v145 = CALLVALUE 
    0x147: v147 = ISZERO v145
    0x148: v148(0x150) = CONST 
    0x14b: JUMPI v148(0x150), v147

    Begin block 0x14c
    prev=[0x144], succ=[]
    =================================
    0x14c: v14c(0x0) = CONST 
    0x14f: REVERT v14c(0x0), v14c(0x0)

    Begin block 0x150
    prev=[0x144], succ=[0xac54]
    =================================
    0x152: v152(0xac54) = CONST 
    0x155: v155(0x326) = CONST 
    0x158: v158_0 = CALLPRIVATE v155(0x326), v152(0xac54)

    Begin block 0xac54
    prev=[0x150], succ=[0xf10x144]
    =================================
    0xac55: vac55(0x40) = CONST 
    0xac58: vac58 = MLOAD vac55(0x40)
    0xac59: vac59(0x20) = CONST 
    0xac5d: MSTORE vac58, vac59(0x20)
    0xac5f: vac5f = MLOAD v158_0
    0xac62: vac62 = ADD vac58, vac59(0x20)
    0xac63: MSTORE vac62, vac5f
    0xac65: vac65 = MLOAD v158_0
    0xac6c: vac6c = ADD vac58, vac55(0x40)
    0xac70: vac70 = ADD vac59(0x20), v158_0
    0xac72: vac72 = MUL vac65, vac59(0x20)
    0xac76: vac76(0x0) = CONST 
    0xb649: vb649(0xf1) = CONST 
    0xb669: JUMP vb649(0xf1)

    Begin block 0xf10x144
    prev=[0xfa0x144, 0xac54], succ=[0xfa0x144, 0x1090x144]
    =================================
    0xf10x144_0x0: vf1144_0 = PHI vac76(0x0), v144104
    0xf40x144: v144f4 = LT vf1144_0, vac72
    0xf50x144: v144f5 = ISZERO v144f4
    0xf60x144: v144f6(0x109) = CONST 
    0xf90x144: JUMPI v144f6(0x109), v144f5

    Begin block 0xfa0x144
    prev=[0xf10x144], succ=[0xf10x144]
    =================================
    0xfa0x144_0x0: vfa144_0 = PHI vac76(0x0), v144104
    0xfc0x144: v144fc = ADD vfa144_0, vac70
    0xfd0x144: v144fd = MLOAD v144fc
    0x1000x144: v144100 = ADD vfa144_0, vac6c
    0x1010x144: MSTORE v144100, v144fd
    0x1020x144: v144102(0x20) = CONST 
    0x1040x144: v144104 = ADD v144102(0x20), vfa144_0
    0x1050x144: v144105(0xf1) = CONST 
    0x1080x144: JUMP v144105(0xf1)

    Begin block 0x1090x144
    prev=[0xf10x144], succ=[]
    =================================
    0x1100x144: v144110 = ADD vac72, vac6c
    0x1150x144: v144115(0x40) = CONST 
    0x1170x144: v144117 = MLOAD v144115(0x40)
    0x11a0x144: v14411a = SUB v144110, v144117
    0x11c0x144: RETURN v144117, v14411a

}

function winner()() public {
    Begin block 0x159
    prev=[], succ=[0x161, 0x165]
    =================================
    0x15a: v15a = CALLVALUE 
    0x15c: v15c = ISZERO v15a
    0x15d: v15d(0x165) = CONST 
    0x160: JUMPI v15d(0x165), v15c

    Begin block 0x161
    prev=[0x159], succ=[]
    =================================
    0x161: v161(0x0) = CONST 
    0x164: REVERT v161(0x0), v161(0x0)

    Begin block 0x165
    prev=[0x159], succ=[0x388]
    =================================
    0x167: v167(0xb689) = CONST 
    0x16a: v16a(0x388) = CONST 
    0x16d: JUMP v16a(0x388)

    Begin block 0x388
    prev=[0x165], succ=[0xb689]
    =================================
    0x389: v389(0x2) = CONST 
    0x38b: v38b = SLOAD v389(0x2)
    0x38c: v38c(0x1) = CONST 
    0x38e: v38e(0xa0) = CONST 
    0x390: v390(0x2) = CONST 
    0x392: v392(0x10000000000000000000000000000000000000000) = EXP v390(0x2), v38e(0xa0)
    0x393: v393(0xffffffffffffffffffffffffffffffffffffffff) = SUB v392(0x10000000000000000000000000000000000000000), v38c(0x1)
    0x394: v394 = AND v393(0xffffffffffffffffffffffffffffffffffffffff), v38b
    0x396: JUMP v167(0xb689)

    Begin block 0xb689
    prev=[0x388], succ=[]
    =================================
    0xb68a: vb68a(0x40) = CONST 
    0xb68d: vb68d = MLOAD vb68a(0x40)
    0xb68e: vb68e(0x1) = CONST 
    0xb690: vb690(0xa0) = CONST 
    0xb692: vb692(0x2) = CONST 
    0xb694: vb694(0x10000000000000000000000000000000000000000) = EXP vb692(0x2), vb690(0xa0)
    0xb695: vb695(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb694(0x10000000000000000000000000000000000000000), vb68e(0x1)
    0xb698: vb698 = AND v394, vb695(0xffffffffffffffffffffffffffffffffffffffff)
    0xb69a: MSTORE vb68d, vb698
    0xb69b: vb69b = MLOAD vb68a(0x40)
    0xb69f: vb69f = SUB vb68d, vb69b
    0xb6a0: vb6a0(0x20) = CONST 
    0xb6a2: vb6a2 = ADD vb6a0(0x20), vb69f
    0xb6a4: RETURN vb69b, vb6a2

}

function enter()() public {
    Begin block 0x16e
    prev=[], succ=[0x397]
    =================================
    0x16f: v16f(0x176) = CONST 
    0x172: v172(0x397) = CONST 
    0x175: JUMP v172(0x397)

    Begin block 0x397
    prev=[0x16e], succ=[0x3a6, 0x3aa]
    =================================
    0x398: v398(0x2386f26fc10000) = CONST 
    0x3a0: v3a0 = CALLVALUE 
    0x3a1: v3a1 = GT v3a0, v398(0x2386f26fc10000)
    0x3a2: v3a2(0x3aa) = CONST 
    0x3a5: JUMPI v3a2(0x3aa), v3a1

    Begin block 0x3a6
    prev=[0x397], succ=[]
    =================================
    0x3a6: v3a6(0x0) = CONST 
    0x3a9: REVERT v3a6(0x0), v3a6(0x0)

    Begin block 0x3aa
    prev=[0x397], succ=[0x176]
    =================================
    0x3ab: v3ab(0x1) = CONST 
    0x3ae: v3ae = SLOAD v3ab(0x1)
    0x3b1: v3b1 = ADD v3ab(0x1), v3ae
    0x3b3: SSTORE v3ab(0x1), v3b1
    0x3b4: v3b4(0x0) = CONST 
    0x3b9: MSTORE v3b4(0x0), v3ab(0x1)
    0x3ba: v3ba(0xb10e2d527612073b26eecdfd717e6a320cf44b4afac2b0732d9fcbe2b7fa0cf6) = CONST 
    0x3db: v3db = ADD v3ba(0xb10e2d527612073b26eecdfd717e6a320cf44b4afac2b0732d9fcbe2b7fa0cf6), v3ae
    0x3dd: v3dd = SLOAD v3db
    0x3de: v3de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f3: v3f3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3de(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f4: v3f4 = AND v3f3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3dd
    0x3f5: v3f5 = CALLER 
    0x3f6: v3f6(0x1) = CONST 
    0x3f8: v3f8(0xa0) = CONST 
    0x3fa: v3fa(0x2) = CONST 
    0x3fc: v3fc(0x10000000000000000000000000000000000000000) = EXP v3fa(0x2), v3f8(0xa0)
    0x3fd: v3fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3fc(0x10000000000000000000000000000000000000000), v3f6(0x1)
    0x3fe: v3fe = AND v3fd(0xffffffffffffffffffffffffffffffffffffffff), v3f5
    0x3ff: v3ff = OR v3fe, v3f4
    0x401: SSTORE v3db, v3ff
    0x402: JUMP v16f(0x176)

    Begin block 0x176
    prev=[0x3aa], succ=[]
    =================================
    0x177: STOP 

}

function players(uint256)() public {
    Begin block 0x178
    prev=[], succ=[0x180, 0x184]
    =================================
    0x179: v179 = CALLVALUE 
    0x17b: v17b = ISZERO v179
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x178], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x178], succ=[0x403]
    =================================
    0x186: v186(0xb6c4) = CONST 
    0x189: v189(0x4) = CONST 
    0x18b: v18b = CALLDATALOAD v189(0x4)
    0x18c: v18c(0x403) = CONST 
    0x18f: JUMP v18c(0x403)

    Begin block 0x403
    prev=[0x184], succ=[0x410, 0x411]
    =================================
    0x404: v404(0x1) = CONST 
    0x407: v407 = SLOAD v404(0x1)
    0x40b: v40b = LT v18b, v407
    0x40c: v40c(0x411) = CONST 
    0x40f: JUMPI v40c(0x411), v40b

    Begin block 0x410
    prev=[0x403], succ=[]
    =================================
    0x410: THROW 

    Begin block 0x411
    prev=[0x403], succ=[0xb6c4]
    =================================
    0x412: v412(0x0) = CONST 
    0x416: MSTORE v412(0x0), v404(0x1)
    0x417: v417(0x20) = CONST 
    0x41b: v41b = SHA3 v412(0x0), v417(0x20)
    0x41c: v41c = ADD v41b, v18b
    0x41d: v41d = SLOAD v41c
    0x41e: v41e(0x1) = CONST 
    0x420: v420(0xa0) = CONST 
    0x422: v422(0x2) = CONST 
    0x424: v424(0x10000000000000000000000000000000000000000) = EXP v422(0x2), v420(0xa0)
    0x425: v425(0xffffffffffffffffffffffffffffffffffffffff) = SUB v424(0x10000000000000000000000000000000000000000), v41e(0x1)
    0x426: v426 = AND v425(0xffffffffffffffffffffffffffffffffffffffff), v41d
    0x42a: JUMP v186(0xb6c4)

    Begin block 0xb6c4
    prev=[0x411], succ=[]
    =================================
    0xb6c5: vb6c5(0x40) = CONST 
    0xb6c8: vb6c8 = MLOAD vb6c5(0x40)
    0xb6c9: vb6c9(0x1) = CONST 
    0xb6cb: vb6cb(0xa0) = CONST 
    0xb6cd: vb6cd(0x2) = CONST 
    0xb6cf: vb6cf(0x10000000000000000000000000000000000000000) = EXP vb6cd(0x2), vb6cb(0xa0)
    0xb6d0: vb6d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb6cf(0x10000000000000000000000000000000000000000), vb6c9(0x1)
    0xb6d3: vb6d3 = AND v426, vb6d0(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6d5: MSTORE vb6c8, vb6d3
    0xb6d6: vb6d6 = MLOAD vb6c5(0x40)
    0xb6da: vb6da = SUB vb6c8, vb6d6
    0xb6db: vb6db(0x20) = CONST 
    0xb6dd: vb6dd = ADD vb6db(0x20), vb6da
    0xb6df: RETURN vb6d6, vb6dd

}

function 0x19f(v19farg0) private {
    Begin block 0x19f
    prev=[], succ=[0x1bb, 0x1bf]
    =================================
    0x1a0: v1a0(0x0) = CONST 
    0x1a3: v1a3 = SLOAD v1a0(0x0)
    0x1a4: v1a4(0x60) = CONST 
    0x1a8: v1a8 = CALLER 
    0x1a9: v1a9(0x1) = CONST 
    0x1ab: v1ab(0xa0) = CONST 
    0x1ad: v1ad(0x2) = CONST 
    0x1af: v1af(0x10000000000000000000000000000000000000000) = EXP v1ad(0x2), v1ab(0xa0)
    0x1b0: v1b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1af(0x10000000000000000000000000000000000000000), v1a9(0x1)
    0x1b3: v1b3 = AND v1b0(0xffffffffffffffffffffffffffffffffffffffff), v1a8
    0x1b5: v1b5 = AND v1a3, v1b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b6: v1b6 = EQ v1b5, v1b3
    0x1b7: v1b7(0x1bf) = CONST 
    0x1ba: JUMPI v1b7(0x1bf), v1b6

    Begin block 0x1bb
    prev=[0x19f], succ=[]
    =================================
    0x1bb: v1bb(0x0) = CONST 
    0x1be: REVERT v1bb(0x0), v1bb(0x0)

    Begin block 0x1bf
    prev=[0x19f], succ=[0x42b]
    =================================
    0x1c0: v1c0(0x1) = CONST 
    0x1c2: v1c2 = SLOAD v1c0(0x1)
    0x1c3: v1c3(0x1ca) = CONST 
    0x1c6: v1c6(0x42b) = CONST 
    0x1c9: JUMP v1c6(0x42b)

    Begin block 0x42b
    prev=[0x1bf], succ=[0x44b, 0x479]
    =================================
    0x42c: v42c(0x0) = CONST 
    0x42e: v42e = DIFFICULTY 
    0x42f: v42f = TIMESTAMP 
    0x430: v430(0x1) = CONST 
    0x432: v432(0x40) = CONST 
    0x434: v434 = MLOAD v432(0x40)
    0x438: MSTORE v434, v42e
    0x439: v439(0x20) = CONST 
    0x43b: v43b = ADD v439(0x20), v434
    0x43e: MSTORE v43b, v42f
    0x43f: v43f(0x20) = CONST 
    0x441: v441 = ADD v43f(0x20), v43b
    0x444: v444 = SLOAD v430(0x1)
    0x446: v446 = ISZERO v444
    0x447: v447(0x479) = CONST 
    0x44a: JUMPI v447(0x479), v446

    Begin block 0x44b
    prev=[0x42b], succ=[0x45b]
    =================================
    0x44b: v44b(0x20) = CONST 
    0x44d: v44d = MUL v44b(0x20), v444
    0x44f: v44f = ADD v441, v44d
    0x452: v452(0x0) = CONST 
    0x454: MSTORE v452(0x0), v430(0x1)
    0x455: v455(0x20) = CONST 
    0x457: v457(0x0) = CONST 
    0x459: v459 = SHA3 v457(0x0), v455(0x20)
    0x3cc2: v3cc2(0x45b) = CONST 
    0x3ce2: JUMP v3cc2(0x45b)

    Begin block 0x45b
    prev=[0x44b, 0x45b], succ=[0x45b, 0x479]
    =================================
    0x45b_0x0: v45b_0 = PHI v441, v471
    0x45b_0x1: v45b_1 = PHI v459, v46d
    0x45d: v45d = SLOAD v45b_1
    0x45e: v45e(0x1) = CONST 
    0x460: v460(0xa0) = CONST 
    0x462: v462(0x2) = CONST 
    0x464: v464(0x10000000000000000000000000000000000000000) = EXP v462(0x2), v460(0xa0)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v464(0x10000000000000000000000000000000000000000), v45e(0x1)
    0x466: v466 = AND v465(0xffffffffffffffffffffffffffffffffffffffff), v45d
    0x468: MSTORE v45b_0, v466
    0x469: v469(0x1) = CONST 
    0x46d: v46d = ADD v45b_1, v469(0x1)
    0x46f: v46f(0x20) = CONST 
    0x471: v471 = ADD v46f(0x20), v45b_0
    0x474: v474 = GT v44f, v471
    0x475: v475(0x45b) = CONST 
    0x478: JUMPI v475(0x45b), v474

    Begin block 0x479
    prev=[0x42b, 0x45b], succ=[0x1ca]
    =================================
    0x479_0x2: v479_2 = PHI v441, v44f
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x482: v482 = SUB v479_2, v47e
    0x484: v484 = SHA3 v47e, v482
    0x48c: JUMP v1c3(0x1ca)

    Begin block 0x1ca
    prev=[0x479], succ=[0x1d2, 0x1d3]
    =================================
    0x1cc: v1cc = ISZERO v1c2
    0x1cd: v1cd = ISZERO v1cc
    0x1ce: v1ce(0x1d3) = CONST 
    0x1d1: JUMPI v1ce(0x1d3), v1cd

    Begin block 0x1d2
    prev=[0x1ca], succ=[]
    =================================
    0x1d2: THROW 

    Begin block 0x1d3
    prev=[0x1ca], succ=[0x1e4, 0x1e5]
    =================================
    0x1d4: v1d4 = MOD v484, v1c2
    0x1d7: v1d7(0x1) = CONST 
    0x1db: v1db = SLOAD v1d7(0x1)
    0x1dd: v1dd = LT v1d4, v1db
    0x1de: v1de = ISZERO v1dd
    0x1df: v1df = ISZERO v1de
    0x1e0: v1e0(0x1e5) = CONST 
    0x1e3: JUMPI v1e0(0x1e5), v1df

    Begin block 0x1e4
    prev=[0x1d3], succ=[]
    =================================
    0x1e4: THROW 

    Begin block 0x1e5
    prev=[0x1d3], succ=[0x245, 0x24e]
    =================================
    0x1e6: v1e6(0x0) = CONST 
    0x1ea: MSTORE v1e6(0x0), v1d7(0x1)
    0x1eb: v1eb(0x20) = CONST 
    0x1ee: v1ee = SHA3 v1e6(0x0), v1eb(0x20)
    0x1ef: v1ef = ADD v1ee, v1d4
    0x1f0: v1f0 = SLOAD v1ef
    0x1f1: v1f1(0x2) = CONST 
    0x1f4: v1f4 = SLOAD v1f1(0x2)
    0x1f5: v1f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20a: v20a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x20b: v20b = AND v20a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1f4
    0x20c: v20c(0x1) = CONST 
    0x20e: v20e(0xa0) = CONST 
    0x210: v210(0x2) = CONST 
    0x212: v212(0x10000000000000000000000000000000000000000) = EXP v210(0x2), v20e(0xa0)
    0x213: v213(0xffffffffffffffffffffffffffffffffffffffff) = SUB v212(0x10000000000000000000000000000000000000000), v20c(0x1)
    0x216: v216 = AND v213(0xffffffffffffffffffffffffffffffffffffffff), v1f0
    0x217: v217 = OR v216, v20b
    0x21b: SSTORE v1f1(0x2), v217
    0x21c: v21c(0x40) = CONST 
    0x21e: v21e = MLOAD v21c(0x40)
    0x221: v221 = AND v213(0xffffffffffffffffffffffffffffffffffffffff), v217
    0x223: v223 = ADDRESS 
    0x226: v226 = AND v213(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x227: v227 = BALANCE v226
    0x229: v229 = ISZERO v227
    0x22a: v22a(0x8fc) = CONST 
    0x22d: v22d = MUL v22a(0x8fc), v229
    0x238: v238 = CALL v22d, v221, v227, v21e, v1e6(0x0), v21e, v1e6(0x0)
    0x23e: v23e = ISZERO v238
    0x240: v240 = ISZERO v23e
    0x241: v241(0x24e) = CONST 
    0x244: JUMPI v241(0x24e), v240

    Begin block 0x245
    prev=[0x1e5], succ=[]
    =================================
    0x245: v245 = RETURNDATASIZE 
    0x246: v246(0x0) = CONST 
    0x249: RETURNDATACOPY v246(0x0), v246(0x0), v245
    0x24a: v24a = RETURNDATASIZE 
    0x24b: v24b(0x0) = CONST 
    0x24d: REVERT v24b(0x0), v24a

    Begin block 0x24e
    prev=[0x1e5], succ=[0x2b4]
    =================================
    0x250: v250(0x2) = CONST 
    0x252: v252 = SLOAD v250(0x2)
    0x253: v253(0x40) = CONST 
    0x256: v256 = MLOAD v253(0x40)
    0x257: v257 = ADDRESS 
    0x258: v258(0x1) = CONST 
    0x25a: v25a(0xa0) = CONST 
    0x25c: v25c(0x2) = CONST 
    0x25e: v25e(0x10000000000000000000000000000000000000000) = EXP v25c(0x2), v25a(0xa0)
    0x25f: v25f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v25e(0x10000000000000000000000000000000000000000), v258(0x1)
    0x262: v262 = AND v25f(0xffffffffffffffffffffffffffffffffffffffff), v257
    0x263: v263 = BALANCE v262
    0x265: MSTORE v256, v263
    0x267: v267 = MLOAD v253(0x40)
    0x26b: v26b = AND v252, v25f(0xffffffffffffffffffffffffffffffffffffffff)
    0x26d: v26d(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2) = CONST 
    0x292: v292 = SUB v256, v267
    0x293: v293(0x20) = CONST 
    0x295: v295 = ADD v293(0x20), v292
    0x297: LOG2 v267, v295, v26d(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2), v26b
    0x298: v298(0x40) = CONST 
    0x29b: v29b = MLOAD v298(0x40)
    0x29c: v29c(0x0) = CONST 
    0x29f: MSTORE v29b, v29c(0x0)
    0x2a0: v2a0(0x20) = CONST 
    0x2a3: v2a3 = ADD v29b, v2a0(0x20)
    0x2a7: MSTORE v298(0x40), v2a3
    0x2a8: v2a8 = MLOAD v29b
    0x2a9: v2a9(0x2b4) = CONST 
    0x2ad: v2ad(0x1) = CONST 
    0x2b0: v2b0(0x48d) = CONST 
    0x2b3: v2b3_0 = CALLPRIVATE v2b0(0x48d), v2a8, v2a3, v2ad(0x1), v2a9(0x2b4)

    Begin block 0x2b4
    prev=[0x24e], succ=[0x2dd, 0x30b]
    =================================
    0x2b6: v2b6(0x1) = CONST 
    0x2b9: v2b9 = SLOAD v2b6(0x1)
    0x2bb: v2bb(0x20) = CONST 
    0x2bd: v2bd = MUL v2bb(0x20), v2b9
    0x2be: v2be(0x20) = CONST 
    0x2c0: v2c0 = ADD v2be(0x20), v2bd
    0x2c1: v2c1(0x40) = CONST 
    0x2c3: v2c3 = MLOAD v2c1(0x40)
    0x2c6: v2c6 = ADD v2c3, v2c0
    0x2c7: v2c7(0x40) = CONST 
    0x2c9: MSTORE v2c7(0x40), v2c6
    0x2d0: MSTORE v2c3, v2b9
    0x2d1: v2d1(0x20) = CONST 
    0x2d3: v2d3 = ADD v2d1(0x20), v2c3
    0x2d6: v2d6 = SLOAD v2b6(0x1)
    0x2d8: v2d8 = ISZERO v2d6
    0x2d9: v2d9(0x30b) = CONST 
    0x2dc: JUMPI v2d9(0x30b), v2d8

    Begin block 0x2dd
    prev=[0x2b4], succ=[0x2ed]
    =================================
    0x2dd: v2dd(0x20) = CONST 
    0x2df: v2df = MUL v2dd(0x20), v2d6
    0x2e1: v2e1 = ADD v2d3, v2df
    0x2e4: v2e4(0x0) = CONST 
    0x2e6: MSTORE v2e4(0x0), v2b6(0x1)
    0x2e7: v2e7(0x20) = CONST 
    0x2e9: v2e9(0x0) = CONST 
    0x2eb: v2eb = SHA3 v2e9(0x0), v2e7(0x20)
    0x14c2: v14c2(0x2ed) = CONST 
    0x14e2: JUMP v14c2(0x2ed)

    Begin block 0x2ed
    prev=[0x2dd, 0x2ed], succ=[0x2ed, 0x30b]
    =================================
    0x2ed_0x0: v2ed_0 = PHI v2d3, v303
    0x2ed_0x1: v2ed_1 = PHI v2eb, v2ff
    0x2ef: v2ef = SLOAD v2ed_1
    0x2f0: v2f0(0x1) = CONST 
    0x2f2: v2f2(0xa0) = CONST 
    0x2f4: v2f4(0x2) = CONST 
    0x2f6: v2f6(0x10000000000000000000000000000000000000000) = EXP v2f4(0x2), v2f2(0xa0)
    0x2f7: v2f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f6(0x10000000000000000000000000000000000000000), v2f0(0x1)
    0x2f8: v2f8 = AND v2f7(0xffffffffffffffffffffffffffffffffffffffff), v2ef
    0x2fa: MSTORE v2ed_0, v2f8
    0x2fb: v2fb(0x1) = CONST 
    0x2ff: v2ff = ADD v2ed_1, v2fb(0x1)
    0x301: v301(0x20) = CONST 
    0x303: v303 = ADD v301(0x20), v2ed_0
    0x306: v306 = GT v2e1, v303
    0x307: v307(0x2ed) = CONST 
    0x30a: JUMPI v307(0x2ed), v306

    Begin block 0x30b
    prev=[0x2b4, 0x2ed], succ=[0xb767]
    =================================
    0x1ec2: v1ec2(0xb767) = CONST 
    0x1ee2: JUMP v1ec2(0xb767)

    Begin block 0xb767
    prev=[0x30b], succ=[]
    =================================
    0xb76a: RETURNPRIVATE v19farg0, v2c3

}

function 0x317(v317arg0) private {
    Begin block 0x317
    prev=[], succ=[0xb78a]
    =================================
    0x318: v318(0x1) = CONST 
    0x31a: v31a(0xa0) = CONST 
    0x31c: v31c(0x2) = CONST 
    0x31e: v31e(0x10000000000000000000000000000000000000000) = EXP v31c(0x2), v31a(0xa0)
    0x31f: v31f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v31e(0x10000000000000000000000000000000000000000), v318(0x1)
    0x320: v320 = ADDRESS 
    0x321: v321 = AND v320, v31f(0xffffffffffffffffffffffffffffffffffffffff)
    0x322: v322 = BALANCE v321
    0x28c2: v28c2(0xb78a) = CONST 
    0x28e2: JUMP v28c2(0xb78a)

    Begin block 0xb78a
    prev=[0x317], succ=[]
    =================================
    0xb78c: RETURNPRIVATE v317arg0, v322

}

function 0x326(v326arg0) private {
    Begin block 0x326
    prev=[], succ=[0x350, 0x37e]
    =================================
    0x327: v327(0x60) = CONST 
    0x329: v329(0x1) = CONST 
    0x32c: v32c = SLOAD v329(0x1)
    0x32e: v32e(0x20) = CONST 
    0x330: v330 = MUL v32e(0x20), v32c
    0x331: v331(0x20) = CONST 
    0x333: v333 = ADD v331(0x20), v330
    0x334: v334(0x40) = CONST 
    0x336: v336 = MLOAD v334(0x40)
    0x339: v339 = ADD v336, v333
    0x33a: v33a(0x40) = CONST 
    0x33c: MSTORE v33a(0x40), v339
    0x343: MSTORE v336, v32c
    0x344: v344(0x20) = CONST 
    0x346: v346 = ADD v344(0x20), v336
    0x349: v349 = SLOAD v329(0x1)
    0x34b: v34b = ISZERO v349
    0x34c: v34c(0x37e) = CONST 
    0x34f: JUMPI v34c(0x37e), v34b

    Begin block 0x350
    prev=[0x326], succ=[0x360]
    =================================
    0x350: v350(0x20) = CONST 
    0x352: v352 = MUL v350(0x20), v349
    0x354: v354 = ADD v346, v352
    0x357: v357(0x0) = CONST 
    0x359: MSTORE v357(0x0), v329(0x1)
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c(0x0) = CONST 
    0x35e: v35e = SHA3 v35c(0x0), v35a(0x20)
    0x32c2: v32c2(0x360) = CONST 
    0x32e2: JUMP v32c2(0x360)

    Begin block 0x360
    prev=[0x350, 0x360], succ=[0x360, 0x37e]
    =================================
    0x360_0x0: v360_0 = PHI v346, v376
    0x360_0x1: v360_1 = PHI v35e, v372
    0x362: v362 = SLOAD v360_1
    0x363: v363(0x1) = CONST 
    0x365: v365(0xa0) = CONST 
    0x367: v367(0x2) = CONST 
    0x369: v369(0x10000000000000000000000000000000000000000) = EXP v367(0x2), v365(0xa0)
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v369(0x10000000000000000000000000000000000000000), v363(0x1)
    0x36b: v36b = AND v36a(0xffffffffffffffffffffffffffffffffffffffff), v362
    0x36d: MSTORE v360_0, v36b
    0x36e: v36e(0x1) = CONST 
    0x372: v372 = ADD v360_1, v36e(0x1)
    0x374: v374(0x20) = CONST 
    0x376: v376 = ADD v374(0x20), v360_0
    0x379: v379 = GT v354, v376
    0x37a: v37a(0x360) = CONST 
    0x37d: JUMPI v37a(0x360), v379

    Begin block 0x37e
    prev=[0x326, 0x360], succ=[]
    =================================
    0x387: RETURNPRIVATE v326arg0, v336

}

function 0x48d(v48darg0, v48darg1, v48darg2, v48darg3) private {
    Begin block 0x48d
    prev=[], succ=[0x4a7, 0x4ef]
    =================================
    0x490: v490 = SLOAD v48darg2
    0x493: SSTORE v48darg2, v48darg0
    0x495: v495(0x0) = CONST 
    0x497: MSTORE v495(0x0), v48darg2
    0x498: v498(0x20) = CONST 
    0x49a: v49a(0x0) = CONST 
    0x49c: v49c = SHA3 v49a(0x0), v498(0x20)
    0x49f: v49f = ADD v49c, v490
    0x4a2: v4a2 = ISZERO v48darg0
    0x4a3: v4a3(0x4ef) = CONST 
    0x4a6: JUMPI v4a3(0x4ef), v4a2

    Begin block 0x4a7
    prev=[0x48d], succ=[0x4ad]
    =================================
    0x4a8: v4a8(0x20) = CONST 
    0x4aa: v4aa = MUL v4a8(0x20), v48darg0
    0x4ac: v4ac = ADD v48darg1, v4aa
    0x46c2: v46c2(0x4ad) = CONST 
    0x46e2: JUMP v46c2(0x4ad)

    Begin block 0x4ad
    prev=[0x4a7, 0x4b6], succ=[0x4b6, 0x4ef]
    =================================
    0x4ad_0x2: v4ad_2 = PHI v4e3, v48darg1
    0x4b0: v4b0 = GT v4ac, v4ad_2
    0x4b1: v4b1 = ISZERO v4b0
    0x4b2: v4b2(0x4ef) = CONST 
    0x4b5: JUMPI v4b2(0x4ef), v4b1

    Begin block 0x4b6
    prev=[0x4ad], succ=[0x4ad]
    =================================
    0x4b6_0x1: v4b6_1 = PHI v49c, v4e9
    0x4b6_0x2: v4b6_2 = PHI v4e3, v48darg1
    0x4b7: v4b7 = MLOAD v4b6_2
    0x4b9: v4b9 = SLOAD v4b6_1
    0x4ba: v4ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4cf: v4cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v4ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d0: v4d0 = AND v4cf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v4b9
    0x4d1: v4d1(0x1) = CONST 
    0x4d3: v4d3(0xa0) = CONST 
    0x4d5: v4d5(0x2) = CONST 
    0x4d7: v4d7(0x10000000000000000000000000000000000000000) = EXP v4d5(0x2), v4d3(0xa0)
    0x4d8: v4d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d7(0x10000000000000000000000000000000000000000), v4d1(0x1)
    0x4db: v4db = AND v4b7, v4d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x4dc: v4dc = OR v4db, v4d0
    0x4de: SSTORE v4b6_1, v4dc
    0x4df: v4df(0x20) = CONST 
    0x4e3: v4e3 = ADD v4b6_2, v4df(0x20)
    0x4e5: v4e5(0x1) = CONST 
    0x4e9: v4e9 = ADD v4b6_1, v4e5(0x1)
    0x4eb: v4eb(0x4ad) = CONST 
    0x4ee: JUMP v4eb(0x4ad)

    Begin block 0x4ef
    prev=[0x48d, 0x4ad], succ=[0xb722]
    =================================
    0x4ef_0x1: v4ef_1 = PHI v49c, v4e9
    0x4f1: v4f1(0xb6ff) = CONST 
    0x4f5: v4f5(0xb722) = CONST 
    0x50c2: v50c2(0x4fb) = CONST 
    0x50e2: v50e2_0 = CALLPRIVATE v50c2(0x4fb), v4ef_1, v49f, v4f5(0xb722)

    Begin block 0xb722
    prev=[0x4ef], succ=[0xb6ff]
    =================================
    0xb724: JUMP v4f1(0xb6ff)

    Begin block 0xb6ff
    prev=[0xb722], succ=[]
    =================================
    0xb702: RETURNPRIVATE v48darg3, v48darg2

}

function 0x4fb(v4fbarg0, v4fbarg1, v4fbarg2) private {
    Begin block 0x4fb
    prev=[0x504], succ=[0x504, 0xb744]
    =================================
    0x4fb_0x0: v4fb_0 = PHI v521, v4fbarg0
    0x4fe: v4fe = GT v4fbarg1, v4fb_0
    0x4ff: v4ff = ISZERO v4fe
    0x500: v500(0xb744) = CONST 
    0x503: JUMPI v500(0xb744), v4ff

    Begin block 0x504
    prev=[0x4fb], succ=[0x4fb]
    =================================
    0x504_0x0: v504_0 = PHI v521, v4fbarg0
    0x505: v505 = SLOAD v504_0
    0x506: v506(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x51b: v51b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v506(0xffffffffffffffffffffffffffffffffffffffff)
    0x51c: v51c = AND v51b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v505
    0x51e: SSTORE v504_0, v51c
    0x51f: v51f(0x1) = CONST 
    0x521: v521 = ADD v51f(0x1), v504_0
    0x522: v522(0x4fb) = CONST 
    0x525: JUMP v522(0x4fb)

    Begin block 0x4fb
    prev=[0x504], succ=[0x504, 0xb744]
    =================================
    0x4fb_0x0: v4fb_0 = PHI v521, v4fbarg0
    0x4fe: v4fe = GT v4fbarg1, v4fb_0
    0x4ff: v4ff = ISZERO v4fe
    0x500: v500(0xb744) = CONST 
    0x503: JUMPI v500(0xb744), v4ff

    Begin block 0xb744
    prev=[0x4fb], succ=[]
    =================================
    0xb747: RETURNPRIVATE v4fbarg2, v4fbarg1

}

function fallback()() public {
    Begin block 0x82
    prev=[], succ=[]
    =================================
    0x83: v83(0x0) = CONST 
    0x86: REVERT v83(0x0), v83(0x0)

}

function manager()() public {
    Begin block 0x87
    prev=[], succ=[0x8f, 0x93]
    =================================
    0x88: v88 = CALLVALUE 
    0x8a: v8a = ISZERO v88
    0x8b: v8b(0x93) = CONST 
    0x8e: JUMPI v8b(0x93), v8a

    Begin block 0x8f
    prev=[0x87], succ=[]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x92: REVERT v8f(0x0), v8f(0x0)

    Begin block 0x93
    prev=[0x87], succ=[0x190]
    =================================
    0x95: v95(0xa1e4) = CONST 
    0x98: v98(0x190) = CONST 
    0x9b: JUMP v98(0x190)

    Begin block 0x190
    prev=[0x93], succ=[0xa1e4]
    =================================
    0x191: v191(0x0) = CONST 
    0x193: v193 = SLOAD v191(0x0)
    0x194: v194(0x1) = CONST 
    0x196: v196(0xa0) = CONST 
    0x198: v198(0x2) = CONST 
    0x19a: v19a(0x10000000000000000000000000000000000000000) = EXP v198(0x2), v196(0xa0)
    0x19b: v19b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19a(0x10000000000000000000000000000000000000000), v194(0x1)
    0x19c: v19c = AND v19b(0xffffffffffffffffffffffffffffffffffffffff), v193
    0x19e: JUMP v95(0xa1e4)

    Begin block 0xa1e4
    prev=[0x190], succ=[]
    =================================
    0xa1e5: va1e5(0x40) = CONST 
    0xa1e8: va1e8 = MLOAD va1e5(0x40)
    0xa1e9: va1e9(0x1) = CONST 
    0xa1eb: va1eb(0xa0) = CONST 
    0xa1ed: va1ed(0x2) = CONST 
    0xa1ef: va1ef(0x10000000000000000000000000000000000000000) = EXP va1ed(0x2), va1eb(0xa0)
    0xa1f0: va1f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1ef(0x10000000000000000000000000000000000000000), va1e9(0x1)
    0xa1f3: va1f3 = AND v19c, va1f0(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1f5: MSTORE va1e8, va1f3
    0xa1f6: va1f6 = MLOAD va1e5(0x40)
    0xa1fa: va1fa = SUB va1e8, va1f6
    0xa1fb: va1fb(0x20) = CONST 
    0xa1fd: va1fd = ADD va1fb(0x20), va1fa
    0xa1ff: RETURN va1f6, va1fd

}

function pickWinner()() public {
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
    prev=[0xb8], succ=[0xa21f]
    =================================
    0xc6: vc6(0xa21f) = CONST 
    0xc9: vc9(0x19f) = CONST 
    0xcc: vcc_0 = CALLPRIVATE vc9(0x19f), vc6(0xa21f)

    Begin block 0xa21f
    prev=[0xc4], succ=[0xf10xb8]
    =================================
    0xa220: va220(0x40) = CONST 
    0xa223: va223 = MLOAD va220(0x40)
    0xa224: va224(0x20) = CONST 
    0xa228: MSTORE va223, va224(0x20)
    0xa22a: va22a = MLOAD vcc_0
    0xa22d: va22d = ADD va223, va224(0x20)
    0xa22e: MSTORE va22d, va22a
    0xa230: va230 = MLOAD vcc_0
    0xa237: va237 = ADD va223, va220(0x40)
    0xa23b: va23b = ADD va224(0x20), vcc_0
    0xa23d: va23d = MUL va230, va224(0x20)
    0xa241: va241(0x0) = CONST 
    0xac14: vac14(0xf1) = CONST 
    0xac34: JUMP vac14(0xf1)

    Begin block 0xf10xb8
    prev=[0xa21f, 0xfa0xb8], succ=[0xfa0xb8, 0x1090xb8]
    =================================
    0xf10xb8_0x0: vf1b8_0 = PHI va241(0x0), vb8104
    0xf40xb8: vb8f4 = LT vf1b8_0, va23d
    0xf50xb8: vb8f5 = ISZERO vb8f4
    0xf60xb8: vb8f6(0x109) = CONST 
    0xf90xb8: JUMPI vb8f6(0x109), vb8f5

    Begin block 0xfa0xb8
    prev=[0xf10xb8], succ=[0xf10xb8]
    =================================
    0xfa0xb8_0x0: vfab8_0 = PHI va241(0x0), vb8104
    0xfc0xb8: vb8fc = ADD vfab8_0, va23b
    0xfd0xb8: vb8fd = MLOAD vb8fc
    0x1000xb8: vb8100 = ADD vfab8_0, va237
    0x1010xb8: MSTORE vb8100, vb8fd
    0x1020xb8: vb8102(0x20) = CONST 
    0x1040xb8: vb8104 = ADD vb8102(0x20), vfab8_0
    0x1050xb8: vb8105(0xf1) = CONST 
    0x1080xb8: JUMP vb8105(0xf1)

    Begin block 0x1090xb8
    prev=[0xf10xb8], succ=[]
    =================================
    0x1100xb8: vb8110 = ADD va23d, va237
    0x1150xb8: vb8115(0x40) = CONST 
    0x1170xb8: vb8117 = MLOAD vb8115(0x40)
    0x11a0xb8: vb811a = SUB vb8110, vb8117
    0x11c0xb8: RETURN vb8117, vb811a

}

