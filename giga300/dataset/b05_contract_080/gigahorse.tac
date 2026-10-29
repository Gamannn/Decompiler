// ---- Gigahorse recovered facts ----
// Contract: b05_contract_080
// Public functions (26):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   bank1()  [0xda11f709]
//   bank1Val()  [0x402456c0]
//   bank2()  [0xd001425a]
//   bank2Val()  [0xea149ab5]
//   bankValReserve()  [0x3f94904a]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   earnedEthWei()  [0x786ef70a]
//   fallback()  [0x00000000]
//   icoState()  [0x44f38756]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   name()  [0x6fdde03]
//   nextRoundReserve()  [0xca5541c1]
//   owner()  [0x8da5cb5b]
//   setBank(address,address)  [0xfaf5115f]
//   soldShitWei()  [0x662c16d0]
//   startIco()  [0x89311e6f]
//   stopIco()  [0x7b274afc]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdrawEther()  [0x7362377b]
// Storage (16 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xf_0_0]
// Access-guarded functions (3):
//   approve(address,uint256) guarded by 0x5
//   decreaseApproval(address,uint256) guarded by 0x5
//   setBank(address,address) guarded by stor0x6_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x39690]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x29290: v29290(0x39690) = CONST 
    0x292b0: JUMPI v29290(0x39690), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x3a090]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x29c90: v29c90(0x3a090) = CONST 
    0x29cb0: JUMPI v29c90(0x3a090), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x3aa90]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x2a690: v2a690(0x3aa90) = CONST 
    0x2a6b0: JUMPI v2a690(0x3aa90), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x3b490]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x2b090: v2b090(0x3b490) = CONST 
    0x2b0b0: JUMPI v2b090(0x3b490), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x3be90]
    =================================
    0x57: v57(0x23b872dd) = CONST 
    0x5c: v5c = EQ v57(0x23b872dd), v34
    0x2ba90: v2ba90(0x3be90) = CONST 
    0x2bab0: JUMPI v2ba90(0x3be90), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x3c890]
    =================================
    0x62: v62(0x313ce567) = CONST 
    0x67: v67 = EQ v62(0x313ce567), v34
    0x2c490: v2c490(0x3c890) = CONST 
    0x2c4b0: JUMPI v2c490(0x3c890), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x3d290]
    =================================
    0x6d: v6d(0x3f94904a) = CONST 
    0x72: v72 = EQ v6d(0x3f94904a), v34
    0x2ce90: v2ce90(0x3d290) = CONST 
    0x2ceb0: JUMPI v2ce90(0x3d290), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x3dc90]
    =================================
    0x78: v78(0x402456c0) = CONST 
    0x7d: v7d = EQ v78(0x402456c0), v34
    0x2d890: v2d890(0x3dc90) = CONST 
    0x2d8b0: JUMPI v2d890(0x3dc90), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x3e690]
    =================================
    0x83: v83(0x44f38756) = CONST 
    0x88: v88 = EQ v83(0x44f38756), v34
    0x2e290: v2e290(0x3e690) = CONST 
    0x2e2b0: JUMPI v2e290(0x3e690), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x3f090]
    =================================
    0x8e: v8e(0x66188463) = CONST 
    0x93: v93 = EQ v8e(0x66188463), v34
    0x2ec90: v2ec90(0x3f090) = CONST 
    0x2ecb0: JUMPI v2ec90(0x3f090), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x3fa90]
    =================================
    0x99: v99(0x662c16d0) = CONST 
    0x9e: v9e = EQ v99(0x662c16d0), v34
    0x2f690: v2f690(0x3fa90) = CONST 
    0x2f6b0: JUMPI v2f690(0x3fa90), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x40490]
    =================================
    0xa4: va4(0x70a08231) = CONST 
    0xa9: va9 = EQ va4(0x70a08231), v34
    0x30090: v30090(0x40490) = CONST 
    0x300b0: JUMPI v30090(0x40490), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x40e90]
    =================================
    0xaf: vaf(0x7362377b) = CONST 
    0xb4: vb4 = EQ vaf(0x7362377b), v34
    0x30a90: v30a90(0x40e90) = CONST 
    0x30ab0: JUMPI v30a90(0x40e90), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x41890]
    =================================
    0xba: vba(0x786ef70a) = CONST 
    0xbf: vbf = EQ vba(0x786ef70a), v34
    0x31490: v31490(0x41890) = CONST 
    0x314b0: JUMPI v31490(0x41890), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x42290]
    =================================
    0xc5: vc5(0x7b274afc) = CONST 
    0xca: vca = EQ vc5(0x7b274afc), v34
    0x31e90: v31e90(0x42290) = CONST 
    0x31eb0: JUMPI v31e90(0x42290), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x42c90]
    =================================
    0xd0: vd0(0x89311e6f) = CONST 
    0xd5: vd5 = EQ vd0(0x89311e6f), v34
    0x32890: v32890(0x42c90) = CONST 
    0x328b0: JUMPI v32890(0x42c90), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x43690]
    =================================
    0xdb: vdb(0x8da5cb5b) = CONST 
    0xe0: ve0 = EQ vdb(0x8da5cb5b), v34
    0x33290: v33290(0x43690) = CONST 
    0x332b0: JUMPI v33290(0x43690), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x44090]
    =================================
    0xe6: ve6(0x95d89b41) = CONST 
    0xeb: veb = EQ ve6(0x95d89b41), v34
    0x33c90: v33c90(0x44090) = CONST 
    0x33cb0: JUMPI v33c90(0x44090), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x44a90]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0x34690: v34690(0x44a90) = CONST 
    0x346b0: JUMPI v34690(0x44a90), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x45490]
    =================================
    0xfc: vfc(0xca5541c1) = CONST 
    0x101: v101 = EQ vfc(0xca5541c1), v34
    0x35090: v35090(0x45490) = CONST 
    0x350b0: JUMPI v35090(0x45490), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x45e90]
    =================================
    0x107: v107(0xd001425a) = CONST 
    0x10c: v10c = EQ v107(0xd001425a), v34
    0x35a90: v35a90(0x45e90) = CONST 
    0x35ab0: JUMPI v35a90(0x45e90), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x46890]
    =================================
    0x112: v112(0xd73dd623) = CONST 
    0x117: v117 = EQ v112(0xd73dd623), v34
    0x36490: v36490(0x46890) = CONST 
    0x364b0: JUMPI v36490(0x46890), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x47290]
    =================================
    0x11d: v11d(0xda11f709) = CONST 
    0x122: v122 = EQ v11d(0xda11f709), v34
    0x36e90: v36e90(0x47290) = CONST 
    0x36eb0: JUMPI v36e90(0x47290), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x47c90]
    =================================
    0x128: v128(0xdd62ed3e) = CONST 
    0x12d: v12d = EQ v128(0xdd62ed3e), v34
    0x37890: v37890(0x47c90) = CONST 
    0x378b0: JUMPI v37890(0x47c90), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x48690]
    =================================
    0x133: v133(0xea149ab5) = CONST 
    0x138: v138 = EQ v133(0xea149ab5), v34
    0x38290: v38290(0x48690) = CONST 
    0x382b0: JUMPI v38290(0x48690), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x39690, 0x49090]
    =================================
    0x13e: v13e(0xfaf5115f) = CONST 
    0x143: v143 = EQ v13e(0xfaf5115f), v34
    0x38c90: v38c90(0x49090) = CONST 
    0x38cb0: JUMPI v38c90(0x49090), v143

    Begin block 0x39690
    prev=[0x0, 0x13d], succ=[]
    =================================
    0x396b0: v396b0(0x148) = CONST 
    0x396d0: CALLPRIVATE v396b0(0x148)

    Begin block 0x49090
    prev=[0x13d], succ=[]
    =================================
    0x490b0: v490b0(0x564) = CONST 
    0x490d0: CALLPRIVATE v490b0(0x564)

    Begin block 0x48690
    prev=[0x132], succ=[]
    =================================
    0x486b0: v486b0(0x54f) = CONST 
    0x486d0: CALLPRIVATE v486b0(0x54f)

    Begin block 0x47c90
    prev=[0x127], succ=[]
    =================================
    0x47cb0: v47cb0(0x528) = CONST 
    0x47cd0: CALLPRIVATE v47cb0(0x528)

    Begin block 0x47290
    prev=[0x11c], succ=[]
    =================================
    0x472b0: v472b0(0x513) = CONST 
    0x472d0: CALLPRIVATE v472b0(0x513)

    Begin block 0x46890
    prev=[0x111], succ=[]
    =================================
    0x468b0: v468b0(0x4ef) = CONST 
    0x468d0: CALLPRIVATE v468b0(0x4ef)

    Begin block 0x45e90
    prev=[0x106], succ=[]
    =================================
    0x45eb0: v45eb0(0x4da) = CONST 
    0x45ed0: CALLPRIVATE v45eb0(0x4da)

    Begin block 0x45490
    prev=[0xfb], succ=[]
    =================================
    0x454b0: v454b0(0x4c5) = CONST 
    0x454d0: CALLPRIVATE v454b0(0x4c5)

    Begin block 0x44a90
    prev=[0xf0], succ=[]
    =================================
    0x44ab0: v44ab0(0x4a1) = CONST 
    0x44ad0: CALLPRIVATE v44ab0(0x4a1)

    Begin block 0x44090
    prev=[0xe5], succ=[]
    =================================
    0x440b0: v440b0(0x48c) = CONST 
    0x440d0: CALLPRIVATE v440b0(0x48c)

    Begin block 0x43690
    prev=[0xda], succ=[]
    =================================
    0x436b0: v436b0(0x45b) = CONST 
    0x436d0: CALLPRIVATE v436b0(0x45b)

    Begin block 0x42c90
    prev=[0xcf], succ=[]
    =================================
    0x42cb0: v42cb0(0x446) = CONST 
    0x42cd0: CALLPRIVATE v42cb0(0x446)

    Begin block 0x42290
    prev=[0xc4], succ=[]
    =================================
    0x422b0: v422b0(0x431) = CONST 
    0x422d0: CALLPRIVATE v422b0(0x431)

    Begin block 0x41890
    prev=[0xb9], succ=[]
    =================================
    0x418b0: v418b0(0x41c) = CONST 
    0x418d0: CALLPRIVATE v418b0(0x41c)

    Begin block 0x40e90
    prev=[0xae], succ=[]
    =================================
    0x40eb0: v40eb0(0x405) = CONST 
    0x40ed0: CALLPRIVATE v40eb0(0x405)

    Begin block 0x40490
    prev=[0xa3], succ=[]
    =================================
    0x404b0: v404b0(0x3e4) = CONST 
    0x404d0: CALLPRIVATE v404b0(0x3e4)

    Begin block 0x3fa90
    prev=[0x98], succ=[]
    =================================
    0x3fab0: v3fab0(0x3cf) = CONST 
    0x3fad0: CALLPRIVATE v3fab0(0x3cf)

    Begin block 0x3f090
    prev=[0x8d], succ=[]
    =================================
    0x3f0b0: v3f0b0(0x3ab) = CONST 
    0x3f0d0: CALLPRIVATE v3f0b0(0x3ab)

    Begin block 0x3e690
    prev=[0x82], succ=[]
    =================================
    0x3e6b0: v3e6b0(0x372) = CONST 
    0x3e6d0: CALLPRIVATE v3e6b0(0x372)

    Begin block 0x3dc90
    prev=[0x77], succ=[]
    =================================
    0x3dcb0: v3dcb0(0x35d) = CONST 
    0x3dcd0: CALLPRIVATE v3dcb0(0x35d)

    Begin block 0x3d290
    prev=[0x6c], succ=[]
    =================================
    0x3d2b0: v3d2b0(0x348) = CONST 
    0x3d2d0: CALLPRIVATE v3d2b0(0x348)

    Begin block 0x3c890
    prev=[0x61], succ=[]
    =================================
    0x3c8b0: v3c8b0(0x31d) = CONST 
    0x3c8d0: CALLPRIVATE v3c8b0(0x31d)

    Begin block 0x3be90
    prev=[0x56], succ=[]
    =================================
    0x3beb0: v3beb0(0x2f3) = CONST 
    0x3bed0: CALLPRIVATE v3beb0(0x2f3)

    Begin block 0x3b490
    prev=[0x4b], succ=[]
    =================================
    0x3b4b0: v3b4b0(0x2cc) = CONST 
    0x3b4d0: CALLPRIVATE v3b4b0(0x2cc)

    Begin block 0x3aa90
    prev=[0x40], succ=[]
    =================================
    0x3aab0: v3aab0(0x294) = CONST 
    0x3aad0: CALLPRIVATE v3aab0(0x294)

    Begin block 0x3a090
    prev=[0xd], succ=[]
    =================================
    0x3a0b0: v3a0b0(0x20a) = CONST 
    0x3a0d0: CALLPRIVATE v3a0b0(0x20a)

}

function fallback()() public {
    Begin block 0x148
    prev=[], succ=[0x169, 0x16a]
    =================================
    0x149: v149(0xe) = CONST 
    0x14b: v14b = SLOAD v149(0xe)
    0x14c: v14c(0x0) = CONST 
    0x14f: v14f = CALLVALUE 
    0x150: v150 = ADD v14f, v14b
    0x152: v152(0x2) = CONST 
    0x155: v155 = DIV v150, v152(0x2)
    0x158: v158(0x1) = CONST 
    0x15a: v15a(0xf) = CONST 
    0x15c: v15c = SLOAD v15a(0xf)
    0x15d: v15d(0xff) = CONST 
    0x15f: v15f = AND v15d(0xff), v15c
    0x160: v160(0x2) = CONST 
    0x163: v163 = GT v15f, v160(0x2)
    0x164: v164 = ISZERO v163
    0x165: v165(0x16a) = CONST 
    0x168: JUMPI v165(0x16a), v164

    Begin block 0x169
    prev=[0x148], succ=[]
    =================================
    0x169: THROW 

    Begin block 0x16a
    prev=[0x148], succ=[0x172, 0x17e]
    =================================
    0x16b: v16b = EQ v15f, v158(0x1)
    0x16d: v16d = ISZERO v16b
    0x16e: v16e(0x17e) = CONST 
    0x171: JUMPI v16e(0x17e), v16d

    Begin block 0x172
    prev=[0x16a], succ=[0x17e]
    =================================
    0x173: v173(0x3) = CONST 
    0x175: v175 = SLOAD v173(0x3)
    0x176: v176(0x2) = CONST 
    0x179: v179 = DIV v175, v176(0x2)
    0x17a: v17a(0x8) = CONST 
    0x17c: v17c = SLOAD v17a(0x8)
    0x17d: v17d = LT v17c, v179
    0x1ade: v1ade(0x17e) = CONST 
    0x1afe: JUMP v1ade(0x17e)

    Begin block 0x17e
    prev=[0x16a, 0x172], succ=[0x184, 0x1aa]
    =================================
    0x17e_0x0: v17e_0 = PHI v16b, v17d
    0x17f: v17f = ISZERO v17e_0
    0x180: v180(0x1aa) = CONST 
    0x183: JUMPI v180(0x1aa), v17f

    Begin block 0x184
    prev=[0x17e], succ=[0x1af]
    =================================
    0x184: v184 = CALLER 
    0x185: v185(0x0) = CONST 
    0x189: MSTORE v185(0x0), v184
    0x18a: v18a(0x4) = CONST 
    0x18c: v18c(0x20) = CONST 
    0x18e: MSTORE v18c(0x20), v18a(0x4)
    0x18f: v18f(0x40) = CONST 
    0x192: v192 = SHA3 v185(0x0), v18f(0x40)
    0x194: v194 = SLOAD v192
    0x195: v195 = CALLVALUE 
    0x198: v198 = ADD v195, v194
    0x19b: SSTORE v192, v198
    0x19c: v19c(0x8) = CONST 
    0x19f: v19f = SLOAD v19c(0x8)
    0x1a1: v1a1 = ADD v195, v19f
    0x1a3: SSTORE v19c(0x8), v1a1
    0x1a6: v1a6(0x1af) = CONST 
    0x1a9: JUMP v1a6(0x1af)

    Begin block 0x1af
    prev=[0x184], succ=[]
    =================================
    0x1b0: v1b0(0x40) = CONST 
    0x1b3: v1b3 = MLOAD v1b0(0x40)
    0x1b6: MSTORE v1b3, v195
    0x1b8: v1b8 = MLOAD v1b0(0x40)
    0x1b9: v1b9(0x0) = CONST 
    0x1bc: v1bc = CALLER 
    0x1be: v1be(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1e2: v1e2 = SUB v1b3, v1b8
    0x1e3: v1e3(0x20) = CONST 
    0x1e5: v1e5 = ADD v1e3(0x20), v1e2
    0x1e7: LOG3 v1b8, v1e5, v1be(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1bc, v1b9(0x0)
    0x1e8: v1e8(0x7) = CONST 
    0x1eb: v1eb = SLOAD v1e8(0x7)
    0x1ec: v1ec = CALLVALUE 
    0x1ed: v1ed = ADD v1ec, v1eb
    0x1ef: SSTORE v1e8(0x7), v1ed
    0x1f0: v1f0(0xc) = CONST 
    0x1f3: v1f3 = SLOAD v1f0(0xc)
    0x1f5: v1f5 = ADD v155, v1f3
    0x1f7: SSTORE v1f0(0xc), v1f5
    0x1f8: v1f8(0xd) = CONST 
    0x1fb: v1fb = SLOAD v1f8(0xd)
    0x1fd: v1fd = ADD v155, v1fb
    0x1ff: SSTORE v1f8(0xd), v1fd
    0x200: v200(0x2) = CONST 
    0x202: v202 = MUL v200(0x2), v155
    0x204: v204 = SUB v150, v202
    0x205: v205(0xe) = CONST 
    0x207: SSTORE v205(0xe), v204
    0x209: STOP 

    Begin block 0x1aa
    prev=[0x17e], succ=[]
    =================================
    0x1ab: v1ab(0x0) = CONST 
    0x1ae: REVERT v1ab(0x0), v1ab(0x0)

}

function name()() public {
    Begin block 0x20a
    prev=[], succ=[0x212, 0x216]
    =================================
    0x20b: v20b = CALLVALUE 
    0x20d: v20d = ISZERO v20b
    0x20e: v20e(0x216) = CONST 
    0x211: JUMPI v20e(0x216), v20d

    Begin block 0x212
    prev=[0x20a], succ=[]
    =================================
    0x212: v212(0x0) = CONST 
    0x215: REVERT v212(0x0), v212(0x0)

    Begin block 0x216
    prev=[0x20a], succ=[0xfe1c]
    =================================
    0x218: v218(0xfe1c) = CONST 
    0x21b: v21b(0x58b) = CONST 
    0x21e: v21e_0, v21e_1 = CALLPRIVATE v21b(0x58b), v218(0xfe1c)

    Begin block 0xfe1c
    prev=[0x216], succ=[0x2410x20a]
    =================================
    0xfe1d: vfe1d(0x40) = CONST 
    0xfe20: vfe20 = MLOAD vfe1d(0x40)
    0xfe21: vfe21(0x20) = CONST 
    0xfe25: MSTORE vfe20, vfe21(0x20)
    0xfe27: vfe27 = MLOAD v21e_0
    0xfe2a: vfe2a = ADD vfe20, vfe21(0x20)
    0xfe2b: MSTORE vfe2a, vfe27
    0xfe2d: vfe2d = MLOAD v21e_0
    0xfe34: vfe34 = ADD vfe20, vfe1d(0x40)
    0xfe37: vfe37 = ADD v21e_0, vfe21(0x20)
    0xfe3c: vfe3c(0x0) = CONST 
    0x120db: v120db(0x241) = CONST 
    0x120fb: JUMP v120db(0x241)

    Begin block 0x2410x20a
    prev=[0xfe1c, 0x24a0x20a], succ=[0x24a0x20a, 0x2590x20a]
    =================================
    0x2410x20a_0x0: v24120a_0 = PHI vfe3c(0x0), v20a254
    0x2440x20a: v20a244 = LT v24120a_0, vfe2d
    0x2450x20a: v20a245 = ISZERO v20a244
    0x2460x20a: v20a246(0x259) = CONST 
    0x2490x20a: JUMPI v20a246(0x259), v20a245

    Begin block 0x24a0x20a
    prev=[0x2410x20a], succ=[0x2410x20a]
    =================================
    0x24a0x20a_0x0: v24a20a_0 = PHI vfe3c(0x0), v20a254
    0x24c0x20a: v20a24c = ADD v24a20a_0, vfe37
    0x24d0x20a: v20a24d = MLOAD v20a24c
    0x2500x20a: v20a250 = ADD v24a20a_0, vfe34
    0x2510x20a: MSTORE v20a250, v20a24d
    0x2520x20a: v20a252(0x20) = CONST 
    0x2540x20a: v20a254 = ADD v20a252(0x20), v24a20a_0
    0x2550x20a: v20a255(0x241) = CONST 
    0x2580x20a: JUMP v20a255(0x241)

    Begin block 0x2590x20a
    prev=[0x2410x20a], succ=[0x26d0x20a, 0x2860x20a]
    =================================
    0x2620x20a: v20a262 = ADD vfe2d, vfe34
    0x2640x20a: v20a264(0x1f) = CONST 
    0x2660x20a: v20a266 = AND v20a264(0x1f), vfe2d
    0x2680x20a: v20a268 = ISZERO v20a266
    0x2690x20a: v20a269(0x286) = CONST 
    0x26c0x20a: JUMPI v20a269(0x286), v20a268

    Begin block 0x26d0x20a
    prev=[0x2590x20a], succ=[0x2860x20a]
    =================================
    0x26f0x20a: v20a26f = SUB v20a262, v20a266
    0x2710x20a: v20a271 = MLOAD v20a26f
    0x2720x20a: v20a272(0x1) = CONST 
    0x2750x20a: v20a275(0x20) = CONST 
    0x2770x20a: v20a277 = SUB v20a275(0x20), v20a266
    0x2780x20a: v20a278(0x100) = CONST 
    0x27b0x20a: v20a27b = EXP v20a278(0x100), v20a277
    0x27c0x20a: v20a27c = SUB v20a27b, v20a272(0x1)
    0x27d0x20a: v20a27d = NOT v20a27c
    0x27e0x20a: v20a27e = AND v20a27d, v20a271
    0x2800x20a: MSTORE v20a26f, v20a27e
    0x2810x20a: v20a281(0x20) = CONST 
    0x2830x20a: v20a283 = ADD v20a281(0x20), v20a26f
    0x2ede0x20a: v20a2ede(0x286) = CONST 
    0x2efe0x20a: JUMP v20a2ede(0x286)

    Begin block 0x2860x20a
    prev=[0x2590x20a, 0x26d0x20a], succ=[]
    =================================
    0x2860x20a_0x1: v28620a_1 = PHI v20a283, v20a262
    0x28c0x20a: v20a28c(0x40) = CONST 
    0x28e0x20a: v20a28e = MLOAD v20a28c(0x40)
    0x2910x20a: v20a291 = SUB v28620a_1, v20a28e
    0x2930x20a: RETURN v20a28e, v20a291

}

function approve(address,uint256)() public {
    Begin block 0x294
    prev=[], succ=[0x29c, 0x2a0]
    =================================
    0x295: v295 = CALLVALUE 
    0x297: v297 = ISZERO v295
    0x298: v298(0x2a0) = CONST 
    0x29b: JUMPI v298(0x2a0), v297

    Begin block 0x29c
    prev=[0x294], succ=[]
    =================================
    0x29c: v29c(0x0) = CONST 
    0x29f: REVERT v29c(0x0), v29c(0x0)

    Begin block 0x2a0
    prev=[0x294], succ=[0x619]
    =================================
    0x2a2: v2a2(0x1211b) = CONST 
    0x2a5: v2a5(0x1) = CONST 
    0x2a7: v2a7(0xa0) = CONST 
    0x2a9: v2a9(0x2) = CONST 
    0x2ab: v2ab(0x10000000000000000000000000000000000000000) = EXP v2a9(0x2), v2a7(0xa0)
    0x2ac: v2ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ab(0x10000000000000000000000000000000000000000), v2a5(0x1)
    0x2ad: v2ad(0x4) = CONST 
    0x2af: v2af = CALLDATALOAD v2ad(0x4)
    0x2b0: v2b0 = AND v2af, v2ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x2b1: v2b1(0x24) = CONST 
    0x2b3: v2b3 = CALLDATALOAD v2b1(0x24)
    0x2b4: v2b4(0x619) = CONST 
    0x2b7: JUMP v2b4(0x619)

    Begin block 0x619
    prev=[0x2a0], succ=[0x623, 0x649]
    =================================
    0x61a: v61a(0x0) = CONST 
    0x61d: v61d = ISZERO v2b3
    0x61f: v61f(0x649) = CONST 
    0x622: JUMPI v61f(0x649), v61d

    Begin block 0x623
    prev=[0x619], succ=[0x649]
    =================================
    0x624: v624 = CALLER 
    0x625: v625(0x0) = CONST 
    0x629: MSTORE v625(0x0), v624
    0x62a: v62a(0x5) = CONST 
    0x62c: v62c(0x20) = CONST 
    0x630: MSTORE v62c(0x20), v62a(0x5)
    0x631: v631(0x40) = CONST 
    0x635: v635 = SHA3 v625(0x0), v631(0x40)
    0x636: v636(0x1) = CONST 
    0x638: v638(0xa0) = CONST 
    0x63a: v63a(0x2) = CONST 
    0x63c: v63c(0x10000000000000000000000000000000000000000) = EXP v63a(0x2), v638(0xa0)
    0x63d: v63d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63c(0x10000000000000000000000000000000000000000), v636(0x1)
    0x63f: v63f = AND v2b0, v63d(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: MSTORE v625(0x0), v63f
    0x644: MSTORE v62c(0x20), v635
    0x646: v646 = SHA3 v625(0x0), v631(0x40)
    0x647: v647 = SLOAD v646
    0x648: v648 = ISZERO v647
    0x4cde: v4cde(0x649) = CONST 
    0x4cfe: JUMP v4cde(0x649)

    Begin block 0x649
    prev=[0x619, 0x623], succ=[0x650, 0x654]
    =================================
    0x649_0x0: v649_0 = PHI v61d, v648
    0x64a: v64a = ISZERO v649_0
    0x64b: v64b = ISZERO v64a
    0x64c: v64c(0x654) = CONST 
    0x64f: JUMPI v64c(0x654), v64b

    Begin block 0x650
    prev=[0x649], succ=[]
    =================================
    0x650: v650(0x0) = CONST 
    0x653: REVERT v650(0x0), v650(0x0)

    Begin block 0x654
    prev=[0x649], succ=[0x1211b]
    =================================
    0x655: v655 = CALLER 
    0x656: v656(0x0) = CONST 
    0x65a: MSTORE v656(0x0), v655
    0x65b: v65b(0x5) = CONST 
    0x65d: v65d(0x20) = CONST 
    0x661: MSTORE v65d(0x20), v65b(0x5)
    0x662: v662(0x40) = CONST 
    0x666: v666 = SHA3 v656(0x0), v662(0x40)
    0x667: v667(0x1) = CONST 
    0x669: v669(0xa0) = CONST 
    0x66b: v66b(0x2) = CONST 
    0x66d: v66d(0x10000000000000000000000000000000000000000) = EXP v66b(0x2), v669(0xa0)
    0x66e: v66e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66d(0x10000000000000000000000000000000000000000), v667(0x1)
    0x670: v670 = AND v2b0, v66e(0xffffffffffffffffffffffffffffffffffffffff)
    0x673: MSTORE v656(0x0), v670
    0x676: MSTORE v65d(0x20), v666
    0x67a: v67a = SHA3 v656(0x0), v662(0x40)
    0x67d: SSTORE v67a, v2b3
    0x67f: v67f = MLOAD v662(0x40)
    0x682: MSTORE v67f, v2b3
    0x684: v684 = MLOAD v662(0x40)
    0x688: v688(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x6ad: v6ad = SUB v67f, v684
    0x6b0: v6b0 = ADD v65d(0x20), v6ad
    0x6b2: LOG3 v684, v6b0, v688(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v655, v670
    0x6b4: v6b4(0x1) = CONST 
    0x6ba: JUMP v2a2(0x1211b)

    Begin block 0x1211b
    prev=[0x654], succ=[]
    =================================
    0x1211c: v1211c(0x40) = CONST 
    0x1211f: v1211f = MLOAD v1211c(0x40)
    0x12121: v12121 = ISZERO v6b4(0x1)
    0x12122: v12122 = ISZERO v12121
    0x12124: MSTORE v1211f, v12122
    0x12125: v12125 = MLOAD v1211c(0x40)
    0x12129: v12129 = SUB v1211f, v12125
    0x1212a: v1212a(0x20) = CONST 
    0x1212c: v1212c = ADD v1212a(0x20), v12129
    0x1212e: RETURN v12125, v1212c

}

function totalSupply()() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d4, 0x2d8]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2cf: v2cf = ISZERO v2cd
    0x2d0: v2d0(0x2d8) = CONST 
    0x2d3: JUMPI v2d0(0x2d8), v2cf

    Begin block 0x2d4
    prev=[0x2cc], succ=[]
    =================================
    0x2d4: v2d4(0x0) = CONST 
    0x2d7: REVERT v2d4(0x0), v2d4(0x0)

    Begin block 0x2d8
    prev=[0x2cc], succ=[0x6bb]
    =================================
    0x2da: v2da(0x1214e) = CONST 
    0x2dd: v2dd(0x6bb) = CONST 
    0x2e0: JUMP v2dd(0x6bb)

    Begin block 0x6bb
    prev=[0x2d8], succ=[0x1214e]
    =================================
    0x6bc: v6bc(0x3) = CONST 
    0x6be: v6be = SLOAD v6bc(0x3)
    0x6c0: JUMP v2da(0x1214e)

    Begin block 0x1214e
    prev=[0x6bb], succ=[]
    =================================
    0x1214f: v1214f(0x40) = CONST 
    0x12152: v12152 = MLOAD v1214f(0x40)
    0x12155: MSTORE v12152, v6be
    0x12156: v12156 = MLOAD v1214f(0x40)
    0x1215a: v1215a = SUB v12152, v12156
    0x1215b: v1215b(0x20) = CONST 
    0x1215d: v1215d = ADD v1215b(0x20), v1215a
    0x1215f: RETURN v12156, v1215d

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2f3
    prev=[], succ=[0x2fb, 0x2ff]
    =================================
    0x2f4: v2f4 = CALLVALUE 
    0x2f6: v2f6 = ISZERO v2f4
    0x2f7: v2f7(0x2ff) = CONST 
    0x2fa: JUMPI v2f7(0x2ff), v2f6

    Begin block 0x2fb
    prev=[0x2f3], succ=[]
    =================================
    0x2fb: v2fb(0x0) = CONST 
    0x2fe: REVERT v2fb(0x0), v2fb(0x0)

    Begin block 0x2ff
    prev=[0x2f3], succ=[0x6c1]
    =================================
    0x301: v301(0x1217f) = CONST 
    0x304: v304(0x1) = CONST 
    0x306: v306(0xa0) = CONST 
    0x308: v308(0x2) = CONST 
    0x30a: v30a(0x10000000000000000000000000000000000000000) = EXP v308(0x2), v306(0xa0)
    0x30b: v30b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30a(0x10000000000000000000000000000000000000000), v304(0x1)
    0x30c: v30c(0x4) = CONST 
    0x30e: v30e = CALLDATALOAD v30c(0x4)
    0x310: v310 = AND v30b(0xffffffffffffffffffffffffffffffffffffffff), v30e
    0x312: v312(0x24) = CONST 
    0x314: v314 = CALLDATALOAD v312(0x24)
    0x315: v315 = AND v314, v30b(0xffffffffffffffffffffffffffffffffffffffff)
    0x316: v316(0x44) = CONST 
    0x318: v318 = CALLDATALOAD v316(0x44)
    0x319: v319(0x6c1) = CONST 
    0x31c: JUMP v319(0x6c1)

    Begin block 0x6c1
    prev=[0x2ff], succ=[0x703]
    =================================
    0x6c2: v6c2(0x1) = CONST 
    0x6c4: v6c4(0xa0) = CONST 
    0x6c6: v6c6(0x2) = CONST 
    0x6c8: v6c8(0x10000000000000000000000000000000000000000) = EXP v6c6(0x2), v6c4(0xa0)
    0x6c9: v6c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c8(0x10000000000000000000000000000000000000000), v6c2(0x1)
    0x6cb: v6cb = AND v310, v6c9(0xffffffffffffffffffffffffffffffffffffffff)
    0x6cc: v6cc(0x0) = CONST 
    0x6d0: MSTORE v6cc(0x0), v6cb
    0x6d1: v6d1(0x5) = CONST 
    0x6d3: v6d3(0x20) = CONST 
    0x6d7: MSTORE v6d3(0x20), v6d1(0x5)
    0x6d8: v6d8(0x40) = CONST 
    0x6dc: v6dc = SHA3 v6cc(0x0), v6d8(0x40)
    0x6dd: v6dd = CALLER 
    0x6df: MSTORE v6cc(0x0), v6dd
    0x6e1: MSTORE v6d3(0x20), v6dc
    0x6e4: v6e4 = SHA3 v6cc(0x0), v6d8(0x40)
    0x6e5: v6e5 = SLOAD v6e4
    0x6e8: MSTORE v6cc(0x0), v6cb
    0x6e9: v6e9(0x4) = CONST 
    0x6ed: MSTORE v6d3(0x20), v6e9(0x4)
    0x6ef: v6ef = SHA3 v6cc(0x0), v6d8(0x40)
    0x6f0: v6f0 = SLOAD v6ef
    0x6f4: v6f4(0x703) = CONST 
    0x6f9: v6f9(0xffffffff) = CONST 
    0x6fe: v6fe(0xd15) = CONST 
    0x701: v701(0xd15) = AND v6fe(0xd15), v6f9(0xffffffff)
    0x702: v702_0 = CALLPRIVATE v701(0xd15), v318, v6f0, v6f4(0x703)

    Begin block 0x703
    prev=[0x6c1], succ=[0x738]
    =================================
    0x704: v704(0x1) = CONST 
    0x706: v706(0xa0) = CONST 
    0x708: v708(0x2) = CONST 
    0x70a: v70a(0x10000000000000000000000000000000000000000) = EXP v708(0x2), v706(0xa0)
    0x70b: v70b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70a(0x10000000000000000000000000000000000000000), v704(0x1)
    0x70e: v70e = AND v310, v70b(0xffffffffffffffffffffffffffffffffffffffff)
    0x70f: v70f(0x0) = CONST 
    0x713: MSTORE v70f(0x0), v70e
    0x714: v714(0x4) = CONST 
    0x716: v716(0x20) = CONST 
    0x718: MSTORE v716(0x20), v714(0x4)
    0x719: v719(0x40) = CONST 
    0x71d: v71d = SHA3 v70f(0x0), v719(0x40)
    0x721: SSTORE v71d, v702_0
    0x724: v724 = AND v315, v70b(0xffffffffffffffffffffffffffffffffffffffff)
    0x726: MSTORE v70f(0x0), v724
    0x727: v727 = SHA3 v70f(0x0), v719(0x40)
    0x728: v728 = SLOAD v727
    0x729: v729(0x738) = CONST 
    0x72e: v72e(0xffffffff) = CONST 
    0x733: v733(0xd2b) = CONST 
    0x736: v736(0xd2b) = AND v733(0xd2b), v72e(0xffffffff)
    0x737: v737_0 = CALLPRIVATE v736(0xd2b), v318, v728, v729(0x738)

    Begin block 0x738
    prev=[0x703], succ=[0x761]
    =================================
    0x739: v739(0x1) = CONST 
    0x73b: v73b(0xa0) = CONST 
    0x73d: v73d(0x2) = CONST 
    0x73f: v73f(0x10000000000000000000000000000000000000000) = EXP v73d(0x2), v73b(0xa0)
    0x740: v740(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73f(0x10000000000000000000000000000000000000000), v739(0x1)
    0x742: v742 = AND v315, v740(0xffffffffffffffffffffffffffffffffffffffff)
    0x743: v743(0x0) = CONST 
    0x747: MSTORE v743(0x0), v742
    0x748: v748(0x4) = CONST 
    0x74a: v74a(0x20) = CONST 
    0x74c: MSTORE v74a(0x20), v748(0x4)
    0x74d: v74d(0x40) = CONST 
    0x750: v750 = SHA3 v743(0x0), v74d(0x40)
    0x751: SSTORE v750, v737_0
    0x752: v752(0x761) = CONST 
    0x757: v757(0xffffffff) = CONST 
    0x75c: v75c(0xd15) = CONST 
    0x75f: v75f(0xd15) = AND v75c(0xd15), v757(0xffffffff)
    0x760: v760_0 = CALLPRIVATE v75f(0xd15), v318, v6e5, v752(0x761)

    Begin block 0x761
    prev=[0x738], succ=[0x1217f]
    =================================
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x2) = CONST 
    0x768: v768(0x10000000000000000000000000000000000000000) = EXP v766(0x2), v764(0xa0)
    0x769: v769(0xffffffffffffffffffffffffffffffffffffffff) = SUB v768(0x10000000000000000000000000000000000000000), v762(0x1)
    0x76c: v76c = AND v310, v769(0xffffffffffffffffffffffffffffffffffffffff)
    0x76d: v76d(0x0) = CONST 
    0x771: MSTORE v76d(0x0), v76c
    0x772: v772(0x5) = CONST 
    0x774: v774(0x20) = CONST 
    0x778: MSTORE v774(0x20), v772(0x5)
    0x779: v779(0x40) = CONST 
    0x77d: v77d = SHA3 v76d(0x0), v779(0x40)
    0x77e: v77e = CALLER 
    0x780: MSTORE v76d(0x0), v77e
    0x782: MSTORE v774(0x20), v77d
    0x786: v786 = SHA3 v76d(0x0), v779(0x40)
    0x78a: SSTORE v786, v760_0
    0x78c: v78c = MLOAD v779(0x40)
    0x78f: MSTORE v78c, v318
    0x791: v791 = MLOAD v779(0x40)
    0x794: v794 = AND v315, v769(0xffffffffffffffffffffffffffffffffffffffff)
    0x798: v798(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x7bd: v7bd = SUB v78c, v791
    0x7c0: v7c0 = ADD v774(0x20), v7bd
    0x7c2: LOG3 v791, v7c0, v798(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v76c, v794
    0x7c4: v7c4(0x1) = CONST 
    0x7cc: JUMP v301(0x1217f)

    Begin block 0x1217f
    prev=[0x761], succ=[]
    =================================
    0x12180: v12180(0x40) = CONST 
    0x12183: v12183 = MLOAD v12180(0x40)
    0x12185: v12185 = ISZERO v7c4(0x1)
    0x12186: v12186 = ISZERO v12185
    0x12188: MSTORE v12183, v12186
    0x12189: v12189 = MLOAD v12180(0x40)
    0x1218d: v1218d = SUB v12183, v12189
    0x1218e: v1218e(0x20) = CONST 
    0x12190: v12190 = ADD v1218e(0x20), v1218d
    0x12192: RETURN v12189, v12190

}

function decimals()() public {
    Begin block 0x31d
    prev=[], succ=[0x325, 0x329]
    =================================
    0x31e: v31e = CALLVALUE 
    0x320: v320 = ISZERO v31e
    0x321: v321(0x329) = CONST 
    0x324: JUMPI v321(0x329), v320

    Begin block 0x325
    prev=[0x31d], succ=[]
    =================================
    0x325: v325(0x0) = CONST 
    0x328: REVERT v325(0x0), v325(0x0)

    Begin block 0x329
    prev=[0x31d], succ=[0x7cd]
    =================================
    0x32b: v32b(0x332) = CONST 
    0x32e: v32e(0x7cd) = CONST 
    0x331: JUMP v32e(0x7cd)

    Begin block 0x7cd
    prev=[0x329], succ=[0x332]
    =================================
    0x7ce: v7ce(0x2) = CONST 
    0x7d0: v7d0 = SLOAD v7ce(0x2)
    0x7d1: v7d1(0xff) = CONST 
    0x7d3: v7d3 = AND v7d1(0xff), v7d0
    0x7d5: JUMP v32b(0x332)

    Begin block 0x332
    prev=[0x7cd], succ=[]
    =================================
    0x333: v333(0x40) = CONST 
    0x336: v336 = MLOAD v333(0x40)
    0x337: v337(0xff) = CONST 
    0x33b: v33b = AND v7d3, v337(0xff)
    0x33d: MSTORE v336, v33b
    0x33e: v33e = MLOAD v333(0x40)
    0x342: v342 = SUB v336, v33e
    0x343: v343(0x20) = CONST 
    0x345: v345 = ADD v343(0x20), v342
    0x347: RETURN v33e, v345

}

function bankValReserve()() public {
    Begin block 0x348
    prev=[], succ=[0x350, 0x354]
    =================================
    0x349: v349 = CALLVALUE 
    0x34b: v34b = ISZERO v349
    0x34c: v34c(0x354) = CONST 
    0x34f: JUMPI v34c(0x354), v34b

    Begin block 0x350
    prev=[0x348], succ=[]
    =================================
    0x350: v350(0x0) = CONST 
    0x353: REVERT v350(0x0), v350(0x0)

    Begin block 0x354
    prev=[0x348], succ=[0x7d6]
    =================================
    0x356: v356(0x121b2) = CONST 
    0x359: v359(0x7d6) = CONST 
    0x35c: JUMP v359(0x7d6)

    Begin block 0x7d6
    prev=[0x354], succ=[0x121b2]
    =================================
    0x7d7: v7d7(0xe) = CONST 
    0x7d9: v7d9 = SLOAD v7d7(0xe)
    0x7db: JUMP v356(0x121b2)

    Begin block 0x121b2
    prev=[0x7d6], succ=[]
    =================================
    0x121b3: v121b3(0x40) = CONST 
    0x121b6: v121b6 = MLOAD v121b3(0x40)
    0x121b9: MSTORE v121b6, v7d9
    0x121ba: v121ba = MLOAD v121b3(0x40)
    0x121be: v121be = SUB v121b6, v121ba
    0x121bf: v121bf(0x20) = CONST 
    0x121c1: v121c1 = ADD v121bf(0x20), v121be
    0x121c3: RETURN v121ba, v121c1

}

function bank1Val()() public {
    Begin block 0x35d
    prev=[], succ=[0x365, 0x369]
    =================================
    0x35e: v35e = CALLVALUE 
    0x360: v360 = ISZERO v35e
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35d], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x35d], succ=[0x7dc]
    =================================
    0x36b: v36b(0x121e3) = CONST 
    0x36e: v36e(0x7dc) = CONST 
    0x371: JUMP v36e(0x7dc)

    Begin block 0x7dc
    prev=[0x369], succ=[0x121e3]
    =================================
    0x7dd: v7dd(0xc) = CONST 
    0x7df: v7df = SLOAD v7dd(0xc)
    0x7e1: JUMP v36b(0x121e3)

    Begin block 0x121e3
    prev=[0x7dc], succ=[]
    =================================
    0x121e4: v121e4(0x40) = CONST 
    0x121e7: v121e7 = MLOAD v121e4(0x40)
    0x121ea: MSTORE v121e7, v7df
    0x121eb: v121eb = MLOAD v121e4(0x40)
    0x121ef: v121ef = SUB v121e7, v121eb
    0x121f0: v121f0(0x20) = CONST 
    0x121f2: v121f2 = ADD v121f0(0x20), v121ef
    0x121f4: RETURN v121eb, v121f2

}

function icoState()() public {
    Begin block 0x372
    prev=[], succ=[0x37a, 0x37e]
    =================================
    0x373: v373 = CALLVALUE 
    0x375: v375 = ISZERO v373
    0x376: v376(0x37e) = CONST 
    0x379: JUMPI v376(0x37e), v375

    Begin block 0x37a
    prev=[0x372], succ=[]
    =================================
    0x37a: v37a(0x0) = CONST 
    0x37d: REVERT v37a(0x0), v37a(0x0)

    Begin block 0x37e
    prev=[0x372], succ=[0x7e2]
    =================================
    0x380: v380(0x387) = CONST 
    0x383: v383(0x7e2) = CONST 
    0x386: JUMP v383(0x7e2)

    Begin block 0x7e2
    prev=[0x37e], succ=[0x387]
    =================================
    0x7e3: v7e3(0xf) = CONST 
    0x7e5: v7e5 = SLOAD v7e3(0xf)
    0x7e6: v7e6(0xff) = CONST 
    0x7e8: v7e8 = AND v7e6(0xff), v7e5
    0x7ea: JUMP v380(0x387)

    Begin block 0x387
    prev=[0x7e2], succ=[0x396, 0x397]
    =================================
    0x388: v388(0x40) = CONST 
    0x38a: v38a = MLOAD v388(0x40)
    0x38d: v38d(0x2) = CONST 
    0x390: v390 = GT v7e8, v38d(0x2)
    0x391: v391 = ISZERO v390
    0x392: v392(0x397) = CONST 
    0x395: JUMPI v392(0x397), v391

    Begin block 0x396
    prev=[0x387], succ=[]
    =================================
    0x396: THROW 

    Begin block 0x397
    prev=[0x387], succ=[]
    =================================
    0x398: v398(0xff) = CONST 
    0x39a: v39a = AND v398(0xff), v7e8
    0x39c: MSTORE v38a, v39a
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = ADD v39d(0x20), v38a
    0x3a3: v3a3(0x40) = CONST 
    0x3a5: v3a5 = MLOAD v3a3(0x40)
    0x3a8: v3a8 = SUB v39f, v3a5
    0x3aa: RETURN v3a5, v3a8

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3ab
    prev=[], succ=[0x3b3, 0x3b7]
    =================================
    0x3ac: v3ac = CALLVALUE 
    0x3ae: v3ae = ISZERO v3ac
    0x3af: v3af(0x3b7) = CONST 
    0x3b2: JUMPI v3af(0x3b7), v3ae

    Begin block 0x3b3
    prev=[0x3ab], succ=[]
    =================================
    0x3b3: v3b3(0x0) = CONST 
    0x3b6: REVERT v3b3(0x0), v3b3(0x0)

    Begin block 0x3b7
    prev=[0x3ab], succ=[0x7eb]
    =================================
    0x3b9: v3b9(0x12214) = CONST 
    0x3bc: v3bc(0x1) = CONST 
    0x3be: v3be(0xa0) = CONST 
    0x3c0: v3c0(0x2) = CONST 
    0x3c2: v3c2(0x10000000000000000000000000000000000000000) = EXP v3c0(0x2), v3be(0xa0)
    0x3c3: v3c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c2(0x10000000000000000000000000000000000000000), v3bc(0x1)
    0x3c4: v3c4(0x4) = CONST 
    0x3c6: v3c6 = CALLDATALOAD v3c4(0x4)
    0x3c7: v3c7 = AND v3c6, v3c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c8: v3c8(0x24) = CONST 
    0x3ca: v3ca = CALLDATALOAD v3c8(0x24)
    0x3cb: v3cb(0x7eb) = CONST 
    0x3ce: JUMP v3cb(0x7eb)

    Begin block 0x7eb
    prev=[0x3b7], succ=[0x818, 0x840]
    =================================
    0x7ec: v7ec = CALLER 
    0x7ed: v7ed(0x0) = CONST 
    0x7f1: MSTORE v7ed(0x0), v7ec
    0x7f2: v7f2(0x5) = CONST 
    0x7f4: v7f4(0x20) = CONST 
    0x7f8: MSTORE v7f4(0x20), v7f2(0x5)
    0x7f9: v7f9(0x40) = CONST 
    0x7fd: v7fd = SHA3 v7ed(0x0), v7f9(0x40)
    0x7fe: v7fe(0x1) = CONST 
    0x800: v800(0xa0) = CONST 
    0x802: v802(0x2) = CONST 
    0x804: v804(0x10000000000000000000000000000000000000000) = EXP v802(0x2), v800(0xa0)
    0x805: v805(0xffffffffffffffffffffffffffffffffffffffff) = SUB v804(0x10000000000000000000000000000000000000000), v7fe(0x1)
    0x807: v807 = AND v3c7, v805(0xffffffffffffffffffffffffffffffffffffffff)
    0x809: MSTORE v7ed(0x0), v807
    0x80c: MSTORE v7f4(0x20), v7fd
    0x80e: v80e = SHA3 v7ed(0x0), v7f9(0x40)
    0x80f: v80f = SLOAD v80e
    0x812: v812 = GT v3ca, v80f
    0x813: v813 = ISZERO v812
    0x814: v814(0x840) = CONST 
    0x817: JUMPI v814(0x840), v813

    Begin block 0x818
    prev=[0x7eb], succ=[0x875]
    =================================
    0x818: v818 = CALLER 
    0x819: v819(0x0) = CONST 
    0x81d: MSTORE v819(0x0), v818
    0x81e: v81e(0x5) = CONST 
    0x820: v820(0x20) = CONST 
    0x824: MSTORE v820(0x20), v81e(0x5)
    0x825: v825(0x40) = CONST 
    0x829: v829 = SHA3 v819(0x0), v825(0x40)
    0x82a: v82a(0x1) = CONST 
    0x82c: v82c(0xa0) = CONST 
    0x82e: v82e(0x2) = CONST 
    0x830: v830(0x10000000000000000000000000000000000000000) = EXP v82e(0x2), v82c(0xa0)
    0x831: v831(0xffffffffffffffffffffffffffffffffffffffff) = SUB v830(0x10000000000000000000000000000000000000000), v82a(0x1)
    0x833: v833 = AND v3c7, v831(0xffffffffffffffffffffffffffffffffffffffff)
    0x835: MSTORE v819(0x0), v833
    0x838: MSTORE v820(0x20), v829
    0x83a: v83a = SHA3 v819(0x0), v825(0x40)
    0x83b: SSTORE v83a, v819(0x0)
    0x83c: v83c(0x875) = CONST 
    0x83f: JUMP v83c(0x875)

    Begin block 0x875
    prev=[0x818, 0x850], succ=[0x12214]
    =================================
    0x876: v876 = CALLER 
    0x877: v877(0x0) = CONST 
    0x87b: MSTORE v877(0x0), v876
    0x87c: v87c(0x5) = CONST 
    0x87e: v87e(0x20) = CONST 
    0x882: MSTORE v87e(0x20), v87c(0x5)
    0x883: v883(0x40) = CONST 
    0x887: v887 = SHA3 v877(0x0), v883(0x40)
    0x888: v888(0x1) = CONST 
    0x88a: v88a(0xa0) = CONST 
    0x88c: v88c(0x2) = CONST 
    0x88e: v88e(0x10000000000000000000000000000000000000000) = EXP v88c(0x2), v88a(0xa0)
    0x88f: v88f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v88e(0x10000000000000000000000000000000000000000), v888(0x1)
    0x891: v891 = AND v3c7, v88f(0xffffffffffffffffffffffffffffffffffffffff)
    0x894: MSTORE v877(0x0), v891
    0x897: MSTORE v87e(0x20), v887
    0x89b: v89b = SHA3 v877(0x0), v883(0x40)
    0x89c: v89c = SLOAD v89b
    0x89e: v89e = MLOAD v883(0x40)
    0x8a1: MSTORE v89e, v89c
    0x8a3: v8a3 = MLOAD v883(0x40)
    0x8a7: v8a7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8cc: v8cc = SUB v89e, v8a3
    0x8cf: v8cf = ADD v87e(0x20), v8cc
    0x8d1: LOG3 v8a3, v8cf, v8a7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v876, v891
    0x8d3: v8d3(0x1) = CONST 
    0x8da: JUMP v3b9(0x12214)

    Begin block 0x12214
    prev=[0x875], succ=[]
    =================================
    0x12215: v12215(0x40) = CONST 
    0x12218: v12218 = MLOAD v12215(0x40)
    0x1221a: v1221a = ISZERO v8d3(0x1)
    0x1221b: v1221b = ISZERO v1221a
    0x1221d: MSTORE v12218, v1221b
    0x1221e: v1221e = MLOAD v12215(0x40)
    0x12222: v12222 = SUB v12218, v1221e
    0x12223: v12223(0x20) = CONST 
    0x12225: v12225 = ADD v12223(0x20), v12222
    0x12227: RETURN v1221e, v12225

    Begin block 0x840
    prev=[0x7eb], succ=[0x850]
    =================================
    0x841: v841(0x850) = CONST 
    0x846: v846(0xffffffff) = CONST 
    0x84b: v84b(0xd15) = CONST 
    0x84e: v84e(0xd15) = AND v84b(0xd15), v846(0xffffffff)
    0x84f: v84f_0 = CALLPRIVATE v84e(0xd15), v3ca, v80f, v841(0x850)

    Begin block 0x850
    prev=[0x840], succ=[0x875]
    =================================
    0x851: v851 = CALLER 
    0x852: v852(0x0) = CONST 
    0x856: MSTORE v852(0x0), v851
    0x857: v857(0x5) = CONST 
    0x859: v859(0x20) = CONST 
    0x85d: MSTORE v859(0x20), v857(0x5)
    0x85e: v85e(0x40) = CONST 
    0x862: v862 = SHA3 v852(0x0), v85e(0x40)
    0x863: v863(0x1) = CONST 
    0x865: v865(0xa0) = CONST 
    0x867: v867(0x2) = CONST 
    0x869: v869(0x10000000000000000000000000000000000000000) = EXP v867(0x2), v865(0xa0)
    0x86a: v86a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v869(0x10000000000000000000000000000000000000000), v863(0x1)
    0x86c: v86c = AND v3c7, v86a(0xffffffffffffffffffffffffffffffffffffffff)
    0x86e: MSTORE v852(0x0), v86c
    0x871: MSTORE v859(0x20), v862
    0x873: v873 = SHA3 v852(0x0), v85e(0x40)
    0x874: SSTORE v873, v84f_0
    0x56de: v56de(0x875) = CONST 
    0x56fe: JUMP v56de(0x875)

}

function soldShitWei()() public {
    Begin block 0x3cf
    prev=[], succ=[0x3d7, 0x3db]
    =================================
    0x3d0: v3d0 = CALLVALUE 
    0x3d2: v3d2 = ISZERO v3d0
    0x3d3: v3d3(0x3db) = CONST 
    0x3d6: JUMPI v3d3(0x3db), v3d2

    Begin block 0x3d7
    prev=[0x3cf], succ=[]
    =================================
    0x3d7: v3d7(0x0) = CONST 
    0x3da: REVERT v3d7(0x0), v3d7(0x0)

    Begin block 0x3db
    prev=[0x3cf], succ=[0x8db]
    =================================
    0x3dd: v3dd(0x12247) = CONST 
    0x3e0: v3e0(0x8db) = CONST 
    0x3e3: JUMP v3e0(0x8db)

    Begin block 0x8db
    prev=[0x3db], succ=[0x12247]
    =================================
    0x8dc: v8dc(0x8) = CONST 
    0x8de: v8de = SLOAD v8dc(0x8)
    0x8e0: JUMP v3dd(0x12247)

    Begin block 0x12247
    prev=[0x8db], succ=[]
    =================================
    0x12248: v12248(0x40) = CONST 
    0x1224b: v1224b = MLOAD v12248(0x40)
    0x1224e: MSTORE v1224b, v8de
    0x1224f: v1224f = MLOAD v12248(0x40)
    0x12253: v12253 = SUB v1224b, v1224f
    0x12254: v12254(0x20) = CONST 
    0x12256: v12256 = ADD v12254(0x20), v12253
    0x12258: RETURN v1224f, v12256

}

function balanceOf(address)() public {
    Begin block 0x3e4
    prev=[], succ=[0x3ec, 0x3f0]
    =================================
    0x3e5: v3e5 = CALLVALUE 
    0x3e7: v3e7 = ISZERO v3e5
    0x3e8: v3e8(0x3f0) = CONST 
    0x3eb: JUMPI v3e8(0x3f0), v3e7

    Begin block 0x3ec
    prev=[0x3e4], succ=[]
    =================================
    0x3ec: v3ec(0x0) = CONST 
    0x3ef: REVERT v3ec(0x0), v3ec(0x0)

    Begin block 0x3f0
    prev=[0x3e4], succ=[0x8e1]
    =================================
    0x3f2: v3f2(0x12278) = CONST 
    0x3f5: v3f5(0x1) = CONST 
    0x3f7: v3f7(0xa0) = CONST 
    0x3f9: v3f9(0x2) = CONST 
    0x3fb: v3fb(0x10000000000000000000000000000000000000000) = EXP v3f9(0x2), v3f7(0xa0)
    0x3fc: v3fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3fb(0x10000000000000000000000000000000000000000), v3f5(0x1)
    0x3fd: v3fd(0x4) = CONST 
    0x3ff: v3ff = CALLDATALOAD v3fd(0x4)
    0x400: v400 = AND v3ff, v3fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x401: v401(0x8e1) = CONST 
    0x404: JUMP v401(0x8e1)

    Begin block 0x8e1
    prev=[0x3f0], succ=[0x12278]
    =================================
    0x8e2: v8e2(0x1) = CONST 
    0x8e4: v8e4(0xa0) = CONST 
    0x8e6: v8e6(0x2) = CONST 
    0x8e8: v8e8(0x10000000000000000000000000000000000000000) = EXP v8e6(0x2), v8e4(0xa0)
    0x8e9: v8e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e8(0x10000000000000000000000000000000000000000), v8e2(0x1)
    0x8ea: v8ea = AND v8e9(0xffffffffffffffffffffffffffffffffffffffff), v400
    0x8eb: v8eb(0x0) = CONST 
    0x8ef: MSTORE v8eb(0x0), v8ea
    0x8f0: v8f0(0x4) = CONST 
    0x8f2: v8f2(0x20) = CONST 
    0x8f4: MSTORE v8f2(0x20), v8f0(0x4)
    0x8f5: v8f5(0x40) = CONST 
    0x8f8: v8f8 = SHA3 v8eb(0x0), v8f5(0x40)
    0x8f9: v8f9 = SLOAD v8f8
    0x8fb: JUMP v3f2(0x12278)

    Begin block 0x12278
    prev=[0x8e1], succ=[]
    =================================
    0x12279: v12279(0x40) = CONST 
    0x1227c: v1227c = MLOAD v12279(0x40)
    0x1227f: MSTORE v1227c, v8f9
    0x12280: v12280 = MLOAD v12279(0x40)
    0x12284: v12284 = SUB v1227c, v12280
    0x12285: v12285(0x20) = CONST 
    0x12287: v12287 = ADD v12285(0x20), v12284
    0x12289: RETURN v12280, v12287

}

function withdrawEther()() public {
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
    prev=[0x405], succ=[0x122a9]
    =================================
    0x413: v413(0x122a9) = CONST 
    0x416: v416(0x8fc) = CONST 
    0x419: CALLPRIVATE v416(0x8fc), v413(0x122a9)

    Begin block 0x122a9
    prev=[0x411], succ=[]
    =================================
    0x122aa: STOP 

}

function earnedEthWei()() public {
    Begin block 0x41c
    prev=[], succ=[0x424, 0x428]
    =================================
    0x41d: v41d = CALLVALUE 
    0x41f: v41f = ISZERO v41d
    0x420: v420(0x428) = CONST 
    0x423: JUMPI v420(0x428), v41f

    Begin block 0x424
    prev=[0x41c], succ=[]
    =================================
    0x424: v424(0x0) = CONST 
    0x427: REVERT v424(0x0), v424(0x0)

    Begin block 0x428
    prev=[0x41c], succ=[0x9d8]
    =================================
    0x42a: v42a(0x122ca) = CONST 
    0x42d: v42d(0x9d8) = CONST 
    0x430: JUMP v42d(0x9d8)

    Begin block 0x9d8
    prev=[0x428], succ=[0x122ca]
    =================================
    0x9d9: v9d9(0x7) = CONST 
    0x9db: v9db = SLOAD v9d9(0x7)
    0x9dd: JUMP v42a(0x122ca)

    Begin block 0x122ca
    prev=[0x9d8], succ=[]
    =================================
    0x122cb: v122cb(0x40) = CONST 
    0x122ce: v122ce = MLOAD v122cb(0x40)
    0x122d1: MSTORE v122ce, v9db
    0x122d2: v122d2 = MLOAD v122cb(0x40)
    0x122d6: v122d6 = SUB v122ce, v122d2
    0x122d7: v122d7(0x20) = CONST 
    0x122d9: v122d9 = ADD v122d7(0x20), v122d6
    0x122db: RETURN v122d2, v122d9

}

function stopIco()() public {
    Begin block 0x431
    prev=[], succ=[0x439, 0x43d]
    =================================
    0x432: v432 = CALLVALUE 
    0x434: v434 = ISZERO v432
    0x435: v435(0x43d) = CONST 
    0x438: JUMPI v435(0x43d), v434

    Begin block 0x439
    prev=[0x431], succ=[]
    =================================
    0x439: v439(0x0) = CONST 
    0x43c: REVERT v439(0x0), v439(0x0)

    Begin block 0x43d
    prev=[0x431], succ=[0x122fb]
    =================================
    0x43f: v43f(0x122fb) = CONST 
    0x442: v442(0x9de) = CONST 
    0x445: CALLPRIVATE v442(0x9de), v43f(0x122fb)

    Begin block 0x122fb
    prev=[0x43d], succ=[]
    =================================
    0x122fc: STOP 

}

function startIco()() public {
    Begin block 0x446
    prev=[], succ=[0x44e, 0x452]
    =================================
    0x447: v447 = CALLVALUE 
    0x449: v449 = ISZERO v447
    0x44a: v44a(0x452) = CONST 
    0x44d: JUMPI v44a(0x452), v449

    Begin block 0x44e
    prev=[0x446], succ=[]
    =================================
    0x44e: v44e(0x0) = CONST 
    0x451: REVERT v44e(0x0), v44e(0x0)

    Begin block 0x452
    prev=[0x446], succ=[0x1231c]
    =================================
    0x454: v454(0x1231c) = CONST 
    0x457: v457(0xa0c) = CONST 
    0x45a: CALLPRIVATE v457(0xa0c), v454(0x1231c)

    Begin block 0x1231c
    prev=[0x452], succ=[]
    =================================
    0x1231d: STOP 

}

function owner()() public {
    Begin block 0x45b
    prev=[], succ=[0x463, 0x467]
    =================================
    0x45c: v45c = CALLVALUE 
    0x45e: v45e = ISZERO v45c
    0x45f: v45f(0x467) = CONST 
    0x462: JUMPI v45f(0x467), v45e

    Begin block 0x463
    prev=[0x45b], succ=[]
    =================================
    0x463: v463(0x0) = CONST 
    0x466: REVERT v463(0x0), v463(0x0)

    Begin block 0x467
    prev=[0x45b], succ=[0xa36]
    =================================
    0x469: v469(0x1233d) = CONST 
    0x46c: v46c(0xa36) = CONST 
    0x46f: JUMP v46c(0xa36)

    Begin block 0xa36
    prev=[0x467], succ=[0x1233d]
    =================================
    0xa37: va37(0x6) = CONST 
    0xa39: va39 = SLOAD va37(0x6)
    0xa3a: va3a(0x1) = CONST 
    0xa3c: va3c(0xa0) = CONST 
    0xa3e: va3e(0x2) = CONST 
    0xa40: va40(0x10000000000000000000000000000000000000000) = EXP va3e(0x2), va3c(0xa0)
    0xa41: va41(0xffffffffffffffffffffffffffffffffffffffff) = SUB va40(0x10000000000000000000000000000000000000000), va3a(0x1)
    0xa42: va42 = AND va41(0xffffffffffffffffffffffffffffffffffffffff), va39
    0xa44: JUMP v469(0x1233d)

    Begin block 0x1233d
    prev=[0xa36], succ=[]
    =================================
    0x1233e: v1233e(0x40) = CONST 
    0x12341: v12341 = MLOAD v1233e(0x40)
    0x12342: v12342(0x1) = CONST 
    0x12344: v12344(0xa0) = CONST 
    0x12346: v12346(0x2) = CONST 
    0x12348: v12348(0x10000000000000000000000000000000000000000) = EXP v12346(0x2), v12344(0xa0)
    0x12349: v12349(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12348(0x10000000000000000000000000000000000000000), v12342(0x1)
    0x1234c: v1234c = AND va42, v12349(0xffffffffffffffffffffffffffffffffffffffff)
    0x1234e: MSTORE v12341, v1234c
    0x1234f: v1234f = MLOAD v1233e(0x40)
    0x12353: v12353 = SUB v12341, v1234f
    0x12354: v12354(0x20) = CONST 
    0x12356: v12356 = ADD v12354(0x20), v12353
    0x12358: RETURN v1234f, v12356

}

function symbol()() public {
    Begin block 0x48c
    prev=[], succ=[0x494, 0x498]
    =================================
    0x48d: v48d = CALLVALUE 
    0x48f: v48f = ISZERO v48d
    0x490: v490(0x498) = CONST 
    0x493: JUMPI v490(0x498), v48f

    Begin block 0x494
    prev=[0x48c], succ=[]
    =================================
    0x494: v494(0x0) = CONST 
    0x497: REVERT v494(0x0), v494(0x0)

    Begin block 0x498
    prev=[0x48c], succ=[0x12378]
    =================================
    0x49a: v49a(0x12378) = CONST 
    0x49d: v49d(0xa45) = CONST 
    0x4a0: v4a0_0, v4a0_1 = CALLPRIVATE v49d(0xa45), v49a(0x12378)

    Begin block 0x12378
    prev=[0x498], succ=[0x2410x48c]
    =================================
    0x12379: v12379(0x40) = CONST 
    0x1237c: v1237c = MLOAD v12379(0x40)
    0x1237d: v1237d(0x20) = CONST 
    0x12381: MSTORE v1237c, v1237d(0x20)
    0x12383: v12383 = MLOAD v4a0_0
    0x12386: v12386 = ADD v1237c, v1237d(0x20)
    0x12387: MSTORE v12386, v12383
    0x12389: v12389 = MLOAD v4a0_0
    0x12390: v12390 = ADD v1237c, v12379(0x40)
    0x12393: v12393 = ADD v4a0_0, v1237d(0x20)
    0x12398: v12398(0x0) = CONST 
    0x14637: v14637(0x241) = CONST 
    0x14657: JUMP v14637(0x241)

    Begin block 0x2410x48c
    prev=[0x12378, 0x24a0x48c], succ=[0x2590x48c, 0x24a0x48c]
    =================================
    0x2410x48c_0x0: v24148c_0 = PHI v12398(0x0), v48c254
    0x2440x48c: v48c244 = LT v24148c_0, v12389
    0x2450x48c: v48c245 = ISZERO v48c244
    0x2460x48c: v48c246(0x259) = CONST 
    0x2490x48c: JUMPI v48c246(0x259), v48c245

    Begin block 0x2590x48c
    prev=[0x2410x48c], succ=[0x26d0x48c, 0x2860x48c]
    =================================
    0x2620x48c: v48c262 = ADD v12389, v12390
    0x2640x48c: v48c264(0x1f) = CONST 
    0x2660x48c: v48c266 = AND v48c264(0x1f), v12389
    0x2680x48c: v48c268 = ISZERO v48c266
    0x2690x48c: v48c269(0x286) = CONST 
    0x26c0x48c: JUMPI v48c269(0x286), v48c268

    Begin block 0x26d0x48c
    prev=[0x2590x48c], succ=[0x2860x48c]
    =================================
    0x26f0x48c: v48c26f = SUB v48c262, v48c266
    0x2710x48c: v48c271 = MLOAD v48c26f
    0x2720x48c: v48c272(0x1) = CONST 
    0x2750x48c: v48c275(0x20) = CONST 
    0x2770x48c: v48c277 = SUB v48c275(0x20), v48c266
    0x2780x48c: v48c278(0x100) = CONST 
    0x27b0x48c: v48c27b = EXP v48c278(0x100), v48c277
    0x27c0x48c: v48c27c = SUB v48c27b, v48c272(0x1)
    0x27d0x48c: v48c27d = NOT v48c27c
    0x27e0x48c: v48c27e = AND v48c27d, v48c271
    0x2800x48c: MSTORE v48c26f, v48c27e
    0x2810x48c: v48c281(0x20) = CONST 
    0x2830x48c: v48c283 = ADD v48c281(0x20), v48c26f
    0x2ede0x48c: v48c2ede(0x286) = CONST 
    0x2efe0x48c: JUMP v48c2ede(0x286)

    Begin block 0x2860x48c
    prev=[0x2590x48c, 0x26d0x48c], succ=[]
    =================================
    0x2860x48c_0x1: v28648c_1 = PHI v48c283, v48c262
    0x28c0x48c: v48c28c(0x40) = CONST 
    0x28e0x48c: v48c28e = MLOAD v48c28c(0x40)
    0x2910x48c: v48c291 = SUB v28648c_1, v48c28e
    0x2930x48c: RETURN v48c28e, v48c291

    Begin block 0x24a0x48c
    prev=[0x2410x48c], succ=[0x2410x48c]
    =================================
    0x24a0x48c_0x0: v24a48c_0 = PHI v12398(0x0), v48c254
    0x24c0x48c: v48c24c = ADD v24a48c_0, v12393
    0x24d0x48c: v48c24d = MLOAD v48c24c
    0x2500x48c: v48c250 = ADD v24a48c_0, v12390
    0x2510x48c: MSTORE v48c250, v48c24d
    0x2520x48c: v48c252(0x20) = CONST 
    0x2540x48c: v48c254 = ADD v48c252(0x20), v24a48c_0
    0x2550x48c: v48c255(0x241) = CONST 
    0x2580x48c: JUMP v48c255(0x241)

}

function transfer(address,uint256)() public {
    Begin block 0x4a1
    prev=[], succ=[0x4a9, 0x4ad]
    =================================
    0x4a2: v4a2 = CALLVALUE 
    0x4a4: v4a4 = ISZERO v4a2
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x4a1], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x4a1], succ=[0xa9f]
    =================================
    0x4af: v4af(0x14677) = CONST 
    0x4b2: v4b2(0x1) = CONST 
    0x4b4: v4b4(0xa0) = CONST 
    0x4b6: v4b6(0x2) = CONST 
    0x4b8: v4b8(0x10000000000000000000000000000000000000000) = EXP v4b6(0x2), v4b4(0xa0)
    0x4b9: v4b9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b8(0x10000000000000000000000000000000000000000), v4b2(0x1)
    0x4ba: v4ba(0x4) = CONST 
    0x4bc: v4bc = CALLDATALOAD v4ba(0x4)
    0x4bd: v4bd = AND v4bc, v4b9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4be: v4be(0x24) = CONST 
    0x4c0: v4c0 = CALLDATALOAD v4be(0x24)
    0x4c1: v4c1(0xa9f) = CONST 
    0x4c4: JUMP v4c1(0xa9f)

    Begin block 0xa9f
    prev=[0x4ad], succ=[0xabf]
    =================================
    0xaa0: vaa0 = CALLER 
    0xaa1: vaa1(0x0) = CONST 
    0xaa5: MSTORE vaa1(0x0), vaa0
    0xaa6: vaa6(0x4) = CONST 
    0xaa8: vaa8(0x20) = CONST 
    0xaaa: MSTORE vaa8(0x20), vaa6(0x4)
    0xaab: vaab(0x40) = CONST 
    0xaae: vaae = SHA3 vaa1(0x0), vaab(0x40)
    0xaaf: vaaf = SLOAD vaae
    0xab0: vab0(0xabf) = CONST 
    0xab5: vab5(0xffffffff) = CONST 
    0xaba: vaba(0xd15) = CONST 
    0xabd: vabd(0xd15) = AND vaba(0xd15), vab5(0xffffffff)
    0xabe: vabe_0 = CALLPRIVATE vabd(0xd15), v4c0, vaaf, vab0(0xabf)

    Begin block 0xabf
    prev=[0xa9f], succ=[0xaf1]
    =================================
    0xac0: vac0 = CALLER 
    0xac1: vac1(0x0) = CONST 
    0xac5: MSTORE vac1(0x0), vac0
    0xac6: vac6(0x4) = CONST 
    0xac8: vac8(0x20) = CONST 
    0xaca: MSTORE vac8(0x20), vac6(0x4)
    0xacb: vacb(0x40) = CONST 
    0xacf: vacf = SHA3 vac1(0x0), vacb(0x40)
    0xad3: SSTORE vacf, vabe_0
    0xad4: vad4(0x1) = CONST 
    0xad6: vad6(0xa0) = CONST 
    0xad8: vad8(0x2) = CONST 
    0xada: vada(0x10000000000000000000000000000000000000000) = EXP vad8(0x2), vad6(0xa0)
    0xadb: vadb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vada(0x10000000000000000000000000000000000000000), vad4(0x1)
    0xadd: vadd = AND v4bd, vadb(0xffffffffffffffffffffffffffffffffffffffff)
    0xadf: MSTORE vac1(0x0), vadd
    0xae0: vae0 = SHA3 vac1(0x0), vacb(0x40)
    0xae1: vae1 = SLOAD vae0
    0xae2: vae2(0xaf1) = CONST 
    0xae7: vae7(0xffffffff) = CONST 
    0xaec: vaec(0xd2b) = CONST 
    0xaef: vaef(0xd2b) = AND vaec(0xd2b), vae7(0xffffffff)
    0xaf0: vaf0_0 = CALLPRIVATE vaef(0xd2b), v4c0, vae1, vae2(0xaf1)

    Begin block 0xaf1
    prev=[0xabf], succ=[0x14677]
    =================================
    0xaf2: vaf2(0x1) = CONST 
    0xaf4: vaf4(0xa0) = CONST 
    0xaf6: vaf6(0x2) = CONST 
    0xaf8: vaf8(0x10000000000000000000000000000000000000000) = EXP vaf6(0x2), vaf4(0xa0)
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf8(0x10000000000000000000000000000000000000000), vaf2(0x1)
    0xafb: vafb = AND v4bd, vaf9(0xffffffffffffffffffffffffffffffffffffffff)
    0xafc: vafc(0x0) = CONST 
    0xb00: MSTORE vafc(0x0), vafb
    0xb01: vb01(0x4) = CONST 
    0xb03: vb03(0x20) = CONST 
    0xb07: MSTORE vb03(0x20), vb01(0x4)
    0xb08: vb08(0x40) = CONST 
    0xb0d: vb0d = SHA3 vafc(0x0), vb08(0x40)
    0xb11: SSTORE vb0d, vaf0_0
    0xb13: vb13 = MLOAD vb08(0x40)
    0xb16: MSTORE vb13, v4c0
    0xb18: vb18 = MLOAD vb08(0x40)
    0xb1b: vb1b = CALLER 
    0xb1d: vb1d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb41: vb41 = SUB vb13, vb18
    0xb44: vb44 = ADD vb03(0x20), vb41
    0xb46: LOG3 vb18, vb44, vb1d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb1b, vafb
    0xb48: vb48(0x1) = CONST 
    0xb4e: JUMP v4af(0x14677)

    Begin block 0x14677
    prev=[0xaf1], succ=[]
    =================================
    0x14678: v14678(0x40) = CONST 
    0x1467b: v1467b = MLOAD v14678(0x40)
    0x1467d: v1467d = ISZERO vb48(0x1)
    0x1467e: v1467e = ISZERO v1467d
    0x14680: MSTORE v1467b, v1467e
    0x14681: v14681 = MLOAD v14678(0x40)
    0x14685: v14685 = SUB v1467b, v14681
    0x14686: v14686(0x20) = CONST 
    0x14688: v14688 = ADD v14686(0x20), v14685
    0x1468a: RETURN v14681, v14688

}

function nextRoundReserve()() public {
    Begin block 0x4c5
    prev=[], succ=[0x4cd, 0x4d1]
    =================================
    0x4c6: v4c6 = CALLVALUE 
    0x4c8: v4c8 = ISZERO v4c6
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x4c5], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x4c5], succ=[0xb4f]
    =================================
    0x4d3: v4d3(0x146aa) = CONST 
    0x4d6: v4d6(0xb4f) = CONST 
    0x4d9: JUMP v4d6(0xb4f)

    Begin block 0xb4f
    prev=[0x4d1], succ=[0x146aa]
    =================================
    0xb50: vb50(0x9) = CONST 
    0xb52: vb52 = SLOAD vb50(0x9)
    0xb54: JUMP v4d3(0x146aa)

    Begin block 0x146aa
    prev=[0xb4f], succ=[]
    =================================
    0x146ab: v146ab(0x40) = CONST 
    0x146ae: v146ae = MLOAD v146ab(0x40)
    0x146b1: MSTORE v146ae, vb52
    0x146b2: v146b2 = MLOAD v146ab(0x40)
    0x146b6: v146b6 = SUB v146ae, v146b2
    0x146b7: v146b7(0x20) = CONST 
    0x146b9: v146b9 = ADD v146b7(0x20), v146b6
    0x146bb: RETURN v146b2, v146b9

}

function bank2()() public {
    Begin block 0x4da
    prev=[], succ=[0x4e2, 0x4e6]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dd: v4dd = ISZERO v4db
    0x4de: v4de(0x4e6) = CONST 
    0x4e1: JUMPI v4de(0x4e6), v4dd

    Begin block 0x4e2
    prev=[0x4da], succ=[]
    =================================
    0x4e2: v4e2(0x0) = CONST 
    0x4e5: REVERT v4e2(0x0), v4e2(0x0)

    Begin block 0x4e6
    prev=[0x4da], succ=[0xb55]
    =================================
    0x4e8: v4e8(0x146db) = CONST 
    0x4eb: v4eb(0xb55) = CONST 
    0x4ee: JUMP v4eb(0xb55)

    Begin block 0xb55
    prev=[0x4e6], succ=[0x146db]
    =================================
    0xb56: vb56(0xb) = CONST 
    0xb58: vb58 = SLOAD vb56(0xb)
    0xb59: vb59(0x1) = CONST 
    0xb5b: vb5b(0xa0) = CONST 
    0xb5d: vb5d(0x2) = CONST 
    0xb5f: vb5f(0x10000000000000000000000000000000000000000) = EXP vb5d(0x2), vb5b(0xa0)
    0xb60: vb60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5f(0x10000000000000000000000000000000000000000), vb59(0x1)
    0xb61: vb61 = AND vb60(0xffffffffffffffffffffffffffffffffffffffff), vb58
    0xb63: JUMP v4e8(0x146db)

    Begin block 0x146db
    prev=[0xb55], succ=[]
    =================================
    0x146dc: v146dc(0x40) = CONST 
    0x146df: v146df = MLOAD v146dc(0x40)
    0x146e0: v146e0(0x1) = CONST 
    0x146e2: v146e2(0xa0) = CONST 
    0x146e4: v146e4(0x2) = CONST 
    0x146e6: v146e6(0x10000000000000000000000000000000000000000) = EXP v146e4(0x2), v146e2(0xa0)
    0x146e7: v146e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v146e6(0x10000000000000000000000000000000000000000), v146e0(0x1)
    0x146ea: v146ea = AND vb61, v146e7(0xffffffffffffffffffffffffffffffffffffffff)
    0x146ec: MSTORE v146df, v146ea
    0x146ed: v146ed = MLOAD v146dc(0x40)
    0x146f1: v146f1 = SUB v146df, v146ed
    0x146f2: v146f2(0x20) = CONST 
    0x146f4: v146f4 = ADD v146f2(0x20), v146f1
    0x146f6: RETURN v146ed, v146f4

}

function increaseApproval(address,uint256)() public {
    Begin block 0x4ef
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4f0: v4f0 = CALLVALUE 
    0x4f2: v4f2 = ISZERO v4f0
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4ef], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4ef], succ=[0xb64]
    =================================
    0x4fd: v4fd(0x14716) = CONST 
    0x500: v500(0x1) = CONST 
    0x502: v502(0xa0) = CONST 
    0x504: v504(0x2) = CONST 
    0x506: v506(0x10000000000000000000000000000000000000000) = EXP v504(0x2), v502(0xa0)
    0x507: v507(0xffffffffffffffffffffffffffffffffffffffff) = SUB v506(0x10000000000000000000000000000000000000000), v500(0x1)
    0x508: v508(0x4) = CONST 
    0x50a: v50a = CALLDATALOAD v508(0x4)
    0x50b: v50b = AND v50a, v507(0xffffffffffffffffffffffffffffffffffffffff)
    0x50c: v50c(0x24) = CONST 
    0x50e: v50e = CALLDATALOAD v50c(0x24)
    0x50f: v50f(0xb64) = CONST 
    0x512: JUMP v50f(0xb64)

    Begin block 0xb64
    prev=[0x4fb], succ=[0xb98]
    =================================
    0xb65: vb65 = CALLER 
    0xb66: vb66(0x0) = CONST 
    0xb6a: MSTORE vb66(0x0), vb65
    0xb6b: vb6b(0x5) = CONST 
    0xb6d: vb6d(0x20) = CONST 
    0xb71: MSTORE vb6d(0x20), vb6b(0x5)
    0xb72: vb72(0x40) = CONST 
    0xb76: vb76 = SHA3 vb66(0x0), vb72(0x40)
    0xb77: vb77(0x1) = CONST 
    0xb79: vb79(0xa0) = CONST 
    0xb7b: vb7b(0x2) = CONST 
    0xb7d: vb7d(0x10000000000000000000000000000000000000000) = EXP vb7b(0x2), vb79(0xa0)
    0xb7e: vb7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7d(0x10000000000000000000000000000000000000000), vb77(0x1)
    0xb80: vb80 = AND v50b, vb7e(0xffffffffffffffffffffffffffffffffffffffff)
    0xb82: MSTORE vb66(0x0), vb80
    0xb85: MSTORE vb6d(0x20), vb76
    0xb87: vb87 = SHA3 vb66(0x0), vb72(0x40)
    0xb88: vb88 = SLOAD vb87
    0xb89: vb89(0xb98) = CONST 
    0xb8e: vb8e(0xffffffff) = CONST 
    0xb93: vb93(0xd2b) = CONST 
    0xb96: vb96(0xd2b) = AND vb93(0xd2b), vb8e(0xffffffff)
    0xb97: vb97_0 = CALLPRIVATE vb96(0xd2b), v50e, vb88, vb89(0xb98)

    Begin block 0xb98
    prev=[0xb64], succ=[0x14716]
    =================================
    0xb99: vb99 = CALLER 
    0xb9a: vb9a(0x0) = CONST 
    0xb9e: MSTORE vb9a(0x0), vb99
    0xb9f: vb9f(0x5) = CONST 
    0xba1: vba1(0x20) = CONST 
    0xba5: MSTORE vba1(0x20), vb9f(0x5)
    0xba6: vba6(0x40) = CONST 
    0xbaa: vbaa = SHA3 vb9a(0x0), vba6(0x40)
    0xbab: vbab(0x1) = CONST 
    0xbad: vbad(0xa0) = CONST 
    0xbaf: vbaf(0x2) = CONST 
    0xbb1: vbb1(0x10000000000000000000000000000000000000000) = EXP vbaf(0x2), vbad(0xa0)
    0xbb2: vbb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbb1(0x10000000000000000000000000000000000000000), vbab(0x1)
    0xbb4: vbb4 = AND v50b, vbb2(0xffffffffffffffffffffffffffffffffffffffff)
    0xbb7: MSTORE vb9a(0x0), vbb4
    0xbba: MSTORE vba1(0x20), vbaa
    0xbbe: vbbe = SHA3 vb9a(0x0), vba6(0x40)
    0xbc1: SSTORE vbbe, vb97_0
    0xbc3: vbc3 = MLOAD vba6(0x40)
    0xbc6: MSTORE vbc3, vb97_0
    0xbc7: vbc7 = MLOAD vba6(0x40)
    0xbca: vbca(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xbef: vbef = SUB vbc3, vbc7
    0xbf2: vbf2 = ADD vba1(0x20), vbef
    0xbf4: LOG3 vbc7, vbf2, vbca(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb99, vbb4
    0xbf6: vbf6(0x1) = CONST 
    0xbfc: JUMP v4fd(0x14716)

    Begin block 0x14716
    prev=[0xb98], succ=[]
    =================================
    0x14717: v14717(0x40) = CONST 
    0x1471a: v1471a = MLOAD v14717(0x40)
    0x1471c: v1471c = ISZERO vbf6(0x1)
    0x1471d: v1471d = ISZERO v1471c
    0x1471f: MSTORE v1471a, v1471d
    0x14720: v14720 = MLOAD v14717(0x40)
    0x14724: v14724 = SUB v1471a, v14720
    0x14725: v14725(0x20) = CONST 
    0x14727: v14727 = ADD v14725(0x20), v14724
    0x14729: RETURN v14720, v14727

}

function bank1()() public {
    Begin block 0x513
    prev=[], succ=[0x51b, 0x51f]
    =================================
    0x514: v514 = CALLVALUE 
    0x516: v516 = ISZERO v514
    0x517: v517(0x51f) = CONST 
    0x51a: JUMPI v517(0x51f), v516

    Begin block 0x51b
    prev=[0x513], succ=[]
    =================================
    0x51b: v51b(0x0) = CONST 
    0x51e: REVERT v51b(0x0), v51b(0x0)

    Begin block 0x51f
    prev=[0x513], succ=[0xbfd]
    =================================
    0x521: v521(0x14749) = CONST 
    0x524: v524(0xbfd) = CONST 
    0x527: JUMP v524(0xbfd)

    Begin block 0xbfd
    prev=[0x51f], succ=[0x14749]
    =================================
    0xbfe: vbfe(0xa) = CONST 
    0xc00: vc00 = SLOAD vbfe(0xa)
    0xc01: vc01(0x1) = CONST 
    0xc03: vc03(0xa0) = CONST 
    0xc05: vc05(0x2) = CONST 
    0xc07: vc07(0x10000000000000000000000000000000000000000) = EXP vc05(0x2), vc03(0xa0)
    0xc08: vc08(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc07(0x10000000000000000000000000000000000000000), vc01(0x1)
    0xc09: vc09 = AND vc08(0xffffffffffffffffffffffffffffffffffffffff), vc00
    0xc0b: JUMP v521(0x14749)

    Begin block 0x14749
    prev=[0xbfd], succ=[]
    =================================
    0x1474a: v1474a(0x40) = CONST 
    0x1474d: v1474d = MLOAD v1474a(0x40)
    0x1474e: v1474e(0x1) = CONST 
    0x14750: v14750(0xa0) = CONST 
    0x14752: v14752(0x2) = CONST 
    0x14754: v14754(0x10000000000000000000000000000000000000000) = EXP v14752(0x2), v14750(0xa0)
    0x14755: v14755(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14754(0x10000000000000000000000000000000000000000), v1474e(0x1)
    0x14758: v14758 = AND vc09, v14755(0xffffffffffffffffffffffffffffffffffffffff)
    0x1475a: MSTORE v1474d, v14758
    0x1475b: v1475b = MLOAD v1474a(0x40)
    0x1475f: v1475f = SUB v1474d, v1475b
    0x14760: v14760(0x20) = CONST 
    0x14762: v14762 = ADD v14760(0x20), v1475f
    0x14764: RETURN v1475b, v14762

}

function allowance(address,address)() public {
    Begin block 0x528
    prev=[], succ=[0x530, 0x534]
    =================================
    0x529: v529 = CALLVALUE 
    0x52b: v52b = ISZERO v529
    0x52c: v52c(0x534) = CONST 
    0x52f: JUMPI v52c(0x534), v52b

    Begin block 0x530
    prev=[0x528], succ=[]
    =================================
    0x530: v530(0x0) = CONST 
    0x533: REVERT v530(0x0), v530(0x0)

    Begin block 0x534
    prev=[0x528], succ=[0xc0c]
    =================================
    0x536: v536(0x14784) = CONST 
    0x539: v539(0x1) = CONST 
    0x53b: v53b(0xa0) = CONST 
    0x53d: v53d(0x2) = CONST 
    0x53f: v53f(0x10000000000000000000000000000000000000000) = EXP v53d(0x2), v53b(0xa0)
    0x540: v540(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53f(0x10000000000000000000000000000000000000000), v539(0x1)
    0x541: v541(0x4) = CONST 
    0x543: v543 = CALLDATALOAD v541(0x4)
    0x545: v545 = AND v540(0xffffffffffffffffffffffffffffffffffffffff), v543
    0x547: v547(0x24) = CONST 
    0x549: v549 = CALLDATALOAD v547(0x24)
    0x54a: v54a = AND v549, v540(0xffffffffffffffffffffffffffffffffffffffff)
    0x54b: v54b(0xc0c) = CONST 
    0x54e: JUMP v54b(0xc0c)

    Begin block 0xc0c
    prev=[0x534], succ=[0x14784]
    =================================
    0xc0d: vc0d(0x1) = CONST 
    0xc0f: vc0f(0xa0) = CONST 
    0xc11: vc11(0x2) = CONST 
    0xc13: vc13(0x10000000000000000000000000000000000000000) = EXP vc11(0x2), vc0f(0xa0)
    0xc14: vc14(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc13(0x10000000000000000000000000000000000000000), vc0d(0x1)
    0xc17: vc17 = AND vc14(0xffffffffffffffffffffffffffffffffffffffff), v545
    0xc18: vc18(0x0) = CONST 
    0xc1c: MSTORE vc18(0x0), vc17
    0xc1d: vc1d(0x5) = CONST 
    0xc1f: vc1f(0x20) = CONST 
    0xc23: MSTORE vc1f(0x20), vc1d(0x5)
    0xc24: vc24(0x40) = CONST 
    0xc28: vc28 = SHA3 vc18(0x0), vc24(0x40)
    0xc2c: vc2c = AND vc14(0xffffffffffffffffffffffffffffffffffffffff), v54a
    0xc2e: MSTORE vc18(0x0), vc2c
    0xc32: MSTORE vc1f(0x20), vc28
    0xc33: vc33 = SHA3 vc18(0x0), vc24(0x40)
    0xc34: vc34 = SLOAD vc33
    0xc36: JUMP v536(0x14784)

    Begin block 0x14784
    prev=[0xc0c], succ=[]
    =================================
    0x14785: v14785(0x40) = CONST 
    0x14788: v14788 = MLOAD v14785(0x40)
    0x1478b: MSTORE v14788, vc34
    0x1478c: v1478c = MLOAD v14785(0x40)
    0x14790: v14790 = SUB v14788, v1478c
    0x14791: v14791(0x20) = CONST 
    0x14793: v14793 = ADD v14791(0x20), v14790
    0x14795: RETURN v1478c, v14793

}

function bank2Val()() public {
    Begin block 0x54f
    prev=[], succ=[0x557, 0x55b]
    =================================
    0x550: v550 = CALLVALUE 
    0x552: v552 = ISZERO v550
    0x553: v553(0x55b) = CONST 
    0x556: JUMPI v553(0x55b), v552

    Begin block 0x557
    prev=[0x54f], succ=[]
    =================================
    0x557: v557(0x0) = CONST 
    0x55a: REVERT v557(0x0), v557(0x0)

    Begin block 0x55b
    prev=[0x54f], succ=[0xc37]
    =================================
    0x55d: v55d(0x147b5) = CONST 
    0x560: v560(0xc37) = CONST 
    0x563: JUMP v560(0xc37)

    Begin block 0xc37
    prev=[0x55b], succ=[0x147b5]
    =================================
    0xc38: vc38(0xd) = CONST 
    0xc3a: vc3a = SLOAD vc38(0xd)
    0xc3c: JUMP v55d(0x147b5)

    Begin block 0x147b5
    prev=[0xc37], succ=[]
    =================================
    0x147b6: v147b6(0x40) = CONST 
    0x147b9: v147b9 = MLOAD v147b6(0x40)
    0x147bc: MSTORE v147b9, vc3a
    0x147bd: v147bd = MLOAD v147b6(0x40)
    0x147c1: v147c1 = SUB v147b9, v147bd
    0x147c2: v147c2(0x20) = CONST 
    0x147c4: v147c4 = ADD v147c2(0x20), v147c1
    0x147c6: RETURN v147bd, v147c4

}

function setBank(address,address)() public {
    Begin block 0x564
    prev=[], succ=[0x56c, 0x570]
    =================================
    0x565: v565 = CALLVALUE 
    0x567: v567 = ISZERO v565
    0x568: v568(0x570) = CONST 
    0x56b: JUMPI v568(0x570), v567

    Begin block 0x56c
    prev=[0x564], succ=[]
    =================================
    0x56c: v56c(0x0) = CONST 
    0x56f: REVERT v56c(0x0), v56c(0x0)

    Begin block 0x570
    prev=[0x564], succ=[0xc3d]
    =================================
    0x572: v572(0x147e6) = CONST 
    0x575: v575(0x1) = CONST 
    0x577: v577(0xa0) = CONST 
    0x579: v579(0x2) = CONST 
    0x57b: v57b(0x10000000000000000000000000000000000000000) = EXP v579(0x2), v577(0xa0)
    0x57c: v57c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v57b(0x10000000000000000000000000000000000000000), v575(0x1)
    0x57d: v57d(0x4) = CONST 
    0x57f: v57f = CALLDATALOAD v57d(0x4)
    0x581: v581 = AND v57c(0xffffffffffffffffffffffffffffffffffffffff), v57f
    0x583: v583(0x24) = CONST 
    0x585: v585 = CALLDATALOAD v583(0x24)
    0x586: v586 = AND v585, v57c(0xffffffffffffffffffffffffffffffffffffffff)
    0x587: v587(0xc3d) = CONST 
    0x58a: JUMP v587(0xc3d)

    Begin block 0xc3d
    prev=[0x570], succ=[0xc50, 0xc54]
    =================================
    0xc3e: vc3e(0x6) = CONST 
    0xc40: vc40 = SLOAD vc3e(0x6)
    0xc41: vc41(0x1) = CONST 
    0xc43: vc43(0xa0) = CONST 
    0xc45: vc45(0x2) = CONST 
    0xc47: vc47(0x10000000000000000000000000000000000000000) = EXP vc45(0x2), vc43(0xa0)
    0xc48: vc48(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc47(0x10000000000000000000000000000000000000000), vc41(0x1)
    0xc49: vc49 = AND vc48(0xffffffffffffffffffffffffffffffffffffffff), vc40
    0xc4a: vc4a = CALLER 
    0xc4b: vc4b = EQ vc4a, vc49
    0xc4c: vc4c(0xc54) = CONST 
    0xc4f: JUMPI vc4c(0xc54), vc4b

    Begin block 0xc50
    prev=[0xc3d], succ=[]
    =================================
    0xc50: vc50(0x0) = CONST 
    0xc53: REVERT vc50(0x0), vc50(0x0)

    Begin block 0xc54
    prev=[0xc3d], succ=[0xc66, 0xc6a]
    =================================
    0xc55: vc55(0xa) = CONST 
    0xc57: vc57 = SLOAD vc55(0xa)
    0xc58: vc58(0x1) = CONST 
    0xc5a: vc5a(0xa0) = CONST 
    0xc5c: vc5c(0x2) = CONST 
    0xc5e: vc5e(0x10000000000000000000000000000000000000000) = EXP vc5c(0x2), vc5a(0xa0)
    0xc5f: vc5f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5e(0x10000000000000000000000000000000000000000), vc58(0x1)
    0xc60: vc60 = AND vc5f(0xffffffffffffffffffffffffffffffffffffffff), vc57
    0xc61: vc61 = ISZERO vc60
    0xc62: vc62(0xc6a) = CONST 
    0xc65: JUMPI vc62(0xc6a), vc61

    Begin block 0xc66
    prev=[0xc54], succ=[]
    =================================
    0xc66: vc66(0x0) = CONST 
    0xc69: REVERT vc66(0x0), vc66(0x0)

    Begin block 0xc6a
    prev=[0xc54], succ=[0xc7c, 0xc80]
    =================================
    0xc6b: vc6b(0xb) = CONST 
    0xc6d: vc6d = SLOAD vc6b(0xb)
    0xc6e: vc6e(0x1) = CONST 
    0xc70: vc70(0xa0) = CONST 
    0xc72: vc72(0x2) = CONST 
    0xc74: vc74(0x10000000000000000000000000000000000000000) = EXP vc72(0x2), vc70(0xa0)
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc74(0x10000000000000000000000000000000000000000), vc6e(0x1)
    0xc76: vc76 = AND vc75(0xffffffffffffffffffffffffffffffffffffffff), vc6d
    0xc77: vc77 = ISZERO vc76
    0xc78: vc78(0xc80) = CONST 
    0xc7b: JUMPI vc78(0xc80), vc77

    Begin block 0xc7c
    prev=[0xc6a], succ=[]
    =================================
    0xc7c: vc7c(0x0) = CONST 
    0xc7f: REVERT vc7c(0x0), vc7c(0x0)

    Begin block 0xc80
    prev=[0xc6a], succ=[0xc91, 0xc95]
    =================================
    0xc81: vc81(0x1) = CONST 
    0xc83: vc83(0xa0) = CONST 
    0xc85: vc85(0x2) = CONST 
    0xc87: vc87(0x10000000000000000000000000000000000000000) = EXP vc85(0x2), vc83(0xa0)
    0xc88: vc88(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc87(0x10000000000000000000000000000000000000000), vc81(0x1)
    0xc8a: vc8a = AND v581, vc88(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8b: vc8b = ISZERO vc8a
    0xc8c: vc8c = ISZERO vc8b
    0xc8d: vc8d(0xc95) = CONST 
    0xc90: JUMPI vc8d(0xc95), vc8c

    Begin block 0xc91
    prev=[0xc80], succ=[]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc94: REVERT vc91(0x0), vc91(0x0)

    Begin block 0xc95
    prev=[0xc80], succ=[0xca6, 0xcaa]
    =================================
    0xc96: vc96(0x1) = CONST 
    0xc98: vc98(0xa0) = CONST 
    0xc9a: vc9a(0x2) = CONST 
    0xc9c: vc9c(0x10000000000000000000000000000000000000000) = EXP vc9a(0x2), vc98(0xa0)
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9c(0x10000000000000000000000000000000000000000), vc96(0x1)
    0xc9f: vc9f = AND v586, vc9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xca0: vca0 = ISZERO vc9f
    0xca1: vca1 = ISZERO vca0
    0xca2: vca2(0xcaa) = CONST 
    0xca5: JUMPI vca2(0xcaa), vca1

    Begin block 0xca6
    prev=[0xc95], succ=[]
    =================================
    0xca6: vca6(0x0) = CONST 
    0xca9: REVERT vca6(0x0), vca6(0x0)

    Begin block 0xcaa
    prev=[0xc95], succ=[0x147e6]
    =================================
    0xcab: vcab(0xa) = CONST 
    0xcae: vcae = SLOAD vcab(0xa)
    0xcaf: vcaf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc4: vcc4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vcaf(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc7: vcc7 = AND vcc4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcae
    0xcc8: vcc8(0x1) = CONST 
    0xcca: vcca(0xa0) = CONST 
    0xccc: vccc(0x2) = CONST 
    0xcce: vcce(0x10000000000000000000000000000000000000000) = EXP vccc(0x2), vcca(0xa0)
    0xccf: vccf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcce(0x10000000000000000000000000000000000000000), vcc8(0x1)
    0xcd2: vcd2 = AND vccf(0xffffffffffffffffffffffffffffffffffffffff), v581
    0xcd3: vcd3 = OR vcd2, vcc7
    0xcd7: SSTORE vcab(0xa), vcd3
    0xcd8: vcd8(0xb) = CONST 
    0xcdb: vcdb = SLOAD vcd8(0xb)
    0xcde: vcde = AND vcc4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vcdb
    0xce1: vce1 = AND vccf(0xffffffffffffffffffffffffffffffffffffffff), v586
    0xce5: vce5 = OR vce1, vcde
    0xce7: SSTORE vcd8(0xb), vce5
    0xce9: vce9 = AND vccf(0xffffffffffffffffffffffffffffffffffffffff), vcd3
    0xcea: vcea(0x0) = CONST 
    0xcee: MSTORE vcea(0x0), vce9
    0xcef: vcef(0x4) = CONST 
    0xcf1: vcf1(0x20) = CONST 
    0xcf3: MSTORE vcf1(0x20), vcef(0x4)
    0xcf4: vcf4(0x40) = CONST 
    0xcf8: vcf8 = SHA3 vcea(0x0), vcf4(0x40)
    0xcf9: vcf9(0x56d3e117255b78c0000) = CONST 
    0xd07: SSTORE vcf8, vcf9(0x56d3e117255b78c0000)
    0xd09: vd09 = SLOAD vcd8(0xb)
    0xd0c: vd0c = AND vccf(0xffffffffffffffffffffffffffffffffffffffff), vd09
    0xd0e: MSTORE vcea(0x0), vd0c
    0xd12: vd12 = SHA3 vcea(0x0), vcf4(0x40)
    0xd13: SSTORE vd12, vcf9(0x56d3e117255b78c0000)
    0xd14: JUMP v572(0x147e6)

    Begin block 0x147e6
    prev=[0xcaa], succ=[]
    =================================
    0x147e7: STOP 

}

function 0x58b(v58barg0) private {
    Begin block 0x58b
    prev=[], succ=[0x5cb, 0x14807]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: v58f = SLOAD v58c(0x0)
    0x590: v590(0x40) = CONST 
    0x593: v593 = MLOAD v590(0x40)
    0x594: v594(0x20) = CONST 
    0x596: v596(0x2) = CONST 
    0x598: v598(0x1) = CONST 
    0x59b: v59b = AND v58f, v598(0x1)
    0x59c: v59c = ISZERO v59b
    0x59d: v59d(0x100) = CONST 
    0x5a0: v5a0 = MUL v59d(0x100), v59c
    0x5a1: v5a1(0x0) = CONST 
    0x5a3: v5a3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v5a1(0x0)
    0x5a4: v5a4 = ADD v5a3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v5a0
    0x5a7: v5a7 = AND v58f, v5a4
    0x5ab: v5ab = DIV v5a7, v596(0x2)
    0x5ac: v5ac(0x1f) = CONST 
    0x5af: v5af = ADD v5ab, v5ac(0x1f)
    0x5b2: v5b2 = DIV v5af, v594(0x20)
    0x5b4: v5b4 = MUL v594(0x20), v5b2
    0x5b6: v5b6 = ADD v593, v5b4
    0x5b8: v5b8 = ADD v594(0x20), v5b6
    0x5bb: MSTORE v590(0x40), v5b8
    0x5be: MSTORE v593, v5ab
    0x5c2: v5c2 = ADD v593, v594(0x20)
    0x5c6: v5c6 = ISZERO v5ab
    0x5c7: v5c7(0x14807) = CONST 
    0x5ca: JUMPI v5c7(0x14807), v5c6

    Begin block 0x5cb
    prev=[0x58b], succ=[0x5d3, 0x5e60x58b]
    =================================
    0x5cc: v5cc(0x1f) = CONST 
    0x5ce: v5ce = LT v5cc(0x1f), v5ab
    0x5cf: v5cf(0x5e6) = CONST 
    0x5d2: JUMPI v5cf(0x5e6), v5ce

    Begin block 0x5d3
    prev=[0x5cb], succ=[0x1482e]
    =================================
    0x5d3: v5d3(0x100) = CONST 
    0x5d8: v5d8 = SLOAD v58c(0x0)
    0x5d9: v5d9 = DIV v5d8, v5d3(0x100)
    0x5da: v5da = MUL v5d9, v5d3(0x100)
    0x5dc: MSTORE v5c2, v5da
    0x5de: v5de(0x20) = CONST 
    0x5e0: v5e0 = ADD v5de(0x20), v5c2
    0x5e2: v5e2(0x1482e) = CONST 
    0x5e5: JUMP v5e2(0x1482e)

    Begin block 0x1482e
    prev=[0x5d3], succ=[]
    =================================
    0x14835: RETURNPRIVATE v58barg0, v593, v58barg0

    Begin block 0x5e60x58b
    prev=[0x5cb], succ=[0x5f40x58b]
    =================================
    0x5e80x58b: v58b5e8 = ADD v5c2, v5ab
    0x5eb0x58b: v58b5eb(0x0) = CONST 
    0x5ed0x58b: MSTORE v58b5eb(0x0), v58c(0x0)
    0x5ee0x58b: v58b5ee(0x20) = CONST 
    0x5f00x58b: v58b5f0(0x0) = CONST 
    0x5f20x58b: v58b5f2 = SHA3 v58b5f0(0x0), v58b5ee(0x20)
    0x38de0x58b: v58b38de(0x5f4) = CONST 
    0x38fe0x58b: JUMP v58b38de(0x5f4)

    Begin block 0x5f40x58b
    prev=[0x5f40x58b, 0x5e60x58b], succ=[0x6080x58b, 0x5f40x58b]
    =================================
    0x5f40x58b_0x0: v5f458b_0 = PHI v5c2, v58b600
    0x5f40x58b_0x1: v5f458b_1 = PHI v58b5f2, v58b5fc
    0x5f60x58b: v58b5f6 = SLOAD v5f458b_1
    0x5f80x58b: MSTORE v5f458b_0, v58b5f6
    0x5fa0x58b: v58b5fa(0x1) = CONST 
    0x5fc0x58b: v58b5fc = ADD v58b5fa(0x1), v5f458b_1
    0x5fe0x58b: v58b5fe(0x20) = CONST 
    0x6000x58b: v58b600 = ADD v58b5fe(0x20), v5f458b_0
    0x6030x58b: v58b603 = GT v58b5e8, v58b600
    0x6040x58b: v58b604(0x5f4) = CONST 
    0x6070x58b: JUMPI v58b604(0x5f4), v58b603

    Begin block 0x6080x58b
    prev=[0x5f40x58b], succ=[0x149100x58b]
    =================================
    0x60a0x58b: v58b60a = SUB v58b600, v58b5e8
    0x60b0x58b: v58b60b(0x1f) = CONST 
    0x60d0x58b: v58b60d = AND v58b60b(0x1f), v58b60a
    0x60f0x58b: v58b60f = ADD v58b5e8, v58b60d
    0x42de0x58b: v58b42de(0x14910) = CONST 
    0x42fe0x58b: JUMP v58b42de(0x14910)

    Begin block 0x149100x58b
    prev=[0x6080x58b], succ=[]
    =================================
    0x149170x58b: RETURNPRIVATE v58barg0, v593, v58barg0

    Begin block 0x14807
    prev=[0x58b], succ=[]
    =================================
    0x1480e: RETURNPRIVATE v58barg0, v593, v58barg0

}

function 0x8fc(v8fcarg0) private {
    Begin block 0x8fc
    prev=[], succ=[0x910, 0x91f]
    =================================
    0x8fd: v8fd(0xa) = CONST 
    0x8ff: v8ff = SLOAD v8fd(0xa)
    0x900: v900(0x1) = CONST 
    0x902: v902(0xa0) = CONST 
    0x904: v904(0x2) = CONST 
    0x906: v906(0x10000000000000000000000000000000000000000) = EXP v904(0x2), v902(0xa0)
    0x907: v907(0xffffffffffffffffffffffffffffffffffffffff) = SUB v906(0x10000000000000000000000000000000000000000), v900(0x1)
    0x908: v908 = AND v907(0xffffffffffffffffffffffffffffffffffffffff), v8ff
    0x909: v909 = CALLER 
    0x90a: v90a = EQ v909, v908
    0x90c: v90c(0x91f) = CONST 
    0x90f: JUMPI v90c(0x91f), v90a

    Begin block 0x910
    prev=[0x8fc], succ=[0x91f]
    =================================
    0x911: v911(0xb) = CONST 
    0x913: v913 = SLOAD v911(0xb)
    0x914: v914(0x1) = CONST 
    0x916: v916(0xa0) = CONST 
    0x918: v918(0x2) = CONST 
    0x91a: v91a(0x10000000000000000000000000000000000000000) = EXP v918(0x2), v916(0xa0)
    0x91b: v91b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91a(0x10000000000000000000000000000000000000000), v914(0x1)
    0x91c: v91c = AND v91b(0xffffffffffffffffffffffffffffffffffffffff), v913
    0x91d: v91d = CALLER 
    0x91e: v91e = EQ v91d, v91c
    0x60de: v60de(0x91f) = CONST 
    0x60fe: JUMP v60de(0x91f)

    Begin block 0x91f
    prev=[0x8fc, 0x910], succ=[0x926, 0x92a]
    =================================
    0x91f_0x0: v91f_0 = PHI v90a, v91e
    0x920: v920 = ISZERO v91f_0
    0x921: v921 = ISZERO v920
    0x922: v922(0x92a) = CONST 
    0x925: JUMPI v922(0x92a), v921

    Begin block 0x926
    prev=[0x91f], succ=[]
    =================================
    0x926: v926(0x0) = CONST 
    0x929: REVERT v926(0x0), v926(0x0)

    Begin block 0x92a
    prev=[0x91f], succ=[0x93e, 0x980]
    =================================
    0x92b: v92b(0xa) = CONST 
    0x92d: v92d = SLOAD v92b(0xa)
    0x92e: v92e(0x1) = CONST 
    0x930: v930(0xa0) = CONST 
    0x932: v932(0x2) = CONST 
    0x934: v934(0x10000000000000000000000000000000000000000) = EXP v932(0x2), v930(0xa0)
    0x935: v935(0xffffffffffffffffffffffffffffffffffffffff) = SUB v934(0x10000000000000000000000000000000000000000), v92e(0x1)
    0x936: v936 = AND v935(0xffffffffffffffffffffffffffffffffffffffff), v92d
    0x937: v937 = CALLER 
    0x938: v938 = EQ v937, v936
    0x939: v939 = ISZERO v938
    0x93a: v93a(0x980) = CONST 
    0x93d: JUMPI v93a(0x980), v939

    Begin block 0x93e
    prev=[0x92a], succ=[0x970, 0x979]
    =================================
    0x93e: v93e(0xa) = CONST 
    0x940: v940 = SLOAD v93e(0xa)
    0x941: v941(0xc) = CONST 
    0x943: v943 = SLOAD v941(0xc)
    0x944: v944(0x40) = CONST 
    0x946: v946 = MLOAD v944(0x40)
    0x947: v947(0x1) = CONST 
    0x949: v949(0xa0) = CONST 
    0x94b: v94b(0x2) = CONST 
    0x94d: v94d(0x10000000000000000000000000000000000000000) = EXP v94b(0x2), v949(0xa0)
    0x94e: v94e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94d(0x10000000000000000000000000000000000000000), v947(0x1)
    0x951: v951 = AND v940, v94e(0xffffffffffffffffffffffffffffffffffffffff)
    0x954: v954 = ISZERO v943
    0x955: v955(0x8fc) = CONST 
    0x958: v958 = MUL v955(0x8fc), v954
    0x95b: v95b(0x0) = CONST 
    0x963: v963 = CALL v958, v951, v943, v946, v95b(0x0), v946, v95b(0x0)
    0x969: v969 = ISZERO v963
    0x96b: v96b = ISZERO v969
    0x96c: v96c(0x979) = CONST 
    0x96f: JUMPI v96c(0x979), v96b

    Begin block 0x970
    prev=[0x93e], succ=[]
    =================================
    0x970: v970 = RETURNDATASIZE 
    0x971: v971(0x0) = CONST 
    0x974: RETURNDATACOPY v971(0x0), v971(0x0), v970
    0x975: v975 = RETURNDATASIZE 
    0x976: v976(0x0) = CONST 
    0x978: REVERT v976(0x0), v975

    Begin block 0x979
    prev=[0x93e], succ=[0x980]
    =================================
    0x97b: v97b(0x0) = CONST 
    0x97d: v97d(0xc) = CONST 
    0x97f: SSTORE v97d(0xc), v97b(0x0)
    0x6ade: v6ade(0x980) = CONST 
    0x6afe: JUMP v6ade(0x980)

    Begin block 0x980
    prev=[0x92a, 0x979], succ=[0x994, 0x14855]
    =================================
    0x981: v981(0xb) = CONST 
    0x983: v983 = SLOAD v981(0xb)
    0x984: v984(0x1) = CONST 
    0x986: v986(0xa0) = CONST 
    0x988: v988(0x2) = CONST 
    0x98a: v98a(0x10000000000000000000000000000000000000000) = EXP v988(0x2), v986(0xa0)
    0x98b: v98b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v98a(0x10000000000000000000000000000000000000000), v984(0x1)
    0x98c: v98c = AND v98b(0xffffffffffffffffffffffffffffffffffffffff), v983
    0x98d: v98d = CALLER 
    0x98e: v98e = EQ v98d, v98c
    0x98f: v98f = ISZERO v98e
    0x990: v990(0x14855) = CONST 
    0x993: JUMPI v990(0x14855), v98f

    Begin block 0x994
    prev=[0x980], succ=[0x9c6, 0x9cf]
    =================================
    0x994: v994(0xb) = CONST 
    0x996: v996 = SLOAD v994(0xb)
    0x997: v997(0xd) = CONST 
    0x999: v999 = SLOAD v997(0xd)
    0x99a: v99a(0x40) = CONST 
    0x99c: v99c = MLOAD v99a(0x40)
    0x99d: v99d(0x1) = CONST 
    0x99f: v99f(0xa0) = CONST 
    0x9a1: v9a1(0x2) = CONST 
    0x9a3: v9a3(0x10000000000000000000000000000000000000000) = EXP v9a1(0x2), v99f(0xa0)
    0x9a4: v9a4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a3(0x10000000000000000000000000000000000000000), v99d(0x1)
    0x9a7: v9a7 = AND v996, v9a4(0xffffffffffffffffffffffffffffffffffffffff)
    0x9aa: v9aa = ISZERO v999
    0x9ab: v9ab(0x8fc) = CONST 
    0x9ae: v9ae = MUL v9ab(0x8fc), v9aa
    0x9b1: v9b1(0x0) = CONST 
    0x9b9: v9b9 = CALL v9ae, v9a7, v999, v99c, v9b1(0x0), v99c, v9b1(0x0)
    0x9bf: v9bf = ISZERO v9b9
    0x9c1: v9c1 = ISZERO v9bf
    0x9c2: v9c2(0x9cf) = CONST 
    0x9c5: JUMPI v9c2(0x9cf), v9c1

    Begin block 0x9c6
    prev=[0x994], succ=[]
    =================================
    0x9c6: v9c6 = RETURNDATASIZE 
    0x9c7: v9c7(0x0) = CONST 
    0x9ca: RETURNDATACOPY v9c7(0x0), v9c7(0x0), v9c6
    0x9cb: v9cb = RETURNDATASIZE 
    0x9cc: v9cc(0x0) = CONST 
    0x9ce: REVERT v9cc(0x0), v9cb

    Begin block 0x9cf
    prev=[0x994], succ=[0x14937]
    =================================
    0x9d1: v9d1(0x0) = CONST 
    0x9d3: v9d3(0xd) = CONST 
    0x9d5: SSTORE v9d3(0xd), v9d1(0x0)
    0x74de: v74de(0x14937) = CONST 
    0x74fe: JUMP v74de(0x14937)

    Begin block 0x14937
    prev=[0x9cf], succ=[]
    =================================
    0x14938: RETURNPRIVATE v8fcarg0

    Begin block 0x14855
    prev=[0x980], succ=[]
    =================================
    0x14856: RETURNPRIVATE v8fcarg0

}

function 0x9de(v9dearg0) private {
    Begin block 0x9de
    prev=[], succ=[0x9f1, 0x9f5]
    =================================
    0x9df: v9df(0x6) = CONST 
    0x9e1: v9e1 = SLOAD v9df(0x6)
    0x9e2: v9e2(0x1) = CONST 
    0x9e4: v9e4(0xa0) = CONST 
    0x9e6: v9e6(0x2) = CONST 
    0x9e8: v9e8(0x10000000000000000000000000000000000000000) = EXP v9e6(0x2), v9e4(0xa0)
    0x9e9: v9e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9e8(0x10000000000000000000000000000000000000000), v9e2(0x1)
    0x9ea: v9ea = AND v9e9(0xffffffffffffffffffffffffffffffffffffffff), v9e1
    0x9eb: v9eb = CALLER 
    0x9ec: v9ec = EQ v9eb, v9ea
    0x9ed: v9ed(0x9f5) = CONST 
    0x9f0: JUMPI v9ed(0x9f5), v9ec

    Begin block 0x9f1
    prev=[0x9de], succ=[]
    =================================
    0x9f1: v9f1(0x0) = CONST 
    0x9f4: REVERT v9f1(0x0), v9f1(0x0)

    Begin block 0x9f5
    prev=[0x9de], succ=[0xa050x9de]
    =================================
    0x9f6: v9f6(0xf) = CONST 
    0x9f9: v9f9 = SLOAD v9f6(0xf)
    0x9fa: v9fa(0x2) = CONST 
    0x9fe: v9fe(0xff) = CONST 
    0xa00: va00(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v9fe(0xff)
    0xa01: va01 = AND va00(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v9f9
    0xa02: va02(0x1) = CONST 
    0x7ede: v7ede(0xa05) = CONST 
    0x7efe: JUMP v7ede(0xa05)

    Begin block 0xa050x9de
    prev=[0x9f5], succ=[]
    =================================
    0xa060x9de: v9dea06 = MUL v9fa(0x2), va02(0x1)
    0xa070x9de: v9dea07 = OR v9dea06, va01
    0xa090x9de: SSTORE v9f6(0xf), v9dea07
    0xa0b0x9de: RETURNPRIVATE v9dearg0

}

function 0xa0c(va0carg0) private {
    Begin block 0xa0c
    prev=[], succ=[0xa1f, 0xa23]
    =================================
    0xa0d: va0d(0x6) = CONST 
    0xa0f: va0f = SLOAD va0d(0x6)
    0xa10: va10(0x1) = CONST 
    0xa12: va12(0xa0) = CONST 
    0xa14: va14(0x2) = CONST 
    0xa16: va16(0x10000000000000000000000000000000000000000) = EXP va14(0x2), va12(0xa0)
    0xa17: va17(0xffffffffffffffffffffffffffffffffffffffff) = SUB va16(0x10000000000000000000000000000000000000000), va10(0x1)
    0xa18: va18 = AND va17(0xffffffffffffffffffffffffffffffffffffffff), va0f
    0xa19: va19 = CALLER 
    0xa1a: va1a = EQ va19, va18
    0xa1b: va1b(0xa23) = CONST 
    0xa1e: JUMPI va1b(0xa23), va1a

    Begin block 0xa1f
    prev=[0xa0c], succ=[]
    =================================
    0xa1f: va1f(0x0) = CONST 
    0xa22: REVERT va1f(0x0), va1f(0x0)

    Begin block 0xa23
    prev=[0xa0c], succ=[0xa050xa0c]
    =================================
    0xa24: va24(0xf) = CONST 
    0xa27: va27 = SLOAD va24(0xf)
    0xa28: va28(0x1) = CONST 
    0xa2c: va2c(0xff) = CONST 
    0xa2e: va2e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va2c(0xff)
    0xa2f: va2f = AND va2e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va27
    0xa32: va32(0xa05) = CONST 
    0xa35: JUMP va32(0xa05)

    Begin block 0xa050xa0c
    prev=[0xa23], succ=[]
    =================================
    0xa060xa0c: va0ca06 = MUL va28(0x1), va28(0x1)
    0xa070xa0c: va0ca07 = OR va0ca06, va2f
    0xa090xa0c: SSTORE va24(0xf), va0ca07
    0xa0b0xa0c: RETURNPRIVATE va0carg0

}

function 0xa45(va45arg0) private {
    Begin block 0xa45
    prev=[], succ=[0xa84, 0x14876]
    =================================
    0xa46: va46(0x1) = CONST 
    0xa49: va49 = SLOAD va46(0x1)
    0xa4a: va4a(0x40) = CONST 
    0xa4d: va4d = MLOAD va4a(0x40)
    0xa4e: va4e(0x20) = CONST 
    0xa50: va50(0x2) = CONST 
    0xa54: va54 = AND va46(0x1), va49
    0xa55: va55 = ISZERO va54
    0xa56: va56(0x100) = CONST 
    0xa59: va59 = MUL va56(0x100), va55
    0xa5a: va5a(0x0) = CONST 
    0xa5c: va5c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT va5a(0x0)
    0xa5d: va5d = ADD va5c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), va59
    0xa60: va60 = AND va49, va5d
    0xa64: va64 = DIV va60, va50(0x2)
    0xa65: va65(0x1f) = CONST 
    0xa68: va68 = ADD va64, va65(0x1f)
    0xa6b: va6b = DIV va68, va4e(0x20)
    0xa6d: va6d = MUL va4e(0x20), va6b
    0xa6f: va6f = ADD va4d, va6d
    0xa71: va71 = ADD va4e(0x20), va6f
    0xa74: MSTORE va4a(0x40), va71
    0xa77: MSTORE va4d, va64
    0xa7b: va7b = ADD va4d, va4e(0x20)
    0xa7f: va7f = ISZERO va64
    0xa80: va80(0x14876) = CONST 
    0xa83: JUMPI va80(0x14876), va7f

    Begin block 0xa84
    prev=[0xa45], succ=[0xa8c, 0x5e60xa45]
    =================================
    0xa85: va85(0x1f) = CONST 
    0xa87: va87 = LT va85(0x1f), va64
    0xa88: va88(0x5e6) = CONST 
    0xa8b: JUMPI va88(0x5e6), va87

    Begin block 0xa8c
    prev=[0xa84], succ=[0x1489d]
    =================================
    0xa8c: va8c(0x100) = CONST 
    0xa91: va91 = SLOAD va46(0x1)
    0xa92: va92 = DIV va91, va8c(0x100)
    0xa93: va93 = MUL va92, va8c(0x100)
    0xa95: MSTORE va7b, va93
    0xa97: va97(0x20) = CONST 
    0xa99: va99 = ADD va97(0x20), va7b
    0xa9b: va9b(0x1489d) = CONST 
    0xa9e: JUMP va9b(0x1489d)

    Begin block 0x1489d
    prev=[0xa8c], succ=[]
    =================================
    0x148a4: RETURNPRIVATE va45arg0, va4d, va45arg0

    Begin block 0x5e60xa45
    prev=[0xa84], succ=[0x5f40xa45]
    =================================
    0x5e80xa45: va455e8 = ADD va7b, va64
    0x5eb0xa45: va455eb(0x0) = CONST 
    0x5ed0xa45: MSTORE va455eb(0x0), va46(0x1)
    0x5ee0xa45: va455ee(0x20) = CONST 
    0x5f00xa45: va455f0(0x0) = CONST 
    0x5f20xa45: va455f2 = SHA3 va455f0(0x0), va455ee(0x20)
    0x38de0xa45: va4538de(0x5f4) = CONST 
    0x38fe0xa45: JUMP va4538de(0x5f4)

    Begin block 0x5f40xa45
    prev=[0x5e60xa45, 0x5f40xa45], succ=[0x5f40xa45, 0x6080xa45]
    =================================
    0x5f40xa45_0x0: v5f4a45_0 = PHI va7b, va45600
    0x5f40xa45_0x1: v5f4a45_1 = PHI va455f2, va455fc
    0x5f60xa45: va455f6 = SLOAD v5f4a45_1
    0x5f80xa45: MSTORE v5f4a45_0, va455f6
    0x5fa0xa45: va455fa(0x1) = CONST 
    0x5fc0xa45: va455fc = ADD va455fa(0x1), v5f4a45_1
    0x5fe0xa45: va455fe(0x20) = CONST 
    0x6000xa45: va45600 = ADD va455fe(0x20), v5f4a45_0
    0x6030xa45: va45603 = GT va455e8, va45600
    0x6040xa45: va45604(0x5f4) = CONST 
    0x6070xa45: JUMPI va45604(0x5f4), va45603

    Begin block 0x6080xa45
    prev=[0x5f40xa45], succ=[0x149100xa45]
    =================================
    0x60a0xa45: va4560a = SUB va45600, va455e8
    0x60b0xa45: va4560b(0x1f) = CONST 
    0x60d0xa45: va4560d = AND va4560b(0x1f), va4560a
    0x60f0xa45: va4560f = ADD va455e8, va4560d
    0x42de0xa45: va4542de(0x14910) = CONST 
    0x42fe0xa45: JUMP va4542de(0x14910)

    Begin block 0x149100xa45
    prev=[0x6080xa45], succ=[]
    =================================
    0x149170xa45: RETURNPRIVATE va45arg0, va4d, va45arg0

    Begin block 0x14876
    prev=[0xa45], succ=[]
    =================================
    0x1487d: RETURNPRIVATE va45arg0, va4d, va45arg0

}

function 0xd15(vd15arg0, vd15arg1, vd15arg2) private {
    Begin block 0xd15
    prev=[], succ=[0xd23, 0x148c4]
    =================================
    0xd16: vd16(0x0) = CONST 
    0xd1a: vd1a = SUB vd15arg1, vd15arg0
    0xd1d: vd1d = GT vd15arg0, vd15arg1
    0xd1e: vd1e = ISZERO vd1d
    0xd1f: vd1f(0x148c4) = CONST 
    0xd22: JUMPI vd1f(0x148c4), vd1e

    Begin block 0xd23
    prev=[0xd15], succ=[]
    =================================
    0xd23: THROW 

    Begin block 0x148c4
    prev=[0xd15], succ=[]
    =================================
    0x148ca: RETURNPRIVATE vd15arg2, vd1a

}

function 0xd2b(vd2barg0, vd2barg1, vd2barg2) private {
    Begin block 0xd2b
    prev=[], succ=[0xd39, 0x148ea]
    =================================
    0xd2c: vd2c(0x0) = CONST 
    0xd30: vd30 = ADD vd2barg0, vd2barg1
    0xd33: vd33 = LT vd30, vd2barg1
    0xd34: vd34 = ISZERO vd33
    0xd35: vd35(0x148ea) = CONST 
    0xd38: JUMPI vd35(0x148ea), vd34

    Begin block 0xd39
    prev=[0xd2b], succ=[]
    =================================
    0xd39: THROW 

    Begin block 0x148ea
    prev=[0xd2b], succ=[]
    =================================
    0x148f0: RETURNPRIVATE vd2barg2, vd30

}

