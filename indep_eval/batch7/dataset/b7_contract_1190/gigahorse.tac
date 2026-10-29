// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1190
// Public functions (28):
//   DECIMALS()  [0x2e0f2625]
//   MAX_SALE_SUPPLY()  [0x571fe016]
//   acceptOwnership()  [0x79ba5097]
//   beneficiary()  [0x38af3eed]
//   bonus()  [0x75b4d78c]
//   burn(uint256,address)  [0xfcd3533c]
//   currentPrice()  [0x9d1b464a]
//   currentRoundSupply()  [0x7f349329]
//   currentState()  [0xc3f6acf]
//   fallback()  [0x00000000]
//   foundersAmount()  [0xea5c3204]
//   foundersWallet()  [0x1bfaf155]
//   initialize(address)  [0xc4d66de8]
//   maxICOFirstSupply()  [0xa99e0a81]
//   maxICOSecondSupply()  [0x80bf549a]
//   maxICOThirdSupply()  [0xc4811a0e]
//   maxPreICOSupply()  [0xa720faa9]
//   mintPresale(address,uint256)  [0xe4f20fb2]
//   owner()  [0x8da5cb5b]
//   setBonus(uint256)  [0xb98f975]
//   setPrice(uint256)  [0x91b7f5ed]
//   setState(uint8)  [0x56de96db]
//   setStateWithBonus(uint8,uint256)  [0x395d517b]
//   token()  [0xfc0c546a]
//   tokenPrice()  [0x7ff9b596]
//   totalFunds()  [0x968ed600]
//   totalSaleSupply()  [0x78231978]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (20 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x2, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x2_20_20]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x10]
//   slot 0x11, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x11]
//   slot 0x12, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x12]
// Access-guarded functions (6):
//   acceptOwnership() guarded by stor0x2_0_19 [owner/access-guarded]
//   burn(uint256,address) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0xa
//   setBonus(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   setPrice(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x11dc4c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x10c44c: v10c44c(0x11dc4c) = CONST 
    0x10c46c: JUMPI v10c44c(0x11dc4c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x11e64c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0xb98f975) = CONST 
    0x3c: v3c = EQ v37(0xb98f975), v35
    0x10ce4c: v10ce4c(0x11e64c) = CONST 
    0x10ce6c: JUMPI v10ce4c(0x11e64c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x11f04c]
    =================================
    0x42: v42(0xc3f6acf) = CONST 
    0x47: v47 = EQ v42(0xc3f6acf), v35
    0x10d84c: v10d84c(0x11f04c) = CONST 
    0x10d86c: JUMPI v10d84c(0x11f04c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x11fa4c]
    =================================
    0x4d: v4d(0x1bfaf155) = CONST 
    0x52: v52 = EQ v4d(0x1bfaf155), v35
    0x10e24c: v10e24c(0x11fa4c) = CONST 
    0x10e26c: JUMPI v10e24c(0x11fa4c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x12044c]
    =================================
    0x58: v58(0x2e0f2625) = CONST 
    0x5d: v5d = EQ v58(0x2e0f2625), v35
    0x10ec4c: v10ec4c(0x12044c) = CONST 
    0x10ec6c: JUMPI v10ec4c(0x12044c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x120e4c]
    =================================
    0x63: v63(0x38af3eed) = CONST 
    0x68: v68 = EQ v63(0x38af3eed), v35
    0x10f64c: v10f64c(0x120e4c) = CONST 
    0x10f66c: JUMPI v10f64c(0x120e4c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x12184c]
    =================================
    0x6e: v6e(0x395d517b) = CONST 
    0x73: v73 = EQ v6e(0x395d517b), v35
    0x11004c: v11004c(0x12184c) = CONST 
    0x11006c: JUMPI v11004c(0x12184c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x12224c]
    =================================
    0x79: v79(0x56de96db) = CONST 
    0x7e: v7e = EQ v79(0x56de96db), v35
    0x110a4c: v110a4c(0x12224c) = CONST 
    0x110a6c: JUMPI v110a4c(0x12224c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x122c4c]
    =================================
    0x84: v84(0x571fe016) = CONST 
    0x89: v89 = EQ v84(0x571fe016), v35
    0x11144c: v11144c(0x122c4c) = CONST 
    0x11146c: JUMPI v11144c(0x122c4c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x12364c]
    =================================
    0x8f: v8f(0x75b4d78c) = CONST 
    0x94: v94 = EQ v8f(0x75b4d78c), v35
    0x111e4c: v111e4c(0x12364c) = CONST 
    0x111e6c: JUMPI v111e4c(0x12364c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x12404c]
    =================================
    0x9a: v9a(0x78231978) = CONST 
    0x9f: v9f = EQ v9a(0x78231978), v35
    0x11284c: v11284c(0x12404c) = CONST 
    0x11286c: JUMPI v11284c(0x12404c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x124a4c]
    =================================
    0xa5: va5(0x79ba5097) = CONST 
    0xaa: vaa = EQ va5(0x79ba5097), v35
    0x11324c: v11324c(0x124a4c) = CONST 
    0x11326c: JUMPI v11324c(0x124a4c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x12544c]
    =================================
    0xb0: vb0(0x7f349329) = CONST 
    0xb5: vb5 = EQ vb0(0x7f349329), v35
    0x113c4c: v113c4c(0x12544c) = CONST 
    0x113c6c: JUMPI v113c4c(0x12544c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x125e4c]
    =================================
    0xbb: vbb(0x7ff9b596) = CONST 
    0xc0: vc0 = EQ vbb(0x7ff9b596), v35
    0x11464c: v11464c(0x125e4c) = CONST 
    0x11466c: JUMPI v11464c(0x125e4c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x12684c]
    =================================
    0xc6: vc6(0x80bf549a) = CONST 
    0xcb: vcb = EQ vc6(0x80bf549a), v35
    0x11504c: v11504c(0x12684c) = CONST 
    0x11506c: JUMPI v11504c(0x12684c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x12724c]
    =================================
    0xd1: vd1(0x8da5cb5b) = CONST 
    0xd6: vd6 = EQ vd1(0x8da5cb5b), v35
    0x115a4c: v115a4c(0x12724c) = CONST 
    0x115a6c: JUMPI v115a4c(0x12724c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x127c4c]
    =================================
    0xdc: vdc(0x91b7f5ed) = CONST 
    0xe1: ve1 = EQ vdc(0x91b7f5ed), v35
    0x11644c: v11644c(0x127c4c) = CONST 
    0x11646c: JUMPI v11644c(0x127c4c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x12864c]
    =================================
    0xe7: ve7(0x968ed600) = CONST 
    0xec: vec = EQ ve7(0x968ed600), v35
    0x116e4c: v116e4c(0x12864c) = CONST 
    0x116e6c: JUMPI v116e4c(0x12864c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x12904c]
    =================================
    0xf2: vf2(0x9d1b464a) = CONST 
    0xf7: vf7 = EQ vf2(0x9d1b464a), v35
    0x11784c: v11784c(0x12904c) = CONST 
    0x11786c: JUMPI v11784c(0x12904c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x129a4c]
    =================================
    0xfd: vfd(0xa720faa9) = CONST 
    0x102: v102 = EQ vfd(0xa720faa9), v35
    0x11824c: v11824c(0x129a4c) = CONST 
    0x11826c: JUMPI v11824c(0x129a4c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x12a44c]
    =================================
    0x108: v108(0xa99e0a81) = CONST 
    0x10d: v10d = EQ v108(0xa99e0a81), v35
    0x118c4c: v118c4c(0x12a44c) = CONST 
    0x118c6c: JUMPI v118c4c(0x12a44c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x12ae4c]
    =================================
    0x113: v113(0xc4811a0e) = CONST 
    0x118: v118 = EQ v113(0xc4811a0e), v35
    0x11964c: v11964c(0x12ae4c) = CONST 
    0x11966c: JUMPI v11964c(0x12ae4c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x12b84c]
    =================================
    0x11e: v11e(0xc4d66de8) = CONST 
    0x123: v123 = EQ v11e(0xc4d66de8), v35
    0x11a04c: v11a04c(0x12b84c) = CONST 
    0x11a06c: JUMPI v11a04c(0x12b84c), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x12c24c]
    =================================
    0x129: v129(0xe4f20fb2) = CONST 
    0x12e: v12e = EQ v129(0xe4f20fb2), v35
    0x11aa4c: v11aa4c(0x12c24c) = CONST 
    0x11aa6c: JUMPI v11aa4c(0x12c24c), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x12cc4c]
    =================================
    0x134: v134(0xea5c3204) = CONST 
    0x139: v139 = EQ v134(0xea5c3204), v35
    0x11b44c: v11b44c(0x12cc4c) = CONST 
    0x11b46c: JUMPI v11b44c(0x12cc4c), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x12d64c]
    =================================
    0x13f: v13f(0xf2fde38b) = CONST 
    0x144: v144 = EQ v13f(0xf2fde38b), v35
    0x11be4c: v11be4c(0x12d64c) = CONST 
    0x11be6c: JUMPI v11be4c(0x12d64c), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x12e04c]
    =================================
    0x14a: v14a(0xfc0c546a) = CONST 
    0x14f: v14f = EQ v14a(0xfc0c546a), v35
    0x11c84c: v11c84c(0x12e04c) = CONST 
    0x11c86c: JUMPI v11c84c(0x12e04c), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x11dc4c, 0x12ea4c]
    =================================
    0x155: v155(0xfcd3533c) = CONST 
    0x15a: v15a = EQ v155(0xfcd3533c), v35
    0x11d24c: v11d24c(0x12ea4c) = CONST 
    0x11d26c: JUMPI v11d24c(0x12ea4c), v15a

    Begin block 0x11dc4c
    prev=[0x0, 0x154], succ=[]
    =================================
    0x11dc6c: v11dc6c(0x15f) = CONST 
    0x11dc8c: CALLPRIVATE v11dc6c(0x15f)

    Begin block 0x12ea4c
    prev=[0x154], succ=[]
    =================================
    0x12ea6c: v12ea6c(0x7b6) = CONST 
    0x12ea8c: CALLPRIVATE v12ea6c(0x7b6)

    Begin block 0x12e04c
    prev=[0x149], succ=[]
    =================================
    0x12e06c: v12e06c(0x75f) = CONST 
    0x12e08c: CALLPRIVATE v12e06c(0x75f)

    Begin block 0x12d64c
    prev=[0x13e], succ=[]
    =================================
    0x12d66c: v12d66c(0x71c) = CONST 
    0x12d68c: CALLPRIVATE v12d66c(0x71c)

    Begin block 0x12cc4c
    prev=[0x133], succ=[]
    =================================
    0x12cc6c: v12cc6c(0x6f1) = CONST 
    0x12cc8c: CALLPRIVATE v12cc6c(0x6f1)

    Begin block 0x12c24c
    prev=[0x128], succ=[]
    =================================
    0x12c26c: v12c26c(0x6a4) = CONST 
    0x12c28c: CALLPRIVATE v12c26c(0x6a4)

    Begin block 0x12b84c
    prev=[0x11d], succ=[]
    =================================
    0x12b86c: v12b86c(0x661) = CONST 
    0x12b88c: CALLPRIVATE v12b86c(0x661)

    Begin block 0x12ae4c
    prev=[0x112], succ=[]
    =================================
    0x12ae6c: v12ae6c(0x636) = CONST 
    0x12ae8c: CALLPRIVATE v12ae6c(0x636)

    Begin block 0x12a44c
    prev=[0x107], succ=[]
    =================================
    0x12a46c: v12a46c(0x60b) = CONST 
    0x12a48c: CALLPRIVATE v12a46c(0x60b)

    Begin block 0x129a4c
    prev=[0xfc], succ=[]
    =================================
    0x129a6c: v129a6c(0x5e0) = CONST 
    0x129a8c: CALLPRIVATE v129a6c(0x5e0)

    Begin block 0x12904c
    prev=[0xf1], succ=[]
    =================================
    0x12906c: v12906c(0x5b5) = CONST 
    0x12908c: CALLPRIVATE v12906c(0x5b5)

    Begin block 0x12864c
    prev=[0xe6], succ=[]
    =================================
    0x12866c: v12866c(0x58a) = CONST 
    0x12868c: CALLPRIVATE v12866c(0x58a)

    Begin block 0x127c4c
    prev=[0xdb], succ=[]
    =================================
    0x127c6c: v127c6c(0x55d) = CONST 
    0x127c8c: CALLPRIVATE v127c6c(0x55d)

    Begin block 0x12724c
    prev=[0xd0], succ=[]
    =================================
    0x12726c: v12726c(0x506) = CONST 
    0x12728c: CALLPRIVATE v12726c(0x506)

    Begin block 0x12684c
    prev=[0xc5], succ=[]
    =================================
    0x12686c: v12686c(0x4db) = CONST 
    0x12688c: CALLPRIVATE v12686c(0x4db)

    Begin block 0x125e4c
    prev=[0xba], succ=[]
    =================================
    0x125e6c: v125e6c(0x4b0) = CONST 
    0x125e8c: CALLPRIVATE v125e6c(0x4b0)

    Begin block 0x12544c
    prev=[0xaf], succ=[]
    =================================
    0x12546c: v12546c(0x485) = CONST 
    0x12548c: CALLPRIVATE v12546c(0x485)

    Begin block 0x124a4c
    prev=[0xa4], succ=[]
    =================================
    0x124a6c: v124a6c(0x46e) = CONST 
    0x124a8c: CALLPRIVATE v124a6c(0x46e)

    Begin block 0x12404c
    prev=[0x99], succ=[]
    =================================
    0x12406c: v12406c(0x443) = CONST 
    0x12408c: CALLPRIVATE v12406c(0x443)

    Begin block 0x12364c
    prev=[0x8e], succ=[]
    =================================
    0x12366c: v12366c(0x418) = CONST 
    0x12368c: CALLPRIVATE v12366c(0x418)

    Begin block 0x122c4c
    prev=[0x83], succ=[]
    =================================
    0x122c6c: v122c6c(0x3ed) = CONST 
    0x122c8c: CALLPRIVATE v122c6c(0x3ed)

    Begin block 0x12224c
    prev=[0x78], succ=[]
    =================================
    0x12226c: v12226c(0x3bd) = CONST 
    0x12228c: CALLPRIVATE v12226c(0x3bd)

    Begin block 0x12184c
    prev=[0x6d], succ=[]
    =================================
    0x12186c: v12186c(0x383) = CONST 
    0x12188c: CALLPRIVATE v12186c(0x383)

    Begin block 0x120e4c
    prev=[0x62], succ=[]
    =================================
    0x120e6c: v120e6c(0x32c) = CONST 
    0x120e8c: CALLPRIVATE v120e6c(0x32c)

    Begin block 0x12044c
    prev=[0x57], succ=[]
    =================================
    0x12046c: v12046c(0x301) = CONST 
    0x12048c: CALLPRIVATE v12046c(0x301)

    Begin block 0x11fa4c
    prev=[0x4c], succ=[]
    =================================
    0x11fa6c: v11fa6c(0x2aa) = CONST 
    0x11fa8c: CALLPRIVATE v11fa6c(0x2aa)

    Begin block 0x11f04c
    prev=[0x41], succ=[]
    =================================
    0x11f06c: v11f06c(0x271) = CONST 
    0x11f08c: CALLPRIVATE v11f06c(0x271)

    Begin block 0x11e64c
    prev=[0xd], succ=[]
    =================================
    0x11e66c: v11e66c(0x244) = CONST 
    0x11e68c: CALLPRIVATE v11e66c(0x244)

}

function 0x1552(v1552arg0, v1552arg1) private {
    Begin block 0x1552
    prev=[], succ=[0x15ab, 0x15af]
    =================================
    0x1553: v1553(0x1) = CONST 
    0x1555: v1555(0x0) = CONST 
    0x1558: v1558 = SLOAD v1553(0x1)
    0x155a: v155a(0x100) = CONST 
    0x155d: v155d(0x1) = EXP v155a(0x100), v1555(0x0)
    0x155f: v155f = DIV v1558, v155d(0x1)
    0x1560: v1560(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1575: v1575 = AND v1560(0xffffffffffffffffffffffffffffffffffffffff), v155f
    0x1577: v1577(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158c: v158c = AND v1577(0xffffffffffffffffffffffffffffffffffffffff), v1575
    0x158d: v158d = CALLER 
    0x158e: v158e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a3: v15a3 = AND v158e(0xffffffffffffffffffffffffffffffffffffffff), v158d
    0x15a4: v15a4 = EQ v15a3, v158c
    0x15a5: v15a5 = ISZERO v15a4
    0x15a6: v15a6 = ISZERO v15a5
    0x15a7: v15a7(0x15af) = CONST 
    0x15aa: JUMPI v15a7(0x15af), v15a6

    Begin block 0x15ab
    prev=[0x1552], succ=[]
    =================================
    0x15ab: v15ab(0x0) = CONST 
    0x15ae: REVERT v15ab(0x0), v15ab(0x0)

    Begin block 0x15af
    prev=[0x1552], succ=[0x15bc, 0x15bd]
    =================================
    0x15b0: v15b0(0x0) = CONST 
    0x15b3: v15b3(0x9) = CONST 
    0x15b6: v15b6(0x0) = GT v15b0(0x0), v15b3(0x9)
    0x15b7: v15b7(0x1) = ISZERO v15b6(0x0)
    0x15b8: v15b8(0x15bd) = CONST 
    0x15bb: JUMPI v15b8(0x15bd), v15b7(0x1)

    Begin block 0x15bc
    prev=[0x15af], succ=[]
    =================================
    0x15bc: THROW 

    Begin block 0x15bd
    prev=[0x15af], succ=[0x15d7, 0x15d8]
    =================================
    0x15be: v15be(0x2) = CONST 
    0x15c0: v15c0(0x14) = CONST 
    0x15c3: v15c3 = SLOAD v15be(0x2)
    0x15c5: v15c5(0x100) = CONST 
    0x15c8: v15c8(0x10000000000000000000000000000000000000000) = EXP v15c5(0x100), v15c0(0x14)
    0x15ca: v15ca = DIV v15c3, v15c8(0x10000000000000000000000000000000000000000)
    0x15cb: v15cb(0xff) = CONST 
    0x15cd: v15cd = AND v15cb(0xff), v15ca
    0x15ce: v15ce(0x9) = CONST 
    0x15d1: v15d1 = GT v15cd, v15ce(0x9)
    0x15d2: v15d2 = ISZERO v15d1
    0x15d3: v15d3(0x15d8) = CONST 
    0x15d6: JUMPI v15d3(0x15d8), v15d2

    Begin block 0x15d7
    prev=[0x15bd], succ=[]
    =================================
    0x15d7: THROW 

    Begin block 0x15d8
    prev=[0x15bd], succ=[0x15e0, 0x15e4]
    =================================
    0x15d9: v15d9 = EQ v15cd, v15b0(0x0)
    0x15da: v15da = ISZERO v15d9
    0x15db: v15db = ISZERO v15da
    0x15dc: v15dc(0x15e4) = CONST 
    0x15df: JUMPI v15dc(0x15e4), v15db

    Begin block 0x15e0
    prev=[0x15d8], succ=[]
    =================================
    0x15e0: v15e0(0x0) = CONST 
    0x15e3: REVERT v15e0(0x0), v15e0(0x0)

    Begin block 0x15e4
    prev=[0x15d8], succ=[0x161c, 0x1620]
    =================================
    0x15e5: v15e5(0x0) = CONST 
    0x15e7: v15e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15fc: v15fc(0x0) = AND v15e7(0xffffffffffffffffffffffffffffffffffffffff), v15e5(0x0)
    0x15fe: v15fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1613: v1613 = AND v15fe(0xffffffffffffffffffffffffffffffffffffffff), v1552arg0
    0x1614: v1614 = EQ v1613, v15fc(0x0)
    0x1615: v1615 = ISZERO v1614
    0x1616: v1616 = ISZERO v1615
    0x1617: v1617 = ISZERO v1616
    0x1618: v1618(0x1620) = CONST 
    0x161b: JUMPI v1618(0x1620), v1617

    Begin block 0x161c
    prev=[0x15e4], succ=[]
    =================================
    0x161c: v161c(0x0) = CONST 
    0x161f: REVERT v161c(0x0), v161c(0x0)

    Begin block 0x1620
    prev=[0x15e4], succ=[0x1698]
    =================================
    0x1622: v1622(0x3) = CONST 
    0x1624: v1624(0x0) = CONST 
    0x1626: v1626(0x100) = CONST 
    0x1629: v1629(0x1) = EXP v1626(0x100), v1624(0x0)
    0x162b: v162b = SLOAD v1622(0x3)
    0x162d: v162d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1642: v1642(0xffffffffffffffffffffffffffffffffffffffff) = MUL v162d(0xffffffffffffffffffffffffffffffffffffffff), v1629(0x1)
    0x1643: v1643(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1642(0xffffffffffffffffffffffffffffffffffffffff)
    0x1644: v1644 = AND v1643(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v162b
    0x1647: v1647(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x165c: v165c = AND v1647(0xffffffffffffffffffffffffffffffffffffffff), v1552arg0
    0x165d: v165d = MUL v165c, v1629(0x1)
    0x165e: v165e = OR v165d, v1644
    0x1660: SSTORE v1622(0x3), v165e
    0x1662: v1662(0x6) = CONST 
    0x1664: v1664 = SLOAD v1662(0x6)
    0x1665: v1665(0x8) = CONST 
    0x1669: SSTORE v1665(0x8), v1664
    0x166b: v166b(0x1698) = CONST 
    0x166e: v166e(0xb) = CONST 
    0x1670: v1670(0x0) = CONST 
    0x1673: v1673 = SLOAD v166e(0xb)
    0x1675: v1675(0x100) = CONST 
    0x1678: v1678(0x1) = EXP v1675(0x100), v1670(0x0)
    0x167a: v167a = DIV v1673, v1678(0x1)
    0x167b: v167b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1690: v1690 = AND v167b(0xffffffffffffffffffffffffffffffffffffffff), v167a
    0x1691: v1691(0xc) = CONST 
    0x1693: v1693 = SLOAD v1691(0xc)
    0x1694: v1694(0x1bac) = CONST 
    0x1697: CALLPRIVATE v1694(0x1bac), v1693, v1690, v166b(0x1698)

    Begin block 0x1698
    prev=[0x1620], succ=[]
    =================================
    0x169c: RETURNPRIVATE v1552arg1

}

function fallback()() public {
    Begin block 0x15f
    prev=[], succ=[0x16b, 0x16c]
    =================================
    0x160: v160(0x2) = CONST 
    0x162: v162(0x9) = CONST 
    0x165: v165(0x0) = GT v160(0x2), v162(0x9)
    0x166: v166(0x1) = ISZERO v165(0x0)
    0x167: v167(0x16c) = CONST 
    0x16a: JUMPI v167(0x16c), v166(0x1)

    Begin block 0x16b
    prev=[0x15f], succ=[]
    =================================
    0x16b: THROW 

    Begin block 0x16c
    prev=[0x15f], succ=[0x186, 0x187]
    =================================
    0x16d: v16d(0x2) = CONST 
    0x16f: v16f(0x14) = CONST 
    0x172: v172 = SLOAD v16d(0x2)
    0x174: v174(0x100) = CONST 
    0x177: v177(0x10000000000000000000000000000000000000000) = EXP v174(0x100), v16f(0x14)
    0x179: v179 = DIV v172, v177(0x10000000000000000000000000000000000000000)
    0x17a: v17a(0xff) = CONST 
    0x17c: v17c = AND v17a(0xff), v179
    0x17d: v17d(0x9) = CONST 
    0x180: v180 = GT v17c, v17d(0x9)
    0x181: v181 = ISZERO v180
    0x182: v182(0x187) = CONST 
    0x185: JUMPI v182(0x187), v181

    Begin block 0x186
    prev=[0x16c], succ=[]
    =================================
    0x186: THROW 

    Begin block 0x187
    prev=[0x16c], succ=[0x18e, 0x1b8]
    =================================
    0x188: v188 = EQ v17c, v160(0x2)
    0x18a: v18a(0x1b8) = CONST 
    0x18d: JUMPI v18a(0x1b8), v188

    Begin block 0x18e
    prev=[0x187], succ=[0x19a, 0x19b]
    =================================
    0x18f: v18f(0x4) = CONST 
    0x191: v191(0x9) = CONST 
    0x194: v194(0x0) = GT v18f(0x4), v191(0x9)
    0x195: v195(0x1) = ISZERO v194(0x0)
    0x196: v196(0x19b) = CONST 
    0x199: JUMPI v196(0x19b), v195(0x1)

    Begin block 0x19a
    prev=[0x18e], succ=[]
    =================================
    0x19a: THROW 

    Begin block 0x19b
    prev=[0x18e], succ=[0x1b5, 0x1b6]
    =================================
    0x19c: v19c(0x2) = CONST 
    0x19e: v19e(0x14) = CONST 
    0x1a1: v1a1 = SLOAD v19c(0x2)
    0x1a3: v1a3(0x100) = CONST 
    0x1a6: v1a6(0x10000000000000000000000000000000000000000) = EXP v1a3(0x100), v19e(0x14)
    0x1a8: v1a8 = DIV v1a1, v1a6(0x10000000000000000000000000000000000000000)
    0x1a9: v1a9(0xff) = CONST 
    0x1ab: v1ab = AND v1a9(0xff), v1a8
    0x1ac: v1ac(0x9) = CONST 
    0x1af: v1af = GT v1ab, v1ac(0x9)
    0x1b0: v1b0 = ISZERO v1af
    0x1b1: v1b1(0x1b6) = CONST 
    0x1b4: JUMPI v1b1(0x1b6), v1b0

    Begin block 0x1b5
    prev=[0x19b], succ=[]
    =================================
    0x1b5: THROW 

    Begin block 0x1b6
    prev=[0x19b], succ=[0x1b8]
    =================================
    0x1b7: v1b7 = EQ v1ab, v18f(0x4)
    0x3be4: v3be4(0x1b8) = CONST 
    0x3c04: JUMP v3be4(0x1b8)

    Begin block 0x1b8
    prev=[0x187, 0x1b6], succ=[0x1be, 0x1e8]
    =================================
    0x1b8_0x0: v1b8_0 = PHI v188, v1b7
    0x1ba: v1ba(0x1e8) = CONST 
    0x1bd: JUMPI v1ba(0x1e8), v1b8_0

    Begin block 0x1be
    prev=[0x1b8], succ=[0x1ca, 0x1cb]
    =================================
    0x1bf: v1bf(0x5) = CONST 
    0x1c1: v1c1(0x9) = CONST 
    0x1c4: v1c4(0x0) = GT v1bf(0x5), v1c1(0x9)
    0x1c5: v1c5(0x1) = ISZERO v1c4(0x0)
    0x1c6: v1c6(0x1cb) = CONST 
    0x1c9: JUMPI v1c6(0x1cb), v1c5(0x1)

    Begin block 0x1ca
    prev=[0x1be], succ=[]
    =================================
    0x1ca: THROW 

    Begin block 0x1cb
    prev=[0x1be], succ=[0x1e5, 0x1e6]
    =================================
    0x1cc: v1cc(0x2) = CONST 
    0x1ce: v1ce(0x14) = CONST 
    0x1d1: v1d1 = SLOAD v1cc(0x2)
    0x1d3: v1d3(0x100) = CONST 
    0x1d6: v1d6(0x10000000000000000000000000000000000000000) = EXP v1d3(0x100), v1ce(0x14)
    0x1d8: v1d8 = DIV v1d1, v1d6(0x10000000000000000000000000000000000000000)
    0x1d9: v1d9(0xff) = CONST 
    0x1db: v1db = AND v1d9(0xff), v1d8
    0x1dc: v1dc(0x9) = CONST 
    0x1df: v1df = GT v1db, v1dc(0x9)
    0x1e0: v1e0 = ISZERO v1df
    0x1e1: v1e1(0x1e6) = CONST 
    0x1e4: JUMPI v1e1(0x1e6), v1e0

    Begin block 0x1e5
    prev=[0x1cb], succ=[]
    =================================
    0x1e5: THROW 

    Begin block 0x1e6
    prev=[0x1cb], succ=[0x1e8]
    =================================
    0x1e7: v1e7 = EQ v1db, v1bf(0x5)
    0x45e4: v45e4(0x1e8) = CONST 
    0x4604: JUMP v45e4(0x1e8)

    Begin block 0x1e8
    prev=[0x1b8, 0x1e6], succ=[0x1ee, 0x218]
    =================================
    0x1e8_0x0: v1e8_0 = PHI v188, v1b7, v1e7
    0x1ea: v1ea(0x218) = CONST 
    0x1ed: JUMPI v1ea(0x218), v1e8_0

    Begin block 0x1ee
    prev=[0x1e8], succ=[0x1fa, 0x1fb]
    =================================
    0x1ef: v1ef(0x6) = CONST 
    0x1f1: v1f1(0x9) = CONST 
    0x1f4: v1f4(0x0) = GT v1ef(0x6), v1f1(0x9)
    0x1f5: v1f5(0x1) = ISZERO v1f4(0x0)
    0x1f6: v1f6(0x1fb) = CONST 
    0x1f9: JUMPI v1f6(0x1fb), v1f5(0x1)

    Begin block 0x1fa
    prev=[0x1ee], succ=[]
    =================================
    0x1fa: THROW 

    Begin block 0x1fb
    prev=[0x1ee], succ=[0x215, 0x216]
    =================================
    0x1fc: v1fc(0x2) = CONST 
    0x1fe: v1fe(0x14) = CONST 
    0x201: v201 = SLOAD v1fc(0x2)
    0x203: v203(0x100) = CONST 
    0x206: v206(0x10000000000000000000000000000000000000000) = EXP v203(0x100), v1fe(0x14)
    0x208: v208 = DIV v201, v206(0x10000000000000000000000000000000000000000)
    0x209: v209(0xff) = CONST 
    0x20b: v20b = AND v209(0xff), v208
    0x20c: v20c(0x9) = CONST 
    0x20f: v20f = GT v20b, v20c(0x9)
    0x210: v210 = ISZERO v20f
    0x211: v211(0x216) = CONST 
    0x214: JUMPI v211(0x216), v210

    Begin block 0x215
    prev=[0x1fb], succ=[]
    =================================
    0x215: THROW 

    Begin block 0x216
    prev=[0x1fb], succ=[0x218]
    =================================
    0x217: v217 = EQ v20b, v1ef(0x6)
    0x4fe4: v4fe4(0x218) = CONST 
    0x5004: JUMP v4fe4(0x218)

    Begin block 0x218
    prev=[0x1e8, 0x216], succ=[0x21f, 0x223]
    =================================
    0x218_0x0: v218_0 = PHI v188, v1b7, v1e7, v217
    0x219: v219 = ISZERO v218_0
    0x21a: v21a = ISZERO v219
    0x21b: v21b(0x223) = CONST 
    0x21e: JUMPI v21b(0x223), v21a

    Begin block 0x21f
    prev=[0x218], succ=[]
    =================================
    0x21f: v21f(0x0) = CONST 
    0x222: REVERT v21f(0x0), v21f(0x0)

    Begin block 0x223
    prev=[0x218], succ=[0x236, 0x23a]
    =================================
    0x224: v224(0x2c68af0bb140000) = CONST 
    0x22d: v22d = CALLVALUE 
    0x22e: v22e = LT v22d, v224(0x2c68af0bb140000)
    0x22f: v22f = ISZERO v22e
    0x230: v230 = ISZERO v22f
    0x231: v231 = ISZERO v230
    0x232: v232(0x23a) = CONST 
    0x235: JUMPI v232(0x23a), v231

    Begin block 0x236
    prev=[0x223], succ=[]
    =================================
    0x236: v236(0x0) = CONST 
    0x239: REVERT v236(0x0), v236(0x0)

    Begin block 0x23a
    prev=[0x223], succ=[0x803]
    =================================
    0x23b: v23b(0x242) = CONST 
    0x23e: v23e(0x803) = CONST 
    0x241: JUMP v23e(0x803)

    Begin block 0x803
    prev=[0x23a], succ=[0x812, 0x816]
    =================================
    0x804: v804(0x0) = CONST 
    0x807: v807(0x0) = CONST 
    0x809: v809 = CALLVALUE 
    0x80a: v80a = EQ v809, v807(0x0)
    0x80b: v80b = ISZERO v80a
    0x80c: v80c = ISZERO v80b
    0x80d: v80d = ISZERO v80c
    0x80e: v80e(0x816) = CONST 
    0x811: JUMPI v80e(0x816), v80d

    Begin block 0x812
    prev=[0x803], succ=[]
    =================================
    0x812: v812(0x0) = CONST 
    0x815: REVERT v812(0x0), v812(0x0)

    Begin block 0x816
    prev=[0x803], succ=[0x837]
    =================================
    0x817: v817(0x845) = CONST 
    0x81a: v81a(0x8) = CONST 
    0x81c: v81c = SLOAD v81a(0x8)
    0x81d: v81d(0x837) = CONST 
    0x820: v820(0xde0b6b3a7640000) = CONST 
    0x829: v829 = CALLVALUE 
    0x82a: v82a(0x19de) = CONST 
    0x830: v830(0xffffffff) = CONST 
    0x835: v835(0x19de) = AND v830(0xffffffff), v82a(0x19de)
    0x836: v836_0 = CALLPRIVATE v835(0x19de), v820(0xde0b6b3a7640000), v829, v81d(0x837)

    Begin block 0x837
    prev=[0x816], succ=[0x845]
    =================================
    0x838: v838(0x1a11) = CONST 
    0x83e: v83e(0xffffffff) = CONST 
    0x843: v843(0x1a11) = AND v83e(0xffffffff), v838(0x1a11)
    0x844: v844_0 = CALLPRIVATE v843(0x1a11), v81c, v836_0, v817(0x845)

    Begin block 0x845
    prev=[0x837], succ=[0x868]
    =================================
    0x848: v848(0xc685fa11e01ec6f0000000) = CONST 
    0x854: v854(0x868) = CONST 
    0x858: v858(0x4) = CONST 
    0x85a: v85a = SLOAD v858(0x4)
    0x85b: v85b(0x1a2c) = CONST 
    0x861: v861(0xffffffff) = CONST 
    0x866: v866(0x1a2c) = AND v861(0xffffffff), v85b(0x1a2c)
    0x867: v867_0 = CALLPRIVATE v866(0x1a2c), v844_0, v85a, v854(0x868)

    Begin block 0x868
    prev=[0x845], succ=[0x871, 0x875]
    =================================
    0x869: v869 = GT v867_0, v848(0xc685fa11e01ec6f0000000)
    0x86a: v86a = ISZERO v869
    0x86b: v86b = ISZERO v86a
    0x86c: v86c = ISZERO v86b
    0x86d: v86d(0x875) = CONST 
    0x870: JUMPI v86d(0x875), v86c

    Begin block 0x871
    prev=[0x868], succ=[]
    =================================
    0x871: v871(0x0) = CONST 
    0x874: REVERT v871(0x0), v871(0x0)

    Begin block 0x875
    prev=[0x868], succ=[0x890]
    =================================
    0x876: v876(0x89e) = CONST 
    0x879: v879(0x12) = CONST 
    0x87b: v87b = SLOAD v879(0x12)
    0x87c: v87c(0x890) = CONST 
    0x87f: v87f(0x7) = CONST 
    0x881: v881 = SLOAD v87f(0x7)
    0x883: v883(0x19de) = CONST 
    0x889: v889(0xffffffff) = CONST 
    0x88e: v88e(0x19de) = AND v889(0xffffffff), v883(0x19de)
    0x88f: v88f_0 = CALLPRIVATE v88e(0x19de), v881, v844_0, v87c(0x890)

    Begin block 0x890
    prev=[0x875], succ=[0x89e]
    =================================
    0x891: v891(0x1a11) = CONST 
    0x897: v897(0xffffffff) = CONST 
    0x89c: v89c(0x1a11) = AND v897(0xffffffff), v891(0x1a11)
    0x89d: v89d_0 = CALLPRIVATE v89c(0x1a11), v87b, v88f_0, v876(0x89e)

    Begin block 0x89e
    prev=[0x890], succ=[0x8b3]
    =================================
    0x8a1: v8a1(0x8b3) = CONST 
    0x8a6: v8a6(0x1a2c) = CONST 
    0x8ac: v8ac(0xffffffff) = CONST 
    0x8b1: v8b1(0x1a2c) = AND v8ac(0xffffffff), v8a6(0x1a2c)
    0x8b2: v8b2_0 = CALLPRIVATE v8b1(0x1a2c), v89d_0, v844_0, v8a1(0x8b3)

    Begin block 0x8b3
    prev=[0x89e], succ=[0x8be]
    =================================
    0x8b6: v8b6(0x8be) = CONST 
    0x8ba: v8ba(0x1a4a) = CONST 
    0x8bd: CALLPRIVATE v8ba(0x1a4a), v8b2_0, v8b6(0x8be)

    Begin block 0x8be
    prev=[0x8b3], succ=[0x8d3]
    =================================
    0x8bf: v8bf(0x8d3) = CONST 
    0x8c3: v8c3(0x4) = CONST 
    0x8c5: v8c5 = SLOAD v8c3(0x4)
    0x8c6: v8c6(0x1a2c) = CONST 
    0x8cc: v8cc(0xffffffff) = CONST 
    0x8d1: v8d1(0x1a2c) = AND v8cc(0xffffffff), v8c6(0x1a2c)
    0x8d2: v8d2_0 = CALLPRIVATE v8d1(0x1a2c), v8b2_0, v8c5, v8bf(0x8d3)

    Begin block 0x8d3
    prev=[0x8be], succ=[0x92b]
    =================================
    0x8d4: v8d4(0x4) = CONST 
    0x8d8: SSTORE v8d4(0x4), v8d2_0
    0x8da: v8da(0x92b) = CONST 
    0x8dd: v8dd = CALLVALUE 
    0x8de: v8de(0xa) = CONST 
    0x8e0: v8e0(0x0) = CONST 
    0x8e2: v8e2 = CALLER 
    0x8e3: v8e3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f8: v8f8 = AND v8e3(0xffffffffffffffffffffffffffffffffffffffff), v8e2
    0x8f9: v8f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90e: v90e = AND v8f9(0xffffffffffffffffffffffffffffffffffffffff), v8f8
    0x910: MSTORE v8e0(0x0), v90e
    0x911: v911(0x20) = CONST 
    0x913: v913(0x20) = ADD v911(0x20), v8e0(0x0)
    0x916: MSTORE v913(0x20), v8de(0xa)
    0x917: v917(0x20) = CONST 
    0x919: v919(0x40) = ADD v917(0x20), v913(0x20)
    0x91a: v91a(0x0) = CONST 
    0x91c: v91c = SHA3 v91a(0x0), v919(0x40)
    0x91d: v91d = SLOAD v91c
    0x91e: v91e(0x1a2c) = CONST 
    0x924: v924(0xffffffff) = CONST 
    0x929: v929(0x1a2c) = AND v924(0xffffffff), v91e(0x1a2c)
    0x92a: v92a_0 = CALLPRIVATE v929(0x1a2c), v8dd, v91d, v8da(0x92b)

    Begin block 0x92b
    prev=[0x8d3], succ=[0x983]
    =================================
    0x92c: v92c(0xa) = CONST 
    0x92e: v92e(0x0) = CONST 
    0x930: v930 = CALLER 
    0x931: v931(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x946: v946 = AND v931(0xffffffffffffffffffffffffffffffffffffffff), v930
    0x947: v947(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95c: v95c = AND v947(0xffffffffffffffffffffffffffffffffffffffff), v946
    0x95e: MSTORE v92e(0x0), v95c
    0x95f: v95f(0x20) = CONST 
    0x961: v961(0x20) = ADD v95f(0x20), v92e(0x0)
    0x964: MSTORE v961(0x20), v92c(0xa)
    0x965: v965(0x20) = CONST 
    0x967: v967(0x40) = ADD v965(0x20), v961(0x20)
    0x968: v968(0x0) = CONST 
    0x96a: v96a = SHA3 v968(0x0), v967(0x40)
    0x96d: SSTORE v96a, v92a_0
    0x96f: v96f(0x983) = CONST 
    0x972: v972 = CALLVALUE 
    0x973: v973(0x5) = CONST 
    0x975: v975 = SLOAD v973(0x5)
    0x976: v976(0x1a2c) = CONST 
    0x97c: v97c(0xffffffff) = CONST 
    0x981: v981(0x1a2c) = AND v97c(0xffffffff), v976(0x1a2c)
    0x982: v982_0 = CALLPRIVATE v981(0x1a2c), v972, v975, v96f(0x983)

    Begin block 0x983
    prev=[0x92b], succ=[0x993]
    =================================
    0x984: v984(0x5) = CONST 
    0x988: SSTORE v984(0x5), v982_0
    0x98a: v98a(0x993) = CONST 
    0x98d: v98d = CALLER 
    0x98f: v98f(0x1bac) = CONST 
    0x992: CALLPRIVATE v98f(0x1bac), v8b2_0, v98d, v98a(0x993)

    Begin block 0x993
    prev=[0x983], succ=[0x9f2, 0x9fb]
    =================================
    0x994: v994(0x9) = CONST 
    0x996: v996(0x0) = CONST 
    0x999: v999 = SLOAD v994(0x9)
    0x99b: v99b(0x100) = CONST 
    0x99e: v99e(0x1) = EXP v99b(0x100), v996(0x0)
    0x9a0: v9a0 = DIV v999, v99e(0x1)
    0x9a1: v9a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b6: v9b6 = AND v9a1(0xffffffffffffffffffffffffffffffffffffffff), v9a0
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v9b6
    0x9cd: v9cd(0x8fc) = CONST 
    0x9d0: v9d0 = CALLVALUE 
    0x9d3: v9d3 = ISZERO v9d0
    0x9d4: v9d4 = MUL v9d3, v9cd(0x8fc)
    0x9d6: v9d6(0x40) = CONST 
    0x9d8: v9d8 = MLOAD v9d6(0x40)
    0x9d9: v9d9(0x0) = CONST 
    0x9db: v9db(0x40) = CONST 
    0x9dd: v9dd = MLOAD v9db(0x40)
    0x9e0: v9e0 = SUB v9d8, v9dd
    0x9e5: v9e5 = CALL v9d4, v9cc, v9d0, v9dd, v9e0, v9dd, v9d9(0x0)
    0x9eb: v9eb = ISZERO v9e5
    0x9ed: v9ed = ISZERO v9eb
    0x9ee: v9ee(0x9fb) = CONST 
    0x9f1: JUMPI v9ee(0x9fb), v9ed

    Begin block 0x9f2
    prev=[0x993], succ=[]
    =================================
    0x9f2: v9f2 = RETURNDATASIZE 
    0x9f3: v9f3(0x0) = CONST 
    0x9f6: RETURNDATACOPY v9f3(0x0), v9f3(0x0), v9f2
    0x9f7: v9f7 = RETURNDATASIZE 
    0x9f8: v9f8(0x0) = CONST 
    0x9fa: REVERT v9f8(0x0), v9f7

    Begin block 0x9fb
    prev=[0x993], succ=[0x242]
    =================================
    0x9fd: v9fd = CALLER 
    0x9fe: v9fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa13: va13 = AND v9fe(0xffffffffffffffffffffffffffffffffffffffff), v9fd
    0xa14: va14(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2) = CONST 
    0xa36: va36(0x40) = CONST 
    0xa38: va38 = MLOAD va36(0x40)
    0xa3c: MSTORE va38, v8b2_0
    0xa3d: va3d(0x20) = CONST 
    0xa3f: va3f = ADD va3d(0x20), va38
    0xa43: va43(0x40) = CONST 
    0xa45: va45 = MLOAD va43(0x40)
    0xa48: va48 = SUB va3f, va45
    0xa4a: LOG2 va45, va48, va14(0x69ca02dd4edd7bf0a4abb9ed3b7af3f14778db5d61921c7dc7cd545266326de2), va13
    0xa4d: JUMP v23b(0x242)

    Begin block 0x242
    prev=[0x9fb], succ=[]
    =================================
    0x243: STOP 

}

function 0x169d(v169darg0, v169darg1, v169darg2) private {
    Begin block 0x169d
    prev=[], succ=[0x16f6, 0x16fa]
    =================================
    0x169e: v169e(0x1) = CONST 
    0x16a0: v16a0(0x0) = CONST 
    0x16a3: v16a3 = SLOAD v169e(0x1)
    0x16a5: v16a5(0x100) = CONST 
    0x16a8: v16a8(0x1) = EXP v16a5(0x100), v16a0(0x0)
    0x16aa: v16aa = DIV v16a3, v16a8(0x1)
    0x16ab: v16ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16c0: v16c0 = AND v16ab(0xffffffffffffffffffffffffffffffffffffffff), v16aa
    0x16c2: v16c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d7: v16d7 = AND v16c2(0xffffffffffffffffffffffffffffffffffffffff), v16c0
    0x16d8: v16d8 = CALLER 
    0x16d9: v16d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ee: v16ee = AND v16d9(0xffffffffffffffffffffffffffffffffffffffff), v16d8
    0x16ef: v16ef = EQ v16ee, v16d7
    0x16f0: v16f0 = ISZERO v16ef
    0x16f1: v16f1 = ISZERO v16f0
    0x16f2: v16f2(0x16fa) = CONST 
    0x16f5: JUMPI v16f2(0x16fa), v16f1

    Begin block 0x16f6
    prev=[0x169d], succ=[]
    =================================
    0x16f6: v16f6(0x0) = CONST 
    0x16f9: REVERT v16f6(0x0), v16f6(0x0)

    Begin block 0x16fa
    prev=[0x169d], succ=[0x1707, 0x1708]
    =================================
    0x16fb: v16fb(0x1) = CONST 
    0x16fe: v16fe(0x9) = CONST 
    0x1701: v1701(0x0) = GT v16fb(0x1), v16fe(0x9)
    0x1702: v1702(0x1) = ISZERO v1701(0x0)
    0x1703: v1703(0x1708) = CONST 
    0x1706: JUMPI v1703(0x1708), v1702(0x1)

    Begin block 0x1707
    prev=[0x16fa], succ=[]
    =================================
    0x1707: THROW 

    Begin block 0x1708
    prev=[0x16fa], succ=[0x1722, 0x1723]
    =================================
    0x1709: v1709(0x2) = CONST 
    0x170b: v170b(0x14) = CONST 
    0x170e: v170e = SLOAD v1709(0x2)
    0x1710: v1710(0x100) = CONST 
    0x1713: v1713(0x10000000000000000000000000000000000000000) = EXP v1710(0x100), v170b(0x14)
    0x1715: v1715 = DIV v170e, v1713(0x10000000000000000000000000000000000000000)
    0x1716: v1716(0xff) = CONST 
    0x1718: v1718 = AND v1716(0xff), v1715
    0x1719: v1719(0x9) = CONST 
    0x171c: v171c = GT v1718, v1719(0x9)
    0x171d: v171d = ISZERO v171c
    0x171e: v171e(0x1723) = CONST 
    0x1721: JUMPI v171e(0x1723), v171d

    Begin block 0x1722
    prev=[0x1708], succ=[]
    =================================
    0x1722: THROW 

    Begin block 0x1723
    prev=[0x1708], succ=[0x172b, 0x172f]
    =================================
    0x1724: v1724 = EQ v1718, v16fb(0x1)
    0x1725: v1725 = ISZERO v1724
    0x1726: v1726 = ISZERO v1725
    0x1727: v1727(0x172f) = CONST 
    0x172a: JUMPI v1727(0x172f), v1726

    Begin block 0x172b
    prev=[0x1723], succ=[]
    =================================
    0x172b: v172b(0x0) = CONST 
    0x172e: REVERT v172b(0x0), v172b(0x0)

    Begin block 0x172f
    prev=[0x1723], succ=[0x1750]
    =================================
    0x1730: v1730(0xc685fa11e01ec6f0000000) = CONST 
    0x173c: v173c(0x1750) = CONST 
    0x1740: v1740(0x4) = CONST 
    0x1742: v1742 = SLOAD v1740(0x4)
    0x1743: v1743(0x1a2c) = CONST 
    0x1749: v1749(0xffffffff) = CONST 
    0x174e: v174e(0x1a2c) = AND v1749(0xffffffff), v1743(0x1a2c)
    0x174f: v174f_0 = CALLPRIVATE v174e(0x1a2c), v169darg0, v1742, v173c(0x1750)

    Begin block 0x1750
    prev=[0x172f], succ=[0x1759, 0x175d]
    =================================
    0x1751: v1751 = GT v174f_0, v1730(0xc685fa11e01ec6f0000000)
    0x1752: v1752 = ISZERO v1751
    0x1753: v1753 = ISZERO v1752
    0x1754: v1754 = ISZERO v1753
    0x1755: v1755(0x175d) = CONST 
    0x1758: JUMPI v1755(0x175d), v1754

    Begin block 0x1759
    prev=[0x1750], succ=[]
    =================================
    0x1759: v1759(0x0) = CONST 
    0x175c: REVERT v1759(0x0), v1759(0x0)

    Begin block 0x175d
    prev=[0x1750], succ=[0x1772]
    =================================
    0x175e: v175e(0x1772) = CONST 
    0x1762: v1762(0x4) = CONST 
    0x1764: v1764 = SLOAD v1762(0x4)
    0x1765: v1765(0x1a2c) = CONST 
    0x176b: v176b(0xffffffff) = CONST 
    0x1770: v1770(0x1a2c) = AND v176b(0xffffffff), v1765(0x1a2c)
    0x1771: v1771_0 = CALLPRIVATE v1770(0x1a2c), v169darg0, v1764, v175e(0x1772)

    Begin block 0x1772
    prev=[0x175d], succ=[0x1782]
    =================================
    0x1773: v1773(0x4) = CONST 
    0x1777: SSTORE v1773(0x4), v1771_0
    0x1779: v1779(0x1782) = CONST 
    0x177e: v177e(0x1bac) = CONST 
    0x1781: CALLPRIVATE v177e(0x1bac), v169darg0, v169darg1, v1779(0x1782)

    Begin block 0x1782
    prev=[0x1772], succ=[]
    =================================
    0x1787: RETURNPRIVATE v169darg2

}

function 0x19de(v19dearg0, v19dearg1, v19dearg2) private {
    Begin block 0x19de
    prev=[], succ=[0x19f0, 0x19ff]
    =================================
    0x19df: v19df(0x0) = CONST 
    0x19e4: v19e4 = MUL v19dearg1, v19dearg0
    0x19e7: v19e7(0x0) = CONST 
    0x19ea: v19ea = EQ v19dearg1, v19e7(0x0)
    0x19ec: v19ec(0x19ff) = CONST 
    0x19ef: JUMPI v19ec(0x19ff), v19ea

    Begin block 0x19f0
    prev=[0x19de], succ=[0x19fb, 0x19fc]
    =================================
    0x19f5: v19f5 = ISZERO v19dearg1
    0x19f6: v19f6 = ISZERO v19f5
    0x19f7: v19f7(0x19fc) = CONST 
    0x19fa: JUMPI v19f7(0x19fc), v19f6

    Begin block 0x19fb
    prev=[0x19f0], succ=[]
    =================================
    0x19fb: THROW 

    Begin block 0x19fc
    prev=[0x19f0], succ=[0x19ff]
    =================================
    0x19fd: v19fd = DIV v19e4, v19dearg1
    0x19fe: v19fe = EQ v19fd, v19dearg0
    0x1fde4: v1fde4(0x19ff) = CONST 
    0x1fe04: JUMP v1fde4(0x19ff)

    Begin block 0x19ff
    prev=[0x19de, 0x19fc], succ=[0x1a06, 0x1a07]
    =================================
    0x19ff_0x0: v19ff_0 = PHI v19ea, v19fe
    0x1a00: v1a00 = ISZERO v19ff_0
    0x1a01: v1a01 = ISZERO v1a00
    0x1a02: v1a02(0x1a07) = CONST 
    0x1a05: JUMPI v1a02(0x1a07), v1a01

    Begin block 0x1a06
    prev=[0x19ff], succ=[]
    =================================
    0x1a06: THROW 

    Begin block 0x1a07
    prev=[0x19ff], succ=[]
    =================================
    0x1a10: RETURNPRIVATE v19dearg2, v19e4

}

function 0x1a11(v1a11arg0, v1a11arg1, v1a11arg2) private {
    Begin block 0x1a11
    prev=[], succ=[0x1a1e, 0x1a1f]
    =================================
    0x1a12: v1a12(0x0) = CONST 
    0x1a18: v1a18 = ISZERO v1a11arg0
    0x1a19: v1a19 = ISZERO v1a18
    0x1a1a: v1a1a(0x1a1f) = CONST 
    0x1a1d: JUMPI v1a1a(0x1a1f), v1a19

    Begin block 0x1a1e
    prev=[0x1a11], succ=[]
    =================================
    0x1a1e: THROW 

    Begin block 0x1a1f
    prev=[0x1a11], succ=[]
    =================================
    0x1a20: v1a20 = DIV v1a11arg1, v1a11arg0
    0x1a2b: RETURNPRIVATE v1a11arg2, v1a20

}

function 0x1a2c(v1a2carg0, v1a2carg1, v1a2carg2) private {
    Begin block 0x1a2c
    prev=[], succ=[0x1a3f, 0x1a40]
    =================================
    0x1a2d: v1a2d(0x0) = CONST 
    0x1a32: v1a32 = ADD v1a2carg1, v1a2carg0
    0x1a37: v1a37 = LT v1a32, v1a2carg1
    0x1a38: v1a38 = ISZERO v1a37
    0x1a39: v1a39 = ISZERO v1a38
    0x1a3a: v1a3a = ISZERO v1a39
    0x1a3b: v1a3b(0x1a40) = CONST 
    0x1a3e: JUMPI v1a3b(0x1a40), v1a3a

    Begin block 0x1a3f
    prev=[0x1a2c], succ=[]
    =================================
    0x1a3f: THROW 

    Begin block 0x1a40
    prev=[0x1a2c], succ=[]
    =================================
    0x1a49: RETURNPRIVATE v1a2carg2, v1a32

}

function 0x1a4a(v1a4aarg0, v1a4aarg1) private {
    Begin block 0x1a4a
    prev=[], succ=[0x1a56, 0x1a57]
    =================================
    0x1a4b: v1a4b(0x2) = CONST 
    0x1a4d: v1a4d(0x9) = CONST 
    0x1a50: v1a50(0x0) = GT v1a4b(0x2), v1a4d(0x9)
    0x1a51: v1a51(0x1) = ISZERO v1a50(0x0)
    0x1a52: v1a52(0x1a57) = CONST 
    0x1a55: JUMPI v1a52(0x1a57), v1a51(0x1)

    Begin block 0x1a56
    prev=[0x1a4a], succ=[]
    =================================
    0x1a56: THROW 

    Begin block 0x1a57
    prev=[0x1a4a], succ=[0x1a71, 0x1a72]
    =================================
    0x1a58: v1a58(0x2) = CONST 
    0x1a5a: v1a5a(0x14) = CONST 
    0x1a5d: v1a5d = SLOAD v1a58(0x2)
    0x1a5f: v1a5f(0x100) = CONST 
    0x1a62: v1a62(0x10000000000000000000000000000000000000000) = EXP v1a5f(0x100), v1a5a(0x14)
    0x1a64: v1a64 = DIV v1a5d, v1a62(0x10000000000000000000000000000000000000000)
    0x1a65: v1a65(0xff) = CONST 
    0x1a67: v1a67 = AND v1a65(0xff), v1a64
    0x1a68: v1a68(0x9) = CONST 
    0x1a6b: v1a6b = GT v1a67, v1a68(0x9)
    0x1a6c: v1a6c = ISZERO v1a6b
    0x1a6d: v1a6d(0x1a72) = CONST 
    0x1a70: JUMPI v1a6d(0x1a72), v1a6c

    Begin block 0x1a71
    prev=[0x1a57], succ=[]
    =================================
    0x1a71: THROW 

    Begin block 0x1a72
    prev=[0x1a57], succ=[0x1a79, 0x1aa2]
    =================================
    0x1a73: v1a73 = EQ v1a67, v1a4b(0x2)
    0x1a74: v1a74 = ISZERO v1a73
    0x1a75: v1a75(0x1aa2) = CONST 
    0x1a78: JUMPI v1a75(0x1aa2), v1a74

    Begin block 0x1a79
    prev=[0x1a72], succ=[0x1a90]
    =================================
    0x1a79: v1a79(0xd) = CONST 
    0x1a7b: v1a7b = SLOAD v1a79(0xd)
    0x1a7c: v1a7c(0x1a90) = CONST 
    0x1a80: v1a80(0x11) = CONST 
    0x1a82: v1a82 = SLOAD v1a80(0x11)
    0x1a83: v1a83(0x1a2c) = CONST 
    0x1a89: v1a89(0xffffffff) = CONST 
    0x1a8e: v1a8e(0x1a2c) = AND v1a89(0xffffffff), v1a83(0x1a2c)
    0x1a8f: v1a8f_0 = CALLPRIVATE v1a8e(0x1a2c), v1a4aarg0, v1a82, v1a7c(0x1a90)

    Begin block 0x1a90
    prev=[0x1a79], succ=[0x1a99, 0x1a9d]
    =================================
    0x1a91: v1a91 = GT v1a8f_0, v1a7b
    0x1a92: v1a92 = ISZERO v1a91
    0x1a93: v1a93 = ISZERO v1a92
    0x1a94: v1a94 = ISZERO v1a93
    0x1a95: v1a95(0x1a9d) = CONST 
    0x1a98: JUMPI v1a95(0x1a9d), v1a94

    Begin block 0x1a99
    prev=[0x1a90], succ=[]
    =================================
    0x1a99: v1a99(0x0) = CONST 
    0x1a9c: REVERT v1a99(0x0), v1a99(0x0)

    Begin block 0x1a9d
    prev=[0x1a90], succ=[0x44c6f]
    =================================
    0x1a9e: v1a9e(0x44c6f) = CONST 
    0x1aa1: JUMP v1a9e(0x44c6f)

    Begin block 0x44c6f
    prev=[0x1a9d], succ=[]
    =================================
    0x44c71: RETURNPRIVATE v1a4aarg1

    Begin block 0x1aa2
    prev=[0x1a72], succ=[0x1aae, 0x1aaf]
    =================================
    0x1aa3: v1aa3(0x4) = CONST 
    0x1aa5: v1aa5(0x9) = CONST 
    0x1aa8: v1aa8(0x0) = GT v1aa3(0x4), v1aa5(0x9)
    0x1aa9: v1aa9(0x1) = ISZERO v1aa8(0x0)
    0x1aaa: v1aaa(0x1aaf) = CONST 
    0x1aad: JUMPI v1aaa(0x1aaf), v1aa9(0x1)

    Begin block 0x1aae
    prev=[0x1aa2], succ=[]
    =================================
    0x1aae: THROW 

    Begin block 0x1aaf
    prev=[0x1aa2], succ=[0x1ac9, 0x1aca]
    =================================
    0x1ab0: v1ab0(0x2) = CONST 
    0x1ab2: v1ab2(0x14) = CONST 
    0x1ab5: v1ab5 = SLOAD v1ab0(0x2)
    0x1ab7: v1ab7(0x100) = CONST 
    0x1aba: v1aba(0x10000000000000000000000000000000000000000) = EXP v1ab7(0x100), v1ab2(0x14)
    0x1abc: v1abc = DIV v1ab5, v1aba(0x10000000000000000000000000000000000000000)
    0x1abd: v1abd(0xff) = CONST 
    0x1abf: v1abf = AND v1abd(0xff), v1abc
    0x1ac0: v1ac0(0x9) = CONST 
    0x1ac3: v1ac3 = GT v1abf, v1ac0(0x9)
    0x1ac4: v1ac4 = ISZERO v1ac3
    0x1ac5: v1ac5(0x1aca) = CONST 
    0x1ac8: JUMPI v1ac5(0x1aca), v1ac4

    Begin block 0x1ac9
    prev=[0x1aaf], succ=[]
    =================================
    0x1ac9: THROW 

    Begin block 0x1aca
    prev=[0x1aaf], succ=[0x1ad1, 0x1afa]
    =================================
    0x1acb: v1acb = EQ v1abf, v1aa3(0x4)
    0x1acc: v1acc = ISZERO v1acb
    0x1acd: v1acd(0x1afa) = CONST 
    0x1ad0: JUMPI v1acd(0x1afa), v1acc

    Begin block 0x1ad1
    prev=[0x1aca], succ=[0x1ae8]
    =================================
    0x1ad1: v1ad1(0xe) = CONST 
    0x1ad3: v1ad3 = SLOAD v1ad1(0xe)
    0x1ad4: v1ad4(0x1ae8) = CONST 
    0x1ad8: v1ad8(0x11) = CONST 
    0x1ada: v1ada = SLOAD v1ad8(0x11)
    0x1adb: v1adb(0x1a2c) = CONST 
    0x1ae1: v1ae1(0xffffffff) = CONST 
    0x1ae6: v1ae6(0x1a2c) = AND v1ae1(0xffffffff), v1adb(0x1a2c)
    0x1ae7: v1ae7_0 = CALLPRIVATE v1ae6(0x1a2c), v1a4aarg0, v1ada, v1ad4(0x1ae8)

    Begin block 0x1ae8
    prev=[0x1ad1], succ=[0x1af1, 0x1af5]
    =================================
    0x1ae9: v1ae9 = GT v1ae7_0, v1ad3
    0x1aea: v1aea = ISZERO v1ae9
    0x1aeb: v1aeb = ISZERO v1aea
    0x1aec: v1aec = ISZERO v1aeb
    0x1aed: v1aed(0x1af5) = CONST 
    0x1af0: JUMPI v1aed(0x1af5), v1aec

    Begin block 0x1af1
    prev=[0x1ae8], succ=[]
    =================================
    0x1af1: v1af1(0x0) = CONST 
    0x1af4: REVERT v1af1(0x0), v1af1(0x0)

    Begin block 0x1af5
    prev=[0x1ae8], succ=[0x44c91]
    =================================
    0x1af6: v1af6(0x44c91) = CONST 
    0x1af9: JUMP v1af6(0x44c91)

    Begin block 0x44c91
    prev=[0x1af5], succ=[0x861f2]
    =================================
    0x656cd: v656cd(0x861f2) = CONST 
    0x656ed: JUMP v656cd(0x861f2)

    Begin block 0x861f2
    prev=[0x44c91], succ=[]
    =================================
    0x861f4: RETURNPRIVATE v1a4aarg1

    Begin block 0x1afa
    prev=[0x1aca], succ=[0x1b06, 0x1b07]
    =================================
    0x1afb: v1afb(0x5) = CONST 
    0x1afd: v1afd(0x9) = CONST 
    0x1b00: v1b00(0x0) = GT v1afb(0x5), v1afd(0x9)
    0x1b01: v1b01(0x1) = ISZERO v1b00(0x0)
    0x1b02: v1b02(0x1b07) = CONST 
    0x1b05: JUMPI v1b02(0x1b07), v1b01(0x1)

    Begin block 0x1b06
    prev=[0x1afa], succ=[]
    =================================
    0x1b06: THROW 

    Begin block 0x1b07
    prev=[0x1afa], succ=[0x1b21, 0x1b22]
    =================================
    0x1b08: v1b08(0x2) = CONST 
    0x1b0a: v1b0a(0x14) = CONST 
    0x1b0d: v1b0d = SLOAD v1b08(0x2)
    0x1b0f: v1b0f(0x100) = CONST 
    0x1b12: v1b12(0x10000000000000000000000000000000000000000) = EXP v1b0f(0x100), v1b0a(0x14)
    0x1b14: v1b14 = DIV v1b0d, v1b12(0x10000000000000000000000000000000000000000)
    0x1b15: v1b15(0xff) = CONST 
    0x1b17: v1b17 = AND v1b15(0xff), v1b14
    0x1b18: v1b18(0x9) = CONST 
    0x1b1b: v1b1b = GT v1b17, v1b18(0x9)
    0x1b1c: v1b1c = ISZERO v1b1b
    0x1b1d: v1b1d(0x1b22) = CONST 
    0x1b20: JUMPI v1b1d(0x1b22), v1b1c

    Begin block 0x1b21
    prev=[0x1b07], succ=[]
    =================================
    0x1b21: THROW 

    Begin block 0x1b22
    prev=[0x1b07], succ=[0x1b29, 0x1b52]
    =================================
    0x1b23: v1b23 = EQ v1b17, v1afb(0x5)
    0x1b24: v1b24 = ISZERO v1b23
    0x1b25: v1b25(0x1b52) = CONST 
    0x1b28: JUMPI v1b25(0x1b52), v1b24

    Begin block 0x1b29
    prev=[0x1b22], succ=[0x1b40]
    =================================
    0x1b29: v1b29(0xf) = CONST 
    0x1b2b: v1b2b = SLOAD v1b29(0xf)
    0x1b2c: v1b2c(0x1b40) = CONST 
    0x1b30: v1b30(0x11) = CONST 
    0x1b32: v1b32 = SLOAD v1b30(0x11)
    0x1b33: v1b33(0x1a2c) = CONST 
    0x1b39: v1b39(0xffffffff) = CONST 
    0x1b3e: v1b3e(0x1a2c) = AND v1b39(0xffffffff), v1b33(0x1a2c)
    0x1b3f: v1b3f_0 = CALLPRIVATE v1b3e(0x1a2c), v1a4aarg0, v1b32, v1b2c(0x1b40)

    Begin block 0x1b40
    prev=[0x1b29], succ=[0x1b49, 0x1b4d]
    =================================
    0x1b41: v1b41 = GT v1b3f_0, v1b2b
    0x1b42: v1b42 = ISZERO v1b41
    0x1b43: v1b43 = ISZERO v1b42
    0x1b44: v1b44 = ISZERO v1b43
    0x1b45: v1b45(0x1b4d) = CONST 
    0x1b48: JUMPI v1b45(0x1b4d), v1b44

    Begin block 0x1b49
    prev=[0x1b40], succ=[]
    =================================
    0x1b49: v1b49(0x0) = CONST 
    0x1b4c: REVERT v1b49(0x0), v1b49(0x0)

    Begin block 0x1b4d
    prev=[0x1b40], succ=[0x1ba7]
    =================================
    0x1b4e: v1b4e(0x1ba7) = CONST 
    0x1b51: JUMP v1b4e(0x1ba7)

    Begin block 0x1ba7
    prev=[0x1b4d, 0x1ba6], succ=[0x65776]
    =================================
    0x21be4: v21be4(0x65776) = CONST 
    0x21c04: JUMP v21be4(0x65776)

    Begin block 0x65776
    prev=[0x1ba7], succ=[0x86214]
    =================================
    0x861b2: v861b2(0x86214) = CONST 
    0x861d2: JUMP v861b2(0x86214)

    Begin block 0x86214
    prev=[0x65776], succ=[]
    =================================
    0x86216: RETURNPRIVATE v1a4aarg1

    Begin block 0x1b52
    prev=[0x1b22], succ=[0x1b5e, 0x1b5f]
    =================================
    0x1b53: v1b53(0x6) = CONST 
    0x1b55: v1b55(0x9) = CONST 
    0x1b58: v1b58(0x0) = GT v1b53(0x6), v1b55(0x9)
    0x1b59: v1b59(0x1) = ISZERO v1b58(0x0)
    0x1b5a: v1b5a(0x1b5f) = CONST 
    0x1b5d: JUMPI v1b5a(0x1b5f), v1b59(0x1)

    Begin block 0x1b5e
    prev=[0x1b52], succ=[]
    =================================
    0x1b5e: THROW 

    Begin block 0x1b5f
    prev=[0x1b52], succ=[0x1b79, 0x1b7a]
    =================================
    0x1b60: v1b60(0x2) = CONST 
    0x1b62: v1b62(0x14) = CONST 
    0x1b65: v1b65 = SLOAD v1b60(0x2)
    0x1b67: v1b67(0x100) = CONST 
    0x1b6a: v1b6a(0x10000000000000000000000000000000000000000) = EXP v1b67(0x100), v1b62(0x14)
    0x1b6c: v1b6c = DIV v1b65, v1b6a(0x10000000000000000000000000000000000000000)
    0x1b6d: v1b6d(0xff) = CONST 
    0x1b6f: v1b6f = AND v1b6d(0xff), v1b6c
    0x1b70: v1b70(0x9) = CONST 
    0x1b73: v1b73 = GT v1b6f, v1b70(0x9)
    0x1b74: v1b74 = ISZERO v1b73
    0x1b75: v1b75(0x1b7a) = CONST 
    0x1b78: JUMPI v1b75(0x1b7a), v1b74

    Begin block 0x1b79
    prev=[0x1b5f], succ=[]
    =================================
    0x1b79: THROW 

    Begin block 0x1b7a
    prev=[0x1b5f], succ=[0x1b81, 0x1ba6]
    =================================
    0x1b7b: v1b7b = EQ v1b6f, v1b53(0x6)
    0x1b7c: v1b7c = ISZERO v1b7b
    0x1b7d: v1b7d(0x1ba6) = CONST 
    0x1b80: JUMPI v1b7d(0x1ba6), v1b7c

    Begin block 0x1b81
    prev=[0x1b7a], succ=[0x1b98]
    =================================
    0x1b81: v1b81(0x10) = CONST 
    0x1b83: v1b83 = SLOAD v1b81(0x10)
    0x1b84: v1b84(0x1b98) = CONST 
    0x1b88: v1b88(0x11) = CONST 
    0x1b8a: v1b8a = SLOAD v1b88(0x11)
    0x1b8b: v1b8b(0x1a2c) = CONST 
    0x1b91: v1b91(0xffffffff) = CONST 
    0x1b96: v1b96(0x1a2c) = AND v1b91(0xffffffff), v1b8b(0x1a2c)
    0x1b97: v1b97_0 = CALLPRIVATE v1b96(0x1a2c), v1a4aarg0, v1b8a, v1b84(0x1b98)

    Begin block 0x1b98
    prev=[0x1b81], succ=[0x1ba1, 0x1ba5]
    =================================
    0x1b99: v1b99 = GT v1b97_0, v1b83
    0x1b9a: v1b9a = ISZERO v1b99
    0x1b9b: v1b9b = ISZERO v1b9a
    0x1b9c: v1b9c = ISZERO v1b9b
    0x1b9d: v1b9d(0x1ba5) = CONST 
    0x1ba0: JUMPI v1b9d(0x1ba5), v1b9c

    Begin block 0x1ba1
    prev=[0x1b98], succ=[]
    =================================
    0x1ba1: v1ba1(0x0) = CONST 
    0x1ba4: REVERT v1ba1(0x0), v1ba1(0x0)

    Begin block 0x1ba5
    prev=[0x1b98], succ=[0x1ba6]
    =================================
    0x207e4: v207e4(0x1ba6) = CONST 
    0x20804: JUMP v207e4(0x1ba6)

    Begin block 0x1ba6
    prev=[0x1b7a, 0x1ba5], succ=[0x1ba7]
    =================================
    0x211e4: v211e4(0x1ba7) = CONST 
    0x21204: JUMP v211e4(0x1ba7)

}

function 0x1bac(v1bacarg0, v1bacarg1, v1bacarg2) private {
    Begin block 0x1bac
    prev=[], succ=[0x1bbd, 0x1bc1]
    =================================
    0x1bad: v1bad(0x0) = CONST 
    0x1bb0: v1bb0 = SLOAD v1bad(0x0)
    0x1bb3: v1bb3(0x0) = CONST 
    0x1bb6: v1bb6 = EQ v1bb0, v1bb3(0x0)
    0x1bb7: v1bb7 = ISZERO v1bb6
    0x1bb8: v1bb8 = ISZERO v1bb7
    0x1bb9: v1bb9(0x1bc1) = CONST 
    0x1bbc: JUMPI v1bb9(0x1bc1), v1bb8

    Begin block 0x1bbd
    prev=[0x1bac], succ=[]
    =================================
    0x1bbd: v1bbd(0x0) = CONST 
    0x1bc0: REVERT v1bbd(0x0), v1bbd(0x0)

    Begin block 0x1bc1
    prev=[0x1bac], succ=[0x1ca9, 0x1cad]
    =================================
    0x1bc2: v1bc2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1be3: v1be3(0x0) = CONST 
    0x1be7: SSTORE v1be3(0x0), v1bc2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1be9: v1be9(0x3) = CONST 
    0x1beb: v1beb(0x0) = CONST 
    0x1bee: v1bee = SLOAD v1be9(0x3)
    0x1bf0: v1bf0(0x100) = CONST 
    0x1bf3: v1bf3(0x1) = EXP v1bf0(0x100), v1beb(0x0)
    0x1bf5: v1bf5 = DIV v1bee, v1bf3(0x1)
    0x1bf6: v1bf6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c0b: v1c0b = AND v1bf6(0xffffffffffffffffffffffffffffffffffffffff), v1bf5
    0x1c0c: v1c0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c21: v1c21 = AND v1c0c(0xffffffffffffffffffffffffffffffffffffffff), v1c0b
    0x1c22: v1c22(0x40c10f19) = CONST 
    0x1c29: v1c29(0x40) = CONST 
    0x1c2b: v1c2b = MLOAD v1c29(0x40)
    0x1c2d: v1c2d(0xffffffff) = CONST 
    0x1c32: v1c32(0x40c10f19) = AND v1c2d(0xffffffff), v1c22(0x40c10f19)
    0x1c33: v1c33(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1c51: v1c51(0x40c10f1900000000000000000000000000000000000000000000000000000000) = MUL v1c33(0x100000000000000000000000000000000000000000000000000000000), v1c32(0x40c10f19)
    0x1c53: MSTORE v1c2b, v1c51(0x40c10f1900000000000000000000000000000000000000000000000000000000)
    0x1c54: v1c54(0x4) = CONST 
    0x1c56: v1c56 = ADD v1c54(0x4), v1c2b
    0x1c59: v1c59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c6e: v1c6e = AND v1c59(0xffffffffffffffffffffffffffffffffffffffff), v1bacarg1
    0x1c6f: v1c6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c84: v1c84 = AND v1c6f(0xffffffffffffffffffffffffffffffffffffffff), v1c6e
    0x1c86: MSTORE v1c56, v1c84
    0x1c87: v1c87(0x20) = CONST 
    0x1c89: v1c89 = ADD v1c87(0x20), v1c56
    0x1c8c: MSTORE v1c89, v1bacarg0
    0x1c8d: v1c8d(0x20) = CONST 
    0x1c8f: v1c8f = ADD v1c8d(0x20), v1c89
    0x1c94: v1c94(0x0) = CONST 
    0x1c96: v1c96(0x40) = CONST 
    0x1c98: v1c98 = MLOAD v1c96(0x40)
    0x1c9b: v1c9b = SUB v1c8f, v1c98
    0x1c9d: v1c9d(0x0) = CONST 
    0x1ca1: v1ca1 = EXTCODESIZE v1c21
    0x1ca2: v1ca2 = ISZERO v1ca1
    0x1ca4: v1ca4 = ISZERO v1ca2
    0x1ca5: v1ca5(0x1cad) = CONST 
    0x1ca8: JUMPI v1ca5(0x1cad), v1ca4

    Begin block 0x1ca9
    prev=[0x1bc1], succ=[]
    =================================
    0x1ca9: v1ca9(0x0) = CONST 
    0x1cac: REVERT v1ca9(0x0), v1ca9(0x0)

    Begin block 0x1cad
    prev=[0x1bc1], succ=[0x1cb8, 0x1cc1]
    =================================
    0x1caf: v1caf = GAS 
    0x1cb0: v1cb0 = CALL v1caf, v1c21, v1c9d(0x0), v1c98, v1c9b, v1c98, v1c94(0x0)
    0x1cb1: v1cb1 = ISZERO v1cb0
    0x1cb3: v1cb3 = ISZERO v1cb1
    0x1cb4: v1cb4(0x1cc1) = CONST 
    0x1cb7: JUMPI v1cb4(0x1cc1), v1cb3

    Begin block 0x1cb8
    prev=[0x1cad], succ=[]
    =================================
    0x1cb8: v1cb8 = RETURNDATASIZE 
    0x1cb9: v1cb9(0x0) = CONST 
    0x1cbc: RETURNDATACOPY v1cb9(0x0), v1cb9(0x0), v1cb8
    0x1cbd: v1cbd = RETURNDATASIZE 
    0x1cbe: v1cbe(0x0) = CONST 
    0x1cc0: REVERT v1cbe(0x0), v1cbd

    Begin block 0x1cc1
    prev=[0x1cad], succ=[]
    =================================
    0x1cc7: v1cc7(0x0) = CONST 
    0x1ccb: SSTORE v1cc7(0x0), v1bb0
    0x1cd0: RETURNPRIVATE v1bacarg2

}

function 0x1cd1(v1cd1arg0) private {
    Begin block 0x1cd1
    prev=[], succ=[0x1ce2, 0x1ce6]
    =================================
    0x1cd2: v1cd2(0x0) = CONST 
    0x1cd5: v1cd5 = SLOAD v1cd2(0x0)
    0x1cd8: v1cd8(0x0) = CONST 
    0x1cdb: v1cdb = EQ v1cd5, v1cd8(0x0)
    0x1cdc: v1cdc = ISZERO v1cdb
    0x1cdd: v1cdd = ISZERO v1cdc
    0x1cde: v1cde(0x1ce6) = CONST 
    0x1ce1: JUMPI v1cde(0x1ce6), v1cdd

    Begin block 0x1ce2
    prev=[0x1cd1], succ=[]
    =================================
    0x1ce2: v1ce2(0x0) = CONST 
    0x1ce5: REVERT v1ce2(0x0), v1ce2(0x0)

    Begin block 0x1ce6
    prev=[0x1cd1], succ=[0x1d8f, 0x1d93]
    =================================
    0x1ce7: v1ce7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d08: v1d08(0x0) = CONST 
    0x1d0c: SSTORE v1d08(0x0), v1ce7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1d0e: v1d0e(0x3) = CONST 
    0x1d10: v1d10(0x0) = CONST 
    0x1d13: v1d13 = SLOAD v1d0e(0x3)
    0x1d15: v1d15(0x100) = CONST 
    0x1d18: v1d18(0x1) = EXP v1d15(0x100), v1d10(0x0)
    0x1d1a: v1d1a = DIV v1d13, v1d18(0x1)
    0x1d1b: v1d1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d30: v1d30 = AND v1d1b(0xffffffffffffffffffffffffffffffffffffffff), v1d1a
    0x1d31: v1d31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d46: v1d46 = AND v1d31(0xffffffffffffffffffffffffffffffffffffffff), v1d30
    0x1d47: v1d47(0xbe9a6555) = CONST 
    0x1d4c: v1d4c(0x40) = CONST 
    0x1d4e: v1d4e = MLOAD v1d4c(0x40)
    0x1d50: v1d50(0xffffffff) = CONST 
    0x1d55: v1d55(0xbe9a6555) = AND v1d50(0xffffffff), v1d47(0xbe9a6555)
    0x1d56: v1d56(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1d74: v1d74(0xbe9a655500000000000000000000000000000000000000000000000000000000) = MUL v1d56(0x100000000000000000000000000000000000000000000000000000000), v1d55(0xbe9a6555)
    0x1d76: MSTORE v1d4e, v1d74(0xbe9a655500000000000000000000000000000000000000000000000000000000)
    0x1d77: v1d77(0x4) = CONST 
    0x1d79: v1d79 = ADD v1d77(0x4), v1d4e
    0x1d7a: v1d7a(0x0) = CONST 
    0x1d7c: v1d7c(0x40) = CONST 
    0x1d7e: v1d7e = MLOAD v1d7c(0x40)
    0x1d81: v1d81 = SUB v1d79, v1d7e
    0x1d83: v1d83(0x0) = CONST 
    0x1d87: v1d87 = EXTCODESIZE v1d46
    0x1d88: v1d88 = ISZERO v1d87
    0x1d8a: v1d8a = ISZERO v1d88
    0x1d8b: v1d8b(0x1d93) = CONST 
    0x1d8e: JUMPI v1d8b(0x1d93), v1d8a

    Begin block 0x1d8f
    prev=[0x1ce6], succ=[]
    =================================
    0x1d8f: v1d8f(0x0) = CONST 
    0x1d92: REVERT v1d8f(0x0), v1d8f(0x0)

    Begin block 0x1d93
    prev=[0x1ce6], succ=[0x1d9e, 0x1da7]
    =================================
    0x1d95: v1d95 = GAS 
    0x1d96: v1d96 = CALL v1d95, v1d46, v1d83(0x0), v1d7e, v1d81, v1d7e, v1d7a(0x0)
    0x1d97: v1d97 = ISZERO v1d96
    0x1d99: v1d99 = ISZERO v1d97
    0x1d9a: v1d9a(0x1da7) = CONST 
    0x1d9d: JUMPI v1d9a(0x1da7), v1d99

    Begin block 0x1d9e
    prev=[0x1d93], succ=[]
    =================================
    0x1d9e: v1d9e = RETURNDATASIZE 
    0x1d9f: v1d9f(0x0) = CONST 
    0x1da2: RETURNDATACOPY v1d9f(0x0), v1d9f(0x0), v1d9e
    0x1da3: v1da3 = RETURNDATASIZE 
    0x1da4: v1da4(0x0) = CONST 
    0x1da6: REVERT v1da4(0x0), v1da3

    Begin block 0x1da7
    prev=[0x1d93], succ=[]
    =================================
    0x1dad: v1dad(0x0) = CONST 
    0x1db1: SSTORE v1dad(0x0), v1cd5
    0x1db4: RETURNPRIVATE v1cd1arg0

}

function setBonus(uint256)() public {
    Begin block 0x244
    prev=[], succ=[0x24c, 0x250]
    =================================
    0x245: v245 = CALLVALUE 
    0x247: v247 = ISZERO v245
    0x248: v248(0x250) = CONST 
    0x24b: JUMPI v248(0x250), v247

    Begin block 0x24c
    prev=[0x244], succ=[]
    =================================
    0x24c: v24c(0x0) = CONST 
    0x24f: REVERT v24c(0x0), v24c(0x0)

    Begin block 0x250
    prev=[0x244], succ=[0xa4e]
    =================================
    0x252: v252(0x26f) = CONST 
    0x255: v255(0x4) = CONST 
    0x258: v258 = CALLDATASIZE 
    0x259: v259 = SUB v258, v255(0x4)
    0x25b: v25b = ADD v255(0x4), v259
    0x25f: v25f = CALLDATALOAD v255(0x4)
    0x261: v261(0x20) = CONST 
    0x263: v263(0x24) = ADD v261(0x20), v255(0x4)
    0x26b: v26b(0xa4e) = CONST 
    0x26e: JUMP v26b(0xa4e)

    Begin block 0xa4e
    prev=[0x250], succ=[0xaa7, 0xaab]
    =================================
    0xa4f: va4f(0x1) = CONST 
    0xa51: va51(0x0) = CONST 
    0xa54: va54 = SLOAD va4f(0x1)
    0xa56: va56(0x100) = CONST 
    0xa59: va59(0x1) = EXP va56(0x100), va51(0x0)
    0xa5b: va5b = DIV va54, va59(0x1)
    0xa5c: va5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa71: va71 = AND va5c(0xffffffffffffffffffffffffffffffffffffffff), va5b
    0xa73: va73(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa88: va88 = AND va73(0xffffffffffffffffffffffffffffffffffffffff), va71
    0xa89: va89 = CALLER 
    0xa8a: va8a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa9f: va9f = AND va8a(0xffffffffffffffffffffffffffffffffffffffff), va89
    0xaa0: vaa0 = EQ va9f, va88
    0xaa1: vaa1 = ISZERO vaa0
    0xaa2: vaa2 = ISZERO vaa1
    0xaa3: vaa3(0xaab) = CONST 
    0xaa6: JUMPI vaa3(0xaab), vaa2

    Begin block 0xaa7
    prev=[0xa4e], succ=[]
    =================================
    0xaa7: vaa7(0x0) = CONST 
    0xaaa: REVERT vaa7(0x0), vaa7(0x0)

    Begin block 0xaab
    prev=[0xa4e], succ=[0x26f]
    =================================
    0xaad: vaad(0x7) = CONST 
    0xab1: SSTORE vaad(0x7), v25f
    0xab5: JUMP v252(0x26f)

    Begin block 0x26f
    prev=[0xaab], succ=[]
    =================================
    0x270: STOP 

}

function currentState()() public {
    Begin block 0x271
    prev=[], succ=[0x279, 0x27d]
    =================================
    0x272: v272 = CALLVALUE 
    0x274: v274 = ISZERO v272
    0x275: v275(0x27d) = CONST 
    0x278: JUMPI v275(0x27d), v274

    Begin block 0x279
    prev=[0x271], succ=[]
    =================================
    0x279: v279(0x0) = CONST 
    0x27c: REVERT v279(0x0), v279(0x0)

    Begin block 0x27d
    prev=[0x271], succ=[0xab6]
    =================================
    0x27f: v27f(0x286) = CONST 
    0x282: v282(0xab6) = CONST 
    0x285: JUMP v282(0xab6)

    Begin block 0xab6
    prev=[0x27d], succ=[0x286]
    =================================
    0xab7: vab7(0x2) = CONST 
    0xab9: vab9(0x14) = CONST 
    0xabc: vabc = SLOAD vab7(0x2)
    0xabe: vabe(0x100) = CONST 
    0xac1: vac1(0x10000000000000000000000000000000000000000) = EXP vabe(0x100), vab9(0x14)
    0xac3: vac3 = DIV vabc, vac1(0x10000000000000000000000000000000000000000)
    0xac4: vac4(0xff) = CONST 
    0xac6: vac6 = AND vac4(0xff), vac3
    0xac8: JUMP v27f(0x286)

    Begin block 0x286
    prev=[0xab6], succ=[0x295, 0x296]
    =================================
    0x287: v287(0x40) = CONST 
    0x289: v289 = MLOAD v287(0x40)
    0x28c: v28c(0x9) = CONST 
    0x28f: v28f = GT vac6, v28c(0x9)
    0x290: v290 = ISZERO v28f
    0x291: v291(0x296) = CONST 
    0x294: JUMPI v291(0x296), v290

    Begin block 0x295
    prev=[0x286], succ=[]
    =================================
    0x295: THROW 

    Begin block 0x296
    prev=[0x286], succ=[]
    =================================
    0x297: v297(0xff) = CONST 
    0x299: v299 = AND v297(0xff), vac6
    0x29b: MSTORE v289, v299
    0x29c: v29c(0x20) = CONST 
    0x29e: v29e = ADD v29c(0x20), v289
    0x2a2: v2a2(0x40) = CONST 
    0x2a4: v2a4 = MLOAD v2a2(0x40)
    0x2a7: v2a7 = SUB v29e, v2a4
    0x2a9: RETURN v2a4, v2a7

}

function foundersWallet()() public {
    Begin block 0x2aa
    prev=[], succ=[0x2b2, 0x2b6]
    =================================
    0x2ab: v2ab = CALLVALUE 
    0x2ad: v2ad = ISZERO v2ab
    0x2ae: v2ae(0x2b6) = CONST 
    0x2b1: JUMPI v2ae(0x2b6), v2ad

    Begin block 0x2b2
    prev=[0x2aa], succ=[]
    =================================
    0x2b2: v2b2(0x0) = CONST 
    0x2b5: REVERT v2b2(0x0), v2b2(0x0)

    Begin block 0x2b6
    prev=[0x2aa], succ=[0xac9]
    =================================
    0x2b8: v2b8(0x2bf) = CONST 
    0x2bb: v2bb(0xac9) = CONST 
    0x2be: JUMP v2bb(0xac9)

    Begin block 0xac9
    prev=[0x2b6], succ=[0x2bf]
    =================================
    0xaca: vaca(0xb) = CONST 
    0xacc: vacc(0x0) = CONST 
    0xacf: vacf = SLOAD vaca(0xb)
    0xad1: vad1(0x100) = CONST 
    0xad4: vad4(0x1) = EXP vad1(0x100), vacc(0x0)
    0xad6: vad6 = DIV vacf, vad4(0x1)
    0xad7: vad7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaec: vaec = AND vad7(0xffffffffffffffffffffffffffffffffffffffff), vad6
    0xaee: JUMP v2b8(0x2bf)

    Begin block 0x2bf
    prev=[0xac9], succ=[]
    =================================
    0x2c0: v2c0(0x40) = CONST 
    0x2c2: v2c2 = MLOAD v2c0(0x40)
    0x2c5: v2c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2da: v2da = AND v2c5(0xffffffffffffffffffffffffffffffffffffffff), vaec
    0x2db: v2db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f0: v2f0 = AND v2db(0xffffffffffffffffffffffffffffffffffffffff), v2da
    0x2f2: MSTORE v2c2, v2f0
    0x2f3: v2f3(0x20) = CONST 
    0x2f5: v2f5 = ADD v2f3(0x20), v2c2
    0x2f9: v2f9(0x40) = CONST 
    0x2fb: v2fb = MLOAD v2f9(0x40)
    0x2fe: v2fe = SUB v2f5, v2fb
    0x300: RETURN v2fb, v2fe

}

function DECIMALS()() public {
    Begin block 0x301
    prev=[], succ=[0x309, 0x30d]
    =================================
    0x302: v302 = CALLVALUE 
    0x304: v304 = ISZERO v302
    0x305: v305(0x30d) = CONST 
    0x308: JUMPI v305(0x30d), v304

    Begin block 0x309
    prev=[0x301], succ=[]
    =================================
    0x309: v309(0x0) = CONST 
    0x30c: REVERT v309(0x0), v309(0x0)

    Begin block 0x30d
    prev=[0x301], succ=[0xaef]
    =================================
    0x30f: v30f(0x316) = CONST 
    0x312: v312(0xaef) = CONST 
    0x315: JUMP v312(0xaef)

    Begin block 0xaef
    prev=[0x30d], succ=[0x316]
    =================================
    0xaf0: vaf0(0xde0b6b3a7640000) = CONST 
    0xafa: JUMP v30f(0x316)

    Begin block 0x316
    prev=[0xaef], succ=[]
    =================================
    0x317: v317(0x40) = CONST 
    0x319: v319 = MLOAD v317(0x40)
    0x31d: MSTORE v319, vaf0(0xde0b6b3a7640000)
    0x31e: v31e(0x20) = CONST 
    0x320: v320 = ADD v31e(0x20), v319
    0x324: v324(0x40) = CONST 
    0x326: v326 = MLOAD v324(0x40)
    0x329: v329 = SUB v320, v326
    0x32b: RETURN v326, v329

}

function beneficiary()() public {
    Begin block 0x32c
    prev=[], succ=[0x334, 0x338]
    =================================
    0x32d: v32d = CALLVALUE 
    0x32f: v32f = ISZERO v32d
    0x330: v330(0x338) = CONST 
    0x333: JUMPI v330(0x338), v32f

    Begin block 0x334
    prev=[0x32c], succ=[]
    =================================
    0x334: v334(0x0) = CONST 
    0x337: REVERT v334(0x0), v334(0x0)

    Begin block 0x338
    prev=[0x32c], succ=[0xafb]
    =================================
    0x33a: v33a(0x341) = CONST 
    0x33d: v33d(0xafb) = CONST 
    0x340: JUMP v33d(0xafb)

    Begin block 0xafb
    prev=[0x338], succ=[0x341]
    =================================
    0xafc: vafc(0x9) = CONST 
    0xafe: vafe(0x0) = CONST 
    0xb01: vb01 = SLOAD vafc(0x9)
    0xb03: vb03(0x100) = CONST 
    0xb06: vb06(0x1) = EXP vb03(0x100), vafe(0x0)
    0xb08: vb08 = DIV vb01, vb06(0x1)
    0xb09: vb09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb1e: vb1e = AND vb09(0xffffffffffffffffffffffffffffffffffffffff), vb08
    0xb20: JUMP v33a(0x341)

    Begin block 0x341
    prev=[0xafb], succ=[]
    =================================
    0x342: v342(0x40) = CONST 
    0x344: v344 = MLOAD v342(0x40)
    0x347: v347(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35c: v35c = AND v347(0xffffffffffffffffffffffffffffffffffffffff), vb1e
    0x35d: v35d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x372: v372 = AND v35d(0xffffffffffffffffffffffffffffffffffffffff), v35c
    0x374: MSTORE v344, v372
    0x375: v375(0x20) = CONST 
    0x377: v377 = ADD v375(0x20), v344
    0x37b: v37b(0x40) = CONST 
    0x37d: v37d = MLOAD v37b(0x40)
    0x380: v380 = SUB v377, v37d
    0x382: RETURN v37d, v380

}

function setStateWithBonus(uint8,uint256)() public {
    Begin block 0x383
    prev=[], succ=[0x38b, 0x38f]
    =================================
    0x384: v384 = CALLVALUE 
    0x386: v386 = ISZERO v384
    0x387: v387(0x38f) = CONST 
    0x38a: JUMPI v387(0x38f), v386

    Begin block 0x38b
    prev=[0x383], succ=[]
    =================================
    0x38b: v38b(0x0) = CONST 
    0x38e: REVERT v38b(0x0), v38b(0x0)

    Begin block 0x38f
    prev=[0x383], succ=[0x3bb]
    =================================
    0x391: v391(0x3bb) = CONST 
    0x394: v394(0x4) = CONST 
    0x397: v397 = CALLDATASIZE 
    0x398: v398 = SUB v397, v394(0x4)
    0x39a: v39a = ADD v394(0x4), v398
    0x39e: v39e = CALLDATALOAD v394(0x4)
    0x39f: v39f(0xff) = CONST 
    0x3a1: v3a1 = AND v39f(0xff), v39e
    0x3a3: v3a3(0x20) = CONST 
    0x3a5: v3a5(0x24) = ADD v3a3(0x20), v394(0x4)
    0x3ab: v3ab = CALLDATALOAD v3a5(0x24)
    0x3ad: v3ad(0x20) = CONST 
    0x3af: v3af(0x44) = ADD v3ad(0x20), v3a5(0x24)
    0x3b7: v3b7(0xb21) = CONST 
    0x3ba: CALLPRIVATE v3b7(0xb21), v3ab, v3a1, v391(0x3bb)

    Begin block 0x3bb
    prev=[0x38f], succ=[]
    =================================
    0x3bc: STOP 

}

function setState(uint8)() public {
    Begin block 0x3bd
    prev=[], succ=[0x3c5, 0x3c9]
    =================================
    0x3be: v3be = CALLVALUE 
    0x3c0: v3c0 = ISZERO v3be
    0x3c1: v3c1(0x3c9) = CONST 
    0x3c4: JUMPI v3c1(0x3c9), v3c0

    Begin block 0x3c5
    prev=[0x3bd], succ=[]
    =================================
    0x3c5: v3c5(0x0) = CONST 
    0x3c8: REVERT v3c5(0x0), v3c5(0x0)

    Begin block 0x3c9
    prev=[0x3bd], succ=[0x3eb]
    =================================
    0x3cb: v3cb(0x3eb) = CONST 
    0x3ce: v3ce(0x4) = CONST 
    0x3d1: v3d1 = CALLDATASIZE 
    0x3d2: v3d2 = SUB v3d1, v3ce(0x4)
    0x3d4: v3d4 = ADD v3ce(0x4), v3d2
    0x3d8: v3d8 = CALLDATALOAD v3ce(0x4)
    0x3d9: v3d9(0xff) = CONST 
    0x3db: v3db = AND v3d9(0xff), v3d8
    0x3dd: v3dd(0x20) = CONST 
    0x3df: v3df(0x24) = ADD v3dd(0x20), v3ce(0x4)
    0x3e7: v3e7(0xedb) = CONST 
    0x3ea: CALLPRIVATE v3e7(0xedb), v3db, v3cb(0x3eb)

    Begin block 0x3eb
    prev=[0x3c9], succ=[]
    =================================
    0x3ec: STOP 

}

function MAX_SALE_SUPPLY()() public {
    Begin block 0x3ed
    prev=[], succ=[0x3f5, 0x3f9]
    =================================
    0x3ee: v3ee = CALLVALUE 
    0x3f0: v3f0 = ISZERO v3ee
    0x3f1: v3f1(0x3f9) = CONST 
    0x3f4: JUMPI v3f1(0x3f9), v3f0

    Begin block 0x3f5
    prev=[0x3ed], succ=[]
    =================================
    0x3f5: v3f5(0x0) = CONST 
    0x3f8: REVERT v3f5(0x0), v3f5(0x0)

    Begin block 0x3f9
    prev=[0x3ed], succ=[0x1318]
    =================================
    0x3fb: v3fb(0x402) = CONST 
    0x3fe: v3fe(0x1318) = CONST 
    0x401: JUMP v3fe(0x1318)

    Begin block 0x1318
    prev=[0x3f9], succ=[0x402]
    =================================
    0x1319: v1319(0xc685fa11e01ec6f0000000) = CONST 
    0x1326: JUMP v3fb(0x402)

    Begin block 0x402
    prev=[0x1318], succ=[]
    =================================
    0x403: v403(0x40) = CONST 
    0x405: v405 = MLOAD v403(0x40)
    0x409: MSTORE v405, v1319(0xc685fa11e01ec6f0000000)
    0x40a: v40a(0x20) = CONST 
    0x40c: v40c = ADD v40a(0x20), v405
    0x410: v410(0x40) = CONST 
    0x412: v412 = MLOAD v410(0x40)
    0x415: v415 = SUB v40c, v412
    0x417: RETURN v412, v415

}

function bonus()() public {
    Begin block 0x418
    prev=[], succ=[0x420, 0x424]
    =================================
    0x419: v419 = CALLVALUE 
    0x41b: v41b = ISZERO v419
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x418], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x418], succ=[0x1327]
    =================================
    0x426: v426(0x42d) = CONST 
    0x429: v429(0x1327) = CONST 
    0x42c: JUMP v429(0x1327)

    Begin block 0x1327
    prev=[0x424], succ=[0x42d]
    =================================
    0x1328: v1328(0x7) = CONST 
    0x132a: v132a = SLOAD v1328(0x7)
    0x132c: JUMP v426(0x42d)

    Begin block 0x42d
    prev=[0x1327], succ=[]
    =================================
    0x42e: v42e(0x40) = CONST 
    0x430: v430 = MLOAD v42e(0x40)
    0x434: MSTORE v430, v132a
    0x435: v435(0x20) = CONST 
    0x437: v437 = ADD v435(0x20), v430
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x440: v440 = SUB v437, v43d
    0x442: RETURN v43d, v440

}

function totalSaleSupply()() public {
    Begin block 0x443
    prev=[], succ=[0x44b, 0x44f]
    =================================
    0x444: v444 = CALLVALUE 
    0x446: v446 = ISZERO v444
    0x447: v447(0x44f) = CONST 
    0x44a: JUMPI v447(0x44f), v446

    Begin block 0x44b
    prev=[0x443], succ=[]
    =================================
    0x44b: v44b(0x0) = CONST 
    0x44e: REVERT v44b(0x0), v44b(0x0)

    Begin block 0x44f
    prev=[0x443], succ=[0x132d]
    =================================
    0x451: v451(0x458) = CONST 
    0x454: v454(0x132d) = CONST 
    0x457: JUMP v454(0x132d)

    Begin block 0x132d
    prev=[0x44f], succ=[0x458]
    =================================
    0x132e: v132e(0x4) = CONST 
    0x1330: v1330 = SLOAD v132e(0x4)
    0x1332: JUMP v451(0x458)

    Begin block 0x458
    prev=[0x132d], succ=[]
    =================================
    0x459: v459(0x40) = CONST 
    0x45b: v45b = MLOAD v459(0x40)
    0x45f: MSTORE v45b, v1330
    0x460: v460(0x20) = CONST 
    0x462: v462 = ADD v460(0x20), v45b
    0x466: v466(0x40) = CONST 
    0x468: v468 = MLOAD v466(0x40)
    0x46b: v46b = SUB v462, v468
    0x46d: RETURN v468, v46b

}

function acceptOwnership()() public {
    Begin block 0x46e
    prev=[], succ=[0x476, 0x47a]
    =================================
    0x46f: v46f = CALLVALUE 
    0x471: v471 = ISZERO v46f
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x46e], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x46e], succ=[0x1333]
    =================================
    0x47c: v47c(0x483) = CONST 
    0x47f: v47f(0x1333) = CONST 
    0x482: JUMP v47f(0x1333)

    Begin block 0x1333
    prev=[0x47a], succ=[0x138c, 0x1390]
    =================================
    0x1334: v1334(0x2) = CONST 
    0x1336: v1336(0x0) = CONST 
    0x1339: v1339 = SLOAD v1334(0x2)
    0x133b: v133b(0x100) = CONST 
    0x133e: v133e(0x1) = EXP v133b(0x100), v1336(0x0)
    0x1340: v1340 = DIV v1339, v133e(0x1)
    0x1341: v1341(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1356: v1356 = AND v1341(0xffffffffffffffffffffffffffffffffffffffff), v1340
    0x1358: v1358(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x136d: v136d = AND v1358(0xffffffffffffffffffffffffffffffffffffffff), v1356
    0x136e: v136e = CALLER 
    0x136f: v136f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1384: v1384 = AND v136f(0xffffffffffffffffffffffffffffffffffffffff), v136e
    0x1385: v1385 = EQ v1384, v136d
    0x1386: v1386 = ISZERO v1385
    0x1387: v1387 = ISZERO v1386
    0x1388: v1388(0x1390) = CONST 
    0x138b: JUMPI v1388(0x1390), v1387

    Begin block 0x138c
    prev=[0x1333], succ=[]
    =================================
    0x138c: v138c(0x0) = CONST 
    0x138f: REVERT v138c(0x0), v138c(0x0)

    Begin block 0x1390
    prev=[0x1333], succ=[0x483]
    =================================
    0x1391: v1391(0x2) = CONST 
    0x1393: v1393(0x0) = CONST 
    0x1396: v1396 = SLOAD v1391(0x2)
    0x1398: v1398(0x100) = CONST 
    0x139b: v139b(0x1) = EXP v1398(0x100), v1393(0x0)
    0x139d: v139d = DIV v1396, v139b(0x1)
    0x139e: v139e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b3: v13b3 = AND v139e(0xffffffffffffffffffffffffffffffffffffffff), v139d
    0x13b4: v13b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c9: v13c9 = AND v13b4(0xffffffffffffffffffffffffffffffffffffffff), v13b3
    0x13ca: v13ca(0x1) = CONST 
    0x13cc: v13cc(0x0) = CONST 
    0x13cf: v13cf = SLOAD v13ca(0x1)
    0x13d1: v13d1(0x100) = CONST 
    0x13d4: v13d4(0x1) = EXP v13d1(0x100), v13cc(0x0)
    0x13d6: v13d6 = DIV v13cf, v13d4(0x1)
    0x13d7: v13d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ec: v13ec = AND v13d7(0xffffffffffffffffffffffffffffffffffffffff), v13d6
    0x13ed: v13ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1402: v1402 = AND v13ed(0xffffffffffffffffffffffffffffffffffffffff), v13ec
    0x1403: v1403(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1424: v1424(0x40) = CONST 
    0x1426: v1426 = MLOAD v1424(0x40)
    0x1427: v1427(0x40) = CONST 
    0x1429: v1429 = MLOAD v1427(0x40)
    0x142c: v142c = SUB v1426, v1429
    0x142e: LOG3 v1429, v142c, v1403(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v1402, v13c9
    0x142f: v142f(0x2) = CONST 
    0x1431: v1431(0x0) = CONST 
    0x1434: v1434 = SLOAD v142f(0x2)
    0x1436: v1436(0x100) = CONST 
    0x1439: v1439(0x1) = EXP v1436(0x100), v1431(0x0)
    0x143b: v143b = DIV v1434, v1439(0x1)
    0x143c: v143c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1451: v1451 = AND v143c(0xffffffffffffffffffffffffffffffffffffffff), v143b
    0x1452: v1452(0x1) = CONST 
    0x1454: v1454(0x0) = CONST 
    0x1456: v1456(0x100) = CONST 
    0x1459: v1459(0x1) = EXP v1456(0x100), v1454(0x0)
    0x145b: v145b = SLOAD v1452(0x1)
    0x145d: v145d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1472: v1472(0xffffffffffffffffffffffffffffffffffffffff) = MUL v145d(0xffffffffffffffffffffffffffffffffffffffff), v1459(0x1)
    0x1473: v1473(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1472(0xffffffffffffffffffffffffffffffffffffffff)
    0x1474: v1474 = AND v1473(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v145b
    0x1477: v1477(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148c: v148c = AND v1477(0xffffffffffffffffffffffffffffffffffffffff), v1451
    0x148d: v148d = MUL v148c, v1459(0x1)
    0x148e: v148e = OR v148d, v1474
    0x1490: SSTORE v1452(0x1), v148e
    0x1493: JUMP v47c(0x483)

    Begin block 0x483
    prev=[0x1390], succ=[]
    =================================
    0x484: STOP 

}

function currentRoundSupply()() public {
    Begin block 0x485
    prev=[], succ=[0x48d, 0x491]
    =================================
    0x486: v486 = CALLVALUE 
    0x488: v488 = ISZERO v486
    0x489: v489(0x491) = CONST 
    0x48c: JUMPI v489(0x491), v488

    Begin block 0x48d
    prev=[0x485], succ=[]
    =================================
    0x48d: v48d(0x0) = CONST 
    0x490: REVERT v48d(0x0), v48d(0x0)

    Begin block 0x491
    prev=[0x485], succ=[0x1494]
    =================================
    0x493: v493(0x49a) = CONST 
    0x496: v496(0x1494) = CONST 
    0x499: JUMP v496(0x1494)

    Begin block 0x1494
    prev=[0x491], succ=[0x49a]
    =================================
    0x1495: v1495(0x11) = CONST 
    0x1497: v1497 = SLOAD v1495(0x11)
    0x1499: JUMP v493(0x49a)

    Begin block 0x49a
    prev=[0x1494], succ=[]
    =================================
    0x49b: v49b(0x40) = CONST 
    0x49d: v49d = MLOAD v49b(0x40)
    0x4a1: MSTORE v49d, v1497
    0x4a2: v4a2(0x20) = CONST 
    0x4a4: v4a4 = ADD v4a2(0x20), v49d
    0x4a8: v4a8(0x40) = CONST 
    0x4aa: v4aa = MLOAD v4a8(0x40)
    0x4ad: v4ad = SUB v4a4, v4aa
    0x4af: RETURN v4aa, v4ad

}

function tokenPrice()() public {
    Begin block 0x4b0
    prev=[], succ=[0x4b8, 0x4bc]
    =================================
    0x4b1: v4b1 = CALLVALUE 
    0x4b3: v4b3 = ISZERO v4b1
    0x4b4: v4b4(0x4bc) = CONST 
    0x4b7: JUMPI v4b4(0x4bc), v4b3

    Begin block 0x4b8
    prev=[0x4b0], succ=[]
    =================================
    0x4b8: v4b8(0x0) = CONST 
    0x4bb: REVERT v4b8(0x0), v4b8(0x0)

    Begin block 0x4bc
    prev=[0x4b0], succ=[0x149a]
    =================================
    0x4be: v4be(0x4c5) = CONST 
    0x4c1: v4c1(0x149a) = CONST 
    0x4c4: JUMP v4c1(0x149a)

    Begin block 0x149a
    prev=[0x4bc], succ=[0x4c5]
    =================================
    0x149b: v149b(0x6) = CONST 
    0x149d: v149d = SLOAD v149b(0x6)
    0x149f: JUMP v4be(0x4c5)

    Begin block 0x4c5
    prev=[0x149a], succ=[]
    =================================
    0x4c6: v4c6(0x40) = CONST 
    0x4c8: v4c8 = MLOAD v4c6(0x40)
    0x4cc: MSTORE v4c8, v149d
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf = ADD v4cd(0x20), v4c8
    0x4d3: v4d3(0x40) = CONST 
    0x4d5: v4d5 = MLOAD v4d3(0x40)
    0x4d8: v4d8 = SUB v4cf, v4d5
    0x4da: RETURN v4d5, v4d8

}

function maxICOSecondSupply()() public {
    Begin block 0x4db
    prev=[], succ=[0x4e3, 0x4e7]
    =================================
    0x4dc: v4dc = CALLVALUE 
    0x4de: v4de = ISZERO v4dc
    0x4df: v4df(0x4e7) = CONST 
    0x4e2: JUMPI v4df(0x4e7), v4de

    Begin block 0x4e3
    prev=[0x4db], succ=[]
    =================================
    0x4e3: v4e3(0x0) = CONST 
    0x4e6: REVERT v4e3(0x0), v4e3(0x0)

    Begin block 0x4e7
    prev=[0x4db], succ=[0x14a0]
    =================================
    0x4e9: v4e9(0x4f0) = CONST 
    0x4ec: v4ec(0x14a0) = CONST 
    0x4ef: JUMP v4ec(0x14a0)

    Begin block 0x14a0
    prev=[0x4e7], succ=[0x4f0]
    =================================
    0x14a1: v14a1(0xf) = CONST 
    0x14a3: v14a3 = SLOAD v14a1(0xf)
    0x14a5: JUMP v4e9(0x4f0)

    Begin block 0x4f0
    prev=[0x14a0], succ=[]
    =================================
    0x4f1: v4f1(0x40) = CONST 
    0x4f3: v4f3 = MLOAD v4f1(0x40)
    0x4f7: MSTORE v4f3, v14a3
    0x4f8: v4f8(0x20) = CONST 
    0x4fa: v4fa = ADD v4f8(0x20), v4f3
    0x4fe: v4fe(0x40) = CONST 
    0x500: v500 = MLOAD v4fe(0x40)
    0x503: v503 = SUB v4fa, v500
    0x505: RETURN v500, v503

}

function owner()() public {
    Begin block 0x506
    prev=[], succ=[0x50e, 0x512]
    =================================
    0x507: v507 = CALLVALUE 
    0x509: v509 = ISZERO v507
    0x50a: v50a(0x512) = CONST 
    0x50d: JUMPI v50a(0x512), v509

    Begin block 0x50e
    prev=[0x506], succ=[]
    =================================
    0x50e: v50e(0x0) = CONST 
    0x511: REVERT v50e(0x0), v50e(0x0)

    Begin block 0x512
    prev=[0x506], succ=[0x14a6]
    =================================
    0x514: v514(0x51b) = CONST 
    0x517: v517(0x14a6) = CONST 
    0x51a: JUMP v517(0x14a6)

    Begin block 0x14a6
    prev=[0x512], succ=[0x51b]
    =================================
    0x14a7: v14a7(0x1) = CONST 
    0x14a9: v14a9(0x0) = CONST 
    0x14ac: v14ac = SLOAD v14a7(0x1)
    0x14ae: v14ae(0x100) = CONST 
    0x14b1: v14b1(0x1) = EXP v14ae(0x100), v14a9(0x0)
    0x14b3: v14b3 = DIV v14ac, v14b1(0x1)
    0x14b4: v14b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c9: v14c9 = AND v14b4(0xffffffffffffffffffffffffffffffffffffffff), v14b3
    0x14cb: JUMP v514(0x51b)

    Begin block 0x51b
    prev=[0x14a6], succ=[]
    =================================
    0x51c: v51c(0x40) = CONST 
    0x51e: v51e = MLOAD v51c(0x40)
    0x521: v521(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x536: v536 = AND v521(0xffffffffffffffffffffffffffffffffffffffff), v14c9
    0x537: v537(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x54c: v54c = AND v537(0xffffffffffffffffffffffffffffffffffffffff), v536
    0x54e: MSTORE v51e, v54c
    0x54f: v54f(0x20) = CONST 
    0x551: v551 = ADD v54f(0x20), v51e
    0x555: v555(0x40) = CONST 
    0x557: v557 = MLOAD v555(0x40)
    0x55a: v55a = SUB v551, v557
    0x55c: RETURN v557, v55a

}

function setPrice(uint256)() public {
    Begin block 0x55d
    prev=[], succ=[0x565, 0x569]
    =================================
    0x55e: v55e = CALLVALUE 
    0x560: v560 = ISZERO v55e
    0x561: v561(0x569) = CONST 
    0x564: JUMPI v561(0x569), v560

    Begin block 0x565
    prev=[0x55d], succ=[]
    =================================
    0x565: v565(0x0) = CONST 
    0x568: REVERT v565(0x0), v565(0x0)

    Begin block 0x569
    prev=[0x55d], succ=[0x14cc]
    =================================
    0x56b: v56b(0x588) = CONST 
    0x56e: v56e(0x4) = CONST 
    0x571: v571 = CALLDATASIZE 
    0x572: v572 = SUB v571, v56e(0x4)
    0x574: v574 = ADD v56e(0x4), v572
    0x578: v578 = CALLDATALOAD v56e(0x4)
    0x57a: v57a(0x20) = CONST 
    0x57c: v57c(0x24) = ADD v57a(0x20), v56e(0x4)
    0x584: v584(0x14cc) = CONST 
    0x587: JUMP v584(0x14cc)

    Begin block 0x14cc
    prev=[0x569], succ=[0x1525, 0x1529]
    =================================
    0x14cd: v14cd(0x1) = CONST 
    0x14cf: v14cf(0x0) = CONST 
    0x14d2: v14d2 = SLOAD v14cd(0x1)
    0x14d4: v14d4(0x100) = CONST 
    0x14d7: v14d7(0x1) = EXP v14d4(0x100), v14cf(0x0)
    0x14d9: v14d9 = DIV v14d2, v14d7(0x1)
    0x14da: v14da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ef: v14ef = AND v14da(0xffffffffffffffffffffffffffffffffffffffff), v14d9
    0x14f1: v14f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1506: v1506 = AND v14f1(0xffffffffffffffffffffffffffffffffffffffff), v14ef
    0x1507: v1507 = CALLER 
    0x1508: v1508(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x151d: v151d = AND v1508(0xffffffffffffffffffffffffffffffffffffffff), v1507
    0x151e: v151e = EQ v151d, v1506
    0x151f: v151f = ISZERO v151e
    0x1520: v1520 = ISZERO v151f
    0x1521: v1521(0x1529) = CONST 
    0x1524: JUMPI v1521(0x1529), v1520

    Begin block 0x1525
    prev=[0x14cc], succ=[]
    =================================
    0x1525: v1525(0x0) = CONST 
    0x1528: REVERT v1525(0x0), v1525(0x0)

    Begin block 0x1529
    prev=[0x14cc], succ=[0x588]
    =================================
    0x152b: v152b(0x8) = CONST 
    0x152f: SSTORE v152b(0x8), v578
    0x1533: JUMP v56b(0x588)

    Begin block 0x588
    prev=[0x1529], succ=[]
    =================================
    0x589: STOP 

}

function totalFunds()() public {
    Begin block 0x58a
    prev=[], succ=[0x592, 0x596]
    =================================
    0x58b: v58b = CALLVALUE 
    0x58d: v58d = ISZERO v58b
    0x58e: v58e(0x596) = CONST 
    0x591: JUMPI v58e(0x596), v58d

    Begin block 0x592
    prev=[0x58a], succ=[]
    =================================
    0x592: v592(0x0) = CONST 
    0x595: REVERT v592(0x0), v592(0x0)

    Begin block 0x596
    prev=[0x58a], succ=[0x1534]
    =================================
    0x598: v598(0x59f) = CONST 
    0x59b: v59b(0x1534) = CONST 
    0x59e: JUMP v59b(0x1534)

    Begin block 0x1534
    prev=[0x596], succ=[0x59f]
    =================================
    0x1535: v1535(0x5) = CONST 
    0x1537: v1537 = SLOAD v1535(0x5)
    0x1539: JUMP v598(0x59f)

    Begin block 0x59f
    prev=[0x1534], succ=[]
    =================================
    0x5a0: v5a0(0x40) = CONST 
    0x5a2: v5a2 = MLOAD v5a0(0x40)
    0x5a6: MSTORE v5a2, v1537
    0x5a7: v5a7(0x20) = CONST 
    0x5a9: v5a9 = ADD v5a7(0x20), v5a2
    0x5ad: v5ad(0x40) = CONST 
    0x5af: v5af = MLOAD v5ad(0x40)
    0x5b2: v5b2 = SUB v5a9, v5af
    0x5b4: RETURN v5af, v5b2

}

function currentPrice()() public {
    Begin block 0x5b5
    prev=[], succ=[0x5bd, 0x5c1]
    =================================
    0x5b6: v5b6 = CALLVALUE 
    0x5b8: v5b8 = ISZERO v5b6
    0x5b9: v5b9(0x5c1) = CONST 
    0x5bc: JUMPI v5b9(0x5c1), v5b8

    Begin block 0x5bd
    prev=[0x5b5], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x5c1
    prev=[0x5b5], succ=[0x153a]
    =================================
    0x5c3: v5c3(0x5ca) = CONST 
    0x5c6: v5c6(0x153a) = CONST 
    0x5c9: JUMP v5c6(0x153a)

    Begin block 0x153a
    prev=[0x5c1], succ=[0x5ca]
    =================================
    0x153b: v153b(0x8) = CONST 
    0x153d: v153d = SLOAD v153b(0x8)
    0x153f: JUMP v5c3(0x5ca)

    Begin block 0x5ca
    prev=[0x153a], succ=[]
    =================================
    0x5cb: v5cb(0x40) = CONST 
    0x5cd: v5cd = MLOAD v5cb(0x40)
    0x5d1: MSTORE v5cd, v153d
    0x5d2: v5d2(0x20) = CONST 
    0x5d4: v5d4 = ADD v5d2(0x20), v5cd
    0x5d8: v5d8(0x40) = CONST 
    0x5da: v5da = MLOAD v5d8(0x40)
    0x5dd: v5dd = SUB v5d4, v5da
    0x5df: RETURN v5da, v5dd

}

function maxPreICOSupply()() public {
    Begin block 0x5e0
    prev=[], succ=[0x5e8, 0x5ec]
    =================================
    0x5e1: v5e1 = CALLVALUE 
    0x5e3: v5e3 = ISZERO v5e1
    0x5e4: v5e4(0x5ec) = CONST 
    0x5e7: JUMPI v5e4(0x5ec), v5e3

    Begin block 0x5e8
    prev=[0x5e0], succ=[]
    =================================
    0x5e8: v5e8(0x0) = CONST 
    0x5eb: REVERT v5e8(0x0), v5e8(0x0)

    Begin block 0x5ec
    prev=[0x5e0], succ=[0x1540]
    =================================
    0x5ee: v5ee(0x5f5) = CONST 
    0x5f1: v5f1(0x1540) = CONST 
    0x5f4: JUMP v5f1(0x1540)

    Begin block 0x1540
    prev=[0x5ec], succ=[0x5f5]
    =================================
    0x1541: v1541(0xd) = CONST 
    0x1543: v1543 = SLOAD v1541(0xd)
    0x1545: JUMP v5ee(0x5f5)

    Begin block 0x5f5
    prev=[0x1540], succ=[]
    =================================
    0x5f6: v5f6(0x40) = CONST 
    0x5f8: v5f8 = MLOAD v5f6(0x40)
    0x5fc: MSTORE v5f8, v1543
    0x5fd: v5fd(0x20) = CONST 
    0x5ff: v5ff = ADD v5fd(0x20), v5f8
    0x603: v603(0x40) = CONST 
    0x605: v605 = MLOAD v603(0x40)
    0x608: v608 = SUB v5ff, v605
    0x60a: RETURN v605, v608

}

function maxICOFirstSupply()() public {
    Begin block 0x60b
    prev=[], succ=[0x613, 0x617]
    =================================
    0x60c: v60c = CALLVALUE 
    0x60e: v60e = ISZERO v60c
    0x60f: v60f(0x617) = CONST 
    0x612: JUMPI v60f(0x617), v60e

    Begin block 0x613
    prev=[0x60b], succ=[]
    =================================
    0x613: v613(0x0) = CONST 
    0x616: REVERT v613(0x0), v613(0x0)

    Begin block 0x617
    prev=[0x60b], succ=[0x1546]
    =================================
    0x619: v619(0x620) = CONST 
    0x61c: v61c(0x1546) = CONST 
    0x61f: JUMP v61c(0x1546)

    Begin block 0x1546
    prev=[0x617], succ=[0x620]
    =================================
    0x1547: v1547(0xe) = CONST 
    0x1549: v1549 = SLOAD v1547(0xe)
    0x154b: JUMP v619(0x620)

    Begin block 0x620
    prev=[0x1546], succ=[]
    =================================
    0x621: v621(0x40) = CONST 
    0x623: v623 = MLOAD v621(0x40)
    0x627: MSTORE v623, v1549
    0x628: v628(0x20) = CONST 
    0x62a: v62a = ADD v628(0x20), v623
    0x62e: v62e(0x40) = CONST 
    0x630: v630 = MLOAD v62e(0x40)
    0x633: v633 = SUB v62a, v630
    0x635: RETURN v630, v633

}

function maxICOThirdSupply()() public {
    Begin block 0x636
    prev=[], succ=[0x63e, 0x642]
    =================================
    0x637: v637 = CALLVALUE 
    0x639: v639 = ISZERO v637
    0x63a: v63a(0x642) = CONST 
    0x63d: JUMPI v63a(0x642), v639

    Begin block 0x63e
    prev=[0x636], succ=[]
    =================================
    0x63e: v63e(0x0) = CONST 
    0x641: REVERT v63e(0x0), v63e(0x0)

    Begin block 0x642
    prev=[0x636], succ=[0x154c]
    =================================
    0x644: v644(0x64b) = CONST 
    0x647: v647(0x154c) = CONST 
    0x64a: JUMP v647(0x154c)

    Begin block 0x154c
    prev=[0x642], succ=[0x64b]
    =================================
    0x154d: v154d(0x10) = CONST 
    0x154f: v154f = SLOAD v154d(0x10)
    0x1551: JUMP v644(0x64b)

    Begin block 0x64b
    prev=[0x154c], succ=[]
    =================================
    0x64c: v64c(0x40) = CONST 
    0x64e: v64e = MLOAD v64c(0x40)
    0x652: MSTORE v64e, v154f
    0x653: v653(0x20) = CONST 
    0x655: v655 = ADD v653(0x20), v64e
    0x659: v659(0x40) = CONST 
    0x65b: v65b = MLOAD v659(0x40)
    0x65e: v65e = SUB v655, v65b
    0x660: RETURN v65b, v65e

}

function initialize(address)() public {
    Begin block 0x661
    prev=[], succ=[0x669, 0x66d]
    =================================
    0x662: v662 = CALLVALUE 
    0x664: v664 = ISZERO v662
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x661], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x661], succ=[0x6a2]
    =================================
    0x66f: v66f(0x6a2) = CONST 
    0x672: v672(0x4) = CONST 
    0x675: v675 = CALLDATASIZE 
    0x676: v676 = SUB v675, v672(0x4)
    0x678: v678 = ADD v672(0x4), v676
    0x67c: v67c = CALLDATALOAD v672(0x4)
    0x67d: v67d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x692: v692 = AND v67d(0xffffffffffffffffffffffffffffffffffffffff), v67c
    0x694: v694(0x20) = CONST 
    0x696: v696(0x24) = ADD v694(0x20), v672(0x4)
    0x69e: v69e(0x1552) = CONST 
    0x6a1: CALLPRIVATE v69e(0x1552), v692, v66f(0x6a2)

    Begin block 0x6a2
    prev=[0x66d], succ=[]
    =================================
    0x6a3: STOP 

}

function mintPresale(address,uint256)() public {
    Begin block 0x6a4
    prev=[], succ=[0x6ac, 0x6b0]
    =================================
    0x6a5: v6a5 = CALLVALUE 
    0x6a7: v6a7 = ISZERO v6a5
    0x6a8: v6a8(0x6b0) = CONST 
    0x6ab: JUMPI v6a8(0x6b0), v6a7

    Begin block 0x6ac
    prev=[0x6a4], succ=[]
    =================================
    0x6ac: v6ac(0x0) = CONST 
    0x6af: REVERT v6ac(0x0), v6ac(0x0)

    Begin block 0x6b0
    prev=[0x6a4], succ=[0x6ef]
    =================================
    0x6b2: v6b2(0x6ef) = CONST 
    0x6b5: v6b5(0x4) = CONST 
    0x6b8: v6b8 = CALLDATASIZE 
    0x6b9: v6b9 = SUB v6b8, v6b5(0x4)
    0x6bb: v6bb = ADD v6b5(0x4), v6b9
    0x6bf: v6bf = CALLDATALOAD v6b5(0x4)
    0x6c0: v6c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d5: v6d5 = AND v6c0(0xffffffffffffffffffffffffffffffffffffffff), v6bf
    0x6d7: v6d7(0x20) = CONST 
    0x6d9: v6d9(0x24) = ADD v6d7(0x20), v6b5(0x4)
    0x6df: v6df = CALLDATALOAD v6d9(0x24)
    0x6e1: v6e1(0x20) = CONST 
    0x6e3: v6e3(0x44) = ADD v6e1(0x20), v6d9(0x24)
    0x6eb: v6eb(0x169d) = CONST 
    0x6ee: CALLPRIVATE v6eb(0x169d), v6df, v6d5, v6b2(0x6ef)

    Begin block 0x6ef
    prev=[0x6b0], succ=[]
    =================================
    0x6f0: STOP 

}

function foundersAmount()() public {
    Begin block 0x6f1
    prev=[], succ=[0x6f9, 0x6fd]
    =================================
    0x6f2: v6f2 = CALLVALUE 
    0x6f4: v6f4 = ISZERO v6f2
    0x6f5: v6f5(0x6fd) = CONST 
    0x6f8: JUMPI v6f5(0x6fd), v6f4

    Begin block 0x6f9
    prev=[0x6f1], succ=[]
    =================================
    0x6f9: v6f9(0x0) = CONST 
    0x6fc: REVERT v6f9(0x0), v6f9(0x0)

    Begin block 0x6fd
    prev=[0x6f1], succ=[0x1788]
    =================================
    0x6ff: v6ff(0x706) = CONST 
    0x702: v702(0x1788) = CONST 
    0x705: JUMP v702(0x1788)

    Begin block 0x1788
    prev=[0x6fd], succ=[0x706]
    =================================
    0x1789: v1789(0xc) = CONST 
    0x178b: v178b = SLOAD v1789(0xc)
    0x178d: JUMP v6ff(0x706)

    Begin block 0x706
    prev=[0x1788], succ=[]
    =================================
    0x707: v707(0x40) = CONST 
    0x709: v709 = MLOAD v707(0x40)
    0x70d: MSTORE v709, v178b
    0x70e: v70e(0x20) = CONST 
    0x710: v710 = ADD v70e(0x20), v709
    0x714: v714(0x40) = CONST 
    0x716: v716 = MLOAD v714(0x40)
    0x719: v719 = SUB v710, v716
    0x71b: RETURN v716, v719

}

function transferOwnership(address)() public {
    Begin block 0x71c
    prev=[], succ=[0x724, 0x728]
    =================================
    0x71d: v71d = CALLVALUE 
    0x71f: v71f = ISZERO v71d
    0x720: v720(0x728) = CONST 
    0x723: JUMPI v720(0x728), v71f

    Begin block 0x724
    prev=[0x71c], succ=[]
    =================================
    0x724: v724(0x0) = CONST 
    0x727: REVERT v724(0x0), v724(0x0)

    Begin block 0x728
    prev=[0x71c], succ=[0x178e]
    =================================
    0x72a: v72a(0x75d) = CONST 
    0x72d: v72d(0x4) = CONST 
    0x730: v730 = CALLDATASIZE 
    0x731: v731 = SUB v730, v72d(0x4)
    0x733: v733 = ADD v72d(0x4), v731
    0x737: v737 = CALLDATALOAD v72d(0x4)
    0x738: v738(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74d: v74d = AND v738(0xffffffffffffffffffffffffffffffffffffffff), v737
    0x74f: v74f(0x20) = CONST 
    0x751: v751(0x24) = ADD v74f(0x20), v72d(0x4)
    0x759: v759(0x178e) = CONST 
    0x75c: JUMP v759(0x178e)

    Begin block 0x178e
    prev=[0x728], succ=[0x17e7, 0x17eb]
    =================================
    0x178f: v178f(0x1) = CONST 
    0x1791: v1791(0x0) = CONST 
    0x1794: v1794 = SLOAD v178f(0x1)
    0x1796: v1796(0x100) = CONST 
    0x1799: v1799(0x1) = EXP v1796(0x100), v1791(0x0)
    0x179b: v179b = DIV v1794, v1799(0x1)
    0x179c: v179c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17b1: v17b1 = AND v179c(0xffffffffffffffffffffffffffffffffffffffff), v179b
    0x17b3: v17b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c8: v17c8 = AND v17b3(0xffffffffffffffffffffffffffffffffffffffff), v17b1
    0x17c9: v17c9 = CALLER 
    0x17ca: v17ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17df: v17df = AND v17ca(0xffffffffffffffffffffffffffffffffffffffff), v17c9
    0x17e0: v17e0 = EQ v17df, v17c8
    0x17e1: v17e1 = ISZERO v17e0
    0x17e2: v17e2 = ISZERO v17e1
    0x17e3: v17e3(0x17eb) = CONST 
    0x17e6: JUMPI v17e3(0x17eb), v17e2

    Begin block 0x17e7
    prev=[0x178e], succ=[]
    =================================
    0x17e7: v17e7(0x0) = CONST 
    0x17ea: REVERT v17e7(0x0), v17e7(0x0)

    Begin block 0x17eb
    prev=[0x178e], succ=[0x75d]
    =================================
    0x17ed: v17ed(0x2) = CONST 
    0x17ef: v17ef(0x0) = CONST 
    0x17f1: v17f1(0x100) = CONST 
    0x17f4: v17f4(0x1) = EXP v17f1(0x100), v17ef(0x0)
    0x17f6: v17f6 = SLOAD v17ed(0x2)
    0x17f8: v17f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x180d: v180d(0xffffffffffffffffffffffffffffffffffffffff) = MUL v17f8(0xffffffffffffffffffffffffffffffffffffffff), v17f4(0x1)
    0x180e: v180e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v180d(0xffffffffffffffffffffffffffffffffffffffff)
    0x180f: v180f = AND v180e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v17f6
    0x1812: v1812(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1827: v1827 = AND v1812(0xffffffffffffffffffffffffffffffffffffffff), v74d
    0x1828: v1828 = MUL v1827, v17f4(0x1)
    0x1829: v1829 = OR v1828, v180f
    0x182b: SSTORE v17ed(0x2), v1829
    0x182f: JUMP v72a(0x75d)

    Begin block 0x75d
    prev=[0x17eb], succ=[]
    =================================
    0x75e: STOP 

}

function token()() public {
    Begin block 0x75f
    prev=[], succ=[0x767, 0x76b]
    =================================
    0x760: v760 = CALLVALUE 
    0x762: v762 = ISZERO v760
    0x763: v763(0x76b) = CONST 
    0x766: JUMPI v763(0x76b), v762

    Begin block 0x767
    prev=[0x75f], succ=[]
    =================================
    0x767: v767(0x0) = CONST 
    0x76a: REVERT v767(0x0), v767(0x0)

    Begin block 0x76b
    prev=[0x75f], succ=[0x1830]
    =================================
    0x76d: v76d(0x774) = CONST 
    0x770: v770(0x1830) = CONST 
    0x773: JUMP v770(0x1830)

    Begin block 0x1830
    prev=[0x76b], succ=[0x774]
    =================================
    0x1831: v1831(0x3) = CONST 
    0x1833: v1833(0x0) = CONST 
    0x1836: v1836 = SLOAD v1831(0x3)
    0x1838: v1838(0x100) = CONST 
    0x183b: v183b(0x1) = EXP v1838(0x100), v1833(0x0)
    0x183d: v183d = DIV v1836, v183b(0x1)
    0x183e: v183e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1853: v1853 = AND v183e(0xffffffffffffffffffffffffffffffffffffffff), v183d
    0x1855: JUMP v76d(0x774)

    Begin block 0x774
    prev=[0x1830], succ=[]
    =================================
    0x775: v775(0x40) = CONST 
    0x777: v777 = MLOAD v775(0x40)
    0x77a: v77a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x78f: v78f = AND v77a(0xffffffffffffffffffffffffffffffffffffffff), v1853
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a5: v7a5 = AND v790(0xffffffffffffffffffffffffffffffffffffffff), v78f
    0x7a7: MSTORE v777, v7a5
    0x7a8: v7a8(0x20) = CONST 
    0x7aa: v7aa = ADD v7a8(0x20), v777
    0x7ae: v7ae(0x40) = CONST 
    0x7b0: v7b0 = MLOAD v7ae(0x40)
    0x7b3: v7b3 = SUB v7aa, v7b0
    0x7b5: RETURN v7b0, v7b3

}

function burn(uint256,address)() public {
    Begin block 0x7b6
    prev=[], succ=[0x7be, 0x7c2]
    =================================
    0x7b7: v7b7 = CALLVALUE 
    0x7b9: v7b9 = ISZERO v7b7
    0x7ba: v7ba(0x7c2) = CONST 
    0x7bd: JUMPI v7ba(0x7c2), v7b9

    Begin block 0x7be
    prev=[0x7b6], succ=[]
    =================================
    0x7be: v7be(0x0) = CONST 
    0x7c1: REVERT v7be(0x0), v7be(0x0)

    Begin block 0x7c2
    prev=[0x7b6], succ=[0x1856]
    =================================
    0x7c4: v7c4(0x801) = CONST 
    0x7c7: v7c7(0x4) = CONST 
    0x7ca: v7ca = CALLDATASIZE 
    0x7cb: v7cb = SUB v7ca, v7c7(0x4)
    0x7cd: v7cd = ADD v7c7(0x4), v7cb
    0x7d1: v7d1 = CALLDATALOAD v7c7(0x4)
    0x7d3: v7d3(0x20) = CONST 
    0x7d5: v7d5(0x24) = ADD v7d3(0x20), v7c7(0x4)
    0x7db: v7db = CALLDATALOAD v7d5(0x24)
    0x7dc: v7dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7f1: v7f1 = AND v7dc(0xffffffffffffffffffffffffffffffffffffffff), v7db
    0x7f3: v7f3(0x20) = CONST 
    0x7f5: v7f5(0x44) = ADD v7f3(0x20), v7d5(0x24)
    0x7fd: v7fd(0x1856) = CONST 
    0x800: JUMP v7fd(0x1856)

    Begin block 0x1856
    prev=[0x7c2], succ=[0x18af, 0x18b3]
    =================================
    0x1857: v1857(0x1) = CONST 
    0x1859: v1859(0x0) = CONST 
    0x185c: v185c = SLOAD v1857(0x1)
    0x185e: v185e(0x100) = CONST 
    0x1861: v1861(0x1) = EXP v185e(0x100), v1859(0x0)
    0x1863: v1863 = DIV v185c, v1861(0x1)
    0x1864: v1864(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1879: v1879 = AND v1864(0xffffffffffffffffffffffffffffffffffffffff), v1863
    0x187b: v187b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1890: v1890 = AND v187b(0xffffffffffffffffffffffffffffffffffffffff), v1879
    0x1891: v1891 = CALLER 
    0x1892: v1892(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a7: v18a7 = AND v1892(0xffffffffffffffffffffffffffffffffffffffff), v1891
    0x18a8: v18a8 = EQ v18a7, v1890
    0x18a9: v18a9 = ISZERO v18a8
    0x18aa: v18aa = ISZERO v18a9
    0x18ab: v18ab(0x18b3) = CONST 
    0x18ae: JUMPI v18ab(0x18b3), v18aa

    Begin block 0x18af
    prev=[0x1856], succ=[]
    =================================
    0x18af: v18af(0x0) = CONST 
    0x18b2: REVERT v18af(0x0), v18af(0x0)

    Begin block 0x18b3
    prev=[0x1856], succ=[0x1974, 0x1978]
    =================================
    0x18b4: v18b4(0x3) = CONST 
    0x18b6: v18b6(0x0) = CONST 
    0x18b9: v18b9 = SLOAD v18b4(0x3)
    0x18bb: v18bb(0x100) = CONST 
    0x18be: v18be(0x1) = EXP v18bb(0x100), v18b6(0x0)
    0x18c0: v18c0 = DIV v18b9, v18be(0x1)
    0x18c1: v18c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18d6: v18d6 = AND v18c1(0xffffffffffffffffffffffffffffffffffffffff), v18c0
    0x18d7: v18d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ec: v18ec = AND v18d7(0xffffffffffffffffffffffffffffffffffffffff), v18d6
    0x18ed: v18ed(0xfcd3533c) = CONST 
    0x18f4: v18f4(0x40) = CONST 
    0x18f6: v18f6 = MLOAD v18f4(0x40)
    0x18f8: v18f8(0xffffffff) = CONST 
    0x18fd: v18fd(0xfcd3533c) = AND v18f8(0xffffffff), v18ed(0xfcd3533c)
    0x18fe: v18fe(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x191c: v191c(0xfcd3533c00000000000000000000000000000000000000000000000000000000) = MUL v18fe(0x100000000000000000000000000000000000000000000000000000000), v18fd(0xfcd3533c)
    0x191e: MSTORE v18f6, v191c(0xfcd3533c00000000000000000000000000000000000000000000000000000000)
    0x191f: v191f(0x4) = CONST 
    0x1921: v1921 = ADD v191f(0x4), v18f6
    0x1925: MSTORE v1921, v7d1
    0x1926: v1926(0x20) = CONST 
    0x1928: v1928 = ADD v1926(0x20), v1921
    0x192a: v192a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x193f: v193f = AND v192a(0xffffffffffffffffffffffffffffffffffffffff), v7f1
    0x1940: v1940(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1955: v1955 = AND v1940(0xffffffffffffffffffffffffffffffffffffffff), v193f
    0x1957: MSTORE v1928, v1955
    0x1958: v1958(0x20) = CONST 
    0x195a: v195a = ADD v1958(0x20), v1928
    0x195f: v195f(0x20) = CONST 
    0x1961: v1961(0x40) = CONST 
    0x1963: v1963 = MLOAD v1961(0x40)
    0x1966: v1966 = SUB v195a, v1963
    0x1968: v1968(0x0) = CONST 
    0x196c: v196c = EXTCODESIZE v18ec
    0x196d: v196d = ISZERO v196c
    0x196f: v196f = ISZERO v196d
    0x1970: v1970(0x1978) = CONST 
    0x1973: JUMPI v1970(0x1978), v196f

    Begin block 0x1974
    prev=[0x18b3], succ=[]
    =================================
    0x1974: v1974(0x0) = CONST 
    0x1977: REVERT v1974(0x0), v1974(0x0)

    Begin block 0x1978
    prev=[0x18b3], succ=[0x1983, 0x198c]
    =================================
    0x197a: v197a = GAS 
    0x197b: v197b = CALL v197a, v18ec, v1968(0x0), v1963, v1966, v1963, v195f(0x20)
    0x197c: v197c = ISZERO v197b
    0x197e: v197e = ISZERO v197c
    0x197f: v197f(0x198c) = CONST 
    0x1982: JUMPI v197f(0x198c), v197e

    Begin block 0x1983
    prev=[0x1978], succ=[]
    =================================
    0x1983: v1983 = RETURNDATASIZE 
    0x1984: v1984(0x0) = CONST 
    0x1987: RETURNDATACOPY v1984(0x0), v1984(0x0), v1983
    0x1988: v1988 = RETURNDATASIZE 
    0x1989: v1989(0x0) = CONST 
    0x198b: REVERT v1989(0x0), v1988

    Begin block 0x198c
    prev=[0x1978], succ=[0x199e, 0x19a2]
    =================================
    0x1991: v1991(0x40) = CONST 
    0x1993: v1993 = MLOAD v1991(0x40)
    0x1994: v1994 = RETURNDATASIZE 
    0x1995: v1995(0x20) = CONST 
    0x1998: v1998 = LT v1994, v1995(0x20)
    0x1999: v1999 = ISZERO v1998
    0x199a: v199a(0x19a2) = CONST 
    0x199d: JUMPI v199a(0x19a2), v1999

    Begin block 0x199e
    prev=[0x198c], succ=[]
    =================================
    0x199e: v199e(0x0) = CONST 
    0x19a1: REVERT v199e(0x0), v199e(0x0)

    Begin block 0x19a2
    prev=[0x198c], succ=[0x19ba, 0x19be]
    =================================
    0x19a4: v19a4 = ADD v1993, v1994
    0x19a8: v19a8 = MLOAD v1993
    0x19aa: v19aa(0x20) = CONST 
    0x19ac: v19ac = ADD v19aa(0x20), v1993
    0x19b4: v19b4 = ISZERO v19a8
    0x19b5: v19b5 = ISZERO v19b4
    0x19b6: v19b6(0x19be) = CONST 
    0x19b9: JUMPI v19b6(0x19be), v19b5

    Begin block 0x19ba
    prev=[0x19a2], succ=[]
    =================================
    0x19ba: v19ba(0x0) = CONST 
    0x19bd: REVERT v19ba(0x0), v19ba(0x0)

    Begin block 0x19be
    prev=[0x19a2], succ=[0x1db5]
    =================================
    0x19bf: v19bf(0x19d3) = CONST 
    0x19c3: v19c3(0x4) = CONST 
    0x19c5: v19c5 = SLOAD v19c3(0x4)
    0x19c6: v19c6(0x1db5) = CONST 
    0x19cc: v19cc(0xffffffff) = CONST 
    0x19d1: v19d1(0x1db5) = AND v19cc(0xffffffff), v19c6(0x1db5)
    0x19d2: JUMP v19d1(0x1db5)

    Begin block 0x1db5
    prev=[0x19be], succ=[0x1dc2, 0x1dc3]
    =================================
    0x1db6: v1db6(0x0) = CONST 
    0x1dba: v1dba = GT v7d1, v19c5
    0x1dbb: v1dbb = ISZERO v1dba
    0x1dbc: v1dbc = ISZERO v1dbb
    0x1dbd: v1dbd = ISZERO v1dbc
    0x1dbe: v1dbe(0x1dc3) = CONST 
    0x1dc1: JUMPI v1dbe(0x1dc3), v1dbd

    Begin block 0x1dc2
    prev=[0x1db5], succ=[]
    =================================
    0x1dc2: THROW 

    Begin block 0x1dc3
    prev=[0x1db5], succ=[0x19d3]
    =================================
    0x1dc6: v1dc6 = SUB v19c5, v7d1
    0x1dcd: JUMP v19bf(0x19d3)

    Begin block 0x19d3
    prev=[0x1dc3], succ=[0x801]
    =================================
    0x19d4: v19d4(0x4) = CONST 
    0x19d8: SSTORE v19d4(0x4), v1dc6
    0x19dd: JUMP v7c4(0x801)

    Begin block 0x801
    prev=[0x19d3], succ=[]
    =================================
    0x802: STOP 

}

function 0xb21(vb21arg0, vb21arg1, vb21arg2) private {
    Begin block 0xb21
    prev=[], succ=[0xb7a, 0xb7e]
    =================================
    0xb22: vb22(0x1) = CONST 
    0xb24: vb24(0x0) = CONST 
    0xb27: vb27 = SLOAD vb22(0x1)
    0xb29: vb29(0x100) = CONST 
    0xb2c: vb2c(0x1) = EXP vb29(0x100), vb24(0x0)
    0xb2e: vb2e = DIV vb27, vb2c(0x1)
    0xb2f: vb2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb44: vb44 = AND vb2f(0xffffffffffffffffffffffffffffffffffffffff), vb2e
    0xb46: vb46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5b: vb5b = AND vb46(0xffffffffffffffffffffffffffffffffffffffff), vb44
    0xb5c: vb5c = CALLER 
    0xb5d: vb5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb72: vb72 = AND vb5d(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb73: vb73 = EQ vb72, vb5b
    0xb74: vb74 = ISZERO vb73
    0xb75: vb75 = ISZERO vb74
    0xb76: vb76(0xb7e) = CONST 
    0xb79: JUMPI vb76(0xb7e), vb75

    Begin block 0xb7a
    prev=[0xb21], succ=[]
    =================================
    0xb7a: vb7a(0x0) = CONST 
    0xb7d: REVERT vb7a(0x0), vb7a(0x0)

    Begin block 0xb7e
    prev=[0xb21], succ=[0xb8a, 0xb8b]
    =================================
    0xb7f: vb7f(0x0) = CONST 
    0xb81: vb81(0x9) = CONST 
    0xb84: vb84(0x0) = GT vb7f(0x0), vb81(0x9)
    0xb85: vb85(0x1) = ISZERO vb84(0x0)
    0xb86: vb86(0xb8b) = CONST 
    0xb89: JUMPI vb86(0xb8b), vb85(0x1)

    Begin block 0xb8a
    prev=[0xb7e], succ=[]
    =================================
    0xb8a: THROW 

    Begin block 0xb8b
    prev=[0xb7e], succ=[0xba5, 0xba6]
    =================================
    0xb8c: vb8c(0x2) = CONST 
    0xb8e: vb8e(0x14) = CONST 
    0xb91: vb91 = SLOAD vb8c(0x2)
    0xb93: vb93(0x100) = CONST 
    0xb96: vb96(0x10000000000000000000000000000000000000000) = EXP vb93(0x100), vb8e(0x14)
    0xb98: vb98 = DIV vb91, vb96(0x10000000000000000000000000000000000000000)
    0xb99: vb99(0xff) = CONST 
    0xb9b: vb9b = AND vb99(0xff), vb98
    0xb9c: vb9c(0x9) = CONST 
    0xb9f: vb9f = GT vb9b, vb9c(0x9)
    0xba0: vba0 = ISZERO vb9f
    0xba1: vba1(0xba6) = CONST 
    0xba4: JUMPI vba1(0xba6), vba0

    Begin block 0xba5
    prev=[0xb8b], succ=[]
    =================================
    0xba5: THROW 

    Begin block 0xba6
    prev=[0xb8b], succ=[0xbae, 0xbc9]
    =================================
    0xba7: vba7 = EQ vb9b, vb7f(0x0)
    0xba9: vba9 = ISZERO vba7
    0xbaa: vbaa(0xbc9) = CONST 
    0xbad: JUMPI vbaa(0xbc9), vba9

    Begin block 0xbae
    prev=[0xba6], succ=[0xbba, 0xbbb]
    =================================
    0xbaf: vbaf(0x1) = CONST 
    0xbb1: vbb1(0x9) = CONST 
    0xbb4: vbb4(0x0) = GT vbaf(0x1), vbb1(0x9)
    0xbb5: vbb5(0x1) = ISZERO vbb4(0x0)
    0xbb6: vbb6(0xbbb) = CONST 
    0xbb9: JUMPI vbb6(0xbbb), vbb5(0x1)

    Begin block 0xbba
    prev=[0xbae], succ=[]
    =================================
    0xbba: THROW 

    Begin block 0xbbb
    prev=[0xbae], succ=[0xbc6, 0xbc7]
    =================================
    0xbbd: vbbd(0x9) = CONST 
    0xbc0: vbc0 = GT vb21arg1, vbbd(0x9)
    0xbc1: vbc1 = ISZERO vbc0
    0xbc2: vbc2(0xbc7) = CONST 
    0xbc5: JUMPI vbc2(0xbc7), vbc1

    Begin block 0xbc6
    prev=[0xbbb], succ=[]
    =================================
    0xbc6: THROW 

    Begin block 0xbc7
    prev=[0xbbb], succ=[0xbc9]
    =================================
    0xbc8: vbc8 = EQ vb21arg1, vbaf(0x1)
    0x59e4: v59e4(0xbc9) = CONST 
    0x5a04: JUMP v59e4(0xbc9)

    Begin block 0xbc9
    prev=[0xba6, 0xbc7], succ=[0xbcf, 0xc1b]
    =================================
    0xbc9_0x0: vbc9_0 = PHI vba7, vbc8
    0xbcb: vbcb(0xc1b) = CONST 
    0xbce: JUMPI vbcb(0xc1b), vbc9_0

    Begin block 0xbcf
    prev=[0xbc9], succ=[0xbdb, 0xbdc]
    =================================
    0xbd0: vbd0(0x1) = CONST 
    0xbd2: vbd2(0x9) = CONST 
    0xbd5: vbd5(0x0) = GT vbd0(0x1), vbd2(0x9)
    0xbd6: vbd6(0x1) = ISZERO vbd5(0x0)
    0xbd7: vbd7(0xbdc) = CONST 
    0xbda: JUMPI vbd7(0xbdc), vbd6(0x1)

    Begin block 0xbdb
    prev=[0xbcf], succ=[]
    =================================
    0xbdb: THROW 

    Begin block 0xbdc
    prev=[0xbcf], succ=[0xbf6, 0xbf7]
    =================================
    0xbdd: vbdd(0x2) = CONST 
    0xbdf: vbdf(0x14) = CONST 
    0xbe2: vbe2 = SLOAD vbdd(0x2)
    0xbe4: vbe4(0x100) = CONST 
    0xbe7: vbe7(0x10000000000000000000000000000000000000000) = EXP vbe4(0x100), vbdf(0x14)
    0xbe9: vbe9 = DIV vbe2, vbe7(0x10000000000000000000000000000000000000000)
    0xbea: vbea(0xff) = CONST 
    0xbec: vbec = AND vbea(0xff), vbe9
    0xbed: vbed(0x9) = CONST 
    0xbf0: vbf0 = GT vbec, vbed(0x9)
    0xbf1: vbf1 = ISZERO vbf0
    0xbf2: vbf2(0xbf7) = CONST 
    0xbf5: JUMPI vbf2(0xbf7), vbf1

    Begin block 0xbf6
    prev=[0xbdc], succ=[]
    =================================
    0xbf6: THROW 

    Begin block 0xbf7
    prev=[0xbdc], succ=[0xbff, 0xc1a]
    =================================
    0xbf8: vbf8 = EQ vbec, vbd0(0x1)
    0xbfa: vbfa = ISZERO vbf8
    0xbfb: vbfb(0xc1a) = CONST 
    0xbfe: JUMPI vbfb(0xc1a), vbfa

    Begin block 0xbff
    prev=[0xbf7], succ=[0xc0b, 0xc0c]
    =================================
    0xc00: vc00(0x2) = CONST 
    0xc02: vc02(0x9) = CONST 
    0xc05: vc05(0x0) = GT vc00(0x2), vc02(0x9)
    0xc06: vc06(0x1) = ISZERO vc05(0x0)
    0xc07: vc07(0xc0c) = CONST 
    0xc0a: JUMPI vc07(0xc0c), vc06(0x1)

    Begin block 0xc0b
    prev=[0xbff], succ=[]
    =================================
    0xc0b: THROW 

    Begin block 0xc0c
    prev=[0xbff], succ=[0xc17, 0xc18]
    =================================
    0xc0e: vc0e(0x9) = CONST 
    0xc11: vc11 = GT vb21arg1, vc0e(0x9)
    0xc12: vc12 = ISZERO vc11
    0xc13: vc13(0xc18) = CONST 
    0xc16: JUMPI vc13(0xc18), vc12

    Begin block 0xc17
    prev=[0xc0c], succ=[]
    =================================
    0xc17: THROW 

    Begin block 0xc18
    prev=[0xc0c], succ=[0xc1a]
    =================================
    0xc19: vc19 = EQ vb21arg1, vc00(0x2)
    0x63e4: v63e4(0xc1a) = CONST 
    0x6404: JUMP v63e4(0xc1a)

    Begin block 0xc1a
    prev=[0xbf7, 0xc18], succ=[0xc1b]
    =================================
    0x6de4: v6de4(0xc1b) = CONST 
    0x6e04: JUMP v6de4(0xc1b)

    Begin block 0xc1b
    prev=[0xbc9, 0xc1a], succ=[0xc21, 0xc6d]
    =================================
    0xc1b_0x0: vc1b_0 = PHI vba7, vbc8, vbf8, vc19
    0xc1d: vc1d(0xc6d) = CONST 
    0xc20: JUMPI vc1d(0xc6d), vc1b_0

    Begin block 0xc21
    prev=[0xc1b], succ=[0xc2d, 0xc2e]
    =================================
    0xc22: vc22(0x2) = CONST 
    0xc24: vc24(0x9) = CONST 
    0xc27: vc27(0x0) = GT vc22(0x2), vc24(0x9)
    0xc28: vc28(0x1) = ISZERO vc27(0x0)
    0xc29: vc29(0xc2e) = CONST 
    0xc2c: JUMPI vc29(0xc2e), vc28(0x1)

    Begin block 0xc2d
    prev=[0xc21], succ=[]
    =================================
    0xc2d: THROW 

    Begin block 0xc2e
    prev=[0xc21], succ=[0xc48, 0xc49]
    =================================
    0xc2f: vc2f(0x2) = CONST 
    0xc31: vc31(0x14) = CONST 
    0xc34: vc34 = SLOAD vc2f(0x2)
    0xc36: vc36(0x100) = CONST 
    0xc39: vc39(0x10000000000000000000000000000000000000000) = EXP vc36(0x100), vc31(0x14)
    0xc3b: vc3b = DIV vc34, vc39(0x10000000000000000000000000000000000000000)
    0xc3c: vc3c(0xff) = CONST 
    0xc3e: vc3e = AND vc3c(0xff), vc3b
    0xc3f: vc3f(0x9) = CONST 
    0xc42: vc42 = GT vc3e, vc3f(0x9)
    0xc43: vc43 = ISZERO vc42
    0xc44: vc44(0xc49) = CONST 
    0xc47: JUMPI vc44(0xc49), vc43

    Begin block 0xc48
    prev=[0xc2e], succ=[]
    =================================
    0xc48: THROW 

    Begin block 0xc49
    prev=[0xc2e], succ=[0xc51, 0xc6c]
    =================================
    0xc4a: vc4a = EQ vc3e, vc22(0x2)
    0xc4c: vc4c = ISZERO vc4a
    0xc4d: vc4d(0xc6c) = CONST 
    0xc50: JUMPI vc4d(0xc6c), vc4c

    Begin block 0xc51
    prev=[0xc49], succ=[0xc5d, 0xc5e]
    =================================
    0xc52: vc52(0x3) = CONST 
    0xc54: vc54(0x9) = CONST 
    0xc57: vc57(0x0) = GT vc52(0x3), vc54(0x9)
    0xc58: vc58(0x1) = ISZERO vc57(0x0)
    0xc59: vc59(0xc5e) = CONST 
    0xc5c: JUMPI vc59(0xc5e), vc58(0x1)

    Begin block 0xc5d
    prev=[0xc51], succ=[]
    =================================
    0xc5d: THROW 

    Begin block 0xc5e
    prev=[0xc51], succ=[0xc69, 0xc6a]
    =================================
    0xc60: vc60(0x9) = CONST 
    0xc63: vc63 = GT vb21arg1, vc60(0x9)
    0xc64: vc64 = ISZERO vc63
    0xc65: vc65(0xc6a) = CONST 
    0xc68: JUMPI vc65(0xc6a), vc64

    Begin block 0xc69
    prev=[0xc5e], succ=[]
    =================================
    0xc69: THROW 

    Begin block 0xc6a
    prev=[0xc5e], succ=[0xc6c]
    =================================
    0xc6b: vc6b = EQ vb21arg1, vc52(0x3)
    0x77e4: v77e4(0xc6c) = CONST 
    0x7804: JUMP v77e4(0xc6c)

    Begin block 0xc6c
    prev=[0xc49, 0xc6a], succ=[0xc6d]
    =================================
    0x81e4: v81e4(0xc6d) = CONST 
    0x8204: JUMP v81e4(0xc6d)

    Begin block 0xc6d
    prev=[0xc1b, 0xc6c], succ=[0xc73, 0xcbf]
    =================================
    0xc6d_0x0: vc6d_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b
    0xc6f: vc6f(0xcbf) = CONST 
    0xc72: JUMPI vc6f(0xcbf), vc6d_0

    Begin block 0xc73
    prev=[0xc6d], succ=[0xc7f, 0xc80]
    =================================
    0xc74: vc74(0x3) = CONST 
    0xc76: vc76(0x9) = CONST 
    0xc79: vc79(0x0) = GT vc74(0x3), vc76(0x9)
    0xc7a: vc7a(0x1) = ISZERO vc79(0x0)
    0xc7b: vc7b(0xc80) = CONST 
    0xc7e: JUMPI vc7b(0xc80), vc7a(0x1)

    Begin block 0xc7f
    prev=[0xc73], succ=[]
    =================================
    0xc7f: THROW 

    Begin block 0xc80
    prev=[0xc73], succ=[0xc9a, 0xc9b]
    =================================
    0xc81: vc81(0x2) = CONST 
    0xc83: vc83(0x14) = CONST 
    0xc86: vc86 = SLOAD vc81(0x2)
    0xc88: vc88(0x100) = CONST 
    0xc8b: vc8b(0x10000000000000000000000000000000000000000) = EXP vc88(0x100), vc83(0x14)
    0xc8d: vc8d = DIV vc86, vc8b(0x10000000000000000000000000000000000000000)
    0xc8e: vc8e(0xff) = CONST 
    0xc90: vc90 = AND vc8e(0xff), vc8d
    0xc91: vc91(0x9) = CONST 
    0xc94: vc94 = GT vc90, vc91(0x9)
    0xc95: vc95 = ISZERO vc94
    0xc96: vc96(0xc9b) = CONST 
    0xc99: JUMPI vc96(0xc9b), vc95

    Begin block 0xc9a
    prev=[0xc80], succ=[]
    =================================
    0xc9a: THROW 

    Begin block 0xc9b
    prev=[0xc80], succ=[0xca3, 0xcbe]
    =================================
    0xc9c: vc9c = EQ vc90, vc74(0x3)
    0xc9e: vc9e = ISZERO vc9c
    0xc9f: vc9f(0xcbe) = CONST 
    0xca2: JUMPI vc9f(0xcbe), vc9e

    Begin block 0xca3
    prev=[0xc9b], succ=[0xcaf, 0xcb0]
    =================================
    0xca4: vca4(0x4) = CONST 
    0xca6: vca6(0x9) = CONST 
    0xca9: vca9(0x0) = GT vca4(0x4), vca6(0x9)
    0xcaa: vcaa(0x1) = ISZERO vca9(0x0)
    0xcab: vcab(0xcb0) = CONST 
    0xcae: JUMPI vcab(0xcb0), vcaa(0x1)

    Begin block 0xcaf
    prev=[0xca3], succ=[]
    =================================
    0xcaf: THROW 

    Begin block 0xcb0
    prev=[0xca3], succ=[0xcbb, 0xcbc]
    =================================
    0xcb2: vcb2(0x9) = CONST 
    0xcb5: vcb5 = GT vb21arg1, vcb2(0x9)
    0xcb6: vcb6 = ISZERO vcb5
    0xcb7: vcb7(0xcbc) = CONST 
    0xcba: JUMPI vcb7(0xcbc), vcb6

    Begin block 0xcbb
    prev=[0xcb0], succ=[]
    =================================
    0xcbb: THROW 

    Begin block 0xcbc
    prev=[0xcb0], succ=[0xcbe]
    =================================
    0xcbd: vcbd = EQ vb21arg1, vca4(0x4)
    0x8be4: v8be4(0xcbe) = CONST 
    0x8c04: JUMP v8be4(0xcbe)

    Begin block 0xcbe
    prev=[0xc9b, 0xcbc], succ=[0xcbf]
    =================================
    0x95e4: v95e4(0xcbf) = CONST 
    0x9604: JUMP v95e4(0xcbf)

    Begin block 0xcbf
    prev=[0xc6d, 0xcbe], succ=[0xcc5, 0xd11]
    =================================
    0xcbf_0x0: vcbf_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd
    0xcc1: vcc1(0xd11) = CONST 
    0xcc4: JUMPI vcc1(0xd11), vcbf_0

    Begin block 0xcc5
    prev=[0xcbf], succ=[0xcd1, 0xcd2]
    =================================
    0xcc6: vcc6(0x4) = CONST 
    0xcc8: vcc8(0x9) = CONST 
    0xccb: vccb(0x0) = GT vcc6(0x4), vcc8(0x9)
    0xccc: vccc(0x1) = ISZERO vccb(0x0)
    0xccd: vccd(0xcd2) = CONST 
    0xcd0: JUMPI vccd(0xcd2), vccc(0x1)

    Begin block 0xcd1
    prev=[0xcc5], succ=[]
    =================================
    0xcd1: THROW 

    Begin block 0xcd2
    prev=[0xcc5], succ=[0xcec, 0xced]
    =================================
    0xcd3: vcd3(0x2) = CONST 
    0xcd5: vcd5(0x14) = CONST 
    0xcd8: vcd8 = SLOAD vcd3(0x2)
    0xcda: vcda(0x100) = CONST 
    0xcdd: vcdd(0x10000000000000000000000000000000000000000) = EXP vcda(0x100), vcd5(0x14)
    0xcdf: vcdf = DIV vcd8, vcdd(0x10000000000000000000000000000000000000000)
    0xce0: vce0(0xff) = CONST 
    0xce2: vce2 = AND vce0(0xff), vcdf
    0xce3: vce3(0x9) = CONST 
    0xce6: vce6 = GT vce2, vce3(0x9)
    0xce7: vce7 = ISZERO vce6
    0xce8: vce8(0xced) = CONST 
    0xceb: JUMPI vce8(0xced), vce7

    Begin block 0xcec
    prev=[0xcd2], succ=[]
    =================================
    0xcec: THROW 

    Begin block 0xced
    prev=[0xcd2], succ=[0xcf5, 0xd10]
    =================================
    0xcee: vcee = EQ vce2, vcc6(0x4)
    0xcf0: vcf0 = ISZERO vcee
    0xcf1: vcf1(0xd10) = CONST 
    0xcf4: JUMPI vcf1(0xd10), vcf0

    Begin block 0xcf5
    prev=[0xced], succ=[0xd01, 0xd02]
    =================================
    0xcf6: vcf6(0x7) = CONST 
    0xcf8: vcf8(0x9) = CONST 
    0xcfb: vcfb(0x0) = GT vcf6(0x7), vcf8(0x9)
    0xcfc: vcfc(0x1) = ISZERO vcfb(0x0)
    0xcfd: vcfd(0xd02) = CONST 
    0xd00: JUMPI vcfd(0xd02), vcfc(0x1)

    Begin block 0xd01
    prev=[0xcf5], succ=[]
    =================================
    0xd01: THROW 

    Begin block 0xd02
    prev=[0xcf5], succ=[0xd0d, 0xd0e]
    =================================
    0xd04: vd04(0x9) = CONST 
    0xd07: vd07 = GT vb21arg1, vd04(0x9)
    0xd08: vd08 = ISZERO vd07
    0xd09: vd09(0xd0e) = CONST 
    0xd0c: JUMPI vd09(0xd0e), vd08

    Begin block 0xd0d
    prev=[0xd02], succ=[]
    =================================
    0xd0d: THROW 

    Begin block 0xd0e
    prev=[0xd02], succ=[0xd10]
    =================================
    0xd0f: vd0f = EQ vb21arg1, vcf6(0x7)
    0x9fe4: v9fe4(0xd10) = CONST 
    0xa004: JUMP v9fe4(0xd10)

    Begin block 0xd10
    prev=[0xced, 0xd0e], succ=[0xd11]
    =================================
    0xa9e4: va9e4(0xd11) = CONST 
    0xaa04: JUMP va9e4(0xd11)

    Begin block 0xd11
    prev=[0xcbf, 0xd10], succ=[0xd17, 0xd63]
    =================================
    0xd11_0x0: vd11_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f
    0xd13: vd13(0xd63) = CONST 
    0xd16: JUMPI vd13(0xd63), vd11_0

    Begin block 0xd17
    prev=[0xd11], succ=[0xd23, 0xd24]
    =================================
    0xd18: vd18(0x7) = CONST 
    0xd1a: vd1a(0x9) = CONST 
    0xd1d: vd1d(0x0) = GT vd18(0x7), vd1a(0x9)
    0xd1e: vd1e(0x1) = ISZERO vd1d(0x0)
    0xd1f: vd1f(0xd24) = CONST 
    0xd22: JUMPI vd1f(0xd24), vd1e(0x1)

    Begin block 0xd23
    prev=[0xd17], succ=[]
    =================================
    0xd23: THROW 

    Begin block 0xd24
    prev=[0xd17], succ=[0xd3e, 0xd3f]
    =================================
    0xd25: vd25(0x2) = CONST 
    0xd27: vd27(0x14) = CONST 
    0xd2a: vd2a = SLOAD vd25(0x2)
    0xd2c: vd2c(0x100) = CONST 
    0xd2f: vd2f(0x10000000000000000000000000000000000000000) = EXP vd2c(0x100), vd27(0x14)
    0xd31: vd31 = DIV vd2a, vd2f(0x10000000000000000000000000000000000000000)
    0xd32: vd32(0xff) = CONST 
    0xd34: vd34 = AND vd32(0xff), vd31
    0xd35: vd35(0x9) = CONST 
    0xd38: vd38 = GT vd34, vd35(0x9)
    0xd39: vd39 = ISZERO vd38
    0xd3a: vd3a(0xd3f) = CONST 
    0xd3d: JUMPI vd3a(0xd3f), vd39

    Begin block 0xd3e
    prev=[0xd24], succ=[]
    =================================
    0xd3e: THROW 

    Begin block 0xd3f
    prev=[0xd24], succ=[0xd47, 0xd62]
    =================================
    0xd40: vd40 = EQ vd34, vd18(0x7)
    0xd42: vd42 = ISZERO vd40
    0xd43: vd43(0xd62) = CONST 
    0xd46: JUMPI vd43(0xd62), vd42

    Begin block 0xd47
    prev=[0xd3f], succ=[0xd53, 0xd54]
    =================================
    0xd48: vd48(0x5) = CONST 
    0xd4a: vd4a(0x9) = CONST 
    0xd4d: vd4d(0x0) = GT vd48(0x5), vd4a(0x9)
    0xd4e: vd4e(0x1) = ISZERO vd4d(0x0)
    0xd4f: vd4f(0xd54) = CONST 
    0xd52: JUMPI vd4f(0xd54), vd4e(0x1)

    Begin block 0xd53
    prev=[0xd47], succ=[]
    =================================
    0xd53: THROW 

    Begin block 0xd54
    prev=[0xd47], succ=[0xd5f, 0xd60]
    =================================
    0xd56: vd56(0x9) = CONST 
    0xd59: vd59 = GT vb21arg1, vd56(0x9)
    0xd5a: vd5a = ISZERO vd59
    0xd5b: vd5b(0xd60) = CONST 
    0xd5e: JUMPI vd5b(0xd60), vd5a

    Begin block 0xd5f
    prev=[0xd54], succ=[]
    =================================
    0xd5f: THROW 

    Begin block 0xd60
    prev=[0xd54], succ=[0xd62]
    =================================
    0xd61: vd61 = EQ vb21arg1, vd48(0x5)
    0xb3e4: vb3e4(0xd62) = CONST 
    0xb404: JUMP vb3e4(0xd62)

    Begin block 0xd62
    prev=[0xd3f, 0xd60], succ=[0xd63]
    =================================
    0xbde4: vbde4(0xd63) = CONST 
    0xbe04: JUMP vbde4(0xd63)

    Begin block 0xd63
    prev=[0xd11, 0xd62], succ=[0xd69, 0xdb5]
    =================================
    0xd63_0x0: vd63_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f, vd40, vd61
    0xd65: vd65(0xdb5) = CONST 
    0xd68: JUMPI vd65(0xdb5), vd63_0

    Begin block 0xd69
    prev=[0xd63], succ=[0xd75, 0xd76]
    =================================
    0xd6a: vd6a(0x5) = CONST 
    0xd6c: vd6c(0x9) = CONST 
    0xd6f: vd6f(0x0) = GT vd6a(0x5), vd6c(0x9)
    0xd70: vd70(0x1) = ISZERO vd6f(0x0)
    0xd71: vd71(0xd76) = CONST 
    0xd74: JUMPI vd71(0xd76), vd70(0x1)

    Begin block 0xd75
    prev=[0xd69], succ=[]
    =================================
    0xd75: THROW 

    Begin block 0xd76
    prev=[0xd69], succ=[0xd90, 0xd91]
    =================================
    0xd77: vd77(0x2) = CONST 
    0xd79: vd79(0x14) = CONST 
    0xd7c: vd7c = SLOAD vd77(0x2)
    0xd7e: vd7e(0x100) = CONST 
    0xd81: vd81(0x10000000000000000000000000000000000000000) = EXP vd7e(0x100), vd79(0x14)
    0xd83: vd83 = DIV vd7c, vd81(0x10000000000000000000000000000000000000000)
    0xd84: vd84(0xff) = CONST 
    0xd86: vd86 = AND vd84(0xff), vd83
    0xd87: vd87(0x9) = CONST 
    0xd8a: vd8a = GT vd86, vd87(0x9)
    0xd8b: vd8b = ISZERO vd8a
    0xd8c: vd8c(0xd91) = CONST 
    0xd8f: JUMPI vd8c(0xd91), vd8b

    Begin block 0xd90
    prev=[0xd76], succ=[]
    =================================
    0xd90: THROW 

    Begin block 0xd91
    prev=[0xd76], succ=[0xd99, 0xdb4]
    =================================
    0xd92: vd92 = EQ vd86, vd6a(0x5)
    0xd94: vd94 = ISZERO vd92
    0xd95: vd95(0xdb4) = CONST 
    0xd98: JUMPI vd95(0xdb4), vd94

    Begin block 0xd99
    prev=[0xd91], succ=[0xda5, 0xda6]
    =================================
    0xd9a: vd9a(0x7) = CONST 
    0xd9c: vd9c(0x9) = CONST 
    0xd9f: vd9f(0x0) = GT vd9a(0x7), vd9c(0x9)
    0xda0: vda0(0x1) = ISZERO vd9f(0x0)
    0xda1: vda1(0xda6) = CONST 
    0xda4: JUMPI vda1(0xda6), vda0(0x1)

    Begin block 0xda5
    prev=[0xd99], succ=[]
    =================================
    0xda5: THROW 

    Begin block 0xda6
    prev=[0xd99], succ=[0xdb1, 0xdb2]
    =================================
    0xda8: vda8(0x9) = CONST 
    0xdab: vdab = GT vb21arg1, vda8(0x9)
    0xdac: vdac = ISZERO vdab
    0xdad: vdad(0xdb2) = CONST 
    0xdb0: JUMPI vdad(0xdb2), vdac

    Begin block 0xdb1
    prev=[0xda6], succ=[]
    =================================
    0xdb1: THROW 

    Begin block 0xdb2
    prev=[0xda6], succ=[0xdb4]
    =================================
    0xdb3: vdb3 = EQ vb21arg1, vd9a(0x7)
    0xc7e4: vc7e4(0xdb4) = CONST 
    0xc804: JUMP vc7e4(0xdb4)

    Begin block 0xdb4
    prev=[0xd91, 0xdb2], succ=[0xdb5]
    =================================
    0xd1e4: vd1e4(0xdb5) = CONST 
    0xd204: JUMP vd1e4(0xdb5)

    Begin block 0xdb5
    prev=[0xd63, 0xdb4], succ=[0xdbb, 0xe07]
    =================================
    0xdb5_0x0: vdb5_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f, vd40, vd61, vd92, vdb3
    0xdb7: vdb7(0xe07) = CONST 
    0xdba: JUMPI vdb7(0xe07), vdb5_0

    Begin block 0xdbb
    prev=[0xdb5], succ=[0xdc7, 0xdc8]
    =================================
    0xdbc: vdbc(0x7) = CONST 
    0xdbe: vdbe(0x9) = CONST 
    0xdc1: vdc1(0x0) = GT vdbc(0x7), vdbe(0x9)
    0xdc2: vdc2(0x1) = ISZERO vdc1(0x0)
    0xdc3: vdc3(0xdc8) = CONST 
    0xdc6: JUMPI vdc3(0xdc8), vdc2(0x1)

    Begin block 0xdc7
    prev=[0xdbb], succ=[]
    =================================
    0xdc7: THROW 

    Begin block 0xdc8
    prev=[0xdbb], succ=[0xde2, 0xde3]
    =================================
    0xdc9: vdc9(0x2) = CONST 
    0xdcb: vdcb(0x14) = CONST 
    0xdce: vdce = SLOAD vdc9(0x2)
    0xdd0: vdd0(0x100) = CONST 
    0xdd3: vdd3(0x10000000000000000000000000000000000000000) = EXP vdd0(0x100), vdcb(0x14)
    0xdd5: vdd5 = DIV vdce, vdd3(0x10000000000000000000000000000000000000000)
    0xdd6: vdd6(0xff) = CONST 
    0xdd8: vdd8 = AND vdd6(0xff), vdd5
    0xdd9: vdd9(0x9) = CONST 
    0xddc: vddc = GT vdd8, vdd9(0x9)
    0xddd: vddd = ISZERO vddc
    0xdde: vdde(0xde3) = CONST 
    0xde1: JUMPI vdde(0xde3), vddd

    Begin block 0xde2
    prev=[0xdc8], succ=[]
    =================================
    0xde2: THROW 

    Begin block 0xde3
    prev=[0xdc8], succ=[0xdeb, 0xe06]
    =================================
    0xde4: vde4 = EQ vdd8, vdbc(0x7)
    0xde6: vde6 = ISZERO vde4
    0xde7: vde7(0xe06) = CONST 
    0xdea: JUMPI vde7(0xe06), vde6

    Begin block 0xdeb
    prev=[0xde3], succ=[0xdf7, 0xdf8]
    =================================
    0xdec: vdec(0x6) = CONST 
    0xdee: vdee(0x9) = CONST 
    0xdf1: vdf1(0x0) = GT vdec(0x6), vdee(0x9)
    0xdf2: vdf2(0x1) = ISZERO vdf1(0x0)
    0xdf3: vdf3(0xdf8) = CONST 
    0xdf6: JUMPI vdf3(0xdf8), vdf2(0x1)

    Begin block 0xdf7
    prev=[0xdeb], succ=[]
    =================================
    0xdf7: THROW 

    Begin block 0xdf8
    prev=[0xdeb], succ=[0xe03, 0xe04]
    =================================
    0xdfa: vdfa(0x9) = CONST 
    0xdfd: vdfd = GT vb21arg1, vdfa(0x9)
    0xdfe: vdfe = ISZERO vdfd
    0xdff: vdff(0xe04) = CONST 
    0xe02: JUMPI vdff(0xe04), vdfe

    Begin block 0xe03
    prev=[0xdf8], succ=[]
    =================================
    0xe03: THROW 

    Begin block 0xe04
    prev=[0xdf8], succ=[0xe06]
    =================================
    0xe05: ve05 = EQ vb21arg1, vdec(0x6)
    0xdbe4: vdbe4(0xe06) = CONST 
    0xdc04: JUMP vdbe4(0xe06)

    Begin block 0xe06
    prev=[0xde3, 0xe04], succ=[0xe07]
    =================================
    0xe5e4: ve5e4(0xe07) = CONST 
    0xe604: JUMP ve5e4(0xe07)

    Begin block 0xe07
    prev=[0xdb5, 0xe06], succ=[0xe0d, 0xe59]
    =================================
    0xe07_0x0: ve07_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f, vd40, vd61, vd92, vdb3, vde4, ve05
    0xe09: ve09(0xe59) = CONST 
    0xe0c: JUMPI ve09(0xe59), ve07_0

    Begin block 0xe0d
    prev=[0xe07], succ=[0xe19, 0xe1a]
    =================================
    0xe0e: ve0e(0x6) = CONST 
    0xe10: ve10(0x9) = CONST 
    0xe13: ve13(0x0) = GT ve0e(0x6), ve10(0x9)
    0xe14: ve14(0x1) = ISZERO ve13(0x0)
    0xe15: ve15(0xe1a) = CONST 
    0xe18: JUMPI ve15(0xe1a), ve14(0x1)

    Begin block 0xe19
    prev=[0xe0d], succ=[]
    =================================
    0xe19: THROW 

    Begin block 0xe1a
    prev=[0xe0d], succ=[0xe34, 0xe35]
    =================================
    0xe1b: ve1b(0x2) = CONST 
    0xe1d: ve1d(0x14) = CONST 
    0xe20: ve20 = SLOAD ve1b(0x2)
    0xe22: ve22(0x100) = CONST 
    0xe25: ve25(0x10000000000000000000000000000000000000000) = EXP ve22(0x100), ve1d(0x14)
    0xe27: ve27 = DIV ve20, ve25(0x10000000000000000000000000000000000000000)
    0xe28: ve28(0xff) = CONST 
    0xe2a: ve2a = AND ve28(0xff), ve27
    0xe2b: ve2b(0x9) = CONST 
    0xe2e: ve2e = GT ve2a, ve2b(0x9)
    0xe2f: ve2f = ISZERO ve2e
    0xe30: ve30(0xe35) = CONST 
    0xe33: JUMPI ve30(0xe35), ve2f

    Begin block 0xe34
    prev=[0xe1a], succ=[]
    =================================
    0xe34: THROW 

    Begin block 0xe35
    prev=[0xe1a], succ=[0xe3d, 0xe58]
    =================================
    0xe36: ve36 = EQ ve2a, ve0e(0x6)
    0xe38: ve38 = ISZERO ve36
    0xe39: ve39(0xe58) = CONST 
    0xe3c: JUMPI ve39(0xe58), ve38

    Begin block 0xe3d
    prev=[0xe35], succ=[0xe49, 0xe4a]
    =================================
    0xe3e: ve3e(0x8) = CONST 
    0xe40: ve40(0x9) = CONST 
    0xe43: ve43(0x0) = GT ve3e(0x8), ve40(0x9)
    0xe44: ve44(0x1) = ISZERO ve43(0x0)
    0xe45: ve45(0xe4a) = CONST 
    0xe48: JUMPI ve45(0xe4a), ve44(0x1)

    Begin block 0xe49
    prev=[0xe3d], succ=[]
    =================================
    0xe49: THROW 

    Begin block 0xe4a
    prev=[0xe3d], succ=[0xe55, 0xe56]
    =================================
    0xe4c: ve4c(0x9) = CONST 
    0xe4f: ve4f = GT vb21arg1, ve4c(0x9)
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51(0xe56) = CONST 
    0xe54: JUMPI ve51(0xe56), ve50

    Begin block 0xe55
    prev=[0xe4a], succ=[]
    =================================
    0xe55: THROW 

    Begin block 0xe56
    prev=[0xe4a], succ=[0xe58]
    =================================
    0xe57: ve57 = EQ vb21arg1, ve3e(0x8)
    0xefe4: vefe4(0xe58) = CONST 
    0xf004: JUMP vefe4(0xe58)

    Begin block 0xe58
    prev=[0xe35, 0xe56], succ=[0xe59]
    =================================
    0xf9e4: vf9e4(0xe59) = CONST 
    0xfa04: JUMP vf9e4(0xe59)

    Begin block 0xe59
    prev=[0xe07, 0xe58], succ=[0xe5f, 0xe79]
    =================================
    0xe59_0x0: ve59_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f, vd40, vd61, vd92, vdb3, vde4, ve05, ve36, ve57
    0xe5b: ve5b(0xe79) = CONST 
    0xe5e: JUMPI ve5b(0xe79), ve59_0

    Begin block 0xe5f
    prev=[0xe59], succ=[0xe6a, 0xe6b]
    =================================
    0xe60: ve60(0x9) = CONST 
    0xe64: ve64(0x0) = GT ve60(0x9), ve60(0x9)
    0xe65: ve65(0x1) = ISZERO ve64(0x0)
    0xe66: ve66(0xe6b) = CONST 
    0xe69: JUMPI ve66(0xe6b), ve65(0x1)

    Begin block 0xe6a
    prev=[0xe5f], succ=[]
    =================================
    0xe6a: THROW 

    Begin block 0xe6b
    prev=[0xe5f], succ=[0xe76, 0xe77]
    =================================
    0xe6d: ve6d(0x9) = CONST 
    0xe70: ve70 = GT vb21arg1, ve6d(0x9)
    0xe71: ve71 = ISZERO ve70
    0xe72: ve72(0xe77) = CONST 
    0xe75: JUMPI ve72(0xe77), ve71

    Begin block 0xe76
    prev=[0xe6b], succ=[]
    =================================
    0xe76: THROW 

    Begin block 0xe77
    prev=[0xe6b], succ=[0xe79]
    =================================
    0xe78: ve78 = EQ vb21arg1, ve60(0x9)
    0x103e4: v103e4(0xe79) = CONST 
    0x10404: JUMP v103e4(0xe79)

    Begin block 0xe79
    prev=[0xe59, 0xe77], succ=[0xe80, 0xe84]
    =================================
    0xe79_0x0: ve79_0 = PHI vba7, vbc8, vbf8, vc19, vc4a, vc6b, vc9c, vcbd, vcee, vd0f, vd40, vd61, vd92, vdb3, vde4, ve05, ve36, ve57, ve78
    0xe7a: ve7a = ISZERO ve79_0
    0xe7b: ve7b = ISZERO ve7a
    0xe7c: ve7c(0xe84) = CONST 
    0xe7f: JUMPI ve7c(0xe84), ve7b

    Begin block 0xe80
    prev=[0xe79], succ=[]
    =================================
    0xe80: ve80(0x0) = CONST 
    0xe83: REVERT ve80(0x0), ve80(0x0)

    Begin block 0xe84
    prev=[0xe79], succ=[0xea1, 0xea2]
    =================================
    0xe86: ve86(0x2) = CONST 
    0xe88: ve88(0x14) = CONST 
    0xe8a: ve8a(0x100) = CONST 
    0xe8d: ve8d(0x10000000000000000000000000000000000000000) = EXP ve8a(0x100), ve88(0x14)
    0xe8f: ve8f = SLOAD ve86(0x2)
    0xe91: ve91(0xff) = CONST 
    0xe93: ve93(0xff0000000000000000000000000000000000000000) = MUL ve91(0xff), ve8d(0x10000000000000000000000000000000000000000)
    0xe94: ve94(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT ve93(0xff0000000000000000000000000000000000000000)
    0xe95: ve95 = AND ve94(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), ve8f
    0xe98: ve98(0x9) = CONST 
    0xe9b: ve9b = GT vb21arg1, ve98(0x9)
    0xe9c: ve9c = ISZERO ve9b
    0xe9d: ve9d(0xea2) = CONST 
    0xea0: JUMPI ve9d(0xea2), ve9c

    Begin block 0xea1
    prev=[0xe84], succ=[]
    =================================
    0xea1: THROW 

    Begin block 0xea2
    prev=[0xe84], succ=[0xeba, 0xebb]
    =================================
    0xea3: vea3 = MUL vb21arg1, ve8d(0x10000000000000000000000000000000000000000)
    0xea4: vea4 = OR vea3, ve95
    0xea6: SSTORE ve86(0x2), vea4
    0xea9: vea9(0x7) = CONST 
    0xead: SSTORE vea9(0x7), vb21arg0
    0xeaf: veaf(0x8) = CONST 
    0xeb1: veb1(0x9) = CONST 
    0xeb4: veb4(0x0) = GT veaf(0x8), veb1(0x9)
    0xeb5: veb5(0x1) = ISZERO veb4(0x0)
    0xeb6: veb6(0xebb) = CONST 
    0xeb9: JUMPI veb6(0xebb), veb5(0x1)

    Begin block 0xeba
    prev=[0xea2], succ=[]
    =================================
    0xeba: THROW 

    Begin block 0xebb
    prev=[0xea2], succ=[0xec6, 0xec7]
    =================================
    0xebd: vebd(0x9) = CONST 
    0xec0: vec0 = GT vb21arg1, vebd(0x9)
    0xec1: vec1 = ISZERO vec0
    0xec2: vec2(0xec7) = CONST 
    0xec5: JUMPI vec2(0xec7), vec1

    Begin block 0xec6
    prev=[0xebb], succ=[]
    =================================
    0xec6: THROW 

    Begin block 0xec7
    prev=[0xebb], succ=[0xece, 0x44c28]
    =================================
    0xec8: vec8 = EQ vb21arg1, veaf(0x8)
    0xec9: vec9 = ISZERO vec8
    0xeca: veca(0x44c28) = CONST 
    0xecd: JUMPI veca(0x44c28), vec9

    Begin block 0xece
    prev=[0xec7], succ=[0xed5]
    =================================
    0xece: vece(0xed5) = CONST 
    0xed1: ved1(0x1cd1) = CONST 
    0xed4: CALLPRIVATE ved1(0x1cd1), vece(0xed5)

    Begin block 0xed5
    prev=[0xece], succ=[0x6570d]
    =================================
    0x10de4: v10de4(0x6570d) = CONST 
    0x10e04: JUMP v10de4(0x6570d)

    Begin block 0x6570d
    prev=[0xed5], succ=[]
    =================================
    0x65711: RETURNPRIVATE vb21arg2

    Begin block 0x44c28
    prev=[0xec7], succ=[]
    =================================
    0x44c2c: RETURNPRIVATE vb21arg2

}

function 0xedb(vedbarg0, vedbarg1) private {
    Begin block 0xedb
    prev=[], succ=[0xf34, 0xf38]
    =================================
    0xedc: vedc(0x1) = CONST 
    0xede: vede(0x0) = CONST 
    0xee1: vee1 = SLOAD vedc(0x1)
    0xee3: vee3(0x100) = CONST 
    0xee6: vee6(0x1) = EXP vee3(0x100), vede(0x0)
    0xee8: vee8 = DIV vee1, vee6(0x1)
    0xee9: vee9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefe: vefe = AND vee9(0xffffffffffffffffffffffffffffffffffffffff), vee8
    0xf00: vf00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf15: vf15 = AND vf00(0xffffffffffffffffffffffffffffffffffffffff), vefe
    0xf16: vf16 = CALLER 
    0xf17: vf17(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf2c: vf2c = AND vf17(0xffffffffffffffffffffffffffffffffffffffff), vf16
    0xf2d: vf2d = EQ vf2c, vf15
    0xf2e: vf2e = ISZERO vf2d
    0xf2f: vf2f = ISZERO vf2e
    0xf30: vf30(0xf38) = CONST 
    0xf33: JUMPI vf30(0xf38), vf2f

    Begin block 0xf34
    prev=[0xedb], succ=[]
    =================================
    0xf34: vf34(0x0) = CONST 
    0xf37: REVERT vf34(0x0), vf34(0x0)

    Begin block 0xf38
    prev=[0xedb], succ=[0xf44, 0xf45]
    =================================
    0xf39: vf39(0x0) = CONST 
    0xf3b: vf3b(0x9) = CONST 
    0xf3e: vf3e(0x0) = GT vf39(0x0), vf3b(0x9)
    0xf3f: vf3f(0x1) = ISZERO vf3e(0x0)
    0xf40: vf40(0xf45) = CONST 
    0xf43: JUMPI vf40(0xf45), vf3f(0x1)

    Begin block 0xf44
    prev=[0xf38], succ=[]
    =================================
    0xf44: THROW 

    Begin block 0xf45
    prev=[0xf38], succ=[0xf5f, 0xf60]
    =================================
    0xf46: vf46(0x2) = CONST 
    0xf48: vf48(0x14) = CONST 
    0xf4b: vf4b = SLOAD vf46(0x2)
    0xf4d: vf4d(0x100) = CONST 
    0xf50: vf50(0x10000000000000000000000000000000000000000) = EXP vf4d(0x100), vf48(0x14)
    0xf52: vf52 = DIV vf4b, vf50(0x10000000000000000000000000000000000000000)
    0xf53: vf53(0xff) = CONST 
    0xf55: vf55 = AND vf53(0xff), vf52
    0xf56: vf56(0x9) = CONST 
    0xf59: vf59 = GT vf55, vf56(0x9)
    0xf5a: vf5a = ISZERO vf59
    0xf5b: vf5b(0xf60) = CONST 
    0xf5e: JUMPI vf5b(0xf60), vf5a

    Begin block 0xf5f
    prev=[0xf45], succ=[]
    =================================
    0xf5f: THROW 

    Begin block 0xf60
    prev=[0xf45], succ=[0xf68, 0xf83]
    =================================
    0xf61: vf61 = EQ vf55, vf39(0x0)
    0xf63: vf63 = ISZERO vf61
    0xf64: vf64(0xf83) = CONST 
    0xf67: JUMPI vf64(0xf83), vf63

    Begin block 0xf68
    prev=[0xf60], succ=[0xf74, 0xf75]
    =================================
    0xf69: vf69(0x1) = CONST 
    0xf6b: vf6b(0x9) = CONST 
    0xf6e: vf6e(0x0) = GT vf69(0x1), vf6b(0x9)
    0xf6f: vf6f(0x1) = ISZERO vf6e(0x0)
    0xf70: vf70(0xf75) = CONST 
    0xf73: JUMPI vf70(0xf75), vf6f(0x1)

    Begin block 0xf74
    prev=[0xf68], succ=[]
    =================================
    0xf74: THROW 

    Begin block 0xf75
    prev=[0xf68], succ=[0xf80, 0xf81]
    =================================
    0xf77: vf77(0x9) = CONST 
    0xf7a: vf7a = GT vedbarg0, vf77(0x9)
    0xf7b: vf7b = ISZERO vf7a
    0xf7c: vf7c(0xf81) = CONST 
    0xf7f: JUMPI vf7c(0xf81), vf7b

    Begin block 0xf80
    prev=[0xf75], succ=[]
    =================================
    0xf80: THROW 

    Begin block 0xf81
    prev=[0xf75], succ=[0xf83]
    =================================
    0xf82: vf82 = EQ vedbarg0, vf69(0x1)
    0x117e4: v117e4(0xf83) = CONST 
    0x11804: JUMP v117e4(0xf83)

    Begin block 0xf83
    prev=[0xf60, 0xf81], succ=[0xf89, 0xfd5]
    =================================
    0xf83_0x0: vf83_0 = PHI vf61, vf82
    0xf85: vf85(0xfd5) = CONST 
    0xf88: JUMPI vf85(0xfd5), vf83_0

    Begin block 0xf89
    prev=[0xf83], succ=[0xf95, 0xf96]
    =================================
    0xf8a: vf8a(0x1) = CONST 
    0xf8c: vf8c(0x9) = CONST 
    0xf8f: vf8f(0x0) = GT vf8a(0x1), vf8c(0x9)
    0xf90: vf90(0x1) = ISZERO vf8f(0x0)
    0xf91: vf91(0xf96) = CONST 
    0xf94: JUMPI vf91(0xf96), vf90(0x1)

    Begin block 0xf95
    prev=[0xf89], succ=[]
    =================================
    0xf95: THROW 

    Begin block 0xf96
    prev=[0xf89], succ=[0xfb0, 0xfb1]
    =================================
    0xf97: vf97(0x2) = CONST 
    0xf99: vf99(0x14) = CONST 
    0xf9c: vf9c = SLOAD vf97(0x2)
    0xf9e: vf9e(0x100) = CONST 
    0xfa1: vfa1(0x10000000000000000000000000000000000000000) = EXP vf9e(0x100), vf99(0x14)
    0xfa3: vfa3 = DIV vf9c, vfa1(0x10000000000000000000000000000000000000000)
    0xfa4: vfa4(0xff) = CONST 
    0xfa6: vfa6 = AND vfa4(0xff), vfa3
    0xfa7: vfa7(0x9) = CONST 
    0xfaa: vfaa = GT vfa6, vfa7(0x9)
    0xfab: vfab = ISZERO vfaa
    0xfac: vfac(0xfb1) = CONST 
    0xfaf: JUMPI vfac(0xfb1), vfab

    Begin block 0xfb0
    prev=[0xf96], succ=[]
    =================================
    0xfb0: THROW 

    Begin block 0xfb1
    prev=[0xf96], succ=[0xfb9, 0xfd4]
    =================================
    0xfb2: vfb2 = EQ vfa6, vf8a(0x1)
    0xfb4: vfb4 = ISZERO vfb2
    0xfb5: vfb5(0xfd4) = CONST 
    0xfb8: JUMPI vfb5(0xfd4), vfb4

    Begin block 0xfb9
    prev=[0xfb1], succ=[0xfc5, 0xfc6]
    =================================
    0xfba: vfba(0x2) = CONST 
    0xfbc: vfbc(0x9) = CONST 
    0xfbf: vfbf(0x0) = GT vfba(0x2), vfbc(0x9)
    0xfc0: vfc0(0x1) = ISZERO vfbf(0x0)
    0xfc1: vfc1(0xfc6) = CONST 
    0xfc4: JUMPI vfc1(0xfc6), vfc0(0x1)

    Begin block 0xfc5
    prev=[0xfb9], succ=[]
    =================================
    0xfc5: THROW 

    Begin block 0xfc6
    prev=[0xfb9], succ=[0xfd1, 0xfd2]
    =================================
    0xfc8: vfc8(0x9) = CONST 
    0xfcb: vfcb = GT vedbarg0, vfc8(0x9)
    0xfcc: vfcc = ISZERO vfcb
    0xfcd: vfcd(0xfd2) = CONST 
    0xfd0: JUMPI vfcd(0xfd2), vfcc

    Begin block 0xfd1
    prev=[0xfc6], succ=[]
    =================================
    0xfd1: THROW 

    Begin block 0xfd2
    prev=[0xfc6], succ=[0xfd4]
    =================================
    0xfd3: vfd3 = EQ vedbarg0, vfba(0x2)
    0x121e4: v121e4(0xfd4) = CONST 
    0x12204: JUMP v121e4(0xfd4)

    Begin block 0xfd4
    prev=[0xfb1, 0xfd2], succ=[0xfd5]
    =================================
    0x12be4: v12be4(0xfd5) = CONST 
    0x12c04: JUMP v12be4(0xfd5)

    Begin block 0xfd5
    prev=[0xf83, 0xfd4], succ=[0xfdb, 0x1027]
    =================================
    0xfd5_0x0: vfd5_0 = PHI vf61, vf82, vfb2, vfd3
    0xfd7: vfd7(0x1027) = CONST 
    0xfda: JUMPI vfd7(0x1027), vfd5_0

    Begin block 0xfdb
    prev=[0xfd5], succ=[0xfe7, 0xfe8]
    =================================
    0xfdc: vfdc(0x2) = CONST 
    0xfde: vfde(0x9) = CONST 
    0xfe1: vfe1(0x0) = GT vfdc(0x2), vfde(0x9)
    0xfe2: vfe2(0x1) = ISZERO vfe1(0x0)
    0xfe3: vfe3(0xfe8) = CONST 
    0xfe6: JUMPI vfe3(0xfe8), vfe2(0x1)

    Begin block 0xfe7
    prev=[0xfdb], succ=[]
    =================================
    0xfe7: THROW 

    Begin block 0xfe8
    prev=[0xfdb], succ=[0x1002, 0x1003]
    =================================
    0xfe9: vfe9(0x2) = CONST 
    0xfeb: vfeb(0x14) = CONST 
    0xfee: vfee = SLOAD vfe9(0x2)
    0xff0: vff0(0x100) = CONST 
    0xff3: vff3(0x10000000000000000000000000000000000000000) = EXP vff0(0x100), vfeb(0x14)
    0xff5: vff5 = DIV vfee, vff3(0x10000000000000000000000000000000000000000)
    0xff6: vff6(0xff) = CONST 
    0xff8: vff8 = AND vff6(0xff), vff5
    0xff9: vff9(0x9) = CONST 
    0xffc: vffc = GT vff8, vff9(0x9)
    0xffd: vffd = ISZERO vffc
    0xffe: vffe(0x1003) = CONST 
    0x1001: JUMPI vffe(0x1003), vffd

    Begin block 0x1002
    prev=[0xfe8], succ=[]
    =================================
    0x1002: THROW 

    Begin block 0x1003
    prev=[0xfe8], succ=[0x100b, 0x1026]
    =================================
    0x1004: v1004 = EQ vff8, vfdc(0x2)
    0x1006: v1006 = ISZERO v1004
    0x1007: v1007(0x1026) = CONST 
    0x100a: JUMPI v1007(0x1026), v1006

    Begin block 0x100b
    prev=[0x1003], succ=[0x1017, 0x1018]
    =================================
    0x100c: v100c(0x3) = CONST 
    0x100e: v100e(0x9) = CONST 
    0x1011: v1011(0x0) = GT v100c(0x3), v100e(0x9)
    0x1012: v1012(0x1) = ISZERO v1011(0x0)
    0x1013: v1013(0x1018) = CONST 
    0x1016: JUMPI v1013(0x1018), v1012(0x1)

    Begin block 0x1017
    prev=[0x100b], succ=[]
    =================================
    0x1017: THROW 

    Begin block 0x1018
    prev=[0x100b], succ=[0x1023, 0x1024]
    =================================
    0x101a: v101a(0x9) = CONST 
    0x101d: v101d = GT vedbarg0, v101a(0x9)
    0x101e: v101e = ISZERO v101d
    0x101f: v101f(0x1024) = CONST 
    0x1022: JUMPI v101f(0x1024), v101e

    Begin block 0x1023
    prev=[0x1018], succ=[]
    =================================
    0x1023: THROW 

    Begin block 0x1024
    prev=[0x1018], succ=[0x1026]
    =================================
    0x1025: v1025 = EQ vedbarg0, v100c(0x3)
    0x135e4: v135e4(0x1026) = CONST 
    0x13604: JUMP v135e4(0x1026)

    Begin block 0x1026
    prev=[0x1003, 0x1024], succ=[0x1027]
    =================================
    0x13fe4: v13fe4(0x1027) = CONST 
    0x14004: JUMP v13fe4(0x1027)

    Begin block 0x1027
    prev=[0xfd5, 0x1026], succ=[0x102d, 0x1079]
    =================================
    0x1027_0x0: v1027_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025
    0x1029: v1029(0x1079) = CONST 
    0x102c: JUMPI v1029(0x1079), v1027_0

    Begin block 0x102d
    prev=[0x1027], succ=[0x1039, 0x103a]
    =================================
    0x102e: v102e(0x3) = CONST 
    0x1030: v1030(0x9) = CONST 
    0x1033: v1033(0x0) = GT v102e(0x3), v1030(0x9)
    0x1034: v1034(0x1) = ISZERO v1033(0x0)
    0x1035: v1035(0x103a) = CONST 
    0x1038: JUMPI v1035(0x103a), v1034(0x1)

    Begin block 0x1039
    prev=[0x102d], succ=[]
    =================================
    0x1039: THROW 

    Begin block 0x103a
    prev=[0x102d], succ=[0x1054, 0x1055]
    =================================
    0x103b: v103b(0x2) = CONST 
    0x103d: v103d(0x14) = CONST 
    0x1040: v1040 = SLOAD v103b(0x2)
    0x1042: v1042(0x100) = CONST 
    0x1045: v1045(0x10000000000000000000000000000000000000000) = EXP v1042(0x100), v103d(0x14)
    0x1047: v1047 = DIV v1040, v1045(0x10000000000000000000000000000000000000000)
    0x1048: v1048(0xff) = CONST 
    0x104a: v104a = AND v1048(0xff), v1047
    0x104b: v104b(0x9) = CONST 
    0x104e: v104e = GT v104a, v104b(0x9)
    0x104f: v104f = ISZERO v104e
    0x1050: v1050(0x1055) = CONST 
    0x1053: JUMPI v1050(0x1055), v104f

    Begin block 0x1054
    prev=[0x103a], succ=[]
    =================================
    0x1054: THROW 

    Begin block 0x1055
    prev=[0x103a], succ=[0x105d, 0x1078]
    =================================
    0x1056: v1056 = EQ v104a, v102e(0x3)
    0x1058: v1058 = ISZERO v1056
    0x1059: v1059(0x1078) = CONST 
    0x105c: JUMPI v1059(0x1078), v1058

    Begin block 0x105d
    prev=[0x1055], succ=[0x1069, 0x106a]
    =================================
    0x105e: v105e(0x4) = CONST 
    0x1060: v1060(0x9) = CONST 
    0x1063: v1063(0x0) = GT v105e(0x4), v1060(0x9)
    0x1064: v1064(0x1) = ISZERO v1063(0x0)
    0x1065: v1065(0x106a) = CONST 
    0x1068: JUMPI v1065(0x106a), v1064(0x1)

    Begin block 0x1069
    prev=[0x105d], succ=[]
    =================================
    0x1069: THROW 

    Begin block 0x106a
    prev=[0x105d], succ=[0x1075, 0x1076]
    =================================
    0x106c: v106c(0x9) = CONST 
    0x106f: v106f = GT vedbarg0, v106c(0x9)
    0x1070: v1070 = ISZERO v106f
    0x1071: v1071(0x1076) = CONST 
    0x1074: JUMPI v1071(0x1076), v1070

    Begin block 0x1075
    prev=[0x106a], succ=[]
    =================================
    0x1075: THROW 

    Begin block 0x1076
    prev=[0x106a], succ=[0x1078]
    =================================
    0x1077: v1077 = EQ vedbarg0, v105e(0x4)
    0x149e4: v149e4(0x1078) = CONST 
    0x14a04: JUMP v149e4(0x1078)

    Begin block 0x1078
    prev=[0x1055, 0x1076], succ=[0x1079]
    =================================
    0x153e4: v153e4(0x1079) = CONST 
    0x15404: JUMP v153e4(0x1079)

    Begin block 0x1079
    prev=[0x1027, 0x1078], succ=[0x107f, 0x10cb]
    =================================
    0x1079_0x0: v1079_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077
    0x107b: v107b(0x10cb) = CONST 
    0x107e: JUMPI v107b(0x10cb), v1079_0

    Begin block 0x107f
    prev=[0x1079], succ=[0x108b, 0x108c]
    =================================
    0x1080: v1080(0x4) = CONST 
    0x1082: v1082(0x9) = CONST 
    0x1085: v1085(0x0) = GT v1080(0x4), v1082(0x9)
    0x1086: v1086(0x1) = ISZERO v1085(0x0)
    0x1087: v1087(0x108c) = CONST 
    0x108a: JUMPI v1087(0x108c), v1086(0x1)

    Begin block 0x108b
    prev=[0x107f], succ=[]
    =================================
    0x108b: THROW 

    Begin block 0x108c
    prev=[0x107f], succ=[0x10a6, 0x10a7]
    =================================
    0x108d: v108d(0x2) = CONST 
    0x108f: v108f(0x14) = CONST 
    0x1092: v1092 = SLOAD v108d(0x2)
    0x1094: v1094(0x100) = CONST 
    0x1097: v1097(0x10000000000000000000000000000000000000000) = EXP v1094(0x100), v108f(0x14)
    0x1099: v1099 = DIV v1092, v1097(0x10000000000000000000000000000000000000000)
    0x109a: v109a(0xff) = CONST 
    0x109c: v109c = AND v109a(0xff), v1099
    0x109d: v109d(0x9) = CONST 
    0x10a0: v10a0 = GT v109c, v109d(0x9)
    0x10a1: v10a1 = ISZERO v10a0
    0x10a2: v10a2(0x10a7) = CONST 
    0x10a5: JUMPI v10a2(0x10a7), v10a1

    Begin block 0x10a6
    prev=[0x108c], succ=[]
    =================================
    0x10a6: THROW 

    Begin block 0x10a7
    prev=[0x108c], succ=[0x10af, 0x10ca]
    =================================
    0x10a8: v10a8 = EQ v109c, v1080(0x4)
    0x10aa: v10aa = ISZERO v10a8
    0x10ab: v10ab(0x10ca) = CONST 
    0x10ae: JUMPI v10ab(0x10ca), v10aa

    Begin block 0x10af
    prev=[0x10a7], succ=[0x10bb, 0x10bc]
    =================================
    0x10b0: v10b0(0x7) = CONST 
    0x10b2: v10b2(0x9) = CONST 
    0x10b5: v10b5(0x0) = GT v10b0(0x7), v10b2(0x9)
    0x10b6: v10b6(0x1) = ISZERO v10b5(0x0)
    0x10b7: v10b7(0x10bc) = CONST 
    0x10ba: JUMPI v10b7(0x10bc), v10b6(0x1)

    Begin block 0x10bb
    prev=[0x10af], succ=[]
    =================================
    0x10bb: THROW 

    Begin block 0x10bc
    prev=[0x10af], succ=[0x10c7, 0x10c8]
    =================================
    0x10be: v10be(0x9) = CONST 
    0x10c1: v10c1 = GT vedbarg0, v10be(0x9)
    0x10c2: v10c2 = ISZERO v10c1
    0x10c3: v10c3(0x10c8) = CONST 
    0x10c6: JUMPI v10c3(0x10c8), v10c2

    Begin block 0x10c7
    prev=[0x10bc], succ=[]
    =================================
    0x10c7: THROW 

    Begin block 0x10c8
    prev=[0x10bc], succ=[0x10ca]
    =================================
    0x10c9: v10c9 = EQ vedbarg0, v10b0(0x7)
    0x15de4: v15de4(0x10ca) = CONST 
    0x15e04: JUMP v15de4(0x10ca)

    Begin block 0x10ca
    prev=[0x10a7, 0x10c8], succ=[0x10cb]
    =================================
    0x167e4: v167e4(0x10cb) = CONST 
    0x16804: JUMP v167e4(0x10cb)

    Begin block 0x10cb
    prev=[0x1079, 0x10ca], succ=[0x10d1, 0x111d]
    =================================
    0x10cb_0x0: v10cb_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9
    0x10cd: v10cd(0x111d) = CONST 
    0x10d0: JUMPI v10cd(0x111d), v10cb_0

    Begin block 0x10d1
    prev=[0x10cb], succ=[0x10dd, 0x10de]
    =================================
    0x10d2: v10d2(0x7) = CONST 
    0x10d4: v10d4(0x9) = CONST 
    0x10d7: v10d7(0x0) = GT v10d2(0x7), v10d4(0x9)
    0x10d8: v10d8(0x1) = ISZERO v10d7(0x0)
    0x10d9: v10d9(0x10de) = CONST 
    0x10dc: JUMPI v10d9(0x10de), v10d8(0x1)

    Begin block 0x10dd
    prev=[0x10d1], succ=[]
    =================================
    0x10dd: THROW 

    Begin block 0x10de
    prev=[0x10d1], succ=[0x10f8, 0x10f9]
    =================================
    0x10df: v10df(0x2) = CONST 
    0x10e1: v10e1(0x14) = CONST 
    0x10e4: v10e4 = SLOAD v10df(0x2)
    0x10e6: v10e6(0x100) = CONST 
    0x10e9: v10e9(0x10000000000000000000000000000000000000000) = EXP v10e6(0x100), v10e1(0x14)
    0x10eb: v10eb = DIV v10e4, v10e9(0x10000000000000000000000000000000000000000)
    0x10ec: v10ec(0xff) = CONST 
    0x10ee: v10ee = AND v10ec(0xff), v10eb
    0x10ef: v10ef(0x9) = CONST 
    0x10f2: v10f2 = GT v10ee, v10ef(0x9)
    0x10f3: v10f3 = ISZERO v10f2
    0x10f4: v10f4(0x10f9) = CONST 
    0x10f7: JUMPI v10f4(0x10f9), v10f3

    Begin block 0x10f8
    prev=[0x10de], succ=[]
    =================================
    0x10f8: THROW 

    Begin block 0x10f9
    prev=[0x10de], succ=[0x1101, 0x111c]
    =================================
    0x10fa: v10fa = EQ v10ee, v10d2(0x7)
    0x10fc: v10fc = ISZERO v10fa
    0x10fd: v10fd(0x111c) = CONST 
    0x1100: JUMPI v10fd(0x111c), v10fc

    Begin block 0x1101
    prev=[0x10f9], succ=[0x110d, 0x110e]
    =================================
    0x1102: v1102(0x5) = CONST 
    0x1104: v1104(0x9) = CONST 
    0x1107: v1107(0x0) = GT v1102(0x5), v1104(0x9)
    0x1108: v1108(0x1) = ISZERO v1107(0x0)
    0x1109: v1109(0x110e) = CONST 
    0x110c: JUMPI v1109(0x110e), v1108(0x1)

    Begin block 0x110d
    prev=[0x1101], succ=[]
    =================================
    0x110d: THROW 

    Begin block 0x110e
    prev=[0x1101], succ=[0x1119, 0x111a]
    =================================
    0x1110: v1110(0x9) = CONST 
    0x1113: v1113 = GT vedbarg0, v1110(0x9)
    0x1114: v1114 = ISZERO v1113
    0x1115: v1115(0x111a) = CONST 
    0x1118: JUMPI v1115(0x111a), v1114

    Begin block 0x1119
    prev=[0x110e], succ=[]
    =================================
    0x1119: THROW 

    Begin block 0x111a
    prev=[0x110e], succ=[0x111c]
    =================================
    0x111b: v111b = EQ vedbarg0, v1102(0x5)
    0x171e4: v171e4(0x111c) = CONST 
    0x17204: JUMP v171e4(0x111c)

    Begin block 0x111c
    prev=[0x10f9, 0x111a], succ=[0x111d]
    =================================
    0x17be4: v17be4(0x111d) = CONST 
    0x17c04: JUMP v17be4(0x111d)

    Begin block 0x111d
    prev=[0x10cb, 0x111c], succ=[0x1123, 0x116f]
    =================================
    0x111d_0x0: v111d_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9, v10fa, v111b
    0x111f: v111f(0x116f) = CONST 
    0x1122: JUMPI v111f(0x116f), v111d_0

    Begin block 0x1123
    prev=[0x111d], succ=[0x112f, 0x1130]
    =================================
    0x1124: v1124(0x5) = CONST 
    0x1126: v1126(0x9) = CONST 
    0x1129: v1129(0x0) = GT v1124(0x5), v1126(0x9)
    0x112a: v112a(0x1) = ISZERO v1129(0x0)
    0x112b: v112b(0x1130) = CONST 
    0x112e: JUMPI v112b(0x1130), v112a(0x1)

    Begin block 0x112f
    prev=[0x1123], succ=[]
    =================================
    0x112f: THROW 

    Begin block 0x1130
    prev=[0x1123], succ=[0x114a, 0x114b]
    =================================
    0x1131: v1131(0x2) = CONST 
    0x1133: v1133(0x14) = CONST 
    0x1136: v1136 = SLOAD v1131(0x2)
    0x1138: v1138(0x100) = CONST 
    0x113b: v113b(0x10000000000000000000000000000000000000000) = EXP v1138(0x100), v1133(0x14)
    0x113d: v113d = DIV v1136, v113b(0x10000000000000000000000000000000000000000)
    0x113e: v113e(0xff) = CONST 
    0x1140: v1140 = AND v113e(0xff), v113d
    0x1141: v1141(0x9) = CONST 
    0x1144: v1144 = GT v1140, v1141(0x9)
    0x1145: v1145 = ISZERO v1144
    0x1146: v1146(0x114b) = CONST 
    0x1149: JUMPI v1146(0x114b), v1145

    Begin block 0x114a
    prev=[0x1130], succ=[]
    =================================
    0x114a: THROW 

    Begin block 0x114b
    prev=[0x1130], succ=[0x1153, 0x116e]
    =================================
    0x114c: v114c = EQ v1140, v1124(0x5)
    0x114e: v114e = ISZERO v114c
    0x114f: v114f(0x116e) = CONST 
    0x1152: JUMPI v114f(0x116e), v114e

    Begin block 0x1153
    prev=[0x114b], succ=[0x115f, 0x1160]
    =================================
    0x1154: v1154(0x7) = CONST 
    0x1156: v1156(0x9) = CONST 
    0x1159: v1159(0x0) = GT v1154(0x7), v1156(0x9)
    0x115a: v115a(0x1) = ISZERO v1159(0x0)
    0x115b: v115b(0x1160) = CONST 
    0x115e: JUMPI v115b(0x1160), v115a(0x1)

    Begin block 0x115f
    prev=[0x1153], succ=[]
    =================================
    0x115f: THROW 

    Begin block 0x1160
    prev=[0x1153], succ=[0x116b, 0x116c]
    =================================
    0x1162: v1162(0x9) = CONST 
    0x1165: v1165 = GT vedbarg0, v1162(0x9)
    0x1166: v1166 = ISZERO v1165
    0x1167: v1167(0x116c) = CONST 
    0x116a: JUMPI v1167(0x116c), v1166

    Begin block 0x116b
    prev=[0x1160], succ=[]
    =================================
    0x116b: THROW 

    Begin block 0x116c
    prev=[0x1160], succ=[0x116e]
    =================================
    0x116d: v116d = EQ vedbarg0, v1154(0x7)
    0x185e4: v185e4(0x116e) = CONST 
    0x18604: JUMP v185e4(0x116e)

    Begin block 0x116e
    prev=[0x114b, 0x116c], succ=[0x116f]
    =================================
    0x18fe4: v18fe4(0x116f) = CONST 
    0x19004: JUMP v18fe4(0x116f)

    Begin block 0x116f
    prev=[0x111d, 0x116e], succ=[0x1175, 0x11c1]
    =================================
    0x116f_0x0: v116f_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9, v10fa, v111b, v114c, v116d
    0x1171: v1171(0x11c1) = CONST 
    0x1174: JUMPI v1171(0x11c1), v116f_0

    Begin block 0x1175
    prev=[0x116f], succ=[0x1181, 0x1182]
    =================================
    0x1176: v1176(0x7) = CONST 
    0x1178: v1178(0x9) = CONST 
    0x117b: v117b(0x0) = GT v1176(0x7), v1178(0x9)
    0x117c: v117c(0x1) = ISZERO v117b(0x0)
    0x117d: v117d(0x1182) = CONST 
    0x1180: JUMPI v117d(0x1182), v117c(0x1)

    Begin block 0x1181
    prev=[0x1175], succ=[]
    =================================
    0x1181: THROW 

    Begin block 0x1182
    prev=[0x1175], succ=[0x119c, 0x119d]
    =================================
    0x1183: v1183(0x2) = CONST 
    0x1185: v1185(0x14) = CONST 
    0x1188: v1188 = SLOAD v1183(0x2)
    0x118a: v118a(0x100) = CONST 
    0x118d: v118d(0x10000000000000000000000000000000000000000) = EXP v118a(0x100), v1185(0x14)
    0x118f: v118f = DIV v1188, v118d(0x10000000000000000000000000000000000000000)
    0x1190: v1190(0xff) = CONST 
    0x1192: v1192 = AND v1190(0xff), v118f
    0x1193: v1193(0x9) = CONST 
    0x1196: v1196 = GT v1192, v1193(0x9)
    0x1197: v1197 = ISZERO v1196
    0x1198: v1198(0x119d) = CONST 
    0x119b: JUMPI v1198(0x119d), v1197

    Begin block 0x119c
    prev=[0x1182], succ=[]
    =================================
    0x119c: THROW 

    Begin block 0x119d
    prev=[0x1182], succ=[0x11a5, 0x11c0]
    =================================
    0x119e: v119e = EQ v1192, v1176(0x7)
    0x11a0: v11a0 = ISZERO v119e
    0x11a1: v11a1(0x11c0) = CONST 
    0x11a4: JUMPI v11a1(0x11c0), v11a0

    Begin block 0x11a5
    prev=[0x119d], succ=[0x11b1, 0x11b2]
    =================================
    0x11a6: v11a6(0x6) = CONST 
    0x11a8: v11a8(0x9) = CONST 
    0x11ab: v11ab(0x0) = GT v11a6(0x6), v11a8(0x9)
    0x11ac: v11ac(0x1) = ISZERO v11ab(0x0)
    0x11ad: v11ad(0x11b2) = CONST 
    0x11b0: JUMPI v11ad(0x11b2), v11ac(0x1)

    Begin block 0x11b1
    prev=[0x11a5], succ=[]
    =================================
    0x11b1: THROW 

    Begin block 0x11b2
    prev=[0x11a5], succ=[0x11bd, 0x11be]
    =================================
    0x11b4: v11b4(0x9) = CONST 
    0x11b7: v11b7 = GT vedbarg0, v11b4(0x9)
    0x11b8: v11b8 = ISZERO v11b7
    0x11b9: v11b9(0x11be) = CONST 
    0x11bc: JUMPI v11b9(0x11be), v11b8

    Begin block 0x11bd
    prev=[0x11b2], succ=[]
    =================================
    0x11bd: THROW 

    Begin block 0x11be
    prev=[0x11b2], succ=[0x11c0]
    =================================
    0x11bf: v11bf = EQ vedbarg0, v11a6(0x6)
    0x199e4: v199e4(0x11c0) = CONST 
    0x19a04: JUMP v199e4(0x11c0)

    Begin block 0x11c0
    prev=[0x119d, 0x11be], succ=[0x11c1]
    =================================
    0x1a3e4: v1a3e4(0x11c1) = CONST 
    0x1a404: JUMP v1a3e4(0x11c1)

    Begin block 0x11c1
    prev=[0x116f, 0x11c0], succ=[0x11c7, 0x1213]
    =================================
    0x11c1_0x0: v11c1_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9, v10fa, v111b, v114c, v116d, v119e, v11bf
    0x11c3: v11c3(0x1213) = CONST 
    0x11c6: JUMPI v11c3(0x1213), v11c1_0

    Begin block 0x11c7
    prev=[0x11c1], succ=[0x11d3, 0x11d4]
    =================================
    0x11c8: v11c8(0x6) = CONST 
    0x11ca: v11ca(0x9) = CONST 
    0x11cd: v11cd(0x0) = GT v11c8(0x6), v11ca(0x9)
    0x11ce: v11ce(0x1) = ISZERO v11cd(0x0)
    0x11cf: v11cf(0x11d4) = CONST 
    0x11d2: JUMPI v11cf(0x11d4), v11ce(0x1)

    Begin block 0x11d3
    prev=[0x11c7], succ=[]
    =================================
    0x11d3: THROW 

    Begin block 0x11d4
    prev=[0x11c7], succ=[0x11ee, 0x11ef]
    =================================
    0x11d5: v11d5(0x2) = CONST 
    0x11d7: v11d7(0x14) = CONST 
    0x11da: v11da = SLOAD v11d5(0x2)
    0x11dc: v11dc(0x100) = CONST 
    0x11df: v11df(0x10000000000000000000000000000000000000000) = EXP v11dc(0x100), v11d7(0x14)
    0x11e1: v11e1 = DIV v11da, v11df(0x10000000000000000000000000000000000000000)
    0x11e2: v11e2(0xff) = CONST 
    0x11e4: v11e4 = AND v11e2(0xff), v11e1
    0x11e5: v11e5(0x9) = CONST 
    0x11e8: v11e8 = GT v11e4, v11e5(0x9)
    0x11e9: v11e9 = ISZERO v11e8
    0x11ea: v11ea(0x11ef) = CONST 
    0x11ed: JUMPI v11ea(0x11ef), v11e9

    Begin block 0x11ee
    prev=[0x11d4], succ=[]
    =================================
    0x11ee: THROW 

    Begin block 0x11ef
    prev=[0x11d4], succ=[0x11f7, 0x1212]
    =================================
    0x11f0: v11f0 = EQ v11e4, v11c8(0x6)
    0x11f2: v11f2 = ISZERO v11f0
    0x11f3: v11f3(0x1212) = CONST 
    0x11f6: JUMPI v11f3(0x1212), v11f2

    Begin block 0x11f7
    prev=[0x11ef], succ=[0x1203, 0x1204]
    =================================
    0x11f8: v11f8(0x8) = CONST 
    0x11fa: v11fa(0x9) = CONST 
    0x11fd: v11fd(0x0) = GT v11f8(0x8), v11fa(0x9)
    0x11fe: v11fe(0x1) = ISZERO v11fd(0x0)
    0x11ff: v11ff(0x1204) = CONST 
    0x1202: JUMPI v11ff(0x1204), v11fe(0x1)

    Begin block 0x1203
    prev=[0x11f7], succ=[]
    =================================
    0x1203: THROW 

    Begin block 0x1204
    prev=[0x11f7], succ=[0x120f, 0x1210]
    =================================
    0x1206: v1206(0x9) = CONST 
    0x1209: v1209 = GT vedbarg0, v1206(0x9)
    0x120a: v120a = ISZERO v1209
    0x120b: v120b(0x1210) = CONST 
    0x120e: JUMPI v120b(0x1210), v120a

    Begin block 0x120f
    prev=[0x1204], succ=[]
    =================================
    0x120f: THROW 

    Begin block 0x1210
    prev=[0x1204], succ=[0x1212]
    =================================
    0x1211: v1211 = EQ vedbarg0, v11f8(0x8)
    0x1ade4: v1ade4(0x1212) = CONST 
    0x1ae04: JUMP v1ade4(0x1212)

    Begin block 0x1212
    prev=[0x11ef, 0x1210], succ=[0x1213]
    =================================
    0x1b7e4: v1b7e4(0x1213) = CONST 
    0x1b804: JUMP v1b7e4(0x1213)

    Begin block 0x1213
    prev=[0x11c1, 0x1212], succ=[0x1219, 0x1233]
    =================================
    0x1213_0x0: v1213_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9, v10fa, v111b, v114c, v116d, v119e, v11bf, v11f0, v1211
    0x1215: v1215(0x1233) = CONST 
    0x1218: JUMPI v1215(0x1233), v1213_0

    Begin block 0x1219
    prev=[0x1213], succ=[0x1224, 0x1225]
    =================================
    0x121a: v121a(0x9) = CONST 
    0x121e: v121e(0x0) = GT v121a(0x9), v121a(0x9)
    0x121f: v121f(0x1) = ISZERO v121e(0x0)
    0x1220: v1220(0x1225) = CONST 
    0x1223: JUMPI v1220(0x1225), v121f(0x1)

    Begin block 0x1224
    prev=[0x1219], succ=[]
    =================================
    0x1224: THROW 

    Begin block 0x1225
    prev=[0x1219], succ=[0x1230, 0x1231]
    =================================
    0x1227: v1227(0x9) = CONST 
    0x122a: v122a = GT vedbarg0, v1227(0x9)
    0x122b: v122b = ISZERO v122a
    0x122c: v122c(0x1231) = CONST 
    0x122f: JUMPI v122c(0x1231), v122b

    Begin block 0x1230
    prev=[0x1225], succ=[]
    =================================
    0x1230: THROW 

    Begin block 0x1231
    prev=[0x1225], succ=[0x1233]
    =================================
    0x1232: v1232 = EQ vedbarg0, v121a(0x9)
    0x1c1e4: v1c1e4(0x1233) = CONST 
    0x1c204: JUMP v1c1e4(0x1233)

    Begin block 0x1233
    prev=[0x1213, 0x1231], succ=[0x123a, 0x123e]
    =================================
    0x1233_0x0: v1233_0 = PHI vf61, vf82, vfb2, vfd3, v1004, v1025, v1056, v1077, v10a8, v10c9, v10fa, v111b, v114c, v116d, v119e, v11bf, v11f0, v1211, v1232
    0x1234: v1234 = ISZERO v1233_0
    0x1235: v1235 = ISZERO v1234
    0x1236: v1236(0x123e) = CONST 
    0x1239: JUMPI v1236(0x123e), v1235

    Begin block 0x123a
    prev=[0x1233], succ=[]
    =================================
    0x123a: v123a(0x0) = CONST 
    0x123d: REVERT v123a(0x0), v123a(0x0)

    Begin block 0x123e
    prev=[0x1233], succ=[0x125b, 0x125c]
    =================================
    0x1240: v1240(0x2) = CONST 
    0x1242: v1242(0x14) = CONST 
    0x1244: v1244(0x100) = CONST 
    0x1247: v1247(0x10000000000000000000000000000000000000000) = EXP v1244(0x100), v1242(0x14)
    0x1249: v1249 = SLOAD v1240(0x2)
    0x124b: v124b(0xff) = CONST 
    0x124d: v124d(0xff0000000000000000000000000000000000000000) = MUL v124b(0xff), v1247(0x10000000000000000000000000000000000000000)
    0x124e: v124e(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v124d(0xff0000000000000000000000000000000000000000)
    0x124f: v124f = AND v124e(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1249
    0x1252: v1252(0x9) = CONST 
    0x1255: v1255 = GT vedbarg0, v1252(0x9)
    0x1256: v1256 = ISZERO v1255
    0x1257: v1257(0x125c) = CONST 
    0x125a: JUMPI v1257(0x125c), v1256

    Begin block 0x125b
    prev=[0x123e], succ=[]
    =================================
    0x125b: THROW 

    Begin block 0x125c
    prev=[0x123e], succ=[0x126d, 0x126e]
    =================================
    0x125d: v125d = MUL vedbarg0, v1247(0x10000000000000000000000000000000000000000)
    0x125e: v125e = OR v125d, v124f
    0x1260: SSTORE v1240(0x2), v125e
    0x1262: v1262(0x2) = CONST 
    0x1264: v1264(0x9) = CONST 
    0x1267: v1267(0x0) = GT v1262(0x2), v1264(0x9)
    0x1268: v1268(0x1) = ISZERO v1267(0x0)
    0x1269: v1269(0x126e) = CONST 
    0x126c: JUMPI v1269(0x126e), v1268(0x1)

    Begin block 0x126d
    prev=[0x125c], succ=[]
    =================================
    0x126d: THROW 

    Begin block 0x126e
    prev=[0x125c], succ=[0x1279, 0x127a]
    =================================
    0x1270: v1270(0x9) = CONST 
    0x1273: v1273 = GT vedbarg0, v1270(0x9)
    0x1274: v1274 = ISZERO v1273
    0x1275: v1275(0x127a) = CONST 
    0x1278: JUMPI v1275(0x127a), v1274

    Begin block 0x1279
    prev=[0x126e], succ=[]
    =================================
    0x1279: THROW 

    Begin block 0x127a
    prev=[0x126e], succ=[0x1281, 0x129c]
    =================================
    0x127b: v127b = EQ vedbarg0, v1262(0x2)
    0x127d: v127d(0x129c) = CONST 
    0x1280: JUMPI v127d(0x129c), v127b

    Begin block 0x1281
    prev=[0x127a], succ=[0x128d, 0x128e]
    =================================
    0x1282: v1282(0x4) = CONST 
    0x1284: v1284(0x9) = CONST 
    0x1287: v1287(0x0) = GT v1282(0x4), v1284(0x9)
    0x1288: v1288(0x1) = ISZERO v1287(0x0)
    0x1289: v1289(0x128e) = CONST 
    0x128c: JUMPI v1289(0x128e), v1288(0x1)

    Begin block 0x128d
    prev=[0x1281], succ=[]
    =================================
    0x128d: THROW 

    Begin block 0x128e
    prev=[0x1281], succ=[0x1299, 0x129a]
    =================================
    0x1290: v1290(0x9) = CONST 
    0x1293: v1293 = GT vedbarg0, v1290(0x9)
    0x1294: v1294 = ISZERO v1293
    0x1295: v1295(0x129a) = CONST 
    0x1298: JUMPI v1295(0x129a), v1294

    Begin block 0x1299
    prev=[0x128e], succ=[]
    =================================
    0x1299: THROW 

    Begin block 0x129a
    prev=[0x128e], succ=[0x129c]
    =================================
    0x129b: v129b = EQ vedbarg0, v1282(0x4)
    0x1cbe4: v1cbe4(0x129c) = CONST 
    0x1cc04: JUMP v1cbe4(0x129c)

    Begin block 0x129c
    prev=[0x127a, 0x129a], succ=[0x12a2, 0x12bd]
    =================================
    0x129c_0x0: v129c_0 = PHI v127b, v129b
    0x129e: v129e(0x12bd) = CONST 
    0x12a1: JUMPI v129e(0x12bd), v129c_0

    Begin block 0x12a2
    prev=[0x129c], succ=[0x12ae, 0x12af]
    =================================
    0x12a3: v12a3(0x5) = CONST 
    0x12a5: v12a5(0x9) = CONST 
    0x12a8: v12a8(0x0) = GT v12a3(0x5), v12a5(0x9)
    0x12a9: v12a9(0x1) = ISZERO v12a8(0x0)
    0x12aa: v12aa(0x12af) = CONST 
    0x12ad: JUMPI v12aa(0x12af), v12a9(0x1)

    Begin block 0x12ae
    prev=[0x12a2], succ=[]
    =================================
    0x12ae: THROW 

    Begin block 0x12af
    prev=[0x12a2], succ=[0x12ba, 0x12bb]
    =================================
    0x12b1: v12b1(0x9) = CONST 
    0x12b4: v12b4 = GT vedbarg0, v12b1(0x9)
    0x12b5: v12b5 = ISZERO v12b4
    0x12b6: v12b6(0x12bb) = CONST 
    0x12b9: JUMPI v12b6(0x12bb), v12b5

    Begin block 0x12ba
    prev=[0x12af], succ=[]
    =================================
    0x12ba: THROW 

    Begin block 0x12bb
    prev=[0x12af], succ=[0x12bd]
    =================================
    0x12bc: v12bc = EQ vedbarg0, v12a3(0x5)
    0x1d5e4: v1d5e4(0x12bd) = CONST 
    0x1d604: JUMP v1d5e4(0x12bd)

    Begin block 0x12bd
    prev=[0x129c, 0x12bb], succ=[0x12c3, 0x12de]
    =================================
    0x12bd_0x0: v12bd_0 = PHI v127b, v129b, v12bc
    0x12bf: v12bf(0x12de) = CONST 
    0x12c2: JUMPI v12bf(0x12de), v12bd_0

    Begin block 0x12c3
    prev=[0x12bd], succ=[0x12cf, 0x12d0]
    =================================
    0x12c4: v12c4(0x6) = CONST 
    0x12c6: v12c6(0x9) = CONST 
    0x12c9: v12c9(0x0) = GT v12c4(0x6), v12c6(0x9)
    0x12ca: v12ca(0x1) = ISZERO v12c9(0x0)
    0x12cb: v12cb(0x12d0) = CONST 
    0x12ce: JUMPI v12cb(0x12d0), v12ca(0x1)

    Begin block 0x12cf
    prev=[0x12c3], succ=[]
    =================================
    0x12cf: THROW 

    Begin block 0x12d0
    prev=[0x12c3], succ=[0x12db, 0x12dc]
    =================================
    0x12d2: v12d2(0x9) = CONST 
    0x12d5: v12d5 = GT vedbarg0, v12d2(0x9)
    0x12d6: v12d6 = ISZERO v12d5
    0x12d7: v12d7(0x12dc) = CONST 
    0x12da: JUMPI v12d7(0x12dc), v12d6

    Begin block 0x12db
    prev=[0x12d0], succ=[]
    =================================
    0x12db: THROW 

    Begin block 0x12dc
    prev=[0x12d0], succ=[0x12de]
    =================================
    0x12dd: v12dd = EQ vedbarg0, v12c4(0x6)
    0x1dfe4: v1dfe4(0x12de) = CONST 
    0x1e004: JUMP v1dfe4(0x12de)

    Begin block 0x12de
    prev=[0x12bd, 0x12dc], succ=[0x12e4, 0x12ec]
    =================================
    0x12de_0x0: v12de_0 = PHI v127b, v129b, v12bc, v12dd
    0x12df: v12df = ISZERO v12de_0
    0x12e0: v12e0(0x12ec) = CONST 
    0x12e3: JUMPI v12e0(0x12ec), v12df

    Begin block 0x12e4
    prev=[0x12de], succ=[0x12ec]
    =================================
    0x12e4: v12e4(0x0) = CONST 
    0x12e6: v12e6(0x11) = CONST 
    0x12ea: SSTORE v12e6(0x11), v12e4(0x0)
    0x1e9e4: v1e9e4(0x12ec) = CONST 
    0x1ea04: JUMP v1e9e4(0x12ec)

    Begin block 0x12ec
    prev=[0x12de, 0x12e4], succ=[0x12f8, 0x12f9]
    =================================
    0x12ed: v12ed(0x8) = CONST 
    0x12ef: v12ef(0x9) = CONST 
    0x12f2: v12f2(0x0) = GT v12ed(0x8), v12ef(0x9)
    0x12f3: v12f3(0x1) = ISZERO v12f2(0x0)
    0x12f4: v12f4(0x12f9) = CONST 
    0x12f7: JUMPI v12f4(0x12f9), v12f3(0x1)

    Begin block 0x12f8
    prev=[0x12ec], succ=[]
    =================================
    0x12f8: THROW 

    Begin block 0x12f9
    prev=[0x12ec], succ=[0x1304, 0x1305]
    =================================
    0x12fb: v12fb(0x9) = CONST 
    0x12fe: v12fe = GT vedbarg0, v12fb(0x9)
    0x12ff: v12ff = ISZERO v12fe
    0x1300: v1300(0x1305) = CONST 
    0x1303: JUMPI v1300(0x1305), v12ff

    Begin block 0x1304
    prev=[0x12f9], succ=[]
    =================================
    0x1304: THROW 

    Begin block 0x1305
    prev=[0x12f9], succ=[0x130c, 0x44c4c]
    =================================
    0x1306: v1306 = EQ vedbarg0, v12ed(0x8)
    0x1307: v1307 = ISZERO v1306
    0x1308: v1308(0x44c4c) = CONST 
    0x130b: JUMPI v1308(0x44c4c), v1307

    Begin block 0x130c
    prev=[0x1305], succ=[0x1313]
    =================================
    0x130c: v130c(0x1313) = CONST 
    0x130f: v130f(0x1cd1) = CONST 
    0x1312: CALLPRIVATE v130f(0x1cd1), v130c(0x1313)

    Begin block 0x1313
    prev=[0x130c], succ=[0x65753]
    =================================
    0x1f3e4: v1f3e4(0x65753) = CONST 
    0x1f404: JUMP v1f3e4(0x65753)

    Begin block 0x65753
    prev=[0x1313], succ=[]
    =================================
    0x65756: RETURNPRIVATE vedbarg1

    Begin block 0x44c4c
    prev=[0x1305], succ=[]
    =================================
    0x44c4f: RETURNPRIVATE vedbarg1

}

