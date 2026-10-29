// ---- Gigahorse recovered facts ----
// Contract: b04_contract_126
// Public functions (19):
//   MinerEdgeCommunity()  [0x3697efb2]
//   ResearchAndDevelopment()  [0x2da758b0]
//   allowance(address,address)  [0xdd62ed3e]
//   allowed(address,address)  [0x5c658165]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   bountyProgam()  [0xabdf9bda]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   foundersTeam()  [0xcefa80fc]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   tokenDecimal()  [0x5caed029]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (12 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
// Access-guarded functions (3):
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x256e4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x198e4: v198e4(0x256e4) = CONST 
    0x19904: JUMPI v198e4(0x256e4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x260e4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1a2e4: v1a2e4(0x260e4) = CONST 
    0x1a304: JUMPI v1a2e4(0x260e4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x26ae4]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1ace4: v1ace4(0x26ae4) = CONST 
    0x1ad04: JUMPI v1ace4(0x26ae4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x274e4]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1b6e4: v1b6e4(0x274e4) = CONST 
    0x1b704: JUMPI v1b6e4(0x274e4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x27ee4]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1c0e4: v1c0e4(0x27ee4) = CONST 
    0x1c104: JUMPI v1c0e4(0x27ee4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x288e4]
    =================================
    0x63: v63(0x27e235e3) = CONST 
    0x68: v68 = EQ v63(0x27e235e3), v35
    0x1cae4: v1cae4(0x288e4) = CONST 
    0x1cb04: JUMPI v1cae4(0x288e4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x292e4]
    =================================
    0x6e: v6e(0x2da758b0) = CONST 
    0x73: v73 = EQ v6e(0x2da758b0), v35
    0x1d4e4: v1d4e4(0x292e4) = CONST 
    0x1d504: JUMPI v1d4e4(0x292e4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x29ce4]
    =================================
    0x79: v79(0x313ce567) = CONST 
    0x7e: v7e = EQ v79(0x313ce567), v35
    0x1dee4: v1dee4(0x29ce4) = CONST 
    0x1df04: JUMPI v1dee4(0x29ce4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2a6e4]
    =================================
    0x84: v84(0x3697efb2) = CONST 
    0x89: v89 = EQ v84(0x3697efb2), v35
    0x1e8e4: v1e8e4(0x2a6e4) = CONST 
    0x1e904: JUMPI v1e8e4(0x2a6e4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2b0e4]
    =================================
    0x8f: v8f(0x5c658165) = CONST 
    0x94: v94 = EQ v8f(0x5c658165), v35
    0x1f2e4: v1f2e4(0x2b0e4) = CONST 
    0x1f304: JUMPI v1f2e4(0x2b0e4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2bae4]
    =================================
    0x9a: v9a(0x5caed029) = CONST 
    0x9f: v9f = EQ v9a(0x5caed029), v35
    0x1fce4: v1fce4(0x2bae4) = CONST 
    0x1fd04: JUMPI v1fce4(0x2bae4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2c4e4]
    =================================
    0xa5: va5(0x70a08231) = CONST 
    0xaa: vaa = EQ va5(0x70a08231), v35
    0x206e4: v206e4(0x2c4e4) = CONST 
    0x20704: JUMPI v206e4(0x2c4e4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2cee4]
    =================================
    0xb0: vb0(0x8da5cb5b) = CONST 
    0xb5: vb5 = EQ vb0(0x8da5cb5b), v35
    0x210e4: v210e4(0x2cee4) = CONST 
    0x21104: JUMPI v210e4(0x2cee4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2d8e4]
    =================================
    0xbb: vbb(0x95d89b41) = CONST 
    0xc0: vc0 = EQ vbb(0x95d89b41), v35
    0x21ae4: v21ae4(0x2d8e4) = CONST 
    0x21b04: JUMPI v21ae4(0x2d8e4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2e2e4]
    =================================
    0xc6: vc6(0xa9059cbb) = CONST 
    0xcb: vcb = EQ vc6(0xa9059cbb), v35
    0x224e4: v224e4(0x2e2e4) = CONST 
    0x22504: JUMPI v224e4(0x2e2e4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2ece4]
    =================================
    0xd1: vd1(0xabdf9bda) = CONST 
    0xd6: vd6 = EQ vd1(0xabdf9bda), v35
    0x22ee4: v22ee4(0x2ece4) = CONST 
    0x22f04: JUMPI v22ee4(0x2ece4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2f6e4]
    =================================
    0xdc: vdc(0xcefa80fc) = CONST 
    0xe1: ve1 = EQ vdc(0xcefa80fc), v35
    0x238e4: v238e4(0x2f6e4) = CONST 
    0x23904: JUMPI v238e4(0x2f6e4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x300e4]
    =================================
    0xe7: ve7(0xdd62ed3e) = CONST 
    0xec: vec = EQ ve7(0xdd62ed3e), v35
    0x242e4: v242e4(0x300e4) = CONST 
    0x24304: JUMPI v242e4(0x300e4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0x256e4, 0x30ae4]
    =================================
    0xf2: vf2(0xf2fde38b) = CONST 
    0xf7: vf7 = EQ vf2(0xf2fde38b), v35
    0x24ce4: v24ce4(0x30ae4) = CONST 
    0x24d04: JUMPI v24ce4(0x30ae4), vf7

    Begin block 0x256e4
    prev=[0x0, 0xf1], succ=[]
    =================================
    0x25704: v25704(0xfc) = CONST 
    0x25724: CALLPRIVATE v25704(0xfc)

    Begin block 0x30ae4
    prev=[0xf1], succ=[]
    =================================
    0x30b04: v30b04(0x6e0) = CONST 
    0x30b24: CALLPRIVATE v30b04(0x6e0)

    Begin block 0x300e4
    prev=[0xe6], succ=[]
    =================================
    0x30104: v30104(0x669) = CONST 
    0x30124: CALLPRIVATE v30104(0x669)

    Begin block 0x2f6e4
    prev=[0xdb], succ=[]
    =================================
    0x2f704: v2f704(0x63e) = CONST 
    0x2f724: CALLPRIVATE v2f704(0x63e)

    Begin block 0x2ece4
    prev=[0xd0], succ=[]
    =================================
    0x2ed04: v2ed04(0x613) = CONST 
    0x2ed24: CALLPRIVATE v2ed04(0x613)

    Begin block 0x2e2e4
    prev=[0xc5], succ=[]
    =================================
    0x2e304: v2e304(0x5ae) = CONST 
    0x2e324: CALLPRIVATE v2e304(0x5ae)

    Begin block 0x2d8e4
    prev=[0xba], succ=[]
    =================================
    0x2d904: v2d904(0x51e) = CONST 
    0x2d924: CALLPRIVATE v2d904(0x51e)

    Begin block 0x2cee4
    prev=[0xaf], succ=[]
    =================================
    0x2cf04: v2cf04(0x4c7) = CONST 
    0x2cf24: CALLPRIVATE v2cf04(0x4c7)

    Begin block 0x2c4e4
    prev=[0xa4], succ=[]
    =================================
    0x2c504: v2c504(0x470) = CONST 
    0x2c524: CALLPRIVATE v2c504(0x470)

    Begin block 0x2bae4
    prev=[0x99], succ=[]
    =================================
    0x2bb04: v2bb04(0x445) = CONST 
    0x2bb24: CALLPRIVATE v2bb04(0x445)

    Begin block 0x2b0e4
    prev=[0x8e], succ=[]
    =================================
    0x2b104: v2b104(0x3ce) = CONST 
    0x2b124: CALLPRIVATE v2b104(0x3ce)

    Begin block 0x2a6e4
    prev=[0x83], succ=[]
    =================================
    0x2a704: v2a704(0x3a3) = CONST 
    0x2a724: CALLPRIVATE v2a704(0x3a3)

    Begin block 0x29ce4
    prev=[0x78], succ=[]
    =================================
    0x29d04: v29d04(0x372) = CONST 
    0x29d24: CALLPRIVATE v29d04(0x372)

    Begin block 0x292e4
    prev=[0x6d], succ=[]
    =================================
    0x29304: v29304(0x347) = CONST 
    0x29324: CALLPRIVATE v29304(0x347)

    Begin block 0x288e4
    prev=[0x62], succ=[]
    =================================
    0x28904: v28904(0x2f0) = CONST 
    0x28924: CALLPRIVATE v28904(0x2f0)

    Begin block 0x27ee4
    prev=[0x57], succ=[]
    =================================
    0x27f04: v27f04(0x26b) = CONST 
    0x27f24: CALLPRIVATE v27f04(0x26b)

    Begin block 0x274e4
    prev=[0x4c], succ=[]
    =================================
    0x27504: v27504(0x240) = CONST 
    0x27524: CALLPRIVATE v27504(0x240)

    Begin block 0x26ae4
    prev=[0x41], succ=[]
    =================================
    0x26b04: v26b04(0x1db) = CONST 
    0x26b24: CALLPRIVATE v26b04(0x1db)

    Begin block 0x260e4
    prev=[0xd], succ=[]
    =================================
    0x26104: v26104(0x14b) = CONST 
    0x26124: CALLPRIVATE v26104(0x14b)

}

function name()() public {
    Begin block 0x14b
    prev=[], succ=[0x153, 0x157]
    =================================
    0x14c: v14c = CALLVALUE 
    0x14e: v14e = ISZERO v14c
    0x14f: v14f(0x157) = CONST 
    0x152: JUMPI v14f(0x157), v14e

    Begin block 0x153
    prev=[0x14b], succ=[]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: REVERT v153(0x0), v153(0x0)

    Begin block 0x157
    prev=[0x14b], succ=[0x160]
    =================================
    0x159: v159(0x160) = CONST 
    0x15c: v15c(0x723) = CONST 
    0x15f: v15f_0, v15f_1 = CALLPRIVATE v15c(0x723), v159(0x160)

    Begin block 0x160
    prev=[0x157], succ=[0x185]
    =================================
    0x161: v161(0x40) = CONST 
    0x163: v163 = MLOAD v161(0x40)
    0x166: v166(0x20) = CONST 
    0x168: v168 = ADD v166(0x20), v163
    0x16b: v16b = SUB v168, v163
    0x16d: MSTORE v163, v16b
    0x171: v171 = MLOAD v15f_0
    0x173: MSTORE v168, v171
    0x174: v174(0x20) = CONST 
    0x176: v176 = ADD v174(0x20), v168
    0x17a: v17a = MLOAD v15f_0
    0x17c: v17c(0x20) = CONST 
    0x17e: v17e = ADD v17c(0x20), v15f_0
    0x183: v183(0x0) = CONST 
    0x1f9c: v1f9c(0x185) = CONST 
    0x1fbc: JUMP v1f9c(0x185)

    Begin block 0x185
    prev=[0x160, 0x18e], succ=[0x18e, 0x1a0]
    =================================
    0x185_0x0: v185_0 = PHI v183(0x0), v199
    0x188: v188 = LT v185_0, v17a
    0x189: v189 = ISZERO v188
    0x18a: v18a(0x1a0) = CONST 
    0x18d: JUMPI v18a(0x1a0), v189

    Begin block 0x18e
    prev=[0x185], succ=[0x185]
    =================================
    0x18e_0x0: v18e_0 = PHI v183(0x0), v199
    0x190: v190 = ADD v17e, v18e_0
    0x191: v191 = MLOAD v190
    0x194: v194 = ADD v176, v18e_0
    0x195: MSTORE v194, v191
    0x196: v196(0x20) = CONST 
    0x199: v199 = ADD v18e_0, v196(0x20)
    0x19c: v19c(0x185) = CONST 
    0x19f: JUMP v19c(0x185)

    Begin block 0x1a0
    prev=[0x185], succ=[0x1b4, 0x1cd]
    =================================
    0x1a9: v1a9 = ADD v17a, v176
    0x1ab: v1ab(0x1f) = CONST 
    0x1ad: v1ad = AND v1ab(0x1f), v17a
    0x1af: v1af = ISZERO v1ad
    0x1b0: v1b0(0x1cd) = CONST 
    0x1b3: JUMPI v1b0(0x1cd), v1af

    Begin block 0x1b4
    prev=[0x1a0], succ=[0x1cd]
    =================================
    0x1b6: v1b6 = SUB v1a9, v1ad
    0x1b8: v1b8 = MLOAD v1b6
    0x1b9: v1b9(0x1) = CONST 
    0x1bc: v1bc(0x20) = CONST 
    0x1be: v1be = SUB v1bc(0x20), v1ad
    0x1bf: v1bf(0x100) = CONST 
    0x1c2: v1c2 = EXP v1bf(0x100), v1be
    0x1c3: v1c3 = SUB v1c2, v1b9(0x1)
    0x1c4: v1c4 = NOT v1c3
    0x1c5: v1c5 = AND v1c4, v1b8
    0x1c7: MSTORE v1b6, v1c5
    0x1c8: v1c8(0x20) = CONST 
    0x1ca: v1ca = ADD v1c8(0x20), v1b6
    0x299c: v299c(0x1cd) = CONST 
    0x29bc: JUMP v299c(0x1cd)

    Begin block 0x1cd
    prev=[0x1a0, 0x1b4], succ=[]
    =================================
    0x1cd_0x1: v1cd_1 = PHI v1a9, v1ca
    0x1d3: v1d3(0x40) = CONST 
    0x1d5: v1d5 = MLOAD v1d3(0x40)
    0x1d8: v1d8 = SUB v1cd_1, v1d5
    0x1da: RETURN v1d5, v1d8

}

function approve(address,uint256)() public {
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
    prev=[0x1db], succ=[0x7c1]
    =================================
    0x1e9: v1e9(0x226) = CONST 
    0x1ec: v1ec(0x4) = CONST 
    0x1ef: v1ef = CALLDATASIZE 
    0x1f0: v1f0 = SUB v1ef, v1ec(0x4)
    0x1f2: v1f2 = ADD v1ec(0x4), v1f0
    0x1f6: v1f6 = CALLDATALOAD v1ec(0x4)
    0x1f7: v1f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20c: v20c = AND v1f7(0xffffffffffffffffffffffffffffffffffffffff), v1f6
    0x20e: v20e(0x20) = CONST 
    0x210: v210(0x24) = ADD v20e(0x20), v1ec(0x4)
    0x216: v216 = CALLDATALOAD v210(0x24)
    0x218: v218(0x20) = CONST 
    0x21a: v21a(0x44) = ADD v218(0x20), v210(0x24)
    0x222: v222(0x7c1) = CONST 
    0x225: JUMP v222(0x7c1)

    Begin block 0x7c1
    prev=[0x1e7], succ=[0x226]
    =================================
    0x7c2: v7c2(0x0) = CONST 
    0x7c5: v7c5(0x3) = CONST 
    0x7c7: v7c7(0x0) = CONST 
    0x7c9: v7c9 = CALLER 
    0x7ca: v7ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7df: v7df = AND v7ca(0xffffffffffffffffffffffffffffffffffffffff), v7c9
    0x7e0: v7e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f5: v7f5 = AND v7e0(0xffffffffffffffffffffffffffffffffffffffff), v7df
    0x7f7: MSTORE v7c7(0x0), v7f5
    0x7f8: v7f8(0x20) = CONST 
    0x7fa: v7fa(0x20) = ADD v7f8(0x20), v7c7(0x0)
    0x7fd: MSTORE v7fa(0x20), v7c5(0x3)
    0x7fe: v7fe(0x20) = CONST 
    0x800: v800(0x40) = ADD v7fe(0x20), v7fa(0x20)
    0x801: v801(0x0) = CONST 
    0x803: v803 = SHA3 v801(0x0), v800(0x40)
    0x804: v804(0x0) = CONST 
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81c: v81c = AND v807(0xffffffffffffffffffffffffffffffffffffffff), v20c
    0x81d: v81d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x832: v832 = AND v81d(0xffffffffffffffffffffffffffffffffffffffff), v81c
    0x834: MSTORE v804(0x0), v832
    0x835: v835(0x20) = CONST 
    0x837: v837(0x20) = ADD v835(0x20), v804(0x0)
    0x83a: MSTORE v837(0x20), v803
    0x83b: v83b(0x20) = CONST 
    0x83d: v83d(0x40) = ADD v83b(0x20), v837(0x20)
    0x83e: v83e(0x0) = CONST 
    0x840: v840 = SHA3 v83e(0x0), v83d(0x40)
    0x843: SSTORE v840, v216
    0x846: v846(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85b: v85b = AND v846(0xffffffffffffffffffffffffffffffffffffffff), v20c
    0x85c: v85c = CALLER 
    0x85d: v85d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x872: v872 = AND v85d(0xffffffffffffffffffffffffffffffffffffffff), v85c
    0x873: v873(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x895: v895(0x40) = CONST 
    0x897: v897 = MLOAD v895(0x40)
    0x89b: MSTORE v897, v216
    0x89c: v89c(0x20) = CONST 
    0x89e: v89e = ADD v89c(0x20), v897
    0x8a2: v8a2(0x40) = CONST 
    0x8a4: v8a4 = MLOAD v8a2(0x40)
    0x8a7: v8a7 = SUB v89e, v8a4
    0x8a9: LOG3 v8a4, v8a7, v873(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v872, v85b
    0x8aa: v8aa(0x1) = CONST 
    0x8b2: JUMP v1e9(0x226)

    Begin block 0x226
    prev=[0x7c1], succ=[]
    =================================
    0x227: v227(0x40) = CONST 
    0x229: v229 = MLOAD v227(0x40)
    0x22c: v22c = ISZERO v8aa(0x1)
    0x22d: v22d = ISZERO v22c
    0x22e: v22e = ISZERO v22d
    0x22f: v22f = ISZERO v22e
    0x231: MSTORE v229, v22f
    0x232: v232(0x20) = CONST 
    0x234: v234 = ADD v232(0x20), v229
    0x238: v238(0x40) = CONST 
    0x23a: v23a = MLOAD v238(0x40)
    0x23d: v23d = SUB v234, v23a
    0x23f: RETURN v23a, v23d

}

function totalSupply()() public {
    Begin block 0x240
    prev=[], succ=[0x248, 0x24c]
    =================================
    0x241: v241 = CALLVALUE 
    0x243: v243 = ISZERO v241
    0x244: v244(0x24c) = CONST 
    0x247: JUMPI v244(0x24c), v243

    Begin block 0x248
    prev=[0x240], succ=[]
    =================================
    0x248: v248(0x0) = CONST 
    0x24b: REVERT v248(0x0), v248(0x0)

    Begin block 0x24c
    prev=[0x240], succ=[0x8b3]
    =================================
    0x24e: v24e(0x255) = CONST 
    0x251: v251(0x8b3) = CONST 
    0x254: JUMP v251(0x8b3)

    Begin block 0x8b3
    prev=[0x24c], succ=[0x255]
    =================================
    0x8b4: v8b4(0x7) = CONST 
    0x8b6: v8b6 = SLOAD v8b4(0x7)
    0x8b8: JUMP v24e(0x255)

    Begin block 0x255
    prev=[0x8b3], succ=[]
    =================================
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x25c: MSTORE v258, v8b6
    0x25d: v25d(0x20) = CONST 
    0x25f: v25f = ADD v25d(0x20), v258
    0x263: v263(0x40) = CONST 
    0x265: v265 = MLOAD v263(0x40)
    0x268: v268 = SUB v25f, v265
    0x26a: RETURN v265, v268

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x26b
    prev=[], succ=[0x273, 0x277]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26e: v26e = ISZERO v26c
    0x26f: v26f(0x277) = CONST 
    0x272: JUMPI v26f(0x277), v26e

    Begin block 0x273
    prev=[0x26b], succ=[]
    =================================
    0x273: v273(0x0) = CONST 
    0x276: REVERT v273(0x0), v273(0x0)

    Begin block 0x277
    prev=[0x26b], succ=[0x8b9]
    =================================
    0x279: v279(0x2d6) = CONST 
    0x27c: v27c(0x4) = CONST 
    0x27f: v27f = CALLDATASIZE 
    0x280: v280 = SUB v27f, v27c(0x4)
    0x282: v282 = ADD v27c(0x4), v280
    0x286: v286 = CALLDATALOAD v27c(0x4)
    0x287: v287(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29c: v29c = AND v287(0xffffffffffffffffffffffffffffffffffffffff), v286
    0x29e: v29e(0x20) = CONST 
    0x2a0: v2a0(0x24) = ADD v29e(0x20), v27c(0x4)
    0x2a6: v2a6 = CALLDATALOAD v2a0(0x24)
    0x2a7: v2a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bc: v2bc = AND v2a7(0xffffffffffffffffffffffffffffffffffffffff), v2a6
    0x2be: v2be(0x20) = CONST 
    0x2c0: v2c0(0x44) = ADD v2be(0x20), v2a0(0x24)
    0x2c6: v2c6 = CALLDATALOAD v2c0(0x44)
    0x2c8: v2c8(0x20) = CONST 
    0x2ca: v2ca(0x64) = ADD v2c8(0x20), v2c0(0x44)
    0x2d2: v2d2(0x8b9) = CONST 
    0x2d5: JUMP v2d2(0x8b9)

    Begin block 0x8b9
    prev=[0x277], succ=[0x913, 0x917]
    =================================
    0x8ba: v8ba(0x0) = CONST 
    0x8bc: v8bc(0x1) = CONST 
    0x8be: v8be(0x0) = CONST 
    0x8c1: v8c1 = SLOAD v8bc(0x1)
    0x8c3: v8c3(0x100) = CONST 
    0x8c6: v8c6(0x1) = EXP v8c3(0x100), v8be(0x0)
    0x8c8: v8c8 = DIV v8c1, v8c6(0x1)
    0x8c9: v8c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8de: v8de = AND v8c9(0xffffffffffffffffffffffffffffffffffffffff), v8c8
    0x8df: v8df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f4: v8f4 = AND v8df(0xffffffffffffffffffffffffffffffffffffffff), v8de
    0x8f5: v8f5 = CALLER 
    0x8f6: v8f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90b: v90b = AND v8f6(0xffffffffffffffffffffffffffffffffffffffff), v8f5
    0x90c: v90c = EQ v90b, v8f4
    0x90d: v90d = ISZERO v90c
    0x90e: v90e = ISZERO v90d
    0x90f: v90f(0x917) = CONST 
    0x912: JUMPI v90f(0x917), v90e

    Begin block 0x913
    prev=[0x8b9], succ=[]
    =================================
    0x913: v913(0x0) = CONST 
    0x916: REVERT v913(0x0), v913(0x0)

    Begin block 0x917
    prev=[0x8b9], succ=[0x961, 0x965]
    =================================
    0x919: v919(0x2) = CONST 
    0x91b: v91b(0x0) = CONST 
    0x91e: v91e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x933: v933 = AND v91e(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x934: v934(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x949: v949 = AND v934(0xffffffffffffffffffffffffffffffffffffffff), v933
    0x94b: MSTORE v91b(0x0), v949
    0x94c: v94c(0x20) = CONST 
    0x94e: v94e(0x20) = ADD v94c(0x20), v91b(0x0)
    0x951: MSTORE v94e(0x20), v919(0x2)
    0x952: v952(0x20) = CONST 
    0x954: v954(0x40) = ADD v952(0x20), v94e(0x20)
    0x955: v955(0x0) = CONST 
    0x957: v957 = SHA3 v955(0x0), v954(0x40)
    0x958: v958 = SLOAD v957
    0x959: v959 = LT v958, v2c6
    0x95a: v95a = ISZERO v959
    0x95b: v95b = ISZERO v95a
    0x95c: v95c = ISZERO v95b
    0x95d: v95d(0x965) = CONST 
    0x960: JUMPI v95d(0x965), v95c

    Begin block 0x961
    prev=[0x917], succ=[]
    =================================
    0x961: v961(0x0) = CONST 
    0x964: REVERT v961(0x0), v961(0x0)

    Begin block 0x965
    prev=[0x917], succ=[0x2d6]
    =================================
    0x967: v967(0x2) = CONST 
    0x969: v969(0x0) = CONST 
    0x96c: v96c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x981: v981 = AND v96c(0xffffffffffffffffffffffffffffffffffffffff), v2bc
    0x982: v982(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x997: v997 = AND v982(0xffffffffffffffffffffffffffffffffffffffff), v981
    0x999: MSTORE v969(0x0), v997
    0x99a: v99a(0x20) = CONST 
    0x99c: v99c(0x20) = ADD v99a(0x20), v969(0x0)
    0x99f: MSTORE v99c(0x20), v967(0x2)
    0x9a0: v9a0(0x20) = CONST 
    0x9a2: v9a2(0x40) = ADD v9a0(0x20), v99c(0x20)
    0x9a3: v9a3(0x0) = CONST 
    0x9a5: v9a5 = SHA3 v9a3(0x0), v9a2(0x40)
    0x9a6: v9a6(0x0) = CONST 
    0x9aa: v9aa = SLOAD v9a5
    0x9ab: v9ab = ADD v9aa, v2c6
    0x9b1: SSTORE v9a5, v9ab
    0x9b4: v9b4(0x2) = CONST 
    0x9b6: v9b6(0x0) = CONST 
    0x9b9: v9b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ce: v9ce = AND v9b9(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x9cf: v9cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e4: v9e4 = AND v9cf(0xffffffffffffffffffffffffffffffffffffffff), v9ce
    0x9e6: MSTORE v9b6(0x0), v9e4
    0x9e7: v9e7(0x20) = CONST 
    0x9e9: v9e9(0x20) = ADD v9e7(0x20), v9b6(0x0)
    0x9ec: MSTORE v9e9(0x20), v9b4(0x2)
    0x9ed: v9ed(0x20) = CONST 
    0x9ef: v9ef(0x40) = ADD v9ed(0x20), v9e9(0x20)
    0x9f0: v9f0(0x0) = CONST 
    0x9f2: v9f2 = SHA3 v9f0(0x0), v9ef(0x40)
    0x9f3: v9f3(0x0) = CONST 
    0x9f7: v9f7 = SLOAD v9f2
    0x9f8: v9f8 = SUB v9f7, v2c6
    0x9fe: SSTORE v9f2, v9f8
    0xa01: va01(0x3) = CONST 
    0xa03: va03(0x0) = CONST 
    0xa06: va06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1b: va1b = AND va06(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0xa1c: va1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa31: va31 = AND va1c(0xffffffffffffffffffffffffffffffffffffffff), va1b
    0xa33: MSTORE va03(0x0), va31
    0xa34: va34(0x20) = CONST 
    0xa36: va36(0x20) = ADD va34(0x20), va03(0x0)
    0xa39: MSTORE va36(0x20), va01(0x3)
    0xa3a: va3a(0x20) = CONST 
    0xa3c: va3c(0x40) = ADD va3a(0x20), va36(0x20)
    0xa3d: va3d(0x0) = CONST 
    0xa3f: va3f = SHA3 va3d(0x0), va3c(0x40)
    0xa40: va40(0x0) = CONST 
    0xa42: va42 = CALLER 
    0xa43: va43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa58: va58 = AND va43(0xffffffffffffffffffffffffffffffffffffffff), va42
    0xa59: va59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa6e: va6e = AND va59(0xffffffffffffffffffffffffffffffffffffffff), va58
    0xa70: MSTORE va40(0x0), va6e
    0xa71: va71(0x20) = CONST 
    0xa73: va73(0x20) = ADD va71(0x20), va40(0x0)
    0xa76: MSTORE va73(0x20), va3f
    0xa77: va77(0x20) = CONST 
    0xa79: va79(0x40) = ADD va77(0x20), va73(0x20)
    0xa7a: va7a(0x0) = CONST 
    0xa7c: va7c = SHA3 va7a(0x0), va79(0x40)
    0xa7d: va7d(0x0) = CONST 
    0xa81: va81 = SLOAD va7c
    0xa82: va82 = SUB va81, v2c6
    0xa88: SSTORE va7c, va82
    0xa8b: va8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa0: vaa0 = AND va8b(0xffffffffffffffffffffffffffffffffffffffff), v2bc
    0xaa2: vaa2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab7: vab7 = AND vaa2(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0xab8: vab8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xada: vada(0x40) = CONST 
    0xadc: vadc = MLOAD vada(0x40)
    0xae0: MSTORE vadc, v2c6
    0xae1: vae1(0x20) = CONST 
    0xae3: vae3 = ADD vae1(0x20), vadc
    0xae7: vae7(0x40) = CONST 
    0xae9: vae9 = MLOAD vae7(0x40)
    0xaec: vaec = SUB vae3, vae9
    0xaee: LOG3 vae9, vaec, vab8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vab7, vaa0
    0xaef: vaef(0x1) = CONST 
    0xaf8: JUMP v279(0x2d6)

    Begin block 0x2d6
    prev=[0x965], succ=[]
    =================================
    0x2d7: v2d7(0x40) = CONST 
    0x2d9: v2d9 = MLOAD v2d7(0x40)
    0x2dc: v2dc = ISZERO vaef(0x1)
    0x2dd: v2dd = ISZERO v2dc
    0x2de: v2de = ISZERO v2dd
    0x2df: v2df = ISZERO v2de
    0x2e1: MSTORE v2d9, v2df
    0x2e2: v2e2(0x20) = CONST 
    0x2e4: v2e4 = ADD v2e2(0x20), v2d9
    0x2e8: v2e8(0x40) = CONST 
    0x2ea: v2ea = MLOAD v2e8(0x40)
    0x2ed: v2ed = SUB v2e4, v2ea
    0x2ef: RETURN v2ea, v2ed

}

function balances(address)() public {
    Begin block 0x2f0
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f1: v2f1 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f1
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f0], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f0], succ=[0xaf9]
    =================================
    0x2fe: v2fe(0x331) = CONST 
    0x301: v301(0x4) = CONST 
    0x304: v304 = CALLDATASIZE 
    0x305: v305 = SUB v304, v301(0x4)
    0x307: v307 = ADD v301(0x4), v305
    0x30b: v30b = CALLDATALOAD v301(0x4)
    0x30c: v30c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x321: v321 = AND v30c(0xffffffffffffffffffffffffffffffffffffffff), v30b
    0x323: v323(0x20) = CONST 
    0x325: v325(0x24) = ADD v323(0x20), v301(0x4)
    0x32d: v32d(0xaf9) = CONST 
    0x330: JUMP v32d(0xaf9)

    Begin block 0xaf9
    prev=[0x2fc], succ=[0x331]
    =================================
    0xafa: vafa(0x2) = CONST 
    0xafc: vafc(0x20) = CONST 
    0xafe: MSTORE vafc(0x20), vafa(0x2)
    0xb00: vb00(0x0) = CONST 
    0xb02: MSTORE vb00(0x0), v321
    0xb03: vb03(0x40) = CONST 
    0xb05: vb05(0x0) = CONST 
    0xb07: vb07 = SHA3 vb05(0x0), vb03(0x40)
    0xb08: vb08(0x0) = CONST 
    0xb0e: vb0e = SLOAD vb07
    0xb10: JUMP v2fe(0x331)

    Begin block 0x331
    prev=[0xaf9], succ=[]
    =================================
    0x332: v332(0x40) = CONST 
    0x334: v334 = MLOAD v332(0x40)
    0x338: MSTORE v334, vb0e
    0x339: v339(0x20) = CONST 
    0x33b: v33b = ADD v339(0x20), v334
    0x33f: v33f(0x40) = CONST 
    0x341: v341 = MLOAD v33f(0x40)
    0x344: v344 = SUB v33b, v341
    0x346: RETURN v341, v344

}

function ResearchAndDevelopment()() public {
    Begin block 0x347
    prev=[], succ=[0x34f, 0x353]
    =================================
    0x348: v348 = CALLVALUE 
    0x34a: v34a = ISZERO v348
    0x34b: v34b(0x353) = CONST 
    0x34e: JUMPI v34b(0x353), v34a

    Begin block 0x34f
    prev=[0x347], succ=[]
    =================================
    0x34f: v34f(0x0) = CONST 
    0x352: REVERT v34f(0x0), v34f(0x0)

    Begin block 0x353
    prev=[0x347], succ=[0xb11]
    =================================
    0x355: v355(0x35c) = CONST 
    0x358: v358(0xb11) = CONST 
    0x35b: JUMP v358(0xb11)

    Begin block 0xb11
    prev=[0x353], succ=[0x35c]
    =================================
    0xb12: vb12(0xc) = CONST 
    0xb14: vb14 = SLOAD vb12(0xc)
    0xb16: JUMP v355(0x35c)

    Begin block 0x35c
    prev=[0xb11], succ=[]
    =================================
    0x35d: v35d(0x40) = CONST 
    0x35f: v35f = MLOAD v35d(0x40)
    0x363: MSTORE v35f, vb14
    0x364: v364(0x20) = CONST 
    0x366: v366 = ADD v364(0x20), v35f
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x36f: v36f = SUB v366, v36c
    0x371: RETURN v36c, v36f

}

function decimals()() public {
    Begin block 0x372
    prev=[], succ=[0x37a, 0x37e]
    =================================
    0x373: v373 = CALLVALUE 
    0x375: v375 = ISZERO v373
    0x376: v376(0x37e) = CONST 
    0x379: JUMPI v376(0x37e), v375

    Begin block 0x37a
    prev=[0x372], succ=[]
    =================================
    0x37a: v37a(0x0) = CONST 
    0x37d: REVERT v37a(0x0), v37a(0x0)

    Begin block 0x37e
    prev=[0x372], succ=[0xb17]
    =================================
    0x380: v380(0x387) = CONST 
    0x383: v383(0xb17) = CONST 
    0x386: JUMP v383(0xb17)

    Begin block 0xb17
    prev=[0x37e], succ=[0x387]
    =================================
    0xb18: vb18(0x5) = CONST 
    0xb1a: vb1a(0x0) = CONST 
    0xb1d: vb1d = SLOAD vb18(0x5)
    0xb1f: vb1f(0x100) = CONST 
    0xb22: vb22(0x1) = EXP vb1f(0x100), vb1a(0x0)
    0xb24: vb24 = DIV vb1d, vb22(0x1)
    0xb25: vb25(0xff) = CONST 
    0xb27: vb27 = AND vb25(0xff), vb24
    0xb29: JUMP v380(0x387)

    Begin block 0x387
    prev=[0xb17], succ=[]
    =================================
    0x388: v388(0x40) = CONST 
    0x38a: v38a = MLOAD v388(0x40)
    0x38d: v38d(0xff) = CONST 
    0x38f: v38f = AND v38d(0xff), vb27
    0x390: v390(0xff) = CONST 
    0x392: v392 = AND v390(0xff), v38f
    0x394: MSTORE v38a, v392
    0x395: v395(0x20) = CONST 
    0x397: v397 = ADD v395(0x20), v38a
    0x39b: v39b(0x40) = CONST 
    0x39d: v39d = MLOAD v39b(0x40)
    0x3a0: v3a0 = SUB v397, v39d
    0x3a2: RETURN v39d, v3a0

}

function MinerEdgeCommunity()() public {
    Begin block 0x3a3
    prev=[], succ=[0x3ab, 0x3af]
    =================================
    0x3a4: v3a4 = CALLVALUE 
    0x3a6: v3a6 = ISZERO v3a4
    0x3a7: v3a7(0x3af) = CONST 
    0x3aa: JUMPI v3a7(0x3af), v3a6

    Begin block 0x3ab
    prev=[0x3a3], succ=[]
    =================================
    0x3ab: v3ab(0x0) = CONST 
    0x3ae: REVERT v3ab(0x0), v3ab(0x0)

    Begin block 0x3af
    prev=[0x3a3], succ=[0xb2a]
    =================================
    0x3b1: v3b1(0x3b8) = CONST 
    0x3b4: v3b4(0xb2a) = CONST 
    0x3b7: JUMP v3b4(0xb2a)

    Begin block 0xb2a
    prev=[0x3af], succ=[0x3b8]
    =================================
    0xb2b: vb2b(0xb) = CONST 
    0xb2d: vb2d = SLOAD vb2b(0xb)
    0xb2f: JUMP v3b1(0x3b8)

    Begin block 0x3b8
    prev=[0xb2a], succ=[]
    =================================
    0x3b9: v3b9(0x40) = CONST 
    0x3bb: v3bb = MLOAD v3b9(0x40)
    0x3bf: MSTORE v3bb, vb2d
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v3bb
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cb: v3cb = SUB v3c2, v3c8
    0x3cd: RETURN v3c8, v3cb

}

function allowed(address,address)() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d6, 0x3da]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d1: v3d1 = ISZERO v3cf
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3ce], succ=[]
    =================================
    0x3d6: v3d6(0x0) = CONST 
    0x3d9: REVERT v3d6(0x0), v3d6(0x0)

    Begin block 0x3da
    prev=[0x3ce], succ=[0xb30]
    =================================
    0x3dc: v3dc(0x42f) = CONST 
    0x3df: v3df(0x4) = CONST 
    0x3e2: v3e2 = CALLDATASIZE 
    0x3e3: v3e3 = SUB v3e2, v3df(0x4)
    0x3e5: v3e5 = ADD v3df(0x4), v3e3
    0x3e9: v3e9 = CALLDATALOAD v3df(0x4)
    0x3ea: v3ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ff: v3ff = AND v3ea(0xffffffffffffffffffffffffffffffffffffffff), v3e9
    0x401: v401(0x20) = CONST 
    0x403: v403(0x24) = ADD v401(0x20), v3df(0x4)
    0x409: v409 = CALLDATALOAD v403(0x24)
    0x40a: v40a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41f: v41f = AND v40a(0xffffffffffffffffffffffffffffffffffffffff), v409
    0x421: v421(0x20) = CONST 
    0x423: v423(0x44) = ADD v421(0x20), v403(0x24)
    0x42b: v42b(0xb30) = CONST 
    0x42e: JUMP v42b(0xb30)

    Begin block 0xb30
    prev=[0x3da], succ=[0x42f]
    =================================
    0xb31: vb31(0x3) = CONST 
    0xb33: vb33(0x20) = CONST 
    0xb35: MSTORE vb33(0x20), vb31(0x3)
    0xb37: vb37(0x0) = CONST 
    0xb39: MSTORE vb37(0x0), v3ff
    0xb3a: vb3a(0x40) = CONST 
    0xb3c: vb3c(0x0) = CONST 
    0xb3e: vb3e = SHA3 vb3c(0x0), vb3a(0x40)
    0xb3f: vb3f(0x20) = CONST 
    0xb41: MSTORE vb3f(0x20), vb3e
    0xb43: vb43(0x0) = CONST 
    0xb45: MSTORE vb43(0x0), v41f
    0xb46: vb46(0x40) = CONST 
    0xb48: vb48(0x0) = CONST 
    0xb4a: vb4a = SHA3 vb48(0x0), vb46(0x40)
    0xb4b: vb4b(0x0) = CONST 
    0xb52: vb52 = SLOAD vb4a
    0xb54: JUMP v3dc(0x42f)

    Begin block 0x42f
    prev=[0xb30], succ=[]
    =================================
    0x430: v430(0x40) = CONST 
    0x432: v432 = MLOAD v430(0x40)
    0x436: MSTORE v432, vb52
    0x437: v437(0x20) = CONST 
    0x439: v439 = ADD v437(0x20), v432
    0x43d: v43d(0x40) = CONST 
    0x43f: v43f = MLOAD v43d(0x40)
    0x442: v442 = SUB v439, v43f
    0x444: RETURN v43f, v442

}

function tokenDecimal()() public {
    Begin block 0x445
    prev=[], succ=[0x44d, 0x451]
    =================================
    0x446: v446 = CALLVALUE 
    0x448: v448 = ISZERO v446
    0x449: v449(0x451) = CONST 
    0x44c: JUMPI v449(0x451), v448

    Begin block 0x44d
    prev=[0x445], succ=[]
    =================================
    0x44d: v44d(0x0) = CONST 
    0x450: REVERT v44d(0x0), v44d(0x0)

    Begin block 0x451
    prev=[0x445], succ=[0xb55]
    =================================
    0x453: v453(0x45a) = CONST 
    0x456: v456(0xb55) = CONST 
    0x459: JUMP v456(0xb55)

    Begin block 0xb55
    prev=[0x451], succ=[0x45a]
    =================================
    0xb56: vb56(0x8) = CONST 
    0xb58: vb58 = SLOAD vb56(0x8)
    0xb5a: JUMP v453(0x45a)

    Begin block 0x45a
    prev=[0xb55], succ=[]
    =================================
    0x45b: v45b(0x40) = CONST 
    0x45d: v45d = MLOAD v45b(0x40)
    0x461: MSTORE v45d, vb58
    0x462: v462(0x20) = CONST 
    0x464: v464 = ADD v462(0x20), v45d
    0x468: v468(0x40) = CONST 
    0x46a: v46a = MLOAD v468(0x40)
    0x46d: v46d = SUB v464, v46a
    0x46f: RETURN v46a, v46d

}

function balanceOf(address)() public {
    Begin block 0x470
    prev=[], succ=[0x478, 0x47c]
    =================================
    0x471: v471 = CALLVALUE 
    0x473: v473 = ISZERO v471
    0x474: v474(0x47c) = CONST 
    0x477: JUMPI v474(0x47c), v473

    Begin block 0x478
    prev=[0x470], succ=[]
    =================================
    0x478: v478(0x0) = CONST 
    0x47b: REVERT v478(0x0), v478(0x0)

    Begin block 0x47c
    prev=[0x470], succ=[0xb5b]
    =================================
    0x47e: v47e(0x4b1) = CONST 
    0x481: v481(0x4) = CONST 
    0x484: v484 = CALLDATASIZE 
    0x485: v485 = SUB v484, v481(0x4)
    0x487: v487 = ADD v481(0x4), v485
    0x48b: v48b = CALLDATALOAD v481(0x4)
    0x48c: v48c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a1: v4a1 = AND v48c(0xffffffffffffffffffffffffffffffffffffffff), v48b
    0x4a3: v4a3(0x20) = CONST 
    0x4a5: v4a5(0x24) = ADD v4a3(0x20), v481(0x4)
    0x4ad: v4ad(0xb5b) = CONST 
    0x4b0: JUMP v4ad(0xb5b)

    Begin block 0xb5b
    prev=[0x47c], succ=[0x4b1]
    =================================
    0xb5c: vb5c(0x0) = CONST 
    0xb5e: vb5e(0x2) = CONST 
    0xb60: vb60(0x0) = CONST 
    0xb63: vb63(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb78: vb78 = AND vb63(0xffffffffffffffffffffffffffffffffffffffff), v4a1
    0xb79: vb79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8e: vb8e = AND vb79(0xffffffffffffffffffffffffffffffffffffffff), vb78
    0xb90: MSTORE vb60(0x0), vb8e
    0xb91: vb91(0x20) = CONST 
    0xb93: vb93(0x20) = ADD vb91(0x20), vb60(0x0)
    0xb96: MSTORE vb93(0x20), vb5e(0x2)
    0xb97: vb97(0x20) = CONST 
    0xb99: vb99(0x40) = ADD vb97(0x20), vb93(0x20)
    0xb9a: vb9a(0x0) = CONST 
    0xb9c: vb9c = SHA3 vb9a(0x0), vb99(0x40)
    0xb9d: vb9d = SLOAD vb9c
    0xba3: JUMP v47e(0x4b1)

    Begin block 0x4b1
    prev=[0xb5b], succ=[]
    =================================
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b8: MSTORE v4b4, vb9d
    0x4b9: v4b9(0x20) = CONST 
    0x4bb: v4bb = ADD v4b9(0x20), v4b4
    0x4bf: v4bf(0x40) = CONST 
    0x4c1: v4c1 = MLOAD v4bf(0x40)
    0x4c4: v4c4 = SUB v4bb, v4c1
    0x4c6: RETURN v4c1, v4c4

}

function owner()() public {
    Begin block 0x4c7
    prev=[], succ=[0x4cf, 0x4d3]
    =================================
    0x4c8: v4c8 = CALLVALUE 
    0x4ca: v4ca = ISZERO v4c8
    0x4cb: v4cb(0x4d3) = CONST 
    0x4ce: JUMPI v4cb(0x4d3), v4ca

    Begin block 0x4cf
    prev=[0x4c7], succ=[]
    =================================
    0x4cf: v4cf(0x0) = CONST 
    0x4d2: REVERT v4cf(0x0), v4cf(0x0)

    Begin block 0x4d3
    prev=[0x4c7], succ=[0xba4]
    =================================
    0x4d5: v4d5(0x4dc) = CONST 
    0x4d8: v4d8(0xba4) = CONST 
    0x4db: JUMP v4d8(0xba4)

    Begin block 0xba4
    prev=[0x4d3], succ=[0x4dc]
    =================================
    0xba5: vba5(0x1) = CONST 
    0xba7: vba7(0x0) = CONST 
    0xbaa: vbaa = SLOAD vba5(0x1)
    0xbac: vbac(0x100) = CONST 
    0xbaf: vbaf(0x1) = EXP vbac(0x100), vba7(0x0)
    0xbb1: vbb1 = DIV vbaa, vbaf(0x1)
    0xbb2: vbb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc7: vbc7 = AND vbb2(0xffffffffffffffffffffffffffffffffffffffff), vbb1
    0xbc9: JUMP v4d5(0x4dc)

    Begin block 0x4dc
    prev=[0xba4], succ=[]
    =================================
    0x4dd: v4dd(0x40) = CONST 
    0x4df: v4df = MLOAD v4dd(0x40)
    0x4e2: v4e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f7: v4f7 = AND v4e2(0xffffffffffffffffffffffffffffffffffffffff), vbc7
    0x4f8: v4f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50d: v50d = AND v4f8(0xffffffffffffffffffffffffffffffffffffffff), v4f7
    0x50f: MSTORE v4df, v50d
    0x510: v510(0x20) = CONST 
    0x512: v512 = ADD v510(0x20), v4df
    0x516: v516(0x40) = CONST 
    0x518: v518 = MLOAD v516(0x40)
    0x51b: v51b = SUB v512, v518
    0x51d: RETURN v518, v51b

}

function symbol()() public {
    Begin block 0x51e
    prev=[], succ=[0x526, 0x52a]
    =================================
    0x51f: v51f = CALLVALUE 
    0x521: v521 = ISZERO v51f
    0x522: v522(0x52a) = CONST 
    0x525: JUMPI v522(0x52a), v521

    Begin block 0x526
    prev=[0x51e], succ=[]
    =================================
    0x526: v526(0x0) = CONST 
    0x529: REVERT v526(0x0), v526(0x0)

    Begin block 0x52a
    prev=[0x51e], succ=[0x533]
    =================================
    0x52c: v52c(0x533) = CONST 
    0x52f: v52f(0xbca) = CONST 
    0x532: v532_0, v532_1 = CALLPRIVATE v52f(0xbca), v52c(0x533)

    Begin block 0x533
    prev=[0x52a], succ=[0x558]
    =================================
    0x534: v534(0x40) = CONST 
    0x536: v536 = MLOAD v534(0x40)
    0x539: v539(0x20) = CONST 
    0x53b: v53b = ADD v539(0x20), v536
    0x53e: v53e = SUB v53b, v536
    0x540: MSTORE v536, v53e
    0x544: v544 = MLOAD v532_0
    0x546: MSTORE v53b, v544
    0x547: v547(0x20) = CONST 
    0x549: v549 = ADD v547(0x20), v53b
    0x54d: v54d = MLOAD v532_0
    0x54f: v54f(0x20) = CONST 
    0x551: v551 = ADD v54f(0x20), v532_0
    0x556: v556(0x0) = CONST 
    0x339c: v339c(0x558) = CONST 
    0x33bc: JUMP v339c(0x558)

    Begin block 0x558
    prev=[0x533, 0x561], succ=[0x561, 0x573]
    =================================
    0x558_0x0: v558_0 = PHI v556(0x0), v56c
    0x55b: v55b = LT v558_0, v54d
    0x55c: v55c = ISZERO v55b
    0x55d: v55d(0x573) = CONST 
    0x560: JUMPI v55d(0x573), v55c

    Begin block 0x561
    prev=[0x558], succ=[0x558]
    =================================
    0x561_0x0: v561_0 = PHI v556(0x0), v56c
    0x563: v563 = ADD v551, v561_0
    0x564: v564 = MLOAD v563
    0x567: v567 = ADD v549, v561_0
    0x568: MSTORE v567, v564
    0x569: v569(0x20) = CONST 
    0x56c: v56c = ADD v561_0, v569(0x20)
    0x56f: v56f(0x558) = CONST 
    0x572: JUMP v56f(0x558)

    Begin block 0x573
    prev=[0x558], succ=[0x587, 0x5a0]
    =================================
    0x57c: v57c = ADD v54d, v549
    0x57e: v57e(0x1f) = CONST 
    0x580: v580 = AND v57e(0x1f), v54d
    0x582: v582 = ISZERO v580
    0x583: v583(0x5a0) = CONST 
    0x586: JUMPI v583(0x5a0), v582

    Begin block 0x587
    prev=[0x573], succ=[0x5a0]
    =================================
    0x589: v589 = SUB v57c, v580
    0x58b: v58b = MLOAD v589
    0x58c: v58c(0x1) = CONST 
    0x58f: v58f(0x20) = CONST 
    0x591: v591 = SUB v58f(0x20), v580
    0x592: v592(0x100) = CONST 
    0x595: v595 = EXP v592(0x100), v591
    0x596: v596 = SUB v595, v58c(0x1)
    0x597: v597 = NOT v596
    0x598: v598 = AND v597, v58b
    0x59a: MSTORE v589, v598
    0x59b: v59b(0x20) = CONST 
    0x59d: v59d = ADD v59b(0x20), v589
    0x3d9c: v3d9c(0x5a0) = CONST 
    0x3dbc: JUMP v3d9c(0x5a0)

    Begin block 0x5a0
    prev=[0x573, 0x587], succ=[]
    =================================
    0x5a0_0x1: v5a0_1 = PHI v57c, v59d
    0x5a6: v5a6(0x40) = CONST 
    0x5a8: v5a8 = MLOAD v5a6(0x40)
    0x5ab: v5ab = SUB v5a0_1, v5a8
    0x5ad: RETURN v5a8, v5ab

}

function transfer(address,uint256)() public {
    Begin block 0x5ae
    prev=[], succ=[0x5b6, 0x5ba]
    =================================
    0x5af: v5af = CALLVALUE 
    0x5b1: v5b1 = ISZERO v5af
    0x5b2: v5b2(0x5ba) = CONST 
    0x5b5: JUMPI v5b2(0x5ba), v5b1

    Begin block 0x5b6
    prev=[0x5ae], succ=[]
    =================================
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: REVERT v5b6(0x0), v5b6(0x0)

    Begin block 0x5ba
    prev=[0x5ae], succ=[0xc68]
    =================================
    0x5bc: v5bc(0x5f9) = CONST 
    0x5bf: v5bf(0x4) = CONST 
    0x5c2: v5c2 = CALLDATASIZE 
    0x5c3: v5c3 = SUB v5c2, v5bf(0x4)
    0x5c5: v5c5 = ADD v5bf(0x4), v5c3
    0x5c9: v5c9 = CALLDATALOAD v5bf(0x4)
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e1: v5e1(0x20) = CONST 
    0x5e3: v5e3(0x24) = ADD v5e1(0x20), v5bf(0x4)
    0x5e9: v5e9 = CALLDATALOAD v5e3(0x24)
    0x5eb: v5eb(0x20) = CONST 
    0x5ed: v5ed(0x44) = ADD v5eb(0x20), v5e3(0x24)
    0x5f5: v5f5(0xc68) = CONST 
    0x5f8: JUMP v5f5(0xc68)

    Begin block 0xc68
    prev=[0x5ba], succ=[0xcb4, 0xcb8]
    =================================
    0xc69: vc69(0x0) = CONST 
    0xc6c: vc6c(0x2) = CONST 
    0xc6e: vc6e(0x0) = CONST 
    0xc70: vc70 = CALLER 
    0xc71: vc71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc86: vc86 = AND vc71(0xffffffffffffffffffffffffffffffffffffffff), vc70
    0xc87: vc87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc9c: vc9c = AND vc87(0xffffffffffffffffffffffffffffffffffffffff), vc86
    0xc9e: MSTORE vc6e(0x0), vc9c
    0xc9f: vc9f(0x20) = CONST 
    0xca1: vca1(0x20) = ADD vc9f(0x20), vc6e(0x0)
    0xca4: MSTORE vca1(0x20), vc6c(0x2)
    0xca5: vca5(0x20) = CONST 
    0xca7: vca7(0x40) = ADD vca5(0x20), vca1(0x20)
    0xca8: vca8(0x0) = CONST 
    0xcaa: vcaa = SHA3 vca8(0x0), vca7(0x40)
    0xcab: vcab = SLOAD vcaa
    0xcac: vcac = LT vcab, v5e9
    0xcad: vcad = ISZERO vcac
    0xcae: vcae = ISZERO vcad
    0xcaf: vcaf = ISZERO vcae
    0xcb0: vcb0(0xcb8) = CONST 
    0xcb3: JUMPI vcb0(0xcb8), vcaf

    Begin block 0xcb4
    prev=[0xc68], succ=[]
    =================================
    0xcb4: vcb4(0x0) = CONST 
    0xcb7: REVERT vcb4(0x0), vcb4(0x0)

    Begin block 0xcb8
    prev=[0xc68], succ=[0x5f9]
    =================================
    0xcba: vcba(0x2) = CONST 
    0xcbc: vcbc(0x0) = CONST 
    0xcbe: vcbe = CALLER 
    0xcbf: vcbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd4: vcd4 = AND vcbf(0xffffffffffffffffffffffffffffffffffffffff), vcbe
    0xcd5: vcd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcea: vcea = AND vcd5(0xffffffffffffffffffffffffffffffffffffffff), vcd4
    0xcec: MSTORE vcbc(0x0), vcea
    0xced: vced(0x20) = CONST 
    0xcef: vcef(0x20) = ADD vced(0x20), vcbc(0x0)
    0xcf2: MSTORE vcef(0x20), vcba(0x2)
    0xcf3: vcf3(0x20) = CONST 
    0xcf5: vcf5(0x40) = ADD vcf3(0x20), vcef(0x20)
    0xcf6: vcf6(0x0) = CONST 
    0xcf8: vcf8 = SHA3 vcf6(0x0), vcf5(0x40)
    0xcf9: vcf9(0x0) = CONST 
    0xcfd: vcfd = SLOAD vcf8
    0xcfe: vcfe = SUB vcfd, v5e9
    0xd04: SSTORE vcf8, vcfe
    0xd07: vd07(0x2) = CONST 
    0xd09: vd09(0x0) = CONST 
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd21: vd21 = AND vd0c(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0xd22: vd22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd37: vd37 = AND vd22(0xffffffffffffffffffffffffffffffffffffffff), vd21
    0xd39: MSTORE vd09(0x0), vd37
    0xd3a: vd3a(0x20) = CONST 
    0xd3c: vd3c(0x20) = ADD vd3a(0x20), vd09(0x0)
    0xd3f: MSTORE vd3c(0x20), vd07(0x2)
    0xd40: vd40(0x20) = CONST 
    0xd42: vd42(0x40) = ADD vd40(0x20), vd3c(0x20)
    0xd43: vd43(0x0) = CONST 
    0xd45: vd45 = SHA3 vd43(0x0), vd42(0x40)
    0xd46: vd46(0x0) = CONST 
    0xd4a: vd4a = SLOAD vd45
    0xd4b: vd4b = ADD vd4a, v5e9
    0xd51: SSTORE vd45, vd4b
    0xd54: vd54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd69: vd69 = AND vd54(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0xd6a: vd6a = CALLER 
    0xd6b: vd6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd80: vd80 = AND vd6b(0xffffffffffffffffffffffffffffffffffffffff), vd6a
    0xd81: vd81(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xda3: vda3(0x40) = CONST 
    0xda5: vda5 = MLOAD vda3(0x40)
    0xda9: MSTORE vda5, v5e9
    0xdaa: vdaa(0x20) = CONST 
    0xdac: vdac = ADD vdaa(0x20), vda5
    0xdb0: vdb0(0x40) = CONST 
    0xdb2: vdb2 = MLOAD vdb0(0x40)
    0xdb5: vdb5 = SUB vdac, vdb2
    0xdb7: LOG3 vdb2, vdb5, vd81(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd80, vd69
    0xdb8: vdb8(0x1) = CONST 
    0xdc0: JUMP v5bc(0x5f9)

    Begin block 0x5f9
    prev=[0xcb8], succ=[]
    =================================
    0x5fa: v5fa(0x40) = CONST 
    0x5fc: v5fc = MLOAD v5fa(0x40)
    0x5ff: v5ff = ISZERO vdb8(0x1)
    0x600: v600 = ISZERO v5ff
    0x601: v601 = ISZERO v600
    0x602: v602 = ISZERO v601
    0x604: MSTORE v5fc, v602
    0x605: v605(0x20) = CONST 
    0x607: v607 = ADD v605(0x20), v5fc
    0x60b: v60b(0x40) = CONST 
    0x60d: v60d = MLOAD v60b(0x40)
    0x610: v610 = SUB v607, v60d
    0x612: RETURN v60d, v610

}

function bountyProgam()() public {
    Begin block 0x613
    prev=[], succ=[0x61b, 0x61f]
    =================================
    0x614: v614 = CALLVALUE 
    0x616: v616 = ISZERO v614
    0x617: v617(0x61f) = CONST 
    0x61a: JUMPI v617(0x61f), v616

    Begin block 0x61b
    prev=[0x613], succ=[]
    =================================
    0x61b: v61b(0x0) = CONST 
    0x61e: REVERT v61b(0x0), v61b(0x0)

    Begin block 0x61f
    prev=[0x613], succ=[0xdc1]
    =================================
    0x621: v621(0x628) = CONST 
    0x624: v624(0xdc1) = CONST 
    0x627: JUMP v624(0xdc1)

    Begin block 0xdc1
    prev=[0x61f], succ=[0x628]
    =================================
    0xdc2: vdc2(0xa) = CONST 
    0xdc4: vdc4 = SLOAD vdc2(0xa)
    0xdc6: JUMP v621(0x628)

    Begin block 0x628
    prev=[0xdc1], succ=[]
    =================================
    0x629: v629(0x40) = CONST 
    0x62b: v62b = MLOAD v629(0x40)
    0x62f: MSTORE v62b, vdc4
    0x630: v630(0x20) = CONST 
    0x632: v632 = ADD v630(0x20), v62b
    0x636: v636(0x40) = CONST 
    0x638: v638 = MLOAD v636(0x40)
    0x63b: v63b = SUB v632, v638
    0x63d: RETURN v638, v63b

}

function foundersTeam()() public {
    Begin block 0x63e
    prev=[], succ=[0x646, 0x64a]
    =================================
    0x63f: v63f = CALLVALUE 
    0x641: v641 = ISZERO v63f
    0x642: v642(0x64a) = CONST 
    0x645: JUMPI v642(0x64a), v641

    Begin block 0x646
    prev=[0x63e], succ=[]
    =================================
    0x646: v646(0x0) = CONST 
    0x649: REVERT v646(0x0), v646(0x0)

    Begin block 0x64a
    prev=[0x63e], succ=[0xdc7]
    =================================
    0x64c: v64c(0x653) = CONST 
    0x64f: v64f(0xdc7) = CONST 
    0x652: JUMP v64f(0xdc7)

    Begin block 0xdc7
    prev=[0x64a], succ=[0x653]
    =================================
    0xdc8: vdc8(0x9) = CONST 
    0xdca: vdca = SLOAD vdc8(0x9)
    0xdcc: JUMP v64c(0x653)

    Begin block 0x653
    prev=[0xdc7], succ=[]
    =================================
    0x654: v654(0x40) = CONST 
    0x656: v656 = MLOAD v654(0x40)
    0x65a: MSTORE v656, vdca
    0x65b: v65b(0x20) = CONST 
    0x65d: v65d = ADD v65b(0x20), v656
    0x661: v661(0x40) = CONST 
    0x663: v663 = MLOAD v661(0x40)
    0x666: v666 = SUB v65d, v663
    0x668: RETURN v663, v666

}

function allowance(address,address)() public {
    Begin block 0x669
    prev=[], succ=[0x671, 0x675]
    =================================
    0x66a: v66a = CALLVALUE 
    0x66c: v66c = ISZERO v66a
    0x66d: v66d(0x675) = CONST 
    0x670: JUMPI v66d(0x675), v66c

    Begin block 0x671
    prev=[0x669], succ=[]
    =================================
    0x671: v671(0x0) = CONST 
    0x674: REVERT v671(0x0), v671(0x0)

    Begin block 0x675
    prev=[0x669], succ=[0xdcd]
    =================================
    0x677: v677(0x6ca) = CONST 
    0x67a: v67a(0x4) = CONST 
    0x67d: v67d = CALLDATASIZE 
    0x67e: v67e = SUB v67d, v67a(0x4)
    0x680: v680 = ADD v67a(0x4), v67e
    0x684: v684 = CALLDATALOAD v67a(0x4)
    0x685: v685(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69a: v69a = AND v685(0xffffffffffffffffffffffffffffffffffffffff), v684
    0x69c: v69c(0x20) = CONST 
    0x69e: v69e(0x24) = ADD v69c(0x20), v67a(0x4)
    0x6a4: v6a4 = CALLDATALOAD v69e(0x24)
    0x6a5: v6a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ba: v6ba = AND v6a5(0xffffffffffffffffffffffffffffffffffffffff), v6a4
    0x6bc: v6bc(0x20) = CONST 
    0x6be: v6be(0x44) = ADD v6bc(0x20), v69e(0x24)
    0x6c6: v6c6(0xdcd) = CONST 
    0x6c9: JUMP v6c6(0xdcd)

    Begin block 0xdcd
    prev=[0x675], succ=[0x6ca]
    =================================
    0xdce: vdce(0x0) = CONST 
    0xdd0: vdd0(0x3) = CONST 
    0xdd2: vdd2(0x0) = CONST 
    0xdd5: vdd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdea: vdea = AND vdd5(0xffffffffffffffffffffffffffffffffffffffff), v69a
    0xdeb: vdeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe00: ve00 = AND vdeb(0xffffffffffffffffffffffffffffffffffffffff), vdea
    0xe02: MSTORE vdd2(0x0), ve00
    0xe03: ve03(0x20) = CONST 
    0xe05: ve05(0x20) = ADD ve03(0x20), vdd2(0x0)
    0xe08: MSTORE ve05(0x20), vdd0(0x3)
    0xe09: ve09(0x20) = CONST 
    0xe0b: ve0b(0x40) = ADD ve09(0x20), ve05(0x20)
    0xe0c: ve0c(0x0) = CONST 
    0xe0e: ve0e = SHA3 ve0c(0x0), ve0b(0x40)
    0xe0f: ve0f(0x0) = CONST 
    0xe12: ve12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe27: ve27 = AND ve12(0xffffffffffffffffffffffffffffffffffffffff), v6ba
    0xe28: ve28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe3d: ve3d = AND ve28(0xffffffffffffffffffffffffffffffffffffffff), ve27
    0xe3f: MSTORE ve0f(0x0), ve3d
    0xe40: ve40(0x20) = CONST 
    0xe42: ve42(0x20) = ADD ve40(0x20), ve0f(0x0)
    0xe45: MSTORE ve42(0x20), ve0e
    0xe46: ve46(0x20) = CONST 
    0xe48: ve48(0x40) = ADD ve46(0x20), ve42(0x20)
    0xe49: ve49(0x0) = CONST 
    0xe4b: ve4b = SHA3 ve49(0x0), ve48(0x40)
    0xe4c: ve4c = SLOAD ve4b
    0xe53: JUMP v677(0x6ca)

    Begin block 0x6ca
    prev=[0xdcd], succ=[]
    =================================
    0x6cb: v6cb(0x40) = CONST 
    0x6cd: v6cd = MLOAD v6cb(0x40)
    0x6d1: MSTORE v6cd, ve4c
    0x6d2: v6d2(0x20) = CONST 
    0x6d4: v6d4 = ADD v6d2(0x20), v6cd
    0x6d8: v6d8(0x40) = CONST 
    0x6da: v6da = MLOAD v6d8(0x40)
    0x6dd: v6dd = SUB v6d4, v6da
    0x6df: RETURN v6da, v6dd

}

function transferOwnership(address)() public {
    Begin block 0x6e0
    prev=[], succ=[0x6e8, 0x6ec]
    =================================
    0x6e1: v6e1 = CALLVALUE 
    0x6e3: v6e3 = ISZERO v6e1
    0x6e4: v6e4(0x6ec) = CONST 
    0x6e7: JUMPI v6e4(0x6ec), v6e3

    Begin block 0x6e8
    prev=[0x6e0], succ=[]
    =================================
    0x6e8: v6e8(0x0) = CONST 
    0x6eb: REVERT v6e8(0x0), v6e8(0x0)

    Begin block 0x6ec
    prev=[0x6e0], succ=[0xe54]
    =================================
    0x6ee: v6ee(0x721) = CONST 
    0x6f1: v6f1(0x4) = CONST 
    0x6f4: v6f4 = CALLDATASIZE 
    0x6f5: v6f5 = SUB v6f4, v6f1(0x4)
    0x6f7: v6f7 = ADD v6f1(0x4), v6f5
    0x6fb: v6fb = CALLDATALOAD v6f1(0x4)
    0x6fc: v6fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x711: v711 = AND v6fc(0xffffffffffffffffffffffffffffffffffffffff), v6fb
    0x713: v713(0x20) = CONST 
    0x715: v715(0x24) = ADD v713(0x20), v6f1(0x4)
    0x71d: v71d(0xe54) = CONST 
    0x720: JUMP v71d(0xe54)

    Begin block 0xe54
    prev=[0x6ec], succ=[0xeac, 0xeb0]
    =================================
    0xe55: ve55(0x1) = CONST 
    0xe57: ve57(0x0) = CONST 
    0xe5a: ve5a = SLOAD ve55(0x1)
    0xe5c: ve5c(0x100) = CONST 
    0xe5f: ve5f(0x1) = EXP ve5c(0x100), ve57(0x0)
    0xe61: ve61 = DIV ve5a, ve5f(0x1)
    0xe62: ve62(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe77: ve77 = AND ve62(0xffffffffffffffffffffffffffffffffffffffff), ve61
    0xe78: ve78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe8d: ve8d = AND ve78(0xffffffffffffffffffffffffffffffffffffffff), ve77
    0xe8e: ve8e = CALLER 
    0xe8f: ve8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea4: vea4 = AND ve8f(0xffffffffffffffffffffffffffffffffffffffff), ve8e
    0xea5: vea5 = EQ vea4, ve8d
    0xea6: vea6 = ISZERO vea5
    0xea7: vea7 = ISZERO vea6
    0xea8: vea8(0xeb0) = CONST 
    0xeab: JUMPI vea8(0xeb0), vea7

    Begin block 0xeac
    prev=[0xe54], succ=[]
    =================================
    0xeac: veac(0x0) = CONST 
    0xeaf: REVERT veac(0x0), veac(0x0)

    Begin block 0xeb0
    prev=[0xe54], succ=[0xee8, 0xeec]
    =================================
    0xeb1: veb1(0x0) = CONST 
    0xeb3: veb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec8: vec8(0x0) = AND veb3(0xffffffffffffffffffffffffffffffffffffffff), veb1(0x0)
    0xeca: veca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedf: vedf = AND veca(0xffffffffffffffffffffffffffffffffffffffff), v711
    0xee0: vee0 = EQ vedf, vec8(0x0)
    0xee1: vee1 = ISZERO vee0
    0xee2: vee2 = ISZERO vee1
    0xee3: vee3 = ISZERO vee2
    0xee4: vee4(0xeec) = CONST 
    0xee7: JUMPI vee4(0xeec), vee3

    Begin block 0xee8
    prev=[0xeb0], succ=[]
    =================================
    0xee8: vee8(0x0) = CONST 
    0xeeb: REVERT vee8(0x0), vee8(0x0)

    Begin block 0xeec
    prev=[0xeb0], succ=[0x721]
    =================================
    0xeee: veee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf03: vf03 = AND veee(0xffffffffffffffffffffffffffffffffffffffff), v711
    0xf04: vf04(0x1) = CONST 
    0xf06: vf06(0x0) = CONST 
    0xf09: vf09 = SLOAD vf04(0x1)
    0xf0b: vf0b(0x100) = CONST 
    0xf0e: vf0e(0x1) = EXP vf0b(0x100), vf06(0x0)
    0xf10: vf10 = DIV vf09, vf0e(0x1)
    0xf11: vf11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf26: vf26 = AND vf11(0xffffffffffffffffffffffffffffffffffffffff), vf10
    0xf27: vf27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3c: vf3c = AND vf27(0xffffffffffffffffffffffffffffffffffffffff), vf26
    0xf3d: vf3d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xf5e: vf5e(0x40) = CONST 
    0xf60: vf60 = MLOAD vf5e(0x40)
    0xf61: vf61(0x40) = CONST 
    0xf63: vf63 = MLOAD vf61(0x40)
    0xf66: vf66 = SUB vf60, vf63
    0xf68: LOG3 vf63, vf66, vf3d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vf3c, vf03
    0xf6a: vf6a(0x1) = CONST 
    0xf6c: vf6c(0x0) = CONST 
    0xf6e: vf6e(0x100) = CONST 
    0xf71: vf71(0x1) = EXP vf6e(0x100), vf6c(0x0)
    0xf73: vf73 = SLOAD vf6a(0x1)
    0xf75: vf75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8a: vf8a(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf75(0xffffffffffffffffffffffffffffffffffffffff), vf71(0x1)
    0xf8b: vf8b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf8a(0xffffffffffffffffffffffffffffffffffffffff)
    0xf8c: vf8c = AND vf8b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf73
    0xf8f: vf8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa4: vfa4 = AND vf8f(0xffffffffffffffffffffffffffffffffffffffff), v711
    0xfa5: vfa5 = MUL vfa4, vf71(0x1)
    0xfa6: vfa6 = OR vfa5, vf8c
    0xfa8: SSTORE vf6a(0x1), vfa6
    0xfab: JUMP v6ee(0x721)

    Begin block 0x721
    prev=[0xeec], succ=[]
    =================================
    0x722: STOP 

}

function 0x723(v723arg0) private {
    Begin block 0x723
    prev=[], succ=[0x773, 0xcb98]
    =================================
    0x724: v724(0x4) = CONST 
    0x727: v727 = SLOAD v724(0x4)
    0x728: v728(0x1) = CONST 
    0x72b: v72b(0x1) = CONST 
    0x72d: v72d = AND v72b(0x1), v727
    0x72e: v72e = ISZERO v72d
    0x72f: v72f(0x100) = CONST 
    0x732: v732 = MUL v72f(0x100), v72e
    0x733: v733 = SUB v732, v728(0x1)
    0x734: v734 = AND v733, v727
    0x735: v735(0x2) = CONST 
    0x738: v738 = DIV v734, v735(0x2)
    0x73a: v73a(0x1f) = CONST 
    0x73c: v73c = ADD v73a(0x1f), v738
    0x73d: v73d(0x20) = CONST 
    0x741: v741 = DIV v73c, v73d(0x20)
    0x742: v742 = MUL v741, v73d(0x20)
    0x743: v743(0x20) = CONST 
    0x745: v745 = ADD v743(0x20), v742
    0x746: v746(0x40) = CONST 
    0x748: v748 = MLOAD v746(0x40)
    0x74b: v74b = ADD v748, v745
    0x74c: v74c(0x40) = CONST 
    0x74e: MSTORE v74c(0x40), v74b
    0x755: MSTORE v748, v738
    0x756: v756(0x20) = CONST 
    0x758: v758 = ADD v756(0x20), v748
    0x75b: v75b = SLOAD v724(0x4)
    0x75c: v75c(0x1) = CONST 
    0x75f: v75f(0x1) = CONST 
    0x761: v761 = AND v75f(0x1), v75b
    0x762: v762 = ISZERO v761
    0x763: v763(0x100) = CONST 
    0x766: v766 = MUL v763(0x100), v762
    0x767: v767 = SUB v766, v75c(0x1)
    0x768: v768 = AND v767, v75b
    0x769: v769(0x2) = CONST 
    0x76c: v76c = DIV v768, v769(0x2)
    0x76e: v76e = ISZERO v76c
    0x76f: v76f(0xcb98) = CONST 
    0x772: JUMPI v76f(0xcb98), v76e

    Begin block 0x773
    prev=[0x723], succ=[0x77b, 0x78e]
    =================================
    0x774: v774(0x1f) = CONST 
    0x776: v776 = LT v774(0x1f), v76c
    0x777: v777(0x78e) = CONST 
    0x77a: JUMPI v777(0x78e), v776

    Begin block 0x77b
    prev=[0x773], succ=[0xcbbf]
    =================================
    0x77b: v77b(0x100) = CONST 
    0x780: v780 = SLOAD v724(0x4)
    0x781: v781 = DIV v780, v77b(0x100)
    0x782: v782 = MUL v781, v77b(0x100)
    0x784: MSTORE v758, v782
    0x786: v786(0x20) = CONST 
    0x788: v788 = ADD v786(0x20), v758
    0x78a: v78a(0xcbbf) = CONST 
    0x78d: JUMP v78a(0xcbbf)

    Begin block 0xcbbf
    prev=[0x77b], succ=[]
    =================================
    0xcbc6: RETURNPRIVATE v723arg0, v748, v723arg0

    Begin block 0x78e
    prev=[0x773], succ=[0x79c]
    =================================
    0x790: v790 = ADD v758, v76c
    0x793: v793(0x0) = CONST 
    0x795: MSTORE v793(0x0), v724(0x4)
    0x796: v796(0x20) = CONST 
    0x798: v798(0x0) = CONST 
    0x79a: v79a = SHA3 v798(0x0), v796(0x20)
    0x479c: v479c(0x79c) = CONST 
    0x47bc: JUMP v479c(0x79c)

    Begin block 0x79c
    prev=[0x78e, 0x79c], succ=[0x79c, 0x7b0]
    =================================
    0x79c_0x0: v79c_0 = PHI v758, v7a8
    0x79c_0x1: v79c_1 = PHI v79a, v7a4
    0x79e: v79e = SLOAD v79c_1
    0x7a0: MSTORE v79c_0, v79e
    0x7a2: v7a2(0x1) = CONST 
    0x7a4: v7a4 = ADD v7a2(0x1), v79c_1
    0x7a6: v7a6(0x20) = CONST 
    0x7a8: v7a8 = ADD v7a6(0x20), v79c_0
    0x7ab: v7ab = GT v790, v7a8
    0x7ac: v7ac(0x79c) = CONST 
    0x7af: JUMPI v7ac(0x79c), v7ab

    Begin block 0x7b0
    prev=[0x79c], succ=[0xcc34]
    =================================
    0x7b2: v7b2 = SUB v7a8, v790
    0x7b3: v7b3(0x1f) = CONST 
    0x7b5: v7b5 = AND v7b3(0x1f), v7b2
    0x7b7: v7b7 = ADD v790, v7b5
    0x519c: v519c(0xcc34) = CONST 
    0x51bc: JUMP v519c(0xcc34)

    Begin block 0xcc34
    prev=[0x7b0], succ=[]
    =================================
    0xcc3b: RETURNPRIVATE v723arg0, v748, v723arg0

    Begin block 0xcb98
    prev=[0x723], succ=[]
    =================================
    0xcb9f: RETURNPRIVATE v723arg0, v748, v723arg0

}

function 0xbca(vbcaarg0) private {
    Begin block 0xbca
    prev=[], succ=[0xc1a, 0xcbe6]
    =================================
    0xbcb: vbcb(0x6) = CONST 
    0xbce: vbce = SLOAD vbcb(0x6)
    0xbcf: vbcf(0x1) = CONST 
    0xbd2: vbd2(0x1) = CONST 
    0xbd4: vbd4 = AND vbd2(0x1), vbce
    0xbd5: vbd5 = ISZERO vbd4
    0xbd6: vbd6(0x100) = CONST 
    0xbd9: vbd9 = MUL vbd6(0x100), vbd5
    0xbda: vbda = SUB vbd9, vbcf(0x1)
    0xbdb: vbdb = AND vbda, vbce
    0xbdc: vbdc(0x2) = CONST 
    0xbdf: vbdf = DIV vbdb, vbdc(0x2)
    0xbe1: vbe1(0x1f) = CONST 
    0xbe3: vbe3 = ADD vbe1(0x1f), vbdf
    0xbe4: vbe4(0x20) = CONST 
    0xbe8: vbe8 = DIV vbe3, vbe4(0x20)
    0xbe9: vbe9 = MUL vbe8, vbe4(0x20)
    0xbea: vbea(0x20) = CONST 
    0xbec: vbec = ADD vbea(0x20), vbe9
    0xbed: vbed(0x40) = CONST 
    0xbef: vbef = MLOAD vbed(0x40)
    0xbf2: vbf2 = ADD vbef, vbec
    0xbf3: vbf3(0x40) = CONST 
    0xbf5: MSTORE vbf3(0x40), vbf2
    0xbfc: MSTORE vbef, vbdf
    0xbfd: vbfd(0x20) = CONST 
    0xbff: vbff = ADD vbfd(0x20), vbef
    0xc02: vc02 = SLOAD vbcb(0x6)
    0xc03: vc03(0x1) = CONST 
    0xc06: vc06(0x1) = CONST 
    0xc08: vc08 = AND vc06(0x1), vc02
    0xc09: vc09 = ISZERO vc08
    0xc0a: vc0a(0x100) = CONST 
    0xc0d: vc0d = MUL vc0a(0x100), vc09
    0xc0e: vc0e = SUB vc0d, vc03(0x1)
    0xc0f: vc0f = AND vc0e, vc02
    0xc10: vc10(0x2) = CONST 
    0xc13: vc13 = DIV vc0f, vc10(0x2)
    0xc15: vc15 = ISZERO vc13
    0xc16: vc16(0xcbe6) = CONST 
    0xc19: JUMPI vc16(0xcbe6), vc15

    Begin block 0xc1a
    prev=[0xbca], succ=[0xc22, 0xc35]
    =================================
    0xc1b: vc1b(0x1f) = CONST 
    0xc1d: vc1d = LT vc1b(0x1f), vc13
    0xc1e: vc1e(0xc35) = CONST 
    0xc21: JUMPI vc1e(0xc35), vc1d

    Begin block 0xc22
    prev=[0xc1a], succ=[0xcc0d]
    =================================
    0xc22: vc22(0x100) = CONST 
    0xc27: vc27 = SLOAD vbcb(0x6)
    0xc28: vc28 = DIV vc27, vc22(0x100)
    0xc29: vc29 = MUL vc28, vc22(0x100)
    0xc2b: MSTORE vbff, vc29
    0xc2d: vc2d(0x20) = CONST 
    0xc2f: vc2f = ADD vc2d(0x20), vbff
    0xc31: vc31(0xcc0d) = CONST 
    0xc34: JUMP vc31(0xcc0d)

    Begin block 0xcc0d
    prev=[0xc22], succ=[]
    =================================
    0xcc14: RETURNPRIVATE vbcaarg0, vbef, vbcaarg0

    Begin block 0xc35
    prev=[0xc1a], succ=[0xc43]
    =================================
    0xc37: vc37 = ADD vbff, vc13
    0xc3a: vc3a(0x0) = CONST 
    0xc3c: MSTORE vc3a(0x0), vbcb(0x6)
    0xc3d: vc3d(0x20) = CONST 
    0xc3f: vc3f(0x0) = CONST 
    0xc41: vc41 = SHA3 vc3f(0x0), vc3d(0x20)
    0x5b9c: v5b9c(0xc43) = CONST 
    0x5bbc: JUMP v5b9c(0xc43)

    Begin block 0xc43
    prev=[0xc35, 0xc43], succ=[0xc43, 0xc57]
    =================================
    0xc43_0x0: vc43_0 = PHI vbff, vc4f
    0xc43_0x1: vc43_1 = PHI vc41, vc4b
    0xc45: vc45 = SLOAD vc43_1
    0xc47: MSTORE vc43_0, vc45
    0xc49: vc49(0x1) = CONST 
    0xc4b: vc4b = ADD vc49(0x1), vc43_1
    0xc4d: vc4d(0x20) = CONST 
    0xc4f: vc4f = ADD vc4d(0x20), vc43_0
    0xc52: vc52 = GT vc37, vc4f
    0xc53: vc53(0xc43) = CONST 
    0xc56: JUMPI vc53(0xc43), vc52

    Begin block 0xc57
    prev=[0xc43], succ=[0xcc5b]
    =================================
    0xc59: vc59 = SUB vc4f, vc37
    0xc5a: vc5a(0x1f) = CONST 
    0xc5c: vc5c = AND vc5a(0x1f), vc59
    0xc5e: vc5e = ADD vc37, vc5c
    0x659c: v659c(0xcc5b) = CONST 
    0x65bc: JUMP v659c(0xcc5b)

    Begin block 0xcc5b
    prev=[0xc57], succ=[]
    =================================
    0xcc62: RETURNPRIVATE vbcaarg0, vbef, vbcaarg0

    Begin block 0xcbe6
    prev=[0xbca], succ=[]
    =================================
    0xcbed: RETURNPRIVATE vbcaarg0, vbef, vbcaarg0

}

function fallback()() public {
    Begin block 0xfc
    prev=[], succ=[]
    =================================
    0xfd: vfd = CALLVALUE 
    0xfe: vfe(0x2) = CONST 
    0x100: v100(0x0) = CONST 
    0x102: v102 = CALLER 
    0x103: v103(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x118: v118 = AND v103(0xffffffffffffffffffffffffffffffffffffffff), v102
    0x119: v119(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e: v12e = AND v119(0xffffffffffffffffffffffffffffffffffffffff), v118
    0x130: MSTORE v100(0x0), v12e
    0x131: v131(0x20) = CONST 
    0x133: v133(0x20) = ADD v131(0x20), v100(0x0)
    0x136: MSTORE v133(0x20), vfe(0x2)
    0x137: v137(0x20) = CONST 
    0x139: v139(0x40) = ADD v137(0x20), v133(0x20)
    0x13a: v13a(0x0) = CONST 
    0x13c: v13c = SHA3 v13a(0x0), v139(0x40)
    0x13d: v13d(0x0) = CONST 
    0x141: v141 = SLOAD v13c
    0x142: v142 = ADD v141, vfd
    0x148: SSTORE v13c, v142
    0x14a: STOP 

}

