// ---- Gigahorse recovered facts ----
// Contract: b04_contract_131
// Public functions (17):
//   ChangeToken(address)  [0xa923c109]
//   SetInRate(uint256)  [0x662bca97]
//   SetLot(uint256)  [0x6f6541e0]
//   SetOutRate(uint256)  [0xdb8e9043]
//   TokensIn(uint256)  [0x2a5b51c3]
//   TokensOut()  [0xa1e9f5e]
//   WithdrawEther(uint256)  [0x384db9fc]
//   WithdrawToken(address,uint256)  [0x992ee874]
//   fallback()  [0x00000000]
//   inRate()  [0x880fc14c]
//   leveRage()  [0xc42edf88]
//   minLot()  [0xafbd3b7f]
//   minRate()  [0xcb60443]
//   outRate()  [0x26cb2257]
//   owner()  [0x8da5cb5b]
//   token()  [0xfc0c546a]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (7 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
// Access-guarded functions (5):
//   ChangeToken(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   SetInRate(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   SetLot(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   SetOutRate(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1226c]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x786c: v786c(0x1226c) = CONST 
    0x788c: JUMPI v786c(0x1226c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x12c6c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xa1e9f5e) = CONST 
    0x3c: v3c = EQ v37(0xa1e9f5e), v35
    0x826c: v826c(0x12c6c) = CONST 
    0x828c: JUMPI v826c(0x12c6c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1366c]
    =================================
    0x42: v42(0xcb60443) = CONST 
    0x47: v47 = EQ v42(0xcb60443), v35
    0x8c6c: v8c6c(0x1366c) = CONST 
    0x8c8c: JUMPI v8c6c(0x1366c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1406c]
    =================================
    0x4d: v4d(0x26cb2257) = CONST 
    0x52: v52 = EQ v4d(0x26cb2257), v35
    0x966c: v966c(0x1406c) = CONST 
    0x968c: JUMPI v966c(0x1406c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x14a6c]
    =================================
    0x58: v58(0x2a5b51c3) = CONST 
    0x5d: v5d = EQ v58(0x2a5b51c3), v35
    0xa06c: va06c(0x14a6c) = CONST 
    0xa08c: JUMPI va06c(0x14a6c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1546c]
    =================================
    0x63: v63(0x384db9fc) = CONST 
    0x68: v68 = EQ v63(0x384db9fc), v35
    0xaa6c: vaa6c(0x1546c) = CONST 
    0xaa8c: JUMPI vaa6c(0x1546c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x15e6c]
    =================================
    0x6e: v6e(0x662bca97) = CONST 
    0x73: v73 = EQ v6e(0x662bca97), v35
    0xb46c: vb46c(0x15e6c) = CONST 
    0xb48c: JUMPI vb46c(0x15e6c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1686c]
    =================================
    0x79: v79(0x6f6541e0) = CONST 
    0x7e: v7e = EQ v79(0x6f6541e0), v35
    0xbe6c: vbe6c(0x1686c) = CONST 
    0xbe8c: JUMPI vbe6c(0x1686c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1726c]
    =================================
    0x84: v84(0x880fc14c) = CONST 
    0x89: v89 = EQ v84(0x880fc14c), v35
    0xc86c: vc86c(0x1726c) = CONST 
    0xc88c: JUMPI vc86c(0x1726c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x17c6c]
    =================================
    0x8f: v8f(0x8da5cb5b) = CONST 
    0x94: v94 = EQ v8f(0x8da5cb5b), v35
    0xd26c: vd26c(0x17c6c) = CONST 
    0xd28c: JUMPI vd26c(0x17c6c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1866c]
    =================================
    0x9a: v9a(0x992ee874) = CONST 
    0x9f: v9f = EQ v9a(0x992ee874), v35
    0xdc6c: vdc6c(0x1866c) = CONST 
    0xdc8c: JUMPI vdc6c(0x1866c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1906c]
    =================================
    0xa5: va5(0xa923c109) = CONST 
    0xaa: vaa = EQ va5(0xa923c109), v35
    0xe66c: ve66c(0x1906c) = CONST 
    0xe68c: JUMPI ve66c(0x1906c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x19a6c]
    =================================
    0xb0: vb0(0xafbd3b7f) = CONST 
    0xb5: vb5 = EQ vb0(0xafbd3b7f), v35
    0xf06c: vf06c(0x19a6c) = CONST 
    0xf08c: JUMPI vf06c(0x19a6c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x1a46c]
    =================================
    0xbb: vbb(0xc42edf88) = CONST 
    0xc0: vc0 = EQ vbb(0xc42edf88), v35
    0xfa6c: vfa6c(0x1a46c) = CONST 
    0xfa8c: JUMPI vfa6c(0x1a46c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x1ae6c]
    =================================
    0xc6: vc6(0xdb8e9043) = CONST 
    0xcb: vcb = EQ vc6(0xdb8e9043), v35
    0x1046c: v1046c(0x1ae6c) = CONST 
    0x1048c: JUMPI v1046c(0x1ae6c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x1b86c]
    =================================
    0xd1: vd1(0xf2fde38b) = CONST 
    0xd6: vd6 = EQ vd1(0xf2fde38b), v35
    0x10e6c: v10e6c(0x1b86c) = CONST 
    0x10e8c: JUMPI v10e6c(0x1b86c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x1226c, 0x1c26c]
    =================================
    0xdc: vdc(0xfc0c546a) = CONST 
    0xe1: ve1 = EQ vdc(0xfc0c546a), v35
    0x1186c: v1186c(0x1c26c) = CONST 
    0x1188c: JUMPI v1186c(0x1c26c), ve1

    Begin block 0x1226c
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x1228c: v1228c(0xe6) = CONST 
    0x122ac: CALLPRIVATE v1228c(0xe6)

    Begin block 0x1c26c
    prev=[0xdb], succ=[]
    =================================
    0x1c28c: v1c28c(0x37f) = CONST 
    0x1c2ac: CALLPRIVATE v1c28c(0x37f)

    Begin block 0x1b86c
    prev=[0xd0], succ=[]
    =================================
    0x1b88c: v1b88c(0x346) = CONST 
    0x1b8ac: CALLPRIVATE v1b88c(0x346)

    Begin block 0x1ae6c
    prev=[0xc5], succ=[]
    =================================
    0x1ae8c: v1ae8c(0x323) = CONST 
    0x1aeac: CALLPRIVATE v1ae8c(0x323)

    Begin block 0x1a46c
    prev=[0xba], succ=[]
    =================================
    0x1a48c: v1a48c(0x2fa) = CONST 
    0x1a4ac: CALLPRIVATE v1a48c(0x2fa)

    Begin block 0x19a6c
    prev=[0xaf], succ=[]
    =================================
    0x19a8c: v19a8c(0x2d1) = CONST 
    0x19aac: CALLPRIVATE v19a8c(0x2d1)

    Begin block 0x1906c
    prev=[0xa4], succ=[]
    =================================
    0x1908c: v1908c(0x298) = CONST 
    0x190ac: CALLPRIVATE v1908c(0x298)

    Begin block 0x1866c
    prev=[0x99], succ=[]
    =================================
    0x1868c: v1868c(0x256) = CONST 
    0x186ac: CALLPRIVATE v1868c(0x256)

    Begin block 0x17c6c
    prev=[0x8e], succ=[]
    =================================
    0x17c8c: v17c8c(0x201) = CONST 
    0x17cac: CALLPRIVATE v17c8c(0x201)

    Begin block 0x1726c
    prev=[0x83], succ=[]
    =================================
    0x1728c: v1728c(0x1d8) = CONST 
    0x172ac: CALLPRIVATE v1728c(0x1d8)

    Begin block 0x1686c
    prev=[0x78], succ=[]
    =================================
    0x1688c: v1688c(0x1b5) = CONST 
    0x168ac: CALLPRIVATE v1688c(0x1b5)

    Begin block 0x15e6c
    prev=[0x6d], succ=[]
    =================================
    0x15e8c: v15e8c(0x192) = CONST 
    0x15eac: CALLPRIVATE v15e8c(0x192)

    Begin block 0x1546c
    prev=[0x62], succ=[]
    =================================
    0x1548c: v1548c(0x16f) = CONST 
    0x154ac: CALLPRIVATE v1548c(0x16f)

    Begin block 0x14a6c
    prev=[0x57], succ=[]
    =================================
    0x14a8c: v14a8c(0x14c) = CONST 
    0x14aac: CALLPRIVATE v14a8c(0x14c)

    Begin block 0x1406c
    prev=[0x4c], succ=[]
    =================================
    0x1408c: v1408c(0x123) = CONST 
    0x140ac: CALLPRIVATE v1408c(0x123)

    Begin block 0x1366c
    prev=[0x41], succ=[]
    =================================
    0x1368c: v1368c(0xfa) = CONST 
    0x136ac: CALLPRIVATE v1368c(0xfa)

    Begin block 0x12c6c
    prev=[0xd], succ=[]
    =================================
    0x12c8c: v12c8c(0xf0) = CONST 
    0x12cac: CALLPRIVATE v12c8c(0xf0)

}

function outRate()() public {
    Begin block 0x123
    prev=[], succ=[0x12a, 0x12e]
    =================================
    0x124: v124 = CALLVALUE 
    0x125: v125 = ISZERO v124
    0x126: v126(0x12e) = CONST 
    0x129: JUMPI v126(0x12e), v125

    Begin block 0x12a
    prev=[0x123], succ=[]
    =================================
    0x12a: v12a(0x0) = CONST 
    0x12d: REVERT v12a(0x0), v12a(0x0)

    Begin block 0x12e
    prev=[0x123], succ=[0x6d0]
    =================================
    0x12f: v12f(0x136) = CONST 
    0x132: v132(0x6d0) = CONST 
    0x135: JUMP v132(0x6d0)

    Begin block 0x6d0
    prev=[0x12e], succ=[0x136]
    =================================
    0x6d1: v6d1(0x3) = CONST 
    0x6d3: v6d3 = SLOAD v6d1(0x3)
    0x6d5: JUMP v12f(0x136)

    Begin block 0x136
    prev=[0x6d0], succ=[]
    =================================
    0x137: v137(0x40) = CONST 
    0x139: v139 = MLOAD v137(0x40)
    0x13d: MSTORE v139, v6d3
    0x13e: v13e(0x20) = CONST 
    0x140: v140 = ADD v13e(0x20), v139
    0x144: v144(0x40) = CONST 
    0x146: v146 = MLOAD v144(0x40)
    0x149: v149 = SUB v140, v146
    0x14b: RETURN v146, v149

}

function TokensIn(uint256)() public {
    Begin block 0x14c
    prev=[], succ=[0x153, 0x157]
    =================================
    0x14d: v14d = CALLVALUE 
    0x14e: v14e = ISZERO v14d
    0x14f: v14f(0x157) = CONST 
    0x152: JUMPI v14f(0x157), v14e

    Begin block 0x153
    prev=[0x14c], succ=[]
    =================================
    0x153: v153(0x0) = CONST 
    0x156: REVERT v153(0x0), v153(0x0)

    Begin block 0x157
    prev=[0x14c], succ=[0x6d6]
    =================================
    0x158: v158(0x16d) = CONST 
    0x15b: v15b(0x4) = CONST 
    0x15f: v15f = CALLDATALOAD v15b(0x4)
    0x161: v161(0x20) = CONST 
    0x163: v163(0x24) = ADD v161(0x20), v15b(0x4)
    0x169: v169(0x6d6) = CONST 
    0x16c: JUMP v169(0x6d6)

    Begin block 0x6d6
    prev=[0x157], succ=[0x6e6, 0x6ea]
    =================================
    0x6d7: v6d7(0x0) = CONST 
    0x6da: v6da(0x0) = CONST 
    0x6dd: v6dd(0x2) = CONST 
    0x6df: v6df = SLOAD v6dd(0x2)
    0x6e0: v6e0 = EQ v6df, v6da(0x0)
    0x6e1: v6e1 = ISZERO v6e0
    0x6e2: v6e2(0x6ea) = CONST 
    0x6e5: JUMPI v6e2(0x6ea), v6e1

    Begin block 0x6e6
    prev=[0x6d6], succ=[]
    =================================
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: REVERT v6e6(0x0), v6e6(0x0)

    Begin block 0x6ea
    prev=[0x6d6], succ=[0x70d, 0x70e]
    =================================
    0x6eb: v6eb(0x2) = CONST 
    0x6ed: v6ed = SLOAD v6eb(0x2)
    0x6ee: v6ee = ADDRESS 
    0x6ef: v6ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x704: v704 = AND v6ef(0xffffffffffffffffffffffffffffffffffffffff), v6ee
    0x705: v705 = BALANCE v704
    0x707: v707 = ISZERO v6ed
    0x708: v708 = ISZERO v707
    0x709: v709(0x70e) = CONST 
    0x70c: JUMPI v709(0x70e), v708

    Begin block 0x70d
    prev=[0x6ea], succ=[]
    =================================
    0x70d: THROW 

    Begin block 0x70e
    prev=[0x6ea], succ=[0x71a, 0x71d]
    =================================
    0x70f: v70f = DIV v705, v6ed
    0x714: v714 = GT v15f, v70f
    0x715: v715 = ISZERO v714
    0x716: v716(0x71d) = CONST 
    0x719: JUMPI v716(0x71d), v715

    Begin block 0x71a
    prev=[0x70e], succ=[0x71d]
    =================================
    0x3206: v3206(0x71d) = CONST 
    0x3226: JUMP v3206(0x71d)

    Begin block 0x71d
    prev=[0x70e, 0x71a], succ=[0x728, 0x72c]
    =================================
    0x71d_0x3: v71d_3 = PHI v15f, v70f
    0x71e: v71e(0x5) = CONST 
    0x720: v720 = SLOAD v71e(0x5)
    0x722: v722 = LT v71d_3, v720
    0x723: v723 = ISZERO v722
    0x724: v724(0x72c) = CONST 
    0x727: JUMPI v724(0x72c), v723

    Begin block 0x728
    prev=[0x71d], succ=[]
    =================================
    0x728: v728(0x0) = CONST 
    0x72b: REVERT v728(0x0), v728(0x0)

    Begin block 0x72c
    prev=[0x71d], succ=[0x829, 0x82d]
    =================================
    0x72c_0x3: v72c_3 = PHI v15f, v70f
    0x72d: v72d(0x1) = CONST 
    0x72f: v72f(0x0) = CONST 
    0x732: v732 = SLOAD v72d(0x1)
    0x734: v734(0x100) = CONST 
    0x737: v737(0x1) = EXP v734(0x100), v72f(0x0)
    0x739: v739 = DIV v732, v737(0x1)
    0x73a: v73a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74f: v74f = AND v73a(0xffffffffffffffffffffffffffffffffffffffff), v739
    0x750: v750(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x765: v765 = AND v750(0xffffffffffffffffffffffffffffffffffffffff), v74f
    0x766: v766(0x23b872dd) = CONST 
    0x76b: v76b = CALLER 
    0x76c: v76c = ADDRESS 
    0x76e: v76e(0x0) = CONST 
    0x770: v770(0x40) = CONST 
    0x772: v772 = MLOAD v770(0x40)
    0x773: v773(0x20) = CONST 
    0x775: v775 = ADD v773(0x20), v772
    0x776: MSTORE v775, v76e(0x0)
    0x777: v777(0x40) = CONST 
    0x779: v779 = MLOAD v777(0x40)
    0x77b: v77b(0xffffffff) = CONST 
    0x780: v780(0x23b872dd) = AND v77b(0xffffffff), v766(0x23b872dd)
    0x781: v781(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x79f: v79f(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v781(0x100000000000000000000000000000000000000000000000000000000), v780(0x23b872dd)
    0x7a1: MSTORE v779, v79f(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x7a2: v7a2(0x4) = CONST 
    0x7a4: v7a4 = ADD v7a2(0x4), v779
    0x7a7: v7a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7bc: v7bc = AND v7a7(0xffffffffffffffffffffffffffffffffffffffff), v76b
    0x7bd: v7bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d2: v7d2 = AND v7bd(0xffffffffffffffffffffffffffffffffffffffff), v7bc
    0x7d4: MSTORE v7a4, v7d2
    0x7d5: v7d5(0x20) = CONST 
    0x7d7: v7d7 = ADD v7d5(0x20), v7a4
    0x7d9: v7d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ee: v7ee = AND v7d9(0xffffffffffffffffffffffffffffffffffffffff), v76c
    0x7ef: v7ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x804: v804 = AND v7ef(0xffffffffffffffffffffffffffffffffffffffff), v7ee
    0x806: MSTORE v7d7, v804
    0x807: v807(0x20) = CONST 
    0x809: v809 = ADD v807(0x20), v7d7
    0x80c: MSTORE v809, v72c_3
    0x80d: v80d(0x20) = CONST 
    0x80f: v80f = ADD v80d(0x20), v809
    0x815: v815(0x20) = CONST 
    0x817: v817(0x40) = CONST 
    0x819: v819 = MLOAD v817(0x40)
    0x81c: v81c = SUB v80f, v819
    0x81e: v81e(0x0) = CONST 
    0x822: v822 = EXTCODESIZE v765
    0x823: v823 = ISZERO v822
    0x824: v824 = ISZERO v823
    0x825: v825(0x82d) = CONST 
    0x828: JUMPI v825(0x82d), v824

    Begin block 0x829
    prev=[0x72c], succ=[]
    =================================
    0x829: v829(0x0) = CONST 
    0x82c: REVERT v829(0x0), v829(0x0)

    Begin block 0x82d
    prev=[0x72c], succ=[0x83a, 0x83e]
    =================================
    0x82e: v82e(0x2c6) = CONST 
    0x831: v831 = GAS 
    0x832: v832 = SUB v831, v82e(0x2c6)
    0x833: v833 = CALL v832, v765, v81e(0x0), v819, v81c, v819, v815(0x20)
    0x834: v834 = ISZERO v833
    0x835: v835 = ISZERO v834
    0x836: v836(0x83e) = CONST 
    0x839: JUMPI v836(0x83e), v835

    Begin block 0x83a
    prev=[0x82d], succ=[]
    =================================
    0x83a: v83a(0x0) = CONST 
    0x83d: REVERT v83a(0x0), v83a(0x0)

    Begin block 0x83e
    prev=[0x82d], succ=[0x84f, 0x853]
    =================================
    0x842: v842(0x40) = CONST 
    0x844: v844 = MLOAD v842(0x40)
    0x846: v846 = MLOAD v844
    0x849: v849 = ISZERO v846
    0x84a: v84a = ISZERO v849
    0x84b: v84b(0x853) = CONST 
    0x84e: JUMPI v84b(0x853), v84a

    Begin block 0x84f
    prev=[0x83e], succ=[]
    =================================
    0x84f: v84f(0x0) = CONST 
    0x852: REVERT v84f(0x0), v84f(0x0)

    Begin block 0x853
    prev=[0x83e], succ=[0x896, 0x89a]
    =================================
    0x853_0x3: v853_3 = PHI v15f, v70f
    0x854: v854(0x2) = CONST 
    0x856: v856 = SLOAD v854(0x2)
    0x858: v858 = MUL v853_3, v856
    0x85b: v85b = CALLER 
    0x85c: v85c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x871: v871 = AND v85c(0xffffffffffffffffffffffffffffffffffffffff), v85b
    0x872: v872(0x8fc) = CONST 
    0x878: v878 = ISZERO v858
    0x879: v879 = MUL v878, v872(0x8fc)
    0x87b: v87b(0x40) = CONST 
    0x87d: v87d = MLOAD v87b(0x40)
    0x87e: v87e(0x0) = CONST 
    0x880: v880(0x40) = CONST 
    0x882: v882 = MLOAD v880(0x40)
    0x885: v885 = SUB v87d, v882
    0x88a: v88a = CALL v879, v871, v858, v882, v885, v882, v87e(0x0)
    0x890: v890 = ISZERO v88a
    0x891: v891 = ISZERO v890
    0x892: v892(0x89a) = CONST 
    0x895: JUMPI v892(0x89a), v891

    Begin block 0x896
    prev=[0x853], succ=[]
    =================================
    0x896: v896(0x0) = CONST 
    0x899: REVERT v896(0x0), v896(0x0)

    Begin block 0x89a
    prev=[0x853], succ=[0x8b1, 0x8c7]
    =================================
    0x89a_0x3: v89a_3 = PHI v15f, v70f
    0x89b: v89b(0x6) = CONST 
    0x89d: v89d = SLOAD v89b(0x6)
    0x89f: v89f = MUL v89a_3, v89d
    0x8a0: v8a0(0x2) = CONST 
    0x8a2: v8a2 = SLOAD v8a0(0x2)
    0x8a3: v8a3 = SUB v8a2, v89f
    0x8a6: v8a6(0x4) = CONST 
    0x8a8: v8a8 = SLOAD v8a6(0x4)
    0x8aa: v8aa = LT v8a3, v8a8
    0x8ab: v8ab = ISZERO v8aa
    0x8ac: v8ac = ISZERO v8ab
    0x8ad: v8ad(0x8c7) = CONST 
    0x8b0: JUMPI v8ad(0x8c7), v8ac

    Begin block 0x8b1
    prev=[0x89a], succ=[0x8c7]
    =================================
    0x8b1_0x3: v8b1_3 = PHI v15f, v70f
    0x8b2: v8b2(0x2) = CONST 
    0x8b6: SSTORE v8b2(0x2), v8a3
    0x8b8: v8b8(0x6) = CONST 
    0x8ba: v8ba = SLOAD v8b8(0x6)
    0x8bc: v8bc = MUL v8b1_3, v8ba
    0x8bd: v8bd(0x3) = CONST 
    0x8bf: v8bf = SLOAD v8bd(0x3)
    0x8c0: v8c0 = SUB v8bf, v8bc
    0x8c1: v8c1(0x3) = CONST 
    0x8c5: SSTORE v8c1(0x3), v8c0
    0x3c06: v3c06(0x8c7) = CONST 
    0x3c26: JUMP v3c06(0x8c7)

    Begin block 0x8c7
    prev=[0x89a, 0x8b1], succ=[0x16d]
    =================================
    0x8c7_0x3: v8c7_3 = PHI v15f, v70f
    0x8c8: v8c8 = CALLER 
    0x8c9: v8c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8de: v8de = AND v8c9(0xffffffffffffffffffffffffffffffffffffffff), v8c8
    0x8df: v8df(0x74cf3d18d0ddca79038197ad0dd2c7fa5005ef61a5d1ed190e8a8a437e2fcf10) = CONST 
    0x902: v902(0x40) = CONST 
    0x904: v904 = MLOAD v902(0x40)
    0x908: MSTORE v904, v858
    0x909: v909(0x20) = CONST 
    0x90b: v90b = ADD v909(0x20), v904
    0x90e: MSTORE v90b, v8c7_3
    0x90f: v90f(0x20) = CONST 
    0x911: v911 = ADD v90f(0x20), v90b
    0x916: v916(0x40) = CONST 
    0x918: v918 = MLOAD v916(0x40)
    0x91b: v91b = SUB v911, v918
    0x91d: LOG2 v918, v91b, v8df(0x74cf3d18d0ddca79038197ad0dd2c7fa5005ef61a5d1ed190e8a8a437e2fcf10), v8de
    0x922: JUMP v158(0x16d)

    Begin block 0x16d
    prev=[0x8c7], succ=[]
    =================================
    0x16e: STOP 

}

function WithdrawEther(uint256)() public {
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
    prev=[0x16f], succ=[0x190]
    =================================
    0x17b: v17b(0x190) = CONST 
    0x17e: v17e(0x4) = CONST 
    0x182: v182 = CALLDATALOAD v17e(0x4)
    0x184: v184(0x20) = CONST 
    0x186: v186(0x24) = ADD v184(0x20), v17e(0x4)
    0x18c: v18c(0x923) = CONST 
    0x18f: CALLPRIVATE v18c(0x923), v182, v17b(0x190)

    Begin block 0x190
    prev=[0x17a], succ=[]
    =================================
    0x191: STOP 

}

function SetInRate(uint256)() public {
    Begin block 0x192
    prev=[], succ=[0x199, 0x19d]
    =================================
    0x193: v193 = CALLVALUE 
    0x194: v194 = ISZERO v193
    0x195: v195(0x19d) = CONST 
    0x198: JUMPI v195(0x19d), v194

    Begin block 0x199
    prev=[0x192], succ=[]
    =================================
    0x199: v199(0x0) = CONST 
    0x19c: REVERT v199(0x0), v199(0x0)

    Begin block 0x19d
    prev=[0x192], succ=[0xa06]
    =================================
    0x19e: v19e(0x1b3) = CONST 
    0x1a1: v1a1(0x4) = CONST 
    0x1a5: v1a5 = CALLDATALOAD v1a1(0x4)
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9(0x24) = ADD v1a7(0x20), v1a1(0x4)
    0x1af: v1af(0xa06) = CONST 
    0x1b2: JUMP v1af(0xa06)

    Begin block 0xa06
    prev=[0x19d], succ=[0xa5d, 0xa61]
    =================================
    0xa07: va07(0x0) = CONST 
    0xa0b: va0b = SLOAD va07(0x0)
    0xa0d: va0d(0x100) = CONST 
    0xa10: va10(0x1) = EXP va0d(0x100), va07(0x0)
    0xa12: va12 = DIV va0b, va10(0x1)
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), va12
    0xa29: va29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3e: va3e = AND va29(0xffffffffffffffffffffffffffffffffffffffff), va28
    0xa3f: va3f = CALLER 
    0xa40: va40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa55: va55 = AND va40(0xffffffffffffffffffffffffffffffffffffffff), va3f
    0xa56: va56 = EQ va55, va3e
    0xa57: va57 = ISZERO va56
    0xa58: va58 = ISZERO va57
    0xa59: va59(0xa61) = CONST 
    0xa5c: JUMPI va59(0xa61), va58

    Begin block 0xa5d
    prev=[0xa06], succ=[]
    =================================
    0xa5d: va5d(0x0) = CONST 
    0xa60: REVERT va5d(0x0), va5d(0x0)

    Begin block 0xa61
    prev=[0xa06], succ=[0x1b3]
    =================================
    0xa63: va63(0x2) = CONST 
    0xa67: SSTORE va63(0x2), v1a5
    0xa6a: JUMP v19e(0x1b3)

    Begin block 0x1b3
    prev=[0xa61], succ=[]
    =================================
    0x1b4: STOP 

}

function SetLot(uint256)() public {
    Begin block 0x1b5
    prev=[], succ=[0x1bc, 0x1c0]
    =================================
    0x1b6: v1b6 = CALLVALUE 
    0x1b7: v1b7 = ISZERO v1b6
    0x1b8: v1b8(0x1c0) = CONST 
    0x1bb: JUMPI v1b8(0x1c0), v1b7

    Begin block 0x1bc
    prev=[0x1b5], succ=[]
    =================================
    0x1bc: v1bc(0x0) = CONST 
    0x1bf: REVERT v1bc(0x0), v1bc(0x0)

    Begin block 0x1c0
    prev=[0x1b5], succ=[0xa6b]
    =================================
    0x1c1: v1c1(0x1d6) = CONST 
    0x1c4: v1c4(0x4) = CONST 
    0x1c8: v1c8 = CALLDATALOAD v1c4(0x4)
    0x1ca: v1ca(0x20) = CONST 
    0x1cc: v1cc(0x24) = ADD v1ca(0x20), v1c4(0x4)
    0x1d2: v1d2(0xa6b) = CONST 
    0x1d5: JUMP v1d2(0xa6b)

    Begin block 0xa6b
    prev=[0x1c0], succ=[0xac2, 0xac6]
    =================================
    0xa6c: va6c(0x0) = CONST 
    0xa70: va70 = SLOAD va6c(0x0)
    0xa72: va72(0x100) = CONST 
    0xa75: va75(0x1) = EXP va72(0x100), va6c(0x0)
    0xa77: va77 = DIV va70, va75(0x1)
    0xa78: va78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8d: va8d = AND va78(0xffffffffffffffffffffffffffffffffffffffff), va77
    0xa8e: va8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa3: vaa3 = AND va8e(0xffffffffffffffffffffffffffffffffffffffff), va8d
    0xaa4: vaa4 = CALLER 
    0xaa5: vaa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaba: vaba = AND vaa5(0xffffffffffffffffffffffffffffffffffffffff), vaa4
    0xabb: vabb = EQ vaba, vaa3
    0xabc: vabc = ISZERO vabb
    0xabd: vabd = ISZERO vabc
    0xabe: vabe(0xac6) = CONST 
    0xac1: JUMPI vabe(0xac6), vabd

    Begin block 0xac2
    prev=[0xa6b], succ=[]
    =================================
    0xac2: vac2(0x0) = CONST 
    0xac5: REVERT vac2(0x0), vac2(0x0)

    Begin block 0xac6
    prev=[0xa6b], succ=[0xad1, 0xad5]
    =================================
    0xac7: vac7(0x0) = CONST 
    0xaca: vaca = GT v1c8, vac7(0x0)
    0xacb: vacb = ISZERO vaca
    0xacc: vacc = ISZERO vacb
    0xacd: vacd(0xad5) = CONST 
    0xad0: JUMPI vacd(0xad5), vacc

    Begin block 0xad1
    prev=[0xac6], succ=[]
    =================================
    0xad1: vad1(0x0) = CONST 
    0xad4: REVERT vad1(0x0), vad1(0x0)

    Begin block 0xad5
    prev=[0xac6], succ=[0x1d6]
    =================================
    0xad7: vad7(0x5) = CONST 
    0xadb: SSTORE vad7(0x5), v1c8
    0xade: JUMP v1c1(0x1d6)

    Begin block 0x1d6
    prev=[0xad5], succ=[]
    =================================
    0x1d7: STOP 

}

function inRate()() public {
    Begin block 0x1d8
    prev=[], succ=[0x1df, 0x1e3]
    =================================
    0x1d9: v1d9 = CALLVALUE 
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db(0x1e3) = CONST 
    0x1de: JUMPI v1db(0x1e3), v1da

    Begin block 0x1df
    prev=[0x1d8], succ=[]
    =================================
    0x1df: v1df(0x0) = CONST 
    0x1e2: REVERT v1df(0x0), v1df(0x0)

    Begin block 0x1e3
    prev=[0x1d8], succ=[0xadf]
    =================================
    0x1e4: v1e4(0x1eb) = CONST 
    0x1e7: v1e7(0xadf) = CONST 
    0x1ea: JUMP v1e7(0xadf)

    Begin block 0xadf
    prev=[0x1e3], succ=[0x1eb]
    =================================
    0xae0: vae0(0x2) = CONST 
    0xae2: vae2 = SLOAD vae0(0x2)
    0xae4: JUMP v1e4(0x1eb)

    Begin block 0x1eb
    prev=[0xadf], succ=[]
    =================================
    0x1ec: v1ec(0x40) = CONST 
    0x1ee: v1ee = MLOAD v1ec(0x40)
    0x1f2: MSTORE v1ee, vae2
    0x1f3: v1f3(0x20) = CONST 
    0x1f5: v1f5 = ADD v1f3(0x20), v1ee
    0x1f9: v1f9(0x40) = CONST 
    0x1fb: v1fb = MLOAD v1f9(0x40)
    0x1fe: v1fe = SUB v1f5, v1fb
    0x200: RETURN v1fb, v1fe

}

function owner()() public {
    Begin block 0x201
    prev=[], succ=[0x208, 0x20c]
    =================================
    0x202: v202 = CALLVALUE 
    0x203: v203 = ISZERO v202
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x201], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x201], succ=[0xae5]
    =================================
    0x20d: v20d(0x214) = CONST 
    0x210: v210(0xae5) = CONST 
    0x213: JUMP v210(0xae5)

    Begin block 0xae5
    prev=[0x20c], succ=[0x214]
    =================================
    0xae6: vae6(0x0) = CONST 
    0xaea: vaea = SLOAD vae6(0x0)
    0xaec: vaec(0x100) = CONST 
    0xaef: vaef(0x1) = EXP vaec(0x100), vae6(0x0)
    0xaf1: vaf1 = DIV vaea, vaef(0x1)
    0xaf2: vaf2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb07: vb07 = AND vaf2(0xffffffffffffffffffffffffffffffffffffffff), vaf1
    0xb09: JUMP v20d(0x214)

    Begin block 0x214
    prev=[0xae5], succ=[]
    =================================
    0x215: v215(0x40) = CONST 
    0x217: v217 = MLOAD v215(0x40)
    0x21a: v21a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22f: v22f = AND v21a(0xffffffffffffffffffffffffffffffffffffffff), vb07
    0x230: v230(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x245: v245 = AND v230(0xffffffffffffffffffffffffffffffffffffffff), v22f
    0x247: MSTORE v217, v245
    0x248: v248(0x20) = CONST 
    0x24a: v24a = ADD v248(0x20), v217
    0x24e: v24e(0x40) = CONST 
    0x250: v250 = MLOAD v24e(0x40)
    0x253: v253 = SUB v24a, v250
    0x255: RETURN v250, v253

}

function WithdrawToken(address,uint256)() public {
    Begin block 0x256
    prev=[], succ=[0x25d, 0x261]
    =================================
    0x257: v257 = CALLVALUE 
    0x258: v258 = ISZERO v257
    0x259: v259(0x261) = CONST 
    0x25c: JUMPI v259(0x261), v258

    Begin block 0x25d
    prev=[0x256], succ=[]
    =================================
    0x25d: v25d(0x0) = CONST 
    0x260: REVERT v25d(0x0), v25d(0x0)

    Begin block 0x261
    prev=[0x256], succ=[0x296]
    =================================
    0x262: v262(0x296) = CONST 
    0x265: v265(0x4) = CONST 
    0x269: v269 = CALLDATALOAD v265(0x4)
    0x26a: v26a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27f: v27f = AND v26a(0xffffffffffffffffffffffffffffffffffffffff), v269
    0x281: v281(0x20) = CONST 
    0x283: v283(0x24) = ADD v281(0x20), v265(0x4)
    0x288: v288 = CALLDATALOAD v283(0x24)
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c(0x44) = ADD v28a(0x20), v283(0x24)
    0x292: v292(0xb0a) = CONST 
    0x295: CALLPRIVATE v292(0xb0a), v288, v27f, v262(0x296)

    Begin block 0x296
    prev=[0x261], succ=[]
    =================================
    0x297: STOP 

}

function ChangeToken(address)() public {
    Begin block 0x298
    prev=[], succ=[0x29f, 0x2a3]
    =================================
    0x299: v299 = CALLVALUE 
    0x29a: v29a = ISZERO v299
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x298], succ=[]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a2: REVERT v29f(0x0), v29f(0x0)

    Begin block 0x2a3
    prev=[0x298], succ=[0xc5b]
    =================================
    0x2a4: v2a4(0x2cf) = CONST 
    0x2a7: v2a7(0x4) = CONST 
    0x2ab: v2ab = CALLDATALOAD v2a7(0x4)
    0x2ac: v2ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c1: v2c1 = AND v2ac(0xffffffffffffffffffffffffffffffffffffffff), v2ab
    0x2c3: v2c3(0x20) = CONST 
    0x2c5: v2c5(0x24) = ADD v2c3(0x20), v2a7(0x4)
    0x2cb: v2cb(0xc5b) = CONST 
    0x2ce: JUMP v2cb(0xc5b)

    Begin block 0xc5b
    prev=[0x2a3], succ=[0xcb2, 0xcb6]
    =================================
    0xc5c: vc5c(0x0) = CONST 
    0xc60: vc60 = SLOAD vc5c(0x0)
    0xc62: vc62(0x100) = CONST 
    0xc65: vc65(0x1) = EXP vc62(0x100), vc5c(0x0)
    0xc67: vc67 = DIV vc60, vc65(0x1)
    0xc68: vc68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7d: vc7d = AND vc68(0xffffffffffffffffffffffffffffffffffffffff), vc67
    0xc7e: vc7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc93: vc93 = AND vc7e(0xffffffffffffffffffffffffffffffffffffffff), vc7d
    0xc94: vc94 = CALLER 
    0xc95: vc95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcaa: vcaa = AND vc95(0xffffffffffffffffffffffffffffffffffffffff), vc94
    0xcab: vcab = EQ vcaa, vc93
    0xcac: vcac = ISZERO vcab
    0xcad: vcad = ISZERO vcac
    0xcae: vcae(0xcb6) = CONST 
    0xcb1: JUMPI vcae(0xcb6), vcad

    Begin block 0xcb2
    prev=[0xc5b], succ=[]
    =================================
    0xcb2: vcb2(0x0) = CONST 
    0xcb5: REVERT vcb2(0x0), vcb2(0x0)

    Begin block 0xcb6
    prev=[0xc5b], succ=[0xcd6, 0xcda]
    =================================
    0xcb7: vcb7(0x0) = CONST 
    0xcba: vcba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccf: vccf = AND vcba(0xffffffffffffffffffffffffffffffffffffffff), v2c1
    0xcd0: vcd0 = EQ vccf, vcb7(0x0)
    0xcd1: vcd1 = ISZERO vcd0
    0xcd2: vcd2(0xcda) = CONST 
    0xcd5: JUMPI vcd2(0xcda), vcd1

    Begin block 0xcd6
    prev=[0xcb6], succ=[]
    =================================
    0xcd6: vcd6(0x0) = CONST 
    0xcd9: REVERT vcd6(0x0), vcd6(0x0)

    Begin block 0xcda
    prev=[0xcb6], succ=[0x2cf]
    =================================
    0xcdc: vcdc(0x1) = CONST 
    0xcde: vcde(0x0) = CONST 
    0xce0: vce0(0x100) = CONST 
    0xce3: vce3(0x1) = EXP vce0(0x100), vcde(0x0)
    0xce5: vce5 = SLOAD vcdc(0x1)
    0xce7: vce7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfc: vcfc(0xffffffffffffffffffffffffffffffffffffffff) = MUL vce7(0xffffffffffffffffffffffffffffffffffffffff), vce3(0x1)
    0xcfd: vcfd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcfc(0xffffffffffffffffffffffffffffffffffffffff)
    0xcfe: vcfe = AND vcfd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vce5
    0xd01: vd01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd16: vd16 = AND vd01(0xffffffffffffffffffffffffffffffffffffffff), v2c1
    0xd17: vd17 = MUL vd16, vce3(0x1)
    0xd18: vd18 = OR vd17, vcfe
    0xd1a: SSTORE vcdc(0x1), vd18
    0xd1d: JUMP v2a4(0x2cf)

    Begin block 0x2cf
    prev=[0xcda], succ=[]
    =================================
    0x2d0: STOP 

}

function minLot()() public {
    Begin block 0x2d1
    prev=[], succ=[0x2d8, 0x2dc]
    =================================
    0x2d2: v2d2 = CALLVALUE 
    0x2d3: v2d3 = ISZERO v2d2
    0x2d4: v2d4(0x2dc) = CONST 
    0x2d7: JUMPI v2d4(0x2dc), v2d3

    Begin block 0x2d8
    prev=[0x2d1], succ=[]
    =================================
    0x2d8: v2d8(0x0) = CONST 
    0x2db: REVERT v2d8(0x0), v2d8(0x0)

    Begin block 0x2dc
    prev=[0x2d1], succ=[0xd1e]
    =================================
    0x2dd: v2dd(0x2e4) = CONST 
    0x2e0: v2e0(0xd1e) = CONST 
    0x2e3: JUMP v2e0(0xd1e)

    Begin block 0xd1e
    prev=[0x2dc], succ=[0x2e4]
    =================================
    0xd1f: vd1f(0x5) = CONST 
    0xd21: vd21 = SLOAD vd1f(0x5)
    0xd23: JUMP v2dd(0x2e4)

    Begin block 0x2e4
    prev=[0xd1e], succ=[]
    =================================
    0x2e5: v2e5(0x40) = CONST 
    0x2e7: v2e7 = MLOAD v2e5(0x40)
    0x2eb: MSTORE v2e7, vd21
    0x2ec: v2ec(0x20) = CONST 
    0x2ee: v2ee = ADD v2ec(0x20), v2e7
    0x2f2: v2f2(0x40) = CONST 
    0x2f4: v2f4 = MLOAD v2f2(0x40)
    0x2f7: v2f7 = SUB v2ee, v2f4
    0x2f9: RETURN v2f4, v2f7

}

function leveRage()() public {
    Begin block 0x2fa
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fb: v2fb = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fb
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2fa], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2fa], succ=[0xd24]
    =================================
    0x306: v306(0x30d) = CONST 
    0x309: v309(0xd24) = CONST 
    0x30c: JUMP v309(0xd24)

    Begin block 0xd24
    prev=[0x305], succ=[0x30d]
    =================================
    0xd25: vd25(0x6) = CONST 
    0xd27: vd27 = SLOAD vd25(0x6)
    0xd29: JUMP v306(0x30d)

    Begin block 0x30d
    prev=[0xd24], succ=[]
    =================================
    0x30e: v30e(0x40) = CONST 
    0x310: v310 = MLOAD v30e(0x40)
    0x314: MSTORE v310, vd27
    0x315: v315(0x20) = CONST 
    0x317: v317 = ADD v315(0x20), v310
    0x31b: v31b(0x40) = CONST 
    0x31d: v31d = MLOAD v31b(0x40)
    0x320: v320 = SUB v317, v31d
    0x322: RETURN v31d, v320

}

function SetOutRate(uint256)() public {
    Begin block 0x323
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x324: v324 = CALLVALUE 
    0x325: v325 = ISZERO v324
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x323], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x323], succ=[0xd2a]
    =================================
    0x32f: v32f(0x344) = CONST 
    0x332: v332(0x4) = CONST 
    0x336: v336 = CALLDATALOAD v332(0x4)
    0x338: v338(0x20) = CONST 
    0x33a: v33a(0x24) = ADD v338(0x20), v332(0x4)
    0x340: v340(0xd2a) = CONST 
    0x343: JUMP v340(0xd2a)

    Begin block 0xd2a
    prev=[0x32e], succ=[0xd81, 0xd85]
    =================================
    0xd2b: vd2b(0x0) = CONST 
    0xd2f: vd2f = SLOAD vd2b(0x0)
    0xd31: vd31(0x100) = CONST 
    0xd34: vd34(0x1) = EXP vd31(0x100), vd2b(0x0)
    0xd36: vd36 = DIV vd2f, vd34(0x1)
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4c: vd4c = AND vd37(0xffffffffffffffffffffffffffffffffffffffff), vd36
    0xd4d: vd4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd62: vd62 = AND vd4d(0xffffffffffffffffffffffffffffffffffffffff), vd4c
    0xd63: vd63 = CALLER 
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd79: vd79 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd63
    0xd7a: vd7a = EQ vd79, vd62
    0xd7b: vd7b = ISZERO vd7a
    0xd7c: vd7c = ISZERO vd7b
    0xd7d: vd7d(0xd85) = CONST 
    0xd80: JUMPI vd7d(0xd85), vd7c

    Begin block 0xd81
    prev=[0xd2a], succ=[]
    =================================
    0xd81: vd81(0x0) = CONST 
    0xd84: REVERT vd81(0x0), vd81(0x0)

    Begin block 0xd85
    prev=[0xd2a], succ=[0x344]
    =================================
    0xd87: vd87(0x3) = CONST 
    0xd8b: SSTORE vd87(0x3), v336
    0xd8e: JUMP v32f(0x344)

    Begin block 0x344
    prev=[0xd85], succ=[]
    =================================
    0x345: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x346
    prev=[], succ=[0x34d, 0x351]
    =================================
    0x347: v347 = CALLVALUE 
    0x348: v348 = ISZERO v347
    0x349: v349(0x351) = CONST 
    0x34c: JUMPI v349(0x351), v348

    Begin block 0x34d
    prev=[0x346], succ=[]
    =================================
    0x34d: v34d(0x0) = CONST 
    0x350: REVERT v34d(0x0), v34d(0x0)

    Begin block 0x351
    prev=[0x346], succ=[0xd8f]
    =================================
    0x352: v352(0x37d) = CONST 
    0x355: v355(0x4) = CONST 
    0x359: v359 = CALLDATALOAD v355(0x4)
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36f: v36f = AND v35a(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x371: v371(0x20) = CONST 
    0x373: v373(0x24) = ADD v371(0x20), v355(0x4)
    0x379: v379(0xd8f) = CONST 
    0x37c: JUMP v379(0xd8f)

    Begin block 0xd8f
    prev=[0x351], succ=[0xde6, 0xdea]
    =================================
    0xd90: vd90(0x0) = CONST 
    0xd94: vd94 = SLOAD vd90(0x0)
    0xd96: vd96(0x100) = CONST 
    0xd99: vd99(0x1) = EXP vd96(0x100), vd90(0x0)
    0xd9b: vd9b = DIV vd94, vd99(0x1)
    0xd9c: vd9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb1: vdb1 = AND vd9c(0xffffffffffffffffffffffffffffffffffffffff), vd9b
    0xdb2: vdb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc7: vdc7 = AND vdb2(0xffffffffffffffffffffffffffffffffffffffff), vdb1
    0xdc8: vdc8 = CALLER 
    0xdc9: vdc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdde: vdde = AND vdc9(0xffffffffffffffffffffffffffffffffffffffff), vdc8
    0xddf: vddf = EQ vdde, vdc7
    0xde0: vde0 = ISZERO vddf
    0xde1: vde1 = ISZERO vde0
    0xde2: vde2(0xdea) = CONST 
    0xde5: JUMPI vde2(0xdea), vde1

    Begin block 0xde6
    prev=[0xd8f], succ=[]
    =================================
    0xde6: vde6(0x0) = CONST 
    0xde9: REVERT vde6(0x0), vde6(0x0)

    Begin block 0xdea
    prev=[0xd8f], succ=[0x37d]
    =================================
    0xdec: vdec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe01: ve01 = AND vdec(0xffffffffffffffffffffffffffffffffffffffff), v36f
    0xe02: ve02(0x0) = CONST 
    0xe06: ve06 = SLOAD ve02(0x0)
    0xe08: ve08(0x100) = CONST 
    0xe0b: ve0b(0x1) = EXP ve08(0x100), ve02(0x0)
    0xe0d: ve0d = DIV ve06, ve0b(0x1)
    0xe0e: ve0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe23: ve23 = AND ve0e(0xffffffffffffffffffffffffffffffffffffffff), ve0d
    0xe24: ve24(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe39: ve39 = AND ve24(0xffffffffffffffffffffffffffffffffffffffff), ve23
    0xe3a: ve3a(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xe5b: ve5b(0x40) = CONST 
    0xe5d: ve5d = MLOAD ve5b(0x40)
    0xe5e: ve5e(0x40) = CONST 
    0xe60: ve60 = MLOAD ve5e(0x40)
    0xe63: ve63 = SUB ve5d, ve60
    0xe65: LOG3 ve60, ve63, ve3a(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve39, ve01
    0xe67: ve67(0x0) = CONST 
    0xe6a: ve6a(0x100) = CONST 
    0xe6d: ve6d(0x1) = EXP ve6a(0x100), ve67(0x0)
    0xe6f: ve6f = SLOAD ve67(0x0)
    0xe71: ve71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe86: ve86(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve71(0xffffffffffffffffffffffffffffffffffffffff), ve6d(0x1)
    0xe87: ve87(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve86(0xffffffffffffffffffffffffffffffffffffffff)
    0xe88: ve88 = AND ve87(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve6f
    0xe8b: ve8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea0: vea0 = AND ve8b(0xffffffffffffffffffffffffffffffffffffffff), v36f
    0xea1: vea1 = MUL vea0, ve6d(0x1)
    0xea2: vea2 = OR vea1, ve88
    0xea4: SSTORE ve67(0x0), vea2
    0xea7: JUMP v352(0x37d)

    Begin block 0x37d
    prev=[0xdea], succ=[]
    =================================
    0x37e: STOP 

}

function token()() public {
    Begin block 0x37f
    prev=[], succ=[0x386, 0x38a]
    =================================
    0x380: v380 = CALLVALUE 
    0x381: v381 = ISZERO v380
    0x382: v382(0x38a) = CONST 
    0x385: JUMPI v382(0x38a), v381

    Begin block 0x386
    prev=[0x37f], succ=[]
    =================================
    0x386: v386(0x0) = CONST 
    0x389: REVERT v386(0x0), v386(0x0)

    Begin block 0x38a
    prev=[0x37f], succ=[0xea8]
    =================================
    0x38b: v38b(0x392) = CONST 
    0x38e: v38e(0xea8) = CONST 
    0x391: JUMP v38e(0xea8)

    Begin block 0xea8
    prev=[0x38a], succ=[0x392]
    =================================
    0xea9: vea9(0x1) = CONST 
    0xeab: veab(0x0) = CONST 
    0xeae: veae = SLOAD vea9(0x1)
    0xeb0: veb0(0x100) = CONST 
    0xeb3: veb3(0x1) = EXP veb0(0x100), veab(0x0)
    0xeb5: veb5 = DIV veae, veb3(0x1)
    0xeb6: veb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecb: vecb = AND veb6(0xffffffffffffffffffffffffffffffffffffffff), veb5
    0xecd: JUMP v38b(0x392)

    Begin block 0x392
    prev=[0xea8], succ=[]
    =================================
    0x393: v393(0x40) = CONST 
    0x395: v395 = MLOAD v393(0x40)
    0x398: v398(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ad: v3ad = AND v398(0xffffffffffffffffffffffffffffffffffffffff), vecb
    0x3ae: v3ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c3: v3c3 = AND v3ae(0xffffffffffffffffffffffffffffffffffffffff), v3ad
    0x3c5: MSTORE v395, v3c3
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: v3c8 = ADD v3c6(0x20), v395
    0x3cc: v3cc(0x40) = CONST 
    0x3ce: v3ce = MLOAD v3cc(0x40)
    0x3d1: v3d1 = SUB v3c8, v3ce
    0x3d3: RETURN v3ce, v3d1

}

function 0x3d4(v3d4arg0) private {
    Begin block 0x3d4
    prev=[], succ=[0x3e6, 0x3ea]
    =================================
    0x3d5: v3d5(0x0) = CONST 
    0x3d8: v3d8(0x0) = CONST 
    0x3db: v3db(0x0) = CONST 
    0x3dd: v3dd(0x3) = CONST 
    0x3df: v3df = SLOAD v3dd(0x3)
    0x3e0: v3e0 = EQ v3df, v3db(0x0)
    0x3e1: v3e1 = ISZERO v3e0
    0x3e2: v3e2(0x3ea) = CONST 
    0x3e5: JUMPI v3e2(0x3ea), v3e1

    Begin block 0x3e6
    prev=[0x3d4], succ=[]
    =================================
    0x3e6: v3e6(0x0) = CONST 
    0x3e9: REVERT v3e6(0x0), v3e6(0x0)

    Begin block 0x3ea
    prev=[0x3d4], succ=[0x3f6, 0x3f7]
    =================================
    0x3eb: v3eb(0x3) = CONST 
    0x3ed: v3ed = SLOAD v3eb(0x3)
    0x3ee: v3ee = CALLVALUE 
    0x3f0: v3f0 = ISZERO v3ed
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2(0x3f7) = CONST 
    0x3f5: JUMPI v3f2(0x3f7), v3f1

    Begin block 0x3f6
    prev=[0x3ea], succ=[]
    =================================
    0x3f6: THROW 

    Begin block 0x3f7
    prev=[0x3ea], succ=[0x405, 0x409]
    =================================
    0x3f8: v3f8 = DIV v3ee, v3ed
    0x3fb: v3fb(0x5) = CONST 
    0x3fd: v3fd = SLOAD v3fb(0x5)
    0x3ff: v3ff = LT v3f8, v3fd
    0x400: v400 = ISZERO v3ff
    0x401: v401(0x409) = CONST 
    0x404: JUMPI v401(0x409), v400

    Begin block 0x405
    prev=[0x3f7], succ=[]
    =================================
    0x405: v405(0x0) = CONST 
    0x408: REVERT v405(0x0), v405(0x0)

    Begin block 0x409
    prev=[0x3f7], succ=[0x4ca, 0x4ce]
    =================================
    0x40a: v40a(0x1) = CONST 
    0x40c: v40c(0x0) = CONST 
    0x40f: v40f = SLOAD v40a(0x1)
    0x411: v411(0x100) = CONST 
    0x414: v414(0x1) = EXP v411(0x100), v40c(0x0)
    0x416: v416 = DIV v40f, v414(0x1)
    0x417: v417(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42c: v42c = AND v417(0xffffffffffffffffffffffffffffffffffffffff), v416
    0x42d: v42d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x442: v442 = AND v42d(0xffffffffffffffffffffffffffffffffffffffff), v42c
    0x443: v443(0x70a08231) = CONST 
    0x448: v448 = ADDRESS 
    0x449: v449(0x0) = CONST 
    0x44b: v44b(0x40) = CONST 
    0x44d: v44d = MLOAD v44b(0x40)
    0x44e: v44e(0x20) = CONST 
    0x450: v450 = ADD v44e(0x20), v44d
    0x451: MSTORE v450, v449(0x0)
    0x452: v452(0x40) = CONST 
    0x454: v454 = MLOAD v452(0x40)
    0x456: v456(0xffffffff) = CONST 
    0x45b: v45b(0x70a08231) = AND v456(0xffffffff), v443(0x70a08231)
    0x45c: v45c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x47a: v47a(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v45c(0x100000000000000000000000000000000000000000000000000000000), v45b(0x70a08231)
    0x47c: MSTORE v454, v47a(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x47d: v47d(0x4) = CONST 
    0x47f: v47f = ADD v47d(0x4), v454
    0x482: v482(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x497: v497 = AND v482(0xffffffffffffffffffffffffffffffffffffffff), v448
    0x498: v498(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ad: v4ad = AND v498(0xffffffffffffffffffffffffffffffffffffffff), v497
    0x4af: MSTORE v47f, v4ad
    0x4b0: v4b0(0x20) = CONST 
    0x4b2: v4b2 = ADD v4b0(0x20), v47f
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: v4b8(0x40) = CONST 
    0x4ba: v4ba = MLOAD v4b8(0x40)
    0x4bd: v4bd = SUB v4b2, v4ba
    0x4bf: v4bf(0x0) = CONST 
    0x4c3: v4c3 = EXTCODESIZE v442
    0x4c4: v4c4 = ISZERO v4c3
    0x4c5: v4c5 = ISZERO v4c4
    0x4c6: v4c6(0x4ce) = CONST 
    0x4c9: JUMPI v4c6(0x4ce), v4c5

    Begin block 0x4ca
    prev=[0x409], succ=[]
    =================================
    0x4ca: v4ca(0x0) = CONST 
    0x4cd: REVERT v4ca(0x0), v4ca(0x0)

    Begin block 0x4ce
    prev=[0x409], succ=[0x4db, 0x4df]
    =================================
    0x4cf: v4cf(0x2c6) = CONST 
    0x4d2: v4d2 = GAS 
    0x4d3: v4d3 = SUB v4d2, v4cf(0x2c6)
    0x4d4: v4d4 = CALL v4d3, v442, v4bf(0x0), v4ba, v4bd, v4ba, v4b6(0x20)
    0x4d5: v4d5 = ISZERO v4d4
    0x4d6: v4d6 = ISZERO v4d5
    0x4d7: v4d7(0x4df) = CONST 
    0x4da: JUMPI v4d7(0x4df), v4d6

    Begin block 0x4db
    prev=[0x4ce], succ=[]
    =================================
    0x4db: v4db(0x0) = CONST 
    0x4de: REVERT v4db(0x0), v4db(0x0)

    Begin block 0x4df
    prev=[0x4ce], succ=[0x4f6, 0x4fa]
    =================================
    0x4e3: v4e3(0x40) = CONST 
    0x4e5: v4e5 = MLOAD v4e3(0x40)
    0x4e7: v4e7 = MLOAD v4e5
    0x4ec: v4ec(0x0) = CONST 
    0x4ef: v4ef = GT v4e7, v4ec(0x0)
    0x4f0: v4f0 = ISZERO v4ef
    0x4f1: v4f1 = ISZERO v4f0
    0x4f2: v4f2(0x4fa) = CONST 
    0x4f5: JUMPI v4f2(0x4fa), v4f1

    Begin block 0x4f6
    prev=[0x4df], succ=[]
    =================================
    0x4f6: v4f6(0x0) = CONST 
    0x4f9: REVERT v4f6(0x0), v4f6(0x0)

    Begin block 0x4fa
    prev=[0x4df], succ=[0x50e, 0x513]
    =================================
    0x4fb: v4fb(0x0) = CONST 
    0x4ff: v4ff(0x3) = CONST 
    0x501: v501 = SLOAD v4ff(0x3)
    0x503: v503 = MUL v4e7, v501
    0x507: v507 = CALLVALUE 
    0x508: v508 = GT v507, v503
    0x509: v509 = ISZERO v508
    0x50a: v50a(0x513) = CONST 
    0x50d: JUMPI v50a(0x513), v509

    Begin block 0x50e
    prev=[0x4fa], succ=[0x513]
    =================================
    0x50f: v50f = CALLVALUE 
    0x510: v510 = SUB v50f, v503
    0x1e06: v1e06(0x513) = CONST 
    0x1e26: JUMP v1e06(0x513)

    Begin block 0x513
    prev=[0x4fa, 0x50e], succ=[0x51d, 0x55d]
    =================================
    0x513_0x1: v513_1 = PHI v4fb(0x0), v510
    0x514: v514(0x0) = CONST 
    0x517: v517 = GT v513_1, v514(0x0)
    0x518: v518 = ISZERO v517
    0x519: v519(0x55d) = CONST 
    0x51c: JUMPI v519(0x55d), v518

    Begin block 0x51d
    prev=[0x513], succ=[0x558, 0x55c]
    =================================
    0x51d: v51d = CALLER 
    0x51d_0x1: v51d_1 = PHI v4fb(0x0), v510
    0x51e: v51e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x533: v533 = AND v51e(0xffffffffffffffffffffffffffffffffffffffff), v51d
    0x534: v534(0x8fc) = CONST 
    0x53a: v53a = ISZERO v51d_1
    0x53b: v53b = MUL v53a, v534(0x8fc)
    0x53d: v53d(0x40) = CONST 
    0x53f: v53f = MLOAD v53d(0x40)
    0x540: v540(0x0) = CONST 
    0x542: v542(0x40) = CONST 
    0x544: v544 = MLOAD v542(0x40)
    0x547: v547 = SUB v53f, v544
    0x54c: v54c = CALL v53b, v533, v51d_1, v544, v547, v544, v540(0x0)
    0x552: v552 = ISZERO v54c
    0x553: v553 = ISZERO v552
    0x554: v554(0x55c) = CONST 
    0x557: JUMPI v554(0x55c), v553

    Begin block 0x558
    prev=[0x51d], succ=[]
    =================================
    0x558: v558(0x0) = CONST 
    0x55b: REVERT v558(0x0), v558(0x0)

    Begin block 0x55c
    prev=[0x51d], succ=[0x55d]
    =================================
    0x2806: v2806(0x55d) = CONST 
    0x2826: JUMP v2806(0x55d)

    Begin block 0x55d
    prev=[0x513, 0x55c], succ=[0x626, 0x62a]
    =================================
    0x55e: v55e(0x1) = CONST 
    0x560: v560(0x0) = CONST 
    0x563: v563 = SLOAD v55e(0x1)
    0x565: v565(0x100) = CONST 
    0x568: v568(0x1) = EXP v565(0x100), v560(0x0)
    0x56a: v56a = DIV v563, v568(0x1)
    0x56b: v56b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x580: v580 = AND v56b(0xffffffffffffffffffffffffffffffffffffffff), v56a
    0x581: v581(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x596: v596 = AND v581(0xffffffffffffffffffffffffffffffffffffffff), v580
    0x597: v597(0xa9059cbb) = CONST 
    0x59c: v59c = CALLER 
    0x59e: v59e(0x0) = CONST 
    0x5a0: v5a0(0x40) = CONST 
    0x5a2: v5a2 = MLOAD v5a0(0x40)
    0x5a3: v5a3(0x20) = CONST 
    0x5a5: v5a5 = ADD v5a3(0x20), v5a2
    0x5a6: MSTORE v5a5, v59e(0x0)
    0x5a7: v5a7(0x40) = CONST 
    0x5a9: v5a9 = MLOAD v5a7(0x40)
    0x5ab: v5ab(0xffffffff) = CONST 
    0x5b0: v5b0(0xa9059cbb) = AND v5ab(0xffffffff), v597(0xa9059cbb)
    0x5b1: v5b1(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x5cf: v5cf(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v5b1(0x100000000000000000000000000000000000000000000000000000000), v5b0(0xa9059cbb)
    0x5d1: MSTORE v5a9, v5cf(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x5d2: v5d2(0x4) = CONST 
    0x5d4: v5d4 = ADD v5d2(0x4), v5a9
    0x5d7: v5d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ec: v5ec = AND v5d7(0xffffffffffffffffffffffffffffffffffffffff), v59c
    0x5ed: v5ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x602: v602 = AND v5ed(0xffffffffffffffffffffffffffffffffffffffff), v5ec
    0x604: MSTORE v5d4, v602
    0x605: v605(0x20) = CONST 
    0x607: v607 = ADD v605(0x20), v5d4
    0x60a: MSTORE v607, v3f8
    0x60b: v60b(0x20) = CONST 
    0x60d: v60d = ADD v60b(0x20), v607
    0x612: v612(0x20) = CONST 
    0x614: v614(0x40) = CONST 
    0x616: v616 = MLOAD v614(0x40)
    0x619: v619 = SUB v60d, v616
    0x61b: v61b(0x0) = CONST 
    0x61f: v61f = EXTCODESIZE v596
    0x620: v620 = ISZERO v61f
    0x621: v621 = ISZERO v620
    0x622: v622(0x62a) = CONST 
    0x625: JUMPI v622(0x62a), v621

    Begin block 0x626
    prev=[0x55d], succ=[]
    =================================
    0x626: v626(0x0) = CONST 
    0x629: REVERT v626(0x0), v626(0x0)

    Begin block 0x62a
    prev=[0x55d], succ=[0x637, 0x63b]
    =================================
    0x62b: v62b(0x2c6) = CONST 
    0x62e: v62e = GAS 
    0x62f: v62f = SUB v62e, v62b(0x2c6)
    0x630: v630 = CALL v62f, v596, v61b(0x0), v616, v619, v616, v612(0x20)
    0x631: v631 = ISZERO v630
    0x632: v632 = ISZERO v631
    0x633: v633(0x63b) = CONST 
    0x636: JUMPI v633(0x63b), v632

    Begin block 0x637
    prev=[0x62a], succ=[]
    =================================
    0x637: v637(0x0) = CONST 
    0x63a: REVERT v637(0x0), v637(0x0)

    Begin block 0x63b
    prev=[0x62a], succ=[0x64c, 0x650]
    =================================
    0x63f: v63f(0x40) = CONST 
    0x641: v641 = MLOAD v63f(0x40)
    0x643: v643 = MLOAD v641
    0x646: v646 = ISZERO v643
    0x647: v647 = ISZERO v646
    0x648: v648(0x650) = CONST 
    0x64b: JUMPI v648(0x650), v647

    Begin block 0x64c
    prev=[0x63b], succ=[]
    =================================
    0x64c: v64c(0x0) = CONST 
    0x64f: REVERT v64c(0x0), v64c(0x0)

    Begin block 0x650
    prev=[0x63b], succ=[]
    =================================
    0x651: v651(0x6) = CONST 
    0x653: v653 = SLOAD v651(0x6)
    0x655: v655 = MUL v3f8, v653
    0x656: v656(0x3) = CONST 
    0x658: v658 = SLOAD v656(0x3)
    0x659: v659 = ADD v658, v655
    0x65a: v65a(0x3) = CONST 
    0x65e: SSTORE v65a(0x3), v659
    0x660: v660(0x6) = CONST 
    0x662: v662 = SLOAD v660(0x6)
    0x664: v664 = MUL v3f8, v662
    0x665: v665(0x2) = CONST 
    0x667: v667 = SLOAD v665(0x2)
    0x668: v668 = ADD v667, v664
    0x669: v669(0x2) = CONST 
    0x66d: SSTORE v669(0x2), v668
    0x66f: v66f = CALLER 
    0x670: v670(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x685: v685 = AND v670(0xffffffffffffffffffffffffffffffffffffffff), v66f
    0x686: v686(0x6356739d963da01dc3533acba7203430fcc14f2175d48a8dd0973d7db49c785e) = CONST 
    0x6a7: v6a7 = CALLVALUE 
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6af: MSTORE v6ab, v6a7
    0x6b0: v6b0(0x20) = CONST 
    0x6b2: v6b2 = ADD v6b0(0x20), v6ab
    0x6b5: MSTORE v6b2, v3f8
    0x6b6: v6b6(0x20) = CONST 
    0x6b8: v6b8 = ADD v6b6(0x20), v6b2
    0x6bd: v6bd(0x40) = CONST 
    0x6bf: v6bf = MLOAD v6bd(0x40)
    0x6c2: v6c2 = SUB v6b8, v6bf
    0x6c4: LOG2 v6bf, v6c2, v686(0x6356739d963da01dc3533acba7203430fcc14f2175d48a8dd0973d7db49c785e), v685
    0x6c9: RETURNPRIVATE v3d4arg0

}

function 0x923(v923arg0, v923arg1) private {
    Begin block 0x923
    prev=[], succ=[0x97a, 0x97e]
    =================================
    0x924: v924(0x0) = CONST 
    0x928: v928 = SLOAD v924(0x0)
    0x92a: v92a(0x100) = CONST 
    0x92d: v92d(0x1) = EXP v92a(0x100), v924(0x0)
    0x92f: v92f = DIV v928, v92d(0x1)
    0x930: v930(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x945: v945 = AND v930(0xffffffffffffffffffffffffffffffffffffffff), v92f
    0x946: v946(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95b: v95b = AND v946(0xffffffffffffffffffffffffffffffffffffffff), v945
    0x95c: v95c = CALLER 
    0x95d: v95d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x972: v972 = AND v95d(0xffffffffffffffffffffffffffffffffffffffff), v95c
    0x973: v973 = EQ v972, v95b
    0x974: v974 = ISZERO v973
    0x975: v975 = ISZERO v974
    0x976: v976(0x97e) = CONST 
    0x979: JUMPI v976(0x97e), v975

    Begin block 0x97a
    prev=[0x923], succ=[]
    =================================
    0x97a: v97a(0x0) = CONST 
    0x97d: REVERT v97a(0x0), v97a(0x0)

    Begin block 0x97e
    prev=[0x923], succ=[0x99e, 0x9a2]
    =================================
    0x980: v980 = ADDRESS 
    0x981: v981(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x996: v996 = AND v981(0xffffffffffffffffffffffffffffffffffffffff), v980
    0x997: v997 = BALANCE v996
    0x998: v998 = LT v997, v923arg0
    0x999: v999 = ISZERO v998
    0x99a: v99a(0x9a2) = CONST 
    0x99d: JUMPI v99a(0x9a2), v999

    Begin block 0x99e
    prev=[0x97e], succ=[]
    =================================
    0x99e: v99e(0x0) = CONST 
    0x9a1: REVERT v99e(0x0), v99e(0x0)

    Begin block 0x9a2
    prev=[0x97e], succ=[0x9ff, 0xa03]
    =================================
    0x9a3: v9a3(0x0) = CONST 
    0x9a7: v9a7 = SLOAD v9a3(0x0)
    0x9a9: v9a9(0x100) = CONST 
    0x9ac: v9ac(0x1) = EXP v9a9(0x100), v9a3(0x0)
    0x9ae: v9ae = DIV v9a7, v9ac(0x1)
    0x9af: v9af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c4: v9c4 = AND v9af(0xffffffffffffffffffffffffffffffffffffffff), v9ae
    0x9c5: v9c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9da: v9da = AND v9c5(0xffffffffffffffffffffffffffffffffffffffff), v9c4
    0x9db: v9db(0x8fc) = CONST 
    0x9e1: v9e1 = ISZERO v923arg0
    0x9e2: v9e2 = MUL v9e1, v9db(0x8fc)
    0x9e4: v9e4(0x40) = CONST 
    0x9e6: v9e6 = MLOAD v9e4(0x40)
    0x9e7: v9e7(0x0) = CONST 
    0x9e9: v9e9(0x40) = CONST 
    0x9eb: v9eb = MLOAD v9e9(0x40)
    0x9ee: v9ee = SUB v9e6, v9eb
    0x9f3: v9f3 = CALL v9e2, v9da, v923arg0, v9eb, v9ee, v9eb, v9e7(0x0)
    0x9f9: v9f9 = ISZERO v9f3
    0x9fa: v9fa = ISZERO v9f9
    0x9fb: v9fb(0xa03) = CONST 
    0x9fe: JUMPI v9fb(0xa03), v9fa

    Begin block 0x9ff
    prev=[0x9a2], succ=[]
    =================================
    0x9ff: v9ff(0x0) = CONST 
    0xa02: REVERT v9ff(0x0), v9ff(0x0)

    Begin block 0xa03
    prev=[0x9a2], succ=[]
    =================================
    0xa05: RETURNPRIVATE v923arg1

}

function 0xb0a(vb0aarg0, vb0aarg1, vb0aarg2) private {
    Begin block 0xb0a
    prev=[], succ=[0xb61, 0xb65]
    =================================
    0xb0b: vb0b(0x0) = CONST 
    0xb0f: vb0f = SLOAD vb0b(0x0)
    0xb11: vb11(0x100) = CONST 
    0xb14: vb14(0x1) = EXP vb11(0x100), vb0b(0x0)
    0xb16: vb16 = DIV vb0f, vb14(0x1)
    0xb17: vb17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2c: vb2c = AND vb17(0xffffffffffffffffffffffffffffffffffffffff), vb16
    0xb2d: vb2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb42: vb42 = AND vb2d(0xffffffffffffffffffffffffffffffffffffffff), vb2c
    0xb43: vb43 = CALLER 
    0xb44: vb44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb59: vb59 = AND vb44(0xffffffffffffffffffffffffffffffffffffffff), vb43
    0xb5a: vb5a = EQ vb59, vb42
    0xb5b: vb5b = ISZERO vb5a
    0xb5c: vb5c = ISZERO vb5b
    0xb5d: vb5d(0xb65) = CONST 
    0xb60: JUMPI vb5d(0xb65), vb5c

    Begin block 0xb61
    prev=[0xb0a], succ=[]
    =================================
    0xb61: vb61(0x0) = CONST 
    0xb64: REVERT vb61(0x0), vb61(0x0)

    Begin block 0xb65
    prev=[0xb0a], succ=[0xc2d, 0xc31]
    =================================
    0xb67: vb67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb7c: vb7c = AND vb67(0xffffffffffffffffffffffffffffffffffffffff), vb0aarg1
    0xb7d: vb7d(0xa9059cbb) = CONST 
    0xb82: vb82(0x0) = CONST 
    0xb86: vb86 = SLOAD vb82(0x0)
    0xb88: vb88(0x100) = CONST 
    0xb8b: vb8b(0x1) = EXP vb88(0x100), vb82(0x0)
    0xb8d: vb8d = DIV vb86, vb8b(0x1)
    0xb8e: vb8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba3: vba3 = AND vb8e(0xffffffffffffffffffffffffffffffffffffffff), vb8d
    0xba5: vba5(0x0) = CONST 
    0xba7: vba7(0x40) = CONST 
    0xba9: vba9 = MLOAD vba7(0x40)
    0xbaa: vbaa(0x20) = CONST 
    0xbac: vbac = ADD vbaa(0x20), vba9
    0xbad: MSTORE vbac, vba5(0x0)
    0xbae: vbae(0x40) = CONST 
    0xbb0: vbb0 = MLOAD vbae(0x40)
    0xbb2: vbb2(0xffffffff) = CONST 
    0xbb7: vbb7(0xa9059cbb) = AND vbb2(0xffffffff), vb7d(0xa9059cbb)
    0xbb8: vbb8(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xbd6: vbd6(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vbb8(0x100000000000000000000000000000000000000000000000000000000), vbb7(0xa9059cbb)
    0xbd8: MSTORE vbb0, vbd6(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xbd9: vbd9(0x4) = CONST 
    0xbdb: vbdb = ADD vbd9(0x4), vbb0
    0xbde: vbde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf3: vbf3 = AND vbde(0xffffffffffffffffffffffffffffffffffffffff), vba3
    0xbf4: vbf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc09: vc09 = AND vbf4(0xffffffffffffffffffffffffffffffffffffffff), vbf3
    0xc0b: MSTORE vbdb, vc09
    0xc0c: vc0c(0x20) = CONST 
    0xc0e: vc0e = ADD vc0c(0x20), vbdb
    0xc11: MSTORE vc0e, vb0aarg0
    0xc12: vc12(0x20) = CONST 
    0xc14: vc14 = ADD vc12(0x20), vc0e
    0xc19: vc19(0x20) = CONST 
    0xc1b: vc1b(0x40) = CONST 
    0xc1d: vc1d = MLOAD vc1b(0x40)
    0xc20: vc20 = SUB vc14, vc1d
    0xc22: vc22(0x0) = CONST 
    0xc26: vc26 = EXTCODESIZE vb7c
    0xc27: vc27 = ISZERO vc26
    0xc28: vc28 = ISZERO vc27
    0xc29: vc29(0xc31) = CONST 
    0xc2c: JUMPI vc29(0xc31), vc28

    Begin block 0xc2d
    prev=[0xb65], succ=[]
    =================================
    0xc2d: vc2d(0x0) = CONST 
    0xc30: REVERT vc2d(0x0), vc2d(0x0)

    Begin block 0xc31
    prev=[0xb65], succ=[0xc3e, 0xc42]
    =================================
    0xc32: vc32(0x2c6) = CONST 
    0xc35: vc35 = GAS 
    0xc36: vc36 = SUB vc35, vc32(0x2c6)
    0xc37: vc37 = CALL vc36, vb7c, vc22(0x0), vc1d, vc20, vc1d, vc19(0x20)
    0xc38: vc38 = ISZERO vc37
    0xc39: vc39 = ISZERO vc38
    0xc3a: vc3a(0xc42) = CONST 
    0xc3d: JUMPI vc3a(0xc42), vc39

    Begin block 0xc3e
    prev=[0xc31], succ=[]
    =================================
    0xc3e: vc3e(0x0) = CONST 
    0xc41: REVERT vc3e(0x0), vc3e(0x0)

    Begin block 0xc42
    prev=[0xc31], succ=[0xc53, 0xc57]
    =================================
    0xc46: vc46(0x40) = CONST 
    0xc48: vc48 = MLOAD vc46(0x40)
    0xc4a: vc4a = MLOAD vc48
    0xc4d: vc4d = ISZERO vc4a
    0xc4e: vc4e = ISZERO vc4d
    0xc4f: vc4f(0xc57) = CONST 
    0xc52: JUMPI vc4f(0xc57), vc4e

    Begin block 0xc53
    prev=[0xc42], succ=[]
    =================================
    0xc53: vc53(0x0) = CONST 
    0xc56: REVERT vc53(0x0), vc53(0x0)

    Begin block 0xc57
    prev=[0xc42], succ=[]
    =================================
    0xc5a: RETURNPRIVATE vb0aarg2

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0xee]
    =================================
    0xe7: ve7(0xee) = CONST 
    0xea: vea(0x3d4) = CONST 
    0xed: CALLPRIVATE vea(0x3d4), ve7(0xee)

    Begin block 0xee
    prev=[0xe6], succ=[]
    =================================
    0xef: STOP 

}

function TokensOut()() public {
    Begin block 0xf0
    prev=[], succ=[0xf8]
    =================================
    0xf1: vf1(0xf8) = CONST 
    0xf4: vf4(0x3d4) = CONST 
    0xf7: CALLPRIVATE vf4(0x3d4), vf1(0xf8)

    Begin block 0xf8
    prev=[0xf0], succ=[]
    =================================
    0xf9: STOP 

}

function minRate()() public {
    Begin block 0xfa
    prev=[], succ=[0x101, 0x105]
    =================================
    0xfb: vfb = CALLVALUE 
    0xfc: vfc = ISZERO vfb
    0xfd: vfd(0x105) = CONST 
    0x100: JUMPI vfd(0x105), vfc

    Begin block 0x101
    prev=[0xfa], succ=[]
    =================================
    0x101: v101(0x0) = CONST 
    0x104: REVERT v101(0x0), v101(0x0)

    Begin block 0x105
    prev=[0xfa], succ=[0x6ca]
    =================================
    0x106: v106(0x10d) = CONST 
    0x109: v109(0x6ca) = CONST 
    0x10c: JUMP v109(0x6ca)

    Begin block 0x6ca
    prev=[0x105], succ=[0x10d]
    =================================
    0x6cb: v6cb(0x4) = CONST 
    0x6cd: v6cd = SLOAD v6cb(0x4)
    0x6cf: JUMP v106(0x10d)

    Begin block 0x10d
    prev=[0x6ca], succ=[]
    =================================
    0x10e: v10e(0x40) = CONST 
    0x110: v110 = MLOAD v10e(0x40)
    0x114: MSTORE v110, v6cd
    0x115: v115(0x20) = CONST 
    0x117: v117 = ADD v115(0x20), v110
    0x11b: v11b(0x40) = CONST 
    0x11d: v11d = MLOAD v11b(0x40)
    0x120: v120 = SUB v117, v11d
    0x122: RETURN v11d, v120

}

