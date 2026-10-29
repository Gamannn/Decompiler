// ---- Gigahorse recovered facts ----
// Contract: b05_contract_173
// Public functions (19):
//   MAX_SUPPLY()  [0x32cb6b0c]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   etherProceeds()  [0x801aba56]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   rate()  [0x2c4e722e]
//   setRate(uint256)  [0x34fcf437]
//   symbol()  [0x95d89b41]
//   totalFundingSupply()  [0xa93b5331]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   version()  [0x54fd4d50]
//   withdrawCoinToOwner(uint256)  [0x7943f2ec]
// Storage (7 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (2):
//   setRate(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x24370]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x18570: v18570(0x24370) = CONST 
    0x18590: JUMPI v18570(0x24370), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x24d70]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x18f70: v18f70(0x24d70) = CONST 
    0x18f90: JUMPI v18f70(0x24d70), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x25770]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x19970: v19970(0x25770) = CONST 
    0x19990: JUMPI v19970(0x25770), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x26170]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x1a370: v1a370(0x26170) = CONST 
    0x1a390: JUMPI v1a370(0x26170), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x26b70]
    =================================
    0x58: v58(0x23b872dd) = CONST 
    0x5d: v5d = EQ v58(0x23b872dd), v35
    0x1ad70: v1ad70(0x26b70) = CONST 
    0x1ad90: JUMPI v1ad70(0x26b70), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x27570]
    =================================
    0x63: v63(0x2c4e722e) = CONST 
    0x68: v68 = EQ v63(0x2c4e722e), v35
    0x1b770: v1b770(0x27570) = CONST 
    0x1b790: JUMPI v1b770(0x27570), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x27f70]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x1c170: v1c170(0x27f70) = CONST 
    0x1c190: JUMPI v1c170(0x27f70), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x28970]
    =================================
    0x79: v79(0x32cb6b0c) = CONST 
    0x7e: v7e = EQ v79(0x32cb6b0c), v35
    0x1cb70: v1cb70(0x28970) = CONST 
    0x1cb90: JUMPI v1cb70(0x28970), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x29370]
    =================================
    0x84: v84(0x34fcf437) = CONST 
    0x89: v89 = EQ v84(0x34fcf437), v35
    0x1d570: v1d570(0x29370) = CONST 
    0x1d590: JUMPI v1d570(0x29370), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x29d70]
    =================================
    0x8f: v8f(0x54fd4d50) = CONST 
    0x94: v94 = EQ v8f(0x54fd4d50), v35
    0x1df70: v1df70(0x29d70) = CONST 
    0x1df90: JUMPI v1df70(0x29d70), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2a770]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x1e970: v1e970(0x2a770) = CONST 
    0x1e990: JUMPI v1e970(0x2a770), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2b170]
    =================================
    0xa5: va5(0x7943f2ec) = CONST 
    0xaa: vaa = EQ va5(0x7943f2ec), v35
    0x1f370: v1f370(0x2b170) = CONST 
    0x1f390: JUMPI v1f370(0x2b170), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2bb70]
    =================================
    0xb0: vb0(0x801aba56) = CONST 
    0xb5: vb5 = EQ vb0(0x801aba56), v35
    0x1fd70: v1fd70(0x2bb70) = CONST 
    0x1fd90: JUMPI v1fd70(0x2bb70), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2c570]
    =================================
    0xbb: vbb(0x8da5cb5b) = CONST 
    0xc0: vc0 = EQ vbb(0x8da5cb5b), v35
    0x20770: v20770(0x2c570) = CONST 
    0x20790: JUMPI v20770(0x2c570), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2cf70]
    =================================
    0xc6: vc6(0x95d89b41) = CONST 
    0xcb: vcb = EQ vc6(0x95d89b41), v35
    0x21170: v21170(0x2cf70) = CONST 
    0x21190: JUMPI v21170(0x2cf70), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2d970]
    =================================
    0xd1: vd1(0xa9059cbb) = CONST 
    0xd6: vd6 = EQ vd1(0xa9059cbb), v35
    0x21b70: v21b70(0x2d970) = CONST 
    0x21b90: JUMPI v21b70(0x2d970), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2e370]
    =================================
    0xdc: vdc(0xa93b5331) = CONST 
    0xe1: ve1 = EQ vdc(0xa93b5331), v35
    0x22570: v22570(0x2e370) = CONST 
    0x22590: JUMPI v22570(0x2e370), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2ed70]
    =================================
    0xe7: ve7(0xdd62ed3e) = CONST 
    0xec: vec = EQ ve7(0xdd62ed3e), v35
    0x22f70: v22f70(0x2ed70) = CONST 
    0x22f90: JUMPI v22f70(0x2ed70), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0x24370, 0x2f770]
    =================================
    0xf2: vf2(0xf2fde38b) = CONST 
    0xf7: vf7 = EQ vf2(0xf2fde38b), v35
    0x23970: v23970(0x2f770) = CONST 
    0x23990: JUMPI v23970(0x2f770), vf7

    Begin block 0x24370
    prev=[0x0, 0xf1], succ=[]
    =================================
    0x24390: v24390(0xfc) = CONST 
    0x243b0: CALLPRIVATE v24390(0xfc)

    Begin block 0x2f770
    prev=[0xf1], succ=[]
    =================================
    0x2f790: v2f790(0x64d) = CONST 
    0x2f7b0: CALLPRIVATE v2f790(0x64d)

    Begin block 0x2ed70
    prev=[0xe6], succ=[]
    =================================
    0x2ed90: v2ed90(0x5e1) = CONST 
    0x2edb0: CALLPRIVATE v2ed90(0x5e1)

    Begin block 0x2e370
    prev=[0xdb], succ=[]
    =================================
    0x2e390: v2e390(0x5b8) = CONST 
    0x2e3b0: CALLPRIVATE v2e390(0x5b8)

    Begin block 0x2d970
    prev=[0xd0], succ=[]
    =================================
    0x2d990: v2d990(0x55e) = CONST 
    0x2d9b0: CALLPRIVATE v2d990(0x55e)

    Begin block 0x2cf70
    prev=[0xc5], succ=[]
    =================================
    0x2cf90: v2cf90(0x4d0) = CONST 
    0x2cfb0: CALLPRIVATE v2cf90(0x4d0)

    Begin block 0x2c570
    prev=[0xba], succ=[]
    =================================
    0x2c590: v2c590(0x47b) = CONST 
    0x2c5b0: CALLPRIVATE v2c590(0x47b)

    Begin block 0x2bb70
    prev=[0xaf], succ=[]
    =================================
    0x2bb90: v2bb90(0x466) = CONST 
    0x2bbb0: CALLPRIVATE v2bb90(0x466)

    Begin block 0x2b170
    prev=[0xa4], succ=[]
    =================================
    0x2b190: v2b190(0x443) = CONST 
    0x2b1b0: CALLPRIVATE v2b190(0x443)

    Begin block 0x2a770
    prev=[0x99], succ=[]
    =================================
    0x2a790: v2a790(0x3f6) = CONST 
    0x2a7b0: CALLPRIVATE v2a790(0x3f6)

    Begin block 0x29d70
    prev=[0x8e], succ=[]
    =================================
    0x29d90: v29d90(0x368) = CONST 
    0x29db0: CALLPRIVATE v29d90(0x368)

    Begin block 0x29370
    prev=[0x83], succ=[]
    =================================
    0x29390: v29390(0x345) = CONST 
    0x293b0: CALLPRIVATE v29390(0x345)

    Begin block 0x28970
    prev=[0x78], succ=[]
    =================================
    0x28990: v28990(0x31c) = CONST 
    0x289b0: CALLPRIVATE v28990(0x31c)

    Begin block 0x27f70
    prev=[0x6d], succ=[]
    =================================
    0x27f90: v27f90(0x2f3) = CONST 
    0x27fb0: CALLPRIVATE v27f90(0x2f3)

    Begin block 0x27570
    prev=[0x62], succ=[]
    =================================
    0x27590: v27590(0x2ca) = CONST 
    0x275b0: CALLPRIVATE v27590(0x2ca)

    Begin block 0x26b70
    prev=[0x57], succ=[]
    =================================
    0x26b90: v26b90(0x251) = CONST 
    0x26bb0: CALLPRIVATE v26b90(0x251)

    Begin block 0x26170
    prev=[0x4c], succ=[]
    =================================
    0x26190: v26190(0x228) = CONST 
    0x261b0: CALLPRIVATE v26190(0x228)

    Begin block 0x25770
    prev=[0x41], succ=[]
    =================================
    0x25790: v25790(0x1ce) = CONST 
    0x257b0: CALLPRIVATE v25790(0x1ce)

    Begin block 0x24d70
    prev=[0xd], succ=[]
    =================================
    0x24d90: v24d90(0x140) = CONST 
    0x24db0: CALLPRIVATE v24d90(0x140)

}

function 0x123c(v123carg0, v123carg1, v123carg2) private {
    Begin block 0x123c
    prev=[], succ=[0x1249, 0x124a]
    =================================
    0x123d: v123d(0x0) = CONST 
    0x1241: v1241 = GT v123carg0, v123carg1
    0x1242: v1242 = ISZERO v1241
    0x1243: v1243 = ISZERO v1242
    0x1244: v1244 = ISZERO v1243
    0x1245: v1245(0x124a) = CONST 
    0x1248: JUMPI v1245(0x124a), v1244

    Begin block 0x1249
    prev=[0x123c], succ=[]
    =================================
    0x1249: THROW 

    Begin block 0x124a
    prev=[0x123c], succ=[]
    =================================
    0x124d: v124d = SUB v123carg1, v123carg0
    0x1254: RETURNPRIVATE v123carg2, v124d

}

function name()() public {
    Begin block 0x140
    prev=[], succ=[0x147, 0x14b]
    =================================
    0x141: v141 = CALLVALUE 
    0x142: v142 = ISZERO v141
    0x143: v143(0x14b) = CONST 
    0x146: JUMPI v143(0x14b), v142

    Begin block 0x147
    prev=[0x140], succ=[]
    =================================
    0x147: v147(0x0) = CONST 
    0x14a: REVERT v147(0x0), v147(0x0)

    Begin block 0x14b
    prev=[0x140], succ=[0x7ec]
    =================================
    0x14c: v14c(0x153) = CONST 
    0x14f: v14f(0x7ec) = CONST 
    0x152: JUMP v14f(0x7ec)

    Begin block 0x7ec
    prev=[0x14b], succ=[0x153]
    =================================
    0x7ed: v7ed(0x40) = CONST 
    0x7f0: v7f0 = MLOAD v7ed(0x40)
    0x7f3: v7f3 = ADD v7f0, v7ed(0x40)
    0x7f4: v7f4(0x40) = CONST 
    0x7f6: MSTORE v7f4(0x40), v7f3
    0x7f8: v7f8(0xe) = CONST 
    0x7fb: MSTORE v7f0, v7f8(0xe)
    0x7fc: v7fc(0x20) = CONST 
    0x7fe: v7fe = ADD v7fc(0x20), v7f0
    0x7ff: v7ff(0x4175746f6d6f62696c65636f696e000000000000000000000000000000000000) = CONST 
    0x821: MSTORE v7fe, v7ff(0x4175746f6d6f62696c65636f696e000000000000000000000000000000000000)
    0x824: JUMP v14c(0x153)

    Begin block 0x153
    prev=[0x7ec], succ=[0x178]
    =================================
    0x154: v154(0x40) = CONST 
    0x156: v156 = MLOAD v154(0x40)
    0x159: v159(0x20) = CONST 
    0x15b: v15b = ADD v159(0x20), v156
    0x15e: v15e = SUB v15b, v156
    0x160: MSTORE v156, v15e
    0x164: v164 = MLOAD v7f0
    0x166: MSTORE v15b, v164
    0x167: v167(0x20) = CONST 
    0x169: v169 = ADD v167(0x20), v15b
    0x16d: v16d = MLOAD v7f0
    0x16f: v16f(0x20) = CONST 
    0x171: v171 = ADD v16f(0x20), v7f0
    0x176: v176(0x0) = CONST 
    0x250e: v250e(0x178) = CONST 
    0x252e: JUMP v250e(0x178)

    Begin block 0x178
    prev=[0x153, 0x181], succ=[0x181, 0x193]
    =================================
    0x178_0x0: v178_0 = PHI v176(0x0), v18c
    0x17b: v17b = LT v178_0, v16d
    0x17c: v17c = ISZERO v17b
    0x17d: v17d(0x193) = CONST 
    0x180: JUMPI v17d(0x193), v17c

    Begin block 0x181
    prev=[0x178], succ=[0x178]
    =================================
    0x181_0x0: v181_0 = PHI v176(0x0), v18c
    0x183: v183 = ADD v171, v181_0
    0x184: v184 = MLOAD v183
    0x187: v187 = ADD v169, v181_0
    0x188: MSTORE v187, v184
    0x189: v189(0x20) = CONST 
    0x18c: v18c = ADD v181_0, v189(0x20)
    0x18f: v18f(0x178) = CONST 
    0x192: JUMP v18f(0x178)

    Begin block 0x193
    prev=[0x178], succ=[0x1a7, 0x1c0]
    =================================
    0x19c: v19c = ADD v16d, v169
    0x19e: v19e(0x1f) = CONST 
    0x1a0: v1a0 = AND v19e(0x1f), v16d
    0x1a2: v1a2 = ISZERO v1a0
    0x1a3: v1a3(0x1c0) = CONST 
    0x1a6: JUMPI v1a3(0x1c0), v1a2

    Begin block 0x1a7
    prev=[0x193], succ=[0x1c0]
    =================================
    0x1a9: v1a9 = SUB v19c, v1a0
    0x1ab: v1ab = MLOAD v1a9
    0x1ac: v1ac(0x1) = CONST 
    0x1af: v1af(0x20) = CONST 
    0x1b1: v1b1 = SUB v1af(0x20), v1a0
    0x1b2: v1b2(0x100) = CONST 
    0x1b5: v1b5 = EXP v1b2(0x100), v1b1
    0x1b6: v1b6 = SUB v1b5, v1ac(0x1)
    0x1b7: v1b7 = NOT v1b6
    0x1b8: v1b8 = AND v1b7, v1ab
    0x1ba: MSTORE v1a9, v1b8
    0x1bb: v1bb(0x20) = CONST 
    0x1bd: v1bd = ADD v1bb(0x20), v1a9
    0x2f0e: v2f0e(0x1c0) = CONST 
    0x2f2e: JUMP v2f0e(0x1c0)

    Begin block 0x1c0
    prev=[0x193, 0x1a7], succ=[]
    =================================
    0x1c0_0x1: v1c0_1 = PHI v19c, v1bd
    0x1c6: v1c6(0x40) = CONST 
    0x1c8: v1c8 = MLOAD v1c6(0x40)
    0x1cb: v1cb = SUB v1c0_1, v1c8
    0x1cd: RETURN v1c8, v1cb

}

function approve(address,uint256)() public {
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
    prev=[0x1ce], succ=[0x825]
    =================================
    0x1da: v1da(0x20e) = CONST 
    0x1dd: v1dd(0x4) = CONST 
    0x1e1: v1e1 = CALLDATALOAD v1dd(0x4)
    0x1e2: v1e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f7: v1f7 = AND v1e2(0xffffffffffffffffffffffffffffffffffffffff), v1e1
    0x1f9: v1f9(0x20) = CONST 
    0x1fb: v1fb(0x24) = ADD v1f9(0x20), v1dd(0x4)
    0x200: v200 = CALLDATALOAD v1fb(0x24)
    0x202: v202(0x20) = CONST 
    0x204: v204(0x44) = ADD v202(0x20), v1fb(0x24)
    0x20a: v20a(0x825) = CONST 
    0x20d: JUMP v20a(0x825)

    Begin block 0x825
    prev=[0x1d9], succ=[0x20e]
    =================================
    0x826: v826(0x0) = CONST 
    0x829: v829(0x6) = CONST 
    0x82b: v82b(0x0) = CONST 
    0x82d: v82d = CALLER 
    0x82e: v82e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x843: v843 = AND v82e(0xffffffffffffffffffffffffffffffffffffffff), v82d
    0x844: v844(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x859: v859 = AND v844(0xffffffffffffffffffffffffffffffffffffffff), v843
    0x85b: MSTORE v82b(0x0), v859
    0x85c: v85c(0x20) = CONST 
    0x85e: v85e(0x20) = ADD v85c(0x20), v82b(0x0)
    0x861: MSTORE v85e(0x20), v829(0x6)
    0x862: v862(0x20) = CONST 
    0x864: v864(0x40) = ADD v862(0x20), v85e(0x20)
    0x865: v865(0x0) = CONST 
    0x867: v867 = SHA3 v865(0x0), v864(0x40)
    0x868: v868(0x0) = CONST 
    0x86b: v86b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x880: v880 = AND v86b(0xffffffffffffffffffffffffffffffffffffffff), v1f7
    0x881: v881(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x896: v896 = AND v881(0xffffffffffffffffffffffffffffffffffffffff), v880
    0x898: MSTORE v868(0x0), v896
    0x899: v899(0x20) = CONST 
    0x89b: v89b(0x20) = ADD v899(0x20), v868(0x0)
    0x89e: MSTORE v89b(0x20), v867
    0x89f: v89f(0x20) = CONST 
    0x8a1: v8a1(0x40) = ADD v89f(0x20), v89b(0x20)
    0x8a2: v8a2(0x0) = CONST 
    0x8a4: v8a4 = SHA3 v8a2(0x0), v8a1(0x40)
    0x8a7: SSTORE v8a4, v200
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bf: v8bf = AND v8aa(0xffffffffffffffffffffffffffffffffffffffff), v1f7
    0x8c0: v8c0 = CALLER 
    0x8c1: v8c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d6: v8d6 = AND v8c1(0xffffffffffffffffffffffffffffffffffffffff), v8c0
    0x8d7: v8d7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8f9: v8f9(0x40) = CONST 
    0x8fb: v8fb = MLOAD v8f9(0x40)
    0x8ff: MSTORE v8fb, v200
    0x900: v900(0x20) = CONST 
    0x902: v902 = ADD v900(0x20), v8fb
    0x906: v906(0x40) = CONST 
    0x908: v908 = MLOAD v906(0x40)
    0x90b: v90b = SUB v902, v908
    0x90d: LOG3 v908, v90b, v8d7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v8d6, v8bf
    0x90e: v90e(0x1) = CONST 
    0x916: JUMP v1da(0x20e)

    Begin block 0x20e
    prev=[0x825], succ=[]
    =================================
    0x20f: v20f(0x40) = CONST 
    0x211: v211 = MLOAD v20f(0x40)
    0x214: v214 = ISZERO v90e(0x1)
    0x215: v215 = ISZERO v214
    0x216: v216 = ISZERO v215
    0x217: v217 = ISZERO v216
    0x219: MSTORE v211, v217
    0x21a: v21a(0x20) = CONST 
    0x21c: v21c = ADD v21a(0x20), v211
    0x220: v220(0x40) = CONST 
    0x222: v222 = MLOAD v220(0x40)
    0x225: v225 = SUB v21c, v222
    0x227: RETURN v222, v225

}

function totalSupply()() public {
    Begin block 0x228
    prev=[], succ=[0x22f, 0x233]
    =================================
    0x229: v229 = CALLVALUE 
    0x22a: v22a = ISZERO v229
    0x22b: v22b(0x233) = CONST 
    0x22e: JUMPI v22b(0x233), v22a

    Begin block 0x22f
    prev=[0x228], succ=[]
    =================================
    0x22f: v22f(0x0) = CONST 
    0x232: REVERT v22f(0x0), v22f(0x0)

    Begin block 0x233
    prev=[0x228], succ=[0x917]
    =================================
    0x234: v234(0x23b) = CONST 
    0x237: v237(0x917) = CONST 
    0x23a: JUMP v237(0x917)

    Begin block 0x917
    prev=[0x233], succ=[0x23b]
    =================================
    0x918: v918(0x0) = CONST 
    0x91a: v91a = SLOAD v918(0x0)
    0x91c: JUMP v234(0x23b)

    Begin block 0x23b
    prev=[0x917], succ=[]
    =================================
    0x23c: v23c(0x40) = CONST 
    0x23e: v23e = MLOAD v23c(0x40)
    0x242: MSTORE v23e, v91a
    0x243: v243(0x20) = CONST 
    0x245: v245 = ADD v243(0x20), v23e
    0x249: v249(0x40) = CONST 
    0x24b: v24b = MLOAD v249(0x40)
    0x24e: v24e = SUB v245, v24b
    0x250: RETURN v24b, v24e

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x251
    prev=[], succ=[0x258, 0x25c]
    =================================
    0x252: v252 = CALLVALUE 
    0x253: v253 = ISZERO v252
    0x254: v254(0x25c) = CONST 
    0x257: JUMPI v254(0x25c), v253

    Begin block 0x258
    prev=[0x251], succ=[]
    =================================
    0x258: v258(0x0) = CONST 
    0x25b: REVERT v258(0x0), v258(0x0)

    Begin block 0x25c
    prev=[0x251], succ=[0x91d]
    =================================
    0x25d: v25d(0x2b0) = CONST 
    0x260: v260(0x4) = CONST 
    0x264: v264 = CALLDATALOAD v260(0x4)
    0x265: v265(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27a: v27a = AND v265(0xffffffffffffffffffffffffffffffffffffffff), v264
    0x27c: v27c(0x20) = CONST 
    0x27e: v27e(0x24) = ADD v27c(0x20), v260(0x4)
    0x283: v283 = CALLDATALOAD v27e(0x24)
    0x284: v284(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x299: v299 = AND v284(0xffffffffffffffffffffffffffffffffffffffff), v283
    0x29b: v29b(0x20) = CONST 
    0x29d: v29d(0x44) = ADD v29b(0x20), v27e(0x24)
    0x2a2: v2a2 = CALLDATALOAD v29d(0x44)
    0x2a4: v2a4(0x20) = CONST 
    0x2a6: v2a6(0x64) = ADD v2a4(0x20), v29d(0x44)
    0x2ac: v2ac(0x91d) = CONST 
    0x2af: JUMP v2ac(0x91d)

    Begin block 0x91d
    prev=[0x25c], succ=[0x958, 0x95c]
    =================================
    0x91e: v91e(0x0) = CONST 
    0x921: v921(0x0) = CONST 
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x938: v938(0x0) = AND v923(0xffffffffffffffffffffffffffffffffffffffff), v921(0x0)
    0x93a: v93a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94f: v94f = AND v93a(0xffffffffffffffffffffffffffffffffffffffff), v299
    0x950: v950 = EQ v94f, v938(0x0)
    0x951: v951 = ISZERO v950
    0x952: v952 = ISZERO v951
    0x953: v953 = ISZERO v952
    0x954: v954(0x95c) = CONST 
    0x957: JUMPI v954(0x95c), v953

    Begin block 0x958
    prev=[0x91d], succ=[]
    =================================
    0x958: v958(0x0) = CONST 
    0x95b: REVERT v958(0x0), v958(0x0)

    Begin block 0x95c
    prev=[0x91d], succ=[0xa2d]
    =================================
    0x95d: v95d(0x6) = CONST 
    0x95f: v95f(0x0) = CONST 
    0x962: v962(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x977: v977 = AND v962(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x978: v978(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98d: v98d = AND v978(0xffffffffffffffffffffffffffffffffffffffff), v977
    0x98f: MSTORE v95f(0x0), v98d
    0x990: v990(0x20) = CONST 
    0x992: v992(0x20) = ADD v990(0x20), v95f(0x0)
    0x995: MSTORE v992(0x20), v95d(0x6)
    0x996: v996(0x20) = CONST 
    0x998: v998(0x40) = ADD v996(0x20), v992(0x20)
    0x999: v999(0x0) = CONST 
    0x99b: v99b = SHA3 v999(0x0), v998(0x40)
    0x99c: v99c(0x0) = CONST 
    0x99e: v99e = CALLER 
    0x99f: v99f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b4: v9b4 = AND v99f(0xffffffffffffffffffffffffffffffffffffffff), v99e
    0x9b5: v9b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ca: v9ca = AND v9b5(0xffffffffffffffffffffffffffffffffffffffff), v9b4
    0x9cc: MSTORE v99c(0x0), v9ca
    0x9cd: v9cd(0x20) = CONST 
    0x9cf: v9cf(0x20) = ADD v9cd(0x20), v99c(0x0)
    0x9d2: MSTORE v9cf(0x20), v99b
    0x9d3: v9d3(0x20) = CONST 
    0x9d5: v9d5(0x40) = ADD v9d3(0x20), v9cf(0x20)
    0x9d6: v9d6(0x0) = CONST 
    0x9d8: v9d8 = SHA3 v9d6(0x0), v9d5(0x40)
    0x9d9: v9d9 = SLOAD v9d8
    0x9dc: v9dc(0xa2d) = CONST 
    0x9e0: v9e0(0x5) = CONST 
    0x9e2: v9e2(0x0) = CONST 
    0x9e5: v9e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fa: v9fa = AND v9e5(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x9fb: v9fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa10: va10 = AND v9fb(0xffffffffffffffffffffffffffffffffffffffff), v9fa
    0xa12: MSTORE v9e2(0x0), va10
    0xa13: va13(0x20) = CONST 
    0xa15: va15(0x20) = ADD va13(0x20), v9e2(0x0)
    0xa18: MSTORE va15(0x20), v9e0(0x5)
    0xa19: va19(0x20) = CONST 
    0xa1b: va1b(0x40) = ADD va19(0x20), va15(0x20)
    0xa1c: va1c(0x0) = CONST 
    0xa1e: va1e = SHA3 va1c(0x0), va1b(0x40)
    0xa1f: va1f = SLOAD va1e
    0xa20: va20(0x123c) = CONST 
    0xa26: va26(0xffffffff) = CONST 
    0xa2b: va2b(0x123c) = AND va26(0xffffffff), va20(0x123c)
    0xa2c: va2c_0 = CALLPRIVATE va2b(0x123c), v2a2, va1f, v9dc(0xa2d)

    Begin block 0xa2d
    prev=[0x95c], succ=[0xac2]
    =================================
    0xa2e: va2e(0x5) = CONST 
    0xa30: va30(0x0) = CONST 
    0xa33: va33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa48: va48 = AND va33(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0xa49: va49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5e: va5e = AND va49(0xffffffffffffffffffffffffffffffffffffffff), va48
    0xa60: MSTORE va30(0x0), va5e
    0xa61: va61(0x20) = CONST 
    0xa63: va63(0x20) = ADD va61(0x20), va30(0x0)
    0xa66: MSTORE va63(0x20), va2e(0x5)
    0xa67: va67(0x20) = CONST 
    0xa69: va69(0x40) = ADD va67(0x20), va63(0x20)
    0xa6a: va6a(0x0) = CONST 
    0xa6c: va6c = SHA3 va6a(0x0), va69(0x40)
    0xa6f: SSTORE va6c, va2c_0
    0xa71: va71(0xac2) = CONST 
    0xa75: va75(0x5) = CONST 
    0xa77: va77(0x0) = CONST 
    0xa7a: va7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa8f: va8f = AND va7a(0xffffffffffffffffffffffffffffffffffffffff), v299
    0xa90: va90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa5: vaa5 = AND va90(0xffffffffffffffffffffffffffffffffffffffff), va8f
    0xaa7: MSTORE va77(0x0), vaa5
    0xaa8: vaa8(0x20) = CONST 
    0xaaa: vaaa(0x20) = ADD vaa8(0x20), va77(0x0)
    0xaad: MSTORE vaaa(0x20), va75(0x5)
    0xaae: vaae(0x20) = CONST 
    0xab0: vab0(0x40) = ADD vaae(0x20), vaaa(0x20)
    0xab1: vab1(0x0) = CONST 
    0xab3: vab3 = SHA3 vab1(0x0), vab0(0x40)
    0xab4: vab4 = SLOAD vab3
    0xab5: vab5(0x7ce) = CONST 
    0xabb: vabb(0xffffffff) = CONST 
    0xac0: vac0(0x7ce) = AND vabb(0xffffffff), vab5(0x7ce)
    0xac1: vac1_0 = CALLPRIVATE vac0(0x7ce), v2a2, vab4, va71(0xac2)

    Begin block 0xac2
    prev=[0xa2d], succ=[0xb18]
    =================================
    0xac3: vac3(0x5) = CONST 
    0xac5: vac5(0x0) = CONST 
    0xac8: vac8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xadd: vadd = AND vac8(0xffffffffffffffffffffffffffffffffffffffff), v299
    0xade: vade(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaf3: vaf3 = AND vade(0xffffffffffffffffffffffffffffffffffffffff), vadd
    0xaf5: MSTORE vac5(0x0), vaf3
    0xaf6: vaf6(0x20) = CONST 
    0xaf8: vaf8(0x20) = ADD vaf6(0x20), vac5(0x0)
    0xafb: MSTORE vaf8(0x20), vac3(0x5)
    0xafc: vafc(0x20) = CONST 
    0xafe: vafe(0x40) = ADD vafc(0x20), vaf8(0x20)
    0xaff: vaff(0x0) = CONST 
    0xb01: vb01 = SHA3 vaff(0x0), vafe(0x40)
    0xb04: SSTORE vb01, vac1_0
    0xb06: vb06(0xb18) = CONST 
    0xb0b: vb0b(0x123c) = CONST 
    0xb11: vb11(0xffffffff) = CONST 
    0xb16: vb16(0x123c) = AND vb11(0xffffffff), vb0b(0x123c)
    0xb17: vb17_0 = CALLPRIVATE vb16(0x123c), v2a2, v9d9, vb06(0xb18)

    Begin block 0xb18
    prev=[0xac2], succ=[0x2b0]
    =================================
    0xb19: vb19(0x6) = CONST 
    0xb1b: vb1b(0x0) = CONST 
    0xb1e: vb1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb33: vb33 = AND vb1e(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0xb34: vb34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb49: vb49 = AND vb34(0xffffffffffffffffffffffffffffffffffffffff), vb33
    0xb4b: MSTORE vb1b(0x0), vb49
    0xb4c: vb4c(0x20) = CONST 
    0xb4e: vb4e(0x20) = ADD vb4c(0x20), vb1b(0x0)
    0xb51: MSTORE vb4e(0x20), vb19(0x6)
    0xb52: vb52(0x20) = CONST 
    0xb54: vb54(0x40) = ADD vb52(0x20), vb4e(0x20)
    0xb55: vb55(0x0) = CONST 
    0xb57: vb57 = SHA3 vb55(0x0), vb54(0x40)
    0xb58: vb58(0x0) = CONST 
    0xb5a: vb5a = CALLER 
    0xb5b: vb5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb70: vb70 = AND vb5b(0xffffffffffffffffffffffffffffffffffffffff), vb5a
    0xb71: vb71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb86: vb86 = AND vb71(0xffffffffffffffffffffffffffffffffffffffff), vb70
    0xb88: MSTORE vb58(0x0), vb86
    0xb89: vb89(0x20) = CONST 
    0xb8b: vb8b(0x20) = ADD vb89(0x20), vb58(0x0)
    0xb8e: MSTORE vb8b(0x20), vb57
    0xb8f: vb8f(0x20) = CONST 
    0xb91: vb91(0x40) = ADD vb8f(0x20), vb8b(0x20)
    0xb92: vb92(0x0) = CONST 
    0xb94: vb94 = SHA3 vb92(0x0), vb91(0x40)
    0xb97: SSTORE vb94, vb17_0
    0xb9a: vb9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbaf: vbaf = AND vb9a(0xffffffffffffffffffffffffffffffffffffffff), v299
    0xbb1: vbb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc6: vbc6 = AND vbb1(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0xbc7: vbc7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xbe9: vbe9(0x40) = CONST 
    0xbeb: vbeb = MLOAD vbe9(0x40)
    0xbef: MSTORE vbeb, v2a2
    0xbf0: vbf0(0x20) = CONST 
    0xbf2: vbf2 = ADD vbf0(0x20), vbeb
    0xbf6: vbf6(0x40) = CONST 
    0xbf8: vbf8 = MLOAD vbf6(0x40)
    0xbfb: vbfb = SUB vbf2, vbf8
    0xbfd: LOG3 vbf8, vbfb, vbc7(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbc6, vbaf
    0xbfe: vbfe(0x1) = CONST 
    0xc08: JUMP v25d(0x2b0)

    Begin block 0x2b0
    prev=[0xb18], succ=[]
    =================================
    0x2b1: v2b1(0x40) = CONST 
    0x2b3: v2b3 = MLOAD v2b1(0x40)
    0x2b6: v2b6 = ISZERO vbfe(0x1)
    0x2b7: v2b7 = ISZERO v2b6
    0x2b8: v2b8 = ISZERO v2b7
    0x2b9: v2b9 = ISZERO v2b8
    0x2bb: MSTORE v2b3, v2b9
    0x2bc: v2bc(0x20) = CONST 
    0x2be: v2be = ADD v2bc(0x20), v2b3
    0x2c2: v2c2(0x40) = CONST 
    0x2c4: v2c4 = MLOAD v2c2(0x40)
    0x2c7: v2c7 = SUB v2be, v2c4
    0x2c9: RETURN v2c4, v2c7

}

function rate()() public {
    Begin block 0x2ca
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2cb: v2cb = CALLVALUE 
    0x2cc: v2cc = ISZERO v2cb
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2ca], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2ca], succ=[0xc09]
    =================================
    0x2d6: v2d6(0x2dd) = CONST 
    0x2d9: v2d9(0xc09) = CONST 
    0x2dc: JUMP v2d9(0xc09)

    Begin block 0xc09
    prev=[0x2d5], succ=[0x2dd]
    =================================
    0xc0a: vc0a(0x2) = CONST 
    0xc0c: vc0c = SLOAD vc0a(0x2)
    0xc0e: JUMP v2d6(0x2dd)

    Begin block 0x2dd
    prev=[0xc09], succ=[]
    =================================
    0x2de: v2de(0x40) = CONST 
    0x2e0: v2e0 = MLOAD v2de(0x40)
    0x2e4: MSTORE v2e0, vc0c
    0x2e5: v2e5(0x20) = CONST 
    0x2e7: v2e7 = ADD v2e5(0x20), v2e0
    0x2eb: v2eb(0x40) = CONST 
    0x2ed: v2ed = MLOAD v2eb(0x40)
    0x2f0: v2f0 = SUB v2e7, v2ed
    0x2f2: RETURN v2ed, v2f0

}

function decimals()() public {
    Begin block 0x2f3
    prev=[], succ=[0x2fa, 0x2fe]
    =================================
    0x2f4: v2f4 = CALLVALUE 
    0x2f5: v2f5 = ISZERO v2f4
    0x2f6: v2f6(0x2fe) = CONST 
    0x2f9: JUMPI v2f6(0x2fe), v2f5

    Begin block 0x2fa
    prev=[0x2f3], succ=[]
    =================================
    0x2fa: v2fa(0x0) = CONST 
    0x2fd: REVERT v2fa(0x0), v2fa(0x0)

    Begin block 0x2fe
    prev=[0x2f3], succ=[0xc0f]
    =================================
    0x2ff: v2ff(0x306) = CONST 
    0x302: v302(0xc0f) = CONST 
    0x305: JUMP v302(0xc0f)

    Begin block 0xc0f
    prev=[0x2fe], succ=[0x306]
    =================================
    0xc10: vc10(0x12) = CONST 
    0xc13: JUMP v2ff(0x306)

    Begin block 0x306
    prev=[0xc0f], succ=[]
    =================================
    0x307: v307(0x40) = CONST 
    0x309: v309 = MLOAD v307(0x40)
    0x30d: MSTORE v309, vc10(0x12)
    0x30e: v30e(0x20) = CONST 
    0x310: v310 = ADD v30e(0x20), v309
    0x314: v314(0x40) = CONST 
    0x316: v316 = MLOAD v314(0x40)
    0x319: v319 = SUB v310, v316
    0x31b: RETURN v316, v319

}

function MAX_SUPPLY()() public {
    Begin block 0x31c
    prev=[], succ=[0x323, 0x327]
    =================================
    0x31d: v31d = CALLVALUE 
    0x31e: v31e = ISZERO v31d
    0x31f: v31f(0x327) = CONST 
    0x322: JUMPI v31f(0x327), v31e

    Begin block 0x323
    prev=[0x31c], succ=[]
    =================================
    0x323: v323(0x0) = CONST 
    0x326: REVERT v323(0x0), v323(0x0)

    Begin block 0x327
    prev=[0x31c], succ=[0xc14]
    =================================
    0x328: v328(0x32f) = CONST 
    0x32b: v32b(0xc14) = CONST 
    0x32e: JUMP v32b(0xc14)

    Begin block 0xc14
    prev=[0x327], succ=[0x32f]
    =================================
    0xc15: vc15(0x4) = CONST 
    0xc17: vc17 = SLOAD vc15(0x4)
    0xc19: JUMP v328(0x32f)

    Begin block 0x32f
    prev=[0xc14], succ=[]
    =================================
    0x330: v330(0x40) = CONST 
    0x332: v332 = MLOAD v330(0x40)
    0x336: MSTORE v332, vc17
    0x337: v337(0x20) = CONST 
    0x339: v339 = ADD v337(0x20), v332
    0x33d: v33d(0x40) = CONST 
    0x33f: v33f = MLOAD v33d(0x40)
    0x342: v342 = SUB v339, v33f
    0x344: RETURN v33f, v342

}

function setRate(uint256)() public {
    Begin block 0x345
    prev=[], succ=[0x34c, 0x350]
    =================================
    0x346: v346 = CALLVALUE 
    0x347: v347 = ISZERO v346
    0x348: v348(0x350) = CONST 
    0x34b: JUMPI v348(0x350), v347

    Begin block 0x34c
    prev=[0x345], succ=[]
    =================================
    0x34c: v34c(0x0) = CONST 
    0x34f: REVERT v34c(0x0), v34c(0x0)

    Begin block 0x350
    prev=[0x345], succ=[0xc1a]
    =================================
    0x351: v351(0x366) = CONST 
    0x354: v354(0x4) = CONST 
    0x358: v358 = CALLDATALOAD v354(0x4)
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c(0x24) = ADD v35a(0x20), v354(0x4)
    0x362: v362(0xc1a) = CONST 
    0x365: JUMP v362(0xc1a)

    Begin block 0xc1a
    prev=[0x350], succ=[0xc72, 0xc76]
    =================================
    0xc1b: vc1b(0x1) = CONST 
    0xc1d: vc1d(0x0) = CONST 
    0xc20: vc20 = SLOAD vc1b(0x1)
    0xc22: vc22(0x100) = CONST 
    0xc25: vc25(0x1) = EXP vc22(0x100), vc1d(0x0)
    0xc27: vc27 = DIV vc20, vc25(0x1)
    0xc28: vc28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3d: vc3d = AND vc28(0xffffffffffffffffffffffffffffffffffffffff), vc27
    0xc3e: vc3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc53: vc53 = AND vc3e(0xffffffffffffffffffffffffffffffffffffffff), vc3d
    0xc54: vc54 = CALLER 
    0xc55: vc55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6a: vc6a = AND vc55(0xffffffffffffffffffffffffffffffffffffffff), vc54
    0xc6b: vc6b = EQ vc6a, vc53
    0xc6c: vc6c = ISZERO vc6b
    0xc6d: vc6d = ISZERO vc6c
    0xc6e: vc6e(0xc76) = CONST 
    0xc71: JUMPI vc6e(0xc76), vc6d

    Begin block 0xc72
    prev=[0xc1a], succ=[]
    =================================
    0xc72: vc72(0x0) = CONST 
    0xc75: REVERT vc72(0x0), vc72(0x0)

    Begin block 0xc76
    prev=[0xc1a], succ=[0x366]
    =================================
    0xc78: vc78(0x2) = CONST 
    0xc7c: SSTORE vc78(0x2), v358
    0xc7f: JUMP v351(0x366)

    Begin block 0x366
    prev=[0xc76], succ=[]
    =================================
    0x367: STOP 

}

function version()() public {
    Begin block 0x368
    prev=[], succ=[0x36f, 0x373]
    =================================
    0x369: v369 = CALLVALUE 
    0x36a: v36a = ISZERO v369
    0x36b: v36b(0x373) = CONST 
    0x36e: JUMPI v36b(0x373), v36a

    Begin block 0x36f
    prev=[0x368], succ=[]
    =================================
    0x36f: v36f(0x0) = CONST 
    0x372: REVERT v36f(0x0), v36f(0x0)

    Begin block 0x373
    prev=[0x368], succ=[0xc80]
    =================================
    0x374: v374(0x37b) = CONST 
    0x377: v377(0xc80) = CONST 
    0x37a: JUMP v377(0xc80)

    Begin block 0xc80
    prev=[0x373], succ=[0x37b]
    =================================
    0xc81: vc81(0x40) = CONST 
    0xc84: vc84 = MLOAD vc81(0x40)
    0xc87: vc87 = ADD vc84, vc81(0x40)
    0xc88: vc88(0x40) = CONST 
    0xc8a: MSTORE vc88(0x40), vc87
    0xc8c: vc8c(0x3) = CONST 
    0xc8f: MSTORE vc84, vc8c(0x3)
    0xc90: vc90(0x20) = CONST 
    0xc92: vc92 = ADD vc90(0x20), vc84
    0xc93: vc93(0x312e300000000000000000000000000000000000000000000000000000000000) = CONST 
    0xcb5: MSTORE vc92, vc93(0x312e300000000000000000000000000000000000000000000000000000000000)
    0xcb8: JUMP v374(0x37b)

    Begin block 0x37b
    prev=[0xc80], succ=[0x3a0]
    =================================
    0x37c: v37c(0x40) = CONST 
    0x37e: v37e = MLOAD v37c(0x40)
    0x381: v381(0x20) = CONST 
    0x383: v383 = ADD v381(0x20), v37e
    0x386: v386 = SUB v383, v37e
    0x388: MSTORE v37e, v386
    0x38c: v38c = MLOAD vc84
    0x38e: MSTORE v383, v38c
    0x38f: v38f(0x20) = CONST 
    0x391: v391 = ADD v38f(0x20), v383
    0x395: v395 = MLOAD vc84
    0x397: v397(0x20) = CONST 
    0x399: v399 = ADD v397(0x20), vc84
    0x39e: v39e(0x0) = CONST 
    0x390e: v390e(0x3a0) = CONST 
    0x392e: JUMP v390e(0x3a0)

    Begin block 0x3a0
    prev=[0x37b, 0x3a9], succ=[0x3a9, 0x3bb]
    =================================
    0x3a0_0x0: v3a0_0 = PHI v39e(0x0), v3b4
    0x3a3: v3a3 = LT v3a0_0, v395
    0x3a4: v3a4 = ISZERO v3a3
    0x3a5: v3a5(0x3bb) = CONST 
    0x3a8: JUMPI v3a5(0x3bb), v3a4

    Begin block 0x3a9
    prev=[0x3a0], succ=[0x3a0]
    =================================
    0x3a9_0x0: v3a9_0 = PHI v39e(0x0), v3b4
    0x3ab: v3ab = ADD v399, v3a9_0
    0x3ac: v3ac = MLOAD v3ab
    0x3af: v3af = ADD v391, v3a9_0
    0x3b0: MSTORE v3af, v3ac
    0x3b1: v3b1(0x20) = CONST 
    0x3b4: v3b4 = ADD v3a9_0, v3b1(0x20)
    0x3b7: v3b7(0x3a0) = CONST 
    0x3ba: JUMP v3b7(0x3a0)

    Begin block 0x3bb
    prev=[0x3a0], succ=[0x3cf, 0x3e8]
    =================================
    0x3c4: v3c4 = ADD v395, v391
    0x3c6: v3c6(0x1f) = CONST 
    0x3c8: v3c8 = AND v3c6(0x1f), v395
    0x3ca: v3ca = ISZERO v3c8
    0x3cb: v3cb(0x3e8) = CONST 
    0x3ce: JUMPI v3cb(0x3e8), v3ca

    Begin block 0x3cf
    prev=[0x3bb], succ=[0x3e8]
    =================================
    0x3d1: v3d1 = SUB v3c4, v3c8
    0x3d3: v3d3 = MLOAD v3d1
    0x3d4: v3d4(0x1) = CONST 
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9 = SUB v3d7(0x20), v3c8
    0x3da: v3da(0x100) = CONST 
    0x3dd: v3dd = EXP v3da(0x100), v3d9
    0x3de: v3de = SUB v3dd, v3d4(0x1)
    0x3df: v3df = NOT v3de
    0x3e0: v3e0 = AND v3df, v3d3
    0x3e2: MSTORE v3d1, v3e0
    0x3e3: v3e3(0x20) = CONST 
    0x3e5: v3e5 = ADD v3e3(0x20), v3d1
    0x430e: v430e(0x3e8) = CONST 
    0x432e: JUMP v430e(0x3e8)

    Begin block 0x3e8
    prev=[0x3bb, 0x3cf], succ=[]
    =================================
    0x3e8_0x1: v3e8_1 = PHI v3c4, v3e5
    0x3ee: v3ee(0x40) = CONST 
    0x3f0: v3f0 = MLOAD v3ee(0x40)
    0x3f3: v3f3 = SUB v3e8_1, v3f0
    0x3f5: RETURN v3f0, v3f3

}

function balanceOf(address)() public {
    Begin block 0x3f6
    prev=[], succ=[0x3fd, 0x401]
    =================================
    0x3f7: v3f7 = CALLVALUE 
    0x3f8: v3f8 = ISZERO v3f7
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3f6], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3f6], succ=[0xcb9]
    =================================
    0x402: v402(0x42d) = CONST 
    0x405: v405(0x4) = CONST 
    0x409: v409 = CALLDATALOAD v405(0x4)
    0x40a: v40a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41f: v41f = AND v40a(0xffffffffffffffffffffffffffffffffffffffff), v409
    0x421: v421(0x20) = CONST 
    0x423: v423(0x24) = ADD v421(0x20), v405(0x4)
    0x429: v429(0xcb9) = CONST 
    0x42c: JUMP v429(0xcb9)

    Begin block 0xcb9
    prev=[0x401], succ=[0x42d]
    =================================
    0xcba: vcba(0x0) = CONST 
    0xcbc: vcbc(0x5) = CONST 
    0xcbe: vcbe(0x0) = CONST 
    0xcc1: vcc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd6: vcd6 = AND vcc1(0xffffffffffffffffffffffffffffffffffffffff), v41f
    0xcd7: vcd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcec: vcec = AND vcd7(0xffffffffffffffffffffffffffffffffffffffff), vcd6
    0xcee: MSTORE vcbe(0x0), vcec
    0xcef: vcef(0x20) = CONST 
    0xcf1: vcf1(0x20) = ADD vcef(0x20), vcbe(0x0)
    0xcf4: MSTORE vcf1(0x20), vcbc(0x5)
    0xcf5: vcf5(0x20) = CONST 
    0xcf7: vcf7(0x40) = ADD vcf5(0x20), vcf1(0x20)
    0xcf8: vcf8(0x0) = CONST 
    0xcfa: vcfa = SHA3 vcf8(0x0), vcf7(0x40)
    0xcfb: vcfb = SLOAD vcfa
    0xd01: JUMP v402(0x42d)

    Begin block 0x42d
    prev=[0xcb9], succ=[]
    =================================
    0x42e: v42e(0x40) = CONST 
    0x430: v430 = MLOAD v42e(0x40)
    0x434: MSTORE v430, vcfb
    0x435: v435(0x20) = CONST 
    0x437: v437 = ADD v435(0x20), v430
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x440: v440 = SUB v437, v43d
    0x442: RETURN v43d, v440

}

function withdrawCoinToOwner(uint256)() public {
    Begin block 0x443
    prev=[], succ=[0x44a, 0x44e]
    =================================
    0x444: v444 = CALLVALUE 
    0x445: v445 = ISZERO v444
    0x446: v446(0x44e) = CONST 
    0x449: JUMPI v446(0x44e), v445

    Begin block 0x44a
    prev=[0x443], succ=[]
    =================================
    0x44a: v44a(0x0) = CONST 
    0x44d: REVERT v44a(0x0), v44a(0x0)

    Begin block 0x44e
    prev=[0x443], succ=[0x464]
    =================================
    0x44f: v44f(0x464) = CONST 
    0x452: v452(0x4) = CONST 
    0x456: v456 = CALLDATALOAD v452(0x4)
    0x458: v458(0x20) = CONST 
    0x45a: v45a(0x24) = ADD v458(0x20), v452(0x4)
    0x460: v460(0xd02) = CONST 
    0x463: CALLPRIVATE v460(0xd02), v456, v44f(0x464)

    Begin block 0x464
    prev=[0x44e], succ=[]
    =================================
    0x465: STOP 

}

function etherProceeds()() public {
    Begin block 0x466
    prev=[], succ=[0x46d, 0x471]
    =================================
    0x467: v467 = CALLVALUE 
    0x468: v468 = ISZERO v467
    0x469: v469(0x471) = CONST 
    0x46c: JUMPI v469(0x471), v468

    Begin block 0x46d
    prev=[0x466], succ=[]
    =================================
    0x46d: v46d(0x0) = CONST 
    0x470: REVERT v46d(0x0), v46d(0x0)

    Begin block 0x471
    prev=[0x466], succ=[0x479]
    =================================
    0x472: v472(0x479) = CONST 
    0x475: v475(0xd6d) = CONST 
    0x478: CALLPRIVATE v475(0xd6d), v472(0x479)

    Begin block 0x479
    prev=[0x471], succ=[]
    =================================
    0x47a: STOP 

}

function owner()() public {
    Begin block 0x47b
    prev=[], succ=[0x482, 0x486]
    =================================
    0x47c: v47c = CALLVALUE 
    0x47d: v47d = ISZERO v47c
    0x47e: v47e(0x486) = CONST 
    0x481: JUMPI v47e(0x486), v47d

    Begin block 0x482
    prev=[0x47b], succ=[]
    =================================
    0x482: v482(0x0) = CONST 
    0x485: REVERT v482(0x0), v482(0x0)

    Begin block 0x486
    prev=[0x47b], succ=[0xe22]
    =================================
    0x487: v487(0x48e) = CONST 
    0x48a: v48a(0xe22) = CONST 
    0x48d: JUMP v48a(0xe22)

    Begin block 0xe22
    prev=[0x486], succ=[0x48e]
    =================================
    0xe23: ve23(0x1) = CONST 
    0xe25: ve25(0x0) = CONST 
    0xe28: ve28 = SLOAD ve23(0x1)
    0xe2a: ve2a(0x100) = CONST 
    0xe2d: ve2d(0x1) = EXP ve2a(0x100), ve25(0x0)
    0xe2f: ve2f = DIV ve28, ve2d(0x1)
    0xe30: ve30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe45: ve45 = AND ve30(0xffffffffffffffffffffffffffffffffffffffff), ve2f
    0xe47: JUMP v487(0x48e)

    Begin block 0x48e
    prev=[0xe22], succ=[]
    =================================
    0x48f: v48f(0x40) = CONST 
    0x491: v491 = MLOAD v48f(0x40)
    0x494: v494(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a9: v4a9 = AND v494(0xffffffffffffffffffffffffffffffffffffffff), ve45
    0x4aa: v4aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bf: v4bf = AND v4aa(0xffffffffffffffffffffffffffffffffffffffff), v4a9
    0x4c1: MSTORE v491, v4bf
    0x4c2: v4c2(0x20) = CONST 
    0x4c4: v4c4 = ADD v4c2(0x20), v491
    0x4c8: v4c8(0x40) = CONST 
    0x4ca: v4ca = MLOAD v4c8(0x40)
    0x4cd: v4cd = SUB v4c4, v4ca
    0x4cf: RETURN v4ca, v4cd

}

function symbol()() public {
    Begin block 0x4d0
    prev=[], succ=[0x4d7, 0x4db]
    =================================
    0x4d1: v4d1 = CALLVALUE 
    0x4d2: v4d2 = ISZERO v4d1
    0x4d3: v4d3(0x4db) = CONST 
    0x4d6: JUMPI v4d3(0x4db), v4d2

    Begin block 0x4d7
    prev=[0x4d0], succ=[]
    =================================
    0x4d7: v4d7(0x0) = CONST 
    0x4da: REVERT v4d7(0x0), v4d7(0x0)

    Begin block 0x4db
    prev=[0x4d0], succ=[0xe48]
    =================================
    0x4dc: v4dc(0x4e3) = CONST 
    0x4df: v4df(0xe48) = CONST 
    0x4e2: JUMP v4df(0xe48)

    Begin block 0xe48
    prev=[0x4db], succ=[0x4e3]
    =================================
    0xe49: ve49(0x40) = CONST 
    0xe4c: ve4c = MLOAD ve49(0x40)
    0xe4f: ve4f = ADD ve4c, ve49(0x40)
    0xe50: ve50(0x40) = CONST 
    0xe52: MSTORE ve50(0x40), ve4f
    0xe54: ve54(0x3) = CONST 
    0xe57: MSTORE ve4c, ve54(0x3)
    0xe58: ve58(0x20) = CONST 
    0xe5a: ve5a = ADD ve58(0x20), ve4c
    0xe5b: ve5b(0x4155420000000000000000000000000000000000000000000000000000000000) = CONST 
    0xe7d: MSTORE ve5a, ve5b(0x4155420000000000000000000000000000000000000000000000000000000000)
    0xe80: JUMP v4dc(0x4e3)

    Begin block 0x4e3
    prev=[0xe48], succ=[0x508]
    =================================
    0x4e4: v4e4(0x40) = CONST 
    0x4e6: v4e6 = MLOAD v4e4(0x40)
    0x4e9: v4e9(0x20) = CONST 
    0x4eb: v4eb = ADD v4e9(0x20), v4e6
    0x4ee: v4ee = SUB v4eb, v4e6
    0x4f0: MSTORE v4e6, v4ee
    0x4f4: v4f4 = MLOAD ve4c
    0x4f6: MSTORE v4eb, v4f4
    0x4f7: v4f7(0x20) = CONST 
    0x4f9: v4f9 = ADD v4f7(0x20), v4eb
    0x4fd: v4fd = MLOAD ve4c
    0x4ff: v4ff(0x20) = CONST 
    0x501: v501 = ADD v4ff(0x20), ve4c
    0x506: v506(0x0) = CONST 
    0x4d0e: v4d0e(0x508) = CONST 
    0x4d2e: JUMP v4d0e(0x508)

    Begin block 0x508
    prev=[0x4e3, 0x511], succ=[0x511, 0x523]
    =================================
    0x508_0x0: v508_0 = PHI v506(0x0), v51c
    0x50b: v50b = LT v508_0, v4fd
    0x50c: v50c = ISZERO v50b
    0x50d: v50d(0x523) = CONST 
    0x510: JUMPI v50d(0x523), v50c

    Begin block 0x511
    prev=[0x508], succ=[0x508]
    =================================
    0x511_0x0: v511_0 = PHI v506(0x0), v51c
    0x513: v513 = ADD v501, v511_0
    0x514: v514 = MLOAD v513
    0x517: v517 = ADD v4f9, v511_0
    0x518: MSTORE v517, v514
    0x519: v519(0x20) = CONST 
    0x51c: v51c = ADD v511_0, v519(0x20)
    0x51f: v51f(0x508) = CONST 
    0x522: JUMP v51f(0x508)

    Begin block 0x523
    prev=[0x508], succ=[0x537, 0x550]
    =================================
    0x52c: v52c = ADD v4fd, v4f9
    0x52e: v52e(0x1f) = CONST 
    0x530: v530 = AND v52e(0x1f), v4fd
    0x532: v532 = ISZERO v530
    0x533: v533(0x550) = CONST 
    0x536: JUMPI v533(0x550), v532

    Begin block 0x537
    prev=[0x523], succ=[0x550]
    =================================
    0x539: v539 = SUB v52c, v530
    0x53b: v53b = MLOAD v539
    0x53c: v53c(0x1) = CONST 
    0x53f: v53f(0x20) = CONST 
    0x541: v541 = SUB v53f(0x20), v530
    0x542: v542(0x100) = CONST 
    0x545: v545 = EXP v542(0x100), v541
    0x546: v546 = SUB v545, v53c(0x1)
    0x547: v547 = NOT v546
    0x548: v548 = AND v547, v53b
    0x54a: MSTORE v539, v548
    0x54b: v54b(0x20) = CONST 
    0x54d: v54d = ADD v54b(0x20), v539
    0x570e: v570e(0x550) = CONST 
    0x572e: JUMP v570e(0x550)

    Begin block 0x550
    prev=[0x523, 0x537], succ=[]
    =================================
    0x550_0x1: v550_1 = PHI v52c, v54d
    0x556: v556(0x40) = CONST 
    0x558: v558 = MLOAD v556(0x40)
    0x55b: v55b = SUB v550_1, v558
    0x55d: RETURN v558, v55b

}

function transfer(address,uint256)() public {
    Begin block 0x55e
    prev=[], succ=[0x565, 0x569]
    =================================
    0x55f: v55f = CALLVALUE 
    0x560: v560 = ISZERO v55f
    0x561: v561(0x569) = CONST 
    0x564: JUMPI v561(0x569), v560

    Begin block 0x565
    prev=[0x55e], succ=[]
    =================================
    0x565: v565(0x0) = CONST 
    0x568: REVERT v565(0x0), v565(0x0)

    Begin block 0x569
    prev=[0x55e], succ=[0xe81]
    =================================
    0x56a: v56a(0x59e) = CONST 
    0x56d: v56d(0x4) = CONST 
    0x571: v571 = CALLDATALOAD v56d(0x4)
    0x572: v572(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x587: v587 = AND v572(0xffffffffffffffffffffffffffffffffffffffff), v571
    0x589: v589(0x20) = CONST 
    0x58b: v58b(0x24) = ADD v589(0x20), v56d(0x4)
    0x590: v590 = CALLDATALOAD v58b(0x24)
    0x592: v592(0x20) = CONST 
    0x594: v594(0x44) = ADD v592(0x20), v58b(0x24)
    0x59a: v59a(0xe81) = CONST 
    0x59d: JUMP v59a(0xe81)

    Begin block 0xe81
    prev=[0x569], succ=[0xeba, 0xebe]
    =================================
    0xe82: ve82(0x0) = CONST 
    0xe85: ve85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe9a: ve9a(0x0) = AND ve85(0xffffffffffffffffffffffffffffffffffffffff), ve82(0x0)
    0xe9c: ve9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb1: veb1 = AND ve9c(0xffffffffffffffffffffffffffffffffffffffff), v587
    0xeb2: veb2 = EQ veb1, ve9a(0x0)
    0xeb3: veb3 = ISZERO veb2
    0xeb4: veb4 = ISZERO veb3
    0xeb5: veb5 = ISZERO veb4
    0xeb6: veb6(0xebe) = CONST 
    0xeb9: JUMPI veb6(0xebe), veb5

    Begin block 0xeba
    prev=[0xe81], succ=[]
    =================================
    0xeba: veba(0x0) = CONST 
    0xebd: REVERT veba(0x0), veba(0x0)

    Begin block 0xebe
    prev=[0xe81], succ=[0xf10]
    =================================
    0xebf: vebf(0xf10) = CONST 
    0xec3: vec3(0x5) = CONST 
    0xec5: vec5(0x0) = CONST 
    0xec7: vec7 = CALLER 
    0xec8: vec8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedd: vedd = AND vec8(0xffffffffffffffffffffffffffffffffffffffff), vec7
    0xede: vede(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef3: vef3 = AND vede(0xffffffffffffffffffffffffffffffffffffffff), vedd
    0xef5: MSTORE vec5(0x0), vef3
    0xef6: vef6(0x20) = CONST 
    0xef8: vef8(0x20) = ADD vef6(0x20), vec5(0x0)
    0xefb: MSTORE vef8(0x20), vec3(0x5)
    0xefc: vefc(0x20) = CONST 
    0xefe: vefe(0x40) = ADD vefc(0x20), vef8(0x20)
    0xeff: veff(0x0) = CONST 
    0xf01: vf01 = SHA3 veff(0x0), vefe(0x40)
    0xf02: vf02 = SLOAD vf01
    0xf03: vf03(0x123c) = CONST 
    0xf09: vf09(0xffffffff) = CONST 
    0xf0e: vf0e(0x123c) = AND vf09(0xffffffff), vf03(0x123c)
    0xf0f: vf0f_0 = CALLPRIVATE vf0e(0x123c), v590, vf02, vebf(0xf10)

    Begin block 0xf10
    prev=[0xebe], succ=[0xfa5]
    =================================
    0xf11: vf11(0x5) = CONST 
    0xf13: vf13(0x0) = CONST 
    0xf15: vf15 = CALLER 
    0xf16: vf16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2b: vf2b = AND vf16(0xffffffffffffffffffffffffffffffffffffffff), vf15
    0xf2c: vf2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf41: vf41 = AND vf2c(0xffffffffffffffffffffffffffffffffffffffff), vf2b
    0xf43: MSTORE vf13(0x0), vf41
    0xf44: vf44(0x20) = CONST 
    0xf46: vf46(0x20) = ADD vf44(0x20), vf13(0x0)
    0xf49: MSTORE vf46(0x20), vf11(0x5)
    0xf4a: vf4a(0x20) = CONST 
    0xf4c: vf4c(0x40) = ADD vf4a(0x20), vf46(0x20)
    0xf4d: vf4d(0x0) = CONST 
    0xf4f: vf4f = SHA3 vf4d(0x0), vf4c(0x40)
    0xf52: SSTORE vf4f, vf0f_0
    0xf54: vf54(0xfa5) = CONST 
    0xf58: vf58(0x5) = CONST 
    0xf5a: vf5a(0x0) = CONST 
    0xf5d: vf5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf72: vf72 = AND vf5d(0xffffffffffffffffffffffffffffffffffffffff), v587
    0xf73: vf73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf88: vf88 = AND vf73(0xffffffffffffffffffffffffffffffffffffffff), vf72
    0xf8a: MSTORE vf5a(0x0), vf88
    0xf8b: vf8b(0x20) = CONST 
    0xf8d: vf8d(0x20) = ADD vf8b(0x20), vf5a(0x0)
    0xf90: MSTORE vf8d(0x20), vf58(0x5)
    0xf91: vf91(0x20) = CONST 
    0xf93: vf93(0x40) = ADD vf91(0x20), vf8d(0x20)
    0xf94: vf94(0x0) = CONST 
    0xf96: vf96 = SHA3 vf94(0x0), vf93(0x40)
    0xf97: vf97 = SLOAD vf96
    0xf98: vf98(0x7ce) = CONST 
    0xf9e: vf9e(0xffffffff) = CONST 
    0xfa3: vfa3(0x7ce) = AND vf9e(0xffffffff), vf98(0x7ce)
    0xfa4: vfa4_0 = CALLPRIVATE vfa3(0x7ce), v590, vf97, vf54(0xfa5)

    Begin block 0xfa5
    prev=[0xf10], succ=[0x59e]
    =================================
    0xfa6: vfa6(0x5) = CONST 
    0xfa8: vfa8(0x0) = CONST 
    0xfab: vfab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc0: vfc0 = AND vfab(0xffffffffffffffffffffffffffffffffffffffff), v587
    0xfc1: vfc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd6: vfd6 = AND vfc1(0xffffffffffffffffffffffffffffffffffffffff), vfc0
    0xfd8: MSTORE vfa8(0x0), vfd6
    0xfd9: vfd9(0x20) = CONST 
    0xfdb: vfdb(0x20) = ADD vfd9(0x20), vfa8(0x0)
    0xfde: MSTORE vfdb(0x20), vfa6(0x5)
    0xfdf: vfdf(0x20) = CONST 
    0xfe1: vfe1(0x40) = ADD vfdf(0x20), vfdb(0x20)
    0xfe2: vfe2(0x0) = CONST 
    0xfe4: vfe4 = SHA3 vfe2(0x0), vfe1(0x40)
    0xfe7: SSTORE vfe4, vfa4_0
    0xfea: vfea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfff: vfff = AND vfea(0xffffffffffffffffffffffffffffffffffffffff), v587
    0x1000: v1000 = CALLER 
    0x1001: v1001(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1016: v1016 = AND v1001(0xffffffffffffffffffffffffffffffffffffffff), v1000
    0x1017: v1017(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1039: v1039(0x40) = CONST 
    0x103b: v103b = MLOAD v1039(0x40)
    0x103f: MSTORE v103b, v590
    0x1040: v1040(0x20) = CONST 
    0x1042: v1042 = ADD v1040(0x20), v103b
    0x1046: v1046(0x40) = CONST 
    0x1048: v1048 = MLOAD v1046(0x40)
    0x104b: v104b = SUB v1042, v1048
    0x104d: LOG3 v1048, v104b, v1017(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1016, vfff
    0x104e: v104e(0x1) = CONST 
    0x1056: JUMP v56a(0x59e)

    Begin block 0x59e
    prev=[0xfa5], succ=[]
    =================================
    0x59f: v59f(0x40) = CONST 
    0x5a1: v5a1 = MLOAD v59f(0x40)
    0x5a4: v5a4 = ISZERO v104e(0x1)
    0x5a5: v5a5 = ISZERO v5a4
    0x5a6: v5a6 = ISZERO v5a5
    0x5a7: v5a7 = ISZERO v5a6
    0x5a9: MSTORE v5a1, v5a7
    0x5aa: v5aa(0x20) = CONST 
    0x5ac: v5ac = ADD v5aa(0x20), v5a1
    0x5b0: v5b0(0x40) = CONST 
    0x5b2: v5b2 = MLOAD v5b0(0x40)
    0x5b5: v5b5 = SUB v5ac, v5b2
    0x5b7: RETURN v5b2, v5b5

}

function totalFundingSupply()() public {
    Begin block 0x5b8
    prev=[], succ=[0x5bf, 0x5c3]
    =================================
    0x5b9: v5b9 = CALLVALUE 
    0x5ba: v5ba = ISZERO v5b9
    0x5bb: v5bb(0x5c3) = CONST 
    0x5be: JUMPI v5bb(0x5c3), v5ba

    Begin block 0x5bf
    prev=[0x5b8], succ=[]
    =================================
    0x5bf: v5bf(0x0) = CONST 
    0x5c2: REVERT v5bf(0x0), v5bf(0x0)

    Begin block 0x5c3
    prev=[0x5b8], succ=[0x1057]
    =================================
    0x5c4: v5c4(0x5cb) = CONST 
    0x5c7: v5c7(0x1057) = CONST 
    0x5ca: JUMP v5c7(0x1057)

    Begin block 0x1057
    prev=[0x5c3], succ=[0x5cb]
    =================================
    0x1058: v1058(0x3) = CONST 
    0x105a: v105a = SLOAD v1058(0x3)
    0x105c: JUMP v5c4(0x5cb)

    Begin block 0x5cb
    prev=[0x1057], succ=[]
    =================================
    0x5cc: v5cc(0x40) = CONST 
    0x5ce: v5ce = MLOAD v5cc(0x40)
    0x5d2: MSTORE v5ce, v105a
    0x5d3: v5d3(0x20) = CONST 
    0x5d5: v5d5 = ADD v5d3(0x20), v5ce
    0x5d9: v5d9(0x40) = CONST 
    0x5db: v5db = MLOAD v5d9(0x40)
    0x5de: v5de = SUB v5d5, v5db
    0x5e0: RETURN v5db, v5de

}

function allowance(address,address)() public {
    Begin block 0x5e1
    prev=[], succ=[0x5e8, 0x5ec]
    =================================
    0x5e2: v5e2 = CALLVALUE 
    0x5e3: v5e3 = ISZERO v5e2
    0x5e4: v5e4(0x5ec) = CONST 
    0x5e7: JUMPI v5e4(0x5ec), v5e3

    Begin block 0x5e8
    prev=[0x5e1], succ=[]
    =================================
    0x5e8: v5e8(0x0) = CONST 
    0x5eb: REVERT v5e8(0x0), v5e8(0x0)

    Begin block 0x5ec
    prev=[0x5e1], succ=[0x105d]
    =================================
    0x5ed: v5ed(0x637) = CONST 
    0x5f0: v5f0(0x4) = CONST 
    0x5f4: v5f4 = CALLDATALOAD v5f0(0x4)
    0x5f5: v5f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60a: v60a = AND v5f5(0xffffffffffffffffffffffffffffffffffffffff), v5f4
    0x60c: v60c(0x20) = CONST 
    0x60e: v60e(0x24) = ADD v60c(0x20), v5f0(0x4)
    0x613: v613 = CALLDATALOAD v60e(0x24)
    0x614: v614(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x629: v629 = AND v614(0xffffffffffffffffffffffffffffffffffffffff), v613
    0x62b: v62b(0x20) = CONST 
    0x62d: v62d(0x44) = ADD v62b(0x20), v60e(0x24)
    0x633: v633(0x105d) = CONST 
    0x636: JUMP v633(0x105d)

    Begin block 0x105d
    prev=[0x5ec], succ=[0x637]
    =================================
    0x105e: v105e(0x0) = CONST 
    0x1060: v1060(0x6) = CONST 
    0x1062: v1062(0x0) = CONST 
    0x1065: v1065(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107a: v107a = AND v1065(0xffffffffffffffffffffffffffffffffffffffff), v60a
    0x107b: v107b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1090: v1090 = AND v107b(0xffffffffffffffffffffffffffffffffffffffff), v107a
    0x1092: MSTORE v1062(0x0), v1090
    0x1093: v1093(0x20) = CONST 
    0x1095: v1095(0x20) = ADD v1093(0x20), v1062(0x0)
    0x1098: MSTORE v1095(0x20), v1060(0x6)
    0x1099: v1099(0x20) = CONST 
    0x109b: v109b(0x40) = ADD v1099(0x20), v1095(0x20)
    0x109c: v109c(0x0) = CONST 
    0x109e: v109e = SHA3 v109c(0x0), v109b(0x40)
    0x109f: v109f(0x0) = CONST 
    0x10a2: v10a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b7: v10b7 = AND v10a2(0xffffffffffffffffffffffffffffffffffffffff), v629
    0x10b8: v10b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cd: v10cd = AND v10b8(0xffffffffffffffffffffffffffffffffffffffff), v10b7
    0x10cf: MSTORE v109f(0x0), v10cd
    0x10d0: v10d0(0x20) = CONST 
    0x10d2: v10d2(0x20) = ADD v10d0(0x20), v109f(0x0)
    0x10d5: MSTORE v10d2(0x20), v109e
    0x10d6: v10d6(0x20) = CONST 
    0x10d8: v10d8(0x40) = ADD v10d6(0x20), v10d2(0x20)
    0x10d9: v10d9(0x0) = CONST 
    0x10db: v10db = SHA3 v10d9(0x0), v10d8(0x40)
    0x10dc: v10dc = SLOAD v10db
    0x10e3: JUMP v5ed(0x637)

    Begin block 0x637
    prev=[0x105d], succ=[]
    =================================
    0x638: v638(0x40) = CONST 
    0x63a: v63a = MLOAD v638(0x40)
    0x63e: MSTORE v63a, v10dc
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = ADD v63f(0x20), v63a
    0x645: v645(0x40) = CONST 
    0x647: v647 = MLOAD v645(0x40)
    0x64a: v64a = SUB v641, v647
    0x64c: RETURN v647, v64a

}

function transferOwnership(address)() public {
    Begin block 0x64d
    prev=[], succ=[0x654, 0x658]
    =================================
    0x64e: v64e = CALLVALUE 
    0x64f: v64f = ISZERO v64e
    0x650: v650(0x658) = CONST 
    0x653: JUMPI v650(0x658), v64f

    Begin block 0x654
    prev=[0x64d], succ=[]
    =================================
    0x654: v654(0x0) = CONST 
    0x657: REVERT v654(0x0), v654(0x0)

    Begin block 0x658
    prev=[0x64d], succ=[0x10e4]
    =================================
    0x659: v659(0x684) = CONST 
    0x65c: v65c(0x4) = CONST 
    0x660: v660 = CALLDATALOAD v65c(0x4)
    0x661: v661(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x676: v676 = AND v661(0xffffffffffffffffffffffffffffffffffffffff), v660
    0x678: v678(0x20) = CONST 
    0x67a: v67a(0x24) = ADD v678(0x20), v65c(0x4)
    0x680: v680(0x10e4) = CONST 
    0x683: JUMP v680(0x10e4)

    Begin block 0x10e4
    prev=[0x658], succ=[0x113c, 0x1140]
    =================================
    0x10e5: v10e5(0x1) = CONST 
    0x10e7: v10e7(0x0) = CONST 
    0x10ea: v10ea = SLOAD v10e5(0x1)
    0x10ec: v10ec(0x100) = CONST 
    0x10ef: v10ef(0x1) = EXP v10ec(0x100), v10e7(0x0)
    0x10f1: v10f1 = DIV v10ea, v10ef(0x1)
    0x10f2: v10f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1107: v1107 = AND v10f2(0xffffffffffffffffffffffffffffffffffffffff), v10f1
    0x1108: v1108(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111d: v111d = AND v1108(0xffffffffffffffffffffffffffffffffffffffff), v1107
    0x111e: v111e = CALLER 
    0x111f: v111f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1134: v1134 = AND v111f(0xffffffffffffffffffffffffffffffffffffffff), v111e
    0x1135: v1135 = EQ v1134, v111d
    0x1136: v1136 = ISZERO v1135
    0x1137: v1137 = ISZERO v1136
    0x1138: v1138(0x1140) = CONST 
    0x113b: JUMPI v1138(0x1140), v1137

    Begin block 0x113c
    prev=[0x10e4], succ=[]
    =================================
    0x113c: v113c(0x0) = CONST 
    0x113f: REVERT v113c(0x0), v113c(0x0)

    Begin block 0x1140
    prev=[0x10e4], succ=[0x1178, 0x117c]
    =================================
    0x1141: v1141(0x0) = CONST 
    0x1143: v1143(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1158: v1158(0x0) = AND v1143(0xffffffffffffffffffffffffffffffffffffffff), v1141(0x0)
    0x115a: v115a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116f: v116f = AND v115a(0xffffffffffffffffffffffffffffffffffffffff), v676
    0x1170: v1170 = EQ v116f, v1158(0x0)
    0x1171: v1171 = ISZERO v1170
    0x1172: v1172 = ISZERO v1171
    0x1173: v1173 = ISZERO v1172
    0x1174: v1174(0x117c) = CONST 
    0x1177: JUMPI v1174(0x117c), v1173

    Begin block 0x1178
    prev=[0x1140], succ=[]
    =================================
    0x1178: v1178(0x0) = CONST 
    0x117b: REVERT v1178(0x0), v1178(0x0)

    Begin block 0x117c
    prev=[0x1140], succ=[0x684]
    =================================
    0x117e: v117e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1193: v1193 = AND v117e(0xffffffffffffffffffffffffffffffffffffffff), v676
    0x1194: v1194(0x1) = CONST 
    0x1196: v1196(0x0) = CONST 
    0x1199: v1199 = SLOAD v1194(0x1)
    0x119b: v119b(0x100) = CONST 
    0x119e: v119e(0x1) = EXP v119b(0x100), v1196(0x0)
    0x11a0: v11a0 = DIV v1199, v119e(0x1)
    0x11a1: v11a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b6: v11b6 = AND v11a1(0xffffffffffffffffffffffffffffffffffffffff), v11a0
    0x11b7: v11b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11cc: v11cc = AND v11b7(0xffffffffffffffffffffffffffffffffffffffff), v11b6
    0x11cd: v11cd(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x11ee: v11ee(0x40) = CONST 
    0x11f0: v11f0 = MLOAD v11ee(0x40)
    0x11f1: v11f1(0x40) = CONST 
    0x11f3: v11f3 = MLOAD v11f1(0x40)
    0x11f6: v11f6 = SUB v11f0, v11f3
    0x11f8: LOG3 v11f3, v11f6, v11cd(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v11cc, v1193
    0x11fa: v11fa(0x1) = CONST 
    0x11fc: v11fc(0x0) = CONST 
    0x11fe: v11fe(0x100) = CONST 
    0x1201: v1201(0x1) = EXP v11fe(0x100), v11fc(0x0)
    0x1203: v1203 = SLOAD v11fa(0x1)
    0x1205: v1205(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121a: v121a(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1205(0xffffffffffffffffffffffffffffffffffffffff), v1201(0x1)
    0x121b: v121b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v121a(0xffffffffffffffffffffffffffffffffffffffff)
    0x121c: v121c = AND v121b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1203
    0x121f: v121f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1234: v1234 = AND v121f(0xffffffffffffffffffffffffffffffffffffffff), v676
    0x1235: v1235 = MUL v1234, v1201(0x1)
    0x1236: v1236 = OR v1235, v121c
    0x1238: SSTORE v11fa(0x1), v1236
    0x123b: JUMP v659(0x684)

    Begin block 0x684
    prev=[0x117c], succ=[]
    =================================
    0x685: STOP 

}

function 0x686(v686arg0, v686arg1, v686arg2, v686arg3) private {
    Begin block 0x686
    prev=[], succ=[0x6a0]
    =================================
    0x687: v687(0x0) = CONST 
    0x68b: v68b(0x6b1) = CONST 
    0x68e: v68e(0x6a0) = CONST 
    0x693: v693(0x793) = CONST 
    0x699: v699(0xffffffff) = CONST 
    0x69e: v69e(0x793) = AND v699(0xffffffff), v693(0x793)
    0x69f: v69f_0 = CALLPRIVATE v69e(0x793), v686arg0, v686arg1, v68e(0x6a0)

    Begin block 0x6a0
    prev=[0x686], succ=[0x6b1]
    =================================
    0x6a1: v6a1(0x0) = CONST 
    0x6a3: v6a3 = SLOAD v6a1(0x0)
    0x6a4: v6a4(0x7ce) = CONST 
    0x6aa: v6aa(0xffffffff) = CONST 
    0x6af: v6af(0x7ce) = AND v6aa(0xffffffff), v6a4(0x7ce)
    0x6b0: v6b0_0 = CALLPRIVATE v6af(0x7ce), v69f_0, v6a3, v68b(0x6b1)

    Begin block 0x6b1
    prev=[0x6a0], succ=[0x6bd, 0x6be]
    =================================
    0x6b2: v6b2(0x4) = CONST 
    0x6b4: v6b4 = SLOAD v6b2(0x4)
    0x6b5: v6b5 = LT v6b4, v6b0_0
    0x6b6: v6b6 = ISZERO v6b5
    0x6b7: v6b7 = ISZERO v6b6
    0x6b8: v6b8 = ISZERO v6b7
    0x6b9: v6b9(0x6be) = CONST 
    0x6bc: JUMPI v6b9(0x6be), v6b8

    Begin block 0x6bd
    prev=[0x6b1], succ=[]
    =================================
    0x6bd: THROW 

    Begin block 0x6be
    prev=[0x6b1], succ=[0x6d1]
    =================================
    0x6bf: v6bf(0x6d1) = CONST 
    0x6c4: v6c4(0x793) = CONST 
    0x6ca: v6ca(0xffffffff) = CONST 
    0x6cf: v6cf(0x793) = AND v6ca(0xffffffff), v6c4(0x793)
    0x6d0: v6d0_0 = CALLPRIVATE v6cf(0x793), v686arg0, v686arg1, v6bf(0x6d1)

    Begin block 0x6d1
    prev=[0x6be], succ=[0x6e8]
    =================================
    0x6d4: v6d4(0x6e8) = CONST 
    0x6d8: v6d8(0x0) = CONST 
    0x6da: v6da = SLOAD v6d8(0x0)
    0x6db: v6db(0x7ce) = CONST 
    0x6e1: v6e1(0xffffffff) = CONST 
    0x6e6: v6e6(0x7ce) = AND v6e1(0xffffffff), v6db(0x7ce)
    0x6e7: v6e7_0 = CALLPRIVATE v6e6(0x7ce), v6d0_0, v6da, v6d4(0x6e8)

    Begin block 0x6e8
    prev=[0x6d1], succ=[]
    =================================
    0x6e9: v6e9(0x0) = CONST 
    0x6ed: SSTORE v6e9(0x0), v6e7_0
    0x6f0: v6f0(0x5) = CONST 
    0x6f2: v6f2(0x0) = CONST 
    0x6f5: v6f5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x70a: v70a = AND v6f5(0xffffffffffffffffffffffffffffffffffffffff), v686arg2
    0x70b: v70b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x720: v720 = AND v70b(0xffffffffffffffffffffffffffffffffffffffff), v70a
    0x722: MSTORE v6f2(0x0), v720
    0x723: v723(0x20) = CONST 
    0x725: v725(0x20) = ADD v723(0x20), v6f2(0x0)
    0x728: MSTORE v725(0x20), v6f0(0x5)
    0x729: v729(0x20) = CONST 
    0x72b: v72b(0x40) = ADD v729(0x20), v725(0x20)
    0x72c: v72c(0x0) = CONST 
    0x72e: v72e = SHA3 v72c(0x0), v72b(0x40)
    0x72f: v72f(0x0) = CONST 
    0x733: v733 = SLOAD v72e
    0x734: v734 = ADD v733, v6d0_0
    0x73a: SSTORE v72e, v734
    0x73d: v73d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x752: v752 = AND v73d(0xffffffffffffffffffffffffffffffffffffffff), v686arg2
    0x753: v753(0x0) = CONST 
    0x755: v755(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x777: v777(0x40) = CONST 
    0x779: v779 = MLOAD v777(0x40)
    0x77d: MSTORE v779, v6d0_0
    0x77e: v77e(0x20) = CONST 
    0x780: v780 = ADD v77e(0x20), v779
    0x784: v784(0x40) = CONST 
    0x786: v786 = MLOAD v784(0x40)
    0x789: v789 = SUB v780, v786
    0x78b: LOG3 v786, v789, v755(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v753(0x0), v752
    0x792: RETURNPRIVATE v686arg3

}

function 0x793(v793arg0, v793arg1, v793arg2) private {
    Begin block 0x793
    prev=[], succ=[0x7a0, 0x7a8]
    =================================
    0x794: v794(0x0) = CONST 
    0x797: v797(0x0) = CONST 
    0x79a: v79a = EQ v793arg1, v797(0x0)
    0x79b: v79b = ISZERO v79a
    0x79c: v79c(0x7a8) = CONST 
    0x79f: JUMPI v79c(0x7a8), v79b

    Begin block 0x7a0
    prev=[0x793], succ=[0xc27c]
    =================================
    0x7a0: v7a0(0x0) = CONST 
    0x7a4: v7a4(0xc27c) = CONST 
    0x7a7: JUMP v7a4(0xc27c)

    Begin block 0xc27c
    prev=[0x7a0], succ=[]
    =================================
    0xc282: RETURNPRIVATE v793arg2, v7a0(0x0)

    Begin block 0x7a8
    prev=[0x793], succ=[0x7b8, 0x7b9]
    =================================
    0x7ab: v7ab = MUL v793arg1, v793arg0
    0x7b2: v7b2 = ISZERO v793arg1
    0x7b3: v7b3 = ISZERO v7b2
    0x7b4: v7b4(0x7b9) = CONST 
    0x7b7: JUMPI v7b4(0x7b9), v7b3

    Begin block 0x7b8
    prev=[0x7a8], succ=[]
    =================================
    0x7b8: THROW 

    Begin block 0x7b9
    prev=[0x7a8], succ=[0x7c2, 0x7c3]
    =================================
    0x7ba: v7ba = DIV v7ab, v793arg1
    0x7bb: v7bb = EQ v7ba, v793arg0
    0x7bc: v7bc = ISZERO v7bb
    0x7bd: v7bd = ISZERO v7bc
    0x7be: v7be(0x7c3) = CONST 
    0x7c1: JUMPI v7be(0x7c3), v7bd

    Begin block 0x7c2
    prev=[0x7b9], succ=[]
    =================================
    0x7c2: THROW 

    Begin block 0x7c3
    prev=[0x7b9], succ=[0xc2a2]
    =================================
    0x610e: v610e(0xc2a2) = CONST 
    0x612e: JUMP v610e(0xc2a2)

    Begin block 0xc2a2
    prev=[0x7c3], succ=[]
    =================================
    0xc2a8: RETURNPRIVATE v793arg2, v7ab

}

function 0x7ce(v7cearg0, v7cearg1, v7cearg2) private {
    Begin block 0x7ce
    prev=[], succ=[0x7e1, 0x7e2]
    =================================
    0x7cf: v7cf(0x0) = CONST 
    0x7d4: v7d4 = ADD v7cearg1, v7cearg0
    0x7d9: v7d9 = LT v7d4, v7cearg1
    0x7da: v7da = ISZERO v7d9
    0x7db: v7db = ISZERO v7da
    0x7dc: v7dc = ISZERO v7db
    0x7dd: v7dd(0x7e2) = CONST 
    0x7e0: JUMPI v7dd(0x7e2), v7dc

    Begin block 0x7e1
    prev=[0x7ce], succ=[]
    =================================
    0x7e1: THROW 

    Begin block 0x7e2
    prev=[0x7ce], succ=[]
    =================================
    0x7eb: RETURNPRIVATE v7cearg2, v7d4

}

function 0xd02(vd02arg0, vd02arg1) private {
    Begin block 0xd02
    prev=[], succ=[0xd5a, 0xd5e]
    =================================
    0xd03: vd03(0x1) = CONST 
    0xd05: vd05(0x0) = CONST 
    0xd08: vd08 = SLOAD vd03(0x1)
    0xd0a: vd0a(0x100) = CONST 
    0xd0d: vd0d(0x1) = EXP vd0a(0x100), vd05(0x0)
    0xd0f: vd0f = DIV vd08, vd0d(0x1)
    0xd10: vd10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd25: vd25 = AND vd10(0xffffffffffffffffffffffffffffffffffffffff), vd0f
    0xd26: vd26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3b: vd3b = AND vd26(0xffffffffffffffffffffffffffffffffffffffff), vd25
    0xd3c: vd3c = CALLER 
    0xd3d: vd3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd52: vd52 = AND vd3d(0xffffffffffffffffffffffffffffffffffffffff), vd3c
    0xd53: vd53 = EQ vd52, vd3b
    0xd54: vd54 = ISZERO vd53
    0xd55: vd55 = ISZERO vd54
    0xd56: vd56(0xd5e) = CONST 
    0xd59: JUMPI vd56(0xd5e), vd55

    Begin block 0xd5a
    prev=[0xd02], succ=[]
    =================================
    0xd5a: vd5a(0x0) = CONST 
    0xd5d: REVERT vd5a(0x0), vd5a(0x0)

    Begin block 0xd5e
    prev=[0xd02], succ=[0xd6a]
    =================================
    0xd5f: vd5f(0xd6a) = CONST 
    0xd62: vd62 = CALLER 
    0xd64: vd64(0x1) = CONST 
    0xd66: vd66(0x686) = CONST 
    0xd69: CALLPRIVATE vd66(0x686), vd64(0x1), vd02arg0, vd62, vd5f(0xd6a)

    Begin block 0xd6a
    prev=[0xd5e], succ=[]
    =================================
    0xd6c: RETURNPRIVATE vd02arg1

}

function 0xd6d(vd6darg0) private {
    Begin block 0xd6d
    prev=[], succ=[0xdc5, 0xdc9]
    =================================
    0xd6e: vd6e(0x1) = CONST 
    0xd70: vd70(0x0) = CONST 
    0xd73: vd73 = SLOAD vd6e(0x1)
    0xd75: vd75(0x100) = CONST 
    0xd78: vd78(0x1) = EXP vd75(0x100), vd70(0x0)
    0xd7a: vd7a = DIV vd73, vd78(0x1)
    0xd7b: vd7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd90: vd90 = AND vd7b(0xffffffffffffffffffffffffffffffffffffffff), vd7a
    0xd91: vd91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda6: vda6 = AND vd91(0xffffffffffffffffffffffffffffffffffffffff), vd90
    0xda7: vda7 = CALLER 
    0xda8: vda8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbd: vdbd = AND vda8(0xffffffffffffffffffffffffffffffffffffffff), vda7
    0xdbe: vdbe = EQ vdbd, vda6
    0xdbf: vdbf = ISZERO vdbe
    0xdc0: vdc0 = ISZERO vdbf
    0xdc1: vdc1(0xdc9) = CONST 
    0xdc4: JUMPI vdc1(0xdc9), vdc0

    Begin block 0xdc5
    prev=[0xd6d], succ=[]
    =================================
    0xdc5: vdc5(0x0) = CONST 
    0xdc8: REVERT vdc5(0x0), vdc5(0x0)

    Begin block 0xdc9
    prev=[0xd6d], succ=[0xe1c, 0xe20]
    =================================
    0xdca: vdca = CALLER 
    0xdcb: vdcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde0: vde0 = AND vdcb(0xffffffffffffffffffffffffffffffffffffffff), vdca
    0xde1: vde1(0x8fc) = CONST 
    0xde4: vde4 = ADDRESS 
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfa: vdfa = AND vde5(0xffffffffffffffffffffffffffffffffffffffff), vde4
    0xdfb: vdfb = BALANCE vdfa
    0xdfe: vdfe = ISZERO vdfb
    0xdff: vdff = MUL vdfe, vde1(0x8fc)
    0xe01: ve01(0x40) = CONST 
    0xe03: ve03 = MLOAD ve01(0x40)
    0xe04: ve04(0x0) = CONST 
    0xe06: ve06(0x40) = CONST 
    0xe08: ve08 = MLOAD ve06(0x40)
    0xe0b: ve0b = SUB ve03, ve08
    0xe10: ve10 = CALL vdff, vde0, vdfb, ve08, ve0b, ve08, ve04(0x0)
    0xe16: ve16 = ISZERO ve10
    0xe17: ve17 = ISZERO ve16
    0xe18: ve18(0xe20) = CONST 
    0xe1b: JUMPI ve18(0xe20), ve17

    Begin block 0xe1c
    prev=[0xdc9], succ=[]
    =================================
    0xe1c: ve1c(0x0) = CONST 
    0xe1f: REVERT ve1c(0x0), ve1c(0x0)

    Begin block 0xe20
    prev=[0xdc9], succ=[]
    =================================
    0xe21: RETURNPRIVATE vd6darg0

}

function fallback()() public {
    Begin block 0xfc
    prev=[], succ=[0x10b]
    =================================
    0xfd: vfd(0x0) = CONST 
    0xff: vff(0x10b) = CONST 
    0x102: v102 = CALLER 
    0x103: v103 = CALLVALUE 
    0x104: v104(0x2) = CONST 
    0x106: v106 = SLOAD v104(0x2)
    0x107: v107(0x686) = CONST 
    0x10a: CALLPRIVATE v107(0x686), v106, v103, v102, vff(0x10b)

    Begin block 0x10b
    prev=[0xfc], succ=[0x120]
    =================================
    0x10c: v10c(0x120) = CONST 
    0x10f: v10f(0x2) = CONST 
    0x111: v111 = SLOAD v10f(0x2)
    0x112: v112 = CALLVALUE 
    0x113: v113(0x793) = CONST 
    0x119: v119(0xffffffff) = CONST 
    0x11e: v11e(0x793) = AND v119(0xffffffff), v113(0x793)
    0x11f: v11f_0 = CALLPRIVATE v11e(0x793), v111, v112, v10c(0x120)

    Begin block 0x120
    prev=[0x10b], succ=[0x137]
    =================================
    0x123: v123(0x137) = CONST 
    0x127: v127(0x3) = CONST 
    0x129: v129 = SLOAD v127(0x3)
    0x12a: v12a(0x7ce) = CONST 
    0x130: v130(0xffffffff) = CONST 
    0x135: v135(0x7ce) = AND v130(0xffffffff), v12a(0x7ce)
    0x136: v136_0 = CALLPRIVATE v135(0x7ce), v11f_0, v129, v123(0x137)

    Begin block 0x137
    prev=[0x120], succ=[]
    =================================
    0x138: v138(0x3) = CONST 
    0x13c: SSTORE v138(0x3), v136_0
    0x13f: STOP 

}

