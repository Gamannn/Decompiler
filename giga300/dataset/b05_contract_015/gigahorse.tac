// ---- Gigahorse recovered facts ----
// Contract: b05_contract_015
// Public functions (26):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   bonusMinEth()  [0x8933d582]
//   bonusPct()  [0x55dc288a]
//   burn(uint256)  [0x42966c68]
//   crowdsaleEnabled()  [0x71a33e9]
//   decimals()  [0x313ce567]
//   disableCrowdsale()  [0x1447eba]
//   enableCrowdsale()  [0x349c1ee3]
//   ethPerToken()  [0xd22bc441]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   setBonus(uint256,uint256)  [0x37c99b0]
//   setTokenPrice(uint256)  [0x6a61e5fc]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw(uint256)  [0x2e1a7d4d]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (8):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   burn(uint256) guarded by 0xa
//   burn(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   disableCrowdsale() guarded by stor0x0_0_19 [owner/access-guarded]
//   enableCrowdsale() guarded by stor0x0_0_19 [owner/access-guarded]
//   setBonus(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setTokenPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3ddd4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2d9d4: v2d9d4(0x3ddd4) = CONST 
    0x2d9f4: JUMPI v2d9d4(0x3ddd4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x3e7d4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1447eba) = CONST 
    0x3c: v3c = EQ v37(0x1447eba), v35
    0x2e3d4: v2e3d4(0x3e7d4) = CONST 
    0x2e3f4: JUMPI v2e3d4(0x3e7d4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x3f1d4]
    =================================
    0x42: v42(0x37c99b0) = CONST 
    0x47: v47 = EQ v42(0x37c99b0), v35
    0x2edd4: v2edd4(0x3f1d4) = CONST 
    0x2edf4: JUMPI v2edd4(0x3f1d4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x3fbd4]
    =================================
    0x4d: v4d(0x6fdde03) = CONST 
    0x52: v52 = EQ v4d(0x6fdde03), v35
    0x2f7d4: v2f7d4(0x3fbd4) = CONST 
    0x2f7f4: JUMPI v2f7d4(0x3fbd4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x405d4]
    =================================
    0x58: v58(0x71a33e9) = CONST 
    0x5d: v5d = EQ v58(0x71a33e9), v35
    0x301d4: v301d4(0x405d4) = CONST 
    0x301f4: JUMPI v301d4(0x405d4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x40fd4]
    =================================
    0x63: v63(0x95ea7b3) = CONST 
    0x68: v68 = EQ v63(0x95ea7b3), v35
    0x30bd4: v30bd4(0x40fd4) = CONST 
    0x30bf4: JUMPI v30bd4(0x40fd4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x419d4]
    =================================
    0x6e: v6e(0x18160ddd) = CONST 
    0x73: v73 = EQ v6e(0x18160ddd), v35
    0x315d4: v315d4(0x419d4) = CONST 
    0x315f4: JUMPI v315d4(0x419d4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x423d4]
    =================================
    0x79: v79(0x23b872dd) = CONST 
    0x7e: v7e = EQ v79(0x23b872dd), v35
    0x31fd4: v31fd4(0x423d4) = CONST 
    0x31ff4: JUMPI v31fd4(0x423d4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x42dd4]
    =================================
    0x84: v84(0x2e1a7d4d) = CONST 
    0x89: v89 = EQ v84(0x2e1a7d4d), v35
    0x329d4: v329d4(0x42dd4) = CONST 
    0x329f4: JUMPI v329d4(0x42dd4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x437d4]
    =================================
    0x8f: v8f(0x313ce567) = CONST 
    0x94: v94 = EQ v8f(0x313ce567), v35
    0x333d4: v333d4(0x437d4) = CONST 
    0x333f4: JUMPI v333d4(0x437d4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x441d4]
    =================================
    0x9a: v9a(0x349c1ee3) = CONST 
    0x9f: v9f = EQ v9a(0x349c1ee3), v35
    0x33dd4: v33dd4(0x441d4) = CONST 
    0x33df4: JUMPI v33dd4(0x441d4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x44bd4]
    =================================
    0xa5: va5(0x42966c68) = CONST 
    0xaa: vaa = EQ va5(0x42966c68), v35
    0x347d4: v347d4(0x44bd4) = CONST 
    0x347f4: JUMPI v347d4(0x44bd4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x455d4]
    =================================
    0xb0: vb0(0x55dc288a) = CONST 
    0xb5: vb5 = EQ vb0(0x55dc288a), v35
    0x351d4: v351d4(0x455d4) = CONST 
    0x351f4: JUMPI v351d4(0x455d4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x45fd4]
    =================================
    0xbb: vbb(0x6a61e5fc) = CONST 
    0xc0: vc0 = EQ vbb(0x6a61e5fc), v35
    0x35bd4: v35bd4(0x45fd4) = CONST 
    0x35bf4: JUMPI v35bd4(0x45fd4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x469d4]
    =================================
    0xc6: vc6(0x70a08231) = CONST 
    0xcb: vcb = EQ vc6(0x70a08231), v35
    0x365d4: v365d4(0x469d4) = CONST 
    0x365f4: JUMPI v365d4(0x469d4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x473d4]
    =================================
    0xd1: vd1(0x79ba5097) = CONST 
    0xd6: vd6 = EQ vd1(0x79ba5097), v35
    0x36fd4: v36fd4(0x473d4) = CONST 
    0x36ff4: JUMPI v36fd4(0x473d4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x47dd4]
    =================================
    0xdc: vdc(0x8933d582) = CONST 
    0xe1: ve1 = EQ vdc(0x8933d582), v35
    0x379d4: v379d4(0x47dd4) = CONST 
    0x379f4: JUMPI v379d4(0x47dd4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x487d4]
    =================================
    0xe7: ve7(0x8da5cb5b) = CONST 
    0xec: vec = EQ ve7(0x8da5cb5b), v35
    0x383d4: v383d4(0x487d4) = CONST 
    0x383f4: JUMPI v383d4(0x487d4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x491d4]
    =================================
    0xf2: vf2(0x95d89b41) = CONST 
    0xf7: vf7 = EQ vf2(0x95d89b41), v35
    0x38dd4: v38dd4(0x491d4) = CONST 
    0x38df4: JUMPI v38dd4(0x491d4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x49bd4]
    =================================
    0xfd: vfd(0xa9059cbb) = CONST 
    0x102: v102 = EQ vfd(0xa9059cbb), v35
    0x397d4: v397d4(0x49bd4) = CONST 
    0x397f4: JUMPI v397d4(0x49bd4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4a5d4]
    =================================
    0x108: v108(0xcae9ca51) = CONST 
    0x10d: v10d = EQ v108(0xcae9ca51), v35
    0x3a1d4: v3a1d4(0x4a5d4) = CONST 
    0x3a1f4: JUMPI v3a1d4(0x4a5d4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4afd4]
    =================================
    0x113: v113(0xd22bc441) = CONST 
    0x118: v118 = EQ v113(0xd22bc441), v35
    0x3abd4: v3abd4(0x4afd4) = CONST 
    0x3abf4: JUMPI v3abd4(0x4afd4), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4b9d4]
    =================================
    0x11e: v11e(0xd4ee1d90) = CONST 
    0x123: v123 = EQ v11e(0xd4ee1d90), v35
    0x3b5d4: v3b5d4(0x4b9d4) = CONST 
    0x3b5f4: JUMPI v3b5d4(0x4b9d4), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x4c3d4]
    =================================
    0x129: v129(0xdc39d06d) = CONST 
    0x12e: v12e = EQ v129(0xdc39d06d), v35
    0x3bfd4: v3bfd4(0x4c3d4) = CONST 
    0x3bff4: JUMPI v3bfd4(0x4c3d4), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x4cdd4]
    =================================
    0x134: v134(0xdd62ed3e) = CONST 
    0x139: v139 = EQ v134(0xdd62ed3e), v35
    0x3c9d4: v3c9d4(0x4cdd4) = CONST 
    0x3c9f4: JUMPI v3c9d4(0x4cdd4), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x3ddd4, 0x4d7d4]
    =================================
    0x13f: v13f(0xf2fde38b) = CONST 
    0x144: v144 = EQ v13f(0xf2fde38b), v35
    0x3d3d4: v3d3d4(0x4d7d4) = CONST 
    0x3d3f4: JUMPI v3d3d4(0x4d7d4), v144

    Begin block 0x3ddd4
    prev=[0x0, 0x13e], succ=[]
    =================================
    0x3ddf4: v3ddf4(0x149) = CONST 
    0x3de14: CALLPRIVATE v3ddf4(0x149)

    Begin block 0x4d7d4
    prev=[0x13e], succ=[]
    =================================
    0x4d7f4: v4d7f4(0xb2b) = CONST 
    0x4d814: CALLPRIVATE v4d7f4(0xb2b)

    Begin block 0x4cdd4
    prev=[0x133], succ=[]
    =================================
    0x4cdf4: v4cdf4(0xab4) = CONST 
    0x4ce14: CALLPRIVATE v4cdf4(0xab4)

    Begin block 0x4c3d4
    prev=[0x128], succ=[]
    =================================
    0x4c3f4: v4c3f4(0xa4f) = CONST 
    0x4c414: CALLPRIVATE v4c3f4(0xa4f)

    Begin block 0x4b9d4
    prev=[0x11d], succ=[]
    =================================
    0x4b9f4: v4b9f4(0x9f8) = CONST 
    0x4ba14: CALLPRIVATE v4b9f4(0x9f8)

    Begin block 0x4afd4
    prev=[0x112], succ=[]
    =================================
    0x4aff4: v4aff4(0x9cd) = CONST 
    0x4b014: CALLPRIVATE v4aff4(0x9cd)

    Begin block 0x4a5d4
    prev=[0x107], succ=[]
    =================================
    0x4a5f4: v4a5f4(0x922) = CONST 
    0x4a614: CALLPRIVATE v4a5f4(0x922)

    Begin block 0x49bd4
    prev=[0xfc], succ=[]
    =================================
    0x49bf4: v49bf4(0x8bd) = CONST 
    0x49c14: CALLPRIVATE v49bf4(0x8bd)

    Begin block 0x491d4
    prev=[0xf1], succ=[]
    =================================
    0x491f4: v491f4(0x82d) = CONST 
    0x49214: CALLPRIVATE v491f4(0x82d)

    Begin block 0x487d4
    prev=[0xe6], succ=[]
    =================================
    0x487f4: v487f4(0x7d6) = CONST 
    0x48814: CALLPRIVATE v487f4(0x7d6)

    Begin block 0x47dd4
    prev=[0xdb], succ=[]
    =================================
    0x47df4: v47df4(0x7ab) = CONST 
    0x47e14: CALLPRIVATE v47df4(0x7ab)

    Begin block 0x473d4
    prev=[0xd0], succ=[]
    =================================
    0x473f4: v473f4(0x794) = CONST 
    0x47414: CALLPRIVATE v473f4(0x794)

    Begin block 0x469d4
    prev=[0xc5], succ=[]
    =================================
    0x469f4: v469f4(0x73d) = CONST 
    0x46a14: CALLPRIVATE v469f4(0x73d)

    Begin block 0x45fd4
    prev=[0xba], succ=[]
    =================================
    0x45ff4: v45ff4(0x710) = CONST 
    0x46014: CALLPRIVATE v45ff4(0x710)

    Begin block 0x455d4
    prev=[0xaf], succ=[]
    =================================
    0x455f4: v455f4(0x6e5) = CONST 
    0x45614: CALLPRIVATE v455f4(0x6e5)

    Begin block 0x44bd4
    prev=[0xa4], succ=[]
    =================================
    0x44bf4: v44bf4(0x6b8) = CONST 
    0x44c14: CALLPRIVATE v44bf4(0x6b8)

    Begin block 0x441d4
    prev=[0x99], succ=[]
    =================================
    0x441f4: v441f4(0x6a1) = CONST 
    0x44214: CALLPRIVATE v441f4(0x6a1)

    Begin block 0x437d4
    prev=[0x8e], succ=[]
    =================================
    0x437f4: v437f4(0x670) = CONST 
    0x43814: CALLPRIVATE v437f4(0x670)

    Begin block 0x42dd4
    prev=[0x83], succ=[]
    =================================
    0x42df4: v42df4(0x643) = CONST 
    0x42e14: CALLPRIVATE v42df4(0x643)

    Begin block 0x423d4
    prev=[0x78], succ=[]
    =================================
    0x423f4: v423f4(0x5be) = CONST 
    0x42414: CALLPRIVATE v423f4(0x5be)

    Begin block 0x419d4
    prev=[0x6d], succ=[]
    =================================
    0x419f4: v419f4(0x593) = CONST 
    0x41a14: CALLPRIVATE v419f4(0x593)

    Begin block 0x40fd4
    prev=[0x62], succ=[]
    =================================
    0x40ff4: v40ff4(0x52e) = CONST 
    0x41014: CALLPRIVATE v40ff4(0x52e)

    Begin block 0x405d4
    prev=[0x57], succ=[]
    =================================
    0x405f4: v405f4(0x4ff) = CONST 
    0x40614: CALLPRIVATE v405f4(0x4ff)

    Begin block 0x3fbd4
    prev=[0x4c], succ=[]
    =================================
    0x3fbf4: v3fbf4(0x46f) = CONST 
    0x3fc14: CALLPRIVATE v3fbf4(0x46f)

    Begin block 0x3f1d4
    prev=[0x41], succ=[]
    =================================
    0x3f1f4: v3f1f4(0x438) = CONST 
    0x3f214: CALLPRIVATE v3f1f4(0x438)

    Begin block 0x3e7d4
    prev=[0xd], succ=[]
    =================================
    0x3e7f4: v3e7f4(0x421) = CONST 
    0x3e814: CALLPRIVATE v3e7f4(0x421)

}

function 0x11a6(v11a6arg0, v11a6arg1) private {
    Begin block 0x11a6
    prev=[], succ=[0x11fd, 0x1201]
    =================================
    0x11a7: v11a7(0x0) = CONST 
    0x11ab: v11ab = SLOAD v11a7(0x0)
    0x11ad: v11ad(0x100) = CONST 
    0x11b0: v11b0(0x1) = EXP v11ad(0x100), v11a7(0x0)
    0x11b2: v11b2 = DIV v11ab, v11b0(0x1)
    0x11b3: v11b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c8: v11c8 = AND v11b3(0xffffffffffffffffffffffffffffffffffffffff), v11b2
    0x11c9: v11c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11de: v11de = AND v11c9(0xffffffffffffffffffffffffffffffffffffffff), v11c8
    0x11df: v11df = CALLER 
    0x11e0: v11e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f5: v11f5 = AND v11e0(0xffffffffffffffffffffffffffffffffffffffff), v11df
    0x11f6: v11f6 = EQ v11f5, v11de
    0x11f7: v11f7 = ISZERO v11f6
    0x11f8: v11f8 = ISZERO v11f7
    0x11f9: v11f9(0x1201) = CONST 
    0x11fc: JUMPI v11f9(0x1201), v11f8

    Begin block 0x11fd
    prev=[0x11a6], succ=[]
    =================================
    0x11fd: v11fd(0x0) = CONST 
    0x1200: REVERT v11fd(0x0), v11fd(0x0)

    Begin block 0x1201
    prev=[0x11a6], succ=[0x120c, 0x1210]
    =================================
    0x1202: v1202(0x0) = CONST 
    0x1205: v1205 = GT v11a6arg0, v1202(0x0)
    0x1206: v1206 = ISZERO v1205
    0x1207: v1207 = ISZERO v1206
    0x1208: v1208(0x1210) = CONST 
    0x120b: JUMPI v1208(0x1210), v1207

    Begin block 0x120c
    prev=[0x1201], succ=[]
    =================================
    0x120c: v120c(0x0) = CONST 
    0x120f: REVERT v120c(0x0), v120c(0x0)

    Begin block 0x1210
    prev=[0x1201], succ=[0x1232, 0x1236]
    =================================
    0x1211: v1211 = ADDRESS 
    0x1212: v1212(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1227: v1227 = AND v1212(0xffffffffffffffffffffffffffffffffffffffff), v1211
    0x1228: v1228 = BALANCE v1227
    0x122a: v122a = GT v11a6arg0, v1228
    0x122b: v122b = ISZERO v122a
    0x122c: v122c = ISZERO v122b
    0x122d: v122d = ISZERO v122c
    0x122e: v122e(0x1236) = CONST 
    0x1231: JUMPI v122e(0x1236), v122d

    Begin block 0x1232
    prev=[0x1210], succ=[]
    =================================
    0x1232: v1232(0x0) = CONST 
    0x1235: REVERT v1232(0x0), v1232(0x0)

    Begin block 0x1236
    prev=[0x1210], succ=[0x1294, 0x129d]
    =================================
    0x1237: v1237(0x0) = CONST 
    0x123b: v123b = SLOAD v1237(0x0)
    0x123d: v123d(0x100) = CONST 
    0x1240: v1240(0x1) = EXP v123d(0x100), v1237(0x0)
    0x1242: v1242 = DIV v123b, v1240(0x1)
    0x1243: v1243(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1258: v1258 = AND v1243(0xffffffffffffffffffffffffffffffffffffffff), v1242
    0x1259: v1259(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126e: v126e = AND v1259(0xffffffffffffffffffffffffffffffffffffffff), v1258
    0x126f: v126f(0x8fc) = CONST 
    0x1275: v1275 = ISZERO v11a6arg0
    0x1276: v1276 = MUL v1275, v126f(0x8fc)
    0x1278: v1278(0x40) = CONST 
    0x127a: v127a = MLOAD v1278(0x40)
    0x127b: v127b(0x0) = CONST 
    0x127d: v127d(0x40) = CONST 
    0x127f: v127f = MLOAD v127d(0x40)
    0x1282: v1282 = SUB v127a, v127f
    0x1287: v1287 = CALL v1276, v126e, v11a6arg0, v127f, v1282, v127f, v127b(0x0)
    0x128d: v128d = ISZERO v1287
    0x128f: v128f = ISZERO v128d
    0x1290: v1290(0x129d) = CONST 
    0x1293: JUMPI v1290(0x129d), v128f

    Begin block 0x1294
    prev=[0x1236], succ=[]
    =================================
    0x1294: v1294 = RETURNDATASIZE 
    0x1295: v1295(0x0) = CONST 
    0x1298: RETURNDATACOPY v1295(0x0), v1295(0x0), v1294
    0x1299: v1299 = RETURNDATASIZE 
    0x129a: v129a(0x0) = CONST 
    0x129c: REVERT v129a(0x0), v1299

    Begin block 0x129d
    prev=[0x1236], succ=[]
    =================================
    0x12a0: RETURNPRIVATE v11a6arg1

}

function fallback()() public {
    Begin block 0x149
    prev=[], succ=[0x165, 0x169]
    =================================
    0x14a: v14a(0x0) = CONST 
    0x14d: v14d(0x0) = CONST 
    0x14f: v14f(0x6) = CONST 
    0x151: v151(0x0) = CONST 
    0x154: v154 = SLOAD v14f(0x6)
    0x156: v156(0x100) = CONST 
    0x159: v159(0x1) = EXP v156(0x100), v151(0x0)
    0x15b: v15b = DIV v154, v159(0x1)
    0x15c: v15c(0xff) = CONST 
    0x15e: v15e = AND v15c(0xff), v15b
    0x15f: v15f = ISZERO v15e
    0x160: v160 = ISZERO v15f
    0x161: v161(0x169) = CONST 
    0x164: JUMPI v161(0x169), v160

    Begin block 0x165
    prev=[0x149], succ=[]
    =================================
    0x165: v165(0x0) = CONST 
    0x168: REVERT v165(0x0), v165(0x0)

    Begin block 0x169
    prev=[0x149], succ=[0x181]
    =================================
    0x16a: v16a = CALLVALUE 
    0x16d: v16d(0x181) = CONST 
    0x170: v170(0x7) = CONST 
    0x172: v172 = SLOAD v170(0x7)
    0x174: v174(0xb6e) = CONST 
    0x17a: v17a(0xffffffff) = CONST 
    0x17f: v17f(0xb6e) = AND v17a(0xffffffff), v174(0xb6e)
    0x180: v180_0 = CALLPRIVATE v17f(0xb6e), v172, v16a, v16d(0x181)

    Begin block 0x181
    prev=[0x169], succ=[0x190, 0x197]
    =================================
    0x184: v184(0x0) = CONST 
    0x186: v186(0x9) = CONST 
    0x188: v188 = SLOAD v186(0x9)
    0x189: v189 = GT v188, v184(0x0)
    0x18b: v18b = ISZERO v189
    0x18c: v18c(0x197) = CONST 
    0x18f: JUMPI v18c(0x197), v18b

    Begin block 0x190
    prev=[0x181], succ=[0x197]
    =================================
    0x191: v191(0x8) = CONST 
    0x193: v193 = SLOAD v191(0x8)
    0x195: v195 = LT v16a, v193
    0x196: v196 = ISZERO v195
    0x3db2: v3db2(0x197) = CONST 
    0x3dd2: JUMP v3db2(0x197)

    Begin block 0x197
    prev=[0x181, 0x190], succ=[0x19d, 0x22a]
    =================================
    0x197_0x0: v197_0 = PHI v189, v196
    0x198: v198 = ISZERO v197_0
    0x199: v199(0x22a) = CONST 
    0x19c: JUMPI v199(0x22a), v198

    Begin block 0x19d
    prev=[0x197], succ=[0xbac]
    =================================
    0x19d: v19d(0x1c4) = CONST 
    0x1a0: v1a0(0x9) = CONST 
    0x1a2: v1a2 = SLOAD v1a0(0x9)
    0x1a3: v1a3(0x1b6) = CONST 
    0x1a6: v1a6(0x64) = CONST 
    0x1a9: v1a9(0xbac) = CONST 
    0x1af: v1af(0xffffffff) = CONST 
    0x1b4: v1b4(0xbac) = AND v1af(0xffffffff), v1a9(0xbac)
    0x1b5: JUMP v1b4(0xbac)

    Begin block 0xbac
    prev=[0x19d], succ=[0xbba, 0xbbe]
    =================================
    0xbad: vbad(0x0) = CONST 
    0xbb0: vbb0(0x0) = CONST 
    0xbb3: vbb3 = GT v1a6(0x64), vbb0(0x0)
    0xbb4: vbb4 = ISZERO vbb3
    0xbb5: vbb5 = ISZERO vbb4
    0xbb6: vbb6(0xbbe) = CONST 
    0xbb9: JUMPI vbb6(0xbbe), vbb5

    Begin block 0xbba
    prev=[0xbac], succ=[]
    =================================
    0xbba: vbba(0x0) = CONST 
    0xbbd: REVERT vbba(0x0), vbba(0x0)

    Begin block 0xbbe
    prev=[0xbac], succ=[0xbc8, 0xbc9]
    =================================
    0xbc2: vbc2 = ISZERO v1a6(0x64)
    0xbc3: vbc3 = ISZERO vbc2
    0xbc4: vbc4(0xbc9) = CONST 
    0xbc7: JUMPI vbc4(0xbc9), vbc3

    Begin block 0xbc8
    prev=[0xbbe], succ=[]
    =================================
    0xbc8: THROW 

    Begin block 0xbc9
    prev=[0xbbe], succ=[0x1b6]
    =================================
    0xbca: vbca = DIV v180_0, v1a6(0x64)
    0xbd5: JUMP v1a3(0x1b6)

    Begin block 0x1b6
    prev=[0xbc9], succ=[0x1c4]
    =================================
    0x1b7: v1b7(0xb6e) = CONST 
    0x1bd: v1bd(0xffffffff) = CONST 
    0x1c2: v1c2(0xb6e) = AND v1bd(0xffffffff), v1b7(0xb6e)
    0x1c3: v1c3_0 = CALLPRIVATE v1c2(0xb6e), v1a2, vbca, v19d(0x1c4)

    Begin block 0x1c4
    prev=[0x1b6], succ=[0x227]
    =================================
    0x1c7: v1c7 = CALLER 
    0x1c8: v1c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd: v1dd = AND v1c8(0xffffffffffffffffffffffffffffffffffffffff), v1c7
    0x1de: v1de(0x98dcaeced95369821fc42e6b1e87d724bad86c549e4d6f1b69cc88eeb1154387) = CONST 
    0x200: v200(0x40) = CONST 
    0x202: v202 = MLOAD v200(0x40)
    0x206: MSTORE v202, v1c3_0
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v202
    0x20d: v20d(0x40) = CONST 
    0x20f: v20f = MLOAD v20d(0x40)
    0x212: v212 = SUB v209, v20f
    0x214: LOG2 v20f, v212, v1de(0x98dcaeced95369821fc42e6b1e87d724bad86c549e4d6f1b69cc88eeb1154387), v1dd
    0x215: v215(0x227) = CONST 
    0x21a: v21a(0xbd6) = CONST 
    0x220: v220(0xffffffff) = CONST 
    0x225: v225(0xbd6) = AND v220(0xffffffff), v21a(0xbd6)
    0x226: v226_0 = CALLPRIVATE v225(0xbd6), v1c3_0, v180_0, v215(0x227)

    Begin block 0x227
    prev=[0x1c4], succ=[0x22a]
    =================================
    0x47b2: v47b2(0x22a) = CONST 
    0x47d2: JUMP v47b2(0x22a)

    Begin block 0x22a
    prev=[0x197, 0x227], succ=[0x29d]
    =================================
    0x22a_0x1: v22a_1 = PHI v226_0, v180_0
    0x22b: v22b(0x29d) = CONST 
    0x22f: v22f(0xa) = CONST 
    0x231: v231(0x0) = CONST 
    0x234: v234(0x0) = CONST 
    0x237: v237 = SLOAD v231(0x0)
    0x239: v239(0x100) = CONST 
    0x23c: v23c(0x1) = EXP v239(0x100), v234(0x0)
    0x23e: v23e = DIV v237, v23c(0x1)
    0x23f: v23f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x254: v254 = AND v23f(0xffffffffffffffffffffffffffffffffffffffff), v23e
    0x255: v255(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a: v26a = AND v255(0xffffffffffffffffffffffffffffffffffffffff), v254
    0x26b: v26b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x280: v280 = AND v26b(0xffffffffffffffffffffffffffffffffffffffff), v26a
    0x282: MSTORE v231(0x0), v280
    0x283: v283(0x20) = CONST 
    0x285: v285(0x20) = ADD v283(0x20), v231(0x0)
    0x288: MSTORE v285(0x20), v22f(0xa)
    0x289: v289(0x20) = CONST 
    0x28b: v28b(0x40) = ADD v289(0x20), v285(0x20)
    0x28c: v28c(0x0) = CONST 
    0x28e: v28e = SHA3 v28c(0x0), v28b(0x40)
    0x28f: v28f = SLOAD v28e
    0x290: v290(0xbf7) = CONST 
    0x296: v296(0xffffffff) = CONST 
    0x29b: v29b(0xbf7) = AND v296(0xffffffff), v290(0xbf7)
    0x29c: v29c_0 = CALLPRIVATE v29b(0xbf7), v22a_1, v28f, v22b(0x29d)

    Begin block 0x29d
    prev=[0x22a], succ=[0x353]
    =================================
    0x29d_0x2: v29d_2 = PHI v226_0, v180_0
    0x29e: v29e(0xa) = CONST 
    0x2a0: v2a0(0x0) = CONST 
    0x2a3: v2a3(0x0) = CONST 
    0x2a6: v2a6 = SLOAD v2a0(0x0)
    0x2a8: v2a8(0x100) = CONST 
    0x2ab: v2ab(0x1) = EXP v2a8(0x100), v2a3(0x0)
    0x2ad: v2ad = DIV v2a6, v2ab(0x1)
    0x2ae: v2ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c3: v2c3 = AND v2ae(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0x2c4: v2c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d9: v2d9 = AND v2c4(0xffffffffffffffffffffffffffffffffffffffff), v2c3
    0x2da: v2da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef: v2ef = AND v2da(0xffffffffffffffffffffffffffffffffffffffff), v2d9
    0x2f1: MSTORE v2a0(0x0), v2ef
    0x2f2: v2f2(0x20) = CONST 
    0x2f4: v2f4(0x20) = ADD v2f2(0x20), v2a0(0x0)
    0x2f7: MSTORE v2f4(0x20), v29e(0xa)
    0x2f8: v2f8(0x20) = CONST 
    0x2fa: v2fa(0x40) = ADD v2f8(0x20), v2f4(0x20)
    0x2fb: v2fb(0x0) = CONST 
    0x2fd: v2fd = SHA3 v2fb(0x0), v2fa(0x40)
    0x300: SSTORE v2fd, v29c_0
    0x302: v302(0x353) = CONST 
    0x306: v306(0xa) = CONST 
    0x308: v308(0x0) = CONST 
    0x30a: v30a = CALLER 
    0x30b: v30b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x320: v320 = AND v30b(0xffffffffffffffffffffffffffffffffffffffff), v30a
    0x321: v321(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x336: v336 = AND v321(0xffffffffffffffffffffffffffffffffffffffff), v320
    0x338: MSTORE v308(0x0), v336
    0x339: v339(0x20) = CONST 
    0x33b: v33b(0x20) = ADD v339(0x20), v308(0x0)
    0x33e: MSTORE v33b(0x20), v306(0xa)
    0x33f: v33f(0x20) = CONST 
    0x341: v341(0x40) = ADD v33f(0x20), v33b(0x20)
    0x342: v342(0x0) = CONST 
    0x344: v344 = SHA3 v342(0x0), v341(0x40)
    0x345: v345 = SLOAD v344
    0x346: v346(0xbd6) = CONST 
    0x34c: v34c(0xffffffff) = CONST 
    0x351: v351(0xbd6) = AND v34c(0xffffffff), v346(0xbd6)
    0x352: v352_0 = CALLPRIVATE v351(0xbd6), v29d_2, v345, v302(0x353)

    Begin block 0x353
    prev=[0x29d], succ=[]
    =================================
    0x353_0x2: v353_2 = PHI v226_0, v180_0
    0x354: v354(0xa) = CONST 
    0x356: v356(0x0) = CONST 
    0x358: v358 = CALLER 
    0x359: v359(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36e: v36e = AND v359(0xffffffffffffffffffffffffffffffffffffffff), v358
    0x36f: v36f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x384: v384 = AND v36f(0xffffffffffffffffffffffffffffffffffffffff), v36e
    0x386: MSTORE v356(0x0), v384
    0x387: v387(0x20) = CONST 
    0x389: v389(0x20) = ADD v387(0x20), v356(0x0)
    0x38c: MSTORE v389(0x20), v354(0xa)
    0x38d: v38d(0x20) = CONST 
    0x38f: v38f(0x40) = ADD v38d(0x20), v389(0x20)
    0x390: v390(0x0) = CONST 
    0x392: v392 = SHA3 v390(0x0), v38f(0x40)
    0x395: SSTORE v392, v352_0
    0x397: v397 = CALLER 
    0x398: v398(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ad: v3ad = AND v398(0xffffffffffffffffffffffffffffffffffffffff), v397
    0x3ae: v3ae(0x0) = CONST 
    0x3b2: v3b2 = SLOAD v3ae(0x0)
    0x3b4: v3b4(0x100) = CONST 
    0x3b7: v3b7(0x1) = EXP v3b4(0x100), v3ae(0x0)
    0x3b9: v3b9 = DIV v3b2, v3b7(0x1)
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cf: v3cf = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b9
    0x3d0: v3d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e5: v3e5 = AND v3d0(0xffffffffffffffffffffffffffffffffffffffff), v3cf
    0x3e6: v3e6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x408: v408(0x40) = CONST 
    0x40a: v40a = MLOAD v408(0x40)
    0x40e: MSTORE v40a, v353_2
    0x40f: v40f(0x20) = CONST 
    0x411: v411 = ADD v40f(0x20), v40a
    0x415: v415(0x40) = CONST 
    0x417: v417 = MLOAD v415(0x40)
    0x41a: v41a = SUB v411, v417
    0x41c: LOG3 v417, v41a, v3e6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v3e5, v3ad
    0x420: STOP 

}

function 0x1769(v1769arg0) private {
    Begin block 0x1769
    prev=[], succ=[0x17b9, 0x16c38]
    =================================
    0x176a: v176a(0x2) = CONST 
    0x176d: v176d = SLOAD v176a(0x2)
    0x176e: v176e(0x1) = CONST 
    0x1771: v1771(0x1) = CONST 
    0x1773: v1773 = AND v1771(0x1), v176d
    0x1774: v1774 = ISZERO v1773
    0x1775: v1775(0x100) = CONST 
    0x1778: v1778 = MUL v1775(0x100), v1774
    0x1779: v1779 = SUB v1778, v176e(0x1)
    0x177a: v177a = AND v1779, v176d
    0x177b: v177b(0x2) = CONST 
    0x177e: v177e = DIV v177a, v177b(0x2)
    0x1780: v1780(0x1f) = CONST 
    0x1782: v1782 = ADD v1780(0x1f), v177e
    0x1783: v1783(0x20) = CONST 
    0x1787: v1787 = DIV v1782, v1783(0x20)
    0x1788: v1788 = MUL v1787, v1783(0x20)
    0x1789: v1789(0x20) = CONST 
    0x178b: v178b = ADD v1789(0x20), v1788
    0x178c: v178c(0x40) = CONST 
    0x178e: v178e = MLOAD v178c(0x40)
    0x1791: v1791 = ADD v178e, v178b
    0x1792: v1792(0x40) = CONST 
    0x1794: MSTORE v1792(0x40), v1791
    0x179b: MSTORE v178e, v177e
    0x179c: v179c(0x20) = CONST 
    0x179e: v179e = ADD v179c(0x20), v178e
    0x17a1: v17a1 = SLOAD v176a(0x2)
    0x17a2: v17a2(0x1) = CONST 
    0x17a5: v17a5(0x1) = CONST 
    0x17a7: v17a7 = AND v17a5(0x1), v17a1
    0x17a8: v17a8 = ISZERO v17a7
    0x17a9: v17a9(0x100) = CONST 
    0x17ac: v17ac = MUL v17a9(0x100), v17a8
    0x17ad: v17ad = SUB v17ac, v17a2(0x1)
    0x17ae: v17ae = AND v17ad, v17a1
    0x17af: v17af(0x2) = CONST 
    0x17b2: v17b2 = DIV v17ae, v17af(0x2)
    0x17b4: v17b4 = ISZERO v17b2
    0x17b5: v17b5(0x16c38) = CONST 
    0x17b8: JUMPI v17b5(0x16c38), v17b4

    Begin block 0x17b9
    prev=[0x1769], succ=[0x17c1, 0x17d4]
    =================================
    0x17ba: v17ba(0x1f) = CONST 
    0x17bc: v17bc = LT v17ba(0x1f), v17b2
    0x17bd: v17bd(0x17d4) = CONST 
    0x17c0: JUMPI v17bd(0x17d4), v17bc

    Begin block 0x17c1
    prev=[0x17b9], succ=[0x16c5f]
    =================================
    0x17c1: v17c1(0x100) = CONST 
    0x17c6: v17c6 = SLOAD v176a(0x2)
    0x17c7: v17c7 = DIV v17c6, v17c1(0x100)
    0x17c8: v17c8 = MUL v17c7, v17c1(0x100)
    0x17ca: MSTORE v179e, v17c8
    0x17cc: v17cc(0x20) = CONST 
    0x17ce: v17ce = ADD v17cc(0x20), v179e
    0x17d0: v17d0(0x16c5f) = CONST 
    0x17d3: JUMP v17d0(0x16c5f)

    Begin block 0x16c5f
    prev=[0x17c1], succ=[]
    =================================
    0x16c66: RETURNPRIVATE v1769arg0, v178e, v1769arg0

    Begin block 0x17d4
    prev=[0x17b9], succ=[0x17e2]
    =================================
    0x17d6: v17d6 = ADD v179e, v17b2
    0x17d9: v17d9(0x0) = CONST 
    0x17db: MSTORE v17d9(0x0), v176a(0x2)
    0x17dc: v17dc(0x20) = CONST 
    0x17de: v17de(0x0) = CONST 
    0x17e0: v17e0 = SHA3 v17de(0x0), v17dc(0x20)
    0x97b2: v97b2(0x17e2) = CONST 
    0x97d2: JUMP v97b2(0x17e2)

    Begin block 0x17e2
    prev=[0x17d4, 0x17e2], succ=[0x17e2, 0x17f6]
    =================================
    0x17e2_0x0: v17e2_0 = PHI v179e, v17ee
    0x17e2_0x1: v17e2_1 = PHI v17e0, v17ea
    0x17e4: v17e4 = SLOAD v17e2_1
    0x17e6: MSTORE v17e2_0, v17e4
    0x17e8: v17e8(0x1) = CONST 
    0x17ea: v17ea = ADD v17e8(0x1), v17e2_1
    0x17ec: v17ec(0x20) = CONST 
    0x17ee: v17ee = ADD v17ec(0x20), v17e2_0
    0x17f1: v17f1 = GT v17d6, v17ee
    0x17f2: v17f2(0x17e2) = CONST 
    0x17f5: JUMPI v17f2(0x17e2), v17f1

    Begin block 0x17f6
    prev=[0x17e2], succ=[0x16c86]
    =================================
    0x17f8: v17f8 = SUB v17ee, v17d6
    0x17f9: v17f9(0x1f) = CONST 
    0x17fb: v17fb = AND v17f9(0x1f), v17f8
    0x17fd: v17fd = ADD v17d6, v17fb
    0xa1b2: va1b2(0x16c86) = CONST 
    0xa1d2: JUMP va1b2(0x16c86)

    Begin block 0x16c86
    prev=[0x17f6], succ=[]
    =================================
    0x16c8d: RETURNPRIVATE v1769arg0, v178e, v1769arg0

    Begin block 0x16c38
    prev=[0x1769], succ=[]
    =================================
    0x16c3f: RETURNPRIVATE v1769arg0, v178e, v1769arg0

}

function disableCrowdsale()() public {
    Begin block 0x421
    prev=[], succ=[0x429, 0x42d]
    =================================
    0x422: v422 = CALLVALUE 
    0x424: v424 = ISZERO v422
    0x425: v425(0x42d) = CONST 
    0x428: JUMPI v425(0x42d), v424

    Begin block 0x429
    prev=[0x421], succ=[]
    =================================
    0x429: v429(0x0) = CONST 
    0x42c: REVERT v429(0x0), v429(0x0)

    Begin block 0x42d
    prev=[0x421], succ=[0xc18]
    =================================
    0x42f: v42f(0x436) = CONST 
    0x432: v432(0xc18) = CONST 
    0x435: JUMP v432(0xc18)

    Begin block 0xc18
    prev=[0x42d], succ=[0xc6f, 0xc73]
    =================================
    0xc19: vc19(0x0) = CONST 
    0xc1d: vc1d = SLOAD vc19(0x0)
    0xc1f: vc1f(0x100) = CONST 
    0xc22: vc22(0x1) = EXP vc1f(0x100), vc19(0x0)
    0xc24: vc24 = DIV vc1d, vc22(0x1)
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3a: vc3a = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vc24
    0xc3b: vc3b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc50: vc50 = AND vc3b(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0xc51: vc51 = CALLER 
    0xc52: vc52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc67: vc67 = AND vc52(0xffffffffffffffffffffffffffffffffffffffff), vc51
    0xc68: vc68 = EQ vc67, vc50
    0xc69: vc69 = ISZERO vc68
    0xc6a: vc6a = ISZERO vc69
    0xc6b: vc6b(0xc73) = CONST 
    0xc6e: JUMPI vc6b(0xc73), vc6a

    Begin block 0xc6f
    prev=[0xc18], succ=[]
    =================================
    0xc6f: vc6f(0x0) = CONST 
    0xc72: REVERT vc6f(0x0), vc6f(0x0)

    Begin block 0xc73
    prev=[0xc18], succ=[0x436]
    =================================
    0xc74: vc74(0x0) = CONST 
    0xc76: vc76(0x6) = CONST 
    0xc78: vc78(0x0) = CONST 
    0xc7a: vc7a(0x100) = CONST 
    0xc7d: vc7d(0x1) = EXP vc7a(0x100), vc78(0x0)
    0xc7f: vc7f = SLOAD vc76(0x6)
    0xc81: vc81(0xff) = CONST 
    0xc83: vc83(0xff) = MUL vc81(0xff), vc7d(0x1)
    0xc84: vc84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc83(0xff)
    0xc85: vc85 = AND vc84(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc7f
    0xc88: vc88(0x1) = ISZERO vc74(0x0)
    0xc89: vc89(0x0) = ISZERO vc88(0x1)
    0xc8a: vc8a(0x0) = MUL vc89(0x0), vc7d(0x1)
    0xc8b: vc8b = OR vc8a(0x0), vc85
    0xc8d: SSTORE vc76(0x6), vc8b
    0xc8f: JUMP v42f(0x436)

    Begin block 0x436
    prev=[0xc73], succ=[]
    =================================
    0x437: STOP 

}

function setBonus(uint256,uint256)() public {
    Begin block 0x438
    prev=[], succ=[0x440, 0x444]
    =================================
    0x439: v439 = CALLVALUE 
    0x43b: v43b = ISZERO v439
    0x43c: v43c(0x444) = CONST 
    0x43f: JUMPI v43c(0x444), v43b

    Begin block 0x440
    prev=[0x438], succ=[]
    =================================
    0x440: v440(0x0) = CONST 
    0x443: REVERT v440(0x0), v440(0x0)

    Begin block 0x444
    prev=[0x438], succ=[0xc90]
    =================================
    0x446: v446(0x46d) = CONST 
    0x449: v449(0x4) = CONST 
    0x44c: v44c = CALLDATASIZE 
    0x44d: v44d = SUB v44c, v449(0x4)
    0x44f: v44f = ADD v449(0x4), v44d
    0x453: v453 = CALLDATALOAD v449(0x4)
    0x455: v455(0x20) = CONST 
    0x457: v457(0x24) = ADD v455(0x20), v449(0x4)
    0x45d: v45d = CALLDATALOAD v457(0x24)
    0x45f: v45f(0x20) = CONST 
    0x461: v461(0x44) = ADD v45f(0x20), v457(0x24)
    0x469: v469(0xc90) = CONST 
    0x46c: JUMP v469(0xc90)

    Begin block 0xc90
    prev=[0x444], succ=[0xce7, 0xceb]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc95: vc95 = SLOAD vc91(0x0)
    0xc97: vc97(0x100) = CONST 
    0xc9a: vc9a(0x1) = EXP vc97(0x100), vc91(0x0)
    0xc9c: vc9c = DIV vc95, vc9a(0x1)
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb2: vcb2 = AND vc9d(0xffffffffffffffffffffffffffffffffffffffff), vc9c
    0xcb3: vcb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc8: vcc8 = AND vcb3(0xffffffffffffffffffffffffffffffffffffffff), vcb2
    0xcc9: vcc9 = CALLER 
    0xcca: vcca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdf: vcdf = AND vcca(0xffffffffffffffffffffffffffffffffffffffff), vcc9
    0xce0: vce0 = EQ vcdf, vcc8
    0xce1: vce1 = ISZERO vce0
    0xce2: vce2 = ISZERO vce1
    0xce3: vce3(0xceb) = CONST 
    0xce6: JUMPI vce3(0xceb), vce2

    Begin block 0xce7
    prev=[0xc90], succ=[]
    =================================
    0xce7: vce7(0x0) = CONST 
    0xcea: REVERT vce7(0x0), vce7(0x0)

    Begin block 0xceb
    prev=[0xc90], succ=[0x46d]
    =================================
    0xced: vced(0x8) = CONST 
    0xcf1: SSTORE vced(0x8), v45d
    0xcf4: vcf4(0x9) = CONST 
    0xcf8: SSTORE vcf4(0x9), v453
    0xcfc: JUMP v446(0x46d)

    Begin block 0x46d
    prev=[0xceb], succ=[]
    =================================
    0x46e: STOP 

}

function name()() public {
    Begin block 0x46f
    prev=[], succ=[0x477, 0x47b]
    =================================
    0x470: v470 = CALLVALUE 
    0x472: v472 = ISZERO v470
    0x473: v473(0x47b) = CONST 
    0x476: JUMPI v473(0x47b), v472

    Begin block 0x477
    prev=[0x46f], succ=[]
    =================================
    0x477: v477(0x0) = CONST 
    0x47a: REVERT v477(0x0), v477(0x0)

    Begin block 0x47b
    prev=[0x46f], succ=[0x484]
    =================================
    0x47d: v47d(0x484) = CONST 
    0x480: v480(0xcfd) = CONST 
    0x483: v483_0, v483_1 = CALLPRIVATE v480(0xcfd), v47d(0x484)

    Begin block 0x484
    prev=[0x47b], succ=[0x4a9]
    =================================
    0x485: v485(0x40) = CONST 
    0x487: v487 = MLOAD v485(0x40)
    0x48a: v48a(0x20) = CONST 
    0x48c: v48c = ADD v48a(0x20), v487
    0x48f: v48f = SUB v48c, v487
    0x491: MSTORE v487, v48f
    0x495: v495 = MLOAD v483_0
    0x497: MSTORE v48c, v495
    0x498: v498(0x20) = CONST 
    0x49a: v49a = ADD v498(0x20), v48c
    0x49e: v49e = MLOAD v483_0
    0x4a0: v4a0(0x20) = CONST 
    0x4a2: v4a2 = ADD v4a0(0x20), v483_0
    0x4a7: v4a7(0x0) = CONST 
    0x51b2: v51b2(0x4a9) = CONST 
    0x51d2: JUMP v51b2(0x4a9)

    Begin block 0x4a9
    prev=[0x484, 0x4b2], succ=[0x4b2, 0x4c4]
    =================================
    0x4a9_0x0: v4a9_0 = PHI v4a7(0x0), v4bd
    0x4ac: v4ac = LT v4a9_0, v49e
    0x4ad: v4ad = ISZERO v4ac
    0x4ae: v4ae(0x4c4) = CONST 
    0x4b1: JUMPI v4ae(0x4c4), v4ad

    Begin block 0x4b2
    prev=[0x4a9], succ=[0x4a9]
    =================================
    0x4b2_0x0: v4b2_0 = PHI v4a7(0x0), v4bd
    0x4b4: v4b4 = ADD v4a2, v4b2_0
    0x4b5: v4b5 = MLOAD v4b4
    0x4b8: v4b8 = ADD v49a, v4b2_0
    0x4b9: MSTORE v4b8, v4b5
    0x4ba: v4ba(0x20) = CONST 
    0x4bd: v4bd = ADD v4b2_0, v4ba(0x20)
    0x4c0: v4c0(0x4a9) = CONST 
    0x4c3: JUMP v4c0(0x4a9)

    Begin block 0x4c4
    prev=[0x4a9], succ=[0x4d8, 0x4f1]
    =================================
    0x4cd: v4cd = ADD v49e, v49a
    0x4cf: v4cf(0x1f) = CONST 
    0x4d1: v4d1 = AND v4cf(0x1f), v49e
    0x4d3: v4d3 = ISZERO v4d1
    0x4d4: v4d4(0x4f1) = CONST 
    0x4d7: JUMPI v4d4(0x4f1), v4d3

    Begin block 0x4d8
    prev=[0x4c4], succ=[0x4f1]
    =================================
    0x4da: v4da = SUB v4cd, v4d1
    0x4dc: v4dc = MLOAD v4da
    0x4dd: v4dd(0x1) = CONST 
    0x4e0: v4e0(0x20) = CONST 
    0x4e2: v4e2 = SUB v4e0(0x20), v4d1
    0x4e3: v4e3(0x100) = CONST 
    0x4e6: v4e6 = EXP v4e3(0x100), v4e2
    0x4e7: v4e7 = SUB v4e6, v4dd(0x1)
    0x4e8: v4e8 = NOT v4e7
    0x4e9: v4e9 = AND v4e8, v4dc
    0x4eb: MSTORE v4da, v4e9
    0x4ec: v4ec(0x20) = CONST 
    0x4ee: v4ee = ADD v4ec(0x20), v4da
    0x5bb2: v5bb2(0x4f1) = CONST 
    0x5bd2: JUMP v5bb2(0x4f1)

    Begin block 0x4f1
    prev=[0x4c4, 0x4d8], succ=[]
    =================================
    0x4f1_0x1: v4f1_1 = PHI v4cd, v4ee
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc = SUB v4f1_1, v4f9
    0x4fe: RETURN v4f9, v4fc

}

function crowdsaleEnabled()() public {
    Begin block 0x4ff
    prev=[], succ=[0x507, 0x50b]
    =================================
    0x500: v500 = CALLVALUE 
    0x502: v502 = ISZERO v500
    0x503: v503(0x50b) = CONST 
    0x506: JUMPI v503(0x50b), v502

    Begin block 0x507
    prev=[0x4ff], succ=[]
    =================================
    0x507: v507(0x0) = CONST 
    0x50a: REVERT v507(0x0), v507(0x0)

    Begin block 0x50b
    prev=[0x4ff], succ=[0xd9b]
    =================================
    0x50d: v50d(0x514) = CONST 
    0x510: v510(0xd9b) = CONST 
    0x513: JUMP v510(0xd9b)

    Begin block 0xd9b
    prev=[0x50b], succ=[0x514]
    =================================
    0xd9c: vd9c(0x6) = CONST 
    0xd9e: vd9e(0x0) = CONST 
    0xda1: vda1 = SLOAD vd9c(0x6)
    0xda3: vda3(0x100) = CONST 
    0xda6: vda6(0x1) = EXP vda3(0x100), vd9e(0x0)
    0xda8: vda8 = DIV vda1, vda6(0x1)
    0xda9: vda9(0xff) = CONST 
    0xdab: vdab = AND vda9(0xff), vda8
    0xdad: JUMP v50d(0x514)

    Begin block 0x514
    prev=[0xd9b], succ=[]
    =================================
    0x515: v515(0x40) = CONST 
    0x517: v517 = MLOAD v515(0x40)
    0x51a: v51a = ISZERO vdab
    0x51b: v51b = ISZERO v51a
    0x51c: v51c = ISZERO v51b
    0x51d: v51d = ISZERO v51c
    0x51f: MSTORE v517, v51d
    0x520: v520(0x20) = CONST 
    0x522: v522 = ADD v520(0x20), v517
    0x526: v526(0x40) = CONST 
    0x528: v528 = MLOAD v526(0x40)
    0x52b: v52b = SUB v522, v528
    0x52d: RETURN v528, v52b

}

function approve(address,uint256)() public {
    Begin block 0x52e
    prev=[], succ=[0x536, 0x53a]
    =================================
    0x52f: v52f = CALLVALUE 
    0x531: v531 = ISZERO v52f
    0x532: v532(0x53a) = CONST 
    0x535: JUMPI v532(0x53a), v531

    Begin block 0x536
    prev=[0x52e], succ=[]
    =================================
    0x536: v536(0x0) = CONST 
    0x539: REVERT v536(0x0), v536(0x0)

    Begin block 0x53a
    prev=[0x52e], succ=[0xdae]
    =================================
    0x53c: v53c(0x579) = CONST 
    0x53f: v53f(0x4) = CONST 
    0x542: v542 = CALLDATASIZE 
    0x543: v543 = SUB v542, v53f(0x4)
    0x545: v545 = ADD v53f(0x4), v543
    0x549: v549 = CALLDATALOAD v53f(0x4)
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55f: v55f = AND v54a(0xffffffffffffffffffffffffffffffffffffffff), v549
    0x561: v561(0x20) = CONST 
    0x563: v563(0x24) = ADD v561(0x20), v53f(0x4)
    0x569: v569 = CALLDATALOAD v563(0x24)
    0x56b: v56b(0x20) = CONST 
    0x56d: v56d(0x44) = ADD v56b(0x20), v563(0x24)
    0x575: v575(0xdae) = CONST 
    0x578: JUMP v575(0xdae)

    Begin block 0xdae
    prev=[0x53a], succ=[0x579]
    =================================
    0xdaf: vdaf(0x0) = CONST 
    0xdb2: vdb2(0xb) = CONST 
    0xdb4: vdb4(0x0) = CONST 
    0xdb6: vdb6 = CALLER 
    0xdb7: vdb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdcc: vdcc = AND vdb7(0xffffffffffffffffffffffffffffffffffffffff), vdb6
    0xdcd: vdcd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde2: vde2 = AND vdcd(0xffffffffffffffffffffffffffffffffffffffff), vdcc
    0xde4: MSTORE vdb4(0x0), vde2
    0xde5: vde5(0x20) = CONST 
    0xde7: vde7(0x20) = ADD vde5(0x20), vdb4(0x0)
    0xdea: MSTORE vde7(0x20), vdb2(0xb)
    0xdeb: vdeb(0x20) = CONST 
    0xded: vded(0x40) = ADD vdeb(0x20), vde7(0x20)
    0xdee: vdee(0x0) = CONST 
    0xdf0: vdf0 = SHA3 vdee(0x0), vded(0x40)
    0xdf1: vdf1(0x0) = CONST 
    0xdf4: vdf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe09: ve09 = AND vdf4(0xffffffffffffffffffffffffffffffffffffffff), v55f
    0xe0a: ve0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe1f: ve1f = AND ve0a(0xffffffffffffffffffffffffffffffffffffffff), ve09
    0xe21: MSTORE vdf1(0x0), ve1f
    0xe22: ve22(0x20) = CONST 
    0xe24: ve24(0x20) = ADD ve22(0x20), vdf1(0x0)
    0xe27: MSTORE ve24(0x20), vdf0
    0xe28: ve28(0x20) = CONST 
    0xe2a: ve2a(0x40) = ADD ve28(0x20), ve24(0x20)
    0xe2b: ve2b(0x0) = CONST 
    0xe2d: ve2d = SHA3 ve2b(0x0), ve2a(0x40)
    0xe30: SSTORE ve2d, v569
    0xe33: ve33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe48: ve48 = AND ve33(0xffffffffffffffffffffffffffffffffffffffff), v55f
    0xe49: ve49 = CALLER 
    0xe4a: ve4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5f: ve5f = AND ve4a(0xffffffffffffffffffffffffffffffffffffffff), ve49
    0xe60: ve60(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xe82: ve82(0x40) = CONST 
    0xe84: ve84 = MLOAD ve82(0x40)
    0xe88: MSTORE ve84, v569
    0xe89: ve89(0x20) = CONST 
    0xe8b: ve8b = ADD ve89(0x20), ve84
    0xe8f: ve8f(0x40) = CONST 
    0xe91: ve91 = MLOAD ve8f(0x40)
    0xe94: ve94 = SUB ve8b, ve91
    0xe96: LOG3 ve91, ve94, ve60(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), ve5f, ve48
    0xe97: ve97(0x1) = CONST 
    0xe9f: JUMP v53c(0x579)

    Begin block 0x579
    prev=[0xdae], succ=[]
    =================================
    0x57a: v57a(0x40) = CONST 
    0x57c: v57c = MLOAD v57a(0x40)
    0x57f: v57f = ISZERO ve97(0x1)
    0x580: v580 = ISZERO v57f
    0x581: v581 = ISZERO v580
    0x582: v582 = ISZERO v581
    0x584: MSTORE v57c, v582
    0x585: v585(0x20) = CONST 
    0x587: v587 = ADD v585(0x20), v57c
    0x58b: v58b(0x40) = CONST 
    0x58d: v58d = MLOAD v58b(0x40)
    0x590: v590 = SUB v587, v58d
    0x592: RETURN v58d, v590

}

function totalSupply()() public {
    Begin block 0x593
    prev=[], succ=[0x59b, 0x59f]
    =================================
    0x594: v594 = CALLVALUE 
    0x596: v596 = ISZERO v594
    0x597: v597(0x59f) = CONST 
    0x59a: JUMPI v597(0x59f), v596

    Begin block 0x59b
    prev=[0x593], succ=[]
    =================================
    0x59b: v59b(0x0) = CONST 
    0x59e: REVERT v59b(0x0), v59b(0x0)

    Begin block 0x59f
    prev=[0x593], succ=[0x5a8]
    =================================
    0x5a1: v5a1(0x5a8) = CONST 
    0x5a4: v5a4(0xea0) = CONST 
    0x5a7: v5a7_0 = CALLPRIVATE v5a4(0xea0), v5a1(0x5a8)

    Begin block 0x5a8
    prev=[0x59f], succ=[]
    =================================
    0x5a9: v5a9(0x40) = CONST 
    0x5ab: v5ab = MLOAD v5a9(0x40)
    0x5af: MSTORE v5ab, v5a7_0
    0x5b0: v5b0(0x20) = CONST 
    0x5b2: v5b2 = ADD v5b0(0x20), v5ab
    0x5b6: v5b6(0x40) = CONST 
    0x5b8: v5b8 = MLOAD v5b6(0x40)
    0x5bb: v5bb = SUB v5b2, v5b8
    0x5bd: RETURN v5b8, v5bb

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x5be
    prev=[], succ=[0x5c6, 0x5ca]
    =================================
    0x5bf: v5bf = CALLVALUE 
    0x5c1: v5c1 = ISZERO v5bf
    0x5c2: v5c2(0x5ca) = CONST 
    0x5c5: JUMPI v5c2(0x5ca), v5c1

    Begin block 0x5c6
    prev=[0x5be], succ=[]
    =================================
    0x5c6: v5c6(0x0) = CONST 
    0x5c9: REVERT v5c6(0x0), v5c6(0x0)

    Begin block 0x5ca
    prev=[0x5be], succ=[0xefb]
    =================================
    0x5cc: v5cc(0x629) = CONST 
    0x5cf: v5cf(0x4) = CONST 
    0x5d2: v5d2 = CALLDATASIZE 
    0x5d3: v5d3 = SUB v5d2, v5cf(0x4)
    0x5d5: v5d5 = ADD v5cf(0x4), v5d3
    0x5d9: v5d9 = CALLDATALOAD v5cf(0x4)
    0x5da: v5da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ef: v5ef = AND v5da(0xffffffffffffffffffffffffffffffffffffffff), v5d9
    0x5f1: v5f1(0x20) = CONST 
    0x5f3: v5f3(0x24) = ADD v5f1(0x20), v5cf(0x4)
    0x5f9: v5f9 = CALLDATALOAD v5f3(0x24)
    0x5fa: v5fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x60f: v60f = AND v5fa(0xffffffffffffffffffffffffffffffffffffffff), v5f9
    0x611: v611(0x20) = CONST 
    0x613: v613(0x44) = ADD v611(0x20), v5f3(0x24)
    0x619: v619 = CALLDATALOAD v613(0x44)
    0x61b: v61b(0x20) = CONST 
    0x61d: v61d(0x64) = ADD v61b(0x20), v613(0x44)
    0x625: v625(0xefb) = CONST 
    0x628: JUMP v625(0xefb)

    Begin block 0xefb
    prev=[0x5ca], succ=[0xf4f]
    =================================
    0xefc: vefc(0x0) = CONST 
    0xefe: vefe(0xf4f) = CONST 
    0xf02: vf02(0xa) = CONST 
    0xf04: vf04(0x0) = CONST 
    0xf07: vf07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1c: vf1c = AND vf07(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0xf1d: vf1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf32: vf32 = AND vf1d(0xffffffffffffffffffffffffffffffffffffffff), vf1c
    0xf34: MSTORE vf04(0x0), vf32
    0xf35: vf35(0x20) = CONST 
    0xf37: vf37(0x20) = ADD vf35(0x20), vf04(0x0)
    0xf3a: MSTORE vf37(0x20), vf02(0xa)
    0xf3b: vf3b(0x20) = CONST 
    0xf3d: vf3d(0x40) = ADD vf3b(0x20), vf37(0x20)
    0xf3e: vf3e(0x0) = CONST 
    0xf40: vf40 = SHA3 vf3e(0x0), vf3d(0x40)
    0xf41: vf41 = SLOAD vf40
    0xf42: vf42(0xbf7) = CONST 
    0xf48: vf48(0xffffffff) = CONST 
    0xf4d: vf4d(0xbf7) = AND vf48(0xffffffff), vf42(0xbf7)
    0xf4e: vf4e_0 = CALLPRIVATE vf4d(0xbf7), v619, vf41, vefe(0xf4f)

    Begin block 0xf4f
    prev=[0xefb], succ=[0x1021]
    =================================
    0xf50: vf50(0xa) = CONST 
    0xf52: vf52(0x0) = CONST 
    0xf55: vf55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6a: vf6a = AND vf55(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0xf6b: vf6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf80: vf80 = AND vf6b(0xffffffffffffffffffffffffffffffffffffffff), vf6a
    0xf82: MSTORE vf52(0x0), vf80
    0xf83: vf83(0x20) = CONST 
    0xf85: vf85(0x20) = ADD vf83(0x20), vf52(0x0)
    0xf88: MSTORE vf85(0x20), vf50(0xa)
    0xf89: vf89(0x20) = CONST 
    0xf8b: vf8b(0x40) = ADD vf89(0x20), vf85(0x20)
    0xf8c: vf8c(0x0) = CONST 
    0xf8e: vf8e = SHA3 vf8c(0x0), vf8b(0x40)
    0xf91: SSTORE vf8e, vf4e_0
    0xf93: vf93(0x1021) = CONST 
    0xf97: vf97(0xb) = CONST 
    0xf99: vf99(0x0) = CONST 
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb1: vfb1 = AND vf9c(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc7: vfc7 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), vfb1
    0xfc9: MSTORE vf99(0x0), vfc7
    0xfca: vfca(0x20) = CONST 
    0xfcc: vfcc(0x20) = ADD vfca(0x20), vf99(0x0)
    0xfcf: MSTORE vfcc(0x20), vf97(0xb)
    0xfd0: vfd0(0x20) = CONST 
    0xfd2: vfd2(0x40) = ADD vfd0(0x20), vfcc(0x20)
    0xfd3: vfd3(0x0) = CONST 
    0xfd5: vfd5 = SHA3 vfd3(0x0), vfd2(0x40)
    0xfd6: vfd6(0x0) = CONST 
    0xfd8: vfd8 = CALLER 
    0xfd9: vfd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfee: vfee = AND vfd9(0xffffffffffffffffffffffffffffffffffffffff), vfd8
    0xfef: vfef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1004: v1004 = AND vfef(0xffffffffffffffffffffffffffffffffffffffff), vfee
    0x1006: MSTORE vfd6(0x0), v1004
    0x1007: v1007(0x20) = CONST 
    0x1009: v1009(0x20) = ADD v1007(0x20), vfd6(0x0)
    0x100c: MSTORE v1009(0x20), vfd5
    0x100d: v100d(0x20) = CONST 
    0x100f: v100f(0x40) = ADD v100d(0x20), v1009(0x20)
    0x1010: v1010(0x0) = CONST 
    0x1012: v1012 = SHA3 v1010(0x0), v100f(0x40)
    0x1013: v1013 = SLOAD v1012
    0x1014: v1014(0xbf7) = CONST 
    0x101a: v101a(0xffffffff) = CONST 
    0x101f: v101f(0xbf7) = AND v101a(0xffffffff), v1014(0xbf7)
    0x1020: v1020_0 = CALLPRIVATE v101f(0xbf7), v619, v1013, vf93(0x1021)

    Begin block 0x1021
    prev=[0xf4f], succ=[0x10f3]
    =================================
    0x1022: v1022(0xb) = CONST 
    0x1024: v1024(0x0) = CONST 
    0x1027: v1027(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103c: v103c = AND v1027(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x103d: v103d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1052: v1052 = AND v103d(0xffffffffffffffffffffffffffffffffffffffff), v103c
    0x1054: MSTORE v1024(0x0), v1052
    0x1055: v1055(0x20) = CONST 
    0x1057: v1057(0x20) = ADD v1055(0x20), v1024(0x0)
    0x105a: MSTORE v1057(0x20), v1022(0xb)
    0x105b: v105b(0x20) = CONST 
    0x105d: v105d(0x40) = ADD v105b(0x20), v1057(0x20)
    0x105e: v105e(0x0) = CONST 
    0x1060: v1060 = SHA3 v105e(0x0), v105d(0x40)
    0x1061: v1061(0x0) = CONST 
    0x1063: v1063 = CALLER 
    0x1064: v1064(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1079: v1079 = AND v1064(0xffffffffffffffffffffffffffffffffffffffff), v1063
    0x107a: v107a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108f: v108f = AND v107a(0xffffffffffffffffffffffffffffffffffffffff), v1079
    0x1091: MSTORE v1061(0x0), v108f
    0x1092: v1092(0x20) = CONST 
    0x1094: v1094(0x20) = ADD v1092(0x20), v1061(0x0)
    0x1097: MSTORE v1094(0x20), v1060
    0x1098: v1098(0x20) = CONST 
    0x109a: v109a(0x40) = ADD v1098(0x20), v1094(0x20)
    0x109b: v109b(0x0) = CONST 
    0x109d: v109d = SHA3 v109b(0x0), v109a(0x40)
    0x10a0: SSTORE v109d, v1020_0
    0x10a2: v10a2(0x10f3) = CONST 
    0x10a6: v10a6(0xa) = CONST 
    0x10a8: v10a8(0x0) = CONST 
    0x10ab: v10ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c0: v10c0 = AND v10ab(0xffffffffffffffffffffffffffffffffffffffff), v60f
    0x10c1: v10c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d6: v10d6 = AND v10c1(0xffffffffffffffffffffffffffffffffffffffff), v10c0
    0x10d8: MSTORE v10a8(0x0), v10d6
    0x10d9: v10d9(0x20) = CONST 
    0x10db: v10db(0x20) = ADD v10d9(0x20), v10a8(0x0)
    0x10de: MSTORE v10db(0x20), v10a6(0xa)
    0x10df: v10df(0x20) = CONST 
    0x10e1: v10e1(0x40) = ADD v10df(0x20), v10db(0x20)
    0x10e2: v10e2(0x0) = CONST 
    0x10e4: v10e4 = SHA3 v10e2(0x0), v10e1(0x40)
    0x10e5: v10e5 = SLOAD v10e4
    0x10e6: v10e6(0xbd6) = CONST 
    0x10ec: v10ec(0xffffffff) = CONST 
    0x10f1: v10f1(0xbd6) = AND v10ec(0xffffffff), v10e6(0xbd6)
    0x10f2: v10f2_0 = CALLPRIVATE v10f1(0xbd6), v619, v10e5, v10a2(0x10f3)

    Begin block 0x10f3
    prev=[0x1021], succ=[0x629]
    =================================
    0x10f4: v10f4(0xa) = CONST 
    0x10f6: v10f6(0x0) = CONST 
    0x10f9: v10f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x110e: v110e = AND v10f9(0xffffffffffffffffffffffffffffffffffffffff), v60f
    0x110f: v110f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1124: v1124 = AND v110f(0xffffffffffffffffffffffffffffffffffffffff), v110e
    0x1126: MSTORE v10f6(0x0), v1124
    0x1127: v1127(0x20) = CONST 
    0x1129: v1129(0x20) = ADD v1127(0x20), v10f6(0x0)
    0x112c: MSTORE v1129(0x20), v10f4(0xa)
    0x112d: v112d(0x20) = CONST 
    0x112f: v112f(0x40) = ADD v112d(0x20), v1129(0x20)
    0x1130: v1130(0x0) = CONST 
    0x1132: v1132 = SHA3 v1130(0x0), v112f(0x40)
    0x1135: SSTORE v1132, v10f2_0
    0x1138: v1138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114d: v114d = AND v1138(0xffffffffffffffffffffffffffffffffffffffff), v60f
    0x114f: v114f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1164: v1164 = AND v114f(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x1165: v1165(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1187: v1187(0x40) = CONST 
    0x1189: v1189 = MLOAD v1187(0x40)
    0x118d: MSTORE v1189, v619
    0x118e: v118e(0x20) = CONST 
    0x1190: v1190 = ADD v118e(0x20), v1189
    0x1194: v1194(0x40) = CONST 
    0x1196: v1196 = MLOAD v1194(0x40)
    0x1199: v1199 = SUB v1190, v1196
    0x119b: LOG3 v1196, v1199, v1165(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1164, v114d
    0x119c: v119c(0x1) = CONST 
    0x11a5: JUMP v5cc(0x629)

    Begin block 0x629
    prev=[0x10f3], succ=[]
    =================================
    0x62a: v62a(0x40) = CONST 
    0x62c: v62c = MLOAD v62a(0x40)
    0x62f: v62f = ISZERO v119c(0x1)
    0x630: v630 = ISZERO v62f
    0x631: v631 = ISZERO v630
    0x632: v632 = ISZERO v631
    0x634: MSTORE v62c, v632
    0x635: v635(0x20) = CONST 
    0x637: v637 = ADD v635(0x20), v62c
    0x63b: v63b(0x40) = CONST 
    0x63d: v63d = MLOAD v63b(0x40)
    0x640: v640 = SUB v637, v63d
    0x642: RETURN v63d, v640

}

function withdraw(uint256)() public {
    Begin block 0x643
    prev=[], succ=[0x64b, 0x64f]
    =================================
    0x644: v644 = CALLVALUE 
    0x646: v646 = ISZERO v644
    0x647: v647(0x64f) = CONST 
    0x64a: JUMPI v647(0x64f), v646

    Begin block 0x64b
    prev=[0x643], succ=[]
    =================================
    0x64b: v64b(0x0) = CONST 
    0x64e: REVERT v64b(0x0), v64b(0x0)

    Begin block 0x64f
    prev=[0x643], succ=[0x66e]
    =================================
    0x651: v651(0x66e) = CONST 
    0x654: v654(0x4) = CONST 
    0x657: v657 = CALLDATASIZE 
    0x658: v658 = SUB v657, v654(0x4)
    0x65a: v65a = ADD v654(0x4), v658
    0x65e: v65e = CALLDATALOAD v654(0x4)
    0x660: v660(0x20) = CONST 
    0x662: v662(0x24) = ADD v660(0x20), v654(0x4)
    0x66a: v66a(0x11a6) = CONST 
    0x66d: CALLPRIVATE v66a(0x11a6), v65e, v651(0x66e)

    Begin block 0x66e
    prev=[0x64f], succ=[]
    =================================
    0x66f: STOP 

}

function decimals()() public {
    Begin block 0x670
    prev=[], succ=[0x678, 0x67c]
    =================================
    0x671: v671 = CALLVALUE 
    0x673: v673 = ISZERO v671
    0x674: v674(0x67c) = CONST 
    0x677: JUMPI v674(0x67c), v673

    Begin block 0x678
    prev=[0x670], succ=[]
    =================================
    0x678: v678(0x0) = CONST 
    0x67b: REVERT v678(0x0), v678(0x0)

    Begin block 0x67c
    prev=[0x670], succ=[0x12a1]
    =================================
    0x67e: v67e(0x685) = CONST 
    0x681: v681(0x12a1) = CONST 
    0x684: JUMP v681(0x12a1)

    Begin block 0x12a1
    prev=[0x67c], succ=[0x685]
    =================================
    0x12a2: v12a2(0x4) = CONST 
    0x12a4: v12a4(0x0) = CONST 
    0x12a7: v12a7 = SLOAD v12a2(0x4)
    0x12a9: v12a9(0x100) = CONST 
    0x12ac: v12ac(0x1) = EXP v12a9(0x100), v12a4(0x0)
    0x12ae: v12ae = DIV v12a7, v12ac(0x1)
    0x12af: v12af(0xff) = CONST 
    0x12b1: v12b1 = AND v12af(0xff), v12ae
    0x12b3: JUMP v67e(0x685)

    Begin block 0x685
    prev=[0x12a1], succ=[]
    =================================
    0x686: v686(0x40) = CONST 
    0x688: v688 = MLOAD v686(0x40)
    0x68b: v68b(0xff) = CONST 
    0x68d: v68d = AND v68b(0xff), v12b1
    0x68e: v68e(0xff) = CONST 
    0x690: v690 = AND v68e(0xff), v68d
    0x692: MSTORE v688, v690
    0x693: v693(0x20) = CONST 
    0x695: v695 = ADD v693(0x20), v688
    0x699: v699(0x40) = CONST 
    0x69b: v69b = MLOAD v699(0x40)
    0x69e: v69e = SUB v695, v69b
    0x6a0: RETURN v69b, v69e

}

function enableCrowdsale()() public {
    Begin block 0x6a1
    prev=[], succ=[0x6a9, 0x6ad]
    =================================
    0x6a2: v6a2 = CALLVALUE 
    0x6a4: v6a4 = ISZERO v6a2
    0x6a5: v6a5(0x6ad) = CONST 
    0x6a8: JUMPI v6a5(0x6ad), v6a4

    Begin block 0x6a9
    prev=[0x6a1], succ=[]
    =================================
    0x6a9: v6a9(0x0) = CONST 
    0x6ac: REVERT v6a9(0x0), v6a9(0x0)

    Begin block 0x6ad
    prev=[0x6a1], succ=[0x12b4]
    =================================
    0x6af: v6af(0x6b6) = CONST 
    0x6b2: v6b2(0x12b4) = CONST 
    0x6b5: JUMP v6b2(0x12b4)

    Begin block 0x12b4
    prev=[0x6ad], succ=[0x130b, 0x130f]
    =================================
    0x12b5: v12b5(0x0) = CONST 
    0x12b9: v12b9 = SLOAD v12b5(0x0)
    0x12bb: v12bb(0x100) = CONST 
    0x12be: v12be(0x1) = EXP v12bb(0x100), v12b5(0x0)
    0x12c0: v12c0 = DIV v12b9, v12be(0x1)
    0x12c1: v12c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d6: v12d6 = AND v12c1(0xffffffffffffffffffffffffffffffffffffffff), v12c0
    0x12d7: v12d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ec: v12ec = AND v12d7(0xffffffffffffffffffffffffffffffffffffffff), v12d6
    0x12ed: v12ed = CALLER 
    0x12ee: v12ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1303: v1303 = AND v12ee(0xffffffffffffffffffffffffffffffffffffffff), v12ed
    0x1304: v1304 = EQ v1303, v12ec
    0x1305: v1305 = ISZERO v1304
    0x1306: v1306 = ISZERO v1305
    0x1307: v1307(0x130f) = CONST 
    0x130a: JUMPI v1307(0x130f), v1306

    Begin block 0x130b
    prev=[0x12b4], succ=[]
    =================================
    0x130b: v130b(0x0) = CONST 
    0x130e: REVERT v130b(0x0), v130b(0x0)

    Begin block 0x130f
    prev=[0x12b4], succ=[0x6b6]
    =================================
    0x1310: v1310(0x1) = CONST 
    0x1312: v1312(0x6) = CONST 
    0x1314: v1314(0x0) = CONST 
    0x1316: v1316(0x100) = CONST 
    0x1319: v1319(0x1) = EXP v1316(0x100), v1314(0x0)
    0x131b: v131b = SLOAD v1312(0x6)
    0x131d: v131d(0xff) = CONST 
    0x131f: v131f(0xff) = MUL v131d(0xff), v1319(0x1)
    0x1320: v1320(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v131f(0xff)
    0x1321: v1321 = AND v1320(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v131b
    0x1324: v1324(0x0) = ISZERO v1310(0x1)
    0x1325: v1325(0x1) = ISZERO v1324(0x0)
    0x1326: v1326(0x1) = MUL v1325(0x1), v1319(0x1)
    0x1327: v1327 = OR v1326(0x1), v1321
    0x1329: SSTORE v1312(0x6), v1327
    0x132b: JUMP v6af(0x6b6)

    Begin block 0x6b6
    prev=[0x130f], succ=[]
    =================================
    0x6b7: STOP 

}

function burn(uint256)() public {
    Begin block 0x6b8
    prev=[], succ=[0x6c0, 0x6c4]
    =================================
    0x6b9: v6b9 = CALLVALUE 
    0x6bb: v6bb = ISZERO v6b9
    0x6bc: v6bc(0x6c4) = CONST 
    0x6bf: JUMPI v6bc(0x6c4), v6bb

    Begin block 0x6c0
    prev=[0x6b8], succ=[]
    =================================
    0x6c0: v6c0(0x0) = CONST 
    0x6c3: REVERT v6c0(0x0), v6c0(0x0)

    Begin block 0x6c4
    prev=[0x6b8], succ=[0x132c]
    =================================
    0x6c6: v6c6(0x6e3) = CONST 
    0x6c9: v6c9(0x4) = CONST 
    0x6cc: v6cc = CALLDATASIZE 
    0x6cd: v6cd = SUB v6cc, v6c9(0x4)
    0x6cf: v6cf = ADD v6c9(0x4), v6cd
    0x6d3: v6d3 = CALLDATALOAD v6c9(0x4)
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: v6d7(0x24) = ADD v6d5(0x20), v6c9(0x4)
    0x6df: v6df(0x132c) = CONST 
    0x6e2: JUMP v6df(0x132c)

    Begin block 0x132c
    prev=[0x6c4], succ=[0x1385, 0x1389]
    =================================
    0x132d: v132d(0x0) = CONST 
    0x1330: v1330(0x0) = CONST 
    0x1333: v1333 = SLOAD v132d(0x0)
    0x1335: v1335(0x100) = CONST 
    0x1338: v1338(0x1) = EXP v1335(0x100), v1330(0x0)
    0x133a: v133a = DIV v1333, v1338(0x1)
    0x133b: v133b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1350: v1350 = AND v133b(0xffffffffffffffffffffffffffffffffffffffff), v133a
    0x1351: v1351(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1366: v1366 = AND v1351(0xffffffffffffffffffffffffffffffffffffffff), v1350
    0x1367: v1367 = CALLER 
    0x1368: v1368(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137d: v137d = AND v1368(0xffffffffffffffffffffffffffffffffffffffff), v1367
    0x137e: v137e = EQ v137d, v1366
    0x137f: v137f = ISZERO v137e
    0x1380: v1380 = ISZERO v137f
    0x1381: v1381(0x1389) = CONST 
    0x1384: JUMPI v1381(0x1389), v1380

    Begin block 0x1385
    prev=[0x132c], succ=[]
    =================================
    0x1385: v1385(0x0) = CONST 
    0x1388: REVERT v1385(0x0), v1385(0x0)

    Begin block 0x1389
    prev=[0x132c], succ=[0x1394, 0x1398]
    =================================
    0x138a: v138a(0x0) = CONST 
    0x138d: v138d = GT v6d3, v138a(0x0)
    0x138e: v138e = ISZERO v138d
    0x138f: v138f = ISZERO v138e
    0x1390: v1390(0x1398) = CONST 
    0x1393: JUMPI v1390(0x1398), v138f

    Begin block 0x1394
    prev=[0x1389], succ=[]
    =================================
    0x1394: v1394(0x0) = CONST 
    0x1397: REVERT v1394(0x0), v1394(0x0)

    Begin block 0x1398
    prev=[0x1389], succ=[0x13e2, 0x13e6]
    =================================
    0x1399: v1399(0xa) = CONST 
    0x139b: v139b(0x0) = CONST 
    0x139d: v139d = CALLER 
    0x139e: v139e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b3: v13b3 = AND v139e(0xffffffffffffffffffffffffffffffffffffffff), v139d
    0x13b4: v13b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c9: v13c9 = AND v13b4(0xffffffffffffffffffffffffffffffffffffffff), v13b3
    0x13cb: MSTORE v139b(0x0), v13c9
    0x13cc: v13cc(0x20) = CONST 
    0x13ce: v13ce(0x20) = ADD v13cc(0x20), v139b(0x0)
    0x13d1: MSTORE v13ce(0x20), v1399(0xa)
    0x13d2: v13d2(0x20) = CONST 
    0x13d4: v13d4(0x40) = ADD v13d2(0x20), v13ce(0x20)
    0x13d5: v13d5(0x0) = CONST 
    0x13d7: v13d7 = SHA3 v13d5(0x0), v13d4(0x40)
    0x13d8: v13d8 = SLOAD v13d7
    0x13da: v13da = GT v6d3, v13d8
    0x13db: v13db = ISZERO v13da
    0x13dc: v13dc = ISZERO v13db
    0x13dd: v13dd = ISZERO v13dc
    0x13de: v13de(0x13e6) = CONST 
    0x13e1: JUMPI v13de(0x13e6), v13dd

    Begin block 0x13e2
    prev=[0x1398], succ=[]
    =================================
    0x13e2: v13e2(0x0) = CONST 
    0x13e5: REVERT v13e2(0x0), v13e2(0x0)

    Begin block 0x13e6
    prev=[0x1398], succ=[0x143b]
    =================================
    0x13e7: v13e7 = CALLER 
    0x13ea: v13ea(0x143b) = CONST 
    0x13ee: v13ee(0xa) = CONST 
    0x13f0: v13f0(0x0) = CONST 
    0x13f3: v13f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1408: v1408 = AND v13f3(0xffffffffffffffffffffffffffffffffffffffff), v13e7
    0x1409: v1409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141e: v141e = AND v1409(0xffffffffffffffffffffffffffffffffffffffff), v1408
    0x1420: MSTORE v13f0(0x0), v141e
    0x1421: v1421(0x20) = CONST 
    0x1423: v1423(0x20) = ADD v1421(0x20), v13f0(0x0)
    0x1426: MSTORE v1423(0x20), v13ee(0xa)
    0x1427: v1427(0x20) = CONST 
    0x1429: v1429(0x40) = ADD v1427(0x20), v1423(0x20)
    0x142a: v142a(0x0) = CONST 
    0x142c: v142c = SHA3 v142a(0x0), v1429(0x40)
    0x142d: v142d = SLOAD v142c
    0x142e: v142e(0xbf7) = CONST 
    0x1434: v1434(0xffffffff) = CONST 
    0x1439: v1439(0xbf7) = AND v1434(0xffffffff), v142e(0xbf7)
    0x143a: v143a_0 = CALLPRIVATE v1439(0xbf7), v6d3, v142d, v13ea(0x143b)

    Begin block 0x143b
    prev=[0x13e6], succ=[0x1493]
    =================================
    0x143c: v143c(0xa) = CONST 
    0x143e: v143e(0x0) = CONST 
    0x1441: v1441(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1456: v1456 = AND v1441(0xffffffffffffffffffffffffffffffffffffffff), v13e7
    0x1457: v1457(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146c: v146c = AND v1457(0xffffffffffffffffffffffffffffffffffffffff), v1456
    0x146e: MSTORE v143e(0x0), v146c
    0x146f: v146f(0x20) = CONST 
    0x1471: v1471(0x20) = ADD v146f(0x20), v143e(0x0)
    0x1474: MSTORE v1471(0x20), v143c(0xa)
    0x1475: v1475(0x20) = CONST 
    0x1477: v1477(0x40) = ADD v1475(0x20), v1471(0x20)
    0x1478: v1478(0x0) = CONST 
    0x147a: v147a = SHA3 v1478(0x0), v1477(0x40)
    0x147d: SSTORE v147a, v143a_0
    0x147f: v147f(0x1493) = CONST 
    0x1483: v1483(0x5) = CONST 
    0x1485: v1485 = SLOAD v1483(0x5)
    0x1486: v1486(0xbf7) = CONST 
    0x148c: v148c(0xffffffff) = CONST 
    0x1491: v1491(0xbf7) = AND v148c(0xffffffff), v1486(0xbf7)
    0x1492: v1492_0 = CALLPRIVATE v1491(0xbf7), v6d3, v1485, v147f(0x1493)

    Begin block 0x1493
    prev=[0x143b], succ=[0x6e3]
    =================================
    0x1494: v1494(0x5) = CONST 
    0x1498: SSTORE v1494(0x5), v1492_0
    0x149b: v149b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b0: v14b0 = AND v149b(0xffffffffffffffffffffffffffffffffffffffff), v13e7
    0x14b1: v14b1(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x14d3: v14d3(0x40) = CONST 
    0x14d5: v14d5 = MLOAD v14d3(0x40)
    0x14d9: MSTORE v14d5, v6d3
    0x14da: v14da(0x20) = CONST 
    0x14dc: v14dc = ADD v14da(0x20), v14d5
    0x14e0: v14e0(0x40) = CONST 
    0x14e2: v14e2 = MLOAD v14e0(0x40)
    0x14e5: v14e5 = SUB v14dc, v14e2
    0x14e7: LOG2 v14e2, v14e5, v14b1(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v14b0
    0x14ea: JUMP v6c6(0x6e3)

    Begin block 0x6e3
    prev=[0x1493], succ=[]
    =================================
    0x6e4: STOP 

}

function bonusPct()() public {
    Begin block 0x6e5
    prev=[], succ=[0x6ed, 0x6f1]
    =================================
    0x6e6: v6e6 = CALLVALUE 
    0x6e8: v6e8 = ISZERO v6e6
    0x6e9: v6e9(0x6f1) = CONST 
    0x6ec: JUMPI v6e9(0x6f1), v6e8

    Begin block 0x6ed
    prev=[0x6e5], succ=[]
    =================================
    0x6ed: v6ed(0x0) = CONST 
    0x6f0: REVERT v6ed(0x0), v6ed(0x0)

    Begin block 0x6f1
    prev=[0x6e5], succ=[0x14eb]
    =================================
    0x6f3: v6f3(0x6fa) = CONST 
    0x6f6: v6f6(0x14eb) = CONST 
    0x6f9: JUMP v6f6(0x14eb)

    Begin block 0x14eb
    prev=[0x6f1], succ=[0x6fa]
    =================================
    0x14ec: v14ec(0x9) = CONST 
    0x14ee: v14ee = SLOAD v14ec(0x9)
    0x14f0: JUMP v6f3(0x6fa)

    Begin block 0x6fa
    prev=[0x14eb], succ=[]
    =================================
    0x6fb: v6fb(0x40) = CONST 
    0x6fd: v6fd = MLOAD v6fb(0x40)
    0x701: MSTORE v6fd, v14ee
    0x702: v702(0x20) = CONST 
    0x704: v704 = ADD v702(0x20), v6fd
    0x708: v708(0x40) = CONST 
    0x70a: v70a = MLOAD v708(0x40)
    0x70d: v70d = SUB v704, v70a
    0x70f: RETURN v70a, v70d

}

function setTokenPrice(uint256)() public {
    Begin block 0x710
    prev=[], succ=[0x718, 0x71c]
    =================================
    0x711: v711 = CALLVALUE 
    0x713: v713 = ISZERO v711
    0x714: v714(0x71c) = CONST 
    0x717: JUMPI v714(0x71c), v713

    Begin block 0x718
    prev=[0x710], succ=[]
    =================================
    0x718: v718(0x0) = CONST 
    0x71b: REVERT v718(0x0), v718(0x0)

    Begin block 0x71c
    prev=[0x710], succ=[0x14f1]
    =================================
    0x71e: v71e(0x73b) = CONST 
    0x721: v721(0x4) = CONST 
    0x724: v724 = CALLDATASIZE 
    0x725: v725 = SUB v724, v721(0x4)
    0x727: v727 = ADD v721(0x4), v725
    0x72b: v72b = CALLDATALOAD v721(0x4)
    0x72d: v72d(0x20) = CONST 
    0x72f: v72f(0x24) = ADD v72d(0x20), v721(0x4)
    0x737: v737(0x14f1) = CONST 
    0x73a: JUMP v737(0x14f1)

    Begin block 0x14f1
    prev=[0x71c], succ=[0x1548, 0x154c]
    =================================
    0x14f2: v14f2(0x0) = CONST 
    0x14f6: v14f6 = SLOAD v14f2(0x0)
    0x14f8: v14f8(0x100) = CONST 
    0x14fb: v14fb(0x1) = EXP v14f8(0x100), v14f2(0x0)
    0x14fd: v14fd = DIV v14f6, v14fb(0x1)
    0x14fe: v14fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1513: v1513 = AND v14fe(0xffffffffffffffffffffffffffffffffffffffff), v14fd
    0x1514: v1514(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1529: v1529 = AND v1514(0xffffffffffffffffffffffffffffffffffffffff), v1513
    0x152a: v152a = CALLER 
    0x152b: v152b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1540: v1540 = AND v152b(0xffffffffffffffffffffffffffffffffffffffff), v152a
    0x1541: v1541 = EQ v1540, v1529
    0x1542: v1542 = ISZERO v1541
    0x1543: v1543 = ISZERO v1542
    0x1544: v1544(0x154c) = CONST 
    0x1547: JUMPI v1544(0x154c), v1543

    Begin block 0x1548
    prev=[0x14f1], succ=[]
    =================================
    0x1548: v1548(0x0) = CONST 
    0x154b: REVERT v1548(0x0), v1548(0x0)

    Begin block 0x154c
    prev=[0x14f1], succ=[0x73b]
    =================================
    0x154e: v154e(0x7) = CONST 
    0x1552: SSTORE v154e(0x7), v72b
    0x1555: JUMP v71e(0x73b)

    Begin block 0x73b
    prev=[0x154c], succ=[]
    =================================
    0x73c: STOP 

}

function balanceOf(address)() public {
    Begin block 0x73d
    prev=[], succ=[0x745, 0x749]
    =================================
    0x73e: v73e = CALLVALUE 
    0x740: v740 = ISZERO v73e
    0x741: v741(0x749) = CONST 
    0x744: JUMPI v741(0x749), v740

    Begin block 0x745
    prev=[0x73d], succ=[]
    =================================
    0x745: v745(0x0) = CONST 
    0x748: REVERT v745(0x0), v745(0x0)

    Begin block 0x749
    prev=[0x73d], succ=[0x1556]
    =================================
    0x74b: v74b(0x77e) = CONST 
    0x74e: v74e(0x4) = CONST 
    0x751: v751 = CALLDATASIZE 
    0x752: v752 = SUB v751, v74e(0x4)
    0x754: v754 = ADD v74e(0x4), v752
    0x758: v758 = CALLDATALOAD v74e(0x4)
    0x759: v759(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76e: v76e = AND v759(0xffffffffffffffffffffffffffffffffffffffff), v758
    0x770: v770(0x20) = CONST 
    0x772: v772(0x24) = ADD v770(0x20), v74e(0x4)
    0x77a: v77a(0x1556) = CONST 
    0x77d: JUMP v77a(0x1556)

    Begin block 0x1556
    prev=[0x749], succ=[0x77e]
    =================================
    0x1557: v1557(0x0) = CONST 
    0x1559: v1559(0xa) = CONST 
    0x155b: v155b(0x0) = CONST 
    0x155e: v155e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1573: v1573 = AND v155e(0xffffffffffffffffffffffffffffffffffffffff), v76e
    0x1574: v1574(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1589: v1589 = AND v1574(0xffffffffffffffffffffffffffffffffffffffff), v1573
    0x158b: MSTORE v155b(0x0), v1589
    0x158c: v158c(0x20) = CONST 
    0x158e: v158e(0x20) = ADD v158c(0x20), v155b(0x0)
    0x1591: MSTORE v158e(0x20), v1559(0xa)
    0x1592: v1592(0x20) = CONST 
    0x1594: v1594(0x40) = ADD v1592(0x20), v158e(0x20)
    0x1595: v1595(0x0) = CONST 
    0x1597: v1597 = SHA3 v1595(0x0), v1594(0x40)
    0x1598: v1598 = SLOAD v1597
    0x159e: JUMP v74b(0x77e)

    Begin block 0x77e
    prev=[0x1556], succ=[]
    =================================
    0x77f: v77f(0x40) = CONST 
    0x781: v781 = MLOAD v77f(0x40)
    0x785: MSTORE v781, v1598
    0x786: v786(0x20) = CONST 
    0x788: v788 = ADD v786(0x20), v781
    0x78c: v78c(0x40) = CONST 
    0x78e: v78e = MLOAD v78c(0x40)
    0x791: v791 = SUB v788, v78e
    0x793: RETURN v78e, v791

}

function acceptOwnership()() public {
    Begin block 0x794
    prev=[], succ=[0x79c, 0x7a0]
    =================================
    0x795: v795 = CALLVALUE 
    0x797: v797 = ISZERO v795
    0x798: v798(0x7a0) = CONST 
    0x79b: JUMPI v798(0x7a0), v797

    Begin block 0x79c
    prev=[0x794], succ=[]
    =================================
    0x79c: v79c(0x0) = CONST 
    0x79f: REVERT v79c(0x0), v79c(0x0)

    Begin block 0x7a0
    prev=[0x794], succ=[0x159f]
    =================================
    0x7a2: v7a2(0x7a9) = CONST 
    0x7a5: v7a5(0x159f) = CONST 
    0x7a8: JUMP v7a5(0x159f)

    Begin block 0x159f
    prev=[0x7a0], succ=[0x15f7, 0x15fb]
    =================================
    0x15a0: v15a0(0x1) = CONST 
    0x15a2: v15a2(0x0) = CONST 
    0x15a5: v15a5 = SLOAD v15a0(0x1)
    0x15a7: v15a7(0x100) = CONST 
    0x15aa: v15aa(0x1) = EXP v15a7(0x100), v15a2(0x0)
    0x15ac: v15ac = DIV v15a5, v15aa(0x1)
    0x15ad: v15ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c2: v15c2 = AND v15ad(0xffffffffffffffffffffffffffffffffffffffff), v15ac
    0x15c3: v15c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d8: v15d8 = AND v15c3(0xffffffffffffffffffffffffffffffffffffffff), v15c2
    0x15d9: v15d9 = CALLER 
    0x15da: v15da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ef: v15ef = AND v15da(0xffffffffffffffffffffffffffffffffffffffff), v15d9
    0x15f0: v15f0 = EQ v15ef, v15d8
    0x15f1: v15f1 = ISZERO v15f0
    0x15f2: v15f2 = ISZERO v15f1
    0x15f3: v15f3(0x15fb) = CONST 
    0x15f6: JUMPI v15f3(0x15fb), v15f2

    Begin block 0x15f7
    prev=[0x159f], succ=[]
    =================================
    0x15f7: v15f7(0x0) = CONST 
    0x15fa: REVERT v15f7(0x0), v15f7(0x0)

    Begin block 0x15fb
    prev=[0x159f], succ=[0x7a9]
    =================================
    0x15fc: v15fc(0x1) = CONST 
    0x15fe: v15fe(0x0) = CONST 
    0x1601: v1601 = SLOAD v15fc(0x1)
    0x1603: v1603(0x100) = CONST 
    0x1606: v1606(0x1) = EXP v1603(0x100), v15fe(0x0)
    0x1608: v1608 = DIV v1601, v1606(0x1)
    0x1609: v1609(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x161e: v161e = AND v1609(0xffffffffffffffffffffffffffffffffffffffff), v1608
    0x161f: v161f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1634: v1634 = AND v161f(0xffffffffffffffffffffffffffffffffffffffff), v161e
    0x1635: v1635(0x0) = CONST 
    0x1639: v1639 = SLOAD v1635(0x0)
    0x163b: v163b(0x100) = CONST 
    0x163e: v163e(0x1) = EXP v163b(0x100), v1635(0x0)
    0x1640: v1640 = DIV v1639, v163e(0x1)
    0x1641: v1641(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1656: v1656 = AND v1641(0xffffffffffffffffffffffffffffffffffffffff), v1640
    0x1657: v1657(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x166c: v166c = AND v1657(0xffffffffffffffffffffffffffffffffffffffff), v1656
    0x166d: v166d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x168e: v168e(0x40) = CONST 
    0x1690: v1690 = MLOAD v168e(0x40)
    0x1691: v1691(0x40) = CONST 
    0x1693: v1693 = MLOAD v1691(0x40)
    0x1696: v1696 = SUB v1690, v1693
    0x1698: LOG3 v1693, v1696, v166d(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v166c, v1634
    0x1699: v1699(0x1) = CONST 
    0x169b: v169b(0x0) = CONST 
    0x169e: v169e = SLOAD v1699(0x1)
    0x16a0: v16a0(0x100) = CONST 
    0x16a3: v16a3(0x1) = EXP v16a0(0x100), v169b(0x0)
    0x16a5: v16a5 = DIV v169e, v16a3(0x1)
    0x16a6: v16a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16bb: v16bb = AND v16a6(0xffffffffffffffffffffffffffffffffffffffff), v16a5
    0x16bc: v16bc(0x0) = CONST 
    0x16bf: v16bf(0x100) = CONST 
    0x16c2: v16c2(0x1) = EXP v16bf(0x100), v16bc(0x0)
    0x16c4: v16c4 = SLOAD v16bc(0x0)
    0x16c6: v16c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16db: v16db(0xffffffffffffffffffffffffffffffffffffffff) = MUL v16c6(0xffffffffffffffffffffffffffffffffffffffff), v16c2(0x1)
    0x16dc: v16dc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v16db(0xffffffffffffffffffffffffffffffffffffffff)
    0x16dd: v16dd = AND v16dc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v16c4
    0x16e0: v16e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16f5: v16f5 = AND v16e0(0xffffffffffffffffffffffffffffffffffffffff), v16bb
    0x16f6: v16f6 = MUL v16f5, v16c2(0x1)
    0x16f7: v16f7 = OR v16f6, v16dd
    0x16f9: SSTORE v16bc(0x0), v16f7
    0x16fb: v16fb(0x0) = CONST 
    0x16fd: v16fd(0x1) = CONST 
    0x16ff: v16ff(0x0) = CONST 
    0x1701: v1701(0x100) = CONST 
    0x1704: v1704(0x1) = EXP v1701(0x100), v16ff(0x0)
    0x1706: v1706 = SLOAD v16fd(0x1)
    0x1708: v1708(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171d: v171d(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1708(0xffffffffffffffffffffffffffffffffffffffff), v1704(0x1)
    0x171e: v171e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v171d(0xffffffffffffffffffffffffffffffffffffffff)
    0x171f: v171f = AND v171e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1706
    0x1722: v1722(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1737: v1737(0x0) = AND v1722(0xffffffffffffffffffffffffffffffffffffffff), v16fb(0x0)
    0x1738: v1738(0x0) = MUL v1737(0x0), v1704(0x1)
    0x1739: v1739 = OR v1738(0x0), v171f
    0x173b: SSTORE v16fd(0x1), v1739
    0x173d: JUMP v7a2(0x7a9)

    Begin block 0x7a9
    prev=[0x15fb], succ=[]
    =================================
    0x7aa: STOP 

}

function bonusMinEth()() public {
    Begin block 0x7ab
    prev=[], succ=[0x7b3, 0x7b7]
    =================================
    0x7ac: v7ac = CALLVALUE 
    0x7ae: v7ae = ISZERO v7ac
    0x7af: v7af(0x7b7) = CONST 
    0x7b2: JUMPI v7af(0x7b7), v7ae

    Begin block 0x7b3
    prev=[0x7ab], succ=[]
    =================================
    0x7b3: v7b3(0x0) = CONST 
    0x7b6: REVERT v7b3(0x0), v7b3(0x0)

    Begin block 0x7b7
    prev=[0x7ab], succ=[0x173e]
    =================================
    0x7b9: v7b9(0x7c0) = CONST 
    0x7bc: v7bc(0x173e) = CONST 
    0x7bf: JUMP v7bc(0x173e)

    Begin block 0x173e
    prev=[0x7b7], succ=[0x7c0]
    =================================
    0x173f: v173f(0x8) = CONST 
    0x1741: v1741 = SLOAD v173f(0x8)
    0x1743: JUMP v7b9(0x7c0)

    Begin block 0x7c0
    prev=[0x173e], succ=[]
    =================================
    0x7c1: v7c1(0x40) = CONST 
    0x7c3: v7c3 = MLOAD v7c1(0x40)
    0x7c7: MSTORE v7c3, v1741
    0x7c8: v7c8(0x20) = CONST 
    0x7ca: v7ca = ADD v7c8(0x20), v7c3
    0x7ce: v7ce(0x40) = CONST 
    0x7d0: v7d0 = MLOAD v7ce(0x40)
    0x7d3: v7d3 = SUB v7ca, v7d0
    0x7d5: RETURN v7d0, v7d3

}

function owner()() public {
    Begin block 0x7d6
    prev=[], succ=[0x7de, 0x7e2]
    =================================
    0x7d7: v7d7 = CALLVALUE 
    0x7d9: v7d9 = ISZERO v7d7
    0x7da: v7da(0x7e2) = CONST 
    0x7dd: JUMPI v7da(0x7e2), v7d9

    Begin block 0x7de
    prev=[0x7d6], succ=[]
    =================================
    0x7de: v7de(0x0) = CONST 
    0x7e1: REVERT v7de(0x0), v7de(0x0)

    Begin block 0x7e2
    prev=[0x7d6], succ=[0x1744]
    =================================
    0x7e4: v7e4(0x7eb) = CONST 
    0x7e7: v7e7(0x1744) = CONST 
    0x7ea: JUMP v7e7(0x1744)

    Begin block 0x1744
    prev=[0x7e2], succ=[0x7eb]
    =================================
    0x1745: v1745(0x0) = CONST 
    0x1749: v1749 = SLOAD v1745(0x0)
    0x174b: v174b(0x100) = CONST 
    0x174e: v174e(0x1) = EXP v174b(0x100), v1745(0x0)
    0x1750: v1750 = DIV v1749, v174e(0x1)
    0x1751: v1751(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1766: v1766 = AND v1751(0xffffffffffffffffffffffffffffffffffffffff), v1750
    0x1768: JUMP v7e4(0x7eb)

    Begin block 0x7eb
    prev=[0x1744], succ=[]
    =================================
    0x7ec: v7ec(0x40) = CONST 
    0x7ee: v7ee = MLOAD v7ec(0x40)
    0x7f1: v7f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x806: v806 = AND v7f1(0xffffffffffffffffffffffffffffffffffffffff), v1766
    0x807: v807(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x81c: v81c = AND v807(0xffffffffffffffffffffffffffffffffffffffff), v806
    0x81e: MSTORE v7ee, v81c
    0x81f: v81f(0x20) = CONST 
    0x821: v821 = ADD v81f(0x20), v7ee
    0x825: v825(0x40) = CONST 
    0x827: v827 = MLOAD v825(0x40)
    0x82a: v82a = SUB v821, v827
    0x82c: RETURN v827, v82a

}

function symbol()() public {
    Begin block 0x82d
    prev=[], succ=[0x835, 0x839]
    =================================
    0x82e: v82e = CALLVALUE 
    0x830: v830 = ISZERO v82e
    0x831: v831(0x839) = CONST 
    0x834: JUMPI v831(0x839), v830

    Begin block 0x835
    prev=[0x82d], succ=[]
    =================================
    0x835: v835(0x0) = CONST 
    0x838: REVERT v835(0x0), v835(0x0)

    Begin block 0x839
    prev=[0x82d], succ=[0x842]
    =================================
    0x83b: v83b(0x842) = CONST 
    0x83e: v83e(0x1769) = CONST 
    0x841: v841_0, v841_1 = CALLPRIVATE v83e(0x1769), v83b(0x842)

    Begin block 0x842
    prev=[0x839], succ=[0x867]
    =================================
    0x843: v843(0x40) = CONST 
    0x845: v845 = MLOAD v843(0x40)
    0x848: v848(0x20) = CONST 
    0x84a: v84a = ADD v848(0x20), v845
    0x84d: v84d = SUB v84a, v845
    0x84f: MSTORE v845, v84d
    0x853: v853 = MLOAD v841_0
    0x855: MSTORE v84a, v853
    0x856: v856(0x20) = CONST 
    0x858: v858 = ADD v856(0x20), v84a
    0x85c: v85c = MLOAD v841_0
    0x85e: v85e(0x20) = CONST 
    0x860: v860 = ADD v85e(0x20), v841_0
    0x865: v865(0x0) = CONST 
    0x65b2: v65b2(0x867) = CONST 
    0x65d2: JUMP v65b2(0x867)

    Begin block 0x867
    prev=[0x842, 0x870], succ=[0x870, 0x882]
    =================================
    0x867_0x0: v867_0 = PHI v865(0x0), v87b
    0x86a: v86a = LT v867_0, v85c
    0x86b: v86b = ISZERO v86a
    0x86c: v86c(0x882) = CONST 
    0x86f: JUMPI v86c(0x882), v86b

    Begin block 0x870
    prev=[0x867], succ=[0x867]
    =================================
    0x870_0x0: v870_0 = PHI v865(0x0), v87b
    0x872: v872 = ADD v860, v870_0
    0x873: v873 = MLOAD v872
    0x876: v876 = ADD v858, v870_0
    0x877: MSTORE v876, v873
    0x878: v878(0x20) = CONST 
    0x87b: v87b = ADD v870_0, v878(0x20)
    0x87e: v87e(0x867) = CONST 
    0x881: JUMP v87e(0x867)

    Begin block 0x882
    prev=[0x867], succ=[0x896, 0x8af]
    =================================
    0x88b: v88b = ADD v85c, v858
    0x88d: v88d(0x1f) = CONST 
    0x88f: v88f = AND v88d(0x1f), v85c
    0x891: v891 = ISZERO v88f
    0x892: v892(0x8af) = CONST 
    0x895: JUMPI v892(0x8af), v891

    Begin block 0x896
    prev=[0x882], succ=[0x8af]
    =================================
    0x898: v898 = SUB v88b, v88f
    0x89a: v89a = MLOAD v898
    0x89b: v89b(0x1) = CONST 
    0x89e: v89e(0x20) = CONST 
    0x8a0: v8a0 = SUB v89e(0x20), v88f
    0x8a1: v8a1(0x100) = CONST 
    0x8a4: v8a4 = EXP v8a1(0x100), v8a0
    0x8a5: v8a5 = SUB v8a4, v89b(0x1)
    0x8a6: v8a6 = NOT v8a5
    0x8a7: v8a7 = AND v8a6, v89a
    0x8a9: MSTORE v898, v8a7
    0x8aa: v8aa(0x20) = CONST 
    0x8ac: v8ac = ADD v8aa(0x20), v898
    0x6fb2: v6fb2(0x8af) = CONST 
    0x6fd2: JUMP v6fb2(0x8af)

    Begin block 0x8af
    prev=[0x882, 0x896], succ=[]
    =================================
    0x8af_0x1: v8af_1 = PHI v88b, v8ac
    0x8b5: v8b5(0x40) = CONST 
    0x8b7: v8b7 = MLOAD v8b5(0x40)
    0x8ba: v8ba = SUB v8af_1, v8b7
    0x8bc: RETURN v8b7, v8ba

}

function transfer(address,uint256)() public {
    Begin block 0x8bd
    prev=[], succ=[0x8c5, 0x8c9]
    =================================
    0x8be: v8be = CALLVALUE 
    0x8c0: v8c0 = ISZERO v8be
    0x8c1: v8c1(0x8c9) = CONST 
    0x8c4: JUMPI v8c1(0x8c9), v8c0

    Begin block 0x8c5
    prev=[0x8bd], succ=[]
    =================================
    0x8c5: v8c5(0x0) = CONST 
    0x8c8: REVERT v8c5(0x0), v8c5(0x0)

    Begin block 0x8c9
    prev=[0x8bd], succ=[0x1807]
    =================================
    0x8cb: v8cb(0x908) = CONST 
    0x8ce: v8ce(0x4) = CONST 
    0x8d1: v8d1 = CALLDATASIZE 
    0x8d2: v8d2 = SUB v8d1, v8ce(0x4)
    0x8d4: v8d4 = ADD v8ce(0x4), v8d2
    0x8d8: v8d8 = CALLDATALOAD v8ce(0x4)
    0x8d9: v8d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ee: v8ee = AND v8d9(0xffffffffffffffffffffffffffffffffffffffff), v8d8
    0x8f0: v8f0(0x20) = CONST 
    0x8f2: v8f2(0x24) = ADD v8f0(0x20), v8ce(0x4)
    0x8f8: v8f8 = CALLDATALOAD v8f2(0x24)
    0x8fa: v8fa(0x20) = CONST 
    0x8fc: v8fc(0x44) = ADD v8fa(0x20), v8f2(0x24)
    0x904: v904(0x1807) = CONST 
    0x907: JUMP v904(0x1807)

    Begin block 0x1807
    prev=[0x8c9], succ=[0x185b]
    =================================
    0x1808: v1808(0x0) = CONST 
    0x180a: v180a(0x185b) = CONST 
    0x180e: v180e(0xa) = CONST 
    0x1810: v1810(0x0) = CONST 
    0x1812: v1812 = CALLER 
    0x1813: v1813(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1828: v1828 = AND v1813(0xffffffffffffffffffffffffffffffffffffffff), v1812
    0x1829: v1829(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183e: v183e = AND v1829(0xffffffffffffffffffffffffffffffffffffffff), v1828
    0x1840: MSTORE v1810(0x0), v183e
    0x1841: v1841(0x20) = CONST 
    0x1843: v1843(0x20) = ADD v1841(0x20), v1810(0x0)
    0x1846: MSTORE v1843(0x20), v180e(0xa)
    0x1847: v1847(0x20) = CONST 
    0x1849: v1849(0x40) = ADD v1847(0x20), v1843(0x20)
    0x184a: v184a(0x0) = CONST 
    0x184c: v184c = SHA3 v184a(0x0), v1849(0x40)
    0x184d: v184d = SLOAD v184c
    0x184e: v184e(0xbf7) = CONST 
    0x1854: v1854(0xffffffff) = CONST 
    0x1859: v1859(0xbf7) = AND v1854(0xffffffff), v184e(0xbf7)
    0x185a: v185a_0 = CALLPRIVATE v1859(0xbf7), v8f8, v184d, v180a(0x185b)

    Begin block 0x185b
    prev=[0x1807], succ=[0x18f0]
    =================================
    0x185c: v185c(0xa) = CONST 
    0x185e: v185e(0x0) = CONST 
    0x1860: v1860 = CALLER 
    0x1861: v1861(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1876: v1876 = AND v1861(0xffffffffffffffffffffffffffffffffffffffff), v1860
    0x1877: v1877(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188c: v188c = AND v1877(0xffffffffffffffffffffffffffffffffffffffff), v1876
    0x188e: MSTORE v185e(0x0), v188c
    0x188f: v188f(0x20) = CONST 
    0x1891: v1891(0x20) = ADD v188f(0x20), v185e(0x0)
    0x1894: MSTORE v1891(0x20), v185c(0xa)
    0x1895: v1895(0x20) = CONST 
    0x1897: v1897(0x40) = ADD v1895(0x20), v1891(0x20)
    0x1898: v1898(0x0) = CONST 
    0x189a: v189a = SHA3 v1898(0x0), v1897(0x40)
    0x189d: SSTORE v189a, v185a_0
    0x189f: v189f(0x18f0) = CONST 
    0x18a3: v18a3(0xa) = CONST 
    0x18a5: v18a5(0x0) = CONST 
    0x18a8: v18a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18bd: v18bd = AND v18a8(0xffffffffffffffffffffffffffffffffffffffff), v8ee
    0x18be: v18be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d3: v18d3 = AND v18be(0xffffffffffffffffffffffffffffffffffffffff), v18bd
    0x18d5: MSTORE v18a5(0x0), v18d3
    0x18d6: v18d6(0x20) = CONST 
    0x18d8: v18d8(0x20) = ADD v18d6(0x20), v18a5(0x0)
    0x18db: MSTORE v18d8(0x20), v18a3(0xa)
    0x18dc: v18dc(0x20) = CONST 
    0x18de: v18de(0x40) = ADD v18dc(0x20), v18d8(0x20)
    0x18df: v18df(0x0) = CONST 
    0x18e1: v18e1 = SHA3 v18df(0x0), v18de(0x40)
    0x18e2: v18e2 = SLOAD v18e1
    0x18e3: v18e3(0xbd6) = CONST 
    0x18e9: v18e9(0xffffffff) = CONST 
    0x18ee: v18ee(0xbd6) = AND v18e9(0xffffffff), v18e3(0xbd6)
    0x18ef: v18ef_0 = CALLPRIVATE v18ee(0xbd6), v8f8, v18e2, v189f(0x18f0)

    Begin block 0x18f0
    prev=[0x185b], succ=[0x908]
    =================================
    0x18f1: v18f1(0xa) = CONST 
    0x18f3: v18f3(0x0) = CONST 
    0x18f6: v18f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x190b: v190b = AND v18f6(0xffffffffffffffffffffffffffffffffffffffff), v8ee
    0x190c: v190c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1921: v1921 = AND v190c(0xffffffffffffffffffffffffffffffffffffffff), v190b
    0x1923: MSTORE v18f3(0x0), v1921
    0x1924: v1924(0x20) = CONST 
    0x1926: v1926(0x20) = ADD v1924(0x20), v18f3(0x0)
    0x1929: MSTORE v1926(0x20), v18f1(0xa)
    0x192a: v192a(0x20) = CONST 
    0x192c: v192c(0x40) = ADD v192a(0x20), v1926(0x20)
    0x192d: v192d(0x0) = CONST 
    0x192f: v192f = SHA3 v192d(0x0), v192c(0x40)
    0x1932: SSTORE v192f, v18ef_0
    0x1935: v1935(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x194a: v194a = AND v1935(0xffffffffffffffffffffffffffffffffffffffff), v8ee
    0x194b: v194b = CALLER 
    0x194c: v194c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1961: v1961 = AND v194c(0xffffffffffffffffffffffffffffffffffffffff), v194b
    0x1962: v1962(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1984: v1984(0x40) = CONST 
    0x1986: v1986 = MLOAD v1984(0x40)
    0x198a: MSTORE v1986, v8f8
    0x198b: v198b(0x20) = CONST 
    0x198d: v198d = ADD v198b(0x20), v1986
    0x1991: v1991(0x40) = CONST 
    0x1993: v1993 = MLOAD v1991(0x40)
    0x1996: v1996 = SUB v198d, v1993
    0x1998: LOG3 v1993, v1996, v1962(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1961, v194a
    0x1999: v1999(0x1) = CONST 
    0x19a1: JUMP v8cb(0x908)

    Begin block 0x908
    prev=[0x18f0], succ=[]
    =================================
    0x909: v909(0x40) = CONST 
    0x90b: v90b = MLOAD v909(0x40)
    0x90e: v90e = ISZERO v1999(0x1)
    0x90f: v90f = ISZERO v90e
    0x910: v910 = ISZERO v90f
    0x911: v911 = ISZERO v910
    0x913: MSTORE v90b, v911
    0x914: v914(0x20) = CONST 
    0x916: v916 = ADD v914(0x20), v90b
    0x91a: v91a(0x40) = CONST 
    0x91c: v91c = MLOAD v91a(0x40)
    0x91f: v91f = SUB v916, v91c
    0x921: RETURN v91c, v91f

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x922
    prev=[], succ=[0x92a, 0x92e]
    =================================
    0x923: v923 = CALLVALUE 
    0x925: v925 = ISZERO v923
    0x926: v926(0x92e) = CONST 
    0x929: JUMPI v926(0x92e), v925

    Begin block 0x92a
    prev=[0x922], succ=[]
    =================================
    0x92a: v92a(0x0) = CONST 
    0x92d: REVERT v92a(0x0), v92a(0x0)

    Begin block 0x92e
    prev=[0x922], succ=[0x19a2]
    =================================
    0x930: v930(0x9b3) = CONST 
    0x933: v933(0x4) = CONST 
    0x936: v936 = CALLDATASIZE 
    0x937: v937 = SUB v936, v933(0x4)
    0x939: v939 = ADD v933(0x4), v937
    0x93d: v93d = CALLDATALOAD v933(0x4)
    0x93e: v93e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x953: v953 = AND v93e(0xffffffffffffffffffffffffffffffffffffffff), v93d
    0x955: v955(0x20) = CONST 
    0x957: v957(0x24) = ADD v955(0x20), v933(0x4)
    0x95d: v95d = CALLDATALOAD v957(0x24)
    0x95f: v95f(0x20) = CONST 
    0x961: v961(0x44) = ADD v95f(0x20), v957(0x24)
    0x967: v967 = CALLDATALOAD v961(0x44)
    0x969: v969(0x20) = CONST 
    0x96b: v96b(0x64) = ADD v969(0x20), v961(0x44)
    0x96e: v96e = ADD v933(0x4), v967
    0x970: v970 = CALLDATALOAD v96e
    0x972: v972(0x20) = CONST 
    0x974: v974 = ADD v972(0x20), v96e
    0x978: v978(0x1f) = CONST 
    0x97a: v97a = ADD v978(0x1f), v970
    0x97b: v97b(0x20) = CONST 
    0x97f: v97f = DIV v97a, v97b(0x20)
    0x980: v980 = MUL v97f, v97b(0x20)
    0x981: v981(0x20) = CONST 
    0x983: v983 = ADD v981(0x20), v980
    0x984: v984(0x40) = CONST 
    0x986: v986 = MLOAD v984(0x40)
    0x989: v989 = ADD v986, v983
    0x98a: v98a(0x40) = CONST 
    0x98c: MSTORE v98a(0x40), v989
    0x994: MSTORE v986, v970
    0x995: v995(0x20) = CONST 
    0x997: v997 = ADD v995(0x20), v986
    0x99d: CALLDATACOPY v997, v974, v970
    0x99f: v99f = ADD v997, v970
    0x9af: v9af(0x19a2) = CONST 
    0x9b2: JUMP v9af(0x19a2)

    Begin block 0x19a2
    prev=[0x92e], succ=[0x1b64]
    =================================
    0x19a3: v19a3(0x0) = CONST 
    0x19a6: v19a6(0xb) = CONST 
    0x19a8: v19a8(0x0) = CONST 
    0x19aa: v19aa = CALLER 
    0x19ab: v19ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c0: v19c0 = AND v19ab(0xffffffffffffffffffffffffffffffffffffffff), v19aa
    0x19c1: v19c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d6: v19d6 = AND v19c1(0xffffffffffffffffffffffffffffffffffffffff), v19c0
    0x19d8: MSTORE v19a8(0x0), v19d6
    0x19d9: v19d9(0x20) = CONST 
    0x19db: v19db(0x20) = ADD v19d9(0x20), v19a8(0x0)
    0x19de: MSTORE v19db(0x20), v19a6(0xb)
    0x19df: v19df(0x20) = CONST 
    0x19e1: v19e1(0x40) = ADD v19df(0x20), v19db(0x20)
    0x19e2: v19e2(0x0) = CONST 
    0x19e4: v19e4 = SHA3 v19e2(0x0), v19e1(0x40)
    0x19e5: v19e5(0x0) = CONST 
    0x19e8: v19e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19fd: v19fd = AND v19e8(0xffffffffffffffffffffffffffffffffffffffff), v953
    0x19fe: v19fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a13: v1a13 = AND v19fe(0xffffffffffffffffffffffffffffffffffffffff), v19fd
    0x1a15: MSTORE v19e5(0x0), v1a13
    0x1a16: v1a16(0x20) = CONST 
    0x1a18: v1a18(0x20) = ADD v1a16(0x20), v19e5(0x0)
    0x1a1b: MSTORE v1a18(0x20), v19e4
    0x1a1c: v1a1c(0x20) = CONST 
    0x1a1e: v1a1e(0x40) = ADD v1a1c(0x20), v1a18(0x20)
    0x1a1f: v1a1f(0x0) = CONST 
    0x1a21: v1a21 = SHA3 v1a1f(0x0), v1a1e(0x40)
    0x1a24: SSTORE v1a21, v95d
    0x1a27: v1a27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a3c: v1a3c = AND v1a27(0xffffffffffffffffffffffffffffffffffffffff), v953
    0x1a3d: v1a3d = CALLER 
    0x1a3e: v1a3e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a53: v1a53 = AND v1a3e(0xffffffffffffffffffffffffffffffffffffffff), v1a3d
    0x1a54: v1a54(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1a76: v1a76(0x40) = CONST 
    0x1a78: v1a78 = MLOAD v1a76(0x40)
    0x1a7c: MSTORE v1a78, v95d
    0x1a7d: v1a7d(0x20) = CONST 
    0x1a7f: v1a7f = ADD v1a7d(0x20), v1a78
    0x1a83: v1a83(0x40) = CONST 
    0x1a85: v1a85 = MLOAD v1a83(0x40)
    0x1a88: v1a88 = SUB v1a7f, v1a85
    0x1a8a: LOG3 v1a85, v1a88, v1a54(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1a53, v1a3c
    0x1a8c: v1a8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa1: v1aa1 = AND v1a8c(0xffffffffffffffffffffffffffffffffffffffff), v953
    0x1aa2: v1aa2(0x8f4ffcb1) = CONST 
    0x1aa7: v1aa7 = CALLER 
    0x1aa9: v1aa9 = ADDRESS 
    0x1aab: v1aab(0x40) = CONST 
    0x1aad: v1aad = MLOAD v1aab(0x40)
    0x1aaf: v1aaf(0xffffffff) = CONST 
    0x1ab4: v1ab4(0x8f4ffcb1) = AND v1aaf(0xffffffff), v1aa2(0x8f4ffcb1)
    0x1ab5: v1ab5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1ad3: v1ad3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v1ab5(0x100000000000000000000000000000000000000000000000000000000), v1ab4(0x8f4ffcb1)
    0x1ad5: MSTORE v1aad, v1ad3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1ad6: v1ad6(0x4) = CONST 
    0x1ad8: v1ad8 = ADD v1ad6(0x4), v1aad
    0x1adb: v1adb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1af0: v1af0 = AND v1adb(0xffffffffffffffffffffffffffffffffffffffff), v1aa7
    0x1af1: v1af1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b06: v1b06 = AND v1af1(0xffffffffffffffffffffffffffffffffffffffff), v1af0
    0x1b08: MSTORE v1ad8, v1b06
    0x1b09: v1b09(0x20) = CONST 
    0x1b0b: v1b0b = ADD v1b09(0x20), v1ad8
    0x1b0e: MSTORE v1b0b, v95d
    0x1b0f: v1b0f(0x20) = CONST 
    0x1b11: v1b11 = ADD v1b0f(0x20), v1b0b
    0x1b13: v1b13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b28: v1b28 = AND v1b13(0xffffffffffffffffffffffffffffffffffffffff), v1aa9
    0x1b29: v1b29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b3e: v1b3e = AND v1b29(0xffffffffffffffffffffffffffffffffffffffff), v1b28
    0x1b40: MSTORE v1b11, v1b3e
    0x1b41: v1b41(0x20) = CONST 
    0x1b43: v1b43 = ADD v1b41(0x20), v1b11
    0x1b45: v1b45(0x20) = CONST 
    0x1b47: v1b47 = ADD v1b45(0x20), v1b43
    0x1b4a: v1b4a = SUB v1b47, v1ad8
    0x1b4c: MSTORE v1b43, v1b4a
    0x1b50: v1b50 = MLOAD v986
    0x1b52: MSTORE v1b47, v1b50
    0x1b53: v1b53(0x20) = CONST 
    0x1b55: v1b55 = ADD v1b53(0x20), v1b47
    0x1b59: v1b59 = MLOAD v986
    0x1b5b: v1b5b(0x20) = CONST 
    0x1b5d: v1b5d = ADD v1b5b(0x20), v986
    0x1b62: v1b62(0x0) = CONST 
    0xabb2: vabb2(0x1b64) = CONST 
    0xabd2: JUMP vabb2(0x1b64)

    Begin block 0x1b64
    prev=[0x19a2, 0x1b6d], succ=[0x1b6d, 0x1b7f]
    =================================
    0x1b64_0x0: v1b64_0 = PHI v1b62(0x0), v1b78
    0x1b67: v1b67 = LT v1b64_0, v1b59
    0x1b68: v1b68 = ISZERO v1b67
    0x1b69: v1b69(0x1b7f) = CONST 
    0x1b6c: JUMPI v1b69(0x1b7f), v1b68

    Begin block 0x1b6d
    prev=[0x1b64], succ=[0x1b64]
    =================================
    0x1b6d_0x0: v1b6d_0 = PHI v1b62(0x0), v1b78
    0x1b6f: v1b6f = ADD v1b5d, v1b6d_0
    0x1b70: v1b70 = MLOAD v1b6f
    0x1b73: v1b73 = ADD v1b55, v1b6d_0
    0x1b74: MSTORE v1b73, v1b70
    0x1b75: v1b75(0x20) = CONST 
    0x1b78: v1b78 = ADD v1b6d_0, v1b75(0x20)
    0x1b7b: v1b7b(0x1b64) = CONST 
    0x1b7e: JUMP v1b7b(0x1b64)

    Begin block 0x1b7f
    prev=[0x1b64], succ=[0x1b93, 0x1bac]
    =================================
    0x1b88: v1b88 = ADD v1b59, v1b55
    0x1b8a: v1b8a(0x1f) = CONST 
    0x1b8c: v1b8c = AND v1b8a(0x1f), v1b59
    0x1b8e: v1b8e = ISZERO v1b8c
    0x1b8f: v1b8f(0x1bac) = CONST 
    0x1b92: JUMPI v1b8f(0x1bac), v1b8e

    Begin block 0x1b93
    prev=[0x1b7f], succ=[0x1bac]
    =================================
    0x1b95: v1b95 = SUB v1b88, v1b8c
    0x1b97: v1b97 = MLOAD v1b95
    0x1b98: v1b98(0x1) = CONST 
    0x1b9b: v1b9b(0x20) = CONST 
    0x1b9d: v1b9d = SUB v1b9b(0x20), v1b8c
    0x1b9e: v1b9e(0x100) = CONST 
    0x1ba1: v1ba1 = EXP v1b9e(0x100), v1b9d
    0x1ba2: v1ba2 = SUB v1ba1, v1b98(0x1)
    0x1ba3: v1ba3 = NOT v1ba2
    0x1ba4: v1ba4 = AND v1ba3, v1b97
    0x1ba6: MSTORE v1b95, v1ba4
    0x1ba7: v1ba7(0x20) = CONST 
    0x1ba9: v1ba9 = ADD v1ba7(0x20), v1b95
    0xb5b2: vb5b2(0x1bac) = CONST 
    0xb5d2: JUMP vb5b2(0x1bac)

    Begin block 0x1bac
    prev=[0x1b7f, 0x1b93], succ=[0x1bca, 0x1bce]
    =================================
    0x1bac_0x1: v1bac_1 = PHI v1b88, v1ba9
    0x1bb5: v1bb5(0x0) = CONST 
    0x1bb7: v1bb7(0x40) = CONST 
    0x1bb9: v1bb9 = MLOAD v1bb7(0x40)
    0x1bbc: v1bbc = SUB v1bac_1, v1bb9
    0x1bbe: v1bbe(0x0) = CONST 
    0x1bc2: v1bc2 = EXTCODESIZE v1aa1
    0x1bc3: v1bc3 = ISZERO v1bc2
    0x1bc5: v1bc5 = ISZERO v1bc3
    0x1bc6: v1bc6(0x1bce) = CONST 
    0x1bc9: JUMPI v1bc6(0x1bce), v1bc5

    Begin block 0x1bca
    prev=[0x1bac], succ=[]
    =================================
    0x1bca: v1bca(0x0) = CONST 
    0x1bcd: REVERT v1bca(0x0), v1bca(0x0)

    Begin block 0x1bce
    prev=[0x1bac], succ=[0x1bd9, 0x1be2]
    =================================
    0x1bd0: v1bd0 = GAS 
    0x1bd1: v1bd1 = CALL v1bd0, v1aa1, v1bbe(0x0), v1bb9, v1bbc, v1bb9, v1bb5(0x0)
    0x1bd2: v1bd2 = ISZERO v1bd1
    0x1bd4: v1bd4 = ISZERO v1bd2
    0x1bd5: v1bd5(0x1be2) = CONST 
    0x1bd8: JUMPI v1bd5(0x1be2), v1bd4

    Begin block 0x1bd9
    prev=[0x1bce], succ=[]
    =================================
    0x1bd9: v1bd9 = RETURNDATASIZE 
    0x1bda: v1bda(0x0) = CONST 
    0x1bdd: RETURNDATACOPY v1bda(0x0), v1bda(0x0), v1bd9
    0x1bde: v1bde = RETURNDATASIZE 
    0x1bdf: v1bdf(0x0) = CONST 
    0x1be1: REVERT v1bdf(0x0), v1bde

    Begin block 0x1be2
    prev=[0x1bce], succ=[0x9b3]
    =================================
    0x1be7: v1be7(0x1) = CONST 
    0x1bf0: JUMP v930(0x9b3)

    Begin block 0x9b3
    prev=[0x1be2], succ=[]
    =================================
    0x9b4: v9b4(0x40) = CONST 
    0x9b6: v9b6 = MLOAD v9b4(0x40)
    0x9b9: v9b9 = ISZERO v1be7(0x1)
    0x9ba: v9ba = ISZERO v9b9
    0x9bb: v9bb = ISZERO v9ba
    0x9bc: v9bc = ISZERO v9bb
    0x9be: MSTORE v9b6, v9bc
    0x9bf: v9bf(0x20) = CONST 
    0x9c1: v9c1 = ADD v9bf(0x20), v9b6
    0x9c5: v9c5(0x40) = CONST 
    0x9c7: v9c7 = MLOAD v9c5(0x40)
    0x9ca: v9ca = SUB v9c1, v9c7
    0x9cc: RETURN v9c7, v9ca

}

function ethPerToken()() public {
    Begin block 0x9cd
    prev=[], succ=[0x9d5, 0x9d9]
    =================================
    0x9ce: v9ce = CALLVALUE 
    0x9d0: v9d0 = ISZERO v9ce
    0x9d1: v9d1(0x9d9) = CONST 
    0x9d4: JUMPI v9d1(0x9d9), v9d0

    Begin block 0x9d5
    prev=[0x9cd], succ=[]
    =================================
    0x9d5: v9d5(0x0) = CONST 
    0x9d8: REVERT v9d5(0x0), v9d5(0x0)

    Begin block 0x9d9
    prev=[0x9cd], succ=[0x1bf1]
    =================================
    0x9db: v9db(0x9e2) = CONST 
    0x9de: v9de(0x1bf1) = CONST 
    0x9e1: JUMP v9de(0x1bf1)

    Begin block 0x1bf1
    prev=[0x9d9], succ=[0x9e2]
    =================================
    0x1bf2: v1bf2(0x7) = CONST 
    0x1bf4: v1bf4 = SLOAD v1bf2(0x7)
    0x1bf6: JUMP v9db(0x9e2)

    Begin block 0x9e2
    prev=[0x1bf1], succ=[]
    =================================
    0x9e3: v9e3(0x40) = CONST 
    0x9e5: v9e5 = MLOAD v9e3(0x40)
    0x9e9: MSTORE v9e5, v1bf4
    0x9ea: v9ea(0x20) = CONST 
    0x9ec: v9ec = ADD v9ea(0x20), v9e5
    0x9f0: v9f0(0x40) = CONST 
    0x9f2: v9f2 = MLOAD v9f0(0x40)
    0x9f5: v9f5 = SUB v9ec, v9f2
    0x9f7: RETURN v9f2, v9f5

}

function newOwner()() public {
    Begin block 0x9f8
    prev=[], succ=[0xa00, 0xa04]
    =================================
    0x9f9: v9f9 = CALLVALUE 
    0x9fb: v9fb = ISZERO v9f9
    0x9fc: v9fc(0xa04) = CONST 
    0x9ff: JUMPI v9fc(0xa04), v9fb

    Begin block 0xa00
    prev=[0x9f8], succ=[]
    =================================
    0xa00: va00(0x0) = CONST 
    0xa03: REVERT va00(0x0), va00(0x0)

    Begin block 0xa04
    prev=[0x9f8], succ=[0x1bf7]
    =================================
    0xa06: va06(0xa0d) = CONST 
    0xa09: va09(0x1bf7) = CONST 
    0xa0c: JUMP va09(0x1bf7)

    Begin block 0x1bf7
    prev=[0xa04], succ=[0xa0d]
    =================================
    0x1bf8: v1bf8(0x1) = CONST 
    0x1bfa: v1bfa(0x0) = CONST 
    0x1bfd: v1bfd = SLOAD v1bf8(0x1)
    0x1bff: v1bff(0x100) = CONST 
    0x1c02: v1c02(0x1) = EXP v1bff(0x100), v1bfa(0x0)
    0x1c04: v1c04 = DIV v1bfd, v1c02(0x1)
    0x1c05: v1c05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c1a: v1c1a = AND v1c05(0xffffffffffffffffffffffffffffffffffffffff), v1c04
    0x1c1c: JUMP va06(0xa0d)

    Begin block 0xa0d
    prev=[0x1bf7], succ=[]
    =================================
    0xa0e: va0e(0x40) = CONST 
    0xa10: va10 = MLOAD va0e(0x40)
    0xa13: va13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa28: va28 = AND va13(0xffffffffffffffffffffffffffffffffffffffff), v1c1a
    0xa29: va29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3e: va3e = AND va29(0xffffffffffffffffffffffffffffffffffffffff), va28
    0xa40: MSTORE va10, va3e
    0xa41: va41(0x20) = CONST 
    0xa43: va43 = ADD va41(0x20), va10
    0xa47: va47(0x40) = CONST 
    0xa49: va49 = MLOAD va47(0x40)
    0xa4c: va4c = SUB va43, va49
    0xa4e: RETURN va49, va4c

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0xa4f
    prev=[], succ=[0xa57, 0xa5b]
    =================================
    0xa50: va50 = CALLVALUE 
    0xa52: va52 = ISZERO va50
    0xa53: va53(0xa5b) = CONST 
    0xa56: JUMPI va53(0xa5b), va52

    Begin block 0xa57
    prev=[0xa4f], succ=[]
    =================================
    0xa57: va57(0x0) = CONST 
    0xa5a: REVERT va57(0x0), va57(0x0)

    Begin block 0xa5b
    prev=[0xa4f], succ=[0x1c1d]
    =================================
    0xa5d: va5d(0xa9a) = CONST 
    0xa60: va60(0x4) = CONST 
    0xa63: va63 = CALLDATASIZE 
    0xa64: va64 = SUB va63, va60(0x4)
    0xa66: va66 = ADD va60(0x4), va64
    0xa6a: va6a = CALLDATALOAD va60(0x4)
    0xa6b: va6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa80: va80 = AND va6b(0xffffffffffffffffffffffffffffffffffffffff), va6a
    0xa82: va82(0x20) = CONST 
    0xa84: va84(0x24) = ADD va82(0x20), va60(0x4)
    0xa8a: va8a = CALLDATALOAD va84(0x24)
    0xa8c: va8c(0x20) = CONST 
    0xa8e: va8e(0x44) = ADD va8c(0x20), va84(0x24)
    0xa96: va96(0x1c1d) = CONST 
    0xa99: JUMP va96(0x1c1d)

    Begin block 0x1c1d
    prev=[0xa5b], succ=[0x1c76, 0x1c7a]
    =================================
    0x1c1e: v1c1e(0x0) = CONST 
    0x1c21: v1c21(0x0) = CONST 
    0x1c24: v1c24 = SLOAD v1c1e(0x0)
    0x1c26: v1c26(0x100) = CONST 
    0x1c29: v1c29(0x1) = EXP v1c26(0x100), v1c21(0x0)
    0x1c2b: v1c2b = DIV v1c24, v1c29(0x1)
    0x1c2c: v1c2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c41: v1c41 = AND v1c2c(0xffffffffffffffffffffffffffffffffffffffff), v1c2b
    0x1c42: v1c42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c57: v1c57 = AND v1c42(0xffffffffffffffffffffffffffffffffffffffff), v1c41
    0x1c58: v1c58 = CALLER 
    0x1c59: v1c59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c6e: v1c6e = AND v1c59(0xffffffffffffffffffffffffffffffffffffffff), v1c58
    0x1c6f: v1c6f = EQ v1c6e, v1c57
    0x1c70: v1c70 = ISZERO v1c6f
    0x1c71: v1c71 = ISZERO v1c70
    0x1c72: v1c72(0x1c7a) = CONST 
    0x1c75: JUMPI v1c72(0x1c7a), v1c71

    Begin block 0x1c76
    prev=[0x1c1d], succ=[]
    =================================
    0x1c76: v1c76(0x0) = CONST 
    0x1c79: REVERT v1c76(0x0), v1c76(0x0)

    Begin block 0x1c7a
    prev=[0x1c1d], succ=[0x1d3a, 0x1d3e]
    =================================
    0x1c7c: v1c7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c91: v1c91 = AND v1c7c(0xffffffffffffffffffffffffffffffffffffffff), va80
    0x1c92: v1c92(0xa9059cbb) = CONST 
    0x1c97: v1c97(0x0) = CONST 
    0x1c9b: v1c9b = SLOAD v1c97(0x0)
    0x1c9d: v1c9d(0x100) = CONST 
    0x1ca0: v1ca0(0x1) = EXP v1c9d(0x100), v1c97(0x0)
    0x1ca2: v1ca2 = DIV v1c9b, v1ca0(0x1)
    0x1ca3: v1ca3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cb8: v1cb8 = AND v1ca3(0xffffffffffffffffffffffffffffffffffffffff), v1ca2
    0x1cba: v1cba(0x40) = CONST 
    0x1cbc: v1cbc = MLOAD v1cba(0x40)
    0x1cbe: v1cbe(0xffffffff) = CONST 
    0x1cc3: v1cc3(0xa9059cbb) = AND v1cbe(0xffffffff), v1c92(0xa9059cbb)
    0x1cc4: v1cc4(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1ce2: v1ce2(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1cc4(0x100000000000000000000000000000000000000000000000000000000), v1cc3(0xa9059cbb)
    0x1ce4: MSTORE v1cbc, v1ce2(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1ce5: v1ce5(0x4) = CONST 
    0x1ce7: v1ce7 = ADD v1ce5(0x4), v1cbc
    0x1cea: v1cea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cff: v1cff = AND v1cea(0xffffffffffffffffffffffffffffffffffffffff), v1cb8
    0x1d00: v1d00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d15: v1d15 = AND v1d00(0xffffffffffffffffffffffffffffffffffffffff), v1cff
    0x1d17: MSTORE v1ce7, v1d15
    0x1d18: v1d18(0x20) = CONST 
    0x1d1a: v1d1a = ADD v1d18(0x20), v1ce7
    0x1d1d: MSTORE v1d1a, va8a
    0x1d1e: v1d1e(0x20) = CONST 
    0x1d20: v1d20 = ADD v1d1e(0x20), v1d1a
    0x1d25: v1d25(0x20) = CONST 
    0x1d27: v1d27(0x40) = CONST 
    0x1d29: v1d29 = MLOAD v1d27(0x40)
    0x1d2c: v1d2c = SUB v1d20, v1d29
    0x1d2e: v1d2e(0x0) = CONST 
    0x1d32: v1d32 = EXTCODESIZE v1c91
    0x1d33: v1d33 = ISZERO v1d32
    0x1d35: v1d35 = ISZERO v1d33
    0x1d36: v1d36(0x1d3e) = CONST 
    0x1d39: JUMPI v1d36(0x1d3e), v1d35

    Begin block 0x1d3a
    prev=[0x1c7a], succ=[]
    =================================
    0x1d3a: v1d3a(0x0) = CONST 
    0x1d3d: REVERT v1d3a(0x0), v1d3a(0x0)

    Begin block 0x1d3e
    prev=[0x1c7a], succ=[0x1d49, 0x1d52]
    =================================
    0x1d40: v1d40 = GAS 
    0x1d41: v1d41 = CALL v1d40, v1c91, v1d2e(0x0), v1d29, v1d2c, v1d29, v1d25(0x20)
    0x1d42: v1d42 = ISZERO v1d41
    0x1d44: v1d44 = ISZERO v1d42
    0x1d45: v1d45(0x1d52) = CONST 
    0x1d48: JUMPI v1d45(0x1d52), v1d44

    Begin block 0x1d49
    prev=[0x1d3e], succ=[]
    =================================
    0x1d49: v1d49 = RETURNDATASIZE 
    0x1d4a: v1d4a(0x0) = CONST 
    0x1d4d: RETURNDATACOPY v1d4a(0x0), v1d4a(0x0), v1d49
    0x1d4e: v1d4e = RETURNDATASIZE 
    0x1d4f: v1d4f(0x0) = CONST 
    0x1d51: REVERT v1d4f(0x0), v1d4e

    Begin block 0x1d52
    prev=[0x1d3e], succ=[0x1d64, 0x1d68]
    =================================
    0x1d57: v1d57(0x40) = CONST 
    0x1d59: v1d59 = MLOAD v1d57(0x40)
    0x1d5a: v1d5a = RETURNDATASIZE 
    0x1d5b: v1d5b(0x20) = CONST 
    0x1d5e: v1d5e = LT v1d5a, v1d5b(0x20)
    0x1d5f: v1d5f = ISZERO v1d5e
    0x1d60: v1d60(0x1d68) = CONST 
    0x1d63: JUMPI v1d60(0x1d68), v1d5f

    Begin block 0x1d64
    prev=[0x1d52], succ=[]
    =================================
    0x1d64: v1d64(0x0) = CONST 
    0x1d67: REVERT v1d64(0x0), v1d64(0x0)

    Begin block 0x1d68
    prev=[0x1d52], succ=[0xa9a]
    =================================
    0x1d6a: v1d6a = ADD v1d59, v1d5a
    0x1d6e: v1d6e = MLOAD v1d59
    0x1d70: v1d70(0x20) = CONST 
    0x1d72: v1d72 = ADD v1d70(0x20), v1d59
    0x1d80: JUMP va5d(0xa9a)

    Begin block 0xa9a
    prev=[0x1d68], succ=[]
    =================================
    0xa9b: va9b(0x40) = CONST 
    0xa9d: va9d = MLOAD va9b(0x40)
    0xaa0: vaa0 = ISZERO v1d6e
    0xaa1: vaa1 = ISZERO vaa0
    0xaa2: vaa2 = ISZERO vaa1
    0xaa3: vaa3 = ISZERO vaa2
    0xaa5: MSTORE va9d, vaa3
    0xaa6: vaa6(0x20) = CONST 
    0xaa8: vaa8 = ADD vaa6(0x20), va9d
    0xaac: vaac(0x40) = CONST 
    0xaae: vaae = MLOAD vaac(0x40)
    0xab1: vab1 = SUB vaa8, vaae
    0xab3: RETURN vaae, vab1

}

function allowance(address,address)() public {
    Begin block 0xab4
    prev=[], succ=[0xabc, 0xac0]
    =================================
    0xab5: vab5 = CALLVALUE 
    0xab7: vab7 = ISZERO vab5
    0xab8: vab8(0xac0) = CONST 
    0xabb: JUMPI vab8(0xac0), vab7

    Begin block 0xabc
    prev=[0xab4], succ=[]
    =================================
    0xabc: vabc(0x0) = CONST 
    0xabf: REVERT vabc(0x0), vabc(0x0)

    Begin block 0xac0
    prev=[0xab4], succ=[0x1d81]
    =================================
    0xac2: vac2(0xb15) = CONST 
    0xac5: vac5(0x4) = CONST 
    0xac8: vac8 = CALLDATASIZE 
    0xac9: vac9 = SUB vac8, vac5(0x4)
    0xacb: vacb = ADD vac5(0x4), vac9
    0xacf: vacf = CALLDATALOAD vac5(0x4)
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae5: vae5 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), vacf
    0xae7: vae7(0x20) = CONST 
    0xae9: vae9(0x24) = ADD vae7(0x20), vac5(0x4)
    0xaef: vaef = CALLDATALOAD vae9(0x24)
    0xaf0: vaf0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb05: vb05 = AND vaf0(0xffffffffffffffffffffffffffffffffffffffff), vaef
    0xb07: vb07(0x20) = CONST 
    0xb09: vb09(0x44) = ADD vb07(0x20), vae9(0x24)
    0xb11: vb11(0x1d81) = CONST 
    0xb14: JUMP vb11(0x1d81)

    Begin block 0x1d81
    prev=[0xac0], succ=[0xb15]
    =================================
    0x1d82: v1d82(0x0) = CONST 
    0x1d84: v1d84(0xb) = CONST 
    0x1d86: v1d86(0x0) = CONST 
    0x1d89: v1d89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d9e: v1d9e = AND v1d89(0xffffffffffffffffffffffffffffffffffffffff), vae5
    0x1d9f: v1d9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1db4: v1db4 = AND v1d9f(0xffffffffffffffffffffffffffffffffffffffff), v1d9e
    0x1db6: MSTORE v1d86(0x0), v1db4
    0x1db7: v1db7(0x20) = CONST 
    0x1db9: v1db9(0x20) = ADD v1db7(0x20), v1d86(0x0)
    0x1dbc: MSTORE v1db9(0x20), v1d84(0xb)
    0x1dbd: v1dbd(0x20) = CONST 
    0x1dbf: v1dbf(0x40) = ADD v1dbd(0x20), v1db9(0x20)
    0x1dc0: v1dc0(0x0) = CONST 
    0x1dc2: v1dc2 = SHA3 v1dc0(0x0), v1dbf(0x40)
    0x1dc3: v1dc3(0x0) = CONST 
    0x1dc6: v1dc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ddb: v1ddb = AND v1dc6(0xffffffffffffffffffffffffffffffffffffffff), vb05
    0x1ddc: v1ddc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1df1: v1df1 = AND v1ddc(0xffffffffffffffffffffffffffffffffffffffff), v1ddb
    0x1df3: MSTORE v1dc3(0x0), v1df1
    0x1df4: v1df4(0x20) = CONST 
    0x1df6: v1df6(0x20) = ADD v1df4(0x20), v1dc3(0x0)
    0x1df9: MSTORE v1df6(0x20), v1dc2
    0x1dfa: v1dfa(0x20) = CONST 
    0x1dfc: v1dfc(0x40) = ADD v1dfa(0x20), v1df6(0x20)
    0x1dfd: v1dfd(0x0) = CONST 
    0x1dff: v1dff = SHA3 v1dfd(0x0), v1dfc(0x40)
    0x1e00: v1e00 = SLOAD v1dff
    0x1e07: JUMP vac2(0xb15)

    Begin block 0xb15
    prev=[0x1d81], succ=[]
    =================================
    0xb16: vb16(0x40) = CONST 
    0xb18: vb18 = MLOAD vb16(0x40)
    0xb1c: MSTORE vb18, v1e00
    0xb1d: vb1d(0x20) = CONST 
    0xb1f: vb1f = ADD vb1d(0x20), vb18
    0xb23: vb23(0x40) = CONST 
    0xb25: vb25 = MLOAD vb23(0x40)
    0xb28: vb28 = SUB vb1f, vb25
    0xb2a: RETURN vb25, vb28

}

function transferOwnership(address)() public {
    Begin block 0xb2b
    prev=[], succ=[0xb33, 0xb37]
    =================================
    0xb2c: vb2c = CALLVALUE 
    0xb2e: vb2e = ISZERO vb2c
    0xb2f: vb2f(0xb37) = CONST 
    0xb32: JUMPI vb2f(0xb37), vb2e

    Begin block 0xb33
    prev=[0xb2b], succ=[]
    =================================
    0xb33: vb33(0x0) = CONST 
    0xb36: REVERT vb33(0x0), vb33(0x0)

    Begin block 0xb37
    prev=[0xb2b], succ=[0x1e08]
    =================================
    0xb39: vb39(0xb6c) = CONST 
    0xb3c: vb3c(0x4) = CONST 
    0xb3f: vb3f = CALLDATASIZE 
    0xb40: vb40 = SUB vb3f, vb3c(0x4)
    0xb42: vb42 = ADD vb3c(0x4), vb40
    0xb46: vb46 = CALLDATALOAD vb3c(0x4)
    0xb47: vb47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5c: vb5c = AND vb47(0xffffffffffffffffffffffffffffffffffffffff), vb46
    0xb5e: vb5e(0x20) = CONST 
    0xb60: vb60(0x24) = ADD vb5e(0x20), vb3c(0x4)
    0xb68: vb68(0x1e08) = CONST 
    0xb6b: JUMP vb68(0x1e08)

    Begin block 0x1e08
    prev=[0xb37], succ=[0x1e5f, 0x1e63]
    =================================
    0x1e09: v1e09(0x0) = CONST 
    0x1e0d: v1e0d = SLOAD v1e09(0x0)
    0x1e0f: v1e0f(0x100) = CONST 
    0x1e12: v1e12(0x1) = EXP v1e0f(0x100), v1e09(0x0)
    0x1e14: v1e14 = DIV v1e0d, v1e12(0x1)
    0x1e15: v1e15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e2a: v1e2a = AND v1e15(0xffffffffffffffffffffffffffffffffffffffff), v1e14
    0x1e2b: v1e2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e40: v1e40 = AND v1e2b(0xffffffffffffffffffffffffffffffffffffffff), v1e2a
    0x1e41: v1e41 = CALLER 
    0x1e42: v1e42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e57: v1e57 = AND v1e42(0xffffffffffffffffffffffffffffffffffffffff), v1e41
    0x1e58: v1e58 = EQ v1e57, v1e40
    0x1e59: v1e59 = ISZERO v1e58
    0x1e5a: v1e5a = ISZERO v1e59
    0x1e5b: v1e5b(0x1e63) = CONST 
    0x1e5e: JUMPI v1e5b(0x1e63), v1e5a

    Begin block 0x1e5f
    prev=[0x1e08], succ=[]
    =================================
    0x1e5f: v1e5f(0x0) = CONST 
    0x1e62: REVERT v1e5f(0x0), v1e5f(0x0)

    Begin block 0x1e63
    prev=[0x1e08], succ=[0xb6c]
    =================================
    0x1e65: v1e65(0x1) = CONST 
    0x1e67: v1e67(0x0) = CONST 
    0x1e69: v1e69(0x100) = CONST 
    0x1e6c: v1e6c(0x1) = EXP v1e69(0x100), v1e67(0x0)
    0x1e6e: v1e6e = SLOAD v1e65(0x1)
    0x1e70: v1e70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e85: v1e85(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1e70(0xffffffffffffffffffffffffffffffffffffffff), v1e6c(0x1)
    0x1e86: v1e86(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1e85(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e87: v1e87 = AND v1e86(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1e6e
    0x1e8a: v1e8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e9f: v1e9f = AND v1e8a(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0x1ea0: v1ea0 = MUL v1e9f, v1e6c(0x1)
    0x1ea1: v1ea1 = OR v1ea0, v1e87
    0x1ea3: SSTORE v1e65(0x1), v1ea1
    0x1ea6: JUMP vb39(0xb6c)

    Begin block 0xb6c
    prev=[0x1e63], succ=[]
    =================================
    0xb6d: STOP 

}

function 0xb6e(vb6earg0, vb6earg1, vb6earg2) private {
    Begin block 0xb6e
    prev=[], succ=[0xb7b, 0xb83]
    =================================
    0xb6f: vb6f(0x0) = CONST 
    0xb72: vb72(0x0) = CONST 
    0xb75: vb75 = EQ vb6earg1, vb72(0x0)
    0xb76: vb76 = ISZERO vb75
    0xb77: vb77(0xb83) = CONST 
    0xb7a: JUMPI vb77(0xb83), vb76

    Begin block 0xb7b
    prev=[0xb6e], succ=[0x16bc4]
    =================================
    0xb7b: vb7b(0x0) = CONST 
    0xb7f: vb7f(0x16bc4) = CONST 
    0xb82: JUMP vb7f(0x16bc4)

    Begin block 0x16bc4
    prev=[0xb7b], succ=[]
    =================================
    0x16bca: RETURNPRIVATE vb6earg2, vb7b(0x0)

    Begin block 0xb83
    prev=[0xb6e], succ=[0xb93, 0xb94]
    =================================
    0xb86: vb86 = MUL vb6earg1, vb6earg0
    0xb8d: vb8d = ISZERO vb6earg1
    0xb8e: vb8e = ISZERO vb8d
    0xb8f: vb8f(0xb94) = CONST 
    0xb92: JUMPI vb8f(0xb94), vb8e

    Begin block 0xb93
    prev=[0xb83], succ=[]
    =================================
    0xb93: THROW 

    Begin block 0xb94
    prev=[0xb83], succ=[0xb9d, 0xba1]
    =================================
    0xb95: vb95 = DIV vb86, vb6earg1
    0xb96: vb96 = EQ vb95, vb6earg0
    0xb97: vb97 = ISZERO vb96
    0xb98: vb98 = ISZERO vb97
    0xb99: vb99(0xba1) = CONST 
    0xb9c: JUMPI vb99(0xba1), vb98

    Begin block 0xb9d
    prev=[0xb94], succ=[]
    =================================
    0xb9d: vb9d(0x0) = CONST 
    0xba0: REVERT vb9d(0x0), vb9d(0x0)

    Begin block 0xba1
    prev=[0xb94], succ=[0x16cad]
    =================================
    0x79b2: v79b2(0x16cad) = CONST 
    0x79d2: JUMP v79b2(0x16cad)

    Begin block 0x16cad
    prev=[0xba1], succ=[]
    =================================
    0x16cb3: RETURNPRIVATE vb6earg2, vb86

}

function 0xbd6(vbd6arg0, vbd6arg1, vbd6arg2) private {
    Begin block 0xbd6
    prev=[], succ=[0xbe9, 0xbed]
    =================================
    0xbd7: vbd7(0x0) = CONST 
    0xbdc: vbdc = ADD vbd6arg1, vbd6arg0
    0xbe1: vbe1 = LT vbdc, vbd6arg1
    0xbe2: vbe2 = ISZERO vbe1
    0xbe3: vbe3 = ISZERO vbe2
    0xbe4: vbe4 = ISZERO vbe3
    0xbe5: vbe5(0xbed) = CONST 
    0xbe8: JUMPI vbe5(0xbed), vbe4

    Begin block 0xbe9
    prev=[0xbd6], succ=[]
    =================================
    0xbe9: vbe9(0x0) = CONST 
    0xbec: REVERT vbe9(0x0), vbe9(0x0)

    Begin block 0xbed
    prev=[0xbd6], succ=[]
    =================================
    0xbf6: RETURNPRIVATE vbd6arg2, vbdc

}

function 0xbf7(vbf7arg0, vbf7arg1, vbf7arg2) private {
    Begin block 0xbf7
    prev=[], succ=[0xc05, 0xc09]
    =================================
    0xbf8: vbf8(0x0) = CONST 
    0xbfd: vbfd = GT vbf7arg0, vbf7arg1
    0xbfe: vbfe = ISZERO vbfd
    0xbff: vbff = ISZERO vbfe
    0xc00: vc00 = ISZERO vbff
    0xc01: vc01(0xc09) = CONST 
    0xc04: JUMPI vc01(0xc09), vc00

    Begin block 0xc05
    prev=[0xbf7], succ=[]
    =================================
    0xc05: vc05(0x0) = CONST 
    0xc08: REVERT vc05(0x0), vc05(0x0)

    Begin block 0xc09
    prev=[0xbf7], succ=[]
    =================================
    0xc0c: vc0c = SUB vbf7arg1, vbf7arg0
    0xc17: RETURNPRIVATE vbf7arg2, vc0c

}

function 0xcfd(vcfdarg0) private {
    Begin block 0xcfd
    prev=[], succ=[0xd4d, 0x16bea]
    =================================
    0xcfe: vcfe(0x3) = CONST 
    0xd01: vd01 = SLOAD vcfe(0x3)
    0xd02: vd02(0x1) = CONST 
    0xd05: vd05(0x1) = CONST 
    0xd07: vd07 = AND vd05(0x1), vd01
    0xd08: vd08 = ISZERO vd07
    0xd09: vd09(0x100) = CONST 
    0xd0c: vd0c = MUL vd09(0x100), vd08
    0xd0d: vd0d = SUB vd0c, vd02(0x1)
    0xd0e: vd0e = AND vd0d, vd01
    0xd0f: vd0f(0x2) = CONST 
    0xd12: vd12 = DIV vd0e, vd0f(0x2)
    0xd14: vd14(0x1f) = CONST 
    0xd16: vd16 = ADD vd14(0x1f), vd12
    0xd17: vd17(0x20) = CONST 
    0xd1b: vd1b = DIV vd16, vd17(0x20)
    0xd1c: vd1c = MUL vd1b, vd17(0x20)
    0xd1d: vd1d(0x20) = CONST 
    0xd1f: vd1f = ADD vd1d(0x20), vd1c
    0xd20: vd20(0x40) = CONST 
    0xd22: vd22 = MLOAD vd20(0x40)
    0xd25: vd25 = ADD vd22, vd1f
    0xd26: vd26(0x40) = CONST 
    0xd28: MSTORE vd26(0x40), vd25
    0xd2f: MSTORE vd22, vd12
    0xd30: vd30(0x20) = CONST 
    0xd32: vd32 = ADD vd30(0x20), vd22
    0xd35: vd35 = SLOAD vcfe(0x3)
    0xd36: vd36(0x1) = CONST 
    0xd39: vd39(0x1) = CONST 
    0xd3b: vd3b = AND vd39(0x1), vd35
    0xd3c: vd3c = ISZERO vd3b
    0xd3d: vd3d(0x100) = CONST 
    0xd40: vd40 = MUL vd3d(0x100), vd3c
    0xd41: vd41 = SUB vd40, vd36(0x1)
    0xd42: vd42 = AND vd41, vd35
    0xd43: vd43(0x2) = CONST 
    0xd46: vd46 = DIV vd42, vd43(0x2)
    0xd48: vd48 = ISZERO vd46
    0xd49: vd49(0x16bea) = CONST 
    0xd4c: JUMPI vd49(0x16bea), vd48

    Begin block 0xd4d
    prev=[0xcfd], succ=[0xd55, 0xd68]
    =================================
    0xd4e: vd4e(0x1f) = CONST 
    0xd50: vd50 = LT vd4e(0x1f), vd46
    0xd51: vd51(0xd68) = CONST 
    0xd54: JUMPI vd51(0xd68), vd50

    Begin block 0xd55
    prev=[0xd4d], succ=[0x16c11]
    =================================
    0xd55: vd55(0x100) = CONST 
    0xd5a: vd5a = SLOAD vcfe(0x3)
    0xd5b: vd5b = DIV vd5a, vd55(0x100)
    0xd5c: vd5c = MUL vd5b, vd55(0x100)
    0xd5e: MSTORE vd32, vd5c
    0xd60: vd60(0x20) = CONST 
    0xd62: vd62 = ADD vd60(0x20), vd32
    0xd64: vd64(0x16c11) = CONST 
    0xd67: JUMP vd64(0x16c11)

    Begin block 0x16c11
    prev=[0xd55], succ=[]
    =================================
    0x16c18: RETURNPRIVATE vcfdarg0, vd22, vcfdarg0

    Begin block 0xd68
    prev=[0xd4d], succ=[0xd76]
    =================================
    0xd6a: vd6a = ADD vd32, vd46
    0xd6d: vd6d(0x0) = CONST 
    0xd6f: MSTORE vd6d(0x0), vcfe(0x3)
    0xd70: vd70(0x20) = CONST 
    0xd72: vd72(0x0) = CONST 
    0xd74: vd74 = SHA3 vd72(0x0), vd70(0x20)
    0x83b2: v83b2(0xd76) = CONST 
    0x83d2: JUMP v83b2(0xd76)

    Begin block 0xd76
    prev=[0xd68, 0xd76], succ=[0xd76, 0xd8a]
    =================================
    0xd76_0x0: vd76_0 = PHI vd32, vd82
    0xd76_0x1: vd76_1 = PHI vd74, vd7e
    0xd78: vd78 = SLOAD vd76_1
    0xd7a: MSTORE vd76_0, vd78
    0xd7c: vd7c(0x1) = CONST 
    0xd7e: vd7e = ADD vd7c(0x1), vd76_1
    0xd80: vd80(0x20) = CONST 
    0xd82: vd82 = ADD vd80(0x20), vd76_0
    0xd85: vd85 = GT vd6a, vd82
    0xd86: vd86(0xd76) = CONST 
    0xd89: JUMPI vd86(0xd76), vd85

    Begin block 0xd8a
    prev=[0xd76], succ=[0x16cd3]
    =================================
    0xd8c: vd8c = SUB vd82, vd6a
    0xd8d: vd8d(0x1f) = CONST 
    0xd8f: vd8f = AND vd8d(0x1f), vd8c
    0xd91: vd91 = ADD vd6a, vd8f
    0x8db2: v8db2(0x16cd3) = CONST 
    0x8dd2: JUMP v8db2(0x16cd3)

    Begin block 0x16cd3
    prev=[0xd8a], succ=[]
    =================================
    0x16cda: RETURNPRIVATE vcfdarg0, vd22, vcfdarg0

    Begin block 0x16bea
    prev=[0xcfd], succ=[]
    =================================
    0x16bf1: RETURNPRIVATE vcfdarg0, vd22, vcfdarg0

}

function 0xea0(vea0arg0) private {
    Begin block 0xea0
    prev=[], succ=[0xef6]
    =================================
    0xea1: vea1(0x0) = CONST 
    0xea3: vea3(0xef6) = CONST 
    0xea6: vea6(0xa) = CONST 
    0xea8: vea8(0x0) = CONST 
    0xeab: veab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec0: vec0(0x0) = AND veab(0xffffffffffffffffffffffffffffffffffffffff), vea8(0x0)
    0xec1: vec1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed6: ved6(0x0) = AND vec1(0xffffffffffffffffffffffffffffffffffffffff), vec0(0x0)
    0xed8: MSTORE vea8(0x0), ved6(0x0)
    0xed9: ved9(0x20) = CONST 
    0xedb: vedb(0x20) = ADD ved9(0x20), vea8(0x0)
    0xede: MSTORE vedb(0x20), vea6(0xa)
    0xedf: vedf(0x20) = CONST 
    0xee1: vee1(0x40) = ADD vedf(0x20), vedb(0x20)
    0xee2: vee2(0x0) = CONST 
    0xee4: vee4 = SHA3 vee2(0x0), vee1(0x40)
    0xee5: vee5 = SLOAD vee4
    0xee6: vee6(0x5) = CONST 
    0xee8: vee8 = SLOAD vee6(0x5)
    0xee9: vee9(0xbf7) = CONST 
    0xeef: veef(0xffffffff) = CONST 
    0xef4: vef4(0xbf7) = AND veef(0xffffffff), vee9(0xbf7)
    0xef5: vef5_0 = CALLPRIVATE vef4(0xbf7), vee5, vee8, vea3(0xef6)

    Begin block 0xef6
    prev=[0xea0], succ=[]
    =================================
    0xefa: RETURNPRIVATE vea0arg0, vef5_0

}

