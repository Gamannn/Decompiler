// ---- Gigahorse recovered facts ----
// Contract: b04_contract_141
// Public functions (10):
//   allBeneficiaries()  [0xb9c797f6]
//   allDeposits()  [0x57657081]
//   allPercents()  [0x1d5e970d]
//   authorizationPayment()  [0xb5d29f21]
//   balances(address)  [0x27e235e3]
//   fallback()  [0x00000000]
//   getDepositMultiplier()  [0x3a2d8784]
//   getPercent()  [0x2a6dd8c9]
//   lastPayment()  [0x81e170de]
//   time(address)  [0x7c67a3e2]
// Storage (12 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
// Access-guarded functions (1):
//   fallback() guarded by 0x0
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x21300]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1af00: v1af00(0x21300) = CONST 
    0x1af20: JUMPI v1af00(0x21300), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x21d00]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x1d5e970d) = CONST 
    0x3b: v3b = EQ v34, v35(0x1d5e970d)
    0x1b900: v1b900(0x21d00) = CONST 
    0x1b920: JUMPI v1b900(0x21d00), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x22700]
    =================================
    0x41: v41(0x27e235e3) = CONST 
    0x46: v46 = EQ v41(0x27e235e3), v34
    0x1c300: v1c300(0x22700) = CONST 
    0x1c320: JUMPI v1c300(0x22700), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x23100]
    =================================
    0x4c: v4c(0x2a6dd8c9) = CONST 
    0x51: v51 = EQ v4c(0x2a6dd8c9), v34
    0x1cd00: v1cd00(0x23100) = CONST 
    0x1cd20: JUMPI v1cd00(0x23100), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x23b00]
    =================================
    0x57: v57(0x3a2d8784) = CONST 
    0x5c: v5c = EQ v57(0x3a2d8784), v34
    0x1d700: v1d700(0x23b00) = CONST 
    0x1d720: JUMPI v1d700(0x23b00), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x24500]
    =================================
    0x62: v62(0x57657081) = CONST 
    0x67: v67 = EQ v62(0x57657081), v34
    0x1e100: v1e100(0x24500) = CONST 
    0x1e120: JUMPI v1e100(0x24500), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x24f00]
    =================================
    0x6d: v6d(0x7c67a3e2) = CONST 
    0x72: v72 = EQ v6d(0x7c67a3e2), v34
    0x1eb00: v1eb00(0x24f00) = CONST 
    0x1eb20: JUMPI v1eb00(0x24f00), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x25900]
    =================================
    0x78: v78(0x81e170de) = CONST 
    0x7d: v7d = EQ v78(0x81e170de), v34
    0x1f500: v1f500(0x25900) = CONST 
    0x1f520: JUMPI v1f500(0x25900), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x26300]
    =================================
    0x83: v83(0xb5d29f21) = CONST 
    0x88: v88 = EQ v83(0xb5d29f21), v34
    0x1ff00: v1ff00(0x26300) = CONST 
    0x1ff20: JUMPI v1ff00(0x26300), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x26d00, 0x21300]
    =================================
    0x8e: v8e(0xb9c797f6) = CONST 
    0x93: v93 = EQ v8e(0xb9c797f6), v34
    0x20900: v20900(0x26d00) = CONST 
    0x20920: JUMPI v20900(0x26d00), v93

    Begin block 0x26d00
    prev=[0x8d], succ=[]
    =================================
    0x26d20: v26d20(0x1c0) = CONST 
    0x26d40: CALLPRIVATE v26d20(0x1c0)

    Begin block 0x21300
    prev=[0x0, 0x8d], succ=[]
    =================================
    0x21320: v21320(0x98) = CONST 
    0x21340: CALLPRIVATE v21320(0x98)

    Begin block 0x26300
    prev=[0x82], succ=[]
    =================================
    0x26320: v26320(0x197) = CONST 
    0x26340: CALLPRIVATE v26320(0x197)

    Begin block 0x25900
    prev=[0x77], succ=[]
    =================================
    0x25920: v25920(0x182) = CONST 
    0x25940: CALLPRIVATE v25920(0x182)

    Begin block 0x24f00
    prev=[0x6c], succ=[]
    =================================
    0x24f20: v24f20(0x154) = CONST 
    0x24f40: CALLPRIVATE v24f20(0x154)

    Begin block 0x24500
    prev=[0x61], succ=[]
    =================================
    0x24520: v24520(0x13f) = CONST 
    0x24540: CALLPRIVATE v24520(0x13f)

    Begin block 0x23b00
    prev=[0x56], succ=[]
    =================================
    0x23b20: v23b20(0x12a) = CONST 
    0x23b40: CALLPRIVATE v23b20(0x12a)

    Begin block 0x23100
    prev=[0x4b], succ=[]
    =================================
    0x23120: v23120(0x115) = CONST 
    0x23140: CALLPRIVATE v23120(0x115)

    Begin block 0x22700
    prev=[0x40], succ=[]
    =================================
    0x22720: v22720(0xe7) = CONST 
    0x22740: CALLPRIVATE v22720(0xe7)

    Begin block 0x21d00
    prev=[0xd], succ=[]
    =================================
    0x21d20: v21d20(0xc0) = CONST 
    0x21d40: CALLPRIVATE v21d20(0xc0)

}

function getPercent()() public {
    Begin block 0x115
    prev=[], succ=[0x11d, 0x121]
    =================================
    0x116: v116 = CALLVALUE 
    0x118: v118 = ISZERO v116
    0x119: v119(0x121) = CONST 
    0x11c: JUMPI v119(0x121), v118

    Begin block 0x11d
    prev=[0x115], succ=[]
    =================================
    0x11d: v11d(0x0) = CONST 
    0x120: REVERT v11d(0x0), v11d(0x0)

    Begin block 0x121
    prev=[0x115], succ=[0xd42a]
    =================================
    0x123: v123(0xd42a) = CONST 
    0x126: v126(0x31e) = CONST 
    0x129: v129_0 = CALLPRIVATE v126(0x31e), v123(0xd42a)

    Begin block 0xd42a
    prev=[0x121], succ=[]
    =================================
    0xd42b: vd42b(0x40) = CONST 
    0xd42e: vd42e = MLOAD vd42b(0x40)
    0xd431: MSTORE vd42e, v129_0
    0xd432: vd432 = MLOAD vd42b(0x40)
    0xd436: vd436 = SUB vd42e, vd432
    0xd437: vd437(0x20) = CONST 
    0xd439: vd439 = ADD vd437(0x20), vd436
    0xd43b: RETURN vd432, vd439

}

function getDepositMultiplier()() public {
    Begin block 0x12a
    prev=[], succ=[0x132, 0x136]
    =================================
    0x12b: v12b = CALLVALUE 
    0x12d: v12d = ISZERO v12b
    0x12e: v12e(0x136) = CONST 
    0x131: JUMPI v12e(0x136), v12d

    Begin block 0x132
    prev=[0x12a], succ=[]
    =================================
    0x132: v132(0x0) = CONST 
    0x135: REVERT v132(0x0), v132(0x0)

    Begin block 0x136
    prev=[0x12a], succ=[0xd45b]
    =================================
    0x138: v138(0xd45b) = CONST 
    0x13b: v13b(0x47a) = CONST 
    0x13e: v13e_0 = CALLPRIVATE v13b(0x47a), v138(0xd45b)

    Begin block 0xd45b
    prev=[0x136], succ=[]
    =================================
    0xd45c: vd45c(0x40) = CONST 
    0xd45f: vd45f = MLOAD vd45c(0x40)
    0xd462: MSTORE vd45f, v13e_0
    0xd463: vd463 = MLOAD vd45c(0x40)
    0xd467: vd467 = SUB vd45f, vd463
    0xd468: vd468(0x20) = CONST 
    0xd46a: vd46a = ADD vd468(0x20), vd467
    0xd46c: RETURN vd463, vd46a

}

function allDeposits()() public {
    Begin block 0x13f
    prev=[], succ=[0x147, 0x14b]
    =================================
    0x140: v140 = CALLVALUE 
    0x142: v142 = ISZERO v140
    0x143: v143(0x14b) = CONST 
    0x146: JUMPI v143(0x14b), v142

    Begin block 0x147
    prev=[0x13f], succ=[]
    =================================
    0x147: v147(0x0) = CONST 
    0x14a: REVERT v147(0x0), v147(0x0)

    Begin block 0x14b
    prev=[0x13f], succ=[0x504]
    =================================
    0x14d: v14d(0xd48c) = CONST 
    0x150: v150(0x504) = CONST 
    0x153: JUMP v150(0x504)

    Begin block 0x504
    prev=[0x14b], succ=[0xd48c]
    =================================
    0x505: v505(0x8) = CONST 
    0x507: v507 = SLOAD v505(0x8)
    0x509: JUMP v14d(0xd48c)

    Begin block 0xd48c
    prev=[0x504], succ=[]
    =================================
    0xd48d: vd48d(0x40) = CONST 
    0xd490: vd490 = MLOAD vd48d(0x40)
    0xd493: MSTORE vd490, v507
    0xd494: vd494 = MLOAD vd48d(0x40)
    0xd498: vd498 = SUB vd490, vd494
    0xd499: vd499(0x20) = CONST 
    0xd49b: vd49b = ADD vd499(0x20), vd498
    0xd49d: RETURN vd494, vd49b

}

function time(address)() public {
    Begin block 0x154
    prev=[], succ=[0x15c, 0x160]
    =================================
    0x155: v155 = CALLVALUE 
    0x157: v157 = ISZERO v155
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x154], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x154], succ=[0x50a]
    =================================
    0x162: v162(0xd4bd) = CONST 
    0x165: v165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a: v17a(0x4) = CONST 
    0x17c: v17c = CALLDATALOAD v17a(0x4)
    0x17d: v17d = AND v17c, v165(0xffffffffffffffffffffffffffffffffffffffff)
    0x17e: v17e(0x50a) = CONST 
    0x181: JUMP v17e(0x50a)

    Begin block 0x50a
    prev=[0x160], succ=[0xd4bd]
    =================================
    0x50b: v50b(0x1) = CONST 
    0x50d: v50d(0x20) = CONST 
    0x50f: MSTORE v50d(0x20), v50b(0x1)
    0x510: v510(0x0) = CONST 
    0x514: MSTORE v510(0x0), v17d
    0x515: v515(0x40) = CONST 
    0x518: v518 = SHA3 v510(0x0), v515(0x40)
    0x519: v519 = SLOAD v518
    0x51b: JUMP v162(0xd4bd)

    Begin block 0xd4bd
    prev=[0x50a], succ=[]
    =================================
    0xd4be: vd4be(0x40) = CONST 
    0xd4c1: vd4c1 = MLOAD vd4be(0x40)
    0xd4c4: MSTORE vd4c1, v519
    0xd4c5: vd4c5 = MLOAD vd4be(0x40)
    0xd4c9: vd4c9 = SUB vd4c1, vd4c5
    0xd4ca: vd4ca(0x20) = CONST 
    0xd4cc: vd4cc = ADD vd4ca(0x20), vd4c9
    0xd4ce: RETURN vd4c5, vd4cc

}

function lastPayment()() public {
    Begin block 0x182
    prev=[], succ=[0x18a, 0x18e]
    =================================
    0x183: v183 = CALLVALUE 
    0x185: v185 = ISZERO v183
    0x186: v186(0x18e) = CONST 
    0x189: JUMPI v186(0x18e), v185

    Begin block 0x18a
    prev=[0x182], succ=[]
    =================================
    0x18a: v18a(0x0) = CONST 
    0x18d: REVERT v18a(0x0), v18a(0x0)

    Begin block 0x18e
    prev=[0x182], succ=[0x51c]
    =================================
    0x190: v190(0xd4ee) = CONST 
    0x193: v193(0x51c) = CONST 
    0x196: JUMP v193(0x51c)

    Begin block 0x51c
    prev=[0x18e], succ=[0xd4ee]
    =================================
    0x51d: v51d(0xb) = CONST 
    0x51f: v51f = SLOAD v51d(0xb)
    0x521: JUMP v190(0xd4ee)

    Begin block 0xd4ee
    prev=[0x51c], succ=[]
    =================================
    0xd4ef: vd4ef(0x40) = CONST 
    0xd4f2: vd4f2 = MLOAD vd4ef(0x40)
    0xd4f5: MSTORE vd4f2, v51f
    0xd4f6: vd4f6 = MLOAD vd4ef(0x40)
    0xd4fa: vd4fa = SUB vd4f2, vd4f6
    0xd4fb: vd4fb(0x20) = CONST 
    0xd4fd: vd4fd = ADD vd4fb(0x20), vd4fa
    0xd4ff: RETURN vd4f6, vd4fd

}

function authorizationPayment()() public {
    Begin block 0x197
    prev=[], succ=[0x19f, 0x1a3]
    =================================
    0x198: v198 = CALLVALUE 
    0x19a: v19a = ISZERO v198
    0x19b: v19b(0x1a3) = CONST 
    0x19e: JUMPI v19b(0x1a3), v19a

    Begin block 0x19f
    prev=[0x197], succ=[]
    =================================
    0x19f: v19f(0x0) = CONST 
    0x1a2: REVERT v19f(0x0), v19f(0x0)

    Begin block 0x1a3
    prev=[0x197], succ=[0x1ac]
    =================================
    0x1a5: v1a5(0x1ac) = CONST 
    0x1a8: v1a8(0x522) = CONST 
    0x1ab: v1ab_0 = CALLPRIVATE v1a8(0x522), v1a5(0x1ac)

    Begin block 0x1ac
    prev=[0x1a3], succ=[]
    =================================
    0x1ad: v1ad(0x40) = CONST 
    0x1b0: v1b0 = MLOAD v1ad(0x40)
    0x1b2: v1b2 = ISZERO v1ab_0
    0x1b3: v1b3 = ISZERO v1b2
    0x1b5: MSTORE v1b0, v1b3
    0x1b6: v1b6 = MLOAD v1ad(0x40)
    0x1ba: v1ba = SUB v1b0, v1b6
    0x1bb: v1bb(0x20) = CONST 
    0x1bd: v1bd = ADD v1bb(0x20), v1ba
    0x1bf: RETURN v1b6, v1bd

}

function allBeneficiaries()() public {
    Begin block 0x1c0
    prev=[], succ=[0x1c8, 0x1cc]
    =================================
    0x1c1: v1c1 = CALLVALUE 
    0x1c3: v1c3 = ISZERO v1c1
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1c0], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1c0], succ=[0x575]
    =================================
    0x1ce: v1ce(0xd51f) = CONST 
    0x1d1: v1d1(0x575) = CONST 
    0x1d4: JUMP v1d1(0x575)

    Begin block 0x575
    prev=[0x1cc], succ=[0xd51f]
    =================================
    0x576: v576(0xa) = CONST 
    0x578: v578 = SLOAD v576(0xa)
    0x57a: JUMP v1ce(0xd51f)

    Begin block 0xd51f
    prev=[0x575], succ=[]
    =================================
    0xd520: vd520(0x40) = CONST 
    0xd523: vd523 = MLOAD vd520(0x40)
    0xd526: MSTORE vd523, v578
    0xd527: vd527 = MLOAD vd520(0x40)
    0xd52b: vd52b = SUB vd523, vd527
    0xd52c: vd52c(0x20) = CONST 
    0xd52e: vd52e = ADD vd52c(0x20), vd52b
    0xd530: RETURN vd527, vd52e

}

function 0x1d5(v1d5arg0) private {
    Begin block 0x1d5
    prev=[], succ=[0x1df, 0x2fc]
    =================================
    0x1d6: v1d6(0x0) = CONST 
    0x1d8: v1d8 = CALLVALUE 
    0x1d9: v1d9 = GT v1d8, v1d6(0x0)
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db(0x2fc) = CONST 
    0x1de: JUMPI v1db(0x2fc), v1da

    Begin block 0x1df
    prev=[0x1d5], succ=[0x1f5, 0x234]
    =================================
    0x1df: v1df = CALLER 
    0x1e0: v1e0(0x0) = CONST 
    0x1e4: MSTORE v1e0(0x0), v1df
    0x1e5: v1e5(0x20) = CONST 
    0x1e9: MSTORE v1e5(0x20), v1e0(0x0)
    0x1ea: v1ea(0x40) = CONST 
    0x1ed: v1ed = SHA3 v1e0(0x0), v1ea(0x40)
    0x1ee: v1ee = SLOAD v1ed
    0x1ef: v1ef = ISZERO v1ee
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x234) = CONST 
    0x1f4: JUMPI v1f1(0x234), v1f0

    Begin block 0x1f5
    prev=[0x1df], succ=[0x234]
    =================================
    0x1f5: v1f5(0x40) = CONST 
    0x1f8: v1f8 = MLOAD v1f5(0x40)
    0x1f9: v1f9 = CALLVALUE 
    0x1fb: MSTORE v1f8, v1f9
    0x1fd: v1fd = MLOAD v1f5(0x40)
    0x1fe: v1fe = CALLER 
    0x200: v200(0x3ea43d7cccef4082f1b722579c174bffc4fed08469258b70da775c6909aa7b28) = CONST 
    0x225: v225 = SUB v1f8, v1fd
    0x226: v226(0x20) = CONST 
    0x228: v228 = ADD v226(0x20), v225
    0x22a: LOG2 v1fd, v228, v200(0x3ea43d7cccef4082f1b722579c174bffc4fed08469258b70da775c6909aa7b28), v1fe
    0x22b: v22b(0xa) = CONST 
    0x22e: v22e = SLOAD v22b(0xa)
    0x22f: v22f(0x1) = CONST 
    0x231: v231 = ADD v22f(0x1), v22e
    0x233: SSTORE v22b(0xa), v231
    0xfb4: vfb4(0x234) = CONST 
    0xfd4: JUMP vfb4(0x234)

    Begin block 0x234
    prev=[0x1df, 0x1f5], succ=[0x23e]
    =================================
    0x235: v235(0x0) = CONST 
    0x237: v237(0x23e) = CONST 
    0x23a: v23a(0x47a) = CONST 
    0x23d: v23d_0 = CALLPRIVATE v23a(0x47a), v237(0x23e)

    Begin block 0x23e
    prev=[0x234], succ=[0x246, 0x26c]
    =================================
    0x23f: v23f = GT v23d_0, v235(0x0)
    0x241: v241 = ISZERO v23f
    0x242: v242(0x26c) = CONST 
    0x245: JUMPI v242(0x26c), v241

    Begin block 0x246
    prev=[0x23e], succ=[0x268]
    =================================
    0x247: v247(0x7) = CONST 
    0x249: v249 = SLOAD v247(0x7)
    0x24a: v24a = CALLER 
    0x24b: v24b(0x0) = CONST 
    0x24f: MSTORE v24b(0x0), v24a
    0x250: v250(0x1) = CONST 
    0x252: v252(0x20) = CONST 
    0x254: MSTORE v252(0x20), v250(0x1)
    0x255: v255(0x40) = CONST 
    0x258: v258 = SHA3 v24b(0x0), v255(0x40)
    0x259: v259 = SLOAD v258
    0x25a: v25a(0x268) = CONST 
    0x25e: v25e(0xffffffff) = CONST 
    0x263: v263(0x57b) = CONST 
    0x266: v266(0x57b) = AND v263(0x57b), v25e(0xffffffff)
    0x267: v267_0 = CALLPRIVATE v266(0x57b), v249, v259, v25a(0x268)

    Begin block 0x268
    prev=[0x246], succ=[0x26c]
    =================================
    0x269: v269 = TIMESTAMP 
    0x26a: v26a = LT v269, v267_0
    0x26b: v26b = ISZERO v26a
    0x19b4: v19b4(0x26c) = CONST 
    0x19d4: JUMP v19b4(0x26c)

    Begin block 0x26c
    prev=[0x23e, 0x268], succ=[0x272, 0x279]
    =================================
    0x26c_0x0: v26c_0 = PHI v23f, v26b
    0x26d: v26d = ISZERO v26c_0
    0x26e: v26e(0x279) = CONST 
    0x271: JUMPI v26e(0x279), v26d

    Begin block 0x272
    prev=[0x26c], succ=[0x279]
    =================================
    0x272: v272(0x279) = CONST 
    0x275: v275(0x591) = CONST 
    0x278: CALLPRIVATE v275(0x591), v272(0x279)

    Begin block 0x279
    prev=[0x26c, 0x272], succ=[0x299]
    =================================
    0x27a: v27a = CALLER 
    0x27b: v27b(0x0) = CONST 
    0x27f: MSTORE v27b(0x0), v27a
    0x280: v280(0x20) = CONST 
    0x284: MSTORE v280(0x20), v27b(0x0)
    0x285: v285(0x40) = CONST 
    0x288: v288 = SHA3 v27b(0x0), v285(0x40)
    0x289: v289 = SLOAD v288
    0x28a: v28a(0x299) = CONST 
    0x28e: v28e = CALLVALUE 
    0x28f: v28f(0xffffffff) = CONST 
    0x294: v294(0x57b) = CONST 
    0x297: v297(0x57b) = AND v294(0x57b), v28f(0xffffffff)
    0x298: v298_0 = CALLPRIVATE v297(0x57b), v28e, v289, v28a(0x299)

    Begin block 0x299
    prev=[0x279], succ=[0xd550]
    =================================
    0x29a: v29a = CALLER 
    0x29b: v29b(0x0) = CONST 
    0x29f: MSTORE v29b(0x0), v29a
    0x2a0: v2a0(0x20) = CONST 
    0x2a4: MSTORE v2a0(0x20), v29b(0x0)
    0x2a5: v2a5(0x40) = CONST 
    0x2a9: v2a9 = SHA3 v29b(0x0), v2a5(0x40)
    0x2ad: SSTORE v2a9, v298_0
    0x2ae: v2ae(0x1) = CONST 
    0x2b1: MSTORE v2a0(0x20), v2ae(0x1)
    0x2b5: v2b5 = SHA3 v29b(0x0), v2a5(0x40)
    0x2b6: v2b6 = TIMESTAMP 
    0x2b8: SSTORE v2b5, v2b6
    0x2b9: v2b9(0x8) = CONST 
    0x2bc: v2bc = SLOAD v2b9(0x8)
    0x2bd: v2bd = CALLVALUE 
    0x2c0: v2c0 = ADD v2bd, v2bc
    0x2c3: SSTORE v2b9(0x8), v2c0
    0x2c5: v2c5 = MLOAD v2a5(0x40)
    0x2c8: MSTORE v2c5, v2bd
    0x2ca: v2ca = MLOAD v2a5(0x40)
    0x2cd: v2cd(0x2cb77763bc1e8490c1a904905c4d74b4269919aca114464f4bb4d911e60de364) = CONST 
    0x2f2: v2f2 = SUB v2c5, v2ca
    0x2f5: v2f5 = ADD v2a0(0x20), v2f2
    0x2f7: LOG2 v2ca, v2f5, v2cd(0x2cb77763bc1e8490c1a904905c4d74b4269919aca114464f4bb4d911e60de364), v29a
    0x2f8: v2f8(0xd550) = CONST 
    0x2fb: JUMP v2f8(0xd550)

    Begin block 0xd550
    prev=[0x299], succ=[]
    =================================
    0xd551: RETURNPRIVATE v1d5arg0

    Begin block 0x2fc
    prev=[0x1d5], succ=[0xd571]
    =================================
    0x2fd: v2fd(0xd571) = CONST 
    0x300: v300(0x591) = CONST 
    0x303: CALLPRIVATE v300(0x591), v2fd(0xd571)

    Begin block 0xd571
    prev=[0x2fc], succ=[]
    =================================
    0xd572: RETURNPRIVATE v1d5arg0

}

function 0x31e(v31earg0) private {
    Begin block 0x31e
    prev=[], succ=[0x360]
    =================================
    0x31f: v31f(0x0) = CONST 
    0x322: v322(0x0) = CONST 
    0x325: v325(0x0) = CONST 
    0x328: v328(0x0) = CONST 
    0x32a: v32a = ADDRESS 
    0x32b: v32b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x340: v340 = AND v32b(0xffffffffffffffffffffffffffffffffffffffff), v32a
    0x341: v341 = BALANCE v340
    0x344: v344(0x360) = CONST 
    0x347: v347(0xde0b6b3a7640000) = CONST 
    0x350: v350(0x2) = CONST 
    0x352: v352 = SLOAD v350(0x2)
    0x353: v353(0x752) = CONST 
    0x359: v359(0xffffffff) = CONST 
    0x35e: v35e(0x752) = AND v359(0xffffffff), v353(0x752)
    0x35f: v35f_0 = CALLPRIVATE v35e(0x752), v347(0xde0b6b3a7640000), v352, v344(0x360)

    Begin block 0x360
    prev=[0x31e], succ=[0x37e]
    =================================
    0x361: v361(0x3) = CONST 
    0x363: v363 = SLOAD v361(0x3)
    0x367: v367(0x37e) = CONST 
    0x36b: v36b(0xde0b6b3a7640000) = CONST 
    0x374: v374(0xffffffff) = CONST 
    0x379: v379(0x752) = CONST 
    0x37c: v37c(0x752) = AND v379(0x752), v374(0xffffffff)
    0x37d: v37d_0 = CALLPRIVATE v37c(0x752), v36b(0xde0b6b3a7640000), v363, v367(0x37e)

    Begin block 0x37e
    prev=[0x360], succ=[0x39c]
    =================================
    0x37f: v37f(0x4) = CONST 
    0x381: v381 = SLOAD v37f(0x4)
    0x385: v385(0x39c) = CONST 
    0x389: v389(0xde0b6b3a7640000) = CONST 
    0x392: v392(0xffffffff) = CONST 
    0x397: v397(0x752) = CONST 
    0x39a: v39a(0x752) = AND v397(0x752), v392(0xffffffff)
    0x39b: v39b_0 = CALLPRIVATE v39a(0x752), v389(0xde0b6b3a7640000), v381, v385(0x39c)

    Begin block 0x39c
    prev=[0x37e], succ=[0x3ba]
    =================================
    0x39d: v39d(0x5) = CONST 
    0x39f: v39f = SLOAD v39d(0x5)
    0x3a3: v3a3(0x3ba) = CONST 
    0x3a7: v3a7(0xde0b6b3a7640000) = CONST 
    0x3b0: v3b0(0xffffffff) = CONST 
    0x3b5: v3b5(0x752) = CONST 
    0x3b8: v3b8(0x752) = AND v3b5(0x752), v3b0(0xffffffff)
    0x3b9: v3b9_0 = CALLPRIVATE v3b8(0x752), v3a7(0xde0b6b3a7640000), v39f, v3a3(0x3ba)

    Begin block 0x3ba
    prev=[0x39c], succ=[0x3d8]
    =================================
    0x3bb: v3bb(0x6) = CONST 
    0x3bd: v3bd = SLOAD v3bb(0x6)
    0x3c1: v3c1(0x3d8) = CONST 
    0x3c5: v3c5(0xde0b6b3a7640000) = CONST 
    0x3ce: v3ce(0xffffffff) = CONST 
    0x3d3: v3d3(0x752) = CONST 
    0x3d6: v3d6(0x752) = AND v3d3(0x752), v3ce(0xffffffff)
    0x3d7: v3d7_0 = CALLPRIVATE v3d6(0x752), v3c5(0xde0b6b3a7640000), v3bd, v3c1(0x3d8)

    Begin block 0x3d8
    prev=[0x3ba], succ=[0x3e3, 0x3ec]
    =================================
    0x3dd: v3dd = LT v341, v35f_0
    0x3de: v3de = ISZERO v3dd
    0x3df: v3df(0x3ec) = CONST 
    0x3e2: JUMPI v3df(0x3ec), v3de

    Begin block 0x3e3
    prev=[0x3d8], succ=[0xd592]
    =================================
    0x3e3: v3e3(0x1a9) = CONST 
    0x3e8: v3e8(0xd592) = CONST 
    0x3eb: JUMP v3e8(0xd592)

    Begin block 0xd592
    prev=[0x3e3], succ=[]
    =================================
    0xd59a: RETURNPRIVATE v31earg0, v3e3(0x1a9)

    Begin block 0x3ec
    prev=[0x3d8], succ=[0x3f7, 0x3fb]
    =================================
    0x3ef: v3ef = LT v341, v35f_0
    0x3f0: v3f0 = ISZERO v3ef
    0x3f2: v3f2 = ISZERO v3f0
    0x3f3: v3f3(0x3fb) = CONST 
    0x3f6: JUMPI v3f3(0x3fb), v3f2

    Begin block 0x3f7
    prev=[0x3ec], succ=[0x3fb]
    =================================
    0x3fa: v3fa = LT v341, v37d_0
    0x23b4: v23b4(0x3fb) = CONST 
    0x23d4: JUMP v23b4(0x3fb)

    Begin block 0x3fb
    prev=[0x3ec, 0x3f7], succ=[0x401, 0x40a]
    =================================
    0x3fb_0x0: v3fb_0 = PHI v3f0, v3fa
    0x3fc: v3fc = ISZERO v3fb_0
    0x3fd: v3fd(0x40a) = CONST 
    0x400: JUMPI v3fd(0x40a), v3fc

    Begin block 0x401
    prev=[0x3fb], succ=[0xd5ba]
    =================================
    0x401: v401(0x1c2) = CONST 
    0x406: v406(0xd5ba) = CONST 
    0x409: JUMP v406(0xd5ba)

    Begin block 0xd5ba
    prev=[0x401], succ=[]
    =================================
    0xd5c2: RETURNPRIVATE v31earg0, v401(0x1c2)

    Begin block 0x40a
    prev=[0x3fb], succ=[0x415, 0x419]
    =================================
    0x40d: v40d = LT v341, v37d_0
    0x40e: v40e = ISZERO v40d
    0x410: v410 = ISZERO v40e
    0x411: v411(0x419) = CONST 
    0x414: JUMPI v411(0x419), v410

    Begin block 0x415
    prev=[0x40a], succ=[0x419]
    =================================
    0x418: v418 = LT v341, v39b_0
    0x2db4: v2db4(0x419) = CONST 
    0x2dd4: JUMP v2db4(0x419)

    Begin block 0x419
    prev=[0x40a, 0x415], succ=[0x41f, 0x428]
    =================================
    0x419_0x0: v419_0 = PHI v40e, v418
    0x41a: v41a = ISZERO v419_0
    0x41b: v41b(0x428) = CONST 
    0x41e: JUMPI v41b(0x428), v41a

    Begin block 0x41f
    prev=[0x419], succ=[0xd5e2]
    =================================
    0x41f: v41f(0x1db) = CONST 
    0x424: v424(0xd5e2) = CONST 
    0x427: JUMP v424(0xd5e2)

    Begin block 0xd5e2
    prev=[0x41f], succ=[]
    =================================
    0xd5ea: RETURNPRIVATE v31earg0, v41f(0x1db)

    Begin block 0x428
    prev=[0x419], succ=[0x433, 0x437]
    =================================
    0x42b: v42b = LT v341, v39b_0
    0x42c: v42c = ISZERO v42b
    0x42e: v42e = ISZERO v42c
    0x42f: v42f(0x437) = CONST 
    0x432: JUMPI v42f(0x437), v42e

    Begin block 0x433
    prev=[0x428], succ=[0x437]
    =================================
    0x436: v436 = LT v341, v3b9_0
    0x37b4: v37b4(0x437) = CONST 
    0x37d4: JUMP v37b4(0x437)

    Begin block 0x437
    prev=[0x428, 0x433], succ=[0x43d, 0x446]
    =================================
    0x437_0x0: v437_0 = PHI v42c, v436
    0x438: v438 = ISZERO v437_0
    0x439: v439(0x446) = CONST 
    0x43c: JUMPI v439(0x446), v438

    Begin block 0x43d
    prev=[0x437], succ=[0xd60a]
    =================================
    0x43d: v43d(0x1f4) = CONST 
    0x442: v442(0xd60a) = CONST 
    0x445: JUMP v442(0xd60a)

    Begin block 0xd60a
    prev=[0x43d], succ=[]
    =================================
    0xd612: RETURNPRIVATE v31earg0, v43d(0x1f4)

    Begin block 0x446
    prev=[0x437], succ=[0x451, 0x455]
    =================================
    0x449: v449 = LT v341, v3b9_0
    0x44a: v44a = ISZERO v449
    0x44c: v44c = ISZERO v44a
    0x44d: v44d(0x455) = CONST 
    0x450: JUMPI v44d(0x455), v44c

    Begin block 0x451
    prev=[0x446], succ=[0x455]
    =================================
    0x454: v454 = LT v341, v3d7_0
    0x41b4: v41b4(0x455) = CONST 
    0x41d4: JUMP v41b4(0x455)

    Begin block 0x455
    prev=[0x446, 0x451], succ=[0x45b, 0x464]
    =================================
    0x455_0x0: v455_0 = PHI v44a, v454
    0x456: v456 = ISZERO v455_0
    0x457: v457(0x464) = CONST 
    0x45a: JUMPI v457(0x464), v456

    Begin block 0x45b
    prev=[0x455], succ=[0xd632]
    =================================
    0x45b: v45b(0x20d) = CONST 
    0x460: v460(0xd632) = CONST 
    0x463: JUMP v460(0xd632)

    Begin block 0xd632
    prev=[0x45b], succ=[]
    =================================
    0xd63a: RETURNPRIVATE v31earg0, v45b(0x20d)

    Begin block 0x464
    prev=[0x455], succ=[0x46c, 0xd65a]
    =================================
    0x467: v467 = LT v341, v3d7_0
    0x468: v468(0xd65a) = CONST 
    0x46b: JUMPI v468(0xd65a), v467

    Begin block 0x46c
    prev=[0x464], succ=[0xd746]
    =================================
    0x46c: v46c(0x226) = CONST 
    0x4bb4: v4bb4(0xd746) = CONST 
    0x4bd4: JUMP v4bb4(0xd746)

    Begin block 0xd746
    prev=[0x46c], succ=[]
    =================================
    0xd74e: RETURNPRIVATE v31earg0, v46c(0x226)

    Begin block 0xd65a
    prev=[0x464], succ=[]
    =================================
    0xd662: RETURNPRIVATE v31earg0, v31f(0x0)

}

function 0x47a(v47aarg0) private {
    Begin block 0x47a
    prev=[], succ=[0x488]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47e: v47e(0x0) = CONST 
    0x481: v481(0x488) = CONST 
    0x484: v484(0x31e) = CONST 
    0x487: v487_0 = CALLPRIVATE v484(0x31e), v481(0x488)

    Begin block 0x488
    prev=[0x47a], succ=[0xd682]
    =================================
    0x489: v489 = CALLER 
    0x48a: v48a(0x0) = CONST 
    0x48e: MSTORE v48a(0x0), v489
    0x48f: v48f(0x20) = CONST 
    0x493: MSTORE v48f(0x20), v48a(0x0)
    0x494: v494(0x40) = CONST 
    0x497: v497 = SHA3 v48a(0x0), v494(0x40)
    0x498: v498 = SLOAD v497
    0x49c: v49c(0x4bf) = CONST 
    0x4a0: v4a0(0x2710) = CONST 
    0x4a4: v4a4(0xd682) = CONST 
    0x4a9: v4a9(0xffffffff) = CONST 
    0x4ae: v4ae(0x752) = CONST 
    0x4b1: v4b1(0x752) = AND v4ae(0x752), v4a9(0xffffffff)
    0x4b2: v4b2_0 = CALLPRIVATE v4b1(0x752), v487_0, v498, v4a4(0xd682)

    Begin block 0xd682
    prev=[0x488], succ=[0x4bf]
    =================================
    0xd684: vd684(0xffffffff) = CONST 
    0xd689: vd689(0x776) = CONST 
    0xd68c: vd68c(0x776) = AND vd689(0x776), vd684(0xffffffff)
    0xd68d: vd68d_0 = CALLPRIVATE vd68c(0x776), v4a0(0x2710), v4b2_0, v49c(0x4bf)

    Begin block 0x4bf
    prev=[0xd682], succ=[0x78d]
    =================================
    0x4c0: v4c0(0x7) = CONST 
    0x4c2: v4c2 = SLOAD v4c0(0x7)
    0x4c3: v4c3 = CALLER 
    0x4c4: v4c4(0x0) = CONST 
    0x4c8: MSTORE v4c4(0x0), v4c3
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb(0x20) = CONST 
    0x4cd: MSTORE v4cb(0x20), v4c9(0x1)
    0x4ce: v4ce(0x40) = CONST 
    0x4d1: v4d1 = SHA3 v4c4(0x0), v4ce(0x40)
    0x4d2: v4d2 = SLOAD v4d1
    0x4d6: v4d6(0x4ea) = CONST 
    0x4da: v4da(0xd6ad) = CONST 
    0x4de: v4de = TIMESTAMP 
    0x4e0: v4e0(0xffffffff) = CONST 
    0x4e5: v4e5(0x78d) = CONST 
    0x4e8: v4e8(0x78d) = AND v4e5(0x78d), v4e0(0xffffffff)
    0x4e9: JUMP v4e8(0x78d)

    Begin block 0x78d
    prev=[0x4bf], succ=[0x798, 0x799]
    =================================
    0x78e: v78e(0x0) = CONST 
    0x792: v792 = GT v4d2, v4de
    0x793: v793 = ISZERO v792
    0x794: v794(0x799) = CONST 
    0x797: JUMPI v794(0x799), v793

    Begin block 0x798
    prev=[0x78d], succ=[]
    =================================
    0x798: THROW 

    Begin block 0x799
    prev=[0x78d], succ=[0xd6ad]
    =================================
    0x79c: v79c = SUB v4de, v4d2
    0x79e: JUMP v4da(0xd6ad)

    Begin block 0xd6ad
    prev=[0x799], succ=[0x4ea]
    =================================
    0xd6af: vd6af(0xffffffff) = CONST 
    0xd6b4: vd6b4(0x776) = CONST 
    0xd6b7: vd6b7(0x776) = AND vd6b4(0x776), vd6af(0xffffffff)
    0xd6b8: vd6b8_0 = CALLPRIVATE vd6b7(0x776), v4c2, v79c, v4d6(0x4ea)

    Begin block 0x4ea
    prev=[0xd6ad], succ=[0x4fc]
    =================================
    0x4ed: v4ed(0x4fc) = CONST 
    0x4f2: v4f2(0xffffffff) = CONST 
    0x4f7: v4f7(0x752) = CONST 
    0x4fa: v4fa(0x752) = AND v4f7(0x752), v4f2(0xffffffff)
    0x4fb: v4fb_0 = CALLPRIVATE v4fa(0x752), vd6b8_0, vd68d_0, v4ed(0x4fc)

    Begin block 0x4fc
    prev=[0x4ea], succ=[]
    =================================
    0x503: RETURNPRIVATE v47aarg0, v4fb_0

}

function 0x522(v522arg0) private {
    Begin block 0x522
    prev=[], succ=[0x53b, 0x561]
    =================================
    0x523: v523 = CALLER 
    0x524: v524(0x0) = CONST 
    0x528: MSTORE v524(0x0), v523
    0x529: v529(0x20) = CONST 
    0x52d: MSTORE v529(0x20), v524(0x0)
    0x52e: v52e(0x40) = CONST 
    0x531: v531 = SHA3 v524(0x0), v52e(0x40)
    0x532: v532 = SLOAD v531
    0x534: v534 = LT v524(0x0), v532
    0x536: v536 = ISZERO v534
    0x537: v537(0x561) = CONST 
    0x53a: JUMPI v537(0x561), v536

    Begin block 0x53b
    prev=[0x522], succ=[0x55d]
    =================================
    0x53c: v53c(0x7) = CONST 
    0x53e: v53e = SLOAD v53c(0x7)
    0x53f: v53f = CALLER 
    0x540: v540(0x0) = CONST 
    0x544: MSTORE v540(0x0), v53f
    0x545: v545(0x1) = CONST 
    0x547: v547(0x20) = CONST 
    0x549: MSTORE v547(0x20), v545(0x1)
    0x54a: v54a(0x40) = CONST 
    0x54d: v54d = SHA3 v540(0x0), v54a(0x40)
    0x54e: v54e = SLOAD v54d
    0x54f: v54f(0x55d) = CONST 
    0x553: v553(0xffffffff) = CONST 
    0x558: v558(0x57b) = CONST 
    0x55b: v55b(0x57b) = AND v558(0x57b), v553(0xffffffff)
    0x55c: v55c_0 = CALLPRIVATE v55b(0x57b), v53e, v54e, v54f(0x55d)

    Begin block 0x55d
    prev=[0x53b], succ=[0x561]
    =================================
    0x55e: v55e = TIMESTAMP 
    0x55f: v55f = LT v55e, v55c_0
    0x560: v560 = ISZERO v55f
    0x55b4: v55b4(0x561) = CONST 
    0x55d4: JUMP v55b4(0x561)

    Begin block 0x561
    prev=[0x522, 0x55d], succ=[0x567, 0x56e]
    =================================
    0x561_0x0: v561_0 = PHI v534, v560
    0x562: v562 = ISZERO v561_0
    0x563: v563(0x56e) = CONST 
    0x566: JUMPI v563(0x56e), v562

    Begin block 0x567
    prev=[0x561], succ=[0xd6d8]
    =================================
    0x568: v568(0x1) = CONST 
    0x56a: v56a(0xd6d8) = CONST 
    0x56d: JUMP v56a(0xd6d8)

    Begin block 0xd6d8
    prev=[0x567], succ=[]
    =================================
    0xd6da: RETURNPRIVATE v522arg0, v568(0x1)

    Begin block 0x56e
    prev=[0x561], succ=[0xd76e]
    =================================
    0x570: v570(0x0) = CONST 
    0x5fb4: v5fb4(0xd76e) = CONST 
    0x5fd4: JUMP v5fb4(0xd76e)

    Begin block 0xd76e
    prev=[0x56e], succ=[]
    =================================
    0xd770: RETURNPRIVATE v522arg0, v570(0x0)

}

function 0x57b(v57barg0, v57barg1, v57barg2) private {
    Begin block 0x57b
    prev=[], succ=[0x589, 0xd6fa]
    =================================
    0x57c: v57c(0x0) = CONST 
    0x580: v580 = ADD v57barg0, v57barg1
    0x583: v583 = LT v580, v57barg1
    0x584: v584 = ISZERO v583
    0x585: v585(0xd6fa) = CONST 
    0x588: JUMPI v585(0xd6fa), v584

    Begin block 0x589
    prev=[0x57b], succ=[]
    =================================
    0x589: THROW 

    Begin block 0xd6fa
    prev=[0x57b], succ=[]
    =================================
    0xd700: RETURNPRIVATE v57barg2, v580

}

function 0x591(v591arg0) private {
    Begin block 0x591
    prev=[], succ=[0x5a8, 0x60e]
    =================================
    0x592: v592 = CALLER 
    0x593: v593(0x0) = CONST 
    0x597: MSTORE v593(0x0), v592
    0x598: v598(0x20) = CONST 
    0x59c: MSTORE v598(0x20), v593(0x0)
    0x59d: v59d(0x40) = CONST 
    0x5a0: v5a0 = SHA3 v593(0x0), v59d(0x40)
    0x5a1: v5a1 = SLOAD v5a0
    0x5a3: v5a3 = LT v593(0x0), v5a1
    0x5a4: v5a4(0x60e) = CONST 
    0x5a7: JUMPI v5a4(0x60e), v5a3

    Begin block 0x5a8
    prev=[0x591], succ=[]
    =================================
    0x5a8: v5a8(0x40) = CONST 
    0x5ab: v5ab = MLOAD v5a8(0x40)
    0x5ac: v5ac(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x5ce: MSTORE v5ab, v5ac(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1(0x4) = CONST 
    0x5d4: v5d4 = ADD v5ab, v5d1(0x4)
    0x5d5: MSTORE v5d4, v5cf(0x20)
    0x5d6: v5d6(0x11) = CONST 
    0x5d8: v5d8(0x24) = CONST 
    0x5db: v5db = ADD v5ab, v5d8(0x24)
    0x5dc: MSTORE v5db, v5d6(0x11)
    0x5dd: v5dd(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000) = CONST 
    0x5fe: v5fe(0x44) = CONST 
    0x601: v601 = ADD v5ab, v5fe(0x44)
    0x602: MSTORE v601, v5dd(0x4465706f736974206e6f7420666f756e64000000000000000000000000000000)
    0x604: v604 = MLOAD v5a8(0x40)
    0x608: v608 = SUB v5ab, v604
    0x609: v609(0x64) = CONST 
    0x60b: v60b = ADD v609(0x64), v608
    0x60d: REVERT v604, v60b

    Begin block 0x60e
    prev=[0x591], succ=[0x630]
    =================================
    0x60f: v60f(0x7) = CONST 
    0x611: v611 = SLOAD v60f(0x7)
    0x612: v612 = CALLER 
    0x613: v613(0x0) = CONST 
    0x617: MSTORE v613(0x0), v612
    0x618: v618(0x1) = CONST 
    0x61a: v61a(0x20) = CONST 
    0x61c: MSTORE v61a(0x20), v618(0x1)
    0x61d: v61d(0x40) = CONST 
    0x620: v620 = SHA3 v613(0x0), v61d(0x40)
    0x621: v621 = SLOAD v620
    0x622: v622(0x630) = CONST 
    0x626: v626(0xffffffff) = CONST 
    0x62b: v62b(0x57b) = CONST 
    0x62e: v62e(0x57b) = AND v62b(0x57b), v626(0xffffffff)
    0x62f: v62f_0 = CALLPRIVATE v62e(0x57b), v611, v621, v622(0x630)

    Begin block 0x630
    prev=[0x60e], succ=[0x638, 0x6c4]
    =================================
    0x631: v631 = TIMESTAMP 
    0x632: v632 = LT v631, v62f_0
    0x633: v633 = ISZERO v632
    0x634: v634(0x6c4) = CONST 
    0x637: JUMPI v634(0x6c4), v633

    Begin block 0x638
    prev=[0x630], succ=[]
    =================================
    0x638: v638(0x40) = CONST 
    0x63b: v63b = MLOAD v638(0x40)
    0x63c: v63c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x65e: MSTORE v63b, v63c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x65f: v65f(0x20) = CONST 
    0x661: v661(0x4) = CONST 
    0x664: v664 = ADD v63b, v661(0x4)
    0x665: MSTORE v664, v65f(0x20)
    0x666: v666(0x3d) = CONST 
    0x668: v668(0x24) = CONST 
    0x66b: v66b = ADD v63b, v668(0x24)
    0x66c: MSTORE v66b, v666(0x3d)
    0x66d: v66d(0x546f6f2066617374207061796f757420726571756573742e205468652074696d) = CONST 
    0x68e: v68e(0x44) = CONST 
    0x691: v691 = ADD v63b, v68e(0x44)
    0x692: MSTORE v691, v66d(0x546f6f2066617374207061796f757420726571756573742e205468652074696d)
    0x693: v693(0x65206f66207061796d656e7420686173206e6f742079657420636f6d65000000) = CONST 
    0x6b4: v6b4(0x64) = CONST 
    0x6b7: v6b7 = ADD v63b, v6b4(0x64)
    0x6b8: MSTORE v6b7, v693(0x65206f66207061796d656e7420686173206e6f742079657420636f6d65000000)
    0x6ba: v6ba = MLOAD v638(0x40)
    0x6be: v6be = SUB v63b, v6ba
    0x6bf: v6bf(0x84) = CONST 
    0x6c1: v6c1 = ADD v6bf(0x84), v6be
    0x6c3: REVERT v6ba, v6c1

    Begin block 0x6c4
    prev=[0x630], succ=[0x6cc]
    =================================
    0x6c5: v6c5(0x6cc) = CONST 
    0x6c8: v6c8(0x47a) = CONST 
    0x6cb: v6cb_0 = CALLPRIVATE v6c8(0x47a), v6c5(0x6cc)

    Begin block 0x6cc
    prev=[0x6c4], succ=[0x703, 0x70c]
    =================================
    0x6cd: v6cd = CALLER 
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0x1) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: MSTORE v6d5(0x20), v6d3(0x1)
    0x6d8: v6d8(0x40) = CONST 
    0x6dc: v6dc = SHA3 v6ce(0x0), v6d8(0x40)
    0x6dd: v6dd = TIMESTAMP 
    0x6df: SSTORE v6dc, v6dd
    0x6e0: v6e0 = MLOAD v6d8(0x40)
    0x6e7: v6e7 = ISZERO v6cb_0
    0x6e8: v6e8(0x8fc) = CONST 
    0x6eb: v6eb = MUL v6e8(0x8fc), v6e7
    0x6f6: v6f6 = CALL v6eb, v6cd, v6cb_0, v6e0, v6ce(0x0), v6e0, v6ce(0x0)
    0x6fc: v6fc = ISZERO v6f6
    0x6fe: v6fe = ISZERO v6fc
    0x6ff: v6ff(0x70c) = CONST 
    0x702: JUMPI v6ff(0x70c), v6fe

    Begin block 0x703
    prev=[0x6cc], succ=[]
    =================================
    0x703: v703 = RETURNDATASIZE 
    0x704: v704(0x0) = CONST 
    0x707: RETURNDATACOPY v704(0x0), v704(0x0), v703
    0x708: v708 = RETURNDATASIZE 
    0x709: v709(0x0) = CONST 
    0x70b: REVERT v709(0x0), v708

    Begin block 0x70c
    prev=[0x6cc], succ=[]
    =================================
    0x70e: v70e(0x9) = CONST 
    0x711: v711 = SLOAD v70e(0x9)
    0x713: v713 = ADD v6cb_0, v711
    0x715: SSTORE v70e(0x9), v713
    0x716: v716 = TIMESTAMP 
    0x717: v717(0xb) = CONST 
    0x719: SSTORE v717(0xb), v716
    0x71a: v71a(0x40) = CONST 
    0x71d: v71d = MLOAD v71a(0x40)
    0x720: MSTORE v71d, v6cb_0
    0x722: v722 = MLOAD v71a(0x40)
    0x723: v723 = CALLER 
    0x725: v725(0x38b3cd63b7181dfb8515c2b900548258df82fee21db5246ce3818c0efdf51685) = CONST 
    0x74a: v74a = SUB v71d, v722
    0x74b: v74b(0x20) = CONST 
    0x74d: v74d = ADD v74b(0x20), v74a
    0x74f: LOG2 v722, v74d, v725(0x38b3cd63b7181dfb8515c2b900548258df82fee21db5246ce3818c0efdf51685), v723
    0x751: RETURNPRIVATE v591arg0

}

function 0x752(v752arg0, v752arg1, v752arg2) private {
    Begin block 0x752
    prev=[], succ=[0x75f, 0x76e]
    =================================
    0x753: v753(0x0) = CONST 
    0x757: v757 = MUL v752arg0, v752arg1
    0x759: v759 = ISZERO v752arg1
    0x75b: v75b(0x76e) = CONST 
    0x75e: JUMPI v75b(0x76e), v759

    Begin block 0x75f
    prev=[0x752], succ=[0x76a, 0x76b]
    =================================
    0x764: v764 = ISZERO v752arg1
    0x765: v765 = ISZERO v764
    0x766: v766(0x76b) = CONST 
    0x769: JUMPI v766(0x76b), v765

    Begin block 0x76a
    prev=[0x75f], succ=[]
    =================================
    0x76a: THROW 

    Begin block 0x76b
    prev=[0x75f], succ=[0x76e]
    =================================
    0x76c: v76c = DIV v757, v752arg1
    0x76d: v76d = EQ v76c, v752arg0
    0x69b4: v69b4(0x76e) = CONST 
    0x69d4: JUMP v69b4(0x76e)

    Begin block 0x76e
    prev=[0x752, 0x76b], succ=[0x775, 0xd720]
    =================================
    0x76e_0x0: v76e_0 = PHI v759, v76d
    0x76f: v76f = ISZERO v76e_0
    0x770: v770 = ISZERO v76f
    0x771: v771(0xd720) = CONST 
    0x774: JUMPI v771(0xd720), v770

    Begin block 0x775
    prev=[0x76e], succ=[]
    =================================
    0x775: THROW 

    Begin block 0xd720
    prev=[0x76e], succ=[]
    =================================
    0xd726: RETURNPRIVATE v752arg2, v757

}

function 0x776(v776arg0, v776arg1, v776arg2) private {
    Begin block 0x776
    prev=[], succ=[0x783, 0x784]
    =================================
    0x777: v777(0x0) = CONST 
    0x77d: v77d = ISZERO v776arg0
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x784) = CONST 
    0x782: JUMPI v77f(0x784), v77e

    Begin block 0x783
    prev=[0x776], succ=[]
    =================================
    0x783: THROW 

    Begin block 0x784
    prev=[0x776], succ=[]
    =================================
    0x785: v785 = DIV v776arg1, v776arg0
    0x78c: RETURNPRIVATE v776arg2, v785

}

function fallback()() public {
    Begin block 0x98
    prev=[], succ=[0xb2, 0xb6]
    =================================
    0x99: v99 = CALLER 
    0x9a: v9a(0x0) = CONST 
    0x9e: MSTORE v9a(0x0), v99
    0x9f: v9f(0x20) = CONST 
    0xa3: MSTORE v9f(0x20), v9a(0x0)
    0xa4: va4(0x40) = CONST 
    0xa7: va7 = SHA3 v9a(0x0), va4(0x40)
    0xa8: va8 = SLOAD va7
    0xa9: va9 = CALLVALUE 
    0xab: vab = ADD va8, va9
    0xac: vac = LT vab, va8
    0xad: vad = ISZERO vac
    0xae: vae(0xb6) = CONST 
    0xb1: JUMPI vae(0xb6), vad

    Begin block 0xb2
    prev=[0x98], succ=[]
    =================================
    0xb2: vb2(0x0) = CONST 
    0xb5: REVERT vb2(0x0), vb2(0x0)

    Begin block 0xb6
    prev=[0x98], succ=[0xbe]
    =================================
    0xb7: vb7(0xbe) = CONST 
    0xba: vba(0x1d5) = CONST 
    0xbd: CALLPRIVATE vba(0x1d5), vb7(0xbe)

    Begin block 0xbe
    prev=[0xb6], succ=[]
    =================================
    0xbf: STOP 

}

function allPercents()() public {
    Begin block 0xc0
    prev=[], succ=[0xc8, 0xcc]
    =================================
    0xc1: vc1 = CALLVALUE 
    0xc3: vc3 = ISZERO vc1
    0xc4: vc4(0xcc) = CONST 
    0xc7: JUMPI vc4(0xcc), vc3

    Begin block 0xc8
    prev=[0xc0], succ=[]
    =================================
    0xc8: vc8(0x0) = CONST 
    0xcb: REVERT vc8(0x0), vc8(0x0)

    Begin block 0xcc
    prev=[0xc0], succ=[0x306]
    =================================
    0xce: vce(0xd3c8) = CONST 
    0xd1: vd1(0x306) = CONST 
    0xd4: JUMP vd1(0x306)

    Begin block 0x306
    prev=[0xcc], succ=[0xd3c8]
    =================================
    0x307: v307(0x9) = CONST 
    0x309: v309 = SLOAD v307(0x9)
    0x30b: JUMP vce(0xd3c8)

    Begin block 0xd3c8
    prev=[0x306], succ=[]
    =================================
    0xd3c9: vd3c9(0x40) = CONST 
    0xd3cc: vd3cc = MLOAD vd3c9(0x40)
    0xd3cf: MSTORE vd3cc, v309
    0xd3d0: vd3d0 = MLOAD vd3c9(0x40)
    0xd3d4: vd3d4 = SUB vd3cc, vd3d0
    0xd3d5: vd3d5(0x20) = CONST 
    0xd3d7: vd3d7 = ADD vd3d5(0x20), vd3d4
    0xd3d9: RETURN vd3d0, vd3d7

}

function balances(address)() public {
    Begin block 0xe7
    prev=[], succ=[0xef, 0xf3]
    =================================
    0xe8: ve8 = CALLVALUE 
    0xea: vea = ISZERO ve8
    0xeb: veb(0xf3) = CONST 
    0xee: JUMPI veb(0xf3), vea

    Begin block 0xef
    prev=[0xe7], succ=[]
    =================================
    0xef: vef(0x0) = CONST 
    0xf2: REVERT vef(0x0), vef(0x0)

    Begin block 0xf3
    prev=[0xe7], succ=[0x30c]
    =================================
    0xf5: vf5(0xd3f9) = CONST 
    0xf8: vf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d: v10d(0x4) = CONST 
    0x10f: v10f = CALLDATALOAD v10d(0x4)
    0x110: v110 = AND v10f, vf8(0xffffffffffffffffffffffffffffffffffffffff)
    0x111: v111(0x30c) = CONST 
    0x114: JUMP v111(0x30c)

    Begin block 0x30c
    prev=[0xf3], succ=[0xd3f9]
    =================================
    0x30d: v30d(0x0) = CONST 
    0x30f: v30f(0x20) = CONST 
    0x313: MSTORE v30f(0x20), v30d(0x0)
    0x316: MSTORE v30d(0x0), v110
    0x317: v317(0x40) = CONST 
    0x31a: v31a = SHA3 v30d(0x0), v317(0x40)
    0x31b: v31b = SLOAD v31a
    0x31d: JUMP vf5(0xd3f9)

    Begin block 0xd3f9
    prev=[0x30c], succ=[]
    =================================
    0xd3fa: vd3fa(0x40) = CONST 
    0xd3fd: vd3fd = MLOAD vd3fa(0x40)
    0xd400: MSTORE vd3fd, v31b
    0xd401: vd401 = MLOAD vd3fa(0x40)
    0xd405: vd405 = SUB vd3fd, vd401
    0xd406: vd406(0x20) = CONST 
    0xd408: vd408 = ADD vd406(0x20), vd405
    0xd40a: RETURN vd401, vd408

}

