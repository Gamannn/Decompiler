// ---- Gigahorse recovered facts ----
// Contract: b05_contract_024
// Public functions (9):
//   changeCost(uint256)  [0x5cb85cd2]
//   costWei()  [0x44097d70]
//   enableContract()  [0x367edd32]
//   enabled()  [0x238dafe0]
//   owner()  [0x8da5cb5b]
//   pauseContract()  [0x439766ce]
//   sendText(string,string)  [0x30ac3052]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x96]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x96) = CONST 
    0xa: JUMPI v7(0x96), v6

    Begin block 0xb
    prev=[0x0], succ=[0x3e, 0x5783c]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e: v2e(0x0) = CONST 
    0x30: v30 = CALLDATALOAD v2e(0x0)
    0x31: v31 = DIV v30, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x32: v32 = AND v31, vb(0xffffffff)
    0x33: v33(0x238dafe0) = CONST 
    0x39: v39 = EQ v32, v33(0x238dafe0)
    0x51e3c: v51e3c(0x5783c) = CONST 
    0x51e5c: JUMPI v51e3c(0x5783c), v39

    Begin block 0x3e
    prev=[0xb], succ=[0x49, 0x5823c]
    =================================
    0x3f: v3f(0x30ac3052) = CONST 
    0x44: v44 = EQ v3f(0x30ac3052), v32
    0x5283c: v5283c(0x5823c) = CONST 
    0x5285c: JUMPI v5283c(0x5823c), v44

    Begin block 0x49
    prev=[0x3e], succ=[0x54, 0x58c3c]
    =================================
    0x4a: v4a(0x367edd32) = CONST 
    0x4f: v4f = EQ v4a(0x367edd32), v32
    0x5323c: v5323c(0x58c3c) = CONST 
    0x5325c: JUMPI v5323c(0x58c3c), v4f

    Begin block 0x54
    prev=[0x49], succ=[0x5f, 0x5963c]
    =================================
    0x55: v55(0x3ccfd60b) = CONST 
    0x5a: v5a = EQ v55(0x3ccfd60b), v32
    0x53c3c: v53c3c(0x5963c) = CONST 
    0x53c5c: JUMPI v53c3c(0x5963c), v5a

    Begin block 0x5f
    prev=[0x54], succ=[0x6a, 0x5a03c]
    =================================
    0x60: v60(0x439766ce) = CONST 
    0x65: v65 = EQ v60(0x439766ce), v32
    0x5463c: v5463c(0x5a03c) = CONST 
    0x5465c: JUMPI v5463c(0x5a03c), v65

    Begin block 0x6a
    prev=[0x5f], succ=[0x75, 0x5aa3c]
    =================================
    0x6b: v6b(0x44097d70) = CONST 
    0x70: v70 = EQ v6b(0x44097d70), v32
    0x5503c: v5503c(0x5aa3c) = CONST 
    0x5505c: JUMPI v5503c(0x5aa3c), v70

    Begin block 0x75
    prev=[0x6a], succ=[0x80, 0x5b43c]
    =================================
    0x76: v76(0x5cb85cd2) = CONST 
    0x7b: v7b = EQ v76(0x5cb85cd2), v32
    0x55a3c: v55a3c(0x5b43c) = CONST 
    0x55a5c: JUMPI v55a3c(0x5b43c), v7b

    Begin block 0x80
    prev=[0x75], succ=[0x8b, 0x5be3c]
    =================================
    0x81: v81(0x8da5cb5b) = CONST 
    0x86: v86 = EQ v81(0x8da5cb5b), v32
    0x5643c: v5643c(0x5be3c) = CONST 
    0x5645c: JUMPI v5643c(0x5be3c), v86

    Begin block 0x8b
    prev=[0x80], succ=[0x96, 0x5c83c]
    =================================
    0x8c: v8c(0xf2fde38b) = CONST 
    0x91: v91 = EQ v8c(0xf2fde38b), v32
    0x56e3c: v56e3c(0x5c83c) = CONST 
    0x56e5c: JUMPI v56e3c(0x5c83c), v91

    Begin block 0x96
    prev=[0x0, 0x8b], succ=[]
    =================================
    0x97: THROW 

    Begin block 0x5c83c
    prev=[0x8b], succ=[]
    =================================
    0x5c85c: v5c85c(0x1e2) = CONST 
    0x5c87c: CALLPRIVATE v5c85c(0x1e2)

    Begin block 0x5be3c
    prev=[0x80], succ=[]
    =================================
    0x5be5c: v5be5c(0x1b6) = CONST 
    0x5be7c: CALLPRIVATE v5be5c(0x1b6)

    Begin block 0x5b43c
    prev=[0x75], succ=[]
    =================================
    0x5b45c: v5b45c(0x1a1) = CONST 
    0x5b47c: CALLPRIVATE v5b45c(0x1a1)

    Begin block 0x5aa3c
    prev=[0x6a], succ=[]
    =================================
    0x5aa5c: v5aa5c(0x17f) = CONST 
    0x5aa7c: CALLPRIVATE v5aa5c(0x17f)

    Begin block 0x5a03c
    prev=[0x5f], succ=[]
    =================================
    0x5a05c: v5a05c(0x16d) = CONST 
    0x5a07c: CALLPRIVATE v5a05c(0x16d)

    Begin block 0x5963c
    prev=[0x54], succ=[]
    =================================
    0x5965c: v5965c(0x15b) = CONST 
    0x5967c: CALLPRIVATE v5965c(0x15b)

    Begin block 0x58c3c
    prev=[0x49], succ=[]
    =================================
    0x58c5c: v58c5c(0x149) = CONST 
    0x58c7c: CALLPRIVATE v58c5c(0x149)

    Begin block 0x5823c
    prev=[0x3e], succ=[]
    =================================
    0x5825c: v5825c(0xbc) = CONST 
    0x5827c: CALLPRIVATE v5825c(0xbc)

    Begin block 0x5783c
    prev=[0xb], succ=[]
    =================================
    0x5785c: v5785c(0x98) = CONST 
    0x5787c: CALLPRIVATE v5785c(0x98)

}

function enableContract()() public {
    Begin block 0x149
    prev=[], succ=[0x150, 0x151]
    =================================
    0x14a: v14a = CALLVALUE 
    0x14b: v14b = ISZERO v14a
    0x14c: v14c(0x151) = CONST 
    0x14f: JUMPI v14c(0x151), v14b

    Begin block 0x150
    prev=[0x149], succ=[]
    =================================
    0x150: THROW 

    Begin block 0x151
    prev=[0x149], succ=[0x12f5d]
    =================================
    0x152: v152(0x12f5d) = CONST 
    0x155: v155(0x23a) = CONST 
    0x158: CALLPRIVATE v155(0x23a), v152(0x12f5d)

    Begin block 0x12f5d
    prev=[0x151], succ=[]
    =================================
    0x12f5e: STOP 

}

function withdraw()() public {
    Begin block 0x15b
    prev=[], succ=[0x162, 0x163]
    =================================
    0x15c: v15c = CALLVALUE 
    0x15d: v15d = ISZERO v15c
    0x15e: v15e(0x163) = CONST 
    0x161: JUMPI v15e(0x163), v15d

    Begin block 0x162
    prev=[0x15b], succ=[]
    =================================
    0x162: THROW 

    Begin block 0x163
    prev=[0x15b], succ=[0x12f7e]
    =================================
    0x164: v164(0x12f7e) = CONST 
    0x167: v167(0x2c7) = CONST 
    0x16a: CALLPRIVATE v167(0x2c7), v164(0x12f7e)

    Begin block 0x12f7e
    prev=[0x163], succ=[]
    =================================
    0x12f7f: STOP 

}

function pauseContract()() public {
    Begin block 0x16d
    prev=[], succ=[0x174, 0x175]
    =================================
    0x16e: v16e = CALLVALUE 
    0x16f: v16f = ISZERO v16e
    0x170: v170(0x175) = CONST 
    0x173: JUMPI v170(0x175), v16f

    Begin block 0x174
    prev=[0x16d], succ=[]
    =================================
    0x174: THROW 

    Begin block 0x175
    prev=[0x16d], succ=[0x12f9f]
    =================================
    0x176: v176(0x12f9f) = CONST 
    0x179: v179(0x31d) = CONST 
    0x17c: CALLPRIVATE v179(0x31d), v176(0x12f9f)

    Begin block 0x12f9f
    prev=[0x175], succ=[]
    =================================
    0x12fa0: STOP 

}

function costWei()() public {
    Begin block 0x17f
    prev=[], succ=[0x186, 0x187]
    =================================
    0x180: v180 = CALLVALUE 
    0x181: v181 = ISZERO v180
    0x182: v182(0x187) = CONST 
    0x185: JUMPI v182(0x187), v181

    Begin block 0x186
    prev=[0x17f], succ=[]
    =================================
    0x186: THROW 

    Begin block 0x187
    prev=[0x17f], succ=[0x18f]
    =================================
    0x188: v188(0x18f) = CONST 
    0x18b: v18b(0x3a7) = CONST 
    0x18e: v18e_0 = CALLPRIVATE v18b(0x3a7), v188(0x18f)

    Begin block 0x18f
    prev=[0x187], succ=[]
    =================================
    0x190: v190(0x40) = CONST 
    0x193: v193 = MLOAD v190(0x40)
    0x196: MSTORE v193, v18e_0
    0x197: v197 = MLOAD v190(0x40)
    0x19b: v19b = SUB v193, v197
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e = ADD v19c(0x20), v19b
    0x1a0: RETURN v197, v19e

}

function changeCost(uint256)() public {
    Begin block 0x1a1
    prev=[], succ=[0x1a8, 0x1a9]
    =================================
    0x1a2: v1a2 = CALLVALUE 
    0x1a3: v1a3 = ISZERO v1a2
    0x1a4: v1a4(0x1a9) = CONST 
    0x1a7: JUMPI v1a4(0x1a9), v1a3

    Begin block 0x1a8
    prev=[0x1a1], succ=[]
    =================================
    0x1a8: THROW 

    Begin block 0x1a9
    prev=[0x1a1], succ=[0x12fc0]
    =================================
    0x1aa: v1aa(0x12fc0) = CONST 
    0x1ad: v1ad(0x4) = CONST 
    0x1af: v1af = CALLDATALOAD v1ad(0x4)
    0x1b0: v1b0(0x3ae) = CONST 
    0x1b3: CALLPRIVATE v1b0(0x3ae), v1af, v1aa(0x12fc0)

    Begin block 0x12fc0
    prev=[0x1a9], succ=[]
    =================================
    0x12fc1: STOP 

}

function owner()() public {
    Begin block 0x1b6
    prev=[], succ=[0x1bd, 0x1be]
    =================================
    0x1b7: v1b7 = CALLVALUE 
    0x1b8: v1b8 = ISZERO v1b7
    0x1b9: v1b9(0x1be) = CONST 
    0x1bc: JUMPI v1b9(0x1be), v1b8

    Begin block 0x1bd
    prev=[0x1b6], succ=[]
    =================================
    0x1bd: THROW 

    Begin block 0x1be
    prev=[0x1b6], succ=[0x407]
    =================================
    0x1bf: v1bf(0x1c6) = CONST 
    0x1c2: v1c2(0x407) = CONST 
    0x1c5: JUMP v1c2(0x407)

    Begin block 0x407
    prev=[0x1be], succ=[0x1c6]
    =================================
    0x408: v408(0x0) = CONST 
    0x40a: v40a = SLOAD v408(0x0)
    0x40b: v40b(0x1) = CONST 
    0x40d: v40d(0xa0) = CONST 
    0x40f: v40f(0x2) = CONST 
    0x411: v411(0x10000000000000000000000000000000000000000) = EXP v40f(0x2), v40d(0xa0)
    0x412: v412(0xffffffffffffffffffffffffffffffffffffffff) = SUB v411(0x10000000000000000000000000000000000000000), v40b(0x1)
    0x413: v413 = AND v412(0xffffffffffffffffffffffffffffffffffffffff), v40a
    0x415: JUMP v1bf(0x1c6)

    Begin block 0x1c6
    prev=[0x407], succ=[]
    =================================
    0x1c7: v1c7(0x40) = CONST 
    0x1ca: v1ca = MLOAD v1c7(0x40)
    0x1cb: v1cb(0x1) = CONST 
    0x1cd: v1cd(0xa0) = CONST 
    0x1cf: v1cf(0x2) = CONST 
    0x1d1: v1d1(0x10000000000000000000000000000000000000000) = EXP v1cf(0x2), v1cd(0xa0)
    0x1d2: v1d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d1(0x10000000000000000000000000000000000000000), v1cb(0x1)
    0x1d5: v1d5 = AND v413, v1d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d7: MSTORE v1ca, v1d5
    0x1d8: v1d8 = MLOAD v1c7(0x40)
    0x1dc: v1dc = SUB v1ca, v1d8
    0x1dd: v1dd(0x20) = CONST 
    0x1df: v1df = ADD v1dd(0x20), v1dc
    0x1e1: RETURN v1d8, v1df

}

function transferOwnership(address)() public {
    Begin block 0x1e2
    prev=[], succ=[0x1e9, 0x1ea]
    =================================
    0x1e3: v1e3 = CALLVALUE 
    0x1e4: v1e4 = ISZERO v1e3
    0x1e5: v1e5(0x1ea) = CONST 
    0x1e8: JUMPI v1e5(0x1ea), v1e4

    Begin block 0x1e9
    prev=[0x1e2], succ=[]
    =================================
    0x1e9: THROW 

    Begin block 0x1ea
    prev=[0x1e2], succ=[0x12fe1]
    =================================
    0x1eb: v1eb(0x12fe1) = CONST 
    0x1ee: v1ee(0x1) = CONST 
    0x1f0: v1f0(0xa0) = CONST 
    0x1f2: v1f2(0x2) = CONST 
    0x1f4: v1f4(0x10000000000000000000000000000000000000000) = EXP v1f2(0x2), v1f0(0xa0)
    0x1f5: v1f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f4(0x10000000000000000000000000000000000000000), v1ee(0x1)
    0x1f6: v1f6(0x4) = CONST 
    0x1f8: v1f8 = CALLDATALOAD v1f6(0x4)
    0x1f9: v1f9 = AND v1f8, v1f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fa: v1fa(0x416) = CONST 
    0x1fd: CALLPRIVATE v1fa(0x416), v1f9, v1eb(0x12fe1)

    Begin block 0x12fe1
    prev=[0x1ea], succ=[]
    =================================
    0x12fe2: STOP 

}

function 0x209(v209arg0, v209arg1, v209arg2) private {
    Begin block 0x209
    prev=[], succ=[0x216, 0x21b]
    =================================
    0x20a: v20a(0x2) = CONST 
    0x20c: v20c = SLOAD v20a(0x2)
    0x20d: v20d(0xff) = CONST 
    0x20f: v20f = AND v20d(0xff), v20c
    0x210: v210 = ISZERO v20f
    0x211: v211 = ISZERO v210
    0x212: v212(0x21b) = CONST 
    0x215: JUMPI v212(0x21b), v211

    Begin block 0x216
    prev=[0x209], succ=[]
    =================================
    0x216: v216(0x0) = CONST 
    0x218: v218(0x0) = CONST 
    0x21a: REVERT v218(0x0), v216(0x0)

    Begin block 0x21b
    prev=[0x209], succ=[0x226, 0x22b]
    =================================
    0x21c: v21c(0x1) = CONST 
    0x21e: v21e = SLOAD v21c(0x1)
    0x21f: v21f = CALLVALUE 
    0x220: v220 = LT v21f, v21e
    0x221: v221 = ISZERO v220
    0x222: v222(0x22b) = CONST 
    0x225: JUMPI v222(0x22b), v221

    Begin block 0x226
    prev=[0x21b], succ=[]
    =================================
    0x226: v226(0x0) = CONST 
    0x228: v228(0x0) = CONST 
    0x22a: REVERT v228(0x0), v226(0x0)

    Begin block 0x22b
    prev=[0x21b], succ=[0x235]
    =================================
    0x22c: v22c(0x235) = CONST 
    0x231: v231(0x45f) = CONST 
    0x234: CALLPRIVATE v231(0x45f), v209arg0, v209arg1, v22c(0x235)

    Begin block 0x235
    prev=[0x22b], succ=[0x236]
    =================================
    0xb6e: vb6e(0x236) = CONST 
    0xb8e: JUMP vb6e(0x236)

    Begin block 0x236
    prev=[0x235], succ=[]
    =================================
    0x239: RETURNPRIVATE v209arg2

}

function 0x23a(v23aarg0) private {
    Begin block 0x23a
    prev=[], succ=[0x251, 0x256]
    =================================
    0x23b: v23b(0x0) = CONST 
    0x23d: v23d = SLOAD v23b(0x0)
    0x23e: v23e = CALLER 
    0x23f: v23f(0x1) = CONST 
    0x241: v241(0xa0) = CONST 
    0x243: v243(0x2) = CONST 
    0x245: v245(0x10000000000000000000000000000000000000000) = EXP v243(0x2), v241(0xa0)
    0x246: v246(0xffffffffffffffffffffffffffffffffffffffff) = SUB v245(0x10000000000000000000000000000000000000000), v23f(0x1)
    0x249: v249 = AND v246(0xffffffffffffffffffffffffffffffffffffffff), v23e
    0x24b: v24b = AND v23d, v246(0xffffffffffffffffffffffffffffffffffffffff)
    0x24c: v24c = EQ v24b, v249
    0x24d: v24d(0x256) = CONST 
    0x250: JUMPI v24d(0x256), v24c

    Begin block 0x251
    prev=[0x23a], succ=[]
    =================================
    0x251: v251(0x0) = CONST 
    0x253: v253(0x0) = CONST 
    0x255: REVERT v253(0x0), v251(0x0)

    Begin block 0x256
    prev=[0x23a], succ=[0x1df53]
    =================================
    0x257: v257(0x2) = CONST 
    0x25a: v25a = SLOAD v257(0x2)
    0x25b: v25b(0xff) = CONST 
    0x25d: v25d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v25b(0xff)
    0x25e: v25e = AND v25d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v25a
    0x25f: v25f(0x1) = CONST 
    0x261: v261 = OR v25f(0x1), v25e
    0x263: SSTORE v257(0x2), v261
    0x264: v264(0x40) = CONST 
    0x267: v267 = MLOAD v264(0x40)
    0x268: v268(0x20) = CONST 
    0x26c: MSTORE v267, v268(0x20)
    0x26d: v26d(0x18) = CONST 
    0x271: v271 = ADD v267, v268(0x20)
    0x272: MSTORE v271, v26d(0x18)
    0x273: v273(0x54657874696e6720686173206265656e20656e61626c65640000000000000000) = CONST 
    0x296: v296 = ADD v264(0x40), v267
    0x297: MSTORE v296, v273(0x54657874696e6720686173206265656e20656e61626c65640000000000000000)
    0x299: v299 = MLOAD v264(0x40)
    0x29a: v29a(0xebe6b63927e947ddf9b45845e74b0ac2c5dfeae9921a70954ea6b2b926a6cc2b) = CONST 
    0x2be: v2be = SUB v267, v299
    0x2bf: v2bf(0x60) = CONST 
    0x2c1: v2c1 = ADD v2bf(0x60), v2be
    0x2c3: LOG1 v299, v2c1, v29a(0xebe6b63927e947ddf9b45845e74b0ac2c5dfeae9921a70954ea6b2b926a6cc2b)
    0x156e: v156e(0x1df53) = CONST 
    0x158e: JUMP v156e(0x1df53)

    Begin block 0x1df53
    prev=[0x256], succ=[0x28f0d]
    =================================
    0x1fbfd: v1fbfd(0x28f0d) = CONST 
    0x1fc1d: JUMP v1fbfd(0x28f0d)

    Begin block 0x28f0d
    prev=[0x1df53], succ=[]
    =================================
    0x28f0e: RETURNPRIVATE v23aarg0

}

function 0x2c7(v2c7arg0) private {
    Begin block 0x2c7
    prev=[], succ=[0x2de, 0x2e3]
    =================================
    0x2c8: v2c8(0x0) = CONST 
    0x2ca: v2ca = SLOAD v2c8(0x0)
    0x2cb: v2cb = CALLER 
    0x2cc: v2cc(0x1) = CONST 
    0x2ce: v2ce(0xa0) = CONST 
    0x2d0: v2d0(0x2) = CONST 
    0x2d2: v2d2(0x10000000000000000000000000000000000000000) = EXP v2d0(0x2), v2ce(0xa0)
    0x2d3: v2d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d2(0x10000000000000000000000000000000000000000), v2cc(0x1)
    0x2d6: v2d6 = AND v2d3(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0x2d8: v2d8 = AND v2ca, v2d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d9: v2d9 = EQ v2d8, v2d6
    0x2da: v2da(0x2e3) = CONST 
    0x2dd: JUMPI v2da(0x2e3), v2d9

    Begin block 0x2de
    prev=[0x2c7], succ=[]
    =================================
    0x2de: v2de(0x0) = CONST 
    0x2e0: v2e0(0x0) = CONST 
    0x2e2: REVERT v2e0(0x0), v2de(0x0)

    Begin block 0x2e3
    prev=[0x2c7], succ=[0x318, 0x13002]
    =================================
    0x2e4: v2e4(0x0) = CONST 
    0x2e7: v2e7 = SLOAD v2e4(0x0)
    0x2e8: v2e8(0x40) = CONST 
    0x2ea: v2ea = MLOAD v2e8(0x40)
    0x2eb: v2eb(0x1) = CONST 
    0x2ed: v2ed(0xa0) = CONST 
    0x2ef: v2ef(0x2) = CONST 
    0x2f1: v2f1(0x10000000000000000000000000000000000000000) = EXP v2ef(0x2), v2ed(0xa0)
    0x2f2: v2f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f1(0x10000000000000000000000000000000000000000), v2eb(0x1)
    0x2f5: v2f5 = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2e7
    0x2f7: v2f7 = ADDRESS 
    0x2fa: v2fa = AND v2f2(0xffffffffffffffffffffffffffffffffffffffff), v2f7
    0x2fb: v2fb = BALANCE v2fa
    0x2fd: v2fd = ISZERO v2fb
    0x2fe: v2fe(0x8fc) = CONST 
    0x301: v301 = MUL v2fe(0x8fc), v2fd
    0x30c: v30c = CALL v301, v2f5, v2fb, v2ea, v2e4(0x0), v2ea, v2e4(0x0)
    0x312: v312 = ISZERO v30c
    0x313: v313 = ISZERO v312
    0x314: v314(0x13002) = CONST 
    0x317: JUMPI v314(0x13002), v313

    Begin block 0x318
    prev=[0x2e3], succ=[]
    =================================
    0x318: THROW 

    Begin block 0x13002
    prev=[0x2e3], succ=[0x28eec]
    =================================
    0x14cac: v14cac(0x28eec) = CONST 
    0x14ccc: JUMP v14cac(0x28eec)

    Begin block 0x28eec
    prev=[0x13002], succ=[]
    =================================
    0x28eed: RETURNPRIVATE v2c7arg0

}

function 0x31d(v31darg0) private {
    Begin block 0x31d
    prev=[], succ=[0x334, 0x339]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x320: v320 = SLOAD v31e(0x0)
    0x321: v321 = CALLER 
    0x322: v322(0x1) = CONST 
    0x324: v324(0xa0) = CONST 
    0x326: v326(0x2) = CONST 
    0x328: v328(0x10000000000000000000000000000000000000000) = EXP v326(0x2), v324(0xa0)
    0x329: v329(0xffffffffffffffffffffffffffffffffffffffff) = SUB v328(0x10000000000000000000000000000000000000000), v322(0x1)
    0x32c: v32c = AND v329(0xffffffffffffffffffffffffffffffffffffffff), v321
    0x32e: v32e = AND v320, v329(0xffffffffffffffffffffffffffffffffffffffff)
    0x32f: v32f = EQ v32e, v32c
    0x330: v330(0x339) = CONST 
    0x333: JUMPI v330(0x339), v32f

    Begin block 0x334
    prev=[0x31d], succ=[]
    =================================
    0x334: v334(0x0) = CONST 
    0x336: v336(0x0) = CONST 
    0x338: REVERT v336(0x0), v334(0x0)

    Begin block 0x339
    prev=[0x31d], succ=[0x3a4]
    =================================
    0x33a: v33a(0x2) = CONST 
    0x33d: v33d = SLOAD v33a(0x2)
    0x33e: v33e(0xff) = CONST 
    0x340: v340(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v33e(0xff)
    0x341: v341 = AND v340(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v33d
    0x343: SSTORE v33a(0x2), v341
    0x344: v344(0x40) = CONST 
    0x347: v347 = MLOAD v344(0x40)
    0x348: v348(0x20) = CONST 
    0x34c: MSTORE v347, v348(0x20)
    0x34d: v34d(0x19) = CONST 
    0x351: v351 = ADD v347, v348(0x20)
    0x352: MSTORE v351, v34d(0x19)
    0x353: v353(0x54657874696e6720686173206265656e2064697361626c656400000000000000) = CONST 
    0x376: v376 = ADD v344(0x40), v347
    0x377: MSTORE v376, v353(0x54657874696e6720686173206265656e2064697361626c656400000000000000)
    0x379: v379 = MLOAD v344(0x40)
    0x37a: v37a(0xebe6b63927e947ddf9b45845e74b0ac2c5dfeae9921a70954ea6b2b926a6cc2b) = CONST 
    0x39e: v39e = SUB v347, v379
    0x39f: v39f(0x60) = CONST 
    0x3a1: v3a1 = ADD v39f(0x60), v39e
    0x3a3: LOG1 v379, v3a1, v37a(0xebe6b63927e947ddf9b45845e74b0ac2c5dfeae9921a70954ea6b2b926a6cc2b)
    0x3d6e: v3d6e(0x3a4) = CONST 
    0x3d8e: JUMP v3d6e(0x3a4)

    Begin block 0x3a4
    prev=[0x339], succ=[0x3a5]
    =================================
    0x476e: v476e(0x3a5) = CONST 
    0x478e: JUMP v476e(0x3a5)

    Begin block 0x3a5
    prev=[0x3a4], succ=[]
    =================================
    0x3a6: RETURNPRIVATE v31darg0

}

function 0x3a7(v3a7arg0) private {
    Begin block 0x3a7
    prev=[], succ=[0x3ab]
    =================================
    0x3a8: v3a8(0x1) = CONST 
    0x3aa: v3aa = SLOAD v3a8(0x1)
    0x516e: v516e(0x3ab) = CONST 
    0x518e: JUMP v516e(0x3ab)

    Begin block 0x3ab
    prev=[0x3a7], succ=[]
    =================================
    0x3ad: RETURNPRIVATE v3a7arg0, v3aa

}

function 0x3ae(v3aearg0, v3aearg1) private {
    Begin block 0x3ae
    prev=[], succ=[0x3c5, 0x3ca]
    =================================
    0x3af: v3af(0x0) = CONST 
    0x3b1: v3b1 = SLOAD v3af(0x0)
    0x3b2: v3b2 = CALLER 
    0x3b3: v3b3(0x1) = CONST 
    0x3b5: v3b5(0xa0) = CONST 
    0x3b7: v3b7(0x2) = CONST 
    0x3b9: v3b9(0x10000000000000000000000000000000000000000) = EXP v3b7(0x2), v3b5(0xa0)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b9(0x10000000000000000000000000000000000000000), v3b3(0x1)
    0x3bd: v3bd = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b2
    0x3bf: v3bf = AND v3b1, v3ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c0: v3c0 = EQ v3bf, v3bd
    0x3c1: v3c1(0x3ca) = CONST 
    0x3c4: JUMPI v3c1(0x3ca), v3c0

    Begin block 0x3c5
    prev=[0x3ae], succ=[]
    =================================
    0x3c5: v3c5(0x0) = CONST 
    0x3c7: v3c7(0x0) = CONST 
    0x3c9: REVERT v3c7(0x0), v3c5(0x0)

    Begin block 0x3ca
    prev=[0x3ae], succ=[0x403]
    =================================
    0x3cb: v3cb(0x1) = CONST 
    0x3cf: SSTORE v3cb(0x1), v3aearg0
    0x3d0: v3d0(0x40) = CONST 
    0x3d3: v3d3 = MLOAD v3d0(0x40)
    0x3d6: MSTORE v3d3, v3aearg0
    0x3d8: v3d8 = MLOAD v3d0(0x40)
    0x3d9: v3d9(0x3704f6e22619e920002d21bc0d360a1f54b254769fbee7584a6c6857df9c8982) = CONST 
    0x3fd: v3fd = SUB v3d3, v3d8
    0x3fe: v3fe(0x20) = CONST 
    0x400: v400 = ADD v3fe(0x20), v3fd
    0x402: LOG1 v3d8, v400, v3d9(0x3704f6e22619e920002d21bc0d360a1f54b254769fbee7584a6c6857df9c8982)
    0x5b6e: v5b6e(0x403) = CONST 
    0x5b8e: JUMP v5b6e(0x403)

    Begin block 0x403
    prev=[0x3ca], succ=[0x404]
    =================================
    0x656e: v656e(0x404) = CONST 
    0x658e: JUMP v656e(0x404)

    Begin block 0x404
    prev=[0x403], succ=[]
    =================================
    0x406: RETURNPRIVATE v3aearg1

}

function 0x416(v416arg0, v416arg1) private {
    Begin block 0x416
    prev=[], succ=[0x42d, 0x432]
    =================================
    0x417: v417(0x0) = CONST 
    0x419: v419 = SLOAD v417(0x0)
    0x41a: v41a = CALLER 
    0x41b: v41b(0x1) = CONST 
    0x41d: v41d(0xa0) = CONST 
    0x41f: v41f(0x2) = CONST 
    0x421: v421(0x10000000000000000000000000000000000000000) = EXP v41f(0x2), v41d(0xa0)
    0x422: v422(0xffffffffffffffffffffffffffffffffffffffff) = SUB v421(0x10000000000000000000000000000000000000000), v41b(0x1)
    0x425: v425 = AND v422(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x427: v427 = AND v419, v422(0xffffffffffffffffffffffffffffffffffffffff)
    0x428: v428 = EQ v427, v425
    0x429: v429(0x432) = CONST 
    0x42c: JUMPI v429(0x432), v428

    Begin block 0x42d
    prev=[0x416], succ=[]
    =================================
    0x42d: v42d(0x0) = CONST 
    0x42f: v42f(0x0) = CONST 
    0x431: REVERT v42f(0x0), v42d(0x0)

    Begin block 0x432
    prev=[0x416], succ=[0x45b]
    =================================
    0x433: v433(0x0) = CONST 
    0x436: v436 = SLOAD v433(0x0)
    0x437: v437(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x44c: v44c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v437(0xffffffffffffffffffffffffffffffffffffffff)
    0x44d: v44d = AND v44c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v436
    0x44e: v44e(0x1) = CONST 
    0x450: v450(0xa0) = CONST 
    0x452: v452(0x2) = CONST 
    0x454: v454(0x10000000000000000000000000000000000000000) = EXP v452(0x2), v450(0xa0)
    0x455: v455(0xffffffffffffffffffffffffffffffffffffffff) = SUB v454(0x10000000000000000000000000000000000000000), v44e(0x1)
    0x457: v457 = AND v416arg0, v455(0xffffffffffffffffffffffffffffffffffffffff)
    0x458: v458 = OR v457, v44d
    0x45a: SSTORE v433(0x0), v458
    0x6f6e: v6f6e(0x45b) = CONST 
    0x6f8e: JUMP v6f6e(0x45b)

    Begin block 0x45b
    prev=[0x432], succ=[0x45c]
    =================================
    0x796e: v796e(0x45c) = CONST 
    0x798e: JUMP v796e(0x45c)

    Begin block 0x45c
    prev=[0x45b], succ=[]
    =================================
    0x45e: RETURNPRIVATE v416arg1

}

function 0x45f(v45farg0, v45farg1, v45farg2) private {
    Begin block 0x45f
    prev=[], succ=[0x4b1, 0x4d1]
    =================================
    0x460: v460(0x2a0a3b53eab12fe85bc54e6f46806c2d2fbfb931dccd517bfe4e9e5c50f7724d) = CONST 
    0x483: v483(0x40) = CONST 
    0x485: v485 = MLOAD v483(0x40)
    0x488: v488(0x20) = CONST 
    0x48a: v48a = ADD v488(0x20), v485
    0x48c: v48c(0x20) = CONST 
    0x48e: v48e = ADD v48c(0x20), v48a
    0x491: v491 = SUB v48e, v485
    0x493: MSTORE v485, v491
    0x497: v497 = MLOAD v45farg1
    0x499: MSTORE v48e, v497
    0x49a: v49a(0x20) = CONST 
    0x49c: v49c = ADD v49a(0x20), v48e
    0x4a0: v4a0 = MLOAD v45farg1
    0x4a2: v4a2(0x20) = CONST 
    0x4a4: v4a4 = ADD v4a2(0x20), v45farg1
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: v4ac = EQ v4a0, v4a9(0x0)
    0x4ad: v4ad(0x4d1) = CONST 
    0x4b0: JUMPI v4ad(0x4d1), v4ac

    Begin block 0x4b1
    prev=[0x45f, 0x4bf], succ=[0x4bf, 0x4d1]
    =================================
    0x4b1_0x0: v4b1_0 = PHI v4a4, v4cc
    0x4b1_0x1: v4b1_1 = PHI v49c, v4ca
    0x4b1_0x2: v4b1_2 = PHI v4a0, v4c4
    0x4b3: v4b3 = MLOAD v4b1_0
    0x4b5: MSTORE v4b1_1, v4b3
    0x4b6: v4b6(0x20) = CONST 
    0x4b9: v4b9 = GT v4b1_2, v4b6(0x20)
    0x4ba: v4ba = ISZERO v4b9
    0x4bb: v4bb(0x4d1) = CONST 
    0x4be: JUMPI v4bb(0x4d1), v4ba

    Begin block 0x4bf
    prev=[0x4b1], succ=[0x4b1]
    =================================
    0x4bf: v4bf(0x1f) = CONST 
    0x4bf_0x0: v4bf_0 = PHI v4a4, v4cc
    0x4bf_0x1: v4bf_1 = PHI v49c, v4ca
    0x4bf_0x2: v4bf_2 = PHI v4a0, v4c4
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v4bf(0x1f)
    0x4c4: v4c4 = ADD v4bf_2, v4c1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x4c6: v4c6(0x20) = CONST 
    0x4ca: v4ca = ADD v4c6(0x20), v4bf_1
    0x4cc: v4cc = ADD v4c6(0x20), v4bf_0
    0x4cd: v4cd(0x4b1) = CONST 
    0x4d0: JUMP v4cd(0x4b1)

    Begin block 0x4d1
    prev=[0x45f, 0x4b1], succ=[0x4e4, 0x4fd]
    =================================
    0x4d9: v4d9 = ADD v4a0, v49c
    0x4db: v4db(0x1f) = CONST 
    0x4dd: v4dd = AND v4db(0x1f), v4a0
    0x4df: v4df = ISZERO v4dd
    0x4e0: v4e0(0x4fd) = CONST 
    0x4e3: JUMPI v4e0(0x4fd), v4df

    Begin block 0x4e4
    prev=[0x4d1], succ=[0x4fd]
    =================================
    0x4e6: v4e6 = SUB v4d9, v4dd
    0x4e8: v4e8 = MLOAD v4e6
    0x4e9: v4e9(0x1) = CONST 
    0x4ec: v4ec(0x20) = CONST 
    0x4ee: v4ee = SUB v4ec(0x20), v4dd
    0x4ef: v4ef(0x100) = CONST 
    0x4f2: v4f2 = EXP v4ef(0x100), v4ee
    0x4f3: v4f3 = SUB v4f2, v4e9(0x1)
    0x4f4: v4f4 = NOT v4f3
    0x4f5: v4f5 = AND v4f4, v4e8
    0x4f7: MSTORE v4e6, v4f5
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4e6
    0x836e: v836e(0x4fd) = CONST 
    0x838e: JUMP v836e(0x4fd)

    Begin block 0x4fd
    prev=[0x4d1, 0x4e4], succ=[0x51c, 0x53c]
    =================================
    0x4fd_0x1: v4fd_1 = PHI v4d9, v4fa
    0x501: v501 = SUB v4fd_1, v485
    0x503: MSTORE v48a, v501
    0x505: v505 = MLOAD v45farg0
    0x507: MSTORE v4fd_1, v505
    0x509: v509 = MLOAD v45farg0
    0x50a: v50a(0x20) = CONST 
    0x50e: v50e = ADD v50a(0x20), v4fd_1
    0x511: v511 = ADD v45farg0, v50a(0x20)
    0x517: v517 = ISZERO v509
    0x518: v518(0x53c) = CONST 
    0x51b: JUMPI v518(0x53c), v517

    Begin block 0x51c
    prev=[0x4fd, 0x52a], succ=[0x52a, 0x53c]
    =================================
    0x51c_0x0: v51c_0 = PHI v511, v537
    0x51c_0x1: v51c_1 = PHI v50e, v535
    0x51c_0x2: v51c_2 = PHI v509, v52f
    0x51e: v51e = MLOAD v51c_0
    0x520: MSTORE v51c_1, v51e
    0x521: v521(0x20) = CONST 
    0x524: v524 = GT v51c_2, v521(0x20)
    0x525: v525 = ISZERO v524
    0x526: v526(0x53c) = CONST 
    0x529: JUMPI v526(0x53c), v525

    Begin block 0x52a
    prev=[0x51c], succ=[0x51c]
    =================================
    0x52a: v52a(0x1f) = CONST 
    0x52a_0x0: v52a_0 = PHI v511, v537
    0x52a_0x1: v52a_1 = PHI v50e, v535
    0x52a_0x2: v52a_2 = PHI v509, v52f
    0x52c: v52c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v52a(0x1f)
    0x52f: v52f = ADD v52a_2, v52c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x531: v531(0x20) = CONST 
    0x535: v535 = ADD v531(0x20), v52a_1
    0x537: v537 = ADD v531(0x20), v52a_0
    0x538: v538(0x51c) = CONST 
    0x53b: JUMP v538(0x51c)

    Begin block 0x53c
    prev=[0x4fd, 0x51c], succ=[0x54f, 0x14cec]
    =================================
    0x544: v544 = ADD v509, v50e
    0x546: v546(0x1f) = CONST 
    0x548: v548 = AND v546(0x1f), v509
    0x54a: v54a = ISZERO v548
    0x54b: v54b(0x14cec) = CONST 
    0x54e: JUMPI v54b(0x14cec), v54a

    Begin block 0x54f
    prev=[0x53c], succ=[0x1fc3d]
    =================================
    0x551: v551 = SUB v544, v548
    0x553: v553 = MLOAD v551
    0x554: v554(0x1) = CONST 
    0x557: v557(0x20) = CONST 
    0x559: v559 = SUB v557(0x20), v548
    0x55a: v55a(0x100) = CONST 
    0x55d: v55d = EXP v55a(0x100), v559
    0x55e: v55e = SUB v55d, v554(0x1)
    0x55f: v55f = NOT v55e
    0x560: v560 = AND v55f, v553
    0x562: MSTORE v551, v560
    0x563: v563(0x20) = CONST 
    0x565: v565 = ADD v563(0x20), v551
    0x8d6e: v8d6e(0x1fc3d) = CONST 
    0x8d8e: JUMP v8d6e(0x1fc3d)

    Begin block 0x1fc3d
    prev=[0x54f], succ=[0x28ec9]
    =================================
    0x1fc45: v1fc45(0x40) = CONST 
    0x1fc47: v1fc47 = MLOAD v1fc45(0x40)
    0x1fc4a: v1fc4a = SUB v565, v1fc47
    0x1fc4c: LOG1 v1fc47, v1fc4a, v460(0x2a0a3b53eab12fe85bc54e6f46806c2d2fbfb931dccd517bfe4e9e5c50f7724d)
    0x28e43: v28e43(0x28ec9) = CONST 
    0x28e63: JUMP v28e43(0x28ec9)

    Begin block 0x28ec9
    prev=[0x1fc3d], succ=[]
    =================================
    0x28ecc: RETURNPRIVATE v45farg2

    Begin block 0x14cec
    prev=[0x53c], succ=[0x28ea6]
    =================================
    0x14cf4: v14cf4(0x40) = CONST 
    0x14cf6: v14cf6 = MLOAD v14cf4(0x40)
    0x14cf9: v14cf9 = SUB v544, v14cf6
    0x14cfb: LOG1 v14cf6, v14cf9, v460(0x2a0a3b53eab12fe85bc54e6f46806c2d2fbfb931dccd517bfe4e9e5c50f7724d)
    0x1def2: v1def2(0x28ea6) = CONST 
    0x1df12: JUMP v1def2(0x28ea6)

    Begin block 0x28ea6
    prev=[0x14cec], succ=[]
    =================================
    0x28ea9: RETURNPRIVATE v45farg2

}

function enabled()() public {
    Begin block 0x98
    prev=[], succ=[0x9f, 0xa0]
    =================================
    0x99: v99 = CALLVALUE 
    0x9a: v9a = ISZERO v99
    0x9b: v9b(0xa0) = CONST 
    0x9e: JUMPI v9b(0xa0), v9a

    Begin block 0x9f
    prev=[0x98], succ=[]
    =================================
    0x9f: THROW 

    Begin block 0xa0
    prev=[0x98], succ=[0x200]
    =================================
    0xa1: va1(0xa8) = CONST 
    0xa4: va4(0x200) = CONST 
    0xa7: JUMP va4(0x200)

    Begin block 0x200
    prev=[0xa0], succ=[0xa8]
    =================================
    0x201: v201(0x2) = CONST 
    0x203: v203 = SLOAD v201(0x2)
    0x204: v204(0xff) = CONST 
    0x206: v206 = AND v204(0xff), v203
    0x208: JUMP va1(0xa8)

    Begin block 0xa8
    prev=[0x200], succ=[]
    =================================
    0xa9: va9(0x40) = CONST 
    0xac: vac = MLOAD va9(0x40)
    0xae: vae = ISZERO v206
    0xaf: vaf = ISZERO vae
    0xb1: MSTORE vac, vaf
    0xb2: vb2 = MLOAD va9(0x40)
    0xb6: vb6 = SUB vac, vb2
    0xb7: vb7(0x20) = CONST 
    0xb9: vb9 = ADD vb7(0x20), vb6
    0xbb: RETURN vb2, vb9

}

function sendText(string,string)() public {
    Begin block 0xbc
    prev=[], succ=[0x12f3c]
    =================================
    0xbd: vbd(0x12f3c) = CONST 
    0xc0: vc0(0x4) = CONST 
    0xc4: vc4 = CALLDATALOAD vc0(0x4)
    0xc6: vc6(0x20) = CONST 
    0xc8: vc8(0x24) = ADD vc6(0x20), vc0(0x4)
    0xcb: vcb = ADD vc0(0x4), vc4
    0xcd: vcd = CALLDATALOAD vcb
    0xcf: vcf(0x20) = CONST 
    0xd1: vd1 = ADD vcf(0x20), vcb
    0xd5: vd5(0x1f) = CONST 
    0xd7: vd7 = ADD vd5(0x1f), vcd
    0xd8: vd8(0x20) = CONST 
    0xdc: vdc = DIV vd7, vd8(0x20)
    0xdd: vdd = MUL vdc, vd8(0x20)
    0xde: vde(0x20) = CONST 
    0xe0: ve0 = ADD vde(0x20), vdd
    0xe1: ve1(0x40) = CONST 
    0xe3: ve3 = MLOAD ve1(0x40)
    0xe6: ve6 = ADD ve3, ve0
    0xe7: ve7(0x40) = CONST 
    0xe9: MSTORE ve7(0x40), ve6
    0xf1: MSTORE ve3, vcd
    0xf2: vf2(0x20) = CONST 
    0xf4: vf4 = ADD vf2(0x20), ve3
    0xfa: CALLDATACOPY vf4, vd1, vcd
    0xfd: vfd(0x40) = CONST 
    0x100: v100 = MLOAD vfd(0x40)
    0x101: v101(0x20) = CONST 
    0x103: v103(0x1f) = CONST 
    0x106: v106 = CALLDATALOAD vc8(0x24)
    0x108: v108 = ADD vc0(0x4), v106
    0x10a: v10a = CALLDATALOAD v108
    0x10d: v10d = ADD v10a, v103(0x1f)
    0x110: v110 = DIV v10d, v101(0x20)
    0x112: v112 = MUL v101(0x20), v110
    0x114: v114 = ADD v100, v112
    0x116: v116 = ADD v101(0x20), v114
    0x119: MSTORE vfd(0x40), v116
    0x11c: MSTORE v100, v10a
    0x121: v121(0x44) = ADD v101(0x20), vc8(0x24)
    0x128: v128 = ADD v101(0x20), v108
    0x131: v131 = ADD v100, v101(0x20)
    0x137: CALLDATACOPY v131, v128, v10a
    0x13c: v13c(0x209) = CONST 
    0x146: CALLPRIVATE v13c(0x209), v100, ve3, vbd(0x12f3c)

    Begin block 0x12f3c
    prev=[0xbc], succ=[]
    =================================
    0x12f3d: STOP 

}

