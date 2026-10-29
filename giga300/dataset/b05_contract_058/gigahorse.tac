// ---- Gigahorse recovered facts ----
// Contract: b05_contract_058
// Public functions (28):
//   ICOTokenHardCap()  [0x2d21ca88]
//   changeOracle(address)  [0x47c421b5]
//   collectedCent()  [0xada6b1d9]
//   fallback()  [0x00000000]
//   finishICO()  [0xc4561d61]
//   finishMinting()  [0x7d64bcb4]
//   finishPreIco()  [0x2ea3ad74]
//   getDouble()  [0xa3f1bd35]
//   mintTokens()  [0xeeb9635c]
//   oracle()  [0x7dc0d1d0]
//   owner()  [0x8da5cb5b]
//   pausePreSale()  [0x4357da58]
//   pauseSale()  [0x55367ba9]
//   period()  [0xef78d4fd]
//   preICOTokenHardCap()  [0x928b4cd2]
//   priceUSD()  [0x93a408d7]
//   rateCent()  [0x1c6b69b7]
//   setPriceUSD(uint256)  [0x1eed0f27]
//   soldTokens()  [0x5ed9ebfc]
//   startCompanySell()  [0x70597cb1]
//   startICO()  [0x7fa8c158]
//   startIco(uint256,uint256)  [0x986bb722]
//   startPreICO()  [0xbc40b52a]
//   startPreIco(uint256,uint256)  [0xe4c19408]
//   state()  [0xc19d93fb]
//   token()  [0xfc0c546a]
//   transferOwnership(address)  [0xf2fde38b]
//   usdSale(address,uint256)  [0xb2684945]
// Storage (15 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x0, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x0_20_20]
//   slot 0x0, bytes 21-21, width 1 byte (bool/uint8-sized)   [stor0x0_21_21]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-19, width 20 bytes (address-sized)   [stor0xc_0_19]
// Access-guarded functions (5):
//   changeOracle(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   finishMinting() guarded by stor0x0_0_19 [owner/access-guarded]
//   setPriceUSD(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPriceUSD(uint256) guarded by stor0xc_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   usdSale(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x458ac]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x340ac: v340ac(0x458ac) = CONST 
    0x340cc: JUMPI v340ac(0x458ac), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x462ac]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x1c6b69b7) = CONST 
    0x3c: v3c = EQ v37(0x1c6b69b7), v35
    0x34aac: v34aac(0x462ac) = CONST 
    0x34acc: JUMPI v34aac(0x462ac), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x46cac]
    =================================
    0x42: v42(0x1eed0f27) = CONST 
    0x47: v47 = EQ v42(0x1eed0f27), v35
    0x354ac: v354ac(0x46cac) = CONST 
    0x354cc: JUMPI v354ac(0x46cac), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x476ac]
    =================================
    0x4d: v4d(0x2d21ca88) = CONST 
    0x52: v52 = EQ v4d(0x2d21ca88), v35
    0x35eac: v35eac(0x476ac) = CONST 
    0x35ecc: JUMPI v35eac(0x476ac), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x480ac]
    =================================
    0x58: v58(0x2ea3ad74) = CONST 
    0x5d: v5d = EQ v58(0x2ea3ad74), v35
    0x368ac: v368ac(0x480ac) = CONST 
    0x368cc: JUMPI v368ac(0x480ac), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x48aac]
    =================================
    0x63: v63(0x4357da58) = CONST 
    0x68: v68 = EQ v63(0x4357da58), v35
    0x372ac: v372ac(0x48aac) = CONST 
    0x372cc: JUMPI v372ac(0x48aac), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x494ac]
    =================================
    0x6e: v6e(0x47c421b5) = CONST 
    0x73: v73 = EQ v6e(0x47c421b5), v35
    0x37cac: v37cac(0x494ac) = CONST 
    0x37ccc: JUMPI v37cac(0x494ac), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x49eac]
    =================================
    0x79: v79(0x55367ba9) = CONST 
    0x7e: v7e = EQ v79(0x55367ba9), v35
    0x386ac: v386ac(0x49eac) = CONST 
    0x386cc: JUMPI v386ac(0x49eac), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x4a8ac]
    =================================
    0x84: v84(0x5ed9ebfc) = CONST 
    0x89: v89 = EQ v84(0x5ed9ebfc), v35
    0x390ac: v390ac(0x4a8ac) = CONST 
    0x390cc: JUMPI v390ac(0x4a8ac), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4b2ac]
    =================================
    0x8f: v8f(0x70597cb1) = CONST 
    0x94: v94 = EQ v8f(0x70597cb1), v35
    0x39aac: v39aac(0x4b2ac) = CONST 
    0x39acc: JUMPI v39aac(0x4b2ac), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4bcac]
    =================================
    0x9a: v9a(0x7d64bcb4) = CONST 
    0x9f: v9f = EQ v9a(0x7d64bcb4), v35
    0x3a4ac: v3a4ac(0x4bcac) = CONST 
    0x3a4cc: JUMPI v3a4ac(0x4bcac), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4c6ac]
    =================================
    0xa5: va5(0x7dc0d1d0) = CONST 
    0xaa: vaa = EQ va5(0x7dc0d1d0), v35
    0x3aeac: v3aeac(0x4c6ac) = CONST 
    0x3aecc: JUMPI v3aeac(0x4c6ac), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4d0ac]
    =================================
    0xb0: vb0(0x7fa8c158) = CONST 
    0xb5: vb5 = EQ vb0(0x7fa8c158), v35
    0x3b8ac: v3b8ac(0x4d0ac) = CONST 
    0x3b8cc: JUMPI v3b8ac(0x4d0ac), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4daac]
    =================================
    0xbb: vbb(0x8da5cb5b) = CONST 
    0xc0: vc0 = EQ vbb(0x8da5cb5b), v35
    0x3c2ac: v3c2ac(0x4daac) = CONST 
    0x3c2cc: JUMPI v3c2ac(0x4daac), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4e4ac]
    =================================
    0xc6: vc6(0x928b4cd2) = CONST 
    0xcb: vcb = EQ vc6(0x928b4cd2), v35
    0x3ccac: v3ccac(0x4e4ac) = CONST 
    0x3cccc: JUMPI v3ccac(0x4e4ac), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4eeac]
    =================================
    0xd1: vd1(0x93a408d7) = CONST 
    0xd6: vd6 = EQ vd1(0x93a408d7), v35
    0x3d6ac: v3d6ac(0x4eeac) = CONST 
    0x3d6cc: JUMPI v3d6ac(0x4eeac), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4f8ac]
    =================================
    0xdc: vdc(0x986bb722) = CONST 
    0xe1: ve1 = EQ vdc(0x986bb722), v35
    0x3e0ac: v3e0ac(0x4f8ac) = CONST 
    0x3e0cc: JUMPI v3e0ac(0x4f8ac), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x502ac]
    =================================
    0xe7: ve7(0xa3f1bd35) = CONST 
    0xec: vec = EQ ve7(0xa3f1bd35), v35
    0x3eaac: v3eaac(0x502ac) = CONST 
    0x3eacc: JUMPI v3eaac(0x502ac), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x50cac]
    =================================
    0xf2: vf2(0xada6b1d9) = CONST 
    0xf7: vf7 = EQ vf2(0xada6b1d9), v35
    0x3f4ac: v3f4ac(0x50cac) = CONST 
    0x3f4cc: JUMPI v3f4ac(0x50cac), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x516ac]
    =================================
    0xfd: vfd(0xb2684945) = CONST 
    0x102: v102 = EQ vfd(0xb2684945), v35
    0x3feac: v3feac(0x516ac) = CONST 
    0x3fecc: JUMPI v3feac(0x516ac), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x520ac]
    =================================
    0x108: v108(0xbc40b52a) = CONST 
    0x10d: v10d = EQ v108(0xbc40b52a), v35
    0x408ac: v408ac(0x520ac) = CONST 
    0x408cc: JUMPI v408ac(0x520ac), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x52aac]
    =================================
    0x113: v113(0xc19d93fb) = CONST 
    0x118: v118 = EQ v113(0xc19d93fb), v35
    0x412ac: v412ac(0x52aac) = CONST 
    0x412cc: JUMPI v412ac(0x52aac), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x534ac]
    =================================
    0x11e: v11e(0xc4561d61) = CONST 
    0x123: v123 = EQ v11e(0xc4561d61), v35
    0x41cac: v41cac(0x534ac) = CONST 
    0x41ccc: JUMPI v41cac(0x534ac), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x53eac]
    =================================
    0x129: v129(0xe4c19408) = CONST 
    0x12e: v12e = EQ v129(0xe4c19408), v35
    0x426ac: v426ac(0x53eac) = CONST 
    0x426cc: JUMPI v426ac(0x53eac), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x548ac]
    =================================
    0x134: v134(0xeeb9635c) = CONST 
    0x139: v139 = EQ v134(0xeeb9635c), v35
    0x430ac: v430ac(0x548ac) = CONST 
    0x430cc: JUMPI v430ac(0x548ac), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x552ac]
    =================================
    0x13f: v13f(0xef78d4fd) = CONST 
    0x144: v144 = EQ v13f(0xef78d4fd), v35
    0x43aac: v43aac(0x552ac) = CONST 
    0x43acc: JUMPI v43aac(0x552ac), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x55cac]
    =================================
    0x14a: v14a(0xf2fde38b) = CONST 
    0x14f: v14f = EQ v14a(0xf2fde38b), v35
    0x444ac: v444ac(0x55cac) = CONST 
    0x444cc: JUMPI v444ac(0x55cac), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x458ac, 0x566ac]
    =================================
    0x155: v155(0xfc0c546a) = CONST 
    0x15a: v15a = EQ v155(0xfc0c546a), v35
    0x44eac: v44eac(0x566ac) = CONST 
    0x44ecc: JUMPI v44eac(0x566ac), v15a

    Begin block 0x458ac
    prev=[0x0, 0x154], succ=[]
    =================================
    0x458cc: v458cc(0x15f) = CONST 
    0x458ec: CALLPRIVATE v458cc(0x15f)

    Begin block 0x566ac
    prev=[0x154], succ=[]
    =================================
    0x566cc: v566cc(0x587) = CONST 
    0x566ec: CALLPRIVATE v566cc(0x587)

    Begin block 0x55cac
    prev=[0x149], succ=[]
    =================================
    0x55ccc: v55ccc(0x54e) = CONST 
    0x55cec: CALLPRIVATE v55ccc(0x54e)

    Begin block 0x552ac
    prev=[0x13e], succ=[]
    =================================
    0x552cc: v552cc(0x525) = CONST 
    0x552ec: CALLPRIVATE v552cc(0x525)

    Begin block 0x548ac
    prev=[0x133], succ=[]
    =================================
    0x548cc: v548cc(0x51b) = CONST 
    0x548ec: CALLPRIVATE v548cc(0x51b)

    Begin block 0x53eac
    prev=[0x128], succ=[]
    =================================
    0x53ecc: v53ecc(0x4ef) = CONST 
    0x53eec: CALLPRIVATE v53ecc(0x4ef)

    Begin block 0x534ac
    prev=[0x11d], succ=[]
    =================================
    0x534cc: v534cc(0x4da) = CONST 
    0x534ec: CALLPRIVATE v534cc(0x4da)

    Begin block 0x52aac
    prev=[0x112], succ=[]
    =================================
    0x52acc: v52acc(0x4a3) = CONST 
    0x52aec: CALLPRIVATE v52acc(0x4a3)

    Begin block 0x520ac
    prev=[0x107], succ=[]
    =================================
    0x520cc: v520cc(0x47a) = CONST 
    0x520ec: CALLPRIVATE v520cc(0x47a)

    Begin block 0x516ac
    prev=[0xfc], succ=[]
    =================================
    0x516cc: v516cc(0x438) = CONST 
    0x516ec: CALLPRIVATE v516cc(0x438)

    Begin block 0x50cac
    prev=[0xf1], succ=[]
    =================================
    0x50ccc: v50ccc(0x40f) = CONST 
    0x50cec: CALLPRIVATE v50ccc(0x40f)

    Begin block 0x502ac
    prev=[0xe6], succ=[]
    =================================
    0x502cc: v502cc(0x3fa) = CONST 
    0x502ec: CALLPRIVATE v502cc(0x3fa)

    Begin block 0x4f8ac
    prev=[0xdb], succ=[]
    =================================
    0x4f8cc: v4f8cc(0x3ce) = CONST 
    0x4f8ec: CALLPRIVATE v4f8cc(0x3ce)

    Begin block 0x4eeac
    prev=[0xd0], succ=[]
    =================================
    0x4eecc: v4eecc(0x3a5) = CONST 
    0x4eeec: CALLPRIVATE v4eecc(0x3a5)

    Begin block 0x4e4ac
    prev=[0xc5], succ=[]
    =================================
    0x4e4cc: v4e4cc(0x37c) = CONST 
    0x4e4ec: CALLPRIVATE v4e4cc(0x37c)

    Begin block 0x4daac
    prev=[0xba], succ=[]
    =================================
    0x4dacc: v4dacc(0x327) = CONST 
    0x4daec: CALLPRIVATE v4dacc(0x327)

    Begin block 0x4d0ac
    prev=[0xaf], succ=[]
    =================================
    0x4d0cc: v4d0cc(0x2fe) = CONST 
    0x4d0ec: CALLPRIVATE v4d0cc(0x2fe)

    Begin block 0x4c6ac
    prev=[0xa4], succ=[]
    =================================
    0x4c6cc: v4c6cc(0x2a9) = CONST 
    0x4c6ec: CALLPRIVATE v4c6cc(0x2a9)

    Begin block 0x4bcac
    prev=[0x99], succ=[]
    =================================
    0x4bccc: v4bccc(0x294) = CONST 
    0x4bcec: CALLPRIVATE v4bccc(0x294)

    Begin block 0x4b2ac
    prev=[0x8e], succ=[]
    =================================
    0x4b2cc: v4b2cc(0x27f) = CONST 
    0x4b2ec: CALLPRIVATE v4b2cc(0x27f)

    Begin block 0x4a8ac
    prev=[0x83], succ=[]
    =================================
    0x4a8cc: v4a8cc(0x256) = CONST 
    0x4a8ec: CALLPRIVATE v4a8cc(0x256)

    Begin block 0x49eac
    prev=[0x78], succ=[]
    =================================
    0x49ecc: v49ecc(0x241) = CONST 
    0x49eec: CALLPRIVATE v49ecc(0x241)

    Begin block 0x494ac
    prev=[0x6d], succ=[]
    =================================
    0x494cc: v494cc(0x208) = CONST 
    0x494ec: CALLPRIVATE v494cc(0x208)

    Begin block 0x48aac
    prev=[0x62], succ=[]
    =================================
    0x48acc: v48acc(0x1f3) = CONST 
    0x48aec: CALLPRIVATE v48acc(0x1f3)

    Begin block 0x480ac
    prev=[0x57], succ=[]
    =================================
    0x480cc: v480cc(0x1de) = CONST 
    0x480ec: CALLPRIVATE v480cc(0x1de)

    Begin block 0x476ac
    prev=[0x4c], succ=[]
    =================================
    0x476cc: v476cc(0x1b5) = CONST 
    0x476ec: CALLPRIVATE v476cc(0x1b5)

    Begin block 0x46cac
    prev=[0x41], succ=[]
    =================================
    0x46ccc: v46ccc(0x192) = CONST 
    0x46cec: CALLPRIVATE v46ccc(0x192)

    Begin block 0x462ac
    prev=[0xd], succ=[]
    =================================
    0x462cc: v462cc(0x169) = CONST 
    0x462ec: CALLPRIVATE v462cc(0x169)

}

function fallback()() public {
    Begin block 0x15f
    prev=[], succ=[0x167]
    =================================
    0x160: v160(0x167) = CONST 
    0x163: v163(0x5dc) = CONST 
    0x166: CALLPRIVATE v163(0x5dc), v160(0x167)

    Begin block 0x167
    prev=[0x15f], succ=[]
    =================================
    0x168: STOP 

}

function rateCent()() public {
    Begin block 0x169
    prev=[], succ=[0x170, 0x174]
    =================================
    0x16a: v16a = CALLVALUE 
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x169], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x169], succ=[0x98c]
    =================================
    0x175: v175(0x17c) = CONST 
    0x178: v178(0x98c) = CONST 
    0x17b: JUMP v178(0x98c)

    Begin block 0x98c
    prev=[0x174], succ=[0x17c]
    =================================
    0x98d: v98d(0x71afd498d0000) = CONST 
    0x996: JUMP v175(0x17c)

    Begin block 0x17c
    prev=[0x98c], succ=[]
    =================================
    0x17d: v17d(0x40) = CONST 
    0x17f: v17f = MLOAD v17d(0x40)
    0x183: MSTORE v17f, v98d(0x71afd498d0000)
    0x184: v184(0x20) = CONST 
    0x186: v186 = ADD v184(0x20), v17f
    0x18a: v18a(0x40) = CONST 
    0x18c: v18c = MLOAD v18a(0x40)
    0x18f: v18f = SUB v186, v18c
    0x191: RETURN v18c, v18f

}

function 0x181f(v181farg0) private {
    Begin block 0x181f
    prev=[], succ=[0x1878, 0x187c]
    =================================
    0x1820: v1820(0x0) = CONST 
    0x1823: v1823(0x0) = CONST 
    0x1826: v1826 = SLOAD v1820(0x0)
    0x1828: v1828(0x100) = CONST 
    0x182b: v182b(0x1) = EXP v1828(0x100), v1823(0x0)
    0x182d: v182d = DIV v1826, v182b(0x1)
    0x182e: v182e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1843: v1843 = AND v182e(0xffffffffffffffffffffffffffffffffffffffff), v182d
    0x1844: v1844(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1859: v1859 = AND v1844(0xffffffffffffffffffffffffffffffffffffffff), v1843
    0x185a: v185a = CALLER 
    0x185b: v185b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1870: v1870 = AND v185b(0xffffffffffffffffffffffffffffffffffffffff), v185a
    0x1871: v1871 = EQ v1870, v1859
    0x1872: v1872 = ISZERO v1871
    0x1873: v1873 = ISZERO v1872
    0x1874: v1874(0x187c) = CONST 
    0x1877: JUMPI v1874(0x187c), v1873

    Begin block 0x1878
    prev=[0x181f], succ=[]
    =================================
    0x1878: v1878(0x0) = CONST 
    0x187b: REVERT v1878(0x0), v1878(0x0)

    Begin block 0x187c
    prev=[0x181f], succ=[0x1888, 0x1889]
    =================================
    0x187d: v187d(0x4) = CONST 
    0x187f: v187f(0x7) = CONST 
    0x1882: v1882(0x0) = GT v187d(0x4), v187f(0x7)
    0x1883: v1883(0x1) = ISZERO v1882(0x0)
    0x1884: v1884(0x1889) = CONST 
    0x1887: JUMPI v1884(0x1889), v1883(0x1)

    Begin block 0x1888
    prev=[0x187c], succ=[]
    =================================
    0x1888: THROW 

    Begin block 0x1889
    prev=[0x187c], succ=[0x18a3, 0x18a4]
    =================================
    0x188a: v188a(0x0) = CONST 
    0x188c: v188c(0x15) = CONST 
    0x188f: v188f = SLOAD v188a(0x0)
    0x1891: v1891(0x100) = CONST 
    0x1894: v1894(0x1000000000000000000000000000000000000000000) = EXP v1891(0x100), v188c(0x15)
    0x1896: v1896 = DIV v188f, v1894(0x1000000000000000000000000000000000000000000)
    0x1897: v1897(0xff) = CONST 
    0x1899: v1899 = AND v1897(0xff), v1896
    0x189a: v189a(0x7) = CONST 
    0x189d: v189d = GT v1899, v189a(0x7)
    0x189e: v189e = ISZERO v189d
    0x189f: v189f(0x18a4) = CONST 
    0x18a2: JUMPI v189f(0x18a4), v189e

    Begin block 0x18a3
    prev=[0x1889], succ=[]
    =================================
    0x18a3: THROW 

    Begin block 0x18a4
    prev=[0x1889], succ=[0x18ac, 0x18b0]
    =================================
    0x18a5: v18a5 = EQ v1899, v187d(0x4)
    0x18a6: v18a6 = ISZERO v18a5
    0x18a7: v18a7 = ISZERO v18a6
    0x18a8: v18a8(0x18b0) = CONST 
    0x18ab: JUMPI v18a8(0x18b0), v18a7

    Begin block 0x18ac
    prev=[0x18a4], succ=[]
    =================================
    0x18ac: v18ac(0x0) = CONST 
    0x18af: REVERT v18ac(0x0), v18ac(0x0)

    Begin block 0x18b0
    prev=[0x18a4], succ=[0x18ba]
    =================================
    0x18b1: v18b1(0x18ba) = CONST 
    0x18b4: v18b4(0x6) = CONST 
    0x18b6: v18b6(0x1c1e) = CONST 
    0x18b9: CALLPRIVATE v18b6(0x1c1e), v18b4(0x6), v18b1(0x18ba)

    Begin block 0x18ba
    prev=[0x18b0], succ=[0x192e, 0x1932]
    =================================
    0x18bb: v18bb(0xb) = CONST 
    0x18bd: v18bd(0x0) = CONST 
    0x18c0: v18c0 = SLOAD v18bb(0xb)
    0x18c2: v18c2(0x100) = CONST 
    0x18c5: v18c5(0x1) = EXP v18c2(0x100), v18bd(0x0)
    0x18c7: v18c7 = DIV v18c0, v18c5(0x1)
    0x18c8: v18c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18dd: v18dd = AND v18c8(0xffffffffffffffffffffffffffffffffffffffff), v18c7
    0x18de: v18de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f3: v18f3 = AND v18de(0xffffffffffffffffffffffffffffffffffffffff), v18dd
    0x18f4: v18f4(0x2dc6c0) = CONST 
    0x18f8: v18f8 = ADDRESS 
    0x18f9: v18f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x190e: v190e = AND v18f9(0xffffffffffffffffffffffffffffffffffffffff), v18f8
    0x190f: v190f = BALANCE v190e
    0x1910: v1910(0x40) = CONST 
    0x1912: v1912 = MLOAD v1910(0x40)
    0x1913: v1913(0x0) = CONST 
    0x1915: v1915(0x40) = CONST 
    0x1917: v1917 = MLOAD v1915(0x40)
    0x191a: v191a = SUB v1912, v1917
    0x191f: v191f = CALL v18f4(0x2dc6c0), v18f3, v190f, v1917, v191a, v1917, v1913(0x0)
    0x1928: v1928 = ISZERO v191f
    0x1929: v1929 = ISZERO v1928
    0x192a: v192a(0x1932) = CONST 
    0x192d: JUMPI v192a(0x1932), v1929

    Begin block 0x192e
    prev=[0x18ba], succ=[]
    =================================
    0x192e: v192e(0x0) = CONST 
    0x1931: REVERT v192e(0x0), v192e(0x0)

    Begin block 0x1932
    prev=[0x18ba], succ=[]
    =================================
    0x1934: RETURNPRIVATE v181farg0

}

function setPriceUSD(uint256)() public {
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
    prev=[0x192], succ=[0x997]
    =================================
    0x19e: v19e(0x1b3) = CONST 
    0x1a1: v1a1(0x4) = CONST 
    0x1a5: v1a5 = CALLDATALOAD v1a1(0x4)
    0x1a7: v1a7(0x20) = CONST 
    0x1a9: v1a9(0x24) = ADD v1a7(0x20), v1a1(0x4)
    0x1af: v1af(0x997) = CONST 
    0x1b2: JUMP v1af(0x997)

    Begin block 0x997
    prev=[0x19d], succ=[0x9ee, 0xa3f]
    =================================
    0x998: v998(0xc) = CONST 
    0x99a: v99a(0x0) = CONST 
    0x99d: v99d = SLOAD v998(0xc)
    0x99f: v99f(0x100) = CONST 
    0x9a2: v9a2(0x1) = EXP v99f(0x100), v99a(0x0)
    0x9a4: v9a4 = DIV v99d, v9a2(0x1)
    0x9a5: v9a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ba: v9ba = AND v9a5(0xffffffffffffffffffffffffffffffffffffffff), v9a4
    0x9bb: v9bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d0: v9d0 = AND v9bb(0xffffffffffffffffffffffffffffffffffffffff), v9ba
    0x9d1: v9d1 = CALLER 
    0x9d2: v9d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e7: v9e7 = AND v9d2(0xffffffffffffffffffffffffffffffffffffffff), v9d1
    0x9e8: v9e8 = EQ v9e7, v9d0
    0x9ea: v9ea(0xa3f) = CONST 
    0x9ed: JUMPI v9ea(0xa3f), v9e8

    Begin block 0x9ee
    prev=[0x997], succ=[0xa3f]
    =================================
    0x9ef: v9ef(0x0) = CONST 
    0x9f3: v9f3 = SLOAD v9ef(0x0)
    0x9f5: v9f5(0x100) = CONST 
    0x9f8: v9f8(0x1) = EXP v9f5(0x100), v9ef(0x0)
    0x9fa: v9fa = DIV v9f3, v9f8(0x1)
    0x9fb: v9fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa10: va10 = AND v9fb(0xffffffffffffffffffffffffffffffffffffffff), v9fa
    0xa11: va11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa26: va26 = AND va11(0xffffffffffffffffffffffffffffffffffffffff), va10
    0xa27: va27 = CALLER 
    0xa28: va28(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3d: va3d = AND va28(0xffffffffffffffffffffffffffffffffffffffff), va27
    0xa3e: va3e = EQ va3d, va26
    0x6bd0: v6bd0(0xa3f) = CONST 
    0x6bf0: JUMP v6bd0(0xa3f)

    Begin block 0xa3f
    prev=[0x997, 0x9ee], succ=[0xa46, 0xa4a]
    =================================
    0xa3f_0x0: va3f_0 = PHI v9e8, va3e
    0xa40: va40 = ISZERO va3f_0
    0xa41: va41 = ISZERO va40
    0xa42: va42(0xa4a) = CONST 
    0xa45: JUMPI va42(0xa4a), va41

    Begin block 0xa46
    prev=[0xa3f], succ=[]
    =================================
    0xa46: va46(0x0) = CONST 
    0xa49: REVERT va46(0x0), va46(0x0)

    Begin block 0xa4a
    prev=[0xa3f], succ=[0x1b3]
    =================================
    0xa4c: va4c(0xa) = CONST 
    0xa50: SSTORE va4c(0xa), v1a5
    0xa53: JUMP v19e(0x1b3)

    Begin block 0x1b3
    prev=[0xa4a], succ=[]
    =================================
    0x1b4: STOP 

}

function 0x1935(v1935arg0, v1935arg1, v1935arg2) private {
    Begin block 0x1935
    prev=[], succ=[0x198c, 0x1990]
    =================================
    0x1936: v1936(0x0) = CONST 
    0x193a: v193a = SLOAD v1936(0x0)
    0x193c: v193c(0x100) = CONST 
    0x193f: v193f(0x1) = EXP v193c(0x100), v1936(0x0)
    0x1941: v1941 = DIV v193a, v193f(0x1)
    0x1942: v1942(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1957: v1957 = AND v1942(0xffffffffffffffffffffffffffffffffffffffff), v1941
    0x1958: v1958(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x196d: v196d = AND v1958(0xffffffffffffffffffffffffffffffffffffffff), v1957
    0x196e: v196e = CALLER 
    0x196f: v196f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1984: v1984 = AND v196f(0xffffffffffffffffffffffffffffffffffffffff), v196e
    0x1985: v1985 = EQ v1984, v196d
    0x1986: v1986 = ISZERO v1985
    0x1987: v1987 = ISZERO v1986
    0x1988: v1988(0x1990) = CONST 
    0x198b: JUMPI v1988(0x1990), v1987

    Begin block 0x198c
    prev=[0x1935], succ=[]
    =================================
    0x198c: v198c(0x0) = CONST 
    0x198f: REVERT v198c(0x0), v198c(0x0)

    Begin block 0x1990
    prev=[0x1935], succ=[0x199b, 0x199f]
    =================================
    0x1991: v1991(0x0) = CONST 
    0x1994: v1994 = GT v1935arg1, v1991(0x0)
    0x1995: v1995 = ISZERO v1994
    0x1996: v1996 = ISZERO v1995
    0x1997: v1997(0x199f) = CONST 
    0x199a: JUMPI v1997(0x199f), v1996

    Begin block 0x199b
    prev=[0x1990], succ=[]
    =================================
    0x199b: v199b(0x0) = CONST 
    0x199e: REVERT v199b(0x0), v199b(0x0)

    Begin block 0x199f
    prev=[0x1990], succ=[0x19ab, 0x19ac]
    =================================
    0x19a0: v19a0(0x0) = CONST 
    0x19a2: v19a2(0x7) = CONST 
    0x19a5: v19a5(0x0) = GT v19a0(0x0), v19a2(0x7)
    0x19a6: v19a6(0x1) = ISZERO v19a5(0x0)
    0x19a7: v19a7(0x19ac) = CONST 
    0x19aa: JUMPI v19a7(0x19ac), v19a6(0x1)

    Begin block 0x19ab
    prev=[0x199f], succ=[]
    =================================
    0x19ab: THROW 

    Begin block 0x19ac
    prev=[0x199f], succ=[0x19c6, 0x19c7]
    =================================
    0x19ad: v19ad(0x0) = CONST 
    0x19af: v19af(0x15) = CONST 
    0x19b2: v19b2 = SLOAD v19ad(0x0)
    0x19b4: v19b4(0x100) = CONST 
    0x19b7: v19b7(0x1000000000000000000000000000000000000000000) = EXP v19b4(0x100), v19af(0x15)
    0x19b9: v19b9 = DIV v19b2, v19b7(0x1000000000000000000000000000000000000000000)
    0x19ba: v19ba(0xff) = CONST 
    0x19bc: v19bc = AND v19ba(0xff), v19b9
    0x19bd: v19bd(0x7) = CONST 
    0x19c0: v19c0 = GT v19bc, v19bd(0x7)
    0x19c1: v19c1 = ISZERO v19c0
    0x19c2: v19c2(0x19c7) = CONST 
    0x19c5: JUMPI v19c2(0x19c7), v19c1

    Begin block 0x19c6
    prev=[0x19ac], succ=[]
    =================================
    0x19c6: THROW 

    Begin block 0x19c7
    prev=[0x19ac], succ=[0x19ce, 0x19f8]
    =================================
    0x19c8: v19c8 = EQ v19bc, v19a0(0x0)
    0x19ca: v19ca(0x19f8) = CONST 
    0x19cd: JUMPI v19ca(0x19f8), v19c8

    Begin block 0x19ce
    prev=[0x19c7], succ=[0x19da, 0x19db]
    =================================
    0x19cf: v19cf(0x2) = CONST 
    0x19d1: v19d1(0x7) = CONST 
    0x19d4: v19d4(0x0) = GT v19cf(0x2), v19d1(0x7)
    0x19d5: v19d5(0x1) = ISZERO v19d4(0x0)
    0x19d6: v19d6(0x19db) = CONST 
    0x19d9: JUMPI v19d6(0x19db), v19d5(0x1)

    Begin block 0x19da
    prev=[0x19ce], succ=[]
    =================================
    0x19da: THROW 

    Begin block 0x19db
    prev=[0x19ce], succ=[0x19f5, 0x19f6]
    =================================
    0x19dc: v19dc(0x0) = CONST 
    0x19de: v19de(0x15) = CONST 
    0x19e1: v19e1 = SLOAD v19dc(0x0)
    0x19e3: v19e3(0x100) = CONST 
    0x19e6: v19e6(0x1000000000000000000000000000000000000000000) = EXP v19e3(0x100), v19de(0x15)
    0x19e8: v19e8 = DIV v19e1, v19e6(0x1000000000000000000000000000000000000000000)
    0x19e9: v19e9(0xff) = CONST 
    0x19eb: v19eb = AND v19e9(0xff), v19e8
    0x19ec: v19ec(0x7) = CONST 
    0x19ef: v19ef = GT v19eb, v19ec(0x7)
    0x19f0: v19f0 = ISZERO v19ef
    0x19f1: v19f1(0x19f6) = CONST 
    0x19f4: JUMPI v19f1(0x19f6), v19f0

    Begin block 0x19f5
    prev=[0x19db], succ=[]
    =================================
    0x19f5: THROW 

    Begin block 0x19f6
    prev=[0x19db], succ=[0x19f8]
    =================================
    0x19f7: v19f7 = EQ v19eb, v19cf(0x2)
    0xbbd0: vbbd0(0x19f8) = CONST 
    0xbbf0: JUMP vbbd0(0x19f8)

    Begin block 0x19f8
    prev=[0x19c7, 0x19f6], succ=[0x19ff, 0x1a03]
    =================================
    0x19f8_0x0: v19f8_0 = PHI v19c8, v19f7
    0x19f9: v19f9 = ISZERO v19f8_0
    0x19fa: v19fa = ISZERO v19f9
    0x19fb: v19fb(0x1a03) = CONST 
    0x19fe: JUMPI v19fb(0x1a03), v19fa

    Begin block 0x19ff
    prev=[0x19f8], succ=[]
    =================================
    0x19ff: v19ff(0x0) = CONST 
    0x1a02: REVERT v19ff(0x0), v19ff(0x0)

    Begin block 0x1a03
    prev=[0x19f8], succ=[0x1a26]
    =================================
    0x1a05: v1a05(0xa) = CONST 
    0x1a09: SSTORE v1a05(0xa), v1935arg0
    0x1a0b: v1a0b = TIMESTAMP 
    0x1a0c: v1a0c(0x5) = CONST 
    0x1a10: SSTORE v1a0c(0x5), v1a0b
    0x1a12: v1a12(0x8) = CONST 
    0x1a14: v1a14 = SLOAD v1a12(0x8)
    0x1a16: v1a16 = MUL v1935arg1, v1a14
    0x1a17: v1a17(0x6) = CONST 
    0x1a1b: SSTORE v1a17(0x6), v1a16
    0x1a1d: v1a1d(0x1a26) = CONST 
    0x1a20: v1a20(0x1) = CONST 
    0x1a22: v1a22(0x1c1e) = CONST 
    0x1a25: CALLPRIVATE v1a22(0x1c1e), v1a20(0x1), v1a1d(0x1a26)

    Begin block 0x1a26
    prev=[0x1a03], succ=[]
    =================================
    0x1a29: RETURNPRIVATE v1935arg2

}

function 0x1b30(v1b30arg0) private {
    Begin block 0x1b30
    prev=[], succ=[0x1b3e, 0x1b3f]
    =================================
    0x1b31: v1b31(0x0) = CONST 
    0x1b33: v1b33(0x1) = CONST 
    0x1b35: v1b35(0x7) = CONST 
    0x1b38: v1b38(0x0) = GT v1b33(0x1), v1b35(0x7)
    0x1b39: v1b39(0x1) = ISZERO v1b38(0x0)
    0x1b3a: v1b3a(0x1b3f) = CONST 
    0x1b3d: JUMPI v1b3a(0x1b3f), v1b39(0x1)

    Begin block 0x1b3e
    prev=[0x1b30], succ=[]
    =================================
    0x1b3e: THROW 

    Begin block 0x1b3f
    prev=[0x1b30], succ=[0x1b59, 0x1b5a]
    =================================
    0x1b40: v1b40(0x0) = CONST 
    0x1b42: v1b42(0x15) = CONST 
    0x1b45: v1b45 = SLOAD v1b40(0x0)
    0x1b47: v1b47(0x100) = CONST 
    0x1b4a: v1b4a(0x1000000000000000000000000000000000000000000) = EXP v1b47(0x100), v1b42(0x15)
    0x1b4c: v1b4c = DIV v1b45, v1b4a(0x1000000000000000000000000000000000000000000)
    0x1b4d: v1b4d(0xff) = CONST 
    0x1b4f: v1b4f = AND v1b4d(0xff), v1b4c
    0x1b50: v1b50(0x7) = CONST 
    0x1b53: v1b53 = GT v1b4f, v1b50(0x7)
    0x1b54: v1b54 = ISZERO v1b53
    0x1b55: v1b55(0x1b5a) = CONST 
    0x1b58: JUMPI v1b55(0x1b5a), v1b54

    Begin block 0x1b59
    prev=[0x1b3f], succ=[]
    =================================
    0x1b59: THROW 

    Begin block 0x1b5a
    prev=[0x1b3f], succ=[0x1b61, 0x1b72]
    =================================
    0x1b5b: v1b5b = EQ v1b4f, v1b33(0x1)
    0x1b5c: v1b5c = ISZERO v1b5b
    0x1b5d: v1b5d(0x1b72) = CONST 
    0x1b60: JUMPI v1b5d(0x1b72), v1b5c

    Begin block 0x1b61
    prev=[0x1b5a], succ=[0x1a000]
    =================================
    0x1b61: v1b61(0x5d2c72a2ac16a3000000) = CONST 
    0x1b6e: v1b6e(0x1a000) = CONST 
    0x1b71: JUMP v1b6e(0x1a000)

    Begin block 0x1a000
    prev=[0x1b61], succ=[]
    =================================
    0x1a002: RETURNPRIVATE v1b30arg0, v1b61(0x5d2c72a2ac16a3000000)

    Begin block 0x1b72
    prev=[0x1b5a], succ=[0x1b7e, 0x1b7f]
    =================================
    0x1b73: v1b73(0x4) = CONST 
    0x1b75: v1b75(0x7) = CONST 
    0x1b78: v1b78(0x0) = GT v1b73(0x4), v1b75(0x7)
    0x1b79: v1b79(0x1) = ISZERO v1b78(0x0)
    0x1b7a: v1b7a(0x1b7f) = CONST 
    0x1b7d: JUMPI v1b7a(0x1b7f), v1b79(0x1)

    Begin block 0x1b7e
    prev=[0x1b72], succ=[]
    =================================
    0x1b7e: THROW 

    Begin block 0x1b7f
    prev=[0x1b72], succ=[0x1b99, 0x1b9a]
    =================================
    0x1b80: v1b80(0x0) = CONST 
    0x1b82: v1b82(0x15) = CONST 
    0x1b85: v1b85 = SLOAD v1b80(0x0)
    0x1b87: v1b87(0x100) = CONST 
    0x1b8a: v1b8a(0x1000000000000000000000000000000000000000000) = EXP v1b87(0x100), v1b82(0x15)
    0x1b8c: v1b8c = DIV v1b85, v1b8a(0x1000000000000000000000000000000000000000000)
    0x1b8d: v1b8d(0xff) = CONST 
    0x1b8f: v1b8f = AND v1b8d(0xff), v1b8c
    0x1b90: v1b90(0x7) = CONST 
    0x1b93: v1b93 = GT v1b8f, v1b90(0x7)
    0x1b94: v1b94 = ISZERO v1b93
    0x1b95: v1b95(0x1b9a) = CONST 
    0x1b98: JUMPI v1b95(0x1b9a), v1b94

    Begin block 0x1b99
    prev=[0x1b7f], succ=[]
    =================================
    0x1b99: THROW 

    Begin block 0x1b9a
    prev=[0x1b7f], succ=[0x1ba1, 0x1bb3]
    =================================
    0x1b9b: v1b9b = EQ v1b8f, v1b73(0x4)
    0x1b9c: v1b9c = ISZERO v1b9b
    0x1b9d: v1b9d(0x1bb3) = CONST 
    0x1ba0: JUMPI v1b9d(0x1bb3), v1b9c

    Begin block 0x1ba1
    prev=[0x1b9a], succ=[0x1a022]
    =================================
    0x1ba1: v1ba1(0x1461b91395a4f3a800000) = CONST 
    0x1baf: v1baf(0x1a022) = CONST 
    0x1bb2: JUMP v1baf(0x1a022)

    Begin block 0x1a022
    prev=[0x1ba1], succ=[]
    =================================
    0x1a024: RETURNPRIVATE v1b30arg0, v1ba1(0x1461b91395a4f3a800000)

    Begin block 0x1bb3
    prev=[0x1b9a], succ=[0x1a044]
    =================================
    0xc5d0: vc5d0(0x1a044) = CONST 
    0xc5f0: JUMP vc5d0(0x1a044)

    Begin block 0x1a044
    prev=[0x1bb3], succ=[]
    =================================
    0x1a046: RETURNPRIVATE v1b30arg0, v1b31(0x0)

}

function ICOTokenHardCap()() public {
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
    prev=[0x1b5], succ=[0xa54]
    =================================
    0x1c1: v1c1(0x1c8) = CONST 
    0x1c4: v1c4(0xa54) = CONST 
    0x1c7: JUMP v1c4(0xa54)

    Begin block 0xa54
    prev=[0x1c0], succ=[0x1c8]
    =================================
    0xa55: va55(0x1461b91395a4f3a800000) = CONST 
    0xa62: JUMP v1c1(0x1c8)

    Begin block 0x1c8
    prev=[0xa54], succ=[]
    =================================
    0x1c9: v1c9(0x40) = CONST 
    0x1cb: v1cb = MLOAD v1c9(0x40)
    0x1cf: MSTORE v1cb, va55(0x1461b91395a4f3a800000)
    0x1d0: v1d0(0x20) = CONST 
    0x1d2: v1d2 = ADD v1d0(0x20), v1cb
    0x1d6: v1d6(0x40) = CONST 
    0x1d8: v1d8 = MLOAD v1d6(0x40)
    0x1db: v1db = SUB v1d2, v1d8
    0x1dd: RETURN v1d8, v1db

}

function 0x1bb7(v1bb7arg0, v1bb7arg1, v1bb7arg2) private {
    Begin block 0x1bb7
    prev=[], succ=[0x1bc4, 0x1bc5]
    =================================
    0x1bb8: v1bb8(0x0) = CONST 
    0x1bbe: v1bbe = ISZERO v1bb7arg0
    0x1bbf: v1bbf = ISZERO v1bbe
    0x1bc0: v1bc0(0x1bc5) = CONST 
    0x1bc3: JUMPI v1bc0(0x1bc5), v1bbf

    Begin block 0x1bc4
    prev=[0x1bb7], succ=[]
    =================================
    0x1bc4: THROW 

    Begin block 0x1bc5
    prev=[0x1bb7], succ=[]
    =================================
    0x1bc6: v1bc6 = DIV v1bb7arg1, v1bb7arg0
    0x1bd1: RETURNPRIVATE v1bb7arg2, v1bc6

}

function 0x1bd2(v1bd2arg0, v1bd2arg1, v1bd2arg2) private {
    Begin block 0x1bd2
    prev=[], succ=[0x1be4, 0x1bf3]
    =================================
    0x1bd3: v1bd3(0x0) = CONST 
    0x1bd8: v1bd8 = MUL v1bd2arg1, v1bd2arg0
    0x1bdb: v1bdb(0x0) = CONST 
    0x1bde: v1bde = EQ v1bd2arg1, v1bdb(0x0)
    0x1be0: v1be0(0x1bf3) = CONST 
    0x1be3: JUMPI v1be0(0x1bf3), v1bde

    Begin block 0x1be4
    prev=[0x1bd2], succ=[0x1bef, 0x1bf0]
    =================================
    0x1be9: v1be9 = ISZERO v1bd2arg1
    0x1bea: v1bea = ISZERO v1be9
    0x1beb: v1beb(0x1bf0) = CONST 
    0x1bee: JUMPI v1beb(0x1bf0), v1bea

    Begin block 0x1bef
    prev=[0x1be4], succ=[]
    =================================
    0x1bef: THROW 

    Begin block 0x1bf0
    prev=[0x1be4], succ=[0x1bf3]
    =================================
    0x1bf1: v1bf1 = DIV v1bd8, v1bd2arg1
    0x1bf2: v1bf2 = EQ v1bf1, v1bd2arg0
    0xcfd0: vcfd0(0x1bf3) = CONST 
    0xcff0: JUMP vcfd0(0x1bf3)

    Begin block 0x1bf3
    prev=[0x1bd2, 0x1bf0], succ=[0x1bfa, 0x1bfb]
    =================================
    0x1bf3_0x0: v1bf3_0 = PHI v1bde, v1bf2
    0x1bf4: v1bf4 = ISZERO v1bf3_0
    0x1bf5: v1bf5 = ISZERO v1bf4
    0x1bf6: v1bf6(0x1bfb) = CONST 
    0x1bf9: JUMPI v1bf6(0x1bfb), v1bf5

    Begin block 0x1bfa
    prev=[0x1bf3], succ=[]
    =================================
    0x1bfa: THROW 

    Begin block 0x1bfb
    prev=[0x1bf3], succ=[]
    =================================
    0x1c04: RETURNPRIVATE v1bd2arg2, v1bd8

}

function 0x1c1e(v1c1earg0, v1c1earg1) private {
    Begin block 0x1c1e
    prev=[], succ=[0x1c4e, 0x1c4f]
    =================================
    0x1c1f: v1c1f(0x0) = CONST 
    0x1c22: v1c22(0x15) = CONST 
    0x1c25: v1c25 = SLOAD v1c1f(0x0)
    0x1c27: v1c27(0x100) = CONST 
    0x1c2a: v1c2a(0x1000000000000000000000000000000000000000000) = EXP v1c27(0x100), v1c22(0x15)
    0x1c2c: v1c2c = DIV v1c25, v1c2a(0x1000000000000000000000000000000000000000000)
    0x1c2d: v1c2d(0xff) = CONST 
    0x1c2f: v1c2f = AND v1c2d(0xff), v1c2c
    0x1c33: v1c33(0x0) = CONST 
    0x1c35: v1c35(0x15) = CONST 
    0x1c37: v1c37(0x100) = CONST 
    0x1c3a: v1c3a(0x1000000000000000000000000000000000000000000) = EXP v1c37(0x100), v1c35(0x15)
    0x1c3c: v1c3c = SLOAD v1c33(0x0)
    0x1c3e: v1c3e(0xff) = CONST 
    0x1c40: v1c40(0xff000000000000000000000000000000000000000000) = MUL v1c3e(0xff), v1c3a(0x1000000000000000000000000000000000000000000)
    0x1c41: v1c41(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT v1c40(0xff000000000000000000000000000000000000000000)
    0x1c42: v1c42 = AND v1c41(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff), v1c3c
    0x1c45: v1c45(0x7) = CONST 
    0x1c48: v1c48 = GT v1c1earg0, v1c45(0x7)
    0x1c49: v1c49 = ISZERO v1c48
    0x1c4a: v1c4a(0x1c4f) = CONST 
    0x1c4d: JUMPI v1c4a(0x1c4f), v1c49

    Begin block 0x1c4e
    prev=[0x1c1e], succ=[]
    =================================
    0x1c4e: THROW 

    Begin block 0x1c4f
    prev=[0x1c1e], succ=[0x1c86, 0x1c87]
    =================================
    0x1c50: v1c50 = MUL v1c1earg0, v1c3a(0x1000000000000000000000000000000000000000000)
    0x1c51: v1c51 = OR v1c50, v1c42
    0x1c53: SSTORE v1c33(0x0), v1c51
    0x1c55: v1c55(0xe8a97ea87e4388fa22d496b95a8ed5ced6717f49790318de2b928aaf37a021d8) = CONST 
    0x1c78: v1c78(0x40) = CONST 
    0x1c7a: v1c7a = MLOAD v1c78(0x40)
    0x1c7d: v1c7d(0x7) = CONST 
    0x1c80: v1c80 = GT v1c2f, v1c7d(0x7)
    0x1c81: v1c81 = ISZERO v1c80
    0x1c82: v1c82(0x1c87) = CONST 
    0x1c85: JUMPI v1c82(0x1c87), v1c81

    Begin block 0x1c86
    prev=[0x1c4f], succ=[]
    =================================
    0x1c86: THROW 

    Begin block 0x1c87
    prev=[0x1c4f], succ=[0x1c9a, 0x1c9b]
    =================================
    0x1c88: v1c88(0xff) = CONST 
    0x1c8a: v1c8a = AND v1c88(0xff), v1c2f
    0x1c8c: MSTORE v1c7a, v1c8a
    0x1c8d: v1c8d(0x20) = CONST 
    0x1c8f: v1c8f = ADD v1c8d(0x20), v1c7a
    0x1c91: v1c91(0x7) = CONST 
    0x1c94: v1c94 = GT v1c1earg0, v1c91(0x7)
    0x1c95: v1c95 = ISZERO v1c94
    0x1c96: v1c96(0x1c9b) = CONST 
    0x1c99: JUMPI v1c96(0x1c9b), v1c95

    Begin block 0x1c9a
    prev=[0x1c87], succ=[]
    =================================
    0x1c9a: THROW 

    Begin block 0x1c9b
    prev=[0x1c87], succ=[]
    =================================
    0x1c9c: v1c9c(0xff) = CONST 
    0x1c9e: v1c9e = AND v1c9c(0xff), v1c1earg0
    0x1ca0: MSTORE v1c8f, v1c9e
    0x1ca1: v1ca1(0x20) = CONST 
    0x1ca3: v1ca3 = ADD v1ca1(0x20), v1c8f
    0x1ca8: v1ca8(0x40) = CONST 
    0x1caa: v1caa = MLOAD v1ca8(0x40)
    0x1cad: v1cad = SUB v1ca3, v1caa
    0x1caf: LOG1 v1caa, v1cad, v1c55(0xe8a97ea87e4388fa22d496b95a8ed5ced6717f49790318de2b928aaf37a021d8)
    0x1cb2: RETURNPRIVATE v1c1earg1

}

function finishPreIco()() public {
    Begin block 0x1de
    prev=[], succ=[0x1e5, 0x1e9]
    =================================
    0x1df: v1df = CALLVALUE 
    0x1e0: v1e0 = ISZERO v1df
    0x1e1: v1e1(0x1e9) = CONST 
    0x1e4: JUMPI v1e1(0x1e9), v1e0

    Begin block 0x1e5
    prev=[0x1de], succ=[]
    =================================
    0x1e5: v1e5(0x0) = CONST 
    0x1e8: REVERT v1e5(0x0), v1e5(0x0)

    Begin block 0x1e9
    prev=[0x1de], succ=[0x1f1]
    =================================
    0x1ea: v1ea(0x1f1) = CONST 
    0x1ed: v1ed(0xa63) = CONST 
    0x1f0: CALLPRIVATE v1ed(0xa63), v1ea(0x1f1)

    Begin block 0x1f1
    prev=[0x1e9], succ=[]
    =================================
    0x1f2: STOP 

}

function pausePreSale()() public {
    Begin block 0x1f3
    prev=[], succ=[0x1fa, 0x1fe]
    =================================
    0x1f4: v1f4 = CALLVALUE 
    0x1f5: v1f5 = ISZERO v1f4
    0x1f6: v1f6(0x1fe) = CONST 
    0x1f9: JUMPI v1f6(0x1fe), v1f5

    Begin block 0x1fa
    prev=[0x1f3], succ=[]
    =================================
    0x1fa: v1fa(0x0) = CONST 
    0x1fd: REVERT v1fa(0x0), v1fa(0x0)

    Begin block 0x1fe
    prev=[0x1f3], succ=[0x206]
    =================================
    0x1ff: v1ff(0x206) = CONST 
    0x202: v202(0xb79) = CONST 
    0x205: CALLPRIVATE v202(0xb79), v1ff(0x206)

    Begin block 0x206
    prev=[0x1fe], succ=[]
    =================================
    0x207: STOP 

}

function changeOracle(address)() public {
    Begin block 0x208
    prev=[], succ=[0x20f, 0x213]
    =================================
    0x209: v209 = CALLVALUE 
    0x20a: v20a = ISZERO v209
    0x20b: v20b(0x213) = CONST 
    0x20e: JUMPI v20b(0x213), v20a

    Begin block 0x20f
    prev=[0x208], succ=[]
    =================================
    0x20f: v20f(0x0) = CONST 
    0x212: REVERT v20f(0x0), v20f(0x0)

    Begin block 0x213
    prev=[0x208], succ=[0xc14]
    =================================
    0x214: v214(0x23f) = CONST 
    0x217: v217(0x4) = CONST 
    0x21b: v21b = CALLDATALOAD v217(0x4)
    0x21c: v21c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x231: v231 = AND v21c(0xffffffffffffffffffffffffffffffffffffffff), v21b
    0x233: v233(0x20) = CONST 
    0x235: v235(0x24) = ADD v233(0x20), v217(0x4)
    0x23b: v23b(0xc14) = CONST 
    0x23e: JUMP v23b(0xc14)

    Begin block 0xc14
    prev=[0x213], succ=[0xc6b, 0xc6f]
    =================================
    0xc15: vc15(0x0) = CONST 
    0xc19: vc19 = SLOAD vc15(0x0)
    0xc1b: vc1b(0x100) = CONST 
    0xc1e: vc1e(0x1) = EXP vc1b(0x100), vc15(0x0)
    0xc20: vc20 = DIV vc19, vc1e(0x1)
    0xc21: vc21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc36: vc36 = AND vc21(0xffffffffffffffffffffffffffffffffffffffff), vc20
    0xc37: vc37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4c: vc4c = AND vc37(0xffffffffffffffffffffffffffffffffffffffff), vc36
    0xc4d: vc4d = CALLER 
    0xc4e: vc4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc63: vc63 = AND vc4e(0xffffffffffffffffffffffffffffffffffffffff), vc4d
    0xc64: vc64 = EQ vc63, vc4c
    0xc65: vc65 = ISZERO vc64
    0xc66: vc66 = ISZERO vc65
    0xc67: vc67(0xc6f) = CONST 
    0xc6a: JUMPI vc67(0xc6f), vc66

    Begin block 0xc6b
    prev=[0xc14], succ=[]
    =================================
    0xc6b: vc6b(0x0) = CONST 
    0xc6e: REVERT vc6b(0x0), vc6b(0x0)

    Begin block 0xc6f
    prev=[0xc14], succ=[0xc91, 0xc95]
    =================================
    0xc70: vc70(0x0) = CONST 
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc88: vc88 = AND vc73(0xffffffffffffffffffffffffffffffffffffffff), v231
    0xc89: vc89 = EQ vc88, vc70(0x0)
    0xc8a: vc8a = ISZERO vc89
    0xc8b: vc8b = ISZERO vc8a
    0xc8c: vc8c = ISZERO vc8b
    0xc8d: vc8d(0xc95) = CONST 
    0xc90: JUMPI vc8d(0xc95), vc8c

    Begin block 0xc91
    prev=[0xc6f], succ=[]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc94: REVERT vc91(0x0), vc91(0x0)

    Begin block 0xc95
    prev=[0xc6f], succ=[0x23f]
    =================================
    0xc97: vc97(0xc) = CONST 
    0xc99: vc99(0x0) = CONST 
    0xc9b: vc9b(0x100) = CONST 
    0xc9e: vc9e(0x1) = EXP vc9b(0x100), vc99(0x0)
    0xca0: vca0 = SLOAD vc97(0xc)
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb7: vcb7(0xffffffffffffffffffffffffffffffffffffffff) = MUL vca2(0xffffffffffffffffffffffffffffffffffffffff), vc9e(0x1)
    0xcb8: vcb8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcb7(0xffffffffffffffffffffffffffffffffffffffff)
    0xcb9: vcb9 = AND vcb8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vca0
    0xcbc: vcbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd1: vcd1 = AND vcbc(0xffffffffffffffffffffffffffffffffffffffff), v231
    0xcd2: vcd2 = MUL vcd1, vc9e(0x1)
    0xcd3: vcd3 = OR vcd2, vcb9
    0xcd5: SSTORE vc97(0xc), vcd3
    0xcd8: JUMP v214(0x23f)

    Begin block 0x23f
    prev=[0xc95], succ=[]
    =================================
    0x240: STOP 

}

function pauseSale()() public {
    Begin block 0x241
    prev=[], succ=[0x248, 0x24c]
    =================================
    0x242: v242 = CALLVALUE 
    0x243: v243 = ISZERO v242
    0x244: v244(0x24c) = CONST 
    0x247: JUMPI v244(0x24c), v243

    Begin block 0x248
    prev=[0x241], succ=[]
    =================================
    0x248: v248(0x0) = CONST 
    0x24b: REVERT v248(0x0), v248(0x0)

    Begin block 0x24c
    prev=[0x241], succ=[0x254]
    =================================
    0x24d: v24d(0x254) = CONST 
    0x250: v250(0xcd9) = CONST 
    0x253: CALLPRIVATE v250(0xcd9), v24d(0x254)

    Begin block 0x254
    prev=[0x24c], succ=[]
    =================================
    0x255: STOP 

}

function soldTokens()() public {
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
    prev=[0x256], succ=[0xd74]
    =================================
    0x262: v262(0x269) = CONST 
    0x265: v265(0xd74) = CONST 
    0x268: JUMP v265(0xd74)

    Begin block 0xd74
    prev=[0x261], succ=[0x269]
    =================================
    0xd75: vd75(0x9) = CONST 
    0xd77: vd77 = SLOAD vd75(0x9)
    0xd79: JUMP v262(0x269)

    Begin block 0x269
    prev=[0xd74], succ=[]
    =================================
    0x26a: v26a(0x40) = CONST 
    0x26c: v26c = MLOAD v26a(0x40)
    0x270: MSTORE v26c, vd77
    0x271: v271(0x20) = CONST 
    0x273: v273 = ADD v271(0x20), v26c
    0x277: v277(0x40) = CONST 
    0x279: v279 = MLOAD v277(0x40)
    0x27c: v27c = SUB v273, v279
    0x27e: RETURN v279, v27c

}

function startCompanySell()() public {
    Begin block 0x27f
    prev=[], succ=[0x286, 0x28a]
    =================================
    0x280: v280 = CALLVALUE 
    0x281: v281 = ISZERO v280
    0x282: v282(0x28a) = CONST 
    0x285: JUMPI v282(0x28a), v281

    Begin block 0x286
    prev=[0x27f], succ=[]
    =================================
    0x286: v286(0x0) = CONST 
    0x289: REVERT v286(0x0), v286(0x0)

    Begin block 0x28a
    prev=[0x27f], succ=[0x292]
    =================================
    0x28b: v28b(0x292) = CONST 
    0x28e: v28e(0xd7a) = CONST 
    0x291: CALLPRIVATE v28e(0xd7a), v28b(0x292)

    Begin block 0x292
    prev=[0x28a], succ=[]
    =================================
    0x293: STOP 

}

function finishMinting()() public {
    Begin block 0x294
    prev=[], succ=[0x29b, 0x29f]
    =================================
    0x295: v295 = CALLVALUE 
    0x296: v296 = ISZERO v295
    0x297: v297(0x29f) = CONST 
    0x29a: JUMPI v297(0x29f), v296

    Begin block 0x29b
    prev=[0x294], succ=[]
    =================================
    0x29b: v29b(0x0) = CONST 
    0x29e: REVERT v29b(0x0), v29b(0x0)

    Begin block 0x29f
    prev=[0x294], succ=[0xe15]
    =================================
    0x2a0: v2a0(0x2a7) = CONST 
    0x2a3: v2a3(0xe15) = CONST 
    0x2a6: JUMP v2a3(0xe15)

    Begin block 0xe15
    prev=[0x29f], succ=[0xe6c, 0xe70]
    =================================
    0xe16: ve16(0x0) = CONST 
    0xe1a: ve1a = SLOAD ve16(0x0)
    0xe1c: ve1c(0x100) = CONST 
    0xe1f: ve1f(0x1) = EXP ve1c(0x100), ve16(0x0)
    0xe21: ve21 = DIV ve1a, ve1f(0x1)
    0xe22: ve22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe37: ve37 = AND ve22(0xffffffffffffffffffffffffffffffffffffffff), ve21
    0xe38: ve38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4d: ve4d = AND ve38(0xffffffffffffffffffffffffffffffffffffffff), ve37
    0xe4e: ve4e = CALLER 
    0xe4f: ve4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe64: ve64 = AND ve4f(0xffffffffffffffffffffffffffffffffffffffff), ve4e
    0xe65: ve65 = EQ ve64, ve4d
    0xe66: ve66 = ISZERO ve65
    0xe67: ve67 = ISZERO ve66
    0xe68: ve68(0xe70) = CONST 
    0xe6b: JUMPI ve68(0xe70), ve67

    Begin block 0xe6c
    prev=[0xe15], succ=[]
    =================================
    0xe6c: ve6c(0x0) = CONST 
    0xe6f: REVERT ve6c(0x0), ve6c(0x0)

    Begin block 0xe70
    prev=[0xe15], succ=[0xefa, 0xefe]
    =================================
    0xe71: ve71(0x3) = CONST 
    0xe73: ve73(0x0) = CONST 
    0xe76: ve76 = SLOAD ve71(0x3)
    0xe78: ve78(0x100) = CONST 
    0xe7b: ve7b(0x1) = EXP ve78(0x100), ve73(0x0)
    0xe7d: ve7d = DIV ve76, ve7b(0x1)
    0xe7e: ve7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe93: ve93 = AND ve7e(0xffffffffffffffffffffffffffffffffffffffff), ve7d
    0xe94: ve94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xea9: vea9 = AND ve94(0xffffffffffffffffffffffffffffffffffffffff), ve93
    0xeaa: veaa(0x7d64bcb4) = CONST 
    0xeaf: veaf(0x0) = CONST 
    0xeb1: veb1(0x40) = CONST 
    0xeb3: veb3 = MLOAD veb1(0x40)
    0xeb4: veb4(0x20) = CONST 
    0xeb6: veb6 = ADD veb4(0x20), veb3
    0xeb7: MSTORE veb6, veaf(0x0)
    0xeb8: veb8(0x40) = CONST 
    0xeba: veba = MLOAD veb8(0x40)
    0xebc: vebc(0xffffffff) = CONST 
    0xec1: vec1(0x7d64bcb4) = AND vebc(0xffffffff), veaa(0x7d64bcb4)
    0xec2: vec2(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xee0: vee0(0x7d64bcb400000000000000000000000000000000000000000000000000000000) = MUL vec2(0x100000000000000000000000000000000000000000000000000000000), vec1(0x7d64bcb4)
    0xee2: MSTORE veba, vee0(0x7d64bcb400000000000000000000000000000000000000000000000000000000)
    0xee3: vee3(0x4) = CONST 
    0xee5: vee5 = ADD vee3(0x4), veba
    0xee6: vee6(0x20) = CONST 
    0xee8: vee8(0x40) = CONST 
    0xeea: veea = MLOAD vee8(0x40)
    0xeed: veed = SUB vee5, veea
    0xeef: veef(0x0) = CONST 
    0xef3: vef3 = EXTCODESIZE vea9
    0xef4: vef4 = ISZERO vef3
    0xef5: vef5 = ISZERO vef4
    0xef6: vef6(0xefe) = CONST 
    0xef9: JUMPI vef6(0xefe), vef5

    Begin block 0xefa
    prev=[0xe70], succ=[]
    =================================
    0xefa: vefa(0x0) = CONST 
    0xefd: REVERT vefa(0x0), vefa(0x0)

    Begin block 0xefe
    prev=[0xe70], succ=[0xf0b, 0xf0f]
    =================================
    0xeff: veff(0x2c6) = CONST 
    0xf02: vf02 = GAS 
    0xf03: vf03 = SUB vf02, veff(0x2c6)
    0xf04: vf04 = CALL vf03, vea9, veef(0x0), veea, veed, veea, vee6(0x20)
    0xf05: vf05 = ISZERO vf04
    0xf06: vf06 = ISZERO vf05
    0xf07: vf07(0xf0f) = CONST 
    0xf0a: JUMPI vf07(0xf0f), vf06

    Begin block 0xf0b
    prev=[0xefe], succ=[]
    =================================
    0xf0b: vf0b(0x0) = CONST 
    0xf0e: REVERT vf0b(0x0), vf0b(0x0)

    Begin block 0xf0f
    prev=[0xefe], succ=[0x2a7]
    =================================
    0xf13: vf13(0x40) = CONST 
    0xf15: vf15 = MLOAD vf13(0x40)
    0xf17: vf17 = MLOAD vf15
    0xf1b: JUMP v2a0(0x2a7)

    Begin block 0x2a7
    prev=[0xf0f], succ=[]
    =================================
    0x2a8: STOP 

}

function oracle()() public {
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
    prev=[0x2a9], succ=[0xf1c]
    =================================
    0x2b5: v2b5(0x2bc) = CONST 
    0x2b8: v2b8(0xf1c) = CONST 
    0x2bb: JUMP v2b8(0xf1c)

    Begin block 0xf1c
    prev=[0x2b4], succ=[0x2bc]
    =================================
    0xf1d: vf1d(0xc) = CONST 
    0xf1f: vf1f(0x0) = CONST 
    0xf22: vf22 = SLOAD vf1d(0xc)
    0xf24: vf24(0x100) = CONST 
    0xf27: vf27(0x1) = EXP vf24(0x100), vf1f(0x0)
    0xf29: vf29 = DIV vf22, vf27(0x1)
    0xf2a: vf2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3f: vf3f = AND vf2a(0xffffffffffffffffffffffffffffffffffffffff), vf29
    0xf41: JUMP v2b5(0x2bc)

    Begin block 0x2bc
    prev=[0xf1c], succ=[]
    =================================
    0x2bd: v2bd(0x40) = CONST 
    0x2bf: v2bf = MLOAD v2bd(0x40)
    0x2c2: v2c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d7: v2d7 = AND v2c2(0xffffffffffffffffffffffffffffffffffffffff), vf3f
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ed: v2ed = AND v2d8(0xffffffffffffffffffffffffffffffffffffffff), v2d7
    0x2ef: MSTORE v2bf, v2ed
    0x2f0: v2f0(0x20) = CONST 
    0x2f2: v2f2 = ADD v2f0(0x20), v2bf
    0x2f6: v2f6(0x40) = CONST 
    0x2f8: v2f8 = MLOAD v2f6(0x40)
    0x2fb: v2fb = SUB v2f2, v2f8
    0x2fd: RETURN v2f8, v2fb

}

function startICO()() public {
    Begin block 0x2fe
    prev=[], succ=[0x305, 0x309]
    =================================
    0x2ff: v2ff = CALLVALUE 
    0x300: v300 = ISZERO v2ff
    0x301: v301(0x309) = CONST 
    0x304: JUMPI v301(0x309), v300

    Begin block 0x305
    prev=[0x2fe], succ=[]
    =================================
    0x305: v305(0x0) = CONST 
    0x308: REVERT v305(0x0), v305(0x0)

    Begin block 0x309
    prev=[0x2fe], succ=[0xf42]
    =================================
    0x30a: v30a(0x311) = CONST 
    0x30d: v30d(0xf42) = CONST 
    0x310: JUMP v30d(0xf42)

    Begin block 0xf42
    prev=[0x309], succ=[0x311]
    =================================
    0xf43: vf43(0x4) = CONST 
    0xf45: vf45 = SLOAD vf43(0x4)
    0xf47: JUMP v30a(0x311)

    Begin block 0x311
    prev=[0xf42], succ=[]
    =================================
    0x312: v312(0x40) = CONST 
    0x314: v314 = MLOAD v312(0x40)
    0x318: MSTORE v314, vf45
    0x319: v319(0x20) = CONST 
    0x31b: v31b = ADD v319(0x20), v314
    0x31f: v31f(0x40) = CONST 
    0x321: v321 = MLOAD v31f(0x40)
    0x324: v324 = SUB v31b, v321
    0x326: RETURN v321, v324

}

function owner()() public {
    Begin block 0x327
    prev=[], succ=[0x32e, 0x332]
    =================================
    0x328: v328 = CALLVALUE 
    0x329: v329 = ISZERO v328
    0x32a: v32a(0x332) = CONST 
    0x32d: JUMPI v32a(0x332), v329

    Begin block 0x32e
    prev=[0x327], succ=[]
    =================================
    0x32e: v32e(0x0) = CONST 
    0x331: REVERT v32e(0x0), v32e(0x0)

    Begin block 0x332
    prev=[0x327], succ=[0xf48]
    =================================
    0x333: v333(0x33a) = CONST 
    0x336: v336(0xf48) = CONST 
    0x339: JUMP v336(0xf48)

    Begin block 0xf48
    prev=[0x332], succ=[0x33a]
    =================================
    0xf49: vf49(0x0) = CONST 
    0xf4d: vf4d = SLOAD vf49(0x0)
    0xf4f: vf4f(0x100) = CONST 
    0xf52: vf52(0x1) = EXP vf4f(0x100), vf49(0x0)
    0xf54: vf54 = DIV vf4d, vf52(0x1)
    0xf55: vf55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6a: vf6a = AND vf55(0xffffffffffffffffffffffffffffffffffffffff), vf54
    0xf6c: JUMP v333(0x33a)

    Begin block 0x33a
    prev=[0xf48], succ=[]
    =================================
    0x33b: v33b(0x40) = CONST 
    0x33d: v33d = MLOAD v33b(0x40)
    0x340: v340(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x355: v355 = AND v340(0xffffffffffffffffffffffffffffffffffffffff), vf6a
    0x356: v356(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36b: v36b = AND v356(0xffffffffffffffffffffffffffffffffffffffff), v355
    0x36d: MSTORE v33d, v36b
    0x36e: v36e(0x20) = CONST 
    0x370: v370 = ADD v36e(0x20), v33d
    0x374: v374(0x40) = CONST 
    0x376: v376 = MLOAD v374(0x40)
    0x379: v379 = SUB v370, v376
    0x37b: RETURN v376, v379

}

function preICOTokenHardCap()() public {
    Begin block 0x37c
    prev=[], succ=[0x383, 0x387]
    =================================
    0x37d: v37d = CALLVALUE 
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x37c], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x37c], succ=[0xf6d]
    =================================
    0x388: v388(0x38f) = CONST 
    0x38b: v38b(0xf6d) = CONST 
    0x38e: JUMP v38b(0xf6d)

    Begin block 0xf6d
    prev=[0x387], succ=[0x38f]
    =================================
    0xf6e: vf6e(0x5d2c72a2ac16a3000000) = CONST 
    0xf7a: JUMP v388(0x38f)

    Begin block 0x38f
    prev=[0xf6d], succ=[]
    =================================
    0x390: v390(0x40) = CONST 
    0x392: v392 = MLOAD v390(0x40)
    0x396: MSTORE v392, vf6e(0x5d2c72a2ac16a3000000)
    0x397: v397(0x20) = CONST 
    0x399: v399 = ADD v397(0x20), v392
    0x39d: v39d(0x40) = CONST 
    0x39f: v39f = MLOAD v39d(0x40)
    0x3a2: v3a2 = SUB v399, v39f
    0x3a4: RETURN v39f, v3a2

}

function priceUSD()() public {
    Begin block 0x3a5
    prev=[], succ=[0x3ac, 0x3b0]
    =================================
    0x3a6: v3a6 = CALLVALUE 
    0x3a7: v3a7 = ISZERO v3a6
    0x3a8: v3a8(0x3b0) = CONST 
    0x3ab: JUMPI v3a8(0x3b0), v3a7

    Begin block 0x3ac
    prev=[0x3a5], succ=[]
    =================================
    0x3ac: v3ac(0x0) = CONST 
    0x3af: REVERT v3ac(0x0), v3ac(0x0)

    Begin block 0x3b0
    prev=[0x3a5], succ=[0xf7b]
    =================================
    0x3b1: v3b1(0x3b8) = CONST 
    0x3b4: v3b4(0xf7b) = CONST 
    0x3b7: JUMP v3b4(0xf7b)

    Begin block 0xf7b
    prev=[0x3b0], succ=[0x3b8]
    =================================
    0xf7c: vf7c(0xa) = CONST 
    0xf7e: vf7e = SLOAD vf7c(0xa)
    0xf80: JUMP v3b1(0x3b8)

    Begin block 0x3b8
    prev=[0xf7b], succ=[]
    =================================
    0x3b9: v3b9(0x40) = CONST 
    0x3bb: v3bb = MLOAD v3b9(0x40)
    0x3bf: MSTORE v3bb, vf7e
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v3bb
    0x3c6: v3c6(0x40) = CONST 
    0x3c8: v3c8 = MLOAD v3c6(0x40)
    0x3cb: v3cb = SUB v3c2, v3c8
    0x3cd: RETURN v3c8, v3cb

}

function startIco(uint256,uint256)() public {
    Begin block 0x3ce
    prev=[], succ=[0x3d5, 0x3d9]
    =================================
    0x3cf: v3cf = CALLVALUE 
    0x3d0: v3d0 = ISZERO v3cf
    0x3d1: v3d1(0x3d9) = CONST 
    0x3d4: JUMPI v3d1(0x3d9), v3d0

    Begin block 0x3d5
    prev=[0x3ce], succ=[]
    =================================
    0x3d5: v3d5(0x0) = CONST 
    0x3d8: REVERT v3d5(0x0), v3d5(0x0)

    Begin block 0x3d9
    prev=[0x3ce], succ=[0x3f8]
    =================================
    0x3da: v3da(0x3f8) = CONST 
    0x3dd: v3dd(0x4) = CONST 
    0x3e1: v3e1 = CALLDATALOAD v3dd(0x4)
    0x3e3: v3e3(0x20) = CONST 
    0x3e5: v3e5(0x24) = ADD v3e3(0x20), v3dd(0x4)
    0x3ea: v3ea = CALLDATALOAD v3e5(0x24)
    0x3ec: v3ec(0x20) = CONST 
    0x3ee: v3ee(0x44) = ADD v3ec(0x20), v3e5(0x24)
    0x3f4: v3f4(0xf81) = CONST 
    0x3f7: CALLPRIVATE v3f4(0xf81), v3ea, v3e1, v3da(0x3f8)

    Begin block 0x3f8
    prev=[0x3d9], succ=[]
    =================================
    0x3f9: STOP 

}

function getDouble()() public {
    Begin block 0x3fa
    prev=[], succ=[0x401, 0x405]
    =================================
    0x3fb: v3fb = CALLVALUE 
    0x3fc: v3fc = ISZERO v3fb
    0x3fd: v3fd(0x405) = CONST 
    0x400: JUMPI v3fd(0x405), v3fc

    Begin block 0x401
    prev=[0x3fa], succ=[]
    =================================
    0x401: v401(0x0) = CONST 
    0x404: REVERT v401(0x0), v401(0x0)

    Begin block 0x405
    prev=[0x3fa], succ=[0x10a6]
    =================================
    0x406: v406(0x40d) = CONST 
    0x409: v409(0x10a6) = CONST 
    0x40c: JUMP v409(0x10a6)

    Begin block 0x10a6
    prev=[0x405], succ=[0x10bf, 0x10c3]
    =================================
    0x10a7: v10a7(0x0) = CONST 
    0x10aa: v10aa(0x14) = CONST 
    0x10ad: v10ad = SLOAD v10a7(0x0)
    0x10af: v10af(0x100) = CONST 
    0x10b2: v10b2(0x10000000000000000000000000000000000000000) = EXP v10af(0x100), v10aa(0x14)
    0x10b4: v10b4 = DIV v10ad, v10b2(0x10000000000000000000000000000000000000000)
    0x10b5: v10b5(0xff) = CONST 
    0x10b7: v10b7 = AND v10b5(0xff), v10b4
    0x10b8: v10b8 = ISZERO v10b7
    0x10b9: v10b9 = ISZERO v10b8
    0x10ba: v10ba = ISZERO v10b9
    0x10bb: v10bb(0x10c3) = CONST 
    0x10be: JUMPI v10bb(0x10c3), v10ba

    Begin block 0x10bf
    prev=[0x10a6], succ=[]
    =================================
    0x10bf: v10bf(0x0) = CONST 
    0x10c2: REVERT v10bf(0x0), v10bf(0x0)

    Begin block 0x10c3
    prev=[0x10a6], succ=[0x10ea, 0x10eb]
    =================================
    0x10c4: v10c4(0x1) = CONST 
    0x10c6: v10c6(0x0) = CONST 
    0x10c8: v10c8(0x14) = CONST 
    0x10ca: v10ca(0x100) = CONST 
    0x10cd: v10cd(0x10000000000000000000000000000000000000000) = EXP v10ca(0x100), v10c8(0x14)
    0x10cf: v10cf = SLOAD v10c6(0x0)
    0x10d1: v10d1(0xff) = CONST 
    0x10d3: v10d3(0xff0000000000000000000000000000000000000000) = MUL v10d1(0xff), v10cd(0x10000000000000000000000000000000000000000)
    0x10d4: v10d4(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v10d3(0xff0000000000000000000000000000000000000000)
    0x10d5: v10d5 = AND v10d4(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v10cf
    0x10d8: v10d8(0x0) = ISZERO v10c4(0x1)
    0x10d9: v10d9(0x1) = ISZERO v10d8(0x0)
    0x10da: v10da(0x10000000000000000000000000000000000000000) = MUL v10d9(0x1), v10cd(0x10000000000000000000000000000000000000000)
    0x10db: v10db = OR v10da(0x10000000000000000000000000000000000000000), v10d5
    0x10dd: SSTORE v10c6(0x0), v10db
    0x10df: v10df(0x4) = CONST 
    0x10e1: v10e1(0x7) = CONST 
    0x10e4: v10e4(0x0) = GT v10df(0x4), v10e1(0x7)
    0x10e5: v10e5(0x1) = ISZERO v10e4(0x0)
    0x10e6: v10e6(0x10eb) = CONST 
    0x10e9: JUMPI v10e6(0x10eb), v10e5(0x1)

    Begin block 0x10ea
    prev=[0x10c3], succ=[]
    =================================
    0x10ea: THROW 

    Begin block 0x10eb
    prev=[0x10c3], succ=[0x1105, 0x1106]
    =================================
    0x10ec: v10ec(0x0) = CONST 
    0x10ee: v10ee(0x15) = CONST 
    0x10f1: v10f1 = SLOAD v10ec(0x0)
    0x10f3: v10f3(0x100) = CONST 
    0x10f6: v10f6(0x1000000000000000000000000000000000000000000) = EXP v10f3(0x100), v10ee(0x15)
    0x10f8: v10f8 = DIV v10f1, v10f6(0x1000000000000000000000000000000000000000000)
    0x10f9: v10f9(0xff) = CONST 
    0x10fb: v10fb = AND v10f9(0xff), v10f8
    0x10fc: v10fc(0x7) = CONST 
    0x10ff: v10ff = GT v10fb, v10fc(0x7)
    0x1100: v1100 = ISZERO v10ff
    0x1101: v1101(0x1106) = CONST 
    0x1104: JUMPI v1101(0x1106), v1100

    Begin block 0x1105
    prev=[0x10eb], succ=[]
    =================================
    0x1105: THROW 

    Begin block 0x1106
    prev=[0x10eb], succ=[0x110d, 0x1136]
    =================================
    0x1107: v1107 = EQ v10fb, v10df(0x4)
    0x1109: v1109(0x1136) = CONST 
    0x110c: JUMPI v1109(0x1136), v1107

    Begin block 0x110d
    prev=[0x1106], succ=[0x1118, 0x1119]
    =================================
    0x110e: v110e(0x7) = CONST 
    0x1112: v1112(0x0) = GT v110e(0x7), v110e(0x7)
    0x1113: v1113(0x1) = ISZERO v1112(0x0)
    0x1114: v1114(0x1119) = CONST 
    0x1117: JUMPI v1114(0x1119), v1113(0x1)

    Begin block 0x1118
    prev=[0x110d], succ=[]
    =================================
    0x1118: THROW 

    Begin block 0x1119
    prev=[0x110d], succ=[0x1133, 0x1134]
    =================================
    0x111a: v111a(0x0) = CONST 
    0x111c: v111c(0x15) = CONST 
    0x111f: v111f = SLOAD v111a(0x0)
    0x1121: v1121(0x100) = CONST 
    0x1124: v1124(0x1000000000000000000000000000000000000000000) = EXP v1121(0x100), v111c(0x15)
    0x1126: v1126 = DIV v111f, v1124(0x1000000000000000000000000000000000000000000)
    0x1127: v1127(0xff) = CONST 
    0x1129: v1129 = AND v1127(0xff), v1126
    0x112a: v112a(0x7) = CONST 
    0x112d: v112d = GT v1129, v112a(0x7)
    0x112e: v112e = ISZERO v112d
    0x112f: v112f(0x1134) = CONST 
    0x1132: JUMPI v112f(0x1134), v112e

    Begin block 0x1133
    prev=[0x1119], succ=[]
    =================================
    0x1133: THROW 

    Begin block 0x1134
    prev=[0x1119], succ=[0x1136]
    =================================
    0x1135: v1135 = EQ v1129, v110e(0x7)
    0x89d0: v89d0(0x1136) = CONST 
    0x89f0: JUMP v89d0(0x1136)

    Begin block 0x1136
    prev=[0x1106, 0x1134], succ=[0x113d, 0x1141]
    =================================
    0x1136_0x0: v1136_0 = PHI v1107, v1135
    0x1137: v1137 = ISZERO v1136_0
    0x1138: v1138 = ISZERO v1137
    0x1139: v1139(0x1141) = CONST 
    0x113c: JUMPI v1139(0x1141), v1138

    Begin block 0x113d
    prev=[0x1136], succ=[]
    =================================
    0x113d: v113d(0x0) = CONST 
    0x1140: REVERT v113d(0x0), v113d(0x0)

    Begin block 0x1141
    prev=[0x1136], succ=[0x114d, 0x114e]
    =================================
    0x1142: v1142(0x4) = CONST 
    0x1144: v1144(0x7) = CONST 
    0x1147: v1147(0x0) = GT v1142(0x4), v1144(0x7)
    0x1148: v1148(0x1) = ISZERO v1147(0x0)
    0x1149: v1149(0x114e) = CONST 
    0x114c: JUMPI v1149(0x114e), v1148(0x1)

    Begin block 0x114d
    prev=[0x1141], succ=[]
    =================================
    0x114d: THROW 

    Begin block 0x114e
    prev=[0x1141], succ=[0x1168, 0x1169]
    =================================
    0x114f: v114f(0x0) = CONST 
    0x1151: v1151(0x15) = CONST 
    0x1154: v1154 = SLOAD v114f(0x0)
    0x1156: v1156(0x100) = CONST 
    0x1159: v1159(0x1000000000000000000000000000000000000000000) = EXP v1156(0x100), v1151(0x15)
    0x115b: v115b = DIV v1154, v1159(0x1000000000000000000000000000000000000000000)
    0x115c: v115c(0xff) = CONST 
    0x115e: v115e = AND v115c(0xff), v115b
    0x115f: v115f(0x7) = CONST 
    0x1162: v1162 = GT v115e, v115f(0x7)
    0x1163: v1163 = ISZERO v1162
    0x1164: v1164(0x1169) = CONST 
    0x1167: JUMPI v1164(0x1169), v1163

    Begin block 0x1168
    prev=[0x114e], succ=[]
    =================================
    0x1168: THROW 

    Begin block 0x1169
    prev=[0x114e], succ=[0x1170, 0x1331]
    =================================
    0x116a: v116a = EQ v115e, v1142(0x4)
    0x116b: v116b = ISZERO v116a
    0x116c: v116c(0x1331) = CONST 
    0x116f: JUMPI v116c(0x1331), v116b

    Begin block 0x1170
    prev=[0x1169], succ=[0x12bf, 0x12c3]
    =================================
    0x1170: v1170(0x1) = CONST 
    0x1172: v1172(0x0) = CONST 
    0x1174: v1174 = CALLER 
    0x1175: v1175(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x118a: v118a = AND v1175(0xffffffffffffffffffffffffffffffffffffffff), v1174
    0x118b: v118b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a0: v11a0 = AND v118b(0xffffffffffffffffffffffffffffffffffffffff), v118a
    0x11a2: MSTORE v1172(0x0), v11a0
    0x11a3: v11a3(0x20) = CONST 
    0x11a5: v11a5(0x20) = ADD v11a3(0x20), v1172(0x0)
    0x11a8: MSTORE v11a5(0x20), v1170(0x1)
    0x11a9: v11a9(0x20) = CONST 
    0x11ab: v11ab(0x40) = ADD v11a9(0x20), v11a5(0x20)
    0x11ac: v11ac(0x0) = CONST 
    0x11ae: v11ae = SHA3 v11ac(0x0), v11ab(0x40)
    0x11af: v11af = SLOAD v11ae
    0x11b2: v11b2(0x0) = CONST 
    0x11b4: v11b4(0x1) = CONST 
    0x11b6: v11b6(0x0) = CONST 
    0x11b8: v11b8 = CALLER 
    0x11b9: v11b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ce: v11ce = AND v11b9(0xffffffffffffffffffffffffffffffffffffffff), v11b8
    0x11cf: v11cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e4: v11e4 = AND v11cf(0xffffffffffffffffffffffffffffffffffffffff), v11ce
    0x11e6: MSTORE v11b6(0x0), v11e4
    0x11e7: v11e7(0x20) = CONST 
    0x11e9: v11e9(0x20) = ADD v11e7(0x20), v11b6(0x0)
    0x11ec: MSTORE v11e9(0x20), v11b4(0x1)
    0x11ed: v11ed(0x20) = CONST 
    0x11ef: v11ef(0x40) = ADD v11ed(0x20), v11e9(0x20)
    0x11f0: v11f0(0x0) = CONST 
    0x11f2: v11f2 = SHA3 v11f0(0x0), v11ef(0x40)
    0x11f5: SSTORE v11f2, v11b2(0x0)
    0x11f7: v11f7(0x3) = CONST 
    0x11f9: v11f9(0x0) = CONST 
    0x11fc: v11fc = SLOAD v11f7(0x3)
    0x11fe: v11fe(0x100) = CONST 
    0x1201: v1201(0x1) = EXP v11fe(0x100), v11f9(0x0)
    0x1203: v1203 = DIV v11fc, v1201(0x1)
    0x1204: v1204(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1219: v1219 = AND v1204(0xffffffffffffffffffffffffffffffffffffffff), v1203
    0x121a: v121a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122f: v122f = AND v121a(0xffffffffffffffffffffffffffffffffffffffff), v1219
    0x1230: v1230(0x40c10f19) = CONST 
    0x1235: v1235 = CALLER 
    0x1237: v1237(0x0) = CONST 
    0x1239: v1239(0x40) = CONST 
    0x123b: v123b = MLOAD v1239(0x40)
    0x123c: v123c(0x20) = CONST 
    0x123e: v123e = ADD v123c(0x20), v123b
    0x123f: MSTORE v123e, v1237(0x0)
    0x1240: v1240(0x40) = CONST 
    0x1242: v1242 = MLOAD v1240(0x40)
    0x1244: v1244(0xffffffff) = CONST 
    0x1249: v1249(0x40c10f19) = AND v1244(0xffffffff), v1230(0x40c10f19)
    0x124a: v124a(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1268: v1268(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v124a(0x100000000000000000000000000000000000000000000000000000000), v1249(0x40c10f19)
    0x126a: MSTORE v1242, v1268(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x126b: v126b(0x4) = CONST 
    0x126d: v126d = ADD v126b(0x4), v1242
    0x1270: v1270(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1285: v1285 = AND v1270(0xffffffffffffffffffffffffffffffffffffffff), v1235
    0x1286: v1286(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129b: v129b = AND v1286(0xffffffffffffffffffffffffffffffffffffffff), v1285
    0x129d: MSTORE v126d, v129b
    0x129e: v129e(0x20) = CONST 
    0x12a0: v12a0 = ADD v129e(0x20), v126d
    0x12a3: MSTORE v12a0, v11af
    0x12a4: v12a4(0x20) = CONST 
    0x12a6: v12a6 = ADD v12a4(0x20), v12a0
    0x12ab: v12ab(0x20) = CONST 
    0x12ad: v12ad(0x40) = CONST 
    0x12af: v12af = MLOAD v12ad(0x40)
    0x12b2: v12b2 = SUB v12a6, v12af
    0x12b4: v12b4(0x0) = CONST 
    0x12b8: v12b8 = EXTCODESIZE v122f
    0x12b9: v12b9 = ISZERO v12b8
    0x12ba: v12ba = ISZERO v12b9
    0x12bb: v12bb(0x12c3) = CONST 
    0x12be: JUMPI v12bb(0x12c3), v12ba

    Begin block 0x12bf
    prev=[0x1170], succ=[]
    =================================
    0x12bf: v12bf(0x0) = CONST 
    0x12c2: REVERT v12bf(0x0), v12bf(0x0)

    Begin block 0x12c3
    prev=[0x1170], succ=[0x12d0, 0x12d4]
    =================================
    0x12c4: v12c4(0x2c6) = CONST 
    0x12c7: v12c7 = GAS 
    0x12c8: v12c8 = SUB v12c7, v12c4(0x2c6)
    0x12c9: v12c9 = CALL v12c8, v122f, v12b4(0x0), v12af, v12b2, v12af, v12ab(0x20)
    0x12ca: v12ca = ISZERO v12c9
    0x12cb: v12cb = ISZERO v12ca
    0x12cc: v12cc(0x12d4) = CONST 
    0x12cf: JUMPI v12cc(0x12d4), v12cb

    Begin block 0x12d0
    prev=[0x12c3], succ=[]
    =================================
    0x12d0: v12d0(0x0) = CONST 
    0x12d3: REVERT v12d0(0x0), v12d0(0x0)

    Begin block 0x12d4
    prev=[0x12c3], succ=[0x1556]
    =================================
    0x12d8: v12d8(0x40) = CONST 
    0x12da: v12da = MLOAD v12d8(0x40)
    0x12dc: v12dc = MLOAD v12da
    0x12e1: v12e1(0x2) = CONST 
    0x12e3: v12e3(0x0) = CONST 
    0x12e5: v12e5 = CALLER 
    0x12e6: v12e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12fb: v12fb = AND v12e6(0xffffffffffffffffffffffffffffffffffffffff), v12e5
    0x12fc: v12fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1311: v1311 = AND v12fc(0xffffffffffffffffffffffffffffffffffffffff), v12fb
    0x1313: MSTORE v12e3(0x0), v1311
    0x1314: v1314(0x20) = CONST 
    0x1316: v1316(0x20) = ADD v1314(0x20), v12e3(0x0)
    0x1319: MSTORE v1316(0x20), v12e1(0x2)
    0x131a: v131a(0x20) = CONST 
    0x131c: v131c(0x40) = ADD v131a(0x20), v1316(0x20)
    0x131d: v131d(0x0) = CONST 
    0x131f: v131f = SHA3 v131d(0x0), v131c(0x40)
    0x1320: v1320(0x0) = CONST 
    0x1324: v1324 = SLOAD v131f
    0x1325: v1325 = ADD v1324, v11af
    0x132b: SSTORE v131f, v1325
    0x132d: v132d(0x1556) = CONST 
    0x1330: JUMP v132d(0x1556)

    Begin block 0x1556
    prev=[0x12d4, 0x1555], succ=[0x40d]
    =================================
    0x1557: v1557(0x0) = CONST 
    0x155a: v155a(0x14) = CONST 
    0x155c: v155c(0x100) = CONST 
    0x155f: v155f(0x10000000000000000000000000000000000000000) = EXP v155c(0x100), v155a(0x14)
    0x1561: v1561 = SLOAD v1557(0x0)
    0x1563: v1563(0xff) = CONST 
    0x1565: v1565(0xff0000000000000000000000000000000000000000) = MUL v1563(0xff), v155f(0x10000000000000000000000000000000000000000)
    0x1566: v1566(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1565(0xff0000000000000000000000000000000000000000)
    0x1567: v1567 = AND v1566(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1561
    0x156a: v156a(0x1) = ISZERO v1557(0x0)
    0x156b: v156b(0x0) = ISZERO v156a(0x1)
    0x156c: v156c(0x0) = MUL v156b(0x0), v155f(0x10000000000000000000000000000000000000000)
    0x156d: v156d = OR v156c(0x0), v1567
    0x156f: SSTORE v1557(0x0), v156d
    0x1572: JUMP v406(0x40d)

    Begin block 0x40d
    prev=[0x1556], succ=[]
    =================================
    0x40e: STOP 

    Begin block 0x1331
    prev=[0x1169], succ=[0x133c, 0x133d]
    =================================
    0x1332: v1332(0x7) = CONST 
    0x1336: v1336(0x0) = GT v1332(0x7), v1332(0x7)
    0x1337: v1337(0x1) = ISZERO v1336(0x0)
    0x1338: v1338(0x133d) = CONST 
    0x133b: JUMPI v1338(0x133d), v1337(0x1)

    Begin block 0x133c
    prev=[0x1331], succ=[]
    =================================
    0x133c: THROW 

    Begin block 0x133d
    prev=[0x1331], succ=[0x1357, 0x1358]
    =================================
    0x133e: v133e(0x0) = CONST 
    0x1340: v1340(0x15) = CONST 
    0x1343: v1343 = SLOAD v133e(0x0)
    0x1345: v1345(0x100) = CONST 
    0x1348: v1348(0x1000000000000000000000000000000000000000000) = EXP v1345(0x100), v1340(0x15)
    0x134a: v134a = DIV v1343, v1348(0x1000000000000000000000000000000000000000000)
    0x134b: v134b(0xff) = CONST 
    0x134d: v134d = AND v134b(0xff), v134a
    0x134e: v134e(0x7) = CONST 
    0x1351: v1351 = GT v134d, v134e(0x7)
    0x1352: v1352 = ISZERO v1351
    0x1353: v1353(0x1358) = CONST 
    0x1356: JUMPI v1353(0x1358), v1352

    Begin block 0x1357
    prev=[0x133d], succ=[]
    =================================
    0x1357: THROW 

    Begin block 0x1358
    prev=[0x133d], succ=[0x135f, 0x1555]
    =================================
    0x1359: v1359 = EQ v134d, v1332(0x7)
    0x135a: v135a = ISZERO v1359
    0x135b: v135b(0x1555) = CONST 
    0x135e: JUMPI v135b(0x1555), v135a

    Begin block 0x135f
    prev=[0x1358], succ=[0x1534, 0x1538]
    =================================
    0x135f: v135f(0x2) = CONST 
    0x1361: v1361(0x0) = CONST 
    0x1363: v1363 = CALLER 
    0x1364: v1364(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1379: v1379 = AND v1364(0xffffffffffffffffffffffffffffffffffffffff), v1363
    0x137a: v137a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x138f: v138f = AND v137a(0xffffffffffffffffffffffffffffffffffffffff), v1379
    0x1391: MSTORE v1361(0x0), v138f
    0x1392: v1392(0x20) = CONST 
    0x1394: v1394(0x20) = ADD v1392(0x20), v1361(0x0)
    0x1397: MSTORE v1394(0x20), v135f(0x2)
    0x1398: v1398(0x20) = CONST 
    0x139a: v139a(0x40) = ADD v1398(0x20), v1394(0x20)
    0x139b: v139b(0x0) = CONST 
    0x139d: v139d = SHA3 v139b(0x0), v139a(0x40)
    0x139e: v139e = SLOAD v139d
    0x139f: v139f(0x1) = CONST 
    0x13a1: v13a1(0x0) = CONST 
    0x13a3: v13a3 = CALLER 
    0x13a4: v13a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b9: v13b9 = AND v13a4(0xffffffffffffffffffffffffffffffffffffffff), v13a3
    0x13ba: v13ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13cf: v13cf = AND v13ba(0xffffffffffffffffffffffffffffffffffffffff), v13b9
    0x13d1: MSTORE v13a1(0x0), v13cf
    0x13d2: v13d2(0x20) = CONST 
    0x13d4: v13d4(0x20) = ADD v13d2(0x20), v13a1(0x0)
    0x13d7: MSTORE v13d4(0x20), v139f(0x1)
    0x13d8: v13d8(0x20) = CONST 
    0x13da: v13da(0x40) = ADD v13d8(0x20), v13d4(0x20)
    0x13db: v13db(0x0) = CONST 
    0x13dd: v13dd = SHA3 v13db(0x0), v13da(0x40)
    0x13de: v13de = SLOAD v13dd
    0x13df: v13df = ADD v13de, v139e
    0x13e2: v13e2(0x0) = CONST 
    0x13e4: v13e4(0x1) = CONST 
    0x13e6: v13e6(0x0) = CONST 
    0x13e8: v13e8 = CALLER 
    0x13e9: v13e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fe: v13fe = AND v13e9(0xffffffffffffffffffffffffffffffffffffffff), v13e8
    0x13ff: v13ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1414: v1414 = AND v13ff(0xffffffffffffffffffffffffffffffffffffffff), v13fe
    0x1416: MSTORE v13e6(0x0), v1414
    0x1417: v1417(0x20) = CONST 
    0x1419: v1419(0x20) = ADD v1417(0x20), v13e6(0x0)
    0x141c: MSTORE v1419(0x20), v13e4(0x1)
    0x141d: v141d(0x20) = CONST 
    0x141f: v141f(0x40) = ADD v141d(0x20), v1419(0x20)
    0x1420: v1420(0x0) = CONST 
    0x1422: v1422 = SHA3 v1420(0x0), v141f(0x40)
    0x1425: SSTORE v1422, v13e2(0x0)
    0x1427: v1427(0x0) = CONST 
    0x1429: v1429(0x2) = CONST 
    0x142b: v142b(0x0) = CONST 
    0x142d: v142d = CALLER 
    0x142e: v142e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1443: v1443 = AND v142e(0xffffffffffffffffffffffffffffffffffffffff), v142d
    0x1444: v1444(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1459: v1459 = AND v1444(0xffffffffffffffffffffffffffffffffffffffff), v1443
    0x145b: MSTORE v142b(0x0), v1459
    0x145c: v145c(0x20) = CONST 
    0x145e: v145e(0x20) = ADD v145c(0x20), v142b(0x0)
    0x1461: MSTORE v145e(0x20), v1429(0x2)
    0x1462: v1462(0x20) = CONST 
    0x1464: v1464(0x40) = ADD v1462(0x20), v145e(0x20)
    0x1465: v1465(0x0) = CONST 
    0x1467: v1467 = SHA3 v1465(0x0), v1464(0x40)
    0x146a: SSTORE v1467, v1427(0x0)
    0x146c: v146c(0x3) = CONST 
    0x146e: v146e(0x0) = CONST 
    0x1471: v1471 = SLOAD v146c(0x3)
    0x1473: v1473(0x100) = CONST 
    0x1476: v1476(0x1) = EXP v1473(0x100), v146e(0x0)
    0x1478: v1478 = DIV v1471, v1476(0x1)
    0x1479: v1479(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148e: v148e = AND v1479(0xffffffffffffffffffffffffffffffffffffffff), v1478
    0x148f: v148f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a4: v14a4 = AND v148f(0xffffffffffffffffffffffffffffffffffffffff), v148e
    0x14a5: v14a5(0x40c10f19) = CONST 
    0x14aa: v14aa = CALLER 
    0x14ac: v14ac(0x0) = CONST 
    0x14ae: v14ae(0x40) = CONST 
    0x14b0: v14b0 = MLOAD v14ae(0x40)
    0x14b1: v14b1(0x20) = CONST 
    0x14b3: v14b3 = ADD v14b1(0x20), v14b0
    0x14b4: MSTORE v14b3, v14ac(0x0)
    0x14b5: v14b5(0x40) = CONST 
    0x14b7: v14b7 = MLOAD v14b5(0x40)
    0x14b9: v14b9(0xffffffff) = CONST 
    0x14be: v14be(0x40c10f19) = AND v14b9(0xffffffff), v14a5(0x40c10f19)
    0x14bf: v14bf(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x14dd: v14dd(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v14bf(0x100000000000000000000000000000000000000000000000000000000), v14be(0x40c10f19)
    0x14df: MSTORE v14b7, v14dd(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x14e0: v14e0(0x4) = CONST 
    0x14e2: v14e2 = ADD v14e0(0x4), v14b7
    0x14e5: v14e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fa: v14fa = AND v14e5(0xffffffffffffffffffffffffffffffffffffffff), v14aa
    0x14fb: v14fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1510: v1510 = AND v14fb(0xffffffffffffffffffffffffffffffffffffffff), v14fa
    0x1512: MSTORE v14e2, v1510
    0x1513: v1513(0x20) = CONST 
    0x1515: v1515 = ADD v1513(0x20), v14e2
    0x1518: MSTORE v1515, v13df
    0x1519: v1519(0x20) = CONST 
    0x151b: v151b = ADD v1519(0x20), v1515
    0x1520: v1520(0x20) = CONST 
    0x1522: v1522(0x40) = CONST 
    0x1524: v1524 = MLOAD v1522(0x40)
    0x1527: v1527 = SUB v151b, v1524
    0x1529: v1529(0x0) = CONST 
    0x152d: v152d = EXTCODESIZE v14a4
    0x152e: v152e = ISZERO v152d
    0x152f: v152f = ISZERO v152e
    0x1530: v1530(0x1538) = CONST 
    0x1533: JUMPI v1530(0x1538), v152f

    Begin block 0x1534
    prev=[0x135f], succ=[]
    =================================
    0x1534: v1534(0x0) = CONST 
    0x1537: REVERT v1534(0x0), v1534(0x0)

    Begin block 0x1538
    prev=[0x135f], succ=[0x1545, 0x1549]
    =================================
    0x1539: v1539(0x2c6) = CONST 
    0x153c: v153c = GAS 
    0x153d: v153d = SUB v153c, v1539(0x2c6)
    0x153e: v153e = CALL v153d, v14a4, v1529(0x0), v1524, v1527, v1524, v1520(0x20)
    0x153f: v153f = ISZERO v153e
    0x1540: v1540 = ISZERO v153f
    0x1541: v1541(0x1549) = CONST 
    0x1544: JUMPI v1541(0x1549), v1540

    Begin block 0x1545
    prev=[0x1538], succ=[]
    =================================
    0x1545: v1545(0x0) = CONST 
    0x1548: REVERT v1545(0x0), v1545(0x0)

    Begin block 0x1549
    prev=[0x1538], succ=[0x1555]
    =================================
    0x154d: v154d(0x40) = CONST 
    0x154f: v154f = MLOAD v154d(0x40)
    0x1551: v1551 = MLOAD v154f
    0x93d0: v93d0(0x1555) = CONST 
    0x93f0: JUMP v93d0(0x1555)

    Begin block 0x1555
    prev=[0x1358, 0x1549], succ=[0x1556]
    =================================
    0x9dd0: v9dd0(0x1556) = CONST 
    0x9df0: JUMP v9dd0(0x1556)

}

function collectedCent()() public {
    Begin block 0x40f
    prev=[], succ=[0x416, 0x41a]
    =================================
    0x410: v410 = CALLVALUE 
    0x411: v411 = ISZERO v410
    0x412: v412(0x41a) = CONST 
    0x415: JUMPI v412(0x41a), v411

    Begin block 0x416
    prev=[0x40f], succ=[]
    =================================
    0x416: v416(0x0) = CONST 
    0x419: REVERT v416(0x0), v416(0x0)

    Begin block 0x41a
    prev=[0x40f], succ=[0x1573]
    =================================
    0x41b: v41b(0x422) = CONST 
    0x41e: v41e(0x1573) = CONST 
    0x421: JUMP v41e(0x1573)

    Begin block 0x1573
    prev=[0x41a], succ=[0x422]
    =================================
    0x1574: v1574(0x7) = CONST 
    0x1576: v1576 = SLOAD v1574(0x7)
    0x1578: JUMP v41b(0x422)

    Begin block 0x422
    prev=[0x1573], succ=[]
    =================================
    0x423: v423(0x40) = CONST 
    0x425: v425 = MLOAD v423(0x40)
    0x429: MSTORE v425, v1576
    0x42a: v42a(0x20) = CONST 
    0x42c: v42c = ADD v42a(0x20), v425
    0x430: v430(0x40) = CONST 
    0x432: v432 = MLOAD v430(0x40)
    0x435: v435 = SUB v42c, v432
    0x437: RETURN v432, v435

}

function usdSale(address,uint256)() public {
    Begin block 0x438
    prev=[], succ=[0x43f, 0x443]
    =================================
    0x439: v439 = CALLVALUE 
    0x43a: v43a = ISZERO v439
    0x43b: v43b(0x443) = CONST 
    0x43e: JUMPI v43b(0x443), v43a

    Begin block 0x43f
    prev=[0x438], succ=[]
    =================================
    0x43f: v43f(0x0) = CONST 
    0x442: REVERT v43f(0x0), v43f(0x0)

    Begin block 0x443
    prev=[0x438], succ=[0x1579]
    =================================
    0x444: v444(0x478) = CONST 
    0x447: v447(0x4) = CONST 
    0x44b: v44b = CALLDATALOAD v447(0x4)
    0x44c: v44c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x461: v461 = AND v44c(0xffffffffffffffffffffffffffffffffffffffff), v44b
    0x463: v463(0x20) = CONST 
    0x465: v465(0x24) = ADD v463(0x20), v447(0x4)
    0x46a: v46a = CALLDATALOAD v465(0x24)
    0x46c: v46c(0x20) = CONST 
    0x46e: v46e(0x44) = ADD v46c(0x20), v465(0x24)
    0x474: v474(0x1579) = CONST 
    0x477: JUMP v474(0x1579)

    Begin block 0x1579
    prev=[0x443], succ=[0x15d3, 0x15d7]
    =================================
    0x157a: v157a(0x0) = CONST 
    0x157d: v157d(0x0) = CONST 
    0x1581: v1581 = SLOAD v157d(0x0)
    0x1583: v1583(0x100) = CONST 
    0x1586: v1586(0x1) = EXP v1583(0x100), v157d(0x0)
    0x1588: v1588 = DIV v1581, v1586(0x1)
    0x1589: v1589(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159e: v159e = AND v1589(0xffffffffffffffffffffffffffffffffffffffff), v1588
    0x159f: v159f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b4: v15b4 = AND v159f(0xffffffffffffffffffffffffffffffffffffffff), v159e
    0x15b5: v15b5 = CALLER 
    0x15b6: v15b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15cb: v15cb = AND v15b6(0xffffffffffffffffffffffffffffffffffffffff), v15b5
    0x15cc: v15cc = EQ v15cb, v15b4
    0x15cd: v15cd = ISZERO v15cc
    0x15ce: v15ce = ISZERO v15cd
    0x15cf: v15cf(0x15d7) = CONST 
    0x15d2: JUMPI v15cf(0x15d7), v15ce

    Begin block 0x15d3
    prev=[0x1579], succ=[]
    =================================
    0x15d3: v15d3(0x0) = CONST 
    0x15d6: REVERT v15d3(0x0), v15d3(0x0)

    Begin block 0x15d7
    prev=[0x1579], succ=[0x15f7]
    =================================
    0x15d8: v15d8(0x64) = CONST 
    0x15db: v15db = MUL v46a, v15d8(0x64)
    0x15de: v15de(0x15f7) = CONST 
    0x15e2: v15e2(0x71afd498d0000) = CONST 
    0x15ea: v15ea(0x1bd2) = CONST 
    0x15f0: v15f0(0xffffffff) = CONST 
    0x15f5: v15f5(0x1bd2) = AND v15f0(0xffffffff), v15ea(0x1bd2)
    0x15f6: v15f6_0 = CALLPRIVATE v15f5(0x1bd2), v15db, v15e2(0x71afd498d0000), v15de(0x15f7)

    Begin block 0x15f7
    prev=[0x15d7], succ=[0x16d2, 0x16d6]
    =================================
    0x15fb: v15fb(0x7) = CONST 
    0x15fd: v15fd(0x0) = CONST 
    0x1601: v1601 = SLOAD v15fb(0x7)
    0x1602: v1602 = ADD v1601, v15db
    0x1608: SSTORE v15fb(0x7), v1602
    0x160a: v160a(0x3) = CONST 
    0x160c: v160c(0x0) = CONST 
    0x160f: v160f = SLOAD v160a(0x3)
    0x1611: v1611(0x100) = CONST 
    0x1614: v1614(0x1) = EXP v1611(0x100), v160c(0x0)
    0x1616: v1616 = DIV v160f, v1614(0x1)
    0x1617: v1617(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162c: v162c = AND v1617(0xffffffffffffffffffffffffffffffffffffffff), v1616
    0x162d: v162d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1642: v1642 = AND v162d(0xffffffffffffffffffffffffffffffffffffffff), v162c
    0x1643: v1643(0x40c10f19) = CONST 
    0x164a: v164a(0x0) = CONST 
    0x164c: v164c(0x40) = CONST 
    0x164e: v164e = MLOAD v164c(0x40)
    0x164f: v164f(0x20) = CONST 
    0x1651: v1651 = ADD v164f(0x20), v164e
    0x1652: MSTORE v1651, v164a(0x0)
    0x1653: v1653(0x40) = CONST 
    0x1655: v1655 = MLOAD v1653(0x40)
    0x1657: v1657(0xffffffff) = CONST 
    0x165c: v165c(0x40c10f19) = AND v1657(0xffffffff), v1643(0x40c10f19)
    0x165d: v165d(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x167b: v167b(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v165d(0x100000000000000000000000000000000000000000000000000000000), v165c(0x40c10f19)
    0x167d: MSTORE v1655, v167b(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x167e: v167e(0x4) = CONST 
    0x1680: v1680 = ADD v167e(0x4), v1655
    0x1683: v1683(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1698: v1698 = AND v1683(0xffffffffffffffffffffffffffffffffffffffff), v461
    0x1699: v1699(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ae: v16ae = AND v1699(0xffffffffffffffffffffffffffffffffffffffff), v1698
    0x16b0: MSTORE v1680, v16ae
    0x16b1: v16b1(0x20) = CONST 
    0x16b3: v16b3 = ADD v16b1(0x20), v1680
    0x16b6: MSTORE v16b3, v15f6_0
    0x16b7: v16b7(0x20) = CONST 
    0x16b9: v16b9 = ADD v16b7(0x20), v16b3
    0x16be: v16be(0x20) = CONST 
    0x16c0: v16c0(0x40) = CONST 
    0x16c2: v16c2 = MLOAD v16c0(0x40)
    0x16c5: v16c5 = SUB v16b9, v16c2
    0x16c7: v16c7(0x0) = CONST 
    0x16cb: v16cb = EXTCODESIZE v1642
    0x16cc: v16cc = ISZERO v16cb
    0x16cd: v16cd = ISZERO v16cc
    0x16ce: v16ce(0x16d6) = CONST 
    0x16d1: JUMPI v16ce(0x16d6), v16cd

    Begin block 0x16d2
    prev=[0x15f7], succ=[]
    =================================
    0x16d2: v16d2(0x0) = CONST 
    0x16d5: REVERT v16d2(0x0), v16d2(0x0)

    Begin block 0x16d6
    prev=[0x15f7], succ=[0x16e3, 0x16e7]
    =================================
    0x16d7: v16d7(0x2c6) = CONST 
    0x16da: v16da = GAS 
    0x16db: v16db = SUB v16da, v16d7(0x2c6)
    0x16dc: v16dc = CALL v16db, v1642, v16c7(0x0), v16c2, v16c5, v16c2, v16be(0x20)
    0x16dd: v16dd = ISZERO v16dc
    0x16de: v16de = ISZERO v16dd
    0x16df: v16df(0x16e7) = CONST 
    0x16e2: JUMPI v16df(0x16e7), v16de

    Begin block 0x16e3
    prev=[0x16d6], succ=[]
    =================================
    0x16e3: v16e3(0x0) = CONST 
    0x16e6: REVERT v16e3(0x0), v16e3(0x0)

    Begin block 0x16e7
    prev=[0x16d6], succ=[0x16fe, 0x16ff]
    =================================
    0x16eb: v16eb(0x40) = CONST 
    0x16ed: v16ed = MLOAD v16eb(0x40)
    0x16ef: v16ef = MLOAD v16ed
    0x16f3: v16f3(0x4) = CONST 
    0x16f5: v16f5(0x7) = CONST 
    0x16f8: v16f8(0x0) = GT v16f3(0x4), v16f5(0x7)
    0x16f9: v16f9(0x1) = ISZERO v16f8(0x0)
    0x16fa: v16fa(0x16ff) = CONST 
    0x16fd: JUMPI v16fa(0x16ff), v16f9(0x1)

    Begin block 0x16fe
    prev=[0x16e7], succ=[]
    =================================
    0x16fe: THROW 

    Begin block 0x16ff
    prev=[0x16e7], succ=[0x1719, 0x171a]
    =================================
    0x1700: v1700(0x0) = CONST 
    0x1702: v1702(0x15) = CONST 
    0x1705: v1705 = SLOAD v1700(0x0)
    0x1707: v1707(0x100) = CONST 
    0x170a: v170a(0x1000000000000000000000000000000000000000000) = EXP v1707(0x100), v1702(0x15)
    0x170c: v170c = DIV v1705, v170a(0x1000000000000000000000000000000000000000000)
    0x170d: v170d(0xff) = CONST 
    0x170f: v170f = AND v170d(0xff), v170c
    0x1710: v1710(0x7) = CONST 
    0x1713: v1713 = GT v170f, v1710(0x7)
    0x1714: v1714 = ISZERO v1713
    0x1715: v1715(0x171a) = CONST 
    0x1718: JUMPI v1715(0x171a), v1714

    Begin block 0x1719
    prev=[0x16ff], succ=[]
    =================================
    0x1719: THROW 

    Begin block 0x171a
    prev=[0x16ff], succ=[0x1721, 0x174b]
    =================================
    0x171b: v171b = EQ v170f, v16f3(0x4)
    0x171d: v171d(0x174b) = CONST 
    0x1720: JUMPI v171d(0x174b), v171b

    Begin block 0x1721
    prev=[0x171a], succ=[0x172d, 0x172e]
    =================================
    0x1722: v1722(0x3) = CONST 
    0x1724: v1724(0x7) = CONST 
    0x1727: v1727(0x0) = GT v1722(0x3), v1724(0x7)
    0x1728: v1728(0x1) = ISZERO v1727(0x0)
    0x1729: v1729(0x172e) = CONST 
    0x172c: JUMPI v1729(0x172e), v1728(0x1)

    Begin block 0x172d
    prev=[0x1721], succ=[]
    =================================
    0x172d: THROW 

    Begin block 0x172e
    prev=[0x1721], succ=[0x1748, 0x1749]
    =================================
    0x172f: v172f(0x0) = CONST 
    0x1731: v1731(0x15) = CONST 
    0x1734: v1734 = SLOAD v172f(0x0)
    0x1736: v1736(0x100) = CONST 
    0x1739: v1739(0x1000000000000000000000000000000000000000000) = EXP v1736(0x100), v1731(0x15)
    0x173b: v173b = DIV v1734, v1739(0x1000000000000000000000000000000000000000000)
    0x173c: v173c(0xff) = CONST 
    0x173e: v173e = AND v173c(0xff), v173b
    0x173f: v173f(0x7) = CONST 
    0x1742: v1742 = GT v173e, v173f(0x7)
    0x1743: v1743 = ISZERO v1742
    0x1744: v1744(0x1749) = CONST 
    0x1747: JUMPI v1744(0x1749), v1743

    Begin block 0x1748
    prev=[0x172e], succ=[]
    =================================
    0x1748: THROW 

    Begin block 0x1749
    prev=[0x172e], succ=[0x174b]
    =================================
    0x174a: v174a = EQ v173e, v1722(0x3)
    0xa7d0: va7d0(0x174b) = CONST 
    0xa7f0: JUMP va7d0(0x174b)

    Begin block 0x174b
    prev=[0x171a, 0x1749], succ=[0x1751, 0x17a2]
    =================================
    0x174b_0x0: v174b_0 = PHI v171b, v174a
    0x174c: v174c = ISZERO v174b_0
    0x174d: v174d(0x17a2) = CONST 
    0x1750: JUMPI v174d(0x17a2), v174c

    Begin block 0x1751
    prev=[0x174b], succ=[0x17f0]
    =================================
    0x1752: v1752(0x2) = CONST 
    0x1754: v1754(0x0) = CONST 
    0x1757: v1757(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176c: v176c = AND v1757(0xffffffffffffffffffffffffffffffffffffffff), v461
    0x176d: v176d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1782: v1782 = AND v176d(0xffffffffffffffffffffffffffffffffffffffff), v176c
    0x1784: MSTORE v1754(0x0), v1782
    0x1785: v1785(0x20) = CONST 
    0x1787: v1787(0x20) = ADD v1785(0x20), v1754(0x0)
    0x178a: MSTORE v1787(0x20), v1752(0x2)
    0x178b: v178b(0x20) = CONST 
    0x178d: v178d(0x40) = ADD v178b(0x20), v1787(0x20)
    0x178e: v178e(0x0) = CONST 
    0x1790: v1790 = SHA3 v178e(0x0), v178d(0x40)
    0x1791: v1791(0x0) = CONST 
    0x1795: v1795 = SLOAD v1790
    0x1796: v1796 = ADD v1795, v15f6_0
    0x179c: SSTORE v1790, v1796
    0x179e: v179e(0x17f0) = CONST 
    0x17a1: JUMP v179e(0x17f0)

    Begin block 0x17f0
    prev=[0x1751, 0x17a2], succ=[0x478]
    =================================
    0x17f2: v17f2(0x9) = CONST 
    0x17f4: v17f4(0x0) = CONST 
    0x17f8: v17f8 = SLOAD v17f2(0x9)
    0x17f9: v17f9 = ADD v17f8, v15f6_0
    0x17ff: SSTORE v17f2(0x9), v17f9
    0x1805: JUMP v444(0x478)

    Begin block 0x478
    prev=[0x17f0], succ=[]
    =================================
    0x479: STOP 

    Begin block 0x17a2
    prev=[0x174b], succ=[0x17f0]
    =================================
    0x17a4: v17a4(0x1) = CONST 
    0x17a6: v17a6(0x0) = CONST 
    0x17a9: v17a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17be: v17be = AND v17a9(0xffffffffffffffffffffffffffffffffffffffff), v461
    0x17bf: v17bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d4: v17d4 = AND v17bf(0xffffffffffffffffffffffffffffffffffffffff), v17be
    0x17d6: MSTORE v17a6(0x0), v17d4
    0x17d7: v17d7(0x20) = CONST 
    0x17d9: v17d9(0x20) = ADD v17d7(0x20), v17a6(0x0)
    0x17dc: MSTORE v17d9(0x20), v17a4(0x1)
    0x17dd: v17dd(0x20) = CONST 
    0x17df: v17df(0x40) = ADD v17dd(0x20), v17d9(0x20)
    0x17e0: v17e0(0x0) = CONST 
    0x17e2: v17e2 = SHA3 v17e0(0x0), v17df(0x40)
    0x17e3: v17e3(0x0) = CONST 
    0x17e7: v17e7 = SLOAD v17e2
    0x17e8: v17e8 = ADD v17e7, v15f6_0
    0x17ee: SSTORE v17e2, v17e8
    0xb1d0: vb1d0(0x17f0) = CONST 
    0xb1f0: JUMP vb1d0(0x17f0)

}

function startPreICO()() public {
    Begin block 0x47a
    prev=[], succ=[0x481, 0x485]
    =================================
    0x47b: v47b = CALLVALUE 
    0x47c: v47c = ISZERO v47b
    0x47d: v47d(0x485) = CONST 
    0x480: JUMPI v47d(0x485), v47c

    Begin block 0x481
    prev=[0x47a], succ=[]
    =================================
    0x481: v481(0x0) = CONST 
    0x484: REVERT v481(0x0), v481(0x0)

    Begin block 0x485
    prev=[0x47a], succ=[0x1806]
    =================================
    0x486: v486(0x48d) = CONST 
    0x489: v489(0x1806) = CONST 
    0x48c: JUMP v489(0x1806)

    Begin block 0x1806
    prev=[0x485], succ=[0x48d]
    =================================
    0x1807: v1807(0x5) = CONST 
    0x1809: v1809 = SLOAD v1807(0x5)
    0x180b: JUMP v486(0x48d)

    Begin block 0x48d
    prev=[0x1806], succ=[]
    =================================
    0x48e: v48e(0x40) = CONST 
    0x490: v490 = MLOAD v48e(0x40)
    0x494: MSTORE v490, v1809
    0x495: v495(0x20) = CONST 
    0x497: v497 = ADD v495(0x20), v490
    0x49b: v49b(0x40) = CONST 
    0x49d: v49d = MLOAD v49b(0x40)
    0x4a0: v4a0 = SUB v497, v49d
    0x4a2: RETURN v49d, v4a0

}

function state()() public {
    Begin block 0x4a3
    prev=[], succ=[0x4aa, 0x4ae]
    =================================
    0x4a4: v4a4 = CALLVALUE 
    0x4a5: v4a5 = ISZERO v4a4
    0x4a6: v4a6(0x4ae) = CONST 
    0x4a9: JUMPI v4a6(0x4ae), v4a5

    Begin block 0x4aa
    prev=[0x4a3], succ=[]
    =================================
    0x4aa: v4aa(0x0) = CONST 
    0x4ad: REVERT v4aa(0x0), v4aa(0x0)

    Begin block 0x4ae
    prev=[0x4a3], succ=[0x180c]
    =================================
    0x4af: v4af(0x4b6) = CONST 
    0x4b2: v4b2(0x180c) = CONST 
    0x4b5: JUMP v4b2(0x180c)

    Begin block 0x180c
    prev=[0x4ae], succ=[0x4b6]
    =================================
    0x180d: v180d(0x0) = CONST 
    0x180f: v180f(0x15) = CONST 
    0x1812: v1812 = SLOAD v180d(0x0)
    0x1814: v1814(0x100) = CONST 
    0x1817: v1817(0x1000000000000000000000000000000000000000000) = EXP v1814(0x100), v180f(0x15)
    0x1819: v1819 = DIV v1812, v1817(0x1000000000000000000000000000000000000000000)
    0x181a: v181a(0xff) = CONST 
    0x181c: v181c = AND v181a(0xff), v1819
    0x181e: JUMP v4af(0x4b6)

    Begin block 0x4b6
    prev=[0x180c], succ=[0x4c5, 0x4c6]
    =================================
    0x4b7: v4b7(0x40) = CONST 
    0x4b9: v4b9 = MLOAD v4b7(0x40)
    0x4bc: v4bc(0x7) = CONST 
    0x4bf: v4bf = GT v181c, v4bc(0x7)
    0x4c0: v4c0 = ISZERO v4bf
    0x4c1: v4c1(0x4c6) = CONST 
    0x4c4: JUMPI v4c1(0x4c6), v4c0

    Begin block 0x4c5
    prev=[0x4b6], succ=[]
    =================================
    0x4c5: THROW 

    Begin block 0x4c6
    prev=[0x4b6], succ=[]
    =================================
    0x4c7: v4c7(0xff) = CONST 
    0x4c9: v4c9 = AND v4c7(0xff), v181c
    0x4cb: MSTORE v4b9, v4c9
    0x4cc: v4cc(0x20) = CONST 
    0x4ce: v4ce = ADD v4cc(0x20), v4b9
    0x4d2: v4d2(0x40) = CONST 
    0x4d4: v4d4 = MLOAD v4d2(0x40)
    0x4d7: v4d7 = SUB v4ce, v4d4
    0x4d9: RETURN v4d4, v4d7

}

function finishICO()() public {
    Begin block 0x4da
    prev=[], succ=[0x4e1, 0x4e5]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dc: v4dc = ISZERO v4db
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x4da], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x4da], succ=[0x4ed]
    =================================
    0x4e6: v4e6(0x4ed) = CONST 
    0x4e9: v4e9(0x181f) = CONST 
    0x4ec: CALLPRIVATE v4e9(0x181f), v4e6(0x4ed)

    Begin block 0x4ed
    prev=[0x4e5], succ=[]
    =================================
    0x4ee: STOP 

}

function startPreIco(uint256,uint256)() public {
    Begin block 0x4ef
    prev=[], succ=[0x4f6, 0x4fa]
    =================================
    0x4f0: v4f0 = CALLVALUE 
    0x4f1: v4f1 = ISZERO v4f0
    0x4f2: v4f2(0x4fa) = CONST 
    0x4f5: JUMPI v4f2(0x4fa), v4f1

    Begin block 0x4f6
    prev=[0x4ef], succ=[]
    =================================
    0x4f6: v4f6(0x0) = CONST 
    0x4f9: REVERT v4f6(0x0), v4f6(0x0)

    Begin block 0x4fa
    prev=[0x4ef], succ=[0x519]
    =================================
    0x4fb: v4fb(0x519) = CONST 
    0x4fe: v4fe(0x4) = CONST 
    0x502: v502 = CALLDATALOAD v4fe(0x4)
    0x504: v504(0x20) = CONST 
    0x506: v506(0x24) = ADD v504(0x20), v4fe(0x4)
    0x50b: v50b = CALLDATALOAD v506(0x24)
    0x50d: v50d(0x20) = CONST 
    0x50f: v50f(0x44) = ADD v50d(0x20), v506(0x24)
    0x515: v515(0x1935) = CONST 
    0x518: CALLPRIVATE v515(0x1935), v50b, v502, v4fb(0x519)

    Begin block 0x519
    prev=[0x4fa], succ=[]
    =================================
    0x51a: STOP 

}

function mintTokens()() public {
    Begin block 0x51b
    prev=[], succ=[0x523]
    =================================
    0x51c: v51c(0x523) = CONST 
    0x51f: v51f(0x5dc) = CONST 
    0x522: CALLPRIVATE v51f(0x5dc), v51c(0x523)

    Begin block 0x523
    prev=[0x51b], succ=[]
    =================================
    0x524: STOP 

}

function period()() public {
    Begin block 0x525
    prev=[], succ=[0x52c, 0x530]
    =================================
    0x526: v526 = CALLVALUE 
    0x527: v527 = ISZERO v526
    0x528: v528(0x530) = CONST 
    0x52b: JUMPI v528(0x530), v527

    Begin block 0x52c
    prev=[0x525], succ=[]
    =================================
    0x52c: v52c(0x0) = CONST 
    0x52f: REVERT v52c(0x0), v52c(0x0)

    Begin block 0x530
    prev=[0x525], succ=[0x1a2a]
    =================================
    0x531: v531(0x538) = CONST 
    0x534: v534(0x1a2a) = CONST 
    0x537: JUMP v534(0x1a2a)

    Begin block 0x1a2a
    prev=[0x530], succ=[0x538]
    =================================
    0x1a2b: v1a2b(0x6) = CONST 
    0x1a2d: v1a2d = SLOAD v1a2b(0x6)
    0x1a2f: JUMP v531(0x538)

    Begin block 0x538
    prev=[0x1a2a], succ=[]
    =================================
    0x539: v539(0x40) = CONST 
    0x53b: v53b = MLOAD v539(0x40)
    0x53f: MSTORE v53b, v1a2d
    0x540: v540(0x20) = CONST 
    0x542: v542 = ADD v540(0x20), v53b
    0x546: v546(0x40) = CONST 
    0x548: v548 = MLOAD v546(0x40)
    0x54b: v54b = SUB v542, v548
    0x54d: RETURN v548, v54b

}

function transferOwnership(address)() public {
    Begin block 0x54e
    prev=[], succ=[0x555, 0x559]
    =================================
    0x54f: v54f = CALLVALUE 
    0x550: v550 = ISZERO v54f
    0x551: v551(0x559) = CONST 
    0x554: JUMPI v551(0x559), v550

    Begin block 0x555
    prev=[0x54e], succ=[]
    =================================
    0x555: v555(0x0) = CONST 
    0x558: REVERT v555(0x0), v555(0x0)

    Begin block 0x559
    prev=[0x54e], succ=[0x1a30]
    =================================
    0x55a: v55a(0x585) = CONST 
    0x55d: v55d(0x4) = CONST 
    0x561: v561 = CALLDATALOAD v55d(0x4)
    0x562: v562(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x577: v577 = AND v562(0xffffffffffffffffffffffffffffffffffffffff), v561
    0x579: v579(0x20) = CONST 
    0x57b: v57b(0x24) = ADD v579(0x20), v55d(0x4)
    0x581: v581(0x1a30) = CONST 
    0x584: JUMP v581(0x1a30)

    Begin block 0x1a30
    prev=[0x559], succ=[0x1a87, 0x1a8b]
    =================================
    0x1a31: v1a31(0x0) = CONST 
    0x1a35: v1a35 = SLOAD v1a31(0x0)
    0x1a37: v1a37(0x100) = CONST 
    0x1a3a: v1a3a(0x1) = EXP v1a37(0x100), v1a31(0x0)
    0x1a3c: v1a3c = DIV v1a35, v1a3a(0x1)
    0x1a3d: v1a3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a52: v1a52 = AND v1a3d(0xffffffffffffffffffffffffffffffffffffffff), v1a3c
    0x1a53: v1a53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a68: v1a68 = AND v1a53(0xffffffffffffffffffffffffffffffffffffffff), v1a52
    0x1a69: v1a69 = CALLER 
    0x1a6a: v1a6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a7f: v1a7f = AND v1a6a(0xffffffffffffffffffffffffffffffffffffffff), v1a69
    0x1a80: v1a80 = EQ v1a7f, v1a68
    0x1a81: v1a81 = ISZERO v1a80
    0x1a82: v1a82 = ISZERO v1a81
    0x1a83: v1a83(0x1a8b) = CONST 
    0x1a86: JUMPI v1a83(0x1a8b), v1a82

    Begin block 0x1a87
    prev=[0x1a30], succ=[]
    =================================
    0x1a87: v1a87(0x0) = CONST 
    0x1a8a: REVERT v1a87(0x0), v1a87(0x0)

    Begin block 0x1a8b
    prev=[0x1a30], succ=[0x1ac3, 0x1ac7]
    =================================
    0x1a8c: v1a8c(0x0) = CONST 
    0x1a8e: v1a8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa3: v1aa3(0x0) = AND v1a8e(0xffffffffffffffffffffffffffffffffffffffff), v1a8c(0x0)
    0x1aa5: v1aa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aba: v1aba = AND v1aa5(0xffffffffffffffffffffffffffffffffffffffff), v577
    0x1abb: v1abb = EQ v1aba, v1aa3(0x0)
    0x1abc: v1abc = ISZERO v1abb
    0x1abd: v1abd = ISZERO v1abc
    0x1abe: v1abe = ISZERO v1abd
    0x1abf: v1abf(0x1ac7) = CONST 
    0x1ac2: JUMPI v1abf(0x1ac7), v1abe

    Begin block 0x1ac3
    prev=[0x1a8b], succ=[]
    =================================
    0x1ac3: v1ac3(0x0) = CONST 
    0x1ac6: REVERT v1ac3(0x0), v1ac3(0x0)

    Begin block 0x1ac7
    prev=[0x1a8b], succ=[0x585]
    =================================
    0x1ac9: v1ac9(0x0) = CONST 
    0x1acc: v1acc(0x100) = CONST 
    0x1acf: v1acf(0x1) = EXP v1acc(0x100), v1ac9(0x0)
    0x1ad1: v1ad1 = SLOAD v1ac9(0x0)
    0x1ad3: v1ad3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae8: v1ae8(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1ad3(0xffffffffffffffffffffffffffffffffffffffff), v1acf(0x1)
    0x1ae9: v1ae9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1ae8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1aea: v1aea = AND v1ae9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1ad1
    0x1aed: v1aed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b02: v1b02 = AND v1aed(0xffffffffffffffffffffffffffffffffffffffff), v577
    0x1b03: v1b03 = MUL v1b02, v1acf(0x1)
    0x1b04: v1b04 = OR v1b03, v1aea
    0x1b06: SSTORE v1ac9(0x0), v1b04
    0x1b09: JUMP v55a(0x585)

    Begin block 0x585
    prev=[0x1ac7], succ=[]
    =================================
    0x586: STOP 

}

function token()() public {
    Begin block 0x587
    prev=[], succ=[0x58e, 0x592]
    =================================
    0x588: v588 = CALLVALUE 
    0x589: v589 = ISZERO v588
    0x58a: v58a(0x592) = CONST 
    0x58d: JUMPI v58a(0x592), v589

    Begin block 0x58e
    prev=[0x587], succ=[]
    =================================
    0x58e: v58e(0x0) = CONST 
    0x591: REVERT v58e(0x0), v58e(0x0)

    Begin block 0x592
    prev=[0x587], succ=[0x1b0a]
    =================================
    0x593: v593(0x59a) = CONST 
    0x596: v596(0x1b0a) = CONST 
    0x599: JUMP v596(0x1b0a)

    Begin block 0x1b0a
    prev=[0x592], succ=[0x59a]
    =================================
    0x1b0b: v1b0b(0x3) = CONST 
    0x1b0d: v1b0d(0x0) = CONST 
    0x1b10: v1b10 = SLOAD v1b0b(0x3)
    0x1b12: v1b12(0x100) = CONST 
    0x1b15: v1b15(0x1) = EXP v1b12(0x100), v1b0d(0x0)
    0x1b17: v1b17 = DIV v1b10, v1b15(0x1)
    0x1b18: v1b18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2d: v1b2d = AND v1b18(0xffffffffffffffffffffffffffffffffffffffff), v1b17
    0x1b2f: JUMP v593(0x59a)

    Begin block 0x59a
    prev=[0x1b0a], succ=[]
    =================================
    0x59b: v59b(0x40) = CONST 
    0x59d: v59d = MLOAD v59b(0x40)
    0x5a0: v5a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5b5: v5b5 = AND v5a0(0xffffffffffffffffffffffffffffffffffffffff), v1b2d
    0x5b6: v5b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5cb: v5cb = AND v5b6(0xffffffffffffffffffffffffffffffffffffffff), v5b5
    0x5cd: MSTORE v59d, v5cb
    0x5ce: v5ce(0x20) = CONST 
    0x5d0: v5d0 = ADD v5ce(0x20), v59d
    0x5d4: v5d4(0x40) = CONST 
    0x5d6: v5d6 = MLOAD v5d4(0x40)
    0x5d9: v5d9 = SUB v5d0, v5d6
    0x5db: RETURN v5d6, v5d9

}

function 0x5dc(v5dcarg0) private {
    Begin block 0x5dc
    prev=[], succ=[0x5f1, 0x5f2]
    =================================
    0x5dd: v5dd(0x0) = CONST 
    0x5e0: v5e0(0x0) = CONST 
    0x5e3: v5e3(0x0) = CONST 
    0x5e6: v5e6(0x1) = CONST 
    0x5e8: v5e8(0x7) = CONST 
    0x5eb: v5eb(0x0) = GT v5e6(0x1), v5e8(0x7)
    0x5ec: v5ec(0x1) = ISZERO v5eb(0x0)
    0x5ed: v5ed(0x5f2) = CONST 
    0x5f0: JUMPI v5ed(0x5f2), v5ec(0x1)

    Begin block 0x5f1
    prev=[0x5dc], succ=[]
    =================================
    0x5f1: THROW 

    Begin block 0x5f2
    prev=[0x5dc], succ=[0x60c, 0x60d]
    =================================
    0x5f3: v5f3(0x0) = CONST 
    0x5f5: v5f5(0x15) = CONST 
    0x5f8: v5f8 = SLOAD v5f3(0x0)
    0x5fa: v5fa(0x100) = CONST 
    0x5fd: v5fd(0x1000000000000000000000000000000000000000000) = EXP v5fa(0x100), v5f5(0x15)
    0x5ff: v5ff = DIV v5f8, v5fd(0x1000000000000000000000000000000000000000000)
    0x600: v600(0xff) = CONST 
    0x602: v602 = AND v600(0xff), v5ff
    0x603: v603(0x7) = CONST 
    0x606: v606 = GT v602, v603(0x7)
    0x607: v607 = ISZERO v606
    0x608: v608(0x60d) = CONST 
    0x60b: JUMPI v608(0x60d), v607

    Begin block 0x60c
    prev=[0x5f2], succ=[]
    =================================
    0x60c: THROW 

    Begin block 0x60d
    prev=[0x5f2], succ=[0x614, 0x63e]
    =================================
    0x60e: v60e = EQ v602, v5e6(0x1)
    0x610: v610(0x63e) = CONST 
    0x613: JUMPI v610(0x63e), v60e

    Begin block 0x614
    prev=[0x60d], succ=[0x620, 0x621]
    =================================
    0x615: v615(0x4) = CONST 
    0x617: v617(0x7) = CONST 
    0x61a: v61a(0x0) = GT v615(0x4), v617(0x7)
    0x61b: v61b(0x1) = ISZERO v61a(0x0)
    0x61c: v61c(0x621) = CONST 
    0x61f: JUMPI v61c(0x621), v61b(0x1)

    Begin block 0x620
    prev=[0x614], succ=[]
    =================================
    0x620: THROW 

    Begin block 0x621
    prev=[0x614], succ=[0x63b, 0x63c]
    =================================
    0x622: v622(0x0) = CONST 
    0x624: v624(0x15) = CONST 
    0x627: v627 = SLOAD v622(0x0)
    0x629: v629(0x100) = CONST 
    0x62c: v62c(0x1000000000000000000000000000000000000000000) = EXP v629(0x100), v624(0x15)
    0x62e: v62e = DIV v627, v62c(0x1000000000000000000000000000000000000000000)
    0x62f: v62f(0xff) = CONST 
    0x631: v631 = AND v62f(0xff), v62e
    0x632: v632(0x7) = CONST 
    0x635: v635 = GT v631, v632(0x7)
    0x636: v636 = ISZERO v635
    0x637: v637(0x63c) = CONST 
    0x63a: JUMPI v637(0x63c), v636

    Begin block 0x63b
    prev=[0x621], succ=[]
    =================================
    0x63b: THROW 

    Begin block 0x63c
    prev=[0x621], succ=[0x63e]
    =================================
    0x63d: v63d = EQ v631, v615(0x4)
    0x39d0: v39d0(0x63e) = CONST 
    0x39f0: JUMP v39d0(0x63e)

    Begin block 0x63e
    prev=[0x60d, 0x63c], succ=[0x645, 0x65f]
    =================================
    0x63e_0x0: v63e_0 = PHI v60e, v63d
    0x640: v640 = ISZERO v63e_0
    0x641: v641(0x65f) = CONST 
    0x644: JUMPI v641(0x65f), v640

    Begin block 0x645
    prev=[0x63e], succ=[0x654, 0x65e]
    =================================
    0x646: v646(0x6) = CONST 
    0x648: v648 = SLOAD v646(0x6)
    0x649: v649(0x4) = CONST 
    0x64b: v64b = SLOAD v649(0x4)
    0x64c: v64c = ADD v64b, v648
    0x64d: v64d = TIMESTAMP 
    0x64e: v64e = LT v64d, v64c
    0x650: v650(0x65e) = CONST 
    0x653: JUMPI v650(0x65e), v64e

    Begin block 0x654
    prev=[0x645], succ=[0x65e]
    =================================
    0x655: v655(0x6) = CONST 
    0x657: v657 = SLOAD v655(0x6)
    0x658: v658(0x5) = CONST 
    0x65a: v65a = SLOAD v658(0x5)
    0x65b: v65b = ADD v65a, v657
    0x65c: v65c = TIMESTAMP 
    0x65d: v65d = LT v65c, v65b
    0x43d0: v43d0(0x65e) = CONST 
    0x43f0: JUMP v43d0(0x65e)

    Begin block 0x65e
    prev=[0x645, 0x654], succ=[0x65f]
    =================================
    0x4dd0: v4dd0(0x65f) = CONST 
    0x4df0: JUMP v4dd0(0x65f)

    Begin block 0x65f
    prev=[0x63e, 0x65e], succ=[0x666, 0x66a]
    =================================
    0x65f_0x0: v65f_0 = PHI v60e, v63d, v64e, v65d
    0x660: v660 = ISZERO v65f_0
    0x661: v661 = ISZERO v660
    0x662: v662(0x66a) = CONST 
    0x665: JUMPI v662(0x66a), v661

    Begin block 0x666
    prev=[0x65f], succ=[]
    =================================
    0x666: v666(0x0) = CONST 
    0x669: REVERT v666(0x0), v666(0x0)

    Begin block 0x66a
    prev=[0x65f], succ=[0x672]
    =================================
    0x66b: v66b(0x672) = CONST 
    0x66e: v66e(0x1b30) = CONST 
    0x671: v671_0 = CALLPRIVATE v66e(0x1b30), v66b(0x672)

    Begin block 0x672
    prev=[0x66a], succ=[0x67d, 0x681]
    =================================
    0x673: v673(0x9) = CONST 
    0x675: v675 = SLOAD v673(0x9)
    0x676: v676 = LT v675, v671_0
    0x677: v677 = ISZERO v676
    0x678: v678 = ISZERO v677
    0x679: v679(0x681) = CONST 
    0x67c: JUMPI v679(0x681), v678

    Begin block 0x67d
    prev=[0x672], succ=[]
    =================================
    0x67d: v67d(0x0) = CONST 
    0x680: REVERT v67d(0x0), v67d(0x0)

    Begin block 0x681
    prev=[0x672], succ=[0x699, 0x69d]
    =================================
    0x682: v682(0x0) = CONST 
    0x684: v684(0x14) = CONST 
    0x687: v687 = SLOAD v682(0x0)
    0x689: v689(0x100) = CONST 
    0x68c: v68c(0x10000000000000000000000000000000000000000) = EXP v689(0x100), v684(0x14)
    0x68e: v68e = DIV v687, v68c(0x10000000000000000000000000000000000000000)
    0x68f: v68f(0xff) = CONST 
    0x691: v691 = AND v68f(0xff), v68e
    0x692: v692 = ISZERO v691
    0x693: v693 = ISZERO v692
    0x694: v694 = ISZERO v693
    0x695: v695(0x69d) = CONST 
    0x698: JUMPI v695(0x69d), v694

    Begin block 0x699
    prev=[0x681], succ=[]
    =================================
    0x699: v699(0x0) = CONST 
    0x69c: REVERT v699(0x0), v699(0x0)

    Begin block 0x69d
    prev=[0x681], succ=[0x6d0]
    =================================
    0x69e: v69e(0x1) = CONST 
    0x6a0: v6a0(0x0) = CONST 
    0x6a2: v6a2(0x14) = CONST 
    0x6a4: v6a4(0x100) = CONST 
    0x6a7: v6a7(0x10000000000000000000000000000000000000000) = EXP v6a4(0x100), v6a2(0x14)
    0x6a9: v6a9 = SLOAD v6a0(0x0)
    0x6ab: v6ab(0xff) = CONST 
    0x6ad: v6ad(0xff0000000000000000000000000000000000000000) = MUL v6ab(0xff), v6a7(0x10000000000000000000000000000000000000000)
    0x6ae: v6ae(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v6ad(0xff0000000000000000000000000000000000000000)
    0x6af: v6af = AND v6ae(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v6a9
    0x6b2: v6b2(0x0) = ISZERO v69e(0x1)
    0x6b3: v6b3(0x1) = ISZERO v6b2(0x0)
    0x6b4: v6b4(0x10000000000000000000000000000000000000000) = MUL v6b3(0x1), v6a7(0x10000000000000000000000000000000000000000)
    0x6b5: v6b5 = OR v6b4(0x10000000000000000000000000000000000000000), v6af
    0x6b7: SSTORE v6a0(0x0), v6b5
    0x6b9: v6b9 = CALLVALUE 
    0x6bc: v6bc(0x6d0) = CONST 
    0x6bf: v6bf(0xa) = CONST 
    0x6c1: v6c1 = SLOAD v6bf(0xa)
    0x6c3: v6c3(0x1bb7) = CONST 
    0x6c9: v6c9(0xffffffff) = CONST 
    0x6ce: v6ce(0x1bb7) = AND v6c9(0xffffffff), v6c3(0x1bb7)
    0x6cf: v6cf_0 = CALLPRIVATE v6ce(0x1bb7), v6c1, v6b9, v6bc(0x6d0)

    Begin block 0x6d0
    prev=[0x69d], succ=[0x6ec]
    =================================
    0x6d3: v6d3(0x6ec) = CONST 
    0x6d7: v6d7(0x71afd498d0000) = CONST 
    0x6df: v6df(0x1bd2) = CONST 
    0x6e5: v6e5(0xffffffff) = CONST 
    0x6ea: v6ea(0x1bd2) = AND v6e5(0xffffffff), v6df(0x1bd2)
    0x6eb: v6eb_0 = CALLPRIVATE v6ea(0x1bd2), v6cf_0, v6d7(0x71afd498d0000), v6d3(0x6ec)

    Begin block 0x6ec
    prev=[0x6d0], succ=[0x6f6]
    =================================
    0x6ef: v6ef(0x6f6) = CONST 
    0x6f2: v6f2(0x1b30) = CONST 
    0x6f5: v6f5_0 = CALLPRIVATE v6f2(0x1b30), v6ef(0x6f6)

    Begin block 0x6f6
    prev=[0x6ec], succ=[0x705, 0x793]
    =================================
    0x6fb: v6fb(0x9) = CONST 
    0x6fd: v6fd = SLOAD v6fb(0x9)
    0x6fe: v6fe = ADD v6fd, v6eb_0
    0x6ff: v6ff = GT v6fe, v6f5_0
    0x700: v700 = ISZERO v6ff
    0x701: v701(0x793) = CONST 
    0x704: JUMPI v701(0x793), v700

    Begin block 0x705
    prev=[0x6f6], succ=[0x1c05]
    =================================
    0x705: v705(0x719) = CONST 
    0x708: v708(0x9) = CONST 
    0x70a: v70a = SLOAD v708(0x9)
    0x70c: v70c(0x1c05) = CONST 
    0x712: v712(0xffffffff) = CONST 
    0x717: v717(0x1c05) = AND v712(0xffffffff), v70c(0x1c05)
    0x718: JUMP v717(0x1c05)

    Begin block 0x1c05
    prev=[0x705], succ=[0x1c12, 0x1c13]
    =================================
    0x1c06: v1c06(0x0) = CONST 
    0x1c0a: v1c0a = GT v70a, v6f5_0
    0x1c0b: v1c0b = ISZERO v1c0a
    0x1c0c: v1c0c = ISZERO v1c0b
    0x1c0d: v1c0d = ISZERO v1c0c
    0x1c0e: v1c0e(0x1c13) = CONST 
    0x1c11: JUMPI v1c0e(0x1c13), v1c0d

    Begin block 0x1c12
    prev=[0x1c05], succ=[]
    =================================
    0x1c12: THROW 

    Begin block 0x1c13
    prev=[0x1c05], succ=[0x719]
    =================================
    0x1c16: v1c16 = SUB v6f5_0, v70a
    0x1c1d: JUMP v705(0x719)

    Begin block 0x719
    prev=[0x1c13], succ=[0x735]
    =================================
    0x71c: v71c(0x735) = CONST 
    0x71f: v71f(0x71afd498d0000) = CONST 
    0x728: v728(0x1bb7) = CONST 
    0x72e: v72e(0xffffffff) = CONST 
    0x733: v733(0x1bb7) = AND v72e(0xffffffff), v728(0x1bb7)
    0x734: v734_0 = CALLPRIVATE v733(0x1bb7), v71f(0x71afd498d0000), v1c16, v71c(0x735)

    Begin block 0x735
    prev=[0x719], succ=[0x74c]
    =================================
    0x738: v738(0x74c) = CONST 
    0x73b: v73b(0xa) = CONST 
    0x73d: v73d = SLOAD v73b(0xa)
    0x73f: v73f(0x1bd2) = CONST 
    0x745: v745(0xffffffff) = CONST 
    0x74a: v74a(0x1bd2) = AND v745(0xffffffff), v73f(0x1bd2)
    0x74b: v74b_0 = CALLPRIVATE v74a(0x1bd2), v73d, v734_0, v738(0x74c)

    Begin block 0x74c
    prev=[0x735], succ=[0x78e, 0x792]
    =================================
    0x750: v750 = CALLVALUE 
    0x751: v751 = SUB v750, v74b_0
    0x754: v754 = CALLER 
    0x755: v755(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x76a: v76a = AND v755(0xffffffffffffffffffffffffffffffffffffffff), v754
    0x76b: v76b(0x2dc6c0) = CONST 
    0x770: v770(0x40) = CONST 
    0x772: v772 = MLOAD v770(0x40)
    0x773: v773(0x0) = CONST 
    0x775: v775(0x40) = CONST 
    0x777: v777 = MLOAD v775(0x40)
    0x77a: v77a = SUB v772, v777
    0x77f: v77f = CALL v76b(0x2dc6c0), v76a, v751, v777, v77a, v777, v773(0x0)
    0x788: v788 = ISZERO v77f
    0x789: v789 = ISZERO v788
    0x78a: v78a(0x792) = CONST 
    0x78d: JUMPI v78a(0x792), v789

    Begin block 0x78e
    prev=[0x74c], succ=[]
    =================================
    0x78e: v78e(0x0) = CONST 
    0x791: REVERT v78e(0x0), v78e(0x0)

    Begin block 0x792
    prev=[0x74c], succ=[0x793]
    =================================
    0x57d0: v57d0(0x793) = CONST 
    0x57f0: JUMP v57d0(0x793)

    Begin block 0x793
    prev=[0x6f6, 0x792], succ=[0x85c, 0x860]
    =================================
    0x793_0x3: v793_3 = PHI v1c16, v6eb_0
    0x794: v794(0x3) = CONST 
    0x796: v796(0x0) = CONST 
    0x799: v799 = SLOAD v794(0x3)
    0x79b: v79b(0x100) = CONST 
    0x79e: v79e(0x1) = EXP v79b(0x100), v796(0x0)
    0x7a0: v7a0 = DIV v799, v79e(0x1)
    0x7a1: v7a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b6: v7b6 = AND v7a1(0xffffffffffffffffffffffffffffffffffffffff), v7a0
    0x7b7: v7b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cc: v7cc = AND v7b7(0xffffffffffffffffffffffffffffffffffffffff), v7b6
    0x7cd: v7cd(0x40c10f19) = CONST 
    0x7d2: v7d2 = CALLER 
    0x7d4: v7d4(0x0) = CONST 
    0x7d6: v7d6(0x40) = CONST 
    0x7d8: v7d8 = MLOAD v7d6(0x40)
    0x7d9: v7d9(0x20) = CONST 
    0x7db: v7db = ADD v7d9(0x20), v7d8
    0x7dc: MSTORE v7db, v7d4(0x0)
    0x7dd: v7dd(0x40) = CONST 
    0x7df: v7df = MLOAD v7dd(0x40)
    0x7e1: v7e1(0xffffffff) = CONST 
    0x7e6: v7e6(0x40c10f19) = AND v7e1(0xffffffff), v7cd(0x40c10f19)
    0x7e7: v7e7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x805: v805(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v7e7(0x100000000000000000000000000000000000000000000000000000000), v7e6(0x40c10f19)
    0x807: MSTORE v7df, v805(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x808: v808(0x4) = CONST 
    0x80a: v80a = ADD v808(0x4), v7df
    0x80d: v80d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x822: v822 = AND v80d(0xffffffffffffffffffffffffffffffffffffffff), v7d2
    0x823: v823(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x838: v838 = AND v823(0xffffffffffffffffffffffffffffffffffffffff), v822
    0x83a: MSTORE v80a, v838
    0x83b: v83b(0x20) = CONST 
    0x83d: v83d = ADD v83b(0x20), v80a
    0x840: MSTORE v83d, v793_3
    0x841: v841(0x20) = CONST 
    0x843: v843 = ADD v841(0x20), v83d
    0x848: v848(0x20) = CONST 
    0x84a: v84a(0x40) = CONST 
    0x84c: v84c = MLOAD v84a(0x40)
    0x84f: v84f = SUB v843, v84c
    0x851: v851(0x0) = CONST 
    0x855: v855 = EXTCODESIZE v7cc
    0x856: v856 = ISZERO v855
    0x857: v857 = ISZERO v856
    0x858: v858(0x860) = CONST 
    0x85b: JUMPI v858(0x860), v857

    Begin block 0x85c
    prev=[0x793], succ=[]
    =================================
    0x85c: v85c(0x0) = CONST 
    0x85f: REVERT v85c(0x0), v85c(0x0)

    Begin block 0x860
    prev=[0x793], succ=[0x86d, 0x871]
    =================================
    0x861: v861(0x2c6) = CONST 
    0x864: v864 = GAS 
    0x865: v865 = SUB v864, v861(0x2c6)
    0x866: v866 = CALL v865, v7cc, v851(0x0), v84c, v84f, v84c, v848(0x20)
    0x867: v867 = ISZERO v866
    0x868: v868 = ISZERO v867
    0x869: v869(0x871) = CONST 
    0x86c: JUMPI v869(0x871), v868

    Begin block 0x86d
    prev=[0x860], succ=[]
    =================================
    0x86d: v86d(0x0) = CONST 
    0x870: REVERT v86d(0x0), v86d(0x0)

    Begin block 0x871
    prev=[0x860], succ=[0x8a8, 0x8a9]
    =================================
    0x871_0x6: v871_6 = PHI v1c16, v6eb_0
    0x871_0x7: v871_7 = PHI v6cf_0, v734_0
    0x875: v875(0x40) = CONST 
    0x877: v877 = MLOAD v875(0x40)
    0x879: v879 = MLOAD v877
    0x87e: v87e(0x7) = CONST 
    0x880: v880(0x0) = CONST 
    0x884: v884 = SLOAD v87e(0x7)
    0x885: v885 = ADD v884, v871_7
    0x88b: SSTORE v87e(0x7), v885
    0x88e: v88e(0x9) = CONST 
    0x890: v890(0x0) = CONST 
    0x894: v894 = SLOAD v88e(0x9)
    0x895: v895 = ADD v894, v871_6
    0x89b: SSTORE v88e(0x9), v895
    0x89d: v89d(0x1) = CONST 
    0x89f: v89f(0x7) = CONST 
    0x8a2: v8a2(0x0) = GT v89d(0x1), v89f(0x7)
    0x8a3: v8a3(0x1) = ISZERO v8a2(0x0)
    0x8a4: v8a4(0x8a9) = CONST 
    0x8a7: JUMPI v8a4(0x8a9), v8a3(0x1)

    Begin block 0x8a8
    prev=[0x871], succ=[]
    =================================
    0x8a8: THROW 

    Begin block 0x8a9
    prev=[0x871], succ=[0x8c3, 0x8c4]
    =================================
    0x8aa: v8aa(0x0) = CONST 
    0x8ac: v8ac(0x15) = CONST 
    0x8af: v8af = SLOAD v8aa(0x0)
    0x8b1: v8b1(0x100) = CONST 
    0x8b4: v8b4(0x1000000000000000000000000000000000000000000) = EXP v8b1(0x100), v8ac(0x15)
    0x8b6: v8b6 = DIV v8af, v8b4(0x1000000000000000000000000000000000000000000)
    0x8b7: v8b7(0xff) = CONST 
    0x8b9: v8b9 = AND v8b7(0xff), v8b6
    0x8ba: v8ba(0x7) = CONST 
    0x8bd: v8bd = GT v8b9, v8ba(0x7)
    0x8be: v8be = ISZERO v8bd
    0x8bf: v8bf(0x8c4) = CONST 
    0x8c2: JUMPI v8bf(0x8c4), v8be

    Begin block 0x8c3
    prev=[0x8a9], succ=[]
    =================================
    0x8c3: THROW 

    Begin block 0x8c4
    prev=[0x8a9], succ=[0x8cb, 0x91c]
    =================================
    0x8c5: v8c5 = EQ v8b9, v89d(0x1)
    0x8c6: v8c6 = ISZERO v8c5
    0x8c7: v8c7(0x91c) = CONST 
    0x8ca: JUMPI v8c7(0x91c), v8c6

    Begin block 0x8cb
    prev=[0x8c4], succ=[0x96a]
    =================================
    0x8cb_0x3: v8cb_3 = PHI v1c16, v6eb_0
    0x8cc: v8cc(0x1) = CONST 
    0x8ce: v8ce(0x0) = CONST 
    0x8d0: v8d0 = CALLER 
    0x8d1: v8d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e6: v8e6 = AND v8d1(0xffffffffffffffffffffffffffffffffffffffff), v8d0
    0x8e7: v8e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8fc: v8fc = AND v8e7(0xffffffffffffffffffffffffffffffffffffffff), v8e6
    0x8fe: MSTORE v8ce(0x0), v8fc
    0x8ff: v8ff(0x20) = CONST 
    0x901: v901(0x20) = ADD v8ff(0x20), v8ce(0x0)
    0x904: MSTORE v901(0x20), v8cc(0x1)
    0x905: v905(0x20) = CONST 
    0x907: v907(0x40) = ADD v905(0x20), v901(0x20)
    0x908: v908(0x0) = CONST 
    0x90a: v90a = SHA3 v908(0x0), v907(0x40)
    0x90b: v90b(0x0) = CONST 
    0x90f: v90f = SLOAD v90a
    0x910: v910 = ADD v90f, v8cb_3
    0x916: SSTORE v90a, v910
    0x918: v918(0x96a) = CONST 
    0x91b: JUMP v918(0x96a)

    Begin block 0x96a
    prev=[0x8cb, 0x91c], succ=[]
    =================================
    0x96b: v96b(0x0) = CONST 
    0x96e: v96e(0x14) = CONST 
    0x970: v970(0x100) = CONST 
    0x973: v973(0x10000000000000000000000000000000000000000) = EXP v970(0x100), v96e(0x14)
    0x975: v975 = SLOAD v96b(0x0)
    0x977: v977(0xff) = CONST 
    0x979: v979(0xff0000000000000000000000000000000000000000) = MUL v977(0xff), v973(0x10000000000000000000000000000000000000000)
    0x97a: v97a(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v979(0xff0000000000000000000000000000000000000000)
    0x97b: v97b = AND v97a(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v975
    0x97e: v97e(0x1) = ISZERO v96b(0x0)
    0x97f: v97f(0x0) = ISZERO v97e(0x1)
    0x980: v980(0x0) = MUL v97f(0x0), v973(0x10000000000000000000000000000000000000000)
    0x981: v981 = OR v980(0x0), v97b
    0x983: SSTORE v96b(0x0), v981
    0x98b: RETURNPRIVATE v5dcarg0

    Begin block 0x91c
    prev=[0x8c4], succ=[0x96a]
    =================================
    0x91c_0x3: v91c_3 = PHI v1c16, v6eb_0
    0x91e: v91e(0x2) = CONST 
    0x920: v920(0x0) = CONST 
    0x922: v922 = CALLER 
    0x923: v923(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x938: v938 = AND v923(0xffffffffffffffffffffffffffffffffffffffff), v922
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94e: v94e = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x950: MSTORE v920(0x0), v94e
    0x951: v951(0x20) = CONST 
    0x953: v953(0x20) = ADD v951(0x20), v920(0x0)
    0x956: MSTORE v953(0x20), v91e(0x2)
    0x957: v957(0x20) = CONST 
    0x959: v959(0x40) = ADD v957(0x20), v953(0x20)
    0x95a: v95a(0x0) = CONST 
    0x95c: v95c = SHA3 v95a(0x0), v959(0x40)
    0x95d: v95d(0x0) = CONST 
    0x961: v961 = SLOAD v95c
    0x962: v962 = ADD v961, v91c_3
    0x968: SSTORE v95c, v962
    0x61d0: v61d0(0x96a) = CONST 
    0x61f0: JUMP v61d0(0x96a)

}

function 0xa63(va63arg0) private {
    Begin block 0xa63
    prev=[], succ=[0xabc, 0xac0]
    =================================
    0xa64: va64(0x0) = CONST 
    0xa67: va67(0x0) = CONST 
    0xa6a: va6a = SLOAD va64(0x0)
    0xa6c: va6c(0x100) = CONST 
    0xa6f: va6f(0x1) = EXP va6c(0x100), va67(0x0)
    0xa71: va71 = DIV va6a, va6f(0x1)
    0xa72: va72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa87: va87 = AND va72(0xffffffffffffffffffffffffffffffffffffffff), va71
    0xa88: va88(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9d: va9d = AND va88(0xffffffffffffffffffffffffffffffffffffffff), va87
    0xa9e: va9e = CALLER 
    0xa9f: va9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab4: vab4 = AND va9f(0xffffffffffffffffffffffffffffffffffffffff), va9e
    0xab5: vab5 = EQ vab4, va9d
    0xab6: vab6 = ISZERO vab5
    0xab7: vab7 = ISZERO vab6
    0xab8: vab8(0xac0) = CONST 
    0xabb: JUMPI vab8(0xac0), vab7

    Begin block 0xabc
    prev=[0xa63], succ=[]
    =================================
    0xabc: vabc(0x0) = CONST 
    0xabf: REVERT vabc(0x0), vabc(0x0)

    Begin block 0xac0
    prev=[0xa63], succ=[0xacc, 0xacd]
    =================================
    0xac1: vac1(0x1) = CONST 
    0xac3: vac3(0x7) = CONST 
    0xac6: vac6(0x0) = GT vac1(0x1), vac3(0x7)
    0xac7: vac7(0x1) = ISZERO vac6(0x0)
    0xac8: vac8(0xacd) = CONST 
    0xacb: JUMPI vac8(0xacd), vac7(0x1)

    Begin block 0xacc
    prev=[0xac0], succ=[]
    =================================
    0xacc: THROW 

    Begin block 0xacd
    prev=[0xac0], succ=[0xae7, 0xae8]
    =================================
    0xace: vace(0x0) = CONST 
    0xad0: vad0(0x15) = CONST 
    0xad3: vad3 = SLOAD vace(0x0)
    0xad5: vad5(0x100) = CONST 
    0xad8: vad8(0x1000000000000000000000000000000000000000000) = EXP vad5(0x100), vad0(0x15)
    0xada: vada = DIV vad3, vad8(0x1000000000000000000000000000000000000000000)
    0xadb: vadb(0xff) = CONST 
    0xadd: vadd = AND vadb(0xff), vada
    0xade: vade(0x7) = CONST 
    0xae1: vae1 = GT vadd, vade(0x7)
    0xae2: vae2 = ISZERO vae1
    0xae3: vae3(0xae8) = CONST 
    0xae6: JUMPI vae3(0xae8), vae2

    Begin block 0xae7
    prev=[0xacd], succ=[]
    =================================
    0xae7: THROW 

    Begin block 0xae8
    prev=[0xacd], succ=[0xaf0, 0xaf4]
    =================================
    0xae9: vae9 = EQ vadd, vac1(0x1)
    0xaea: vaea = ISZERO vae9
    0xaeb: vaeb = ISZERO vaea
    0xaec: vaec(0xaf4) = CONST 
    0xaef: JUMPI vaec(0xaf4), vaeb

    Begin block 0xaf0
    prev=[0xae8], succ=[]
    =================================
    0xaf0: vaf0(0x0) = CONST 
    0xaf3: REVERT vaf0(0x0), vaf0(0x0)

    Begin block 0xaf4
    prev=[0xae8], succ=[0xafe]
    =================================
    0xaf5: vaf5(0xafe) = CONST 
    0xaf8: vaf8(0x3) = CONST 
    0xafa: vafa(0x1c1e) = CONST 
    0xafd: CALLPRIVATE vafa(0x1c1e), vaf8(0x3), vaf5(0xafe)

    Begin block 0xafe
    prev=[0xaf4], succ=[0xb72, 0xb76]
    =================================
    0xaff: vaff(0xb) = CONST 
    0xb01: vb01(0x0) = CONST 
    0xb04: vb04 = SLOAD vaff(0xb)
    0xb06: vb06(0x100) = CONST 
    0xb09: vb09(0x1) = EXP vb06(0x100), vb01(0x0)
    0xb0b: vb0b = DIV vb04, vb09(0x1)
    0xb0c: vb0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb21: vb21 = AND vb0c(0xffffffffffffffffffffffffffffffffffffffff), vb0b
    0xb22: vb22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb37: vb37 = AND vb22(0xffffffffffffffffffffffffffffffffffffffff), vb21
    0xb38: vb38(0x2dc6c0) = CONST 
    0xb3c: vb3c = ADDRESS 
    0xb3d: vb3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb52: vb52 = AND vb3d(0xffffffffffffffffffffffffffffffffffffffff), vb3c
    0xb53: vb53 = BALANCE vb52
    0xb54: vb54(0x40) = CONST 
    0xb56: vb56 = MLOAD vb54(0x40)
    0xb57: vb57(0x0) = CONST 
    0xb59: vb59(0x40) = CONST 
    0xb5b: vb5b = MLOAD vb59(0x40)
    0xb5e: vb5e = SUB vb56, vb5b
    0xb63: vb63 = CALL vb38(0x2dc6c0), vb37, vb53, vb5b, vb5e, vb5b, vb57(0x0)
    0xb6c: vb6c = ISZERO vb63
    0xb6d: vb6d = ISZERO vb6c
    0xb6e: vb6e(0xb76) = CONST 
    0xb71: JUMPI vb6e(0xb76), vb6d

    Begin block 0xb72
    prev=[0xafe], succ=[]
    =================================
    0xb72: vb72(0x0) = CONST 
    0xb75: REVERT vb72(0x0), vb72(0x0)

    Begin block 0xb76
    prev=[0xafe], succ=[]
    =================================
    0xb78: RETURNPRIVATE va63arg0

}

function 0xb79(vb79arg0) private {
    Begin block 0xb79
    prev=[], succ=[0xbd0, 0xbd4]
    =================================
    0xb7a: vb7a(0x0) = CONST 
    0xb7e: vb7e = SLOAD vb7a(0x0)
    0xb80: vb80(0x100) = CONST 
    0xb83: vb83(0x1) = EXP vb80(0x100), vb7a(0x0)
    0xb85: vb85 = DIV vb7e, vb83(0x1)
    0xb86: vb86(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb9b: vb9b = AND vb86(0xffffffffffffffffffffffffffffffffffffffff), vb85
    0xb9c: vb9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb1: vbb1 = AND vb9c(0xffffffffffffffffffffffffffffffffffffffff), vb9b
    0xbb2: vbb2 = CALLER 
    0xbb3: vbb3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc8: vbc8 = AND vbb3(0xffffffffffffffffffffffffffffffffffffffff), vbb2
    0xbc9: vbc9 = EQ vbc8, vbb1
    0xbca: vbca = ISZERO vbc9
    0xbcb: vbcb = ISZERO vbca
    0xbcc: vbcc(0xbd4) = CONST 
    0xbcf: JUMPI vbcc(0xbd4), vbcb

    Begin block 0xbd0
    prev=[0xb79], succ=[]
    =================================
    0xbd0: vbd0(0x0) = CONST 
    0xbd3: REVERT vbd0(0x0), vbd0(0x0)

    Begin block 0xbd4
    prev=[0xb79], succ=[0xbe0, 0xbe1]
    =================================
    0xbd5: vbd5(0x1) = CONST 
    0xbd7: vbd7(0x7) = CONST 
    0xbda: vbda(0x0) = GT vbd5(0x1), vbd7(0x7)
    0xbdb: vbdb(0x1) = ISZERO vbda(0x0)
    0xbdc: vbdc(0xbe1) = CONST 
    0xbdf: JUMPI vbdc(0xbe1), vbdb(0x1)

    Begin block 0xbe0
    prev=[0xbd4], succ=[]
    =================================
    0xbe0: THROW 

    Begin block 0xbe1
    prev=[0xbd4], succ=[0xbfb, 0xbfc]
    =================================
    0xbe2: vbe2(0x0) = CONST 
    0xbe4: vbe4(0x15) = CONST 
    0xbe7: vbe7 = SLOAD vbe2(0x0)
    0xbe9: vbe9(0x100) = CONST 
    0xbec: vbec(0x1000000000000000000000000000000000000000000) = EXP vbe9(0x100), vbe4(0x15)
    0xbee: vbee = DIV vbe7, vbec(0x1000000000000000000000000000000000000000000)
    0xbef: vbef(0xff) = CONST 
    0xbf1: vbf1 = AND vbef(0xff), vbee
    0xbf2: vbf2(0x7) = CONST 
    0xbf5: vbf5 = GT vbf1, vbf2(0x7)
    0xbf6: vbf6 = ISZERO vbf5
    0xbf7: vbf7(0xbfc) = CONST 
    0xbfa: JUMPI vbf7(0xbfc), vbf6

    Begin block 0xbfb
    prev=[0xbe1], succ=[]
    =================================
    0xbfb: THROW 

    Begin block 0xbfc
    prev=[0xbe1], succ=[0xc04, 0xc08]
    =================================
    0xbfd: vbfd = EQ vbf1, vbd5(0x1)
    0xbfe: vbfe = ISZERO vbfd
    0xbff: vbff = ISZERO vbfe
    0xc00: vc00(0xc08) = CONST 
    0xc03: JUMPI vc00(0xc08), vbff

    Begin block 0xc04
    prev=[0xbfc], succ=[]
    =================================
    0xc04: vc04(0x0) = CONST 
    0xc07: REVERT vc04(0x0), vc04(0x0)

    Begin block 0xc08
    prev=[0xbfc], succ=[0xc12]
    =================================
    0xc09: vc09(0xc12) = CONST 
    0xc0c: vc0c(0x2) = CONST 
    0xc0e: vc0e(0x1c1e) = CONST 
    0xc11: CALLPRIVATE vc0e(0x1c1e), vc0c(0x2), vc09(0xc12)

    Begin block 0xc12
    prev=[0xc08], succ=[]
    =================================
    0xc13: RETURNPRIVATE vb79arg0

}

function 0xcd9(vcd9arg0) private {
    Begin block 0xcd9
    prev=[], succ=[0xd30, 0xd34]
    =================================
    0xcda: vcda(0x0) = CONST 
    0xcde: vcde = SLOAD vcda(0x0)
    0xce0: vce0(0x100) = CONST 
    0xce3: vce3(0x1) = EXP vce0(0x100), vcda(0x0)
    0xce5: vce5 = DIV vcde, vce3(0x1)
    0xce6: vce6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfb: vcfb = AND vce6(0xffffffffffffffffffffffffffffffffffffffff), vce5
    0xcfc: vcfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd11: vd11 = AND vcfc(0xffffffffffffffffffffffffffffffffffffffff), vcfb
    0xd12: vd12 = CALLER 
    0xd13: vd13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd28: vd28 = AND vd13(0xffffffffffffffffffffffffffffffffffffffff), vd12
    0xd29: vd29 = EQ vd28, vd11
    0xd2a: vd2a = ISZERO vd29
    0xd2b: vd2b = ISZERO vd2a
    0xd2c: vd2c(0xd34) = CONST 
    0xd2f: JUMPI vd2c(0xd34), vd2b

    Begin block 0xd30
    prev=[0xcd9], succ=[]
    =================================
    0xd30: vd30(0x0) = CONST 
    0xd33: REVERT vd30(0x0), vd30(0x0)

    Begin block 0xd34
    prev=[0xcd9], succ=[0xd40, 0xd41]
    =================================
    0xd35: vd35(0x4) = CONST 
    0xd37: vd37(0x7) = CONST 
    0xd3a: vd3a(0x0) = GT vd35(0x4), vd37(0x7)
    0xd3b: vd3b(0x1) = ISZERO vd3a(0x0)
    0xd3c: vd3c(0xd41) = CONST 
    0xd3f: JUMPI vd3c(0xd41), vd3b(0x1)

    Begin block 0xd40
    prev=[0xd34], succ=[]
    =================================
    0xd40: THROW 

    Begin block 0xd41
    prev=[0xd34], succ=[0xd5b, 0xd5c]
    =================================
    0xd42: vd42(0x0) = CONST 
    0xd44: vd44(0x15) = CONST 
    0xd47: vd47 = SLOAD vd42(0x0)
    0xd49: vd49(0x100) = CONST 
    0xd4c: vd4c(0x1000000000000000000000000000000000000000000) = EXP vd49(0x100), vd44(0x15)
    0xd4e: vd4e = DIV vd47, vd4c(0x1000000000000000000000000000000000000000000)
    0xd4f: vd4f(0xff) = CONST 
    0xd51: vd51 = AND vd4f(0xff), vd4e
    0xd52: vd52(0x7) = CONST 
    0xd55: vd55 = GT vd51, vd52(0x7)
    0xd56: vd56 = ISZERO vd55
    0xd57: vd57(0xd5c) = CONST 
    0xd5a: JUMPI vd57(0xd5c), vd56

    Begin block 0xd5b
    prev=[0xd41], succ=[]
    =================================
    0xd5b: THROW 

    Begin block 0xd5c
    prev=[0xd41], succ=[0xd64, 0xd68]
    =================================
    0xd5d: vd5d = EQ vd51, vd35(0x4)
    0xd5e: vd5e = ISZERO vd5d
    0xd5f: vd5f = ISZERO vd5e
    0xd60: vd60(0xd68) = CONST 
    0xd63: JUMPI vd60(0xd68), vd5f

    Begin block 0xd64
    prev=[0xd5c], succ=[]
    =================================
    0xd64: vd64(0x0) = CONST 
    0xd67: REVERT vd64(0x0), vd64(0x0)

    Begin block 0xd68
    prev=[0xd5c], succ=[0xd72]
    =================================
    0xd69: vd69(0xd72) = CONST 
    0xd6c: vd6c(0x5) = CONST 
    0xd6e: vd6e(0x1c1e) = CONST 
    0xd71: CALLPRIVATE vd6e(0x1c1e), vd6c(0x5), vd69(0xd72)

    Begin block 0xd72
    prev=[0xd68], succ=[]
    =================================
    0xd73: RETURNPRIVATE vcd9arg0

}

function 0xd7a(vd7aarg0) private {
    Begin block 0xd7a
    prev=[], succ=[0xdd1, 0xdd5]
    =================================
    0xd7b: vd7b(0x0) = CONST 
    0xd7f: vd7f = SLOAD vd7b(0x0)
    0xd81: vd81(0x100) = CONST 
    0xd84: vd84(0x1) = EXP vd81(0x100), vd7b(0x0)
    0xd86: vd86 = DIV vd7f, vd84(0x1)
    0xd87: vd87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd9c: vd9c = AND vd87(0xffffffffffffffffffffffffffffffffffffffff), vd86
    0xd9d: vd9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb2: vdb2 = AND vd9d(0xffffffffffffffffffffffffffffffffffffffff), vd9c
    0xdb3: vdb3 = CALLER 
    0xdb4: vdb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc9: vdc9 = AND vdb4(0xffffffffffffffffffffffffffffffffffffffff), vdb3
    0xdca: vdca = EQ vdc9, vdb2
    0xdcb: vdcb = ISZERO vdca
    0xdcc: vdcc = ISZERO vdcb
    0xdcd: vdcd(0xdd5) = CONST 
    0xdd0: JUMPI vdcd(0xdd5), vdcc

    Begin block 0xdd1
    prev=[0xd7a], succ=[]
    =================================
    0xdd1: vdd1(0x0) = CONST 
    0xdd4: REVERT vdd1(0x0), vdd1(0x0)

    Begin block 0xdd5
    prev=[0xd7a], succ=[0xde1, 0xde2]
    =================================
    0xdd6: vdd6(0x6) = CONST 
    0xdd8: vdd8(0x7) = CONST 
    0xddb: vddb(0x0) = GT vdd6(0x6), vdd8(0x7)
    0xddc: vddc(0x1) = ISZERO vddb(0x0)
    0xddd: vddd(0xde2) = CONST 
    0xde0: JUMPI vddd(0xde2), vddc(0x1)

    Begin block 0xde1
    prev=[0xdd5], succ=[]
    =================================
    0xde1: THROW 

    Begin block 0xde2
    prev=[0xdd5], succ=[0xdfc, 0xdfd]
    =================================
    0xde3: vde3(0x0) = CONST 
    0xde5: vde5(0x15) = CONST 
    0xde8: vde8 = SLOAD vde3(0x0)
    0xdea: vdea(0x100) = CONST 
    0xded: vded(0x1000000000000000000000000000000000000000000) = EXP vdea(0x100), vde5(0x15)
    0xdef: vdef = DIV vde8, vded(0x1000000000000000000000000000000000000000000)
    0xdf0: vdf0(0xff) = CONST 
    0xdf2: vdf2 = AND vdf0(0xff), vdef
    0xdf3: vdf3(0x7) = CONST 
    0xdf6: vdf6 = GT vdf2, vdf3(0x7)
    0xdf7: vdf7 = ISZERO vdf6
    0xdf8: vdf8(0xdfd) = CONST 
    0xdfb: JUMPI vdf8(0xdfd), vdf7

    Begin block 0xdfc
    prev=[0xde2], succ=[]
    =================================
    0xdfc: THROW 

    Begin block 0xdfd
    prev=[0xde2], succ=[0xe05, 0xe09]
    =================================
    0xdfe: vdfe = EQ vdf2, vdd6(0x6)
    0xdff: vdff = ISZERO vdfe
    0xe00: ve00 = ISZERO vdff
    0xe01: ve01(0xe09) = CONST 
    0xe04: JUMPI ve01(0xe09), ve00

    Begin block 0xe05
    prev=[0xdfd], succ=[]
    =================================
    0xe05: ve05(0x0) = CONST 
    0xe08: REVERT ve05(0x0), ve05(0x0)

    Begin block 0xe09
    prev=[0xdfd], succ=[0xe13]
    =================================
    0xe0a: ve0a(0xe13) = CONST 
    0xe0d: ve0d(0x7) = CONST 
    0xe0f: ve0f(0x1c1e) = CONST 
    0xe12: CALLPRIVATE ve0f(0x1c1e), ve0d(0x7), ve0a(0xe13)

    Begin block 0xe13
    prev=[0xe09], succ=[]
    =================================
    0xe14: RETURNPRIVATE vd7aarg0

}

function 0xf81(vf81arg0, vf81arg1, vf81arg2) private {
    Begin block 0xf81
    prev=[], succ=[0xfd8, 0xfdc]
    =================================
    0xf82: vf82(0x0) = CONST 
    0xf86: vf86 = SLOAD vf82(0x0)
    0xf88: vf88(0x100) = CONST 
    0xf8b: vf8b(0x1) = EXP vf88(0x100), vf82(0x0)
    0xf8d: vf8d = DIV vf86, vf8b(0x1)
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa3: vfa3 = AND vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf8d
    0xfa4: vfa4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfb9: vfb9 = AND vfa4(0xffffffffffffffffffffffffffffffffffffffff), vfa3
    0xfba: vfba = CALLER 
    0xfbb: vfbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd0: vfd0 = AND vfbb(0xffffffffffffffffffffffffffffffffffffffff), vfba
    0xfd1: vfd1 = EQ vfd0, vfb9
    0xfd2: vfd2 = ISZERO vfd1
    0xfd3: vfd3 = ISZERO vfd2
    0xfd4: vfd4(0xfdc) = CONST 
    0xfd7: JUMPI vfd4(0xfdc), vfd3

    Begin block 0xfd8
    prev=[0xf81], succ=[]
    =================================
    0xfd8: vfd8(0x0) = CONST 
    0xfdb: REVERT vfd8(0x0), vfd8(0x0)

    Begin block 0xfdc
    prev=[0xf81], succ=[0xfe7, 0xfeb]
    =================================
    0xfdd: vfdd(0x0) = CONST 
    0xfe0: vfe0 = GT vf81arg1, vfdd(0x0)
    0xfe1: vfe1 = ISZERO vfe0
    0xfe2: vfe2 = ISZERO vfe1
    0xfe3: vfe3(0xfeb) = CONST 
    0xfe6: JUMPI vfe3(0xfeb), vfe2

    Begin block 0xfe7
    prev=[0xfdc], succ=[]
    =================================
    0xfe7: vfe7(0x0) = CONST 
    0xfea: REVERT vfe7(0x0), vfe7(0x0)

    Begin block 0xfeb
    prev=[0xfdc], succ=[0xff7, 0xff8]
    =================================
    0xfec: vfec(0x1) = CONST 
    0xfee: vfee(0x7) = CONST 
    0xff1: vff1(0x0) = GT vfec(0x1), vfee(0x7)
    0xff2: vff2(0x1) = ISZERO vff1(0x0)
    0xff3: vff3(0xff8) = CONST 
    0xff6: JUMPI vff3(0xff8), vff2(0x1)

    Begin block 0xff7
    prev=[0xfeb], succ=[]
    =================================
    0xff7: THROW 

    Begin block 0xff8
    prev=[0xfeb], succ=[0x1012, 0x1013]
    =================================
    0xff9: vff9(0x0) = CONST 
    0xffb: vffb(0x15) = CONST 
    0xffe: vffe = SLOAD vff9(0x0)
    0x1000: v1000(0x100) = CONST 
    0x1003: v1003(0x1000000000000000000000000000000000000000000) = EXP v1000(0x100), vffb(0x15)
    0x1005: v1005 = DIV vffe, v1003(0x1000000000000000000000000000000000000000000)
    0x1006: v1006(0xff) = CONST 
    0x1008: v1008 = AND v1006(0xff), v1005
    0x1009: v1009(0x7) = CONST 
    0x100c: v100c = GT v1008, v1009(0x7)
    0x100d: v100d = ISZERO v100c
    0x100e: v100e(0x1013) = CONST 
    0x1011: JUMPI v100e(0x1013), v100d

    Begin block 0x1012
    prev=[0xff8], succ=[]
    =================================
    0x1012: THROW 

    Begin block 0x1013
    prev=[0xff8], succ=[0x101a, 0x1044]
    =================================
    0x1014: v1014 = EQ v1008, vfec(0x1)
    0x1016: v1016(0x1044) = CONST 
    0x1019: JUMPI v1016(0x1044), v1014

    Begin block 0x101a
    prev=[0x1013], succ=[0x1026, 0x1027]
    =================================
    0x101b: v101b(0x5) = CONST 
    0x101d: v101d(0x7) = CONST 
    0x1020: v1020(0x0) = GT v101b(0x5), v101d(0x7)
    0x1021: v1021(0x1) = ISZERO v1020(0x0)
    0x1022: v1022(0x1027) = CONST 
    0x1025: JUMPI v1022(0x1027), v1021(0x1)

    Begin block 0x1026
    prev=[0x101a], succ=[]
    =================================
    0x1026: THROW 

    Begin block 0x1027
    prev=[0x101a], succ=[0x1041, 0x1042]
    =================================
    0x1028: v1028(0x0) = CONST 
    0x102a: v102a(0x15) = CONST 
    0x102d: v102d = SLOAD v1028(0x0)
    0x102f: v102f(0x100) = CONST 
    0x1032: v1032(0x1000000000000000000000000000000000000000000) = EXP v102f(0x100), v102a(0x15)
    0x1034: v1034 = DIV v102d, v1032(0x1000000000000000000000000000000000000000000)
    0x1035: v1035(0xff) = CONST 
    0x1037: v1037 = AND v1035(0xff), v1034
    0x1038: v1038(0x7) = CONST 
    0x103b: v103b = GT v1037, v1038(0x7)
    0x103c: v103c = ISZERO v103b
    0x103d: v103d(0x1042) = CONST 
    0x1040: JUMPI v103d(0x1042), v103c

    Begin block 0x1041
    prev=[0x1027], succ=[]
    =================================
    0x1041: THROW 

    Begin block 0x1042
    prev=[0x1027], succ=[0x1044]
    =================================
    0x1043: v1043 = EQ v1037, v101b(0x5)
    0x75d0: v75d0(0x1044) = CONST 
    0x75f0: JUMP v75d0(0x1044)

    Begin block 0x1044
    prev=[0x1013, 0x1042], succ=[0x104a, 0x1074]
    =================================
    0x1044_0x0: v1044_0 = PHI v1014, v1043
    0x1046: v1046(0x1074) = CONST 
    0x1049: JUMPI v1046(0x1074), v1044_0

    Begin block 0x104a
    prev=[0x1044], succ=[0x1056, 0x1057]
    =================================
    0x104b: v104b(0x3) = CONST 
    0x104d: v104d(0x7) = CONST 
    0x1050: v1050(0x0) = GT v104b(0x3), v104d(0x7)
    0x1051: v1051(0x1) = ISZERO v1050(0x0)
    0x1052: v1052(0x1057) = CONST 
    0x1055: JUMPI v1052(0x1057), v1051(0x1)

    Begin block 0x1056
    prev=[0x104a], succ=[]
    =================================
    0x1056: THROW 

    Begin block 0x1057
    prev=[0x104a], succ=[0x1071, 0x1072]
    =================================
    0x1058: v1058(0x0) = CONST 
    0x105a: v105a(0x15) = CONST 
    0x105d: v105d = SLOAD v1058(0x0)
    0x105f: v105f(0x100) = CONST 
    0x1062: v1062(0x1000000000000000000000000000000000000000000) = EXP v105f(0x100), v105a(0x15)
    0x1064: v1064 = DIV v105d, v1062(0x1000000000000000000000000000000000000000000)
    0x1065: v1065(0xff) = CONST 
    0x1067: v1067 = AND v1065(0xff), v1064
    0x1068: v1068(0x7) = CONST 
    0x106b: v106b = GT v1067, v1068(0x7)
    0x106c: v106c = ISZERO v106b
    0x106d: v106d(0x1072) = CONST 
    0x1070: JUMPI v106d(0x1072), v106c

    Begin block 0x1071
    prev=[0x1057], succ=[]
    =================================
    0x1071: THROW 

    Begin block 0x1072
    prev=[0x1057], succ=[0x1074]
    =================================
    0x1073: v1073 = EQ v1067, v104b(0x3)
    0x7fd0: v7fd0(0x1074) = CONST 
    0x7ff0: JUMP v7fd0(0x1074)

    Begin block 0x1074
    prev=[0x1044, 0x1072], succ=[0x107b, 0x107f]
    =================================
    0x1074_0x0: v1074_0 = PHI v1014, v1043, v1073
    0x1075: v1075 = ISZERO v1074_0
    0x1076: v1076 = ISZERO v1075
    0x1077: v1077(0x107f) = CONST 
    0x107a: JUMPI v1077(0x107f), v1076

    Begin block 0x107b
    prev=[0x1074], succ=[]
    =================================
    0x107b: v107b(0x0) = CONST 
    0x107e: REVERT v107b(0x0), v107b(0x0)

    Begin block 0x107f
    prev=[0x1074], succ=[0x10a2]
    =================================
    0x1081: v1081(0xa) = CONST 
    0x1085: SSTORE v1081(0xa), vf81arg0
    0x1087: v1087 = TIMESTAMP 
    0x1088: v1088(0x4) = CONST 
    0x108c: SSTORE v1088(0x4), v1087
    0x108e: v108e(0x8) = CONST 
    0x1090: v1090 = SLOAD v108e(0x8)
    0x1092: v1092 = MUL vf81arg1, v1090
    0x1093: v1093(0x6) = CONST 
    0x1097: SSTORE v1093(0x6), v1092
    0x1099: v1099(0x10a2) = CONST 
    0x109c: v109c(0x4) = CONST 
    0x109e: v109e(0x1c1e) = CONST 
    0x10a1: CALLPRIVATE v109e(0x1c1e), v109c(0x4), v1099(0x10a2)

    Begin block 0x10a2
    prev=[0x107f], succ=[]
    =================================
    0x10a5: RETURNPRIVATE vf81arg2

}

