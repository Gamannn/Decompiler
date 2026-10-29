// ---- Gigahorse recovered facts ----
// Contract: b05_contract_121
// Public functions (15):
//   admin()  [0xf851a440]
//   campaignUrl()  [0xfa4f5511]
//   creator()  [0x2d05d3f]
//   currentBalance()  [0xce845d1d]
//   ethWallet()  [0x9094f7a]
//   ethWithdraw()  [0x540c755f]
//   exchange()  [0xd2f7265a]
//   exchangeRate()  [0x3ba0b9a9]
//   fallback()  [0x00000000]
//   startTime()  [0x78e97925]
//   tokenReward()  [0x6e66f6e9]
//   tokenWithdraw(address)  [0xb5558562]
//   totalDistributed()  [0xefca2eed]
//   transferAdminship(address)  [0x5be7cc16]
//   version()  [0x54fd4d50]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, type: string   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
// Access-guarded functions (3):
//   ethWithdraw() guarded by stor0x0_0_19 [owner/access-guarded]
//   tokenWithdraw(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferAdminship(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x18e3a]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xf83a: vf83a(0x18e3a) = CONST 
    0xf85a: JUMPI vf83a(0x18e3a), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1983a]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2d05d3f) = CONST 
    0x3c: v3c = EQ v37(0x2d05d3f), v35
    0x1023a: v1023a(0x1983a) = CONST 
    0x1025a: JUMPI v1023a(0x1983a), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1a23a]
    =================================
    0x42: v42(0x9094f7a) = CONST 
    0x47: v47 = EQ v42(0x9094f7a), v35
    0x10c3a: v10c3a(0x1a23a) = CONST 
    0x10c5a: JUMPI v10c3a(0x1a23a), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1ac3a]
    =================================
    0x4d: v4d(0x3ba0b9a9) = CONST 
    0x52: v52 = EQ v4d(0x3ba0b9a9), v35
    0x1163a: v1163a(0x1ac3a) = CONST 
    0x1165a: JUMPI v1163a(0x1ac3a), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1b63a]
    =================================
    0x58: v58(0x540c755f) = CONST 
    0x5d: v5d = EQ v58(0x540c755f), v35
    0x1203a: v1203a(0x1b63a) = CONST 
    0x1205a: JUMPI v1203a(0x1b63a), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1c03a]
    =================================
    0x63: v63(0x54fd4d50) = CONST 
    0x68: v68 = EQ v63(0x54fd4d50), v35
    0x12a3a: v12a3a(0x1c03a) = CONST 
    0x12a5a: JUMPI v12a3a(0x1c03a), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1ca3a]
    =================================
    0x6e: v6e(0x5be7cc16) = CONST 
    0x73: v73 = EQ v6e(0x5be7cc16), v35
    0x1343a: v1343a(0x1ca3a) = CONST 
    0x1345a: JUMPI v1343a(0x1ca3a), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1d43a]
    =================================
    0x79: v79(0x6e66f6e9) = CONST 
    0x7e: v7e = EQ v79(0x6e66f6e9), v35
    0x13e3a: v13e3a(0x1d43a) = CONST 
    0x13e5a: JUMPI v13e3a(0x1d43a), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1de3a]
    =================================
    0x84: v84(0x78e97925) = CONST 
    0x89: v89 = EQ v84(0x78e97925), v35
    0x1483a: v1483a(0x1de3a) = CONST 
    0x1485a: JUMPI v1483a(0x1de3a), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1e83a]
    =================================
    0x8f: v8f(0xb5558562) = CONST 
    0x94: v94 = EQ v8f(0xb5558562), v35
    0x1523a: v1523a(0x1e83a) = CONST 
    0x1525a: JUMPI v1523a(0x1e83a), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1f23a]
    =================================
    0x9a: v9a(0xce845d1d) = CONST 
    0x9f: v9f = EQ v9a(0xce845d1d), v35
    0x15c3a: v15c3a(0x1f23a) = CONST 
    0x15c5a: JUMPI v15c3a(0x1f23a), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1fc3a]
    =================================
    0xa5: va5(0xd2f7265a) = CONST 
    0xaa: vaa = EQ va5(0xd2f7265a), v35
    0x1663a: v1663a(0x1fc3a) = CONST 
    0x1665a: JUMPI v1663a(0x1fc3a), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2063a]
    =================================
    0xb0: vb0(0xefca2eed) = CONST 
    0xb5: vb5 = EQ vb0(0xefca2eed), v35
    0x1703a: v1703a(0x2063a) = CONST 
    0x1705a: JUMPI v1703a(0x2063a), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2103a]
    =================================
    0xbb: vbb(0xf851a440) = CONST 
    0xc0: vc0 = EQ vbb(0xf851a440), v35
    0x17a3a: v17a3a(0x2103a) = CONST 
    0x17a5a: JUMPI v17a3a(0x2103a), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0x18e3a, 0x21a3a]
    =================================
    0xc6: vc6(0xfa4f5511) = CONST 
    0xcb: vcb = EQ vc6(0xfa4f5511), v35
    0x1843a: v1843a(0x21a3a) = CONST 
    0x1845a: JUMPI v1843a(0x21a3a), vcb

    Begin block 0x18e3a
    prev=[0x0, 0xc5], succ=[]
    =================================
    0x18e5a: v18e5a(0xd0) = CONST 
    0x18e7a: CALLPRIVATE v18e5a(0xd0)

    Begin block 0x21a3a
    prev=[0xc5], succ=[]
    =================================
    0x21a5a: v21a5a(0x38c) = CONST 
    0x21a7a: CALLPRIVATE v21a5a(0x38c)

    Begin block 0x2103a
    prev=[0xba], succ=[]
    =================================
    0x2105a: v2105a(0x337) = CONST 
    0x2107a: CALLPRIVATE v2105a(0x337)

    Begin block 0x2063a
    prev=[0xaf], succ=[]
    =================================
    0x2065a: v2065a(0x30e) = CONST 
    0x2067a: CALLPRIVATE v2065a(0x30e)

    Begin block 0x1fc3a
    prev=[0xa4], succ=[]
    =================================
    0x1fc5a: v1fc5a(0x304) = CONST 
    0x1fc7a: CALLPRIVATE v1fc5a(0x304)

    Begin block 0x1f23a
    prev=[0x99], succ=[]
    =================================
    0x1f25a: v1f25a(0x2db) = CONST 
    0x1f27a: CALLPRIVATE v1f25a(0x2db)

    Begin block 0x1e83a
    prev=[0x8e], succ=[]
    =================================
    0x1e85a: v1e85a(0x2a2) = CONST 
    0x1e87a: CALLPRIVATE v1e85a(0x2a2)

    Begin block 0x1de3a
    prev=[0x83], succ=[]
    =================================
    0x1de5a: v1de5a(0x279) = CONST 
    0x1de7a: CALLPRIVATE v1de5a(0x279)

    Begin block 0x1d43a
    prev=[0x78], succ=[]
    =================================
    0x1d45a: v1d45a(0x224) = CONST 
    0x1d47a: CALLPRIVATE v1d45a(0x224)

    Begin block 0x1ca3a
    prev=[0x6d], succ=[]
    =================================
    0x1ca5a: v1ca5a(0x1eb) = CONST 
    0x1ca7a: CALLPRIVATE v1ca5a(0x1eb)

    Begin block 0x1c03a
    prev=[0x62], succ=[]
    =================================
    0x1c05a: v1c05a(0x1c2) = CONST 
    0x1c07a: CALLPRIVATE v1c05a(0x1c2)

    Begin block 0x1b63a
    prev=[0x57], succ=[]
    =================================
    0x1b65a: v1b65a(0x1ad) = CONST 
    0x1b67a: CALLPRIVATE v1b65a(0x1ad)

    Begin block 0x1ac3a
    prev=[0x4c], succ=[]
    =================================
    0x1ac5a: v1ac5a(0x184) = CONST 
    0x1ac7a: CALLPRIVATE v1ac5a(0x184)

    Begin block 0x1a23a
    prev=[0x41], succ=[]
    =================================
    0x1a25a: v1a25a(0x12f) = CONST 
    0x1a27a: CALLPRIVATE v1a25a(0x12f)

    Begin block 0x1983a
    prev=[0xd], succ=[]
    =================================
    0x1985a: v1985a(0xda) = CONST 
    0x1987a: CALLPRIVATE v1985a(0xda)

}

function ethWallet()() public {
    Begin block 0x12f
    prev=[], succ=[0x136, 0x13a]
    =================================
    0x130: v130 = CALLVALUE 
    0x131: v131 = ISZERO v130
    0x132: v132(0x13a) = CONST 
    0x135: JUMPI v132(0x13a), v131

    Begin block 0x136
    prev=[0x12f], succ=[]
    =================================
    0x136: v136(0x0) = CONST 
    0x139: REVERT v136(0x0), v136(0x0)

    Begin block 0x13a
    prev=[0x12f], succ=[0x7aa]
    =================================
    0x13b: v13b(0x142) = CONST 
    0x13e: v13e(0x7aa) = CONST 
    0x141: JUMP v13e(0x7aa)

    Begin block 0x7aa
    prev=[0x13a], succ=[0x142]
    =================================
    0x7ab: v7ab(0x6) = CONST 
    0x7ad: v7ad(0x0) = CONST 
    0x7b0: v7b0 = SLOAD v7ab(0x6)
    0x7b2: v7b2(0x100) = CONST 
    0x7b5: v7b5(0x1) = EXP v7b2(0x100), v7ad(0x0)
    0x7b7: v7b7 = DIV v7b0, v7b5(0x1)
    0x7b8: v7b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cd: v7cd = AND v7b8(0xffffffffffffffffffffffffffffffffffffffff), v7b7
    0x7cf: JUMP v13b(0x142)

    Begin block 0x142
    prev=[0x7aa], succ=[]
    =================================
    0x143: v143(0x40) = CONST 
    0x145: v145 = MLOAD v143(0x40)
    0x148: v148(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d: v15d = AND v148(0xffffffffffffffffffffffffffffffffffffffff), v7cd
    0x15e: v15e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173: v173 = AND v15e(0xffffffffffffffffffffffffffffffffffffffff), v15d
    0x175: MSTORE v145, v173
    0x176: v176(0x20) = CONST 
    0x178: v178 = ADD v176(0x20), v145
    0x17c: v17c(0x40) = CONST 
    0x17e: v17e = MLOAD v17c(0x40)
    0x181: v181 = SUB v178, v17e
    0x183: RETURN v17e, v181

}

function exchangeRate()() public {
    Begin block 0x184
    prev=[], succ=[0x18b, 0x18f]
    =================================
    0x185: v185 = CALLVALUE 
    0x186: v186 = ISZERO v185
    0x187: v187(0x18f) = CONST 
    0x18a: JUMPI v187(0x18f), v186

    Begin block 0x18b
    prev=[0x184], succ=[]
    =================================
    0x18b: v18b(0x0) = CONST 
    0x18e: REVERT v18b(0x0), v18b(0x0)

    Begin block 0x18f
    prev=[0x184], succ=[0x7d0]
    =================================
    0x190: v190(0x197) = CONST 
    0x193: v193(0x7d0) = CONST 
    0x196: JUMP v193(0x7d0)

    Begin block 0x7d0
    prev=[0x18f], succ=[0x197]
    =================================
    0x7d1: v7d1(0x8) = CONST 
    0x7d3: v7d3 = SLOAD v7d1(0x8)
    0x7d5: JUMP v190(0x197)

    Begin block 0x197
    prev=[0x7d0], succ=[]
    =================================
    0x198: v198(0x40) = CONST 
    0x19a: v19a = MLOAD v198(0x40)
    0x19e: MSTORE v19a, v7d3
    0x19f: v19f(0x20) = CONST 
    0x1a1: v1a1 = ADD v19f(0x20), v19a
    0x1a5: v1a5(0x40) = CONST 
    0x1a7: v1a7 = MLOAD v1a5(0x40)
    0x1aa: v1aa = SUB v1a1, v1a7
    0x1ac: RETURN v1a7, v1aa

}

function ethWithdraw()() public {
    Begin block 0x1ad
    prev=[], succ=[0x1b4, 0x1b8]
    =================================
    0x1ae: v1ae = CALLVALUE 
    0x1af: v1af = ISZERO v1ae
    0x1b0: v1b0(0x1b8) = CONST 
    0x1b3: JUMPI v1b0(0x1b8), v1af

    Begin block 0x1b4
    prev=[0x1ad], succ=[]
    =================================
    0x1b4: v1b4(0x0) = CONST 
    0x1b7: REVERT v1b4(0x0), v1b4(0x0)

    Begin block 0x1b8
    prev=[0x1ad], succ=[0x7d6]
    =================================
    0x1b9: v1b9(0x1c0) = CONST 
    0x1bc: v1bc(0x7d6) = CONST 
    0x1bf: JUMP v1bc(0x7d6)

    Begin block 0x7d6
    prev=[0x1b8], succ=[0x82f, 0x833]
    =================================
    0x7d7: v7d7(0x0) = CONST 
    0x7da: v7da(0x0) = CONST 
    0x7dd: v7dd = SLOAD v7d7(0x0)
    0x7df: v7df(0x100) = CONST 
    0x7e2: v7e2(0x1) = EXP v7df(0x100), v7da(0x0)
    0x7e4: v7e4 = DIV v7dd, v7e2(0x1)
    0x7e5: v7e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fa: v7fa = AND v7e5(0xffffffffffffffffffffffffffffffffffffffff), v7e4
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x810: v810 = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v7fa
    0x811: v811 = CALLER 
    0x812: v812(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x827: v827 = AND v812(0xffffffffffffffffffffffffffffffffffffffff), v811
    0x828: v828 = EQ v827, v810
    0x829: v829 = ISZERO v828
    0x82a: v82a = ISZERO v829
    0x82b: v82b(0x833) = CONST 
    0x82e: JUMPI v82b(0x833), v82a

    Begin block 0x82f
    prev=[0x7d6], succ=[]
    =================================
    0x82f: v82f(0x0) = CONST 
    0x832: REVERT v82f(0x0), v82f(0x0)

    Begin block 0x833
    prev=[0x7d6], succ=[0x855, 0x859]
    =================================
    0x834: v834(0x0) = CONST 
    0x836: v836 = ADDRESS 
    0x837: v837(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84c: v84c = AND v837(0xffffffffffffffffffffffffffffffffffffffff), v836
    0x84d: v84d = BALANCE v84c
    0x84e: v84e = GT v84d, v834(0x0)
    0x84f: v84f = ISZERO v84e
    0x850: v850 = ISZERO v84f
    0x851: v851(0x859) = CONST 
    0x854: JUMPI v851(0x859), v850

    Begin block 0x855
    prev=[0x833], succ=[]
    =================================
    0x855: v855(0x0) = CONST 
    0x858: REVERT v855(0x0), v855(0x0)

    Begin block 0x859
    prev=[0x833], succ=[0x8d9, 0x8dd]
    =================================
    0x85a: v85a = ADDRESS 
    0x85b: v85b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x870: v870 = AND v85b(0xffffffffffffffffffffffffffffffffffffffff), v85a
    0x871: v871 = BALANCE v870
    0x874: v874(0x0) = CONST 
    0x876: v876(0x3) = CONST 
    0x87a: SSTORE v876(0x3), v874(0x0)
    0x87c: v87c(0x6) = CONST 
    0x87e: v87e(0x0) = CONST 
    0x881: v881 = SLOAD v87c(0x6)
    0x883: v883(0x100) = CONST 
    0x886: v886(0x1) = EXP v883(0x100), v87e(0x0)
    0x888: v888 = DIV v881, v886(0x1)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x89e: v89e = AND v889(0xffffffffffffffffffffffffffffffffffffffff), v888
    0x89f: v89f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b4: v8b4 = AND v89f(0xffffffffffffffffffffffffffffffffffffffff), v89e
    0x8b5: v8b5(0x8fc) = CONST 
    0x8bb: v8bb = ISZERO v871
    0x8bc: v8bc = MUL v8bb, v8b5(0x8fc)
    0x8be: v8be(0x40) = CONST 
    0x8c0: v8c0 = MLOAD v8be(0x40)
    0x8c1: v8c1(0x0) = CONST 
    0x8c3: v8c3(0x40) = CONST 
    0x8c5: v8c5 = MLOAD v8c3(0x40)
    0x8c8: v8c8 = SUB v8c0, v8c5
    0x8cd: v8cd = CALL v8bc, v8b4, v871, v8c5, v8c8, v8c5, v8c1(0x0)
    0x8d3: v8d3 = ISZERO v8cd
    0x8d4: v8d4 = ISZERO v8d3
    0x8d5: v8d5(0x8dd) = CONST 
    0x8d8: JUMPI v8d5(0x8dd), v8d4

    Begin block 0x8d9
    prev=[0x859], succ=[]
    =================================
    0x8d9: v8d9(0x0) = CONST 
    0x8dc: REVERT v8d9(0x0), v8d9(0x0)

    Begin block 0x8dd
    prev=[0x859], succ=[0x1c0]
    =================================
    0x8de: v8de(0x9735b0cb909f3d21d5c16bbcccd272d85fa11446f6d679f6ecb170d2dabfecfc) = CONST 
    0x8ff: v8ff(0x6) = CONST 
    0x901: v901(0x0) = CONST 
    0x904: v904 = SLOAD v8ff(0x6)
    0x906: v906(0x100) = CONST 
    0x909: v909(0x1) = EXP v906(0x100), v901(0x0)
    0x90b: v90b = DIV v904, v909(0x1)
    0x90c: v90c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x921: v921 = AND v90c(0xffffffffffffffffffffffffffffffffffffffff), v90b
    0x923: v923(0x40) = CONST 
    0x925: v925 = MLOAD v923(0x40)
    0x928: v928(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93d: v93d = AND v928(0xffffffffffffffffffffffffffffffffffffffff), v921
    0x93e: v93e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x953: v953 = AND v93e(0xffffffffffffffffffffffffffffffffffffffff), v93d
    0x955: MSTORE v925, v953
    0x956: v956(0x20) = CONST 
    0x958: v958 = ADD v956(0x20), v925
    0x95b: MSTORE v958, v871
    0x95c: v95c(0x20) = CONST 
    0x95e: v95e = ADD v95c(0x20), v958
    0x963: v963(0x40) = CONST 
    0x965: v965 = MLOAD v963(0x40)
    0x968: v968 = SUB v95e, v965
    0x96a: LOG1 v965, v968, v8de(0x9735b0cb909f3d21d5c16bbcccd272d85fa11446f6d679f6ecb170d2dabfecfc)
    0x96c: JUMP v1b9(0x1c0)

    Begin block 0x1c0
    prev=[0x8dd], succ=[]
    =================================
    0x1c1: STOP 

}

function version()() public {
    Begin block 0x1c2
    prev=[], succ=[0x1c9, 0x1cd]
    =================================
    0x1c3: v1c3 = CALLVALUE 
    0x1c4: v1c4 = ISZERO v1c3
    0x1c5: v1c5(0x1cd) = CONST 
    0x1c8: JUMPI v1c5(0x1cd), v1c4

    Begin block 0x1c9
    prev=[0x1c2], succ=[]
    =================================
    0x1c9: v1c9(0x0) = CONST 
    0x1cc: REVERT v1c9(0x0), v1c9(0x0)

    Begin block 0x1cd
    prev=[0x1c2], succ=[0x96d]
    =================================
    0x1ce: v1ce(0x1d5) = CONST 
    0x1d1: v1d1(0x96d) = CONST 
    0x1d4: JUMP v1d1(0x96d)

    Begin block 0x96d
    prev=[0x1cd], succ=[0x1d5]
    =================================
    0x96e: v96e(0x1) = CONST 
    0x971: JUMP v1ce(0x1d5)

    Begin block 0x1d5
    prev=[0x96d], succ=[]
    =================================
    0x1d6: v1d6(0x40) = CONST 
    0x1d8: v1d8 = MLOAD v1d6(0x40)
    0x1dc: MSTORE v1d8, v96e(0x1)
    0x1dd: v1dd(0x20) = CONST 
    0x1df: v1df = ADD v1dd(0x20), v1d8
    0x1e3: v1e3(0x40) = CONST 
    0x1e5: v1e5 = MLOAD v1e3(0x40)
    0x1e8: v1e8 = SUB v1df, v1e5
    0x1ea: RETURN v1e5, v1e8

}

function transferAdminship(address)() public {
    Begin block 0x1eb
    prev=[], succ=[0x1f2, 0x1f6]
    =================================
    0x1ec: v1ec = CALLVALUE 
    0x1ed: v1ed = ISZERO v1ec
    0x1ee: v1ee(0x1f6) = CONST 
    0x1f1: JUMPI v1ee(0x1f6), v1ed

    Begin block 0x1f2
    prev=[0x1eb], succ=[]
    =================================
    0x1f2: v1f2(0x0) = CONST 
    0x1f5: REVERT v1f2(0x0), v1f2(0x0)

    Begin block 0x1f6
    prev=[0x1eb], succ=[0x972]
    =================================
    0x1f7: v1f7(0x222) = CONST 
    0x1fa: v1fa(0x4) = CONST 
    0x1fe: v1fe = CALLDATALOAD v1fa(0x4)
    0x1ff: v1ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x214: v214 = AND v1ff(0xffffffffffffffffffffffffffffffffffffffff), v1fe
    0x216: v216(0x20) = CONST 
    0x218: v218(0x24) = ADD v216(0x20), v1fa(0x4)
    0x21e: v21e(0x972) = CONST 
    0x221: JUMP v21e(0x972)

    Begin block 0x972
    prev=[0x1f6], succ=[0x9c9, 0x9cd]
    =================================
    0x973: v973(0x0) = CONST 
    0x977: v977 = SLOAD v973(0x0)
    0x979: v979(0x100) = CONST 
    0x97c: v97c(0x1) = EXP v979(0x100), v973(0x0)
    0x97e: v97e = DIV v977, v97c(0x1)
    0x97f: v97f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x994: v994 = AND v97f(0xffffffffffffffffffffffffffffffffffffffff), v97e
    0x995: v995(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9aa: v9aa = AND v995(0xffffffffffffffffffffffffffffffffffffffff), v994
    0x9ab: v9ab = CALLER 
    0x9ac: v9ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c1: v9c1 = AND v9ac(0xffffffffffffffffffffffffffffffffffffffff), v9ab
    0x9c2: v9c2 = EQ v9c1, v9aa
    0x9c3: v9c3 = ISZERO v9c2
    0x9c4: v9c4 = ISZERO v9c3
    0x9c5: v9c5(0x9cd) = CONST 
    0x9c8: JUMPI v9c5(0x9cd), v9c4

    Begin block 0x9c9
    prev=[0x972], succ=[]
    =================================
    0x9c9: v9c9(0x0) = CONST 
    0x9cc: REVERT v9c9(0x0), v9c9(0x0)

    Begin block 0x9cd
    prev=[0x972], succ=[0xa05, 0xa09]
    =================================
    0x9ce: v9ce(0x0) = CONST 
    0x9d0: v9d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e5: v9e5(0x0) = AND v9d0(0xffffffffffffffffffffffffffffffffffffffff), v9ce(0x0)
    0x9e7: v9e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fc: v9fc = AND v9e7(0xffffffffffffffffffffffffffffffffffffffff), v214
    0x9fd: v9fd = EQ v9fc, v9e5(0x0)
    0x9fe: v9fe = ISZERO v9fd
    0x9ff: v9ff = ISZERO v9fe
    0xa00: va00 = ISZERO v9ff
    0xa01: va01(0xa09) = CONST 
    0xa04: JUMPI va01(0xa09), va00

    Begin block 0xa05
    prev=[0x9cd], succ=[]
    =================================
    0xa05: va05(0x0) = CONST 
    0xa08: REVERT va05(0x0), va05(0x0)

    Begin block 0xa09
    prev=[0x9cd], succ=[0x222]
    =================================
    0xa0b: va0b(0x0) = CONST 
    0xa0e: va0e(0x100) = CONST 
    0xa11: va11(0x1) = EXP va0e(0x100), va0b(0x0)
    0xa13: va13 = SLOAD va0b(0x0)
    0xa15: va15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa2a: va2a(0xffffffffffffffffffffffffffffffffffffffff) = MUL va15(0xffffffffffffffffffffffffffffffffffffffff), va11(0x1)
    0xa2b: va2b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va2a(0xffffffffffffffffffffffffffffffffffffffff)
    0xa2c: va2c = AND va2b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va13
    0xa2f: va2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa44: va44 = AND va2f(0xffffffffffffffffffffffffffffffffffffffff), v214
    0xa45: va45 = MUL va44, va11(0x1)
    0xa46: va46 = OR va45, va2c
    0xa48: SSTORE va0b(0x0), va46
    0xa4a: va4a(0x4f2723059e5730f1d4ffa943789d401722067ca1121b828944c6965dbd303e08) = CONST 
    0xa6b: va6b(0x0) = CONST 
    0xa6f: va6f = SLOAD va6b(0x0)
    0xa71: va71(0x100) = CONST 
    0xa74: va74(0x1) = EXP va71(0x100), va6b(0x0)
    0xa76: va76 = DIV va6f, va74(0x1)
    0xa77: va77(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8c: va8c = AND va77(0xffffffffffffffffffffffffffffffffffffffff), va76
    0xa8d: va8d(0x40) = CONST 
    0xa8f: va8f = MLOAD va8d(0x40)
    0xa92: va92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa7: vaa7 = AND va92(0xffffffffffffffffffffffffffffffffffffffff), va8c
    0xaa8: vaa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabd: vabd = AND vaa8(0xffffffffffffffffffffffffffffffffffffffff), vaa7
    0xabf: MSTORE va8f, vabd
    0xac0: vac0(0x20) = CONST 
    0xac2: vac2 = ADD vac0(0x20), va8f
    0xac6: vac6(0x40) = CONST 
    0xac8: vac8 = MLOAD vac6(0x40)
    0xacb: vacb = SUB vac2, vac8
    0xacd: LOG1 vac8, vacb, va4a(0x4f2723059e5730f1d4ffa943789d401722067ca1121b828944c6965dbd303e08)
    0xacf: JUMP v1f7(0x222)

    Begin block 0x222
    prev=[0xa09], succ=[]
    =================================
    0x223: STOP 

}

function tokenReward()() public {
    Begin block 0x224
    prev=[], succ=[0x22b, 0x22f]
    =================================
    0x225: v225 = CALLVALUE 
    0x226: v226 = ISZERO v225
    0x227: v227(0x22f) = CONST 
    0x22a: JUMPI v227(0x22f), v226

    Begin block 0x22b
    prev=[0x224], succ=[]
    =================================
    0x22b: v22b(0x0) = CONST 
    0x22e: REVERT v22b(0x0), v22b(0x0)

    Begin block 0x22f
    prev=[0x224], succ=[0xad0]
    =================================
    0x230: v230(0x237) = CONST 
    0x233: v233(0xad0) = CONST 
    0x236: JUMP v233(0xad0)

    Begin block 0xad0
    prev=[0x22f], succ=[0x237]
    =================================
    0xad1: vad1(0x4) = CONST 
    0xad3: vad3(0x0) = CONST 
    0xad6: vad6 = SLOAD vad1(0x4)
    0xad8: vad8(0x100) = CONST 
    0xadb: vadb(0x1) = EXP vad8(0x100), vad3(0x0)
    0xadd: vadd = DIV vad6, vadb(0x1)
    0xade: vade(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf3: vaf3 = AND vade(0xffffffffffffffffffffffffffffffffffffffff), vadd
    0xaf5: JUMP v230(0x237)

    Begin block 0x237
    prev=[0xad0], succ=[]
    =================================
    0x238: v238(0x40) = CONST 
    0x23a: v23a = MLOAD v238(0x40)
    0x23d: v23d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x252: v252 = AND v23d(0xffffffffffffffffffffffffffffffffffffffff), vaf3
    0x253: v253(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x268: v268 = AND v253(0xffffffffffffffffffffffffffffffffffffffff), v252
    0x26a: MSTORE v23a, v268
    0x26b: v26b(0x20) = CONST 
    0x26d: v26d = ADD v26b(0x20), v23a
    0x271: v271(0x40) = CONST 
    0x273: v273 = MLOAD v271(0x40)
    0x276: v276 = SUB v26d, v273
    0x278: RETURN v273, v276

}

function startTime()() public {
    Begin block 0x279
    prev=[], succ=[0x280, 0x284]
    =================================
    0x27a: v27a = CALLVALUE 
    0x27b: v27b = ISZERO v27a
    0x27c: v27c(0x284) = CONST 
    0x27f: JUMPI v27c(0x284), v27b

    Begin block 0x280
    prev=[0x279], succ=[]
    =================================
    0x280: v280(0x0) = CONST 
    0x283: REVERT v280(0x0), v280(0x0)

    Begin block 0x284
    prev=[0x279], succ=[0xaf6]
    =================================
    0x285: v285(0x28c) = CONST 
    0x288: v288(0xaf6) = CONST 
    0x28b: JUMP v288(0xaf6)

    Begin block 0xaf6
    prev=[0x284], succ=[0x28c]
    =================================
    0xaf7: vaf7(0x1) = CONST 
    0xaf9: vaf9 = SLOAD vaf7(0x1)
    0xafb: JUMP v285(0x28c)

    Begin block 0x28c
    prev=[0xaf6], succ=[]
    =================================
    0x28d: v28d(0x40) = CONST 
    0x28f: v28f = MLOAD v28d(0x40)
    0x293: MSTORE v28f, vaf9
    0x294: v294(0x20) = CONST 
    0x296: v296 = ADD v294(0x20), v28f
    0x29a: v29a(0x40) = CONST 
    0x29c: v29c = MLOAD v29a(0x40)
    0x29f: v29f = SUB v296, v29c
    0x2a1: RETURN v29c, v29f

}

function tokenWithdraw(address)() public {
    Begin block 0x2a2
    prev=[], succ=[0x2a9, 0x2ad]
    =================================
    0x2a3: v2a3 = CALLVALUE 
    0x2a4: v2a4 = ISZERO v2a3
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x2a2], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x2a2], succ=[0xafc]
    =================================
    0x2ae: v2ae(0x2d9) = CONST 
    0x2b1: v2b1(0x4) = CONST 
    0x2b5: v2b5 = CALLDATALOAD v2b1(0x4)
    0x2b6: v2b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2cb: v2cb = AND v2b6(0xffffffffffffffffffffffffffffffffffffffff), v2b5
    0x2cd: v2cd(0x20) = CONST 
    0x2cf: v2cf(0x24) = ADD v2cd(0x20), v2b1(0x4)
    0x2d5: v2d5(0xafc) = CONST 
    0x2d8: JUMP v2d5(0xafc)

    Begin block 0xafc
    prev=[0x2ad], succ=[0xb55, 0xb59]
    =================================
    0xafd: vafd(0x0) = CONST 
    0xb00: vb00(0x0) = CONST 
    0xb03: vb03 = SLOAD vafd(0x0)
    0xb05: vb05(0x100) = CONST 
    0xb08: vb08(0x1) = EXP vb05(0x100), vb00(0x0)
    0xb0a: vb0a = DIV vb03, vb08(0x1)
    0xb0b: vb0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb20: vb20 = AND vb0b(0xffffffffffffffffffffffffffffffffffffffff), vb0a
    0xb21: vb21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb36: vb36 = AND vb21(0xffffffffffffffffffffffffffffffffffffffff), vb20
    0xb37: vb37 = CALLER 
    0xb38: vb38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4d: vb4d = AND vb38(0xffffffffffffffffffffffffffffffffffffffff), vb37
    0xb4e: vb4e = EQ vb4d, vb36
    0xb4f: vb4f = ISZERO vb4e
    0xb50: vb50 = ISZERO vb4f
    0xb51: vb51(0xb59) = CONST 
    0xb54: JUMPI vb51(0xb59), vb50

    Begin block 0xb55
    prev=[0xafc], succ=[]
    =================================
    0xb55: vb55(0x0) = CONST 
    0xb58: REVERT vb55(0x0), vb55(0x0)

    Begin block 0xb59
    prev=[0xafc], succ=[0xb7b, 0xb7f]
    =================================
    0xb5a: vb5a(0x0) = CONST 
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0xb73: vb73 = EQ vb72, vb5a(0x0)
    0xb74: vb74 = ISZERO vb73
    0xb75: vb75 = ISZERO vb74
    0xb76: vb76 = ISZERO vb75
    0xb77: vb77(0xb7f) = CONST 
    0xb7a: JUMPI vb77(0xb7f), vb76

    Begin block 0xb7b
    prev=[0xb59], succ=[]
    =================================
    0xb7b: vb7b(0x0) = CONST 
    0xb7e: REVERT vb7b(0x0), vb7b(0x0)

    Begin block 0xb7f
    prev=[0xb59], succ=[0xc42, 0xc46]
    =================================
    0xb80: vb80(0x0) = CONST 
    0xb82: vb82(0x4) = CONST 
    0xb84: vb84(0x0) = CONST 
    0xb87: vb87 = SLOAD vb82(0x4)
    0xb89: vb89(0x100) = CONST 
    0xb8c: vb8c(0x1) = EXP vb89(0x100), vb84(0x0)
    0xb8e: vb8e = DIV vb87, vb8c(0x1)
    0xb8f: vb8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba4: vba4 = AND vb8f(0xffffffffffffffffffffffffffffffffffffffff), vb8e
    0xba5: vba5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbba: vbba = AND vba5(0xffffffffffffffffffffffffffffffffffffffff), vba4
    0xbbb: vbbb(0x70a08231) = CONST 
    0xbc0: vbc0 = ADDRESS 
    0xbc1: vbc1(0x0) = CONST 
    0xbc3: vbc3(0x40) = CONST 
    0xbc5: vbc5 = MLOAD vbc3(0x40)
    0xbc6: vbc6(0x20) = CONST 
    0xbc8: vbc8 = ADD vbc6(0x20), vbc5
    0xbc9: MSTORE vbc8, vbc1(0x0)
    0xbca: vbca(0x40) = CONST 
    0xbcc: vbcc = MLOAD vbca(0x40)
    0xbce: vbce(0xffffffff) = CONST 
    0xbd3: vbd3(0x70a08231) = AND vbce(0xffffffff), vbbb(0x70a08231)
    0xbd4: vbd4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xbf2: vbf2(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vbd4(0x100000000000000000000000000000000000000000000000000000000), vbd3(0x70a08231)
    0xbf4: MSTORE vbcc, vbf2(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xbf5: vbf5(0x4) = CONST 
    0xbf7: vbf7 = ADD vbf5(0x4), vbcc
    0xbfa: vbfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0f: vc0f = AND vbfa(0xffffffffffffffffffffffffffffffffffffffff), vbc0
    0xc10: vc10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc25: vc25 = AND vc10(0xffffffffffffffffffffffffffffffffffffffff), vc0f
    0xc27: MSTORE vbf7, vc25
    0xc28: vc28(0x20) = CONST 
    0xc2a: vc2a = ADD vc28(0x20), vbf7
    0xc2e: vc2e(0x20) = CONST 
    0xc30: vc30(0x40) = CONST 
    0xc32: vc32 = MLOAD vc30(0x40)
    0xc35: vc35 = SUB vc2a, vc32
    0xc37: vc37(0x0) = CONST 
    0xc3b: vc3b = EXTCODESIZE vbba
    0xc3c: vc3c = ISZERO vc3b
    0xc3d: vc3d = ISZERO vc3c
    0xc3e: vc3e(0xc46) = CONST 
    0xc41: JUMPI vc3e(0xc46), vc3d

    Begin block 0xc42
    prev=[0xb7f], succ=[]
    =================================
    0xc42: vc42(0x0) = CONST 
    0xc45: REVERT vc42(0x0), vc42(0x0)

    Begin block 0xc46
    prev=[0xb7f], succ=[0xc53, 0xc57]
    =================================
    0xc47: vc47(0x2c6) = CONST 
    0xc4a: vc4a = GAS 
    0xc4b: vc4b = SUB vc4a, vc47(0x2c6)
    0xc4c: vc4c = CALL vc4b, vbba, vc37(0x0), vc32, vc35, vc32, vc2e(0x20)
    0xc4d: vc4d = ISZERO vc4c
    0xc4e: vc4e = ISZERO vc4d
    0xc4f: vc4f(0xc57) = CONST 
    0xc52: JUMPI vc4f(0xc57), vc4e

    Begin block 0xc53
    prev=[0xc46], succ=[]
    =================================
    0xc53: vc53(0x0) = CONST 
    0xc56: REVERT vc53(0x0), vc53(0x0)

    Begin block 0xc57
    prev=[0xc46], succ=[0xc69, 0xc6d]
    =================================
    0xc5b: vc5b(0x40) = CONST 
    0xc5d: vc5d = MLOAD vc5b(0x40)
    0xc5f: vc5f = MLOAD vc5d
    0xc62: vc62 = GT vc5f, vb80(0x0)
    0xc63: vc63 = ISZERO vc62
    0xc64: vc64 = ISZERO vc63
    0xc65: vc65(0xc6d) = CONST 
    0xc68: JUMPI vc65(0xc6d), vc64

    Begin block 0xc69
    prev=[0xc57], succ=[]
    =================================
    0xc69: vc69(0x0) = CONST 
    0xc6c: REVERT vc69(0x0), vc69(0x0)

    Begin block 0xc6d
    prev=[0xc57], succ=[0xd2e, 0xd32]
    =================================
    0xc6e: vc6e(0x4) = CONST 
    0xc70: vc70(0x0) = CONST 
    0xc73: vc73 = SLOAD vc6e(0x4)
    0xc75: vc75(0x100) = CONST 
    0xc78: vc78(0x1) = EXP vc75(0x100), vc70(0x0)
    0xc7a: vc7a = DIV vc73, vc78(0x1)
    0xc7b: vc7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc90: vc90 = AND vc7b(0xffffffffffffffffffffffffffffffffffffffff), vc7a
    0xc91: vc91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca6: vca6 = AND vc91(0xffffffffffffffffffffffffffffffffffffffff), vc90
    0xca7: vca7(0x70a08231) = CONST 
    0xcac: vcac = ADDRESS 
    0xcad: vcad(0x0) = CONST 
    0xcaf: vcaf(0x40) = CONST 
    0xcb1: vcb1 = MLOAD vcaf(0x40)
    0xcb2: vcb2(0x20) = CONST 
    0xcb4: vcb4 = ADD vcb2(0x20), vcb1
    0xcb5: MSTORE vcb4, vcad(0x0)
    0xcb6: vcb6(0x40) = CONST 
    0xcb8: vcb8 = MLOAD vcb6(0x40)
    0xcba: vcba(0xffffffff) = CONST 
    0xcbf: vcbf(0x70a08231) = AND vcba(0xffffffff), vca7(0x70a08231)
    0xcc0: vcc0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xcde: vcde(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vcc0(0x100000000000000000000000000000000000000000000000000000000), vcbf(0x70a08231)
    0xce0: MSTORE vcb8, vcde(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xce1: vce1(0x4) = CONST 
    0xce3: vce3 = ADD vce1(0x4), vcb8
    0xce6: vce6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfb: vcfb = AND vce6(0xffffffffffffffffffffffffffffffffffffffff), vcac
    0xcfc: vcfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd11: vd11 = AND vcfc(0xffffffffffffffffffffffffffffffffffffffff), vcfb
    0xd13: MSTORE vce3, vd11
    0xd14: vd14(0x20) = CONST 
    0xd16: vd16 = ADD vd14(0x20), vce3
    0xd1a: vd1a(0x20) = CONST 
    0xd1c: vd1c(0x40) = CONST 
    0xd1e: vd1e = MLOAD vd1c(0x40)
    0xd21: vd21 = SUB vd16, vd1e
    0xd23: vd23(0x0) = CONST 
    0xd27: vd27 = EXTCODESIZE vca6
    0xd28: vd28 = ISZERO vd27
    0xd29: vd29 = ISZERO vd28
    0xd2a: vd2a(0xd32) = CONST 
    0xd2d: JUMPI vd2a(0xd32), vd29

    Begin block 0xd2e
    prev=[0xc6d], succ=[]
    =================================
    0xd2e: vd2e(0x0) = CONST 
    0xd31: REVERT vd2e(0x0), vd2e(0x0)

    Begin block 0xd32
    prev=[0xc6d], succ=[0xd3f, 0xd43]
    =================================
    0xd33: vd33(0x2c6) = CONST 
    0xd36: vd36 = GAS 
    0xd37: vd37 = SUB vd36, vd33(0x2c6)
    0xd38: vd38 = CALL vd37, vca6, vd23(0x0), vd1e, vd21, vd1e, vd1a(0x20)
    0xd39: vd39 = ISZERO vd38
    0xd3a: vd3a = ISZERO vd39
    0xd3b: vd3b(0xd43) = CONST 
    0xd3e: JUMPI vd3b(0xd43), vd3a

    Begin block 0xd3f
    prev=[0xd32], succ=[]
    =================================
    0xd3f: vd3f(0x0) = CONST 
    0xd42: REVERT vd3f(0x0), vd3f(0x0)

    Begin block 0xd43
    prev=[0xd32], succ=[0xe0f, 0xe13]
    =================================
    0xd47: vd47(0x40) = CONST 
    0xd49: vd49 = MLOAD vd47(0x40)
    0xd4b: vd4b = MLOAD vd49
    0xd50: vd50(0x4) = CONST 
    0xd52: vd52(0x0) = CONST 
    0xd55: vd55 = SLOAD vd50(0x4)
    0xd57: vd57(0x100) = CONST 
    0xd5a: vd5a(0x1) = EXP vd57(0x100), vd52(0x0)
    0xd5c: vd5c = DIV vd55, vd5a(0x1)
    0xd5d: vd5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd72: vd72 = AND vd5d(0xffffffffffffffffffffffffffffffffffffffff), vd5c
    0xd73: vd73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd88: vd88 = AND vd73(0xffffffffffffffffffffffffffffffffffffffff), vd72
    0xd89: vd89(0xa9059cbb) = CONST 
    0xd90: vd90(0x40) = CONST 
    0xd92: vd92 = MLOAD vd90(0x40)
    0xd94: vd94(0xffffffff) = CONST 
    0xd99: vd99(0xa9059cbb) = AND vd94(0xffffffff), vd89(0xa9059cbb)
    0xd9a: vd9a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xdb8: vdb8(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vd9a(0x100000000000000000000000000000000000000000000000000000000), vd99(0xa9059cbb)
    0xdba: MSTORE vd92, vdb8(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xdbb: vdbb(0x4) = CONST 
    0xdbd: vdbd = ADD vdbb(0x4), vd92
    0xdc0: vdc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd5: vdd5 = AND vdc0(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0xdd6: vdd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdeb: vdeb = AND vdd6(0xffffffffffffffffffffffffffffffffffffffff), vdd5
    0xded: MSTORE vdbd, vdeb
    0xdee: vdee(0x20) = CONST 
    0xdf0: vdf0 = ADD vdee(0x20), vdbd
    0xdf3: MSTORE vdf0, vd4b
    0xdf4: vdf4(0x20) = CONST 
    0xdf6: vdf6 = ADD vdf4(0x20), vdf0
    0xdfb: vdfb(0x0) = CONST 
    0xdfd: vdfd(0x40) = CONST 
    0xdff: vdff = MLOAD vdfd(0x40)
    0xe02: ve02 = SUB vdf6, vdff
    0xe04: ve04(0x0) = CONST 
    0xe08: ve08 = EXTCODESIZE vd88
    0xe09: ve09 = ISZERO ve08
    0xe0a: ve0a = ISZERO ve09
    0xe0b: ve0b(0xe13) = CONST 
    0xe0e: JUMPI ve0b(0xe13), ve0a

    Begin block 0xe0f
    prev=[0xd43], succ=[]
    =================================
    0xe0f: ve0f(0x0) = CONST 
    0xe12: REVERT ve0f(0x0), ve0f(0x0)

    Begin block 0xe13
    prev=[0xd43], succ=[0xe20, 0xe24]
    =================================
    0xe14: ve14(0x2c6) = CONST 
    0xe17: ve17 = GAS 
    0xe18: ve18 = SUB ve17, ve14(0x2c6)
    0xe19: ve19 = CALL ve18, vd88, ve04(0x0), vdff, ve02, vdff, vdfb(0x0)
    0xe1a: ve1a = ISZERO ve19
    0xe1b: ve1b = ISZERO ve1a
    0xe1c: ve1c(0xe24) = CONST 
    0xe1f: JUMPI ve1c(0xe24), ve1b

    Begin block 0xe20
    prev=[0xe13], succ=[]
    =================================
    0xe20: ve20(0x0) = CONST 
    0xe23: REVERT ve20(0x0), ve20(0x0)

    Begin block 0xe24
    prev=[0xe13], succ=[0x2d9]
    =================================
    0xe28: ve28(0xeddb53e10e60b3a2396b4222b3db092137bdbf7a6fecceaf2b0b438ff0ddc66e) = CONST 
    0xe4b: ve4b(0x40) = CONST 
    0xe4d: ve4d = MLOAD ve4b(0x40)
    0xe50: ve50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe65: ve65 = AND ve50(0xffffffffffffffffffffffffffffffffffffffff), v2cb
    0xe66: ve66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7b: ve7b = AND ve66(0xffffffffffffffffffffffffffffffffffffffff), ve65
    0xe7d: MSTORE ve4d, ve7b
    0xe7e: ve7e(0x20) = CONST 
    0xe80: ve80 = ADD ve7e(0x20), ve4d
    0xe83: MSTORE ve80, vd4b
    0xe84: ve84(0x20) = CONST 
    0xe86: ve86 = ADD ve84(0x20), ve80
    0xe8b: ve8b(0x40) = CONST 
    0xe8d: ve8d = MLOAD ve8b(0x40)
    0xe90: ve90 = SUB ve86, ve8d
    0xe92: LOG1 ve8d, ve90, ve28(0xeddb53e10e60b3a2396b4222b3db092137bdbf7a6fecceaf2b0b438ff0ddc66e)
    0xe95: JUMP v2ae(0x2d9)

    Begin block 0x2d9
    prev=[0xe24], succ=[]
    =================================
    0x2da: STOP 

}

function currentBalance()() public {
    Begin block 0x2db
    prev=[], succ=[0x2e2, 0x2e6]
    =================================
    0x2dc: v2dc = CALLVALUE 
    0x2dd: v2dd = ISZERO v2dc
    0x2de: v2de(0x2e6) = CONST 
    0x2e1: JUMPI v2de(0x2e6), v2dd

    Begin block 0x2e2
    prev=[0x2db], succ=[]
    =================================
    0x2e2: v2e2(0x0) = CONST 
    0x2e5: REVERT v2e2(0x0), v2e2(0x0)

    Begin block 0x2e6
    prev=[0x2db], succ=[0xe96]
    =================================
    0x2e7: v2e7(0x2ee) = CONST 
    0x2ea: v2ea(0xe96) = CONST 
    0x2ed: JUMP v2ea(0xe96)

    Begin block 0xe96
    prev=[0x2e6], succ=[0x2ee]
    =================================
    0xe97: ve97(0x3) = CONST 
    0xe99: ve99 = SLOAD ve97(0x3)
    0xe9b: JUMP v2e7(0x2ee)

    Begin block 0x2ee
    prev=[0xe96], succ=[]
    =================================
    0x2ef: v2ef(0x40) = CONST 
    0x2f1: v2f1 = MLOAD v2ef(0x40)
    0x2f5: MSTORE v2f1, ve99
    0x2f6: v2f6(0x20) = CONST 
    0x2f8: v2f8 = ADD v2f6(0x20), v2f1
    0x2fc: v2fc(0x40) = CONST 
    0x2fe: v2fe = MLOAD v2fc(0x40)
    0x301: v301 = SUB v2f8, v2fe
    0x303: RETURN v2fe, v301

}

function exchange()() public {
    Begin block 0x304
    prev=[], succ=[0x30c]
    =================================
    0x305: v305(0x30c) = CONST 
    0x308: v308(0x41a) = CONST 
    0x30b: CALLPRIVATE v308(0x41a), v305(0x30c)

    Begin block 0x30c
    prev=[0x304], succ=[]
    =================================
    0x30d: STOP 

}

function totalDistributed()() public {
    Begin block 0x30e
    prev=[], succ=[0x315, 0x319]
    =================================
    0x30f: v30f = CALLVALUE 
    0x310: v310 = ISZERO v30f
    0x311: v311(0x319) = CONST 
    0x314: JUMPI v311(0x319), v310

    Begin block 0x315
    prev=[0x30e], succ=[]
    =================================
    0x315: v315(0x0) = CONST 
    0x318: REVERT v315(0x0), v315(0x0)

    Begin block 0x319
    prev=[0x30e], succ=[0xe9c]
    =================================
    0x31a: v31a(0x321) = CONST 
    0x31d: v31d(0xe9c) = CONST 
    0x320: JUMP v31d(0xe9c)

    Begin block 0xe9c
    prev=[0x319], succ=[0x321]
    =================================
    0xe9d: ve9d(0x2) = CONST 
    0xe9f: ve9f = SLOAD ve9d(0x2)
    0xea1: JUMP v31a(0x321)

    Begin block 0x321
    prev=[0xe9c], succ=[]
    =================================
    0x322: v322(0x40) = CONST 
    0x324: v324 = MLOAD v322(0x40)
    0x328: MSTORE v324, ve9f
    0x329: v329(0x20) = CONST 
    0x32b: v32b = ADD v329(0x20), v324
    0x32f: v32f(0x40) = CONST 
    0x331: v331 = MLOAD v32f(0x40)
    0x334: v334 = SUB v32b, v331
    0x336: RETURN v331, v334

}

function admin()() public {
    Begin block 0x337
    prev=[], succ=[0x33e, 0x342]
    =================================
    0x338: v338 = CALLVALUE 
    0x339: v339 = ISZERO v338
    0x33a: v33a(0x342) = CONST 
    0x33d: JUMPI v33a(0x342), v339

    Begin block 0x33e
    prev=[0x337], succ=[]
    =================================
    0x33e: v33e(0x0) = CONST 
    0x341: REVERT v33e(0x0), v33e(0x0)

    Begin block 0x342
    prev=[0x337], succ=[0xea2]
    =================================
    0x343: v343(0x34a) = CONST 
    0x346: v346(0xea2) = CONST 
    0x349: JUMP v346(0xea2)

    Begin block 0xea2
    prev=[0x342], succ=[0x34a]
    =================================
    0xea3: vea3(0x0) = CONST 
    0xea7: vea7 = SLOAD vea3(0x0)
    0xea9: vea9(0x100) = CONST 
    0xeac: veac(0x1) = EXP vea9(0x100), vea3(0x0)
    0xeae: veae = DIV vea7, veac(0x1)
    0xeaf: veaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec4: vec4 = AND veaf(0xffffffffffffffffffffffffffffffffffffffff), veae
    0xec6: JUMP v343(0x34a)

    Begin block 0x34a
    prev=[0xea2], succ=[]
    =================================
    0x34b: v34b(0x40) = CONST 
    0x34d: v34d = MLOAD v34b(0x40)
    0x350: v350(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x365: v365 = AND v350(0xffffffffffffffffffffffffffffffffffffffff), vec4
    0x366: v366(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37b: v37b = AND v366(0xffffffffffffffffffffffffffffffffffffffff), v365
    0x37d: MSTORE v34d, v37b
    0x37e: v37e(0x20) = CONST 
    0x380: v380 = ADD v37e(0x20), v34d
    0x384: v384(0x40) = CONST 
    0x386: v386 = MLOAD v384(0x40)
    0x389: v389 = SUB v380, v386
    0x38b: RETURN v386, v389

}

function campaignUrl()() public {
    Begin block 0x38c
    prev=[], succ=[0x393, 0x397]
    =================================
    0x38d: v38d = CALLVALUE 
    0x38e: v38e = ISZERO v38d
    0x38f: v38f(0x397) = CONST 
    0x392: JUMPI v38f(0x397), v38e

    Begin block 0x393
    prev=[0x38c], succ=[]
    =================================
    0x393: v393(0x0) = CONST 
    0x396: REVERT v393(0x0), v393(0x0)

    Begin block 0x397
    prev=[0x38c], succ=[0x39f]
    =================================
    0x398: v398(0x39f) = CONST 
    0x39b: v39b(0xec7) = CONST 
    0x39e: v39e_0, v39e_1 = CALLPRIVATE v39b(0xec7), v398(0x39f)

    Begin block 0x39f
    prev=[0x397], succ=[0x3c4]
    =================================
    0x3a0: v3a0(0x40) = CONST 
    0x3a2: v3a2 = MLOAD v3a0(0x40)
    0x3a5: v3a5(0x20) = CONST 
    0x3a7: v3a7 = ADD v3a5(0x20), v3a2
    0x3aa: v3aa = SUB v3a7, v3a2
    0x3ac: MSTORE v3a2, v3aa
    0x3b0: v3b0 = MLOAD v39e_0
    0x3b2: MSTORE v3a7, v3b0
    0x3b3: v3b3(0x20) = CONST 
    0x3b5: v3b5 = ADD v3b3(0x20), v3a7
    0x3b9: v3b9 = MLOAD v39e_0
    0x3bb: v3bb(0x20) = CONST 
    0x3bd: v3bd = ADD v3bb(0x20), v39e_0
    0x3c2: v3c2(0x0) = CONST 
    0x1fac: v1fac(0x3c4) = CONST 
    0x1fcc: JUMP v1fac(0x3c4)

    Begin block 0x3c4
    prev=[0x39f, 0x3cd], succ=[0x3cd, 0x3df]
    =================================
    0x3c4_0x0: v3c4_0 = PHI v3c2(0x0), v3d8
    0x3c7: v3c7 = LT v3c4_0, v3b9
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9(0x3df) = CONST 
    0x3cc: JUMPI v3c9(0x3df), v3c8

    Begin block 0x3cd
    prev=[0x3c4], succ=[0x3c4]
    =================================
    0x3cd_0x0: v3cd_0 = PHI v3c2(0x0), v3d8
    0x3cf: v3cf = ADD v3bd, v3cd_0
    0x3d0: v3d0 = MLOAD v3cf
    0x3d3: v3d3 = ADD v3b5, v3cd_0
    0x3d4: MSTORE v3d3, v3d0
    0x3d5: v3d5(0x20) = CONST 
    0x3d8: v3d8 = ADD v3cd_0, v3d5(0x20)
    0x3db: v3db(0x3c4) = CONST 
    0x3de: JUMP v3db(0x3c4)

    Begin block 0x3df
    prev=[0x3c4], succ=[0x3f3, 0x40c]
    =================================
    0x3e8: v3e8 = ADD v3b9, v3b5
    0x3ea: v3ea(0x1f) = CONST 
    0x3ec: v3ec = AND v3ea(0x1f), v3b9
    0x3ee: v3ee = ISZERO v3ec
    0x3ef: v3ef(0x40c) = CONST 
    0x3f2: JUMPI v3ef(0x40c), v3ee

    Begin block 0x3f3
    prev=[0x3df], succ=[0x40c]
    =================================
    0x3f5: v3f5 = SUB v3e8, v3ec
    0x3f7: v3f7 = MLOAD v3f5
    0x3f8: v3f8(0x1) = CONST 
    0x3fb: v3fb(0x20) = CONST 
    0x3fd: v3fd = SUB v3fb(0x20), v3ec
    0x3fe: v3fe(0x100) = CONST 
    0x401: v401 = EXP v3fe(0x100), v3fd
    0x402: v402 = SUB v401, v3f8(0x1)
    0x403: v403 = NOT v402
    0x404: v404 = AND v403, v3f7
    0x406: MSTORE v3f5, v404
    0x407: v407(0x20) = CONST 
    0x409: v409 = ADD v407(0x20), v3f5
    0x29ac: v29ac(0x40c) = CONST 
    0x29cc: JUMP v29ac(0x40c)

    Begin block 0x40c
    prev=[0x3df, 0x3f3], succ=[]
    =================================
    0x40c_0x1: v40c_1 = PHI v3e8, v409
    0x412: v412(0x40) = CONST 
    0x414: v414 = MLOAD v412(0x40)
    0x417: v417 = SUB v40c_1, v414
    0x419: RETURN v414, v417

}

function 0x41a(v41aarg0) private {
    Begin block 0x41a
    prev=[], succ=[0x4de, 0x4e2]
    =================================
    0x41b: v41b(0x0) = CONST 
    0x41e: v41e(0x4) = CONST 
    0x420: v420(0x0) = CONST 
    0x423: v423 = SLOAD v41e(0x4)
    0x425: v425(0x100) = CONST 
    0x428: v428(0x1) = EXP v425(0x100), v420(0x0)
    0x42a: v42a = DIV v423, v428(0x1)
    0x42b: v42b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x440: v440 = AND v42b(0xffffffffffffffffffffffffffffffffffffffff), v42a
    0x441: v441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x456: v456 = AND v441(0xffffffffffffffffffffffffffffffffffffffff), v440
    0x457: v457(0x70a08231) = CONST 
    0x45c: v45c = ADDRESS 
    0x45d: v45d(0x0) = CONST 
    0x45f: v45f(0x40) = CONST 
    0x461: v461 = MLOAD v45f(0x40)
    0x462: v462(0x20) = CONST 
    0x464: v464 = ADD v462(0x20), v461
    0x465: MSTORE v464, v45d(0x0)
    0x466: v466(0x40) = CONST 
    0x468: v468 = MLOAD v466(0x40)
    0x46a: v46a(0xffffffff) = CONST 
    0x46f: v46f(0x70a08231) = AND v46a(0xffffffff), v457(0x70a08231)
    0x470: v470(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x48e: v48e(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v470(0x100000000000000000000000000000000000000000000000000000000), v46f(0x70a08231)
    0x490: MSTORE v468, v48e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x491: v491(0x4) = CONST 
    0x493: v493 = ADD v491(0x4), v468
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ab: v4ab = AND v496(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x4ac: v4ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c1: v4c1 = AND v4ac(0xffffffffffffffffffffffffffffffffffffffff), v4ab
    0x4c3: MSTORE v493, v4c1
    0x4c4: v4c4(0x20) = CONST 
    0x4c6: v4c6 = ADD v4c4(0x20), v493
    0x4ca: v4ca(0x20) = CONST 
    0x4cc: v4cc(0x40) = CONST 
    0x4ce: v4ce = MLOAD v4cc(0x40)
    0x4d1: v4d1 = SUB v4c6, v4ce
    0x4d3: v4d3(0x0) = CONST 
    0x4d7: v4d7 = EXTCODESIZE v456
    0x4d8: v4d8 = ISZERO v4d7
    0x4d9: v4d9 = ISZERO v4d8
    0x4da: v4da(0x4e2) = CONST 
    0x4dd: JUMPI v4da(0x4e2), v4d9

    Begin block 0x4de
    prev=[0x41a], succ=[]
    =================================
    0x4de: v4de(0x0) = CONST 
    0x4e1: REVERT v4de(0x0), v4de(0x0)

    Begin block 0x4e2
    prev=[0x41a], succ=[0x4ef, 0x4f3]
    =================================
    0x4e3: v4e3(0x2c6) = CONST 
    0x4e6: v4e6 = GAS 
    0x4e7: v4e7 = SUB v4e6, v4e3(0x2c6)
    0x4e8: v4e8 = CALL v4e7, v456, v4d3(0x0), v4ce, v4d1, v4ce, v4ca(0x20)
    0x4e9: v4e9 = ISZERO v4e8
    0x4ea: v4ea = ISZERO v4e9
    0x4eb: v4eb(0x4f3) = CONST 
    0x4ee: JUMPI v4eb(0x4f3), v4ea

    Begin block 0x4ef
    prev=[0x4e2], succ=[]
    =================================
    0x4ef: v4ef(0x0) = CONST 
    0x4f2: REVERT v4ef(0x0), v4ef(0x0)

    Begin block 0x4f3
    prev=[0x4e2], succ=[0x505, 0x509]
    =================================
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fb: v4fb = MLOAD v4f9
    0x4fe: v4fe = GT v4fb, v41b(0x0)
    0x4ff: v4ff = ISZERO v4fe
    0x500: v500 = ISZERO v4ff
    0x501: v501(0x509) = CONST 
    0x504: JUMPI v501(0x509), v500

    Begin block 0x505
    prev=[0x4f3], succ=[]
    =================================
    0x505: v505(0x0) = CONST 
    0x508: REVERT v505(0x0), v505(0x0)

    Begin block 0x509
    prev=[0x4f3], succ=[0x51a, 0x51e]
    =================================
    0x50a: v50a(0x38d7ea4c68000) = CONST 
    0x512: v512 = CALLVALUE 
    0x513: v513 = GT v512, v50a(0x38d7ea4c68000)
    0x514: v514 = ISZERO v513
    0x515: v515 = ISZERO v514
    0x516: v516(0x51e) = CONST 
    0x519: JUMPI v516(0x51e), v515

    Begin block 0x51a
    prev=[0x509], succ=[]
    =================================
    0x51a: v51a(0x0) = CONST 
    0x51d: REVERT v51a(0x0), v51a(0x0)

    Begin block 0x51e
    prev=[0x509], succ=[0xf65]
    =================================
    0x51f: v51f(0x52a) = CONST 
    0x522: v522 = CALLVALUE 
    0x523: v523(0x8) = CONST 
    0x525: v525 = SLOAD v523(0x8)
    0x526: v526(0xf65) = CONST 
    0x529: JUMP v526(0xf65)

    Begin block 0xf65
    prev=[0x51e], succ=[0xf72, 0xf73]
    =================================
    0xf66: vf66(0x0) = CONST 
    0xf6c: vf6c = ISZERO v525
    0xf6d: vf6d = ISZERO vf6c
    0xf6e: vf6e(0xf73) = CONST 
    0xf71: JUMPI vf6e(0xf73), vf6d

    Begin block 0xf72
    prev=[0xf65], succ=[]
    =================================
    0xf72: THROW 

    Begin block 0xf73
    prev=[0xf65], succ=[0x52a]
    =================================
    0xf74: vf74 = DIV v522, v525
    0xf7f: JUMP v51f(0x52a)

    Begin block 0x52a
    prev=[0xf73], succ=[0x5ee, 0x5f2]
    =================================
    0x52e: v52e(0x4) = CONST 
    0x530: v530(0x0) = CONST 
    0x533: v533 = SLOAD v52e(0x4)
    0x535: v535(0x100) = CONST 
    0x538: v538(0x1) = EXP v535(0x100), v530(0x0)
    0x53a: v53a = DIV v533, v538(0x1)
    0x53b: v53b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x550: v550 = AND v53b(0xffffffffffffffffffffffffffffffffffffffff), v53a
    0x551: v551(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x566: v566 = AND v551(0xffffffffffffffffffffffffffffffffffffffff), v550
    0x567: v567(0x70a08231) = CONST 
    0x56c: v56c = ADDRESS 
    0x56d: v56d(0x0) = CONST 
    0x56f: v56f(0x40) = CONST 
    0x571: v571 = MLOAD v56f(0x40)
    0x572: v572(0x20) = CONST 
    0x574: v574 = ADD v572(0x20), v571
    0x575: MSTORE v574, v56d(0x0)
    0x576: v576(0x40) = CONST 
    0x578: v578 = MLOAD v576(0x40)
    0x57a: v57a(0xffffffff) = CONST 
    0x57f: v57f(0x70a08231) = AND v57a(0xffffffff), v567(0x70a08231)
    0x580: v580(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x59e: v59e(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v580(0x100000000000000000000000000000000000000000000000000000000), v57f(0x70a08231)
    0x5a0: MSTORE v578, v59e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x5a1: v5a1(0x4) = CONST 
    0x5a3: v5a3 = ADD v5a1(0x4), v578
    0x5a6: v5a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5bb: v5bb = AND v5a6(0xffffffffffffffffffffffffffffffffffffffff), v56c
    0x5bc: v5bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d1: v5d1 = AND v5bc(0xffffffffffffffffffffffffffffffffffffffff), v5bb
    0x5d3: MSTORE v5a3, v5d1
    0x5d4: v5d4(0x20) = CONST 
    0x5d6: v5d6 = ADD v5d4(0x20), v5a3
    0x5da: v5da(0x20) = CONST 
    0x5dc: v5dc(0x40) = CONST 
    0x5de: v5de = MLOAD v5dc(0x40)
    0x5e1: v5e1 = SUB v5d6, v5de
    0x5e3: v5e3(0x0) = CONST 
    0x5e7: v5e7 = EXTCODESIZE v566
    0x5e8: v5e8 = ISZERO v5e7
    0x5e9: v5e9 = ISZERO v5e8
    0x5ea: v5ea(0x5f2) = CONST 
    0x5ed: JUMPI v5ea(0x5f2), v5e9

    Begin block 0x5ee
    prev=[0x52a], succ=[]
    =================================
    0x5ee: v5ee(0x0) = CONST 
    0x5f1: REVERT v5ee(0x0), v5ee(0x0)

    Begin block 0x5f2
    prev=[0x52a], succ=[0x5ff, 0x603]
    =================================
    0x5f3: v5f3(0x2c6) = CONST 
    0x5f6: v5f6 = GAS 
    0x5f7: v5f7 = SUB v5f6, v5f3(0x2c6)
    0x5f8: v5f8 = CALL v5f7, v566, v5e3(0x0), v5de, v5e1, v5de, v5da(0x20)
    0x5f9: v5f9 = ISZERO v5f8
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5f2], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5f2], succ=[0x616, 0x61a]
    =================================
    0x607: v607(0x40) = CONST 
    0x609: v609 = MLOAD v607(0x40)
    0x60b: v60b = MLOAD v609
    0x60e: v60e = LT v60b, vf74
    0x60f: v60f = ISZERO v60e
    0x610: v610 = ISZERO v60f
    0x611: v611 = ISZERO v610
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x603], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x603], succ=[0x626]
    =================================
    0x61b: v61b(0x626) = CONST 
    0x61e: v61e(0x3) = CONST 
    0x620: v620 = SLOAD v61e(0x3)
    0x621: v621 = CALLVALUE 
    0x622: v622(0xf80) = CONST 
    0x625: v625_0 = CALLPRIVATE v622(0xf80), v621, v620, v61b(0x626)

    Begin block 0x626
    prev=[0x61a], succ=[0x638]
    =================================
    0x627: v627(0x3) = CONST 
    0x62b: SSTORE v627(0x3), v625_0
    0x62d: v62d(0x638) = CONST 
    0x630: v630(0x2) = CONST 
    0x632: v632 = SLOAD v630(0x2)
    0x634: v634(0xf80) = CONST 
    0x637: v637_0 = CALLPRIVATE v634(0xf80), vf74, v632, v62d(0x638)

    Begin block 0x638
    prev=[0x626], succ=[0x6fe, 0x702]
    =================================
    0x639: v639(0x2) = CONST 
    0x63d: SSTORE v639(0x2), v637_0
    0x63f: v63f(0x4) = CONST 
    0x641: v641(0x0) = CONST 
    0x644: v644 = SLOAD v63f(0x4)
    0x646: v646(0x100) = CONST 
    0x649: v649(0x1) = EXP v646(0x100), v641(0x0)
    0x64b: v64b = DIV v644, v649(0x1)
    0x64c: v64c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x661: v661 = AND v64c(0xffffffffffffffffffffffffffffffffffffffff), v64b
    0x662: v662(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x677: v677 = AND v662(0xffffffffffffffffffffffffffffffffffffffff), v661
    0x678: v678(0xa9059cbb) = CONST 
    0x67d: v67d = CALLER 
    0x67f: v67f(0x40) = CONST 
    0x681: v681 = MLOAD v67f(0x40)
    0x683: v683(0xffffffff) = CONST 
    0x688: v688(0xa9059cbb) = AND v683(0xffffffff), v678(0xa9059cbb)
    0x689: v689(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x6a7: v6a7(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v689(0x100000000000000000000000000000000000000000000000000000000), v688(0xa9059cbb)
    0x6a9: MSTORE v681, v6a7(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x6aa: v6aa(0x4) = CONST 
    0x6ac: v6ac = ADD v6aa(0x4), v681
    0x6af: v6af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c4: v6c4 = AND v6af(0xffffffffffffffffffffffffffffffffffffffff), v67d
    0x6c5: v6c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6da: v6da = AND v6c5(0xffffffffffffffffffffffffffffffffffffffff), v6c4
    0x6dc: MSTORE v6ac, v6da
    0x6dd: v6dd(0x20) = CONST 
    0x6df: v6df = ADD v6dd(0x20), v6ac
    0x6e2: MSTORE v6df, vf74
    0x6e3: v6e3(0x20) = CONST 
    0x6e5: v6e5 = ADD v6e3(0x20), v6df
    0x6ea: v6ea(0x0) = CONST 
    0x6ec: v6ec(0x40) = CONST 
    0x6ee: v6ee = MLOAD v6ec(0x40)
    0x6f1: v6f1 = SUB v6e5, v6ee
    0x6f3: v6f3(0x0) = CONST 
    0x6f7: v6f7 = EXTCODESIZE v677
    0x6f8: v6f8 = ISZERO v6f7
    0x6f9: v6f9 = ISZERO v6f8
    0x6fa: v6fa(0x702) = CONST 
    0x6fd: JUMPI v6fa(0x702), v6f9

    Begin block 0x6fe
    prev=[0x638], succ=[]
    =================================
    0x6fe: v6fe(0x0) = CONST 
    0x701: REVERT v6fe(0x0), v6fe(0x0)

    Begin block 0x702
    prev=[0x638], succ=[0x70f, 0x713]
    =================================
    0x703: v703(0x2c6) = CONST 
    0x706: v706 = GAS 
    0x707: v707 = SUB v706, v703(0x2c6)
    0x708: v708 = CALL v707, v677, v6f3(0x0), v6ee, v6f1, v6ee, v6ea(0x0)
    0x709: v709 = ISZERO v708
    0x70a: v70a = ISZERO v709
    0x70b: v70b(0x713) = CONST 
    0x70e: JUMPI v70b(0x713), v70a

    Begin block 0x70f
    prev=[0x702], succ=[]
    =================================
    0x70f: v70f(0x0) = CONST 
    0x712: REVERT v70f(0x0), v70f(0x0)

    Begin block 0x713
    prev=[0x702], succ=[]
    =================================
    0x717: v717(0xa3a187cfc249a33f6c4046e8d418886eea8564f9dd214a32aa5ba08d9602b543) = CONST 
    0x738: v738 = CALLER 
    0x73a: v73a(0x40) = CONST 
    0x73c: v73c = MLOAD v73a(0x40)
    0x73f: v73f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x754: v754 = AND v73f(0xffffffffffffffffffffffffffffffffffffffff), v738
    0x755: v755(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76a: v76a = AND v755(0xffffffffffffffffffffffffffffffffffffffff), v754
    0x76c: MSTORE v73c, v76a
    0x76d: v76d(0x20) = CONST 
    0x76f: v76f = ADD v76d(0x20), v73c
    0x772: MSTORE v76f, vf74
    0x773: v773(0x20) = CONST 
    0x775: v775 = ADD v773(0x20), v76f
    0x77a: v77a(0x40) = CONST 
    0x77c: v77c = MLOAD v77a(0x40)
    0x77f: v77f = SUB v775, v77c
    0x781: LOG1 v77c, v77f, v717(0xa3a187cfc249a33f6c4046e8d418886eea8564f9dd214a32aa5ba08d9602b543)
    0x783: RETURNPRIVATE v41aarg0

}

function fallback()() public {
    Begin block 0xd0
    prev=[], succ=[0xd8]
    =================================
    0xd1: vd1(0xd8) = CONST 
    0xd4: vd4(0x41a) = CONST 
    0xd7: CALLPRIVATE vd4(0x41a), vd1(0xd8)

    Begin block 0xd8
    prev=[0xd0], succ=[]
    =================================
    0xd9: STOP 

}

function creator()() public {
    Begin block 0xda
    prev=[], succ=[0xe1, 0xe5]
    =================================
    0xdb: vdb = CALLVALUE 
    0xdc: vdc = ISZERO vdb
    0xdd: vdd(0xe5) = CONST 
    0xe0: JUMPI vdd(0xe5), vdc

    Begin block 0xe1
    prev=[0xda], succ=[]
    =================================
    0xe1: ve1(0x0) = CONST 
    0xe4: REVERT ve1(0x0), ve1(0x0)

    Begin block 0xe5
    prev=[0xda], succ=[0x784]
    =================================
    0xe6: ve6(0xed) = CONST 
    0xe9: ve9(0x784) = CONST 
    0xec: JUMP ve9(0x784)

    Begin block 0x784
    prev=[0xe5], succ=[0xed]
    =================================
    0x785: v785(0x5) = CONST 
    0x787: v787(0x0) = CONST 
    0x78a: v78a = SLOAD v785(0x5)
    0x78c: v78c(0x100) = CONST 
    0x78f: v78f(0x1) = EXP v78c(0x100), v787(0x0)
    0x791: v791 = DIV v78a, v78f(0x1)
    0x792: v792(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a7: v7a7 = AND v792(0xffffffffffffffffffffffffffffffffffffffff), v791
    0x7a9: JUMP ve6(0xed)

    Begin block 0xed
    prev=[0x784], succ=[]
    =================================
    0xee: vee(0x40) = CONST 
    0xf0: vf0 = MLOAD vee(0x40)
    0xf3: vf3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108: v108 = AND vf3(0xffffffffffffffffffffffffffffffffffffffff), v7a7
    0x109: v109(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e: v11e = AND v109(0xffffffffffffffffffffffffffffffffffffffff), v108
    0x120: MSTORE vf0, v11e
    0x121: v121(0x20) = CONST 
    0x123: v123 = ADD v121(0x20), vf0
    0x127: v127(0x40) = CONST 
    0x129: v129 = MLOAD v127(0x40)
    0x12c: v12c = SUB v123, v129
    0x12e: RETURN v129, v12c

}

function 0xec7(vec7arg0) private {
    Begin block 0xec7
    prev=[], succ=[0xf17, 0x7bb8]
    =================================
    0xec8: vec8(0x7) = CONST 
    0xecb: vecb = SLOAD vec8(0x7)
    0xecc: vecc(0x1) = CONST 
    0xecf: vecf(0x1) = CONST 
    0xed1: ved1 = AND vecf(0x1), vecb
    0xed2: ved2 = ISZERO ved1
    0xed3: ved3(0x100) = CONST 
    0xed6: ved6 = MUL ved3(0x100), ved2
    0xed7: ved7 = SUB ved6, vecc(0x1)
    0xed8: ved8 = AND ved7, vecb
    0xed9: ved9(0x2) = CONST 
    0xedc: vedc = DIV ved8, ved9(0x2)
    0xede: vede(0x1f) = CONST 
    0xee0: vee0 = ADD vede(0x1f), vedc
    0xee1: vee1(0x20) = CONST 
    0xee5: vee5 = DIV vee0, vee1(0x20)
    0xee6: vee6 = MUL vee5, vee1(0x20)
    0xee7: vee7(0x20) = CONST 
    0xee9: vee9 = ADD vee7(0x20), vee6
    0xeea: veea(0x40) = CONST 
    0xeec: veec = MLOAD veea(0x40)
    0xeef: veef = ADD veec, vee9
    0xef0: vef0(0x40) = CONST 
    0xef2: MSTORE vef0(0x40), veef
    0xef9: MSTORE veec, vedc
    0xefa: vefa(0x20) = CONST 
    0xefc: vefc = ADD vefa(0x20), veec
    0xeff: veff = SLOAD vec8(0x7)
    0xf00: vf00(0x1) = CONST 
    0xf03: vf03(0x1) = CONST 
    0xf05: vf05 = AND vf03(0x1), veff
    0xf06: vf06 = ISZERO vf05
    0xf07: vf07(0x100) = CONST 
    0xf0a: vf0a = MUL vf07(0x100), vf06
    0xf0b: vf0b = SUB vf0a, vf00(0x1)
    0xf0c: vf0c = AND vf0b, veff
    0xf0d: vf0d(0x2) = CONST 
    0xf10: vf10 = DIV vf0c, vf0d(0x2)
    0xf12: vf12 = ISZERO vf10
    0xf13: vf13(0x7bb8) = CONST 
    0xf16: JUMPI vf13(0x7bb8), vf12

    Begin block 0xf17
    prev=[0xec7], succ=[0xf1f, 0xf32]
    =================================
    0xf18: vf18(0x1f) = CONST 
    0xf1a: vf1a = LT vf18(0x1f), vf10
    0xf1b: vf1b(0xf32) = CONST 
    0xf1e: JUMPI vf1b(0xf32), vf1a

    Begin block 0xf1f
    prev=[0xf17], succ=[0x7bdf]
    =================================
    0xf1f: vf1f(0x100) = CONST 
    0xf24: vf24 = SLOAD vec8(0x7)
    0xf25: vf25 = DIV vf24, vf1f(0x100)
    0xf26: vf26 = MUL vf25, vf1f(0x100)
    0xf28: MSTORE vefc, vf26
    0xf2a: vf2a(0x20) = CONST 
    0xf2c: vf2c = ADD vf2a(0x20), vefc
    0xf2e: vf2e(0x7bdf) = CONST 
    0xf31: JUMP vf2e(0x7bdf)

    Begin block 0x7bdf
    prev=[0xf1f], succ=[]
    =================================
    0x7be6: RETURNPRIVATE vec7arg0, veec, vec7arg0

    Begin block 0xf32
    prev=[0xf17], succ=[0xf40]
    =================================
    0xf34: vf34 = ADD vefc, vf10
    0xf37: vf37(0x0) = CONST 
    0xf39: MSTORE vf37(0x0), vec8(0x7)
    0xf3a: vf3a(0x20) = CONST 
    0xf3c: vf3c(0x0) = CONST 
    0xf3e: vf3e = SHA3 vf3c(0x0), vf3a(0x20)
    0x33ac: v33ac(0xf40) = CONST 
    0x33cc: JUMP v33ac(0xf40)

    Begin block 0xf40
    prev=[0xf32, 0xf40], succ=[0xf40, 0xf54]
    =================================
    0xf40_0x0: vf40_0 = PHI vefc, vf4c
    0xf40_0x1: vf40_1 = PHI vf3e, vf48
    0xf42: vf42 = SLOAD vf40_1
    0xf44: MSTORE vf40_0, vf42
    0xf46: vf46(0x1) = CONST 
    0xf48: vf48 = ADD vf46(0x1), vf40_1
    0xf4a: vf4a(0x20) = CONST 
    0xf4c: vf4c = ADD vf4a(0x20), vf40_0
    0xf4f: vf4f = GT vf34, vf4c
    0xf50: vf50(0xf40) = CONST 
    0xf53: JUMPI vf50(0xf40), vf4f

    Begin block 0xf54
    prev=[0xf40], succ=[0x7c06]
    =================================
    0xf56: vf56 = SUB vf4c, vf34
    0xf57: vf57(0x1f) = CONST 
    0xf59: vf59 = AND vf57(0x1f), vf56
    0xf5b: vf5b = ADD vf34, vf59
    0x3dac: v3dac(0x7c06) = CONST 
    0x3dcc: JUMP v3dac(0x7c06)

    Begin block 0x7c06
    prev=[0xf54], succ=[]
    =================================
    0x7c0d: RETURNPRIVATE vec7arg0, veec, vec7arg0

    Begin block 0x7bb8
    prev=[0xec7], succ=[]
    =================================
    0x7bbf: RETURNPRIVATE vec7arg0, veec, vec7arg0

}

function 0xf80(vf80arg0, vf80arg1, vf80arg2) private {
    Begin block 0xf80
    prev=[], succ=[0xf93, 0xf94]
    =================================
    0xf81: vf81(0x0) = CONST 
    0xf86: vf86 = ADD vf80arg1, vf80arg0
    0xf8b: vf8b = LT vf86, vf80arg1
    0xf8c: vf8c = ISZERO vf8b
    0xf8d: vf8d = ISZERO vf8c
    0xf8e: vf8e = ISZERO vf8d
    0xf8f: vf8f(0xf94) = CONST 
    0xf92: JUMPI vf8f(0xf94), vf8e

    Begin block 0xf93
    prev=[0xf80], succ=[]
    =================================
    0xf93: THROW 

    Begin block 0xf94
    prev=[0xf80], succ=[]
    =================================
    0xf9d: RETURNPRIVATE vf80arg2, vf86

}

