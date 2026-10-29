// ---- Gigahorse recovered facts ----
// Contract: b05_contract_049
// Public functions (12):
//   canBet()  [0x55ec671a]
//   changeBet(uint256)  [0xedd7bb75]
//   contractAddress()  [0xf6b4dfb4]
//   currentBet()  [0xd504cb65]
//   currentGame(address)  [0x65704506]
//   currentPlayersRequired(address)  [0xca1a6a0]
//   fallback()  [0x00000000]
//   lastWinner()  [0xfe188184]
//   owner()  [0x8da5cb5b]
//   placeBet(uint256)  [0x10fe7c48]
//   playerCount(address)  [0x6246d7fb]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (11 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
// Access-guarded functions (2):
//   changeBet(uint256) guarded by stor0x9_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x9_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1035c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x8b5c: v8b5c(0x1035c) = CONST 
    0x8b7c: JUMPI v8b5c(0x1035c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x10d5c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xca1a6a0) = CONST 
    0x3b: v3b = EQ v34, v35(0xca1a6a0)
    0x955c: v955c(0x10d5c) = CONST 
    0x957c: JUMPI v955c(0x10d5c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x1175c]
    =================================
    0x41: v41(0x10fe7c48) = CONST 
    0x46: v46 = EQ v41(0x10fe7c48), v34
    0x9f5c: v9f5c(0x1175c) = CONST 
    0x9f7c: JUMPI v9f5c(0x1175c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x1215c]
    =================================
    0x4c: v4c(0x55ec671a) = CONST 
    0x51: v51 = EQ v4c(0x55ec671a), v34
    0xa95c: va95c(0x1215c) = CONST 
    0xa97c: JUMPI va95c(0x1215c), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x12b5c]
    =================================
    0x57: v57(0x6246d7fb) = CONST 
    0x5c: v5c = EQ v57(0x6246d7fb), v34
    0xb35c: vb35c(0x12b5c) = CONST 
    0xb37c: JUMPI vb35c(0x12b5c), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x1355c]
    =================================
    0x62: v62(0x65704506) = CONST 
    0x67: v67 = EQ v62(0x65704506), v34
    0xbd5c: vbd5c(0x1355c) = CONST 
    0xbd7c: JUMPI vbd5c(0x1355c), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x13f5c]
    =================================
    0x6d: v6d(0x8da5cb5b) = CONST 
    0x72: v72 = EQ v6d(0x8da5cb5b), v34
    0xc75c: vc75c(0x13f5c) = CONST 
    0xc77c: JUMPI vc75c(0x13f5c), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x1495c]
    =================================
    0x78: v78(0xd504cb65) = CONST 
    0x7d: v7d = EQ v78(0xd504cb65), v34
    0xd15c: vd15c(0x1495c) = CONST 
    0xd17c: JUMPI vd15c(0x1495c), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x1535c]
    =================================
    0x83: v83(0xedd7bb75) = CONST 
    0x88: v88 = EQ v83(0xedd7bb75), v34
    0xdb5c: vdb5c(0x1535c) = CONST 
    0xdb7c: JUMPI vdb5c(0x1535c), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x15d5c]
    =================================
    0x8e: v8e(0xf2fde38b) = CONST 
    0x93: v93 = EQ v8e(0xf2fde38b), v34
    0xe55c: ve55c(0x15d5c) = CONST 
    0xe57c: JUMPI ve55c(0x15d5c), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x1675c]
    =================================
    0x99: v99(0xf6b4dfb4) = CONST 
    0x9e: v9e = EQ v99(0xf6b4dfb4), v34
    0xef5c: vef5c(0x1675c) = CONST 
    0xef7c: JUMPI vef5c(0x1675c), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0x1035c, 0x1715c]
    =================================
    0xa4: va4(0xfe188184) = CONST 
    0xa9: va9 = EQ va4(0xfe188184), v34
    0xf95c: vf95c(0x1715c) = CONST 
    0xf97c: JUMPI vf95c(0x1715c), va9

    Begin block 0x1035c
    prev=[0x0, 0xa3], succ=[]
    =================================
    0x1037c: v1037c(0xae) = CONST 
    0x1039c: CALLPRIVATE v1037c(0xae)

    Begin block 0x1715c
    prev=[0xa3], succ=[]
    =================================
    0x1717c: v1717c(0x1f9) = CONST 
    0x1719c: CALLPRIVATE v1717c(0x1f9)

    Begin block 0x1675c
    prev=[0x98], succ=[]
    =================================
    0x1677c: v1677c(0x1e6) = CONST 
    0x1679c: CALLPRIVATE v1677c(0x1e6)

    Begin block 0x15d5c
    prev=[0x8d], succ=[]
    =================================
    0x15d7c: v15d7c(0x1c7) = CONST 
    0x15d9c: CALLPRIVATE v15d7c(0x1c7)

    Begin block 0x1535c
    prev=[0x82], succ=[]
    =================================
    0x1537c: v1537c(0x1b1) = CONST 
    0x1539c: CALLPRIVATE v1537c(0x1b1)

    Begin block 0x1495c
    prev=[0x77], succ=[]
    =================================
    0x1497c: v1497c(0x19e) = CONST 
    0x1499c: CALLPRIVATE v1497c(0x19e)

    Begin block 0x13f5c
    prev=[0x6c], succ=[]
    =================================
    0x13f7c: v13f7c(0x16f) = CONST 
    0x13f9c: CALLPRIVATE v13f7c(0x16f)

    Begin block 0x1355c
    prev=[0x61], succ=[]
    =================================
    0x1357c: v1357c(0x150) = CONST 
    0x1359c: CALLPRIVATE v1357c(0x150)

    Begin block 0x12b5c
    prev=[0x56], succ=[]
    =================================
    0x12b7c: v12b7c(0x131) = CONST 
    0x12b9c: CALLPRIVATE v12b7c(0x131)

    Begin block 0x1215c
    prev=[0x4b], succ=[]
    =================================
    0x1217c: v1217c(0xf1) = CONST 
    0x1219c: CALLPRIVATE v1217c(0xf1)

    Begin block 0x1175c
    prev=[0x40], succ=[]
    =================================
    0x1177c: v1177c(0xe4) = CONST 
    0x1179c: CALLPRIVATE v1177c(0xe4)

    Begin block 0x10d5c
    prev=[0xd], succ=[]
    =================================
    0x10d7c: v10d7c(0xb3) = CONST 
    0x10d9c: CALLPRIVATE v10d7c(0xb3)

}

function playerCount(address)() public {
    Begin block 0x131
    prev=[], succ=[0x138, 0x13c]
    =================================
    0x132: v132 = CALLVALUE 
    0x133: v133 = ISZERO v132
    0x134: v134(0x13c) = CONST 
    0x137: JUMPI v134(0x13c), v133

    Begin block 0x138
    prev=[0x131], succ=[]
    =================================
    0x138: v138(0x0) = CONST 
    0x13b: REVERT v138(0x0), v138(0x0)

    Begin block 0x13c
    prev=[0x131], succ=[0x549]
    =================================
    0x13d: v13d(0x4396) = CONST 
    0x140: v140(0x1) = CONST 
    0x142: v142(0xa0) = CONST 
    0x144: v144(0x2) = CONST 
    0x146: v146(0x10000000000000000000000000000000000000000) = EXP v144(0x2), v142(0xa0)
    0x147: v147(0xffffffffffffffffffffffffffffffffffffffff) = SUB v146(0x10000000000000000000000000000000000000000), v140(0x1)
    0x148: v148(0x4) = CONST 
    0x14a: v14a = CALLDATALOAD v148(0x4)
    0x14b: v14b = AND v14a, v147(0xffffffffffffffffffffffffffffffffffffffff)
    0x14c: v14c(0x549) = CONST 
    0x14f: JUMP v14c(0x549)

    Begin block 0x549
    prev=[0x13c], succ=[0x4396]
    =================================
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0x20) = CONST 
    0x54e: MSTORE v54c(0x20), v54a(0x1)
    0x54f: v54f(0x0) = CONST 
    0x553: MSTORE v54f(0x0), v14b
    0x554: v554(0x40) = CONST 
    0x557: v557 = SHA3 v54f(0x0), v554(0x40)
    0x558: v558 = SLOAD v557
    0x55a: JUMP v13d(0x4396)

    Begin block 0x4396
    prev=[0x549], succ=[]
    =================================
    0x4397: v4397(0x40) = CONST 
    0x4399: v4399 = MLOAD v4397(0x40)
    0x439c: MSTORE v4399, v558
    0x439d: v439d(0x20) = CONST 
    0x439f: v439f = ADD v439d(0x20), v4399
    0x43a0: v43a0(0x40) = CONST 
    0x43a2: v43a2 = MLOAD v43a0(0x40)
    0x43a5: v43a5 = SUB v439f, v43a2
    0x43a7: RETURN v43a2, v43a5

}

function currentGame(address)() public {
    Begin block 0x150
    prev=[], succ=[0x157, 0x15b]
    =================================
    0x151: v151 = CALLVALUE 
    0x152: v152 = ISZERO v151
    0x153: v153(0x15b) = CONST 
    0x156: JUMPI v153(0x15b), v152

    Begin block 0x157
    prev=[0x150], succ=[]
    =================================
    0x157: v157(0x0) = CONST 
    0x15a: REVERT v157(0x0), v157(0x0)

    Begin block 0x15b
    prev=[0x150], succ=[0x55b]
    =================================
    0x15c: v15c(0x43c7) = CONST 
    0x15f: v15f(0x1) = CONST 
    0x161: v161(0xa0) = CONST 
    0x163: v163(0x2) = CONST 
    0x165: v165(0x10000000000000000000000000000000000000000) = EXP v163(0x2), v161(0xa0)
    0x166: v166(0xffffffffffffffffffffffffffffffffffffffff) = SUB v165(0x10000000000000000000000000000000000000000), v15f(0x1)
    0x167: v167(0x4) = CONST 
    0x169: v169 = CALLDATALOAD v167(0x4)
    0x16a: v16a = AND v169, v166(0xffffffffffffffffffffffffffffffffffffffff)
    0x16b: v16b(0x55b) = CONST 
    0x16e: JUMP v16b(0x55b)

    Begin block 0x55b
    prev=[0x15b], succ=[0x43c7]
    =================================
    0x55c: v55c(0x2) = CONST 
    0x55e: v55e(0x20) = CONST 
    0x560: MSTORE v55e(0x20), v55c(0x2)
    0x561: v561(0x0) = CONST 
    0x565: MSTORE v561(0x0), v16a
    0x566: v566(0x40) = CONST 
    0x569: v569 = SHA3 v561(0x0), v566(0x40)
    0x56a: v56a = SLOAD v569
    0x56c: JUMP v15c(0x43c7)

    Begin block 0x43c7
    prev=[0x55b], succ=[]
    =================================
    0x43c8: v43c8(0x40) = CONST 
    0x43ca: v43ca = MLOAD v43c8(0x40)
    0x43cd: MSTORE v43ca, v56a
    0x43ce: v43ce(0x20) = CONST 
    0x43d0: v43d0 = ADD v43ce(0x20), v43ca
    0x43d1: v43d1(0x40) = CONST 
    0x43d3: v43d3 = MLOAD v43d1(0x40)
    0x43d6: v43d6 = SUB v43d0, v43d3
    0x43d8: RETURN v43d3, v43d6

}

function owner()() public {
    Begin block 0x16f
    prev=[], succ=[0x176, 0x17a]
    =================================
    0x170: v170 = CALLVALUE 
    0x171: v171 = ISZERO v170
    0x172: v172(0x17a) = CONST 
    0x175: JUMPI v172(0x17a), v171

    Begin block 0x176
    prev=[0x16f], succ=[]
    =================================
    0x176: v176(0x0) = CONST 
    0x179: REVERT v176(0x0), v176(0x0)

    Begin block 0x17a
    prev=[0x16f], succ=[0x56d]
    =================================
    0x17b: v17b(0x43f8) = CONST 
    0x17e: v17e(0x56d) = CONST 
    0x181: JUMP v17e(0x56d)

    Begin block 0x56d
    prev=[0x17a], succ=[0x43f8]
    =================================
    0x56e: v56e(0x9) = CONST 
    0x570: v570 = SLOAD v56e(0x9)
    0x571: v571(0x1) = CONST 
    0x573: v573(0xa0) = CONST 
    0x575: v575(0x2) = CONST 
    0x577: v577(0x10000000000000000000000000000000000000000) = EXP v575(0x2), v573(0xa0)
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = SUB v577(0x10000000000000000000000000000000000000000), v571(0x1)
    0x579: v579 = AND v578(0xffffffffffffffffffffffffffffffffffffffff), v570
    0x57b: JUMP v17b(0x43f8)

    Begin block 0x43f8
    prev=[0x56d], succ=[]
    =================================
    0x43f9: v43f9(0x40) = CONST 
    0x43fb: v43fb = MLOAD v43f9(0x40)
    0x43fc: v43fc(0x1) = CONST 
    0x43fe: v43fe(0xa0) = CONST 
    0x4400: v4400(0x2) = CONST 
    0x4402: v4402(0x10000000000000000000000000000000000000000) = EXP v4400(0x2), v43fe(0xa0)
    0x4403: v4403(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4402(0x10000000000000000000000000000000000000000), v43fc(0x1)
    0x4406: v4406 = AND v579, v4403(0xffffffffffffffffffffffffffffffffffffffff)
    0x4408: MSTORE v43fb, v4406
    0x4409: v4409(0x20) = CONST 
    0x440b: v440b = ADD v4409(0x20), v43fb
    0x440c: v440c(0x40) = CONST 
    0x440e: v440e = MLOAD v440c(0x40)
    0x4411: v4411 = SUB v440b, v440e
    0x4413: RETURN v440e, v4411

}

function currentBet()() public {
    Begin block 0x19e
    prev=[], succ=[0x1a5, 0x1a9]
    =================================
    0x19f: v19f = CALLVALUE 
    0x1a0: v1a0 = ISZERO v19f
    0x1a1: v1a1(0x1a9) = CONST 
    0x1a4: JUMPI v1a1(0x1a9), v1a0

    Begin block 0x1a5
    prev=[0x19e], succ=[]
    =================================
    0x1a5: v1a5(0x0) = CONST 
    0x1a8: REVERT v1a5(0x0), v1a5(0x0)

    Begin block 0x1a9
    prev=[0x19e], succ=[0x57c]
    =================================
    0x1aa: v1aa(0x4433) = CONST 
    0x1ad: v1ad(0x57c) = CONST 
    0x1b0: JUMP v1ad(0x57c)

    Begin block 0x57c
    prev=[0x1a9], succ=[0x4433]
    =================================
    0x57d: v57d(0x7) = CONST 
    0x57f: v57f = SLOAD v57d(0x7)
    0x581: JUMP v1aa(0x4433)

    Begin block 0x4433
    prev=[0x57c], succ=[]
    =================================
    0x4434: v4434(0x40) = CONST 
    0x4436: v4436 = MLOAD v4434(0x40)
    0x4439: MSTORE v4436, v57f
    0x443a: v443a(0x20) = CONST 
    0x443c: v443c = ADD v443a(0x20), v4436
    0x443d: v443d(0x40) = CONST 
    0x443f: v443f = MLOAD v443d(0x40)
    0x4442: v4442 = SUB v443c, v443f
    0x4444: RETURN v443f, v4442

}

function changeBet(uint256)() public {
    Begin block 0x1b1
    prev=[], succ=[0x1b8, 0x1bc]
    =================================
    0x1b2: v1b2 = CALLVALUE 
    0x1b3: v1b3 = ISZERO v1b2
    0x1b4: v1b4(0x1bc) = CONST 
    0x1b7: JUMPI v1b4(0x1bc), v1b3

    Begin block 0x1b8
    prev=[0x1b1], succ=[]
    =================================
    0x1b8: v1b8(0x0) = CONST 
    0x1bb: REVERT v1b8(0x0), v1b8(0x0)

    Begin block 0x1bc
    prev=[0x1b1], succ=[0x582]
    =================================
    0x1bd: v1bd(0x4464) = CONST 
    0x1c0: v1c0(0x4) = CONST 
    0x1c2: v1c2 = CALLDATALOAD v1c0(0x4)
    0x1c3: v1c3(0x582) = CONST 
    0x1c6: JUMP v1c3(0x582)

    Begin block 0x582
    prev=[0x1bc], succ=[0x5a3, 0x5a7]
    =================================
    0x583: v583(0x8) = CONST 
    0x585: v585 = SLOAD v583(0x8)
    0x586: v586(0x1) = CONST 
    0x588: v588(0xa0) = CONST 
    0x58a: v58a(0x2) = CONST 
    0x58c: v58c(0x10000000000000000000000000000000000000000) = EXP v58a(0x2), v588(0xa0)
    0x58d: v58d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v58c(0x10000000000000000000000000000000000000000), v586(0x1)
    0x58e: v58e = AND v58d(0xffffffffffffffffffffffffffffffffffffffff), v585
    0x58f: v58f(0x0) = CONST 
    0x593: MSTORE v58f(0x0), v58e
    0x594: v594(0x1) = CONST 
    0x596: v596(0x20) = CONST 
    0x598: MSTORE v596(0x20), v594(0x1)
    0x599: v599(0x40) = CONST 
    0x59c: v59c = SHA3 v58f(0x0), v599(0x40)
    0x59d: v59d = SLOAD v59c
    0x59e: v59e = ISZERO v59d
    0x59f: v59f(0x5a7) = CONST 
    0x5a2: JUMPI v59f(0x5a7), v59e

    Begin block 0x5a3
    prev=[0x582], succ=[]
    =================================
    0x5a3: v5a3(0x0) = CONST 
    0x5a6: REVERT v5a3(0x0), v5a3(0x0)

    Begin block 0x5a7
    prev=[0x582], succ=[0x5be, 0x5c2]
    =================================
    0x5a8: v5a8(0x9) = CONST 
    0x5aa: v5aa = SLOAD v5a8(0x9)
    0x5ab: v5ab = CALLER 
    0x5ac: v5ac(0x1) = CONST 
    0x5ae: v5ae(0xa0) = CONST 
    0x5b0: v5b0(0x2) = CONST 
    0x5b2: v5b2(0x10000000000000000000000000000000000000000) = EXP v5b0(0x2), v5ae(0xa0)
    0x5b3: v5b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b2(0x10000000000000000000000000000000000000000), v5ac(0x1)
    0x5b6: v5b6 = AND v5b3(0xffffffffffffffffffffffffffffffffffffffff), v5ab
    0x5b8: v5b8 = AND v5aa, v5b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b9: v5b9 = EQ v5b8, v5b6
    0x5ba: v5ba(0x5c2) = CONST 
    0x5bd: JUMPI v5ba(0x5c2), v5b9

    Begin block 0x5be
    prev=[0x5a7], succ=[]
    =================================
    0x5be: v5be(0x0) = CONST 
    0x5c1: REVERT v5be(0x0), v5be(0x0)

    Begin block 0x5c2
    prev=[0x5a7], succ=[0x4464]
    =================================
    0x5c3: v5c3(0x7) = CONST 
    0x5c5: SSTORE v5c3(0x7), v1c2
    0x5c6: JUMP v1bd(0x4464)

    Begin block 0x4464
    prev=[0x5c2], succ=[]
    =================================
    0x4465: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x1c7
    prev=[], succ=[0x1ce, 0x1d2]
    =================================
    0x1c8: v1c8 = CALLVALUE 
    0x1c9: v1c9 = ISZERO v1c8
    0x1ca: v1ca(0x1d2) = CONST 
    0x1cd: JUMPI v1ca(0x1d2), v1c9

    Begin block 0x1ce
    prev=[0x1c7], succ=[]
    =================================
    0x1ce: v1ce(0x0) = CONST 
    0x1d1: REVERT v1ce(0x0), v1ce(0x0)

    Begin block 0x1d2
    prev=[0x1c7], succ=[0x5c7]
    =================================
    0x1d3: v1d3(0x4485) = CONST 
    0x1d6: v1d6(0x1) = CONST 
    0x1d8: v1d8(0xa0) = CONST 
    0x1da: v1da(0x2) = CONST 
    0x1dc: v1dc(0x10000000000000000000000000000000000000000) = EXP v1da(0x2), v1d8(0xa0)
    0x1dd: v1dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1dc(0x10000000000000000000000000000000000000000), v1d6(0x1)
    0x1de: v1de(0x4) = CONST 
    0x1e0: v1e0 = CALLDATALOAD v1de(0x4)
    0x1e1: v1e1 = AND v1e0, v1dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e2: v1e2(0x5c7) = CONST 
    0x1e5: JUMP v1e2(0x5c7)

    Begin block 0x5c7
    prev=[0x1d2], succ=[0x5de, 0x5e2]
    =================================
    0x5c8: v5c8(0x9) = CONST 
    0x5ca: v5ca = SLOAD v5c8(0x9)
    0x5cb: v5cb = CALLER 
    0x5cc: v5cc(0x1) = CONST 
    0x5ce: v5ce(0xa0) = CONST 
    0x5d0: v5d0(0x2) = CONST 
    0x5d2: v5d2(0x10000000000000000000000000000000000000000) = EXP v5d0(0x2), v5ce(0xa0)
    0x5d3: v5d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d2(0x10000000000000000000000000000000000000000), v5cc(0x1)
    0x5d6: v5d6 = AND v5d3(0xffffffffffffffffffffffffffffffffffffffff), v5cb
    0x5d8: v5d8 = AND v5ca, v5d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d9: v5d9 = EQ v5d8, v5d6
    0x5da: v5da(0x5e2) = CONST 
    0x5dd: JUMPI v5da(0x5e2), v5d9

    Begin block 0x5de
    prev=[0x5c7], succ=[]
    =================================
    0x5de: v5de(0x0) = CONST 
    0x5e1: REVERT v5de(0x0), v5de(0x0)

    Begin block 0x5e2
    prev=[0x5c7], succ=[0x5f3, 0x5f7]
    =================================
    0x5e3: v5e3(0x1) = CONST 
    0x5e5: v5e5(0xa0) = CONST 
    0x5e7: v5e7(0x2) = CONST 
    0x5e9: v5e9(0x10000000000000000000000000000000000000000) = EXP v5e7(0x2), v5e5(0xa0)
    0x5ea: v5ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e9(0x10000000000000000000000000000000000000000), v5e3(0x1)
    0x5ec: v5ec = AND v1e1, v5ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x5ed: v5ed = ISZERO v5ec
    0x5ee: v5ee = ISZERO v5ed
    0x5ef: v5ef(0x5f7) = CONST 
    0x5f2: JUMPI v5ef(0x5f7), v5ee

    Begin block 0x5f3
    prev=[0x5e2], succ=[]
    =================================
    0x5f3: v5f3(0x0) = CONST 
    0x5f6: REVERT v5f3(0x0), v5f3(0x0)

    Begin block 0x5f7
    prev=[0x5e2], succ=[0x4485]
    =================================
    0x5f8: v5f8(0x9) = CONST 
    0x5fa: v5fa = SLOAD v5f8(0x9)
    0x5fb: v5fb(0x1) = CONST 
    0x5fd: v5fd(0xa0) = CONST 
    0x5ff: v5ff(0x2) = CONST 
    0x601: v601(0x10000000000000000000000000000000000000000) = EXP v5ff(0x2), v5fd(0xa0)
    0x602: v602(0xffffffffffffffffffffffffffffffffffffffff) = SUB v601(0x10000000000000000000000000000000000000000), v5fb(0x1)
    0x605: v605 = AND v1e1, v602(0xffffffffffffffffffffffffffffffffffffffff)
    0x607: v607 = AND v5fa, v602(0xffffffffffffffffffffffffffffffffffffffff)
    0x608: v608(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x629: v629(0x40) = CONST 
    0x62b: v62b = MLOAD v629(0x40)
    0x62c: v62c(0x40) = CONST 
    0x62e: v62e = MLOAD v62c(0x40)
    0x631: v631 = SUB v62b, v62e
    0x633: LOG3 v62e, v631, v608(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v607, v605
    0x634: v634(0x9) = CONST 
    0x637: v637 = SLOAD v634(0x9)
    0x638: v638(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64d: v64d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v638(0xffffffffffffffffffffffffffffffffffffffff)
    0x64e: v64e = AND v64d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v637
    0x64f: v64f(0x1) = CONST 
    0x651: v651(0xa0) = CONST 
    0x653: v653(0x2) = CONST 
    0x655: v655(0x10000000000000000000000000000000000000000) = EXP v653(0x2), v651(0xa0)
    0x656: v656(0xffffffffffffffffffffffffffffffffffffffff) = SUB v655(0x10000000000000000000000000000000000000000), v64f(0x1)
    0x65a: v65a = AND v656(0xffffffffffffffffffffffffffffffffffffffff), v1e1
    0x65e: v65e = OR v65a, v64e
    0x660: SSTORE v634(0x9), v65e
    0x661: JUMP v1d3(0x4485)

    Begin block 0x4485
    prev=[0x5f7], succ=[]
    =================================
    0x4486: STOP 

}

function contractAddress()() public {
    Begin block 0x1e6
    prev=[], succ=[0x1ed, 0x1f1]
    =================================
    0x1e7: v1e7 = CALLVALUE 
    0x1e8: v1e8 = ISZERO v1e7
    0x1e9: v1e9(0x1f1) = CONST 
    0x1ec: JUMPI v1e9(0x1f1), v1e8

    Begin block 0x1ed
    prev=[0x1e6], succ=[]
    =================================
    0x1ed: v1ed(0x0) = CONST 
    0x1f0: REVERT v1ed(0x0), v1ed(0x0)

    Begin block 0x1f1
    prev=[0x1e6], succ=[0x662]
    =================================
    0x1f2: v1f2(0x44a6) = CONST 
    0x1f5: v1f5(0x662) = CONST 
    0x1f8: JUMP v1f5(0x662)

    Begin block 0x662
    prev=[0x1f1], succ=[0x44a6]
    =================================
    0x663: v663(0x8) = CONST 
    0x665: v665 = SLOAD v663(0x8)
    0x666: v666(0x1) = CONST 
    0x668: v668(0xa0) = CONST 
    0x66a: v66a(0x2) = CONST 
    0x66c: v66c(0x10000000000000000000000000000000000000000) = EXP v66a(0x2), v668(0xa0)
    0x66d: v66d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66c(0x10000000000000000000000000000000000000000), v666(0x1)
    0x66e: v66e = AND v66d(0xffffffffffffffffffffffffffffffffffffffff), v665
    0x670: JUMP v1f2(0x44a6)

    Begin block 0x44a6
    prev=[0x662], succ=[]
    =================================
    0x44a7: v44a7(0x40) = CONST 
    0x44a9: v44a9 = MLOAD v44a7(0x40)
    0x44aa: v44aa(0x1) = CONST 
    0x44ac: v44ac(0xa0) = CONST 
    0x44ae: v44ae(0x2) = CONST 
    0x44b0: v44b0(0x10000000000000000000000000000000000000000) = EXP v44ae(0x2), v44ac(0xa0)
    0x44b1: v44b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44b0(0x10000000000000000000000000000000000000000), v44aa(0x1)
    0x44b4: v44b4 = AND v66e, v44b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x44b6: MSTORE v44a9, v44b4
    0x44b7: v44b7(0x20) = CONST 
    0x44b9: v44b9 = ADD v44b7(0x20), v44a9
    0x44ba: v44ba(0x40) = CONST 
    0x44bc: v44bc = MLOAD v44ba(0x40)
    0x44bf: v44bf = SUB v44b9, v44bc
    0x44c1: RETURN v44bc, v44bf

}

function lastWinner()() public {
    Begin block 0x1f9
    prev=[], succ=[0x200, 0x204]
    =================================
    0x1fa: v1fa = CALLVALUE 
    0x1fb: v1fb = ISZERO v1fa
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1f9], succ=[]
    =================================
    0x200: v200(0x0) = CONST 
    0x203: REVERT v200(0x0), v200(0x0)

    Begin block 0x204
    prev=[0x1f9], succ=[0x671]
    =================================
    0x205: v205(0x44e1) = CONST 
    0x208: v208(0x671) = CONST 
    0x20b: JUMP v208(0x671)

    Begin block 0x671
    prev=[0x204], succ=[0x44e1]
    =================================
    0x672: v672(0xa) = CONST 
    0x674: v674 = SLOAD v672(0xa)
    0x675: v675(0x1) = CONST 
    0x677: v677(0xa0) = CONST 
    0x679: v679(0x2) = CONST 
    0x67b: v67b(0x10000000000000000000000000000000000000000) = EXP v679(0x2), v677(0xa0)
    0x67c: v67c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v67b(0x10000000000000000000000000000000000000000), v675(0x1)
    0x67d: v67d = AND v67c(0xffffffffffffffffffffffffffffffffffffffff), v674
    0x67f: JUMP v205(0x44e1)

    Begin block 0x44e1
    prev=[0x671], succ=[]
    =================================
    0x44e2: v44e2(0x40) = CONST 
    0x44e4: v44e4 = MLOAD v44e2(0x40)
    0x44e5: v44e5(0x1) = CONST 
    0x44e7: v44e7(0xa0) = CONST 
    0x44e9: v44e9(0x2) = CONST 
    0x44eb: v44eb(0x10000000000000000000000000000000000000000) = EXP v44e9(0x2), v44e7(0xa0)
    0x44ec: v44ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44eb(0x10000000000000000000000000000000000000000), v44e5(0x1)
    0x44ef: v44ef = AND v67d, v44ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x44f1: MSTORE v44e4, v44ef
    0x44f2: v44f2(0x20) = CONST 
    0x44f4: v44f4 = ADD v44f2(0x20), v44e4
    0x44f5: v44f5(0x40) = CONST 
    0x44f7: v44f7 = MLOAD v44f5(0x40)
    0x44fa: v44fa = SUB v44f4, v44f7
    0x44fc: RETURN v44f7, v44fa

}

function 0x21e(v21earg0, v21earg1) private {
    Begin block 0x21e
    prev=[], succ=[0x25a, 0x25e]
    =================================
    0x21f: v21f(0x8) = CONST 
    0x221: v221 = SLOAD v21f(0x8)
    0x222: v222(0x1) = CONST 
    0x224: v224(0xa0) = CONST 
    0x226: v226(0x2) = CONST 
    0x228: v228(0x10000000000000000000000000000000000000000) = EXP v226(0x2), v224(0xa0)
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = SUB v228(0x10000000000000000000000000000000000000000), v222(0x1)
    0x22c: v22c = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v221
    0x22d: v22d(0x0) = CONST 
    0x231: MSTORE v22d(0x0), v22c
    0x232: v232(0x2) = CONST 
    0x234: v234(0x20) = CONST 
    0x238: MSTORE v234(0x20), v232(0x2)
    0x239: v239(0x40) = CONST 
    0x23d: v23d = SHA3 v22d(0x0), v239(0x40)
    0x23e: v23e = SLOAD v23d
    0x23f: v23f = CALLER 
    0x242: v242 = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0x244: MSTORE v22d(0x0), v242
    0x245: v245(0x4) = CONST 
    0x249: MSTORE v234(0x20), v245(0x4)
    0x24b: v24b = SHA3 v22d(0x0), v239(0x40)
    0x24c: v24c = SLOAD v24b
    0x255: v255 = LT v24c, v23e
    0x256: v256(0x25e) = CONST 
    0x259: JUMPI v256(0x25e), v255

    Begin block 0x25a
    prev=[0x21e], succ=[]
    =================================
    0x25a: v25a(0x0) = CONST 
    0x25d: REVERT v25a(0x0), v25a(0x0)

    Begin block 0x25e
    prev=[0x21e], succ=[0x282, 0x286]
    =================================
    0x25f: v25f(0x8) = CONST 
    0x261: v261 = SLOAD v25f(0x8)
    0x262: v262(0x1) = CONST 
    0x264: v264(0xa0) = CONST 
    0x266: v266(0x2) = CONST 
    0x268: v268(0x10000000000000000000000000000000000000000) = EXP v266(0x2), v264(0xa0)
    0x269: v269(0xffffffffffffffffffffffffffffffffffffffff) = SUB v268(0x10000000000000000000000000000000000000000), v262(0x1)
    0x26a: v26a = AND v269(0xffffffffffffffffffffffffffffffffffffffff), v261
    0x26b: v26b(0x0) = CONST 
    0x26f: MSTORE v26b(0x0), v26a
    0x270: v270(0x1) = CONST 
    0x272: v272(0x20) = CONST 
    0x274: MSTORE v272(0x20), v270(0x1)
    0x275: v275(0x40) = CONST 
    0x278: v278 = SHA3 v26b(0x0), v275(0x40)
    0x279: v279 = SLOAD v278
    0x27a: v27a(0x64) = CONST 
    0x27d: v27d = LT v279, v27a(0x64)
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x25e], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x25e], succ=[0x290, 0x294]
    =================================
    0x287: v287(0x7) = CONST 
    0x289: v289 = SLOAD v287(0x7)
    0x28a: v28a = CALLVALUE 
    0x28b: v28b = EQ v28a, v289
    0x28c: v28c(0x294) = CONST 
    0x28f: JUMPI v28c(0x294), v28b

    Begin block 0x290
    prev=[0x286], succ=[]
    =================================
    0x290: v290(0x0) = CONST 
    0x293: REVERT v290(0x0), v290(0x0)

    Begin block 0x294
    prev=[0x286], succ=[0x29f, 0x2a3]
    =================================
    0x295: v295(0x0) = CONST 
    0x298: v298 = GT v21earg0, v295(0x0)
    0x29a: v29a = ISZERO v298
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x294], succ=[0x2a3]
    =================================
    0x2a1: v2a1 = ISZERO v21earg0
    0x2a2: v2a2 = ISZERO v2a1
    0xd72: vd72(0x2a3) = CONST 
    0xd92: JUMP vd72(0x2a3)

    Begin block 0x2a3
    prev=[0x294, 0x29f], succ=[0x2aa, 0x2ae]
    =================================
    0x2a3_0x0: v2a3_0 = PHI v298, v2a2
    0x2a4: v2a4 = ISZERO v2a3_0
    0x2a5: v2a5 = ISZERO v2a4
    0x2a6: v2a6(0x2ae) = CONST 
    0x2a9: JUMPI v2a6(0x2ae), v2a5

    Begin block 0x2aa
    prev=[0x2a3], succ=[]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ad: REVERT v2aa(0x0), v2aa(0x0)

    Begin block 0x2ae
    prev=[0x2a3], succ=[0x31b, 0x31c]
    =================================
    0x2af: v2af(0x1) = CONST 
    0x2b1: v2b1(0xa0) = CONST 
    0x2b3: v2b3(0x2) = CONST 
    0x2b5: v2b5(0x10000000000000000000000000000000000000000) = EXP v2b3(0x2), v2b1(0xa0)
    0x2b6: v2b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b5(0x10000000000000000000000000000000000000000), v2af(0x1)
    0x2b7: v2b7 = CALLER 
    0x2b9: v2b9 = AND v2b6(0xffffffffffffffffffffffffffffffffffffffff), v2b7
    0x2ba: v2ba(0x0) = CONST 
    0x2be: MSTORE v2ba(0x0), v2b9
    0x2bf: v2bf(0x5) = CONST 
    0x2c1: v2c1(0x20) = CONST 
    0x2c5: MSTORE v2c1(0x20), v2bf(0x5)
    0x2c6: v2c6(0x40) = CONST 
    0x2ca: v2ca = SHA3 v2ba(0x0), v2c6(0x40)
    0x2cd: SSTORE v2ca, v2ba(0x0)
    0x2ce: v2ce(0x8) = CONST 
    0x2d1: v2d1 = SLOAD v2ce(0x8)
    0x2d3: v2d3 = AND v2b6(0xffffffffffffffffffffffffffffffffffffffff), v2d1
    0x2d5: MSTORE v2ba(0x0), v2d3
    0x2d6: v2d6(0x1) = CONST 
    0x2da: MSTORE v2c1(0x20), v2d6(0x1)
    0x2dd: v2dd = SHA3 v2ba(0x0), v2c6(0x40)
    0x2df: v2df = SLOAD v2dd
    0x2e2: v2e2 = ADD v2d6(0x1), v2df
    0x2e4: SSTORE v2dd, v2e2
    0x2e5: v2e5 = SLOAD v2ce(0x8)
    0x2e8: v2e8 = AND v2b6(0xffffffffffffffffffffffffffffffffffffffff), v2e5
    0x2ea: MSTORE v2ba(0x0), v2e8
    0x2eb: v2eb(0x2) = CONST 
    0x2ee: MSTORE v2c1(0x20), v2eb(0x2)
    0x2f1: v2f1 = SHA3 v2ba(0x0), v2c6(0x40)
    0x2f2: v2f2 = SLOAD v2f1
    0x2f5: MSTORE v2ba(0x0), v2b9
    0x2f6: v2f6(0x4) = CONST 
    0x2f9: MSTORE v2c1(0x20), v2f6(0x4)
    0x2fc: v2fc = SHA3 v2ba(0x0), v2c6(0x40)
    0x2fd: SSTORE v2fc, v2f2
    0x2fe: v2fe = TIMESTAMP 
    0x302: v302 = ADD v2fe, v21earg0
    0x304: v304 = MLOAD v2c6(0x40)
    0x307: MSTORE v304, v302
    0x308: v308(0x20) = CONST 
    0x30a: v30a = ADD v308(0x20), v304
    0x30b: v30b(0x40) = CONST 
    0x30d: v30d = MLOAD v30b(0x40)
    0x311: v311 = SUB v30a, v30d
    0x313: v313 = SHA3 v30d, v311
    0x315: v315 = ISZERO v2fe
    0x316: v316 = ISZERO v315
    0x317: v317(0x31c) = CONST 
    0x31a: JUMPI v317(0x31c), v316

    Begin block 0x31b
    prev=[0x2ae], succ=[]
    =================================
    0x31b: THROW 

    Begin block 0x31c
    prev=[0x2ae], succ=[0x3af, 0x451c]
    =================================
    0x31d: v31d(0x8) = CONST 
    0x320: v320 = SLOAD v31d(0x8)
    0x321: v321(0x1) = CONST 
    0x323: v323(0xa0) = CONST 
    0x325: v325(0x2) = CONST 
    0x327: v327(0x10000000000000000000000000000000000000000) = EXP v325(0x2), v323(0xa0)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = SUB v327(0x10000000000000000000000000000000000000000), v321(0x1)
    0x32b: v32b = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x32c: v32c(0x0) = CONST 
    0x330: MSTORE v32c(0x0), v32b
    0x331: v331(0x20) = CONST 
    0x335: MSTORE v331(0x20), v32c(0x0)
    0x336: v336(0x40) = CONST 
    0x33a: v33a = SHA3 v32c(0x0), v336(0x40)
    0x33c: v33c = SLOAD v33a
    0x340: v340 = DIV v313, v2fe
    0x343: v343 = ADD v340, v33c
    0x346: SSTORE v33a, v343
    0x348: v348 = SLOAD v31d(0x8)
    0x34a: v34a = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v348
    0x34c: MSTORE v32c(0x0), v34a
    0x34d: v34d(0x1) = CONST 
    0x351: MSTORE v331(0x20), v34d(0x1)
    0x354: v354 = SHA3 v32c(0x0), v336(0x40)
    0x355: v355 = SLOAD v354
    0x356: v356 = CALLER 
    0x358: v358 = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v356
    0x35b: MSTORE v32c(0x0), v358
    0x35c: v35c(0x5) = CONST 
    0x35f: MSTORE v331(0x20), v35c(0x5)
    0x362: v362 = SHA3 v32c(0x0), v336(0x40)
    0x365: SSTORE v362, v355
    0x368: MSTORE v32c(0x0), v355
    0x369: v369(0x6) = CONST 
    0x36c: MSTORE v331(0x20), v369(0x6)
    0x36f: v36f = SHA3 v32c(0x0), v336(0x40)
    0x371: v371 = SLOAD v36f
    0x372: v372(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x387: v387(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v372(0xffffffffffffffffffffffffffffffffffffffff)
    0x388: v388 = AND v387(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v371
    0x38b: v38b = OR v358, v388
    0x38d: SSTORE v36f, v38b
    0x38f: v38f = SLOAD v31d(0x8)
    0x392: v392 = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v38f
    0x394: MSTORE v32c(0x0), v392
    0x395: v395(0x3) = CONST 
    0x398: MSTORE v331(0x20), v395(0x3)
    0x39b: v39b = SHA3 v32c(0x0), v336(0x40)
    0x39c: v39c = SLOAD v39b
    0x3a0: MSTORE v331(0x20), v34d(0x1)
    0x3a4: v3a4 = SHA3 v32c(0x0), v336(0x40)
    0x3a5: v3a5 = SLOAD v3a4
    0x3a9: v3a9 = EQ v39c, v3a5
    0x3aa: v3aa = ISZERO v3a9
    0x3ab: v3ab(0x451c) = CONST 
    0x3ae: JUMPI v3ab(0x451c), v3aa

    Begin block 0x3af
    prev=[0x31c], succ=[0x404, 0x405]
    =================================
    0x3af: v3af(0x8) = CONST 
    0x3b2: v3b2 = SLOAD v3af(0x8)
    0x3b3: v3b3(0x1) = CONST 
    0x3b5: v3b5(0xa0) = CONST 
    0x3b7: v3b7(0x2) = CONST 
    0x3b9: v3b9(0x10000000000000000000000000000000000000000) = EXP v3b7(0x2), v3b5(0xa0)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b9(0x10000000000000000000000000000000000000000), v3b3(0x1)
    0x3bd: v3bd = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b2
    0x3be: v3be(0x0) = CONST 
    0x3c2: MSTORE v3be(0x0), v3bd
    0x3c3: v3c3(0x2) = CONST 
    0x3c5: v3c5(0x20) = CONST 
    0x3c9: MSTORE v3c5(0x20), v3c3(0x2)
    0x3ca: v3ca(0x40) = CONST 
    0x3ce: v3ce = SHA3 v3be(0x0), v3ca(0x40)
    0x3d0: v3d0 = SLOAD v3ce
    0x3d1: v3d1(0x1) = CONST 
    0x3d3: v3d3 = ADD v3d1(0x1), v3d0
    0x3d5: SSTORE v3ce, v3d3
    0x3d7: v3d7 = SLOAD v3af(0x8)
    0x3da: v3da = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3d7
    0x3dc: MSTORE v3be(0x0), v3da
    0x3e0: MSTORE v3c5(0x20), v3be(0x0)
    0x3e3: v3e3 = SHA3 v3be(0x0), v3ca(0x40)
    0x3e4: v3e4 = SLOAD v3e3
    0x3e5: v3e5(0x64) = CONST 
    0x3e8: v3e8 = TIMESTAMP 
    0x3eb: v3eb = ADD v3e4, v3e8
    0x3ed: v3ed = MLOAD v3ca(0x40)
    0x3f0: MSTORE v3ed, v3eb
    0x3f1: v3f1(0x20) = CONST 
    0x3f3: v3f3 = ADD v3f1(0x20), v3ed
    0x3f4: v3f4(0x40) = CONST 
    0x3f6: v3f6 = MLOAD v3f4(0x40)
    0x3fa: v3fa = SUB v3f3, v3f6
    0x3fc: v3fc = SHA3 v3f6, v3fa
    0x3fe: v3fe(0x0) = ISZERO v3e5(0x64)
    0x3ff: v3ff(0x1) = ISZERO v3fe(0x0)
    0x400: v400(0x405) = CONST 
    0x403: JUMPI v400(0x405), v3ff(0x1)

    Begin block 0x404
    prev=[0x3af], succ=[]
    =================================
    0x404: THROW 

    Begin block 0x405
    prev=[0x3af], succ=[0x453, 0x457]
    =================================
    0x406: v406(0x1) = CONST 
    0x40a: v40a = MOD v3fc, v3e5(0x64)
    0x40b: v40b = ADD v40a, v406(0x1)
    0x40c: v40c(0x0) = CONST 
    0x410: MSTORE v40c(0x0), v40b
    0x411: v411(0x6) = CONST 
    0x413: v413(0x20) = CONST 
    0x415: MSTORE v413(0x20), v411(0x6)
    0x416: v416(0x40) = CONST 
    0x41b: v41b = SHA3 v40c(0x0), v416(0x40)
    0x41c: v41c = SLOAD v41b
    0x41d: v41d(0x7) = CONST 
    0x41f: v41f = SLOAD v41d(0x7)
    0x423: v423(0x1) = CONST 
    0x425: v425(0xa0) = CONST 
    0x427: v427(0x2) = CONST 
    0x429: v429(0x10000000000000000000000000000000000000000) = EXP v427(0x2), v425(0xa0)
    0x42a: v42a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v429(0x10000000000000000000000000000000000000000), v423(0x1)
    0x42b: v42b = AND v42a(0xffffffffffffffffffffffffffffffffffffffff), v41c
    0x430: v430(0x63) = CONST 
    0x432: v432 = MUL v430(0x63), v41f
    0x434: v434 = ISZERO v432
    0x435: v435(0x8fc) = CONST 
    0x438: v438 = MUL v435(0x8fc), v434
    0x43a: v43a = MLOAD v416(0x40)
    0x43b: v43b(0x0) = CONST 
    0x43d: v43d(0x40) = CONST 
    0x43f: v43f = MLOAD v43d(0x40)
    0x442: v442 = SUB v43a, v43f
    0x447: v447 = CALL v438, v42b, v432, v43f, v442, v43f, v43b(0x0)
    0x44d: v44d = ISZERO v447
    0x44e: v44e = ISZERO v44d
    0x44f: v44f(0x457) = CONST 
    0x452: JUMPI v44f(0x457), v44e

    Begin block 0x453
    prev=[0x405], succ=[]
    =================================
    0x453: v453(0x0) = CONST 
    0x456: REVERT v453(0x0), v453(0x0)

    Begin block 0x457
    prev=[0x405], succ=[0x48c, 0x490]
    =================================
    0x458: v458(0x9) = CONST 
    0x45a: v45a = SLOAD v458(0x9)
    0x45b: v45b(0x7) = CONST 
    0x45d: v45d = SLOAD v45b(0x7)
    0x45e: v45e(0x1) = CONST 
    0x460: v460(0xa0) = CONST 
    0x462: v462(0x2) = CONST 
    0x464: v464(0x10000000000000000000000000000000000000000) = EXP v462(0x2), v460(0xa0)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v464(0x10000000000000000000000000000000000000000), v45e(0x1)
    0x468: v468 = AND v45a, v465(0xffffffffffffffffffffffffffffffffffffffff)
    0x46b: v46b = ISZERO v45d
    0x46c: v46c(0x8fc) = CONST 
    0x46f: v46f = MUL v46c(0x8fc), v46b
    0x471: v471(0x40) = CONST 
    0x473: v473 = MLOAD v471(0x40)
    0x474: v474(0x0) = CONST 
    0x476: v476(0x40) = CONST 
    0x478: v478 = MLOAD v476(0x40)
    0x47b: v47b = SUB v473, v478
    0x480: v480 = CALL v46f, v468, v45d, v478, v47b, v478, v474(0x0)
    0x486: v486 = ISZERO v480
    0x487: v487 = ISZERO v486
    0x488: v488(0x490) = CONST 
    0x48b: JUMPI v488(0x490), v487

    Begin block 0x48c
    prev=[0x457], succ=[]
    =================================
    0x48c: v48c(0x0) = CONST 
    0x48f: REVERT v48c(0x0), v48c(0x0)

    Begin block 0x490
    prev=[0x457], succ=[0x456d]
    =================================
    0x491: v491(0xa) = CONST 
    0x494: v494 = SLOAD v491(0xa)
    0x495: v495(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4aa: v4aa(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v495(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ab: v4ab = AND v4aa(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v494
    0x4ac: v4ac(0x1) = CONST 
    0x4ae: v4ae(0xa0) = CONST 
    0x4b0: v4b0(0x2) = CONST 
    0x4b2: v4b2(0x10000000000000000000000000000000000000000) = EXP v4b0(0x2), v4ae(0xa0)
    0x4b3: v4b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b2(0x10000000000000000000000000000000000000000), v4ac(0x1)
    0x4b6: v4b6 = AND v4b3(0xffffffffffffffffffffffffffffffffffffffff), v42b
    0x4ba: v4ba = OR v4b6, v4ab
    0x4bd: SSTORE v491(0xa), v4ba
    0x4be: v4be(0x8) = CONST 
    0x4c1: v4c1 = SLOAD v4be(0x8)
    0x4c3: v4c3 = AND v4b3(0xffffffffffffffffffffffffffffffffffffffff), v4c1
    0x4c4: v4c4(0x0) = CONST 
    0x4c8: MSTORE v4c4(0x0), v4c3
    0x4c9: v4c9(0x20) = CONST 
    0x4cd: MSTORE v4c9(0x20), v4c4(0x0)
    0x4ce: v4ce(0x40) = CONST 
    0x4d2: v4d2 = SHA3 v4c4(0x0), v4ce(0x40)
    0x4d5: SSTORE v4d2, v4c4(0x0)
    0x4d7: v4d7 = SLOAD v4be(0x8)
    0x4da: v4da = AND v4b3(0xffffffffffffffffffffffffffffffffffffffff), v4d7
    0x4dc: MSTORE v4c4(0x0), v4da
    0x4dd: v4dd(0x1) = CONST 
    0x4e1: MSTORE v4c9(0x20), v4dd(0x1)
    0x4e3: v4e3 = SHA3 v4c4(0x0), v4ce(0x40)
    0x4e4: SSTORE v4e3, v4c4(0x0)
    0x1772: v1772(0x456d) = CONST 
    0x1792: JUMP v1772(0x456d)

    Begin block 0x456d
    prev=[0x490], succ=[]
    =================================
    0x4573: RETURNPRIVATE v21earg1

    Begin block 0x451c
    prev=[0x31c], succ=[]
    =================================
    0x4522: RETURNPRIVATE v21earg1

}

function 0x4ec(v4ecarg0) private {
    Begin block 0x4ec
    prev=[], succ=[0x539, 0x4542]
    =================================
    0x4ed: v4ed(0x8) = CONST 
    0x4ef: v4ef = SLOAD v4ed(0x8)
    0x4f0: v4f0(0x1) = CONST 
    0x4f2: v4f2(0xa0) = CONST 
    0x4f4: v4f4(0x2) = CONST 
    0x4f6: v4f6(0x10000000000000000000000000000000000000000) = EXP v4f4(0x2), v4f2(0xa0)
    0x4f7: v4f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f6(0x10000000000000000000000000000000000000000), v4f0(0x1)
    0x4fa: v4fa = AND v4f7(0xffffffffffffffffffffffffffffffffffffffff), v4ef
    0x4fb: v4fb(0x0) = CONST 
    0x4ff: MSTORE v4fb(0x0), v4fa
    0x500: v500(0x1) = CONST 
    0x502: v502(0x20) = CONST 
    0x506: MSTORE v502(0x20), v500(0x1)
    0x507: v507(0x40) = CONST 
    0x50b: v50b = SHA3 v4fb(0x0), v507(0x40)
    0x50c: v50c = SLOAD v50b
    0x50d: v50d(0xa) = CONST 
    0x50f: v50f = SLOAD v50d(0xa)
    0x510: v510(0x2) = CONST 
    0x513: MSTORE v502(0x20), v510(0x2)
    0x516: v516 = SHA3 v4fb(0x0), v507(0x40)
    0x517: v517 = SLOAD v516
    0x518: v518 = CALLER 
    0x51a: v51a = AND v4f7(0xffffffffffffffffffffffffffffffffffffffff), v518
    0x51c: MSTORE v4fb(0x0), v51a
    0x51d: v51d(0x4) = CONST 
    0x521: MSTORE v502(0x20), v51d(0x4)
    0x524: v524 = SHA3 v4fb(0x0), v507(0x40)
    0x525: v525 = SLOAD v524
    0x530: v530 = AND v4f7(0xffffffffffffffffffffffffffffffffffffffff), v50f
    0x533: v533 = LT v525, v517
    0x534: v534 = ISZERO v533
    0x535: v535(0x4542) = CONST 
    0x538: JUMPI v535(0x4542), v534

    Begin block 0x539
    prev=[0x4ec], succ=[0x4593]
    =================================
    0x539: v539(0x1) = CONST 
    0x2172: v2172(0x4593) = CONST 
    0x2192: JUMP v2172(0x4593)

    Begin block 0x4593
    prev=[0x539], succ=[]
    =================================
    0x459e: RETURNPRIVATE v4ecarg0, v530, v50c, v539(0x1)

    Begin block 0x4542
    prev=[0x4ec], succ=[]
    =================================
    0x454d: RETURNPRIVATE v4ecarg0, v530, v50c, v4fb(0x0)

}

function fallback()() public {
    Begin block 0xae
    prev=[], succ=[]
    =================================
    0xaf: vaf(0x0) = CONST 
    0xb2: REVERT vaf(0x0), vaf(0x0)

}

function currentPlayersRequired(address)() public {
    Begin block 0xb3
    prev=[], succ=[0xba, 0xbe]
    =================================
    0xb4: vb4 = CALLVALUE 
    0xb5: vb5 = ISZERO vb4
    0xb6: vb6(0xbe) = CONST 
    0xb9: JUMPI vb6(0xbe), vb5

    Begin block 0xba
    prev=[0xb3], succ=[]
    =================================
    0xba: vba(0x0) = CONST 
    0xbd: REVERT vba(0x0), vba(0x0)

    Begin block 0xbe
    prev=[0xb3], succ=[0x20c]
    =================================
    0xbf: vbf(0x4344) = CONST 
    0xc2: vc2(0x1) = CONST 
    0xc4: vc4(0xa0) = CONST 
    0xc6: vc6(0x2) = CONST 
    0xc8: vc8(0x10000000000000000000000000000000000000000) = EXP vc6(0x2), vc4(0xa0)
    0xc9: vc9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc8(0x10000000000000000000000000000000000000000), vc2(0x1)
    0xca: vca(0x4) = CONST 
    0xcc: vcc = CALLDATALOAD vca(0x4)
    0xcd: vcd = AND vcc, vc9(0xffffffffffffffffffffffffffffffffffffffff)
    0xce: vce(0x20c) = CONST 
    0xd1: JUMP vce(0x20c)

    Begin block 0x20c
    prev=[0xbe], succ=[0x4344]
    =================================
    0x20d: v20d(0x3) = CONST 
    0x20f: v20f(0x20) = CONST 
    0x211: MSTORE v20f(0x20), v20d(0x3)
    0x212: v212(0x0) = CONST 
    0x216: MSTORE v212(0x0), vcd
    0x217: v217(0x40) = CONST 
    0x21a: v21a = SHA3 v212(0x0), v217(0x40)
    0x21b: v21b = SLOAD v21a
    0x21d: JUMP vbf(0x4344)

    Begin block 0x4344
    prev=[0x20c], succ=[]
    =================================
    0x4345: v4345(0x40) = CONST 
    0x4347: v4347 = MLOAD v4345(0x40)
    0x434a: MSTORE v4347, v21b
    0x434b: v434b(0x20) = CONST 
    0x434d: v434d = ADD v434b(0x20), v4347
    0x434e: v434e(0x40) = CONST 
    0x4350: v4350 = MLOAD v434e(0x40)
    0x4353: v4353 = SUB v434d, v4350
    0x4355: RETURN v4350, v4353

}

function placeBet(uint256)() public {
    Begin block 0xe4
    prev=[], succ=[0x4375]
    =================================
    0xe5: ve5(0x4375) = CONST 
    0xe8: ve8(0x4) = CONST 
    0xea: vea = CALLDATALOAD ve8(0x4)
    0xeb: veb(0x21e) = CONST 
    0xee: CALLPRIVATE veb(0x21e), vea, ve5(0x4375)

    Begin block 0x4375
    prev=[0xe4], succ=[]
    =================================
    0x4376: STOP 

}

function canBet()() public {
    Begin block 0xf1
    prev=[], succ=[0xf8, 0xfc]
    =================================
    0xf2: vf2 = CALLVALUE 
    0xf3: vf3 = ISZERO vf2
    0xf4: vf4(0xfc) = CONST 
    0xf7: JUMPI vf4(0xfc), vf3

    Begin block 0xf8
    prev=[0xf1], succ=[]
    =================================
    0xf8: vf8(0x0) = CONST 
    0xfb: REVERT vf8(0x0), vf8(0x0)

    Begin block 0xfc
    prev=[0xf1], succ=[0x104]
    =================================
    0xfd: vfd(0x104) = CONST 
    0x100: v100(0x4ec) = CONST 
    0x103: v103_0, v103_1, v103_2 = CALLPRIVATE v100(0x4ec), vfd(0x104)

    Begin block 0x104
    prev=[0xfc], succ=[]
    =================================
    0x105: v105(0x40) = CONST 
    0x107: v107 = MLOAD v105(0x40)
    0x10a: MSTORE v107, v103_2
    0x10b: v10b(0x20) = CONST 
    0x10e: v10e = ADD v107, v10b(0x20)
    0x112: MSTORE v10e, v103_1
    0x113: v113(0x1) = CONST 
    0x115: v115(0xa0) = CONST 
    0x117: v117(0x2) = CONST 
    0x119: v119(0x10000000000000000000000000000000000000000) = EXP v117(0x2), v115(0xa0)
    0x11a: v11a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v119(0x10000000000000000000000000000000000000000), v113(0x1)
    0x11b: v11b = AND v11a(0xffffffffffffffffffffffffffffffffffffffff), v103_0
    0x11c: v11c(0x40) = CONST 
    0x120: v120 = ADD v107, v11c(0x40)
    0x124: MSTORE v120, v11b
    0x125: v125(0x60) = CONST 
    0x129: v129 = ADD v107, v125(0x60)
    0x12b: v12b = MLOAD v11c(0x40)
    0x12e: v12e = SUB v129, v12b
    0x130: RETURN v12b, v12e

}

