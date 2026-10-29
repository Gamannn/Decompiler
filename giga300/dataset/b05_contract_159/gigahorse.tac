// ---- Gigahorse recovered facts ----
// Contract: b05_contract_159
// Public functions (7):
//   approveInvestor(address)  [0x7de14129]
//   atBlock(address)  [0x8aac1362]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getInvestor()  [0x796c8902]
//   invested(address)  [0x66b3f6bf]
//   sendInvestor(address,uint256)  [0xe8d0ed31]
// Storage (4 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// Access-guarded functions (4):
//   approveInvestor(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   fallback() guarded by 0x0
//   getInvestor() guarded by stor0x2_0_19 [owner/access-guarded]
//   sendInvestor(address,uint256) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x612a]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1b2a: v1b2a(0x612a) = CONST 
    0x1b4a: JUMPI v1b2a(0x612a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x6b2a]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x12065fe0) = CONST 
    0x3b: v3b = EQ v34, v35(0x12065fe0)
    0x252a: v252a(0x6b2a) = CONST 
    0x254a: JUMPI v252a(0x6b2a), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x752a]
    =================================
    0x41: v41(0x66b3f6bf) = CONST 
    0x46: v46 = EQ v41(0x66b3f6bf), v34
    0x2f2a: v2f2a(0x752a) = CONST 
    0x2f4a: JUMPI v2f2a(0x752a), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x7f2a]
    =================================
    0x4c: v4c(0x796c8902) = CONST 
    0x51: v51 = EQ v4c(0x796c8902), v34
    0x392a: v392a(0x7f2a) = CONST 
    0x394a: JUMPI v392a(0x7f2a), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x892a]
    =================================
    0x57: v57(0x7de14129) = CONST 
    0x5c: v5c = EQ v57(0x7de14129), v34
    0x432a: v432a(0x892a) = CONST 
    0x434a: JUMPI v432a(0x892a), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x932a]
    =================================
    0x62: v62(0x8aac1362) = CONST 
    0x67: v67 = EQ v62(0x8aac1362), v34
    0x4d2a: v4d2a(0x932a) = CONST 
    0x4d4a: JUMPI v4d2a(0x932a), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x9d2a, 0x612a]
    =================================
    0x6d: v6d(0xe8d0ed31) = CONST 
    0x72: v72 = EQ v6d(0xe8d0ed31), v34
    0x572a: v572a(0x9d2a) = CONST 
    0x574a: JUMPI v572a(0x9d2a), v72

    Begin block 0x9d2a
    prev=[0x6c], succ=[]
    =================================
    0x9d4a: v9d4a(0x1e0) = CONST 
    0x9d6a: CALLPRIVATE v9d4a(0x1e0)

    Begin block 0x612a
    prev=[0x0, 0x6c], succ=[]
    =================================
    0x614a: v614a(0x77) = CONST 
    0x616a: CALLPRIVATE v614a(0x77)

    Begin block 0x932a
    prev=[0x61], succ=[]
    =================================
    0x934a: v934a(0x1bf) = CONST 
    0x936a: CALLPRIVATE v934a(0x1bf)

    Begin block 0x892a
    prev=[0x56], succ=[]
    =================================
    0x894a: v894a(0x19c) = CONST 
    0x896a: CALLPRIVATE v894a(0x19c)

    Begin block 0x7f2a
    prev=[0x4b], succ=[]
    =================================
    0x7f4a: v7f4a(0x16b) = CONST 
    0x7f6a: CALLPRIVATE v7f4a(0x16b)

    Begin block 0x752a
    prev=[0x40], succ=[]
    =================================
    0x754a: v754a(0x14a) = CONST 
    0x756a: CALLPRIVATE v754a(0x14a)

    Begin block 0x6b2a
    prev=[0xd], succ=[]
    =================================
    0x6b4a: v6b4a(0x123) = CONST 
    0x6b6a: CALLPRIVATE v6b4a(0x123)

}

function getBalance()() public {
    Begin block 0x123
    prev=[], succ=[0x12b, 0x12f]
    =================================
    0x124: v124 = CALLVALUE 
    0x126: v126 = ISZERO v124
    0x127: v127(0x12f) = CONST 
    0x12a: JUMPI v127(0x12f), v126

    Begin block 0x12b
    prev=[0x123], succ=[]
    =================================
    0x12b: v12b(0x0) = CONST 
    0x12e: REVERT v12b(0x0), v12b(0x0)

    Begin block 0x12f
    prev=[0x123], succ=[0x1f7]
    =================================
    0x131: v131(0xcd0) = CONST 
    0x134: v134(0x1f7) = CONST 
    0x137: JUMP v134(0x1f7)

    Begin block 0x1f7
    prev=[0x12f], succ=[0xcd0]
    =================================
    0x1f8: v1f8(0x3) = CONST 
    0x1fa: v1fa = SLOAD v1f8(0x3)
    0x1fc: JUMP v131(0xcd0)

    Begin block 0xcd0
    prev=[0x1f7], succ=[]
    =================================
    0xcd1: vcd1(0x40) = CONST 
    0xcd4: vcd4 = MLOAD vcd1(0x40)
    0xcd7: MSTORE vcd4, v1fa
    0xcd8: vcd8 = MLOAD vcd1(0x40)
    0xcdc: vcdc = SUB vcd4, vcd8
    0xcdd: vcdd(0x20) = CONST 
    0xcdf: vcdf = ADD vcdd(0x20), vcdc
    0xce1: RETURN vcd8, vcdf

}

function invested(address)() public {
    Begin block 0x14a
    prev=[], succ=[0x152, 0x156]
    =================================
    0x14b: v14b = CALLVALUE 
    0x14d: v14d = ISZERO v14b
    0x14e: v14e(0x156) = CONST 
    0x151: JUMPI v14e(0x156), v14d

    Begin block 0x152
    prev=[0x14a], succ=[]
    =================================
    0x152: v152(0x0) = CONST 
    0x155: REVERT v152(0x0), v152(0x0)

    Begin block 0x156
    prev=[0x14a], succ=[0x1fd]
    =================================
    0x158: v158(0xd01) = CONST 
    0x15b: v15b(0x1) = CONST 
    0x15d: v15d(0xa0) = CONST 
    0x15f: v15f(0x2) = CONST 
    0x161: v161(0x10000000000000000000000000000000000000000) = EXP v15f(0x2), v15d(0xa0)
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = SUB v161(0x10000000000000000000000000000000000000000), v15b(0x1)
    0x163: v163(0x4) = CONST 
    0x165: v165 = CALLDATALOAD v163(0x4)
    0x166: v166 = AND v165, v162(0xffffffffffffffffffffffffffffffffffffffff)
    0x167: v167(0x1fd) = CONST 
    0x16a: JUMP v167(0x1fd)

    Begin block 0x1fd
    prev=[0x156], succ=[0xd01]
    =================================
    0x1fe: v1fe(0x0) = CONST 
    0x200: v200(0x20) = CONST 
    0x204: MSTORE v200(0x20), v1fe(0x0)
    0x207: MSTORE v1fe(0x0), v166
    0x208: v208(0x40) = CONST 
    0x20b: v20b = SHA3 v1fe(0x0), v208(0x40)
    0x20c: v20c = SLOAD v20b
    0x20e: JUMP v158(0xd01)

    Begin block 0xd01
    prev=[0x1fd], succ=[]
    =================================
    0xd02: vd02(0x40) = CONST 
    0xd05: vd05 = MLOAD vd02(0x40)
    0xd08: MSTORE vd05, v20c
    0xd09: vd09 = MLOAD vd02(0x40)
    0xd0d: vd0d = SUB vd05, vd09
    0xd0e: vd0e(0x20) = CONST 
    0xd10: vd10 = ADD vd0e(0x20), vd0d
    0xd12: RETURN vd09, vd10

}

function getInvestor()() public {
    Begin block 0x16b
    prev=[], succ=[0x173, 0x177]
    =================================
    0x16c: v16c = CALLVALUE 
    0x16e: v16e = ISZERO v16c
    0x16f: v16f(0x177) = CONST 
    0x172: JUMPI v16f(0x177), v16e

    Begin block 0x173
    prev=[0x16b], succ=[]
    =================================
    0x173: v173(0x0) = CONST 
    0x176: REVERT v173(0x0), v173(0x0)

    Begin block 0x177
    prev=[0x16b], succ=[0x20f]
    =================================
    0x179: v179(0x180) = CONST 
    0x17c: v17c(0x20f) = CONST 
    0x17f: JUMP v17c(0x20f)

    Begin block 0x20f
    prev=[0x177], succ=[0x225, 0x229]
    =================================
    0x210: v210(0x2) = CONST 
    0x212: v212 = SLOAD v210(0x2)
    0x213: v213(0x0) = CONST 
    0x216: v216(0x1) = CONST 
    0x218: v218(0xa0) = CONST 
    0x21a: v21a(0x2) = CONST 
    0x21c: v21c(0x10000000000000000000000000000000000000000) = EXP v21a(0x2), v218(0xa0)
    0x21d: v21d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21c(0x10000000000000000000000000000000000000000), v216(0x1)
    0x21e: v21e = AND v21d(0xffffffffffffffffffffffffffffffffffffffff), v212
    0x21f: v21f = CALLER 
    0x220: v220 = EQ v21f, v21e
    0x221: v221(0x229) = CONST 
    0x224: JUMPI v221(0x229), v220

    Begin block 0x225
    prev=[0x20f], succ=[]
    =================================
    0x225: v225(0x0) = CONST 
    0x228: REVERT v225(0x0), v225(0x0)

    Begin block 0x229
    prev=[0x20f], succ=[0x180]
    =================================
    0x22b: v22b(0x2) = CONST 
    0x22d: v22d = SLOAD v22b(0x2)
    0x22e: v22e(0x1) = CONST 
    0x230: v230(0xa0) = CONST 
    0x232: v232(0x2) = CONST 
    0x234: v234(0x10000000000000000000000000000000000000000) = EXP v232(0x2), v230(0xa0)
    0x235: v235(0xffffffffffffffffffffffffffffffffffffffff) = SUB v234(0x10000000000000000000000000000000000000000), v22e(0x1)
    0x236: v236 = AND v235(0xffffffffffffffffffffffffffffffffffffffff), v22d
    0x238: JUMP v179(0x180)

    Begin block 0x180
    prev=[0x229], succ=[]
    =================================
    0x181: v181(0x40) = CONST 
    0x184: v184 = MLOAD v181(0x40)
    0x185: v185(0x1) = CONST 
    0x187: v187(0xa0) = CONST 
    0x189: v189(0x2) = CONST 
    0x18b: v18b(0x10000000000000000000000000000000000000000) = EXP v189(0x2), v187(0xa0)
    0x18c: v18c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18b(0x10000000000000000000000000000000000000000), v185(0x1)
    0x18f: v18f = AND v236, v18c(0xffffffffffffffffffffffffffffffffffffffff)
    0x191: MSTORE v184, v18f
    0x192: v192 = MLOAD v181(0x40)
    0x196: v196 = SUB v184, v192
    0x197: v197(0x20) = CONST 
    0x199: v199 = ADD v197(0x20), v196
    0x19b: RETURN v192, v199

}

function approveInvestor(address)() public {
    Begin block 0x19c
    prev=[], succ=[0x1a4, 0x1a8]
    =================================
    0x19d: v19d = CALLVALUE 
    0x19f: v19f = ISZERO v19d
    0x1a0: v1a0(0x1a8) = CONST 
    0x1a3: JUMPI v1a0(0x1a8), v19f

    Begin block 0x1a4
    prev=[0x19c], succ=[]
    =================================
    0x1a4: v1a4(0x0) = CONST 
    0x1a7: REVERT v1a4(0x0), v1a4(0x0)

    Begin block 0x1a8
    prev=[0x19c], succ=[0x239]
    =================================
    0x1aa: v1aa(0xd32) = CONST 
    0x1ad: v1ad(0x1) = CONST 
    0x1af: v1af(0xa0) = CONST 
    0x1b1: v1b1(0x2) = CONST 
    0x1b3: v1b3(0x10000000000000000000000000000000000000000) = EXP v1b1(0x2), v1af(0xa0)
    0x1b4: v1b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b3(0x10000000000000000000000000000000000000000), v1ad(0x1)
    0x1b5: v1b5(0x4) = CONST 
    0x1b7: v1b7 = CALLDATALOAD v1b5(0x4)
    0x1b8: v1b8 = AND v1b7, v1b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b9: v1b9(0x239) = CONST 
    0x1bc: JUMP v1b9(0x239)

    Begin block 0x239
    prev=[0x1a8], succ=[0x24c, 0x250]
    =================================
    0x23a: v23a(0x2) = CONST 
    0x23c: v23c = SLOAD v23a(0x2)
    0x23d: v23d(0x1) = CONST 
    0x23f: v23f(0xa0) = CONST 
    0x241: v241(0x2) = CONST 
    0x243: v243(0x10000000000000000000000000000000000000000) = EXP v241(0x2), v23f(0xa0)
    0x244: v244(0xffffffffffffffffffffffffffffffffffffffff) = SUB v243(0x10000000000000000000000000000000000000000), v23d(0x1)
    0x245: v245 = AND v244(0xffffffffffffffffffffffffffffffffffffffff), v23c
    0x246: v246 = CALLER 
    0x247: v247 = EQ v246, v245
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x239], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x239], succ=[0xd32]
    =================================
    0x251: v251(0x2) = CONST 
    0x254: v254 = SLOAD v251(0x2)
    0x255: v255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a: v26a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v255(0xffffffffffffffffffffffffffffffffffffffff)
    0x26b: v26b = AND v26a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v254
    0x26c: v26c(0x1) = CONST 
    0x26e: v26e(0xa0) = CONST 
    0x270: v270(0x2) = CONST 
    0x272: v272(0x10000000000000000000000000000000000000000) = EXP v270(0x2), v26e(0xa0)
    0x273: v273(0xffffffffffffffffffffffffffffffffffffffff) = SUB v272(0x10000000000000000000000000000000000000000), v26c(0x1)
    0x277: v277 = AND v273(0xffffffffffffffffffffffffffffffffffffffff), v1b8
    0x27b: v27b = OR v277, v26b
    0x27d: SSTORE v251(0x2), v27b
    0x27e: JUMP v1aa(0xd32)

    Begin block 0xd32
    prev=[0x250], succ=[]
    =================================
    0xd33: STOP 

}

function atBlock(address)() public {
    Begin block 0x1bf
    prev=[], succ=[0x1c7, 0x1cb]
    =================================
    0x1c0: v1c0 = CALLVALUE 
    0x1c2: v1c2 = ISZERO v1c0
    0x1c3: v1c3(0x1cb) = CONST 
    0x1c6: JUMPI v1c3(0x1cb), v1c2

    Begin block 0x1c7
    prev=[0x1bf], succ=[]
    =================================
    0x1c7: v1c7(0x0) = CONST 
    0x1ca: REVERT v1c7(0x0), v1c7(0x0)

    Begin block 0x1cb
    prev=[0x1bf], succ=[0x27f]
    =================================
    0x1cd: v1cd(0xd53) = CONST 
    0x1d0: v1d0(0x1) = CONST 
    0x1d2: v1d2(0xa0) = CONST 
    0x1d4: v1d4(0x2) = CONST 
    0x1d6: v1d6(0x10000000000000000000000000000000000000000) = EXP v1d4(0x2), v1d2(0xa0)
    0x1d7: v1d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d6(0x10000000000000000000000000000000000000000), v1d0(0x1)
    0x1d8: v1d8(0x4) = CONST 
    0x1da: v1da = CALLDATALOAD v1d8(0x4)
    0x1db: v1db = AND v1da, v1d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1dc: v1dc(0x27f) = CONST 
    0x1df: JUMP v1dc(0x27f)

    Begin block 0x27f
    prev=[0x1cb], succ=[0xd53]
    =================================
    0x280: v280(0x1) = CONST 
    0x282: v282(0x20) = CONST 
    0x284: MSTORE v282(0x20), v280(0x1)
    0x285: v285(0x0) = CONST 
    0x289: MSTORE v285(0x0), v1db
    0x28a: v28a(0x40) = CONST 
    0x28d: v28d = SHA3 v285(0x0), v28a(0x40)
    0x28e: v28e = SLOAD v28d
    0x290: JUMP v1cd(0xd53)

    Begin block 0xd53
    prev=[0x27f], succ=[]
    =================================
    0xd54: vd54(0x40) = CONST 
    0xd57: vd57 = MLOAD vd54(0x40)
    0xd5a: MSTORE vd57, v28e
    0xd5b: vd5b = MLOAD vd54(0x40)
    0xd5f: vd5f = SUB vd57, vd5b
    0xd60: vd60(0x20) = CONST 
    0xd62: vd62 = ADD vd60(0x20), vd5f
    0xd64: RETURN vd5b, vd62

}

function sendInvestor(address,uint256)() public {
    Begin block 0x1e0
    prev=[], succ=[0x291]
    =================================
    0x1e1: v1e1(0xd84) = CONST 
    0x1e4: v1e4(0x1) = CONST 
    0x1e6: v1e6(0xa0) = CONST 
    0x1e8: v1e8(0x2) = CONST 
    0x1ea: v1ea(0x10000000000000000000000000000000000000000) = EXP v1e8(0x2), v1e6(0xa0)
    0x1eb: v1eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ea(0x10000000000000000000000000000000000000000), v1e4(0x1)
    0x1ec: v1ec(0x4) = CONST 
    0x1ee: v1ee = CALLDATALOAD v1ec(0x4)
    0x1ef: v1ef = AND v1ee, v1eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f0: v1f0(0x24) = CONST 
    0x1f2: v1f2 = CALLDATALOAD v1f0(0x24)
    0x1f3: v1f3(0x291) = CONST 
    0x1f6: JUMP v1f3(0x291)

    Begin block 0x291
    prev=[0x1e0], succ=[0x2a4, 0x2a8]
    =================================
    0x292: v292(0x2) = CONST 
    0x294: v294 = SLOAD v292(0x2)
    0x295: v295(0x1) = CONST 
    0x297: v297(0xa0) = CONST 
    0x299: v299(0x2) = CONST 
    0x29b: v29b(0x10000000000000000000000000000000000000000) = EXP v299(0x2), v297(0xa0)
    0x29c: v29c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29b(0x10000000000000000000000000000000000000000), v295(0x1)
    0x29d: v29d = AND v29c(0xffffffffffffffffffffffffffffffffffffffff), v294
    0x29e: v29e = CALLER 
    0x29f: v29f = EQ v29e, v29d
    0x2a0: v2a0(0x2a8) = CONST 
    0x2a3: JUMPI v2a0(0x2a8), v29f

    Begin block 0x2a4
    prev=[0x291], succ=[]
    =================================
    0x2a4: v2a4(0x0) = CONST 
    0x2a7: REVERT v2a4(0x0), v2a4(0x0)

    Begin block 0x2a8
    prev=[0x291], succ=[0x2d5, 0x2de]
    =================================
    0x2a9: v2a9(0x40) = CONST 
    0x2ab: v2ab = MLOAD v2a9(0x40)
    0x2ac: v2ac(0x1) = CONST 
    0x2ae: v2ae(0xa0) = CONST 
    0x2b0: v2b0(0x2) = CONST 
    0x2b2: v2b2(0x10000000000000000000000000000000000000000) = EXP v2b0(0x2), v2ae(0xa0)
    0x2b3: v2b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b2(0x10000000000000000000000000000000000000000), v2ac(0x1)
    0x2b5: v2b5 = AND v1ef, v2b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2b8: v2b8 = ISZERO v1f2
    0x2b9: v2b9(0x8fc) = CONST 
    0x2bc: v2bc = MUL v2b9(0x8fc), v2b8
    0x2c0: v2c0(0x0) = CONST 
    0x2c8: v2c8 = CALL v2bc, v2b5, v1f2, v2ab, v2c0(0x0), v2ab, v2c0(0x0)
    0x2ce: v2ce = ISZERO v2c8
    0x2d0: v2d0 = ISZERO v2ce
    0x2d1: v2d1(0x2de) = CONST 
    0x2d4: JUMPI v2d1(0x2de), v2d0

    Begin block 0x2d5
    prev=[0x2a8], succ=[]
    =================================
    0x2d5: v2d5 = RETURNDATASIZE 
    0x2d6: v2d6(0x0) = CONST 
    0x2d9: RETURNDATACOPY v2d6(0x0), v2d6(0x0), v2d5
    0x2da: v2da = RETURNDATASIZE 
    0x2db: v2db(0x0) = CONST 
    0x2dd: REVERT v2db(0x0), v2da

    Begin block 0x2de
    prev=[0x2a8], succ=[0xd84]
    =================================
    0x2e0: v2e0(0x3) = CONST 
    0x2e3: v2e3 = SLOAD v2e0(0x3)
    0x2e7: v2e7 = SUB v2e3, v1f2
    0x2e9: SSTORE v2e0(0x3), v2e7
    0x2eb: JUMP v1e1(0xd84)

    Begin block 0xd84
    prev=[0x2de], succ=[]
    =================================
    0xd85: STOP 

}

function fallback()() public {
    Begin block 0x77
    prev=[], succ=[0x8d, 0xf3]
    =================================
    0x78: v78 = CALLER 
    0x79: v79(0x0) = CONST 
    0x7d: MSTORE v79(0x0), v78
    0x7e: v7e(0x20) = CONST 
    0x82: MSTORE v7e(0x20), v79(0x0)
    0x83: v83(0x40) = CONST 
    0x86: v86 = SHA3 v79(0x0), v83(0x40)
    0x87: v87 = SLOAD v86
    0x88: v88 = ISZERO v87
    0x89: v89(0xf3) = CONST 
    0x8c: JUMPI v89(0xf3), v88

    Begin block 0x8d
    prev=[0x77], succ=[0xbe, 0xbf]
    =================================
    0x8d: v8d = CALLER 
    0x8e: v8e(0x0) = CONST 
    0x92: MSTORE v8e(0x0), v8d
    0x93: v93(0x1) = CONST 
    0x95: v95(0x20) = CONST 
    0x99: MSTORE v95(0x20), v93(0x1)
    0x9a: v9a(0x40) = CONST 
    0x9e: v9e = SHA3 v8e(0x0), v9a(0x40)
    0x9f: v9f = SLOAD v9e
    0xa3: MSTORE v95(0x20), v8e(0x0)
    0xa6: va6 = SHA3 v8e(0x0), v9a(0x40)
    0xa7: va7 = SLOAD va6
    0xa8: va8(0x170c) = CONST 
    0xac: vac = NUMBER 
    0xad: vad = SUB vac, v9f
    0xaf: vaf(0x64) = CONST 
    0xb2: vb2(0x6) = CONST 
    0xb4: vb4 = MUL vb2(0x6), va7
    0xb5: vb5 = DIV vb4, vaf(0x64)
    0xb6: vb6 = MUL vb5, vad
    0xb8: vb8(0x0) = ISZERO va8(0x170c)
    0xb9: vb9(0x1) = ISZERO vb8(0x0)
    0xba: vba(0xbf) = CONST 
    0xbd: JUMPI vba(0xbf), vb9(0x1)

    Begin block 0xbe
    prev=[0x8d], succ=[]
    =================================
    0xbe: THROW 

    Begin block 0xbf
    prev=[0x8d], succ=[0xe8, 0xf1]
    =================================
    0xc0: vc0(0x40) = CONST 
    0xc2: vc2 = MLOAD vc0(0x40)
    0xc5: vc5 = DIV vb6, va8(0x170c)
    0xc8: vc8 = CALLER 
    0xcb: vcb = ISZERO vc5
    0xcc: vcc(0x8fc) = CONST 
    0xcf: vcf = MUL vcc(0x8fc), vcb
    0xd3: vd3(0x0) = CONST 
    0xdb: vdb = CALL vcf, vc8, vc5, vc2, vd3(0x0), vc2, vd3(0x0)
    0xe1: ve1 = ISZERO vdb
    0xe3: ve3 = ISZERO ve1
    0xe4: ve4(0xf1) = CONST 
    0xe7: JUMPI ve4(0xf1), ve3

    Begin block 0xe8
    prev=[0xbf], succ=[]
    =================================
    0xe8: ve8 = RETURNDATASIZE 
    0xe9: ve9(0x0) = CONST 
    0xec: RETURNDATACOPY ve9(0x0), ve9(0x0), ve8
    0xed: ved = RETURNDATASIZE 
    0xee: vee(0x0) = CONST 
    0xf0: REVERT vee(0x0), ved

    Begin block 0xf1
    prev=[0xbf], succ=[0xf3]
    =================================
    0x638: v638(0xf3) = CONST 
    0x658: JUMP v638(0xf3)

    Begin block 0xf3
    prev=[0x77, 0xf1], succ=[]
    =================================
    0xf5: vf5 = CALLER 
    0xf6: vf6(0x0) = CONST 
    0xfa: MSTORE vf6(0x0), vf5
    0xfb: vfb(0x1) = CONST 
    0xfd: vfd(0x20) = CONST 
    0x101: MSTORE vfd(0x20), vfb(0x1)
    0x102: v102(0x40) = CONST 
    0x106: v106 = SHA3 vf6(0x0), v102(0x40)
    0x107: v107 = NUMBER 
    0x109: SSTORE v106, v107
    0x10d: MSTORE vfd(0x20), vf6(0x0)
    0x10f: v10f = SHA3 vf6(0x0), v102(0x40)
    0x111: v111 = SLOAD v10f
    0x112: v112 = CALLVALUE 
    0x115: v115 = ADD v112, v111
    0x118: SSTORE v10f, v115
    0x119: v119(0x3) = CONST 
    0x11c: v11c = SLOAD v119(0x3)
    0x11f: v11f = ADD v112, v11c
    0x121: SSTORE v119(0x3), v11f
    0x122: STOP 

}

