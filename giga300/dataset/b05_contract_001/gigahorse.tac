// ---- Gigahorse recovered facts ----
// Contract: b05_contract_001
// Public functions (19):
//   beneficiary()  [0x38af3eed]
//   changeBeneficiary(address)  [0xdc070657]
//   changeDomainOwner(address)  [0x22270644]
//   defaultResolver()  [0x828eab0e]
//   fallback()  [0x00000000]
//   myRootNode()  [0xf935514a]
//   namefee()  [0x7fe636ce]
//   namekeyfee()  [0x7d530aca]
//   registerLabel(string,address)  [0xd1f1321c]
//   registerLabelAndKey(string,bytes32,bytes32,address)  [0x2bf7a930]
//   registerTopic(string,address)  [0x428201f5]
//   setNameFee(uint256)  [0x9f58c2a1]
//   setNameKeyFee(uint256)  [0x1ca19337]
//   setResolver(address)  [0x4e543b26]
//   setTopicFee(uint256)  [0xa443fcb8]
//   sweepEther()  [0x90ec71bd]
//   sweepToken(address)  [0x1be19560]
//   theENS()  [0x30cbcd85]
//   topicfee()  [0xcfe6766b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (5):
//   changeBeneficiary(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setNameFee(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setNameKeyFee(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setResolver(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setTopicFee(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x23f70]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xcd70: vcd70(0x23f70) = CONST 
    0xcd90: JUMPI vcd70(0x23f70), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x95]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x7fe636ce) = CONST 
    0x19: v19 = GT v14(0x7fe636ce), v12
    0x1a: v1a(0x95) = CONST 
    0x1d: JUMPI v1a(0x95), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x64]
    =================================
    0x1f: v1f(0xa443fcb8) = CONST 
    0x24: v24 = GT v1f(0xa443fcb8), v12
    0x25: v25(0x64) = CONST 
    0x28: JUMPI v25(0x64), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x20d70]
    =================================
    0x2a: v2a(0xa443fcb8) = CONST 
    0x2f: v2f = EQ v2a(0xa443fcb8), v12
    0xd770: vd770(0x20d70) = CONST 
    0xd790: JUMPI vd770(0x20d70), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x21770]
    =================================
    0x35: v35(0xcfe6766b) = CONST 
    0x3a: v3a = EQ v35(0xcfe6766b), v12
    0xe170: ve170(0x21770) = CONST 
    0xe190: JUMPI ve170(0x21770), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x22170]
    =================================
    0x40: v40(0xd1f1321c) = CONST 
    0x45: v45 = EQ v40(0xd1f1321c), v12
    0xeb70: veb70(0x22170) = CONST 
    0xeb90: JUMPI veb70(0x22170), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x22b70]
    =================================
    0x4b: v4b(0xdc070657) = CONST 
    0x50: v50 = EQ v4b(0xdc070657), v12
    0xf570: vf570(0x22b70) = CONST 
    0xf590: JUMPI vf570(0x22b70), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x23570]
    =================================
    0x56: v56(0xf935514a) = CONST 
    0x5b: v5b = EQ v56(0xf935514a), v12
    0xff70: vff70(0x23570) = CONST 
    0xff90: JUMPI vff70(0x23570), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6385]
    =================================
    0x60: v60(0x6385) = CONST 
    0x63: JUMP v60(0x6385)

    Begin block 0x6385
    prev=[0x60], succ=[]
    =================================
    0x6386: STOP 

    Begin block 0x23570
    prev=[0x55], succ=[]
    =================================
    0x23590: v23590(0x48d) = CONST 
    0x235b0: CALLPRIVATE v23590(0x48d)

    Begin block 0x22b70
    prev=[0x4a], succ=[]
    =================================
    0x22b90: v22b90(0x45a) = CONST 
    0x22bb0: CALLPRIVATE v22b90(0x45a)

    Begin block 0x22170
    prev=[0x3f], succ=[]
    =================================
    0x22190: v22190(0x3e1) = CONST 
    0x221b0: CALLPRIVATE v22190(0x3e1)

    Begin block 0x21770
    prev=[0x34], succ=[]
    =================================
    0x21790: v21790(0x3cc) = CONST 
    0x217b0: CALLPRIVATE v21790(0x3cc)

    Begin block 0x20d70
    prev=[0x29], succ=[]
    =================================
    0x20d90: v20d90(0x3a2) = CONST 
    0x20db0: CALLPRIVATE v20d90(0x3a2)

    Begin block 0x64
    prev=[0x1e], succ=[0x70, 0x1e570]
    =================================
    0x66: v66(0x7fe636ce) = CONST 
    0x6b: v6b = EQ v66(0x7fe636ce), v12
    0x10970: v10970(0x1e570) = CONST 
    0x10990: JUMPI v10970(0x1e570), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x1ef70]
    =================================
    0x71: v71(0x828eab0e) = CONST 
    0x76: v76 = EQ v71(0x828eab0e), v12
    0x11370: v11370(0x1ef70) = CONST 
    0x11390: JUMPI v11370(0x1ef70), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x1f970]
    =================================
    0x7c: v7c(0x90ec71bd) = CONST 
    0x81: v81 = EQ v7c(0x90ec71bd), v12
    0x11d70: v11d70(0x1f970) = CONST 
    0x11d90: JUMPI v11d70(0x1f970), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x20370]
    =================================
    0x87: v87(0x9f58c2a1) = CONST 
    0x8c: v8c = EQ v87(0x9f58c2a1), v12
    0x12770: v12770(0x20370) = CONST 
    0x12790: JUMPI v12770(0x20370), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x63a6]
    =================================
    0x91: v91(0x63a6) = CONST 
    0x94: JUMP v91(0x63a6)

    Begin block 0x63a6
    prev=[0x91], succ=[]
    =================================
    0x63a7: STOP 

    Begin block 0x20370
    prev=[0x86], succ=[]
    =================================
    0x20390: v20390(0x378) = CONST 
    0x203b0: CALLPRIVATE v20390(0x378)

    Begin block 0x1f970
    prev=[0x7b], succ=[]
    =================================
    0x1f990: v1f990(0x363) = CONST 
    0x1f9b0: CALLPRIVATE v1f990(0x363)

    Begin block 0x1ef70
    prev=[0x70], succ=[]
    =================================
    0x1ef90: v1ef90(0x34e) = CONST 
    0x1efb0: CALLPRIVATE v1ef90(0x34e)

    Begin block 0x1e570
    prev=[0x64], succ=[]
    =================================
    0x1e590: v1e590(0x339) = CONST 
    0x1e5b0: CALLPRIVATE v1e590(0x339)

    Begin block 0x95
    prev=[0xd], succ=[0xa1, 0xdc]
    =================================
    0x97: v97(0x30cbcd85) = CONST 
    0x9c: v9c = GT v97(0x30cbcd85), v12
    0x9d: v9d(0xdc) = CONST 
    0xa0: JUMPI v9d(0xdc), v9c

    Begin block 0xa1
    prev=[0x95], succ=[0xac, 0x1b370]
    =================================
    0xa2: va2(0x30cbcd85) = CONST 
    0xa7: va7 = EQ va2(0x30cbcd85), v12
    0x13170: v13170(0x1b370) = CONST 
    0x13190: JUMPI v13170(0x1b370), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x1bd70]
    =================================
    0xad: vad(0x38af3eed) = CONST 
    0xb2: vb2 = EQ vad(0x38af3eed), v12
    0x13b70: v13b70(0x1bd70) = CONST 
    0x13b90: JUMPI v13b70(0x1bd70), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x1c770]
    =================================
    0xb8: vb8(0x428201f5) = CONST 
    0xbd: vbd = EQ vb8(0x428201f5), v12
    0x14570: v14570(0x1c770) = CONST 
    0x14590: JUMPI v14570(0x1c770), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x1d170]
    =================================
    0xc3: vc3(0x4e543b26) = CONST 
    0xc8: vc8 = EQ vc3(0x4e543b26), v12
    0x14f70: v14f70(0x1d170) = CONST 
    0x14f90: JUMPI v14f70(0x1d170), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x1db70]
    =================================
    0xce: vce(0x7d530aca) = CONST 
    0xd3: vd3 = EQ vce(0x7d530aca), v12
    0x15970: v15970(0x1db70) = CONST 
    0x15990: JUMPI v15970(0x1db70), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[0x63c7]
    =================================
    0xd8: vd8(0x63c7) = CONST 
    0xdb: JUMP vd8(0x63c7)

    Begin block 0x63c7
    prev=[0xd8], succ=[]
    =================================
    0x63c8: STOP 

    Begin block 0x1db70
    prev=[0xcd], succ=[]
    =================================
    0x1db90: v1db90(0x312) = CONST 
    0x1dbb0: CALLPRIVATE v1db90(0x312)

    Begin block 0x1d170
    prev=[0xc2], succ=[]
    =================================
    0x1d190: v1d190(0x2df) = CONST 
    0x1d1b0: CALLPRIVATE v1d190(0x2df)

    Begin block 0x1c770
    prev=[0xb7], succ=[]
    =================================
    0x1c790: v1c790(0x266) = CONST 
    0x1c7b0: CALLPRIVATE v1c790(0x266)

    Begin block 0x1bd70
    prev=[0xac], succ=[]
    =================================
    0x1bd90: v1bd90(0x251) = CONST 
    0x1bdb0: CALLPRIVATE v1bd90(0x251)

    Begin block 0x1b370
    prev=[0xa1], succ=[]
    =================================
    0x1b390: v1b390(0x220) = CONST 
    0x1b3b0: CALLPRIVATE v1b390(0x220)

    Begin block 0xdc
    prev=[0x95], succ=[0xe8, 0x18b70]
    =================================
    0xde: vde(0x1be19560) = CONST 
    0xe3: ve3 = EQ vde(0x1be19560), v12
    0x16370: v16370(0x18b70) = CONST 
    0x16390: JUMPI v16370(0x18b70), ve3

    Begin block 0xe8
    prev=[0xdc], succ=[0xf3, 0x19570]
    =================================
    0xe9: ve9(0x1ca19337) = CONST 
    0xee: vee = EQ ve9(0x1ca19337), v12
    0x16d70: v16d70(0x19570) = CONST 
    0x16d90: JUMPI v16d70(0x19570), vee

    Begin block 0xf3
    prev=[0xe8], succ=[0xfe, 0x19f70]
    =================================
    0xf4: vf4(0x22270644) = CONST 
    0xf9: vf9 = EQ vf4(0x22270644), v12
    0x17770: v17770(0x19f70) = CONST 
    0x17790: JUMPI v17770(0x19f70), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x109, 0x1a970]
    =================================
    0xff: vff(0x2bf7a930) = CONST 
    0x104: v104 = EQ vff(0x2bf7a930), v12
    0x18170: v18170(0x1a970) = CONST 
    0x18190: JUMPI v18170(0x1a970), v104

    Begin block 0x109
    prev=[0xfe], succ=[]
    =================================
    0x10a: STOP 

    Begin block 0x1a970
    prev=[0xfe], succ=[]
    =================================
    0x1a990: v1a990(0x19b) = CONST 
    0x1a9b0: CALLPRIVATE v1a990(0x19b)

    Begin block 0x19f70
    prev=[0xf3], succ=[]
    =================================
    0x19f90: v19f90(0x168) = CONST 
    0x19fb0: CALLPRIVATE v19f90(0x168)

    Begin block 0x19570
    prev=[0xe8], succ=[]
    =================================
    0x19590: v19590(0x13e) = CONST 
    0x195b0: CALLPRIVATE v19590(0x13e)

    Begin block 0x18b70
    prev=[0xdc], succ=[]
    =================================
    0x18b90: v18b90(0x10b) = CONST 
    0x18bb0: CALLPRIVATE v18b90(0x10b)

    Begin block 0x23f70
    prev=[0x0], succ=[]
    =================================
    0x23f90: v23f90(0x6364) = CONST 
    0x23fb0: CALLPRIVATE v23f90(0x6364)

}

function sweepToken(address)() public {
    Begin block 0x10b
    prev=[], succ=[0x113, 0x117]
    =================================
    0x10c: v10c = CALLVALUE 
    0x10e: v10e = ISZERO v10c
    0x10f: v10f(0x117) = CONST 
    0x112: JUMPI v10f(0x117), v10e

    Begin block 0x113
    prev=[0x10b], succ=[]
    =================================
    0x113: v113(0x0) = CONST 
    0x116: REVERT v113(0x0), v113(0x0)

    Begin block 0x117
    prev=[0x10b], succ=[0x12a, 0x12e]
    =================================
    0x119: v119(0x63e8) = CONST 
    0x11c: v11c(0x4) = CONST 
    0x11f: v11f = CALLDATASIZE 
    0x120: v120 = SUB v11f, v11c(0x4)
    0x121: v121(0x20) = CONST 
    0x124: v124 = LT v120, v121(0x20)
    0x125: v125 = ISZERO v124
    0x126: v126(0x12e) = CONST 
    0x129: JUMPI v126(0x12e), v125

    Begin block 0x12a
    prev=[0x117], succ=[]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12d: REVERT v12a(0x0), v12a(0x0)

    Begin block 0x12e
    prev=[0x117], succ=[0x63e8]
    =================================
    0x130: v130 = CALLDATALOAD v11c(0x4)
    0x131: v131(0x1) = CONST 
    0x133: v133(0x1) = CONST 
    0x135: v135(0xa0) = CONST 
    0x137: v137(0x10000000000000000000000000000000000000000) = SHL v135(0xa0), v133(0x1)
    0x138: v138(0xffffffffffffffffffffffffffffffffffffffff) = SUB v137(0x10000000000000000000000000000000000000000), v131(0x1)
    0x139: v139 = AND v138(0xffffffffffffffffffffffffffffffffffffffff), v130
    0x13a: v13a(0x4a2) = CONST 
    0x13d: CALLPRIVATE v13a(0x4a2), v139, v119(0x63e8)

    Begin block 0x63e8
    prev=[0x12e], succ=[]
    =================================
    0x63e9: STOP 

}

function setNameKeyFee(uint256)() public {
    Begin block 0x13e
    prev=[], succ=[0x146, 0x14a]
    =================================
    0x13f: v13f = CALLVALUE 
    0x141: v141 = ISZERO v13f
    0x142: v142(0x14a) = CONST 
    0x145: JUMPI v142(0x14a), v141

    Begin block 0x146
    prev=[0x13e], succ=[]
    =================================
    0x146: v146(0x0) = CONST 
    0x149: REVERT v146(0x0), v146(0x0)

    Begin block 0x14a
    prev=[0x13e], succ=[0x15d, 0x161]
    =================================
    0x14c: v14c(0x6409) = CONST 
    0x14f: v14f(0x4) = CONST 
    0x152: v152 = CALLDATASIZE 
    0x153: v153 = SUB v152, v14f(0x4)
    0x154: v154(0x20) = CONST 
    0x157: v157 = LT v153, v154(0x20)
    0x158: v158 = ISZERO v157
    0x159: v159(0x161) = CONST 
    0x15c: JUMPI v159(0x161), v158

    Begin block 0x15d
    prev=[0x14a], succ=[]
    =================================
    0x15d: v15d(0x0) = CONST 
    0x160: REVERT v15d(0x0), v15d(0x0)

    Begin block 0x161
    prev=[0x14a], succ=[0x5a6]
    =================================
    0x163: v163 = CALLDATALOAD v14f(0x4)
    0x164: v164(0x5a6) = CONST 
    0x167: JUMP v164(0x5a6)

    Begin block 0x5a6
    prev=[0x161], succ=[0x5b9, 0x5bd]
    =================================
    0x5a7: v5a7(0x3) = CONST 
    0x5a9: v5a9 = SLOAD v5a7(0x3)
    0x5aa: v5aa(0x1) = CONST 
    0x5ac: v5ac(0x1) = CONST 
    0x5ae: v5ae(0xa0) = CONST 
    0x5b0: v5b0(0x10000000000000000000000000000000000000000) = SHL v5ae(0xa0), v5ac(0x1)
    0x5b1: v5b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b0(0x10000000000000000000000000000000000000000), v5aa(0x1)
    0x5b2: v5b2 = AND v5b1(0xffffffffffffffffffffffffffffffffffffffff), v5a9
    0x5b3: v5b3 = CALLER 
    0x5b4: v5b4 = EQ v5b3, v5b2
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x5a6], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x5a6], succ=[0x6409]
    =================================
    0x5be: v5be(0x5) = CONST 
    0x5c0: SSTORE v5be(0x5), v163
    0x5c1: JUMP v14c(0x6409)

    Begin block 0x6409
    prev=[0x5bd], succ=[]
    =================================
    0x640a: STOP 

}

function changeDomainOwner(address)() public {
    Begin block 0x168
    prev=[], succ=[0x170, 0x174]
    =================================
    0x169: v169 = CALLVALUE 
    0x16b: v16b = ISZERO v169
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x168], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x168], succ=[0x187, 0x18b]
    =================================
    0x176: v176(0x642a) = CONST 
    0x179: v179(0x4) = CONST 
    0x17c: v17c = CALLDATASIZE 
    0x17d: v17d = SUB v17c, v179(0x4)
    0x17e: v17e(0x20) = CONST 
    0x181: v181 = LT v17d, v17e(0x20)
    0x182: v182 = ISZERO v181
    0x183: v183(0x18b) = CONST 
    0x186: JUMPI v183(0x18b), v182

    Begin block 0x187
    prev=[0x174], succ=[]
    =================================
    0x187: v187(0x0) = CONST 
    0x18a: REVERT v187(0x0), v187(0x0)

    Begin block 0x18b
    prev=[0x174], succ=[0x642a]
    =================================
    0x18d: v18d = CALLDATALOAD v179(0x4)
    0x18e: v18e(0x1) = CONST 
    0x190: v190(0x1) = CONST 
    0x192: v192(0xa0) = CONST 
    0x194: v194(0x10000000000000000000000000000000000000000) = SHL v192(0xa0), v190(0x1)
    0x195: v195(0xffffffffffffffffffffffffffffffffffffffff) = SUB v194(0x10000000000000000000000000000000000000000), v18e(0x1)
    0x196: v196 = AND v195(0xffffffffffffffffffffffffffffffffffffffff), v18d
    0x197: v197(0x5c2) = CONST 
    0x19a: CALLPRIVATE v197(0x5c2), v196, v176(0x642a)

    Begin block 0x642a
    prev=[0x18b], succ=[]
    =================================
    0x642b: STOP 

}

function registerLabelAndKey(string,bytes32,bytes32,address)() public {
    Begin block 0x19b
    prev=[], succ=[0x1ad, 0x1b1]
    =================================
    0x19c: v19c(0x644b) = CONST 
    0x19f: v19f(0x4) = CONST 
    0x1a2: v1a2 = CALLDATASIZE 
    0x1a3: v1a3 = SUB v1a2, v19f(0x4)
    0x1a4: v1a4(0x80) = CONST 
    0x1a7: v1a7 = LT v1a3, v1a4(0x80)
    0x1a8: v1a8 = ISZERO v1a7
    0x1a9: v1a9(0x1b1) = CONST 
    0x1ac: JUMPI v1a9(0x1b1), v1a8

    Begin block 0x1ad
    prev=[0x19b], succ=[]
    =================================
    0x1ad: v1ad(0x0) = CONST 
    0x1b0: REVERT v1ad(0x0), v1ad(0x0)

    Begin block 0x1b1
    prev=[0x19b], succ=[0x1c8, 0x1cc]
    =================================
    0x1b3: v1b3 = ADD v19f(0x4), v1a3
    0x1b5: v1b5(0x20) = CONST 
    0x1b8: v1b8 = ADD v19f(0x4), v1b5(0x20)
    0x1ba: v1ba = CALLDATALOAD v19f(0x4)
    0x1bb: v1bb(0x100000000) = CONST 
    0x1c2: v1c2 = GT v1ba, v1bb(0x100000000)
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1b1], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1b1], succ=[0x1da, 0x1de]
    =================================
    0x1ce: v1ce = ADD v19f(0x4), v1ba
    0x1d0: v1d0(0x20) = CONST 
    0x1d3: v1d3 = ADD v1ce, v1d0(0x20)
    0x1d4: v1d4 = GT v1d3, v1b3
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1cc], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1cc], succ=[0x1fc, 0x200]
    =================================
    0x1e0: v1e0 = CALLDATALOAD v1ce
    0x1e2: v1e2(0x20) = CONST 
    0x1e4: v1e4 = ADD v1e2(0x20), v1ce
    0x1e7: v1e7(0x1) = CONST 
    0x1ea: v1ea = MUL v1e0, v1e7(0x1)
    0x1ec: v1ec = ADD v1e4, v1ea
    0x1ed: v1ed = GT v1ec, v1b3
    0x1ee: v1ee(0x100000000) = CONST 
    0x1f5: v1f5 = GT v1e0, v1ee(0x100000000)
    0x1f6: v1f6 = OR v1f5, v1ed
    0x1f7: v1f7 = ISZERO v1f6
    0x1f8: v1f8(0x200) = CONST 
    0x1fb: JUMPI v1f8(0x200), v1f7

    Begin block 0x1fc
    prev=[0x1de], succ=[]
    =================================
    0x1fc: v1fc(0x0) = CONST 
    0x1ff: REVERT v1fc(0x0), v1fc(0x0)

    Begin block 0x200
    prev=[0x1de], succ=[0x647]
    =================================
    0x207: v207 = CALLDATALOAD v1b8
    0x209: v209(0x20) = CONST 
    0x20c: v20c = ADD v1b8, v209(0x20)
    0x20d: v20d = CALLDATALOAD v20c
    0x20f: v20f(0x40) = CONST 
    0x211: v211 = ADD v20f(0x40), v1b8
    0x212: v212 = CALLDATALOAD v211
    0x213: v213(0x1) = CONST 
    0x215: v215(0x1) = CONST 
    0x217: v217(0xa0) = CONST 
    0x219: v219(0x10000000000000000000000000000000000000000) = SHL v217(0xa0), v215(0x1)
    0x21a: v21a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v219(0x10000000000000000000000000000000000000000), v213(0x1)
    0x21b: v21b = AND v21a(0xffffffffffffffffffffffffffffffffffffffff), v212
    0x21c: v21c(0x647) = CONST 
    0x21f: JUMP v21c(0x647)

    Begin block 0x647
    prev=[0x200], succ=[0x652, 0x656]
    =================================
    0x648: v648(0x5) = CONST 
    0x64a: v64a = SLOAD v648(0x5)
    0x64b: v64b = CALLVALUE 
    0x64c: v64c = LT v64b, v64a
    0x64d: v64d = ISZERO v64c
    0x64e: v64e(0x656) = CONST 
    0x651: JUMPI v64e(0x656), v64d

    Begin block 0x652
    prev=[0x647], succ=[]
    =================================
    0x652: v652(0x0) = CONST 
    0x655: REVERT v652(0x0), v652(0x0)

    Begin block 0x656
    prev=[0x647], succ=[0x699]
    =================================
    0x657: v657(0x0) = CONST 
    0x659: v659(0x699) = CONST 
    0x660: v660(0x1f) = CONST 
    0x662: v662 = ADD v660(0x1f), v1e0
    0x663: v663(0x20) = CONST 
    0x667: v667 = DIV v662, v663(0x20)
    0x668: v668 = MUL v667, v663(0x20)
    0x669: v669(0x20) = CONST 
    0x66b: v66b = ADD v669(0x20), v668
    0x66c: v66c(0x40) = CONST 
    0x66e: v66e = MLOAD v66c(0x40)
    0x671: v671 = ADD v66e, v66b
    0x672: v672(0x40) = CONST 
    0x674: MSTORE v672(0x40), v671
    0x67c: MSTORE v66e, v1e0
    0x67d: v67d(0x20) = CONST 
    0x67f: v67f = ADD v67d(0x20), v66e
    0x685: CALLDATACOPY v67f, v1e4, v1e0
    0x686: v686(0x0) = CONST 
    0x689: v689 = ADD v67f, v1e0
    0x68d: MSTORE v689, v686(0x0)
    0x692: v692(0xbd5) = CONST 
    0x698: v698_0 = CALLPRIVATE v692(0xbd5), v21b, v66e, v659(0x699)

    Begin block 0x699
    prev=[0x656], succ=[0x6ef]
    =================================
    0x69a: v69a(0x1) = CONST 
    0x69c: v69c = SLOAD v69a(0x1)
    0x69d: v69d(0x40) = CONST 
    0x6a0: v6a0 = MLOAD v69d(0x40)
    0x6a1: v6a1(0x20) = CONST 
    0x6a3: v6a3(0x1f) = CONST 
    0x6a6: v6a6 = ADD v1e0, v6a3(0x1f)
    0x6a9: v6a9 = DIV v6a6, v6a1(0x20)
    0x6ab: v6ab = MUL v6a1(0x20), v6a9
    0x6ad: v6ad = ADD v6a0, v6ab
    0x6af: v6af = ADD v6a1(0x20), v6ad
    0x6b2: MSTORE v69d(0x40), v6af
    0x6b5: MSTORE v6a0, v1e0
    0x6b9: v6b9(0x1) = CONST 
    0x6bb: v6bb(0x1) = CONST 
    0x6bd: v6bd(0xa0) = CONST 
    0x6bf: v6bf(0x10000000000000000000000000000000000000000) = SHL v6bd(0xa0), v6bb(0x1)
    0x6c0: v6c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6bf(0x10000000000000000000000000000000000000000), v6b9(0x1)
    0x6c3: v6c3 = AND v69c, v6c0(0xffffffffffffffffffffffffffffffffffffffff)
    0x6c5: v6c5(0x29cd62ea) = CONST 
    0x6cb: v6cb(0x6ef) = CONST 
    0x6d7: v6d7 = ADD v6a0, v6a1(0x20)
    0x6dd: CALLDATACOPY v6d7, v1e4, v1e0
    0x6de: v6de(0x0) = CONST 
    0x6e1: v6e1 = ADD v6d7, v1e0
    0x6e5: MSTORE v6e1, v6de(0x0)
    0x6e7: v6e7(0xdeb) = CONST 
    0x6ee: v6ee_0 = CALLPRIVATE v6e7(0xdeb), v6a0, v6cb(0x6ef)

    Begin block 0x6ef
    prev=[0x699], succ=[0x731, 0x735]
    =================================
    0x6f2: v6f2(0x40) = CONST 
    0x6f4: v6f4 = MLOAD v6f2(0x40)
    0x6f6: v6f6(0xffffffff) = CONST 
    0x6fb: v6fb = AND v6f6(0xffffffff), v6c5(0x29cd62ea)
    0x6fc: v6fc(0xe0) = CONST 
    0x6fe: v6fe = SHL v6fc(0xe0), v6fb
    0x700: MSTORE v6f4, v6fe
    0x701: v701(0x4) = CONST 
    0x703: v703 = ADD v701(0x4), v6f4
    0x707: MSTORE v703, v6ee_0
    0x708: v708(0x20) = CONST 
    0x70a: v70a = ADD v708(0x20), v703
    0x70d: MSTORE v70a, v207
    0x70e: v70e(0x20) = CONST 
    0x710: v710 = ADD v70e(0x20), v70a
    0x713: MSTORE v710, v20d
    0x714: v714(0x20) = CONST 
    0x716: v716 = ADD v714(0x20), v710
    0x71c: v71c(0x0) = CONST 
    0x71e: v71e(0x40) = CONST 
    0x720: v720 = MLOAD v71e(0x40)
    0x723: v723 = SUB v716, v720
    0x725: v725(0x0) = CONST 
    0x729: v729 = EXTCODESIZE v6c3
    0x72a: v72a = ISZERO v729
    0x72c: v72c = ISZERO v72a
    0x72d: v72d(0x735) = CONST 
    0x730: JUMPI v72d(0x735), v72c

    Begin block 0x731
    prev=[0x6ef], succ=[]
    =================================
    0x731: v731(0x0) = CONST 
    0x734: REVERT v731(0x0), v731(0x0)

    Begin block 0x735
    prev=[0x6ef], succ=[0x740, 0x749]
    =================================
    0x737: v737 = GAS 
    0x738: v738 = CALL v737, v6c3, v725(0x0), v720, v723, v720, v71c(0x0)
    0x739: v739 = ISZERO v738
    0x73b: v73b = ISZERO v739
    0x73c: v73c(0x749) = CONST 
    0x73f: JUMPI v73c(0x749), v73b

    Begin block 0x740
    prev=[0x735], succ=[]
    =================================
    0x740: v740 = RETURNDATASIZE 
    0x741: v741(0x0) = CONST 
    0x744: RETURNDATACOPY v741(0x0), v741(0x0), v740
    0x745: v745 = RETURNDATASIZE 
    0x746: v746(0x0) = CONST 
    0x748: REVERT v746(0x0), v745

    Begin block 0x749
    prev=[0x735], succ=[0x7a5, 0x7a9]
    =================================
    0x74c: v74c(0x0) = CONST 
    0x74f: v74f = SLOAD v74c(0x0)
    0x750: v750(0x2) = CONST 
    0x752: v752 = SLOAD v750(0x2)
    0x753: v753(0x40) = CONST 
    0x756: v756 = MLOAD v753(0x40)
    0x757: v757(0x6ab5923) = CONST 
    0x75c: v75c(0xe0) = CONST 
    0x75e: v75e(0x6ab592300000000000000000000000000000000000000000000000000000000) = SHL v75c(0xe0), v757(0x6ab5923)
    0x760: MSTORE v756, v75e(0x6ab592300000000000000000000000000000000000000000000000000000000)
    0x761: v761(0x4) = CONST 
    0x764: v764 = ADD v756, v761(0x4)
    0x768: MSTORE v764, v752
    0x769: v769(0x24) = CONST 
    0x76c: v76c = ADD v756, v769(0x24)
    0x76f: MSTORE v76c, v698_0
    0x770: v770(0x1) = CONST 
    0x772: v772(0x1) = CONST 
    0x774: v774(0xa0) = CONST 
    0x776: v776(0x10000000000000000000000000000000000000000) = SHL v774(0xa0), v772(0x1)
    0x777: v777(0xffffffffffffffffffffffffffffffffffffffff) = SUB v776(0x10000000000000000000000000000000000000000), v770(0x1)
    0x77a: v77a = AND v777(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x77b: v77b(0x44) = CONST 
    0x77e: v77e = ADD v756, v77b(0x44)
    0x77f: MSTORE v77e, v77a
    0x781: v781 = MLOAD v753(0x40)
    0x783: v783 = AND v74f, v777(0xffffffffffffffffffffffffffffffffffffffff)
    0x786: v786(0x6ab5923) = CONST 
    0x78d: v78d(0x64) = CONST 
    0x791: v791 = ADD v756, v78d(0x64)
    0x797: v797 = SUB v756, v781
    0x798: v798 = ADD v797, v78d(0x64)
    0x79d: v79d = EXTCODESIZE v783
    0x79e: v79e = ISZERO v79d
    0x7a0: v7a0 = ISZERO v79e
    0x7a1: v7a1(0x7a9) = CONST 
    0x7a4: JUMPI v7a1(0x7a9), v7a0

    Begin block 0x7a5
    prev=[0x749], succ=[]
    =================================
    0x7a5: v7a5(0x0) = CONST 
    0x7a8: REVERT v7a5(0x0), v7a5(0x0)

    Begin block 0x7a9
    prev=[0x749], succ=[0x7b4, 0x7bd]
    =================================
    0x7ab: v7ab = GAS 
    0x7ac: v7ac = CALL v7ab, v783, v74c(0x0), v781, v798, v781, v74c(0x0)
    0x7ad: v7ad = ISZERO v7ac
    0x7af: v7af = ISZERO v7ad
    0x7b0: v7b0(0x7bd) = CONST 
    0x7b3: JUMPI v7b0(0x7bd), v7af

    Begin block 0x7b4
    prev=[0x7a9], succ=[]
    =================================
    0x7b4: v7b4 = RETURNDATASIZE 
    0x7b5: v7b5(0x0) = CONST 
    0x7b8: RETURNDATACOPY v7b5(0x0), v7b5(0x0), v7b4
    0x7b9: v7b9 = RETURNDATASIZE 
    0x7ba: v7ba(0x0) = CONST 
    0x7bc: REVERT v7ba(0x0), v7b9

    Begin block 0x7bd
    prev=[0x7a9], succ=[0x644b]
    =================================
    0x7c3: v7c3(0x1) = CONST 
    0x7c5: v7c5(0x1) = CONST 
    0x7c7: v7c7(0xa0) = CONST 
    0x7c9: v7c9(0x10000000000000000000000000000000000000000) = SHL v7c7(0xa0), v7c5(0x1)
    0x7ca: v7ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c9(0x10000000000000000000000000000000000000000), v7c3(0x1)
    0x7cb: v7cb = AND v7ca(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x7cc: v7cc(0x284d6808b4bd9db37bbb871c0e8b9c1e416fcefc2e0778a25e9d87f8fcd0407f) = CONST 
    0x7ef: v7ef(0x40) = CONST 
    0x7f1: v7f1 = MLOAD v7ef(0x40)
    0x7f4: v7f4(0x20) = CONST 
    0x7f6: v7f6 = ADD v7f4(0x20), v7f1
    0x7f9: v7f9 = SUB v7f6, v7f1
    0x7fb: MSTORE v7f1, v7f9
    0x801: MSTORE v7f6, v1e0
    0x802: v802(0x20) = CONST 
    0x804: v804 = ADD v802(0x20), v7f6
    0x80a: CALLDATACOPY v804, v1e4, v1e0
    0x80b: v80b(0x0) = CONST 
    0x80f: v80f = ADD v1e0, v804
    0x810: MSTORE v80f, v80b(0x0)
    0x811: v811(0x40) = CONST 
    0x813: v813 = MLOAD v811(0x40)
    0x814: v814(0x1f) = CONST 
    0x818: v818 = ADD v1e0, v814(0x1f)
    0x819: v819(0x1f) = CONST 
    0x81b: v81b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v819(0x1f)
    0x81c: v81c = AND v81b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v818
    0x81f: v81f = ADD v804, v81c
    0x822: v822 = SUB v81f, v813
    0x82b: LOG2 v813, v822, v7cc(0x284d6808b4bd9db37bbb871c0e8b9c1e416fcefc2e0778a25e9d87f8fcd0407f), v7cb
    0x832: JUMP v19c(0x644b)

    Begin block 0x644b
    prev=[0x7bd], succ=[]
    =================================
    0x644c: STOP 

}

function theENS()() public {
    Begin block 0x220
    prev=[], succ=[0x228, 0x22c]
    =================================
    0x221: v221 = CALLVALUE 
    0x223: v223 = ISZERO v221
    0x224: v224(0x22c) = CONST 
    0x227: JUMPI v224(0x22c), v223

    Begin block 0x228
    prev=[0x220], succ=[]
    =================================
    0x228: v228(0x0) = CONST 
    0x22b: REVERT v228(0x0), v228(0x0)

    Begin block 0x22c
    prev=[0x220], succ=[0x833]
    =================================
    0x22e: v22e(0x646c) = CONST 
    0x231: v231(0x833) = CONST 
    0x234: JUMP v231(0x833)

    Begin block 0x833
    prev=[0x22c], succ=[0x646c]
    =================================
    0x834: v834(0x0) = CONST 
    0x836: v836 = SLOAD v834(0x0)
    0x837: v837(0x1) = CONST 
    0x839: v839(0x1) = CONST 
    0x83b: v83b(0xa0) = CONST 
    0x83d: v83d(0x10000000000000000000000000000000000000000) = SHL v83b(0xa0), v839(0x1)
    0x83e: v83e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83d(0x10000000000000000000000000000000000000000), v837(0x1)
    0x83f: v83f = AND v83e(0xffffffffffffffffffffffffffffffffffffffff), v836
    0x841: JUMP v22e(0x646c)

    Begin block 0x646c
    prev=[0x833], succ=[]
    =================================
    0x646d: v646d(0x40) = CONST 
    0x6470: v6470 = MLOAD v646d(0x40)
    0x6471: v6471(0x1) = CONST 
    0x6473: v6473(0x1) = CONST 
    0x6475: v6475(0xa0) = CONST 
    0x6477: v6477(0x10000000000000000000000000000000000000000) = SHL v6475(0xa0), v6473(0x1)
    0x6478: v6478(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6477(0x10000000000000000000000000000000000000000), v6471(0x1)
    0x647b: v647b = AND v83f, v6478(0xffffffffffffffffffffffffffffffffffffffff)
    0x647d: MSTORE v6470, v647b
    0x647e: v647e = MLOAD v646d(0x40)
    0x6482: v6482 = SUB v6470, v647e
    0x6483: v6483(0x20) = CONST 
    0x6485: v6485 = ADD v6483(0x20), v6482
    0x6487: RETURN v647e, v6485

}

function beneficiary()() public {
    Begin block 0x251
    prev=[], succ=[0x259, 0x25d]
    =================================
    0x252: v252 = CALLVALUE 
    0x254: v254 = ISZERO v252
    0x255: v255(0x25d) = CONST 
    0x258: JUMPI v255(0x25d), v254

    Begin block 0x259
    prev=[0x251], succ=[]
    =================================
    0x259: v259(0x0) = CONST 
    0x25c: REVERT v259(0x0), v259(0x0)

    Begin block 0x25d
    prev=[0x251], succ=[0x842]
    =================================
    0x25f: v25f(0x64a7) = CONST 
    0x262: v262(0x842) = CONST 
    0x265: JUMP v262(0x842)

    Begin block 0x842
    prev=[0x25d], succ=[0x64a7]
    =================================
    0x843: v843(0x3) = CONST 
    0x845: v845 = SLOAD v843(0x3)
    0x846: v846(0x1) = CONST 
    0x848: v848(0x1) = CONST 
    0x84a: v84a(0xa0) = CONST 
    0x84c: v84c(0x10000000000000000000000000000000000000000) = SHL v84a(0xa0), v848(0x1)
    0x84d: v84d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84c(0x10000000000000000000000000000000000000000), v846(0x1)
    0x84e: v84e = AND v84d(0xffffffffffffffffffffffffffffffffffffffff), v845
    0x850: JUMP v25f(0x64a7)

    Begin block 0x64a7
    prev=[0x842], succ=[]
    =================================
    0x64a8: v64a8(0x40) = CONST 
    0x64ab: v64ab = MLOAD v64a8(0x40)
    0x64ac: v64ac(0x1) = CONST 
    0x64ae: v64ae(0x1) = CONST 
    0x64b0: v64b0(0xa0) = CONST 
    0x64b2: v64b2(0x10000000000000000000000000000000000000000) = SHL v64b0(0xa0), v64ae(0x1)
    0x64b3: v64b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64b2(0x10000000000000000000000000000000000000000), v64ac(0x1)
    0x64b6: v64b6 = AND v84e, v64b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x64b8: MSTORE v64ab, v64b6
    0x64b9: v64b9 = MLOAD v64a8(0x40)
    0x64bd: v64bd = SUB v64ab, v64b9
    0x64be: v64be(0x20) = CONST 
    0x64c0: v64c0 = ADD v64be(0x20), v64bd
    0x64c2: RETURN v64b9, v64c0

}

function registerTopic(string,address)() public {
    Begin block 0x266
    prev=[], succ=[0x278, 0x27c]
    =================================
    0x267: v267(0x64e2) = CONST 
    0x26a: v26a(0x4) = CONST 
    0x26d: v26d = CALLDATASIZE 
    0x26e: v26e = SUB v26d, v26a(0x4)
    0x26f: v26f(0x40) = CONST 
    0x272: v272 = LT v26e, v26f(0x40)
    0x273: v273 = ISZERO v272
    0x274: v274(0x27c) = CONST 
    0x277: JUMPI v274(0x27c), v273

    Begin block 0x278
    prev=[0x266], succ=[]
    =================================
    0x278: v278(0x0) = CONST 
    0x27b: REVERT v278(0x0), v278(0x0)

    Begin block 0x27c
    prev=[0x266], succ=[0x293, 0x297]
    =================================
    0x27e: v27e = ADD v26a(0x4), v26e
    0x280: v280(0x20) = CONST 
    0x283: v283 = ADD v26a(0x4), v280(0x20)
    0x285: v285 = CALLDATALOAD v26a(0x4)
    0x286: v286(0x100000000) = CONST 
    0x28d: v28d = GT v285, v286(0x100000000)
    0x28e: v28e = ISZERO v28d
    0x28f: v28f(0x297) = CONST 
    0x292: JUMPI v28f(0x297), v28e

    Begin block 0x293
    prev=[0x27c], succ=[]
    =================================
    0x293: v293(0x0) = CONST 
    0x296: REVERT v293(0x0), v293(0x0)

    Begin block 0x297
    prev=[0x27c], succ=[0x2a5, 0x2a9]
    =================================
    0x299: v299 = ADD v26a(0x4), v285
    0x29b: v29b(0x20) = CONST 
    0x29e: v29e = ADD v299, v29b(0x20)
    0x29f: v29f = GT v29e, v27e
    0x2a0: v2a0 = ISZERO v29f
    0x2a1: v2a1(0x2a9) = CONST 
    0x2a4: JUMPI v2a1(0x2a9), v2a0

    Begin block 0x2a5
    prev=[0x297], succ=[]
    =================================
    0x2a5: v2a5(0x0) = CONST 
    0x2a8: REVERT v2a5(0x0), v2a5(0x0)

    Begin block 0x2a9
    prev=[0x297], succ=[0x2c7, 0x2cb]
    =================================
    0x2ab: v2ab = CALLDATALOAD v299
    0x2ad: v2ad(0x20) = CONST 
    0x2af: v2af = ADD v2ad(0x20), v299
    0x2b2: v2b2(0x1) = CONST 
    0x2b5: v2b5 = MUL v2ab, v2b2(0x1)
    0x2b7: v2b7 = ADD v2af, v2b5
    0x2b8: v2b8 = GT v2b7, v27e
    0x2b9: v2b9(0x100000000) = CONST 
    0x2c0: v2c0 = GT v2ab, v2b9(0x100000000)
    0x2c1: v2c1 = OR v2c0, v2b8
    0x2c2: v2c2 = ISZERO v2c1
    0x2c3: v2c3(0x2cb) = CONST 
    0x2c6: JUMPI v2c3(0x2cb), v2c2

    Begin block 0x2c7
    prev=[0x2a9], succ=[]
    =================================
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: REVERT v2c7(0x0), v2c7(0x0)

    Begin block 0x2cb
    prev=[0x2a9], succ=[0x851]
    =================================
    0x2d1: v2d1 = CALLDATALOAD v283
    0x2d2: v2d2(0x1) = CONST 
    0x2d4: v2d4(0x1) = CONST 
    0x2d6: v2d6(0xa0) = CONST 
    0x2d8: v2d8(0x10000000000000000000000000000000000000000) = SHL v2d6(0xa0), v2d4(0x1)
    0x2d9: v2d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d8(0x10000000000000000000000000000000000000000), v2d2(0x1)
    0x2da: v2da = AND v2d9(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0x2db: v2db(0x851) = CONST 
    0x2de: JUMP v2db(0x851)

    Begin block 0x851
    prev=[0x2cb], succ=[0x85c, 0x860]
    =================================
    0x852: v852(0x6) = CONST 
    0x854: v854 = SLOAD v852(0x6)
    0x855: v855 = CALLVALUE 
    0x856: v856 = LT v855, v854
    0x857: v857 = ISZERO v856
    0x858: v858(0x860) = CONST 
    0x85b: JUMPI v858(0x860), v857

    Begin block 0x85c
    prev=[0x851], succ=[]
    =================================
    0x85c: v85c(0x0) = CONST 
    0x85f: REVERT v85c(0x0), v85c(0x0)

    Begin block 0x860
    prev=[0x851], succ=[0x8a3]
    =================================
    0x861: v861(0x0) = CONST 
    0x863: v863(0x8a3) = CONST 
    0x86a: v86a(0x1f) = CONST 
    0x86c: v86c = ADD v86a(0x1f), v2ab
    0x86d: v86d(0x20) = CONST 
    0x871: v871 = DIV v86c, v86d(0x20)
    0x872: v872 = MUL v871, v86d(0x20)
    0x873: v873(0x20) = CONST 
    0x875: v875 = ADD v873(0x20), v872
    0x876: v876(0x40) = CONST 
    0x878: v878 = MLOAD v876(0x40)
    0x87b: v87b = ADD v878, v875
    0x87c: v87c(0x40) = CONST 
    0x87e: MSTORE v87c(0x40), v87b
    0x886: MSTORE v878, v2ab
    0x887: v887(0x20) = CONST 
    0x889: v889 = ADD v887(0x20), v878
    0x88f: CALLDATACOPY v889, v2af, v2ab
    0x890: v890(0x0) = CONST 
    0x893: v893 = ADD v889, v2ab
    0x897: MSTORE v893, v890(0x0)
    0x89c: v89c(0xbd5) = CONST 
    0x8a2: v8a2_0 = CALLPRIVATE v89c(0xbd5), v2da, v878, v863(0x8a3)

    Begin block 0x8a3
    prev=[0x860], succ=[0x900, 0x904]
    =================================
    0x8a4: v8a4(0x0) = CONST 
    0x8a7: v8a7 = SLOAD v8a4(0x0)
    0x8a8: v8a8(0x2) = CONST 
    0x8aa: v8aa = SLOAD v8a8(0x2)
    0x8ab: v8ab(0x40) = CONST 
    0x8ae: v8ae = MLOAD v8ab(0x40)
    0x8af: v8af(0x6ab5923) = CONST 
    0x8b4: v8b4(0xe0) = CONST 
    0x8b6: v8b6(0x6ab592300000000000000000000000000000000000000000000000000000000) = SHL v8b4(0xe0), v8af(0x6ab5923)
    0x8b8: MSTORE v8ae, v8b6(0x6ab592300000000000000000000000000000000000000000000000000000000)
    0x8b9: v8b9(0x4) = CONST 
    0x8bc: v8bc = ADD v8ae, v8b9(0x4)
    0x8c0: MSTORE v8bc, v8aa
    0x8c1: v8c1(0x24) = CONST 
    0x8c4: v8c4 = ADD v8ae, v8c1(0x24)
    0x8c7: MSTORE v8c4, v8a2_0
    0x8c8: v8c8(0x1) = CONST 
    0x8ca: v8ca(0x1) = CONST 
    0x8cc: v8cc(0xa0) = CONST 
    0x8ce: v8ce(0x10000000000000000000000000000000000000000) = SHL v8cc(0xa0), v8ca(0x1)
    0x8cf: v8cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ce(0x10000000000000000000000000000000000000000), v8c8(0x1)
    0x8d2: v8d2 = AND v8cf(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x8d3: v8d3(0x44) = CONST 
    0x8d6: v8d6 = ADD v8ae, v8d3(0x44)
    0x8d7: MSTORE v8d6, v8d2
    0x8d9: v8d9 = MLOAD v8ab(0x40)
    0x8df: v8df = AND v8a7, v8cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e1: v8e1(0x6ab5923) = CONST 
    0x8e7: v8e7(0x64) = CONST 
    0x8eb: v8eb = ADD v8ae, v8e7(0x64)
    0x8f2: v8f2 = SUB v8ae, v8d9
    0x8f3: v8f3 = ADD v8f2, v8e7(0x64)
    0x8f8: v8f8 = EXTCODESIZE v8df
    0x8f9: v8f9 = ISZERO v8f8
    0x8fb: v8fb = ISZERO v8f9
    0x8fc: v8fc(0x904) = CONST 
    0x8ff: JUMPI v8fc(0x904), v8fb

    Begin block 0x900
    prev=[0x8a3], succ=[]
    =================================
    0x900: v900(0x0) = CONST 
    0x903: REVERT v900(0x0), v900(0x0)

    Begin block 0x904
    prev=[0x8a3], succ=[0x90f, 0x918]
    =================================
    0x906: v906 = GAS 
    0x907: v907 = CALL v906, v8df, v8a4(0x0), v8d9, v8f3, v8d9, v8a4(0x0)
    0x908: v908 = ISZERO v907
    0x90a: v90a = ISZERO v908
    0x90b: v90b(0x918) = CONST 
    0x90e: JUMPI v90b(0x918), v90a

    Begin block 0x90f
    prev=[0x904], succ=[]
    =================================
    0x90f: v90f = RETURNDATASIZE 
    0x910: v910(0x0) = CONST 
    0x913: RETURNDATACOPY v910(0x0), v910(0x0), v90f
    0x914: v914 = RETURNDATASIZE 
    0x915: v915(0x0) = CONST 
    0x917: REVERT v915(0x0), v914

    Begin block 0x918
    prev=[0x904], succ=[0x64e2]
    =================================
    0x91e: v91e(0x1) = CONST 
    0x920: v920(0x1) = CONST 
    0x922: v922(0xa0) = CONST 
    0x924: v924(0x10000000000000000000000000000000000000000) = SHL v922(0xa0), v920(0x1)
    0x925: v925(0xffffffffffffffffffffffffffffffffffffffff) = SUB v924(0x10000000000000000000000000000000000000000), v91e(0x1)
    0x926: v926 = AND v925(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x927: v927(0xce5a27dafffd5c7117378044d0686a1df916cc83bc4f1bff5f9838453a2f8b72) = CONST 
    0x94a: v94a(0x40) = CONST 
    0x94c: v94c = MLOAD v94a(0x40)
    0x94f: v94f(0x20) = CONST 
    0x951: v951 = ADD v94f(0x20), v94c
    0x954: v954 = SUB v951, v94c
    0x956: MSTORE v94c, v954
    0x95c: MSTORE v951, v2ab
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f = ADD v95d(0x20), v951
    0x965: CALLDATACOPY v95f, v2af, v2ab
    0x966: v966(0x0) = CONST 
    0x96a: v96a = ADD v2ab, v95f
    0x96b: MSTORE v96a, v966(0x0)
    0x96c: v96c(0x40) = CONST 
    0x96e: v96e = MLOAD v96c(0x40)
    0x96f: v96f(0x1f) = CONST 
    0x973: v973 = ADD v2ab, v96f(0x1f)
    0x974: v974(0x1f) = CONST 
    0x976: v976(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v974(0x1f)
    0x977: v977 = AND v976(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v973
    0x97a: v97a = ADD v95f, v977
    0x97d: v97d = SUB v97a, v96e
    0x986: LOG2 v96e, v97d, v927(0xce5a27dafffd5c7117378044d0686a1df916cc83bc4f1bff5f9838453a2f8b72), v926
    0x98b: JUMP v267(0x64e2)

    Begin block 0x64e2
    prev=[0x918], succ=[]
    =================================
    0x64e3: STOP 

}

function setResolver(address)() public {
    Begin block 0x2df
    prev=[], succ=[0x2e7, 0x2eb]
    =================================
    0x2e0: v2e0 = CALLVALUE 
    0x2e2: v2e2 = ISZERO v2e0
    0x2e3: v2e3(0x2eb) = CONST 
    0x2e6: JUMPI v2e3(0x2eb), v2e2

    Begin block 0x2e7
    prev=[0x2df], succ=[]
    =================================
    0x2e7: v2e7(0x0) = CONST 
    0x2ea: REVERT v2e7(0x0), v2e7(0x0)

    Begin block 0x2eb
    prev=[0x2df], succ=[0x2fe, 0x302]
    =================================
    0x2ed: v2ed(0x6503) = CONST 
    0x2f0: v2f0(0x4) = CONST 
    0x2f3: v2f3 = CALLDATASIZE 
    0x2f4: v2f4 = SUB v2f3, v2f0(0x4)
    0x2f5: v2f5(0x20) = CONST 
    0x2f8: v2f8 = LT v2f4, v2f5(0x20)
    0x2f9: v2f9 = ISZERO v2f8
    0x2fa: v2fa(0x302) = CONST 
    0x2fd: JUMPI v2fa(0x302), v2f9

    Begin block 0x2fe
    prev=[0x2eb], succ=[]
    =================================
    0x2fe: v2fe(0x0) = CONST 
    0x301: REVERT v2fe(0x0), v2fe(0x0)

    Begin block 0x302
    prev=[0x2eb], succ=[0x98c]
    =================================
    0x304: v304 = CALLDATALOAD v2f0(0x4)
    0x305: v305(0x1) = CONST 
    0x307: v307(0x1) = CONST 
    0x309: v309(0xa0) = CONST 
    0x30b: v30b(0x10000000000000000000000000000000000000000) = SHL v309(0xa0), v307(0x1)
    0x30c: v30c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30b(0x10000000000000000000000000000000000000000), v305(0x1)
    0x30d: v30d = AND v30c(0xffffffffffffffffffffffffffffffffffffffff), v304
    0x30e: v30e(0x98c) = CONST 
    0x311: JUMP v30e(0x98c)

    Begin block 0x98c
    prev=[0x302], succ=[0x99f, 0x9a3]
    =================================
    0x98d: v98d(0x3) = CONST 
    0x98f: v98f = SLOAD v98d(0x3)
    0x990: v990(0x1) = CONST 
    0x992: v992(0x1) = CONST 
    0x994: v994(0xa0) = CONST 
    0x996: v996(0x10000000000000000000000000000000000000000) = SHL v994(0xa0), v992(0x1)
    0x997: v997(0xffffffffffffffffffffffffffffffffffffffff) = SUB v996(0x10000000000000000000000000000000000000000), v990(0x1)
    0x998: v998 = AND v997(0xffffffffffffffffffffffffffffffffffffffff), v98f
    0x999: v999 = CALLER 
    0x99a: v99a = EQ v999, v998
    0x99b: v99b(0x9a3) = CONST 
    0x99e: JUMPI v99b(0x9a3), v99a

    Begin block 0x99f
    prev=[0x98c], succ=[]
    =================================
    0x99f: v99f(0x0) = CONST 
    0x9a2: REVERT v99f(0x0), v99f(0x0)

    Begin block 0x9a3
    prev=[0x98c], succ=[0x6503]
    =================================
    0x9a4: v9a4(0x1) = CONST 
    0x9a7: v9a7 = SLOAD v9a4(0x1)
    0x9a8: v9a8(0x1) = CONST 
    0x9aa: v9aa(0x1) = CONST 
    0x9ac: v9ac(0xa0) = CONST 
    0x9ae: v9ae(0x10000000000000000000000000000000000000000) = SHL v9ac(0xa0), v9aa(0x1)
    0x9af: v9af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ae(0x10000000000000000000000000000000000000000), v9a8(0x1)
    0x9b0: v9b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v9af(0xffffffffffffffffffffffffffffffffffffffff)
    0x9b1: v9b1 = AND v9b0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v9a7
    0x9b2: v9b2(0x1) = CONST 
    0x9b4: v9b4(0x1) = CONST 
    0x9b6: v9b6(0xa0) = CONST 
    0x9b8: v9b8(0x10000000000000000000000000000000000000000) = SHL v9b6(0xa0), v9b4(0x1)
    0x9b9: v9b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b8(0x10000000000000000000000000000000000000000), v9b2(0x1)
    0x9bd: v9bd = AND v9b9(0xffffffffffffffffffffffffffffffffffffffff), v30d
    0x9c1: v9c1 = OR v9bd, v9b1
    0x9c3: SSTORE v9a4(0x1), v9c1
    0x9c4: JUMP v2ed(0x6503)

    Begin block 0x6503
    prev=[0x9a3], succ=[]
    =================================
    0x6504: STOP 

}

function namekeyfee()() public {
    Begin block 0x312
    prev=[], succ=[0x31a, 0x31e]
    =================================
    0x313: v313 = CALLVALUE 
    0x315: v315 = ISZERO v313
    0x316: v316(0x31e) = CONST 
    0x319: JUMPI v316(0x31e), v315

    Begin block 0x31a
    prev=[0x312], succ=[]
    =================================
    0x31a: v31a(0x0) = CONST 
    0x31d: REVERT v31a(0x0), v31a(0x0)

    Begin block 0x31e
    prev=[0x312], succ=[0x9c5]
    =================================
    0x320: v320(0x6524) = CONST 
    0x323: v323(0x9c5) = CONST 
    0x326: JUMP v323(0x9c5)

    Begin block 0x9c5
    prev=[0x31e], succ=[0x6524]
    =================================
    0x9c6: v9c6(0x5) = CONST 
    0x9c8: v9c8 = SLOAD v9c6(0x5)
    0x9ca: JUMP v320(0x6524)

    Begin block 0x6524
    prev=[0x9c5], succ=[]
    =================================
    0x6525: v6525(0x40) = CONST 
    0x6528: v6528 = MLOAD v6525(0x40)
    0x652b: MSTORE v6528, v9c8
    0x652c: v652c = MLOAD v6525(0x40)
    0x6530: v6530 = SUB v6528, v652c
    0x6531: v6531(0x20) = CONST 
    0x6533: v6533 = ADD v6531(0x20), v6530
    0x6535: RETURN v652c, v6533

}

function namefee()() public {
    Begin block 0x339
    prev=[], succ=[0x341, 0x345]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33c: v33c = ISZERO v33a
    0x33d: v33d(0x345) = CONST 
    0x340: JUMPI v33d(0x345), v33c

    Begin block 0x341
    prev=[0x339], succ=[]
    =================================
    0x341: v341(0x0) = CONST 
    0x344: REVERT v341(0x0), v341(0x0)

    Begin block 0x345
    prev=[0x339], succ=[0x9cb]
    =================================
    0x347: v347(0x6555) = CONST 
    0x34a: v34a(0x9cb) = CONST 
    0x34d: JUMP v34a(0x9cb)

    Begin block 0x9cb
    prev=[0x345], succ=[0x6555]
    =================================
    0x9cc: v9cc(0x4) = CONST 
    0x9ce: v9ce = SLOAD v9cc(0x4)
    0x9d0: JUMP v347(0x6555)

    Begin block 0x6555
    prev=[0x9cb], succ=[]
    =================================
    0x6556: v6556(0x40) = CONST 
    0x6559: v6559 = MLOAD v6556(0x40)
    0x655c: MSTORE v6559, v9ce
    0x655d: v655d = MLOAD v6556(0x40)
    0x6561: v6561 = SUB v6559, v655d
    0x6562: v6562(0x20) = CONST 
    0x6564: v6564 = ADD v6562(0x20), v6561
    0x6566: RETURN v655d, v6564

}

function defaultResolver()() public {
    Begin block 0x34e
    prev=[], succ=[0x356, 0x35a]
    =================================
    0x34f: v34f = CALLVALUE 
    0x351: v351 = ISZERO v34f
    0x352: v352(0x35a) = CONST 
    0x355: JUMPI v352(0x35a), v351

    Begin block 0x356
    prev=[0x34e], succ=[]
    =================================
    0x356: v356(0x0) = CONST 
    0x359: REVERT v356(0x0), v356(0x0)

    Begin block 0x35a
    prev=[0x34e], succ=[0x9d1]
    =================================
    0x35c: v35c(0x6586) = CONST 
    0x35f: v35f(0x9d1) = CONST 
    0x362: JUMP v35f(0x9d1)

    Begin block 0x9d1
    prev=[0x35a], succ=[0x6586]
    =================================
    0x9d2: v9d2(0x1) = CONST 
    0x9d4: v9d4 = SLOAD v9d2(0x1)
    0x9d5: v9d5(0x1) = CONST 
    0x9d7: v9d7(0x1) = CONST 
    0x9d9: v9d9(0xa0) = CONST 
    0x9db: v9db(0x10000000000000000000000000000000000000000) = SHL v9d9(0xa0), v9d7(0x1)
    0x9dc: v9dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9db(0x10000000000000000000000000000000000000000), v9d5(0x1)
    0x9dd: v9dd = AND v9dc(0xffffffffffffffffffffffffffffffffffffffff), v9d4
    0x9df: JUMP v35c(0x6586)

    Begin block 0x6586
    prev=[0x9d1], succ=[]
    =================================
    0x6587: v6587(0x40) = CONST 
    0x658a: v658a = MLOAD v6587(0x40)
    0x658b: v658b(0x1) = CONST 
    0x658d: v658d(0x1) = CONST 
    0x658f: v658f(0xa0) = CONST 
    0x6591: v6591(0x10000000000000000000000000000000000000000) = SHL v658f(0xa0), v658d(0x1)
    0x6592: v6592(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6591(0x10000000000000000000000000000000000000000), v658b(0x1)
    0x6595: v6595 = AND v9dd, v6592(0xffffffffffffffffffffffffffffffffffffffff)
    0x6597: MSTORE v658a, v6595
    0x6598: v6598 = MLOAD v6587(0x40)
    0x659c: v659c = SUB v658a, v6598
    0x659d: v659d(0x20) = CONST 
    0x659f: v659f = ADD v659d(0x20), v659c
    0x65a1: RETURN v6598, v659f

}

function sweepEther()() public {
    Begin block 0x363
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x364: v364 = CALLVALUE 
    0x366: v366 = ISZERO v364
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x363], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x363], succ=[0x65c1]
    =================================
    0x371: v371(0x65c1) = CONST 
    0x374: v374(0x9e0) = CONST 
    0x377: CALLPRIVATE v374(0x9e0), v371(0x65c1)

    Begin block 0x65c1
    prev=[0x36f], succ=[]
    =================================
    0x65c2: STOP 

}

function setNameFee(uint256)() public {
    Begin block 0x378
    prev=[], succ=[0x380, 0x384]
    =================================
    0x379: v379 = CALLVALUE 
    0x37b: v37b = ISZERO v379
    0x37c: v37c(0x384) = CONST 
    0x37f: JUMPI v37c(0x384), v37b

    Begin block 0x380
    prev=[0x378], succ=[]
    =================================
    0x380: v380(0x0) = CONST 
    0x383: REVERT v380(0x0), v380(0x0)

    Begin block 0x384
    prev=[0x378], succ=[0x397, 0x39b]
    =================================
    0x386: v386(0x65e2) = CONST 
    0x389: v389(0x4) = CONST 
    0x38c: v38c = CALLDATASIZE 
    0x38d: v38d = SUB v38c, v389(0x4)
    0x38e: v38e(0x20) = CONST 
    0x391: v391 = LT v38d, v38e(0x20)
    0x392: v392 = ISZERO v391
    0x393: v393(0x39b) = CONST 
    0x396: JUMPI v393(0x39b), v392

    Begin block 0x397
    prev=[0x384], succ=[]
    =================================
    0x397: v397(0x0) = CONST 
    0x39a: REVERT v397(0x0), v397(0x0)

    Begin block 0x39b
    prev=[0x384], succ=[0xa1d]
    =================================
    0x39d: v39d = CALLDATALOAD v389(0x4)
    0x39e: v39e(0xa1d) = CONST 
    0x3a1: JUMP v39e(0xa1d)

    Begin block 0xa1d
    prev=[0x39b], succ=[0xa30, 0xa34]
    =================================
    0xa1e: va1e(0x3) = CONST 
    0xa20: va20 = SLOAD va1e(0x3)
    0xa21: va21(0x1) = CONST 
    0xa23: va23(0x1) = CONST 
    0xa25: va25(0xa0) = CONST 
    0xa27: va27(0x10000000000000000000000000000000000000000) = SHL va25(0xa0), va23(0x1)
    0xa28: va28(0xffffffffffffffffffffffffffffffffffffffff) = SUB va27(0x10000000000000000000000000000000000000000), va21(0x1)
    0xa29: va29 = AND va28(0xffffffffffffffffffffffffffffffffffffffff), va20
    0xa2a: va2a = CALLER 
    0xa2b: va2b = EQ va2a, va29
    0xa2c: va2c(0xa34) = CONST 
    0xa2f: JUMPI va2c(0xa34), va2b

    Begin block 0xa30
    prev=[0xa1d], succ=[]
    =================================
    0xa30: va30(0x0) = CONST 
    0xa33: REVERT va30(0x0), va30(0x0)

    Begin block 0xa34
    prev=[0xa1d], succ=[0x65e2]
    =================================
    0xa35: va35(0x4) = CONST 
    0xa37: SSTORE va35(0x4), v39d
    0xa38: JUMP v386(0x65e2)

    Begin block 0x65e2
    prev=[0xa34], succ=[]
    =================================
    0x65e3: STOP 

}

function setTopicFee(uint256)() public {
    Begin block 0x3a2
    prev=[], succ=[0x3aa, 0x3ae]
    =================================
    0x3a3: v3a3 = CALLVALUE 
    0x3a5: v3a5 = ISZERO v3a3
    0x3a6: v3a6(0x3ae) = CONST 
    0x3a9: JUMPI v3a6(0x3ae), v3a5

    Begin block 0x3aa
    prev=[0x3a2], succ=[]
    =================================
    0x3aa: v3aa(0x0) = CONST 
    0x3ad: REVERT v3aa(0x0), v3aa(0x0)

    Begin block 0x3ae
    prev=[0x3a2], succ=[0x3c1, 0x3c5]
    =================================
    0x3b0: v3b0(0x6603) = CONST 
    0x3b3: v3b3(0x4) = CONST 
    0x3b6: v3b6 = CALLDATASIZE 
    0x3b7: v3b7 = SUB v3b6, v3b3(0x4)
    0x3b8: v3b8(0x20) = CONST 
    0x3bb: v3bb = LT v3b7, v3b8(0x20)
    0x3bc: v3bc = ISZERO v3bb
    0x3bd: v3bd(0x3c5) = CONST 
    0x3c0: JUMPI v3bd(0x3c5), v3bc

    Begin block 0x3c1
    prev=[0x3ae], succ=[]
    =================================
    0x3c1: v3c1(0x0) = CONST 
    0x3c4: REVERT v3c1(0x0), v3c1(0x0)

    Begin block 0x3c5
    prev=[0x3ae], succ=[0xa39]
    =================================
    0x3c7: v3c7 = CALLDATALOAD v3b3(0x4)
    0x3c8: v3c8(0xa39) = CONST 
    0x3cb: JUMP v3c8(0xa39)

    Begin block 0xa39
    prev=[0x3c5], succ=[0xa4c, 0xa50]
    =================================
    0xa3a: va3a(0x3) = CONST 
    0xa3c: va3c = SLOAD va3a(0x3)
    0xa3d: va3d(0x1) = CONST 
    0xa3f: va3f(0x1) = CONST 
    0xa41: va41(0xa0) = CONST 
    0xa43: va43(0x10000000000000000000000000000000000000000) = SHL va41(0xa0), va3f(0x1)
    0xa44: va44(0xffffffffffffffffffffffffffffffffffffffff) = SUB va43(0x10000000000000000000000000000000000000000), va3d(0x1)
    0xa45: va45 = AND va44(0xffffffffffffffffffffffffffffffffffffffff), va3c
    0xa46: va46 = CALLER 
    0xa47: va47 = EQ va46, va45
    0xa48: va48(0xa50) = CONST 
    0xa4b: JUMPI va48(0xa50), va47

    Begin block 0xa4c
    prev=[0xa39], succ=[]
    =================================
    0xa4c: va4c(0x0) = CONST 
    0xa4f: REVERT va4c(0x0), va4c(0x0)

    Begin block 0xa50
    prev=[0xa39], succ=[0x6603]
    =================================
    0xa51: va51(0x6) = CONST 
    0xa53: SSTORE va51(0x6), v3c7
    0xa54: JUMP v3b0(0x6603)

    Begin block 0x6603
    prev=[0xa50], succ=[]
    =================================
    0x6604: STOP 

}

function topicfee()() public {
    Begin block 0x3cc
    prev=[], succ=[0x3d4, 0x3d8]
    =================================
    0x3cd: v3cd = CALLVALUE 
    0x3cf: v3cf = ISZERO v3cd
    0x3d0: v3d0(0x3d8) = CONST 
    0x3d3: JUMPI v3d0(0x3d8), v3cf

    Begin block 0x3d4
    prev=[0x3cc], succ=[]
    =================================
    0x3d4: v3d4(0x0) = CONST 
    0x3d7: REVERT v3d4(0x0), v3d4(0x0)

    Begin block 0x3d8
    prev=[0x3cc], succ=[0xa55]
    =================================
    0x3da: v3da(0x6624) = CONST 
    0x3dd: v3dd(0xa55) = CONST 
    0x3e0: JUMP v3dd(0xa55)

    Begin block 0xa55
    prev=[0x3d8], succ=[0x6624]
    =================================
    0xa56: va56(0x6) = CONST 
    0xa58: va58 = SLOAD va56(0x6)
    0xa5a: JUMP v3da(0x6624)

    Begin block 0x6624
    prev=[0xa55], succ=[]
    =================================
    0x6625: v6625(0x40) = CONST 
    0x6628: v6628 = MLOAD v6625(0x40)
    0x662b: MSTORE v6628, va58
    0x662c: v662c = MLOAD v6625(0x40)
    0x6630: v6630 = SUB v6628, v662c
    0x6631: v6631(0x20) = CONST 
    0x6633: v6633 = ADD v6631(0x20), v6630
    0x6635: RETURN v662c, v6633

}

function registerLabel(string,address)() public {
    Begin block 0x3e1
    prev=[], succ=[0x3f3, 0x3f7]
    =================================
    0x3e2: v3e2(0x6655) = CONST 
    0x3e5: v3e5(0x4) = CONST 
    0x3e8: v3e8 = CALLDATASIZE 
    0x3e9: v3e9 = SUB v3e8, v3e5(0x4)
    0x3ea: v3ea(0x40) = CONST 
    0x3ed: v3ed = LT v3e9, v3ea(0x40)
    0x3ee: v3ee = ISZERO v3ed
    0x3ef: v3ef(0x3f7) = CONST 
    0x3f2: JUMPI v3ef(0x3f7), v3ee

    Begin block 0x3f3
    prev=[0x3e1], succ=[]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: REVERT v3f3(0x0), v3f3(0x0)

    Begin block 0x3f7
    prev=[0x3e1], succ=[0x40e, 0x412]
    =================================
    0x3f9: v3f9 = ADD v3e5(0x4), v3e9
    0x3fb: v3fb(0x20) = CONST 
    0x3fe: v3fe = ADD v3e5(0x4), v3fb(0x20)
    0x400: v400 = CALLDATALOAD v3e5(0x4)
    0x401: v401(0x100000000) = CONST 
    0x408: v408 = GT v400, v401(0x100000000)
    0x409: v409 = ISZERO v408
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x3f7], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x3f7], succ=[0x420, 0x424]
    =================================
    0x414: v414 = ADD v3e5(0x4), v400
    0x416: v416(0x20) = CONST 
    0x419: v419 = ADD v414, v416(0x20)
    0x41a: v41a = GT v419, v3f9
    0x41b: v41b = ISZERO v41a
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x412], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x412], succ=[0x442, 0x446]
    =================================
    0x426: v426 = CALLDATALOAD v414
    0x428: v428(0x20) = CONST 
    0x42a: v42a = ADD v428(0x20), v414
    0x42d: v42d(0x1) = CONST 
    0x430: v430 = MUL v426, v42d(0x1)
    0x432: v432 = ADD v42a, v430
    0x433: v433 = GT v432, v3f9
    0x434: v434(0x100000000) = CONST 
    0x43b: v43b = GT v426, v434(0x100000000)
    0x43c: v43c = OR v43b, v433
    0x43d: v43d = ISZERO v43c
    0x43e: v43e(0x446) = CONST 
    0x441: JUMPI v43e(0x446), v43d

    Begin block 0x442
    prev=[0x424], succ=[]
    =================================
    0x442: v442(0x0) = CONST 
    0x445: REVERT v442(0x0), v442(0x0)

    Begin block 0x446
    prev=[0x424], succ=[0xa5b]
    =================================
    0x44c: v44c = CALLDATALOAD v3fe
    0x44d: v44d(0x1) = CONST 
    0x44f: v44f(0x1) = CONST 
    0x451: v451(0xa0) = CONST 
    0x453: v453(0x10000000000000000000000000000000000000000) = SHL v451(0xa0), v44f(0x1)
    0x454: v454(0xffffffffffffffffffffffffffffffffffffffff) = SUB v453(0x10000000000000000000000000000000000000000), v44d(0x1)
    0x455: v455 = AND v454(0xffffffffffffffffffffffffffffffffffffffff), v44c
    0x456: v456(0xa5b) = CONST 
    0x459: JUMP v456(0xa5b)

    Begin block 0xa5b
    prev=[0x446], succ=[0xa66, 0xa6a]
    =================================
    0xa5c: va5c(0x4) = CONST 
    0xa5e: va5e = SLOAD va5c(0x4)
    0xa5f: va5f = CALLVALUE 
    0xa60: va60 = LT va5f, va5e
    0xa61: va61 = ISZERO va60
    0xa62: va62(0xa6a) = CONST 
    0xa65: JUMPI va62(0xa6a), va61

    Begin block 0xa66
    prev=[0xa5b], succ=[]
    =================================
    0xa66: va66(0x0) = CONST 
    0xa69: REVERT va66(0x0), va66(0x0)

    Begin block 0xa6a
    prev=[0xa5b], succ=[0xaad]
    =================================
    0xa6b: va6b(0x0) = CONST 
    0xa6d: va6d(0xaad) = CONST 
    0xa74: va74(0x1f) = CONST 
    0xa76: va76 = ADD va74(0x1f), v426
    0xa77: va77(0x20) = CONST 
    0xa7b: va7b = DIV va76, va77(0x20)
    0xa7c: va7c = MUL va7b, va77(0x20)
    0xa7d: va7d(0x20) = CONST 
    0xa7f: va7f = ADD va7d(0x20), va7c
    0xa80: va80(0x40) = CONST 
    0xa82: va82 = MLOAD va80(0x40)
    0xa85: va85 = ADD va82, va7f
    0xa86: va86(0x40) = CONST 
    0xa88: MSTORE va86(0x40), va85
    0xa90: MSTORE va82, v426
    0xa91: va91(0x20) = CONST 
    0xa93: va93 = ADD va91(0x20), va82
    0xa99: CALLDATACOPY va93, v42a, v426
    0xa9a: va9a(0x0) = CONST 
    0xa9d: va9d = ADD va93, v426
    0xaa1: MSTORE va9d, va9a(0x0)
    0xaa6: vaa6(0xbd5) = CONST 
    0xaac: vaac_0 = CALLPRIVATE vaa6(0xbd5), v455, va82, va6d(0xaad)

    Begin block 0xaad
    prev=[0xa6a], succ=[0xb0a, 0xb0e]
    =================================
    0xaae: vaae(0x0) = CONST 
    0xab1: vab1 = SLOAD vaae(0x0)
    0xab2: vab2(0x2) = CONST 
    0xab4: vab4 = SLOAD vab2(0x2)
    0xab5: vab5(0x40) = CONST 
    0xab8: vab8 = MLOAD vab5(0x40)
    0xab9: vab9(0x6ab5923) = CONST 
    0xabe: vabe(0xe0) = CONST 
    0xac0: vac0(0x6ab592300000000000000000000000000000000000000000000000000000000) = SHL vabe(0xe0), vab9(0x6ab5923)
    0xac2: MSTORE vab8, vac0(0x6ab592300000000000000000000000000000000000000000000000000000000)
    0xac3: vac3(0x4) = CONST 
    0xac6: vac6 = ADD vab8, vac3(0x4)
    0xaca: MSTORE vac6, vab4
    0xacb: vacb(0x24) = CONST 
    0xace: vace = ADD vab8, vacb(0x24)
    0xad1: MSTORE vace, vaac_0
    0xad2: vad2(0x1) = CONST 
    0xad4: vad4(0x1) = CONST 
    0xad6: vad6(0xa0) = CONST 
    0xad8: vad8(0x10000000000000000000000000000000000000000) = SHL vad6(0xa0), vad4(0x1)
    0xad9: vad9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad8(0x10000000000000000000000000000000000000000), vad2(0x1)
    0xadc: vadc = AND vad9(0xffffffffffffffffffffffffffffffffffffffff), v455
    0xadd: vadd(0x44) = CONST 
    0xae0: vae0 = ADD vab8, vadd(0x44)
    0xae1: MSTORE vae0, vadc
    0xae3: vae3 = MLOAD vab5(0x40)
    0xae9: vae9 = AND vab1, vad9(0xffffffffffffffffffffffffffffffffffffffff)
    0xaeb: vaeb(0x6ab5923) = CONST 
    0xaf1: vaf1(0x64) = CONST 
    0xaf5: vaf5 = ADD vab8, vaf1(0x64)
    0xafc: vafc = SUB vab8, vae3
    0xafd: vafd = ADD vafc, vaf1(0x64)
    0xb02: vb02 = EXTCODESIZE vae9
    0xb03: vb03 = ISZERO vb02
    0xb05: vb05 = ISZERO vb03
    0xb06: vb06(0xb0e) = CONST 
    0xb09: JUMPI vb06(0xb0e), vb05

    Begin block 0xb0a
    prev=[0xaad], succ=[]
    =================================
    0xb0a: vb0a(0x0) = CONST 
    0xb0d: REVERT vb0a(0x0), vb0a(0x0)

    Begin block 0xb0e
    prev=[0xaad], succ=[0xb19, 0xb22]
    =================================
    0xb10: vb10 = GAS 
    0xb11: vb11 = CALL vb10, vae9, vaae(0x0), vae3, vafd, vae3, vaae(0x0)
    0xb12: vb12 = ISZERO vb11
    0xb14: vb14 = ISZERO vb12
    0xb15: vb15(0xb22) = CONST 
    0xb18: JUMPI vb15(0xb22), vb14

    Begin block 0xb19
    prev=[0xb0e], succ=[]
    =================================
    0xb19: vb19 = RETURNDATASIZE 
    0xb1a: vb1a(0x0) = CONST 
    0xb1d: RETURNDATACOPY vb1a(0x0), vb1a(0x0), vb19
    0xb1e: vb1e = RETURNDATASIZE 
    0xb1f: vb1f(0x0) = CONST 
    0xb21: REVERT vb1f(0x0), vb1e

    Begin block 0xb22
    prev=[0xb0e], succ=[0x6655]
    =================================
    0xb28: vb28(0x1) = CONST 
    0xb2a: vb2a(0x1) = CONST 
    0xb2c: vb2c(0xa0) = CONST 
    0xb2e: vb2e(0x10000000000000000000000000000000000000000) = SHL vb2c(0xa0), vb2a(0x1)
    0xb2f: vb2f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2e(0x10000000000000000000000000000000000000000), vb28(0x1)
    0xb30: vb30 = AND vb2f(0xffffffffffffffffffffffffffffffffffffffff), v455
    0xb31: vb31(0x284d6808b4bd9db37bbb871c0e8b9c1e416fcefc2e0778a25e9d87f8fcd0407f) = CONST 
    0xb54: vb54(0x40) = CONST 
    0xb56: vb56 = MLOAD vb54(0x40)
    0xb59: vb59(0x20) = CONST 
    0xb5b: vb5b = ADD vb59(0x20), vb56
    0xb5e: vb5e = SUB vb5b, vb56
    0xb60: MSTORE vb56, vb5e
    0xb66: MSTORE vb5b, v426
    0xb67: vb67(0x20) = CONST 
    0xb69: vb69 = ADD vb67(0x20), vb5b
    0xb6f: CALLDATACOPY vb69, v42a, v426
    0xb70: vb70(0x0) = CONST 
    0xb74: vb74 = ADD v426, vb69
    0xb75: MSTORE vb74, vb70(0x0)
    0xb76: vb76(0x40) = CONST 
    0xb78: vb78 = MLOAD vb76(0x40)
    0xb79: vb79(0x1f) = CONST 
    0xb7d: vb7d = ADD v426, vb79(0x1f)
    0xb7e: vb7e(0x1f) = CONST 
    0xb80: vb80(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT vb7e(0x1f)
    0xb81: vb81 = AND vb80(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), vb7d
    0xb84: vb84 = ADD vb69, vb81
    0xb87: vb87 = SUB vb84, vb78
    0xb90: LOG2 vb78, vb87, vb31(0x284d6808b4bd9db37bbb871c0e8b9c1e416fcefc2e0778a25e9d87f8fcd0407f), vb30
    0xb95: JUMP v3e2(0x6655)

    Begin block 0x6655
    prev=[0xb22], succ=[]
    =================================
    0x6656: STOP 

}

function changeBeneficiary(address)() public {
    Begin block 0x45a
    prev=[], succ=[0x462, 0x466]
    =================================
    0x45b: v45b = CALLVALUE 
    0x45d: v45d = ISZERO v45b
    0x45e: v45e(0x466) = CONST 
    0x461: JUMPI v45e(0x466), v45d

    Begin block 0x462
    prev=[0x45a], succ=[]
    =================================
    0x462: v462(0x0) = CONST 
    0x465: REVERT v462(0x0), v462(0x0)

    Begin block 0x466
    prev=[0x45a], succ=[0x479, 0x47d]
    =================================
    0x468: v468(0x6676) = CONST 
    0x46b: v46b(0x4) = CONST 
    0x46e: v46e = CALLDATASIZE 
    0x46f: v46f = SUB v46e, v46b(0x4)
    0x470: v470(0x20) = CONST 
    0x473: v473 = LT v46f, v470(0x20)
    0x474: v474 = ISZERO v473
    0x475: v475(0x47d) = CONST 
    0x478: JUMPI v475(0x47d), v474

    Begin block 0x479
    prev=[0x466], succ=[]
    =================================
    0x479: v479(0x0) = CONST 
    0x47c: REVERT v479(0x0), v479(0x0)

    Begin block 0x47d
    prev=[0x466], succ=[0xb96]
    =================================
    0x47f: v47f = CALLDATALOAD v46b(0x4)
    0x480: v480(0x1) = CONST 
    0x482: v482(0x1) = CONST 
    0x484: v484(0xa0) = CONST 
    0x486: v486(0x10000000000000000000000000000000000000000) = SHL v484(0xa0), v482(0x1)
    0x487: v487(0xffffffffffffffffffffffffffffffffffffffff) = SUB v486(0x10000000000000000000000000000000000000000), v480(0x1)
    0x488: v488 = AND v487(0xffffffffffffffffffffffffffffffffffffffff), v47f
    0x489: v489(0xb96) = CONST 
    0x48c: JUMP v489(0xb96)

    Begin block 0xb96
    prev=[0x47d], succ=[0xba9, 0xbad]
    =================================
    0xb97: vb97(0x3) = CONST 
    0xb99: vb99 = SLOAD vb97(0x3)
    0xb9a: vb9a(0x1) = CONST 
    0xb9c: vb9c(0x1) = CONST 
    0xb9e: vb9e(0xa0) = CONST 
    0xba0: vba0(0x10000000000000000000000000000000000000000) = SHL vb9e(0xa0), vb9c(0x1)
    0xba1: vba1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba0(0x10000000000000000000000000000000000000000), vb9a(0x1)
    0xba2: vba2 = AND vba1(0xffffffffffffffffffffffffffffffffffffffff), vb99
    0xba3: vba3 = CALLER 
    0xba4: vba4 = EQ vba3, vba2
    0xba5: vba5(0xbad) = CONST 
    0xba8: JUMPI vba5(0xbad), vba4

    Begin block 0xba9
    prev=[0xb96], succ=[]
    =================================
    0xba9: vba9(0x0) = CONST 
    0xbac: REVERT vba9(0x0), vba9(0x0)

    Begin block 0xbad
    prev=[0xb96], succ=[0x6676]
    =================================
    0xbae: vbae(0x3) = CONST 
    0xbb1: vbb1 = SLOAD vbae(0x3)
    0xbb2: vbb2(0x1) = CONST 
    0xbb4: vbb4(0x1) = CONST 
    0xbb6: vbb6(0xa0) = CONST 
    0xbb8: vbb8(0x10000000000000000000000000000000000000000) = SHL vbb6(0xa0), vbb4(0x1)
    0xbb9: vbb9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbb8(0x10000000000000000000000000000000000000000), vbb2(0x1)
    0xbba: vbba(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vbb9(0xffffffffffffffffffffffffffffffffffffffff)
    0xbbb: vbbb = AND vbba(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vbb1
    0xbbc: vbbc(0x1) = CONST 
    0xbbe: vbbe(0x1) = CONST 
    0xbc0: vbc0(0xa0) = CONST 
    0xbc2: vbc2(0x10000000000000000000000000000000000000000) = SHL vbc0(0xa0), vbbe(0x1)
    0xbc3: vbc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc2(0x10000000000000000000000000000000000000000), vbbc(0x1)
    0xbc7: vbc7 = AND vbc3(0xffffffffffffffffffffffffffffffffffffffff), v488
    0xbcb: vbcb = OR vbc7, vbbb
    0xbcd: SSTORE vbae(0x3), vbcb
    0xbce: JUMP v468(0x6676)

    Begin block 0x6676
    prev=[0xbad], succ=[]
    =================================
    0x6677: STOP 

}

function myRootNode()() public {
    Begin block 0x48d
    prev=[], succ=[0x495, 0x499]
    =================================
    0x48e: v48e = CALLVALUE 
    0x490: v490 = ISZERO v48e
    0x491: v491(0x499) = CONST 
    0x494: JUMPI v491(0x499), v490

    Begin block 0x495
    prev=[0x48d], succ=[]
    =================================
    0x495: v495(0x0) = CONST 
    0x498: REVERT v495(0x0), v495(0x0)

    Begin block 0x499
    prev=[0x48d], succ=[0xbcf]
    =================================
    0x49b: v49b(0x6697) = CONST 
    0x49e: v49e(0xbcf) = CONST 
    0x4a1: JUMP v49e(0xbcf)

    Begin block 0xbcf
    prev=[0x499], succ=[0x6697]
    =================================
    0xbd0: vbd0(0x2) = CONST 
    0xbd2: vbd2 = SLOAD vbd0(0x2)
    0xbd4: JUMP v49b(0x6697)

    Begin block 0x6697
    prev=[0xbcf], succ=[]
    =================================
    0x6698: v6698(0x40) = CONST 
    0x669b: v669b = MLOAD v6698(0x40)
    0x669e: MSTORE v669b, vbd2
    0x669f: v669f = MLOAD v6698(0x40)
    0x66a3: v66a3 = SUB v669b, v669f
    0x66a4: v66a4(0x20) = CONST 
    0x66a6: v66a6 = ADD v66a4(0x20), v66a3
    0x66a8: RETURN v669f, v66a6

}

function 0x4a2(v4a2arg0, v4a2arg1) private {
    Begin block 0x4a2
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4a3: v4a3(0x3) = CONST 
    0x4a5: v4a5 = SLOAD v4a3(0x3)
    0x4a6: v4a6(0x40) = CONST 
    0x4a9: v4a9 = MLOAD v4a6(0x40)
    0x4aa: v4aa(0x70a08231) = CONST 
    0x4af: v4af(0xe0) = CONST 
    0x4b1: v4b1(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v4af(0xe0), v4aa(0x70a08231)
    0x4b3: MSTORE v4a9, v4b1(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x4b4: v4b4 = ADDRESS 
    0x4b5: v4b5(0x4) = CONST 
    0x4b8: v4b8 = ADD v4a9, v4b5(0x4)
    0x4b9: MSTORE v4b8, v4b4
    0x4bb: v4bb = MLOAD v4a6(0x40)
    0x4be: v4be(0x1) = CONST 
    0x4c0: v4c0(0x1) = CONST 
    0x4c2: v4c2(0xa0) = CONST 
    0x4c4: v4c4(0x10000000000000000000000000000000000000000) = SHL v4c2(0xa0), v4c0(0x1)
    0x4c5: v4c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c4(0x10000000000000000000000000000000000000000), v4be(0x1)
    0x4c8: v4c8 = AND v4a2arg0, v4c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ca: v4ca(0xa9059cbb) = CONST 
    0x4d3: v4d3 = AND v4c5(0xffffffffffffffffffffffffffffffffffffffff), v4a5
    0x4d7: v4d7(0x70a08231) = CONST 
    0x4dd: v4dd(0x24) = CONST 
    0x4e1: v4e1 = ADD v4a9, v4dd(0x24)
    0x4e3: v4e3(0x20) = CONST 
    0x4ea: v4ea = SUB v4a9, v4bb
    0x4eb: v4eb = ADD v4ea, v4dd(0x24)
    0x4ef: v4ef = EXTCODESIZE v4c8
    0x4f0: v4f0 = ISZERO v4ef
    0x4f2: v4f2 = ISZERO v4f0
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4a2], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4a2], succ=[0x506, 0x50f]
    =================================
    0x4fd: v4fd = GAS 
    0x4fe: v4fe = STATICCALL v4fd, v4c8, v4bb, v4eb, v4bb, v4e3(0x20)
    0x4ff: v4ff = ISZERO v4fe
    0x501: v501 = ISZERO v4ff
    0x502: v502(0x50f) = CONST 
    0x505: JUMPI v502(0x50f), v501

    Begin block 0x506
    prev=[0x4fb], succ=[]
    =================================
    0x506: v506 = RETURNDATASIZE 
    0x507: v507(0x0) = CONST 
    0x50a: RETURNDATACOPY v507(0x0), v507(0x0), v506
    0x50b: v50b = RETURNDATASIZE 
    0x50c: v50c(0x0) = CONST 
    0x50e: REVERT v50c(0x0), v50b

    Begin block 0x50f
    prev=[0x4fb], succ=[0x521, 0x525]
    =================================
    0x514: v514(0x40) = CONST 
    0x516: v516 = MLOAD v514(0x40)
    0x517: v517 = RETURNDATASIZE 
    0x518: v518(0x20) = CONST 
    0x51b: v51b = LT v517, v518(0x20)
    0x51c: v51c = ISZERO v51b
    0x51d: v51d(0x525) = CONST 
    0x520: JUMPI v51d(0x525), v51c

    Begin block 0x521
    prev=[0x50f], succ=[]
    =================================
    0x521: v521(0x0) = CONST 
    0x524: REVERT v521(0x0), v521(0x0)

    Begin block 0x525
    prev=[0x50f], succ=[0x572, 0x576]
    =================================
    0x527: v527 = MLOAD v516
    0x528: v528(0x40) = CONST 
    0x52b: v52b = MLOAD v528(0x40)
    0x52c: v52c(0x1) = CONST 
    0x52e: v52e(0x1) = CONST 
    0x530: v530(0xe0) = CONST 
    0x532: v532(0x100000000000000000000000000000000000000000000000000000000) = SHL v530(0xe0), v52e(0x1)
    0x533: v533(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v532(0x100000000000000000000000000000000000000000000000000000000), v52c(0x1)
    0x534: v534(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v533(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x535: v535(0xe0) = CONST 
    0x539: v539 = SHL v535(0xe0), v4ca(0xa9059cbb)
    0x53a: v53a = AND v539, v534(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x53c: MSTORE v52b, v53a
    0x53d: v53d(0x1) = CONST 
    0x53f: v53f(0x1) = CONST 
    0x541: v541(0xa0) = CONST 
    0x543: v543(0x10000000000000000000000000000000000000000) = SHL v541(0xa0), v53f(0x1)
    0x544: v544(0xffffffffffffffffffffffffffffffffffffffff) = SUB v543(0x10000000000000000000000000000000000000000), v53d(0x1)
    0x547: v547 = AND v4d3, v544(0xffffffffffffffffffffffffffffffffffffffff)
    0x548: v548(0x4) = CONST 
    0x54b: v54b = ADD v52b, v548(0x4)
    0x54c: MSTORE v54b, v547
    0x54d: v54d(0x24) = CONST 
    0x550: v550 = ADD v52b, v54d(0x24)
    0x554: MSTORE v550, v527
    0x555: v555 = MLOAD v528(0x40)
    0x556: v556(0x44) = CONST 
    0x55a: v55a = ADD v52b, v556(0x44)
    0x55c: v55c(0x20) = CONST 
    0x563: v563 = SUB v52b, v555
    0x564: v564 = ADD v563, v556(0x44)
    0x566: v566(0x0) = CONST 
    0x56a: v56a = EXTCODESIZE v4c8
    0x56b: v56b = ISZERO v56a
    0x56d: v56d = ISZERO v56b
    0x56e: v56e(0x576) = CONST 
    0x571: JUMPI v56e(0x576), v56d

    Begin block 0x572
    prev=[0x525], succ=[]
    =================================
    0x572: v572(0x0) = CONST 
    0x575: REVERT v572(0x0), v572(0x0)

    Begin block 0x576
    prev=[0x525], succ=[0x581, 0x58a]
    =================================
    0x578: v578 = GAS 
    0x579: v579 = CALL v578, v4c8, v566(0x0), v555, v564, v555, v55c(0x20)
    0x57a: v57a = ISZERO v579
    0x57c: v57c = ISZERO v57a
    0x57d: v57d(0x58a) = CONST 
    0x580: JUMPI v57d(0x58a), v57c

    Begin block 0x581
    prev=[0x576], succ=[]
    =================================
    0x581: v581 = RETURNDATASIZE 
    0x582: v582(0x0) = CONST 
    0x585: RETURNDATACOPY v582(0x0), v582(0x0), v581
    0x586: v586 = RETURNDATASIZE 
    0x587: v587(0x0) = CONST 
    0x589: REVERT v587(0x0), v586

    Begin block 0x58a
    prev=[0x576], succ=[0x59c, 0x5a0]
    =================================
    0x58f: v58f(0x40) = CONST 
    0x591: v591 = MLOAD v58f(0x40)
    0x592: v592 = RETURNDATASIZE 
    0x593: v593(0x20) = CONST 
    0x596: v596 = LT v592, v593(0x20)
    0x597: v597 = ISZERO v596
    0x598: v598(0x5a0) = CONST 
    0x59b: JUMPI v598(0x5a0), v597

    Begin block 0x59c
    prev=[0x58a], succ=[]
    =================================
    0x59c: v59c(0x0) = CONST 
    0x59f: REVERT v59c(0x0), v59c(0x0)

    Begin block 0x5a0
    prev=[0x58a], succ=[]
    =================================
    0x5a5: RETURNPRIVATE v4a2arg1

}

function 0x5c2(v5c2arg0, v5c2arg1) private {
    Begin block 0x5c2
    prev=[], succ=[0x5d5, 0x5d9]
    =================================
    0x5c3: v5c3(0x3) = CONST 
    0x5c5: v5c5 = SLOAD v5c3(0x3)
    0x5c6: v5c6(0x1) = CONST 
    0x5c8: v5c8(0x1) = CONST 
    0x5ca: v5ca(0xa0) = CONST 
    0x5cc: v5cc(0x10000000000000000000000000000000000000000) = SHL v5ca(0xa0), v5c8(0x1)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cc(0x10000000000000000000000000000000000000000), v5c6(0x1)
    0x5ce: v5ce = AND v5cd(0xffffffffffffffffffffffffffffffffffffffff), v5c5
    0x5cf: v5cf = CALLER 
    0x5d0: v5d0 = EQ v5cf, v5ce
    0x5d1: v5d1(0x5d9) = CONST 
    0x5d4: JUMPI v5d1(0x5d9), v5d0

    Begin block 0x5d5
    prev=[0x5c2], succ=[]
    =================================
    0x5d5: v5d5(0x0) = CONST 
    0x5d8: REVERT v5d5(0x0), v5d5(0x0)

    Begin block 0x5d9
    prev=[0x5c2], succ=[0x628, 0x62c]
    =================================
    0x5da: v5da(0x0) = CONST 
    0x5dd: v5dd = SLOAD v5da(0x0)
    0x5de: v5de(0x2) = CONST 
    0x5e0: v5e0 = SLOAD v5de(0x2)
    0x5e1: v5e1(0x40) = CONST 
    0x5e4: v5e4 = MLOAD v5e1(0x40)
    0x5e5: v5e5(0x5b0fc9c3) = CONST 
    0x5ea: v5ea(0xe0) = CONST 
    0x5ec: v5ec(0x5b0fc9c300000000000000000000000000000000000000000000000000000000) = SHL v5ea(0xe0), v5e5(0x5b0fc9c3)
    0x5ee: MSTORE v5e4, v5ec(0x5b0fc9c300000000000000000000000000000000000000000000000000000000)
    0x5ef: v5ef(0x4) = CONST 
    0x5f2: v5f2 = ADD v5e4, v5ef(0x4)
    0x5f6: MSTORE v5f2, v5e0
    0x5f7: v5f7(0x1) = CONST 
    0x5f9: v5f9(0x1) = CONST 
    0x5fb: v5fb(0xa0) = CONST 
    0x5fd: v5fd(0x10000000000000000000000000000000000000000) = SHL v5fb(0xa0), v5f9(0x1)
    0x5fe: v5fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5fd(0x10000000000000000000000000000000000000000), v5f7(0x1)
    0x601: v601 = AND v5fe(0xffffffffffffffffffffffffffffffffffffffff), v5c2arg0
    0x602: v602(0x24) = CONST 
    0x605: v605 = ADD v5e4, v602(0x24)
    0x606: MSTORE v605, v601
    0x608: v608 = MLOAD v5e1(0x40)
    0x60a: v60a = AND v5dd, v5fe(0xffffffffffffffffffffffffffffffffffffffff)
    0x60c: v60c(0x5b0fc9c3) = CONST 
    0x612: v612(0x44) = CONST 
    0x616: v616 = ADD v5e4, v612(0x44)
    0x61a: v61a = SUB v5e4, v608
    0x61b: v61b = ADD v61a, v612(0x44)
    0x620: v620 = EXTCODESIZE v60a
    0x621: v621 = ISZERO v620
    0x623: v623 = ISZERO v621
    0x624: v624(0x62c) = CONST 
    0x627: JUMPI v624(0x62c), v623

    Begin block 0x628
    prev=[0x5d9], succ=[]
    =================================
    0x628: v628(0x0) = CONST 
    0x62b: REVERT v628(0x0), v628(0x0)

    Begin block 0x62c
    prev=[0x5d9], succ=[0x637, 0x640]
    =================================
    0x62e: v62e = GAS 
    0x62f: v62f = CALL v62e, v60a, v5da(0x0), v608, v61b, v608, v5da(0x0)
    0x630: v630 = ISZERO v62f
    0x632: v632 = ISZERO v630
    0x633: v633(0x640) = CONST 
    0x636: JUMPI v633(0x640), v632

    Begin block 0x637
    prev=[0x62c], succ=[]
    =================================
    0x637: v637 = RETURNDATASIZE 
    0x638: v638(0x0) = CONST 
    0x63b: RETURNDATACOPY v638(0x0), v638(0x0), v637
    0x63c: v63c = RETURNDATASIZE 
    0x63d: v63d(0x0) = CONST 
    0x63f: REVERT v63d(0x0), v63c

    Begin block 0x640
    prev=[0x62c], succ=[]
    =================================
    0x646: RETURNPRIVATE v5c2arg1

}

function fallback()() public {
    Begin block 0x6364
    prev=[], succ=[]
    =================================
    0x6365: STOP 

}

function 0x9e0(v9e0arg0) private {
    Begin block 0x9e0
    prev=[], succ=[0xa11, 0xa1a]
    =================================
    0x9e1: v9e1(0x3) = CONST 
    0x9e3: v9e3 = SLOAD v9e1(0x3)
    0x9e4: v9e4(0x40) = CONST 
    0x9e6: v9e6 = MLOAD v9e4(0x40)
    0x9e7: v9e7(0x1) = CONST 
    0x9e9: v9e9(0x1) = CONST 
    0x9eb: v9eb(0xa0) = CONST 
    0x9ed: v9ed(0x10000000000000000000000000000000000000000) = SHL v9eb(0xa0), v9e9(0x1)
    0x9ee: v9ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ed(0x10000000000000000000000000000000000000000), v9e7(0x1)
    0x9f1: v9f1 = AND v9e3, v9ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f3: v9f3 = ADDRESS 
    0x9f4: v9f4 = BALANCE v9f3
    0x9f6: v9f6 = ISZERO v9f4
    0x9f7: v9f7(0x8fc) = CONST 
    0x9fa: v9fa = MUL v9f7(0x8fc), v9f6
    0x9fc: v9fc(0x0) = CONST 
    0xa04: va04 = CALL v9fa, v9f1, v9f4, v9e6, v9fc(0x0), v9e6, v9fc(0x0)
    0xa0a: va0a = ISZERO va04
    0xa0c: va0c = ISZERO va0a
    0xa0d: va0d(0xa1a) = CONST 
    0xa10: JUMPI va0d(0xa1a), va0c

    Begin block 0xa11
    prev=[0x9e0], succ=[]
    =================================
    0xa11: va11 = RETURNDATASIZE 
    0xa12: va12(0x0) = CONST 
    0xa15: RETURNDATACOPY va12(0x0), va12(0x0), va11
    0xa16: va16 = RETURNDATASIZE 
    0xa17: va17(0x0) = CONST 
    0xa19: REVERT va17(0x0), va16

    Begin block 0xa1a
    prev=[0x9e0], succ=[]
    =================================
    0xa1c: RETURNPRIVATE v9e0arg0

}

function 0xbd5(vbd5arg0, vbd5arg1, vbd5arg2) private {
    Begin block 0xbd5
    prev=[], succ=[0xbf4]
    =================================
    0xbd6: vbd6(0x0) = CONST 
    0xbd9: vbd9 = SLOAD vbd6(0x0)
    0xbde: vbde(0x1) = CONST 
    0xbe0: vbe0(0x1) = CONST 
    0xbe2: vbe2(0xa0) = CONST 
    0xbe4: vbe4(0x10000000000000000000000000000000000000000) = SHL vbe2(0xa0), vbe0(0x1)
    0xbe5: vbe5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbe4(0x10000000000000000000000000000000000000000), vbde(0x1)
    0xbe6: vbe6 = AND vbe5(0xffffffffffffffffffffffffffffffffffffffff), vbd9
    0xbe7: vbe7(0x2571be3) = CONST 
    0xbec: vbec(0xbf4) = CONST 
    0xbf0: vbf0(0xdeb) = CONST 
    0xbf3: vbf3_0 = CALLPRIVATE vbf0(0xdeb), vbd5arg1, vbec(0xbf4)

    Begin block 0xbf4
    prev=[0xbd5], succ=[0xc24, 0xc28]
    =================================
    0xbf5: vbf5(0x40) = CONST 
    0xbf7: vbf7 = MLOAD vbf5(0x40)
    0xbf9: vbf9(0xffffffff) = CONST 
    0xbfe: vbfe = AND vbf9(0xffffffff), vbe7(0x2571be3)
    0xbff: vbff(0xe0) = CONST 
    0xc01: vc01 = SHL vbff(0xe0), vbfe
    0xc03: MSTORE vbf7, vc01
    0xc04: vc04(0x4) = CONST 
    0xc06: vc06 = ADD vc04(0x4), vbf7
    0xc0a: MSTORE vc06, vbf3_0
    0xc0b: vc0b(0x20) = CONST 
    0xc0d: vc0d = ADD vc0b(0x20), vc06
    0xc11: vc11(0x20) = CONST 
    0xc13: vc13(0x40) = CONST 
    0xc15: vc15 = MLOAD vc13(0x40)
    0xc18: vc18 = SUB vc0d, vc15
    0xc1c: vc1c = EXTCODESIZE vbe6
    0xc1d: vc1d = ISZERO vc1c
    0xc1f: vc1f = ISZERO vc1d
    0xc20: vc20(0xc28) = CONST 
    0xc23: JUMPI vc20(0xc28), vc1f

    Begin block 0xc24
    prev=[0xbf4], succ=[]
    =================================
    0xc24: vc24(0x0) = CONST 
    0xc27: REVERT vc24(0x0), vc24(0x0)

    Begin block 0xc28
    prev=[0xbf4], succ=[0xc33, 0xc3c]
    =================================
    0xc2a: vc2a = GAS 
    0xc2b: vc2b = STATICCALL vc2a, vbe6, vc15, vc18, vc15, vc11(0x20)
    0xc2c: vc2c = ISZERO vc2b
    0xc2e: vc2e = ISZERO vc2c
    0xc2f: vc2f(0xc3c) = CONST 
    0xc32: JUMPI vc2f(0xc3c), vc2e

    Begin block 0xc33
    prev=[0xc28], succ=[]
    =================================
    0xc33: vc33 = RETURNDATASIZE 
    0xc34: vc34(0x0) = CONST 
    0xc37: RETURNDATACOPY vc34(0x0), vc34(0x0), vc33
    0xc38: vc38 = RETURNDATASIZE 
    0xc39: vc39(0x0) = CONST 
    0xc3b: REVERT vc39(0x0), vc38

    Begin block 0xc3c
    prev=[0xc28], succ=[0xc4e, 0xc52]
    =================================
    0xc41: vc41(0x40) = CONST 
    0xc43: vc43 = MLOAD vc41(0x40)
    0xc44: vc44 = RETURNDATASIZE 
    0xc45: vc45(0x20) = CONST 
    0xc48: vc48 = LT vc44, vc45(0x20)
    0xc49: vc49 = ISZERO vc48
    0xc4a: vc4a(0xc52) = CONST 
    0xc4d: JUMPI vc4a(0xc52), vc49

    Begin block 0xc4e
    prev=[0xc3c], succ=[]
    =================================
    0xc4e: vc4e(0x0) = CONST 
    0xc51: REVERT vc4e(0x0), vc4e(0x0)

    Begin block 0xc52
    prev=[0xc3c], succ=[0xc67, 0xc74]
    =================================
    0xc54: vc54 = MLOAD vc43
    0xc57: vc57(0x1) = CONST 
    0xc59: vc59(0x1) = CONST 
    0xc5b: vc5b(0xa0) = CONST 
    0xc5d: vc5d(0x10000000000000000000000000000000000000000) = SHL vc5b(0xa0), vc59(0x1)
    0xc5e: vc5e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5d(0x10000000000000000000000000000000000000000), vc57(0x1)
    0xc60: vc60 = AND vc54, vc5e(0xffffffffffffffffffffffffffffffffffffffff)
    0xc61: vc61 = ISZERO vc60
    0xc63: vc63(0xc74) = CONST 
    0xc66: JUMPI vc63(0xc74), vc61

    Begin block 0xc67
    prev=[0xc52], succ=[0xc74]
    =================================
    0xc68: vc68(0x1) = CONST 
    0xc6a: vc6a(0x1) = CONST 
    0xc6c: vc6c(0xa0) = CONST 
    0xc6e: vc6e(0x10000000000000000000000000000000000000000) = SHL vc6c(0xa0), vc6a(0x1)
    0xc6f: vc6f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc6e(0x10000000000000000000000000000000000000000), vc68(0x1)
    0xc71: vc71 = AND vc54, vc6f(0xffffffffffffffffffffffffffffffffffffffff)
    0xc72: vc72 = CALLER 
    0xc73: vc73 = EQ vc72, vc71
    0x1d82: v1d82(0xc74) = CONST 
    0x1da2: JUMP v1d82(0xc74)

    Begin block 0xc74
    prev=[0xc52, 0xc67], succ=[0xc79, 0xc7d]
    =================================
    0xc74_0x0: vc74_0 = PHI vc61, vc73
    0xc75: vc75(0xc7d) = CONST 
    0xc78: JUMPI vc75(0xc7d), vc74_0

    Begin block 0xc79
    prev=[0xc74], succ=[]
    =================================
    0xc79: vc79(0x0) = CONST 
    0xc7c: REVERT vc79(0x0), vc79(0x0)

    Begin block 0xc7d
    prev=[0xc74], succ=[0xc93]
    =================================
    0xc7e: vc7e(0x0) = CONST 
    0xc81: vc81(0x40) = CONST 
    0xc83: vc83 = MLOAD vc81(0x40)
    0xc84: vc84(0x20) = CONST 
    0xc86: vc86 = ADD vc84(0x20), vc83
    0xc8a: vc8a = MLOAD vbd5arg1
    0xc8c: vc8c(0x20) = CONST 
    0xc8e: vc8e = ADD vc8c(0x20), vbd5arg1
    0x2782: v2782(0xc93) = CONST 
    0x27a2: JUMP v2782(0xc93)

    Begin block 0xc93
    prev=[0xc7d, 0xc9c], succ=[0xc9c, 0xcb2]
    =================================
    0xc93_0x2: vc93_2 = PHI vc8a, vca5
    0xc94: vc94(0x20) = CONST 
    0xc97: vc97 = LT vc93_2, vc94(0x20)
    0xc98: vc98(0xcb2) = CONST 
    0xc9b: JUMPI vc98(0xcb2), vc97

    Begin block 0xc9c
    prev=[0xc93], succ=[0xc93]
    =================================
    0xc9c_0x0: vc9c_0 = PHI vc8e, vcad
    0xc9c_0x1: vc9c_1 = PHI vc86, vcab
    0xc9c_0x2: vc9c_2 = PHI vc8a, vca5
    0xc9d: vc9d = MLOAD vc9c_0
    0xc9f: MSTORE vc9c_1, vc9d
    0xca0: vca0(0x1f) = CONST 
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT vca0(0x1f)
    0xca5: vca5 = ADD vc9c_2, vca2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xca7: vca7(0x20) = CONST 
    0xcab: vcab = ADD vca7(0x20), vc9c_1
    0xcad: vcad = ADD vca7(0x20), vc9c_0
    0xcae: vcae(0xc93) = CONST 
    0xcb1: JUMP vcae(0xc93)

    Begin block 0xcb2
    prev=[0xc93], succ=[0xd41, 0xd45]
    =================================
    0xcb2_0x0: vcb2_0 = PHI vc8e, vcad
    0xcb2_0x1: vcb2_1 = PHI vc86, vcab
    0xcb2_0x2: vcb2_2 = PHI vc8a, vca5
    0xcb3: vcb3 = MLOAD vcb2_0
    0xcb5: vcb5 = MLOAD vcb2_1
    0xcb6: vcb6(0x20) = CONST 
    0xcba: vcba = SUB vcb6(0x20), vcb2_2
    0xcbb: vcbb(0x100) = CONST 
    0xcbe: vcbe = EXP vcbb(0x100), vcba
    0xcbf: vcbf(0x0) = CONST 
    0xcc1: vcc1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vcbf(0x0)
    0xcc2: vcc2 = ADD vcc1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vcbe
    0xcc4: vcc4 = NOT vcc2
    0xcc7: vcc7 = AND vcb3, vcc4
    0xcc9: vcc9 = AND vcc2, vcb5
    0xcca: vcca = OR vcc9, vcc7
    0xccc: MSTORE vcb2_1, vcca
    0xccd: vccd(0x40) = CONST 
    0xcd0: vcd0 = MLOAD vccd(0x40)
    0xcd4: vcd4 = ADD vc86, vc8a
    0xcd7: vcd7 = SUB vcd4, vcd0
    0xcd8: vcd8(0x1f) = CONST 
    0xcda: vcda(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT vcd8(0x1f)
    0xcdb: vcdb = ADD vcda(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), vcd7
    0xcdd: MSTORE vcd0, vcdb
    0xce0: MSTORE vccd(0x40), vcd4
    0xce2: vce2 = MLOAD vcd0
    0xce6: vce6 = ADD vcb6(0x20), vcd0
    0xcea: vcea = SHA3 vce6, vce2
    0xceb: vceb(0x0) = CONST 
    0xcee: vcee = SLOAD vceb(0x0)
    0xcef: vcef(0x2) = CONST 
    0xcf1: vcf1 = SLOAD vcef(0x2)
    0xcf2: vcf2(0x6ab5923) = CONST 
    0xcf7: vcf7(0xe0) = CONST 
    0xcf9: vcf9(0x6ab592300000000000000000000000000000000000000000000000000000000) = SHL vcf7(0xe0), vcf2(0x6ab5923)
    0xcfb: MSTORE vcd4, vcf9(0x6ab592300000000000000000000000000000000000000000000000000000000)
    0xcfc: vcfc(0x4) = CONST 
    0xcff: vcff = ADD vcd4, vcfc(0x4)
    0xd00: MSTORE vcff, vcf1
    0xd01: vd01(0x24) = CONST 
    0xd04: vd04 = ADD vcd4, vd01(0x24)
    0xd07: MSTORE vd04, vcea
    0xd08: vd08 = ADDRESS 
    0xd09: vd09(0x44) = CONST 
    0xd0c: vd0c = ADD vcd4, vd09(0x44)
    0xd0d: MSTORE vd0c, vd08
    0xd0f: vd0f = MLOAD vccd(0x40)
    0xd13: vd13(0x1) = CONST 
    0xd15: vd15(0x1) = CONST 
    0xd17: vd17(0xa0) = CONST 
    0xd19: vd19(0x10000000000000000000000000000000000000000) = SHL vd17(0xa0), vd15(0x1)
    0xd1a: vd1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd19(0x10000000000000000000000000000000000000000), vd13(0x1)
    0xd1d: vd1d = AND vcee, vd1a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd20: vd20(0x6ab5923) = CONST 
    0xd27: vd27(0x64) = CONST 
    0xd2b: vd2b = ADD vcd4, vd27(0x64)
    0xd33: vd33 = SUB vcd4, vd0f
    0xd34: vd34 = ADD vd33, vd27(0x64)
    0xd39: vd39 = EXTCODESIZE vd1d
    0xd3a: vd3a = ISZERO vd39
    0xd3c: vd3c = ISZERO vd3a
    0xd3d: vd3d(0xd45) = CONST 
    0xd40: JUMPI vd3d(0xd45), vd3c

    Begin block 0xd41
    prev=[0xcb2], succ=[]
    =================================
    0xd41: vd41(0x0) = CONST 
    0xd44: REVERT vd41(0x0), vd41(0x0)

    Begin block 0xd45
    prev=[0xcb2], succ=[0xd50, 0xd59]
    =================================
    0xd47: vd47 = GAS 
    0xd48: vd48 = CALL vd47, vd1d, vceb(0x0), vd0f, vd34, vd0f, vceb(0x0)
    0xd49: vd49 = ISZERO vd48
    0xd4b: vd4b = ISZERO vd49
    0xd4c: vd4c(0xd59) = CONST 
    0xd4f: JUMPI vd4c(0xd59), vd4b

    Begin block 0xd50
    prev=[0xd45], succ=[]
    =================================
    0xd50: vd50 = RETURNDATASIZE 
    0xd51: vd51(0x0) = CONST 
    0xd54: RETURNDATACOPY vd51(0x0), vd51(0x0), vd50
    0xd55: vd55 = RETURNDATASIZE 
    0xd56: vd56(0x0) = CONST 
    0xd58: REVERT vd56(0x0), vd55

    Begin block 0xd59
    prev=[0xd45], succ=[0xd79]
    =================================
    0xd5c: vd5c(0x1) = CONST 
    0xd5e: vd5e = SLOAD vd5c(0x1)
    0xd5f: vd5f(0x1) = CONST 
    0xd61: vd61(0x1) = CONST 
    0xd63: vd63(0xa0) = CONST 
    0xd65: vd65(0x10000000000000000000000000000000000000000) = SHL vd63(0xa0), vd61(0x1)
    0xd66: vd66(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd65(0x10000000000000000000000000000000000000000), vd5f(0x1)
    0xd67: vd67 = AND vd66(0xffffffffffffffffffffffffffffffffffffffff), vd5e
    0xd6a: vd6a(0xd5fa2b00) = CONST 
    0xd71: vd71(0xd79) = CONST 
    0xd75: vd75(0xdeb) = CONST 
    0xd78: vd78_0 = CALLPRIVATE vd75(0xdeb), vbd5arg1, vd71(0xd79)

    Begin block 0xd79
    prev=[0xd59], succ=[0xdc5, 0xdc9]
    =================================
    0xd7b: vd7b(0x40) = CONST 
    0xd7d: vd7d = MLOAD vd7b(0x40)
    0xd7f: vd7f(0xffffffff) = CONST 
    0xd84: vd84 = AND vd7f(0xffffffff), vd6a(0xd5fa2b00)
    0xd85: vd85(0xe0) = CONST 
    0xd87: vd87 = SHL vd85(0xe0), vd84
    0xd89: MSTORE vd7d, vd87
    0xd8a: vd8a(0x4) = CONST 
    0xd8c: vd8c = ADD vd8a(0x4), vd7d
    0xd90: MSTORE vd8c, vd78_0
    0xd91: vd91(0x20) = CONST 
    0xd93: vd93 = ADD vd91(0x20), vd8c
    0xd95: vd95(0x1) = CONST 
    0xd97: vd97(0x1) = CONST 
    0xd99: vd99(0xa0) = CONST 
    0xd9b: vd9b(0x10000000000000000000000000000000000000000) = SHL vd99(0xa0), vd97(0x1)
    0xd9c: vd9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd9b(0x10000000000000000000000000000000000000000), vd95(0x1)
    0xd9d: vd9d = AND vd9c(0xffffffffffffffffffffffffffffffffffffffff), vbd5arg0
    0xd9e: vd9e(0x1) = CONST 
    0xda0: vda0(0x1) = CONST 
    0xda2: vda2(0xa0) = CONST 
    0xda4: vda4(0x10000000000000000000000000000000000000000) = SHL vda2(0xa0), vda0(0x1)
    0xda5: vda5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda4(0x10000000000000000000000000000000000000000), vd9e(0x1)
    0xda6: vda6 = AND vda5(0xffffffffffffffffffffffffffffffffffffffff), vd9d
    0xda8: MSTORE vd93, vda6
    0xda9: vda9(0x20) = CONST 
    0xdab: vdab = ADD vda9(0x20), vd93
    0xdb0: vdb0(0x0) = CONST 
    0xdb2: vdb2(0x40) = CONST 
    0xdb4: vdb4 = MLOAD vdb2(0x40)
    0xdb7: vdb7 = SUB vdab, vdb4
    0xdb9: vdb9(0x0) = CONST 
    0xdbd: vdbd = EXTCODESIZE vd67
    0xdbe: vdbe = ISZERO vdbd
    0xdc0: vdc0 = ISZERO vdbe
    0xdc1: vdc1(0xdc9) = CONST 
    0xdc4: JUMPI vdc1(0xdc9), vdc0

    Begin block 0xdc5
    prev=[0xd79], succ=[]
    =================================
    0xdc5: vdc5(0x0) = CONST 
    0xdc8: REVERT vdc5(0x0), vdc5(0x0)

    Begin block 0xdc9
    prev=[0xd79], succ=[0xdd4, 0xddd]
    =================================
    0xdcb: vdcb = GAS 
    0xdcc: vdcc = CALL vdcb, vd67, vdb9(0x0), vdb4, vdb7, vdb4, vdb0(0x0)
    0xdcd: vdcd = ISZERO vdcc
    0xdcf: vdcf = ISZERO vdcd
    0xdd0: vdd0(0xddd) = CONST 
    0xdd3: JUMPI vdd0(0xddd), vdcf

    Begin block 0xdd4
    prev=[0xdc9], succ=[]
    =================================
    0xdd4: vdd4 = RETURNDATASIZE 
    0xdd5: vdd5(0x0) = CONST 
    0xdd8: RETURNDATACOPY vdd5(0x0), vdd5(0x0), vdd4
    0xdd9: vdd9 = RETURNDATASIZE 
    0xdda: vdda(0x0) = CONST 
    0xddc: REVERT vdda(0x0), vdd9

    Begin block 0xddd
    prev=[0xdc9], succ=[]
    =================================
    0xdea: RETURNPRIVATE vbd5arg2, vcea

}

function 0xdeb(vdebarg0, vdebarg1) private {
    Begin block 0xdeb
    prev=[], succ=[0xe02]
    =================================
    0xdec: vdec(0x0) = CONST 
    0xdf0: vdf0(0x40) = CONST 
    0xdf2: vdf2 = MLOAD vdf0(0x40)
    0xdf3: vdf3(0x20) = CONST 
    0xdf5: vdf5 = ADD vdf3(0x20), vdf2
    0xdf9: vdf9 = MLOAD vdebarg0
    0xdfb: vdfb(0x20) = CONST 
    0xdfd: vdfd = ADD vdfb(0x20), vdebarg0
    0x3182: v3182(0xe02) = CONST 
    0x31a2: JUMP v3182(0xe02)

    Begin block 0xe02
    prev=[0xdeb, 0xe0b], succ=[0xe0b, 0xe21]
    =================================
    0xe02_0x2: ve02_2 = PHI vdf9, ve14
    0xe03: ve03(0x20) = CONST 
    0xe06: ve06 = LT ve02_2, ve03(0x20)
    0xe07: ve07(0xe21) = CONST 
    0xe0a: JUMPI ve07(0xe21), ve06

    Begin block 0xe0b
    prev=[0xe02], succ=[0xe02]
    =================================
    0xe0b_0x0: ve0b_0 = PHI vdfd, ve1c
    0xe0b_0x1: ve0b_1 = PHI vdf5, ve1a
    0xe0b_0x2: ve0b_2 = PHI vdf9, ve14
    0xe0c: ve0c = MLOAD ve0b_0
    0xe0e: MSTORE ve0b_1, ve0c
    0xe0f: ve0f(0x1f) = CONST 
    0xe11: ve11(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT ve0f(0x1f)
    0xe14: ve14 = ADD ve0b_2, ve11(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xe16: ve16(0x20) = CONST 
    0xe1a: ve1a = ADD ve16(0x20), ve0b_1
    0xe1c: ve1c = ADD ve16(0x20), ve0b_0
    0xe1d: ve1d(0xe02) = CONST 
    0xe20: JUMP ve1d(0xe02)

    Begin block 0xe21
    prev=[0xe02], succ=[]
    =================================
    0xe21_0x0: ve21_0 = PHI vdfd, ve1c
    0xe21_0x1: ve21_1 = PHI vdf5, ve1a
    0xe21_0x2: ve21_2 = PHI vdf9, ve14
    0xe22: ve22 = MLOAD ve21_0
    0xe24: ve24 = MLOAD ve21_1
    0xe25: ve25(0x20) = CONST 
    0xe29: ve29 = SUB ve25(0x20), ve21_2
    0xe2a: ve2a(0x100) = CONST 
    0xe2d: ve2d = EXP ve2a(0x100), ve29
    0xe2e: ve2e(0x0) = CONST 
    0xe30: ve30(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve2e(0x0)
    0xe31: ve31 = ADD ve30(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), ve2d
    0xe33: ve33 = NOT ve31
    0xe36: ve36 = AND ve22, ve33
    0xe38: ve38 = AND ve31, ve24
    0xe39: ve39 = OR ve38, ve36
    0xe3b: MSTORE ve21_1, ve39
    0xe3c: ve3c(0x40) = CONST 
    0xe3f: ve3f = MLOAD ve3c(0x40)
    0xe43: ve43 = ADD vdf5, vdf9
    0xe46: ve46 = SUB ve43, ve3f
    0xe47: ve47(0x1f) = CONST 
    0xe49: ve49(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT ve47(0x1f)
    0xe4a: ve4a = ADD ve49(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), ve46
    0xe4c: MSTORE ve3f, ve4a
    0xe4f: MSTORE ve3c(0x40), ve43
    0xe51: ve51 = MLOAD ve3f
    0xe54: ve54 = ADD ve25(0x20), ve3f
    0xe58: ve58 = SHA3 ve54, ve51
    0xe59: ve59(0x2) = CONST 
    0xe5b: ve5b = SLOAD ve59(0x2)
    0xe5e: ve5e = ADD ve25(0x20), ve43
    0xe5f: MSTORE ve5e, ve5b
    0xe62: ve62 = ADD ve3c(0x40), ve43
    0xe63: MSTORE ve62, ve58
    0xe65: ve65 = MLOAD ve3c(0x40)
    0xe68: ve68 = SUB ve43, ve65
    0xe6a: ve6a = ADD ve3c(0x40), ve68
    0xe6c: MSTORE ve65, ve6a
    0xe6d: ve6d(0x60) = CONST 
    0xe71: ve71 = ADD ve43, ve6d(0x60)
    0xe74: MSTORE ve3c(0x40), ve71
    0xe76: ve76 = MLOAD ve65
    0xe78: ve78 = ADD ve25(0x20), ve65
    0xe7c: ve7c = SHA3 ve78, ve76
    0xe85: RETURNPRIVATE vdebarg1, ve7c

}

