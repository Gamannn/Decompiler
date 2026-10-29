// ---- Gigahorse recovered facts ----
// Contract: b05_contract_066
// Public functions (21):
//   authorize()  [0xababa4a7]
//   backEndOperator()  [0x50895ff]
//   buyPrice()  [0x8620410b]
//   endPreICO()  [0x77f3293a]
//   euroPrice()  [0x702cb4c3]
//   fallback()  [0x00000000]
//   hardCap1Stage()  [0xcb76b172]
//   investedEther(address)  [0x274448ff]
//   investors()  [0x8ac27f5f]
//   isPreICO()  [0xb60f5b91]
//   owner()  [0x8da5cb5b]
//   setBackEndAddress(address)  [0xb701dc14]
//   setBuyPrice(uint256)  [0x63ae8d6c]
//   setEndSale(uint256)  [0xfb3ab12b]
//   setStartSale(uint256)  [0xba8029bb]
//   soldTokens()  [0x5ed9ebfc]
//   startPreICO()  [0xbc40b52a]
//   token()  [0xfc0c546a]
//   transferEthFromContract(address,uint256)  [0x31198d19]
//   weisRaised()  [0xda5f838d]
//   whitelist(address)  [0x9b19251a]
// Storage (15 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
// Access-guarded functions (5):
//   fallback() guarded by stor0x2_0_19 [owner/access-guarded]
//   setBackEndAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setBuyPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setBuyPrice(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setEndSale(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setStartSale(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x19e4c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xcc4c: vcc4c(0x19e4c) = CONST 
    0xcc6c: JUMPI vcc4c(0x19e4c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1a84c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x50895ff) = CONST 
    0x3c: v3c = EQ v37(0x50895ff), v35
    0xd64c: vd64c(0x1a84c) = CONST 
    0xd66c: JUMPI vd64c(0x1a84c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1b24c]
    =================================
    0x42: v42(0x274448ff) = CONST 
    0x47: v47 = EQ v42(0x274448ff), v35
    0xe04c: ve04c(0x1b24c) = CONST 
    0xe06c: JUMPI ve04c(0x1b24c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1bc4c]
    =================================
    0x4d: v4d(0x31198d19) = CONST 
    0x52: v52 = EQ v4d(0x31198d19), v35
    0xea4c: vea4c(0x1bc4c) = CONST 
    0xea6c: JUMPI vea4c(0x1bc4c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1c64c]
    =================================
    0x58: v58(0x5ed9ebfc) = CONST 
    0x5d: v5d = EQ v58(0x5ed9ebfc), v35
    0xf44c: vf44c(0x1c64c) = CONST 
    0xf46c: JUMPI vf44c(0x1c64c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1d04c]
    =================================
    0x63: v63(0x63ae8d6c) = CONST 
    0x68: v68 = EQ v63(0x63ae8d6c), v35
    0xfe4c: vfe4c(0x1d04c) = CONST 
    0xfe6c: JUMPI vfe4c(0x1d04c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1da4c]
    =================================
    0x6e: v6e(0x702cb4c3) = CONST 
    0x73: v73 = EQ v6e(0x702cb4c3), v35
    0x1084c: v1084c(0x1da4c) = CONST 
    0x1086c: JUMPI v1084c(0x1da4c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1e44c]
    =================================
    0x79: v79(0x77f3293a) = CONST 
    0x7e: v7e = EQ v79(0x77f3293a), v35
    0x1124c: v1124c(0x1e44c) = CONST 
    0x1126c: JUMPI v1124c(0x1e44c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1ee4c]
    =================================
    0x84: v84(0x8620410b) = CONST 
    0x89: v89 = EQ v84(0x8620410b), v35
    0x11c4c: v11c4c(0x1ee4c) = CONST 
    0x11c6c: JUMPI v11c4c(0x1ee4c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x1f84c]
    =================================
    0x8f: v8f(0x8ac27f5f) = CONST 
    0x94: v94 = EQ v8f(0x8ac27f5f), v35
    0x1264c: v1264c(0x1f84c) = CONST 
    0x1266c: JUMPI v1264c(0x1f84c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x2024c]
    =================================
    0x9a: v9a(0x8da5cb5b) = CONST 
    0x9f: v9f = EQ v9a(0x8da5cb5b), v35
    0x1304c: v1304c(0x2024c) = CONST 
    0x1306c: JUMPI v1304c(0x2024c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x20c4c]
    =================================
    0xa5: va5(0x9b19251a) = CONST 
    0xaa: vaa = EQ va5(0x9b19251a), v35
    0x13a4c: v13a4c(0x20c4c) = CONST 
    0x13a6c: JUMPI v13a4c(0x20c4c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x2164c]
    =================================
    0xb0: vb0(0xababa4a7) = CONST 
    0xb5: vb5 = EQ vb0(0xababa4a7), v35
    0x1444c: v1444c(0x2164c) = CONST 
    0x1446c: JUMPI v1444c(0x2164c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x2204c]
    =================================
    0xbb: vbb(0xb60f5b91) = CONST 
    0xc0: vc0 = EQ vbb(0xb60f5b91), v35
    0x14e4c: v14e4c(0x2204c) = CONST 
    0x14e6c: JUMPI v14e4c(0x2204c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x22a4c]
    =================================
    0xc6: vc6(0xb701dc14) = CONST 
    0xcb: vcb = EQ vc6(0xb701dc14), v35
    0x1584c: v1584c(0x22a4c) = CONST 
    0x1586c: JUMPI v1584c(0x22a4c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x2344c]
    =================================
    0xd1: vd1(0xba8029bb) = CONST 
    0xd6: vd6 = EQ vd1(0xba8029bb), v35
    0x1624c: v1624c(0x2344c) = CONST 
    0x1626c: JUMPI v1624c(0x2344c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x23e4c]
    =================================
    0xdc: vdc(0xbc40b52a) = CONST 
    0xe1: ve1 = EQ vdc(0xbc40b52a), v35
    0x16c4c: v16c4c(0x23e4c) = CONST 
    0x16c6c: JUMPI v16c4c(0x23e4c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x2484c]
    =================================
    0xe7: ve7(0xcb76b172) = CONST 
    0xec: vec = EQ ve7(0xcb76b172), v35
    0x1764c: v1764c(0x2484c) = CONST 
    0x1766c: JUMPI v1764c(0x2484c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x2524c]
    =================================
    0xf2: vf2(0xda5f838d) = CONST 
    0xf7: vf7 = EQ vf2(0xda5f838d), v35
    0x1804c: v1804c(0x2524c) = CONST 
    0x1806c: JUMPI v1804c(0x2524c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x25c4c]
    =================================
    0xfd: vfd(0xfb3ab12b) = CONST 
    0x102: v102 = EQ vfd(0xfb3ab12b), v35
    0x18a4c: v18a4c(0x25c4c) = CONST 
    0x18a6c: JUMPI v18a4c(0x25c4c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x19e4c, 0x2664c]
    =================================
    0x108: v108(0xfc0c546a) = CONST 
    0x10d: v10d = EQ v108(0xfc0c546a), v35
    0x1944c: v1944c(0x2664c) = CONST 
    0x1946c: JUMPI v1944c(0x2664c), v10d

    Begin block 0x19e4c
    prev=[0x0, 0x107], succ=[]
    =================================
    0x19e6c: v19e6c(0x112) = CONST 
    0x19e8c: CALLPRIVATE v19e6c(0x112)

    Begin block 0x2664c
    prev=[0x107], succ=[]
    =================================
    0x2666c: v2666c(0x755) = CONST 
    0x2668c: CALLPRIVATE v2666c(0x755)

    Begin block 0x25c4c
    prev=[0xfc], succ=[]
    =================================
    0x25c6c: v25c6c(0x728) = CONST 
    0x25c8c: CALLPRIVATE v25c6c(0x728)

    Begin block 0x2524c
    prev=[0xf1], succ=[]
    =================================
    0x2526c: v2526c(0x6fd) = CONST 
    0x2528c: CALLPRIVATE v2526c(0x6fd)

    Begin block 0x2484c
    prev=[0xe6], succ=[]
    =================================
    0x2486c: v2486c(0x6d2) = CONST 
    0x2488c: CALLPRIVATE v2486c(0x6d2)

    Begin block 0x23e4c
    prev=[0xdb], succ=[]
    =================================
    0x23e6c: v23e6c(0x6a7) = CONST 
    0x23e8c: CALLPRIVATE v23e6c(0x6a7)

    Begin block 0x2344c
    prev=[0xd0], succ=[]
    =================================
    0x2346c: v2346c(0x67a) = CONST 
    0x2348c: CALLPRIVATE v2346c(0x67a)

    Begin block 0x22a4c
    prev=[0xc5], succ=[]
    =================================
    0x22a6c: v22a6c(0x637) = CONST 
    0x22a8c: CALLPRIVATE v22a6c(0x637)

    Begin block 0x2204c
    prev=[0xba], succ=[]
    =================================
    0x2206c: v2206c(0x608) = CONST 
    0x2208c: CALLPRIVATE v2206c(0x608)

    Begin block 0x2164c
    prev=[0xaf], succ=[]
    =================================
    0x2166c: v2166c(0x5b1) = CONST 
    0x2168c: CALLPRIVATE v2166c(0x5b1)

    Begin block 0x20c4c
    prev=[0xa4], succ=[]
    =================================
    0x20c6c: v20c6c(0x556) = CONST 
    0x20c8c: CALLPRIVATE v20c6c(0x556)

    Begin block 0x2024c
    prev=[0x99], succ=[]
    =================================
    0x2026c: v2026c(0x4ff) = CONST 
    0x2028c: CALLPRIVATE v2026c(0x4ff)

    Begin block 0x1f84c
    prev=[0x8e], succ=[]
    =================================
    0x1f86c: v1f86c(0x4d4) = CONST 
    0x1f88c: CALLPRIVATE v1f86c(0x4d4)

    Begin block 0x1ee4c
    prev=[0x83], succ=[]
    =================================
    0x1ee6c: v1ee6c(0x4a9) = CONST 
    0x1ee8c: CALLPRIVATE v1ee6c(0x4a9)

    Begin block 0x1e44c
    prev=[0x78], succ=[]
    =================================
    0x1e46c: v1e46c(0x47e) = CONST 
    0x1e48c: CALLPRIVATE v1e46c(0x47e)

    Begin block 0x1da4c
    prev=[0x6d], succ=[]
    =================================
    0x1da6c: v1da6c(0x453) = CONST 
    0x1da8c: CALLPRIVATE v1da6c(0x453)

    Begin block 0x1d04c
    prev=[0x62], succ=[]
    =================================
    0x1d06c: v1d06c(0x426) = CONST 
    0x1d08c: CALLPRIVATE v1d06c(0x426)

    Begin block 0x1c64c
    prev=[0x57], succ=[]
    =================================
    0x1c66c: v1c66c(0x3fb) = CONST 
    0x1c68c: CALLPRIVATE v1c66c(0x3fb)

    Begin block 0x1bc4c
    prev=[0x4c], succ=[]
    =================================
    0x1bc6c: v1bc6c(0x3ae) = CONST 
    0x1bc8c: CALLPRIVATE v1bc6c(0x3ae)

    Begin block 0x1b24c
    prev=[0x41], succ=[]
    =================================
    0x1b26c: v1b26c(0x357) = CONST 
    0x1b28c: CALLPRIVATE v1b26c(0x357)

    Begin block 0x1a84c
    prev=[0xd], succ=[]
    =================================
    0x1a86c: v1a86c(0x300) = CONST 
    0x1a88c: CALLPRIVATE v1a86c(0x300)

}

function fallback()() public {
    Begin block 0x112
    prev=[], succ=[0x1cb, 0x1cf]
    =================================
    0x113: v113(0x2) = CONST 
    0x115: v115(0x0) = CONST 
    0x118: v118 = SLOAD v113(0x2)
    0x11a: v11a(0x100) = CONST 
    0x11d: v11d(0x1) = EXP v11a(0x100), v115(0x0)
    0x11f: v11f = DIV v118, v11d(0x1)
    0x120: v120(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135: v135 = AND v120(0xffffffffffffffffffffffffffffffffffffffff), v11f
    0x136: v136(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b: v14b = AND v136(0xffffffffffffffffffffffffffffffffffffffff), v135
    0x14c: v14c(0x3af32abf) = CONST 
    0x151: v151 = CALLER 
    0x152: v152(0x40) = CONST 
    0x154: v154 = MLOAD v152(0x40)
    0x156: v156(0xffffffff) = CONST 
    0x15b: v15b(0x3af32abf) = AND v156(0xffffffff), v14c(0x3af32abf)
    0x15c: v15c(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x17a: v17a(0x3af32abf00000000000000000000000000000000000000000000000000000000) = MUL v15c(0x100000000000000000000000000000000000000000000000000000000), v15b(0x3af32abf)
    0x17c: MSTORE v154, v17a(0x3af32abf00000000000000000000000000000000000000000000000000000000)
    0x17d: v17d(0x4) = CONST 
    0x17f: v17f = ADD v17d(0x4), v154
    0x182: v182(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197: v197 = AND v182(0xffffffffffffffffffffffffffffffffffffffff), v151
    0x198: v198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad: v1ad = AND v198(0xffffffffffffffffffffffffffffffffffffffff), v197
    0x1af: MSTORE v17f, v1ad
    0x1b0: v1b0(0x20) = CONST 
    0x1b2: v1b2 = ADD v1b0(0x20), v17f
    0x1b6: v1b6(0x20) = CONST 
    0x1b8: v1b8(0x40) = CONST 
    0x1ba: v1ba = MLOAD v1b8(0x40)
    0x1bd: v1bd = SUB v1b2, v1ba
    0x1bf: v1bf(0x0) = CONST 
    0x1c3: v1c3 = EXTCODESIZE v14b
    0x1c4: v1c4 = ISZERO v1c3
    0x1c6: v1c6 = ISZERO v1c4
    0x1c7: v1c7(0x1cf) = CONST 
    0x1ca: JUMPI v1c7(0x1cf), v1c6

    Begin block 0x1cb
    prev=[0x112], succ=[]
    =================================
    0x1cb: v1cb(0x0) = CONST 
    0x1ce: REVERT v1cb(0x0), v1cb(0x0)

    Begin block 0x1cf
    prev=[0x112], succ=[0x1da, 0x1e3]
    =================================
    0x1d1: v1d1 = GAS 
    0x1d2: v1d2 = CALL v1d1, v14b, v1bf(0x0), v1ba, v1bd, v1ba, v1b6(0x20)
    0x1d3: v1d3 = ISZERO v1d2
    0x1d5: v1d5 = ISZERO v1d3
    0x1d6: v1d6(0x1e3) = CONST 
    0x1d9: JUMPI v1d6(0x1e3), v1d5

    Begin block 0x1da
    prev=[0x1cf], succ=[]
    =================================
    0x1da: v1da = RETURNDATASIZE 
    0x1db: v1db(0x0) = CONST 
    0x1de: RETURNDATACOPY v1db(0x0), v1db(0x0), v1da
    0x1df: v1df = RETURNDATASIZE 
    0x1e0: v1e0(0x0) = CONST 
    0x1e2: REVERT v1e0(0x0), v1df

    Begin block 0x1e3
    prev=[0x1cf], succ=[0x1f5, 0x1f9]
    =================================
    0x1e8: v1e8(0x40) = CONST 
    0x1ea: v1ea = MLOAD v1e8(0x40)
    0x1eb: v1eb = RETURNDATASIZE 
    0x1ec: v1ec(0x20) = CONST 
    0x1ef: v1ef = LT v1eb, v1ec(0x20)
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1e3], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1e3], succ=[0x211, 0x215]
    =================================
    0x1fb: v1fb = ADD v1ea, v1eb
    0x1ff: v1ff = MLOAD v1ea
    0x201: v201(0x20) = CONST 
    0x203: v203 = ADD v201(0x20), v1ea
    0x20b: v20b = ISZERO v1ff
    0x20c: v20c = ISZERO v20b
    0x20d: v20d(0x215) = CONST 
    0x210: JUMPI v20d(0x215), v20c

    Begin block 0x211
    prev=[0x1f9], succ=[]
    =================================
    0x211: v211(0x0) = CONST 
    0x214: REVERT v211(0x0), v211(0x0)

    Begin block 0x215
    prev=[0x1f9], succ=[0x21d]
    =================================
    0x216: v216(0x21d) = CONST 
    0x219: v219(0x7ac) = CONST 
    0x21c: v21c_0 = CALLPRIVATE v219(0x7ac), v216(0x21d)

    Begin block 0x21d
    prev=[0x215], succ=[0x224, 0x228]
    =================================
    0x21e: v21e = ISZERO v21c_0
    0x21f: v21f = ISZERO v21e
    0x220: v220(0x228) = CONST 
    0x223: JUMPI v220(0x228), v21f

    Begin block 0x224
    prev=[0x21d], succ=[]
    =================================
    0x224: v224(0x0) = CONST 
    0x227: REVERT v224(0x0), v224(0x0)

    Begin block 0x228
    prev=[0x21d], succ=[0x23e]
    =================================
    0x229: v229(0x23e) = CONST 
    0x22c: v22c(0x64) = CONST 
    0x22e: v22e(0xc) = CONST 
    0x230: v230 = SLOAD v22e(0xc)
    0x231: v231(0x7c7) = CONST 
    0x237: v237(0xffffffff) = CONST 
    0x23c: v23c(0x7c7) = AND v237(0xffffffff), v231(0x7c7)
    0x23d: v23d_0 = CALLPRIVATE v23c(0x7c7), v22c(0x64), v230, v229(0x23e)

    Begin block 0x23e
    prev=[0x228], succ=[0x248, 0x24c]
    =================================
    0x23f: v23f = CALLVALUE 
    0x240: v240 = LT v23f, v23d_0
    0x241: v241 = ISZERO v240
    0x242: v242 = ISZERO v241
    0x243: v243 = ISZERO v242
    0x244: v244(0x24c) = CONST 
    0x247: JUMPI v244(0x24c), v243

    Begin block 0x248
    prev=[0x23e], succ=[]
    =================================
    0x248: v248(0x0) = CONST 
    0x24b: REVERT v248(0x0), v248(0x0)

    Begin block 0x24c
    prev=[0x23e], succ=[0x7ff]
    =================================
    0x24d: v24d(0x256) = CONST 
    0x250: v250 = CALLER 
    0x251: v251 = CALLVALUE 
    0x252: v252(0x7ff) = CONST 
    0x255: JUMP v252(0x7ff)

    Begin block 0x7ff
    prev=[0x24c], succ=[0x823]
    =================================
    0x800: v800(0x0) = CONST 
    0x803: v803(0x831) = CONST 
    0x806: v806(0xc) = CONST 
    0x808: v808 = SLOAD v806(0xc)
    0x809: v809(0x823) = CONST 
    0x80c: v80c(0xde0b6b3a7640000) = CONST 
    0x816: v816(0x7c7) = CONST 
    0x81c: v81c(0xffffffff) = CONST 
    0x821: v821(0x7c7) = AND v81c(0xffffffff), v816(0x7c7)
    0x822: v822_0 = CALLPRIVATE v821(0x7c7), v80c(0xde0b6b3a7640000), v251, v809(0x823)

    Begin block 0x823
    prev=[0x7ff], succ=[0x831]
    =================================
    0x824: v824(0xf00) = CONST 
    0x82a: v82a(0xffffffff) = CONST 
    0x82f: v82f(0xf00) = AND v82a(0xffffffff), v824(0xf00)
    0x830: v830_0 = CALLPRIVATE v82f(0xf00), v808, v822_0, v803(0x831)

    Begin block 0x831
    prev=[0x823], succ=[0x8f4, 0x8f8]
    =================================
    0x834: v834(0x1) = CONST 
    0x836: v836(0x0) = CONST 
    0x839: v839 = SLOAD v834(0x1)
    0x83b: v83b(0x100) = CONST 
    0x83e: v83e(0x1) = EXP v83b(0x100), v836(0x0)
    0x840: v840 = DIV v839, v83e(0x1)
    0x841: v841(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x856: v856 = AND v841(0xffffffffffffffffffffffffffffffffffffffff), v840
    0x857: v857(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86c: v86c = AND v857(0xffffffffffffffffffffffffffffffffffffffff), v856
    0x86d: v86d(0x3aa0396a) = CONST 
    0x874: v874(0x40) = CONST 
    0x876: v876 = MLOAD v874(0x40)
    0x878: v878(0xffffffff) = CONST 
    0x87d: v87d(0x3aa0396a) = AND v878(0xffffffff), v86d(0x3aa0396a)
    0x87e: v87e(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x89c: v89c(0x3aa0396a00000000000000000000000000000000000000000000000000000000) = MUL v87e(0x100000000000000000000000000000000000000000000000000000000), v87d(0x3aa0396a)
    0x89e: MSTORE v876, v89c(0x3aa0396a00000000000000000000000000000000000000000000000000000000)
    0x89f: v89f(0x4) = CONST 
    0x8a1: v8a1 = ADD v89f(0x4), v876
    0x8a4: v8a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8b9: v8b9 = AND v8a4(0xffffffffffffffffffffffffffffffffffffffff), v250
    0x8ba: v8ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cf: v8cf = AND v8ba(0xffffffffffffffffffffffffffffffffffffffff), v8b9
    0x8d1: MSTORE v8a1, v8cf
    0x8d2: v8d2(0x20) = CONST 
    0x8d4: v8d4 = ADD v8d2(0x20), v8a1
    0x8d7: MSTORE v8d4, v830_0
    0x8d8: v8d8(0x20) = CONST 
    0x8da: v8da = ADD v8d8(0x20), v8d4
    0x8df: v8df(0x20) = CONST 
    0x8e1: v8e1(0x40) = CONST 
    0x8e3: v8e3 = MLOAD v8e1(0x40)
    0x8e6: v8e6 = SUB v8da, v8e3
    0x8e8: v8e8(0x0) = CONST 
    0x8ec: v8ec = EXTCODESIZE v86c
    0x8ed: v8ed = ISZERO v8ec
    0x8ef: v8ef = ISZERO v8ed
    0x8f0: v8f0(0x8f8) = CONST 
    0x8f3: JUMPI v8f0(0x8f8), v8ef

    Begin block 0x8f4
    prev=[0x831], succ=[]
    =================================
    0x8f4: v8f4(0x0) = CONST 
    0x8f7: REVERT v8f4(0x0), v8f4(0x0)

    Begin block 0x8f8
    prev=[0x831], succ=[0x903, 0x90c]
    =================================
    0x8fa: v8fa = GAS 
    0x8fb: v8fb = CALL v8fa, v86c, v8e8(0x0), v8e3, v8e6, v8e3, v8df(0x20)
    0x8fc: v8fc = ISZERO v8fb
    0x8fe: v8fe = ISZERO v8fc
    0x8ff: v8ff(0x90c) = CONST 
    0x902: JUMPI v8ff(0x90c), v8fe

    Begin block 0x903
    prev=[0x8f8], succ=[]
    =================================
    0x903: v903 = RETURNDATASIZE 
    0x904: v904(0x0) = CONST 
    0x907: RETURNDATACOPY v904(0x0), v904(0x0), v903
    0x908: v908 = RETURNDATASIZE 
    0x909: v909(0x0) = CONST 
    0x90b: REVERT v909(0x0), v908

    Begin block 0x90c
    prev=[0x8f8], succ=[0x91e, 0x922]
    =================================
    0x911: v911(0x40) = CONST 
    0x913: v913 = MLOAD v911(0x40)
    0x914: v914 = RETURNDATASIZE 
    0x915: v915(0x20) = CONST 
    0x918: v918 = LT v914, v915(0x20)
    0x919: v919 = ISZERO v918
    0x91a: v91a(0x922) = CONST 
    0x91d: JUMPI v91a(0x922), v919

    Begin block 0x91e
    prev=[0x90c], succ=[]
    =================================
    0x91e: v91e(0x0) = CONST 
    0x921: REVERT v91e(0x0), v91e(0x0)

    Begin block 0x922
    prev=[0x90c], succ=[0x949]
    =================================
    0x924: v924 = ADD v913, v914
    0x928: v928 = MLOAD v913
    0x92a: v92a(0x20) = CONST 
    0x92c: v92c = ADD v92a(0x20), v913
    0x935: v935(0x949) = CONST 
    0x939: v939(0xe) = CONST 
    0x93b: v93b = SLOAD v939(0xe)
    0x93c: v93c(0xaa9) = CONST 
    0x942: v942(0xffffffff) = CONST 
    0x947: v947(0xaa9) = AND v942(0xffffffff), v93c(0xaa9)
    0x948: v948_0 = CALLPRIVATE v947(0xaa9), v830_0, v93b, v935(0x949)

    Begin block 0x949
    prev=[0x922], succ=[0x963]
    =================================
    0x94a: v94a(0xe) = CONST 
    0x94e: SSTORE v94a(0xe), v948_0
    0x950: v950(0x963) = CONST 
    0x953: v953(0xfa) = CONST 
    0x956: v956(0xf00) = CONST 
    0x95c: v95c(0xffffffff) = CONST 
    0x961: v961(0xf00) = AND v95c(0xffffffff), v956(0xf00)
    0x962: v962_0 = CALLPRIVATE v961(0xf00), v953(0xfa), v830_0, v950(0x963)

    Begin block 0x963
    prev=[0x949], succ=[0xa48, 0xa4c]
    =================================
    0x966: v966(0x1) = CONST 
    0x968: v968(0x0) = CONST 
    0x96b: v96b = SLOAD v966(0x1)
    0x96d: v96d(0x100) = CONST 
    0x970: v970(0x1) = EXP v96d(0x100), v968(0x0)
    0x972: v972 = DIV v96b, v970(0x1)
    0x973: v973(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x988: v988 = AND v973(0xffffffffffffffffffffffffffffffffffffffff), v972
    0x989: v989(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x99e: v99e = AND v989(0xffffffffffffffffffffffffffffffffffffffff), v988
    0x99f: v99f(0x3aa0396a) = CONST 
    0x9a4: v9a4(0x4) = CONST 
    0x9a6: v9a6(0x0) = CONST 
    0x9a9: v9a9 = SLOAD v9a4(0x4)
    0x9ab: v9ab(0x100) = CONST 
    0x9ae: v9ae(0x1) = EXP v9ab(0x100), v9a6(0x0)
    0x9b0: v9b0 = DIV v9a9, v9ae(0x1)
    0x9b1: v9b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c6: v9c6 = AND v9b1(0xffffffffffffffffffffffffffffffffffffffff), v9b0
    0x9c8: v9c8(0x40) = CONST 
    0x9ca: v9ca = MLOAD v9c8(0x40)
    0x9cc: v9cc(0xffffffff) = CONST 
    0x9d1: v9d1(0x3aa0396a) = AND v9cc(0xffffffff), v99f(0x3aa0396a)
    0x9d2: v9d2(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x9f0: v9f0(0x3aa0396a00000000000000000000000000000000000000000000000000000000) = MUL v9d2(0x100000000000000000000000000000000000000000000000000000000), v9d1(0x3aa0396a)
    0x9f2: MSTORE v9ca, v9f0(0x3aa0396a00000000000000000000000000000000000000000000000000000000)
    0x9f3: v9f3(0x4) = CONST 
    0x9f5: v9f5 = ADD v9f3(0x4), v9ca
    0x9f8: v9f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa0d: va0d = AND v9f8(0xffffffffffffffffffffffffffffffffffffffff), v9c6
    0xa0e: va0e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa23: va23 = AND va0e(0xffffffffffffffffffffffffffffffffffffffff), va0d
    0xa25: MSTORE v9f5, va23
    0xa26: va26(0x20) = CONST 
    0xa28: va28 = ADD va26(0x20), v9f5
    0xa2b: MSTORE va28, v962_0
    0xa2c: va2c(0x20) = CONST 
    0xa2e: va2e = ADD va2c(0x20), va28
    0xa33: va33(0x20) = CONST 
    0xa35: va35(0x40) = CONST 
    0xa37: va37 = MLOAD va35(0x40)
    0xa3a: va3a = SUB va2e, va37
    0xa3c: va3c(0x0) = CONST 
    0xa40: va40 = EXTCODESIZE v99e
    0xa41: va41 = ISZERO va40
    0xa43: va43 = ISZERO va41
    0xa44: va44(0xa4c) = CONST 
    0xa47: JUMPI va44(0xa4c), va43

    Begin block 0xa48
    prev=[0x963], succ=[]
    =================================
    0xa48: va48(0x0) = CONST 
    0xa4b: REVERT va48(0x0), va48(0x0)

    Begin block 0xa4c
    prev=[0x963], succ=[0xa57, 0xa60]
    =================================
    0xa4e: va4e = GAS 
    0xa4f: va4f = CALL va4e, v99e, va3c(0x0), va37, va3a, va37, va33(0x20)
    0xa50: va50 = ISZERO va4f
    0xa52: va52 = ISZERO va50
    0xa53: va53(0xa60) = CONST 
    0xa56: JUMPI va53(0xa60), va52

    Begin block 0xa57
    prev=[0xa4c], succ=[]
    =================================
    0xa57: va57 = RETURNDATASIZE 
    0xa58: va58(0x0) = CONST 
    0xa5b: RETURNDATACOPY va58(0x0), va58(0x0), va57
    0xa5c: va5c = RETURNDATASIZE 
    0xa5d: va5d(0x0) = CONST 
    0xa5f: REVERT va5d(0x0), va5c

    Begin block 0xa60
    prev=[0xa4c], succ=[0xa72, 0xa76]
    =================================
    0xa65: va65(0x40) = CONST 
    0xa67: va67 = MLOAD va65(0x40)
    0xa68: va68 = RETURNDATASIZE 
    0xa69: va69(0x20) = CONST 
    0xa6c: va6c = LT va68, va69(0x20)
    0xa6d: va6d = ISZERO va6c
    0xa6e: va6e(0xa76) = CONST 
    0xa71: JUMPI va6e(0xa76), va6d

    Begin block 0xa72
    prev=[0xa60], succ=[]
    =================================
    0xa72: va72(0x0) = CONST 
    0xa75: REVERT va72(0x0), va72(0x0)

    Begin block 0xa76
    prev=[0xa60], succ=[0xa9d]
    =================================
    0xa78: va78 = ADD va67, va68
    0xa7c: va7c = MLOAD va67
    0xa7e: va7e(0x20) = CONST 
    0xa80: va80 = ADD va7e(0x20), va67
    0xa89: va89(0xa9d) = CONST 
    0xa8d: va8d(0xa) = CONST 
    0xa8f: va8f = SLOAD va8d(0xa)
    0xa90: va90(0xaa9) = CONST 
    0xa96: va96(0xffffffff) = CONST 
    0xa9b: va9b(0xaa9) = AND va96(0xffffffff), va90(0xaa9)
    0xa9c: va9c_0 = CALLPRIVATE va9b(0xaa9), v251, va8f, va89(0xa9d)

    Begin block 0xa9d
    prev=[0xa76], succ=[0x256]
    =================================
    0xa9e: va9e(0xa) = CONST 
    0xaa2: SSTORE va9e(0xa), va9c_0
    0xaa8: JUMP v24d(0x256)

    Begin block 0x256
    prev=[0xa9d], succ=[0x265, 0x269]
    =================================
    0x257: v257(0xb) = CONST 
    0x259: v259 = SLOAD v257(0xb)
    0x25a: v25a(0xe) = CONST 
    0x25c: v25c = SLOAD v25a(0xe)
    0x25d: v25d = GT v25c, v259
    0x25e: v25e = ISZERO v25d
    0x25f: v25f = ISZERO v25e
    0x260: v260 = ISZERO v25f
    0x261: v261(0x269) = CONST 
    0x264: JUMPI v261(0x269), v260

    Begin block 0x265
    prev=[0x256], succ=[]
    =================================
    0x265: v265(0x0) = CONST 
    0x268: REVERT v265(0x0), v265(0x0)

    Begin block 0x269
    prev=[0x256], succ=[0x2bb]
    =================================
    0x26a: v26a(0x2bb) = CONST 
    0x26d: v26d = CALLVALUE 
    0x26e: v26e(0x6) = CONST 
    0x270: v270(0x0) = CONST 
    0x272: v272 = CALLER 
    0x273: v273(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x288: v288 = AND v273(0xffffffffffffffffffffffffffffffffffffffff), v272
    0x289: v289(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29e: v29e = AND v289(0xffffffffffffffffffffffffffffffffffffffff), v288
    0x2a0: MSTORE v270(0x0), v29e
    0x2a1: v2a1(0x20) = CONST 
    0x2a3: v2a3(0x20) = ADD v2a1(0x20), v270(0x0)
    0x2a6: MSTORE v2a3(0x20), v26e(0x6)
    0x2a7: v2a7(0x20) = CONST 
    0x2a9: v2a9(0x40) = ADD v2a7(0x20), v2a3(0x20)
    0x2aa: v2aa(0x0) = CONST 
    0x2ac: v2ac = SHA3 v2aa(0x0), v2a9(0x40)
    0x2ad: v2ad = SLOAD v2ac
    0x2ae: v2ae(0xaa9) = CONST 
    0x2b4: v2b4(0xffffffff) = CONST 
    0x2b9: v2b9(0xaa9) = AND v2b4(0xffffffff), v2ae(0xaa9)
    0x2ba: v2ba_0 = CALLPRIVATE v2b9(0xaa9), v26d, v2ad, v26a(0x2bb)

    Begin block 0x2bb
    prev=[0x269], succ=[]
    =================================
    0x2bc: v2bc(0x6) = CONST 
    0x2be: v2be(0x0) = CONST 
    0x2c0: v2c0 = CALLER 
    0x2c1: v2c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d6: v2d6 = AND v2c1(0xffffffffffffffffffffffffffffffffffffffff), v2c0
    0x2d7: v2d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ec: v2ec = AND v2d7(0xffffffffffffffffffffffffffffffffffffffff), v2d6
    0x2ee: MSTORE v2be(0x0), v2ec
    0x2ef: v2ef(0x20) = CONST 
    0x2f1: v2f1(0x20) = ADD v2ef(0x20), v2be(0x0)
    0x2f4: MSTORE v2f1(0x20), v2bc(0x6)
    0x2f5: v2f5(0x20) = CONST 
    0x2f7: v2f7(0x40) = ADD v2f5(0x20), v2f1(0x20)
    0x2f8: v2f8(0x0) = CONST 
    0x2fa: v2fa = SHA3 v2f8(0x0), v2f7(0x40)
    0x2fd: SSTORE v2fa, v2ba_0
    0x2ff: STOP 

}

function backEndOperator()() public {
    Begin block 0x300
    prev=[], succ=[0x308, 0x30c]
    =================================
    0x301: v301 = CALLVALUE 
    0x303: v303 = ISZERO v301
    0x304: v304(0x30c) = CONST 
    0x307: JUMPI v304(0x30c), v303

    Begin block 0x308
    prev=[0x300], succ=[]
    =================================
    0x308: v308(0x0) = CONST 
    0x30b: REVERT v308(0x0), v308(0x0)

    Begin block 0x30c
    prev=[0x300], succ=[0xac5]
    =================================
    0x30e: v30e(0x315) = CONST 
    0x311: v311(0xac5) = CONST 
    0x314: JUMP v311(0xac5)

    Begin block 0xac5
    prev=[0x30c], succ=[0x315]
    =================================
    0xac6: vac6(0x3) = CONST 
    0xac8: vac8(0x0) = CONST 
    0xacb: vacb = SLOAD vac6(0x3)
    0xacd: vacd(0x100) = CONST 
    0xad0: vad0(0x1) = EXP vacd(0x100), vac8(0x0)
    0xad2: vad2 = DIV vacb, vad0(0x1)
    0xad3: vad3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae8: vae8 = AND vad3(0xffffffffffffffffffffffffffffffffffffffff), vad2
    0xaea: JUMP v30e(0x315)

    Begin block 0x315
    prev=[0xac5], succ=[]
    =================================
    0x316: v316(0x40) = CONST 
    0x318: v318 = MLOAD v316(0x40)
    0x31b: v31b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x330: v330 = AND v31b(0xffffffffffffffffffffffffffffffffffffffff), vae8
    0x331: v331(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x346: v346 = AND v331(0xffffffffffffffffffffffffffffffffffffffff), v330
    0x348: MSTORE v318, v346
    0x349: v349(0x20) = CONST 
    0x34b: v34b = ADD v349(0x20), v318
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = SUB v34b, v351
    0x356: RETURN v351, v354

}

function investedEther(address)() public {
    Begin block 0x357
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x358: v358 = CALLVALUE 
    0x35a: v35a = ISZERO v358
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x357], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x357], succ=[0xaeb]
    =================================
    0x365: v365(0x398) = CONST 
    0x368: v368(0x4) = CONST 
    0x36b: v36b = CALLDATASIZE 
    0x36c: v36c = SUB v36b, v368(0x4)
    0x36e: v36e = ADD v368(0x4), v36c
    0x372: v372 = CALLDATALOAD v368(0x4)
    0x373: v373(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x388: v388 = AND v373(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x38a: v38a(0x20) = CONST 
    0x38c: v38c(0x24) = ADD v38a(0x20), v368(0x4)
    0x394: v394(0xaeb) = CONST 
    0x397: JUMP v394(0xaeb)

    Begin block 0xaeb
    prev=[0x363], succ=[0x398]
    =================================
    0xaec: vaec(0x6) = CONST 
    0xaee: vaee(0x20) = CONST 
    0xaf0: MSTORE vaee(0x20), vaec(0x6)
    0xaf2: vaf2(0x0) = CONST 
    0xaf4: MSTORE vaf2(0x0), v388
    0xaf5: vaf5(0x40) = CONST 
    0xaf7: vaf7(0x0) = CONST 
    0xaf9: vaf9 = SHA3 vaf7(0x0), vaf5(0x40)
    0xafa: vafa(0x0) = CONST 
    0xb00: vb00 = SLOAD vaf9
    0xb02: JUMP v365(0x398)

    Begin block 0x398
    prev=[0xaeb], succ=[]
    =================================
    0x399: v399(0x40) = CONST 
    0x39b: v39b = MLOAD v399(0x40)
    0x39f: MSTORE v39b, vb00
    0x3a0: v3a0(0x20) = CONST 
    0x3a2: v3a2 = ADD v3a0(0x20), v39b
    0x3a6: v3a6(0x40) = CONST 
    0x3a8: v3a8 = MLOAD v3a6(0x40)
    0x3ab: v3ab = SUB v3a2, v3a8
    0x3ad: RETURN v3a8, v3ab

}

function transferEthFromContract(address,uint256)() public {
    Begin block 0x3ae
    prev=[], succ=[0x3b6, 0x3ba]
    =================================
    0x3af: v3af = CALLVALUE 
    0x3b1: v3b1 = ISZERO v3af
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x3ae], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x3ae], succ=[0x3f9]
    =================================
    0x3bc: v3bc(0x3f9) = CONST 
    0x3bf: v3bf(0x4) = CONST 
    0x3c2: v3c2 = CALLDATASIZE 
    0x3c3: v3c3 = SUB v3c2, v3bf(0x4)
    0x3c5: v3c5 = ADD v3bf(0x4), v3c3
    0x3c9: v3c9 = CALLDATALOAD v3bf(0x4)
    0x3ca: v3ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3df: v3df = AND v3ca(0xffffffffffffffffffffffffffffffffffffffff), v3c9
    0x3e1: v3e1(0x20) = CONST 
    0x3e3: v3e3(0x24) = ADD v3e1(0x20), v3bf(0x4)
    0x3e9: v3e9 = CALLDATALOAD v3e3(0x24)
    0x3eb: v3eb(0x20) = CONST 
    0x3ed: v3ed(0x44) = ADD v3eb(0x20), v3e3(0x24)
    0x3f5: v3f5(0xb03) = CONST 
    0x3f8: CALLPRIVATE v3f5(0xb03), v3e9, v3df, v3bc(0x3f9)

    Begin block 0x3f9
    prev=[0x3ba], succ=[]
    =================================
    0x3fa: STOP 

}

function soldTokens()() public {
    Begin block 0x3fb
    prev=[], succ=[0x403, 0x407]
    =================================
    0x3fc: v3fc = CALLVALUE 
    0x3fe: v3fe = ISZERO v3fc
    0x3ff: v3ff(0x407) = CONST 
    0x402: JUMPI v3ff(0x407), v3fe

    Begin block 0x403
    prev=[0x3fb], succ=[]
    =================================
    0x403: v403(0x0) = CONST 
    0x406: REVERT v403(0x0), v403(0x0)

    Begin block 0x407
    prev=[0x3fb], succ=[0xba9]
    =================================
    0x409: v409(0x410) = CONST 
    0x40c: v40c(0xba9) = CONST 
    0x40f: JUMP v40c(0xba9)

    Begin block 0xba9
    prev=[0x407], succ=[0x410]
    =================================
    0xbaa: vbaa(0xe) = CONST 
    0xbac: vbac = SLOAD vbaa(0xe)
    0xbae: JUMP v409(0x410)

    Begin block 0x410
    prev=[0xba9], succ=[]
    =================================
    0x411: v411(0x40) = CONST 
    0x413: v413 = MLOAD v411(0x40)
    0x417: MSTORE v413, vbac
    0x418: v418(0x20) = CONST 
    0x41a: v41a = ADD v418(0x20), v413
    0x41e: v41e(0x40) = CONST 
    0x420: v420 = MLOAD v41e(0x40)
    0x423: v423 = SUB v41a, v420
    0x425: RETURN v420, v423

}

function setBuyPrice(uint256)() public {
    Begin block 0x426
    prev=[], succ=[0x42e, 0x432]
    =================================
    0x427: v427 = CALLVALUE 
    0x429: v429 = ISZERO v427
    0x42a: v42a(0x432) = CONST 
    0x42d: JUMPI v42a(0x432), v429

    Begin block 0x42e
    prev=[0x426], succ=[]
    =================================
    0x42e: v42e(0x0) = CONST 
    0x431: REVERT v42e(0x0), v42e(0x0)

    Begin block 0x432
    prev=[0x426], succ=[0xbaf]
    =================================
    0x434: v434(0x451) = CONST 
    0x437: v437(0x4) = CONST 
    0x43a: v43a = CALLDATASIZE 
    0x43b: v43b = SUB v43a, v437(0x4)
    0x43d: v43d = ADD v437(0x4), v43b
    0x441: v441 = CALLDATALOAD v437(0x4)
    0x443: v443(0x20) = CONST 
    0x445: v445(0x24) = ADD v443(0x20), v437(0x4)
    0x44d: v44d(0xbaf) = CONST 
    0x450: JUMP v44d(0xbaf)

    Begin block 0xbaf
    prev=[0x432], succ=[0xc06, 0xc57]
    =================================
    0xbb0: vbb0(0x3) = CONST 
    0xbb2: vbb2(0x0) = CONST 
    0xbb5: vbb5 = SLOAD vbb0(0x3)
    0xbb7: vbb7(0x100) = CONST 
    0xbba: vbba(0x1) = EXP vbb7(0x100), vbb2(0x0)
    0xbbc: vbbc = DIV vbb5, vbba(0x1)
    0xbbd: vbbd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd2: vbd2 = AND vbbd(0xffffffffffffffffffffffffffffffffffffffff), vbbc
    0xbd3: vbd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe8: vbe8 = AND vbd3(0xffffffffffffffffffffffffffffffffffffffff), vbd2
    0xbe9: vbe9 = CALLER 
    0xbea: vbea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbff: vbff = AND vbea(0xffffffffffffffffffffffffffffffffffffffff), vbe9
    0xc00: vc00 = EQ vbff, vbe8
    0xc02: vc02(0xc57) = CONST 
    0xc05: JUMPI vc02(0xc57), vc00

    Begin block 0xc06
    prev=[0xbaf], succ=[0xc57]
    =================================
    0xc07: vc07(0x0) = CONST 
    0xc0b: vc0b = SLOAD vc07(0x0)
    0xc0d: vc0d(0x100) = CONST 
    0xc10: vc10(0x1) = EXP vc0d(0x100), vc07(0x0)
    0xc12: vc12 = DIV vc0b, vc10(0x1)
    0xc13: vc13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc28: vc28 = AND vc13(0xffffffffffffffffffffffffffffffffffffffff), vc12
    0xc29: vc29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3e: vc3e = AND vc29(0xffffffffffffffffffffffffffffffffffffffff), vc28
    0xc3f: vc3f = CALLER 
    0xc40: vc40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc55: vc55 = AND vc40(0xffffffffffffffffffffffffffffffffffffffff), vc3f
    0xc56: vc56 = EQ vc55, vc3e
    0x32a2: v32a2(0xc57) = CONST 
    0x32c2: JUMP v32a2(0xc57)

    Begin block 0xc57
    prev=[0xbaf, 0xc06], succ=[0xc5e, 0xc62]
    =================================
    0xc57_0x0: vc57_0 = PHI vc00, vc56
    0xc58: vc58 = ISZERO vc57_0
    0xc59: vc59 = ISZERO vc58
    0xc5a: vc5a(0xc62) = CONST 
    0xc5d: JUMPI vc5a(0xc62), vc59

    Begin block 0xc5e
    prev=[0xc57], succ=[]
    =================================
    0xc5e: vc5e(0x0) = CONST 
    0xc61: REVERT vc5e(0x0), vc5e(0x0)

    Begin block 0xc62
    prev=[0xc57], succ=[0xc82, 0xc83]
    =================================
    0xc64: vc64(0xd) = CONST 
    0xc68: SSTORE vc64(0xd), v441
    0xc6a: vc6a(0xc92) = CONST 
    0xc6d: vc6d(0xa) = CONST 
    0xc6f: vc6f(0xd) = CONST 
    0xc71: vc71 = SLOAD vc6f(0xd)
    0xc72: vc72(0xde0b6b3a7640000) = CONST 
    0xc7c: vc7c = ISZERO vc71
    0xc7d: vc7d = ISZERO vc7c
    0xc7e: vc7e(0xc83) = CONST 
    0xc81: JUMPI vc7e(0xc83), vc7d

    Begin block 0xc82
    prev=[0xc62], succ=[]
    =================================
    0xc82: THROW 

    Begin block 0xc83
    prev=[0xc62], succ=[0xf000x426]
    =================================
    0xc84: vc84 = DIV vc72(0xde0b6b3a7640000), vc71
    0xc85: vc85(0xf00) = CONST 
    0xc8b: vc8b(0xffffffff) = CONST 
    0xc90: vc90(0xf00) = AND vc8b(0xffffffff), vc85(0xf00)
    0xc91: JUMP vc90(0xf00)

    Begin block 0xf000x426
    prev=[0xc83], succ=[0xf0d0x426, 0xf0c0x426]
    =================================
    0xf010x426: v426f01(0x0) = CONST 
    0xf060x426: v426f06 = ISZERO vc6d(0xa)
    0xf070x426: v426f07 = ISZERO v426f06
    0xf080x426: v426f08(0xf0d) = CONST 
    0xf0b0x426: JUMPI v426f08(0xf0d), v426f07

    Begin block 0xf0d0x426
    prev=[0xf000x426], succ=[0xc92]
    =================================
    0xf0e0x426: v426f0e = DIV vc84, vc6d(0xa)
    0xf150x426: JUMP vc6a(0xc92)

    Begin block 0xc92
    prev=[0xf0d0x426], succ=[0x451]
    =================================
    0xc93: vc93(0xc) = CONST 
    0xc97: SSTORE vc93(0xc), v426f0e
    0xc99: vc99(0x8e5d322ef7050e99e3845ad9d8b2608b9512de19853d4215b71b7a4ee2993d4f) = CONST 
    0xcba: vcba = TIMESTAMP 
    0xcbb: vcbb(0xd) = CONST 
    0xcbd: vcbd = SLOAD vcbb(0xd)
    0xcbe: vcbe(0x40) = CONST 
    0xcc0: vcc0 = MLOAD vcbe(0x40)
    0xcc4: MSTORE vcc0, vcba
    0xcc5: vcc5(0x20) = CONST 
    0xcc7: vcc7 = ADD vcc5(0x20), vcc0
    0xcca: MSTORE vcc7, vcbd
    0xccb: vccb(0x20) = CONST 
    0xccd: vccd = ADD vccb(0x20), vcc7
    0xcd2: vcd2(0x40) = CONST 
    0xcd4: vcd4 = MLOAD vcd2(0x40)
    0xcd7: vcd7 = SUB vccd, vcd4
    0xcd9: LOG1 vcd4, vcd7, vc99(0x8e5d322ef7050e99e3845ad9d8b2608b9512de19853d4215b71b7a4ee2993d4f)
    0xcdb: JUMP v434(0x451)

    Begin block 0x451
    prev=[0xc92], succ=[]
    =================================
    0x452: STOP 

    Begin block 0xf0c0x426
    prev=[0xf000x426], succ=[]
    =================================
    0xf0c0x426: THROW 

}

function euroPrice()() public {
    Begin block 0x453
    prev=[], succ=[0x45b, 0x45f]
    =================================
    0x454: v454 = CALLVALUE 
    0x456: v456 = ISZERO v454
    0x457: v457(0x45f) = CONST 
    0x45a: JUMPI v457(0x45f), v456

    Begin block 0x45b
    prev=[0x453], succ=[]
    =================================
    0x45b: v45b(0x0) = CONST 
    0x45e: REVERT v45b(0x0), v45b(0x0)

    Begin block 0x45f
    prev=[0x453], succ=[0xcdc]
    =================================
    0x461: v461(0x468) = CONST 
    0x464: v464(0xcdc) = CONST 
    0x467: JUMP v464(0xcdc)

    Begin block 0xcdc
    prev=[0x45f], succ=[0x468]
    =================================
    0xcdd: vcdd(0xd) = CONST 
    0xcdf: vcdf = SLOAD vcdd(0xd)
    0xce1: JUMP v461(0x468)

    Begin block 0x468
    prev=[0xcdc], succ=[]
    =================================
    0x469: v469(0x40) = CONST 
    0x46b: v46b = MLOAD v469(0x40)
    0x46f: MSTORE v46b, vcdf
    0x470: v470(0x20) = CONST 
    0x472: v472 = ADD v470(0x20), v46b
    0x476: v476(0x40) = CONST 
    0x478: v478 = MLOAD v476(0x40)
    0x47b: v47b = SUB v472, v478
    0x47d: RETURN v478, v47b

}

function endPreICO()() public {
    Begin block 0x47e
    prev=[], succ=[0x486, 0x48a]
    =================================
    0x47f: v47f = CALLVALUE 
    0x481: v481 = ISZERO v47f
    0x482: v482(0x48a) = CONST 
    0x485: JUMPI v482(0x48a), v481

    Begin block 0x486
    prev=[0x47e], succ=[]
    =================================
    0x486: v486(0x0) = CONST 
    0x489: REVERT v486(0x0), v486(0x0)

    Begin block 0x48a
    prev=[0x47e], succ=[0xce2]
    =================================
    0x48c: v48c(0x493) = CONST 
    0x48f: v48f(0xce2) = CONST 
    0x492: JUMP v48f(0xce2)

    Begin block 0xce2
    prev=[0x48a], succ=[0x493]
    =================================
    0xce3: vce3(0x8) = CONST 
    0xce5: vce5 = SLOAD vce3(0x8)
    0xce7: JUMP v48c(0x493)

    Begin block 0x493
    prev=[0xce2], succ=[]
    =================================
    0x494: v494(0x40) = CONST 
    0x496: v496 = MLOAD v494(0x40)
    0x49a: MSTORE v496, vce5
    0x49b: v49b(0x20) = CONST 
    0x49d: v49d = ADD v49b(0x20), v496
    0x4a1: v4a1(0x40) = CONST 
    0x4a3: v4a3 = MLOAD v4a1(0x40)
    0x4a6: v4a6 = SUB v49d, v4a3
    0x4a8: RETURN v4a3, v4a6

}

function buyPrice()() public {
    Begin block 0x4a9
    prev=[], succ=[0x4b1, 0x4b5]
    =================================
    0x4aa: v4aa = CALLVALUE 
    0x4ac: v4ac = ISZERO v4aa
    0x4ad: v4ad(0x4b5) = CONST 
    0x4b0: JUMPI v4ad(0x4b5), v4ac

    Begin block 0x4b1
    prev=[0x4a9], succ=[]
    =================================
    0x4b1: v4b1(0x0) = CONST 
    0x4b4: REVERT v4b1(0x0), v4b1(0x0)

    Begin block 0x4b5
    prev=[0x4a9], succ=[0xce8]
    =================================
    0x4b7: v4b7(0x4be) = CONST 
    0x4ba: v4ba(0xce8) = CONST 
    0x4bd: JUMP v4ba(0xce8)

    Begin block 0xce8
    prev=[0x4b5], succ=[0x4be]
    =================================
    0xce9: vce9(0xc) = CONST 
    0xceb: vceb = SLOAD vce9(0xc)
    0xced: JUMP v4b7(0x4be)

    Begin block 0x4be
    prev=[0xce8], succ=[]
    =================================
    0x4bf: v4bf(0x40) = CONST 
    0x4c1: v4c1 = MLOAD v4bf(0x40)
    0x4c5: MSTORE v4c1, vceb
    0x4c6: v4c6(0x20) = CONST 
    0x4c8: v4c8 = ADD v4c6(0x20), v4c1
    0x4cc: v4cc(0x40) = CONST 
    0x4ce: v4ce = MLOAD v4cc(0x40)
    0x4d1: v4d1 = SUB v4c8, v4ce
    0x4d3: RETURN v4ce, v4d1

}

function investors()() public {
    Begin block 0x4d4
    prev=[], succ=[0x4dc, 0x4e0]
    =================================
    0x4d5: v4d5 = CALLVALUE 
    0x4d7: v4d7 = ISZERO v4d5
    0x4d8: v4d8(0x4e0) = CONST 
    0x4db: JUMPI v4d8(0x4e0), v4d7

    Begin block 0x4dc
    prev=[0x4d4], succ=[]
    =================================
    0x4dc: v4dc(0x0) = CONST 
    0x4df: REVERT v4dc(0x0), v4dc(0x0)

    Begin block 0x4e0
    prev=[0x4d4], succ=[0xcee]
    =================================
    0x4e2: v4e2(0x4e9) = CONST 
    0x4e5: v4e5(0xcee) = CONST 
    0x4e8: JUMP v4e5(0xcee)

    Begin block 0xcee
    prev=[0x4e0], succ=[0x4e9]
    =================================
    0xcef: vcef(0x9) = CONST 
    0xcf1: vcf1 = SLOAD vcef(0x9)
    0xcf3: JUMP v4e2(0x4e9)

    Begin block 0x4e9
    prev=[0xcee], succ=[]
    =================================
    0x4ea: v4ea(0x40) = CONST 
    0x4ec: v4ec = MLOAD v4ea(0x40)
    0x4f0: MSTORE v4ec, vcf1
    0x4f1: v4f1(0x20) = CONST 
    0x4f3: v4f3 = ADD v4f1(0x20), v4ec
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc = SUB v4f3, v4f9
    0x4fe: RETURN v4f9, v4fc

}

function owner()() public {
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
    prev=[0x4ff], succ=[0xcf4]
    =================================
    0x50d: v50d(0x514) = CONST 
    0x510: v510(0xcf4) = CONST 
    0x513: JUMP v510(0xcf4)

    Begin block 0xcf4
    prev=[0x50b], succ=[0x514]
    =================================
    0xcf5: vcf5(0x0) = CONST 
    0xcf9: vcf9 = SLOAD vcf5(0x0)
    0xcfb: vcfb(0x100) = CONST 
    0xcfe: vcfe(0x1) = EXP vcfb(0x100), vcf5(0x0)
    0xd00: vd00 = DIV vcf9, vcfe(0x1)
    0xd01: vd01(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd16: vd16 = AND vd01(0xffffffffffffffffffffffffffffffffffffffff), vd00
    0xd18: JUMP v50d(0x514)

    Begin block 0x514
    prev=[0xcf4], succ=[]
    =================================
    0x515: v515(0x40) = CONST 
    0x517: v517 = MLOAD v515(0x40)
    0x51a: v51a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x52f: v52f = AND v51a(0xffffffffffffffffffffffffffffffffffffffff), vd16
    0x530: v530(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x545: v545 = AND v530(0xffffffffffffffffffffffffffffffffffffffff), v52f
    0x547: MSTORE v517, v545
    0x548: v548(0x20) = CONST 
    0x54a: v54a = ADD v548(0x20), v517
    0x54e: v54e(0x40) = CONST 
    0x550: v550 = MLOAD v54e(0x40)
    0x553: v553 = SUB v54a, v550
    0x555: RETURN v550, v553

}

function whitelist(address)() public {
    Begin block 0x556
    prev=[], succ=[0x55e, 0x562]
    =================================
    0x557: v557 = CALLVALUE 
    0x559: v559 = ISZERO v557
    0x55a: v55a(0x562) = CONST 
    0x55d: JUMPI v55a(0x562), v559

    Begin block 0x55e
    prev=[0x556], succ=[]
    =================================
    0x55e: v55e(0x0) = CONST 
    0x561: REVERT v55e(0x0), v55e(0x0)

    Begin block 0x562
    prev=[0x556], succ=[0xd19]
    =================================
    0x564: v564(0x597) = CONST 
    0x567: v567(0x4) = CONST 
    0x56a: v56a = CALLDATASIZE 
    0x56b: v56b = SUB v56a, v567(0x4)
    0x56d: v56d = ADD v567(0x4), v56b
    0x571: v571 = CALLDATALOAD v567(0x4)
    0x572: v572(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x587: v587 = AND v572(0xffffffffffffffffffffffffffffffffffffffff), v571
    0x589: v589(0x20) = CONST 
    0x58b: v58b(0x24) = ADD v589(0x20), v567(0x4)
    0x593: v593(0xd19) = CONST 
    0x596: JUMP v593(0xd19)

    Begin block 0xd19
    prev=[0x562], succ=[0x597]
    =================================
    0xd1a: vd1a(0x5) = CONST 
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: MSTORE vd1c(0x20), vd1a(0x5)
    0xd20: vd20(0x0) = CONST 
    0xd22: MSTORE vd20(0x0), v587
    0xd23: vd23(0x40) = CONST 
    0xd25: vd25(0x0) = CONST 
    0xd27: vd27 = SHA3 vd25(0x0), vd23(0x40)
    0xd28: vd28(0x0) = CONST 
    0xd2c: vd2c = SLOAD vd27
    0xd2e: vd2e(0x100) = CONST 
    0xd31: vd31(0x1) = EXP vd2e(0x100), vd28(0x0)
    0xd33: vd33 = DIV vd2c, vd31(0x1)
    0xd34: vd34(0xff) = CONST 
    0xd36: vd36 = AND vd34(0xff), vd33
    0xd38: JUMP v564(0x597)

    Begin block 0x597
    prev=[0xd19], succ=[]
    =================================
    0x598: v598(0x40) = CONST 
    0x59a: v59a = MLOAD v598(0x40)
    0x59d: v59d = ISZERO vd36
    0x59e: v59e = ISZERO v59d
    0x59f: v59f = ISZERO v59e
    0x5a0: v5a0 = ISZERO v59f
    0x5a2: MSTORE v59a, v5a0
    0x5a3: v5a3(0x20) = CONST 
    0x5a5: v5a5 = ADD v5a3(0x20), v59a
    0x5a9: v5a9(0x40) = CONST 
    0x5ab: v5ab = MLOAD v5a9(0x40)
    0x5ae: v5ae = SUB v5a5, v5ab
    0x5b0: RETURN v5ab, v5ae

}

function authorize()() public {
    Begin block 0x5b1
    prev=[], succ=[0x5b9, 0x5bd]
    =================================
    0x5b2: v5b2 = CALLVALUE 
    0x5b4: v5b4 = ISZERO v5b2
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x5b1], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x5b1], succ=[0xd39]
    =================================
    0x5bf: v5bf(0x5c6) = CONST 
    0x5c2: v5c2(0xd39) = CONST 
    0x5c5: JUMP v5c2(0xd39)

    Begin block 0xd39
    prev=[0x5bd], succ=[0x5c6]
    =================================
    0xd3a: vd3a(0x2) = CONST 
    0xd3c: vd3c(0x0) = CONST 
    0xd3f: vd3f = SLOAD vd3a(0x2)
    0xd41: vd41(0x100) = CONST 
    0xd44: vd44(0x1) = EXP vd41(0x100), vd3c(0x0)
    0xd46: vd46 = DIV vd3f, vd44(0x1)
    0xd47: vd47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5c: vd5c = AND vd47(0xffffffffffffffffffffffffffffffffffffffff), vd46
    0xd5e: JUMP v5bf(0x5c6)

    Begin block 0x5c6
    prev=[0xd39], succ=[]
    =================================
    0x5c7: v5c7(0x40) = CONST 
    0x5c9: v5c9 = MLOAD v5c7(0x40)
    0x5cc: v5cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e1: v5e1 = AND v5cc(0xffffffffffffffffffffffffffffffffffffffff), vd5c
    0x5e2: v5e2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5f7: v5f7 = AND v5e2(0xffffffffffffffffffffffffffffffffffffffff), v5e1
    0x5f9: MSTORE v5c9, v5f7
    0x5fa: v5fa(0x20) = CONST 
    0x5fc: v5fc = ADD v5fa(0x20), v5c9
    0x600: v600(0x40) = CONST 
    0x602: v602 = MLOAD v600(0x40)
    0x605: v605 = SUB v5fc, v602
    0x607: RETURN v602, v605

}

function isPreICO()() public {
    Begin block 0x608
    prev=[], succ=[0x610, 0x614]
    =================================
    0x609: v609 = CALLVALUE 
    0x60b: v60b = ISZERO v609
    0x60c: v60c(0x614) = CONST 
    0x60f: JUMPI v60c(0x614), v60b

    Begin block 0x610
    prev=[0x608], succ=[]
    =================================
    0x610: v610(0x0) = CONST 
    0x613: REVERT v610(0x0), v610(0x0)

    Begin block 0x614
    prev=[0x608], succ=[0x61d]
    =================================
    0x616: v616(0x61d) = CONST 
    0x619: v619(0x7ac) = CONST 
    0x61c: v61c_0 = CALLPRIVATE v619(0x7ac), v616(0x61d)

    Begin block 0x61d
    prev=[0x614], succ=[]
    =================================
    0x61e: v61e(0x40) = CONST 
    0x620: v620 = MLOAD v61e(0x40)
    0x623: v623 = ISZERO v61c_0
    0x624: v624 = ISZERO v623
    0x625: v625 = ISZERO v624
    0x626: v626 = ISZERO v625
    0x628: MSTORE v620, v626
    0x629: v629(0x20) = CONST 
    0x62b: v62b = ADD v629(0x20), v620
    0x62f: v62f(0x40) = CONST 
    0x631: v631 = MLOAD v62f(0x40)
    0x634: v634 = SUB v62b, v631
    0x636: RETURN v631, v634

}

function setBackEndAddress(address)() public {
    Begin block 0x637
    prev=[], succ=[0x63f, 0x643]
    =================================
    0x638: v638 = CALLVALUE 
    0x63a: v63a = ISZERO v638
    0x63b: v63b(0x643) = CONST 
    0x63e: JUMPI v63b(0x643), v63a

    Begin block 0x63f
    prev=[0x637], succ=[]
    =================================
    0x63f: v63f(0x0) = CONST 
    0x642: REVERT v63f(0x0), v63f(0x0)

    Begin block 0x643
    prev=[0x637], succ=[0xd5f]
    =================================
    0x645: v645(0x678) = CONST 
    0x648: v648(0x4) = CONST 
    0x64b: v64b = CALLDATASIZE 
    0x64c: v64c = SUB v64b, v648(0x4)
    0x64e: v64e = ADD v648(0x4), v64c
    0x652: v652 = CALLDATALOAD v648(0x4)
    0x653: v653(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x668: v668 = AND v653(0xffffffffffffffffffffffffffffffffffffffff), v652
    0x66a: v66a(0x20) = CONST 
    0x66c: v66c(0x24) = ADD v66a(0x20), v648(0x4)
    0x674: v674(0xd5f) = CONST 
    0x677: JUMP v674(0xd5f)

    Begin block 0xd5f
    prev=[0x643], succ=[0xdb6, 0xdba]
    =================================
    0xd60: vd60(0x0) = CONST 
    0xd64: vd64 = SLOAD vd60(0x0)
    0xd66: vd66(0x100) = CONST 
    0xd69: vd69(0x1) = EXP vd66(0x100), vd60(0x0)
    0xd6b: vd6b = DIV vd64, vd69(0x1)
    0xd6c: vd6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd81: vd81 = AND vd6c(0xffffffffffffffffffffffffffffffffffffffff), vd6b
    0xd82: vd82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd97: vd97 = AND vd82(0xffffffffffffffffffffffffffffffffffffffff), vd81
    0xd98: vd98 = CALLER 
    0xd99: vd99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdae: vdae = AND vd99(0xffffffffffffffffffffffffffffffffffffffff), vd98
    0xdaf: vdaf = EQ vdae, vd97
    0xdb0: vdb0 = ISZERO vdaf
    0xdb1: vdb1 = ISZERO vdb0
    0xdb2: vdb2(0xdba) = CONST 
    0xdb5: JUMPI vdb2(0xdba), vdb1

    Begin block 0xdb6
    prev=[0xd5f], succ=[]
    =================================
    0xdb6: vdb6(0x0) = CONST 
    0xdb9: REVERT vdb6(0x0), vdb6(0x0)

    Begin block 0xdba
    prev=[0xd5f], succ=[0x678]
    =================================
    0xdbc: vdbc(0x3) = CONST 
    0xdbe: vdbe(0x0) = CONST 
    0xdc0: vdc0(0x100) = CONST 
    0xdc3: vdc3(0x1) = EXP vdc0(0x100), vdbe(0x0)
    0xdc5: vdc5 = SLOAD vdbc(0x3)
    0xdc7: vdc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xddc: vddc(0xffffffffffffffffffffffffffffffffffffffff) = MUL vdc7(0xffffffffffffffffffffffffffffffffffffffff), vdc3(0x1)
    0xddd: vddd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vddc(0xffffffffffffffffffffffffffffffffffffffff)
    0xdde: vdde = AND vddd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vdc5
    0xde1: vde1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf6: vdf6 = AND vde1(0xffffffffffffffffffffffffffffffffffffffff), v668
    0xdf7: vdf7 = MUL vdf6, vdc3(0x1)
    0xdf8: vdf8 = OR vdf7, vdde
    0xdfa: SSTORE vdbc(0x3), vdf8
    0xdfd: JUMP v645(0x678)

    Begin block 0x678
    prev=[0xdba], succ=[]
    =================================
    0x679: STOP 

}

function setStartSale(uint256)() public {
    Begin block 0x67a
    prev=[], succ=[0x682, 0x686]
    =================================
    0x67b: v67b = CALLVALUE 
    0x67d: v67d = ISZERO v67b
    0x67e: v67e(0x686) = CONST 
    0x681: JUMPI v67e(0x686), v67d

    Begin block 0x682
    prev=[0x67a], succ=[]
    =================================
    0x682: v682(0x0) = CONST 
    0x685: REVERT v682(0x0), v682(0x0)

    Begin block 0x686
    prev=[0x67a], succ=[0xdfe]
    =================================
    0x688: v688(0x6a5) = CONST 
    0x68b: v68b(0x4) = CONST 
    0x68e: v68e = CALLDATASIZE 
    0x68f: v68f = SUB v68e, v68b(0x4)
    0x691: v691 = ADD v68b(0x4), v68f
    0x695: v695 = CALLDATALOAD v68b(0x4)
    0x697: v697(0x20) = CONST 
    0x699: v699(0x24) = ADD v697(0x20), v68b(0x4)
    0x6a1: v6a1(0xdfe) = CONST 
    0x6a4: JUMP v6a1(0xdfe)

    Begin block 0xdfe
    prev=[0x686], succ=[0xe55, 0xe59]
    =================================
    0xdff: vdff(0x0) = CONST 
    0xe03: ve03 = SLOAD vdff(0x0)
    0xe05: ve05(0x100) = CONST 
    0xe08: ve08(0x1) = EXP ve05(0x100), vdff(0x0)
    0xe0a: ve0a = DIV ve03, ve08(0x1)
    0xe0b: ve0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe20: ve20 = AND ve0b(0xffffffffffffffffffffffffffffffffffffffff), ve0a
    0xe21: ve21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe36: ve36 = AND ve21(0xffffffffffffffffffffffffffffffffffffffff), ve20
    0xe37: ve37 = CALLER 
    0xe38: ve38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4d: ve4d = AND ve38(0xffffffffffffffffffffffffffffffffffffffff), ve37
    0xe4e: ve4e = EQ ve4d, ve36
    0xe4f: ve4f = ISZERO ve4e
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51(0xe59) = CONST 
    0xe54: JUMPI ve51(0xe59), ve50

    Begin block 0xe55
    prev=[0xdfe], succ=[]
    =================================
    0xe55: ve55(0x0) = CONST 
    0xe58: REVERT ve55(0x0), ve55(0x0)

    Begin block 0xe59
    prev=[0xdfe], succ=[0x6a5]
    =================================
    0xe5b: ve5b(0x7) = CONST 
    0xe5f: SSTORE ve5b(0x7), v695
    0xe62: JUMP v688(0x6a5)

    Begin block 0x6a5
    prev=[0xe59], succ=[]
    =================================
    0x6a6: STOP 

}

function startPreICO()() public {
    Begin block 0x6a7
    prev=[], succ=[0x6af, 0x6b3]
    =================================
    0x6a8: v6a8 = CALLVALUE 
    0x6aa: v6aa = ISZERO v6a8
    0x6ab: v6ab(0x6b3) = CONST 
    0x6ae: JUMPI v6ab(0x6b3), v6aa

    Begin block 0x6af
    prev=[0x6a7], succ=[]
    =================================
    0x6af: v6af(0x0) = CONST 
    0x6b2: REVERT v6af(0x0), v6af(0x0)

    Begin block 0x6b3
    prev=[0x6a7], succ=[0xe63]
    =================================
    0x6b5: v6b5(0x6bc) = CONST 
    0x6b8: v6b8(0xe63) = CONST 
    0x6bb: JUMP v6b8(0xe63)

    Begin block 0xe63
    prev=[0x6b3], succ=[0x6bc]
    =================================
    0xe64: ve64(0x7) = CONST 
    0xe66: ve66 = SLOAD ve64(0x7)
    0xe68: JUMP v6b5(0x6bc)

    Begin block 0x6bc
    prev=[0xe63], succ=[]
    =================================
    0x6bd: v6bd(0x40) = CONST 
    0x6bf: v6bf = MLOAD v6bd(0x40)
    0x6c3: MSTORE v6bf, ve66
    0x6c4: v6c4(0x20) = CONST 
    0x6c6: v6c6 = ADD v6c4(0x20), v6bf
    0x6ca: v6ca(0x40) = CONST 
    0x6cc: v6cc = MLOAD v6ca(0x40)
    0x6cf: v6cf = SUB v6c6, v6cc
    0x6d1: RETURN v6cc, v6cf

}

function hardCap1Stage()() public {
    Begin block 0x6d2
    prev=[], succ=[0x6da, 0x6de]
    =================================
    0x6d3: v6d3 = CALLVALUE 
    0x6d5: v6d5 = ISZERO v6d3
    0x6d6: v6d6(0x6de) = CONST 
    0x6d9: JUMPI v6d6(0x6de), v6d5

    Begin block 0x6da
    prev=[0x6d2], succ=[]
    =================================
    0x6da: v6da(0x0) = CONST 
    0x6dd: REVERT v6da(0x0), v6da(0x0)

    Begin block 0x6de
    prev=[0x6d2], succ=[0xe69]
    =================================
    0x6e0: v6e0(0x6e7) = CONST 
    0x6e3: v6e3(0xe69) = CONST 
    0x6e6: JUMP v6e3(0xe69)

    Begin block 0xe69
    prev=[0x6de], succ=[0x6e7]
    =================================
    0xe6a: ve6a(0xb) = CONST 
    0xe6c: ve6c = SLOAD ve6a(0xb)
    0xe6e: JUMP v6e0(0x6e7)

    Begin block 0x6e7
    prev=[0xe69], succ=[]
    =================================
    0x6e8: v6e8(0x40) = CONST 
    0x6ea: v6ea = MLOAD v6e8(0x40)
    0x6ee: MSTORE v6ea, ve6c
    0x6ef: v6ef(0x20) = CONST 
    0x6f1: v6f1 = ADD v6ef(0x20), v6ea
    0x6f5: v6f5(0x40) = CONST 
    0x6f7: v6f7 = MLOAD v6f5(0x40)
    0x6fa: v6fa = SUB v6f1, v6f7
    0x6fc: RETURN v6f7, v6fa

}

function weisRaised()() public {
    Begin block 0x6fd
    prev=[], succ=[0x705, 0x709]
    =================================
    0x6fe: v6fe = CALLVALUE 
    0x700: v700 = ISZERO v6fe
    0x701: v701(0x709) = CONST 
    0x704: JUMPI v701(0x709), v700

    Begin block 0x705
    prev=[0x6fd], succ=[]
    =================================
    0x705: v705(0x0) = CONST 
    0x708: REVERT v705(0x0), v705(0x0)

    Begin block 0x709
    prev=[0x6fd], succ=[0xe6f]
    =================================
    0x70b: v70b(0x712) = CONST 
    0x70e: v70e(0xe6f) = CONST 
    0x711: JUMP v70e(0xe6f)

    Begin block 0xe6f
    prev=[0x709], succ=[0x712]
    =================================
    0xe70: ve70(0xa) = CONST 
    0xe72: ve72 = SLOAD ve70(0xa)
    0xe74: JUMP v70b(0x712)

    Begin block 0x712
    prev=[0xe6f], succ=[]
    =================================
    0x713: v713(0x40) = CONST 
    0x715: v715 = MLOAD v713(0x40)
    0x719: MSTORE v715, ve72
    0x71a: v71a(0x20) = CONST 
    0x71c: v71c = ADD v71a(0x20), v715
    0x720: v720(0x40) = CONST 
    0x722: v722 = MLOAD v720(0x40)
    0x725: v725 = SUB v71c, v722
    0x727: RETURN v722, v725

}

function setEndSale(uint256)() public {
    Begin block 0x728
    prev=[], succ=[0x730, 0x734]
    =================================
    0x729: v729 = CALLVALUE 
    0x72b: v72b = ISZERO v729
    0x72c: v72c(0x734) = CONST 
    0x72f: JUMPI v72c(0x734), v72b

    Begin block 0x730
    prev=[0x728], succ=[]
    =================================
    0x730: v730(0x0) = CONST 
    0x733: REVERT v730(0x0), v730(0x0)

    Begin block 0x734
    prev=[0x728], succ=[0xe75]
    =================================
    0x736: v736(0x753) = CONST 
    0x739: v739(0x4) = CONST 
    0x73c: v73c = CALLDATASIZE 
    0x73d: v73d = SUB v73c, v739(0x4)
    0x73f: v73f = ADD v739(0x4), v73d
    0x743: v743 = CALLDATALOAD v739(0x4)
    0x745: v745(0x20) = CONST 
    0x747: v747(0x24) = ADD v745(0x20), v739(0x4)
    0x74f: v74f(0xe75) = CONST 
    0x752: JUMP v74f(0xe75)

    Begin block 0xe75
    prev=[0x734], succ=[0xecc, 0xed0]
    =================================
    0xe76: ve76(0x0) = CONST 
    0xe7a: ve7a = SLOAD ve76(0x0)
    0xe7c: ve7c(0x100) = CONST 
    0xe7f: ve7f(0x1) = EXP ve7c(0x100), ve76(0x0)
    0xe81: ve81 = DIV ve7a, ve7f(0x1)
    0xe82: ve82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe97: ve97 = AND ve82(0xffffffffffffffffffffffffffffffffffffffff), ve81
    0xe98: ve98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xead: vead = AND ve98(0xffffffffffffffffffffffffffffffffffffffff), ve97
    0xeae: veae = CALLER 
    0xeaf: veaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec4: vec4 = AND veaf(0xffffffffffffffffffffffffffffffffffffffff), veae
    0xec5: vec5 = EQ vec4, vead
    0xec6: vec6 = ISZERO vec5
    0xec7: vec7 = ISZERO vec6
    0xec8: vec8(0xed0) = CONST 
    0xecb: JUMPI vec8(0xed0), vec7

    Begin block 0xecc
    prev=[0xe75], succ=[]
    =================================
    0xecc: vecc(0x0) = CONST 
    0xecf: REVERT vecc(0x0), vecc(0x0)

    Begin block 0xed0
    prev=[0xe75], succ=[0x753]
    =================================
    0xed2: ved2(0x8) = CONST 
    0xed6: SSTORE ved2(0x8), v743
    0xed9: JUMP v736(0x753)

    Begin block 0x753
    prev=[0xed0], succ=[]
    =================================
    0x754: STOP 

}

function token()() public {
    Begin block 0x755
    prev=[], succ=[0x75d, 0x761]
    =================================
    0x756: v756 = CALLVALUE 
    0x758: v758 = ISZERO v756
    0x759: v759(0x761) = CONST 
    0x75c: JUMPI v759(0x761), v758

    Begin block 0x75d
    prev=[0x755], succ=[]
    =================================
    0x75d: v75d(0x0) = CONST 
    0x760: REVERT v75d(0x0), v75d(0x0)

    Begin block 0x761
    prev=[0x755], succ=[0xeda]
    =================================
    0x763: v763(0x76a) = CONST 
    0x766: v766(0xeda) = CONST 
    0x769: JUMP v766(0xeda)

    Begin block 0xeda
    prev=[0x761], succ=[0x76a]
    =================================
    0xedb: vedb(0x1) = CONST 
    0xedd: vedd(0x0) = CONST 
    0xee0: vee0 = SLOAD vedb(0x1)
    0xee2: vee2(0x100) = CONST 
    0xee5: vee5(0x1) = EXP vee2(0x100), vedd(0x0)
    0xee7: vee7 = DIV vee0, vee5(0x1)
    0xee8: vee8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefd: vefd = AND vee8(0xffffffffffffffffffffffffffffffffffffffff), vee7
    0xeff: JUMP v763(0x76a)

    Begin block 0x76a
    prev=[0xeda], succ=[]
    =================================
    0x76b: v76b(0x40) = CONST 
    0x76d: v76d = MLOAD v76b(0x40)
    0x770: v770(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x785: v785 = AND v770(0xffffffffffffffffffffffffffffffffffffffff), vefd
    0x786: v786(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x79b: v79b = AND v786(0xffffffffffffffffffffffffffffffffffffffff), v785
    0x79d: MSTORE v76d, v79b
    0x79e: v79e(0x20) = CONST 
    0x7a0: v7a0 = ADD v79e(0x20), v76d
    0x7a4: v7a4(0x40) = CONST 
    0x7a6: v7a6 = MLOAD v7a4(0x40)
    0x7a9: v7a9 = SUB v7a0, v7a6
    0x7ab: RETURN v7a6, v7a9

}

function 0x7ac(v7acarg0) private {
    Begin block 0x7ac
    prev=[], succ=[0x7bb, 0x65a4]
    =================================
    0x7ad: v7ad(0x0) = CONST 
    0x7af: v7af(0x7) = CONST 
    0x7b1: v7b1 = SLOAD v7af(0x7)
    0x7b2: v7b2 = TIMESTAMP 
    0x7b3: v7b3 = LT v7b2, v7b1
    0x7b4: v7b4 = ISZERO v7b3
    0x7b6: v7b6 = ISZERO v7b4
    0x7b7: v7b7(0x65a4) = CONST 
    0x7ba: JUMPI v7b7(0x65a4), v7b6

    Begin block 0x7bb
    prev=[0x7ac], succ=[0x65ed]
    =================================
    0x7bc: v7bc(0x8) = CONST 
    0x7be: v7be = SLOAD v7bc(0x8)
    0x7bf: v7bf = TIMESTAMP 
    0x7c0: v7c0 = GT v7bf, v7be
    0x7c1: v7c1 = ISZERO v7c0
    0x1ea2: v1ea2(0x65ed) = CONST 
    0x1ec2: JUMP v1ea2(0x65ed)

    Begin block 0x65ed
    prev=[0x7bb], succ=[]
    =================================
    0x65f1: RETURNPRIVATE v7acarg0, v7c1

    Begin block 0x65a4
    prev=[0x7ac], succ=[]
    =================================
    0x65a8: RETURNPRIVATE v7acarg0, v7b4

}

function 0x7c7(v7c7arg0, v7c7arg1, v7c7arg2) private {
    Begin block 0x7c7
    prev=[], succ=[0x7d2, 0x7da]
    =================================
    0x7c8: v7c8(0x0) = CONST 
    0x7cc: v7cc = EQ v7c7arg1, v7c8(0x0)
    0x7cd: v7cd = ISZERO v7cc
    0x7ce: v7ce(0x7da) = CONST 
    0x7d1: JUMPI v7ce(0x7da), v7cd

    Begin block 0x7d2
    prev=[0x7c7], succ=[0x65c8]
    =================================
    0x7d2: v7d2(0x0) = CONST 
    0x7d6: v7d6(0x65c8) = CONST 
    0x7d9: JUMP v7d6(0x65c8)

    Begin block 0x65c8
    prev=[0x7d2], succ=[]
    =================================
    0x65cd: RETURNPRIVATE v7c7arg2, v7d2(0x0)

    Begin block 0x7da
    prev=[0x7c7], succ=[0x7ea, 0x7eb]
    =================================
    0x7dd: v7dd = MUL v7c7arg1, v7c7arg0
    0x7e4: v7e4 = ISZERO v7c7arg1
    0x7e5: v7e5 = ISZERO v7e4
    0x7e6: v7e6(0x7eb) = CONST 
    0x7e9: JUMPI v7e6(0x7eb), v7e5

    Begin block 0x7ea
    prev=[0x7da], succ=[]
    =================================
    0x7ea: THROW 

    Begin block 0x7eb
    prev=[0x7da], succ=[0x7f4, 0x7f5]
    =================================
    0x7ec: v7ec = DIV v7dd, v7c7arg1
    0x7ed: v7ed = EQ v7ec, v7c7arg0
    0x7ee: v7ee = ISZERO v7ed
    0x7ef: v7ef = ISZERO v7ee
    0x7f0: v7f0(0x7f5) = CONST 
    0x7f3: JUMPI v7f0(0x7f5), v7ef

    Begin block 0x7f4
    prev=[0x7eb], succ=[]
    =================================
    0x7f4: THROW 

    Begin block 0x7f5
    prev=[0x7eb], succ=[0x6611]
    =================================
    0x28a2: v28a2(0x6611) = CONST 
    0x28c2: JUMP v28a2(0x6611)

    Begin block 0x6611
    prev=[0x7f5], succ=[]
    =================================
    0x6616: RETURNPRIVATE v7c7arg2, v7dd

}

function 0xaa9(vaa9arg0, vaa9arg1, vaa9arg2) private {
    Begin block 0xaa9
    prev=[], succ=[0xabb, 0xabc]
    =================================
    0xaaa: vaaa(0x0) = CONST 
    0xaae: vaae = ADD vaa9arg1, vaa9arg0
    0xab3: vab3 = LT vaae, vaa9arg1
    0xab4: vab4 = ISZERO vab3
    0xab5: vab5 = ISZERO vab4
    0xab6: vab6 = ISZERO vab5
    0xab7: vab7(0xabc) = CONST 
    0xaba: JUMPI vab7(0xabc), vab6

    Begin block 0xabb
    prev=[0xaa9], succ=[]
    =================================
    0xabb: THROW 

    Begin block 0xabc
    prev=[0xaa9], succ=[]
    =================================
    0xac4: RETURNPRIVATE vaa9arg2, vaae

}

function 0xb03(vb03arg0, vb03arg1, vb03arg2) private {
    Begin block 0xb03
    prev=[], succ=[0xb5a, 0xb5e]
    =================================
    0xb04: vb04(0x0) = CONST 
    0xb08: vb08 = SLOAD vb04(0x0)
    0xb0a: vb0a(0x100) = CONST 
    0xb0d: vb0d(0x1) = EXP vb0a(0x100), vb04(0x0)
    0xb0f: vb0f = DIV vb08, vb0d(0x1)
    0xb10: vb10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb25: vb25 = AND vb10(0xffffffffffffffffffffffffffffffffffffffff), vb0f
    0xb26: vb26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3b: vb3b = AND vb26(0xffffffffffffffffffffffffffffffffffffffff), vb25
    0xb3c: vb3c = CALLER 
    0xb3d: vb3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb52: vb52 = AND vb3d(0xffffffffffffffffffffffffffffffffffffffff), vb3c
    0xb53: vb53 = EQ vb52, vb3b
    0xb54: vb54 = ISZERO vb53
    0xb55: vb55 = ISZERO vb54
    0xb56: vb56(0xb5e) = CONST 
    0xb59: JUMPI vb56(0xb5e), vb55

    Begin block 0xb5a
    prev=[0xb03], succ=[]
    =================================
    0xb5a: vb5a(0x0) = CONST 
    0xb5d: REVERT vb5a(0x0), vb5a(0x0)

    Begin block 0xb5e
    prev=[0xb03], succ=[0xb9b, 0xba4]
    =================================
    0xb60: vb60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb75: vb75 = AND vb60(0xffffffffffffffffffffffffffffffffffffffff), vb03arg1
    0xb76: vb76(0x8fc) = CONST 
    0xb7c: vb7c = ISZERO vb03arg0
    0xb7d: vb7d = MUL vb7c, vb76(0x8fc)
    0xb7f: vb7f(0x40) = CONST 
    0xb81: vb81 = MLOAD vb7f(0x40)
    0xb82: vb82(0x0) = CONST 
    0xb84: vb84(0x40) = CONST 
    0xb86: vb86 = MLOAD vb84(0x40)
    0xb89: vb89 = SUB vb81, vb86
    0xb8e: vb8e = CALL vb7d, vb75, vb03arg0, vb86, vb89, vb86, vb82(0x0)
    0xb94: vb94 = ISZERO vb8e
    0xb96: vb96 = ISZERO vb94
    0xb97: vb97(0xba4) = CONST 
    0xb9a: JUMPI vb97(0xba4), vb96

    Begin block 0xb9b
    prev=[0xb5e], succ=[]
    =================================
    0xb9b: vb9b = RETURNDATASIZE 
    0xb9c: vb9c(0x0) = CONST 
    0xb9f: RETURNDATACOPY vb9c(0x0), vb9c(0x0), vb9b
    0xba0: vba0 = RETURNDATASIZE 
    0xba1: vba1(0x0) = CONST 
    0xba3: REVERT vba1(0x0), vba0

    Begin block 0xba4
    prev=[0xb5e], succ=[]
    =================================
    0xba8: RETURNPRIVATE vb03arg2

}

function 0xf00(vf00arg0, vf00arg1, vf00arg2) private {
    Begin block 0xf00
    prev=[], succ=[0xf0d0xf00, 0xf0c0xf00]
    =================================
    0xf01: vf01(0x0) = CONST 
    0xf06: vf06 = ISZERO vf00arg0
    0xf07: vf07 = ISZERO vf06
    0xf08: vf08(0xf0d) = CONST 
    0xf0b: JUMPI vf08(0xf0d), vf07

    Begin block 0xf0d0xf00
    prev=[0xf00], succ=[]
    =================================
    0xf0e0xf00: vf00f0e = DIV vf00arg1, vf00arg0
    0xf150xf00: RETURNPRIVATE vf00arg2, vf00f0e

    Begin block 0xf0c0xf00
    prev=[0xf00], succ=[]
    =================================
    0xf0c0xf00: THROW 

}

