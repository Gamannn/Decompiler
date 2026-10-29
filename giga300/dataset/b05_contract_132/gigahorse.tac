// ---- Gigahorse recovered facts ----
// Contract: b05_contract_132
// Public functions (27):
//   CELLS_TO_MAKE_1_SPERM()  [0xee60bfd0]
//   STARTING_SPERM()  [0x2becb6f7]
//   ballSperm(address)  [0x678aae5a]
//   becomeSpermlord()  [0xe6b827a6]
//   buyCells()  [0x5e05e84d]
//   calculateCellBuy(uint256,uint256)  [0xb86c6b7b]
//   calculateCellBuySimple(uint256)  [0xc26875a4]
//   calculateCellSell(uint256)  [0x419469fe]
//   calculateTrade(uint256,uint256,uint256)  [0x229824c4]
//   claimedCells(address)  [0xa7a4ab32]
//   devFee(uint256)  [0x3bc0461a]
//   fallback()  [0x00000000]
//   getBalance()  [0x12065fe0]
//   getCellsSinceLastEvent(address)  [0x365f6e9f]
//   getFreeSperm()  [0x1df73f51]
//   getMyCells()  [0xd33c0a4d]
//   getMySperm()  [0xdc61164d]
//   getSpermlordReq()  [0xb7020c63]
//   initialized()  [0x158ef93e]
//   lastEvent(address)  [0x4bac9d0f]
//   makeSperm(address)  [0x991bb09]
//   marketCells()  [0xe56a9973]
//   referrals(address)  [0x9ca423b3]
//   seedMarket(uint256)  [0x3b653755]
//   sellCells()  [0x8fb25f82]
//   spermlordAddress()  [0xe309f318]
//   spermlordReq()  [0x2643fc13]
// Storage (12 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x4, bytes 1-20, width 20 bytes (address-sized)   [stor0x4_1_20]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
// Access-guarded functions (3):
//   becomeSpermlord() guarded by 0x6
//   becomeSpermlord() guarded by stor0x4_1_20 [owner/access-guarded]
//   getFreeSperm() guarded by 0x6
//   makeSperm(address) guarded by 0x9
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x23b0c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x12d0c: v12d0c(0x23b0c) = CONST 
    0x12d2c: JUMPI v12d0c(0x23b0c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2450c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x991bb09) = CONST 
    0x3c: v3c = EQ v37(0x991bb09), v35
    0x1370c: v1370c(0x2450c) = CONST 
    0x1372c: JUMPI v1370c(0x2450c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x24f0c]
    =================================
    0x42: v42(0x12065fe0) = CONST 
    0x47: v47 = EQ v42(0x12065fe0), v35
    0x1410c: v1410c(0x24f0c) = CONST 
    0x1412c: JUMPI v1410c(0x24f0c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x2590c]
    =================================
    0x4d: v4d(0x158ef93e) = CONST 
    0x52: v52 = EQ v4d(0x158ef93e), v35
    0x14b0c: v14b0c(0x2590c) = CONST 
    0x14b2c: JUMPI v14b0c(0x2590c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x2630c]
    =================================
    0x58: v58(0x1df73f51) = CONST 
    0x5d: v5d = EQ v58(0x1df73f51), v35
    0x1550c: v1550c(0x2630c) = CONST 
    0x1552c: JUMPI v1550c(0x2630c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x26d0c]
    =================================
    0x63: v63(0x229824c4) = CONST 
    0x68: v68 = EQ v63(0x229824c4), v35
    0x15f0c: v15f0c(0x26d0c) = CONST 
    0x15f2c: JUMPI v15f0c(0x26d0c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x2770c]
    =================================
    0x6e: v6e(0x2643fc13) = CONST 
    0x73: v73 = EQ v6e(0x2643fc13), v35
    0x1690c: v1690c(0x2770c) = CONST 
    0x1692c: JUMPI v1690c(0x2770c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x2810c]
    =================================
    0x79: v79(0x2becb6f7) = CONST 
    0x7e: v7e = EQ v79(0x2becb6f7), v35
    0x1730c: v1730c(0x2810c) = CONST 
    0x1732c: JUMPI v1730c(0x2810c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x28b0c]
    =================================
    0x84: v84(0x365f6e9f) = CONST 
    0x89: v89 = EQ v84(0x365f6e9f), v35
    0x17d0c: v17d0c(0x28b0c) = CONST 
    0x17d2c: JUMPI v17d0c(0x28b0c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x2950c]
    =================================
    0x8f: v8f(0x3b653755) = CONST 
    0x94: v94 = EQ v8f(0x3b653755), v35
    0x1870c: v1870c(0x2950c) = CONST 
    0x1872c: JUMPI v1870c(0x2950c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x29f0c]
    =================================
    0x9a: v9a(0x3bc0461a) = CONST 
    0x9f: v9f = EQ v9a(0x3bc0461a), v35
    0x1910c: v1910c(0x29f0c) = CONST 
    0x1912c: JUMPI v1910c(0x29f0c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x2a90c]
    =================================
    0xa5: va5(0x419469fe) = CONST 
    0xaa: vaa = EQ va5(0x419469fe), v35
    0x19b0c: v19b0c(0x2a90c) = CONST 
    0x19b2c: JUMPI v19b0c(0x2a90c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2b30c]
    =================================
    0xb0: vb0(0x4bac9d0f) = CONST 
    0xb5: vb5 = EQ vb0(0x4bac9d0f), v35
    0x1a50c: v1a50c(0x2b30c) = CONST 
    0x1a52c: JUMPI v1a50c(0x2b30c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2bd0c]
    =================================
    0xbb: vbb(0x5e05e84d) = CONST 
    0xc0: vc0 = EQ vbb(0x5e05e84d), v35
    0x1af0c: v1af0c(0x2bd0c) = CONST 
    0x1af2c: JUMPI v1af0c(0x2bd0c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x2c70c]
    =================================
    0xc6: vc6(0x678aae5a) = CONST 
    0xcb: vcb = EQ vc6(0x678aae5a), v35
    0x1b90c: v1b90c(0x2c70c) = CONST 
    0x1b92c: JUMPI v1b90c(0x2c70c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2d10c]
    =================================
    0xd1: vd1(0x8fb25f82) = CONST 
    0xd6: vd6 = EQ vd1(0x8fb25f82), v35
    0x1c30c: v1c30c(0x2d10c) = CONST 
    0x1c32c: JUMPI v1c30c(0x2d10c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x2db0c]
    =================================
    0xdc: vdc(0x9ca423b3) = CONST 
    0xe1: ve1 = EQ vdc(0x9ca423b3), v35
    0x1cd0c: v1cd0c(0x2db0c) = CONST 
    0x1cd2c: JUMPI v1cd0c(0x2db0c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2e50c]
    =================================
    0xe7: ve7(0xa7a4ab32) = CONST 
    0xec: vec = EQ ve7(0xa7a4ab32), v35
    0x1d70c: v1d70c(0x2e50c) = CONST 
    0x1d72c: JUMPI v1d70c(0x2e50c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2ef0c]
    =================================
    0xf2: vf2(0xb7020c63) = CONST 
    0xf7: vf7 = EQ vf2(0xb7020c63), v35
    0x1e10c: v1e10c(0x2ef0c) = CONST 
    0x1e12c: JUMPI v1e10c(0x2ef0c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x2f90c]
    =================================
    0xfd: vfd(0xb86c6b7b) = CONST 
    0x102: v102 = EQ vfd(0xb86c6b7b), v35
    0x1eb0c: v1eb0c(0x2f90c) = CONST 
    0x1eb2c: JUMPI v1eb0c(0x2f90c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x3030c]
    =================================
    0x108: v108(0xc26875a4) = CONST 
    0x10d: v10d = EQ v108(0xc26875a4), v35
    0x1f50c: v1f50c(0x3030c) = CONST 
    0x1f52c: JUMPI v1f50c(0x3030c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x30d0c]
    =================================
    0x113: v113(0xd33c0a4d) = CONST 
    0x118: v118 = EQ v113(0xd33c0a4d), v35
    0x1ff0c: v1ff0c(0x30d0c) = CONST 
    0x1ff2c: JUMPI v1ff0c(0x30d0c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x3170c]
    =================================
    0x11e: v11e(0xdc61164d) = CONST 
    0x123: v123 = EQ v11e(0xdc61164d), v35
    0x2090c: v2090c(0x3170c) = CONST 
    0x2092c: JUMPI v2090c(0x3170c), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x3210c]
    =================================
    0x129: v129(0xe309f318) = CONST 
    0x12e: v12e = EQ v129(0xe309f318), v35
    0x2130c: v2130c(0x3210c) = CONST 
    0x2132c: JUMPI v2130c(0x3210c), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x32b0c]
    =================================
    0x134: v134(0xe56a9973) = CONST 
    0x139: v139 = EQ v134(0xe56a9973), v35
    0x21d0c: v21d0c(0x32b0c) = CONST 
    0x21d2c: JUMPI v21d0c(0x32b0c), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x3350c]
    =================================
    0x13f: v13f(0xe6b827a6) = CONST 
    0x144: v144 = EQ v13f(0xe6b827a6), v35
    0x2270c: v2270c(0x3350c) = CONST 
    0x2272c: JUMPI v2270c(0x3350c), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x23b0c, 0x33f0c]
    =================================
    0x14a: v14a(0xee60bfd0) = CONST 
    0x14f: v14f = EQ v14a(0xee60bfd0), v35
    0x2310c: v2310c(0x33f0c) = CONST 
    0x2312c: JUMPI v2310c(0x33f0c), v14f

    Begin block 0x23b0c
    prev=[0x0, 0x149], succ=[]
    =================================
    0x23b2c: v23b2c(0x154) = CONST 
    0x23b4c: CALLPRIVATE v23b2c(0x154)

    Begin block 0x33f0c
    prev=[0x149], succ=[]
    =================================
    0x33f2c: v33f2c(0x6f3) = CONST 
    0x33f4c: CALLPRIVATE v33f2c(0x6f3)

    Begin block 0x3350c
    prev=[0x13e], succ=[]
    =================================
    0x3352c: v3352c(0x6dc) = CONST 
    0x3354c: CALLPRIVATE v3352c(0x6dc)

    Begin block 0x32b0c
    prev=[0x133], succ=[]
    =================================
    0x32b2c: v32b2c(0x6b1) = CONST 
    0x32b4c: CALLPRIVATE v32b2c(0x6b1)

    Begin block 0x3210c
    prev=[0x128], succ=[]
    =================================
    0x3212c: v3212c(0x65a) = CONST 
    0x3214c: CALLPRIVATE v3212c(0x65a)

    Begin block 0x3170c
    prev=[0x11d], succ=[]
    =================================
    0x3172c: v3172c(0x62f) = CONST 
    0x3174c: CALLPRIVATE v3172c(0x62f)

    Begin block 0x30d0c
    prev=[0x112], succ=[]
    =================================
    0x30d2c: v30d2c(0x604) = CONST 
    0x30d4c: CALLPRIVATE v30d2c(0x604)

    Begin block 0x3030c
    prev=[0x107], succ=[]
    =================================
    0x3032c: v3032c(0x5c3) = CONST 
    0x3034c: CALLPRIVATE v3032c(0x5c3)

    Begin block 0x2f90c
    prev=[0xfc], succ=[]
    =================================
    0x2f92c: v2f92c(0x578) = CONST 
    0x2f94c: CALLPRIVATE v2f92c(0x578)

    Begin block 0x2ef0c
    prev=[0xf1], succ=[]
    =================================
    0x2ef2c: v2ef2c(0x54d) = CONST 
    0x2ef4c: CALLPRIVATE v2ef2c(0x54d)

    Begin block 0x2e50c
    prev=[0xe6], succ=[]
    =================================
    0x2e52c: v2e52c(0x4f6) = CONST 
    0x2e54c: CALLPRIVATE v2e52c(0x4f6)

    Begin block 0x2db0c
    prev=[0xdb], succ=[]
    =================================
    0x2db2c: v2db2c(0x473) = CONST 
    0x2db4c: CALLPRIVATE v2db2c(0x473)

    Begin block 0x2d10c
    prev=[0xd0], succ=[]
    =================================
    0x2d12c: v2d12c(0x45c) = CONST 
    0x2d14c: CALLPRIVATE v2d12c(0x45c)

    Begin block 0x2c70c
    prev=[0xc5], succ=[]
    =================================
    0x2c72c: v2c72c(0x405) = CONST 
    0x2c74c: CALLPRIVATE v2c72c(0x405)

    Begin block 0x2bd0c
    prev=[0xba], succ=[]
    =================================
    0x2bd2c: v2bd2c(0x3fb) = CONST 
    0x2bd4c: CALLPRIVATE v2bd2c(0x3fb)

    Begin block 0x2b30c
    prev=[0xaf], succ=[]
    =================================
    0x2b32c: v2b32c(0x3a4) = CONST 
    0x2b34c: CALLPRIVATE v2b32c(0x3a4)

    Begin block 0x2a90c
    prev=[0xa4], succ=[]
    =================================
    0x2a92c: v2a92c(0x363) = CONST 
    0x2a94c: CALLPRIVATE v2a92c(0x363)

    Begin block 0x29f0c
    prev=[0x99], succ=[]
    =================================
    0x29f2c: v29f2c(0x322) = CONST 
    0x29f4c: CALLPRIVATE v29f2c(0x322)

    Begin block 0x2950c
    prev=[0x8e], succ=[]
    =================================
    0x2952c: v2952c(0x302) = CONST 
    0x2954c: CALLPRIVATE v2952c(0x302)

    Begin block 0x28b0c
    prev=[0x83], succ=[]
    =================================
    0x28b2c: v28b2c(0x2ab) = CONST 
    0x28b4c: CALLPRIVATE v28b2c(0x2ab)

    Begin block 0x2810c
    prev=[0x78], succ=[]
    =================================
    0x2812c: v2812c(0x280) = CONST 
    0x2814c: CALLPRIVATE v2812c(0x280)

    Begin block 0x2770c
    prev=[0x6d], succ=[]
    =================================
    0x2772c: v2772c(0x255) = CONST 
    0x2774c: CALLPRIVATE v2772c(0x255)

    Begin block 0x26d0c
    prev=[0x62], succ=[]
    =================================
    0x26d2c: v26d2c(0x200) = CONST 
    0x26d4c: CALLPRIVATE v26d2c(0x200)

    Begin block 0x2630c
    prev=[0x57], succ=[]
    =================================
    0x2632c: v2632c(0x1f6) = CONST 
    0x2634c: CALLPRIVATE v2632c(0x1f6)

    Begin block 0x2590c
    prev=[0x4c], succ=[]
    =================================
    0x2592c: v2592c(0x1c7) = CONST 
    0x2594c: CALLPRIVATE v2592c(0x1c7)

    Begin block 0x24f0c
    prev=[0x41], succ=[]
    =================================
    0x24f2c: v24f2c(0x19c) = CONST 
    0x24f4c: CALLPRIVATE v24f2c(0x19c)

    Begin block 0x2450c
    prev=[0xd], succ=[]
    =================================
    0x2452c: v2452c(0x159) = CONST 
    0x2454c: CALLPRIVATE v2452c(0x159)

}

function 0x102e(v102earg0) private {
    Begin block 0x102e
    prev=[], succ=[0x104a, 0x104e]
    =================================
    0x102f: v102f(0x0) = CONST 
    0x1032: v1032(0x0) = CONST 
    0x1034: v1034(0x4) = CONST 
    0x1036: v1036(0x0) = CONST 
    0x1039: v1039 = SLOAD v1034(0x4)
    0x103b: v103b(0x100) = CONST 
    0x103e: v103e(0x1) = EXP v103b(0x100), v1036(0x0)
    0x1040: v1040 = DIV v1039, v103e(0x1)
    0x1041: v1041(0xff) = CONST 
    0x1043: v1043 = AND v1041(0xff), v1040
    0x1044: v1044 = ISZERO v1043
    0x1045: v1045 = ISZERO v1044
    0x1046: v1046(0x104e) = CONST 
    0x1049: JUMPI v1046(0x104e), v1045

    Begin block 0x104a
    prev=[0x102e], succ=[]
    =================================
    0x104a: v104a(0x0) = CONST 
    0x104d: REVERT v104a(0x0), v104a(0x0)

    Begin block 0x104e
    prev=[0x102e], succ=[0x1056]
    =================================
    0x104f: v104f(0x1056) = CONST 
    0x1052: v1052(0x12f4) = CONST 
    0x1055: v1055_0 = CALLPRIVATE v1052(0x12f4), v104f(0x1056)

    Begin block 0x1056
    prev=[0x104e], succ=[0x1061]
    =================================
    0x1059: v1059(0x1061) = CONST 
    0x105d: v105d(0xe74) = CONST 
    0x1060: v1060_0 = CALLPRIVATE v105d(0xe74), v1055_0, v1059(0x1061)

    Begin block 0x1061
    prev=[0x1056], succ=[0x106c]
    =================================
    0x1064: v1064(0x106c) = CONST 
    0x1068: v1068(0xe56) = CONST 
    0x106b: v106b_0 = CALLPRIVATE v1068(0xe56), v1060_0, v1064(0x106c)

    Begin block 0x106c
    prev=[0x1061], succ=[0x10bb]
    =================================
    0x106f: v106f(0x10c2) = CONST 
    0x1072: v1072(0x10bb) = CONST 
    0x1075: v1075(0x6) = CONST 
    0x1077: v1077(0x0) = CONST 
    0x1079: v1079 = CALLER 
    0x107a: v107a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108f: v108f = AND v107a(0xffffffffffffffffffffffffffffffffffffffff), v1079
    0x1090: v1090(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a5: v10a5 = AND v1090(0xffffffffffffffffffffffffffffffffffffffff), v108f
    0x10a7: MSTORE v1077(0x0), v10a5
    0x10a8: v10a8(0x20) = CONST 
    0x10aa: v10aa(0x20) = ADD v10a8(0x20), v1077(0x0)
    0x10ad: MSTORE v10aa(0x20), v1075(0x6)
    0x10ae: v10ae(0x20) = CONST 
    0x10b0: v10b0(0x40) = ADD v10ae(0x20), v10aa(0x20)
    0x10b1: v10b1(0x0) = CONST 
    0x10b3: v10b3 = SHA3 v10b1(0x0), v10b0(0x40)
    0x10b4: v10b4 = SLOAD v10b3
    0x10b5: v10b5(0x3) = CONST 
    0x10b7: v10b7(0x15a4) = CONST 
    0x10ba: v10ba_0 = CALLPRIVATE v10b7(0x15a4), v10b5(0x3), v10b4, v1072(0x10bb)

    Begin block 0x10bb
    prev=[0x106c], succ=[0x10c2]
    =================================
    0x10bc: v10bc(0x2) = CONST 
    0x10be: v10be(0x15dd) = CONST 
    0x10c1: v10c1_0 = CALLPRIVATE v10be(0x15dd), v10bc(0x2), v10ba_0, v106f(0x10c2)

    Begin block 0x10c2
    prev=[0x10bb], succ=[0x119a]
    =================================
    0x10c3: v10c3(0x6) = CONST 
    0x10c5: v10c5(0x0) = CONST 
    0x10c7: v10c7 = CALLER 
    0x10c8: v10c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10dd: v10dd = AND v10c8(0xffffffffffffffffffffffffffffffffffffffff), v10c7
    0x10de: v10de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f3: v10f3 = AND v10de(0xffffffffffffffffffffffffffffffffffffffff), v10dd
    0x10f5: MSTORE v10c5(0x0), v10f3
    0x10f6: v10f6(0x20) = CONST 
    0x10f8: v10f8(0x20) = ADD v10f6(0x20), v10c5(0x0)
    0x10fb: MSTORE v10f8(0x20), v10c3(0x6)
    0x10fc: v10fc(0x20) = CONST 
    0x10fe: v10fe(0x40) = ADD v10fc(0x20), v10f8(0x20)
    0x10ff: v10ff(0x0) = CONST 
    0x1101: v1101 = SHA3 v10ff(0x0), v10fe(0x40)
    0x1104: SSTORE v1101, v10c1_0
    0x1106: v1106(0x0) = CONST 
    0x1108: v1108(0x7) = CONST 
    0x110a: v110a(0x0) = CONST 
    0x110c: v110c = CALLER 
    0x110d: v110d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1122: v1122 = AND v110d(0xffffffffffffffffffffffffffffffffffffffff), v110c
    0x1123: v1123(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1138: v1138 = AND v1123(0xffffffffffffffffffffffffffffffffffffffff), v1122
    0x113a: MSTORE v110a(0x0), v1138
    0x113b: v113b(0x20) = CONST 
    0x113d: v113d(0x20) = ADD v113b(0x20), v110a(0x0)
    0x1140: MSTORE v113d(0x20), v1108(0x7)
    0x1141: v1141(0x20) = CONST 
    0x1143: v1143(0x40) = ADD v1141(0x20), v113d(0x20)
    0x1144: v1144(0x0) = CONST 
    0x1146: v1146 = SHA3 v1144(0x0), v1143(0x40)
    0x1149: SSTORE v1146, v1106(0x0)
    0x114b: v114b = TIMESTAMP 
    0x114c: v114c(0x8) = CONST 
    0x114e: v114e(0x0) = CONST 
    0x1150: v1150 = CALLER 
    0x1151: v1151(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1166: v1166 = AND v1151(0xffffffffffffffffffffffffffffffffffffffff), v1150
    0x1167: v1167(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117c: v117c = AND v1167(0xffffffffffffffffffffffffffffffffffffffff), v1166
    0x117e: MSTORE v114e(0x0), v117c
    0x117f: v117f(0x20) = CONST 
    0x1181: v1181(0x20) = ADD v117f(0x20), v114e(0x0)
    0x1184: MSTORE v1181(0x20), v114c(0x8)
    0x1185: v1185(0x20) = CONST 
    0x1187: v1187(0x40) = ADD v1185(0x20), v1181(0x20)
    0x1188: v1188(0x0) = CONST 
    0x118a: v118a = SHA3 v1188(0x0), v1187(0x40)
    0x118d: SSTORE v118a, v114b
    0x118f: v118f(0x119a) = CONST 
    0x1192: v1192(0xa) = CONST 
    0x1194: v1194 = SLOAD v1192(0xa)
    0x1196: v1196(0x15bf) = CONST 
    0x1199: v1199_0 = CALLPRIVATE v1196(0x15bf), v1055_0, v1194, v118f(0x119a)

    Begin block 0x119a
    prev=[0x10c2], succ=[0x11ff, 0x1208]
    =================================
    0x119b: v119b(0xa) = CONST 
    0x119f: SSTORE v119b(0xa), v1199_0
    0x11a1: v11a1(0x4) = CONST 
    0x11a3: v11a3(0x1) = CONST 
    0x11a6: v11a6 = SLOAD v11a1(0x4)
    0x11a8: v11a8(0x100) = CONST 
    0x11ab: v11ab(0x100) = EXP v11a8(0x100), v11a3(0x1)
    0x11ad: v11ad = DIV v11a6, v11ab(0x100)
    0x11ae: v11ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c3: v11c3 = AND v11ae(0xffffffffffffffffffffffffffffffffffffffff), v11ad
    0x11c4: v11c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d9: v11d9 = AND v11c4(0xffffffffffffffffffffffffffffffffffffffff), v11c3
    0x11da: v11da(0x8fc) = CONST 
    0x11e0: v11e0 = ISZERO v106b_0
    0x11e1: v11e1 = MUL v11e0, v11da(0x8fc)
    0x11e3: v11e3(0x40) = CONST 
    0x11e5: v11e5 = MLOAD v11e3(0x40)
    0x11e6: v11e6(0x0) = CONST 
    0x11e8: v11e8(0x40) = CONST 
    0x11ea: v11ea = MLOAD v11e8(0x40)
    0x11ed: v11ed = SUB v11e5, v11ea
    0x11f2: v11f2 = CALL v11e1, v11d9, v106b_0, v11ea, v11ed, v11ea, v11e6(0x0)
    0x11f8: v11f8 = ISZERO v11f2
    0x11fa: v11fa = ISZERO v11f8
    0x11fb: v11fb(0x1208) = CONST 
    0x11fe: JUMPI v11fb(0x1208), v11fa

    Begin block 0x11ff
    prev=[0x119a], succ=[]
    =================================
    0x11ff: v11ff = RETURNDATASIZE 
    0x1200: v1200(0x0) = CONST 
    0x1203: RETURNDATACOPY v1200(0x0), v1200(0x0), v11ff
    0x1204: v1204 = RETURNDATASIZE 
    0x1205: v1205(0x0) = CONST 
    0x1207: REVERT v1205(0x0), v1204

    Begin block 0x1208
    prev=[0x119a], succ=[0x122d]
    =================================
    0x120a: v120a = CALLER 
    0x120b: v120b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1220: v1220 = AND v120b(0xffffffffffffffffffffffffffffffffffffffff), v120a
    0x1221: v1221(0x8fc) = CONST 
    0x1224: v1224(0x122d) = CONST 
    0x1229: v1229(0x1618) = CONST 
    0x122c: v122c_0 = CALLPRIVATE v1229(0x1618), v106b_0, v1060_0, v1224(0x122d)

    Begin block 0x122d
    prev=[0x1208], succ=[0x124f, 0x1258]
    =================================
    0x1230: v1230 = ISZERO v122c_0
    0x1231: v1231 = MUL v1230, v1221(0x8fc)
    0x1233: v1233(0x40) = CONST 
    0x1235: v1235 = MLOAD v1233(0x40)
    0x1236: v1236(0x0) = CONST 
    0x1238: v1238(0x40) = CONST 
    0x123a: v123a = MLOAD v1238(0x40)
    0x123d: v123d = SUB v1235, v123a
    0x1242: v1242 = CALL v1231, v1220, v122c_0, v123a, v123d, v123a, v1236(0x0)
    0x1248: v1248 = ISZERO v1242
    0x124a: v124a = ISZERO v1248
    0x124b: v124b(0x1258) = CONST 
    0x124e: JUMPI v124b(0x1258), v124a

    Begin block 0x124f
    prev=[0x122d], succ=[]
    =================================
    0x124f: v124f = RETURNDATASIZE 
    0x1250: v1250(0x0) = CONST 
    0x1253: RETURNDATACOPY v1250(0x0), v1250(0x0), v124f
    0x1254: v1254 = RETURNDATASIZE 
    0x1255: v1255(0x0) = CONST 
    0x1257: REVERT v1255(0x0), v1254

    Begin block 0x1258
    prev=[0x122d], succ=[]
    =================================
    0x125d: RETURNPRIVATE v102earg0

}

function 0x12b3(v12b3arg0, v12b3arg1, v12b3arg2) private {
    Begin block 0x12b3
    prev=[], succ=[0x12c2]
    =================================
    0x12b4: v12b4(0x0) = CONST 
    0x12b6: v12b6(0x12c2) = CONST 
    0x12bb: v12bb(0xa) = CONST 
    0x12bd: v12bd = SLOAD v12bb(0xa)
    0x12be: v12be(0xd17) = CONST 
    0x12c1: v12c1_0 = CALLPRIVATE v12be(0xd17), v12bd, v12b3arg0, v12b3arg1, v12b6(0x12c2)

    Begin block 0x12c2
    prev=[0x12b3], succ=[]
    =================================
    0x12c9: RETURNPRIVATE v12b3arg2, v12c1_0

}

function 0x12ca(v12caarg0, v12caarg1) private {
    Begin block 0x12ca
    prev=[], succ=[0x12ed]
    =================================
    0x12cb: v12cb(0x0) = CONST 
    0x12cd: v12cd(0x12ed) = CONST 
    0x12d1: v12d1 = ADDRESS 
    0x12d2: v12d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e7: v12e7 = AND v12d2(0xffffffffffffffffffffffffffffffffffffffff), v12d1
    0x12e8: v12e8 = BALANCE v12e7
    0x12e9: v12e9(0x12b3) = CONST 
    0x12ec: v12ec_0 = CALLPRIVATE v12e9(0x12b3), v12e8, v12caarg0, v12cd(0x12ed)

    Begin block 0x12ed
    prev=[0x12ca], succ=[]
    =================================
    0x12f3: RETURNPRIVATE v12caarg1, v12ec_0

}

function 0x12f4(v12f4arg0) private {
    Begin block 0x12f4
    prev=[], succ=[0x1342]
    =================================
    0x12f5: v12f5(0x0) = CONST 
    0x12f7: v12f7(0x1347) = CONST 
    0x12fa: v12fa(0x7) = CONST 
    0x12fc: v12fc(0x0) = CONST 
    0x12fe: v12fe = CALLER 
    0x12ff: v12ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1314: v1314 = AND v12ff(0xffffffffffffffffffffffffffffffffffffffff), v12fe
    0x1315: v1315(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x132a: v132a = AND v1315(0xffffffffffffffffffffffffffffffffffffffff), v1314
    0x132c: MSTORE v12fc(0x0), v132a
    0x132d: v132d(0x20) = CONST 
    0x132f: v132f(0x20) = ADD v132d(0x20), v12fc(0x0)
    0x1332: MSTORE v132f(0x20), v12fa(0x7)
    0x1333: v1333(0x20) = CONST 
    0x1335: v1335(0x40) = ADD v1333(0x20), v132f(0x20)
    0x1336: v1336(0x0) = CONST 
    0x1338: v1338 = SHA3 v1336(0x0), v1335(0x40)
    0x1339: v1339 = SLOAD v1338
    0x133a: v133a(0x1342) = CONST 
    0x133d: v133d = CALLER 
    0x133e: v133e(0xd76) = CONST 
    0x1341: v1341_0 = CALLPRIVATE v133e(0xd76), v133d, v133a(0x1342)

    Begin block 0x1342
    prev=[0x12f4], succ=[0x1347]
    =================================
    0x1343: v1343(0x15bf) = CONST 
    0x1346: v1346_0 = CALLPRIVATE v1343(0x15bf), v1341_0, v1339, v12f7(0x1347)

    Begin block 0x1347
    prev=[0x1342], succ=[]
    =================================
    0x134b: RETURNPRIVATE v12f4arg0, v1346_0

}

function fallback()() public {
    Begin block 0x154
    prev=[], succ=[]
    =================================
    0x155: v155(0x0) = CONST 
    0x158: REVERT v155(0x0), v155(0x0)

}

function makeSperm(address)() public {
    Begin block 0x159
    prev=[], succ=[0x161, 0x165]
    =================================
    0x15a: v15a = CALLVALUE 
    0x15c: v15c = ISZERO v15a
    0x15d: v15d(0x165) = CONST 
    0x160: JUMPI v15d(0x165), v15c

    Begin block 0x161
    prev=[0x159], succ=[]
    =================================
    0x161: v161(0x0) = CONST 
    0x164: REVERT v161(0x0), v161(0x0)

    Begin block 0x165
    prev=[0x159], succ=[0x71e]
    =================================
    0x167: v167(0x19a) = CONST 
    0x16a: v16a(0x4) = CONST 
    0x16d: v16d = CALLDATASIZE 
    0x16e: v16e = SUB v16d, v16a(0x4)
    0x170: v170 = ADD v16a(0x4), v16e
    0x174: v174 = CALLDATALOAD v16a(0x4)
    0x175: v175(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a: v18a = AND v175(0xffffffffffffffffffffffffffffffffffffffff), v174
    0x18c: v18c(0x20) = CONST 
    0x18e: v18e(0x24) = ADD v18c(0x20), v16a(0x4)
    0x196: v196(0x71e) = CONST 
    0x199: JUMP v196(0x71e)

    Begin block 0x71e
    prev=[0x165], succ=[0x738, 0x73c]
    =================================
    0x71f: v71f(0x0) = CONST 
    0x722: v722(0x4) = CONST 
    0x724: v724(0x0) = CONST 
    0x727: v727 = SLOAD v722(0x4)
    0x729: v729(0x100) = CONST 
    0x72c: v72c(0x1) = EXP v729(0x100), v724(0x0)
    0x72e: v72e = DIV v727, v72c(0x1)
    0x72f: v72f(0xff) = CONST 
    0x731: v731 = AND v72f(0xff), v72e
    0x732: v732 = ISZERO v731
    0x733: v733 = ISZERO v732
    0x734: v734(0x73c) = CONST 
    0x737: JUMPI v734(0x73c), v733

    Begin block 0x738
    prev=[0x71e], succ=[]
    =================================
    0x738: v738(0x0) = CONST 
    0x73b: REVERT v738(0x0), v738(0x0)

    Begin block 0x73c
    prev=[0x71e], succ=[0x7bc, 0x84c]
    =================================
    0x73d: v73d(0x0) = CONST 
    0x73f: v73f(0x9) = CONST 
    0x741: v741(0x0) = CONST 
    0x743: v743 = CALLER 
    0x744: v744(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x759: v759 = AND v744(0xffffffffffffffffffffffffffffffffffffffff), v743
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76f: v76f = AND v75a(0xffffffffffffffffffffffffffffffffffffffff), v759
    0x771: MSTORE v741(0x0), v76f
    0x772: v772(0x20) = CONST 
    0x774: v774(0x20) = ADD v772(0x20), v741(0x0)
    0x777: MSTORE v774(0x20), v73f(0x9)
    0x778: v778(0x20) = CONST 
    0x77a: v77a(0x40) = ADD v778(0x20), v774(0x20)
    0x77b: v77b(0x0) = CONST 
    0x77d: v77d = SHA3 v77b(0x0), v77a(0x40)
    0x77e: v77e(0x0) = CONST 
    0x781: v781 = SLOAD v77d
    0x783: v783(0x100) = CONST 
    0x786: v786(0x1) = EXP v783(0x100), v77e(0x0)
    0x788: v788 = DIV v781, v786(0x1)
    0x789: v789(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79e: v79e = AND v789(0xffffffffffffffffffffffffffffffffffffffff), v788
    0x79f: v79f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b4: v7b4 = AND v79f(0xffffffffffffffffffffffffffffffffffffffff), v79e
    0x7b5: v7b5 = EQ v7b4, v73d(0x0)
    0x7b7: v7b7 = ISZERO v7b5
    0x7b8: v7b8(0x84c) = CONST 
    0x7bb: JUMPI v7b8(0x84c), v7b7

    Begin block 0x7bc
    prev=[0x73c], succ=[0x84c]
    =================================
    0x7bd: v7bd = CALLER 
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d3: v7d3 = AND v7be(0xffffffffffffffffffffffffffffffffffffffff), v7bd
    0x7d4: v7d4(0x9) = CONST 
    0x7d6: v7d6(0x0) = CONST 
    0x7d8: v7d8 = CALLER 
    0x7d9: v7d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ee: v7ee = AND v7d9(0xffffffffffffffffffffffffffffffffffffffff), v7d8
    0x7ef: v7ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x804: v804 = AND v7ef(0xffffffffffffffffffffffffffffffffffffffff), v7ee
    0x806: MSTORE v7d6(0x0), v804
    0x807: v807(0x20) = CONST 
    0x809: v809(0x20) = ADD v807(0x20), v7d6(0x0)
    0x80c: MSTORE v809(0x20), v7d4(0x9)
    0x80d: v80d(0x20) = CONST 
    0x80f: v80f(0x40) = ADD v80d(0x20), v809(0x20)
    0x810: v810(0x0) = CONST 
    0x812: v812 = SHA3 v810(0x0), v80f(0x40)
    0x813: v813(0x0) = CONST 
    0x816: v816 = SLOAD v812
    0x818: v818(0x100) = CONST 
    0x81b: v81b(0x1) = EXP v818(0x100), v813(0x0)
    0x81d: v81d = DIV v816, v81b(0x1)
    0x81e: v81e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x833: v833 = AND v81e(0xffffffffffffffffffffffffffffffffffffffff), v81d
    0x834: v834(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x849: v849 = AND v834(0xffffffffffffffffffffffffffffffffffffffff), v833
    0x84a: v84a = EQ v849, v7d3
    0x84b: v84b = ISZERO v84a
    0x2cce: v2cce(0x84c) = CONST 
    0x2cee: JUMP v2cce(0x84c)

    Begin block 0x84c
    prev=[0x73c, 0x7bc], succ=[0x852, 0x8d0]
    =================================
    0x84c_0x0: v84c_0 = PHI v7b5, v84b
    0x84d: v84d = ISZERO v84c_0
    0x84e: v84e(0x8d0) = CONST 
    0x851: JUMPI v84e(0x8d0), v84d

    Begin block 0x852
    prev=[0x84c], succ=[0x8d0]
    =================================
    0x853: v853(0x9) = CONST 
    0x855: v855(0x0) = CONST 
    0x857: v857 = CALLER 
    0x858: v858(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86d: v86d = AND v858(0xffffffffffffffffffffffffffffffffffffffff), v857
    0x86e: v86e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x883: v883 = AND v86e(0xffffffffffffffffffffffffffffffffffffffff), v86d
    0x885: MSTORE v855(0x0), v883
    0x886: v886(0x20) = CONST 
    0x888: v888(0x20) = ADD v886(0x20), v855(0x0)
    0x88b: MSTORE v888(0x20), v853(0x9)
    0x88c: v88c(0x20) = CONST 
    0x88e: v88e(0x40) = ADD v88c(0x20), v888(0x20)
    0x88f: v88f(0x0) = CONST 
    0x891: v891 = SHA3 v88f(0x0), v88e(0x40)
    0x892: v892(0x0) = CONST 
    0x894: v894(0x100) = CONST 
    0x897: v897(0x1) = EXP v894(0x100), v892(0x0)
    0x899: v899 = SLOAD v891
    0x89b: v89b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b0: v8b0(0xffffffffffffffffffffffffffffffffffffffff) = MUL v89b(0xffffffffffffffffffffffffffffffffffffffff), v897(0x1)
    0x8b1: v8b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x8b2: v8b2 = AND v8b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v899
    0x8b5: v8b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ca: v8ca = AND v8b5(0xffffffffffffffffffffffffffffffffffffffff), v18a
    0x8cb: v8cb = MUL v8ca, v897(0x1)
    0x8cc: v8cc = OR v8cb, v8b2
    0x8ce: SSTORE v891, v8cc
    0x36ce: v36ce(0x8d0) = CONST 
    0x36ee: JUMP v36ce(0x8d0)

    Begin block 0x8d0
    prev=[0x84c, 0x852], succ=[0x8d8]
    =================================
    0x8d1: v8d1(0x8d8) = CONST 
    0x8d4: v8d4(0x12f4) = CONST 
    0x8d7: v8d7_0 = CALLPRIVATE v8d4(0x12f4), v8d1(0x8d8)

    Begin block 0x8d8
    prev=[0x8d0], succ=[0x8e6]
    =================================
    0x8db: v8db(0x8e6) = CONST 
    0x8df: v8df(0x0) = CONST 
    0x8e1: v8e1 = SLOAD v8df(0x0)
    0x8e2: v8e2(0x15a4) = CONST 
    0x8e5: v8e5_0 = CALLPRIVATE v8e2(0x15a4), v8e1, v8d7_0, v8db(0x8e6)

    Begin block 0x8e6
    prev=[0x8d8], succ=[0x931]
    =================================
    0x8e9: v8e9(0x931) = CONST 
    0x8ec: v8ec(0x6) = CONST 
    0x8ee: v8ee(0x0) = CONST 
    0x8f0: v8f0 = CALLER 
    0x8f1: v8f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x906: v906 = AND v8f1(0xffffffffffffffffffffffffffffffffffffffff), v8f0
    0x907: v907(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x91c: v91c = AND v907(0xffffffffffffffffffffffffffffffffffffffff), v906
    0x91e: MSTORE v8ee(0x0), v91c
    0x91f: v91f(0x20) = CONST 
    0x921: v921(0x20) = ADD v91f(0x20), v8ee(0x0)
    0x924: MSTORE v921(0x20), v8ec(0x6)
    0x925: v925(0x20) = CONST 
    0x927: v927(0x40) = ADD v925(0x20), v921(0x20)
    0x928: v928(0x0) = CONST 
    0x92a: v92a = SHA3 v928(0x0), v927(0x40)
    0x92b: v92b = SLOAD v92a
    0x92d: v92d(0x15bf) = CONST 
    0x930: v930_0 = CALLPRIVATE v92d(0x15bf), v8e5_0, v92b, v8e9(0x931)

    Begin block 0x931
    prev=[0x8e6], succ=[0xaaa]
    =================================
    0x932: v932(0x6) = CONST 
    0x934: v934(0x0) = CONST 
    0x936: v936 = CALLER 
    0x937: v937(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94c: v94c = AND v937(0xffffffffffffffffffffffffffffffffffffffff), v936
    0x94d: v94d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x962: v962 = AND v94d(0xffffffffffffffffffffffffffffffffffffffff), v94c
    0x964: MSTORE v934(0x0), v962
    0x965: v965(0x20) = CONST 
    0x967: v967(0x20) = ADD v965(0x20), v934(0x0)
    0x96a: MSTORE v967(0x20), v932(0x6)
    0x96b: v96b(0x20) = CONST 
    0x96d: v96d(0x40) = ADD v96b(0x20), v967(0x20)
    0x96e: v96e(0x0) = CONST 
    0x970: v970 = SHA3 v96e(0x0), v96d(0x40)
    0x973: SSTORE v970, v930_0
    0x975: v975(0x0) = CONST 
    0x977: v977(0x7) = CONST 
    0x979: v979(0x0) = CONST 
    0x97b: v97b = CALLER 
    0x97c: v97c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x991: v991 = AND v97c(0xffffffffffffffffffffffffffffffffffffffff), v97b
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a7: v9a7 = AND v992(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9a9: MSTORE v979(0x0), v9a7
    0x9aa: v9aa(0x20) = CONST 
    0x9ac: v9ac(0x20) = ADD v9aa(0x20), v979(0x0)
    0x9af: MSTORE v9ac(0x20), v977(0x7)
    0x9b0: v9b0(0x20) = CONST 
    0x9b2: v9b2(0x40) = ADD v9b0(0x20), v9ac(0x20)
    0x9b3: v9b3(0x0) = CONST 
    0x9b5: v9b5 = SHA3 v9b3(0x0), v9b2(0x40)
    0x9b8: SSTORE v9b5, v975(0x0)
    0x9ba: v9ba = TIMESTAMP 
    0x9bb: v9bb(0x8) = CONST 
    0x9bd: v9bd(0x0) = CONST 
    0x9bf: v9bf = CALLER 
    0x9c0: v9c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d5: v9d5 = AND v9c0(0xffffffffffffffffffffffffffffffffffffffff), v9bf
    0x9d6: v9d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9eb: v9eb = AND v9d6(0xffffffffffffffffffffffffffffffffffffffff), v9d5
    0x9ed: MSTORE v9bd(0x0), v9eb
    0x9ee: v9ee(0x20) = CONST 
    0x9f0: v9f0(0x20) = ADD v9ee(0x20), v9bd(0x0)
    0x9f3: MSTORE v9f0(0x20), v9bb(0x8)
    0x9f4: v9f4(0x20) = CONST 
    0x9f6: v9f6(0x40) = ADD v9f4(0x20), v9f0(0x20)
    0x9f7: v9f7(0x0) = CONST 
    0x9f9: v9f9 = SHA3 v9f7(0x0), v9f6(0x40)
    0x9fc: SSTORE v9f9, v9ba
    0x9fe: v9fe(0xaaf) = CONST 
    0xa01: va01(0x7) = CONST 
    0xa03: va03(0x0) = CONST 
    0xa05: va05(0x9) = CONST 
    0xa07: va07(0x0) = CONST 
    0xa09: va09 = CALLER 
    0xa0a: va0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1f: va1f = AND va0a(0xffffffffffffffffffffffffffffffffffffffff), va09
    0xa20: va20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa35: va35 = AND va20(0xffffffffffffffffffffffffffffffffffffffff), va1f
    0xa37: MSTORE va07(0x0), va35
    0xa38: va38(0x20) = CONST 
    0xa3a: va3a(0x20) = ADD va38(0x20), va07(0x0)
    0xa3d: MSTORE va3a(0x20), va05(0x9)
    0xa3e: va3e(0x20) = CONST 
    0xa40: va40(0x40) = ADD va3e(0x20), va3a(0x20)
    0xa41: va41(0x0) = CONST 
    0xa43: va43 = SHA3 va41(0x0), va40(0x40)
    0xa44: va44(0x0) = CONST 
    0xa47: va47 = SLOAD va43
    0xa49: va49(0x100) = CONST 
    0xa4c: va4c(0x1) = EXP va49(0x100), va44(0x0)
    0xa4e: va4e = DIV va47, va4c(0x1)
    0xa4f: va4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa64: va64 = AND va4f(0xffffffffffffffffffffffffffffffffffffffff), va4e
    0xa65: va65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7a: va7a = AND va65(0xffffffffffffffffffffffffffffffffffffffff), va64
    0xa7b: va7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa90: va90 = AND va7b(0xffffffffffffffffffffffffffffffffffffffff), va7a
    0xa92: MSTORE va03(0x0), va90
    0xa93: va93(0x20) = CONST 
    0xa95: va95(0x20) = ADD va93(0x20), va03(0x0)
    0xa98: MSTORE va95(0x20), va01(0x7)
    0xa99: va99(0x20) = CONST 
    0xa9b: va9b(0x40) = ADD va99(0x20), va95(0x20)
    0xa9c: va9c(0x0) = CONST 
    0xa9e: va9e = SHA3 va9c(0x0), va9b(0x40)
    0xa9f: va9f = SLOAD va9e
    0xaa0: vaa0(0xaaa) = CONST 
    0xaa4: vaa4(0x5) = CONST 
    0xaa6: vaa6(0x15a4) = CONST 
    0xaa9: vaa9_0 = CALLPRIVATE vaa6(0x15a4), vaa4(0x5), v8d7_0, vaa0(0xaaa)

    Begin block 0xaaa
    prev=[0x931], succ=[0xaaf]
    =================================
    0xaab: vaab(0x15bf) = CONST 
    0xaae: vaae_0 = CALLPRIVATE vaab(0x15bf), vaa9_0, va9f, v9fe(0xaaf)

    Begin block 0xaaf
    prev=[0xaaa], succ=[0xb62]
    =================================
    0xab0: vab0(0x7) = CONST 
    0xab2: vab2(0x0) = CONST 
    0xab4: vab4(0x9) = CONST 
    0xab6: vab6(0x0) = CONST 
    0xab8: vab8 = CALLER 
    0xab9: vab9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xace: vace = AND vab9(0xffffffffffffffffffffffffffffffffffffffff), vab8
    0xacf: vacf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae4: vae4 = AND vacf(0xffffffffffffffffffffffffffffffffffffffff), vace
    0xae6: MSTORE vab6(0x0), vae4
    0xae7: vae7(0x20) = CONST 
    0xae9: vae9(0x20) = ADD vae7(0x20), vab6(0x0)
    0xaec: MSTORE vae9(0x20), vab4(0x9)
    0xaed: vaed(0x20) = CONST 
    0xaef: vaef(0x40) = ADD vaed(0x20), vae9(0x20)
    0xaf0: vaf0(0x0) = CONST 
    0xaf2: vaf2 = SHA3 vaf0(0x0), vaef(0x40)
    0xaf3: vaf3(0x0) = CONST 
    0xaf6: vaf6 = SLOAD vaf2
    0xaf8: vaf8(0x100) = CONST 
    0xafb: vafb(0x1) = EXP vaf8(0x100), vaf3(0x0)
    0xafd: vafd = DIV vaf6, vafb(0x1)
    0xafe: vafe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb13: vb13 = AND vafe(0xffffffffffffffffffffffffffffffffffffffff), vafd
    0xb14: vb14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb29: vb29 = AND vb14(0xffffffffffffffffffffffffffffffffffffffff), vb13
    0xb2a: vb2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3f: vb3f = AND vb2a(0xffffffffffffffffffffffffffffffffffffffff), vb29
    0xb41: MSTORE vab2(0x0), vb3f
    0xb42: vb42(0x20) = CONST 
    0xb44: vb44(0x20) = ADD vb42(0x20), vab2(0x0)
    0xb47: MSTORE vb44(0x20), vab0(0x7)
    0xb48: vb48(0x20) = CONST 
    0xb4a: vb4a(0x40) = ADD vb48(0x20), vb44(0x20)
    0xb4b: vb4b(0x0) = CONST 
    0xb4d: vb4d = SHA3 vb4b(0x0), vb4a(0x40)
    0xb50: SSTORE vb4d, vaae_0
    0xb52: vb52(0xb67) = CONST 
    0xb55: vb55(0xa) = CONST 
    0xb57: vb57 = SLOAD vb55(0xa)
    0xb58: vb58(0xb62) = CONST 
    0xb5c: vb5c(0xa) = CONST 
    0xb5e: vb5e(0x15a4) = CONST 
    0xb61: vb61_0 = CALLPRIVATE vb5e(0x15a4), vb5c(0xa), v8d7_0, vb58(0xb62)

    Begin block 0xb62
    prev=[0xaaf], succ=[0xb67]
    =================================
    0xb63: vb63(0x15bf) = CONST 
    0xb66: vb66_0 = CALLPRIVATE vb63(0x15bf), vb61_0, vb57, vb52(0xb67)

    Begin block 0xb67
    prev=[0xb62], succ=[0x19a]
    =================================
    0xb68: vb68(0xa) = CONST 
    0xb6c: SSTORE vb68(0xa), vb66_0
    0xb71: JUMP v167(0x19a)

    Begin block 0x19a
    prev=[0xb67], succ=[]
    =================================
    0x19b: STOP 

}

function 0x15a4(v15a4arg0, v15a4arg1, v15a4arg2) private {
    Begin block 0x15a4
    prev=[], succ=[0x15b1, 0x15b2]
    =================================
    0x15a5: v15a5(0x0) = CONST 
    0x15ab: v15ab = ISZERO v15a4arg0
    0x15ac: v15ac = ISZERO v15ab
    0x15ad: v15ad(0x15b2) = CONST 
    0x15b0: JUMPI v15ad(0x15b2), v15ac

    Begin block 0x15b1
    prev=[0x15a4], succ=[]
    =================================
    0x15b1: THROW 

    Begin block 0x15b2
    prev=[0x15a4], succ=[]
    =================================
    0x15b3: v15b3 = DIV v15a4arg1, v15a4arg0
    0x15be: RETURNPRIVATE v15a4arg2, v15b3

}

function 0x15bf(v15bfarg0, v15bfarg1, v15bfarg2) private {
    Begin block 0x15bf
    prev=[], succ=[0x15d2, 0x15d3]
    =================================
    0x15c0: v15c0(0x0) = CONST 
    0x15c5: v15c5 = ADD v15bfarg1, v15bfarg0
    0x15ca: v15ca = LT v15c5, v15bfarg1
    0x15cb: v15cb = ISZERO v15ca
    0x15cc: v15cc = ISZERO v15cb
    0x15cd: v15cd = ISZERO v15cc
    0x15ce: v15ce(0x15d3) = CONST 
    0x15d1: JUMPI v15ce(0x15d3), v15cd

    Begin block 0x15d2
    prev=[0x15bf], succ=[]
    =================================
    0x15d2: THROW 

    Begin block 0x15d3
    prev=[0x15bf], succ=[]
    =================================
    0x15dc: RETURNPRIVATE v15bfarg2, v15c5

}

function 0x15dd(v15ddarg0, v15ddarg1, v15ddarg2) private {
    Begin block 0x15dd
    prev=[], succ=[0x15ea, 0x15f2]
    =================================
    0x15de: v15de(0x0) = CONST 
    0x15e1: v15e1(0x0) = CONST 
    0x15e4: v15e4 = EQ v15ddarg1, v15e1(0x0)
    0x15e5: v15e5 = ISZERO v15e4
    0x15e6: v15e6(0x15f2) = CONST 
    0x15e9: JUMPI v15e6(0x15f2), v15e5

    Begin block 0x15ea
    prev=[0x15dd], succ=[0x95fc]
    =================================
    0x15ea: v15ea(0x0) = CONST 
    0x15ee: v15ee(0x95fc) = CONST 
    0x15f1: JUMP v15ee(0x95fc)

    Begin block 0x95fc
    prev=[0x15ea], succ=[]
    =================================
    0x9602: RETURNPRIVATE v15ddarg2, v15ea(0x0)

    Begin block 0x15f2
    prev=[0x15dd], succ=[0x1602, 0x1603]
    =================================
    0x15f5: v15f5 = MUL v15ddarg1, v15ddarg0
    0x15fc: v15fc = ISZERO v15ddarg1
    0x15fd: v15fd = ISZERO v15fc
    0x15fe: v15fe(0x1603) = CONST 
    0x1601: JUMPI v15fe(0x1603), v15fd

    Begin block 0x1602
    prev=[0x15f2], succ=[]
    =================================
    0x1602: THROW 

    Begin block 0x1603
    prev=[0x15f2], succ=[0x160c, 0x160d]
    =================================
    0x1604: v1604 = DIV v15f5, v15ddarg1
    0x1605: v1605 = EQ v1604, v15ddarg0
    0x1606: v1606 = ISZERO v1605
    0x1607: v1607 = ISZERO v1606
    0x1608: v1608(0x160d) = CONST 
    0x160b: JUMPI v1608(0x160d), v1607

    Begin block 0x160c
    prev=[0x1603], succ=[]
    =================================
    0x160c: THROW 

    Begin block 0x160d
    prev=[0x1603], succ=[0x9649]
    =================================
    0x40ce: v40ce(0x9649) = CONST 
    0x40ee: JUMP v40ce(0x9649)

    Begin block 0x9649
    prev=[0x160d], succ=[]
    =================================
    0x964f: RETURNPRIVATE v15ddarg2, v15f5

}

function 0x1618(v1618arg0, v1618arg1, v1618arg2) private {
    Begin block 0x1618
    prev=[], succ=[0x1625, 0x1626]
    =================================
    0x1619: v1619(0x0) = CONST 
    0x161d: v161d = GT v1618arg0, v1618arg1
    0x161e: v161e = ISZERO v161d
    0x161f: v161f = ISZERO v161e
    0x1620: v1620 = ISZERO v161f
    0x1621: v1621(0x1626) = CONST 
    0x1624: JUMPI v1621(0x1626), v1620

    Begin block 0x1625
    prev=[0x1618], succ=[]
    =================================
    0x1625: THROW 

    Begin block 0x1626
    prev=[0x1618], succ=[]
    =================================
    0x1629: v1629 = SUB v1618arg1, v1618arg0
    0x1630: RETURNPRIVATE v1618arg2, v1629

}

function 0x1631(v1631arg0, v1631arg1, v1631arg2) private {
    Begin block 0x1631
    prev=[], succ=[0x163b, 0x1640]
    =================================
    0x1632: v1632(0x0) = CONST 
    0x1636: v1636 = LT v1631arg1, v1631arg0
    0x1637: v1637(0x1640) = CONST 
    0x163a: JUMPI v1637(0x1640), v1636

    Begin block 0x163b
    prev=[0x1631], succ=[0x9622]
    =================================
    0x163c: v163c(0x9622) = CONST 
    0x163f: JUMP v163c(0x9622)

    Begin block 0x9622
    prev=[0x163b], succ=[]
    =================================
    0x9629: RETURNPRIVATE v1631arg2, v1631arg0

    Begin block 0x1640
    prev=[0x1631], succ=[0x966f]
    =================================
    0x4ace: v4ace(0x966f) = CONST 
    0x4aee: JUMP v4ace(0x966f)

    Begin block 0x966f
    prev=[0x1640], succ=[]
    =================================
    0x9676: RETURNPRIVATE v1631arg2, v1631arg1

}

function getBalance()() public {
    Begin block 0x19c
    prev=[], succ=[0x1a4, 0x1a8]
    =================================
    0x19d: v19d = CALLVALUE 
    0x19f: v19f = ISZERO v19d
    0x1a0: v1a0(0x1a8) = CONST 
    0x1a3: JUMPI v1a0(0x1a8), v19f

    Begin block 0x1a4
    prev=[0x19c], succ=[]
    =================================
    0x1a4: v1a4(0x0) = CONST 
    0x1a7: REVERT v1a4(0x0), v1a4(0x0)

    Begin block 0x1a8
    prev=[0x19c], succ=[0xb72]
    =================================
    0x1aa: v1aa(0x1b1) = CONST 
    0x1ad: v1ad(0xb72) = CONST 
    0x1b0: JUMP v1ad(0xb72)

    Begin block 0xb72
    prev=[0x1a8], succ=[0x1b1]
    =================================
    0xb73: vb73(0x0) = CONST 
    0xb75: vb75 = ADDRESS 
    0xb76: vb76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8b: vb8b = AND vb76(0xffffffffffffffffffffffffffffffffffffffff), vb75
    0xb8c: vb8c = BALANCE vb8b
    0xb90: JUMP v1aa(0x1b1)

    Begin block 0x1b1
    prev=[0xb72], succ=[]
    =================================
    0x1b2: v1b2(0x40) = CONST 
    0x1b4: v1b4 = MLOAD v1b2(0x40)
    0x1b8: MSTORE v1b4, vb8c
    0x1b9: v1b9(0x20) = CONST 
    0x1bb: v1bb = ADD v1b9(0x20), v1b4
    0x1bf: v1bf(0x40) = CONST 
    0x1c1: v1c1 = MLOAD v1bf(0x40)
    0x1c4: v1c4 = SUB v1bb, v1c1
    0x1c6: RETURN v1c1, v1c4

}

function initialized()() public {
    Begin block 0x1c7
    prev=[], succ=[0x1cf, 0x1d3]
    =================================
    0x1c8: v1c8 = CALLVALUE 
    0x1ca: v1ca = ISZERO v1c8
    0x1cb: v1cb(0x1d3) = CONST 
    0x1ce: JUMPI v1cb(0x1d3), v1ca

    Begin block 0x1cf
    prev=[0x1c7], succ=[]
    =================================
    0x1cf: v1cf(0x0) = CONST 
    0x1d2: REVERT v1cf(0x0), v1cf(0x0)

    Begin block 0x1d3
    prev=[0x1c7], succ=[0xb91]
    =================================
    0x1d5: v1d5(0x1dc) = CONST 
    0x1d8: v1d8(0xb91) = CONST 
    0x1db: JUMP v1d8(0xb91)

    Begin block 0xb91
    prev=[0x1d3], succ=[0x1dc]
    =================================
    0xb92: vb92(0x4) = CONST 
    0xb94: vb94(0x0) = CONST 
    0xb97: vb97 = SLOAD vb92(0x4)
    0xb99: vb99(0x100) = CONST 
    0xb9c: vb9c(0x1) = EXP vb99(0x100), vb94(0x0)
    0xb9e: vb9e = DIV vb97, vb9c(0x1)
    0xb9f: vb9f(0xff) = CONST 
    0xba1: vba1 = AND vb9f(0xff), vb9e
    0xba3: JUMP v1d5(0x1dc)

    Begin block 0x1dc
    prev=[0xb91], succ=[]
    =================================
    0x1dd: v1dd(0x40) = CONST 
    0x1df: v1df = MLOAD v1dd(0x40)
    0x1e2: v1e2 = ISZERO vba1
    0x1e3: v1e3 = ISZERO v1e2
    0x1e4: v1e4 = ISZERO v1e3
    0x1e5: v1e5 = ISZERO v1e4
    0x1e7: MSTORE v1df, v1e5
    0x1e8: v1e8(0x20) = CONST 
    0x1ea: v1ea = ADD v1e8(0x20), v1df
    0x1ee: v1ee(0x40) = CONST 
    0x1f0: v1f0 = MLOAD v1ee(0x40)
    0x1f3: v1f3 = SUB v1ea, v1f0
    0x1f5: RETURN v1f0, v1f3

}

function getFreeSperm()() public {
    Begin block 0x1f6
    prev=[], succ=[0xba4]
    =================================
    0x1f7: v1f7(0x1fe) = CONST 
    0x1fa: v1fa(0xba4) = CONST 
    0x1fd: JUMP v1fa(0xba4)

    Begin block 0xba4
    prev=[0x1f6], succ=[0xbbb, 0xbbf]
    =================================
    0xba5: vba5(0x4) = CONST 
    0xba7: vba7(0x0) = CONST 
    0xbaa: vbaa = SLOAD vba5(0x4)
    0xbac: vbac(0x100) = CONST 
    0xbaf: vbaf(0x1) = EXP vbac(0x100), vba7(0x0)
    0xbb1: vbb1 = DIV vbaa, vbaf(0x1)
    0xbb2: vbb2(0xff) = CONST 
    0xbb4: vbb4 = AND vbb2(0xff), vbb1
    0xbb5: vbb5 = ISZERO vbb4
    0xbb6: vbb6 = ISZERO vbb5
    0xbb7: vbb7(0xbbf) = CONST 
    0xbba: JUMPI vbb7(0xbbf), vbb6

    Begin block 0xbbb
    prev=[0xba4], succ=[]
    =================================
    0xbbb: vbbb(0x0) = CONST 
    0xbbe: REVERT vbbb(0x0), vbbb(0x0)

    Begin block 0xbbf
    prev=[0xba4], succ=[0xbd0, 0xbd4]
    =================================
    0xbc0: vbc0(0x38d7ea4c68000) = CONST 
    0xbc8: vbc8 = CALLVALUE 
    0xbc9: vbc9 = EQ vbc8, vbc0(0x38d7ea4c68000)
    0xbca: vbca = ISZERO vbc9
    0xbcb: vbcb = ISZERO vbca
    0xbcc: vbcc(0xbd4) = CONST 
    0xbcf: JUMPI vbcc(0xbd4), vbcb

    Begin block 0xbd0
    prev=[0xbbf], succ=[]
    =================================
    0xbd0: vbd0(0x0) = CONST 
    0xbd3: REVERT vbd0(0x0), vbd0(0x0)

    Begin block 0xbd4
    prev=[0xbbf], succ=[0xc33, 0xc3c]
    =================================
    0xbd5: vbd5(0x4) = CONST 
    0xbd7: vbd7(0x1) = CONST 
    0xbda: vbda = SLOAD vbd5(0x4)
    0xbdc: vbdc(0x100) = CONST 
    0xbdf: vbdf(0x100) = EXP vbdc(0x100), vbd7(0x1)
    0xbe1: vbe1 = DIV vbda, vbdf(0x100)
    0xbe2: vbe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf7: vbf7 = AND vbe2(0xffffffffffffffffffffffffffffffffffffffff), vbe1
    0xbf8: vbf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0d: vc0d = AND vbf8(0xffffffffffffffffffffffffffffffffffffffff), vbf7
    0xc0e: vc0e(0x8fc) = CONST 
    0xc11: vc11 = CALLVALUE 
    0xc14: vc14 = ISZERO vc11
    0xc15: vc15 = MUL vc14, vc0e(0x8fc)
    0xc17: vc17(0x40) = CONST 
    0xc19: vc19 = MLOAD vc17(0x40)
    0xc1a: vc1a(0x0) = CONST 
    0xc1c: vc1c(0x40) = CONST 
    0xc1e: vc1e = MLOAD vc1c(0x40)
    0xc21: vc21 = SUB vc19, vc1e
    0xc26: vc26 = CALL vc15, vc0d, vc11, vc1e, vc21, vc1e, vc1a(0x0)
    0xc2c: vc2c = ISZERO vc26
    0xc2e: vc2e = ISZERO vc2c
    0xc2f: vc2f(0xc3c) = CONST 
    0xc32: JUMPI vc2f(0xc3c), vc2e

    Begin block 0xc33
    prev=[0xbd4], succ=[]
    =================================
    0xc33: vc33 = RETURNDATASIZE 
    0xc34: vc34(0x0) = CONST 
    0xc37: RETURNDATACOPY vc34(0x0), vc34(0x0), vc33
    0xc38: vc38 = RETURNDATASIZE 
    0xc39: vc39(0x0) = CONST 
    0xc3b: REVERT vc39(0x0), vc38

    Begin block 0xc3c
    prev=[0xbd4], succ=[0xc87, 0xc8b]
    =================================
    0xc3e: vc3e(0x0) = CONST 
    0xc40: vc40(0x6) = CONST 
    0xc42: vc42(0x0) = CONST 
    0xc44: vc44 = CALLER 
    0xc45: vc45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc5a: vc5a = AND vc45(0xffffffffffffffffffffffffffffffffffffffff), vc44
    0xc5b: vc5b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc70: vc70 = AND vc5b(0xffffffffffffffffffffffffffffffffffffffff), vc5a
    0xc72: MSTORE vc42(0x0), vc70
    0xc73: vc73(0x20) = CONST 
    0xc75: vc75(0x20) = ADD vc73(0x20), vc42(0x0)
    0xc78: MSTORE vc75(0x20), vc40(0x6)
    0xc79: vc79(0x20) = CONST 
    0xc7b: vc7b(0x40) = ADD vc79(0x20), vc75(0x20)
    0xc7c: vc7c(0x0) = CONST 
    0xc7e: vc7e = SHA3 vc7c(0x0), vc7b(0x40)
    0xc7f: vc7f = SLOAD vc7e
    0xc80: vc80 = EQ vc7f, vc3e(0x0)
    0xc81: vc81 = ISZERO vc80
    0xc82: vc82 = ISZERO vc81
    0xc83: vc83(0xc8b) = CONST 
    0xc86: JUMPI vc83(0xc8b), vc82

    Begin block 0xc87
    prev=[0xc3c], succ=[]
    =================================
    0xc87: vc87(0x0) = CONST 
    0xc8a: REVERT vc87(0x0), vc87(0x0)

    Begin block 0xc8b
    prev=[0xc3c], succ=[0x1fe]
    =================================
    0xc8c: vc8c = TIMESTAMP 
    0xc8d: vc8d(0x8) = CONST 
    0xc8f: vc8f(0x0) = CONST 
    0xc91: vc91 = CALLER 
    0xc92: vc92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca7: vca7 = AND vc92(0xffffffffffffffffffffffffffffffffffffffff), vc91
    0xca8: vca8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbd: vcbd = AND vca8(0xffffffffffffffffffffffffffffffffffffffff), vca7
    0xcbf: MSTORE vc8f(0x0), vcbd
    0xcc0: vcc0(0x20) = CONST 
    0xcc2: vcc2(0x20) = ADD vcc0(0x20), vc8f(0x0)
    0xcc5: MSTORE vcc2(0x20), vc8d(0x8)
    0xcc6: vcc6(0x20) = CONST 
    0xcc8: vcc8(0x40) = ADD vcc6(0x20), vcc2(0x20)
    0xcc9: vcc9(0x0) = CONST 
    0xccb: vccb = SHA3 vcc9(0x0), vcc8(0x40)
    0xcce: SSTORE vccb, vc8c
    0xcd0: vcd0(0x1) = CONST 
    0xcd2: vcd2 = SLOAD vcd0(0x1)
    0xcd3: vcd3(0x6) = CONST 
    0xcd5: vcd5(0x0) = CONST 
    0xcd7: vcd7 = CALLER 
    0xcd8: vcd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xced: vced = AND vcd8(0xffffffffffffffffffffffffffffffffffffffff), vcd7
    0xcee: vcee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd03: vd03 = AND vcee(0xffffffffffffffffffffffffffffffffffffffff), vced
    0xd05: MSTORE vcd5(0x0), vd03
    0xd06: vd06(0x20) = CONST 
    0xd08: vd08(0x20) = ADD vd06(0x20), vcd5(0x0)
    0xd0b: MSTORE vd08(0x20), vcd3(0x6)
    0xd0c: vd0c(0x20) = CONST 
    0xd0e: vd0e(0x40) = ADD vd0c(0x20), vd08(0x20)
    0xd0f: vd0f(0x0) = CONST 
    0xd11: vd11 = SHA3 vd0f(0x0), vd0e(0x40)
    0xd14: SSTORE vd11, vcd2
    0xd16: JUMP v1f7(0x1fe)

    Begin block 0x1fe
    prev=[0xc8b], succ=[]
    =================================
    0x1ff: STOP 

}

function calculateTrade(uint256,uint256,uint256)() public {
    Begin block 0x200
    prev=[], succ=[0x208, 0x20c]
    =================================
    0x201: v201 = CALLVALUE 
    0x203: v203 = ISZERO v201
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x200], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x200], succ=[0x23f]
    =================================
    0x20e: v20e(0x23f) = CONST 
    0x211: v211(0x4) = CONST 
    0x214: v214 = CALLDATASIZE 
    0x215: v215 = SUB v214, v211(0x4)
    0x217: v217 = ADD v211(0x4), v215
    0x21b: v21b = CALLDATALOAD v211(0x4)
    0x21d: v21d(0x20) = CONST 
    0x21f: v21f(0x24) = ADD v21d(0x20), v211(0x4)
    0x225: v225 = CALLDATALOAD v21f(0x24)
    0x227: v227(0x20) = CONST 
    0x229: v229(0x44) = ADD v227(0x20), v21f(0x24)
    0x22f: v22f = CALLDATALOAD v229(0x44)
    0x231: v231(0x20) = CONST 
    0x233: v233(0x64) = ADD v231(0x20), v229(0x44)
    0x23b: v23b(0xd17) = CONST 
    0x23e: v23e_0 = CALLPRIVATE v23b(0xd17), v22f, v225, v21b, v20e(0x23f)

    Begin block 0x23f
    prev=[0x20c], succ=[]
    =================================
    0x240: v240(0x40) = CONST 
    0x242: v242 = MLOAD v240(0x40)
    0x246: MSTORE v242, v23e_0
    0x247: v247(0x20) = CONST 
    0x249: v249 = ADD v247(0x20), v242
    0x24d: v24d(0x40) = CONST 
    0x24f: v24f = MLOAD v24d(0x40)
    0x252: v252 = SUB v249, v24f
    0x254: RETURN v24f, v252

}

function spermlordReq()() public {
    Begin block 0x255
    prev=[], succ=[0x25d, 0x261]
    =================================
    0x256: v256 = CALLVALUE 
    0x258: v258 = ISZERO v256
    0x259: v259(0x261) = CONST 
    0x25c: JUMPI v259(0x261), v258

    Begin block 0x25d
    prev=[0x255], succ=[]
    =================================
    0x25d: v25d(0x0) = CONST 
    0x260: REVERT v25d(0x0), v25d(0x0)

    Begin block 0x261
    prev=[0x255], succ=[0xd6a]
    =================================
    0x263: v263(0x26a) = CONST 
    0x266: v266(0xd6a) = CONST 
    0x269: JUMP v266(0xd6a)

    Begin block 0xd6a
    prev=[0x261], succ=[0x26a]
    =================================
    0xd6b: vd6b(0x5) = CONST 
    0xd6d: vd6d = SLOAD vd6b(0x5)
    0xd6f: JUMP v263(0x26a)

    Begin block 0x26a
    prev=[0xd6a], succ=[]
    =================================
    0x26b: v26b(0x40) = CONST 
    0x26d: v26d = MLOAD v26b(0x40)
    0x271: MSTORE v26d, vd6d
    0x272: v272(0x20) = CONST 
    0x274: v274 = ADD v272(0x20), v26d
    0x278: v278(0x40) = CONST 
    0x27a: v27a = MLOAD v278(0x40)
    0x27d: v27d = SUB v274, v27a
    0x27f: RETURN v27a, v27d

}

function STARTING_SPERM()() public {
    Begin block 0x280
    prev=[], succ=[0x288, 0x28c]
    =================================
    0x281: v281 = CALLVALUE 
    0x283: v283 = ISZERO v281
    0x284: v284(0x28c) = CONST 
    0x287: JUMPI v284(0x28c), v283

    Begin block 0x288
    prev=[0x280], succ=[]
    =================================
    0x288: v288(0x0) = CONST 
    0x28b: REVERT v288(0x0), v288(0x0)

    Begin block 0x28c
    prev=[0x280], succ=[0xd70]
    =================================
    0x28e: v28e(0x295) = CONST 
    0x291: v291(0xd70) = CONST 
    0x294: JUMP v291(0xd70)

    Begin block 0xd70
    prev=[0x28c], succ=[0x295]
    =================================
    0xd71: vd71(0x1) = CONST 
    0xd73: vd73 = SLOAD vd71(0x1)
    0xd75: JUMP v28e(0x295)

    Begin block 0x295
    prev=[0xd70], succ=[]
    =================================
    0x296: v296(0x40) = CONST 
    0x298: v298 = MLOAD v296(0x40)
    0x29c: MSTORE v298, vd73
    0x29d: v29d(0x20) = CONST 
    0x29f: v29f = ADD v29d(0x20), v298
    0x2a3: v2a3(0x40) = CONST 
    0x2a5: v2a5 = MLOAD v2a3(0x40)
    0x2a8: v2a8 = SUB v29f, v2a5
    0x2aa: RETURN v2a5, v2a8

}

function getCellsSinceLastEvent(address)() public {
    Begin block 0x2ab
    prev=[], succ=[0x2b3, 0x2b7]
    =================================
    0x2ac: v2ac = CALLVALUE 
    0x2ae: v2ae = ISZERO v2ac
    0x2af: v2af(0x2b7) = CONST 
    0x2b2: JUMPI v2af(0x2b7), v2ae

    Begin block 0x2b3
    prev=[0x2ab], succ=[]
    =================================
    0x2b3: v2b3(0x0) = CONST 
    0x2b6: REVERT v2b3(0x0), v2b3(0x0)

    Begin block 0x2b7
    prev=[0x2ab], succ=[0x2ec]
    =================================
    0x2b9: v2b9(0x2ec) = CONST 
    0x2bc: v2bc(0x4) = CONST 
    0x2bf: v2bf = CALLDATASIZE 
    0x2c0: v2c0 = SUB v2bf, v2bc(0x4)
    0x2c2: v2c2 = ADD v2bc(0x4), v2c0
    0x2c6: v2c6 = CALLDATALOAD v2bc(0x4)
    0x2c7: v2c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dc: v2dc = AND v2c7(0xffffffffffffffffffffffffffffffffffffffff), v2c6
    0x2de: v2de(0x20) = CONST 
    0x2e0: v2e0(0x24) = ADD v2de(0x20), v2bc(0x4)
    0x2e8: v2e8(0xd76) = CONST 
    0x2eb: v2eb_0 = CALLPRIVATE v2e8(0xd76), v2dc, v2b9(0x2ec)

    Begin block 0x2ec
    prev=[0x2b7], succ=[]
    =================================
    0x2ed: v2ed(0x40) = CONST 
    0x2ef: v2ef = MLOAD v2ed(0x40)
    0x2f3: MSTORE v2ef, v2eb_0
    0x2f4: v2f4(0x20) = CONST 
    0x2f6: v2f6 = ADD v2f4(0x20), v2ef
    0x2fa: v2fa(0x40) = CONST 
    0x2fc: v2fc = MLOAD v2fa(0x40)
    0x2ff: v2ff = SUB v2f6, v2fc
    0x301: RETURN v2fc, v2ff

}

function seedMarket(uint256)() public {
    Begin block 0x302
    prev=[], succ=[0xe20]
    =================================
    0x303: v303(0x320) = CONST 
    0x306: v306(0x4) = CONST 
    0x309: v309 = CALLDATASIZE 
    0x30a: v30a = SUB v309, v306(0x4)
    0x30c: v30c = ADD v306(0x4), v30a
    0x310: v310 = CALLDATALOAD v306(0x4)
    0x312: v312(0x20) = CONST 
    0x314: v314(0x24) = ADD v312(0x20), v306(0x4)
    0x31c: v31c(0xe20) = CONST 
    0x31f: JUMP v31c(0xe20)

    Begin block 0xe20
    prev=[0x302], succ=[0xe2d, 0xe31]
    =================================
    0xe21: ve21(0x0) = CONST 
    0xe23: ve23(0xa) = CONST 
    0xe25: ve25 = SLOAD ve23(0xa)
    0xe26: ve26 = EQ ve25, ve21(0x0)
    0xe27: ve27 = ISZERO ve26
    0xe28: ve28 = ISZERO ve27
    0xe29: ve29(0xe31) = CONST 
    0xe2c: JUMPI ve29(0xe31), ve28

    Begin block 0xe2d
    prev=[0xe20], succ=[]
    =================================
    0xe2d: ve2d(0x0) = CONST 
    0xe30: REVERT ve2d(0x0), ve2d(0x0)

    Begin block 0xe31
    prev=[0xe20], succ=[0x320]
    =================================
    0xe32: ve32(0x1) = CONST 
    0xe34: ve34(0x4) = CONST 
    0xe36: ve36(0x0) = CONST 
    0xe38: ve38(0x100) = CONST 
    0xe3b: ve3b(0x1) = EXP ve38(0x100), ve36(0x0)
    0xe3d: ve3d = SLOAD ve34(0x4)
    0xe3f: ve3f(0xff) = CONST 
    0xe41: ve41(0xff) = MUL ve3f(0xff), ve3b(0x1)
    0xe42: ve42(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT ve41(0xff)
    0xe43: ve43 = AND ve42(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), ve3d
    0xe46: ve46(0x0) = ISZERO ve32(0x1)
    0xe47: ve47(0x1) = ISZERO ve46(0x0)
    0xe48: ve48(0x1) = MUL ve47(0x1), ve3b(0x1)
    0xe49: ve49 = OR ve48(0x1), ve43
    0xe4b: SSTORE ve34(0x4), ve49
    0xe4e: ve4e(0xa) = CONST 
    0xe52: SSTORE ve4e(0xa), v310
    0xe55: JUMP v303(0x320)

    Begin block 0x320
    prev=[0xe31], succ=[]
    =================================
    0x321: STOP 

}

function devFee(uint256)() public {
    Begin block 0x322
    prev=[], succ=[0x32a, 0x32e]
    =================================
    0x323: v323 = CALLVALUE 
    0x325: v325 = ISZERO v323
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x322], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x322], succ=[0x34d]
    =================================
    0x330: v330(0x34d) = CONST 
    0x333: v333(0x4) = CONST 
    0x336: v336 = CALLDATASIZE 
    0x337: v337 = SUB v336, v333(0x4)
    0x339: v339 = ADD v333(0x4), v337
    0x33d: v33d = CALLDATALOAD v333(0x4)
    0x33f: v33f(0x20) = CONST 
    0x341: v341(0x24) = ADD v33f(0x20), v333(0x4)
    0x349: v349(0xe56) = CONST 
    0x34c: v34c_0 = CALLPRIVATE v349(0xe56), v33d, v330(0x34d)

    Begin block 0x34d
    prev=[0x32e], succ=[]
    =================================
    0x34e: v34e(0x40) = CONST 
    0x350: v350 = MLOAD v34e(0x40)
    0x354: MSTORE v350, v34c_0
    0x355: v355(0x20) = CONST 
    0x357: v357 = ADD v355(0x20), v350
    0x35b: v35b(0x40) = CONST 
    0x35d: v35d = MLOAD v35b(0x40)
    0x360: v360 = SUB v357, v35d
    0x362: RETURN v35d, v360

}

function calculateCellSell(uint256)() public {
    Begin block 0x363
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x364: v364 = CALLVALUE 
    0x366: v366 = ISZERO v364
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x363], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x363], succ=[0x38e]
    =================================
    0x371: v371(0x38e) = CONST 
    0x374: v374(0x4) = CONST 
    0x377: v377 = CALLDATASIZE 
    0x378: v378 = SUB v377, v374(0x4)
    0x37a: v37a = ADD v374(0x4), v378
    0x37e: v37e = CALLDATALOAD v374(0x4)
    0x380: v380(0x20) = CONST 
    0x382: v382(0x24) = ADD v380(0x20), v374(0x4)
    0x38a: v38a(0xe74) = CONST 
    0x38d: v38d_0 = CALLPRIVATE v38a(0xe74), v37e, v371(0x38e)

    Begin block 0x38e
    prev=[0x36f], succ=[]
    =================================
    0x38f: v38f(0x40) = CONST 
    0x391: v391 = MLOAD v38f(0x40)
    0x395: MSTORE v391, v38d_0
    0x396: v396(0x20) = CONST 
    0x398: v398 = ADD v396(0x20), v391
    0x39c: v39c(0x40) = CONST 
    0x39e: v39e = MLOAD v39c(0x40)
    0x3a1: v3a1 = SUB v398, v39e
    0x3a3: RETURN v39e, v3a1

}

function lastEvent(address)() public {
    Begin block 0x3a4
    prev=[], succ=[0x3ac, 0x3b0]
    =================================
    0x3a5: v3a5 = CALLVALUE 
    0x3a7: v3a7 = ISZERO v3a5
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x3a4], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x3a4], succ=[0xea1]
    =================================
    0x3b2: v3b2(0x3e5) = CONST 
    0x3b5: v3b5(0x4) = CONST 
    0x3b8: v3b8 = CALLDATASIZE 
    0x3b9: v3b9 = SUB v3b8, v3b5(0x4)
    0x3bb: v3bb = ADD v3b5(0x4), v3b9
    0x3bf: v3bf = CALLDATALOAD v3b5(0x4)
    0x3c0: v3c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d5: v3d5 = AND v3c0(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0x3d7: v3d7(0x20) = CONST 
    0x3d9: v3d9(0x24) = ADD v3d7(0x20), v3b5(0x4)
    0x3e1: v3e1(0xea1) = CONST 
    0x3e4: JUMP v3e1(0xea1)

    Begin block 0xea1
    prev=[0x3b0], succ=[0x3e5]
    =================================
    0xea2: vea2(0x8) = CONST 
    0xea4: vea4(0x20) = CONST 
    0xea6: MSTORE vea4(0x20), vea2(0x8)
    0xea8: vea8(0x0) = CONST 
    0xeaa: MSTORE vea8(0x0), v3d5
    0xeab: veab(0x40) = CONST 
    0xead: vead(0x0) = CONST 
    0xeaf: veaf = SHA3 vead(0x0), veab(0x40)
    0xeb0: veb0(0x0) = CONST 
    0xeb6: veb6 = SLOAD veaf
    0xeb8: JUMP v3b2(0x3e5)

    Begin block 0x3e5
    prev=[0xea1], succ=[]
    =================================
    0x3e6: v3e6(0x40) = CONST 
    0x3e8: v3e8 = MLOAD v3e6(0x40)
    0x3ec: MSTORE v3e8, veb6
    0x3ed: v3ed(0x20) = CONST 
    0x3ef: v3ef = ADD v3ed(0x20), v3e8
    0x3f3: v3f3(0x40) = CONST 
    0x3f5: v3f5 = MLOAD v3f3(0x40)
    0x3f8: v3f8 = SUB v3ef, v3f5
    0x3fa: RETURN v3f5, v3f8

}

function buyCells()() public {
    Begin block 0x3fb
    prev=[], succ=[0x403]
    =================================
    0x3fc: v3fc(0x403) = CONST 
    0x3ff: v3ff(0xeb9) = CONST 
    0x402: CALLPRIVATE v3ff(0xeb9), v3fc(0x403)

    Begin block 0x403
    prev=[0x3fb], succ=[]
    =================================
    0x404: STOP 

}

function ballSperm(address)() public {
    Begin block 0x405
    prev=[], succ=[0x40d, 0x411]
    =================================
    0x406: v406 = CALLVALUE 
    0x408: v408 = ISZERO v406
    0x409: v409(0x411) = CONST 
    0x40c: JUMPI v409(0x411), v408

    Begin block 0x40d
    prev=[0x405], succ=[]
    =================================
    0x40d: v40d(0x0) = CONST 
    0x410: REVERT v40d(0x0), v40d(0x0)

    Begin block 0x411
    prev=[0x405], succ=[0x1016]
    =================================
    0x413: v413(0x446) = CONST 
    0x416: v416(0x4) = CONST 
    0x419: v419 = CALLDATASIZE 
    0x41a: v41a = SUB v419, v416(0x4)
    0x41c: v41c = ADD v416(0x4), v41a
    0x420: v420 = CALLDATALOAD v416(0x4)
    0x421: v421(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x436: v436 = AND v421(0xffffffffffffffffffffffffffffffffffffffff), v420
    0x438: v438(0x20) = CONST 
    0x43a: v43a(0x24) = ADD v438(0x20), v416(0x4)
    0x442: v442(0x1016) = CONST 
    0x445: JUMP v442(0x1016)

    Begin block 0x1016
    prev=[0x411], succ=[0x446]
    =================================
    0x1017: v1017(0x6) = CONST 
    0x1019: v1019(0x20) = CONST 
    0x101b: MSTORE v1019(0x20), v1017(0x6)
    0x101d: v101d(0x0) = CONST 
    0x101f: MSTORE v101d(0x0), v436
    0x1020: v1020(0x40) = CONST 
    0x1022: v1022(0x0) = CONST 
    0x1024: v1024 = SHA3 v1022(0x0), v1020(0x40)
    0x1025: v1025(0x0) = CONST 
    0x102b: v102b = SLOAD v1024
    0x102d: JUMP v413(0x446)

    Begin block 0x446
    prev=[0x1016], succ=[]
    =================================
    0x447: v447(0x40) = CONST 
    0x449: v449 = MLOAD v447(0x40)
    0x44d: MSTORE v449, v102b
    0x44e: v44e(0x20) = CONST 
    0x450: v450 = ADD v44e(0x20), v449
    0x454: v454(0x40) = CONST 
    0x456: v456 = MLOAD v454(0x40)
    0x459: v459 = SUB v450, v456
    0x45b: RETURN v456, v459

}

function sellCells()() public {
    Begin block 0x45c
    prev=[], succ=[0x464, 0x468]
    =================================
    0x45d: v45d = CALLVALUE 
    0x45f: v45f = ISZERO v45d
    0x460: v460(0x468) = CONST 
    0x463: JUMPI v460(0x468), v45f

    Begin block 0x464
    prev=[0x45c], succ=[]
    =================================
    0x464: v464(0x0) = CONST 
    0x467: REVERT v464(0x0), v464(0x0)

    Begin block 0x468
    prev=[0x45c], succ=[0x471]
    =================================
    0x46a: v46a(0x471) = CONST 
    0x46d: v46d(0x102e) = CONST 
    0x470: CALLPRIVATE v46d(0x102e), v46a(0x471)

    Begin block 0x471
    prev=[0x468], succ=[]
    =================================
    0x472: STOP 

}

function referrals(address)() public {
    Begin block 0x473
    prev=[], succ=[0x47b, 0x47f]
    =================================
    0x474: v474 = CALLVALUE 
    0x476: v476 = ISZERO v474
    0x477: v477(0x47f) = CONST 
    0x47a: JUMPI v477(0x47f), v476

    Begin block 0x47b
    prev=[0x473], succ=[]
    =================================
    0x47b: v47b(0x0) = CONST 
    0x47e: REVERT v47b(0x0), v47b(0x0)

    Begin block 0x47f
    prev=[0x473], succ=[0x125e]
    =================================
    0x481: v481(0x4b4) = CONST 
    0x484: v484(0x4) = CONST 
    0x487: v487 = CALLDATASIZE 
    0x488: v488 = SUB v487, v484(0x4)
    0x48a: v48a = ADD v484(0x4), v488
    0x48e: v48e = CALLDATALOAD v484(0x4)
    0x48f: v48f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a4: v4a4 = AND v48f(0xffffffffffffffffffffffffffffffffffffffff), v48e
    0x4a6: v4a6(0x20) = CONST 
    0x4a8: v4a8(0x24) = ADD v4a6(0x20), v484(0x4)
    0x4b0: v4b0(0x125e) = CONST 
    0x4b3: JUMP v4b0(0x125e)

    Begin block 0x125e
    prev=[0x47f], succ=[0x4b4]
    =================================
    0x125f: v125f(0x9) = CONST 
    0x1261: v1261(0x20) = CONST 
    0x1263: MSTORE v1261(0x20), v125f(0x9)
    0x1265: v1265(0x0) = CONST 
    0x1267: MSTORE v1265(0x0), v4a4
    0x1268: v1268(0x40) = CONST 
    0x126a: v126a(0x0) = CONST 
    0x126c: v126c = SHA3 v126a(0x0), v1268(0x40)
    0x126d: v126d(0x0) = CONST 
    0x1271: v1271 = SLOAD v126c
    0x1273: v1273(0x100) = CONST 
    0x1276: v1276(0x1) = EXP v1273(0x100), v126d(0x0)
    0x1278: v1278 = DIV v1271, v1276(0x1)
    0x1279: v1279(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x128e: v128e = AND v1279(0xffffffffffffffffffffffffffffffffffffffff), v1278
    0x1290: JUMP v481(0x4b4)

    Begin block 0x4b4
    prev=[0x125e], succ=[]
    =================================
    0x4b5: v4b5(0x40) = CONST 
    0x4b7: v4b7 = MLOAD v4b5(0x40)
    0x4ba: v4ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4cf: v4cf = AND v4ba(0xffffffffffffffffffffffffffffffffffffffff), v128e
    0x4d0: v4d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4e5: v4e5 = AND v4d0(0xffffffffffffffffffffffffffffffffffffffff), v4cf
    0x4e7: MSTORE v4b7, v4e5
    0x4e8: v4e8(0x20) = CONST 
    0x4ea: v4ea = ADD v4e8(0x20), v4b7
    0x4ee: v4ee(0x40) = CONST 
    0x4f0: v4f0 = MLOAD v4ee(0x40)
    0x4f3: v4f3 = SUB v4ea, v4f0
    0x4f5: RETURN v4f0, v4f3

}

function claimedCells(address)() public {
    Begin block 0x4f6
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f7: v4f7 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f7
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f6], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f6], succ=[0x1291]
    =================================
    0x504: v504(0x537) = CONST 
    0x507: v507(0x4) = CONST 
    0x50a: v50a = CALLDATASIZE 
    0x50b: v50b = SUB v50a, v507(0x4)
    0x50d: v50d = ADD v507(0x4), v50b
    0x511: v511 = CALLDATALOAD v507(0x4)
    0x512: v512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x527: v527 = AND v512(0xffffffffffffffffffffffffffffffffffffffff), v511
    0x529: v529(0x20) = CONST 
    0x52b: v52b(0x24) = ADD v529(0x20), v507(0x4)
    0x533: v533(0x1291) = CONST 
    0x536: JUMP v533(0x1291)

    Begin block 0x1291
    prev=[0x502], succ=[0x537]
    =================================
    0x1292: v1292(0x7) = CONST 
    0x1294: v1294(0x20) = CONST 
    0x1296: MSTORE v1294(0x20), v1292(0x7)
    0x1298: v1298(0x0) = CONST 
    0x129a: MSTORE v1298(0x0), v527
    0x129b: v129b(0x40) = CONST 
    0x129d: v129d(0x0) = CONST 
    0x129f: v129f = SHA3 v129d(0x0), v129b(0x40)
    0x12a0: v12a0(0x0) = CONST 
    0x12a6: v12a6 = SLOAD v129f
    0x12a8: JUMP v504(0x537)

    Begin block 0x537
    prev=[0x1291], succ=[]
    =================================
    0x538: v538(0x40) = CONST 
    0x53a: v53a = MLOAD v538(0x40)
    0x53e: MSTORE v53a, v12a6
    0x53f: v53f(0x20) = CONST 
    0x541: v541 = ADD v53f(0x20), v53a
    0x545: v545(0x40) = CONST 
    0x547: v547 = MLOAD v545(0x40)
    0x54a: v54a = SUB v541, v547
    0x54c: RETURN v547, v54a

}

function getSpermlordReq()() public {
    Begin block 0x54d
    prev=[], succ=[0x555, 0x559]
    =================================
    0x54e: v54e = CALLVALUE 
    0x550: v550 = ISZERO v54e
    0x551: v551(0x559) = CONST 
    0x554: JUMPI v551(0x559), v550

    Begin block 0x555
    prev=[0x54d], succ=[]
    =================================
    0x555: v555(0x0) = CONST 
    0x558: REVERT v555(0x0), v555(0x0)

    Begin block 0x559
    prev=[0x54d], succ=[0x12a9]
    =================================
    0x55b: v55b(0x562) = CONST 
    0x55e: v55e(0x12a9) = CONST 
    0x561: JUMP v55e(0x12a9)

    Begin block 0x12a9
    prev=[0x559], succ=[0x562]
    =================================
    0x12aa: v12aa(0x0) = CONST 
    0x12ac: v12ac(0x5) = CONST 
    0x12ae: v12ae = SLOAD v12ac(0x5)
    0x12b2: JUMP v55b(0x562)

    Begin block 0x562
    prev=[0x12a9], succ=[]
    =================================
    0x563: v563(0x40) = CONST 
    0x565: v565 = MLOAD v563(0x40)
    0x569: MSTORE v565, v12ae
    0x56a: v56a(0x20) = CONST 
    0x56c: v56c = ADD v56a(0x20), v565
    0x570: v570(0x40) = CONST 
    0x572: v572 = MLOAD v570(0x40)
    0x575: v575 = SUB v56c, v572
    0x577: RETURN v572, v575

}

function calculateCellBuy(uint256,uint256)() public {
    Begin block 0x578
    prev=[], succ=[0x580, 0x584]
    =================================
    0x579: v579 = CALLVALUE 
    0x57b: v57b = ISZERO v579
    0x57c: v57c(0x584) = CONST 
    0x57f: JUMPI v57c(0x584), v57b

    Begin block 0x580
    prev=[0x578], succ=[]
    =================================
    0x580: v580(0x0) = CONST 
    0x583: REVERT v580(0x0), v580(0x0)

    Begin block 0x584
    prev=[0x578], succ=[0x5ad]
    =================================
    0x586: v586(0x5ad) = CONST 
    0x589: v589(0x4) = CONST 
    0x58c: v58c = CALLDATASIZE 
    0x58d: v58d = SUB v58c, v589(0x4)
    0x58f: v58f = ADD v589(0x4), v58d
    0x593: v593 = CALLDATALOAD v589(0x4)
    0x595: v595(0x20) = CONST 
    0x597: v597(0x24) = ADD v595(0x20), v589(0x4)
    0x59d: v59d = CALLDATALOAD v597(0x24)
    0x59f: v59f(0x20) = CONST 
    0x5a1: v5a1(0x44) = ADD v59f(0x20), v597(0x24)
    0x5a9: v5a9(0x12b3) = CONST 
    0x5ac: v5ac_0 = CALLPRIVATE v5a9(0x12b3), v59d, v593, v586(0x5ad)

    Begin block 0x5ad
    prev=[0x584], succ=[]
    =================================
    0x5ae: v5ae(0x40) = CONST 
    0x5b0: v5b0 = MLOAD v5ae(0x40)
    0x5b4: MSTORE v5b0, v5ac_0
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: v5b7 = ADD v5b5(0x20), v5b0
    0x5bb: v5bb(0x40) = CONST 
    0x5bd: v5bd = MLOAD v5bb(0x40)
    0x5c0: v5c0 = SUB v5b7, v5bd
    0x5c2: RETURN v5bd, v5c0

}

function calculateCellBuySimple(uint256)() public {
    Begin block 0x5c3
    prev=[], succ=[0x5cb, 0x5cf]
    =================================
    0x5c4: v5c4 = CALLVALUE 
    0x5c6: v5c6 = ISZERO v5c4
    0x5c7: v5c7(0x5cf) = CONST 
    0x5ca: JUMPI v5c7(0x5cf), v5c6

    Begin block 0x5cb
    prev=[0x5c3], succ=[]
    =================================
    0x5cb: v5cb(0x0) = CONST 
    0x5ce: REVERT v5cb(0x0), v5cb(0x0)

    Begin block 0x5cf
    prev=[0x5c3], succ=[0x5ee]
    =================================
    0x5d1: v5d1(0x5ee) = CONST 
    0x5d4: v5d4(0x4) = CONST 
    0x5d7: v5d7 = CALLDATASIZE 
    0x5d8: v5d8 = SUB v5d7, v5d4(0x4)
    0x5da: v5da = ADD v5d4(0x4), v5d8
    0x5de: v5de = CALLDATALOAD v5d4(0x4)
    0x5e0: v5e0(0x20) = CONST 
    0x5e2: v5e2(0x24) = ADD v5e0(0x20), v5d4(0x4)
    0x5ea: v5ea(0x12ca) = CONST 
    0x5ed: v5ed_0 = CALLPRIVATE v5ea(0x12ca), v5de, v5d1(0x5ee)

    Begin block 0x5ee
    prev=[0x5cf], succ=[]
    =================================
    0x5ef: v5ef(0x40) = CONST 
    0x5f1: v5f1 = MLOAD v5ef(0x40)
    0x5f5: MSTORE v5f1, v5ed_0
    0x5f6: v5f6(0x20) = CONST 
    0x5f8: v5f8 = ADD v5f6(0x20), v5f1
    0x5fc: v5fc(0x40) = CONST 
    0x5fe: v5fe = MLOAD v5fc(0x40)
    0x601: v601 = SUB v5f8, v5fe
    0x603: RETURN v5fe, v601

}

function getMyCells()() public {
    Begin block 0x604
    prev=[], succ=[0x60c, 0x610]
    =================================
    0x605: v605 = CALLVALUE 
    0x607: v607 = ISZERO v605
    0x608: v608(0x610) = CONST 
    0x60b: JUMPI v608(0x610), v607

    Begin block 0x60c
    prev=[0x604], succ=[]
    =================================
    0x60c: v60c(0x0) = CONST 
    0x60f: REVERT v60c(0x0), v60c(0x0)

    Begin block 0x610
    prev=[0x604], succ=[0x619]
    =================================
    0x612: v612(0x619) = CONST 
    0x615: v615(0x12f4) = CONST 
    0x618: v618_0 = CALLPRIVATE v615(0x12f4), v612(0x619)

    Begin block 0x619
    prev=[0x610], succ=[]
    =================================
    0x61a: v61a(0x40) = CONST 
    0x61c: v61c = MLOAD v61a(0x40)
    0x620: MSTORE v61c, v618_0
    0x621: v621(0x20) = CONST 
    0x623: v623 = ADD v621(0x20), v61c
    0x627: v627(0x40) = CONST 
    0x629: v629 = MLOAD v627(0x40)
    0x62c: v62c = SUB v623, v629
    0x62e: RETURN v629, v62c

}

function getMySperm()() public {
    Begin block 0x62f
    prev=[], succ=[0x637, 0x63b]
    =================================
    0x630: v630 = CALLVALUE 
    0x632: v632 = ISZERO v630
    0x633: v633(0x63b) = CONST 
    0x636: JUMPI v633(0x63b), v632

    Begin block 0x637
    prev=[0x62f], succ=[]
    =================================
    0x637: v637(0x0) = CONST 
    0x63a: REVERT v637(0x0), v637(0x0)

    Begin block 0x63b
    prev=[0x62f], succ=[0x134c]
    =================================
    0x63d: v63d(0x644) = CONST 
    0x640: v640(0x134c) = CONST 
    0x643: JUMP v640(0x134c)

    Begin block 0x134c
    prev=[0x63b], succ=[0x644]
    =================================
    0x134d: v134d(0x0) = CONST 
    0x134f: v134f(0x6) = CONST 
    0x1351: v1351(0x0) = CONST 
    0x1353: v1353 = CALLER 
    0x1354: v1354(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1369: v1369 = AND v1354(0xffffffffffffffffffffffffffffffffffffffff), v1353
    0x136a: v136a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137f: v137f = AND v136a(0xffffffffffffffffffffffffffffffffffffffff), v1369
    0x1381: MSTORE v1351(0x0), v137f
    0x1382: v1382(0x20) = CONST 
    0x1384: v1384(0x20) = ADD v1382(0x20), v1351(0x0)
    0x1387: MSTORE v1384(0x20), v134f(0x6)
    0x1388: v1388(0x20) = CONST 
    0x138a: v138a(0x40) = ADD v1388(0x20), v1384(0x20)
    0x138b: v138b(0x0) = CONST 
    0x138d: v138d = SHA3 v138b(0x0), v138a(0x40)
    0x138e: v138e = SLOAD v138d
    0x1392: JUMP v63d(0x644)

    Begin block 0x644
    prev=[0x134c], succ=[]
    =================================
    0x645: v645(0x40) = CONST 
    0x647: v647 = MLOAD v645(0x40)
    0x64b: MSTORE v647, v138e
    0x64c: v64c(0x20) = CONST 
    0x64e: v64e = ADD v64c(0x20), v647
    0x652: v652(0x40) = CONST 
    0x654: v654 = MLOAD v652(0x40)
    0x657: v657 = SUB v64e, v654
    0x659: RETURN v654, v657

}

function spermlordAddress()() public {
    Begin block 0x65a
    prev=[], succ=[0x662, 0x666]
    =================================
    0x65b: v65b = CALLVALUE 
    0x65d: v65d = ISZERO v65b
    0x65e: v65e(0x666) = CONST 
    0x661: JUMPI v65e(0x666), v65d

    Begin block 0x662
    prev=[0x65a], succ=[]
    =================================
    0x662: v662(0x0) = CONST 
    0x665: REVERT v662(0x0), v662(0x0)

    Begin block 0x666
    prev=[0x65a], succ=[0x1393]
    =================================
    0x668: v668(0x66f) = CONST 
    0x66b: v66b(0x1393) = CONST 
    0x66e: JUMP v66b(0x1393)

    Begin block 0x1393
    prev=[0x666], succ=[0x66f]
    =================================
    0x1394: v1394(0x4) = CONST 
    0x1396: v1396(0x1) = CONST 
    0x1399: v1399 = SLOAD v1394(0x4)
    0x139b: v139b(0x100) = CONST 
    0x139e: v139e(0x100) = EXP v139b(0x100), v1396(0x1)
    0x13a0: v13a0 = DIV v1399, v139e(0x100)
    0x13a1: v13a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b6: v13b6 = AND v13a1(0xffffffffffffffffffffffffffffffffffffffff), v13a0
    0x13b8: JUMP v668(0x66f)

    Begin block 0x66f
    prev=[0x1393], succ=[]
    =================================
    0x670: v670(0x40) = CONST 
    0x672: v672 = MLOAD v670(0x40)
    0x675: v675(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68a: v68a = AND v675(0xffffffffffffffffffffffffffffffffffffffff), v13b6
    0x68b: v68b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a0: v6a0 = AND v68b(0xffffffffffffffffffffffffffffffffffffffff), v68a
    0x6a2: MSTORE v672, v6a0
    0x6a3: v6a3(0x20) = CONST 
    0x6a5: v6a5 = ADD v6a3(0x20), v672
    0x6a9: v6a9(0x40) = CONST 
    0x6ab: v6ab = MLOAD v6a9(0x40)
    0x6ae: v6ae = SUB v6a5, v6ab
    0x6b0: RETURN v6ab, v6ae

}

function marketCells()() public {
    Begin block 0x6b1
    prev=[], succ=[0x6b9, 0x6bd]
    =================================
    0x6b2: v6b2 = CALLVALUE 
    0x6b4: v6b4 = ISZERO v6b2
    0x6b5: v6b5(0x6bd) = CONST 
    0x6b8: JUMPI v6b5(0x6bd), v6b4

    Begin block 0x6b9
    prev=[0x6b1], succ=[]
    =================================
    0x6b9: v6b9(0x0) = CONST 
    0x6bc: REVERT v6b9(0x0), v6b9(0x0)

    Begin block 0x6bd
    prev=[0x6b1], succ=[0x13b9]
    =================================
    0x6bf: v6bf(0x6c6) = CONST 
    0x6c2: v6c2(0x13b9) = CONST 
    0x6c5: JUMP v6c2(0x13b9)

    Begin block 0x13b9
    prev=[0x6bd], succ=[0x6c6]
    =================================
    0x13ba: v13ba(0xa) = CONST 
    0x13bc: v13bc = SLOAD v13ba(0xa)
    0x13be: JUMP v6bf(0x6c6)

    Begin block 0x6c6
    prev=[0x13b9], succ=[]
    =================================
    0x6c7: v6c7(0x40) = CONST 
    0x6c9: v6c9 = MLOAD v6c7(0x40)
    0x6cd: MSTORE v6c9, v13bc
    0x6ce: v6ce(0x20) = CONST 
    0x6d0: v6d0 = ADD v6ce(0x20), v6c9
    0x6d4: v6d4(0x40) = CONST 
    0x6d6: v6d6 = MLOAD v6d4(0x40)
    0x6d9: v6d9 = SUB v6d0, v6d6
    0x6db: RETURN v6d6, v6d9

}

function becomeSpermlord()() public {
    Begin block 0x6dc
    prev=[], succ=[0x6e4, 0x6e8]
    =================================
    0x6dd: v6dd = CALLVALUE 
    0x6df: v6df = ISZERO v6dd
    0x6e0: v6e0(0x6e8) = CONST 
    0x6e3: JUMPI v6e0(0x6e8), v6df

    Begin block 0x6e4
    prev=[0x6dc], succ=[]
    =================================
    0x6e4: v6e4(0x0) = CONST 
    0x6e7: REVERT v6e4(0x0), v6e4(0x0)

    Begin block 0x6e8
    prev=[0x6dc], succ=[0x13bf]
    =================================
    0x6ea: v6ea(0x6f1) = CONST 
    0x6ed: v6ed(0x13bf) = CONST 
    0x6f0: JUMP v6ed(0x13bf)

    Begin block 0x13bf
    prev=[0x6e8], succ=[0x13d6, 0x13da]
    =================================
    0x13c0: v13c0(0x4) = CONST 
    0x13c2: v13c2(0x0) = CONST 
    0x13c5: v13c5 = SLOAD v13c0(0x4)
    0x13c7: v13c7(0x100) = CONST 
    0x13ca: v13ca(0x1) = EXP v13c7(0x100), v13c2(0x0)
    0x13cc: v13cc = DIV v13c5, v13ca(0x1)
    0x13cd: v13cd(0xff) = CONST 
    0x13cf: v13cf = AND v13cd(0xff), v13cc
    0x13d0: v13d0 = ISZERO v13cf
    0x13d1: v13d1 = ISZERO v13d0
    0x13d2: v13d2(0x13da) = CONST 
    0x13d5: JUMPI v13d2(0x13da), v13d1

    Begin block 0x13d6
    prev=[0x13bf], succ=[]
    =================================
    0x13d6: v13d6(0x0) = CONST 
    0x13d9: REVERT v13d6(0x0), v13d6(0x0)

    Begin block 0x13da
    prev=[0x13bf], succ=[0x1433, 0x1437]
    =================================
    0x13db: v13db(0x4) = CONST 
    0x13dd: v13dd(0x1) = CONST 
    0x13e0: v13e0 = SLOAD v13db(0x4)
    0x13e2: v13e2(0x100) = CONST 
    0x13e5: v13e5(0x100) = EXP v13e2(0x100), v13dd(0x1)
    0x13e7: v13e7 = DIV v13e0, v13e5(0x100)
    0x13e8: v13e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fd: v13fd = AND v13e8(0xffffffffffffffffffffffffffffffffffffffff), v13e7
    0x13fe: v13fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1413: v1413 = AND v13fe(0xffffffffffffffffffffffffffffffffffffffff), v13fd
    0x1414: v1414 = CALLER 
    0x1415: v1415(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142a: v142a = AND v1415(0xffffffffffffffffffffffffffffffffffffffff), v1414
    0x142b: v142b = EQ v142a, v1413
    0x142c: v142c = ISZERO v142b
    0x142d: v142d = ISZERO v142c
    0x142e: v142e = ISZERO v142d
    0x142f: v142f(0x1437) = CONST 
    0x1432: JUMPI v142f(0x1437), v142e

    Begin block 0x1433
    prev=[0x13da], succ=[]
    =================================
    0x1433: v1433(0x0) = CONST 
    0x1436: REVERT v1433(0x0), v1433(0x0)

    Begin block 0x1437
    prev=[0x13da], succ=[0x1483, 0x1487]
    =================================
    0x1438: v1438(0x5) = CONST 
    0x143a: v143a = SLOAD v1438(0x5)
    0x143b: v143b(0x6) = CONST 
    0x143d: v143d(0x0) = CONST 
    0x143f: v143f = CALLER 
    0x1440: v1440(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1455: v1455 = AND v1440(0xffffffffffffffffffffffffffffffffffffffff), v143f
    0x1456: v1456(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146b: v146b = AND v1456(0xffffffffffffffffffffffffffffffffffffffff), v1455
    0x146d: MSTORE v143d(0x0), v146b
    0x146e: v146e(0x20) = CONST 
    0x1470: v1470(0x20) = ADD v146e(0x20), v143d(0x0)
    0x1473: MSTORE v1470(0x20), v143b(0x6)
    0x1474: v1474(0x20) = CONST 
    0x1476: v1476(0x40) = ADD v1474(0x20), v1470(0x20)
    0x1477: v1477(0x0) = CONST 
    0x1479: v1479 = SHA3 v1477(0x0), v1476(0x40)
    0x147a: v147a = SLOAD v1479
    0x147b: v147b = LT v147a, v143a
    0x147c: v147c = ISZERO v147b
    0x147d: v147d = ISZERO v147c
    0x147e: v147e = ISZERO v147d
    0x147f: v147f(0x1487) = CONST 
    0x1482: JUMPI v147f(0x1487), v147e

    Begin block 0x1483
    prev=[0x1437], succ=[]
    =================================
    0x1483: v1483(0x0) = CONST 
    0x1486: REVERT v1483(0x0), v1483(0x0)

    Begin block 0x1487
    prev=[0x1437], succ=[0x14d2]
    =================================
    0x1488: v1488(0x14d2) = CONST 
    0x148b: v148b(0x6) = CONST 
    0x148d: v148d(0x0) = CONST 
    0x148f: v148f = CALLER 
    0x1490: v1490(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a5: v14a5 = AND v1490(0xffffffffffffffffffffffffffffffffffffffff), v148f
    0x14a6: v14a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14bb: v14bb = AND v14a6(0xffffffffffffffffffffffffffffffffffffffff), v14a5
    0x14bd: MSTORE v148d(0x0), v14bb
    0x14be: v14be(0x20) = CONST 
    0x14c0: v14c0(0x20) = ADD v14be(0x20), v148d(0x0)
    0x14c3: MSTORE v14c0(0x20), v148b(0x6)
    0x14c4: v14c4(0x20) = CONST 
    0x14c6: v14c6(0x40) = ADD v14c4(0x20), v14c0(0x20)
    0x14c7: v14c7(0x0) = CONST 
    0x14c9: v14c9 = SHA3 v14c7(0x0), v14c6(0x40)
    0x14ca: v14ca = SLOAD v14c9
    0x14cb: v14cb(0x5) = CONST 
    0x14cd: v14cd = SLOAD v14cb(0x5)
    0x14ce: v14ce(0x1618) = CONST 
    0x14d1: v14d1_0 = CALLPRIVATE v14ce(0x1618), v14cd, v14ca, v1488(0x14d2)

    Begin block 0x14d2
    prev=[0x1487], succ=[0x6f1]
    =================================
    0x14d3: v14d3(0x6) = CONST 
    0x14d5: v14d5(0x0) = CONST 
    0x14d7: v14d7 = CALLER 
    0x14d8: v14d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ed: v14ed = AND v14d8(0xffffffffffffffffffffffffffffffffffffffff), v14d7
    0x14ee: v14ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1503: v1503 = AND v14ee(0xffffffffffffffffffffffffffffffffffffffff), v14ed
    0x1505: MSTORE v14d5(0x0), v1503
    0x1506: v1506(0x20) = CONST 
    0x1508: v1508(0x20) = ADD v1506(0x20), v14d5(0x0)
    0x150b: MSTORE v1508(0x20), v14d3(0x6)
    0x150c: v150c(0x20) = CONST 
    0x150e: v150e(0x40) = ADD v150c(0x20), v1508(0x20)
    0x150f: v150f(0x0) = CONST 
    0x1511: v1511 = SHA3 v150f(0x0), v150e(0x40)
    0x1514: SSTORE v1511, v14d1_0
    0x1516: v1516(0x6) = CONST 
    0x1518: v1518(0x0) = CONST 
    0x151a: v151a = CALLER 
    0x151b: v151b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1530: v1530 = AND v151b(0xffffffffffffffffffffffffffffffffffffffff), v151a
    0x1531: v1531(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1546: v1546 = AND v1531(0xffffffffffffffffffffffffffffffffffffffff), v1530
    0x1548: MSTORE v1518(0x0), v1546
    0x1549: v1549(0x20) = CONST 
    0x154b: v154b(0x20) = ADD v1549(0x20), v1518(0x0)
    0x154e: MSTORE v154b(0x20), v1516(0x6)
    0x154f: v154f(0x20) = CONST 
    0x1551: v1551(0x40) = ADD v154f(0x20), v154b(0x20)
    0x1552: v1552(0x0) = CONST 
    0x1554: v1554 = SHA3 v1552(0x0), v1551(0x40)
    0x1555: v1555 = SLOAD v1554
    0x1556: v1556(0x5) = CONST 
    0x155a: SSTORE v1556(0x5), v1555
    0x155c: v155c = CALLER 
    0x155d: v155d(0x4) = CONST 
    0x155f: v155f(0x1) = CONST 
    0x1561: v1561(0x100) = CONST 
    0x1564: v1564(0x100) = EXP v1561(0x100), v155f(0x1)
    0x1566: v1566 = SLOAD v155d(0x4)
    0x1568: v1568(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157d: v157d(0xffffffffffffffffffffffffffffffffffffffff00) = MUL v1568(0xffffffffffffffffffffffffffffffffffffffff), v1564(0x100)
    0x157e: v157e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v157d(0xffffffffffffffffffffffffffffffffffffffff00)
    0x157f: v157f = AND v157e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v1566
    0x1582: v1582(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1597: v1597 = AND v1582(0xffffffffffffffffffffffffffffffffffffffff), v155c
    0x1598: v1598 = MUL v1597, v1564(0x100)
    0x1599: v1599 = OR v1598, v157f
    0x159b: SSTORE v155d(0x4), v1599
    0x159d: JUMP v6ea(0x6f1)

    Begin block 0x6f1
    prev=[0x14d2], succ=[]
    =================================
    0x6f2: STOP 

}

function CELLS_TO_MAKE_1_SPERM()() public {
    Begin block 0x6f3
    prev=[], succ=[0x6fb, 0x6ff]
    =================================
    0x6f4: v6f4 = CALLVALUE 
    0x6f6: v6f6 = ISZERO v6f4
    0x6f7: v6f7(0x6ff) = CONST 
    0x6fa: JUMPI v6f7(0x6ff), v6f6

    Begin block 0x6fb
    prev=[0x6f3], succ=[]
    =================================
    0x6fb: v6fb(0x0) = CONST 
    0x6fe: REVERT v6fb(0x0), v6fb(0x0)

    Begin block 0x6ff
    prev=[0x6f3], succ=[0x159e]
    =================================
    0x701: v701(0x708) = CONST 
    0x704: v704(0x159e) = CONST 
    0x707: JUMP v704(0x159e)

    Begin block 0x159e
    prev=[0x6ff], succ=[0x708]
    =================================
    0x159f: v159f(0x0) = CONST 
    0x15a1: v15a1 = SLOAD v159f(0x0)
    0x15a3: JUMP v701(0x708)

    Begin block 0x708
    prev=[0x159e], succ=[]
    =================================
    0x709: v709(0x40) = CONST 
    0x70b: v70b = MLOAD v709(0x40)
    0x70f: MSTORE v70b, v15a1
    0x710: v710(0x20) = CONST 
    0x712: v712 = ADD v710(0x20), v70b
    0x716: v716(0x40) = CONST 
    0x718: v718 = MLOAD v716(0x40)
    0x71b: v71b = SUB v712, v718
    0x71d: RETURN v718, v71b

}

function 0xd17(vd17arg0, vd17arg1, vd17arg2, vd17arg3) private {
    Begin block 0xd17
    prev=[], succ=[0xd28]
    =================================
    0xd18: vd18(0x0) = CONST 
    0xd1a: vd1a(0xd61) = CONST 
    0xd1d: vd1d(0xd28) = CONST 
    0xd20: vd20(0x2) = CONST 
    0xd22: vd22 = SLOAD vd20(0x2)
    0xd24: vd24(0x15dd) = CONST 
    0xd27: vd27_0 = CALLPRIVATE vd24(0x15dd), vd17arg0, vd22, vd1d(0xd28)

    Begin block 0xd28
    prev=[0xd17], succ=[0xd40]
    =================================
    0xd29: vd29(0xd5c) = CONST 
    0xd2c: vd2c(0x3) = CONST 
    0xd2e: vd2e = SLOAD vd2c(0x3)
    0xd2f: vd2f(0xd57) = CONST 
    0xd32: vd32(0xd51) = CONST 
    0xd35: vd35(0xd40) = CONST 
    0xd38: vd38(0x2) = CONST 
    0xd3a: vd3a = SLOAD vd38(0x2)
    0xd3c: vd3c(0x15dd) = CONST 
    0xd3f: vd3f_0 = CALLPRIVATE vd3c(0x15dd), vd17arg1, vd3a, vd35(0xd40)

    Begin block 0xd40
    prev=[0xd28], succ=[0xd4c]
    =================================
    0xd41: vd41(0xd4c) = CONST 
    0xd44: vd44(0x3) = CONST 
    0xd46: vd46 = SLOAD vd44(0x3)
    0xd48: vd48(0x15dd) = CONST 
    0xd4b: vd4b_0 = CALLPRIVATE vd48(0x15dd), vd17arg2, vd46, vd41(0xd4c)

    Begin block 0xd4c
    prev=[0xd40], succ=[0xd51]
    =================================
    0xd4d: vd4d(0x15bf) = CONST 
    0xd50: vd50_0 = CALLPRIVATE vd4d(0x15bf), vd4b_0, vd3f_0, vd32(0xd51)

    Begin block 0xd51
    prev=[0xd4c], succ=[0xd57]
    =================================
    0xd53: vd53(0x15a4) = CONST 
    0xd56: vd56_0 = CALLPRIVATE vd53(0x15a4), vd17arg2, vd50_0, vd2f(0xd57)

    Begin block 0xd57
    prev=[0xd51], succ=[0xd5c]
    =================================
    0xd58: vd58(0x15bf) = CONST 
    0xd5b: vd5b_0 = CALLPRIVATE vd58(0x15bf), vd56_0, vd2e, vd29(0xd5c)

    Begin block 0xd5c
    prev=[0xd57], succ=[0xd61]
    =================================
    0xd5d: vd5d(0x15a4) = CONST 
    0xd60: vd60_0 = CALLPRIVATE vd5d(0x15a4), vd5b_0, vd27_0, vd1a(0xd61)

    Begin block 0xd61
    prev=[0xd5c], succ=[]
    =================================
    0xd69: RETURNPRIVATE vd17arg3, vd60_0

}

function 0xd76(vd76arg0, vd76arg1) private {
    Begin block 0xd76
    prev=[], succ=[0xdc8]
    =================================
    0xd77: vd77(0x0) = CONST 
    0xd7a: vd7a(0xdcd) = CONST 
    0xd7d: vd7d(0x0) = CONST 
    0xd7f: vd7f = SLOAD vd7d(0x0)
    0xd80: vd80(0xdc8) = CONST 
    0xd83: vd83 = TIMESTAMP 
    0xd84: vd84(0x8) = CONST 
    0xd86: vd86(0x0) = CONST 
    0xd89: vd89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9e: vd9e = AND vd89(0xffffffffffffffffffffffffffffffffffffffff), vd76arg0
    0xd9f: vd9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb4: vdb4 = AND vd9f(0xffffffffffffffffffffffffffffffffffffffff), vd9e
    0xdb6: MSTORE vd86(0x0), vdb4
    0xdb7: vdb7(0x20) = CONST 
    0xdb9: vdb9(0x20) = ADD vdb7(0x20), vd86(0x0)
    0xdbc: MSTORE vdb9(0x20), vd84(0x8)
    0xdbd: vdbd(0x20) = CONST 
    0xdbf: vdbf(0x40) = ADD vdbd(0x20), vdb9(0x20)
    0xdc0: vdc0(0x0) = CONST 
    0xdc2: vdc2 = SHA3 vdc0(0x0), vdbf(0x40)
    0xdc3: vdc3 = SLOAD vdc2
    0xdc4: vdc4(0x1618) = CONST 
    0xdc7: vdc7_0 = CALLPRIVATE vdc4(0x1618), vdc3, vd83, vd80(0xdc8)

    Begin block 0xdc8
    prev=[0xd76], succ=[0xdcd]
    =================================
    0xdc9: vdc9(0x1631) = CONST 
    0xdcc: vdcc_0 = CALLPRIVATE vdc9(0x1631), vdc7_0, vd7f, vd7a(0xdcd)

    Begin block 0xdcd
    prev=[0xdc8], succ=[0xe18]
    =================================
    0xdd0: vdd0(0xe18) = CONST 
    0xdd4: vdd4(0x6) = CONST 
    0xdd6: vdd6(0x0) = CONST 
    0xdd9: vdd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdee: vdee = AND vdd9(0xffffffffffffffffffffffffffffffffffffffff), vd76arg0
    0xdef: vdef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe04: ve04 = AND vdef(0xffffffffffffffffffffffffffffffffffffffff), vdee
    0xe06: MSTORE vdd6(0x0), ve04
    0xe07: ve07(0x20) = CONST 
    0xe09: ve09(0x20) = ADD ve07(0x20), vdd6(0x0)
    0xe0c: MSTORE ve09(0x20), vdd4(0x6)
    0xe0d: ve0d(0x20) = CONST 
    0xe0f: ve0f(0x40) = ADD ve0d(0x20), ve09(0x20)
    0xe10: ve10(0x0) = CONST 
    0xe12: ve12 = SHA3 ve10(0x0), ve0f(0x40)
    0xe13: ve13 = SLOAD ve12
    0xe14: ve14(0x15dd) = CONST 
    0xe17: ve17_0 = CALLPRIVATE ve14(0x15dd), ve13, vdcc_0, vdd0(0xe18)

    Begin block 0xe18
    prev=[0xdcd], succ=[]
    =================================
    0xe1f: RETURNPRIVATE vd76arg1, ve17_0

}

function 0xe56(ve56arg0, ve56arg1) private {
    Begin block 0xe56
    prev=[], succ=[0xe66]
    =================================
    0xe57: ve57(0x0) = CONST 
    0xe59: ve59(0xe6d) = CONST 
    0xe5c: ve5c(0xe66) = CONST 
    0xe60: ve60(0x4) = CONST 
    0xe62: ve62(0x15dd) = CONST 
    0xe65: ve65_0 = CALLPRIVATE ve62(0x15dd), ve60(0x4), ve56arg0, ve5c(0xe66)

    Begin block 0xe66
    prev=[0xe56], succ=[0xe6d]
    =================================
    0xe67: ve67(0x64) = CONST 
    0xe69: ve69(0x15a4) = CONST 
    0xe6c: ve6c_0 = CALLPRIVATE ve69(0x15a4), ve67(0x64), ve65_0, ve59(0xe6d)

    Begin block 0xe6d
    prev=[0xe66], succ=[]
    =================================
    0xe73: RETURNPRIVATE ve56arg1, ve6c_0

}

function 0xe74(ve74arg0, ve74arg1) private {
    Begin block 0xe74
    prev=[], succ=[0xe9a]
    =================================
    0xe75: ve75(0x0) = CONST 
    0xe77: ve77(0xe9a) = CONST 
    0xe7b: ve7b(0xa) = CONST 
    0xe7d: ve7d = SLOAD ve7b(0xa)
    0xe7e: ve7e = ADDRESS 
    0xe7f: ve7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe94: ve94 = AND ve7f(0xffffffffffffffffffffffffffffffffffffffff), ve7e
    0xe95: ve95 = BALANCE ve94
    0xe96: ve96(0xd17) = CONST 
    0xe99: ve99_0 = CALLPRIVATE ve96(0xd17), ve95, ve7d, ve74arg0, ve77(0xe9a)

    Begin block 0xe9a
    prev=[0xe74], succ=[]
    =================================
    0xea0: RETURNPRIVATE ve74arg1, ve99_0

}

function 0xeb9(veb9arg0) private {
    Begin block 0xeb9
    prev=[], succ=[0xed2, 0xed6]
    =================================
    0xeba: veba(0x0) = CONST 
    0xebc: vebc(0x4) = CONST 
    0xebe: vebe(0x0) = CONST 
    0xec1: vec1 = SLOAD vebc(0x4)
    0xec3: vec3(0x100) = CONST 
    0xec6: vec6(0x1) = EXP vec3(0x100), vebe(0x0)
    0xec8: vec8 = DIV vec1, vec6(0x1)
    0xec9: vec9(0xff) = CONST 
    0xecb: vecb = AND vec9(0xff), vec8
    0xecc: vecc = ISZERO vecb
    0xecd: vecd = ISZERO vecc
    0xece: vece(0xed6) = CONST 
    0xed1: JUMPI vece(0xed6), vecd

    Begin block 0xed2
    prev=[0xeb9], succ=[]
    =================================
    0xed2: ved2(0x0) = CONST 
    0xed5: REVERT ved2(0x0), ved2(0x0)

    Begin block 0xed6
    prev=[0xeb9], succ=[0xefb]
    =================================
    0xed7: ved7(0xf00) = CONST 
    0xeda: veda = CALLVALUE 
    0xedb: vedb(0xefb) = CONST 
    0xede: vede = ADDRESS 
    0xedf: vedf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef4: vef4 = AND vedf(0xffffffffffffffffffffffffffffffffffffffff), vede
    0xef5: vef5 = BALANCE vef4
    0xef6: vef6 = CALLVALUE 
    0xef7: vef7(0x1618) = CONST 
    0xefa: vefa_0 = CALLPRIVATE vef7(0x1618), vef6, vef5, vedb(0xefb)

    Begin block 0xefb
    prev=[0xed6], succ=[0xf00]
    =================================
    0xefc: vefc(0x12b3) = CONST 
    0xeff: veff_0 = CALLPRIVATE vefc(0x12b3), vefa_0, veda, ved7(0xf00)

    Begin block 0xf00
    prev=[0xefb], succ=[0xf0f]
    =================================
    0xf03: vf03(0xf14) = CONST 
    0xf07: vf07(0xf0f) = CONST 
    0xf0b: vf0b(0xe56) = CONST 
    0xf0e: vf0e_0 = CALLPRIVATE vf0b(0xe56), veff_0, vf07(0xf0f)

    Begin block 0xf0f
    prev=[0xf00], succ=[0xf14]
    =================================
    0xf10: vf10(0x1618) = CONST 
    0xf13: vf13_0 = CALLPRIVATE vf10(0x1618), vf0e_0, veff_0, vf03(0xf14)

    Begin block 0xf14
    prev=[0xf0f], succ=[0xf5f]
    =================================
    0xf17: vf17(0xf5f) = CONST 
    0xf1a: vf1a(0x7) = CONST 
    0xf1c: vf1c(0x0) = CONST 
    0xf1e: vf1e = CALLER 
    0xf1f: vf1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf34: vf34 = AND vf1f(0xffffffffffffffffffffffffffffffffffffffff), vf1e
    0xf35: vf35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4a: vf4a = AND vf35(0xffffffffffffffffffffffffffffffffffffffff), vf34
    0xf4c: MSTORE vf1c(0x0), vf4a
    0xf4d: vf4d(0x20) = CONST 
    0xf4f: vf4f(0x20) = ADD vf4d(0x20), vf1c(0x0)
    0xf52: MSTORE vf4f(0x20), vf1a(0x7)
    0xf53: vf53(0x20) = CONST 
    0xf55: vf55(0x40) = ADD vf53(0x20), vf4f(0x20)
    0xf56: vf56(0x0) = CONST 
    0xf58: vf58 = SHA3 vf56(0x0), vf55(0x40)
    0xf59: vf59 = SLOAD vf58
    0xf5b: vf5b(0x15bf) = CONST 
    0xf5e: vf5e_0 = CALLPRIVATE vf5b(0x15bf), vf13_0, vf59, vf17(0xf5f)

    Begin block 0xf5f
    prev=[0xf14], succ=[0xfe7]
    =================================
    0xf60: vf60(0x7) = CONST 
    0xf62: vf62(0x0) = CONST 
    0xf64: vf64 = CALLER 
    0xf65: vf65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf7a: vf7a = AND vf65(0xffffffffffffffffffffffffffffffffffffffff), vf64
    0xf7b: vf7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf90: vf90 = AND vf7b(0xffffffffffffffffffffffffffffffffffffffff), vf7a
    0xf92: MSTORE vf62(0x0), vf90
    0xf93: vf93(0x20) = CONST 
    0xf95: vf95(0x20) = ADD vf93(0x20), vf62(0x0)
    0xf98: MSTORE vf95(0x20), vf60(0x7)
    0xf99: vf99(0x20) = CONST 
    0xf9b: vf9b(0x40) = ADD vf99(0x20), vf95(0x20)
    0xf9c: vf9c(0x0) = CONST 
    0xf9e: vf9e = SHA3 vf9c(0x0), vf9b(0x40)
    0xfa1: SSTORE vf9e, vf5e_0
    0xfa3: vfa3(0x4) = CONST 
    0xfa5: vfa5(0x1) = CONST 
    0xfa8: vfa8 = SLOAD vfa3(0x4)
    0xfaa: vfaa(0x100) = CONST 
    0xfad: vfad(0x100) = EXP vfaa(0x100), vfa5(0x1)
    0xfaf: vfaf = DIV vfa8, vfad(0x100)
    0xfb0: vfb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc5: vfc5 = AND vfb0(0xffffffffffffffffffffffffffffffffffffffff), vfaf
    0xfc6: vfc6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfdb: vfdb = AND vfc6(0xffffffffffffffffffffffffffffffffffffffff), vfc5
    0xfdc: vfdc(0x8fc) = CONST 
    0xfdf: vfdf(0xfe7) = CONST 
    0xfe2: vfe2 = CALLVALUE 
    0xfe3: vfe3(0xe56) = CONST 
    0xfe6: vfe6_0 = CALLPRIVATE vfe3(0xe56), vfe2, vfdf(0xfe7)

    Begin block 0xfe7
    prev=[0xf5f], succ=[0x1009, 0x1012]
    =================================
    0xfea: vfea = ISZERO vfe6_0
    0xfeb: vfeb = MUL vfea, vfdc(0x8fc)
    0xfed: vfed(0x40) = CONST 
    0xfef: vfef = MLOAD vfed(0x40)
    0xff0: vff0(0x0) = CONST 
    0xff2: vff2(0x40) = CONST 
    0xff4: vff4 = MLOAD vff2(0x40)
    0xff7: vff7 = SUB vfef, vff4
    0xffc: vffc = CALL vfeb, vfdb, vfe6_0, vff4, vff7, vff4, vff0(0x0)
    0x1002: v1002 = ISZERO vffc
    0x1004: v1004 = ISZERO v1002
    0x1005: v1005(0x1012) = CONST 
    0x1008: JUMPI v1005(0x1012), v1004

    Begin block 0x1009
    prev=[0xfe7], succ=[]
    =================================
    0x1009: v1009 = RETURNDATASIZE 
    0x100a: v100a(0x0) = CONST 
    0x100d: RETURNDATACOPY v100a(0x0), v100a(0x0), v1009
    0x100e: v100e = RETURNDATASIZE 
    0x100f: v100f(0x0) = CONST 
    0x1011: REVERT v100f(0x0), v100e

    Begin block 0x1012
    prev=[0xfe7], succ=[]
    =================================
    0x1015: RETURNPRIVATE veb9arg0

}

