// ---- Gigahorse recovered facts ----
// Contract: b04_contract_153
// Public functions (13):
//   decayRate()  [0xa9c1f2f1]
//   deltaTime()  [0x369ac28f]
//   getCurrentDisplacement()  [0x76bf2392]
//   getCurrentVelocity()  [0x359320de]
//   largestPro()  [0x2fe6a47c]
//   largestRetro()  [0x2a2b48f5]
//   lastUpdate()  [0xc0463711]
//   omegaPerEther()  [0x506689a]
//   owner()  [0x8da5cb5b]
//   spin(int256)  [0x26638a38]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint256)  [0x2e1a7d4d]
//   withdrawAll()  [0x853828b6]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0xa9]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0xa9) = CONST 
    0xa: JUMPI v7(0xa9), v6

    Begin block 0xb
    prev=[0x0], succ=[0x25, 0x3de84]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x506689a) = CONST 
    0x20: v20 = EQ v19, v1a(0x506689a)
    0x35c84: v35c84(0x3de84) = CONST 
    0x35ca4: JUMPI v35c84(0x3de84), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0x3e884]
    =================================
    0x26: v26(0x26638a38) = CONST 
    0x2b: v2b = EQ v26(0x26638a38), v19
    0x36684: v36684(0x3e884) = CONST 
    0x366a4: JUMPI v36684(0x3e884), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0x35284]
    =================================
    0x31: v31(0x2a2b48f5) = CONST 
    0x36: v36 = EQ v31(0x2a2b48f5), v19
    0x37084: v37084(0x35284) = CONST 
    0x370a4: JUMPI v37084(0x35284), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0x3f284]
    =================================
    0x3c: v3c(0x2e1a7d4d) = CONST 
    0x41: v41 = EQ v3c(0x2e1a7d4d), v19
    0x37a84: v37a84(0x3f284) = CONST 
    0x37aa4: JUMPI v37a84(0x3f284), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x3fc84]
    =================================
    0x47: v47(0x2fe6a47c) = CONST 
    0x4c: v4c = EQ v47(0x2fe6a47c), v19
    0x38484: v38484(0x3fc84) = CONST 
    0x384a4: JUMPI v38484(0x3fc84), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x40684]
    =================================
    0x52: v52(0x359320de) = CONST 
    0x57: v57 = EQ v52(0x359320de), v19
    0x38e84: v38e84(0x40684) = CONST 
    0x38ea4: JUMPI v38e84(0x40684), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x41084]
    =================================
    0x5d: v5d(0x369ac28f) = CONST 
    0x62: v62 = EQ v5d(0x369ac28f), v19
    0x39884: v39884(0x41084) = CONST 
    0x398a4: JUMPI v39884(0x41084), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x41a84]
    =================================
    0x68: v68(0x76bf2392) = CONST 
    0x6d: v6d = EQ v68(0x76bf2392), v19
    0x3a284: v3a284(0x41a84) = CONST 
    0x3a2a4: JUMPI v3a284(0x41a84), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x42484]
    =================================
    0x73: v73(0x853828b6) = CONST 
    0x78: v78 = EQ v73(0x853828b6), v19
    0x3ac84: v3ac84(0x42484) = CONST 
    0x3aca4: JUMPI v3ac84(0x42484), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x42e84]
    =================================
    0x7e: v7e(0x8da5cb5b) = CONST 
    0x83: v83 = EQ v7e(0x8da5cb5b), v19
    0x3b684: v3b684(0x42e84) = CONST 
    0x3b6a4: JUMPI v3b684(0x42e84), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0x43884]
    =================================
    0x89: v89(0xa9c1f2f1) = CONST 
    0x8e: v8e = EQ v89(0xa9c1f2f1), v19
    0x3c084: v3c084(0x43884) = CONST 
    0x3c0a4: JUMPI v3c084(0x43884), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x44284]
    =================================
    0x94: v94(0xc0463711) = CONST 
    0x99: v99 = EQ v94(0xc0463711), v19
    0x3ca84: v3ca84(0x44284) = CONST 
    0x3caa4: JUMPI v3ca84(0x44284), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x44c84]
    =================================
    0x9f: v9f(0xf2fde38b) = CONST 
    0xa4: va4 = EQ v9f(0xf2fde38b), v19
    0x3d484: v3d484(0x44c84) = CONST 
    0x3d4a4: JUMPI v3d484(0x44c84), va4

    Begin block 0xa9
    prev=[0x0, 0x9e], succ=[]
    =================================
    0xaa: vaa(0x0) = CONST 
    0xad: REVERT vaa(0x0), vaa(0x0)

    Begin block 0x44c84
    prev=[0x9e], succ=[]
    =================================
    0x44ca4: v44ca4(0x23f) = CONST 
    0x44cc4: CALLPRIVATE v44ca4(0x23f)

    Begin block 0x44284
    prev=[0x93], succ=[]
    =================================
    0x442a4: v442a4(0x21a) = CONST 
    0x442c4: CALLPRIVATE v442a4(0x21a)

    Begin block 0x43884
    prev=[0x88], succ=[]
    =================================
    0x438a4: v438a4(0x1f5) = CONST 
    0x438c4: CALLPRIVATE v438a4(0x1f5)

    Begin block 0x42e84
    prev=[0x7d], succ=[]
    =================================
    0x42ea4: v42ea4(0x1c6) = CONST 
    0x42ec4: CALLPRIVATE v42ea4(0x1c6)

    Begin block 0x42484
    prev=[0x72], succ=[]
    =================================
    0x424a4: v424a4(0x1b1) = CONST 
    0x424c4: CALLPRIVATE v424a4(0x1b1)

    Begin block 0x41a84
    prev=[0x67], succ=[]
    =================================
    0x41aa4: v41aa4(0x18c) = CONST 
    0x41ac4: CALLPRIVATE v41aa4(0x18c)

    Begin block 0x41084
    prev=[0x5c], succ=[]
    =================================
    0x410a4: v410a4(0x167) = CONST 
    0x410c4: CALLPRIVATE v410a4(0x167)

    Begin block 0x40684
    prev=[0x51], succ=[]
    =================================
    0x406a4: v406a4(0x142) = CONST 
    0x406c4: CALLPRIVATE v406a4(0x142)

    Begin block 0x3fc84
    prev=[0x46], succ=[]
    =================================
    0x3fca4: v3fca4(0x11d) = CONST 
    0x3fcc4: CALLPRIVATE v3fca4(0x11d)

    Begin block 0x3f284
    prev=[0x3b], succ=[]
    =================================
    0x3f2a4: v3f2a4(0x105) = CONST 
    0x3f2c4: CALLPRIVATE v3f2a4(0x105)

    Begin block 0x35284
    prev=[0x30], succ=[]
    =================================
    0x352a4: v352a4(0xe0) = CONST 
    0x352c4: CALLPRIVATE v352a4(0xe0)

    Begin block 0x3e884
    prev=[0x25], succ=[]
    =================================
    0x3e8a4: v3e8a4(0xd3) = CONST 
    0x3e8c4: CALLPRIVATE v3e8a4(0xd3)

    Begin block 0x3de84
    prev=[0xb], succ=[]
    =================================
    0x3dea4: v3dea4(0xae) = CONST 
    0x3dec4: CALLPRIVATE v3dea4(0xae)

}

function withdraw(uint256)() public {
    Begin block 0x105
    prev=[], succ=[0x10c, 0x110]
    =================================
    0x106: v106 = CALLVALUE 
    0x107: v107 = ISZERO v106
    0x108: v108(0x110) = CONST 
    0x10b: JUMPI v108(0x110), v107

    Begin block 0x10c
    prev=[0x105], succ=[]
    =================================
    0x10c: v10c(0x0) = CONST 
    0x10f: REVERT v10c(0x0), v10c(0x0)

    Begin block 0x110
    prev=[0x105], succ=[0x1a6e7]
    =================================
    0x111: v111(0x1a6e7) = CONST 
    0x114: v114(0x4) = CONST 
    0x116: v116 = CALLDATALOAD v114(0x4)
    0x117: v117(0x33b) = CONST 
    0x11a: CALLPRIVATE v117(0x33b), v116, v111(0x1a6e7)

    Begin block 0x1a6e7
    prev=[0x110], succ=[]
    =================================
    0x1a6e8: STOP 

}

function largestPro()() public {
    Begin block 0x11d
    prev=[], succ=[0x124, 0x128]
    =================================
    0x11e: v11e = CALLVALUE 
    0x11f: v11f = ISZERO v11e
    0x120: v120(0x128) = CONST 
    0x123: JUMPI v120(0x128), v11f

    Begin block 0x124
    prev=[0x11d], succ=[]
    =================================
    0x124: v124(0x0) = CONST 
    0x127: REVERT v124(0x0), v124(0x0)

    Begin block 0x128
    prev=[0x11d], succ=[0x38e]
    =================================
    0x129: v129(0x1a708) = CONST 
    0x12c: v12c(0x38e) = CONST 
    0x12f: JUMP v12c(0x38e)

    Begin block 0x38e
    prev=[0x128], succ=[0x1a708]
    =================================
    0x38f: v38f(0x7) = CONST 
    0x391: v391 = SLOAD v38f(0x7)
    0x393: JUMP v129(0x1a708)

    Begin block 0x1a708
    prev=[0x38e], succ=[]
    =================================
    0x1a709: v1a709(0x40) = CONST 
    0x1a70b: v1a70b = MLOAD v1a709(0x40)
    0x1a70e: MSTORE v1a70b, v391
    0x1a70f: v1a70f(0x20) = CONST 
    0x1a711: v1a711 = ADD v1a70f(0x20), v1a70b
    0x1a712: v1a712(0x40) = CONST 
    0x1a714: v1a714 = MLOAD v1a712(0x40)
    0x1a717: v1a717 = SUB v1a711, v1a714
    0x1a719: RETURN v1a714, v1a717

}

function getCurrentVelocity()() public {
    Begin block 0x142
    prev=[], succ=[0x149, 0x14d]
    =================================
    0x143: v143 = CALLVALUE 
    0x144: v144 = ISZERO v143
    0x145: v145(0x14d) = CONST 
    0x148: JUMPI v145(0x14d), v144

    Begin block 0x149
    prev=[0x142], succ=[]
    =================================
    0x149: v149(0x0) = CONST 
    0x14c: REVERT v149(0x0), v149(0x0)

    Begin block 0x14d
    prev=[0x142], succ=[0x1a739]
    =================================
    0x14e: v14e(0x1a739) = CONST 
    0x151: v151(0x394) = CONST 
    0x154: v154_0 = CALLPRIVATE v151(0x394), v14e(0x1a739)

    Begin block 0x1a739
    prev=[0x14d], succ=[]
    =================================
    0x1a73a: v1a73a(0x40) = CONST 
    0x1a73c: v1a73c = MLOAD v1a73a(0x40)
    0x1a73f: MSTORE v1a73c, v154_0
    0x1a740: v1a740(0x20) = CONST 
    0x1a742: v1a742 = ADD v1a740(0x20), v1a73c
    0x1a743: v1a743(0x40) = CONST 
    0x1a745: v1a745 = MLOAD v1a743(0x40)
    0x1a748: v1a748 = SUB v1a742, v1a745
    0x1a74a: RETURN v1a745, v1a748

}

function deltaTime()() public {
    Begin block 0x167
    prev=[], succ=[0x16e, 0x172]
    =================================
    0x168: v168 = CALLVALUE 
    0x169: v169 = ISZERO v168
    0x16a: v16a(0x172) = CONST 
    0x16d: JUMPI v16a(0x172), v169

    Begin block 0x16e
    prev=[0x167], succ=[]
    =================================
    0x16e: v16e(0x0) = CONST 
    0x171: REVERT v16e(0x0), v16e(0x0)

    Begin block 0x172
    prev=[0x167], succ=[0x1a76a]
    =================================
    0x173: v173(0x1a76a) = CONST 
    0x176: v176(0x437) = CONST 
    0x179: v179_0 = CALLPRIVATE v176(0x437), v173(0x1a76a)

    Begin block 0x1a76a
    prev=[0x172], succ=[]
    =================================
    0x1a76b: v1a76b(0x40) = CONST 
    0x1a76d: v1a76d = MLOAD v1a76b(0x40)
    0x1a770: MSTORE v1a76d, v179_0
    0x1a771: v1a771(0x20) = CONST 
    0x1a773: v1a773 = ADD v1a771(0x20), v1a76d
    0x1a774: v1a774(0x40) = CONST 
    0x1a776: v1a776 = MLOAD v1a774(0x40)
    0x1a779: v1a779 = SUB v1a773, v1a776
    0x1a77b: RETURN v1a776, v1a779

}

function getCurrentDisplacement()() public {
    Begin block 0x18c
    prev=[], succ=[0x193, 0x197]
    =================================
    0x18d: v18d = CALLVALUE 
    0x18e: v18e = ISZERO v18d
    0x18f: v18f(0x197) = CONST 
    0x192: JUMPI v18f(0x197), v18e

    Begin block 0x193
    prev=[0x18c], succ=[]
    =================================
    0x193: v193(0x0) = CONST 
    0x196: REVERT v193(0x0), v193(0x0)

    Begin block 0x197
    prev=[0x18c], succ=[0x1a79b]
    =================================
    0x198: v198(0x1a79b) = CONST 
    0x19b: v19b(0x440) = CONST 
    0x19e: v19e_0 = CALLPRIVATE v19b(0x440), v198(0x1a79b)

    Begin block 0x1a79b
    prev=[0x197], succ=[]
    =================================
    0x1a79c: v1a79c(0x40) = CONST 
    0x1a79e: v1a79e = MLOAD v1a79c(0x40)
    0x1a7a1: MSTORE v1a79e, v19e_0
    0x1a7a2: v1a7a2(0x20) = CONST 
    0x1a7a4: v1a7a4 = ADD v1a7a2(0x20), v1a79e
    0x1a7a5: v1a7a5(0x40) = CONST 
    0x1a7a7: v1a7a7 = MLOAD v1a7a5(0x40)
    0x1a7aa: v1a7aa = SUB v1a7a4, v1a7a7
    0x1a7ac: RETURN v1a7a7, v1a7aa

}

function withdrawAll()() public {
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
    prev=[0x1b1], succ=[0x1a7cc]
    =================================
    0x1bd: v1bd(0x1a7cc) = CONST 
    0x1c0: v1c0(0x4c4) = CONST 
    0x1c3: CALLPRIVATE v1c0(0x4c4), v1bd(0x1a7cc)

    Begin block 0x1a7cc
    prev=[0x1bc], succ=[]
    =================================
    0x1a7cd: STOP 

}

function owner()() public {
    Begin block 0x1c6
    prev=[], succ=[0x1cd, 0x1d1]
    =================================
    0x1c7: v1c7 = CALLVALUE 
    0x1c8: v1c8 = ISZERO v1c7
    0x1c9: v1c9(0x1d1) = CONST 
    0x1cc: JUMPI v1c9(0x1d1), v1c8

    Begin block 0x1cd
    prev=[0x1c6], succ=[]
    =================================
    0x1cd: v1cd(0x0) = CONST 
    0x1d0: REVERT v1cd(0x0), v1cd(0x0)

    Begin block 0x1d1
    prev=[0x1c6], succ=[0x4f6]
    =================================
    0x1d2: v1d2(0x1d9) = CONST 
    0x1d5: v1d5(0x4f6) = CONST 
    0x1d8: JUMP v1d5(0x4f6)

    Begin block 0x4f6
    prev=[0x1d1], succ=[0x1d9]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4f9: v4f9 = SLOAD v4f7(0x0)
    0x4fa: v4fa(0x1) = CONST 
    0x4fc: v4fc(0xa0) = CONST 
    0x4fe: v4fe(0x2) = CONST 
    0x500: v500(0x10000000000000000000000000000000000000000) = EXP v4fe(0x2), v4fc(0xa0)
    0x501: v501(0xffffffffffffffffffffffffffffffffffffffff) = SUB v500(0x10000000000000000000000000000000000000000), v4fa(0x1)
    0x502: v502 = AND v501(0xffffffffffffffffffffffffffffffffffffffff), v4f9
    0x504: JUMP v1d2(0x1d9)

    Begin block 0x1d9
    prev=[0x4f6], succ=[]
    =================================
    0x1da: v1da(0x40) = CONST 
    0x1dc: v1dc = MLOAD v1da(0x40)
    0x1dd: v1dd(0x1) = CONST 
    0x1df: v1df(0xa0) = CONST 
    0x1e1: v1e1(0x2) = CONST 
    0x1e3: v1e3(0x10000000000000000000000000000000000000000) = EXP v1e1(0x2), v1df(0xa0)
    0x1e4: v1e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e3(0x10000000000000000000000000000000000000000), v1dd(0x1)
    0x1e7: v1e7 = AND v502, v1e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e9: MSTORE v1dc, v1e7
    0x1ea: v1ea(0x20) = CONST 
    0x1ec: v1ec = ADD v1ea(0x20), v1dc
    0x1ed: v1ed(0x40) = CONST 
    0x1ef: v1ef = MLOAD v1ed(0x40)
    0x1f2: v1f2 = SUB v1ec, v1ef
    0x1f4: RETURN v1ef, v1f2

}

function decayRate()() public {
    Begin block 0x1f5
    prev=[], succ=[0x1fc, 0x200]
    =================================
    0x1f6: v1f6 = CALLVALUE 
    0x1f7: v1f7 = ISZERO v1f6
    0x1f8: v1f8(0x200) = CONST 
    0x1fb: JUMPI v1f8(0x200), v1f7

    Begin block 0x1fc
    prev=[0x1f5], succ=[]
    =================================
    0x1fc: v1fc(0x0) = CONST 
    0x1ff: REVERT v1fc(0x0), v1fc(0x0)

    Begin block 0x200
    prev=[0x1f5], succ=[0x505]
    =================================
    0x201: v201(0x1a7ed) = CONST 
    0x204: v204(0x505) = CONST 
    0x207: JUMP v204(0x505)

    Begin block 0x505
    prev=[0x200], succ=[0x1a7ed]
    =================================
    0x506: v506(0x4) = CONST 
    0x508: v508 = SLOAD v506(0x4)
    0x50a: JUMP v201(0x1a7ed)

    Begin block 0x1a7ed
    prev=[0x505], succ=[]
    =================================
    0x1a7ee: v1a7ee(0x40) = CONST 
    0x1a7f0: v1a7f0 = MLOAD v1a7ee(0x40)
    0x1a7f3: MSTORE v1a7f0, v508
    0x1a7f4: v1a7f4(0x20) = CONST 
    0x1a7f6: v1a7f6 = ADD v1a7f4(0x20), v1a7f0
    0x1a7f7: v1a7f7(0x40) = CONST 
    0x1a7f9: v1a7f9 = MLOAD v1a7f7(0x40)
    0x1a7fc: v1a7fc = SUB v1a7f6, v1a7f9
    0x1a7fe: RETURN v1a7f9, v1a7fc

}

function lastUpdate()() public {
    Begin block 0x21a
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21b: v21b = CALLVALUE 
    0x21c: v21c = ISZERO v21b
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x21a], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x21a], succ=[0x50b]
    =================================
    0x226: v226(0x1a81e) = CONST 
    0x229: v229(0x50b) = CONST 
    0x22c: JUMP v229(0x50b)

    Begin block 0x50b
    prev=[0x225], succ=[0x1a81e]
    =================================
    0x50c: v50c(0x3) = CONST 
    0x50e: v50e = SLOAD v50c(0x3)
    0x510: JUMP v226(0x1a81e)

    Begin block 0x1a81e
    prev=[0x50b], succ=[]
    =================================
    0x1a81f: v1a81f(0x40) = CONST 
    0x1a821: v1a821 = MLOAD v1a81f(0x40)
    0x1a824: MSTORE v1a821, v50e
    0x1a825: v1a825(0x20) = CONST 
    0x1a827: v1a827 = ADD v1a825(0x20), v1a821
    0x1a828: v1a828(0x40) = CONST 
    0x1a82a: v1a82a = MLOAD v1a828(0x40)
    0x1a82d: v1a82d = SUB v1a827, v1a82a
    0x1a82f: RETURN v1a82a, v1a82d

}

function transferOwnership(address)() public {
    Begin block 0x23f
    prev=[], succ=[0x246, 0x24a]
    =================================
    0x240: v240 = CALLVALUE 
    0x241: v241 = ISZERO v240
    0x242: v242(0x24a) = CONST 
    0x245: JUMPI v242(0x24a), v241

    Begin block 0x246
    prev=[0x23f], succ=[]
    =================================
    0x246: v246(0x0) = CONST 
    0x249: REVERT v246(0x0), v246(0x0)

    Begin block 0x24a
    prev=[0x23f], succ=[0x1a84f]
    =================================
    0x24b: v24b(0x1a84f) = CONST 
    0x24e: v24e(0x1) = CONST 
    0x250: v250(0xa0) = CONST 
    0x252: v252(0x2) = CONST 
    0x254: v254(0x10000000000000000000000000000000000000000) = EXP v252(0x2), v250(0xa0)
    0x255: v255(0xffffffffffffffffffffffffffffffffffffffff) = SUB v254(0x10000000000000000000000000000000000000000), v24e(0x1)
    0x256: v256(0x4) = CONST 
    0x258: v258 = CALLDATALOAD v256(0x4)
    0x259: v259 = AND v258, v255(0xffffffffffffffffffffffffffffffffffffffff)
    0x25a: v25a(0x511) = CONST 
    0x25d: CALLPRIVATE v25a(0x511), v259, v24b(0x1a84f)

    Begin block 0x1a84f
    prev=[0x24a], succ=[]
    =================================
    0x1a850: STOP 

}

function 0x266(v266arg0, v266arg1) private {
    Begin block 0x266
    prev=[], succ=[0x276, 0x27b]
    =================================
    0x267: v267(0x0) = CONST 
    0x26a: v26a(0x0) = CONST 
    0x26d: v26d(0x0) = CONST 
    0x26f: v26f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v26d(0x0)
    0x270: v270 = EQ v26f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v266arg0
    0x272: v272(0x27b) = CONST 
    0x275: JUMPI v272(0x27b), v270

    Begin block 0x276
    prev=[0x266], succ=[0x27b]
    =================================
    0x278: v278(0x1) = CONST 
    0x27a: v27a = EQ v278(0x1), v266arg0
    0xb02: vb02(0x27b) = CONST 
    0xb22: JUMP vb02(0x27b)

    Begin block 0x27b
    prev=[0x266, 0x276], succ=[0x282, 0x286]
    =================================
    0x27b_0x0: v27b_0 = PHI v270, v27a
    0x27c: v27c = ISZERO v27b_0
    0x27d: v27d = ISZERO v27c
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x27b], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x27b], succ=[0x298]
    =================================
    0x287: v287(0x5) = CONST 
    0x289: v289 = SLOAD v287(0x5)
    0x28a: v28a(0xde0b6b3a7640000) = CONST 
    0x294: v294 = CALLVALUE 
    0x296: v296 = MUL v266arg0, v294
    0x297: v297 = MUL v296, v289
    0x1502: v1502(0x298) = CONST 
    0x1522: JUMP v1502(0x298)

    Begin block 0x298
    prev=[0x286], succ=[0x2a4]
    =================================
    0x299: v299 = SDIV v297, v28a(0xde0b6b3a7640000)
    0x29d: v29d(0x2a4) = CONST 
    0x2a0: v2a0(0x394) = CONST 
    0x2a3: v2a3_0 = CALLPRIVATE v2a0(0x394), v29d(0x2a4)

    Begin block 0x2a4
    prev=[0x298], succ=[0x2af]
    =================================
    0x2a5: v2a5 = ADD v2a3_0, v299
    0x2a8: v2a8(0x2af) = CONST 
    0x2ab: v2ab(0x440) = CONST 
    0x2ae: v2ae_0 = CALLPRIVATE v2ab(0x440), v2a8(0x2af)

    Begin block 0x2af
    prev=[0x2a4], succ=[0x2cb, 0x2d8]
    =================================
    0x2b0: v2b0(0x1) = CONST 
    0x2b4: SSTORE v2b0(0x1), v2a5
    0x2b5: v2b5(0x2) = CONST 
    0x2b9: SSTORE v2b5(0x2), v2ae_0
    0x2ba: v2ba(0x6) = CONST 
    0x2bc: v2bc = SLOAD v2ba(0x6)
    0x2c0: v2c0(0x0) = CONST 
    0x2c4: v2c4 = SUB v2c0(0x0), v2a5
    0x2c5: v2c5 = SGT v2c4, v2bc
    0x2c6: v2c6 = ISZERO v2c5
    0x2c7: v2c7(0x2d8) = CONST 
    0x2ca: JUMPI v2c7(0x2d8), v2c6

    Begin block 0x2cb
    prev=[0x2af], succ=[0x2eb]
    =================================
    0x2cb: v2cb(0x1) = CONST 
    0x2cd: v2cd = SLOAD v2cb(0x1)
    0x2ce: v2ce(0x0) = CONST 
    0x2d0: v2d0 = SUB v2ce(0x0), v2cd
    0x2d1: v2d1(0x6) = CONST 
    0x2d3: SSTORE v2d1(0x6), v2d0
    0x2d4: v2d4(0x2eb) = CONST 
    0x2d7: JUMP v2d4(0x2eb)

    Begin block 0x2eb
    prev=[0x2d8, 0x2cb, 0x2e5], succ=[0x2ec]
    =================================
    0x2902: v2902(0x2ec) = CONST 
    0x2922: JUMP v2902(0x2ec)

    Begin block 0x2ec
    prev=[0x2eb], succ=[0x32f]
    =================================
    0x2ee: v2ee = CALLER 
    0x2ef: v2ef(0x1) = CONST 
    0x2f1: v2f1(0xa0) = CONST 
    0x2f3: v2f3(0x2) = CONST 
    0x2f5: v2f5(0x10000000000000000000000000000000000000000) = EXP v2f3(0x2), v2f1(0xa0)
    0x2f6: v2f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f5(0x10000000000000000000000000000000000000000), v2ef(0x1)
    0x2f7: v2f7 = AND v2f6(0xffffffffffffffffffffffffffffffffffffffff), v2ee
    0x2f8: v2f8(0x3513651c75e189e12bcb431c4ec2da750e0e5c14a144e9191cce718a6f5d0522) = CONST 
    0x319: v319 = CALLVALUE 
    0x31a: v31a(0x40) = CONST 
    0x31c: v31c = MLOAD v31a(0x40)
    0x31f: MSTORE v31c, v319
    0x320: v320(0x20) = CONST 
    0x322: v322 = ADD v320(0x20), v31c
    0x323: v323(0x40) = CONST 
    0x325: v325 = MLOAD v323(0x40)
    0x328: v328 = SUB v322, v325
    0x32a: LOG3 v325, v328, v2f8(0x3513651c75e189e12bcb431c4ec2da750e0e5c14a144e9191cce718a6f5d0522), v2f7, v266arg0
    0x32b: v32b = TIMESTAMP 
    0x32c: v32c(0x3) = CONST 
    0x32e: SSTORE v32c(0x3), v32b
    0x3302: v3302(0x32f) = CONST 
    0x3322: JUMP v3302(0x32f)

    Begin block 0x32f
    prev=[0x2ec], succ=[]
    =================================
    0x334: RETURNPRIVATE v266arg1

    Begin block 0x2d8
    prev=[0x2af], succ=[0x2e5, 0x2eb]
    =================================
    0x2d9: v2d9(0x7) = CONST 
    0x2db: v2db = SLOAD v2d9(0x7)
    0x2dc: v2dc(0x1) = CONST 
    0x2de: v2de = SLOAD v2dc(0x1)
    0x2df: v2df = SGT v2de, v2db
    0x2e0: v2e0 = ISZERO v2df
    0x2e1: v2e1(0x2eb) = CONST 
    0x2e4: JUMPI v2e1(0x2eb), v2e0

    Begin block 0x2e5
    prev=[0x2d8], succ=[0x2eb]
    =================================
    0x2e5: v2e5(0x1) = CONST 
    0x2e7: v2e7 = SLOAD v2e5(0x1)
    0x2e8: v2e8(0x7) = CONST 
    0x2ea: SSTORE v2e8(0x7), v2e7
    0x1f02: v1f02(0x2eb) = CONST 
    0x1f22: JUMP v1f02(0x2eb)

}

function 0x33b(v33barg0, v33barg1) private {
    Begin block 0x33b
    prev=[], succ=[0x352, 0x356]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x33e: v33e = SLOAD v33c(0x0)
    0x33f: v33f = CALLER 
    0x340: v340(0x1) = CONST 
    0x342: v342(0xa0) = CONST 
    0x344: v344(0x2) = CONST 
    0x346: v346(0x10000000000000000000000000000000000000000) = EXP v344(0x2), v342(0xa0)
    0x347: v347(0xffffffffffffffffffffffffffffffffffffffff) = SUB v346(0x10000000000000000000000000000000000000000), v340(0x1)
    0x34a: v34a = AND v347(0xffffffffffffffffffffffffffffffffffffffff), v33f
    0x34c: v34c = AND v33e, v347(0xffffffffffffffffffffffffffffffffffffffff)
    0x34d: v34d = EQ v34c, v34a
    0x34e: v34e(0x356) = CONST 
    0x351: JUMPI v34e(0x356), v34d

    Begin block 0x352
    prev=[0x33b], succ=[]
    =================================
    0x352: v352(0x0) = CONST 
    0x355: REVERT v352(0x0), v352(0x0)

    Begin block 0x356
    prev=[0x33b], succ=[0x385, 0x389]
    =================================
    0x357: v357(0x0) = CONST 
    0x359: v359 = SLOAD v357(0x0)
    0x35a: v35a(0x1) = CONST 
    0x35c: v35c(0xa0) = CONST 
    0x35e: v35e(0x2) = CONST 
    0x360: v360(0x10000000000000000000000000000000000000000) = EXP v35e(0x2), v35c(0xa0)
    0x361: v361(0xffffffffffffffffffffffffffffffffffffffff) = SUB v360(0x10000000000000000000000000000000000000000), v35a(0x1)
    0x362: v362 = AND v361(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x364: v364 = ISZERO v33barg0
    0x365: v365(0x8fc) = CONST 
    0x368: v368 = MUL v365(0x8fc), v364
    0x36a: v36a(0x40) = CONST 
    0x36c: v36c = MLOAD v36a(0x40)
    0x36d: v36d(0x0) = CONST 
    0x36f: v36f(0x40) = CONST 
    0x371: v371 = MLOAD v36f(0x40)
    0x374: v374 = SUB v36c, v371
    0x379: v379 = CALL v368, v362, v33barg0, v371, v374, v371, v36d(0x0)
    0x37f: v37f = ISZERO v379
    0x380: v380 = ISZERO v37f
    0x381: v381(0x389) = CONST 
    0x384: JUMPI v381(0x389), v380

    Begin block 0x385
    prev=[0x356], succ=[]
    =================================
    0x385: v385(0x0) = CONST 
    0x388: REVERT v385(0x0), v385(0x0)

    Begin block 0x389
    prev=[0x356], succ=[0x38a]
    =================================
    0x3d02: v3d02(0x38a) = CONST 
    0x3d22: JUMP v3d02(0x38a)

    Begin block 0x38a
    prev=[0x389], succ=[0x38b]
    =================================
    0x4702: v4702(0x38b) = CONST 
    0x4722: JUMP v4702(0x38b)

    Begin block 0x38b
    prev=[0x38a], succ=[]
    =================================
    0x38d: RETURNPRIVATE v33barg1

}

function 0x394(v394arg0) private {
    Begin block 0x394
    prev=[], succ=[0x3a8, 0x3b1]
    =================================
    0x395: v395(0x0) = CONST 
    0x398: v398(0x0) = CONST 
    0x39b: v39b(0x0) = CONST 
    0x39d: v39d(0x4) = CONST 
    0x39f: v39f = SLOAD v39d(0x4)
    0x3a0: v3a0(0x0) = CONST 
    0x3a2: v3a2 = EQ v3a0(0x0), v39f
    0x3a3: v3a3 = ISZERO v3a2
    0x3a4: v3a4(0x3b1) = CONST 
    0x3a7: JUMPI v3a4(0x3b1), v3a3

    Begin block 0x3a8
    prev=[0x394], succ=[0x1a870]
    =================================
    0x3a8: v3a8(0x1) = CONST 
    0x3aa: v3aa = SLOAD v3a8(0x1)
    0x3ad: v3ad(0x1a870) = CONST 
    0x3b0: JUMP v3ad(0x1a870)

    Begin block 0x1a870
    prev=[0x3a8], succ=[]
    =================================
    0x1a876: RETURNPRIVATE v394arg0, v3aa

    Begin block 0x3b1
    prev=[0x394], succ=[0x3c0, 0x3c8]
    =================================
    0x3b2: v3b2(0x1) = CONST 
    0x3b4: v3b4 = SLOAD v3b2(0x1)
    0x3b5: v3b5(0x0) = CONST 
    0x3b7: v3b7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3b5(0x0)
    0x3ba: v3ba = ISZERO v3b4
    0x3bb: v3bb = ISZERO v3ba
    0x3bc: v3bc(0x3c8) = CONST 
    0x3bf: JUMPI v3bc(0x3c8), v3bb

    Begin block 0x3c0
    prev=[0x3b1], succ=[0x1a896]
    =================================
    0x3c0: v3c0(0x0) = CONST 
    0x3c4: v3c4(0x1a896) = CONST 
    0x3c7: JUMP v3c4(0x1a896)

    Begin block 0x1a896
    prev=[0x3c0], succ=[]
    =================================
    0x1a89c: RETURNPRIVATE v394arg0, v3c0(0x0)

    Begin block 0x3c8
    prev=[0x3b1], succ=[0x3d4, 0x3d8]
    =================================
    0x3c9: v3c9(0x0) = CONST 
    0x3cb: v3cb(0x1) = CONST 
    0x3cd: v3cd = SLOAD v3cb(0x1)
    0x3ce: v3ce = SLT v3cd, v3c9(0x0)
    0x3cf: v3cf = ISZERO v3ce
    0x3d0: v3d0(0x3d8) = CONST 
    0x3d3: JUMPI v3d0(0x3d8), v3cf

    Begin block 0x3d4
    prev=[0x3c8], succ=[0x3d8]
    =================================
    0x3d4: v3d4(0x1) = CONST 
    0x5102: v5102(0x3d8) = CONST 
    0x5122: JUMP v5102(0x3d8)

    Begin block 0x3d8
    prev=[0x3c8, 0x3d4], succ=[0x3d9]
    =================================
    0x5b02: v5b02(0x3d9) = CONST 
    0x5b22: JUMP v5b02(0x3d9)

    Begin block 0x3d9
    prev=[0x3d8], succ=[0x3e1]
    =================================
    0x3da: v3da(0x3e1) = CONST 
    0x3dd: v3dd(0x437) = CONST 
    0x3e0: v3e0_0 = CALLPRIVATE v3dd(0x437), v3da(0x3e1)

    Begin block 0x3e1
    prev=[0x3d9], succ=[0x400, 0x405]
    =================================
    0x3e1_0x4: v3e1_4 = PHI v3b7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3d4(0x1)
    0x3e4: v3e4(0x4) = CONST 
    0x3e6: v3e6 = SLOAD v3e4(0x4)
    0x3e8: v3e8 = MUL v3e0_0, v3e6
    0x3ed: v3ed = MUL v3e8, v3e1_4
    0x3ee: v3ee(0x1) = CONST 
    0x3f0: v3f0 = SLOAD v3ee(0x1)
    0x3f1: v3f1 = ADD v3f0, v3ed
    0x3f4: v3f4(0x0) = CONST 
    0x3f6: v3f6(0x1) = CONST 
    0x3f8: v3f8 = SLOAD v3f6(0x1)
    0x3f9: v3f9 = SGT v3f8, v3f4(0x0)
    0x3fb: v3fb = ISZERO v3f9
    0x3fc: v3fc(0x405) = CONST 
    0x3ff: JUMPI v3fc(0x405), v3fb

    Begin block 0x400
    prev=[0x3e1], succ=[0x405]
    =================================
    0x401: v401(0x0) = CONST 
    0x404: v404 = SLT v3f1, v401(0x0)
    0x6502: v6502(0x405) = CONST 
    0x6522: JUMP v6502(0x405)

    Begin block 0x405
    prev=[0x3e1, 0x400], succ=[0x40b, 0x41d]
    =================================
    0x405_0x0: v405_0 = PHI v3f9, v404
    0x407: v407(0x41d) = CONST 
    0x40a: JUMPI v407(0x41d), v405_0

    Begin block 0x40b
    prev=[0x405], succ=[0x418, 0x41d]
    =================================
    0x40c: v40c(0x0) = CONST 
    0x40e: v40e(0x1) = CONST 
    0x410: v410 = SLOAD v40e(0x1)
    0x411: v411 = SLT v410, v40c(0x0)
    0x413: v413 = ISZERO v411
    0x414: v414(0x41d) = CONST 
    0x417: JUMPI v414(0x41d), v413

    Begin block 0x418
    prev=[0x40b], succ=[0x41d]
    =================================
    0x419: v419(0x0) = CONST 
    0x41c: v41c = SGT v3f1, v419(0x0)
    0x6f02: v6f02(0x41d) = CONST 
    0x6f22: JUMP v6f02(0x41d)

    Begin block 0x41d
    prev=[0x405, 0x40b, 0x418], succ=[0x41e]
    =================================
    0x7902: v7902(0x41e) = CONST 
    0x7922: JUMP v7902(0x41e)

    Begin block 0x41e
    prev=[0x41d], succ=[0x424, 0x42c]
    =================================
    0x41e_0x0: v41e_0 = PHI v3f9, v404, v411, v41c
    0x41f: v41f = ISZERO v41e_0
    0x420: v420(0x42c) = CONST 
    0x423: JUMPI v420(0x42c), v41f

    Begin block 0x424
    prev=[0x41e], succ=[0x1a8bc]
    =================================
    0x424: v424(0x0) = CONST 
    0x428: v428(0x1a8bc) = CONST 
    0x42b: JUMP v428(0x1a8bc)

    Begin block 0x1a8bc
    prev=[0x424], succ=[]
    =================================
    0x1a8c2: RETURNPRIVATE v394arg0, v424(0x0)

    Begin block 0x42c
    prev=[0x41e], succ=[0x1a907]
    =================================
    0x8302: v8302(0x1a907) = CONST 
    0x8322: JUMP v8302(0x1a907)

    Begin block 0x1a907
    prev=[0x42c], succ=[]
    =================================
    0x1a90d: RETURNPRIVATE v394arg0, v3f1

}

function 0x437(v437arg0) private {
    Begin block 0x437
    prev=[], succ=[0x43d]
    =================================
    0x438: v438(0x3) = CONST 
    0x43a: v43a = SLOAD v438(0x3)
    0x43b: v43b = TIMESTAMP 
    0x43c: v43c = SUB v43b, v43a
    0x8d02: v8d02(0x43d) = CONST 
    0x8d22: JUMP v8d02(0x43d)

    Begin block 0x43d
    prev=[0x437], succ=[]
    =================================
    0x43f: RETURNPRIVATE v437arg0, v43c

}

function 0x440(v440arg0) private {
    Begin block 0x440
    prev=[], succ=[0x44e]
    =================================
    0x441: v441(0x0) = CONST 
    0x444: v444(0x0) = CONST 
    0x447: v447(0x44e) = CONST 
    0x44a: v44a(0x437) = CONST 
    0x44d: v44d_0 = CALLPRIVATE v44a(0x437), v447(0x44e)

    Begin block 0x44e
    prev=[0x440], succ=[0x45c, 0x46b]
    =================================
    0x451: v451(0x4) = CONST 
    0x453: v453 = SLOAD v451(0x4)
    0x454: v454(0x0) = CONST 
    0x456: v456 = EQ v454(0x0), v453
    0x457: v457 = ISZERO v456
    0x458: v458(0x46b) = CONST 
    0x45b: JUMPI v458(0x46b), v457

    Begin block 0x45c
    prev=[0x44e], succ=[0x1a8e2]
    =================================
    0x45c: v45c(0x1) = CONST 
    0x45e: v45e = SLOAD v45c(0x1)
    0x460: v460 = MUL v44d_0, v45e
    0x461: v461(0x2) = CONST 
    0x463: v463 = SLOAD v461(0x2)
    0x464: v464 = ADD v463, v460
    0x467: v467(0x1a8e2) = CONST 
    0x46a: JUMP v467(0x1a8e2)

    Begin block 0x1a8e2
    prev=[0x45c], succ=[]
    =================================
    0x1a8e7: RETURNPRIVATE v440arg0, v464

    Begin block 0x46b
    prev=[0x44e], succ=[0x479, 0x47a]
    =================================
    0x46c: v46c(0x4) = CONST 
    0x46e: v46e = SLOAD v46c(0x4)
    0x46f: v46f(0x1) = CONST 
    0x471: v471 = SLOAD v46f(0x1)
    0x473: v473 = ISZERO v46e
    0x474: v474 = ISZERO v473
    0x475: v475(0x47a) = CONST 
    0x478: JUMPI v475(0x47a), v474

    Begin block 0x479
    prev=[0x46b], succ=[]
    =================================
    0x479: THROW 

    Begin block 0x47a
    prev=[0x46b], succ=[0x487, 0x48e]
    =================================
    0x47b: v47b = SDIV v471, v46e
    0x47e: v47e(0x0) = CONST 
    0x481: v481 = SLT v47b, v47e(0x0)
    0x482: v482 = ISZERO v481
    0x483: v483(0x48e) = CONST 
    0x486: JUMPI v483(0x48e), v482

    Begin block 0x487
    prev=[0x47a], succ=[0x48e]
    =================================
    0x487: v487(0x0) = CONST 
    0x489: v489(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v487(0x0)
    0x48b: v48b = MUL v47b, v489(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x9702: v9702(0x48e) = CONST 
    0x9722: JUMP v9702(0x48e)

    Begin block 0x48e
    prev=[0x47a, 0x487], succ=[0x497, 0x49a]
    =================================
    0x48e_0x1: v48e_1 = PHI v47b, v48b
    0x491: v491 = SGT v44d_0, v48e_1
    0x492: v492 = ISZERO v491
    0x493: v493(0x49a) = CONST 
    0x496: JUMPI v493(0x49a), v492

    Begin block 0x497
    prev=[0x48e], succ=[0x49a]
    =================================
    0xa102: va102(0x49a) = CONST 
    0xa122: JUMP va102(0x49a)

    Begin block 0x49a
    prev=[0x48e, 0x497], succ=[0x4a5]
    =================================
    0x49b: v49b(0x2) = CONST 
    0x49e: v49e(0x4a5) = CONST 
    0x4a1: v4a1(0x394) = CONST 
    0x4a4: v4a4_0 = CALLPRIVATE v4a1(0x394), v49e(0x4a5)

    Begin block 0x4a5
    prev=[0x49a], succ=[0x4b2, 0x4b3]
    =================================
    0x4a5_0x1: v4a5_1 = PHI v47b, v48b, v44d_0
    0x4a6: v4a6(0x1) = CONST 
    0x4a8: v4a8 = SLOAD v4a6(0x1)
    0x4a9: v4a9 = ADD v4a8, v4a4_0
    0x4aa: v4aa = MUL v4a9, v4a5_1
    0x4ac: v4ac = ISZERO v49b(0x2)
    0x4ad: v4ad = ISZERO v4ac
    0x4ae: v4ae(0x4b3) = CONST 
    0x4b1: JUMPI v4ae(0x4b3), v4ad

    Begin block 0x4b2
    prev=[0x4a5], succ=[]
    =================================
    0x4b2: THROW 

    Begin block 0x4b3
    prev=[0x4a5], succ=[0x1a92d]
    =================================
    0x4b4: v4b4 = SDIV v4aa, v49b(0x2)
    0x4b8: v4b8(0x2) = CONST 
    0x4ba: v4ba = SLOAD v4b8(0x2)
    0x4bb: v4bb = ADD v4ba, v4b4
    0xab02: vab02(0x1a92d) = CONST 
    0xab22: JUMP vab02(0x1a92d)

    Begin block 0x1a92d
    prev=[0x4b3], succ=[]
    =================================
    0x1a932: RETURNPRIVATE v440arg0, v4bb

}

function 0x4c4(v4c4arg0) private {
    Begin block 0x4c4
    prev=[], succ=[0x4db, 0x4df]
    =================================
    0x4c5: v4c5(0x0) = CONST 
    0x4c7: v4c7 = SLOAD v4c5(0x0)
    0x4c8: v4c8 = CALLER 
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb(0xa0) = CONST 
    0x4cd: v4cd(0x2) = CONST 
    0x4cf: v4cf(0x10000000000000000000000000000000000000000) = EXP v4cd(0x2), v4cb(0xa0)
    0x4d0: v4d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4cf(0x10000000000000000000000000000000000000000), v4c9(0x1)
    0x4d3: v4d3 = AND v4d0(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x4d5: v4d5 = AND v4c7, v4d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d6: v4d6 = EQ v4d5, v4d3
    0x4d7: v4d7(0x4df) = CONST 
    0x4da: JUMPI v4d7(0x4df), v4d6

    Begin block 0x4db
    prev=[0x4c4], succ=[]
    =================================
    0x4db: v4db(0x0) = CONST 
    0x4de: REVERT v4db(0x0), v4db(0x0)

    Begin block 0x4df
    prev=[0x4c4], succ=[0x4f2]
    =================================
    0x4e0: v4e0(0x4f2) = CONST 
    0x4e3: v4e3 = ADDRESS 
    0x4e4: v4e4(0x1) = CONST 
    0x4e6: v4e6(0xa0) = CONST 
    0x4e8: v4e8(0x2) = CONST 
    0x4ea: v4ea(0x10000000000000000000000000000000000000000) = EXP v4e8(0x2), v4e6(0xa0)
    0x4eb: v4eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ea(0x10000000000000000000000000000000000000000), v4e4(0x1)
    0x4ec: v4ec = AND v4eb(0xffffffffffffffffffffffffffffffffffffffff), v4e3
    0x4ed: v4ed = BALANCE v4ec
    0x4ee: v4ee(0x33b) = CONST 
    0x4f1: CALLPRIVATE v4ee(0x33b), v4ed, v4e0(0x4f2)

    Begin block 0x4f2
    prev=[0x4df], succ=[0x4f3]
    =================================
    0xb502: vb502(0x4f3) = CONST 
    0xb522: JUMP vb502(0x4f3)

    Begin block 0x4f3
    prev=[0x4f2], succ=[0x4f4]
    =================================
    0xbf02: vbf02(0x4f4) = CONST 
    0xbf22: JUMP vbf02(0x4f4)

    Begin block 0x4f4
    prev=[0x4f3], succ=[]
    =================================
    0x4f5: RETURNPRIVATE v4c4arg0

}

function 0x511(v511arg0, v511arg1) private {
    Begin block 0x511
    prev=[], succ=[0x528, 0x52c]
    =================================
    0x512: v512(0x0) = CONST 
    0x514: v514 = SLOAD v512(0x0)
    0x515: v515 = CALLER 
    0x516: v516(0x1) = CONST 
    0x518: v518(0xa0) = CONST 
    0x51a: v51a(0x2) = CONST 
    0x51c: v51c(0x10000000000000000000000000000000000000000) = EXP v51a(0x2), v518(0xa0)
    0x51d: v51d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51c(0x10000000000000000000000000000000000000000), v516(0x1)
    0x520: v520 = AND v51d(0xffffffffffffffffffffffffffffffffffffffff), v515
    0x522: v522 = AND v514, v51d(0xffffffffffffffffffffffffffffffffffffffff)
    0x523: v523 = EQ v522, v520
    0x524: v524(0x52c) = CONST 
    0x527: JUMPI v524(0x52c), v523

    Begin block 0x528
    prev=[0x511], succ=[]
    =================================
    0x528: v528(0x0) = CONST 
    0x52b: REVERT v528(0x0), v528(0x0)

    Begin block 0x52c
    prev=[0x511], succ=[0x548]
    =================================
    0x52d: v52d(0x0) = CONST 
    0x530: v530 = SLOAD v52d(0x0)
    0x531: v531(0x1) = CONST 
    0x533: v533(0xa0) = CONST 
    0x535: v535(0x2) = CONST 
    0x537: v537(0x10000000000000000000000000000000000000000) = EXP v535(0x2), v533(0xa0)
    0x538: v538(0xffffffffffffffffffffffffffffffffffffffff) = SUB v537(0x10000000000000000000000000000000000000000), v531(0x1)
    0x539: v539(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v538(0xffffffffffffffffffffffffffffffffffffffff)
    0x53a: v53a = AND v539(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v530
    0x53b: v53b(0x1) = CONST 
    0x53d: v53d(0xa0) = CONST 
    0x53f: v53f(0x2) = CONST 
    0x541: v541(0x10000000000000000000000000000000000000000) = EXP v53f(0x2), v53d(0xa0)
    0x542: v542(0xffffffffffffffffffffffffffffffffffffffff) = SUB v541(0x10000000000000000000000000000000000000000), v53b(0x1)
    0x544: v544 = AND v511arg0, v542(0xffffffffffffffffffffffffffffffffffffffff)
    0x545: v545 = OR v544, v53a
    0x547: SSTORE v52d(0x0), v545
    0xc902: vc902(0x548) = CONST 
    0xc922: JUMP vc902(0x548)

    Begin block 0x548
    prev=[0x52c], succ=[0x549]
    =================================
    0xd302: vd302(0x549) = CONST 
    0xd322: JUMP vd302(0x549)

    Begin block 0x549
    prev=[0x548], succ=[]
    =================================
    0x54b: RETURNPRIVATE v511arg1

}

function omegaPerEther()() public {
    Begin block 0xae
    prev=[], succ=[0xb5, 0xb9]
    =================================
    0xaf: vaf = CALLVALUE 
    0xb0: vb0 = ISZERO vaf
    0xb1: vb1(0xb9) = CONST 
    0xb4: JUMPI vb1(0xb9), vb0

    Begin block 0xb5
    prev=[0xae], succ=[]
    =================================
    0xb5: vb5(0x0) = CONST 
    0xb8: REVERT vb5(0x0), vb5(0x0)

    Begin block 0xb9
    prev=[0xae], succ=[0x260]
    =================================
    0xba: vba(0x1a664) = CONST 
    0xbd: vbd(0x260) = CONST 
    0xc0: JUMP vbd(0x260)

    Begin block 0x260
    prev=[0xb9], succ=[0x1a664]
    =================================
    0x261: v261(0x5) = CONST 
    0x263: v263 = SLOAD v261(0x5)
    0x265: JUMP vba(0x1a664)

    Begin block 0x1a664
    prev=[0x260], succ=[]
    =================================
    0x1a665: v1a665(0x40) = CONST 
    0x1a667: v1a667 = MLOAD v1a665(0x40)
    0x1a66a: MSTORE v1a667, v263
    0x1a66b: v1a66b(0x20) = CONST 
    0x1a66d: v1a66d = ADD v1a66b(0x20), v1a667
    0x1a66e: v1a66e(0x40) = CONST 
    0x1a670: v1a670 = MLOAD v1a66e(0x40)
    0x1a673: v1a673 = SUB v1a66d, v1a670
    0x1a675: RETURN v1a670, v1a673

}

function spin(int256)() public {
    Begin block 0xd3
    prev=[], succ=[0x1a695]
    =================================
    0xd4: vd4(0x1a695) = CONST 
    0xd7: vd7(0x4) = CONST 
    0xd9: vd9 = CALLDATALOAD vd7(0x4)
    0xda: vda(0x266) = CONST 
    0xdd: CALLPRIVATE vda(0x266), vd9, vd4(0x1a695)

    Begin block 0x1a695
    prev=[0xd3], succ=[]
    =================================
    0x1a696: STOP 

}

function largestRetro()() public {
    Begin block 0xe0
    prev=[], succ=[0xe7, 0xeb]
    =================================
    0xe1: ve1 = CALLVALUE 
    0xe2: ve2 = ISZERO ve1
    0xe3: ve3(0xeb) = CONST 
    0xe6: JUMPI ve3(0xeb), ve2

    Begin block 0xe7
    prev=[0xe0], succ=[]
    =================================
    0xe7: ve7(0x0) = CONST 
    0xea: REVERT ve7(0x0), ve7(0x0)

    Begin block 0xeb
    prev=[0xe0], succ=[0x335]
    =================================
    0xec: vec(0x1a6b6) = CONST 
    0xef: vef(0x335) = CONST 
    0xf2: JUMP vef(0x335)

    Begin block 0x335
    prev=[0xeb], succ=[0x1a6b6]
    =================================
    0x336: v336(0x6) = CONST 
    0x338: v338 = SLOAD v336(0x6)
    0x33a: JUMP vec(0x1a6b6)

    Begin block 0x1a6b6
    prev=[0x335], succ=[]
    =================================
    0x1a6b7: v1a6b7(0x40) = CONST 
    0x1a6b9: v1a6b9 = MLOAD v1a6b7(0x40)
    0x1a6bc: MSTORE v1a6b9, v338
    0x1a6bd: v1a6bd(0x20) = CONST 
    0x1a6bf: v1a6bf = ADD v1a6bd(0x20), v1a6b9
    0x1a6c0: v1a6c0(0x40) = CONST 
    0x1a6c2: v1a6c2 = MLOAD v1a6c0(0x40)
    0x1a6c5: v1a6c5 = SUB v1a6bf, v1a6c2
    0x1a6c7: RETURN v1a6c2, v1a6c5

}

