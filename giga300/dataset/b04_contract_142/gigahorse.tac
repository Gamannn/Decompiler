// ---- Gigahorse recovered facts ----
// Contract: b04_contract_142
// Public functions (8):
//   fallback()  [0x00000000]
//   maxLength()  [0xd06a89a4]
//   message()  [0xe21f37ce]
//   owner()  [0x8da5cb5b]
//   priceInWei()  [0x3c8da588]
//   set(string)  [0x4ed3885e]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(address,uint256)  [0xf3fef3a3]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// Access-guarded functions (1):
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x17b4a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x12b4a: v12b4a(0x17b4a) = CONST 
    0x12b6a: JUMPI v12b4a(0x17b4a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1854a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x3c8da588) = CONST 
    0x3c: v3c = EQ v37(0x3c8da588), v35
    0x1354a: v1354a(0x1854a) = CONST 
    0x1356a: JUMPI v1354a(0x1854a), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x18f4a]
    =================================
    0x42: v42(0x4ed3885e) = CONST 
    0x47: v47 = EQ v42(0x4ed3885e), v35
    0x13f4a: v13f4a(0x18f4a) = CONST 
    0x13f6a: JUMPI v13f4a(0x18f4a), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1994a]
    =================================
    0x4d: v4d(0x8da5cb5b) = CONST 
    0x52: v52 = EQ v4d(0x8da5cb5b), v35
    0x1494a: v1494a(0x1994a) = CONST 
    0x1496a: JUMPI v1494a(0x1994a), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1a34a]
    =================================
    0x58: v58(0xd06a89a4) = CONST 
    0x5d: v5d = EQ v58(0xd06a89a4), v35
    0x1534a: v1534a(0x1a34a) = CONST 
    0x1536a: JUMPI v1534a(0x1a34a), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1ad4a]
    =================================
    0x63: v63(0xe21f37ce) = CONST 
    0x68: v68 = EQ v63(0xe21f37ce), v35
    0x15d4a: v15d4a(0x1ad4a) = CONST 
    0x15d6a: JUMPI v15d4a(0x1ad4a), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1b74a]
    =================================
    0x6e: v6e(0xf2fde38b) = CONST 
    0x73: v73 = EQ v6e(0xf2fde38b), v35
    0x1674a: v1674a(0x1b74a) = CONST 
    0x1676a: JUMPI v1674a(0x1b74a), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x17b4a, 0x1c14a]
    =================================
    0x79: v79(0xf3fef3a3) = CONST 
    0x7e: v7e = EQ v79(0xf3fef3a3), v35
    0x1714a: v1714a(0x1c14a) = CONST 
    0x1716a: JUMPI v1714a(0x1c14a), v7e

    Begin block 0x17b4a
    prev=[0x0, 0x78], succ=[]
    =================================
    0x17b6a: v17b6a(0x83) = CONST 
    0x17b8a: CALLPRIVATE v17b6a(0x83)

    Begin block 0x1c14a
    prev=[0x78], succ=[]
    =================================
    0x1c16a: v1c16a(0x219) = CONST 
    0x1c18a: CALLPRIVATE v1c16a(0x219)

    Begin block 0x1b74a
    prev=[0x6d], succ=[]
    =================================
    0x1b76a: v1b76a(0x1e0) = CONST 
    0x1b78a: CALLPRIVATE v1b76a(0x1e0)

    Begin block 0x1ad4a
    prev=[0x62], succ=[]
    =================================
    0x1ad6a: v1ad6a(0x152) = CONST 
    0x1ad8a: CALLPRIVATE v1ad6a(0x152)

    Begin block 0x1a34a
    prev=[0x57], succ=[]
    =================================
    0x1a36a: v1a36a(0x129) = CONST 
    0x1a38a: CALLPRIVATE v1a36a(0x129)

    Begin block 0x1994a
    prev=[0x4c], succ=[]
    =================================
    0x1996a: v1996a(0xd4) = CONST 
    0x1998a: CALLPRIVATE v1996a(0xd4)

    Begin block 0x18f4a
    prev=[0x41], succ=[]
    =================================
    0x18f6a: v18f6a(0xb1) = CONST 
    0x18f8a: CALLPRIVATE v18f6a(0xb1)

    Begin block 0x1854a
    prev=[0xd], succ=[]
    =================================
    0x1856a: v1856a(0x88) = CONST 
    0x1858a: CALLPRIVATE v1856a(0x88)

}

function maxLength()() public {
    Begin block 0x129
    prev=[], succ=[0x130, 0x134]
    =================================
    0x12a: v12a = CALLVALUE 
    0x12b: v12b = ISZERO v12a
    0x12c: v12c(0x134) = CONST 
    0x12f: JUMPI v12c(0x134), v12b

    Begin block 0x130
    prev=[0x129], succ=[]
    =================================
    0x130: v130(0x0) = CONST 
    0x133: REVERT v130(0x0), v130(0x0)

    Begin block 0x134
    prev=[0x129], succ=[0x369]
    =================================
    0x135: v135(0x13c) = CONST 
    0x138: v138(0x369) = CONST 
    0x13b: JUMP v138(0x369)

    Begin block 0x369
    prev=[0x134], succ=[0x13c]
    =================================
    0x36a: v36a(0x3) = CONST 
    0x36c: v36c = SLOAD v36a(0x3)
    0x36e: JUMP v135(0x13c)

    Begin block 0x13c
    prev=[0x369], succ=[]
    =================================
    0x13d: v13d(0x40) = CONST 
    0x13f: v13f = MLOAD v13d(0x40)
    0x143: MSTORE v13f, v36c
    0x144: v144(0x20) = CONST 
    0x146: v146 = ADD v144(0x20), v13f
    0x14a: v14a(0x40) = CONST 
    0x14c: v14c = MLOAD v14a(0x40)
    0x14f: v14f = SUB v146, v14c
    0x151: RETURN v14c, v14f

}

function message()() public {
    Begin block 0x152
    prev=[], succ=[0x159, 0x15d]
    =================================
    0x153: v153 = CALLVALUE 
    0x154: v154 = ISZERO v153
    0x155: v155(0x15d) = CONST 
    0x158: JUMPI v155(0x15d), v154

    Begin block 0x159
    prev=[0x152], succ=[]
    =================================
    0x159: v159(0x0) = CONST 
    0x15c: REVERT v159(0x0), v159(0x0)

    Begin block 0x15d
    prev=[0x152], succ=[0x165]
    =================================
    0x15e: v15e(0x165) = CONST 
    0x161: v161(0x36f) = CONST 
    0x164: v164_0, v164_1 = CALLPRIVATE v161(0x36f), v15e(0x165)

    Begin block 0x165
    prev=[0x15d], succ=[0x18a]
    =================================
    0x166: v166(0x40) = CONST 
    0x168: v168 = MLOAD v166(0x40)
    0x16b: v16b(0x20) = CONST 
    0x16d: v16d = ADD v16b(0x20), v168
    0x170: v170 = SUB v16d, v168
    0x172: MSTORE v168, v170
    0x176: v176 = MLOAD v164_0
    0x178: MSTORE v16d, v176
    0x179: v179(0x20) = CONST 
    0x17b: v17b = ADD v179(0x20), v16d
    0x17f: v17f = MLOAD v164_0
    0x181: v181(0x20) = CONST 
    0x183: v183 = ADD v181(0x20), v164_0
    0x188: v188(0x0) = CONST 
    0xe70: ve70(0x18a) = CONST 
    0xe90: JUMP ve70(0x18a)

    Begin block 0x18a
    prev=[0x165, 0x193], succ=[0x193, 0x1a5]
    =================================
    0x18a_0x0: v18a_0 = PHI v188(0x0), v19e
    0x18d: v18d = LT v18a_0, v17f
    0x18e: v18e = ISZERO v18d
    0x18f: v18f(0x1a5) = CONST 
    0x192: JUMPI v18f(0x1a5), v18e

    Begin block 0x193
    prev=[0x18a], succ=[0x18a]
    =================================
    0x193_0x0: v193_0 = PHI v188(0x0), v19e
    0x195: v195 = ADD v183, v193_0
    0x196: v196 = MLOAD v195
    0x199: v199 = ADD v17b, v193_0
    0x19a: MSTORE v199, v196
    0x19b: v19b(0x20) = CONST 
    0x19e: v19e = ADD v193_0, v19b(0x20)
    0x1a1: v1a1(0x18a) = CONST 
    0x1a4: JUMP v1a1(0x18a)

    Begin block 0x1a5
    prev=[0x18a], succ=[0x1b9, 0x1d2]
    =================================
    0x1ae: v1ae = ADD v17f, v17b
    0x1b0: v1b0(0x1f) = CONST 
    0x1b2: v1b2 = AND v1b0(0x1f), v17f
    0x1b4: v1b4 = ISZERO v1b2
    0x1b5: v1b5(0x1d2) = CONST 
    0x1b8: JUMPI v1b5(0x1d2), v1b4

    Begin block 0x1b9
    prev=[0x1a5], succ=[0x1d2]
    =================================
    0x1bb: v1bb = SUB v1ae, v1b2
    0x1bd: v1bd = MLOAD v1bb
    0x1be: v1be(0x1) = CONST 
    0x1c1: v1c1(0x20) = CONST 
    0x1c3: v1c3 = SUB v1c1(0x20), v1b2
    0x1c4: v1c4(0x100) = CONST 
    0x1c7: v1c7 = EXP v1c4(0x100), v1c3
    0x1c8: v1c8 = SUB v1c7, v1be(0x1)
    0x1c9: v1c9 = NOT v1c8
    0x1ca: v1ca = AND v1c9, v1bd
    0x1cc: MSTORE v1bb, v1ca
    0x1cd: v1cd(0x20) = CONST 
    0x1cf: v1cf = ADD v1cd(0x20), v1bb
    0x1870: v1870(0x1d2) = CONST 
    0x1890: JUMP v1870(0x1d2)

    Begin block 0x1d2
    prev=[0x1a5, 0x1b9], succ=[]
    =================================
    0x1d2_0x1: v1d2_1 = PHI v1ae, v1cf
    0x1d8: v1d8(0x40) = CONST 
    0x1da: v1da = MLOAD v1d8(0x40)
    0x1dd: v1dd = SUB v1d2_1, v1da
    0x1df: RETURN v1da, v1dd

}

function transferOwnership(address)() public {
    Begin block 0x1e0
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e1: v1e1 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e1
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1e0], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1e0], succ=[0x40d]
    =================================
    0x1ec: v1ec(0x217) = CONST 
    0x1ef: v1ef(0x4) = CONST 
    0x1f3: v1f3 = CALLDATALOAD v1ef(0x4)
    0x1f4: v1f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x209: v209 = AND v1f4(0xffffffffffffffffffffffffffffffffffffffff), v1f3
    0x20b: v20b(0x20) = CONST 
    0x20d: v20d(0x24) = ADD v20b(0x20), v1ef(0x4)
    0x213: v213(0x40d) = CONST 
    0x216: JUMP v213(0x40d)

    Begin block 0x40d
    prev=[0x1eb], succ=[0x464, 0x468]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x412: v412 = SLOAD v40e(0x0)
    0x414: v414(0x100) = CONST 
    0x417: v417(0x1) = EXP v414(0x100), v40e(0x0)
    0x419: v419 = DIV v412, v417(0x1)
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42f: v42f = AND v41a(0xffffffffffffffffffffffffffffffffffffffff), v419
    0x430: v430(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x445: v445 = AND v430(0xffffffffffffffffffffffffffffffffffffffff), v42f
    0x446: v446 = CALLER 
    0x447: v447(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x45c: v45c = AND v447(0xffffffffffffffffffffffffffffffffffffffff), v446
    0x45d: v45d = EQ v45c, v445
    0x45e: v45e = ISZERO v45d
    0x45f: v45f = ISZERO v45e
    0x460: v460(0x468) = CONST 
    0x463: JUMPI v460(0x468), v45f

    Begin block 0x464
    prev=[0x40d], succ=[]
    =================================
    0x464: v464(0x0) = CONST 
    0x467: REVERT v464(0x0), v464(0x0)

    Begin block 0x468
    prev=[0x40d], succ=[0x4a0, 0x4a4]
    =================================
    0x469: v469(0x0) = CONST 
    0x46b: v46b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x480: v480(0x0) = AND v46b(0xffffffffffffffffffffffffffffffffffffffff), v469(0x0)
    0x482: v482(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x497: v497 = AND v482(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x498: v498 = EQ v497, v480(0x0)
    0x499: v499 = ISZERO v498
    0x49a: v49a = ISZERO v499
    0x49b: v49b = ISZERO v49a
    0x49c: v49c(0x4a4) = CONST 
    0x49f: JUMPI v49c(0x4a4), v49b

    Begin block 0x4a0
    prev=[0x468], succ=[]
    =================================
    0x4a0: v4a0(0x0) = CONST 
    0x4a3: REVERT v4a0(0x0), v4a0(0x0)

    Begin block 0x4a4
    prev=[0x468], succ=[0x217]
    =================================
    0x4a6: v4a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bb: v4bb = AND v4a6(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x4bc: v4bc(0x0) = CONST 
    0x4c0: v4c0 = SLOAD v4bc(0x0)
    0x4c2: v4c2(0x100) = CONST 
    0x4c5: v4c5(0x1) = EXP v4c2(0x100), v4bc(0x0)
    0x4c7: v4c7 = DIV v4c0, v4c5(0x1)
    0x4c8: v4c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4dd: v4dd = AND v4c8(0xffffffffffffffffffffffffffffffffffffffff), v4c7
    0x4de: v4de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f3: v4f3 = AND v4de(0xffffffffffffffffffffffffffffffffffffffff), v4dd
    0x4f4: v4f4(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x515: v515(0x40) = CONST 
    0x517: v517 = MLOAD v515(0x40)
    0x518: v518(0x40) = CONST 
    0x51a: v51a = MLOAD v518(0x40)
    0x51d: v51d = SUB v517, v51a
    0x51f: LOG3 v51a, v51d, v4f4(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v4f3, v4bb
    0x521: v521(0x0) = CONST 
    0x524: v524(0x100) = CONST 
    0x527: v527(0x1) = EXP v524(0x100), v521(0x0)
    0x529: v529 = SLOAD v521(0x0)
    0x52b: v52b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x540: v540(0xffffffffffffffffffffffffffffffffffffffff) = MUL v52b(0xffffffffffffffffffffffffffffffffffffffff), v527(0x1)
    0x541: v541(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v540(0xffffffffffffffffffffffffffffffffffffffff)
    0x542: v542 = AND v541(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v529
    0x545: v545(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55a: v55a = AND v545(0xffffffffffffffffffffffffffffffffffffffff), v209
    0x55b: v55b = MUL v55a, v527(0x1)
    0x55c: v55c = OR v55b, v542
    0x55e: SSTORE v521(0x0), v55c
    0x561: JUMP v1ec(0x217)

    Begin block 0x217
    prev=[0x4a4], succ=[]
    =================================
    0x218: STOP 

}

function withdraw(address,uint256)() public {
    Begin block 0x219
    prev=[], succ=[0x220, 0x224]
    =================================
    0x21a: v21a = CALLVALUE 
    0x21b: v21b = ISZERO v21a
    0x21c: v21c(0x224) = CONST 
    0x21f: JUMPI v21c(0x224), v21b

    Begin block 0x220
    prev=[0x219], succ=[]
    =================================
    0x220: v220(0x0) = CONST 
    0x223: REVERT v220(0x0), v220(0x0)

    Begin block 0x224
    prev=[0x219], succ=[0x259]
    =================================
    0x225: v225(0x259) = CONST 
    0x228: v228(0x4) = CONST 
    0x22c: v22c = CALLDATALOAD v228(0x4)
    0x22d: v22d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x242: v242 = AND v22d(0xffffffffffffffffffffffffffffffffffffffff), v22c
    0x244: v244(0x20) = CONST 
    0x246: v246(0x24) = ADD v244(0x20), v228(0x4)
    0x24b: v24b = CALLDATALOAD v246(0x24)
    0x24d: v24d(0x20) = CONST 
    0x24f: v24f(0x44) = ADD v24d(0x20), v246(0x24)
    0x255: v255(0x562) = CONST 
    0x258: CALLPRIVATE v255(0x562), v24b, v242, v225(0x259)

    Begin block 0x259
    prev=[0x224], succ=[]
    =================================
    0x25a: STOP 

}

function 0x261(v261arg0, v261arg1, v261arg2) private {
    Begin block 0x261
    prev=[], succ=[0x270, 0x274]
    =================================
    0x262: v262(0x0) = CONST 
    0x264: v264(0x2) = CONST 
    0x266: v266 = SLOAD v264(0x2)
    0x267: v267 = CALLVALUE 
    0x268: v268 = LT v267, v266
    0x269: v269 = ISZERO v268
    0x26a: v26a = ISZERO v269
    0x26b: v26b = ISZERO v26a
    0x26c: v26c(0x274) = CONST 
    0x26f: JUMPI v26c(0x274), v26b

    Begin block 0x270
    prev=[0x261], succ=[]
    =================================
    0x270: v270(0x0) = CONST 
    0x273: REVERT v270(0x0), v270(0x0)

    Begin block 0x274
    prev=[0x261], succ=[0x284, 0x288]
    =================================
    0x275: v275(0x3) = CONST 
    0x277: v277 = SLOAD v275(0x3)
    0x27c: v27c = GT v261arg0, v277
    0x27d: v27d = ISZERO v27c
    0x27e: v27e = ISZERO v27d
    0x27f: v27f = ISZERO v27e
    0x280: v280(0x288) = CONST 
    0x283: JUMPI v280(0x288), v27f

    Begin block 0x284
    prev=[0x274], succ=[]
    =================================
    0x284: v284(0x0) = CONST 
    0x287: REVERT v284(0x0), v284(0x0)

    Begin block 0x288
    prev=[0x274], succ=[0x33e]
    =================================
    0x289: v289(0x2) = CONST 
    0x28c: v28c = SLOAD v289(0x2)
    0x28d: v28d = MUL v28c, v289(0x2)
    0x290: v290(0xdcdb622b32e702624deefa35e206d468607329da1fd2eace4af76661b6a96dd8) = CONST 
    0x2b3: v2b3(0x2) = CONST 
    0x2b5: v2b5 = SLOAD v2b3(0x2)
    0x2b7: v2b7 = CALLER 
    0x2b8: v2b8(0x40) = CONST 
    0x2ba: v2ba = MLOAD v2b8(0x40)
    0x2bd: v2bd(0x20) = CONST 
    0x2bf: v2bf = ADD v2bd(0x20), v2ba
    0x2c2: MSTORE v2bf, v2b5
    0x2c3: v2c3(0x20) = CONST 
    0x2c5: v2c5 = ADD v2c3(0x20), v2bf
    0x2c8: MSTORE v2c5, v28d
    0x2c9: v2c9(0x20) = CONST 
    0x2cb: v2cb = ADD v2c9(0x20), v2c5
    0x2cd: v2cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e2: v2e2 = AND v2cd(0xffffffffffffffffffffffffffffffffffffffff), v2b7
    0x2e3: v2e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f8: v2f8 = AND v2e3(0xffffffffffffffffffffffffffffffffffffffff), v2e2
    0x2fa: MSTORE v2cb, v2f8
    0x2fb: v2fb(0x20) = CONST 
    0x2fd: v2fd = ADD v2fb(0x20), v2cb
    0x300: v300 = SUB v2fd, v2ba
    0x302: MSTORE v2ba, v300
    0x308: MSTORE v2fd, v261arg0
    0x309: v309(0x20) = CONST 
    0x30b: v30b = ADD v309(0x20), v2fd
    0x311: CALLDATACOPY v30b, v261arg1, v261arg0
    0x313: v313 = ADD v30b, v261arg0
    0x31f: v31f(0x40) = CONST 
    0x321: v321 = MLOAD v31f(0x40)
    0x324: v324 = SUB v313, v321
    0x326: LOG1 v321, v324, v290(0xdcdb622b32e702624deefa35e206d468607329da1fd2eace4af76661b6a96dd8)
    0x328: v328(0x2) = CONST 
    0x32c: SSTORE v328(0x2), v28d
    0x330: v330(0x1) = CONST 
    0x334: v334(0x33e) = CONST 
    0x33a: v33a(0x663) = CONST 
    0x33d: v33d_0 = CALLPRIVATE v33a(0x663), v261arg0, v261arg1, v330(0x1), v334(0x33e)

    Begin block 0x33e
    prev=[0x288], succ=[]
    =================================
    0x343: RETURNPRIVATE v261arg2

}

function 0x36f(v36farg0) private {
    Begin block 0x36f
    prev=[], succ=[0x3bf, 0x9540]
    =================================
    0x370: v370(0x1) = CONST 
    0x373: v373 = SLOAD v370(0x1)
    0x374: v374(0x1) = CONST 
    0x377: v377(0x1) = CONST 
    0x379: v379 = AND v377(0x1), v373
    0x37a: v37a = ISZERO v379
    0x37b: v37b(0x100) = CONST 
    0x37e: v37e = MUL v37b(0x100), v37a
    0x37f: v37f = SUB v37e, v374(0x1)
    0x380: v380 = AND v37f, v373
    0x381: v381(0x2) = CONST 
    0x384: v384 = DIV v380, v381(0x2)
    0x386: v386(0x1f) = CONST 
    0x388: v388 = ADD v386(0x1f), v384
    0x389: v389(0x20) = CONST 
    0x38d: v38d = DIV v388, v389(0x20)
    0x38e: v38e = MUL v38d, v389(0x20)
    0x38f: v38f(0x20) = CONST 
    0x391: v391 = ADD v38f(0x20), v38e
    0x392: v392(0x40) = CONST 
    0x394: v394 = MLOAD v392(0x40)
    0x397: v397 = ADD v394, v391
    0x398: v398(0x40) = CONST 
    0x39a: MSTORE v398(0x40), v397
    0x3a1: MSTORE v394, v384
    0x3a2: v3a2(0x20) = CONST 
    0x3a4: v3a4 = ADD v3a2(0x20), v394
    0x3a7: v3a7 = SLOAD v370(0x1)
    0x3a8: v3a8(0x1) = CONST 
    0x3ab: v3ab(0x1) = CONST 
    0x3ad: v3ad = AND v3ab(0x1), v3a7
    0x3ae: v3ae = ISZERO v3ad
    0x3af: v3af(0x100) = CONST 
    0x3b2: v3b2 = MUL v3af(0x100), v3ae
    0x3b3: v3b3 = SUB v3b2, v3a8(0x1)
    0x3b4: v3b4 = AND v3b3, v3a7
    0x3b5: v3b5(0x2) = CONST 
    0x3b8: v3b8 = DIV v3b4, v3b5(0x2)
    0x3ba: v3ba = ISZERO v3b8
    0x3bb: v3bb(0x9540) = CONST 
    0x3be: JUMPI v3bb(0x9540), v3ba

    Begin block 0x3bf
    prev=[0x36f], succ=[0x3c7, 0x3da]
    =================================
    0x3c0: v3c0(0x1f) = CONST 
    0x3c2: v3c2 = LT v3c0(0x1f), v3b8
    0x3c3: v3c3(0x3da) = CONST 
    0x3c6: JUMPI v3c3(0x3da), v3c2

    Begin block 0x3c7
    prev=[0x3bf], succ=[0x9567]
    =================================
    0x3c7: v3c7(0x100) = CONST 
    0x3cc: v3cc = SLOAD v370(0x1)
    0x3cd: v3cd = DIV v3cc, v3c7(0x100)
    0x3ce: v3ce = MUL v3cd, v3c7(0x100)
    0x3d0: MSTORE v3a4, v3ce
    0x3d2: v3d2(0x20) = CONST 
    0x3d4: v3d4 = ADD v3d2(0x20), v3a4
    0x3d6: v3d6(0x9567) = CONST 
    0x3d9: JUMP v3d6(0x9567)

    Begin block 0x9567
    prev=[0x3c7], succ=[]
    =================================
    0x956e: RETURNPRIVATE v36farg0, v394, v36farg0

    Begin block 0x3da
    prev=[0x3bf], succ=[0x3e8]
    =================================
    0x3dc: v3dc = ADD v3a4, v3b8
    0x3df: v3df(0x0) = CONST 
    0x3e1: MSTORE v3df(0x0), v370(0x1)
    0x3e2: v3e2(0x20) = CONST 
    0x3e4: v3e4(0x0) = CONST 
    0x3e6: v3e6 = SHA3 v3e4(0x0), v3e2(0x20)
    0x2270: v2270(0x3e8) = CONST 
    0x2290: JUMP v2270(0x3e8)

    Begin block 0x3e8
    prev=[0x3da, 0x3e8], succ=[0x3e8, 0x3fc]
    =================================
    0x3e8_0x0: v3e8_0 = PHI v3a4, v3f4
    0x3e8_0x1: v3e8_1 = PHI v3e6, v3f0
    0x3ea: v3ea = SLOAD v3e8_1
    0x3ec: MSTORE v3e8_0, v3ea
    0x3ee: v3ee(0x1) = CONST 
    0x3f0: v3f0 = ADD v3ee(0x1), v3e8_1
    0x3f2: v3f2(0x20) = CONST 
    0x3f4: v3f4 = ADD v3f2(0x20), v3e8_0
    0x3f7: v3f7 = GT v3dc, v3f4
    0x3f8: v3f8(0x3e8) = CONST 
    0x3fb: JUMPI v3f8(0x3e8), v3f7

    Begin block 0x3fc
    prev=[0x3e8], succ=[0x958e]
    =================================
    0x3fe: v3fe = SUB v3f4, v3dc
    0x3ff: v3ff(0x1f) = CONST 
    0x401: v401 = AND v3ff(0x1f), v3fe
    0x403: v403 = ADD v3dc, v401
    0x2c70: v2c70(0x958e) = CONST 
    0x2c90: JUMP v2c70(0x958e)

    Begin block 0x958e
    prev=[0x3fc], succ=[]
    =================================
    0x9595: RETURNPRIVATE v36farg0, v394, v36farg0

    Begin block 0x9540
    prev=[0x36f], succ=[]
    =================================
    0x9547: RETURNPRIVATE v36farg0, v394, v36farg0

}

function 0x562(v562arg0, v562arg1, v562arg2) private {
    Begin block 0x562
    prev=[], succ=[0x5b9, 0x5bd]
    =================================
    0x563: v563(0x0) = CONST 
    0x567: v567 = SLOAD v563(0x0)
    0x569: v569(0x100) = CONST 
    0x56c: v56c(0x1) = EXP v569(0x100), v563(0x0)
    0x56e: v56e = DIV v567, v56c(0x1)
    0x56f: v56f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x584: v584 = AND v56f(0xffffffffffffffffffffffffffffffffffffffff), v56e
    0x585: v585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x59a: v59a = AND v585(0xffffffffffffffffffffffffffffffffffffffff), v584
    0x59b: v59b = CALLER 
    0x59c: v59c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b1: v5b1 = AND v59c(0xffffffffffffffffffffffffffffffffffffffff), v59b
    0x5b2: v5b2 = EQ v5b1, v59a
    0x5b3: v5b3 = ISZERO v5b2
    0x5b4: v5b4 = ISZERO v5b3
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x562], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x562], succ=[0x5df, 0x5e3]
    =================================
    0x5bf: v5bf = ADDRESS 
    0x5c0: v5c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d5: v5d5 = AND v5c0(0xffffffffffffffffffffffffffffffffffffffff), v5bf
    0x5d6: v5d6 = BALANCE v5d5
    0x5d7: v5d7 = LT v5d6, v562arg0
    0x5d8: v5d8 = ISZERO v5d7
    0x5d9: v5d9 = ISZERO v5d8
    0x5da: v5da = ISZERO v5d9
    0x5db: v5db(0x5e3) = CONST 
    0x5de: JUMPI v5db(0x5e3), v5da

    Begin block 0x5df
    prev=[0x5bd], succ=[]
    =================================
    0x5df: v5df(0x0) = CONST 
    0x5e2: REVERT v5df(0x0), v5df(0x0)

    Begin block 0x5e3
    prev=[0x5bd], succ=[0x61b, 0x61f]
    =================================
    0x5e4: v5e4(0x0) = CONST 
    0x5e6: v5e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5fb: v5fb(0x0) = AND v5e6(0xffffffffffffffffffffffffffffffffffffffff), v5e4(0x0)
    0x5fd: v5fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x612: v612 = AND v5fd(0xffffffffffffffffffffffffffffffffffffffff), v562arg1
    0x613: v613 = EQ v612, v5fb(0x0)
    0x614: v614 = ISZERO v613
    0x615: v615 = ISZERO v614
    0x616: v616 = ISZERO v615
    0x617: v617(0x61f) = CONST 
    0x61a: JUMPI v617(0x61f), v616

    Begin block 0x61b
    prev=[0x5e3], succ=[]
    =================================
    0x61b: v61b(0x0) = CONST 
    0x61e: REVERT v61b(0x0), v61b(0x0)

    Begin block 0x61f
    prev=[0x5e3], succ=[0x65b, 0x65f]
    =================================
    0x621: v621(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x636: v636 = AND v621(0xffffffffffffffffffffffffffffffffffffffff), v562arg1
    0x637: v637(0x8fc) = CONST 
    0x63d: v63d = ISZERO v562arg0
    0x63e: v63e = MUL v63d, v637(0x8fc)
    0x640: v640(0x40) = CONST 
    0x642: v642 = MLOAD v640(0x40)
    0x643: v643(0x0) = CONST 
    0x645: v645(0x40) = CONST 
    0x647: v647 = MLOAD v645(0x40)
    0x64a: v64a = SUB v642, v647
    0x64f: v64f = CALL v63e, v636, v562arg0, v647, v64a, v647, v643(0x0)
    0x655: v655 = ISZERO v64f
    0x656: v656 = ISZERO v655
    0x657: v657(0x65f) = CONST 
    0x65a: JUMPI v657(0x65f), v656

    Begin block 0x65b
    prev=[0x61f], succ=[]
    =================================
    0x65b: v65b(0x0) = CONST 
    0x65e: REVERT v65b(0x0), v65b(0x0)

    Begin block 0x65f
    prev=[0x61f], succ=[]
    =================================
    0x662: RETURNPRIVATE v562arg2

}

function 0x663(v663arg0, v663arg1, v663arg2, v663arg3) private {
    Begin block 0x663
    prev=[], succ=[0x694, 0x6a4]
    =================================
    0x666: v666 = SLOAD v663arg2
    0x667: v667(0x1) = CONST 
    0x66a: v66a(0x1) = CONST 
    0x66c: v66c = AND v66a(0x1), v666
    0x66d: v66d = ISZERO v66c
    0x66e: v66e(0x100) = CONST 
    0x671: v671 = MUL v66e(0x100), v66d
    0x672: v672 = SUB v671, v667(0x1)
    0x673: v673 = AND v672, v666
    0x674: v674(0x2) = CONST 
    0x677: v677 = DIV v673, v674(0x2)
    0x679: v679(0x0) = CONST 
    0x67b: MSTORE v679(0x0), v663arg2
    0x67c: v67c(0x20) = CONST 
    0x67e: v67e(0x0) = CONST 
    0x680: v680 = SHA3 v67e(0x0), v67c(0x20)
    0x682: v682(0x1f) = CONST 
    0x684: v684 = ADD v682(0x1f), v677
    0x685: v685(0x20) = CONST 
    0x688: v688 = DIV v684, v685(0x20)
    0x68a: v68a = ADD v680, v688
    0x68d: v68d(0x1f) = CONST 
    0x68f: v68f = LT v68d(0x1f), v663arg0
    0x690: v690(0x6a4) = CONST 
    0x693: JUMPI v690(0x6a4), v68f

    Begin block 0x694
    prev=[0x663], succ=[0x6d2]
    =================================
    0x695: v695 = CALLDATALOAD v663arg1
    0x696: v696(0xff) = CONST 
    0x698: v698(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v696(0xff)
    0x699: v699 = AND v698(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v695
    0x69c: v69c = ADD v663arg0, v663arg0
    0x69d: v69d = OR v69c, v699
    0x69f: SSTORE v663arg2, v69d
    0x6a0: v6a0(0x6d2) = CONST 
    0x6a3: JUMP v6a0(0x6d2)

    Begin block 0x6d2
    prev=[0x6a4, 0x694, 0x6d1], succ=[0x6df]
    =================================
    0x6d2_0x1: v6d2_1 = PHI v680, v6cb
    0x6d6: v6d6(0x6df) = CONST 
    0x6db: v6db(0x6e3) = CONST 
    0x6de: v6de_0 = CALLPRIVATE v6db(0x6e3), v6d2_1, v68a, v6d6(0x6df)

    Begin block 0x6df
    prev=[0x6d2], succ=[]
    =================================
    0x6e2: RETURNPRIVATE v663arg3, v663arg2

    Begin block 0x6a4
    prev=[0x663], succ=[0x6b3, 0x6d2]
    =================================
    0x6a7: v6a7 = ADD v663arg0, v663arg0
    0x6a8: v6a8(0x1) = CONST 
    0x6aa: v6aa = ADD v6a8(0x1), v6a7
    0x6ac: SSTORE v663arg2, v6aa
    0x6ae: v6ae = ISZERO v663arg0
    0x6af: v6af(0x6d2) = CONST 
    0x6b2: JUMPI v6af(0x6d2), v6ae

    Begin block 0x6b3
    prev=[0x6a4], succ=[0x6b6]
    =================================
    0x6b5: v6b5 = ADD v663arg1, v663arg0
    0x3670: v3670(0x6b6) = CONST 
    0x3690: JUMP v3670(0x6b6)

    Begin block 0x6b6
    prev=[0x6b3, 0x6bf], succ=[0x6bf, 0x6d1]
    =================================
    0x6b6_0x2: v6b6_2 = PHI v6c6, v663arg1
    0x6b9: v6b9 = GT v6b5, v6b6_2
    0x6ba: v6ba = ISZERO v6b9
    0x6bb: v6bb(0x6d1) = CONST 
    0x6be: JUMPI v6bb(0x6d1), v6ba

    Begin block 0x6bf
    prev=[0x6b6], succ=[0x6b6]
    =================================
    0x6bf_0x1: v6bf_1 = PHI v680, v6cb
    0x6bf_0x2: v6bf_2 = PHI v6c6, v663arg1
    0x6c0: v6c0 = CALLDATALOAD v6bf_2
    0x6c2: SSTORE v6bf_1, v6c0
    0x6c4: v6c4(0x20) = CONST 
    0x6c6: v6c6 = ADD v6c4(0x20), v6bf_2
    0x6c9: v6c9(0x1) = CONST 
    0x6cb: v6cb = ADD v6c9(0x1), v6bf_1
    0x6cd: v6cd(0x6b6) = CONST 
    0x6d0: JUMP v6cd(0x6b6)

    Begin block 0x6d1
    prev=[0x6b6], succ=[0x6d2]
    =================================
    0x4070: v4070(0x6d2) = CONST 
    0x4090: JUMP v4070(0x6d2)

}

function 0x6e3(v6e3arg0, v6e3arg1, v6e3arg2) private {
    Begin block 0x6e3
    prev=[], succ=[0x705]
    =================================
    0x6e4: v6e4(0x705) = CONST 
    0x4a70: v4a70(0x6e9) = CONST 
    0x4a90: v4a90_0 = CALLPRIVATE v4a70(0x6e9), v6e3arg0, v6e3arg1, v6e4(0x705)

    Begin block 0x705
    prev=[0x6e3], succ=[]
    =================================
    0x707: RETURNPRIVATE v6e3arg2, v4a90_0

}

function 0x6e9(v6e9arg0, v6e9arg1, v6e9arg2) private {
    Begin block 0x6e9
    prev=[0x6f2], succ=[0x6f2, 0x701]
    =================================
    0x6e9_0x0: v6e9_0 = PHI v6fc, v6e9arg0
    0x6ec: v6ec = GT v6e9arg1, v6e9_0
    0x6ed: v6ed = ISZERO v6ec
    0x6ee: v6ee(0x701) = CONST 
    0x6f1: JUMPI v6ee(0x701), v6ed

    Begin block 0x6f2
    prev=[0x6e9], succ=[0x6e9]
    =================================
    0x6f2: v6f2(0x0) = CONST 
    0x6f2_0x0: v6f2_0 = PHI v6fc, v6e9arg0
    0x6f5: v6f5(0x0) = CONST 
    0x6f8: SSTORE v6f2_0, v6f5(0x0)
    0x6fa: v6fa(0x1) = CONST 
    0x6fc: v6fc = ADD v6fa(0x1), v6f2_0
    0x6fd: v6fd(0x6e9) = CONST 
    0x700: JUMP v6fd(0x6e9)

    Begin block 0x6e9
    prev=[0x6f2], succ=[0x6f2, 0x701]
    =================================
    0x6e9_0x0: v6e9_0 = PHI v6fc, v6e9arg0
    0x6ec: v6ec = GT v6e9arg1, v6e9_0
    0x6ed: v6ed = ISZERO v6ec
    0x6ee: v6ee(0x701) = CONST 
    0x6f1: JUMPI v6ee(0x701), v6ed

    Begin block 0x701
    prev=[0x6e9], succ=[]
    =================================
    0x704: RETURNPRIVATE v6e9arg2, v6e9arg1

}

function fallback()() public {
    Begin block 0x83
    prev=[], succ=[]
    =================================
    0x84: v84(0x0) = CONST 
    0x87: REVERT v84(0x0), v84(0x0)

}

function priceInWei()() public {
    Begin block 0x88
    prev=[], succ=[0x8f, 0x93]
    =================================
    0x89: v89 = CALLVALUE 
    0x8a: v8a = ISZERO v89
    0x8b: v8b(0x93) = CONST 
    0x8e: JUMPI v8b(0x93), v8a

    Begin block 0x8f
    prev=[0x88], succ=[]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x92: REVERT v8f(0x0), v8f(0x0)

    Begin block 0x93
    prev=[0x88], succ=[0x25b]
    =================================
    0x94: v94(0x9b) = CONST 
    0x97: v97(0x25b) = CONST 
    0x9a: JUMP v97(0x25b)

    Begin block 0x25b
    prev=[0x93], succ=[0x9b]
    =================================
    0x25c: v25c(0x2) = CONST 
    0x25e: v25e = SLOAD v25c(0x2)
    0x260: JUMP v94(0x9b)

    Begin block 0x9b
    prev=[0x25b], succ=[]
    =================================
    0x9c: v9c(0x40) = CONST 
    0x9e: v9e = MLOAD v9c(0x40)
    0xa2: MSTORE v9e, v25e
    0xa3: va3(0x20) = CONST 
    0xa5: va5 = ADD va3(0x20), v9e
    0xa9: va9(0x40) = CONST 
    0xab: vab = MLOAD va9(0x40)
    0xae: vae = SUB va5, vab
    0xb0: RETURN vab, vae

}

function set(string)() public {
    Begin block 0xb1
    prev=[], succ=[0xd2]
    =================================
    0xb2: vb2(0xd2) = CONST 
    0xb5: vb5(0x4) = CONST 
    0xb9: vb9 = CALLDATALOAD vb5(0x4)
    0xbb: vbb(0x20) = CONST 
    0xbd: vbd(0x24) = ADD vbb(0x20), vb5(0x4)
    0xc0: vc0 = ADD vb5(0x4), vb9
    0xc2: vc2 = CALLDATALOAD vc0
    0xc4: vc4(0x20) = CONST 
    0xc6: vc6 = ADD vc4(0x20), vc0
    0xce: vce(0x261) = CONST 
    0xd1: CALLPRIVATE vce(0x261), vc2, vc6, vb2(0xd2)

    Begin block 0xd2
    prev=[0xb1], succ=[]
    =================================
    0xd3: STOP 

}

function owner()() public {
    Begin block 0xd4
    prev=[], succ=[0xdb, 0xdf]
    =================================
    0xd5: vd5 = CALLVALUE 
    0xd6: vd6 = ISZERO vd5
    0xd7: vd7(0xdf) = CONST 
    0xda: JUMPI vd7(0xdf), vd6

    Begin block 0xdb
    prev=[0xd4], succ=[]
    =================================
    0xdb: vdb(0x0) = CONST 
    0xde: REVERT vdb(0x0), vdb(0x0)

    Begin block 0xdf
    prev=[0xd4], succ=[0x344]
    =================================
    0xe0: ve0(0xe7) = CONST 
    0xe3: ve3(0x344) = CONST 
    0xe6: JUMP ve3(0x344)

    Begin block 0x344
    prev=[0xdf], succ=[0xe7]
    =================================
    0x345: v345(0x0) = CONST 
    0x349: v349 = SLOAD v345(0x0)
    0x34b: v34b(0x100) = CONST 
    0x34e: v34e(0x1) = EXP v34b(0x100), v345(0x0)
    0x350: v350 = DIV v349, v34e(0x1)
    0x351: v351(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x366: v366 = AND v351(0xffffffffffffffffffffffffffffffffffffffff), v350
    0x368: JUMP ve0(0xe7)

    Begin block 0xe7
    prev=[0x344], succ=[]
    =================================
    0xe8: ve8(0x40) = CONST 
    0xea: vea = MLOAD ve8(0x40)
    0xed: ved(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102: v102 = AND ved(0xffffffffffffffffffffffffffffffffffffffff), v366
    0x103: v103(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x118: v118 = AND v103(0xffffffffffffffffffffffffffffffffffffffff), v102
    0x11a: MSTORE vea, v118
    0x11b: v11b(0x20) = CONST 
    0x11d: v11d = ADD v11b(0x20), vea
    0x121: v121(0x40) = CONST 
    0x123: v123 = MLOAD v121(0x40)
    0x126: v126 = SUB v11d, v123
    0x128: RETURN v123, v126

}

