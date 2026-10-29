// ---- Gigahorse recovered facts ----
// Contract: b04_contract_107
// Public functions (20):
//   FREE_SUPPLY()  [0x9858cf19]
//   INITIAL_SUPPLY()  [0x2ff2e9dc]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   decr()  [0xd9f2ac8a]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   name()  [0x6fdde03]
//   nextFreeCount()  [0xc1d9e273]
//   owner()  [0x8da5cb5b]
//   renounceOwnership()  [0x715018a6]
//   safeWithdrawal(uint256)  [0x5f56b6fe]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (6 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (6):
//   decreaseApproval(address,uint256) guarded by 0x2
//   fallback() guarded by 0x0
//   fallback() guarded by 0x5
//   renounceOwnership() guarded by stor0x3_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x0
//   transferFrom(address,address,uint256) guarded by 0x2
//   transferOwnership(address) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x28f28]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1c728: v1c728(0x28f28) = CONST 
    0x1c748: JUMPI v1c728(0x28f28), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x29928]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1d128: v1d128(0x29928) = CONST 
    0x1d148: JUMPI v1d128(0x29928), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2a328]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1db28: v1db28(0x2a328) = CONST 
    0x1db48: JUMPI v1db28(0x2a328), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2ad28]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1e528: v1e528(0x2ad28) = CONST 
    0x1e548: JUMPI v1e528(0x2ad28), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2b728]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1ef28: v1ef28(0x2b728) = CONST 
    0x1ef48: JUMPI v1ef28(0x2b728), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2c128]
    =================================
    0x63: v63(0x2ff2e9dc) = CONST 
    0x68: v68 = EQ v63(0x2ff2e9dc), v35
    0x1f928: v1f928(0x2c128) = CONST 
    0x1f948: JUMPI v1f928(0x2c128), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2cb28]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x20328: v20328(0x2cb28) = CONST 
    0x20348: JUMPI v20328(0x2cb28), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2d528]
    =================================
    0x79: v79(0x5f56b6fe) = CONST 
    0x7e: v7e = EQ v79(0x5f56b6fe), v35
    0x20d28: v20d28(0x2d528) = CONST 
    0x20d48: JUMPI v20d28(0x2d528), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2df28]
    =================================
    0x84: v84(0x66188463) = CONST 
    0x89: v89 = EQ v84(0x66188463), v35
    0x21728: v21728(0x2df28) = CONST 
    0x21748: JUMPI v21728(0x2df28), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2e928]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x22128: v22128(0x2e928) = CONST 
    0x22148: JUMPI v22128(0x2e928), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2f328]
    =================================
    0x9a: v9a(0x715018a6) = CONST 
    0x9f: v9f = EQ v9a(0x715018a6), v35
    0x22b28: v22b28(0x2f328) = CONST 
    0x22b48: JUMPI v22b28(0x2f328), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2fd28]
    =================================
    0xa5: va5(0x8da5cb5b) = CONST 
    0xaa: vaa = EQ va5(0x8da5cb5b), v35
    0x23528: v23528(0x2fd28) = CONST 
    0x23548: JUMPI v23528(0x2fd28), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x30728]
    =================================
    0xb0: vb0(0x95d89b41) = CONST 
    0xb5: vb5 = EQ vb0(0x95d89b41), v35
    0x23f28: v23f28(0x30728) = CONST 
    0x23f48: JUMPI v23f28(0x30728), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x31128]
    =================================
    0xbb: vbb(0x9858cf19) = CONST 
    0xc0: vc0 = EQ vbb(0x9858cf19), v35
    0x24928: v24928(0x31128) = CONST 
    0x24948: JUMPI v24928(0x31128), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x31b28]
    =================================
    0xc6: vc6(0xa9059cbb) = CONST 
    0xcb: vcb = EQ vc6(0xa9059cbb), v35
    0x25328: v25328(0x31b28) = CONST 
    0x25348: JUMPI v25328(0x31b28), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x32528]
    =================================
    0xd1: vd1(0xc1d9e273) = CONST 
    0xd6: vd6 = EQ vd1(0xc1d9e273), v35
    0x25d28: v25d28(0x32528) = CONST 
    0x25d48: JUMPI v25d28(0x32528), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x32f28]
    =================================
    0xdc: vdc(0xd73dd623) = CONST 
    0xe1: ve1 = EQ vdc(0xd73dd623), v35
    0x26728: v26728(0x32f28) = CONST 
    0x26748: JUMPI v26728(0x32f28), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x33928]
    =================================
    0xe7: ve7(0xd9f2ac8a) = CONST 
    0xec: vec = EQ ve7(0xd9f2ac8a), v35
    0x27128: v27128(0x33928) = CONST 
    0x27148: JUMPI v27128(0x33928), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x34328]
    =================================
    0xf2: vf2(0xdd62ed3e) = CONST 
    0xf7: vf7 = EQ vf2(0xdd62ed3e), v35
    0x27b28: v27b28(0x34328) = CONST 
    0x27b48: JUMPI v27b28(0x34328), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x28f28, 0x34d28]
    =================================
    0xfd: vfd(0xf2fde38b) = CONST 
    0x102: v102 = EQ vfd(0xf2fde38b), v35
    0x28528: v28528(0x34d28) = CONST 
    0x28548: JUMPI v28528(0x34d28), v102

    Begin block 0x28f28
    prev=[0x0, 0xfc], succ=[]
    =================================
    0x28f48: v28f48(0x107) = CONST 
    0x28f68: CALLPRIVATE v28f48(0x107)

    Begin block 0x34d28
    prev=[0xfc], succ=[]
    =================================
    0x34d48: v34d48(0x70d) = CONST 
    0x34d68: CALLPRIVATE v34d48(0x70d)

    Begin block 0x34328
    prev=[0xf1], succ=[]
    =================================
    0x34348: v34348(0x6a1) = CONST 
    0x34368: CALLPRIVATE v34348(0x6a1)

    Begin block 0x33928
    prev=[0xe6], succ=[]
    =================================
    0x33948: v33948(0x678) = CONST 
    0x33968: CALLPRIVATE v33948(0x678)

    Begin block 0x32f28
    prev=[0xdb], succ=[]
    =================================
    0x32f48: v32f48(0x61e) = CONST 
    0x32f68: CALLPRIVATE v32f48(0x61e)

    Begin block 0x32528
    prev=[0xd0], succ=[]
    =================================
    0x32548: v32548(0x5f5) = CONST 
    0x32568: CALLPRIVATE v32548(0x5f5)

    Begin block 0x31b28
    prev=[0xc5], succ=[]
    =================================
    0x31b48: v31b48(0x59b) = CONST 
    0x31b68: CALLPRIVATE v31b48(0x59b)

    Begin block 0x31128
    prev=[0xba], succ=[]
    =================================
    0x31148: v31148(0x572) = CONST 
    0x31168: CALLPRIVATE v31148(0x572)

    Begin block 0x30728
    prev=[0xaf], succ=[]
    =================================
    0x30748: v30748(0x4e4) = CONST 
    0x30768: CALLPRIVATE v30748(0x4e4)

    Begin block 0x2fd28
    prev=[0xa4], succ=[]
    =================================
    0x2fd48: v2fd48(0x48f) = CONST 
    0x2fd68: CALLPRIVATE v2fd48(0x48f)

    Begin block 0x2f328
    prev=[0x99], succ=[]
    =================================
    0x2f348: v2f348(0x47a) = CONST 
    0x2f368: CALLPRIVATE v2f348(0x47a)

    Begin block 0x2e928
    prev=[0x8e], succ=[]
    =================================
    0x2e948: v2e948(0x42d) = CONST 
    0x2e968: CALLPRIVATE v2e948(0x42d)

    Begin block 0x2df28
    prev=[0x83], succ=[]
    =================================
    0x2df48: v2df48(0x3d3) = CONST 
    0x2df68: CALLPRIVATE v2df48(0x3d3)

    Begin block 0x2d528
    prev=[0x78], succ=[]
    =================================
    0x2d548: v2d548(0x3b0) = CONST 
    0x2d568: CALLPRIVATE v2d548(0x3b0)

    Begin block 0x2cb28
    prev=[0x6d], succ=[]
    =================================
    0x2cb48: v2cb48(0x381) = CONST 
    0x2cb68: CALLPRIVATE v2cb48(0x381)

    Begin block 0x2c128
    prev=[0x62], succ=[]
    =================================
    0x2c148: v2c148(0x358) = CONST 
    0x2c168: CALLPRIVATE v2c148(0x358)

    Begin block 0x2b728
    prev=[0x57], succ=[]
    =================================
    0x2b748: v2b748(0x2df) = CONST 
    0x2b768: CALLPRIVATE v2b748(0x2df)

    Begin block 0x2ad28
    prev=[0x4c], succ=[]
    =================================
    0x2ad48: v2ad48(0x2b6) = CONST 
    0x2ad68: CALLPRIVATE v2ad48(0x2b6)

    Begin block 0x2a328
    prev=[0x41], succ=[]
    =================================
    0x2a348: v2a348(0x25c) = CONST 
    0x2a368: CALLPRIVATE v2a348(0x25c)

    Begin block 0x29928
    prev=[0xd], succ=[]
    =================================
    0x29948: v29948(0x1ce) = CONST 
    0x29968: CALLPRIVATE v29948(0x1ce)

}

function fallback()() public {
    Begin block 0x107
    prev=[], succ=[0x15b, 0x1cc]
    =================================
    0x108: v108(0x5) = CONST 
    0x10a: v10a(0x0) = CONST 
    0x10c: v10c = CALLER 
    0x10d: v10d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122: v122 = AND v10d(0xffffffffffffffffffffffffffffffffffffffff), v10c
    0x123: v123(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138: v138 = AND v123(0xffffffffffffffffffffffffffffffffffffffff), v122
    0x13a: MSTORE v10a(0x0), v138
    0x13b: v13b(0x20) = CONST 
    0x13d: v13d(0x20) = ADD v13b(0x20), v10a(0x0)
    0x140: MSTORE v13d(0x20), v108(0x5)
    0x141: v141(0x20) = CONST 
    0x143: v143(0x40) = ADD v141(0x20), v13d(0x20)
    0x144: v144(0x0) = CONST 
    0x146: v146 = SHA3 v144(0x0), v143(0x40)
    0x147: v147(0x0) = CONST 
    0x14a: v14a = SLOAD v146
    0x14c: v14c(0x100) = CONST 
    0x14f: v14f(0x1) = EXP v14c(0x100), v147(0x0)
    0x151: v151 = DIV v14a, v14f(0x1)
    0x152: v152(0xff) = CONST 
    0x154: v154 = AND v152(0xff), v151
    0x155: v155 = ISZERO v154
    0x156: v156 = ISZERO v155
    0x157: v157(0x1cc) = CONST 
    0x15a: JUMPI v157(0x1cc), v156

    Begin block 0x15b
    prev=[0x107], succ=[0x746]
    =================================
    0x15b: v15b(0x1) = CONST 
    0x15d: v15d(0x5) = CONST 
    0x15f: v15f(0x0) = CONST 
    0x161: v161 = CALLER 
    0x162: v162(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177: v177 = AND v162(0xffffffffffffffffffffffffffffffffffffffff), v161
    0x178: v178(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d: v18d = AND v178(0xffffffffffffffffffffffffffffffffffffffff), v177
    0x18f: MSTORE v15f(0x0), v18d
    0x190: v190(0x20) = CONST 
    0x192: v192(0x20) = ADD v190(0x20), v15f(0x0)
    0x195: MSTORE v192(0x20), v15d(0x5)
    0x196: v196(0x20) = CONST 
    0x198: v198(0x40) = ADD v196(0x20), v192(0x20)
    0x199: v199(0x0) = CONST 
    0x19b: v19b = SHA3 v199(0x0), v198(0x40)
    0x19c: v19c(0x0) = CONST 
    0x19e: v19e(0x100) = CONST 
    0x1a1: v1a1(0x1) = EXP v19e(0x100), v19c(0x0)
    0x1a3: v1a3 = SLOAD v19b
    0x1a5: v1a5(0xff) = CONST 
    0x1a7: v1a7(0xff) = MUL v1a5(0xff), v1a1(0x1)
    0x1a8: v1a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1a7(0xff)
    0x1a9: v1a9 = AND v1a8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1a3
    0x1ac: v1ac(0x0) = ISZERO v15b(0x1)
    0x1ad: v1ad(0x1) = ISZERO v1ac(0x0)
    0x1ae: v1ae(0x1) = MUL v1ad(0x1), v1a1(0x1)
    0x1af: v1af = OR v1ae(0x1), v1a9
    0x1b1: SSTORE v19b, v1af
    0x1b3: v1b3(0x1bf) = CONST 
    0x1b6: v1b6 = ADDRESS 
    0x1b7: v1b7 = CALLER 
    0x1b8: v1b8(0x4) = CONST 
    0x1ba: v1ba = SLOAD v1b8(0x4)
    0x1bb: v1bb(0x746) = CONST 
    0x1be: JUMP v1bb(0x746)

    Begin block 0x746
    prev=[0x15b], succ=[0x78f, 0x793]
    =================================
    0x748: v748(0x0) = CONST 
    0x74c: v74c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x761: v761 = AND v74c(0xffffffffffffffffffffffffffffffffffffffff), v1b6
    0x762: v762(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x777: v777 = AND v762(0xffffffffffffffffffffffffffffffffffffffff), v761
    0x779: MSTORE v748(0x0), v777
    0x77a: v77a(0x20) = CONST 
    0x77c: v77c(0x20) = ADD v77a(0x20), v748(0x0)
    0x77f: MSTORE v77c(0x20), v748(0x0)
    0x780: v780(0x20) = CONST 
    0x782: v782(0x40) = ADD v780(0x20), v77c(0x20)
    0x783: v783(0x0) = CONST 
    0x785: v785 = SHA3 v783(0x0), v782(0x40)
    0x786: v786 = SLOAD v785
    0x787: v787 = LT v786, v1ba
    0x788: v788 = ISZERO v787
    0x789: v789 = ISZERO v788
    0x78a: v78a = ISZERO v789
    0x78b: v78b(0x793) = CONST 
    0x78e: JUMPI v78b(0x793), v78a

    Begin block 0x78f
    prev=[0x746], succ=[]
    =================================
    0x78f: v78f(0x0) = CONST 
    0x792: REVERT v78f(0x0), v78f(0x0)

    Begin block 0x793
    prev=[0x746], succ=[0x81b, 0x81f]
    =================================
    0x794: v794(0x0) = CONST 
    0x798: v798(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ad: v7ad = AND v798(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c3: v7c3 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7ad
    0x7c5: MSTORE v794(0x0), v7c3
    0x7c6: v7c6(0x20) = CONST 
    0x7c8: v7c8(0x20) = ADD v7c6(0x20), v794(0x0)
    0x7cb: MSTORE v7c8(0x20), v794(0x0)
    0x7cc: v7cc(0x20) = CONST 
    0x7ce: v7ce(0x40) = ADD v7cc(0x20), v7c8(0x20)
    0x7cf: v7cf(0x0) = CONST 
    0x7d1: v7d1 = SHA3 v7cf(0x0), v7ce(0x40)
    0x7d2: v7d2 = SLOAD v7d1
    0x7d4: v7d4(0x0) = CONST 
    0x7d8: v7d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ed: v7ed = AND v7d8(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x7ee: v7ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x803: v803 = AND v7ee(0xffffffffffffffffffffffffffffffffffffffff), v7ed
    0x805: MSTORE v7d4(0x0), v803
    0x806: v806(0x20) = CONST 
    0x808: v808(0x20) = ADD v806(0x20), v7d4(0x0)
    0x80b: MSTORE v808(0x20), v7d4(0x0)
    0x80c: v80c(0x20) = CONST 
    0x80e: v80e(0x40) = ADD v80c(0x20), v808(0x20)
    0x80f: v80f(0x0) = CONST 
    0x811: v811 = SHA3 v80f(0x0), v80e(0x40)
    0x812: v812 = SLOAD v811
    0x813: v813 = ADD v812, v1ba
    0x814: v814 = GT v813, v7d2
    0x815: v815 = ISZERO v814
    0x816: v816 = ISZERO v815
    0x817: v817(0x81f) = CONST 
    0x81a: JUMPI v817(0x81f), v816

    Begin block 0x81b
    prev=[0x793], succ=[]
    =================================
    0x81b: v81b(0x0) = CONST 
    0x81e: REVERT v81b(0x0), v81b(0x0)

    Begin block 0x81f
    prev=[0x793], succ=[0x870]
    =================================
    0x820: v820(0x870) = CONST 
    0x824: v824(0x0) = CONST 
    0x828: v828(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x83d: v83d = AND v828(0xffffffffffffffffffffffffffffffffffffffff), v1b6
    0x83e: v83e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x853: v853 = AND v83e(0xffffffffffffffffffffffffffffffffffffffff), v83d
    0x855: MSTORE v824(0x0), v853
    0x856: v856(0x20) = CONST 
    0x858: v858(0x20) = ADD v856(0x20), v824(0x0)
    0x85b: MSTORE v858(0x20), v824(0x0)
    0x85c: v85c(0x20) = CONST 
    0x85e: v85e(0x40) = ADD v85c(0x20), v858(0x20)
    0x85f: v85f(0x0) = CONST 
    0x861: v861 = SHA3 v85f(0x0), v85e(0x40)
    0x862: v862 = SLOAD v861
    0x863: v863(0x1a50) = CONST 
    0x869: v869(0xffffffff) = CONST 
    0x86e: v86e(0x1a50) = AND v869(0xffffffff), v863(0x1a50)
    0x86f: v86f_0 = CALLPRIVATE v86e(0x1a50), v1ba, v862, v820(0x870)

    Begin block 0x870
    prev=[0x81f], succ=[0x903]
    =================================
    0x871: v871(0x0) = CONST 
    0x875: v875(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88a: v88a = AND v875(0xffffffffffffffffffffffffffffffffffffffff), v1b6
    0x88b: v88b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a0: v8a0 = AND v88b(0xffffffffffffffffffffffffffffffffffffffff), v88a
    0x8a2: MSTORE v871(0x0), v8a0
    0x8a3: v8a3(0x20) = CONST 
    0x8a5: v8a5(0x20) = ADD v8a3(0x20), v871(0x0)
    0x8a8: MSTORE v8a5(0x20), v871(0x0)
    0x8a9: v8a9(0x20) = CONST 
    0x8ab: v8ab(0x40) = ADD v8a9(0x20), v8a5(0x20)
    0x8ac: v8ac(0x0) = CONST 
    0x8ae: v8ae = SHA3 v8ac(0x0), v8ab(0x40)
    0x8b1: SSTORE v8ae, v86f_0
    0x8b3: v8b3(0x903) = CONST 
    0x8b7: v8b7(0x0) = CONST 
    0x8bb: v8bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d0: v8d0 = AND v8bb(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x8d1: v8d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e6: v8e6 = AND v8d1(0xffffffffffffffffffffffffffffffffffffffff), v8d0
    0x8e8: MSTORE v8b7(0x0), v8e6
    0x8e9: v8e9(0x20) = CONST 
    0x8eb: v8eb(0x20) = ADD v8e9(0x20), v8b7(0x0)
    0x8ee: MSTORE v8eb(0x20), v8b7(0x0)
    0x8ef: v8ef(0x20) = CONST 
    0x8f1: v8f1(0x40) = ADD v8ef(0x20), v8eb(0x20)
    0x8f2: v8f2(0x0) = CONST 
    0x8f4: v8f4 = SHA3 v8f2(0x0), v8f1(0x40)
    0x8f5: v8f5 = SLOAD v8f4
    0x8f6: v8f6(0x1a69) = CONST 
    0x8fc: v8fc(0xffffffff) = CONST 
    0x901: v901(0x1a69) = AND v8fc(0xffffffff), v8f6(0x1a69)
    0x902: v902_0 = CALLPRIVATE v901(0x1a69), v1ba, v8f5, v8b3(0x903)

    Begin block 0x903
    prev=[0x870], succ=[0x1bf]
    =================================
    0x904: v904(0x0) = CONST 
    0x908: v908(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91d: v91d = AND v908(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x91e: v91e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x933: v933 = AND v91e(0xffffffffffffffffffffffffffffffffffffffff), v91d
    0x935: MSTORE v904(0x0), v933
    0x936: v936(0x20) = CONST 
    0x938: v938(0x20) = ADD v936(0x20), v904(0x0)
    0x93b: MSTORE v938(0x20), v904(0x0)
    0x93c: v93c(0x20) = CONST 
    0x93e: v93e(0x40) = ADD v93c(0x20), v938(0x20)
    0x93f: v93f(0x0) = CONST 
    0x941: v941 = SHA3 v93f(0x0), v93e(0x40)
    0x944: SSTORE v941, v902_0
    0x947: v947(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95c: v95c = AND v947(0xffffffffffffffffffffffffffffffffffffffff), v1b7
    0x95e: v95e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x973: v973 = AND v95e(0xffffffffffffffffffffffffffffffffffffffff), v1b6
    0x974: v974(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x996: v996(0x40) = CONST 
    0x998: v998 = MLOAD v996(0x40)
    0x99c: MSTORE v998, v1ba
    0x99d: v99d(0x20) = CONST 
    0x99f: v99f = ADD v99d(0x20), v998
    0x9a3: v9a3(0x40) = CONST 
    0x9a5: v9a5 = MLOAD v9a3(0x40)
    0x9a8: v9a8 = SUB v99f, v9a5
    0x9aa: LOG3 v9a5, v9a8, v974(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v973, v95c
    0x9ae: JUMP v1b3(0x1bf)

    Begin block 0x1bf
    prev=[0x903], succ=[0x1cc]
    =================================
    0x1c0: v1c0(0x0) = CONST 
    0x1c2: v1c2(0x4) = CONST 
    0x1c4: v1c4 = SLOAD v1c2(0x4)
    0x1c5: v1c5 = SUB v1c4, v1c0(0x0)
    0x1c6: v1c6(0x4) = CONST 
    0x1ca: SSTORE v1c6(0x4), v1c5
    0x3580: v3580(0x1cc) = CONST 
    0x35a0: JUMP v3580(0x1cc)

    Begin block 0x1cc
    prev=[0x107, 0x1bf], succ=[]
    =================================
    0x1cd: STOP 

}

function 0x1a50(v1a50arg0, v1a50arg1, v1a50arg2) private {
    Begin block 0x1a50
    prev=[], succ=[0x1a5d, 0x1a5e]
    =================================
    0x1a51: v1a51(0x0) = CONST 
    0x1a55: v1a55 = GT v1a50arg0, v1a50arg1
    0x1a56: v1a56 = ISZERO v1a55
    0x1a57: v1a57 = ISZERO v1a56
    0x1a58: v1a58 = ISZERO v1a57
    0x1a59: v1a59(0x1a5e) = CONST 
    0x1a5c: JUMPI v1a59(0x1a5e), v1a58

    Begin block 0x1a5d
    prev=[0x1a50], succ=[]
    =================================
    0x1a5d: THROW 

    Begin block 0x1a5e
    prev=[0x1a50], succ=[]
    =================================
    0x1a61: v1a61 = SUB v1a50arg1, v1a50arg0
    0x1a68: RETURNPRIVATE v1a50arg2, v1a61

}

function 0x1a69(v1a69arg0, v1a69arg1, v1a69arg2) private {
    Begin block 0x1a69
    prev=[], succ=[0x1a7b, 0x1a7c]
    =================================
    0x1a6a: v1a6a(0x0) = CONST 
    0x1a6e: v1a6e = ADD v1a69arg1, v1a69arg0
    0x1a73: v1a73 = LT v1a6e, v1a69arg1
    0x1a74: v1a74 = ISZERO v1a73
    0x1a75: v1a75 = ISZERO v1a74
    0x1a76: v1a76 = ISZERO v1a75
    0x1a77: v1a77(0x1a7c) = CONST 
    0x1a7a: JUMPI v1a77(0x1a7c), v1a76

    Begin block 0x1a7b
    prev=[0x1a69], succ=[]
    =================================
    0x1a7b: THROW 

    Begin block 0x1a7c
    prev=[0x1a69], succ=[]
    =================================
    0x1a84: RETURNPRIVATE v1a69arg2, v1a6e

}

function name()() public {
    Begin block 0x1ce
    prev=[], succ=[0x1d5, 0x1d9]
    =================================
    0x1cf: v1cf = CALLVALUE 
    0x1d0: v1d0 = ISZERO v1cf
    0x1d1: v1d1(0x1d9) = CONST 
    0x1d4: JUMPI v1d1(0x1d9), v1d0

    Begin block 0x1d5
    prev=[0x1ce], succ=[]
    =================================
    0x1d5: v1d5(0x0) = CONST 
    0x1d8: REVERT v1d5(0x0), v1d5(0x0)

    Begin block 0x1d9
    prev=[0x1ce], succ=[0x9af]
    =================================
    0x1da: v1da(0x1e1) = CONST 
    0x1dd: v1dd(0x9af) = CONST 
    0x1e0: JUMP v1dd(0x9af)

    Begin block 0x9af
    prev=[0x1d9], succ=[0x1e1]
    =================================
    0x9b0: v9b0(0x40) = CONST 
    0x9b3: v9b3 = MLOAD v9b0(0x40)
    0x9b6: v9b6 = ADD v9b3, v9b0(0x40)
    0x9b7: v9b7(0x40) = CONST 
    0x9b9: MSTORE v9b7(0x40), v9b6
    0x9bb: v9bb(0x8) = CONST 
    0x9be: MSTORE v9b3, v9bb(0x8)
    0x9bf: v9bf(0x20) = CONST 
    0x9c1: v9c1 = ADD v9bf(0x20), v9b3
    0x9c2: v9c2(0x43546f6b656e4742000000000000000000000000000000000000000000000000) = CONST 
    0x9e4: MSTORE v9c1, v9c2(0x43546f6b656e4742000000000000000000000000000000000000000000000000)
    0x9e7: JUMP v1da(0x1e1)

    Begin block 0x1e1
    prev=[0x9af], succ=[0x206]
    =================================
    0x1e2: v1e2(0x40) = CONST 
    0x1e4: v1e4 = MLOAD v1e2(0x40)
    0x1e7: v1e7(0x20) = CONST 
    0x1e9: v1e9 = ADD v1e7(0x20), v1e4
    0x1ec: v1ec = SUB v1e9, v1e4
    0x1ee: MSTORE v1e4, v1ec
    0x1f2: v1f2 = MLOAD v9b3
    0x1f4: MSTORE v1e9, v1f2
    0x1f5: v1f5(0x20) = CONST 
    0x1f7: v1f7 = ADD v1f5(0x20), v1e9
    0x1fb: v1fb = MLOAD v9b3
    0x1fd: v1fd(0x20) = CONST 
    0x1ff: v1ff = ADD v1fd(0x20), v9b3
    0x204: v204(0x0) = CONST 
    0x3f80: v3f80(0x206) = CONST 
    0x3fa0: JUMP v3f80(0x206)

    Begin block 0x206
    prev=[0x1e1, 0x20f], succ=[0x20f, 0x221]
    =================================
    0x206_0x0: v206_0 = PHI v204(0x0), v21a
    0x209: v209 = LT v206_0, v1fb
    0x20a: v20a = ISZERO v209
    0x20b: v20b(0x221) = CONST 
    0x20e: JUMPI v20b(0x221), v20a

    Begin block 0x20f
    prev=[0x206], succ=[0x206]
    =================================
    0x20f_0x0: v20f_0 = PHI v204(0x0), v21a
    0x211: v211 = ADD v1ff, v20f_0
    0x212: v212 = MLOAD v211
    0x215: v215 = ADD v1f7, v20f_0
    0x216: MSTORE v215, v212
    0x217: v217(0x20) = CONST 
    0x21a: v21a = ADD v20f_0, v217(0x20)
    0x21d: v21d(0x206) = CONST 
    0x220: JUMP v21d(0x206)

    Begin block 0x221
    prev=[0x206], succ=[0x235, 0x24e]
    =================================
    0x22a: v22a = ADD v1fb, v1f7
    0x22c: v22c(0x1f) = CONST 
    0x22e: v22e = AND v22c(0x1f), v1fb
    0x230: v230 = ISZERO v22e
    0x231: v231(0x24e) = CONST 
    0x234: JUMPI v231(0x24e), v230

    Begin block 0x235
    prev=[0x221], succ=[0x24e]
    =================================
    0x237: v237 = SUB v22a, v22e
    0x239: v239 = MLOAD v237
    0x23a: v23a(0x1) = CONST 
    0x23d: v23d(0x20) = CONST 
    0x23f: v23f = SUB v23d(0x20), v22e
    0x240: v240(0x100) = CONST 
    0x243: v243 = EXP v240(0x100), v23f
    0x244: v244 = SUB v243, v23a(0x1)
    0x245: v245 = NOT v244
    0x246: v246 = AND v245, v239
    0x248: MSTORE v237, v246
    0x249: v249(0x20) = CONST 
    0x24b: v24b = ADD v249(0x20), v237
    0x4980: v4980(0x24e) = CONST 
    0x49a0: JUMP v4980(0x24e)

    Begin block 0x24e
    prev=[0x221, 0x235], succ=[]
    =================================
    0x24e_0x1: v24e_1 = PHI v22a, v24b
    0x254: v254(0x40) = CONST 
    0x256: v256 = MLOAD v254(0x40)
    0x259: v259 = SUB v24e_1, v256
    0x25b: RETURN v256, v259

}

function approve(address,uint256)() public {
    Begin block 0x25c
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25d: v25d = CALLVALUE 
    0x25e: v25e = ISZERO v25d
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25c], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25c], succ=[0x9e8]
    =================================
    0x268: v268(0x29c) = CONST 
    0x26b: v26b(0x4) = CONST 
    0x26f: v26f = CALLDATALOAD v26b(0x4)
    0x270: v270(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x285: v285 = AND v270(0xffffffffffffffffffffffffffffffffffffffff), v26f
    0x287: v287(0x20) = CONST 
    0x289: v289(0x24) = ADD v287(0x20), v26b(0x4)
    0x28e: v28e = CALLDATALOAD v289(0x24)
    0x290: v290(0x20) = CONST 
    0x292: v292(0x44) = ADD v290(0x20), v289(0x24)
    0x298: v298(0x9e8) = CONST 
    0x29b: JUMP v298(0x9e8)

    Begin block 0x9e8
    prev=[0x267], succ=[0x29c]
    =================================
    0x9e9: v9e9(0x0) = CONST 
    0x9ec: v9ec(0x2) = CONST 
    0x9ee: v9ee(0x0) = CONST 
    0x9f0: v9f0 = CALLER 
    0x9f1: v9f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa06: va06 = AND v9f1(0xffffffffffffffffffffffffffffffffffffffff), v9f0
    0xa07: va07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1c: va1c = AND va07(0xffffffffffffffffffffffffffffffffffffffff), va06
    0xa1e: MSTORE v9ee(0x0), va1c
    0xa1f: va1f(0x20) = CONST 
    0xa21: va21(0x20) = ADD va1f(0x20), v9ee(0x0)
    0xa24: MSTORE va21(0x20), v9ec(0x2)
    0xa25: va25(0x20) = CONST 
    0xa27: va27(0x40) = ADD va25(0x20), va21(0x20)
    0xa28: va28(0x0) = CONST 
    0xa2a: va2a = SHA3 va28(0x0), va27(0x40)
    0xa2b: va2b(0x0) = CONST 
    0xa2e: va2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa43: va43 = AND va2e(0xffffffffffffffffffffffffffffffffffffffff), v285
    0xa44: va44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa59: va59 = AND va44(0xffffffffffffffffffffffffffffffffffffffff), va43
    0xa5b: MSTORE va2b(0x0), va59
    0xa5c: va5c(0x20) = CONST 
    0xa5e: va5e(0x20) = ADD va5c(0x20), va2b(0x0)
    0xa61: MSTORE va5e(0x20), va2a
    0xa62: va62(0x20) = CONST 
    0xa64: va64(0x40) = ADD va62(0x20), va5e(0x20)
    0xa65: va65(0x0) = CONST 
    0xa67: va67 = SHA3 va65(0x0), va64(0x40)
    0xa6a: SSTORE va67, v28e
    0xa6d: va6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa82: va82 = AND va6d(0xffffffffffffffffffffffffffffffffffffffff), v285
    0xa83: va83 = CALLER 
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa99: va99 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), va83
    0xa9a: va9a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xabc: vabc(0x40) = CONST 
    0xabe: vabe = MLOAD vabc(0x40)
    0xac2: MSTORE vabe, v28e
    0xac3: vac3(0x20) = CONST 
    0xac5: vac5 = ADD vac3(0x20), vabe
    0xac9: vac9(0x40) = CONST 
    0xacb: vacb = MLOAD vac9(0x40)
    0xace: vace = SUB vac5, vacb
    0xad0: LOG3 vacb, vace, va9a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va99, va82
    0xad1: vad1(0x1) = CONST 
    0xad9: JUMP v268(0x29c)

    Begin block 0x29c
    prev=[0x9e8], succ=[]
    =================================
    0x29d: v29d(0x40) = CONST 
    0x29f: v29f = MLOAD v29d(0x40)
    0x2a2: v2a2 = ISZERO vad1(0x1)
    0x2a3: v2a3 = ISZERO v2a2
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5 = ISZERO v2a4
    0x2a7: MSTORE v29f, v2a5
    0x2a8: v2a8(0x20) = CONST 
    0x2aa: v2aa = ADD v2a8(0x20), v29f
    0x2ae: v2ae(0x40) = CONST 
    0x2b0: v2b0 = MLOAD v2ae(0x40)
    0x2b3: v2b3 = SUB v2aa, v2b0
    0x2b5: RETURN v2b0, v2b3

}

function totalSupply()() public {
    Begin block 0x2b6
    prev=[], succ=[0x2bd, 0x2c1]
    =================================
    0x2b7: v2b7 = CALLVALUE 
    0x2b8: v2b8 = ISZERO v2b7
    0x2b9: v2b9(0x2c1) = CONST 
    0x2bc: JUMPI v2b9(0x2c1), v2b8

    Begin block 0x2bd
    prev=[0x2b6], succ=[]
    =================================
    0x2bd: v2bd(0x0) = CONST 
    0x2c0: REVERT v2bd(0x0), v2bd(0x0)

    Begin block 0x2c1
    prev=[0x2b6], succ=[0xada]
    =================================
    0x2c2: v2c2(0x2c9) = CONST 
    0x2c5: v2c5(0xada) = CONST 
    0x2c8: JUMP v2c5(0xada)

    Begin block 0xada
    prev=[0x2c1], succ=[0x2c9]
    =================================
    0xadb: vadb(0x0) = CONST 
    0xadd: vadd(0x1) = CONST 
    0xadf: vadf = SLOAD vadd(0x1)
    0xae3: JUMP v2c2(0x2c9)

    Begin block 0x2c9
    prev=[0xada], succ=[]
    =================================
    0x2ca: v2ca(0x40) = CONST 
    0x2cc: v2cc = MLOAD v2ca(0x40)
    0x2d0: MSTORE v2cc, vadf
    0x2d1: v2d1(0x20) = CONST 
    0x2d3: v2d3 = ADD v2d1(0x20), v2cc
    0x2d7: v2d7(0x40) = CONST 
    0x2d9: v2d9 = MLOAD v2d7(0x40)
    0x2dc: v2dc = SUB v2d3, v2d9
    0x2de: RETURN v2d9, v2dc

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2df
    prev=[], succ=[0x2e6, 0x2ea]
    =================================
    0x2e0: v2e0 = CALLVALUE 
    0x2e1: v2e1 = ISZERO v2e0
    0x2e2: v2e2(0x2ea) = CONST 
    0x2e5: JUMPI v2e2(0x2ea), v2e1

    Begin block 0x2e6
    prev=[0x2df], succ=[]
    =================================
    0x2e6: v2e6(0x0) = CONST 
    0x2e9: REVERT v2e6(0x0), v2e6(0x0)

    Begin block 0x2ea
    prev=[0x2df], succ=[0xae4]
    =================================
    0x2eb: v2eb(0x33e) = CONST 
    0x2ee: v2ee(0x4) = CONST 
    0x2f2: v2f2 = CALLDATALOAD v2ee(0x4)
    0x2f3: v2f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x308: v308 = AND v2f3(0xffffffffffffffffffffffffffffffffffffffff), v2f2
    0x30a: v30a(0x20) = CONST 
    0x30c: v30c(0x24) = ADD v30a(0x20), v2ee(0x4)
    0x311: v311 = CALLDATALOAD v30c(0x24)
    0x312: v312(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x327: v327 = AND v312(0xffffffffffffffffffffffffffffffffffffffff), v311
    0x329: v329(0x20) = CONST 
    0x32b: v32b(0x44) = ADD v329(0x20), v30c(0x24)
    0x330: v330 = CALLDATALOAD v32b(0x44)
    0x332: v332(0x20) = CONST 
    0x334: v334(0x64) = ADD v332(0x20), v32b(0x44)
    0x33a: v33a(0xae4) = CONST 
    0x33d: JUMP v33a(0xae4)

    Begin block 0xae4
    prev=[0x2ea], succ=[0xb1d, 0xb21]
    =================================
    0xae5: vae5(0x0) = CONST 
    0xae8: vae8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafd: vafd(0x0) = AND vae8(0xffffffffffffffffffffffffffffffffffffffff), vae5(0x0)
    0xaff: vaff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb14: vb14 = AND vaff(0xffffffffffffffffffffffffffffffffffffffff), v327
    0xb15: vb15 = EQ vb14, vafd(0x0)
    0xb16: vb16 = ISZERO vb15
    0xb17: vb17 = ISZERO vb16
    0xb18: vb18 = ISZERO vb17
    0xb19: vb19(0xb21) = CONST 
    0xb1c: JUMPI vb19(0xb21), vb18

    Begin block 0xb1d
    prev=[0xae4], succ=[]
    =================================
    0xb1d: vb1d(0x0) = CONST 
    0xb20: REVERT vb1d(0x0), vb1d(0x0)

    Begin block 0xb21
    prev=[0xae4], succ=[0xb6a, 0xb6e]
    =================================
    0xb22: vb22(0x0) = CONST 
    0xb26: vb26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3b: vb3b = AND vb26(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xb3c: vb3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb51: vb51 = AND vb3c(0xffffffffffffffffffffffffffffffffffffffff), vb3b
    0xb53: MSTORE vb22(0x0), vb51
    0xb54: vb54(0x20) = CONST 
    0xb56: vb56(0x20) = ADD vb54(0x20), vb22(0x0)
    0xb59: MSTORE vb56(0x20), vb22(0x0)
    0xb5a: vb5a(0x20) = CONST 
    0xb5c: vb5c(0x40) = ADD vb5a(0x20), vb56(0x20)
    0xb5d: vb5d(0x0) = CONST 
    0xb5f: vb5f = SHA3 vb5d(0x0), vb5c(0x40)
    0xb60: vb60 = SLOAD vb5f
    0xb62: vb62 = GT v330, vb60
    0xb63: vb63 = ISZERO vb62
    0xb64: vb64 = ISZERO vb63
    0xb65: vb65 = ISZERO vb64
    0xb66: vb66(0xb6e) = CONST 
    0xb69: JUMPI vb66(0xb6e), vb65

    Begin block 0xb6a
    prev=[0xb21], succ=[]
    =================================
    0xb6a: vb6a(0x0) = CONST 
    0xb6d: REVERT vb6a(0x0), vb6a(0x0)

    Begin block 0xb6e
    prev=[0xb21], succ=[0xbf5, 0xbf9]
    =================================
    0xb6f: vb6f(0x2) = CONST 
    0xb71: vb71(0x0) = CONST 
    0xb74: vb74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb89: vb89 = AND vb74(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xb8a: vb8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9f: vb9f = AND vb8a(0xffffffffffffffffffffffffffffffffffffffff), vb89
    0xba1: MSTORE vb71(0x0), vb9f
    0xba2: vba2(0x20) = CONST 
    0xba4: vba4(0x20) = ADD vba2(0x20), vb71(0x0)
    0xba7: MSTORE vba4(0x20), vb6f(0x2)
    0xba8: vba8(0x20) = CONST 
    0xbaa: vbaa(0x40) = ADD vba8(0x20), vba4(0x20)
    0xbab: vbab(0x0) = CONST 
    0xbad: vbad = SHA3 vbab(0x0), vbaa(0x40)
    0xbae: vbae(0x0) = CONST 
    0xbb0: vbb0 = CALLER 
    0xbb1: vbb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc6: vbc6 = AND vbb1(0xffffffffffffffffffffffffffffffffffffffff), vbb0
    0xbc7: vbc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdc: vbdc = AND vbc7(0xffffffffffffffffffffffffffffffffffffffff), vbc6
    0xbde: MSTORE vbae(0x0), vbdc
    0xbdf: vbdf(0x20) = CONST 
    0xbe1: vbe1(0x20) = ADD vbdf(0x20), vbae(0x0)
    0xbe4: MSTORE vbe1(0x20), vbad
    0xbe5: vbe5(0x20) = CONST 
    0xbe7: vbe7(0x40) = ADD vbe5(0x20), vbe1(0x20)
    0xbe8: vbe8(0x0) = CONST 
    0xbea: vbea = SHA3 vbe8(0x0), vbe7(0x40)
    0xbeb: vbeb = SLOAD vbea
    0xbed: vbed = GT v330, vbeb
    0xbee: vbee = ISZERO vbed
    0xbef: vbef = ISZERO vbee
    0xbf0: vbf0 = ISZERO vbef
    0xbf1: vbf1(0xbf9) = CONST 
    0xbf4: JUMPI vbf1(0xbf9), vbf0

    Begin block 0xbf5
    prev=[0xb6e], succ=[]
    =================================
    0xbf5: vbf5(0x0) = CONST 
    0xbf8: REVERT vbf5(0x0), vbf5(0x0)

    Begin block 0xbf9
    prev=[0xb6e], succ=[0xc4a]
    =================================
    0xbfa: vbfa(0xc4a) = CONST 
    0xbfe: vbfe(0x0) = CONST 
    0xc02: vc02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc17: vc17 = AND vc02(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xc18: vc18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2d: vc2d = AND vc18(0xffffffffffffffffffffffffffffffffffffffff), vc17
    0xc2f: MSTORE vbfe(0x0), vc2d
    0xc30: vc30(0x20) = CONST 
    0xc32: vc32(0x20) = ADD vc30(0x20), vbfe(0x0)
    0xc35: MSTORE vc32(0x20), vbfe(0x0)
    0xc36: vc36(0x20) = CONST 
    0xc38: vc38(0x40) = ADD vc36(0x20), vc32(0x20)
    0xc39: vc39(0x0) = CONST 
    0xc3b: vc3b = SHA3 vc39(0x0), vc38(0x40)
    0xc3c: vc3c = SLOAD vc3b
    0xc3d: vc3d(0x1a50) = CONST 
    0xc43: vc43(0xffffffff) = CONST 
    0xc48: vc48(0x1a50) = AND vc43(0xffffffff), vc3d(0x1a50)
    0xc49: vc49_0 = CALLPRIVATE vc48(0x1a50), v330, vc3c, vbfa(0xc4a)

    Begin block 0xc4a
    prev=[0xbf9], succ=[0xcdd]
    =================================
    0xc4b: vc4b(0x0) = CONST 
    0xc4f: vc4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc64: vc64 = AND vc4f(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xc65: vc65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7a: vc7a = AND vc65(0xffffffffffffffffffffffffffffffffffffffff), vc64
    0xc7c: MSTORE vc4b(0x0), vc7a
    0xc7d: vc7d(0x20) = CONST 
    0xc7f: vc7f(0x20) = ADD vc7d(0x20), vc4b(0x0)
    0xc82: MSTORE vc7f(0x20), vc4b(0x0)
    0xc83: vc83(0x20) = CONST 
    0xc85: vc85(0x40) = ADD vc83(0x20), vc7f(0x20)
    0xc86: vc86(0x0) = CONST 
    0xc88: vc88 = SHA3 vc86(0x0), vc85(0x40)
    0xc8b: SSTORE vc88, vc49_0
    0xc8d: vc8d(0xcdd) = CONST 
    0xc91: vc91(0x0) = CONST 
    0xc95: vc95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcaa: vcaa = AND vc95(0xffffffffffffffffffffffffffffffffffffffff), v327
    0xcab: vcab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc0: vcc0 = AND vcab(0xffffffffffffffffffffffffffffffffffffffff), vcaa
    0xcc2: MSTORE vc91(0x0), vcc0
    0xcc3: vcc3(0x20) = CONST 
    0xcc5: vcc5(0x20) = ADD vcc3(0x20), vc91(0x0)
    0xcc8: MSTORE vcc5(0x20), vc91(0x0)
    0xcc9: vcc9(0x20) = CONST 
    0xccb: vccb(0x40) = ADD vcc9(0x20), vcc5(0x20)
    0xccc: vccc(0x0) = CONST 
    0xcce: vcce = SHA3 vccc(0x0), vccb(0x40)
    0xccf: vccf = SLOAD vcce
    0xcd0: vcd0(0x1a69) = CONST 
    0xcd6: vcd6(0xffffffff) = CONST 
    0xcdb: vcdb(0x1a69) = AND vcd6(0xffffffff), vcd0(0x1a69)
    0xcdc: vcdc_0 = CALLPRIVATE vcdb(0x1a69), v330, vccf, vc8d(0xcdd)

    Begin block 0xcdd
    prev=[0xc4a], succ=[0xdae]
    =================================
    0xcde: vcde(0x0) = CONST 
    0xce2: vce2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf7: vcf7 = AND vce2(0xffffffffffffffffffffffffffffffffffffffff), v327
    0xcf8: vcf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd0d: vd0d = AND vcf8(0xffffffffffffffffffffffffffffffffffffffff), vcf7
    0xd0f: MSTORE vcde(0x0), vd0d
    0xd10: vd10(0x20) = CONST 
    0xd12: vd12(0x20) = ADD vd10(0x20), vcde(0x0)
    0xd15: MSTORE vd12(0x20), vcde(0x0)
    0xd16: vd16(0x20) = CONST 
    0xd18: vd18(0x40) = ADD vd16(0x20), vd12(0x20)
    0xd19: vd19(0x0) = CONST 
    0xd1b: vd1b = SHA3 vd19(0x0), vd18(0x40)
    0xd1e: SSTORE vd1b, vcdc_0
    0xd20: vd20(0xdae) = CONST 
    0xd24: vd24(0x2) = CONST 
    0xd26: vd26(0x0) = CONST 
    0xd29: vd29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3e: vd3e = AND vd29(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xd3f: vd3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd54: vd54 = AND vd3f(0xffffffffffffffffffffffffffffffffffffffff), vd3e
    0xd56: MSTORE vd26(0x0), vd54
    0xd57: vd57(0x20) = CONST 
    0xd59: vd59(0x20) = ADD vd57(0x20), vd26(0x0)
    0xd5c: MSTORE vd59(0x20), vd24(0x2)
    0xd5d: vd5d(0x20) = CONST 
    0xd5f: vd5f(0x40) = ADD vd5d(0x20), vd59(0x20)
    0xd60: vd60(0x0) = CONST 
    0xd62: vd62 = SHA3 vd60(0x0), vd5f(0x40)
    0xd63: vd63(0x0) = CONST 
    0xd65: vd65 = CALLER 
    0xd66: vd66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7b: vd7b = AND vd66(0xffffffffffffffffffffffffffffffffffffffff), vd65
    0xd7c: vd7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd91: vd91 = AND vd7c(0xffffffffffffffffffffffffffffffffffffffff), vd7b
    0xd93: MSTORE vd63(0x0), vd91
    0xd94: vd94(0x20) = CONST 
    0xd96: vd96(0x20) = ADD vd94(0x20), vd63(0x0)
    0xd99: MSTORE vd96(0x20), vd62
    0xd9a: vd9a(0x20) = CONST 
    0xd9c: vd9c(0x40) = ADD vd9a(0x20), vd96(0x20)
    0xd9d: vd9d(0x0) = CONST 
    0xd9f: vd9f = SHA3 vd9d(0x0), vd9c(0x40)
    0xda0: vda0 = SLOAD vd9f
    0xda1: vda1(0x1a50) = CONST 
    0xda7: vda7(0xffffffff) = CONST 
    0xdac: vdac(0x1a50) = AND vda7(0xffffffff), vda1(0x1a50)
    0xdad: vdad_0 = CALLPRIVATE vdac(0x1a50), v330, vda0, vd20(0xdae)

    Begin block 0xdae
    prev=[0xcdd], succ=[0x33e]
    =================================
    0xdaf: vdaf(0x2) = CONST 
    0xdb1: vdb1(0x0) = CONST 
    0xdb4: vdb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc9: vdc9 = AND vdb4(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xdca: vdca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddf: vddf = AND vdca(0xffffffffffffffffffffffffffffffffffffffff), vdc9
    0xde1: MSTORE vdb1(0x0), vddf
    0xde2: vde2(0x20) = CONST 
    0xde4: vde4(0x20) = ADD vde2(0x20), vdb1(0x0)
    0xde7: MSTORE vde4(0x20), vdaf(0x2)
    0xde8: vde8(0x20) = CONST 
    0xdea: vdea(0x40) = ADD vde8(0x20), vde4(0x20)
    0xdeb: vdeb(0x0) = CONST 
    0xded: vded = SHA3 vdeb(0x0), vdea(0x40)
    0xdee: vdee(0x0) = CONST 
    0xdf0: vdf0 = CALLER 
    0xdf1: vdf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe06: ve06 = AND vdf1(0xffffffffffffffffffffffffffffffffffffffff), vdf0
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1c: ve1c = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), ve06
    0xe1e: MSTORE vdee(0x0), ve1c
    0xe1f: ve1f(0x20) = CONST 
    0xe21: ve21(0x20) = ADD ve1f(0x20), vdee(0x0)
    0xe24: MSTORE ve21(0x20), vded
    0xe25: ve25(0x20) = CONST 
    0xe27: ve27(0x40) = ADD ve25(0x20), ve21(0x20)
    0xe28: ve28(0x0) = CONST 
    0xe2a: ve2a = SHA3 ve28(0x0), ve27(0x40)
    0xe2d: SSTORE ve2a, vdad_0
    0xe30: ve30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe45: ve45 = AND ve30(0xffffffffffffffffffffffffffffffffffffffff), v327
    0xe47: ve47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5c: ve5c = AND ve47(0xffffffffffffffffffffffffffffffffffffffff), v308
    0xe5d: ve5d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xe7f: ve7f(0x40) = CONST 
    0xe81: ve81 = MLOAD ve7f(0x40)
    0xe85: MSTORE ve81, v330
    0xe86: ve86(0x20) = CONST 
    0xe88: ve88 = ADD ve86(0x20), ve81
    0xe8c: ve8c(0x40) = CONST 
    0xe8e: ve8e = MLOAD ve8c(0x40)
    0xe91: ve91 = SUB ve88, ve8e
    0xe93: LOG3 ve8e, ve91, ve5d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), ve5c, ve45
    0xe94: ve94(0x1) = CONST 
    0xe9d: JUMP v2eb(0x33e)

    Begin block 0x33e
    prev=[0xdae], succ=[]
    =================================
    0x33f: v33f(0x40) = CONST 
    0x341: v341 = MLOAD v33f(0x40)
    0x344: v344 = ISZERO ve94(0x1)
    0x345: v345 = ISZERO v344
    0x346: v346 = ISZERO v345
    0x347: v347 = ISZERO v346
    0x349: MSTORE v341, v347
    0x34a: v34a(0x20) = CONST 
    0x34c: v34c = ADD v34a(0x20), v341
    0x350: v350(0x40) = CONST 
    0x352: v352 = MLOAD v350(0x40)
    0x355: v355 = SUB v34c, v352
    0x357: RETURN v352, v355

}

function INITIAL_SUPPLY()() public {
    Begin block 0x358
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x359: v359 = CALLVALUE 
    0x35a: v35a = ISZERO v359
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x358], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x358], succ=[0xe9e]
    =================================
    0x364: v364(0x36b) = CONST 
    0x367: v367(0xe9e) = CONST 
    0x36a: JUMP v367(0xe9e)

    Begin block 0xe9e
    prev=[0x363], succ=[0x36b]
    =================================
    0xe9f: ve9f(0x6) = CONST 
    0xea1: vea1(0xff) = CONST 
    0xea3: vea3(0x6) = AND vea1(0xff), ve9f(0x6)
    0xea4: vea4(0xa) = CONST 
    0xea6: vea6(0xf4240) = EXP vea4(0xa), vea3(0x6)
    0xea7: vea7(0x7d2b7500) = CONST 
    0xeac: veac(0x775f05a074000) = MUL vea7(0x7d2b7500), vea6(0xf4240)
    0xeae: JUMP v364(0x36b)

    Begin block 0x36b
    prev=[0xe9e], succ=[]
    =================================
    0x36c: v36c(0x40) = CONST 
    0x36e: v36e = MLOAD v36c(0x40)
    0x372: MSTORE v36e, veac(0x775f05a074000)
    0x373: v373(0x20) = CONST 
    0x375: v375 = ADD v373(0x20), v36e
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37e: v37e = SUB v375, v37b
    0x380: RETURN v37b, v37e

}

function decimals()() public {
    Begin block 0x381
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x382: v382 = CALLVALUE 
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x381], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x381], succ=[0xeaf]
    =================================
    0x38d: v38d(0x394) = CONST 
    0x390: v390(0xeaf) = CONST 
    0x393: JUMP v390(0xeaf)

    Begin block 0xeaf
    prev=[0x38c], succ=[0x394]
    =================================
    0xeb0: veb0(0x6) = CONST 
    0xeb3: JUMP v38d(0x394)

    Begin block 0x394
    prev=[0xeaf], succ=[]
    =================================
    0x395: v395(0x40) = CONST 
    0x397: v397 = MLOAD v395(0x40)
    0x39a: v39a(0xff) = CONST 
    0x39c: v39c = AND v39a(0xff), veb0(0x6)
    0x39d: v39d(0xff) = CONST 
    0x39f: v39f = AND v39d(0xff), v39c
    0x3a1: MSTORE v397, v39f
    0x3a2: v3a2(0x20) = CONST 
    0x3a4: v3a4 = ADD v3a2(0x20), v397
    0x3a8: v3a8(0x40) = CONST 
    0x3aa: v3aa = MLOAD v3a8(0x40)
    0x3ad: v3ad = SUB v3a4, v3aa
    0x3af: RETURN v3aa, v3ad

}

function safeWithdrawal(uint256)() public {
    Begin block 0x3b0
    prev=[], succ=[0x3b7, 0x3bb]
    =================================
    0x3b1: v3b1 = CALLVALUE 
    0x3b2: v3b2 = ISZERO v3b1
    0x3b3: v3b3(0x3bb) = CONST 
    0x3b6: JUMPI v3b3(0x3bb), v3b2

    Begin block 0x3b7
    prev=[0x3b0], succ=[]
    =================================
    0x3b7: v3b7(0x0) = CONST 
    0x3ba: REVERT v3b7(0x0), v3b7(0x0)

    Begin block 0x3bb
    prev=[0x3b0], succ=[0x3d1]
    =================================
    0x3bc: v3bc(0x3d1) = CONST 
    0x3bf: v3bf(0x4) = CONST 
    0x3c3: v3c3 = CALLDATALOAD v3bf(0x4)
    0x3c5: v3c5(0x20) = CONST 
    0x3c7: v3c7(0x24) = ADD v3c5(0x20), v3bf(0x4)
    0x3cd: v3cd(0xeb4) = CONST 
    0x3d0: CALLPRIVATE v3cd(0xeb4), v3c3, v3bc(0x3d1)

    Begin block 0x3d1
    prev=[0x3bb], succ=[]
    =================================
    0x3d2: STOP 

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3d3
    prev=[], succ=[0x3da, 0x3de]
    =================================
    0x3d4: v3d4 = CALLVALUE 
    0x3d5: v3d5 = ISZERO v3d4
    0x3d6: v3d6(0x3de) = CONST 
    0x3d9: JUMPI v3d6(0x3de), v3d5

    Begin block 0x3da
    prev=[0x3d3], succ=[]
    =================================
    0x3da: v3da(0x0) = CONST 
    0x3dd: REVERT v3da(0x0), v3da(0x0)

    Begin block 0x3de
    prev=[0x3d3], succ=[0xffd]
    =================================
    0x3df: v3df(0x413) = CONST 
    0x3e2: v3e2(0x4) = CONST 
    0x3e6: v3e6 = CALLDATALOAD v3e2(0x4)
    0x3e7: v3e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fc: v3fc = AND v3e7(0xffffffffffffffffffffffffffffffffffffffff), v3e6
    0x3fe: v3fe(0x20) = CONST 
    0x400: v400(0x24) = ADD v3fe(0x20), v3e2(0x4)
    0x405: v405 = CALLDATALOAD v400(0x24)
    0x407: v407(0x20) = CONST 
    0x409: v409(0x44) = ADD v407(0x20), v400(0x24)
    0x40f: v40f(0xffd) = CONST 
    0x412: JUMP v40f(0xffd)

    Begin block 0xffd
    prev=[0x3de], succ=[0x1088, 0x110e]
    =================================
    0xffe: vffe(0x0) = CONST 
    0x1001: v1001(0x2) = CONST 
    0x1003: v1003(0x0) = CONST 
    0x1005: v1005 = CALLER 
    0x1006: v1006(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101b: v101b = AND v1006(0xffffffffffffffffffffffffffffffffffffffff), v1005
    0x101c: v101c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1031: v1031 = AND v101c(0xffffffffffffffffffffffffffffffffffffffff), v101b
    0x1033: MSTORE v1003(0x0), v1031
    0x1034: v1034(0x20) = CONST 
    0x1036: v1036(0x20) = ADD v1034(0x20), v1003(0x0)
    0x1039: MSTORE v1036(0x20), v1001(0x2)
    0x103a: v103a(0x20) = CONST 
    0x103c: v103c(0x40) = ADD v103a(0x20), v1036(0x20)
    0x103d: v103d(0x0) = CONST 
    0x103f: v103f = SHA3 v103d(0x0), v103c(0x40)
    0x1040: v1040(0x0) = CONST 
    0x1043: v1043(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1058: v1058 = AND v1043(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x1059: v1059(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106e: v106e = AND v1059(0xffffffffffffffffffffffffffffffffffffffff), v1058
    0x1070: MSTORE v1040(0x0), v106e
    0x1071: v1071(0x20) = CONST 
    0x1073: v1073(0x20) = ADD v1071(0x20), v1040(0x0)
    0x1076: MSTORE v1073(0x20), v103f
    0x1077: v1077(0x20) = CONST 
    0x1079: v1079(0x40) = ADD v1077(0x20), v1073(0x20)
    0x107a: v107a(0x0) = CONST 
    0x107c: v107c = SHA3 v107a(0x0), v1079(0x40)
    0x107d: v107d = SLOAD v107c
    0x1082: v1082 = GT v405, v107d
    0x1083: v1083 = ISZERO v1082
    0x1084: v1084(0x110e) = CONST 
    0x1087: JUMPI v1084(0x110e), v1083

    Begin block 0x1088
    prev=[0xffd], succ=[0x11a2]
    =================================
    0x1088: v1088(0x0) = CONST 
    0x108a: v108a(0x2) = CONST 
    0x108c: v108c(0x0) = CONST 
    0x108e: v108e = CALLER 
    0x108f: v108f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a4: v10a4 = AND v108f(0xffffffffffffffffffffffffffffffffffffffff), v108e
    0x10a5: v10a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ba: v10ba = AND v10a5(0xffffffffffffffffffffffffffffffffffffffff), v10a4
    0x10bc: MSTORE v108c(0x0), v10ba
    0x10bd: v10bd(0x20) = CONST 
    0x10bf: v10bf(0x20) = ADD v10bd(0x20), v108c(0x0)
    0x10c2: MSTORE v10bf(0x20), v108a(0x2)
    0x10c3: v10c3(0x20) = CONST 
    0x10c5: v10c5(0x40) = ADD v10c3(0x20), v10bf(0x20)
    0x10c6: v10c6(0x0) = CONST 
    0x10c8: v10c8 = SHA3 v10c6(0x0), v10c5(0x40)
    0x10c9: v10c9(0x0) = CONST 
    0x10cc: v10cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e1: v10e1 = AND v10cc(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x10e2: v10e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f7: v10f7 = AND v10e2(0xffffffffffffffffffffffffffffffffffffffff), v10e1
    0x10f9: MSTORE v10c9(0x0), v10f7
    0x10fa: v10fa(0x20) = CONST 
    0x10fc: v10fc(0x20) = ADD v10fa(0x20), v10c9(0x0)
    0x10ff: MSTORE v10fc(0x20), v10c8
    0x1100: v1100(0x20) = CONST 
    0x1102: v1102(0x40) = ADD v1100(0x20), v10fc(0x20)
    0x1103: v1103(0x0) = CONST 
    0x1105: v1105 = SHA3 v1103(0x0), v1102(0x40)
    0x1108: SSTORE v1105, v1088(0x0)
    0x110a: v110a(0x11a2) = CONST 
    0x110d: JUMP v110a(0x11a2)

    Begin block 0x11a2
    prev=[0x1088, 0x1121], succ=[0x413]
    =================================
    0x11a4: v11a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b9: v11b9 = AND v11a4(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x11ba: v11ba = CALLER 
    0x11bb: v11bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d0: v11d0 = AND v11bb(0xffffffffffffffffffffffffffffffffffffffff), v11ba
    0x11d1: v11d1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x11f2: v11f2(0x2) = CONST 
    0x11f4: v11f4(0x0) = CONST 
    0x11f6: v11f6 = CALLER 
    0x11f7: v11f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120c: v120c = AND v11f7(0xffffffffffffffffffffffffffffffffffffffff), v11f6
    0x120d: v120d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1222: v1222 = AND v120d(0xffffffffffffffffffffffffffffffffffffffff), v120c
    0x1224: MSTORE v11f4(0x0), v1222
    0x1225: v1225(0x20) = CONST 
    0x1227: v1227(0x20) = ADD v1225(0x20), v11f4(0x0)
    0x122a: MSTORE v1227(0x20), v11f2(0x2)
    0x122b: v122b(0x20) = CONST 
    0x122d: v122d(0x40) = ADD v122b(0x20), v1227(0x20)
    0x122e: v122e(0x0) = CONST 
    0x1230: v1230 = SHA3 v122e(0x0), v122d(0x40)
    0x1231: v1231(0x0) = CONST 
    0x1234: v1234(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1249: v1249 = AND v1234(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x124a: v124a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125f: v125f = AND v124a(0xffffffffffffffffffffffffffffffffffffffff), v1249
    0x1261: MSTORE v1231(0x0), v125f
    0x1262: v1262(0x20) = CONST 
    0x1264: v1264(0x20) = ADD v1262(0x20), v1231(0x0)
    0x1267: MSTORE v1264(0x20), v1230
    0x1268: v1268(0x20) = CONST 
    0x126a: v126a(0x40) = ADD v1268(0x20), v1264(0x20)
    0x126b: v126b(0x0) = CONST 
    0x126d: v126d = SHA3 v126b(0x0), v126a(0x40)
    0x126e: v126e = SLOAD v126d
    0x126f: v126f(0x40) = CONST 
    0x1271: v1271 = MLOAD v126f(0x40)
    0x1275: MSTORE v1271, v126e
    0x1276: v1276(0x20) = CONST 
    0x1278: v1278 = ADD v1276(0x20), v1271
    0x127c: v127c(0x40) = CONST 
    0x127e: v127e = MLOAD v127c(0x40)
    0x1281: v1281 = SUB v1278, v127e
    0x1283: LOG3 v127e, v1281, v11d1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v11d0, v11b9
    0x1284: v1284(0x1) = CONST 
    0x128d: JUMP v3df(0x413)

    Begin block 0x413
    prev=[0x11a2], succ=[]
    =================================
    0x414: v414(0x40) = CONST 
    0x416: v416 = MLOAD v414(0x40)
    0x419: v419 = ISZERO v1284(0x1)
    0x41a: v41a = ISZERO v419
    0x41b: v41b = ISZERO v41a
    0x41c: v41c = ISZERO v41b
    0x41e: MSTORE v416, v41c
    0x41f: v41f(0x20) = CONST 
    0x421: v421 = ADD v41f(0x20), v416
    0x425: v425(0x40) = CONST 
    0x427: v427 = MLOAD v425(0x40)
    0x42a: v42a = SUB v421, v427
    0x42c: RETURN v427, v42a

    Begin block 0x110e
    prev=[0xffd], succ=[0x1121]
    =================================
    0x110f: v110f(0x1121) = CONST 
    0x1114: v1114(0x1a50) = CONST 
    0x111a: v111a(0xffffffff) = CONST 
    0x111f: v111f(0x1a50) = AND v111a(0xffffffff), v1114(0x1a50)
    0x1120: v1120_0 = CALLPRIVATE v111f(0x1a50), v405, v107d, v110f(0x1121)

    Begin block 0x1121
    prev=[0x110e], succ=[0x11a2]
    =================================
    0x1122: v1122(0x2) = CONST 
    0x1124: v1124(0x0) = CONST 
    0x1126: v1126 = CALLER 
    0x1127: v1127(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113c: v113c = AND v1127(0xffffffffffffffffffffffffffffffffffffffff), v1126
    0x113d: v113d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1152: v1152 = AND v113d(0xffffffffffffffffffffffffffffffffffffffff), v113c
    0x1154: MSTORE v1124(0x0), v1152
    0x1155: v1155(0x20) = CONST 
    0x1157: v1157(0x20) = ADD v1155(0x20), v1124(0x0)
    0x115a: MSTORE v1157(0x20), v1122(0x2)
    0x115b: v115b(0x20) = CONST 
    0x115d: v115d(0x40) = ADD v115b(0x20), v1157(0x20)
    0x115e: v115e(0x0) = CONST 
    0x1160: v1160 = SHA3 v115e(0x0), v115d(0x40)
    0x1161: v1161(0x0) = CONST 
    0x1164: v1164(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1179: v1179 = AND v1164(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x117a: v117a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x118f: v118f = AND v117a(0xffffffffffffffffffffffffffffffffffffffff), v1179
    0x1191: MSTORE v1161(0x0), v118f
    0x1192: v1192(0x20) = CONST 
    0x1194: v1194(0x20) = ADD v1192(0x20), v1161(0x0)
    0x1197: MSTORE v1194(0x20), v1160
    0x1198: v1198(0x20) = CONST 
    0x119a: v119a(0x40) = ADD v1198(0x20), v1194(0x20)
    0x119b: v119b(0x0) = CONST 
    0x119d: v119d = SHA3 v119b(0x0), v119a(0x40)
    0x11a0: SSTORE v119d, v1120_0
    0x7180: v7180(0x11a2) = CONST 
    0x71a0: JUMP v7180(0x11a2)

}

function balanceOf(address)() public {
    Begin block 0x42d
    prev=[], succ=[0x434, 0x438]
    =================================
    0x42e: v42e = CALLVALUE 
    0x42f: v42f = ISZERO v42e
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x42d], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x42d], succ=[0x128e]
    =================================
    0x439: v439(0x464) = CONST 
    0x43c: v43c(0x4) = CONST 
    0x440: v440 = CALLDATALOAD v43c(0x4)
    0x441: v441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x456: v456 = AND v441(0xffffffffffffffffffffffffffffffffffffffff), v440
    0x458: v458(0x20) = CONST 
    0x45a: v45a(0x24) = ADD v458(0x20), v43c(0x4)
    0x460: v460(0x128e) = CONST 
    0x463: JUMP v460(0x128e)

    Begin block 0x128e
    prev=[0x438], succ=[0x464]
    =================================
    0x128f: v128f(0x0) = CONST 
    0x1292: v1292(0x0) = CONST 
    0x1295: v1295(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12aa: v12aa = AND v1295(0xffffffffffffffffffffffffffffffffffffffff), v456
    0x12ab: v12ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c0: v12c0 = AND v12ab(0xffffffffffffffffffffffffffffffffffffffff), v12aa
    0x12c2: MSTORE v1292(0x0), v12c0
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5(0x20) = ADD v12c3(0x20), v1292(0x0)
    0x12c8: MSTORE v12c5(0x20), v128f(0x0)
    0x12c9: v12c9(0x20) = CONST 
    0x12cb: v12cb(0x40) = ADD v12c9(0x20), v12c5(0x20)
    0x12cc: v12cc(0x0) = CONST 
    0x12ce: v12ce = SHA3 v12cc(0x0), v12cb(0x40)
    0x12cf: v12cf = SLOAD v12ce
    0x12d5: JUMP v439(0x464)

    Begin block 0x464
    prev=[0x128e], succ=[]
    =================================
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x46b: MSTORE v467, v12cf
    0x46c: v46c(0x20) = CONST 
    0x46e: v46e = ADD v46c(0x20), v467
    0x472: v472(0x40) = CONST 
    0x474: v474 = MLOAD v472(0x40)
    0x477: v477 = SUB v46e, v474
    0x479: RETURN v474, v477

}

function renounceOwnership()() public {
    Begin block 0x47a
    prev=[], succ=[0x481, 0x485]
    =================================
    0x47b: v47b = CALLVALUE 
    0x47c: v47c = ISZERO v47b
    0x47d: v47d(0x485) = CONST 
    0x480: JUMPI v47d(0x485), v47c

    Begin block 0x481
    prev=[0x47a], succ=[]
    =================================
    0x481: v481(0x0) = CONST 
    0x484: REVERT v481(0x0), v481(0x0)

    Begin block 0x485
    prev=[0x47a], succ=[0x12d6]
    =================================
    0x486: v486(0x48d) = CONST 
    0x489: v489(0x12d6) = CONST 
    0x48c: JUMP v489(0x12d6)

    Begin block 0x12d6
    prev=[0x485], succ=[0x132e, 0x1332]
    =================================
    0x12d7: v12d7(0x3) = CONST 
    0x12d9: v12d9(0x0) = CONST 
    0x12dc: v12dc = SLOAD v12d7(0x3)
    0x12de: v12de(0x100) = CONST 
    0x12e1: v12e1(0x1) = EXP v12de(0x100), v12d9(0x0)
    0x12e3: v12e3 = DIV v12dc, v12e1(0x1)
    0x12e4: v12e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f9: v12f9 = AND v12e4(0xffffffffffffffffffffffffffffffffffffffff), v12e3
    0x12fa: v12fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130f: v130f = AND v12fa(0xffffffffffffffffffffffffffffffffffffffff), v12f9
    0x1310: v1310 = CALLER 
    0x1311: v1311(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1326: v1326 = AND v1311(0xffffffffffffffffffffffffffffffffffffffff), v1310
    0x1327: v1327 = EQ v1326, v130f
    0x1328: v1328 = ISZERO v1327
    0x1329: v1329 = ISZERO v1328
    0x132a: v132a(0x1332) = CONST 
    0x132d: JUMPI v132a(0x1332), v1329

    Begin block 0x132e
    prev=[0x12d6], succ=[]
    =================================
    0x132e: v132e(0x0) = CONST 
    0x1331: REVERT v132e(0x0), v132e(0x0)

    Begin block 0x1332
    prev=[0x12d6], succ=[0x48d]
    =================================
    0x1333: v1333(0x3) = CONST 
    0x1335: v1335(0x0) = CONST 
    0x1338: v1338 = SLOAD v1333(0x3)
    0x133a: v133a(0x100) = CONST 
    0x133d: v133d(0x1) = EXP v133a(0x100), v1335(0x0)
    0x133f: v133f = DIV v1338, v133d(0x1)
    0x1340: v1340(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1355: v1355 = AND v1340(0xffffffffffffffffffffffffffffffffffffffff), v133f
    0x1356: v1356(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x136b: v136b = AND v1356(0xffffffffffffffffffffffffffffffffffffffff), v1355
    0x136c: v136c(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820) = CONST 
    0x138d: v138d(0x40) = CONST 
    0x138f: v138f = MLOAD v138d(0x40)
    0x1390: v1390(0x40) = CONST 
    0x1392: v1392 = MLOAD v1390(0x40)
    0x1395: v1395 = SUB v138f, v1392
    0x1397: LOG2 v1392, v1395, v136c(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820), v136b
    0x1398: v1398(0x0) = CONST 
    0x139a: v139a(0x3) = CONST 
    0x139c: v139c(0x0) = CONST 
    0x139e: v139e(0x100) = CONST 
    0x13a1: v13a1(0x1) = EXP v139e(0x100), v139c(0x0)
    0x13a3: v13a3 = SLOAD v139a(0x3)
    0x13a5: v13a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ba: v13ba(0xffffffffffffffffffffffffffffffffffffffff) = MUL v13a5(0xffffffffffffffffffffffffffffffffffffffff), v13a1(0x1)
    0x13bb: v13bb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v13ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x13bc: v13bc = AND v13bb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v13a3
    0x13bf: v13bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d4: v13d4(0x0) = AND v13bf(0xffffffffffffffffffffffffffffffffffffffff), v1398(0x0)
    0x13d5: v13d5(0x0) = MUL v13d4(0x0), v13a1(0x1)
    0x13d6: v13d6 = OR v13d5(0x0), v13bc
    0x13d8: SSTORE v139a(0x3), v13d6
    0x13da: JUMP v486(0x48d)

    Begin block 0x48d
    prev=[0x1332], succ=[]
    =================================
    0x48e: STOP 

}

function owner()() public {
    Begin block 0x48f
    prev=[], succ=[0x496, 0x49a]
    =================================
    0x490: v490 = CALLVALUE 
    0x491: v491 = ISZERO v490
    0x492: v492(0x49a) = CONST 
    0x495: JUMPI v492(0x49a), v491

    Begin block 0x496
    prev=[0x48f], succ=[]
    =================================
    0x496: v496(0x0) = CONST 
    0x499: REVERT v496(0x0), v496(0x0)

    Begin block 0x49a
    prev=[0x48f], succ=[0x13db]
    =================================
    0x49b: v49b(0x4a2) = CONST 
    0x49e: v49e(0x13db) = CONST 
    0x4a1: JUMP v49e(0x13db)

    Begin block 0x13db
    prev=[0x49a], succ=[0x4a2]
    =================================
    0x13dc: v13dc(0x3) = CONST 
    0x13de: v13de(0x0) = CONST 
    0x13e1: v13e1 = SLOAD v13dc(0x3)
    0x13e3: v13e3(0x100) = CONST 
    0x13e6: v13e6(0x1) = EXP v13e3(0x100), v13de(0x0)
    0x13e8: v13e8 = DIV v13e1, v13e6(0x1)
    0x13e9: v13e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fe: v13fe = AND v13e9(0xffffffffffffffffffffffffffffffffffffffff), v13e8
    0x1400: JUMP v49b(0x4a2)

    Begin block 0x4a2
    prev=[0x13db], succ=[]
    =================================
    0x4a3: v4a3(0x40) = CONST 
    0x4a5: v4a5 = MLOAD v4a3(0x40)
    0x4a8: v4a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bd: v4bd = AND v4a8(0xffffffffffffffffffffffffffffffffffffffff), v13fe
    0x4be: v4be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d3: v4d3 = AND v4be(0xffffffffffffffffffffffffffffffffffffffff), v4bd
    0x4d5: MSTORE v4a5, v4d3
    0x4d6: v4d6(0x20) = CONST 
    0x4d8: v4d8 = ADD v4d6(0x20), v4a5
    0x4dc: v4dc(0x40) = CONST 
    0x4de: v4de = MLOAD v4dc(0x40)
    0x4e1: v4e1 = SUB v4d8, v4de
    0x4e3: RETURN v4de, v4e1

}

function symbol()() public {
    Begin block 0x4e4
    prev=[], succ=[0x4eb, 0x4ef]
    =================================
    0x4e5: v4e5 = CALLVALUE 
    0x4e6: v4e6 = ISZERO v4e5
    0x4e7: v4e7(0x4ef) = CONST 
    0x4ea: JUMPI v4e7(0x4ef), v4e6

    Begin block 0x4eb
    prev=[0x4e4], succ=[]
    =================================
    0x4eb: v4eb(0x0) = CONST 
    0x4ee: REVERT v4eb(0x0), v4eb(0x0)

    Begin block 0x4ef
    prev=[0x4e4], succ=[0x1401]
    =================================
    0x4f0: v4f0(0x4f7) = CONST 
    0x4f3: v4f3(0x1401) = CONST 
    0x4f6: JUMP v4f3(0x1401)

    Begin block 0x1401
    prev=[0x4ef], succ=[0x4f7]
    =================================
    0x1402: v1402(0x40) = CONST 
    0x1405: v1405 = MLOAD v1402(0x40)
    0x1408: v1408 = ADD v1405, v1402(0x40)
    0x1409: v1409(0x40) = CONST 
    0x140b: MSTORE v1409(0x40), v1408
    0x140d: v140d(0x4) = CONST 
    0x1410: MSTORE v1405, v140d(0x4)
    0x1411: v1411(0x20) = CONST 
    0x1413: v1413 = ADD v1411(0x20), v1405
    0x1414: v1414(0x4354474200000000000000000000000000000000000000000000000000000000) = CONST 
    0x1436: MSTORE v1413, v1414(0x4354474200000000000000000000000000000000000000000000000000000000)
    0x1439: JUMP v4f0(0x4f7)

    Begin block 0x4f7
    prev=[0x1401], succ=[0x51c]
    =================================
    0x4f8: v4f8(0x40) = CONST 
    0x4fa: v4fa = MLOAD v4f8(0x40)
    0x4fd: v4fd(0x20) = CONST 
    0x4ff: v4ff = ADD v4fd(0x20), v4fa
    0x502: v502 = SUB v4ff, v4fa
    0x504: MSTORE v4fa, v502
    0x508: v508 = MLOAD v1405
    0x50a: MSTORE v4ff, v508
    0x50b: v50b(0x20) = CONST 
    0x50d: v50d = ADD v50b(0x20), v4ff
    0x511: v511 = MLOAD v1405
    0x513: v513(0x20) = CONST 
    0x515: v515 = ADD v513(0x20), v1405
    0x51a: v51a(0x0) = CONST 
    0x5380: v5380(0x51c) = CONST 
    0x53a0: JUMP v5380(0x51c)

    Begin block 0x51c
    prev=[0x4f7, 0x525], succ=[0x525, 0x537]
    =================================
    0x51c_0x0: v51c_0 = PHI v51a(0x0), v530
    0x51f: v51f = LT v51c_0, v511
    0x520: v520 = ISZERO v51f
    0x521: v521(0x537) = CONST 
    0x524: JUMPI v521(0x537), v520

    Begin block 0x525
    prev=[0x51c], succ=[0x51c]
    =================================
    0x525_0x0: v525_0 = PHI v51a(0x0), v530
    0x527: v527 = ADD v515, v525_0
    0x528: v528 = MLOAD v527
    0x52b: v52b = ADD v50d, v525_0
    0x52c: MSTORE v52b, v528
    0x52d: v52d(0x20) = CONST 
    0x530: v530 = ADD v525_0, v52d(0x20)
    0x533: v533(0x51c) = CONST 
    0x536: JUMP v533(0x51c)

    Begin block 0x537
    prev=[0x51c], succ=[0x54b, 0x564]
    =================================
    0x540: v540 = ADD v511, v50d
    0x542: v542(0x1f) = CONST 
    0x544: v544 = AND v542(0x1f), v511
    0x546: v546 = ISZERO v544
    0x547: v547(0x564) = CONST 
    0x54a: JUMPI v547(0x564), v546

    Begin block 0x54b
    prev=[0x537], succ=[0x564]
    =================================
    0x54d: v54d = SUB v540, v544
    0x54f: v54f = MLOAD v54d
    0x550: v550(0x1) = CONST 
    0x553: v553(0x20) = CONST 
    0x555: v555 = SUB v553(0x20), v544
    0x556: v556(0x100) = CONST 
    0x559: v559 = EXP v556(0x100), v555
    0x55a: v55a = SUB v559, v550(0x1)
    0x55b: v55b = NOT v55a
    0x55c: v55c = AND v55b, v54f
    0x55e: MSTORE v54d, v55c
    0x55f: v55f(0x20) = CONST 
    0x561: v561 = ADD v55f(0x20), v54d
    0x5d80: v5d80(0x564) = CONST 
    0x5da0: JUMP v5d80(0x564)

    Begin block 0x564
    prev=[0x537, 0x54b], succ=[]
    =================================
    0x564_0x1: v564_1 = PHI v540, v561
    0x56a: v56a(0x40) = CONST 
    0x56c: v56c = MLOAD v56a(0x40)
    0x56f: v56f = SUB v564_1, v56c
    0x571: RETURN v56c, v56f

}

function FREE_SUPPLY()() public {
    Begin block 0x572
    prev=[], succ=[0x579, 0x57d]
    =================================
    0x573: v573 = CALLVALUE 
    0x574: v574 = ISZERO v573
    0x575: v575(0x57d) = CONST 
    0x578: JUMPI v575(0x57d), v574

    Begin block 0x579
    prev=[0x572], succ=[]
    =================================
    0x579: v579(0x0) = CONST 
    0x57c: REVERT v579(0x0), v579(0x0)

    Begin block 0x57d
    prev=[0x572], succ=[0x143a]
    =================================
    0x57e: v57e(0x585) = CONST 
    0x581: v581(0x143a) = CONST 
    0x584: JUMP v581(0x143a)

    Begin block 0x143a
    prev=[0x57d], succ=[0x585]
    =================================
    0x143b: v143b(0x6) = CONST 
    0x143d: v143d(0xff) = CONST 
    0x143f: v143f(0x6) = AND v143d(0xff), v143b(0x6)
    0x1440: v1440(0xa) = CONST 
    0x1442: v1442(0xf4240) = EXP v1440(0xa), v143f(0x6)
    0x1443: v1443(0x5f5e100) = CONST 
    0x1448: v1448(0x5af3107a4000) = MUL v1443(0x5f5e100), v1442(0xf4240)
    0x144a: JUMP v57e(0x585)

    Begin block 0x585
    prev=[0x143a], succ=[]
    =================================
    0x586: v586(0x40) = CONST 
    0x588: v588 = MLOAD v586(0x40)
    0x58c: MSTORE v588, v1448(0x5af3107a4000)
    0x58d: v58d(0x20) = CONST 
    0x58f: v58f = ADD v58d(0x20), v588
    0x593: v593(0x40) = CONST 
    0x595: v595 = MLOAD v593(0x40)
    0x598: v598 = SUB v58f, v595
    0x59a: RETURN v595, v598

}

function transfer(address,uint256)() public {
    Begin block 0x59b
    prev=[], succ=[0x5a2, 0x5a6]
    =================================
    0x59c: v59c = CALLVALUE 
    0x59d: v59d = ISZERO v59c
    0x59e: v59e(0x5a6) = CONST 
    0x5a1: JUMPI v59e(0x5a6), v59d

    Begin block 0x5a2
    prev=[0x59b], succ=[]
    =================================
    0x5a2: v5a2(0x0) = CONST 
    0x5a5: REVERT v5a2(0x0), v5a2(0x0)

    Begin block 0x5a6
    prev=[0x59b], succ=[0x144b]
    =================================
    0x5a7: v5a7(0x5db) = CONST 
    0x5aa: v5aa(0x4) = CONST 
    0x5ae: v5ae = CALLDATALOAD v5aa(0x4)
    0x5af: v5af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5c4: v5c4 = AND v5af(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x5c6: v5c6(0x20) = CONST 
    0x5c8: v5c8(0x24) = ADD v5c6(0x20), v5aa(0x4)
    0x5cd: v5cd = CALLDATALOAD v5c8(0x24)
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1(0x44) = ADD v5cf(0x20), v5c8(0x24)
    0x5d7: v5d7(0x144b) = CONST 
    0x5da: JUMP v5d7(0x144b)

    Begin block 0x144b
    prev=[0x5a6], succ=[0x1484, 0x1488]
    =================================
    0x144c: v144c(0x0) = CONST 
    0x144f: v144f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1464: v1464(0x0) = AND v144f(0xffffffffffffffffffffffffffffffffffffffff), v144c(0x0)
    0x1466: v1466(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x147b: v147b = AND v1466(0xffffffffffffffffffffffffffffffffffffffff), v5c4
    0x147c: v147c = EQ v147b, v1464(0x0)
    0x147d: v147d = ISZERO v147c
    0x147e: v147e = ISZERO v147d
    0x147f: v147f = ISZERO v147e
    0x1480: v1480(0x1488) = CONST 
    0x1483: JUMPI v1480(0x1488), v147f

    Begin block 0x1484
    prev=[0x144b], succ=[]
    =================================
    0x1484: v1484(0x0) = CONST 
    0x1487: REVERT v1484(0x0), v1484(0x0)

    Begin block 0x1488
    prev=[0x144b], succ=[0x14d1, 0x14d5]
    =================================
    0x1489: v1489(0x0) = CONST 
    0x148c: v148c = CALLER 
    0x148d: v148d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a2: v14a2 = AND v148d(0xffffffffffffffffffffffffffffffffffffffff), v148c
    0x14a3: v14a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b8: v14b8 = AND v14a3(0xffffffffffffffffffffffffffffffffffffffff), v14a2
    0x14ba: MSTORE v1489(0x0), v14b8
    0x14bb: v14bb(0x20) = CONST 
    0x14bd: v14bd(0x20) = ADD v14bb(0x20), v1489(0x0)
    0x14c0: MSTORE v14bd(0x20), v1489(0x0)
    0x14c1: v14c1(0x20) = CONST 
    0x14c3: v14c3(0x40) = ADD v14c1(0x20), v14bd(0x20)
    0x14c4: v14c4(0x0) = CONST 
    0x14c6: v14c6 = SHA3 v14c4(0x0), v14c3(0x40)
    0x14c7: v14c7 = SLOAD v14c6
    0x14c9: v14c9 = GT v5cd, v14c7
    0x14ca: v14ca = ISZERO v14c9
    0x14cb: v14cb = ISZERO v14ca
    0x14cc: v14cc = ISZERO v14cb
    0x14cd: v14cd(0x14d5) = CONST 
    0x14d0: JUMPI v14cd(0x14d5), v14cc

    Begin block 0x14d1
    prev=[0x1488], succ=[]
    =================================
    0x14d1: v14d1(0x0) = CONST 
    0x14d4: REVERT v14d1(0x0), v14d1(0x0)

    Begin block 0x14d5
    prev=[0x1488], succ=[0x1526]
    =================================
    0x14d6: v14d6(0x1526) = CONST 
    0x14da: v14da(0x0) = CONST 
    0x14dd: v14dd = CALLER 
    0x14de: v14de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f3: v14f3 = AND v14de(0xffffffffffffffffffffffffffffffffffffffff), v14dd
    0x14f4: v14f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1509: v1509 = AND v14f4(0xffffffffffffffffffffffffffffffffffffffff), v14f3
    0x150b: MSTORE v14da(0x0), v1509
    0x150c: v150c(0x20) = CONST 
    0x150e: v150e(0x20) = ADD v150c(0x20), v14da(0x0)
    0x1511: MSTORE v150e(0x20), v14da(0x0)
    0x1512: v1512(0x20) = CONST 
    0x1514: v1514(0x40) = ADD v1512(0x20), v150e(0x20)
    0x1515: v1515(0x0) = CONST 
    0x1517: v1517 = SHA3 v1515(0x0), v1514(0x40)
    0x1518: v1518 = SLOAD v1517
    0x1519: v1519(0x1a50) = CONST 
    0x151f: v151f(0xffffffff) = CONST 
    0x1524: v1524(0x1a50) = AND v151f(0xffffffff), v1519(0x1a50)
    0x1525: v1525_0 = CALLPRIVATE v1524(0x1a50), v5cd, v1518, v14d6(0x1526)

    Begin block 0x1526
    prev=[0x14d5], succ=[0x15b9]
    =================================
    0x1527: v1527(0x0) = CONST 
    0x152a: v152a = CALLER 
    0x152b: v152b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1540: v1540 = AND v152b(0xffffffffffffffffffffffffffffffffffffffff), v152a
    0x1541: v1541(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1556: v1556 = AND v1541(0xffffffffffffffffffffffffffffffffffffffff), v1540
    0x1558: MSTORE v1527(0x0), v1556
    0x1559: v1559(0x20) = CONST 
    0x155b: v155b(0x20) = ADD v1559(0x20), v1527(0x0)
    0x155e: MSTORE v155b(0x20), v1527(0x0)
    0x155f: v155f(0x20) = CONST 
    0x1561: v1561(0x40) = ADD v155f(0x20), v155b(0x20)
    0x1562: v1562(0x0) = CONST 
    0x1564: v1564 = SHA3 v1562(0x0), v1561(0x40)
    0x1567: SSTORE v1564, v1525_0
    0x1569: v1569(0x15b9) = CONST 
    0x156d: v156d(0x0) = CONST 
    0x1571: v1571(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1586: v1586 = AND v1571(0xffffffffffffffffffffffffffffffffffffffff), v5c4
    0x1587: v1587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159c: v159c = AND v1587(0xffffffffffffffffffffffffffffffffffffffff), v1586
    0x159e: MSTORE v156d(0x0), v159c
    0x159f: v159f(0x20) = CONST 
    0x15a1: v15a1(0x20) = ADD v159f(0x20), v156d(0x0)
    0x15a4: MSTORE v15a1(0x20), v156d(0x0)
    0x15a5: v15a5(0x20) = CONST 
    0x15a7: v15a7(0x40) = ADD v15a5(0x20), v15a1(0x20)
    0x15a8: v15a8(0x0) = CONST 
    0x15aa: v15aa = SHA3 v15a8(0x0), v15a7(0x40)
    0x15ab: v15ab = SLOAD v15aa
    0x15ac: v15ac(0x1a69) = CONST 
    0x15b2: v15b2(0xffffffff) = CONST 
    0x15b7: v15b7(0x1a69) = AND v15b2(0xffffffff), v15ac(0x1a69)
    0x15b8: v15b8_0 = CALLPRIVATE v15b7(0x1a69), v5cd, v15ab, v1569(0x15b9)

    Begin block 0x15b9
    prev=[0x1526], succ=[0x5db]
    =================================
    0x15ba: v15ba(0x0) = CONST 
    0x15be: v15be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d3: v15d3 = AND v15be(0xffffffffffffffffffffffffffffffffffffffff), v5c4
    0x15d4: v15d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e9: v15e9 = AND v15d4(0xffffffffffffffffffffffffffffffffffffffff), v15d3
    0x15eb: MSTORE v15ba(0x0), v15e9
    0x15ec: v15ec(0x20) = CONST 
    0x15ee: v15ee(0x20) = ADD v15ec(0x20), v15ba(0x0)
    0x15f1: MSTORE v15ee(0x20), v15ba(0x0)
    0x15f2: v15f2(0x20) = CONST 
    0x15f4: v15f4(0x40) = ADD v15f2(0x20), v15ee(0x20)
    0x15f5: v15f5(0x0) = CONST 
    0x15f7: v15f7 = SHA3 v15f5(0x0), v15f4(0x40)
    0x15fa: SSTORE v15f7, v15b8_0
    0x15fd: v15fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1612: v1612 = AND v15fd(0xffffffffffffffffffffffffffffffffffffffff), v5c4
    0x1613: v1613 = CALLER 
    0x1614: v1614(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1629: v1629 = AND v1614(0xffffffffffffffffffffffffffffffffffffffff), v1613
    0x162a: v162a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x164c: v164c(0x40) = CONST 
    0x164e: v164e = MLOAD v164c(0x40)
    0x1652: MSTORE v164e, v5cd
    0x1653: v1653(0x20) = CONST 
    0x1655: v1655 = ADD v1653(0x20), v164e
    0x1659: v1659(0x40) = CONST 
    0x165b: v165b = MLOAD v1659(0x40)
    0x165e: v165e = SUB v1655, v165b
    0x1660: LOG3 v165b, v165e, v162a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1629, v1612
    0x1661: v1661(0x1) = CONST 
    0x1669: JUMP v5a7(0x5db)

    Begin block 0x5db
    prev=[0x15b9], succ=[]
    =================================
    0x5dc: v5dc(0x40) = CONST 
    0x5de: v5de = MLOAD v5dc(0x40)
    0x5e1: v5e1 = ISZERO v1661(0x1)
    0x5e2: v5e2 = ISZERO v5e1
    0x5e3: v5e3 = ISZERO v5e2
    0x5e4: v5e4 = ISZERO v5e3
    0x5e6: MSTORE v5de, v5e4
    0x5e7: v5e7(0x20) = CONST 
    0x5e9: v5e9 = ADD v5e7(0x20), v5de
    0x5ed: v5ed(0x40) = CONST 
    0x5ef: v5ef = MLOAD v5ed(0x40)
    0x5f2: v5f2 = SUB v5e9, v5ef
    0x5f4: RETURN v5ef, v5f2

}

function nextFreeCount()() public {
    Begin block 0x5f5
    prev=[], succ=[0x5fc, 0x600]
    =================================
    0x5f6: v5f6 = CALLVALUE 
    0x5f7: v5f7 = ISZERO v5f6
    0x5f8: v5f8(0x600) = CONST 
    0x5fb: JUMPI v5f8(0x600), v5f7

    Begin block 0x5fc
    prev=[0x5f5], succ=[]
    =================================
    0x5fc: v5fc(0x0) = CONST 
    0x5ff: REVERT v5fc(0x0), v5fc(0x0)

    Begin block 0x600
    prev=[0x5f5], succ=[0x166a]
    =================================
    0x601: v601(0x608) = CONST 
    0x604: v604(0x166a) = CONST 
    0x607: JUMP v604(0x166a)

    Begin block 0x166a
    prev=[0x600], succ=[0x608]
    =================================
    0x166b: v166b(0x4) = CONST 
    0x166d: v166d = SLOAD v166b(0x4)
    0x166f: JUMP v601(0x608)

    Begin block 0x608
    prev=[0x166a], succ=[]
    =================================
    0x609: v609(0x40) = CONST 
    0x60b: v60b = MLOAD v609(0x40)
    0x60f: MSTORE v60b, v166d
    0x610: v610(0x20) = CONST 
    0x612: v612 = ADD v610(0x20), v60b
    0x616: v616(0x40) = CONST 
    0x618: v618 = MLOAD v616(0x40)
    0x61b: v61b = SUB v612, v618
    0x61d: RETURN v618, v61b

}

function increaseApproval(address,uint256)() public {
    Begin block 0x61e
    prev=[], succ=[0x625, 0x629]
    =================================
    0x61f: v61f = CALLVALUE 
    0x620: v620 = ISZERO v61f
    0x621: v621(0x629) = CONST 
    0x624: JUMPI v621(0x629), v620

    Begin block 0x625
    prev=[0x61e], succ=[]
    =================================
    0x625: v625(0x0) = CONST 
    0x628: REVERT v625(0x0), v625(0x0)

    Begin block 0x629
    prev=[0x61e], succ=[0x1670]
    =================================
    0x62a: v62a(0x65e) = CONST 
    0x62d: v62d(0x4) = CONST 
    0x631: v631 = CALLDATALOAD v62d(0x4)
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x647: v647 = AND v632(0xffffffffffffffffffffffffffffffffffffffff), v631
    0x649: v649(0x20) = CONST 
    0x64b: v64b(0x24) = ADD v649(0x20), v62d(0x4)
    0x650: v650 = CALLDATALOAD v64b(0x24)
    0x652: v652(0x20) = CONST 
    0x654: v654(0x44) = ADD v652(0x20), v64b(0x24)
    0x65a: v65a(0x1670) = CONST 
    0x65d: JUMP v65a(0x1670)

    Begin block 0x1670
    prev=[0x629], succ=[0x1701]
    =================================
    0x1671: v1671(0x0) = CONST 
    0x1673: v1673(0x1701) = CONST 
    0x1677: v1677(0x2) = CONST 
    0x1679: v1679(0x0) = CONST 
    0x167b: v167b = CALLER 
    0x167c: v167c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1691: v1691 = AND v167c(0xffffffffffffffffffffffffffffffffffffffff), v167b
    0x1692: v1692(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a7: v16a7 = AND v1692(0xffffffffffffffffffffffffffffffffffffffff), v1691
    0x16a9: MSTORE v1679(0x0), v16a7
    0x16aa: v16aa(0x20) = CONST 
    0x16ac: v16ac(0x20) = ADD v16aa(0x20), v1679(0x0)
    0x16af: MSTORE v16ac(0x20), v1677(0x2)
    0x16b0: v16b0(0x20) = CONST 
    0x16b2: v16b2(0x40) = ADD v16b0(0x20), v16ac(0x20)
    0x16b3: v16b3(0x0) = CONST 
    0x16b5: v16b5 = SHA3 v16b3(0x0), v16b2(0x40)
    0x16b6: v16b6(0x0) = CONST 
    0x16b9: v16b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ce: v16ce = AND v16b9(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x16cf: v16cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e4: v16e4 = AND v16cf(0xffffffffffffffffffffffffffffffffffffffff), v16ce
    0x16e6: MSTORE v16b6(0x0), v16e4
    0x16e7: v16e7(0x20) = CONST 
    0x16e9: v16e9(0x20) = ADD v16e7(0x20), v16b6(0x0)
    0x16ec: MSTORE v16e9(0x20), v16b5
    0x16ed: v16ed(0x20) = CONST 
    0x16ef: v16ef(0x40) = ADD v16ed(0x20), v16e9(0x20)
    0x16f0: v16f0(0x0) = CONST 
    0x16f2: v16f2 = SHA3 v16f0(0x0), v16ef(0x40)
    0x16f3: v16f3 = SLOAD v16f2
    0x16f4: v16f4(0x1a69) = CONST 
    0x16fa: v16fa(0xffffffff) = CONST 
    0x16ff: v16ff(0x1a69) = AND v16fa(0xffffffff), v16f4(0x1a69)
    0x1700: v1700_0 = CALLPRIVATE v16ff(0x1a69), v650, v16f3, v1673(0x1701)

    Begin block 0x1701
    prev=[0x1670], succ=[0x65e]
    =================================
    0x1702: v1702(0x2) = CONST 
    0x1704: v1704(0x0) = CONST 
    0x1706: v1706 = CALLER 
    0x1707: v1707(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171c: v171c = AND v1707(0xffffffffffffffffffffffffffffffffffffffff), v1706
    0x171d: v171d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1732: v1732 = AND v171d(0xffffffffffffffffffffffffffffffffffffffff), v171c
    0x1734: MSTORE v1704(0x0), v1732
    0x1735: v1735(0x20) = CONST 
    0x1737: v1737(0x20) = ADD v1735(0x20), v1704(0x0)
    0x173a: MSTORE v1737(0x20), v1702(0x2)
    0x173b: v173b(0x20) = CONST 
    0x173d: v173d(0x40) = ADD v173b(0x20), v1737(0x20)
    0x173e: v173e(0x0) = CONST 
    0x1740: v1740 = SHA3 v173e(0x0), v173d(0x40)
    0x1741: v1741(0x0) = CONST 
    0x1744: v1744(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1759: v1759 = AND v1744(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x175a: v175a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176f: v176f = AND v175a(0xffffffffffffffffffffffffffffffffffffffff), v1759
    0x1771: MSTORE v1741(0x0), v176f
    0x1772: v1772(0x20) = CONST 
    0x1774: v1774(0x20) = ADD v1772(0x20), v1741(0x0)
    0x1777: MSTORE v1774(0x20), v1740
    0x1778: v1778(0x20) = CONST 
    0x177a: v177a(0x40) = ADD v1778(0x20), v1774(0x20)
    0x177b: v177b(0x0) = CONST 
    0x177d: v177d = SHA3 v177b(0x0), v177a(0x40)
    0x1780: SSTORE v177d, v1700_0
    0x1783: v1783(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1798: v1798 = AND v1783(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x1799: v1799 = CALLER 
    0x179a: v179a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17af: v17af = AND v179a(0xffffffffffffffffffffffffffffffffffffffff), v1799
    0x17b0: v17b0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x17d1: v17d1(0x2) = CONST 
    0x17d3: v17d3(0x0) = CONST 
    0x17d5: v17d5 = CALLER 
    0x17d6: v17d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17eb: v17eb = AND v17d6(0xffffffffffffffffffffffffffffffffffffffff), v17d5
    0x17ec: v17ec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1801: v1801 = AND v17ec(0xffffffffffffffffffffffffffffffffffffffff), v17eb
    0x1803: MSTORE v17d3(0x0), v1801
    0x1804: v1804(0x20) = CONST 
    0x1806: v1806(0x20) = ADD v1804(0x20), v17d3(0x0)
    0x1809: MSTORE v1806(0x20), v17d1(0x2)
    0x180a: v180a(0x20) = CONST 
    0x180c: v180c(0x40) = ADD v180a(0x20), v1806(0x20)
    0x180d: v180d(0x0) = CONST 
    0x180f: v180f = SHA3 v180d(0x0), v180c(0x40)
    0x1810: v1810(0x0) = CONST 
    0x1813: v1813(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1828: v1828 = AND v1813(0xffffffffffffffffffffffffffffffffffffffff), v647
    0x1829: v1829(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183e: v183e = AND v1829(0xffffffffffffffffffffffffffffffffffffffff), v1828
    0x1840: MSTORE v1810(0x0), v183e
    0x1841: v1841(0x20) = CONST 
    0x1843: v1843(0x20) = ADD v1841(0x20), v1810(0x0)
    0x1846: MSTORE v1843(0x20), v180f
    0x1847: v1847(0x20) = CONST 
    0x1849: v1849(0x40) = ADD v1847(0x20), v1843(0x20)
    0x184a: v184a(0x0) = CONST 
    0x184c: v184c = SHA3 v184a(0x0), v1849(0x40)
    0x184d: v184d = SLOAD v184c
    0x184e: v184e(0x40) = CONST 
    0x1850: v1850 = MLOAD v184e(0x40)
    0x1854: MSTORE v1850, v184d
    0x1855: v1855(0x20) = CONST 
    0x1857: v1857 = ADD v1855(0x20), v1850
    0x185b: v185b(0x40) = CONST 
    0x185d: v185d = MLOAD v185b(0x40)
    0x1860: v1860 = SUB v1857, v185d
    0x1862: LOG3 v185d, v1860, v17b0(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v17af, v1798
    0x1863: v1863(0x1) = CONST 
    0x186b: JUMP v62a(0x65e)

    Begin block 0x65e
    prev=[0x1701], succ=[]
    =================================
    0x65f: v65f(0x40) = CONST 
    0x661: v661 = MLOAD v65f(0x40)
    0x664: v664 = ISZERO v1863(0x1)
    0x665: v665 = ISZERO v664
    0x666: v666 = ISZERO v665
    0x667: v667 = ISZERO v666
    0x669: MSTORE v661, v667
    0x66a: v66a(0x20) = CONST 
    0x66c: v66c = ADD v66a(0x20), v661
    0x670: v670(0x40) = CONST 
    0x672: v672 = MLOAD v670(0x40)
    0x675: v675 = SUB v66c, v672
    0x677: RETURN v672, v675

}

function decr()() public {
    Begin block 0x678
    prev=[], succ=[0x67f, 0x683]
    =================================
    0x679: v679 = CALLVALUE 
    0x67a: v67a = ISZERO v679
    0x67b: v67b(0x683) = CONST 
    0x67e: JUMPI v67b(0x683), v67a

    Begin block 0x67f
    prev=[0x678], succ=[]
    =================================
    0x67f: v67f(0x0) = CONST 
    0x682: REVERT v67f(0x0), v67f(0x0)

    Begin block 0x683
    prev=[0x678], succ=[0x186c]
    =================================
    0x684: v684(0x68b) = CONST 
    0x687: v687(0x186c) = CONST 
    0x68a: JUMP v687(0x186c)

    Begin block 0x186c
    prev=[0x683], succ=[0x68b]
    =================================
    0x186d: v186d(0x0) = CONST 
    0x1870: JUMP v684(0x68b)

    Begin block 0x68b
    prev=[0x186c], succ=[]
    =================================
    0x68c: v68c(0x40) = CONST 
    0x68e: v68e = MLOAD v68c(0x40)
    0x692: MSTORE v68e, v186d(0x0)
    0x693: v693(0x20) = CONST 
    0x695: v695 = ADD v693(0x20), v68e
    0x699: v699(0x40) = CONST 
    0x69b: v69b = MLOAD v699(0x40)
    0x69e: v69e = SUB v695, v69b
    0x6a0: RETURN v69b, v69e

}

function allowance(address,address)() public {
    Begin block 0x6a1
    prev=[], succ=[0x6a8, 0x6ac]
    =================================
    0x6a2: v6a2 = CALLVALUE 
    0x6a3: v6a3 = ISZERO v6a2
    0x6a4: v6a4(0x6ac) = CONST 
    0x6a7: JUMPI v6a4(0x6ac), v6a3

    Begin block 0x6a8
    prev=[0x6a1], succ=[]
    =================================
    0x6a8: v6a8(0x0) = CONST 
    0x6ab: REVERT v6a8(0x0), v6a8(0x0)

    Begin block 0x6ac
    prev=[0x6a1], succ=[0x1871]
    =================================
    0x6ad: v6ad(0x6f7) = CONST 
    0x6b0: v6b0(0x4) = CONST 
    0x6b4: v6b4 = CALLDATALOAD v6b0(0x4)
    0x6b5: v6b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ca: v6ca = AND v6b5(0xffffffffffffffffffffffffffffffffffffffff), v6b4
    0x6cc: v6cc(0x20) = CONST 
    0x6ce: v6ce(0x24) = ADD v6cc(0x20), v6b0(0x4)
    0x6d3: v6d3 = CALLDATALOAD v6ce(0x24)
    0x6d4: v6d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6e9: v6e9 = AND v6d4(0xffffffffffffffffffffffffffffffffffffffff), v6d3
    0x6eb: v6eb(0x20) = CONST 
    0x6ed: v6ed(0x44) = ADD v6eb(0x20), v6ce(0x24)
    0x6f3: v6f3(0x1871) = CONST 
    0x6f6: JUMP v6f3(0x1871)

    Begin block 0x1871
    prev=[0x6ac], succ=[0x6f7]
    =================================
    0x1872: v1872(0x0) = CONST 
    0x1874: v1874(0x2) = CONST 
    0x1876: v1876(0x0) = CONST 
    0x1879: v1879(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188e: v188e = AND v1879(0xffffffffffffffffffffffffffffffffffffffff), v6ca
    0x188f: v188f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a4: v18a4 = AND v188f(0xffffffffffffffffffffffffffffffffffffffff), v188e
    0x18a6: MSTORE v1876(0x0), v18a4
    0x18a7: v18a7(0x20) = CONST 
    0x18a9: v18a9(0x20) = ADD v18a7(0x20), v1876(0x0)
    0x18ac: MSTORE v18a9(0x20), v1874(0x2)
    0x18ad: v18ad(0x20) = CONST 
    0x18af: v18af(0x40) = ADD v18ad(0x20), v18a9(0x20)
    0x18b0: v18b0(0x0) = CONST 
    0x18b2: v18b2 = SHA3 v18b0(0x0), v18af(0x40)
    0x18b3: v18b3(0x0) = CONST 
    0x18b6: v18b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18cb: v18cb = AND v18b6(0xffffffffffffffffffffffffffffffffffffffff), v6e9
    0x18cc: v18cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18e1: v18e1 = AND v18cc(0xffffffffffffffffffffffffffffffffffffffff), v18cb
    0x18e3: MSTORE v18b3(0x0), v18e1
    0x18e4: v18e4(0x20) = CONST 
    0x18e6: v18e6(0x20) = ADD v18e4(0x20), v18b3(0x0)
    0x18e9: MSTORE v18e6(0x20), v18b2
    0x18ea: v18ea(0x20) = CONST 
    0x18ec: v18ec(0x40) = ADD v18ea(0x20), v18e6(0x20)
    0x18ed: v18ed(0x0) = CONST 
    0x18ef: v18ef = SHA3 v18ed(0x0), v18ec(0x40)
    0x18f0: v18f0 = SLOAD v18ef
    0x18f7: JUMP v6ad(0x6f7)

    Begin block 0x6f7
    prev=[0x1871], succ=[]
    =================================
    0x6f8: v6f8(0x40) = CONST 
    0x6fa: v6fa = MLOAD v6f8(0x40)
    0x6fe: MSTORE v6fa, v18f0
    0x6ff: v6ff(0x20) = CONST 
    0x701: v701 = ADD v6ff(0x20), v6fa
    0x705: v705(0x40) = CONST 
    0x707: v707 = MLOAD v705(0x40)
    0x70a: v70a = SUB v701, v707
    0x70c: RETURN v707, v70a

}

function transferOwnership(address)() public {
    Begin block 0x70d
    prev=[], succ=[0x714, 0x718]
    =================================
    0x70e: v70e = CALLVALUE 
    0x70f: v70f = ISZERO v70e
    0x710: v710(0x718) = CONST 
    0x713: JUMPI v710(0x718), v70f

    Begin block 0x714
    prev=[0x70d], succ=[]
    =================================
    0x714: v714(0x0) = CONST 
    0x717: REVERT v714(0x0), v714(0x0)

    Begin block 0x718
    prev=[0x70d], succ=[0x18f8]
    =================================
    0x719: v719(0x744) = CONST 
    0x71c: v71c(0x4) = CONST 
    0x720: v720 = CALLDATALOAD v71c(0x4)
    0x721: v721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x736: v736 = AND v721(0xffffffffffffffffffffffffffffffffffffffff), v720
    0x738: v738(0x20) = CONST 
    0x73a: v73a(0x24) = ADD v738(0x20), v71c(0x4)
    0x740: v740(0x18f8) = CONST 
    0x743: JUMP v740(0x18f8)

    Begin block 0x18f8
    prev=[0x718], succ=[0x1950, 0x1954]
    =================================
    0x18f9: v18f9(0x3) = CONST 
    0x18fb: v18fb(0x0) = CONST 
    0x18fe: v18fe = SLOAD v18f9(0x3)
    0x1900: v1900(0x100) = CONST 
    0x1903: v1903(0x1) = EXP v1900(0x100), v18fb(0x0)
    0x1905: v1905 = DIV v18fe, v1903(0x1)
    0x1906: v1906(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x191b: v191b = AND v1906(0xffffffffffffffffffffffffffffffffffffffff), v1905
    0x191c: v191c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1931: v1931 = AND v191c(0xffffffffffffffffffffffffffffffffffffffff), v191b
    0x1932: v1932 = CALLER 
    0x1933: v1933(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1948: v1948 = AND v1933(0xffffffffffffffffffffffffffffffffffffffff), v1932
    0x1949: v1949 = EQ v1948, v1931
    0x194a: v194a = ISZERO v1949
    0x194b: v194b = ISZERO v194a
    0x194c: v194c(0x1954) = CONST 
    0x194f: JUMPI v194c(0x1954), v194b

    Begin block 0x1950
    prev=[0x18f8], succ=[]
    =================================
    0x1950: v1950(0x0) = CONST 
    0x1953: REVERT v1950(0x0), v1950(0x0)

    Begin block 0x1954
    prev=[0x18f8], succ=[0x198c, 0x1990]
    =================================
    0x1955: v1955(0x0) = CONST 
    0x1957: v1957(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x196c: v196c(0x0) = AND v1957(0xffffffffffffffffffffffffffffffffffffffff), v1955(0x0)
    0x196e: v196e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1983: v1983 = AND v196e(0xffffffffffffffffffffffffffffffffffffffff), v736
    0x1984: v1984 = EQ v1983, v196c(0x0)
    0x1985: v1985 = ISZERO v1984
    0x1986: v1986 = ISZERO v1985
    0x1987: v1987 = ISZERO v1986
    0x1988: v1988(0x1990) = CONST 
    0x198b: JUMPI v1988(0x1990), v1987

    Begin block 0x198c
    prev=[0x1954], succ=[]
    =================================
    0x198c: v198c(0x0) = CONST 
    0x198f: REVERT v198c(0x0), v198c(0x0)

    Begin block 0x1990
    prev=[0x1954], succ=[0x744]
    =================================
    0x1992: v1992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a7: v19a7 = AND v1992(0xffffffffffffffffffffffffffffffffffffffff), v736
    0x19a8: v19a8(0x3) = CONST 
    0x19aa: v19aa(0x0) = CONST 
    0x19ad: v19ad = SLOAD v19a8(0x3)
    0x19af: v19af(0x100) = CONST 
    0x19b2: v19b2(0x1) = EXP v19af(0x100), v19aa(0x0)
    0x19b4: v19b4 = DIV v19ad, v19b2(0x1)
    0x19b5: v19b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ca: v19ca = AND v19b5(0xffffffffffffffffffffffffffffffffffffffff), v19b4
    0x19cb: v19cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19e0: v19e0 = AND v19cb(0xffffffffffffffffffffffffffffffffffffffff), v19ca
    0x19e1: v19e1(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1a02: v1a02(0x40) = CONST 
    0x1a04: v1a04 = MLOAD v1a02(0x40)
    0x1a05: v1a05(0x40) = CONST 
    0x1a07: v1a07 = MLOAD v1a05(0x40)
    0x1a0a: v1a0a = SUB v1a04, v1a07
    0x1a0c: LOG3 v1a07, v1a0a, v19e1(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v19e0, v19a7
    0x1a0e: v1a0e(0x3) = CONST 
    0x1a10: v1a10(0x0) = CONST 
    0x1a12: v1a12(0x100) = CONST 
    0x1a15: v1a15(0x1) = EXP v1a12(0x100), v1a10(0x0)
    0x1a17: v1a17 = SLOAD v1a0e(0x3)
    0x1a19: v1a19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a2e: v1a2e(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1a19(0xffffffffffffffffffffffffffffffffffffffff), v1a15(0x1)
    0x1a2f: v1a2f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1a2e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a30: v1a30 = AND v1a2f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1a17
    0x1a33: v1a33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a48: v1a48 = AND v1a33(0xffffffffffffffffffffffffffffffffffffffff), v736
    0x1a49: v1a49 = MUL v1a48, v1a15(0x1)
    0x1a4a: v1a4a = OR v1a49, v1a30
    0x1a4c: SSTORE v1a0e(0x3), v1a4a
    0x1a4f: JUMP v719(0x744)

    Begin block 0x744
    prev=[0x1990], succ=[]
    =================================
    0x745: STOP 

}

function 0xeb4(veb4arg0, veb4arg1) private {
    Begin block 0xeb4
    prev=[], succ=[0xf0c, 0xf10]
    =================================
    0xeb5: veb5(0x3) = CONST 
    0xeb7: veb7(0x0) = CONST 
    0xeba: veba = SLOAD veb5(0x3)
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1) = EXP vebc(0x100), veb7(0x0)
    0xec1: vec1 = DIV veba, vebf(0x1)
    0xec2: vec2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed7: ved7 = AND vec2(0xffffffffffffffffffffffffffffffffffffffff), vec1
    0xed8: ved8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeed: veed = AND ved8(0xffffffffffffffffffffffffffffffffffffffff), ved7
    0xeee: veee = CALLER 
    0xeef: veef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf04: vf04 = AND veef(0xffffffffffffffffffffffffffffffffffffffff), veee
    0xf05: vf05 = EQ vf04, veed
    0xf06: vf06 = ISZERO vf05
    0xf07: vf07 = ISZERO vf06
    0xf08: vf08(0xf10) = CONST 
    0xf0b: JUMPI vf08(0xf10), vf07

    Begin block 0xf0c
    prev=[0xeb4], succ=[]
    =================================
    0xf0c: vf0c(0x0) = CONST 
    0xf0f: REVERT vf0c(0x0), vf0c(0x0)

    Begin block 0xf10
    prev=[0xeb4], succ=[0xf1a, 0xf97]
    =================================
    0xf11: vf11(0x0) = CONST 
    0xf14: vf14 = EQ veb4arg0, vf11(0x0)
    0xf15: vf15 = ISZERO vf14
    0xf16: vf16(0xf97) = CONST 
    0xf19: JUMPI vf16(0xf97), vf15

    Begin block 0xf1a
    prev=[0xf10], succ=[0xf8e, 0xf92]
    =================================
    0xf1a: vf1a(0x3) = CONST 
    0xf1c: vf1c(0x0) = CONST 
    0xf1f: vf1f = SLOAD vf1a(0x3)
    0xf21: vf21(0x100) = CONST 
    0xf24: vf24(0x1) = EXP vf21(0x100), vf1c(0x0)
    0xf26: vf26 = DIV vf1f, vf24(0x1)
    0xf27: vf27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3c: vf3c = AND vf27(0xffffffffffffffffffffffffffffffffffffffff), vf26
    0xf3d: vf3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf52: vf52 = AND vf3d(0xffffffffffffffffffffffffffffffffffffffff), vf3c
    0xf53: vf53(0x8fc) = CONST 
    0xf56: vf56 = ADDRESS 
    0xf57: vf57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6c: vf6c = AND vf57(0xffffffffffffffffffffffffffffffffffffffff), vf56
    0xf6d: vf6d = BALANCE vf6c
    0xf70: vf70 = ISZERO vf6d
    0xf71: vf71 = MUL vf70, vf53(0x8fc)
    0xf73: vf73(0x40) = CONST 
    0xf75: vf75 = MLOAD vf73(0x40)
    0xf76: vf76(0x0) = CONST 
    0xf78: vf78(0x40) = CONST 
    0xf7a: vf7a = MLOAD vf78(0x40)
    0xf7d: vf7d = SUB vf75, vf7a
    0xf82: vf82 = CALL vf71, vf52, vf6d, vf7a, vf7d, vf7a, vf76(0x0)
    0xf88: vf88 = ISZERO vf82
    0xf89: vf89 = ISZERO vf88
    0xf8a: vf8a(0xf92) = CONST 
    0xf8d: JUMPI vf8a(0xf92), vf89

    Begin block 0xf8e
    prev=[0xf1a], succ=[]
    =================================
    0xf8e: vf8e(0x0) = CONST 
    0xf91: REVERT vf8e(0x0), vf8e(0x0)

    Begin block 0xf92
    prev=[0xf1a], succ=[0xe360]
    =================================
    0xf93: vf93(0xe360) = CONST 
    0xf96: JUMP vf93(0xe360)

    Begin block 0xe360
    prev=[0xf92], succ=[]
    =================================
    0xe362: RETURNPRIVATE veb4arg1

    Begin block 0xf97
    prev=[0xf10], succ=[0xff5, 0xff9]
    =================================
    0xf98: vf98(0x3) = CONST 
    0xf9a: vf9a(0x0) = CONST 
    0xf9d: vf9d = SLOAD vf98(0x3)
    0xf9f: vf9f(0x100) = CONST 
    0xfa2: vfa2(0x1) = EXP vf9f(0x100), vf9a(0x0)
    0xfa4: vfa4 = DIV vf9d, vfa2(0x1)
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfba: vfba = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vfa4
    0xfbb: vfbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd0: vfd0 = AND vfbb(0xffffffffffffffffffffffffffffffffffffffff), vfba
    0xfd1: vfd1(0x8fc) = CONST 
    0xfd7: vfd7 = ISZERO veb4arg0
    0xfd8: vfd8 = MUL vfd7, vfd1(0x8fc)
    0xfda: vfda(0x40) = CONST 
    0xfdc: vfdc = MLOAD vfda(0x40)
    0xfdd: vfdd(0x0) = CONST 
    0xfdf: vfdf(0x40) = CONST 
    0xfe1: vfe1 = MLOAD vfdf(0x40)
    0xfe4: vfe4 = SUB vfdc, vfe1
    0xfe9: vfe9 = CALL vfd8, vfd0, veb4arg0, vfe1, vfe4, vfe1, vfdd(0x0)
    0xfef: vfef = ISZERO vfe9
    0xff0: vff0 = ISZERO vfef
    0xff1: vff1(0xff9) = CONST 
    0xff4: JUMPI vff1(0xff9), vff0

    Begin block 0xff5
    prev=[0xf97], succ=[]
    =================================
    0xff5: vff5(0x0) = CONST 
    0xff8: REVERT vff5(0x0), vff5(0x0)

    Begin block 0xff9
    prev=[0xf97], succ=[0xe382]
    =================================
    0x6780: v6780(0xe382) = CONST 
    0x67a0: JUMP v6780(0xe382)

    Begin block 0xe382
    prev=[0xff9], succ=[]
    =================================
    0xe384: RETURNPRIVATE veb4arg1

}

