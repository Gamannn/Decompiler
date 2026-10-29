// ---- Gigahorse recovered facts ----
// Contract: b04_contract_130
// Public functions (17):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   freeze(uint256)  [0xd7a78db8]
//   freezeOf(address)  [0xcd4217c1]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unfreeze(uint256)  [0x6623fc46]
//   withdrawEther(uint256)  [0x3bed33ce]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (7):
//   approve(address,uint256) guarded by 0x5
//   burn(uint256) guarded by 0x5
//   freeze(uint256) guarded by 0x5
//   transfer(address,uint256) guarded by 0x5
//   transferFrom(address,address,uint256) guarded by 0x7
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   unfreeze(uint256) guarded by 0x6
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x27c1c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1d21c: v1d21c(0x27c1c) = CONST 
    0x1d23c: JUMPI v1d21c(0x27c1c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2861c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x1dc1c: v1dc1c(0x2861c) = CONST 
    0x1dc3c: JUMPI v1dc1c(0x2861c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x2901c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x1e61c: v1e61c(0x2901c) = CONST 
    0x1e63c: JUMPI v1e61c(0x2901c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x29a1c]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1f01c: v1f01c(0x29a1c) = CONST 
    0x1f03c: JUMPI v1f01c(0x29a1c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2a41c]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1fa1c: v1fa1c(0x2a41c) = CONST 
    0x1fa3c: JUMPI v1fa1c(0x2a41c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x2ae1c]
    =================================
    0x63: v63(0x313ce567) = CONST 
    0x68: v68 = EQ v63(0x313ce567), v35
    0x2041c: v2041c(0x2ae1c) = CONST 
    0x2043c: JUMPI v2041c(0x2ae1c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2b81c]
    =================================
    0x6e: v6e(0x3bed33ce) = CONST 
    0x73: v73 = EQ v6e(0x3bed33ce), v35
    0x20e1c: v20e1c(0x2b81c) = CONST 
    0x20e3c: JUMPI v20e1c(0x2b81c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2c21c]
    =================================
    0x79: v79(0x42966c68) = CONST 
    0x7e: v7e = EQ v79(0x42966c68), v35
    0x2181c: v2181c(0x2c21c) = CONST 
    0x2183c: JUMPI v2181c(0x2c21c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x2cc1c]
    =================================
    0x84: v84(0x6623fc46) = CONST 
    0x89: v89 = EQ v84(0x6623fc46), v35
    0x2221c: v2221c(0x2cc1c) = CONST 
    0x2223c: JUMPI v2221c(0x2cc1c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2d61c]
    =================================
    0x8f: v8f(0x70a08231) = CONST 
    0x94: v94 = EQ v8f(0x70a08231), v35
    0x22c1c: v22c1c(0x2d61c) = CONST 
    0x22c3c: JUMPI v22c1c(0x2d61c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2e01c]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x2361c: v2361c(0x2e01c) = CONST 
    0x2363c: JUMPI v2361c(0x2e01c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2ea1c]
    =================================
    0xa5: va5(0x95d89b41) = CONST 
    0xaa: vaa = EQ va5(0x95d89b41), v35
    0x2401c: v2401c(0x2ea1c) = CONST 
    0x2403c: JUMPI v2401c(0x2ea1c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2f41c]
    =================================
    0xb0: vb0(0xa9059cbb) = CONST 
    0xb5: vb5 = EQ vb0(0xa9059cbb), v35
    0x24a1c: v24a1c(0x2f41c) = CONST 
    0x24a3c: JUMPI v24a1c(0x2f41c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2fe1c]
    =================================
    0xbb: vbb(0xcd4217c1) = CONST 
    0xc0: vc0 = EQ vbb(0xcd4217c1), v35
    0x2541c: v2541c(0x2fe1c) = CONST 
    0x2543c: JUMPI v2541c(0x2fe1c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x3081c]
    =================================
    0xc6: vc6(0xd7a78db8) = CONST 
    0xcb: vcb = EQ vc6(0xd7a78db8), v35
    0x25e1c: v25e1c(0x3081c) = CONST 
    0x25e3c: JUMPI v25e1c(0x3081c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x3121c]
    =================================
    0xd1: vd1(0xdd62ed3e) = CONST 
    0xd6: vd6 = EQ vd1(0xdd62ed3e), v35
    0x2681c: v2681c(0x3121c) = CONST 
    0x2683c: JUMPI v2681c(0x3121c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x27c1c, 0x31c1c]
    =================================
    0xdc: vdc(0xf2fde38b) = CONST 
    0xe1: ve1 = EQ vdc(0xf2fde38b), v35
    0x2721c: v2721c(0x31c1c) = CONST 
    0x2723c: JUMPI v2721c(0x31c1c), ve1

    Begin block 0x27c1c
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x27c3c: v27c3c(0xe6) = CONST 
    0x27c5c: CALLPRIVATE v27c3c(0xe6)

    Begin block 0x31c1c
    prev=[0xdb], succ=[]
    =================================
    0x31c3c: v31c3c(0x613) = CONST 
    0x31c5c: CALLPRIVATE v31c3c(0x613)

    Begin block 0x3121c
    prev=[0xd0], succ=[]
    =================================
    0x3123c: v3123c(0x59c) = CONST 
    0x3125c: CALLPRIVATE v3123c(0x59c)

    Begin block 0x3081c
    prev=[0xc5], succ=[]
    =================================
    0x3083c: v3083c(0x557) = CONST 
    0x3085c: CALLPRIVATE v3083c(0x557)

    Begin block 0x2fe1c
    prev=[0xba], succ=[]
    =================================
    0x2fe3c: v2fe3c(0x500) = CONST 
    0x2fe5c: CALLPRIVATE v2fe3c(0x500)

    Begin block 0x2f41c
    prev=[0xaf], succ=[]
    =================================
    0x2f43c: v2f43c(0x4b3) = CONST 
    0x2f45c: CALLPRIVATE v2f43c(0x4b3)

    Begin block 0x2ea1c
    prev=[0xa4], succ=[]
    =================================
    0x2ea3c: v2ea3c(0x423) = CONST 
    0x2ea5c: CALLPRIVATE v2ea3c(0x423)

    Begin block 0x2e01c
    prev=[0x99], succ=[]
    =================================
    0x2e03c: v2e03c(0x3cc) = CONST 
    0x2e05c: CALLPRIVATE v2e03c(0x3cc)

    Begin block 0x2d61c
    prev=[0x8e], succ=[]
    =================================
    0x2d63c: v2d63c(0x375) = CONST 
    0x2d65c: CALLPRIVATE v2d63c(0x375)

    Begin block 0x2cc1c
    prev=[0x83], succ=[]
    =================================
    0x2cc3c: v2cc3c(0x330) = CONST 
    0x2cc5c: CALLPRIVATE v2cc3c(0x330)

    Begin block 0x2c21c
    prev=[0x78], succ=[]
    =================================
    0x2c23c: v2c23c(0x2eb) = CONST 
    0x2c25c: CALLPRIVATE v2c23c(0x2eb)

    Begin block 0x2b81c
    prev=[0x6d], succ=[]
    =================================
    0x2b83c: v2b83c(0x2be) = CONST 
    0x2b85c: CALLPRIVATE v2b83c(0x2be)

    Begin block 0x2ae1c
    prev=[0x62], succ=[]
    =================================
    0x2ae3c: v2ae3c(0x28d) = CONST 
    0x2ae5c: CALLPRIVATE v2ae3c(0x28d)

    Begin block 0x2a41c
    prev=[0x57], succ=[]
    =================================
    0x2a43c: v2a43c(0x208) = CONST 
    0x2a45c: CALLPRIVATE v2a43c(0x208)

    Begin block 0x29a1c
    prev=[0x4c], succ=[]
    =================================
    0x29a3c: v29a3c(0x1dd) = CONST 
    0x29a5c: CALLPRIVATE v29a3c(0x1dd)

    Begin block 0x2901c
    prev=[0x41], succ=[]
    =================================
    0x2903c: v2903c(0x178) = CONST 
    0x2905c: CALLPRIVATE v2903c(0x178)

    Begin block 0x2861c
    prev=[0xd], succ=[]
    =================================
    0x2863c: v2863c(0xe8) = CONST 
    0x2865c: CALLPRIVATE v2863c(0xe8)

}

function 0x107b(v107barg0) private {
    Begin block 0x107b
    prev=[], succ=[0x10cb, 0xe882]
    =================================
    0x107c: v107c(0x2) = CONST 
    0x107f: v107f = SLOAD v107c(0x2)
    0x1080: v1080(0x1) = CONST 
    0x1083: v1083(0x1) = CONST 
    0x1085: v1085 = AND v1083(0x1), v107f
    0x1086: v1086 = ISZERO v1085
    0x1087: v1087(0x100) = CONST 
    0x108a: v108a = MUL v1087(0x100), v1086
    0x108b: v108b = SUB v108a, v1080(0x1)
    0x108c: v108c = AND v108b, v107f
    0x108d: v108d(0x2) = CONST 
    0x1090: v1090 = DIV v108c, v108d(0x2)
    0x1092: v1092(0x1f) = CONST 
    0x1094: v1094 = ADD v1092(0x1f), v1090
    0x1095: v1095(0x20) = CONST 
    0x1099: v1099 = DIV v1094, v1095(0x20)
    0x109a: v109a = MUL v1099, v1095(0x20)
    0x109b: v109b(0x20) = CONST 
    0x109d: v109d = ADD v109b(0x20), v109a
    0x109e: v109e(0x40) = CONST 
    0x10a0: v10a0 = MLOAD v109e(0x40)
    0x10a3: v10a3 = ADD v10a0, v109d
    0x10a4: v10a4(0x40) = CONST 
    0x10a6: MSTORE v10a4(0x40), v10a3
    0x10ad: MSTORE v10a0, v1090
    0x10ae: v10ae(0x20) = CONST 
    0x10b0: v10b0 = ADD v10ae(0x20), v10a0
    0x10b3: v10b3 = SLOAD v107c(0x2)
    0x10b4: v10b4(0x1) = CONST 
    0x10b7: v10b7(0x1) = CONST 
    0x10b9: v10b9 = AND v10b7(0x1), v10b3
    0x10ba: v10ba = ISZERO v10b9
    0x10bb: v10bb(0x100) = CONST 
    0x10be: v10be = MUL v10bb(0x100), v10ba
    0x10bf: v10bf = SUB v10be, v10b4(0x1)
    0x10c0: v10c0 = AND v10bf, v10b3
    0x10c1: v10c1(0x2) = CONST 
    0x10c4: v10c4 = DIV v10c0, v10c1(0x2)
    0x10c6: v10c6 = ISZERO v10c4
    0x10c7: v10c7(0xe882) = CONST 
    0x10ca: JUMPI v10c7(0xe882), v10c6

    Begin block 0x10cb
    prev=[0x107b], succ=[0x10d3, 0x10e6]
    =================================
    0x10cc: v10cc(0x1f) = CONST 
    0x10ce: v10ce = LT v10cc(0x1f), v10c4
    0x10cf: v10cf(0x10e6) = CONST 
    0x10d2: JUMPI v10cf(0x10e6), v10ce

    Begin block 0x10d3
    prev=[0x10cb], succ=[0xe8a9]
    =================================
    0x10d3: v10d3(0x100) = CONST 
    0x10d8: v10d8 = SLOAD v107c(0x2)
    0x10d9: v10d9 = DIV v10d8, v10d3(0x100)
    0x10da: v10da = MUL v10d9, v10d3(0x100)
    0x10dc: MSTORE v10b0, v10da
    0x10de: v10de(0x20) = CONST 
    0x10e0: v10e0 = ADD v10de(0x20), v10b0
    0x10e2: v10e2(0xe8a9) = CONST 
    0x10e5: JUMP v10e2(0xe8a9)

    Begin block 0xe8a9
    prev=[0x10d3], succ=[]
    =================================
    0xe8b0: RETURNPRIVATE v107barg0, v10a0, v107barg0

    Begin block 0x10e6
    prev=[0x10cb], succ=[0x10f4]
    =================================
    0x10e8: v10e8 = ADD v10b0, v10c4
    0x10eb: v10eb(0x0) = CONST 
    0x10ed: MSTORE v10eb(0x0), v107c(0x2)
    0x10ee: v10ee(0x20) = CONST 
    0x10f0: v10f0(0x0) = CONST 
    0x10f2: v10f2 = SHA3 v10f0(0x0), v10ee(0x20)
    0x69ea: v69ea(0x10f4) = CONST 
    0x6a0a: JUMP v69ea(0x10f4)

    Begin block 0x10f4
    prev=[0x10e6, 0x10f4], succ=[0x10f4, 0x1108]
    =================================
    0x10f4_0x0: v10f4_0 = PHI v10b0, v1100
    0x10f4_0x1: v10f4_1 = PHI v10f2, v10fc
    0x10f6: v10f6 = SLOAD v10f4_1
    0x10f8: MSTORE v10f4_0, v10f6
    0x10fa: v10fa(0x1) = CONST 
    0x10fc: v10fc = ADD v10fa(0x1), v10f4_1
    0x10fe: v10fe(0x20) = CONST 
    0x1100: v1100 = ADD v10fe(0x20), v10f4_0
    0x1103: v1103 = GT v10e8, v1100
    0x1104: v1104(0x10f4) = CONST 
    0x1107: JUMPI v1104(0x10f4), v1103

    Begin block 0x1108
    prev=[0x10f4], succ=[0xe8f7]
    =================================
    0x110a: v110a = SUB v1100, v10e8
    0x110b: v110b(0x1f) = CONST 
    0x110d: v110d = AND v110b(0x1f), v110a
    0x110f: v110f = ADD v10e8, v110d
    0x73ea: v73ea(0xe8f7) = CONST 
    0x740a: JUMP v73ea(0xe8f7)

    Begin block 0xe8f7
    prev=[0x1108], succ=[]
    =================================
    0xe8fe: RETURNPRIVATE v107barg0, v10a0, v107barg0

    Begin block 0xe882
    prev=[0x107b], succ=[]
    =================================
    0xe889: RETURNPRIVATE v107barg0, v10a0, v107barg0

}

function 0x168f(v168farg0, v168farg1, v168farg2) private {
    Begin block 0x168f
    prev=[], succ=[0x169c, 0x16a0]
    =================================
    0x1690: v1690(0x0) = CONST 
    0x1694: v1694 = GT v168farg0, v168farg1
    0x1695: v1695 = ISZERO v1694
    0x1696: v1696 = ISZERO v1695
    0x1697: v1697 = ISZERO v1696
    0x1698: v1698(0x16a0) = CONST 
    0x169b: JUMPI v1698(0x16a0), v1697

    Begin block 0x169c
    prev=[0x168f], succ=[]
    =================================
    0x169c: v169c(0x0) = CONST 
    0x169f: REVERT v169c(0x0), v169c(0x0)

    Begin block 0x16a0
    prev=[0x168f], succ=[]
    =================================
    0x16a3: v16a3 = SUB v168farg1, v168farg0
    0x16aa: RETURNPRIVATE v168farg2, v16a3

}

function 0x16ab(v16abarg0, v16abarg1, v16abarg2) private {
    Begin block 0x16ab
    prev=[], succ=[0x16bd, 0x16c1]
    =================================
    0x16ac: v16ac(0x0) = CONST 
    0x16b0: v16b0 = ADD v16abarg1, v16abarg0
    0x16b5: v16b5 = LT v16b0, v16abarg1
    0x16b6: v16b6 = ISZERO v16b5
    0x16b7: v16b7 = ISZERO v16b6
    0x16b8: v16b8 = ISZERO v16b7
    0x16b9: v16b9(0x16c1) = CONST 
    0x16bc: JUMPI v16b9(0x16c1), v16b8

    Begin block 0x16bd
    prev=[0x16ab], succ=[]
    =================================
    0x16bd: v16bd(0x0) = CONST 
    0x16c0: REVERT v16bd(0x0), v16bd(0x0)

    Begin block 0x16c1
    prev=[0x16ab], succ=[]
    =================================
    0x16c6: RETURNPRIVATE v16abarg2, v16b0

}

function approve(address,uint256)() public {
    Begin block 0x178
    prev=[], succ=[0x180, 0x184]
    =================================
    0x179: v179 = CALLVALUE 
    0x17b: v17b = ISZERO v179
    0x17c: v17c(0x184) = CONST 
    0x17f: JUMPI v17c(0x184), v17b

    Begin block 0x180
    prev=[0x178], succ=[]
    =================================
    0x180: v180(0x0) = CONST 
    0x183: REVERT v180(0x0), v180(0x0)

    Begin block 0x184
    prev=[0x178], succ=[0x6f4]
    =================================
    0x186: v186(0x1c3) = CONST 
    0x189: v189(0x4) = CONST 
    0x18c: v18c = CALLDATASIZE 
    0x18d: v18d = SUB v18c, v189(0x4)
    0x18f: v18f = ADD v189(0x4), v18d
    0x193: v193 = CALLDATALOAD v189(0x4)
    0x194: v194(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a9: v1a9 = AND v194(0xffffffffffffffffffffffffffffffffffffffff), v193
    0x1ab: v1ab(0x20) = CONST 
    0x1ad: v1ad(0x24) = ADD v1ab(0x20), v189(0x4)
    0x1b3: v1b3 = CALLDATALOAD v1ad(0x24)
    0x1b5: v1b5(0x20) = CONST 
    0x1b7: v1b7(0x44) = ADD v1b5(0x20), v1ad(0x24)
    0x1bf: v1bf(0x6f4) = CONST 
    0x1c2: JUMP v1bf(0x6f4)

    Begin block 0x6f4
    prev=[0x184], succ=[0x700, 0x704]
    =================================
    0x6f5: v6f5(0x0) = CONST 
    0x6f9: v6f9 = GT v1b3, v6f5(0x0)
    0x6fa: v6fa = ISZERO v6f9
    0x6fb: v6fb = ISZERO v6fa
    0x6fc: v6fc(0x704) = CONST 
    0x6ff: JUMPI v6fc(0x704), v6fb

    Begin block 0x700
    prev=[0x6f4], succ=[]
    =================================
    0x700: v700(0x0) = CONST 
    0x703: REVERT v700(0x0), v700(0x0)

    Begin block 0x704
    prev=[0x6f4], succ=[0x74e, 0x752]
    =================================
    0x706: v706(0x5) = CONST 
    0x708: v708(0x0) = CONST 
    0x70a: v70a = CALLER 
    0x70b: v70b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x720: v720 = AND v70b(0xffffffffffffffffffffffffffffffffffffffff), v70a
    0x721: v721(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x736: v736 = AND v721(0xffffffffffffffffffffffffffffffffffffffff), v720
    0x738: MSTORE v708(0x0), v736
    0x739: v739(0x20) = CONST 
    0x73b: v73b(0x20) = ADD v739(0x20), v708(0x0)
    0x73e: MSTORE v73b(0x20), v706(0x5)
    0x73f: v73f(0x20) = CONST 
    0x741: v741(0x40) = ADD v73f(0x20), v73b(0x20)
    0x742: v742(0x0) = CONST 
    0x744: v744 = SHA3 v742(0x0), v741(0x40)
    0x745: v745 = SLOAD v744
    0x746: v746 = LT v745, v1b3
    0x747: v747 = ISZERO v746
    0x748: v748 = ISZERO v747
    0x749: v749 = ISZERO v748
    0x74a: v74a(0x752) = CONST 
    0x74d: JUMPI v74a(0x752), v749

    Begin block 0x74e
    prev=[0x704], succ=[]
    =================================
    0x74e: v74e(0x0) = CONST 
    0x751: REVERT v74e(0x0), v74e(0x0)

    Begin block 0x752
    prev=[0x704], succ=[0x1c3]
    =================================
    0x754: v754(0x7) = CONST 
    0x756: v756(0x0) = CONST 
    0x758: v758 = CALLER 
    0x759: v759(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76e: v76e = AND v759(0xffffffffffffffffffffffffffffffffffffffff), v758
    0x76f: v76f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x784: v784 = AND v76f(0xffffffffffffffffffffffffffffffffffffffff), v76e
    0x786: MSTORE v756(0x0), v784
    0x787: v787(0x20) = CONST 
    0x789: v789(0x20) = ADD v787(0x20), v756(0x0)
    0x78c: MSTORE v789(0x20), v754(0x7)
    0x78d: v78d(0x20) = CONST 
    0x78f: v78f(0x40) = ADD v78d(0x20), v789(0x20)
    0x790: v790(0x0) = CONST 
    0x792: v792 = SHA3 v790(0x0), v78f(0x40)
    0x793: v793(0x0) = CONST 
    0x796: v796(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ab: v7ab = AND v796(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0x7ac: v7ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c1: v7c1 = AND v7ac(0xffffffffffffffffffffffffffffffffffffffff), v7ab
    0x7c3: MSTORE v793(0x0), v7c1
    0x7c4: v7c4(0x20) = CONST 
    0x7c6: v7c6(0x20) = ADD v7c4(0x20), v793(0x0)
    0x7c9: MSTORE v7c6(0x20), v792
    0x7ca: v7ca(0x20) = CONST 
    0x7cc: v7cc(0x40) = ADD v7ca(0x20), v7c6(0x20)
    0x7cd: v7cd(0x0) = CONST 
    0x7cf: v7cf = SHA3 v7cd(0x0), v7cc(0x40)
    0x7d2: SSTORE v7cf, v1b3
    0x7d4: v7d4(0x1) = CONST 
    0x7dc: JUMP v186(0x1c3)

    Begin block 0x1c3
    prev=[0x752], succ=[]
    =================================
    0x1c4: v1c4(0x40) = CONST 
    0x1c6: v1c6 = MLOAD v1c4(0x40)
    0x1c9: v1c9 = ISZERO v7d4(0x1)
    0x1ca: v1ca = ISZERO v1c9
    0x1cb: v1cb = ISZERO v1ca
    0x1cc: v1cc = ISZERO v1cb
    0x1ce: MSTORE v1c6, v1cc
    0x1cf: v1cf(0x20) = CONST 
    0x1d1: v1d1 = ADD v1cf(0x20), v1c6
    0x1d5: v1d5(0x40) = CONST 
    0x1d7: v1d7 = MLOAD v1d5(0x40)
    0x1da: v1da = SUB v1d1, v1d7
    0x1dc: RETURN v1d7, v1da

}

function totalSupply()() public {
    Begin block 0x1dd
    prev=[], succ=[0x1e5, 0x1e9]
    =================================
    0x1de: v1de = CALLVALUE 
    0x1e0: v1e0 = ISZERO v1de
    0x1e1: v1e1(0x1e9) = CONST 
    0x1e4: JUMPI v1e1(0x1e9), v1e0

    Begin block 0x1e5
    prev=[0x1dd], succ=[]
    =================================
    0x1e5: v1e5(0x0) = CONST 
    0x1e8: REVERT v1e5(0x0), v1e5(0x0)

    Begin block 0x1e9
    prev=[0x1dd], succ=[0x7dd]
    =================================
    0x1eb: v1eb(0x1f2) = CONST 
    0x1ee: v1ee(0x7dd) = CONST 
    0x1f1: JUMP v1ee(0x7dd)

    Begin block 0x7dd
    prev=[0x1e9], succ=[0x1f2]
    =================================
    0x7de: v7de(0x4) = CONST 
    0x7e0: v7e0 = SLOAD v7de(0x4)
    0x7e2: JUMP v1eb(0x1f2)

    Begin block 0x1f2
    prev=[0x7dd], succ=[]
    =================================
    0x1f3: v1f3(0x40) = CONST 
    0x1f5: v1f5 = MLOAD v1f3(0x40)
    0x1f9: MSTORE v1f5, v7e0
    0x1fa: v1fa(0x20) = CONST 
    0x1fc: v1fc = ADD v1fa(0x20), v1f5
    0x200: v200(0x40) = CONST 
    0x202: v202 = MLOAD v200(0x40)
    0x205: v205 = SUB v1fc, v202
    0x207: RETURN v202, v205

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x208
    prev=[], succ=[0x210, 0x214]
    =================================
    0x209: v209 = CALLVALUE 
    0x20b: v20b = ISZERO v209
    0x20c: v20c(0x214) = CONST 
    0x20f: JUMPI v20c(0x214), v20b

    Begin block 0x210
    prev=[0x208], succ=[]
    =================================
    0x210: v210(0x0) = CONST 
    0x213: REVERT v210(0x0), v210(0x0)

    Begin block 0x214
    prev=[0x208], succ=[0x7e3]
    =================================
    0x216: v216(0x273) = CONST 
    0x219: v219(0x4) = CONST 
    0x21c: v21c = CALLDATASIZE 
    0x21d: v21d = SUB v21c, v219(0x4)
    0x21f: v21f = ADD v219(0x4), v21d
    0x223: v223 = CALLDATALOAD v219(0x4)
    0x224: v224(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x239: v239 = AND v224(0xffffffffffffffffffffffffffffffffffffffff), v223
    0x23b: v23b(0x20) = CONST 
    0x23d: v23d(0x24) = ADD v23b(0x20), v219(0x4)
    0x243: v243 = CALLDATALOAD v23d(0x24)
    0x244: v244(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x259: v259 = AND v244(0xffffffffffffffffffffffffffffffffffffffff), v243
    0x25b: v25b(0x20) = CONST 
    0x25d: v25d(0x44) = ADD v25b(0x20), v23d(0x24)
    0x263: v263 = CALLDATALOAD v25d(0x44)
    0x265: v265(0x20) = CONST 
    0x267: v267(0x64) = ADD v265(0x20), v25d(0x44)
    0x26f: v26f(0x7e3) = CONST 
    0x272: JUMP v26f(0x7e3)

    Begin block 0x7e3
    prev=[0x214], succ=[0x81c, 0x820]
    =================================
    0x7e4: v7e4(0x0) = CONST 
    0x7e7: v7e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fc: v7fc(0x0) = AND v7e7(0xffffffffffffffffffffffffffffffffffffffff), v7e4(0x0)
    0x7fe: v7fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x813: v813 = AND v7fe(0xffffffffffffffffffffffffffffffffffffffff), v259
    0x814: v814 = EQ v813, v7fc(0x0)
    0x815: v815 = ISZERO v814
    0x816: v816 = ISZERO v815
    0x817: v817 = ISZERO v816
    0x818: v818(0x820) = CONST 
    0x81b: JUMPI v818(0x820), v817

    Begin block 0x81c
    prev=[0x7e3], succ=[]
    =================================
    0x81c: v81c(0x0) = CONST 
    0x81f: REVERT v81c(0x0), v81c(0x0)

    Begin block 0x820
    prev=[0x7e3], succ=[0x82b, 0x82f]
    =================================
    0x821: v821(0x0) = CONST 
    0x824: v824 = GT v263, v821(0x0)
    0x825: v825 = ISZERO v824
    0x826: v826 = ISZERO v825
    0x827: v827(0x82f) = CONST 
    0x82a: JUMPI v827(0x82f), v826

    Begin block 0x82b
    prev=[0x820], succ=[]
    =================================
    0x82b: v82b(0x0) = CONST 
    0x82e: REVERT v82b(0x0), v82b(0x0)

    Begin block 0x82f
    prev=[0x820], succ=[0x879, 0x87d]
    =================================
    0x831: v831(0x5) = CONST 
    0x833: v833(0x0) = CONST 
    0x836: v836(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84b: v84b = AND v836(0xffffffffffffffffffffffffffffffffffffffff), v239
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x861: v861 = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v84b
    0x863: MSTORE v833(0x0), v861
    0x864: v864(0x20) = CONST 
    0x866: v866(0x20) = ADD v864(0x20), v833(0x0)
    0x869: MSTORE v866(0x20), v831(0x5)
    0x86a: v86a(0x20) = CONST 
    0x86c: v86c(0x40) = ADD v86a(0x20), v866(0x20)
    0x86d: v86d(0x0) = CONST 
    0x86f: v86f = SHA3 v86d(0x0), v86c(0x40)
    0x870: v870 = SLOAD v86f
    0x871: v871 = LT v870, v263
    0x872: v872 = ISZERO v871
    0x873: v873 = ISZERO v872
    0x874: v874 = ISZERO v873
    0x875: v875(0x87d) = CONST 
    0x878: JUMPI v875(0x87d), v874

    Begin block 0x879
    prev=[0x82f], succ=[]
    =================================
    0x879: v879(0x0) = CONST 
    0x87c: REVERT v879(0x0), v879(0x0)

    Begin block 0x87d
    prev=[0x82f], succ=[0x908, 0x90c]
    =================================
    0x87e: v87e(0x5) = CONST 
    0x880: v880(0x0) = CONST 
    0x883: v883(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x898: v898 = AND v883(0xffffffffffffffffffffffffffffffffffffffff), v259
    0x899: v899(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ae: v8ae = AND v899(0xffffffffffffffffffffffffffffffffffffffff), v898
    0x8b0: MSTORE v880(0x0), v8ae
    0x8b1: v8b1(0x20) = CONST 
    0x8b3: v8b3(0x20) = ADD v8b1(0x20), v880(0x0)
    0x8b6: MSTORE v8b3(0x20), v87e(0x5)
    0x8b7: v8b7(0x20) = CONST 
    0x8b9: v8b9(0x40) = ADD v8b7(0x20), v8b3(0x20)
    0x8ba: v8ba(0x0) = CONST 
    0x8bc: v8bc = SHA3 v8ba(0x0), v8b9(0x40)
    0x8bd: v8bd = SLOAD v8bc
    0x8bf: v8bf(0x5) = CONST 
    0x8c1: v8c1(0x0) = CONST 
    0x8c4: v8c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d9: v8d9 = AND v8c4(0xffffffffffffffffffffffffffffffffffffffff), v259
    0x8da: v8da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ef: v8ef = AND v8da(0xffffffffffffffffffffffffffffffffffffffff), v8d9
    0x8f1: MSTORE v8c1(0x0), v8ef
    0x8f2: v8f2(0x20) = CONST 
    0x8f4: v8f4(0x20) = ADD v8f2(0x20), v8c1(0x0)
    0x8f7: MSTORE v8f4(0x20), v8bf(0x5)
    0x8f8: v8f8(0x20) = CONST 
    0x8fa: v8fa(0x40) = ADD v8f8(0x20), v8f4(0x20)
    0x8fb: v8fb(0x0) = CONST 
    0x8fd: v8fd = SHA3 v8fb(0x0), v8fa(0x40)
    0x8fe: v8fe = SLOAD v8fd
    0x8ff: v8ff = ADD v8fe, v263
    0x900: v900 = LT v8ff, v8bd
    0x901: v901 = ISZERO v900
    0x902: v902 = ISZERO v901
    0x903: v903 = ISZERO v902
    0x904: v904(0x90c) = CONST 
    0x907: JUMPI v904(0x90c), v903

    Begin block 0x908
    prev=[0x87d], succ=[]
    =================================
    0x908: v908(0x0) = CONST 
    0x90b: REVERT v908(0x0), v908(0x0)

    Begin block 0x90c
    prev=[0x87d], succ=[0x993, 0x997]
    =================================
    0x90d: v90d(0x7) = CONST 
    0x90f: v90f(0x0) = CONST 
    0x912: v912(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x927: v927 = AND v912(0xffffffffffffffffffffffffffffffffffffffff), v239
    0x928: v928(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93d: v93d = AND v928(0xffffffffffffffffffffffffffffffffffffffff), v927
    0x93f: MSTORE v90f(0x0), v93d
    0x940: v940(0x20) = CONST 
    0x942: v942(0x20) = ADD v940(0x20), v90f(0x0)
    0x945: MSTORE v942(0x20), v90d(0x7)
    0x946: v946(0x20) = CONST 
    0x948: v948(0x40) = ADD v946(0x20), v942(0x20)
    0x949: v949(0x0) = CONST 
    0x94b: v94b = SHA3 v949(0x0), v948(0x40)
    0x94c: v94c(0x0) = CONST 
    0x94e: v94e = CALLER 
    0x94f: v94f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x964: v964 = AND v94f(0xffffffffffffffffffffffffffffffffffffffff), v94e
    0x965: v965(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97a: v97a = AND v965(0xffffffffffffffffffffffffffffffffffffffff), v964
    0x97c: MSTORE v94c(0x0), v97a
    0x97d: v97d(0x20) = CONST 
    0x97f: v97f(0x20) = ADD v97d(0x20), v94c(0x0)
    0x982: MSTORE v97f(0x20), v94b
    0x983: v983(0x20) = CONST 
    0x985: v985(0x40) = ADD v983(0x20), v97f(0x20)
    0x986: v986(0x0) = CONST 
    0x988: v988 = SHA3 v986(0x0), v985(0x40)
    0x989: v989 = SLOAD v988
    0x98b: v98b = GT v263, v989
    0x98c: v98c = ISZERO v98b
    0x98d: v98d = ISZERO v98c
    0x98e: v98e = ISZERO v98d
    0x98f: v98f(0x997) = CONST 
    0x992: JUMPI v98f(0x997), v98e

    Begin block 0x993
    prev=[0x90c], succ=[]
    =================================
    0x993: v993(0x0) = CONST 
    0x996: REVERT v993(0x0), v993(0x0)

    Begin block 0x997
    prev=[0x90c], succ=[0x9e9]
    =================================
    0x998: v998(0x9e9) = CONST 
    0x99c: v99c(0x5) = CONST 
    0x99e: v99e(0x0) = CONST 
    0x9a1: v9a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b6: v9b6 = AND v9a1(0xffffffffffffffffffffffffffffffffffffffff), v239
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v9b6
    0x9ce: MSTORE v99e(0x0), v9cc
    0x9cf: v9cf(0x20) = CONST 
    0x9d1: v9d1(0x20) = ADD v9cf(0x20), v99e(0x0)
    0x9d4: MSTORE v9d1(0x20), v99c(0x5)
    0x9d5: v9d5(0x20) = CONST 
    0x9d7: v9d7(0x40) = ADD v9d5(0x20), v9d1(0x20)
    0x9d8: v9d8(0x0) = CONST 
    0x9da: v9da = SHA3 v9d8(0x0), v9d7(0x40)
    0x9db: v9db = SLOAD v9da
    0x9dc: v9dc(0x168f) = CONST 
    0x9e2: v9e2(0xffffffff) = CONST 
    0x9e7: v9e7(0x168f) = AND v9e2(0xffffffff), v9dc(0x168f)
    0x9e8: v9e8_0 = CALLPRIVATE v9e7(0x168f), v263, v9db, v998(0x9e9)

    Begin block 0x9e9
    prev=[0x997], succ=[0xa7e]
    =================================
    0x9ea: v9ea(0x5) = CONST 
    0x9ec: v9ec(0x0) = CONST 
    0x9ef: v9ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa04: va04 = AND v9ef(0xffffffffffffffffffffffffffffffffffffffff), v239
    0xa05: va05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1a: va1a = AND va05(0xffffffffffffffffffffffffffffffffffffffff), va04
    0xa1c: MSTORE v9ec(0x0), va1a
    0xa1d: va1d(0x20) = CONST 
    0xa1f: va1f(0x20) = ADD va1d(0x20), v9ec(0x0)
    0xa22: MSTORE va1f(0x20), v9ea(0x5)
    0xa23: va23(0x20) = CONST 
    0xa25: va25(0x40) = ADD va23(0x20), va1f(0x20)
    0xa26: va26(0x0) = CONST 
    0xa28: va28 = SHA3 va26(0x0), va25(0x40)
    0xa2b: SSTORE va28, v9e8_0
    0xa2d: va2d(0xa7e) = CONST 
    0xa31: va31(0x5) = CONST 
    0xa33: va33(0x0) = CONST 
    0xa36: va36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4b: va4b = AND va36(0xffffffffffffffffffffffffffffffffffffffff), v259
    0xa4c: va4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa61: va61 = AND va4c(0xffffffffffffffffffffffffffffffffffffffff), va4b
    0xa63: MSTORE va33(0x0), va61
    0xa64: va64(0x20) = CONST 
    0xa66: va66(0x20) = ADD va64(0x20), va33(0x0)
    0xa69: MSTORE va66(0x20), va31(0x5)
    0xa6a: va6a(0x20) = CONST 
    0xa6c: va6c(0x40) = ADD va6a(0x20), va66(0x20)
    0xa6d: va6d(0x0) = CONST 
    0xa6f: va6f = SHA3 va6d(0x0), va6c(0x40)
    0xa70: va70 = SLOAD va6f
    0xa71: va71(0x16ab) = CONST 
    0xa77: va77(0xffffffff) = CONST 
    0xa7c: va7c(0x16ab) = AND va77(0xffffffff), va71(0x16ab)
    0xa7d: va7d_0 = CALLPRIVATE va7c(0x16ab), v263, va70, va2d(0xa7e)

    Begin block 0xa7e
    prev=[0x9e9], succ=[0xb50]
    =================================
    0xa7f: va7f(0x5) = CONST 
    0xa81: va81(0x0) = CONST 
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa99: va99 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), v259
    0xa9a: va9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaaf: vaaf = AND va9a(0xffffffffffffffffffffffffffffffffffffffff), va99
    0xab1: MSTORE va81(0x0), vaaf
    0xab2: vab2(0x20) = CONST 
    0xab4: vab4(0x20) = ADD vab2(0x20), va81(0x0)
    0xab7: MSTORE vab4(0x20), va7f(0x5)
    0xab8: vab8(0x20) = CONST 
    0xaba: vaba(0x40) = ADD vab8(0x20), vab4(0x20)
    0xabb: vabb(0x0) = CONST 
    0xabd: vabd = SHA3 vabb(0x0), vaba(0x40)
    0xac0: SSTORE vabd, va7d_0
    0xac2: vac2(0xb50) = CONST 
    0xac6: vac6(0x7) = CONST 
    0xac8: vac8(0x0) = CONST 
    0xacb: vacb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae0: vae0 = AND vacb(0xffffffffffffffffffffffffffffffffffffffff), v239
    0xae1: vae1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf6: vaf6 = AND vae1(0xffffffffffffffffffffffffffffffffffffffff), vae0
    0xaf8: MSTORE vac8(0x0), vaf6
    0xaf9: vaf9(0x20) = CONST 
    0xafb: vafb(0x20) = ADD vaf9(0x20), vac8(0x0)
    0xafe: MSTORE vafb(0x20), vac6(0x7)
    0xaff: vaff(0x20) = CONST 
    0xb01: vb01(0x40) = ADD vaff(0x20), vafb(0x20)
    0xb02: vb02(0x0) = CONST 
    0xb04: vb04 = SHA3 vb02(0x0), vb01(0x40)
    0xb05: vb05(0x0) = CONST 
    0xb07: vb07 = CALLER 
    0xb08: vb08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1d: vb1d = AND vb08(0xffffffffffffffffffffffffffffffffffffffff), vb07
    0xb1e: vb1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb33: vb33 = AND vb1e(0xffffffffffffffffffffffffffffffffffffffff), vb1d
    0xb35: MSTORE vb05(0x0), vb33
    0xb36: vb36(0x20) = CONST 
    0xb38: vb38(0x20) = ADD vb36(0x20), vb05(0x0)
    0xb3b: MSTORE vb38(0x20), vb04
    0xb3c: vb3c(0x20) = CONST 
    0xb3e: vb3e(0x40) = ADD vb3c(0x20), vb38(0x20)
    0xb3f: vb3f(0x0) = CONST 
    0xb41: vb41 = SHA3 vb3f(0x0), vb3e(0x40)
    0xb42: vb42 = SLOAD vb41
    0xb43: vb43(0x168f) = CONST 
    0xb49: vb49(0xffffffff) = CONST 
    0xb4e: vb4e(0x168f) = AND vb49(0xffffffff), vb43(0x168f)
    0xb4f: vb4f_0 = CALLPRIVATE vb4e(0x168f), v263, vb42, vac2(0xb50)

    Begin block 0xb50
    prev=[0xa7e], succ=[0x273]
    =================================
    0xb51: vb51(0x7) = CONST 
    0xb53: vb53(0x0) = CONST 
    0xb56: vb56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb6b: vb6b = AND vb56(0xffffffffffffffffffffffffffffffffffffffff), v239
    0xb6c: vb6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb81: vb81 = AND vb6c(0xffffffffffffffffffffffffffffffffffffffff), vb6b
    0xb83: MSTORE vb53(0x0), vb81
    0xb84: vb84(0x20) = CONST 
    0xb86: vb86(0x20) = ADD vb84(0x20), vb53(0x0)
    0xb89: MSTORE vb86(0x20), vb51(0x7)
    0xb8a: vb8a(0x20) = CONST 
    0xb8c: vb8c(0x40) = ADD vb8a(0x20), vb86(0x20)
    0xb8d: vb8d(0x0) = CONST 
    0xb8f: vb8f = SHA3 vb8d(0x0), vb8c(0x40)
    0xb90: vb90(0x0) = CONST 
    0xb92: vb92 = CALLER 
    0xb93: vb93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba8: vba8 = AND vb93(0xffffffffffffffffffffffffffffffffffffffff), vb92
    0xba9: vba9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbbe: vbbe = AND vba9(0xffffffffffffffffffffffffffffffffffffffff), vba8
    0xbc0: MSTORE vb90(0x0), vbbe
    0xbc1: vbc1(0x20) = CONST 
    0xbc3: vbc3(0x20) = ADD vbc1(0x20), vb90(0x0)
    0xbc6: MSTORE vbc3(0x20), vb8f
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9(0x40) = ADD vbc7(0x20), vbc3(0x20)
    0xbca: vbca(0x0) = CONST 
    0xbcc: vbcc = SHA3 vbca(0x0), vbc9(0x40)
    0xbcf: SSTORE vbcc, vb4f_0
    0xbd2: vbd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe7: vbe7 = AND vbd2(0xffffffffffffffffffffffffffffffffffffffff), v259
    0xbe9: vbe9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbfe: vbfe = AND vbe9(0xffffffffffffffffffffffffffffffffffffffff), v239
    0xbff: vbff(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xc21: vc21(0x40) = CONST 
    0xc23: vc23 = MLOAD vc21(0x40)
    0xc27: MSTORE vc23, v263
    0xc28: vc28(0x20) = CONST 
    0xc2a: vc2a = ADD vc28(0x20), vc23
    0xc2e: vc2e(0x40) = CONST 
    0xc30: vc30 = MLOAD vc2e(0x40)
    0xc33: vc33 = SUB vc2a, vc30
    0xc35: LOG3 vc30, vc33, vbff(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbfe, vbe7
    0xc36: vc36(0x1) = CONST 
    0xc3f: JUMP v216(0x273)

    Begin block 0x273
    prev=[0xb50], succ=[]
    =================================
    0x274: v274(0x40) = CONST 
    0x276: v276 = MLOAD v274(0x40)
    0x279: v279 = ISZERO vc36(0x1)
    0x27a: v27a = ISZERO v279
    0x27b: v27b = ISZERO v27a
    0x27c: v27c = ISZERO v27b
    0x27e: MSTORE v276, v27c
    0x27f: v27f(0x20) = CONST 
    0x281: v281 = ADD v27f(0x20), v276
    0x285: v285(0x40) = CONST 
    0x287: v287 = MLOAD v285(0x40)
    0x28a: v28a = SUB v281, v287
    0x28c: RETURN v287, v28a

}

function decimals()() public {
    Begin block 0x28d
    prev=[], succ=[0x295, 0x299]
    =================================
    0x28e: v28e = CALLVALUE 
    0x290: v290 = ISZERO v28e
    0x291: v291(0x299) = CONST 
    0x294: JUMPI v291(0x299), v290

    Begin block 0x295
    prev=[0x28d], succ=[]
    =================================
    0x295: v295(0x0) = CONST 
    0x298: REVERT v295(0x0), v295(0x0)

    Begin block 0x299
    prev=[0x28d], succ=[0xc40]
    =================================
    0x29b: v29b(0x2a2) = CONST 
    0x29e: v29e(0xc40) = CONST 
    0x2a1: JUMP v29e(0xc40)

    Begin block 0xc40
    prev=[0x299], succ=[0x2a2]
    =================================
    0xc41: vc41(0x3) = CONST 
    0xc43: vc43(0x0) = CONST 
    0xc46: vc46 = SLOAD vc41(0x3)
    0xc48: vc48(0x100) = CONST 
    0xc4b: vc4b(0x1) = EXP vc48(0x100), vc43(0x0)
    0xc4d: vc4d = DIV vc46, vc4b(0x1)
    0xc4e: vc4e(0xff) = CONST 
    0xc50: vc50 = AND vc4e(0xff), vc4d
    0xc52: JUMP v29b(0x2a2)

    Begin block 0x2a2
    prev=[0xc40], succ=[]
    =================================
    0x2a3: v2a3(0x40) = CONST 
    0x2a5: v2a5 = MLOAD v2a3(0x40)
    0x2a8: v2a8(0xff) = CONST 
    0x2aa: v2aa = AND v2a8(0xff), vc50
    0x2ab: v2ab(0xff) = CONST 
    0x2ad: v2ad = AND v2ab(0xff), v2aa
    0x2af: MSTORE v2a5, v2ad
    0x2b0: v2b0(0x20) = CONST 
    0x2b2: v2b2 = ADD v2b0(0x20), v2a5
    0x2b6: v2b6(0x40) = CONST 
    0x2b8: v2b8 = MLOAD v2b6(0x40)
    0x2bb: v2bb = SUB v2b2, v2b8
    0x2bd: RETURN v2b8, v2bb

}

function withdrawEther(uint256)() public {
    Begin block 0x2be
    prev=[], succ=[0x2c6, 0x2ca]
    =================================
    0x2bf: v2bf = CALLVALUE 
    0x2c1: v2c1 = ISZERO v2bf
    0x2c2: v2c2(0x2ca) = CONST 
    0x2c5: JUMPI v2c2(0x2ca), v2c1

    Begin block 0x2c6
    prev=[0x2be], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c9: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2ca
    prev=[0x2be], succ=[0x2e9]
    =================================
    0x2cc: v2cc(0x2e9) = CONST 
    0x2cf: v2cf(0x4) = CONST 
    0x2d2: v2d2 = CALLDATASIZE 
    0x2d3: v2d3 = SUB v2d2, v2cf(0x4)
    0x2d5: v2d5 = ADD v2cf(0x4), v2d3
    0x2d9: v2d9 = CALLDATALOAD v2cf(0x4)
    0x2db: v2db(0x20) = CONST 
    0x2dd: v2dd(0x24) = ADD v2db(0x20), v2cf(0x4)
    0x2e5: v2e5(0xc53) = CONST 
    0x2e8: CALLPRIVATE v2e5(0xc53), v2d9, v2cc(0x2e9)

    Begin block 0x2e9
    prev=[0x2ca], succ=[]
    =================================
    0x2ea: STOP 

}

function burn(uint256)() public {
    Begin block 0x2eb
    prev=[], succ=[0x2f3, 0x2f7]
    =================================
    0x2ec: v2ec = CALLVALUE 
    0x2ee: v2ee = ISZERO v2ec
    0x2ef: v2ef(0x2f7) = CONST 
    0x2f2: JUMPI v2ef(0x2f7), v2ee

    Begin block 0x2f3
    prev=[0x2eb], succ=[]
    =================================
    0x2f3: v2f3(0x0) = CONST 
    0x2f6: REVERT v2f3(0x0), v2f3(0x0)

    Begin block 0x2f7
    prev=[0x2eb], succ=[0xcf8]
    =================================
    0x2f9: v2f9(0x316) = CONST 
    0x2fc: v2fc(0x4) = CONST 
    0x2ff: v2ff = CALLDATASIZE 
    0x300: v300 = SUB v2ff, v2fc(0x4)
    0x302: v302 = ADD v2fc(0x4), v300
    0x306: v306 = CALLDATALOAD v2fc(0x4)
    0x308: v308(0x20) = CONST 
    0x30a: v30a(0x24) = ADD v308(0x20), v2fc(0x4)
    0x312: v312(0xcf8) = CONST 
    0x315: JUMP v312(0xcf8)

    Begin block 0xcf8
    prev=[0x2f7], succ=[0xd44, 0xd48]
    =================================
    0xcf9: vcf9(0x0) = CONST 
    0xcfc: vcfc(0x5) = CONST 
    0xcfe: vcfe(0x0) = CONST 
    0xd00: vd00 = CALLER 
    0xd01: vd01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd16: vd16 = AND vd01(0xffffffffffffffffffffffffffffffffffffffff), vd00
    0xd17: vd17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2c: vd2c = AND vd17(0xffffffffffffffffffffffffffffffffffffffff), vd16
    0xd2e: MSTORE vcfe(0x0), vd2c
    0xd2f: vd2f(0x20) = CONST 
    0xd31: vd31(0x20) = ADD vd2f(0x20), vcfe(0x0)
    0xd34: MSTORE vd31(0x20), vcfc(0x5)
    0xd35: vd35(0x20) = CONST 
    0xd37: vd37(0x40) = ADD vd35(0x20), vd31(0x20)
    0xd38: vd38(0x0) = CONST 
    0xd3a: vd3a = SHA3 vd38(0x0), vd37(0x40)
    0xd3b: vd3b = SLOAD vd3a
    0xd3c: vd3c = LT vd3b, v306
    0xd3d: vd3d = ISZERO vd3c
    0xd3e: vd3e = ISZERO vd3d
    0xd3f: vd3f = ISZERO vd3e
    0xd40: vd40(0xd48) = CONST 
    0xd43: JUMPI vd40(0xd48), vd3f

    Begin block 0xd44
    prev=[0xcf8], succ=[]
    =================================
    0xd44: vd44(0x0) = CONST 
    0xd47: REVERT vd44(0x0), vd44(0x0)

    Begin block 0xd48
    prev=[0xcf8], succ=[0xd53, 0xd57]
    =================================
    0xd49: vd49(0x0) = CONST 
    0xd4c: vd4c = GT v306, vd49(0x0)
    0xd4d: vd4d = ISZERO vd4c
    0xd4e: vd4e = ISZERO vd4d
    0xd4f: vd4f(0xd57) = CONST 
    0xd52: JUMPI vd4f(0xd57), vd4e

    Begin block 0xd53
    prev=[0xd48], succ=[]
    =================================
    0xd53: vd53(0x0) = CONST 
    0xd56: REVERT vd53(0x0), vd53(0x0)

    Begin block 0xd57
    prev=[0xd48], succ=[0xda9]
    =================================
    0xd58: vd58(0xda9) = CONST 
    0xd5c: vd5c(0x5) = CONST 
    0xd5e: vd5e(0x0) = CONST 
    0xd60: vd60 = CALLER 
    0xd61: vd61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd76: vd76 = AND vd61(0xffffffffffffffffffffffffffffffffffffffff), vd60
    0xd77: vd77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8c: vd8c = AND vd77(0xffffffffffffffffffffffffffffffffffffffff), vd76
    0xd8e: MSTORE vd5e(0x0), vd8c
    0xd8f: vd8f(0x20) = CONST 
    0xd91: vd91(0x20) = ADD vd8f(0x20), vd5e(0x0)
    0xd94: MSTORE vd91(0x20), vd5c(0x5)
    0xd95: vd95(0x20) = CONST 
    0xd97: vd97(0x40) = ADD vd95(0x20), vd91(0x20)
    0xd98: vd98(0x0) = CONST 
    0xd9a: vd9a = SHA3 vd98(0x0), vd97(0x40)
    0xd9b: vd9b = SLOAD vd9a
    0xd9c: vd9c(0x168f) = CONST 
    0xda2: vda2(0xffffffff) = CONST 
    0xda7: vda7(0x168f) = AND vda2(0xffffffff), vd9c(0x168f)
    0xda8: vda8_0 = CALLPRIVATE vda7(0x168f), v306, vd9b, vd58(0xda9)

    Begin block 0xda9
    prev=[0xd57], succ=[0xe01]
    =================================
    0xdaa: vdaa(0x5) = CONST 
    0xdac: vdac(0x0) = CONST 
    0xdae: vdae = CALLER 
    0xdaf: vdaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc4: vdc4 = AND vdaf(0xffffffffffffffffffffffffffffffffffffffff), vdae
    0xdc5: vdc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdda: vdda = AND vdc5(0xffffffffffffffffffffffffffffffffffffffff), vdc4
    0xddc: MSTORE vdac(0x0), vdda
    0xddd: vddd(0x20) = CONST 
    0xddf: vddf(0x20) = ADD vddd(0x20), vdac(0x0)
    0xde2: MSTORE vddf(0x20), vdaa(0x5)
    0xde3: vde3(0x20) = CONST 
    0xde5: vde5(0x40) = ADD vde3(0x20), vddf(0x20)
    0xde6: vde6(0x0) = CONST 
    0xde8: vde8 = SHA3 vde6(0x0), vde5(0x40)
    0xdeb: SSTORE vde8, vda8_0
    0xded: vded(0xe01) = CONST 
    0xdf1: vdf1(0x4) = CONST 
    0xdf3: vdf3 = SLOAD vdf1(0x4)
    0xdf4: vdf4(0x168f) = CONST 
    0xdfa: vdfa(0xffffffff) = CONST 
    0xdff: vdff(0x168f) = AND vdfa(0xffffffff), vdf4(0x168f)
    0xe00: ve00_0 = CALLPRIVATE vdff(0x168f), v306, vdf3, vded(0xe01)

    Begin block 0xe01
    prev=[0xda9], succ=[0x316]
    =================================
    0xe02: ve02(0x4) = CONST 
    0xe06: SSTORE ve02(0x4), ve00_0
    0xe08: ve08 = CALLER 
    0xe09: ve09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1e: ve1e = AND ve09(0xffffffffffffffffffffffffffffffffffffffff), ve08
    0xe1f: ve1f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xe41: ve41(0x40) = CONST 
    0xe43: ve43 = MLOAD ve41(0x40)
    0xe47: MSTORE ve43, v306
    0xe48: ve48(0x20) = CONST 
    0xe4a: ve4a = ADD ve48(0x20), ve43
    0xe4e: ve4e(0x40) = CONST 
    0xe50: ve50 = MLOAD ve4e(0x40)
    0xe53: ve53 = SUB ve4a, ve50
    0xe55: LOG2 ve50, ve53, ve1f(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), ve1e
    0xe56: ve56(0x1) = CONST 
    0xe5d: JUMP v2f9(0x316)

    Begin block 0x316
    prev=[0xe01], succ=[]
    =================================
    0x317: v317(0x40) = CONST 
    0x319: v319 = MLOAD v317(0x40)
    0x31c: v31c = ISZERO ve56(0x1)
    0x31d: v31d = ISZERO v31c
    0x31e: v31e = ISZERO v31d
    0x31f: v31f = ISZERO v31e
    0x321: MSTORE v319, v31f
    0x322: v322(0x20) = CONST 
    0x324: v324 = ADD v322(0x20), v319
    0x328: v328(0x40) = CONST 
    0x32a: v32a = MLOAD v328(0x40)
    0x32d: v32d = SUB v324, v32a
    0x32f: RETURN v32a, v32d

}

function unfreeze(uint256)() public {
    Begin block 0x330
    prev=[], succ=[0x338, 0x33c]
    =================================
    0x331: v331 = CALLVALUE 
    0x333: v333 = ISZERO v331
    0x334: v334(0x33c) = CONST 
    0x337: JUMPI v334(0x33c), v333

    Begin block 0x338
    prev=[0x330], succ=[]
    =================================
    0x338: v338(0x0) = CONST 
    0x33b: REVERT v338(0x0), v338(0x0)

    Begin block 0x33c
    prev=[0x330], succ=[0xe5e]
    =================================
    0x33e: v33e(0x35b) = CONST 
    0x341: v341(0x4) = CONST 
    0x344: v344 = CALLDATASIZE 
    0x345: v345 = SUB v344, v341(0x4)
    0x347: v347 = ADD v341(0x4), v345
    0x34b: v34b = CALLDATALOAD v341(0x4)
    0x34d: v34d(0x20) = CONST 
    0x34f: v34f(0x24) = ADD v34d(0x20), v341(0x4)
    0x357: v357(0xe5e) = CONST 
    0x35a: JUMP v357(0xe5e)

    Begin block 0xe5e
    prev=[0x33c], succ=[0xeaa, 0xeae]
    =================================
    0xe5f: ve5f(0x0) = CONST 
    0xe62: ve62(0x6) = CONST 
    0xe64: ve64(0x0) = CONST 
    0xe66: ve66 = CALLER 
    0xe67: ve67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7c: ve7c = AND ve67(0xffffffffffffffffffffffffffffffffffffffff), ve66
    0xe7d: ve7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe92: ve92 = AND ve7d(0xffffffffffffffffffffffffffffffffffffffff), ve7c
    0xe94: MSTORE ve64(0x0), ve92
    0xe95: ve95(0x20) = CONST 
    0xe97: ve97(0x20) = ADD ve95(0x20), ve64(0x0)
    0xe9a: MSTORE ve97(0x20), ve62(0x6)
    0xe9b: ve9b(0x20) = CONST 
    0xe9d: ve9d(0x40) = ADD ve9b(0x20), ve97(0x20)
    0xe9e: ve9e(0x0) = CONST 
    0xea0: vea0 = SHA3 ve9e(0x0), ve9d(0x40)
    0xea1: vea1 = SLOAD vea0
    0xea2: vea2 = LT vea1, v34b
    0xea3: vea3 = ISZERO vea2
    0xea4: vea4 = ISZERO vea3
    0xea5: vea5 = ISZERO vea4
    0xea6: vea6(0xeae) = CONST 
    0xea9: JUMPI vea6(0xeae), vea5

    Begin block 0xeaa
    prev=[0xe5e], succ=[]
    =================================
    0xeaa: veaa(0x0) = CONST 
    0xead: REVERT veaa(0x0), veaa(0x0)

    Begin block 0xeae
    prev=[0xe5e], succ=[0xeb9, 0xebd]
    =================================
    0xeaf: veaf(0x0) = CONST 
    0xeb2: veb2 = GT v34b, veaf(0x0)
    0xeb3: veb3 = ISZERO veb2
    0xeb4: veb4 = ISZERO veb3
    0xeb5: veb5(0xebd) = CONST 
    0xeb8: JUMPI veb5(0xebd), veb4

    Begin block 0xeb9
    prev=[0xeae], succ=[]
    =================================
    0xeb9: veb9(0x0) = CONST 
    0xebc: REVERT veb9(0x0), veb9(0x0)

    Begin block 0xebd
    prev=[0xeae], succ=[0xf0f]
    =================================
    0xebe: vebe(0xf0f) = CONST 
    0xec2: vec2(0x6) = CONST 
    0xec4: vec4(0x0) = CONST 
    0xec6: vec6 = CALLER 
    0xec7: vec7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedc: vedc = AND vec7(0xffffffffffffffffffffffffffffffffffffffff), vec6
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef2: vef2 = AND vedd(0xffffffffffffffffffffffffffffffffffffffff), vedc
    0xef4: MSTORE vec4(0x0), vef2
    0xef5: vef5(0x20) = CONST 
    0xef7: vef7(0x20) = ADD vef5(0x20), vec4(0x0)
    0xefa: MSTORE vef7(0x20), vec2(0x6)
    0xefb: vefb(0x20) = CONST 
    0xefd: vefd(0x40) = ADD vefb(0x20), vef7(0x20)
    0xefe: vefe(0x0) = CONST 
    0xf00: vf00 = SHA3 vefe(0x0), vefd(0x40)
    0xf01: vf01 = SLOAD vf00
    0xf02: vf02(0x168f) = CONST 
    0xf08: vf08(0xffffffff) = CONST 
    0xf0d: vf0d(0x168f) = AND vf08(0xffffffff), vf02(0x168f)
    0xf0e: vf0e_0 = CALLPRIVATE vf0d(0x168f), v34b, vf01, vebe(0xf0f)

    Begin block 0xf0f
    prev=[0xebd], succ=[0xfa4]
    =================================
    0xf10: vf10(0x6) = CONST 
    0xf12: vf12(0x0) = CONST 
    0xf14: vf14 = CALLER 
    0xf15: vf15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2a: vf2a = AND vf15(0xffffffffffffffffffffffffffffffffffffffff), vf14
    0xf2b: vf2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf40: vf40 = AND vf2b(0xffffffffffffffffffffffffffffffffffffffff), vf2a
    0xf42: MSTORE vf12(0x0), vf40
    0xf43: vf43(0x20) = CONST 
    0xf45: vf45(0x20) = ADD vf43(0x20), vf12(0x0)
    0xf48: MSTORE vf45(0x20), vf10(0x6)
    0xf49: vf49(0x20) = CONST 
    0xf4b: vf4b(0x40) = ADD vf49(0x20), vf45(0x20)
    0xf4c: vf4c(0x0) = CONST 
    0xf4e: vf4e = SHA3 vf4c(0x0), vf4b(0x40)
    0xf51: SSTORE vf4e, vf0e_0
    0xf53: vf53(0xfa4) = CONST 
    0xf57: vf57(0x5) = CONST 
    0xf59: vf59(0x0) = CONST 
    0xf5b: vf5b = CALLER 
    0xf5c: vf5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf71: vf71 = AND vf5c(0xffffffffffffffffffffffffffffffffffffffff), vf5b
    0xf72: vf72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf87: vf87 = AND vf72(0xffffffffffffffffffffffffffffffffffffffff), vf71
    0xf89: MSTORE vf59(0x0), vf87
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c(0x20) = ADD vf8a(0x20), vf59(0x0)
    0xf8f: MSTORE vf8c(0x20), vf57(0x5)
    0xf90: vf90(0x20) = CONST 
    0xf92: vf92(0x40) = ADD vf90(0x20), vf8c(0x20)
    0xf93: vf93(0x0) = CONST 
    0xf95: vf95 = SHA3 vf93(0x0), vf92(0x40)
    0xf96: vf96 = SLOAD vf95
    0xf97: vf97(0x16ab) = CONST 
    0xf9d: vf9d(0xffffffff) = CONST 
    0xfa2: vfa2(0x16ab) = AND vf9d(0xffffffff), vf97(0x16ab)
    0xfa3: vfa3_0 = CALLPRIVATE vfa2(0x16ab), v34b, vf96, vf53(0xfa4)

    Begin block 0xfa4
    prev=[0xf0f], succ=[0x35b]
    =================================
    0xfa5: vfa5(0x5) = CONST 
    0xfa7: vfa7(0x0) = CONST 
    0xfa9: vfa9 = CALLER 
    0xfaa: vfaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfbf: vfbf = AND vfaa(0xffffffffffffffffffffffffffffffffffffffff), vfa9
    0xfc0: vfc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd5: vfd5 = AND vfc0(0xffffffffffffffffffffffffffffffffffffffff), vfbf
    0xfd7: MSTORE vfa7(0x0), vfd5
    0xfd8: vfd8(0x20) = CONST 
    0xfda: vfda(0x20) = ADD vfd8(0x20), vfa7(0x0)
    0xfdd: MSTORE vfda(0x20), vfa5(0x5)
    0xfde: vfde(0x20) = CONST 
    0xfe0: vfe0(0x40) = ADD vfde(0x20), vfda(0x20)
    0xfe1: vfe1(0x0) = CONST 
    0xfe3: vfe3 = SHA3 vfe1(0x0), vfe0(0x40)
    0xfe6: SSTORE vfe3, vfa3_0
    0xfe8: vfe8 = CALLER 
    0xfe9: vfe9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xffe: vffe = AND vfe9(0xffffffffffffffffffffffffffffffffffffffff), vfe8
    0xfff: vfff(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f) = CONST 
    0x1021: v1021(0x40) = CONST 
    0x1023: v1023 = MLOAD v1021(0x40)
    0x1027: MSTORE v1023, v34b
    0x1028: v1028(0x20) = CONST 
    0x102a: v102a = ADD v1028(0x20), v1023
    0x102e: v102e(0x40) = CONST 
    0x1030: v1030 = MLOAD v102e(0x40)
    0x1033: v1033 = SUB v102a, v1030
    0x1035: LOG2 v1030, v1033, vfff(0x2cfce4af01bcb9d6cf6c84ee1b7c491100b8695368264146a94d71e10a63083f), vffe
    0x1036: v1036(0x1) = CONST 
    0x103d: JUMP v33e(0x35b)

    Begin block 0x35b
    prev=[0xfa4], succ=[]
    =================================
    0x35c: v35c(0x40) = CONST 
    0x35e: v35e = MLOAD v35c(0x40)
    0x361: v361 = ISZERO v1036(0x1)
    0x362: v362 = ISZERO v361
    0x363: v363 = ISZERO v362
    0x364: v364 = ISZERO v363
    0x366: MSTORE v35e, v364
    0x367: v367(0x20) = CONST 
    0x369: v369 = ADD v367(0x20), v35e
    0x36d: v36d(0x40) = CONST 
    0x36f: v36f = MLOAD v36d(0x40)
    0x372: v372 = SUB v369, v36f
    0x374: RETURN v36f, v372

}

function balanceOf(address)() public {
    Begin block 0x375
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x376: v376 = CALLVALUE 
    0x378: v378 = ISZERO v376
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x375], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x375], succ=[0x103e]
    =================================
    0x383: v383(0x3b6) = CONST 
    0x386: v386(0x4) = CONST 
    0x389: v389 = CALLDATASIZE 
    0x38a: v38a = SUB v389, v386(0x4)
    0x38c: v38c = ADD v386(0x4), v38a
    0x390: v390 = CALLDATALOAD v386(0x4)
    0x391: v391(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a6: v3a6 = AND v391(0xffffffffffffffffffffffffffffffffffffffff), v390
    0x3a8: v3a8(0x20) = CONST 
    0x3aa: v3aa(0x24) = ADD v3a8(0x20), v386(0x4)
    0x3b2: v3b2(0x103e) = CONST 
    0x3b5: JUMP v3b2(0x103e)

    Begin block 0x103e
    prev=[0x381], succ=[0x3b6]
    =================================
    0x103f: v103f(0x5) = CONST 
    0x1041: v1041(0x20) = CONST 
    0x1043: MSTORE v1041(0x20), v103f(0x5)
    0x1045: v1045(0x0) = CONST 
    0x1047: MSTORE v1045(0x0), v3a6
    0x1048: v1048(0x40) = CONST 
    0x104a: v104a(0x0) = CONST 
    0x104c: v104c = SHA3 v104a(0x0), v1048(0x40)
    0x104d: v104d(0x0) = CONST 
    0x1053: v1053 = SLOAD v104c
    0x1055: JUMP v383(0x3b6)

    Begin block 0x3b6
    prev=[0x103e], succ=[]
    =================================
    0x3b7: v3b7(0x40) = CONST 
    0x3b9: v3b9 = MLOAD v3b7(0x40)
    0x3bd: MSTORE v3b9, v1053
    0x3be: v3be(0x20) = CONST 
    0x3c0: v3c0 = ADD v3be(0x20), v3b9
    0x3c4: v3c4(0x40) = CONST 
    0x3c6: v3c6 = MLOAD v3c4(0x40)
    0x3c9: v3c9 = SUB v3c0, v3c6
    0x3cb: RETURN v3c6, v3c9

}

function owner()() public {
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
    prev=[0x3cc], succ=[0x1056]
    =================================
    0x3da: v3da(0x3e1) = CONST 
    0x3dd: v3dd(0x1056) = CONST 
    0x3e0: JUMP v3dd(0x1056)

    Begin block 0x1056
    prev=[0x3d8], succ=[0x3e1]
    =================================
    0x1057: v1057(0x0) = CONST 
    0x105b: v105b = SLOAD v1057(0x0)
    0x105d: v105d(0x100) = CONST 
    0x1060: v1060(0x1) = EXP v105d(0x100), v1057(0x0)
    0x1062: v1062 = DIV v105b, v1060(0x1)
    0x1063: v1063(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1078: v1078 = AND v1063(0xffffffffffffffffffffffffffffffffffffffff), v1062
    0x107a: JUMP v3da(0x3e1)

    Begin block 0x3e1
    prev=[0x1056], succ=[]
    =================================
    0x3e2: v3e2(0x40) = CONST 
    0x3e4: v3e4 = MLOAD v3e2(0x40)
    0x3e7: v3e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fc: v3fc = AND v3e7(0xffffffffffffffffffffffffffffffffffffffff), v1078
    0x3fd: v3fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x412: v412 = AND v3fd(0xffffffffffffffffffffffffffffffffffffffff), v3fc
    0x414: MSTORE v3e4, v412
    0x415: v415(0x20) = CONST 
    0x417: v417 = ADD v415(0x20), v3e4
    0x41b: v41b(0x40) = CONST 
    0x41d: v41d = MLOAD v41b(0x40)
    0x420: v420 = SUB v417, v41d
    0x422: RETURN v41d, v420

}

function symbol()() public {
    Begin block 0x423
    prev=[], succ=[0x42b, 0x42f]
    =================================
    0x424: v424 = CALLVALUE 
    0x426: v426 = ISZERO v424
    0x427: v427(0x42f) = CONST 
    0x42a: JUMPI v427(0x42f), v426

    Begin block 0x42b
    prev=[0x423], succ=[]
    =================================
    0x42b: v42b(0x0) = CONST 
    0x42e: REVERT v42b(0x0), v42b(0x0)

    Begin block 0x42f
    prev=[0x423], succ=[0x438]
    =================================
    0x431: v431(0x438) = CONST 
    0x434: v434(0x107b) = CONST 
    0x437: v437_0, v437_1 = CALLPRIVATE v434(0x107b), v431(0x438)

    Begin block 0x438
    prev=[0x42f], succ=[0x45d]
    =================================
    0x439: v439(0x40) = CONST 
    0x43b: v43b = MLOAD v439(0x40)
    0x43e: v43e(0x20) = CONST 
    0x440: v440 = ADD v43e(0x20), v43b
    0x443: v443 = SUB v440, v43b
    0x445: MSTORE v43b, v443
    0x449: v449 = MLOAD v437_0
    0x44b: MSTORE v440, v449
    0x44c: v44c(0x20) = CONST 
    0x44e: v44e = ADD v44c(0x20), v440
    0x452: v452 = MLOAD v437_0
    0x454: v454(0x20) = CONST 
    0x456: v456 = ADD v454(0x20), v437_0
    0x45b: v45b(0x0) = CONST 
    0x41ea: v41ea(0x45d) = CONST 
    0x420a: JUMP v41ea(0x45d)

    Begin block 0x45d
    prev=[0x438, 0x466], succ=[0x466, 0x478]
    =================================
    0x45d_0x0: v45d_0 = PHI v45b(0x0), v471
    0x460: v460 = LT v45d_0, v452
    0x461: v461 = ISZERO v460
    0x462: v462(0x478) = CONST 
    0x465: JUMPI v462(0x478), v461

    Begin block 0x466
    prev=[0x45d], succ=[0x45d]
    =================================
    0x466_0x0: v466_0 = PHI v45b(0x0), v471
    0x468: v468 = ADD v456, v466_0
    0x469: v469 = MLOAD v468
    0x46c: v46c = ADD v44e, v466_0
    0x46d: MSTORE v46c, v469
    0x46e: v46e(0x20) = CONST 
    0x471: v471 = ADD v466_0, v46e(0x20)
    0x474: v474(0x45d) = CONST 
    0x477: JUMP v474(0x45d)

    Begin block 0x478
    prev=[0x45d], succ=[0x48c, 0x4a5]
    =================================
    0x481: v481 = ADD v452, v44e
    0x483: v483(0x1f) = CONST 
    0x485: v485 = AND v483(0x1f), v452
    0x487: v487 = ISZERO v485
    0x488: v488(0x4a5) = CONST 
    0x48b: JUMPI v488(0x4a5), v487

    Begin block 0x48c
    prev=[0x478], succ=[0x4a5]
    =================================
    0x48e: v48e = SUB v481, v485
    0x490: v490 = MLOAD v48e
    0x491: v491(0x1) = CONST 
    0x494: v494(0x20) = CONST 
    0x496: v496 = SUB v494(0x20), v485
    0x497: v497(0x100) = CONST 
    0x49a: v49a = EXP v497(0x100), v496
    0x49b: v49b = SUB v49a, v491(0x1)
    0x49c: v49c = NOT v49b
    0x49d: v49d = AND v49c, v490
    0x49f: MSTORE v48e, v49d
    0x4a0: v4a0(0x20) = CONST 
    0x4a2: v4a2 = ADD v4a0(0x20), v48e
    0x4bea: v4bea(0x4a5) = CONST 
    0x4c0a: JUMP v4bea(0x4a5)

    Begin block 0x4a5
    prev=[0x478, 0x48c], succ=[]
    =================================
    0x4a5_0x1: v4a5_1 = PHI v481, v4a2
    0x4ab: v4ab(0x40) = CONST 
    0x4ad: v4ad = MLOAD v4ab(0x40)
    0x4b0: v4b0 = SUB v4a5_1, v4ad
    0x4b2: RETURN v4ad, v4b0

}

function transfer(address,uint256)() public {
    Begin block 0x4b3
    prev=[], succ=[0x4bb, 0x4bf]
    =================================
    0x4b4: v4b4 = CALLVALUE 
    0x4b6: v4b6 = ISZERO v4b4
    0x4b7: v4b7(0x4bf) = CONST 
    0x4ba: JUMPI v4b7(0x4bf), v4b6

    Begin block 0x4bb
    prev=[0x4b3], succ=[]
    =================================
    0x4bb: v4bb(0x0) = CONST 
    0x4be: REVERT v4bb(0x0), v4bb(0x0)

    Begin block 0x4bf
    prev=[0x4b3], succ=[0x1119]
    =================================
    0x4c1: v4c1(0x4fe) = CONST 
    0x4c4: v4c4(0x4) = CONST 
    0x4c7: v4c7 = CALLDATASIZE 
    0x4c8: v4c8 = SUB v4c7, v4c4(0x4)
    0x4ca: v4ca = ADD v4c4(0x4), v4c8
    0x4ce: v4ce = CALLDATALOAD v4c4(0x4)
    0x4cf: v4cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e4: v4e4 = AND v4cf(0xffffffffffffffffffffffffffffffffffffffff), v4ce
    0x4e6: v4e6(0x20) = CONST 
    0x4e8: v4e8(0x24) = ADD v4e6(0x20), v4c4(0x4)
    0x4ee: v4ee = CALLDATALOAD v4e8(0x24)
    0x4f0: v4f0(0x20) = CONST 
    0x4f2: v4f2(0x44) = ADD v4f0(0x20), v4e8(0x24)
    0x4fa: v4fa(0x1119) = CONST 
    0x4fd: JUMP v4fa(0x1119)

    Begin block 0x1119
    prev=[0x4bf], succ=[0x1151, 0x1155]
    =================================
    0x111a: v111a(0x0) = CONST 
    0x111c: v111c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1131: v1131(0x0) = AND v111c(0xffffffffffffffffffffffffffffffffffffffff), v111a(0x0)
    0x1133: v1133(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1148: v1148 = AND v1133(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x1149: v1149 = EQ v1148, v1131(0x0)
    0x114a: v114a = ISZERO v1149
    0x114b: v114b = ISZERO v114a
    0x114c: v114c = ISZERO v114b
    0x114d: v114d(0x1155) = CONST 
    0x1150: JUMPI v114d(0x1155), v114c

    Begin block 0x1151
    prev=[0x1119], succ=[]
    =================================
    0x1151: v1151(0x0) = CONST 
    0x1154: REVERT v1151(0x0), v1151(0x0)

    Begin block 0x1155
    prev=[0x1119], succ=[0x1160, 0x1164]
    =================================
    0x1156: v1156(0x0) = CONST 
    0x1159: v1159 = GT v4ee, v1156(0x0)
    0x115a: v115a = ISZERO v1159
    0x115b: v115b = ISZERO v115a
    0x115c: v115c(0x1164) = CONST 
    0x115f: JUMPI v115c(0x1164), v115b

    Begin block 0x1160
    prev=[0x1155], succ=[]
    =================================
    0x1160: v1160(0x0) = CONST 
    0x1163: REVERT v1160(0x0), v1160(0x0)

    Begin block 0x1164
    prev=[0x1155], succ=[0x11ae, 0x11b2]
    =================================
    0x1166: v1166(0x5) = CONST 
    0x1168: v1168(0x0) = CONST 
    0x116a: v116a = CALLER 
    0x116b: v116b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1180: v1180 = AND v116b(0xffffffffffffffffffffffffffffffffffffffff), v116a
    0x1181: v1181(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1196: v1196 = AND v1181(0xffffffffffffffffffffffffffffffffffffffff), v1180
    0x1198: MSTORE v1168(0x0), v1196
    0x1199: v1199(0x20) = CONST 
    0x119b: v119b(0x20) = ADD v1199(0x20), v1168(0x0)
    0x119e: MSTORE v119b(0x20), v1166(0x5)
    0x119f: v119f(0x20) = CONST 
    0x11a1: v11a1(0x40) = ADD v119f(0x20), v119b(0x20)
    0x11a2: v11a2(0x0) = CONST 
    0x11a4: v11a4 = SHA3 v11a2(0x0), v11a1(0x40)
    0x11a5: v11a5 = SLOAD v11a4
    0x11a6: v11a6 = LT v11a5, v4ee
    0x11a7: v11a7 = ISZERO v11a6
    0x11a8: v11a8 = ISZERO v11a7
    0x11a9: v11a9 = ISZERO v11a8
    0x11aa: v11aa(0x11b2) = CONST 
    0x11ad: JUMPI v11aa(0x11b2), v11a9

    Begin block 0x11ae
    prev=[0x1164], succ=[]
    =================================
    0x11ae: v11ae(0x0) = CONST 
    0x11b1: REVERT v11ae(0x0), v11ae(0x0)

    Begin block 0x11b2
    prev=[0x1164], succ=[0x123d, 0x1241]
    =================================
    0x11b3: v11b3(0x5) = CONST 
    0x11b5: v11b5(0x0) = CONST 
    0x11b8: v11b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11cd: v11cd = AND v11b8(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x11ce: v11ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e3: v11e3 = AND v11ce(0xffffffffffffffffffffffffffffffffffffffff), v11cd
    0x11e5: MSTORE v11b5(0x0), v11e3
    0x11e6: v11e6(0x20) = CONST 
    0x11e8: v11e8(0x20) = ADD v11e6(0x20), v11b5(0x0)
    0x11eb: MSTORE v11e8(0x20), v11b3(0x5)
    0x11ec: v11ec(0x20) = CONST 
    0x11ee: v11ee(0x40) = ADD v11ec(0x20), v11e8(0x20)
    0x11ef: v11ef(0x0) = CONST 
    0x11f1: v11f1 = SHA3 v11ef(0x0), v11ee(0x40)
    0x11f2: v11f2 = SLOAD v11f1
    0x11f4: v11f4(0x5) = CONST 
    0x11f6: v11f6(0x0) = CONST 
    0x11f9: v11f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120e: v120e = AND v11f9(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x120f: v120f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1224: v1224 = AND v120f(0xffffffffffffffffffffffffffffffffffffffff), v120e
    0x1226: MSTORE v11f6(0x0), v1224
    0x1227: v1227(0x20) = CONST 
    0x1229: v1229(0x20) = ADD v1227(0x20), v11f6(0x0)
    0x122c: MSTORE v1229(0x20), v11f4(0x5)
    0x122d: v122d(0x20) = CONST 
    0x122f: v122f(0x40) = ADD v122d(0x20), v1229(0x20)
    0x1230: v1230(0x0) = CONST 
    0x1232: v1232 = SHA3 v1230(0x0), v122f(0x40)
    0x1233: v1233 = SLOAD v1232
    0x1234: v1234 = ADD v1233, v4ee
    0x1235: v1235 = LT v1234, v11f2
    0x1236: v1236 = ISZERO v1235
    0x1237: v1237 = ISZERO v1236
    0x1238: v1238 = ISZERO v1237
    0x1239: v1239(0x1241) = CONST 
    0x123c: JUMPI v1239(0x1241), v1238

    Begin block 0x123d
    prev=[0x11b2], succ=[]
    =================================
    0x123d: v123d(0x0) = CONST 
    0x1240: REVERT v123d(0x0), v123d(0x0)

    Begin block 0x1241
    prev=[0x11b2], succ=[0x1293]
    =================================
    0x1242: v1242(0x1293) = CONST 
    0x1246: v1246(0x5) = CONST 
    0x1248: v1248(0x0) = CONST 
    0x124a: v124a = CALLER 
    0x124b: v124b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1260: v1260 = AND v124b(0xffffffffffffffffffffffffffffffffffffffff), v124a
    0x1261: v1261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1276: v1276 = AND v1261(0xffffffffffffffffffffffffffffffffffffffff), v1260
    0x1278: MSTORE v1248(0x0), v1276
    0x1279: v1279(0x20) = CONST 
    0x127b: v127b(0x20) = ADD v1279(0x20), v1248(0x0)
    0x127e: MSTORE v127b(0x20), v1246(0x5)
    0x127f: v127f(0x20) = CONST 
    0x1281: v1281(0x40) = ADD v127f(0x20), v127b(0x20)
    0x1282: v1282(0x0) = CONST 
    0x1284: v1284 = SHA3 v1282(0x0), v1281(0x40)
    0x1285: v1285 = SLOAD v1284
    0x1286: v1286(0x168f) = CONST 
    0x128c: v128c(0xffffffff) = CONST 
    0x1291: v1291(0x168f) = AND v128c(0xffffffff), v1286(0x168f)
    0x1292: v1292_0 = CALLPRIVATE v1291(0x168f), v4ee, v1285, v1242(0x1293)

    Begin block 0x1293
    prev=[0x1241], succ=[0x1328]
    =================================
    0x1294: v1294(0x5) = CONST 
    0x1296: v1296(0x0) = CONST 
    0x1298: v1298 = CALLER 
    0x1299: v1299(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ae: v12ae = AND v1299(0xffffffffffffffffffffffffffffffffffffffff), v1298
    0x12af: v12af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c4: v12c4 = AND v12af(0xffffffffffffffffffffffffffffffffffffffff), v12ae
    0x12c6: MSTORE v1296(0x0), v12c4
    0x12c7: v12c7(0x20) = CONST 
    0x12c9: v12c9(0x20) = ADD v12c7(0x20), v1296(0x0)
    0x12cc: MSTORE v12c9(0x20), v1294(0x5)
    0x12cd: v12cd(0x20) = CONST 
    0x12cf: v12cf(0x40) = ADD v12cd(0x20), v12c9(0x20)
    0x12d0: v12d0(0x0) = CONST 
    0x12d2: v12d2 = SHA3 v12d0(0x0), v12cf(0x40)
    0x12d5: SSTORE v12d2, v1292_0
    0x12d7: v12d7(0x1328) = CONST 
    0x12db: v12db(0x5) = CONST 
    0x12dd: v12dd(0x0) = CONST 
    0x12e0: v12e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f5: v12f5 = AND v12e0(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x12f6: v12f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130b: v130b = AND v12f6(0xffffffffffffffffffffffffffffffffffffffff), v12f5
    0x130d: MSTORE v12dd(0x0), v130b
    0x130e: v130e(0x20) = CONST 
    0x1310: v1310(0x20) = ADD v130e(0x20), v12dd(0x0)
    0x1313: MSTORE v1310(0x20), v12db(0x5)
    0x1314: v1314(0x20) = CONST 
    0x1316: v1316(0x40) = ADD v1314(0x20), v1310(0x20)
    0x1317: v1317(0x0) = CONST 
    0x1319: v1319 = SHA3 v1317(0x0), v1316(0x40)
    0x131a: v131a = SLOAD v1319
    0x131b: v131b(0x16ab) = CONST 
    0x1321: v1321(0xffffffff) = CONST 
    0x1326: v1326(0x16ab) = AND v1321(0xffffffff), v131b(0x16ab)
    0x1327: v1327_0 = CALLPRIVATE v1326(0x16ab), v4ee, v131a, v12d7(0x1328)

    Begin block 0x1328
    prev=[0x1293], succ=[0x4fe]
    =================================
    0x1329: v1329(0x5) = CONST 
    0x132b: v132b(0x0) = CONST 
    0x132e: v132e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1343: v1343 = AND v132e(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x1344: v1344(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1359: v1359 = AND v1344(0xffffffffffffffffffffffffffffffffffffffff), v1343
    0x135b: MSTORE v132b(0x0), v1359
    0x135c: v135c(0x20) = CONST 
    0x135e: v135e(0x20) = ADD v135c(0x20), v132b(0x0)
    0x1361: MSTORE v135e(0x20), v1329(0x5)
    0x1362: v1362(0x20) = CONST 
    0x1364: v1364(0x40) = ADD v1362(0x20), v135e(0x20)
    0x1365: v1365(0x0) = CONST 
    0x1367: v1367 = SHA3 v1365(0x0), v1364(0x40)
    0x136a: SSTORE v1367, v1327_0
    0x136d: v136d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1382: v1382 = AND v136d(0xffffffffffffffffffffffffffffffffffffffff), v4e4
    0x1383: v1383 = CALLER 
    0x1384: v1384(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1399: v1399 = AND v1384(0xffffffffffffffffffffffffffffffffffffffff), v1383
    0x139a: v139a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x13bc: v13bc(0x40) = CONST 
    0x13be: v13be = MLOAD v13bc(0x40)
    0x13c2: MSTORE v13be, v4ee
    0x13c3: v13c3(0x20) = CONST 
    0x13c5: v13c5 = ADD v13c3(0x20), v13be
    0x13c9: v13c9(0x40) = CONST 
    0x13cb: v13cb = MLOAD v13c9(0x40)
    0x13ce: v13ce = SUB v13c5, v13cb
    0x13d0: LOG3 v13cb, v13ce, v139a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1399, v1382
    0x13d3: JUMP v4c1(0x4fe)

    Begin block 0x4fe
    prev=[0x1328], succ=[]
    =================================
    0x4ff: STOP 

}

function freezeOf(address)() public {
    Begin block 0x500
    prev=[], succ=[0x508, 0x50c]
    =================================
    0x501: v501 = CALLVALUE 
    0x503: v503 = ISZERO v501
    0x504: v504(0x50c) = CONST 
    0x507: JUMPI v504(0x50c), v503

    Begin block 0x508
    prev=[0x500], succ=[]
    =================================
    0x508: v508(0x0) = CONST 
    0x50b: REVERT v508(0x0), v508(0x0)

    Begin block 0x50c
    prev=[0x500], succ=[0x13d4]
    =================================
    0x50e: v50e(0x541) = CONST 
    0x511: v511(0x4) = CONST 
    0x514: v514 = CALLDATASIZE 
    0x515: v515 = SUB v514, v511(0x4)
    0x517: v517 = ADD v511(0x4), v515
    0x51b: v51b = CALLDATALOAD v511(0x4)
    0x51c: v51c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x531: v531 = AND v51c(0xffffffffffffffffffffffffffffffffffffffff), v51b
    0x533: v533(0x20) = CONST 
    0x535: v535(0x24) = ADD v533(0x20), v511(0x4)
    0x53d: v53d(0x13d4) = CONST 
    0x540: JUMP v53d(0x13d4)

    Begin block 0x13d4
    prev=[0x50c], succ=[0x541]
    =================================
    0x13d5: v13d5(0x6) = CONST 
    0x13d7: v13d7(0x20) = CONST 
    0x13d9: MSTORE v13d7(0x20), v13d5(0x6)
    0x13db: v13db(0x0) = CONST 
    0x13dd: MSTORE v13db(0x0), v531
    0x13de: v13de(0x40) = CONST 
    0x13e0: v13e0(0x0) = CONST 
    0x13e2: v13e2 = SHA3 v13e0(0x0), v13de(0x40)
    0x13e3: v13e3(0x0) = CONST 
    0x13e9: v13e9 = SLOAD v13e2
    0x13eb: JUMP v50e(0x541)

    Begin block 0x541
    prev=[0x13d4], succ=[]
    =================================
    0x542: v542(0x40) = CONST 
    0x544: v544 = MLOAD v542(0x40)
    0x548: MSTORE v544, v13e9
    0x549: v549(0x20) = CONST 
    0x54b: v54b = ADD v549(0x20), v544
    0x54f: v54f(0x40) = CONST 
    0x551: v551 = MLOAD v54f(0x40)
    0x554: v554 = SUB v54b, v551
    0x556: RETURN v551, v554

}

function freeze(uint256)() public {
    Begin block 0x557
    prev=[], succ=[0x55f, 0x563]
    =================================
    0x558: v558 = CALLVALUE 
    0x55a: v55a = ISZERO v558
    0x55b: v55b(0x563) = CONST 
    0x55e: JUMPI v55b(0x563), v55a

    Begin block 0x55f
    prev=[0x557], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x562: REVERT v55f(0x0), v55f(0x0)

    Begin block 0x563
    prev=[0x557], succ=[0x13ec]
    =================================
    0x565: v565(0x582) = CONST 
    0x568: v568(0x4) = CONST 
    0x56b: v56b = CALLDATASIZE 
    0x56c: v56c = SUB v56b, v568(0x4)
    0x56e: v56e = ADD v568(0x4), v56c
    0x572: v572 = CALLDATALOAD v568(0x4)
    0x574: v574(0x20) = CONST 
    0x576: v576(0x24) = ADD v574(0x20), v568(0x4)
    0x57e: v57e(0x13ec) = CONST 
    0x581: JUMP v57e(0x13ec)

    Begin block 0x13ec
    prev=[0x563], succ=[0x1438, 0x143c]
    =================================
    0x13ed: v13ed(0x0) = CONST 
    0x13f0: v13f0(0x5) = CONST 
    0x13f2: v13f2(0x0) = CONST 
    0x13f4: v13f4 = CALLER 
    0x13f5: v13f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x140a: v140a = AND v13f5(0xffffffffffffffffffffffffffffffffffffffff), v13f4
    0x140b: v140b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1420: v1420 = AND v140b(0xffffffffffffffffffffffffffffffffffffffff), v140a
    0x1422: MSTORE v13f2(0x0), v1420
    0x1423: v1423(0x20) = CONST 
    0x1425: v1425(0x20) = ADD v1423(0x20), v13f2(0x0)
    0x1428: MSTORE v1425(0x20), v13f0(0x5)
    0x1429: v1429(0x20) = CONST 
    0x142b: v142b(0x40) = ADD v1429(0x20), v1425(0x20)
    0x142c: v142c(0x0) = CONST 
    0x142e: v142e = SHA3 v142c(0x0), v142b(0x40)
    0x142f: v142f = SLOAD v142e
    0x1430: v1430 = LT v142f, v572
    0x1431: v1431 = ISZERO v1430
    0x1432: v1432 = ISZERO v1431
    0x1433: v1433 = ISZERO v1432
    0x1434: v1434(0x143c) = CONST 
    0x1437: JUMPI v1434(0x143c), v1433

    Begin block 0x1438
    prev=[0x13ec], succ=[]
    =================================
    0x1438: v1438(0x0) = CONST 
    0x143b: REVERT v1438(0x0), v1438(0x0)

    Begin block 0x143c
    prev=[0x13ec], succ=[0x1447, 0x144b]
    =================================
    0x143d: v143d(0x0) = CONST 
    0x1440: v1440 = GT v572, v143d(0x0)
    0x1441: v1441 = ISZERO v1440
    0x1442: v1442 = ISZERO v1441
    0x1443: v1443(0x144b) = CONST 
    0x1446: JUMPI v1443(0x144b), v1442

    Begin block 0x1447
    prev=[0x143c], succ=[]
    =================================
    0x1447: v1447(0x0) = CONST 
    0x144a: REVERT v1447(0x0), v1447(0x0)

    Begin block 0x144b
    prev=[0x143c], succ=[0x149d]
    =================================
    0x144c: v144c(0x149d) = CONST 
    0x1450: v1450(0x5) = CONST 
    0x1452: v1452(0x0) = CONST 
    0x1454: v1454 = CALLER 
    0x1455: v1455(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146a: v146a = AND v1455(0xffffffffffffffffffffffffffffffffffffffff), v1454
    0x146b: v146b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1480: v1480 = AND v146b(0xffffffffffffffffffffffffffffffffffffffff), v146a
    0x1482: MSTORE v1452(0x0), v1480
    0x1483: v1483(0x20) = CONST 
    0x1485: v1485(0x20) = ADD v1483(0x20), v1452(0x0)
    0x1488: MSTORE v1485(0x20), v1450(0x5)
    0x1489: v1489(0x20) = CONST 
    0x148b: v148b(0x40) = ADD v1489(0x20), v1485(0x20)
    0x148c: v148c(0x0) = CONST 
    0x148e: v148e = SHA3 v148c(0x0), v148b(0x40)
    0x148f: v148f = SLOAD v148e
    0x1490: v1490(0x168f) = CONST 
    0x1496: v1496(0xffffffff) = CONST 
    0x149b: v149b(0x168f) = AND v1496(0xffffffff), v1490(0x168f)
    0x149c: v149c_0 = CALLPRIVATE v149b(0x168f), v572, v148f, v144c(0x149d)

    Begin block 0x149d
    prev=[0x144b], succ=[0x1532]
    =================================
    0x149e: v149e(0x5) = CONST 
    0x14a0: v14a0(0x0) = CONST 
    0x14a2: v14a2 = CALLER 
    0x14a3: v14a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b8: v14b8 = AND v14a3(0xffffffffffffffffffffffffffffffffffffffff), v14a2
    0x14b9: v14b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ce: v14ce = AND v14b9(0xffffffffffffffffffffffffffffffffffffffff), v14b8
    0x14d0: MSTORE v14a0(0x0), v14ce
    0x14d1: v14d1(0x20) = CONST 
    0x14d3: v14d3(0x20) = ADD v14d1(0x20), v14a0(0x0)
    0x14d6: MSTORE v14d3(0x20), v149e(0x5)
    0x14d7: v14d7(0x20) = CONST 
    0x14d9: v14d9(0x40) = ADD v14d7(0x20), v14d3(0x20)
    0x14da: v14da(0x0) = CONST 
    0x14dc: v14dc = SHA3 v14da(0x0), v14d9(0x40)
    0x14df: SSTORE v14dc, v149c_0
    0x14e1: v14e1(0x1532) = CONST 
    0x14e5: v14e5(0x6) = CONST 
    0x14e7: v14e7(0x0) = CONST 
    0x14e9: v14e9 = CALLER 
    0x14ea: v14ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ff: v14ff = AND v14ea(0xffffffffffffffffffffffffffffffffffffffff), v14e9
    0x1500: v1500(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1515: v1515 = AND v1500(0xffffffffffffffffffffffffffffffffffffffff), v14ff
    0x1517: MSTORE v14e7(0x0), v1515
    0x1518: v1518(0x20) = CONST 
    0x151a: v151a(0x20) = ADD v1518(0x20), v14e7(0x0)
    0x151d: MSTORE v151a(0x20), v14e5(0x6)
    0x151e: v151e(0x20) = CONST 
    0x1520: v1520(0x40) = ADD v151e(0x20), v151a(0x20)
    0x1521: v1521(0x0) = CONST 
    0x1523: v1523 = SHA3 v1521(0x0), v1520(0x40)
    0x1524: v1524 = SLOAD v1523
    0x1525: v1525(0x16ab) = CONST 
    0x152b: v152b(0xffffffff) = CONST 
    0x1530: v1530(0x16ab) = AND v152b(0xffffffff), v1525(0x16ab)
    0x1531: v1531_0 = CALLPRIVATE v1530(0x16ab), v572, v1524, v14e1(0x1532)

    Begin block 0x1532
    prev=[0x149d], succ=[0x582]
    =================================
    0x1533: v1533(0x6) = CONST 
    0x1535: v1535(0x0) = CONST 
    0x1537: v1537 = CALLER 
    0x1538: v1538(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x154d: v154d = AND v1538(0xffffffffffffffffffffffffffffffffffffffff), v1537
    0x154e: v154e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1563: v1563 = AND v154e(0xffffffffffffffffffffffffffffffffffffffff), v154d
    0x1565: MSTORE v1535(0x0), v1563
    0x1566: v1566(0x20) = CONST 
    0x1568: v1568(0x20) = ADD v1566(0x20), v1535(0x0)
    0x156b: MSTORE v1568(0x20), v1533(0x6)
    0x156c: v156c(0x20) = CONST 
    0x156e: v156e(0x40) = ADD v156c(0x20), v1568(0x20)
    0x156f: v156f(0x0) = CONST 
    0x1571: v1571 = SHA3 v156f(0x0), v156e(0x40)
    0x1574: SSTORE v1571, v1531_0
    0x1576: v1576 = CALLER 
    0x1577: v1577(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158c: v158c = AND v1577(0xffffffffffffffffffffffffffffffffffffffff), v1576
    0x158d: v158d(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0) = CONST 
    0x15af: v15af(0x40) = CONST 
    0x15b1: v15b1 = MLOAD v15af(0x40)
    0x15b5: MSTORE v15b1, v572
    0x15b6: v15b6(0x20) = CONST 
    0x15b8: v15b8 = ADD v15b6(0x20), v15b1
    0x15bc: v15bc(0x40) = CONST 
    0x15be: v15be = MLOAD v15bc(0x40)
    0x15c1: v15c1 = SUB v15b8, v15be
    0x15c3: LOG2 v15be, v15c1, v158d(0xf97a274face0b5517365ad396b1fdba6f68bd3135ef603e44272adba3af5a1e0), v158c
    0x15c4: v15c4(0x1) = CONST 
    0x15cb: JUMP v565(0x582)

    Begin block 0x582
    prev=[0x1532], succ=[]
    =================================
    0x583: v583(0x40) = CONST 
    0x585: v585 = MLOAD v583(0x40)
    0x588: v588 = ISZERO v15c4(0x1)
    0x589: v589 = ISZERO v588
    0x58a: v58a = ISZERO v589
    0x58b: v58b = ISZERO v58a
    0x58d: MSTORE v585, v58b
    0x58e: v58e(0x20) = CONST 
    0x590: v590 = ADD v58e(0x20), v585
    0x594: v594(0x40) = CONST 
    0x596: v596 = MLOAD v594(0x40)
    0x599: v599 = SUB v590, v596
    0x59b: RETURN v596, v599

}

function allowance(address,address)() public {
    Begin block 0x59c
    prev=[], succ=[0x5a4, 0x5a8]
    =================================
    0x59d: v59d = CALLVALUE 
    0x59f: v59f = ISZERO v59d
    0x5a0: v5a0(0x5a8) = CONST 
    0x5a3: JUMPI v5a0(0x5a8), v59f

    Begin block 0x5a4
    prev=[0x59c], succ=[]
    =================================
    0x5a4: v5a4(0x0) = CONST 
    0x5a7: REVERT v5a4(0x0), v5a4(0x0)

    Begin block 0x5a8
    prev=[0x59c], succ=[0x15cc]
    =================================
    0x5aa: v5aa(0x5fd) = CONST 
    0x5ad: v5ad(0x4) = CONST 
    0x5b0: v5b0 = CALLDATASIZE 
    0x5b1: v5b1 = SUB v5b0, v5ad(0x4)
    0x5b3: v5b3 = ADD v5ad(0x4), v5b1
    0x5b7: v5b7 = CALLDATALOAD v5ad(0x4)
    0x5b8: v5b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5cd: v5cd = AND v5b8(0xffffffffffffffffffffffffffffffffffffffff), v5b7
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1(0x24) = ADD v5cf(0x20), v5ad(0x4)
    0x5d7: v5d7 = CALLDATALOAD v5d1(0x24)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ed: v5ed = AND v5d8(0xffffffffffffffffffffffffffffffffffffffff), v5d7
    0x5ef: v5ef(0x20) = CONST 
    0x5f1: v5f1(0x44) = ADD v5ef(0x20), v5d1(0x24)
    0x5f9: v5f9(0x15cc) = CONST 
    0x5fc: JUMP v5f9(0x15cc)

    Begin block 0x15cc
    prev=[0x5a8], succ=[0x5fd]
    =================================
    0x15cd: v15cd(0x7) = CONST 
    0x15cf: v15cf(0x20) = CONST 
    0x15d1: MSTORE v15cf(0x20), v15cd(0x7)
    0x15d3: v15d3(0x0) = CONST 
    0x15d5: MSTORE v15d3(0x0), v5cd
    0x15d6: v15d6(0x40) = CONST 
    0x15d8: v15d8(0x0) = CONST 
    0x15da: v15da = SHA3 v15d8(0x0), v15d6(0x40)
    0x15db: v15db(0x20) = CONST 
    0x15dd: MSTORE v15db(0x20), v15da
    0x15df: v15df(0x0) = CONST 
    0x15e1: MSTORE v15df(0x0), v5ed
    0x15e2: v15e2(0x40) = CONST 
    0x15e4: v15e4(0x0) = CONST 
    0x15e6: v15e6 = SHA3 v15e4(0x0), v15e2(0x40)
    0x15e7: v15e7(0x0) = CONST 
    0x15ee: v15ee = SLOAD v15e6
    0x15f0: JUMP v5aa(0x5fd)

    Begin block 0x5fd
    prev=[0x15cc], succ=[]
    =================================
    0x5fe: v5fe(0x40) = CONST 
    0x600: v600 = MLOAD v5fe(0x40)
    0x604: MSTORE v600, v15ee
    0x605: v605(0x20) = CONST 
    0x607: v607 = ADD v605(0x20), v600
    0x60b: v60b(0x40) = CONST 
    0x60d: v60d = MLOAD v60b(0x40)
    0x610: v610 = SUB v607, v60d
    0x612: RETURN v60d, v610

}

function transferOwnership(address)() public {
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
    prev=[0x613], succ=[0x15f1]
    =================================
    0x621: v621(0x654) = CONST 
    0x624: v624(0x4) = CONST 
    0x627: v627 = CALLDATASIZE 
    0x628: v628 = SUB v627, v624(0x4)
    0x62a: v62a = ADD v624(0x4), v628
    0x62e: v62e = CALLDATALOAD v624(0x4)
    0x62f: v62f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x644: v644 = AND v62f(0xffffffffffffffffffffffffffffffffffffffff), v62e
    0x646: v646(0x20) = CONST 
    0x648: v648(0x24) = ADD v646(0x20), v624(0x4)
    0x650: v650(0x15f1) = CONST 
    0x653: JUMP v650(0x15f1)

    Begin block 0x15f1
    prev=[0x61f], succ=[0x1648, 0x164c]
    =================================
    0x15f2: v15f2(0x0) = CONST 
    0x15f6: v15f6 = SLOAD v15f2(0x0)
    0x15f8: v15f8(0x100) = CONST 
    0x15fb: v15fb(0x1) = EXP v15f8(0x100), v15f2(0x0)
    0x15fd: v15fd = DIV v15f6, v15fb(0x1)
    0x15fe: v15fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1613: v1613 = AND v15fe(0xffffffffffffffffffffffffffffffffffffffff), v15fd
    0x1614: v1614(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1629: v1629 = AND v1614(0xffffffffffffffffffffffffffffffffffffffff), v1613
    0x162a: v162a = CALLER 
    0x162b: v162b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1640: v1640 = AND v162b(0xffffffffffffffffffffffffffffffffffffffff), v162a
    0x1641: v1641 = EQ v1640, v1629
    0x1642: v1642 = ISZERO v1641
    0x1643: v1643 = ISZERO v1642
    0x1644: v1644(0x164c) = CONST 
    0x1647: JUMPI v1644(0x164c), v1643

    Begin block 0x1648
    prev=[0x15f1], succ=[]
    =================================
    0x1648: v1648(0x0) = CONST 
    0x164b: REVERT v1648(0x0), v1648(0x0)

    Begin block 0x164c
    prev=[0x15f1], succ=[0x654]
    =================================
    0x164e: v164e(0x0) = CONST 
    0x1651: v1651(0x100) = CONST 
    0x1654: v1654(0x1) = EXP v1651(0x100), v164e(0x0)
    0x1656: v1656 = SLOAD v164e(0x0)
    0x1658: v1658(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x166d: v166d(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1658(0xffffffffffffffffffffffffffffffffffffffff), v1654(0x1)
    0x166e: v166e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v166d(0xffffffffffffffffffffffffffffffffffffffff)
    0x166f: v166f = AND v166e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1656
    0x1672: v1672(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1687: v1687 = AND v1672(0xffffffffffffffffffffffffffffffffffffffff), v644
    0x1688: v1688 = MUL v1687, v1654(0x1)
    0x1689: v1689 = OR v1688, v166f
    0x168b: SSTORE v164e(0x0), v1689
    0x168e: JUMP v621(0x654)

    Begin block 0x654
    prev=[0x164c], succ=[]
    =================================
    0x655: STOP 

}

function 0x656(v656arg0) private {
    Begin block 0x656
    prev=[], succ=[0x6a6, 0xe834]
    =================================
    0x657: v657(0x1) = CONST 
    0x65a: v65a = SLOAD v657(0x1)
    0x65b: v65b(0x1) = CONST 
    0x65e: v65e(0x1) = CONST 
    0x660: v660 = AND v65e(0x1), v65a
    0x661: v661 = ISZERO v660
    0x662: v662(0x100) = CONST 
    0x665: v665 = MUL v662(0x100), v661
    0x666: v666 = SUB v665, v65b(0x1)
    0x667: v667 = AND v666, v65a
    0x668: v668(0x2) = CONST 
    0x66b: v66b = DIV v667, v668(0x2)
    0x66d: v66d(0x1f) = CONST 
    0x66f: v66f = ADD v66d(0x1f), v66b
    0x670: v670(0x20) = CONST 
    0x674: v674 = DIV v66f, v670(0x20)
    0x675: v675 = MUL v674, v670(0x20)
    0x676: v676(0x20) = CONST 
    0x678: v678 = ADD v676(0x20), v675
    0x679: v679(0x40) = CONST 
    0x67b: v67b = MLOAD v679(0x40)
    0x67e: v67e = ADD v67b, v678
    0x67f: v67f(0x40) = CONST 
    0x681: MSTORE v67f(0x40), v67e
    0x688: MSTORE v67b, v66b
    0x689: v689(0x20) = CONST 
    0x68b: v68b = ADD v689(0x20), v67b
    0x68e: v68e = SLOAD v657(0x1)
    0x68f: v68f(0x1) = CONST 
    0x692: v692(0x1) = CONST 
    0x694: v694 = AND v692(0x1), v68e
    0x695: v695 = ISZERO v694
    0x696: v696(0x100) = CONST 
    0x699: v699 = MUL v696(0x100), v695
    0x69a: v69a = SUB v699, v68f(0x1)
    0x69b: v69b = AND v69a, v68e
    0x69c: v69c(0x2) = CONST 
    0x69f: v69f = DIV v69b, v69c(0x2)
    0x6a1: v6a1 = ISZERO v69f
    0x6a2: v6a2(0xe834) = CONST 
    0x6a5: JUMPI v6a2(0xe834), v6a1

    Begin block 0x6a6
    prev=[0x656], succ=[0x6ae, 0x6c1]
    =================================
    0x6a7: v6a7(0x1f) = CONST 
    0x6a9: v6a9 = LT v6a7(0x1f), v69f
    0x6aa: v6aa(0x6c1) = CONST 
    0x6ad: JUMPI v6aa(0x6c1), v6a9

    Begin block 0x6ae
    prev=[0x6a6], succ=[0xe85b]
    =================================
    0x6ae: v6ae(0x100) = CONST 
    0x6b3: v6b3 = SLOAD v657(0x1)
    0x6b4: v6b4 = DIV v6b3, v6ae(0x100)
    0x6b5: v6b5 = MUL v6b4, v6ae(0x100)
    0x6b7: MSTORE v68b, v6b5
    0x6b9: v6b9(0x20) = CONST 
    0x6bb: v6bb = ADD v6b9(0x20), v68b
    0x6bd: v6bd(0xe85b) = CONST 
    0x6c0: JUMP v6bd(0xe85b)

    Begin block 0xe85b
    prev=[0x6ae], succ=[]
    =================================
    0xe862: RETURNPRIVATE v656arg0, v67b, v656arg0

    Begin block 0x6c1
    prev=[0x6a6], succ=[0x6cf]
    =================================
    0x6c3: v6c3 = ADD v68b, v69f
    0x6c6: v6c6(0x0) = CONST 
    0x6c8: MSTORE v6c6(0x0), v657(0x1)
    0x6c9: v6c9(0x20) = CONST 
    0x6cb: v6cb(0x0) = CONST 
    0x6cd: v6cd = SHA3 v6cb(0x0), v6c9(0x20)
    0x55ea: v55ea(0x6cf) = CONST 
    0x560a: JUMP v55ea(0x6cf)

    Begin block 0x6cf
    prev=[0x6c1, 0x6cf], succ=[0x6cf, 0x6e3]
    =================================
    0x6cf_0x0: v6cf_0 = PHI v68b, v6db
    0x6cf_0x1: v6cf_1 = PHI v6cd, v6d7
    0x6d1: v6d1 = SLOAD v6cf_1
    0x6d3: MSTORE v6cf_0, v6d1
    0x6d5: v6d5(0x1) = CONST 
    0x6d7: v6d7 = ADD v6d5(0x1), v6cf_1
    0x6d9: v6d9(0x20) = CONST 
    0x6db: v6db = ADD v6d9(0x20), v6cf_0
    0x6de: v6de = GT v6c3, v6db
    0x6df: v6df(0x6cf) = CONST 
    0x6e2: JUMPI v6df(0x6cf), v6de

    Begin block 0x6e3
    prev=[0x6cf], succ=[0xe8d0]
    =================================
    0x6e5: v6e5 = SUB v6db, v6c3
    0x6e6: v6e6(0x1f) = CONST 
    0x6e8: v6e8 = AND v6e6(0x1f), v6e5
    0x6ea: v6ea = ADD v6c3, v6e8
    0x5fea: v5fea(0xe8d0) = CONST 
    0x600a: JUMP v5fea(0xe8d0)

    Begin block 0xe8d0
    prev=[0x6e3], succ=[]
    =================================
    0xe8d7: RETURNPRIVATE v656arg0, v67b, v656arg0

    Begin block 0xe834
    prev=[0x656], succ=[]
    =================================
    0xe83b: RETURNPRIVATE v656arg0, v67b, v656arg0

}

function 0xc53(vc53arg0, vc53arg1) private {
    Begin block 0xc53
    prev=[], succ=[0xcaa, 0xcae]
    =================================
    0xc54: vc54(0x0) = CONST 
    0xc58: vc58 = SLOAD vc54(0x0)
    0xc5a: vc5a(0x100) = CONST 
    0xc5d: vc5d(0x1) = EXP vc5a(0x100), vc54(0x0)
    0xc5f: vc5f = DIV vc58, vc5d(0x1)
    0xc60: vc60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc75: vc75 = AND vc60(0xffffffffffffffffffffffffffffffffffffffff), vc5f
    0xc76: vc76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8b: vc8b = AND vc76(0xffffffffffffffffffffffffffffffffffffffff), vc75
    0xc8c: vc8c = CALLER 
    0xc8d: vc8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca2: vca2 = AND vc8d(0xffffffffffffffffffffffffffffffffffffffff), vc8c
    0xca3: vca3 = EQ vca2, vc8b
    0xca4: vca4 = ISZERO vca3
    0xca5: vca5 = ISZERO vca4
    0xca6: vca6(0xcae) = CONST 
    0xca9: JUMPI vca6(0xcae), vca5

    Begin block 0xcaa
    prev=[0xc53], succ=[]
    =================================
    0xcaa: vcaa(0x0) = CONST 
    0xcad: REVERT vcaa(0x0), vcaa(0x0)

    Begin block 0xcae
    prev=[0xc53], succ=[0xceb, 0xcf4]
    =================================
    0xcaf: vcaf = CALLER 
    0xcb0: vcb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc5: vcc5 = AND vcb0(0xffffffffffffffffffffffffffffffffffffffff), vcaf
    0xcc6: vcc6(0x8fc) = CONST 
    0xccc: vccc = ISZERO vc53arg0
    0xccd: vccd = MUL vccc, vcc6(0x8fc)
    0xccf: vccf(0x40) = CONST 
    0xcd1: vcd1 = MLOAD vccf(0x40)
    0xcd2: vcd2(0x0) = CONST 
    0xcd4: vcd4(0x40) = CONST 
    0xcd6: vcd6 = MLOAD vcd4(0x40)
    0xcd9: vcd9 = SUB vcd1, vcd6
    0xcde: vcde = CALL vccd, vcc5, vc53arg0, vcd6, vcd9, vcd6, vcd2(0x0)
    0xce4: vce4 = ISZERO vcde
    0xce6: vce6 = ISZERO vce4
    0xce7: vce7(0xcf4) = CONST 
    0xcea: JUMPI vce7(0xcf4), vce6

    Begin block 0xceb
    prev=[0xcae], succ=[]
    =================================
    0xceb: vceb = RETURNDATASIZE 
    0xcec: vcec(0x0) = CONST 
    0xcef: RETURNDATACOPY vcec(0x0), vcec(0x0), vceb
    0xcf0: vcf0 = RETURNDATASIZE 
    0xcf1: vcf1(0x0) = CONST 
    0xcf3: REVERT vcf1(0x0), vcf0

    Begin block 0xcf4
    prev=[0xcae], succ=[]
    =================================
    0xcf7: RETURNPRIVATE vc53arg1

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[]
    =================================
    0xe7: STOP 

}

function name()() public {
    Begin block 0xe8
    prev=[], succ=[0xf0, 0xf4]
    =================================
    0xe9: ve9 = CALLVALUE 
    0xeb: veb = ISZERO ve9
    0xec: vec(0xf4) = CONST 
    0xef: JUMPI vec(0xf4), veb

    Begin block 0xf0
    prev=[0xe8], succ=[]
    =================================
    0xf0: vf0(0x0) = CONST 
    0xf3: REVERT vf0(0x0), vf0(0x0)

    Begin block 0xf4
    prev=[0xe8], succ=[0xfd]
    =================================
    0xf6: vf6(0xfd) = CONST 
    0xf9: vf9(0x656) = CONST 
    0xfc: vfc_0, vfc_1 = CALLPRIVATE vf9(0x656), vf6(0xfd)

    Begin block 0xfd
    prev=[0xf4], succ=[0x122]
    =================================
    0xfe: vfe(0x40) = CONST 
    0x100: v100 = MLOAD vfe(0x40)
    0x103: v103(0x20) = CONST 
    0x105: v105 = ADD v103(0x20), v100
    0x108: v108 = SUB v105, v100
    0x10a: MSTORE v100, v108
    0x10e: v10e = MLOAD vfc_0
    0x110: MSTORE v105, v10e
    0x111: v111(0x20) = CONST 
    0x113: v113 = ADD v111(0x20), v105
    0x117: v117 = MLOAD vfc_0
    0x119: v119(0x20) = CONST 
    0x11b: v11b = ADD v119(0x20), vfc_0
    0x120: v120(0x0) = CONST 
    0x2dea: v2dea(0x122) = CONST 
    0x2e0a: JUMP v2dea(0x122)

    Begin block 0x122
    prev=[0xfd, 0x12b], succ=[0x12b, 0x13d]
    =================================
    0x122_0x0: v122_0 = PHI v120(0x0), v136
    0x125: v125 = LT v122_0, v117
    0x126: v126 = ISZERO v125
    0x127: v127(0x13d) = CONST 
    0x12a: JUMPI v127(0x13d), v126

    Begin block 0x12b
    prev=[0x122], succ=[0x122]
    =================================
    0x12b_0x0: v12b_0 = PHI v120(0x0), v136
    0x12d: v12d = ADD v11b, v12b_0
    0x12e: v12e = MLOAD v12d
    0x131: v131 = ADD v113, v12b_0
    0x132: MSTORE v131, v12e
    0x133: v133(0x20) = CONST 
    0x136: v136 = ADD v12b_0, v133(0x20)
    0x139: v139(0x122) = CONST 
    0x13c: JUMP v139(0x122)

    Begin block 0x13d
    prev=[0x122], succ=[0x151, 0x16a]
    =================================
    0x146: v146 = ADD v117, v113
    0x148: v148(0x1f) = CONST 
    0x14a: v14a = AND v148(0x1f), v117
    0x14c: v14c = ISZERO v14a
    0x14d: v14d(0x16a) = CONST 
    0x150: JUMPI v14d(0x16a), v14c

    Begin block 0x151
    prev=[0x13d], succ=[0x16a]
    =================================
    0x153: v153 = SUB v146, v14a
    0x155: v155 = MLOAD v153
    0x156: v156(0x1) = CONST 
    0x159: v159(0x20) = CONST 
    0x15b: v15b = SUB v159(0x20), v14a
    0x15c: v15c(0x100) = CONST 
    0x15f: v15f = EXP v15c(0x100), v15b
    0x160: v160 = SUB v15f, v156(0x1)
    0x161: v161 = NOT v160
    0x162: v162 = AND v161, v155
    0x164: MSTORE v153, v162
    0x165: v165(0x20) = CONST 
    0x167: v167 = ADD v165(0x20), v153
    0x37ea: v37ea(0x16a) = CONST 
    0x380a: JUMP v37ea(0x16a)

    Begin block 0x16a
    prev=[0x13d, 0x151], succ=[]
    =================================
    0x16a_0x1: v16a_1 = PHI v146, v167
    0x170: v170(0x40) = CONST 
    0x172: v172 = MLOAD v170(0x40)
    0x175: v175 = SUB v16a_1, v172
    0x177: RETURN v172, v175

}

