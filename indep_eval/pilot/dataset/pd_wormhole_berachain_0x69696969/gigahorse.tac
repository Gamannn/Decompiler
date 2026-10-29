// ---- Gigahorse recovered facts ----
// Contract: pd_wormhole_berachain_0x69696969
// Public functions (15):
//   DOMAIN_SEPARATOR()  [0x3644e515]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   deposit()  [0xd0e30db0]
//   name()  [0x6fdde03]
//   nonces(address)  [0x7ecebe00]
//   permit(address,address,uint256,uint256,uint8,bytes32,bytes32)  [0xd505accf]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   unknown_0xeeeeeeee()  [0xeeeeeeee]
//   withdraw(uint256)  [0x2e1a7d4d]
// Storage (4 entries):
//   slot 0x38377508, type: uint256[]   [from StorageOffset_Type]
//   slot 0x7f5e9f20, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x87a211a2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5345cdf77eb68f44c, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5345cdf77eb68f44c]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xdc]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x9: v9(0xdc) = CONST 
    0xc: JUMPI v9(0xdc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1d, 0x7c]
    =================================
    0xd: vd(0x0) = CONST 
    0xe: ve = CALLDATALOAD vd(0x0)
    0xf: vf(0xe0) = CONST 
    0x11: v11 = SHR vf(0xe0), ve
    0x13: v13(0x70a08231) = CONST 
    0x18: v18 = GT v13(0x70a08231), v11
    0x19: v19(0x7c) = CONST 
    0x1c: JUMPI v19(0x7c), v18

    Begin block 0x1d
    prev=[0xd], succ=[0x28, 0x57]
    =================================
    0x1e: v1e(0xa9059cbb) = CONST 
    0x23: v23 = GT v1e(0xa9059cbb), v11
    0x24: v24(0x57) = CONST 
    0x27: JUMPI v24(0x57), v23

    Begin block 0x28
    prev=[0x1d], succ=[0x33, 0x1a01c]
    =================================
    0x29: v29(0xa9059cbb) = CONST 
    0x2e: v2e = EQ v29(0xa9059cbb), v11
    0xa61c: va61c(0x1a01c) = CONST 
    0xa63c: JUMPI va61c(0x1a01c), v2e

    Begin block 0x33
    prev=[0x28], succ=[0x3e, 0x1aa1c]
    =================================
    0x34: v34(0xd0e30db0) = CONST 
    0x39: v39 = EQ v34(0xd0e30db0), v11
    0xb01c: vb01c(0x1aa1c) = CONST 
    0xb03c: JUMPI vb01c(0x1aa1c), v39

    Begin block 0x3e
    prev=[0x33], succ=[0x49, 0x1b41c]
    =================================
    0x3f: v3f(0xd505accf) = CONST 
    0x44: v44 = EQ v3f(0xd505accf), v11
    0xba1c: vba1c(0x1b41c) = CONST 
    0xba3c: JUMPI vba1c(0x1b41c), v44

    Begin block 0x49
    prev=[0x3e], succ=[0x54, 0x1be1c]
    =================================
    0x4a: v4a(0xdd62ed3e) = CONST 
    0x4f: v4f = EQ v4a(0xdd62ed3e), v11
    0xc41c: vc41c(0x1be1c) = CONST 
    0xc43c: JUMPI vc41c(0x1be1c), v4f

    Begin block 0x54
    prev=[0x49], succ=[]
    =================================
    0x54: v54(0x0) = CONST 
    0x56: REVERT v54(0x0), v54(0x0)

    Begin block 0x1be1c
    prev=[0x49], succ=[]
    =================================
    0x1be3c: v1be3c(0x3ab) = CONST 
    0x1be5c: CALLPRIVATE v1be3c(0x3ab)

    Begin block 0x1b41c
    prev=[0x3e], succ=[]
    =================================
    0x1b43c: v1b43c(0x38c) = CONST 
    0x1b45c: CALLPRIVATE v1b43c(0x38c)

    Begin block 0x1aa1c
    prev=[0x33], succ=[]
    =================================
    0x1aa3c: v1aa3c(0x384) = CONST 
    0x1aa5c: CALLPRIVATE v1aa3c(0x384)

    Begin block 0x1a01c
    prev=[0x28], succ=[]
    =================================
    0x1a03c: v1a03c(0x365) = CONST 
    0x1a05c: CALLPRIVATE v1a03c(0x365)

    Begin block 0x57
    prev=[0x1d], succ=[0x63, 0x1821c]
    =================================
    0x59: v59(0x70a08231) = CONST 
    0x5e: v5e = EQ v59(0x70a08231), v11
    0xce1c: vce1c(0x1821c) = CONST 
    0xce3c: JUMPI vce1c(0x1821c), v5e

    Begin block 0x63
    prev=[0x57], succ=[0x6e, 0x18c1c]
    =================================
    0x64: v64(0x7ecebe00) = CONST 
    0x69: v69 = EQ v64(0x7ecebe00), v11
    0xd81c: vd81c(0x18c1c) = CONST 
    0xd83c: JUMPI vd81c(0x18c1c), v69

    Begin block 0x6e
    prev=[0x63], succ=[0x79, 0x1961c]
    =================================
    0x6f: v6f(0x95d89b41) = CONST 
    0x74: v74 = EQ v6f(0x95d89b41), v11
    0xe21c: ve21c(0x1961c) = CONST 
    0xe23c: JUMPI ve21c(0x1961c), v74

    Begin block 0x79
    prev=[0x6e], succ=[]
    =================================
    0x79: v79(0x0) = CONST 
    0x7b: REVERT v79(0x0), v79(0x0)

    Begin block 0x1961c
    prev=[0x6e], succ=[]
    =================================
    0x1963c: v1963c(0x320) = CONST 
    0x1965c: CALLPRIVATE v1963c(0x320)

    Begin block 0x18c1c
    prev=[0x63], succ=[]
    =================================
    0x18c3c: v18c3c(0x2ef) = CONST 
    0x18c5c: CALLPRIVATE v18c3c(0x2ef)

    Begin block 0x1821c
    prev=[0x57], succ=[]
    =================================
    0x1823c: v1823c(0x2be) = CONST 
    0x1825c: CALLPRIVATE v1823c(0x2be)

    Begin block 0x7c
    prev=[0xd], succ=[0x88, 0xb7]
    =================================
    0x7e: v7e(0x23b872dd) = CONST 
    0x83: v83 = GT v7e(0x23b872dd), v11
    0x84: v84(0xb7) = CONST 
    0x87: JUMPI v84(0xb7), v83

    Begin block 0x88
    prev=[0x7c], succ=[0x93, 0x15a1c]
    =================================
    0x89: v89(0x23b872dd) = CONST 
    0x8e: v8e = EQ v89(0x23b872dd), v11
    0xec1c: vec1c(0x15a1c) = CONST 
    0xec3c: JUMPI vec1c(0x15a1c), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x1641c]
    =================================
    0x94: v94(0x2e1a7d4d) = CONST 
    0x99: v99 = EQ v94(0x2e1a7d4d), v11
    0xf61c: vf61c(0x1641c) = CONST 
    0xf63c: JUMPI vf61c(0x1641c), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x16e1c]
    =================================
    0x9f: v9f(0x313ce567) = CONST 
    0xa4: va4 = EQ v9f(0x313ce567), v11
    0x1001c: v1001c(0x16e1c) = CONST 
    0x1003c: JUMPI v1001c(0x16e1c), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0x1781c]
    =================================
    0xaa: vaa(0x3644e515) = CONST 
    0xaf: vaf = EQ vaa(0x3644e515), v11
    0x10a1c: v10a1c(0x1781c) = CONST 
    0x10a3c: JUMPI v10a1c(0x1781c), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[]
    =================================
    0xb4: vb4(0x0) = CONST 
    0xb6: REVERT vb4(0x0), vb4(0x0)

    Begin block 0x1781c
    prev=[0xa9], succ=[]
    =================================
    0x1783c: v1783c(0x1f4) = CONST 
    0x1785c: CALLPRIVATE v1783c(0x1f4)

    Begin block 0x16e1c
    prev=[0x9e], succ=[]
    =================================
    0x16e3c: v16e3c(0x1d9) = CONST 
    0x16e5c: CALLPRIVATE v16e3c(0x1d9)

    Begin block 0x1641c
    prev=[0x93], succ=[]
    =================================
    0x1643c: v1643c(0x1ba) = CONST 
    0x1645c: CALLPRIVATE v1643c(0x1ba)

    Begin block 0x15a1c
    prev=[0x88], succ=[]
    =================================
    0x15a3c: v15a3c(0x19b) = CONST 
    0x15a5c: CALLPRIVATE v15a3c(0x19b)

    Begin block 0xb7
    prev=[0x7c], succ=[0xc3, 0x13c1c]
    =================================
    0xb9: vb9(0x6fdde03) = CONST 
    0xbe: vbe = EQ vb9(0x6fdde03), v11
    0x1141c: v1141c(0x13c1c) = CONST 
    0x1143c: JUMPI v1141c(0x13c1c), vbe

    Begin block 0xc3
    prev=[0xb7], succ=[0xce, 0x1461c]
    =================================
    0xc4: vc4(0x95ea7b3) = CONST 
    0xc9: vc9 = EQ vc4(0x95ea7b3), v11
    0x11e1c: v11e1c(0x1461c) = CONST 
    0x11e3c: JUMPI v11e1c(0x1461c), vc9

    Begin block 0xce
    prev=[0xc3], succ=[0xd9, 0x1501c]
    =================================
    0xcf: vcf(0x18160ddd) = CONST 
    0xd4: vd4 = EQ vcf(0x18160ddd), v11
    0x1281c: v1281c(0x1501c) = CONST 
    0x1283c: JUMPI v1281c(0x1501c), vd4

    Begin block 0xd9
    prev=[0xce], succ=[]
    =================================
    0xd9: vd9(0x0) = CONST 
    0xdb: REVERT vd9(0x0), vd9(0x0)

    Begin block 0x1501c
    prev=[0xce], succ=[]
    =================================
    0x1503c: v1503c(0x175) = CONST 
    0x1505c: CALLPRIVATE v1503c(0x175)

    Begin block 0x1461c
    prev=[0xc3], succ=[]
    =================================
    0x1463c: v1463c(0x146) = CONST 
    0x1465c: CALLPRIVATE v1463c(0x146)

    Begin block 0x13c1c
    prev=[0xb7], succ=[]
    =================================
    0x13c3c: v13c3c(0xef) = CONST 
    0x13c5c: CALLPRIVATE v13c3c(0xef)

    Begin block 0xdc
    prev=[0x0], succ=[0xeb, 0x1321c]
    =================================
    0xdd: vdd = CALLDATASIZE 
    0xde: vde(0xeb) = CONST 
    0xe1: JUMPI vde(0xeb), vdd

    Begin block 0xeb
    prev=[0xdc], succ=[]
    =================================
    0xec: vec(0x0) = CONST 
    0xee: REVERT vec(0x0), vec(0x0)

    Begin block 0x1321c
    prev=[0xdc], succ=[]
    =================================
    0x1321c: v1321c(0x1325c) = CONST 
    0x1323c: CALLPRIVATE v1321c(0x1325c)

}

function 0xeeeeeeee() public {
    Begin block 0x1325c
    prev=[], succ=[0x512c]
    =================================
    0xe2: ve2(0x512c) = CONST 
    0xe5: ve5(0x3df) = CONST 
    0xe8: CALLPRIVATE ve5(0x3df), ve2(0x512c)

    Begin block 0x512c
    prev=[0x1325c], succ=[]
    =================================
    0x512d: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x146
    prev=[], succ=[0x14e, 0x151]
    =================================
    0x147: v147 = CALLVALUE 
    0x149: v149 = ISZERO v147
    0x14a: v14a(0x151) = CONST 
    0x14d: JUMPI v14a(0x151), v149

    Begin block 0x14e
    prev=[0x146], succ=[]
    =================================
    0x14e: v14e(0x0) = CONST 
    0x150: REVERT v14e(0x0), v14e(0x0)

    Begin block 0x151
    prev=[0x146], succ=[0x160]
    =================================
    0x153: v153(0x514d) = CONST 
    0x156: v156(0x160) = CONST 
    0x159: v159 = CALLDATASIZE 
    0x15a: v15a(0x4) = CONST 
    0x15c: v15c(0x8e0) = CONST 
    0x15f: v15f_0, v15f_1 = CALLPRIVATE v15c(0x8e0), v15a(0x4), v159, v156(0x160)

    Begin block 0x160
    prev=[0x151], succ=[0x3eb]
    =================================
    0x161: v161(0x3eb) = CONST 
    0x164: JUMP v161(0x3eb)

    Begin block 0x3eb
    prev=[0x160], succ=[0x514d]
    =================================
    0x3ec: v3ec(0x0) = CONST 
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: MSTORE v3ee(0x20), v15f_1
    0x3f1: v3f1(0x7f5e9f20) = CONST 
    0x3f6: v3f6(0xc) = CONST 
    0x3f8: MSTORE v3f6(0xc), v3f1(0x7f5e9f20)
    0x3f9: v3f9 = CALLER 
    0x3fa: v3fa(0x0) = CONST 
    0x3fb: MSTORE v3fa(0x0), v3f9
    0x3fd: v3fd(0x34) = CONST 
    0x3ff: v3ff(0xc) = CONST 
    0x401: v401 = SHA3 v3ff(0xc), v3fd(0x34)
    0x402: SSTORE v401, v15f_0
    0x404: v404(0x0) = CONST 
    0x405: MSTORE v404(0x0), v15f_0
    0x406: v406(0x2c) = CONST 
    0x408: v408 = MLOAD v406(0x2c)
    0x409: v409(0x60) = CONST 
    0x40b: v40b = SHR v409(0x60), v408
    0x40c: v40c = CALLER 
    0x40d: v40d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x42e: v42e(0x20) = CONST 
    0x430: v430(0x0) = CONST 
    0x431: LOG3 v430(0x0), v42e(0x20), v40d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v40c, v40b
    0x433: v433(0x1) = CONST 
    0x439: JUMP v153(0x514d)

    Begin block 0x514d
    prev=[0x3eb], succ=[0x13d0x146]
    =================================
    0x514e: v514e(0x40) = CONST 
    0x5150: v5150 = MLOAD v514e(0x40)
    0x5152: v5152 = ISZERO v433(0x1)
    0x5153: v5153 = ISZERO v5152
    0x5155: MSTORE v5150, v5153
    0x5156: v5156(0x20) = CONST 
    0x5158: v5158 = ADD v5156(0x20), v5150
    0x5159: v5159(0x13d) = CONST 
    0x515c: JUMP v5159(0x13d)

    Begin block 0x13d0x146
    prev=[0x514d], succ=[]
    =================================
    0x13e0x146: v14613e(0x40) = CONST 
    0x1400x146: v146140 = MLOAD v14613e(0x40)
    0x1430x146: v146143 = SUB v5158, v146140
    0x1450x146: RETURN v146140, v146143

}

function totalSupply()() public {
    Begin block 0x175
    prev=[], succ=[0x17d, 0x180]
    =================================
    0x176: v176 = CALLVALUE 
    0x178: v178 = ISZERO v176
    0x179: v179(0x180) = CONST 
    0x17c: JUMPI v179(0x180), v178

    Begin block 0x17d
    prev=[0x175], succ=[]
    =================================
    0x17d: v17d(0x0) = CONST 
    0x17f: REVERT v17d(0x0), v17d(0x0)

    Begin block 0x180
    prev=[0x175], succ=[0x52f1]
    =================================
    0x182: v182(0x5345cdf77eb68f44c) = CONST 
    0x18c: v18c = SLOAD v182(0x5345cdf77eb68f44c)
    0x1e66: v1e66(0x52f1) = CONST 
    0x1e86: JUMP v1e66(0x52f1)

    Begin block 0x52f1
    prev=[0x180], succ=[0x13d0x175]
    =================================
    0x52f2: v52f2(0x40) = CONST 
    0x52f4: v52f4 = MLOAD v52f2(0x40)
    0x52f7: MSTORE v52f4, v18c
    0x52f8: v52f8(0x20) = CONST 
    0x52fa: v52fa = ADD v52f8(0x20), v52f4
    0x52fb: v52fb(0x13d) = CONST 
    0x52fe: JUMP v52fb(0x13d)

    Begin block 0x13d0x175
    prev=[0x52f1], succ=[]
    =================================
    0x13e0x175: v17513e(0x40) = CONST 
    0x1400x175: v175140 = MLOAD v17513e(0x40)
    0x1430x175: v175143 = SUB v52fa, v175140
    0x1450x175: RETURN v175140, v175143

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x19b
    prev=[], succ=[0x1a3, 0x1a6]
    =================================
    0x19c: v19c = CALLVALUE 
    0x19e: v19e = ISZERO v19c
    0x19f: v19f(0x1a6) = CONST 
    0x1a2: JUMPI v19f(0x1a6), v19e

    Begin block 0x1a3
    prev=[0x19b], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a5: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a6
    prev=[0x19b], succ=[0x908]
    =================================
    0x1a8: v1a8(0x517c) = CONST 
    0x1ab: v1ab(0x1b5) = CONST 
    0x1ae: v1ae = CALLDATASIZE 
    0x1af: v1af(0x4) = CONST 
    0x1b1: v1b1(0x908) = CONST 
    0x1b4: JUMP v1b1(0x908)

    Begin block 0x908
    prev=[0x1a6], succ=[0x917, 0x91a]
    =================================
    0x909: v909(0x0) = CONST 
    0x90b: v90b(0x0) = CONST 
    0x90c: v90c(0x60) = CONST 
    0x910: v910 = SUB v1ae, v1af(0x4)
    0x911: v911 = SLT v910, v90c(0x60)
    0x912: v912 = ISZERO v911
    0x913: v913(0x91a) = CONST 
    0x916: JUMPI v913(0x91a), v912

    Begin block 0x917
    prev=[0x908], succ=[]
    =================================
    0x917: v917(0x0) = CONST 
    0x919: REVERT v917(0x0), v917(0x0)

    Begin block 0x91a
    prev=[0x908], succ=[0x923]
    =================================
    0x91b: v91b(0x923) = CONST 
    0x91f: v91f(0x8b8) = CONST 
    0x922: v922_0 = CALLPRIVATE v91f(0x8b8), v1af(0x4), v91b(0x923)

    Begin block 0x923
    prev=[0x91a], succ=[0x931]
    =================================
    0x926: v926(0x931) = CONST 
    0x929: v929(0x20) = CONST 
    0x92c: v92c = ADD v1af(0x4), v929(0x20)
    0x92d: v92d(0x8b8) = CONST 
    0x930: v930_0 = CALLPRIVATE v92d(0x8b8), v92c, v926(0x931)

    Begin block 0x931
    prev=[0x923], succ=[0x1b5]
    =================================
    0x939: v939(0x40) = CONST 
    0x93e: v93e = ADD v939(0x40), v1af(0x4)
    0x93f: v93f = CALLDATALOAD v93e
    0x941: JUMP v1ab(0x1b5)

    Begin block 0x1b5
    prev=[0x931], succ=[0x43a]
    =================================
    0x1b6: v1b6(0x43a) = CONST 
    0x1b9: JUMP v1b6(0x43a)

    Begin block 0x43a
    prev=[0x1b5], succ=[0x45c, 0x476]
    =================================
    0x43b: v43b(0x0) = CONST 
    0x43d: v43d(0x60) = CONST 
    0x43f: v43f = SHL v43d(0x60), v922_0
    0x440: v440 = CALLER 
    0x441: v441(0x20) = CONST 
    0x443: MSTORE v441(0x20), v440
    0x444: v444(0x7f5e9f20) = CONST 
    0x44a: v44a = OR v43f, v444(0x7f5e9f20)
    0x44b: v44b(0xc) = CONST 
    0x44d: MSTORE v44b(0xc), v44a
    0x44e: v44e(0x34) = CONST 
    0x450: v450(0xc) = CONST 
    0x452: v452 = SHA3 v450(0xc), v44e(0x34)
    0x454: v454 = SLOAD v452
    0x456: v456 = NOT v454
    0x457: v457 = ISZERO v456
    0x458: v458(0x476) = CONST 
    0x45b: JUMPI v458(0x476), v457

    Begin block 0x45c
    prev=[0x43a], succ=[0x464, 0x470]
    =================================
    0x45e: v45e = GT v93f, v454
    0x45f: v45f = ISZERO v45e
    0x460: v460(0x470) = CONST 
    0x463: JUMPI v460(0x470), v45f

    Begin block 0x464
    prev=[0x45c], succ=[]
    =================================
    0x464: v464(0x13be252b) = CONST 
    0x469: v469(0x0) = CONST 
    0x46a: MSTORE v469(0x0), v464(0x13be252b)
    0x46b: v46b(0x4) = CONST 
    0x46d: v46d(0x1c) = CONST 
    0x46f: REVERT v46d(0x1c), v46b(0x4)

    Begin block 0x470
    prev=[0x45c], succ=[0x476]
    =================================
    0x473: v473 = SUB v454, v93f
    0x475: SSTORE v452, v473
    0x2866: v2866(0x476) = CONST 
    0x2886: JUMP v2866(0x476)

    Begin block 0x476
    prev=[0x43a, 0x470], succ=[0x492, 0x49e]
    =================================
    0x479: v479(0x87a211a2) = CONST 
    0x47f: v47f = OR v43f, v479(0x87a211a2)
    0x480: v480(0xc) = CONST 
    0x482: MSTORE v480(0xc), v47f
    0x483: v483(0x20) = CONST 
    0x485: v485(0xc) = CONST 
    0x487: v487 = SHA3 v485(0xc), v483(0x20)
    0x489: v489 = SLOAD v487
    0x48c: v48c = GT v93f, v489
    0x48d: v48d = ISZERO v48c
    0x48e: v48e(0x49e) = CONST 
    0x491: JUMPI v48e(0x49e), v48d

    Begin block 0x492
    prev=[0x476], succ=[]
    =================================
    0x492: v492(0xf4d678b8) = CONST 
    0x497: v497(0x0) = CONST 
    0x498: MSTORE v497(0x0), v492(0xf4d678b8)
    0x499: v499(0x4) = CONST 
    0x49b: v49b(0x1c) = CONST 
    0x49d: REVERT v49b(0x1c), v499(0x4)

    Begin block 0x49e
    prev=[0x476], succ=[0x517c]
    =================================
    0x4a1: v4a1 = SUB v489, v93f
    0x4a3: SSTORE v487, v4a1
    0x4a7: v4a7(0x0) = CONST 
    0x4a8: MSTORE v4a7(0x0), v930_0
    0x4a9: v4a9(0x20) = CONST 
    0x4ab: v4ab(0xc) = CONST 
    0x4ad: v4ad = SHA3 v4ab(0xc), v4a9(0x20)
    0x4b0: v4b0 = SLOAD v4ad
    0x4b1: v4b1 = ADD v4b0, v93f
    0x4b3: SSTORE v4ad, v4b1
    0x4b6: v4b6(0x20) = CONST 
    0x4b8: MSTORE v4b6(0x20), v93f
    0x4b9: v4b9(0xc) = CONST 
    0x4bb: v4bb = MLOAD v4b9(0xc)
    0x4bc: v4bc(0x60) = CONST 
    0x4be: v4be = SHR v4bc(0x60), v4bb
    0x4c0: v4c0(0x60) = CONST 
    0x4c2: v4c2 = SHR v4c0(0x60), v43f
    0x4c3: v4c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x4e4: v4e4(0x20) = CONST 
    0x4e7: LOG3 v4e4(0x20), v4e4(0x20), v4c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v4c2, v4be
    0x4ea: v4ea(0x1) = CONST 
    0x4f1: JUMP v1a8(0x517c)

    Begin block 0x517c
    prev=[0x49e], succ=[0x13d0x19b]
    =================================
    0x517d: v517d(0x40) = CONST 
    0x517f: v517f = MLOAD v517d(0x40)
    0x5181: v5181 = ISZERO v4ea(0x1)
    0x5182: v5182 = ISZERO v5181
    0x5184: MSTORE v517f, v5182
    0x5185: v5185(0x20) = CONST 
    0x5187: v5187 = ADD v5185(0x20), v517f
    0x5188: v5188(0x13d) = CONST 
    0x518b: JUMP v5188(0x13d)

    Begin block 0x13d0x19b
    prev=[0x517c], succ=[]
    =================================
    0x13e0x19b: v19b13e(0x40) = CONST 
    0x1400x19b: v19b140 = MLOAD v19b13e(0x40)
    0x1430x19b: v19b143 = SUB v5187, v19b140
    0x1450x19b: RETURN v19b140, v19b143

}

function withdraw(uint256)() public {
    Begin block 0x1ba
    prev=[], succ=[0x1c2, 0x1c5]
    =================================
    0x1bb: v1bb = CALLVALUE 
    0x1bd: v1bd = ISZERO v1bb
    0x1be: v1be(0x1c5) = CONST 
    0x1c1: JUMPI v1be(0x1c5), v1bd

    Begin block 0x1c2
    prev=[0x1ba], succ=[]
    =================================
    0x1c2: v1c2(0x0) = CONST 
    0x1c4: REVERT v1c2(0x0), v1c2(0x0)

    Begin block 0x1c5
    prev=[0x1ba], succ=[0x942]
    =================================
    0x1c7: v1c7(0x51ab) = CONST 
    0x1ca: v1ca(0x1d4) = CONST 
    0x1cd: v1cd = CALLDATASIZE 
    0x1ce: v1ce(0x4) = CONST 
    0x1d0: v1d0(0x942) = CONST 
    0x1d3: JUMP v1d0(0x942)

    Begin block 0x942
    prev=[0x1c5], succ=[0x94f, 0x952]
    =================================
    0x943: v943(0x0) = CONST 
    0x944: v944(0x20) = CONST 
    0x948: v948 = SUB v1cd, v1ce(0x4)
    0x949: v949 = SLT v948, v944(0x20)
    0x94a: v94a = ISZERO v949
    0x94b: v94b(0x952) = CONST 
    0x94e: JUMPI v94b(0x952), v94a

    Begin block 0x94f
    prev=[0x942], succ=[]
    =================================
    0x94f: v94f(0x0) = CONST 
    0x951: REVERT v94f(0x0), v94f(0x0)

    Begin block 0x952
    prev=[0x942], succ=[0x1d4]
    =================================
    0x954: v954 = CALLDATALOAD v1ce(0x4)
    0x958: JUMP v1ca(0x1d4)

    Begin block 0x1d4
    prev=[0x952], succ=[0x51ab]
    =================================
    0x1d5: v1d5(0x4f2) = CONST 
    0x1d8: CALLPRIVATE v1d5(0x4f2), v954, v1c7(0x51ab)

    Begin block 0x51ab
    prev=[0x1d4], succ=[]
    =================================
    0x51ac: STOP 

}

function decimals()() public {
    Begin block 0x1d9
    prev=[], succ=[0x1e1, 0x1e4]
    =================================
    0x1da: v1da = CALLVALUE 
    0x1dc: v1dc = ISZERO v1da
    0x1dd: v1dd(0x1e4) = CONST 
    0x1e0: JUMPI v1dd(0x1e4), v1dc

    Begin block 0x1e1
    prev=[0x1d9], succ=[]
    =================================
    0x1e1: v1e1(0x0) = CONST 
    0x1e3: REVERT v1e1(0x0), v1e1(0x0)

    Begin block 0x1e4
    prev=[0x1d9], succ=[0x13d0x1d9]
    =================================
    0x1e6: v1e6(0x40) = CONST 
    0x1e8: v1e8 = MLOAD v1e6(0x40)
    0x1e9: v1e9(0x12) = CONST 
    0x1ec: MSTORE v1e8, v1e9(0x12)
    0x1ed: v1ed(0x20) = CONST 
    0x1ef: v1ef = ADD v1ed(0x20), v1e8
    0x1f0: v1f0(0x13d) = CONST 
    0x1f3: JUMP v1f0(0x13d)

    Begin block 0x13d0x1d9
    prev=[0x1e4], succ=[]
    =================================
    0x13e0x1d9: v1d913e(0x40) = CONST 
    0x1400x1d9: v1d9140 = MLOAD v1d913e(0x40)
    0x1430x1d9: v1d9143 = SUB v1ef, v1d9140
    0x1450x1d9: RETURN v1d9140, v1d9143

}

function DOMAIN_SEPARATOR()() public {
    Begin block 0x1f4
    prev=[], succ=[0x1fc, 0x1ff]
    =================================
    0x1f5: v1f5 = CALLVALUE 
    0x1f7: v1f7 = ISZERO v1f5
    0x1f8: v1f8(0x1ff) = CONST 
    0x1fb: JUMPI v1f8(0x1ff), v1f7

    Begin block 0x1fc
    prev=[0x1f4], succ=[]
    =================================
    0x1fc: v1fc(0x0) = CONST 
    0x1fe: REVERT v1fc(0x0), v1fc(0x0)

    Begin block 0x1ff
    prev=[0x1f4], succ=[0x51cc]
    =================================
    0x201: v201(0x40) = CONST 
    0x204: v204 = MLOAD v201(0x40)
    0x207: v207 = ADD v201(0x40), v204
    0x209: MSTORE v201(0x40), v207
    0x20a: v20a(0xc) = CONST 
    0x20d: MSTORE v204, v20a(0xc)
    0x20e: v20e(0x5772617070656420426572610000000000000000000000000000000000000000) = CONST 
    0x22f: v22f(0x20) = CONST 
    0x233: v233 = ADD v22f(0x20), v204
    0x234: MSTORE v233, v20e(0x5772617070656420426572610000000000000000000000000000000000000000)
    0x236: v236 = MLOAD v201(0x40)
    0x237: v237(0x8b73c3c69bb8fe3d512ecc4cf759cc79239f7b179b0ffacaa9a75d522b39400f) = CONST 
    0x259: MSTORE v236, v237(0x8b73c3c69bb8fe3d512ecc4cf759cc79239f7b179b0ffacaa9a75d522b39400f)
    0x25a: v25a(0xb6c9387dd48cdde7d71a807357f57f1fef05232a4af3ed7fdf1f050c8e1a69fe) = CONST 
    0x27d: v27d = ADD v236, v22f(0x20)
    0x281: MSTORE v27d, v25a(0xb6c9387dd48cdde7d71a807357f57f1fef05232a4af3ed7fdf1f050c8e1a69fe)
    0x282: v282(0xc89efdaa54c0f20c7adf612882df0950f5a951637e0307cdcb4c672f298b8bc6) = CONST 
    0x2a5: v2a5 = ADD v236, v201(0x40)
    0x2a9: MSTORE v2a5, v282(0xc89efdaa54c0f20c7adf612882df0950f5a951637e0307cdcb4c672f298b8bc6)
    0x2aa: v2aa = CHAINID 
    0x2ab: v2ab(0x60) = CONST 
    0x2ae: v2ae = ADD v236, v2ab(0x60)
    0x2af: MSTORE v2ae, v2aa
    0x2b0: v2b0 = ADDRESS 
    0x2b1: v2b1(0x80) = CONST 
    0x2b4: v2b4 = ADD v236, v2b1(0x80)
    0x2b5: MSTORE v2b4, v2b0
    0x2b6: v2b6(0xa0) = CONST 
    0x2b9: v2b9 = SHA3 v236, v2b6(0xa0)
    0x2ba: v2ba(0x51cc) = CONST 
    0x2bd: JUMP v2ba(0x51cc)

    Begin block 0x51cc
    prev=[0x1ff], succ=[0x13d0x1f4]
    =================================
    0x51cd: v51cd(0x40) = CONST 
    0x51cf: v51cf = MLOAD v51cd(0x40)
    0x51d2: MSTORE v51cf, v2b9
    0x51d3: v51d3(0x20) = CONST 
    0x51d5: v51d5 = ADD v51d3(0x20), v51cf
    0x51d6: v51d6(0x13d) = CONST 
    0x51d9: JUMP v51d6(0x13d)

    Begin block 0x13d0x1f4
    prev=[0x51cc], succ=[]
    =================================
    0x13e0x1f4: v1f413e(0x40) = CONST 
    0x1400x1f4: v1f4140 = MLOAD v1f413e(0x40)
    0x1430x1f4: v1f4143 = SUB v51d5, v1f4140
    0x1450x1f4: RETURN v1f4140, v1f4143

}

function balanceOf(address)() public {
    Begin block 0x2be
    prev=[], succ=[0x2c6, 0x2c9]
    =================================
    0x2bf: v2bf = CALLVALUE 
    0x2c1: v2c1 = ISZERO v2bf
    0x2c2: v2c2(0x2c9) = CONST 
    0x2c5: JUMPI v2c2(0x2c9), v2c1

    Begin block 0x2c6
    prev=[0x2be], succ=[]
    =================================
    0x2c6: v2c6(0x0) = CONST 
    0x2c8: REVERT v2c6(0x0), v2c6(0x0)

    Begin block 0x2c9
    prev=[0x2be], succ=[0x2d8]
    =================================
    0x2cb: v2cb(0x51f9) = CONST 
    0x2ce: v2ce(0x2d8) = CONST 
    0x2d1: v2d1 = CALLDATASIZE 
    0x2d2: v2d2(0x4) = CONST 
    0x2d4: v2d4(0x959) = CONST 
    0x2d7: v2d7_0 = CALLPRIVATE v2d4(0x959), v2d2(0x4), v2d1, v2ce(0x2d8)

    Begin block 0x2d8
    prev=[0x2c9], succ=[0x51f9]
    =================================
    0x2d9: v2d9(0x87a211a2) = CONST 
    0x2de: v2de(0xc) = CONST 
    0x2e2: MSTORE v2de(0xc), v2d9(0x87a211a2)
    0x2e3: v2e3(0x0) = CONST 
    0x2e7: MSTORE v2e3(0x0), v2d7_0
    0x2e8: v2e8(0x20) = CONST 
    0x2eb: v2eb = SHA3 v2de(0xc), v2e8(0x20)
    0x2ec: v2ec = SLOAD v2eb
    0x2ee: JUMP v2cb(0x51f9)

    Begin block 0x51f9
    prev=[0x2d8], succ=[0x13d0x2be]
    =================================
    0x51fa: v51fa(0x40) = CONST 
    0x51fc: v51fc = MLOAD v51fa(0x40)
    0x51ff: MSTORE v51fc, v2ec
    0x5200: v5200(0x20) = CONST 
    0x5202: v5202 = ADD v5200(0x20), v51fc
    0x5203: v5203(0x13d) = CONST 
    0x5206: JUMP v5203(0x13d)

    Begin block 0x13d0x2be
    prev=[0x51f9], succ=[]
    =================================
    0x13e0x2be: v2be13e(0x40) = CONST 
    0x1400x2be: v2be140 = MLOAD v2be13e(0x40)
    0x1430x2be: v2be143 = SUB v5202, v2be140
    0x1450x2be: RETURN v2be140, v2be143

}

function nonces(address)() public {
    Begin block 0x2ef
    prev=[], succ=[0x2f7, 0x2fa]
    =================================
    0x2f0: v2f0 = CALLVALUE 
    0x2f2: v2f2 = ISZERO v2f0
    0x2f3: v2f3(0x2fa) = CONST 
    0x2f6: JUMPI v2f3(0x2fa), v2f2

    Begin block 0x2f7
    prev=[0x2ef], succ=[]
    =================================
    0x2f7: v2f7(0x0) = CONST 
    0x2f9: REVERT v2f7(0x0), v2f7(0x0)

    Begin block 0x2fa
    prev=[0x2ef], succ=[0x309]
    =================================
    0x2fc: v2fc(0x5226) = CONST 
    0x2ff: v2ff(0x309) = CONST 
    0x302: v302 = CALLDATASIZE 
    0x303: v303(0x4) = CONST 
    0x305: v305(0x959) = CONST 
    0x308: v308_0 = CALLPRIVATE v305(0x959), v303(0x4), v302, v2ff(0x309)

    Begin block 0x309
    prev=[0x2fa], succ=[0x5226]
    =================================
    0x30a: v30a(0x38377508) = CONST 
    0x30f: v30f(0xc) = CONST 
    0x313: MSTORE v30f(0xc), v30a(0x38377508)
    0x314: v314(0x0) = CONST 
    0x318: MSTORE v314(0x0), v308_0
    0x319: v319(0x20) = CONST 
    0x31c: v31c = SHA3 v30f(0xc), v319(0x20)
    0x31d: v31d = SLOAD v31c
    0x31f: JUMP v2fc(0x5226)

    Begin block 0x5226
    prev=[0x309], succ=[0x13d0x2ef]
    =================================
    0x5227: v5227(0x40) = CONST 
    0x5229: v5229 = MLOAD v5227(0x40)
    0x522c: MSTORE v5229, v31d
    0x522d: v522d(0x20) = CONST 
    0x522f: v522f = ADD v522d(0x20), v5229
    0x5230: v5230(0x13d) = CONST 
    0x5233: JUMP v5230(0x13d)

    Begin block 0x13d0x2ef
    prev=[0x5226], succ=[]
    =================================
    0x13e0x2ef: v2ef13e(0x40) = CONST 
    0x1400x2ef: v2ef140 = MLOAD v2ef13e(0x40)
    0x1430x2ef: v2ef143 = SUB v522f, v2ef140
    0x1450x2ef: RETURN v2ef140, v2ef143

}

function symbol()() public {
    Begin block 0x320
    prev=[], succ=[0x328, 0x32b]
    =================================
    0x321: v321 = CALLVALUE 
    0x323: v323 = ISZERO v321
    0x324: v324(0x32b) = CONST 
    0x327: JUMPI v324(0x32b), v323

    Begin block 0x328
    prev=[0x320], succ=[]
    =================================
    0x328: v328(0x0) = CONST 
    0x32a: REVERT v328(0x0), v328(0x0)

    Begin block 0x32b
    prev=[0x320], succ=[0x1300x320]
    =================================
    0x32d: v32d(0x40) = CONST 
    0x330: v330 = MLOAD v32d(0x40)
    0x333: v333 = ADD v32d(0x40), v330
    0x336: MSTORE v32d(0x40), v333
    0x337: v337(0x5) = CONST 
    0x33a: MSTORE v330, v337(0x5)
    0x33b: v33b(0x5742455241000000000000000000000000000000000000000000000000000000) = CONST 
    0x35c: v35c(0x20) = CONST 
    0x35f: v35f = ADD v330, v35c(0x20)
    0x360: MSTORE v35f, v33b(0x5742455241000000000000000000000000000000000000000000000000000000)
    0x361: v361(0x130) = CONST 
    0x364: JUMP v361(0x130)

    Begin block 0x1300x320
    prev=[0x32b], succ=[0x8650x320]
    =================================
    0x1310x320: v320131(0x40) = CONST 
    0x1330x320: v320133 = MLOAD v320131(0x40)
    0x1340x320: v320134(0x13d) = CONST 
    0x1390x320: v320139(0x865) = CONST 
    0x13c0x320: JUMP v320139(0x865)

    Begin block 0x8650x320
    prev=[0x1300x320], succ=[0x13d0x320]
    =================================
    0x8660x320: v320866(0x20) = CONST 
    0x8690x320: MSTORE v320133, v320866(0x20)
    0x86a0x320: v32086a(0x0) = CONST 
    0x86c0x320: v32086c = MLOAD v330
    0x86e0x320: v32086e(0x20) = CONST 
    0x8710x320: v320871 = ADD v320133, v32086e(0x20)
    0x8720x320: MSTORE v320871, v32086c
    0x8740x320: v320874(0x20) = CONST 
    0x8770x320: v320877 = ADD v330, v320874(0x20)
    0x8780x320: v320878(0x40) = CONST 
    0x87b0x320: v32087b = ADD v320133, v320878(0x40)
    0x87c0x320: MCOPY v32087b, v320877, v32086c
    0x87d0x320: v32087d(0x0) = CONST 
    0x87e0x320: v32087e(0x40) = CONST 
    0x8820x320: v320882 = ADD v320133, v32086c
    0x8830x320: v320883 = ADD v320882, v32087e(0x40)
    0x8840x320: MSTORE v320883, v32087d(0x0)
    0x8850x320: v320885(0x40) = CONST 
    0x8870x320: v320887(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0x8a80x320: v3208a8(0x1f) = CONST 
    0x8ab0x320: v3208ab = ADD v32086c, v3208a8(0x1f)
    0x8ac0x320: v3208ac = AND v3208ab, v320887(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x8ae0x320: v3208ae = ADD v320133, v3208ac
    0x8af0x320: v3208af = ADD v3208ae, v320885(0x40)
    0x8b70x320: JUMP v320134(0x13d)

    Begin block 0x13d0x320
    prev=[0x8650x320], succ=[]
    =================================
    0x13e0x320: v32013e(0x40) = CONST 
    0x1400x320: v320140 = MLOAD v32013e(0x40)
    0x1430x320: v320143 = SUB v3208af, v320140
    0x1450x320: RETURN v320140, v320143

}

function transfer(address,uint256)() public {
    Begin block 0x365
    prev=[], succ=[0x36d, 0x370]
    =================================
    0x366: v366 = CALLVALUE 
    0x368: v368 = ISZERO v366
    0x369: v369(0x370) = CONST 
    0x36c: JUMPI v369(0x370), v368

    Begin block 0x36d
    prev=[0x365], succ=[]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x36f: REVERT v36d(0x0), v36d(0x0)

    Begin block 0x370
    prev=[0x365], succ=[0x37f]
    =================================
    0x372: v372(0x5253) = CONST 
    0x375: v375(0x37f) = CONST 
    0x378: v378 = CALLDATASIZE 
    0x379: v379(0x4) = CONST 
    0x37b: v37b(0x8e0) = CONST 
    0x37e: v37e_0, v37e_1 = CALLPRIVATE v37b(0x8e0), v379(0x4), v378, v375(0x37f)

    Begin block 0x37f
    prev=[0x370], succ=[0x518]
    =================================
    0x380: v380(0x518) = CONST 
    0x383: JUMP v380(0x518)

    Begin block 0x518
    prev=[0x37f], succ=[0x534, 0x540]
    =================================
    0x519: v519(0x0) = CONST 
    0x51a: v51a(0x87a211a2) = CONST 
    0x51f: v51f(0xc) = CONST 
    0x521: MSTORE v51f(0xc), v51a(0x87a211a2)
    0x522: v522 = CALLER 
    0x523: v523(0x0) = CONST 
    0x524: MSTORE v523(0x0), v522
    0x525: v525(0x20) = CONST 
    0x527: v527(0xc) = CONST 
    0x529: v529 = SHA3 v527(0xc), v525(0x20)
    0x52b: v52b = SLOAD v529
    0x52e: v52e = GT v37e_0, v52b
    0x52f: v52f = ISZERO v52e
    0x530: v530(0x540) = CONST 
    0x533: JUMPI v530(0x540), v52f

    Begin block 0x534
    prev=[0x518], succ=[]
    =================================
    0x534: v534(0xf4d678b8) = CONST 
    0x539: v539(0x0) = CONST 
    0x53a: MSTORE v539(0x0), v534(0xf4d678b8)
    0x53b: v53b(0x4) = CONST 
    0x53d: v53d(0x1c) = CONST 
    0x53f: REVERT v53d(0x1c), v53b(0x4)

    Begin block 0x540
    prev=[0x518], succ=[0x5253]
    =================================
    0x543: v543 = SUB v52b, v37e_0
    0x545: SSTORE v529, v543
    0x549: v549(0x0) = CONST 
    0x54a: MSTORE v549(0x0), v37e_1
    0x54b: v54b(0x20) = CONST 
    0x54d: v54d(0xc) = CONST 
    0x54f: v54f = SHA3 v54d(0xc), v54b(0x20)
    0x552: v552 = SLOAD v54f
    0x553: v553 = ADD v552, v37e_0
    0x555: SSTORE v54f, v553
    0x558: v558(0x20) = CONST 
    0x55a: MSTORE v558(0x20), v37e_0
    0x55b: v55b(0xc) = CONST 
    0x55d: v55d = MLOAD v55b(0xc)
    0x55e: v55e(0x60) = CONST 
    0x560: v560 = SHR v55e(0x60), v55d
    0x561: v561 = CALLER 
    0x562: v562(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x583: v583(0x20) = CONST 
    0x586: LOG3 v583(0x20), v583(0x20), v562(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v561, v560
    0x588: v588(0x1) = CONST 
    0x58e: JUMP v372(0x5253)

    Begin block 0x5253
    prev=[0x540], succ=[0x13d0x365]
    =================================
    0x5254: v5254(0x40) = CONST 
    0x5256: v5256 = MLOAD v5254(0x40)
    0x5258: v5258 = ISZERO v588(0x1)
    0x5259: v5259 = ISZERO v5258
    0x525b: MSTORE v5256, v5259
    0x525c: v525c(0x20) = CONST 
    0x525e: v525e = ADD v525c(0x20), v5256
    0x525f: v525f(0x13d) = CONST 
    0x5262: JUMP v525f(0x13d)

    Begin block 0x13d0x365
    prev=[0x5253], succ=[]
    =================================
    0x13e0x365: v36513e(0x40) = CONST 
    0x1400x365: v365140 = MLOAD v36513e(0x40)
    0x1430x365: v365143 = SUB v525e, v365140
    0x1450x365: RETURN v365140, v365143

}

function deposit()() public {
    Begin block 0x384
    prev=[], succ=[0x5282]
    =================================
    0x385: v385(0x5282) = CONST 
    0x388: v388(0x3df) = CONST 
    0x38b: CALLPRIVATE v388(0x3df), v385(0x5282)

    Begin block 0x5282
    prev=[0x384], succ=[]
    =================================
    0x5283: STOP 

}

function permit(address,address,uint256,uint256,uint8,bytes32,bytes32)() public {
    Begin block 0x38c
    prev=[], succ=[0x394, 0x397]
    =================================
    0x38d: v38d = CALLVALUE 
    0x38f: v38f = ISZERO v38d
    0x390: v390(0x397) = CONST 
    0x393: JUMPI v390(0x397), v38f

    Begin block 0x394
    prev=[0x38c], succ=[]
    =================================
    0x394: v394(0x0) = CONST 
    0x396: REVERT v394(0x0), v394(0x0)

    Begin block 0x397
    prev=[0x38c], succ=[0x979]
    =================================
    0x399: v399(0x52a3) = CONST 
    0x39c: v39c(0x3a6) = CONST 
    0x39f: v39f = CALLDATASIZE 
    0x3a0: v3a0(0x4) = CONST 
    0x3a2: v3a2(0x979) = CONST 
    0x3a5: JUMP v3a2(0x979)

    Begin block 0x979
    prev=[0x397], succ=[0x98c, 0x98f]
    =================================
    0x97a: v97a(0x0) = CONST 
    0x97c: v97c(0x0) = CONST 
    0x97e: v97e(0x0) = CONST 
    0x980: v980(0x0) = CONST 
    0x981: v981(0xe0) = CONST 
    0x985: v985 = SUB v39f, v3a0(0x4)
    0x986: v986 = SLT v985, v981(0xe0)
    0x987: v987 = ISZERO v986
    0x988: v988(0x98f) = CONST 
    0x98b: JUMPI v988(0x98f), v987

    Begin block 0x98c
    prev=[0x979], succ=[]
    =================================
    0x98c: v98c(0x0) = CONST 
    0x98e: REVERT v98c(0x0), v98c(0x0)

    Begin block 0x98f
    prev=[0x979], succ=[0x998]
    =================================
    0x990: v990(0x998) = CONST 
    0x994: v994(0x8b8) = CONST 
    0x997: v997_0 = CALLPRIVATE v994(0x8b8), v3a0(0x4), v990(0x998)

    Begin block 0x998
    prev=[0x98f], succ=[0x9a6]
    =================================
    0x99b: v99b(0x9a6) = CONST 
    0x99e: v99e(0x20) = CONST 
    0x9a1: v9a1 = ADD v3a0(0x4), v99e(0x20)
    0x9a2: v9a2(0x8b8) = CONST 
    0x9a5: v9a5_0 = CALLPRIVATE v9a2(0x8b8), v9a1, v99b(0x9a6)

    Begin block 0x9a6
    prev=[0x998], succ=[0x9c6, 0x9c9]
    =================================
    0x9a9: v9a9(0x40) = CONST 
    0x9ac: v9ac = ADD v3a0(0x4), v9a9(0x40)
    0x9ad: v9ad = CALLDATALOAD v9ac
    0x9b0: v9b0(0x60) = CONST 
    0x9b3: v9b3 = ADD v3a0(0x4), v9b0(0x60)
    0x9b4: v9b4 = CALLDATALOAD v9b3
    0x9b7: v9b7(0x80) = CONST 
    0x9ba: v9ba = ADD v3a0(0x4), v9b7(0x80)
    0x9bb: v9bb = CALLDATALOAD v9ba
    0x9bc: v9bc(0xff) = CONST 
    0x9bf: v9bf = AND v9bb, v9bc(0xff)
    0x9c1: v9c1 = EQ v9bb, v9bf
    0x9c2: v9c2(0x9c9) = CONST 
    0x9c5: JUMPI v9c2(0x9c9), v9c1

    Begin block 0x9c6
    prev=[0x9a6], succ=[]
    =================================
    0x9c6: v9c6(0x0) = CONST 
    0x9c8: REVERT v9c6(0x0), v9c6(0x0)

    Begin block 0x9c9
    prev=[0x9a6], succ=[0x3a6]
    =================================
    0x9d4: v9d4(0xa0) = CONST 
    0x9d7: v9d7 = ADD v3a0(0x4), v9d4(0xa0)
    0x9d8: v9d8 = CALLDATALOAD v9d7
    0x9db: v9db(0xc0) = CONST 
    0x9df: v9df = ADD v3a0(0x4), v9db(0xc0)
    0x9e0: v9e0 = CALLDATALOAD v9df
    0x9e5: JUMP v39c(0x3a6)

    Begin block 0x3a6
    prev=[0x9c9], succ=[0x58f]
    =================================
    0x3a7: v3a7(0x58f) = CONST 
    0x3aa: JUMP v3a7(0x58f)

    Begin block 0x58f
    prev=[0x3a6], succ=[0x60f, 0x61b]
    =================================
    0x590: v590(0x40) = CONST 
    0x593: v593 = MLOAD v590(0x40)
    0x596: v596 = ADD v590(0x40), v593
    0x599: MSTORE v590(0x40), v596
    0x59a: v59a(0xc) = CONST 
    0x59d: MSTORE v593, v59a(0xc)
    0x59e: v59e(0x5772617070656420426572610000000000000000000000000000000000000000) = CONST 
    0x5bf: v5bf(0x20) = CONST 
    0x5c3: v5c3 = ADD v593, v5bf(0x20)
    0x5c4: MSTORE v5c3, v59e(0x5772617070656420426572610000000000000000000000000000000000000000)
    0x5c5: v5c5(0xb6c9387dd48cdde7d71a807357f57f1fef05232a4af3ed7fdf1f050c8e1a69fe) = CONST 
    0x5e6: v5e6(0xc89efdaa54c0f20c7adf612882df0950f5a951637e0307cdcb4c672f298b8bc6) = CONST 
    0x607: v607 = TIMESTAMP 
    0x609: v609 = LT v9b4, v607
    0x60a: v60a = ISZERO v609
    0x60b: v60b(0x61b) = CONST 
    0x60e: JUMPI v60b(0x61b), v60a

    Begin block 0x60f
    prev=[0x58f], succ=[]
    =================================
    0x60f: v60f(0x1a15a3cc) = CONST 
    0x614: v614(0x0) = CONST 
    0x615: MSTORE v614(0x0), v60f(0x1a15a3cc)
    0x616: v616(0x4) = CONST 
    0x618: v618(0x1c) = CONST 
    0x61a: REVERT v618(0x1c), v616(0x4)

    Begin block 0x61b
    prev=[0x58f], succ=[0x6f7, 0x703]
    =================================
    0x61c: v61c(0x40) = CONST 
    0x61e: v61e = MLOAD v61c(0x40)
    0x620: v620(0x60) = CONST 
    0x622: v622 = SHL v620(0x60), v997_0
    0x623: v623(0x60) = CONST 
    0x625: v625 = SHR v623(0x60), v622
    0x629: v629(0x60) = CONST 
    0x62b: v62b = SHL v629(0x60), v9a5_0
    0x62c: v62c(0x60) = CONST 
    0x62e: v62e = SHR v62c(0x60), v62b
    0x631: v631(0x383775081901) = CONST 
    0x638: v638(0xe) = CONST 
    0x63a: MSTORE v638(0xe), v631(0x383775081901)
    0x63c: v63c(0x0) = CONST 
    0x63d: MSTORE v63c(0x0), v625
    0x63e: v63e(0x20) = CONST 
    0x640: v640(0xc) = CONST 
    0x642: v642 = SHA3 v640(0xc), v63e(0x20)
    0x644: v644 = SLOAD v642
    0x645: v645(0x8b73c3c69bb8fe3d512ecc4cf759cc79239f7b179b0ffacaa9a75d522b39400f) = CONST 
    0x667: MSTORE v61e, v645(0x8b73c3c69bb8fe3d512ecc4cf759cc79239f7b179b0ffacaa9a75d522b39400f)
    0x669: v669(0x20) = CONST 
    0x66c: v66c = ADD v61e, v669(0x20)
    0x66d: MSTORE v66c, v5c5(0xb6c9387dd48cdde7d71a807357f57f1fef05232a4af3ed7fdf1f050c8e1a69fe)
    0x66f: v66f(0x40) = CONST 
    0x672: v672 = ADD v61e, v66f(0x40)
    0x673: MSTORE v672, v5e6(0xc89efdaa54c0f20c7adf612882df0950f5a951637e0307cdcb4c672f298b8bc6)
    0x674: v674 = CHAINID 
    0x675: v675(0x60) = CONST 
    0x678: v678 = ADD v61e, v675(0x60)
    0x679: MSTORE v678, v674
    0x67a: v67a = ADDRESS 
    0x67b: v67b(0x80) = CONST 
    0x67e: v67e = ADD v61e, v67b(0x80)
    0x67f: MSTORE v67e, v67a
    0x680: v680(0xa0) = CONST 
    0x683: v683 = SHA3 v61e, v680(0xa0)
    0x684: v684(0x2e) = CONST 
    0x686: MSTORE v684(0x2e), v683
    0x687: v687(0x6e71edae12b1b97f4d1f60370fef10105fa2faae0126114a169c64845d6126c9) = CONST 
    0x6a9: MSTORE v61e, v687(0x6e71edae12b1b97f4d1f60370fef10105fa2faae0126114a169c64845d6126c9)
    0x6ab: v6ab(0x20) = CONST 
    0x6ae: v6ae = ADD v61e, v6ab(0x20)
    0x6af: MSTORE v6ae, v625
    0x6b1: v6b1(0x40) = CONST 
    0x6b4: v6b4 = ADD v61e, v6b1(0x40)
    0x6b5: MSTORE v6b4, v62e
    0x6b7: v6b7(0x60) = CONST 
    0x6ba: v6ba = ADD v61e, v6b7(0x60)
    0x6bb: MSTORE v6ba, v9ad
    0x6bd: v6bd(0x80) = CONST 
    0x6c0: v6c0 = ADD v61e, v6bd(0x80)
    0x6c1: MSTORE v6c0, v644
    0x6c3: v6c3(0xa0) = CONST 
    0x6c6: v6c6 = ADD v61e, v6c3(0xa0)
    0x6c7: MSTORE v6c6, v9b4
    0x6c8: v6c8(0xc0) = CONST 
    0x6cb: v6cb = SHA3 v61e, v6c8(0xc0)
    0x6cc: v6cc(0x4e) = CONST 
    0x6ce: MSTORE v6cc(0x4e), v6cb
    0x6cf: v6cf(0x42) = CONST 
    0x6d1: v6d1(0x2c) = CONST 
    0x6d3: v6d3 = SHA3 v6d1(0x2c), v6cf(0x42)
    0x6d4: v6d4(0x0) = CONST 
    0x6d5: MSTORE v6d4(0x0), v6d3
    0x6d7: v6d7(0xff) = CONST 
    0x6d9: v6d9 = AND v6d7(0xff), v9bb
    0x6da: v6da(0x20) = CONST 
    0x6dc: MSTORE v6da(0x20), v6d9
    0x6de: v6de(0x40) = CONST 
    0x6e0: MSTORE v6de(0x40), v9d8
    0x6e2: v6e2(0x60) = CONST 
    0x6e4: MSTORE v6e2(0x60), v9e0
    0x6e5: v6e5(0x20) = CONST 
    0x6e8: v6e8(0x80) = CONST 
    0x6ea: v6ea(0x0) = CONST 
    0x6eb: v6eb(0x1) = CONST 
    0x6ed: v6ed = GAS 
    0x6ee: v6ee = STATICCALL v6ed, v6eb(0x1), v6ea(0x0), v6e8(0x80), v6e5(0x20), v6e5(0x20)
    0x6f0: v6f0 = RETURNDATASIZE 
    0x6f1: v6f1 = MLOAD v6f0
    0x6f2: v6f2 = EQ v6f1, v625
    0x6f3: v6f3(0x703) = CONST 
    0x6f6: JUMPI v6f3(0x703), v6f2

    Begin block 0x6f7
    prev=[0x61b], succ=[]
    =================================
    0x6f7: v6f7(0xddafbaef) = CONST 
    0x6fc: v6fc(0x0) = CONST 
    0x6fd: MSTORE v6fc(0x0), v6f7(0xddafbaef)
    0x6fe: v6fe(0x4) = CONST 
    0x700: v700(0x1c) = CONST 
    0x702: REVERT v700(0x1c), v6fe(0x4)

    Begin block 0x703
    prev=[0x61b], succ=[0x52a3]
    =================================
    0x704: v704 = ADD v6ee, v644
    0x706: SSTORE v642, v704
    0x707: v707(0x7f5e9f200000000000000000000000000000000000000000) = CONST 
    0x721: v721 = OR v62e, v707(0x7f5e9f200000000000000000000000000000000000000000)
    0x722: v722(0x40) = CONST 
    0x724: MSTORE v722(0x40), v721
    0x725: v725(0x34) = CONST 
    0x727: v727(0x2c) = CONST 
    0x729: v729 = SHA3 v727(0x2c), v725(0x34)
    0x72c: SSTORE v729, v9ad
    0x72f: v72f(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x750: v750(0x20) = CONST 
    0x752: v752(0x60) = CONST 
    0x755: v755 = ADD v61e, v752(0x60)
    0x756: LOG3 v755, v750(0x20), v72f(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v625, v62e
    0x757: v757(0x40) = CONST 
    0x759: MSTORE v757(0x40), v61e
    0x75c: v75c(0x0) = CONST 
    0x75d: v75d(0x60) = CONST 
    0x75f: MSTORE v75d(0x60), v75c(0x0)
    0x767: JUMP v399(0x52a3)

    Begin block 0x52a3
    prev=[0x703], succ=[]
    =================================
    0x52a4: STOP 

}

function allowance(address,address)() public {
    Begin block 0x3ab
    prev=[], succ=[0x3b3, 0x3b6]
    =================================
    0x3ac: v3ac = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ac
    0x3af: v3af(0x3b6) = CONST 
    0x3b2: JUMPI v3af(0x3b6), v3ae

    Begin block 0x3b3
    prev=[0x3ab], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b5: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b6
    prev=[0x3ab], succ=[0x3c5]
    =================================
    0x3b8: v3b8(0x52c4) = CONST 
    0x3bb: v3bb(0x3c5) = CONST 
    0x3be: v3be = CALLDATASIZE 
    0x3bf: v3bf(0x4) = CONST 
    0x3c1: v3c1(0x9e6) = CONST 
    0x3c4: v3c4_0, v3c4_1 = CALLPRIVATE v3c1(0x9e6), v3bf(0x4), v3be, v3bb(0x3c5)

    Begin block 0x3c5
    prev=[0x3b6], succ=[0x52c4]
    =================================
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: MSTORE v3c6(0x20), v3c4_0
    0x3c9: v3c9(0x7f5e9f20) = CONST 
    0x3ce: v3ce(0xc) = CONST 
    0x3d2: MSTORE v3ce(0xc), v3c9(0x7f5e9f20)
    0x3d3: v3d3(0x0) = CONST 
    0x3d7: MSTORE v3d3(0x0), v3c4_1
    0x3d8: v3d8(0x34) = CONST 
    0x3db: v3db = SHA3 v3ce(0xc), v3d8(0x34)
    0x3dc: v3dc = SLOAD v3db
    0x3de: JUMP v3b8(0x52c4)

    Begin block 0x52c4
    prev=[0x3c5], succ=[0x13d0x3ab]
    =================================
    0x52c5: v52c5(0x40) = CONST 
    0x52c7: v52c7 = MLOAD v52c5(0x40)
    0x52ca: MSTORE v52c7, v3dc
    0x52cb: v52cb(0x20) = CONST 
    0x52cd: v52cd = ADD v52cb(0x20), v52c7
    0x52ce: v52ce(0x13d) = CONST 
    0x52d1: JUMP v52ce(0x13d)

    Begin block 0x13d0x3ab
    prev=[0x52c4], succ=[]
    =================================
    0x13e0x3ab: v3ab13e(0x40) = CONST 
    0x1400x3ab: v3ab140 = MLOAD v3ab13e(0x40)
    0x1430x3ab: v3ab143 = SUB v52cd, v3ab140
    0x1450x3ab: RETURN v3ab140, v3ab143

}

function 0x3df(v3dfarg0) private {
    Begin block 0x3df
    prev=[], succ=[0x768]
    =================================
    0x3e0: v3e0(0x3e9) = CONST 
    0x3e3: v3e3 = CALLER 
    0x3e4: v3e4 = CALLVALUE 
    0x3e5: v3e5(0x768) = CONST 
    0x3e8: JUMP v3e5(0x768)

    Begin block 0x768
    prev=[0x3df], succ=[0x77f, 0x78b]
    =================================
    0x769: v769(0x5345cdf77eb68f44c) = CONST 
    0x773: v773 = SLOAD v769(0x5345cdf77eb68f44c)
    0x776: v776 = ADD v773, v3e4
    0x779: v779 = LT v776, v773
    0x77a: v77a = ISZERO v779
    0x77b: v77b(0x78b) = CONST 
    0x77e: JUMPI v77b(0x78b), v77a

    Begin block 0x77f
    prev=[0x768], succ=[]
    =================================
    0x77f: v77f(0xe5cfe957) = CONST 
    0x784: v784(0x0) = CONST 
    0x785: MSTORE v784(0x0), v77f(0xe5cfe957)
    0x786: v786(0x4) = CONST 
    0x788: v788(0x1c) = CONST 
    0x78a: REVERT v788(0x1c), v786(0x4)

    Begin block 0x78b
    prev=[0x768], succ=[0x3e9]
    =================================
    0x78d: v78d(0x5345cdf77eb68f44c) = CONST 
    0x797: SSTORE v78d(0x5345cdf77eb68f44c), v776
    0x79a: v79a(0x87a211a2) = CONST 
    0x79f: v79f(0xc) = CONST 
    0x7a1: MSTORE v79f(0xc), v79a(0x87a211a2)
    0x7a3: v7a3(0x0) = CONST 
    0x7a4: MSTORE v7a3(0x0), v3e3
    0x7a5: v7a5(0x20) = CONST 
    0x7a7: v7a7(0xc) = CONST 
    0x7a9: v7a9 = SHA3 v7a7(0xc), v7a5(0x20)
    0x7ac: v7ac = SLOAD v7a9
    0x7ad: v7ad = ADD v7ac, v3e4
    0x7af: SSTORE v7a9, v7ad
    0x7b2: v7b2(0x20) = CONST 
    0x7b4: MSTORE v7b2(0x20), v3e4
    0x7b5: v7b5(0xc) = CONST 
    0x7b7: v7b7 = MLOAD v7b5(0xc)
    0x7b8: v7b8(0x60) = CONST 
    0x7ba: v7ba = SHR v7b8(0x60), v7b7
    0x7bb: v7bb(0x0) = CONST 
    0x7bc: v7bc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x7dd: v7dd(0x20) = CONST 
    0x7e0: LOG3 v7dd(0x20), v7dd(0x20), v7bc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7bb(0x0), v7ba
    0x7e3: JUMP v3e0(0x3e9)

    Begin block 0x3e9
    prev=[0x78b], succ=[]
    =================================
    0x3ea: RETURNPRIVATE v3dfarg0

}

function 0x4f2(v4f2arg0, v4f2arg1) private {
    Begin block 0x4f2
    prev=[], succ=[0x7e4]
    =================================
    0x4f3: v4f3(0x4fc) = CONST 
    0x4f6: v4f6 = CALLER 
    0x4f8: v4f8(0x7e4) = CONST 
    0x4fb: JUMP v4f8(0x7e4)

    Begin block 0x7e4
    prev=[0x4f2], succ=[0x7ff, 0x80b]
    =================================
    0x7e5: v7e5(0x87a211a2) = CONST 
    0x7ea: v7ea(0xc) = CONST 
    0x7ec: MSTORE v7ea(0xc), v7e5(0x87a211a2)
    0x7ee: v7ee(0x0) = CONST 
    0x7ef: MSTORE v7ee(0x0), v4f6
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2(0xc) = CONST 
    0x7f4: v7f4 = SHA3 v7f2(0xc), v7f0(0x20)
    0x7f6: v7f6 = SLOAD v7f4
    0x7f9: v7f9 = GT v4f2arg0, v7f6
    0x7fa: v7fa = ISZERO v7f9
    0x7fb: v7fb(0x80b) = CONST 
    0x7fe: JUMPI v7fb(0x80b), v7fa

    Begin block 0x7ff
    prev=[0x7e4], succ=[]
    =================================
    0x7ff: v7ff(0xf4d678b8) = CONST 
    0x804: v804(0x0) = CONST 
    0x805: MSTORE v804(0x0), v7ff(0xf4d678b8)
    0x806: v806(0x4) = CONST 
    0x808: v808(0x1c) = CONST 
    0x80a: REVERT v808(0x1c), v806(0x4)

    Begin block 0x80b
    prev=[0x7e4], succ=[0x4fc]
    =================================
    0x80e: v80e = SUB v7f6, v4f2arg0
    0x810: SSTORE v7f4, v80e
    0x811: v811(0x5345cdf77eb68f44c) = CONST 
    0x81c: v81c = SLOAD v811(0x5345cdf77eb68f44c)
    0x81f: v81f = SUB v81c, v4f2arg0
    0x821: SSTORE v811(0x5345cdf77eb68f44c), v81f
    0x822: v822(0x0) = CONST 
    0x825: MSTORE v822(0x0), v4f2arg0
    0x826: v826(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x83c: v83c = AND v4f6, v826(0xffffffffffffffffffffffffffffffffffffffff)
    0x83d: v83d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x85e: v85e(0x20) = CONST 
    0x861: LOG3 v822(0x0), v85e(0x20), v83d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v83c, v822(0x0)
    0x864: JUMP v4f3(0x4fc)

    Begin block 0x4fc
    prev=[0x80b], succ=[0x509, 0x515]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x4fe: v4fe = CODESIZE 
    0x4ff: v4ff(0x0) = CONST 
    0x500: v500 = CODESIZE 
    0x502: v502 = CALLER 
    0x503: v503 = GAS 
    0x504: v504 = CALL v503, v502, v4f2arg0, v500, v4ff(0x0), v4fe, v4fd(0x0)
    0x505: v505(0x515) = CONST 
    0x508: JUMPI v505(0x515), v504

    Begin block 0x509
    prev=[0x4fc], succ=[]
    =================================
    0x509: v509(0xb12d13eb) = CONST 
    0x50e: v50e(0x0) = CONST 
    0x50f: MSTORE v50e(0x0), v509(0xb12d13eb)
    0x510: v510(0x4) = CONST 
    0x512: v512(0x1c) = CONST 
    0x514: REVERT v512(0x1c), v510(0x4)

    Begin block 0x515
    prev=[0x4fc], succ=[]
    =================================
    0x517: RETURNPRIVATE v4f2arg1

}

function 0x8b8(v8b8arg0, v8b8arg1) private {
    Begin block 0x8b8
    prev=[], succ=[0x8d8, 0x8db]
    =================================
    0x8ba: v8ba = CALLDATALOAD v8b8arg0
    0x8bb: v8bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d1: v8d1 = AND v8ba, v8bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d3: v8d3 = EQ v8ba, v8d1
    0x8d4: v8d4(0x8db) = CONST 
    0x8d7: JUMPI v8d4(0x8db), v8d3

    Begin block 0x8d8
    prev=[0x8b8], succ=[]
    =================================
    0x8d8: v8d8(0x0) = CONST 
    0x8da: REVERT v8d8(0x0), v8d8(0x0)

    Begin block 0x8db
    prev=[0x8b8], succ=[]
    =================================
    0x8df: RETURNPRIVATE v8b8arg1, v8ba

}

function 0x8e0(v8e0arg0, v8e0arg1, v8e0arg2) private {
    Begin block 0x8e0
    prev=[], succ=[0x8ee, 0x8f1]
    =================================
    0x8e1: v8e1(0x0) = CONST 
    0x8e3: v8e3(0x40) = CONST 
    0x8e7: v8e7 = SUB v8e0arg1, v8e0arg0
    0x8e8: v8e8 = SLT v8e7, v8e3(0x40)
    0x8e9: v8e9 = ISZERO v8e8
    0x8ea: v8ea(0x8f1) = CONST 
    0x8ed: JUMPI v8ea(0x8f1), v8e9

    Begin block 0x8ee
    prev=[0x8e0], succ=[]
    =================================
    0x8ee: v8ee(0x0) = CONST 
    0x8f0: REVERT v8ee(0x0), v8ee(0x0)

    Begin block 0x8f1
    prev=[0x8e0], succ=[0x8fa]
    =================================
    0x8f2: v8f2(0x8fa) = CONST 
    0x8f6: v8f6(0x8b8) = CONST 
    0x8f9: v8f9_0 = CALLPRIVATE v8f6(0x8b8), v8e0arg0, v8f2(0x8fa)

    Begin block 0x8fa
    prev=[0x8f1], succ=[]
    =================================
    0x8fc: v8fc(0x20) = CONST 
    0x901: v901 = ADD v8fc(0x20), v8e0arg0
    0x902: v902 = CALLDATALOAD v901
    0x907: RETURNPRIVATE v8e0arg2, v902, v8f9_0

}

function 0x959(v959arg0, v959arg1, v959arg2) private {
    Begin block 0x959
    prev=[], succ=[0x966, 0x969]
    =================================
    0x95a: v95a(0x0) = CONST 
    0x95b: v95b(0x20) = CONST 
    0x95f: v95f = SUB v959arg1, v959arg0
    0x960: v960 = SLT v95f, v95b(0x20)
    0x961: v961 = ISZERO v960
    0x962: v962(0x969) = CONST 
    0x965: JUMPI v962(0x969), v961

    Begin block 0x966
    prev=[0x959], succ=[]
    =================================
    0x966: v966(0x0) = CONST 
    0x968: REVERT v966(0x0), v966(0x0)

    Begin block 0x969
    prev=[0x959], succ=[0x972]
    =================================
    0x96a: v96a(0x972) = CONST 
    0x96e: v96e(0x8b8) = CONST 
    0x971: v971_0 = CALLPRIVATE v96e(0x8b8), v959arg0, v96a(0x972)

    Begin block 0x972
    prev=[0x969], succ=[]
    =================================
    0x978: RETURNPRIVATE v959arg2, v971_0

}

function 0x9e6(v9e6arg0, v9e6arg1, v9e6arg2) private {
    Begin block 0x9e6
    prev=[], succ=[0x9f4, 0x9f7]
    =================================
    0x9e7: v9e7(0x0) = CONST 
    0x9e9: v9e9(0x40) = CONST 
    0x9ed: v9ed = SUB v9e6arg1, v9e6arg0
    0x9ee: v9ee = SLT v9ed, v9e9(0x40)
    0x9ef: v9ef = ISZERO v9ee
    0x9f0: v9f0(0x9f7) = CONST 
    0x9f3: JUMPI v9f0(0x9f7), v9ef

    Begin block 0x9f4
    prev=[0x9e6], succ=[]
    =================================
    0x9f4: v9f4(0x0) = CONST 
    0x9f6: REVERT v9f4(0x0), v9f4(0x0)

    Begin block 0x9f7
    prev=[0x9e6], succ=[0xa00]
    =================================
    0x9f8: v9f8(0xa00) = CONST 
    0x9fc: v9fc(0x8b8) = CONST 
    0x9ff: v9ff_0 = CALLPRIVATE v9fc(0x8b8), v9e6arg0, v9f8(0xa00)

    Begin block 0xa00
    prev=[0x9f7], succ=[0xa0e]
    =================================
    0xa03: va03(0xa0e) = CONST 
    0xa06: va06(0x20) = CONST 
    0xa09: va09 = ADD v9e6arg0, va06(0x20)
    0xa0a: va0a(0x8b8) = CONST 
    0xa0d: va0d_0 = CALLPRIVATE va0a(0x8b8), va09, va03(0xa0e)

    Begin block 0xa0e
    prev=[0xa00], succ=[]
    =================================
    0xa16: RETURNPRIVATE v9e6arg2, va0d_0, v9ff_0

}

function name()() public {
    Begin block 0xef
    prev=[], succ=[0xf7, 0xfa]
    =================================
    0xf0: vf0 = CALLVALUE 
    0xf2: vf2 = ISZERO vf0
    0xf3: vf3(0xfa) = CONST 
    0xf6: JUMPI vf3(0xfa), vf2

    Begin block 0xf7
    prev=[0xef], succ=[]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xf9: REVERT vf7(0x0), vf7(0x0)

    Begin block 0xfa
    prev=[0xef], succ=[0x1300xef]
    =================================
    0xfc: vfc(0x40) = CONST 
    0xff: vff = MLOAD vfc(0x40)
    0x102: v102 = ADD vfc(0x40), vff
    0x105: MSTORE vfc(0x40), v102
    0x106: v106(0xc) = CONST 
    0x109: MSTORE vff, v106(0xc)
    0x10a: v10a(0x5772617070656420426572610000000000000000000000000000000000000000) = CONST 
    0x12b: v12b(0x20) = CONST 
    0x12e: v12e = ADD vff, v12b(0x20)
    0x12f: MSTORE v12e, v10a(0x5772617070656420426572610000000000000000000000000000000000000000)
    0x1466: v1466(0x130) = CONST 
    0x1486: JUMP v1466(0x130)

    Begin block 0x1300xef
    prev=[0xfa], succ=[0x8650xef]
    =================================
    0x1310xef: vef131(0x40) = CONST 
    0x1330xef: vef133 = MLOAD vef131(0x40)
    0x1340xef: vef134(0x13d) = CONST 
    0x1390xef: vef139(0x865) = CONST 
    0x13c0xef: JUMP vef139(0x865)

    Begin block 0x8650xef
    prev=[0x1300xef], succ=[0x13d0xef]
    =================================
    0x8660xef: vef866(0x20) = CONST 
    0x8690xef: MSTORE vef133, vef866(0x20)
    0x86a0xef: vef86a(0x0) = CONST 
    0x86c0xef: vef86c = MLOAD vff
    0x86e0xef: vef86e(0x20) = CONST 
    0x8710xef: vef871 = ADD vef133, vef86e(0x20)
    0x8720xef: MSTORE vef871, vef86c
    0x8740xef: vef874(0x20) = CONST 
    0x8770xef: vef877 = ADD vff, vef874(0x20)
    0x8780xef: vef878(0x40) = CONST 
    0x87b0xef: vef87b = ADD vef133, vef878(0x40)
    0x87c0xef: MCOPY vef87b, vef877, vef86c
    0x87d0xef: vef87d(0x0) = CONST 
    0x87e0xef: vef87e(0x40) = CONST 
    0x8820xef: vef882 = ADD vef133, vef86c
    0x8830xef: vef883 = ADD vef882, vef87e(0x40)
    0x8840xef: MSTORE vef883, vef87d(0x0)
    0x8850xef: vef885(0x40) = CONST 
    0x8870xef: vef887(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = CONST 
    0x8a80xef: vef8a8(0x1f) = CONST 
    0x8ab0xef: vef8ab = ADD vef86c, vef8a8(0x1f)
    0x8ac0xef: vef8ac = AND vef8ab, vef887(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x8ae0xef: vef8ae = ADD vef133, vef8ac
    0x8af0xef: vef8af = ADD vef8ae, vef885(0x40)
    0x8b70xef: JUMP vef134(0x13d)

    Begin block 0x13d0xef
    prev=[0x8650xef], succ=[]
    =================================
    0x13e0xef: vef13e(0x40) = CONST 
    0x1400xef: vef140 = MLOAD vef13e(0x40)
    0x1430xef: vef143 = SUB vef8af, vef140
    0x1450xef: RETURN vef140, vef143

}

