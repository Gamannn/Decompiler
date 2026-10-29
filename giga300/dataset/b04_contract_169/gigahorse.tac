// ---- Gigahorse recovered facts ----
// Contract: b04_contract_169
// Public functions (20):
//   MAX_GOAL_EBC()  [0x4056fe06]
//   TokenPerETH()  [0x3f52c660]
//   buy()  [0xa6f2ae3a]
//   endsAt()  [0xa09284a]
//   fallback()  [0x00000000]
//   finalize(address)  [0x4ef39b75]
//   finalized()  [0xb3f05b97]
//   investedAmountOf(address)  [0x1aae3460]
//   investorCount()  [0xd7e64c00]
//   kill()  [0x41c0e1b5]
//   owner()  [0x8da5cb5b]
//   setEndsAt(uint256)  [0x6e50eb3f]
//   setRate(uint256)  [0x34fcf437]
//   startsAt()  [0xaf468682]
//   state()  [0xc19d93fb]
//   token()  [0xfc0c546a]
//   tokenAmountOf(address)  [0x97b150ca]
//   tokensSold()  [0x518ab2a8]
//   transferOwnership(address)  [0xf2fde38b]
//   weiRaised()  [0x4042b66f]
// Storage (13 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xc, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (4):
//   kill() guarded by stor0x0_0_19 [owner/access-guarded]
//   setEndsAt(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setRate(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1fe5a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1365a: v1365a(0x1fe5a) = CONST 
    0x1367a: JUMPI v1365a(0x1fe5a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2085a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa09284a) = CONST 
    0x3c: v3c = EQ v37(0xa09284a), v35
    0x1405a: v1405a(0x2085a) = CONST 
    0x1407a: JUMPI v1405a(0x2085a), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2125a]
    =================================
    0x42: v42(0x1aae3460) = CONST 
    0x47: v47 = EQ v42(0x1aae3460), v35
    0x14a5a: v14a5a(0x2125a) = CONST 
    0x14a7a: JUMPI v14a5a(0x2125a), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x21c5a]
    =================================
    0x4d: v4d(0x34fcf437) = CONST 
    0x52: v52 = EQ v4d(0x34fcf437), v35
    0x1545a: v1545a(0x21c5a) = CONST 
    0x1547a: JUMPI v1545a(0x21c5a), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2265a]
    =================================
    0x58: v58(0x3f52c660) = CONST 
    0x5d: v5d = EQ v58(0x3f52c660), v35
    0x15e5a: v15e5a(0x2265a) = CONST 
    0x15e7a: JUMPI v15e5a(0x2265a), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2305a]
    =================================
    0x63: v63(0x4042b66f) = CONST 
    0x68: v68 = EQ v63(0x4042b66f), v35
    0x1685a: v1685a(0x2305a) = CONST 
    0x1687a: JUMPI v1685a(0x2305a), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x23a5a]
    =================================
    0x6e: v6e(0x4056fe06) = CONST 
    0x73: v73 = EQ v6e(0x4056fe06), v35
    0x1725a: v1725a(0x23a5a) = CONST 
    0x1727a: JUMPI v1725a(0x23a5a), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2445a]
    =================================
    0x79: v79(0x41c0e1b5) = CONST 
    0x7e: v7e = EQ v79(0x41c0e1b5), v35
    0x17c5a: v17c5a(0x2445a) = CONST 
    0x17c7a: JUMPI v17c5a(0x2445a), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x24e5a]
    =================================
    0x84: v84(0x4ef39b75) = CONST 
    0x89: v89 = EQ v84(0x4ef39b75), v35
    0x1865a: v1865a(0x24e5a) = CONST 
    0x1867a: JUMPI v1865a(0x24e5a), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2585a]
    =================================
    0x8f: v8f(0x518ab2a8) = CONST 
    0x94: v94 = EQ v8f(0x518ab2a8), v35
    0x1905a: v1905a(0x2585a) = CONST 
    0x1907a: JUMPI v1905a(0x2585a), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2625a]
    =================================
    0x9a: v9a(0x6e50eb3f) = CONST 
    0x9f: v9f = EQ v9a(0x6e50eb3f), v35
    0x19a5a: v19a5a(0x2625a) = CONST 
    0x19a7a: JUMPI v19a5a(0x2625a), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x26c5a]
    =================================
    0xa5: va5(0x8da5cb5b) = CONST 
    0xaa: vaa = EQ va5(0x8da5cb5b), v35
    0x1a45a: v1a45a(0x26c5a) = CONST 
    0x1a47a: JUMPI v1a45a(0x26c5a), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2765a]
    =================================
    0xb0: vb0(0x97b150ca) = CONST 
    0xb5: vb5 = EQ vb0(0x97b150ca), v35
    0x1ae5a: v1ae5a(0x2765a) = CONST 
    0x1ae7a: JUMPI v1ae5a(0x2765a), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2805a]
    =================================
    0xbb: vbb(0xa6f2ae3a) = CONST 
    0xc0: vc0 = EQ vbb(0xa6f2ae3a), v35
    0x1b85a: v1b85a(0x2805a) = CONST 
    0x1b87a: JUMPI v1b85a(0x2805a), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x28a5a]
    =================================
    0xc6: vc6(0xaf468682) = CONST 
    0xcb: vcb = EQ vc6(0xaf468682), v35
    0x1c25a: v1c25a(0x28a5a) = CONST 
    0x1c27a: JUMPI v1c25a(0x28a5a), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2945a]
    =================================
    0xd1: vd1(0xb3f05b97) = CONST 
    0xd6: vd6 = EQ vd1(0xb3f05b97), v35
    0x1cc5a: v1cc5a(0x2945a) = CONST 
    0x1cc7a: JUMPI v1cc5a(0x2945a), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x29e5a]
    =================================
    0xdc: vdc(0xc19d93fb) = CONST 
    0xe1: ve1 = EQ vdc(0xc19d93fb), v35
    0x1d65a: v1d65a(0x29e5a) = CONST 
    0x1d67a: JUMPI v1d65a(0x29e5a), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2a85a]
    =================================
    0xe7: ve7(0xd7e64c00) = CONST 
    0xec: vec = EQ ve7(0xd7e64c00), v35
    0x1e05a: v1e05a(0x2a85a) = CONST 
    0x1e07a: JUMPI v1e05a(0x2a85a), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2b25a]
    =================================
    0xf2: vf2(0xf2fde38b) = CONST 
    0xf7: vf7 = EQ vf2(0xf2fde38b), v35
    0x1ea5a: v1ea5a(0x2b25a) = CONST 
    0x1ea7a: JUMPI v1ea5a(0x2b25a), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x1fe5a, 0x2bc5a]
    =================================
    0xfd: vfd(0xfc0c546a) = CONST 
    0x102: v102 = EQ vfd(0xfc0c546a), v35
    0x1f45a: v1f45a(0x2bc5a) = CONST 
    0x1f47a: JUMPI v1f45a(0x2bc5a), v102

    Begin block 0x1fe5a
    prev=[0x0, 0xfc], succ=[]
    =================================
    0x1fe7a: v1fe7a(0x107) = CONST 
    0x1fe9a: CALLPRIVATE v1fe7a(0x107)

    Begin block 0x2bc5a
    prev=[0xfc], succ=[]
    =================================
    0x2bc7a: v2bc7a(0x4b1) = CONST 
    0x2bc9a: CALLPRIVATE v2bc7a(0x4b1)

    Begin block 0x2b25a
    prev=[0xf1], succ=[]
    =================================
    0x2b27a: v2b27a(0x478) = CONST 
    0x2b29a: CALLPRIVATE v2b27a(0x478)

    Begin block 0x2a85a
    prev=[0xe6], succ=[]
    =================================
    0x2a87a: v2a87a(0x44f) = CONST 
    0x2a89a: CALLPRIVATE v2a87a(0x44f)

    Begin block 0x29e5a
    prev=[0xdb], succ=[]
    =================================
    0x29e7a: v29e7a(0x3c1) = CONST 
    0x29e9a: CALLPRIVATE v29e7a(0x3c1)

    Begin block 0x2945a
    prev=[0xd0], succ=[]
    =================================
    0x2947a: v2947a(0x394) = CONST 
    0x2949a: CALLPRIVATE v2947a(0x394)

    Begin block 0x28a5a
    prev=[0xc5], succ=[]
    =================================
    0x28a7a: v28a7a(0x36b) = CONST 
    0x28a9a: CALLPRIVATE v28a7a(0x36b)

    Begin block 0x2805a
    prev=[0xba], succ=[]
    =================================
    0x2807a: v2807a(0x361) = CONST 
    0x2809a: CALLPRIVATE v2807a(0x361)

    Begin block 0x2765a
    prev=[0xaf], succ=[]
    =================================
    0x2767a: v2767a(0x314) = CONST 
    0x2769a: CALLPRIVATE v2767a(0x314)

    Begin block 0x26c5a
    prev=[0xa4], succ=[]
    =================================
    0x26c7a: v26c7a(0x2bf) = CONST 
    0x26c9a: CALLPRIVATE v26c7a(0x2bf)

    Begin block 0x2625a
    prev=[0x99], succ=[]
    =================================
    0x2627a: v2627a(0x29c) = CONST 
    0x2629a: CALLPRIVATE v2627a(0x29c)

    Begin block 0x2585a
    prev=[0x8e], succ=[]
    =================================
    0x2587a: v2587a(0x273) = CONST 
    0x2589a: CALLPRIVATE v2587a(0x273)

    Begin block 0x24e5a
    prev=[0x83], succ=[]
    =================================
    0x24e7a: v24e7a(0x23a) = CONST 
    0x24e9a: CALLPRIVATE v24e7a(0x23a)

    Begin block 0x2445a
    prev=[0x78], succ=[]
    =================================
    0x2447a: v2447a(0x225) = CONST 
    0x2449a: CALLPRIVATE v2447a(0x225)

    Begin block 0x23a5a
    prev=[0x6d], succ=[]
    =================================
    0x23a7a: v23a7a(0x1fc) = CONST 
    0x23a9a: CALLPRIVATE v23a7a(0x1fc)

    Begin block 0x2305a
    prev=[0x62], succ=[]
    =================================
    0x2307a: v2307a(0x1d3) = CONST 
    0x2309a: CALLPRIVATE v2307a(0x1d3)

    Begin block 0x2265a
    prev=[0x57], succ=[]
    =================================
    0x2267a: v2267a(0x1aa) = CONST 
    0x2269a: CALLPRIVATE v2267a(0x1aa)

    Begin block 0x21c5a
    prev=[0x4c], succ=[]
    =================================
    0x21c7a: v21c7a(0x187) = CONST 
    0x21c9a: CALLPRIVATE v21c7a(0x187)

    Begin block 0x2125a
    prev=[0x41], succ=[]
    =================================
    0x2127a: v2127a(0x13a) = CONST 
    0x2129a: CALLPRIVATE v2127a(0x13a)

    Begin block 0x2085a
    prev=[0xd], succ=[]
    =================================
    0x2087a: v2087a(0x111) = CONST 
    0x2089a: CALLPRIVATE v2087a(0x111)

}

function fallback()() public {
    Begin block 0x107
    prev=[], succ=[0x10f]
    =================================
    0x108: v108(0x10f) = CONST 
    0x10b: v10b(0x506) = CONST 
    0x10e: CALLPRIVATE v10b(0x506), v108(0x10f)

    Begin block 0x10f
    prev=[0x107], succ=[]
    =================================
    0x110: STOP 

}

function endsAt()() public {
    Begin block 0x111
    prev=[], succ=[0x118, 0x11c]
    =================================
    0x112: v112 = CALLVALUE 
    0x113: v113 = ISZERO v112
    0x114: v114(0x11c) = CONST 
    0x117: JUMPI v114(0x11c), v113

    Begin block 0x118
    prev=[0x111], succ=[]
    =================================
    0x118: v118(0x0) = CONST 
    0x11b: REVERT v118(0x0), v118(0x0)

    Begin block 0x11c
    prev=[0x111], succ=[0x511]
    =================================
    0x11d: v11d(0x124) = CONST 
    0x120: v120(0x511) = CONST 
    0x123: JUMP v120(0x511)

    Begin block 0x511
    prev=[0x11c], succ=[0x124]
    =================================
    0x512: v512(0x4) = CONST 
    0x514: v514 = SLOAD v512(0x4)
    0x516: JUMP v11d(0x124)

    Begin block 0x124
    prev=[0x511], succ=[]
    =================================
    0x125: v125(0x40) = CONST 
    0x127: v127 = MLOAD v125(0x40)
    0x12b: MSTORE v127, v514
    0x12c: v12c(0x20) = CONST 
    0x12e: v12e = ADD v12c(0x20), v127
    0x132: v132(0x40) = CONST 
    0x134: v134 = MLOAD v132(0x40)
    0x137: v137 = SUB v12e, v134
    0x139: RETURN v134, v137

}

function investedAmountOf(address)() public {
    Begin block 0x13a
    prev=[], succ=[0x141, 0x145]
    =================================
    0x13b: v13b = CALLVALUE 
    0x13c: v13c = ISZERO v13b
    0x13d: v13d(0x145) = CONST 
    0x140: JUMPI v13d(0x145), v13c

    Begin block 0x141
    prev=[0x13a], succ=[]
    =================================
    0x141: v141(0x0) = CONST 
    0x144: REVERT v141(0x0), v141(0x0)

    Begin block 0x145
    prev=[0x13a], succ=[0x517]
    =================================
    0x146: v146(0x171) = CONST 
    0x149: v149(0x4) = CONST 
    0x14d: v14d = CALLDATALOAD v149(0x4)
    0x14e: v14e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x163: v163 = AND v14e(0xffffffffffffffffffffffffffffffffffffffff), v14d
    0x165: v165(0x20) = CONST 
    0x167: v167(0x24) = ADD v165(0x20), v149(0x4)
    0x16d: v16d(0x517) = CONST 
    0x170: JUMP v16d(0x517)

    Begin block 0x517
    prev=[0x145], succ=[0x171]
    =================================
    0x518: v518(0xb) = CONST 
    0x51a: v51a(0x20) = CONST 
    0x51c: MSTORE v51a(0x20), v518(0xb)
    0x51e: v51e(0x0) = CONST 
    0x520: MSTORE v51e(0x0), v163
    0x521: v521(0x40) = CONST 
    0x523: v523(0x0) = CONST 
    0x525: v525 = SHA3 v523(0x0), v521(0x40)
    0x526: v526(0x0) = CONST 
    0x52c: v52c = SLOAD v525
    0x52e: JUMP v146(0x171)

    Begin block 0x171
    prev=[0x517], succ=[]
    =================================
    0x172: v172(0x40) = CONST 
    0x174: v174 = MLOAD v172(0x40)
    0x178: MSTORE v174, v52c
    0x179: v179(0x20) = CONST 
    0x17b: v17b = ADD v179(0x20), v174
    0x17f: v17f(0x40) = CONST 
    0x181: v181 = MLOAD v17f(0x40)
    0x184: v184 = SUB v17b, v181
    0x186: RETURN v181, v184

}

function setRate(uint256)() public {
    Begin block 0x187
    prev=[], succ=[0x18e, 0x192]
    =================================
    0x188: v188 = CALLVALUE 
    0x189: v189 = ISZERO v188
    0x18a: v18a(0x192) = CONST 
    0x18d: JUMPI v18a(0x192), v189

    Begin block 0x18e
    prev=[0x187], succ=[]
    =================================
    0x18e: v18e(0x0) = CONST 
    0x191: REVERT v18e(0x0), v18e(0x0)

    Begin block 0x192
    prev=[0x187], succ=[0x52f]
    =================================
    0x193: v193(0x1a8) = CONST 
    0x196: v196(0x4) = CONST 
    0x19a: v19a = CALLDATALOAD v196(0x4)
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e(0x24) = ADD v19c(0x20), v196(0x4)
    0x1a4: v1a4(0x52f) = CONST 
    0x1a7: JUMP v1a4(0x52f)

    Begin block 0x52f
    prev=[0x192], succ=[0x586, 0x58a]
    =================================
    0x530: v530(0x0) = CONST 
    0x534: v534 = SLOAD v530(0x0)
    0x536: v536(0x100) = CONST 
    0x539: v539(0x1) = EXP v536(0x100), v530(0x0)
    0x53b: v53b = DIV v534, v539(0x1)
    0x53c: v53c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x551: v551 = AND v53c(0xffffffffffffffffffffffffffffffffffffffff), v53b
    0x552: v552(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x567: v567 = AND v552(0xffffffffffffffffffffffffffffffffffffffff), v551
    0x568: v568 = CALLER 
    0x569: v569(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x57e: v57e = AND v569(0xffffffffffffffffffffffffffffffffffffffff), v568
    0x57f: v57f = EQ v57e, v567
    0x580: v580 = ISZERO v57f
    0x581: v581 = ISZERO v580
    0x582: v582(0x58a) = CONST 
    0x585: JUMPI v582(0x58a), v581

    Begin block 0x586
    prev=[0x52f], succ=[]
    =================================
    0x586: v586(0x0) = CONST 
    0x589: REVERT v586(0x0), v586(0x0)

    Begin block 0x58a
    prev=[0x52f], succ=[0x5a2, 0x5a6]
    =================================
    0x58b: v58b(0x7) = CONST 
    0x58d: v58d(0x0) = CONST 
    0x590: v590 = SLOAD v58b(0x7)
    0x592: v592(0x100) = CONST 
    0x595: v595(0x1) = EXP v592(0x100), v58d(0x0)
    0x597: v597 = DIV v590, v595(0x1)
    0x598: v598(0xff) = CONST 
    0x59a: v59a = AND v598(0xff), v597
    0x59b: v59b = ISZERO v59a
    0x59c: v59c = ISZERO v59b
    0x59d: v59d = ISZERO v59c
    0x59e: v59e(0x5a6) = CONST 
    0x5a1: JUMPI v59e(0x5a6), v59d

    Begin block 0x5a2
    prev=[0x58a], succ=[]
    =================================
    0x5a2: v5a2(0x0) = CONST 
    0x5a5: REVERT v5a2(0x0), v5a2(0x0)

    Begin block 0x5a6
    prev=[0x58a], succ=[0x5b1, 0x5b5]
    =================================
    0x5a7: v5a7(0x0) = CONST 
    0x5aa: v5aa = GT v19a, v5a7(0x0)
    0x5ab: v5ab = ISZERO v5aa
    0x5ac: v5ac = ISZERO v5ab
    0x5ad: v5ad(0x5b5) = CONST 
    0x5b0: JUMPI v5ad(0x5b5), v5ac

    Begin block 0x5b1
    prev=[0x5a6], succ=[]
    =================================
    0x5b1: v5b1(0x0) = CONST 
    0x5b4: REVERT v5b1(0x0), v5b1(0x0)

    Begin block 0x5b5
    prev=[0x5a6], succ=[0x1a8]
    =================================
    0x5b6: v5b6(0x4ac9052a820bf4f8c02d7588587cae835573b5b99ea7ad4ca002f17f319f7186) = CONST 
    0x5d7: v5d7(0x5) = CONST 
    0x5d9: v5d9 = SLOAD v5d7(0x5)
    0x5db: v5db(0x40) = CONST 
    0x5dd: v5dd = MLOAD v5db(0x40)
    0x5e1: MSTORE v5dd, v5d9
    0x5e2: v5e2(0x20) = CONST 
    0x5e4: v5e4 = ADD v5e2(0x20), v5dd
    0x5e7: MSTORE v5e4, v19a
    0x5e8: v5e8(0x20) = CONST 
    0x5ea: v5ea = ADD v5e8(0x20), v5e4
    0x5ef: v5ef(0x40) = CONST 
    0x5f1: v5f1 = MLOAD v5ef(0x40)
    0x5f4: v5f4 = SUB v5ea, v5f1
    0x5f6: LOG1 v5f1, v5f4, v5b6(0x4ac9052a820bf4f8c02d7588587cae835573b5b99ea7ad4ca002f17f319f7186)
    0x5f8: v5f8(0x5) = CONST 
    0x5fc: SSTORE v5f8(0x5), v19a
    0x5ff: JUMP v193(0x1a8)

    Begin block 0x1a8
    prev=[0x5b5], succ=[]
    =================================
    0x1a9: STOP 

}

function TokenPerETH()() public {
    Begin block 0x1aa
    prev=[], succ=[0x1b1, 0x1b5]
    =================================
    0x1ab: v1ab = CALLVALUE 
    0x1ac: v1ac = ISZERO v1ab
    0x1ad: v1ad(0x1b5) = CONST 
    0x1b0: JUMPI v1ad(0x1b5), v1ac

    Begin block 0x1b1
    prev=[0x1aa], succ=[]
    =================================
    0x1b1: v1b1(0x0) = CONST 
    0x1b4: REVERT v1b1(0x0), v1b1(0x0)

    Begin block 0x1b5
    prev=[0x1aa], succ=[0x600]
    =================================
    0x1b6: v1b6(0x1bd) = CONST 
    0x1b9: v1b9(0x600) = CONST 
    0x1bc: JUMP v1b9(0x600)

    Begin block 0x600
    prev=[0x1b5], succ=[0x1bd]
    =================================
    0x601: v601(0x5) = CONST 
    0x603: v603 = SLOAD v601(0x5)
    0x605: JUMP v1b6(0x1bd)

    Begin block 0x1bd
    prev=[0x600], succ=[]
    =================================
    0x1be: v1be(0x40) = CONST 
    0x1c0: v1c0 = MLOAD v1be(0x40)
    0x1c4: MSTORE v1c0, v603
    0x1c5: v1c5(0x20) = CONST 
    0x1c7: v1c7 = ADD v1c5(0x20), v1c0
    0x1cb: v1cb(0x40) = CONST 
    0x1cd: v1cd = MLOAD v1cb(0x40)
    0x1d0: v1d0 = SUB v1c7, v1cd
    0x1d2: RETURN v1cd, v1d0

}

function weiRaised()() public {
    Begin block 0x1d3
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1d4: v1d4 = CALLVALUE 
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1d3], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1d3], succ=[0x606]
    =================================
    0x1df: v1df(0x1e6) = CONST 
    0x1e2: v1e2(0x606) = CONST 
    0x1e5: JUMP v1e2(0x606)

    Begin block 0x606
    prev=[0x1de], succ=[0x1e6]
    =================================
    0x607: v607(0x9) = CONST 
    0x609: v609 = SLOAD v607(0x9)
    0x60b: JUMP v1df(0x1e6)

    Begin block 0x1e6
    prev=[0x606], succ=[]
    =================================
    0x1e7: v1e7(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e7(0x40)
    0x1ed: MSTORE v1e9, v609
    0x1ee: v1ee(0x20) = CONST 
    0x1f0: v1f0 = ADD v1ee(0x20), v1e9
    0x1f4: v1f4(0x40) = CONST 
    0x1f6: v1f6 = MLOAD v1f4(0x40)
    0x1f9: v1f9 = SUB v1f0, v1f6
    0x1fb: RETURN v1f6, v1f9

}

function MAX_GOAL_EBC()() public {
    Begin block 0x1fc
    prev=[], succ=[0x203, 0x207]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1fe: v1fe = ISZERO v1fd
    0x1ff: v1ff(0x207) = CONST 
    0x202: JUMPI v1ff(0x207), v1fe

    Begin block 0x203
    prev=[0x1fc], succ=[]
    =================================
    0x203: v203(0x0) = CONST 
    0x206: REVERT v203(0x0), v203(0x0)

    Begin block 0x207
    prev=[0x1fc], succ=[0x60c]
    =================================
    0x208: v208(0x20f) = CONST 
    0x20b: v20b(0x60c) = CONST 
    0x20e: JUMP v20b(0x60c)

    Begin block 0x60c
    prev=[0x207], succ=[0x20f]
    =================================
    0x60d: v60d(0x6) = CONST 
    0x60f: v60f = SLOAD v60d(0x6)
    0x611: JUMP v208(0x20f)

    Begin block 0x20f
    prev=[0x60c], succ=[]
    =================================
    0x210: v210(0x40) = CONST 
    0x212: v212 = MLOAD v210(0x40)
    0x216: MSTORE v212, v60f
    0x217: v217(0x20) = CONST 
    0x219: v219 = ADD v217(0x20), v212
    0x21d: v21d(0x40) = CONST 
    0x21f: v21f = MLOAD v21d(0x40)
    0x222: v222 = SUB v219, v21f
    0x224: RETURN v21f, v222

}

function kill()() public {
    Begin block 0x225
    prev=[], succ=[0x22c, 0x230]
    =================================
    0x226: v226 = CALLVALUE 
    0x227: v227 = ISZERO v226
    0x228: v228(0x230) = CONST 
    0x22b: JUMPI v228(0x230), v227

    Begin block 0x22c
    prev=[0x225], succ=[]
    =================================
    0x22c: v22c(0x0) = CONST 
    0x22f: REVERT v22c(0x0), v22c(0x0)

    Begin block 0x230
    prev=[0x225], succ=[0x612]
    =================================
    0x231: v231(0x238) = CONST 
    0x234: v234(0x612) = CONST 
    0x237: JUMP v234(0x612)

    Begin block 0x612
    prev=[0x230], succ=[0x669, 0x66d]
    =================================
    0x613: v613(0x0) = CONST 
    0x617: v617 = SLOAD v613(0x0)
    0x619: v619(0x100) = CONST 
    0x61c: v61c(0x1) = EXP v619(0x100), v613(0x0)
    0x61e: v61e = DIV v617, v61c(0x1)
    0x61f: v61f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x634: v634 = AND v61f(0xffffffffffffffffffffffffffffffffffffffff), v61e
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64a: v64a = AND v635(0xffffffffffffffffffffffffffffffffffffffff), v634
    0x64b: v64b = CALLER 
    0x64c: v64c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x661: v661 = AND v64c(0xffffffffffffffffffffffffffffffffffffffff), v64b
    0x662: v662 = EQ v661, v64a
    0x663: v663 = ISZERO v662
    0x664: v664 = ISZERO v663
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x612], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x612], succ=[]
    =================================
    0x66e: v66e(0x0) = CONST 
    0x672: v672 = SLOAD v66e(0x0)
    0x674: v674(0x100) = CONST 
    0x677: v677(0x1) = EXP v674(0x100), v66e(0x0)
    0x679: v679 = DIV v672, v677(0x1)
    0x67a: v67a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68f: v68f = AND v67a(0xffffffffffffffffffffffffffffffffffffffff), v679
    0x690: v690(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a5: v6a5 = AND v690(0xffffffffffffffffffffffffffffffffffffffff), v68f
    0x6a6: SELFDESTRUCT v6a5

}

function finalize(address)() public {
    Begin block 0x23a
    prev=[], succ=[0x241, 0x245]
    =================================
    0x23b: v23b = CALLVALUE 
    0x23c: v23c = ISZERO v23b
    0x23d: v23d(0x245) = CONST 
    0x240: JUMPI v23d(0x245), v23c

    Begin block 0x241
    prev=[0x23a], succ=[]
    =================================
    0x241: v241(0x0) = CONST 
    0x244: REVERT v241(0x0), v241(0x0)

    Begin block 0x245
    prev=[0x23a], succ=[0x271]
    =================================
    0x246: v246(0x271) = CONST 
    0x249: v249(0x4) = CONST 
    0x24d: v24d = CALLDATALOAD v249(0x4)
    0x24e: v24e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x263: v263 = AND v24e(0xffffffffffffffffffffffffffffffffffffffff), v24d
    0x265: v265(0x20) = CONST 
    0x267: v267(0x24) = ADD v265(0x20), v249(0x4)
    0x26d: v26d(0x6a7) = CONST 
    0x270: CALLPRIVATE v26d(0x6a7), v263, v246(0x271)

    Begin block 0x271
    prev=[0x245], succ=[]
    =================================
    0x272: STOP 

}

function tokensSold()() public {
    Begin block 0x273
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x274: v274 = CALLVALUE 
    0x275: v275 = ISZERO v274
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x273], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x273], succ=[0x81c]
    =================================
    0x27f: v27f(0x286) = CONST 
    0x282: v282(0x81c) = CONST 
    0x285: JUMP v282(0x81c)

    Begin block 0x81c
    prev=[0x27e], succ=[0x286]
    =================================
    0x81d: v81d(0x8) = CONST 
    0x81f: v81f = SLOAD v81d(0x8)
    0x821: JUMP v27f(0x286)

    Begin block 0x286
    prev=[0x81c], succ=[]
    =================================
    0x287: v287(0x40) = CONST 
    0x289: v289 = MLOAD v287(0x40)
    0x28d: MSTORE v289, v81f
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v289
    0x294: v294(0x40) = CONST 
    0x296: v296 = MLOAD v294(0x40)
    0x299: v299 = SUB v290, v296
    0x29b: RETURN v296, v299

}

function setEndsAt(uint256)() public {
    Begin block 0x29c
    prev=[], succ=[0x2a3, 0x2a7]
    =================================
    0x29d: v29d = CALLVALUE 
    0x29e: v29e = ISZERO v29d
    0x29f: v29f(0x2a7) = CONST 
    0x2a2: JUMPI v29f(0x2a7), v29e

    Begin block 0x2a3
    prev=[0x29c], succ=[]
    =================================
    0x2a3: v2a3(0x0) = CONST 
    0x2a6: REVERT v2a3(0x0), v2a3(0x0)

    Begin block 0x2a7
    prev=[0x29c], succ=[0x822]
    =================================
    0x2a8: v2a8(0x2bd) = CONST 
    0x2ab: v2ab(0x4) = CONST 
    0x2af: v2af = CALLDATALOAD v2ab(0x4)
    0x2b1: v2b1(0x20) = CONST 
    0x2b3: v2b3(0x24) = ADD v2b1(0x20), v2ab(0x4)
    0x2b9: v2b9(0x822) = CONST 
    0x2bc: JUMP v2b9(0x822)

    Begin block 0x822
    prev=[0x2a7], succ=[0x879, 0x87d]
    =================================
    0x823: v823(0x0) = CONST 
    0x827: v827 = SLOAD v823(0x0)
    0x829: v829(0x100) = CONST 
    0x82c: v82c(0x1) = EXP v829(0x100), v823(0x0)
    0x82e: v82e = DIV v827, v82c(0x1)
    0x82f: v82f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x844: v844 = AND v82f(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x845: v845(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85a: v85a = AND v845(0xffffffffffffffffffffffffffffffffffffffff), v844
    0x85b: v85b = CALLER 
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x872: v872 = EQ v871, v85a
    0x873: v873 = ISZERO v872
    0x874: v874 = ISZERO v873
    0x875: v875(0x87d) = CONST 
    0x878: JUMPI v875(0x87d), v874

    Begin block 0x879
    prev=[0x822], succ=[]
    =================================
    0x879: v879(0x0) = CONST 
    0x87c: REVERT v879(0x0), v879(0x0)

    Begin block 0x87d
    prev=[0x822], succ=[0x895, 0x899]
    =================================
    0x87e: v87e(0x7) = CONST 
    0x880: v880(0x0) = CONST 
    0x883: v883 = SLOAD v87e(0x7)
    0x885: v885(0x100) = CONST 
    0x888: v888(0x1) = EXP v885(0x100), v880(0x0)
    0x88a: v88a = DIV v883, v888(0x1)
    0x88b: v88b(0xff) = CONST 
    0x88d: v88d = AND v88b(0xff), v88a
    0x88e: v88e = ISZERO v88d
    0x88f: v88f = ISZERO v88e
    0x890: v890 = ISZERO v88f
    0x891: v891(0x899) = CONST 
    0x894: JUMPI v891(0x899), v890

    Begin block 0x895
    prev=[0x87d], succ=[]
    =================================
    0x895: v895(0x0) = CONST 
    0x898: REVERT v895(0x0), v895(0x0)

    Begin block 0x899
    prev=[0x87d], succ=[0x8a4, 0x8a8]
    =================================
    0x89a: v89a = TIMESTAMP 
    0x89c: v89c = LT v2af, v89a
    0x89d: v89d = ISZERO v89c
    0x89e: v89e = ISZERO v89d
    0x89f: v89f = ISZERO v89e
    0x8a0: v8a0(0x8a8) = CONST 
    0x8a3: JUMPI v8a0(0x8a8), v89f

    Begin block 0x8a4
    prev=[0x899], succ=[]
    =================================
    0x8a4: v8a4(0x0) = CONST 
    0x8a7: REVERT v8a4(0x0), v8a4(0x0)

    Begin block 0x8a8
    prev=[0x899], succ=[0x2bd]
    =================================
    0x8aa: v8aa(0x4) = CONST 
    0x8ae: SSTORE v8aa(0x4), v2af
    0x8b0: v8b0(0xd34bb772c4ae9baa99db852f622773b31c7827e8ee818449fef20d30980bd310) = CONST 
    0x8d1: v8d1(0x4) = CONST 
    0x8d3: v8d3 = SLOAD v8d1(0x4)
    0x8d4: v8d4(0x40) = CONST 
    0x8d6: v8d6 = MLOAD v8d4(0x40)
    0x8da: MSTORE v8d6, v8d3
    0x8db: v8db(0x20) = CONST 
    0x8dd: v8dd = ADD v8db(0x20), v8d6
    0x8e1: v8e1(0x40) = CONST 
    0x8e3: v8e3 = MLOAD v8e1(0x40)
    0x8e6: v8e6 = SUB v8dd, v8e3
    0x8e8: LOG1 v8e3, v8e6, v8b0(0xd34bb772c4ae9baa99db852f622773b31c7827e8ee818449fef20d30980bd310)
    0x8ea: JUMP v2a8(0x2bd)

    Begin block 0x2bd
    prev=[0x8a8], succ=[]
    =================================
    0x2be: STOP 

}

function owner()() public {
    Begin block 0x2bf
    prev=[], succ=[0x2c6, 0x2ca]
    =================================
    0x2c0: v2c0 = CALLVALUE 
    0x2c1: v2c1 = ISZERO v2c0
    0x2c2: v2c2(0x2ca) = CONST 
    0x2c5: JUMPI v2c2(0x2ca), v2c1

    Begin block 0x2c6
    prev=[0x2bf], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2ca
    prev=[0x2bf], succ=[0x8eb]
    =================================
    0x2cb: v2cb(0x2d2) = CONST 
    0x2ce: v2ce(0x8eb) = CONST 
    0x2d1: JUMP v2ce(0x8eb)

    Begin block 0x8eb
    prev=[0x2ca], succ=[0x2d2]
    =================================
    0x8ec: v8ec(0x0) = CONST 
    0x8f0: v8f0 = SLOAD v8ec(0x0)
    0x8f2: v8f2(0x100) = CONST 
    0x8f5: v8f5(0x1) = EXP v8f2(0x100), v8ec(0x0)
    0x8f7: v8f7 = DIV v8f0, v8f5(0x1)
    0x8f8: v8f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90d: v90d = AND v8f8(0xffffffffffffffffffffffffffffffffffffffff), v8f7
    0x90f: JUMP v2cb(0x2d2)

    Begin block 0x2d2
    prev=[0x8eb], succ=[]
    =================================
    0x2d3: v2d3(0x40) = CONST 
    0x2d5: v2d5 = MLOAD v2d3(0x40)
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ed: v2ed = AND v2d8(0xffffffffffffffffffffffffffffffffffffffff), v90d
    0x2ee: v2ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x303: v303 = AND v2ee(0xffffffffffffffffffffffffffffffffffffffff), v2ed
    0x305: MSTORE v2d5, v303
    0x306: v306(0x20) = CONST 
    0x308: v308 = ADD v306(0x20), v2d5
    0x30c: v30c(0x40) = CONST 
    0x30e: v30e = MLOAD v30c(0x40)
    0x311: v311 = SUB v308, v30e
    0x313: RETURN v30e, v311

}

function tokenAmountOf(address)() public {
    Begin block 0x314
    prev=[], succ=[0x31b, 0x31f]
    =================================
    0x315: v315 = CALLVALUE 
    0x316: v316 = ISZERO v315
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x314], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x314], succ=[0x910]
    =================================
    0x320: v320(0x34b) = CONST 
    0x323: v323(0x4) = CONST 
    0x327: v327 = CALLDATALOAD v323(0x4)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33d: v33d = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v327
    0x33f: v33f(0x20) = CONST 
    0x341: v341(0x24) = ADD v33f(0x20), v323(0x4)
    0x347: v347(0x910) = CONST 
    0x34a: JUMP v347(0x910)

    Begin block 0x910
    prev=[0x31f], succ=[0x34b]
    =================================
    0x911: v911(0xc) = CONST 
    0x913: v913(0x20) = CONST 
    0x915: MSTORE v913(0x20), v911(0xc)
    0x917: v917(0x0) = CONST 
    0x919: MSTORE v917(0x0), v33d
    0x91a: v91a(0x40) = CONST 
    0x91c: v91c(0x0) = CONST 
    0x91e: v91e = SHA3 v91c(0x0), v91a(0x40)
    0x91f: v91f(0x0) = CONST 
    0x925: v925 = SLOAD v91e
    0x927: JUMP v320(0x34b)

    Begin block 0x34b
    prev=[0x910], succ=[]
    =================================
    0x34c: v34c(0x40) = CONST 
    0x34e: v34e = MLOAD v34c(0x40)
    0x352: MSTORE v34e, v925
    0x353: v353(0x20) = CONST 
    0x355: v355 = ADD v353(0x20), v34e
    0x359: v359(0x40) = CONST 
    0x35b: v35b = MLOAD v359(0x40)
    0x35e: v35e = SUB v355, v35b
    0x360: RETURN v35b, v35e

}

function buy()() public {
    Begin block 0x361
    prev=[], succ=[0x369]
    =================================
    0x362: v362(0x369) = CONST 
    0x365: v365(0x506) = CONST 
    0x368: CALLPRIVATE v365(0x506), v362(0x369)

    Begin block 0x369
    prev=[0x361], succ=[]
    =================================
    0x36a: STOP 

}

function startsAt()() public {
    Begin block 0x36b
    prev=[], succ=[0x372, 0x376]
    =================================
    0x36c: v36c = CALLVALUE 
    0x36d: v36d = ISZERO v36c
    0x36e: v36e(0x376) = CONST 
    0x371: JUMPI v36e(0x376), v36d

    Begin block 0x372
    prev=[0x36b], succ=[]
    =================================
    0x372: v372(0x0) = CONST 
    0x375: REVERT v372(0x0), v372(0x0)

    Begin block 0x376
    prev=[0x36b], succ=[0x928]
    =================================
    0x377: v377(0x37e) = CONST 
    0x37a: v37a(0x928) = CONST 
    0x37d: JUMP v37a(0x928)

    Begin block 0x928
    prev=[0x376], succ=[0x37e]
    =================================
    0x929: v929(0x3) = CONST 
    0x92b: v92b = SLOAD v929(0x3)
    0x92d: JUMP v377(0x37e)

    Begin block 0x37e
    prev=[0x928], succ=[]
    =================================
    0x37f: v37f(0x40) = CONST 
    0x381: v381 = MLOAD v37f(0x40)
    0x385: MSTORE v381, v92b
    0x386: v386(0x20) = CONST 
    0x388: v388 = ADD v386(0x20), v381
    0x38c: v38c(0x40) = CONST 
    0x38e: v38e = MLOAD v38c(0x40)
    0x391: v391 = SUB v388, v38e
    0x393: RETURN v38e, v391

}

function finalized()() public {
    Begin block 0x394
    prev=[], succ=[0x39b, 0x39f]
    =================================
    0x395: v395 = CALLVALUE 
    0x396: v396 = ISZERO v395
    0x397: v397(0x39f) = CONST 
    0x39a: JUMPI v397(0x39f), v396

    Begin block 0x39b
    prev=[0x394], succ=[]
    =================================
    0x39b: v39b(0x0) = CONST 
    0x39e: REVERT v39b(0x0), v39b(0x0)

    Begin block 0x39f
    prev=[0x394], succ=[0x92e]
    =================================
    0x3a0: v3a0(0x3a7) = CONST 
    0x3a3: v3a3(0x92e) = CONST 
    0x3a6: JUMP v3a3(0x92e)

    Begin block 0x92e
    prev=[0x39f], succ=[0x3a7]
    =================================
    0x92f: v92f(0x7) = CONST 
    0x931: v931(0x0) = CONST 
    0x934: v934 = SLOAD v92f(0x7)
    0x936: v936(0x100) = CONST 
    0x939: v939(0x1) = EXP v936(0x100), v931(0x0)
    0x93b: v93b = DIV v934, v939(0x1)
    0x93c: v93c(0xff) = CONST 
    0x93e: v93e = AND v93c(0xff), v93b
    0x940: JUMP v3a0(0x3a7)

    Begin block 0x3a7
    prev=[0x92e], succ=[]
    =================================
    0x3a8: v3a8(0x40) = CONST 
    0x3aa: v3aa = MLOAD v3a8(0x40)
    0x3ad: v3ad = ISZERO v93e
    0x3ae: v3ae = ISZERO v3ad
    0x3af: v3af = ISZERO v3ae
    0x3b0: v3b0 = ISZERO v3af
    0x3b2: MSTORE v3aa, v3b0
    0x3b3: v3b3(0x20) = CONST 
    0x3b5: v3b5 = ADD v3b3(0x20), v3aa
    0x3b9: v3b9(0x40) = CONST 
    0x3bb: v3bb = MLOAD v3b9(0x40)
    0x3be: v3be = SUB v3b5, v3bb
    0x3c0: RETURN v3bb, v3be

}

function state()() public {
    Begin block 0x3c1
    prev=[], succ=[0x3c8, 0x3cc]
    =================================
    0x3c2: v3c2 = CALLVALUE 
    0x3c3: v3c3 = ISZERO v3c2
    0x3c4: v3c4(0x3cc) = CONST 
    0x3c7: JUMPI v3c4(0x3cc), v3c3

    Begin block 0x3c8
    prev=[0x3c1], succ=[]
    =================================
    0x3c8: v3c8(0x0) = CONST 
    0x3cb: REVERT v3c8(0x0), v3c8(0x0)

    Begin block 0x3cc
    prev=[0x3c1], succ=[0x3d4]
    =================================
    0x3cd: v3cd(0x3d4) = CONST 
    0x3d0: v3d0(0x941) = CONST 
    0x3d3: v3d3_0, v3d3_1 = CALLPRIVATE v3d0(0x941), v3cd(0x3d4)

    Begin block 0x3d4
    prev=[0x3cc], succ=[0x3f9]
    =================================
    0x3d5: v3d5(0x40) = CONST 
    0x3d7: v3d7 = MLOAD v3d5(0x40)
    0x3da: v3da(0x20) = CONST 
    0x3dc: v3dc = ADD v3da(0x20), v3d7
    0x3df: v3df = SUB v3dc, v3d7
    0x3e1: MSTORE v3d7, v3df
    0x3e5: v3e5 = MLOAD v3d3_0
    0x3e7: MSTORE v3dc, v3e5
    0x3e8: v3e8(0x20) = CONST 
    0x3ea: v3ea = ADD v3e8(0x20), v3dc
    0x3ee: v3ee = MLOAD v3d3_0
    0x3f0: v3f0(0x20) = CONST 
    0x3f2: v3f2 = ADD v3f0(0x20), v3d3_0
    0x3f7: v3f7(0x0) = CONST 
    0x1b34: v1b34(0x3f9) = CONST 
    0x1b54: JUMP v1b34(0x3f9)

    Begin block 0x3f9
    prev=[0x3d4, 0x402], succ=[0x402, 0x414]
    =================================
    0x3f9_0x0: v3f9_0 = PHI v3f7(0x0), v40d
    0x3fc: v3fc = LT v3f9_0, v3ee
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe(0x414) = CONST 
    0x401: JUMPI v3fe(0x414), v3fd

    Begin block 0x402
    prev=[0x3f9], succ=[0x3f9]
    =================================
    0x402_0x0: v402_0 = PHI v3f7(0x0), v40d
    0x404: v404 = ADD v3f2, v402_0
    0x405: v405 = MLOAD v404
    0x408: v408 = ADD v3ea, v402_0
    0x409: MSTORE v408, v405
    0x40a: v40a(0x20) = CONST 
    0x40d: v40d = ADD v402_0, v40a(0x20)
    0x410: v410(0x3f9) = CONST 
    0x413: JUMP v410(0x3f9)

    Begin block 0x414
    prev=[0x3f9], succ=[0x428, 0x441]
    =================================
    0x41d: v41d = ADD v3ee, v3ea
    0x41f: v41f(0x1f) = CONST 
    0x421: v421 = AND v41f(0x1f), v3ee
    0x423: v423 = ISZERO v421
    0x424: v424(0x441) = CONST 
    0x427: JUMPI v424(0x441), v423

    Begin block 0x428
    prev=[0x414], succ=[0x441]
    =================================
    0x42a: v42a = SUB v41d, v421
    0x42c: v42c = MLOAD v42a
    0x42d: v42d(0x1) = CONST 
    0x430: v430(0x20) = CONST 
    0x432: v432 = SUB v430(0x20), v421
    0x433: v433(0x100) = CONST 
    0x436: v436 = EXP v433(0x100), v432
    0x437: v437 = SUB v436, v42d(0x1)
    0x438: v438 = NOT v437
    0x439: v439 = AND v438, v42c
    0x43b: MSTORE v42a, v439
    0x43c: v43c(0x20) = CONST 
    0x43e: v43e = ADD v43c(0x20), v42a
    0x2534: v2534(0x441) = CONST 
    0x2554: JUMP v2534(0x441)

    Begin block 0x441
    prev=[0x414, 0x428], succ=[]
    =================================
    0x441_0x1: v441_1 = PHI v41d, v43e
    0x447: v447(0x40) = CONST 
    0x449: v449 = MLOAD v447(0x40)
    0x44c: v44c = SUB v441_1, v449
    0x44e: RETURN v449, v44c

}

function investorCount()() public {
    Begin block 0x44f
    prev=[], succ=[0x456, 0x45a]
    =================================
    0x450: v450 = CALLVALUE 
    0x451: v451 = ISZERO v450
    0x452: v452(0x45a) = CONST 
    0x455: JUMPI v452(0x45a), v451

    Begin block 0x456
    prev=[0x44f], succ=[]
    =================================
    0x456: v456(0x0) = CONST 
    0x459: REVERT v456(0x0), v456(0x0)

    Begin block 0x45a
    prev=[0x44f], succ=[0x9df]
    =================================
    0x45b: v45b(0x462) = CONST 
    0x45e: v45e(0x9df) = CONST 
    0x461: JUMP v45e(0x9df)

    Begin block 0x9df
    prev=[0x45a], succ=[0x462]
    =================================
    0x9e0: v9e0(0xa) = CONST 
    0x9e2: v9e2 = SLOAD v9e0(0xa)
    0x9e4: JUMP v45b(0x462)

    Begin block 0x462
    prev=[0x9df], succ=[]
    =================================
    0x463: v463(0x40) = CONST 
    0x465: v465 = MLOAD v463(0x40)
    0x469: MSTORE v465, v9e2
    0x46a: v46a(0x20) = CONST 
    0x46c: v46c = ADD v46a(0x20), v465
    0x470: v470(0x40) = CONST 
    0x472: v472 = MLOAD v470(0x40)
    0x475: v475 = SUB v46c, v472
    0x477: RETURN v472, v475

}

function transferOwnership(address)() public {
    Begin block 0x478
    prev=[], succ=[0x47f, 0x483]
    =================================
    0x479: v479 = CALLVALUE 
    0x47a: v47a = ISZERO v479
    0x47b: v47b(0x483) = CONST 
    0x47e: JUMPI v47b(0x483), v47a

    Begin block 0x47f
    prev=[0x478], succ=[]
    =================================
    0x47f: v47f(0x0) = CONST 
    0x482: REVERT v47f(0x0), v47f(0x0)

    Begin block 0x483
    prev=[0x478], succ=[0x9e5]
    =================================
    0x484: v484(0x4af) = CONST 
    0x487: v487(0x4) = CONST 
    0x48b: v48b = CALLDATALOAD v487(0x4)
    0x48c: v48c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a1: v4a1 = AND v48c(0xffffffffffffffffffffffffffffffffffffffff), v48b
    0x4a3: v4a3(0x20) = CONST 
    0x4a5: v4a5(0x24) = ADD v4a3(0x20), v487(0x4)
    0x4ab: v4ab(0x9e5) = CONST 
    0x4ae: JUMP v4ab(0x9e5)

    Begin block 0x9e5
    prev=[0x483], succ=[0xa3c, 0xa40]
    =================================
    0x9e6: v9e6(0x0) = CONST 
    0x9ea: v9ea = SLOAD v9e6(0x0)
    0x9ec: v9ec(0x100) = CONST 
    0x9ef: v9ef(0x1) = EXP v9ec(0x100), v9e6(0x0)
    0x9f1: v9f1 = DIV v9ea, v9ef(0x1)
    0x9f2: v9f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa07: va07 = AND v9f2(0xffffffffffffffffffffffffffffffffffffffff), v9f1
    0xa08: va08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1d: va1d = AND va08(0xffffffffffffffffffffffffffffffffffffffff), va07
    0xa1e: va1e = CALLER 
    0xa1f: va1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa34: va34 = AND va1f(0xffffffffffffffffffffffffffffffffffffffff), va1e
    0xa35: va35 = EQ va34, va1d
    0xa36: va36 = ISZERO va35
    0xa37: va37 = ISZERO va36
    0xa38: va38(0xa40) = CONST 
    0xa3b: JUMPI va38(0xa40), va37

    Begin block 0xa3c
    prev=[0x9e5], succ=[]
    =================================
    0xa3c: va3c(0x0) = CONST 
    0xa3f: REVERT va3c(0x0), va3c(0x0)

    Begin block 0xa40
    prev=[0x9e5], succ=[0x4af]
    =================================
    0xa42: va42(0x0) = CONST 
    0xa45: va45(0x100) = CONST 
    0xa48: va48(0x1) = EXP va45(0x100), va42(0x0)
    0xa4a: va4a = SLOAD va42(0x0)
    0xa4c: va4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa61: va61(0xffffffffffffffffffffffffffffffffffffffff) = MUL va4c(0xffffffffffffffffffffffffffffffffffffffff), va48(0x1)
    0xa62: va62(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va61(0xffffffffffffffffffffffffffffffffffffffff)
    0xa63: va63 = AND va62(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va4a
    0xa66: va66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7b: va7b = AND va66(0xffffffffffffffffffffffffffffffffffffffff), v4a1
    0xa7c: va7c = MUL va7b, va48(0x1)
    0xa7d: va7d = OR va7c, va63
    0xa7f: SSTORE va42(0x0), va7d
    0xa82: JUMP v484(0x4af)

    Begin block 0x4af
    prev=[0xa40], succ=[]
    =================================
    0x4b0: STOP 

}

function token()() public {
    Begin block 0x4b1
    prev=[], succ=[0x4b8, 0x4bc]
    =================================
    0x4b2: v4b2 = CALLVALUE 
    0x4b3: v4b3 = ISZERO v4b2
    0x4b4: v4b4(0x4bc) = CONST 
    0x4b7: JUMPI v4b4(0x4bc), v4b3

    Begin block 0x4b8
    prev=[0x4b1], succ=[]
    =================================
    0x4b8: v4b8(0x0) = CONST 
    0x4bb: REVERT v4b8(0x0), v4b8(0x0)

    Begin block 0x4bc
    prev=[0x4b1], succ=[0xa83]
    =================================
    0x4bd: v4bd(0x4c4) = CONST 
    0x4c0: v4c0(0xa83) = CONST 
    0x4c3: JUMP v4c0(0xa83)

    Begin block 0xa83
    prev=[0x4bc], succ=[0x4c4]
    =================================
    0xa84: va84(0x1) = CONST 
    0xa86: va86(0x0) = CONST 
    0xa89: va89 = SLOAD va84(0x1)
    0xa8b: va8b(0x100) = CONST 
    0xa8e: va8e(0x1) = EXP va8b(0x100), va86(0x0)
    0xa90: va90 = DIV va89, va8e(0x1)
    0xa91: va91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa6: vaa6 = AND va91(0xffffffffffffffffffffffffffffffffffffffff), va90
    0xaa8: JUMP v4bd(0x4c4)

    Begin block 0x4c4
    prev=[0xa83], succ=[]
    =================================
    0x4c5: v4c5(0x40) = CONST 
    0x4c7: v4c7 = MLOAD v4c5(0x40)
    0x4ca: v4ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4df: v4df = AND v4ca(0xffffffffffffffffffffffffffffffffffffffff), vaa6
    0x4e0: v4e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f5: v4f5 = AND v4e0(0xffffffffffffffffffffffffffffffffffffffff), v4df
    0x4f7: MSTORE v4c7, v4f5
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4c7
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fa, v500
    0x505: RETURN v500, v503

}

function 0x506(v506arg0) private {
    Begin block 0x506
    prev=[], succ=[0x50f]
    =================================
    0x507: v507(0x50f) = CONST 
    0x50a: v50a = CALLER 
    0x50b: v50b(0xaa9) = CONST 
    0x50e: CALLPRIVATE v50b(0xaa9), v50a, v507(0x50f)

    Begin block 0x50f
    prev=[0x506], succ=[]
    =================================
    0x510: RETURNPRIVATE v506arg0

}

function 0x6a7(v6a7arg0, v6a7arg1) private {
    Begin block 0x6a7
    prev=[], succ=[0x6fe, 0x702]
    =================================
    0x6a8: v6a8(0x0) = CONST 
    0x6ac: v6ac = SLOAD v6a8(0x0)
    0x6ae: v6ae(0x100) = CONST 
    0x6b1: v6b1(0x1) = EXP v6ae(0x100), v6a8(0x0)
    0x6b3: v6b3 = DIV v6ac, v6b1(0x1)
    0x6b4: v6b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c9: v6c9 = AND v6b4(0xffffffffffffffffffffffffffffffffffffffff), v6b3
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6df: v6df = AND v6ca(0xffffffffffffffffffffffffffffffffffffffff), v6c9
    0x6e0: v6e0 = CALLER 
    0x6e1: v6e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f6: v6f6 = AND v6e1(0xffffffffffffffffffffffffffffffffffffffff), v6e0
    0x6f7: v6f7 = EQ v6f6, v6df
    0x6f8: v6f8 = ISZERO v6f7
    0x6f9: v6f9 = ISZERO v6f8
    0x6fa: v6fa(0x702) = CONST 
    0x6fd: JUMPI v6fa(0x702), v6f9

    Begin block 0x6fe
    prev=[0x6a7], succ=[]
    =================================
    0x6fe: v6fe(0x0) = CONST 
    0x701: REVERT v6fe(0x0), v6fe(0x0)

    Begin block 0x702
    prev=[0x6a7], succ=[0x70e, 0x712]
    =================================
    0x703: v703 = TIMESTAMP 
    0x704: v704(0x4) = CONST 
    0x706: v706 = SLOAD v704(0x4)
    0x707: v707 = LT v706, v703
    0x708: v708 = ISZERO v707
    0x709: v709 = ISZERO v708
    0x70a: v70a(0x712) = CONST 
    0x70d: JUMPI v70a(0x712), v709

    Begin block 0x70e
    prev=[0x702], succ=[]
    =================================
    0x70e: v70e(0x0) = CONST 
    0x711: REVERT v70e(0x0), v70e(0x0)

    Begin block 0x712
    prev=[0x702], succ=[0x7ae, 0x7b2]
    =================================
    0x713: v713(0x1) = CONST 
    0x715: v715(0x7) = CONST 
    0x717: v717(0x0) = CONST 
    0x719: v719(0x100) = CONST 
    0x71c: v71c(0x1) = EXP v719(0x100), v717(0x0)
    0x71e: v71e = SLOAD v715(0x7)
    0x720: v720(0xff) = CONST 
    0x722: v722(0xff) = MUL v720(0xff), v71c(0x1)
    0x723: v723(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v722(0xff)
    0x724: v724 = AND v723(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v71e
    0x727: v727(0x0) = ISZERO v713(0x1)
    0x728: v728(0x1) = ISZERO v727(0x0)
    0x729: v729(0x1) = MUL v728(0x1), v71c(0x1)
    0x72a: v72a = OR v729(0x1), v724
    0x72c: SSTORE v715(0x7), v72a
    0x72e: v72e(0x1) = CONST 
    0x730: v730(0x0) = CONST 
    0x733: v733 = SLOAD v72e(0x1)
    0x735: v735(0x100) = CONST 
    0x738: v738(0x1) = EXP v735(0x100), v730(0x0)
    0x73a: v73a = DIV v733, v738(0x1)
    0x73b: v73b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x750: v750 = AND v73b(0xffffffffffffffffffffffffffffffffffffffff), v73a
    0x751: v751(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x766: v766 = AND v751(0xffffffffffffffffffffffffffffffffffffffff), v750
    0x767: v767(0x5f412d4f) = CONST 
    0x76c: v76c(0x40) = CONST 
    0x76e: v76e = MLOAD v76c(0x40)
    0x770: v770(0xffffffff) = CONST 
    0x775: v775(0x5f412d4f) = AND v770(0xffffffff), v767(0x5f412d4f)
    0x776: v776(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x794: v794(0x5f412d4f00000000000000000000000000000000000000000000000000000000) = MUL v776(0x100000000000000000000000000000000000000000000000000000000), v775(0x5f412d4f)
    0x796: MSTORE v76e, v794(0x5f412d4f00000000000000000000000000000000000000000000000000000000)
    0x797: v797(0x4) = CONST 
    0x799: v799 = ADD v797(0x4), v76e
    0x79a: v79a(0x0) = CONST 
    0x79c: v79c(0x40) = CONST 
    0x79e: v79e = MLOAD v79c(0x40)
    0x7a1: v7a1 = SUB v799, v79e
    0x7a3: v7a3(0x0) = CONST 
    0x7a7: v7a7 = EXTCODESIZE v766
    0x7a8: v7a8 = ISZERO v7a7
    0x7a9: v7a9 = ISZERO v7a8
    0x7aa: v7aa(0x7b2) = CONST 
    0x7ad: JUMPI v7aa(0x7b2), v7a9

    Begin block 0x7ae
    prev=[0x712], succ=[]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b1: REVERT v7ae(0x0), v7ae(0x0)

    Begin block 0x7b2
    prev=[0x712], succ=[0x7bb, 0x7bf]
    =================================
    0x7b3: v7b3 = GAS 
    0x7b4: v7b4 = CALL v7b3, v766, v7a3(0x0), v79e, v7a1, v79e, v79a(0x0)
    0x7b5: v7b5 = ISZERO v7b4
    0x7b6: v7b6 = ISZERO v7b5
    0x7b7: v7b7(0x7bf) = CONST 
    0x7ba: JUMPI v7b7(0x7bf), v7b6

    Begin block 0x7bb
    prev=[0x7b2], succ=[]
    =================================
    0x7bb: v7bb(0x0) = CONST 
    0x7be: REVERT v7bb(0x0), v7bb(0x0)

    Begin block 0x7bf
    prev=[0x7b2], succ=[0x815, 0x819]
    =================================
    0x7c4: v7c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d9: v7d9 = AND v7c4(0xffffffffffffffffffffffffffffffffffffffff), v6a7arg0
    0x7da: v7da(0x8fc) = CONST 
    0x7dd: v7dd = ADDRESS 
    0x7de: v7de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f3: v7f3 = AND v7de(0xffffffffffffffffffffffffffffffffffffffff), v7dd
    0x7f4: v7f4 = BALANCE v7f3
    0x7f7: v7f7 = ISZERO v7f4
    0x7f8: v7f8 = MUL v7f7, v7da(0x8fc)
    0x7fa: v7fa(0x40) = CONST 
    0x7fc: v7fc = MLOAD v7fa(0x40)
    0x7fd: v7fd(0x0) = CONST 
    0x7ff: v7ff(0x40) = CONST 
    0x801: v801 = MLOAD v7ff(0x40)
    0x804: v804 = SUB v7fc, v801
    0x809: v809 = CALL v7f8, v7d9, v7f4, v801, v804, v801, v7fd(0x0)
    0x80f: v80f = ISZERO v809
    0x810: v810 = ISZERO v80f
    0x811: v811(0x819) = CONST 
    0x814: JUMPI v811(0x819), v810

    Begin block 0x815
    prev=[0x7bf], succ=[]
    =================================
    0x815: v815(0x0) = CONST 
    0x818: REVERT v815(0x0), v815(0x0)

    Begin block 0x819
    prev=[0x7bf], succ=[]
    =================================
    0x81b: RETURNPRIVATE v6a7arg1

}

function 0x941(v941arg0) private {
    Begin block 0x941
    prev=[], succ=[0x991, 0x9ac8]
    =================================
    0x942: v942(0x2) = CONST 
    0x945: v945 = SLOAD v942(0x2)
    0x946: v946(0x1) = CONST 
    0x949: v949(0x1) = CONST 
    0x94b: v94b = AND v949(0x1), v945
    0x94c: v94c = ISZERO v94b
    0x94d: v94d(0x100) = CONST 
    0x950: v950 = MUL v94d(0x100), v94c
    0x951: v951 = SUB v950, v946(0x1)
    0x952: v952 = AND v951, v945
    0x953: v953(0x2) = CONST 
    0x956: v956 = DIV v952, v953(0x2)
    0x958: v958(0x1f) = CONST 
    0x95a: v95a = ADD v958(0x1f), v956
    0x95b: v95b(0x20) = CONST 
    0x95f: v95f = DIV v95a, v95b(0x20)
    0x960: v960 = MUL v95f, v95b(0x20)
    0x961: v961(0x20) = CONST 
    0x963: v963 = ADD v961(0x20), v960
    0x964: v964(0x40) = CONST 
    0x966: v966 = MLOAD v964(0x40)
    0x969: v969 = ADD v966, v963
    0x96a: v96a(0x40) = CONST 
    0x96c: MSTORE v96a(0x40), v969
    0x973: MSTORE v966, v956
    0x974: v974(0x20) = CONST 
    0x976: v976 = ADD v974(0x20), v966
    0x979: v979 = SLOAD v942(0x2)
    0x97a: v97a(0x1) = CONST 
    0x97d: v97d(0x1) = CONST 
    0x97f: v97f = AND v97d(0x1), v979
    0x980: v980 = ISZERO v97f
    0x981: v981(0x100) = CONST 
    0x984: v984 = MUL v981(0x100), v980
    0x985: v985 = SUB v984, v97a(0x1)
    0x986: v986 = AND v985, v979
    0x987: v987(0x2) = CONST 
    0x98a: v98a = DIV v986, v987(0x2)
    0x98c: v98c = ISZERO v98a
    0x98d: v98d(0x9ac8) = CONST 
    0x990: JUMPI v98d(0x9ac8), v98c

    Begin block 0x991
    prev=[0x941], succ=[0x999, 0x9ac]
    =================================
    0x992: v992(0x1f) = CONST 
    0x994: v994 = LT v992(0x1f), v98a
    0x995: v995(0x9ac) = CONST 
    0x998: JUMPI v995(0x9ac), v994

    Begin block 0x999
    prev=[0x991], succ=[0x9aef]
    =================================
    0x999: v999(0x100) = CONST 
    0x99e: v99e = SLOAD v942(0x2)
    0x99f: v99f = DIV v99e, v999(0x100)
    0x9a0: v9a0 = MUL v99f, v999(0x100)
    0x9a2: MSTORE v976, v9a0
    0x9a4: v9a4(0x20) = CONST 
    0x9a6: v9a6 = ADD v9a4(0x20), v976
    0x9a8: v9a8(0x9aef) = CONST 
    0x9ab: JUMP v9a8(0x9aef)

    Begin block 0x9aef
    prev=[0x999], succ=[]
    =================================
    0x9af6: RETURNPRIVATE v941arg0, v966, v941arg0

    Begin block 0x9ac
    prev=[0x991], succ=[0x9ba]
    =================================
    0x9ae: v9ae = ADD v976, v98a
    0x9b1: v9b1(0x0) = CONST 
    0x9b3: MSTORE v9b1(0x0), v942(0x2)
    0x9b4: v9b4(0x20) = CONST 
    0x9b6: v9b6(0x0) = CONST 
    0x9b8: v9b8 = SHA3 v9b6(0x0), v9b4(0x20)
    0x2f34: v2f34(0x9ba) = CONST 
    0x2f54: JUMP v2f34(0x9ba)

    Begin block 0x9ba
    prev=[0x9ac, 0x9ba], succ=[0x9ba, 0x9ce]
    =================================
    0x9ba_0x0: v9ba_0 = PHI v976, v9c6
    0x9ba_0x1: v9ba_1 = PHI v9b8, v9c2
    0x9bc: v9bc = SLOAD v9ba_1
    0x9be: MSTORE v9ba_0, v9bc
    0x9c0: v9c0(0x1) = CONST 
    0x9c2: v9c2 = ADD v9c0(0x1), v9ba_1
    0x9c4: v9c4(0x20) = CONST 
    0x9c6: v9c6 = ADD v9c4(0x20), v9ba_0
    0x9c9: v9c9 = GT v9ae, v9c6
    0x9ca: v9ca(0x9ba) = CONST 
    0x9cd: JUMPI v9ca(0x9ba), v9c9

    Begin block 0x9ce
    prev=[0x9ba], succ=[0x9b16]
    =================================
    0x9d0: v9d0 = SUB v9c6, v9ae
    0x9d1: v9d1(0x1f) = CONST 
    0x9d3: v9d3 = AND v9d1(0x1f), v9d0
    0x9d5: v9d5 = ADD v9ae, v9d3
    0x3934: v3934(0x9b16) = CONST 
    0x3954: JUMP v3934(0x9b16)

    Begin block 0x9b16
    prev=[0x9ce], succ=[]
    =================================
    0x9b1d: RETURNPRIVATE v941arg0, v966, v941arg0

    Begin block 0x9ac8
    prev=[0x941], succ=[]
    =================================
    0x9acf: RETURNPRIVATE v941arg0, v966, v941arg0

}

function 0xaa9(vaa9arg0, vaa9arg1) private {
    Begin block 0xaa9
    prev=[], succ=[0xac3, 0xac7]
    =================================
    0xaaa: vaaa(0x0) = CONST 
    0xaac: vaac(0x7) = CONST 
    0xaae: vaae(0x0) = CONST 
    0xab1: vab1 = SLOAD vaac(0x7)
    0xab3: vab3(0x100) = CONST 
    0xab6: vab6(0x1) = EXP vab3(0x100), vaae(0x0)
    0xab8: vab8 = DIV vab1, vab6(0x1)
    0xab9: vab9(0xff) = CONST 
    0xabb: vabb = AND vab9(0xff), vab8
    0xabc: vabc = ISZERO vabb
    0xabd: vabd = ISZERO vabc
    0xabe: vabe = ISZERO vabd
    0xabf: vabf(0xac7) = CONST 
    0xac2: JUMPI vabf(0xac7), vabe

    Begin block 0xac3
    prev=[0xaa9], succ=[]
    =================================
    0xac3: vac3(0x0) = CONST 
    0xac6: REVERT vac3(0x0), vac3(0x0)

    Begin block 0xac7
    prev=[0xaa9], succ=[0xad4, 0xada]
    =================================
    0xac8: vac8 = TIMESTAMP 
    0xac9: vac9(0x3) = CONST 
    0xacb: vacb = SLOAD vac9(0x3)
    0xacc: vacc = GT vacb, vac8
    0xacd: vacd = ISZERO vacc
    0xacf: vacf = ISZERO vacd
    0xad0: vad0(0xada) = CONST 
    0xad3: JUMPI vad0(0xada), vacf

    Begin block 0xad4
    prev=[0xac7], succ=[0xada]
    =================================
    0xad5: vad5 = TIMESTAMP 
    0xad6: vad6(0x4) = CONST 
    0xad8: vad8 = SLOAD vad6(0x4)
    0xad9: vad9 = GT vad8, vad5
    0x4334: v4334(0xada) = CONST 
    0x4354: JUMP v4334(0xada)

    Begin block 0xada
    prev=[0xac7, 0xad4], succ=[0xae1, 0xae5]
    =================================
    0xada_0x0: vada_0 = PHI vacd, vad9
    0xadb: vadb = ISZERO vada_0
    0xadc: vadc = ISZERO vadb
    0xadd: vadd(0xae5) = CONST 
    0xae0: JUMPI vadd(0xae5), vadc

    Begin block 0xae1
    prev=[0xada], succ=[]
    =================================
    0xae1: vae1(0x0) = CONST 
    0xae4: REVERT vae1(0x0), vae1(0x0)

    Begin block 0xae5
    prev=[0xada], succ=[0xaf4, 0xaf8]
    =================================
    0xae6: vae6(0x6) = CONST 
    0xae8: vae8 = SLOAD vae6(0x6)
    0xae9: vae9(0x8) = CONST 
    0xaeb: vaeb = SLOAD vae9(0x8)
    0xaec: vaec = GT vaeb, vae8
    0xaed: vaed = ISZERO vaec
    0xaee: vaee = ISZERO vaed
    0xaef: vaef = ISZERO vaee
    0xaf0: vaf0(0xaf8) = CONST 
    0xaf3: JUMPI vaf0(0xaf8), vaef

    Begin block 0xaf4
    prev=[0xae5], succ=[]
    =================================
    0xaf4: vaf4(0x0) = CONST 
    0xaf7: REVERT vaf4(0x0), vaf4(0x0)

    Begin block 0xaf8
    prev=[0xae5], succ=[0xb41, 0xb53]
    =================================
    0xaf9: vaf9(0x0) = CONST 
    0xafb: vafb(0xb) = CONST 
    0xafd: vafd(0x0) = CONST 
    0xb00: vb00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb15: vb15 = AND vb00(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0xb16: vb16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2b: vb2b = AND vb16(0xffffffffffffffffffffffffffffffffffffffff), vb15
    0xb2d: MSTORE vafd(0x0), vb2b
    0xb2e: vb2e(0x20) = CONST 
    0xb30: vb30(0x20) = ADD vb2e(0x20), vafd(0x0)
    0xb33: MSTORE vb30(0x20), vafb(0xb)
    0xb34: vb34(0x20) = CONST 
    0xb36: vb36(0x40) = ADD vb34(0x20), vb30(0x20)
    0xb37: vb37(0x0) = CONST 
    0xb39: vb39 = SHA3 vb37(0x0), vb36(0x40)
    0xb3a: vb3a = SLOAD vb39
    0xb3b: vb3b = EQ vb3a, vaf9(0x0)
    0xb3c: vb3c = ISZERO vb3b
    0xb3d: vb3d(0xb53) = CONST 
    0xb40: JUMPI vb3d(0xb53), vb3c

    Begin block 0xb41
    prev=[0xaf8], succ=[0xb53]
    =================================
    0xb41: vb41(0xa) = CONST 
    0xb43: vb43(0x0) = CONST 
    0xb46: vb46 = SLOAD vb41(0xa)
    0xb4b: vb4b(0x1) = CONST 
    0xb4d: vb4d = ADD vb4b(0x1), vb46
    0xb51: SSTORE vb41(0xa), vb4d
    0x4d34: v4d34(0xb53) = CONST 
    0x4d54: JUMP v4d34(0xb53)

    Begin block 0xb53
    prev=[0xaf8, 0xb41], succ=[0xd47, 0xd4b]
    =================================
    0xb54: vb54(0x5) = CONST 
    0xb56: vb56 = SLOAD vb54(0x5)
    0xb57: vb57 = CALLVALUE 
    0xb58: vb58 = MUL vb57, vb56
    0xb5b: vb5b = CALLVALUE 
    0xb5c: vb5c(0xb) = CONST 
    0xb5e: vb5e(0x0) = CONST 
    0xb61: vb61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb76: vb76 = AND vb61(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0xb77: vb77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8c: vb8c = AND vb77(0xffffffffffffffffffffffffffffffffffffffff), vb76
    0xb8e: MSTORE vb5e(0x0), vb8c
    0xb8f: vb8f(0x20) = CONST 
    0xb91: vb91(0x20) = ADD vb8f(0x20), vb5e(0x0)
    0xb94: MSTORE vb91(0x20), vb5c(0xb)
    0xb95: vb95(0x20) = CONST 
    0xb97: vb97(0x40) = ADD vb95(0x20), vb91(0x20)
    0xb98: vb98(0x0) = CONST 
    0xb9a: vb9a = SHA3 vb98(0x0), vb97(0x40)
    0xb9b: vb9b(0x0) = CONST 
    0xb9f: vb9f = SLOAD vb9a
    0xba0: vba0 = ADD vb9f, vb5b
    0xba6: SSTORE vb9a, vba0
    0xba9: vba9(0xc) = CONST 
    0xbab: vbab(0x0) = CONST 
    0xbae: vbae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc3: vbc3 = AND vbae(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0xbc4: vbc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd9: vbd9 = AND vbc4(0xffffffffffffffffffffffffffffffffffffffff), vbc3
    0xbdb: MSTORE vbab(0x0), vbd9
    0xbdc: vbdc(0x20) = CONST 
    0xbde: vbde(0x20) = ADD vbdc(0x20), vbab(0x0)
    0xbe1: MSTORE vbde(0x20), vba9(0xc)
    0xbe2: vbe2(0x20) = CONST 
    0xbe4: vbe4(0x40) = ADD vbe2(0x20), vbde(0x20)
    0xbe5: vbe5(0x0) = CONST 
    0xbe7: vbe7 = SHA3 vbe5(0x0), vbe4(0x40)
    0xbe8: vbe8(0x0) = CONST 
    0xbec: vbec = SLOAD vbe7
    0xbed: vbed = ADD vbec, vb58
    0xbf3: SSTORE vbe7, vbed
    0xbf6: vbf6(0x8) = CONST 
    0xbf8: vbf8(0x0) = CONST 
    0xbfc: vbfc = SLOAD vbf6(0x8)
    0xbfd: vbfd = ADD vbfc, vb58
    0xc03: SSTORE vbf6(0x8), vbfd
    0xc05: vc05 = CALLVALUE 
    0xc06: vc06(0x9) = CONST 
    0xc08: vc08(0x0) = CONST 
    0xc0c: vc0c = SLOAD vc06(0x9)
    0xc0d: vc0d = ADD vc0c, vc05
    0xc13: SSTORE vc06(0x9), vc0d
    0xc15: vc15(0x9e9d071824fd57d062ca63fd8b786d8da48a6807eebbcb2d83f9e8d21398e28c) = CONST 
    0xc37: vc37 = CALLVALUE 
    0xc39: vc39(0x40) = CONST 
    0xc3b: vc3b = MLOAD vc39(0x40)
    0xc3e: vc3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc53: vc53 = AND vc3e(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0xc54: vc54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc69: vc69 = AND vc54(0xffffffffffffffffffffffffffffffffffffffff), vc53
    0xc6b: MSTORE vc3b, vc69
    0xc6c: vc6c(0x20) = CONST 
    0xc6e: vc6e = ADD vc6c(0x20), vc3b
    0xc71: MSTORE vc6e, vc37
    0xc72: vc72(0x20) = CONST 
    0xc74: vc74 = ADD vc72(0x20), vc6e
    0xc77: MSTORE vc74, vb58
    0xc78: vc78(0x20) = CONST 
    0xc7a: vc7a = ADD vc78(0x20), vc74
    0xc80: vc80(0x40) = CONST 
    0xc82: vc82 = MLOAD vc80(0x40)
    0xc85: vc85 = SUB vc7a, vc82
    0xc87: LOG1 vc82, vc85, vc15(0x9e9d071824fd57d062ca63fd8b786d8da48a6807eebbcb2d83f9e8d21398e28c)
    0xc88: vc88(0x1) = CONST 
    0xc8a: vc8a(0x0) = CONST 
    0xc8d: vc8d = SLOAD vc88(0x1)
    0xc8f: vc8f(0x100) = CONST 
    0xc92: vc92(0x1) = EXP vc8f(0x100), vc8a(0x0)
    0xc94: vc94 = DIV vc8d, vc92(0x1)
    0xc95: vc95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcaa: vcaa = AND vc95(0xffffffffffffffffffffffffffffffffffffffff), vc94
    0xcab: vcab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc0: vcc0 = AND vcab(0xffffffffffffffffffffffffffffffffffffffff), vcaa
    0xcc1: vcc1(0x79c65068) = CONST 
    0xcc8: vcc8(0x40) = CONST 
    0xcca: vcca = MLOAD vcc8(0x40)
    0xccc: vccc(0xffffffff) = CONST 
    0xcd1: vcd1(0x79c65068) = AND vccc(0xffffffff), vcc1(0x79c65068)
    0xcd2: vcd2(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcf0: vcf0(0x79c6506800000000000000000000000000000000000000000000000000000000) = MUL vcd2(0x100000000000000000000000000000000000000000000000000000000), vcd1(0x79c65068)
    0xcf2: MSTORE vcca, vcf0(0x79c6506800000000000000000000000000000000000000000000000000000000)
    0xcf3: vcf3(0x4) = CONST 
    0xcf5: vcf5 = ADD vcf3(0x4), vcca
    0xcf8: vcf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0d: vd0d = AND vcf8(0xffffffffffffffffffffffffffffffffffffffff), vaa9arg0
    0xd0e: vd0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd23: vd23 = AND vd0e(0xffffffffffffffffffffffffffffffffffffffff), vd0d
    0xd25: MSTORE vcf5, vd23
    0xd26: vd26(0x20) = CONST 
    0xd28: vd28 = ADD vd26(0x20), vcf5
    0xd2b: MSTORE vd28, vb58
    0xd2c: vd2c(0x20) = CONST 
    0xd2e: vd2e = ADD vd2c(0x20), vd28
    0xd33: vd33(0x0) = CONST 
    0xd35: vd35(0x40) = CONST 
    0xd37: vd37 = MLOAD vd35(0x40)
    0xd3a: vd3a = SUB vd2e, vd37
    0xd3c: vd3c(0x0) = CONST 
    0xd40: vd40 = EXTCODESIZE vcc0
    0xd41: vd41 = ISZERO vd40
    0xd42: vd42 = ISZERO vd41
    0xd43: vd43(0xd4b) = CONST 
    0xd46: JUMPI vd43(0xd4b), vd42

    Begin block 0xd47
    prev=[0xb53], succ=[]
    =================================
    0xd47: vd47(0x0) = CONST 
    0xd4a: REVERT vd47(0x0), vd47(0x0)

    Begin block 0xd4b
    prev=[0xb53], succ=[0xd54, 0xd58]
    =================================
    0xd4c: vd4c = GAS 
    0xd4d: vd4d = CALL vd4c, vcc0, vd3c(0x0), vd37, vd3a, vd37, vd33(0x0)
    0xd4e: vd4e = ISZERO vd4d
    0xd4f: vd4f = ISZERO vd4e
    0xd50: vd50(0xd58) = CONST 
    0xd53: JUMPI vd50(0xd58), vd4f

    Begin block 0xd54
    prev=[0xd4b], succ=[]
    =================================
    0xd54: vd54(0x0) = CONST 
    0xd57: REVERT vd54(0x0), vd54(0x0)

    Begin block 0xd58
    prev=[0xd4b], succ=[]
    =================================
    0xd5e: RETURNPRIVATE vaa9arg1

}

