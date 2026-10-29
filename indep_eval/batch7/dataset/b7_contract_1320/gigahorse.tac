// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1320
// Public functions (42):
//   Agents(address)  [0x6e84f870]
//   AlreadyReward(uint256)  [0x2c40ef8b]
//   CreateDuel(address)  [0x7e218fa1]
//   CreateDuel(address,int256)  [0xe2dd3e0c]
//   DeleteDuel(uint256)  [0x38520451]
//   Duels(uint256)  [0x7a1b4fe5]
//   GetWin(uint256)  [0xa5d54a9d]
//   RefAddr(address)  [0xb5668b42]
//   RefGroup(int256)  [0x210e2c5d]
//   RespondDuel(uint256)  [0xd5a50165]
//   acceptOwnership()  [0x79ba5097]
//   defAgent()  [0x9e5fd0bb]
//   fallback()  [0x00000000]
//   fee()  [0xddca3f43]
//   max()  [0x6ac5db19]
//   min()  [0xf8897945]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   period()  [0xef78d4fd]
//   refGroupFee()  [0xa6844c14]
//   refLevel1Fee()  [0x43e3b576]
//   refLevel2Fee()  [0x948102ac]
//   reward(uint256)  [0xa9fb763c]
//   rewardAddr(address)  [0x66d1d8f8]
//   rewardGroup(address)  [0x50cdea09]
//   setFee(uint256)  [0x69fe0e2d]
//   setMax(uint256)  [0x1fe9eabc]
//   setMin(uint256)  [0x45dc3dd8]
//   setPeriod(uint256)  [0xf3a9f65]
//   setRefAddr(address,address)  [0xbcbc8250]
//   setRefGroup(int256,address)  [0x30893e47]
//   setRefGroupFee(uint256)  [0x2ff11f26]
//   setRefLevel1Fee(uint256)  [0xb8ecaed7]
//   setRefLevel2Fee(uint256)  [0x7349a3c2]
//   setStart(uint256)  [0xf6a03ebf]
//   start()  [0xbe9a6555]
//   transferOwnership(address)  [0xf2fde38b]
//   updateAgent(address,bool)  [0xfaad6eb5]
//   withdraw()  [0x3ccfd60b]
//   withdrawRefAddr()  [0xd903aa97]
//   withdrawRefBoth()  [0x29cc2584]
//   withdrawRefGroup()  [0x2bbb6f0c]
// Storage (19 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, type: struct_844[]   [from StorageOffset_Type]
//   slot 0xd, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0xe, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0xf, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x10, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x11, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x12, type: mapping (uint256 => bool)   [from StorageOffset_Type]
// Access-guarded functions (12):
//   setFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMax(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setMin(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setPeriod(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setRefAddr(address,address) guarded by 0x3
//   setRefGroup(int256,address) guarded by 0x3
//   setRefGroupFee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setRefLevel1Fee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setRefLevel2Fee(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   setStart(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   updateAgent(address,bool) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x7b0c0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x60cc0: v60cc0(0x7b0c0) = CONST 
    0x60ce0: JUMPI v60cc0(0x7b0c0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x7bac0]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xf3a9f65) = CONST 
    0x3b: v3b = EQ v34, v35(0xf3a9f65)
    0x616c0: v616c0(0x7bac0) = CONST 
    0x616e0: JUMPI v616c0(0x7bac0), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x7c4c0]
    =================================
    0x41: v41(0x1fe9eabc) = CONST 
    0x46: v46 = EQ v41(0x1fe9eabc), v34
    0x620c0: v620c0(0x7c4c0) = CONST 
    0x620e0: JUMPI v620c0(0x7c4c0), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x7cec0]
    =================================
    0x4c: v4c(0x210e2c5d) = CONST 
    0x51: v51 = EQ v4c(0x210e2c5d), v34
    0x62ac0: v62ac0(0x7cec0) = CONST 
    0x62ae0: JUMPI v62ac0(0x7cec0), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x7d8c0]
    =================================
    0x57: v57(0x29cc2584) = CONST 
    0x5c: v5c = EQ v57(0x29cc2584), v34
    0x634c0: v634c0(0x7d8c0) = CONST 
    0x634e0: JUMPI v634c0(0x7d8c0), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x7e2c0]
    =================================
    0x62: v62(0x2bbb6f0c) = CONST 
    0x67: v67 = EQ v62(0x2bbb6f0c), v34
    0x63ec0: v63ec0(0x7e2c0) = CONST 
    0x63ee0: JUMPI v63ec0(0x7e2c0), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x7ecc0]
    =================================
    0x6d: v6d(0x2c40ef8b) = CONST 
    0x72: v72 = EQ v6d(0x2c40ef8b), v34
    0x648c0: v648c0(0x7ecc0) = CONST 
    0x648e0: JUMPI v648c0(0x7ecc0), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x7f6c0]
    =================================
    0x78: v78(0x2ff11f26) = CONST 
    0x7d: v7d = EQ v78(0x2ff11f26), v34
    0x652c0: v652c0(0x7f6c0) = CONST 
    0x652e0: JUMPI v652c0(0x7f6c0), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x800c0]
    =================================
    0x83: v83(0x30893e47) = CONST 
    0x88: v88 = EQ v83(0x30893e47), v34
    0x65cc0: v65cc0(0x800c0) = CONST 
    0x65ce0: JUMPI v65cc0(0x800c0), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x80ac0]
    =================================
    0x8e: v8e(0x38520451) = CONST 
    0x93: v93 = EQ v8e(0x38520451), v34
    0x666c0: v666c0(0x80ac0) = CONST 
    0x666e0: JUMPI v666c0(0x80ac0), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x814c0]
    =================================
    0x99: v99(0x3ccfd60b) = CONST 
    0x9e: v9e = EQ v99(0x3ccfd60b), v34
    0x670c0: v670c0(0x814c0) = CONST 
    0x670e0: JUMPI v670c0(0x814c0), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x81ec0]
    =================================
    0xa4: va4(0x43e3b576) = CONST 
    0xa9: va9 = EQ va4(0x43e3b576), v34
    0x67ac0: v67ac0(0x81ec0) = CONST 
    0x67ae0: JUMPI v67ac0(0x81ec0), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x828c0]
    =================================
    0xaf: vaf(0x45dc3dd8) = CONST 
    0xb4: vb4 = EQ vaf(0x45dc3dd8), v34
    0x684c0: v684c0(0x828c0) = CONST 
    0x684e0: JUMPI v684c0(0x828c0), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x832c0]
    =================================
    0xba: vba(0x50cdea09) = CONST 
    0xbf: vbf = EQ vba(0x50cdea09), v34
    0x68ec0: v68ec0(0x832c0) = CONST 
    0x68ee0: JUMPI v68ec0(0x832c0), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x83cc0]
    =================================
    0xc5: vc5(0x66d1d8f8) = CONST 
    0xca: vca = EQ vc5(0x66d1d8f8), v34
    0x698c0: v698c0(0x83cc0) = CONST 
    0x698e0: JUMPI v698c0(0x83cc0), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x846c0]
    =================================
    0xd0: vd0(0x69fe0e2d) = CONST 
    0xd5: vd5 = EQ vd0(0x69fe0e2d), v34
    0x6a2c0: v6a2c0(0x846c0) = CONST 
    0x6a2e0: JUMPI v6a2c0(0x846c0), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x850c0]
    =================================
    0xdb: vdb(0x6ac5db19) = CONST 
    0xe0: ve0 = EQ vdb(0x6ac5db19), v34
    0x6acc0: v6acc0(0x850c0) = CONST 
    0x6ace0: JUMPI v6acc0(0x850c0), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x85ac0]
    =================================
    0xe6: ve6(0x6e84f870) = CONST 
    0xeb: veb = EQ ve6(0x6e84f870), v34
    0x6b6c0: v6b6c0(0x85ac0) = CONST 
    0x6b6e0: JUMPI v6b6c0(0x85ac0), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x864c0]
    =================================
    0xf1: vf1(0x7349a3c2) = CONST 
    0xf6: vf6 = EQ vf1(0x7349a3c2), v34
    0x6c0c0: v6c0c0(0x864c0) = CONST 
    0x6c0e0: JUMPI v6c0c0(0x864c0), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x86ec0]
    =================================
    0xfc: vfc(0x79ba5097) = CONST 
    0x101: v101 = EQ vfc(0x79ba5097), v34
    0x6cac0: v6cac0(0x86ec0) = CONST 
    0x6cae0: JUMPI v6cac0(0x86ec0), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x878c0]
    =================================
    0x107: v107(0x7a1b4fe5) = CONST 
    0x10c: v10c = EQ v107(0x7a1b4fe5), v34
    0x6d4c0: v6d4c0(0x878c0) = CONST 
    0x6d4e0: JUMPI v6d4c0(0x878c0), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x882c0]
    =================================
    0x112: v112(0x7e218fa1) = CONST 
    0x117: v117 = EQ v112(0x7e218fa1), v34
    0x6dec0: v6dec0(0x882c0) = CONST 
    0x6dee0: JUMPI v6dec0(0x882c0), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x88cc0]
    =================================
    0x11d: v11d(0x8da5cb5b) = CONST 
    0x122: v122 = EQ v11d(0x8da5cb5b), v34
    0x6e8c0: v6e8c0(0x88cc0) = CONST 
    0x6e8e0: JUMPI v6e8c0(0x88cc0), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x896c0]
    =================================
    0x128: v128(0x948102ac) = CONST 
    0x12d: v12d = EQ v128(0x948102ac), v34
    0x6f2c0: v6f2c0(0x896c0) = CONST 
    0x6f2e0: JUMPI v6f2c0(0x896c0), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x8a0c0]
    =================================
    0x133: v133(0x9e5fd0bb) = CONST 
    0x138: v138 = EQ v133(0x9e5fd0bb), v34
    0x6fcc0: v6fcc0(0x8a0c0) = CONST 
    0x6fce0: JUMPI v6fcc0(0x8a0c0), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x8aac0]
    =================================
    0x13e: v13e(0xa5d54a9d) = CONST 
    0x143: v143 = EQ v13e(0xa5d54a9d), v34
    0x706c0: v706c0(0x8aac0) = CONST 
    0x706e0: JUMPI v706c0(0x8aac0), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x153, 0x8b4c0]
    =================================
    0x149: v149(0xa6844c14) = CONST 
    0x14e: v14e = EQ v149(0xa6844c14), v34
    0x710c0: v710c0(0x8b4c0) = CONST 
    0x710e0: JUMPI v710c0(0x8b4c0), v14e

    Begin block 0x153
    prev=[0x148], succ=[0x15e, 0x8bec0]
    =================================
    0x154: v154(0xa9fb763c) = CONST 
    0x159: v159 = EQ v154(0xa9fb763c), v34
    0x71ac0: v71ac0(0x8bec0) = CONST 
    0x71ae0: JUMPI v71ac0(0x8bec0), v159

    Begin block 0x15e
    prev=[0x153], succ=[0x169, 0x8c8c0]
    =================================
    0x15f: v15f(0xb5668b42) = CONST 
    0x164: v164 = EQ v15f(0xb5668b42), v34
    0x724c0: v724c0(0x8c8c0) = CONST 
    0x724e0: JUMPI v724c0(0x8c8c0), v164

    Begin block 0x169
    prev=[0x15e], succ=[0x174, 0x8d2c0]
    =================================
    0x16a: v16a(0xb8ecaed7) = CONST 
    0x16f: v16f = EQ v16a(0xb8ecaed7), v34
    0x72ec0: v72ec0(0x8d2c0) = CONST 
    0x72ee0: JUMPI v72ec0(0x8d2c0), v16f

    Begin block 0x174
    prev=[0x169], succ=[0x17f, 0x8dcc0]
    =================================
    0x175: v175(0xbcbc8250) = CONST 
    0x17a: v17a = EQ v175(0xbcbc8250), v34
    0x738c0: v738c0(0x8dcc0) = CONST 
    0x738e0: JUMPI v738c0(0x8dcc0), v17a

    Begin block 0x17f
    prev=[0x174], succ=[0x18a, 0x8e6c0]
    =================================
    0x180: v180(0xbe9a6555) = CONST 
    0x185: v185 = EQ v180(0xbe9a6555), v34
    0x742c0: v742c0(0x8e6c0) = CONST 
    0x742e0: JUMPI v742c0(0x8e6c0), v185

    Begin block 0x18a
    prev=[0x17f], succ=[0x195, 0x8f0c0]
    =================================
    0x18b: v18b(0xd4ee1d90) = CONST 
    0x190: v190 = EQ v18b(0xd4ee1d90), v34
    0x74cc0: v74cc0(0x8f0c0) = CONST 
    0x74ce0: JUMPI v74cc0(0x8f0c0), v190

    Begin block 0x195
    prev=[0x18a], succ=[0x1a0, 0x8fac0]
    =================================
    0x196: v196(0xd5a50165) = CONST 
    0x19b: v19b = EQ v196(0xd5a50165), v34
    0x756c0: v756c0(0x8fac0) = CONST 
    0x756e0: JUMPI v756c0(0x8fac0), v19b

    Begin block 0x1a0
    prev=[0x195], succ=[0x1ab, 0x904c0]
    =================================
    0x1a1: v1a1(0xd903aa97) = CONST 
    0x1a6: v1a6 = EQ v1a1(0xd903aa97), v34
    0x760c0: v760c0(0x904c0) = CONST 
    0x760e0: JUMPI v760c0(0x904c0), v1a6

    Begin block 0x1ab
    prev=[0x1a0], succ=[0x1b6, 0x90ec0]
    =================================
    0x1ac: v1ac(0xddca3f43) = CONST 
    0x1b1: v1b1 = EQ v1ac(0xddca3f43), v34
    0x76ac0: v76ac0(0x90ec0) = CONST 
    0x76ae0: JUMPI v76ac0(0x90ec0), v1b1

    Begin block 0x1b6
    prev=[0x1ab], succ=[0x1c1, 0x918c0]
    =================================
    0x1b7: v1b7(0xe2dd3e0c) = CONST 
    0x1bc: v1bc = EQ v1b7(0xe2dd3e0c), v34
    0x774c0: v774c0(0x918c0) = CONST 
    0x774e0: JUMPI v774c0(0x918c0), v1bc

    Begin block 0x1c1
    prev=[0x1b6], succ=[0x1cc, 0x922c0]
    =================================
    0x1c2: v1c2(0xef78d4fd) = CONST 
    0x1c7: v1c7 = EQ v1c2(0xef78d4fd), v34
    0x77ec0: v77ec0(0x922c0) = CONST 
    0x77ee0: JUMPI v77ec0(0x922c0), v1c7

    Begin block 0x1cc
    prev=[0x1c1], succ=[0x1d7, 0x92cc0]
    =================================
    0x1cd: v1cd(0xf2fde38b) = CONST 
    0x1d2: v1d2 = EQ v1cd(0xf2fde38b), v34
    0x788c0: v788c0(0x92cc0) = CONST 
    0x788e0: JUMPI v788c0(0x92cc0), v1d2

    Begin block 0x1d7
    prev=[0x1cc], succ=[0x1e2, 0x936c0]
    =================================
    0x1d8: v1d8(0xf6a03ebf) = CONST 
    0x1dd: v1dd = EQ v1d8(0xf6a03ebf), v34
    0x792c0: v792c0(0x936c0) = CONST 
    0x792e0: JUMPI v792c0(0x936c0), v1dd

    Begin block 0x1e2
    prev=[0x1d7], succ=[0x1ed, 0x940c0]
    =================================
    0x1e3: v1e3(0xf8897945) = CONST 
    0x1e8: v1e8 = EQ v1e3(0xf8897945), v34
    0x79cc0: v79cc0(0x940c0) = CONST 
    0x79ce0: JUMPI v79cc0(0x940c0), v1e8

    Begin block 0x1ed
    prev=[0x1e2], succ=[0x7b0c0, 0x94ac0]
    =================================
    0x1ee: v1ee(0xfaad6eb5) = CONST 
    0x1f3: v1f3 = EQ v1ee(0xfaad6eb5), v34
    0x7a6c0: v7a6c0(0x94ac0) = CONST 
    0x7a6e0: JUMPI v7a6c0(0x94ac0), v1f3

    Begin block 0x7b0c0
    prev=[0x0, 0x1ed], succ=[]
    =================================
    0x7b0e0: v7b0e0(0x1f8) = CONST 
    0x7b100: CALLPRIVATE v7b0e0(0x1f8)

    Begin block 0x94ac0
    prev=[0x1ed], succ=[]
    =================================
    0x94ae0: v94ae0(0x672) = CONST 
    0x94b00: CALLPRIVATE v94ae0(0x672)

    Begin block 0x940c0
    prev=[0x1e2], succ=[]
    =================================
    0x940e0: v940e0(0x65d) = CONST 
    0x94100: CALLPRIVATE v940e0(0x65d)

    Begin block 0x936c0
    prev=[0x1d7], succ=[]
    =================================
    0x936e0: v936e0(0x645) = CONST 
    0x93700: CALLPRIVATE v936e0(0x645)

    Begin block 0x92cc0
    prev=[0x1cc], succ=[]
    =================================
    0x92ce0: v92ce0(0x624) = CONST 
    0x92d00: CALLPRIVATE v92ce0(0x624)

    Begin block 0x922c0
    prev=[0x1c1], succ=[]
    =================================
    0x922e0: v922e0(0x60f) = CONST 
    0x92300: CALLPRIVATE v922e0(0x60f)

    Begin block 0x918c0
    prev=[0x1b6], succ=[]
    =================================
    0x918e0: v918e0(0x5f8) = CONST 
    0x91900: CALLPRIVATE v918e0(0x5f8)

    Begin block 0x90ec0
    prev=[0x1ab], succ=[]
    =================================
    0x90ee0: v90ee0(0x5e3) = CONST 
    0x90f00: CALLPRIVATE v90ee0(0x5e3)

    Begin block 0x904c0
    prev=[0x1a0], succ=[]
    =================================
    0x904e0: v904e0(0x5ce) = CONST 
    0x90500: CALLPRIVATE v904e0(0x5ce)

    Begin block 0x8fac0
    prev=[0x195], succ=[]
    =================================
    0x8fae0: v8fae0(0x5c3) = CONST 
    0x8fb00: CALLPRIVATE v8fae0(0x5c3)

    Begin block 0x8f0c0
    prev=[0x18a], succ=[]
    =================================
    0x8f0e0: v8f0e0(0x5ae) = CONST 
    0x8f100: CALLPRIVATE v8f0e0(0x5ae)

    Begin block 0x8e6c0
    prev=[0x17f], succ=[]
    =================================
    0x8e6e0: v8e6e0(0x599) = CONST 
    0x8e700: CALLPRIVATE v8e6e0(0x599)

    Begin block 0x8dcc0
    prev=[0x174], succ=[]
    =================================
    0x8dce0: v8dce0(0x572) = CONST 
    0x8dd00: CALLPRIVATE v8dce0(0x572)

    Begin block 0x8d2c0
    prev=[0x169], succ=[]
    =================================
    0x8d2e0: v8d2e0(0x55a) = CONST 
    0x8d300: CALLPRIVATE v8d2e0(0x55a)

    Begin block 0x8c8c0
    prev=[0x15e], succ=[]
    =================================
    0x8c8e0: v8c8e0(0x539) = CONST 
    0x8c900: CALLPRIVATE v8c8e0(0x539)

    Begin block 0x8bec0
    prev=[0x153], succ=[]
    =================================
    0x8bee0: v8bee0(0x521) = CONST 
    0x8bf00: CALLPRIVATE v8bee0(0x521)

    Begin block 0x8b4c0
    prev=[0x148], succ=[]
    =================================
    0x8b4e0: v8b4e0(0x50c) = CONST 
    0x8b500: CALLPRIVATE v8b4e0(0x50c)

    Begin block 0x8aac0
    prev=[0x13d], succ=[]
    =================================
    0x8aae0: v8aae0(0x4f4) = CONST 
    0x8ab00: CALLPRIVATE v8aae0(0x4f4)

    Begin block 0x8a0c0
    prev=[0x132], succ=[]
    =================================
    0x8a0e0: v8a0e0(0x4df) = CONST 
    0x8a100: CALLPRIVATE v8a0e0(0x4df)

    Begin block 0x896c0
    prev=[0x127], succ=[]
    =================================
    0x896e0: v896e0(0x4ca) = CONST 
    0x89700: CALLPRIVATE v896e0(0x4ca)

    Begin block 0x88cc0
    prev=[0x11c], succ=[]
    =================================
    0x88ce0: v88ce0(0x4b5) = CONST 
    0x88d00: CALLPRIVATE v88ce0(0x4b5)

    Begin block 0x882c0
    prev=[0x111], succ=[]
    =================================
    0x882e0: v882e0(0x4a1) = CONST 
    0x88300: CALLPRIVATE v882e0(0x4a1)

    Begin block 0x878c0
    prev=[0x106], succ=[]
    =================================
    0x878e0: v878e0(0x41e) = CONST 
    0x87900: CALLPRIVATE v878e0(0x41e)

    Begin block 0x86ec0
    prev=[0xfb], succ=[]
    =================================
    0x86ee0: v86ee0(0x409) = CONST 
    0x86f00: CALLPRIVATE v86ee0(0x409)

    Begin block 0x864c0
    prev=[0xf0], succ=[]
    =================================
    0x864e0: v864e0(0x3f1) = CONST 
    0x86500: CALLPRIVATE v864e0(0x3f1)

    Begin block 0x85ac0
    prev=[0xe5], succ=[]
    =================================
    0x85ae0: v85ae0(0x3d0) = CONST 
    0x85b00: CALLPRIVATE v85ae0(0x3d0)

    Begin block 0x850c0
    prev=[0xda], succ=[]
    =================================
    0x850e0: v850e0(0x3bb) = CONST 
    0x85100: CALLPRIVATE v850e0(0x3bb)

    Begin block 0x846c0
    prev=[0xcf], succ=[]
    =================================
    0x846e0: v846e0(0x3a3) = CONST 
    0x84700: CALLPRIVATE v846e0(0x3a3)

    Begin block 0x83cc0
    prev=[0xc4], succ=[]
    =================================
    0x83ce0: v83ce0(0x382) = CONST 
    0x83d00: CALLPRIVATE v83ce0(0x382)

    Begin block 0x832c0
    prev=[0xb9], succ=[]
    =================================
    0x832e0: v832e0(0x361) = CONST 
    0x83300: CALLPRIVATE v832e0(0x361)

    Begin block 0x828c0
    prev=[0xae], succ=[]
    =================================
    0x828e0: v828e0(0x349) = CONST 
    0x82900: CALLPRIVATE v828e0(0x349)

    Begin block 0x81ec0
    prev=[0xa3], succ=[]
    =================================
    0x81ee0: v81ee0(0x322) = CONST 
    0x81f00: CALLPRIVATE v81ee0(0x322)

    Begin block 0x814c0
    prev=[0x98], succ=[]
    =================================
    0x814e0: v814e0(0x30d) = CONST 
    0x81500: CALLPRIVATE v814e0(0x30d)

    Begin block 0x80ac0
    prev=[0x8d], succ=[]
    =================================
    0x80ae0: v80ae0(0x2f5) = CONST 
    0x80b00: CALLPRIVATE v80ae0(0x2f5)

    Begin block 0x800c0
    prev=[0x82], succ=[]
    =================================
    0x800e0: v800e0(0x2d1) = CONST 
    0x80100: CALLPRIVATE v800e0(0x2d1)

    Begin block 0x7f6c0
    prev=[0x77], succ=[]
    =================================
    0x7f6e0: v7f6e0(0x2b9) = CONST 
    0x7f700: CALLPRIVATE v7f6e0(0x2b9)

    Begin block 0x7ecc0
    prev=[0x6c], succ=[]
    =================================
    0x7ece0: v7ece0(0x2a1) = CONST 
    0x7ed00: CALLPRIVATE v7ece0(0x2a1)

    Begin block 0x7e2c0
    prev=[0x61], succ=[]
    =================================
    0x7e2e0: v7e2e0(0x28c) = CONST 
    0x7e300: CALLPRIVATE v7e2e0(0x28c)

    Begin block 0x7d8c0
    prev=[0x56], succ=[]
    =================================
    0x7d8e0: v7d8e0(0x263) = CONST 
    0x7d900: CALLPRIVATE v7d8e0(0x263)

    Begin block 0x7cec0
    prev=[0x4b], succ=[]
    =================================
    0x7cee0: v7cee0(0x22f) = CONST 
    0x7cf00: CALLPRIVATE v7cee0(0x22f)

    Begin block 0x7c4c0
    prev=[0x40], succ=[]
    =================================
    0x7c4e0: v7c4e0(0x217) = CONST 
    0x7c500: CALLPRIVATE v7c4e0(0x217)

    Begin block 0x7bac0
    prev=[0xd], succ=[]
    =================================
    0x7bae0: v7bae0(0x1fd) = CONST 
    0x7bb00: CALLPRIVATE v7bae0(0x1fd)

}

function 0x176f(v176farg0) private {
    Begin block 0x176f
    prev=[], succ=[0x1788, 0x178c]
    =================================
    0x1770: v1770 = CALLER 
    0x1771: v1771(0x0) = CONST 
    0x1775: MSTORE v1771(0x0), v1770
    0x1776: v1776(0x11) = CONST 
    0x1778: v1778(0x20) = CONST 
    0x177a: MSTORE v1778(0x20), v1776(0x11)
    0x177b: v177b(0x40) = CONST 
    0x177e: v177e = SHA3 v1771(0x0), v177b(0x40)
    0x177f: v177f = SLOAD v177e
    0x1783: v1783 = LT v1771(0x0), v177f
    0x1784: v1784(0x178c) = CONST 
    0x1787: JUMPI v1784(0x178c), v1783

    Begin block 0x1788
    prev=[0x176f], succ=[]
    =================================
    0x1788: v1788(0x0) = CONST 
    0x178b: REVERT v1788(0x0), v1788(0x0)

    Begin block 0x178c
    prev=[0x176f], succ=[0x17c5, 0x7fb0x176f]
    =================================
    0x178e: v178e = CALLER 
    0x178f: v178f(0x0) = CONST 
    0x1793: MSTORE v178f(0x0), v178e
    0x1794: v1794(0x11) = CONST 
    0x1796: v1796(0x20) = CONST 
    0x1798: MSTORE v1796(0x20), v1794(0x11)
    0x1799: v1799(0x40) = CONST 
    0x179d: v179d = SHA3 v178f(0x0), v1799(0x40)
    0x179f: v179f = SLOAD v179d
    0x17a3: SSTORE v179d, v178f(0x0)
    0x17a5: v17a5 = MLOAD v1799(0x40)
    0x17aa: v17aa = ISZERO v179f
    0x17ab: v17ab(0x8fc) = CONST 
    0x17ae: v17ae = MUL v17ab(0x8fc), v17aa
    0x17b8: v17b8 = CALL v17ae, v178e, v179f, v17a5, v178f(0x0), v17a5, v178f(0x0)
    0x17be: v17be = ISZERO v17b8
    0x17c0: v17c0 = ISZERO v17be
    0x17c1: v17c1(0x7fb) = CONST 
    0x17c4: JUMPI v17c1(0x7fb), v17c0

    Begin block 0x17c5
    prev=[0x178c], succ=[]
    =================================
    0x17c5: v17c5 = RETURNDATASIZE 
    0x17c6: v17c6(0x0) = CONST 
    0x17c9: RETURNDATACOPY v17c6(0x0), v17c6(0x0), v17c5
    0x17ca: v17ca = RETURNDATASIZE 
    0x17cb: v17cb(0x0) = CONST 
    0x17cd: REVERT v17cb(0x0), v17ca

    Begin block 0x7fb0x176f
    prev=[0x178c], succ=[]
    =================================
    0x7fd0x176f: v176f7fd(0x40) = CONST 
    0x8000x176f: v176f800 = MLOAD v176f7fd(0x40)
    0x8030x176f: MSTORE v176f800, v179f
    0x8040x176f: v176f804 = CALLER 
    0x8050x176f: v176f805(0x20) = CONST 
    0x8080x176f: v176f808 = ADD v176f800, v176f805(0x20)
    0x8090x176f: MSTORE v176f808, v176f804
    0x80b0x176f: v176f80b = MLOAD v176f7fd(0x40)
    0x80c0x176f: v176f80c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4) = CONST 
    0x8310x176f: v176f831 = SUB v176f800, v176f80b
    0x8340x176f: v176f834 = ADD v176f7fd(0x40), v176f831
    0x8360x176f: LOG1 v176f80b, v176f834, v176f80c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4)
    0x8370x176f: v176f837(0x1) = CONST 
    0x83d0x176f: RETURNPRIVATE v176farg0, v176f837(0x1)

}

function 0x1a4b(v1a4barg0, v1a4barg1, v1a4barg2) private {
    Begin block 0x1a4b
    prev=[], succ=[0x1a59, 0x1a12b]
    =================================
    0x1a4c: v1a4c(0x0) = CONST 
    0x1a50: v1a50 = ADD v1a4barg0, v1a4barg1
    0x1a53: v1a53 = LT v1a50, v1a4barg1
    0x1a54: v1a54 = ISZERO v1a53
    0x1a55: v1a55(0x1a12b) = CONST 
    0x1a58: JUMPI v1a55(0x1a12b), v1a54

    Begin block 0x1a59
    prev=[0x1a4b], succ=[]
    =================================
    0x1a59: THROW 

    Begin block 0x1a12b
    prev=[0x1a4b], succ=[0x3064a]
    =================================
    0x252f7: v252f7(0x3064a) = CONST 
    0x25317: JUMP v252f7(0x3064a)

    Begin block 0x3064a
    prev=[0x1a12b], succ=[]
    =================================
    0x30650: RETURNPRIVATE v1a4barg2, v1a50

}

function 0x1a65(v1a65arg0, v1a65arg1, v1a65arg2) private {
    Begin block 0x1a65
    prev=[], succ=[0x1a70, 0x1a78]
    =================================
    0x1a66: v1a66(0x0) = CONST 
    0x1a6a: v1a6a = ISZERO v1a65arg1
    0x1a6b: v1a6b = ISZERO v1a6a
    0x1a6c: v1a6c(0x1a78) = CONST 
    0x1a6f: JUMPI v1a6c(0x1a78), v1a6b

    Begin block 0x1a70
    prev=[0x1a65], succ=[0x25337]
    =================================
    0x1a70: v1a70(0x0) = CONST 
    0x1a74: v1a74(0x25337) = CONST 
    0x1a77: JUMP v1a74(0x25337)

    Begin block 0x25337
    prev=[0x1a70], succ=[]
    =================================
    0x2533d: RETURNPRIVATE v1a65arg2, v1a70(0x0)

    Begin block 0x1a78
    prev=[0x1a65], succ=[0x1a87, 0x1a88]
    =================================
    0x1a7c: v1a7c = MUL v1a65arg0, v1a65arg1
    0x1a81: v1a81 = ISZERO v1a65arg1
    0x1a82: v1a82 = ISZERO v1a81
    0x1a83: v1a83(0x1a88) = CONST 
    0x1a86: JUMPI v1a83(0x1a88), v1a82

    Begin block 0x1a87
    prev=[0x1a78], succ=[]
    =================================
    0x1a87: THROW 

    Begin block 0x1a88
    prev=[0x1a78], succ=[0x1a8f, 0x1a90]
    =================================
    0x1a89: v1a89 = DIV v1a7c, v1a65arg1
    0x1a8a: v1a8a = EQ v1a89, v1a65arg0
    0x1a8b: v1a8b(0x1a90) = CONST 
    0x1a8e: JUMPI v1a8b(0x1a90), v1a8a

    Begin block 0x1a8f
    prev=[0x1a88], succ=[]
    =================================
    0x1a8f: THROW 

    Begin block 0x1a90
    prev=[0x1a88], succ=[]
    =================================
    0x1a91: v1a91(0x2710) = CONST 
    0x1a95: v1a95 = DIV v1a7c, v1a91(0x2710)
    0x1a9b: RETURNPRIVATE v1a65arg2, v1a95

}

function 0x1a9c(v1a9carg0, v1a9carg1, v1a9carg2) private {
    Begin block 0x1a9c
    prev=[], succ=[0x1aa8, 0x1aa9]
    =================================
    0x1a9d: v1a9d(0x0) = CONST 
    0x1aa2: v1aa2 = GT v1a9carg0, v1a9carg1
    0x1aa3: v1aa3 = ISZERO v1aa2
    0x1aa4: v1aa4(0x1aa9) = CONST 
    0x1aa7: JUMPI v1aa4(0x1aa9), v1aa3

    Begin block 0x1aa8
    prev=[0x1a9c], succ=[]
    =================================
    0x1aa8: THROW 

    Begin block 0x1aa9
    prev=[0x1a9c], succ=[]
    =================================
    0x1aad: v1aad = SUB v1a9carg1, v1a9carg0
    0x1aaf: RETURNPRIVATE v1a9carg2, v1aad

}

function 0x1ab0(v1ab0arg0, v1ab0arg1, v1ab0arg2) private {
    Begin block 0x1ab0
    prev=[], succ=[0x1abb, 0x1ac3]
    =================================
    0x1ab1: v1ab1(0x0) = CONST 
    0x1ab5: v1ab5 = ISZERO v1ab0arg1
    0x1ab6: v1ab6 = ISZERO v1ab5
    0x1ab7: v1ab7(0x1ac3) = CONST 
    0x1aba: JUMPI v1ab7(0x1ac3), v1ab6

    Begin block 0x1abb
    prev=[0x1ab0], succ=[0x2535d]
    =================================
    0x1abb: v1abb(0x0) = CONST 
    0x1abf: v1abf(0x2535d) = CONST 
    0x1ac2: JUMP v1abf(0x2535d)

    Begin block 0x2535d
    prev=[0x1abb], succ=[]
    =================================
    0x25363: RETURNPRIVATE v1ab0arg2, v1abb(0x0)

    Begin block 0x1ac3
    prev=[0x1ab0], succ=[0x1ad2, 0x1ad3]
    =================================
    0x1ac7: v1ac7 = MUL v1ab0arg0, v1ab0arg1
    0x1acc: v1acc = ISZERO v1ab0arg1
    0x1acd: v1acd = ISZERO v1acc
    0x1ace: v1ace(0x1ad3) = CONST 
    0x1ad1: JUMPI v1ace(0x1ad3), v1acd

    Begin block 0x1ad2
    prev=[0x1ac3], succ=[]
    =================================
    0x1ad2: THROW 

    Begin block 0x1ad3
    prev=[0x1ac3], succ=[0x1ada, 0x25383]
    =================================
    0x1ad4: v1ad4 = DIV v1ac7, v1ab0arg1
    0x1ad5: v1ad5 = EQ v1ad4, v1ab0arg0
    0x1ad6: v1ad6(0x25383) = CONST 
    0x1ad9: JUMPI v1ad6(0x25383), v1ad5

    Begin block 0x1ada
    prev=[0x1ad3], succ=[]
    =================================
    0x1ada: THROW 

    Begin block 0x25383
    prev=[0x1ad3], succ=[0x30624]
    =================================
    0x3054f: v3054f(0x30624) = CONST 
    0x3056f: JUMP v3054f(0x30624)

    Begin block 0x30624
    prev=[0x25383], succ=[]
    =================================
    0x3062a: RETURNPRIVATE v1ab0arg2, v1ac7

}

function fallback()() public {
    Begin block 0x1f8
    prev=[], succ=[]
    =================================
    0x1f9: v1f9(0x0) = CONST 
    0x1fc: REVERT v1f9(0x0), v1f9(0x0)

}

function setPeriod(uint256)() public {
    Begin block 0x1fd
    prev=[], succ=[0x205, 0x209]
    =================================
    0x1fe: v1fe = CALLVALUE 
    0x200: v200 = ISZERO v1fe
    0x201: v201(0x209) = CONST 
    0x204: JUMPI v201(0x209), v200

    Begin block 0x205
    prev=[0x1fd], succ=[]
    =================================
    0x205: v205(0x0) = CONST 
    0x208: REVERT v205(0x0), v205(0x0)

    Begin block 0x209
    prev=[0x1fd], succ=[0x698]
    =================================
    0x20b: v20b(0x198ac) = CONST 
    0x20e: v20e(0x4) = CONST 
    0x210: v210 = CALLDATALOAD v20e(0x4)
    0x211: v211(0x698) = CONST 
    0x214: JUMP v211(0x698)

    Begin block 0x698
    prev=[0x209], succ=[0x6ab, 0x6ac]
    =================================
    0x699: v699(0x0) = CONST 
    0x69b: v69b = SLOAD v699(0x0)
    0x69c: v69c(0x1) = CONST 
    0x69e: v69e(0xa0) = CONST 
    0x6a0: v6a0(0x2) = CONST 
    0x6a2: v6a2(0x10000000000000000000000000000000000000000) = EXP v6a0(0x2), v69e(0xa0)
    0x6a3: v6a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a2(0x10000000000000000000000000000000000000000), v69c(0x1)
    0x6a4: v6a4 = AND v6a3(0xffffffffffffffffffffffffffffffffffffffff), v69b
    0x6a5: v6a5 = CALLER 
    0x6a6: v6a6 = EQ v6a5, v6a4
    0x6a7: v6a7(0x6ac) = CONST 
    0x6aa: JUMPI v6a7(0x6ac), v6a6

    Begin block 0x6ab
    prev=[0x698], succ=[]
    =================================
    0x6ab: THROW 

    Begin block 0x6ac
    prev=[0x698], succ=[0x198ac]
    =================================
    0x6ad: v6ad(0xb) = CONST 
    0x6b1: SSTORE v6ad(0xb), v210
    0x6b2: v6b2(0x40) = CONST 
    0x6b5: v6b5 = MLOAD v6b2(0x40)
    0x6b8: MSTORE v6b5, v210
    0x6ba: v6ba = MLOAD v6b2(0x40)
    0x6bb: v6bb(0xe92c9d8e3252d3e4cd9d77ffca1d70a1eef8e8b477120ba7f6034ea494624a93) = CONST 
    0x6df: v6df = SUB v6b5, v6ba
    0x6e0: v6e0(0x20) = CONST 
    0x6e2: v6e2 = ADD v6e0(0x20), v6df
    0x6e4: LOG1 v6ba, v6e2, v6bb(0xe92c9d8e3252d3e4cd9d77ffca1d70a1eef8e8b477120ba7f6034ea494624a93)
    0x6e6: JUMP v20b(0x198ac)

    Begin block 0x198ac
    prev=[0x6ac], succ=[]
    =================================
    0x198ad: STOP 

}

function setMax(uint256)() public {
    Begin block 0x217
    prev=[], succ=[0x21f, 0x223]
    =================================
    0x218: v218 = CALLVALUE 
    0x21a: v21a = ISZERO v218
    0x21b: v21b(0x223) = CONST 
    0x21e: JUMPI v21b(0x223), v21a

    Begin block 0x21f
    prev=[0x217], succ=[]
    =================================
    0x21f: v21f(0x0) = CONST 
    0x222: REVERT v21f(0x0), v21f(0x0)

    Begin block 0x223
    prev=[0x217], succ=[0x6e7]
    =================================
    0x225: v225(0x198cd) = CONST 
    0x228: v228(0x4) = CONST 
    0x22a: v22a = CALLDATALOAD v228(0x4)
    0x22b: v22b(0x6e7) = CONST 
    0x22e: JUMP v22b(0x6e7)

    Begin block 0x6e7
    prev=[0x223], succ=[0x6fa, 0x6fb]
    =================================
    0x6e8: v6e8(0x0) = CONST 
    0x6ea: v6ea = SLOAD v6e8(0x0)
    0x6eb: v6eb(0x1) = CONST 
    0x6ed: v6ed(0xa0) = CONST 
    0x6ef: v6ef(0x2) = CONST 
    0x6f1: v6f1(0x10000000000000000000000000000000000000000) = EXP v6ef(0x2), v6ed(0xa0)
    0x6f2: v6f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6f1(0x10000000000000000000000000000000000000000), v6eb(0x1)
    0x6f3: v6f3 = AND v6f2(0xffffffffffffffffffffffffffffffffffffffff), v6ea
    0x6f4: v6f4 = CALLER 
    0x6f5: v6f5 = EQ v6f4, v6f3
    0x6f6: v6f6(0x6fb) = CONST 
    0x6f9: JUMPI v6f6(0x6fb), v6f5

    Begin block 0x6fa
    prev=[0x6e7], succ=[]
    =================================
    0x6fa: THROW 

    Begin block 0x6fb
    prev=[0x6e7], succ=[0x198cd]
    =================================
    0x6fc: v6fc(0x9) = CONST 
    0x700: SSTORE v6fc(0x9), v22a
    0x701: v701(0x40) = CONST 
    0x704: v704 = MLOAD v701(0x40)
    0x707: MSTORE v704, v22a
    0x709: v709 = MLOAD v701(0x40)
    0x70a: v70a(0x121dbc318539bdd1bf0ac7f18df9d6d0e63cb66a3b62e4988198327302013287) = CONST 
    0x72e: v72e = SUB v704, v709
    0x72f: v72f(0x20) = CONST 
    0x731: v731 = ADD v72f(0x20), v72e
    0x733: LOG1 v709, v731, v70a(0x121dbc318539bdd1bf0ac7f18df9d6d0e63cb66a3b62e4988198327302013287)
    0x735: JUMP v225(0x198cd)

    Begin block 0x198cd
    prev=[0x6fb], succ=[]
    =================================
    0x198ce: STOP 

}

function RefGroup(int256)() public {
    Begin block 0x22f
    prev=[], succ=[0x237, 0x23b]
    =================================
    0x230: v230 = CALLVALUE 
    0x232: v232 = ISZERO v230
    0x233: v233(0x23b) = CONST 
    0x236: JUMPI v233(0x23b), v232

    Begin block 0x237
    prev=[0x22f], succ=[]
    =================================
    0x237: v237(0x0) = CONST 
    0x23a: REVERT v237(0x0), v237(0x0)

    Begin block 0x23b
    prev=[0x22f], succ=[0x736]
    =================================
    0x23d: v23d(0x198ee) = CONST 
    0x240: v240(0x4) = CONST 
    0x242: v242 = CALLDATALOAD v240(0x4)
    0x243: v243(0x736) = CONST 
    0x246: JUMP v243(0x736)

    Begin block 0x736
    prev=[0x23b], succ=[0x198ee]
    =================================
    0x737: v737(0xd) = CONST 
    0x739: v739(0x20) = CONST 
    0x73b: MSTORE v739(0x20), v737(0xd)
    0x73c: v73c(0x0) = CONST 
    0x740: MSTORE v73c(0x0), v242
    0x741: v741(0x40) = CONST 
    0x744: v744 = SHA3 v73c(0x0), v741(0x40)
    0x745: v745 = SLOAD v744
    0x746: v746(0x1) = CONST 
    0x748: v748(0xa0) = CONST 
    0x74a: v74a(0x2) = CONST 
    0x74c: v74c(0x10000000000000000000000000000000000000000) = EXP v74a(0x2), v748(0xa0)
    0x74d: v74d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v74c(0x10000000000000000000000000000000000000000), v746(0x1)
    0x74e: v74e = AND v74d(0xffffffffffffffffffffffffffffffffffffffff), v745
    0x750: JUMP v23d(0x198ee)

    Begin block 0x198ee
    prev=[0x736], succ=[]
    =================================
    0x198ef: v198ef(0x40) = CONST 
    0x198f2: v198f2 = MLOAD v198ef(0x40)
    0x198f3: v198f3(0x1) = CONST 
    0x198f5: v198f5(0xa0) = CONST 
    0x198f7: v198f7(0x2) = CONST 
    0x198f9: v198f9(0x10000000000000000000000000000000000000000) = EXP v198f7(0x2), v198f5(0xa0)
    0x198fa: v198fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v198f9(0x10000000000000000000000000000000000000000), v198f3(0x1)
    0x198fd: v198fd = AND v74e, v198fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x198ff: MSTORE v198f2, v198fd
    0x19900: v19900 = MLOAD v198ef(0x40)
    0x19904: v19904 = SUB v198f2, v19900
    0x19905: v19905(0x20) = CONST 
    0x19907: v19907 = ADD v19905(0x20), v19904
    0x19909: RETURN v19900, v19907

}

function withdrawRefBoth()() public {
    Begin block 0x263
    prev=[], succ=[0x26b, 0x26f]
    =================================
    0x264: v264 = CALLVALUE 
    0x266: v266 = ISZERO v264
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x263], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x263], succ=[0x19929]
    =================================
    0x271: v271(0x19929) = CONST 
    0x274: v274(0x751) = CONST 
    0x277: v277_0 = CALLPRIVATE v274(0x751), v271(0x19929)

    Begin block 0x19929
    prev=[0x26f], succ=[]
    =================================
    0x1992a: v1992a(0x40) = CONST 
    0x1992d: v1992d = MLOAD v1992a(0x40)
    0x1992f: v1992f = ISZERO v277_0
    0x19930: v19930 = ISZERO v1992f
    0x19932: MSTORE v1992d, v19930
    0x19933: v19933 = MLOAD v1992a(0x40)
    0x19937: v19937 = SUB v1992d, v19933
    0x19938: v19938(0x20) = CONST 
    0x1993a: v1993a = ADD v19938(0x20), v19937
    0x1993c: RETURN v19933, v1993a

}

function withdrawRefGroup()() public {
    Begin block 0x28c
    prev=[], succ=[0x294, 0x298]
    =================================
    0x28d: v28d = CALLVALUE 
    0x28f: v28f = ISZERO v28d
    0x290: v290(0x298) = CONST 
    0x293: JUMPI v290(0x298), v28f

    Begin block 0x294
    prev=[0x28c], succ=[]
    =================================
    0x294: v294(0x0) = CONST 
    0x297: REVERT v294(0x0), v294(0x0)

    Begin block 0x298
    prev=[0x28c], succ=[0x1995c]
    =================================
    0x29a: v29a(0x1995c) = CONST 
    0x29d: v29d(0x83e) = CONST 
    0x2a0: v2a0_0 = CALLPRIVATE v29d(0x83e), v29a(0x1995c)

    Begin block 0x1995c
    prev=[0x298], succ=[]
    =================================
    0x1995d: v1995d(0x40) = CONST 
    0x19960: v19960 = MLOAD v1995d(0x40)
    0x19962: v19962 = ISZERO v2a0_0
    0x19963: v19963 = ISZERO v19962
    0x19965: MSTORE v19960, v19963
    0x19966: v19966 = MLOAD v1995d(0x40)
    0x1996a: v1996a = SUB v19960, v19966
    0x1996b: v1996b(0x20) = CONST 
    0x1996d: v1996d = ADD v1996b(0x20), v1996a
    0x1996f: RETURN v19966, v1996d

}

function AlreadyReward(uint256)() public {
    Begin block 0x2a1
    prev=[], succ=[0x2a9, 0x2ad]
    =================================
    0x2a2: v2a2 = CALLVALUE 
    0x2a4: v2a4 = ISZERO v2a2
    0x2a5: v2a5(0x2ad) = CONST 
    0x2a8: JUMPI v2a5(0x2ad), v2a4

    Begin block 0x2a9
    prev=[0x2a1], succ=[]
    =================================
    0x2a9: v2a9(0x0) = CONST 
    0x2ac: REVERT v2a9(0x0), v2a9(0x0)

    Begin block 0x2ad
    prev=[0x2a1], succ=[0x89d]
    =================================
    0x2af: v2af(0x1998f) = CONST 
    0x2b2: v2b2(0x4) = CONST 
    0x2b4: v2b4 = CALLDATALOAD v2b2(0x4)
    0x2b5: v2b5(0x89d) = CONST 
    0x2b8: JUMP v2b5(0x89d)

    Begin block 0x89d
    prev=[0x2ad], succ=[0x1998f]
    =================================
    0x89e: v89e(0x12) = CONST 
    0x8a0: v8a0(0x20) = CONST 
    0x8a2: MSTORE v8a0(0x20), v89e(0x12)
    0x8a3: v8a3(0x0) = CONST 
    0x8a7: MSTORE v8a3(0x0), v2b4
    0x8a8: v8a8(0x40) = CONST 
    0x8ab: v8ab = SHA3 v8a3(0x0), v8a8(0x40)
    0x8ac: v8ac = SLOAD v8ab
    0x8ad: v8ad(0xff) = CONST 
    0x8af: v8af = AND v8ad(0xff), v8ac
    0x8b1: JUMP v2af(0x1998f)

    Begin block 0x1998f
    prev=[0x89d], succ=[]
    =================================
    0x19990: v19990(0x40) = CONST 
    0x19993: v19993 = MLOAD v19990(0x40)
    0x19995: v19995 = ISZERO v8af
    0x19996: v19996 = ISZERO v19995
    0x19998: MSTORE v19993, v19996
    0x19999: v19999 = MLOAD v19990(0x40)
    0x1999d: v1999d = SUB v19993, v19999
    0x1999e: v1999e(0x20) = CONST 
    0x199a0: v199a0 = ADD v1999e(0x20), v1999d
    0x199a2: RETURN v19999, v199a0

}

function setRefGroupFee(uint256)() public {
    Begin block 0x2b9
    prev=[], succ=[0x2c1, 0x2c5]
    =================================
    0x2ba: v2ba = CALLVALUE 
    0x2bc: v2bc = ISZERO v2ba
    0x2bd: v2bd(0x2c5) = CONST 
    0x2c0: JUMPI v2bd(0x2c5), v2bc

    Begin block 0x2c1
    prev=[0x2b9], succ=[]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: REVERT v2c1(0x0), v2c1(0x0)

    Begin block 0x2c5
    prev=[0x2b9], succ=[0x8b2]
    =================================
    0x2c7: v2c7(0x199c2) = CONST 
    0x2ca: v2ca(0x4) = CONST 
    0x2cc: v2cc = CALLDATALOAD v2ca(0x4)
    0x2cd: v2cd(0x8b2) = CONST 
    0x2d0: JUMP v2cd(0x8b2)

    Begin block 0x8b2
    prev=[0x2c5], succ=[0x8c5, 0x8c6]
    =================================
    0x8b3: v8b3(0x0) = CONST 
    0x8b5: v8b5 = SLOAD v8b3(0x0)
    0x8b6: v8b6(0x1) = CONST 
    0x8b8: v8b8(0xa0) = CONST 
    0x8ba: v8ba(0x2) = CONST 
    0x8bc: v8bc(0x10000000000000000000000000000000000000000) = EXP v8ba(0x2), v8b8(0xa0)
    0x8bd: v8bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bc(0x10000000000000000000000000000000000000000), v8b6(0x1)
    0x8be: v8be = AND v8bd(0xffffffffffffffffffffffffffffffffffffffff), v8b5
    0x8bf: v8bf = CALLER 
    0x8c0: v8c0 = EQ v8bf, v8be
    0x8c1: v8c1(0x8c6) = CONST 
    0x8c4: JUMPI v8c1(0x8c6), v8c0

    Begin block 0x8c5
    prev=[0x8b2], succ=[]
    =================================
    0x8c5: THROW 

    Begin block 0x8c6
    prev=[0x8b2], succ=[0x199c2]
    =================================
    0x8c7: v8c7(0x5) = CONST 
    0x8cb: SSTORE v8c7(0x5), v2cc
    0x8cc: v8cc(0x40) = CONST 
    0x8cf: v8cf = MLOAD v8cc(0x40)
    0x8d2: MSTORE v8cf, v2cc
    0x8d4: v8d4 = MLOAD v8cc(0x40)
    0x8d5: v8d5(0x8e9039d753ba2f5311b055bf708f6d49941e0681fb76a62440d3012d4da71507) = CONST 
    0x8f9: v8f9 = SUB v8cf, v8d4
    0x8fa: v8fa(0x20) = CONST 
    0x8fc: v8fc = ADD v8fa(0x20), v8f9
    0x8fe: LOG1 v8d4, v8fc, v8d5(0x8e9039d753ba2f5311b055bf708f6d49941e0681fb76a62440d3012d4da71507)
    0x900: JUMP v2c7(0x199c2)

    Begin block 0x199c2
    prev=[0x8c6], succ=[]
    =================================
    0x199c3: STOP 

}

function setRefGroup(int256,address)() public {
    Begin block 0x2d1
    prev=[], succ=[0x2d9, 0x2dd]
    =================================
    0x2d2: v2d2 = CALLVALUE 
    0x2d4: v2d4 = ISZERO v2d2
    0x2d5: v2d5(0x2dd) = CONST 
    0x2d8: JUMPI v2d5(0x2dd), v2d4

    Begin block 0x2d9
    prev=[0x2d1], succ=[]
    =================================
    0x2d9: v2d9(0x0) = CONST 
    0x2dc: REVERT v2d9(0x0), v2d9(0x0)

    Begin block 0x2dd
    prev=[0x2d1], succ=[0x901]
    =================================
    0x2df: v2df(0x199e3) = CONST 
    0x2e2: v2e2(0x4) = CONST 
    0x2e4: v2e4 = CALLDATALOAD v2e2(0x4)
    0x2e5: v2e5(0x1) = CONST 
    0x2e7: v2e7(0xa0) = CONST 
    0x2e9: v2e9(0x2) = CONST 
    0x2eb: v2eb(0x10000000000000000000000000000000000000000) = EXP v2e9(0x2), v2e7(0xa0)
    0x2ec: v2ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2eb(0x10000000000000000000000000000000000000000), v2e5(0x1)
    0x2ed: v2ed(0x24) = CONST 
    0x2ef: v2ef = CALLDATALOAD v2ed(0x24)
    0x2f0: v2f0 = AND v2ef, v2ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f1: v2f1(0x901) = CONST 
    0x2f4: JUMP v2f1(0x901)

    Begin block 0x901
    prev=[0x2dd], succ=[0x91b, 0x91c]
    =================================
    0x902: v902 = CALLER 
    0x903: v903(0x0) = CONST 
    0x907: MSTORE v903(0x0), v902
    0x908: v908(0x3) = CONST 
    0x90a: v90a(0x20) = CONST 
    0x90c: MSTORE v90a(0x20), v908(0x3)
    0x90d: v90d(0x40) = CONST 
    0x910: v910 = SHA3 v903(0x0), v90d(0x40)
    0x911: v911 = SLOAD v910
    0x912: v912(0xff) = CONST 
    0x914: v914 = AND v912(0xff), v911
    0x915: v915 = ISZERO v914
    0x916: v916 = ISZERO v915
    0x917: v917(0x91c) = CONST 
    0x91a: JUMPI v917(0x91c), v916

    Begin block 0x91b
    prev=[0x901], succ=[]
    =================================
    0x91b: THROW 

    Begin block 0x91c
    prev=[0x901], succ=[0x199e3]
    =================================
    0x91d: v91d(0x0) = CONST 
    0x921: MSTORE v91d(0x0), v2e4
    0x922: v922(0xd) = CONST 
    0x924: v924(0x20) = CONST 
    0x928: MSTORE v924(0x20), v922(0xd)
    0x929: v929(0x40) = CONST 
    0x92e: v92e = SHA3 v91d(0x0), v929(0x40)
    0x930: v930 = SLOAD v92e
    0x931: v931(0x1) = CONST 
    0x933: v933(0xa0) = CONST 
    0x935: v935(0x2) = CONST 
    0x937: v937(0x10000000000000000000000000000000000000000) = EXP v935(0x2), v933(0xa0)
    0x938: v938(0xffffffffffffffffffffffffffffffffffffffff) = SUB v937(0x10000000000000000000000000000000000000000), v931(0x1)
    0x939: v939(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v938(0xffffffffffffffffffffffffffffffffffffffff)
    0x93a: v93a = AND v939(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v930
    0x93b: v93b(0x1) = CONST 
    0x93d: v93d(0xa0) = CONST 
    0x93f: v93f(0x2) = CONST 
    0x941: v941(0x10000000000000000000000000000000000000000) = EXP v93f(0x2), v93d(0xa0)
    0x942: v942(0xffffffffffffffffffffffffffffffffffffffff) = SUB v941(0x10000000000000000000000000000000000000000), v93b(0x1)
    0x944: v944 = AND v2f0, v942(0xffffffffffffffffffffffffffffffffffffffff)
    0x947: v947 = OR v944, v93a
    0x94a: SSTORE v92e, v947
    0x94c: v94c = MLOAD v929(0x40)
    0x94f: MSTORE v94c, v2e4
    0x952: v952 = ADD v94c, v924(0x20)
    0x953: MSTORE v952, v944
    0x955: v955 = MLOAD v929(0x40)
    0x956: v956(0x2eeb1402719c87048b9fd0ad0e3645e9b91070f3547fd54fb330fa84c7633536) = CONST 
    0x97b: v97b = SUB v94c, v955
    0x97e: v97e = ADD v929(0x40), v97b
    0x980: LOG1 v955, v97e, v956(0x2eeb1402719c87048b9fd0ad0e3645e9b91070f3547fd54fb330fa84c7633536)
    0x983: JUMP v2df(0x199e3)

    Begin block 0x199e3
    prev=[0x91c], succ=[]
    =================================
    0x199e4: STOP 

}

function DeleteDuel(uint256)() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f5], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f5], succ=[0x984]
    =================================
    0x303: v303(0x19a04) = CONST 
    0x306: v306(0x4) = CONST 
    0x308: v308 = CALLDATALOAD v306(0x4)
    0x309: v309(0x984) = CONST 
    0x30c: JUMP v309(0x984)

    Begin block 0x984
    prev=[0x301], succ=[0x997, 0x998]
    =================================
    0x985: v985(0x0) = CONST 
    0x988: v988(0x0) = CONST 
    0x98a: v98a(0xc) = CONST 
    0x98e: v98e = SLOAD v98a(0xc)
    0x990: v990 = LT v308, v98e
    0x991: v991 = ISZERO v990
    0x992: v992 = ISZERO v991
    0x993: v993(0x998) = CONST 
    0x996: JUMPI v993(0x998), v992

    Begin block 0x997
    prev=[0x984], succ=[]
    =================================
    0x997: THROW 

    Begin block 0x998
    prev=[0x984], succ=[0x9bd, 0x9c1]
    =================================
    0x999: v999(0x0) = CONST 
    0x99d: MSTORE v999(0x0), v98a(0xc)
    0x99e: v99e(0x20) = CONST 
    0x9a2: v9a2 = SHA3 v999(0x0), v99e(0x20)
    0x9a3: v9a3(0x6) = CONST 
    0x9a7: v9a7 = MUL v308, v9a3(0x6)
    0x9a8: v9a8 = ADD v9a7, v9a2
    0x9aa: v9aa = SLOAD v9a8
    0x9ae: v9ae(0x1) = CONST 
    0x9b0: v9b0(0xa0) = CONST 
    0x9b2: v9b2(0x2) = CONST 
    0x9b4: v9b4(0x10000000000000000000000000000000000000000) = EXP v9b2(0x2), v9b0(0xa0)
    0x9b5: v9b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9b4(0x10000000000000000000000000000000000000000), v9ae(0x1)
    0x9b6: v9b6 = AND v9b5(0xffffffffffffffffffffffffffffffffffffffff), v9aa
    0x9b7: v9b7 = CALLER 
    0x9b8: v9b8 = EQ v9b7, v9b6
    0x9b9: v9b9(0x9c1) = CONST 
    0x9bc: JUMPI v9b9(0x9c1), v9b8

    Begin block 0x9bd
    prev=[0x998], succ=[]
    =================================
    0x9bd: v9bd(0x0) = CONST 
    0x9c0: REVERT v9bd(0x0), v9bd(0x0)

    Begin block 0x9c1
    prev=[0x998], succ=[0x9d5, 0x9d6]
    =================================
    0x9c2: v9c2(0x0) = CONST 
    0x9c4: v9c4(0x5) = CONST 
    0x9c7: v9c7 = ADD v9a8, v9c4(0x5)
    0x9c8: v9c8 = SLOAD v9c7
    0x9c9: v9c9(0xff) = CONST 
    0x9cb: v9cb = AND v9c9(0xff), v9c8
    0x9cc: v9cc(0x3) = CONST 
    0x9cf: v9cf = GT v9cb, v9cc(0x3)
    0x9d0: v9d0 = ISZERO v9cf
    0x9d1: v9d1(0x9d6) = CONST 
    0x9d4: JUMPI v9d1(0x9d6), v9d0

    Begin block 0x9d5
    prev=[0x9c1], succ=[]
    =================================
    0x9d5: THROW 

    Begin block 0x9d6
    prev=[0x9c1], succ=[0x9dc, 0x9e0]
    =================================
    0x9d7: v9d7 = EQ v9cb, v9c2(0x0)
    0x9d8: v9d8(0x9e0) = CONST 
    0x9db: JUMPI v9d8(0x9e0), v9d7

    Begin block 0x9dc
    prev=[0x9d6], succ=[]
    =================================
    0x9dc: v9dc(0x0) = CONST 
    0x9df: REVERT v9dc(0x0), v9dc(0x0)

    Begin block 0x9e0
    prev=[0x9d6], succ=[0xa01]
    =================================
    0x9e1: v9e1(0x5) = CONST 
    0x9e4: v9e4 = ADD v9a8, v9e1(0x5)
    0x9e6: v9e6 = SLOAD v9e4
    0x9e7: v9e7(0xff) = CONST 
    0x9e9: v9e9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v9e7(0xff)
    0x9ea: v9ea = AND v9e9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v9e6
    0x9eb: v9eb(0x1) = CONST 
    0x9ed: v9ed = OR v9eb(0x1), v9ea
    0x9ef: SSTORE v9e4, v9ed
    0x9f0: v9f0(0x2) = CONST 
    0x9f3: v9f3 = ADD v9a8, v9f0(0x2)
    0x9f4: v9f4 = SLOAD v9f3
    0x9f5: v9f5(0x4) = CONST 
    0x9f7: v9f7 = SLOAD v9f5(0x4)
    0x9f8: v9f8(0xa01) = CONST 
    0x9fd: v9fd(0x1a65) = CONST 
    0xa00: va00_0 = CALLPRIVATE v9fd(0x1a65), v9f7, v9f4, v9f8(0xa01)

    Begin block 0xa01
    prev=[0x9e0], succ=[0xa12, 0xa29]
    =================================
    0xa04: va04(0x1) = CONST 
    0xa08: va08(0xa) = CONST 
    0xa0a: va0a = SLOAD va08(0xa)
    0xa0b: va0b = TIMESTAMP 
    0xa0c: va0c = GT va0b, va0a
    0xa0d: va0d = ISZERO va0c
    0xa0e: va0e(0xa29) = CONST 
    0xa11: JUMPI va0e(0xa29), va0d

    Begin block 0xa12
    prev=[0xa01], succ=[0xa21, 0xa22]
    =================================
    0xa12: va12(0xb) = CONST 
    0xa14: va14 = SLOAD va12(0xb)
    0xa15: va15(0xa) = CONST 
    0xa17: va17 = SLOAD va15(0xa)
    0xa18: va18 = TIMESTAMP 
    0xa19: va19 = SUB va18, va17
    0xa1b: va1b = ISZERO va14
    0xa1c: va1c = ISZERO va1b
    0xa1d: va1d(0xa22) = CONST 
    0xa20: JUMPI va1d(0xa22), va1c

    Begin block 0xa21
    prev=[0xa12], succ=[]
    =================================
    0xa21: THROW 

    Begin block 0xa22
    prev=[0xa12], succ=[0xa29]
    =================================
    0xa23: va23 = DIV va19, va14
    0xa24: va24(0x1) = CONST 
    0xa26: va26 = ADD va24(0x1), va23
    0x4026: v4026(0xa29) = CONST 
    0x4046: JUMP v4026(0xa29)

    Begin block 0xa29
    prev=[0xa01, 0xa22], succ=[0xa42]
    =================================
    0xa29_0x0: va29_0 = PHI va04(0x1), va26
    0xa2a: va2a(0x0) = CONST 
    0xa2e: MSTORE va2a(0x0), va29_0
    0xa2f: va2f(0xf) = CONST 
    0xa31: va31(0x20) = CONST 
    0xa33: MSTORE va31(0x20), va2f(0xf)
    0xa34: va34(0x40) = CONST 
    0xa37: va37 = SHA3 va2a(0x0), va34(0x40)
    0xa38: va38 = SLOAD va37
    0xa39: va39(0xa42) = CONST 
    0xa3e: va3e(0x1a4b) = CONST 
    0xa41: va41_0 = CALLPRIVATE va3e(0x1a4b), va00_0, va38, va39(0xa42)

    Begin block 0xa42
    prev=[0xa29], succ=[0xa72]
    =================================
    0xa42_0x1: va42_1 = PHI va04(0x1), va26
    0xa43: va43(0x0) = CONST 
    0xa47: MSTORE va43(0x0), va42_1
    0xa48: va48(0xf) = CONST 
    0xa4a: va4a(0x20) = CONST 
    0xa4c: MSTORE va4a(0x20), va48(0xf)
    0xa4d: va4d(0x40) = CONST 
    0xa50: va50 = SHA3 va43(0x0), va4d(0x40)
    0xa51: SSTORE va50, va41_0
    0xa53: va53 = SLOAD v9a8
    0xa54: va54(0x2) = CONST 
    0xa57: va57 = ADD v9a8, va54(0x2)
    0xa58: va58 = SLOAD va57
    0xa59: va59(0x1) = CONST 
    0xa5b: va5b(0xa0) = CONST 
    0xa5d: va5d(0x2) = CONST 
    0xa5f: va5f(0x10000000000000000000000000000000000000000) = EXP va5d(0x2), va5b(0xa0)
    0xa60: va60(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5f(0x10000000000000000000000000000000000000000), va59(0x1)
    0xa63: va63 = AND va53, va60(0xffffffffffffffffffffffffffffffffffffffff)
    0xa65: va65(0x8fc) = CONST 
    0xa69: va69(0xa72) = CONST 
    0xa6e: va6e(0x1a9c) = CONST 
    0xa71: va71_0 = CALLPRIVATE va6e(0x1a9c), va00_0, va58, va69(0xa72)

    Begin block 0xa72
    prev=[0xa42], succ=[0xa91, 0xa9a]
    =================================
    0xa73: va73(0x40) = CONST 
    0xa75: va75 = MLOAD va73(0x40)
    0xa77: va77 = ISZERO va71_0
    0xa7a: va7a = MUL va65(0x8fc), va77
    0xa7c: va7c(0x0) = CONST 
    0xa84: va84 = CALL va7a, va63, va71_0, va75, va7c(0x0), va75, va7c(0x0)
    0xa8a: va8a = ISZERO va84
    0xa8c: va8c = ISZERO va8a
    0xa8d: va8d(0xa9a) = CONST 
    0xa90: JUMPI va8d(0xa9a), va8c

    Begin block 0xa91
    prev=[0xa72], succ=[]
    =================================
    0xa91: va91 = RETURNDATASIZE 
    0xa92: va92(0x0) = CONST 
    0xa95: RETURNDATACOPY va92(0x0), va92(0x0), va91
    0xa96: va96 = RETURNDATASIZE 
    0xa97: va97(0x0) = CONST 
    0xa99: REVERT va97(0x0), va96

    Begin block 0xa9a
    prev=[0xa72], succ=[0x19a04]
    =================================
    0xa9c: va9c(0x40) = CONST 
    0xa9f: va9f = MLOAD va9c(0x40)
    0xaa2: MSTORE va9f, v308
    0xaa4: vaa4 = MLOAD va9c(0x40)
    0xaa5: vaa5(0x4b42dabac0acdba3ba531c35c031022c30bfb50bfd6512edb058bb1ecd93943a) = CONST 
    0xac9: vac9 = SUB va9f, vaa4
    0xaca: vaca(0x20) = CONST 
    0xacc: vacc = ADD vaca(0x20), vac9
    0xace: LOG1 vaa4, vacc, vaa5(0x4b42dabac0acdba3ba531c35c031022c30bfb50bfd6512edb058bb1ecd93943a)
    0xad3: JUMP v303(0x19a04)

    Begin block 0x19a04
    prev=[0xa9a], succ=[]
    =================================
    0x19a05: STOP 

}

function withdraw()() public {
    Begin block 0x30d
    prev=[], succ=[0x315, 0x319]
    =================================
    0x30e: v30e = CALLVALUE 
    0x310: v310 = ISZERO v30e
    0x311: v311(0x319) = CONST 
    0x314: JUMPI v311(0x319), v310

    Begin block 0x315
    prev=[0x30d], succ=[]
    =================================
    0x315: v315(0x0) = CONST 
    0x318: REVERT v315(0x0), v315(0x0)

    Begin block 0x319
    prev=[0x30d], succ=[0x19a25]
    =================================
    0x31b: v31b(0x19a25) = CONST 
    0x31e: v31e(0xad4) = CONST 
    0x321: v321_0 = CALLPRIVATE v31e(0xad4), v31b(0x19a25)

    Begin block 0x19a25
    prev=[0x319], succ=[]
    =================================
    0x19a26: v19a26(0x40) = CONST 
    0x19a29: v19a29 = MLOAD v19a26(0x40)
    0x19a2b: v19a2b = ISZERO v321_0
    0x19a2c: v19a2c = ISZERO v19a2b
    0x19a2e: MSTORE v19a29, v19a2c
    0x19a2f: v19a2f = MLOAD v19a26(0x40)
    0x19a33: v19a33 = SUB v19a29, v19a2f
    0x19a34: v19a34(0x20) = CONST 
    0x19a36: v19a36 = ADD v19a34(0x20), v19a33
    0x19a38: RETURN v19a2f, v19a36

}

function refLevel1Fee()() public {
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
    prev=[0x322], succ=[0xbc8]
    =================================
    0x330: v330(0x19a58) = CONST 
    0x333: v333(0xbc8) = CONST 
    0x336: JUMP v333(0xbc8)

    Begin block 0xbc8
    prev=[0x32e], succ=[0x19a58]
    =================================
    0xbc9: vbc9(0x6) = CONST 
    0xbcb: vbcb = SLOAD vbc9(0x6)
    0xbcd: JUMP v330(0x19a58)

    Begin block 0x19a58
    prev=[0xbc8], succ=[]
    =================================
    0x19a59: v19a59(0x40) = CONST 
    0x19a5c: v19a5c = MLOAD v19a59(0x40)
    0x19a5f: MSTORE v19a5c, vbcb
    0x19a60: v19a60 = MLOAD v19a59(0x40)
    0x19a64: v19a64 = SUB v19a5c, v19a60
    0x19a65: v19a65(0x20) = CONST 
    0x19a67: v19a67 = ADD v19a65(0x20), v19a64
    0x19a69: RETURN v19a60, v19a67

}

function setMin(uint256)() public {
    Begin block 0x349
    prev=[], succ=[0x351, 0x355]
    =================================
    0x34a: v34a = CALLVALUE 
    0x34c: v34c = ISZERO v34a
    0x34d: v34d(0x355) = CONST 
    0x350: JUMPI v34d(0x355), v34c

    Begin block 0x351
    prev=[0x349], succ=[]
    =================================
    0x351: v351(0x0) = CONST 
    0x354: REVERT v351(0x0), v351(0x0)

    Begin block 0x355
    prev=[0x349], succ=[0xbce]
    =================================
    0x357: v357(0x19a89) = CONST 
    0x35a: v35a(0x4) = CONST 
    0x35c: v35c = CALLDATALOAD v35a(0x4)
    0x35d: v35d(0xbce) = CONST 
    0x360: JUMP v35d(0xbce)

    Begin block 0xbce
    prev=[0x355], succ=[0xbe1, 0xbe2]
    =================================
    0xbcf: vbcf(0x0) = CONST 
    0xbd1: vbd1 = SLOAD vbcf(0x0)
    0xbd2: vbd2(0x1) = CONST 
    0xbd4: vbd4(0xa0) = CONST 
    0xbd6: vbd6(0x2) = CONST 
    0xbd8: vbd8(0x10000000000000000000000000000000000000000) = EXP vbd6(0x2), vbd4(0xa0)
    0xbd9: vbd9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd8(0x10000000000000000000000000000000000000000), vbd2(0x1)
    0xbda: vbda = AND vbd9(0xffffffffffffffffffffffffffffffffffffffff), vbd1
    0xbdb: vbdb = CALLER 
    0xbdc: vbdc = EQ vbdb, vbda
    0xbdd: vbdd(0xbe2) = CONST 
    0xbe0: JUMPI vbdd(0xbe2), vbdc

    Begin block 0xbe1
    prev=[0xbce], succ=[]
    =================================
    0xbe1: THROW 

    Begin block 0xbe2
    prev=[0xbce], succ=[0x19a89]
    =================================
    0xbe3: vbe3(0x8) = CONST 
    0xbe7: SSTORE vbe3(0x8), v35c
    0xbe8: vbe8(0x40) = CONST 
    0xbeb: vbeb = MLOAD vbe8(0x40)
    0xbee: MSTORE vbeb, v35c
    0xbf0: vbf0 = MLOAD vbe8(0x40)
    0xbf1: vbf1(0x3bd0f412c0eef70e0eb982b0f391fa30c51d4e18d44a14c95bcf48384243af9f) = CONST 
    0xc15: vc15 = SUB vbeb, vbf0
    0xc16: vc16(0x20) = CONST 
    0xc18: vc18 = ADD vc16(0x20), vc15
    0xc1a: LOG1 vbf0, vc18, vbf1(0x3bd0f412c0eef70e0eb982b0f391fa30c51d4e18d44a14c95bcf48384243af9f)
    0xc1c: JUMP v357(0x19a89)

    Begin block 0x19a89
    prev=[0xbe2], succ=[]
    =================================
    0x19a8a: STOP 

}

function rewardGroup(address)() public {
    Begin block 0x361
    prev=[], succ=[0x369, 0x36d]
    =================================
    0x362: v362 = CALLVALUE 
    0x364: v364 = ISZERO v362
    0x365: v365(0x36d) = CONST 
    0x368: JUMPI v365(0x36d), v364

    Begin block 0x369
    prev=[0x361], succ=[]
    =================================
    0x369: v369(0x0) = CONST 
    0x36c: REVERT v369(0x0), v369(0x0)

    Begin block 0x36d
    prev=[0x361], succ=[0xc1d]
    =================================
    0x36f: v36f(0x19aaa) = CONST 
    0x372: v372(0x1) = CONST 
    0x374: v374(0xa0) = CONST 
    0x376: v376(0x2) = CONST 
    0x378: v378(0x10000000000000000000000000000000000000000) = EXP v376(0x2), v374(0xa0)
    0x379: v379(0xffffffffffffffffffffffffffffffffffffffff) = SUB v378(0x10000000000000000000000000000000000000000), v372(0x1)
    0x37a: v37a(0x4) = CONST 
    0x37c: v37c = CALLDATALOAD v37a(0x4)
    0x37d: v37d = AND v37c, v379(0xffffffffffffffffffffffffffffffffffffffff)
    0x37e: v37e(0xc1d) = CONST 
    0x381: JUMP v37e(0xc1d)

    Begin block 0xc1d
    prev=[0x36d], succ=[0x19aaa]
    =================================
    0xc1e: vc1e(0x10) = CONST 
    0xc20: vc20(0x20) = CONST 
    0xc22: MSTORE vc20(0x20), vc1e(0x10)
    0xc23: vc23(0x0) = CONST 
    0xc27: MSTORE vc23(0x0), v37d
    0xc28: vc28(0x40) = CONST 
    0xc2b: vc2b = SHA3 vc23(0x0), vc28(0x40)
    0xc2c: vc2c = SLOAD vc2b
    0xc2e: JUMP v36f(0x19aaa)

    Begin block 0x19aaa
    prev=[0xc1d], succ=[]
    =================================
    0x19aab: v19aab(0x40) = CONST 
    0x19aae: v19aae = MLOAD v19aab(0x40)
    0x19ab1: MSTORE v19aae, vc2c
    0x19ab2: v19ab2 = MLOAD v19aab(0x40)
    0x19ab6: v19ab6 = SUB v19aae, v19ab2
    0x19ab7: v19ab7(0x20) = CONST 
    0x19ab9: v19ab9 = ADD v19ab7(0x20), v19ab6
    0x19abb: RETURN v19ab2, v19ab9

}

function rewardAddr(address)() public {
    Begin block 0x382
    prev=[], succ=[0x38a, 0x38e]
    =================================
    0x383: v383 = CALLVALUE 
    0x385: v385 = ISZERO v383
    0x386: v386(0x38e) = CONST 
    0x389: JUMPI v386(0x38e), v385

    Begin block 0x38a
    prev=[0x382], succ=[]
    =================================
    0x38a: v38a(0x0) = CONST 
    0x38d: REVERT v38a(0x0), v38a(0x0)

    Begin block 0x38e
    prev=[0x382], succ=[0xc2f]
    =================================
    0x390: v390(0x19adb) = CONST 
    0x393: v393(0x1) = CONST 
    0x395: v395(0xa0) = CONST 
    0x397: v397(0x2) = CONST 
    0x399: v399(0x10000000000000000000000000000000000000000) = EXP v397(0x2), v395(0xa0)
    0x39a: v39a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v399(0x10000000000000000000000000000000000000000), v393(0x1)
    0x39b: v39b(0x4) = CONST 
    0x39d: v39d = CALLDATALOAD v39b(0x4)
    0x39e: v39e = AND v39d, v39a(0xffffffffffffffffffffffffffffffffffffffff)
    0x39f: v39f(0xc2f) = CONST 
    0x3a2: JUMP v39f(0xc2f)

    Begin block 0xc2f
    prev=[0x38e], succ=[0x19adb]
    =================================
    0xc30: vc30(0x11) = CONST 
    0xc32: vc32(0x20) = CONST 
    0xc34: MSTORE vc32(0x20), vc30(0x11)
    0xc35: vc35(0x0) = CONST 
    0xc39: MSTORE vc35(0x0), v39e
    0xc3a: vc3a(0x40) = CONST 
    0xc3d: vc3d = SHA3 vc35(0x0), vc3a(0x40)
    0xc3e: vc3e = SLOAD vc3d
    0xc40: JUMP v390(0x19adb)

    Begin block 0x19adb
    prev=[0xc2f], succ=[]
    =================================
    0x19adc: v19adc(0x40) = CONST 
    0x19adf: v19adf = MLOAD v19adc(0x40)
    0x19ae2: MSTORE v19adf, vc3e
    0x19ae3: v19ae3 = MLOAD v19adc(0x40)
    0x19ae7: v19ae7 = SUB v19adf, v19ae3
    0x19ae8: v19ae8(0x20) = CONST 
    0x19aea: v19aea = ADD v19ae8(0x20), v19ae7
    0x19aec: RETURN v19ae3, v19aea

}

function setFee(uint256)() public {
    Begin block 0x3a3
    prev=[], succ=[0x3ab, 0x3af]
    =================================
    0x3a4: v3a4 = CALLVALUE 
    0x3a6: v3a6 = ISZERO v3a4
    0x3a7: v3a7(0x3af) = CONST 
    0x3aa: JUMPI v3a7(0x3af), v3a6

    Begin block 0x3ab
    prev=[0x3a3], succ=[]
    =================================
    0x3ab: v3ab(0x0) = CONST 
    0x3ae: REVERT v3ab(0x0), v3ab(0x0)

    Begin block 0x3af
    prev=[0x3a3], succ=[0xc41]
    =================================
    0x3b1: v3b1(0x19b0c) = CONST 
    0x3b4: v3b4(0x4) = CONST 
    0x3b6: v3b6 = CALLDATALOAD v3b4(0x4)
    0x3b7: v3b7(0xc41) = CONST 
    0x3ba: JUMP v3b7(0xc41)

    Begin block 0xc41
    prev=[0x3af], succ=[0xc54, 0xc55]
    =================================
    0xc42: vc42(0x0) = CONST 
    0xc44: vc44 = SLOAD vc42(0x0)
    0xc45: vc45(0x1) = CONST 
    0xc47: vc47(0xa0) = CONST 
    0xc49: vc49(0x2) = CONST 
    0xc4b: vc4b(0x10000000000000000000000000000000000000000) = EXP vc49(0x2), vc47(0xa0)
    0xc4c: vc4c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc4b(0x10000000000000000000000000000000000000000), vc45(0x1)
    0xc4d: vc4d = AND vc4c(0xffffffffffffffffffffffffffffffffffffffff), vc44
    0xc4e: vc4e = CALLER 
    0xc4f: vc4f = EQ vc4e, vc4d
    0xc50: vc50(0xc55) = CONST 
    0xc53: JUMPI vc50(0xc55), vc4f

    Begin block 0xc54
    prev=[0xc41], succ=[]
    =================================
    0xc54: THROW 

    Begin block 0xc55
    prev=[0xc41], succ=[0x19b0c]
    =================================
    0xc56: vc56(0x4) = CONST 
    0xc5a: SSTORE vc56(0x4), v3b6
    0xc5b: vc5b(0x40) = CONST 
    0xc5e: vc5e = MLOAD vc5b(0x40)
    0xc61: MSTORE vc5e, v3b6
    0xc63: vc63 = MLOAD vc5b(0x40)
    0xc64: vc64(0x6a1db1bf884def8a99e3a9f0c8261f251fed9d085124f9c37039663751274215) = CONST 
    0xc88: vc88 = SUB vc5e, vc63
    0xc89: vc89(0x20) = CONST 
    0xc8b: vc8b = ADD vc89(0x20), vc88
    0xc8d: LOG1 vc63, vc8b, vc64(0x6a1db1bf884def8a99e3a9f0c8261f251fed9d085124f9c37039663751274215)
    0xc8f: JUMP v3b1(0x19b0c)

    Begin block 0x19b0c
    prev=[0xc55], succ=[]
    =================================
    0x19b0d: STOP 

}

function max()() public {
    Begin block 0x3bb
    prev=[], succ=[0x3c3, 0x3c7]
    =================================
    0x3bc: v3bc = CALLVALUE 
    0x3be: v3be = ISZERO v3bc
    0x3bf: v3bf(0x3c7) = CONST 
    0x3c2: JUMPI v3bf(0x3c7), v3be

    Begin block 0x3c3
    prev=[0x3bb], succ=[]
    =================================
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: REVERT v3c3(0x0), v3c3(0x0)

    Begin block 0x3c7
    prev=[0x3bb], succ=[0xc90]
    =================================
    0x3c9: v3c9(0x19b2d) = CONST 
    0x3cc: v3cc(0xc90) = CONST 
    0x3cf: JUMP v3cc(0xc90)

    Begin block 0xc90
    prev=[0x3c7], succ=[0x19b2d]
    =================================
    0xc91: vc91(0x9) = CONST 
    0xc93: vc93 = SLOAD vc91(0x9)
    0xc95: JUMP v3c9(0x19b2d)

    Begin block 0x19b2d
    prev=[0xc90], succ=[]
    =================================
    0x19b2e: v19b2e(0x40) = CONST 
    0x19b31: v19b31 = MLOAD v19b2e(0x40)
    0x19b34: MSTORE v19b31, vc93
    0x19b35: v19b35 = MLOAD v19b2e(0x40)
    0x19b39: v19b39 = SUB v19b31, v19b35
    0x19b3a: v19b3a(0x20) = CONST 
    0x19b3c: v19b3c = ADD v19b3a(0x20), v19b39
    0x19b3e: RETURN v19b35, v19b3c

}

function Agents(address)() public {
    Begin block 0x3d0
    prev=[], succ=[0x3d8, 0x3dc]
    =================================
    0x3d1: v3d1 = CALLVALUE 
    0x3d3: v3d3 = ISZERO v3d1
    0x3d4: v3d4(0x3dc) = CONST 
    0x3d7: JUMPI v3d4(0x3dc), v3d3

    Begin block 0x3d8
    prev=[0x3d0], succ=[]
    =================================
    0x3d8: v3d8(0x0) = CONST 
    0x3db: REVERT v3d8(0x0), v3d8(0x0)

    Begin block 0x3dc
    prev=[0x3d0], succ=[0xc96]
    =================================
    0x3de: v3de(0x19b5e) = CONST 
    0x3e1: v3e1(0x1) = CONST 
    0x3e3: v3e3(0xa0) = CONST 
    0x3e5: v3e5(0x2) = CONST 
    0x3e7: v3e7(0x10000000000000000000000000000000000000000) = EXP v3e5(0x2), v3e3(0xa0)
    0x3e8: v3e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e7(0x10000000000000000000000000000000000000000), v3e1(0x1)
    0x3e9: v3e9(0x4) = CONST 
    0x3eb: v3eb = CALLDATALOAD v3e9(0x4)
    0x3ec: v3ec = AND v3eb, v3e8(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ed: v3ed(0xc96) = CONST 
    0x3f0: JUMP v3ed(0xc96)

    Begin block 0xc96
    prev=[0x3dc], succ=[0x19b5e]
    =================================
    0xc97: vc97(0x3) = CONST 
    0xc99: vc99(0x20) = CONST 
    0xc9b: MSTORE vc99(0x20), vc97(0x3)
    0xc9c: vc9c(0x0) = CONST 
    0xca0: MSTORE vc9c(0x0), v3ec
    0xca1: vca1(0x40) = CONST 
    0xca4: vca4 = SHA3 vc9c(0x0), vca1(0x40)
    0xca5: vca5 = SLOAD vca4
    0xca6: vca6(0xff) = CONST 
    0xca8: vca8 = AND vca6(0xff), vca5
    0xcaa: JUMP v3de(0x19b5e)

    Begin block 0x19b5e
    prev=[0xc96], succ=[]
    =================================
    0x19b5f: v19b5f(0x40) = CONST 
    0x19b62: v19b62 = MLOAD v19b5f(0x40)
    0x19b64: v19b64 = ISZERO vca8
    0x19b65: v19b65 = ISZERO v19b64
    0x19b67: MSTORE v19b62, v19b65
    0x19b68: v19b68 = MLOAD v19b5f(0x40)
    0x19b6c: v19b6c = SUB v19b62, v19b68
    0x19b6d: v19b6d(0x20) = CONST 
    0x19b6f: v19b6f = ADD v19b6d(0x20), v19b6c
    0x19b71: RETURN v19b68, v19b6f

}

function setRefLevel2Fee(uint256)() public {
    Begin block 0x3f1
    prev=[], succ=[0x3f9, 0x3fd]
    =================================
    0x3f2: v3f2 = CALLVALUE 
    0x3f4: v3f4 = ISZERO v3f2
    0x3f5: v3f5(0x3fd) = CONST 
    0x3f8: JUMPI v3f5(0x3fd), v3f4

    Begin block 0x3f9
    prev=[0x3f1], succ=[]
    =================================
    0x3f9: v3f9(0x0) = CONST 
    0x3fc: REVERT v3f9(0x0), v3f9(0x0)

    Begin block 0x3fd
    prev=[0x3f1], succ=[0xcab]
    =================================
    0x3ff: v3ff(0x19b91) = CONST 
    0x402: v402(0x4) = CONST 
    0x404: v404 = CALLDATALOAD v402(0x4)
    0x405: v405(0xcab) = CONST 
    0x408: JUMP v405(0xcab)

    Begin block 0xcab
    prev=[0x3fd], succ=[0xcbe, 0xcbf]
    =================================
    0xcac: vcac(0x0) = CONST 
    0xcae: vcae = SLOAD vcac(0x0)
    0xcaf: vcaf(0x1) = CONST 
    0xcb1: vcb1(0xa0) = CONST 
    0xcb3: vcb3(0x2) = CONST 
    0xcb5: vcb5(0x10000000000000000000000000000000000000000) = EXP vcb3(0x2), vcb1(0xa0)
    0xcb6: vcb6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb5(0x10000000000000000000000000000000000000000), vcaf(0x1)
    0xcb7: vcb7 = AND vcb6(0xffffffffffffffffffffffffffffffffffffffff), vcae
    0xcb8: vcb8 = CALLER 
    0xcb9: vcb9 = EQ vcb8, vcb7
    0xcba: vcba(0xcbf) = CONST 
    0xcbd: JUMPI vcba(0xcbf), vcb9

    Begin block 0xcbe
    prev=[0xcab], succ=[]
    =================================
    0xcbe: THROW 

    Begin block 0xcbf
    prev=[0xcab], succ=[0x19b91]
    =================================
    0xcc0: vcc0(0x7) = CONST 
    0xcc4: SSTORE vcc0(0x7), v404
    0xcc5: vcc5(0x40) = CONST 
    0xcc8: vcc8 = MLOAD vcc5(0x40)
    0xccb: MSTORE vcc8, v404
    0xccd: vccd = MLOAD vcc5(0x40)
    0xcce: vcce(0xda4f08da1e48818a133d37b204f81103f4c9bfacfd1c475261e14f138e35d3c7) = CONST 
    0xcf2: vcf2 = SUB vcc8, vccd
    0xcf3: vcf3(0x20) = CONST 
    0xcf5: vcf5 = ADD vcf3(0x20), vcf2
    0xcf7: LOG1 vccd, vcf5, vcce(0xda4f08da1e48818a133d37b204f81103f4c9bfacfd1c475261e14f138e35d3c7)
    0xcf9: JUMP v3ff(0x19b91)

    Begin block 0x19b91
    prev=[0xcbf], succ=[]
    =================================
    0x19b92: STOP 

}

function acceptOwnership()() public {
    Begin block 0x409
    prev=[], succ=[0x411, 0x415]
    =================================
    0x40a: v40a = CALLVALUE 
    0x40c: v40c = ISZERO v40a
    0x40d: v40d(0x415) = CONST 
    0x410: JUMPI v40d(0x415), v40c

    Begin block 0x411
    prev=[0x409], succ=[]
    =================================
    0x411: v411(0x0) = CONST 
    0x414: REVERT v411(0x0), v411(0x0)

    Begin block 0x415
    prev=[0x409], succ=[0x19bb2]
    =================================
    0x417: v417(0x19bb2) = CONST 
    0x41a: v41a(0xcfa) = CONST 
    0x41d: CALLPRIVATE v41a(0xcfa), v417(0x19bb2)

    Begin block 0x19bb2
    prev=[0x415], succ=[]
    =================================
    0x19bb3: STOP 

}

function Duels(uint256)() public {
    Begin block 0x41e
    prev=[], succ=[0x426, 0x42a]
    =================================
    0x41f: v41f = CALLVALUE 
    0x421: v421 = ISZERO v41f
    0x422: v422(0x42a) = CONST 
    0x425: JUMPI v422(0x42a), v421

    Begin block 0x426
    prev=[0x41e], succ=[]
    =================================
    0x426: v426(0x0) = CONST 
    0x429: REVERT v426(0x0), v426(0x0)

    Begin block 0x42a
    prev=[0x41e], succ=[0xd6f]
    =================================
    0x42c: v42c(0x436) = CONST 
    0x42f: v42f(0x4) = CONST 
    0x431: v431 = CALLDATALOAD v42f(0x4)
    0x432: v432(0xd6f) = CONST 
    0x435: JUMP v432(0xd6f)

    Begin block 0xd6f
    prev=[0x42a], succ=[0xd7c, 0xd7d]
    =================================
    0xd70: vd70(0xc) = CONST 
    0xd73: vd73 = SLOAD vd70(0xc)
    0xd77: vd77 = LT v431, vd73
    0xd78: vd78(0xd7d) = CONST 
    0xd7b: JUMPI vd78(0xd7d), vd77

    Begin block 0xd7c
    prev=[0xd6f], succ=[]
    =================================
    0xd7c: THROW 

    Begin block 0xd7d
    prev=[0xd6f], succ=[0x436]
    =================================
    0xd7e: vd7e(0x0) = CONST 
    0xd82: MSTORE vd7e(0x0), vd70(0xc)
    0xd83: vd83(0x20) = CONST 
    0xd87: vd87 = SHA3 vd7e(0x0), vd83(0x20)
    0xd88: vd88(0x6) = CONST 
    0xd8c: vd8c = MUL v431, vd88(0x6)
    0xd8d: vd8d = ADD vd8c, vd87
    0xd8f: vd8f = SLOAD vd8d
    0xd90: vd90(0x1) = CONST 
    0xd93: vd93 = ADD vd8d, vd90(0x1)
    0xd94: vd94 = SLOAD vd93
    0xd95: vd95(0x2) = CONST 
    0xd98: vd98 = ADD vd8d, vd95(0x2)
    0xd99: vd99 = SLOAD vd98
    0xd9a: vd9a(0x3) = CONST 
    0xd9d: vd9d = ADD vd8d, vd9a(0x3)
    0xd9e: vd9e = SLOAD vd9d
    0xd9f: vd9f(0x4) = CONST 
    0xda2: vda2 = ADD vd8d, vd9f(0x4)
    0xda3: vda3 = SLOAD vda2
    0xda4: vda4(0x5) = CONST 
    0xda8: vda8 = ADD vd8d, vda4(0x5)
    0xda9: vda9 = SLOAD vda8
    0xdaa: vdaa(0x1) = CONST 
    0xdac: vdac(0xa0) = CONST 
    0xdae: vdae(0x2) = CONST 
    0xdb0: vdb0(0x10000000000000000000000000000000000000000) = EXP vdae(0x2), vdac(0xa0)
    0xdb1: vdb1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdb0(0x10000000000000000000000000000000000000000), vdaa(0x1)
    0xdb4: vdb4 = AND vdb1(0xffffffffffffffffffffffffffffffffffffffff), vd8f
    0xdba: vdba = AND vd94, vdb1(0xffffffffffffffffffffffffffffffffffffffff)
    0xdbe: vdbe(0xff) = CONST 
    0xdc0: vdc0 = AND vdbe(0xff), vda9
    0xdc2: JUMP v42c(0x436)

    Begin block 0x436
    prev=[0xd7d], succ=[0x487, 0x488]
    =================================
    0x437: v437(0x40) = CONST 
    0x439: v439 = MLOAD v437(0x40)
    0x43c: v43c(0x1) = CONST 
    0x43e: v43e(0xa0) = CONST 
    0x440: v440(0x2) = CONST 
    0x442: v442(0x10000000000000000000000000000000000000000) = EXP v440(0x2), v43e(0xa0)
    0x443: v443(0xffffffffffffffffffffffffffffffffffffffff) = SUB v442(0x10000000000000000000000000000000000000000), v43c(0x1)
    0x444: v444 = AND v443(0xffffffffffffffffffffffffffffffffffffffff), vdb4
    0x445: v445(0x1) = CONST 
    0x447: v447(0xa0) = CONST 
    0x449: v449(0x2) = CONST 
    0x44b: v44b(0x10000000000000000000000000000000000000000) = EXP v449(0x2), v447(0xa0)
    0x44c: v44c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44b(0x10000000000000000000000000000000000000000), v445(0x1)
    0x44d: v44d = AND v44c(0xffffffffffffffffffffffffffffffffffffffff), v444
    0x44f: MSTORE v439, v44d
    0x450: v450(0x20) = CONST 
    0x452: v452 = ADD v450(0x20), v439
    0x454: v454(0x1) = CONST 
    0x456: v456(0xa0) = CONST 
    0x458: v458(0x2) = CONST 
    0x45a: v45a(0x10000000000000000000000000000000000000000) = EXP v458(0x2), v456(0xa0)
    0x45b: v45b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45a(0x10000000000000000000000000000000000000000), v454(0x1)
    0x45c: v45c = AND v45b(0xffffffffffffffffffffffffffffffffffffffff), vdba
    0x45d: v45d(0x1) = CONST 
    0x45f: v45f(0xa0) = CONST 
    0x461: v461(0x2) = CONST 
    0x463: v463(0x10000000000000000000000000000000000000000) = EXP v461(0x2), v45f(0xa0)
    0x464: v464(0xffffffffffffffffffffffffffffffffffffffff) = SUB v463(0x10000000000000000000000000000000000000000), v45d(0x1)
    0x465: v465 = AND v464(0xffffffffffffffffffffffffffffffffffffffff), v45c
    0x467: MSTORE v452, v465
    0x468: v468(0x20) = CONST 
    0x46a: v46a = ADD v468(0x20), v452
    0x46d: MSTORE v46a, vd99
    0x46e: v46e(0x20) = CONST 
    0x470: v470 = ADD v46e(0x20), v46a
    0x473: MSTORE v470, vd9e
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v470
    0x479: MSTORE v476, vda3
    0x47a: v47a(0x20) = CONST 
    0x47c: v47c = ADD v47a(0x20), v476
    0x47e: v47e(0x3) = CONST 
    0x481: v481 = GT vdc0, v47e(0x3)
    0x482: v482 = ISZERO v481
    0x483: v483(0x488) = CONST 
    0x486: JUMPI v483(0x488), v482

    Begin block 0x487
    prev=[0x436], succ=[]
    =================================
    0x487: THROW 

    Begin block 0x488
    prev=[0x436], succ=[]
    =================================
    0x489: v489(0xff) = CONST 
    0x48b: v48b = AND v489(0xff), vdc0
    0x48d: MSTORE v47c, v48b
    0x48e: v48e(0x20) = CONST 
    0x490: v490 = ADD v48e(0x20), v47c
    0x499: v499(0x40) = CONST 
    0x49b: v49b = MLOAD v499(0x40)
    0x49e: v49e = SUB v490, v49b
    0x4a0: RETURN v49b, v49e

}

function CreateDuel(address)() public {
    Begin block 0x4a1
    prev=[], succ=[0xdc3]
    =================================
    0x4a2: v4a2(0x19bd3) = CONST 
    0x4a5: v4a5(0x1) = CONST 
    0x4a7: v4a7(0xa0) = CONST 
    0x4a9: v4a9(0x2) = CONST 
    0x4ab: v4ab(0x10000000000000000000000000000000000000000) = EXP v4a9(0x2), v4a7(0xa0)
    0x4ac: v4ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ab(0x10000000000000000000000000000000000000000), v4a5(0x1)
    0x4ad: v4ad(0x4) = CONST 
    0x4af: v4af = CALLDATALOAD v4ad(0x4)
    0x4b0: v4b0 = AND v4af, v4ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b1: v4b1(0xdc3) = CONST 
    0x4b4: JUMP v4b1(0xdc3)

    Begin block 0xdc3
    prev=[0x4a1], succ=[0xdd0, 0xdd7]
    =================================
    0xdc4: vdc4(0x8) = CONST 
    0xdc6: vdc6 = SLOAD vdc4(0x8)
    0xdc7: vdc7 = CALLVALUE 
    0xdc8: vdc8 = LT vdc7, vdc6
    0xdc9: vdc9 = ISZERO vdc8
    0xdcb: vdcb = ISZERO vdc9
    0xdcc: vdcc(0xdd7) = CONST 
    0xdcf: JUMPI vdcc(0xdd7), vdcb

    Begin block 0xdd0
    prev=[0xdc3], succ=[0xdd7]
    =================================
    0xdd1: vdd1(0x9) = CONST 
    0xdd3: vdd3 = SLOAD vdd1(0x9)
    0xdd4: vdd4 = CALLVALUE 
    0xdd5: vdd5 = GT vdd4, vdd3
    0xdd6: vdd6 = ISZERO vdd5
    0x6826: v6826(0xdd7) = CONST 
    0x6846: JUMP v6826(0xdd7)

    Begin block 0xdd7
    prev=[0xdc3, 0xdd0], succ=[0xdde, 0xde2]
    =================================
    0xdd7_0x0: vdd7_0 = PHI vdc9, vdd6
    0xdd8: vdd8 = ISZERO vdd7_0
    0xdd9: vdd9 = ISZERO vdd8
    0xdda: vdda(0xde2) = CONST 
    0xddd: JUMPI vdda(0xde2), vdd9

    Begin block 0xdde
    prev=[0xdd7], succ=[]
    =================================
    0xdde: vdde(0x0) = CONST 
    0xde1: REVERT vdde(0x0), vdde(0x0)

    Begin block 0xde2
    prev=[0xdd7], succ=[0xe2e, 0xe2f]
    =================================
    0xde3: vde3(0xc) = CONST 
    0xde5: vde5(0xc0) = CONST 
    0xde7: vde7(0x40) = CONST 
    0xde9: vde9 = MLOAD vde7(0x40)
    0xdec: vdec = ADD vde9, vde5(0xc0)
    0xded: vded(0x40) = CONST 
    0xdef: MSTORE vded(0x40), vdec
    0xdf1: vdf1 = CALLER 
    0xdf2: vdf2(0x1) = CONST 
    0xdf4: vdf4(0xa0) = CONST 
    0xdf6: vdf6(0x2) = CONST 
    0xdf8: vdf8(0x10000000000000000000000000000000000000000) = EXP vdf6(0x2), vdf4(0xa0)
    0xdf9: vdf9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdf8(0x10000000000000000000000000000000000000000), vdf2(0x1)
    0xdfa: vdfa = AND vdf9(0xffffffffffffffffffffffffffffffffffffffff), vdf1
    0xdfc: MSTORE vde9, vdfa
    0xdfd: vdfd(0x20) = CONST 
    0xdff: vdff = ADD vdfd(0x20), vde9
    0xe01: ve01(0x1) = CONST 
    0xe03: ve03(0xa0) = CONST 
    0xe05: ve05(0x2) = CONST 
    0xe07: ve07(0x10000000000000000000000000000000000000000) = EXP ve05(0x2), ve03(0xa0)
    0xe08: ve08(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve07(0x10000000000000000000000000000000000000000), ve01(0x1)
    0xe09: ve09 = AND ve08(0xffffffffffffffffffffffffffffffffffffffff), v4b0
    0xe0b: MSTORE vdff, ve09
    0xe0c: ve0c(0x20) = CONST 
    0xe0e: ve0e = ADD ve0c(0x20), vdff
    0xe0f: ve0f = CALLVALUE 
    0xe11: MSTORE ve0e, ve0f
    0xe12: ve12(0x20) = CONST 
    0xe14: ve14 = ADD ve12(0x20), ve0e
    0xe15: ve15(0x0) = CONST 
    0xe18: MSTORE ve14, ve15(0x0)
    0xe19: ve19(0x20) = CONST 
    0xe1b: ve1b = ADD ve19(0x20), ve14
    0xe1c: ve1c(0x0) = CONST 
    0xe1f: MSTORE ve1b, ve1c(0x0)
    0xe20: ve20(0x20) = CONST 
    0xe22: ve22 = ADD ve20(0x20), ve1b
    0xe23: ve23(0x0) = CONST 
    0xe25: ve25(0x3) = CONST 
    0xe28: ve28(0x0) = GT ve23(0x0), ve25(0x3)
    0xe29: ve29(0x1) = ISZERO ve28(0x0)
    0xe2a: ve2a(0xe2f) = CONST 
    0xe2d: JUMPI ve2a(0xe2f), ve29(0x1)

    Begin block 0xe2e
    prev=[0xde2], succ=[]
    =================================
    0xe2e: THROW 

    Begin block 0xe2f
    prev=[0xde2], succ=[0xec1, 0xec2]
    =================================
    0xe31: MSTORE ve22, ve23(0x0)
    0xe33: ve33 = SLOAD vde3(0xc)
    0xe34: ve34(0x1) = CONST 
    0xe38: ve38 = ADD ve33, ve34(0x1)
    0xe3b: SSTORE vde3(0xc), ve38
    0xe3c: ve3c(0x0) = CONST 
    0xe40: MSTORE ve3c(0x0), vde3(0xc)
    0xe41: ve41(0x20) = CONST 
    0xe46: ve46 = SHA3 ve3c(0x0), ve41(0x20)
    0xe48: ve48 = MLOAD vde9
    0xe49: ve49(0x6) = CONST 
    0xe4d: ve4d = MUL ve33, ve49(0x6)
    0xe4e: ve4e = ADD ve4d, ve46
    0xe50: ve50 = SLOAD ve4e
    0xe51: ve51(0x1) = CONST 
    0xe53: ve53(0xa0) = CONST 
    0xe55: ve55(0x2) = CONST 
    0xe57: ve57(0x10000000000000000000000000000000000000000) = EXP ve55(0x2), ve53(0xa0)
    0xe58: ve58(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve57(0x10000000000000000000000000000000000000000), ve51(0x1)
    0xe59: ve59(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve58(0xffffffffffffffffffffffffffffffffffffffff)
    0xe5c: ve5c = AND ve59(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve50
    0xe5d: ve5d(0x1) = CONST 
    0xe5f: ve5f(0xa0) = CONST 
    0xe61: ve61(0x2) = CONST 
    0xe63: ve63(0x10000000000000000000000000000000000000000) = EXP ve61(0x2), ve5f(0xa0)
    0xe64: ve64(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve63(0x10000000000000000000000000000000000000000), ve5d(0x1)
    0xe67: ve67 = AND ve64(0xffffffffffffffffffffffffffffffffffffffff), ve48
    0xe68: ve68 = OR ve67, ve5c
    0xe6a: SSTORE ve4e, ve68
    0xe6d: ve6d = ADD vde9, ve41(0x20)
    0xe6e: ve6e = MLOAD ve6d
    0xe71: ve71 = ADD ve34(0x1), ve4e
    0xe73: ve73 = SLOAD ve71
    0xe76: ve76 = AND ve59(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve73
    0xe78: ve78 = AND ve64(0xffffffffffffffffffffffffffffffffffffffff), ve6e
    0xe7c: ve7c = OR ve78, ve76
    0xe7f: SSTORE ve71, ve7c
    0xe80: ve80(0x40) = CONST 
    0xe83: ve83 = ADD vde9, ve80(0x40)
    0xe84: ve84 = MLOAD ve83
    0xe85: ve85(0x2) = CONST 
    0xe88: ve88 = ADD ve4e, ve85(0x2)
    0xe89: SSTORE ve88, ve84
    0xe8a: ve8a(0x60) = CONST 
    0xe8d: ve8d = ADD vde9, ve8a(0x60)
    0xe8e: ve8e = MLOAD ve8d
    0xe8f: ve8f(0x3) = CONST 
    0xe93: ve93 = ADD ve4e, ve8f(0x3)
    0xe97: SSTORE ve93, ve8e
    0xe98: ve98(0x80) = CONST 
    0xe9b: ve9b = ADD vde9, ve98(0x80)
    0xe9c: ve9c = MLOAD ve9b
    0xe9d: ve9d(0x4) = CONST 
    0xea0: vea0 = ADD ve4e, ve9d(0x4)
    0xea1: SSTORE vea0, ve9c
    0xea2: vea2(0xa0) = CONST 
    0xea5: vea5 = ADD vde9, vea2(0xa0)
    0xea6: vea6 = MLOAD vea5
    0xea7: vea7(0x5) = CONST 
    0xeaa: veaa = ADD ve4e, vea7(0x5)
    0xeac: veac = SLOAD veaa
    0xeb1: veb1(0xff) = CONST 
    0xeb3: veb3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT veb1(0xff)
    0xeb6: veb6 = AND veac, veb3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00)
    0xebb: vebb = GT vea6, ve8f(0x3)
    0xebc: vebc = ISZERO vebb
    0xebd: vebd(0xec2) = CONST 
    0xec0: JUMPI vebd(0xec2), vebc

    Begin block 0xec1
    prev=[0xe2f], succ=[]
    =================================
    0xec1: THROW 

    Begin block 0xec2
    prev=[0xe2f], succ=[0x19bd3]
    =================================
    0xec3: vec3 = MUL vea6, ve34(0x1)
    0xec4: vec4 = OR vec3, veb6
    0xec6: SSTORE veaa, vec4
    0xec9: vec9(0xc) = CONST 
    0xecb: vecb = SLOAD vec9(0xc)
    0xecc: vecc(0x40) = CONST 
    0xecf: vecf = MLOAD vecc(0x40)
    0xed0: ved0(0x0) = CONST 
    0xed2: ved2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ved0(0x0)
    0xed5: ved5 = ADD vecb, ved2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xed7: MSTORE vecf, ved5
    0xed8: ved8 = CALLVALUE 
    0xed9: ved9(0x20) = CONST 
    0xedc: vedc = ADD vecf, ved9(0x20)
    0xedd: MSTORE vedc, ved8
    0xede: vede(0x0) = CONST 
    0xee2: vee2 = ADD vecc(0x40), vecf
    0xee3: MSTORE vee2, vede(0x0)
    0xee4: vee4 = MLOAD vecc(0x40)
    0xee5: vee5(0x1) = CONST 
    0xee7: vee7(0xa0) = CONST 
    0xee9: vee9(0x2) = CONST 
    0xeeb: veeb(0x10000000000000000000000000000000000000000) = EXP vee9(0x2), vee7(0xa0)
    0xeec: veec(0xffffffffffffffffffffffffffffffffffffffff) = SUB veeb(0x10000000000000000000000000000000000000000), vee5(0x1)
    0xeee: veee = AND v4b0, veec(0xffffffffffffffffffffffffffffffffffffffff)
    0xef1: vef1 = CALLER 
    0xef4: vef4(0x46a689ee52909ed7653c99df1bd17d87c723e0774623c64d69fb2cc15f48e2ac) = CONST 
    0xf18: vf18 = SUB vecf, vee4
    0xf19: vf19(0x60) = CONST 
    0xf1b: vf1b = ADD vf19(0x60), vf18
    0xf1d: LOG3 vee4, vf1b, vef4(0x46a689ee52909ed7653c99df1bd17d87c723e0774623c64d69fb2cc15f48e2ac), vef1, veee
    0xf1f: JUMP v4a2(0x19bd3)

    Begin block 0x19bd3
    prev=[0xec2], succ=[]
    =================================
    0x19bd4: STOP 

}

function owner()() public {
    Begin block 0x4b5
    prev=[], succ=[0x4bd, 0x4c1]
    =================================
    0x4b6: v4b6 = CALLVALUE 
    0x4b8: v4b8 = ISZERO v4b6
    0x4b9: v4b9(0x4c1) = CONST 
    0x4bc: JUMPI v4b9(0x4c1), v4b8

    Begin block 0x4bd
    prev=[0x4b5], succ=[]
    =================================
    0x4bd: v4bd(0x0) = CONST 
    0x4c0: REVERT v4bd(0x0), v4bd(0x0)

    Begin block 0x4c1
    prev=[0x4b5], succ=[0xf20]
    =================================
    0x4c3: v4c3(0x19bf4) = CONST 
    0x4c6: v4c6(0xf20) = CONST 
    0x4c9: JUMP v4c6(0xf20)

    Begin block 0xf20
    prev=[0x4c1], succ=[0x19bf4]
    =================================
    0xf21: vf21(0x0) = CONST 
    0xf23: vf23 = SLOAD vf21(0x0)
    0xf24: vf24(0x1) = CONST 
    0xf26: vf26(0xa0) = CONST 
    0xf28: vf28(0x2) = CONST 
    0xf2a: vf2a(0x10000000000000000000000000000000000000000) = EXP vf28(0x2), vf26(0xa0)
    0xf2b: vf2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2a(0x10000000000000000000000000000000000000000), vf24(0x1)
    0xf2c: vf2c = AND vf2b(0xffffffffffffffffffffffffffffffffffffffff), vf23
    0xf2e: JUMP v4c3(0x19bf4)

    Begin block 0x19bf4
    prev=[0xf20], succ=[]
    =================================
    0x19bf5: v19bf5(0x40) = CONST 
    0x19bf8: v19bf8 = MLOAD v19bf5(0x40)
    0x19bf9: v19bf9(0x1) = CONST 
    0x19bfb: v19bfb(0xa0) = CONST 
    0x19bfd: v19bfd(0x2) = CONST 
    0x19bff: v19bff(0x10000000000000000000000000000000000000000) = EXP v19bfd(0x2), v19bfb(0xa0)
    0x19c00: v19c00(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19bff(0x10000000000000000000000000000000000000000), v19bf9(0x1)
    0x19c03: v19c03 = AND vf2c, v19c00(0xffffffffffffffffffffffffffffffffffffffff)
    0x19c05: MSTORE v19bf8, v19c03
    0x19c06: v19c06 = MLOAD v19bf5(0x40)
    0x19c0a: v19c0a = SUB v19bf8, v19c06
    0x19c0b: v19c0b(0x20) = CONST 
    0x19c0d: v19c0d = ADD v19c0b(0x20), v19c0a
    0x19c0f: RETURN v19c06, v19c0d

}

function refLevel2Fee()() public {
    Begin block 0x4ca
    prev=[], succ=[0x4d2, 0x4d6]
    =================================
    0x4cb: v4cb = CALLVALUE 
    0x4cd: v4cd = ISZERO v4cb
    0x4ce: v4ce(0x4d6) = CONST 
    0x4d1: JUMPI v4ce(0x4d6), v4cd

    Begin block 0x4d2
    prev=[0x4ca], succ=[]
    =================================
    0x4d2: v4d2(0x0) = CONST 
    0x4d5: REVERT v4d2(0x0), v4d2(0x0)

    Begin block 0x4d6
    prev=[0x4ca], succ=[0xf2f]
    =================================
    0x4d8: v4d8(0x19c2f) = CONST 
    0x4db: v4db(0xf2f) = CONST 
    0x4de: JUMP v4db(0xf2f)

    Begin block 0xf2f
    prev=[0x4d6], succ=[0x19c2f]
    =================================
    0xf30: vf30(0x7) = CONST 
    0xf32: vf32 = SLOAD vf30(0x7)
    0xf34: JUMP v4d8(0x19c2f)

    Begin block 0x19c2f
    prev=[0xf2f], succ=[]
    =================================
    0x19c30: v19c30(0x40) = CONST 
    0x19c33: v19c33 = MLOAD v19c30(0x40)
    0x19c36: MSTORE v19c33, vf32
    0x19c37: v19c37 = MLOAD v19c30(0x40)
    0x19c3b: v19c3b = SUB v19c33, v19c37
    0x19c3c: v19c3c(0x20) = CONST 
    0x19c3e: v19c3e = ADD v19c3c(0x20), v19c3b
    0x19c40: RETURN v19c37, v19c3e

}

function defAgent()() public {
    Begin block 0x4df
    prev=[], succ=[0x4e7, 0x4eb]
    =================================
    0x4e0: v4e0 = CALLVALUE 
    0x4e2: v4e2 = ISZERO v4e0
    0x4e3: v4e3(0x4eb) = CONST 
    0x4e6: JUMPI v4e3(0x4eb), v4e2

    Begin block 0x4e7
    prev=[0x4df], succ=[]
    =================================
    0x4e7: v4e7(0x0) = CONST 
    0x4ea: REVERT v4e7(0x0), v4e7(0x0)

    Begin block 0x4eb
    prev=[0x4df], succ=[0xf35]
    =================================
    0x4ed: v4ed(0x19c60) = CONST 
    0x4f0: v4f0(0xf35) = CONST 
    0x4f3: JUMP v4f0(0xf35)

    Begin block 0xf35
    prev=[0x4eb], succ=[0x19c60]
    =================================
    0xf36: vf36(0x2) = CONST 
    0xf38: vf38 = SLOAD vf36(0x2)
    0xf39: vf39(0x1) = CONST 
    0xf3b: vf3b(0xa0) = CONST 
    0xf3d: vf3d(0x2) = CONST 
    0xf3f: vf3f(0x10000000000000000000000000000000000000000) = EXP vf3d(0x2), vf3b(0xa0)
    0xf40: vf40(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf3f(0x10000000000000000000000000000000000000000), vf39(0x1)
    0xf41: vf41 = AND vf40(0xffffffffffffffffffffffffffffffffffffffff), vf38
    0xf43: JUMP v4ed(0x19c60)

    Begin block 0x19c60
    prev=[0xf35], succ=[]
    =================================
    0x19c61: v19c61(0x40) = CONST 
    0x19c64: v19c64 = MLOAD v19c61(0x40)
    0x19c65: v19c65(0x1) = CONST 
    0x19c67: v19c67(0xa0) = CONST 
    0x19c69: v19c69(0x2) = CONST 
    0x19c6b: v19c6b(0x10000000000000000000000000000000000000000) = EXP v19c69(0x2), v19c67(0xa0)
    0x19c6c: v19c6c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19c6b(0x10000000000000000000000000000000000000000), v19c65(0x1)
    0x19c6f: v19c6f = AND vf41, v19c6c(0xffffffffffffffffffffffffffffffffffffffff)
    0x19c71: MSTORE v19c64, v19c6f
    0x19c72: v19c72 = MLOAD v19c61(0x40)
    0x19c76: v19c76 = SUB v19c64, v19c72
    0x19c77: v19c77(0x20) = CONST 
    0x19c79: v19c79 = ADD v19c77(0x20), v19c76
    0x19c7b: RETURN v19c72, v19c79

}

function GetWin(uint256)() public {
    Begin block 0x4f4
    prev=[], succ=[0x4fc, 0x500]
    =================================
    0x4f5: v4f5 = CALLVALUE 
    0x4f7: v4f7 = ISZERO v4f5
    0x4f8: v4f8(0x500) = CONST 
    0x4fb: JUMPI v4f8(0x500), v4f7

    Begin block 0x4fc
    prev=[0x4f4], succ=[]
    =================================
    0x4fc: v4fc(0x0) = CONST 
    0x4ff: REVERT v4fc(0x0), v4fc(0x0)

    Begin block 0x500
    prev=[0x4f4], succ=[0x19c9b]
    =================================
    0x502: v502(0x19c9b) = CONST 
    0x505: v505(0x4) = CONST 
    0x507: v507 = CALLDATALOAD v505(0x4)
    0x508: v508(0xf44) = CONST 
    0x50b: CALLPRIVATE v508(0xf44), v507, v502(0x19c9b)

    Begin block 0x19c9b
    prev=[0x500], succ=[]
    =================================
    0x19c9c: STOP 

}

function refGroupFee()() public {
    Begin block 0x50c
    prev=[], succ=[0x514, 0x518]
    =================================
    0x50d: v50d = CALLVALUE 
    0x50f: v50f = ISZERO v50d
    0x510: v510(0x518) = CONST 
    0x513: JUMPI v510(0x518), v50f

    Begin block 0x514
    prev=[0x50c], succ=[]
    =================================
    0x514: v514(0x0) = CONST 
    0x517: REVERT v514(0x0), v514(0x0)

    Begin block 0x518
    prev=[0x50c], succ=[0x156b]
    =================================
    0x51a: v51a(0x19cbc) = CONST 
    0x51d: v51d(0x156b) = CONST 
    0x520: JUMP v51d(0x156b)

    Begin block 0x156b
    prev=[0x518], succ=[0x19cbc]
    =================================
    0x156c: v156c(0x5) = CONST 
    0x156e: v156e = SLOAD v156c(0x5)
    0x1570: JUMP v51a(0x19cbc)

    Begin block 0x19cbc
    prev=[0x156b], succ=[]
    =================================
    0x19cbd: v19cbd(0x40) = CONST 
    0x19cc0: v19cc0 = MLOAD v19cbd(0x40)
    0x19cc3: MSTORE v19cc0, v156e
    0x19cc4: v19cc4 = MLOAD v19cbd(0x40)
    0x19cc8: v19cc8 = SUB v19cc0, v19cc4
    0x19cc9: v19cc9(0x20) = CONST 
    0x19ccb: v19ccb = ADD v19cc9(0x20), v19cc8
    0x19ccd: RETURN v19cc4, v19ccb

}

function reward(uint256)() public {
    Begin block 0x521
    prev=[], succ=[0x529, 0x52d]
    =================================
    0x522: v522 = CALLVALUE 
    0x524: v524 = ISZERO v522
    0x525: v525(0x52d) = CONST 
    0x528: JUMPI v525(0x52d), v524

    Begin block 0x529
    prev=[0x521], succ=[]
    =================================
    0x529: v529(0x0) = CONST 
    0x52c: REVERT v529(0x0), v529(0x0)

    Begin block 0x52d
    prev=[0x521], succ=[0x1571]
    =================================
    0x52f: v52f(0x19ced) = CONST 
    0x532: v532(0x4) = CONST 
    0x534: v534 = CALLDATALOAD v532(0x4)
    0x535: v535(0x1571) = CONST 
    0x538: JUMP v535(0x1571)

    Begin block 0x1571
    prev=[0x52d], succ=[0x19ced]
    =================================
    0x1572: v1572(0xf) = CONST 
    0x1574: v1574(0x20) = CONST 
    0x1576: MSTORE v1574(0x20), v1572(0xf)
    0x1577: v1577(0x0) = CONST 
    0x157b: MSTORE v1577(0x0), v534
    0x157c: v157c(0x40) = CONST 
    0x157f: v157f = SHA3 v1577(0x0), v157c(0x40)
    0x1580: v1580 = SLOAD v157f
    0x1582: JUMP v52f(0x19ced)

    Begin block 0x19ced
    prev=[0x1571], succ=[]
    =================================
    0x19cee: v19cee(0x40) = CONST 
    0x19cf1: v19cf1 = MLOAD v19cee(0x40)
    0x19cf4: MSTORE v19cf1, v1580
    0x19cf5: v19cf5 = MLOAD v19cee(0x40)
    0x19cf9: v19cf9 = SUB v19cf1, v19cf5
    0x19cfa: v19cfa(0x20) = CONST 
    0x19cfc: v19cfc = ADD v19cfa(0x20), v19cf9
    0x19cfe: RETURN v19cf5, v19cfc

}

function RefAddr(address)() public {
    Begin block 0x539
    prev=[], succ=[0x541, 0x545]
    =================================
    0x53a: v53a = CALLVALUE 
    0x53c: v53c = ISZERO v53a
    0x53d: v53d(0x545) = CONST 
    0x540: JUMPI v53d(0x545), v53c

    Begin block 0x541
    prev=[0x539], succ=[]
    =================================
    0x541: v541(0x0) = CONST 
    0x544: REVERT v541(0x0), v541(0x0)

    Begin block 0x545
    prev=[0x539], succ=[0x1583]
    =================================
    0x547: v547(0x19d1e) = CONST 
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0xa0) = CONST 
    0x54e: v54e(0x2) = CONST 
    0x550: v550(0x10000000000000000000000000000000000000000) = EXP v54e(0x2), v54c(0xa0)
    0x551: v551(0xffffffffffffffffffffffffffffffffffffffff) = SUB v550(0x10000000000000000000000000000000000000000), v54a(0x1)
    0x552: v552(0x4) = CONST 
    0x554: v554 = CALLDATALOAD v552(0x4)
    0x555: v555 = AND v554, v551(0xffffffffffffffffffffffffffffffffffffffff)
    0x556: v556(0x1583) = CONST 
    0x559: JUMP v556(0x1583)

    Begin block 0x1583
    prev=[0x545], succ=[0x19d1e]
    =================================
    0x1584: v1584(0xe) = CONST 
    0x1586: v1586(0x20) = CONST 
    0x1588: MSTORE v1586(0x20), v1584(0xe)
    0x1589: v1589(0x0) = CONST 
    0x158d: MSTORE v1589(0x0), v555
    0x158e: v158e(0x40) = CONST 
    0x1591: v1591 = SHA3 v1589(0x0), v158e(0x40)
    0x1592: v1592 = SLOAD v1591
    0x1593: v1593(0x1) = CONST 
    0x1595: v1595(0xa0) = CONST 
    0x1597: v1597(0x2) = CONST 
    0x1599: v1599(0x10000000000000000000000000000000000000000) = EXP v1597(0x2), v1595(0xa0)
    0x159a: v159a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1599(0x10000000000000000000000000000000000000000), v1593(0x1)
    0x159b: v159b = AND v159a(0xffffffffffffffffffffffffffffffffffffffff), v1592
    0x159d: JUMP v547(0x19d1e)

    Begin block 0x19d1e
    prev=[0x1583], succ=[]
    =================================
    0x19d1f: v19d1f(0x40) = CONST 
    0x19d22: v19d22 = MLOAD v19d1f(0x40)
    0x19d23: v19d23(0x1) = CONST 
    0x19d25: v19d25(0xa0) = CONST 
    0x19d27: v19d27(0x2) = CONST 
    0x19d29: v19d29(0x10000000000000000000000000000000000000000) = EXP v19d27(0x2), v19d25(0xa0)
    0x19d2a: v19d2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19d29(0x10000000000000000000000000000000000000000), v19d23(0x1)
    0x19d2d: v19d2d = AND v159b, v19d2a(0xffffffffffffffffffffffffffffffffffffffff)
    0x19d2f: MSTORE v19d22, v19d2d
    0x19d30: v19d30 = MLOAD v19d1f(0x40)
    0x19d34: v19d34 = SUB v19d22, v19d30
    0x19d35: v19d35(0x20) = CONST 
    0x19d37: v19d37 = ADD v19d35(0x20), v19d34
    0x19d39: RETURN v19d30, v19d37

}

function setRefLevel1Fee(uint256)() public {
    Begin block 0x55a
    prev=[], succ=[0x562, 0x566]
    =================================
    0x55b: v55b = CALLVALUE 
    0x55d: v55d = ISZERO v55b
    0x55e: v55e(0x566) = CONST 
    0x561: JUMPI v55e(0x566), v55d

    Begin block 0x562
    prev=[0x55a], succ=[]
    =================================
    0x562: v562(0x0) = CONST 
    0x565: REVERT v562(0x0), v562(0x0)

    Begin block 0x566
    prev=[0x55a], succ=[0x159e]
    =================================
    0x568: v568(0x19d59) = CONST 
    0x56b: v56b(0x4) = CONST 
    0x56d: v56d = CALLDATALOAD v56b(0x4)
    0x56e: v56e(0x159e) = CONST 
    0x571: JUMP v56e(0x159e)

    Begin block 0x159e
    prev=[0x566], succ=[0x15b1, 0x15b2]
    =================================
    0x159f: v159f(0x0) = CONST 
    0x15a1: v15a1 = SLOAD v159f(0x0)
    0x15a2: v15a2(0x1) = CONST 
    0x15a4: v15a4(0xa0) = CONST 
    0x15a6: v15a6(0x2) = CONST 
    0x15a8: v15a8(0x10000000000000000000000000000000000000000) = EXP v15a6(0x2), v15a4(0xa0)
    0x15a9: v15a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15a8(0x10000000000000000000000000000000000000000), v15a2(0x1)
    0x15aa: v15aa = AND v15a9(0xffffffffffffffffffffffffffffffffffffffff), v15a1
    0x15ab: v15ab = CALLER 
    0x15ac: v15ac = EQ v15ab, v15aa
    0x15ad: v15ad(0x15b2) = CONST 
    0x15b0: JUMPI v15ad(0x15b2), v15ac

    Begin block 0x15b1
    prev=[0x159e], succ=[]
    =================================
    0x15b1: THROW 

    Begin block 0x15b2
    prev=[0x159e], succ=[0x19d59]
    =================================
    0x15b3: v15b3(0x6) = CONST 
    0x15b7: SSTORE v15b3(0x6), v56d
    0x15b8: v15b8(0x40) = CONST 
    0x15bb: v15bb = MLOAD v15b8(0x40)
    0x15be: MSTORE v15bb, v56d
    0x15c0: v15c0 = MLOAD v15b8(0x40)
    0x15c1: v15c1(0xbc8b6a0cf32a7f8154885a78cddd31ee6f746b16b1b0629857618728f44ea904) = CONST 
    0x15e5: v15e5 = SUB v15bb, v15c0
    0x15e6: v15e6(0x20) = CONST 
    0x15e8: v15e8 = ADD v15e6(0x20), v15e5
    0x15ea: LOG1 v15c0, v15e8, v15c1(0xbc8b6a0cf32a7f8154885a78cddd31ee6f746b16b1b0629857618728f44ea904)
    0x15ec: JUMP v568(0x19d59)

    Begin block 0x19d59
    prev=[0x15b2], succ=[]
    =================================
    0x19d5a: STOP 

}

function setRefAddr(address,address)() public {
    Begin block 0x572
    prev=[], succ=[0x57a, 0x57e]
    =================================
    0x573: v573 = CALLVALUE 
    0x575: v575 = ISZERO v573
    0x576: v576(0x57e) = CONST 
    0x579: JUMPI v576(0x57e), v575

    Begin block 0x57a
    prev=[0x572], succ=[]
    =================================
    0x57a: v57a(0x0) = CONST 
    0x57d: REVERT v57a(0x0), v57a(0x0)

    Begin block 0x57e
    prev=[0x572], succ=[0x15ed]
    =================================
    0x580: v580(0x19d7a) = CONST 
    0x583: v583(0x1) = CONST 
    0x585: v585(0xa0) = CONST 
    0x587: v587(0x2) = CONST 
    0x589: v589(0x10000000000000000000000000000000000000000) = EXP v587(0x2), v585(0xa0)
    0x58a: v58a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v589(0x10000000000000000000000000000000000000000), v583(0x1)
    0x58b: v58b(0x4) = CONST 
    0x58d: v58d = CALLDATALOAD v58b(0x4)
    0x58f: v58f = AND v58a(0xffffffffffffffffffffffffffffffffffffffff), v58d
    0x591: v591(0x24) = CONST 
    0x593: v593 = CALLDATALOAD v591(0x24)
    0x594: v594 = AND v593, v58a(0xffffffffffffffffffffffffffffffffffffffff)
    0x595: v595(0x15ed) = CONST 
    0x598: JUMP v595(0x15ed)

    Begin block 0x15ed
    prev=[0x57e], succ=[0x1607, 0x1608]
    =================================
    0x15ee: v15ee = CALLER 
    0x15ef: v15ef(0x0) = CONST 
    0x15f3: MSTORE v15ef(0x0), v15ee
    0x15f4: v15f4(0x3) = CONST 
    0x15f6: v15f6(0x20) = CONST 
    0x15f8: MSTORE v15f6(0x20), v15f4(0x3)
    0x15f9: v15f9(0x40) = CONST 
    0x15fc: v15fc = SHA3 v15ef(0x0), v15f9(0x40)
    0x15fd: v15fd = SLOAD v15fc
    0x15fe: v15fe(0xff) = CONST 
    0x1600: v1600 = AND v15fe(0xff), v15fd
    0x1601: v1601 = ISZERO v1600
    0x1602: v1602 = ISZERO v1601
    0x1603: v1603(0x1608) = CONST 
    0x1606: JUMPI v1603(0x1608), v1602

    Begin block 0x1607
    prev=[0x15ed], succ=[]
    =================================
    0x1607: THROW 

    Begin block 0x1608
    prev=[0x15ed], succ=[0x19d7a]
    =================================
    0x1609: v1609(0x1) = CONST 
    0x160b: v160b(0xa0) = CONST 
    0x160d: v160d(0x2) = CONST 
    0x160f: v160f(0x10000000000000000000000000000000000000000) = EXP v160d(0x2), v160b(0xa0)
    0x1610: v1610(0xffffffffffffffffffffffffffffffffffffffff) = SUB v160f(0x10000000000000000000000000000000000000000), v1609(0x1)
    0x1613: v1613 = AND v1610(0xffffffffffffffffffffffffffffffffffffffff), v58f
    0x1614: v1614(0x0) = CONST 
    0x1618: MSTORE v1614(0x0), v1613
    0x1619: v1619(0xe) = CONST 
    0x161b: v161b(0x20) = CONST 
    0x161f: MSTORE v161b(0x20), v1619(0xe)
    0x1620: v1620(0x40) = CONST 
    0x1625: v1625 = SHA3 v1614(0x0), v1620(0x40)
    0x1627: v1627 = SLOAD v1625
    0x1628: v1628(0x1) = CONST 
    0x162a: v162a(0xa0) = CONST 
    0x162c: v162c(0x2) = CONST 
    0x162e: v162e(0x10000000000000000000000000000000000000000) = EXP v162c(0x2), v162a(0xa0)
    0x162f: v162f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v162e(0x10000000000000000000000000000000000000000), v1628(0x1)
    0x1630: v1630(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v162f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1631: v1631 = AND v1630(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1627
    0x1634: v1634 = AND v594, v1610(0xffffffffffffffffffffffffffffffffffffffff)
    0x1637: v1637 = OR v1634, v1631
    0x1639: SSTORE v1625, v1637
    0x163b: v163b = MLOAD v1620(0x40)
    0x163e: MSTORE v163b, v1613
    0x1640: v1640 = ADD v163b, v161b(0x20)
    0x1644: MSTORE v1640, v1634
    0x1646: v1646 = MLOAD v1620(0x40)
    0x1647: v1647(0x7a831e6caa7442c8e5136a0922dd137af3523aafca96cbd62e6ec8924e017b98) = CONST 
    0x166c: v166c = SUB v163b, v1646
    0x166f: v166f = ADD v1620(0x40), v166c
    0x1671: LOG1 v1646, v166f, v1647(0x7a831e6caa7442c8e5136a0922dd137af3523aafca96cbd62e6ec8924e017b98)
    0x1674: JUMP v580(0x19d7a)

    Begin block 0x19d7a
    prev=[0x1608], succ=[]
    =================================
    0x19d7b: STOP 

}

function start()() public {
    Begin block 0x599
    prev=[], succ=[0x5a1, 0x5a5]
    =================================
    0x59a: v59a = CALLVALUE 
    0x59c: v59c = ISZERO v59a
    0x59d: v59d(0x5a5) = CONST 
    0x5a0: JUMPI v59d(0x5a5), v59c

    Begin block 0x5a1
    prev=[0x599], succ=[]
    =================================
    0x5a1: v5a1(0x0) = CONST 
    0x5a4: REVERT v5a1(0x0), v5a1(0x0)

    Begin block 0x5a5
    prev=[0x599], succ=[0x1675]
    =================================
    0x5a7: v5a7(0x19d9b) = CONST 
    0x5aa: v5aa(0x1675) = CONST 
    0x5ad: JUMP v5aa(0x1675)

    Begin block 0x1675
    prev=[0x5a5], succ=[0x19d9b]
    =================================
    0x1676: v1676(0xa) = CONST 
    0x1678: v1678 = SLOAD v1676(0xa)
    0x167a: JUMP v5a7(0x19d9b)

    Begin block 0x19d9b
    prev=[0x1675], succ=[]
    =================================
    0x19d9c: v19d9c(0x40) = CONST 
    0x19d9f: v19d9f = MLOAD v19d9c(0x40)
    0x19da2: MSTORE v19d9f, v1678
    0x19da3: v19da3 = MLOAD v19d9c(0x40)
    0x19da7: v19da7 = SUB v19d9f, v19da3
    0x19da8: v19da8(0x20) = CONST 
    0x19daa: v19daa = ADD v19da8(0x20), v19da7
    0x19dac: RETURN v19da3, v19daa

}

function newOwner()() public {
    Begin block 0x5ae
    prev=[], succ=[0x5b6, 0x5ba]
    =================================
    0x5af: v5af = CALLVALUE 
    0x5b1: v5b1 = ISZERO v5af
    0x5b2: v5b2(0x5ba) = CONST 
    0x5b5: JUMPI v5b2(0x5ba), v5b1

    Begin block 0x5b6
    prev=[0x5ae], succ=[]
    =================================
    0x5b6: v5b6(0x0) = CONST 
    0x5b9: REVERT v5b6(0x0), v5b6(0x0)

    Begin block 0x5ba
    prev=[0x5ae], succ=[0x167b]
    =================================
    0x5bc: v5bc(0x19dcc) = CONST 
    0x5bf: v5bf(0x167b) = CONST 
    0x5c2: JUMP v5bf(0x167b)

    Begin block 0x167b
    prev=[0x5ba], succ=[0x19dcc]
    =================================
    0x167c: v167c(0x1) = CONST 
    0x167e: v167e = SLOAD v167c(0x1)
    0x167f: v167f(0x1) = CONST 
    0x1681: v1681(0xa0) = CONST 
    0x1683: v1683(0x2) = CONST 
    0x1685: v1685(0x10000000000000000000000000000000000000000) = EXP v1683(0x2), v1681(0xa0)
    0x1686: v1686(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1685(0x10000000000000000000000000000000000000000), v167f(0x1)
    0x1687: v1687 = AND v1686(0xffffffffffffffffffffffffffffffffffffffff), v167e
    0x1689: JUMP v5bc(0x19dcc)

    Begin block 0x19dcc
    prev=[0x167b], succ=[]
    =================================
    0x19dcd: v19dcd(0x40) = CONST 
    0x19dd0: v19dd0 = MLOAD v19dcd(0x40)
    0x19dd1: v19dd1(0x1) = CONST 
    0x19dd3: v19dd3(0xa0) = CONST 
    0x19dd5: v19dd5(0x2) = CONST 
    0x19dd7: v19dd7(0x10000000000000000000000000000000000000000) = EXP v19dd5(0x2), v19dd3(0xa0)
    0x19dd8: v19dd8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19dd7(0x10000000000000000000000000000000000000000), v19dd1(0x1)
    0x19ddb: v19ddb = AND v1687, v19dd8(0xffffffffffffffffffffffffffffffffffffffff)
    0x19ddd: MSTORE v19dd0, v19ddb
    0x19dde: v19dde = MLOAD v19dcd(0x40)
    0x19de2: v19de2 = SUB v19dd0, v19dde
    0x19de3: v19de3(0x20) = CONST 
    0x19de5: v19de5 = ADD v19de3(0x20), v19de2
    0x19de7: RETURN v19dde, v19de5

}

function RespondDuel(uint256)() public {
    Begin block 0x5c3
    prev=[], succ=[0x168a]
    =================================
    0x5c4: v5c4(0x19e07) = CONST 
    0x5c7: v5c7(0x4) = CONST 
    0x5c9: v5c9 = CALLDATALOAD v5c7(0x4)
    0x5ca: v5ca(0x168a) = CONST 
    0x5cd: JUMP v5ca(0x168a)

    Begin block 0x168a
    prev=[0x5c3], succ=[0x169a, 0x169b]
    =================================
    0x168b: v168b(0x0) = CONST 
    0x168d: v168d(0xc) = CONST 
    0x1691: v1691 = SLOAD v168d(0xc)
    0x1693: v1693 = LT v5c9, v1691
    0x1694: v1694 = ISZERO v1693
    0x1695: v1695 = ISZERO v1694
    0x1696: v1696(0x169b) = CONST 
    0x1699: JUMPI v1696(0x169b), v1695

    Begin block 0x169a
    prev=[0x168a], succ=[]
    =================================
    0x169a: THROW 

    Begin block 0x169b
    prev=[0x168a], succ=[0x16be, 0x16bf]
    =================================
    0x169c: v169c(0x0) = CONST 
    0x16a0: MSTORE v169c(0x0), v168d(0xc)
    0x16a1: v16a1(0x20) = CONST 
    0x16a4: v16a4 = SHA3 v169c(0x0), v16a1(0x20)
    0x16a5: v16a5(0x6) = CONST 
    0x16a9: v16a9 = MUL v5c9, v16a5(0x6)
    0x16aa: v16aa = ADD v16a9, v16a4
    0x16ad: v16ad(0x5) = CONST 
    0x16b0: v16b0 = ADD v16aa, v16ad(0x5)
    0x16b1: v16b1 = SLOAD v16b0
    0x16b2: v16b2(0xff) = CONST 
    0x16b4: v16b4 = AND v16b2(0xff), v16b1
    0x16b5: v16b5(0x3) = CONST 
    0x16b8: v16b8 = GT v16b4, v16b5(0x3)
    0x16b9: v16b9 = ISZERO v16b8
    0x16ba: v16ba(0x16bf) = CONST 
    0x16bd: JUMPI v16ba(0x16bf), v16b9

    Begin block 0x16be
    prev=[0x169b], succ=[]
    =================================
    0x16be: THROW 

    Begin block 0x16bf
    prev=[0x169b], succ=[0x16c5, 0x16c9]
    =================================
    0x16c0: v16c0 = EQ v16b4, v169c(0x0)
    0x16c1: v16c1(0x16c9) = CONST 
    0x16c4: JUMPI v16c1(0x16c9), v16c0

    Begin block 0x16c5
    prev=[0x16bf], succ=[]
    =================================
    0x16c5: v16c5(0x0) = CONST 
    0x16c8: REVERT v16c5(0x0), v16c5(0x0)

    Begin block 0x16c9
    prev=[0x16bf], succ=[0x16d5, 0x16d9]
    =================================
    0x16ca: v16ca(0x2) = CONST 
    0x16cd: v16cd = ADD v16aa, v16ca(0x2)
    0x16ce: v16ce = SLOAD v16cd
    0x16cf: v16cf = CALLVALUE 
    0x16d0: v16d0 = EQ v16cf, v16ce
    0x16d1: v16d1(0x16d9) = CONST 
    0x16d4: JUMPI v16d1(0x16d9), v16d0

    Begin block 0x16d5
    prev=[0x16c9], succ=[]
    =================================
    0x16d5: v16d5(0x0) = CONST 
    0x16d8: REVERT v16d5(0x0), v16d5(0x0)

    Begin block 0x16d9
    prev=[0x16c9], succ=[0x16ef, 0x16ff]
    =================================
    0x16da: v16da(0x1) = CONST 
    0x16dd: v16dd = ADD v16aa, v16da(0x1)
    0x16de: v16de = SLOAD v16dd
    0x16df: v16df(0x1) = CONST 
    0x16e1: v16e1(0xa0) = CONST 
    0x16e3: v16e3(0x2) = CONST 
    0x16e5: v16e5(0x10000000000000000000000000000000000000000) = EXP v16e3(0x2), v16e1(0xa0)
    0x16e6: v16e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16e5(0x10000000000000000000000000000000000000000), v16df(0x1)
    0x16e7: v16e7 = AND v16e6(0xffffffffffffffffffffffffffffffffffffffff), v16de
    0x16e8: v16e8 = CALLER 
    0x16e9: v16e9 = EQ v16e8, v16e7
    0x16eb: v16eb(0x16ff) = CONST 
    0x16ee: JUMPI v16eb(0x16ff), v16e9

    Begin block 0x16ef
    prev=[0x16d9], succ=[0x16ff]
    =================================
    0x16f0: v16f0(0x1) = CONST 
    0x16f3: v16f3 = ADD v16aa, v16f0(0x1)
    0x16f4: v16f4 = SLOAD v16f3
    0x16f5: v16f5(0x1) = CONST 
    0x16f7: v16f7(0xa0) = CONST 
    0x16f9: v16f9(0x2) = CONST 
    0x16fb: v16fb(0x10000000000000000000000000000000000000000) = EXP v16f9(0x2), v16f7(0xa0)
    0x16fc: v16fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16fb(0x10000000000000000000000000000000000000000), v16f5(0x1)
    0x16fd: v16fd = AND v16fc(0xffffffffffffffffffffffffffffffffffffffff), v16f4
    0x16fe: v16fe = ISZERO v16fd
    0xb826: vb826(0x16ff) = CONST 
    0xb846: JUMP vb826(0x16ff)

    Begin block 0x16ff
    prev=[0x16d9, 0x16ef], succ=[0x1706, 0x170a]
    =================================
    0x16ff_0x0: v16ff_0 = PHI v16e9, v16fe
    0x1700: v1700 = ISZERO v16ff_0
    0x1701: v1701 = ISZERO v1700
    0x1702: v1702(0x170a) = CONST 
    0x1705: JUMPI v1702(0x170a), v1701

    Begin block 0x1706
    prev=[0x16ff], succ=[]
    =================================
    0x1706: v1706(0x0) = CONST 
    0x1709: REVERT v1706(0x0), v1706(0x0)

    Begin block 0x170a
    prev=[0x16ff], succ=[0x19e07]
    =================================
    0x170b: v170b(0x5) = CONST 
    0x170e: v170e = ADD v16aa, v170b(0x5)
    0x1710: v1710 = SLOAD v170e
    0x1711: v1711(0xff) = CONST 
    0x1713: v1713(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1711(0xff)
    0x1714: v1714 = AND v1713(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1710
    0x1715: v1715(0x2) = CONST 
    0x1717: v1717 = OR v1715(0x2), v1714
    0x1719: SSTORE v170e, v1717
    0x171a: v171a(0x1) = CONST 
    0x171d: v171d = ADD v16aa, v171a(0x1)
    0x171f: v171f = SLOAD v171d
    0x1720: v1720 = CALLER 
    0x1721: v1721(0x1) = CONST 
    0x1723: v1723(0xa0) = CONST 
    0x1725: v1725(0x2) = CONST 
    0x1727: v1727(0x10000000000000000000000000000000000000000) = EXP v1725(0x2), v1723(0xa0)
    0x1728: v1728(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1727(0x10000000000000000000000000000000000000000), v1721(0x1)
    0x1729: v1729(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1728(0xffffffffffffffffffffffffffffffffffffffff)
    0x172c: v172c = AND v171f, v1729(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x172e: v172e = OR v1720, v172c
    0x1731: SSTORE v171d, v172e
    0x1732: v1732 = NUMBER 
    0x1733: v1733(0x3) = CONST 
    0x1736: v1736 = ADD v16aa, v1733(0x3)
    0x1737: SSTORE v1736, v1732
    0x1738: v1738(0x40) = CONST 
    0x173b: v173b = MLOAD v1738(0x40)
    0x173e: MSTORE v173b, v5c9
    0x1740: v1740 = MLOAD v1738(0x40)
    0x1741: v1741(0x8c0e4b140efc5c0284e63b4ea6428fd6b3fcd087e6bc50b31cba70c5dae8c6d8) = CONST 
    0x1763: v1763(0x20) = CONST 
    0x1768: v1768 = SUB v173b, v1740
    0x1769: v1769 = ADD v1768, v1763(0x20)
    0x176b: LOG2 v1740, v1769, v1741(0x8c0e4b140efc5c0284e63b4ea6428fd6b3fcd087e6bc50b31cba70c5dae8c6d8), v1720
    0x176e: JUMP v5c4(0x19e07)

    Begin block 0x19e07
    prev=[0x170a], succ=[]
    =================================
    0x19e08: STOP 

}

function withdrawRefAddr()() public {
    Begin block 0x5ce
    prev=[], succ=[0x5d6, 0x5da]
    =================================
    0x5cf: v5cf = CALLVALUE 
    0x5d1: v5d1 = ISZERO v5cf
    0x5d2: v5d2(0x5da) = CONST 
    0x5d5: JUMPI v5d2(0x5da), v5d1

    Begin block 0x5d6
    prev=[0x5ce], succ=[]
    =================================
    0x5d6: v5d6(0x0) = CONST 
    0x5d9: REVERT v5d6(0x0), v5d6(0x0)

    Begin block 0x5da
    prev=[0x5ce], succ=[0x19e28]
    =================================
    0x5dc: v5dc(0x19e28) = CONST 
    0x5df: v5df(0x176f) = CONST 
    0x5e2: v5e2_0 = CALLPRIVATE v5df(0x176f), v5dc(0x19e28)

    Begin block 0x19e28
    prev=[0x5da], succ=[]
    =================================
    0x19e29: v19e29(0x40) = CONST 
    0x19e2c: v19e2c = MLOAD v19e29(0x40)
    0x19e2e: v19e2e = ISZERO v5e2_0
    0x19e2f: v19e2f = ISZERO v19e2e
    0x19e31: MSTORE v19e2c, v19e2f
    0x19e32: v19e32 = MLOAD v19e29(0x40)
    0x19e36: v19e36 = SUB v19e2c, v19e32
    0x19e37: v19e37(0x20) = CONST 
    0x19e39: v19e39 = ADD v19e37(0x20), v19e36
    0x19e3b: RETURN v19e32, v19e39

}

function fee()() public {
    Begin block 0x5e3
    prev=[], succ=[0x5eb, 0x5ef]
    =================================
    0x5e4: v5e4 = CALLVALUE 
    0x5e6: v5e6 = ISZERO v5e4
    0x5e7: v5e7(0x5ef) = CONST 
    0x5ea: JUMPI v5e7(0x5ef), v5e6

    Begin block 0x5eb
    prev=[0x5e3], succ=[]
    =================================
    0x5eb: v5eb(0x0) = CONST 
    0x5ee: REVERT v5eb(0x0), v5eb(0x0)

    Begin block 0x5ef
    prev=[0x5e3], succ=[0x17ce]
    =================================
    0x5f1: v5f1(0x19e5b) = CONST 
    0x5f4: v5f4(0x17ce) = CONST 
    0x5f7: JUMP v5f4(0x17ce)

    Begin block 0x17ce
    prev=[0x5ef], succ=[0x19e5b]
    =================================
    0x17cf: v17cf(0x4) = CONST 
    0x17d1: v17d1 = SLOAD v17cf(0x4)
    0x17d3: JUMP v5f1(0x19e5b)

    Begin block 0x19e5b
    prev=[0x17ce], succ=[]
    =================================
    0x19e5c: v19e5c(0x40) = CONST 
    0x19e5f: v19e5f = MLOAD v19e5c(0x40)
    0x19e62: MSTORE v19e5f, v17d1
    0x19e63: v19e63 = MLOAD v19e5c(0x40)
    0x19e67: v19e67 = SUB v19e5f, v19e63
    0x19e68: v19e68(0x20) = CONST 
    0x19e6a: v19e6a = ADD v19e68(0x20), v19e67
    0x19e6c: RETURN v19e63, v19e6a

}

function CreateDuel(address,int256)() public {
    Begin block 0x5f8
    prev=[], succ=[0x17d4]
    =================================
    0x5f9: v5f9(0x19e8c) = CONST 
    0x5fc: v5fc(0x1) = CONST 
    0x5fe: v5fe(0xa0) = CONST 
    0x600: v600(0x2) = CONST 
    0x602: v602(0x10000000000000000000000000000000000000000) = EXP v600(0x2), v5fe(0xa0)
    0x603: v603(0xffffffffffffffffffffffffffffffffffffffff) = SUB v602(0x10000000000000000000000000000000000000000), v5fc(0x1)
    0x604: v604(0x4) = CONST 
    0x606: v606 = CALLDATALOAD v604(0x4)
    0x607: v607 = AND v606, v603(0xffffffffffffffffffffffffffffffffffffffff)
    0x608: v608(0x24) = CONST 
    0x60a: v60a = CALLDATALOAD v608(0x24)
    0x60b: v60b(0x17d4) = CONST 
    0x60e: JUMP v60b(0x17d4)

    Begin block 0x17d4
    prev=[0x5f8], succ=[0x17e1, 0x17e8]
    =================================
    0x17d5: v17d5(0x8) = CONST 
    0x17d7: v17d7 = SLOAD v17d5(0x8)
    0x17d8: v17d8 = CALLVALUE 
    0x17d9: v17d9 = LT v17d8, v17d7
    0x17da: v17da = ISZERO v17d9
    0x17dc: v17dc = ISZERO v17da
    0x17dd: v17dd(0x17e8) = CONST 
    0x17e0: JUMPI v17dd(0x17e8), v17dc

    Begin block 0x17e1
    prev=[0x17d4], succ=[0x17e8]
    =================================
    0x17e2: v17e2(0x9) = CONST 
    0x17e4: v17e4 = SLOAD v17e2(0x9)
    0x17e5: v17e5 = CALLVALUE 
    0x17e6: v17e6 = GT v17e5, v17e4
    0x17e7: v17e7 = ISZERO v17e6
    0xc226: vc226(0x17e8) = CONST 
    0xc246: JUMP vc226(0x17e8)

    Begin block 0x17e8
    prev=[0x17d4, 0x17e1], succ=[0x17ef, 0x17f3]
    =================================
    0x17e8_0x0: v17e8_0 = PHI v17da, v17e7
    0x17e9: v17e9 = ISZERO v17e8_0
    0x17ea: v17ea = ISZERO v17e9
    0x17eb: v17eb(0x17f3) = CONST 
    0x17ee: JUMPI v17eb(0x17f3), v17ea

    Begin block 0x17ef
    prev=[0x17e8], succ=[]
    =================================
    0x17ef: v17ef(0x0) = CONST 
    0x17f2: REVERT v17ef(0x0), v17ef(0x0)

    Begin block 0x17f3
    prev=[0x17e8], succ=[0x1812, 0x1816]
    =================================
    0x17f4: v17f4(0x0) = CONST 
    0x17f8: MSTORE v17f4(0x0), v60a
    0x17f9: v17f9(0xd) = CONST 
    0x17fb: v17fb(0x20) = CONST 
    0x17fd: MSTORE v17fb(0x20), v17f9(0xd)
    0x17fe: v17fe(0x40) = CONST 
    0x1801: v1801 = SHA3 v17f4(0x0), v17fe(0x40)
    0x1802: v1802 = SLOAD v1801
    0x1803: v1803(0x1) = CONST 
    0x1805: v1805(0xa0) = CONST 
    0x1807: v1807(0x2) = CONST 
    0x1809: v1809(0x10000000000000000000000000000000000000000) = EXP v1807(0x2), v1805(0xa0)
    0x180a: v180a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1809(0x10000000000000000000000000000000000000000), v1803(0x1)
    0x180b: v180b = AND v180a(0xffffffffffffffffffffffffffffffffffffffff), v1802
    0x180c: v180c = ISZERO v180b
    0x180d: v180d = ISZERO v180c
    0x180e: v180e(0x1816) = CONST 
    0x1811: JUMPI v180e(0x1816), v180d

    Begin block 0x1812
    prev=[0x17f3], succ=[]
    =================================
    0x1812: v1812(0x0) = CONST 
    0x1815: REVERT v1812(0x0), v1812(0x0)

    Begin block 0x1816
    prev=[0x17f3], succ=[0x1861, 0x1862]
    =================================
    0x1817: v1817(0xc) = CONST 
    0x1819: v1819(0xc0) = CONST 
    0x181b: v181b(0x40) = CONST 
    0x181d: v181d = MLOAD v181b(0x40)
    0x1820: v1820 = ADD v181d, v1819(0xc0)
    0x1821: v1821(0x40) = CONST 
    0x1823: MSTORE v1821(0x40), v1820
    0x1825: v1825 = CALLER 
    0x1826: v1826(0x1) = CONST 
    0x1828: v1828(0xa0) = CONST 
    0x182a: v182a(0x2) = CONST 
    0x182c: v182c(0x10000000000000000000000000000000000000000) = EXP v182a(0x2), v1828(0xa0)
    0x182d: v182d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v182c(0x10000000000000000000000000000000000000000), v1826(0x1)
    0x182e: v182e = AND v182d(0xffffffffffffffffffffffffffffffffffffffff), v1825
    0x1830: MSTORE v181d, v182e
    0x1831: v1831(0x20) = CONST 
    0x1833: v1833 = ADD v1831(0x20), v181d
    0x1835: v1835(0x1) = CONST 
    0x1837: v1837(0xa0) = CONST 
    0x1839: v1839(0x2) = CONST 
    0x183b: v183b(0x10000000000000000000000000000000000000000) = EXP v1839(0x2), v1837(0xa0)
    0x183c: v183c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v183b(0x10000000000000000000000000000000000000000), v1835(0x1)
    0x183d: v183d = AND v183c(0xffffffffffffffffffffffffffffffffffffffff), v607
    0x183f: MSTORE v1833, v183d
    0x1840: v1840(0x20) = CONST 
    0x1842: v1842 = ADD v1840(0x20), v1833
    0x1843: v1843 = CALLVALUE 
    0x1845: MSTORE v1842, v1843
    0x1846: v1846(0x20) = CONST 
    0x1848: v1848 = ADD v1846(0x20), v1842
    0x1849: v1849(0x0) = CONST 
    0x184c: MSTORE v1848, v1849(0x0)
    0x184d: v184d(0x20) = CONST 
    0x184f: v184f = ADD v184d(0x20), v1848
    0x1852: MSTORE v184f, v60a
    0x1853: v1853(0x20) = CONST 
    0x1855: v1855 = ADD v1853(0x20), v184f
    0x1856: v1856(0x0) = CONST 
    0x1858: v1858(0x3) = CONST 
    0x185b: v185b(0x0) = GT v1856(0x0), v1858(0x3)
    0x185c: v185c(0x1) = ISZERO v185b(0x0)
    0x185d: v185d(0x1862) = CONST 
    0x1860: JUMPI v185d(0x1862), v185c(0x1)

    Begin block 0x1861
    prev=[0x1816], succ=[]
    =================================
    0x1861: THROW 

    Begin block 0x1862
    prev=[0x1816], succ=[0x18f4, 0x18f5]
    =================================
    0x1864: MSTORE v1855, v1856(0x0)
    0x1866: v1866 = SLOAD v1817(0xc)
    0x1867: v1867(0x1) = CONST 
    0x186b: v186b = ADD v1866, v1867(0x1)
    0x186e: SSTORE v1817(0xc), v186b
    0x186f: v186f(0x0) = CONST 
    0x1873: MSTORE v186f(0x0), v1817(0xc)
    0x1874: v1874(0x20) = CONST 
    0x1879: v1879 = SHA3 v186f(0x0), v1874(0x20)
    0x187b: v187b = MLOAD v181d
    0x187c: v187c(0x6) = CONST 
    0x1880: v1880 = MUL v1866, v187c(0x6)
    0x1881: v1881 = ADD v1880, v1879
    0x1883: v1883 = SLOAD v1881
    0x1884: v1884(0x1) = CONST 
    0x1886: v1886(0xa0) = CONST 
    0x1888: v1888(0x2) = CONST 
    0x188a: v188a(0x10000000000000000000000000000000000000000) = EXP v1888(0x2), v1886(0xa0)
    0x188b: v188b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v188a(0x10000000000000000000000000000000000000000), v1884(0x1)
    0x188c: v188c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v188b(0xffffffffffffffffffffffffffffffffffffffff)
    0x188f: v188f = AND v188c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1883
    0x1890: v1890(0x1) = CONST 
    0x1892: v1892(0xa0) = CONST 
    0x1894: v1894(0x2) = CONST 
    0x1896: v1896(0x10000000000000000000000000000000000000000) = EXP v1894(0x2), v1892(0xa0)
    0x1897: v1897(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1896(0x10000000000000000000000000000000000000000), v1890(0x1)
    0x189a: v189a = AND v1897(0xffffffffffffffffffffffffffffffffffffffff), v187b
    0x189b: v189b = OR v189a, v188f
    0x189d: SSTORE v1881, v189b
    0x18a0: v18a0 = ADD v181d, v1874(0x20)
    0x18a1: v18a1 = MLOAD v18a0
    0x18a4: v18a4 = ADD v1867(0x1), v1881
    0x18a6: v18a6 = SLOAD v18a4
    0x18a9: v18a9 = AND v188c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v18a6
    0x18ab: v18ab = AND v1897(0xffffffffffffffffffffffffffffffffffffffff), v18a1
    0x18af: v18af = OR v18ab, v18a9
    0x18b2: SSTORE v18a4, v18af
    0x18b3: v18b3(0x40) = CONST 
    0x18b6: v18b6 = ADD v181d, v18b3(0x40)
    0x18b7: v18b7 = MLOAD v18b6
    0x18b8: v18b8(0x2) = CONST 
    0x18bb: v18bb = ADD v1881, v18b8(0x2)
    0x18bc: SSTORE v18bb, v18b7
    0x18bd: v18bd(0x60) = CONST 
    0x18c0: v18c0 = ADD v181d, v18bd(0x60)
    0x18c1: v18c1 = MLOAD v18c0
    0x18c2: v18c2(0x3) = CONST 
    0x18c6: v18c6 = ADD v1881, v18c2(0x3)
    0x18ca: SSTORE v18c6, v18c1
    0x18cb: v18cb(0x80) = CONST 
    0x18ce: v18ce = ADD v181d, v18cb(0x80)
    0x18cf: v18cf = MLOAD v18ce
    0x18d0: v18d0(0x4) = CONST 
    0x18d3: v18d3 = ADD v1881, v18d0(0x4)
    0x18d4: SSTORE v18d3, v18cf
    0x18d5: v18d5(0xa0) = CONST 
    0x18d8: v18d8 = ADD v181d, v18d5(0xa0)
    0x18d9: v18d9 = MLOAD v18d8
    0x18da: v18da(0x5) = CONST 
    0x18dd: v18dd = ADD v1881, v18da(0x5)
    0x18df: v18df = SLOAD v18dd
    0x18e4: v18e4(0xff) = CONST 
    0x18e6: v18e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v18e4(0xff)
    0x18e9: v18e9 = AND v18df, v18e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00)
    0x18ee: v18ee = GT v18d9, v18c2(0x3)
    0x18ef: v18ef = ISZERO v18ee
    0x18f0: v18f0(0x18f5) = CONST 
    0x18f3: JUMPI v18f0(0x18f5), v18ef

    Begin block 0x18f4
    prev=[0x1862], succ=[]
    =================================
    0x18f4: THROW 

    Begin block 0x18f5
    prev=[0x1862], succ=[0x19e8c]
    =================================
    0x18f6: v18f6 = MUL v18d9, v1867(0x1)
    0x18f7: v18f7 = OR v18f6, v18e9
    0x18f9: SSTORE v18dd, v18f7
    0x18fc: v18fc(0xc) = CONST 
    0x18fe: v18fe = SLOAD v18fc(0xc)
    0x18ff: v18ff(0x40) = CONST 
    0x1902: v1902 = MLOAD v18ff(0x40)
    0x1903: v1903(0x0) = CONST 
    0x1905: v1905(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1903(0x0)
    0x1908: v1908 = ADD v18fe, v1905(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x190a: MSTORE v1902, v1908
    0x190b: v190b = CALLVALUE 
    0x190c: v190c(0x20) = CONST 
    0x190f: v190f = ADD v1902, v190c(0x20)
    0x1910: MSTORE v190f, v190b
    0x1913: v1913 = ADD v18ff(0x40), v1902
    0x1916: MSTORE v1913, v60a
    0x1917: v1917 = MLOAD v18ff(0x40)
    0x1918: v1918(0x1) = CONST 
    0x191a: v191a(0xa0) = CONST 
    0x191c: v191c(0x2) = CONST 
    0x191e: v191e(0x10000000000000000000000000000000000000000) = EXP v191c(0x2), v191a(0xa0)
    0x191f: v191f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v191e(0x10000000000000000000000000000000000000000), v1918(0x1)
    0x1921: v1921 = AND v607, v191f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1924: v1924 = CALLER 
    0x1927: v1927(0x46a689ee52909ed7653c99df1bd17d87c723e0774623c64d69fb2cc15f48e2ac) = CONST 
    0x194b: v194b = SUB v1902, v1917
    0x194c: v194c(0x60) = CONST 
    0x194e: v194e = ADD v194c(0x60), v194b
    0x1950: LOG3 v1917, v194e, v1927(0x46a689ee52909ed7653c99df1bd17d87c723e0774623c64d69fb2cc15f48e2ac), v1924, v1921
    0x1953: JUMP v5f9(0x19e8c)

    Begin block 0x19e8c
    prev=[0x18f5], succ=[]
    =================================
    0x19e8d: STOP 

}

function period()() public {
    Begin block 0x60f
    prev=[], succ=[0x617, 0x61b]
    =================================
    0x610: v610 = CALLVALUE 
    0x612: v612 = ISZERO v610
    0x613: v613(0x61b) = CONST 
    0x616: JUMPI v613(0x61b), v612

    Begin block 0x617
    prev=[0x60f], succ=[]
    =================================
    0x617: v617(0x0) = CONST 
    0x61a: REVERT v617(0x0), v617(0x0)

    Begin block 0x61b
    prev=[0x60f], succ=[0x1954]
    =================================
    0x61d: v61d(0x19ead) = CONST 
    0x620: v620(0x1954) = CONST 
    0x623: JUMP v620(0x1954)

    Begin block 0x1954
    prev=[0x61b], succ=[0x19ead]
    =================================
    0x1955: v1955(0xb) = CONST 
    0x1957: v1957 = SLOAD v1955(0xb)
    0x1959: JUMP v61d(0x19ead)

    Begin block 0x19ead
    prev=[0x1954], succ=[]
    =================================
    0x19eae: v19eae(0x40) = CONST 
    0x19eb1: v19eb1 = MLOAD v19eae(0x40)
    0x19eb4: MSTORE v19eb1, v1957
    0x19eb5: v19eb5 = MLOAD v19eae(0x40)
    0x19eb9: v19eb9 = SUB v19eb1, v19eb5
    0x19eba: v19eba(0x20) = CONST 
    0x19ebc: v19ebc = ADD v19eba(0x20), v19eb9
    0x19ebe: RETURN v19eb5, v19ebc

}

function transferOwnership(address)() public {
    Begin block 0x624
    prev=[], succ=[0x62c, 0x630]
    =================================
    0x625: v625 = CALLVALUE 
    0x627: v627 = ISZERO v625
    0x628: v628(0x630) = CONST 
    0x62b: JUMPI v628(0x630), v627

    Begin block 0x62c
    prev=[0x624], succ=[]
    =================================
    0x62c: v62c(0x0) = CONST 
    0x62f: REVERT v62c(0x0), v62c(0x0)

    Begin block 0x630
    prev=[0x624], succ=[0x195a]
    =================================
    0x632: v632(0x19ede) = CONST 
    0x635: v635(0x1) = CONST 
    0x637: v637(0xa0) = CONST 
    0x639: v639(0x2) = CONST 
    0x63b: v63b(0x10000000000000000000000000000000000000000) = EXP v639(0x2), v637(0xa0)
    0x63c: v63c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63b(0x10000000000000000000000000000000000000000), v635(0x1)
    0x63d: v63d(0x4) = CONST 
    0x63f: v63f = CALLDATALOAD v63d(0x4)
    0x640: v640 = AND v63f, v63c(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0x195a) = CONST 
    0x644: JUMP v641(0x195a)

    Begin block 0x195a
    prev=[0x630], succ=[0x196d, 0x196e]
    =================================
    0x195b: v195b(0x0) = CONST 
    0x195d: v195d = SLOAD v195b(0x0)
    0x195e: v195e(0x1) = CONST 
    0x1960: v1960(0xa0) = CONST 
    0x1962: v1962(0x2) = CONST 
    0x1964: v1964(0x10000000000000000000000000000000000000000) = EXP v1962(0x2), v1960(0xa0)
    0x1965: v1965(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1964(0x10000000000000000000000000000000000000000), v195e(0x1)
    0x1966: v1966 = AND v1965(0xffffffffffffffffffffffffffffffffffffffff), v195d
    0x1967: v1967 = CALLER 
    0x1968: v1968 = EQ v1967, v1966
    0x1969: v1969(0x196e) = CONST 
    0x196c: JUMPI v1969(0x196e), v1968

    Begin block 0x196d
    prev=[0x195a], succ=[]
    =================================
    0x196d: THROW 

    Begin block 0x196e
    prev=[0x195a], succ=[0x197f, 0x1980]
    =================================
    0x196f: v196f(0x1) = CONST 
    0x1971: v1971(0xa0) = CONST 
    0x1973: v1973(0x2) = CONST 
    0x1975: v1975(0x10000000000000000000000000000000000000000) = EXP v1973(0x2), v1971(0xa0)
    0x1976: v1976(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1975(0x10000000000000000000000000000000000000000), v196f(0x1)
    0x1978: v1978 = AND v640, v1976(0xffffffffffffffffffffffffffffffffffffffff)
    0x1979: v1979 = ISZERO v1978
    0x197a: v197a = ISZERO v1979
    0x197b: v197b(0x1980) = CONST 
    0x197e: JUMPI v197b(0x1980), v197a

    Begin block 0x197f
    prev=[0x196e], succ=[]
    =================================
    0x197f: THROW 

    Begin block 0x1980
    prev=[0x196e], succ=[0x19ede]
    =================================
    0x1981: v1981(0x1) = CONST 
    0x1984: v1984 = SLOAD v1981(0x1)
    0x1985: v1985(0x1) = CONST 
    0x1987: v1987(0xa0) = CONST 
    0x1989: v1989(0x2) = CONST 
    0x198b: v198b(0x10000000000000000000000000000000000000000) = EXP v1989(0x2), v1987(0xa0)
    0x198c: v198c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v198b(0x10000000000000000000000000000000000000000), v1985(0x1)
    0x198d: v198d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v198c(0xffffffffffffffffffffffffffffffffffffffff)
    0x198e: v198e = AND v198d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1984
    0x198f: v198f(0x1) = CONST 
    0x1991: v1991(0xa0) = CONST 
    0x1993: v1993(0x2) = CONST 
    0x1995: v1995(0x10000000000000000000000000000000000000000) = EXP v1993(0x2), v1991(0xa0)
    0x1996: v1996(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1995(0x10000000000000000000000000000000000000000), v198f(0x1)
    0x199a: v199a = AND v1996(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x199e: v199e = OR v199a, v198e
    0x19a0: SSTORE v1981(0x1), v199e
    0x19a1: JUMP v632(0x19ede)

    Begin block 0x19ede
    prev=[0x1980], succ=[]
    =================================
    0x19edf: STOP 

}

function setStart(uint256)() public {
    Begin block 0x645
    prev=[], succ=[0x64d, 0x651]
    =================================
    0x646: v646 = CALLVALUE 
    0x648: v648 = ISZERO v646
    0x649: v649(0x651) = CONST 
    0x64c: JUMPI v649(0x651), v648

    Begin block 0x64d
    prev=[0x645], succ=[]
    =================================
    0x64d: v64d(0x0) = CONST 
    0x650: REVERT v64d(0x0), v64d(0x0)

    Begin block 0x651
    prev=[0x645], succ=[0x19a2]
    =================================
    0x653: v653(0x19eff) = CONST 
    0x656: v656(0x4) = CONST 
    0x658: v658 = CALLDATALOAD v656(0x4)
    0x659: v659(0x19a2) = CONST 
    0x65c: JUMP v659(0x19a2)

    Begin block 0x19a2
    prev=[0x651], succ=[0x19b5, 0x19b6]
    =================================
    0x19a3: v19a3(0x0) = CONST 
    0x19a5: v19a5 = SLOAD v19a3(0x0)
    0x19a6: v19a6(0x1) = CONST 
    0x19a8: v19a8(0xa0) = CONST 
    0x19aa: v19aa(0x2) = CONST 
    0x19ac: v19ac(0x10000000000000000000000000000000000000000) = EXP v19aa(0x2), v19a8(0xa0)
    0x19ad: v19ad(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19ac(0x10000000000000000000000000000000000000000), v19a6(0x1)
    0x19ae: v19ae = AND v19ad(0xffffffffffffffffffffffffffffffffffffffff), v19a5
    0x19af: v19af = CALLER 
    0x19b0: v19b0 = EQ v19af, v19ae
    0x19b1: v19b1(0x19b6) = CONST 
    0x19b4: JUMPI v19b1(0x19b6), v19b0

    Begin block 0x19b5
    prev=[0x19a2], succ=[]
    =================================
    0x19b5: THROW 

    Begin block 0x19b6
    prev=[0x19a2], succ=[0x19eff]
    =================================
    0x19b7: v19b7(0xa) = CONST 
    0x19b9: SSTORE v19b7(0xa), v658
    0x19ba: JUMP v653(0x19eff)

    Begin block 0x19eff
    prev=[0x19b6], succ=[]
    =================================
    0x19f00: STOP 

}

function min()() public {
    Begin block 0x65d
    prev=[], succ=[0x665, 0x669]
    =================================
    0x65e: v65e = CALLVALUE 
    0x660: v660 = ISZERO v65e
    0x661: v661(0x669) = CONST 
    0x664: JUMPI v661(0x669), v660

    Begin block 0x665
    prev=[0x65d], succ=[]
    =================================
    0x665: v665(0x0) = CONST 
    0x668: REVERT v665(0x0), v665(0x0)

    Begin block 0x669
    prev=[0x65d], succ=[0x19bb]
    =================================
    0x66b: v66b(0x19f20) = CONST 
    0x66e: v66e(0x19bb) = CONST 
    0x671: JUMP v66e(0x19bb)

    Begin block 0x19bb
    prev=[0x669], succ=[0x19f20]
    =================================
    0x19bc: v19bc(0x8) = CONST 
    0x19be: v19be = SLOAD v19bc(0x8)
    0x19c0: JUMP v66b(0x19f20)

    Begin block 0x19f20
    prev=[0x19bb], succ=[]
    =================================
    0x19f21: v19f21(0x40) = CONST 
    0x19f24: v19f24 = MLOAD v19f21(0x40)
    0x19f27: MSTORE v19f24, v19be
    0x19f28: v19f28 = MLOAD v19f21(0x40)
    0x19f2c: v19f2c = SUB v19f24, v19f28
    0x19f2d: v19f2d(0x20) = CONST 
    0x19f2f: v19f2f = ADD v19f2d(0x20), v19f2c
    0x19f31: RETURN v19f28, v19f2f

}

function updateAgent(address,bool)() public {
    Begin block 0x672
    prev=[], succ=[0x67a, 0x67e]
    =================================
    0x673: v673 = CALLVALUE 
    0x675: v675 = ISZERO v673
    0x676: v676(0x67e) = CONST 
    0x679: JUMPI v676(0x67e), v675

    Begin block 0x67a
    prev=[0x672], succ=[]
    =================================
    0x67a: v67a(0x0) = CONST 
    0x67d: REVERT v67a(0x0), v67a(0x0)

    Begin block 0x67e
    prev=[0x672], succ=[0x19c1]
    =================================
    0x680: v680(0x19f51) = CONST 
    0x683: v683(0x1) = CONST 
    0x685: v685(0xa0) = CONST 
    0x687: v687(0x2) = CONST 
    0x689: v689(0x10000000000000000000000000000000000000000) = EXP v687(0x2), v685(0xa0)
    0x68a: v68a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v689(0x10000000000000000000000000000000000000000), v683(0x1)
    0x68b: v68b(0x4) = CONST 
    0x68d: v68d = CALLDATALOAD v68b(0x4)
    0x68e: v68e = AND v68d, v68a(0xffffffffffffffffffffffffffffffffffffffff)
    0x68f: v68f(0x24) = CONST 
    0x691: v691 = CALLDATALOAD v68f(0x24)
    0x692: v692 = ISZERO v691
    0x693: v693 = ISZERO v692
    0x694: v694(0x19c1) = CONST 
    0x697: JUMP v694(0x19c1)

    Begin block 0x19c1
    prev=[0x67e], succ=[0x19d4, 0x19d5]
    =================================
    0x19c2: v19c2(0x0) = CONST 
    0x19c4: v19c4 = SLOAD v19c2(0x0)
    0x19c5: v19c5(0x1) = CONST 
    0x19c7: v19c7(0xa0) = CONST 
    0x19c9: v19c9(0x2) = CONST 
    0x19cb: v19cb(0x10000000000000000000000000000000000000000) = EXP v19c9(0x2), v19c7(0xa0)
    0x19cc: v19cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19cb(0x10000000000000000000000000000000000000000), v19c5(0x1)
    0x19cd: v19cd = AND v19cc(0xffffffffffffffffffffffffffffffffffffffff), v19c4
    0x19ce: v19ce = CALLER 
    0x19cf: v19cf = EQ v19ce, v19cd
    0x19d0: v19d0(0x19d5) = CONST 
    0x19d3: JUMPI v19d0(0x19d5), v19cf

    Begin block 0x19d4
    prev=[0x19c1], succ=[]
    =================================
    0x19d4: THROW 

    Begin block 0x19d5
    prev=[0x19c1], succ=[0x19e6, 0x19e7]
    =================================
    0x19d6: v19d6(0x1) = CONST 
    0x19d8: v19d8(0xa0) = CONST 
    0x19da: v19da(0x2) = CONST 
    0x19dc: v19dc(0x10000000000000000000000000000000000000000) = EXP v19da(0x2), v19d8(0xa0)
    0x19dd: v19dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19dc(0x10000000000000000000000000000000000000000), v19d6(0x1)
    0x19df: v19df = AND v68e, v19dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x19e0: v19e0 = ISZERO v19df
    0x19e1: v19e1 = ISZERO v19e0
    0x19e2: v19e2(0x19e7) = CONST 
    0x19e5: JUMPI v19e2(0x19e7), v19e1

    Begin block 0x19e6
    prev=[0x19d5], succ=[]
    =================================
    0x19e6: THROW 

    Begin block 0x19e7
    prev=[0x19d5], succ=[0x19f51]
    =================================
    0x19e8: v19e8(0x1) = CONST 
    0x19ea: v19ea(0xa0) = CONST 
    0x19ec: v19ec(0x2) = CONST 
    0x19ee: v19ee(0x10000000000000000000000000000000000000000) = EXP v19ec(0x2), v19ea(0xa0)
    0x19ef: v19ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19ee(0x10000000000000000000000000000000000000000), v19e8(0x1)
    0x19f1: v19f1 = AND v68e, v19ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x19f2: v19f2(0x0) = CONST 
    0x19f6: MSTORE v19f2(0x0), v19f1
    0x19f7: v19f7(0x3) = CONST 
    0x19f9: v19f9(0x20) = CONST 
    0x19fd: MSTORE v19f9(0x20), v19f7(0x3)
    0x19fe: v19fe(0x40) = CONST 
    0x1a03: v1a03 = SHA3 v19f2(0x0), v19fe(0x40)
    0x1a05: v1a05 = SLOAD v1a03
    0x1a06: v1a06(0xff) = CONST 
    0x1a08: v1a08(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1a06(0xff)
    0x1a09: v1a09 = AND v1a08(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1a05
    0x1a0b: v1a0b = ISZERO v693
    0x1a0c: v1a0c = ISZERO v1a0b
    0x1a0f: v1a0f = OR v1a0c, v1a09
    0x1a12: SSTORE v1a03, v1a0f
    0x1a14: v1a14 = MLOAD v19fe(0x40)
    0x1a17: MSTORE v1a14, v19f1
    0x1a1a: v1a1a = ADD v1a14, v19f9(0x20)
    0x1a1b: MSTORE v1a1a, v1a0c
    0x1a1d: v1a1d = MLOAD v19fe(0x40)
    0x1a1e: v1a1e(0xefdea550a3bf9a494aa4c9dc6131b82ddac18bde46375308e367bcd2dda4d5c9) = CONST 
    0x1a42: v1a42 = SUB v1a14, v1a1d
    0x1a45: v1a45 = ADD v19fe(0x40), v1a42
    0x1a47: LOG1 v1a1d, v1a45, v1a1e(0xefdea550a3bf9a494aa4c9dc6131b82ddac18bde46375308e367bcd2dda4d5c9)
    0x1a4a: JUMP v680(0x19f51)

    Begin block 0x19f51
    prev=[0x19e7], succ=[]
    =================================
    0x19f52: STOP 

}

function 0x751(v751arg0) private {
    Begin block 0x751
    prev=[], succ=[0x76b, 0x77d]
    =================================
    0x752: v752 = CALLER 
    0x753: v753(0x0) = CONST 
    0x757: MSTORE v753(0x0), v752
    0x758: v758(0x11) = CONST 
    0x75a: v75a(0x20) = CONST 
    0x75c: MSTORE v75a(0x20), v758(0x11)
    0x75d: v75d(0x40) = CONST 
    0x760: v760 = SHA3 v753(0x0), v75d(0x40)
    0x761: v761 = SLOAD v760
    0x765: v765 = LT v753(0x0), v761
    0x767: v767(0x77d) = CONST 
    0x76a: JUMPI v767(0x77d), v765

    Begin block 0x76b
    prev=[0x751], succ=[0x77d]
    =================================
    0x76c: v76c = CALLER 
    0x76d: v76d(0x0) = CONST 
    0x771: MSTORE v76d(0x0), v76c
    0x772: v772(0x10) = CONST 
    0x774: v774(0x20) = CONST 
    0x776: MSTORE v774(0x20), v772(0x10)
    0x777: v777(0x40) = CONST 
    0x77a: v77a = SHA3 v76d(0x0), v777(0x40)
    0x77b: v77b = SLOAD v77a
    0x77c: v77c = GT v77b, v76d(0x0)
    0x3626: v3626(0x77d) = CONST 
    0x3646: JUMP v3626(0x77d)

    Begin block 0x77d
    prev=[0x751, 0x76b], succ=[0x784, 0x788]
    =================================
    0x77d_0x0: v77d_0 = PHI v765, v77c
    0x77e: v77e = ISZERO v77d_0
    0x77f: v77f = ISZERO v77e
    0x780: v780(0x788) = CONST 
    0x783: JUMPI v780(0x788), v77f

    Begin block 0x784
    prev=[0x77d], succ=[]
    =================================
    0x784: v784(0x0) = CONST 
    0x787: REVERT v784(0x0), v784(0x0)

    Begin block 0x788
    prev=[0x77d], succ=[0x7ae]
    =================================
    0x789: v789 = CALLER 
    0x78a: v78a(0x0) = CONST 
    0x78e: MSTORE v78a(0x0), v789
    0x78f: v78f(0x11) = CONST 
    0x791: v791(0x20) = CONST 
    0x795: MSTORE v791(0x20), v78f(0x11)
    0x796: v796(0x40) = CONST 
    0x79a: v79a = SHA3 v78a(0x0), v796(0x40)
    0x79b: v79b = SLOAD v79a
    0x79c: v79c(0x10) = CONST 
    0x7a0: MSTORE v791(0x20), v79c(0x10)
    0x7a3: v7a3 = SHA3 v78a(0x0), v796(0x40)
    0x7a4: v7a4 = SLOAD v7a3
    0x7a5: v7a5(0x7ae) = CONST 
    0x7aa: v7aa(0x1a4b) = CONST 
    0x7ad: v7ad_0 = CALLPRIVATE v7aa(0x1a4b), v7a4, v79b, v7a5(0x7ae)

    Begin block 0x7ae
    prev=[0x788], succ=[0x7f2, 0x7fb0x751]
    =================================
    0x7af: v7af = CALLER 
    0x7b0: v7b0(0x0) = CONST 
    0x7b4: MSTORE v7b0(0x0), v7af
    0x7b5: v7b5(0x11) = CONST 
    0x7b7: v7b7(0x20) = CONST 
    0x7bb: MSTORE v7b7(0x20), v7b5(0x11)
    0x7bc: v7bc(0x40) = CONST 
    0x7c0: v7c0 = SHA3 v7b0(0x0), v7bc(0x40)
    0x7c3: SSTORE v7c0, v7b0(0x0)
    0x7c4: v7c4(0x10) = CONST 
    0x7c8: MSTORE v7b7(0x20), v7c4(0x10)
    0x7cb: v7cb = SHA3 v7b0(0x0), v7bc(0x40)
    0x7ce: SSTORE v7cb, v7b0(0x0)
    0x7cf: v7cf = MLOAD v7bc(0x40)
    0x7d6: v7d6 = ISZERO v7ad_0
    0x7d7: v7d7(0x8fc) = CONST 
    0x7da: v7da = MUL v7d7(0x8fc), v7d6
    0x7e5: v7e5 = CALL v7da, v7af, v7ad_0, v7cf, v7b0(0x0), v7cf, v7b0(0x0)
    0x7eb: v7eb = ISZERO v7e5
    0x7ed: v7ed = ISZERO v7eb
    0x7ee: v7ee(0x7fb) = CONST 
    0x7f1: JUMPI v7ee(0x7fb), v7ed

    Begin block 0x7f2
    prev=[0x7ae], succ=[]
    =================================
    0x7f2: v7f2 = RETURNDATASIZE 
    0x7f3: v7f3(0x0) = CONST 
    0x7f6: RETURNDATACOPY v7f3(0x0), v7f3(0x0), v7f2
    0x7f7: v7f7 = RETURNDATASIZE 
    0x7f8: v7f8(0x0) = CONST 
    0x7fa: REVERT v7f8(0x0), v7f7

    Begin block 0x7fb0x751
    prev=[0x7ae], succ=[]
    =================================
    0x7fd0x751: v7517fd(0x40) = CONST 
    0x8000x751: v751800 = MLOAD v7517fd(0x40)
    0x8030x751: MSTORE v751800, v7ad_0
    0x8040x751: v751804 = CALLER 
    0x8050x751: v751805(0x20) = CONST 
    0x8080x751: v751808 = ADD v751800, v751805(0x20)
    0x8090x751: MSTORE v751808, v751804
    0x80b0x751: v75180b = MLOAD v7517fd(0x40)
    0x80c0x751: v75180c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4) = CONST 
    0x8310x751: v751831 = SUB v751800, v75180b
    0x8340x751: v751834 = ADD v7517fd(0x40), v751831
    0x8360x751: LOG1 v75180b, v751834, v75180c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4)
    0x8370x751: v751837(0x1) = CONST 
    0x83d0x751: RETURNPRIVATE v751arg0, v751837(0x1)

}

function 0x83e(v83earg0) private {
    Begin block 0x83e
    prev=[], succ=[0x857, 0x85b]
    =================================
    0x83f: v83f = CALLER 
    0x840: v840(0x0) = CONST 
    0x844: MSTORE v840(0x0), v83f
    0x845: v845(0x10) = CONST 
    0x847: v847(0x20) = CONST 
    0x849: MSTORE v847(0x20), v845(0x10)
    0x84a: v84a(0x40) = CONST 
    0x84d: v84d = SHA3 v840(0x0), v84a(0x40)
    0x84e: v84e = SLOAD v84d
    0x852: v852 = LT v840(0x0), v84e
    0x853: v853(0x85b) = CONST 
    0x856: JUMPI v853(0x85b), v852

    Begin block 0x857
    prev=[0x83e], succ=[]
    =================================
    0x857: v857(0x0) = CONST 
    0x85a: REVERT v857(0x0), v857(0x0)

    Begin block 0x85b
    prev=[0x83e], succ=[0x894, 0x7fb0x83e]
    =================================
    0x85d: v85d = CALLER 
    0x85e: v85e(0x0) = CONST 
    0x862: MSTORE v85e(0x0), v85d
    0x863: v863(0x10) = CONST 
    0x865: v865(0x20) = CONST 
    0x867: MSTORE v865(0x20), v863(0x10)
    0x868: v868(0x40) = CONST 
    0x86c: v86c = SHA3 v85e(0x0), v868(0x40)
    0x86e: v86e = SLOAD v86c
    0x872: SSTORE v86c, v85e(0x0)
    0x874: v874 = MLOAD v868(0x40)
    0x879: v879 = ISZERO v86e
    0x87a: v87a(0x8fc) = CONST 
    0x87d: v87d = MUL v87a(0x8fc), v879
    0x887: v887 = CALL v87d, v85d, v86e, v874, v85e(0x0), v874, v85e(0x0)
    0x88d: v88d = ISZERO v887
    0x88f: v88f = ISZERO v88d
    0x890: v890(0x7fb) = CONST 
    0x893: JUMPI v890(0x7fb), v88f

    Begin block 0x894
    prev=[0x85b], succ=[]
    =================================
    0x894: v894 = RETURNDATASIZE 
    0x895: v895(0x0) = CONST 
    0x898: RETURNDATACOPY v895(0x0), v895(0x0), v894
    0x899: v899 = RETURNDATASIZE 
    0x89a: v89a(0x0) = CONST 
    0x89c: REVERT v89a(0x0), v899

    Begin block 0x7fb0x83e
    prev=[0x85b], succ=[]
    =================================
    0x7fd0x83e: v83e7fd(0x40) = CONST 
    0x8000x83e: v83e800 = MLOAD v83e7fd(0x40)
    0x8030x83e: MSTORE v83e800, v86e
    0x8040x83e: v83e804 = CALLER 
    0x8050x83e: v83e805(0x20) = CONST 
    0x8080x83e: v83e808 = ADD v83e800, v83e805(0x20)
    0x8090x83e: MSTORE v83e808, v83e804
    0x80b0x83e: v83e80b = MLOAD v83e7fd(0x40)
    0x80c0x83e: v83e80c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4) = CONST 
    0x8310x83e: v83e831 = SUB v83e800, v83e80b
    0x8340x83e: v83e834 = ADD v83e7fd(0x40), v83e831
    0x8360x83e: LOG1 v83e80b, v83e834, v83e80c(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4)
    0x8370x83e: v83e837(0x1) = CONST 
    0x83d0x83e: RETURNPRIVATE v83earg0, v83e837(0x1)

}

function 0xad4(vad4arg0) private {
    Begin block 0xad4
    prev=[], succ=[0xaec, 0xaed]
    =================================
    0xad5: vad5(0x0) = CONST 
    0xad8: vad8 = SLOAD vad5(0x0)
    0xadd: vadd(0x1) = CONST 
    0xadf: vadf(0xa0) = CONST 
    0xae1: vae1(0x2) = CONST 
    0xae3: vae3(0x10000000000000000000000000000000000000000) = EXP vae1(0x2), vadf(0xa0)
    0xae4: vae4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae3(0x10000000000000000000000000000000000000000), vadd(0x1)
    0xae5: vae5 = AND vae4(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0xae6: vae6 = CALLER 
    0xae7: vae7 = EQ vae6, vae5
    0xae8: vae8(0xaed) = CONST 
    0xaeb: JUMPI vae8(0xaed), vae7

    Begin block 0xaec
    prev=[0xad4], succ=[]
    =================================
    0xaec: THROW 

    Begin block 0xaed
    prev=[0xad4], succ=[0xafc, 0xb10]
    =================================
    0xaee: vaee(0x1) = CONST 
    0xaf2: vaf2(0xa) = CONST 
    0xaf4: vaf4 = SLOAD vaf2(0xa)
    0xaf5: vaf5 = TIMESTAMP 
    0xaf6: vaf6 = GT vaf5, vaf4
    0xaf7: vaf7 = ISZERO vaf6
    0xaf8: vaf8(0xb10) = CONST 
    0xafb: JUMPI vaf8(0xb10), vaf7

    Begin block 0xafc
    prev=[0xaed], succ=[0xb0b, 0xb0c]
    =================================
    0xafc: vafc(0xb) = CONST 
    0xafe: vafe = SLOAD vafc(0xb)
    0xaff: vaff(0xa) = CONST 
    0xb01: vb01 = SLOAD vaff(0xa)
    0xb02: vb02 = TIMESTAMP 
    0xb03: vb03 = SUB vb02, vb01
    0xb05: vb05 = ISZERO vafe
    0xb06: vb06 = ISZERO vb05
    0xb07: vb07(0xb0c) = CONST 
    0xb0a: JUMPI vb07(0xb0c), vb06

    Begin block 0xb0b
    prev=[0xafc], succ=[]
    =================================
    0xb0b: THROW 

    Begin block 0xb0c
    prev=[0xafc], succ=[0xb10]
    =================================
    0xb0d: vb0d = DIV vb03, vafe
    0x4a26: v4a26(0xb10) = CONST 
    0x4a46: JUMP v4a26(0xb10)

    Begin block 0xb10
    prev=[0xaed, 0xb0c], succ=[0xb29, 0xbbe]
    =================================
    0xb10_0x1: vb10_1 = PHI vaee(0x1), vb0d
    0xb11: vb11(0x0) = CONST 
    0xb15: MSTORE vb11(0x0), vb10_1
    0xb16: vb16(0x12) = CONST 
    0xb18: vb18(0x20) = CONST 
    0xb1a: MSTORE vb18(0x20), vb16(0x12)
    0xb1b: vb1b(0x40) = CONST 
    0xb1e: vb1e = SHA3 vb11(0x0), vb1b(0x40)
    0xb1f: vb1f = SLOAD vb1e
    0xb20: vb20(0xff) = CONST 
    0xb22: vb22 = AND vb20(0xff), vb1f
    0xb23: vb23 = ISZERO vb22
    0xb24: vb24 = ISZERO vb23
    0xb25: vb25(0xbbe) = CONST 
    0xb28: JUMPI vb25(0xbbe), vb24

    Begin block 0xb29
    prev=[0xb10], succ=[0xb71, 0xb7a]
    =================================
    0xb29_0x1: vb29_1 = PHI vaee(0x1), vb0d
    0xb2a: vb2a(0x0) = CONST 
    0xb2e: MSTORE vb2a(0x0), vb29_1
    0xb2f: vb2f(0xf) = CONST 
    0xb31: vb31(0x20) = CONST 
    0xb35: MSTORE vb31(0x20), vb2f(0xf)
    0xb36: vb36(0x40) = CONST 
    0xb3a: vb3a = SHA3 vb2a(0x0), vb36(0x40)
    0xb3b: vb3b = SLOAD vb3a
    0xb3c: vb3c(0x12) = CONST 
    0xb40: MSTORE vb31(0x20), vb3c(0x12)
    0xb43: vb43 = SHA3 vb2a(0x0), vb36(0x40)
    0xb45: vb45 = SLOAD vb43
    0xb46: vb46(0xff) = CONST 
    0xb48: vb48(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb46(0xff)
    0xb49: vb49 = AND vb48(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb45
    0xb4a: vb4a(0x1) = CONST 
    0xb4c: vb4c = OR vb4a(0x1), vb49
    0xb4e: SSTORE vb43, vb4c
    0xb4f: vb4f = MLOAD vb36(0x40)
    0xb52: vb52 = CALLER 
    0xb55: vb55 = ISZERO vb3b
    0xb56: vb56(0x8fc) = CONST 
    0xb59: vb59 = MUL vb56(0x8fc), vb55
    0xb64: vb64 = CALL vb59, vb52, vb3b, vb4f, vb2a(0x0), vb4f, vb2a(0x0)
    0xb6a: vb6a = ISZERO vb64
    0xb6c: vb6c = ISZERO vb6a
    0xb6d: vb6d(0xb7a) = CONST 
    0xb70: JUMPI vb6d(0xb7a), vb6c

    Begin block 0xb71
    prev=[0xb29], succ=[]
    =================================
    0xb71: vb71 = RETURNDATASIZE 
    0xb72: vb72(0x0) = CONST 
    0xb75: RETURNDATACOPY vb72(0x0), vb72(0x0), vb71
    0xb76: vb76 = RETURNDATASIZE 
    0xb77: vb77(0x0) = CONST 
    0xb79: REVERT vb77(0x0), vb76

    Begin block 0xb7a
    prev=[0xb29], succ=[0x19f72]
    =================================
    0xb7c: vb7c(0x40) = CONST 
    0xb7f: vb7f = MLOAD vb7c(0x40)
    0xb82: MSTORE vb7f, vb3b
    0xb83: vb83 = CALLER 
    0xb84: vb84(0x20) = CONST 
    0xb87: vb87 = ADD vb7f, vb84(0x20)
    0xb88: MSTORE vb87, vb83
    0xb8a: vb8a = MLOAD vb7c(0x40)
    0xb8b: vb8b(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4) = CONST 
    0xbb0: vbb0 = SUB vb7f, vb8a
    0xbb3: vbb3 = ADD vb7c(0x40), vbb0
    0xbb5: LOG1 vb8a, vbb3, vb8b(0x18e6938570e9975e166831d20a32b2779527bbc170b3693623cbac17384a8db4)
    0xbb6: vbb6(0x1) = CONST 
    0xbba: vbba(0x19f72) = CONST 
    0xbbd: JUMP vbba(0x19f72)

    Begin block 0x19f72
    prev=[0xb7a], succ=[]
    =================================
    0x19f76: RETURNPRIVATE vad4arg0, vbb6(0x1)

    Begin block 0xbbe
    prev=[0xb10], succ=[0x305b5]
    =================================
    0xbbf: vbbf(0x0) = CONST 
    0x5426: v5426(0x305b5) = CONST 
    0x5446: JUMP v5426(0x305b5)

    Begin block 0x305b5
    prev=[0xbbe], succ=[]
    =================================
    0x305b9: RETURNPRIVATE vad4arg0, vbbf(0x0)

}

function 0xcfa(vcfaarg0) private {
    Begin block 0xcfa
    prev=[], succ=[0xd0e, 0x19f96]
    =================================
    0xcfb: vcfb(0x1) = CONST 
    0xcfd: vcfd = SLOAD vcfb(0x1)
    0xcfe: vcfe(0x1) = CONST 
    0xd00: vd00(0xa0) = CONST 
    0xd02: vd02(0x2) = CONST 
    0xd04: vd04(0x10000000000000000000000000000000000000000) = EXP vd02(0x2), vd00(0xa0)
    0xd05: vd05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd04(0x10000000000000000000000000000000000000000), vcfe(0x1)
    0xd06: vd06 = AND vd05(0xffffffffffffffffffffffffffffffffffffffff), vcfd
    0xd07: vd07 = CALLER 
    0xd08: vd08 = EQ vd07, vd06
    0xd09: vd09 = ISZERO vd08
    0xd0a: vd0a(0x19f96) = CONST 
    0xd0d: JUMPI vd0a(0x19f96), vd09

    Begin block 0xd0e
    prev=[0xcfa], succ=[0x305d9]
    =================================
    0xd0e: vd0e(0x1) = CONST 
    0xd10: vd10 = SLOAD vd0e(0x1)
    0xd11: vd11(0x0) = CONST 
    0xd14: vd14 = SLOAD vd11(0x0)
    0xd15: vd15(0x40) = CONST 
    0xd17: vd17 = MLOAD vd15(0x40)
    0xd18: vd18(0x1) = CONST 
    0xd1a: vd1a(0xa0) = CONST 
    0xd1c: vd1c(0x2) = CONST 
    0xd1e: vd1e(0x10000000000000000000000000000000000000000) = EXP vd1c(0x2), vd1a(0xa0)
    0xd1f: vd1f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd1e(0x10000000000000000000000000000000000000000), vd18(0x1)
    0xd22: vd22 = AND vd1f(0xffffffffffffffffffffffffffffffffffffffff), vd10
    0xd26: vd26 = AND vd14, vd1f(0xffffffffffffffffffffffffffffffffffffffff)
    0xd28: vd28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xd4a: LOG3 vd17, vd11(0x0), vd28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), vd26, vd22
    0xd4b: vd4b(0x1) = CONST 
    0xd4d: vd4d = SLOAD vd4b(0x1)
    0xd4e: vd4e(0x0) = CONST 
    0xd51: vd51 = SLOAD vd4e(0x0)
    0xd52: vd52(0x1) = CONST 
    0xd54: vd54(0xa0) = CONST 
    0xd56: vd56(0x2) = CONST 
    0xd58: vd58(0x10000000000000000000000000000000000000000) = EXP vd56(0x2), vd54(0xa0)
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd58(0x10000000000000000000000000000000000000000), vd52(0x1)
    0xd5a: vd5a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd59(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5b: vd5b = AND vd5a(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd51
    0xd5c: vd5c(0x1) = CONST 
    0xd5e: vd5e(0xa0) = CONST 
    0xd60: vd60(0x2) = CONST 
    0xd62: vd62(0x10000000000000000000000000000000000000000) = EXP vd60(0x2), vd5e(0xa0)
    0xd63: vd63(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd62(0x10000000000000000000000000000000000000000), vd5c(0x1)
    0xd66: vd66 = AND vd4d, vd63(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6a: vd6a = OR vd66, vd5b
    0xd6c: SSTORE vd4e(0x0), vd6a
    0x5e26: v5e26(0x305d9) = CONST 
    0x5e46: JUMP v5e26(0x305d9)

    Begin block 0x305d9
    prev=[0xd0e], succ=[]
    =================================
    0x305da: RETURNPRIVATE vcfaarg0

    Begin block 0x19f96
    prev=[0xcfa], succ=[]
    =================================
    0x19f97: RETURNPRIVATE vcfaarg0

}

function 0xf44(vf44arg0, vf44arg1) private {
    Begin block 0xf44
    prev=[], succ=[0xf5e, 0xf5f]
    =================================
    0xf45: vf45(0x0) = CONST 
    0xf48: vf48(0x0) = CONST 
    0xf4b: vf4b(0x0) = CONST 
    0xf4e: vf4e(0x0) = CONST 
    0xf51: vf51(0xc) = CONST 
    0xf55: vf55 = SLOAD vf51(0xc)
    0xf57: vf57 = LT vf44arg0, vf55
    0xf58: vf58 = ISZERO vf57
    0xf59: vf59 = ISZERO vf58
    0xf5a: vf5a(0xf5f) = CONST 
    0xf5d: JUMPI vf5a(0xf5f), vf59

    Begin block 0xf5e
    prev=[0xf44], succ=[]
    =================================
    0xf5e: THROW 

    Begin block 0xf5f
    prev=[0xf44], succ=[0xf85, 0xf86]
    =================================
    0xf60: vf60(0x0) = CONST 
    0xf64: MSTORE vf60(0x0), vf51(0xc)
    0xf65: vf65(0x20) = CONST 
    0xf69: vf69 = SHA3 vf60(0x0), vf65(0x20)
    0xf6a: vf6a(0x6) = CONST 
    0xf6e: vf6e = MUL vf44arg0, vf6a(0x6)
    0xf6f: vf6f = ADD vf6e, vf69
    0xf72: vf72(0x2) = CONST 
    0xf74: vf74(0x5) = CONST 
    0xf77: vf77 = ADD vf6f, vf74(0x5)
    0xf78: vf78 = SLOAD vf77
    0xf79: vf79(0xff) = CONST 
    0xf7b: vf7b = AND vf79(0xff), vf78
    0xf7c: vf7c(0x3) = CONST 
    0xf7f: vf7f = GT vf7b, vf7c(0x3)
    0xf80: vf80 = ISZERO vf7f
    0xf81: vf81(0xf86) = CONST 
    0xf84: JUMPI vf81(0xf86), vf80

    Begin block 0xf85
    prev=[0xf5f], succ=[]
    =================================
    0xf85: THROW 

    Begin block 0xf86
    prev=[0xf5f], succ=[0xf8c, 0xf90]
    =================================
    0xf87: vf87 = EQ vf7b, vf72(0x2)
    0xf88: vf88(0xf90) = CONST 
    0xf8b: JUMPI vf88(0xf90), vf87

    Begin block 0xf8c
    prev=[0xf86], succ=[]
    =================================
    0xf8c: vf8c(0x0) = CONST 
    0xf8f: REVERT vf8c(0x0), vf8c(0x0)

    Begin block 0xf90
    prev=[0xf86], succ=[0xfa3, 0xfb4]
    =================================
    0xf92: vf92 = SLOAD vf6f
    0xf93: vf93(0x1) = CONST 
    0xf95: vf95(0xa0) = CONST 
    0xf97: vf97(0x2) = CONST 
    0xf99: vf99(0x10000000000000000000000000000000000000000) = EXP vf97(0x2), vf95(0xa0)
    0xf9a: vf9a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf99(0x10000000000000000000000000000000000000000), vf93(0x1)
    0xf9b: vf9b = AND vf9a(0xffffffffffffffffffffffffffffffffffffffff), vf92
    0xf9c: vf9c = CALLER 
    0xf9d: vf9d = EQ vf9c, vf9b
    0xf9f: vf9f(0xfb4) = CONST 
    0xfa2: JUMPI vf9f(0xfb4), vf9d

    Begin block 0xfa3
    prev=[0xf90], succ=[0xfb4]
    =================================
    0xfa4: vfa4(0x1) = CONST 
    0xfa7: vfa7 = ADD vf6f, vfa4(0x1)
    0xfa8: vfa8 = SLOAD vfa7
    0xfa9: vfa9(0x1) = CONST 
    0xfab: vfab(0xa0) = CONST 
    0xfad: vfad(0x2) = CONST 
    0xfaf: vfaf(0x10000000000000000000000000000000000000000) = EXP vfad(0x2), vfab(0xa0)
    0xfb0: vfb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfaf(0x10000000000000000000000000000000000000000), vfa9(0x1)
    0xfb1: vfb1 = AND vfb0(0xffffffffffffffffffffffffffffffffffffffff), vfa8
    0xfb2: vfb2 = CALLER 
    0xfb3: vfb3 = EQ vfb2, vfb1
    0x7226: v7226(0xfb4) = CONST 
    0x7246: JUMP v7226(0xfb4)

    Begin block 0xfb4
    prev=[0xf90, 0xfa3], succ=[0xfbb, 0xfbf]
    =================================
    0xfb4_0x0: vfb4_0 = PHI vf9d, vfb3
    0xfb5: vfb5 = ISZERO vfb4_0
    0xfb6: vfb6 = ISZERO vfb5
    0xfb7: vfb7(0xfbf) = CONST 
    0xfba: JUMPI vfb7(0xfbf), vfb6

    Begin block 0xfbb
    prev=[0xfb4], succ=[]
    =================================
    0xfbb: vfbb(0x0) = CONST 
    0xfbe: REVERT vfbb(0x0), vfbb(0x0)

    Begin block 0xfbf
    prev=[0xfb4], succ=[0xfce, 0xfd2]
    =================================
    0xfc0: vfc0(0x3) = CONST 
    0xfc3: vfc3 = ADD vf6f, vfc0(0x3)
    0xfc4: vfc4 = SLOAD vfc3
    0xfc5: vfc5(0x1) = CONST 
    0xfc7: vfc7 = ADD vfc5(0x1), vfc4
    0xfc8: vfc8 = NUMBER 
    0xfc9: vfc9 = GT vfc8, vfc7
    0xfca: vfca(0xfd2) = CONST 
    0xfcd: JUMPI vfca(0xfd2), vfc9

    Begin block 0xfce
    prev=[0xfbf], succ=[]
    =================================
    0xfce: vfce(0x0) = CONST 
    0xfd1: REVERT vfce(0x0), vfce(0x0)

    Begin block 0xfd2
    prev=[0xfbf], succ=[0xff4, 0x100b]
    =================================
    0xfd3: vfd3(0x5) = CONST 
    0xfd6: vfd6 = ADD vf6f, vfd3(0x5)
    0xfd8: vfd8 = SLOAD vfd6
    0xfd9: vfd9(0xff) = CONST 
    0xfdb: vfdb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vfd9(0xff)
    0xfdc: vfdc = AND vfdb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vfd8
    0xfdd: vfdd(0x3) = CONST 
    0xfdf: vfdf = OR vfdd(0x3), vfdc
    0xfe1: SSTORE vfd6, vfdf
    0xfe2: vfe2(0xa) = CONST 
    0xfe4: vfe4 = SLOAD vfe2(0xa)
    0xfe5: vfe5(0x0) = CONST 
    0xfe9: vfe9(0x1) = CONST 
    0xfed: vfed = TIMESTAMP 
    0xfee: vfee = GT vfed, vfe4
    0xfef: vfef = ISZERO vfee
    0xff0: vff0(0x100b) = CONST 
    0xff3: JUMPI vff0(0x100b), vfef

    Begin block 0xff4
    prev=[0xfd2], succ=[0x1003, 0x1004]
    =================================
    0xff4: vff4(0xb) = CONST 
    0xff6: vff6 = SLOAD vff4(0xb)
    0xff7: vff7(0xa) = CONST 
    0xff9: vff9 = SLOAD vff7(0xa)
    0xffa: vffa = TIMESTAMP 
    0xffb: vffb = SUB vffa, vff9
    0xffd: vffd = ISZERO vff6
    0xffe: vffe = ISZERO vffd
    0xfff: vfff(0x1004) = CONST 
    0x1002: JUMPI vfff(0x1004), vffe

    Begin block 0x1003
    prev=[0xff4], succ=[]
    =================================
    0x1003: THROW 

    Begin block 0x1004
    prev=[0xff4], succ=[0x100b]
    =================================
    0x1005: v1005 = DIV vffb, vff6
    0x1006: v1006(0x1) = CONST 
    0x1008: v1008 = ADD v1006(0x1), v1005
    0x7c26: v7c26(0x100b) = CONST 
    0x7c46: JUMP v7c26(0x100b)

    Begin block 0x100b
    prev=[0xfd2, 0x1004], succ=[0x1018, 0x1024]
    =================================
    0x100c: v100c(0x3) = CONST 
    0x100f: v100f = ADD vf6f, v100c(0x3)
    0x1010: v1010 = SLOAD v100f
    0x1011: v1011 = BLOCKHASH v1010
    0x1012: v1012 = ISZERO v1011
    0x1014: v1014(0x1024) = CONST 
    0x1017: JUMPI v1014(0x1024), v1012

    Begin block 0x1018
    prev=[0x100b], succ=[0x1024]
    =================================
    0x1019: v1019(0x100) = CONST 
    0x101d: v101d(0x3) = CONST 
    0x101f: v101f = ADD v101d(0x3), vf6f
    0x1020: v1020 = SLOAD v101f
    0x1021: v1021 = NUMBER 
    0x1022: v1022 = SUB v1021, v1020
    0x1023: v1023 = GT v1022, v1019(0x100)
    0x8626: v8626(0x1024) = CONST 
    0x8646: JUMP v8626(0x1024)

    Begin block 0x1024
    prev=[0x100b, 0x1018], succ=[0x102a, 0x1141]
    =================================
    0x1024_0x0: v1024_0 = PHI v1012, v1023
    0x1025: v1025 = ISZERO v1024_0
    0x1026: v1026(0x1141) = CONST 
    0x1029: JUMPI v1026(0x1141), v1025

    Begin block 0x102a
    prev=[0x1024], succ=[0x1039]
    =================================
    0x102a: v102a(0x1039) = CONST 
    0x102e: v102e(0x2) = CONST 
    0x1030: v1030 = ADD v102e(0x2), vf6f
    0x1031: v1031 = SLOAD v1030
    0x1032: v1032(0x4) = CONST 
    0x1034: v1034 = SLOAD v1032(0x4)
    0x1035: v1035(0x1a65) = CONST 
    0x1038: v1038_0 = CALLPRIVATE v1035(0x1a65), v1034, v1031, v102a(0x1039)

    Begin block 0x1039
    prev=[0x102a], succ=[0x105b]
    =================================
    0x103b: v103b = SLOAD vf6f
    0x103c: v103c(0x2) = CONST 
    0x103f: v103f = ADD vf6f, v103c(0x2)
    0x1040: v1040 = SLOAD v103f
    0x1044: v1044(0x1) = CONST 
    0x1046: v1046(0xa0) = CONST 
    0x1048: v1048(0x2) = CONST 
    0x104a: v104a(0x10000000000000000000000000000000000000000) = EXP v1048(0x2), v1046(0xa0)
    0x104b: v104b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v104a(0x10000000000000000000000000000000000000000), v1044(0x1)
    0x104c: v104c = AND v104b(0xffffffffffffffffffffffffffffffffffffffff), v103b
    0x104e: v104e(0x8fc) = CONST 
    0x1052: v1052(0x105b) = CONST 
    0x1057: v1057(0x1a9c) = CONST 
    0x105a: v105a_0 = CALLPRIVATE v1057(0x1a9c), v1038_0, v1040, v1052(0x105b)

    Begin block 0x105b
    prev=[0x1039], succ=[0x107a, 0x1083]
    =================================
    0x105c: v105c(0x40) = CONST 
    0x105e: v105e = MLOAD v105c(0x40)
    0x1060: v1060 = ISZERO v105a_0
    0x1063: v1063 = MUL v104e(0x8fc), v1060
    0x1065: v1065(0x0) = CONST 
    0x106d: v106d = CALL v1063, v104c, v105a_0, v105e, v1065(0x0), v105e, v1065(0x0)
    0x1073: v1073 = ISZERO v106d
    0x1075: v1075 = ISZERO v1073
    0x1076: v1076(0x1083) = CONST 
    0x1079: JUMPI v1076(0x1083), v1075

    Begin block 0x107a
    prev=[0x105b], succ=[]
    =================================
    0x107a: v107a = RETURNDATASIZE 
    0x107b: v107b(0x0) = CONST 
    0x107e: RETURNDATACOPY v107b(0x0), v107b(0x0), v107a
    0x107f: v107f = RETURNDATASIZE 
    0x1080: v1080(0x0) = CONST 
    0x1082: REVERT v1080(0x0), v107f

    Begin block 0x1083
    prev=[0x105b], succ=[0x10a8]
    =================================
    0x1085: v1085(0x1) = CONST 
    0x1088: v1088 = ADD vf6f, v1085(0x1)
    0x1089: v1089 = SLOAD v1088
    0x108a: v108a(0x2) = CONST 
    0x108d: v108d = ADD vf6f, v108a(0x2)
    0x108e: v108e = SLOAD v108d
    0x108f: v108f(0x1) = CONST 
    0x1091: v1091(0xa0) = CONST 
    0x1093: v1093(0x2) = CONST 
    0x1095: v1095(0x10000000000000000000000000000000000000000) = EXP v1093(0x2), v1091(0xa0)
    0x1096: v1096(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1095(0x10000000000000000000000000000000000000000), v108f(0x1)
    0x1099: v1099 = AND v1089, v1096(0xffffffffffffffffffffffffffffffffffffffff)
    0x109b: v109b(0x8fc) = CONST 
    0x109f: v109f(0x10a8) = CONST 
    0x10a4: v10a4(0x1a9c) = CONST 
    0x10a7: v10a7_0 = CALLPRIVATE v10a4(0x1a9c), v1038_0, v108e, v109f(0x10a8)

    Begin block 0x10a8
    prev=[0x1083], succ=[0x10c7, 0x10d0]
    =================================
    0x10a9: v10a9(0x40) = CONST 
    0x10ab: v10ab = MLOAD v10a9(0x40)
    0x10ad: v10ad = ISZERO v10a7_0
    0x10b0: v10b0 = MUL v109b(0x8fc), v10ad
    0x10b2: v10b2(0x0) = CONST 
    0x10ba: v10ba = CALL v10b0, v1099, v10a7_0, v10ab, v10b2(0x0), v10ab, v10b2(0x0)
    0x10c0: v10c0 = ISZERO v10ba
    0x10c2: v10c2 = ISZERO v10c0
    0x10c3: v10c3(0x10d0) = CONST 
    0x10c6: JUMPI v10c3(0x10d0), v10c2

    Begin block 0x10c7
    prev=[0x10a8], succ=[]
    =================================
    0x10c7: v10c7 = RETURNDATASIZE 
    0x10c8: v10c8(0x0) = CONST 
    0x10cb: RETURNDATACOPY v10c8(0x0), v10c8(0x0), v10c7
    0x10cc: v10cc = RETURNDATASIZE 
    0x10cd: v10cd(0x0) = CONST 
    0x10cf: REVERT v10cd(0x0), v10cc

    Begin block 0x10d0
    prev=[0x10a8], succ=[0x19fb7]
    =================================
    0x10d0_0x6: v10d0_6 = PHI vfe9(0x1), v1008
    0x10d2: v10d2(0x0) = CONST 
    0x10d6: MSTORE v10d2(0x0), v10d0_6
    0x10d7: v10d7(0xf) = CONST 
    0x10d9: v10d9(0x20) = CONST 
    0x10db: MSTORE v10d9(0x20), v10d7(0xf)
    0x10dc: v10dc(0x40) = CONST 
    0x10df: v10df = SHA3 v10d2(0x0), v10dc(0x40)
    0x10e0: v10e0 = SLOAD v10df
    0x10e1: v10e1(0x10f4) = CONST 
    0x10e5: v10e5(0x19fb7) = CONST 
    0x10e8: v10e8(0x2) = CONST 
    0x10eb: v10eb(0x1ab0) = CONST 
    0x10ee: v10ee_0 = CALLPRIVATE v10eb(0x1ab0), v1038_0, v10e8(0x2), v10e5(0x19fb7)

    Begin block 0x19fb7
    prev=[0x10d0], succ=[0x10f4]
    =================================
    0x19fb8: v19fb8(0x1a4b) = CONST 
    0x19fbb: v19fbb_0 = CALLPRIVATE v19fb8(0x1a4b), v10ee_0, v10e0, v10e1(0x10f4)

    Begin block 0x10f4
    prev=[0x19fb7], succ=[0x19fdb]
    =================================
    0x10f4_0x6: v10f4_6 = PHI vfe9(0x1), v1008
    0x10f5: v10f5(0x0) = CONST 
    0x10f9: MSTORE v10f5(0x0), v10f4_6
    0x10fa: v10fa(0xf) = CONST 
    0x10fc: v10fc(0x20) = CONST 
    0x1100: MSTORE v10fc(0x20), v10fa(0xf)
    0x1101: v1101(0x40) = CONST 
    0x1106: v1106 = SHA3 v10f5(0x0), v1101(0x40)
    0x110a: SSTORE v1106, v19fbb_0
    0x110c: v110c = MLOAD v1101(0x40)
    0x110f: MSTORE v110c, vf44arg0
    0x1111: v1111 = MLOAD v1101(0x40)
    0x1112: v1112(0x1a354409b05f20e34b47462176326f0c68156e9c5dcdc9e9d01f74855a00c86b) = CONST 
    0x1137: v1137 = SUB v110c, v1111
    0x113a: v113a = ADD v10fc(0x20), v1137
    0x113c: LOG1 v1111, v113a, v1112(0x1a354409b05f20e34b47462176326f0c68156e9c5dcdc9e9d01f74855a00c86b)
    0x113d: v113d(0x19fdb) = CONST 
    0x1140: JUMP v113d(0x19fdb)

    Begin block 0x19fdb
    prev=[0x10f4], succ=[]
    =================================
    0x19fe5: RETURNPRIVATE vf44arg1

    Begin block 0x1141
    prev=[0x1024], succ=[0x11ba]
    =================================
    0x1142: v1142(0x3) = CONST 
    0x1145: v1145 = ADD vf6f, v1142(0x3)
    0x1146: v1146 = SLOAD v1145
    0x1148: v1148 = SLOAD vf6f
    0x1149: v1149(0x1) = CONST 
    0x114d: v114d = ADD vf6f, v1149(0x1)
    0x114e: v114e = SLOAD v114d
    0x114f: v114f(0x2) = CONST 
    0x1152: v1152 = ADD vf6f, v114f(0x2)
    0x1153: v1153 = SLOAD v1152
    0x1154: v1154(0x40) = CONST 
    0x1157: v1157 = MLOAD v1154(0x40)
    0x115b: v115b = ADD v1146, v1149(0x1)
    0x115c: v115c = BLOCKHASH v115b
    0x115d: v115d(0x20) = CONST 
    0x1161: v1161 = ADD v1157, v115d(0x20)
    0x1165: MSTORE v1161, v115c
    0x1166: v1166(0x1000000000000000000000000) = CONST 
    0x1174: v1174(0x1) = CONST 
    0x1176: v1176(0xa0) = CONST 
    0x1178: v1178(0x2) = CONST 
    0x117a: v117a(0x10000000000000000000000000000000000000000) = EXP v1178(0x2), v1176(0xa0)
    0x117b: v117b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117a(0x10000000000000000000000000000000000000000), v1174(0x1)
    0x117e: v117e = AND v117b(0xffffffffffffffffffffffffffffffffffffffff), v1148
    0x1180: v1180 = MUL v1166(0x1000000000000000000000000), v117e
    0x1183: v1183 = ADD v1154(0x40), v1157
    0x1184: MSTORE v1183, v1180
    0x1188: v1188 = AND v114e, v117b(0xffffffffffffffffffffffffffffffffffffffff)
    0x118b: v118b = MUL v1166(0x1000000000000000000000000), v1188
    0x118c: v118c(0x54) = CONST 
    0x118f: v118f = ADD v1157, v118c(0x54)
    0x1190: MSTORE v118f, v118b
    0x1191: v1191(0x68) = CONST 
    0x1195: v1195 = ADD v1157, v1191(0x68)
    0x1199: MSTORE v1195, v1153
    0x119b: v119b = MLOAD v1154(0x40)
    0x119e: v119e = SUB v1157, v119b
    0x11a1: v11a1 = ADD v1191(0x68), v119e
    0x11a3: MSTORE v119b, v11a1
    0x11a4: v11a4(0x88) = CONST 
    0x11a8: v11a8 = ADD v1157, v11a4(0x88)
    0x11ac: MSTORE v1154(0x40), v11a8
    0x11ae: v11ae = MLOAD v119b
    0x11b5: v11b5 = ADD v119b, v115d(0x20)
    0x9026: v9026(0x11ba) = CONST 
    0x9046: JUMP v9026(0x11ba)

    Begin block 0x11ba
    prev=[0x1141, 0x11c3], succ=[0x11c3, 0x11d9]
    =================================
    0x11ba_0x2: v11ba_2 = PHI v11ae, v11cc
    0x11bb: v11bb(0x20) = CONST 
    0x11be: v11be = LT v11ba_2, v11bb(0x20)
    0x11bf: v11bf(0x11d9) = CONST 
    0x11c2: JUMPI v11bf(0x11d9), v11be

    Begin block 0x11c3
    prev=[0x11ba], succ=[0x11ba]
    =================================
    0x11c3_0x0: v11c3_0 = PHI v11b5, v11d4
    0x11c3_0x1: v11c3_1 = PHI v11a8, v11d2
    0x11c3_0x2: v11c3_2 = PHI v11ae, v11cc
    0x11c4: v11c4 = MLOAD v11c3_0
    0x11c6: MSTORE v11c3_1, v11c4
    0x11c7: v11c7(0x1f) = CONST 
    0x11c9: v11c9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v11c7(0x1f)
    0x11cc: v11cc = ADD v11c3_2, v11c9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x11ce: v11ce(0x20) = CONST 
    0x11d2: v11d2 = ADD v11ce(0x20), v11c3_1
    0x11d4: v11d4 = ADD v11ce(0x20), v11c3_0
    0x11d5: v11d5(0x11ba) = CONST 
    0x11d8: JUMP v11d5(0x11ba)

    Begin block 0x11d9
    prev=[0x11ba], succ=[0x121b]
    =================================
    0x11d9_0x0: v11d9_0 = PHI v11b5, v11d4
    0x11d9_0x1: v11d9_1 = PHI v11a8, v11d2
    0x11d9_0x2: v11d9_2 = PHI v11ae, v11cc
    0x11da: v11da(0x1) = CONST 
    0x11dd: v11dd(0x20) = CONST 
    0x11df: v11df = SUB v11dd(0x20), v11d9_2
    0x11e0: v11e0(0x100) = CONST 
    0x11e3: v11e3 = EXP v11e0(0x100), v11df
    0x11e4: v11e4 = SUB v11e3, v11da(0x1)
    0x11e6: v11e6 = NOT v11e4
    0x11e8: v11e8 = MLOAD v11d9_0
    0x11e9: v11e9 = AND v11e8, v11e6
    0x11ec: v11ec = MLOAD v11d9_1
    0x11ed: v11ed = AND v11ec, v11e4
    0x11f0: v11f0 = OR v11e9, v11ed
    0x11f2: MSTORE v11d9_1, v11f0
    0x11fb: v11fb = ADD v11ae, v11a8
    0x11ff: v11ff(0x40) = CONST 
    0x1201: v1201 = MLOAD v11ff(0x40)
    0x1204: v1204 = SUB v11fb, v1201
    0x1206: v1206 = SHA3 v1201, v1204
    0x1207: v1207(0x1) = CONST 
    0x120a: v120a = DIV v1206, v1207(0x1)
    0x120d: v120d(0x121b) = CONST 
    0x1210: v1210(0x2) = CONST 
    0x1213: v1213(0x2) = CONST 
    0x1215: v1215 = ADD v1213(0x2), vf6f
    0x1216: v1216 = SLOAD v1215
    0x1217: v1217(0x1ab0) = CONST 
    0x121a: v121a_0 = CALLPRIVATE v1217(0x1ab0), v1216, v1210(0x2), v120d(0x121b)

    Begin block 0x121b
    prev=[0x11d9], succ=[0x1229]
    =================================
    0x121e: v121e(0x1229) = CONST 
    0x1222: v1222(0x4) = CONST 
    0x1224: v1224 = SLOAD v1222(0x4)
    0x1225: v1225(0x1a65) = CONST 
    0x1228: v1228_0 = CALLPRIVATE v1225(0x1a65), v1224, v121a_0, v121e(0x1229)

    Begin block 0x1229
    prev=[0x121b], succ=[0x1239]
    =================================
    0x122c: v122c(0x0) = CONST 
    0x1230: v1230(0x1239) = CONST 
    0x1235: v1235(0x1a9c) = CONST 
    0x1238: v1238_0 = CALLPRIVATE v1235(0x1a9c), v1228_0, v121a_0, v1230(0x1239)

    Begin block 0x1239
    prev=[0x1229], succ=[0x1246, 0x12cd]
    =================================
    0x123c: v123c(0x2) = CONST 
    0x123f: v123f = MOD v120a, v123c(0x2)
    0x1240: v1240 = ISZERO v123f
    0x1241: v1241 = ISZERO v1240
    0x1242: v1242(0x12cd) = CONST 
    0x1245: JUMPI v1242(0x12cd), v1241

    Begin block 0x1246
    prev=[0x1239], succ=[0x1275, 0x127e]
    =================================
    0x1247: v1247 = SLOAD vf6f
    0x1248: v1248(0x40) = CONST 
    0x124a: v124a = MLOAD v1248(0x40)
    0x124b: v124b(0x1) = CONST 
    0x124d: v124d(0xa0) = CONST 
    0x124f: v124f(0x2) = CONST 
    0x1251: v1251(0x10000000000000000000000000000000000000000) = EXP v124f(0x2), v124d(0xa0)
    0x1252: v1252(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1251(0x10000000000000000000000000000000000000000), v124b(0x1)
    0x1255: v1255 = AND v1247, v1252(0xffffffffffffffffffffffffffffffffffffffff)
    0x1258: v1258 = ISZERO v1238_0
    0x1259: v1259(0x8fc) = CONST 
    0x125c: v125c = MUL v1259(0x8fc), v1258
    0x1260: v1260(0x0) = CONST 
    0x1268: v1268 = CALL v125c, v1255, v1238_0, v124a, v1260(0x0), v124a, v1260(0x0)
    0x126e: v126e = ISZERO v1268
    0x1270: v1270 = ISZERO v126e
    0x1271: v1271(0x127e) = CONST 
    0x1274: JUMPI v1271(0x127e), v1270

    Begin block 0x1275
    prev=[0x1246], succ=[]
    =================================
    0x1275: v1275 = RETURNDATASIZE 
    0x1276: v1276(0x0) = CONST 
    0x1279: RETURNDATACOPY v1276(0x0), v1276(0x0), v1275
    0x127a: v127a = RETURNDATASIZE 
    0x127b: v127b(0x0) = CONST 
    0x127d: REVERT v127b(0x0), v127a

    Begin block 0x127e
    prev=[0x1246], succ=[0x1357]
    =================================
    0x1282: v1282 = SLOAD vf6f
    0x1283: v1283(0x40) = CONST 
    0x1286: v1286 = MLOAD v1283(0x40)
    0x1289: MSTORE v1286, vf44arg0
    0x128a: v128a(0x20) = CONST 
    0x128d: v128d = ADD v1286, v128a(0x20)
    0x1290: MSTORE v128d, v1238_0
    0x1292: v1292 = MLOAD v1283(0x40)
    0x1293: v1293(0x1) = CONST 
    0x1295: v1295(0xa0) = CONST 
    0x1297: v1297(0x2) = CONST 
    0x1299: v1299(0x10000000000000000000000000000000000000000) = EXP v1297(0x2), v1295(0xa0)
    0x129a: v129a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1299(0x10000000000000000000000000000000000000000), v1293(0x1)
    0x129d: v129d = AND v1282, v129a(0xffffffffffffffffffffffffffffffffffffffff)
    0x12a1: v12a1(0xd5d7a0b8fab07917df716174aaf5340f123e0000a7d112f8eb289229f0de7486) = CONST 
    0x12c5: v12c5 = SUB v1286, v1292
    0x12c6: v12c6 = ADD v12c5, v1283(0x40)
    0x12c8: LOG2 v1292, v12c6, v12a1(0xd5d7a0b8fab07917df716174aaf5340f123e0000a7d112f8eb289229f0de7486), v129d
    0x12c9: v12c9(0x1357) = CONST 
    0x12cc: JUMP v12c9(0x1357)

    Begin block 0x1357
    prev=[0x127e, 0x1309], succ=[0x1378, 0x1476]
    =================================
    0x1357_0x0: v1357_0 = PHI v129d, v132b
    0x1358: v1358(0x1) = CONST 
    0x135a: v135a(0xa0) = CONST 
    0x135c: v135c(0x2) = CONST 
    0x135e: v135e(0x10000000000000000000000000000000000000000) = EXP v135c(0x2), v135a(0xa0)
    0x135f: v135f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v135e(0x10000000000000000000000000000000000000000), v1358(0x1)
    0x1362: v1362 = AND v135f(0xffffffffffffffffffffffffffffffffffffffff), v1357_0
    0x1363: v1363(0x0) = CONST 
    0x1367: MSTORE v1363(0x0), v1362
    0x1368: v1368(0xe) = CONST 
    0x136a: v136a(0x20) = CONST 
    0x136c: MSTORE v136a(0x20), v1368(0xe)
    0x136d: v136d(0x40) = CONST 
    0x1370: v1370 = SHA3 v1363(0x0), v136d(0x40)
    0x1371: v1371 = SLOAD v1370
    0x1372: v1372 = AND v1371, v135f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1373: v1373 = ISZERO v1372
    0x1374: v1374(0x1476) = CONST 
    0x1377: JUMPI v1374(0x1476), v1373

    Begin block 0x1378
    prev=[0x1357], succ=[0x1a005]
    =================================
    0x1378: v1378(0x6) = CONST 
    0x1378_0x0: v1378_0 = PHI v129d, v132b
    0x137a: v137a = SLOAD v1378(0x6)
    0x137b: v137b(0x1) = CONST 
    0x137d: v137d(0xa0) = CONST 
    0x137f: v137f(0x2) = CONST 
    0x1381: v1381(0x10000000000000000000000000000000000000000) = EXP v137f(0x2), v137d(0xa0)
    0x1382: v1382(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1381(0x10000000000000000000000000000000000000000), v137b(0x1)
    0x1385: v1385 = AND v1378_0, v1382(0xffffffffffffffffffffffffffffffffffffffff)
    0x1386: v1386(0x0) = CONST 
    0x138a: MSTORE v1386(0x0), v1385
    0x138b: v138b(0xe) = CONST 
    0x138d: v138d(0x20) = CONST 
    0x1391: MSTORE v138d(0x20), v138b(0xe)
    0x1392: v1392(0x40) = CONST 
    0x1396: v1396 = SHA3 v1386(0x0), v1392(0x40)
    0x1397: v1397 = SLOAD v1396
    0x139a: v139a = AND v1382(0xffffffffffffffffffffffffffffffffffffffff), v1397
    0x139c: MSTORE v1386(0x0), v139a
    0x139d: v139d(0x11) = CONST 
    0x13a0: MSTORE v138d(0x20), v139d(0x11)
    0x13a1: v13a1 = SHA3 v1386(0x0), v1392(0x40)
    0x13a2: v13a2 = SLOAD v13a1
    0x13a6: v13a6(0x13b3) = CONST 
    0x13aa: v13aa(0x1a005) = CONST 
    0x13af: v13af(0x1a65) = CONST 
    0x13b2: v13b2_0 = CALLPRIVATE v13af(0x1a65), v137a, v1228_0, v13aa(0x1a005)

    Begin block 0x1a005
    prev=[0x1378], succ=[0x13b3]
    =================================
    0x1a006: v1a006(0x1a4b) = CONST 
    0x1a009: v1a009_0 = CALLPRIVATE v1a006(0x1a4b), v13b2_0, v13a2, v13a6(0x13b3)

    Begin block 0x13b3
    prev=[0x1a005], succ=[0x13f5, 0x1476]
    =================================
    0x13b3_0x1: v13b3_1 = PHI v129d, v132b
    0x13b4: v13b4(0x1) = CONST 
    0x13b6: v13b6(0xa0) = CONST 
    0x13b8: v13b8(0x2) = CONST 
    0x13ba: v13ba(0x10000000000000000000000000000000000000000) = EXP v13b8(0x2), v13b6(0xa0)
    0x13bb: v13bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ba(0x10000000000000000000000000000000000000000), v13b4(0x1)
    0x13be: v13be = AND v13b3_1, v13bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x13bf: v13bf(0x0) = CONST 
    0x13c3: MSTORE v13bf(0x0), v13be
    0x13c4: v13c4(0xe) = CONST 
    0x13c6: v13c6(0x20) = CONST 
    0x13ca: MSTORE v13c6(0x20), v13c4(0xe)
    0x13cb: v13cb(0x40) = CONST 
    0x13cf: v13cf = SHA3 v13bf(0x0), v13cb(0x40)
    0x13d1: v13d1 = SLOAD v13cf
    0x13d3: v13d3 = AND v13bb(0xffffffffffffffffffffffffffffffffffffffff), v13d1
    0x13d5: MSTORE v13bf(0x0), v13d3
    0x13d6: v13d6(0x11) = CONST 
    0x13d9: MSTORE v13c6(0x20), v13d6(0x11)
    0x13dc: v13dc = SHA3 v13bf(0x0), v13cb(0x40)
    0x13e0: SSTORE v13dc, v1a009_0
    0x13e3: MSTORE v13c6(0x20), v13c4(0xe)
    0x13e5: v13e5 = SLOAD v13cf
    0x13e7: v13e7 = AND v13bb(0xffffffffffffffffffffffffffffffffffffffff), v13e5
    0x13e9: MSTORE v13bf(0x0), v13e7
    0x13ed: v13ed = SHA3 v13bf(0x0), v13cb(0x40)
    0x13ee: v13ee = SLOAD v13ed
    0x13ef: v13ef = AND v13ee, v13bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x13f0: v13f0 = ISZERO v13ef
    0x13f1: v13f1(0x1476) = CONST 
    0x13f4: JUMPI v13f1(0x1476), v13f0

    Begin block 0x13f5
    prev=[0x13b3], succ=[0x1400]
    =================================
    0x13f5: v13f5(0x1400) = CONST 
    0x13f9: v13f9(0x7) = CONST 
    0x13fb: v13fb = SLOAD v13f9(0x7)
    0x13fc: v13fc(0x1a4b) = CONST 
    0x13ff: v13ff_0 = CALLPRIVATE v13fc(0x1a4b), v13fb, v137a, v13f5(0x1400)

    Begin block 0x1400
    prev=[0x13f5], succ=[0x1a029]
    =================================
    0x1400_0x1: v1400_1 = PHI v129d, v132b
    0x1401: v1401(0x1) = CONST 
    0x1403: v1403(0xa0) = CONST 
    0x1405: v1405(0x2) = CONST 
    0x1407: v1407(0x10000000000000000000000000000000000000000) = EXP v1405(0x2), v1403(0xa0)
    0x1408: v1408(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1407(0x10000000000000000000000000000000000000000), v1401(0x1)
    0x140b: v140b = AND v1400_1, v1408(0xffffffffffffffffffffffffffffffffffffffff)
    0x140c: v140c(0x0) = CONST 
    0x1410: MSTORE v140c(0x0), v140b
    0x1411: v1411(0xe) = CONST 
    0x1413: v1413(0x20) = CONST 
    0x1417: MSTORE v1413(0x20), v1411(0xe)
    0x1418: v1418(0x40) = CONST 
    0x141c: v141c = SHA3 v140c(0x0), v1418(0x40)
    0x141d: v141d = SLOAD v141c
    0x141f: v141f = AND v1408(0xffffffffffffffffffffffffffffffffffffffff), v141d
    0x1421: MSTORE v140c(0x0), v141f
    0x1424: v1424 = SHA3 v140c(0x0), v1418(0x40)
    0x1425: v1425 = SLOAD v1424
    0x1428: v1428 = AND v1408(0xffffffffffffffffffffffffffffffffffffffff), v1425
    0x142a: MSTORE v140c(0x0), v1428
    0x142b: v142b(0x11) = CONST 
    0x142e: MSTORE v1413(0x20), v142b(0x11)
    0x142f: v142f = SHA3 v140c(0x0), v1418(0x40)
    0x1430: v1430 = SLOAD v142f
    0x1431: v1431(0x7) = CONST 
    0x1433: v1433 = SLOAD v1431(0x7)
    0x1437: v1437(0x1445) = CONST 
    0x143b: v143b(0x1a029) = CONST 
    0x1441: v1441(0x1a65) = CONST 
    0x1444: v1444_0 = CALLPRIVATE v1441(0x1a65), v1433, v1228_0, v143b(0x1a029)

    Begin block 0x1a029
    prev=[0x1400], succ=[0x1445]
    =================================
    0x1a02a: v1a02a(0x1a4b) = CONST 
    0x1a02d: v1a02d_0 = CALLPRIVATE v1a02a(0x1a4b), v1444_0, v1430, v1437(0x1445)

    Begin block 0x1445
    prev=[0x1a029], succ=[0x1476]
    =================================
    0x1445_0x1: v1445_1 = PHI v129d, v132b
    0x1446: v1446(0x1) = CONST 
    0x1448: v1448(0xa0) = CONST 
    0x144a: v144a(0x2) = CONST 
    0x144c: v144c(0x10000000000000000000000000000000000000000) = EXP v144a(0x2), v1448(0xa0)
    0x144d: v144d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v144c(0x10000000000000000000000000000000000000000), v1446(0x1)
    0x1450: v1450 = AND v1445_1, v144d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1451: v1451(0x0) = CONST 
    0x1455: MSTORE v1451(0x0), v1450
    0x1456: v1456(0xe) = CONST 
    0x1458: v1458(0x20) = CONST 
    0x145c: MSTORE v1458(0x20), v1456(0xe)
    0x145d: v145d(0x40) = CONST 
    0x1461: v1461 = SHA3 v1451(0x0), v145d(0x40)
    0x1462: v1462 = SLOAD v1461
    0x1464: v1464 = AND v144d(0xffffffffffffffffffffffffffffffffffffffff), v1462
    0x1466: MSTORE v1451(0x0), v1464
    0x1469: v1469 = SHA3 v1451(0x0), v145d(0x40)
    0x146a: v146a = SLOAD v1469
    0x146d: v146d = AND v144d(0xffffffffffffffffffffffffffffffffffffffff), v146a
    0x146f: MSTORE v1451(0x0), v146d
    0x1470: v1470(0x11) = CONST 
    0x1473: MSTORE v1458(0x20), v1470(0x11)
    0x1474: v1474 = SHA3 v1451(0x0), v145d(0x40)
    0x1475: SSTORE v1474, v1a02d_0
    0xa426: va426(0x1476) = CONST 
    0xa446: JUMP va426(0x1476)

    Begin block 0x1476
    prev=[0x1357, 0x13b3, 0x1445], succ=[0x1481, 0x152f]
    =================================
    0x1477: v1477(0x4) = CONST 
    0x147a: v147a = ADD vf6f, v1477(0x4)
    0x147b: v147b = SLOAD v147a
    0x147c: v147c = ISZERO v147b
    0x147d: v147d(0x152f) = CONST 
    0x1480: JUMPI v147d(0x152f), v147c

    Begin block 0x1481
    prev=[0x1476], succ=[0x148c]
    =================================
    0x1481: v1481(0x148c) = CONST 
    0x1481_0x2: v1481_2 = PHI v122c(0x0), v137a, v13ff_0
    0x1484: v1484(0x5) = CONST 
    0x1486: v1486 = SLOAD v1484(0x5)
    0x1488: v1488(0x1a9c) = CONST 
    0x148b: v148b_0 = CALLPRIVATE v1488(0x1a9c), v1481_2, v1486, v1481(0x148c)

    Begin block 0x148c
    prev=[0x1481], succ=[0x1a04d]
    =================================
    0x148d: v148d(0x4) = CONST 
    0x1490: v1490 = ADD vf6f, v148d(0x4)
    0x1491: v1491 = SLOAD v1490
    0x1492: v1492(0x0) = CONST 
    0x1496: MSTORE v1492(0x0), v1491
    0x1497: v1497(0xd) = CONST 
    0x1499: v1499(0x20) = CONST 
    0x149d: MSTORE v1499(0x20), v1497(0xd)
    0x149e: v149e(0x40) = CONST 
    0x14a2: v14a2 = SHA3 v1492(0x0), v149e(0x40)
    0x14a3: v14a3 = SLOAD v14a2
    0x14a4: v14a4(0x1) = CONST 
    0x14a6: v14a6(0xa0) = CONST 
    0x14a8: v14a8(0x2) = CONST 
    0x14aa: v14aa(0x10000000000000000000000000000000000000000) = EXP v14a8(0x2), v14a6(0xa0)
    0x14ab: v14ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14aa(0x10000000000000000000000000000000000000000), v14a4(0x1)
    0x14ac: v14ac = AND v14ab(0xffffffffffffffffffffffffffffffffffffffff), v14a3
    0x14ae: MSTORE v1492(0x0), v14ac
    0x14af: v14af(0x10) = CONST 
    0x14b3: MSTORE v1499(0x20), v14af(0x10)
    0x14b5: v14b5 = SHA3 v1492(0x0), v149e(0x40)
    0x14b6: v14b6 = SLOAD v14b5
    0x14ba: v14ba(0x14c7) = CONST 
    0x14be: v14be(0x1a04d) = CONST 
    0x14c3: v14c3(0x1a65) = CONST 
    0x14c6: v14c6_0 = CALLPRIVATE v14c3(0x1a65), v148b_0, v1228_0, v14be(0x1a04d)

    Begin block 0x1a04d
    prev=[0x148c], succ=[0x14c7]
    =================================
    0x1a04e: v1a04e(0x1a4b) = CONST 
    0x1a051: v1a051_0 = CALLPRIVATE v1a04e(0x1a4b), v14c6_0, v14b6, v14ba(0x14c7)

    Begin block 0x14c7
    prev=[0x1a04d], succ=[0x1a095]
    =================================
    0x14c7_0x6: v14c7_6 = PHI vfe9(0x1), v1008
    0x14c8: v14c8(0x4) = CONST 
    0x14cb: v14cb = ADD vf6f, v14c8(0x4)
    0x14cc: v14cc = SLOAD v14cb
    0x14cd: v14cd(0x0) = CONST 
    0x14d1: MSTORE v14cd(0x0), v14cc
    0x14d2: v14d2(0xd) = CONST 
    0x14d4: v14d4(0x20) = CONST 
    0x14d8: MSTORE v14d4(0x20), v14d2(0xd)
    0x14d9: v14d9(0x40) = CONST 
    0x14dd: v14dd = SHA3 v14cd(0x0), v14d9(0x40)
    0x14de: v14de = SLOAD v14dd
    0x14df: v14df(0x1) = CONST 
    0x14e1: v14e1(0xa0) = CONST 
    0x14e3: v14e3(0x2) = CONST 
    0x14e5: v14e5(0x10000000000000000000000000000000000000000) = EXP v14e3(0x2), v14e1(0xa0)
    0x14e6: v14e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14e5(0x10000000000000000000000000000000000000000), v14df(0x1)
    0x14e7: v14e7 = AND v14e6(0xffffffffffffffffffffffffffffffffffffffff), v14de
    0x14e9: MSTORE v14cd(0x0), v14e7
    0x14ea: v14ea(0x10) = CONST 
    0x14ed: MSTORE v14d4(0x20), v14ea(0x10)
    0x14f0: v14f0 = SHA3 v14cd(0x0), v14d9(0x40)
    0x14f4: SSTORE v14f0, v1a051_0
    0x14f7: MSTORE v14cd(0x0), v14c7_6
    0x14f8: v14f8(0xf) = CONST 
    0x14fb: MSTORE v14d4(0x20), v14f8(0xf)
    0x14fc: v14fc = SHA3 v14cd(0x0), v14d9(0x40)
    0x14fd: v14fd = SLOAD v14fc
    0x14fe: v14fe(0x5) = CONST 
    0x1500: v1500 = SLOAD v14fe(0x5)
    0x1501: v1501(0x151b) = CONST 
    0x1506: v1506(0x1a071) = CONST 
    0x150c: v150c(0x1a095) = CONST 
    0x1512: v1512(0x1a65) = CONST 
    0x1515: v1515_0 = CALLPRIVATE v1512(0x1a65), v1500, v1228_0, v150c(0x1a095)

    Begin block 0x1a095
    prev=[0x14c7], succ=[0x1a071]
    =================================
    0x1a096: v1a096(0x1a9c) = CONST 
    0x1a099: v1a099_0 = CALLPRIVATE v1a096(0x1a9c), v1515_0, v1228_0, v1506(0x1a071)

    Begin block 0x1a071
    prev=[0x1a095], succ=[0x151b]
    =================================
    0x1a072: v1a072(0x1a4b) = CONST 
    0x1a075: v1a075_0 = CALLPRIVATE v1a072(0x1a4b), v1a099_0, v14fd, v1501(0x151b)

    Begin block 0x151b
    prev=[0x1a071], succ=[0x1a0b9]
    =================================
    0x151b_0x6: v151b_6 = PHI vfe9(0x1), v1008
    0x151c: v151c(0x0) = CONST 
    0x1520: MSTORE v151c(0x0), v151b_6
    0x1521: v1521(0xf) = CONST 
    0x1523: v1523(0x20) = CONST 
    0x1525: MSTORE v1523(0x20), v1521(0xf)
    0x1526: v1526(0x40) = CONST 
    0x1529: v1529 = SHA3 v151c(0x0), v1526(0x40)
    0x152a: SSTORE v1529, v1a075_0
    0x152b: v152b(0x1a0b9) = CONST 
    0x152e: JUMP v152b(0x1a0b9)

    Begin block 0x1a0b9
    prev=[0x151b], succ=[]
    =================================
    0x1a0c3: RETURNPRIVATE vf44arg1

    Begin block 0x152f
    prev=[0x1476], succ=[0x1a107]
    =================================
    0x152f_0x2: v152f_2 = PHI v122c(0x0), v137a, v13ff_0
    0x152f_0x5: v152f_5 = PHI vfe9(0x1), v1008
    0x1530: v1530(0x0) = CONST 
    0x1534: MSTORE v1530(0x0), v152f_5
    0x1535: v1535(0xf) = CONST 
    0x1537: v1537(0x20) = CONST 
    0x1539: MSTORE v1537(0x20), v1535(0xf)
    0x153a: v153a(0x40) = CONST 
    0x153d: v153d = SHA3 v1530(0x0), v153a(0x40)
    0x153e: v153e = SLOAD v153d
    0x153f: v153f(0x1550) = CONST 
    0x1543: v1543(0x1a0e3) = CONST 
    0x1547: v1547(0x1a107) = CONST 
    0x154c: v154c(0x1a65) = CONST 
    0x154f: v154f_0 = CALLPRIVATE v154c(0x1a65), v152f_2, v1228_0, v1547(0x1a107)

    Begin block 0x1a107
    prev=[0x152f], succ=[0x1a0e3]
    =================================
    0x1a108: v1a108(0x1a9c) = CONST 
    0x1a10b: v1a10b_0 = CALLPRIVATE v1a108(0x1a9c), v154f_0, v1228_0, v1543(0x1a0e3)

    Begin block 0x1a0e3
    prev=[0x1a107], succ=[0x1550]
    =================================
    0x1a0e4: v1a0e4(0x1a4b) = CONST 
    0x1a0e7: v1a0e7_0 = CALLPRIVATE v1a0e4(0x1a4b), v1a10b_0, v153e, v153f(0x1550)

    Begin block 0x1550
    prev=[0x1a0e3], succ=[0x305fa]
    =================================
    0x1550_0x6: v1550_6 = PHI vfe9(0x1), v1008
    0x1551: v1551(0x0) = CONST 
    0x1555: MSTORE v1551(0x0), v1550_6
    0x1556: v1556(0xf) = CONST 
    0x1558: v1558(0x20) = CONST 
    0x155a: MSTORE v1558(0x20), v1556(0xf)
    0x155b: v155b(0x40) = CONST 
    0x155e: v155e = SHA3 v1551(0x0), v155b(0x40)
    0x155f: SSTORE v155e, v1a0e7_0
    0xae26: vae26(0x305fa) = CONST 
    0xae46: JUMP vae26(0x305fa)

    Begin block 0x305fa
    prev=[0x1550], succ=[]
    =================================
    0x30604: RETURNPRIVATE vf44arg1

    Begin block 0x12cd
    prev=[0x1239], succ=[0x1300, 0x1309]
    =================================
    0x12ce: v12ce(0x1) = CONST 
    0x12d1: v12d1 = ADD vf6f, v12ce(0x1)
    0x12d2: v12d2 = SLOAD v12d1
    0x12d3: v12d3(0x40) = CONST 
    0x12d5: v12d5 = MLOAD v12d3(0x40)
    0x12d6: v12d6(0x1) = CONST 
    0x12d8: v12d8(0xa0) = CONST 
    0x12da: v12da(0x2) = CONST 
    0x12dc: v12dc(0x10000000000000000000000000000000000000000) = EXP v12da(0x2), v12d8(0xa0)
    0x12dd: v12dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12dc(0x10000000000000000000000000000000000000000), v12d6(0x1)
    0x12e0: v12e0 = AND v12d2, v12dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x12e3: v12e3 = ISZERO v1238_0
    0x12e4: v12e4(0x8fc) = CONST 
    0x12e7: v12e7 = MUL v12e4(0x8fc), v12e3
    0x12eb: v12eb(0x0) = CONST 
    0x12f3: v12f3 = CALL v12e7, v12e0, v1238_0, v12d5, v12eb(0x0), v12d5, v12eb(0x0)
    0x12f9: v12f9 = ISZERO v12f3
    0x12fb: v12fb = ISZERO v12f9
    0x12fc: v12fc(0x1309) = CONST 
    0x12ff: JUMPI v12fc(0x1309), v12fb

    Begin block 0x1300
    prev=[0x12cd], succ=[]
    =================================
    0x1300: v1300 = RETURNDATASIZE 
    0x1301: v1301(0x0) = CONST 
    0x1304: RETURNDATACOPY v1301(0x0), v1301(0x0), v1300
    0x1305: v1305 = RETURNDATASIZE 
    0x1306: v1306(0x0) = CONST 
    0x1308: REVERT v1306(0x0), v1305

    Begin block 0x1309
    prev=[0x12cd], succ=[0x1357]
    =================================
    0x130c: v130c(0x1) = CONST 
    0x130f: v130f = ADD vf6f, v130c(0x1)
    0x1310: v1310 = SLOAD v130f
    0x1311: v1311(0x40) = CONST 
    0x1314: v1314 = MLOAD v1311(0x40)
    0x1317: MSTORE v1314, vf44arg0
    0x1318: v1318(0x20) = CONST 
    0x131b: v131b = ADD v1314, v1318(0x20)
    0x131e: MSTORE v131b, v1238_0
    0x1320: v1320 = MLOAD v1311(0x40)
    0x1321: v1321(0x1) = CONST 
    0x1323: v1323(0xa0) = CONST 
    0x1325: v1325(0x2) = CONST 
    0x1327: v1327(0x10000000000000000000000000000000000000000) = EXP v1325(0x2), v1323(0xa0)
    0x1328: v1328(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1327(0x10000000000000000000000000000000000000000), v1321(0x1)
    0x132b: v132b = AND v1310, v1328(0xffffffffffffffffffffffffffffffffffffffff)
    0x132f: v132f(0xd5d7a0b8fab07917df716174aaf5340f123e0000a7d112f8eb289229f0de7486) = CONST 
    0x1353: v1353 = SUB v1314, v1320
    0x1354: v1354 = ADD v1353, v1311(0x40)
    0x1356: LOG2 v1320, v1354, v132f(0xd5d7a0b8fab07917df716174aaf5340f123e0000a7d112f8eb289229f0de7486), v132b
    0x9a26: v9a26(0x1357) = CONST 
    0x9a46: JUMP v9a26(0x1357)

}

