// ---- Gigahorse recovered facts ----
// Contract: b05_contract_168
// Public functions (10):
//   amountRaised()  [0x7b3e5e7b]
//   balanceOf(address)  [0x70a08231]
//   beneficiary()  [0x38af3eed]
//   checkGoalReached()  [0x1cb3b20]
//   deadline()  [0x29dcb0cf]
//   fallback()  [0x00000000]
//   fundingGoal()  [0x7a3a0e84]
//   price()  [0xa035b1fe]
//   safeWithdrawal()  [0xfd6b7ef8]
//   tokenReward()  [0x6e66f6e9]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x7, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x7_1_1]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x177aa]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x113aa: v113aa(0x177aa) = CONST 
    0x113ca: JUMPI v113aa(0x177aa), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x181aa]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x1cb3b20) = CONST 
    0x3b: v3b = EQ v34, v35(0x1cb3b20)
    0x11daa: v11daa(0x181aa) = CONST 
    0x11dca: JUMPI v11daa(0x181aa), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x18baa]
    =================================
    0x41: v41(0x29dcb0cf) = CONST 
    0x46: v46 = EQ v41(0x29dcb0cf), v34
    0x127aa: v127aa(0x18baa) = CONST 
    0x127ca: JUMPI v127aa(0x18baa), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x195aa]
    =================================
    0x4c: v4c(0x38af3eed) = CONST 
    0x51: v51 = EQ v4c(0x38af3eed), v34
    0x131aa: v131aa(0x195aa) = CONST 
    0x131ca: JUMPI v131aa(0x195aa), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x19faa]
    =================================
    0x57: v57(0x6e66f6e9) = CONST 
    0x5c: v5c = EQ v57(0x6e66f6e9), v34
    0x13baa: v13baa(0x19faa) = CONST 
    0x13bca: JUMPI v13baa(0x19faa), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1a9aa]
    =================================
    0x62: v62(0x70a08231) = CONST 
    0x67: v67 = EQ v62(0x70a08231), v34
    0x145aa: v145aa(0x1a9aa) = CONST 
    0x145ca: JUMPI v145aa(0x1a9aa), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x1b3aa]
    =================================
    0x6d: v6d(0x7a3a0e84) = CONST 
    0x72: v72 = EQ v6d(0x7a3a0e84), v34
    0x14faa: v14faa(0x1b3aa) = CONST 
    0x14fca: JUMPI v14faa(0x1b3aa), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1bdaa]
    =================================
    0x78: v78(0x7b3e5e7b) = CONST 
    0x7d: v7d = EQ v78(0x7b3e5e7b), v34
    0x159aa: v159aa(0x1bdaa) = CONST 
    0x159ca: JUMPI v159aa(0x1bdaa), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1c7aa]
    =================================
    0x83: v83(0xa035b1fe) = CONST 
    0x88: v88 = EQ v83(0xa035b1fe), v34
    0x163aa: v163aa(0x1c7aa) = CONST 
    0x163ca: JUMPI v163aa(0x1c7aa), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x177aa, 0x1d1aa]
    =================================
    0x8e: v8e(0xfd6b7ef8) = CONST 
    0x93: v93 = EQ v8e(0xfd6b7ef8), v34
    0x16daa: v16daa(0x1d1aa) = CONST 
    0x16dca: JUMPI v16daa(0x1d1aa), v93

    Begin block 0x177aa
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x177ca: v177ca(0x98) = CONST 
    0x177ea: CALLPRIVATE v177ca(0x98)

    Begin block 0x1d1aa
    prev=[0x8d], succ=[]
    =================================
    0x1d1ca: v1d1ca(0x2ac) = CONST 
    0x1d1ea: CALLPRIVATE v1d1ca(0x2ac)

    Begin block 0x1c7aa
    prev=[0x82], succ=[]
    =================================
    0x1c7ca: v1c7ca(0x297) = CONST 
    0x1c7ea: CALLPRIVATE v1c7ca(0x297)

    Begin block 0x1bdaa
    prev=[0x77], succ=[]
    =================================
    0x1bdca: v1bdca(0x282) = CONST 
    0x1bdea: CALLPRIVATE v1bdca(0x282)

    Begin block 0x1b3aa
    prev=[0x6c], succ=[]
    =================================
    0x1b3ca: v1b3ca(0x26d) = CONST 
    0x1b3ea: CALLPRIVATE v1b3ca(0x26d)

    Begin block 0x1a9aa
    prev=[0x61], succ=[]
    =================================
    0x1a9ca: v1a9ca(0x24c) = CONST 
    0x1a9ea: CALLPRIVATE v1a9ca(0x24c)

    Begin block 0x19faa
    prev=[0x56], succ=[]
    =================================
    0x19fca: v19fca(0x237) = CONST 
    0x19fea: CALLPRIVATE v19fca(0x237)

    Begin block 0x195aa
    prev=[0x4b], succ=[]
    =================================
    0x195ca: v195ca(0x206) = CONST 
    0x195ea: CALLPRIVATE v195ca(0x206)

    Begin block 0x18baa
    prev=[0x40], succ=[]
    =================================
    0x18bca: v18bca(0x1df) = CONST 
    0x18bea: CALLPRIVATE v18bca(0x1df)

    Begin block 0x181aa
    prev=[0xd], succ=[]
    =================================
    0x181ca: v181ca(0x1c8) = CONST 
    0x181ea: CALLPRIVATE v181ca(0x1c8)

}

function checkGoalReached()() public {
    Begin block 0x1c8
    prev=[], succ=[0x1d0, 0x1d4]
    =================================
    0x1c9: v1c9 = CALLVALUE 
    0x1cb: v1cb = ISZERO v1c9
    0x1cc: v1cc(0x1d4) = CONST 
    0x1cf: JUMPI v1cc(0x1d4), v1cb

    Begin block 0x1d0
    prev=[0x1c8], succ=[]
    =================================
    0x1d0: v1d0(0x0) = CONST 
    0x1d3: REVERT v1d0(0x0), v1d0(0x0)

    Begin block 0x1d4
    prev=[0x1c8], succ=[0x64b4]
    =================================
    0x1d6: v1d6(0x64b4) = CONST 
    0x1d9: v1d9(0x2c1) = CONST 
    0x1dc: CALLPRIVATE v1d9(0x2c1), v1d6(0x64b4)

    Begin block 0x64b4
    prev=[0x1d4], succ=[]
    =================================
    0x64b5: STOP 

}

function deadline()() public {
    Begin block 0x1df
    prev=[], succ=[0x1e7, 0x1eb]
    =================================
    0x1e0: v1e0 = CALLVALUE 
    0x1e2: v1e2 = ISZERO v1e0
    0x1e3: v1e3(0x1eb) = CONST 
    0x1e6: JUMPI v1e3(0x1eb), v1e2

    Begin block 0x1e7
    prev=[0x1df], succ=[]
    =================================
    0x1e7: v1e7(0x0) = CONST 
    0x1ea: REVERT v1e7(0x0), v1e7(0x0)

    Begin block 0x1eb
    prev=[0x1df], succ=[0x340]
    =================================
    0x1ed: v1ed(0x64d5) = CONST 
    0x1f0: v1f0(0x340) = CONST 
    0x1f3: JUMP v1f0(0x340)

    Begin block 0x340
    prev=[0x1eb], succ=[0x64d5]
    =================================
    0x341: v341(0x3) = CONST 
    0x343: v343 = SLOAD v341(0x3)
    0x345: JUMP v1ed(0x64d5)

    Begin block 0x64d5
    prev=[0x340], succ=[]
    =================================
    0x64d6: v64d6(0x40) = CONST 
    0x64d9: v64d9 = MLOAD v64d6(0x40)
    0x64dc: MSTORE v64d9, v343
    0x64dd: v64dd = MLOAD v64d6(0x40)
    0x64e1: v64e1 = SUB v64d9, v64dd
    0x64e2: v64e2(0x20) = CONST 
    0x64e4: v64e4 = ADD v64e2(0x20), v64e1
    0x64e6: RETURN v64dd, v64e4

}

function beneficiary()() public {
    Begin block 0x206
    prev=[], succ=[0x20e, 0x212]
    =================================
    0x207: v207 = CALLVALUE 
    0x209: v209 = ISZERO v207
    0x20a: v20a(0x212) = CONST 
    0x20d: JUMPI v20a(0x212), v209

    Begin block 0x20e
    prev=[0x206], succ=[]
    =================================
    0x20e: v20e(0x0) = CONST 
    0x211: REVERT v20e(0x0), v20e(0x0)

    Begin block 0x212
    prev=[0x206], succ=[0x346]
    =================================
    0x214: v214(0x6506) = CONST 
    0x217: v217(0x346) = CONST 
    0x21a: JUMP v217(0x346)

    Begin block 0x346
    prev=[0x212], succ=[0x6506]
    =================================
    0x347: v347(0x0) = CONST 
    0x349: v349 = SLOAD v347(0x0)
    0x34a: v34a(0x1) = CONST 
    0x34c: v34c(0xa0) = CONST 
    0x34e: v34e(0x2) = CONST 
    0x350: v350(0x10000000000000000000000000000000000000000) = EXP v34e(0x2), v34c(0xa0)
    0x351: v351(0xffffffffffffffffffffffffffffffffffffffff) = SUB v350(0x10000000000000000000000000000000000000000), v34a(0x1)
    0x352: v352 = AND v351(0xffffffffffffffffffffffffffffffffffffffff), v349
    0x354: JUMP v214(0x6506)

    Begin block 0x6506
    prev=[0x346], succ=[]
    =================================
    0x6507: v6507(0x40) = CONST 
    0x650a: v650a = MLOAD v6507(0x40)
    0x650b: v650b(0x1) = CONST 
    0x650d: v650d(0xa0) = CONST 
    0x650f: v650f(0x2) = CONST 
    0x6511: v6511(0x10000000000000000000000000000000000000000) = EXP v650f(0x2), v650d(0xa0)
    0x6512: v6512(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6511(0x10000000000000000000000000000000000000000), v650b(0x1)
    0x6515: v6515 = AND v352, v6512(0xffffffffffffffffffffffffffffffffffffffff)
    0x6517: MSTORE v650a, v6515
    0x6518: v6518 = MLOAD v6507(0x40)
    0x651c: v651c = SUB v650a, v6518
    0x651d: v651d(0x20) = CONST 
    0x651f: v651f = ADD v651d(0x20), v651c
    0x6521: RETURN v6518, v651f

}

function tokenReward()() public {
    Begin block 0x237
    prev=[], succ=[0x23f, 0x243]
    =================================
    0x238: v238 = CALLVALUE 
    0x23a: v23a = ISZERO v238
    0x23b: v23b(0x243) = CONST 
    0x23e: JUMPI v23b(0x243), v23a

    Begin block 0x23f
    prev=[0x237], succ=[]
    =================================
    0x23f: v23f(0x0) = CONST 
    0x242: REVERT v23f(0x0), v23f(0x0)

    Begin block 0x243
    prev=[0x237], succ=[0x355]
    =================================
    0x245: v245(0x6541) = CONST 
    0x248: v248(0x355) = CONST 
    0x24b: JUMP v248(0x355)

    Begin block 0x355
    prev=[0x243], succ=[0x6541]
    =================================
    0x356: v356(0x5) = CONST 
    0x358: v358 = SLOAD v356(0x5)
    0x359: v359(0x1) = CONST 
    0x35b: v35b(0xa0) = CONST 
    0x35d: v35d(0x2) = CONST 
    0x35f: v35f(0x10000000000000000000000000000000000000000) = EXP v35d(0x2), v35b(0xa0)
    0x360: v360(0xffffffffffffffffffffffffffffffffffffffff) = SUB v35f(0x10000000000000000000000000000000000000000), v359(0x1)
    0x361: v361 = AND v360(0xffffffffffffffffffffffffffffffffffffffff), v358
    0x363: JUMP v245(0x6541)

    Begin block 0x6541
    prev=[0x355], succ=[]
    =================================
    0x6542: v6542(0x40) = CONST 
    0x6545: v6545 = MLOAD v6542(0x40)
    0x6546: v6546(0x1) = CONST 
    0x6548: v6548(0xa0) = CONST 
    0x654a: v654a(0x2) = CONST 
    0x654c: v654c(0x10000000000000000000000000000000000000000) = EXP v654a(0x2), v6548(0xa0)
    0x654d: v654d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v654c(0x10000000000000000000000000000000000000000), v6546(0x1)
    0x6550: v6550 = AND v361, v654d(0xffffffffffffffffffffffffffffffffffffffff)
    0x6552: MSTORE v6545, v6550
    0x6553: v6553 = MLOAD v6542(0x40)
    0x6557: v6557 = SUB v6545, v6553
    0x6558: v6558(0x20) = CONST 
    0x655a: v655a = ADD v6558(0x20), v6557
    0x655c: RETURN v6553, v655a

}

function balanceOf(address)() public {
    Begin block 0x24c
    prev=[], succ=[0x254, 0x258]
    =================================
    0x24d: v24d = CALLVALUE 
    0x24f: v24f = ISZERO v24d
    0x250: v250(0x258) = CONST 
    0x253: JUMPI v250(0x258), v24f

    Begin block 0x254
    prev=[0x24c], succ=[]
    =================================
    0x254: v254(0x0) = CONST 
    0x257: REVERT v254(0x0), v254(0x0)

    Begin block 0x258
    prev=[0x24c], succ=[0x364]
    =================================
    0x25a: v25a(0x657c) = CONST 
    0x25d: v25d(0x1) = CONST 
    0x25f: v25f(0xa0) = CONST 
    0x261: v261(0x2) = CONST 
    0x263: v263(0x10000000000000000000000000000000000000000) = EXP v261(0x2), v25f(0xa0)
    0x264: v264(0xffffffffffffffffffffffffffffffffffffffff) = SUB v263(0x10000000000000000000000000000000000000000), v25d(0x1)
    0x265: v265(0x4) = CONST 
    0x267: v267 = CALLDATALOAD v265(0x4)
    0x268: v268 = AND v267, v264(0xffffffffffffffffffffffffffffffffffffffff)
    0x269: v269(0x364) = CONST 
    0x26c: JUMP v269(0x364)

    Begin block 0x364
    prev=[0x258], succ=[0x657c]
    =================================
    0x365: v365(0x6) = CONST 
    0x367: v367(0x20) = CONST 
    0x369: MSTORE v367(0x20), v365(0x6)
    0x36a: v36a(0x0) = CONST 
    0x36e: MSTORE v36a(0x0), v268
    0x36f: v36f(0x40) = CONST 
    0x372: v372 = SHA3 v36a(0x0), v36f(0x40)
    0x373: v373 = SLOAD v372
    0x375: JUMP v25a(0x657c)

    Begin block 0x657c
    prev=[0x364], succ=[]
    =================================
    0x657d: v657d(0x40) = CONST 
    0x6580: v6580 = MLOAD v657d(0x40)
    0x6583: MSTORE v6580, v373
    0x6584: v6584 = MLOAD v657d(0x40)
    0x6588: v6588 = SUB v6580, v6584
    0x6589: v6589(0x20) = CONST 
    0x658b: v658b = ADD v6589(0x20), v6588
    0x658d: RETURN v6584, v658b

}

function fundingGoal()() public {
    Begin block 0x26d
    prev=[], succ=[0x275, 0x279]
    =================================
    0x26e: v26e = CALLVALUE 
    0x270: v270 = ISZERO v26e
    0x271: v271(0x279) = CONST 
    0x274: JUMPI v271(0x279), v270

    Begin block 0x275
    prev=[0x26d], succ=[]
    =================================
    0x275: v275(0x0) = CONST 
    0x278: REVERT v275(0x0), v275(0x0)

    Begin block 0x279
    prev=[0x26d], succ=[0x376]
    =================================
    0x27b: v27b(0x65ad) = CONST 
    0x27e: v27e(0x376) = CONST 
    0x281: JUMP v27e(0x376)

    Begin block 0x376
    prev=[0x279], succ=[0x65ad]
    =================================
    0x377: v377(0x1) = CONST 
    0x379: v379 = SLOAD v377(0x1)
    0x37b: JUMP v27b(0x65ad)

    Begin block 0x65ad
    prev=[0x376], succ=[]
    =================================
    0x65ae: v65ae(0x40) = CONST 
    0x65b1: v65b1 = MLOAD v65ae(0x40)
    0x65b4: MSTORE v65b1, v379
    0x65b5: v65b5 = MLOAD v65ae(0x40)
    0x65b9: v65b9 = SUB v65b1, v65b5
    0x65ba: v65ba(0x20) = CONST 
    0x65bc: v65bc = ADD v65ba(0x20), v65b9
    0x65be: RETURN v65b5, v65bc

}

function amountRaised()() public {
    Begin block 0x282
    prev=[], succ=[0x28a, 0x28e]
    =================================
    0x283: v283 = CALLVALUE 
    0x285: v285 = ISZERO v283
    0x286: v286(0x28e) = CONST 
    0x289: JUMPI v286(0x28e), v285

    Begin block 0x28a
    prev=[0x282], succ=[]
    =================================
    0x28a: v28a(0x0) = CONST 
    0x28d: REVERT v28a(0x0), v28a(0x0)

    Begin block 0x28e
    prev=[0x282], succ=[0x37c]
    =================================
    0x290: v290(0x65de) = CONST 
    0x293: v293(0x37c) = CONST 
    0x296: JUMP v293(0x37c)

    Begin block 0x37c
    prev=[0x28e], succ=[0x65de]
    =================================
    0x37d: v37d(0x2) = CONST 
    0x37f: v37f = SLOAD v37d(0x2)
    0x381: JUMP v290(0x65de)

    Begin block 0x65de
    prev=[0x37c], succ=[]
    =================================
    0x65df: v65df(0x40) = CONST 
    0x65e2: v65e2 = MLOAD v65df(0x40)
    0x65e5: MSTORE v65e2, v37f
    0x65e6: v65e6 = MLOAD v65df(0x40)
    0x65ea: v65ea = SUB v65e2, v65e6
    0x65eb: v65eb(0x20) = CONST 
    0x65ed: v65ed = ADD v65eb(0x20), v65ea
    0x65ef: RETURN v65e6, v65ed

}

function price()() public {
    Begin block 0x297
    prev=[], succ=[0x29f, 0x2a3]
    =================================
    0x298: v298 = CALLVALUE 
    0x29a: v29a = ISZERO v298
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x297], succ=[]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a2: REVERT v29f(0x0), v29f(0x0)

    Begin block 0x2a3
    prev=[0x297], succ=[0x382]
    =================================
    0x2a5: v2a5(0x660f) = CONST 
    0x2a8: v2a8(0x382) = CONST 
    0x2ab: JUMP v2a8(0x382)

    Begin block 0x382
    prev=[0x2a3], succ=[0x660f]
    =================================
    0x383: v383(0x4) = CONST 
    0x385: v385 = SLOAD v383(0x4)
    0x387: JUMP v2a5(0x660f)

    Begin block 0x660f
    prev=[0x382], succ=[]
    =================================
    0x6610: v6610(0x40) = CONST 
    0x6613: v6613 = MLOAD v6610(0x40)
    0x6616: MSTORE v6613, v385
    0x6617: v6617 = MLOAD v6610(0x40)
    0x661b: v661b = SUB v6613, v6617
    0x661c: v661c(0x20) = CONST 
    0x661e: v661e = ADD v661c(0x20), v661b
    0x6620: RETURN v6617, v661e

}

function safeWithdrawal()() public {
    Begin block 0x2ac
    prev=[], succ=[0x2b4, 0x2b8]
    =================================
    0x2ad: v2ad = CALLVALUE 
    0x2af: v2af = ISZERO v2ad
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: JUMPI v2b0(0x2b8), v2af

    Begin block 0x2b4
    prev=[0x2ac], succ=[]
    =================================
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: REVERT v2b4(0x0), v2b4(0x0)

    Begin block 0x2b8
    prev=[0x2ac], succ=[0x6640]
    =================================
    0x2ba: v2ba(0x6640) = CONST 
    0x2bd: v2bd(0x388) = CONST 
    0x2c0: CALLPRIVATE v2bd(0x388), v2ba(0x6640)

    Begin block 0x6640
    prev=[0x2b8], succ=[]
    =================================
    0x6641: STOP 

}

function 0x2c1(v2c1arg0) private {
    Begin block 0x2c1
    prev=[], succ=[0x2cb, 0x6661]
    =================================
    0x2c2: v2c2(0x3) = CONST 
    0x2c4: v2c4 = SLOAD v2c2(0x3)
    0x2c5: v2c5 = TIMESTAMP 
    0x2c6: v2c6 = LT v2c5, v2c4
    0x2c7: v2c7(0x6661) = CONST 
    0x2ca: JUMPI v2c7(0x6661), v2c6

    Begin block 0x2cb
    prev=[0x2c1], succ=[0x2d6, 0x6682]
    =================================
    0x2cb: v2cb(0x1) = CONST 
    0x2cd: v2cd = SLOAD v2cb(0x1)
    0x2ce: v2ce(0x2) = CONST 
    0x2d0: v2d0 = SLOAD v2ce(0x2)
    0x2d1: v2d1 = LT v2d0, v2cd
    0x2d2: v2d2(0x6682) = CONST 
    0x2d5: JUMPI v2d2(0x6682), v2d1

    Begin block 0x2d6
    prev=[0x2cb], succ=[0x7845]
    =================================
    0x2d6: v2d6(0x7) = CONST 
    0x2d9: v2d9 = SLOAD v2d6(0x7)
    0x2da: v2da(0xff) = CONST 
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2da(0xff)
    0x2dd: v2dd = AND v2dc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2d9
    0x2de: v2de(0x1) = CONST 
    0x2e0: v2e0 = OR v2de(0x1), v2dd
    0x2e2: SSTORE v2d6(0x7), v2e0
    0x2e3: v2e3(0x0) = CONST 
    0x2e5: v2e5 = SLOAD v2e3(0x0)
    0x2e6: v2e6(0x2) = CONST 
    0x2e8: v2e8 = SLOAD v2e6(0x2)
    0x2e9: v2e9(0x40) = CONST 
    0x2ec: v2ec = MLOAD v2e9(0x40)
    0x2ed: v2ed(0x1) = CONST 
    0x2ef: v2ef(0xa0) = CONST 
    0x2f1: v2f1(0x2) = CONST 
    0x2f3: v2f3(0x10000000000000000000000000000000000000000) = EXP v2f1(0x2), v2ef(0xa0)
    0x2f4: v2f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f3(0x10000000000000000000000000000000000000000), v2ed(0x1)
    0x2f7: v2f7 = AND v2e5, v2f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f9: MSTORE v2ec, v2f7
    0x2fa: v2fa(0x20) = CONST 
    0x2fd: v2fd = ADD v2ec, v2fa(0x20)
    0x301: MSTORE v2fd, v2e8
    0x303: v303 = MLOAD v2e9(0x40)
    0x304: v304(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85) = CONST 
    0x328: v328 = SUB v2ec, v303
    0x32b: v32b = ADD v2e9(0x40), v328
    0x32d: LOG1 v303, v32b, v304(0xec3f991caf7857d61663fd1bba1739e04abd4781238508cde554bb849d790c85)
    0xa2a: va2a(0x7845) = CONST 
    0xa4a: JUMP va2a(0x7845)

    Begin block 0x7845
    prev=[0x2d6], succ=[0x89a3]
    =================================
    0x7846: v7846(0x7) = CONST 
    0x7849: v7849 = SLOAD v7846(0x7)
    0x784a: v784a(0xff00) = CONST 
    0x784d: v784d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v784a(0xff00)
    0x784e: v784e = AND v784d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v7849
    0x784f: v784f(0x100) = CONST 
    0x7852: v7852 = OR v784f(0x100), v784e
    0x7854: SSTORE v7846(0x7), v7852
    0x8941: v8941(0x89a3) = CONST 
    0x8961: JUMP v8941(0x89a3)

    Begin block 0x89a3
    prev=[0x7845], succ=[]
    =================================
    0x89a4: RETURNPRIVATE v2c1arg0

    Begin block 0x6682
    prev=[0x2cb], succ=[0x89c4]
    =================================
    0x6683: v6683(0x7) = CONST 
    0x6686: v6686 = SLOAD v6683(0x7)
    0x6687: v6687(0xff00) = CONST 
    0x668a: v668a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v6687(0xff00)
    0x668b: v668b = AND v668a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v6686
    0x668c: v668c(0x100) = CONST 
    0x668f: v668f = OR v668c(0x100), v668b
    0x6691: SSTORE v6683(0x7), v668f
    0x777e: v777e(0x89c4) = CONST 
    0x779e: JUMP v777e(0x89c4)

    Begin block 0x89c4
    prev=[0x6682], succ=[]
    =================================
    0x89c5: RETURNPRIVATE v2c1arg0

    Begin block 0x6661
    prev=[0x2c1], succ=[]
    =================================
    0x6662: RETURNPRIVATE v2c1arg0

}

function 0x388(v388arg0) private {
    Begin block 0x388
    prev=[], succ=[0x395, 0x77be]
    =================================
    0x389: v389(0x3) = CONST 
    0x38b: v38b = SLOAD v389(0x3)
    0x38c: v38c(0x0) = CONST 
    0x38f: v38f = TIMESTAMP 
    0x390: v390 = LT v38f, v38b
    0x391: v391(0x77be) = CONST 
    0x394: JUMPI v391(0x77be), v390

    Begin block 0x395
    prev=[0x388], succ=[0x3a1, 0x437]
    =================================
    0x395: v395(0x7) = CONST 
    0x397: v397 = SLOAD v395(0x7)
    0x398: v398(0xff) = CONST 
    0x39a: v39a = AND v398(0xff), v397
    0x39b: v39b = ISZERO v39a
    0x39c: v39c = ISZERO v39b
    0x39d: v39d(0x437) = CONST 
    0x3a0: JUMPI v39d(0x437), v39c

    Begin block 0x3a1
    prev=[0x395], succ=[0x3bf, 0x437]
    =================================
    0x3a2: v3a2 = CALLER 
    0x3a3: v3a3(0x0) = CONST 
    0x3a7: MSTORE v3a3(0x0), v3a2
    0x3a8: v3a8(0x6) = CONST 
    0x3aa: v3aa(0x20) = CONST 
    0x3ac: MSTORE v3aa(0x20), v3a8(0x6)
    0x3ad: v3ad(0x40) = CONST 
    0x3b0: v3b0 = SHA3 v3a3(0x0), v3ad(0x40)
    0x3b2: v3b2 = SLOAD v3b0
    0x3b6: SSTORE v3b0, v3a3(0x0)
    0x3b9: v3b9 = GT v3b2, v3a3(0x0)
    0x3ba: v3ba = ISZERO v3b9
    0x3bb: v3bb(0x437) = CONST 
    0x3be: JUMPI v3bb(0x437), v3ba

    Begin block 0x3bf
    prev=[0x3a1], succ=[0x3e0, 0x424]
    =================================
    0x3bf: v3bf(0x40) = CONST 
    0x3c1: v3c1 = MLOAD v3bf(0x40)
    0x3c2: v3c2 = CALLER 
    0x3c5: v3c5 = ISZERO v3b2
    0x3c6: v3c6(0x8fc) = CONST 
    0x3c9: v3c9 = MUL v3c6(0x8fc), v3c5
    0x3cd: v3cd(0x0) = CONST 
    0x3d5: v3d5 = CALL v3c9, v3c2, v3b2, v3c1, v3cd(0x0), v3c1, v3cd(0x0)
    0x3db: v3db = ISZERO v3d5
    0x3dc: v3dc(0x424) = CONST 
    0x3df: JUMPI v3dc(0x424), v3db

    Begin block 0x3e0
    prev=[0x3bf], succ=[0x437]
    =================================
    0x3e0: v3e0(0x40) = CONST 
    0x3e3: v3e3 = MLOAD v3e0(0x40)
    0x3e4: v3e4 = CALLER 
    0x3e6: MSTORE v3e3, v3e4
    0x3e7: v3e7(0x20) = CONST 
    0x3ea: v3ea = ADD v3e3, v3e7(0x20)
    0x3ed: MSTORE v3ea, v3b2
    0x3ee: v3ee(0x0) = CONST 
    0x3f2: v3f2 = ADD v3e0(0x40), v3e3
    0x3f3: MSTORE v3f2, v3ee(0x0)
    0x3f5: v3f5 = MLOAD v3e0(0x40)
    0x3f6: v3f6(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x41a: v41a = SUB v3e3, v3f5
    0x41b: v41b(0x60) = CONST 
    0x41d: v41d = ADD v41b(0x60), v41a
    0x41f: LOG1 v3f5, v41d, v3f6(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x420: v420(0x437) = CONST 
    0x423: JUMP v420(0x437)

    Begin block 0x437
    prev=[0x395, 0x3a1, 0x3e0, 0x424], succ=[0x444, 0x453]
    =================================
    0x438: v438(0x7) = CONST 
    0x43a: v43a = SLOAD v438(0x7)
    0x43b: v43b(0xff) = CONST 
    0x43d: v43d = AND v43b(0xff), v43a
    0x43f: v43f = ISZERO v43d
    0x440: v440(0x453) = CONST 
    0x443: JUMPI v440(0x453), v43f

    Begin block 0x444
    prev=[0x437], succ=[0x453]
    =================================
    0x445: v445(0x0) = CONST 
    0x447: v447 = SLOAD v445(0x0)
    0x448: v448(0x1) = CONST 
    0x44a: v44a(0xa0) = CONST 
    0x44c: v44c(0x2) = CONST 
    0x44e: v44e(0x10000000000000000000000000000000000000000) = EXP v44c(0x2), v44a(0xa0)
    0x44f: v44f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44e(0x10000000000000000000000000000000000000000), v448(0x1)
    0x450: v450 = AND v44f(0xffffffffffffffffffffffffffffffffffffffff), v447
    0x451: v451 = CALLER 
    0x452: v452 = EQ v451, v450
    0x282a: v282a(0x453) = CONST 
    0x284a: JUMP v282a(0x453)

    Begin block 0x453
    prev=[0x437, 0x444], succ=[0x459, 0x77e0]
    =================================
    0x453_0x0: v453_0 = PHI v43d, v452
    0x454: v454 = ISZERO v453_0
    0x455: v455(0x77e0) = CONST 
    0x458: JUMPI v455(0x77e0), v454

    Begin block 0x459
    prev=[0x453], succ=[0x488, 0x4df]
    =================================
    0x459: v459(0x0) = CONST 
    0x45c: v45c = SLOAD v459(0x0)
    0x45d: v45d(0x2) = CONST 
    0x45f: v45f = SLOAD v45d(0x2)
    0x460: v460(0x40) = CONST 
    0x462: v462 = MLOAD v460(0x40)
    0x463: v463(0x1) = CONST 
    0x465: v465(0xa0) = CONST 
    0x467: v467(0x2) = CONST 
    0x469: v469(0x10000000000000000000000000000000000000000) = EXP v467(0x2), v465(0xa0)
    0x46a: v46a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v469(0x10000000000000000000000000000000000000000), v463(0x1)
    0x46d: v46d = AND v45c, v46a(0xffffffffffffffffffffffffffffffffffffffff)
    0x470: v470 = ISZERO v45f
    0x471: v471(0x8fc) = CONST 
    0x474: v474 = MUL v471(0x8fc), v470
    0x47d: v47d = CALL v474, v46d, v45f, v462, v459(0x0), v462, v459(0x0)
    0x483: v483 = ISZERO v47d
    0x484: v484(0x4df) = CONST 
    0x487: JUMPI v484(0x4df), v483

    Begin block 0x488
    prev=[0x459], succ=[0x7802]
    =================================
    0x488: v488(0x0) = CONST 
    0x48b: v48b = SLOAD v488(0x0)
    0x48c: v48c(0x2) = CONST 
    0x48e: v48e = SLOAD v48c(0x2)
    0x48f: v48f(0x40) = CONST 
    0x492: v492 = MLOAD v48f(0x40)
    0x493: v493(0x1) = CONST 
    0x495: v495(0xa0) = CONST 
    0x497: v497(0x2) = CONST 
    0x499: v499(0x10000000000000000000000000000000000000000) = EXP v497(0x2), v495(0xa0)
    0x49a: v49a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v499(0x10000000000000000000000000000000000000000), v493(0x1)
    0x49d: v49d = AND v48b, v49a(0xffffffffffffffffffffffffffffffffffffffff)
    0x49f: MSTORE v492, v49d
    0x4a0: v4a0(0x20) = CONST 
    0x4a3: v4a3 = ADD v492, v4a0(0x20)
    0x4a7: MSTORE v4a3, v48e
    0x4aa: v4aa = ADD v48f(0x40), v492
    0x4ae: MSTORE v4aa, v488(0x0)
    0x4b0: v4b0 = MLOAD v48f(0x40)
    0x4b1: v4b1(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x4d5: v4d5 = SUB v492, v4b0
    0x4d6: v4d6(0x60) = CONST 
    0x4d8: v4d8 = ADD v4d6(0x60), v4d5
    0x4da: LOG1 v4b0, v4d8, v4b1(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x4db: v4db(0x7802) = CONST 
    0x4de: JUMP v4db(0x7802)

    Begin block 0x7802
    prev=[0x488], succ=[]
    =================================
    0x7804: RETURNPRIVATE v388arg0

    Begin block 0x4df
    prev=[0x459], succ=[0x8981]
    =================================
    0x4e0: v4e0(0x7) = CONST 
    0x4e3: v4e3 = SLOAD v4e0(0x7)
    0x4e4: v4e4(0xff) = CONST 
    0x4e6: v4e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v4e4(0xff)
    0x4e7: v4e7 = AND v4e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v4e3
    0x4e9: SSTORE v4e0(0x7), v4e7
    0x322a: v322a(0x8981) = CONST 
    0x324a: JUMP v322a(0x8981)

    Begin block 0x8981
    prev=[0x4df], succ=[]
    =================================
    0x8983: RETURNPRIVATE v388arg0

    Begin block 0x77e0
    prev=[0x453], succ=[]
    =================================
    0x77e2: RETURNPRIVATE v388arg0

    Begin block 0x424
    prev=[0x3bf], succ=[0x437]
    =================================
    0x425: v425 = CALLER 
    0x426: v426(0x0) = CONST 
    0x42a: MSTORE v426(0x0), v425
    0x42b: v42b(0x6) = CONST 
    0x42d: v42d(0x20) = CONST 
    0x42f: MSTORE v42d(0x20), v42b(0x6)
    0x430: v430(0x40) = CONST 
    0x433: v433 = SHA3 v426(0x0), v430(0x40)
    0x436: SSTORE v433, v3b2
    0x1e2a: v1e2a(0x437) = CONST 
    0x1e4a: JUMP v1e2a(0x437)

    Begin block 0x77be
    prev=[0x388], succ=[]
    =================================
    0x77c0: RETURNPRIVATE v388arg0

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xac, 0xb0]
    =================================
    0x99: v99(0x7) = CONST 
    0x9b: v9b = SLOAD v99(0x7)
    0x9c: v9c(0x0) = CONST 
    0x9f: v9f(0x100) = CONST 
    0xa3: va3 = DIV v9b, v9f(0x100)
    0xa4: va4(0xff) = CONST 
    0xa6: va6 = AND va4(0xff), va3
    0xa7: va7 = ISZERO va6
    0xa8: va8(0xb0) = CONST 
    0xab: JUMPI va8(0xb0), va7

    Begin block 0xac
    prev=[0x98], succ=[]
    =================================
    0xac: vac(0x0) = CONST 
    0xaf: REVERT vac(0x0), vac(0x0)

    Begin block 0xb0
    prev=[0x98], succ=[0xff, 0x100]
    =================================
    0xb2: vb2 = CALLER 
    0xb3: vb3(0x0) = CONST 
    0xb7: MSTORE vb3(0x0), vb2
    0xb8: vb8(0x6) = CONST 
    0xba: vba(0x20) = CONST 
    0xbc: MSTORE vba(0x20), vb8(0x6)
    0xbd: vbd(0x40) = CONST 
    0xc0: vc0 = SHA3 vb3(0x0), vbd(0x40)
    0xc2: vc2 = SLOAD vc0
    0xc3: vc3 = CALLVALUE 
    0xc6: vc6 = ADD vc3, vc2
    0xc9: SSTORE vc0, vc6
    0xca: vca(0x2) = CONST 
    0xcd: vcd = SLOAD vca(0x2)
    0xcf: vcf = ADD vc3, vcd
    0xd1: SSTORE vca(0x2), vcf
    0xd2: vd2(0x5) = CONST 
    0xd4: vd4 = SLOAD vd2(0x5)
    0xd5: vd5(0x4) = CONST 
    0xd7: vd7 = SLOAD vd5(0x4)
    0xda: vda(0x1) = CONST 
    0xdc: vdc(0xa0) = CONST 
    0xde: vde(0x2) = CONST 
    0xe0: ve0(0x10000000000000000000000000000000000000000) = EXP vde(0x2), vdc(0xa0)
    0xe1: ve1(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0(0x10000000000000000000000000000000000000000), vda(0x1)
    0xe4: ve4 = AND vd4, ve1(0xffffffffffffffffffffffffffffffffffffffff)
    0xe6: ve6(0xa9059cbb) = CONST 
    0xed: ved(0xde0b6b3a7640000) = CONST 
    0xf7: vf7 = MUL vc3, ved(0xde0b6b3a7640000)
    0xf9: vf9 = ISZERO vd7
    0xfa: vfa = ISZERO vf9
    0xfb: vfb(0x100) = CONST 
    0xfe: JUMPI vfb(0x100), vfa

    Begin block 0xff
    prev=[0xb0], succ=[]
    =================================
    0xff: THROW 

    Begin block 0x100
    prev=[0xb0], succ=[0x168, 0x16c]
    =================================
    0x101: v101 = DIV vf7, vd7
    0x102: v102(0x40) = CONST 
    0x104: v104 = MLOAD v102(0x40)
    0x106: v106(0xffffffff) = CONST 
    0x10b: v10b = AND v106(0xffffffff), ve6(0xa9059cbb)
    0x10c: v10c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x12a: v12a = MUL v10c(0x100000000000000000000000000000000000000000000000000000000), v10b
    0x12c: MSTORE v104, v12a
    0x12d: v12d(0x4) = CONST 
    0x12f: v12f = ADD v12d(0x4), v104
    0x132: v132(0x1) = CONST 
    0x134: v134(0xa0) = CONST 
    0x136: v136(0x2) = CONST 
    0x138: v138(0x10000000000000000000000000000000000000000) = EXP v136(0x2), v134(0xa0)
    0x139: v139(0xffffffffffffffffffffffffffffffffffffffff) = SUB v138(0x10000000000000000000000000000000000000000), v132(0x1)
    0x13a: v13a = AND v139(0xffffffffffffffffffffffffffffffffffffffff), vb2
    0x13b: v13b(0x1) = CONST 
    0x13d: v13d(0xa0) = CONST 
    0x13f: v13f(0x2) = CONST 
    0x141: v141(0x10000000000000000000000000000000000000000) = EXP v13f(0x2), v13d(0xa0)
    0x142: v142(0xffffffffffffffffffffffffffffffffffffffff) = SUB v141(0x10000000000000000000000000000000000000000), v13b(0x1)
    0x143: v143 = AND v142(0xffffffffffffffffffffffffffffffffffffffff), v13a
    0x145: MSTORE v12f, v143
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v12f
    0x14b: MSTORE v148, v101
    0x14c: v14c(0x20) = CONST 
    0x14e: v14e = ADD v14c(0x20), v148
    0x153: v153(0x0) = CONST 
    0x155: v155(0x40) = CONST 
    0x157: v157 = MLOAD v155(0x40)
    0x15a: v15a = SUB v14e, v157
    0x15c: v15c(0x0) = CONST 
    0x160: v160 = EXTCODESIZE ve4
    0x161: v161 = ISZERO v160
    0x163: v163 = ISZERO v161
    0x164: v164(0x16c) = CONST 
    0x167: JUMPI v164(0x16c), v163

    Begin block 0x168
    prev=[0x100], succ=[]
    =================================
    0x168: v168(0x0) = CONST 
    0x16b: REVERT v168(0x0), v168(0x0)

    Begin block 0x16c
    prev=[0x100], succ=[0x177, 0x180]
    =================================
    0x16e: v16e = GAS 
    0x16f: v16f = CALL v16e, ve4, v15c(0x0), v157, v15a, v157, v153(0x0)
    0x170: v170 = ISZERO v16f
    0x172: v172 = ISZERO v170
    0x173: v173(0x180) = CONST 
    0x176: JUMPI v173(0x180), v172

    Begin block 0x177
    prev=[0x16c], succ=[]
    =================================
    0x177: v177 = RETURNDATASIZE 
    0x178: v178(0x0) = CONST 
    0x17b: RETURNDATACOPY v178(0x0), v178(0x0), v177
    0x17c: v17c = RETURNDATASIZE 
    0x17d: v17d(0x0) = CONST 
    0x17f: REVERT v17d(0x0), v17c

    Begin block 0x180
    prev=[0x16c], succ=[]
    =================================
    0x183: v183(0x40) = CONST 
    0x186: v186 = MLOAD v183(0x40)
    0x187: v187 = CALLER 
    0x189: MSTORE v186, v187
    0x18a: v18a(0x20) = CONST 
    0x18d: v18d = ADD v186, v18a(0x20)
    0x190: MSTORE v18d, vc3
    0x191: v191(0x1) = CONST 
    0x195: v195 = ADD v183(0x40), v186
    0x196: MSTORE v195, v191(0x1)
    0x198: v198 = MLOAD v183(0x40)
    0x199: v199(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6) = CONST 
    0x1bf: v1bf = SUB v186, v198
    0x1c0: v1c0(0x60) = CONST 
    0x1c2: v1c2 = ADD v1c0(0x60), v1bf
    0x1c5: LOG1 v198, v1c2, v199(0xe842aea7a5f1b01049d752008c53c52890b1a6daf660cf39e8eec506112bbdf6)
    0x1c7: STOP 

}

