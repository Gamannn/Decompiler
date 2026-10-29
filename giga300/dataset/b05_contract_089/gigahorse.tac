// ---- Gigahorse recovered facts ----
// Contract: b05_contract_089
// Public functions (17):
//   arbitration_bounties(bytes32)  [0xa20dd43b]
//   callWithdraw()  [0xdad901be]
//   fallback()  [0x00000000]
//   getDisputeFee(bytes32)  [0xa22352e2]
//   metadata()  [0x392f37e9]
//   owner()  [0x8da5cb5b]
//   realitio()  [0xbc8802a2]
//   realitycheck()  [0xc2a48e2]
//   requestArbitration(bytes32,uint256)  [0xa829c3d1]
//   setCustomDisputeFee(bytes32,uint256)  [0x4381a07b]
//   setDisputeFee(uint256)  [0x17299c04]
//   setMetaData(string)  [0xd821f81a]
//   setQuestionFee(uint256)  [0x4df6ca2a]
//   setRealitio(address)  [0x79ca21a2]
//   submitAnswerByArbitrator(bytes32,bytes32,address)  [0xfe92049d]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(address)  [0x51cff8d9]
// Storage (6 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: string   [from StorageOffset_Type]
// Access-guarded functions (5):
//   setCustomDisputeFee(bytes32,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setDisputeFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setQuestionFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setRealitio(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2f60c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1ac0c: v1ac0c(0x2f60c) = CONST 
    0x1ac2c: JUMPI v1ac0c(0x2f60c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x2560c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xc2a48e2) = CONST 
    0x3b: v3b = EQ v34, v35(0xc2a48e2)
    0x1b60c: v1b60c(0x2560c) = CONST 
    0x1b62c: JUMPI v1b60c(0x2560c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x2600c]
    =================================
    0x41: v41(0x17299c04) = CONST 
    0x46: v46 = EQ v41(0x17299c04), v34
    0x1c00c: v1c00c(0x2600c) = CONST 
    0x1c02c: JUMPI v1c00c(0x2600c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x26a0c]
    =================================
    0x4c: v4c(0x392f37e9) = CONST 
    0x51: v51 = EQ v4c(0x392f37e9), v34
    0x1ca0c: v1ca0c(0x26a0c) = CONST 
    0x1ca2c: JUMPI v1ca0c(0x26a0c), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x2740c]
    =================================
    0x57: v57(0x4381a07b) = CONST 
    0x5c: v5c = EQ v57(0x4381a07b), v34
    0x1d40c: v1d40c(0x2740c) = CONST 
    0x1d42c: JUMPI v1d40c(0x2740c), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x27e0c]
    =================================
    0x62: v62(0x4df6ca2a) = CONST 
    0x67: v67 = EQ v62(0x4df6ca2a), v34
    0x1de0c: v1de0c(0x27e0c) = CONST 
    0x1de2c: JUMPI v1de0c(0x27e0c), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x2880c]
    =================================
    0x6d: v6d(0x51cff8d9) = CONST 
    0x72: v72 = EQ v6d(0x51cff8d9), v34
    0x1e80c: v1e80c(0x2880c) = CONST 
    0x1e82c: JUMPI v1e80c(0x2880c), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x2920c]
    =================================
    0x78: v78(0x79ca21a2) = CONST 
    0x7d: v7d = EQ v78(0x79ca21a2), v34
    0x1f20c: v1f20c(0x2920c) = CONST 
    0x1f22c: JUMPI v1f20c(0x2920c), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x29c0c]
    =================================
    0x83: v83(0x8da5cb5b) = CONST 
    0x88: v88 = EQ v83(0x8da5cb5b), v34
    0x1fc0c: v1fc0c(0x29c0c) = CONST 
    0x1fc2c: JUMPI v1fc0c(0x29c0c), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x2a60c]
    =================================
    0x8e: v8e(0xa20dd43b) = CONST 
    0x93: v93 = EQ v8e(0xa20dd43b), v34
    0x2060c: v2060c(0x2a60c) = CONST 
    0x2062c: JUMPI v2060c(0x2a60c), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x2b00c]
    =================================
    0x99: v99(0xa22352e2) = CONST 
    0x9e: v9e = EQ v99(0xa22352e2), v34
    0x2100c: v2100c(0x2b00c) = CONST 
    0x2102c: JUMPI v2100c(0x2b00c), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x2ba0c]
    =================================
    0xa4: va4(0xa829c3d1) = CONST 
    0xa9: va9 = EQ va4(0xa829c3d1), v34
    0x21a0c: v21a0c(0x2ba0c) = CONST 
    0x21a2c: JUMPI v21a0c(0x2ba0c), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x2c40c]
    =================================
    0xaf: vaf(0xbc8802a2) = CONST 
    0xb4: vb4 = EQ vaf(0xbc8802a2), v34
    0x2240c: v2240c(0x2c40c) = CONST 
    0x2242c: JUMPI v2240c(0x2c40c), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x2ce0c]
    =================================
    0xba: vba(0xd821f81a) = CONST 
    0xbf: vbf = EQ vba(0xd821f81a), v34
    0x22e0c: v22e0c(0x2ce0c) = CONST 
    0x22e2c: JUMPI v22e0c(0x2ce0c), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x2d80c]
    =================================
    0xc5: vc5(0xdad901be) = CONST 
    0xca: vca = EQ vc5(0xdad901be), v34
    0x2380c: v2380c(0x2d80c) = CONST 
    0x2382c: JUMPI v2380c(0x2d80c), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x2e20c]
    =================================
    0xd0: vd0(0xf2fde38b) = CONST 
    0xd5: vd5 = EQ vd0(0xf2fde38b), v34
    0x2420c: v2420c(0x2e20c) = CONST 
    0x2422c: JUMPI v2420c(0x2e20c), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x2ec0c]
    =================================
    0xdb: vdb(0xfe92049d) = CONST 
    0xe0: ve0 = EQ vdb(0xfe92049d), v34
    0x24c0c: v24c0c(0x2ec0c) = CONST 
    0x24c2c: JUMPI v24c0c(0x2ec0c), ve0

    Begin block 0xe5
    prev=[0xda], succ=[]
    =================================
    0xe6: STOP 

    Begin block 0x2ec0c
    prev=[0xda], succ=[]
    =================================
    0x2ec2c: v2ec2c(0x34c) = CONST 
    0x2ec4c: CALLPRIVATE v2ec2c(0x34c)

    Begin block 0x2e20c
    prev=[0xcf], succ=[]
    =================================
    0x2e22c: v2e22c(0x32b) = CONST 
    0x2e24c: CALLPRIVATE v2e22c(0x32b)

    Begin block 0x2d80c
    prev=[0xc4], succ=[]
    =================================
    0x2d82c: v2d82c(0x316) = CONST 
    0x2d84c: CALLPRIVATE v2d82c(0x316)

    Begin block 0x2ce0c
    prev=[0xb9], succ=[]
    =================================
    0x2ce2c: v2ce2c(0x2bd) = CONST 
    0x2ce4c: CALLPRIVATE v2ce2c(0x2bd)

    Begin block 0x2c40c
    prev=[0xae], succ=[]
    =================================
    0x2c42c: v2c42c(0x2a8) = CONST 
    0x2c44c: CALLPRIVATE v2c42c(0x2a8)

    Begin block 0x2ba0c
    prev=[0xa3], succ=[]
    =================================
    0x2ba2c: v2ba2c(0x286) = CONST 
    0x2ba4c: CALLPRIVATE v2ba2c(0x286)

    Begin block 0x2b00c
    prev=[0x98], succ=[]
    =================================
    0x2b02c: v2b02c(0x26e) = CONST 
    0x2b04c: CALLPRIVATE v2b02c(0x26e)

    Begin block 0x2a60c
    prev=[0x8d], succ=[]
    =================================
    0x2a62c: v2a62c(0x244) = CONST 
    0x2a64c: CALLPRIVATE v2a62c(0x244)

    Begin block 0x29c0c
    prev=[0x82], succ=[]
    =================================
    0x29c2c: v29c2c(0x22f) = CONST 
    0x29c4c: CALLPRIVATE v29c2c(0x22f)

    Begin block 0x2920c
    prev=[0x77], succ=[]
    =================================
    0x2922c: v2922c(0x20e) = CONST 
    0x2924c: CALLPRIVATE v2922c(0x20e)

    Begin block 0x2880c
    prev=[0x6c], succ=[]
    =================================
    0x2882c: v2882c(0x1ed) = CONST 
    0x2884c: CALLPRIVATE v2882c(0x1ed)

    Begin block 0x27e0c
    prev=[0x61], succ=[]
    =================================
    0x27e2c: v27e2c(0x1d5) = CONST 
    0x27e4c: CALLPRIVATE v27e2c(0x1d5)

    Begin block 0x2740c
    prev=[0x56], succ=[]
    =================================
    0x2742c: v2742c(0x1ba) = CONST 
    0x2744c: CALLPRIVATE v2742c(0x1ba)

    Begin block 0x26a0c
    prev=[0x4b], succ=[]
    =================================
    0x26a2c: v26a2c(0x130) = CONST 
    0x26a4c: CALLPRIVATE v26a2c(0x130)

    Begin block 0x2600c
    prev=[0x40], succ=[]
    =================================
    0x2602c: v2602c(0x118) = CONST 
    0x2604c: CALLPRIVATE v2602c(0x118)

    Begin block 0x2560c
    prev=[0xd], succ=[]
    =================================
    0x2562c: v2562c(0xe7) = CONST 
    0x2564c: CALLPRIVATE v2562c(0xe7)

    Begin block 0x2f60c
    prev=[0x0], succ=[]
    =================================
    0x2f62c: v2f62c(0xd1dc) = CONST 
    0x2f64c: CALLPRIVATE v2f62c(0xd1dc)

}

function setDisputeFee(uint256)() public {
    Begin block 0x118
    prev=[], succ=[0x120, 0x124]
    =================================
    0x119: v119 = CALLVALUE 
    0x11b: v11b = ISZERO v119
    0x11c: v11c(0x124) = CONST 
    0x11f: JUMPI v11c(0x124), v11b

    Begin block 0x120
    prev=[0x118], succ=[]
    =================================
    0x120: v120(0x0) = CONST 
    0x123: REVERT v120(0x0), v120(0x0)

    Begin block 0x124
    prev=[0x118], succ=[0x383]
    =================================
    0x126: v126(0xd238) = CONST 
    0x129: v129(0x4) = CONST 
    0x12b: v12b = CALLDATALOAD v129(0x4)
    0x12c: v12c(0x383) = CONST 
    0x12f: JUMP v12c(0x383)

    Begin block 0x383
    prev=[0x124], succ=[0x396, 0x39a]
    =================================
    0x384: v384(0x0) = CONST 
    0x386: v386 = SLOAD v384(0x0)
    0x387: v387(0x1) = CONST 
    0x389: v389(0xa0) = CONST 
    0x38b: v38b(0x2) = CONST 
    0x38d: v38d(0x10000000000000000000000000000000000000000) = EXP v38b(0x2), v389(0xa0)
    0x38e: v38e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38d(0x10000000000000000000000000000000000000000), v387(0x1)
    0x38f: v38f = AND v38e(0xffffffffffffffffffffffffffffffffffffffff), v386
    0x390: v390 = CALLER 
    0x391: v391 = EQ v390, v38f
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x383], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x383], succ=[0xd238]
    =================================
    0x39b: v39b(0x3) = CONST 
    0x39f: SSTORE v39b(0x3), v12b
    0x3a0: v3a0(0x40) = CONST 
    0x3a3: v3a3 = MLOAD v3a0(0x40)
    0x3a6: MSTORE v3a3, v12b
    0x3a8: v3a8 = MLOAD v3a0(0x40)
    0x3a9: v3a9(0xbc1292d8ca346c1397b1176ce2935afd34c4365fece415b14e3a9242eae388f5) = CONST 
    0x3cd: v3cd = SUB v3a3, v3a8
    0x3ce: v3ce(0x20) = CONST 
    0x3d0: v3d0 = ADD v3ce(0x20), v3cd
    0x3d2: LOG1 v3a8, v3d0, v3a9(0xbc1292d8ca346c1397b1176ce2935afd34c4365fece415b14e3a9242eae388f5)
    0x3d4: JUMP v126(0xd238)

    Begin block 0xd238
    prev=[0x39a], succ=[]
    =================================
    0xd239: STOP 

}

function metadata()() public {
    Begin block 0x130
    prev=[], succ=[0x138, 0x13c]
    =================================
    0x131: v131 = CALLVALUE 
    0x133: v133 = ISZERO v131
    0x134: v134(0x13c) = CONST 
    0x137: JUMPI v134(0x13c), v133

    Begin block 0x138
    prev=[0x130], succ=[]
    =================================
    0x138: v138(0x0) = CONST 
    0x13b: REVERT v138(0x0), v138(0x0)

    Begin block 0x13c
    prev=[0x130], succ=[0x145]
    =================================
    0x13e: v13e(0x145) = CONST 
    0x141: v141(0x3d5) = CONST 
    0x144: v144_0, v144_1 = CALLPRIVATE v141(0x3d5), v13e(0x145)

    Begin block 0x145
    prev=[0x13c], succ=[0x167]
    =================================
    0x146: v146(0x40) = CONST 
    0x149: v149 = MLOAD v146(0x40)
    0x14a: v14a(0x20) = CONST 
    0x14e: MSTORE v149, v14a(0x20)
    0x150: v150 = MLOAD v144_0
    0x153: v153 = ADD v149, v14a(0x20)
    0x154: MSTORE v153, v150
    0x156: v156 = MLOAD v144_0
    0x15d: v15d = ADD v149, v146(0x40)
    0x160: v160 = ADD v144_0, v14a(0x20)
    0x165: v165(0x0) = CONST 
    0x18be: v18be(0x167) = CONST 
    0x18de: JUMP v18be(0x167)

    Begin block 0x167
    prev=[0x145, 0x170], succ=[0x170, 0x17f]
    =================================
    0x167_0x0: v167_0 = PHI v165(0x0), v17a
    0x16a: v16a = LT v167_0, v156
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x17f) = CONST 
    0x16f: JUMPI v16c(0x17f), v16b

    Begin block 0x170
    prev=[0x167], succ=[0x167]
    =================================
    0x170_0x0: v170_0 = PHI v165(0x0), v17a
    0x172: v172 = ADD v170_0, v160
    0x173: v173 = MLOAD v172
    0x176: v176 = ADD v170_0, v15d
    0x177: MSTORE v176, v173
    0x178: v178(0x20) = CONST 
    0x17a: v17a = ADD v178(0x20), v170_0
    0x17b: v17b(0x167) = CONST 
    0x17e: JUMP v17b(0x167)

    Begin block 0x17f
    prev=[0x167], succ=[0x193, 0x1ac]
    =================================
    0x188: v188 = ADD v156, v15d
    0x18a: v18a(0x1f) = CONST 
    0x18c: v18c = AND v18a(0x1f), v156
    0x18e: v18e = ISZERO v18c
    0x18f: v18f(0x1ac) = CONST 
    0x192: JUMPI v18f(0x1ac), v18e

    Begin block 0x193
    prev=[0x17f], succ=[0x1ac]
    =================================
    0x195: v195 = SUB v188, v18c
    0x197: v197 = MLOAD v195
    0x198: v198(0x1) = CONST 
    0x19b: v19b(0x20) = CONST 
    0x19d: v19d = SUB v19b(0x20), v18c
    0x19e: v19e(0x100) = CONST 
    0x1a1: v1a1 = EXP v19e(0x100), v19d
    0x1a2: v1a2 = SUB v1a1, v198(0x1)
    0x1a3: v1a3 = NOT v1a2
    0x1a4: v1a4 = AND v1a3, v197
    0x1a6: MSTORE v195, v1a4
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9 = ADD v1a7(0x20), v195
    0x22be: v22be(0x1ac) = CONST 
    0x22de: JUMP v22be(0x1ac)

    Begin block 0x1ac
    prev=[0x17f, 0x193], succ=[]
    =================================
    0x1ac_0x1: v1ac_1 = PHI v188, v1a9
    0x1b2: v1b2(0x40) = CONST 
    0x1b4: v1b4 = MLOAD v1b2(0x40)
    0x1b7: v1b7 = SUB v1ac_1, v1b4
    0x1b9: RETURN v1b4, v1b7

}

function setCustomDisputeFee(bytes32,uint256)() public {
    Begin block 0x1ba
    prev=[], succ=[0x1c2, 0x1c6]
    =================================
    0x1bb: v1bb = CALLVALUE 
    0x1bd: v1bd = ISZERO v1bb
    0x1be: v1be(0x1c6) = CONST 
    0x1c1: JUMPI v1be(0x1c6), v1bd

    Begin block 0x1c2
    prev=[0x1ba], succ=[]
    =================================
    0x1c2: v1c2(0x0) = CONST 
    0x1c5: REVERT v1c2(0x0), v1c2(0x0)

    Begin block 0x1c6
    prev=[0x1ba], succ=[0x463]
    =================================
    0x1c8: v1c8(0xd259) = CONST 
    0x1cb: v1cb(0x4) = CONST 
    0x1cd: v1cd = CALLDATALOAD v1cb(0x4)
    0x1ce: v1ce(0x24) = CONST 
    0x1d0: v1d0 = CALLDATALOAD v1ce(0x24)
    0x1d1: v1d1(0x463) = CONST 
    0x1d4: JUMP v1d1(0x463)

    Begin block 0x463
    prev=[0x1c6], succ=[0x476, 0x47a]
    =================================
    0x464: v464(0x0) = CONST 
    0x466: v466 = SLOAD v464(0x0)
    0x467: v467(0x1) = CONST 
    0x469: v469(0xa0) = CONST 
    0x46b: v46b(0x2) = CONST 
    0x46d: v46d(0x10000000000000000000000000000000000000000) = EXP v46b(0x2), v469(0xa0)
    0x46e: v46e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46d(0x10000000000000000000000000000000000000000), v467(0x1)
    0x46f: v46f = AND v46e(0xffffffffffffffffffffffffffffffffffffffff), v466
    0x470: v470 = CALLER 
    0x471: v471 = EQ v470, v46f
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x463], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x463], succ=[0xd259]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47f: MSTORE v47b(0x0), v1cd
    0x480: v480(0x4) = CONST 
    0x482: v482(0x20) = CONST 
    0x486: MSTORE v482(0x20), v480(0x4)
    0x487: v487(0x40) = CONST 
    0x48c: v48c = SHA3 v47b(0x0), v487(0x40)
    0x48f: SSTORE v48c, v1d0
    0x491: v491 = MLOAD v487(0x40)
    0x494: MSTORE v491, v1d0
    0x496: v496 = MLOAD v487(0x40)
    0x499: v499(0xe4887440991624b147d2129ab0befa8c1df4cff87b22513c8eea7cb16ed2aaf2) = CONST 
    0x4be: v4be = SUB v491, v496
    0x4bf: v4bf = ADD v4be, v482(0x20)
    0x4c1: LOG2 v496, v4bf, v499(0xe4887440991624b147d2129ab0befa8c1df4cff87b22513c8eea7cb16ed2aaf2), v1cd
    0x4c4: JUMP v1c8(0xd259)

    Begin block 0xd259
    prev=[0x47a], succ=[]
    =================================
    0xd25a: STOP 

}

function setQuestionFee(uint256)() public {
    Begin block 0x1d5
    prev=[], succ=[0x1dd, 0x1e1]
    =================================
    0x1d6: v1d6 = CALLVALUE 
    0x1d8: v1d8 = ISZERO v1d6
    0x1d9: v1d9(0x1e1) = CONST 
    0x1dc: JUMPI v1d9(0x1e1), v1d8

    Begin block 0x1dd
    prev=[0x1d5], succ=[]
    =================================
    0x1dd: v1dd(0x0) = CONST 
    0x1e0: REVERT v1dd(0x0), v1dd(0x0)

    Begin block 0x1e1
    prev=[0x1d5], succ=[0x4c5]
    =================================
    0x1e3: v1e3(0xd27a) = CONST 
    0x1e6: v1e6(0x4) = CONST 
    0x1e8: v1e8 = CALLDATALOAD v1e6(0x4)
    0x1e9: v1e9(0x4c5) = CONST 
    0x1ec: JUMP v1e9(0x4c5)

    Begin block 0x4c5
    prev=[0x1e1], succ=[0x4d8, 0x4dc]
    =================================
    0x4c6: v4c6(0x0) = CONST 
    0x4c8: v4c8 = SLOAD v4c6(0x0)
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb(0xa0) = CONST 
    0x4cd: v4cd(0x2) = CONST 
    0x4cf: v4cf(0x10000000000000000000000000000000000000000) = EXP v4cd(0x2), v4cb(0xa0)
    0x4d0: v4d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4cf(0x10000000000000000000000000000000000000000), v4c9(0x1)
    0x4d1: v4d1 = AND v4d0(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x4d2: v4d2 = CALLER 
    0x4d3: v4d3 = EQ v4d2, v4d1
    0x4d4: v4d4(0x4dc) = CONST 
    0x4d7: JUMPI v4d4(0x4dc), v4d3

    Begin block 0x4d8
    prev=[0x4c5], succ=[]
    =================================
    0x4d8: v4d8(0x0) = CONST 
    0x4db: REVERT v4d8(0x0), v4d8(0x0)

    Begin block 0x4dc
    prev=[0x4c5], succ=[0x53e, 0x542]
    =================================
    0x4dd: v4dd(0x1) = CONST 
    0x4df: v4df = SLOAD v4dd(0x1)
    0x4e0: v4e0(0x40) = CONST 
    0x4e3: v4e3 = MLOAD v4e0(0x40)
    0x4e4: v4e4(0x4df6ca2a00000000000000000000000000000000000000000000000000000000) = CONST 
    0x506: MSTORE v4e3, v4e4(0x4df6ca2a00000000000000000000000000000000000000000000000000000000)
    0x507: v507(0x4) = CONST 
    0x50a: v50a = ADD v4e3, v507(0x4)
    0x50d: MSTORE v50a, v1e8
    0x50f: v50f = MLOAD v4e0(0x40)
    0x510: v510(0x1) = CONST 
    0x512: v512(0xa0) = CONST 
    0x514: v514(0x2) = CONST 
    0x516: v516(0x10000000000000000000000000000000000000000) = EXP v514(0x2), v512(0xa0)
    0x517: v517(0xffffffffffffffffffffffffffffffffffffffff) = SUB v516(0x10000000000000000000000000000000000000000), v510(0x1)
    0x51a: v51a = AND v4df, v517(0xffffffffffffffffffffffffffffffffffffffff)
    0x51c: v51c(0x4df6ca2a) = CONST 
    0x522: v522(0x24) = CONST 
    0x526: v526 = ADD v4e3, v522(0x24)
    0x528: v528(0x0) = CONST 
    0x530: v530 = SUB v4e3, v50f
    0x531: v531 = ADD v530, v522(0x24)
    0x536: v536 = EXTCODESIZE v51a
    0x537: v537 = ISZERO v536
    0x539: v539 = ISZERO v537
    0x53a: v53a(0x542) = CONST 
    0x53d: JUMPI v53a(0x542), v539

    Begin block 0x53e
    prev=[0x4dc], succ=[]
    =================================
    0x53e: v53e(0x0) = CONST 
    0x541: REVERT v53e(0x0), v53e(0x0)

    Begin block 0x542
    prev=[0x4dc], succ=[0x54d, 0x556]
    =================================
    0x544: v544 = GAS 
    0x545: v545 = CALL v544, v51a, v528(0x0), v50f, v531, v50f, v528(0x0)
    0x546: v546 = ISZERO v545
    0x548: v548 = ISZERO v546
    0x549: v549(0x556) = CONST 
    0x54c: JUMPI v549(0x556), v548

    Begin block 0x54d
    prev=[0x542], succ=[]
    =================================
    0x54d: v54d = RETURNDATASIZE 
    0x54e: v54e(0x0) = CONST 
    0x551: RETURNDATACOPY v54e(0x0), v54e(0x0), v54d
    0x552: v552 = RETURNDATASIZE 
    0x553: v553(0x0) = CONST 
    0x555: REVERT v553(0x0), v552

    Begin block 0x556
    prev=[0x542], succ=[0xd27a]
    =================================
    0x559: v559(0x40) = CONST 
    0x55c: v55c = MLOAD v559(0x40)
    0x55f: MSTORE v55c, v1e8
    0x561: v561 = MLOAD v559(0x40)
    0x562: v562(0x173ec7037500587e8ac3402cac8426c5c2bac605eabd93f790422e621633d711) = CONST 
    0x588: v588 = SUB v55c, v561
    0x589: v589(0x20) = CONST 
    0x58b: v58b = ADD v589(0x20), v588
    0x58e: LOG1 v561, v58b, v562(0x173ec7037500587e8ac3402cac8426c5c2bac605eabd93f790422e621633d711)
    0x590: JUMP v1e3(0xd27a)

    Begin block 0xd27a
    prev=[0x556], succ=[]
    =================================
    0xd27b: STOP 

}

function withdraw(address)() public {
    Begin block 0x1ed
    prev=[], succ=[0x1f5, 0x1f9]
    =================================
    0x1ee: v1ee = CALLVALUE 
    0x1f0: v1f0 = ISZERO v1ee
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1ed], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1ed], succ=[0xd29b]
    =================================
    0x1fb: v1fb(0xd29b) = CONST 
    0x1fe: v1fe(0x1) = CONST 
    0x200: v200(0xa0) = CONST 
    0x202: v202(0x2) = CONST 
    0x204: v204(0x10000000000000000000000000000000000000000) = EXP v202(0x2), v200(0xa0)
    0x205: v205(0xffffffffffffffffffffffffffffffffffffffff) = SUB v204(0x10000000000000000000000000000000000000000), v1fe(0x1)
    0x206: v206(0x4) = CONST 
    0x208: v208 = CALLDATALOAD v206(0x4)
    0x209: v209 = AND v208, v205(0xffffffffffffffffffffffffffffffffffffffff)
    0x20a: v20a(0x591) = CONST 
    0x20d: CALLPRIVATE v20a(0x591), v209, v1fb(0xd29b)

    Begin block 0xd29b
    prev=[0x1f9], succ=[]
    =================================
    0xd29c: STOP 

}

function setRealitio(address)() public {
    Begin block 0x20e
    prev=[], succ=[0x216, 0x21a]
    =================================
    0x20f: v20f = CALLVALUE 
    0x211: v211 = ISZERO v20f
    0x212: v212(0x21a) = CONST 
    0x215: JUMPI v212(0x21a), v211

    Begin block 0x216
    prev=[0x20e], succ=[]
    =================================
    0x216: v216(0x0) = CONST 
    0x219: REVERT v216(0x0), v216(0x0)

    Begin block 0x21a
    prev=[0x20e], succ=[0x5e2]
    =================================
    0x21c: v21c(0xd2bc) = CONST 
    0x21f: v21f(0x1) = CONST 
    0x221: v221(0xa0) = CONST 
    0x223: v223(0x2) = CONST 
    0x225: v225(0x10000000000000000000000000000000000000000) = EXP v223(0x2), v221(0xa0)
    0x226: v226(0xffffffffffffffffffffffffffffffffffffffff) = SUB v225(0x10000000000000000000000000000000000000000), v21f(0x1)
    0x227: v227(0x4) = CONST 
    0x229: v229 = CALLDATALOAD v227(0x4)
    0x22a: v22a = AND v229, v226(0xffffffffffffffffffffffffffffffffffffffff)
    0x22b: v22b(0x5e2) = CONST 
    0x22e: JUMP v22b(0x5e2)

    Begin block 0x5e2
    prev=[0x21a], succ=[0x5f5, 0x5f9]
    =================================
    0x5e3: v5e3(0x0) = CONST 
    0x5e5: v5e5 = SLOAD v5e3(0x0)
    0x5e6: v5e6(0x1) = CONST 
    0x5e8: v5e8(0xa0) = CONST 
    0x5ea: v5ea(0x2) = CONST 
    0x5ec: v5ec(0x10000000000000000000000000000000000000000) = EXP v5ea(0x2), v5e8(0xa0)
    0x5ed: v5ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ec(0x10000000000000000000000000000000000000000), v5e6(0x1)
    0x5ee: v5ee = AND v5ed(0xffffffffffffffffffffffffffffffffffffffff), v5e5
    0x5ef: v5ef = CALLER 
    0x5f0: v5f0 = EQ v5ef, v5ee
    0x5f1: v5f1(0x5f9) = CONST 
    0x5f4: JUMPI v5f1(0x5f9), v5f0

    Begin block 0x5f5
    prev=[0x5e2], succ=[]
    =================================
    0x5f5: v5f5(0x0) = CONST 
    0x5f8: REVERT v5f5(0x0), v5f5(0x0)

    Begin block 0x5f9
    prev=[0x5e2], succ=[0xd2bc]
    =================================
    0x5fa: v5fa(0x1) = CONST 
    0x5fd: v5fd = SLOAD v5fa(0x1)
    0x5fe: v5fe(0x1) = CONST 
    0x600: v600(0xa0) = CONST 
    0x602: v602(0x2) = CONST 
    0x604: v604(0x10000000000000000000000000000000000000000) = EXP v602(0x2), v600(0xa0)
    0x605: v605(0xffffffffffffffffffffffffffffffffffffffff) = SUB v604(0x10000000000000000000000000000000000000000), v5fe(0x1)
    0x607: v607 = AND v22a, v605(0xffffffffffffffffffffffffffffffffffffffff)
    0x608: v608(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61d: v61d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v608(0xffffffffffffffffffffffffffffffffffffffff)
    0x620: v620 = AND v5fd, v61d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x622: v622 = OR v607, v620
    0x625: SSTORE v5fa(0x1), v622
    0x626: v626(0x40) = CONST 
    0x629: v629 = MLOAD v626(0x40)
    0x62c: MSTORE v629, v607
    0x62d: v62d = MLOAD v626(0x40)
    0x62e: v62e(0x568b4ce4fc4d09c939362effe33053025b93088cab521fc476f469966c7efdd5) = CONST 
    0x652: v652 = SUB v629, v62d
    0x653: v653(0x20) = CONST 
    0x655: v655 = ADD v653(0x20), v652
    0x657: LOG1 v62d, v655, v62e(0x568b4ce4fc4d09c939362effe33053025b93088cab521fc476f469966c7efdd5)
    0x659: JUMP v21c(0xd2bc)

    Begin block 0xd2bc
    prev=[0x5f9], succ=[]
    =================================
    0xd2bd: STOP 

}

function owner()() public {
    Begin block 0x22f
    prev=[], succ=[0x237, 0x23b]
    =================================
    0x230: v230 = CALLVALUE 
    0x232: v232 = ISZERO v230
    0x233: v233(0x23b) = CONST 
    0x236: JUMPI v233(0x23b), v232

    Begin block 0x237
    prev=[0x22f], succ=[]
    =================================
    0x237: v237(0x0) = CONST 
    0x23a: REVERT v237(0x0), v237(0x0)

    Begin block 0x23b
    prev=[0x22f], succ=[0x65a]
    =================================
    0x23d: v23d(0xd2dd) = CONST 
    0x240: v240(0x65a) = CONST 
    0x243: JUMP v240(0x65a)

    Begin block 0x65a
    prev=[0x23b], succ=[0xd2dd]
    =================================
    0x65b: v65b(0x0) = CONST 
    0x65d: v65d = SLOAD v65b(0x0)
    0x65e: v65e(0x1) = CONST 
    0x660: v660(0xa0) = CONST 
    0x662: v662(0x2) = CONST 
    0x664: v664(0x10000000000000000000000000000000000000000) = EXP v662(0x2), v660(0xa0)
    0x665: v665(0xffffffffffffffffffffffffffffffffffffffff) = SUB v664(0x10000000000000000000000000000000000000000), v65e(0x1)
    0x666: v666 = AND v665(0xffffffffffffffffffffffffffffffffffffffff), v65d
    0x668: JUMP v23d(0xd2dd)

    Begin block 0xd2dd
    prev=[0x65a], succ=[]
    =================================
    0xd2de: vd2de(0x40) = CONST 
    0xd2e1: vd2e1 = MLOAD vd2de(0x40)
    0xd2e2: vd2e2(0x1) = CONST 
    0xd2e4: vd2e4(0xa0) = CONST 
    0xd2e6: vd2e6(0x2) = CONST 
    0xd2e8: vd2e8(0x10000000000000000000000000000000000000000) = EXP vd2e6(0x2), vd2e4(0xa0)
    0xd2e9: vd2e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2e8(0x10000000000000000000000000000000000000000), vd2e2(0x1)
    0xd2ec: vd2ec = AND v666, vd2e9(0xffffffffffffffffffffffffffffffffffffffff)
    0xd2ee: MSTORE vd2e1, vd2ec
    0xd2ef: vd2ef = MLOAD vd2de(0x40)
    0xd2f3: vd2f3 = SUB vd2e1, vd2ef
    0xd2f4: vd2f4(0x20) = CONST 
    0xd2f6: vd2f6 = ADD vd2f4(0x20), vd2f3
    0xd2f8: RETURN vd2ef, vd2f6

}

function arbitration_bounties(bytes32)() public {
    Begin block 0x244
    prev=[], succ=[0x24c, 0x250]
    =================================
    0x245: v245 = CALLVALUE 
    0x247: v247 = ISZERO v245
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x244], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x244], succ=[0x669]
    =================================
    0x252: v252(0xd318) = CONST 
    0x255: v255(0x4) = CONST 
    0x257: v257 = CALLDATALOAD v255(0x4)
    0x258: v258(0x669) = CONST 
    0x25b: JUMP v258(0x669)

    Begin block 0x669
    prev=[0x250], succ=[0xd318]
    =================================
    0x66a: v66a(0x2) = CONST 
    0x66c: v66c(0x20) = CONST 
    0x66e: MSTORE v66c(0x20), v66a(0x2)
    0x66f: v66f(0x0) = CONST 
    0x673: MSTORE v66f(0x0), v257
    0x674: v674(0x40) = CONST 
    0x677: v677 = SHA3 v66f(0x0), v674(0x40)
    0x678: v678 = SLOAD v677
    0x67a: JUMP v252(0xd318)

    Begin block 0xd318
    prev=[0x669], succ=[]
    =================================
    0xd319: vd319(0x40) = CONST 
    0xd31c: vd31c = MLOAD vd319(0x40)
    0xd31f: MSTORE vd31c, v678
    0xd320: vd320 = MLOAD vd319(0x40)
    0xd324: vd324 = SUB vd31c, vd320
    0xd325: vd325(0x20) = CONST 
    0xd327: vd327 = ADD vd325(0x20), vd324
    0xd329: RETURN vd320, vd327

}

function getDisputeFee(bytes32)() public {
    Begin block 0x26e
    prev=[], succ=[0x276, 0x27a]
    =================================
    0x26f: v26f = CALLVALUE 
    0x271: v271 = ISZERO v26f
    0x272: v272(0x27a) = CONST 
    0x275: JUMPI v272(0x27a), v271

    Begin block 0x276
    prev=[0x26e], succ=[]
    =================================
    0x276: v276(0x0) = CONST 
    0x279: REVERT v276(0x0), v276(0x0)

    Begin block 0x27a
    prev=[0x26e], succ=[0xd349]
    =================================
    0x27c: v27c(0xd349) = CONST 
    0x27f: v27f(0x4) = CONST 
    0x281: v281 = CALLDATALOAD v27f(0x4)
    0x282: v282(0x67b) = CONST 
    0x285: v285_0 = CALLPRIVATE v282(0x67b), v281, v27c(0xd349)

    Begin block 0xd349
    prev=[0x27a], succ=[]
    =================================
    0xd34a: vd34a(0x40) = CONST 
    0xd34d: vd34d = MLOAD vd34a(0x40)
    0xd350: MSTORE vd34d, v285_0
    0xd351: vd351 = MLOAD vd34a(0x40)
    0xd355: vd355 = SUB vd34d, vd351
    0xd356: vd356(0x20) = CONST 
    0xd358: vd358 = ADD vd356(0x20), vd355
    0xd35a: RETURN vd351, vd358

}

function requestArbitration(bytes32,uint256)() public {
    Begin block 0x286
    prev=[], succ=[0x294]
    =================================
    0x287: v287(0x294) = CONST 
    0x28a: v28a(0x4) = CONST 
    0x28c: v28c = CALLDATALOAD v28a(0x4)
    0x28d: v28d(0x24) = CONST 
    0x28f: v28f = CALLDATALOAD v28d(0x24)
    0x290: v290(0x6ae) = CONST 
    0x293: v293_0 = CALLPRIVATE v290(0x6ae), v28f, v28c, v287(0x294)

    Begin block 0x294
    prev=[0x286], succ=[]
    =================================
    0x295: v295(0x40) = CONST 
    0x298: v298 = MLOAD v295(0x40)
    0x29a: v29a = ISZERO v293_0
    0x29b: v29b = ISZERO v29a
    0x29d: MSTORE v298, v29b
    0x29e: v29e = MLOAD v295(0x40)
    0x2a2: v2a2 = SUB v298, v29e
    0x2a3: v2a3(0x20) = CONST 
    0x2a5: v2a5 = ADD v2a3(0x20), v2a2
    0x2a7: RETURN v29e, v2a5

}

function realitio()() public {
    Begin block 0x2a8
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2a9: v2a9 = CALLVALUE 
    0x2ab: v2ab = ISZERO v2a9
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a8], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a8], succ=[0x9bc]
    =================================
    0x2b6: v2b6(0xd37a) = CONST 
    0x2b9: v2b9(0x9bc) = CONST 
    0x2bc: JUMP v2b9(0x9bc)

    Begin block 0x9bc
    prev=[0x2b4], succ=[0xd37a]
    =================================
    0x9bd: v9bd(0x1) = CONST 
    0x9bf: v9bf = SLOAD v9bd(0x1)
    0x9c0: v9c0(0x1) = CONST 
    0x9c2: v9c2(0xa0) = CONST 
    0x9c4: v9c4(0x2) = CONST 
    0x9c6: v9c6(0x10000000000000000000000000000000000000000) = EXP v9c4(0x2), v9c2(0xa0)
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c6(0x10000000000000000000000000000000000000000), v9c0(0x1)
    0x9c8: v9c8 = AND v9c7(0xffffffffffffffffffffffffffffffffffffffff), v9bf
    0x9ca: JUMP v2b6(0xd37a)

    Begin block 0xd37a
    prev=[0x9bc], succ=[]
    =================================
    0xd37b: vd37b(0x40) = CONST 
    0xd37e: vd37e = MLOAD vd37b(0x40)
    0xd37f: vd37f(0x1) = CONST 
    0xd381: vd381(0xa0) = CONST 
    0xd383: vd383(0x2) = CONST 
    0xd385: vd385(0x10000000000000000000000000000000000000000) = EXP vd383(0x2), vd381(0xa0)
    0xd386: vd386(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd385(0x10000000000000000000000000000000000000000), vd37f(0x1)
    0xd389: vd389 = AND v9c8, vd386(0xffffffffffffffffffffffffffffffffffffffff)
    0xd38b: MSTORE vd37e, vd389
    0xd38c: vd38c = MLOAD vd37b(0x40)
    0xd390: vd390 = SUB vd37e, vd38c
    0xd391: vd391(0x20) = CONST 
    0xd393: vd393 = ADD vd391(0x20), vd390
    0xd395: RETURN vd38c, vd393

}

function setMetaData(string)() public {
    Begin block 0x2bd
    prev=[], succ=[0x2c5, 0x2c9]
    =================================
    0x2be: v2be = CALLVALUE 
    0x2c0: v2c0 = ISZERO v2be
    0x2c1: v2c1(0x2c9) = CONST 
    0x2c4: JUMPI v2c1(0x2c9), v2c0

    Begin block 0x2c5
    prev=[0x2bd], succ=[]
    =================================
    0x2c5: v2c5(0x0) = CONST 
    0x2c8: REVERT v2c5(0x0), v2c5(0x0)

    Begin block 0x2c9
    prev=[0x2bd], succ=[0xd3b5]
    =================================
    0x2cb: v2cb(0x40) = CONST 
    0x2ce: v2ce = MLOAD v2cb(0x40)
    0x2cf: v2cf(0x20) = CONST 
    0x2d1: v2d1(0x4) = CONST 
    0x2d4: v2d4 = CALLDATALOAD v2d1(0x4)
    0x2d7: v2d7 = ADD v2d1(0x4), v2d4
    0x2d8: v2d8 = CALLDATALOAD v2d7
    0x2d9: v2d9(0x1f) = CONST 
    0x2dc: v2dc = ADD v2d8, v2d9(0x1f)
    0x2df: v2df = DIV v2dc, v2cf(0x20)
    0x2e1: v2e1 = MUL v2cf(0x20), v2df
    0x2e3: v2e3 = ADD v2ce, v2e1
    0x2e5: v2e5 = ADD v2cf(0x20), v2e3
    0x2e8: MSTORE v2cb(0x40), v2e5
    0x2eb: MSTORE v2ce, v2d8
    0x2ec: v2ec(0xd3b5) = CONST 
    0x2f0: v2f0 = CALLDATASIZE 
    0x2f4: v2f4(0x24) = CONST 
    0x2f9: v2f9 = ADD v2f4(0x24), v2d4
    0x2ff: v2ff = ADD v2ce, v2cf(0x20)
    0x305: CALLDATACOPY v2ff, v2f9, v2d8
    0x30a: v30a(0x9cb) = CONST 
    0x315: CALLPRIVATE v30a(0x9cb), v2ce, v2ec(0xd3b5)

    Begin block 0xd3b5
    prev=[0x2c9], succ=[]
    =================================
    0xd3b6: STOP 

}

function callWithdraw()() public {
    Begin block 0x316
    prev=[], succ=[0x31e, 0x322]
    =================================
    0x317: v317 = CALLVALUE 
    0x319: v319 = ISZERO v317
    0x31a: v31a(0x322) = CONST 
    0x31d: JUMPI v31a(0x322), v319

    Begin block 0x31e
    prev=[0x316], succ=[]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x321: REVERT v31e(0x0), v31e(0x0)

    Begin block 0x322
    prev=[0x316], succ=[0xd3d6]
    =================================
    0x324: v324(0xd3d6) = CONST 
    0x327: v327(0x9f5) = CONST 
    0x32a: CALLPRIVATE v327(0x9f5), v324(0xd3d6)

    Begin block 0xd3d6
    prev=[0x322], succ=[]
    =================================
    0xd3d7: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x32b
    prev=[], succ=[0x333, 0x337]
    =================================
    0x32c: v32c = CALLVALUE 
    0x32e: v32e = ISZERO v32c
    0x32f: v32f(0x337) = CONST 
    0x332: JUMPI v32f(0x337), v32e

    Begin block 0x333
    prev=[0x32b], succ=[]
    =================================
    0x333: v333(0x0) = CONST 
    0x336: REVERT v333(0x0), v333(0x0)

    Begin block 0x337
    prev=[0x32b], succ=[0xa92]
    =================================
    0x339: v339(0xd3f7) = CONST 
    0x33c: v33c(0x1) = CONST 
    0x33e: v33e(0xa0) = CONST 
    0x340: v340(0x2) = CONST 
    0x342: v342(0x10000000000000000000000000000000000000000) = EXP v340(0x2), v33e(0xa0)
    0x343: v343(0xffffffffffffffffffffffffffffffffffffffff) = SUB v342(0x10000000000000000000000000000000000000000), v33c(0x1)
    0x344: v344(0x4) = CONST 
    0x346: v346 = CALLDATALOAD v344(0x4)
    0x347: v347 = AND v346, v343(0xffffffffffffffffffffffffffffffffffffffff)
    0x348: v348(0xa92) = CONST 
    0x34b: JUMP v348(0xa92)

    Begin block 0xa92
    prev=[0x337], succ=[0xaa5, 0xaa9]
    =================================
    0xa93: va93(0x0) = CONST 
    0xa95: va95 = SLOAD va93(0x0)
    0xa96: va96(0x1) = CONST 
    0xa98: va98(0xa0) = CONST 
    0xa9a: va9a(0x2) = CONST 
    0xa9c: va9c(0x10000000000000000000000000000000000000000) = EXP va9a(0x2), va98(0xa0)
    0xa9d: va9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9c(0x10000000000000000000000000000000000000000), va96(0x1)
    0xa9e: va9e = AND va9d(0xffffffffffffffffffffffffffffffffffffffff), va95
    0xa9f: va9f = CALLER 
    0xaa0: vaa0 = EQ va9f, va9e
    0xaa1: vaa1(0xaa9) = CONST 
    0xaa4: JUMPI vaa1(0xaa9), vaa0

    Begin block 0xaa5
    prev=[0xa92], succ=[]
    =================================
    0xaa5: vaa5(0x0) = CONST 
    0xaa8: REVERT vaa5(0x0), vaa5(0x0)

    Begin block 0xaa9
    prev=[0xa92], succ=[0xd3f7]
    =================================
    0xaaa: vaaa(0x0) = CONST 
    0xaad: vaad = SLOAD vaaa(0x0)
    0xaae: vaae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac3: vac3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaae(0xffffffffffffffffffffffffffffffffffffffff)
    0xac4: vac4 = AND vac3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaad
    0xac5: vac5(0x1) = CONST 
    0xac7: vac7(0xa0) = CONST 
    0xac9: vac9(0x2) = CONST 
    0xacb: vacb(0x10000000000000000000000000000000000000000) = EXP vac9(0x2), vac7(0xa0)
    0xacc: vacc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vacb(0x10000000000000000000000000000000000000000), vac5(0x1)
    0xad0: vad0 = AND vacc(0xffffffffffffffffffffffffffffffffffffffff), v347
    0xad4: vad4 = OR vad0, vac4
    0xad6: SSTORE vaaa(0x0), vad4
    0xad7: JUMP v339(0xd3f7)

    Begin block 0xd3f7
    prev=[0xaa9], succ=[]
    =================================
    0xd3f8: STOP 

}

function submitAnswerByArbitrator(bytes32,bytes32,address)() public {
    Begin block 0x34c
    prev=[], succ=[0x354, 0x358]
    =================================
    0x34d: v34d = CALLVALUE 
    0x34f: v34f = ISZERO v34d
    0x350: v350(0x358) = CONST 
    0x353: JUMPI v350(0x358), v34f

    Begin block 0x354
    prev=[0x34c], succ=[]
    =================================
    0x354: v354(0x0) = CONST 
    0x357: REVERT v354(0x0), v354(0x0)

    Begin block 0x358
    prev=[0x34c], succ=[0xd418]
    =================================
    0x35a: v35a(0xd418) = CONST 
    0x35d: v35d(0x4) = CONST 
    0x35f: v35f = CALLDATALOAD v35d(0x4)
    0x360: v360(0x24) = CONST 
    0x362: v362 = CALLDATALOAD v360(0x24)
    0x363: v363(0x1) = CONST 
    0x365: v365(0xa0) = CONST 
    0x367: v367(0x2) = CONST 
    0x369: v369(0x10000000000000000000000000000000000000000) = EXP v367(0x2), v365(0xa0)
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v369(0x10000000000000000000000000000000000000000), v363(0x1)
    0x36b: v36b(0x44) = CONST 
    0x36d: v36d = CALLDATALOAD v36b(0x44)
    0x36e: v36e = AND v36d, v36a(0xffffffffffffffffffffffffffffffffffffffff)
    0x36f: v36f(0xad8) = CONST 
    0x372: CALLPRIVATE v36f(0xad8), v36e, v362, v35f, v35a(0xd418)

    Begin block 0xd418
    prev=[0x358], succ=[]
    =================================
    0xd419: STOP 

}

function 0x373(v373arg0) private {
    Begin block 0x373
    prev=[], succ=[0xd5cd]
    =================================
    0x374: v374(0x1) = CONST 
    0x376: v376 = SLOAD v374(0x1)
    0x377: v377(0x1) = CONST 
    0x379: v379(0xa0) = CONST 
    0x37b: v37b(0x2) = CONST 
    0x37d: v37d(0x10000000000000000000000000000000000000000) = EXP v37b(0x2), v379(0xa0)
    0x37e: v37e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37d(0x10000000000000000000000000000000000000000), v377(0x1)
    0x37f: v37f = AND v37e(0xffffffffffffffffffffffffffffffffffffffff), v376
    0x2cbe: v2cbe(0xd5cd) = CONST 
    0x2cde: JUMP v2cbe(0xd5cd)

    Begin block 0xd5cd
    prev=[0x373], succ=[]
    =================================
    0xd5cf: RETURNPRIVATE v373arg0, v37f

}

function 0x3d5(v3d5arg0) private {
    Begin block 0x3d5
    prev=[], succ=[0x415, 0xd439]
    =================================
    0x3d6: v3d6(0x5) = CONST 
    0x3d9: v3d9 = SLOAD v3d6(0x5)
    0x3da: v3da(0x40) = CONST 
    0x3dd: v3dd = MLOAD v3da(0x40)
    0x3de: v3de(0x20) = CONST 
    0x3e0: v3e0(0x2) = CONST 
    0x3e2: v3e2(0x1) = CONST 
    0x3e5: v3e5 = AND v3d9, v3e2(0x1)
    0x3e6: v3e6 = ISZERO v3e5
    0x3e7: v3e7(0x100) = CONST 
    0x3ea: v3ea = MUL v3e7(0x100), v3e6
    0x3eb: v3eb(0x0) = CONST 
    0x3ed: v3ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3eb(0x0)
    0x3ee: v3ee = ADD v3ed(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3ea
    0x3f1: v3f1 = AND v3d9, v3ee
    0x3f5: v3f5 = DIV v3f1, v3e0(0x2)
    0x3f6: v3f6(0x1f) = CONST 
    0x3f9: v3f9 = ADD v3f5, v3f6(0x1f)
    0x3fc: v3fc = DIV v3f9, v3de(0x20)
    0x3fe: v3fe = MUL v3de(0x20), v3fc
    0x400: v400 = ADD v3dd, v3fe
    0x402: v402 = ADD v3de(0x20), v400
    0x405: MSTORE v3da(0x40), v402
    0x408: MSTORE v3dd, v3f5
    0x40c: v40c = ADD v3dd, v3de(0x20)
    0x410: v410 = ISZERO v3f5
    0x411: v411(0xd439) = CONST 
    0x414: JUMPI v411(0xd439), v410

    Begin block 0x415
    prev=[0x3d5], succ=[0x41d, 0x430]
    =================================
    0x416: v416(0x1f) = CONST 
    0x418: v418 = LT v416(0x1f), v3f5
    0x419: v419(0x430) = CONST 
    0x41c: JUMPI v419(0x430), v418

    Begin block 0x41d
    prev=[0x415], succ=[0xd460]
    =================================
    0x41d: v41d(0x100) = CONST 
    0x422: v422 = SLOAD v3d6(0x5)
    0x423: v423 = DIV v422, v41d(0x100)
    0x424: v424 = MUL v423, v41d(0x100)
    0x426: MSTORE v40c, v424
    0x428: v428(0x20) = CONST 
    0x42a: v42a = ADD v428(0x20), v40c
    0x42c: v42c(0xd460) = CONST 
    0x42f: JUMP v42c(0xd460)

    Begin block 0xd460
    prev=[0x41d], succ=[]
    =================================
    0xd467: RETURNPRIVATE v3d5arg0, v3dd, v3d5arg0

    Begin block 0x430
    prev=[0x415], succ=[0x43e]
    =================================
    0x432: v432 = ADD v40c, v3f5
    0x435: v435(0x0) = CONST 
    0x437: MSTORE v435(0x0), v3d6(0x5)
    0x438: v438(0x20) = CONST 
    0x43a: v43a(0x0) = CONST 
    0x43c: v43c = SHA3 v43a(0x0), v438(0x20)
    0x36be: v36be(0x43e) = CONST 
    0x36de: JUMP v36be(0x43e)

    Begin block 0x43e
    prev=[0x430, 0x43e], succ=[0x43e, 0x452]
    =================================
    0x43e_0x0: v43e_0 = PHI v40c, v44a
    0x43e_0x1: v43e_1 = PHI v43c, v446
    0x440: v440 = SLOAD v43e_1
    0x442: MSTORE v43e_0, v440
    0x444: v444(0x1) = CONST 
    0x446: v446 = ADD v444(0x1), v43e_1
    0x448: v448(0x20) = CONST 
    0x44a: v44a = ADD v448(0x20), v43e_0
    0x44d: v44d = GT v432, v44a
    0x44e: v44e(0x43e) = CONST 
    0x451: JUMPI v44e(0x43e), v44d

    Begin block 0x452
    prev=[0x43e], succ=[0xd5ef]
    =================================
    0x454: v454 = SUB v44a, v432
    0x455: v455(0x1f) = CONST 
    0x457: v457 = AND v455(0x1f), v454
    0x459: v459 = ADD v432, v457
    0x40be: v40be(0xd5ef) = CONST 
    0x40de: JUMP v40be(0xd5ef)

    Begin block 0xd5ef
    prev=[0x452], succ=[]
    =================================
    0xd5f6: RETURNPRIVATE v3d5arg0, v3dd, v3d5arg0

    Begin block 0xd439
    prev=[0x3d5], succ=[]
    =================================
    0xd440: RETURNPRIVATE v3d5arg0, v3dd, v3d5arg0

}

function 0x591(v591arg0, v591arg1) private {
    Begin block 0x591
    prev=[], succ=[0x5a4, 0x5a8]
    =================================
    0x592: v592(0x0) = CONST 
    0x594: v594 = SLOAD v592(0x0)
    0x595: v595(0x1) = CONST 
    0x597: v597(0xa0) = CONST 
    0x599: v599(0x2) = CONST 
    0x59b: v59b(0x10000000000000000000000000000000000000000) = EXP v599(0x2), v597(0xa0)
    0x59c: v59c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v59b(0x10000000000000000000000000000000000000000), v595(0x1)
    0x59d: v59d = AND v59c(0xffffffffffffffffffffffffffffffffffffffff), v594
    0x59e: v59e = CALLER 
    0x59f: v59f = EQ v59e, v59d
    0x5a0: v5a0(0x5a8) = CONST 
    0x5a3: JUMPI v5a0(0x5a8), v59f

    Begin block 0x5a4
    prev=[0x591], succ=[]
    =================================
    0x5a4: v5a4(0x0) = CONST 
    0x5a7: REVERT v5a4(0x0), v5a4(0x0)

    Begin block 0x5a8
    prev=[0x591], succ=[0x5d5, 0xd487]
    =================================
    0x5a9: v5a9(0x40) = CONST 
    0x5ab: v5ab = MLOAD v5a9(0x40)
    0x5ac: v5ac(0x1) = CONST 
    0x5ae: v5ae(0xa0) = CONST 
    0x5b0: v5b0(0x2) = CONST 
    0x5b2: v5b2(0x10000000000000000000000000000000000000000) = EXP v5b0(0x2), v5ae(0xa0)
    0x5b3: v5b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b2(0x10000000000000000000000000000000000000000), v5ac(0x1)
    0x5b5: v5b5 = AND v591arg0, v5b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b7: v5b7 = ADDRESS 
    0x5b8: v5b8 = BALANCE v5b7
    0x5ba: v5ba = ISZERO v5b8
    0x5bb: v5bb(0x8fc) = CONST 
    0x5be: v5be = MUL v5bb(0x8fc), v5ba
    0x5c0: v5c0(0x0) = CONST 
    0x5c8: v5c8 = CALL v5be, v5b5, v5b8, v5ab, v5c0(0x0), v5ab, v5c0(0x0)
    0x5ce: v5ce = ISZERO v5c8
    0x5d0: v5d0 = ISZERO v5ce
    0x5d1: v5d1(0xd487) = CONST 
    0x5d4: JUMPI v5d1(0xd487), v5d0

    Begin block 0x5d5
    prev=[0x5a8], succ=[]
    =================================
    0x5d5: v5d5 = RETURNDATASIZE 
    0x5d6: v5d6(0x0) = CONST 
    0x5d9: RETURNDATACOPY v5d6(0x0), v5d6(0x0), v5d5
    0x5da: v5da = RETURNDATASIZE 
    0x5db: v5db(0x0) = CONST 
    0x5dd: REVERT v5db(0x0), v5da

    Begin block 0xd487
    prev=[0x5a8], succ=[]
    =================================
    0xd48a: RETURNPRIVATE v591arg1

}

function 0x67b(v67barg0, v67barg1) private {
    Begin block 0x67b
    prev=[], succ=[0x691, 0x698]
    =================================
    0x67c: v67c(0x0) = CONST 
    0x680: MSTORE v67c(0x0), v67barg0
    0x681: v681(0x4) = CONST 
    0x683: v683(0x20) = CONST 
    0x685: MSTORE v683(0x20), v681(0x4)
    0x686: v686(0x40) = CONST 
    0x689: v689 = SHA3 v67c(0x0), v686(0x40)
    0x68a: v68a = SLOAD v689
    0x68c: v68c = LT v67c(0x0), v68a
    0x68d: v68d(0x698) = CONST 
    0x690: JUMPI v68d(0x698), v68c

    Begin block 0x691
    prev=[0x67b], succ=[0xd4aa]
    =================================
    0x691: v691(0x3) = CONST 
    0x693: v693 = SLOAD v691(0x3)
    0x694: v694(0xd4aa) = CONST 
    0x697: JUMP v694(0xd4aa)

    Begin block 0xd4aa
    prev=[0x691], succ=[]
    =================================
    0xd4af: RETURNPRIVATE v67barg1, v693

    Begin block 0x698
    prev=[0x67b], succ=[0xd581]
    =================================
    0x699: v699(0x0) = CONST 
    0x69d: MSTORE v699(0x0), v67barg0
    0x69e: v69e(0x4) = CONST 
    0x6a0: v6a0(0x20) = CONST 
    0x6a2: MSTORE v6a0(0x20), v69e(0x4)
    0x6a3: v6a3(0x40) = CONST 
    0x6a6: v6a6 = SHA3 v699(0x0), v6a3(0x40)
    0x6a7: v6a7 = SLOAD v6a6
    0x4abe: v4abe(0xd581) = CONST 
    0x4ade: JUMP v4abe(0xd581)

    Begin block 0xd581
    prev=[0x698], succ=[]
    =================================
    0xd586: RETURNPRIVATE v67barg1, v6a7

}

function 0x6ae(v6aearg0, v6aearg1, v6aearg2) private {
    Begin block 0x6ae
    prev=[], succ=[0x6bc]
    =================================
    0x6af: v6af(0x0) = CONST 
    0x6b2: v6b2(0x0) = CONST 
    0x6b4: v6b4(0x6bc) = CONST 
    0x6b8: v6b8(0x67b) = CONST 
    0x6bb: v6bb_0 = CALLPRIVATE v6b8(0x67b), v6aearg1, v6b4(0x6bc)

    Begin block 0x6bc
    prev=[0x6ae], succ=[0x6c7, 0x753]
    =================================
    0x6bf: v6bf(0x0) = CONST 
    0x6c2: v6c2 = GT v6bb_0, v6bf(0x0)
    0x6c3: v6c3(0x753) = CONST 
    0x6c6: JUMPI v6c3(0x753), v6c2

    Begin block 0x6c7
    prev=[0x6bc], succ=[]
    =================================
    0x6c7: v6c7(0x40) = CONST 
    0x6ca: v6ca = MLOAD v6c7(0x40)
    0x6cb: v6cb(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x6ed: MSTORE v6ca, v6cb(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x6ee: v6ee(0x20) = CONST 
    0x6f0: v6f0(0x4) = CONST 
    0x6f3: v6f3 = ADD v6ca, v6f0(0x4)
    0x6f4: MSTORE v6f3, v6ee(0x20)
    0x6f5: v6f5(0x3c) = CONST 
    0x6f7: v6f7(0x24) = CONST 
    0x6fa: v6fa = ADD v6ca, v6f7(0x24)
    0x6fb: MSTORE v6fa, v6f5(0x3c)
    0x6fc: v6fc(0x5468652061726269747261746f72206d7573742068617665207365742061206e) = CONST 
    0x71d: v71d(0x44) = CONST 
    0x720: v720 = ADD v6ca, v71d(0x44)
    0x721: MSTORE v720, v6fc(0x5468652061726269747261746f72206d7573742068617665207365742061206e)
    0x722: v722(0x6f6e2d7a65726f2066656520666f7220746865207175657374696f6e00000000) = CONST 
    0x743: v743(0x64) = CONST 
    0x746: v746 = ADD v6ca, v743(0x64)
    0x747: MSTORE v746, v722(0x6f6e2d7a65726f2066656520666f7220746865207175657374696f6e00000000)
    0x749: v749 = MLOAD v6c7(0x40)
    0x74d: v74d = SUB v6ca, v749
    0x74e: v74e(0x84) = CONST 
    0x750: v750 = ADD v74e(0x84), v74d
    0x752: REVERT v749, v750

    Begin block 0x753
    prev=[0x6bc], succ=[0x772, 0x847]
    =================================
    0x755: v755(0x0) = CONST 
    0x759: MSTORE v755(0x0), v6aearg1
    0x75a: v75a(0x2) = CONST 
    0x75c: v75c(0x20) = CONST 
    0x75e: MSTORE v75c(0x20), v75a(0x2)
    0x75f: v75f(0x40) = CONST 
    0x762: v762 = SHA3 v755(0x0), v75f(0x40)
    0x764: v764 = SLOAD v762
    0x765: v765 = CALLVALUE 
    0x766: v766 = ADD v765, v764
    0x76a: SSTORE v762, v766
    0x76d: v76d = LT v766, v6bb_0
    0x76e: v76e(0x847) = CONST 
    0x771: JUMPI v76e(0x847), v76d

    Begin block 0x772
    prev=[0x753], succ=[0x7e0, 0x7e4]
    =================================
    0x772: v772(0x1) = CONST 
    0x774: v774 = SLOAD v772(0x1)
    0x775: v775(0x40) = CONST 
    0x778: v778 = MLOAD v775(0x40)
    0x779: v779(0xf6a94ecb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x79b: MSTORE v778, v779(0xf6a94ecb00000000000000000000000000000000000000000000000000000000)
    0x79c: v79c(0x4) = CONST 
    0x79f: v79f = ADD v778, v79c(0x4)
    0x7a2: MSTORE v79f, v6aearg1
    0x7a3: v7a3 = CALLER 
    0x7a4: v7a4(0x24) = CONST 
    0x7a7: v7a7 = ADD v778, v7a4(0x24)
    0x7a8: MSTORE v7a7, v7a3
    0x7a9: v7a9(0x44) = CONST 
    0x7ac: v7ac = ADD v778, v7a9(0x44)
    0x7af: MSTORE v7ac, v6aearg0
    0x7b1: v7b1 = MLOAD v775(0x40)
    0x7b2: v7b2(0x1) = CONST 
    0x7b4: v7b4(0xa0) = CONST 
    0x7b6: v7b6(0x2) = CONST 
    0x7b8: v7b8(0x10000000000000000000000000000000000000000) = EXP v7b6(0x2), v7b4(0xa0)
    0x7b9: v7b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b8(0x10000000000000000000000000000000000000000), v7b2(0x1)
    0x7bc: v7bc = AND v774, v7b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7be: v7be(0xf6a94ecb) = CONST 
    0x7c4: v7c4(0x64) = CONST 
    0x7c8: v7c8 = ADD v778, v7c4(0x64)
    0x7ca: v7ca(0x0) = CONST 
    0x7d2: v7d2 = SUB v778, v7b1
    0x7d3: v7d3 = ADD v7d2, v7c4(0x64)
    0x7d8: v7d8 = EXTCODESIZE v7bc
    0x7d9: v7d9 = ISZERO v7d8
    0x7db: v7db = ISZERO v7d9
    0x7dc: v7dc(0x7e4) = CONST 
    0x7df: JUMPI v7dc(0x7e4), v7db

    Begin block 0x7e0
    prev=[0x772], succ=[]
    =================================
    0x7e0: v7e0(0x0) = CONST 
    0x7e3: REVERT v7e0(0x0), v7e0(0x0)

    Begin block 0x7e4
    prev=[0x772], succ=[0x7ef, 0x7f8]
    =================================
    0x7e6: v7e6 = GAS 
    0x7e7: v7e7 = CALL v7e6, v7bc, v7ca(0x0), v7b1, v7d3, v7b1, v7ca(0x0)
    0x7e8: v7e8 = ISZERO v7e7
    0x7ea: v7ea = ISZERO v7e8
    0x7eb: v7eb(0x7f8) = CONST 
    0x7ee: JUMPI v7eb(0x7f8), v7ea

    Begin block 0x7ef
    prev=[0x7e4], succ=[]
    =================================
    0x7ef: v7ef = RETURNDATASIZE 
    0x7f0: v7f0(0x0) = CONST 
    0x7f3: RETURNDATACOPY v7f0(0x0), v7f0(0x0), v7ef
    0x7f4: v7f4 = RETURNDATASIZE 
    0x7f5: v7f5(0x0) = CONST 
    0x7f7: REVERT v7f5(0x0), v7f4

    Begin block 0x7f8
    prev=[0x7e4], succ=[0xd4cf]
    =================================
    0x7fb: v7fb(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fb(0x40)
    0x7ff: v7ff = CALLVALUE 
    0x801: MSTORE v7fe, v7ff
    0x802: v802 = CALLER 
    0x803: v803(0x20) = CONST 
    0x806: v806 = ADD v7fe, v803(0x20)
    0x807: MSTORE v806, v802
    0x808: v808(0x0) = CONST 
    0x80c: v80c = ADD v7fb(0x40), v7fe
    0x80d: MSTORE v80c, v808(0x0)
    0x80f: v80f = MLOAD v7fb(0x40)
    0x813: v813(0xdf8a830581aa05b0b824a0c184007c33a1ad9100a41751c9ded9f2b4fefb16ba) = CONST 
    0x839: v839 = SUB v7fe, v80f
    0x83a: v83a(0x60) = CONST 
    0x83c: v83c = ADD v83a(0x60), v839
    0x83e: LOG2 v80f, v83c, v813(0xdf8a830581aa05b0b824a0c184007c33a1ad9100a41751c9ded9f2b4fefb16ba), v6aearg1
    0x83f: v83f(0x1) = CONST 
    0x843: v843(0xd4cf) = CONST 
    0x846: JUMP v843(0xd4cf)

    Begin block 0xd4cf
    prev=[0x7f8], succ=[]
    =================================
    0xd4d6: RETURNPRIVATE v6aearg2, v83f(0x1)

    Begin block 0x847
    prev=[0x753], succ=[0x8aa, 0x8ae]
    =================================
    0x848: v848(0x1) = CONST 
    0x84a: v84a = SLOAD v848(0x1)
    0x84b: v84b(0x40) = CONST 
    0x84e: v84e = MLOAD v84b(0x40)
    0x84f: v84f(0x7f8d429e00000000000000000000000000000000000000000000000000000000) = CONST 
    0x871: MSTORE v84e, v84f(0x7f8d429e00000000000000000000000000000000000000000000000000000000)
    0x872: v872(0x4) = CONST 
    0x875: v875 = ADD v84e, v872(0x4)
    0x878: MSTORE v875, v6aearg1
    0x87a: v87a = MLOAD v84b(0x40)
    0x87b: v87b(0x1) = CONST 
    0x87d: v87d(0xa0) = CONST 
    0x87f: v87f(0x2) = CONST 
    0x881: v881(0x10000000000000000000000000000000000000000) = EXP v87f(0x2), v87d(0xa0)
    0x882: v882(0xffffffffffffffffffffffffffffffffffffffff) = SUB v881(0x10000000000000000000000000000000000000000), v87b(0x1)
    0x885: v885 = AND v84a, v882(0xffffffffffffffffffffffffffffffffffffffff)
    0x887: v887(0x7f8d429e) = CONST 
    0x88d: v88d(0x24) = CONST 
    0x891: v891 = ADD v84e, v88d(0x24)
    0x893: v893(0x20) = CONST 
    0x89b: v89b = SUB v84e, v87a
    0x89c: v89c = ADD v89b, v88d(0x24)
    0x89e: v89e(0x0) = CONST 
    0x8a2: v8a2 = EXTCODESIZE v885
    0x8a3: v8a3 = ISZERO v8a2
    0x8a5: v8a5 = ISZERO v8a3
    0x8a6: v8a6(0x8ae) = CONST 
    0x8a9: JUMPI v8a6(0x8ae), v8a5

    Begin block 0x8aa
    prev=[0x847], succ=[]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ad: REVERT v8aa(0x0), v8aa(0x0)

    Begin block 0x8ae
    prev=[0x847], succ=[0x8b9, 0x8c2]
    =================================
    0x8b0: v8b0 = GAS 
    0x8b1: v8b1 = CALL v8b0, v885, v89e(0x0), v87a, v89c, v87a, v893(0x20)
    0x8b2: v8b2 = ISZERO v8b1
    0x8b4: v8b4 = ISZERO v8b2
    0x8b5: v8b5(0x8c2) = CONST 
    0x8b8: JUMPI v8b5(0x8c2), v8b4

    Begin block 0x8b9
    prev=[0x8ae], succ=[]
    =================================
    0x8b9: v8b9 = RETURNDATASIZE 
    0x8ba: v8ba(0x0) = CONST 
    0x8bd: RETURNDATACOPY v8ba(0x0), v8ba(0x0), v8b9
    0x8be: v8be = RETURNDATASIZE 
    0x8bf: v8bf(0x0) = CONST 
    0x8c1: REVERT v8bf(0x0), v8be

    Begin block 0x8c2
    prev=[0x8ae], succ=[0x8d4, 0x8d8]
    =================================
    0x8c7: v8c7(0x40) = CONST 
    0x8c9: v8c9 = MLOAD v8c7(0x40)
    0x8ca: v8ca = RETURNDATASIZE 
    0x8cb: v8cb(0x20) = CONST 
    0x8ce: v8ce = LT v8ca, v8cb(0x20)
    0x8cf: v8cf = ISZERO v8ce
    0x8d0: v8d0(0x8d8) = CONST 
    0x8d3: JUMPI v8d0(0x8d8), v8cf

    Begin block 0x8d4
    prev=[0x8c2], succ=[]
    =================================
    0x8d4: v8d4(0x0) = CONST 
    0x8d7: REVERT v8d4(0x0), v8d4(0x0)

    Begin block 0x8d8
    prev=[0x8c2], succ=[0x8e0, 0x96c]
    =================================
    0x8da: v8da = MLOAD v8c9
    0x8db: v8db = ISZERO v8da
    0x8dc: v8dc(0x96c) = CONST 
    0x8df: JUMPI v8dc(0x96c), v8db

    Begin block 0x8e0
    prev=[0x8d8], succ=[]
    =================================
    0x8e0: v8e0(0x40) = CONST 
    0x8e3: v8e3 = MLOAD v8e0(0x40)
    0x8e4: v8e4(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x906: MSTORE v8e3, v8e4(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x907: v907(0x20) = CONST 
    0x909: v909(0x4) = CONST 
    0x90c: v90c = ADD v8e3, v909(0x4)
    0x90d: MSTORE v90c, v907(0x20)
    0x90e: v90e(0x29) = CONST 
    0x910: v910(0x24) = CONST 
    0x913: v913 = ADD v8e3, v910(0x24)
    0x914: MSTORE v913, v90e(0x29)
    0x915: v915(0x546865207175657374696f6e206d757374206e6f742068617665206265656e20) = CONST 
    0x936: v936(0x44) = CONST 
    0x939: v939 = ADD v8e3, v936(0x44)
    0x93a: MSTORE v939, v915(0x546865207175657374696f6e206d757374206e6f742068617665206265656e20)
    0x93b: v93b(0x66696e616c697a65640000000000000000000000000000000000000000000000) = CONST 
    0x95c: v95c(0x64) = CONST 
    0x95f: v95f = ADD v8e3, v95c(0x64)
    0x960: MSTORE v95f, v93b(0x66696e616c697a65640000000000000000000000000000000000000000000000)
    0x962: v962 = MLOAD v8e0(0x40)
    0x966: v966 = SUB v8e3, v962
    0x967: v967(0x84) = CONST 
    0x969: v969 = ADD v967(0x84), v966
    0x96b: REVERT v962, v969

    Begin block 0x96c
    prev=[0x8d8], succ=[0xd5a6]
    =================================
    0x96d: v96d(0x40) = CONST 
    0x970: v970 = MLOAD v96d(0x40)
    0x971: v971 = CALLVALUE 
    0x973: MSTORE v970, v971
    0x974: v974 = CALLER 
    0x975: v975(0x20) = CONST 
    0x978: v978 = ADD v970, v975(0x20)
    0x979: MSTORE v978, v974
    0x97c: v97c = SUB v6bb_0, v766
    0x97f: v97f = ADD v96d(0x40), v970
    0x980: MSTORE v97f, v97c
    0x982: v982 = MLOAD v96d(0x40)
    0x985: v985(0xdf8a830581aa05b0b824a0c184007c33a1ad9100a41751c9ded9f2b4fefb16ba) = CONST 
    0x9aa: v9aa = SUB v970, v982
    0x9ab: v9ab(0x60) = CONST 
    0x9ad: v9ad = ADD v9ab(0x60), v9aa
    0x9af: LOG2 v982, v9ad, v985(0xdf8a830581aa05b0b824a0c184007c33a1ad9100a41751c9ded9f2b4fefb16ba), v6aearg1
    0x9b0: v9b0(0x0) = CONST 
    0x54be: v54be(0xd5a6) = CONST 
    0x54de: JUMP v54be(0xd5a6)

    Begin block 0xd5a6
    prev=[0x96c], succ=[]
    =================================
    0xd5ad: RETURNPRIVATE v6aearg2, v9b0(0x0)

}

function 0x9cb(v9cbarg0, v9cbarg1) private {
    Begin block 0x9cb
    prev=[], succ=[0x9de, 0x9e2]
    =================================
    0x9cc: v9cc(0x0) = CONST 
    0x9ce: v9ce = SLOAD v9cc(0x0)
    0x9cf: v9cf(0x1) = CONST 
    0x9d1: v9d1(0xa0) = CONST 
    0x9d3: v9d3(0x2) = CONST 
    0x9d5: v9d5(0x10000000000000000000000000000000000000000) = EXP v9d3(0x2), v9d1(0xa0)
    0x9d6: v9d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d5(0x10000000000000000000000000000000000000000), v9cf(0x1)
    0x9d7: v9d7 = AND v9d6(0xffffffffffffffffffffffffffffffffffffffff), v9ce
    0x9d8: v9d8 = CALLER 
    0x9d9: v9d9 = EQ v9d8, v9d7
    0x9da: v9da(0x9e2) = CONST 
    0x9dd: JUMPI v9da(0x9e2), v9d9

    Begin block 0x9de
    prev=[0x9cb], succ=[]
    =================================
    0x9de: v9de(0x0) = CONST 
    0x9e1: REVERT v9de(0x0), v9de(0x0)

    Begin block 0x9e2
    prev=[0x9cb], succ=[0xd4f6]
    =================================
    0x9e4: v9e4 = MLOAD v9cbarg0
    0x9e5: v9e5(0xd4f6) = CONST 
    0x9e9: v9e9(0x5) = CONST 
    0x9ec: v9ec(0x20) = CONST 
    0x9ef: v9ef = ADD v9cbarg0, v9ec(0x20)
    0x9f1: v9f1(0xb8c) = CONST 
    0x9f4: v9f4_0 = CALLPRIVATE v9f1(0xb8c), v9e4, v9ef, v9e9(0x5), v9e5(0xd4f6)

    Begin block 0xd4f6
    prev=[0x9e2], succ=[]
    =================================
    0xd4f9: RETURNPRIVATE v9cbarg1

}

function 0x9f5(v9f5arg0) private {
    Begin block 0x9f5
    prev=[], succ=[0xa08, 0xa0c]
    =================================
    0x9f6: v9f6(0x0) = CONST 
    0x9f8: v9f8 = SLOAD v9f6(0x0)
    0x9f9: v9f9(0x1) = CONST 
    0x9fb: v9fb(0xa0) = CONST 
    0x9fd: v9fd(0x2) = CONST 
    0x9ff: v9ff(0x10000000000000000000000000000000000000000) = EXP v9fd(0x2), v9fb(0xa0)
    0xa00: va00(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ff(0x10000000000000000000000000000000000000000), v9f9(0x1)
    0xa01: va01 = AND va00(0xffffffffffffffffffffffffffffffffffffffff), v9f8
    0xa02: va02 = CALLER 
    0xa03: va03 = EQ va02, va01
    0xa04: va04(0xa0c) = CONST 
    0xa07: JUMPI va04(0xa0c), va03

    Begin block 0xa08
    prev=[0x9f5], succ=[]
    =================================
    0xa08: va08(0x0) = CONST 
    0xa0b: REVERT va08(0x0), va08(0x0)

    Begin block 0xa0c
    prev=[0x9f5], succ=[0xa74, 0xa78]
    =================================
    0xa0d: va0d(0x1) = CONST 
    0xa0f: va0f(0x0) = CONST 
    0xa12: va12 = SLOAD va0d(0x1)
    0xa14: va14(0x100) = CONST 
    0xa17: va17(0x1) = EXP va14(0x100), va0f(0x0)
    0xa19: va19 = DIV va12, va17(0x1)
    0xa1a: va1a(0x1) = CONST 
    0xa1c: va1c(0xa0) = CONST 
    0xa1e: va1e(0x2) = CONST 
    0xa20: va20(0x10000000000000000000000000000000000000000) = EXP va1e(0x2), va1c(0xa0)
    0xa21: va21(0xffffffffffffffffffffffffffffffffffffffff) = SUB va20(0x10000000000000000000000000000000000000000), va1a(0x1)
    0xa22: va22 = AND va21(0xffffffffffffffffffffffffffffffffffffffff), va19
    0xa23: va23(0x1) = CONST 
    0xa25: va25(0xa0) = CONST 
    0xa27: va27(0x2) = CONST 
    0xa29: va29(0x10000000000000000000000000000000000000000) = EXP va27(0x2), va25(0xa0)
    0xa2a: va2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB va29(0x10000000000000000000000000000000000000000), va23(0x1)
    0xa2b: va2b = AND va2a(0xffffffffffffffffffffffffffffffffffffffff), va22
    0xa2c: va2c(0x3ccfd60b) = CONST 
    0xa31: va31(0x40) = CONST 
    0xa33: va33 = MLOAD va31(0x40)
    0xa35: va35(0xffffffff) = CONST 
    0xa3a: va3a(0x3ccfd60b) = AND va35(0xffffffff), va2c(0x3ccfd60b)
    0xa3b: va3b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xa59: va59(0x3ccfd60b00000000000000000000000000000000000000000000000000000000) = MUL va3b(0x100000000000000000000000000000000000000000000000000000000), va3a(0x3ccfd60b)
    0xa5b: MSTORE va33, va59(0x3ccfd60b00000000000000000000000000000000000000000000000000000000)
    0xa5c: va5c(0x4) = CONST 
    0xa5e: va5e = ADD va5c(0x4), va33
    0xa5f: va5f(0x0) = CONST 
    0xa61: va61(0x40) = CONST 
    0xa63: va63 = MLOAD va61(0x40)
    0xa66: va66 = SUB va5e, va63
    0xa68: va68(0x0) = CONST 
    0xa6c: va6c = EXTCODESIZE va2b
    0xa6d: va6d = ISZERO va6c
    0xa6f: va6f = ISZERO va6d
    0xa70: va70(0xa78) = CONST 
    0xa73: JUMPI va70(0xa78), va6f

    Begin block 0xa74
    prev=[0xa0c], succ=[]
    =================================
    0xa74: va74(0x0) = CONST 
    0xa77: REVERT va74(0x0), va74(0x0)

    Begin block 0xa78
    prev=[0xa0c], succ=[0xa83, 0xa8c]
    =================================
    0xa7a: va7a = GAS 
    0xa7b: va7b = CALL va7a, va2b, va68(0x0), va63, va66, va63, va5f(0x0)
    0xa7c: va7c = ISZERO va7b
    0xa7e: va7e = ISZERO va7c
    0xa7f: va7f(0xa8c) = CONST 
    0xa82: JUMPI va7f(0xa8c), va7e

    Begin block 0xa83
    prev=[0xa78], succ=[]
    =================================
    0xa83: va83 = RETURNDATASIZE 
    0xa84: va84(0x0) = CONST 
    0xa87: RETURNDATACOPY va84(0x0), va84(0x0), va83
    0xa88: va88 = RETURNDATASIZE 
    0xa89: va89(0x0) = CONST 
    0xa8b: REVERT va89(0x0), va88

    Begin block 0xa8c
    prev=[0xa78], succ=[]
    =================================
    0xa91: RETURNPRIVATE v9f5arg0

}

function 0xad8(vad8arg0, vad8arg1, vad8arg2, vad8arg3) private {
    Begin block 0xad8
    prev=[], succ=[0xaeb, 0xaef]
    =================================
    0xad9: vad9(0x0) = CONST 
    0xadb: vadb = SLOAD vad9(0x0)
    0xadc: vadc(0x1) = CONST 
    0xade: vade(0xa0) = CONST 
    0xae0: vae0(0x2) = CONST 
    0xae2: vae2(0x10000000000000000000000000000000000000000) = EXP vae0(0x2), vade(0xa0)
    0xae3: vae3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae2(0x10000000000000000000000000000000000000000), vadc(0x1)
    0xae4: vae4 = AND vae3(0xffffffffffffffffffffffffffffffffffffffff), vadb
    0xae5: vae5 = CALLER 
    0xae6: vae6 = EQ vae5, vae4
    0xae7: vae7(0xaef) = CONST 
    0xaea: JUMPI vae7(0xaef), vae6

    Begin block 0xaeb
    prev=[0xad8], succ=[]
    =================================
    0xaeb: vaeb(0x0) = CONST 
    0xaee: REVERT vaeb(0x0), vaeb(0x0)

    Begin block 0xaef
    prev=[0xad8], succ=[0xb6b, 0xb6f]
    =================================
    0xaf0: vaf0(0x0) = CONST 
    0xaf4: MSTORE vaf0(0x0), vad8arg2
    0xaf5: vaf5(0x2) = CONST 
    0xaf7: vaf7(0x20) = CONST 
    0xaf9: MSTORE vaf7(0x20), vaf5(0x2)
    0xafa: vafa(0x40) = CONST 
    0xafe: vafe = SHA3 vaf0(0x0), vafa(0x40)
    0xb01: SSTORE vafe, vaf0(0x0)
    0xb02: vb02(0x1) = CONST 
    0xb04: vb04 = SLOAD vb02(0x1)
    0xb06: vb06 = MLOAD vafa(0x40)
    0xb07: vb07(0xfe92049d00000000000000000000000000000000000000000000000000000000) = CONST 
    0xb29: MSTORE vb06, vb07(0xfe92049d00000000000000000000000000000000000000000000000000000000)
    0xb2a: vb2a(0x4) = CONST 
    0xb2d: vb2d = ADD vb06, vb2a(0x4)
    0xb30: MSTORE vb2d, vad8arg2
    0xb31: vb31(0x24) = CONST 
    0xb34: vb34 = ADD vb06, vb31(0x24)
    0xb37: MSTORE vb34, vad8arg1
    0xb38: vb38(0x1) = CONST 
    0xb3a: vb3a(0xa0) = CONST 
    0xb3c: vb3c(0x2) = CONST 
    0xb3e: vb3e(0x10000000000000000000000000000000000000000) = EXP vb3c(0x2), vb3a(0xa0)
    0xb3f: vb3f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb3e(0x10000000000000000000000000000000000000000), vb38(0x1)
    0xb42: vb42 = AND vb3f(0xffffffffffffffffffffffffffffffffffffffff), vad8arg0
    0xb43: vb43(0x44) = CONST 
    0xb46: vb46 = ADD vb06, vb43(0x44)
    0xb47: MSTORE vb46, vb42
    0xb49: vb49 = MLOAD vafa(0x40)
    0xb4d: vb4d = AND vb04, vb3f(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4f: vb4f(0xfe92049d) = CONST 
    0xb55: vb55(0x64) = CONST 
    0xb59: vb59 = ADD vb06, vb55(0x64)
    0xb5d: vb5d = SUB vb06, vb49
    0xb5e: vb5e = ADD vb5d, vb55(0x64)
    0xb63: vb63 = EXTCODESIZE vb4d
    0xb64: vb64 = ISZERO vb63
    0xb66: vb66 = ISZERO vb64
    0xb67: vb67(0xb6f) = CONST 
    0xb6a: JUMPI vb67(0xb6f), vb66

    Begin block 0xb6b
    prev=[0xaef], succ=[]
    =================================
    0xb6b: vb6b(0x0) = CONST 
    0xb6e: REVERT vb6b(0x0), vb6b(0x0)

    Begin block 0xb6f
    prev=[0xaef], succ=[0xb7a, 0xb83]
    =================================
    0xb71: vb71 = GAS 
    0xb72: vb72 = CALL vb71, vb4d, vaf0(0x0), vb49, vb5e, vb49, vaf0(0x0)
    0xb73: vb73 = ISZERO vb72
    0xb75: vb75 = ISZERO vb73
    0xb76: vb76(0xb83) = CONST 
    0xb79: JUMPI vb76(0xb83), vb75

    Begin block 0xb7a
    prev=[0xb6f], succ=[]
    =================================
    0xb7a: vb7a = RETURNDATASIZE 
    0xb7b: vb7b(0x0) = CONST 
    0xb7e: RETURNDATACOPY vb7b(0x0), vb7b(0x0), vb7a
    0xb7f: vb7f = RETURNDATASIZE 
    0xb80: vb80(0x0) = CONST 
    0xb82: REVERT vb80(0x0), vb7f

    Begin block 0xb83
    prev=[0xb6f], succ=[]
    =================================
    0xb8b: RETURNPRIVATE vad8arg3

}

function 0xb8c(vb8carg0, vb8carg1, vb8carg2, vb8carg3) private {
    Begin block 0xb8c
    prev=[], succ=[0xbbd, 0xbcd]
    =================================
    0xb8f: vb8f = SLOAD vb8carg2
    0xb90: vb90(0x1) = CONST 
    0xb93: vb93(0x1) = CONST 
    0xb95: vb95 = AND vb93(0x1), vb8f
    0xb96: vb96 = ISZERO vb95
    0xb97: vb97(0x100) = CONST 
    0xb9a: vb9a = MUL vb97(0x100), vb96
    0xb9b: vb9b = SUB vb9a, vb90(0x1)
    0xb9c: vb9c = AND vb9b, vb8f
    0xb9d: vb9d(0x2) = CONST 
    0xba0: vba0 = DIV vb9c, vb9d(0x2)
    0xba2: vba2(0x0) = CONST 
    0xba4: MSTORE vba2(0x0), vb8carg2
    0xba5: vba5(0x20) = CONST 
    0xba7: vba7(0x0) = CONST 
    0xba9: vba9 = SHA3 vba7(0x0), vba5(0x20)
    0xbab: vbab(0x1f) = CONST 
    0xbad: vbad = ADD vbab(0x1f), vba0
    0xbae: vbae(0x20) = CONST 
    0xbb1: vbb1 = DIV vbad, vbae(0x20)
    0xbb3: vbb3 = ADD vba9, vbb1
    0xbb6: vbb6(0x1f) = CONST 
    0xbb8: vbb8 = LT vbb6(0x1f), vb8carg0
    0xbb9: vbb9(0xbcd) = CONST 
    0xbbc: JUMPI vbb9(0xbcd), vbb8

    Begin block 0xbbd
    prev=[0xb8c], succ=[0xbfa]
    =================================
    0xbbe: vbbe = MLOAD vb8carg1
    0xbbf: vbbf(0xff) = CONST 
    0xbc1: vbc1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vbbf(0xff)
    0xbc2: vbc2 = AND vbc1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vbbe
    0xbc5: vbc5 = ADD vb8carg0, vb8carg0
    0xbc6: vbc6 = OR vbc5, vbc2
    0xbc8: SSTORE vb8carg2, vbc6
    0xbc9: vbc9(0xbfa) = CONST 
    0xbcc: JUMP vbc9(0xbfa)

    Begin block 0xbfa
    prev=[0xbcd, 0xbdf, 0xbbd], succ=[0xd519]
    =================================
    0xbfa_0x1: vbfa_1 = PHI vba9, vbf4
    0xbfc: vbfc(0xd519) = CONST 
    0xc02: vc02(0xc0a) = CONST 
    0xc05: vc05_0 = CALLPRIVATE vc02(0xc0a), vbfa_1, vbb3, vbfc(0xd519)

    Begin block 0xd519
    prev=[0xbfa], succ=[]
    =================================
    0xd51c: RETURNPRIVATE vb8carg3, vb8carg2

    Begin block 0xbcd
    prev=[0xb8c], succ=[0xbdc, 0xbfa]
    =================================
    0xbd0: vbd0 = ADD vb8carg0, vb8carg0
    0xbd1: vbd1(0x1) = CONST 
    0xbd3: vbd3 = ADD vbd1(0x1), vbd0
    0xbd5: SSTORE vb8carg2, vbd3
    0xbd7: vbd7 = ISZERO vb8carg0
    0xbd8: vbd8(0xbfa) = CONST 
    0xbdb: JUMPI vbd8(0xbfa), vbd7

    Begin block 0xbdc
    prev=[0xbcd], succ=[0xbdf]
    =================================
    0xbde: vbde = ADD vb8carg1, vb8carg0
    0x5ebe: v5ebe(0xbdf) = CONST 
    0x5ede: JUMP v5ebe(0xbdf)

    Begin block 0xbdf
    prev=[0xbdc, 0xbe8], succ=[0xbe8, 0xbfa]
    =================================
    0xbdf_0x2: vbdf_2 = PHI vbef, vb8carg1
    0xbe2: vbe2 = GT vbde, vbdf_2
    0xbe3: vbe3 = ISZERO vbe2
    0xbe4: vbe4(0xbfa) = CONST 
    0xbe7: JUMPI vbe4(0xbfa), vbe3

    Begin block 0xbe8
    prev=[0xbdf], succ=[0xbdf]
    =================================
    0xbe8_0x1: vbe8_1 = PHI vba9, vbf4
    0xbe8_0x2: vbe8_2 = PHI vbef, vb8carg1
    0xbe9: vbe9 = MLOAD vbe8_2
    0xbeb: SSTORE vbe8_1, vbe9
    0xbed: vbed(0x20) = CONST 
    0xbef: vbef = ADD vbed(0x20), vbe8_2
    0xbf2: vbf2(0x1) = CONST 
    0xbf4: vbf4 = ADD vbf2(0x1), vbe8_1
    0xbf6: vbf6(0xbdf) = CONST 
    0xbf9: JUMP vbf6(0xbdf)

}

function 0xc0a(vc0aarg0, vc0aarg1, vc0aarg2) private {
    Begin block 0xc0a
    prev=[], succ=[0xd53c]
    =================================
    0xc0b: vc0b(0xd53c) = CONST 
    0x68be: v68be(0xc10) = CONST 
    0x68de: v68de_0 = CALLPRIVATE v68be(0xc10), vc0aarg0, vc0aarg1, vc0b(0xd53c)

    Begin block 0xd53c
    prev=[0xc0a], succ=[]
    =================================
    0xd53e: RETURNPRIVATE vc0aarg2, v68de_0

}

function 0xc10(vc10arg0, vc10arg1, vc10arg2) private {
    Begin block 0xc10
    prev=[0xc19], succ=[0xc19, 0xd55e]
    =================================
    0xc10_0x0: vc10_0 = PHI vc1f, vc10arg0
    0xc13: vc13 = GT vc10arg1, vc10_0
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15(0xd55e) = CONST 
    0xc18: JUMPI vc15(0xd55e), vc14

    Begin block 0xc19
    prev=[0xc10], succ=[0xc10]
    =================================
    0xc19: vc19(0x0) = CONST 
    0xc19_0x0: vc19_0 = PHI vc1f, vc10arg0
    0xc1c: SSTORE vc19_0, vc19(0x0)
    0xc1d: vc1d(0x1) = CONST 
    0xc1f: vc1f = ADD vc1d(0x1), vc19_0
    0xc20: vc20(0xc10) = CONST 
    0xc23: JUMP vc20(0xc10)

    Begin block 0xc10
    prev=[0xc19], succ=[0xc19, 0xd55e]
    =================================
    0xc10_0x0: vc10_0 = PHI vc1f, vc10arg0
    0xc13: vc13 = GT vc10arg1, vc10_0
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15(0xd55e) = CONST 
    0xc18: JUMPI vc15(0xd55e), vc14

    Begin block 0xd55e
    prev=[0xc10], succ=[]
    =================================
    0xd561: RETURNPRIVATE vc10arg2, vc10arg1

}

function fallback()() public {
    Begin block 0xd1dc
    prev=[], succ=[]
    =================================
    0xd1dd: STOP 

}

function realitycheck()() public {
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
    prev=[0xe7], succ=[0xd1fd]
    =================================
    0xf5: vf5(0xd1fd) = CONST 
    0xf8: vf8(0x373) = CONST 
    0xfb: vfb_0 = CALLPRIVATE vf8(0x373), vf5(0xd1fd)

    Begin block 0xd1fd
    prev=[0xf3], succ=[]
    =================================
    0xd1fe: vd1fe(0x40) = CONST 
    0xd201: vd201 = MLOAD vd1fe(0x40)
    0xd202: vd202(0x1) = CONST 
    0xd204: vd204(0xa0) = CONST 
    0xd206: vd206(0x2) = CONST 
    0xd208: vd208(0x10000000000000000000000000000000000000000) = EXP vd206(0x2), vd204(0xa0)
    0xd209: vd209(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd208(0x10000000000000000000000000000000000000000), vd202(0x1)
    0xd20c: vd20c = AND vfb_0, vd209(0xffffffffffffffffffffffffffffffffffffffff)
    0xd20e: MSTORE vd201, vd20c
    0xd20f: vd20f = MLOAD vd1fe(0x40)
    0xd213: vd213 = SUB vd201, vd20f
    0xd214: vd214(0x20) = CONST 
    0xd216: vd216 = ADD vd214(0x20), vd213
    0xd218: RETURN vd20f, vd216

}

