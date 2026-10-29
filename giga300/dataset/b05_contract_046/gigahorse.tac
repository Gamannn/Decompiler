// ---- Gigahorse recovered facts ----
// Contract: b05_contract_046
// Public functions (9):
//   buyTokens(address)  [0xec8ac4d8]
//   creator()  [0x2d05d3f]
//   deadline()  [0x29dcb0cf]
//   fallback()  [0x00000000]
//   payout()  [0x63bd1d4a]
//   setDeadline(uint256)  [0x195199f6]
//   setPrice(uint256)  [0x91b7f5ed]
//   tokenContract()  [0x55a373d6]
//   tokenPrice()  [0x7ff9b596]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xfe28]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xa428: va428(0xfe28) = CONST 
    0xa448: JUMPI va428(0xfe28), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x10828]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0xae28: vae28(0x10828) = CONST 
    0xae48: JUMPI vae28(0x10828), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11228]
    =================================
    0x42: v42(0x195199f6) = CONST 
    0x47: v47 = EQ v42(0x195199f6), v35
    0xb828: vb828(0x11228) = CONST 
    0xb848: JUMPI vb828(0x11228), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x11c28]
    =================================
    0x4d: v4d(0x29dcb0cf) = CONST 
    0x52: v52 = EQ v4d(0x29dcb0cf), v35
    0xc228: vc228(0x11c28) = CONST 
    0xc248: JUMPI vc228(0x11c28), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x12628]
    =================================
    0x58: v58(0x55a373d6) = CONST 
    0x5d: v5d = EQ v58(0x55a373d6), v35
    0xcc28: vcc28(0x12628) = CONST 
    0xcc48: JUMPI vcc28(0x12628), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x13028]
    =================================
    0x63: v63(0x63bd1d4a) = CONST 
    0x68: v68 = EQ v63(0x63bd1d4a), v35
    0xd628: vd628(0x13028) = CONST 
    0xd648: JUMPI vd628(0x13028), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x13a28]
    =================================
    0x6e: v6e(0x7ff9b596) = CONST 
    0x73: v73 = EQ v6e(0x7ff9b596), v35
    0xe028: ve028(0x13a28) = CONST 
    0xe048: JUMPI ve028(0x13a28), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x14428]
    =================================
    0x79: v79(0x91b7f5ed) = CONST 
    0x7e: v7e = EQ v79(0x91b7f5ed), v35
    0xea28: vea28(0x14428) = CONST 
    0xea48: JUMPI vea28(0x14428), v7e

    Begin block 0x83
    prev=[0x78], succ=[0xfe28, 0x14e28]
    =================================
    0x84: v84(0xec8ac4d8) = CONST 
    0x89: v89 = EQ v84(0xec8ac4d8), v35
    0xf428: vf428(0x14e28) = CONST 
    0xf448: JUMPI vf428(0x14e28), v89

    Begin block 0xfe28
    prev=[0x0, 0x83], succ=[]
    =================================
    0xfe48: vfe48(0x8e) = CONST 
    0xfe68: CALLPRIVATE vfe48(0x8e)

    Begin block 0x14e28
    prev=[0x83], succ=[]
    =================================
    0x14e48: v14e48(0x208) = CONST 
    0x14e68: CALLPRIVATE v14e48(0x208)

    Begin block 0x14428
    prev=[0x78], succ=[]
    =================================
    0x14448: v14448(0x1db) = CONST 
    0x14468: CALLPRIVATE v14448(0x1db)

    Begin block 0x13a28
    prev=[0x6d], succ=[]
    =================================
    0x13a48: v13a48(0x1b0) = CONST 
    0x13a68: CALLPRIVATE v13a48(0x1b0)

    Begin block 0x13028
    prev=[0x62], succ=[]
    =================================
    0x13048: v13048(0x199) = CONST 
    0x13068: CALLPRIVATE v13048(0x199)

    Begin block 0x12628
    prev=[0x57], succ=[]
    =================================
    0x12648: v12648(0x142) = CONST 
    0x12668: CALLPRIVATE v12648(0x142)

    Begin block 0x11c28
    prev=[0x4c], succ=[]
    =================================
    0x11c48: v11c48(0x117) = CONST 
    0x11c68: CALLPRIVATE v11c48(0x117)

    Begin block 0x11228
    prev=[0x41], succ=[]
    =================================
    0x11248: v11248(0xea) = CONST 
    0x11268: CALLPRIVATE v11248(0xea)

    Begin block 0x10828
    prev=[0xd], succ=[]
    =================================
    0x10848: v10848(0x93) = CONST 
    0x10868: CALLPRIVATE v10848(0x93)

}

function deadline()() public {
    Begin block 0x117
    prev=[], succ=[0x11f, 0x123]
    =================================
    0x118: v118 = CALLVALUE 
    0x11a: v11a = ISZERO v118
    0x11b: v11b(0x123) = CONST 
    0x11e: JUMPI v11b(0x123), v11a

    Begin block 0x11f
    prev=[0x117], succ=[]
    =================================
    0x11f: v11f(0x0) = CONST 
    0x122: REVERT v11f(0x0), v11f(0x0)

    Begin block 0x123
    prev=[0x117], succ=[0x2c3]
    =================================
    0x125: v125(0x12c) = CONST 
    0x128: v128(0x2c3) = CONST 
    0x12b: JUMP v128(0x2c3)

    Begin block 0x2c3
    prev=[0x123], succ=[0x12c]
    =================================
    0x2c4: v2c4(0x3) = CONST 
    0x2c6: v2c6 = SLOAD v2c4(0x3)
    0x2c8: JUMP v125(0x12c)

    Begin block 0x12c
    prev=[0x2c3], succ=[]
    =================================
    0x12d: v12d(0x40) = CONST 
    0x12f: v12f = MLOAD v12d(0x40)
    0x133: MSTORE v12f, v2c6
    0x134: v134(0x20) = CONST 
    0x136: v136 = ADD v134(0x20), v12f
    0x13a: v13a(0x40) = CONST 
    0x13c: v13c = MLOAD v13a(0x40)
    0x13f: v13f = SUB v136, v13c
    0x141: RETURN v13c, v13f

}

function tokenContract()() public {
    Begin block 0x142
    prev=[], succ=[0x14a, 0x14e]
    =================================
    0x143: v143 = CALLVALUE 
    0x145: v145 = ISZERO v143
    0x146: v146(0x14e) = CONST 
    0x149: JUMPI v146(0x14e), v145

    Begin block 0x14a
    prev=[0x142], succ=[]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14d: REVERT v14a(0x0), v14a(0x0)

    Begin block 0x14e
    prev=[0x142], succ=[0x2c9]
    =================================
    0x150: v150(0x157) = CONST 
    0x153: v153(0x2c9) = CONST 
    0x156: JUMP v153(0x2c9)

    Begin block 0x2c9
    prev=[0x14e], succ=[0x157]
    =================================
    0x2ca: v2ca(0x1) = CONST 
    0x2cc: v2cc(0x0) = CONST 
    0x2cf: v2cf = SLOAD v2ca(0x1)
    0x2d1: v2d1(0x100) = CONST 
    0x2d4: v2d4(0x1) = EXP v2d1(0x100), v2cc(0x0)
    0x2d6: v2d6 = DIV v2cf, v2d4(0x1)
    0x2d7: v2d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ec: v2ec = AND v2d7(0xffffffffffffffffffffffffffffffffffffffff), v2d6
    0x2ee: JUMP v150(0x157)

    Begin block 0x157
    prev=[0x2c9], succ=[]
    =================================
    0x158: v158(0x40) = CONST 
    0x15a: v15a = MLOAD v158(0x40)
    0x15d: v15d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x172: v172 = AND v15d(0xffffffffffffffffffffffffffffffffffffffff), v2ec
    0x173: v173(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188: v188 = AND v173(0xffffffffffffffffffffffffffffffffffffffff), v172
    0x18a: MSTORE v15a, v188
    0x18b: v18b(0x20) = CONST 
    0x18d: v18d = ADD v18b(0x20), v15a
    0x191: v191(0x40) = CONST 
    0x193: v193 = MLOAD v191(0x40)
    0x196: v196 = SUB v18d, v193
    0x198: RETURN v193, v196

}

function payout()() public {
    Begin block 0x199
    prev=[], succ=[0x1a1, 0x1a5]
    =================================
    0x19a: v19a = CALLVALUE 
    0x19c: v19c = ISZERO v19a
    0x19d: v19d(0x1a5) = CONST 
    0x1a0: JUMPI v19d(0x1a5), v19c

    Begin block 0x1a1
    prev=[0x199], succ=[]
    =================================
    0x1a1: v1a1(0x0) = CONST 
    0x1a4: REVERT v1a1(0x0), v1a1(0x0)

    Begin block 0x1a5
    prev=[0x199], succ=[0x1ae]
    =================================
    0x1a7: v1a7(0x1ae) = CONST 
    0x1aa: v1aa(0x2ef) = CONST 
    0x1ad: CALLPRIVATE v1aa(0x2ef), v1a7(0x1ae)

    Begin block 0x1ae
    prev=[0x1a5], succ=[]
    =================================
    0x1af: STOP 

}

function tokenPrice()() public {
    Begin block 0x1b0
    prev=[], succ=[0x1b8, 0x1bc]
    =================================
    0x1b1: v1b1 = CALLVALUE 
    0x1b3: v1b3 = ISZERO v1b1
    0x1b4: v1b4(0x1bc) = CONST 
    0x1b7: JUMPI v1b4(0x1bc), v1b3

    Begin block 0x1b8
    prev=[0x1b0], succ=[]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1bb: REVERT v1b8(0x0), v1b8(0x0)

    Begin block 0x1bc
    prev=[0x1b0], succ=[0x370]
    =================================
    0x1be: v1be(0x1c5) = CONST 
    0x1c1: v1c1(0x370) = CONST 
    0x1c4: JUMP v1c1(0x370)

    Begin block 0x370
    prev=[0x1bc], succ=[0x1c5]
    =================================
    0x371: v371(0x2) = CONST 
    0x373: v373 = SLOAD v371(0x2)
    0x375: JUMP v1be(0x1c5)

    Begin block 0x1c5
    prev=[0x370], succ=[]
    =================================
    0x1c6: v1c6(0x40) = CONST 
    0x1c8: v1c8 = MLOAD v1c6(0x40)
    0x1cc: MSTORE v1c8, v373
    0x1cd: v1cd(0x20) = CONST 
    0x1cf: v1cf = ADD v1cd(0x20), v1c8
    0x1d3: v1d3(0x40) = CONST 
    0x1d5: v1d5 = MLOAD v1d3(0x40)
    0x1d8: v1d8 = SUB v1cf, v1d5
    0x1da: RETURN v1d5, v1d8

}

function setPrice(uint256)() public {
    Begin block 0x1db
    prev=[], succ=[0x1e3, 0x1e7]
    =================================
    0x1dc: v1dc = CALLVALUE 
    0x1de: v1de = ISZERO v1dc
    0x1df: v1df(0x1e7) = CONST 
    0x1e2: JUMPI v1df(0x1e7), v1de

    Begin block 0x1e3
    prev=[0x1db], succ=[]
    =================================
    0x1e3: v1e3(0x0) = CONST 
    0x1e6: REVERT v1e3(0x0), v1e3(0x0)

    Begin block 0x1e7
    prev=[0x1db], succ=[0x206]
    =================================
    0x1e9: v1e9(0x206) = CONST 
    0x1ec: v1ec(0x4) = CONST 
    0x1ef: v1ef = CALLDATASIZE 
    0x1f0: v1f0 = SUB v1ef, v1ec(0x4)
    0x1f2: v1f2 = ADD v1ec(0x4), v1f0
    0x1f6: v1f6 = CALLDATALOAD v1ec(0x4)
    0x1f8: v1f8(0x20) = CONST 
    0x1fa: v1fa(0x24) = ADD v1f8(0x20), v1ec(0x4)
    0x202: v202(0x376) = CONST 
    0x205: CALLPRIVATE v202(0x376), v1f6, v1e9(0x206)

    Begin block 0x206
    prev=[0x1e7], succ=[]
    =================================
    0x207: STOP 

}

function buyTokens(address)() public {
    Begin block 0x208
    prev=[], succ=[0x23c]
    =================================
    0x209: v209(0x23c) = CONST 
    0x20c: v20c(0x4) = CONST 
    0x20f: v20f = CALLDATASIZE 
    0x210: v210 = SUB v20f, v20c(0x4)
    0x212: v212 = ADD v20c(0x4), v210
    0x216: v216 = CALLDATALOAD v20c(0x4)
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22c: v22c = AND v217(0xffffffffffffffffffffffffffffffffffffffff), v216
    0x22e: v22e(0x20) = CONST 
    0x230: v230(0x24) = ADD v22e(0x20), v20c(0x4)
    0x238: v238(0x3d6) = CONST 
    0x23b: CALLPRIVATE v238(0x3d6), v22c, v209(0x23c)

    Begin block 0x23c
    prev=[0x208], succ=[]
    =================================
    0x23d: STOP 

}

function 0x263(v263arg0, v263arg1) private {
    Begin block 0x263
    prev=[], succ=[0x2b9, 0x519c]
    =================================
    0x264: v264(0x0) = CONST 
    0x268: v268 = SLOAD v264(0x0)
    0x26a: v26a(0x100) = CONST 
    0x26d: v26d(0x1) = EXP v26a(0x100), v264(0x0)
    0x26f: v26f = DIV v268, v26d(0x1)
    0x270: v270(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x285: v285 = AND v270(0xffffffffffffffffffffffffffffffffffffffff), v26f
    0x286: v286(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29b: v29b = AND v286(0xffffffffffffffffffffffffffffffffffffffff), v285
    0x29c: v29c = CALLER 
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b2: v2b2 = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x2b3: v2b3 = EQ v2b2, v29b
    0x2b4: v2b4 = ISZERO v2b3
    0x2b5: v2b5(0x519c) = CONST 
    0x2b8: JUMPI v2b5(0x519c), v2b4

    Begin block 0x2b9
    prev=[0x263], succ=[0x51e0]
    =================================
    0x2ba: v2ba(0x3) = CONST 
    0x2be: SSTORE v2ba(0x3), v263arg0
    0xa9e: va9e(0x51e0) = CONST 
    0xabe: JUMP va9e(0x51e0)

    Begin block 0x51e0
    prev=[0x2b9], succ=[]
    =================================
    0x51e2: RETURNPRIVATE v263arg1

    Begin block 0x519c
    prev=[0x263], succ=[]
    =================================
    0x519e: RETURNPRIVATE v263arg1

}

function 0x2ef(v2efarg0) private {
    Begin block 0x2ef
    prev=[], succ=[0x364, 0x36d]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f4: v2f4 = SLOAD v2f0(0x0)
    0x2f6: v2f6(0x100) = CONST 
    0x2f9: v2f9(0x1) = EXP v2f6(0x100), v2f0(0x0)
    0x2fb: v2fb = DIV v2f4, v2f9(0x1)
    0x2fc: v2fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x311: v311 = AND v2fc(0xffffffffffffffffffffffffffffffffffffffff), v2fb
    0x312: v312(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x327: v327 = AND v312(0xffffffffffffffffffffffffffffffffffffffff), v311
    0x328: v328(0x8fc) = CONST 
    0x32b: v32b = ADDRESS 
    0x32c: v32c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x341: v341 = AND v32c(0xffffffffffffffffffffffffffffffffffffffff), v32b
    0x342: v342 = BALANCE v341
    0x345: v345 = ISZERO v342
    0x346: v346 = MUL v345, v328(0x8fc)
    0x348: v348(0x40) = CONST 
    0x34a: v34a = MLOAD v348(0x40)
    0x34b: v34b(0x0) = CONST 
    0x34d: v34d(0x40) = CONST 
    0x34f: v34f = MLOAD v34d(0x40)
    0x352: v352 = SUB v34a, v34f
    0x357: v357 = CALL v346, v327, v342, v34f, v352, v34f, v34b(0x0)
    0x35d: v35d = ISZERO v357
    0x35f: v35f = ISZERO v35d
    0x360: v360(0x36d) = CONST 
    0x363: JUMPI v360(0x36d), v35f

    Begin block 0x364
    prev=[0x2ef], succ=[]
    =================================
    0x364: v364 = RETURNDATASIZE 
    0x365: v365(0x0) = CONST 
    0x368: RETURNDATACOPY v365(0x0), v365(0x0), v364
    0x369: v369 = RETURNDATASIZE 
    0x36a: v36a(0x0) = CONST 
    0x36c: REVERT v36a(0x0), v369

    Begin block 0x36d
    prev=[0x2ef], succ=[]
    =================================
    0x36f: RETURNPRIVATE v2efarg0

}

function 0x376(v376arg0, v376arg1) private {
    Begin block 0x376
    prev=[], succ=[0x3cc, 0x51be]
    =================================
    0x377: v377(0x0) = CONST 
    0x37b: v37b = SLOAD v377(0x0)
    0x37d: v37d(0x100) = CONST 
    0x380: v380(0x1) = EXP v37d(0x100), v377(0x0)
    0x382: v382 = DIV v37b, v380(0x1)
    0x383: v383(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x398: v398 = AND v383(0xffffffffffffffffffffffffffffffffffffffff), v382
    0x399: v399(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ae: v3ae = AND v399(0xffffffffffffffffffffffffffffffffffffffff), v398
    0x3af: v3af = CALLER 
    0x3b0: v3b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c5: v3c5 = AND v3b0(0xffffffffffffffffffffffffffffffffffffffff), v3af
    0x3c6: v3c6 = EQ v3c5, v3ae
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8(0x51be) = CONST 
    0x3cb: JUMPI v3c8(0x51be), v3c7

    Begin block 0x3cc
    prev=[0x376], succ=[0x5202]
    =================================
    0x3cd: v3cd(0x2) = CONST 
    0x3d1: SSTORE v3cd(0x2), v376arg0
    0x149e: v149e(0x5202) = CONST 
    0x14be: JUMP v149e(0x5202)

    Begin block 0x5202
    prev=[0x3cc], succ=[]
    =================================
    0x5204: RETURNPRIVATE v376arg1

    Begin block 0x51be
    prev=[0x376], succ=[]
    =================================
    0x51c0: RETURNPRIVATE v376arg1

}

function 0x3d6(v3d6arg0, v3d6arg1) private {
    Begin block 0x3d6
    prev=[], succ=[0x3e2, 0x3e9]
    =================================
    0x3d7: v3d7(0x3) = CONST 
    0x3d9: v3d9 = SLOAD v3d7(0x3)
    0x3da: v3da = TIMESTAMP 
    0x3db: v3db = LT v3da, v3d9
    0x3dd: v3dd = ISZERO v3db
    0x3de: v3de(0x3e9) = CONST 
    0x3e1: JUMPI v3de(0x3e9), v3dd

    Begin block 0x3e2
    prev=[0x3d6], succ=[0x3e9]
    =================================
    0x3e3: v3e3(0x0) = CONST 
    0x3e5: v3e5(0x2) = CONST 
    0x3e7: v3e7 = SLOAD v3e5(0x2)
    0x3e8: v3e8 = GT v3e7, v3e3(0x0)
    0x1e9e: v1e9e(0x3e9) = CONST 
    0x1ebe: JUMP v1e9e(0x3e9)

    Begin block 0x3e9
    prev=[0x3d6, 0x3e2], succ=[0x3f0, 0x508]
    =================================
    0x3e9_0x0: v3e9_0 = PHI v3db, v3e8
    0x3eb: v3eb = ISZERO v3e9_0
    0x3ec: v3ec(0x508) = CONST 
    0x3ef: JUMPI v3ec(0x508), v3eb

    Begin block 0x3f0
    prev=[0x3e9], succ=[0x445, 0x446]
    =================================
    0x3f1: v3f1(0x1) = CONST 
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: v3f6 = SLOAD v3f1(0x1)
    0x3f8: v3f8(0x100) = CONST 
    0x3fb: v3fb(0x1) = EXP v3f8(0x100), v3f3(0x0)
    0x3fd: v3fd = DIV v3f6, v3fb(0x1)
    0x3fe: v3fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x413: v413 = AND v3fe(0xffffffffffffffffffffffffffffffffffffffff), v3fd
    0x414: v414(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x429: v429 = AND v414(0xffffffffffffffffffffffffffffffffffffffff), v413
    0x42a: v42a(0xa9059cbb) = CONST 
    0x430: v430(0x2) = CONST 
    0x432: v432 = SLOAD v430(0x2)
    0x433: v433 = CALLVALUE 
    0x434: v434(0xde0b6b3a7640000) = CONST 
    0x43d: v43d = MUL v434(0xde0b6b3a7640000), v433
    0x43f: v43f = ISZERO v432
    0x440: v440 = ISZERO v43f
    0x441: v441(0x446) = CONST 
    0x444: JUMPI v441(0x446), v440

    Begin block 0x445
    prev=[0x3f0], succ=[]
    =================================
    0x445: THROW 

    Begin block 0x446
    prev=[0x3f0], succ=[0x4c8, 0x4cc]
    =================================
    0x447: v447 = DIV v43d, v432
    0x448: v448(0x40) = CONST 
    0x44a: v44a = MLOAD v448(0x40)
    0x44c: v44c(0xffffffff) = CONST 
    0x451: v451 = AND v44c(0xffffffff), v42a(0xa9059cbb)
    0x452: v452(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x470: v470 = MUL v452(0x100000000000000000000000000000000000000000000000000000000), v451
    0x472: MSTORE v44a, v470
    0x473: v473(0x4) = CONST 
    0x475: v475 = ADD v473(0x4), v44a
    0x478: v478(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x48d: v48d = AND v478(0xffffffffffffffffffffffffffffffffffffffff), v3d6arg0
    0x48e: v48e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a3: v4a3 = AND v48e(0xffffffffffffffffffffffffffffffffffffffff), v48d
    0x4a5: MSTORE v475, v4a3
    0x4a6: v4a6(0x20) = CONST 
    0x4a8: v4a8 = ADD v4a6(0x20), v475
    0x4ab: MSTORE v4a8, v447
    0x4ac: v4ac(0x20) = CONST 
    0x4ae: v4ae = ADD v4ac(0x20), v4a8
    0x4b3: v4b3(0x20) = CONST 
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4ba: v4ba = SUB v4ae, v4b7
    0x4bc: v4bc(0x0) = CONST 
    0x4c0: v4c0 = EXTCODESIZE v429
    0x4c1: v4c1 = ISZERO v4c0
    0x4c3: v4c3 = ISZERO v4c1
    0x4c4: v4c4(0x4cc) = CONST 
    0x4c7: JUMPI v4c4(0x4cc), v4c3

    Begin block 0x4c8
    prev=[0x446], succ=[]
    =================================
    0x4c8: v4c8(0x0) = CONST 
    0x4cb: REVERT v4c8(0x0), v4c8(0x0)

    Begin block 0x4cc
    prev=[0x446], succ=[0x4d7, 0x4e0]
    =================================
    0x4ce: v4ce = GAS 
    0x4cf: v4cf = CALL v4ce, v429, v4bc(0x0), v4b7, v4ba, v4b7, v4b3(0x20)
    0x4d0: v4d0 = ISZERO v4cf
    0x4d2: v4d2 = ISZERO v4d0
    0x4d3: v4d3(0x4e0) = CONST 
    0x4d6: JUMPI v4d3(0x4e0), v4d2

    Begin block 0x4d7
    prev=[0x4cc], succ=[]
    =================================
    0x4d7: v4d7 = RETURNDATASIZE 
    0x4d8: v4d8(0x0) = CONST 
    0x4db: RETURNDATACOPY v4d8(0x0), v4d8(0x0), v4d7
    0x4dc: v4dc = RETURNDATASIZE 
    0x4dd: v4dd(0x0) = CONST 
    0x4df: REVERT v4dd(0x0), v4dc

    Begin block 0x4e0
    prev=[0x4cc], succ=[0x4f2, 0x4f6]
    =================================
    0x4e5: v4e5(0x40) = CONST 
    0x4e7: v4e7 = MLOAD v4e5(0x40)
    0x4e8: v4e8 = RETURNDATASIZE 
    0x4e9: v4e9(0x20) = CONST 
    0x4ec: v4ec = LT v4e8, v4e9(0x20)
    0x4ed: v4ed = ISZERO v4ec
    0x4ee: v4ee(0x4f6) = CONST 
    0x4f1: JUMPI v4ee(0x4f6), v4ed

    Begin block 0x4f2
    prev=[0x4e0], succ=[]
    =================================
    0x4f2: v4f2(0x0) = CONST 
    0x4f5: REVERT v4f2(0x0), v4f2(0x0)

    Begin block 0x4f6
    prev=[0x4e0], succ=[0x508]
    =================================
    0x4f8: v4f8 = ADD v4e7, v4e8
    0x4fc: v4fc = MLOAD v4e7
    0x4fe: v4fe(0x20) = CONST 
    0x500: v500 = ADD v4fe(0x20), v4e7
    0x289e: v289e(0x508) = CONST 
    0x28be: JUMP v289e(0x508)

    Begin block 0x508
    prev=[0x3e9, 0x4f6], succ=[0x50f, 0x513]
    =================================
    0x508_0x0: v508_0 = PHI v3db, v3e8, v4fc
    0x509: v509 = ISZERO v508_0
    0x50a: v50a = ISZERO v509
    0x50b: v50b(0x513) = CONST 
    0x50e: JUMPI v50b(0x513), v50a

    Begin block 0x50f
    prev=[0x508], succ=[]
    =================================
    0x50f: v50f(0x0) = CONST 
    0x512: REVERT v50f(0x0), v50f(0x0)

    Begin block 0x513
    prev=[0x508], succ=[]
    =================================
    0x515: RETURNPRIVATE v3d6arg1

}

function fallback()() public {
    Begin block 0x8e
    prev=[], succ=[]
    =================================
    0x8f: v8f(0x0) = CONST 
    0x92: REVERT v8f(0x0), v8f(0x0)

}

function creator()() public {
    Begin block 0x93
    prev=[], succ=[0x9b, 0x9f]
    =================================
    0x94: v94 = CALLVALUE 
    0x96: v96 = ISZERO v94
    0x97: v97(0x9f) = CONST 
    0x9a: JUMPI v97(0x9f), v96

    Begin block 0x9b
    prev=[0x93], succ=[]
    =================================
    0x9b: v9b(0x0) = CONST 
    0x9e: REVERT v9b(0x0), v9b(0x0)

    Begin block 0x9f
    prev=[0x93], succ=[0x23e]
    =================================
    0xa1: va1(0xa8) = CONST 
    0xa4: va4(0x23e) = CONST 
    0xa7: JUMP va4(0x23e)

    Begin block 0x23e
    prev=[0x9f], succ=[0xa8]
    =================================
    0x23f: v23f(0x0) = CONST 
    0x243: v243 = SLOAD v23f(0x0)
    0x245: v245(0x100) = CONST 
    0x248: v248(0x1) = EXP v245(0x100), v23f(0x0)
    0x24a: v24a = DIV v243, v248(0x1)
    0x24b: v24b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x260: v260 = AND v24b(0xffffffffffffffffffffffffffffffffffffffff), v24a
    0x262: JUMP va1(0xa8)

    Begin block 0xa8
    prev=[0x23e], succ=[]
    =================================
    0xa9: va9(0x40) = CONST 
    0xab: vab = MLOAD va9(0x40)
    0xae: vae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3: vc3 = AND vae(0xffffffffffffffffffffffffffffffffffffffff), v260
    0xc4: vc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9: vd9 = AND vc4(0xffffffffffffffffffffffffffffffffffffffff), vc3
    0xdb: MSTORE vab, vd9
    0xdc: vdc(0x20) = CONST 
    0xde: vde = ADD vdc(0x20), vab
    0xe2: ve2(0x40) = CONST 
    0xe4: ve4 = MLOAD ve2(0x40)
    0xe7: ve7 = SUB vde, ve4
    0xe9: RETURN ve4, ve7

}

function setDeadline(uint256)() public {
    Begin block 0xea
    prev=[], succ=[0xf2, 0xf6]
    =================================
    0xeb: veb = CALLVALUE 
    0xed: ved = ISZERO veb
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xea], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xea], succ=[0x115]
    =================================
    0xf8: vf8(0x115) = CONST 
    0xfb: vfb(0x4) = CONST 
    0xfe: vfe = CALLDATASIZE 
    0xff: vff = SUB vfe, vfb(0x4)
    0x101: v101 = ADD vfb(0x4), vff
    0x105: v105 = CALLDATALOAD vfb(0x4)
    0x107: v107(0x20) = CONST 
    0x109: v109(0x24) = ADD v107(0x20), vfb(0x4)
    0x111: v111(0x263) = CONST 
    0x114: CALLPRIVATE v111(0x263), v105, vf8(0x115)

    Begin block 0x115
    prev=[0xf6], succ=[]
    =================================
    0x116: STOP 

}

