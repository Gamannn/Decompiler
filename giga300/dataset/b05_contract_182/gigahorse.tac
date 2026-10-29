// ---- Gigahorse recovered facts ----
// Contract: b05_contract_182
// Public functions (14):
//   buyPrice()  [0x8620410b]
//   buyTokens(uint256)  [0x3610724e]
//   changeToken(address)  [0x66829b16]
//   fallback()  [0x00000000]
//   getBalance(uint256)  [0x1e010439]
//   getTokens(uint256)  [0xd3c9cc26]
//   killMe()  [0xb603cd80]
//   owner()  [0x8da5cb5b]
//   sellPrice()  [0x4b750334]
//   sellTokens()  [0x9904e174]
//   setBuyPrice(uint256)  [0x63ae8d6c]
//   setSellPrice(uint256)  [0xfc6634b9]
//   tokenAddress()  [0x9d76ea58]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (4 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
// Access-guarded functions (6):
//   changeToken(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   getTokens(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   killMe() guarded by stor0x0_0_19 [owner/access-guarded]
//   setBuyPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setSellPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x11008]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x8408: v8408(0x11008) = CONST 
    0x8428: JUMPI v8408(0x11008), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x11a08]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1e010439) = CONST 
    0x3c: v3c = EQ v37(0x1e010439), v35
    0x8e08: v8e08(0x11a08) = CONST 
    0x8e28: JUMPI v8e08(0x11a08), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x12408]
    =================================
    0x42: v42(0x3610724e) = CONST 
    0x47: v47 = EQ v42(0x3610724e), v35
    0x9808: v9808(0x12408) = CONST 
    0x9828: JUMPI v9808(0x12408), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x12e08]
    =================================
    0x4d: v4d(0x4b750334) = CONST 
    0x52: v52 = EQ v4d(0x4b750334), v35
    0xa208: va208(0x12e08) = CONST 
    0xa228: JUMPI va208(0x12e08), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x13808]
    =================================
    0x58: v58(0x63ae8d6c) = CONST 
    0x5d: v5d = EQ v58(0x63ae8d6c), v35
    0xac08: vac08(0x13808) = CONST 
    0xac28: JUMPI vac08(0x13808), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x14208]
    =================================
    0x63: v63(0x66829b16) = CONST 
    0x68: v68 = EQ v63(0x66829b16), v35
    0xb608: vb608(0x14208) = CONST 
    0xb628: JUMPI vb608(0x14208), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x14c08]
    =================================
    0x6e: v6e(0x8620410b) = CONST 
    0x73: v73 = EQ v6e(0x8620410b), v35
    0xc008: vc008(0x14c08) = CONST 
    0xc028: JUMPI vc008(0x14c08), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x15608]
    =================================
    0x79: v79(0x8da5cb5b) = CONST 
    0x7e: v7e = EQ v79(0x8da5cb5b), v35
    0xca08: vca08(0x15608) = CONST 
    0xca28: JUMPI vca08(0x15608), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x16008]
    =================================
    0x84: v84(0x9904e174) = CONST 
    0x89: v89 = EQ v84(0x9904e174), v35
    0xd408: vd408(0x16008) = CONST 
    0xd428: JUMPI vd408(0x16008), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x16a08]
    =================================
    0x8f: v8f(0x9d76ea58) = CONST 
    0x94: v94 = EQ v8f(0x9d76ea58), v35
    0xde08: vde08(0x16a08) = CONST 
    0xde28: JUMPI vde08(0x16a08), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x17408]
    =================================
    0x9a: v9a(0xb603cd80) = CONST 
    0x9f: v9f = EQ v9a(0xb603cd80), v35
    0xe808: ve808(0x17408) = CONST 
    0xe828: JUMPI ve808(0x17408), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x17e08]
    =================================
    0xa5: va5(0xd3c9cc26) = CONST 
    0xaa: vaa = EQ va5(0xd3c9cc26), v35
    0xf208: vf208(0x17e08) = CONST 
    0xf228: JUMPI vf208(0x17e08), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x18808]
    =================================
    0xb0: vb0(0xf2fde38b) = CONST 
    0xb5: vb5 = EQ vb0(0xf2fde38b), v35
    0xfc08: vfc08(0x18808) = CONST 
    0xfc28: JUMPI vfc08(0x18808), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0x11008, 0x19208]
    =================================
    0xbb: vbb(0xfc6634b9) = CONST 
    0xc0: vc0 = EQ vbb(0xfc6634b9), v35
    0x10608: v10608(0x19208) = CONST 
    0x10628: JUMPI v10608(0x19208), vc0

    Begin block 0x11008
    prev=[0x0, 0xba], succ=[]
    =================================
    0x11028: v11028(0xc5) = CONST 
    0x11048: CALLPRIVATE v11028(0xc5)

    Begin block 0x19208
    prev=[0xba], succ=[]
    =================================
    0x19228: v19228(0x32e) = CONST 
    0x19248: CALLPRIVATE v19228(0x32e)

    Begin block 0x18808
    prev=[0xaf], succ=[]
    =================================
    0x18828: v18828(0x2eb) = CONST 
    0x18848: CALLPRIVATE v18828(0x2eb)

    Begin block 0x17e08
    prev=[0xa4], succ=[]
    =================================
    0x17e28: v17e28(0x2be) = CONST 
    0x17e48: CALLPRIVATE v17e28(0x2be)

    Begin block 0x17408
    prev=[0x99], succ=[]
    =================================
    0x17428: v17428(0x2a7) = CONST 
    0x17448: CALLPRIVATE v17428(0x2a7)

    Begin block 0x16a08
    prev=[0x8e], succ=[]
    =================================
    0x16a28: v16a28(0x250) = CONST 
    0x16a48: CALLPRIVATE v16a28(0x250)

    Begin block 0x16008
    prev=[0x83], succ=[]
    =================================
    0x16028: v16028(0x246) = CONST 
    0x16048: CALLPRIVATE v16028(0x246)

    Begin block 0x15608
    prev=[0x78], succ=[]
    =================================
    0x15628: v15628(0x1ef) = CONST 
    0x15648: CALLPRIVATE v15628(0x1ef)

    Begin block 0x14c08
    prev=[0x6d], succ=[]
    =================================
    0x14c28: v14c28(0x1c4) = CONST 
    0x14c48: CALLPRIVATE v14c28(0x1c4)

    Begin block 0x14208
    prev=[0x62], succ=[]
    =================================
    0x14228: v14228(0x181) = CONST 
    0x14248: CALLPRIVATE v14228(0x181)

    Begin block 0x13808
    prev=[0x57], succ=[]
    =================================
    0x13828: v13828(0x154) = CONST 
    0x13848: CALLPRIVATE v13828(0x154)

    Begin block 0x12e08
    prev=[0x4c], succ=[]
    =================================
    0x12e28: v12e28(0x129) = CONST 
    0x12e48: CALLPRIVATE v12e28(0x129)

    Begin block 0x12408
    prev=[0x41], succ=[]
    =================================
    0x12428: v12428(0xfc) = CONST 
    0x12448: CALLPRIVATE v12428(0xfc)

    Begin block 0x11a08
    prev=[0xd], succ=[]
    =================================
    0x11a28: v11a28(0xcf) = CONST 
    0x11a48: CALLPRIVATE v11a28(0xcf)

}

function 0x100b(v100barg0, v100barg1, v100barg2) private {
    Begin block 0x100b
    prev=[], succ=[0x1018, 0x1019]
    =================================
    0x100c: v100c(0x0) = CONST 
    0x1012: v1012 = ISZERO v100barg0
    0x1013: v1013 = ISZERO v1012
    0x1014: v1014(0x1019) = CONST 
    0x1017: JUMPI v1014(0x1019), v1013

    Begin block 0x1018
    prev=[0x100b], succ=[]
    =================================
    0x1018: THROW 

    Begin block 0x1019
    prev=[0x100b], succ=[]
    =================================
    0x101a: v101a = DIV v100barg1, v100barg0
    0x1025: RETURNPRIVATE v100barg2, v101a

}

function sellPrice()() public {
    Begin block 0x129
    prev=[], succ=[0x131, 0x135]
    =================================
    0x12a: v12a = CALLVALUE 
    0x12c: v12c = ISZERO v12a
    0x12d: v12d(0x135) = CONST 
    0x130: JUMPI v12d(0x135), v12c

    Begin block 0x131
    prev=[0x129], succ=[]
    =================================
    0x131: v131(0x0) = CONST 
    0x134: REVERT v131(0x0), v131(0x0)

    Begin block 0x135
    prev=[0x129], succ=[0x884]
    =================================
    0x137: v137(0x13e) = CONST 
    0x13a: v13a(0x884) = CONST 
    0x13d: JUMP v13a(0x884)

    Begin block 0x884
    prev=[0x135], succ=[0x13e]
    =================================
    0x885: v885(0x2) = CONST 
    0x887: v887 = SLOAD v885(0x2)
    0x889: JUMP v137(0x13e)

    Begin block 0x13e
    prev=[0x884], succ=[]
    =================================
    0x13f: v13f(0x40) = CONST 
    0x141: v141 = MLOAD v13f(0x40)
    0x145: MSTORE v141, v887
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v141
    0x14c: v14c(0x40) = CONST 
    0x14e: v14e = MLOAD v14c(0x40)
    0x151: v151 = SUB v148, v14e
    0x153: RETURN v14e, v151

}

function setBuyPrice(uint256)() public {
    Begin block 0x154
    prev=[], succ=[0x15c, 0x160]
    =================================
    0x155: v155 = CALLVALUE 
    0x157: v157 = ISZERO v155
    0x158: v158(0x160) = CONST 
    0x15b: JUMPI v158(0x160), v157

    Begin block 0x15c
    prev=[0x154], succ=[]
    =================================
    0x15c: v15c(0x0) = CONST 
    0x15f: REVERT v15c(0x0), v15c(0x0)

    Begin block 0x160
    prev=[0x154], succ=[0x88a]
    =================================
    0x162: v162(0x17f) = CONST 
    0x165: v165(0x4) = CONST 
    0x168: v168 = CALLDATASIZE 
    0x169: v169 = SUB v168, v165(0x4)
    0x16b: v16b = ADD v165(0x4), v169
    0x16f: v16f = CALLDATALOAD v165(0x4)
    0x171: v171(0x20) = CONST 
    0x173: v173(0x24) = ADD v171(0x20), v165(0x4)
    0x17b: v17b(0x88a) = CONST 
    0x17e: JUMP v17b(0x88a)

    Begin block 0x88a
    prev=[0x160], succ=[0x8e1, 0x8e5]
    =================================
    0x88b: v88b(0x0) = CONST 
    0x88f: v88f = SLOAD v88b(0x0)
    0x891: v891(0x100) = CONST 
    0x894: v894(0x1) = EXP v891(0x100), v88b(0x0)
    0x896: v896 = DIV v88f, v894(0x1)
    0x897: v897(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ac: v8ac = AND v897(0xffffffffffffffffffffffffffffffffffffffff), v896
    0x8ad: v8ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c2: v8c2 = AND v8ad(0xffffffffffffffffffffffffffffffffffffffff), v8ac
    0x8c3: v8c3 = CALLER 
    0x8c4: v8c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d9: v8d9 = AND v8c4(0xffffffffffffffffffffffffffffffffffffffff), v8c3
    0x8da: v8da = EQ v8d9, v8c2
    0x8db: v8db = ISZERO v8da
    0x8dc: v8dc = ISZERO v8db
    0x8dd: v8dd(0x8e5) = CONST 
    0x8e0: JUMPI v8dd(0x8e5), v8dc

    Begin block 0x8e1
    prev=[0x88a], succ=[]
    =================================
    0x8e1: v8e1(0x0) = CONST 
    0x8e4: REVERT v8e1(0x0), v8e1(0x0)

    Begin block 0x8e5
    prev=[0x88a], succ=[0x17f]
    =================================
    0x8e7: v8e7(0x1) = CONST 
    0x8eb: SSTORE v8e7(0x1), v16f
    0x8ee: JUMP v162(0x17f)

    Begin block 0x17f
    prev=[0x8e5], succ=[]
    =================================
    0x180: STOP 

}

function changeToken(address)() public {
    Begin block 0x181
    prev=[], succ=[0x189, 0x18d]
    =================================
    0x182: v182 = CALLVALUE 
    0x184: v184 = ISZERO v182
    0x185: v185(0x18d) = CONST 
    0x188: JUMPI v185(0x18d), v184

    Begin block 0x189
    prev=[0x181], succ=[]
    =================================
    0x189: v189(0x0) = CONST 
    0x18c: REVERT v189(0x0), v189(0x0)

    Begin block 0x18d
    prev=[0x181], succ=[0x8ef]
    =================================
    0x18f: v18f(0x1c2) = CONST 
    0x192: v192(0x4) = CONST 
    0x195: v195 = CALLDATASIZE 
    0x196: v196 = SUB v195, v192(0x4)
    0x198: v198 = ADD v192(0x4), v196
    0x19c: v19c = CALLDATALOAD v192(0x4)
    0x19d: v19d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2: v1b2 = AND v19d(0xffffffffffffffffffffffffffffffffffffffff), v19c
    0x1b4: v1b4(0x20) = CONST 
    0x1b6: v1b6(0x24) = ADD v1b4(0x20), v192(0x4)
    0x1be: v1be(0x8ef) = CONST 
    0x1c1: JUMP v1be(0x8ef)

    Begin block 0x8ef
    prev=[0x18d], succ=[0x946, 0x94a]
    =================================
    0x8f0: v8f0(0x0) = CONST 
    0x8f4: v8f4 = SLOAD v8f0(0x0)
    0x8f6: v8f6(0x100) = CONST 
    0x8f9: v8f9(0x1) = EXP v8f6(0x100), v8f0(0x0)
    0x8fb: v8fb = DIV v8f4, v8f9(0x1)
    0x8fc: v8fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x911: v911 = AND v8fc(0xffffffffffffffffffffffffffffffffffffffff), v8fb
    0x912: v912(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x927: v927 = AND v912(0xffffffffffffffffffffffffffffffffffffffff), v911
    0x928: v928 = CALLER 
    0x929: v929(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93e: v93e = AND v929(0xffffffffffffffffffffffffffffffffffffffff), v928
    0x93f: v93f = EQ v93e, v927
    0x940: v940 = ISZERO v93f
    0x941: v941 = ISZERO v940
    0x942: v942(0x94a) = CONST 
    0x945: JUMPI v942(0x94a), v941

    Begin block 0x946
    prev=[0x8ef], succ=[]
    =================================
    0x946: v946(0x0) = CONST 
    0x949: REVERT v946(0x0), v946(0x0)

    Begin block 0x94a
    prev=[0x8ef], succ=[0x1c2]
    =================================
    0x94c: v94c(0x3) = CONST 
    0x94e: v94e(0x0) = CONST 
    0x950: v950(0x100) = CONST 
    0x953: v953(0x1) = EXP v950(0x100), v94e(0x0)
    0x955: v955 = SLOAD v94c(0x3)
    0x957: v957(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x96c: v96c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v957(0xffffffffffffffffffffffffffffffffffffffff), v953(0x1)
    0x96d: v96d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v96c(0xffffffffffffffffffffffffffffffffffffffff)
    0x96e: v96e = AND v96d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v955
    0x971: v971(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x986: v986 = AND v971(0xffffffffffffffffffffffffffffffffffffffff), v1b2
    0x987: v987 = MUL v986, v953(0x1)
    0x988: v988 = OR v987, v96e
    0x98a: SSTORE v94c(0x3), v988
    0x98d: JUMP v18f(0x1c2)

    Begin block 0x1c2
    prev=[0x94a], succ=[]
    =================================
    0x1c3: STOP 

}

function buyPrice()() public {
    Begin block 0x1c4
    prev=[], succ=[0x1cc, 0x1d0]
    =================================
    0x1c5: v1c5 = CALLVALUE 
    0x1c7: v1c7 = ISZERO v1c5
    0x1c8: v1c8(0x1d0) = CONST 
    0x1cb: JUMPI v1c8(0x1d0), v1c7

    Begin block 0x1cc
    prev=[0x1c4], succ=[]
    =================================
    0x1cc: v1cc(0x0) = CONST 
    0x1cf: REVERT v1cc(0x0), v1cc(0x0)

    Begin block 0x1d0
    prev=[0x1c4], succ=[0x98e]
    =================================
    0x1d2: v1d2(0x1d9) = CONST 
    0x1d5: v1d5(0x98e) = CONST 
    0x1d8: JUMP v1d5(0x98e)

    Begin block 0x98e
    prev=[0x1d0], succ=[0x1d9]
    =================================
    0x98f: v98f(0x1) = CONST 
    0x991: v991 = SLOAD v98f(0x1)
    0x993: JUMP v1d2(0x1d9)

    Begin block 0x1d9
    prev=[0x98e], succ=[]
    =================================
    0x1da: v1da(0x40) = CONST 
    0x1dc: v1dc = MLOAD v1da(0x40)
    0x1e0: MSTORE v1dc, v991
    0x1e1: v1e1(0x20) = CONST 
    0x1e3: v1e3 = ADD v1e1(0x20), v1dc
    0x1e7: v1e7(0x40) = CONST 
    0x1e9: v1e9 = MLOAD v1e7(0x40)
    0x1ec: v1ec = SUB v1e3, v1e9
    0x1ee: RETURN v1e9, v1ec

}

function owner()() public {
    Begin block 0x1ef
    prev=[], succ=[0x1f7, 0x1fb]
    =================================
    0x1f0: v1f0 = CALLVALUE 
    0x1f2: v1f2 = ISZERO v1f0
    0x1f3: v1f3(0x1fb) = CONST 
    0x1f6: JUMPI v1f3(0x1fb), v1f2

    Begin block 0x1f7
    prev=[0x1ef], succ=[]
    =================================
    0x1f7: v1f7(0x0) = CONST 
    0x1fa: REVERT v1f7(0x0), v1f7(0x0)

    Begin block 0x1fb
    prev=[0x1ef], succ=[0x994]
    =================================
    0x1fd: v1fd(0x204) = CONST 
    0x200: v200(0x994) = CONST 
    0x203: JUMP v200(0x994)

    Begin block 0x994
    prev=[0x1fb], succ=[0x204]
    =================================
    0x995: v995(0x0) = CONST 
    0x999: v999 = SLOAD v995(0x0)
    0x99b: v99b(0x100) = CONST 
    0x99e: v99e(0x1) = EXP v99b(0x100), v995(0x0)
    0x9a0: v9a0 = DIV v999, v99e(0x1)
    0x9a1: v9a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b6: v9b6 = AND v9a1(0xffffffffffffffffffffffffffffffffffffffff), v9a0
    0x9b8: JUMP v1fd(0x204)

    Begin block 0x204
    prev=[0x994], succ=[]
    =================================
    0x205: v205(0x40) = CONST 
    0x207: v207 = MLOAD v205(0x40)
    0x20a: v20a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f: v21f = AND v20a(0xffffffffffffffffffffffffffffffffffffffff), v9b6
    0x220: v220(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x235: v235 = AND v220(0xffffffffffffffffffffffffffffffffffffffff), v21f
    0x237: MSTORE v207, v235
    0x238: v238(0x20) = CONST 
    0x23a: v23a = ADD v238(0x20), v207
    0x23e: v23e(0x40) = CONST 
    0x240: v240 = MLOAD v23e(0x40)
    0x243: v243 = SUB v23a, v240
    0x245: RETURN v240, v243

}

function sellTokens()() public {
    Begin block 0x246
    prev=[], succ=[0x24e]
    =================================
    0x247: v247(0x24e) = CONST 
    0x24a: v24a(0x35b) = CONST 
    0x24d: CALLPRIVATE v24a(0x35b), v247(0x24e)

    Begin block 0x24e
    prev=[0x246], succ=[]
    =================================
    0x24f: STOP 

}

function tokenAddress()() public {
    Begin block 0x250
    prev=[], succ=[0x258, 0x25c]
    =================================
    0x251: v251 = CALLVALUE 
    0x253: v253 = ISZERO v251
    0x254: v254(0x25c) = CONST 
    0x257: JUMPI v254(0x25c), v253

    Begin block 0x258
    prev=[0x250], succ=[]
    =================================
    0x258: v258(0x0) = CONST 
    0x25b: REVERT v258(0x0), v258(0x0)

    Begin block 0x25c
    prev=[0x250], succ=[0x9b9]
    =================================
    0x25e: v25e(0x265) = CONST 
    0x261: v261(0x9b9) = CONST 
    0x264: JUMP v261(0x9b9)

    Begin block 0x9b9
    prev=[0x25c], succ=[0x265]
    =================================
    0x9ba: v9ba(0x3) = CONST 
    0x9bc: v9bc(0x0) = CONST 
    0x9bf: v9bf = SLOAD v9ba(0x3)
    0x9c1: v9c1(0x100) = CONST 
    0x9c4: v9c4(0x1) = EXP v9c1(0x100), v9bc(0x0)
    0x9c6: v9c6 = DIV v9bf, v9c4(0x1)
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9dc: v9dc = AND v9c7(0xffffffffffffffffffffffffffffffffffffffff), v9c6
    0x9de: JUMP v25e(0x265)

    Begin block 0x265
    prev=[0x9b9], succ=[]
    =================================
    0x266: v266(0x40) = CONST 
    0x268: v268 = MLOAD v266(0x40)
    0x26b: v26b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x280: v280 = AND v26b(0xffffffffffffffffffffffffffffffffffffffff), v9dc
    0x281: v281(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x296: v296 = AND v281(0xffffffffffffffffffffffffffffffffffffffff), v280
    0x298: MSTORE v268, v296
    0x299: v299(0x20) = CONST 
    0x29b: v29b = ADD v299(0x20), v268
    0x29f: v29f(0x40) = CONST 
    0x2a1: v2a1 = MLOAD v29f(0x40)
    0x2a4: v2a4 = SUB v29b, v2a1
    0x2a6: RETURN v2a1, v2a4

}

function killMe()() public {
    Begin block 0x2a7
    prev=[], succ=[0x2af, 0x2b3]
    =================================
    0x2a8: v2a8 = CALLVALUE 
    0x2aa: v2aa = ISZERO v2a8
    0x2ab: v2ab(0x2b3) = CONST 
    0x2ae: JUMPI v2ab(0x2b3), v2aa

    Begin block 0x2af
    prev=[0x2a7], succ=[]
    =================================
    0x2af: v2af(0x0) = CONST 
    0x2b2: REVERT v2af(0x0), v2af(0x0)

    Begin block 0x2b3
    prev=[0x2a7], succ=[0x9df]
    =================================
    0x2b5: v2b5(0x2bc) = CONST 
    0x2b8: v2b8(0x9df) = CONST 
    0x2bb: JUMP v2b8(0x9df)

    Begin block 0x9df
    prev=[0x2b3], succ=[0xa39, 0xa3d]
    =================================
    0x9e0: v9e0(0x0) = CONST 
    0x9e3: v9e3(0x0) = CONST 
    0x9e7: v9e7 = SLOAD v9e3(0x0)
    0x9e9: v9e9(0x100) = CONST 
    0x9ec: v9ec(0x1) = EXP v9e9(0x100), v9e3(0x0)
    0x9ee: v9ee = DIV v9e7, v9ec(0x1)
    0x9ef: v9ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa04: va04 = AND v9ef(0xffffffffffffffffffffffffffffffffffffffff), v9ee
    0xa05: va05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1a: va1a = AND va05(0xffffffffffffffffffffffffffffffffffffffff), va04
    0xa1b: va1b = CALLER 
    0xa1c: va1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa31: va31 = AND va1c(0xffffffffffffffffffffffffffffffffffffffff), va1b
    0xa32: va32 = EQ va31, va1a
    0xa33: va33 = ISZERO va32
    0xa34: va34 = ISZERO va33
    0xa35: va35(0xa3d) = CONST 
    0xa38: JUMPI va35(0xa3d), va34

    Begin block 0xa39
    prev=[0x9df], succ=[]
    =================================
    0xa39: va39(0x0) = CONST 
    0xa3c: REVERT va39(0x0), va39(0x0)

    Begin block 0xa3d
    prev=[0x9df], succ=[0xaf9, 0xafd]
    =================================
    0xa3e: va3e(0x3) = CONST 
    0xa40: va40(0x0) = CONST 
    0xa43: va43 = SLOAD va3e(0x3)
    0xa45: va45(0x100) = CONST 
    0xa48: va48(0x1) = EXP va45(0x100), va40(0x0)
    0xa4a: va4a = DIV va43, va48(0x1)
    0xa4b: va4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa60: va60 = AND va4b(0xffffffffffffffffffffffffffffffffffffffff), va4a
    0xa64: va64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa79: va79 = AND va64(0xffffffffffffffffffffffffffffffffffffffff), va60
    0xa7a: va7a(0x70a08231) = CONST 
    0xa7f: va7f = ADDRESS 
    0xa80: va80(0x40) = CONST 
    0xa82: va82 = MLOAD va80(0x40)
    0xa84: va84(0xffffffff) = CONST 
    0xa89: va89(0x70a08231) = AND va84(0xffffffff), va7a(0x70a08231)
    0xa8a: va8a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xaa8: vaa8(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL va8a(0x100000000000000000000000000000000000000000000000000000000), va89(0x70a08231)
    0xaaa: MSTORE va82, vaa8(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xaab: vaab(0x4) = CONST 
    0xaad: vaad = ADD vaab(0x4), va82
    0xab0: vab0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xac5: vac5 = AND vab0(0xffffffffffffffffffffffffffffffffffffffff), va7f
    0xac6: vac6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadb: vadb = AND vac6(0xffffffffffffffffffffffffffffffffffffffff), vac5
    0xadd: MSTORE vaad, vadb
    0xade: vade(0x20) = CONST 
    0xae0: vae0 = ADD vade(0x20), vaad
    0xae4: vae4(0x20) = CONST 
    0xae6: vae6(0x40) = CONST 
    0xae8: vae8 = MLOAD vae6(0x40)
    0xaeb: vaeb = SUB vae0, vae8
    0xaed: vaed(0x0) = CONST 
    0xaf1: vaf1 = EXTCODESIZE va79
    0xaf2: vaf2 = ISZERO vaf1
    0xaf4: vaf4 = ISZERO vaf2
    0xaf5: vaf5(0xafd) = CONST 
    0xaf8: JUMPI vaf5(0xafd), vaf4

    Begin block 0xaf9
    prev=[0xa3d], succ=[]
    =================================
    0xaf9: vaf9(0x0) = CONST 
    0xafc: REVERT vaf9(0x0), vaf9(0x0)

    Begin block 0xafd
    prev=[0xa3d], succ=[0xb08, 0xb11]
    =================================
    0xaff: vaff = GAS 
    0xb00: vb00 = CALL vaff, va79, vaed(0x0), vae8, vaeb, vae8, vae4(0x20)
    0xb01: vb01 = ISZERO vb00
    0xb03: vb03 = ISZERO vb01
    0xb04: vb04(0xb11) = CONST 
    0xb07: JUMPI vb04(0xb11), vb03

    Begin block 0xb08
    prev=[0xafd], succ=[]
    =================================
    0xb08: vb08 = RETURNDATASIZE 
    0xb09: vb09(0x0) = CONST 
    0xb0c: RETURNDATACOPY vb09(0x0), vb09(0x0), vb08
    0xb0d: vb0d = RETURNDATASIZE 
    0xb0e: vb0e(0x0) = CONST 
    0xb10: REVERT vb0e(0x0), vb0d

    Begin block 0xb11
    prev=[0xafd], succ=[0xb23, 0xb27]
    =================================
    0xb16: vb16(0x40) = CONST 
    0xb18: vb18 = MLOAD vb16(0x40)
    0xb19: vb19 = RETURNDATASIZE 
    0xb1a: vb1a(0x20) = CONST 
    0xb1d: vb1d = LT vb19, vb1a(0x20)
    0xb1e: vb1e = ISZERO vb1d
    0xb1f: vb1f(0xb27) = CONST 
    0xb22: JUMPI vb1f(0xb27), vb1e

    Begin block 0xb23
    prev=[0xb11], succ=[]
    =================================
    0xb23: vb23(0x0) = CONST 
    0xb26: REVERT vb23(0x0), vb23(0x0)

    Begin block 0xb27
    prev=[0xb11], succ=[0xbd9, 0xbdd]
    =================================
    0xb29: vb29 = ADD vb18, vb19
    0xb2d: vb2d = MLOAD vb18
    0xb2f: vb2f(0x20) = CONST 
    0xb31: vb31 = ADD vb2f(0x20), vb18
    0xb3c: vb3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb51: vb51 = AND vb3c(0xffffffffffffffffffffffffffffffffffffffff), va60
    0xb52: vb52(0xa9059cbb) = CONST 
    0xb57: vb57 = CALLER 
    0xb59: vb59(0x40) = CONST 
    0xb5b: vb5b = MLOAD vb59(0x40)
    0xb5d: vb5d(0xffffffff) = CONST 
    0xb62: vb62(0xa9059cbb) = AND vb5d(0xffffffff), vb52(0xa9059cbb)
    0xb63: vb63(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xb81: vb81(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vb63(0x100000000000000000000000000000000000000000000000000000000), vb62(0xa9059cbb)
    0xb83: MSTORE vb5b, vb81(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xb84: vb84(0x4) = CONST 
    0xb86: vb86 = ADD vb84(0x4), vb5b
    0xb89: vb89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9e: vb9e = AND vb89(0xffffffffffffffffffffffffffffffffffffffff), vb57
    0xb9f: vb9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb4: vbb4 = AND vb9f(0xffffffffffffffffffffffffffffffffffffffff), vb9e
    0xbb6: MSTORE vb86, vbb4
    0xbb7: vbb7(0x20) = CONST 
    0xbb9: vbb9 = ADD vbb7(0x20), vb86
    0xbbc: MSTORE vbb9, vb2d
    0xbbd: vbbd(0x20) = CONST 
    0xbbf: vbbf = ADD vbbd(0x20), vbb9
    0xbc4: vbc4(0x20) = CONST 
    0xbc6: vbc6(0x40) = CONST 
    0xbc8: vbc8 = MLOAD vbc6(0x40)
    0xbcb: vbcb = SUB vbbf, vbc8
    0xbcd: vbcd(0x0) = CONST 
    0xbd1: vbd1 = EXTCODESIZE vb51
    0xbd2: vbd2 = ISZERO vbd1
    0xbd4: vbd4 = ISZERO vbd2
    0xbd5: vbd5(0xbdd) = CONST 
    0xbd8: JUMPI vbd5(0xbdd), vbd4

    Begin block 0xbd9
    prev=[0xb27], succ=[]
    =================================
    0xbd9: vbd9(0x0) = CONST 
    0xbdc: REVERT vbd9(0x0), vbd9(0x0)

    Begin block 0xbdd
    prev=[0xb27], succ=[0xbe8, 0xbf1]
    =================================
    0xbdf: vbdf = GAS 
    0xbe0: vbe0 = CALL vbdf, vb51, vbcd(0x0), vbc8, vbcb, vbc8, vbc4(0x20)
    0xbe1: vbe1 = ISZERO vbe0
    0xbe3: vbe3 = ISZERO vbe1
    0xbe4: vbe4(0xbf1) = CONST 
    0xbe7: JUMPI vbe4(0xbf1), vbe3

    Begin block 0xbe8
    prev=[0xbdd], succ=[]
    =================================
    0xbe8: vbe8 = RETURNDATASIZE 
    0xbe9: vbe9(0x0) = CONST 
    0xbec: RETURNDATACOPY vbe9(0x0), vbe9(0x0), vbe8
    0xbed: vbed = RETURNDATASIZE 
    0xbee: vbee(0x0) = CONST 
    0xbf0: REVERT vbee(0x0), vbed

    Begin block 0xbf1
    prev=[0xbdd], succ=[0xc03, 0xc07]
    =================================
    0xbf6: vbf6(0x40) = CONST 
    0xbf8: vbf8 = MLOAD vbf6(0x40)
    0xbf9: vbf9 = RETURNDATASIZE 
    0xbfa: vbfa(0x20) = CONST 
    0xbfd: vbfd = LT vbf9, vbfa(0x20)
    0xbfe: vbfe = ISZERO vbfd
    0xbff: vbff(0xc07) = CONST 
    0xc02: JUMPI vbff(0xc07), vbfe

    Begin block 0xc03
    prev=[0xbf1], succ=[]
    =================================
    0xc03: vc03(0x0) = CONST 
    0xc06: REVERT vc03(0x0), vc03(0x0)

    Begin block 0xc07
    prev=[0xbf1], succ=[0xc6d, 0xc76]
    =================================
    0xc09: vc09 = ADD vbf8, vbf9
    0xc0d: vc0d = MLOAD vbf8
    0xc0f: vc0f(0x20) = CONST 
    0xc11: vc11 = ADD vc0f(0x20), vbf8
    0xc1a: vc1a = CALLER 
    0xc1b: vc1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc30: vc30 = AND vc1b(0xffffffffffffffffffffffffffffffffffffffff), vc1a
    0xc31: vc31(0x8fc) = CONST 
    0xc34: vc34 = ADDRESS 
    0xc35: vc35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4a: vc4a = AND vc35(0xffffffffffffffffffffffffffffffffffffffff), vc34
    0xc4b: vc4b = BALANCE vc4a
    0xc4e: vc4e = ISZERO vc4b
    0xc4f: vc4f = MUL vc4e, vc31(0x8fc)
    0xc51: vc51(0x40) = CONST 
    0xc53: vc53 = MLOAD vc51(0x40)
    0xc54: vc54(0x0) = CONST 
    0xc56: vc56(0x40) = CONST 
    0xc58: vc58 = MLOAD vc56(0x40)
    0xc5b: vc5b = SUB vc53, vc58
    0xc60: vc60 = CALL vc4f, vc30, vc4b, vc58, vc5b, vc58, vc54(0x0)
    0xc66: vc66 = ISZERO vc60
    0xc68: vc68 = ISZERO vc66
    0xc69: vc69(0xc76) = CONST 
    0xc6c: JUMPI vc69(0xc76), vc68

    Begin block 0xc6d
    prev=[0xc07], succ=[]
    =================================
    0xc6d: vc6d = RETURNDATASIZE 
    0xc6e: vc6e(0x0) = CONST 
    0xc71: RETURNDATACOPY vc6e(0x0), vc6e(0x0), vc6d
    0xc72: vc72 = RETURNDATASIZE 
    0xc73: vc73(0x0) = CONST 
    0xc75: REVERT vc73(0x0), vc72

    Begin block 0xc76
    prev=[0xc07], succ=[]
    =================================
    0xc78: vc78(0x0) = CONST 
    0xc7c: vc7c = SLOAD vc78(0x0)
    0xc7e: vc7e(0x100) = CONST 
    0xc81: vc81(0x1) = EXP vc7e(0x100), vc78(0x0)
    0xc83: vc83 = DIV vc7c, vc81(0x1)
    0xc84: vc84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc99: vc99 = AND vc84(0xffffffffffffffffffffffffffffffffffffffff), vc83
    0xc9a: vc9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcaf: vcaf = AND vc9a(0xffffffffffffffffffffffffffffffffffffffff), vc99
    0xcb0: SELFDESTRUCT vcaf

}

function getTokens(uint256)() public {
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
    prev=[0x2be], succ=[0xcb1]
    =================================
    0x2cc: v2cc(0x2e9) = CONST 
    0x2cf: v2cf(0x4) = CONST 
    0x2d2: v2d2 = CALLDATASIZE 
    0x2d3: v2d3 = SUB v2d2, v2cf(0x4)
    0x2d5: v2d5 = ADD v2cf(0x4), v2d3
    0x2d9: v2d9 = CALLDATALOAD v2cf(0x4)
    0x2db: v2db(0x20) = CONST 
    0x2dd: v2dd(0x24) = ADD v2db(0x20), v2cf(0x4)
    0x2e5: v2e5(0xcb1) = CONST 
    0x2e8: JUMP v2e5(0xcb1)

    Begin block 0xcb1
    prev=[0x2ca], succ=[0xd0a, 0xd0e]
    =================================
    0xcb2: vcb2(0x0) = CONST 
    0xcb5: vcb5(0x0) = CONST 
    0xcb8: vcb8 = SLOAD vcb2(0x0)
    0xcba: vcba(0x100) = CONST 
    0xcbd: vcbd(0x1) = EXP vcba(0x100), vcb5(0x0)
    0xcbf: vcbf = DIV vcb8, vcbd(0x1)
    0xcc0: vcc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd5: vcd5 = AND vcc0(0xffffffffffffffffffffffffffffffffffffffff), vcbf
    0xcd6: vcd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xceb: vceb = AND vcd6(0xffffffffffffffffffffffffffffffffffffffff), vcd5
    0xcec: vcec = CALLER 
    0xced: vced(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd02: vd02 = AND vced(0xffffffffffffffffffffffffffffffffffffffff), vcec
    0xd03: vd03 = EQ vd02, vceb
    0xd04: vd04 = ISZERO vd03
    0xd05: vd05 = ISZERO vd04
    0xd06: vd06(0xd0e) = CONST 
    0xd09: JUMPI vd06(0xd0e), vd05

    Begin block 0xd0a
    prev=[0xcb1], succ=[]
    =================================
    0xd0a: vd0a(0x0) = CONST 
    0xd0d: REVERT vd0a(0x0), vd0a(0x0)

    Begin block 0xd0e
    prev=[0xcb1], succ=[0xdd2, 0xdd6]
    =================================
    0xd0f: vd0f(0x3) = CONST 
    0xd11: vd11(0x0) = CONST 
    0xd14: vd14 = SLOAD vd0f(0x3)
    0xd16: vd16(0x100) = CONST 
    0xd19: vd19(0x1) = EXP vd16(0x100), vd11(0x0)
    0xd1b: vd1b = DIV vd14, vd19(0x1)
    0xd1c: vd1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd31: vd31 = AND vd1c(0xffffffffffffffffffffffffffffffffffffffff), vd1b
    0xd35: vd35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd4a: vd4a = AND vd35(0xffffffffffffffffffffffffffffffffffffffff), vd31
    0xd4b: vd4b(0xa9059cbb) = CONST 
    0xd50: vd50 = CALLER 
    0xd52: vd52(0x40) = CONST 
    0xd54: vd54 = MLOAD vd52(0x40)
    0xd56: vd56(0xffffffff) = CONST 
    0xd5b: vd5b(0xa9059cbb) = AND vd56(0xffffffff), vd4b(0xa9059cbb)
    0xd5c: vd5c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd7a: vd7a(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vd5c(0x100000000000000000000000000000000000000000000000000000000), vd5b(0xa9059cbb)
    0xd7c: MSTORE vd54, vd7a(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xd7d: vd7d(0x4) = CONST 
    0xd7f: vd7f = ADD vd7d(0x4), vd54
    0xd82: vd82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd97: vd97 = AND vd82(0xffffffffffffffffffffffffffffffffffffffff), vd50
    0xd98: vd98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdad: vdad = AND vd98(0xffffffffffffffffffffffffffffffffffffffff), vd97
    0xdaf: MSTORE vd7f, vdad
    0xdb0: vdb0(0x20) = CONST 
    0xdb2: vdb2 = ADD vdb0(0x20), vd7f
    0xdb5: MSTORE vdb2, v2d9
    0xdb6: vdb6(0x20) = CONST 
    0xdb8: vdb8 = ADD vdb6(0x20), vdb2
    0xdbd: vdbd(0x20) = CONST 
    0xdbf: vdbf(0x40) = CONST 
    0xdc1: vdc1 = MLOAD vdbf(0x40)
    0xdc4: vdc4 = SUB vdb8, vdc1
    0xdc6: vdc6(0x0) = CONST 
    0xdca: vdca = EXTCODESIZE vd4a
    0xdcb: vdcb = ISZERO vdca
    0xdcd: vdcd = ISZERO vdcb
    0xdce: vdce(0xdd6) = CONST 
    0xdd1: JUMPI vdce(0xdd6), vdcd

    Begin block 0xdd2
    prev=[0xd0e], succ=[]
    =================================
    0xdd2: vdd2(0x0) = CONST 
    0xdd5: REVERT vdd2(0x0), vdd2(0x0)

    Begin block 0xdd6
    prev=[0xd0e], succ=[0xde1, 0xdea]
    =================================
    0xdd8: vdd8 = GAS 
    0xdd9: vdd9 = CALL vdd8, vd4a, vdc6(0x0), vdc1, vdc4, vdc1, vdbd(0x20)
    0xdda: vdda = ISZERO vdd9
    0xddc: vddc = ISZERO vdda
    0xddd: vddd(0xdea) = CONST 
    0xde0: JUMPI vddd(0xdea), vddc

    Begin block 0xde1
    prev=[0xdd6], succ=[]
    =================================
    0xde1: vde1 = RETURNDATASIZE 
    0xde2: vde2(0x0) = CONST 
    0xde5: RETURNDATACOPY vde2(0x0), vde2(0x0), vde1
    0xde6: vde6 = RETURNDATASIZE 
    0xde7: vde7(0x0) = CONST 
    0xde9: REVERT vde7(0x0), vde6

    Begin block 0xdea
    prev=[0xdd6], succ=[0xdfc, 0xe00]
    =================================
    0xdef: vdef(0x40) = CONST 
    0xdf1: vdf1 = MLOAD vdef(0x40)
    0xdf2: vdf2 = RETURNDATASIZE 
    0xdf3: vdf3(0x20) = CONST 
    0xdf6: vdf6 = LT vdf2, vdf3(0x20)
    0xdf7: vdf7 = ISZERO vdf6
    0xdf8: vdf8(0xe00) = CONST 
    0xdfb: JUMPI vdf8(0xe00), vdf7

    Begin block 0xdfc
    prev=[0xdea], succ=[]
    =================================
    0xdfc: vdfc(0x0) = CONST 
    0xdff: REVERT vdfc(0x0), vdfc(0x0)

    Begin block 0xe00
    prev=[0xdea], succ=[0x2e9]
    =================================
    0xe02: ve02 = ADD vdf1, vdf2
    0xe06: ve06 = MLOAD vdf1
    0xe08: ve08(0x20) = CONST 
    0xe0a: ve0a = ADD ve08(0x20), vdf1
    0xe15: JUMP v2cc(0x2e9)

    Begin block 0x2e9
    prev=[0xe00], succ=[]
    =================================
    0x2ea: STOP 

}

function transferOwnership(address)() public {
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
    prev=[0x2eb], succ=[0xe16]
    =================================
    0x2f9: v2f9(0x32c) = CONST 
    0x2fc: v2fc(0x4) = CONST 
    0x2ff: v2ff = CALLDATASIZE 
    0x300: v300 = SUB v2ff, v2fc(0x4)
    0x302: v302 = ADD v2fc(0x4), v300
    0x306: v306 = CALLDATALOAD v2fc(0x4)
    0x307: v307(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31c: v31c = AND v307(0xffffffffffffffffffffffffffffffffffffffff), v306
    0x31e: v31e(0x20) = CONST 
    0x320: v320(0x24) = ADD v31e(0x20), v2fc(0x4)
    0x328: v328(0xe16) = CONST 
    0x32b: JUMP v328(0xe16)

    Begin block 0xe16
    prev=[0x2f7], succ=[0xe6d, 0xe71]
    =================================
    0xe17: ve17(0x0) = CONST 
    0xe1b: ve1b = SLOAD ve17(0x0)
    0xe1d: ve1d(0x100) = CONST 
    0xe20: ve20(0x1) = EXP ve1d(0x100), ve17(0x0)
    0xe22: ve22 = DIV ve1b, ve20(0x1)
    0xe23: ve23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe38: ve38 = AND ve23(0xffffffffffffffffffffffffffffffffffffffff), ve22
    0xe39: ve39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4e: ve4e = AND ve39(0xffffffffffffffffffffffffffffffffffffffff), ve38
    0xe4f: ve4f = CALLER 
    0xe50: ve50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe65: ve65 = AND ve50(0xffffffffffffffffffffffffffffffffffffffff), ve4f
    0xe66: ve66 = EQ ve65, ve4e
    0xe67: ve67 = ISZERO ve66
    0xe68: ve68 = ISZERO ve67
    0xe69: ve69(0xe71) = CONST 
    0xe6c: JUMPI ve69(0xe71), ve68

    Begin block 0xe6d
    prev=[0xe16], succ=[]
    =================================
    0xe6d: ve6d(0x0) = CONST 
    0xe70: REVERT ve6d(0x0), ve6d(0x0)

    Begin block 0xe71
    prev=[0xe16], succ=[0xea9, 0xead]
    =================================
    0xe72: ve72(0x0) = CONST 
    0xe74: ve74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe89: ve89(0x0) = AND ve74(0xffffffffffffffffffffffffffffffffffffffff), ve72(0x0)
    0xe8b: ve8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea0: vea0 = AND ve8b(0xffffffffffffffffffffffffffffffffffffffff), v31c
    0xea1: vea1 = EQ vea0, ve89(0x0)
    0xea2: vea2 = ISZERO vea1
    0xea3: vea3 = ISZERO vea2
    0xea4: vea4 = ISZERO vea3
    0xea5: vea5(0xead) = CONST 
    0xea8: JUMPI vea5(0xead), vea4

    Begin block 0xea9
    prev=[0xe71], succ=[]
    =================================
    0xea9: vea9(0x0) = CONST 
    0xeac: REVERT vea9(0x0), vea9(0x0)

    Begin block 0xead
    prev=[0xe71], succ=[0x32c]
    =================================
    0xeaf: veaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec4: vec4 = AND veaf(0xffffffffffffffffffffffffffffffffffffffff), v31c
    0xec5: vec5(0x0) = CONST 
    0xec9: vec9 = SLOAD vec5(0x0)
    0xecb: vecb(0x100) = CONST 
    0xece: vece(0x1) = EXP vecb(0x100), vec5(0x0)
    0xed0: ved0 = DIV vec9, vece(0x1)
    0xed1: ved1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee6: vee6 = AND ved1(0xffffffffffffffffffffffffffffffffffffffff), ved0
    0xee7: vee7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefc: vefc = AND vee7(0xffffffffffffffffffffffffffffffffffffffff), vee6
    0xefd: vefd(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xf1e: vf1e(0x40) = CONST 
    0xf20: vf20 = MLOAD vf1e(0x40)
    0xf21: vf21(0x40) = CONST 
    0xf23: vf23 = MLOAD vf21(0x40)
    0xf26: vf26 = SUB vf20, vf23
    0xf28: LOG3 vf23, vf26, vefd(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vefc, vec4
    0xf2a: vf2a(0x0) = CONST 
    0xf2d: vf2d(0x100) = CONST 
    0xf30: vf30(0x1) = EXP vf2d(0x100), vf2a(0x0)
    0xf32: vf32 = SLOAD vf2a(0x0)
    0xf34: vf34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf49: vf49(0xffffffffffffffffffffffffffffffffffffffff) = MUL vf34(0xffffffffffffffffffffffffffffffffffffffff), vf30(0x1)
    0xf4a: vf4a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vf49(0xffffffffffffffffffffffffffffffffffffffff)
    0xf4b: vf4b = AND vf4a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vf32
    0xf4e: vf4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf63: vf63 = AND vf4e(0xffffffffffffffffffffffffffffffffffffffff), v31c
    0xf64: vf64 = MUL vf63, vf30(0x1)
    0xf65: vf65 = OR vf64, vf4b
    0xf67: SSTORE vf2a(0x0), vf65
    0xf6a: JUMP v2f9(0x32c)

    Begin block 0x32c
    prev=[0xead], succ=[]
    =================================
    0x32d: STOP 

}

function setSellPrice(uint256)() public {
    Begin block 0x32e
    prev=[], succ=[0x336, 0x33a]
    =================================
    0x32f: v32f = CALLVALUE 
    0x331: v331 = ISZERO v32f
    0x332: v332(0x33a) = CONST 
    0x335: JUMPI v332(0x33a), v331

    Begin block 0x336
    prev=[0x32e], succ=[]
    =================================
    0x336: v336(0x0) = CONST 
    0x339: REVERT v336(0x0), v336(0x0)

    Begin block 0x33a
    prev=[0x32e], succ=[0xf6b]
    =================================
    0x33c: v33c(0x359) = CONST 
    0x33f: v33f(0x4) = CONST 
    0x342: v342 = CALLDATASIZE 
    0x343: v343 = SUB v342, v33f(0x4)
    0x345: v345 = ADD v33f(0x4), v343
    0x349: v349 = CALLDATALOAD v33f(0x4)
    0x34b: v34b(0x20) = CONST 
    0x34d: v34d(0x24) = ADD v34b(0x20), v33f(0x4)
    0x355: v355(0xf6b) = CONST 
    0x358: JUMP v355(0xf6b)

    Begin block 0xf6b
    prev=[0x33a], succ=[0xfc2, 0xfc6]
    =================================
    0xf6c: vf6c(0x0) = CONST 
    0xf70: vf70 = SLOAD vf6c(0x0)
    0xf72: vf72(0x100) = CONST 
    0xf75: vf75(0x1) = EXP vf72(0x100), vf6c(0x0)
    0xf77: vf77 = DIV vf70, vf75(0x1)
    0xf78: vf78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8d: vf8d = AND vf78(0xffffffffffffffffffffffffffffffffffffffff), vf77
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa3: vfa3 = AND vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf8d
    0xfa4: vfa4 = CALLER 
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfba: vfba = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vfa4
    0xfbb: vfbb = EQ vfba, vfa3
    0xfbc: vfbc = ISZERO vfbb
    0xfbd: vfbd = ISZERO vfbc
    0xfbe: vfbe(0xfc6) = CONST 
    0xfc1: JUMPI vfbe(0xfc6), vfbd

    Begin block 0xfc2
    prev=[0xf6b], succ=[]
    =================================
    0xfc2: vfc2(0x0) = CONST 
    0xfc5: REVERT vfc2(0x0), vfc2(0x0)

    Begin block 0xfc6
    prev=[0xf6b], succ=[0x359]
    =================================
    0xfc8: vfc8(0x2) = CONST 
    0xfcc: SSTORE vfc8(0x2), v349
    0xfcf: JUMP v33c(0x359)

    Begin block 0x359
    prev=[0xfc6], succ=[]
    =================================
    0x35a: STOP 

}

function 0x35b(v35barg0) private {
    Begin block 0x35b
    prev=[], succ=[0x398]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: v35f(0x3) = CONST 
    0x361: v361(0x0) = CONST 
    0x364: v364 = SLOAD v35f(0x3)
    0x366: v366(0x100) = CONST 
    0x369: v369(0x1) = EXP v366(0x100), v361(0x0)
    0x36b: v36b = DIV v364, v369(0x1)
    0x36c: v36c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x381: v381 = AND v36c(0xffffffffffffffffffffffffffffffffffffffff), v36b
    0x384: v384(0x398) = CONST 
    0x387: v387(0x2) = CONST 
    0x389: v389 = SLOAD v387(0x2)
    0x38a: v38a = CALLVALUE 
    0x38b: v38b(0xfd0) = CONST 
    0x391: v391(0xffffffff) = CONST 
    0x396: v396(0xfd0) = AND v391(0xffffffff), v38b(0xfd0)
    0x397: v397_0 = CALLPRIVATE v396(0xfd0), v389, v38a, v384(0x398)

    Begin block 0x398
    prev=[0x35b], succ=[0x3ae]
    =================================
    0x39b: v39b(0x3ae) = CONST 
    0x39e: v39e(0x64) = CONST 
    0x3a1: v3a1(0x100b) = CONST 
    0x3a7: v3a7(0xffffffff) = CONST 
    0x3ac: v3ac(0x100b) = AND v3a7(0xffffffff), v3a1(0x100b)
    0x3ad: v3ad_0 = CALLPRIVATE v3ac(0x100b), v39e(0x64), v397_0, v39b(0x3ae)

    Begin block 0x3ae
    prev=[0x398], succ=[0x448, 0x44c]
    =================================
    0x3b3: v3b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c8: v3c8 = AND v3b3(0xffffffffffffffffffffffffffffffffffffffff), v381
    0x3c9: v3c9(0x70a08231) = CONST 
    0x3ce: v3ce = ADDRESS 
    0x3cf: v3cf(0x40) = CONST 
    0x3d1: v3d1 = MLOAD v3cf(0x40)
    0x3d3: v3d3(0xffffffff) = CONST 
    0x3d8: v3d8(0x70a08231) = AND v3d3(0xffffffff), v3c9(0x70a08231)
    0x3d9: v3d9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x3f7: v3f7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v3d9(0x100000000000000000000000000000000000000000000000000000000), v3d8(0x70a08231)
    0x3f9: MSTORE v3d1, v3f7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3fa: v3fa(0x4) = CONST 
    0x3fc: v3fc = ADD v3fa(0x4), v3d1
    0x3ff: v3ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x414: v414 = AND v3ff(0xffffffffffffffffffffffffffffffffffffffff), v3ce
    0x415: v415(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42a: v42a = AND v415(0xffffffffffffffffffffffffffffffffffffffff), v414
    0x42c: MSTORE v3fc, v42a
    0x42d: v42d(0x20) = CONST 
    0x42f: v42f = ADD v42d(0x20), v3fc
    0x433: v433(0x20) = CONST 
    0x435: v435(0x40) = CONST 
    0x437: v437 = MLOAD v435(0x40)
    0x43a: v43a = SUB v42f, v437
    0x43c: v43c(0x0) = CONST 
    0x440: v440 = EXTCODESIZE v3c8
    0x441: v441 = ISZERO v440
    0x443: v443 = ISZERO v441
    0x444: v444(0x44c) = CONST 
    0x447: JUMPI v444(0x44c), v443

    Begin block 0x448
    prev=[0x3ae], succ=[]
    =================================
    0x448: v448(0x0) = CONST 
    0x44b: REVERT v448(0x0), v448(0x0)

    Begin block 0x44c
    prev=[0x3ae], succ=[0x457, 0x460]
    =================================
    0x44e: v44e = GAS 
    0x44f: v44f = CALL v44e, v3c8, v43c(0x0), v437, v43a, v437, v433(0x20)
    0x450: v450 = ISZERO v44f
    0x452: v452 = ISZERO v450
    0x453: v453(0x460) = CONST 
    0x456: JUMPI v453(0x460), v452

    Begin block 0x457
    prev=[0x44c], succ=[]
    =================================
    0x457: v457 = RETURNDATASIZE 
    0x458: v458(0x0) = CONST 
    0x45b: RETURNDATACOPY v458(0x0), v458(0x0), v457
    0x45c: v45c = RETURNDATASIZE 
    0x45d: v45d(0x0) = CONST 
    0x45f: REVERT v45d(0x0), v45c

    Begin block 0x460
    prev=[0x44c], succ=[0x472, 0x476]
    =================================
    0x465: v465(0x40) = CONST 
    0x467: v467 = MLOAD v465(0x40)
    0x468: v468 = RETURNDATASIZE 
    0x469: v469(0x20) = CONST 
    0x46c: v46c = LT v468, v469(0x20)
    0x46d: v46d = ISZERO v46c
    0x46e: v46e(0x476) = CONST 
    0x471: JUMPI v46e(0x476), v46d

    Begin block 0x472
    prev=[0x460], succ=[]
    =================================
    0x472: v472(0x0) = CONST 
    0x475: REVERT v472(0x0), v472(0x0)

    Begin block 0x476
    prev=[0x460], succ=[0x490, 0x494]
    =================================
    0x478: v478 = ADD v467, v468
    0x47c: v47c = MLOAD v467
    0x47e: v47e(0x20) = CONST 
    0x480: v480 = ADD v47e(0x20), v467
    0x488: v488 = LT v47c, v3ad_0
    0x489: v489 = ISZERO v488
    0x48a: v48a = ISZERO v489
    0x48b: v48b = ISZERO v48a
    0x48c: v48c(0x494) = CONST 
    0x48f: JUMPI v48c(0x494), v48b

    Begin block 0x490
    prev=[0x476], succ=[]
    =================================
    0x490: v490(0x0) = CONST 
    0x493: REVERT v490(0x0), v490(0x0)

    Begin block 0x494
    prev=[0x476], succ=[0x533, 0x537]
    =================================
    0x496: v496(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ab: v4ab = AND v496(0xffffffffffffffffffffffffffffffffffffffff), v381
    0x4ac: v4ac(0xa9059cbb) = CONST 
    0x4b1: v4b1 = CALLER 
    0x4b3: v4b3(0x40) = CONST 
    0x4b5: v4b5 = MLOAD v4b3(0x40)
    0x4b7: v4b7(0xffffffff) = CONST 
    0x4bc: v4bc(0xa9059cbb) = AND v4b7(0xffffffff), v4ac(0xa9059cbb)
    0x4bd: v4bd(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x4db: v4db(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v4bd(0x100000000000000000000000000000000000000000000000000000000), v4bc(0xa9059cbb)
    0x4dd: MSTORE v4b5, v4db(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x4de: v4de(0x4) = CONST 
    0x4e0: v4e0 = ADD v4de(0x4), v4b5
    0x4e3: v4e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4f8: v4f8 = AND v4e3(0xffffffffffffffffffffffffffffffffffffffff), v4b1
    0x4f9: v4f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50e: v50e = AND v4f9(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0x510: MSTORE v4e0, v50e
    0x511: v511(0x20) = CONST 
    0x513: v513 = ADD v511(0x20), v4e0
    0x516: MSTORE v513, v3ad_0
    0x517: v517(0x20) = CONST 
    0x519: v519 = ADD v517(0x20), v513
    0x51e: v51e(0x20) = CONST 
    0x520: v520(0x40) = CONST 
    0x522: v522 = MLOAD v520(0x40)
    0x525: v525 = SUB v519, v522
    0x527: v527(0x0) = CONST 
    0x52b: v52b = EXTCODESIZE v4ab
    0x52c: v52c = ISZERO v52b
    0x52e: v52e = ISZERO v52c
    0x52f: v52f(0x537) = CONST 
    0x532: JUMPI v52f(0x537), v52e

    Begin block 0x533
    prev=[0x494], succ=[]
    =================================
    0x533: v533(0x0) = CONST 
    0x536: REVERT v533(0x0), v533(0x0)

    Begin block 0x537
    prev=[0x494], succ=[0x542, 0x54b]
    =================================
    0x539: v539 = GAS 
    0x53a: v53a = CALL v539, v4ab, v527(0x0), v522, v525, v522, v51e(0x20)
    0x53b: v53b = ISZERO v53a
    0x53d: v53d = ISZERO v53b
    0x53e: v53e(0x54b) = CONST 
    0x541: JUMPI v53e(0x54b), v53d

    Begin block 0x542
    prev=[0x537], succ=[]
    =================================
    0x542: v542 = RETURNDATASIZE 
    0x543: v543(0x0) = CONST 
    0x546: RETURNDATACOPY v543(0x0), v543(0x0), v542
    0x547: v547 = RETURNDATASIZE 
    0x548: v548(0x0) = CONST 
    0x54a: REVERT v548(0x0), v547

    Begin block 0x54b
    prev=[0x537], succ=[0x55d, 0x561]
    =================================
    0x550: v550(0x40) = CONST 
    0x552: v552 = MLOAD v550(0x40)
    0x553: v553 = RETURNDATASIZE 
    0x554: v554(0x20) = CONST 
    0x557: v557 = LT v553, v554(0x20)
    0x558: v558 = ISZERO v557
    0x559: v559(0x561) = CONST 
    0x55c: JUMPI v559(0x561), v558

    Begin block 0x55d
    prev=[0x54b], succ=[]
    =================================
    0x55d: v55d(0x0) = CONST 
    0x560: REVERT v55d(0x0), v55d(0x0)

    Begin block 0x561
    prev=[0x54b], succ=[]
    =================================
    0x563: v563 = ADD v552, v553
    0x567: v567 = MLOAD v552
    0x569: v569(0x20) = CONST 
    0x56b: v56b = ADD v569(0x20), v552
    0x574: v574(0xbd99bec557de6fde8d37e6d49b3fa4ea5deea0250fd8fb6128a442c678621fe0) = CONST 
    0x595: v595 = CALLVALUE 
    0x597: v597(0x40) = CONST 
    0x599: v599 = MLOAD v597(0x40)
    0x59d: MSTORE v599, v595
    0x59e: v59e(0x20) = CONST 
    0x5a0: v5a0 = ADD v59e(0x20), v599
    0x5a3: MSTORE v5a0, v3ad_0
    0x5a4: v5a4(0x20) = CONST 
    0x5a6: v5a6 = ADD v5a4(0x20), v5a0
    0x5ab: v5ab(0x40) = CONST 
    0x5ad: v5ad = MLOAD v5ab(0x40)
    0x5b0: v5b0 = SUB v5a6, v5ad
    0x5b2: LOG1 v5ad, v5b0, v574(0xbd99bec557de6fde8d37e6d49b3fa4ea5deea0250fd8fb6128a442c678621fe0)
    0x5b5: RETURNPRIVATE v35barg0

}

function 0x5b6(v5b6arg0, v5b6arg1) private {
    Begin block 0x5b6
    prev=[], succ=[0x60d, 0x611]
    =================================
    0x5b7: v5b7(0x0) = CONST 
    0x5bb: v5bb = SLOAD v5b7(0x0)
    0x5bd: v5bd(0x100) = CONST 
    0x5c0: v5c0(0x1) = EXP v5bd(0x100), v5b7(0x0)
    0x5c2: v5c2 = DIV v5bb, v5c0(0x1)
    0x5c3: v5c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5d8: v5d8 = AND v5c3(0xffffffffffffffffffffffffffffffffffffffff), v5c2
    0x5d9: v5d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ee: v5ee = AND v5d9(0xffffffffffffffffffffffffffffffffffffffff), v5d8
    0x5ef: v5ef = CALLER 
    0x5f0: v5f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x605: v605 = AND v5f0(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x606: v606 = EQ v605, v5ee
    0x607: v607 = ISZERO v606
    0x608: v608 = ISZERO v607
    0x609: v609(0x611) = CONST 
    0x60c: JUMPI v609(0x611), v608

    Begin block 0x60d
    prev=[0x5b6], succ=[]
    =================================
    0x60d: v60d(0x0) = CONST 
    0x610: REVERT v60d(0x0), v60d(0x0)

    Begin block 0x611
    prev=[0x5b6], succ=[0x64e, 0x657]
    =================================
    0x612: v612 = CALLER 
    0x613: v613(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x628: v628 = AND v613(0xffffffffffffffffffffffffffffffffffffffff), v612
    0x629: v629(0x8fc) = CONST 
    0x62f: v62f = ISZERO v5b6arg0
    0x630: v630 = MUL v62f, v629(0x8fc)
    0x632: v632(0x40) = CONST 
    0x634: v634 = MLOAD v632(0x40)
    0x635: v635(0x0) = CONST 
    0x637: v637(0x40) = CONST 
    0x639: v639 = MLOAD v637(0x40)
    0x63c: v63c = SUB v634, v639
    0x641: v641 = CALL v630, v628, v5b6arg0, v639, v63c, v639, v635(0x0)
    0x647: v647 = ISZERO v641
    0x649: v649 = ISZERO v647
    0x64a: v64a(0x657) = CONST 
    0x64d: JUMPI v64a(0x657), v649

    Begin block 0x64e
    prev=[0x611], succ=[]
    =================================
    0x64e: v64e = RETURNDATASIZE 
    0x64f: v64f(0x0) = CONST 
    0x652: RETURNDATACOPY v64f(0x0), v64f(0x0), v64e
    0x653: v653 = RETURNDATASIZE 
    0x654: v654(0x0) = CONST 
    0x656: REVERT v654(0x0), v653

    Begin block 0x657
    prev=[0x611], succ=[]
    =================================
    0x65a: RETURNPRIVATE v5b6arg1

}

function fallback()() public {
    Begin block 0xc5
    prev=[], succ=[0xcd]
    =================================
    0xc6: vc6(0xcd) = CONST 
    0xc9: vc9(0x35b) = CONST 
    0xcc: CALLPRIVATE vc9(0x35b), vc6(0xcd)

    Begin block 0xcd
    prev=[0xc5], succ=[]
    =================================
    0xce: STOP 

}

function getBalance(uint256)() public {
    Begin block 0xcf
    prev=[], succ=[0xd7, 0xdb]
    =================================
    0xd0: vd0 = CALLVALUE 
    0xd2: vd2 = ISZERO vd0
    0xd3: vd3(0xdb) = CONST 
    0xd6: JUMPI vd3(0xdb), vd2

    Begin block 0xd7
    prev=[0xcf], succ=[]
    =================================
    0xd7: vd7(0x0) = CONST 
    0xda: REVERT vd7(0x0), vd7(0x0)

    Begin block 0xdb
    prev=[0xcf], succ=[0xfa]
    =================================
    0xdd: vdd(0xfa) = CONST 
    0xe0: ve0(0x4) = CONST 
    0xe3: ve3 = CALLDATASIZE 
    0xe4: ve4 = SUB ve3, ve0(0x4)
    0xe6: ve6 = ADD ve0(0x4), ve4
    0xea: vea = CALLDATALOAD ve0(0x4)
    0xec: vec(0x20) = CONST 
    0xee: vee(0x24) = ADD vec(0x20), ve0(0x4)
    0xf6: vf6(0x5b6) = CONST 
    0xf9: CALLPRIVATE vf6(0x5b6), vea, vdd(0xfa)

    Begin block 0xfa
    prev=[0xdb], succ=[]
    =================================
    0xfb: STOP 

}

function buyTokens(uint256)() public {
    Begin block 0xfc
    prev=[], succ=[0x104, 0x108]
    =================================
    0xfd: vfd = CALLVALUE 
    0xff: vff = ISZERO vfd
    0x100: v100(0x108) = CONST 
    0x103: JUMPI v100(0x108), vff

    Begin block 0x104
    prev=[0xfc], succ=[]
    =================================
    0x104: v104(0x0) = CONST 
    0x107: REVERT v104(0x0), v104(0x0)

    Begin block 0x108
    prev=[0xfc], succ=[0x65b]
    =================================
    0x10a: v10a(0x127) = CONST 
    0x10d: v10d(0x4) = CONST 
    0x110: v110 = CALLDATASIZE 
    0x111: v111 = SUB v110, v10d(0x4)
    0x113: v113 = ADD v10d(0x4), v111
    0x117: v117 = CALLDATALOAD v10d(0x4)
    0x119: v119(0x20) = CONST 
    0x11b: v11b(0x24) = ADD v119(0x20), v10d(0x4)
    0x123: v123(0x65b) = CONST 
    0x126: JUMP v123(0x65b)

    Begin block 0x65b
    prev=[0x108], succ=[0x69d]
    =================================
    0x65c: v65c(0x0) = CONST 
    0x65f: v65f(0x0) = CONST 
    0x661: v661 = CALLER 
    0x664: v664(0x3) = CONST 
    0x666: v666(0x0) = CONST 
    0x669: v669 = SLOAD v664(0x3)
    0x66b: v66b(0x100) = CONST 
    0x66e: v66e(0x1) = EXP v66b(0x100), v666(0x0)
    0x670: v670 = DIV v669, v66e(0x1)
    0x671: v671(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x686: v686 = AND v671(0xffffffffffffffffffffffffffffffffffffffff), v670
    0x689: v689(0x69d) = CONST 
    0x68c: v68c(0x1) = CONST 
    0x68e: v68e = SLOAD v68c(0x1)
    0x690: v690(0x100b) = CONST 
    0x696: v696(0xffffffff) = CONST 
    0x69b: v69b(0x100b) = AND v696(0xffffffff), v690(0x100b)
    0x69c: v69c_0 = CALLPRIVATE v69b(0x100b), v68e, v117, v689(0x69d)

    Begin block 0x69d
    prev=[0x65b], succ=[0x6b3]
    =================================
    0x6a0: v6a0(0x6b3) = CONST 
    0x6a3: v6a3(0x64) = CONST 
    0x6a6: v6a6(0xfd0) = CONST 
    0x6ac: v6ac(0xffffffff) = CONST 
    0x6b1: v6b1(0xfd0) = AND v6ac(0xffffffff), v6a6(0xfd0)
    0x6b2: v6b2_0 = CALLPRIVATE v6b1(0xfd0), v6a3(0x64), v69c_0, v6a0(0x6b3)

    Begin block 0x6b3
    prev=[0x69d], succ=[0x6d7, 0x6db]
    =================================
    0x6b7: v6b7 = ADDRESS 
    0x6b8: v6b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cd: v6cd = AND v6b8(0xffffffffffffffffffffffffffffffffffffffff), v6b7
    0x6ce: v6ce = BALANCE v6cd
    0x6cf: v6cf = LT v6ce, v6b2_0
    0x6d0: v6d0 = ISZERO v6cf
    0x6d1: v6d1 = ISZERO v6d0
    0x6d2: v6d2 = ISZERO v6d1
    0x6d3: v6d3(0x6db) = CONST 
    0x6d6: JUMPI v6d3(0x6db), v6d2

    Begin block 0x6d7
    prev=[0x6b3], succ=[]
    =================================
    0x6d7: v6d7(0x0) = CONST 
    0x6da: REVERT v6d7(0x0), v6d7(0x0)

    Begin block 0x6db
    prev=[0x6b3], succ=[0x7ae, 0x7b2]
    =================================
    0x6dd: v6dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f2: v6f2 = AND v6dd(0xffffffffffffffffffffffffffffffffffffffff), v686
    0x6f3: v6f3(0x23b872dd) = CONST 
    0x6f8: v6f8 = CALLER 
    0x6f9: v6f9 = ADDRESS 
    0x6fb: v6fb(0x40) = CONST 
    0x6fd: v6fd = MLOAD v6fb(0x40)
    0x6ff: v6ff(0xffffffff) = CONST 
    0x704: v704(0x23b872dd) = AND v6ff(0xffffffff), v6f3(0x23b872dd)
    0x705: v705(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x723: v723(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v705(0x100000000000000000000000000000000000000000000000000000000), v704(0x23b872dd)
    0x725: MSTORE v6fd, v723(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x726: v726(0x4) = CONST 
    0x728: v728 = ADD v726(0x4), v6fd
    0x72b: v72b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x740: v740 = AND v72b(0xffffffffffffffffffffffffffffffffffffffff), v6f8
    0x741: v741(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x756: v756 = AND v741(0xffffffffffffffffffffffffffffffffffffffff), v740
    0x758: MSTORE v728, v756
    0x759: v759(0x20) = CONST 
    0x75b: v75b = ADD v759(0x20), v728
    0x75d: v75d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x772: v772 = AND v75d(0xffffffffffffffffffffffffffffffffffffffff), v6f9
    0x773: v773(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x788: v788 = AND v773(0xffffffffffffffffffffffffffffffffffffffff), v772
    0x78a: MSTORE v75b, v788
    0x78b: v78b(0x20) = CONST 
    0x78d: v78d = ADD v78b(0x20), v75b
    0x790: MSTORE v78d, v117
    0x791: v791(0x20) = CONST 
    0x793: v793 = ADD v791(0x20), v78d
    0x799: v799(0x20) = CONST 
    0x79b: v79b(0x40) = CONST 
    0x79d: v79d = MLOAD v79b(0x40)
    0x7a0: v7a0 = SUB v793, v79d
    0x7a2: v7a2(0x0) = CONST 
    0x7a6: v7a6 = EXTCODESIZE v6f2
    0x7a7: v7a7 = ISZERO v7a6
    0x7a9: v7a9 = ISZERO v7a7
    0x7aa: v7aa(0x7b2) = CONST 
    0x7ad: JUMPI v7aa(0x7b2), v7a9

    Begin block 0x7ae
    prev=[0x6db], succ=[]
    =================================
    0x7ae: v7ae(0x0) = CONST 
    0x7b1: REVERT v7ae(0x0), v7ae(0x0)

    Begin block 0x7b2
    prev=[0x6db], succ=[0x7bd, 0x7c6]
    =================================
    0x7b4: v7b4 = GAS 
    0x7b5: v7b5 = CALL v7b4, v6f2, v7a2(0x0), v79d, v7a0, v79d, v799(0x20)
    0x7b6: v7b6 = ISZERO v7b5
    0x7b8: v7b8 = ISZERO v7b6
    0x7b9: v7b9(0x7c6) = CONST 
    0x7bc: JUMPI v7b9(0x7c6), v7b8

    Begin block 0x7bd
    prev=[0x7b2], succ=[]
    =================================
    0x7bd: v7bd = RETURNDATASIZE 
    0x7be: v7be(0x0) = CONST 
    0x7c1: RETURNDATACOPY v7be(0x0), v7be(0x0), v7bd
    0x7c2: v7c2 = RETURNDATASIZE 
    0x7c3: v7c3(0x0) = CONST 
    0x7c5: REVERT v7c3(0x0), v7c2

    Begin block 0x7c6
    prev=[0x7b2], succ=[0x7d8, 0x7dc]
    =================================
    0x7cb: v7cb(0x40) = CONST 
    0x7cd: v7cd = MLOAD v7cb(0x40)
    0x7ce: v7ce = RETURNDATASIZE 
    0x7cf: v7cf(0x20) = CONST 
    0x7d2: v7d2 = LT v7ce, v7cf(0x20)
    0x7d3: v7d3 = ISZERO v7d2
    0x7d4: v7d4(0x7dc) = CONST 
    0x7d7: JUMPI v7d4(0x7dc), v7d3

    Begin block 0x7d8
    prev=[0x7c6], succ=[]
    =================================
    0x7d8: v7d8(0x0) = CONST 
    0x7db: REVERT v7d8(0x0), v7d8(0x0)

    Begin block 0x7dc
    prev=[0x7c6], succ=[0x7f4, 0x7f8]
    =================================
    0x7de: v7de = ADD v7cd, v7ce
    0x7e2: v7e2 = MLOAD v7cd
    0x7e4: v7e4(0x20) = CONST 
    0x7e6: v7e6 = ADD v7e4(0x20), v7cd
    0x7ee: v7ee = ISZERO v7e2
    0x7ef: v7ef = ISZERO v7ee
    0x7f0: v7f0(0x7f8) = CONST 
    0x7f3: JUMPI v7f0(0x7f8), v7ef

    Begin block 0x7f4
    prev=[0x7dc], succ=[]
    =================================
    0x7f4: v7f4(0x0) = CONST 
    0x7f7: REVERT v7f4(0x0), v7f4(0x0)

    Begin block 0x7f8
    prev=[0x7dc], succ=[0x835, 0x83e]
    =================================
    0x7fa: v7fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80f: v80f = AND v7fa(0xffffffffffffffffffffffffffffffffffffffff), v661
    0x810: v810(0x8fc) = CONST 
    0x816: v816 = ISZERO v6b2_0
    0x817: v817 = MUL v816, v810(0x8fc)
    0x819: v819(0x40) = CONST 
    0x81b: v81b = MLOAD v819(0x40)
    0x81c: v81c(0x0) = CONST 
    0x81e: v81e(0x40) = CONST 
    0x820: v820 = MLOAD v81e(0x40)
    0x823: v823 = SUB v81b, v820
    0x828: v828 = CALL v817, v80f, v6b2_0, v820, v823, v820, v81c(0x0)
    0x82e: v82e = ISZERO v828
    0x830: v830 = ISZERO v82e
    0x831: v831(0x83e) = CONST 
    0x834: JUMPI v831(0x83e), v830

    Begin block 0x835
    prev=[0x7f8], succ=[]
    =================================
    0x835: v835 = RETURNDATASIZE 
    0x836: v836(0x0) = CONST 
    0x839: RETURNDATACOPY v836(0x0), v836(0x0), v835
    0x83a: v83a = RETURNDATASIZE 
    0x83b: v83b(0x0) = CONST 
    0x83d: REVERT v83b(0x0), v83a

    Begin block 0x83e
    prev=[0x7f8], succ=[0x127]
    =================================
    0x840: v840(0x69299dc7eeed935cbb3f821a000e0ff607d67634a90d88b5fc7056fcf6998a1) = CONST 
    0x863: v863(0x40) = CONST 
    0x865: v865 = MLOAD v863(0x40)
    0x869: MSTORE v865, v6b2_0
    0x86a: v86a(0x20) = CONST 
    0x86c: v86c = ADD v86a(0x20), v865
    0x86f: MSTORE v86c, v117
    0x870: v870(0x20) = CONST 
    0x872: v872 = ADD v870(0x20), v86c
    0x877: v877(0x40) = CONST 
    0x879: v879 = MLOAD v877(0x40)
    0x87c: v87c = SUB v872, v879
    0x87e: LOG1 v879, v87c, v840(0x69299dc7eeed935cbb3f821a000e0ff607d67634a90d88b5fc7056fcf6998a1)
    0x883: JUMP v10a(0x127)

    Begin block 0x127
    prev=[0x83e], succ=[]
    =================================
    0x128: STOP 

}

function 0xfd0(vfd0arg0, vfd0arg1, vfd0arg2) private {
    Begin block 0xfd0
    prev=[], succ=[0xfdd, 0xfe5]
    =================================
    0xfd1: vfd1(0x0) = CONST 
    0xfd4: vfd4(0x0) = CONST 
    0xfd7: vfd7 = EQ vfd0arg1, vfd4(0x0)
    0xfd8: vfd8 = ISZERO vfd7
    0xfd9: vfd9(0xfe5) = CONST 
    0xfdc: JUMPI vfd9(0xfe5), vfd8

    Begin block 0xfdd
    prev=[0xfd0], succ=[0x41c8]
    =================================
    0xfdd: vfdd(0x0) = CONST 
    0xfe1: vfe1(0x41c8) = CONST 
    0xfe4: JUMP vfe1(0x41c8)

    Begin block 0x41c8
    prev=[0xfdd], succ=[]
    =================================
    0x41ce: RETURNPRIVATE vfd0arg2, vfdd(0x0)

    Begin block 0xfe5
    prev=[0xfd0], succ=[0xff5, 0xff6]
    =================================
    0xfe8: vfe8 = MUL vfd0arg1, vfd0arg0
    0xfef: vfef = ISZERO vfd0arg1
    0xff0: vff0 = ISZERO vfef
    0xff1: vff1(0xff6) = CONST 
    0xff4: JUMPI vff1(0xff6), vff0

    Begin block 0xff5
    prev=[0xfe5], succ=[]
    =================================
    0xff5: THROW 

    Begin block 0xff6
    prev=[0xfe5], succ=[0xfff, 0x1000]
    =================================
    0xff7: vff7 = DIV vfe8, vfd0arg1
    0xff8: vff8 = EQ vff7, vfd0arg0
    0xff9: vff9 = ISZERO vff8
    0xffa: vffa = ISZERO vff9
    0xffb: vffb(0x1000) = CONST 
    0xffe: JUMPI vffb(0x1000), vffa

    Begin block 0xfff
    prev=[0xff6], succ=[]
    =================================
    0xfff: THROW 

    Begin block 0x1000
    prev=[0xff6], succ=[0x41ee]
    =================================
    0x20b4: v20b4(0x41ee) = CONST 
    0x20d4: JUMP v20b4(0x41ee)

    Begin block 0x41ee
    prev=[0x1000], succ=[]
    =================================
    0x41f4: RETURNPRIVATE vfd0arg2, vfe8

}

