// ---- Gigahorse recovered facts ----
// Contract: b05_contract_017
// Public functions (17):
//   BuyToken()  [0x41852eb2]
//   SetMinLot(uint256)  [0xe4942930]
//   SetPrice(uint256)  [0x4f5539c0]
//   WithdrawEther(uint256)  [0x384db9fc]
//   WithdrawToken(uint256)  [0xa4b910fb]
//   fallback()  [0x00000000]
//   minLot()  [0xafbd3b7f]
//   owner()  [0x8da5cb5b]
//   payto1()  [0x9b60a443]
//   payto2()  [0xd6a595ac]
//   payto3()  [0xa27ee939]
//   sellPrice()  [0x4b750334]
//   share1()  [0xd6a527eb]
//   share2()  [0xd7ba95ca]
//   share3()  [0xb073865]
//   token()  [0xfc0c546a]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
// Access-guarded functions (3):
//   SetPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   WithdrawToken(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x18de4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xe3e4: ve3e4(0x18de4) = CONST 
    0xe404: JUMPI ve3e4(0x18de4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x197e4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xb073865) = CONST 
    0x3c: v3c = EQ v37(0xb073865), v35
    0xede4: vede4(0x197e4) = CONST 
    0xee04: JUMPI vede4(0x197e4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1a1e4]
    =================================
    0x42: v42(0x384db9fc) = CONST 
    0x47: v47 = EQ v42(0x384db9fc), v35
    0xf7e4: vf7e4(0x1a1e4) = CONST 
    0xf804: JUMPI vf7e4(0x1a1e4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1abe4]
    =================================
    0x4d: v4d(0x41852eb2) = CONST 
    0x52: v52 = EQ v4d(0x41852eb2), v35
    0x101e4: v101e4(0x1abe4) = CONST 
    0x10204: JUMPI v101e4(0x1abe4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1b5e4]
    =================================
    0x58: v58(0x4b750334) = CONST 
    0x5d: v5d = EQ v58(0x4b750334), v35
    0x10be4: v10be4(0x1b5e4) = CONST 
    0x10c04: JUMPI v10be4(0x1b5e4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1bfe4]
    =================================
    0x63: v63(0x4f5539c0) = CONST 
    0x68: v68 = EQ v63(0x4f5539c0), v35
    0x115e4: v115e4(0x1bfe4) = CONST 
    0x11604: JUMPI v115e4(0x1bfe4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1c9e4]
    =================================
    0x6e: v6e(0x8da5cb5b) = CONST 
    0x73: v73 = EQ v6e(0x8da5cb5b), v35
    0x11fe4: v11fe4(0x1c9e4) = CONST 
    0x12004: JUMPI v11fe4(0x1c9e4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1d3e4]
    =================================
    0x79: v79(0x9b60a443) = CONST 
    0x7e: v7e = EQ v79(0x9b60a443), v35
    0x129e4: v129e4(0x1d3e4) = CONST 
    0x12a04: JUMPI v129e4(0x1d3e4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1dde4]
    =================================
    0x84: v84(0xa27ee939) = CONST 
    0x89: v89 = EQ v84(0xa27ee939), v35
    0x133e4: v133e4(0x1dde4) = CONST 
    0x13404: JUMPI v133e4(0x1dde4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1e7e4]
    =================================
    0x8f: v8f(0xa4b910fb) = CONST 
    0x94: v94 = EQ v8f(0xa4b910fb), v35
    0x13de4: v13de4(0x1e7e4) = CONST 
    0x13e04: JUMPI v13de4(0x1e7e4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x1f1e4]
    =================================
    0x9a: v9a(0xafbd3b7f) = CONST 
    0x9f: v9f = EQ v9a(0xafbd3b7f), v35
    0x147e4: v147e4(0x1f1e4) = CONST 
    0x14804: JUMPI v147e4(0x1f1e4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x1fbe4]
    =================================
    0xa5: va5(0xd6a527eb) = CONST 
    0xaa: vaa = EQ va5(0xd6a527eb), v35
    0x151e4: v151e4(0x1fbe4) = CONST 
    0x15204: JUMPI v151e4(0x1fbe4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x205e4]
    =================================
    0xb0: vb0(0xd6a595ac) = CONST 
    0xb5: vb5 = EQ vb0(0xd6a595ac), v35
    0x15be4: v15be4(0x205e4) = CONST 
    0x15c04: JUMPI v15be4(0x205e4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x20fe4]
    =================================
    0xbb: vbb(0xd7ba95ca) = CONST 
    0xc0: vc0 = EQ vbb(0xd7ba95ca), v35
    0x165e4: v165e4(0x20fe4) = CONST 
    0x16604: JUMPI v165e4(0x20fe4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x219e4]
    =================================
    0xc6: vc6(0xe4942930) = CONST 
    0xcb: vcb = EQ vc6(0xe4942930), v35
    0x16fe4: v16fe4(0x219e4) = CONST 
    0x17004: JUMPI v16fe4(0x219e4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x223e4]
    =================================
    0xd1: vd1(0xf2fde38b) = CONST 
    0xd6: vd6 = EQ vd1(0xf2fde38b), v35
    0x179e4: v179e4(0x223e4) = CONST 
    0x17a04: JUMPI v179e4(0x223e4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0x18de4, 0x22de4]
    =================================
    0xdc: vdc(0xfc0c546a) = CONST 
    0xe1: ve1 = EQ vdc(0xfc0c546a), v35
    0x183e4: v183e4(0x22de4) = CONST 
    0x18404: JUMPI v183e4(0x22de4), ve1

    Begin block 0x18de4
    prev=[0x0, 0xdb], succ=[]
    =================================
    0x18e04: v18e04(0xe6) = CONST 
    0x18e24: CALLPRIVATE v18e04(0xe6)

    Begin block 0x22de4
    prev=[0xdb], succ=[]
    =================================
    0x22e04: v22e04(0x410) = CONST 
    0x22e24: CALLPRIVATE v22e04(0x410)

    Begin block 0x223e4
    prev=[0xd0], succ=[]
    =================================
    0x22404: v22404(0x3d7) = CONST 
    0x22424: CALLPRIVATE v22404(0x3d7)

    Begin block 0x219e4
    prev=[0xc5], succ=[]
    =================================
    0x21a04: v21a04(0x3b4) = CONST 
    0x21a24: CALLPRIVATE v21a04(0x3b4)

    Begin block 0x20fe4
    prev=[0xba], succ=[]
    =================================
    0x21004: v21004(0x38b) = CONST 
    0x21024: CALLPRIVATE v21004(0x38b)

    Begin block 0x205e4
    prev=[0xaf], succ=[]
    =================================
    0x20604: v20604(0x336) = CONST 
    0x20624: CALLPRIVATE v20604(0x336)

    Begin block 0x1fbe4
    prev=[0xa4], succ=[]
    =================================
    0x1fc04: v1fc04(0x30d) = CONST 
    0x1fc24: CALLPRIVATE v1fc04(0x30d)

    Begin block 0x1f1e4
    prev=[0x99], succ=[]
    =================================
    0x1f204: v1f204(0x2e4) = CONST 
    0x1f224: CALLPRIVATE v1f204(0x2e4)

    Begin block 0x1e7e4
    prev=[0x8e], succ=[]
    =================================
    0x1e804: v1e804(0x2a9) = CONST 
    0x1e824: CALLPRIVATE v1e804(0x2a9)

    Begin block 0x1dde4
    prev=[0x83], succ=[]
    =================================
    0x1de04: v1de04(0x254) = CONST 
    0x1de24: CALLPRIVATE v1de04(0x254)

    Begin block 0x1d3e4
    prev=[0x78], succ=[]
    =================================
    0x1d404: v1d404(0x1ff) = CONST 
    0x1d424: CALLPRIVATE v1d404(0x1ff)

    Begin block 0x1c9e4
    prev=[0x6d], succ=[]
    =================================
    0x1ca04: v1ca04(0x1aa) = CONST 
    0x1ca24: CALLPRIVATE v1ca04(0x1aa)

    Begin block 0x1bfe4
    prev=[0x62], succ=[]
    =================================
    0x1c004: v1c004(0x187) = CONST 
    0x1c024: CALLPRIVATE v1c004(0x187)

    Begin block 0x1b5e4
    prev=[0x57], succ=[]
    =================================
    0x1b604: v1b604(0x15e) = CONST 
    0x1b624: CALLPRIVATE v1b604(0x15e)

    Begin block 0x1abe4
    prev=[0x4c], succ=[]
    =================================
    0x1ac04: v1ac04(0x154) = CONST 
    0x1ac24: CALLPRIVATE v1ac04(0x154)

    Begin block 0x1a1e4
    prev=[0x41], succ=[]
    =================================
    0x1a204: v1a204(0x119) = CONST 
    0x1a224: CALLPRIVATE v1a204(0x119)

    Begin block 0x197e4
    prev=[0xd], succ=[]
    =================================
    0x19804: v19804(0xf0) = CONST 
    0x19824: CALLPRIVATE v19804(0xf0)

}

function WithdrawEther(uint256)() public {
    Begin block 0x119
    prev=[], succ=[0x120, 0x124]
    =================================
    0x11a: v11a = CALLVALUE 
    0x11b: v11b = ISZERO v11a
    0x11c: v11c(0x124) = CONST 
    0x11f: JUMPI v11c(0x124), v11b

    Begin block 0x120
    prev=[0x119], succ=[]
    =================================
    0x120: v120(0x0) = CONST 
    0x123: REVERT v120(0x0), v120(0x0)

    Begin block 0x124
    prev=[0x119], succ=[0x13a]
    =================================
    0x125: v125(0x13a) = CONST 
    0x128: v128(0x4) = CONST 
    0x12c: v12c = CALLDATALOAD v128(0x4)
    0x12e: v12e(0x20) = CONST 
    0x130: v130(0x24) = ADD v12e(0x20), v128(0x4)
    0x136: v136(0x830) = CONST 
    0x139: v139_0 = CALLPRIVATE v136(0x830), v12c, v125(0x13a)

    Begin block 0x13a
    prev=[0x124], succ=[]
    =================================
    0x13b: v13b(0x40) = CONST 
    0x13d: v13d = MLOAD v13b(0x40)
    0x140: v140 = ISZERO v139_0
    0x141: v141 = ISZERO v140
    0x142: v142 = ISZERO v141
    0x143: v143 = ISZERO v142
    0x145: MSTORE v13d, v143
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v13d
    0x14c: v14c(0x40) = CONST 
    0x14e: v14e = MLOAD v14c(0x40)
    0x151: v151 = SUB v148, v14e
    0x153: RETURN v14e, v151

}

function BuyToken()() public {
    Begin block 0x154
    prev=[], succ=[0x15c]
    =================================
    0x155: v155(0x15c) = CONST 
    0x158: v158(0x465) = CONST 
    0x15b: CALLPRIVATE v158(0x465), v155(0x15c)

    Begin block 0x15c
    prev=[0x154], succ=[]
    =================================
    0x15d: STOP 

}

function sellPrice()() public {
    Begin block 0x15e
    prev=[], succ=[0x165, 0x169]
    =================================
    0x15f: v15f = CALLVALUE 
    0x160: v160 = ISZERO v15f
    0x161: v161(0x169) = CONST 
    0x164: JUMPI v161(0x169), v160

    Begin block 0x165
    prev=[0x15e], succ=[]
    =================================
    0x165: v165(0x0) = CONST 
    0x168: REVERT v165(0x0), v165(0x0)

    Begin block 0x169
    prev=[0x15e], succ=[0x910]
    =================================
    0x16a: v16a(0x171) = CONST 
    0x16d: v16d(0x910) = CONST 
    0x170: JUMP v16d(0x910)

    Begin block 0x910
    prev=[0x169], succ=[0x171]
    =================================
    0x911: v911(0x1) = CONST 
    0x913: v913 = SLOAD v911(0x1)
    0x915: JUMP v16a(0x171)

    Begin block 0x171
    prev=[0x910], succ=[]
    =================================
    0x172: v172(0x40) = CONST 
    0x174: v174 = MLOAD v172(0x40)
    0x178: MSTORE v174, v913
    0x179: v179(0x20) = CONST 
    0x17b: v17b = ADD v179(0x20), v174
    0x17f: v17f(0x40) = CONST 
    0x181: v181 = MLOAD v17f(0x40)
    0x184: v184 = SUB v17b, v181
    0x186: RETURN v181, v184

}

function SetPrice(uint256)() public {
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
    prev=[0x187], succ=[0x916]
    =================================
    0x193: v193(0x1a8) = CONST 
    0x196: v196(0x4) = CONST 
    0x19a: v19a = CALLDATALOAD v196(0x4)
    0x19c: v19c(0x20) = CONST 
    0x19e: v19e(0x24) = ADD v19c(0x20), v196(0x4)
    0x1a4: v1a4(0x916) = CONST 
    0x1a7: JUMP v1a4(0x916)

    Begin block 0x916
    prev=[0x192], succ=[0x96d, 0x971]
    =================================
    0x917: v917(0x0) = CONST 
    0x91b: v91b = SLOAD v917(0x0)
    0x91d: v91d(0x100) = CONST 
    0x920: v920(0x1) = EXP v91d(0x100), v917(0x0)
    0x922: v922 = DIV v91b, v920(0x1)
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x938: v938 = AND v923(0xffffffffffffffffffffffffffffffffffffffff), v922
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94e: v94e = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x94f: v94f = CALLER 
    0x950: v950(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x965: v965 = AND v950(0xffffffffffffffffffffffffffffffffffffffff), v94f
    0x966: v966 = EQ v965, v94e
    0x967: v967 = ISZERO v966
    0x968: v968 = ISZERO v967
    0x969: v969(0x971) = CONST 
    0x96c: JUMPI v969(0x971), v968

    Begin block 0x96d
    prev=[0x916], succ=[]
    =================================
    0x96d: v96d(0x0) = CONST 
    0x970: REVERT v96d(0x0), v96d(0x0)

    Begin block 0x971
    prev=[0x916], succ=[0x1a8]
    =================================
    0x972: v972(0xe8d4a51000) = CONST 
    0x979: v979 = MUL v19a, v972(0xe8d4a51000)
    0x97a: v97a(0x1) = CONST 
    0x97e: SSTORE v97a(0x1), v979
    0x981: JUMP v193(0x1a8)

    Begin block 0x1a8
    prev=[0x971], succ=[]
    =================================
    0x1a9: STOP 

}

function owner()() public {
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
    prev=[0x1aa], succ=[0x982]
    =================================
    0x1b6: v1b6(0x1bd) = CONST 
    0x1b9: v1b9(0x982) = CONST 
    0x1bc: JUMP v1b9(0x982)

    Begin block 0x982
    prev=[0x1b5], succ=[0x1bd]
    =================================
    0x983: v983(0x0) = CONST 
    0x987: v987 = SLOAD v983(0x0)
    0x989: v989(0x100) = CONST 
    0x98c: v98c(0x1) = EXP v989(0x100), v983(0x0)
    0x98e: v98e = DIV v987, v98c(0x1)
    0x98f: v98f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a4: v9a4 = AND v98f(0xffffffffffffffffffffffffffffffffffffffff), v98e
    0x9a6: JUMP v1b6(0x1bd)

    Begin block 0x1bd
    prev=[0x982], succ=[]
    =================================
    0x1be: v1be(0x40) = CONST 
    0x1c0: v1c0 = MLOAD v1be(0x40)
    0x1c3: v1c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d8: v1d8 = AND v1c3(0xffffffffffffffffffffffffffffffffffffffff), v9a4
    0x1d9: v1d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ee: v1ee = AND v1d9(0xffffffffffffffffffffffffffffffffffffffff), v1d8
    0x1f0: MSTORE v1c0, v1ee
    0x1f1: v1f1(0x20) = CONST 
    0x1f3: v1f3 = ADD v1f1(0x20), v1c0
    0x1f7: v1f7(0x40) = CONST 
    0x1f9: v1f9 = MLOAD v1f7(0x40)
    0x1fc: v1fc = SUB v1f3, v1f9
    0x1fe: RETURN v1f9, v1fc

}

function payto1()() public {
    Begin block 0x1ff
    prev=[], succ=[0x206, 0x20a]
    =================================
    0x200: v200 = CALLVALUE 
    0x201: v201 = ISZERO v200
    0x202: v202(0x20a) = CONST 
    0x205: JUMPI v202(0x20a), v201

    Begin block 0x206
    prev=[0x1ff], succ=[]
    =================================
    0x206: v206(0x0) = CONST 
    0x209: REVERT v206(0x0), v206(0x0)

    Begin block 0x20a
    prev=[0x1ff], succ=[0x9a7]
    =================================
    0x20b: v20b(0x212) = CONST 
    0x20e: v20e(0x9a7) = CONST 
    0x211: JUMP v20e(0x9a7)

    Begin block 0x9a7
    prev=[0x20a], succ=[0x212]
    =================================
    0x9a8: v9a8(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671) = CONST 
    0x9be: JUMP v20b(0x212)

    Begin block 0x212
    prev=[0x9a7], succ=[]
    =================================
    0x213: v213(0x40) = CONST 
    0x215: v215 = MLOAD v213(0x40)
    0x218: v218(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22d: v22d = AND v218(0xffffffffffffffffffffffffffffffffffffffff), v9a8(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671)
    0x22e: v22e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x243: v243 = AND v22e(0xffffffffffffffffffffffffffffffffffffffff), v22d
    0x245: MSTORE v215, v243
    0x246: v246(0x20) = CONST 
    0x248: v248 = ADD v246(0x20), v215
    0x24c: v24c(0x40) = CONST 
    0x24e: v24e = MLOAD v24c(0x40)
    0x251: v251 = SUB v248, v24e
    0x253: RETURN v24e, v251

}

function payto3()() public {
    Begin block 0x254
    prev=[], succ=[0x25b, 0x25f]
    =================================
    0x255: v255 = CALLVALUE 
    0x256: v256 = ISZERO v255
    0x257: v257(0x25f) = CONST 
    0x25a: JUMPI v257(0x25f), v256

    Begin block 0x25b
    prev=[0x254], succ=[]
    =================================
    0x25b: v25b(0x0) = CONST 
    0x25e: REVERT v25b(0x0), v25b(0x0)

    Begin block 0x25f
    prev=[0x254], succ=[0x9bf]
    =================================
    0x260: v260(0x267) = CONST 
    0x263: v263(0x9bf) = CONST 
    0x266: JUMP v263(0x9bf)

    Begin block 0x9bf
    prev=[0x25f], succ=[0x267]
    =================================
    0x9c0: v9c0(0x574c4db1e399859753a09d65b6c5586429663701) = CONST 
    0x9d6: JUMP v260(0x267)

    Begin block 0x267
    prev=[0x9bf], succ=[]
    =================================
    0x268: v268(0x40) = CONST 
    0x26a: v26a = MLOAD v268(0x40)
    0x26d: v26d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x282: v282 = AND v26d(0xffffffffffffffffffffffffffffffffffffffff), v9c0(0x574c4db1e399859753a09d65b6c5586429663701)
    0x283: v283(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298: v298 = AND v283(0xffffffffffffffffffffffffffffffffffffffff), v282
    0x29a: MSTORE v26a, v298
    0x29b: v29b(0x20) = CONST 
    0x29d: v29d = ADD v29b(0x20), v26a
    0x2a1: v2a1(0x40) = CONST 
    0x2a3: v2a3 = MLOAD v2a1(0x40)
    0x2a6: v2a6 = SUB v29d, v2a3
    0x2a8: RETURN v2a3, v2a6

}

function WithdrawToken(uint256)() public {
    Begin block 0x2a9
    prev=[], succ=[0x2b0, 0x2b4]
    =================================
    0x2aa: v2aa = CALLVALUE 
    0x2ab: v2ab = ISZERO v2aa
    0x2ac: v2ac(0x2b4) = CONST 
    0x2af: JUMPI v2ac(0x2b4), v2ab

    Begin block 0x2b0
    prev=[0x2a9], succ=[]
    =================================
    0x2b0: v2b0(0x0) = CONST 
    0x2b3: REVERT v2b0(0x0), v2b0(0x0)

    Begin block 0x2b4
    prev=[0x2a9], succ=[0x9d7]
    =================================
    0x2b5: v2b5(0x2ca) = CONST 
    0x2b8: v2b8(0x4) = CONST 
    0x2bc: v2bc = CALLDATALOAD v2b8(0x4)
    0x2be: v2be(0x20) = CONST 
    0x2c0: v2c0(0x24) = ADD v2be(0x20), v2b8(0x4)
    0x2c6: v2c6(0x9d7) = CONST 
    0x2c9: JUMP v2c6(0x9d7)

    Begin block 0x9d7
    prev=[0x2b4], succ=[0xa30, 0xa34]
    =================================
    0x9d8: v9d8(0x0) = CONST 
    0x9db: v9db(0x0) = CONST 
    0x9de: v9de = SLOAD v9d8(0x0)
    0x9e0: v9e0(0x100) = CONST 
    0x9e3: v9e3(0x1) = EXP v9e0(0x100), v9db(0x0)
    0x9e5: v9e5 = DIV v9de, v9e3(0x1)
    0x9e6: v9e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fb: v9fb = AND v9e6(0xffffffffffffffffffffffffffffffffffffffff), v9e5
    0x9fc: v9fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa11: va11 = AND v9fc(0xffffffffffffffffffffffffffffffffffffffff), v9fb
    0xa12: va12 = CALLER 
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), va12
    0xa29: va29 = EQ va28, va11
    0xa2a: va2a = ISZERO va29
    0xa2b: va2b = ISZERO va2a
    0xa2c: va2c(0xa34) = CONST 
    0xa2f: JUMPI va2c(0xa34), va2b

    Begin block 0xa30
    prev=[0x9d7], succ=[]
    =================================
    0xa30: va30(0x0) = CONST 
    0xa33: REVERT va30(0x0), va30(0x0)

    Begin block 0xa34
    prev=[0x9d7], succ=[0xb10, 0xb14]
    =================================
    0xa35: va35(0x8b0e368af9d27252121205b1db24d9e48f62b236) = CONST 
    0xa4a: va4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5f: va5f(0x8b0e368af9d27252121205b1db24d9e48f62b236) = AND va4a(0xffffffffffffffffffffffffffffffffffffffff), va35(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0xa60: va60(0xa9059cbb) = CONST 
    0xa65: va65(0x0) = CONST 
    0xa69: va69 = SLOAD va65(0x0)
    0xa6b: va6b(0x100) = CONST 
    0xa6e: va6e(0x1) = EXP va6b(0x100), va65(0x0)
    0xa70: va70 = DIV va69, va6e(0x1)
    0xa71: va71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa86: va86 = AND va71(0xffffffffffffffffffffffffffffffffffffffff), va70
    0xa88: va88(0x0) = CONST 
    0xa8a: va8a(0x40) = CONST 
    0xa8c: va8c = MLOAD va8a(0x40)
    0xa8d: va8d(0x20) = CONST 
    0xa8f: va8f = ADD va8d(0x20), va8c
    0xa90: MSTORE va8f, va88(0x0)
    0xa91: va91(0x40) = CONST 
    0xa93: va93 = MLOAD va91(0x40)
    0xa95: va95(0xffffffff) = CONST 
    0xa9a: va9a(0xa9059cbb) = AND va95(0xffffffff), va60(0xa9059cbb)
    0xa9b: va9b(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xab9: vab9(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL va9b(0x100000000000000000000000000000000000000000000000000000000), va9a(0xa9059cbb)
    0xabb: MSTORE va93, vab9(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xabc: vabc(0x4) = CONST 
    0xabe: vabe = ADD vabc(0x4), va93
    0xac1: vac1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad6: vad6 = AND vac1(0xffffffffffffffffffffffffffffffffffffffff), va86
    0xad7: vad7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaec: vaec = AND vad7(0xffffffffffffffffffffffffffffffffffffffff), vad6
    0xaee: MSTORE vabe, vaec
    0xaef: vaef(0x20) = CONST 
    0xaf1: vaf1 = ADD vaef(0x20), vabe
    0xaf4: MSTORE vaf1, v2bc
    0xaf5: vaf5(0x20) = CONST 
    0xaf7: vaf7 = ADD vaf5(0x20), vaf1
    0xafc: vafc(0x20) = CONST 
    0xafe: vafe(0x40) = CONST 
    0xb00: vb00 = MLOAD vafe(0x40)
    0xb03: vb03 = SUB vaf7, vb00
    0xb05: vb05(0x0) = CONST 
    0xb09: vb09 = EXTCODESIZE va5f(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0xb0a: vb0a = ISZERO vb09
    0xb0b: vb0b = ISZERO vb0a
    0xb0c: vb0c(0xb14) = CONST 
    0xb0f: JUMPI vb0c(0xb14), vb0b

    Begin block 0xb10
    prev=[0xa34], succ=[]
    =================================
    0xb10: vb10(0x0) = CONST 
    0xb13: REVERT vb10(0x0), vb10(0x0)

    Begin block 0xb14
    prev=[0xa34], succ=[0xb21, 0xb25]
    =================================
    0xb15: vb15(0x2c6) = CONST 
    0xb18: vb18 = GAS 
    0xb19: vb19 = SUB vb18, vb15(0x2c6)
    0xb1a: vb1a = CALL vb19, va5f(0x8b0e368af9d27252121205b1db24d9e48f62b236), vb05(0x0), vb00, vb03, vb00, vafc(0x20)
    0xb1b: vb1b = ISZERO vb1a
    0xb1c: vb1c = ISZERO vb1b
    0xb1d: vb1d(0xb25) = CONST 
    0xb20: JUMPI vb1d(0xb25), vb1c

    Begin block 0xb21
    prev=[0xb14], succ=[]
    =================================
    0xb21: vb21(0x0) = CONST 
    0xb24: REVERT vb21(0x0), vb21(0x0)

    Begin block 0xb25
    prev=[0xb14], succ=[0x2ca]
    =================================
    0xb29: vb29(0x40) = CONST 
    0xb2b: vb2b = MLOAD vb29(0x40)
    0xb2d: vb2d = MLOAD vb2b
    0xb35: JUMP v2b5(0x2ca)

    Begin block 0x2ca
    prev=[0xb25], succ=[]
    =================================
    0x2cb: v2cb(0x40) = CONST 
    0x2cd: v2cd = MLOAD v2cb(0x40)
    0x2d0: v2d0 = ISZERO vb2d
    0x2d1: v2d1 = ISZERO v2d0
    0x2d2: v2d2 = ISZERO v2d1
    0x2d3: v2d3 = ISZERO v2d2
    0x2d5: MSTORE v2cd, v2d3
    0x2d6: v2d6(0x20) = CONST 
    0x2d8: v2d8 = ADD v2d6(0x20), v2cd
    0x2dc: v2dc(0x40) = CONST 
    0x2de: v2de = MLOAD v2dc(0x40)
    0x2e1: v2e1 = SUB v2d8, v2de
    0x2e3: RETURN v2de, v2e1

}

function minLot()() public {
    Begin block 0x2e4
    prev=[], succ=[0x2eb, 0x2ef]
    =================================
    0x2e5: v2e5 = CALLVALUE 
    0x2e6: v2e6 = ISZERO v2e5
    0x2e7: v2e7(0x2ef) = CONST 
    0x2ea: JUMPI v2e7(0x2ef), v2e6

    Begin block 0x2eb
    prev=[0x2e4], succ=[]
    =================================
    0x2eb: v2eb(0x0) = CONST 
    0x2ee: REVERT v2eb(0x0), v2eb(0x0)

    Begin block 0x2ef
    prev=[0x2e4], succ=[0xb36]
    =================================
    0x2f0: v2f0(0x2f7) = CONST 
    0x2f3: v2f3(0xb36) = CONST 
    0x2f6: JUMP v2f3(0xb36)

    Begin block 0xb36
    prev=[0x2ef], succ=[0x2f7]
    =================================
    0xb37: vb37(0x2) = CONST 
    0xb39: vb39 = SLOAD vb37(0x2)
    0xb3b: JUMP v2f0(0x2f7)

    Begin block 0x2f7
    prev=[0xb36], succ=[]
    =================================
    0x2f8: v2f8(0x40) = CONST 
    0x2fa: v2fa = MLOAD v2f8(0x40)
    0x2fe: MSTORE v2fa, vb39
    0x2ff: v2ff(0x20) = CONST 
    0x301: v301 = ADD v2ff(0x20), v2fa
    0x305: v305(0x40) = CONST 
    0x307: v307 = MLOAD v305(0x40)
    0x30a: v30a = SUB v301, v307
    0x30c: RETURN v307, v30a

}

function share1()() public {
    Begin block 0x30d
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30e: v30e = CALLVALUE 
    0x30f: v30f = ISZERO v30e
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30d], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30d], succ=[0xb3c]
    =================================
    0x319: v319(0x320) = CONST 
    0x31c: v31c(0xb3c) = CONST 
    0x31f: JUMP v31c(0xb3c)

    Begin block 0xb3c
    prev=[0x318], succ=[0x320]
    =================================
    0xb3d: vb3d(0x320) = CONST 
    0xb41: JUMP v319(0x320)

    Begin block 0x320
    prev=[0xb3c], succ=[]
    =================================
    0x321: v321(0x40) = CONST 
    0x323: v323 = MLOAD v321(0x40)
    0x327: MSTORE v323, vb3d(0x320)
    0x328: v328(0x20) = CONST 
    0x32a: v32a = ADD v328(0x20), v323
    0x32e: v32e(0x40) = CONST 
    0x330: v330 = MLOAD v32e(0x40)
    0x333: v333 = SUB v32a, v330
    0x335: RETURN v330, v333

}

function payto2()() public {
    Begin block 0x336
    prev=[], succ=[0x33d, 0x341]
    =================================
    0x337: v337 = CALLVALUE 
    0x338: v338 = ISZERO v337
    0x339: v339(0x341) = CONST 
    0x33c: JUMPI v339(0x341), v338

    Begin block 0x33d
    prev=[0x336], succ=[]
    =================================
    0x33d: v33d(0x0) = CONST 
    0x340: REVERT v33d(0x0), v33d(0x0)

    Begin block 0x341
    prev=[0x336], succ=[0xb42]
    =================================
    0x342: v342(0x349) = CONST 
    0x345: v345(0xb42) = CONST 
    0x348: JUMP v345(0xb42)

    Begin block 0xb42
    prev=[0x341], succ=[0x349]
    =================================
    0xb43: vb43(0xd58f863de3bb877f24996291cc3c659b3550d58e) = CONST 
    0xb59: JUMP v342(0x349)

    Begin block 0x349
    prev=[0xb42], succ=[]
    =================================
    0x34a: v34a(0x40) = CONST 
    0x34c: v34c = MLOAD v34a(0x40)
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x364: v364 = AND v34f(0xffffffffffffffffffffffffffffffffffffffff), vb43(0xd58f863de3bb877f24996291cc3c659b3550d58e)
    0x365: v365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37a: v37a = AND v365(0xffffffffffffffffffffffffffffffffffffffff), v364
    0x37c: MSTORE v34c, v37a
    0x37d: v37d(0x20) = CONST 
    0x37f: v37f = ADD v37d(0x20), v34c
    0x383: v383(0x40) = CONST 
    0x385: v385 = MLOAD v383(0x40)
    0x388: v388 = SUB v37f, v385
    0x38a: RETURN v385, v388

}

function share2()() public {
    Begin block 0x38b
    prev=[], succ=[0x392, 0x396]
    =================================
    0x38c: v38c = CALLVALUE 
    0x38d: v38d = ISZERO v38c
    0x38e: v38e(0x396) = CONST 
    0x391: JUMPI v38e(0x396), v38d

    Begin block 0x392
    prev=[0x38b], succ=[]
    =================================
    0x392: v392(0x0) = CONST 
    0x395: REVERT v392(0x0), v392(0x0)

    Begin block 0x396
    prev=[0x38b], succ=[0xb5a]
    =================================
    0x397: v397(0x39e) = CONST 
    0x39a: v39a(0xb5a) = CONST 
    0x39d: JUMP v39a(0xb5a)

    Begin block 0xb5a
    prev=[0x396], succ=[0x39e]
    =================================
    0xb5b: vb5b(0x64) = CONST 
    0xb5e: JUMP v397(0x39e)

    Begin block 0x39e
    prev=[0xb5a], succ=[]
    =================================
    0x39f: v39f(0x40) = CONST 
    0x3a1: v3a1 = MLOAD v39f(0x40)
    0x3a5: MSTORE v3a1, vb5b(0x64)
    0x3a6: v3a6(0x20) = CONST 
    0x3a8: v3a8 = ADD v3a6(0x20), v3a1
    0x3ac: v3ac(0x40) = CONST 
    0x3ae: v3ae = MLOAD v3ac(0x40)
    0x3b1: v3b1 = SUB v3a8, v3ae
    0x3b3: RETURN v3ae, v3b1

}

function SetMinLot(uint256)() public {
    Begin block 0x3b4
    prev=[], succ=[0x3bb, 0x3bf]
    =================================
    0x3b5: v3b5 = CALLVALUE 
    0x3b6: v3b6 = ISZERO v3b5
    0x3b7: v3b7(0x3bf) = CONST 
    0x3ba: JUMPI v3b7(0x3bf), v3b6

    Begin block 0x3bb
    prev=[0x3b4], succ=[]
    =================================
    0x3bb: v3bb(0x0) = CONST 
    0x3be: REVERT v3bb(0x0), v3bb(0x0)

    Begin block 0x3bf
    prev=[0x3b4], succ=[0x3d5]
    =================================
    0x3c0: v3c0(0x3d5) = CONST 
    0x3c3: v3c3(0x4) = CONST 
    0x3c7: v3c7 = CALLDATALOAD v3c3(0x4)
    0x3c9: v3c9(0x20) = CONST 
    0x3cb: v3cb(0x24) = ADD v3c9(0x20), v3c3(0x4)
    0x3d1: v3d1(0xb5f) = CONST 
    0x3d4: CALLPRIVATE v3d1(0xb5f), v3c7, v3c0(0x3d5)

    Begin block 0x3d5
    prev=[0x3bf], succ=[]
    =================================
    0x3d6: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x3d7
    prev=[], succ=[0x3de, 0x3e2]
    =================================
    0x3d8: v3d8 = CALLVALUE 
    0x3d9: v3d9 = ISZERO v3d8
    0x3da: v3da(0x3e2) = CONST 
    0x3dd: JUMPI v3da(0x3e2), v3d9

    Begin block 0x3de
    prev=[0x3d7], succ=[]
    =================================
    0x3de: v3de(0x0) = CONST 
    0x3e1: REVERT v3de(0x0), v3de(0x0)

    Begin block 0x3e2
    prev=[0x3d7], succ=[0xbd8]
    =================================
    0x3e3: v3e3(0x40e) = CONST 
    0x3e6: v3e6(0x4) = CONST 
    0x3ea: v3ea = CALLDATALOAD v3e6(0x4)
    0x3eb: v3eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x400: v400 = AND v3eb(0xffffffffffffffffffffffffffffffffffffffff), v3ea
    0x402: v402(0x20) = CONST 
    0x404: v404(0x24) = ADD v402(0x20), v3e6(0x4)
    0x40a: v40a(0xbd8) = CONST 
    0x40d: JUMP v40a(0xbd8)

    Begin block 0xbd8
    prev=[0x3e2], succ=[0xc2f, 0xc33]
    =================================
    0xbd9: vbd9(0x0) = CONST 
    0xbdd: vbdd = SLOAD vbd9(0x0)
    0xbdf: vbdf(0x100) = CONST 
    0xbe2: vbe2(0x1) = EXP vbdf(0x100), vbd9(0x0)
    0xbe4: vbe4 = DIV vbdd, vbe2(0x1)
    0xbe5: vbe5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbfa: vbfa = AND vbe5(0xffffffffffffffffffffffffffffffffffffffff), vbe4
    0xbfb: vbfb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc10: vc10 = AND vbfb(0xffffffffffffffffffffffffffffffffffffffff), vbfa
    0xc11: vc11 = CALLER 
    0xc12: vc12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc27: vc27 = AND vc12(0xffffffffffffffffffffffffffffffffffffffff), vc11
    0xc28: vc28 = EQ vc27, vc10
    0xc29: vc29 = ISZERO vc28
    0xc2a: vc2a = ISZERO vc29
    0xc2b: vc2b(0xc33) = CONST 
    0xc2e: JUMPI vc2b(0xc33), vc2a

    Begin block 0xc2f
    prev=[0xbd8], succ=[]
    =================================
    0xc2f: vc2f(0x0) = CONST 
    0xc32: REVERT vc2f(0x0), vc2f(0x0)

    Begin block 0xc33
    prev=[0xbd8], succ=[0x40e]
    =================================
    0xc35: vc35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4a: vc4a = AND vc35(0xffffffffffffffffffffffffffffffffffffffff), v400
    0xc4b: vc4b(0x0) = CONST 
    0xc4f: vc4f = SLOAD vc4b(0x0)
    0xc51: vc51(0x100) = CONST 
    0xc54: vc54(0x1) = EXP vc51(0x100), vc4b(0x0)
    0xc56: vc56 = DIV vc4f, vc54(0x1)
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6c: vc6c = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc6d: vc6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc82: vc82 = AND vc6d(0xffffffffffffffffffffffffffffffffffffffff), vc6c
    0xc83: vc83(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xca4: vca4(0x40) = CONST 
    0xca6: vca6 = MLOAD vca4(0x40)
    0xca7: vca7(0x40) = CONST 
    0xca9: vca9 = MLOAD vca7(0x40)
    0xcac: vcac = SUB vca6, vca9
    0xcae: LOG3 vca9, vcac, vc83(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vc82, vc4a
    0xcb0: vcb0(0x0) = CONST 
    0xcb3: vcb3(0x100) = CONST 
    0xcb6: vcb6(0x1) = EXP vcb3(0x100), vcb0(0x0)
    0xcb8: vcb8 = SLOAD vcb0(0x0)
    0xcba: vcba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccf: vccf(0xffffffffffffffffffffffffffffffffffffffff) = MUL vcba(0xffffffffffffffffffffffffffffffffffffffff), vcb6(0x1)
    0xcd0: vcd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vccf(0xffffffffffffffffffffffffffffffffffffffff)
    0xcd1: vcd1 = AND vcd0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcb8
    0xcd4: vcd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce9: vce9 = AND vcd4(0xffffffffffffffffffffffffffffffffffffffff), v400
    0xcea: vcea = MUL vce9, vcb6(0x1)
    0xceb: vceb = OR vcea, vcd1
    0xced: SSTORE vcb0(0x0), vceb
    0xcf0: JUMP v3e3(0x40e)

    Begin block 0x40e
    prev=[0xc33], succ=[]
    =================================
    0x40f: STOP 

}

function token()() public {
    Begin block 0x410
    prev=[], succ=[0x417, 0x41b]
    =================================
    0x411: v411 = CALLVALUE 
    0x412: v412 = ISZERO v411
    0x413: v413(0x41b) = CONST 
    0x416: JUMPI v413(0x41b), v412

    Begin block 0x417
    prev=[0x410], succ=[]
    =================================
    0x417: v417(0x0) = CONST 
    0x41a: REVERT v417(0x0), v417(0x0)

    Begin block 0x41b
    prev=[0x410], succ=[0xcf1]
    =================================
    0x41c: v41c(0x423) = CONST 
    0x41f: v41f(0xcf1) = CONST 
    0x422: JUMP v41f(0xcf1)

    Begin block 0xcf1
    prev=[0x41b], succ=[0x423]
    =================================
    0xcf2: vcf2(0x8b0e368af9d27252121205b1db24d9e48f62b236) = CONST 
    0xd08: JUMP v41c(0x423)

    Begin block 0x423
    prev=[0xcf1], succ=[]
    =================================
    0x424: v424(0x40) = CONST 
    0x426: v426 = MLOAD v424(0x40)
    0x429: v429(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43e: v43e = AND v429(0xffffffffffffffffffffffffffffffffffffffff), vcf2(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0x43f: v43f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x454: v454 = AND v43f(0xffffffffffffffffffffffffffffffffffffffff), v43e
    0x456: MSTORE v426, v454
    0x457: v457(0x20) = CONST 
    0x459: v459 = ADD v457(0x20), v426
    0x45d: v45d(0x40) = CONST 
    0x45f: v45f = MLOAD v45d(0x40)
    0x462: v462 = SUB v459, v45f
    0x464: RETURN v45f, v462

}

function 0x465(v465arg0) private {
    Begin block 0x465
    prev=[], succ=[0x477, 0x478]
    =================================
    0x466: v466(0x0) = CONST 
    0x469: v469(0x0) = CONST 
    0x46c: v46c(0x1) = CONST 
    0x46e: v46e = SLOAD v46c(0x1)
    0x46f: v46f = CALLVALUE 
    0x471: v471 = ISZERO v46e
    0x472: v472 = ISZERO v471
    0x473: v473(0x478) = CONST 
    0x476: JUMPI v473(0x478), v472

    Begin block 0x477
    prev=[0x465], succ=[]
    =================================
    0x477: THROW 

    Begin block 0x478
    prev=[0x465], succ=[0x52e, 0x532]
    =================================
    0x479: v479 = DIV v46f, v46e
    0x47c: v47c(0x8b0e368af9d27252121205b1db24d9e48f62b236) = CONST 
    0x491: v491(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a6: v4a6(0x8b0e368af9d27252121205b1db24d9e48f62b236) = AND v491(0xffffffffffffffffffffffffffffffffffffffff), v47c(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0x4a7: v4a7(0x70a08231) = CONST 
    0x4ac: v4ac = ADDRESS 
    0x4ad: v4ad(0x0) = CONST 
    0x4af: v4af(0x40) = CONST 
    0x4b1: v4b1 = MLOAD v4af(0x40)
    0x4b2: v4b2(0x20) = CONST 
    0x4b4: v4b4 = ADD v4b2(0x20), v4b1
    0x4b5: MSTORE v4b4, v4ad(0x0)
    0x4b6: v4b6(0x40) = CONST 
    0x4b8: v4b8 = MLOAD v4b6(0x40)
    0x4ba: v4ba(0xffffffff) = CONST 
    0x4bf: v4bf(0x70a08231) = AND v4ba(0xffffffff), v4a7(0x70a08231)
    0x4c0: v4c0(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x4de: v4de(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v4c0(0x100000000000000000000000000000000000000000000000000000000), v4bf(0x70a08231)
    0x4e0: MSTORE v4b8, v4de(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x4e1: v4e1(0x4) = CONST 
    0x4e3: v4e3 = ADD v4e1(0x4), v4b8
    0x4e6: v4e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4fb: v4fb = AND v4e6(0xffffffffffffffffffffffffffffffffffffffff), v4ac
    0x4fc: v4fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x511: v511 = AND v4fc(0xffffffffffffffffffffffffffffffffffffffff), v4fb
    0x513: MSTORE v4e3, v511
    0x514: v514(0x20) = CONST 
    0x516: v516 = ADD v514(0x20), v4e3
    0x51a: v51a(0x20) = CONST 
    0x51c: v51c(0x40) = CONST 
    0x51e: v51e = MLOAD v51c(0x40)
    0x521: v521 = SUB v516, v51e
    0x523: v523(0x0) = CONST 
    0x527: v527 = EXTCODESIZE v4a6(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0x528: v528 = ISZERO v527
    0x529: v529 = ISZERO v528
    0x52a: v52a(0x532) = CONST 
    0x52d: JUMPI v52a(0x532), v529

    Begin block 0x52e
    prev=[0x478], succ=[]
    =================================
    0x52e: v52e(0x0) = CONST 
    0x531: REVERT v52e(0x0), v52e(0x0)

    Begin block 0x532
    prev=[0x478], succ=[0x53f, 0x543]
    =================================
    0x533: v533(0x2c6) = CONST 
    0x536: v536 = GAS 
    0x537: v537 = SUB v536, v533(0x2c6)
    0x538: v538 = CALL v537, v4a6(0x8b0e368af9d27252121205b1db24d9e48f62b236), v523(0x0), v51e, v521, v51e, v51a(0x20)
    0x539: v539 = ISZERO v538
    0x53a: v53a = ISZERO v539
    0x53b: v53b(0x543) = CONST 
    0x53e: JUMPI v53b(0x543), v53a

    Begin block 0x53f
    prev=[0x532], succ=[]
    =================================
    0x53f: v53f(0x0) = CONST 
    0x542: REVERT v53f(0x0), v53f(0x0)

    Begin block 0x543
    prev=[0x532], succ=[0x563, 0x568]
    =================================
    0x547: v547(0x40) = CONST 
    0x549: v549 = MLOAD v547(0x40)
    0x54b: v54b = MLOAD v549
    0x550: v550(0x0) = CONST 
    0x554: v554(0x1) = CONST 
    0x556: v556 = SLOAD v554(0x1)
    0x558: v558 = MUL v54b, v556
    0x55c: v55c = CALLVALUE 
    0x55d: v55d = GT v55c, v558
    0x55e: v55e = ISZERO v55d
    0x55f: v55f(0x568) = CONST 
    0x562: JUMPI v55f(0x568), v55e

    Begin block 0x563
    prev=[0x543], succ=[0x568]
    =================================
    0x564: v564 = CALLVALUE 
    0x565: v565 = SUB v564, v558
    0x1a88: v1a88(0x568) = CONST 
    0x1aa8: JUMP v1a88(0x568)

    Begin block 0x568
    prev=[0x543, 0x563], succ=[0x572, 0x5b2]
    =================================
    0x568_0x1: v568_1 = PHI v550(0x0), v565
    0x569: v569(0x0) = CONST 
    0x56c: v56c = GT v568_1, v569(0x0)
    0x56d: v56d = ISZERO v56c
    0x56e: v56e(0x5b2) = CONST 
    0x571: JUMPI v56e(0x5b2), v56d

    Begin block 0x572
    prev=[0x568], succ=[0x5ad, 0x5b1]
    =================================
    0x572: v572 = CALLER 
    0x572_0x1: v572_1 = PHI v550(0x0), v565
    0x573: v573(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x588: v588 = AND v573(0xffffffffffffffffffffffffffffffffffffffff), v572
    0x589: v589(0x8fc) = CONST 
    0x58f: v58f = ISZERO v572_1
    0x590: v590 = MUL v58f, v589(0x8fc)
    0x592: v592(0x40) = CONST 
    0x594: v594 = MLOAD v592(0x40)
    0x595: v595(0x0) = CONST 
    0x597: v597(0x40) = CONST 
    0x599: v599 = MLOAD v597(0x40)
    0x59c: v59c = SUB v594, v599
    0x5a1: v5a1 = CALL v590, v588, v572_1, v599, v59c, v599, v595(0x0)
    0x5a7: v5a7 = ISZERO v5a1
    0x5a8: v5a8 = ISZERO v5a7
    0x5a9: v5a9(0x5b1) = CONST 
    0x5ac: JUMPI v5a9(0x5b1), v5a8

    Begin block 0x5ad
    prev=[0x572], succ=[]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5b0: REVERT v5ad(0x0), v5ad(0x0)

    Begin block 0x5b1
    prev=[0x572], succ=[0x5b2]
    =================================
    0x2488: v2488(0x5b2) = CONST 
    0x24a8: JUMP v2488(0x5b2)

    Begin block 0x5b2
    prev=[0x568, 0x5b1], succ=[0x5bd, 0x7170]
    =================================
    0x5b3: v5b3(0x2) = CONST 
    0x5b5: v5b5 = SLOAD v5b3(0x2)
    0x5b7: v5b7 = GT v479, v5b5
    0x5b8: v5b8 = ISZERO v5b7
    0x5b9: v5b9(0x7170) = CONST 
    0x5bc: JUMPI v5b9(0x7170), v5b8

    Begin block 0x5bd
    prev=[0x5b2], succ=[0x677, 0x67b]
    =================================
    0x5bd: v5bd(0x8b0e368af9d27252121205b1db24d9e48f62b236) = CONST 
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e7: v5e7(0x8b0e368af9d27252121205b1db24d9e48f62b236) = AND v5d2(0xffffffffffffffffffffffffffffffffffffffff), v5bd(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0x5e8: v5e8(0xa9059cbb) = CONST 
    0x5ed: v5ed = CALLER 
    0x5ef: v5ef(0x0) = CONST 
    0x5f1: v5f1(0x40) = CONST 
    0x5f3: v5f3 = MLOAD v5f1(0x40)
    0x5f4: v5f4(0x20) = CONST 
    0x5f6: v5f6 = ADD v5f4(0x20), v5f3
    0x5f7: MSTORE v5f6, v5ef(0x0)
    0x5f8: v5f8(0x40) = CONST 
    0x5fa: v5fa = MLOAD v5f8(0x40)
    0x5fc: v5fc(0xffffffff) = CONST 
    0x601: v601(0xa9059cbb) = AND v5fc(0xffffffff), v5e8(0xa9059cbb)
    0x602: v602(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x620: v620(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v602(0x100000000000000000000000000000000000000000000000000000000), v601(0xa9059cbb)
    0x622: MSTORE v5fa, v620(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x623: v623(0x4) = CONST 
    0x625: v625 = ADD v623(0x4), v5fa
    0x628: v628(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63d: v63d = AND v628(0xffffffffffffffffffffffffffffffffffffffff), v5ed
    0x63e: v63e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x653: v653 = AND v63e(0xffffffffffffffffffffffffffffffffffffffff), v63d
    0x655: MSTORE v625, v653
    0x656: v656(0x20) = CONST 
    0x658: v658 = ADD v656(0x20), v625
    0x65b: MSTORE v658, v479
    0x65c: v65c(0x20) = CONST 
    0x65e: v65e = ADD v65c(0x20), v658
    0x663: v663(0x20) = CONST 
    0x665: v665(0x40) = CONST 
    0x667: v667 = MLOAD v665(0x40)
    0x66a: v66a = SUB v65e, v667
    0x66c: v66c(0x0) = CONST 
    0x670: v670 = EXTCODESIZE v5e7(0x8b0e368af9d27252121205b1db24d9e48f62b236)
    0x671: v671 = ISZERO v670
    0x672: v672 = ISZERO v671
    0x673: v673(0x67b) = CONST 
    0x676: JUMPI v673(0x67b), v672

    Begin block 0x677
    prev=[0x5bd], succ=[]
    =================================
    0x677: v677(0x0) = CONST 
    0x67a: REVERT v677(0x0), v677(0x0)

    Begin block 0x67b
    prev=[0x5bd], succ=[0x688, 0x68c]
    =================================
    0x67c: v67c(0x2c6) = CONST 
    0x67f: v67f = GAS 
    0x680: v680 = SUB v67f, v67c(0x2c6)
    0x681: v681 = CALL v680, v5e7(0x8b0e368af9d27252121205b1db24d9e48f62b236), v66c(0x0), v667, v66a, v667, v663(0x20)
    0x682: v682 = ISZERO v681
    0x683: v683 = ISZERO v682
    0x684: v684(0x68c) = CONST 
    0x687: JUMPI v684(0x68c), v683

    Begin block 0x688
    prev=[0x67b], succ=[]
    =================================
    0x688: v688(0x0) = CONST 
    0x68b: REVERT v688(0x0), v688(0x0)

    Begin block 0x68c
    prev=[0x67b], succ=[0x69d, 0x6a1]
    =================================
    0x690: v690(0x40) = CONST 
    0x692: v692 = MLOAD v690(0x40)
    0x694: v694 = MLOAD v692
    0x697: v697 = ISZERO v694
    0x698: v698 = ISZERO v697
    0x699: v699(0x6a1) = CONST 
    0x69c: JUMPI v699(0x6a1), v698

    Begin block 0x69d
    prev=[0x68c], succ=[]
    =================================
    0x69d: v69d(0x0) = CONST 
    0x6a0: REVERT v69d(0x0), v69d(0x0)

    Begin block 0x6a1
    prev=[0x68c], succ=[0x6df, 0x6e0]
    =================================
    0x6a2: v6a2(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671) = CONST 
    0x6b7: v6b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cc: v6cc(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671) = AND v6b7(0xffffffffffffffffffffffffffffffffffffffff), v6a2(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671)
    0x6cd: v6cd(0x8fc) = CONST 
    0x6d0: v6d0(0x3e8) = CONST 
    0x6d3: v6d3(0x320) = CONST 
    0x6d6: v6d6 = CALLVALUE 
    0x6d7: v6d7 = MUL v6d6, v6d3(0x320)
    0x6d9: v6d9(0x0) = ISZERO v6d0(0x3e8)
    0x6da: v6da(0x1) = ISZERO v6d9(0x0)
    0x6db: v6db(0x6e0) = CONST 
    0x6de: JUMPI v6db(0x6e0), v6da(0x1)

    Begin block 0x6df
    prev=[0x6a1], succ=[]
    =================================
    0x6df: THROW 

    Begin block 0x6e0
    prev=[0x6a1], succ=[0x702, 0x706]
    =================================
    0x6e1: v6e1 = DIV v6d7, v6d0(0x3e8)
    0x6e4: v6e4 = ISZERO v6e1
    0x6e5: v6e5 = MUL v6e4, v6cd(0x8fc)
    0x6e7: v6e7(0x40) = CONST 
    0x6e9: v6e9 = MLOAD v6e7(0x40)
    0x6ea: v6ea(0x0) = CONST 
    0x6ec: v6ec(0x40) = CONST 
    0x6ee: v6ee = MLOAD v6ec(0x40)
    0x6f1: v6f1 = SUB v6e9, v6ee
    0x6f6: v6f6 = CALL v6e5, v6cc(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671), v6e1, v6ee, v6f1, v6ee, v6ea(0x0)
    0x6fc: v6fc = ISZERO v6f6
    0x6fd: v6fd = ISZERO v6fc
    0x6fe: v6fe(0x706) = CONST 
    0x701: JUMPI v6fe(0x706), v6fd

    Begin block 0x702
    prev=[0x6e0], succ=[]
    =================================
    0x702: v702(0x0) = CONST 
    0x705: REVERT v702(0x0), v702(0x0)

    Begin block 0x706
    prev=[0x6e0], succ=[0x743, 0x744]
    =================================
    0x707: v707(0xd58f863de3bb877f24996291cc3c659b3550d58e) = CONST 
    0x71c: v71c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x731: v731(0xd58f863de3bb877f24996291cc3c659b3550d58e) = AND v71c(0xffffffffffffffffffffffffffffffffffffffff), v707(0xd58f863de3bb877f24996291cc3c659b3550d58e)
    0x732: v732(0x8fc) = CONST 
    0x735: v735(0x3e8) = CONST 
    0x738: v738(0x64) = CONST 
    0x73a: v73a = CALLVALUE 
    0x73b: v73b = MUL v73a, v738(0x64)
    0x73d: v73d(0x0) = ISZERO v735(0x3e8)
    0x73e: v73e(0x1) = ISZERO v73d(0x0)
    0x73f: v73f(0x744) = CONST 
    0x742: JUMPI v73f(0x744), v73e(0x1)

    Begin block 0x743
    prev=[0x706], succ=[]
    =================================
    0x743: THROW 

    Begin block 0x744
    prev=[0x706], succ=[0x766, 0x76a]
    =================================
    0x745: v745 = DIV v73b, v735(0x3e8)
    0x748: v748 = ISZERO v745
    0x749: v749 = MUL v748, v732(0x8fc)
    0x74b: v74b(0x40) = CONST 
    0x74d: v74d = MLOAD v74b(0x40)
    0x74e: v74e(0x0) = CONST 
    0x750: v750(0x40) = CONST 
    0x752: v752 = MLOAD v750(0x40)
    0x755: v755 = SUB v74d, v752
    0x75a: v75a = CALL v749, v731(0xd58f863de3bb877f24996291cc3c659b3550d58e), v745, v752, v755, v752, v74e(0x0)
    0x760: v760 = ISZERO v75a
    0x761: v761 = ISZERO v760
    0x762: v762(0x76a) = CONST 
    0x765: JUMPI v762(0x76a), v761

    Begin block 0x766
    prev=[0x744], succ=[]
    =================================
    0x766: v766(0x0) = CONST 
    0x769: REVERT v766(0x0), v766(0x0)

    Begin block 0x76a
    prev=[0x744], succ=[0x7a7, 0x7a8]
    =================================
    0x76b: v76b(0x574c4db1e399859753a09d65b6c5586429663701) = CONST 
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x795: v795(0x574c4db1e399859753a09d65b6c5586429663701) = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v76b(0x574c4db1e399859753a09d65b6c5586429663701)
    0x796: v796(0x8fc) = CONST 
    0x799: v799(0x3e8) = CONST 
    0x79c: v79c(0x5) = CONST 
    0x79e: v79e = CALLVALUE 
    0x79f: v79f = MUL v79e, v79c(0x5)
    0x7a1: v7a1(0x0) = ISZERO v799(0x3e8)
    0x7a2: v7a2(0x1) = ISZERO v7a1(0x0)
    0x7a3: v7a3(0x7a8) = CONST 
    0x7a6: JUMPI v7a3(0x7a8), v7a2(0x1)

    Begin block 0x7a7
    prev=[0x76a], succ=[]
    =================================
    0x7a7: THROW 

    Begin block 0x7a8
    prev=[0x76a], succ=[0x7ca, 0x7ce]
    =================================
    0x7a9: v7a9 = DIV v79f, v799(0x3e8)
    0x7ac: v7ac = ISZERO v7a9
    0x7ad: v7ad = MUL v7ac, v796(0x8fc)
    0x7af: v7af(0x40) = CONST 
    0x7b1: v7b1 = MLOAD v7af(0x40)
    0x7b2: v7b2(0x0) = CONST 
    0x7b4: v7b4(0x40) = CONST 
    0x7b6: v7b6 = MLOAD v7b4(0x40)
    0x7b9: v7b9 = SUB v7b1, v7b6
    0x7be: v7be = CALL v7ad, v795(0x574c4db1e399859753a09d65b6c5586429663701), v7a9, v7b6, v7b9, v7b6, v7b2(0x0)
    0x7c4: v7c4 = ISZERO v7be
    0x7c5: v7c5 = ISZERO v7c4
    0x7c6: v7c6(0x7ce) = CONST 
    0x7c9: JUMPI v7c6(0x7ce), v7c5

    Begin block 0x7ca
    prev=[0x7a8], succ=[]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7cd: REVERT v7ca(0x0), v7ca(0x0)

    Begin block 0x7ce
    prev=[0x7a8], succ=[0x71dd]
    =================================
    0x7cf: v7cf = CALLER 
    0x7d0: v7d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e5: v7e5 = AND v7d0(0xffffffffffffffffffffffffffffffffffffffff), v7cf
    0x7e6: v7e6(0xd7052e17b8d7aa182ba9679deac78572bcc96c656c504fcb56bd24e033e6c30b) = CONST 
    0x807: v807 = CALLVALUE 
    0x809: v809(0x40) = CONST 
    0x80b: v80b = MLOAD v809(0x40)
    0x80f: MSTORE v80b, v807
    0x810: v810(0x20) = CONST 
    0x812: v812 = ADD v810(0x20), v80b
    0x815: MSTORE v812, v479
    0x816: v816(0x20) = CONST 
    0x818: v818 = ADD v816(0x20), v812
    0x81d: v81d(0x40) = CONST 
    0x81f: v81f = MLOAD v81d(0x40)
    0x822: v822 = SUB v818, v81f
    0x824: LOG2 v81f, v822, v7e6(0xd7052e17b8d7aa182ba9679deac78572bcc96c656c504fcb56bd24e033e6c30b), v7e5
    0x2e88: v2e88(0x71dd) = CONST 
    0x2ea8: JUMP v2e88(0x71dd)

    Begin block 0x71dd
    prev=[0x7ce], succ=[]
    =================================
    0x71e2: RETURNPRIVATE v465arg0

    Begin block 0x7170
    prev=[0x5b2], succ=[]
    =================================
    0x7175: RETURNPRIVATE v465arg0

}

function 0x830(v830arg0, v830arg1) private {
    Begin block 0x830
    prev=[], succ=[0x889, 0x88d]
    =================================
    0x831: v831(0x0) = CONST 
    0x834: v834(0x0) = CONST 
    0x837: v837 = SLOAD v831(0x0)
    0x839: v839(0x100) = CONST 
    0x83c: v83c(0x1) = EXP v839(0x100), v834(0x0)
    0x83e: v83e = DIV v837, v83c(0x1)
    0x83f: v83f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x854: v854 = AND v83f(0xffffffffffffffffffffffffffffffffffffffff), v83e
    0x855: v855(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86a: v86a = AND v855(0xffffffffffffffffffffffffffffffffffffffff), v854
    0x86b: v86b = CALLER 
    0x86c: v86c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x881: v881 = AND v86c(0xffffffffffffffffffffffffffffffffffffffff), v86b
    0x882: v882 = EQ v881, v86a
    0x883: v883 = ISZERO v882
    0x884: v884 = ISZERO v883
    0x885: v885(0x88d) = CONST 
    0x888: JUMPI v885(0x88d), v884

    Begin block 0x889
    prev=[0x830], succ=[]
    =================================
    0x889: v889(0x0) = CONST 
    0x88c: REVERT v889(0x0), v889(0x0)

    Begin block 0x88d
    prev=[0x830], succ=[0x8ae, 0x90a]
    =================================
    0x88f: v88f = ADDRESS 
    0x890: v890(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a5: v8a5 = AND v890(0xffffffffffffffffffffffffffffffffffffffff), v88f
    0x8a6: v8a6 = BALANCE v8a5
    0x8a7: v8a7 = LT v8a6, v830arg0
    0x8a8: v8a8 = ISZERO v8a7
    0x8a9: v8a9 = ISZERO v8a8
    0x8aa: v8aa(0x90a) = CONST 
    0x8ad: JUMPI v8aa(0x90a), v8a9

    Begin block 0x8ae
    prev=[0x88d], succ=[0x7195]
    =================================
    0x8ae: v8ae(0x0) = CONST 
    0x8b2: v8b2 = SLOAD v8ae(0x0)
    0x8b4: v8b4(0x100) = CONST 
    0x8b7: v8b7(0x1) = EXP v8b4(0x100), v8ae(0x0)
    0x8b9: v8b9 = DIV v8b2, v8b7(0x1)
    0x8ba: v8ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cf: v8cf = AND v8ba(0xffffffffffffffffffffffffffffffffffffffff), v8b9
    0x8d0: v8d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e5: v8e5 = AND v8d0(0xffffffffffffffffffffffffffffffffffffffff), v8cf
    0x8e6: v8e6(0x8fc) = CONST 
    0x8ec: v8ec = ISZERO v830arg0
    0x8ed: v8ed = MUL v8ec, v8e6(0x8fc)
    0x8ef: v8ef(0x40) = CONST 
    0x8f1: v8f1 = MLOAD v8ef(0x40)
    0x8f2: v8f2(0x0) = CONST 
    0x8f4: v8f4(0x40) = CONST 
    0x8f6: v8f6 = MLOAD v8f4(0x40)
    0x8f9: v8f9 = SUB v8f1, v8f6
    0x8fe: v8fe = CALL v8ed, v8e5, v830arg0, v8f6, v8f9, v8f6, v8f2(0x0)
    0x906: v906(0x7195) = CONST 
    0x909: JUMP v906(0x7195)

    Begin block 0x7195
    prev=[0x8ae], succ=[]
    =================================
    0x7199: RETURNPRIVATE v830arg1, v8fe

    Begin block 0x90a
    prev=[0x88d], succ=[0x71b9]
    =================================
    0x3888: v3888(0x71b9) = CONST 
    0x38a8: JUMP v3888(0x71b9)

    Begin block 0x71b9
    prev=[0x90a], succ=[]
    =================================
    0x71bd: RETURNPRIVATE v830arg1, v831(0x0)

}

function 0xb5f(vb5farg0, vb5farg1) private {
    Begin block 0xb5f
    prev=[], succ=[0xbb6, 0xbba]
    =================================
    0xb60: vb60(0x0) = CONST 
    0xb64: vb64 = SLOAD vb60(0x0)
    0xb66: vb66(0x100) = CONST 
    0xb69: vb69(0x1) = EXP vb66(0x100), vb60(0x0)
    0xb6b: vb6b = DIV vb64, vb69(0x1)
    0xb6c: vb6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb81: vb81 = AND vb6c(0xffffffffffffffffffffffffffffffffffffffff), vb6b
    0xb82: vb82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb97: vb97 = AND vb82(0xffffffffffffffffffffffffffffffffffffffff), vb81
    0xb98: vb98 = CALLER 
    0xb99: vb99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbae: vbae = AND vb99(0xffffffffffffffffffffffffffffffffffffffff), vb98
    0xbaf: vbaf = EQ vbae, vb97
    0xbb0: vbb0 = ISZERO vbaf
    0xbb1: vbb1 = ISZERO vbb0
    0xbb2: vbb2(0xbba) = CONST 
    0xbb5: JUMPI vbb2(0xbba), vbb1

    Begin block 0xbb6
    prev=[0xb5f], succ=[]
    =================================
    0xbb6: vbb6(0x0) = CONST 
    0xbb9: REVERT vbb6(0x0), vbb6(0x0)

    Begin block 0xbba
    prev=[0xb5f], succ=[0xbc5, 0xbd0]
    =================================
    0xbbb: vbbb(0x5) = CONST 
    0xbbe: vbbe = LT vb5farg0, vbbb(0x5)
    0xbbf: vbbf = ISZERO vbbe
    0xbc0: vbc0 = ISZERO vbbf
    0xbc1: vbc1(0xbd0) = CONST 
    0xbc4: JUMPI vbc1(0xbd0), vbc0

    Begin block 0xbc5
    prev=[0xbba], succ=[0xbd5]
    =================================
    0xbc6: vbc6(0x2) = CONST 
    0xbca: SSTORE vbc6(0x2), vb5farg0
    0xbcc: vbcc(0xbd5) = CONST 
    0xbcf: JUMP vbcc(0xbd5)

    Begin block 0xbd5
    prev=[0xbc5], succ=[]
    =================================
    0xbd7: RETURNPRIVATE vb5farg1

    Begin block 0xbd0
    prev=[0xbba], succ=[]
    =================================
    0xbd1: vbd1(0x0) = CONST 
    0xbd4: REVERT vbd1(0x0), vbd1(0x0)

}

function fallback()() public {
    Begin block 0xe6
    prev=[], succ=[0xee]
    =================================
    0xe7: ve7(0xee) = CONST 
    0xea: vea(0x465) = CONST 
    0xed: CALLPRIVATE vea(0x465), ve7(0xee)

    Begin block 0xee
    prev=[0xe6], succ=[]
    =================================
    0xef: STOP 

}

function share3()() public {
    Begin block 0xf0
    prev=[], succ=[0xf7, 0xfb]
    =================================
    0xf1: vf1 = CALLVALUE 
    0xf2: vf2 = ISZERO vf1
    0xf3: vf3(0xfb) = CONST 
    0xf6: JUMPI vf3(0xfb), vf2

    Begin block 0xf7
    prev=[0xf0], succ=[]
    =================================
    0xf7: vf7(0x0) = CONST 
    0xfa: REVERT vf7(0x0), vf7(0x0)

    Begin block 0xfb
    prev=[0xf0], succ=[0x82b]
    =================================
    0xfc: vfc(0x103) = CONST 
    0xff: vff(0x82b) = CONST 
    0x102: JUMP vff(0x82b)

    Begin block 0x82b
    prev=[0xfb], succ=[0x103]
    =================================
    0x82c: v82c(0x5) = CONST 
    0x82f: JUMP vfc(0x103)

    Begin block 0x103
    prev=[0x82b], succ=[]
    =================================
    0x104: v104(0x40) = CONST 
    0x106: v106 = MLOAD v104(0x40)
    0x10a: MSTORE v106, v82c(0x5)
    0x10b: v10b(0x20) = CONST 
    0x10d: v10d = ADD v10b(0x20), v106
    0x111: v111(0x40) = CONST 
    0x113: v113 = MLOAD v111(0x40)
    0x116: v116 = SUB v10d, v113
    0x118: RETURN v113, v116

}

